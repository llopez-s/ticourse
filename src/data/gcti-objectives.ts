export type GctiObjectiveId =
  | 'GCTI-1'
  | 'GCTI-2'
  | 'GCTI-3'
  | 'GCTI-4'
  | 'GCTI-5'
  | 'GCTI-6'
  | 'GCTI-7'
  | 'GCTI-8'
  | 'GCTI-9';

/** The nine official GIAC GCTI objectives (giac.org, consulted 2026-11-30). */
export const GCTI_OBJECTIVES: { id: GctiObjectiveId; title: string }[] = [
  { id: 'GCTI-1', title: 'Analysis of Intelligence' },
  { id: 'GCTI-2', title: 'Campaigns and Attribution' },
  { id: 'GCTI-3', title: 'Collecting and Storing Data Sets' },
  { id: 'GCTI-4', title: 'Intelligence Application' },
  { id: 'GCTI-5', title: 'Intelligence Fundamentals' },
  { id: 'GCTI-6', title: 'Kill Chain, Diamond Model, and Courses of Action Matrix' },
  { id: 'GCTI-7', title: 'Malware as a Collection Source' },
  { id: 'GCTI-8', title: 'Pivoting' },
  { id: 'GCTI-9', title: 'Sharing Intelligence' },
];
