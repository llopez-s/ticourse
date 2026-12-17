// Compact view of the same snapshot used by scripts. No polling, model load or heavy lock.
const number = (v, digits = 0) =>
  Number.isFinite(v) ? v.toLocaleString('es-ES', { maximumFractionDigits: digits }) : '—';
const threads = (n) => number(n) + (n === 1 ? ' hilo' : ' hilos');
const state = {
  running: 'En curso',
  complete: 'Completado',
  failed: 'Falló',
  paused: 'En pausa',
  interrumpida: 'Interrumpido',
};
function clock(seconds) {
  if (!Number.isFinite(seconds)) return 'sin estimación';
  const n = Math.max(0, Math.round(seconds));
  return [Math.floor(n / 3600), Math.floor(n / 60) % 60, n % 60].map((t) => String(t).padStart(2, '0')).join(':');
}

export function progressSummary(label, s) {
  const running = s.state === 'running';
  const lines = [label + ' · ' + (state[s.state] ?? 'Sin iniciar')];
  if (s.run) {
    lines.push(
      'Orden ' +
        s.phase +
        ' · ' +
        clock(s.seconds) +
        ' transcurridos' +
        (s.phaseCount
          ? ' · ' +
            number(s.phasesDone) +
            ' de ' +
            number(s.phaseCount) +
            (s.phaseCount === 1 ? ' fase terminada' : ' fases terminadas')
          : '')
    );
    if (s.sampleGapSeconds) {
      lines.push(
        'Intervalo sin muestras · ' +
          clock(s.sampleGapSeconds) +
          ' · Tiempo excluido de las comparaciones y del historial.'
      );
    }
    if (running) {
      const current = [s.stage, s.task].filter(Boolean);
      if (s.total > 0)
        current.push(number(s.done, 2) + ' de ' + number(s.total) + ' (' + number((100 * s.done) / s.total, 1) + ' %)');
      if (!s.waitingForMiB && s.unitsPerSecond > 0) current.push(number(s.unitsPerSecond, 4) + ' unidades/s');
      lines.push(current.join(' · '));
      if (s.waitingForMiB) {
        lines.push('En espera de ' + number(s.waitingForMiB) + ' MiB libres y ' + threads(s.waitingForThreads));
      } else {
        lines.push(
          'Queda en la operación · ' +
            clock(s.operationRemaining) +
            ' · En la fase · ' +
            clock(s.stageRemaining) +
            ' · En total · ' +
            clock(s.etaSeconds)
        );
      }
      lines.push(
        'CPU ' +
          number(s.cpu, 1) +
          ' % · ' +
          threads(s.threads) +
          (s.threads === 1 ? ' disponible' : ' disponibles') +
          ' para la fase · RAM ' +
          number(s.rssMiB) +
          ' MiB · Libres ' +
          number(s.availableMiB) +
          ' MiB'
      );
      if (s.pause) lines.push('Pausa solicitada. Se está completando la unidad actual.');
    }
    lines.push(
      'Picos del cálculo · CPU ' +
        number(s.peakCpu, 1) +
        ' % · RAM ' +
        number(s.peakMiB) +
        ' MiB · Disco libre ' +
        number(s.freeMiB / 1024, 1) +
        ' GiB'
    );
    lines.push(
      number(s.reused) +
        (s.reused === 1 ? ' reutilizado · ' : ' reutilizados · ') +
        number(s.built) +
        (s.built === 1 ? ' nuevo · ' : ' nuevos · ') +
        number(s.writeMiB, 1) +
        ' MiB escritos'
    );
    if (!running && s.state !== 'complete' && s.stage) {
      lines.push(
        'Última fase · ' +
          s.stage +
          (Number.isFinite(s.availableMiB) ? ' · ' + number(s.availableMiB) + ' MiB libres al parar' : '')
      );
    }
    if (s.message || s.pauseReason) lines.push(s.message || s.pauseReason);
  }
  if (s.lock?.what && (!s.lockId || s.lock.token !== s.lockId)) lines.push('Ocupa el equipo · ' + s.lock.what);
  if (['paused', 'interrumpida'].includes(s.state)) lines.push('Usa reanudar con el mismo alcance cuando haya recursos.');
  return lines.join('\n');
}
