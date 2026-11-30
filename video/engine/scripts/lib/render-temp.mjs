import { existsSync, lstatSync, mkdirSync, mkdtempSync, realpathSync, rmSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';

// Each CLI child gets its own temporary directory. No global/user TEMP changes.
export function renderTempRoot(root = process.env.REMOTION_TEMP_ROOT || (process.platform === 'win32' ? 'D:\\Temp\\Remotion' : os.tmpdir())) {
  const resolved = path.resolve(root);
  if (process.platform === 'win32' && !existsSync(path.parse(resolved).root)) {
    throw new Error(`Render temporary drive is unavailable: ${resolved}`);
  }
  mkdirSync(resolved, { recursive: true });
  const canonical = realpathSync.native(resolved);
  const normalize = (value) => process.platform === 'win32' ? value.toLowerCase() : value;
  if (normalize(canonical) !== normalize(resolved) || lstatSync(resolved).isSymbolicLink()) {
    throw new Error(`Render temporary root must not contain links: ${resolved}`);
  }
  return canonical;
}

export function renderEnvironment(command, { root, env = process.env, warn = console.warn } = {}) {
  if (!['render', 'still', 'bundle'].includes(command)) return { env, directory: null, finish() {} };
  const base = renderTempRoot(root);
  const directory = mkdtempSync(path.join(base, `render-${process.pid}-`));
  let finished = false;
  return {
    directory,
    env: { ...env, TEMP: directory, TMP: directory },
    finish(success) {
      if (finished) return;
      finished = true;
      if (!success) {
        warn(`Render failed: temporary files retained at ${directory}`);
        return;
      }
      if (path.dirname(directory) !== base || !path.basename(directory).startsWith(`render-${process.pid}-`) || lstatSync(directory).isSymbolicLink()) {
        throw new Error(`Refusing to clean an unexpected render directory: ${directory}`);
      }
      try {
        // Chrome and virus scanners can briefly retain handles after the CLI exits.
        rmSync(directory, { recursive: true, force: true, maxRetries: 10, retryDelay: 500 });
      } catch (error) {
        warn(`Render succeeded, but temporary files remain at ${directory}: ${error.message}`);
      }
    },
  };
}
