/**
 * Sections outside the exam path: never suggested as "next lesson" and never
 * counted in readiness; their quizzes never enter the mock exam. Today only
 * the SY0-801 novelties (sp7).
 */
export const OPTIONAL_SECTIONS: readonly string[] = ['sp7'];
export const isOptionalSection = (sectionId: string): boolean =>
  OPTIONAL_SECTIONS.includes(sectionId);
