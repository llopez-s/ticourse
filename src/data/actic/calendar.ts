// Suggested time, never an unlock condition.
export const WEEKS: [string, number, number][] = [
  ['Acollida i diagnosi. Cerca de fonts i catàleg de la biblioteca (1.1 i 1.2).', 300, 0],
  ['Reserves i anàlisi de dades (1.3). Repte de la Biblioteca central.', 300, 0],
  ['Campanyes, treball compartit i participació ciutadana (2.1 a 2.3).', 300, 0],
  ['Repte de la Plaça de les entitats. Informe dinàmic (3.1).', 240, 60],
  ['Guia multimèdia i disseny 3D (3.2 i 3.3).', 270, 30],
  ['Programació del torn (3.4). Repte del Taller de fabricació.', 270, 30],
  ['Recuperació, privacitat i benestar digital (4.1 a 4.3).', 255, 45],
  ['Identitat i civisme (4.4 i 4.5). Repte de l’Oficina de ciutadania.', 285, 15],
  ['Aula connectada, tràmits i primera part de la formació de l’equip (5.1, 5.2 i 30 min de 5.3).', 300, 0],
  ['Resta de 5.3, incidència recurrent (5.4) i repte del Centre de suport.', 300, 0],
  ['Simulacre A i revisió. Després, pràctica centrada en els errors detectats.', 150, 150],
  ['Pràctica amb casos nous. Després, simulacre B i revisió final.', 150, 150],
];
export function duration(minutes: number) {
  if (!minutes) return '0 min';
  return (
    (minutes >= 60 ? Math.floor(minutes / 60) + ' h' : '') +
    (minutes % 60 ? (minutes >= 60 ? ' ' : '') + (minutes % 60) + ' min' : '')
  );
}
export function allocation(id: string, minutes: number) {
  const demo = id === 'ac4m3' && minutes === 75 ? 12 : Math.round(minutes / 6);
  const guide = Math.round(minutes / 3);
  return [demo, guide, minutes - demo - guide];
}
