/**
 * One slot of the final Security+ forms. Each of the three cases (forms A, B, C) is a complete
 * item with its OWN four options, so a learner who sat A and B cannot answer C by elimination.
 * Options: English labels in semantic order (question() rotates them by id); reasons in Spanish.
 */
export interface ExamCase { prompt: string; options: string[]; reasons: string[]; answers: number[] }
export interface ExamSeed { objective: string; cases: ExamCase[]; multiple?: boolean }
export const c = (prompt: string, options: string[], reasons: string[], answers: number[]): ExamCase =>
  ({ prompt, options, reasons, answers });
export const seed = (objective: string, cases: ExamCase[]): ExamSeed => ({ objective, cases });
export const multi = (objective: string, cases: ExamCase[]): ExamSeed => ({ objective, cases, multiple: true });
