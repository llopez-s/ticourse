/** Original practice descriptors mapped, in source order, to the expanded
 * ACTIC 2026 curriculum, pp. 43–62. The last digit of an outcome is our
 * internal ordinal, not an additional official indicator. */
export const SYLLABUS =
  'https://actic.gencat.cat/web/.content/01_informacio/documents/arxius/Curr_formatiu_ACTIC_2026_CA_def.pdf';
export const OFFICIAL_EXAM = 'https://actic.gencat.cat/ca/la-prova/actic_provaavac/index.html';
export const DISTRICTS = [
  {
    id: 'ac1',
    num: 1,
    name: 'Biblioteca central',
    domain: 'Informació i dades',
    icon: '📚',
    person: 'Laia',
    role: 'Bibliotecària',
    brief: 'Defensa una proposta d’horaris amb dades que l’equip pugui comprovar.',
    challenge: 'Horaris amb criteri',
  },
  {
    id: 'ac2',
    num: 2,
    name: 'Plaça de les entitats',
    domain: 'Comunicació i col·laboració',
    icon: '✉️',
    person: 'Nil',
    role: 'Dinamitzador veïnal',
    brief: 'Coordina una consulta oberta i fes arribar les conclusions a totes les entitats.',
    challenge: 'La veu del barri',
  },
  {
    id: 'ac3',
    num: 3,
    name: 'Taller de fabricació',
    domain: 'Creació i fabricació digital',
    icon: '🛠️',
    person: 'Aina',
    role: 'Dissenyadora del taller',
    brief: 'Organitza un servei de fabricació amb una peça a mida, reserves i instruccions accessibles.',
    challenge: 'Un taller per a tothom',
  },
  {
    id: 'ac4',
    num: 4,
    name: 'Oficina de ciutadania',
    domain: 'Seguretat, benestar i civisme',
    icon: '🌿',
    person: 'Samira',
    role: 'Tècnica de ciutadania',
    brief: 'Revisa una campanya abans de fer-la pública. Protegeix les persones i respecta les autories.',
    challenge: 'Abans de publicar',
  },
  {
    id: 'ac5',
    num: 5,
    name: 'Centre de suport',
    domain: 'Autonomia i resolució de problemes',
    icon: '🧭',
    person: 'Pau',
    role: 'Responsable de suport',
    brief: 'Posa en marxa l’aula i comprova que l’equip pot mantenir-la quan no hi siguis.',
    challenge: 'L’aula torna a obrir',
  },
] as const;

export interface Outcome {
  key: string;
  action: string;
  type: 'P' | 'A' | 'C';
  ai?: boolean;
}
export interface Aim {
  code: string;
  title: string;
  page: number;
  outcomes: Outcome[];
}
export interface Mission {
  id: string;
  sectionId: string;
  code: string;
  title: string;
  minutes: number;
  goal: string;
  base: string;
  transfer: string;
  file: string;
  simulation: string;
  aims: Aim[];
}

export const MISSIONS: Mission[] = [
  {
    id: 'ac1m1',
    sectionId: 'ac1',
    code: '1.1',
    title: 'Una font en dubte',
    minutes: 120,
    goal: 'Contrastar fonts especialitzades i justificar com es comprovaria una resposta generada amb IA.',
    base: 'Filtres, dates i autories',
    transfer: 'Contrastar dues dades de lectura que semblen incompatibles',
    simulation: 'Cercador d’arxiu',
    file: 'Fitxa de fonts i historial de cerques',
    aims: [
      {
        code: '1.1.1',
        title: 'Trobar estadístiques locals',
        page: 43,
        outcomes: [
          { key: '1.1.1.1', action: 'Afina una consulta sorollosa amb filtres', type: 'P' },
          { key: '1.1.1.2', action: 'Justifica quan convé canviar de cercador', type: 'C' },
          { key: '1.1.1.3', action: 'Desa la consulta perquè es pugui repetir', type: 'P' },
        ],
      },
      {
        code: '1.1.3',
        title: 'Escollir una base documental',
        page: 43,
        outcomes: [
          { key: '1.1.3.1', action: 'Troba la sèrie adequada en un catàleg especialitzat', type: 'P' },
          {
            key: '1.1.3.2',
            action: 'Justifica la tria amb data, autoria, evidència i possibles biaixos',
            type: 'C',
          },
        ],
      },
      {
        code: '1.1.5',
        title: 'Acompanyar una companya nova',
        page: 43,
        outcomes: [
          { key: '1.1.5.1', action: 'Corregeix la seva estratègia de cerca', type: 'A' },
          {
            key: '1.1.5.2',
            action: 'Reformula una petició a la IA i verifica les referències',
            type: 'P',
            ai: true,
          },
          { key: '1.1.5.3', action: 'Li ensenya a distingir opinió i dada', type: 'P' },
          { key: '1.1.5.4', action: 'Deixa una guia breu que una tercera persona pot seguir', type: 'P' },
        ],
      },
      {
        code: '1.1.6',
        title: 'Depurar la biblioteca de fonts',
        page: 43,
        outcomes: [
          { key: '1.1.6.1', action: 'Contrasta dues versions de la xifra', type: 'P' },
          { key: '1.1.6.2', action: 'Explica a l’equip com valorar la credibilitat', type: 'P' },
          { key: '1.1.6.3', action: 'Programa una revisió de les fitxes caducades', type: 'P' },
          { key: '1.1.6.4', action: 'Resol una discrepància amb un criteri explícit', type: 'P' },
          { key: '1.1.6.5', action: 'Detecta un titular enganyós i n’explica la intenció', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac1m2',
    sectionId: 'ac1',
    code: '1.2',
    title: 'Un catàleg per a tothom',
    minutes: 120,
    goal: 'Relacionar dades de llibres i préstecs i organitzar la feina compartida de l’equip.',
    base: 'Carpetes, ordenació i filtres',
    transfer: 'Traslladar el catàleg a una altra biblioteca sense perdre préstecs ni permisos',
    simulation: 'Taula de relacions',
    file: 'Taules de llibres i préstecs en CSV',
    aims: [
      {
        code: '1.2.1',
        title: 'Unificar dos arxius',
        page: 44,
        outcomes: [
          { key: '1.2.1.1', action: 'Estableix una estructura per a totes dues seus', type: 'P' },
          { key: '1.2.1.2', action: 'Diferencia els registres de projecte i els definitius', type: 'P' },
          { key: '1.2.1.3', action: 'Ensenya a aplicar una convenció de noms', type: 'P' },
        ],
      },
      {
        code: '1.2.5',
        title: 'Importar llibres i préstecs',
        page: 44,
        outcomes: [
          { key: '1.2.5.1', action: 'Relaciona les taules amb claus estables', type: 'P' },
          { key: '1.2.5.2', action: 'Recupera un subconjunt dins d’un catàleg extens', type: 'P' },
          { key: '1.2.5.3', action: 'Impedeix un préstec sense llibre', type: 'P' },
          { key: '1.2.5.4', action: 'Detecta duplicats i valors incoherents', type: 'P' },
        ],
      },
      {
        code: '1.2.6',
        title: 'Obrir un espai de treball',
        page: 44,
        outcomes: [
          { key: '1.2.6.1', action: 'Assigna rols al personal i al voluntariat', type: 'P' },
          { key: '1.2.6.2', action: 'Organitza una prova de treball compartit i n’avalua el resultat', type: 'P' },
        ],
      },
      {
        code: '1.2.7',
        title: 'Fer el traspàs a una altra seu',
        page: 44,
        outcomes: [
          { key: '1.2.7.1', action: 'Proposa una ruta de consulta més curta', type: 'A' },
          { key: '1.2.7.2', action: 'Documenta les dependències de l’arxiu', type: 'A' },
          { key: '1.2.7.3', action: 'Detecta una classificació obsoleta i n’explica la substitució', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac1m3',
    sectionId: 'ac1',
    code: '1.3',
    title: 'Reserves que no quadren',
    minutes: 180,
    goal: 'Automatitzar validacions i crear un quadre de comandament que permeti decidir quins tallers cal ampliar.',
    base: 'Fórmules condicionals i referències',
    transfer: 'Recalcular els grups quan canvia l’aforament i defensar quins torns s’han d’ampliar',
    simulation: 'Tauler d’ocupació',
    file: 'Full de càlcul amb dos jocs de reserves fictícies',
    aims: [
      {
        code: '1.3.2',
        title: 'Validar les inscripcions',
        page: 45,
        outcomes: [
          { key: '1.3.2.1', action: 'Combina funcions per normalitzar els camps', type: 'P' },
          {
            key: '1.3.2.2',
            action: 'Automatitza la detecció de duplicats sense eliminar reserves legítimes',
            type: 'P',
          },
          { key: '1.3.2.3', action: 'Afegeix un control per a una nova excepció i el prova', type: 'P' },
        ],
      },
      {
        code: '1.3.3',
        title: 'Construir el tauler de demanda',
        page: 45,
        outcomes: [
          { key: '1.3.3.1', action: 'Filtra per període i taller', type: 'P' },
          { key: '1.3.3.2', action: 'Fa llegibles els eixos, les escales i els valors absents', type: 'P' },
          { key: '1.3.3.3', action: 'Tria un gràfic que permet comparar ocupació i demanda', type: 'P' },
        ],
      },
      {
        code: '1.3.4',
        title: 'Incorporar dades del portal',
        page: 45,
        outcomes: [
          { key: '1.3.4.1', action: 'Prepara el registre web per creuar-lo amb reserves', type: 'P' },
          { key: '1.3.4.2', action: 'Compara la participació de públics diferents', type: 'P' },
          { key: '1.3.4.3', action: 'Interpreta l’abandonament del formulari', type: 'P' },
          { key: '1.3.4.4', action: 'Configura la importació periòdica des d’una API simulada', type: 'P' },
        ],
      },
      {
        code: '1.3.6',
        title: 'Anticipar una sobreocupació',
        page: 45,
        outcomes: [
          { key: '1.3.6.1', action: 'Activa un avís només quan la demanda supera el límit fixat', type: 'P' },
        ],
      },
      {
        code: '1.3.7',
        title: 'Defensar una decisió davant l’equip',
        page: 45,
        outcomes: [
          {
            key: '1.3.7.1',
            action: 'Guia una companya perquè filtri les dades i comprovi si són prou fiables',
            type: 'A',
          },
          { key: '1.3.7.2', action: 'Explica per què dues mitjanes poden induir a error', type: 'A' },
          { key: '1.3.7.3', action: 'Evita identificar persones en grups petits', type: 'A' },
          { key: '1.3.7.4', action: 'Ajuda a repetir l’anàlisi amb dades d’un altre mes', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac2m1',
    sectionId: 'ac2',
    code: '2.1',
    title: 'Un avís per a cada públic',
    minutes: 90,
    goal: 'Triar canals, moderar una comunitat i valorar l’abast d’una campanya.',
    base: 'Destinataris, canals i calendari',
    transfer: 'Redissenyar un avís amb poca resposta en un dels barris',
    simulation: 'Planificador de difusió',
    file: 'Pla de comunicació amb dades de participació',
    aims: [
      {
        code: '2.1.2',
        title: 'Assessorar dues entitats',
        page: 47,
        outcomes: [
          { key: '2.1.2.1', action: 'Tria el canal segons l’objectiu', type: 'P' },
          { key: '2.1.2.2', action: 'Guia la configuració d’un canal i acorda les normes d’ús', type: 'P' },
          { key: '2.1.2.3', action: 'Compara la privacitat i l’accessibilitat de dues eines', type: 'P' },
        ],
      },
      {
        code: '2.1.4',
        title: 'Moderar el canal del barri',
        page: 47,
        outcomes: [
          { key: '2.1.4.1', action: 'Defineix normes i torns de moderació', type: 'P' },
          { key: '2.1.4.2', action: 'Resol un desacord sense silenciar una crítica legítima', type: 'A' },
        ],
      },
      {
        code: '2.1.6',
        title: 'Revisar la campanya',
        page: 47,
        outcomes: [
          { key: '2.1.6.1', action: 'Relaciona públic, missatge i objectiu', type: 'P' },
          { key: '2.1.6.2', action: 'Revisa un esborrany fet amb IA i corregeix un biaix', type: 'P', ai: true },
          { key: '2.1.6.3', action: 'Interpreta la diferència entre clics i inscripcions', type: 'P' },
          { key: '2.1.6.4', action: 'Coordina l’enviament per canals complementaris', type: 'P' },
        ],
      },
      {
        code: '2.1.7',
        title: 'Actualitzar la cartellera',
        page: 47,
        outcomes: [
          { key: '2.1.7.1', action: 'Selecciona, ordena i explica què es conserva', type: 'P' },
          { key: '2.1.7.2', action: 'Assigna responsable i termini de revisió a cada peça', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac2m2',
    sectionId: 'ac2',
    code: '2.2',
    title: 'Un equip, moltes versions',
    minutes: 120,
    goal: 'Organitzar l’edició compartida i resoldre un conflicte entre versions.',
    base: 'Compartició, permisos i versions',
    transfer: 'Resoldre dues edicions incompatibles sense perdre les aportacions vàlides',
    simulation: 'Historial compartit',
    file: 'Versions d’una acta i registre de canvis',
    aims: [
      {
        code: '2.2.3',
        title: 'Incorporar dues associacions',
        page: 47,
        outcomes: [
          { key: '2.2.3.1', action: 'Organitza un intercanvi de recursos', type: 'A' },
          { key: '2.2.3.2', action: 'Connecta entitats amb necessitats complementàries', type: 'A' },
          { key: '2.2.3.3', action: 'Guia una primera contribució al document comú', type: 'A' },
        ],
      },
      {
        code: '2.2.4',
        title: 'Millorar les reunions',
        page: 48,
        outcomes: [
          { key: '2.2.4.1', action: 'Substitueix un pas redundant per una activitat col·laborativa', type: 'A' },
          {
            key: '2.2.4.2',
            action: 'Delimita què pot resumir la IA i què exigeix permís i revisió',
            type: 'A',
            ai: true,
          },
        ],
      },
      {
        code: '2.2.6',
        title: 'Recuperar la versió bona',
        page: 48,
        outcomes: [
          { key: '2.2.6.1', action: 'Defineix qui pot editar, revisar i aprovar', type: 'P' },
          { key: '2.2.6.2', action: 'Integra les dues aportacions amb traçabilitat', type: 'P' },
          {
            key: '2.2.6.3',
            action: 'Decideix quina revisió humana necessita la proposta de la IA',
            type: 'A',
            ai: true,
          },
          { key: '2.2.6.4', action: 'Localitza i corregeix un bloqueig en les aprovacions', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac2m3',
    sectionId: 'ac2',
    code: '2.3',
    title: 'El barri decideix',
    minutes: 90,
    goal: 'Dissenyar una consulta digital accessible i facilitar que hi participin col·lectius diversos.',
    base: 'Formularis i opcions d’accessibilitat',
    transfer: 'Obrir una segona ronda de consulta per als col·lectius infrarepresentats',
    simulation: 'Panell de representació',
    file: 'Formulari de consulta i respostes simulades',
    aims: [
      {
        code: '2.3.1',
        title: 'Obrir una consulta veïnal',
        page: 48,
        outcomes: [
          { key: '2.3.1.1', action: 'Fixa objectiu, regles i condicions d’accés', type: 'P' },
          { key: '2.3.1.2', action: 'Incorpora una via de participació alternativa', type: 'P' },
          { key: '2.3.1.3', action: 'Modera una intervenció que incompleix les normes', type: 'A' },
        ],
      },
      {
        code: '2.3.2',
        title: 'Dissenyar una activitat cultural',
        page: 48,
        outcomes: [
          { key: '2.3.2.1', action: 'Distribueix tasques entre agents del barri', type: 'A' },
          { key: '2.3.2.2', action: 'Crea una dinàmica perquè el públic aporti contingut', type: 'A' },
          { key: '2.3.2.3', action: 'Escull les aliances adequades per ampliar la participació', type: 'P' },
        ],
      },
      {
        code: '2.3.3',
        title: 'Triar la plataforma de votació',
        page: 49,
        outcomes: [
          { key: '2.3.3.1', action: 'Compara eines de consulta i deliberació', type: 'P' },
          {
            key: '2.3.3.2',
            action: 'Indica quines condicions publicades cal comprovar abans d’obrir-la',
            type: 'P',
          },
        ],
      },
      {
        code: '2.3.5',
        title: 'Assajar una millora del servei',
        page: 49,
        outcomes: [
          { key: '2.3.5.1', action: 'Planteja una prova acotada amb persones usuàries', type: 'A' },
          { key: '2.3.5.2', action: 'Valora els límits tècnics i normatius descrits al cas', type: 'P' },
          { key: '2.3.5.3', action: 'Concreta un prototip i un criteri d’èxit', type: 'P' },
          { key: '2.3.5.4', action: 'Revisa les dades de la prova i decideix què modificar', type: 'A' },
        ],
      },
    ],
  },
  {
    id: 'ac3m1',
    sectionId: 'ac3',
    code: '3.1',
    title: 'Un informe que s’actualitza',
    minutes: 120,
    goal: 'Preparar documents amb índexs, taules i enllaços dinàmics i ensenyar a reutilitzar-los.',
    base: 'Estils de títol, taules i enllaços',
    transfer: 'Actualitzar l’informe trimestral amb una font nova sense reconstruir l’índex',
    simulation: 'Editor d’informes',
    file: 'Plantilla de text i taula de dades',
    aims: [
      {
        code: '3.1.2',
        title: 'Escollir l’entorn d’edició',
        page: 50,
        outcomes: [
          { key: '3.1.2.1', action: 'Planifica els continguts segons el formulari de publicació', type: 'P' },
          { key: '3.1.2.2', action: 'Compara capacitats, costos i límits de les eines', type: 'P' },
          {
            key: '3.1.2.3',
            action: 'Justifica davant l’equip quina plataforma permetrà reutilitzar la feina',
            type: 'P',
          },
        ],
      },
      {
        code: '3.1.4',
        title: 'Reparar una plantilla',
        page: 50,
        outcomes: [
          { key: '3.1.4.1', action: 'Ensenya a modificar els estils comuns', type: 'P' },
          {
            key: '3.1.4.2',
            action: 'Revisa una síntesi generada amb IA i comprova les dades',
            type: 'P',
            ai: true,
          },
          { key: '3.1.4.3', action: 'Documenta com actualitzar el document automàticament', type: 'P' },
          { key: '3.1.4.4', action: 'Corregeix el paràmetre que impedeix renovar la taula', type: 'P' },
        ],
      },
      {
        code: '3.1.5',
        title: 'Revisar el document dinàmic',
        page: 50,
        outcomes: [
          {
            key: '3.1.5.1',
            action: 'Aconsegueix que l’índex i les referències canviïn amb el contingut',
            type: 'P',
          },
          { key: '3.1.5.2', action: 'Ajuda a comprovar l’estructura accessible i l’ordre de lectura', type: 'A' },
        ],
      },
    ],
  },
  {
    id: 'ac3m2',
    sectionId: 'ac3',
    code: '3.2',
    title: 'La guia del taller',
    minutes: 120,
    goal: 'Integrar imatges, text i multimèdia en una publicació fàcil de consultar.',
    base: 'Formats d’imatge, text alternatiu i hipervincles',
    transfer: 'Transportar una guia del web del taller a un entorn d’aprenentatge',
    simulation: 'Vista prèvia de la guia',
    file: 'Paquet de recursos amb autories i permisos ficticis',
    aims: [
      {
        code: '3.2.1',
        title: 'Redissenyar la coberta',
        page: 51,
        outcomes: [
          { key: '3.2.1.1', action: 'Estableix una jerarquia llegible en mòbil', type: 'P' },
          { key: '3.2.1.2', action: 'Identifica els autors i assenyala les modificacions', type: 'A' },
          { key: '3.2.1.3', action: 'Mostra a l’equip com aplicar la mateixa identitat visual', type: 'A' },
          {
            key: '3.2.1.4',
            action: 'Compara la llegibilitat de dues composicions amb una prova concreta',
            type: 'P',
          },
        ],
      },
      {
        code: '3.2.3',
        title: 'Estructurar la guia al gestor',
        page: 51,
        outcomes: [
          { key: '3.2.3.1', action: 'Organitza pàgines i seccions per tasca', type: 'P' },
          { key: '3.2.3.2', action: 'Fa recuperable cada recurs amb etiquetes i metadades', type: 'P' },
        ],
      },
      {
        code: '3.2.4',
        title: 'Migrar el contingut',
        page: 51,
        outcomes: [
          { key: '3.2.4.1', action: 'Combina text i material audiovisual comprensible sense so', type: 'P' },
          { key: '3.2.4.2', action: 'Selecciona formats compatibles amb la destinació', type: 'P' },
          { key: '3.2.4.3', action: 'Conserva peus, enllaços i ordre després del trasllat', type: 'P' },
          { key: '3.2.4.4', action: 'Comprova la compatibilitat de les llicències', type: 'P' },
          {
            key: '3.2.4.5',
            action: 'Compara dues maneres d’explicar una maniobra amb recursos complementaris',
            type: 'P',
          },
        ],
      },
    ],
  },
  {
    id: 'ac3m3',
    sectionId: 'ac3',
    code: '3.3',
    title: 'Una peça a mida',
    minutes: 150,
    goal: 'Ajustar un model 3D i simular la preparació d’una impressió amb requisits concrets.',
    base: 'Escala, unitats i orientació en tres dimensions',
    transfer: 'Adaptar una peça de suport a una prestatgeria amb mesures diferents',
    simulation: 'Banc de modelatge 3D',
    file: 'Model 3D de pràctica i fitxa de cotes',
    aims: [
      {
        code: '3.3.2',
        title: 'Modificar el suport',
        page: 51,
        outcomes: [
          { key: '3.3.2.1', action: 'Ajusta mides i tolerància sense alterar el punt de fixació', type: 'P' },
          {
            key: '3.3.2.2',
            action: 'Contrasta una proposta d’estalvi de material de la IA amb els requisits',
            type: 'P',
            ai: true,
          },
        ],
      },
      {
        code: '3.3.3',
        title: 'Preparar la impressió simulada',
        page: 52,
        outcomes: [
          { key: '3.3.3.1', action: 'Escull el perfil de màquina i els controls de manteniment', type: 'P' },
          {
            key: '3.3.3.2',
            action: 'Resol una discrepància entre la previsualització i la màquina triada',
            type: 'P',
          },
          { key: '3.3.3.3', action: 'Ajusta els paràmetres segons les restriccions del cas', type: 'P' },
          { key: '3.3.3.4', action: 'Verifica que la recomanació de la IA manté l’encaix', type: 'P', ai: true },
        ],
      },
      {
        code: '3.3.4',
        title: 'Redissenyar des de zero',
        page: 52,
        outcomes: [
          { key: '3.3.4.1', action: 'Construeix el model i en revisa la simulació per capes', type: 'P' },
          { key: '3.3.4.2', action: 'Comprova cotes i marges respecte del plànol', type: 'P' },
          { key: '3.3.4.3', action: 'Modifica la segona versió a partir d’una prova d’encaix', type: 'P' },
        ],
      },
      {
        code: '3.3.5',
        title: 'Assessorar un altre taller',
        page: 52,
        outcomes: [
          {
            key: '3.3.5.1',
            action: 'Justifica el procés més adequat i guia l’equip per posar-lo en marxa',
            type: 'A',
          },
          {
            key: '3.3.5.2',
            action: 'Compara dues tècniques de fabricació davant una restricció d’espai',
            type: 'A',
          },
        ],
      },
    ],
  },
  {
    id: 'ac3m4',
    sectionId: 'ac3',
    code: '3.4',
    title: 'El torn automàtic',
    minutes: 150,
    goal: 'Revisar la lògica d’un programa de reserves, corregir errors i avaluar l’ajuda de la IA.',
    base: 'Variables, condicions i repeticions',
    transfer: 'Adaptar el control de torns quan una sala tanca i canvia l’aforament',
    simulation: 'Simulador de portes',
    file: 'Joc d’entrades i sortides esperades en CSV',
    aims: [
      {
        code: '3.4.1',
        title: 'Automatitzar el torn',
        page: 52,
        outcomes: [
          { key: '3.4.1.1', action: 'Descompon l’assignació d’una plaça en passos verificables', type: 'P' },
          {
            key: '3.4.1.2',
            action: 'Trasllada la lògica entre dos llenguatges, un de blocs i un de text',
            type: 'P',
          },
          { key: '3.4.1.3', action: 'Automatitza el recompte i controla les entrades buides', type: 'P' },
        ],
      },
      {
        code: '3.4.2',
        title: 'Ajustar una regla',
        page: 53,
        outcomes: [
          { key: '3.4.2.1', action: 'Localitza la condició que deixa passar una persona de més', type: 'P' },
          { key: '3.4.2.2', action: 'Adapta la seqüència a la nova sala', type: 'P' },
          { key: '3.4.2.3', action: 'Explica a l’equip per què el canvi resol el cas límit', type: 'C' },
        ],
      },
      {
        code: '3.4.3',
        title: 'Simular un sensor d’ocupació',
        page: 53,
        outcomes: [
          { key: '3.4.3.1', action: 'Relaciona el sensor amb el senyal de sala plena', type: 'P' },
          { key: '3.4.3.2', action: 'Prova valors inferiors, iguals i superiors al límit', type: 'P' },
          { key: '3.4.3.3', action: 'Corregeix una lectura simulada inconsistent', type: 'P' },
          {
            key: '3.4.3.4',
            action: 'Verifica amb dades canviants els llindars suggerits per la IA',
            type: 'P',
            ai: true,
          },
        ],
      },
      {
        code: '3.4.4',
        title: 'Valorar un assistent de torns',
        page: 53,
        outcomes: [
          {
            key: '3.4.4.1',
            action: 'Compara dos sistemes d’IA segons les dades que necessiten',
            type: 'P',
            ai: true,
          },
          {
            key: '3.4.4.2',
            action: 'Identifica qui podria quedar exclòs i proposa una revisió humana',
            type: 'A',
            ai: true,
          },
        ],
      },
      {
        code: '3.4.5',
        title: 'Acompanyar una persona en pràctiques',
        page: 53,
        outcomes: [
          {
            key: '3.4.5.1',
            action: 'Proposa una millora de llegibilitat i una prova que la justifiqui',
            type: 'P',
          },
          {
            key: '3.4.5.2',
            action: 'Refina les instruccions a la IA i posa a prova una resposta errònia',
            type: 'P',
            ai: true,
          },
        ],
      },
    ],
  },
  {
    id: 'ac4m1',
    sectionId: 'ac4',
    code: '4.1',
    title: 'Un servei que es pugui recuperar',
    minutes: 90,
    goal: 'Escollir mesures de protecció i comprovar que el servei es pugui restaurar.',
    base: 'Tipus de còpia i restauració d’un fitxer',
    transfer: 'Recuperar el servei de cites en una simulació i justificar quan es pot reobrir',
    simulation: 'Taula de recuperació',
    file: 'Cronologia d’incidències i inventari de còpies fictícies',
    aims: [
      {
        code: '4.1.2',
        title: 'Preparar la continuïtat',
        page: 54,
        outcomes: [
          { key: '4.1.2.1', action: 'Prioritza les mesures segons el servei afectat', type: 'P' },
          { key: '4.1.2.2', action: 'Guia l’equip per activar una protecció prevista al cas', type: 'P' },
          { key: '4.1.2.3', action: 'Tria una còpia i defineix com provar-ne la recuperació', type: 'P' },
        ],
      },
      {
        code: '4.1.7',
        title: 'Restablir el servei',
        page: 54,
        outcomes: [
          {
            key: '4.1.7.1',
            action: 'Ordena les accions de recuperació previstes al protocol del servei',
            type: 'P',
          },
          { key: '4.1.7.2', action: 'Descarta una còpia que conté registres malmesos', type: 'P' },
          {
            key: '4.1.7.3',
            action: 'Coordina la restauració simulada i comprova les cites recuperades',
            type: 'P',
          },
        ],
      },
      {
        code: '4.1.8',
        title: 'Prevenir una nova interrupció',
        page: 54,
        outcomes: [
          { key: '4.1.8.1', action: 'Assigna una mesura preventiva a cada risc documentat', type: 'P' },
          {
            key: '4.1.8.2',
            action: 'Actualitza la pauta de verificació davant una comunicació enganyosa creada amb IA',
            type: 'P',
            ai: true,
          },
          { key: '4.1.8.3', action: 'Revisa qui autoritza i registra cada canvi', type: 'P' },
          { key: '4.1.8.4', action: 'Introdueix controls abans de posar en ús el servei', type: 'A' },
          { key: '4.1.8.5', action: 'Defineix qui avisa, qui decideix i qui comprova la recuperació', type: 'C' },
        ],
      },
    ],
  },
  {
    id: 'ac4m2',
    sectionId: 'ac4',
    code: '4.2',
    title: 'Les dades imprescindibles',
    minutes: 90,
    goal: 'Detectar informació personal exposada i ajustar els permisos del servei.',
    base: 'Permisos de lectura i edició',
    transfer: 'Compartir les conclusions d’una enquesta sense exposar respostes individuals',
    simulation: 'Vista de publicació',
    file: 'Mostra fictícia d’enquesta i matriu de permisos',
    aims: [
      {
        code: '4.2.3',
        title: 'Gestionar un avís de privacitat',
        page: 54,
        outcomes: [
          { key: '4.2.3.1', action: 'Escull el canal intern adequat per a l’avís', type: 'P' },
          { key: '4.2.3.2', action: 'Documenta la repetició del problema sense divulgar més dades', type: 'P' },
        ],
      },
      {
        code: '4.2.4',
        title: 'Preparar una versió pública',
        page: 55,
        outcomes: [
          { key: '4.2.4.1', action: 'Detecta una combinació de camps que identifica una persona', type: 'P' },
          { key: '4.2.4.2', action: 'Valora qui podria veure la informació i amb quina finalitat', type: 'P' },
          { key: '4.2.4.3', action: 'Agrupa o emmascara valors i revisa la vista resultant', type: 'P' },
        ],
      },
      {
        code: '4.2.7',
        title: 'Aconsellar l’entitat',
        page: 55,
        outcomes: [
          { key: '4.2.7.1', action: 'Recomana permisos segons les funcions', type: 'A' },
          {
            key: '4.2.7.2',
            action: 'Explica les condicions aplicables amb la fitxa normativa del cas',
            type: 'A',
          },
          {
            key: '4.2.7.3',
            action: 'Contrasta la configuració de dues eines amb els requisits donats',
            type: 'P',
          },
          { key: '4.2.7.4', action: 'Prepara una pauta de revisió que l’equip pot repetir', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac4m3',
    sectionId: 'ac4',
    code: '4.3',
    title: 'Un espai digital saludable',
    minutes: 75,
    goal: 'Adaptar un espai compartit al benestar de les persones i a l’ús responsable dels recursos.',
    base: 'Notificacions, pauses i gestió de l’energia',
    transfer: 'Adaptar les normes d’una aula compartida a un nou grup de persones usuàries',
    simulation: 'Comptador d’energia',
    file: 'Taula de consum i fitxes de dispositius',
    aims: [
      {
        code: '4.3.5',
        title: 'Configurar un entorn acompanyat',
        page: 55,
        outcomes: [
          { key: '4.3.5.1', action: 'Adapta els permisos al perfil i programa una revisió', type: 'P' },
          { key: '4.3.5.2', action: 'Compara què cobreixen dos sistemes de protecció familiar', type: 'P' },
          {
            key: '4.3.5.3',
            action: 'Preveu un canal de suport que respecti l’autonomia de cada persona',
            type: 'A',
          },
        ],
      },
      {
        code: '4.3.6',
        title: 'Renovar l’aula amb criteri',
        page: 55,
        outcomes: [
          { key: '4.3.6.1', action: 'Combina benestar de les persones i reducció de consum', type: 'A' },
          {
            key: '4.3.6.2',
            action: 'Valora el cost ambiental i social d’un servei d’IA al núvol',
            type: 'A',
            ai: true,
          },
          { key: '4.3.6.3', action: 'Compara reparar i substituir tenint en compte la vida útil', type: 'A' },
          { key: '4.3.6.4', action: 'Ajusta pauses i avisos a les necessitats del grup', type: 'A' },
        ],
      },
    ],
  },
  {
    id: 'ac4m4',
    sectionId: 'ac4',
    code: '4.4',
    title: 'La petjada pública',
    minutes: 75,
    goal: 'Revisar perfils, reputació i visibilitat i proposar millores justificades.',
    base: 'Visibilitat de perfil i notificacions',
    transfer: 'Acompanyar una professional que vol separar la presència personal de la laboral',
    simulation: 'Vista d’una visita anònima',
    file: 'Perfils ficticis i estadístiques d’abast',
    aims: [
      {
        code: '4.4.2',
        title: 'Revisar els rastres digitals',
        page: 55,
        outcomes: [
          { key: '4.4.2.1', action: 'Classifica què cal conservar, actualitzar o retirar', type: 'P' },
          {
            key: '4.4.2.2',
            action: 'Mostra a una companya com verificar la vista pública en dos canals',
            type: 'P',
          },
        ],
      },
      {
        code: '4.4.3',
        title: 'Millorar la presència professional',
        page: 56,
        outcomes: [
          { key: '4.4.3.1', action: 'Tria un objectiu i una audiència', type: 'P' },
          {
            key: '4.4.3.2',
            action: 'Adapta les descripcions perquè es trobin les aportacions pertinents',
            type: 'P',
          },
          { key: '4.4.3.3', action: 'Interpreta abast, mencions i interaccions sense confondre’ls', type: 'P' },
        ],
      },
      {
        code: '4.4.4',
        title: 'Preparar un portafolis',
        page: 56,
        outcomes: [
          { key: '4.4.4.1', action: 'Defineix una rutina de manteniment', type: 'P' },
          { key: '4.4.4.2', action: 'Explica l’impacte d’una publicació sobre una tercera persona', type: 'A' },
          { key: '4.4.4.3', action: 'Selecciona mostres adequades al perfil professional', type: 'P' },
          { key: '4.4.4.4', action: 'Proposa mesures de prevenció i avís davant una suplantació', type: 'P' },
          { key: '4.4.4.5', action: 'Separa els públics dels dos perfils i en comprova la coherència', type: 'P' },
        ],
      },
    ],
  },
  {
    id: 'ac4m5',
    sectionId: 'ac4',
    code: '4.5',
    title: 'Publicar amb criteri',
    minutes: 90,
    goal: 'Escollir llicències, resoldre conflictes de convivència i assessorar les entitats.',
    base: 'Atribució d’obres i normes de convivència',
    transfer: 'Revisar una campanya quan un autor canvia les condicions de reutilització',
    simulation: 'Taula d’edició i crèdits',
    file: 'Inventari de recursos, permisos i exemples de comentaris',
    aims: [
      {
        code: '4.5.1',
        title: 'Respondre a un conflicte',
        page: 56,
        outcomes: [
          { key: '4.5.1.1', action: 'Aplica una norma de respecte de manera coherent', type: 'A' },
          {
            key: '4.5.1.2',
            action: 'Formula una mediació que reconeix les dues parts i proposa un acord',
            type: 'A',
          },
        ],
      },
      {
        code: '4.5.2',
        title: 'Preparar materials reutilitzables',
        page: 56,
        outcomes: [
          { key: '4.5.2.1', action: 'Orienta sobre les llicències obertes disponibles', type: 'A' },
          { key: '4.5.2.2', action: 'Comprova si els permisos admeten l’adaptació prevista', type: 'P' },
          {
            key: '4.5.2.3',
            action: 'Identifica quins materials propis es podrien obrir amb autorització',
            type: 'A',
          },
        ],
      },
      {
        code: '4.5.5',
        title: 'Dinamitzar un fòrum públic',
        page: 56,
        outcomes: [
          { key: '4.5.5.1', action: 'Aconsella una participació responsable en xarxes', type: 'A' },
          { key: '4.5.5.2', action: 'Guia una aportació a una plataforma de participació ciutadana', type: 'A' },
          { key: '4.5.5.3', action: 'Estableix pautes de diàleg i rectificació', type: 'A' },
          {
            key: '4.5.5.4',
            action: 'Explica com la recomanació algorítmica altera la visibilitat del debat',
            type: 'A',
            ai: true,
          },
        ],
      },
    ],
  },
  {
    id: 'ac5m1',
    sectionId: 'ac5',
    code: '5.1',
    title: 'La nova aula connectada',
    minutes: 150,
    goal: 'Escollir i configurar els dispositius, el sistema operatiu i la connexió segons les necessitats de l’aula.',
    base: 'Dispositius, sistema operatiu i connexió a internet',
    transfer: 'Adaptar una aula temporal perquè hi treballin alhora personal, visitants i equips compartits',
    simulation: 'Distribuïdor de connexions',
    file: 'Inventari d’equips i plànol de l’aula',
    aims: [
      {
        code: '5.1.1',
        title: 'Orientar la compra',
        page: 58,
        outcomes: [
          { key: '5.1.1.1', action: 'Tradueix una necessitat del personal en requisits comprensibles', type: 'A' },
          { key: '5.1.1.2', action: 'Compara una tecnologia recent amb l’equip que l’aula ja té', type: 'P' },
        ],
      },
      {
        code: '5.1.2',
        title: 'Preparar un equip per a dues persones',
        page: 58,
        outcomes: [
          { key: '5.1.2.1', action: 'Configura perfils, accessibilitat i perifèrics al simulador', type: 'P' },
          {
            key: '5.1.2.2',
            action: 'Guia una companya perquè reprodueixi els ajustos en un altre equip',
            type: 'A',
          },
        ],
      },
      {
        code: '5.1.3',
        title: 'Posar en marxa l’ordinador',
        page: 58,
        outcomes: [
          {
            key: '5.1.3.1',
            action: 'Completa l’assistent simulat d’instal·lació i comprova el perfil inicial segons l’ús previst',
            type: 'P',
          },
        ],
      },
      {
        code: '5.1.5',
        title: 'Triar la connexió',
        page: 58,
        outcomes: [
          { key: '5.1.5.1', action: 'Relaciona cobertura, cost i mobilitat amb el tipus de connexió', type: 'P' },
          {
            key: '5.1.5.2',
            action: 'Selecciona el perfil de connexió protegida autoritzat per a l’aula',
            type: 'P',
          },
          { key: '5.1.5.3', action: 'Compara mesures de rendiment amb cable i sense fil', type: 'P' },
        ],
      },
      {
        code: '5.1.6',
        title: 'Organitzar la xarxa de l’aula',
        page: 58,
        outcomes: [
          { key: '5.1.6.1', action: 'Relaciona dispositius i recursos compartits en l’esquema', type: 'P' },
          {
            key: '5.1.6.2',
            action: 'Resol una coincidència d’adreces fictícies i comprova la capacitat disponible',
            type: 'P',
          },
          { key: '5.1.6.3', action: 'Integra un sensor amb els permisos mínims', type: 'P' },
          {
            key: '5.1.6.4',
            action: 'Separa els visitants dels recursos interns i comprova la vista de cada rol',
            type: 'P',
          },
        ],
      },
      {
        code: '5.1.7',
        title: 'Valorar un sistema d’assignació automàtica',
        page: 59,
        outcomes: [
          {
            key: '5.1.7.1',
            action: 'Compara la IA, les dades massives i els registres distribuïts amb les necessitats reals',
            type: 'P',
            ai: true,
          },
          { key: '5.1.7.2', action: 'Pondera efectes socials i ambientals', type: 'A', ai: true },
          {
            key: '5.1.7.3',
            action: 'Justifica quan una decisió algorítmica necessita explicació i revisió humana',
            type: 'P',
            ai: true,
          },
        ],
      },
    ],
  },
  {
    id: 'ac5m2',
    sectionId: 'ac5',
    code: '5.2',
    title: 'Un tràmit a l’abast',
    minutes: 120,
    goal: 'Comparar solucions digitals i guiar una persona en un tràmit simulat amb dades fictícies.',
    base: 'Identificació, signatura i formularis',
    transfer: 'Guiar una altra persona en un tràmit simulat quan falla l’opció habitual',
    simulation: 'Finestreta d’assaig',
    file: 'Fitxes d’eines i expedient simulat sense credencials',
    aims: [
      {
        code: '5.2.1',
        title: 'Adaptar el punt d’atenció',
        page: 59,
        outcomes: [
          { key: '5.2.1.1', action: 'Prova una funció d’accessibilitat desconeguda', type: 'P' },
          { key: '5.2.1.2', action: 'Replanteja un pas del servei a partir de la prova', type: 'P' },
        ],
      },
      {
        code: '5.2.2',
        title: 'Escollir com acreditar el tràmit',
        page: 59,
        outcomes: [
          {
            key: '5.2.2.1',
            action: 'Distingeix quan cal identificar-se, signar o emprar un certificat',
            type: 'A',
          },
          { key: '5.2.2.2', action: 'Indica les comprovacions prèvies sense demanar cap secret', type: 'P' },
          {
            key: '5.2.2.3',
            action: 'Valora els riscos d’un servei descentralitzat fictici sense efectuar operacions',
            type: 'P',
          },
        ],
      },
      {
        code: '5.2.4',
        title: 'Incorporar un dispositiu connectat',
        page: 59,
        outcomes: [
          { key: '5.2.4.1', action: 'Orienta sobre quines funcions i permisos activar', type: 'P' },
          {
            key: '5.2.4.2',
            action: 'Justifica l’aportació de la IA i contrasta riscos de privacitat, fiabilitat i biaix',
            type: 'P',
            ai: true,
          },
        ],
      },
      {
        code: '5.2.5',
        title: 'Ensenyar el tràmit a l’equip',
        page: 60,
        outcomes: [
          { key: '5.2.5.1', action: 'Escull una modalitat d’aprenentatge adequada al grup', type: 'A' },
          {
            key: '5.2.5.2',
            action: 'Aprofita una comunitat per contrastar usos i límits de la IA',
            type: 'A',
            ai: true,
          },
          { key: '5.2.5.3', action: 'Organitza un itinerari breu amb una pràctica final', type: 'C' },
        ],
      },
      {
        code: '5.2.6',
        title: 'Escollir entre dues solucions',
        page: 60,
        outcomes: [
          { key: '5.2.6.1', action: 'Recomana l’eina més adequada per al perfil plantejat', type: 'A' },
          {
            key: '5.2.6.2',
            action: 'Contrasta el cost total amb els beneficis i les restriccions tècniques',
            type: 'P',
          },
        ],
      },
    ],
  },
  {
    id: 'ac5m3',
    sectionId: 'ac5',
    code: '5.3',
    title: 'L’equip es posa al dia',
    minutes: 60,
    goal: 'Identificar necessitats de formació i recomanar recursos d’aprenentatge adequats.',
    base: 'Autoavaluació i fonts de formació',
    transfer: 'Reordenar la formació de l’equip després d’un canvi d’eina',
    simulation: 'Agenda de formació',
    file: 'Matriu de competències i pla de seguiment',
    aims: [
      {
        code: '5.3.1',
        title: 'Detectar necessitats',
        page: 60,
        outcomes: [
          { key: '5.3.1.1', action: 'Ajuda una companya a descriure una dificultat concreta', type: 'A' },
          { key: '5.3.1.2', action: 'Programa una nova comprovació amb el mateix criteri', type: 'P' },
          { key: '5.3.1.3', action: 'Prioritza formacions segons les mancances de l’equip', type: 'P' },
        ],
      },
      {
        code: '5.3.2',
        title: 'Preparar l’actualització mensual',
        page: 60,
        outcomes: [
          { key: '5.3.2.1', action: 'Dissenya una prova crítica d’una novetat en IA', type: 'A', ai: true },
          {
            key: '5.3.2.2',
            action: 'Contrasta dues fonts i explica quin canvi cal incorporar a la feina',
            type: 'P',
          },
        ],
      },
    ],
  },
  {
    id: 'ac5m4',
    sectionId: 'ac5',
    code: '5.4',
    title: 'La incidència recurrent',
    minutes: 150,
    goal: 'Diagnosticar una avaria, comparar solucions i comprovar amb l’usuari que s’ha resolt.',
    base: 'Descripció de l’error i comprovacions bàsiques',
    transfer: 'Comprovar si una solució es manté quan augmenta l’ús del servei',
    simulation: 'Laboratori d’incidències',
    file: 'Registre d’incidències i mesures abans i després del canvi',
    aims: [
      {
        code: '5.4.1',
        title: 'Recuperar el servei de l’aula',
        page: 60,
        outcomes: [
          { key: '5.4.1.1', action: 'Aïlla l’origen d’una fallada simulada de dispositiu o connexió', type: 'P' },
          { key: '5.4.1.2', action: 'Coordina les comprovacions i documenta la decisió', type: 'P' },
          { key: '5.4.1.3', action: 'Recupera un fitxer de prova i en comprova la integritat', type: 'P' },
        ],
      },
      {
        code: '5.4.2',
        title: 'Redactar una resposta reutilitzable',
        page: 61,
        outcomes: [
          { key: '5.4.2.1', action: 'Justifica dues alternatives per al fòrum tècnic', type: 'A' },
          { key: '5.4.2.2', action: 'Incorpora la solució comprovada al procediment de l’equip', type: 'A' },
        ],
      },
      {
        code: '5.4.3',
        title: 'Resoldre la lentitud recurrent',
        page: 61,
        outcomes: [
          { key: '5.4.3.1', action: 'Ajusta el recurs que limita el servei', type: 'P' },
          { key: '5.4.3.2', action: 'Compara mesures abans i després en condicions equivalents', type: 'P' },
          {
            key: '5.4.3.3',
            action: 'Configura al simulador una comprovació periòdica amb avís i registre',
            type: 'P',
          },
          {
            key: '5.4.3.4',
            action: 'Optimitza un recurs de la pàgina i verifica la millora en el temps de càrrega',
            type: 'P',
          },
        ],
      },
      {
        code: '5.4.4',
        title: 'Tancar l’atenció',
        page: 61,
        outcomes: [
          { key: '5.4.4.1', action: 'Confirma amb la persona que l’operació torna a funcionar', type: 'P' },
          { key: '5.4.4.2', action: 'Li ensenya a reconèixer el problema si reapareix', type: 'A' },
          {
            key: '5.4.4.3',
            action: 'Delimita el consentiment, les dades visibles i el final del suport remot',
            type: 'P',
          },
        ],
      },
    ],
  },
];

export const findMission = (target: string) =>
  MISSIONS.find((m) => m.id === target || target === m.code || target.startsWith(m.code + '.'));
export const missionFor = (target: string) => {
  const mission = findMission(target);
  if (!mission) throw new Error('Objectiu desconegut ' + target);
  return mission;
};
export const districtFor = (id: string) => DISTRICTS.find((d) => d.id === id);
export const targetId = (level: 2 | 3, code: string) => 'ACTIC-2026/N' + level + '/' + code;
