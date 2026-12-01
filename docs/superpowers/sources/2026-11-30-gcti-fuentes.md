# GCTI: dossier de fuentes

> Empezado el 2026-11-30 (Task 1 del plan `docs/superpowers/plans/2026-11-30-gcti-profundizar.md`). Una sección por
> sección del curso; esta primera entrega cubre `s1` (`s1m1`–`s1m6`). Las secciones `s4`, `s2`, `s5` y `s3` se añaden en
> sus tareas.
>
> Reglas (del diseño, «Decisiones tras la revisión del diseño»): cada dato que se enseñe sale de una fuente pública citada
> aquí; las primarias mandan; las secundarias (fabricantes, libros) se citan como tales. El temario de FOR578 en sans.org y
> los objetivos de giac.org se usan **solo como lista de temas**, nunca como texto. Nada de material filtrado de SANS.
> Las lecciones se escriben con palabras propias: las citas textuales, cortas y marcadas.

## Cómo se leyó cada fuente

- **Texto completo:** el PDF o la página se descargó y se leyó entero o en las partes citadas (`pdftotext -layout`, o
  `curl` + búsqueda literal de las frases citadas).
- **Resumen de la herramienta:** se leyó a través del resumidor de la herramienta de consulta web; las frases marcadas
  «verificada» se comprobaron después con `curl` y búsqueda literal. Lo no verificado se usa solo parafraseado.
- Fecha de consulta de todas: **2026-11-30**.

## Fuentes de `s1`

### [F1] ICD 203, *Analytic Standards*

- **Referencia:** Office of the Director of National Intelligence, Intelligence Community Directive 203, *Analytic
  Standards*, firmada el 2 de enero de 2015 (James R. Clapper); enmiendas técnicas firmadas el 21 de enero de 2022.
  `https://www.dni.gov/files/documents/ICD/ICD-203.pdf` (redirige a `https://archive.dni.gov/files/documents/ICD/ICD-203.pdf`).
- **Lectura:** texto completo (PDF, `pdftotext`).
- **Sostiene:**
  - Cinco estándares analíticos: *Objective*; *Independent of political consideration*; *Timely* («disseminated in
    time for it to be actionable»); *Based on all available sources* (identificar huecos críticos y trabajar con la
    colección); *Implements and exhibits Analytic Tradecraft Standards* (D.6.a–e).
  - Nueve estándares de oficio (D.6.e(1)–(9)): describir calidad y credibilidad de fuentes (con ICD 206); expresar y
    explicar la incertidumbre (probabilidad del hecho **y** confianza en el juicio); distinguir información de base,
    asunciones y juicios (definiciones de *assumption* y *judgment*); análisis de alternativas; relevancia para el
    cliente; argumentación clara con el mensaje principal al principio; explicar cambio o continuidad de juicios;
    juicios exactos (no evitar juicios difíciles); información visual.
  - Escala de probabilidad de 7 tramos con dos juegos de términos por tramo: *almost no chance / remote* 1–5 %;
    *very unlikely / highly improbable* 5–20 %; *unlikely / improbable* 20–45 %; *roughly even chance / roughly even
    odds* 45–55 %; *likely / probable* 55–80 %; *very likely / highly probable* 80–95 %; *almost certain / nearly
    certain* 95–99 %. Se recomienda no mezclar filas.
  - Regla: no combinar en la misma frase un nivel de confianza y un grado de probabilidad.
  - La confianza se apoya en la lógica y la base de evidencia (cantidad y calidad de fuentes, comprensión del tema).
- **Uso en `s1`:** `s1m1` apartados 1.3–1.4; `s1m4` 4.4; `s1m3` 3.3 (relevancia); `s1m5` 5.5 (huecos). El detalle de
  escritura queda para `s5m2`.

### [F2] JP 2-0, *Joint Intelligence* (edición de 2013)

- **Referencia:** U.S. Joint Chiefs of Staff, Joint Publication 2-0, *Joint Intelligence*, 22 de octubre de 2013. Página
  canónica de la serie: `https://www.jcs.mil/Doctrine/Joint-Doctrine-Pubs/2-0-Intelligence-Series` (publica la edición
  vigente, que no es la de 2013). Copia leída (espejo público de la edición de 2013):
  `https://everyspec.com/DoD/DoD-PUBLICATIONS/download.php?spec=JOINT_PUB_2-0_22OCT2013.054548.pdf`.
- **Lectura:** texto completo (PDF, `pdftotext`). **Límite:** es la edición de 2013 desde un espejo; existe una edición
  posterior que no se ha consultado. Enseñar el contenido como «JP 2-0 (2013)».
- **Sostiene:**
  - Fig. I-1: entorno → data → (collection) → (processing & exploitation) → information → (analysis & production) →
    intelligence. Rasgos que separan intelligence de information: permite anticipar situaciones y aclara las diferencias
    entre cursos de acción; su «naturaleza estimativa».
  - I-3: el proceso tiene **seis categorías**: planning and direction; collection; processing and exploitation; analysis
    and production; **dissemination and integration**; **evaluation and feedback**. Pueden ocurrir casi a la vez o
    saltarse (ejemplo: petición de imágenes resuelta con material ya explotado); la información relevante puede ir
    directa al usuario.
  - Definición de *planning and direction* (requisitos, arquitectura, plan de colección, órdenes y peticiones).
  - PIRs: el J-2 consolida y recomienda, **el comandante designa los PIR**; reciben más apoyo; se ordenan por prioridad;
    se actualizan por fase; PIR + FFIR = CCIR; de los PIR salen *information requirements*; las *EEI* son el subconjunto
    que respondería a un PIR; de ahí las RFI; si la información existe → *production requirement*; si no → *collection
    requirement*. La RFI es un requisito ad hoc urgente, distinto de los standing.
  - Processing and exploitation: convertir lo recogido en formas utilizables (conversión y correlación de datos,
    traducción, descifrado…).
  - Evaluation and feedback: continua en todo el proceso; ejemplos (reformular un requisito, reasignar un sensor, revisar
    un producto); detectar fallos pronto.
  - Niveles: estratégico, operacional y táctico; el nivel **no** va asociado al tamaño ni al tipo de unidad; medios
    «estratégicos» apoyan lo táctico y tropas sobre el terreno pueden obtener inteligencia de valor estratégico.
  - Apéndice A: confianza Low / Moderate / High basada en número de asunciones clave, credibilidad y diversidad de las
    fuentes y solidez de la argumentación; «we judge» / «we assess» marcan el juicio clave.
  - Apéndice B: disciplinas GEOINT (imagery, IMINT, geospatial information), HUMINT, SIGINT (COMINT, ELINT, FISINT),
    MASINT, OSINT, TECHINT y CI.
- **Uso en `s1`:** `s1m1` 1.1, 1.2, 1.4, 1.6; `s1m3` 3.1–3.2; `s1m4` 4.1–4.5; `s1m5` 5.1–5.4.

### [F3] Robert M. Lee, *The Sliding Scale of Cyber Security*

- **Referencia:** Robert M. Lee, *The Sliding Scale of Cyber Security*, SANS Analyst Whitepaper, agosto de 2015
  (ficha de GIAC/SANS con fecha 1-9-2015: `https://www.sans.org/white-papers/36240/`; PDF público enlazado desde ahí).
  Resumen del mismo autor en New America, 2-9-2015:
  `https://www.newamerica.org/insights/the-sliding-scale-of-cyber-security/`.
- **Lectura:** texto completo del PDF. Es un *whitepaper* público y con derechos del autor (no se puede republicar):
  solo paráfrasis y citas muy cortas. No es material de FOR578.
- **Sostiene:**
  - Cinco categorías: Architecture, Passive Defense, Active Defense, Intelligence, Offense; es un continuo (parchear es
    Architecture, pero más cerca de Passive Defense que diseñar el sistema).
  - Invertir empezando por la izquierda y obtener retorno antes de dedicar recursos significativos a la derecha; las
    categorías no pesan lo mismo.
  - Definiciones: Architecture = planificar, establecer y mantener sistemas con la seguridad en mente; Passive Defense =
    sistemas añadidos a la arquitectura que dan protección o visibilidad sin interacción humana constante; Active Defense
    = analistas que vigilan, responden, aprenden y aplican su conocimiento a amenazas **internas a la red** (no es
    *hack-back*); Intelligence = recoger datos, explotarlos en información y producir una evaluación que cubre un hueco
    de conocimiento previamente identificado; Offense = contramedidas legales y acciones de contraataque fuera de los
    sistemas propios en legítima defensa; según el autor, las organizaciones civiles no pueden hoy hacerlo dentro del
    espíritu de la ley.
  - Intelligence es producto y proceso (cita la definición del DoD, JP 1-02); «tools do not create intelligence», solo
    los analistas.
  - Threat intelligence: conocimiento del adversario, sus acciones en tu entorno, capacidades y TTPs. Para aprovecharla
    hay que (1) saber qué adversarios son amenaza: los que tienen **opportunity, capability and intent** de hacerte daño;
    (2) poder usarla para actuar; (3) distinguir generar de consumir. **Generar es Intelligence; consumir es un papel de
    Active Defense.**
  - La inteligencia obtenida de los datos de IR propios está más cerca de Active Defense; una operación de inteligencia
    en la red del adversario está más cerca de Offense.
- **Uso en `s1`:** `s1m1` 1.2, 1.5, 1.7; `s1m2` 2.1, 2.3, 2.5; `s1m3` 3.4–3.6. **Corrige** dos frases actuales de `s1m3`
  («Intelligence — consumir y producir conocimiento»; Offense «terreno casi exclusivo de estados»).

### [F4] Richards J. Heuer Jr., *Psychology of Intelligence Analysis*

- **Referencia:** Richards J. Heuer Jr., *Psychology of Intelligence Analysis*, CIA Center for the Study of Intelligence,
  1999. `https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/`; PDF
  `https://www.cia.gov/resources/csi/static/Pyschology-of-Intelligence-Analysis.pdf` (así, con la errata).
- **Lectura:** texto completo (PDF); en esta tarea se leyeron la introducción (de Jack Davis, sobre Kent) y el capítulo 5.
  El resto (cap. 8 ACH, caps. 9–13 sesgos) lo leerá Task 6 (`s4`).
- **Sostiene:**
  - Capítulos: 1 Thinking about Thinking … 5 Do You Really Need More Information?; 8 Analysis of Competing Hypotheses
    (con un esquema de 8 pasos); 9–13 sesgos; 14 Improving Intelligence Analysis.
  - Cap. 5: una vez que un analista experto tiene la información mínima, más información no suele mejorar la exactitud
    de sus estimaciones, pero sí aumenta su confianza, hasta el exceso.
  - Introducción (Davis) sobre Sherman Kent: OSS, *Strategic Intelligence for American World Power*, presidente del
    Board of National Estimates (1950–1967); luchó contra los términos estimativos imprecisos; el «analytic pyramid».
- **Uso en `s1`:** `s1m1` 1.4 (Kent; exceso de confianza como motivo para separar probabilidad y confianza). Núcleo en `s4`.

### [F5] Sherman Kent, *Words of Estimative Probability*

- **Referencia:** Sherman Kent, «Words of Estimative Probability», CIA Center for the Study of Intelligence; el PDF
  lleva el sello «Approved for release, CIA Historical Review Program, 22 Sept 93». La revista donde salió por primera
  vez no figura en el PDF: no citarla sin otra fuente. `https://www.cia.gov/resources/csi/static/Words-of-Estimative-Probability.pdf`.
- **Lectura:** texto completo (PDF). El PDF no muestra el año de publicación original: no darlo en la lección.
- **Sostiene:**
  - Tres tipos de afirmación en un informe: hecho prácticamente indiscutible; juicio sobre algo cognoscible pero no
    conocido con precisión; estimación sobre algo literalmente incognoscible todavía (ejemplo del aeródromo y su pista).
  - NIE 29-51 (marzo de 1951), «serious possibility» de un ataque a Yugoslavia: el lector de Planificación del
    Departamento de Estado lo entendió como probabilidad mucho menor; Kent pensaba en unas 65 a 35; los miembros del
    Board iban de 20/80 a 80/20.
  - Tabla de Kent: certeza 100 %; *almost certain* 93 % ± ~6; *probable* 75 % ± ~12; *chances about even* 50 % ± ~10;
    *probably not* 30 % ± ~10; *almost certainly not* 7 % ± ~5; imposibilidad 0 %.
- **Uso en `s1`:** `s1m1` 1.3–1.4 (sustituye la «paráfrasis de la escuela de Sherman Kent», que no tiene fuente).

### [F6] FIRST, *Traffic Light Protocol (TLP) 2.0* — y [F6b] nota de prensa

- **Referencias:** FIRST, «Traffic Light Protocol (TLP)», `https://www.first.org/tlp/`; FIRST, nota de prensa de
  5-8-2022, `https://www.first.org/newsroom/releases/20220805`.
- **Lectura:** resumen de la herramienta + frases verificadas con `curl`. **No accesibles:** el PDF
  `https://www.first.org/tlp/docs/v2/tlp-2.0.pdf` y `https://www.first.org/tlp/faq/` devolvieron 404; no se cita nada de
  ellos.
- **Sostiene (verificadas literalmente):** «not a formal classification scheme»; TLP:RED «For the eyes and ears of
  individual recipients only, no further disclosure»; TLP:GREEN se comparte con pares y socios de la comunidad, no por
  canales públicos; TLP:CLEAR sin límite de difusión; [F6b] «TLP:WHITE has become TLP:CLEAR» y se añadió
  TLP:AMBER+STRICT (solo la organización del receptor).
- **Sostiene (resumen, parafrasear):** AMBER = organización y sus clientes con necesidad de saber; si no se define la
  comunidad para GREEN, se entiende la comunidad de ciberseguridad/defensa; etiquetar en cabecera y pie de cada página y,
  en correos, antes de la información (idealmente en el asunto); TLP 2.0 es la versión vigente desde agosto de 2022.
- **Uso en `s1`:** solo `s1m4` 4.4 (nombrar TLP como regla de quién recibe y remitir a `s3m4`). Núcleo en `s3m4`/`s5m3`.

### [F7] Faint y Harris, *F3EAD: Ops/Intel Fusion «Feeds» the SOF Targeting Process*

- **Referencia:** Charles Faint y Michael Harris, *Small Wars Journal*, 31-1-2012.
  `https://archive.smallwarsjournal.com/node/12209` (la URL original en smallwarsjournal.com da 404).
- **Lectura:** resumen de la herramienta + frases verificadas con `curl`.
- **Sostiene:** las seis fases y su sentido (Find fija un punto de partida para la colección; Fix fija el objetivo en
  espacio y tiempo; Finish es la acción, cinética o no; Exploit procesa lo capturado; Analyze lo convierte en
  inteligencia que guía operaciones; Disseminate rompe compartimentos); **verificadas:** el esfuerzo principal es la
  parte de inteligencia, «exploit-analyze-disseminate», y con el *finish* ese esfuerzo «is just beginning»; la fase
  Exploit «is the most critical single step in the process» porque lleva a encontrar, fijar y acabar el siguiente
  objetivo y perpetúa el ciclo (verificada).
- **Uso en `s1`:** `s1m4` 4.6.

### [F8] Hutchins, Cloppert y Amin, *Intelligence-Driven Computer Network Defense…*

- **Referencia:** Eric M. Hutchins, Michael J. Cloppert, Rohan M. Amin, *Intelligence-Driven Computer Network Defense
  Informed by Analysis of Adversary Campaigns and Intrusion Kill Chains*, Lockheed Martin (2011).
  `https://www.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/LM-White-Paper-Intel-Driven-Defense.pdf`.
- **Lectura:** texto completo (PDF). El PDF no muestra el año ni la conferencia: dar «2011» solo como fecha
  comúnmente citada o comprobarlo en Task 7.
- **Sostiene:**
  - Las herramientas convencionales (IDS, antivirus) se centran en el componente *vulnerability* del riesgo; la defensa
    guiada por inteligencia mitiga también el componente *threat*.
  - El adversario debe completar cada fase; una sola mitigación rompe la cadena; la repetición del adversario es un
    pasivo; el atacante no tiene una ventaja inherente.
  - Indicador = información que describe objetivamente una intrusión; tipos **atomic** (IP, correo, identificador de
    vulnerabilidad), **computed** (hash, expresión regular), **behavioral** (combinación con lógica); ciclo revealed →
    matured → utilized.
  - Matriz de cursos de acción (detect, deny, disrupt, degrade, deceive, destroy) y análisis de campañas con indicadores
    clave (para `s2`).
- **Uso en `s1`:** `s1m2` 2.4, 2.6; `s1m6` 6.1.

### [F9] DHS Risk Lexicon, edición de 2010

- **Referencia:** U.S. Department of Homeland Security, *DHS Risk Lexicon*, 2010 Edition.
  `https://www.cisa.gov/sites/default/files/publications/dhs-risk-lexicon-2010_0.pdf`.
- **Lectura:** texto completo (PDF).
- **Sostiene:** *Risk*: potencial de un resultado no deseado según su probabilidad y sus consecuencias; definición
  extendida como función de amenazas, vulnerabilidades y consecuencias; el riesgo se da en los niveles estratégico,
  operacional y táctico. *Adversary* puede tener la intención sin la capacidad; *threat* tiene ambas. Para calcular
  riesgo, la amenaza intencional se estima como probabilidad de un ataque (intención y capacidad).
- **Uso en `s1`:** `s1m2` 2.1, 2.4.

### [F10] INSA, *Operational Levels of Cyber Intelligence*

- **Referencia:** Intelligence and National Security Alliance, Cyber Intelligence Task Force, *Operational Levels of
  Cyber Intelligence*, septiembre de 2013. Copia en nist.gov:
  `https://www.nist.gov/document/20131213charlesalsupinsapart3pdf`.
- **Lectura:** texto completo (PDF).
- **Sostiene:** los tres niveles adaptados al ciberespacio a partir de las definiciones de JP 1-02; nivel estratégico
  (objetivos de la organización; qué tenemos que otros quieren y cuánto vale); operacional (donde se planifican las
  campañas; ejemplos: tendencia de la dirección técnica de las capacidades del adversario, indicios de que ha elegido una
  vía para atacarte); táctico (donde ocurren las acciones en la red; reactivo); los niveles se solapan y hay que
  sincronizarlos.
- **Uso en `s1`:** `s1m3` 3.1–3.3.

### [F11] RFC 3954, *Cisco Systems NetFlow Services Export Version 9*

- **Referencia:** B. Claise (ed.), RFC 3954, octubre de 2004, **Informational** (no es estándar).
  `https://www.rfc-editor.org/rfc/rfc3954`.
- **Lectura:** resumen + definición verificada con `curl` sobre el `.txt`.
- **Sostiene:** «A flow is defined as a unidirectional sequence of packets with some common properties that pass through
  a network device» (verificada); los campos son de cabecera, resultados de búsqueda y propiedades del paquete (longitud,
  contadores, tiempos); no hay campo de contenido.
- **Uso en `s1`:** `s1m6` 6.3.

### [F12] RFC 7011, *IPFIX Protocol Specification*

- **Referencia:** RFC 7011, septiembre de 2013, Standards Track, STD 77; obsoleta RFC 5101.
  `https://www.rfc-editor.org/rfc/rfc7011`.
- **Lectura:** resumen (primera mitad) + definición verificada con `curl`.
- **Sostiene:** Flow = «a set of packets or frames passing an Observation Point in the network during a certain time
  interval» (verificada) con propiedades comunes (Flow Keys); Exporter, Collector, Observation Point; el número de
  versión de IPFIX es uno más que el de NetFlow v9. **No** dice literalmente que IPFIX «se basa» en NetFlow v9: no
  afirmarlo con esa fuente. Los Information Elements no están en el RFC: remite al registro de IANA (ver [F23]), así
  que «IPFIX nunca lleva contenido» **no** se puede afirmar con esta fuente.
- **Uso en `s1`:** `s1m6` 6.3.

### [F13] Documentación de Zeek

- **Referencias:** `https://docs.zeek.org/en/master/about/what.html`; `…/about/history.html`; `…/logs/index.html`;
  `…/logs/conn.html`; `…/logs/dns.html` (rama *master*).
- **Lectura:** resumen + frases verificadas con `curl`.
- **Sostiene:** «passive, open-source network traffic analyzer» y «cannot directly block, drop, or modify network
  traffic» (verificadas); escribe logs TSV o JSON (verificada); no es un IDS de firmas clásico (para eso remite a
  Snort o Suricata; resumen); logs `conn`, `dns`, `http`, `ssl`, `files`, `x509`, `notice`, `weird` y otros; el `uid` son
  «unique identifiers assigned by Zeek that we will use to track related activity in other transaction logs»
  (verificada); campos de `conn.log` (ts, uid, id.orig_h/resp_h, id.resp_p, proto, service, duration, orig/resp_bytes,
  conn_state, history) y de `dns.log` (query, qtype_name, rcode_name, answers, TTLs, uid). Historia (página `…/about/history.html`, verificada
  literalmente con `curl`): Vern Paxson diseñó la primera versión en 1995 en el Lawrence Berkeley National Laboratory;
  «In the fall of 2018, the project leadership team decided to change the name of the software from Bro to Zeek»; la
  versión 3.0, de otoño de 2019, fue la primera con el nombre Zeek.
- **Uso en `s1`:** `s1m6` 6.4–6.5.

### [F14] Microsoft Sysinternals, *Sysmon*

- **Referencia:** Mark Russinovich y Thomas Garnier, «Sysmon», Microsoft Learn, página publicada el 2026-09-10.
  `https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon`.
- **Lectura:** texto completo de la página.
- **Sostiene:** servicio y driver de Windows que registra actividad en el registro de eventos
  (`Applications and Services Logs/Microsoft/Windows/Sysmon/Operational`), con marcas de tiempo en UTC; no analiza los
  eventos ni se oculta; evento 1 con línea de comandos completa del proceso y del padre y hash (SHA1 por defecto; MD5,
  SHA256, IMPHASH); `ProcessGuid` para correlacionar aunque Windows reutilice PIDs; evento 3 (conexión de red, ligada al
  proceso; **desactivado por defecto**); 11 FileCreate; 12–14 registro; 22 consulta DNS por proceso (desde Windows 8.1);
  lista completa de ids 1–29 y 255; filtrado por configuración. Requisitos actuales: Windows 11 / Server 2019 o
  posteriores.
- **Uso en `s1`:** `s1m6` 6.4, 6.7.

### [F15] Microsoft, evento 4688 «A new process has been created»

- **Referencia:** Microsoft Learn (versión archivada de Windows 10), `https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688`.
- **Lectura:** texto completo de la página.
- **Sostiene:** se genera en cada creación de proceso (subcategoría *Audit Process Creation*); el campo *Process Command
  Line* existe desde la versión 1 (Windows 8.1 / Server 2012 R2) y **está vacío por defecto** salvo que se active la
  política «Include command line in process creation events»; *Creator Process Name* desde la versión 2 (Windows 10).
- **Uso en `s1`:** `s1m6` 6.7.

### [F16] NIST SP 800-92, *Guide to Computer Security Log Management*

- **Referencia:** K. Kent y M. Souppaya, NIST SP 800-92, septiembre de 2006.
  `https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf`.
- **Lectura:** texto completo (PDF). **Límite:** es de 2006 (hay un borrador de revisión de 2023 no consultado);
  enseñar sus conceptos, no su panorama de productos.
- **Sostiene:** un log es un registro de los eventos de los sistemas y redes de una organización, compuesto por
  entradas; fuentes de seguridad (antimalware, IDS/IPS, VPN, **proxies web**, que suelen registrar todas las URL,
  gestión de vulnerabilidades, servidores de autenticación); problemas: marcas de tiempo incoherentes por relojes
  distintos (ejemplo: A parece 45 s antes que B cuando ocurrió 2 min después), formatos distintos; sincronizar relojes;
  SIEM: servidores de logs que analizan y bases de datos que los guardan; recogida con agente o sin agente; filtrado,
  agregación y normalización.
- **Uso en `s1`:** `s1m6` 6.2, 6.4, 6.6.

### [F17] NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*

- **Referencia:** K. Kent, S. Chevalier, T. Grance y H. Dang, NIST SP 800-86, agosto de 2006.
  `https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf`.
- **Lectura:** texto completo (PDF), partes citadas. **Límite:** de 2006; sus ejemplos de herramientas (Ethereal, Bro)
  están anticuados — Bro es hoy Zeek [F13].
- **Sostiene:** correlación entre fuentes (el IDS liga un evento a un host, los logs del host a una cuenta, el IDS de
  host a sus acciones); fuentes de tráfico: cortafuegos y routers registran fecha, IPs, protocolo y puertos, **no el
  contenido**; NAT registra la traducción; un proxy crea dos conexiones y, si todo el tráfico pasa por él, su log es muy
  valioso; sniffers y analizadores de protocolos (capturan paquetes completos); IDS de red y de host; datos volátiles
  (memoria, configuración y conexiones de red, procesos) que se pierden al apagar y suelen tener prioridad en la
  recogida.
- **Uso en `s1`:** `s1m6` 6.2–6.6, 6.8.

### [F18] Squid, formato de `access.log`

- **Referencia:** Squid wiki, «Features/LogFormat», `https://wiki.squid-cache.org/Features/LogFormat`.
- **Lectura:** página descargada con `curl`; lista de campos **verificada literalmente**.
- **Sostiene:** el formato nativo es «time elapsed remotehost code/status bytes method URL rfc931 peerstatus/peerhost
  type» (al menos 10 columnas separadas por espacios); `time` es una marca Unix en segundos UTC con resolución de
  milisegundos y es el momento en que Squid empezó a registrar la transacción, normalmente al final de su ciclo; Squid
  recomienda el formato nativo porque guarda más información que el formato común (duración, servidor siguiente, tipo
  de contenido).
- **Uso en `s1`:** `s1m6` 6.4, como ejemplo de qué campos tiene un log de proxy.

### [F19] IBM, «What is endpoint detection and response (EDR)?» — fuente secundaria

- **Referencia:** IBM Think, `https://www.ibm.com/think/topics/edr` (publicada el 2024-12-17, modificada el
  2025-11-17, según los metadatos de la página).
- **Lectura:** página descargada con `curl`; frases **verificadas literalmente**. **Fuente de fabricante**: citarla como
  tal y sin nombrar productos. Antes se usó la página de Cisco sobre EDR, pero `curl` recibe «Access Denied» y solo se
  tenía el resumen de la herramienta: **retirada**. No se encontró una definición de EDR en el glosario de NIST (la
  entrada de CSRC solo remite a SP 1800-24C y SP 800-66r2, sin texto).
- **Sostiene:** EDR es software que protege usuarios, endpoints y activos frente a amenazas que pasan el antivirus y
  otras herramientas tradicionales; «EDR collects data continuously from all endpoints on the network» (equipos,
  servidores, móviles, IoT…), en concreto datos de procesos, cambios de configuración, conexiones de red, descargas o
  transferencias y comportamiento de usuario o equipo; busca indicadores de compromiso y de ataque.
- **Uso en `s1`:** `s1m6` 6.7 (definición genérica). Las afirmaciones de marketing de la página (IA, tiempo real) no se
  enseñan.

### [F20] MITRE ATT&CK, *Data Sources*

- **Referencia:** `https://attack.mitre.org/datasources/` (pie: ATT&CK content v20.1).
- **Lectura:** página descargada con `curl`; frases **verificadas literalmente**.
- **Sostiene:** las data sources son «subjects/topics of information that can be collected by sensors/logs»; los data
  components, «specific properties/values of a data source relevant to detecting a given ATT&CK technique or
  sub-technique»; las data sources fueron «deprecated in the ATT&CK v18 release in October 2025».
- **Uso en `s1`:** solo como aviso: `s1m6` no enseña las data sources de ATT&CK como modelo vigente. Task 7 (`s2m5`) debe
  revisar el modelo nuevo (detection strategies, analytics).

### [F21] GIAC, GCTI — solo lista de temas

- `https://www.giac.org/certifications/cyber-threat-intelligence-gcti/`. Página descargada con `curl`; **verificado
  literalmente**: «1 proctored exam 82 questions 3 hours Minimum passing score of 71%», los nombres de los nueve
  objetivos y, por ejemplo, la descripción de Intelligence Fundamentals («network indicators, log repositories, and
  forensics tools») y de Collecting and Storing Data Sets («threat feeds, domains, TLS certificates, and internal
  sources»). En el mapa las descripciones van parafraseadas. El dato «versión del 26-12-2017 o posterior» venía solo del
  resumen: no se usa. La página no dice si el examen es a libro abierto: esa parte del diseño no sale de aquí.

### [F22] SANS, FOR578 — solo lista de temas

- `https://www.sans.org/cyber-security-courses/cyber-threat-intelligence/`. Página descargada con `curl`; se comprobó
  literalmente que aparecen los títulos de tema «Human-Operated Ransomware», «Storing and Structuring Data», «Different
  Styles of Analysis» y «Clustering Intrusions…». Solo esos títulos se usaron, para detectar temas sin lección. **No** se
  ha usado ni se usará ningún texto de la página.

### [F23] IANA, registro de *IP Flow Information Export (IPFIX) Entities* — Information Elements

- **Referencia:** `https://www.iana.org/assignments/ipfix/ipfix.xhtml` (registro al que remite RFC 7011 §11).
  Consultado el **2026-11-30** (revisión de exactitud de Task 5, texto descargado y leído).
- **Sostiene:** IPFIX tiene Information Elements que pueden llevar contenido: `ipPayloadPacketSection` (IE **314**, «a
  series of n octets from the IP payload»), `dataLinkFrameSection` (IE 315) y `httpRequestHost` / `httpRequestTarget`
  (IE **460** / **461**). Son opcionales; lo habitual es exportar cabeceras y contadores.
- **Uso en `s1`:** `s1m6` 6.3 (los flujos «normalmente» no llevan contenido; elementos opcionales poco usados), glosario
  IPFIX y NetFlow, tarjeta `fc138`, explicación de `s1m6q6`, `gb-s1-003`.

### [F24] RFC 9110, *HTTP Semantics*, §9.3.6 CONNECT

- **Referencia:** R. Fielding, M. Nottingham y J. Reschke (eds.), RFC 9110, junio de 2022, Internet Standard (STD 97).
  `https://www.rfc-editor.org/rfc/rfc9110#section-9.3.6`. Consultado el **2026-11-30** (revisión de exactitud de Task 5,
  frases comprobadas en el texto).
- **Sostiene:** «CONNECT uses a special form of request target… consisting of only the host and port number of the
  tunnel destination» y, tras la respuesta 2xx, el proxy pasa a un «blind forwarding of data». Es decir: un proxy que no
  descifra TLS solo ve `CONNECT host:443`, no la ruta ni la consulta.
- **Uso en `s1`:** `s1m6` 6.4 (aviso «Ojo con HTTPS» y tabla de fuentes), glosario «Web proxy log», `gb-s1-010`.

## Afirmaciones de `s1` que hoy **no** tienen fuente

No se enseñan como hecho mientras no se añada una fuente aquí:

- Artefactos forenses concretos de Windows (Prefetch, Amcache, ShimCache, claves del registro como fuente forense).
- Huellas TLS (JA3, JA4, JARM) — irán con fuente en `s3m6`.
- Cualquier producto concreto de SIEM o EDR.
- El año y la conferencia del paper de Hutchins et al. (el PDF no los trae).
- La fecha de publicación original de *Words of Estimative Probability*.
- La frase «Intelligence analysis is the business of making careful judgments…» del bloque `quote` actual de `s1m1`:
  no tiene fuente; se retira.

## Secciones pendientes

- `s4` (Task 6): Heuer caps. 8–13; ICD 203; *A Tradecraft Primer* (CIA, 2009); MITRE ATT&CK Groups; informes de
  atribución citados por su autor.
- `s2` (Task 7): Hutchins et al. [F8]; Caltagirone, Pendergast y Betz (2013); MITRE ATT&CK (modelo posterior a la v18);
  Bianco, *Pyramid of Pain*.
- `s5` (Task 8): ICD 203 [F1] e ICD 208; FIRST TLP [F6]; STIX 2.1; especificación de Sigma; informes públicos de los
  casos de `s5m4`.
- `s3` (Task 9): OASIS STIX/TAXII 2.1; documentación de MISP y Maltego; RFC 6962/9162 (CT); RDAP RFC 9082/9083;
  documentación de YARA; fuentes de escaneo de Internet para `s3m6`.
