/** Kept apart from examDraft.ts so the profile store can clear attempts without loading the notebook. */
export const EXAM_DRAFT_PREFIX = 'alertopolis:exam:v1:';

/** Profile reset: every paused attempt belongs to the progress being erased. */
export function clearExamDrafts(): void {
  try {
    for (const track of ['gcti', 'secplus', 'opo']) globalThis.localStorage?.removeItem(EXAM_DRAFT_PREFIX + track);
  } catch { /* Storage is unavailable: there is nothing to clear. */ }
}
