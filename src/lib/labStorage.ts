/** Local workbooks are deliberately separate from the synced certification profile. */
export const LAB_STORAGE_PREFIX = 'alertopolis-labs-v1:';

export type StorageLike = Pick<Storage, 'getItem' | 'setItem'>;

export function browserLabStorage(): StorageLike | null {
  try { return typeof window === 'undefined' ? null : window.localStorage; }
  catch { return null; }
}

export type ClearableStorage = Pick<Storage, 'length' | 'key' | 'removeItem'>;

/** «Resetear progreso» clears the workbooks too: a restored finished run would show a lab as done without XP. */
export function clearLabWorkbooks(storage: ClearableStorage | null = browserLabStorage() as Storage | null): number {
  if (!storage) return 0;
  try {
    const keys = Array.from({ length: storage.length }, (_, i) => storage.key(i))
      .filter((key): key is string => !!key?.startsWith(LAB_STORAGE_PREFIX)
        && !key.startsWith(LAB_STORAGE_PREFIX + 'supuesto/'));
    keys.forEach((key) => storage.removeItem(key));
    return keys.length;
  } catch { return 0; }
}
