import { build } from 'esbuild';
import { fileURLToPath } from 'node:url';
import { readFile, writeFile } from 'node:fs/promises';
import { strict as assert } from 'node:assert';

// This export list is for offline audits and browser test fixtures only. Do
// not import it from the Vite plugin or the runtime catalog.
const root = fileURLToPath(new URL('../../', import.meta.url));
const symbols = [
  ['curriculum', 'MISSIONS, DISTRICTS, SYLLABUS'],
  ['diagnosis', 'DIAGNOSIS'],
  ['extendedDiagnosis', 'EXTENDED_DIAGNOSIS'],
  ['secondChecks', 'SECOND_CHECKS'],
  ['support', 'SUPPORT'],
  ['cases', 'loadStations'],
  ['materials', 'materials, worksheet, resourceUrl'],
  ['challenges', 'CHALLENGES, TIMES'],
  ['calendar', 'WEEKS, allocation'],
  ['simulations', 'labs'],
  ...Array.from('ABXYZ', (letter) => ['exams/exam' + letter, 'default as ' + letter]),
];
export const acticExports = symbols
  .map(([path, names]) => 'export {' + names + "} from './src/data/actic/" + path + "';")
  .join('\n');
export async function readActic() {
  const { outputFiles } = await build({
    absWorkingDir: root,
    stdin: { contents: acticExports, resolveDir: root, loader: 'ts' },
    bundle: true,
    platform: 'node',
    format: 'esm',
    write: false,
  });
  return import('data:text/javascript;base64,' + Buffer.from(outputFiles[0].text).toString('base64'));
}

function table(columns, rows) {
  const line = (cells) => '| ' + cells.map((c) => String(c).replaceAll('|', '\\|')).join(' | ') + ' |';
  return [line(columns), line(columns.map(() => '---')), ...rows.map(line), ''];
}
export async function inventory(data, write = false) {
  const {
    MISSIONS,
    DISTRICTS,
    SYLLABUS,
    DIAGNOSIS,
    EXTENDED_DIAGNOSIS,
    SECOND_CHECKS,
    SUPPORT,
    loadStations,
    materials,
    CHALLENGES,
    TIMES,
    WEEKS,
    allocation,
    labs,
    A,
    B,
    X,
    Y,
    Z,
  } = data;
  const bank = [A, B, X, Y, Z].flat();
  const stations = Object.assign({}, ...(await Promise.all(Object.values(loadStations).map((get) => get()))));
  const aims = MISSIONS.flatMap((m) => m.aims);
  const outcomes = aims.flatMap((a) => a.outcomes);
  const files = Object.values(materials).flatMap((d) => d.files);
  const numberOf = (obj) => Object.keys(obj).length;
  const byType = (code) => outcomes.filter((o) => o.type === code).length;
  const ai = outcomes.filter((o) => o.ai).length;
  const minutes = WEEKS.reduce((s, [, work, review]) => s + work + review, 0);
  assert.deepEqual(
    [MISSIONS.length, aims.length, outcomes.length, byType('P'), byType('A'), byType('C'), ai, minutes],
    [19, 70, 208, 150, 53, 5, 20, 3600],
  );
  assert.deepEqual(
    [A.length, B.length, X.length, Y.length, Z.length, new Set(bank.map((t) => t.prompt)).size],
    [60, 60, 60, 60, 60, 300],
  );
  const diagnostic = [...DIAGNOSIS, ...EXTENDED_DIAGNOSIS];
  assert.deepEqual([DIAGNOSIS.length, EXTENDED_DIAGNOSIS.length], [15, 55]);
  assert.deepEqual(diagnostic.map((t) => t.indicator).sort(), aims.map((a) => a.code).sort());
  assert.deepEqual(SECOND_CHECKS.map((t) => t.indicator).sort(), aims.map((a) => a.code).sort());
  assert.equal(new Set([...diagnostic, ...SECOND_CHECKS, ...bank].map((t) => t.prompt)).size, 440);
  const lines = [
    '# ACTIC avançat a Alertópolis',
    '',
    '## Matriu de cobertura del currículum 2026',
    '',
    'Les ' +
      MISSIONS.length +
      ' missions treballen ' +
      aims.length +
      ' indicadors i ' +
      outcomes.length +
      ' resultats de nivell 3. Els descriptors són adaptacions didàctiques. L’última xifra de cada resultat és un ordinal intern. El codi d’un indicador porta el nivell per distingir-lo dels codis homònims de reforç.',
    '',
    'Els ' +
      byType('P') +
      ' procediments (P), ' +
      byType('A') +
      ' actituds (A) i ' +
      byType('C') +
      ' coneixements (C) inclouen ' +
      ai +
      ' resultats amb IA explícita. Les columnes A, B i Extra de les taules d’indicadors compten activitats reservades amb aquest objectiu principal. La diagnosi, les missions i els reptes tenen exercicis propis.',
    '',
    'Consulta el [currículum ampliat](' +
      SYLLABUS +
      '#page=43), la [matriu oficial](https://actic.gencat.cat/web/.content/01_informacio/documents/arxius/Continguts_2026_definitiu.pdf#page=5) i l’[esmena sobre 4.5.5](https://dogc.gencat.cat/ca/document-del-dogc?documentId=1050424).',
    '',
    '### Dedicació',
    '',
    ...table(
      ['Districte', 'Missions', 'Demostració (min)', 'Amb guia (min)', 'Autonomia (min)', 'Repte (min)'],
      DISTRICTS.map((d) => {
        const ms = MISSIONS.filter((m) => m.sectionId === d.id);
        return [
          d.name,
          ms.length,
          ...[0, 1, 2].map((n) => ms.reduce((s, m) => s + allocation(m.id, m.minutes)[n], 0)),
          TIMES.reduce((x, y) => x + y),
        ];
      }),
    ),
    'La pauta de ' +
      minutes / 60 +
      ' hores inclou 1 h d’acollida, 36 h de missions, 10 h de reptes, 8 h de repàs i 5 h per a dues proves amb revisió. El temps real depèn del ritme i del suport. Els fitxers i les proves addicionals són opcionals.',
    '',
    '### Activitats reservades per format',
    '',
    ...table(
      ['Format', 'A', 'B', 'Extra', 'Total'],
      Object.entries({
        boolean: 'Cert o fals',
        single: 'Tria simple',
        multiple: 'Tria múltiple',
        group: 'Agrupació',
        pair: 'Aparellament',
        relation: 'Relació simple',
        matrix: 'Relació múltiple',
        gaps: 'Completar buits',
        order: 'Ordenació',
        steps: 'Simulació per passos',
      }).map(([k, label]) => [
        label,
        ...[A, B, [...X, ...Y, ...Z], bank].map((p) => p.filter((t) => t.kind === k).length),
      ]),
    ),
    '### Guia de lectura',
    '',
    'Cada objectiu enllaça amb la pàgina corresponent de la font. El treball del bloc passa per una demostració, una pràctica guiada i dos casos autònoms alternatius. Al full de reserves la configuració i l’arribada de files generen més llistes de prova. L’evidència personal es consulta a la llibreta del curs. Un fitxer autoavaluat no atorga autonomia.',
    '',
  ];
  const pilot = [
    'Normalitza la caixa i els espais dels dos camps abans de comparar.',
    'Compara la parella de persona i torn i conserva la primera coincidència.',
    'Retén dades incompletes i comprova que la regla també cobreix la fila afegida.',
  ];
  for (const m of MISSIONS) {
    const support = SUPPORT[m.code];
    lines.push(
      '## ' + m.code + ' · ' + m.title,
      '',
      m.goal,
      '',
      '**Simulador** · ' +
        m.simulation +
        '. **Reforç** · [N2/' +
        support.code +
        '](' +
        SYLLABUS +
        '#page=' +
        support.page +
        '). **Entrada** · `#/learn/' +
        m.id +
        '`.',
      '',
      '**Pràctica externa** · ' + materials[m.code].files.map((f) => '`' + f.name + '`').join(', ') + '.',
      '',
      ...table(
        ['Indicador', 'Objectiu', 'A', 'B', 'Extra'],
        m.aims.map((a) => [
          '[N3/' + a.code + '](' + SYLLABUS + '#page=' + a.page + ')',
          a.title,
          ...[A, B, [...X, ...Y, ...Z]].map((group) => group.filter((t) => t.indicator === a.code).length),
        ]),
      ),
      ...table(
        ['Resultat', 'Tipus', 'Acció observable', 'Criteri de revisió'],
        m.aims.flatMap((a) => {
          const station = stations[a.code];
          assert.ok(
            bank.some((t) => t.indicator === a.code),
            'Falta l’indicador ' + a.code,
          );
          assert.equal(station?.choices.length ?? (a.code === '1.3.2' ? 3 : 0), a.outcomes.length);
          return a.outcomes.map((o, i) => [
            o.key,
            o.type + (o.ai ? ' · IA' : ''),
            o.action,
            station ? station.choices[i][1] : pilot[i],
          ]);
        }),
      ),
    );
  }
  lines.push(
    'El programa `node scripts/course-statistics.mjs --write` regenera aquesta matriu a partir del contingut del curs.',
    '',
  );
  const path = new URL('../../docs/actic-cobertura.md', import.meta.url);
  const current = await readFile(path, 'utf8').catch((e) => {
    if (e.code === 'ENOENT') return '';
    throw e;
  });
  const next = lines.join('\n');
  if (current.replaceAll('\r\n', '\n') !== next) {
    if (!write) throw new Error('Cal regenerar la matriu ACTIC amb node scripts/course-statistics.mjs --write');
    await writeFile(path, next);
  }
  return {
    hours: minutes / 60,
    diagnosis: DIAGNOSIS.length,
    extendedDiagnosis: EXTENDED_DIAGNOSIS.length,
    simulations: numberOf(labs),
    indicators: aims.length,
    outcomes: outcomes.length,
    challenges: numberOf(CHALLENGES),
    files: files.length,
    bank: bank.length,
    a: A.length,
    b: B.length,
    extra: X.length + Y.length + Z.length,
  };
}
