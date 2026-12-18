import { useRef, useState } from 'react';
import { Panel } from './Bits';
import { MAX_BACKUP_BYTES, readProfileBackup } from '../lib/profileBackup';
import { restoreFreshProfile, serializeCurrentProfile } from '../lib/store';
import { downloadLabFile } from '../lib/labWorkspace';

export default function ProfileExportPanel() {
  const [failed, setFailed] = useState(false);
  const selection = useRef(0);
  const [backup, setBackup] = useState<{ raw: string; xp: number } | null>(null);
  const [message, setMessage] = useState('');
  return (
    <Panel className="mb-5">
      <h2 className="mb-2 font-bold text-slate-100">Descarga local del progreso</h2>
      <p className="mb-3 text-sm text-slate-300">
        Guarda un archivo JSON con el progreso del perfil en las tres pistas, tal como está en esta sesión.
        No incluye el código de sincronización, los cuadernos locales ni los intentos en curso.
        El archivo no se envía a ningún servidor.
      </p>
      <button
        type="button"
        className="min-h-11 rounded-lg border border-cyan-500/60 px-3 py-2 text-sm font-semibold text-cyan-200 hover:bg-cyan-950/40 focus-visible:outline-2 focus-visible:outline-cyan-300"
        onClick={() => {
          try {
            downloadLabFile('alertopolis-progreso.json', serializeCurrentProfile());
            setFailed(false);
          } catch {
            setFailed(true);
          }
        }}
      >
        Descargar progreso en JSON
      </button>
      {failed && <p role="alert" className="mt-2 text-sm text-amber-200">No se pudo iniciar la descarga. Tu progreso de esta sesión sigue en la página.</p>}
      <div className="mt-4 border-t border-slate-700 pt-4">
        <h3 className="font-semibold text-slate-100">Restaurar una copia local</h3>
        <p className="mb-2 text-sm text-slate-300">
          Usa un perfil de navegador nuevo, sin progreso guardado ni sincronización. No sobrescribe datos.
        </p>
        <label className="block text-sm text-slate-300">
          Archivo de progreso (JSON, máx. 2 MiB)
          <input
            className="mt-1 block w-full"
            type="file"
            accept=".json,application/json"
            onChange={async (event) => {
              const id = ++selection.current;
              const file = event.currentTarget.files?.[0];
              event.currentTarget.value = '';
              setBackup(null);
              setMessage('');
              if (!file) return;
              try {
                if (file.size > MAX_BACKUP_BYTES) throw new Error('size');
                const raw = await file.text();
                const progress = readProfileBackup(raw);
                if (id === selection.current) setBackup({ raw, xp: progress.xp });
              } catch {
                if (id === selection.current) setMessage('No se pudo leer una copia compatible de hasta 2 MiB.');
              }
            }}
          />
        </label>
        {backup && (
          <div className="mt-3 space-y-2 text-sm text-slate-300">
            <p role="status">Copia válida: {backup.xp} XP. La página se recargará al restaurarla.</p>
            <button type="button" className="mr-3 min-h-11 underline" onClick={() => {
              try {
                restoreFreshProfile(backup.raw);
                window.location.reload();
              } catch (error) {
                setMessage(error instanceof Error && error.message === 'not-fresh'
                  ? 'Este navegador ya tiene datos o sincronización. Abre un perfil nuevo para restaurar la copia.'
                  : 'No se pudo guardar la copia. No se ha reemplazado tu progreso.');
              }
            }}>Confirmar restauración</button>
            <button type="button" className="min-h-11 underline" onClick={() => {
              ++selection.current;
              setBackup(null);
              setMessage('');
            }}>Cancelar</button>
          </div>
        )}
        {message && <p role="alert" className="mt-2 text-sm text-amber-200">{message}</p>}
      </div>
    </Panel>
  );
}
