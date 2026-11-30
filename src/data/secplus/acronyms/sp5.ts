import type { Flashcard, GlossaryEntry } from '../../../lib/types';
import type { LessonExpansion } from '../../practical/shared';
import { check, h, p, table } from '../../practical/shared';

/** Siglas oficiales SY0-701 del dominio 5: bloques añadidos al final de sus lecciones, tarjetas y glosario. */

const HEAD = ['Sigla', 'Qué es', 'Qué te puede preguntar el examen'];

export const SP5_ACRONYM_EXPANSIONS: Record<string, LessonExpansion> = {
  // 5.1 — la política de SDLC y cómo se elige la forma de desarrollar
  sp5m1: {
    minutes: 2,
    objectives: ['Situar **SDLM** y **RAD** respecto a la política de **SDLC** de la lista oficial de siglas'],
    blocks: [
      h('Siglas de la lista oficial: cómo se desarrolla el software'),
      p('La política de **SDLC** que has visto arriba dice **qué** tiene que pasar con la seguridad en cada fase del desarrollo. Falta decidir **de qué manera** trabaja el equipo para recorrer esas fases, y ahí entran dos siglas de la lista oficial. Ninguna cambia la regla de fondo: elijas el método que elijas, la política sigue exigiendo requisitos de seguridad, revisión y pruebas antes de producción.'),
      table(HEAD, [
        ['**SDLM** (Software Development Lifecycle Methodology)', 'El método concreto con el que la organización recorre el ciclo de vida: en cascada, ágil, iterativo o de desarrollo rápido. El SDLC es el «qué fases hay»; la SDLM es el «cómo las recorremos».', 'Que no la confundas con el SDLC: si el enunciado habla de **elegir entre cascada y ágil**, está hablando de metodología. La política de seguridad debe valer para cualquiera de ellas.'],
        ['**RAD** (Rapid Application Development)', 'Una metodología que prioriza prototipos rápidos y entregas cortas con el usuario delante, en lugar de una planificación larga y cerrada al principio.', 'El riesgo típico: con tanta prisa, los requisitos de seguridad y las pruebas se saltan. La respuesta correcta es **meter la seguridad en cada iteración**, no renunciar al método.'],
      ]),
      check(
        'A development team switches from a waterfall model to Rapid Application Development and releases a new prototype every two weeks. What should the SDLC security policy require?',
        [
          'Security reviews only once, after the final prototype is approved',
          'Security requirements and testing built into every iteration',
          'An exemption from the policy until the project leaves RAD',
          'A new policy written specifically for each prototype',
        ],
        1,
        'Cambiar de metodología (SDLM) no cambia la política de SDLC: la seguridad tiene que acompañar cada iteración. Revisar solo al final repite el fallo clásico de dejar la seguridad para el último momento; una exención deja sin control justo la fase de más prisa, y escribir una política por prototipo confunde política con procedimiento.',
      ),
    ],
  },

  // 5.1 — quién es quién en la dirección y en la operación de la seguridad
  sp5m2: {
    minutes: 3,
    objectives: ['Reconocer los cargos **CIO**, **CTO**, **CSO** e **ISSO** y qué parte del gobierno de la seguridad le toca a cada uno'],
    blocks: [
      h('Siglas de la lista oficial: los cargos'),
      p('Las estructuras de gobierno que acabas de ver las ocupan personas con cargo, y el examen las nombra por sus siglas. Ya conoces al **CEO**, al **CFO** y al **CISO** de lecciones anteriores. Faltan cuatro. La idea que ordena la tabla es la misma de toda la lección: unos **deciden y responden** ante el consejo, y otros **aplican** esas decisiones en un sistema concreto.'),
      table(HEAD, [
        ['**CIO** (Chief Information Officer)', 'Responsable de los sistemas de información de la organización: qué se compra, cómo se opera y cómo sirve al negocio.', 'Cargo de contexto. Suele cargar con el riesgo tecnológico del día a día; en muchas organizaciones el CISO le reporta, y eso puede crear un conflicto entre operar los sistemas y vigilarlos.'],
        ['**CTO** (Chief Technology Officer)', 'Responsable de la estrategia tecnológica y de la innovación: qué tecnologías adopta la organización y hacia dónde evoluciona su arquitectura.', 'Cargo de contexto. Distínguelo del CIO: el CTO mira hacia fuera y hacia el futuro (producto, tecnología nueva); el CIO hacia dentro (los sistemas que ya funcionan).'],
        ['**CSO** (Chief Security Officer)', 'Máximo responsable de la seguridad de la organización, a menudo con un alcance más amplio que el CISO porque incluye la seguridad física y la de las personas.', 'Cargo de contexto. Si el enunciado junta instalaciones, vigilancia y seguridad de la información bajo una sola persona, es el perfil de un CSO.'],
        ['**ISSO** (Information Systems Security Officer)', 'Responsable de la seguridad de **un sistema o un conjunto de sistemas concreto**: mantiene su documentación de seguridad, vigila que sus controles funcionen y gestiona sus cambios y excepciones.', 'Clave: es un rol de **ejecución** sobre un sistema, no de dirección. Quien fija la política es la dirección o el CISO; quien vela por que ese sistema la cumpla es el ISSO.'],
      ]),
      check(
        'The port assigns one person to keep the security documentation of the crane-scheduling system current, track its control status and coordinate its patching exceptions. Which role is this?',
        ['CTO', 'Data owner', 'ISSO', 'CIO'],
        2,
        'El ISSO se ocupa de la seguridad de un sistema concreto en el día a día: su documentación, sus controles y sus excepciones. El CTO y el CIO son cargos de dirección que no bajan a un sistema; el data owner clasifica los datos y aprueba accesos, pero no mantiene la documentación ni los controles técnicos de un sistema.',
      ),
    ],
  },

  // 5.2 — ROI junto a la ALE de la lección anterior
  sp5m4: {
    minutes: 2,
    objectives: ['Calcular el **ROI** de un control a partir de la **ALE** que reduce y de su coste anual'],
    blocks: [
      h('Siglas de la lista oficial: el retorno de un control'),
      p('Cuando eliges **mitigate**, alguien te va a preguntar si el control merece lo que cuesta. Con la aritmética de la lección anterior ya puedes contestar en el idioma del consejo. Vuelve al riesgo **R-014**: la ALE era de 50.000 € al año y el backup inmutable con EDR gestionado costaba 20.000 € al año. Si el control elimina esa pérdida esperada, el beneficio neto es de 30.000 € y el retorno es 30.000 / 20.000, es decir, un **150 %**.'),
      table(HEAD, [
        ['**ROI** (Return on Investment)', 'Lo que se gana con una inversión comparado con lo que cuesta: (beneficio − coste) / coste. En seguridad, el «beneficio» es la reducción de la ALE que consigue el control.', 'Clave en decisiones de riesgo: un ROI positivo justifica el control en términos financieros; uno negativo obliga a buscar otro argumento (ley, seguridad de las personas) o a elegir otra respuesta al riesgo.'],
      ]),
      check(
        'A control costs 25,000 EUR per year and lowers the ALE of a risk from 40,000 EUR to 10,000 EUR. What is its return on investment (ROI)?',
        [
          '20 %, because the net gain of 5,000 EUR is a fifth of the cost',
          '75 %, because the ALE falls by 30,000 EUR out of 40,000 EUR',
          '120 %, because the reduction of 30,000 EUR is divided by the cost',
          '0 %, because the remaining ALE cancels out the gain',
        ],
        0,
        'El beneficio es la reducción de la ALE: 40.000 − 10.000 = 30.000 €. Restando el coste quedan 5.000 €, y 5.000 / 25.000 = 20 %. El 75 % mide cuánto baja el riesgo, no el retorno; el 120 % divide la reducción entre el coste sin restarlo antes; y la ALE residual no anula nada, es el riesgo que se acepta.',
      ),
    ],
  },

  // 5.3 — servicios gestionados de seguridad
  sp5m5: {
    minutes: 2,
    objectives: ['Distinguir un **MSSP** de un servicio de **MaaS** y aplicarles la misma evaluación de terceros'],
    blocks: [
      h('Siglas de la lista oficial: seguridad contratada como servicio'),
      p('Todo lo que has visto en esta lección —due diligence, right-to-audit clause, SLA, vigilancia continua— se aplica con más razón cuando lo que contratas **es la propia seguridad**. Son proveedores que ven tus registros, tus alertas y a veces tus consolas de administración, así que su riesgo de terceros es especialmente alto.'),
      table(HEAD, [
        ['**MSSP** (Managed Security Service Provider)', 'Empresa que opera servicios de seguridad por cuenta del cliente: vigilancia desde un SOC, gestión de cortafuegos, respuesta a alertas, gestión de vulnerabilidades.', 'Clave: externalizas la **operación**, no la **responsabilidad**. El contrato debe fijar en el SLA los tiempos de detección y aviso, y el derecho a auditar.'],
        ['**MaaS** (Monitoring as a Service)', 'Servicio en la nube que vigila tus sistemas por ti: disponibilidad, rendimiento o eventos de seguridad, con paneles y alertas.', 'Sigla de la lista que aparece poco en las preguntas. Si sale, es un servicio de vigilancia concreto; un MSSP suele abarcar más y además **actúa** sobre lo que ve.'],
      ]),
      check(
        'The port hires a Managed Security Service Provider (MSSP) to run 24x7 monitoring and first response. After a breach that the MSSP detected late, the regulator asks who is accountable for protecting the passenger data. Who is?',
        [
          'The MSSP alone, since monitoring was contractually its job',
          'The regulator, since it approved the outsourcing model',
          'Nobody, until a court decides how the contract is read',
          'The port, which kept the accountability',
        ],
        3,
        'Contratar a un MSSP traslada la operación de la seguridad, no la responsabilidad ante la reguladora: el puerto sigue respondiendo y después reclama al proveedor según el contrato y el SLA. La reguladora no asume la responsabilidad de nadie, y esperar a un juez no exime al puerto de sus obligaciones mientras tanto.',
      ),
    ],
  },

  // 5.4 — privacidad: quién vigila el cumplimiento
  sp5m6: {
    minutes: 2,
    objectives: ['Distinguir al **DPO** del data controller, del processor y del data owner'],
    blocks: [
      h('Siglas de la lista oficial: quien vigila la privacidad'),
      p('A los roles de privacidad que acabas de ordenar les falta uno, y es el que el examen usa como distractor. El **DPO** no decide para qué se usan los datos, ni los trata, ni es su dueño: **vigila** que la organización cumpla la normativa de protección de datos y hace de interlocutor con la autoridad de control y con las personas afectadas.'),
      table(HEAD, [
        ['**DPO** (Data Protection Officer)', 'La figura que supervisa el cumplimiento de la normativa de privacidad, asesora sobre él y atiende a la autoridad de control y a los titulares de los datos. El GDPR la llama Data Protection Officer; la lista de CompTIA la escribe como **Data Privacy Officer**: es la misma sigla.', 'Clave: si la pregunta es **quién decide la finalidad**, es el controller; **quién trata por encargo**, el processor; **quién aprueba accesos**, el owner; **quién supervisa y asesora con independencia**, el DPO.'],
      ]),
      check(
        'At the Halden Port Authority, which role monitors compliance with data protection law, advises on privacy impact, and acts as the contact point for the supervisory authority?',
        ['Data controller', 'Data protection officer', 'Data processor', 'Data custodian'],
        1,
        'Supervisar el cumplimiento, asesorar y atender a la autoridad de control es justo la función del DPO. El controller decide la finalidad y los medios del tratamiento y por eso no puede vigilarse a sí mismo; el processor trata datos por encargo, y el custodian aplica controles técnicos como permisos, cifrado o copias.',
      ),
    ],
  },

  // 5.5 — qué pasa con un hallazgo de auditoría
  sp5m7: {
    minutes: 1,
    objectives: ['Explicar qué recoge un **CAR** después de un hallazgo de auditoría'],
    blocks: [
      h('Siglas de la lista oficial: después del hallazgo'),
      p('Una auditoría no termina cuando se escribe el hallazgo. El comité de auditoría exige un plan de acción con fecha, y el documento que lo sostiene tiene sigla propia.'),
      table(HEAD, [
        ['**CAR** (Corrective Action Report)', 'El informe que documenta una no conformidad y su arreglo: qué se encontró, la causa raíz, la acción correctiva, quién la ejecuta, para cuándo y cómo se comprobará que funcionó.', 'Si un enunciado pregunta cómo se **sigue** un hallazgo hasta cerrarlo, la pieza es el CAR. Las cuentas huérfanas de Halden, por ejemplo, necesitan uno con responsable y fecha, no solo una mención en el informe.'],
      ]),
    ],
  },
};

export const SP5_ACRONYM_CARDS: Flashcard[] = [
  { id: 'fcpa501', sectionId: 'sp5', front: 'SDLC vs SDLM (and where RAD fits)', back: 'The SDLC is the set of phases software goes through; the SDLM (software development lifecycle methodology) is the way a team walks through them, such as waterfall, agile or RAD (rapid application development). Changing methodology never removes the security requirements of the SDLC policy.' },
  { id: 'fcpa502', sectionId: 'sp5', front: 'ISSO vs CISO', back: 'The CISO sets security strategy and policy for the whole organization. The ISSO (information systems security officer) keeps one system or set of systems compliant day to day: its security documentation, control status and exceptions.' },
  { id: 'fcpa503', sectionId: 'sp5', front: 'How do you compute the ROI of a security control?', back: 'ROI (return on investment) = (reduction in ALE − annual cost of the control) / annual cost of the control. A positive ROI justifies the control financially; a negative one needs another argument, such as a legal duty or human safety.' },
  { id: 'fcpa504', sectionId: 'sp5', front: 'What changes, and what does not, when you hire an MSSP?', back: 'A managed security service provider (MSSP) takes over security operations such as SOC monitoring or firewall management. Accountability stays with the customer, so the contract needs an SLA with detection and notification times and a right-to-audit clause.' },
  { id: 'fcpa505', sectionId: 'sp5', front: 'DPO vs data controller', back: 'The controller decides the purpose and means of processing personal data. The DPO (data protection officer; CompTIA lists it as data privacy officer) independently monitors compliance, advises and is the contact for the supervisory authority.' },
  { id: 'fcpa506', sectionId: 'sp5', front: 'What does a corrective action report (CAR) contain?', back: 'The finding or nonconformity, its root cause, the corrective action, an owner, a due date and how its effectiveness will be verified. It is how an audit finding is tracked until it is closed.' },
];

export const SP5_ACRONYM_GLOSSARY: GlossaryEntry[] = [
  { sectionId: 'sp5', term: 'Chief Information Officer (CIO)', def: 'Directivo responsable de los sistemas de información de la organización y de cómo sirven al negocio; en muchas empresas el CISO le reporta.' },
  { sectionId: 'sp5', term: 'Chief Security Officer (CSO)', def: 'Máximo responsable de la seguridad de la organización, a menudo con un alcance que incluye además la seguridad física y la de las personas.' },
  { sectionId: 'sp5', term: 'Chief Technology Officer (CTO)', def: 'Directivo responsable de la estrategia tecnológica y de la adopción de tecnologías nuevas; mira al producto y al futuro, mientras el CIO mira a los sistemas en operación.' },
  { sectionId: 'sp5', term: 'Corrective Action Report (CAR)', def: 'Informe que documenta una no conformidad o un hallazgo de auditoría, su causa raíz, la acción correctiva, su responsable, el plazo y cómo se verificará que funcionó.' },
  { sectionId: 'sp5', term: 'Data Protection Officer (DPO)', def: 'Figura que supervisa con independencia el cumplimiento de la normativa de protección de datos, asesora y atiende a la autoridad de control y a los titulares. La lista de CompTIA la escribe como Data Privacy Officer; no decide la finalidad del tratamiento, eso es del controller.' },
  { sectionId: 'sp5', term: 'Information Systems Security Officer (ISSO)', def: 'Responsable de la seguridad de un sistema o conjunto de sistemas concreto: mantiene su documentación de seguridad, vigila sus controles y gestiona sus cambios y excepciones.' },
  { sectionId: 'sp5', term: 'Monitoring as a Service (MaaS)', def: 'Servicio en la nube que vigila sistemas del cliente (disponibilidad, rendimiento o eventos de seguridad) y le entrega paneles y alertas.' },
  { sectionId: 'sp5', term: 'Managed Security Service Provider (MSSP)', def: 'Proveedor que opera servicios de seguridad por cuenta del cliente, como un SOC, la gestión de cortafuegos o la respuesta a alertas. El cliente conserva la responsabilidad.' },
  { sectionId: 'sp5', term: 'Rapid Application Development (RAD)', def: 'Metodología de desarrollo basada en prototipos rápidos y entregas cortas con el usuario; exige integrar la seguridad en cada iteración para que la prisa no la deje fuera.' },
  { sectionId: 'sp5', term: 'Return on Investment (ROI)', def: 'Relación entre lo que aporta una inversión y lo que cuesta: (beneficio − coste) / coste. En riesgo, el beneficio de un control es la reducción de la ALE que consigue.' },
  { sectionId: 'sp5', term: 'Software Development Lifecycle Methodology (SDLM)', def: 'Método concreto con el que un equipo recorre las fases del SDLC, como cascada, ágil o RAD; la política de seguridad del SDLC debe aplicarse sea cual sea el método.' },
];
