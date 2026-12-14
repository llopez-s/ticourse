import type { ReviewOverlay } from './types';

/** GCTI s4 «Análisis»: objectives for questions without them, headings and missing per-option feedback. */
export const GCTI_S4_REVIEW: ReviewOverlay = {
  // s4m1 — Sesgos cognitivos del analista (no headings in the lesson)
  s4m1q1: { objectives: ['GCTI-1'] },
  s4m1q2: { objectives: ['GCTI-1'] },
  s4m1q3: { objectives: ['GCTI-1'] },
  s4m1q4: { objectives: ['GCTI-1'] },
  s4m1q5: { objectives: ['GCTI-1'] },
  s4m1q6: { objectives: ['GCTI-1'] },

  // s4m2 — Falacias lógicas aplicadas a CTI (no headings in the lesson)
  s4m2q1: { objectives: ['GCTI-1'] },
  s4m2q2: { objectives: ['GCTI-1'] },
  s4m2q3: { objectives: ['GCTI-1'] },
  s4m2q4: { objectives: ['GCTI-1'] },
  s4m2q5: { objectives: ['GCTI-1'] },
  s4m2q6: { objectives: ['GCTI-1'] },

  // s4m3 — Técnicas estructuradas y ACH
  s4m3q1: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },
  s4m3q2: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },
  s4m3q3: { objectives: ['GCTI-1'] },
  s4m3q4: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },
  s4m3q6: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },
  s4m3q7: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },
  s4m3q8: { objectives: ['GCTI-1'], heading: 'La matriz, leída' },
  s4m3q9: { objectives: ['GCTI-1'] },
  s4m3q10: { objectives: ['GCTI-1'], heading: 'Analysis of Competing Hypotheses (ACH)' },

  // s4m4 — Clustering, activity groups y el zoo de nombres
  s4m4q1: { objectives: ['GCTI-2'] },
  s4m4q2: { objectives: ['GCTI-2'] },
  s4m4q3: { objectives: ['GCTI-2'] },
  s4m4q4: { objectives: ['GCTI-2'] },
  s4m4q5: { objectives: ['GCTI-2'] },
  s4m4q9: { objectives: ['GCTI-2'] },
  s4m4q10: { objectives: ['GCTI-2'] },

  // s4m5 — Campañas y niveles de atribución
  s4m5q1: { objectives: ['GCTI-2'], heading: 'La escalera de evidencia' },
  s4m5q2: { objectives: ['GCTI-2'], heading: 'La escalera de evidencia' },
  s4m5q4: { objectives: ['GCTI-2'] },
  s4m5q5: { objectives: ['GCTI-2'], heading: 'False flags' },
  s4m5q6: { objectives: ['GCTI-2'] },
  s4m5q7: { objectives: ['GCTI-2'], heading: 'Campaña vs. intrusion set, formalizado' },
  s4m5q8: {
    why: [
      'Passive DNS and certificate history map the infrastructure in more detail, so this is tempting. It still describes which hosts acted, the machine level, and says nothing about the people at the keyboard.',
      'The step from machines to operators asks who typed, and that surfaces through human mistakes: a personal account opened from the C2 VPN, an alias reused from an old forum, habits that persist across operations.',
      "Extra hashes and IPs from partners widen coverage of the same intrusion set and help detection. Climbing a rung needs a different kind of evidence, and a bigger feed is more of the technical kind already in hand.",
      'Behavioral traces show what each sample does and support detection and clustering by capability. A sandbox observes code running, so the result stays at the tooling level unless a sample happens to carry a human slip.',
    ],
    objectives: ['GCTI-2'],
    heading: 'La escalera de evidencia',
  },
  s4m5q9: { objectives: ['GCTI-2'], heading: 'La escalera de evidencia' },
  s4m5q10: { objectives: ['GCTI-2'], heading: 'Campaña vs. intrusion set, formalizado' },
};
