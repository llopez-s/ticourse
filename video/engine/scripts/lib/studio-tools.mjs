// Read tools without mutating the studio or requiring local models.
import { existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { findFfmpeg, nodeFs } from './produce.mjs';
import { read } from './studio.mjs';

export function studioTools(engine, root) {
  const base = join(engine, '.cache');
  const file = join(base, 'studio.local.json');
  const local = existsSync(file) ? read(file) : {};
  const tool = (k, fallback) => process.env[k.toUpperCase()] || (local[k] ? resolve(base, local[k]) : fallback);
  const win = process.platform === 'win32';
  const env = join(engine, '.venv-chatterbox', win ? 'Scripts/python.exe' : 'bin/python');
  return {
    python: tool('studio_python', existsSync(env) ? env : win ? 'python' : 'python3'),
    blender: tool('blender', 'blender'),
    ffmpeg: tool('ffmpeg', 'ffmpeg'),
    ffprobe: tool('ffprobe', findFfmpeg(root, process.platform, nodeFs)?.ffprobe || 'ffprobe'),
    models: process.env.QWEN_MODELS || (local.models ? resolve(base, local.models) : join(base, 'modelos')),
    asr: process.env.WHISPER_MODEL || (local.asr ? resolve(base, local.asr) : join(base, 'whisper-small')),
    profile: join(engine, 'voices/qwc-norte-plaza'),
  };
}
