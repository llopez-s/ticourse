import { create } from 'zustand';
import { clearBook, exportBook } from './actic/storage';
import { saveProfileBackup } from './profileBackup';
import { profileStorage } from './profileStorage';
import { persist } from 'zustand/middleware';
import { useSyncStore } from './syncStore';
import { PROFILE_RESET_STORAGE_KEY, PROFILE_STORAGE_KEY, readProfileResetNotice } from './storageKeys';
import { freshDay, initialState, migrateProgress, PROGRESS_VERSION } from './progressSnapshot';
import { clearLabWorkbooks } from './labStorage';
import { clearExamDrafts } from './examDraftStorage';
import type {
  Conf,
  ExamResult,
  Grade,
  PlacementResult,
  ProgressSnapshot,
  TrackId,
} from './types';
import { levelInfo, STAKES, supuestoXp, XP } from './xp';
import type { SupuestoMeta, SupuestoMode } from './supuesto';
import { review } from './srs';
import { dayDiff, todayStr } from './util';
import { exemptionsFor, gradePlacement, revocationsFor } from './placement';
import { ACHIEVEMENTS } from '../data/achievements';
import { COURSE_CATALOG } from '../data/courseCatalog';
import { modulesOf, placementBlockById, trackOf } from '../data/courseProgress';
import { DAILY_ALL_BONUS, questsForDate } from '../data/quests';

// ---------------------------------------------------------------------------
// Transient toast store (not persisted)
// ---------------------------------------------------------------------------

export interface ToastMsg {
  id: number;
  kind: 'xp' | 'level' | 'ach' | 'quest' | 'info';
  icon?: string;
  title: string;
  sub?: string;
  amount?: number;
  ts: number;
}

interface ToastStore {
  list: ToastMsg[];
  push: (t: Omit<ToastMsg, 'id' | 'ts'>) => void;
  remove: (id: number) => void;
}

let toastSeq = 1;

export const useToasts = create<ToastStore>((set, get) => ({
  list: [],
  push: (t) => {
    // Coalesce rapid-fire XP toasts into one running total
    if (t.kind === 'xp') {
      const existing = get().list.find((x) => x.kind === 'xp');
      if (existing) {
        set({
          list: get().list.map((x) =>
            x.id === existing.id
              ? {
                  ...x,
                  amount: (x.amount ?? 0) + (t.amount ?? 0),
                  sub: x.sub === t.sub ? x.sub : 'Actividad de estudio',
                  ts: Date.now(),
                }
              : x,
          ),
        });
        return;
      }
    }
    set({ list: [...get().list, { ...t, id: toastSeq++, ts: Date.now() }] });
  },
  remove: (id) => set({ list: get().list.filter((t) => t.id !== id) }),
}));

const toast = (t: Omit<ToastMsg, 'id' | 'ts'>) => useToasts.getState().push(t);

// ---------------------------------------------------------------------------
// Persistent progress store
// ---------------------------------------------------------------------------

export interface Store extends ProgressSnapshot {
  /** Local reset marker shared by tabs, excluded from cloud snapshots. */
  resetGeneration: number;
  /** Switch the active study track (content scope); XP/streak are shared. */
  setTrack: (t: TrackId) => void;
  /** Add (or subtract) XP. label: undefined = plain toast, null = silent, string = toast subtitle. */
  addXp: (n: number, label?: string | null) => void;
  recordAnswer: (
    correct: boolean,
    conf: Conf,
    opts?: {
      combo?: number;
      stakes?: boolean;
      /** false = do not touch calibration (no confidence bet was placed) */
      calibrated?: boolean;
      /** false = the answer pays no XP (placement test) */
      xp?: boolean;
    },
  ) => number;
  awardCheckpoint: () => void;
  completeLesson: (id: string) => void;
  finishQuiz: (moduleId: string, scorePct: number, maxCombo: number) => void;
  completeLab: (id: string, xp: number) => void;
  /**
   * Record a supuesto attempt: keeps the best result per mode and, the first
   * time a mode is passed (grade >= 5), grants practical XP (kept apart from
   * xp). Returns the practical XP granted (0 if none).
   */
  finishSupuesto: (
    meta: SupuestoMeta,
    mode: SupuestoMode,
    r: { grade: number; auto: number },
  ) => number;
  finishBoss: (sectionId: string, scorePct: number) => boolean;
  recordExam: (r: ExamResult) => void;
  /** Record a placement attempt. Grants nothing — cashing in is a separate step. */
  finishPlacement: (blockId: string, correct: number, total: number) => PlacementResult;
  /** Cash in a passed block: convalidate the section's unstudied theory. */
  grantExemption: (blockId: string) => void;
  /** Undo a section's convalidation, leaving tombstones so sync respects it. */
  revokeExemption: (sectionId: string) => void;
  gradeCard: (id: string, grade: Grade) => void;
  resetAll: () => void;
  _check: () => void;
}

// Share the persisted allowlist with the explicit, offline profile export.
const profileState = (s: Store) => ({
  resetGeneration: s.resetGeneration,
  track: s.track,
  xp: s.xp,
  streak: s.streak,
  activity: s.activity,
  lessons: s.lessons,
  quizBest: s.quizBest,
  labs: s.labs,
  bosses: s.bosses,
  exams: s.exams,
  srs: s.srs,
  calibration: s.calibration,
  totals: s.totals,
  achievements: s.achievements,
  exempt: s.exempt,
  placement: s.placement,
  practical: s.practical,
  supuestos: s.supuestos,
  day: s.day,
});

export function serializeCurrentProfile(): string {
  const state = profileState(useStore.getState());
  const extra = exportBook(state.resetGeneration);
  // Detailed histories are compact to stay within the same 2 MiB limit.
  return JSON.stringify({ version: PROGRESS_VERSION, state, ...extra }, null, extra.actic ? 0 : 2);
}

export function restoreFreshProfile(raw: string): void {
  const { code, status } = useSyncStore.getState();
  saveProfileBackup(window.localStorage, profileState(useStore.getState()), !code && status === 'off', raw);
}

const persistedProfile = profileStorage();

export const hasLocalProfileConflict = () => persistedProfile.hasConflict(PROFILE_STORAGE_KEY);

export const useStore = create<Store>()(
  persist(
    (set, get) => ({
      ...initialState(),
      resetGeneration: 0,

      setTrack: (t) => set({ track: t }),

      addXp: (n, label) => {
        const s = get();
        const t = todayStr();
        const day = s.day.date === t ? { ...s.day } : freshDay(t);

        // streak upkeep — any tracked activity counts
        const streak = { ...s.streak };
        if (streak.lastDay !== t) {
          const diff = streak.lastDay ? dayDiff(streak.lastDay, t) : Infinity;
          if (diff === 1) {
            streak.current += 1;
          } else if (diff === 2 && streak.freezes > 0) {
            streak.freezes -= 1;
            streak.current += 1;
            toast({
              kind: 'info',
              icon: '🧊',
              title: 'Streak freeze usado',
              sub: 'Tu racha sobrevivió al día perdido',
            });
          } else {
            streak.current = 1;
          }
          streak.best = Math.max(streak.best, streak.current);
          streak.lastDay = t;
        }

        const before = levelInfo(s.xp).level;
        const xp = Math.max(0, s.xp + n);
        const after = levelInfo(xp).level;
        if (n > 0) day.xpEarned += n;
        const activity = {
          ...s.activity,
          [t]: (s.activity[t] ?? 0) + Math.max(0, n),
        };
        set({ xp, streak, day, activity });

        if (n !== 0 && label !== null) {
          toast({ kind: 'xp', title: '', amount: n, sub: label });
        }
        if (after > before) {
          toast({
            kind: 'level',
            icon: '🚀',
            title: `¡Nivel ${after}!`,
            sub: 'Sigue así, analista',
          });
        }
        get()._check();
      },

      recordAnswer: (correct, conf, opts = {}) => {
        const { combo = 0, stakes = true, calibrated = true, xp = true } = opts;
        const s = get();
        const t = todayStr();
        const day0 = s.day.date === t ? s.day : freshDay(t);
        const day = {
          ...day0,
          questions: day0.questions + 1,
          correct: day0.correct + (correct ? 1 : 0),
          highConfCorrect:
            day0.highConfCorrect + (correct && conf === 'high' ? 1 : 0),
        };
        const calibration = calibrated
          ? {
              ...s.calibration,
              [conf]: {
                n: s.calibration[conf].n + 1,
                c: s.calibration[conf].c + (correct ? 1 : 0),
              },
            }
          : s.calibration;
        const totals = {
          ...s.totals,
          questions: s.totals.questions + 1,
          correct: s.totals.correct + (correct ? 1 : 0),
          highConfCorrect:
            s.totals.highConfCorrect + (correct && conf === 'high' ? 1 : 0),
          maxCombo: Math.max(s.totals.maxCombo, combo),
        };
        set({ day, calibration, totals });

        let delta: number;
        if (!xp) {
          delta = 0; // placement: measured, not paid
        } else if (stakes) {
          delta = correct ? STAKES[conf].win : -STAKES[conf].lose;
          if (correct && combo >= 5) delta += 10;
          else if (correct && combo >= 3) delta += 5;
        } else {
          delta = correct ? 5 : 0; // exam mode: flat, no losses
        }
        get().addXp(delta, null); // addXp(0) still keeps the streak alive
        return delta;
      },

      awardCheckpoint: () => {
        const s = get();
        set({
          totals: { ...s.totals, checkpoints: s.totals.checkpoints + 1 },
        });
        get().addXp(XP.checkpoint, 'Checkpoint');
      },

      completeLesson: (id) => {
        const s = get();
        if (s.lessons[id]) return;
        const t = todayStr();
        const day0 = s.day.date === t ? s.day : freshDay(t);
        set({
          lessons: { ...s.lessons, [id]: true },
          day: { ...day0, lessons: day0.lessons + 1 },
        });
        get().addXp(XP.lesson, 'Lección completada');
      },

      finishQuiz: (moduleId, scorePct, maxCombo) => {
        const s = get();
        const prev = s.quizBest[moduleId] ?? -1;
        set({
          quizBest: {
            ...s.quizBest,
            [moduleId]: Math.max(prev, scorePct),
          },
          totals: {
            ...s.totals,
            maxCombo: Math.max(s.totals.maxCombo, maxCombo),
            perfectQuizzes:
              s.totals.perfectQuizzes + (scorePct === 100 ? 1 : 0),
          },
        });
        if (scorePct >= 80 && prev < 80) {
          get().addXp(XP.quizPass, 'Quiz superado');
        } else {
          get()._check();
        }
      },

      completeLab: (id, xp) => {
        const s = get();
        if (s.labs[id]) return;
        const t = todayStr();
        const day0 = s.day.date === t ? s.day : freshDay(t);
        set({
          labs: { ...s.labs, [id]: true },
          day: { ...day0, labs: day0.labs + 1 },
        });
        get().addXp(xp, 'Lab completado');
      },

      finishSupuesto: (meta, mode, r) => {
        const s = get();
        const entry = s.supuestos[meta.id] ?? {};
        const prev = entry[mode];
        const better =
          !prev || r.grade > prev.grade || (r.grade === prev.grade && r.auto > prev.auto);
        const best = better
          ? { grade: r.grade, auto: r.auto, at: new Date().toISOString(), version: meta.version }
          : prev;
        const key = `${meta.id}:${mode}`;
        const pays = r.grade >= 5 && !(key in s.practical);
        const xp = pays ? supuestoXp(meta, mode) : 0;
        const t = todayStr();
        const day0 = s.day.date === t ? s.day : freshDay(t);
        set({
          supuestos: { ...s.supuestos, [meta.id]: { ...entry, [mode]: best } },
          ...(pays
            ? {
                practical: { ...s.practical, [key]: xp },
                day: { ...day0, labs: day0.labs + 1 },
              }
            : {}),
        });
        if (pays) {
          toast({
            kind: 'info',
            icon: '🛠️',
            title: `+${xp} XP práctico`,
            sub: 'Supuesto aprobado',
          });
        }
        get()._check();
        return xp;
      },

      finishBoss: (sectionId, scorePct) => {
        const s = get();
        const prev = s.bosses[sectionId] ?? 0;
        set({
          bosses: { ...s.bosses, [sectionId]: Math.max(prev, scorePct) },
        });
        const defeated = scorePct >= 80;
        if (defeated && prev < 80) {
          const st = get().streak;
          set({ streak: { ...st, freezes: Math.min(3, st.freezes + 1) } });
          toast({
            kind: 'info',
            icon: '🧊',
            title: '+1 Streak freeze',
            sub: 'Recompensa por derrotar al boss',
          });
          get().addXp(XP.boss, 'Boss derrotado');
        } else {
          get()._check();
        }
        return defeated;
      },

      recordExam: (r) => {
        const s = get();
        if (r.track === 'actic' && s.exams.some(e => e.track === 'actic' && e.date === r.date)) return;
        set({ exams: [...s.exams, r] });
        // Keep a record of abandoned ACTIC simulations without granting
        // a streak, points or achievements for a completely blank paper.
        if (r.track === 'actic' && r.blank === r.total) return;
        const passed = r.pct >= (COURSE_CATALOG[r.track]?.exam.passPct ?? 75);
        get().addXp(
          passed ? XP.examPass : XP.examTry,
          passed ? 'Por superar el simulacro' : 'Por realizar el intento',
        );
      },

      finishPlacement: (blockId, correct, total) => {
        const s = get();
        const block = placementBlockById(blockId);
        if (!block) {
          throw new Error(`unknown placement block: ${blockId}`);
        }
        const track = trackOf(block.sectionId);
        const r = gradePlacement(
          blockId,
          block.sectionId,
          track,
          correct,
          total,
          new Date().toISOString(),
        );
        const first = !s.placement.some((p) => p.track === track);
        set({ placement: [...s.placement, r] });
        if (first) get().addXp(XP.placement, 'Prueba de nivel');
        else get()._check();
        return r;
      },

      grantExemption: (blockId) => {
        const s = get();
        const block = placementBlockById(blockId);
        if (!block) return;
        // Any passing attempt can be cashed in, not only the most recent one.
        // The spec lets a learner pass and then choose to study the section
        // anyway; if they change their mind and retake the block worse, the
        // pass they already earned must still be spendable. The best pass wins,
        // so a later, weaker retake never drags the exemption score down.
        const best = s.placement.reduce<PlacementResult | null>(
          (acc, p) =>
            p.blockId === blockId && p.passed && (!acc || p.pct > acc.pct)
              ? p
              : acc,
          null,
        );
        if (!best) return;
        const ids = modulesOf(block.sectionId).map((m) => m.id);
        const added = exemptionsFor(
          ids,
          s.lessons,
          blockId,
          best.pct,
          new Date().toISOString(),
        );
        if (Object.keys(added).length === 0) return;
        set({ exempt: { ...s.exempt, ...added } });
        toast({
          kind: 'info',
          icon: '⏩',
          title: 'Sección convalidada',
          sub: `${Object.keys(added).length} lecciones dadas por vistas`,
        });
        get()._check();
      },

      revokeExemption: (sectionId) => {
        const s = get();
        const ids = modulesOf(sectionId).map((m) => m.id);
        const undone = revocationsFor(s.exempt, ids, new Date().toISOString());
        if (Object.keys(undone).length === 0) return;
        set({ exempt: { ...s.exempt, ...undone } });
      },

      gradeCard: (id, grade) => {
        const s = get();
        const t = todayStr();
        const prevCs = s.srs[id];
        const isNew = !prevCs;
        const cs = review(prevCs, grade, t);
        const day0 = s.day.date === t ? s.day : freshDay(t);
        set({
          srs: { ...s.srs, [id]: cs },
          day: {
            ...day0,
            cards: day0.cards + 1,
            newCards: day0.newCards + (isNew ? 1 : 0),
          },
          totals: { ...s.totals, cards: s.totals.cards + 1 },
        });
        get().addXp(XP.card, null);
      },

      resetAll: () => {
        const previous = get();
        const resetGeneration = Math.max(Date.now(), previous.resetGeneration + 1);
        const next = { ...initialState(), track: previous.track, resetGeneration };
        // A confirmed reset must still refer to the current saved profile. Do
        // not clear other local study data if that profile cannot be committed.
        const browser = typeof window !== 'undefined';
        if (browser && !persistedProfile.commitReset(PROFILE_STORAGE_KEY, {
          state: profileState({ ...previous, ...next }), version: PROGRESS_VERSION,
        })) return;
        set(next);
        if (browser && !persistedProfile.isCurrent(PROFILE_STORAGE_KEY)) {
          // A different snapshot arrived during the non-atomic local write.
          // Keep the memory copy exportable and leave the workbooks untouched.
          set(previous);
          return;
        }
        const sync = useSyncStore.getState();
        if (sync.code) sync.disconnect();
        clearLabWorkbooks();
        clearExamDrafts();
        clearBook(resetGeneration);
        try {
          if (typeof window !== 'undefined') window.localStorage.setItem(PROFILE_RESET_STORAGE_KEY, String(resetGeneration));
        } catch { /* The main profile is already reset; other tabs still refuse stale writes. */ }
      },

      _check: () => {
        // --- daily quests ---
        const s = get();
        const quests = questsForDate(s.day.date);
        let day = s.day;
        let questsDone = s.totals.questsDone;
        let bonus = 0;
        let changed = false;
        for (const q of quests) {
          if (!day.questsAwarded.includes(q.id) && day[q.counter] >= q.target) {
            if (!changed) {
              day = { ...day, questsAwarded: [...day.questsAwarded] };
              changed = true;
            }
            day.questsAwarded.push(q.id);
            questsDone += 1;
            bonus += q.xp;
            toast({
              kind: 'quest',
              icon: q.icon,
              title: 'Misión diaria completada',
              sub: `${q.title} · +${q.xp} XP`,
            });
          }
        }
        if (
          changed &&
          quests.every((q) => day.questsAwarded.includes(q.id)) &&
          !day.questsAwarded.includes('daily-all')
        ) {
          day.questsAwarded.push('daily-all');
          bonus += DAILY_ALL_BONUS;
          toast({
            kind: 'quest',
            icon: '🏅',
            title: '¡Las 3 misiones del día!',
            sub: `Bonus +${DAILY_ALL_BONUS} XP`,
          });
        }
        if (changed) {
          set({ day, totals: { ...get().totals, questsDone } });
        }
        if (bonus > 0) get().addXp(bonus, null);

        // --- achievements ---
        for (const a of ACHIEVEMENTS) {
          const cur = get();
          if (!cur.achievements[a.id] && a.test(cur)) {
            set({
              achievements: {
                ...cur.achievements,
                [a.id]: new Date().toISOString(),
              },
            });
            toast({
              kind: 'ach',
              icon: a.icon,
              title: `Logro: ${a.title}`,
              sub: `${a.desc} · +${a.xp} XP`,
            });
            get().addXp(a.xp, null);
          }
        }
      },
    }),
    {
      name: PROFILE_STORAGE_KEY,
      storage: persistedProfile,
      version: PROGRESS_VERSION,
      migrate: (persisted, version) =>
        migrateProgress(persisted, version) as Store,
      partialize: profileState,
    },
  ),
);

/** Rehydrate the current local save when another tab confirms a profile reset. */
export function receiveProfileReset(notice: string | null) {
  const generation = Number(notice);
  if (!Number.isSafeInteger(generation) || generation <= useStore.getState().resetGeneration) return;
  // Read the latest state. New study or a reconnection may follow the reset
  // before a suspended tab receives its notification.
  void useSyncStore.persist?.rehydrate();
  void useStore.persist?.rehydrate();
  if (useStore.getState().resetGeneration < generation) {
    // A stale tab wrote back its pre-reset copy or storage is unavailable.
    useSyncStore.getState().disconnect();
    useStore.setState({ ...initialState(), track: useStore.getState().track, resetGeneration: generation });
  }
}

export function reconcilePersistedReset() {
  try { receiveProfileReset(readProfileResetNotice()); }
  catch { /* Storage can be disabled. */ }
}

if (typeof window !== 'undefined') {
  window.addEventListener('storage', (event) => {
    if (event.key === PROFILE_RESET_STORAGE_KEY) receiveProfileReset(event.newValue);
  });
  window.addEventListener('pageshow', reconcilePersistedReset);
}

export { migrateProgress } from './progressSnapshot';
