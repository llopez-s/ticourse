// Static private contact sheet. No media or project path is embedded in the codebase.
import { createHash } from 'node:crypto';
import { constants, copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { requireQuality as check } from './blender-quality.mjs';
import { checkDestination } from './studio.mjs';

const escape = (text) =>
  String(text).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const pad = (n, size = 2) => String(n).padStart(size, '0');
const clock = (f) =>
  pad(Math.floor(f / 1800)) + ':' + pad(Math.floor(f / 30) % 60) + ',' + pad(Math.round(((f % 30) * 1000) / 30), 3);
const number = (v) => v.toFixed(2).replace('.', ',');
const sizes = [480, 800];

export function readingRows(timeline, report) {
  check(
    timeline.fps === 30 && timeline.captions.length && /^[a-f0-9]{64}$/.test(report.sha256),
    'Falta la cronología de lectura'
  );
  const shots = new Map();
  for (const width of sizes) {
    for (const shot of report.samples[width]) {
      if (!shot.label.startsWith('cc-')) continue;
      const name = width + '-' + shot.label + '.png';
      check(!shots.has(name), 'Captura de subtítulos duplicada');
      shots.set(name, shot);
    }
  }
  check(shots.size === 2 * timeline.captions.length, 'Faltan capturas de subtítulos');
  return timeline.captions.map(({ a, b, text }, i) => {
    const frame = Math.floor((a + b) / 2);
    const id = 'cc-' + pad(i + 1, 3);
    const scene = timeline.scenes.find((s) => s.from <= frame && frame < s.from + s.durationInFrames);
    check(
      scene && Number.isInteger(a) && Number.isInteger(b) && a >= 0 && b > a && text.trim(),
      'Bloque de lectura inválido'
    );
    const pictures = sizes.map((width) => {
      const name = width + '-' + id + '.png';
      const shot = shots.get(name);
      check(shot?.frame === frame && [1, 2].includes(shot.lines), 'La captura no corresponde al texto · ' + name);
      return { width, name };
    });
    return {
      i: i + 1,
      id,
      title: scene.title,
      scene: scene.id,
      frame,
      at: clock(a),
      end: clock(b),
      duration: (b - a) / 30,
      cps: ([...text].length * 30) / (b - a),
      text,
      pictures,
    };
  });
}

export function readingPage(template, rows, sha256) {
  const dense = rows.reduce((a, b) => (a.cps >= b.cps ? a : b));
  const links = rows
    .filter((s, i) => s.scene !== rows[i - 1]?.scene)
    .map((r) => '<a href="#' + r.id + '">' + pad(r.i) + ' · ' + escape(r.title) + '</a>')
    .join('');
  const cards = rows.map((r) => {
    const images = r.pictures
      .map(
        ({ name, width }) =>
          '<figure><figcaption>' +
          width +
          ' px</figcaption><a href="' +
          name +
          '"><img loading="lazy" decoding="async" src="' +
          name +
          '" alt="Ampliar captura ' +
          r.i +
          ' a ' +
          width +
          ' px"></a></figure>'
      )
      .join('');
    return (
      '<article id="' +
      r.id +
      '"><header><b>' +
      pad(r.i) +
      '</b><p>' +
      escape(r.text) +
      '</p><div>' +
      r.at +
      ' – ' +
      r.end +
      '<br><span>' +
      number(r.duration) +
      ' s · ' +
      number(r.cps) +
      ' car/s · f' +
      r.frame +
      '</span></div></header><div class="pair">' +
      images +
      '</div></article>'
    );
  });
  const values = {
    cards: cards.join('\n'),
    links,
    sha256,
    denseId: dense.id,
    dense: pad(dense.i),
    speed: number(dense.cps),
    count: rows.length,
  };
  return template.replace(/\{\{(\w+)\}\}/g, (_, name) => values[name]);
}

export async function makeReadings({ home, folder, template, report, timeline, hash }) {
  const rows = readingRows(timeline, report);
  const markup = readingPage(readFileSync(template, 'utf8'), rows, report.sha256);
  const digest = createHash('sha256').update(markup);
  const images = [];
  for (const row of rows)
    for (const { name } of row.pictures) {
      const src = join(folder, name);
      const value = await hash(src);
      images.push({ name, src, value });
      digest.update(value);
    }
  const id = digest.digest('hex').slice(0, 20);
  const dir = join(folder, 'lecturas', id);
  checkDestination(home, dir);
  mkdirSync(dir, { recursive: true });
  for (const { src, name, value } of images) {
    const dest = join(dir, name);
    if (!existsSync(dest)) copyFileSync(src, dest, constants.COPYFILE_EXCL);
    check((await hash(dest)) === value, 'Captura de lectura alterada · ' + name);
  }
  const file = join(dir, 'index.html');
  if (!existsSync(file)) writeFileSync(file, markup, { flag: 'wx' });
  check(readFileSync(file, 'utf8') === markup, 'Ha cambiado el índice de lectura');
  return { id, count: rows.length, file };
}

export async function inspectReadings(page, output) {
  await page.goto(pathToFileURL(output.file).href);
  for (const width of [1440, 480, 320]) {
    await page.setViewportSize({ width, height: 900 });
    const ok = await page.evaluate(
      async ({ width, count }) => {
        const pictures = [...document.images];
        if (width === 1440) {
          for (const img of pictures) {
            img.loading = 'eager';
            await img.decode();
            if (img.naturalWidth <= 0 || img.naturalHeight <= 0 || !img.src.startsWith('file:')) return false;
          }
        }
        return (
          pictures.length === 2 * count &&
          document.documentElement.scrollWidth <= width + 1 &&
          [...document.querySelectorAll('nav a')].every((a) => document.getElementById(a.hash.slice(1))) &&
          [...document.querySelectorAll('article')].every((a) => a.scrollWidth <= a.clientWidth + 1)
        );
      },
      { width, count: output.count }
    );
    check(ok, 'Láminas de lectura incompletas o cortadas a ' + width + ' px');
  }
  return { id: output.id, blocks: output.count, images: 2 * output.count };
}
