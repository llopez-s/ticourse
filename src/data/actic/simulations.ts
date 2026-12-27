// The same pure models drive live previews, comparison snapshots and the
// accessibility text. All data and constraints belong to fictional exercises.
type Choice = { type: 'choices'; label: string; initial: number; options: string[] };
type Toggle = { type: 'toggle'; label: string; initial: number };
type Scale = {
  type: 'scale';
  label: string;
  initial: number;
  min: number;
  max: number;
  unit: string;
  divisor: number;
};
export type Control = Choice | Toggle | Scale;
export type Cell = string | number;
export interface Preview {
  columns: string[];
  rows: Cell[][];
  result: string;
  why: string;
  pass: boolean;
  bars?: { labels: string[]; values: number[]; max: number; unit: string };
  model?: { width: number; gap: number; wall: number; limit: number };
}
export interface Lab {
  focus: string;
  objective: [string, string];
  tip: string;
  controls: Control[];
  run: (values: number[], sample: number) => Preview;
}

const choose = (label: string, ...options: string[]): Choice => ({ type: 'choices', initial: 0, label, options });
const on = (label: string, initial = 0): Toggle => ({ type: 'toggle', label, initial });
const scale = (label: string, min: number, max: number, initial: number, unit: string, divisor = 1): Scale => ({
  type: 'scale',
  label,
  min,
  max,
  initial,
  unit,
  divisor,
});
export const cleanValues = (lab: Lab, values: number[] = []) =>
  lab.controls.map((field, i) => {
    const v = values[i];
    return Number.isInteger(v) &&
      (field.type === 'scale'
        ? v >= field.min && v <= field.max
        : v >= 0 && v < (field.type === 'choices' ? field.options.length : 2))
      ? v
      : field.initial;
  });
export const formatted = (n: number) => n.toLocaleString('ca-ES', { maximumFractionDigits: 2 });
const pct = (x: number, n: number) => (n ? formatted((100 * x) / n) + ' %' : 'Sense dades');

export const labs: Record<string, Lab> = {
  '1.1': {
    focus: '1.1.1',
    objective: [
      'Localitza només els dos balanços de préstecs de 2025 del Port. Els registres antics poden dir «cessions».',
      'Et falten les dues sèries de visites de la Vall del 2024. El catàleg també les anomena «entrades». Deixa fora els articles.',
    ],
    controls: [
      choose('Terme principal', 'Préstecs', 'Visites'),
      on('Inclou el sinònim amb OR'),
      choose('Seu', 'Qualsevol', 'Port', 'Vall'),
      choose('Any', 'Qualsevol', '2024', '2025'),
      on('Només balanços'),
    ],
    tip: 'Observa quins documents desapareixen amb cada filtre. El sinònim amplia la cerca i els filtres de procedència la restringeixen.',
    run: ([term, expand, place, year, kind], s) => {
      const list = ['Préstecs', 'Cessions', 'Visites', 'Entrades'];
      const series = Array.from({ length: 12 }, (_, i) => {
        const t = Math.floor(i / 6),
          r = i % 6;
        const base = t === 0 ? 1 : 2;
        return {
          id: 'F' + (i + 1),
          t,
          word: list[t * 2 + (r === 1 ? 1 : 0)],
          place: r === 2 ? 3 - base : base,
          year: r === 3 ? base : 3 - base,
          report: r < 4,
          good: t === s && r < 2,
        };
      });
      const hits = series.filter(
        (a) =>
          a.t === term &&
          (expand || a.word === list[term * 2]) &&
          (!place || a.place === place) &&
          (!year || a.year === year) &&
          (!kind || a.report),
      );
      const n = hits.filter((a) => a.good).length;
      return {
        columns: ['Fitxa', 'Títol', 'Tipus'],
        rows: hits.map((a) => [
          a.id,
          a.word + ' · ' + (a.place === 1 ? 'Port' : 'Vall') + ' ' + (2023 + a.year),
          a.report ? 'Balanç' : 'Article',
        ]),
        result: hits.length + ' documents · ' + n + ' dels 2 útils',
        pass: n === 2 && hits.length === 2,
        why: !n
          ? 'Comprova el terme, la seu i l’any.'
          : n === 1
            ? 'Un dels balanços fa servir un altre terme.'
            : hits.length > 2
              ? 'Tens els dos balanços i encara hi ha soroll.'
              : 'Pots desar la consulta i la data per repetir-la.',
      };
    },
  },
  '1.2': {
    focus: '1.2.5',
    objective: [
      'Construeix una vista amb una fila per préstec, inclosos els que esperen exemplar. El catàleg té 04 i 05, tots dos amb el títol «Far». La vista és pública. Només el personal pot veure els codis de lector.',
      'Un segon lot incorpora 07. Prepara la vista de revisió interna amb cada codi de lector i conserva també el préstec de 09, que encara no té fitxa.',
    ],
    controls: [
      choose('Camp per relacionar', 'Títol', 'Codi d’exemplar'),
      choose('Conserva', 'Només coincidències', 'Tots els préstecs'),
      on('Mostra els codis de lector', 1),
    ],
    tip: 'El títol es pot repetir. Un vincle pel codi únic evita que una mateixa operació aparegui en dos exemplars.',
    run: ([key, all, reader], s) => {
      const titles = ['04', '05', ...(s ? ['07'] : [])];
      const rows: Cell[][] = [];
      const loans = ['04', '05', '07', ...(s ? ['09'] : [])];
      for (const [i, code] of loans.entries()) {
        const matches = titles.filter((id) => (key ? id === code : code !== '09'));
        for (const ref of matches.length ? matches : all ? ['Pendent'] : [])
          rows.push(['P' + (i + 1) + ' · ' + code, ref, reader ? 'L' + (21 + i) : 'Ocult']);
      }
      return {
        columns: ['Préstec · codi', 'Fitxa', 'Lector'],
        rows,
        pass: !!key && !!all && reader === s,
        result: rows.length + ' files per a ' + loans.length + ' préstecs',
        why: !key
          ? 'El vincle per títol assigna el mateix préstec a diversos exemplars.'
          : !all
            ? 'Si descartes les files sense parella, no podràs resoldre-les quan arribi la fitxa.'
            : reader !== s
              ? s
                ? 'L’equip intern necessita el codi per revisar el registre.'
                : 'En la vista de consulta el codi personal sobra.'
              : 'Cada préstec conserva un lloc i es pot revisar la discrepància.',
      };
    },
  },
  '1.3': {
    focus: '1.3.6',
    objective: [
      'Al torn de matí del juny reparteix 12 places entre dos tallers. Dona cobertura a tota la demanda sense deixar places buides.',
      'Al torn de tarda del juliol disposes de 12 places. Reparteix l’espera entre els dos tallers de manera que la diferència sigui mínima.',
    ],
    controls: [
      choose('Mes', 'Juny', 'Juliol'),
      choose('Torn', 'Matí', 'Tarda'),
      scale('Places per a fotografia', 0, 12, 6, 'places'),
    ],
    tip: 'La llista d’espera és la part de la demanda que supera la capacitat. Un taller ple encara pot tenir tothom admès.',
    run: ([month, shift, n], s) => {
      const demand = [
        [8, 4],
        [5, 4],
        [10, 3],
        [5, 9],
      ][month * 2 + shift];
      const cap = [n, 12 - n];
      const left = demand.map((d, i) => Math.max(0, d - cap[i]));
      const rows = demand.map((d, i) => [i ? 'Ràdio' : 'Foto', d, cap[i], left[i]]);
      const diff = Math.abs(left[0] - left[1]);
      const total = left[0] + left[1];
      const right = month === s && shift === s;
      const pass = right && total === s * 2 && diff === 0;
      return {
        columns: ['Taller', 'Demanda', 'Places', 'Espera'],
        rows,
        result: total + ' en espera · ' + (total + 12 - demand[0] - demand[1]) + ' vacants',
        pass,
        bars: {
          labels: ['Foto · demanda', 'Foto · places', 'Ràdio · demanda', 'Ràdio · places'],
          values: [demand[0], n, demand[1], 12 - n],
          max: 12,
          unit: '',
        },
        why: !right
          ? 'La vista no correspon al mes i al torn de l’encàrrec.'
          : pass
            ? s
              ? 'Queda una persona a cada llista. Caldrien dues places més.'
              : 'Tots dos tallers queden plens sense cap persona en espera.'
            : s
              ? 'Compara els dos excedents amb la mateixa escala.'
              : 'Mou una plaça del taller amb vacants al que acumula espera.',
      };
    },
  },

  '2.1': {
    focus: '2.1.6',
    objective: [
      'Tens 10 crèdits. Arriba almenys a 60 persones de cada barri. Els canals tenen públics diferents i cada fila és la suma de les accions contractades.',
      'La ràdio ara arriba a la meitat de persones del Riu. Amb 12 crèdits assegura com a mínim 70 contactes únics a cada barri.',
    ],
    controls: [
      scale('Correus · 2 crèdits', 0, 4, 1, 'lots'),
      scale('Ràdio · 3 crèdits', 0, 4, 1, 'falques'),
      scale('Carpes · 2 crèdits', 0, 4, 0, 'torns'),
    ],
    tip: 'Canvia una partida cada vegada. Compara l’increment marginal de contactes al barri menys cobert amb el cost.',
    run: ([mail, radio, stand], s) => {
      const rates = s ? 10 : 20;
      const north = 25 * mail + 20 * radio + 5 * stand,
        river = 5 * mail + rates * radio + 25 * stand;
      const cost = 2 * mail + 3 * radio + 2 * stand,
        budget = s ? 12 : 10,
        goal = s ? 70 : 60;
      return {
        columns: ['Canal', 'Nord', 'Riu'],
        rows: [
          ['Correu', 25 * mail, 5 * mail],
          ['Ràdio', 20 * radio, rates * radio],
          ['Carpes', 5 * stand, 25 * stand],
          ['Total', north, river],
        ],
        bars: { labels: ['Nord', 'Riu'], values: [north, river], max: 200, unit: '' },
        result: cost + ' de ' + budget + ' crèdits · mínim assolit ' + Math.min(north, river),
        pass: cost <= budget && Math.min(north, river) >= goal,
        why:
          cost > budget
            ? 'La campanya excedeix el pressupost.'
            : Math.min(north, river) < goal
              ? 'El total pot amagar una manca de cobertura en un barri.'
              : 'Has cobert els dos públics. En una campanya real caldria comprovar coincidències entre canals.',
      };
    },
  },
  '2.2': {
    focus: '2.2.6',
    objective: [
      'Partiu de la versió 4, amb data dia 6 i sense annexos. La branca A afegeix l’ordre del dia i proposa el 8. La B afegeix subtítols i proposa el 9. Conserva les aportacions i deixa pendent la data.',
      'La comissió confirma el dia 8. La branca de subtítols conté una transcripció antiga. Publica l’ordre del dia i adjunta la transcripció revisada, amb una versió a la qual es pugui tornar.',
    ],
    controls: [
      on('Incorpora l’ordre del dia de la branca A'),
      choose('Transcripció', 'Cap', 'De la branca B', 'Revisada per la comissió'),
      choose('Data de sortida', 'Dia 9', 'Dia 8', 'Pendent de confirmar'),
      on('Desa una versió nova'),
    ],
    tip: 'Separa els canvis en camps diferents dels que competeixen pel mateix camp. Indica què queda subjecte a confirmació.',
    run: ([agenda, sub, date, save], s) => ({
      columns: ['Camp', 'Versió 4', 'Resultat'],
      rows: [
        ['Ordre del dia', 'Absent', agenda ? 'Afegit' : 'Absent'],
        ['Text accessible', 'Absent', ['Absent', 'Branca B', 'Revisat'][sub]],
        ['Data', 'Dia 6', ['Dia 9', 'Dia 8', 'Pendent'][date]],
      ],
      pass: !!agenda && sub === s + 1 && date === 2 - s && !!save,
      result: save ? 'Versió 5 · es pot recuperar la 4' : 'Es modifica l’única còpia',
      why: !save
        ? 'Si sobreescrius l’única còpia, perds el punt de retorn.'
        : date !== 2 - s
          ? 'Separa la data proposada de l’acord de la comissió.'
          : !agenda || sub !== s + 1
            ? 'Encara falta una aportació o s’ha agafat una versió inadequada.'
            : 'L’historial conserva l’origen i els canvis compatibles.',
    }),
  },
  '2.3': {
    focus: '2.3.1',
    objective: [
      'Hi ha 100 persones convidades al Pla i 50 al Puig. Afegeix 10 respostes noves fins a igualar la participació relativa. Cada resposta prové d’una persona diferent.',
      'Ara hi ha 50 convidades al Pla i 150 al Puig. Afegeix 20 respostes en total per igualar les dues taxes de participació.',
    ],
    controls: [
      scale('Respostes noves del Pla', 0, 20, 0, 'respostes'),
      scale('Respostes noves del Puig', 0, 20, 0, 'respostes'),
    ],
    tip: 'Calcula la taxa respecte de les persones convidades de cada zona. Dues quantitats iguals poden representar proporcions molt diferents.',
    run: ([a, b], s) => {
      const [x, y, n, m] = s ? [10, 10, 50, 150] : [20, 15, 100, 50];
      const total = s ? 20 : 10;
      const same = (x + a) * m === (y + b) * n;
      return {
        columns: ['Grup', 'Respostes', 'Taxa'],
        rows: [
          ['Pla', x + a + ' / ' + n, pct(x + a, n)],
          ['Puig', y + b + ' / ' + m, pct(y + b, m)],
        ],
        result: a + b + ' de ' + total + ' respostes afegides',
        pass: same && a + b === total,
        bars: { labels: ['Pla', 'Puig'], values: [(100 * (x + a)) / n, (100 * (y + b)) / m], max: 100, unit: '%' },
        why:
          a + b !== total
            ? 'Revisa la mida de la segona ronda.'
            : !same
              ? 'Mou part de la captació cap al grup amb una taxa inferior.'
              : 'Les taxes coincideixen. Encara cal revisar a qui deixa fora el canal utilitzat.',
      };
    },
  },

  '3.1': {
    focus: '3.1.4',
    objective: [
      'Fes aparèixer «Activitat» i «Balanç» a l’índex, amb el mateix nivell. Vincula el recompte del trimestre i fes que l’índex es pugui actualitzar.',
      'Afegeix «Assistència» dins d’«Activitat» i conserva «Balanç» com a secció germana. La font ha passat de 27 a 36 sessions. Actualitza tots els camps.',
    ],
    controls: [
      choose('Estil de les seccions', 'Negreta', 'Encapçalament 2', 'Cos del text'),
      choose('Paràgraf «Assistència»', 'Cos del text', 'Encapçalament 2', 'Encapçalament 3'),
      on('Vincula el total a la font'),
      on('Regenera l’índex automàtic'),
    ],
    tip: 'La mida de lletra modifica l’aparença. Els estils d’encapçalament determinen l’esquema i el nivell de cada apartat.',
    run: ([section, part, link, update], s) => {
      const base = section === 1;
      const child = part === (s ? 2 : 0);
      const rows: Cell[][] = [['1', 'Informe del taller']];
      if (update) {
        if (base) rows.push(['1.1', 'Activitat']);
        if (part) rows.push([!base ? 'Sense secció' : part === 2 ? '1.1.1' : '1.2', 'Assistència']);
        if (base) rows.push([part === 1 ? '1.3' : '1.2', 'Balanç']);
      }
      return {
        columns: ['Índex', 'Entrada'],
        rows,
        pass: base && child && !!link && !!update,
        result: (link ? (s ? 36 : 27) : 21) + ' sessions · ' + (link ? 'camp vinculat' : 'xifra escrita'),
        why: !update
          ? 'Falta regenerar l’índex a partir dels estils.'
          : !base
            ? 'Falten les dues seccions principals.'
            : !child
              ? 'Revisa si «Assistència» ha de sortir a l’índex i amb quin nivell.'
              : !link
                ? 'El recompte manual encara mostra el trimestre anterior.'
                : 'L’índex i el recompte reflecteixen els canvis del document.',
      };
    },
  },
  '3.2': {
    focus: '3.2.4',
    objective: [
      'Publica la guia web. La imatge explica la sortida accessible, cal mantenir-ne el crèdit i el text equivalent. A la primera seu es permeten imatges externes.',
      'Trasllada la guia al campus, que bloqueja els recursos de tercers. Mantén el mapa visible i atribuït, explica el recorregut i comprova que queda dins una pantalla de 320 píxels.',
    ],
    controls: [
      choose('Origen del plànol', 'Enllaç extern', 'Còpia local autoritzada', 'Elimina el recurs'),
      choose('Alternativa', 'Cap', 'mapa.png', 'Accés per la rampa de llevant'),
      on('Mostra obra, autora, llicència i modificacions'),
      choose('Amplada', '720 píxels fixos', '100 % del contenidor'),
    ],
    tip: 'Comprova la versió de text, les restriccions de la destinació i la mida del recurs en una pantalla petita.',
    run: ([src, alt, by, fluid], s) => {
      const loaded = src !== 2 && (!s || src === 1);
      const overflow = !!s && !fluid;
      return {
        columns: ['Element', 'Resultat'],
        rows: [
          ['Mapa', loaded ? 'Disponible' : src === 2 ? 'Omès' : 'Bloquejat'],
          ['Text', ['Buit', 'mapa.png', 'Accés per la rampa de llevant'][alt]],
          ['Autoria', by ? 'La porta · A. Riu · CC BY 4.0 · retoc' : 'Omesa'],
          ['Amplada', overflow ? '400 px fora de pantalla' : 'Hi cap'],
        ],
        result: loaded && !overflow ? 'Mapa visible' : 'Cal revisar la previsualització',
        pass: loaded && !overflow && !!by && alt === 2,
        why: !loaded
          ? 'La destinació ha de poder obtenir la imatge.'
          : overflow
            ? 'El recurs sobrepassa la pàgina.'
            : alt !== 2
              ? 'Sense la imatge cal poder trobar la porta.'
              : !by
                ? 'S’ha perdut el peu amb els crèdits.'
                : 'La informació és accessible en la vista gràfica i en text.',
      };
    },
  },
  '3.3': {
    focus: '3.3.2',
    objective: [
      'Ajusta una ranura en U per a un tauler de 16 mm. Deixa 0,3 mm a cada costat, dues parets d’almenys 3 mm i una amplada total de fins a 23 mm.',
      'El nou tauler fa 22 mm. El marge és de 0,5 mm a cada costat i les parets han de fer com a mínim 4 mm. Tria el perfil més petit on càpiga la peça.',
    ],
    controls: [
      scale('Tauler', 14, 25, 18, 'mm'),
      scale('Marge a cada costat', 0, 10, 1, 'mm', 10),
      scale('Paret', 1, 6, 2, 'mm'),
      choose('Límit del perfil', '23 mm', '30 mm', '34 mm'),
    ],
    tip: 'Per passar de la mida del tauler a la del buit has d’afegir el marge dues vegades. L’amplada exterior inclou a més les dues parets.',
    run: ([board, space, wall, profile], s) => {
      const gap = (10 * board + 2 * space) / 10,
        width = gap + wall * 2,
        limit = [23, 30, 34][profile];
      const fit = board === (s ? 22 : 16) && space === (s ? 5 : 3);
      const good = wall >= 3 + s;
      const inside = width <= limit && profile === s * 2;
      return {
        columns: ['Cota', 'Càlcul', 'Mil·límetres'],
        rows: [
          ['Ranura', board + ' + 2 × ' + formatted(space / 10), formatted(gap)],
          ['Exterior', formatted(gap) + ' + 2 × ' + wall, formatted(width)],
          ['Marge del perfil', limit + ' − ' + formatted(width), formatted(limit - width)],
        ],
        model: { width, gap, wall, limit },
        pass: fit && good && inside,
        result: 'Amplada ' + formatted(width) + ' mm · ' + (width > limit ? 'fora del perfil' : 'dins del perfil'),
        why: !fit
          ? 'Comprova la mida interior i el joc als dos costats.'
          : !good
            ? 'Les parets queden per sota del mínim de l’encàrrec.'
            : !inside
              ? 'Ajusta la paret o el límit del perfil indicat.'
              : 'El model compleix les cotes simulades. Falten proves físiques de material i tolerància abans de fabricar.',
      };
    },
  },
  '3.4': {
    focus: '3.4.3',
    objective: [
      'La sala admet 8 persones. Configura la porta perquè deixi passar només si hi ha lloc. En absència de lectura demana revisió.',
      'L’aforament baixa a 6. Si el senyal és antic cal actualitzar-lo abans de deixar passar ningú. Fes passar totes les proves automàtiques.',
    ],
    controls: [
      scale('Límit programat', 5, 9, 7, 'places'),
      choose('Deixa passar amb ocupació', 'Menor o igual al límit', 'Menor que el límit', 'Superior al límit'),
      choose('Sense lectura', 'Considera zero', 'Demana revisió'),
      on('Rebutja lectures antigues'),
    ],
    tip: 'Prova el valor just inferior al límit, el mateix límit i el valor següent. Tracta una lectura buida com una excepció independent.',
    run: ([limit, compare, hold, stale], s) => {
      const cap = s ? 6 : 8;
      const rows: Cell[][] = [];
      for (const [i, x] of [cap - 1, cap, cap + 1, null, ...(s ? [2] : [])].entries()) {
        const allowed = compare === 0 ? (x ?? 0) <= limit : compare === 1 ? (x ?? 0) < limit : (x ?? 0) > limit;
        const action = (x === null && hold) || (i === 4 && stale) ? 'Revisa' : allowed ? 'Passa' : 'Espera';
        const expected = i >= 3 ? 'Revisa' : i === 0 ? 'Passa' : 'Espera';
        rows.push([
          i === 4 ? '2 · antic' : (x ?? 'Buit'),
          action,
          action === expected ? 'Correcte' : 'Revisa la regla',
        ]);
      }
      const errors = rows.filter((r) => r[2] !== 'Correcte').length;
      return {
        columns: ['Sensor', 'Porta', 'Prova'],
        rows,
        result: rows.length - errors + ' de ' + rows.length + ' proves correctes',
        pass: !errors && limit === cap,
        why: errors
          ? 'La taula mostra les entrades que encara fan fallar la regla.'
          : limit !== cap
            ? 'Les mostres passen però el valor configurat no coincideix amb l’aforament publicat.'
            : 'La regla inclou els valors de frontera i les excepcions del torn.',
      };
    },
  },

  '4.1': {
    focus: '4.1.7',
    objective: [
      'Hi ha 34 reserves confirmades. La còpia de les 9 h en té 30 i la de les 10 h, 32. Només s’han verificat aquestes dues. El registre de recepció inclou les reserves 32 a 34. Reconstrueix la llista sense duplicats en una zona de prova.',
      'La còpia de les 11 h supera la comprovació i conté 34 reserves. Ara en calen 36. El registre de les 11 h cobreix la 34 a la 36. Tria el punt verificat més recent i comprova la reobertura.',
    ],
    controls: [
      choose('Instantània', '9 h', '10 h', '11 h'),
      choose('Registre de recepció', 'Sense registre', 'Afegeix totes les files', 'Uneix per codi únic'),
      on('Restaura en una còpia de treball'),
      on('Comprova la lectura i una reserva de prova'),
    ],
    tip: 'El nombre de reserves per si sol pot enganyar. Busca tant els buits com les files que comparteixen identificador.',
    run: ([backup, join, safe, verify], s) => {
      const base = 30 + backup * 2,
        goal = 34 + 2 * s,
        known = backup < 2 || !!s;
      const extra = join ? Math.min(3, goal - base) : 0;
      const dup = join === 1 ? 3 - extra : 0;
      const missing = goal - base - extra;
      return {
        columns: ['Control', 'Resultat'],
        rows: [
          ['Còpia', known ? base + ' reserves' : 'Sense verificar'],
          ['Files repetides', dup],
          ['Reserves que falten', missing],
          ['Entorn', safe ? 'Prova' : 'Servei principal'],
          ['Prova funcional', verify && safe ? 'Executada' : 'Pendent'],
        ],
        result: base + extra + dup + ' files · ' + (base + extra) + ' codis únics',
        pass: known && !missing && !dup && !!safe && !!verify && backup === s + 1,
        why: !known
          ? 'Encara no s’ha verificat la còpia triada.'
          : !safe
            ? 'Comprova l’operació en una còpia aïllada abans d’autoritzar l’obertura.'
            : missing || dup
              ? 'Compara el registre nou amb els identificadors ja restaurats.'
              : !verify
                ? 'Una llista completa encara necessita una prova funcional.'
                : 'Pots documentar les comprovacions i sol·licitar la reobertura.',
      };
    },
  },
  '4.2': {
    focus: '4.2.4',
    objective: [
      'L’acord del taller exigeix grups d’almenys 4 respostes. Publica el detall més útil que compleixi aquest criteri sense codis ni edats individuals.',
      'Ara demanen grups d’almenys 6. Les audiències del Port i dels Horts han canviat. Publica la vista més detallada admesa.',
    ],
    controls: [
      choose('Agrupació', 'Per franja i barri', 'Per barri', 'Total'),
      on('Inclou els codis de participant', 1),
      on('Afegeix les edats exactes', 1),
    ],
    tip: 'Agrega les files abans de publicar i examina la mida del grup més petit. No hi ha un llindar universal que garanteixi anonimat.',
    run: ([level, ids, ages], s) => {
      const counts = s ? [1, 4, 4, 3] : [2, 2, 1, 7];
      const groups = level === 0 ? counts : level === 1 ? [counts[0] + counts[1], counts[2] + counts[3]] : [12];
      const names = [
        ['Port · matí', 'Port · tarda', 'Horts · matí', 'Horts · tarda'],
        ['Port', 'Horts'],
        ['Conjunt'],
      ][level];
      const min = Math.min(...groups);
      const required = s ? 6 : 4,
        details = ids || ages;
      return {
        columns: ['Grup', 'Mida', 'Camps extra'],
        rows: groups.map((n, i) => [
          names[i],
          n,
          [ids ? 'Codis' : '', ages ? 'Edats' : ''].filter(Boolean).join(' i ') || 'Cap',
        ]),
        result: 'Grup mínim de ' + min + ' · criteri del taller ' + required,
        pass: !details && level === 1 + s,
        why: details
          ? 'La vista exposa camps individuals que el resum no necessita.'
          : min < required
            ? 'Hi ha grups massa petits per a l’acord de publicació.'
            : level > s + 1
              ? 'Pots mantenir més detall sense infringir l’acord del taller.'
              : 'La vista compleix l’encàrrec. Revisa també què es podria deduir creuant-la amb altres dades.',
      };
    },
  },
  '4.3': {
    focus: '4.3.6',
    objective: [
      'La sala obre 10 h al dia. Necessita 6 h de lectura activa i una pausa amb lector sense interrupcions. Redueix el consum a 390 Wh al dia o menys.',
      'Amb el grup de tarda calen 8 h actives. Mantén el suport de lectura i ajusta el consum a un màxim de 500 Wh. La pantalla en repòs gasta 4 W i l’equip apagat no en gasta.',
    ],
    controls: [
      scale('Hores actives', 4, 10, 9, 'h'),
      scale('Hores en repòs de les restants', 0, 6, 1, 'h'),
      on('Activa el mode de 60 W en comptes de 85 W'),
      on('Exclou el lector de la suspensió automàtica'),
    ],
    tip: 'Reserva primer les hores de servei. Cada hora activa consumeix la potència en watts multiplicada per una hora. Només queden deu hores per repartir.',
    run: ([hours, sleep, eco, assist], s) => {
      const off = 10 - hours - sleep,
        power = eco ? 60 : 85,
        wh = power * hours + 4 * sleep;
      return {
        columns: ['Mode', 'Hores', 'Wh'],
        rows: [
          ['Actiu', hours, power * hours],
          ['Repòs', sleep, 4 * sleep],
          ['Apagat', off >= 0 ? off : 'Se solapa', 0],
        ],
        result:
          off < 0
            ? 'Horari incompatible'
            : formatted(wh) + ' Wh al dia · ' + formatted((5 * wh) / 1000) + ' kWh en 5 dies',
        pass: off >= 0 && hours >= 6 + 2 * s && !!assist && wh <= (s ? 500 : 390),
        why:
          off < 0
            ? 'Les franges sumen més de deu hores.'
            : hours < 6 + 2 * s || !assist
              ? 'No es garanteixen totes les hores de lectura amb suport.'
              : wh > (s ? 500 : 390)
                ? 'Compara el consum actiu amb el del mode de baix consum.'
                : 'El calendari reserva les hores necessàries i manté el lector actiu durant l’ús.',
      };
    },
  },
  '4.4': {
    focus: '4.4.3',
    objective: [
      'Presenta una biografia i una mostra professional. La visita ha de poder escriure a l’equip sense arribar al perfil privat. La foto de grup encara espera permís.',
      'Una entitat aprova la foto de grup per al directori intern. Mostra-la només a les persones de l’entitat. Mantén la via de contacte pública i separa els dos perfils.',
    ],
    controls: [
      on('Mostra una biografia professional'),
      on('Enllaça el perfil familiar', 1),
      choose('Contacte', 'Telèfon particular', 'Bústia de l’equip', 'Cap'),
      choose('Mostra de feina', 'Fitxa de client', 'Exemple amb dades inventades', 'Cap'),
      choose('Foto de grup', 'Pública', 'Directori intern', 'Oculta'),
    ],
    tip: 'Revisa què veuria algú que no ha iniciat sessió i compara-ho amb el directori. Abans de canviar l’audiència comprova l’abast del permís.',
    run: ([bio, family, contact, sample, pic], s) => {
      const pass = !!bio && !family && contact === 1 && sample === 1 && pic === 2 - s;
      return {
        columns: ['Element', 'Públic', 'Directori'],
        rows: [
          ['Perfil', bio ? 'Trajectòria' : 'Buit', bio ? 'Trajectòria' : 'Buit'],
          ['Família', family ? 'Enllaçada' : 'Separada', family ? 'Enllaçada' : 'Separada'],
          ['Contacte', ['Privat', 'Equip', 'Cap'][contact], ['Privat', 'Equip', 'Cap'][contact]],
          ['Exemple', ['Client', 'Fictici', 'Cap'][sample], ['Client', 'Fictici', 'Cap'][sample]],
          ['Foto', !pic ? 'Visible' : 'Oculta', pic < 2 ? 'Visible' : 'Oculta'],
        ],
        pass,
        result: pass ? 'Les dues vistes compleixen l’encàrrec' : 'Revisa qui pot veure cada element',
        why:
          family || !contact || !sample
            ? 'Encara hi ha un vincle personal o una dada de tercers a la vista pública.'
            : pic !== 2 - s
              ? 'Ajusta l’audiència de la foto al permís concret.'
              : pass
                ? 'El públic pot valorar la feina i escriure a l’equip.'
                : 'Comprova la biografia, la via de contacte i la mostra.',
      };
    },
  },
  '4.5': {
    focus: '4.5.2',
    objective: [
      'Publica una versió traduïda d’un únic dibuix en un fullet de venda. Conserva l’autoria, la font, la llicència i la indicació dels canvis. La política del fullet permet compartir amb la mateixa llicència.',
      'L’entitat vol redistribuir un gràfic íntegre sense cap modificació. Té permís per usar-lo amb la condició CC BY-ND. Prepara els crèdits i publica aquesta versió exacta.',
    ],
    controls: [
      choose(
        'Recurs',
        'Gràfic · CC BY-ND',
        'Dibuix del parc · CC BY',
        'Dibuix del riu · CC BY-SA',
        'Dibuix del pont · CC BY-NC',
      ),
      choose('Acció', 'Traducció', 'Còpia íntegra'),
      on('Afegeix autoria, font i llicència'),
      on('Indica que hi ha canvis'),
      on('Mantén CC BY-SA a l’adaptació'),
    ],
    tip: 'En aquesta simulació la traducció modifica el text creatiu del dibuix. Comprova els límits d’ús comercial, la difusió de modificacions i les condicions per compartir.',
    run: ([asset, copy, credit, modified, alike], s) => {
      const usable = s
        ? asset === 0 && copy === 1
        : !copy && ((asset === 1 && !alike) || (asset === 2 && !!alike));
      const pass = !!usable && !!credit && modified === 1 - s && !(!asset && alike);
      return {
        columns: ['Camp', 'Peu de la publicació'],
        rows: [
          ['Obra', ['Gràfic', 'Parc', 'Riu', 'Pont'][asset]],
          ['Autoria i font', credit ? 'Joana Vila · Fons local' : 'Sense atribució'],
          ['Llicència', credit ? ['CC BY-ND', 'CC BY', 'CC BY-SA', 'CC BY-NC'][asset] + ' 4.0' : 'Omesa'],
          ['Versió', modified ? 'Adaptada' : 'Íntegra'],
        ],
        pass,
        result: pass ? 'Peu preparat per revisar' : 'Hi ha condicions pendents',
        why: !usable
          ? 'Revisa si la finalitat i la versió es poden compartir amb les condicions seleccionades.'
          : !credit
            ? 'La font ha d’acompanyar l’obra.'
            : !pass
              ? 'El peu o la llicència indicada no coincideix amb l’edició.'
              : 'Comprova també que els enllaços a la font i la llicència acompanyin el peu.',
      };
    },
  },

  '5.1': {
    focus: '5.1.6',
    objective: [
      'Vuit visites necessiten 3 Mb/s cadascuna. Reserva 8 Mb/s per al personal i tria el pla més petit amb prou capacitat. Les visites només han de poder arribar a internet.',
      'Un grup de dotze visites utilitza vídeo a 5 Mb/s. El personal reserva 10 Mb/s. Conserva la impressora al seu grup i tria el pla mínim que cobreix la suma.',
    ],
    controls: [
      choose('Connexió', '30 Mb/s', '50 Mb/s', '80 Mb/s'),
      scale('Reserva del personal', 0, 12, 5, 'Mb/s'),
      on('Separa les visites del personal'),
      choose('Impressora', 'Tota l’aula', 'Només personal', 'Sense connexió'),
    ],
    tip: 'Calcula el consum simultani de les visites i afegeix la reserva. Verifica després l’accés a la impressora des dels dos perfils.',
    run: ([tier, reserved, separate, printer], s) => {
      const speed = [30, 50, 80][tier],
        need = s ? 60 : 24,
        target = s ? 10 : 8,
        free = speed - reserved - need;
      const valid = !!separate && printer === 1;
      return {
        columns: ['Perfil', 'Mb/s', 'Impressora'],
        rows: [
          ['Personal', reserved, printer === 2 ? 'No' : 'Sí'],
          ['Visites', Math.min(need, speed - reserved), !printer ? 'Sí' : 'No'],
        ],
        result: free < 0 ? 'Falten ' + -free + ' Mb/s' : 'Queden ' + free + ' Mb/s lliures',
        pass: valid && tier === s + 1 && reserved === target,
        why: !valid
          ? 'Revisa la separació de grups i qui pot imprimir.'
          : reserved !== target
            ? 'La reserva no coincideix amb l’acord de l’aula.'
            : free < 0
              ? 'Les visites no poden treballar alhora amb aquest enllaç.'
              : tier !== s + 1
                ? 'Un pla més petit també cobreix la demanda.'
                : 'El repartiment quadra en condicions ideals. Mesura el rendiment real en una prova de grup.',
      };
    },
  },
  '5.2': {
    focus: '5.2.2',
    objective: [
      'El tràmit demana identificació i acceptació personal, però no signatura. Simula l’enviament únic i comprova que queda rebut. No escriguis cap dada real.',
      'Apareix una interrupció després de la signatura. L’historial ja conté l’assentament T7. Recupera el justificant correcte sense trametre cap duplicat.',
    ],
    controls: [
      choose('Perfil que actua', 'Persona de suport', 'Titular'),
      choose('Acció inicial', 'Torna a enviar', 'Identifica i revisa', 'Consulta l’historial'),
      choose('Operació', 'Envia després d’acceptar', 'Recupera el rebut', 'Surt sense desar'),
      on('Contrasta el codi amb l’assentament'),
    ],
    tip: 'Qui acompanya pot explicar cada camp. La titular controla la identificació i el consentiment. Revisa primer si la sol·licitud ja ha quedat registrada.',
    run: ([owner, first, action, compare], s) => {
      const submissions = s + (first === 0 ? 1 : 0) + (action === 0 ? 1 : 0);
      const receipt = submissions === 1 && action !== 2;
      const correct = owner === 1 && first === 1 + s && action === s && !!compare;
      return {
        columns: ['Comprovació', 'Estat simulat'],
        rows: [
          ['Control', owner ? 'Titular' : 'Persona de suport'],
          ['Registres', submissions],
          ['Justificant', receipt ? (s ? 'T7' : 'R2') : 'Sense rebut únic'],
          ['Comparació', receipt && compare ? 'El codi coincideix' : 'Pendent'],
        ],
        result: correct ? 'Tràmit justificat' : 'Revisa el recorregut',
        pass: correct,
        why:
          submissions > 1
            ? 'S’ha generat una segona tramesa. Comprova l’historial abans de repetir.'
            : !owner
              ? 'La persona de suport ha assumit una decisió que correspon a la titular.'
              : !receipt || first !== 1 + s
                ? 'Cal seguir el camí que correspon a l’estat de l’expedient.'
                : !correct
                  ? 'Revisa l’operació i verifica el rebut.'
                  : 'La titular conserva un únic justificant verificat.',
      };
    },
  },
  '5.3': {
    focus: '5.3.1',
    objective: [
      'Tens 4 sessions de pràctica. Cada sessió puja un nivell fins al màxim de 3. Cobreix només les diferències necessàries i reserva una demostració autònoma.',
      'L’equip canvia d’eina i de prioritats. Cobreix els tres nous mínims amb 5 sessions i prepara una comprovació amb un cas diferent.',
    ],
    controls: [
      scale('Taules', 0, 3, 1, 'sessions'),
      scale('Accessibilitat', 0, 3, 1, 'sessions'),
      scale('Formularis', 0, 3, 1, 'sessions'),
      choose('Comprovació', 'Assistència', 'Repetició amb guia', 'Cas nou sense ajuda'),
    ],
    tip: 'Resta el nivell observat del nivell que exigeix la tasca. Una sessió per sobre del mínim no resol el desajust d’una altra tasca.',
    run: ([a, b, c, check], s) => {
      const target = s ? [2, 3, 3] : [3, 2, 2];
      const rows = [a, b, c].map((n, i) => [
        ['Taules', 'Accessibilitat', 'Formularis'][i],
        1,
        Math.min(1 + n, 3),
        target[i],
      ]);
      const gaps = rows.filter((r) => Number(r[2]) < Number(r[3])).length;
      return {
        columns: ['Tasca', 'Inici', 'Previst', 'Mínim'],
        rows,
        result: a + b + c + ' de ' + (4 + s) + ' sessions · ' + gaps + ' tasques per cobrir',
        pass: !gaps && a + b + c === 4 + s && check === 2,
        why:
          a + b + c > 4 + s
            ? 'El pla supera les hores disponibles.'
            : gaps
              ? 'Comprova la distància entre el nivell previst i el mínim de cada tasca.'
              : check !== 2
                ? 'Com sabràs si ho saben fer sense guia?'
                : 'Hi ha una oportunitat de mostrar l’aprenentatge amb dades diferents. Verifica el resultat real després de formar l’equip.',
      };
    },
  },
  '5.4': {
    focus: '5.4.3',
    objective: [
      'La pantalla tarda massa a obrir-se amb 25 persones. Aïlla un canvi que redueixi la mediana a 3 segons o menys sense modificar la càrrega.',
      'A 50 persones torna el retard. Fes una prova comparable i identifica una sola intervenció amb mediana de 3 segons o menys.',
    ],
    controls: [
      choose('Càrrega de la prova', '10 persones', '25 persones', '50 persones'),
      on('Ajorna l’actualització dels informes'),
      on('Activa la memòria cau compartida'),
      on('Canvia el tema de pantalla'),
    ],
    tip: 'Una mesura només és comparable si mantens la mateixa càrrega. Prova un sol canvi, observa les tres mesures i ordena-les per trobar el valor central.',
    run: ([size, defer, cache, theme], s) => {
      const baseline = [3, 6, 9] as const,
        start = baseline[s + 1],
        raw = baseline[size];
      const modified = Math.max(1, raw - (defer ? 3 : 0) - (cache ? (size === 2 ? 6 : 1) : 0));
      const list = (n: number) => [n + 2, Math.max(1, n - 1), n];
      const before = list(start),
        after = list(modified),
        count = defer + cache + theme;
      return {
        columns: ['Mostra', 'Abans (s)', 'Després (s)'],
        rows: before.map((n, i) => [i + 1, n, after[i]]),
        result: 'Mediana de ' + start + ' a ' + modified + ' s · ' + count + ' canvis',
        pass: size === s + 1 && modified <= 3 && count === 1,
        why:
          size !== s + 1
            ? 'La càrrega és diferent. La millora aparent pot ser deguda a menys ús.'
            : count !== 1
              ? 'Per atribuir la diferència a una causa cal variar un únic factor.'
              : modified > 3
                ? 'Encara no s’assoleix el criteri. Prova una hipòtesi diferent.'
                : 'Es compleix el llindar en aquest assaig. Guarda les condicions per repetir-lo i prepara el retorn si empitjora.',
      };
    },
  },
};
