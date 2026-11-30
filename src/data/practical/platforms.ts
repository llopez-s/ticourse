import type { Block } from '../../lib/types';
import { check, h, links, p, table, type LessonExpansion } from './shared';

// MISP y Maltego: las dos herramientas con laboratorio propio en FOR578 (secciones 3 y 4) que
// el curso no nombraba. Entran en los objetivos GCTI «Collecting and Storing Data Sets»,
// «Pivoting» y «Sharing Intelligence», así que sus controles son obligatorios (no `optional`).
// Fuentes consultadas el 2026-11-30: guía de usuario de MISP (circl.lu/doc/misp: modelo de
// datos, compartición, correlación, warninglists, feeds, taxonomías), misp-project.org/features
// y docs.maltego.com (qué es un transform, machines, Data Pass y Connectors, productos y planes).
// Lo que depende de versión o de plan se rotula como valor del fabricante y con fecha.

const syllabus = (tool: string): Block => ({
  t: 'callout', kind: 'tip', title: `Herramienta del temario · ${tool}`,
  md: 'FOR578 dedica un laboratorio a esta herramienta y el examen GCTI pregunta por lo que hace y por cómo se razona con ella. No necesitas memorizar menús: necesitas saber qué representa cada pieza y qué conclusiones **no** permite.',
});

/** Base checks: official GCTI material, so they count for lesson completion. */
const base = (q: string, choices: string[], answer: number, explain: string): Block =>
  check(q, choices, answer, explain, false);

export const PLATFORM_EXPANSIONS: Record<string, LessonExpansion> = {
  s3m3: {
    minutes: 7,
    objectives: ['Pivotar visualmente con Maltego (entidades, transforms, grafos) y reconocer los límites de sus resultados'],
    blocks: [
      syllabus('Maltego'),
      h('Maltego: el pivoteo dibujado'),
      p('Todo lo que has hecho en esta lección a mano (dominio → IP → otros dominios → certificado → más servidores) se puede hacer en un **grafo**. **Maltego**, de la empresa alemana Maltego Technologies, es la herramienta de análisis de vínculos (*link analysis*) que usa FOR578 para eso. Su idea es sencilla: cada dato es un nodo, y cada consulta que haces sobre un nodo dibuja nodos nuevos unidos a él.'),
      table(['Pieza', 'Qué es', 'En el caso de esta lección'], [
        ['**Entity**', 'Un dato suelto con su tipo: dominio, nombre DNS, dirección IPv4, correo, persona, hash…', 'El dominio del phishing, la IP del VPS'],
        ['**Transform**', 'Un pequeño programa que recibe una entidad, consulta una fuente y devuelve entidades relacionadas', 'Dominio → registro MX; nombre DNS → dirección IP'],
        ['**Link**', 'La línea que une la entidad de entrada con las que devolvió el transform', 'La resolución que encontraste en pDNS'],
        ['**Graph**', 'El lienzo donde se acumulan entidades y vínculos; es tu mapa de la infraestructura', 'Todo el clúster de VELVET CICADA en una vista'],
        ['**Machine**', 'Una macro que encadena transforms y filtros para repetir un recorrido de pivoteo', 'Dominio → nombres DNS → IPs → bloques de red, de una vez'],
      ]),
      p('Los transforms no traen los datos de Maltego en sí: consultan a **proveedores** (DNS pasivo, WHOIS, reputación, *sandboxes*…). En 2026 Maltego los ofrece como **Data Pass** (módulos ya instalados) y **Connectors** (para fuentes de las que ya tienes clave de API). La consecuencia de analista es la misma que con cualquier fuente: cada transform hereda la cobertura, el retraso y los sesgos del proveedor que hay detrás, y ese proveedor ve qué estás consultando.'),
      h('Lo que el grafo no te dice'),
      p('Un grafo bonito convence más de lo que demuestra. Tres trampas que el examen conoce bien:'),
      table(['Trampa', 'Por qué engaña', 'Qué haces'], [
        ['**Nodos concentradores**', 'Una IP de CDN o de *hosting* compartido se une a cientos de dominios ajenos y parece el centro del clúster', 'La tratas como pivote ruidoso (lo viste arriba): la marcas y no sigues pivotando por ella'],
        ['**Resultados recortados**', 'Valor del fabricante (planes de mayo de 2026): el plan gratuito **Basic**, que sustituyó a la antigua Community Edition, devuelve como mucho **24 resultados por transform**', 'Que un dominio no aparezca no prueba que no esté ahí; anotas el límite y, si importa, consultas la fuente directamente'],
        ['**Vínculos sin tiempo**', 'Una línea dominio→IP no dice cuándo resolvió; el grafo mezcla años distintos', 'Anotas fechas de primera y última vez vistos antes de unir dos nodos en el mismo periodo'],
      ]),
      p('Un vínculo en el grafo es un **candidato**, igual que en el pivoteo manual: se corrobora con evidencia independiente antes de agrupar. Y guarda el grafo con la fecha y los transforms usados, porque otra persona tiene que poder repetir tu camino.'),
      base('A Maltego transform run on a shared-hosting IP returns 24 domains, the maximum for the free plan. Your suspicious domain is not among them. What can you conclude?', [
        'The suspicious domain was never hosted on that IP, since the transform checked it',
        'Nothing about absence: results may be capped, and shared hosting is a noisy pivot anyway',
        'All 24 returned domains belong to the same actor, since they share one IP address',
        'The IP is a sinkhole, because legitimate hosting would return more than 24 domains',
      ], 1, 'A capped result list cannot show that something is missing, and a shared-hosting IP links unrelated tenants. Absence in a truncated list is not evidence, and co-hosting alone does not cluster domains.'),
      base('In Maltego, what does a transform do?', [
        'It stores a confirmed indicator in the team\'s threat intelligence platform for sharing',
        'It converts a graph into a STIX bundle so it can be published to a TAXII collection',
        'It takes one entity, queries a data source and returns related entities to the graph',
        'It scores each entity\'s maliciousness so the analyst can skip corroboration steps',
      ], 2, 'A transform is code that fetches information related to an input entity and returns it as new entities. It does not store, publish or judge maliciousness: what it returns are pivot candidates.'),
      links('Fuentes', [
        { label: 'Maltego · What is a Transform?', href: 'https://docs.maltego.com/en/support/solutions/articles/15000034010-what-is-a-transform-' },
        { label: 'Maltego · Machines (Transform Macros)', href: 'https://docs.maltego.com/en/support/solutions/articles/15000019249-machines-transform-macros-' },
        { label: 'Maltego · Products and plans', href: 'https://docs.maltego.com/en/support/solutions/articles/15000036759-maltego-products-and-plans' },
      ]),
    ],
  },
  s3m4: {
    minutes: 9,
    objectives: ['Almacenar y compartir inteligencia en MISP: eventos, atributos, distribución, taxonomías, warninglists y correlación'],
    blocks: [
      syllabus('MISP'),
      h('MISP: donde se guarda y se comparte lo recogido'),
      p('Las comunidades de esta lección (ISAC, CERT, grupos de confianza) necesitan un sitio donde dejar lo que saben y de donde recogerlo. El más extendido es **MISP**, una plataforma de inteligencia de amenazas (TIP) de código abierto. Es la que usa FOR578 en su laboratorio de almacenamiento. A noviembre de 2026, la versión para producción es la 2.5 y la 3.0 está en pruebas; los conceptos de abajo valen para las dos.'),
      table(['Pieza', 'Qué es'], [
        ['**Event**', 'El sobre que agrupa una investigación, un incidente, una campaña o un informe. Es la unidad que se publica y se comparte'],
        ['**Attribute**', 'Un valor con **categoría** (para qué sirve, p. ej. *Network activity*) y **tipo** (qué es, p. ej. `domain`, `ip-dst`, `sha256`)'],
        ['**Object**', 'Varios atributos que describen una sola observación (un archivo con su nombre, tamaño y hashes), según una plantilla'],
        ['**Tag / taxonomy**', 'Etiquetas. Una *taxonomy* fija un vocabulario común como *machine tags*, por ejemplo `tlp:amber`'],
        ['**Galaxy / cluster**', 'Conocimiento organizado: cada *cluster* es un concepto con descripción y relaciones (un actor, una técnica de ATT&CK)'],
        ['**Sighting**', 'Opinión sobre un atributo: lo he visto, es un falso positivo o ha caducado'],
        ['**Proposal**', 'Cambio que sugieres en el evento de otra organización; lo acepta o no su dueña'],
        ['**Event report**', 'La narración en Markdown junto a los datos estructurados'],
      ]),
      h('Distribución: quién lo recibe'),
      p('Cada evento (y cada atributo, que si no dice otra cosa hereda la del evento) tiene un **nivel de distribución**. Es lo que decide hasta dónde viaja en la sincronización entre servidores MISP:'),
      table(['Nivel', 'Quién lo ve'], [
        ['0 · *Your organisation only*', 'Solo tu organización'],
        ['1 · *This community only*', 'Las organizaciones de tu servidor MISP'],
        ['2 · *Connected communities*', 'También las de los servidores conectados al tuyo (un salto más)'],
        ['3 · *All communities*', 'Se propaga de servidor en servidor, sujeto a los filtros de sincronización'],
        ['4 · *Sharing group*', 'Una lista explícita de organizaciones, elegida para ese contenido'],
      ]),
      p('En la sincronización normal entre servidores, el nivel **baja** para que el evento no salte más de la cuenta: el nivel 2 llega al otro servidor como 1 (por *push* o por *pull*); el nivel 1 no se empuja, y si se trae por *pull* llega como 0; el nivel 3 se mantiene. Y la trampa clásica: **la etiqueta TLP no es la distribución**. Etiquetar `tlp:clear` dice qué puede hacer quien lo reciba, pero no hace accesible el evento a nadie; un evento `tlp:clear` con nivel 0 no sale de tu organización. Al revés también: un `tlp:red` con nivel 3 viajará a todas partes. Las dos cosas se revisan siempre juntas.'),
      h('Lo que MISP te ayuda a no hacer mal'),
      table(['Función', 'Para qué sirve', 'Lo que no significa'], [
        ['**Correlación**', 'Une automáticamente atributos de eventos distintos con el mismo valor (o parecido, si se configura: *ssdeep*, una IP dentro de un rango de red)', 'Una coincidencia es una pista: no prueba que algo sea malicioso, ni el mismo dueño, ni una confirmación independiente'],
        ['**IDS flag** (`to_ids`)', 'Marca si el atributo está pensado para detección y se exporta a reglas y listas de bloqueo', 'No es la confianza ni la frescura del dato: se decide aparte'],
        ['**Warninglists**', 'Avisan si un valor está en una lista conocida: rangos privados, DNS públicos, dominios muy comunes, el hash de un archivo vacío', 'Un aviso es motivo para revisar, no prueba de que sea benigno ni malicioso'],
        ['**Feeds**', 'Traen datos de fuentes externas en formato MISP, CSV o texto libre, para consultarlos o importarlos como eventos', 'Activar la caché de un feed no lo importa: son dos pasos distintos'],
      ]),
      p('Además de la sincronización *push*/*pull* entre servidores, MISP exporta a **STIX 1 y 2**, CSV, reglas de **Suricata**, **Snort** y **Zeek**, y tiene una API con búsqueda (*restSearch*) y la biblioteca de Python **PyMISP**. Así enlaza con s3m5: STIX y TAXII para hablar con otras plataformas, y el `to_ids` para decidir qué baja a los controles.'),
      base('An analyst tags a MISP event tlp:clear but leaves its distribution at "Your organisation only". Who receives it through synchronisation?', [
        'Every connected community, because TLP:CLEAR allows unrestricted sharing',
        'No one outside the organisation: the TLP tag does not change the distribution level',
        'Only the sharing group that the TLP:CLEAR taxonomy creates by default for the event',
        'Every organisation on the same instance, since TLP:CLEAR raises it to level 1',
      ], 1, 'In MISP the distribution level decides where an event travels; a TLP tag only tells recipients how they may share it. A tlp:clear tag does not make an event accessible by itself, so both must be set deliberately.'),
      base('An attribute 8.8.8.8 with the IDS flag set triggers a warninglist hit for public DNS resolvers. What is the best action?', [
        'Push it to the firewall blocklist at once, since the IDS flag means it is confirmed',
        'Delete the whole event, because a warninglist hit proves the report is a false positive',
        'Review its context and likely clear the IDS flag so it is not exported for blocking',
        'Raise the event to "All communities" so other teams can confirm whether it is malicious',
      ], 2, 'A warninglist hit is a reason to review, not proof either way. A public resolver in a report is usually context, not an indicator, so it should not reach detection or blocking exports; the rest of the event may still be valuable.'),
      base('MISP correlates an IP in your incident event with an IP in a partner\'s event from two years ago. What does the correlation establish?', [
        'A lead to investigate, with time windows and context, before any clustering',
        'That both incidents were carried out by the same activity group',
        'That the IP is malicious today, so it should be blocked across the organisation',
        'An independent confirmation of your incident by the partner organisation',
      ], 0, 'Correlation only connects shared values. Infrastructure is recycled and shared, so a match two years apart needs dates, function and independent evidence; it does not by itself establish maliciousness, common ownership or corroboration.'),
      base('You push an event with distribution "Connected communities" to a partner\'s MISP server. How does it arrive there?', [
        'As "All communities", so the partner can forward it without limits',
        'As "Your organisation only", visible to the partner\'s administrators alone',
        'With the same level, so it keeps hopping to every server connected downstream',
        'As "This community only", so it reaches that server\'s organisations and stops there',
      ], 3, 'MISP lowers the distribution level at each synchronisation boundary. A level-2 event pushed to another instance is imported as level 1, which keeps it within that community instead of travelling further.'),
      links('Fuentes', [
        { label: 'MISP · Funciones y formatos de exportación', href: 'https://www.misp-project.org/features/' },
        { label: 'MISP · Modelo de datos (guía de usuario)', href: 'https://www.circl.lu/doc/misp/data-model/index.html' },
        { label: 'MISP · Compartición y distribución', href: 'https://www.circl.lu/doc/misp/sharing/index.html' },
        { label: 'MISP · Correlación', href: 'https://www.circl.lu/doc/misp/correlation/index.html' },
        { label: 'MISP · Warninglists', href: 'https://www.circl.lu/doc/misp/warninglists/index.html' },
        { label: 's3m5 · IOCs, STIX/TAXII y YARA', href: '/learn/s3m5' },
      ]),
    ],
  },
};
