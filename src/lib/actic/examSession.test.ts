import { afterEach, describe, expect, it, vi } from 'vitest';
import { initialBook, validClosedBook, type ExamDraft } from './book';
import { bankOf, endAt, grade, startDraft } from './exam';
import { dispatchExam } from './examSession';
import { passAlignedPercentage, type Activity } from './assessment';
import { clearBook, readBook, updateBook } from './storage';
import { record } from './progress';

const { recordExam } = vi.hoisted(() => ({ recordExam: vi.fn() }));
vi.mock('../store', () => ({ useStore: { getState: () => ({ resetGeneration: 0, recordExam }) } }));

// Synthetic quota-shaped activities, with repeated objectives to exercise the
// minimum-per-objective evidence rule without importing a published exam bank.
const kinds = ['boolean', 'single', 'single', 'multiple', 'multiple', 'group', 'pair', 'relation', 'matrix', 'gaps', 'order', 'steps'] as const;
const bank = bankOf('A', [1, 2, 3, 4, 5].flatMap(area => kinds.map((kind, i): Activity => ({
  kind,
  indicator: `${area}.1.${i % 2 + 1}`,
  prompt: `Fixture ${area}-${i}`,
  why: 'Fixture',
  rows: [{ label: 'Decision', options: ['A', 'B', 'C'], correct: kind === 'order' ? [0, 1, 2] : [0] }],
}))));
function open(draft: ExamDraft) {
  const data = new Map<string, string>();
  vi.stubGlobal('window', { localStorage: {
    getItem: (key: string) => data.get(key) ?? null,
    setItem: (key: string, value: string) => data.set(key, value),
    removeItem: (key: string) => data.delete(key),
  } });
  clearBook(0);
  expect(updateBook(0, () => ({ ...initialBook(), active: draft }))).toBe(true);
  return readBook(0).book.active!;
}
afterEach(() => { clearBook(0); vi.unstubAllGlobals(); recordExam.mockClear(); });

const attempt = () => startDraft(bank, 'A', [], 'fixture', 100, 1_000)!;
const correct = { picks: [[0]], tries: [1] };
const wrong = { picks: [[1]], tries: [1] };

describe('Tancament del simulacre i projecció del resultat', () => {
  it('uses the same weighted answers for the history, shared profile and weakest objective; closes once', () => {
    const d = attempt();
    // Select two independent single-answer rows with the same objective.
    const matching = d.ids.map((id, i) => ({ id, i })).filter(({ id }) => bank[id].kind === 'single');
    const one = matching[0].i;
    const two = d.ids.findIndex((id, i) => i !== one && bank[id].indicator === bank[d.ids[one]].indicator && bank[id].kind !== 'order' && bank[id].kind !== 'steps');
    const visible = open({ ...d, cursor: one, saved: { [two]: wrong }, edit: correct });
    const expected = grade(bank, { ...visible, saved: { [two]: wrong, [one]: correct } });
    expect(expected).toMatchObject({ earned: 8, perfect: 1, blank: 58 });
    const closed = dispatchExam(bank, visible, { type: 'finish' }, 2_000)!;
    const book = readBook(0).book;
    expect(book.active).toBeUndefined();
    expect(book.history).toEqual([closed]);
    expect(closed).toMatchObject({ id: d.id, points: 8, end: 'manual', closed: 2_000 });
    expect(validClosedBook(book)).toBe(true);
    expect(recordExam).toHaveBeenCalledOnce();
    expect(recordExam).toHaveBeenCalledWith(expect.objectContaining({
      track: 'actic', pct: passAlignedPercentage(expected.earned, 570), correct: 1, wrong: 1, blank: 58, total: 60,
    }));
    const code = bank[d.ids[one]].indicator;
    expect(record(book, code)?.recent).toEqual([{
      activity: 'exam-fixture', time: 2_000, score: 0, source: 'exam', helped: false, attempt: 1, version: 1,
    }]);
    expect(record(book, code)?.independent).toBe(0);
    expect(dispatchExam(bank, visible, { type: 'finish' }, 2_001)).toBeUndefined();
    expect(readBook(0).book).toBe(book);
    expect(recordExam).toHaveBeenCalledTimes(1);
  });

  it('grants credit for a fully solved objective on the same recorded exam closure', () => {
    const d = attempt();
    const code = '1.1.1';
    const answers = d.ids.flatMap((id, i) => {
      const task = bank[id];
      return task.indicator === code ? [[i, { picks: task.rows.map((row) => row.correct), tries: task.kind === 'steps' ? task.rows.map(() => 1) : [] }]] as const : [];
    });
    const [cursor, edit] = answers[0];
    const visible = open({ ...d, cursor, edit, saved: Object.fromEntries(answers.slice(1)) });
    expect(dispatchExam(bank, visible, { type: 'finish' }, 2_000)).toBeDefined();
    const book = readBook(0).book;
    expect(book.selections).toEqual({ 'proven-1.1.1': [1] });
    expect(record(book, code)?.recent[0].score).toBe(1);
    expect(recordExam).toHaveBeenCalledOnce();
  });

  it('does not score an unregistered edit at the deadline or create evidence from an empty form', () => {
    const d = attempt();
    const visible = open({ ...d, edit: correct });
    const closed = dispatchExam(bank, visible, { type: 'tick' }, endAt(d) + 10_000)!;
    expect(closed).toMatchObject({ points: 0, end: 'timeout', closed: endAt(d) });
    expect(readBook(0).book.evidence).toEqual({});
    expect(recordExam).toHaveBeenCalledWith(expect.objectContaining({ pct: 0, blank: 60, correct: 0, wrong: 0 }));
    expect(dispatchExam(bank, visible, { type: 'finish' }, endAt(d) + 10_001)).toBeUndefined();
    expect(recordExam).toHaveBeenCalledTimes(1);
  });
});
