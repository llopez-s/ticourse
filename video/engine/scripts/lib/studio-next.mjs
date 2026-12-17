// Read-only entry point. Production still requires the selected slug and an independent preflight.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { inventoryStatus, preflight, read, safe } from './studio.mjs';

export function firstPending(rows, track, { started, verify }) {
  if (track !== undefined && !['opo', 'gcti', 'secplus'].includes(track)) throw Error('Pista desconocida');
  const candidates = rows
    .filter((r) => r.status === 'scripted' && (!track || r.track === track))
    .sort((a, b) => a.slug.localeCompare(b.slug, 'es', { numeric: true }));
  let omitted = 0;
  for (const row of candidates) {
    if (!safe(row.slug)) throw Error('Identificador de guion inválido');
    if (started(row.slug)) {
      omitted++;
      continue;
    }
    try {
      verify(row.slug);
    } catch (error) {
      if (!error.message.startsWith('Producción protegida.')) throw error;
      omitted++;
      continue;
    }
    return { selected: row, omitted };
  }
  return { selected: null, omitted };
}

export function nextScript(root, track) {
  const video = join(root, 'video');
  const inventory = readFileSync(join(root, 'src/data/security/video-inventory.ts'), 'utf8');
  const dirs = readdirSync(video, { withFileTypes: true });
  const rows = [];
  for (const { name } of dirs.filter((d) => d.isDirectory() && safe(d.name))) {
    const file = join(video, name, 'video.json');
    if (!existsSync(file) || inventoryStatus(inventory, name) !== 'scripted') continue;
    const manifest = read(file);
    if (manifest.slug !== name) throw Error('Revisa el identificador de ' + name);
    rows.push({
      slug: name,
      track: manifest.track,
      lesson: manifest.lesson,
      title: manifest.youtubeTitle,
      status: 'scripted',
    });
  }
  const trees = execFileSync('git', ['-c', 'core.commitGraph=false', 'worktree', 'list', '--porcelain', '-z'], {
    cwd: root,
    encoding: 'utf8',
    windowsHide: true,
  })
    .split('\0')
    .filter((s) => s.startsWith('worktree '))
    .map((s) => s.slice(9));
  const result = firstPending(rows, track, {
    started: (slug) =>
      [root, ...trees].some((tree) =>
        ['piloto', 'episodio'].some((folder) => existsSync(join(tree, 'video', slug, 'out', 'estudio', folder)))
      ),
    verify: (slug) => preflight(root, slug),
  });
  const row = result.selected;
  if (!row) return { ...result, message: 'No quedan guiones nuevos disponibles para esta selección.' };
  const command = 'npm run video:studio -- --video ' + row.slug + ' ';
  return {
    ...result,
    next: command + 'validar',
    procedure: 'video/engine/docs/produccion-blender.md',
    reminder: 'Confirma encargos de grabación y entregas externas. Solo producción local.',
  };
}
