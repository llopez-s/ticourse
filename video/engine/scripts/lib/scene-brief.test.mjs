import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import { QUESTION_COUNTDOWN_DEFAULT_MS as NARRATION_COUNTDOWN_DEFAULT_MS } from './narration.mjs';
import {
  REQUIRED_PLACEHOLDERS,
  TODO_MARK,
  componentName,
  demoteHeadings,
  fillTemplate,
  gitBashPath,
  QUESTION_COUNTDOWN_DEFAULT_MS,
  identifierCandidates,
  readTemplate,
  sceneBrief,
  fichaCanonExcerpt,
  findFicha,
  writeDecision,
} from './scene-brief.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const fixture = (name) => JSON.parse(readFileSync(path.join(here, 'fixtures', name), 'utf8'));
const TEMPLATE = readTemplate();

const manifest = { slug: 'mini', output: 'mini', composition: 'Mini', poster: 'MiniPoster', profile: 'principal-yt', track: 'secplus', adversary: 'SILENT PAGER', lesson: 'sp4m6' };

/** The mini fixtures (exam on s01-01 at "needle", think on s02-02) plus an intercepted message on s03-01. */
function sources() {
  const storyboard = fixture('storyboard.mini.json');
  const narration = fixture('narration.mini.json');
  narration.segments.find((s) => s.id === 's03-01').intercept = { text: 'Vuestros relojes no coinciden. Yo sí.', holdMs: 3000 };
  return { storyboard, narration, lexicon: fixture('lexicon.mini.json') };
}

function brief(overrides = {}) {
  const { storyboard, narration, lexicon } = sources();
  return sceneBrief({
    slug: 'mini',
    manifest,
    storyboard,
    narration,
    lexicon,
    catalog: null,
    template: TEMPLATE,
    workspace: { root: 'D:\\LLM projects\\TICourse', branch: 'video-mini', worktree: false },
    lessonSource: { file: 'src/data/secplus/sp4-part3.ts', from: 10, to: 200 },
    references: ['mini', 'capas-halden'],
    timelineMode: 'estimate',
    ...overrides,
  });
}

/** The text of one scene's section: from its heading to the next heading of any level ≤ 3. */
function section(md, sceneId) {
  const start = md.indexOf(`### \`${sceneId}\``);
  assert.ok(start >= 0, `no section for ${sceneId}`);
  const rest = md.slice(start + 4);
  const end = rest.search(/\n#{2,3} /);
  return end < 0 ? rest : rest.slice(0, end);
}

test('lists every scene with its component, chapter and title, and fills every placeholder', () => {
  const md = brief();
  assert.match(md, /^# Scene-builder brief — video `mini` \(«SIEM en acción: del ruido a la evidencia»\)/);
  for (const [id, comp, title] of [
    ['s01-hook', 'S01Hook', 'Seis mil avisos, uno importa'],
    ['s02-collect', 'S02Collect', 'Recoger'],
    ['s03-normalize', 'S03Normalize', 'Normalizar'],
  ]) {
    const s = section(md, id);
    assert.ok(s.includes(title), `${id} title`);
    assert.ok(s.includes(`\`${comp}\` (\`video/mini/src/scenes/${comp}.tsx\`)`), `${id} component`);
    assert.match(md, new RegExp(`\\| \`${id}\` \\| \`${comp}\` \\|`));
  }
  assert.ok(section(md, 's02-collect').includes('chapter 2 «Cómo funciona»'));
  assert.doesNotMatch(md, /\{\{\w+\}\}/);
  assert.ok(md.includes('Work in the main checkout `D:\\LLM projects\\TICourse` (Git Bash: `/d/LLM projects/TICourse`), branch `video-mini`.'));
  assert.ok(md.includes('`src/data/secplus/sp4-part3.ts`, module sp4m6 (~lines 10–200)'));
  assert.ok(md.includes('estimate-mode timing'));
  assert.ok(md.includes('`video/capas-halden/src/scenes/*.tsx`') && !md.includes('`video/mini/src/scenes/*.tsx`'), 'references exclude the video itself');
  assert.ok(md.includes('tsc --noEmit -p video/mini/tsconfig.json') && md.includes('qa-frames.mjs --video mini --scene'));
  assert.ok(md.includes('export function S01Hook(props: SceneProps)'));
  assert.ok(md.includes("this section's adversary is **SILENT PAGER**"));
});

test('lists every cue of a scene in narration order, with its segment and what is being said', () => {
  const md = brief();
  const order = (id, cues) => {
    const s = section(md, id);
    const at = cues.map((c) => s.indexOf(`\`${c}\` (`));
    at.forEach((k, i) => assert.ok(k >= 0, `${id}: cue ${cues[i]} missing`));
    assert.deepEqual([...at].sort((a, b) => a - b), at, `${id}: cues out of order`);
  };
  order('s01-hook', ['flood', 'needle', 'title']);
  order('s02-collect', ['src-systems', 'm-netflow', 'ntp']);
  order('s03-normalize', ['raw', 'utc', 'end']);
  const s1 = section(md, 's01-hook');
  assert.ok(s1.includes('1. `flood` (s01-01) — «Cada día llegan 6.000 avisos al SOC…»'));
  assert.ok(s1.includes('3. `title` (s01-02) — «Veamos cómo convierte el ruido en evidencia.»'));
  assert.ok(section(md, 's03-normalize').includes('`end` (s03-02) — (end of the segment)'));
});

test('keep-clear notes name the right segments: intercept before, think after', () => {
  const md = brief();
  const layout = md.slice(md.indexOf('## Layout rules'), md.indexOf('## Scenes'));
  assert.match(layout, /- intercept before `s03-01` \(the card types out during the silent lead before that segment's audio/);
  assert.match(layout, /- think prompt after `s02-02` \(the silent hold at the end of that segment/);
  assert.doesNotMatch(layout, /s01-0\d|s02-01|s03-02/);

  const s2 = section(md, 's02-collect');
  assert.ok(s2.includes("Think prompt after `s02-02`: «Con NetFlow, ¿sabes qué datos salieron?» — a 2.2 s silent hold"));
  assert.ok(s2.includes("`segment(props, 's02-02').to`"));
  const s3 = section(md, 's03-normalize');
  assert.ok(s3.includes('Intercepted message (SILENT PAGER) before `s03-01`: «Vuestros relojes no coinciden. Yo sí.»'));
  assert.ok(s3.includes("≥ 3 s silent lead before `segment(props, 's03-01').from` and on screen until `segment(props, 's03-01').to`"));
  assert.ok(!s3.includes('and voiced'), 'no adversaryVoice in the fixture');
  assert.ok(section(md, 's01-hook').includes('Timing notes:') && !section(md, 's01-hook').includes('Think prompt'));
});

test('a video without think prompts or intercepts says so', () => {
  const { storyboard, narration } = sources();
  for (const s of narration.segments) {
    delete s.think;
    delete s.intercept;
  }
  const md = sceneBrief({ slug: 'mini', manifest, storyboard, narration, template: TEMPLATE });
  assert.ok(md.includes('  - nothing in this video: it has no think prompts or intercepted messages.'));
  assert.ok(section(md, 's02-collect').includes('- Timing notes: none (no exam card, think prompt or intercepted message in this scene).'), 'original wording, byte for byte');
  assert.ok(md.includes('Work in the repository checkout (TODO: path and branch).'));
});

test('exam cards: text, badge, objective and cue, in their own scene only', () => {
  const md = brief();
  const s1 = section(md, 's01-hook');
  assert.ok(s1.includes('Exam card (SY0-701 · 4.4, 5 s) on cue `needle`: «Un SIEM agrega, normaliza, correlaciona y alerta». It draws in the top band'));
  assert.ok(!section(md, 's02-collect').includes('Exam card'));
  const gcti = brief({ manifest: { ...manifest, track: 'gcti' } });
  assert.ok(section(gcti, 's01-hook').includes('Exam card (GCTI · 4.4, 5 s)'));
  const { storyboard, narration } = sources();
  narration.examTiming = 'sentence-end';
  const late = sceneBrief({ slug: 'mini', manifest, storyboard, narration, template: TEMPLATE });
  assert.ok(section(late, 's01-hook').includes('on cue `needle`, once the sentence holding it has been heard'));
});

test('exam questions: the card covers the stage from its segment to the end of the scene, and says when it reveals', () => {
  const { storyboard, narration, lexicon } = sources();
  const q = { objective: '4.4', scenario: 'Un SIEM recibe avisos.', q: '¿Qué hace primero?', options: ['a', 'b', 'c', 'd'], answer: 1, trap: 2, why: 'x', trapWhy: 'y', revealAt: 'utc', trapAt: 'end' };
  const build = (question) => {
    const n = structuredClone(narration);
    n.segments.find((s) => s.id === 's03-01').intercept = undefined;
    n.segments.find((s) => s.id === 's03-01').question = question;
    return sceneBrief({ slug: 'mini', manifest, storyboard, narration: n, lexicon, template: TEMPLATE });
  };
  const md = build(q);
  const s3 = section(md, 's03-normalize');
  assert.ok(s3.includes('Exam question (4.4, 5 s countdown) at `s03-01`: «¿Qué hace primero?»'), s3);
  assert.ok(s3.includes('covers the stage from segment `s03-01` to the end of the scene'), 'cover range');
  assert.ok(/keep (it|the scene) still and free of important text/.test(s3), 'still and without text');
  assert.ok(s3.includes('reveals the answer on cue `utc`') && s3.includes('the trap on cue `end`'), 'reveal and trap cues');
  assert.ok(!section(md, 's01-hook').includes('Exam question'));
  assert.ok(md.includes('  - exam question from `s03-01` to the end of its scene'), 'keep-clear list');
  assert.ok(md.includes('| exam question at s03-01 |'), 'overlay column');
  const same = section(build({ ...q, trapAt: undefined, countdownMs: 6500 }), 's03-normalize');
  assert.ok(same.includes('6.5 s countdown') && same.includes('reveals the answer and the trap on cue `utc`'), same);
});

test('the canon is a TODO block, seeded with identifier-like strings from the goals', () => {
  const md = brief();
  const canon = md.slice(md.indexOf('## Canon'), md.indexOf('## Text rules'));
  assert.ok(canon.includes(`<!-- ${TODO_MARK}:`));
  assert.ok(canon.includes('**TODO (author):**'));
  for (const what of ['TODO visual metaphors', 'TODO canon strings', 'TODO redactions', 'TODO anti-spoilers']) assert.ok(canon.includes(what), what);
  assert.ok(md.indexOf('## Canon') < md.indexOf('## Scenes'));

  const { storyboard, narration } = sources();
  storyboard.scenes[1].goal = 'El registro de (update-svc-cdn.com, en 185.220.x.x) y el correo kazuo.tanji@protonmail.com.';
  const found = identifierCandidates(storyboard, new Map());
  assert.deepEqual(found.map((f) => f.text), ['update-svc-cdn.com', '185.220.x.x', 'kazuo.tanji@protonmail.com']);
  assert.deepEqual(found[0].scenes, ['s02-collect']);
  const seeded = sceneBrief({ slug: 'mini', manifest, storyboard, narration, template: TEMPLATE });
  assert.ok(seeded.includes('- `update-svc-cdn.com` — s02-collect'));
});

test('flags required cues the narration lacks, and cues it adds', () => {
  const { storyboard, narration } = sources();
  const seg = narration.segments.find((s) => s.id === 's02-02');
  seg.text = seg.text.replace('{ntp}', '');
  storyboard.scenes[0].requiredCues = ['flood', 'needle'];
  const md = sceneBrief({ slug: 'mini', manifest, storyboard, narration, template: TEMPLATE });
  assert.ok(section(md, 's02-collect').includes('Required cue(s) missing from the narration: `ntp`'));
  assert.ok(section(md, 's01-hook').includes('Cue(s) in the narration but not in requiredCues: `title`'));
});

test('the engine catalog is embedded with demoted headings, or linked when missing', () => {
  const missing = brief();
  assert.ok(missing.includes('## Componentes del motor'));
  assert.ok(missing.includes('`video/engine/src/ui/CATALOG.md` does not exist yet'));
  const withCatalog = brief({ catalog: '# UI catalog\n\n## Panel\nA box.\n\n```md\n# not a heading\n```\n' });
  const cat = withCatalog.slice(withCatalog.indexOf('## Componentes del motor'));
  assert.ok(cat.includes('### UI catalog') && cat.includes('#### Panel') && cat.includes('\n# not a heading'));
  assert.ok(withCatalog.indexOf('## Componentes del motor') > withCatalog.indexOf('## Verify'));
});

test('fillTemplate: one pass, unknown and missing placeholders are errors, the notes comment is dropped', () => {
  const all = Object.fromEntries(REQUIRED_PLACEHOLDERS.map((k) => [k, k.toUpperCase()]));
  const t = `<!-- notes {{nope}} -->\n${REQUIRED_PLACEHOLDERS.map((k) => `{{${k}}}`).join(' ')} {{slug}}`;
  assert.equal(fillTemplate(t, { ...all, slug: '{{canon}}' }), 'CANON SCENES KEEPCLEAR CATALOG {{canon}}');
  assert.throws(() => fillTemplate(t, all), /unknown placeholder\(s\) \{\{slug\}\}/);
  assert.throws(() => fillTemplate('{{canon}} {{scenes}}', all), /template lacks \{\{keepClear\}\}, \{\{catalog\}\}/);
  for (const k of REQUIRED_PLACEHOLDERS) assert.ok(TEMPLATE.includes(`{{${k}}}`), `the real template keeps {{${k}}}`);
});

test('writeDecision: a brief that exists is only replaced with --force', () => {
  assert.deepEqual(writeDecision({ exists: false }), { write: true, action: 'create' });
  assert.deepEqual(writeDecision({ exists: false, force: true }), { write: true, action: 'create' });
  assert.deepEqual(writeDecision({ exists: true }), { write: false, action: 'refuse' });
  assert.deepEqual(writeDecision({ exists: true, force: true }), { write: true, action: 'overwrite' });
});

test('helpers: component names, Git Bash paths, heading demotion', () => {
  assert.equal(componentName('s08-lifecycle'), 'S08Lifecycle');
  assert.equal(componentName('s02-volatility'), 'S02Volatility');
  assert.equal(componentName('s10-foo-bar'), 'S10FooBar');
  assert.equal(gitBashPath('D:\\LLM projects\\TICourse'), '/d/LLM projects/TICourse');
  assert.equal(gitBashPath('/home/x'), '/home/x');
  assert.equal(demoteHeadings('# A\n###### F\n#nospace', 2), '### A\n###### F\n#nospace');
});

test('canon candidates also come from the explanations of an exam question', () => {
  const { storyboard } = sources();
  const sceneId = storyboard.scenes[0].id;
  const question = { scenario: 'Un SOC recibe avisos.', q: '¿Qué hace primero?', options: ['a', 'b', 'c', 'd'], why: 'El host ENG-WS-041 lo prueba', trapWhy: 'Ni update-svc-cdn.com ni otro dominio' };
  const found = identifierCandidates(storyboard, new Map([[sceneId, [{ parsed: { display: '' }, question }]]]));
  assert.deepEqual(found.map((f) => f.text).sort(), ['ENG-WS-041', 'update-svc-cdn.com']);
  assert.deepEqual(found[0].scenes, [sceneId]);
});

test('the scene-brief copy of the question countdown default matches narration.mjs', () => {
  assert.equal(QUESTION_COUNTDOWN_DEFAULT_MS, NARRATION_COUNTDOWN_DEFAULT_MS);
});

test('findFicha: the file whose «Carpeta» line names the slug, never a review', () => {
  const files = [
    { file: 'docs/superpowers/plans/fichas-redes/revisiones/op3.md', text: '- **Carpeta:** `mini` (revisión)' },
    { file: 'docs/superpowers/plans/fichas-redes/R01.md', text: '- **Carpeta:** `mini-otra` · perfil' },
    { file: 'docs/superpowers/plans/fichas-redes/R02.md', text: 'Habla de `mini` sin ser su carpeta.' },
    { file: 'docs/superpowers/plans/fichas-fundamentos/F9.md', text: '- **Carpeta** `video/mini/` · perfil `principal-yt`' },
  ];
  assert.equal(findFicha('mini', files)?.file, 'docs/superpowers/plans/fichas-fundamentos/F9.md');
  assert.equal(findFicha('mini-otra', files)?.file, 'docs/superpowers/plans/fichas-redes/R01.md');
  assert.equal(findFicha('nada', files), null);
});

test('fichaCanonExcerpt: canon sections to the next heading of their level, and canon bullets with their continuation', () => {
  const md = [
    '## A. Ficha',
    '### El caso (fijo)',
    '| Elemento | Datos |',
    '|---|---|',
    '| host | `hv-01` |',
    '#### Detalle del caso',
    'sigue dentro',
    '### Prerrequisitos',
    'fuera',
    '- **Carpeta** `video/mini/`',
    '- **Imágenes** (una por concepto): la regleta,',
    '  y el llavero.',
    '- **Efectos:** fuera',
    '#### Canon',
    '- **Ningún dato nuevo.**',
  ].join('\n');
  const ex = fichaCanonExcerpt(md);
  for (const keep of ['### El caso (fijo)', '`hv-01`', 'sigue dentro', '- **Imágenes**', '  y el llavero.', '#### Canon', 'Ningún dato nuevo']) assert.ok(ex.includes(keep), keep);
  for (const drop of ['Prerrequisitos', 'fuera', 'Carpeta', 'Efectos']) assert.ok(!ex.includes(drop), drop);
});

test('the brief copies the ficha under the canon TODO block and points the lesson line at it', () => {
  const ficha = { file: 'docs/superpowers/plans/fichas-fundamentos/F9.md', excerpt: '### El caso (fijo)\n\n| host | `hv-01` |' };
  const md = brief({ manifest: { ...manifest, lesson: undefined }, lessonSource: null, ficha });
  const canon = md.slice(md.indexOf('## Canon'), md.indexOf('## Text rules'));
  assert.ok(canon.includes('### From the ficha `docs/superpowers/plans/fichas-fundamentos/F9.md`'));
  assert.ok(canon.includes('#### El caso (fijo)'));
  assert.ok(canon.includes('`hv-01`'));
  assert.ok(canon.includes('TODO canon strings'), 'the author still checks it');
  assert.ok(md.includes('the ficha `docs/superpowers/plans/fichas-fundamentos/F9.md` names the lessons'));
});

test('new scene briefs specify final text size, caption clearance and small-player QA', () => {
  const md = brief();
  assert.match(md, /video\/engine\/docs\/produccion-blender\.md/);
  assert.match(md, /hora-arcedo/);
  assert.match(md, /≥ 32 px at 1080p/);
  assert.match(md, /872–1046/);
  assert.match(md, /800 and 480 px/);
});
