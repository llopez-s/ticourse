import { expect, it } from 'vitest';
import { reviewPath } from '../lib/notebook';
import { TRACKS } from './tracks';
import { VIDEO_INVENTORY } from './security/video-inventory';

it('keeps lesson links intact unless a topic is specified', () => {
  expect(reviewPath('s1m1')).toBe('/learn/s1m1');
  expect(reviewPath('s1m1', { block: 0, label: 'Inicio' })).toBe('/learn/s1m1?block=0');
});

it('links each wireless, mobility and application question to the corresponding lesson heading', () => {
  const mod = TRACKS.secplus.modules.find(m => m.id === 'sp4m2')!;
  const topics = ['Instalación wireless', 'Cifrado y autenticación', 'Cifrado y autenticación',
    'Movilidad', 'Movilidad', 'Seguridad de aplicaciones', 'Seguridad de aplicaciones'];
  topics.forEach((topic, i) => {
    const target = mod.quiz.find(q => q.id === 'sp4m2q' + (i + 1))!.reviewTarget!;
    expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
    expect(target.videoId).toBe(i === 1 || i === 2 ? 'wifi-halden' : undefined);
  });
});

it('keeps all question targets inside the correct lesson and its published videos', () => {
  for (const track of Object.values(TRACKS)) for (const mod of track.modules) for (const q of mod.quiz) {
    const target = q.reviewTarget;
    if (!target) continue;
    expect(target.label.trim()).not.toBe('');
    expect(mod.blocks[target.block]?.t).toBe('h');
    // A target resolved from review data carries the heading's own text as its label.
    if (target.video === 'lesson') expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: target.label });
    if (target.videoId) expect(VIDEO_INVENTORY).toContainEqual(expect.objectContaining({
      lessonId: mod.id, status: 'integrated', id: target.videoId,
    }));
  }
});

it.each([
  ['sp2m2q6', 'Supply chain', 'vectores-halden'],
  ['sp2m4q5', 'Sistema operativo', undefined],
  ['sp2m4q7', 'Vulnerabilidades de aplicación', undefined],
  ['sp2m5q2', 'Cloud', 'vulnerabilidades-halden'],
  ['sp2m5q3', 'Supply chain', undefined],
  ['sp2m5q5', 'Misconfiguración', undefined],
  ['sp2m5q6', 'Misconfiguración', 'vulnerabilidades-halden'],
  ['sp2m5q7', 'Supply chain', undefined],
  ['sp2m6q5', 'Los nueve tipos', 'malware-halden'],
] as const)('reviews the appropriate section and attached media for %s', (id, topic, videoId) => {
  const mod = TRACKS.secplus.modules.find(m => m.id === id.split('q')[0])!;
  const target = mod.quiz.find(q => q.id === id)!.reviewTarget!;
  expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
  expect(target.videoId).toBe(videoId);
});

it.each([
  ['s1m3q8', 'El nivel lo fija', 'niveles-audiencia'],
  ['s4m3q5', 'Analysis of Competing', 'ach-matriz'],
  ['s4m4q6', 'Dos clusters', undefined],
  ['s4m4q7', 'Dos clusters', undefined],
  ['s4m4q8', 'Dos clusters', undefined],
  ['s4m5q3', 'False flags', 'atribucion-cuadro'],
] as const)('links the reasoning in %s to the corresponding analysis heading', (id, topic, videoId) => {
  const mod = TRACKS.gcti.modules.find(m => m.id === id.split('q')[0])!;
  const target = mod.quiz.find(q => q.id === id)!.reviewTarget!;
  expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
  expect(target.videoId).toBe(videoId);
});

it.each([
  ['sp2m2q2', 'Mensajes, imágenes', undefined],
  ['sp2m3q1', 'BEC y pretexting', undefined],
  ['sp2m3q4', 'Los principios', undefined],
  ['sp2m3q8', 'La familia phishing', undefined],
  ['sp2m6q1', 'Los nueve tipos', undefined],
  ['sp2m6q2', 'Los nueve tipos', undefined],
  ['sp2m6q8', 'Indicadores generales', undefined],
  ['sp2m7q6', 'Ataques criptográficos', undefined],
  ['sp2m8q1', 'Segmentación', undefined],
] as const)('reviews the appropriate section and attached media for %s', (id, topic, videoId) => {
  const mod = TRACKS.secplus.modules.find(m => m.id === id.split('q')[0])!;
  const target = mod.quiz.find(q => q.id === id)!.reviewTarget!;
  expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
  expect(target.videoId).toBe(videoId);
});

it.each([
  ['s3m5q1', 'Un indicador', undefined],
  ['s3m5q2', 'STIX y TAXII', undefined],
  ['s3m5q3', 'Un indicador', undefined],
  ['s3m5q6', 'STIX y TAXII', undefined],
  ['s3m5q7', 'Un indicador', undefined],
  ['s3m5q8', 'Un indicador', undefined],
  ['s3m5q9', 'Un indicador', undefined],
  ['s3m5q10', 'STIX y TAXII', undefined],
] as const)('links the reasoning in %s to the corresponding analysis heading', (id, topic, videoId) => {
  const mod = TRACKS.gcti.modules.find(m => m.id === id.split('q')[0])!;
  const target = mod.quiz.find(q => q.id === id)!.reviewTarget!;
  expect(mod.blocks[target.block]).toMatchObject({ t: 'h', text: expect.stringContaining(topic) });
  expect(target.videoId).toBe(videoId);
});

it('keeps heading text unique inside each lesson and every positional target on a heading', () => {
  for (const track of Object.values(TRACKS)) for (const mod of track.modules) {
    const headings = mod.blocks.flatMap(b => b.t === 'h' ? [b.text] : []);
    expect(headings.filter((h, i) => headings.indexOf(h) !== i), mod.id).toEqual([]);
    for (const q of mod.quiz) if (q.reviewTarget) expect(mod.blocks[q.reviewTarget.block]?.t, q.id).toBe('h');
  }
});

it('sends the questions of the lessons that gained headings to the right section', () => {
  const at = (lesson: string, question: string) => {
    const mod = Object.values(TRACKS).flatMap(t => t.modules).find(m => m.id === lesson)!;
    const block = mod.blocks[mod.quiz.find(q => q.id === question)!.reviewTarget!.block];
    return block.t === 'h' ? block.text : null;
  };
  expect(at('sp2m7', 'sp2m7q6')).toBe('Ataques criptográficos y de contraseña');
  expect(at('op1m5', 'op1m5q1')).toBe('MPLS: reenviar por etiquetas');
  expect(at('op2m5', 'op2m5q5')).toBe('La NTI de requisitos de conexión');
  expect(at('op5m4', 'op5m4q3')).toBe('Dónde se comprueba la contraseña (PHS, PTA, federación) y el inicio de sesión único');
});
