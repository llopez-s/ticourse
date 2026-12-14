import { create } from 'zustand';
import { freshLearning, importLearning, mergeLocalLearning, parseLearning, LEARNING_KEY, type LearningSnapshot } from './securityLearning';

interface LearningStore {
    snapshot: LearningSnapshot;
    error: string;
    unsaved: boolean;
    canRetry: boolean;
    update: (fn: (s: LearningSnapshot) => LearningSnapshot) => void;
    importFile: (raw: unknown) => void;
    refresh: () => void;
}

const temporary = 'Cambios solo en esta pestaña. Libera espacio y reintenta el guardado o exporta desde Mi cuaderno antes de recargar o cerrar.';
const conflict = 'El cuaderno guardado ha cambiado. Conservamos tus cambios en esta pestaña. Exporta desde Mi cuaderno antes de recargar o cerrar.';
const unavailable = 'No se pudo leer el cuaderno. Los cambios se mantienen solo en esta pestaña. Exporta desde Mi cuaderno antes de recargar o cerrar.';

function read() {
    try {
        const raw = localStorage.getItem(LEARNING_KEY);
        return { raw, snapshot: parseLearning(raw) };
    } catch {
        return null;
    }
}

export function createLearningStore() {
    const initial = read();
    // Only retry a failed write against the exact copy it was based on.
    // Never merge an older disk answer over a pending answer in memory.
    let base = initial?.raw;
    let pending = false;
    return create<LearningStore>((set, get) => ({
        snapshot: initial?.snapshot ?? freshLearning(),
        unsaved: false,
        canRetry: false,
        error: initial ? '' : unavailable,
        update: (fn) => {
            const disk = read();
            const changed = disk && disk.raw !== base;
            const blocked = !disk || base === undefined ? unavailable
                : changed && (pending || disk.raw === null) ? conflict : '';
            const current = get().snapshot;
            const snapshot = fn(disk && changed && !blocked ? mergeLocalLearning(current, disk.snapshot) : current);
            pending = true;
            if (disk && !blocked) {
                base = disk.raw;
                try {
                    const raw = JSON.stringify(snapshot);
                    localStorage.setItem(LEARNING_KEY, raw);
                    base = raw;
                    pending = false;
                } catch {
                    // The next edit or explicit retry will include all pending changes.
                }
            }
            set({ snapshot, unsaved: pending, canRetry: pending && base !== undefined && blocked !== conflict, error: blocked || (pending ? temporary : '') });
        },
        importFile: (raw) => get().update(s => importLearning(s, raw)),
        refresh: () => {
            const disk = read();
            if (!disk || base === undefined) return set({error: unavailable});
            if (disk.raw === base) return;
            if (pending || disk.raw === null) return set({error: conflict, canRetry: false});
            base = disk.raw;
            set(s => ({snapshot: mergeLocalLearning(s.snapshot, disk.snapshot), error: ''}));
        },
    }));
}

export const useSecurityLearning = createLearningStore();
if (typeof window !== 'undefined') window.addEventListener('storage', event => {
    if (event.key === LEARNING_KEY || event.key === null) useSecurityLearning.getState().refresh();
});

if (typeof window !== 'undefined') {
    const warn = (event: BeforeUnloadEvent) => {
        event.preventDefault();
        event.returnValue = true;
    };
    useSecurityLearning.subscribe(({ unsaved }, previous) => {
        if (unsaved === previous.unsaved) return;
        if (unsaved) window.addEventListener('beforeunload', warn);
        else window.removeEventListener('beforeunload', warn);
    });
}
