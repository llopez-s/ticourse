export const PROFILE_STORAGE_KEY = 'intelforge-v1';
export const PROFILE_RESET_STORAGE_KEY = 'intelforge-profile-reset';

export function readProfileResetNotice(): string | null {
  try {
    return globalThis.window?.localStorage.getItem(PROFILE_RESET_STORAGE_KEY) ?? null;
  } catch {
    return null;
  }
}
export const SYNC_STORAGE_KEY = 'intelforge-sync';
