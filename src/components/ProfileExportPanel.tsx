import { useState } from 'react';
import { Panel } from './Bits';
import { serializeCurrentProfile } from '../lib/store';
import { downloadLabFile } from '../lib/labWorkspace';

export default function ProfileExportPanel() {
  const [failed, setFailed] = useState(false);
  return (
    <Panel className="mb-5">
      <h2 className="mb-2 font-bold text-slate-100">Descarga local del progreso</h2>
      <p className="mb-3 text-sm text-slate-300">
        Guarda un archivo JSON con el progreso del perfil en las tres pistas, tal como está en esta sesión.
        No incluye el código de sincronización, los cuadernos locales ni los intentos en curso.
        El archivo no se envía a ningún servidor. La web todavía no permite importarlo.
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
    </Panel>
  );
}
