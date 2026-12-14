import type { ReviewOverlay } from './types';

/** GCTI s5 «Diseminación»: objectives for questions without them, headings and missing per-option feedback. */
export const GCTI_S5_REVIEW: ReviewOverlay = {
  // s5m1 — Productos de inteligencia por audiencia
  s5m1q1: { objectives: ['GCTI-9'] },
  s5m1q2: { objectives: ['GCTI-9'] },
  s5m1q3: { objectives: ['GCTI-4'] },
  s5m1q4: { objectives: ['GCTI-9'] },
  s5m1q5: { objectives: ['GCTI-9'] },
  s5m1q6: { objectives: ['GCTI-9'] },
  s5m1q7: { objectives: ['GCTI-9'], heading: 'Un producto sobre el papel: el flash alert' },
  s5m1q8: { objectives: ['GCTI-9'], heading: 'Un producto sobre el papel: el flash alert' },
  s5m1q9: { objectives: ['GCTI-9'], heading: 'Un producto sobre el papel: el flash alert' },
  s5m1q10: { objectives: ['GCTI-9'] },

  // s5m2 — Escribir inteligencia: BLUF y lenguaje estimativo
  s5m2q1: { objectives: ['GCTI-9'] },
  s5m2q2: { objectives: ['GCTI-1'], heading: 'Lenguaje estimativo (ICD 203)' },
  s5m2q3: { objectives: ['GCTI-1'], heading: 'Lenguaje estimativo (ICD 203)' },
  s5m2q4: { objectives: ['GCTI-1'], heading: 'Lenguaje estimativo (ICD 203)' },
  s5m2q5: { objectives: ['GCTI-1'], heading: 'Lenguaje estimativo (ICD 203)' },
  s5m2q6: { objectives: ['GCTI-1'] },

  // s5m3 — Diseminación técnica: IOCs, reglas y TLP aplicado
  s5m3q1: { objectives: ['GCTI-9'] },
  s5m3q2: { objectives: ['GCTI-9'] },
  s5m3q3: { objectives: ['GCTI-9'] },
  s5m3q4: { objectives: ['GCTI-4'] },
  s5m3q5: { objectives: ['GCTI-9'] },
  s5m3q6: { objectives: ['GCTI-9'], heading: 'STIX/TAXII: el indicador empaquetado' },
  s5m3q7: {
    why: [
      'Blocking known C2 domains is quick and worth doing, which is why it tempts. This actor replaces its domains every week, so each entry protects for days and the list is always chasing the next rotation.',
      'A hash identifies one exact build. Because every payload is recompiled, yesterday\'s hash never returns, and a daily feed only records samples that have already been used.',
      'This keys on the one habit the actor keeps. OriginalFileName comes from the PE header, so the rule recognises certutil under any on-disk name, and it survives rotation of domains, hashes and file names.',
      'A ban would stop the staging step, but it is a blunt control and adds no detection: certutil has legitimate administrative uses that would break, and the rule can single out the renamed copy without that cost.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Sigma: el comportamiento en los logs',
  },
  s5m3q8: { objectives: ['GCTI-9'], heading: 'STIX/TAXII: el indicador empaquetado' },
  s5m3q9: {
    why: [
      'This describes the Image field, which holds the path on disk and does change with a rename. OriginalFileName is a different field, and the rule uses Image only to exclude certutil running under its legitimate name.',
      'The value is stored in the PE header of the binary, so a copy called wcssvc.exe still reports CertUtil.exe. That is why the rule selects on the real identity of the file and not on its path.',
      'The rule reads the process_creation log source, where the event carries OriginalFileName alongside the image path. The lesson ties the match to that field, with no dependence on a sandbox run.',
      'Sigma evaluates log events and YARA scans file or memory content; they work separately. The event already includes the PE-header name, so no file scan is needed for the selection to match.',
    ],
    objectives: ['GCTI-4'],
    heading: 'Sigma: el comportamiento en los logs',
  },
  s5m3q10: { objectives: ['GCTI-9'], heading: 'STIX/TAXII: el indicador empaquetado' },

  // s5m4 — Casos históricos: de MOONLIGHT MAZE a APT10
  s5m4q1: { objectives: ['GCTI-4'], heading: 'MOONLIGHT MAZE (años 90)' },
  s5m4q2: { objectives: ['GCTI-2'], heading: 'APT1 (informe Mandiant, 2013)' },
  s5m4q3: { objectives: ['GCTI-4'], heading: 'Sony Pictures / Lazarus (2014)' },
  s5m4q4: { objectives: ['GCTI-2'], heading: 'Sony Pictures / Lazarus (2014)' },
  s5m4q5: { objectives: ['GCTI-4'], heading: 'APT10 / Cloud Hopper (2016–2018)' },
  s5m4q6: { objectives: ['GCTI-2'], heading: 'Los cinco casos, lado a lado' },
  s5m4q7: { objectives: ['GCTI-4'], heading: 'DNC / APT28 y APT29 (2016)' },
  s5m4q8: { objectives: ['GCTI-2'], heading: 'APT1 (informe Mandiant, 2013)' },
  s5m4q9: { objectives: ['GCTI-2'], heading: 'Los cinco casos, lado a lado' },
  s5m4q10: { objectives: ['GCTI-2'], heading: 'DNC / APT28 y APT29 (2016)' },

  // s5m5 — Feedback, métricas y madurez del equipo (its headings belong to the hunting capsule)
  s5m5q1: { objectives: ['GCTI-4'] },
  s5m5q2: { objectives: ['GCTI-4'] },
  s5m5q3: { objectives: ['GCTI-4'] },
  s5m5q4: { objectives: ['GCTI-4'] },
  s5m5q5: { objectives: ['GCTI-4'] },
  s5m5q6: { objectives: ['GCTI-4'] },
};
