# Plan de contenidos: vídeos explicativos y prácticos (IntelForge Academy)

## Contexto

Hoy el curso tiene 2 vídeos, ambos en Security+ D4:
- **SIEM** (sp4m6): 5:25, Remotion 1080p, voz neural, subtítulos karaoke, exam cards y think prompts. Es el patrón de calidad.
- **EDR** (sp4m7): 1:45, tubería antigua a 720p con voz de Windows. Solo cubre EDR, y la lección entera (4.5) se queda sin vídeo.

GCTI no tiene ningún vídeo.

La usuaria pide identificar qué lecciones ganan más con un vídeo **explicativo + práctico** y un plan detallado.

**Decisiones fijadas con la usuaria:**
- Alcance: ambas pistas.
- Tanda 1: 4 vídeos con brief completo.
- EDR: **rehacer**.
- Formato **mixto**: vídeos principales más cápsulas prácticas.

Resultado esperado: un ranking razonado de todo el curso, tres tandas priorizadas, los guiones-escaleta de la tanda 1 listos para producir, y los prerrequisitos técnicos y de canon que bloquean la producción.

---

## 1. Formatos

| | **Principal** | **Cápsula práctica** | **Principal YouTube (`principal-yt`)** | **Cápsula YouTube (`capsula-yt`)** | **Caso (`caso-yt`)** | **Caso principal (`caso-principal-yt`)** |
|---|---|---|---|---|---|---|
| Suma de `targetSec` de las escenas | 270–300 s | 130–165 s | más que Principal: menos conceptos, mejor contados (lo acota la duración renderizada) | más que Cápsula, ídem | lo acota la duración renderizada | ídem |
| Duración renderizada (`minTotalSec`–`maxTotalSec` de `scripts/lib/profiles.mjs`) | ≈ +20 s por márgenes de la tubería (entradas, colas y transiciones de escena, cierre): 290–320 s. En el SIEM, 305 s de escenas dieron 325 s | ≈ +15–20 s: 150–190 s | **380–600 s** (hasta 10 min desde V5, 2026-09-30: es un techo, no un objetivo) | **190–260 s** | **240–330 s** (cada pregunta ocupa unos 25–35 s: leerla, dejar tiempo y resolverla; por eso dura más que `capsula-yt`) | **420–600 s** |
| Estructura | 5 capítulos, 10–12 escenas | 3 capítulos, 5–6 escenas | 5 capítulos (sin cambios) | 3 capítulos (sin cambios) | 3 capítulos | 5 capítulos |
| Exam cards (≤58 car., máx. 1 por escena, ninguna en la última) | 8–11 | 4–6 | **5–8** (4–6 conceptos clave) | **3–5** (2–3 conceptos clave) | **3–5** (2–3 conceptos clave) | **5–8** (4–6 conceptos clave) |
| Think prompts (≤48 car.) | 2 | 1 | 2 (sin cambios) | 1 (sin cambios) | **0** (la pregunta de examen ocupa su hueco) | **0** |
| Mensajes interceptados del adversario (§4) | — (perfil sin ellos) | — (perfil sin ellos) | **2–4, máx. 1 por capítulo** | **1–2** | **0–1** | **0–2** |
| Preguntas de examen en pantalla (`question`, ≤1 por escena, ninguna en la última) | — | — | — | — | **3** | **4–5** |
| Demo práctica | 1–3 escenas de consola/log/diagrama | ≥50 % del vídeo | igual que Principal | igual que Cápsula | no aplica: el vídeo cuenta un caso (spec §4.1) | ídem |
| crf | 23 (el SIEM dio 31 MB; subir a ~26 en el perfil y comprobarlo con `render --draft`) | 27 | **18** (YouTube vuelve a codificar; sube más calidad) | **18** | **18** | **18** |
| Tamaño MP4 / dónde vive | ≤25 MB, en `public/videos/` (se commitea) | ≤12 MB, en `public/videos/` (se commitea) | **sin objetivo de tamaño: se sube a YouTube.** El MP4 va a `video/<slug>/out/`, que está **ignorado por git — nunca se commitea** | igual que Principal YouTube | igual que Principal YouTube | igual que Principal YouTube |
| Cuándo usarlo | Concepto con flujo o espacio que exige explicar el *porqué* | Una destreza concreta y repetible (procedimiento, lectura de salida) | igual que Principal, para un vídeo nuevo que se publica en el canal de YouTube | igual que Cápsula, ídem | Security+: la mayoría de las lecciones (spec §4.2) | Security+: sp2m3, sp2m6, sp5m7 y sp6m1 |

**Regla de redacción con preguntas de examen (ficha V28):** en una escena con `question`, `wordBudget` = (`s` − segundos de
cuenta atrás − 3) × 2,7, porque las opciones se leen en silencio: la cuenta atrás (5 s por defecto) y unos 3 s de
revelación no llevan voz. Detalles del campo `question` en `video/engine/README.md`, «Pregunta de examen».

Estilo común, heredado del SIEM:
- 1920×1080 a 30 fps, sin flechas ni emoji en la narración.
- Subtítulos de 2×42 caracteres.
- Datos ficticios con el sello «Simulación educativa · datos ficticios».
- Descargo por pista: «no afiliado a CompTIA» en Security+, «no afiliado a SANS/GIAC» en GCTI.

### Narración hablada (vídeos nuevos)

Estas reglas rigen los vídeos nuevos (V4 y siguientes) y son **la única copia**: el README del motor y los
diseños remiten aquí. Sustituyen a la «narración con chispa» del 2026-09-26, con la que se escribieron V1
(capas-halden) y V3 (diamond-e7); esos vídeos, como los tres anteriores, no se rehacen. Diseño y motivos:
`docs/superpowers/specs/2026-09-28-spoken-narration-design.md`.

El objetivo: que suene a una persona que te lo explica, no a un texto leído. La narradora es una sola voz, en
segunda persona, y el guion es lo que dice (la transcripción y los subtítulos salen de él).

#### Reglas

1. **Habla, no acotes.** Cada frase tiene a alguien haciendo algo. «Sala de control del muelle 3.» pasa a
   «Estamos en el muelle tres.»
2. **Conectores hablados, no dos puntos.** «porque», «o sea», «así que», «pues», «fíjate», «es que». Como mucho
   un «:» por segmento, y en no más de un tercio de los segmentos.
3. **Primero la idea, luego el nombre.** Se explica con palabras llanas y después se nombra («…si no es el
   mismo, suspenso. Eso es la alineación.»). Ningún término se usa en la historia antes de explicarlo.
4. **Repite lo importante.** Cada concepto clave se dice dos veces, con palabras distintas. Cada capítulo
   anuncia lo que viene y cierra con un «o sea, que…».
5. **Lo que se lee no se deletrea.** Dominios, equipos, IP, hashes, correos y nombres de fichero van en
   pantalla; la voz dice qué son («el dominio del atacante», «una estación de administración»). Como mucho una
   excepción por vídeo, si el nombre es la pista central, justificada en `out/script-notes.md`.
6. **Una analogía por concepto, y se mantiene.** Una imagen cotidiana por concepto clave, que vuelve cuando el
   concepto vuelve. Nada de amontonar imágenes nuevas.
7. **Preguntas de verdad, sin cuota.** Las que se haría quien lo ve, con formas distintas. Nunca la fórmula
   «¿Y X? Pues Y» encadenada.
8. **Frases cortas, unidas como se habla.** Una idea nueva por frase (unas 20 palabras como mucho; nada de
   enumeraciones con punto y coma: una lista de más de tres elementos va a la pantalla), pero con sus
   conectores: una frase corta no tiene que sonar a telegrama.
9. **Humor en el marco, nunca en el dato.** Ironía, guiños y remates van en las frases que presentan o comentan;
   la que transmite el dato va limpia. El texto de las tarjetas de examen no se adorna.
10. **Ritmo vivo.** `pauseAfterMs` normal 250–400 ms; tras un remate o una revelación, 500–700 ms. Emociones
    `<…>` variadas (ElevenLabs las entiende y Chatterbox las traduce a un registro), sin repetir la misma en dos
    segmentos seguidos.
11. **La historia manda.** Halden / GLASS HARBOR en Security+ y VELVET CICADA en GCTI. El adversario provoca y
    la narradora responde (§4).
12. **La prueba del café.** ¿Se lo dirías así a una amiga tomando algo? Si no, se reescribe.

#### Menos conceptos, mejor contados

- Un principal explica **4–6 conceptos clave**; una cápsula, **2–3**. Cada uno recibe explicación llana, nombre,
  su analogía, su momento en la historia y como mucho dos tarjetas de examen.
- Lo que no cabe se queda en el texto de la lección de la app; `out/script-notes.md` dice qué se quedó fuera y
  dónde está. Si una lección tiene demasiado, se parte en dos vídeos.
- **Nunca se rellena** para llegar a la duración mínima del perfil: si el guion queda corto, se baja el mínimo.
- `wordBudget` de cada escena = `targetSec` × **2,7** palabras/s en los perfiles `-yt` (los antiguos, 2,4).

#### Ejemplo (capas-halden s02, aprobado por Lidia)

Antes:

> Sala de control del muelle 3. Lucía, de Operaciones, recibe por correo los turnos de atraque. Remite
> haldenport.example: de casa. ¿Seguro que es de casa? Abres las cabeceras: la etiqueta de envío que casi nadie
> mira. SPF da el aprobado. DKIM, también. Pero lo que validan es hdn-mailer.example, el dominio del atacante.
> […] Falló la alineación. DMARC compara el From que ve Lucía, haldenport.example, con el dominio validado. No
> coinciden: suspenso.

Después (mismos cues, misma pausa para pensar, misma tarjeta de examen):

> Estamos en el muelle tres. A Lucía, de Operaciones, le llega un correo con los turnos de atraque. Y viene de
> casa, del dominio del puerto.
> Bueno, eso parece. Pero antes de fiarte, mira las cabeceras. Son como la etiqueta de envío de un paquete, y
> casi nadie las mira.
> Hay dos comprobaciones en verde. SPF dice que el servidor tenía permiso para enviarlo. Y DKIM, que la firma es
> buena.
> Todo en orden, ¿no? Pues mira de quién es ese permiso. Y esa firma. Del dominio del atacante, no del puerto.
> Lo que falla es que no cuadran. DMARC compara el remitente que ve Lucía con el dominio que han comprobado SPF y
> DKIM. Si no es el mismo, suspenso.
> Eso es la alineación. O sea, que el correo trae dos aprobados y un suspenso… y aun así está en su bandeja.
> ¿Cómo ha entrado?

#### Revisores y validador

- **Dos revisores**, subagentes de solo lectura, en paralelo y antes de grabar o sintetizar la voz:
  - **exactitud**, contra la lección y el objetivo oficial; comprueba también que ninguna analogía ni chiste
    falsee el concepto (una analogía que simplifica en exceso se corrige o se quita);
  - **naturalidad**, contra las doce reglas y el presupuesto de conceptos de arriba; devuelve los segmentos que
    hay que reescribir, con una propuesta para cada uno.
- **Validador del motor** (`analyzeNarration`). El aviso de frase de más de 22 palabras vale para todos los
  perfiles. Los perfiles `-yt` (`chispa: true`) avisan además, **solo como avisos**:
  - dos segmentos seguidos con la misma etiqueta de emoción, y `;` en el texto hablado;
  - más de un «:» usado como conector en un segmento, o «:» en más de un tercio de los segmentos;
  - un dominio, IP, equipo, hash, correo o nombre de fichero leído en voz alta;
  - más de 3 preguntas que empiezan con la misma palabra («¿Y …?»).

  El primer guion con estas reglas debe pasar `build-timeline --estimate` sin ninguno de estos avisos.

#### Grabación propia: ritmo

- `narration.json` → `"recording": { "tempo": 1.08, "maxPauseMs": 250 }`: `import-recording.mjs` acorta a
  250 ms las pausas dentro de cada frase y acelera los clips un 8 % sin cambiar el tono. **Provisional** hasta
  que Lidia elija en la audición de ritmo (escena s02 de capas-halden a 1×, pausas cortas, 1,08× y 1,15×).
- Al grabar: a ritmo de conversación, sin la pausa de lectura entre frases (el corte ya deja aire).
- Si una oración sale mal, basta con repetir **esa oración**: el importador se queda con la última toma de
  cada oración y las empalma (y con la última toma de la frase entera, si se repite completa).

#### Claridad y ritmo (revisión del 2026-09-29)

Del análisis de V1, V3 y el borrador de V4 (`docs/reviews/2026-09-29-videos/analisis-y-prompt.md`): la estética
y los diagramas funcionan; lo que más ayuda es que quien lo ve sepa qué va a aprender, dónde mirar y cuándo pensar.

1. **La promesa, en los primeros 8–12 s.** El problema, qué sabrá hacer quien lo ve y el nombre del tema (el cue
   `title`; `build-timeline` avisa si llega después de los 12 s). Si el vídeo continúa otro, una frase resume lo
   imprescindible para que se entienda por separado.
2. **Tiempo de verdad para pensar.** Dos preguntas en un principal y una en una cápsula, cada una una decisión breve
   (mejor con dos opciones), con `think.holdMs` de 4000–5000 ms: 3–4 s con la tarjeta asentada. Después, la
   respuesta y su motivo.
3. **Primero el ejemplo, después la tarjeta.** `narration.json` → `"examTiming": "sentence-end"`: la tarjeta de
   examen espera a que termine la oración de su cue. Una regla por tarjeta, y nunca una tarjeta nueva mientras hay
   que leer un log o comparar dos valores.
4. **Dónde mirar.** Evidencia, interpretación y regla, por pasos y al compás de la voz. Se amplía la fila, el valor o
   la conexión que se explica y se atenúa el resto; 48–60 px para las etiquetas clave, comprobado a 480 px de ancho.
5. **El adversario trae un error concreto** que la explicación corrige; si solo repite la historia, sobra.
6. **Cierre: tres reglas prácticas y una sola acción siguiente** (una pregunta, un laboratorio o la lección
   siguiente).
7. **Volumen de los próximos episodios.** Equilibrar la voz antes de mezclar y comprobar el objetivo de
   −16 LUFS y el techo de −1,5 dBTP en el MP4 final según [Voz y lectura](../../../video/engine/README.md#voz-y-lectura).

#### Vocabulario de etiquetas de emoción

El guion usa etiquetas `<…>` que ElevenLabs entiende de forma nativa y que Chatterbox traduce a un registro
(`video/engine/scripts/lib/moods.mjs`), para que el guion sea el mismo con cualquiera de los dos motores:

| Registro | Etiquetas | `exaggeration` | `cfg_weight` |
|---|---|---|---|
| Sereno | `calm`, `serious`, `steady`, `grave`, `focused`, `firm`, `concerned`, `warning`, `ominous`, `tired`, `sighs` | 0.40 | 0.50 |
| Neutro | sin etiqueta, `clear`, `thoughtful` | 0.50 | 0.50 |
| Cálido | `curious`, `intrigued`, `confident`, `warm`, `warmly`, `satisfied`, `relieved`, `reassuring`, `casual`, `engaging` | 0.60 | 0.45 |
| Vivo | `enthusiastic`, `cheerful`, `mischievously`, `sarcastic`, `urgent`, `suspicious`, `emphatic`, `tense` | 0.75 | 0.35 |

Qué etiqueta decide: la primera dirección del segmento y, dentro de ella («serious, warning»), la primera
palabra que esté en la tabla. Si una etiqueta no está en la tabla, se aplica el registro neutro y se avisa.
Detalle de la síntesis en `video/engine/README.md` («Voz: Chatterbox»).

#### El mensaje interceptado

Un nuevo tipo de aviso en pantalla, sin voz: un mensaje del adversario de la sección de la lección aparece
como interceptado y se escribe letra a letra, y a continuación la narradora lo responde con la explicación.

- Se declara en un segmento de `narration.json` con `"intercept": { "text": "…", "holdMs": 3500 }`
  (`text` ≤ 70 caracteres, sin flechas/emoji/símbolos prohibidos; `holdMs` entre 2500 y 4500 ms — el silencio
  antes del audio del segmento, para dar tiempo a leer el mensaje).
- `video.json` necesita `"adversary": "SILENT PAGER"` (el adversario de la sección, en `src/data/secplus/sections.ts`
  o `src/data/course-gcti.ts`) en cuanto algún segmento use `intercept`; si no, `build-timeline.mjs` lo rechaza
  como error (`analyzeNarration` no lee `video.json`, así que esta comprobación concreta vive en
  `build-timeline.mjs`, donde ya se juntan los dos archivos).
- Límites que valida `analyzeNarration`: como mucho 1 mensaje por capítulo (error), ninguno en la escena final
  (error), y el recuento total fuera del rango del perfil (§1) es solo un aviso.
- No tiene voz ni entra en los subtítulos; sí entra en la transcripción, como
  `[Mensaje interceptado · SILENT PAGER] «…»`, porque es contenido.

#### Los nombres en pantalla

En los vídeos nuevos, el póster y la tarjeta final dicen **«Alertópolis»**, nunca «IntelForge Academy» (el
nombre antiguo, que conservan los tres vídeos ya publicados para no romper su regresión byte a byte). El
`profile` de `video.json` **no** lo decide: `LEGACY_APP_NAME`/`APP_NAME` de `scripts/lib/profiles.mjs` solo
llegan al aviso de marca de la transcripción y la descripción de YouTube (`trackNotice`), nunca al póster ni a
la tarjeta final. El póster (`src/Poster.tsx`) y la tarjeta final (la escena de cierre) de cada vídeo nuevo
escriben «ALERTÓPOLIS» ellos mismos, a mano — nunca se copian de `video/siem/` o `video/forense-adquisicion/`
sin cambiar el nombre. `video/engine/scripts/lib/brand-yt.test.mjs` vigila que ningún vídeo con perfil `-yt`
conserve «INTELFORGE ACADEMY» en su propio `src/`.

**El título de la escena no destripa su pregunta** (revisión de exactitud de V11, 2026-10-05). El título de cada
escena (`storyboard.json` → `title`) se ve arriba durante toda la escena, y la tarjeta de la pregunta para pensar no
lo tapa. Si la escena lleva pregunta, su título no puede dar la respuesta: V11 tuvo que cambiar «Contraseñas con sal»
por «Cómo se guarda una contraseña» y «Un color que nadie envía» por «Pinturas en la carretera».

## 2. Rúbrica de selección (igual para ambas pistas)

`Total = 2·D + 2·P + 2·E + N + G − L` (máximo 24)

- **D** Dinamismo (0–3): el concepto es una secuencia, un flujo, una transformación o una relación espacial.
- **P** Demo práctica simulable (0–3): hay consola, log, cabeceras o formulario que el vídeo puede «ejecutar».
- **E** Examen (0–3): peso del dominio y trampa típica en las preguntas.
- **N** Enganche narrativo (0–3): Halden / GLASS HARBOR o VELVET CICADA.
- **G** Hueco (0–3): lección delgada, sin diagrama o sin salida real.
- **L** Penalización (0–1): un lab `order`/`select`/`classify` ya ejercita la misma secuencia. En ese caso el vídeo debe aportar el *porqué* y la demo, no repetir el orden.

## 3. Ranking

| # | Lección | Tema | D | P | E | N | G | L | **Tot** | Formato | Tanda |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | s3m3 | Infraestructura: pDNS, WHOIS, certificados | 3 | 3 | 3 | 3 | 3 | 0 | **24** | Principal | 1 |
| 2 | sp4m7 | Capas de defensa (firewall, IDS/IPS, correo, EDR) — **rehacer** | 3 | 3 | 3 | 3 | 2 | 0 | **23** | Principal | 1 |
| 3 | sp4m11 | Adquisición forense y custodia | 3 | 3 | 3 | 2 | 1 | 0 | **21** | Cápsula | 1 |
| 4 | sp4m10 | Respuesta a incidentes | 3 | 2 | 3 | 3 | 2 | 1 | **20** | Principal | 2 |
| 5 | sp4m8 | IAM: SAML/OAuth/OIDC, MFA, PAM | 3 | 2 | 3 | 1 | 3 | 0 | **20** | Principal | 2 |
| 6 | s2m5 | ATT&CK + Pyramid of Pain | 2 | 3 | 3 | 3 | 1 | 0 | **20** | Cápsula | 2 |
| 7 | s2m3 | Diamond Model (lab2b ya ejercita la descomposición) | 3 | 2 | 3 | 3 | 1 | 1 | **19** | Principal | **1 (excepción)** |
| 8 | s4m3 | Técnicas estructuradas y ACH | 3 | 2 | 3 | 3 | 1 | 1 | **19** | Principal | 2 |
| 9 | s3m5 | IOCs, STIX/TAXII («¿ingiero este indicador?») | 2 | 3 | 3 | 2 | 1 | 0 | **19** | Cápsula | 2 |
| 10 | sp2m7 | Ataques de red y de contraseña en los logs | 2 | 3 | 3 | 2 | 1 | 0 | **19** | Cápsula | 2 |
| 11 | sp1m6 | Criptografía: quién usa qué clave, TLS híbrido | 3 | 2 | 3 | 1 | 1 | 0 | 18 | Principal | 3 |
| 12 | sp1m7 | PKI: cadena, CRL/OCSP (demo `openssl`) | 3 | 3 | 2 | 1 | 1 | 0 | 18 | Cápsula | 3 |
| 13 | sp3m5 | 802.1X, VPN, IPSec AH/ESP | 3 | 2 | 3 | 1 | 1 | 0 | 18 | Principal | 3 |
| 14 | s2m4 | Activity threads y agrupación | 3 | 2 | 2 | 3 | 1 | 0 | 18 | Principal | 3 |
| 15 | s2m1 | Cyber Kill Chain | 3 | 2 | 3 | 3 | 0 | 1 | 18 | Principal | 3 |
| 16 | s3m2 | Triaje de malware en sandbox | 2 | 3 | 2 | 3 | 1 | 0 | 18 | Cápsula | 3 |
| 17 | sp3m4 | Zonas, colocación, fail-open/closed | 2 | 1 | 3 | 2 | 3 | 0 | 17 | Principal | 3 |
| 18 | sp4m5 | Triaje CVSS por contexto | 1 | 3 | 3 | 2 | 1 | 1 | 16 | Cápsula | 4 |
| 19 | sp2m4 | SQLi y XSS en un login simulado | 2 | 3 | 2 | 1 | 1 | 0 | 16 | Cápsula | 4 |
| 20 | sp1m3 · sp4m2 · s4m5 · s2m2 | Zero Trust · WPA3 · atribución · CoA | — | — | — | — | — | — | 14 | Cápsula | 4 |
| 21 | sp5m3 · s5m3 · sp3m7 · sp5m4 | ALE · YARA/Sigma · DR · RTO/RPO | — | — | — | — | — | — | 12–13 | Cápsula | backlog |

**Cómo se eligió la tanda 1:**
- Entran los tres primeros del ranking.
- El cuarto, s2m3 (19 puntos), es una **excepción deliberada**: pasa por delante de los tres empatados a 20 (sp4m10, sp4m8, s2m5) por tres razones:
  - Es la precuela narrativa de V4: el evento E7 deja pivotes pendientes que V4 resuelve. Sin V3, V4 empieza en frío.
  - Equilibra las pistas: 2 vídeos de Security+ y 2 de GCTI.
  - s6m1 marca S2 como «corazón del examen».
- Esos tres de 20 abren la tanda 2, con sp4m10 en cabeza.

**Descartados:** sp1m1, sp2m1, sp5m1, sp5m2, sp5m6, sp6m1, s4m1, s4m2, s5m5, s6m1, s6m2 (más s1m1–s1m3 y s5m2). Son taxonomías o listas; las sirven mejor las tablas, las flashcards y los labs `classify`. s1m4 (ciclo de vida) queda fuera porque lab1a ya ejercita el orden y el tema no tiene demo.

---

## 4. Tanda 1: orden de producción

Las exam cards se listan en el orden de las escenas:
- V1: una por escena de s02 a s11.
- V2: de s01 a s05.
- V3: de s02 a s10.
- V4: de s02 a s07 y de s09 a s11.

1. **V1** sp4m7 rehecho. No tiene bloqueos de canon y es el segundo vídeo sobre esta tubería (el primero es el SIEM). Por eso la generalización de P2 va **antes de V1**.
2. **V2** sp4m11, cápsula. Valida el perfil corto.
3. **V3** s2m3 Diamond. Requiere antes la corrección de canon de GCTI (§6 P4).
4. **V4** s3m3 Pivoting. Continúa V3.

### V1 · sp4m7 · Principal · «Defensa en capas: del correo falso al equipo aislado»
- **Slug:** `capas-halden`.
- **Objetivo:** 4.5.
- **Duración:** escenas ~296 s; render ≈ 315 s.
- **Sustituye** al bloque EDR en `src/data/secplus/sp4-part4.ts:107-114`.
- **Inserción:** nueva posición justo antes del callout de examen (`:176`), después del check de DLP. El vídeo sintetiza toda la lección y la nota de examen la remata.
- **Qué añade:** hoy la lección es un catálogo de 5 párrafos. El vídeo sigue **un solo ataque capa por capa** y muestra qué control lo ve, cuál falla y por qué. Cubre lo que el EDR antiguo omitía:
  - orden de reglas e implicit deny;
  - IDS frente a IPS;
  - la cadena SPF, DKIM, DMARC;
  - DNS filtering;
  - FIM, DLP, NAC y UBA.
- **Canon Sec+:**
  - Lucía, de Operaciones, en la sala de control del muelle 3. Es la misma usuaria del vídeo EDR antiguo.
  - Tarde del 3-9-2026.
  - El portátil acaba aislado y encendido, y enlaza con la incautación de las 04:12 del 4-9 en sp4m11.
  - Una credencial de servicio robada antes del aislamiento queda como cabo suelto que conecta con el caso del SIEM (logon a las 01:52).
  - Dominio público propuesto: `haldenport.example`. Los typosquats ya existentes, `haldenp0rt.com` y `haldenp0rt-mail.com` (sp2), implican `haldenport` sin guion; el interno es `halden-port.local` (sp1m5). Dominio del atacante: `hdn-mailer.example`. Dominio de C2: `cdn-halden-sync.example`, registrado hace 2 días.
  - Estación de administración: `ADM-WS-02`.
  - **Comprobado:** la callout de sp4m6 (`sp4-part3.ts:448`) no da fecha ni nombre de estación, así que `ADM-WS-02` y el 3-9 no la contradicen. **Queda por verificar** el caso de sp4m10 antes de narrar.
  - Lucía solo existe hoy en el transcript del EDR que se retira; el texto de sp4m7 no la menciona. V1 añade una frase conectora a la lección, por ejemplo en el párrafo del endpoint (`:105`).

| Escena | Cap. | s | Qué se ve (visual y demo) | Qué se aprende · requiredCues |
|---|---|---|---|---|
| s01-hook «Un correo, siete controles» | I El ataque | 24 | Mapa de Halden; el correo entra y se iluminan las capas: correo, DNS, web, firewall, IDS/IPS, endpoint, datos | Un ataque atraviesa varios controles; cada uno responde una pregunta · `map, mail-in, layers, title` |
| s02-spoof «El correo que parecía de casa» | II El correo | 26 | **Demo:** bandeja de Lucía y panel de cabeceras `Authentication-Results: spf=pass smtp.mailfrom=hdn-mailer.example; dkim=pass d=hdn-mailer.example; dmarc=fail (p=NONE) header.from=haldenport.example` | Se pueden pasar SPF y DKIM con el dominio del atacante y mostrar el tuyo en el From · `inbox, headers, spf-pass, dkim-pass, dmarc-fail` |
| s03-dmarc «Tres mecanismos encadenados» | II | 30 | Cadena animada SPF (IP autorizada), DKIM (firma), DMARC (alineación, política, informes). **Demo:** `dig TXT _dmarc.haldenport.example` devuelve `v=DMARC1; p=none; rua=…` y la política se sube de none a quarantine y a reject | DMARC es el único que mira el From visible y dicta qué hacer; el gateway filtra contenido, no identidad · `spf, dkim, dmarc-align, policy, reports, reject` |
| s04-dns «DNS filtering» | III La red | 22 | Macro, PowerShell y resolución de `cdn-halden-sync.example` (dominio recién registrado): reputación y bloqueo antes de conectar. El malware recurre a una IP fija por 443 | DNS filtering corta antes de que exista la conexión; tiene límites · `open-doc, resolve, newly-registered, blocked, fallback-ip` |
| s05-rules «Orden de reglas e implicit deny» | III | 30 | **Demo:** tabla de reglas; el paquete baja de arriba abajo; la regla 3 `ALLOW any any tcp/443`, que sobró de una migración, gana antes que la regla 7, que lo habría bloqueado; al fondo, el implicit deny. Se corrige el orden y se añade un deny+log final | Gana la primera coincidencia; lo no permitido cae en el implicit deny; el deny explícito final sirve para tener log · `table, packet, first-match, shadowed, implicit, fix` · **think** |
| s06-ids «Detectó pero no bloqueó» | III | 24 | Sensor en un tap (copia del tráfico): la firma del beacon casa, salta la alerta y el paquete sigue. Contraste con un IPS en línea que lo descarta (riesgo de falso positivo). Firmas frente a anomalías | IDS fuera de línea frente a IPS en línea; lo nunca visto se detecta por tendencia o anomalía · `tap, sig-match, alert, passes, inline, anomaly` |
| s07-edr «El EDR ve el proceso» | IV El endpoint | 26 | **Demo:** consola EDR con el árbol `WINWORD.EXE`, `cmd.exe`, `powershell.exe -enc …` y la conexión 443; contexto de usuaria, hora, ruta y firma | Una alerta es sospecha, no prueba; el triaje pide contexto · `tree, child, encoded, conn, context` |
| s08-scope «Alcance: la flota y el XDR» | IV | 22 | Búsqueda del hash, el dominio y el patrón en los equipos incorporados: 2 aciertos más, uno de ellos `ADM-WS-02`. XDR une correo, DNS, firewall, IDS y endpoint en un único incidente | El alcance se determina antes de erradicar; XDR como correlación · `hunt, hits-2, adm-ws, xdr` |
| s09-isolate «Aislar sin apagar» | IV | 26 | Botón de aislamiento: solo queda el canal del EDR; memoria preservada; se registra motivo, hora y responsable | Aislar sin apagar: la RAM es evidencia · `isolate, edr-channel, ram, documented` |
| s10-data «Datos, dispositivos y personas» | V El resto del mapa | 26 | Cuatro viñetas: FIM (hash de referencia de configuración), DLP (contrato de practicaje hacia webmail personal), NAC (portátil de contratista en VLAN de cuarentena), UBA (descargas a las 03:00) | Cada pregunta tiene su capacidad · `fim, dlp, nac, uba` |
| s11-limits «Lo que no ven» | V | 20 | El EDR solo cubre equipos incorporados; DMARC no frena dominios parecidos (lookalikes); telnet, LDAP y SNMPv2c se sustituyen por su versión segura, no se restringen por IP | Límites y protocolos seguros · `unenrolled, lookalike, secure-proto` |
| s12-recap «Para el examen» | V | 20 | Frases del escenario asociadas a su capacidad, tarjeta final | Reflejos · `recap-map, recap-reflex, endcard` |

- **Exam cards** (objetivo 4.5), una por escena de s02 a s11:
  - «SPF y DKIM no bastan: DMARC exige alineación» (s02)
  - «DMARC p=none solo informa; p=reject bloquea» (s03)
  - «DNS filtering corta antes de conectar» (s04)
  - «Gana la primera regla; al final, implicit deny» (s05)
  - «IDS detecta sin bloquear; IPS va en línea» (s06)
  - «Malware a medida: comportamiento, no firmas» (s07)
  - «XDR une endpoint, correo, red e identidad» (s08)
  - «EDR aísla el equipo sin apagarlo» (s09)
  - «¿Quién cambió el archivo? FIM» (s10)
  - «Protocolo en claro: sustituir, no restringir» (s11)
- **Think prompts:**
  - «SPF y DKIM pasan. ¿Qué falló entonces?» (s02/s03)
  - «La regla 7 bloquea el C2. ¿Por qué pasó?» (s05)
- **Retirar con V1** (con confirmación):
  - `public/videos/edr-blue-team.*`
  - `public/videos/edr/voice/*.wav`: 4,3 MB que hoy se publican a los usuarios.
  - **HECHO (2026-09-28):** V1 publicado en YouTube (`GfjE0lP2H0s`) y enlazado en sp4m7 (PR #12). Lidia confirmó
    retirar `public/videos/edr-blue-team.*`. Los WAV ya no estaban en git (los ignora `.gitignore`) y se
    borraron en local.
- **No retirar con V1:** la carpeta `video/edr/` y sus scripts se quedan hasta P2. `generate-elevenlabs.mjs` se amplió hoy y puede ser la implementación de referencia de ElevenLabs.

### V2 · sp4m11 · Cápsula · «Adquisición forense: capturar sin contaminar»

> **PRODUCIDO 2026-09-25** (rama `video-forense-adquisicion`, sin commit). Se adelantó a V1 porque la cuota
> gratuita de ElevenLabs estaba agotada (9.963/10.000, renueva el 25-10): V1 habría sustituido un vídeo
> publicado con voz de ElevenLabs por uno con edge-tts, y además exige retirar assets con confirmación.
> Resultado: 2:52, 6 escenas, 5 exam cards, 1 think prompt, voz edge-tts Elvira (pasos para re-locutar en
> `video/forense-adquisicion/README.md`). La revisión de exactitud cambió el guion respecto a esta ficha:
> - las 04:12 son la incautación (el disco ya está precintado), no el momento del portátil encendido;
> - Operaciones podrá reinstalar, pero después de la captura;
> - el hold prevalece solo sobre los logs del caso;
> - el think prompt pasa a «Hash distinto. ¿Basta con firmar el formulario?»;
> - «inadmisible» se matiza a «puede hacerla inadmisible»;
> - el original se vuelve a precintar (0114);
> - la demo verifica el E01 con `ewfverify`, no con `sha256sum` sobre el contenedor.
- **Slug:** `forense-adquisicion`.
- **Objetivo:** 4.8.
- **Duración:** escenas ~162 s; render ≈ 180 s.
- **Inserción:** en `src/data/secplus/sp4-part6.ts`, después del check «hash no coincide» (~`:92`) y antes del encabezado «Fuentes de datos». Cierra la mitad de adquisición.
- **Qué añade:** convierte el formulario de custodia estático (`:50-73`) en un procedimiento ejecutado y enseña el caso de fallo. La mitad 4.9 (qué fuente responde) queda cubierta por la tabla y por spl4a Log Hunt, así que no entra en el vídeo.
- **Canon:** tal como está en la lección:
  - caso IR-2026-0147, evidencia HPA-EV-003;
  - SSD de 512 GB, S/N 8FQ2ZT3;
  - M. Aalto (incauta) y J. Rekola (testigo);
  - R. Sandoval (laboratorio), bloqueador WB-04;
  - `HPA-EV-003.E01`: 12 fragmentos, 476 GiB, hash `9f2b7c…41d0`;
  - precintos 0091 y 0114.

  Es el portátil que V1 dejó aislado.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hold «Operaciones lo quiere esta noche» | I Antes de tocar | 24 | 04:12, portátil aislado y encendido; Operaciones pide reconstruirlo; llega el legal hold y la rotación de logs de 30 días se detiene | El hold nace cuando el litigio es previsible y prevalece sobre la retención · `laptop-on, rebuild, hold, retention-stop` |
| s02-volatility «Orden de volatilidad» | I | 28 | Pila animada: RAM/cache, estado de red, procesos/temporales, disco, logs remotos/backups, papel. El cursor sobre «apagar» borra las capas superiores | Memoria antes que disco; apagar destruye evidencia · `stack, ram-first, power-off, lost` |
| s03-image «Demo: imagen bit a bit» | II Adquirir | 38 | **Terminal:** se conecta WB-04; `sha256sum` del original; adquisición E01 sector a sector (incluye espacio no asignado); hash de la imagen: MATCH; nuevo hash del original: MATCH; se abre la copia de trabajo | Write blocker, hash antes y después, se analiza la copia · `blocker, hash-orig, acquire, hash-img, match, work-copy` |
| s04-mismatch «Cuando el hash no cuadra» | II | 22 | Misma ejecución con MISMATCH: imagen inválida, se repite y se documenta. Tachados «firmar el formulario» y «pasar a MD5» | Un hash distinto invalida la copia · `mismatch, invalid, repeat` · **think** |
| s05-custody «Cadena de custodia» | III Custodiar | 30 | La bolsa precintada pasa de mano en mano y las filas del formulario se rellenan. Contrafactual: una noche en un cajón abierto y la evidencia pasa a inadmisible aunque el hash coincida | El hash prueba los datos; la cadena prueba el objeto · `bag, rows, gap, inadmissible, hash-vs-chain` |
| s06-recap «Para el examen» | III | 20 | Cinco reflejos y tarjeta final | · `recap, endcard` |

- **Exam cards:**
  - «Legal hold: cuando el litigio es previsible»
  - «Memoria y cache antes que disco»
  - «Hash antes y después; se analiza la copia»
  - «Hash distinto: repetir la adquisición»
  - «Un hueco en la custodia la hace inadmisible»
- **Think prompt:** «El hash no coincide. ¿Vale si ambos firman?»
- **Comandos:** verosímiles (`sha256sum`, adquisición a E01), con salida ficticia coherente con el formulario de la lección.

### V3 · s2m3 · Principal · «El Diamond Model en acción: el evento E7»
- **Slug:** `diamond-e7`.
- **Duración:** escenas ~290 s; render ≈ 310 s.
- **Inserción:** en `src/data/s2.ts`, después del párrafo de tradecraft (~`:591`) y antes del callout de ejemplo y los checks, que preguntan precisamente por E7 y E9.
- **Qué añade:** hace ver el diamante *construyéndose* a partir de la telemetría cruda. Es la destreza que el lab2b (classify) no enseña: separar los campos y dejar un vértice en UNKNOWN con un plan de pivotes.
- **Canon, tras P4:**
  - E7 a las 02:13 UTC, `ENG-WS-041` de Meridian Dynamics.
  - Implante GLASS VIPER, named pipe `vc_pipe_%08x`.
  - `update-svc-cdn.com` en 185.220.x.x, hosting compartido con ~14.000 dominios.
  - Certificado autofirmado CN=updatesvc, visto en 2 IPs más.
  - WHOIS pendiente de `kazuo.tanji@`.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «02:13 UTC, un beacon» | I Qué es | 24 | SOC de Meridian; beacon HTTPS desde ENG-WS-041; cuatro preguntas (quién, con qué, a través de qué, contra quién) | Un evento se descompone en cuatro preguntas · `alert, beacon, four-q, title` |
| s02-axiom «El axioma» | I | 24 | El diamante se dibuja vértice a vértice mientras se lee el axioma | Adversary, Capability, Infrastructure, Victim y sus aristas · `axiom, v-adv, v-cap, v-infra, v-vic` |
| s03-victim «Víctima y capability» | II Los cuatro vértices | 26 | **Demo:** líneas crudas de EDR; el analista arrastra el host a Victim y el SHA-256 y el named pipe a Capability | Clasificar la telemetría por vértice · `raw, drag-victim, drag-cap, pipe` |
| s04-infra «Infraestructura» | II | 24 | Dominio, IP y certificado entran en Infrastructure; tarjeta de trampa: «el implante es Capability» | Dominio, IP y servidor son Infrastructure · `domain, ip, cert, not-cap` |
| s05-adversary «UNKNOWN está bien» | II | 26 | Adversary queda en UNKNOWN con sus pivotes pendientes; se separan operator (teclea) y customer (encarga) | Saber qué falta; operator frente a customer · `unknown, pending, operator, customer` · **think** |
| s06-meta «Meta-features» | III Meta-features y ejes | 26 | **Demo:** la ficha E7 se rellena campo a campo: timestamp, fase KC, resultado, dirección, metodología, recursos | Qué son las meta-features · `ts, phase, result, direction, method, resources` |
| s07-axes «Dos ejes» | III | 24 | Eje socio-político (Adversary y Victim: por qué Meridian, la IP de propulsión) frente a eje tecnológico (Capability e Infrastructure) | Los dos ejes · `axis-sp, why-meridian, axis-tech` |
| s08-pivot «Pivotar entre vértices» | IV Pivotar | 26 | Bucle animado: de los logs a la muestra, al C2 hardcodeado, a otras muestras, a un desliz del registrante; el grafo crece | Cada vértice conocido descubre otros · `loop, v2c, c2i, i2c, i2a` |
| s09-quality «No todos los pivotes valen igual» | IV | 26 | Contador de inquilinos de la IP (~14.000: ruido) frente al certificado autofirmado reutilizado (oro); WHOIS pendiente | Recurso dedicado frente a compartido · `tenants, noise, cert-reuse, whois-pending` · **think** |
| s10-thread «De evento a hilo» | IV | 22 | Llega E9, dos días después, en fase Actions on Objectives; los eventos se ordenan y forman un activity thread (puente a s2m4) | Evento frente a hilo · `e9, chrono, thread` |
| s11-limits «Lo que el diamante no hace» | V Límites y examen | 20 | No atribuye por sí solo; un evento no es una campaña; su valor es el plan de pivotes | Límites · `no-attrib, one-event, plan` |
| s12-recap «Para el examen» | V | 22 | Reflejos y tarjeta final que lleva a la lección de infraestructura | · `recap, endcard` |

- **Exam cards:**
  - «Vértices: Adversary, Capability, Infrastructure, Victim»
  - «Loader, exploit o técnica: Capability»
  - «Dominio, IP y servidor C2: Infrastructure»
  - «Operator teclea; customer encarga y se beneficia»
  - «Meta-features: hora, fase, resultado, dirección»
  - «Eje socio-político: Adversary y Victim»
  - «Cada vértice conocido descubre los demás»
  - «Cert autofirmado reutilizado: pivote de oro»
  - «Eventos ordenados en el tiempo: activity thread»
- **Think prompts:**
  - «¿Rellenas Adversary con lo que sospechas?» (s05)
  - «¿Pivotas por la IP o por el certificado?» (s09)

### V4 · s3m3 · Principal · «Pivotar por la infraestructura: pDNS, WHOIS y certificados»

> **Producido el 2026-09-28 con «Narración hablada» (§1)**, que recortó este brief: 11 escenas, 7 tarjetas y 5
> conceptos clave (sin la escena del presupuesto del Lab 3A; lote y bloqueo previo en dos escenas). La versión
> vigente es `video/pivot-infra/storyboard.json`; qué se quedó fuera, en `video/pivot-infra/out/script-notes.md`.
> La tabla de abajo es el brief original.

- **Slug:** `pivot-infra`.
- **Duración:** escenas ~294 s; render ≈ 314 s.
- **Inserción:** en `src/data/s3.ts`, después del check de los 14.000 dominios (~`:627`) y antes del callout de campaña del Lab 3A. El orden queda vídeo, laboratorio.
- **Qué añade:** s3m3 es la lección más delgada de S3: 9 bloques, sin ninguna salida de consulta, y la cadena de pivotes vive en un solo callout. Este es el vídeo con más hueco que llenar de todo el curso.
- **Regla anti-spoiler de Lab 3A:**
  - El vídeo parte del C2 ya conocido (`update-svc-cdn.com`, que aparece en S2) y enseña los tres tipos de pivote y dos trampas.
  - Llega a `141.98.6.10` y a `meridian-sso-portal.com`, ambos ya visibles en s1m1.
  - Muestra **difuminados** los demás vecinos: nunca revela `velvet-house-trading.com`, `stellardyn-vpn.net` ni `meridian-hr-portal.com`.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «El vértice más expuesto» | I Por qué la infraestructura | 24 | Los pivotes pendientes de E7; el actor registra, alquila y sirve certificados, y todo deja registro | La infraestructura es pública o semipública · `e7-pending, register, rent, serve, records` |
| s02-sources «Tres fuentes, tres preguntas» | I | 26 | Tres tarjetas: pDNS, WHOIS, TLS/CT, cada una con su pregunta | Qué responde cada fuente · `pdns, whois, tls, ct` |
| s03-pdns «Demo: passive DNS» | II Las tres fuentes | 28 | **Consola:** `pdns lookup update-svc-cdn.com` muestra el historial first/last seen en 185.220.x.x; `pdns ip 185.220.x.x` hace subir el contador a 14.000 y aparece un sello de STOP | Resolución histórica e inversa; el ruido · `q-domain, history, q-ip, count-14000, stop` · **think** |
| s04-cert «Demo: el certificado» | II | 30 | **Consola:** búsqueda de la huella en datos de escaneo de Internet: 185.220.x.x, 141.98.6.10 y una tercera difuminada. `pdns ip 141.98.6.10` devuelve pocos inquilinos: `meridian-sso-portal.com` y dos difuminados «(Lab 3A)» | El C2 y el phishing comparten certificado; un recurso dedicado discrimina · `fp, scan, hits, dedicated, phish-link, redacted` |
| s05-whois «Demo: WHOIS histórico» | II | 28 | WHOIS actual REDACTED; histórico de 2025 con `kazuo.tanji@protonmail.com`; patrón de registro (registrar, NS y fecha en lote) | La privacidad no cierra la investigación · `redacted, history, email, pattern` |
| s06-ct «Certificate Transparency» | II | 20 | Flujo de CT: certificado recién emitido para un subdominio lookalike; las CA gratuitas masivas solo pivotan por la huella exacta | Descubrir infraestructura mientras se monta · `ct-stream, new-sub, free-ca` |
| s07-noise «¿Cuántos inquilinos?» | III El ruido | 26 | Filtro animado: hosting compartido, IP de CDN, `ns1.cheap-registrar-dns.com`, sinkhole y CA masiva caen a «compartido»; VPS propio, certificado autofirmado y email de registro quedan como «dedicado» | La regla del pivoteo · `q-tenants, shared, cdn, ns, sinkhole, dedicated` |
| s08-budget «Cada consulta cuesta» | III | 22 | Dos grafos: el disciplinado (pocas consultas, activos encontrados) y el ahogado (miles de nodos grises) | La mecánica del Lab 3A · `budget, disciplined, drowning` |
| s09-lifecycle «Ciclo de vida de un dominio» | IV Ciclo de vida | 26 | Línea temporal: registro en lote, aparcado/envejecido, activación, uso, quemado, abandono o reventa | Ciclo de vida · `batch, parked, active, use, burned, resale` · **think** |
| s10-proactive «Bloquear antes del primer uso» | IV | 20 | El patrón de lote delata dominios hermanos, que se bloquean antes de la entrega (Deny en la matriz de CoA, s2m2) | Defensa proactiva · `batch-detect, pre-block, coa-deny` |
| s11-opsec «Pasivo primero» | V OPSEC y examen | 22 | pDNS, WHOIS y CT no tocan al actor; visitar o escanear su servidor le alerta; managed attribution (s3m4) | OPSEC · `passive, active-risk, managed` |
| s12-recap «Para el examen» | V | 22 | Reflejos y tarjeta final «Ahora te toca: Lab 3A» | · `recap, lab3a, endcard` |

- **Exam cards:**
  - «Passive DNS: a qué resolvió y quién más comparte IP»
  - «IP con miles de dominios: pivote ruidoso»
  - «Recurso dedicado discrimina; compartido contamina»
  - «WHOIS con privacidad: histórico y patrones»
  - «CT logs: cada certificado emitido es público»
  - «IP de CDN: es del proveedor, no del actor»
  - «Dominios dormidos envejecen para evadir reputación»
  - «Detectar el lote permite bloquear antes»
  - «Pivoteo pasivo: el actor no te ve»
- **Think prompts:**
  - «14.000 dominios en la IP. ¿Sigues por ahí?» (s03)
  - «¿Puedes bloquear un dominio antes de usarse?» (s09)
- **Opcional:** añadir a s3m3 un bloque `code` con las mismas salidas de consola, como material de lectura.

---

## 5. Tandas 2 y 3 (esbozo; cada vídeo recibirá su brief al abrir su tanda)

**Tanda 2** (3 principales + 3 cápsulas, 3 Sec+ / 3 GCTI):
- **sp4m10 IR (Principal): abierta el 2026-09-30 como V5, ficha completa abajo.** Lidia eligió partirla en dos
  para no pasar de 4 conceptos: V5 cuenta el proceso (fases, contención, vuelta y revisión final) y el resto va a
  una cápsula aparte.
- **sp4m10 V5b (Cápsula): publicada el 2026-10-01 (YouTube `dzLWHM7VpsI`), ficha completa abajo.** Tabletop frente a simulation y threat
  hunting, la otra mitad de la lección que V5 dejó fuera.
- **sp4m8 IAM (Principal): V6, publicada el 2026-10-03 (YouTube `RdUWXFQxOkY`), ficha completa abajo.** Identidad y acceso en
  Halden del 19 al 28-10: altas, cambios y bajas, SAML, OAuth, MFA y la bóveda de cuentas de servicio.
- **s2m5 ATT&CK + Pyramid (Cápsula): V7, publicada el 2026-10-03 (YouTube `mRNyVVrRujw`), ficha completa abajo.** El árbol de procesos del
  2-3 en ATT&CK y en la pirámide, con los dos hashes del loader como prueba de su base.
- **s3m5 STIX (Cápsula): V8, publicada el 2026-10-04 (YouTube `jNqhrLgGFmY`), ficha completa abajo.** El aviso caducado del ISAC:
  no se bloquea, se busca hacia atrás; el grafo y «STIX describe, TAXII transporta».
- **s4m3 ACH (Principal): V9, publicada el 2026-10-04 (YouTube `Q2-pG0ALFKI`), ficha completa abajo.** La matriz del extracto de la
  lección, celda a celda, con supuestos clave, diagnosticidad y sensibilidad; primera aparición de PAPER CRANE.
- **sp2m7 (Cápsula) «Ataques en los logs»: V10, publicada el 2026-10-05 (YouTube `k51SLJxEiPc`, resubido el 2026-10-16 con el
  máster suave; la primera subida, `uHHv-1hTYTE`, fue también la primera por la API, con `youtube-upload.mjs`), ficha
  completa abajo.** La noche
  del 20 al 21-10: spraying, traversal y amplificación DNS; primera aparición de RED MARROW.

**Orden propuesto para el resto de la tanda 2** (2026-10-01, pendiente de Lidia): V5b, V6, V7, V8, V9 y V10.
- V6 sigue la historia de Halden justo después de V5b.
- Las tres de GCTI van en el orden del curso (S2, S3, S4), así cada una puede remitir a la anterior.
- V10 va al final: necesita la voz nueva de RED MARROW y un cambio en su lección (fecha e IP).
- Grabación por parejas, un principal y una cápsula por sesión: V6 con V7, V9 con V8, y V10 con el primero de la tanda 3.
- Trabajo de motor antes de renderizar V9: un efecto nuevo para las voces de PAPER CRANE (V9) y RED MARROW (V10), porque
  `adversary_fx.py` solo tiene `machine`, el de los otros tres adversarios. **Para V9 no hace falta** (2026-10-04):
  Lidia eligió `machine` con otra voz, `sapi/Microsoft Laura`.
- Las decisiones de cada ficha, para aprobarlas en una ronda, y los cambios que proponen a las lecciones y a los
  registros de canon: `docs/reviews/2026-10-01-fichas-tanda2/decisiones.md`. Las fichas pasaron una revisión de
  exactitud y canon por campaña y la comprobación de límites del validador; ninguna tiene guion todavía.

### V5 · sp4m10 · Principal · «Respuesta a incidentes: la mañana después»

> Diseñado con Lidia el 2026-09-30 (rama `video-ir-halden`, que sale de `video-pivot-infra`). La versión vigente
> de escenas y guion es `video/ir-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/ir-halden/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-01**: YouTube `AvtZI9iylQc` (resubido el 2026-10-12 con s05-05 regrabada y el máster suave, −16,5 LUFS; la primera
> subida fue `S_nVqWYkKXM`), 8:19, 10 escenas, 7 tarjetas, 2 preguntas, 3
> mensajes de SILENT PAGER, voz de Lidia (2 frases regrabadas y 4 recortadas de sus propias tomas), música de V4,
> −14,1 LUFS. En la lección sp4m10, tras la tabla de fases. El canon cambió dos veces después de las revisiones, por
> los datos en pantalla del SIEM (la 01:52 desde `ADM-WS-07`, triaje por la mañana) y de V1 (alerta a las 16:04,
> aislamiento a las 16:11): lo que vale es el «Canon nuevo» de abajo y `docs/superpowers/canon/glass-harbor.md`.

- **Carpeta:** `ir-halden` · perfil `principal-yt` · objetivo 4.8 · adversario SILENT PAGER · voz `recording/lidia`
  (tempo 1,08 y pausas de 250 ms, provisionales como en V4).
- **Duración:** Lidia permite hasta 10 minutos; el guion revisado estima ~9:28. No se rellena.
- **Inserción:** en `src/data/secplus/sp4-part5.ts`, justo después de la tabla «Fase / Objetivo / Error clásico» y
  antes del apartado «Entrenamiento y pruebas», como bloque `youtube`.
- **Enfoque («la mañana después»):** 4-9 a mediodía (12:00), sala de crisis. La pizarra del caso IR-2026-0147 tiene siete
  columnas con una casilla cada una. Las fases que ya pasaron en V1, el SIEM y V2 se repasan con una sola pregunta:
  ¿se podía marcar esa casilla? Así aparece el error central: la contención se dio por cerrada con dos equipos de
  tres, y el que quedó abierto era la estación de administración, «donde viven las llaves». SILENT PAGER propone los atajos en sus mensajes y la narradora
  enseña qué se rompería con cada uno. El orden de las fases no se recita: va en pantalla, porque ya lo practica
  spl4b.

**Conceptos (4) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Una fase se cierra cuando cumple su condición, no cuando lo parece. Detectar es declarar: caso, hora y gravedad | La pizarra con una casilla por columna | «Detectar es declarar: caso, hora y gravedad» |
| 2 | Contener es cerrarlo todo, equipos y cuentas, antes de limpiar. Se aísla encendido y se anulan credenciales y sesiones | Dos naves del puerto con candado y abierta la tercera, la que guarda las llaves maestras | «Contener: aislar sin apagar y anular credenciales» · «Primero contener; después erradicar y recuperar» |
| 3 | Limpiar a fondo (persistencia y agujero, comprobado en todos los equipos) y volver desde una copia anterior al primer compromiso confirmado | La misma nave: revisar cada rincón y tapiar la ventana. La foto hecha con la intrusa ya dentro | «Erradicar: malware, persistencia y el agujero» · «Copia de antes del compromiso, y verificada» |
| 4 | En la revisión final se buscan causas, no culpables, y cada mejora lleva responsable y fecha | La gotera: fregar el suelo frente a arreglar el tejado | «Lecciones aprendidas: causas, no culpables» · «Sin responsable ni fecha, la mejora no existe» |

**Escenas:** diez, en cinco capítulos (La mañana después · Contener de verdad · Limpiar y volver · Aprender · Para el
examen). Pregunta para pensar en s03 («Dos equipos aislados. ¿Contención cerrada?») y en s07 («Copia de las 23:00,
antes de la alerta. ¿Vale?»). Mensajes de SILENT PAGER en s05 (formatear ya), s06 (nos vemos el jueves) y s08
(despide a Lucía). Cierre con tres reglas y una sola tarea: el laboratorio spl4b, más un gancho a V5b.

**Canon nuevo que fija V5** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- IR-2026-0147 se declara el 2026-09-03 a las 16:09 CEST, con gravedad alta (V1 fija en pantalla la alerta del
  EDR a las 16:04 y el aislamiento del portátil de Lucía a las 16:11).
- 16:11 y 16:15: el EDR aísla, encendidos, `OPS-WS-14` (portátil de Lucía) y `OPS-WS-08`, y se marca la contención.
  `ADM-WS-02` se queda sin aislar: su responsable no estaba localizable y nadie de guardia tenía autoridad para
  aislar una estación de administración (el plan no tenía suplentes). Ese día nadie sabía aún que la credencial de
  servicio había salido (V1), así que el alcance del 3-9 son tres equipos y ninguna cuenta.
- **Datos del SIEM que manda en pantalla** (`video/siem/src/data/s09-pivot.ts` y `S10Contain.tsx`, ya publicados):
  la 01:52 es un logon 4624 de `svc_tosreport` desde `ADM-WS-07` (10.20.4.17) en `srv-tc-app03`; la salida de
  38 GB a 203.0.113.47 va de 02:00 a 04:30 y **termina sola**; el mapa UBA de `svc_tosreport` no tiene más
  actividad fuera de horario que esa 01:52; el triaje es por la mañana del 4-9 y la cuarentena (sin apagar) y el
  cambio de contraseña llegan después, con una sesión aún abierta.
- 21:14 del 3-9: desde `ADM-WS-02`, que sigue abierta, la atacante abre una sesión remota hacia `ADM-WS-07`, una
  estación de administración **sin agente EDR** (por eso la búsqueda de V1 no la vio; V1 s11: «uno sin agente, para
  él, no existe»). No usa `svc_tosreport` (el mapa UBA no lo permite). Lo descubre el análisis la mañana del 4-9.
- 01:58, dentro de la sesión de la 01:52: tarea programada en `srv-tc-app03` que arranca el programa cada jueves por
  la noche; otra igual en `ADM-WS-07`.
- 10:30 del 4-9, después del triaje del SIEM: se cierra todo de golpe. `ADM-WS-02` y `ADM-WS-07` aisladas,
  `srv-tc-app03` en cuarentena y la contraseña de `svc_tosreport` cambiada. Los datos ya se habían ido. La sala de
  crisis de V5 es a mediodía (12:00).
- Erradicación: fuera las tareas programadas, retirado el permiso de macros de Operaciones y confirmada la regla 3
  del cortafuegos (ya corregida en V1). La búsqueda de V1 más la tarea, repetida en todos los equipos (también los
  que no tenían agente, `ADM-WS-07` ya con él), da cero resultados.
- Copias de `srv-tc-app03`, cada noche a las 23:00. La del 3-9 se descarta: se hizo con la atacante ya dentro del
  puerto (el incidente empieza el 3-9 por la tarde, con el correo de Lucía), aunque sea anterior a la alerta. Se
  restaura la del 2-9, de antes de todo el incidente, con su integridad comprobada y el visto bueno de Operaciones.
  Vuelve con vigilancia reforzada 30 días.
- Revisión final el 2026-09-11, con dos hilos de «¿por qué?»: la macro se ejecutó por una excepción de Operaciones de
  hace dos años que nunca caducaba (el ejemplo de la propia lección: ya retirada, la causa de fondo es que las
  excepciones no caducan), y la atacante siguió dentro horas porque la contención se cerró con dos equipos de tres,
  ya que faltaban suplentes (un hueco de la preparación). Mejoras con responsable y fecha: suplentes con autoridad
  para aislar (Seguridad, 30-9), las excepciones caducan solas (Sistemas, 18-9), cuentas de servicio en un gestor de
  contraseñas con rotación (Sistemas, 31-10), DMARC en reject (Correo, 25-9) y alerta de logon de cuentas de
  servicio desde estaciones (SOC, 25-9), más agente de seguridad en todas las estaciones de administración
  (Sistemas, 15-10).
- **No se toca:** la pista del ASN de NULL CIPHER ni «GH es una sola operación» (dosier del jefe de sp4). No se culpa
  a nadie, ni a Lucía ni al turno de noche.

### V5b · sp4m10 · Cápsula · «Antes del próximo incidente: tabletop, simulation y threat hunting»

> Diseñado con Lidia el 2026-10-01 (rama `video-ir-halden-pruebas`, desde `main` con V4 y V5 ya fusionados). La
> versión vigente de escenas y guion es `video/ir-halden-pruebas/storyboard.json` + `narration.json`; qué se quedó
> fuera, en `video/ir-halden-pruebas/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-01**: YouTube `dzLWHM7VpsI` (resubido el 2026-10-12 con s03-01 regrabada y el máster suave, −15,5 LUFS; la primera
> subida, `vlJ9FRtSIlM`, duraba 3:35), 3:33, 6 escenas, 4 tarjetas, 1 pregunta, 1 mensaje de
> SILENT PAGER, voz de Lidia en una sola toma (s04-03 recortada de sus propias tomas: arrastraba un «Pues… digo…»), música
> de V4 y V5, −14,1 LUFS. En la lección sp4m10, tras el check de threat hunting. Dos frases dicen lo que se grabó: «un plan
> contra incidentes» y «el atacante» (decisión de Lidia; la serie sigue con «la atacante»). El canon que vale es el de abajo
> y `docs/superpowers/canon/glass-harbor.md`.
>
> **Dos ajustes sobre el diseño aprobado**, porque el validador los rechazaría:
> - Cuatro tarjetas en cinco escenas obligaban a poner dos en la misma, y `analyzeNarration` admite una por escena y
>   ninguna en el cierre. «Salir a buscar» se parte en dos escenas: la caza y lo que deja. Son seis en total, dentro de
>   las 5–6 de una cápsula, y los tres capítulos no cambian.
> - La pregunta para pensar tenía 49 caracteres (máximo 48): pasa a «Sin tocar producción, barato: ¿mesa o simulacro?».

- **Carpeta:** `ir-halden-pruebas` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~3:30–4:00, sin rellenar) ·
  objetivo 4.8 · adversario SILENT PAGER, un mensaje interceptado, con la voz de V5 · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música de V4 y V5 (`Go On Going - Stayloose.mp3`).
- **Inserción:** en `src/data/secplus/sp4-part5.ts`, lección sp4m10, después del check de threat hunting y antes del
  párrafo final («Ya sabes conducir el incidente…»), como bloque `youtube`. Se fija en la suite `lesson videos` de
  `src/data/content.test.ts`.
- **Enfoque («¿funciona el plan nuevo?»):** V5 acabó con esa pregunta. Las mejoras de la reunión del 11-9 ya están en
  marcha, entre ellas los suplentes con autoridad para aislar. El vídeo prueba el plan de dos maneras (hablando y de
  verdad) y después sale a buscar sin que haya saltado ninguna alarma. Una frase de puente resume V5 para quien no lo
  vio: en septiembre la atacante siguió dentro horas porque nadie de guardia podía aislar un equipo.

**Conceptos (2) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La mesa (tabletop exercise) es una conversación: roles, quién decide, a quién se llama; no toca ningún sistema y es barata. El simulacro (simulation) se ejecuta de verdad: herramientas, permisos y tiempos reales; cuesta y puede afectar a la operación | Un ensayo con el guion en la mano frente a un simulacro de incendio | «Tabletop: se habla, no se toca nada» · «Simulation: se ejecuta de verdad, con coste» |
| 2 | Threat hunting: salir a buscar sin alerta, desde una hipótesis. Encuentre o no a alguien, deja reglas de detección nuevas y enseña dónde falta visibilidad | Buscar una fuga de agua con el contador, antes de que salga la mancha: cierras los grifos y miras si sigue girando. Un servidor que no manda registros es un grifo que no pasa por el contador | «Hunting: hipótesis y ninguna alerta previa» · «Cada caza deja reglas nuevas y huecos a la vista» |

**Escenas:** seis, en tres capítulos (Probar el plan · Salir a buscar · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «¿Funciona el plan nuevo?» | I Probar el plan | 26 | La lista de mejoras del 11-9 (la de V5 s09) con «suplentes con permiso para aislar · Seguridad · 30-09» resaltada y un sello «¿funciona?»; título; dos iconos (mesa y simulacro) y una lupa; el puente, en una tira: «3-9 · `ADM-WS-02` sin aislar · nadie de guardia podía autorizarlo» | La promesa en los primeros 10 s y el puente con V5 · `plan, title, promise, bridge` |
| s02-mesa «Ensayo en la sala» | I | 50 | Las dos maneras, a la par: la mesa con el guion en la mano y el simulacro de incendio. Pregunta para pensar. Se ilumina la mesa: «se habla · no se toca ningún sistema · barato» y el nombre TABLETOP EXERCISE. La mesa del 2-10 en la sala de crisis, seis áreas; la tarjeta del caso: «03:00 · se ha caído el correo · ¿a quién llamas?»; «a la suplente de Seguridad»; su teléfono, dentro del buzón, que se apaga; la lista sale a papel y al móvil de guardia | La mesa prueba roles y llamadas sin tocar nada · `two-ways, fire, table, tabletop, room, gap, fix` · **think** |
| s03-simulacro «Probarlo de verdad» | I | 50 | El bocadillo de la mesa «aislar es cosa mía» con un «¿seguro?». El simulacro del 8-10 a las 22:00 en la VLAN de pruebas (`ptl-pruebas-02`), cronómetro en marcha; llaman a la suplente; la suplente pulsa «Aislar equipo» y la consola responde «Acción no permitida · tu rol no incluye aislar equipos»; dos filas separan el plan (ella puede aislar) de su cuenta (no puede); lo hace la analista de guardia por orden de la suplente; el cronómetro para en «11 min» (22:11; nunca «11:00», que se leería como una hora). Barra de comparación: «simulacro · 11 min» frente a «septiembre · `ADM-WS-02` · más de 18 h hasta aislarla». Mejora: «permiso de aislar en la cuenta de la suplente · Seguridad · 09-10». Nombre SIMULATION y su coste en tres chips, sin sugerir una parada de producción. Cierre en dos columnas: la mesa, lo que se dice; el simulacro, lo que se hace | El simulacro prueba herramientas, permisos y tiempos, y cuesta · `words, night, denied, eleven, real, cost, both` |
| s04-caza «Salir a buscar» | II Salir a buscar | 38 | Mensaje interceptado. La fuga: una casa con los grifos cerrados, sin mancha en el techo y el contador girando. La hipótesis: «si vuelve, se moverá como la otra vez: de madrugada, con una cuenta de servicio» (no «entrará»: en septiembre entró por el correo de Lucía), con la referencia «4-9 · 01:52 · `svc_tosreport` desde `ADM-WS-07`». La consulta: «13-10 · 30 días (13-09 a 13-10) · logons de cuentas de servicio · 00:00–06:00 · desde cualquier equipo (estaciones y servidores)», con «alertas para esta hipótesis: 0» y la regla del SOC del 25-09 sin disparos. Nombre THREAT HUNTING | Salir a buscar sin alerta, desde una hipótesis · `calm, meter, hypothesis, hunt, hunting` · **intercept** |
| s05-huecos «Lo que deja la caza» | II | 36 | Resultado: histograma por horas, todo gris («tareas conocidas, a su hora»), «sin explicar: 0». Mapa de cobertura: 24 servidores, 22 encendidos y 2 apagados, `srv-bascula01` (báscula de camiones) y `srv-accesos01` (control de accesos de la puerta de camiones), «0 registros · nunca conectados»; «ni bueno ni malo: no se ven» (no «limpios»: V5 s06 ya dice que la búsqueda en todos los equipos «sale limpia», con otra telemetría). Dos mejoras: «conectar `srv-bascula01` y `srv-accesos01` a la central · Sistemas · 16-10» y «regla: cuenta de servicio fuera de su horario, desde cualquier equipo · SOC · 15-10» | Una caza nunca vuelve de vacío: reglas nuevas y huecos a la vista · `result, dark, unknown, rule, never-empty` |
| s06-recap «Tres reglas» | III Para el examen | 26 | Tres tarjetas de reglas; tarjeta final Alertópolis: «Ahora te toca: las preguntas de la lección» (sp4m10, 8 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (objetivo 4.8), una por escena de s02 a s05:
  - «Tabletop: se habla, no se toca nada» (s02)
  - «Simulation: se ejecuta de verdad, con coste» (s03)
  - «Hunting: hipótesis y ninguna alerta previa» (s04)
  - «Cada caza deja reglas nuevas y huecos a la vista» (s05)
- **Think prompt:** «Sin tocar producción, barato: ¿mesa o simulacro?» (s02).
- **Mensaje interceptado** (s04): «Sin alarma no hay nada que buscar. Duerme tranquila.» El error concreto que la
  narradora corrige: que no suene nada no quiere decir que no haya nadie.
- **Cierre:** tres reglas (mesa para quién decide y a quién se llama, simulacro para herramientas, permisos y tiempos;
  si ya hay una alerta, no es hunting; ninguna caza vuelve de vacío) y una sola tarea: las preguntas de la lección.

**Canon nuevo que fija V5b** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-10-02 (viernes), 09:30, sala de crisis: la mesa.** Seis áreas (Seguridad, Sistemas, Operaciones,
  Comunicación, Dirección y Asesoría jurídica). Caso: a las 03:00 se cae el correo corporativo. «¿A quién llamas?»: a
  la suplente de Seguridad, pero su teléfono solo está en la lista de contactos del plan, que vive en el correo
  corporativo. Mejora: una copia de la lista fuera de banda (en papel en la sala y en el móvil de guardia), Seguridad,
  05-10 («tres días después», en voz). Es el ejemplo de la propia lección (`sp4-part5.ts:277`).
- **2026-10-08 (jueves), 22:00–22:11: el simulacro.** El turno de guardia del SOC simula un ataque en un equipo de
  pruebas (`ptl-pruebas-02`, el portátil de pruebas del SIEM, en la VLAN de pruebas) y llama a la suplente de
  Seguridad, sin nombre. Ella pulsa «Aislar equipo» y la consola del EDR dice que no: el plan le da la autoridad (la
  mejora de Seguridad del 30-09 está cumplida), pero a su cuenta de la consola le falta el permiso de aislar equipos.
  Lo ejecuta la analista de guardia por orden de la suplente. Así se sostienen a la vez los dos hechos del diseño
  (ella aísla; a su cuenta le falta un permiso): la autoridad es suya y el botón, de la analista. El equipo queda
  aislado a las 22:11, a los 11 minutos (en pantalla, «11 min», nunca «11:00»). Un EDR aísla equipos, no redes: la
  voz dice «equipo». Comparación: `ADM-WS-02` estuvo abierta del 3-9 a las 16:15 al 4-9 a las 10:30, unas 18 h
  (deducido del registro). Mejora: permiso de aislar en la cuenta de la suplente, Seguridad, 09-10. Que el 8-10 sea
  jueves, la noche de la tarea programada ya borrada (V5 s06), es casualidad: no se dice ni se insinúa nada.
- **2026-10-13 (martes): la caza.** Hipótesis tomada de lo que enseñó el incidente (el logon de `svc_tosreport` a la
  01:52 desde una estación de administración), no del dosier del jefe de sp4: si vuelve, se moverá como la otra vez, de
  madrugada y con una cuenta de servicio (no «entrará»: en septiembre entró por el correo de Lucía, V5 s07). Consulta: logons de cuentas de servicio entre las 00:00 y las 06:00, desde cualquier equipo,
  en los 30 días que guarda la central (13-09 a 13-10). La ventana deja fuera la noche del 4-9 a propósito, para que
  la caza no «encuentre» el caso conocido; y es más amplia que la alerta del SOC del 25-9, que solo mira logons desde
  estaciones. Resultado: ningún rastro de la atacante; todo lo que entra de madrugada son tareas conocidas, a su hora.
  Pero dos servidores **nunca se conectaron** a la central y no han mandado ni un registro: `srv-bascula01` (báscula de
  camiones) y `srv-accesos01` (control de accesos de la puerta de camiones), dos nombres nuevos porque todos los
  servidores neutros del registro ya salen enviando registros en el SIEM. Son 24 servidores en total, 22 con
  registros. Mejoras: conectarlos a la central (Sistemas, 16-10) y convertir la búsqueda en regla, «cuenta de
  servicio fuera de su horario, desde cualquier equipo» (SOC, 15-10).
- **No se toca:** el dosier del jefe de sp4 (el ASN de NULL CIPHER, «GH es una sola operación»), ni la ruta de salida
  de los 38 GB, que sigue siendo un hueco abierto: los dos servidores sin registros no tienen nada que ver con ella y
  el vídeo no los relaciona. No se dice quién instaló esos servidores (los contratistas de fondo siguen neutros).
  «Nunca se conectaron», no «dejaron de enviar»: la lección sp2 ya tiene un servidor de facturación que deja de enviar
  logs (`sp2-part3.ts:441`), y no es este caso. No se culpa a nadie: ni a la suplente por el permiso ni a Sistemas por
  los servidores.


### V6 · sp4m8 · Principal · «Identidad y acceso: quién entra y hasta dónde»

> Abierta el 2026-10-03 (rama `video-iam-halden`, desde `main` con V7 ya fusionado) con las opciones recomendadas de
> la ronda de diseño del 2-10, que quedó sin respuesta; Lidia pidió seguir con el vídeo más prioritario. **Aprobada por
> Lidia el 2026-10-03**, con el guion ya revisado, y congelada ese día. La versión vigente de escenas y guion es
> `video/iam-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en `video/iam-halden/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-03**: YouTube `RdUWXFQxOkY` (resubido el 2026-10-12 con s06-05 regrabada y el máster suave, −18,0 LUFS; la primera
> subida, `It1DrWKbFe4`, duraba 9:17), 9:19, 11 escenas, 8 tarjetas, 2 preguntas, 3 mensajes
> de SILENT PAGER con la voz de V1 y V5, voz de Lidia (s10-02 regrabada: la primera toma decía «el privilegio se pierde»),
> música de V4, −14,1 LUFS. La grabación quedó al 93 % del estimado, como V7. En la lección sp4m8, entre el check de MFA
> y la nota de examen, con una frase de entrada. Dos frases dicen lo que se grabó: s10-01 «Al atacante» (decisión de
> Lidia, como el «el atacante» de V5b) y, en s08-03, Whisper oye «No se rompe nada, te agotas» donde el guion dice «No
> rompe nada, te agota» (se deja). El canon nuevo está en `docs/superpowers/canon/glass-harbor.md`. La regrabación de
> s10-02 se importó con `--match` y en el vídeo publicado queda ~1,4 dB más baja que sus vecinas (con `--lufs` habría
> quedado entre ellas); YouTube no deja cambiar el archivo, así que el repo conserva el clip publicado.
>
> **Ajustes al abrirla** (el guion ya los lleva; la tabla de escenas de abajo es la ficha original):
> - Duración: 520 s de escenas a 2,7 palabras/s darían ~1.400 palabras y unos 620 s estimados, por encima del techo de
>   600. El guion se escribe al ~95 % de cada presupuesto (~1.330 palabras, estimado ≤ 600 s); con el ritmo real de
>   Lidia (85–93 % del estimado) saldrá entre 8:30 y 9:15.
> - Cada tarjeta espera al final de su frase y necesita ~5 s de escena detrás, así que se nombra antes de la última
>   frase de su escena. Cues nuevos: `wrap` (s03, cierre del capítulo II), `sso` (s04), `note` (s05, la imagen del vale
>   después de nombrar OAuth), `mfa` (s07), `pam` (s09, donde se nombran PAM y password vaulting) y `lock-change` (s10,
>   vuelve el armario). Las tarjetas caen en `review`, `deprov`, `federation`, `authz`, `one-factor`, `key`, `pam` y
>   `revoked`.
> - s01: la frase de puente tiene 19 palabras y `title` cae antes de los 12 s; `promise` va en la misma frase.
> - La imagen de OAuth: tú dices que sí y la conserjería (tu casa) le da a tu vecina un vale para ese paquete, no tu
>   DNI. El permiso lo emite el IdP, nunca la usuaria.
> - Mensaje de s07: «¿Contraseña y pregunta secreta? Dos factores. Con eso vas sobrada.» (66), para no repetir la
>   cadencia del «Qué detalle» de V1.
> - En la voz, `c.navarro` es «una compañera de Comunicación» y `o.virta`, «un compañero de Importación» (canon nuevo).
>
> **Cambios de las revisiones del 2026-10-03** (exactitud y naturalidad; el guion y `storyboard.json` ya los llevan, la
> tabla de escenas no):
> - La bóveda rota la contraseña cada 24 h y **cada vez que alguien la devuelve**, no al sacarla (sp4m8q7 y s10).
> - s04: el remate de SAML no dibuja ningún intento de entrar con la cuenta del jubilado; en pantalla, en condicional,
>   «sin pase: acceso denegado».
> - s08: reloj 00:04, porque la voz dice «a medianoche»; y sin cajero falso al final (un cajero falso es donde se copian
>   tarjetas): la llave «no firma, por mucho que la imiten».
> - s09: las otras cinco mejoras de V5 salen atenuadas y sin estado.
> - s01: «¿eres quien dices?» para la authentication; s06 nombra solo SAML, OAuth y LDAP como los que mezcla el examen
>   (OpenID Connect no está en la lista del 4.6).
> - El capítulo V cierra con su «o sea, que…» en el armario de s10, y el final cambia «Nos vemos en Alertópolis» por
>   «Por hoy, cerramos la garita»; en pantalla, «Tu turno», no «Ahora te toca».

- **Carpeta:** `iam-halden` · perfil `principal-yt` (380–600 s renderizados; objetivo ~9 min, sin rellenar) ·
  objetivo 4.6 (identity and access management; lo confirma la cabecera de la lección, `sp4-part4.ts:315`) ·
  adversario SILENT PAGER, tres mensajes interceptados, voz del adversario **ya existe** (la de V1 y V5) · voz
  `recording/lidia` con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música de V4 y V5
  (`Go On Going - Stayloose.mp3`) · en `video.json`, `"lesson": "sp4m8"`.
- **Duración:** suma de `s` = **520 s** (11 escenas); renderizado estimado de unos 535–540 s (unos 8:55) con el margen habitual
  de 15–20 s. Referencia: en V5, 562 s de escenas dieron 8:19 con la grabación a 1,08, así que el techo de 600 s queda
  lejos. `wordBudget` = `s` × 2,7.
- **Inserción:** en `src/data/secplus/sp4-part4.ts`, lección sp4m8, entre el check de MFA («password and then a security
  question answer», bloque `:449–463`) y el callout «Nota de examen: las pistas de IAM son casi siempre literales»
  (`:464–469`), como bloque `youtube` (`{ t: 'video', title, youtube, poster, transcript }`). Como V1 en sp4m7
  (`:168–178`), lo precede un párrafo de una línea: «Antes de la nota de examen, júntalo todo en el puerto: quién entra,
  cómo lo demuestra y hasta dónde llega». El vídeo recorre cuatro de las cinco partes y funciona como síntesis; la nota
  de examen lo remata. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (como V5 en `:274`).
- **Laboratorios:** ninguno de la sección ejercita IAM (spl4a Log Hunt clasifica fuentes de datos, spl4b ordena las
  fases de respuesta, spl4c prioriza vulnerabilidades), así que no hay solución que esconder. Por eso la acción final
  no es un laboratorio: son las 8 preguntas de la lección.
- **Etiquetas** (en `video.json`, `"tags"`): identity and access management, IAM, gestión de identidades, SAML, OAuth,
  OpenID Connect, federación, MFA, MFA fatigue, PAM, just-in-time, permission creep.
- **Enfoque («la contraseña buena no basta»):** el vídeo arranca en la 01:52 del 4-9, que ya es canon del SIEM y de V5:
  una cuenta de servicio robada entró en un servidor con su contraseña de verdad, y el servidor abrió. De ahí salen las
  dos preguntas de todo el objetivo 4.6: ¿quién eres? y ¿qué puedes hacer? El resto es octubre en Halden, después de
  V5b: la revisión trimestral de accesos (19-10), una jubilación (23-10), cómo entra la plantilla en la web de un socio
  y cómo lee el calendario la app de un proveedor (sin fecha, como en la lección), una demo hipotética de avisos push en
  «tu móvil», y el cierre del arco: la mejora de V5 «cuentas de servicio en un gestor de contraseñas con rotación»
  se cumple el 27-10, con un préstamo de privilegio el 28-10. SILENT PAGER propone tres atajos y la narradora enseña qué
  se rompería con cada uno. Frase de puente para quien no vio V5: «En septiembre, una cuenta de servicio del puerto
  entró de madrugada en un servidor. Con su contraseña de verdad.»

**Conceptos (5) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Ciclo de vida (alta, cambio, baja: joiner-mover-leaver). Cada cambio de puesto suma permisos y nadie quita los viejos: eso es permission creep, y se corrige con least privilege y una attestation periódica, en la que cada responsable confirma lo que se queda y se retira lo demás. Quien se va queda deshabilitado el mismo día y se borra después, según la política de retención (deprovisioning) | La acreditación del puerto que abre puertas: cada puesto le suma puertas; en la revisión, su responsable dice cuáles se quedan. Y la taquilla del que se va: se precinta, no se vacía | «Permission creep: least privilege y attestation» · «Baja: deshabilitar el mismo día, borrar después» |
| 2 | Federación con SAML. Para entrar en la web de un socio con tu cuenta, el socio no te pide nada: te manda a casa, tu casa (el IdP) comprueba quién eres y te da una aserción firmada, para esa web y por unos minutos. El socio se fía de la firma porque las dos organizaciones lo acordaron antes, y nunca ve la contraseña. Si la cuenta se deshabilita en casa, se acaba el acceso fuera. Una vez en casa, muchas webs: SSO, y por eso ese inicio de sesión debe llevar segundo factor (norma de la lección, `:360`; el vídeo no enseña que el IdP de Halden ya lo pida) | Un pase de visita firmado por tu casa: para esa oficina, válido hoy, y la recepción del socio conoce la firma | «Web del socio con tu cuenta: SAML y federation» |
| 3 | OAuth autoriza y delega: una app recibe un permiso con alcance y caducidad, nunca la contraseña, y se retira sin tocarla. No dice quién eres: para eso está OpenID Connect, encima de OAuth. LDAP es otra cosa: consultar el directorio de casa | La nota para que tu vecina recoja un paquete: le deja recoger ese paquete, no le da tu DNI ni la convierte en ti | «OAuth autoriza y delega; no autentica» |
| 4 | MFA son tipos distintos de prueba (algo que sabes, que tienes, que eres, dónde estás), no pantallas: contraseña y pregunta secreta son un solo factor. El push se vence por cansancio (MFA fatigue); la llave FIDO2 hay que tocarla en el equipo donde se entra y solo firma para la web de verdad, así que resiste al phishing. El SMS no es la salida: con él no llegan avisos que aprobar, pero se desvía a otro móvil (SIM swapping) o se teclea en una web falsa; solo cambia el ataque | El cajero: la tarjeta la tienes, el PIN lo sabes, y el ladrón necesita dos robos distintos. Cuando vuelve, una tarjeta que en un cajero falso no funciona | «Dos cosas que sabes o que tienes: un solo factor» · «MFA fatigue: llave FIDO2; el SMS solo cambia el ataque» |
| 5 | PAM. Las credenciales con privilegio viven en una bóveda: nadie las sabe y rotan solas (password vaulting). El privilegio se presta solo durante la ventana aprobada (just-in-time), con una credencial que caduca al acabar (ephemeral credentials); después se retira y la contraseña cambia | El armario de llaves de la garita: nadie se lleva una llave a casa, queda apuntado quién la usa, se presta para el trabajo y al devolverla se cambia la cerradura | «Password vaulting: nadie sabe la clave y rota sola» · «JIT: privilegio solo en la ventana aprobada» |

**Escenas:** once, en cinco capítulos (La contraseña buena · Altas, cambios y bajas · Entrar en casa ajena · Demostrar
que eres tú · Las llaves maestras). Como en V1, el cierre vive dentro del último capítulo de contenido, así que su
mensaje va en s10, no en s11.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «La contraseña buena» | I La contraseña buena | 44 | La ficha de la 01:52 del SIEM, grande: «4-9 · 01:52 · logon `4624` de `svc_tosreport` desde `ADM-WS-07` en `srv-tc-app03`», con un sello verde «contraseña correcta · adelante»; debajo, en rosa, «¿era quien decía ser?». La ficha se atenúa y entra el título «Identidad y acceso», con «IAM · identity and access management» debajo, y la promesa en tres chips: «quién entra · cómo lo demuestra · hasta dónde llega». Dos preguntas grandes, una cada vez: «¿quién eres?» (authentication) y «¿qué puedes hacer?» (authorization). La ruta del vídeo, cuatro paradas con icono: altas y bajas, casa ajena, segundo factor, llaves maestras | La promesa en los primeros 10 s y el puente con V5; identidad frente a permiso · `logon, title, promise, two-q, route` |
| s02-creep «La acreditación que solo suma» | II Altas, cambios y bajas | 50 | El ciclo en un anillo: alta · cambio · baja (joiner · mover · leaver); se ilumina «cambio» y se atenúa lo demás. «19-10 · revisión trimestral de accesos». La ficha de `c.navarro`: Atención a navieras (2021), Facturación (2023), Comunicación (2025). Su acreditación con 11 puertas: 4 en cian («de su puesto») y 7 en ámbar («de puestos anteriores»); se amplía una, «facturas a navieras · emitir», con la etiqueta «nadie lo decidió». Nombre PERMISSION CREEP. La lista de la revisión: su responsable de Comunicación confirma 4; las 7 sin confirmar se desvanecen con «no confirmado · retirado». Nombres ATTESTATION y LEAST PRIVILEGE | Cada cambio de puesto suma y nadie quita; la revisión periódica retira lo que nadie confirma · `cycle, mover, doors, creep, review, removed` |
| s03-leaver «Se jubila el viernes» | II | 48 | El anillo, ahora con «baja» iluminada. La ficha de `o.virta`, de Importación (la oficina que trata con aduanas): «se jubila el viernes 23-10». Pregunta para pensar, con dos botones: «borrar» y «deshabilitar». La respuesta por pasos: la acreditación pasa a «deshabilitada · 23-10 · fin de turno»; la taquilla, precintada: «buzón · archivos · registros · se conservan»; «borrar: cuando lo diga la política de retención». «Borrar hoy», tachado: «sin vuelta atrás». Nombre DEPROVISIONING | Deshabilitar el mismo día y borrar después · `leaver, choice, same-day, locker, retention, deprov` · **think** |
| s04-saml «Un pase firmado por tu casa» | III Entrar en casa ajena | 54 | Diagrama de secuencia con tres carriles: «navegador · personal del puerto», «plataforma aduanera · el socio (SP)» e «IdP · Autoridad Portuaria de Halden» (sin nombres de host). Cada paso se ilumina al compás de la voz y los anteriores se atenúan: abrir la plataforma; «no te conozco: que responda tu casa» y la redirección al IdP; la contraseña, solo en el carril del IdP, con un candado «no sale de casa» (el carril enseña solo «contraseña»: ningún segundo factor en el IdP de Halden en todo el vídeo); el pase: «quién: cuenta del puerto · para: plataforma aduanera · válido: 5 min · firma: IdP de Halden»; el navegador lo lleva al socio, que comprueba la firma contra una línea discontinua «confianza acordada antes» y abre. Nombres SAML (aserción), FEDERATION y SSO («una vez en casa, muchas webs»). Remate: la cuenta de `o.virta` (Importación, usaba esta plataforma), deshabilitada; el IdP ya no firma pases para esa cuenta y el socio dice «acceso denegado» sin tocar nada allí | El socio se fía de la firma de tu casa y nunca ve la contraseña; deshabilitar en casa corta fuera · `open, redirect, home, assertion, verify, federation, dies` |
| s05-oauth «Una nota para recoger un paquete» | III | 54 | El planificador de atraques de un proveedor externo pide «usuario y contraseña del puerto» para leer el calendario de atraques. Mensaje interceptado. La casilla de contraseña, tachada: «con tu contraseña: correo · archivos · todo · y solo se corta cambiándola». La secuencia OAuth, con el mismo estilo que s04 (app · IdP de Halden · calendario): la app te manda a casa; pantalla de consentimiento «Planificador de atraques quiere: leer el calendario de atraques · Permitir / Rechazar»; a la app le llega un permiso, no la contraseña: `alcance: calendario.leer` · `caduca: 60 min`; lee el calendario (verde) e intenta el correo: «fuera de alcance» (rosa); botón «retirar permiso». Viñeta de la imagen: «autorizo a mi vecina a recoger el paquete de hoy». Nombre OAUTH: «autoriza y delega · no autentica» | Un permiso con alcance y caducidad, sin contraseña, que se retira sin tocarla · `app, crossed, consent, token, scope, revoke, authz` · **intercept** |
| s06-cual «¿Quién eres o qué puede hacer?» | III | 32 | Tres frases de escenario caen y se enganchan a su nombre, con los iconos de las imágenes: «entrar en la web del socio con tu cuenta» (el pase): SAML; «una app lee tu calendario sin tu contraseña» (la nota): OAuth; «Iniciar sesión con…» (la nota con una ficha de identidad encima): OPENID CONNECT. Debajo, el directorio detrás del IdP: «consultar el directorio de casa: LDAP», que luego se atenúa. Fila final: «SAML: quién eres, para entrar · OAuth: qué puede hacer una app por ti · OIDC: OAuth más quién eres» | Los tres nombres que el examen mezcla a propósito · `saml-q, oauth-q, oidc, ldap, sum` |
| s07-factors «Tarjeta y PIN» | IV Demostrar que eres tú | 46 | Un inicio de sesión con «contraseña» y «pregunta secreta: ¿cómo se llamaba tu primera mascota?». Mensaje interceptado. Cuatro columnas: algo que sabes (contraseña, PIN, pregunta), algo que tienes (token, app de códigos, llave de seguridad, tarjeta inteligente), algo que eres (huella, cara, iris) y dónde estás (ubicación, red). El cajero: la tarjeta cae en «tienes» y el PIN en «sabes»: «dos robos distintos». La contraseña y la pregunta caen las dos en «sabes»: «una llamada con engaño se lleva las dos · 1 factor». Un token y una app de códigos, las dos en «tienes»: «1 factor». Rótulo MFA: «tipos distintos, no pantallas» | MFA cuenta tipos de prueba, no pasos · `types, atm, two-thefts, same-type, one-factor` · **intercept** |
| s08-fatigue «Avisos sin parar» | IV | 54 | Un móvil simulado («simulación · sin fecha», reloj 00:47) y una franja: «alguien ya tiene tu contraseña». Avisos que se apilan: «¿Estás iniciando sesión? · Aprobar / Rechazar», contador de 1 a 20 y el pulgar que se acerca a «Aprobar». Nombre MFA FATIGUE · push bombing. Pregunta para pensar. La respuesta en dos columnas: SMS, tachado («se desvía a otro móvil: SIM swapping» · «se teclea en una web falsa»); llave FIDO2 («hay que tocarla, en el equipo donde se entra» · «solo firma para la web de verdad»). La web parecida de V1 s11 (`haldenp0rt.example`; nunca se enseña el host real del IdP): la llave no firma (en voz, «no firma para esa web»). Vuelve la imagen: una tarjeta que en un cajero falso no funciona. Rótulo «resistente al phishing» | El push se vence por cansancio; la llave FIDO2 no tiene nada que aprobar desde lejos y está atada a la web de verdad · `premise, pushes, fatigue, sms, key, origin` · **think** |
| s09-vault «El armario de llaves» | V Las llaves maestras | 48 | La lista de mejoras de V5 s09 con una fila resaltada: «cuentas de servicio en gestor de contraseñas con rotación · Sistemas · 31-10», y un sello «27-10 · hecho». La imagen: el armario de llaves de la garita, con su registro. La consola de la bóveda: `svc_tosreport`, `svc_edi` «y el resto de cuentas de servicio» entran junto a «administradores del dominio · ya estaban»; columna «¿quién la sabe?»: «nadie»; «rotación: cada 24 h y cada vez que una persona la retira»; registro de accesos. Barra de comparación: «septiembre: hasta que alguien se diera cuenta», con «4-9 · 10:30» en pequeño debajo, frente a «ahora: 24 h como mucho, aunque nadie se dé cuenta». Vuelve la ficha de la 01:52 con `4672 · privilegios especiales` ampliado y «retirados · para informes no hacían falta». Nombres PAM y PASSWORD VAULTING | Las credenciales con privilegio viven en una bóveda: nadie las sabe y rotan solas · `improvement, cabinet, vault, nobody, rotate, before-after, least` |
| s10-jit «Solo durante la ventana» | V | 52 | Primero, el mensaje interceptado. Después, lo que propone: un reloj de 24 h con «administrador del dominio · fijo» en rosa todo el día, rotulado «sin JIT · lo que propone» (no es el estado del puerto: en Halden los administradores del dominio ya se prestan por ventana, sp4m8q7 y s09). La consola de la bóveda: solicitud de «L. Ferrer · Infraestructura»: «administrador del dominio · motivo: cambio aprobado · ventana: 28-10 · 22:00–23:00»; «aprueba: R. Salas · jefe de sistemas». El préstamo: «credencial válida hasta las 23:00 · sesión grabada · cuenta de administración, separada de la diaria». Cuenta atrás; a las 23:00, «privilegio retirado · contraseña rotada». Una copia de la credencial a las 23:05: «ya no sirve». Vuelve el armario: se presta la llave para el trabajo y al devolverla se cambia la cerradura. Nombres JUST-IN-TIME PERMISSIONS y EPHEMERAL CREDENTIALS | El privilegio existe solo durante la ventana aprobada · `standing, request, approve, checkout, clock, revoked, copy` · **intercept** |
| s11-recap «Tres reglas» | V | 38 | Tres tarjetas de reglas, una cada vez; tarjeta final Alertópolis: «Ahora te toca: las preguntas de la lección» (sp4m8, 8 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (objetivo 4.6), una por escena en s02–s05 y s07–s10; ninguna en s01, s06 ni el cierre:
  - «Permission creep: least privilege y attestation» (s02, 47)
  - «Baja: deshabilitar el mismo día, borrar después» (s03, 47)
  - «Web del socio con tu cuenta: SAML y federation» (s04, 46)
  - «OAuth autoriza y delega; no autentica» (s05, 37)
  - «Dos cosas que sabes o que tienes: un solo factor» (s07, 48)
  - «MFA fatigue: llave FIDO2; el SMS solo cambia el ataque» (s08, 54)
  - «Password vaulting: nadie sabe la clave y rota sola» (s09, 50)
  - «JIT: privilegio solo en la ventana aprobada» (s10, 43)
- **Think prompts** (`holdMs` 4500):
  - «Se jubila el viernes. ¿Borrar o deshabilitar?» (s03, 45). Respuesta: deshabilitar, y ese mismo día; borrar más
    tarde, porque el buzón, los archivos y los registros pueden hacer falta y borrar no tiene vuelta atrás.
  - «Avisos sin parar. ¿Códigos SMS o llave FIDO2?» (s08, 45). Respuesta: la llave, porque hay que tocarla en el equipo
    donde se entra y solo firma para la web de verdad; el SMS quita los avisos, pero solo cambia el ataque (se desvía o
    se teclea en una web falsa).
- **Mensajes interceptados** (SILENT PAGER, uno por capítulo en III, IV y V; ninguno en el cierre):
  - s05: «Dale tu contraseña a esa app del calendario. Va más rápido.» (59). El error que corrige la narradora: dar la
    contraseña a una app de terceros. Con ella la app tiene tu cuenta entera y solo se le quita cambiándola; con OAuth
    recibe un permiso para una sola cosa, que caduca y se retira sin tocar la contraseña.
  - s07: «¿Contraseña y pregunta secreta? Dos factores. Qué tranquilidad.» (63). El error: contar pantallas en vez de
    tipos. Las dos son algo que sabes, y una sola llamada con engaño se lleva las dos: un solo factor.
  - s10: «Admin fijo y listo. Pedir permiso cada vez es un rollo.» (55). El error: dejar el privilegio puesto por
    comodidad. Un administrador fijo lo es las 24 horas, y su contraseña robada sirve cualquier noche; con JIT el
    privilegio solo existe durante la ventana aprobada y la credencial caduca al acabar.
- **Cierre:** tres reglas y una sola tarea.
  1. Cada cambio de puesto quita además de dar, y quien se va queda deshabilitado ese mismo día.
  2. Tu contraseña solo la ve tu casa, con un segundo factor de otro tipo: al socio le llega un pase firmado, y a la
     app, un permiso con límite.
  3. Nadie guarda las llaves maestras: la bóveda las cambia sola y solo las presta durante la ventana.

  Tarea: las 8 preguntas de la lección sp4m8.

**Se queda fuera** (está en la lección, que quien ve el vídeo ya ha leído, porque va al final):
- Los cinco modelos de control de acceso (MAC, DAC, RBAC, rule-based, ABAC) y las time-of-day restrictions
  (`sp4-part4.ts:403–443`; preguntas sp4m8q3 y q4; tarjeta fcp427). Es una taxonomía por «quién decide», y la sirven
  mejor la tabla, la tarjeta y las preguntas; meterla subía a 6–7 conceptos. El vídeo solo usa least privilege (s02).
- Contraseñas: longitud frente a complejidad, listas de contraseñas filtradas, sin caducidad forzada, gestores de
  contraseñas y passwordless (`:447`; pregunta sp4m8q6; tarjeta fcp429).
- Identity proofing, el primer paso del alta (`:340`); el anillo de s02 dice «alta», pero no lo explica.
- LDAPS, la interoperabilidad y el riesgo de concentrar todo en un solo inicio de sesión (`:360`, tabla `:363–392`); de
  SSO solo queda que ese inicio de sesión debe llevar segundo factor (s04, como norma: el IdP de Halden no lo enseña).
- De MFA: biometría y ubicación salen solo como ejemplos en las columnas de s07; SIM swapping, solo en pantalla y con
  una frase llana en s08 (`:447`).
- De PAM: la cuenta de administración separada de la diaria y la grabación de sesión salen solo en pantalla (s10).
- El párrafo final, puente a la automatización del objetivo 4.7 (`:471–473`).

**Canon nuevo que fija V6** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-10-19 (lunes): la revisión trimestral de accesos de octubre.** Es la práctica que la pregunta sp4m8q1 ya da
  como habitual en Halden (cada responsable recibe la lista de su equipo y confirma o retira), así que el vídeo no dice
  que sea la primera. Caso en pantalla: `c.navarro` (**nueva**), de Comunicación; antes, Atención a navieras (2021) y
  Facturación (2023). 11 permisos, 4 de su puesto; su responsable confirma los 4 y se retiran los 7 restantes, entre
  ellos «facturas a navieras · emitir». «Nadie lo decidió»: no se culpa a nadie.
- **2026-10-23 (viernes): se jubila `o.virta`** (**nuevo**), de Importación (la oficina que trata con aduanas, el
  *import desk* de `labs-sp2.ts:146`), así que usaba la plataforma aduanera del socio. Su cuenta se deshabilita ese mismo día, al
  terminar su turno; buzón, archivos y registros se conservan hasta que la política de retención permita borrarlos.
  Es una baja sin conflicto ni sospecha (el check de la lección, `:345`, usa un despido tras una disputa: el vídeo no).
- **Federación y OAuth, sin fecha**, como en la lección: el personal entra en la plataforma aduanera del socio con su
  cuenta del puerto por SAML (`:332`, `:360`, sp4m8q8), con una aserción válida 5 minutos; el planificador de atraques
  de un proveedor externo lee el calendario de atraques con un permiso `calendario.leer` de 60 minutos (`:396`). Sin
  nombres de host ni dominio para el IdP o el socio (el registro ya tiene tres dominios públicos en conflicto, §5.2).
- **La demo de push es hipotética**: «tu móvil», reloj 00:04 (la voz dice «a medianoche»), sin fecha. No es un hecho del caso. La web falsa es
  `haldenp0rt.example`, el ejemplo de dominio parecido que ya enseña V1 s11.
- **2026-10-27 (martes): la mejora de V5 se cumple antes de plazo** («cuentas de servicio en gestor de contraseñas con
  rotación · Sistemas · 31-10»). Las cuentas de servicio (`svc_tosreport`, `svc_edi` y el resto) entran en la bóveda
  de Sistemas, que **ya guardaba** las credenciales de administrador del dominio (sp4m8q7 lo da como práctica del
  puerto). Nadie conoce sus contraseñas; rotan cada 24 h y cada vez que una persona la devuelve (no al sacarla: así lo
  dice sp4m8q7, «rotated automatically the moment the session ends»). A `svc_tosreport` se le retiran los
  privilegios especiales (el `4672` de la 01:52, que el SIEM ya enseña en pantalla): para los informes no hacían falta
  (**deducción nueva**). La contraseña robada en septiembre sirvió hasta que alguien se dio cuenta y la cambió a mano,
  el 4-9 a las 10:30 (V5); sin eso habría seguido valiendo. Con la bóveda dura 24 h como mucho, aunque nadie se dé
  cuenta: la bóveda le pone un límite, no dice que hubiera parado la 01:52.
- **2026-10-28 (miércoles), 22:00–23:00: un préstamo just-in-time.** L. Ferrer (Infraestructura, ya en el registro) pide
  ser administrador del dominio para un cambio aprobado, sin número de cambio; aprueba R. Salas (jefe de sistemas, ya en
  el registro). Credencial válida solo esa hora, sesión grabada, cuenta de administración separada de la diaria. A las
  23:00 se retira el privilegio y la contraseña rota; una copia a las 23:05 ya no sirve.
- **Comprobado contra la cronología:** ninguna fecha nueva choca con las del registro ni con las de V5 (11-9, 18-9, 25-9,
  30-9, 15-10, 31-10), V5b (2-10, 5-10, 8-10, 9-10, 13-10, 15-10, 16-10) y V10 (noche del 20 al 21-10, MFA en el
  proveedor de identidad · Sistemas · 30-11). Días de la semana comprobados con Node. `c.navarro` y `o.virta` no
  existen en el repo y no se parecen a las cuentas del password spraying (`a.berg`, `j.solheim`, `m.lund`,
  `k.nyborg`, `r.haugen`).
- **El IdP de Halden no enseña segundo factor en ningún momento del vídeo.** El 21-10 solo pedía la contraseña (V10) y
  la MFA llega el 30-11; V6 no lo contradice ni se adelanta: el segundo factor sale como norma de la lección (s04) y en
  la demo hipotética del móvil (s07–s08).

**No se toca:**
- El dosier del jefe de sp4 (la IP del ASN de NULL CIPHER, «GH es una sola operación», la firma «GH») ni quién es
  GLASS HARBOR.
- **Ningún contratista** en una baja, en una cuenta que sigue viva o en un privilegio que no caduca, ni la expresión
  «acceso perpetuo»: es el final de sp5 («un contratista con acceso perpetuo», `sections.ts:125`). Los contratistas de
  fondo siguen neutros, y el vídeo no usa el ejemplo de horario de obra de la lección.
- El password spraying del 21-10 (V10, `LOGIN OK user=r.haugen`): es de su ficha. Ningún reloj del vídeo marca las
  03:xx y la demo de push no tiene fecha.
- Ningún segundo factor en el IdP de Halden: el carril del IdP de s04 enseña solo «contraseña» (ver «Canon nuevo»).
- No se dice que el segundo factor, la bóveda o la rotación habrían parado la 01:52: era una cuenta de servicio, sin
  segundo factor, y la contraseña se usó unas diez horas después del robo.
- Lucía no sale en ninguna escena de identidad (ni en los pases, ni en la app, ni en el móvil): V5 ya gastó «Despide a
  Lucía».
- `svc_edi` sale solo como una cuenta de servicio más, sin nada que la relacione con el aviso de ejemplo del SIEM
  (`siem/src/data/s04-enrich.ts`).
- La ruta de salida de los 38 GB, que sigue siendo un hueco abierto.
- No se culpa a nadie: ni a `c.navarro` ni a sus responsables por los permisos acumulados, ni a quien dio los
  privilegios especiales a `svc_tosreport`.

### V7 · s2m5 · Cápsula · «Del comando al TTP: ATT&CK y la Pyramid of Pain»

> Aprobada por Lidia el 2026-10-01 con los ajustes de abajo (rama `video-attack-piramide`, desde `main`). Lidia pidió
> empezar antes de que se fusionara V5b: su rama solo toca su carpeta y su propia sección de este plan, así que las
> dos no se pisan. La versión vigente de escenas y guion será `video/attack-piramide/storyboard.json` +
> `narration.json`; qué se quedó fuera, en `video/attack-piramide/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-03**: YouTube `mRNyVVrRujw` (resubido el 2026-10-16 con el máster suave; la primera
> subida fue `XCOAc7tlPTE`, con el máster de −14,1 LUFS), 3:59, 6 escenas, 4 tarjetas, 1 pregunta, 1 mensaje
> de GLASS VIPER con la voz de V3, voz de Lidia (una frase recortada de sus propias tomas: a s04-02 se le pegaba el
> arranque abandonado de s04-03), música de V4, −14,1 LUFS. En la lección s2m5, entre el párrafo de la escalera de
> abstracción y el primer check del árbol. La grabación quedó al 93 % del estimado (V5b, 85 %). El canon nuevo está en
> `docs/superpowers/canon/velvet-cicada.md` §7.
>
> **Ajustes al abrirla** (ya incluidos abajo):
> - s03 y s04 acababan en la frase de su tarjeta, y la tarjeta necesita ~5 s de escena detrás: s03 cierra el capítulo
>   I con un «o sea, que…» (cue `wrap`) y s04 responde al mensaje después de la tarjeta (cue `reply`).
> - s01 pasa a `tree, title, promise, bridge`, para que el título caiga antes de los 12 s.
> - La muestra del sandbox con el mismo `9f3a2c...e1` crea la misma tarea `WindowsUpdateCheck` (`src/data/s3.ts:338`):
>   en s05 el segundo tono dice «nombre y carpeta del ejecutable», nunca «artefactos» en general, y la voz, «el nombre
>   y la carpeta del programa».
> - Duración con el ritmo real de Lidia (V5b: 557 palabras, 4:14 estimado, 3:36 grabado, un 85 %): guion de ~545–560
>   palabras, estimado ~4:05–4:15, real ~3:35–3:45.
>
> Sobre el esbozo del plan (§5): se mantiene el árbol mapeado en directo y cada indicador subiendo por la pirámide. Lo
> nuevo es cómo trata el choque del hash del registro (§5, punto 1), que resuelve **solo en parte** (nombre, ruta y
> hash; siguen abiertos el nombre `VC_Loader_v1.dll` del Lab 3B y el punto 11): el `4c81...b3` del árbol y el
> `9f3a...e1` de E7 salen juntos, como otro binario en el mismo equipo que habla con el mismo dominio, y son la prueba
> de la base de la pirámide (ver `V7-s2m5-decisiones.md`). No hace falta ningún ajuste por el validador: 4 tarjetas en
> 6 escenas, una por escena de s02 a s05 y ninguna en el cierre.
>
> Revisada el 2026-10-01 con los arreglos de la revisión de exactitud (`revision-gcti.md`, V7 y «Entre fichas» 1):
> en s05 solo el hash es «la ropa»; las dos compilaciones se dicen con cautela; sub-techniques en pantalla; `certutil`
> en Tools; la regla recorre toda la cadena.

- **Carpeta:** `attack-piramide` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) ·
  objetivo GCTI **Intrusion Analysis** (dominio del curso de S2, `src/data/course-gcti.ts:32`, y de todas las
  preguntas de s2m5) · adversario GLASS VIPER, un mensaje interceptado · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V3
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`,
  `video/diamond-e7/narration.json:6`) · música de V4 y V5 (`Go On Going - Stayloose.mp3`).
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "gcti"`, `"adversary": "GLASS VIPER"`, `"lesson": "s2m5"`,
  la música de arriba y `"tags"` para YouTube (MITRE ATT&CK, Pyramid of Pain, pirámide del dolor, TTP, tácticas
  técnicas y procedimientos, threat intelligence, inteligencia de amenazas, GCTI, detección, SOC). Título de YouTube:
  «Del comando al TTP: ATT&CK y la Pyramid of Pain | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensaje con `intercept.holdMs` 3500.
- **Duración:** suma de `s` **218 s**; guion de ~545–560 palabras, estimado de `build-timeline --estimate`
  ~4:05–4:15 y real ~3:35–3:45 con la voz de Lidia (V5b grabó al 85 % de su estimado). `wordBudget` a 2,7 palabras/s: 65, 124, 86, 108, 140 y 65.
- **Inserción:** en `src/data/s2.ts`, lección s2m5, entre el párrafo «Practica la **escalera de abstracción**…»
  (`:1177-1180`) y el primer check («Given THIS process tree…», `:1181`), como bloque `youtube`:
  `{ t: 'video', title, youtube: '<id>', poster: 'videos/attack-piramide-poster.png', transcript: 'videos/attack-piramide-transcript.txt' }`.
  Igual que V3 en s2m3: el vídeo va justo antes de los checks que preguntan por los mismos datos (el hash como la
  inversión más débil, el comando como procedure). Se fija en la suite `lesson videos` de `src/data/content.test.ts`,
  junto a los de V3, V4 y V5 (`:270-274`).
- **Enfoque («dos fotos del mismo equipo»):** después de la alerta de E7 (V3), Meridian reconstruye cómo empezó todo en
  la estación de ingeniería de propulsión, y el EDR guardaba el árbol de procesos de la mañana del 2 de marzo, el de
  la lección. Primero se le pone nombre a cada rama con ATT&CK (tactic, technique, procedure) y después cada indicador
  sube a su peldaño de la pirámide. GLASS VIPER propone el atajo de siempre, bloquear su hash, y la segunda foto del
  mismo equipo, la del 5 de marzo que ya enseñó V3, le quita la razón: otro binario, con otro hash (la ropa) y otro
  nombre y otra carpeta (el acento), que habla con el mismo dominio. La salida es la regla de comportamiento de la
  propia lección. Una frase de puente resume V3 para quien
  no lo vio: el 5 de marzo, de madrugada, ese equipo llamó a un dominio que nadie conocía.
- **Lo que se lee no se deletrea:** equipo, rutas, hashes, dominio, nombre de la tarea e identificadores de técnica
  (`T1053.005`…) van en pantalla; la voz dice qué son («el equipo de ingeniería», «un nombre que imita una
  actualización de Windows», «la técnica de la tarea programada»). Ninguna excepción. La voz no nombra VELVET CICADA:
  dice «el atacante» o GLASS VIPER, nombre de seguimiento del implante y de quien lo usa, como en V3.

**Conceptos (2) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La escalera de ATT&CK. La tactic es el porqué del paso (Persistence: poder volver); la technique, el cómo general, que usan muchos (`T1053` Scheduled Task/Job, con su sub-technique `.005` Scheduled Task; la voz dice «la técnica»); la procedure, cómo lo hace exactamente este actor (el comando, con su nombre de tarea disfrazado). Los números de técnica son un idioma común: el mismo número significa lo mismo para tu SOC, tu proveedor y un informe público | La llave escondida. El porqué es volver a entrar en la casa; una manera es dejarse una llave (otra sería una ventana mal cerrada: otra técnica, el mismo porqué); la suya es una copia en la maceta del rellano con una etiqueta que pone «revisión del gas» | «Procedure: el comando exacto de este actor» · «Persistence es una tactic: el porqué, no el cómo» |
| 2 | La Pyramid of Pain ordena los indicadores por lo que le cuesta al adversario cambiarlos: el hash, abajo del todo (otra compilación y ya es otro); el dominio, algo más arriba; los artefactos, como el nombre de la tarea o la ruta y el nombre del ejecutable, en medio (cambiarlos le cuesta más trabajo); las herramientas, más arriba; los comportamientos (TTPs), en la cima. Decisión práctica: invertir arriba, en una regla de comportamiento que le da igual el binario y su nombre | Reconocer a alguien por la ropa (se la cambia en un minuto), por el acento (le cuesta, pero lo disimula; es la imagen que V3 usó para el patrón del named pipe) o por la forma de andar (tendría que aprender a andar otra vez) | «Pyramid of Pain: cuanto más arriba, más le duele» · «Detecta el comportamiento: sobrevive a recompilar» |

**Escenas:** seis, en tres capítulos (El árbol · La pirámide · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Un árbol, dos mapas» | I El árbol | 24 | El árbol de procesos de la lección se dibuja rama a rama, atenuado, con la cabecera `ENG-WS-041 · 02-03-2026 · 09:44`. A sus lados se abren dos mapas vacíos: la matriz de ATT&CK (columnas de tácticas) y la pirámide de seis peldaños, en gris. Título. La promesa, en una línea: «ponerle nombre a cada rama · elegir la detección que le duele». El puente, en una tira con la ficha de E7 de V3: «05-03-2026 · 02:13 UTC · beacon a `update-svc-cdn.com` · dominio desconocido» y «después de la alerta: ¿cómo empezó? 02-03» | La promesa en los primeros 10 s (casi tres días con el atacante dentro; qué sabrás hacer; ATT&CK y la Pyramid of Pain) y el puente con V3 · `tree, title, promise, bridge` |
| s02-escalera «Porqué, cómo y cómo exactamente» | I | 46 | Se amplía la rama `schtasks.exe /create /tn WindowsUpdateCheck /sc onlogon` y el resto del árbol se atenúa; debajo, en llano: «que el programa vuelva a arrancar en cada inicio de sesión». Viñeta de la llave: un rellano, una maceta, una llave con la etiqueta «revisión del gas». Escalera de tres peldaños que se construye al compás de la voz, de arriba abajo: TACTIC `Persistence` («el porqué: poder volver»); «TECHNIQUE · `T1053` Scheduled Task/Job · sub-technique `.005` Scheduled Task» («el cómo · lo usan muchos»; la voz dice «la técnica»), con una ventana entornada atenuada al lado («otra técnica, el mismo porqué»); PROCEDURE, el comando entero («así lo hace este»). Al final se resaltan juntos `WindowsUpdateCheck` y la etiqueta «revisión del gas»: el disfraz es parte de la procedure. La tarjeta, con la escalera ya completa | Tactic, technique y procedure en una sola rama; el comando exacto es la procedure, no la técnica · `zoom-task, key, tactic, technique, other-way, procedure, disguise` |
| s03-ramas «El resto del árbol» | I | 32 | El árbol entero vuelve y las otras ramas se encienden una a una; la anterior se atenúa al pasar a la siguiente: `powershell.exe -nop -w hidden -enc SQBFAFgAKA...` con «`T1059` Command and Scripting Interpreter · sub-technique `.001` PowerShell» · Execution; `wcssvc.exe -decode a.txt payload.bin` con «`T1140` Deobfuscate/Decode Files or Information» (technique, sin sub-technique) · Defense Evasion, y al lado la cabecera del ejecutable, `OriginalFileName: CertUtil.exe`, con el nombre en disco tachado como disfraz; la línea de la conexión TLS de `winhlp.exe` a `update-svc-cdn.com:443` con «`T1071` Application Layer Protocol · sub-technique `.001` Web Protocols» · Command and Control. Las etiquetas siguen el formato de s02 (technique y, debajo, su sub-technique); la voz dice «técnica». Chip «idioma común»: tres rótulos genéricos (tu SOC, tu proveedor, un informe público) leen el mismo `T1053.005`. Al final, las cuatro tácticas en fila (Execution, Defense Evasion, Persistence, Command and Control) y la tarjeta, con el árbol ya atenuado. Cierre del capítulo, con el «o sea, que…»: la escalera de s02 junto a la fila de tácticas | Todo el árbol en ATT&CK; los números de técnica son un idioma común; las tácticas son los porqués · `branch-ps, branch-decode, real-name, branch-c2, common, tactics, wrap` |
| s04-piramide «Lo que le duele cambiar» | II La pirámide | 40 | Mensaje interceptado. La pirámide de la lección, de abajo arriba: Hash values · Trivial; IP addresses · Easy; Domain names · Simple; Network/Host artifacts · Annoying; Tools · Challenging; TTPs · Tough. A la izquierda, la viñeta de la persona, alineada con la base, el medio y la cima: la ropa, el acento, la forma de andar. Los indicadores del árbol suben uno a uno a su peldaño y se amplía el que nombra la voz: `4c81...b3` a Hash values; `update-svc-cdn.com` a Domain names; `WindowsUpdateCheck` y la ruta `C:\ProgramData\winhlp.exe` a Host artifacts; `wcssvc.exe (CertUtil)` a Tools; las cuatro etiquetas de técnica (`T1059.001`, `T1140`, `T1053.005`, `T1071.001`) a TTPs, arriba del todo, mientras el dominio de la línea de la conexión se queda en Domain names, como en la lección. Solo IP addresses queda en gris, porque el árbol no trae ninguna IP; la voz no lo comenta, ni dice que falte nada en ningún peldaño. La tarjeta, con la pirámide ya quieta. Después, la respuesta al mensaje: el hash resaltado en la base y «antes de bloquear nada, mira cuánto le cuesta cambiarlo» | La pirámide ordena por lo que le cuesta al adversario cambiar cada cosa; cada indicador del árbol en su peldaño (la ruta y el nombre, con el acento); lo que ATT&CK nombra como técnica vive arriba · `pyramid, person, hash-up, domain-up, artifact-up, tool-up, ttp-up, reply` · **intercept** |
| s05-otra-ropa «Tres días después» | II | 52 | Dos fotos del mismo equipo, lado a lado. Izquierda, «02-03-2026 · 09:44»: `C:\ProgramData\winhlp.exe` · `SHA-256 4c81...b3`. Derecha, «05-03-2026 · 02:11 UTC», las líneas del EDR de V3, solo ruta y hash (sin el campo `signed`): `C:\ProgramData\UpdSvc\updsvc.exe` · `sha256=9f3a...e1`, y debajo `update-svc-cdn.com:443`. Un chip «regla: hash `4c81...b3`» recorre la foto de la derecha y se queda en «0 coincidencias». Tres tonos, al compás de la voz: en ámbar, **solo el hash**, con la etiqueta «la ropa»; en un segundo tono, más apagado, el nombre y la carpeta, con la etiqueta «nombre y carpeta del ejecutable: también cambiaron, con más trabajo» (el acento de s04; la voz dice «el nombre y la carpeta del programa», nunca «los artefactos», porque la muestra del sandbox con el mismo hash crea la misma tarea `WindowsUpdateCheck`, `src/data/s3.ts:338`); en cian lo que sigue igual, el dominio, «de momento». En voz, con cautela: «otro binario, que habla con el mismo dominio. Todo apunta a otra compilación del mismo programa», y la imagen: «cambió de ropa y disimuló el acento. Pero cambiar cómo anda le costaría mucho más» (tras la revisión de exactitud del guion: V3 llamó acento a lo que sobrevive a recompilar, y del 5-3 no se ve ni PowerShell ni la tarea, así que no se dice que «anda igual»). Pregunta para pensar. La regla de la lección, en grande: «PowerShell lanzado por explorer crea una tarea programada no inventariada». Se prueba sobre la foto del 2 de marzo: la animación recorre la cadena entera, de `explorer.exe` a `powershell.exe`, `wcssvc.exe`, `winhlp.exe` y `schtasks.exe`, y solo entonces salta en la línea de la tarea, `09:44:20`, sin mirar ningún hash; la voz dice «en la cadena que arranca ese PowerShell». En la viñeta de s04 se ilumina la forma de andar, en la cima. La tarjeta, con las fotos ya atenuadas | Otro binario, otro hash: la regla por hash no ve la segunda foto; el nombre y la carpeta también cambiaron, con más trabajo; lo que dura es la regla de comportamiento sobre toda la cadena · `two-photos, zero-hits, ropa, accent, same-domain, rule, chain, retro-hit, walk` · **think** |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas; tarjeta final Alertópolis: «Ahora te toca: las preguntas de la lección» (s2m5, 10 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (dominio Intrusion Analysis), una por escena de s02 a s05:
  - «Procedure: el comando exacto de este actor» (s02) (42)
  - «Persistence es una tactic: el porqué, no el cómo» (s03) (48)
  - «Pyramid of Pain: cuanto más arriba, más le duele» (s04) (48)
  - «Detecta el comportamiento: sobrevive a recompilar» (s05) (49)
- **Think prompt:** «¿Añades el hash nuevo o vigilas la conducta?» (s05) (44). Respuesta: la conducta, porque el hash
  nuevo caduca con la siguiente compilación, y la regla de comportamiento habría saltado el 2 de marzo sin conocer
  ningún hash.
- **Mensaje interceptado** (s04): «Bloquea mi hash. Así ya no me volverás a ver.» (45). El error concreto que la
  narradora corrige: creer que bloquear el hash lo para. Lo responde en s04 («antes de bloquear nada, mira cuánto le
  cuesta cambiar eso») y lo remata en s05, con la ironía en el marco: tenía razón a su manera, con esa regla ya no le
  ves, porque el 5 de marzo lleva otro hash.
- **Cierre:** tres reglas (el comando exacto es la procedure, la técnica es el cómo y la táctica, el porqué; el hash
  está en la base de la pirámide y caduca con la siguiente compilación, y los nombres y las rutas, un poco más arriba,
  también se cambian con algo más de trabajo; invierte arriba, en una regla que no mira ni la ropa ni el acento, sino
  cómo anda) y una sola tarea: las preguntas de la lección, que además practican lo que el vídeo deja fuera
  (el heatmap y lo que no sale en la ficha de un grupo).

**Se queda fuera** (lo cuenta la lección y lo preguntan sus preguntas):
- ATT&CK como mapa de cobertura: el heatmap de las técnicas de tu amenaza prioritaria frente a lo que detectas, y el
  «technique bingo» (`src/data/s2.ts:1115`, `:1123` y el final de `:1179`; s2m5q4).
- ATT&CK describe, no predice ni es exhaustivo: que una técnica no salga en la ficha de un grupo no quiere decir que no
  la use (`:1123`; s2m5q5 y s2m5q10).
- Emulación y estructura de informes (`:1116-1117`).
- La diferencia entre technique y sub-technique: sale en pantalla (s02 y s03), pero la voz no la explica y dice
  «técnica», como la lección (`:1109`).
- El peldaño IP addresses (el árbol no trae ninguna IP), los ejemplos de la tabla (`:1131-1140`) y el autor de la
  pirámide, David Bianco (`:1128`). `wcssvc.exe (CertUtil)` sube a Tools en pantalla, sin explicación en voz.
- El caso del decodificador propio que sustituye a certutil (s2m5q8): el vídeo llega a la misma conclusión con el
  cambio de binario.

**Canon nuevo que fija V7** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **El árbol del 2-3 se reconstruye después de E7.** Tras la alerta del 2026-03-05 a las 02:13 UTC (V3), Meridian
  reconstruye en el EDR de `ENG-WS-041` cómo empezó todo; el árbol de s2m5 es el de la mañana del 2026-03-02
  (cabecera `09:44`, sin zona, como s2m1). Nadie vio ni bloqueó nada el 2-3, lo que encaja con V3, que presenta
  `update-svc-cdn.com` como dominio desconocido en E7 (`video/diamond-e7/narration.json:21`;
  `video/diamond-e7/src/scenes/S01Hook.tsx:286`). La reconstrucción no lleva hora.
- **Lectura del caso (no algo que el vídeo demuestre): `4c81...b3` y `9f3a...e1` son dos compilaciones del mismo
  loader** en el mismo equipo: `C:\ProgramData\winhlp.exe` con `4c81...b3` el 2-3 (s2m5, `src/data/s2.ts:1165`) y
  `C:\ProgramData\UpdSvc\updsvc.exe` con `9f3a...e1` el 5-3 a las 02:11:47Z (V3,
  `video/diamond-e7/src/data/s03-victim.ts:25-32`; E7 y s3m2). Loader e implante son el mismo objeto: «implante GLASS
  VIPER (stage-1 loader)» (`src/data/s2.ts:576`) y «es el implante GLASS VIPER, un loader» en V3
  (`video/diamond-e7/narration.json:85`). En pantalla y en voz, V7 solo enseña otro binario que habla con el mismo
  dominio, `update-svc-cdn.com`, y la voz lo dice con cautela («todo apunta a otra compilación del mismo programa»):
  la prueba fuerte, el PDB, es del dosier de BROKEN CHAIN, y el imphash y el ssdeep llegan en s3m2. Entre las dos
  fotos el binario se sustituyó; no se dice cómo ni cuál se compiló antes (el `9f3a2c...e1` de s3m2 tiene compile
  time 2026-02-19, `src/data/s3.ts:331`). Ni la tarea ni el named pipe del 5-3 salen.
- **Solo para el registro (nunca en pantalla ni en voz, porque el Lab 3B no se destripa):** `9f3a...e1` lleva el PDB
  (`src/data/s3.ts:332`), así que es la variante 1 del Lab 3B, «la del incidente de Meridian»
  (`src/data/labs.ts:775,819`); `4c81...b3` queda con rasgos estáticos sin definir y **no** es la variante 2, que no
  es de Meridian (`src/data/labs.ts:826`). Con esto V7 resuelve **solo en parte** el punto 1 de §5: el nombre, la ruta
  y el hash; siguen abiertos el nombre `VC_Loader_v1.dll` que el Lab 3B da a esa variante (§5, punto 1) y cuántas
  muestras comparten PDB (§5, punto 11).
- **Dos pruebas de la analista, no hechos del caso** (posteriores a E7, sin fecha): la regla por el hash `4c81...b3`
  sobre la telemetría del 5-3 da 0 coincidencias; la regla de comportamiento de la lección sobre la del 2-3 salta en
  la línea de la tarea, `09:44:20` (`src/data/s2.ts:81`). No se dice si el SOC las despliega ni quién.

**No se toca:**
- El dosier de BROKEN CHAIN (`src/data/course-gcti.ts:40`): ni el PDB en ninguna forma, ni cuántas muestras hay, ni
  que los TTPs se repitan en sus playbooks, ni «VELVET CICADA ya tiene cara técnica». Los dos binarios son del
  mismo equipo, no de varias víctimas.
- Lab 3A, Lab 3B y el final de la campaña (registro §4): nada en pantalla ni en voz. La nota sobre las variantes del
  Lab 3B de «Canon nuevo» es solo para el registro.
- Las víctimas de s2m4 (`src/data/s2.ts:871-883`): no se usan, porque su vector y su ruta (`C:\Users\..\winhlp.exe`)
  chocan con la cadena de s2m1 (registro §5, punto 4).
- Quién abrió el adjunto (registro §5, punto 5): ni nombre ni puesto; la voz dice que «se abre el adjunto».
- El intervalo del beacon (registro §5, punto 3) y el campo `signed` (punto 2): ni se dicen ni se enseñan.
- lab2a y lab2c: el vídeo habla solo en ATT&CK (Persistence, nunca la fase Installation de la Kill Chain) y no
  clasifica nada en Courses of Action (ni la búsqueda del hash ni la regla).
- El peldaño IP addresses se queda en gris porque el árbol de la lección no trae ninguna IP. La IP del C2
  (`185.220.x.x`) no se añade desde E7: no forma parte de este árbol, y la voz no da ninguna razón al respecto.
- No se culpa a nadie de Meridian: ni a quien abrió el adjunto ni al SOC por no verlo el 2-3.

### V8 · s3m5 · Cápsula · «¿Bloqueo este dominio? Indicadores, STIX y TAXII»

> **Aprobada por Lidia el 2026-10-03**, tal cual y con las recomendaciones de la ronda de diseño, y guion congelado ese día tras su visto bueno (rama `video-stix-isac`,
> desde `main` con V6 ya fusionado). La versión vigente de escenas y guion es `video/stix-isac/storyboard.json` +
> `narration.json`; qué se quedó fuera, en `video/stix-isac/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-04**: YouTube `jNqhrLgGFmY` (resubido el 2026-10-16 con el máster suave; la primera
> subida, `KO4REQeaKgM`, la subió Lidia), 3:53, 6 escenas, 4 tarjetas, 1
> pregunta, 1 mensaje de HOLLOW LANTERN con la voz de V4, voz de Lidia (31 de 31 frases importadas, sin las tomas repetidas; dos
> frases del guion se ajustaron a lo grabado), música de V4. En la lección s3m5, después del check «TAXII ; STIX» y
> antes de «YARA en 60 segundos». La grabación quedó al 92 % del estimado, como se calculó. El canon nuevo está en
> `docs/superpowers/canon/velvet-cicada.md` (cronología y §7).
>
> **Ajustes al abrirla** (el guion ya los lleva; la tabla de escenas de abajo es la ficha original):
> - Las dos tarjetas que caían en la última frase de su escena llevan detrás el «o sea, que…» que cierra su capítulo:
>   s03 (`wrap`, capítulo I) y s05 (`close`, capítulo II). La de s05 va en la misma frase que la marca TLP.
> - Duración: 218 s de escenas, como V7. Guion de ~550 palabras, estimado ~4:13; con el ritmo de Lidia, ~3:55.
> - La pregunta para pensar sigue en 48 caracteres, el máximo; en el cierre, en pantalla, «Tu turno», no «Ahora te toca».
> - Retoques de la lección s3m5 en la PR del vídeo (recomendados en la revisión de GCTI): «used-by» pasa a «uses»,
>   «el ISAC empuja» pasa a «publica en una colección y tu TIP lo recoge», y el JSON gana `"modified"`.
> - **No** se renombra el intrusion set STIX de S4 (`s4.ts:1016`): el registro apunta la lectura (GLASS VIPER, el loader
>   y el nombre de los vendors; VELVET CICADA, el intrusion set en el modelo de Meridian).
>
> **Cambios de las revisiones del 2026-10-03** (exactitud y naturalidad; el guion y `storyboard.json` ya los llevan, la
> tabla de escenas no):
> - **Mensaje nuevo de HOLLOW LANTERN:** «Ese dominio lo tiré hace meses. Ya no te sirve para nada.» (58). Con el
>   anterior («Bloquéalo, si te hace ilusión») no quedaba error que rebatir, porque s03 ya ha descartado el bloqueo; el
>   nuevo trae el error que la ficha quería corregir (que un aviso caducado no sirve para nada).
> - s04: el nodo es el del indicador, «indicator · cdn-sync-status.example» (en STIX 2.1 `indicates` solo sale de un
>   `indicator`), y la fuente del ISAC conserva AMBER+STRICT tras la fusión.
> - s03: «hasta donde llegue lo que guardas» se queda; el EDR «llega hasta abril» (solo cubre del 03-04 al 18-04).
> - s01: «seguías al grupo sobre todo con tus datos» (el ISAC ya era fuente del CMF); s02 nombra «indicador» antes de
>   usarlo; s05 cierra con «el contexto viaja dentro de la carta, y tu plataforma la recoge».
> - La lección s3m5 cambia además «patrón del dominio C2» por «patrón de un dominio del actor»: el indicador del
>   ejemplo es el de entrega, no el C2.

- **Carpeta:** `stix-isac` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · dominio del
  curso **Collection** (S3 · Fuentes de colección: las tarjetas llevan `"objective": "Collection"` y la insignia dice
  «GCTI») · adversario HOLLOW LANTERN, un mensaje interceptado, con la voz que ya existe de V4
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`) · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música de V4 y V5 (`Go On Going - Stayloose.mp3`) ·
  `video.json`: `"track": "gcti"`, `"lesson": "s3m5"`, `"adversary": "HOLLOW LANTERN"`.
- **Duración:** suma de `s` = **218 s** (`wordBudget` total de unas 588 palabras, a 2,7 por segundo); renderizado
  estimado, **unos 240 s (4:00)**, sumando la pausa de la pregunta (4,5 s), la del mensaje (3,5 s) y los márgenes de la tubería. El
  techo del perfil es 260 s y V4 acabó 100 s por encima de su suma: el guion no pasa del presupuesto de palabras de
  ninguna escena.
- **Inserción:** en `src/data/s3.ts`, lección s3m5, después del segundo check del apartado STIX/TAXII («Your TIP polled
  a collection on the ISAC server…», que termina en `:1107`) y antes del encabezado «YARA en 60 segundos» (`:1108`),
  como bloque `youtube` (`{ t: 'video', title, youtube, poster, transcript }`). Cierra la mitad STIX/TAXII de la
  lección y deja YARA para el Lab 3B. Se fija en la suite `lesson videos` de `src/data/content.test.ts`, junto a los
  otros tres (`:270-274`). No va entre `:1053` y `:1055`: ese párrafo acaba en dos puntos que presentan el JSON.
- **Laboratorios:** ninguno de S3 ejercita STIX ni TAXII. `lab3a` (Pivot Hunt): ni un nombre suyo ni una pista.
  `lab3b` (YARA Forge): queda fuera con YARA. `lab3c` (CMF Builder) tiene la categoría «ISAC / peers»: el vídeo enseña
  un indicador que llega de un ISAC, pero nunca plantea qué fuente responde a qué pregunta.
- **Lo que se lee no se deletrea:** la voz dice «el dominio», «el ISAC», «el loader», «el grupo que sigues»; el
  dominio, la IP, el identificador del ISAC y los nombres GLASS VIPER y VELVET CICADA van solo en pantalla. Tampoco
  se leen los nombres de campo (`valid_until` es «la fecha de caducidad»). La confianza se dice «70 sobre 100», nunca
  como porcentaje ni como probabilidad.
- **Lo que se decide es este aviso, no el dominio:** la voz habla siempre de «este aviso» y nunca dice que el dominio
  no se bloquee, porque el indicador propio de Meridian para ese dominio (`s5.ts:600-606`) sigue vigente el 2-7. El
  botón «Bloquear» late en la tarjeta del objeto que entra, nunca en el nodo del dominio.
- **Etiquetas propuestas** (`"tags"` de `video.json`): «STIX», «TAXII», «indicadores de compromiso», «IOC»,
  «inteligencia de amenazas», «threat intelligence», «ISAC», «TLP», «GCTI», «CTI».
- **Enfoque («un aviso con fecha de caducidad»):** el caso de la propia lección, con sus datos tal cual. El 2026-07-02
  (el «hoy» de `s3.ts:1076`) llega a la plataforma de inteligencia de Meridian el indicador STIX 2.1 que el ISAC
  aeroespacial creó el 2026-03-11 para `cdn-sync-status.example`, válido hasta el 2026-06-25 (`s3.ts:1059-1072`). La
  tentación es el botón de bloquear; el vídeo enseña a leerlo antes: qué trae, qué significa su fecha, qué hacer con
  él, cómo se guarda con su contexto y por dónde ha llegado. Recoge lo que V4 dejó para esta lección (la edad de los
  indicadores, `video/pivot-infra/out/script-notes.md`). HOLLOW LANTERN, el equipo de infraestructura del adversario,
  presume de haber tirado ese dominio hace meses: la narradora le da la razón en el dato y se la quita en la
  conclusión. Una frase sitúa a quien no ha visto nada: eres la analista de inteligencia de Meridian, una aeroespacial
  a la que un grupo lleva meses atacando; hasta ahora lo seguías sobre todo con tus datos, y hoy te llega un aviso de
  fuera, en STIX (el ISAC ya era fuente de avisos en el CMF de Meridian, `s3.ts:73`).

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Un indicador que llega se lee antes de meterlo en ningún sitio: quién lo dice (la fuente), cuánto se fía (confianza, 70 sobre 100), con quién se puede compartir (la marca TLP) y hasta cuándo vale (`valid_until`). Los indicadores envejecen porque los dominios y las IP cambian de manos. Si el aviso ha caducado, no va al bloqueo a ciegas: sirve para buscar hacia atrás en tus registros (retro-hunt), y cuanto antes, porque esa búsqueda solo llega hasta donde llega lo que guardas. Y si tus datos lo ven vivo hoy, manda tu evidencia, no la fecha de otro | El aviso de los vecinos sobre el número de un timador: quién avisa, cuánto se fía, a quién se lo puedes contar y hasta cuándo vale. Un número que se da de baja acaba siendo de otra persona; tu registro de llamadas sí te dice si te llamó cuando era suyo | «Listo para ingerir: patrón, validez, confianza y fuente» · «valid_until vencido: buscar hacia atrás, no bloquear» |
| 2 | STIX guarda el contexto como un grafo: las relaciones (que también son objetos y viajan con el dato) unen el indicador al malware y el malware al intrusion set. Dicen qué significa un acierto y qué hacer después. El mismo indicador de dos fuentes no se guarda dos veces: se fusiona y conserva las dos | Un número apuntado en un pósit frente al mismo número en tu agenda: con nombre, de qué lo conoces y quién te lo pasó. Si lo tienes dos veces, fusionas los contactos | «Relaciones STIX: el contexto viaja con el dato» |
| 3 | STIX describe: es el lenguaje, lo que se cuenta y con qué contexto, marca TLP incluida. TAXII transporta: el servidor guarda colecciones y el cliente pasa a consultarlas (pull) | La carta y el correo. La colección es el apartado de correos del ISAC, adonde tu plataforma pasa a recoger | «STIX describe; TAXII transporta» |

**Escenas:** seis, en tres capítulos (Leer el aviso · Contexto y transporte · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Un aviso y un botón» | I Leer el aviso | 24 | La plataforma de inteligencia (TIP) de Meridian, con la fecha «02-07-2026». Entra un objeto nuevo, remitente «ISAC aeroespacial», con `cdn-sync-status.example`; en su tarjeta (no en el dominio) late un botón «Bloquear»; lo demás, atenuado. Título «¿Bloqueo este dominio? Indicadores, STIX y TAXII» antes de los 10 s. Tres chips de la promesa: «su fecha · su contexto · cómo llega». Tira de contexto: «Meridian Dynamics · aeroespacial · meses en el punto de mira» y, debajo, el puente: «hasta ahora: sobre todo tus datos · hoy: un aviso de fuera, en STIX» | La promesa: decidir si un indicador que llega entra en tus sistemas; contexto para quien no vio V3 ni V4 · `tip, incoming, block, title, promise, bridge` |
| s02-lectura «Lo que trae el aviso» | I | 42 | El JSON de la lección, tal cual (`s3.ts:1059-1072`), con la cabecera «Indicador STIX 2.1 · ISAC aeroespacial». Se amplía un campo cada vez y se atenúa el resto: `pattern` con `cdn-sync-status.example`; `created_by_ref` `identity--aero-isac-share-0001`, rotulado «quién lo dice: el ISAC»; `confidence: 70`, rotulado «70 sobre 100»; `object_marking_refs` `tlp-amber-strict`, rotulado «solo dentro de Meridian». A la derecha, la nota de los vecinos se rellena al mismo compás: «número de un timador · avisa: la asociación · se fían: bastante · no lo cuentes fuera de casa». Después, `valid_until: 2026-06-25` junto a un calendario con «hoy · 02-07-2026», y la nota añade «vale hasta el 25 de junio». Con la comparación ya hecha y el calendario atenuado, la tarjeta; se va antes de la pregunta para pensar | Un IOC útil trae su contexto: fuente, confianza, marca y validez; los indicadores caducan porque la infraestructura cambia de manos · `json, pattern, source, confidence, tlp, context, until, today` · **think** |
| s03-caducado «Caducado para bloquear» | I | 44 | Respuesta: en la tarjeta del objeto entrante, «bloquear este aviso» se tacha y «mirar atrás» se marca. En la nota de los vecinos, el número puede pasar a otra dueña (el icono de una clínica) y el candado cae sobre ella: «a ciegas, castigas a quien lo herede». Mensaje interceptado. Respuesta: la revalidación que se ve es solo el passive DNS, la fila de s3m4 `198.51.100.84 · last seen 2026-04-18 11:31:55`, ampliada y con «nada después»; debajo, la regla «si lo ves vivo hoy, manda tu evidencia». La búsqueda, sobre un registro de llamadas que corre hacia atrás: una línea de tiempo del 27-02 (registro del dominio) al 02-07 con su tramo visto (27-02 a 18-04) sombreado y las dos barras de retención del CMF de Meridian (`s3.ts:68-69`): «EDR · 90 días · desde el 03-04», que alcanza el final del tramo, y «proxy · 30 días · desde el 02-06 · ya no llega», en gris. Rótulo: «retro-hunt · hasta donde llegue lo que guardas». Sin resultados en pantalla. La tarjeta llega al final, con las barras ya atenuadas | Este aviso caducado no va al bloqueo a ciegas: se busca hacia atrás, y ya, porque la búsqueda vale lo que dure lo que guardas; la evidencia propia manda sobre la fecha ajena · `strike, reassigned, dns-last, own-evidence, retention, retro-hunt` · **intercept** |
| s04-grafo «Un pósit o un contacto» | II Contexto y transporte | 46 | En pantalla: «¿y si aparece en tus registros?». A la izquierda, un pósit con `cdn-sync-status.example`, solo. A la derecha, el mismo dominio como nodo en la plataforma de Meridian, con dos relaciones que se encienden por turnos: `indicator` «indicates» `malware · loader GLASS VIPER`; `intrusion-set · VELVET CICADA` «uses» ese malware. Chip práctico: «si aparece: busca el loader en ese equipo». Sobre una arista, «relationship · también es un objeto STIX». Después, el objeto del ISAC entra por un lado y se funde con el nodo (el icono de fusionar contactos); quedan dos fuentes: «incidente propio · correo del 02-03» e «ISAC aeroespacial · 11-03 · confianza 70 · caducado» | Las relaciones dicen qué significa un acierto y qué hacer; un indicador, un solo nodo con todas sus fuentes · `postit, graph, indicates, uses, action, relationship, merge, sources` |
| s05-taxii «La carta y el correo» | II | 36 | Una carta y su sobre: dentro, el JSON de s02 en miniatura con el rótulo «STIX · qué se cuenta y cómo»; el sobre, «TAXII · cómo llega». El servidor TAXII del ISAC, con una fila de apartados de correos (las colecciones). La plataforma de Meridian pasa a recoger: «consulta (pull) · 02-07 · primera vez: llega todo lo que había», y entre los sobres sale el del 11-03. La marca `tlp-amber-strict` se ilumina dentro de la carta, no en el sobre | STIX es el lenguaje y lleva el contexto y la marca; TAXII es el transporte: colecciones que el cliente consulta · `letter, envelope, collection, pull, backlog, marking, mnemonic` |
| s06-recap «Tres reglas» | III Para el examen | 26 | Tres tarjetas de reglas, cada una con su imagen en miniatura (la nota de los vecinos, la agenda, la carta); tarjeta final Alertópolis: «Ahora te toca: las preguntas de la lección» (s3m5, 10 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (dominio Collection), una por escena de s02 a s05:
  - «Listo para ingerir: patrón, validez, confianza y fuente» (s02, 55 caracteres; sale después del calendario y antes
    de la pregunta)
  - «valid_until vencido: buscar hacia atrás, no bloquear» (s03, 52)
  - «Relaciones STIX: el contexto viaja con el dato» (s04, 46)
  - «STIX describe; TAXII transporta» (s05, 31)
- **Think prompt:** «Caducó hace una semana. ¿Bloqueas o miras atrás?» (s02, 48 caracteres; `holdMs` 4500). s03 abre con la
  respuesta: este aviso no va al bloqueo, se mira atrás, porque el ISAC ya no responde de él y bloquear a ciegas puede
  castigar a quien herede el dominio (`s3.ts:1076`). La voz: «lo que hizo con él puede seguir en tus registros, hasta
  donde llegue lo que guardas; por eso se busca ya». Es el momento de examen de la escena: la búsqueda hacia atrás vale
  lo que dure lo que guardas (proxy 30 días, EDR 90, en el CMF de `s3.ts:68-69`).
- **Mensaje interceptado** (s03, capítulo I, `holdMs` 3500):
  «Ese dominio lo tiré hace meses. Bloquéalo, si te hace ilusión.» (62 caracteres). El error concreto: que un indicador caducado ya no sirve para nada, como si solo sirviera
  para bloquear. La narradora le da la razón en el dato (el passive DNS no lo ve desde el 18 de abril, y por eso este
  aviso no va al bloqueo) y se la quita en la conclusión: lo que hizo con ese dominio puede seguir en tus registros,
  hasta donde llegue lo que guardas, y se busca hacia atrás ya.
  Mantiene su voz de V4 (tutea, frases cortas, ironía) y no contradice sus tres mensajes publicados; encaja con V4 s08
  («queda quemado y el actor pasa al siguiente»).
- **Cierre:** tres reglas y una sola tarea.
  1. Antes de meter un aviso en el bloqueo, lee su fecha: si ha caducado, busca hacia atrás, y cuanto antes.
  2. Un indicador, un solo nodo: con sus relaciones y todas sus fuentes.
  3. No confundas la carta con el correo: STIX describe, TAXII transporta.

  Tarea: las preguntas de la lección (s3m5, 10 preguntas). No se manda al Lab 3B porque el vídeo no enseña YARA.

**Se queda fuera** (y dónde está):
- **YARA entera:** la anatomía `meta`/`strings`/`condition` y las condiciones combinadas (`s3.ts:1108-1148`, preguntas
  s3m5q4 y s3m5q5) y el Lab 3B. Es la otra mitad de la lección; si hace falta, otra cápsula (backlog).
- **La tabla TLP completa y el «fumble» de TLP:** s3m4 (`s3.ts:807-830`). Aquí solo sale la marca del objeto,
  AMBER+STRICT, en una frase.
- **A qué cola se manda cada indicador** según su confianza y su fuente (`s3.ts:1076`), y el reparto por destino
  (dominios al proxy, hashes al EDR), que es de S5 (`s5.ts:622`).
- **Los demás objetos STIX** de la lista (`threat-actor`, `campaign`, `attack-pattern`, `s3.ts:1043`); campaign frente
  a intrusion set y la relación `attributed-to` son de S4 (`s4.ts:1003-1043`).
- **Los channels de TAXII** (publicación y suscripción, pregunta s3m5q6): TAXII 2.1 reserva el nombre pero no los
  define. El vídeo solo enseña colecciones.
- **La deuda del SOC y las listas de 500.000 entradas** (`s3.ts:1038,1076`): se quedan en una imagen (la clínica), sin
  cifra.
- **El caso «caducado pero sigue activo»** (s3m5q8): una línea en s03; el detalle, en la pregunta.
- **Los resultados de la búsqueda hacia atrás:** no se enseñan (ver «No se toca»).

**Canon nuevo que fija V8** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-07-02 (jueves), sin hora: el «hoy» de la lección** (`s3.ts:1076`), que el registro todavía no apunta. Ese
  día la plataforma de inteligencia de Meridian consulta **por primera vez** la colección TAXII del ISAC aeroespacial
  (pull) y se trae todo lo que había, entre ello el indicador del 2026-03-11 (`s3.ts:1063`). Así se explica que un
  indicador de marzo llegue en julio. El ISAC ya mandaba avisos antes por otra vía (es fuente del CMF de Meridian,
  `s3.ts:73`, y de la prueba E4 de s4m3, `s4.ts:431-432`); por TAXII, solo desde el 2-7. La colección no tiene nombre
  en pantalla. Nada de la cronología del registro
  ocurre después, salvo los rangos abiertos (la actividad del Cluster-B, de abril de 2026 hasta hoy, en `s4.ts:732`).
- **La revalidación del 2026-07-02:** el passive DNS de `cdn-sync-status.example` sigue acabando en la fila de s3m4,
  `198.51.100.84 · last seen 2026-04-18 11:31:55` (`s3.ts:776`): nada después. Cuadra con el mensaje de HOLLOW
  LANTERN. La revalidación que se ve es solo esa; el WHOIS no sale.
- **Límite de lo que puede decir la voz (WHOIS):** el registro no caduca hasta el 2027-02-27 (`s3.ts:765`), así que
  el 2-7 el dominio sigue a nombre del servicio de privacidad. La voz solo dice que **puede** cambiar de manos, y
  castiga «a quien lo herede», nunca «a quien lo tenga ahora».
- **La búsqueda hacia atrás:** ventana desde el 2026-02-27, el día en que se registró el dominio (`s3.ts:763`), con
  las retenciones del CMF de Meridian (`s3.ts:68-69`): el EDR guarda 90 días (desde el 2026-04-03, así que alcanza el
  final del tramo visto, hasta el 18-4) y el proxy 30 (desde el 2026-06-02: ya no llega). El correo y el DNS interno
  no llevan barra, porque el CMF no da su retención. Sin resultados en pantalla.
- **El grafo de la plataforma de Meridian:** `cdn-sync-status.example` «indicates» `malware · loader GLASS VIPER`
  (el dominio entregó el loader en el correo del 2026-03-02, `s2.ts:68-83`); `intrusion-set · VELVET CICADA` «uses»
  ese malware. Es el ejemplo de la lección (`s3.ts:1048`) con el sentido que marca STIX 2.1: el intrusion set usa el
  malware («used-by» no es un tipo de relación). En S3 el loader ya se llama «GLASS VIPER stage-1» (`s3.ts:62,326`) y
  el grupo, VELVET CICADA (`s3.ts:310`). Solo nombres: ni hash, ni ruta, ni fechas de validez del registro propio.
- **Tras la fusión, dos fuentes en el mismo nodo:** «incidente propio · correo del 02-03» e «ISAC aeroespacial ·
  11-03 · confianza 70 · caducado». La del ISAC conserva sus fechas; la propia no enseña ninguna.
- **HOLLOW LANTERN «tiró» el dominio hace meses** (su palabra, sin fecha): encaja con el passive DNS y con V4 s08.
- **No se toca:** el dosier de DEEP WELL (certificados y `kazuo.tanji@` que llevan a una sola organización): el grafo
  no incluye el C2, el certificado ni el correo de registro. Ningún nombre del Lab 3A. De S4, ni el intrusion set STIX
  de GLASS VIPER (`s4.ts:1013-1021`, `first_seen` 2025-11-03) ni la campaña «PO-REVISION phishing wave» ni
  `attributed-to`. De S5, ni el indicador propio de Meridian para este dominio (`s5.ts:596-607`: del 18-4, válido
  hasta el 18-7) ni la ola de phishing del 18-4 (`s5.ts:47-58`): por eso no se enseñan resultados de la búsqueda ni
  fechas del registro propio, y la voz no dice que Meridian no lo esté bloqueando. No se culpa a nadie: ni a RR. HH.
  por el correo del 2-3 ni al ISAC por la fecha de caducidad.

### V9 · s4m3 · Principal · «ACH: gana la hipótesis que no puedes tumbar»

> **Aprobada por Lidia el 2026-10-04**, tal cual, y guion congelado ese día tras su visto bueno, con una decisión de la ronda de diseño: PAPER CRANE habla con el efecto
> `machine` de siempre y la voz `sapi/Microsoft Laura` (no hay efecto nuevo). Rama `video-ach-matriz`, que sale de
> `video-stix-isac` porque V8 aún no estaba fusionado. Se graba sola (V8 ya se grabó el 2026-10-03). La versión
> vigente de escenas y guion es `video/ach-matriz/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/ach-matriz/out/script-notes.md`.
>
> **Producido y publicado el 2026-10-04**: YouTube `Q2-pG0ALFKI` (resubido el 2026-10-12 con s05-03, s06-05 y s09-04 regrabadas y el máster suave,
> −17,5 LUFS; la primera subida, `TjVViiBTeds`, duraba 8:25), 8:17, 10 escenas, 7 tarjetas, 2 preguntas, 3 mensajes
> de PAPER CRANE (voz `sapi/Microsoft Laura` con `machine`), voz de Lidia, música de V4 y V5. En la lección s4m3, después
> del cuarto check y antes del callout de campaña que manda al Lab 4B. La grabación quedó en 8:25 frente a los 9:14
> estimados (91 %), en la línea de V7 y V8. El canon nuevo está en `docs/superpowers/canon/velvet-cicada.md` (§7).
>
> Sobre el esbozo del plan (§5): se mantiene todo (matriz celda a celda, la fila sin diagnosticidad que se apaga, gana la
> menos inconsistente, sensibilidad retirando E4) y se usa el extracto de la lección (`src/data/s4.ts:421-437`), no la
> solución del Lab 4B. Lo nuevo: de las técnicas estructuradas entran dos, Key Assumptions Check y Devil's Advocacy, y
> la primera aparición de PAPER CRANE. No hace falta ningún ajuste por el validador: 7 tarjetas en 10 escenas, como
> mucho una por escena y ninguna en el cierre; 3 mensajes en tres capítulos distintos.

- **Carpeta:** `ach-matriz` · perfil `principal-yt` (380–600 s renderizados) · objetivo GCTI **Analysis** (dominio del
  curso de S4, `src/data/course-gcti.ts:70`, y de todas las preguntas de s4m3); las tarjetas llevan
  `"objective": "Analysis"` e insignia «GCTI» · adversario **PAPER CRANE** (`src/data/course-gcti.ts:74-76`), primera
  aparición en pantalla, tres mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **`sapi/Microsoft Laura` con el efecto
  `machine`** (decidido el 2026-10-04; el motor solo trae `machine`, `video/engine/scripts/lib/adversary.mjs:5`, el de
  SILENT PAGER, GLASS VIPER y HOLLOW LANTERN, que hablan con Pablo) · música de V4 y V5 (`Go On Going - Stayloose.mp3`).
- **`video.json`:** `"profile": "principal-yt"`, `"track": "gcti"`, `"adversary": "PAPER CRANE"`, `"lesson": "s4m3"`,
  la música de arriba y `"tags"` para YouTube (ACH, analysis of competing hypotheses, análisis de hipótesis en
  competencia, structured analytic techniques, key assumptions check, diagnosticity, threat intelligence, GCTI).
- **Ritmo:** `"examTiming": "sentence-end"`; preguntas con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500–3800.
  En s08 el mensaje abre la escena y la pregunta llega dos segmentos después (el validador no deja los dos en el mismo
  segmento).
- **Duración:** suma de `s` **458 s**; renderizado estimado **~8:00–8:20** (458 s + 15–20 s de márgenes de la tubería
  + ~20 s de silencio de los tres mensajes y las dos preguntas). Es una estimación: V4 (400 s de escenas) salió en
  8:08 y V5 (562 s) en 8:19. No se rellena. `wordBudget` a 2,7 palabras/s: 97, 113, 135, 124, 162, 124, 135, 151, 113
  y 81.
- **Inserción:** en `src/data/s4.ts`, lección s4m3, después del cuarto check («Evidence that is consistent with every
  hypothesis in the matrix:», `:488-502`) y antes del callout de campaña «Campaña» que manda al Lab 4B (`:503`),
  como bloque `youtube`:
  `{ t: 'video', title: 'ACH: gana la hipótesis que no puedes tumbar', youtube: '<id>', poster: 'videos/ach-matriz-poster.png', transcript: 'videos/ach-matriz-transcript.txt' }`.
  Igual que V4 en s3m3: el orden queda lección, checks, vídeo y laboratorio, porque el vídeo resume la lección entera
  (técnicas, pasos, matriz y sensibilidad) y termina mandando al Lab 4B. La alternativa de V3 en s2m3, antes de los
  checks, se descarta por eso mismo: aquí los checks repasan la matriz, y el vídeo va más allá. Se fija en la suite `lesson videos` de
  `src/data/content.test.ts`, junto a los de V3, V4 y V5 (`:270-274`).
- **Enfoque («todo encaja»):** la reunión de análisis de Meridian, la de la misión 4 (`src/data/labs.ts:149`). La sala
  ya tiene respuesta: espionaje, porque las cuatro pruebas encajan. El CISO pregunta qué busca el intruso, porque de eso
  depende qué se protege primero. El vídeo no le lleva la contraria a la sala: le enseña a ganarse esa respuesta.
  Primero saca a la luz lo que todos dan por hecho (que no hay otra explicación y que las pruebas son lo que parecen);
  después pone las tres hipótesis de la lección a competir en su matriz, celda a celda; la fila del phishing se apaga
  porque vale para las tres; gana la que menos choca; y al final se quita la prueba más fuerte, E4, para ver si la
  conclusión se sostiene. PAPER CRANE sale por primera vez y no defiende ninguna hipótesis: empuja atajos de método
  (fiarse de todo, contar lo que encaja, tirarlo todo en cuanto una prueba falla), y la narradora enseña qué se rompe
  con cada uno. La conclusión es provisional: cuatro pruebas de un extracto; la matriz completa es el Lab 4B.
- **Laboratorios:** el Lab 4B ya ejercita ACH (penalización L=1 del ranking). El vídeo aporta el porqué (refutar en
  vez de confirmar, diagnosticidad, sensibilidad) y la demo sobre las 12 celdas del extracto de la lección, con las
  valoraciones de la lección. Nunca enseña las otras cuatro pruebas del laboratorio, sus valoraciones, sus notas ni su
  mecánica (24 celdas y comparar con la solución experta, `src/data/labs.ts:862-930`). Del Lab 4A (sesgos,
  `src/data/labs.ts:447-499`) no sale ninguna de sus ocho frases en la sala.
- **Lo que se lee no se deletrea:** el vídeo casi no tiene identificadores; las etiquetas E1–E4 y H1–H3 y el texto de
  cada fila van en pantalla, y la voz dice qué son («la entrada por phishing», «seis meses sin cobrar nada», «un
  certificado que se repite en una campaña de espionaje»). La voz dice «el intruso»; el nombre VELVET CICADA solo sale en
  el título de la matriz, como en la lección.
- **Se queda fuera:**
  - What-If Analysis y brainstorming estructurado: solo como fichas en pantalla en s02 (`src/data/s4.ts:382-383`).
  - La lista de los ocho pasos de ACH (`src/data/s4.ts:393-404`): el vídeo recorre 1, 2, 3, 4, 6, 7 y 8; el 5 (refinar
    y eliminar) queda dentro de s07.
  - Cómo se expresa la confianza (la escala de ICD 203 y la diferencia entre probabilidad y confianza): s5m2
    (`src/data/s5.ts:294`, `:335`). La nota de s09 dice «moderada» y una tira aparte, fuera de la nota, remite ahí.
  - Qué evidencia es barata de falsificar y la tabla de false flags: s4m5 (`src/data/s4.ts:1060-1075`).
  - Los sesgos y las falacias concretas: s4m1 y s4m2 (en s02 solo asoman, tenues, dos nombres de sesgo).
  - La matriz completa de ocho pruebas: Lab 4B.

**Conceptos (4) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Técnicas estructuradas: el razonamiento sale de la cabeza a algo que otros pueden revisar, porque los sesgos no se quitan con fuerza de voluntad. Devil's Advocacy: alguien defiende a propósito la postura contraria. Key Assumptions Check: escribes lo que das por hecho y le preguntas «¿y si es falso?» | Palparte el bolsillo antes de salir de casa: das por hecho que llevas el móvil y la cartera. Vuelve en s08, cuando se retoma el segundo supuesto (sin llaves: la llave ya es el certificado en V4 y la persistencia en V7) | «Devil's Advocacy: alguien defiende la postura contraria» · «Key Assumptions Check: ¿y si este supuesto falla?» |
| 2 | ACH: todas las hipótesis primero, con el equipo, y se intenta tumbar cada una; cada prueba contra cada hipótesis (C, I o N). Gana la menos inconsistente, no la más confirmada: una sola inconsistencia sólida basta para descartar | El yogur que falta en la nevera y tres sospechosos: tu compañera de piso, tu hermano, que vino de visita, y el perro. No buscas quién pudo, sino quién no pudo. El perro tiene cinco cosas a favor y una en contra: no sabe abrir la nevera | «ACH: primero todas las hipótesis, luego la evidencia» · «Gana la menos inconsistente, no la más confirmada» |
| 3 | Diagnosticidad: una prueba vale por lo que separa, no por lo llamativa. La que encaja con todas las hipótesis no mueve nada (E1, la entrada por phishing) | En la misma cocina, la nota «tenía hambre», que se pega a los tres sospechosos a la vez y no aparta a ninguno | «Diagnosticity: si encaja con todas, no discrimina» |
| 4 | Sensibilidad e informe: qué prueba, si fuera falsa, cambiaría la conclusión; se quita y se vuelve a contar. Si aguanta, la conclusión es robusta; si depende de ella, baja la confianza. El informe lleva la ganadora, su confianza, las descartadas con su porqué y la prueba que hay que vigilar | La conclusión como una mesa sobre sus patas: quitas una y miras si sigue en pie. Un taburete de una sola pata se cae. Vuelve en miniatura en el informe y en el cierre | «Sensitivity: ¿qué prueba, si cae, cambia la conclusión?» · «Informe: ganadora, confianza y descartadas con su porqué» |

Los conceptos 2 y 3 comparten la cocina del yogur a propósito: es la misma escena con otro detalle, no una imagen nueva.

**Escenas:** diez, en cinco capítulos (Todo encaja · Hipótesis en competencia · Lo que discrimina · ¿Y si una prueba
miente? · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Todo encaja» | I Todo encaja | 36 | La reunión de análisis de Meridian. La pizarra con cuatro notas, las pruebas del extracto en corto («entrada por spearphishing», «6 meses sin cifrar ni extorsionar», «exfiltración selectiva de diseños de propulsión», «certificado TLS compartido con una campaña de espionaje que reportó el ISAC») y en el centro «ESPIONAJE», rodeado, con «todo encaja» debajo; junto a cada nota, la palabra «encaja» (nunca un visto; la letra C no sale hasta la leyenda de s05). Título antes de los 10 s. La promesa en tres iconos: una lista con una interrogación (lo que das por hecho), una cuadrícula (la matriz) y una mesa (la prueba que la sostiene). Tira con la pregunta del CISO: «¿Qué busca el intruso?» y debajo «de eso depende qué se protege primero» | Que todo encaje no demuestra nada. La promesa: poner tus hipótesis a competir con ACH y saber qué prueba sostiene tu conclusión · `room, fits, title, promise, ciso, stakes` |
| s02-fuera «Sácalo de la cabeza» | I | 42 | Una cabeza de perfil con ideas que se enredan; asoman, tenues, «confirmation bias» y «anchoring». Las ideas salen y se ordenan en una hoja: STRUCTURED ANALYTIC TECHNIQUES. Cinco fichas (Key Assumptions Check, Devil's Advocacy, What-If Analysis, brainstorming estructurado, ACH); se amplía Devil's Advocacy y el resto se atenúa. En la sala, alguien del equipo recibe una ficha «abogada del diablo · defiende lo contrario» y escribe en la pizarra «¿y si es un rescate?» | Los sesgos no se quitan con fuerza de voluntad: el razonamiento se saca a una estructura que otros revisan. Devil's Advocacy · `head, paper, sats, devil, contrary` |
| s03-supuestos «Lo que das por hecho» | I | 50 | Mensaje interceptado. Ficha de PAPER CRANE: «célula de engaño · siembra pistas falsas». La hoja KEY ASSUMPTIONS CHECK se escribe a mano con dos supuestos: «1 · no hay otra explicación» y «2 · las pruebas son lo que parecen». Junto a cada uno aparece «¿y si no?» y se abre: el 1 deja tres huecos de hipótesis vacíos; el 2, una mesa pequeña con la etiqueta «lo comprobamos al final». La analogía: en la puerta de casa, una mano se palpa el bolsillo buscando el móvil y la cartera | Lo que nadie dice en voz alta es lo primero que se comprueba: se escribe y se le pregunta «¿y si es falso?». Key Assumptions Check · `crane, sheet, assume-1, assume-2, pocket, kac` · **intercept** |
| s04-hipotesis «Todas a la vez» | II Hipótesis en competencia | 46 | El nombre ANALYSIS OF COMPETING HYPOTHESES y «Richards Heuer». La cocina: falta un yogur en la nevera y hay tres sospechosos en silueta (la compañera de piso, el hermano de visita y el perro); sobre cada uno, «¿pudo?» se convierte en «¿no pudo?». Vuelta a Meridian: los tres huecos de s03 se llenan con las hipótesis de la lección, H1 espionaje estatal-industrial, H2 ransomware o crimen financiero y H3 hacktivismo o insider, con iconos genéricos (nunca una persona de la plantilla). Una tira: «primero todas, con el equipo; después, las pruebas» | ACH: todas las hipótesis a la vez y se intenta tumbar cada una; no se busca lo que confirma a tu favorita · `ach, heuer, fridge, suspects, refute, hypotheses, all-first` |
| s05-matriz «Celda a celda» | II | 60 | **Demo:** la matriz de la lección (`src/data/s4.ts:421-434`), con su título «Extracto de matriz ACH · VELVET CICADA (ficticio)». Columnas H1–H3 y filas E1–E4 con su texto; leyenda «C = encaja · I = choca · N = no dice nada». Se rellena por filas; la celda que explica la voz se amplía y el resto se atenúa. E1 (spearphishing): C, C, C. E2 (6 meses, cero cifrado o extorsión): C, I, N, con la I de H2 resaltada y la nota «el ransomware cobra rápido». E3 y E4 entran más deprisa: C, I, I. Matriz completa, todavía sin recuentos ni columna de diagnosticidad. Pregunta para pensar, con las filas E1 y E2 resaltadas | Cada prueba contra cada hipótesis; una I es la prueba chocando con la hipótesis · `grid, legend, row-e1, row-e2, rows-e3e4, full` · **think** |
| s06-diagnosticidad «La pista que vale para todos» | III Lo que discrimina | 46 | La respuesta: se resalta E2. La fila E1 se vuelve gris y se desvanece; en la columna de la derecha aparece «NULA» en E1 y «ALTA» en E2, E3 y E4, como en la lección. Vuelve la cocina: la nota «tenía hambre» se pega a la vez a los tres sospechosos y no aparta a ninguno. Nombre: DIAGNOSTICITY. El contraste de la lección en dos líneas: «usa phishing: vale para las tres» frente a «nada de cobrar en seis meses: choca con el dinero». La tarjeta entra cuando ya no hay que leer la matriz | Una prueba vale por lo que separa, no por lo llamativa; la que encaja con todas no mueve nada · `answer, fade-e1, hungry, high-rows, diagnosticity` |
| s07-inconsistente «Gana la que no puedes tumbar» | III | 50 | Mensaje interceptado. Bajo la matriz, una cuenta de C por columna (4, 1, 1) que se tacha; debajo, la de I, la fila «Inconsistencias» de la lección: 0, 3, 2. H1 se enmarca: «la menos inconsistente». La cocina: el perro con cinco notas a favor («le encanta el yogur», «estaba en casa», «tenía hambre», «pone cara de culpable», «hay pelos en la cocina») y una en contra, en rojo: «no sabe abrir la nevera»; el perro sale de la fila. Una tira: «nadie demuestra una hipótesis; se descartan las demás» | Se cuenta lo que tumba, no lo que encaja; una inconsistencia sólida basta; la ganadora no es «la demostrada». Aquí las dos cuentas dan H1, y la voz avisa de que eso engaña (la C de E1 suma para las tres); el perro enseña dónde no coinciden · `count-c, count-i, least, dog, lethal, not-proven` · **intercept** |
| s08-sensibilidad «Quita una pata» | IV ¿Y si una prueba miente? | 56 | Mensaje interceptado. Vuelve la hoja de s03 con el supuesto 2 resaltado y, un instante, la mano que se palpa el bolsillo. En la fila E4, la etiqueta «strong link» y una nota: «justo lo que alguien podría plantar» (sin decir quién ni si pasó). Pregunta para pensar. La conclusión como tablero de mesa sobre tres patas, E2, E3 y E4 (E1 no es pata: no sostiene nada). Se quita la pata E4: la fila se atenúa, la cuenta pasa a 0, 2, 1 y la mesa sigue en pie. Contraste: un taburete de una sola pata, «solo E4», que se cae, con «baja la confianza». Nombre: SENSITIVITY ANALYSIS | Qué prueba, si fuera falsa, cambia la conclusión, y se vigila. Aquí aguanta sin E4 gracias a E2 y E3: conclusión robusta. Si dependiera solo de E4, bajaría la confianza · `assume-2, strong-link, pull-e4, recount, stands, stool, sensitivity` · **intercept** · **think** |
| s09-informe «Lo que llega al CISO» | IV | 42 | Una nota de una página se escribe línea a línea: «Juicio: H1, la menos inconsistente (extracto de 4 pruebas)» · «Confianza: moderada · 4 pruebas de un extracto; aguanta sin E4» · «Descartadas: H2 (E2, E3, E4) · H3 (E3, E4)» · «Vigilar: E4». La mesa de s08, en miniatura en una esquina: «se apoya en E2 y E3». Sello «provisional» (nunca «caso cerrado»). Fuera de la nota, dos tiras aparte: «cómo se dice la confianza: s5m2» y «la matriz completa, en el Lab 4B» | El informe lleva la conclusión, su confianza, las alternativas descartadas con su porqué y la prueba que hay que vigilar · `memo, verdict, confidence, discarded, watch, provisional` |
| s10-recap «Tres reglas» | V Para el examen | 30 | Tres tarjetas de reglas con sus iconos (lista con interrogación, cuadrícula, mesa); tarjeta final Alertópolis: «Ahora te toca: Lab 4B» | Reflejos · `recap, rule-1, rule-2, rule-3, lab4b, endcard` |

- **Exam cards** (dominio Analysis), una por escena en s02, s03, s04, s06, s07, s08 y s09 (ninguna en s01, en la demo
  de la matriz de s05 ni en el cierre):
  - «Devil's Advocacy: alguien defiende la postura contraria» (s02, 55)
  - «Key Assumptions Check: ¿y si este supuesto falla?» (s03, 49)
  - «ACH: primero todas las hipótesis, luego la evidencia» (s04, 52)
  - «Diagnosticity: si encaja con todas, no discrimina» (s06, 49)
  - «Gana la menos inconsistente, no la más confirmada» (s07, 49)
  - «Sensitivity: ¿qué prueba, si cae, cambia la conclusión?» (s08, 55)
  - «Informe: ganadora, confianza y descartadas con su porqué» (s09, 56)
- **Think prompts:**
  - «¿Qué pesa más: el phishing o los seis meses?» (s05, 44). Respuesta en s06: los seis meses, porque el phishing
    vale para las tres hipótesis y seis meses sin cobrar nada chocan con el crimen financiero.
  - «Sin el certificado, ¿cambia la ganadora?» (s08, 40). Respuesta: no; E2 y E3 tumban a H2, y E3 tumba a H3: la cuenta queda en 0, 2 y 1
    (E2 frente a H3 es N, `src/data/s4.ts:429`).
- **Mensajes interceptados** (PAPER CRANE; tutea, dos frases cortas, ironía; empuja atajos de método, nunca una
  hipótesis, y no confiesa nada):
  - s03 (cap. I): «Fíate de lo que ves, analista. Las pruebas nunca mienten.» (57). El error: tomar las pruebas por lo
    que parecen. La narradora: eso es justo lo que le conviene que pienses a quien siembra pistas falsas; «las pruebas
    son lo que parecen» es un supuesto, y los supuestos se escriben y se comprueban.
  - s07 (cap. III): «Cuenta las que te dan la razón. La que más sume, gana.» (54). El error: contar lo que encaja. La
    narradora: lo que encaja suma para varias hipótesis a la vez (la C de E1 cuenta para las tres); lo que decide es lo
    que tumba, y una sola inconsistencia sólida basta, como la nevera para el perro.
  - s08 (cap. IV): «Si una prueba es falsa, se te cae todo. Empieza de cero.» (56). El error: todo o nada ante una
    prueba dudosa. La narradora: antes te pedía que te fiaras de todo y ahora de nada, y las dos cosas le vienen bien;
    lo que toca es medir: quitas esa prueba, vuelves a contar y miras si la conclusión sigue en pie.
- **Cierre:** tres reglas (antes de pesar pruebas, escribe lo que das por hecho y pon todas las hipótesis en la mesa;
  cuenta lo que tumba, no lo que encaja: gana la menos inconsistente; quita la prueba más fuerte y mira si tu
  conclusión sigue en pie) y una sola tarea: el Lab 4B, la matriz completa.

**Canon nuevo que fija V9** (nada de esto estaba en los datos del curso; todo va sin fecha ni hora, así que no se
ordena contra la cronología del registro ni choca con ella; lo posterior debe respetarlo):
- **La reunión de análisis se ve por primera vez.** Es la de la misión 4 (`src/data/labs.ts:149`), sin fecha. En la
  pizarra, las cuatro pruebas del extracto de la lección, tal cual (`src/data/s4.ts:428-432`), y «ESPIONAJE» como la idea
  que la sala ya daba por buena. No es un fallo de nadie: es lo normal antes de un Key Assumptions Check.
- **El CISO** (sin nombre, `src/data/labs.ts:57`) pregunta qué busca el intruso para decidir qué proteger primero.
- **La abogada del diablo:** alguien del equipo, sin nombre, recibe ese papel y defiende H2 («¿y si es un rescate?»).
  Es su papel, no un error suyo; no «pierde».
- **La hoja de Key Assumptions Check** con dos supuestos: «no hay otra explicación» y «las pruebas son lo que parecen».
- **La nota al CISO:** juicio provisional (H1, la menos inconsistente con las cuatro pruebas del extracto), confianza
  «moderada · 4 pruebas de un extracto; aguanta sin E4», descartadas H2 (E2, E3, E4) y H3 (E3, E4), y vigilar E4. No es el informe final del caso,
  el que lee el consejo «el lunes» (`src/data/labs.ts:187,1144`).
- **PAPER CRANE en pantalla por primera vez:** sus tres mensajes pasan a ser canon de su voz (tutea, frases cortas,
  ironía; atajos de método, nunca una hipótesis; nunca confiesa haber plantado nada). Su ficha en pantalla repite solo
  lo que ya dice la sección: «célula de engaño · siembra pistas falsas» (`src/data/course-gcti.ts:74-76`).
- Los sospechosos del yogur son de la analogía, no del canon de Meridian.

**No se toca:**
- **El dosier de HALL OF MIRRORS** (`src/data/course-gcti.ts:78`): nada de strings en cirílico, horarios falsos ni «PAPER
  CRANE las plantó»; tampoco «espionaje industrial sistemático», «las alternativas se desmoronan» ni «caso cerrado».
  H1 sale la menos inconsistente porque así lo dice la lección (`src/data/s4.ts:441`), siempre como provisional y con
  cuatro pruebas. De E4 solo se dice lo que dice la lección: que es el tipo de prueba que un actor podría plantar; ni
  quién, ni si pasó, ni cómo.
- **El Lab 4B** (`src/data/labs.ts:862-930`): solo las cuatro filas del extracto con las valoraciones de la lección (E3
  contra H3 es I en la lección y N en el laboratorio: manda la lección). Nunca sus otras cuatro pruebas (loader propio,
  horario UTC+8, silencio público, exfiltración lenta en bloques pequeños), sus notas ni su mecánica.
- **El horario UTC+8:** fuera del vídeo. Es la prueba estrella de baja diagnosticidad del Lab 4B (`src/data/labs.ts:907`),
  una frase del Lab 4A (`:481`) y roza los «horarios falsos» del dosier; s4m3 no lo trae. El ejemplo de diagnosticidad
  nula es E1, el de la lección.
- **El Lab 4A** (`src/data/labs.ts:447-499`): ninguna de sus ocho frases.
- **E4 no se identifica con el certificado de V3 y V4** (`CN=updatesvc`): sería fijar que el ISAC lo vio en una campaña
  de espionaje, tocar la tercera IP del certificado (hueco 15 del registro) y rozar el dosier de DEEP WELL (kazuo, «una
  sola organización»). La fila se queda como la escribe la lección.
- **Cluster-A y Cluster-B** siguen separados: el vídeo no habla de clusters (`src/data/s4.ts:722-737`).
- Nada del Lab 3A, del Lab 3B ni del final de la campaña.
- **«6 meses»** sale tal cual en la lección y hereda el hueco 8 del registro (duración de la operación); el vídeo no
  pone fechas.
- No se culpa a nadie: ni a la sala por su primera idea ni a quien hace de abogada del diablo. H3 incluye «insider»
  porque es una hipótesis de la lección, con un icono genérico, nunca alguien de la plantilla.

### V10 · sp2m7 · Cápsula · «Ataques en los logs: spraying, traversal y amplificación DNS»

> **Aprobada por Lidia el 2026-10-04**, tal cual, con las cuatro decisiones de su hoja
> (`docs/reviews/2026-10-01-fichas-tanda2/decisiones.md`) y el cambio en la lección (fecha e IP del spraying, hecho ese
> día). RED MARROW habla con `sapi/Microsoft Laura` y un efecto nuevo, `telefono`, para no sonar como PAPER CRANE (Laura
> con `machine`, V9); la voz **no** fija su género. Rama `video-logs-halden`, que sale de `main` con V9 ya fusionado. Se
> graba con V11 (sp1m6), la primera de la tanda 3, cuya ficha se escribió el 2026-10-05. La versión vigente de escenas y guion será
> `video/logs-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en `video/logs-halden/out/script-notes.md`.
>
> **Guion congelado el 2026-10-04** con el visto bueno de Lidia (y el capítulo II rebautizado «La URL y el atasco»,
> porque la voz ya no habla de tubería). **Tras las revisiones**: 590 palabras, estimado 4:33 (~4:10 grabado). La tabla de escenas de abajo
> es la ficha original; lo que cambió al escribirlo, en `video/logs-halden/out/script-notes.md` (§ Revisiones):
> la MFA como «algo que solo tienes tú», la guardia sin parar el ataque, la nota «sal de la sala y sube cuatro plantas»
> (no «armario»), «codificada» en vez de «en clave», «account lockout» con la puerta del quinto fallo y no con el 0, y
> la voz sin «proveedor de identidad», «SOC» ni «DDoS» (siguen en pantalla).
>
> **Un ajuste que no pide el validador sino el canon:** el registro de la lección fecha el password spraying el 4-9,
> la misma noche del caso de sp4, y lo lanza desde una IP que no es de documentación. El vídeo lo pasa a la noche del 20
> al 21-10 con las mismas cuentas y horas, desde `192.0.2.157`, y propone aparte cambiar en la lección la fecha y la IP,
> a la vez. Motivos y alternativas, en `V10-sp2m7-decisiones.md`.
>
> **Revisada el 2026-10-01** (exactitud y canon, `revision-secplus.md`): MFA con responsable y fecha, el 403 explicado,
> IP de documentación, promesa antes de los 12 s y la guardia de madrugada en s05.

- **Carpeta:** `logs-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) ·
  objetivo **2.4** (indicators of malicious activity; confirmado en la cabecera de la lección,
  `src/data/secplus/sp2-part4.ts:5`) · adversario **RED MARROW** (sección sp2, `src/data/secplus/sections.ts:63-68`),
  dos mensajes interceptados, su primera aparición en pantalla · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **`sapi/Microsoft Laura` con el efecto
  `telefono`** (decidido el 2026-10-04): voz de llamada en banda estrecha y sin el anillo de `machine`, añadido al motor
  para V10 (`video/engine/scripts/adversary_fx.py`). La voz no cuenta como canon del género · música de V4 y V5
  (`Go On Going - Stayloose.mp3`).
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cuatro momentos: `zero` («check»),
  `served` («error»), `full` («alarm»), `second-lock` («lock»).
- **Duración:** suma de `s` **220 s**; renderizado estimado **unos 240 s (4:00)**, con los márgenes de la tubería y las dos
  voces del adversario. Dentro de 190–260. No se rellena. La suma no predice bien el renderizado (V5 salió a 0,89 veces su
  suma y V4 a 1,22), así que el primer borrador se mide por los dos lados: si se acerca a 190 s, se alargan s02 o s05, las
  de leer registros; si pasa de 255 s, se recorta s05.
- **Inserción:** en `src/data/secplus/sp2-part4.ts`, lección sp2m7, entre el check del password spraying (las 900
  cuentas, bloque de las líneas 121–135) y el párrafo final «Ya sabes leer un log o una gráfica y ponerle nombre al
  ataque…» (línea 136), como bloque `youtube`. Ese párrafo remata el vídeo casi palabra por palabra. Se fija en la suite
  `lesson videos` de `src/data/content.test.ts`. El check de justo antes cuenta otra noche parecida (900 cuentas, sin
  acierto): la voz no enlaza las dos.
- **Enfoque («tres rastros de una noche»):** miércoles 21-10, revisión de la mañana en el SOC. La cola trae tres cosas
  de la noche, y cada una deja una **forma** distinta en su registro: un origen que prueba muchas cuentas, una URL con
  puntos y barras, y un chorro de respuestas DNS que nadie pidió. El vídeo lee cada registro (evidencia), le pone nombre
  (interpretación) y decide qué hacer (regla). Es lo que pide la lección: «el examen describe un síntoma y espera que
  nombres el ataque» (`sp2-part4.ts:22`). RED MARROW firma los dos primeros con consejos de amigo que son mentira; el
  tercero no lo firma nadie, porque en un ataque reflejado quien lo lanza no aparece en tus registros. La caída del
  portal ya la atendió la guardia de madrugada: tras V5 y V5b hay quien mira de noche, y el vídeo no repite «nadie
  mira». No hace falta frase de puente: el vídeo no continúa ningún otro.

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Password spraying frente a brute force: mira la forma, no el volumen. Un solo origen contra muchas cuentas, un intento en cada una, a ritmo lento, y ningún bloqueo de cuenta (account lockout), porque está hecho para no llegar al umbral. Contra cualquier ataque de contraseña, lo más eficaz es MFA; además, lista de contraseñas prohibidas y bloqueo por origen, no por cuenta | Un bloque de pisos. Un manojo de llaves en una sola puerta, que se bloquea al quinto intento, frente a una sola llave muy corriente probada una vez en cada puerta, sin que ninguna salte. MFA es el segundo cerrojo: la llave gira y la puerta pide además algo que solo tú tienes (dibujado como el móvil o una llave física; nunca la palabra «código») | «Spraying: pocas contraseñas, muchas cuentas, sin lockout» · «Contra ataques de contraseña, lo más eficaz: MFA» |
| 2 | Directory traversal: secuencias `../` (o su versión codificada, `%2e%2e%2f`) en un parámetro de ruta para salir de la carpeta permitida. El código y los bytes de la respuesta dicen si se lo llevó. No es inyección (no hay comillas ni `OR 1=1`). Defensa: resolver la ruta completa (canonicalizar) y comprobar que sigue dentro de la carpeta; nunca filtrar solo el texto | La ventanilla de un archivo. El empleado saca documentos de un solo armario, y la nota del pedido dice «sal del armario, sube cuatro plantas y tráeme la lista de usuarios de la portería». La versión codificada es la misma nota escrita en clave | «Directory traversal: canonicalizar y confinar la ruta» |
| 3 | DDoS reflejado y amplificado (DNS amplification): respuestas DNS grandes que llegan de cientos de servidores legítimos a preguntas que tu servidor nunca hizo. Reflected, porque alguien preguntó con tu dirección falsificada; amplified, porque la pregunta es pequeña y la respuesta enorme. Las dos etiquetas valen a la vez. No es DNS poisoning, que te cambia a dónde vas. Se para antes de tu enlace (filtrado en el proveedor, servicio anti-DDoS) y en origen, cerrando los resolvers abiertos | Pedidos a domicilio que nadie hizo: alguien llama a cientos de restaurantes, pide el menú más grande y da tu dirección. Llamada corta, pedido enorme, y el que llamó nunca aparece en tu puerta. La calle se atasca antes de tu portal | «Respuestas DNS que nunca pediste: reflected y amplified» |

**Escenas:** seis, en tres capítulos (Una llave, muchas puertas · La URL y la tubería, rebautizado «La URL y el atasco» al congelar · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Tres rastros de una noche» | I Una llave, muchas puertas | 22 | La cola del SOC, «21-10 · 08:00 · revisión de la mañana», con tres filas en orden de hora, todas a la vez y a media luz, un icono cada una: una llave («03:10 · fallos de inicio de sesión · 1 origen · proveedor de identidad»), una carpeta («04:26 · peticiones con `../` · `hpa-portal-web-01`») y una tubería («05:40 · DNS entrante masivo · `hpa-portal-web-01`»). La primera frase habla de la cola entera («Tres rastros de esta noche en el puerto, y cada ataque deja una forma distinta en su registro»); al acabarla, título «Ataques en los logs» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «la forma · el nombre · qué hacer». Después, las tres filas se encienden juntas en una sola frase y el resto se atenúa | La promesa en los primeros 10 s: tres registros de una noche; al acabar, nombrar cada ataque por la forma que deja y decidir qué hacer · `queue, title, promise, rows` |
| s02-spray «Una llave en todas las puertas» | I | 46 | Se amplía la fila de la llave: el registro del proveedor de identidad («IdP de Halden») con las cinco líneas de la lección (`sp2-part4.ts:65-69`), fechadas `2026-10-21` y con origen `192.0.2.157`; la línea del OK queda atenuada para s03. Dónde mirar, por pasos: la columna `user` (cambia en cada línea), la columna `src` (siempre `192.0.2.157`), la hora (unos 40 s entre intentos). Resumen debajo: «180 cuentas · 1 intento por cuenta · 03:10–05:06 · cuentas bloqueadas: 0», con el 0 a 60 px. Nota pequeña: «este registro no guarda qué contraseña se probó». La imagen: un bloque de pisos; a la izquierda, un manojo de llaves en una sola puerta que se bloquea al quinto intento («umbral: 5 fallos»; contraejemplo, no pasó); a la derecha, una sola llave que prueba cada puerta una vez y ninguna salta. Encima, la matriz cuentas × contraseñas: la fuerza bruta llena una fila, el spraying una columna. Nombres: BRUTE FORCE y PASSWORD SPRAYING; al lado del 0, ACCOUNT LOCKOUT | Mirar la forma, no el volumen: un origen, muchas cuentas, un intento en cada una y ningún bloqueo · `log, users, src, pace, zero, one-door, every-door, matrix, spraying` |
| s03-mfa «Una puerta se abrió» | I | 38 | Se amplía la línea atenuada, `03:12:37 LOGIN OK user=r.haugen src=192.0.2.157`, y aparece la siguiente, nueva: `03:13:15 LOGOUT user=r.haugen · aplicaciones abiertas: 0` (la narradora la lee como dato y no especula por qué se fue). Junto a la línea del OK, «IdP de Halden · pide: contraseña». Mensaje interceptado. La tarjeta de la política junto a `Halden2026!`, con tres casillas en verde (mayúscula, cifras, símbolo) y el sello «cumple»; debajo, «y es de las primeras que prueba cualquiera». Tres acciones, una por frase y cada una se enciende al decirla: «esa cuenta: contraseña nueva y sesiones cerradas» · «bloquear el origen, no las cuentas» · «MFA y lista de contraseñas prohibidas en el proveedor de identidad · Sistemas · 30-11». La imagen vuelve: la misma puerta del bloque con un segundo cerrojo; la llave gira y la puerta pide además algo que solo tú tienes, dibujado como el móvil o una llave física | Nadie tuvo la culpa: la contraseña cumplía las normas, y el spraying apuesta justo por esas. Se bloquea por origen; lo más eficaz es MFA · `ok, logout, rules, not-fault, reset, block-src, mfa, second-lock` · **intercept** |
| s04-traversal «Una nota con indicaciones» | II La URL y la tubería | 42 | Se amplía la fila de la carpeta: el registro de accesos de `hpa-portal-web-01` (portal público de reservas de atraque) con las dos líneas de la lección (`sp2-part4.ts:61-62`), a las `04:26:14` y `04:26:21`, desde `192.0.2.157`. Dónde mirar: primero `file=`; luego cada `../` se enciende a la vez que un escalón en un plano de carpetas que sube hasta la raíz y baja a `etc/passwd`; después, `200` y `1834` ampliados: «se lo llevó». La imagen: la ventanilla del archivo y la nota del pedido. Nombre DIRECTORY TRAVERSAL; al lado, tachado, «inyección: sin comillas ni `OR 1=1`». Mensaje interceptado. Segunda línea: `%2e%2e%2f` se traduce carácter a carácter a `../` («la misma nota, en clave»); junto al `403 0`, la nota «403: el servidor no puede leer `shadow` · no es un filtro», con `shadow` en monoespaciada. En la voz, una frase: «La segunda la frenó el propio sistema: ese archivo solo lo lee el administrador. Ningún filtro la vio». La defensa, en el plano: el empleado sigue la ruta antes de moverse y, si acaba fuera del armario, no va: «resolver la ruta · comprobar que sigue dentro» | Puntos y barras en un parámetro de ruta, también en clave; el código y los bytes dicen si pasó; canonicalizar y confinar, no filtrar el texto · `access-log, param, climb, served, traversal, not-sqli, encoded, no-filter, canon, confine` · **intercept** |
| s05-amp «Pedidos que nadie hizo» | II | 48 | Se amplía la fila de la tubería: NetFlow entrante a `hpa-portal-web-01`, `05:40–06:05`, con filas `UDP · 198.51.100.61:53`, `198.51.100.140:53`, `198.51.100.203:53`, `198.51.100.212:53`… Dónde mirar, por pasos: la columna del puerto de origen (siempre 53), el contador «orígenes distintos: 340», el medidor «enlace de 1 Gb/s · 100 %» y, al lado, «consultas DNS del portal a esos servidores: 0». La imagen: el portal y cientos de repartidores que llegan a la vez con pedidos enormes; en un recuadro, alguien llama a los restaurantes y da tu dirección. Esquema del mecanismo, rotulado como tal (no sale del registro): «pregunta: 60 bytes · respuesta: 3.000 bytes». Nombres: REFLECTED (la dirección falsa) y AMPLIFIED (el pedido enorme), que se juntan en DNS AMPLIFICATION. Tachado: «DNS poisoning: te cambia a dónde vas; esto te llena la tubería». Pregunta para pensar. Respuesta: los 340 son servidores legítimos de terceros (resolvers abiertos); la calle se atasca antes de tu portal; se corta en la avenida: «filtrado en el proveedor · servicio anti-DDoS»; y en origen, «cerrar los resolvers abiertos». Después de la respuesta, para no destriparla, una línea: «guardia · 05:44 · aviso de caída · llamada al proveedor» | Respuestas a preguntas que nunca hiciste: reflejado y amplificado a la vez; se para antes de tu enlace, no en tu cortafuegos · `netflow, port53, sources, full, zero-q, delivery, reflected, amplified, not-poison, upstream, on-call` · **think** |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas, cada una con su icono (llave, carpeta, tubería); tarjeta final Alertópolis: «Ahora te toca: las preguntas de la lección» (sp2m7, 8 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (objetivo 2.4), una por escena de s02 a s05:
  - «Spraying: pocas contraseñas, muchas cuentas, sin lockout» (s02) (56)
  - «Contra ataques de contraseña, lo más eficaz: MFA» (s03) (48)
  - «Directory traversal: canonicalizar y confinar la ruta» (s04) (53)
  - «Respuestas DNS que nunca pediste: reflected y amplified» (s05) (55)
- **Think prompt:** «¿Bloqueas esas IP o llamas a tu proveedor?» (s05) (42). Llega después de nombrar el ataque y de su
  tarjeta, con el registro ya leído. Respuesta: al proveedor. Esas IP son servidores legítimos que el atacante usa de
  espejo, mañana serán otras, y tu enlace ya está lleno antes de que el tráfico llegue a tu cortafuegos. Justo después, la
  línea de la guardia enseña que eso es lo que se hizo a las 05:44.
- **Mensajes interceptados** (RED MARROW, `holdMs` ~3800):
  - s03: «Halden2026! Cumple todas tus normas. Así que es segura. Confía en mí.» (69). El error que corrige la
    narradora: que una contraseña que cumple las reglas de complejidad es segura. Las cumple, y justo por eso la eligió:
    es de las más previsibles que las cumplen. Lo arreglan la lista de contraseñas prohibidas y, sobre todo, MFA; más
    reglas de complejidad, no. De paso, el mensaje dice qué contraseña probó, cosa que este registro no guarda.
  - s04: «Borra los puntos y las barras de la URL y listo. Confía en mí.» (62). El error: filtrar el texto literal. Te lo
    recomienda porque ya te lo ha mandado en clave (`%2e%2e%2f`), y un filtro que busca `../` no lo reconoce. Aquí ni
    siquiera había filtro (el portal no tiene nada delante, `src/data/secplus/sp4-part3.ts:57`): la petición del 403 la
    frenó el propio sistema. La defensa es resolver la ruta y comprobar dónde acaba.
- **Cierre:** tres reglas y una sola tarea.
  1. Muchas cuentas, un intento en cada una y ningún bloqueo: spraying. Contra eso, MFA.
  2. Puntos y barras en una ruta, también en clave: traversal. Se resuelve la ruta; no se filtra el texto.
  3. Respuestas que tu servidor nunca pidió: DDoS reflejado y amplificado. Se para antes de tu enlace, en el proveedor.

  Tarea: las preguntas de la lección (sp2m7, 8 preguntas; las q1, q2, q4 y q8 tocan lo que cuenta el vídeo).
- **Se queda fuera** (sigue en la lección):
  - Ataques físicos (brute force físico, RFID cloning, environmental): `sp2-part4.ts:27`.
  - DNS poisoning y hijacking (el envenenamiento solo sale como trampa, en una frase), wireless (evil twin, rogue AP,
    deauthentication) y NTP `monlist`: `:31`; on-path, ARP poisoning, credential replay y malicious code: `:35`. Quiz q3.
  - Los ataques de aplicación salvo traversal: injection (solo como trampa), buffer overflow, replay, privilege
    escalation, CSRF y SSRF: `:54`. Quiz q7.
  - Criptográficos (downgrade, collision, birthday): `:90`. Quiz q5 y q6.
  - La tabla completa de síntoma, indicador y mitigación: `:97-114`.
- **Laboratorios:** ninguno de sp2 lee registros. spl2a clasifica actores, spl2b vectores de ingeniería social y spl2c
  elige mitigaciones tras un movimiento lateral (`src/data/secplus/labs-sp2.ts`), así que no hay solución que destripar.
  Dos precauciones:
  - spl2a tiene un DDoS de un colectivo hacktivista contra el portal de ferris. El vídeo no dice quién lanza su DDoS ni
    usa ese portal, para no dar la clasificación del laboratorio.
  - spl4a (sp4) pregunta qué fuente responde «qué cuenta inició sesión a las 03:12» (`src/data/secplus/labs-sp4.ts:93`).
    El vídeo enseña un registro del proveedor de identidad de otra noche y nunca nombra categorías de fuentes, así que
    no responde esa pregunta.

**Canon nuevo que fija V10** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Noche del martes 20 al miércoles 21-10-2026.** Queda después de todo lo fechado de Halden (el caso de septiembre y
  las fechas previstas de V5b del 2 al 16-10) y antes del plazo más largo de V5 (31-10); no toca ninguna.
- **El proveedor de identidad** se rotula como en V6: «proveedor de identidad» o «IdP de Halden». **El 21-10 solo pedía
  contraseña**: por eso acierta el spraying. V6 no enseña segundo factor en él.
- **21-10 · 03:10:02–05:06: password spraying** desde `192.0.2.157` contra el proveedor de identidad. Las cinco líneas son
  las de la lección (mismas cuentas y horas; cambian la fecha y la IP). En total, 180 cuentas, un intento por cuenta,
  unos 40 s entre intentos (180 intentos a ese ritmo acaban hacia las 05:06) y 0 cuentas bloqueadas. El umbral de
  bloqueo del puerto es de 5 fallos. Un solo acierto: `r.haugen` a las 03:12:37, con `Halden2026!`, que cumplía la
  política de contraseñas. La sesión se cierra a las 03:13:15 sin abrir ninguna aplicación, sin explicación. La
  contraseña no sale del registro: la dice el mensaje de RED MARROW.
- **21-10 · 04:26:14 y 04:26:21: directory traversal** desde `192.0.2.157` contra el visor de documentos
  (`/gate/viewdoc`) de `hpa-portal-web-01`, con las dos líneas de la lección. La primera sirve `/etc/passwd` (200, 1834
  bytes). La segunda, codificada, pide `/etc/shadow` y recibe un 403 porque el servidor no puede leer ese archivo (solo lo
  lee el administrador); no hay filtro ni nada delante del portal.
- **21-10 · 05:40–06:05: DDoS reflejado y amplificado por DNS** contra `hpa-portal-web-01`: 340 resolvers abiertos de
  terceros, todo desde el puerto 53 UDP, el enlace de 1 Gb/s del portal al 100 % y 0 consultas del portal a esos
  servidores. El portal no responde en esos 25 minutos y el ataque se para solo. Nadie lo firma: quien lo lanza no sale en
  ningún registro. Los resolvers de ejemplo son `198.51.100.61`, `198.51.100.140`, `198.51.100.203` y `198.51.100.212`,
  todos libres y en otro /24 que el atacante.
- **21-10 · 05:44: la guardia** recibe el aviso de caída del portal y llama al proveedor.
- **21-10 · 08:00: revisión de la mañana** de la analista del SOC (sin nombre, en segunda persona). Lo inmediato, sin
  fecha porque se hace esa misma mañana: contraseña nueva y sesiones cerradas para `r.haugen`; `192.0.2.157` bloqueada en
  el perímetro; el visor resolverá la ruta y la confinará a su carpeta; filtrado anti-DDoS en el proveedor. La mejora de
  fondo, con dueño y fecha: **«MFA y lista de contraseñas prohibidas en el proveedor de identidad · Sistemas · 30-11»**
  (lunes).
- **RED MARROW, primera aparición.** Tutea a la analista, frases cortas, ironía, como SILENT PAGER, pero su registro es
  otro: el del estafador amable, que da consejos de amigo que son mentira y cierra con «Confía en mí». La narradora lo
  presenta con lo que ya anuncia el jefe de sp2 antes del combate: vive de engañar, con correos falsos y memorias USB en
  el aparcamiento. Ningún texto usa un artículo ni un adjetivo que marque su género («Es RED MARROW»). La voz no lo fija
  (decisión de Lidia del 2026-10-04): igual que SILENT PAGER, que es «ella» y suena con Pablo, un vídeo posterior puede
  fijarlo.
- **Cierre de canon** (paso 8 del orden de trabajo), en `docs/superpowers/canon/glass-harbor.md`: la fila 52 sale de la
  cronología del incidente y pasa a una fila del 21-10; la 135 cambia IP y fecha; se cierra el hueco de la 245; y en §2 se
  anota que el 21-10 el proveedor de identidad solo pedía contraseña, con la MFA a cargo de Sistemas para el 30-11.

**No se toca:**
- El caso `IR-2026-0147` (3-9 y 4-9): ni sus fechas y horas, ni sus equipos, ni `svc_tosreport`, ni SILENT PAGER. Nada
  relaciona la noche del 21-10 con él.
- El dosier de RED MARROW (kits contra los operadores de grúas, el proveedor de mantenimiento, «GH compra acceso a través
  de terceros») y el nombre GLASS HARBOR. Nada insinúa que RED MARROW trabaje con otros adversarios ni que venda lo que
  consigue: la narradora no dice por qué se cerró la sesión de `r.haugen` (nada de «la guardó», «para después» ni «para
  venderla»).
- Ninguna IP del vídeo cae en `203.0.113.0/24`, la de SILENT PAGER, ni es `198.51.100.23`, que debe quedar neutra.
- El DDoS no se atribuye a nadie y no es el portal de ferris de spl2a.
- De `hpa-portal-web-01` no se menciona el FINDING #0147 del escaneo del 1-9 (`src/data/secplus/sp4-part3.ts:55`),
  ni el número 0147: el traversal es otro fallo, del visor de documentos.
- Los episodios de las lecciones que se parecen al caso (el `svchost32` de las 02:40 de sp2m6, la administradora que
  descarga manifiestos, el servidor de grúas y su dominio): no se mezclan. Por eso el traversal va a las 04:26 y no pide
  manifiestos.
- El check de las 900 cuentas que va justo antes del vídeo (`sp2-part4.ts:124`) es otra noche: la voz no lo enlaza.
- La fila «Inicios de sesión fallidos en la VPN» de la cola tranquila del SIEM (mañana del 4-9,
  `video/siem/src/data/s08-triage.ts:13`) sigue siendo ruido de fondo: el vídeo no la relaciona con nada.
- La VPN: el vídeo no dice nada de ella (sp4m8 tiene un check sin fecha sobre su «MFA», `src/data/secplus/sp4-part4.ts:452`).
- No se culpa a nadie: ni a `r.haugen` (su contraseña cumplía la política) ni a quien escribió la política. `r.haugen`
  no se desarrolla: ni nombre completo ni área.

**Tanda 3:**
- sp1m6 (Principal) y sp1m7 (Cápsula `openssl s_client -showcerts` con un intermedio ausente), como serie «Confianza».
- sp3m5 802.1X/VPN (Principal).
- s2m4 threads (Principal).
- s2m1 Kill Chain (Principal).
- s3m2 sandbox (Cápsula).
- sp3m4 zonas (Principal).

**Backlog:** filas 18–21 del ranking, todas como cápsulas. Las filas 18 a 20 forman la tanda 4 (2026-10-08); la 21 (ALE, YARA/Sigma, DR y RTO/RPO) es la tanda 5, con sus cuatro fichas (V24–V27) propuestas el 2026-10-14.

**Tanda 3** (abierta el 2026-10-05; 5 principales y 2 cápsulas, 4 de Security+ y 3 de GCTI). Fichas completas abajo, de
V11 a V17. Las decisiones de cada una, las preguntas para Lidia y lo que se decidió entre fichas, para aprobarlo en una
ronda: `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md`. Pasaron una revisión de exactitud y canon por pareja
(`revision-V11-V12.md`, `revision-V16-V17.md`, `revision-gcti.md`, en la misma carpeta) y la comprobación de límites con
un script.

| Nº | Lección | Formato | Carpeta | Se graba con |
|---|---|---|---|---|
| V11 | sp1m6 · criptografía: quién usa qué clave y por qué TLS es híbrido | Principal | `cripto-halden` | V10 |
| V12 | sp1m7 · PKI en la consola: el eslabón que falta, CRL y OCSP | Cápsula | `pki-halden` | V13 |
| V13 | s2m1 · la Cyber Kill Chain: basta con romper un eslabón | Principal | `kill-chain-eslabon` | V12 |
| V14 | s2m4 · de la foto a la película: activity threads y grupos | Principal | `hilos-pelicula` | V15 |
| V15 | s3m2 · lo que cuenta una muestra: triaje en sandbox | Cápsula | `sandbox-muestra` | V14 |
| V16 | sp3m4 · zonas de seguridad: dónde va cada cosa y qué pasa si falla | Principal | `zonas-halden` | sola |
| V17 | sp3m5 · por dónde se entra: 802.1X, VPN e IPSec | Principal | `fronteras-halden` | sola |

- Dos adversarios se estrenan: NULL CIPHER en V11 y BLIND ARCHITECT en V16. Las dos con la voz de Helena, que no usa ningún
  otro adversario, y efectos nuevos distintos (`cifrado` y `megafonia`, este con `"rate": -2`); el curso ya las escribe en
  femenino. Hay que añadir los dos efectos a `video/engine/scripts/adversary_fx.py` antes de renderizar V11 y V16.
- Fechas nuevas de Halden: V11–V12 del 3 al 12-11, V16 del 16 al 20-11 (con fases desde el 1-12) y V17 del 23 al 27-11.
  No pisan nada de lo publicado ni de V10.

---

### V11 · sp1m6 · Principal · «Criptografía: quién usa qué clave y por qué TLS es híbrido»

> Propuesta del 2026-10-04; guion escrito, revisado y congelado el 2026-10-05 (aprobado por Lidia). Primera parte de la serie «Confianza» (la sigue V12,
> sp1m7). Se graba en la misma sesión que V10 y su guion se escribe justo después de aprobarse. La versión vigente de
> escenas y guion será `video/cripto-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/cripto-halden/out/script-notes.md`.
>
> **Producido y publicado**: subido por la API el 2026-10-05 (YouTube `6jyHqrkMOZQ`, privado) y publicado por Lidia;
> 8:30, 10 escenas, 7 tarjetas, 2 preguntas, 3 mensajes de NULL CIPHER (voz `sapi/Microsoft Helena` con el efecto nuevo `cifrado`), voz de
> Lidia, música de V4 y V5. En la lección sp1m6, donde dice «Inserción», con su línea de entrada.
>
> **Vuelto a subir el 2026-10-10** (YouTube `SAx6KSeEOwU`, público el mismo día; `6jyHqrkMOZQ` ya no existe): tres frases
> regrabadas (s02-02, s07-02, s08-08, 8,3 s más cortas entre las tres) y el máster suave; queda en 8:22.
>
> **Revisada el 2026-10-05** (exactitud y canon, `revision-V11-V12.md`): la pintura ya dice su límite (no te dice con quién
> has mezclado, y eso lo pone el sello del servidor: s08, s09 y concepto 5, «sin ningún secreto previo»); las dos preguntas
> para pensar ya no usan nombres sin explicar ni llegan con la respuesta dada (s05 y s08); s06 va en condicional, rotulada
> como ejemplo y con el buzón, sin el portal de V10 de fondo; NULL CIPHER se presenta como «célula de acceso inicial», sin
> puertas ni llaves (son la imagen del spraying de V10, que se graba en la misma sesión); el mensaje de s02 ya no compara
> bits de RSA y AES. De los menores: «la huella de la oferta» en s04, «el sello encaja» en s07, la densidad del capítulo III
> en el plan de recortes, la línea de entrada, los escenarios de spl1c y el orden del curso. La voz de NULL CIPHER la decide
> la coordinación (Helena, `rate` 0, efecto nuevo `cifrado`).
>
> **Revisada otra vez el 2026-10-05, con el guion** (`video/cripto-halden/out/review-accuracy.md` y
> `review-naturalness.md`; detalle en `video/cripto-halden/out/script-notes.md`, «Revisiones»): los títulos de s05 y s08
> ya no contestan sus preguntas para pensar («Cómo se guarda una contraseña», «Pinturas en la carretera»); el mensaje de
> s06 dice el error que corrige la voz (que el hash adjunto prueba de quién es); la tarjeta de s08 usa el término del
> examen, key exchange; s06 se cuenta como hipótesis («imagínate que…»); y la pantalla sigue a la voz en «cuatro piezas»
> (s01), «bases de datos» (s02), «tu privada…» (s03, s07), «12,41» y «siempre igual de larga» (s04), «dos cuentas
> distintas» y «casi igual de rápida» (s05), «del color final sale» (s08), «el dueño de esa clave» (s09) y «el
> destinatario» (cierre).
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`. Las decisiones, con lo descartado, los riesgos y la
> pregunta para Lidia, están en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V11).

- **Carpeta:** `cripto-halden` · perfil `principal-yt` (380–600 s renderizados; objetivo ~8:30, sin rellenar) ·
  objetivo **1.4** (cryptographic solutions; lo confirma la cabecera de la lección, `sp/sp1-part4.ts:4`) · adversario
  **NULL CIPHER** (sección sp1, jefe FIRST KEY, `sp/sections.ts:43-50`), tres mensajes interceptados, **su primera
  aparición en pantalla** · voz `recording/lidia` con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del
  adversario, **nueva y decidida por la coordinación**: `"adversaryVoice": { "voice": "sapi/Microsoft Helena", "rate": 0,
  "fx": "cifrado" }`. Helena es la única voz es-ES instalada que no tenía adversario (Pablo es SILENT PAGER, GLASS VIPER y
  HOLLOW LANTERN; Laura, PAPER CRANE y RED MARROW), y la comparte BLIND ARCHITECT (V16–V17) con otro ritmo y otro efecto
  (`rate` −2 y `megafonia`). `cifrado` es un efecto nuevo, digital y seco (descrito en decisiones, punto 4). **Solo para V11**,
  si `cifrado` no llega antes del render, Helena con `machine`; el efecto con que se publique V11 es ya el de NULL CIPHER
  para siempre, y V12 lo hereda · música `Go On Going - Stayloose.mp3` (la única pista de `video/engine/music/LICENSES.md`,
  la de todos los vídeos desde V4) · en `video.json`, `"lesson": "sp1m6"` y `"adversary": "NULL CIPHER"`.
- **Etiquetas** (`video.json` → `"tags"`): criptografía, cifrado simétrico, cifrado asimétrico, clave pública, clave
  privada, hash, salt, key stretching, firma digital, non-repudiation, Diffie-Hellman, TLS, Security+.
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y seis momentos: `slot` («mail», la
  oferta cae en el buzón de la naviera), `anyone` («error», la oferta cerrada con la privada del puerto la abre
  cualquiera), `twins` («error», dos huellas iguales), `both-match` («error», la oferta falsa y su huella encajan),
  `seal-ok` («check») y `same` («ding», los dos lados llegan al mismo color).
- **Duración:** suma de `s` **480 s** (10 escenas); `wordBudget` = `s` × 2,7, unas 1.300 palabras, y el guion se escribe
  al ~95 % de cada presupuesto, como V6. Con la proporción de V6 (520 s de escenas, ~600 s estimados, 557 s renderizados,
  1,07 veces la suma), V11 daría **unos 550 s estimados y unos 510–515 s renderizados (8:30–8:35)** con el ritmo de
  Lidia (91–93 % del estimado en V7, V8 y V9). La suma predice mal (V5 salió a 0,89 veces y V4 a 1,22): el abanico va de
  427 a 586 s, dentro de 380–600 por los dos lados. El primer borrador se mide con `build-timeline --estimate`: si pasa de
  570 s, se recorta primero el capítulo III, el más cargado (las colisiones y MD5/SHA-1 de s04 en media frase y el resto en
  pantalla); después, los dos relojes del estiramiento de s05 en una frase, y luego la nota de la oferta de s09, solo en
  pantalla. Si baja de 420 s, se alargan s09 (leer la línea) y s02. No se rellena.
- **Inserción:** en `sp/sp1-part4.ts`, lección sp1m6, entre la lista de steganography, tokenization, data masking y
  blockchain (`:135-143`) y el párrafo final «Ya sabes qué hace cada primitiva…» (`:144-147`), como bloque `youtube`
  (`{ t: 'video', title, youtube, poster, transcript }`, como V6 en `sp/sp4-part4.ts:468-474`). Lo puede preceder una
  línea, como en V1 y V6: «Antes de pasar a la PKI, júntalo todo en el portal del puerto: quién usa qué clave y por qué una
  conexión usa las dos familias». Va al final porque recorre casi toda la lección y nada de lo que enseña llega antes que
  ella: las dos familias (`:26`), la regla de examen (`:44`), el híbrido (`:63-65`, `:84`), el hash (`:115`), salt,
  key stretching y la firma (`:120-122`). Y acaba con la misma pregunta que el párrafo final (`:146`), que manda a sp1m7,
  donde va V12. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:248`).
- **Enfoque («una línea, una oferta»):** martes 3-11. Una naviera se conecta al portal de reservas de atraque del puerto
  (`hpa-portal-web-01`, «portal público de reservas de atraque», `sp/sp4-part3.ts:56`) para recoger su oferta comercial para
  2027. Si miras esa conexión por dentro, una sola línea de `curl` lleva cuatro piezas de tres familias de criptografía. El
  vídeo la congela al principio como promesa («al final la lees entera») y la lee pieza a pieza al final. Entre medias,
  cuatro preguntas sobre la misma oferta, que son los cuatro reflejos que más castiga el examen: ¿quién puede leerla? (la
  pública del destinatario), ¿cómo se guarda la contraseña con la que entra la naviera? (hash con salt y stretching, nunca
  cifrada), ¿es del puerto y llega intacta? (firma, no un hash adjunto) y ¿cómo viaja? (híbrido). NULL CIPHER, «una célula
  de acceso inicial» (el anuncio de su jefe, `sp/sections.ts:47`), firma tres consejos con forma de manual técnico que dejan
  un hueco, y cada uno es un distractor de la propia lección. No ataca nada: solo aconseja. La línea de `curl` enseña además,
  a media luz, que el certificado del portal caduca el 11-11, que es la semilla de V12. **Para quien sigue el curso, V11 es
  el primer vídeo de Halden** (sp1), aunque pase en noviembre: no recuerda el caso de septiembre ni V10, y el sello se
  presenta desde cero.

**Conceptos (5) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Dos familias. Symmetric: una sola clave compartida cifra y descifra; es rápida y sirve para el volumen (AES), pero hay que hacerle llegar la clave al otro sin que nadie la vea (key distribution). Asymmetric: un par; la pública la tiene cualquiera, la privada no sale de su dueña, y lo que cierra una solo lo abre la otra. Es mucho más lenta (RSA, ECC), así que no cifra gigas: sirve para acordar claves y para firmar (`sp/sp1-part4.ts:26`, q1 `:163`) | La llave de siempre, con una copia para cada lado (y la pregunta de cómo le llega la copia), frente al buzón de la naviera: por la ranura echa cartas cualquiera, y abrirlo solo puede su dueña. En la voz, «llave» es solo la imagen («como la llave de casa»); el término es siempre «clave» | «Symmetric: una clave, rápida; asymmetric: un par, lenta» |
| 2 | Cifrar para alguien: con **su** clave pública, porque solo su privada lo abre (confidentiality). Con tu privada no se esconde nada: lo abre tu pública, que tiene todo el mundo (la nota de examen, `:44`, y el check `:70-79`) | Echar la oferta por la ranura del buzón de la naviera, no por la tuya | «Confidencialidad: cifra con la pública del destinatario» |
| 3 | Hash: una huella de longitud fija, de una sola dirección y sin clave, así que no es cifrado: no se descifra. Sirve para la integridad, porque un cambio mínimo cambia la huella entera. MD5 y SHA-1 tienen colisiones y están retirados (`:115`). Las contraseñas se guardan como huella, nunca cifradas: salt (un valor al azar distinto por cuenta, que hace distintas dos contraseñas iguales y deja inútiles las rainbow tables) y key stretching (sacar la huella miles de veces a propósito: bcrypt, PBKDF2, Argon2). Un hash más largo no basta: sigue siendo rápido (`:120-121`, check `:128-132`, q6 `:238`) | La huella del documento (en la voz, «la huella de la oferta»: identifica el documento, no a quien lo escribió, como la huella del certificado de V4, `video/pivot-infra/narration.json:196`). La sal: un dato al azar distinto en cada cuenta antes de sacar la huella. El estiramiento: sacarla miles de veces seguidas | «Hash: una sola dirección y sin clave; no es cifrado» · «Contraseñas: hash con salt único y key stretching» |
| 4 | Firma digital: la huella del documento, sellada con la clave **privada** de quien firma; cualquiera la comprueba con su pública. Da integridad, autenticidad y non-repudiation. Un hash adjunto solo da integridad: no dice quién escribió el documento (`:122`, q3 `:193`) | El sello de lacre del puerto: el anillo solo lo tiene el puerto; el dibujo del sello lo conoce todo el mundo. Es la imagen que V1 ya dio a DKIM («el sello de lacre de un dominio», `video/capas-halden/narration.json:87`), pero V11 la presenta desde cero | «Firma: tu privada; integridad, autenticidad, no repudio» |
| 5 | TLS es híbrido. Diffie-Hellman (ECDH, con curvas elípticas) deja a dos partes **sin ningún secreto previo** con un secreto común, sin enviarlo nunca; ese secreto es la session key, y con ella AES cifra todo el tráfico. Asimétrica para empezar, simétrica para lo demás (`:63-65`, `:84`, q2 `:169`, `:178`). Diffie-Hellman a solas no dice con quién has acordado la clave: eso lo pone el sello del servidor sobre el saludo, y que ese sello sea del puerto lo dice el certificado (V12) | La mezcla de pinturas: un color común a la vista de todos, un color secreto en cada lado, se cruzan las mezclas y los dos llegan al mismo color; quien mira solo ha visto mezclas, y una mezcla no se separa. Su límite, dicho en voz: la pintura no te dice con quién has mezclado. El color final se convierte en la llave de siempre del concepto 1: la copia que nadie tuvo que llevar | «Diffie-Hellman: secreto común sin transmitirlo» · «TLS híbrido: asimétrica acuerda, AES cifra el tráfico» |

La regla de examen que resuelve «la mitad de las preguntas de asimétrica» (`:44`) sale con sus dos imágenes y se repite en
el cierre: para que solo lo lea ella, su buzón (su pública); para que sepa que eres tú, tu sello (tu privada).

**Escenas:** diez, en cinco capítulos (Dos maneras de cifrar · Solo para sus ojos · La huella · El sello · El saludo).
Como en V6, el cierre vive dentro del último capítulo de contenido, así que el «o sea, que…» del capítulo V va en s09.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Una línea, cuatro piezas» | I Dos maneras de cifrar | 42 | Sello «martes 3-11 · Autoridad Portuaria de Halden» y una tira «portal de reservas de atraque» (sin nombre de equipo). Una terminal rotulada «prueba de conexión · desde fuera, como una naviera» ejecuta `curl -v https://reservas.haldenport.example/`; pasan en gris las líneas del saludo (`Client hello`, `Server hello`, `Certificate`, `CERT verify`, `Finished`) y se queda una, ampliada a 48–60 px: `SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519 / id-ecPublicKey`. Debajo, a media luz y sin leerlas: `issuer: CN=Confianza Global TLS Issuing CA 3`, `expire date: Nov 11 23:59:59 2026 GMT`, `SSL certificate verify ok`. La línea se parte en cuatro fichas, cada una con una interrogación. La primera frase habla de la línea entera («cuatro piezas»); al acabarla, título «Criptografía: quién usa qué clave» (hacia los 7 s, siempre antes de los 12) y la promesa en tres chips: «quién usa qué clave · hash y firma · por qué TLS es híbrido». La línea se encoge a una esquina con la nota «al final, la lees entera» | La promesa en los primeros 10 s: una conexión normal junta varias piezas de criptografía, y al final quien lo ve sabrá leerlas · `terminal, line, title, promise, pieces, later` |
| s02-familias «Una llave para dos, o un buzón» | I | 56 | A la izquierda, una cerradura y una llave con dos copias, una en el puerto y otra en la naviera: «la misma clave cierra y abre» · «rápida: discos, bases de datos, tráfico». Nombre SYMMETRIC · AES. La copia viaja por una carretera con una sombra al lado: «¿cómo le llega la copia sin que nadie la vea?». A la derecha, el buzón de la naviera: por la ranura echan cartas manos distintas («clave pública · la tiene cualquiera») y solo la dueña lo abre con su llave («clave privada · no sale de casa»). Rótulo «lo que cierra una, solo lo abre la otra». Nombre ASYMMETRIC · RSA, ECC. Barra de velocidad: AES «muy rápida» frente a RSA «muchísimo más lenta». Mensaje interceptado, con el rótulo de presentación «NULL CIPHER · célula de acceso inicial» (38); la voz: «Es NULL CIPHER, una célula de acceso inicial. Busca el primer hueco que no cierre». Respuesta: con la pública, es verdad, no hay secreto que repartir; pero la barra de RSA se queda corta ante unos gigas. Dos chips para cerrar: «simétrica: el volumen» · «asimétrica: acordar claves y firmar» | Simétrica, una clave compartida y rápida, con el problema de repartirla; asimétrica, un par, lenta, para acordar claves y firmar · `one-key, copies, fast, road, mailbox, slot, owner, pair, slow, families, roles` · **intercept** |
| s03-naviera «Solo para la naviera» | II Solo para sus ojos | 52 | «Oferta comercial 2027 · para una naviera · confidencial»: precios y bonificaciones que la competencia no debe ver. La pregunta: ¿con qué clave la cierras? Dos claves a la vista, rotuladas «pública de la naviera» y «privada del puerto». Mensaje interceptado. La respuesta por pasos: la oferta cerrada con la privada del puerto se abre con «la pública del puerto», que tiene una multitud de iconos: «la abre cualquiera» (`anyone`). Se rehace: la oferta cae por la ranura del buzón de la naviera («su pública», `slot`) y solo su llave la abre («su privada»). Regla grande: «cifras con SU pública». Nombre CONFIDENTIALITY. Nota pequeña, solo en pantalla: «TLS protege el camino · esto protege el documento, esté donde esté». Al pie, un aviso que vuelve en s07: «tu privada sirve para otra cosa · capítulo IV» | Confidencialidad: se cifra con la clave pública del destinatario; con la privada propia, lo lee cualquiera · `offer, two-keys, wrong, anyone, slot, only-her, rule, confidential, later` · **intercept** |
| s04-huella «Una huella no se descifra» | III La huella | 44 | La oferta entra en una máquina rotulada SHA-256 y sale una ristra corta y siempre igual de larga, `e3a1…9c07` (inventada, abreviada de 64 caracteres; no coincide con ningún hash del registro). La imagen: la huella de la oferta, pegada al documento (en la voz, siempre «la huella de la oferta», nunca la de quien la escribió). Se cambia un precio («12,40» pasa a «12,41») y la huella cambia entera. Un camino de vuelta, tachado: «una sola dirección · sin clave · no se descifra». Nombre HASH, con «no es cifrado» debajo y «integridad: ¿ha cambiado?». Después, dos documentos distintos con la misma huella, rotulados «colisión»: MD5 y SHA-1 con un sello «retirados»; SHA-256 y SHA-3, «hoy» (en la voz, media frase; el resto, en pantalla) | Un hash es una huella de longitud fija, de una sola dirección y sin clave; sirve para la integridad y no cifra; MD5 y SHA-1, retirados por colisiones · `machine, print, change, one-way, hash, collision, retired` |
| s05-contrasenas «Cómo se guarda una contraseña» | III | 58 | La pantalla de acceso a la zona de la naviera en el portal. Rótulo: «el portal no necesita leer tu contraseña: solo comprobarla», así que guarda su huella, no la contraseña cifrada. Antes de la tabla, dos trucos contados en llano y sin nombre, cada uno con su icono: «a cada contraseña, un dato al azar antes de sacar la huella» y «sacar la huella miles de veces seguidas, para que cada intento cueste». Una tabla rotulada «ejemplo · así no»: dos cuentas distintas con la misma contraseña y la misma huella (`7c1d…a4b0` dos veces, `twins`). Pregunta para pensar, con dos botones: «un dato al azar» y «miles de veces». La respuesta: el dato al azar, distinto en cada cuenta y guardado junto a su huella; la misma contraseña da huellas distintas (`2f9e…11c3`, `b80a…6d57`). Un catálogo de «huellas ya calculadas» (rainbow table) se tacha. Nombre SALT. Después, el otro truco, que no arregla las huellas iguales pero encarece cada intento: dos relojes con las palabras de la lección (`:121`): «quien entra: milisegundos, ni lo nota» frente a «quien prueba mil millones: una muralla» (solo en pantalla). Nombre KEY STRETCHING · bcrypt · PBKDF2 · Argon2. Tachado pequeño, solo en pantalla: «SHA-512 a secas: más larga, casi igual de rápida» | Las contraseñas se guardan como huella, nunca cifradas; salt hace distintas dos iguales; key stretching encarece cada intento · `login, compare, tricks, twins, choice, salt, catalog, stretch, clocks, not-longer, wrap` · **think** |
| s06-solo-huella «La huella sola no basta» | IV El sello | 36 | La naviera ya ha abierto la oferta con su llave y se pregunta dos cosas: «¿es del puerto?» y «¿la ha tocado alguien?». Mensaje interceptado. Después, el ejemplo, rotulado «ejemplo · así no · lo que propone NULL CIPHER» (45) y contado como hipótesis («imagínate que…»), sin el portal de fondo: por la ranura del buzón de la naviera echa cartas cualquiera; alguien escribe una oferta falsa, le adjunta su huella bien calculada y la echa por la ranura; la naviera comprueba la huella y encaja: «encaja, y es falsa» (`both-match`). Cerrar para la naviera tampoco dice quién escribió. Regla: «la huella dice que no cambió · no dice quién la hizo» | Un hash adjunto prueba la integridad de lo que llega, no quién lo escribió · `doubts, slot-again, fake, both-match, who` · **intercept** |
| s07-sello «El sello del puerto» | IV | 50 | La imagen: el sello de lacre del puerto. El anillo solo lo tiene el puerto («clave privada»); el dibujo del sello lo conoce todo el mundo («clave pública»). El puerto saca la huella de la oferta y la sella con su anillo. En la naviera, por pasos: vuelve a sacar la huella de lo que ha recibido; comprueba el sello con la pública del puerto: «el sello encaja con la huella que acaba de sacar» · «del puerto · intacta» (`seal-ok`). Variante: un precio cambiado, la huella cambia y el sello ya no encaja. Nombre DIGITAL SIGNATURE y tres chips: INTEGRITY · AUTHENTICATION · NON-REPUDIATION («el puerto no puede negar que la ofreció»). Vuelve el aviso de s03: «tu privada no esconde: firma». La pareja de reglas, con sus dos imágenes: «para que solo lo lea la naviera: su buzón» · «para que sepa que eres tú: tu sello» | La firma es la huella sellada con la privada de quien firma; se comprueba con su pública; da integridad, autenticidad y no repudio · `ring, design, seal, recompute, verify, seal-ok, tampered, signature, three, pair` |
| s08-mezcla «Pinturas en la carretera» | V El saludo | 56 | Vuelve la carretera de s02, con su sombra y su pregunta: «¿cómo le llega la copia de la llave?». La imagen, las pinturas, sin decir todavía qué viaja y qué no: un color común a la vista de todos; el puerto le añade su color secreto y la naviera el suyo; las mezclas se cruzan por la carretera (la sombra las ve); cada lado echa su secreto en la mezcla del otro y los dos llegan al mismo color (`same`). La sombra solo tiene mezclas: «una mezcla no se separa». Pregunta para pensar. Respuesta: «no viaja · cada lado lo calcula». Nombre DIFFIE-HELLMAN, y ECDH, «la misma idea con curvas elípticas». Bajo la sombra, el límite: «la pintura no dice con quién has mezclado» (41); en la voz, «Eso sí, la pintura no te dice con quién has mezclado. Te lo dice el sello, que ahora verás en la línea». Del color final sale la llave para dos de s02: «la copia que nadie tuvo que llevar · session key» | Diffie-Hellman (ECDH) deja a dos partes sin secreto previo con un secreto común, sin enviarlo nunca; ese secreto es la clave de sesión; y no dice con quién has mezclado · `road, common, secrets, swap, same, unmix, choice, dh, with-whom, session-key` · **think** |
| s09-linea «La línea, entera» | V | 50 | Vuelve la línea de s01, grande. Cada ficha se enciende al compás de la voz, con el icono de su imagen: `X25519`, la pintura («acuerdan la clave de sesión · ECDH»); `AES_256_GCM`, la llave para dos («cifra todo el tráfico · simétrica»); `SHA384`, la huella («comprueban que nadie ha tocado el saludo»); `id-ecPublicKey`, el sello («el servidor sella el saludo con su privada · has mezclado con el dueño de esa clave»). Rótulo HYBRID: «asimétrica para empezar · simétrica para todo lo demás». La oferta de s03, un momento: «la oferta, igual: el documento con una clave simétrica · esa clave, por el buzón de la naviera». Al final se encienden las líneas del certificado de s01 (`issuer: CN=Confianza Global TLS Issuing CA 3`) y una pregunta: «¿cómo sabe la naviera que esa clave pública es del puerto?», con «siguiente vídeo» | TLS es híbrido: asimétrica (ECDH y el sello del servidor) para empezar, simétrica (AES) para el tráfico; y la oferta, igual · `line-back, x25519, aes, sha, ec-key, hybrid, offer-too, question` |
| s10-recap «Tres reglas» | V | 36 | Tres tarjetas de reglas, una cada vez, con sus iconos (buzón y sello · huella · pintura y llave). Tarjeta final Alertópolis: «Tu turno: el laboratorio Crypto Toolbox» (spl1c, 12 necesidades, ≥80 %) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (objetivo 1.4), una por escena en s02–s05 y s07–s09; ninguna en s01, s06 ni el cierre. Con
  `"examTiming": "sentence-end"`, cada una espera a que acabe su frase y necesita unos 5 s de escena detrás: su cue va antes
  de la última frase de la escena (`families` antes de `roles`, `confidential` antes de `later`, `hash` antes de
  `collision`, `stretch` antes de `wrap`, `three` antes de `pair`, `dh` antes de `with-whom`, `hybrid` antes de
  `offer-too`).
  - «Symmetric: una clave, rápida; asymmetric: un par, lenta» (s02) (55)
  - «Confidencialidad: cifra con la pública del destinatario» (s03) (55)
  - «Hash: una sola dirección y sin clave; no es cifrado» (s04) (51)
  - «Contraseñas: hash con salt único y key stretching» (s05) (49)
  - «Firma: tu privada; integridad, autenticidad, no repudio» (s07) (55)
  - «Key exchange: Diffie-Hellman, secreto común sin enviarlo» (s08) (56)
  - «TLS híbrido: asimétrica acuerda, AES cifra el tráfico» (s09) (53)
- **Think prompts** (`holdMs` 4500):
  - «Dos cuentas, misma huella: ¿qué truco faltó?» (s05) (44), con los botones «un dato al azar» y «miles de veces». Llega
    con los dos trucos ya contados en llano, sin nombre, y con la tabla «así no» a la vista. Respuesta: el dato al azar, que
    la voz nombra entonces SALT; con él, la misma contraseña deja huellas distintas. El otro truco, que se nombra justo
    después (KEY STRETCHING), no lo arregla: hace más lento cada intento, pero dos contraseñas iguales seguirían dando la
    misma huella (la explicación del check, `:132`).
  - «Ese color final, ¿viaja por la carretera o no?» (s08) (46). Llega sobre la imagen, sin que nadie haya dicho antes «no
    se envía» y sin nombrar todavía la clave de sesión. Respuesta: no. Lo que viaja son las mezclas; el color final lo
    calcula cada lado y la sombra solo tiene mezclas (q2, `:178`).
- **Mensajes interceptados** (NULL CIPHER, uno por capítulo en I, II y IV; ninguno en el cierre; `holdMs` ~3800, 4000 los
  de s03 y s06, los más largos):
  - s02: «Cifrar los gigas con RSA. Sin secreto que repartir. Lógico.» (59). El error que corrige la narradora: usar la
    asimétrica para el volumen. La mitad cierta es la del problema que s02 acaba de plantear: con la pública, es verdad, no
    hay secreto que repartir. La conclusión, no: RSA es muchísimo más lenta y nadie cifra gigas con ella (q1, `:163`). Con
    la asimétrica se reparte la clave, no los gigas, y cómo, lo cuenta el capítulo V. La corrección no compara bits entre
    familias, y la voz dice «gigas», nunca «una copia de 2 TB» (`sp/labs.ts:143`).
  - s03: «Cifrar con la privada. Nadie más la tiene, nadie más lo lee. Lógico.» (68). El error: cifrar con la clave privada
    propia para dar confidencialidad, el distractor que la lección señala con nombre (`:44`). La primera mitad es verdad
    (nadie más tiene esa privada), y la conclusión no: lo que cierra tu privada lo abre tu pública, y tu pública la tiene
    todo el mundo (la explicación del check, `:79`). Eso no esconde nada; sirve para otra cosa, que llega en el capítulo IV.
  - s06: «Adjuntar el hash. Si la tocan, se nota. Si no, es del puerto. Lógico.» (69, `holdMs` 4000). El error: creer que
    un hash adjunto prueba de quién es. Prueba que lo que llegó no cambió (para eso sirve, y la voz nunca dice que «no sirve»), pero quien escribe una
    oferta falsa le adjunta su propia huella, y encaja. La huella dice que no cambió, no quién la hizo; para eso, la firma
    (q3, `:193`).
- **Cierre:** tres reglas y una sola tarea.
  1. Para que solo lo lea el destinatario, su buzón: cifras con su clave pública. Para que sepa que eres tú, tu sello: firmas con tu
     privada.
  2. Un hash es una huella: no se descifra. Las contraseñas se guardan así, con sal y despacio.
  3. Asimétrica para acordar la clave y firmar; simétrica para todo lo demás. Eso es TLS.

  Tarea: el laboratorio spl1c «Crypto Toolbox» (`sp/labs.ts:44-54`), que pide justo lo que enseña el vídeo: elegir entre
  Symmetric, Asymmetric, Hashing y Digital signature para doce necesidades. Las 8 preguntas de la lección cubren la mitad
  con temas que el vídeo deja fuera (q4, q5, q7 y q8), así que el laboratorio es la práctica que le corresponde.
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído):
  - Los niveles de cifrado (full-disk, partition/volume, file, database, record/field, transport): `sp/sp1-part4.ts:86-96`;
    check `:98-111`; quiz q4 (`:196-209`). Del transporte solo queda la nota en pantalla de s03.
  - La longitud de clave y ECC frente a RSA (ECC-256 ≈ RSA-3072; AES-128 y AES-256): `:84`; quiz q5 (`:211-224`). ECC
    sale solo como nombre de algoritmo asimétrico (s02) y en la línea de `curl` (s09).
  - Steganography, tokenization, data masking y blockchain: `:135-143`; fila de la tabla `:37`; quiz q7 (`:241-254`) y q8
    (`:256-269`).
  - La tabla de necesidades entera (`:29-39`): el vídeo usa cinco de sus filas, nunca la tabla.
  - Los detalles del saludo de TLS 1.3 (qué hace cada mensaje, el modo GCM, para qué sirve exactamente SHA-384): solo en
    pantalla, sin explicarlos.
- **Laboratorios:** el que toca es **spl1c «Crypto Toolbox»** (`sp/labs.ts:44-54`, datos `:133-203`), que clasifica doce
  necesidades en las cuatro familias. Como spl1c practica la tabla de la lección (`sp/sp1-part4.ts:29-39`), las reglas del
  vídeo contestan casi todo el laboratorio; no es destripar, porque la tabla va antes. **El vídeo enseña las reglas de la
  lección, que contestan el laboratorio, sin usar ninguno de sus escenarios**, que el guion tiene prohibidos tal cual: la
  copia de 2 TB (`sp/labs.ts:143`), el instalador (`:148`), el correo de la directora financiera (`:153`), «a server you
  have never contacted» (`:158`; por eso el concepto 5 dice «sin ningún secreto previo»), los portátiles (`:168`), el
  firmware (`:173`), el log encadenado (`:183`), el contrato del proveedor (`:188`) y el túnel VPN (`:198`). El vídeo no hace
  ningún juego de clasificar ni da una lista de casos con su familia, y manda al laboratorio para practicar. spl1a
  (`:17-32`, controles) y spl1b (`:33-43`, orden de un cambio) no se tocan.

**Canon nuevo que fija V11** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-11-03 (martes):** el día del vídeo. Una naviera, **sin nombre**, recoge en el portal de reservas su oferta
  comercial para 2027 (precios y bonificaciones; confidencial). No se nombra a nadie nuevo.
- **`reservas.haldenport.example` es el nombre público del portal de reservas de atraque** (`hpa-portal-web-01`,
  `sp/sp4-part3.ts:56`). Es el segundo nombre bajo `haldenport.example` después de `mx.haldenport.example`
  (`video/capas-halden/src/scenes/S02Spoof.tsx:141`), así que V11 sigue a V1 y V6 en la contradicción de dominios del
  registro (§5.2). Ninguna IP del portal sale en pantalla.
- **Su conexión el 3-11:** TLS 1.3, `TLS_AES_256_GCM_SHA384`, `X25519`, clave del servidor de curva elíptica
  (`id-ecPublicKey`) y «SSL certificate verify ok»: ese día el servidor enviaba la cadena completa. El propio servidor
  termina TLS (encaja con «sin WAF delante», `sp/sp4-part3.ts:57`).
- **Su certificado hasta el 11-11:** `CN=reservas.haldenport.example`, emitido por `Confianza Global TLS Issuing CA 3`, la
  CA ficticia de la lección (`sp/sp1-part4.ts:310-327`, con su raíz `Confianza Global Root`, `:301-306`); clave ECC P-256;
  válido del 11-11-2025 al 11-11-2026 a las 23:59:59 GMT (366 días, permitido para un certificado emitido antes del
  15-3-2026). La fecha de caducidad solo sale a media luz en s01: la recoge V12.
- **El portal tiene una zona privada por naviera**, con usuario y contraseña, y guarda esas contraseñas como hash con salt
  por cuenta y key stretching. La tabla «así no» de s05 es un ejemplo, no el portal. Son las cuentas de las navieras, no
  las de la plantilla: el proveedor de identidad del puerto (V6, V10) no sale.
- **La oferta va cifrada para la naviera y firmada por el puerto.** En la práctica, híbrida: el documento con una clave
  simétrica, y esa clave cerrada con la pública de la naviera (s09). No se dice dónde guarda el puerto su clave de firma.
  La oferta falsa de s06 es un ejemplo en condicional, no un hecho.
- **NULL CIPHER, primera aparición.** La narradora presenta a NULL CIPHER con el anuncio de su jefe (`sp/sections.ts:47`): «Es NULL
  CIPHER, una célula de acceso inicial. Busca el primer hueco que no cierre». En todo el vídeo, ni «puerta» ni «llave» para
  NULL CIPHER: son la imagen del spraying de RED MARROW en V10, que se graba en la misma sesión. Su registro, distinto del
  de SILENT PAGER (ironía y burla, tutea) y del de RED MARROW (consejos de amigo, «Confía en mí»): **habla como un manual de
  procedimiento**, en infinitivo y sin persona gramatical, con una razón técnica que suena impecable y lleva a la conclusión
  equivocada, y cierra siempre con «Lógico.». Usa la jerga (RSA, privada, hash) que la narradora traduce a imágenes. Solo
  da consejos: no ataca nada, no tiene IP, dominio ni equipo en pantalla. Voz: `sapi/Microsoft Helena`, `rate` 0, efecto
  `cifrado` (o `machine`, solo si `cifrado` no llega a V11; lo que se publique se queda). **Género:** ningún texto del vídeo
  marca el género («una célula» es texto del curso y concuerda con la palabra «célula»); la voz de Helena fija a NULL CIPHER
  como mujer, que coincide con «NULL CIPHER neutralizada» (`sp/sections.ts:49`). Se apunta así en el registro si Lidia lo confirma (por defecto, sí).
- **Comprobado contra la cronología:** 3-11 martes y 11-11 miércoles (Node). Queda después de todo lo fechado de Halden
  (V6 hasta el 28-10, V10 el 20-21-10, el plazo de V5 del 31-10) y antes de la ventana de V16–V17 (16–27-11) y de la MFA
  del proveedor de identidad (30-11, V10). El plan de red de V16, que se aprueba el 20-11, llevará `hpa-portal-web-01` a la
  DMZ por fases desde el 1-12: no choca, porque V11 no dice dónde vive el portal en la red y solo se conecta a él desde
  fuera.

**No se toca:**
- El caso `IR-2026-0147` (3 y 4-9) ni nada suyo: fechas, equipos, `svc_tosreport`, SILENT PAGER. Tampoco la noche del 20 al
  21-10 de V10: el portal sale como escenario y nada más; ni el traversal, ni el DDoS, ni el FINDING #0147 del escaneo del
  1-9 (`sp/sp4-part3.ts:55`).
- **Lo que pudo leer el traversal del 21-10.** V10 sacó `/etc/passwd` de este mismo equipo. Ningún vídeo dice qué pudo o no
  pudo leer: ni las contraseñas de las navieras, ni la clave del certificado, ni las ofertas. Por eso s06 va en condicional,
  con el buzón y sin el portal de fondo, y nadie cambia nada en el portal.
- **El dosier de NULL CIPHER** (`sp/sections.ts:49`): ningún certificado autofirmado, ninguna raíz instalada «temporalmente»,
  ningún almacén de confianza tocado, ningún lector de badges, la palabra «inventario» no sale y nadie firma «GH».
- **La pista del ASN** (`sp/sections.ts:106`): NULL CIPHER no tiene IP, dominio ni infraestructura en pantalla, y nada
  relaciona a NULL CIPHER con otro adversario ni con GLASS HARBOR (tampoco una imagen compartida: ni puertas ni llaves).
- El anuncio de su jefe habla de «cambios sin aprobar» (`sp/sections.ts:47`): el vídeo no enseña ningún cambio, aprobado o
  no.
- **CHG-2041** (rotación del wildcard interno `*.halden-port.local`, 6-9, `sp/sp1-part3.ts:70-83`): es otro certificado,
  interno y con otro dominio (con guion); V11 no lo menciona.
- La fila «Certificado próximo a caducar» de la cola tranquila del SIEM (4-9, `portal.puerto-halden.example`,
  `video/siem/src/data/s08-triage.ts:15`) sigue de fondo: V11 no la relaciona con el portal ni usa ese dominio.
- El proveedor de identidad de Halden y su MFA (Sistemas, 30-11, V10): las contraseñas de s05 son las de las navieras en
  el portal.
- La imagen del sello sale de V1, pero la voz no recuerda el correo de Lucía ni DMARC: ese correo es del caso de septiembre.
- Los «sistemas de manifiestos» que una naviera conectará en la lección de sp5 (`sp/sp5-part4.ts:27`) y los demás
  manifiestos de las lecciones (`sp/sp2-part4.ts:75`, `sp/sp5-part4.ts:109`, `:351`): la naviera de V11 recoge una oferta,
  no manifiestos.
- Ninguna huella de pantalla coincide con las del registro (`b41f0e7c…c7a2`, `9f2b7c…41d0`, `4e81a0…c92f`) ni con las de
  GCTI (`9f3a…e1`, `4c81…b3`).
- No se culpa a nadie: la tabla de s05 es un ejemplo de lo que no se hace, no un fallo del portal.

**Comprobación de límites** (recontada con Node tras la revisión, `.length` de JavaScript, el mismo cálculo que
`analyzeNarration`):
- 10 escenas en 5 capítulos (máximo 5). Suma de `s`: 480 s; estimado ~550 s y renderizado ~510–515 s, dentro de 380–600.
- 5 conceptos (4–6).
- 7 tarjetas de examen (5–8), una por escena como mucho, ninguna en la última; todas ≤ 58 caracteres (la más larga, 56),
  sin `{}[]|<>` ni flechas, marcas, viñetas o emoji.
- 2 preguntas para pensar (exactamente 2), ≤ 48 caracteres (44 y 46), `holdMs` 4500.
- 3 mensajes interceptados (2–4), uno por capítulo como mucho (capítulos I, II y IV) y ninguno en la escena final;
  ≤ 70 caracteres (59, 68 y 69); `holdMs` 3800–4000, dentro de 2500–4500; `video.json` lleva `"adversary": "NULL CIPHER"`.
- `wordBudget` por escena (`s` × 2,7): s01 113 · s02 151 · s03 140 · s04 119 · s05 157 · s06 97 · s07 135 · s08 151 ·
  s09 135 · s10 97 (total 1.295).
- Sin identificadores en la voz: `reservas.haldenport.example`, `curl`, `X25519`, `id-ecPublicKey`, los hashes y el emisor
  van en pantalla; la voz dice «el portal», «una curva elíptica», «la clave pública del servidor».

---

### V12 · sp1m7 · Cápsula · «PKI en la consola: el eslabón que falta, CRL y OCSP»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). Segunda parte de la serie «Confianza»: sigue a V11
> (sp1m6) con una frase de puente. Se graba en la misma sesión que V13. La versión vigente de escenas y guion será
> `video/pki-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en `video/pki-halden/out/script-notes.md`.
>
> **Producido y publicado**: subido por la API el 2026-10-06 (YouTube `zEhyYU7Vuwc`) y publicado por Lidia; resubido el
> 2026-10-16 con el máster suave (YouTube `IlOHl8Lmq_w`, el que lleva la lección); 3:53,
> 6 escenas, 4 tarjetas, 1 pregunta, 2 mensajes de NULL CIPHER (voz `sapi/Microsoft Helena` con `cifrado`, como en V11),
> voz de Lidia, música de V4 y V5. En la lección sp1m7, donde dice «Inserción», con su línea de entrada.
>
> **Revisada el 2026-10-05** (exactitud y canon, `revision-V11-V12.md`): la raíz está «ya en el trust store del cliente»,
> no «de serie» (tarjeta de s03 e imagen del ancla); la revocación, en condicional y solo con los dos motivos de la lección,
> sin decir cómo se filtraría una clave; y el plan de red de V16 se aprueba el 20-11 y va por fases desde el 1-12. De los
> menores: «la raíz no hace falta mandarla», la regla 1 del cierre con el autofirmado, la pregunta para pensar sin rótulos
> que la contesten, los 200 días justos, Infraestructura en vez de Sistemas, «desde ayer por la tarde», «y se pide otro con
> una clave nueva» y la tarjeta final.
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`. Las decisiones, con lo descartado y los riesgos,
> están en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V12); la voz de NULL CIPHER y la pregunta para Lidia son las de V11.

- **Carpeta:** `pki-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  **1.4** (lo confirma la cabecera de la lección, `sp/sp1-part4.ts:274`) · adversario **NULL CIPHER**
  (`sp/sections.ts:43-50`), dos mensajes interceptados, con la voz con que se publique V11 (`sapi/Microsoft Helena`,
  `rate` 0 y `cifrado`; V12 no tiene reserva propia: si V11 salió con `machine`, V12 también) · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música `Go On Going - Stayloose.mp3` · en `video.json`,
  `"lesson": "sp1m7"` y `"adversary": "NULL CIPHER"`.
- **Etiquetas** (`video.json` → `"tags"`): PKI, cadena de confianza, chain of trust, certificado intermedio, root CA,
  trust store, openssl s_client, revocación de certificados, CRL, OCSP, OCSP stapling, Security+.
- **Efectos (`sfx`):** los automáticos del motor y cinco momentos: `one-link` («error», la cadena con un solo
  certificado), `middle` («error», alguien en medio enseña su certificado), `ok` («check», `Verify return code: 0`),
  `revoke` («block») y `stapled` («lock», la respuesta grapada).
- **Duración:** suma de `s` **210 s** (6 escenas). Es la estructura de V10 (dos mensajes y una pregunta), que con 220 s de
  escenas estimó 273,5 s y, con el ritmo de Lidia (91–93 % del estimado), sus notas lo proyectan en ~4:10. Con 210 s, V12
  daría **unos 260 s estimados y 235–245 s renderizados (≈ 4:00)**, dentro de 190–260. Si el estimado pasa de 260 s, el
  validador solo avisa (como en V10), pero se recorta igual. La suma predice mal (V5 0,89 veces, V4 1,22), así que el primer
  borrador se mide por los dos lados: si pasa de 255 s, se recorta primero s05 (la privacidad de OCSP, solo en pantalla) y
  luego s04 (las dos URL, sin leerlas en voz); si se acerca a 190 s, se alarga s02, la lectura de la salida. No se
  rellena. s01 es la escena más apretada (65 palabras para el puente, el título, la promesa, la tira de la renovación y el
  mensaje de la naviera): si el título cae después de los 12 s, la tira de la renovación pasa al principio de s02.
- **Inserción:** en `sp/sp1-part4.ts`, lección sp1m7, entre el check de OCSP stapling (`:367-381`) y el párrafo de key
  escrow (`:382-385`), como bloque `youtube`. Lo puede preceder una línea: «Antes de seguir con la gestión de claves, míralo
  en una consola: una cadena a la que le falta un eslabón y cómo se entera un cliente de que un certificado ya no vale».
  Así el vídeo llega después de todo lo que enseña: la cadena (`:297-331`), la nota de examen (`:332-337`), el check del
  emisor desconocido (`:338-352`), self-signed (`:357`), la revocación (`:363-366`) y el check de stapling. Cuenta el
  mismo caso que ese check del emisor desconocido (`:341`), que quien ve el vídeo ya ha contestado: lo repasa en una
  consola, no lo destripa. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:248`).
- **Enfoque («el eslabón que falta»):** la semana después de V11. El certificado del portal de reservas caducaba el
  miércoles 11-11 (V11 lo enseña a media luz) y el lunes 9-11 por la tarde se instala el nuevo. El martes 10-11 a primera
  hora, una naviera avisa: desde la tarde anterior, su programa no conecta («unable to get local issuer certificate»). Con
  `openssl s_client -showcerts` se ve por qué: el servidor solo manda su certificado, sin la intermedia, y nadie puede subir
  por la cadena hasta una raíz conocida. Se arregla y se comprueba con el mismo comando. Después, la naviera hace la pregunta
  que abre la otra mitad de la lección: si un día revocáis este certificado, ¿cómo nos enteramos? CRL frente a OCSP, y la
  decisión del puerto, OCSP stapling, comprobada con `openssl s_client -status`. Más de la mitad del vídeo es consola. NULL
  CIPHER vuelve con dos consejos de manual: quitar la verificación y esperar a que caduque. **No se revoca nada ni se filtra
  ninguna clave:** la revocación va en condicional, «si un día…», y sin decir cómo se filtraría. Frase de puente para quien
  no vio V11: «En el vídeo anterior quedó una pregunta: cuando el portal te da su clave pública, ¿cómo sabes que es del
  puerto?».

**Conceptos (2) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La cadena de confianza. El certificado del servidor (leaf) lo firma una intermedia, y a la intermedia, la raíz. La raíz se firma a sí misma (self-signed) y ya está en el almacén de confianza del cliente (trust store), porque se reparte a los almacenes (`:357`, q3 `:486`); el servidor tiene que mandar su certificado y la intermedia, y la raíz no hace falta mandarla. «Emisor desconocido» quiere decir que falta la intermedia o que el certificado es autofirmado (`sp/sp1-part4.ts:297-331`, nota `:336`, check `:341-350`, q3 `:479-492`) | La cadena del ancla: el ancla (la raíz) ya está a bordo de tu barco, que es tu almacén de confianza; el eslabón del medio es la intermedia y el último es el certificado del portal. Si falta el del medio, el último cuelga de nada. Y un ancla que te tira otro barco no te sujeta: la raíz que vale es la que tu equipo ya tenía, no la que te mandan | «Issuer unknown: falta la intermedia o es self-signed» · «Root CA: self-signed y ya en el trust store del cliente» |
| 2 | La revocación. Un certificado puede dejar de valer antes de caducar (se filtra la clave privada, el dominio cambia de dueño: los dos motivos de la lección, sin decir cómo), y entonces se revoca ya, no se espera, y se pide otro con una clave nueva. CRL: una lista firmada por la CA que el cliente descarga cada cierto tiempo, y que puede ir horas o días por detrás. OCSP: se pregunta a la CA en el momento por ese certificado; respuesta fresca, pero con latencia, carga en la CA y la CA sabe qué visitas. OCSP stapling: el propio servidor trae la respuesta firmada y reciente, grapada al saludo, y el cliente no pregunta a nadie (`:365`, check `:370-379`, q4 `:494-507`) | El hotel que comprueba tu DNI: la lista de documentos robados que llega a recepción una vez al día (si te lo roban esta mañana, no sale hasta mañana); llamar a la policía con cada huésped (al momento, pero con cola, la policía saturada y sabiendo dónde duerme cada cual); y el huésped que trae, junto al DNI, un justificante sellado por la policía esta misma mañana | «CRL: lista periódica; puede ir horas por detrás» · «OCSP: estado al momento; stapling: lo trae el servidor» |

**Escenas:** seis, en tres capítulos (La cadena · ¿Sigue valiendo? · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «No encuentro al emisor» | I La cadena | 24 | La línea de V11 a media luz y, encima, la pregunta con la que acabó: «¿cómo sabes que esa clave pública es del puerto?» (la frase de puente). Al responder («te lo dice su certificado»), título «PKI: la cadena y la revocación» (hacia los 9 s, siempre antes de los 12) y la promesa en tres chips: «leer la cadena · arreglarla · saber si sigue valiendo». Después, una tira: «lunes 9-11 · por la tarde · certificado nuevo en el portal · el anterior caducaba el 11-11». Y el mensaje de la naviera: «martes 10-11 · 08:15 · desde ayer por la tarde nuestra integración no conecta con vuestro portal: `unable to get local issuer certificate`» | La promesa en los primeros 10 s y el puente con V11 · `bridge, title, promise, renewal, message` |
| s02-cadena «Un solo eslabón» | I | 42 | Terminal, «10-11 · 08:40»: `openssl s_client -connect reservas.haldenport.example:443 -showcerts`. La salida, de OpenSSL 3: `depth=0 CN = reservas.haldenport.example` · `verify error:num=20:unable to get local issuer certificate` · `verify error:num=21:unable to verify the first certificate` · `Certificate chain` con una sola entrada, `0 s:CN = reservas.haldenport.example` · `i:CN = Confianza Global TLS Issuing CA 3` · `a:PKEY: id-ecPublicKey, 256 (bit); sigalg: ecdsa-with-SHA384` · `v:NotBefore: Nov  9 00:00:00 2026 GMT; NotAfter: May 27 23:59:59 2027 GMT`, el bloque del certificado abreviado y, al final, `Verify return code: 21 (unable to verify the first certificate)`. Dónde mirar, por pasos y con el resto atenuado: la lista de la cadena, que solo tiene la entrada `0` (`one-link`); la línea `i:`, quién lo firmó; el error 20, «no encuentro al emisor». La imagen: la cadena del ancla, **sin rótulos todavía**: un ancla, un hueco y el último eslabón, el del portal. Pregunta para pensar, con dos botones: «raíz» e «intermedia». Con la respuesta llegan los rótulos: el ancla, «raíz · Confianza Global Root · ya está en tu equipo»; el hueco, INTERMEDIATE CA («Issuing CA 3 · no ha llegado»). Nombres LEAF, ROOT CA, TRUST STORE y CHAIN OF TRUST | El servidor solo manda su certificado y nadie puede subir hasta una raíz conocida: falta la intermedia (o, en otro caso, el certificado es autofirmado) · `terminal, chain-list, one-link, issuer, error-20, anchor, choice, intermediate, issuer-unknown, names` · **think** |
| s03-arreglo «El eslabón del medio» | I | 42 | «¿Cómo se arregla?». Mensaje interceptado (con «Vuelve NULL CIPHER», sin más presentación). Respuesta: entre la naviera y el portal aparece alguien que enseña su propio certificado; con la verificación quitada, la naviera cifra igual, pero para quien se ha puesto en medio (`middle`): «cifrado, sí · ¿con quién?». Después, la causa, sin culpas: «la CA entrega dos ficheros: el certificado y la cadena · se instaló uno» («de los despistes más comunes»). «09:10 · Infraestructura instala la intermedia» (la tira no recuerda ningún paso de verificación de un cambio). El mismo comando: `depth=2 CN = Confianza Global Root` · `depth=1 CN = Confianza Global TLS Issuing CA 3` · `depth=0 CN = reservas.haldenport.example`, todos `verify return:1`; la lista de la cadena, con `0` y `1`, y `Verify return code: 0 (ok)` (`ok`). Dónde mirar: el servidor manda dos; el tercero, la raíz, lo pone el equipo de la naviera desde su almacén. La raíz ampliada: «Subject = Issuer · se firma a sí misma». La cadena del ancla, completa: «la raíz no hace falta mandarla: ya la tienes» (44). El programa de la naviera conecta | La raíz es autofirmada y ya está en el almacén del cliente; el servidor manda su certificado y la intermedia; quitar la verificación no arregla nada · `fix, mitm, with-whom, two-files, installed, rerun, depths, ok, root, anchor-full, wrap` · **intercept** |
| s04-revocar «¿Sigue valiendo?» | II ¿Sigue valiendo? | 38 | La segunda pregunta de la naviera: «¿y si un día revocáis este certificado, cómo nos enteramos?». Rótulo con los dos motivos de la lección y nada más (`:365`): «un certificado puede dejar de valer antes de su fecha: se filtra la clave privada · el dominio cambia de dueño». Mensaje interceptado. Respuesta: junto al `NotAfter: May 27 … 2027` de s02, «faltan más de seis meses»; mientras tanto, quien tenga la clave puede presentarse como el portal, y los clientes le creerían. Sello REVOKE: «se revoca ya · y se pide otro con una clave nueva» (`revoke`). Después, el propio certificado dice dónde preguntar (`openssl x509 -noout -text`, dos líneas): `CRL Distribution Points: URI:http://crl.confianza.example/issuing3.crl` y `Authority Information Access: OCSP - URI:http://ocsp.confianza.example`, las de la lección (`sp/sp1-part4.ts:325-326`). La imagen: la recepción de un hotel con la lista de documentos robados, que llega una vez al día; un DNI robado esta mañana no sale hasta mañana. Nombre CRL: «lista firmada por la CA · el cliente la descarga cada cierto tiempo» | Una clave comprometida se revoca ya y se sustituye; la CRL es una lista periódica que puede ir horas por detrás · `question, reasons, wait, months, pretend, revoke, where, crl-url, hotel, list, crl` · **intercept** |
| s05-ocsp «Un justificante recién sellado» | II | 42 | El mismo hotel: recepción llama a la policía con cada huésped; respuesta al momento, pero tres chips: «cola (latencia) · policía saturada (carga en la CA) · sabe dónde duerme cada cual (privacidad)». Nombre OCSP. Después, el huésped trae, con el DNI, «un justificante de la policía · sellado · de esta mañana»; recepción solo comprueba el sello. Nombre OCSP STAPLING. La demo: «10-11», `openssl s_client -connect reservas.haldenport.example:443 -status` da `OCSP response: no response sent`. La mejora: «OCSP stapling en el portal · Infraestructura · 12-11». «12-11», el mismo comando: `OCSP Response Status: successful (0x0)` · `Cert Status: good` · `This Update: Nov 12 08:00:00 2026 GMT` · `Next Update: Nov 19 08:00:00 2026 GMT` (`stapled`). Dónde mirar: «good» y las dos fechas; la respuesta la firma la CA y la trae el portal | OCSP pregunta en el momento, con su coste; con stapling, el servidor trae la respuesta firmada y reciente, y el cliente no pregunta a nadie · `call, costs, ocsp, note, stapling, before, improvement, after, good, wrap` |
| s06-recap «Tres reglas» | III Para el examen | 22 | Tres tarjetas de reglas, cada una con su icono (la cadena del ancla · el sello de «revocado» · el justificante). Tarjeta final Alertópolis: «Tu turno: termina la lección y sus preguntas» (44) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Exam cards** (objetivo 1.4), una por escena de s02 a s05, cada una con su cue antes de la última frase de la escena
  (`examTiming: sentence-end`):
  - «Issuer unknown: falta la intermedia o es self-signed» (s02) (52). Llega después de la respuesta a la pregunta; la voz
    nombra antes, en media frase, el otro caso de la nota de examen (`:336`): el certificado autofirmado.
  - «Root CA: self-signed y ya en el trust store del cliente» (s03) (55). «Ya en», no «de serie»: la lección dice que la
    confianza en una raíz se establece repartiéndola a los almacenes (`:357`, q3 `:486`), y una raíz interna repartida por
    el puerto (V17, si algún día sale) también cabe.
  - «CRL: lista periódica; puede ir horas por detrás» (s04) (47)
  - «OCSP: estado al momento; stapling: lo trae el servidor» (s05) (54)
- **Think prompt:** «Emisor desconocido: ¿falta raíz o intermedia?» (s02) (45), `holdMs` 4500. Llega con la salida ya
  leída y la cadena del ancla dibujada sin rótulos, para que el dibujo no la conteste. Respuesta: la intermedia. La raíz ya
  está en el equipo de la naviera; lo que no llega es el eslabón del medio, y sin él no se puede subir del certificado del
  portal a la raíz. Los rótulos («ya está en tu equipo», «no ha llegado») salen con la respuesta.
- **Mensajes interceptados** (NULL CIPHER, uno por capítulo en I y II; ninguno en el cierre; `holdMs` ~3800):
  - s03: «Desactivar la verificación del certificado. Sigue cifrado. Lógico.» (66). El error que corrige la narradora:
    tomar el aviso por un estorbo. Sigue cifrado, sí, pero sin comprobar el certificado ya no sabes con quién: cualquiera
    que se ponga en medio enseña el suyo y tú cifras para él. Para eso está el certificado, que une una identidad a una
    clave pública (`sp/sp1-part4.ts:291`). Lo que se arregla es la cadena, no el aviso.
  - s04: «¿Clave filtrada? Esperar a que caduque el certificado. Lógico.» (62). El error: tratar la fecha de caducidad
    como si fuera la revocación. Quedan meses, y mientras tanto quien tenga la clave se hace pasar por el portal; acortar
    la validez no arregla una clave comprometida hoy (la explicación del check, `:379`). Se revoca ya y se pide otro
    certificado con una clave nueva; lo que importa después es cuánto tardan los clientes en enterarse. La voz no pone
    ningún ejemplo de cómo podría filtrarse la clave.
- **Cierre:** tres reglas y una sola tarea.
  1. «Emisor desconocido»: falta la intermedia, o el certificado es autofirmado. El servidor manda la intermedia; la raíz
     ya la tienes.
  2. Clave comprometida: se revoca ya y se cambia. Esperar a que caduque no es una opción.
  3. La CRL llega tarde; OCSP pregunta en el momento; con stapling, la respuesta la trae el servidor.

  Tarea: terminar la lección y sus preguntas. El vídeo va a mitad de sp1m7, antes de key escrow y de las raíces en hardware
  (`:382-441`), y seis de las ocho preguntas (CSR, wildcard, self-signed para un laboratorio, key escrow, TPM y KMS) tratan
  de lo que viene después; las que tocan el vídeo son la q3 y la q4.
- **Se queda fuera** (sigue en la lección):
  - CA y RA, el CSR y que la clave privada nunca viaja en él: `sp/sp1-part4.ts:295`; quiz q1 (`:449-462`).
  - Wildcard y SAN: `:358-359`; quiz q2 (`:464-477`). El certificado del portal es de un solo nombre.
  - Third-party frente a self-signed para un laboratorio: `:356-357`; quiz q5 (`:509-522`). «Autofirmado» sale solo en la
    tarjeta de s02 y la regla 1, como la otra causa del aviso, y en la raíz de s03.
  - Los campos del certificado: `:360`. En pantalla salen `s:`, `i:` y las fechas, sin explicar el resto.
  - Key escrow y key management: `:382-385`; quiz q6 (`:524-537`).
  - Las raíces de confianza en hardware (TPM, HSM, KMS, secure enclave) y la parte «Protect the CA's private keys → HSM» de
    la nota de examen: `:336`, `:386-441`; quiz q7 (`:539-552`) y q8 (`:554-567`); check `:427-441`. «La raíz se guarda
    offline» (q3) tampoco sale: el vídeo no enseña la CA por dentro.
- **Laboratorios:** ninguno de sp1 toca la PKI (`sp/labs.ts:16-55`: spl1a clasifica controles, spl1b ordena un cambio y
  spl1c elige familias criptográficas), así que no hay solución que destripar. Una precaución: la historia tiene tres
  cambios en el portal (el certificado nuevo, la intermedia y el stapling), y el vídeo no enumera los pasos de un cambio
  ni nombra el CAB, la ventana de mantenimiento o la verificación posterior, para no rozar spl1b (`:211-256`) ni CHG-2041
  (`sp/sp1-part3.ts:81`): el despiste no se cuenta como un cambio mal hecho.

**Canon nuevo que fija V12** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-11-09 (lunes), por la tarde:** Infraestructura (el área de los certificados del puerto: L. Ferrer es el dueño de
  CHG-2041, `sp/sp1-part3.ts:71`; nadie con nombre en pantalla) instala en el portal de reservas
  (`reservas.haldenport.example`, `hpa-portal-web-01`) el certificado nuevo, porque el de V11 caducaba el miércoles 11-11.
  Clave nueva ECC P-256, emisor `Confianza Global TLS Issuing CA 3`, `NotBefore` 9-11-2026 a las 00:00:00 y `NotAfter`
  27-05-2027 a las 23:59:59 GMT: **200 días justos** (de `notBefore` a `notAfter`, los dos incluidos, como cuentan los
  Baseline Requirements), el máximo de un certificado público de TLS emitido desde el 15-3-2026 (CA/Browser Forum); no se
  dice en voz. Se instala solo el certificado, sin el fichero de la cadena. No es culpa de nadie.
- **Desde el lunes 9-11 por la tarde** el programa de la naviera no conecta.
- **2026-11-10 (martes):**
  - **08:15:** la naviera (la de V11, sin nombre) avisa: «desde ayer por la tarde… unable to get local issuer
    certificate».
  - **08:40:** la analista (en segunda persona, sin nombre) lo comprueba con `openssl s_client -showcerts`: un solo
    certificado en la cadena.
  - **09:10:** Infraestructura instala la intermedia; la cadena llega hasta `Confianza Global Root` y la verificación da 0
    (ok).
  - Esa misma mañana, la naviera pregunta cómo se enteraría de una revocación. El certificado lleva las dos URL de la
    lección (`crl.confianza.example/issuing3.crl` y `ocsp.confianza.example`). Ese día, el portal no grapa la respuesta
    OCSP («no response sent»).
- **Mejora con responsable y fecha: «OCSP stapling en el portal · Infraestructura · 12-11».** El jueves 12-11, `-status`
  enseña una respuesta grapada, `Cert Status: good`, válida del 12 al 19-11 (8:00 GMT). **Desde el 12-11, el portal sale a
  Internet hasta `ocsp.confianza.example`** para traer esa respuesta: el plan de red de V16 no debe cortarlo.
- **No se revoca nada ni se filtra ninguna clave.** Toda la revocación va en condicional y sin decir cómo se filtraría.
- **La cadena pública y la interna.** Los nombres públicos bajo `haldenport.example` cuelgan de la CA pública ficticia de la
  lección. La CA interna del puerto, la de `*.halden-port.local` (CHG-2041), queda sin definir: no es Confianza Global
  (una CA pública no firma nombres internos), y su raíz la reparte el puerto a sus equipos.
- **NULL CIPHER**, con el registro que fijó V11 (manual de procedimiento en infinitivo, «Lógico.»), solo da consejos y no
  tiene nada que ver con el despiste de la cadena.
- **Comprobado contra la cronología:** 9-11 lunes, 10-11 martes, 11-11 miércoles, 12-11 jueves, 19-11 jueves y 27-05-2027
  jueves (Node). Las horas de la consola (`GMT`) son las que imprime OpenSSL; en noviembre Halden va una hora por delante
  (CET). Todo cabe en la ventana de V11–V12 (2–13-11) salvo la `Next Update` del 19-11, que es una fecha de validez y no un
  hecho. El 12-11 no choca con nada del registro.

**No se toca:**
- **El dosier de NULL CIPHER** (`sp/sections.ts:49`): ningún certificado autofirmado instalado como raíz, ninguna raíz
  «temporal», nadie añade ni quita nada del almacén de confianza de nadie, la palabra «inventario» no sale y nadie firma
  «GH». La raíz que sale es la de la CA pública ficticia de la lección, y vale porque ya está en el almacén del cliente.
  Por eso NULL CIPHER no propone «añadir la raíz» ni «aceptar el aviso». Y nada de «nadie sabía que caducaba»: la
  renovación llega antes de la caducidad, y lo que falta es el fichero de la cadena.
- **La pista del ASN** (`sp/sections.ts:106`): NULL CIPHER no tiene IP, dominio ni equipo; nada relaciona a NULL CIPHER
  con la avería de la cadena ni con otro adversario. El que se pone en medio en s03 es un dibujo genérico, sin nombre. Para
  NULL CIPHER, ni puertas ni llaves (la imagen del spraying de V10).
- **Cómo se filtraría una clave.** Es el portal del traversal del 21-10 (V10), que sacó `/etc/passwd` de ese equipo. La voz
  no pone ningún ejemplo («si alguien lee el fichero», «si entran en el servidor»): quien vio V10 lo juntaría con esa noche
  y entendería que la clave del portal pudo salir. Ningún vídeo dice qué pudo o no pudo leer el traversal.
- **CHG-2041** (`*.halden-port.local`, rotado el 6-9, `sp/sp1-part3.ts:70-83`): es el wildcard interno, con otro dominio;
  el certificado de V12 es el público del portal y su renovación no es ese cambio. Tampoco se dice que el puerto tenga o
  no un registro de sus certificados.
- La fila «Certificado próximo a caducar» del SIEM (4-9, `portal.puerto-halden.example`,
  `video/siem/src/data/s08-triage.ts:15`) sigue de fondo, sin relación con este certificado.
- El caso `IR-2026-0147`, la noche de V10 (el traversal y el DDoS del portal) y el FINDING #0147 (`sp/sp4-part3.ts:55`).
- El sitio del portal en la red: el plan de V16, aprobado el 20-11, lo llevará a la DMZ por fases desde el 1-12. V12 no
  lo enseña.
- Los navegadores: el vídeo no dice que avisen ni que no avisen. El fallo sale en el programa de la naviera.
- La imagen del pase firmado de V6 (SAML) y su recepción: V12 usa un hotel, no la recepción de un socio.
- Ninguna IP en pantalla.
- No se culpa a nadie: ni a Infraestructura por el fichero que faltó ni a la naviera por su pregunta.

**Comprobación de límites** (recontada con Node tras la revisión, `.length` de JavaScript):
- 6 escenas en 3 capítulos (máximo 3). Suma de `s`: 210 s; estimado ~260 s y renderizado ~235–245 s, dentro de 190–260.
- 2 conceptos (2–3).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última; ≤ 58 caracteres (52, 55, 47 y 54), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), 45 caracteres (≤ 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; 66 y 62 caracteres (≤ 70);
  `holdMs` ~3800 (2500–4500); `video.json` lleva `"adversary": "NULL CIPHER"`.
- `wordBudget` por escena (`s` × 2,7): s01 65 · s02 113 · s03 113 · s04 103 · s05 113 · s06 59 (total 566).
- Sin identificadores en la voz: el dominio del portal, los comandos, las URL de la CRL y de OCSP, los nombres de la CA y
  los códigos de error van en pantalla; la voz dice «el portal», «la intermedia», «la raíz», «no encuentro al emisor».

---

### V13 · s2m1 · Principal · «La Cyber Kill Chain: basta con romper un eslabón»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). Tanda 3; se graba en la misma sesión que V12 (sp1m7,
> cápsula). La versión vigente de escenas y guion será `video/kill-chain-eslabon/storyboard.json` + `narration.json`;
> qué se quedó fuera, en `video/kill-chain-eslabon/out/script-notes.md`.
>
> **Producido y subido**: por la API el 2026-10-06 (YouTube `WidodMPEs24`, privado hasta que Lidia lo publique); 8:04,
> 10 escenas, 7 tarjetas, 2 preguntas, 3 mensajes de GLASS VIPER (voz `sapi/Microsoft Pablo` con `machine`), voz de
> Lidia, música de V4 y V5. En la lección s2m1, donde dice «Inserción», sin línea de entrada (como V9).
>
> **La penalización del ranking manda en el diseño** (L=1, plan §3, fila 15): el lab2a ya practica qué fase es cada
> evento, así que el vídeo no recita el orden. Da el porqué (por qué van en fila, por qué basta con romper una, por qué
> una fase se deduce, por qué conviene llegar antes) y una sola demo, la reconstrucción de la propia lección. Las
> decisiones, con la alternativa descartada, están en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V13).
>
> **Revisada el 2026-10-05 (exactitud y canon, `revision-gcti.md`):** sin prometer de más en s02 (romper un eslabón
> que tienes a tu alcance frustra ese intento, no al atacante, que puede volver a empezar); en s07, saltar antes solo
> donde ves antes, y solo para quien actúa sobre la alarma (s2m1q5); «las tres siguientes»; «registros de lo que tienes
> cara a internet» en vez de «registros públicos»; en s04, «leer, comprimir y sacar», nunca «buscar» carpetas; y la
> imagen común del PDB, «la etiqueta del taller», ya asoma en s05 para que V14 y V15 la hereden.

- **Carpeta:** `kill-chain-eslabon` · perfil `principal-yt` (380–600 s renderizados; objetivo ~8 min, sin rellenar) ·
  objetivo GCTI **Intrusion Analysis** (dominio del curso de S2, `src/data/course-gcti.ts:32`, y de las diez preguntas
  de s2m1, `src/data/s2.ts:123-243`); las tarjetas llevan `"objective": "Intrusion Analysis"` e insignia «GCTI» ·
  adversario **GLASS VIPER** (`src/data/course-gcti.ts:36`), tres mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V3 y V7
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`,
  `video/diamond-e7/narration.json:6`, `video/attack-piramide/narration.json:11-15`) · música de V4 a V9
  (`Go On Going - Stayloose.mp3`, la única de `video/engine/music/LICENSES.md`).
- **`video.json`:** `"profile": "principal-yt"`, `"track": "gcti"`, `"adversary": "GLASS VIPER"`, `"lesson": "s2m1"`,
  la música de arriba y `"tags"`: «Cyber Kill Chain», «kill chain», «Lockheed Martin», «análisis de intrusiones»,
  «intrusion analysis», «weaponization», «spearphishing», «threat intelligence», «inteligencia de amenazas», «GCTI».
  Título de YouTube: «La Cyber Kill Chain: basta con romper un eslabón | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; preguntas con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500.
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cinco momentos: `alert` («alarm», la
  ficha del 5 de marzo, como en V3), `break` («block», el eslabón que se rompe), `beacon` («ping2», el mismo sonido que
  V3 dio al beacon), `late` («error», las alarmas que llegan tarde) y `first-cut` («lock», el primer corte posible en
  el equipo).
- **Duración:** suma de `s` **454 s** (10 escenas); `wordBudget` a 2,7 palabras/s: 97, 151, 130, 151, 140, 103, 135,
  124, 113 y 81 (1.225 palabras). Estimado de `build-timeline --estimate` ~9:05 (V9: 458 s de escenas, 9:14 estimado);
  real con la voz de Lidia ~8:15–8:25 (V9 quedó al 91 %, en 8:25). Las dos cifras caben en 380–600. La suma predice mal
  (V5 salió a 0,89 veces la suma y V4 a 1,22), así que el primer borrador se mide por los dos lados: si el estimado pasa
  de ~580 s, se funde s06 en s05 (−20 s) y luego se recorta s09; si baja de ~420 s, se alarga s04, la demo.
- **Inserción:** en `src/data/s2.ts`, lección s2m1, entre el segundo check de la demo («In the EDR chain, the schtasks
  line and the winhlp.exe→443 line…», bloque `:101-115`) y el párrafo de cierre «Cada intrusión analizada produce una
  kill chain documentada…» (`:116-119`), como bloque `youtube`:
  `{ t: 'video', title: 'La Cyber Kill Chain: basta con romper un eslabón', youtube: '<id>', poster: 'videos/kill-chain-eslabon-poster.png', transcript: 'videos/kill-chain-eslabon-transcript.txt' }`.
  Como V9 en s4m3: el orden queda lección, checks, vídeo y laboratorio, porque el vídeo resume la lección entera (las
  fases, la reconstrucción, la frontera entre lo visto y lo deducido, llegar antes y los límites) y acaba mandando al
  Lab 2A. Todo lo que enseña ya lo ha presentado la lección antes de ese punto (tabla `:21-32`, callouts `:37` y `:47`,
  usos `:41`, reconstrucción `:68-85`, frontera `:89`). El párrafo de cierre, que manda a s2m4 y a la matriz de Courses
  of Action, sigue funcionando después. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:248-284`),
  junto a los demás.
- **Lo que se lee no se deletrea:** equipo, dominios, IP, ruta, nombre de la tarea y del adjunto van en pantalla; la voz
  dice qué son («una estación de ingeniería de propulsión», «un dominio que imita al de Meridian», «el servidor que lo
  envió de verdad», «un acceso directo disfrazado de PDF»). Ninguna excepción. La voz no nombra VELVET CICADA: dice «el
  atacante» o GLASS VIPER, que presenta en el primer mensaje como el nombre con el que sigues a quien opera dentro y a
  su programa (lo mismo que V3, `video/diamond-e7/narration.json:139`).
- **Enfoque («¿qué le queda por hacer?»):** el vídeo abre con la alerta que ya enseñaron V3 y V7: el 5 de marzo de
  madrugada, una estación de ingeniería de propulsión de Meridian llama a un dominio que nadie conoce
  (`video/diamond-e7/src/scenes/S01Hook.tsx:196-197,277,286`; `video/attack-piramide/narration.json:35`). Antes de
  decidir nada, necesitas saber por dónde va el atacante, porque eso dice qué le falta (es el encargo de la misión 2,
  `src/data/labs.ts:72-73`, y el del jefe de la sección, «reconstruye sus kill chains más rápido de lo que avanzan»,
  `src/data/course-gcti.ts:37-38`). Así que vuelves al principio, al lunes 2 de marzo, con la reconstrucción de la
  lección. La alerta sale **sin el código E7 ni el informe MER-2026-019**, que presenta s2m3: solo fecha, hora, equipo y
  «dominio desconocido», que ya están en pantalla en V3 y V7. GLASS VIPER provoca tres veces con frases que suenan a
  verdad, y la narradora le da la razón en el dato y se la quita en la conclusión, como en V7 y V8. Al final, de vuelta
  al 5 de marzo, la cadena llega hasta C2 y la séptima fase no aparece en lo que tienes (`src/data/s2.ts:113`); el vídeo
  no dice si se llegó a tiempo (V3 enseña E9 dos días después). No hace falta frase de puente: en el orden del curso es
  el primer vídeo de S2. Una frase sitúa a quien no ha visto nada: eres la analista de inteligencia de Meridian, una
  aeroespacial.

**Conceptos (5) y su imagen:**

Una sola imagen para todo el vídeo, con un detalle distinto en cada concepto (como la cocina del yogur en V9): **la
casa y la caja trampa**. Recon: mira la casa desde la acera. Weaponization: en su taller mete un aparato en una caja con
pinta de otra cosa. Delivery: la caja llega a tu puerta. Exploitation: alguien de casa la abre y el aparato se enciende.
Installation: el aparato esconde una copia de la llave en la maceta (la misma imagen de persistencia que V7,
`video/attack-piramide/narration.json:47`). C2: el aparato le avisa cada minuto, «sigo aquí» (V7 lo llamó «llama a
casa», `:95`). Actions on Objectives: entra y se lleva los planos. Y dentro del aparato, a veces, **la etiqueta del
taller** donde lo montó: es la imagen común de la ruta PDB, que heredan V14 (el enlace fuerte) y V15 (cosida en el cuello
de una prenda). Se dibuja con un solo componente, igual en los tres vídeos, con la ruta en monoespaciada; V13 la enseña
sin ningún valor de ruta.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La Kill Chain (Lockheed Martin) cuenta una intrusión como siete fases que el atacante tiene que completar **en orden**: cada una necesita la anterior. De ahí la asimetría: él necesita la cadena entera; al defensor le basta romper un eslabón de los que tiene a su alcance (Weaponization y casi siempre Reconnaissance quedan fuera). Eso frustra **ese intento**, no al atacante: puede volver a empezar, pero desde el principio y habiendo enseñado cómo trabaja (`src/data/s2.ts:18`; s2m1q4, `:162-167`) | Los siete pasos del ladrón. Si nadie abre la caja, no hay llave escondida, ni aviso, ni planos: puede mandar otra, pero **esta** se ha quedado en la puerta | «Kill Chain: al defensor le basta romper un eslabón» |
| 2 | Cada línea de la reconstrucción es prueba de una fase, y lo que decide la fase es qué pasa y dónde: llevar el artefacto hasta la víctima es Delivery (las cabeceras; el remitente que imita a Meridian es oficio de la entrega, no Reconnaissance, s2m1q10); ejecutar código al abrirlo, Exploitation; quedarse, Installation (la tarea programada, s2m1q3); el latido periódico es C2, el canal que permite la misión, no la misión (s2m1q9) | Cada línea enciende su viñeta: la caja en la puerta, la caja abierta, la llave en la maceta, el «sigo aquí» | «Remitente verosímil: Delivery, no Reconnaissance» · «Beacon periódico: C2, no Actions on Objectives» |
| 3 | Lo visto y lo deducido. Weaponization ocurre en el espacio del atacante: no se observa, se infiere del artefacto entregado (un acceso directo disfrazado de PDF dentro de un ZIP; también metadatos, la herramienta con que se montó, rutas de compilación). Reconnaissance casi nunca se ve, salvo en los registros de lo que tienes cara a internet, como tu web (`src/data/s2.ts:37,89`; s2m1q2 y q8) | El taller del ladrón, detrás de una puerta cerrada: no lo ves nunca, pero la caja que dejó cuenta cómo la preparó, y a veces trae por dentro hasta la etiqueta del taller | «Weaponization no se observa: se infiere del artefacto» |
| 4 | Llegar antes. Dónde saltan tus detecciones mide lo tarde que llegas: si todo salta en Actions on Objectives, el atacante ya hizo lo demás sin que lo vieras. Para saltar antes hay que ver antes (registros del correo, del equipo: «earlier-phase visibility is needed», s2m1q5), y detectar no es parar: cada control que **corta** a la izquierda del C2 te ahorra todas las fases siguientes. Y sirve para hablar: «lo paramos en Delivery» (`src/data/s2.ts:41,89,176`). En el propio equipo, lo primero que se puede cortar es Exploitation, porque la entrega pasa en la pasarela de correo, que es un control de red (s2m1q7) | Enterarte cuando ya faltan los planos, frente a que la caja no pase de la puerta. Desde dentro de casa, lo primero es que al abrirla no se encienda nada | «Detectar solo en la última fase es llegar tarde» · «En el equipo, lo primero que cortas: Exploitation» |
| 5 | Los límites. El modelo encaja bien con intrusiones con malware y fases en fila, y peor con un insider, credenciales válidas o ataques a servicios en la nube (SaaS); por eso se completa con ATT&CK y el Diamond Model (`src/data/s2.ts:47`; s2m1q6) | Quien vive en la casa, o tiene una llave de verdad, no necesita caja: la cadena se queda con huecos | «Insider con acceso legítimo: la Kill Chain encaja mal» |

**Escenas:** diez, en cinco capítulos (Siete pasos · Leer las pruebas · Lo que no ves · Llegar antes · Límites y
examen). Como en V6, el resumen final vive dentro del último capítulo.

| Escena | Cap. | s | Qué se ve | Qué se aprende · marcas (`requiredCues`) |
|---|---|---|---|---|
| s01-alerta «Una llamada que nadie esperaba» | I Siete pasos | 36 | El SOC de Meridian, de noche. Una ficha de alerta grande con los datos que ya enseñaron V3 y V7: «05-03-2026 · 02:13 UTC», «ENG-WS-041 · ingeniería de propulsión», «llama a `update-svc-cdn.com`» y, en rosa, «dominio desconocido» (sin «E7» ni número de informe). Debajo, «¿qué le queda por hacer?». La ficha se atenúa y entra el título «La Cyber Kill Chain» con «basta con romper un eslabón» debajo, antes de los 10 s. La promesa en tres chips: «leer cada fase en las pruebas · separar lo que ves de lo que deduces · decidir dónde cortar». Tira de contexto: «Meridian Dynamics · aeroespacial · tú, su analista de inteligencia». Al final, un calendario que retrocede hasta «lunes 02-03» | La promesa en los primeros 10 s: saber en qué fase va una intrusión dice qué le falta al atacante y dónde se puede cortar · `alert, title, promise, back` |
| s02-cadena «Siete pasos, en orden» | I | 56 | La imagen: una casa en una calle y el plan del ladrón en siete viñetas que se dibujan una a una (acera, taller, caja en la puerta, caja abierta, llave en la maceta, «sigo aquí», los planos). Bajo cada viñeta, su nombre en pantalla: Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command & Control y Actions on Objectives, con «Cyber Kill Chain · Lockheed Martin» en pequeño (la voz no lee la lista: cuenta la historia y dice que los nombres están en pantalla). Las viñetas se enganchan como eslabones: cada una cuelga de la anterior. Mensaje interceptado. Respuesta: la viñeta de la caja abierta se rompe («nadie la abre») y las tres siguientes pasan a gris, con «esta se queda en la puerta»; dos marcadores: «él: necesita las siete, en orden» · «tú: te basta con romper una a tu alcance». Al lado, pequeña, una caja nueva que vuelve a la acera: «si lo intenta otra vez, empieza de cero». La tarjeta, con la cadena ya quieta | Las fases van en orden y cada una necesita la anterior; el atacante las necesita todas y al defensor le basta romper un eslabón a su alcance, que frustra ese intento · `house, seven, names, chain, break, grey, asymmetry` · **mensaje** |
| s03-correo «La caja en la puerta» | II Leer las pruebas | 48 | Las cabeceras de la lección tal cual (`src/data/s2.ts:68-74`), rotuladas «pasarela de correo · 2026-03-02 09:41 UTC». Dónde mirar, por pasos, con lo demás atenuado: `From` con `meridian-careers.com` y la etiqueta «parece de casa»; `Return-Path` y `Received` con `mx1.cdn-sync-status.example`, «quien lo envió de verdad» (la IP de `Received` se queda como en la lección, sin resaltar); el asunto, «Candidatura - Ingeniero de propulsion (CV adjunto)»; la línea del adjunto, atenuada para s05. Sin línea `To:` y sin «RR. HH.» en pantalla. A la derecha se enciende la viñeta de la caja en la puerta y entra el nombre DELIVERY: «llevar el artefacto hasta la víctima». Junto al `From`, una ficha «¿Reconnaissance?» que se tacha: «investigar a Meridian fue antes · usarlo para que el correo entre y se abra es entrega». La tarjeta, con las cabeceras ya atenuadas | Las cabeceras son prueba de Delivery y enseñan la infraestructura real del envío; el remitente que imita a Meridian es oficio de la entrega (s2m1q10, `src/data/s2.ts:243-256`; check `:92-100`) · `headers, from, real-sender, subject, delivery, not-recon` |
| s04-equipo «Dentro del equipo» | II | 56 | La cadena del EDR de la lección (`src/data/s2.ts:76-83`), «host ENG-WS-041 · mismo día», línea a línea; la que explica la voz se amplía, el resto se atenúa, y a la derecha se enciende su viñeta. `09:44:12 explorer.exe` abre `CV_Ingeniero.pdf.lnk` y `09:44:13 powershell.exe -nop -w hidden -enc …`: EXPLOITATION, «se ejecuta código al abrirlo» (la caja abierta). `09:44:19 escribe C:\ProgramData\winhlp.exe` y `09:44:20 schtasks /create /tn WindowsUpdateCheck … /sc onlogon`: INSTALLATION, «quedarse» (la llave en la maceta). `09:45:02 winhlp.exe`, con un conector dibujado (no el carácter de flecha, como V7, `video/attack-piramide/src/scenes/parts/ProcessTree.tsx:40`), hasta `TLS update-svc-cdn.com:443 (beacon 60s)`: COMMAND & CONTROL, «llamar a casa» (el «sigo aquí»). Pregunta para pensar, con la línea del beacon sola. Respuesta en dos columnas: «C2: el canal que permite la misión» y «Actions on Objectives: leer las carpetas de diseño, comprimirlas, sacarlas» (los ejemplos de s2m1q9, `src/data/s2.ts:229-241`; la voz se queda en «leer, comprimir y sacar» y nunca dice «buscar» ni «recorrer» las carpetas, que es el ítem más difícil del Lab 2A, `src/data/labs.ts:263-265`); la línea del beacon cae en la primera. La tarjeta. Cierre del capítulo: las cuatro fases vistas, en fila, cada una con su hora | Abrir el adjunto es Exploitation; la tarea programada, Installation; el latido periódico es C2 y no la misión (check `:101-115`) · `edr, open, exploitation, drop, task, installation, beacon, c2, mission, wrap-ii` · **pregunta** |
| s05-taller «El taller que no ves» | III Lo que no ves | 52 | Mensaje interceptado. La imagen: el taller del ladrón tras una puerta cerrada, fuera de cuadro; delante, la caja que dejó en tu puerta, que se abre por capas. En paralelo se amplía la línea del adjunto: `CV_Ingeniero.zip (contiene: CV_Ingeniero.pdf.lnk)`, rotulada «un acceso directo que se hace pasar por un PDF, dentro de un ZIP», con la nota de la lección «inferida: el LNK dentro del ZIP se construyó en el entorno del actor» (`src/data/s2.ts:85`). De la caja salen tres pistas, en una lista en pantalla (las del callout, `:37`): «cómo está hecho el adjunto · con qué herramienta se montó · rutas de compilación (PDB)»; la tercera lleva el dibujo de **la etiqueta del taller** (el componente común con V14 y V15), en blanco, sin ningún valor de ruta. En voz, media frase: «y a veces, por dentro, hasta la etiqueta del taller donde la montó». Nombre WEAPONIZATION, con una lupa: «no se observa · se deduce» | Weaponization ocurre en el espacio del atacante: no la ves, la deduces del artefacto que te entrega (s2m1q2 y q8, `src/data/s2.ts:132-144,215-227`) · `reply, door, box, lnk, inferred, clues, weaponization` · **mensaje** |
| s06-frontera «Visto, deducido y sin ver» | III | 38 | La fila de las siete fases como mapa de lo que sabes. En cian, con un reloj y su línea de registro: Delivery, Exploitation, Installation y Command & Control, «observadas: hay un registro con hora». Weaponization, discontinua y con la lupa: «inferida». Reconnaissance, en gris, con la viñeta de la acera borrosa: «casi nunca la ves, salvo en los registros de lo que tienes cara a internet, como tu web» (sin nombrar la VPN, que es un ítem del Lab 2A, `src/data/labs.ts:223`). Actions on Objectives, vacía: «sin pruebas todavía». La tarjeta. Cierre del capítulo | La frontera entre lo observado, lo inferido y lo que no ves (`src/data/s2.ts:89`) · `map, observed, dashed, absent, empty, wrap-iii` |
| s07-izquierda «Enterarte tarde» | IV Llegar antes | 50 | Mensaje interceptado. La fila de fases con alarmas. Primero, todas en Actions on Objectives; la viñeta, una caja fuerte vacía: «te enteras cuando ya faltan los planos»; las seis fases anteriores se tiñen de rosa, «ya hechas, sin que lo vieras». Antes de mover nada, un chip: «para saltar antes, hay que ver antes», con «registros del correo · del equipo» debajo, en pequeño. Después, las alarmas se reparten hacia la izquierda, cada una sobre una fuente que mira esa fase; la que salta antes del C2 solo apaga las de su derecha cuando alguien actúa sobre ella (un candado o una mano encima): «cada paso que paras de verdad te ahorra los siguientes». Una alarma que suena sola no apaga nada. Un bocadillo, «lo paramos en Delivery», con «cuatro palabras que lo dicen todo». La tarjeta | Dónde saltan tus detecciones mide lo tarde que llegas; para saltar antes hay que ver antes, y cada paso que se corta antes le quita todos los siguientes (s2m1q5, `src/data/s2.ts:170-183`) · `alarms-right, late, done, see-first, shift, act, saved, language` · **mensaje** |
| s08-cortar «Lo primero que cortas» | IV | 46 | Dos zonas: la pasarela de correo, «en la red · antes del equipo», y la estación de ingeniería. Pregunta para pensar, con Delivery y Exploitation resaltadas. Respuesta (s2m1q7, `src/data/s2.ts:200-213`): la entrega pasa en la pasarela, que es un control de red; en el propio equipo, lo primero es que el acceso directo no pueda lanzar PowerShell. A su derecha, «borrar el programa» y «cortar el beacon», en gris: «también sirven, pero ya ha avanzado más». La tarjeta. Vuelve la ficha del 5 de marzo sobre la fila de fases: el marcador en Command & Control y Actions on Objectives vacía, «en lo que tienes, la séptima no aparece» (`:113`). Cierre del capítulo | En el equipo, el primer eslabón que se puede romper es Exploitation; saber la fase dice qué le falta al atacante · `gateway, host, first-cut, later, today, wrap-iv` · **pregunta** |
| s09-limites «Cuando no hay caja» | V Límites y examen | 42 | Vuelve la casa: alguien que vive en ella, o que tiene una llave de verdad, coge los planos; las viñetas del taller, la caja y la puerta se quedan vacías y la cadena, con huecos. Tres chips (`src/data/s2.ts:47`): «insider con acceso legítimo · credenciales válidas · servicios en la nube (SaaS)». Rótulo: «encaja bien: intrusiones con malware y fases en fila». Dos fichas que la completan: ATT&CK, «el cómo, técnica a técnica», y Diamond Model, «cada paso, en cuatro esquinas». La tarjeta | Los límites del modelo y por qué se completa con ATT&CK y el Diamond Model (s2m1q6, `src/data/s2.ts:185-198`) · `insider, gaps, limits, fits, complements` |
| s10-reglas «Tres reglas» | V | 30 | Tres tarjetas de reglas, una cada vez, cada una con su viñeta en miniatura (la cadena rota, la caja que se abre por capas, la alarma a la izquierda); tarjeta final Alertópolis: «Tu turno: Lab 2A · Kill Chain Mapping» | Reflejos · `recap, rule-1, rule-2, rule-3, lab2a, endcard` |

- **Tarjetas de examen** (dominio Intrusion Analysis), una por escena en s02, s03, s04, s06, s07, s08 y s09 (ninguna
  en s01, en s05 ni en el cierre). Cada una espera al final de su frase y lleva ~5 s de escena detrás:
  - «Kill Chain: al defensor le basta romper un eslabón» (s02, 50)
  - «Remitente verosímil: Delivery, no Reconnaissance» (s03, 48)
  - «Beacon periódico: C2, no Actions on Objectives» (s04, 46; sale después de la respuesta a la pregunta)
  - «Weaponization no se observa: se infiere del artefacto» (s06, 53)
  - «Detectar solo en la última fase es llegar tarde» (s07, 47)
  - «En el equipo, lo primero que cortas: Exploitation» (s08, 49; sale después de la respuesta a la pregunta)
  - «Insider con acceso legítimo: la Kill Chain encaja mal» (s09, 53)
- **Preguntas para pensar** (`holdMs` 4500, cada una una decisión con dos opciones):
  - «Ese beacon, ¿C2 o Actions on Objectives?» (s04, 40). Respuesta: C2. Es el canal que le permite la misión, pero no
    es la misión: Actions on Objectives sería leer las carpetas de diseño, comprimirlas y sacarlas (s2m1q9). Antes de la
    pregunta, la voz ya ha dicho qué es un beacon («el programa llama a casa cada minuto; eso es un beacon»).
  - «En el propio equipo, ¿Delivery o Exploitation?» (s08, 46). Respuesta: Exploitation. La entrega pasa en la
    pasarela de correo, un control de red que va antes del equipo; dentro del equipo, lo primero que se puede impedir
    es que el acceso directo lance PowerShell. Más tarde también se puede cortar, pero ya ha avanzado más (s2m1q7).
- **Mensajes interceptados** (GLASS VIPER, uno en los capítulos I, III y IV; ninguno en el cierre; registro de V3 y V7:
  tutea, dos frases cortas, ironía en la segunda, sin marcar su género):
  - s02 (cap. I): «Tú tienes que acertar siempre. A mí me basta con una vez.» (57). El error que corrige la narradora:
    el tópico de que el defensor tiene que acertar siempre y el atacante una vez. La voz, más o menos así: «Para colarse
    una vez, quizá. Pero para llevarse los planos necesita que le salgan todos los pasos, y en orden. A ti te basta con
    cortar uno de los que tienes a tu alcance. ¿Que lo vuelve a intentar? Claro. Pero empieza de nuevo, y tú ya sabes
    cómo prepara la caja.» Nunca que un eslabón roto acaba con el atacante: frustra ese intento (s2m1q4). En esa
    respuesta la narradora presenta a GLASS VIPER: el nombre con el que sigues a quien opera dentro y a su programa.
  - s05 (cap. III): «Mi taller no lo verás nunca. Esa parte te la pierdes.» (53). El error: que lo que no ves no lo
    puedes saber. Tiene razón en el dato (nadie le vio montar el adjunto) y se equivoca en la conclusión: la caja que
    dejó en tu puerta cuenta cómo la preparó. Eso es inferir Weaponization.
  - s07 (cap. IV): «Tú vigila tus planos, que es lo importante. Lo demás, ni lo mires.» (66). El error: vigilar solo la
    última fase, la del daño. Claro que le conviene: si solo miras el final, te enteras cuando ya ha hecho todo lo
    demás. «Para que salte antes, primero tienes que ver antes: registros del correo, del equipo. Y cada paso que paras
    de verdad te ahorra todos los que venían detrás.»
- **Cierre:** tres reglas y una sola tarea.
  1. Siete pasos y en orden: él los necesita todos; a ti te basta con romper uno de los que tienes a tu alcance, y si
     vuelve a intentarlo, empieza de cero.
  2. Cada prueba, a su fase: el correo es la entrega y el latido es C2, no el objetivo; y lo que no ves, como su
     taller, lo deduces de lo que te deja.
  3. Cuanto más a la izquierda cortes, más pasos le quitas, y para eso hay que ver antes: si todo salta en la última
     fase, llegas tarde.

  Tarea: el Lab 2A (Kill Chain Mapping), doce eventos de esta intrusión que practican justo lo que el vídeo no recita.

**Se queda fuera** (y dónde está):
- La tabla de las siete fases con sus ejemplos (`src/data/s2.ts:21-32`): sale como viñetas de la imagen y como nombres en
  pantalla; la voz no la recorre fila a fila. El orden lo practica el Lab 2A y la pregunta s2m1q1 (`:123-130`).
- La matriz de Courses of Action y el «qué hacer en cada fase» (`:118`, lección s2m2): el vídeo dice dónde cortar, nunca
  con qué acción de la matriz.
- El check del ZIP al principio (`:50-58`) y el de las cabeceras (`:92-100`): el vídeo llega a lo mismo en s03, pero no
  los repite como pregunta.
- De Reconnaissance, solo una frase («casi nunca la ves, salvo en los registros de lo que tienes cara a internet, como
  tu web», que traduce los «logs públicos» de `:37`); el ejemplo de la
  tabla (perfiles de ingenieros en una red profesional, `:24`) sale solo como viñeta.
- «Kill chains comparadas revelan patrones del adversario» (`:118`): es V14.
- La ruta PDB concreta (`src/data/s2.ts:840,874,882`): V13 la nombra como tipo de pista, sin valor; la enseña V14.
- Qué pasó después del 5 de marzo (E9, `src/data/s2.ts:623`): es de V3 y de V14.

**Laboratorios:**
- **Lab 2A** (`src/data/labs.ts:205-278`, clasifica 12 eventos en su fase): es la penalización L. El vídeo solo lee la
  reconstrucción de la lección y nunca enseña ni clasifica los eventos que son solo del laboratorio: el escaneo de
  banners de la VPN, las pruebas del LNK contra antivirus, el canal de respaldo por una API de almacenamiento en la
  nube, la enumeración de recursos compartidos, los RAR en `C:\ProgramData\tmp`, los 650 MB, el beacon de 90 s, los
  «cuatro buzones de RR. HH.» ni «una analista de RR. HH. abre el LNK». Tampoco dice que el atacante «busque» o
  «recorra» carpetas (s04 se queda en «leer, comprimir y sacar»). Por eso el Lab 2A es la tarea del final: practica
  lo que el vídeo no recita.
- **Lab 2B** (`:279-339`, vértices del diamante): el vídeo no reparte nada en vértices; el Diamond Model sale solo como
  nombre en s09.
- **Lab 2C** (`:340-393`, Courses of Action): ninguna acción se rotula como Discover, Detect, Deny, Disrupt, Degrade,
  Deceive ni Destroy. La voz habla de «cortar», «parar» y «que salte una alarma».

**Canon nuevo que fija V13** (lo posterior debe respetarlo):
- **Ningún dato nuevo de la intrusión.** Todo lo que sale en pantalla ya existe: la alerta del 2026-03-05 a las 02:13 UTC
  con `ENG-WS-041` y `update-svc-cdn.com` como «dominio desconocido» (V3, `video/diamond-e7/src/scenes/S01Hook.tsx:196-197,277,286`),
  y la reconstrucción del 2-3 tal cual la escribe la lección (`src/data/s2.ts:68-85`), con la IP de `Received`
  (`203.0.113.27`) a la vista, como en la lección, y sin comentar (registro §5, punto 13).
- **La reconstrucción del 2-3 se hace después de la alerta del 5-3, sin hora**, como en V7 (registro §7, V7). V13 le
  añade las cabeceras del correo, que V7 no enseñó.
- **El 5-3, la cadena reconstruida llega hasta C2 y no hay pruebas de Actions on Objectives** (`src/data/s2.ts:113`):
  cuadra con V3, donde la primera acción sobre el objetivo es E9, el 2026-03-07 (`video/diamond-e7/narration.json:323,329`).
  El vídeo no dice si Meridian llegó a tiempo.
- **Tres mensajes nuevos de GLASS VIPER**, que pasan a ser canon de su voz (los de arriba, en s02, s05 y s07).
- **La imagen del taller** (Weaponization) es de la analogía, no del caso. **La etiqueta del taller = la ruta PDB**,
  imagen común de V13, V14 y V15 (un solo componente; en V13, en blanco). Nunca «la etiqueta» a secas (V7 llamó así al
  disfraz del nombre de la tarea, `video/attack-piramide/narration.json:77`) ni «etiqueta de envío» para las cabeceras
  (es la imagen de V1, `video/capas-halden/narration.json:47`).
- Ninguna persona, fecha, equipo ni IP nuevos.

**No se toca:**
- **El dosier de BROKEN CHAIN** (`src/data/course-gcti.ts:40`): ni que los TTPs se repitan en sus playbooks, ni el PDB en
  tres muestras, ni «VELVET CICADA ya tiene cara técnica». La cadena LNK, PowerShell y loader sale porque es la de la
  lección, de una sola intrusión.
- **Quién abrió el adjunto** (registro §5, punto 5): ni nombre ni puesto, y ni «RR. HH.» en pantalla junto a
  `ENG-WS-041`. La voz dice «llega un correo con un CV para una vacante de ingeniero de propulsión» y «en una estación de
  ingeniería, alguien lo abre», como V7 («se abre el adjunto»).
- **Las horas no se ordenan entre sí:** el correo es de las 09:41 UTC y la cadena del EDR va «sin zona» (registro §2).
  La voz dice «ese mismo día», nunca «tres minutos después».
- **El paso de certutil** (registro §5, punto 19): el vídeo enseña la cadena de s2m1, que no lo tiene, y la voz no dice
  qué proceso escribe `winhlp.exe`.
- **El cambio de binario del 5-3** (`UpdSvc\updsvc.exe`, `9f3a...e1`): es de V7. La ficha del 5-3 de V13 solo lleva
  equipo y dominio; ningún hash en todo el vídeo.
- **El intervalo del beacon** (registro §5, punto 3): 60 s, como la lección y V3; los 90 s del Lab 2A no salen.
- **El código E7 y el informe MER-2026-019:** son de s2m3 y V3.
- **El dominio de Meridian y el dominio del relay** no se discuten más allá de lo que dice la lección (registro §5, puntos
  6 y 13).
- **Nada de lo que pasa después:** ni E9, ni la exfiltración, ni Orbital (V14), ni el Lab 3A, el Lab 3B o el final de la
  campaña.
- No se culpa a nadie de Meridian: ni a quien abrió el adjunto ni al SOC. «Enterarte tarde» de s07 es una lección
  general con la imagen de la casa, no un reproche al caso.
- **No se promete de más:** un eslabón roto frustra ese intento, no acaba con el atacante; y una alarma que salta antes
  no corta nada si nadie actúa.

**Comprobación de límites** (recuentos de caracteres hechos con un script de Node, no a ojo):
- Perfil `principal-yt`: 10 escenas en 5 capítulos (máximo 5); suma 454 s, estimado ~545 s y real ~495–505 s, dentro de
  380–600.
- Conceptos clave: 5 (rango 4–6); como mucho dos tarjetas por concepto (1, 2, 1, 2, 1).
- Tarjetas: 7 (rango 5–8), todas ≤ 58 caracteres (50, 48, 46, 53, 47, 49, 53); como mucho una por escena (s02, s03, s04,
  s06, s07, s08, s09) y ninguna en la última.
- Preguntas para pensar: exactamente 2, ≤ 48 caracteres (40 y 46), `holdMs` 4500.
- Mensajes interceptados: 3 (rango 2–4), uno por capítulo (I, III y IV), ninguno en la escena final, ≤ 70 caracteres (57,
  53 y 66), `holdMs` 3500 (rango 2500–4500).
- Ni flechas, ni marcas de verificación, ni viñetas, ni emoji en tarjetas, preguntas y mensajes (comprobado con la
  expresión `FORBIDDEN_SYMBOLS` de `video/engine/scripts/lib/narration.mjs:23`). La flecha de la línea del beacon de la
  lección se dibuja como conector. Los rótulos nuevos de la revisión, «para saltar antes, hay que ver antes» (36) y
  «registros del correo · del equipo» (33), tampoco llevan símbolos prohibidos. Recontado con un script el 2026-10-05.
- Ningún identificador leído en voz (dominios, IP, equipo, ruta, nombre del adjunto y de la tarea, solo en pantalla).
- `wordBudget` total de 1.225 palabras a 2,7 por segundo; segmentos de 10–26 palabras y frases de ≤ 22.

---

### V14 · s2m4 · Principal · «De la foto a la película: activity threads y grupos»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). Tanda 3; se graba en la misma sesión que V15 (s3m2,
> cápsula). La versión vigente de escenas y guion será `video/hilos-pelicula/storyboard.json` + `narration.json`; qué
> se quedó fuera, en `video/hilos-pelicula/out/script-notes.md`.
>
> **Un ajuste que no pide el validador sino el canon:** la Víctima 1 del walkthrough de la lección (Meridian,
> `src/data/s2.ts:871-877`) entra por otro correo, a otra hora, por otra ruta y saca los datos antes de la alerta del
> 5-3, todo en contra de s2m1, V3 y V7 (registro §5, puntos 4 y 7). El vídeo monta el hilo de Meridian con lo que ya
> está en pantalla y propone aparte cambiar esas líneas de la lección, como hizo V10 con la fecha y la IP del spraying.
> La pantalla está pensada para aguantar un «no»: motivos, texto exacto y plan B en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V14).
>
> **Revisada el 2026-10-05 (exactitud y canon, `revision-gcti.md`):** dos variantes escritas para s02, s04, s08 y s09
> (plan A con el cambio de la lección; plan B sin él, con E9 exactamente como la ficha de V3); «hipótesis que
> compruebas» en vez de «ya sabes qué escena viene», sin el «exactamente» de la lección; el nombre ACTIVITY-ATTACK GRAPH
> cae con las ramas posibles; la imagen y la frase comunes del PDB («la etiqueta del taller», «no siempre la lleva»);
> «PDB único» en la tarjeta de s04; «de la entrega a la llamada a casa»; «para que una detección dure»; conectores
> dibujados en s03; plan de recorte sin dos tarjetas en una escena; y las notas para el registro.

- **Carpeta:** `hilos-pelicula` · perfil `principal-yt` (380–600 s renderizados; objetivo ~8 min, sin rellenar) ·
  objetivo GCTI **Intrusion Analysis** (dominio del curso de S2, `src/data/course-gcti.ts:32`, y de las diez preguntas
  de s2m4, `src/data/s2.ts:947-1078`); las tarjetas llevan `"objective": "Intrusion Analysis"` e insignia «GCTI» ·
  adversario **GLASS VIPER** (`src/data/course-gcti.ts:36`), tres mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V3 y V7
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`,
  `video/diamond-e7/narration.json:6`) · música de V4 a V9 (`Go On Going - Stayloose.mp3`).
- **`video.json`:** `"profile": "principal-yt"`, `"track": "gcti"`, `"adversary": "GLASS VIPER"`, `"lesson": "s2m4"`,
  la música de arriba y `"tags"`: «activity thread», «activity group», «activity-attack graph», «Diamond Model»,
  «agrupación de intrusiones», «intrusion set», «análisis de intrusiones», «threat intelligence», «inteligencia de
  amenazas», «GCTI». Título de YouTube: «De la foto a la película: activity threads y grupos | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; preguntas con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos: `cheap` («glitch», lo que cambia gratis), `match`
  («check», las dos rutas PDB que coinciden), `projected` («alarm», el hueco de Orbital que se ilumina con lo que vino
  después en Meridian; V3 dio «alarm» a E9) y `tonight` («lock», el plan de esa noche).
- **Duración:** suma de `s` **454 s** (10 escenas); `wordBudget` a 2,7 palabras/s: 97, 151, 124, 146, 113, 135, 108, 146,
  124 y 81 (1.225 palabras). Estimado de `build-timeline --estimate` ~9:05 (V9: 458 s de escenas, 9:14 estimado); real
  con la voz de Lidia ~8:15–8:25 (V9 quedó al 91 %). Las dos cifras caben en 380–600. Si el estimado pasa de ~580 s, se
  recorta primero s07 (dentro de su presupuesto) y, si no basta, se funden s05 y s04 y la tarjeta de s05 se cae (quedan
  6, dentro de 5–8; nunca dos tarjetas en una escena); si baja de ~420 s, se alarga s04, la comparación.
- **Inserción:** en `src/data/s2.ts`, lección s2m4, entre el último check («Victim 2's thread shows Delivery → Installation
  → C2 but no staging or exfil yet…», bloque `:923-937`) y el callout «🎖️ Campaña» que manda al Lab 2A y al Lab 2B
  (`:938-943`), como bloque `youtube`:
  `{ t: 'video', title: 'De la foto a la película: activity threads y grupos', youtube: '<id>', poster: 'videos/hilos-pelicula-poster.png', transcript: 'videos/hilos-pelicula-transcript.txt' }`.
  Todo lo que enseña ya lo ha presentado la lección (threads `:824`, groups y activity-attack graphs `:828`, enlaces
  débiles y fuertes `:830-846`, walkthrough `:862-903`, partial thread `:921-937`). Descartado ponerlo antes del
  walkthrough (`:862`): destriparía «Antes de seguir leyendo, intenta decidir» (`:865`). Se fija en la suite `lesson
  videos` de `src/data/content.test.ts` (`:248-284`).
- **Lo que se lee no se deletrea:** dominios, correos, rutas, la ruta PDB y los nombres de los programas van en pantalla;
  la voz dice qué son («un pedido falso a Finanzas», «un programa con nombre de servicio de Windows», «la ruta de la
  carpeta donde se compiló»). Ninguna excepción: la ruta PDB es la pista central, pero se entiende sin leerla, porque lo
  que importa es que coincide letra por letra. La voz no comenta ninguna palabra de esa ruta.
- **La imagen y la frase comunes del PDB** (las mismas en V15, `revision-gcti.md`, «Entre fichas» 1): **la etiqueta del
  taller**, un solo componente idéntico en V13, V14 y V15, con la ruta en monoespaciada; aquí va dentro de la caja. En voz,
  en s04 y palabra por palabra: «Al compilar, a veces se queda escrita dentro la carpeta donde se hizo. Es como la
  etiqueta del taller, por dentro. No siempre la lleva. Pero si otra trae la misma, salen del mismo taller.» Sin verbo
  para cómo va puesta (en V15 va «cosida en el cuello»). En pantalla, «la etiqueta del taller» y, para la regla, «si otra
  trae la misma: mismo taller · enlace fuerte». Nunca «la etiqueta» a secas (es el disfraz de la tarea en V7,
  `video/attack-piramide/narration.json:77`), ni «etiqueta de envío» (V1), ni «no la puede quitar» o «todas la llevan».
- **Enfoque («de la foto a la película»):** V3 acabó con «Un evento es una foto. Un hilo es la película. Y esa película
  la montas en la lección siguiente» (`video/diamond-e7/narration.json:347`; en pantalla, `S10Thread.tsx:305`). V14 la
  monta. Es el lunes 9 de marzo. Meridian tiene ya las fotos de su intrusión: lo que reconstruyó del 2 de marzo (V13 y
  V7), E7 el 5 y E9 el 7. Ese día, Orbital Components, proveedor de Meridian, le pasa sus eventos de esa misma mañana
  (los de la lección, `src/data/s2.ts:879-883`). Dos preguntas: ¿es el mismo atacante? y ¿qué hará después? El vídeo
  monta la película de Meridian, ve la de Orbital a medias, las compara con criterio (lo raro que sale del taller del
  atacante frente a lo que cambia gratis y lo que lleva todo el mundo), las junta en un grupo candidato sin nombre y
  usa lo que pasó en Meridian después de llamar a casa para decirle a Orbital qué buscar esa noche. GLASS VIPER provoca
  tres veces. Una frase sitúa a quien no ha visto nada: un evento es una foto de un momento del ataque (quién, con qué,
  por dónde y contra quién), y Meridian tiene varias de la misma intrusión.

**Conceptos (4) y su imagen:**

Dos imágenes, una por familia de conceptos, las dos heredadas: **la película** de V3 para el hilo y lo que viene después,
y **la caja trampa de V13** para lo que une dos intrusiones (la etiqueta del taller). Descartada la ropa, el acento y la
forma de andar de V7: mide lo que le cuesta cambiar algo, no lo raro que es, y con ella PowerShell («cómo anda») saldría
como el mejor enlace, justo al revés que la lección.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Activity thread: los eventos Diamond de una misma intrusión, ordenados en el tiempo y por fases de la kill chain, cuentan su historia entera. Uno por víctima (`src/data/s2.ts:824`; s2m4q1) | Un evento es una foto; el hilo es la película (V3) | «Activity thread: los eventos de una intrusión, en orden» |
| 2 | Enlaces fuertes y débiles. Dos hilos se comparan por lo que comparten, y cada rasgo pesa por lo raro y caro de cambiar que es: una ruta PDB única es fuerte; PowerShell, Cobalt Strike, el phishing o HTTPS al 443 los usa todo el mundo y no discriminan; lo que el atacante cambia gratis (dominios, señuelos) ni une ni separa (`src/data/s2.ts:834-846,893-897`; s2m4q2, q4, q7 y q10). Para que una detección dure te sirve lo que le cuesta cambiar; para agrupar, además, tiene que ser raro | Dos cajas en dos puertas: envoltorios distintos y aparatos que llaman a números distintos (lo barato), la misma cinta de embalar marrón que todo el mundo (lo débil) y, por dentro, la misma etiqueta del taller (lo fuerte). No siempre la lleva; pero si otra trae la misma, salen del mismo taller | «Enlace fuerte: raro y caro de cambiar, como un PDB único» · «PowerShell o HTTPS 443: enlace débil para agrupar» |
| 3 | Activity group: hilos agrupados por rasgos compartidos y justificados; es el paso previo de lo que fuera se llama «APT-X» o intrusion set, y la etiqueta es analítica. Agrupar no es atribuir (`src/data/s2.ts:828`; check `:859`; s2m4q6 y q8) | Las dos cajas salen del mismo taller; la puerta del taller no tiene placa | «Activity group: hilos unidos por enlaces fuertes» · «Agrupar no es atribuir: el grupo no dice quién es» |
| 4 | Lo que viene. Si una intrusión nueva encaja en un grupo, heredas hipótesis (qué hará, con qué, qué busca). El activity-attack graph superpone lo que el grupo hizo con lo que podría hacer, y un hilo parcial se vuelve plan: se vigilan ya las fases que aún no han llegado. Lo que se hereda son hipótesis que compruebas («testable hypotheses», s2m4q5, `src/data/s2.ts:1011`), no lo que va a pasar; la voz nunca copia el «exactamente» de `:902` (`src/data/s2.ts:828,902,921`; s2m4q3, q5 y q9) | La película de Meridian, entera, sobre la de Orbital, que va por la mitad: ya tienes una buena pista de la escena que viene; no la sabes, la compruebas | «Activity-attack graph: lo observado y lo posible» · «Hilo parcial: vigila las fases que aún no llegan» |

**Escenas:** diez, en cinco capítulos (De la foto a la película · ¿El mismo taller? · Un grupo, no un nombre · Lo que
viene · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · marcas (`requiredCues`) |
|---|---|---|---|---|
| s01-fotos «Dos fotos y una pregunta» | I De la foto a la película | 36 | Dos fichas sueltas con el estilo de las de V3 (`video/diamond-e7/src/scenes/S10Thread.tsx:66-88`): «E7 · 2026-03-05 · 02:13 UTC · beacon HTTPS · 60 s · C2» y «E9 · 2026-03-07 · +2 días · misma metodología · Actions on Objectives», bajo «Meridian Dynamics». Entra un tercer montón: «09-03-2026 · Orbital Components · proveedor de Meridian · eventos nuevos». Dos preguntas: «¿el mismo atacante?» y «¿qué hará después?». Título «De la foto a la película», con «activity threads y grupos» debajo, antes de los 10 s. La promesa en tres chips: «montar el hilo de una intrusión · saber si dos son del mismo · adelantarte a lo que viene». Tira de puente con la frase de V3: «un evento es una foto · un hilo es la película» | La promesa en los primeros 10 s y el puente con V3: un evento es la foto de un momento del ataque · `photos, orbital, title, promise, bridge` |
| s02-pelicula «La película de Meridian» | I | 56 | La fila de las siete fases de la kill chain, como en V3 S10. Las fotos de Meridian se colocan una a una por fecha y por fase: «02-03 · Delivery · correo con un CV» (plan B: «correo con un adjunto»), «02-03 · Exploitation · se abre el adjunto», «02-03 · Installation · loader y tarea programada», «02-03 · C2 · primera llamada a casa» (las del 2-3 sin número de evento y sin hora), E7 «05-03 · C2» y E9. Plan A: «07-03 · Actions on Objectives · compresión en una carpeta temporal · salida grande» (sin tamaño ni destino). Plan B: la ficha de V3 al pie de la letra, «E9 · 2026-03-07 · +2 días · misma metodología · Actions on Objectives» (`video/diamond-e7/src/scenes/S10Thread.tsx:80-84`), sin contenido. Una línea las une y las fotos se vuelven fotogramas de una tira de película: ACTIVITY THREAD. Chips: «una intrusión · una víctima · en orden de tiempo y de fase». Debajo, el orden de construcción, a medias: «eventos · hilo». La tarjeta. Cierre del capítulo | El activity thread encadena los eventos de una intrusión a lo largo de las fases y del tiempo · `rail, frames, order, thread, film, wrap-i` |
| s03-orbital «Otra empresa, otra película» | II ¿El mismo taller? | 46 | Las líneas de Orbital de la lección tal cual (`src/data/s2.ts:879-883`), con el rótulo «eventos crudos · Orbital Components · proveedor de Meridian»; el «->» de la lección se dibuja como conector, como en V7 (`video/attack-piramide/src/scenes/parts/ProcessTree.tsx:40`) y V13. Por pasos, con lo demás atenuado: `08:05 email "PO revision" -> finance@orbital.example`, «un pedido falso a Finanzas»; `08:22 attachment runs; drops C:\Users\..\msdtcs.exe`, «se ejecuta el adjunto y deja un programa»; la línea `linker artifact`, atenuada para s04; `08:23 msdtcs.exe beacons -> portal-auth-check.example:443`, «llama a casa». Su propia fila de fases: Delivery, Exploitation, Installation y C2 encendidas; Actions on Objectives vacía, con una interrogación: «hilo parcial». Al final, las dos películas una al lado de la otra y el mensaje interceptado | Un hilo por víctima; el de Orbital es parcial (`src/data/s2.ts:887`) · `orbital-log, lure, runs, calls, partial` · **mensaje** |
| s04-taller «La etiqueta del taller» | II | 54 | Respuesta al mensaje. Una tabla de comparación que se rellena fila a fila, Meridian a la izquierda y Orbital a la derecha. «Señuelo: un CV · un pedido» (solo en el plan A; en el plan B la tabla empieza en el dominio) y «dominio al que llama: `update-svc-cdn.com` · `portal-auth-check.example`» pasan a gris, con «barato de cambiar · ni une ni separa». La imagen de V13: dos cajas en dos puertas, con envoltorios distintos y aparatos que llaman a números distintos. Después, la fila «ruta de compilación (PDB)»: `D:\proj\cicada\loader\Release\ldr.pdb` a los dos lados (Meridian: `winhlp.exe`; Orbital: `msdtcs.exe`), que se iluminan carácter a carácter hasta coincidir enteras, en cian, mientras la voz dice la frase común («Al compilar, a veces se queda escrita dentro…»). Dentro de las dos cajas, el componente común: **la etiqueta del taller**. Rótulo: «si otra trae la misma: mismo taller · enlace fuerte». La tarjeta | Los enlaces se pesan por lo raros y caros de cambiar; lo barato que cambia no rompe nada (`src/data/s2.ts:834,840,894-895`; s2m4q2 y q7) · `reply-ii, lure, cheap, pdb, match, label, strong` |
| s05-debiles «Lo que lleva todo el mundo» | II | 42 | Dos filas más: «canal: HTTPS al 443 · HTTPS al 443», «muy débil: lo hace todo el mundo»; «relación: proveedor de Meridian», «medio: encaja con ir a por su cadena de suministro». Al lado, la lista de la lección de lo que no une, «PowerShell · Cobalt Strike · phishing», con «miles de actores» (`src/data/s2.ts:834,842-843`). La imagen: la cinta de embalar marrón en las dos cajas, «como todas las cajas». Una línea pequeña que enlaza con V7: «para que una detección dure: lo que le cuesta cambiar · para agrupar: además, que sea raro» (lo raro también importa al detectar, por los falsos positivos; lo que separa a V7 de esta lección es cuánto dura la detección). La tarjeta. Pregunta para pensar, con la tabla entera a la vista | Lo que comparte medio mundo no discrimina; detectar y agrupar piden cosas distintas (s2m4q4 y q10) · `https, supplier, weak-list, tape, detect-vs-group, weak` · **pregunta** |
| s06-grupo «Mismo taller, mismo grupo» | III Un grupo, no un nombre | 50 | Respuesta: sí. La tabla se resume en dos marcas, «fuerte: la ruta PDB» y «medio: proveedor»; lo gris se queda gris. Las dos películas entran en un mismo marco: ACTIVITY GROUP, «candidato». El orden de construcción se completa: «eventos · hilos · comparar hilos · grupo» (s2m4q8). Una nota: «lo que fuera se llama "APT-X" o intrusion set» (`src/data/s2.ts:828`). La tarjeta | Un activity group son hilos agrupados por rasgos compartidos y justificados; que falte un enlace barato no rompe el grupo (s2m4q6; check `:904-918`) · `answer, verdict, frame, group, build-order, apt` |
| s07-nombre «Un grupo no es un nombre» | III | 40 | Mensaje interceptado. El marco del grupo lleva una etiqueta en blanco: «sin nombre». La imagen: la puerta del taller, sin placa: «mismo taller · ¿de quién?». Dos columnas: «agrupar: qué intrusiones van juntas» y «atribuir: quién está detrás · pide otras pruebas», con un chip «S4: niveles de atribución». La tarjeta. Cierre del capítulo | Agrupar no es atribuir; la etiqueta del grupo es analítica (check `src/data/s2.ts:859`; s2m4q6) · `reply-iii, blank, plate, two-cols, attribution, wrap-iii` · **mensaje** |
| s08-grafo «La escena que viene» | IV Lo que viene | 54 | Mensaje interceptado. La película de Meridian, entera, se superpone a la de Orbital: las fases de la entrega a la llamada a casa coinciden y se enlazan. El fotograma de E9 se proyecta sobre el hueco de Actions on Objectives de Orbital y se ilumina. Plan A: «lo que vino después en Meridian: compresión en una carpeta temporal · salida grande». Plan B: «lo que vino después en Meridian: Actions on Objectives», sin contenido. Tres hipótesis heredadas, en chips, con un rótulo «a comprobar»: «qué hará después · con qué · qué busca»; la voz: «Ya tienes una buena pista de la escena que viene: no la sabes, la compruebas.» Después, desde el hueco salen dos ramas discontinuas, «otra carpeta · otro destino»: los caminos posibles, y solo entonces cae el nombre ACTIVITY-ATTACK GRAPH, «lo que hizo y lo que podría hacer». La tarjeta | Encajar en un grupo te deja heredar hipótesis que compruebas; el activity-attack graph superpone lo observado y lo posible (`src/data/s2.ts:828,902,921`; s2m4q3 y q5) · `reply-iv, overlay, match-phases, projected, inherit, possible, graph` · **mensaje** |
| s09-noche «Orbital, a medio camino» | IV | 46 | Pregunta para pensar, con la película de Orbital y su hueco. Respuesta: «esperar a que saque los datos para confirmarlo» se tacha, con «cuesta justo lo que quieres proteger»; se marca «buscar ya». El plan que Meridian le pasa a Orbital: «esta noche: buscar compresión de archivos en carpetas temporales · vigilar transferencias salientes grandes», sin fecha y sin ningún resultado. En los dos planes sale del check de la lección («archive staging in temp paths and large outbound transfers», `src/data/s2.ts:929`), no de la ficha de E9. La tarjeta. Cierre del capítulo: la película de Meridian se convierte en una lista de cosas que buscar | Las fases que el grupo hizo en otra víctima y que aquí aún no han llegado son el plan (check `src/data/s2.ts:923-937`; s2m4q9) · `wait, hunt, plan, tonight, wrap-iv` · **pregunta** |
| s10-reglas «Tres reglas» | V Para el examen | 30 | Tres tarjetas de reglas con sus iconos (la tira de película, la etiqueta del taller, el fotograma que se proyecta); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección» (s2m4, 10 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

**Las dos variantes, según lo que decida Lidia sobre la lección** (todo lo demás es igual en las dos):

| Dónde | Plan A: se cambia la Víctima 1 de la lección (recomendado) | Plan B: la lección se queda como está |
|---|---|---|
| s02, foto de Delivery | «02-03 · Delivery · correo con un CV» | «02-03 · Delivery · correo con un adjunto» |
| s02, ficha de E9 | «07-03 · Actions on Objectives · compresión en una carpeta temporal · salida grande» | La de V3 al pie de la letra: «E9 · 2026-03-07 · +2 días · misma metodología · Actions on Objectives», sin contenido |
| s04, fila del señuelo | «señuelo: un CV · un pedido», en gris | No sale: la comparación empieza en el dominio |
| s08, lo que se proyecta en el hueco de Orbital | «lo que vino después en Meridian: compresión en una carpeta temporal · salida grande» | «lo que vino después en Meridian: Actions on Objectives» |
| s09, el plan | Sale del check de la lección (`src/data/s2.ts:929`), sin fecha | Igual: del check, sin fecha |
| Registro | Lo de «Canon nuevo» y lo que lista `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V14) | Ni contenido de E9 ni la ruta PDB en `4c81...b3` |

En el plan B, la voz de s08 dice «lo que hizo en Meridian después de llamar a casa» sin describirlo, y el contenido
llega en s09 desde la lección («comprimir en carpetas temporales y sacar mucho de golpe»), como lo que hace este grupo,
no como lo que hizo el 7-3.

- **Tarjetas de examen** (dominio Intrusion Analysis), una por escena en s02, s04, s05, s06, s07, s08 y s09 (ninguna en
  s01, en s03 ni en el cierre). Cada una espera al final de su frase y lleva ~5 s de escena detrás:
  - «Activity thread: los eventos de una intrusión, en orden» (s02, 55)
  - «Enlace fuerte: raro y caro de cambiar, como un PDB único» (s04, 56)
  - «PowerShell o HTTPS 443: enlace débil para agrupar» (s05, 49; sale antes de la pregunta)
  - «Activity group: hilos unidos por enlaces fuertes» (s06, 48)
  - «Agrupar no es atribuir: el grupo no dice quién es» (s07, 49)
  - «Activity-attack graph: lo observado y lo posible» (s08, 48)
  - «Hilo parcial: vigila las fases que aún no llegan» (s09, 48; sale después de la respuesta a la pregunta)
- **Preguntas para pensar** (`holdMs` 4500, cada una una decisión con dos opciones):
  - «Dominios distintos, mismo PDB. ¿Los agrupas?» (s05, 44). Respuesta, al abrir s06: sí. La ruta PDB es rara y sale
    del taller del atacante; el dominio lo cambia gratis, y que no coincida no rompe el grupo (check `src/data/s2.ts:904-918`;
    s2m4q7). Junto con el enlace medio del proveedor, basta para un grupo **candidato**.
  - «Orbital va por C2. ¿Esperas o buscas ya?» (s09, 40). Respuesta: buscar ya. Esperar a que saque los datos para
    confirmar el patrón cuesta justo lo que quieres proteger; lo que el grupo hizo en Meridian después de llamar a casa
    es una hipótesis que se comprueba esta noche en Orbital (check `:923-937`). Nunca «exactamente» (`:902`).
- **Mensajes interceptados** (GLASS VIPER, uno en los capítulos II, III y IV; ninguno en el cierre; registro de V3 y V7:
  tutea, dos frases cortas, ironía en la segunda, sin marcar su género):
  - s03 (cap. II): «Otra empresa, otro dominio, otro correo. Eso no es cosa mía.» (60). El error que corrige la narradora
    en s04: creer que si cambian la víctima, el dominio y el señuelo, cambia el atacante. Todo eso lo cambia gratis; lo
    que cuenta es lo que no cambia, y la etiqueta de su taller está en las dos cajas.
  - s07 (cap. III): «Ya me has metido en un grupo. Pues dime quién soy.» (50). El error: creer que agrupar es saber
    quién. Sabes que las dos cajas salen del mismo taller; de quién es el taller, eso es atribuir, y pide otras pruebas.
    Encaja con su mensaje de V3, «Mi nombre no lo sabrás» (`video/diamond-e7/narration.json:142`).
  - s08 (cap. IV): «En Orbital solo llamo a casa. Ahí no va a pasar nada más.» (57). El error: tomar un hilo parcial por
    un final, como si la intrusión se hubiera quedado ahí (el distractor de s2m4q9, «Means the intrusion failed»). En
    Meridian, después de llamar a casa vino lo demás; Orbital va por la mitad de la película. No sabes cómo sigue, pero
    tienes una buena pista que comprobar.
- **Cierre:** tres reglas y una sola tarea.
  1. Un evento es una foto; los de una misma intrusión, en orden y por fases, son su película: el activity thread.
  2. Para juntar dos películas, busca lo raro que sale de su taller, como una ruta PDB única; lo que cambia gratis o lleva
     todo el mundo no une ni separa.
  3. Un grupo no es un nombre, es un plan: lo que hizo en una víctima te da hipótesis que comprobar en la siguiente,
     antes de que pase.

  Tarea: las 10 preguntas de la lección s2m4. Ningún laboratorio de S2 practica hilos ni grupos (el callout que va justo
  después manda al Lab 2A y al Lab 2B, que son de s2m1 y s2m3).

**Se queda fuera** (y dónde está):
- El certificado autofirmado «en 3 C2» como ejemplo de enlace fuerte (`src/data/s2.ts:841`): choca con las tres IP de V4,
  que no son tres C2 (registro §5, punto 10).
- El targeting «mismas 5 empresas de propulsión en 2 semanas» (`:844`) y el check de dos intrusiones con el mismo loader,
  el mismo patrón de registro y targeting aeroespacial (`:847-861`); la idea de que el targeting cuenta como enlace medio
  queda en la fila del proveedor.
- Mimikatz (`:834`) y el «volveremos sobre esto en S4M4»: fusionar o separar clusters y documentar criterios es s4m4
  (`src/data/s4.ts:720-745`).
- La atribución y sus niveles (s4m5): solo una frase y un chip en s07.
- Los nombres y las carpetas de los dos programas (`winhlp.exe` frente a `msdtcs.exe`) no se comparan como rasgo.
- El párrafo del resultado práctico (`src/data/s2.ts:921`) entra resumido en s08; el callout de campaña (`:938-943`) se
  queda en la lección.

**Laboratorios:** ninguno de S2 agrupa intrusiones, así que no hay solución que destripar; tres precauciones.
- **Lab 2A** (`src/data/labs.ts:205-278`): el hilo de Meridian coloca en sus fases los eventos de s2m1 y de V3, no los del
  laboratorio. No salen los RAR en `C:\ProgramData\tmp`, los 650 MB, el canal por una API de almacenamiento en la nube ni
  el beacon de 90 s; E9 no lleva ni tamaño ni destino (y en el plan B, ni contenido).
- **Lab 2B** (`:279-339`): el vídeo no reparte nada en vértices (ni la ruta PDB en Capability, ni el certificado en
  Infrastructure), y no enseña la cuenta VPN de un proveedor ni el webshell (`:329,334`).
- **Lab 2C** (`:340-393`): «buscar» y «vigilar» son verbos de todos los días; ninguna acción se rotula como Discover o
  Detect.
- **Lab 3B** (`:765-843`): la ruta PDB sale en dos programas, como en la lección. La frase común dice «no siempre la
  lleva», que es exacto (la ruta se puede quitar al compilar) y que el laboratorio ya enseña («raro», «solo variante 1»
  junto a esa cadena, `src/data/labs.ts:775`); su solución está en otra cadena. Nunca se nombran las variantes.

**Canon nuevo que fija V14** (lo posterior debe respetarlo):
- **2026-03-09 (lunes), sin hora: el «hoy» de V14.** Orbital Components, proveedor de Meridian, le pasa a Meridian sus
  eventos de esa misma mañana, los de la lección (`src/data/s2.ts:879-883`). No se dice cómo ni quién. Es algo puntual,
  no una fuente fija: el CMF de S3 sigue con su hueco PIR-3, «¿algún proveedor de Meridian ha sido comprometido?» · SIN
  FUENTE (`src/data/s3.ts:64,76`).
- **El hilo de Meridian en pantalla:** cuatro eventos del 02-03 sin número ni hora (Delivery, «correo con un CV» en el
  plan A y «correo con un adjunto» en el B; Exploitation; Installation, «loader y tarea programada»; C2, «primera llamada
  a casa»), E7 (05-03, C2, `02:13 UTC`) y E9 (07-03, Actions on Objectives). Los del 2-3 no reciben número de evento:
  E1–E6 y E8 siguen sin definir.
- **E9 tiene contenido solo en el plan A:** «compresión en una carpeta temporal · salida grande», sin tamaño ni destino
  en pantalla; es lo que la lección pone hoy el 4-3 y el 5-3 (`src/data/s2.ts:876-877`), que el cambio pasa a la
  madrugada del sábado 7-3. En el plan B, E9 es la ficha de V3 tal cual y no gana contenido. Hueco menor para el
  registro: V3 dice que E9 tiene «misma metodología» que E7 («beacon HTTPS, jitter 60s», `src/data/s2.ts:570`), y una
  salida hacia otro destino no es eso; por eso el vídeo deja la salida sin destino.
- **La ruta PDB** `D:\proj\cicada\loader\Release\ldr.pdb` sale igual en `winhlp.exe` (Meridian, 02-03) y en `msdtcs.exe`
  (Orbital, 09-03), como ya dice la lección (`:873-874`, `:881-882`).
  **Solo para el registro, y solo con el cambio propuesto de la lección (nunca en pantalla ni en voz, por el dosier de
  BROKEN CHAIN):** el `winhlp.exe` del 2-3, ya en `C:\ProgramData` como en s2m1 y V7, es el
  `4c81...b3` del árbol de s2m5 (`src/data/s2.ts:1165`), así que pasa a llevar la ruta PDB (V7 lo dejó «con rasgos
  estáticos sin definir», registro §7). Con la muestra `9f3a...e1` de E7, que también la lleva (`src/data/s3.ts:332`), y
  la de Orbital, son tres muestras con la misma ruta: lo que revela el dosier (`src/data/course-gcti.ts:40`). Resuelve el
  punto 11 de §5 y una parte más del punto 1 (el nombre `VC_Loader_v1.dll` del Lab 3B sigue abierto). La «variante 1,
  la del incidente de Meridian» (`src/data/labs.ts:819`) pasa a ser una familia de compilaciones con ruta PDB, `4c81` (2-3)
  y `9f3a` (5-3), no un solo binario: el registro (§7, V7) se reescribe así. `4c81` sigue sin ser la variante 2, que no
  lleva ruta PDB (`src/data/labs.ts:826`). También con el plan A: poner 09:41 (UTC) y 09:44 (EDR) en el mismo bloque da
  por hecho que el EDR de `ENG-WS-041` va en UTC, como las líneas del mismo sensor en V3
  (`video/diamond-e7/src/data/s03-victim.ts:25-45`); el registro §2 lo apunta así.
- **Los señuelos:** en Meridian, un CV para una vacante de ingeniería de propulsión (s2m1, `src/data/s2.ts:73-74`); en
  Orbital, «PO revision», el mismo **señuelo** contra proveedores que usan S4 y S5 (`src/data/s4.ts:1033-1035`,
  `src/data/s5.ts:56-58`), pero no la misma **ola**: aquellas son phishing de credenciales contra portales de
  proveedores, y lo de Orbital es un adjunto que ejecuta código (`src/data/s2.ts:880-881`). Con el cambio propuesto,
  «PO revision» queda solo para proveedores.
- **El veredicto:** un activity group **candidato**, sin nombre: ni VELVET CICADA ni GLASS VIPER. GLASS VIPER sale solo
  como nombre del implante en las fichas de E7 y E9 (como en V3) y como firma de los mensajes.
- **La noche del 9-3:** Meridian le pasa a Orbital qué buscar (compresión de archivos en carpetas temporales,
  transferencias salientes grandes), como hipótesis que se comprueba. Sin resultado en pantalla: el vídeo no dice si se
  encontró algo.
- **La etiqueta del taller = la ruta PDB**, imagen común de V13, V14 y V15, con la frase común en voz (ver arriba).
- **Tres mensajes nuevos de GLASS VIPER**, que pasan a ser canon de su voz (los de arriba, en s03, s07 y s08).
- La caja, el taller y la película son de las analogías, no del caso.
- **Comprobado contra la cronología:** el 9-3 es lunes y el 7-3, sábado (comprobado con Node); nada choca con el
  registro §2, y lo siguiente es el indicador del ISAC del 11-3, que V14 no toca. Ninguna persona nueva.

**No se toca:**
- **El dosier de BROKEN CHAIN** (`src/data/course-gcti.ts:40`): ni «tres muestras», ni que los TTPs se repitan en sus
  playbooks, ni «VELVET CICADA ya tiene cara técnica». Por eso el adjunto de Orbital no se llama LNK ni se dice que
  lanzara PowerShell (la lección solo dice «attachment runs», `src/data/s2.ts:881`), y el grupo no lleva nombre.
- **La palabra que hay dentro de la ruta PDB:** sale tal cual, como en la lección, y la voz no la comenta (de dónde sale
  el nombre del grupo es un hallazgo del Lab 3A, `src/data/labs.ts:688-691`).
- **Cluster-A y Cluster-B («Orbital-2»)** de s4m4 (`src/data/s4.ts:729-745`): el vídeo no habla de clusters ni dice que lo
  que pase después en Orbital sea del mismo grupo.
- **La campaña STIX «PO-REVISION phishing wave»** (`src/data/s4.ts:1033`) y la ola de abril contra los portales de
  proveedores (`src/data/s5.ts:47-58`): no se nombran.
- **El certificado «en 3 C2»** (registro §5, punto 10) y **el tamaño y el destino de la salida de E9** (§5, punto 7: 1,2 GB
  en la lección, 650 MB en el Lab 2A).
- **El vector de entrada por un proveedor** (cuenta VPN del Lab 2B, portales del BLUF de S5; registro §5, punto 4): el
  hilo de Meridian entra por el correo de s2m1.
- **Quién abrió el adjunto en Meridian** (registro §5, punto 5): «se abre el adjunto», sin persona ni puesto.
- **`j.alvarez`, «PO revision» en Meridian y las horas de 09:14 a 09:32:** no salen (con el cambio propuesto desaparecen
  de la lección).
- **El resultado de la búsqueda en Orbital** y cualquier cosa posterior al 9-3.
- No se culpa a nadie: ni a Finanzas de Orbital ni a quien abrió el CV en Meridian.

**Comprobación de límites** (recuentos de caracteres hechos con un script de Node, no a ojo):
- Perfil `principal-yt`: 10 escenas en 5 capítulos (máximo 5); suma 454 s, estimado ~545 s y real ~495–505 s, dentro de
  380–600.
- Conceptos clave: 4 (rango 4–6); como mucho dos tarjetas por concepto (1, 2, 2, 2).
- Tarjetas: 7 (rango 5–8), todas ≤ 58 caracteres (55, 56, 49, 48, 49, 48, 48); como mucho una por escena (s02, s04, s05,
  s06, s07, s08, s09) y ninguna en la última. Si s05 se funde con s04, se cae la de s05 (quedan 6).
- Preguntas para pensar: exactamente 2, ≤ 48 caracteres (44 y 40), `holdMs` 4500.
- Mensajes interceptados: 3 (rango 2–4), uno por capítulo (II, III y IV), ninguno en la escena final, ≤ 70 caracteres (60,
  50 y 57), `holdMs` 3500 (rango 2500–4500).
- Ni flechas, ni marcas de verificación, ni viñetas, ni emoji en tarjetas, preguntas y mensajes (comprobado con la
  expresión `FORBIDDEN_SYMBOLS` de `video/engine/scripts/lib/narration.mjs:23`). El «->» de las líneas de Orbital se
  dibuja como conector, como en V7 y V13. Los rótulos nuevos de pantalla («si otra trae la misma: mismo taller · enlace
  fuerte», 51; «a comprobar», 11) tampoco llevan símbolos prohibidos. Recontado con un script el 2026-10-05.
- Ningún identificador leído en voz (dominios, correo, rutas, ruta PDB y nombres de programa, solo en pantalla).
- `wordBudget` total de 1.225 palabras a 2,7 por segundo; segmentos de 10–26 palabras y frases de ≤ 22.

---

### V15 · s3m2 · Cápsula · «Lo que cuenta una muestra: triaje de malware en sandbox»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). Se graba en la misma sesión que V14 (s2m4). La versión
> vigente de escenas y guion será `video/sandbox-muestra/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/sandbox-muestra/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, están en
> `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V15).
>
> Revisada el 2026-10-05 (exactitud y canon, `revision-gcti.md`): la tarjeta de s02 dice «subirla puede avisarle», como
> la lección, y en voz «nadie la ha subido ahí»; la ruta del PDB lleva la imagen común con V13 y V14, «la etiqueta del
> taller» (aquí cosida en el cuello de la prenda), con su frase compartida y «no siempre la lleva»; la respuesta al
> segundo mensaje empieza por «bloquearlos sigue valiendo»; la habitación de s04 pasa a ser un teléfono de prestado (la
> «casa» es de V13); el imphash «apunta» a la familia; el pipe sale de la voz y se queda en pantalla («otro número en
> cada ejecución»), con un nuevo orden de recorte; el rótulo del informe dice «extracto»; `ctldl.windowsupdate.com` son
> «certificados de confianza»; el bloque de inserción lleva título; los encabezados de tarjetas y pregunta, en español;
> y se propone `NtMapViewOfSection` para la lección (lo decide Lidia).
>
> **Dos ajustes que no pide el validador sino el canon:**
> - El informe sale en pantalla como **extracto, sin la línea del firmante** (`Signing cert`, `src/data/s3.ts:334`): para
>   el mismo hash, V3 enseña `signed=false` (`video/diamond-e7/src/data/s03-victim.ts:32`; registro §5, punto 2). El
>   rótulo dice «extracto», porque el informe completo está justo encima, en la lección.
> - La lista de hosts sale **sin las anotaciones de la lección** (`→ C2`, `→ NTP legítimo…`, `src/data/s3.ts:340-344`)
>   hasta después de la pregunta para pensar, para que la pregunta no llegue contestada en pantalla. Al anotarse, se
>   rotulan en llano y sin el «jitter 60s» (registro §5, punto 3).

- **Carpeta:** `sandbox-muestra` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · dominio del
  curso **Collection** (S3 · Fuentes de colección, `src/data/course-gcti.ts:51`; todas las preguntas de s3m2 llevan
  `domain: 'Collection'`, `src/data/s3.ts:413`; las tarjetas llevan `"objective": "Collection"` y la insignia dice «GCTI»)
  · adversario **HOLLOW LANTERN** (`src/data/course-gcti.ts:55-57`), dos mensajes interceptados · voz `recording/lidia`
  con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V4 y V8
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`,
  `video/pivot-infra/narration.json:11`, `video/stix-isac/narration.json:11`) · música de V4 a V9
  (`Go On Going - Stayloose.mp3`, la única pista de `video/engine/music/LICENSES.md`).
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "gcti"`, `"adversary": "HOLLOW LANTERN"`, `"lesson": "s3m2"`, la
  música de arriba y `"tags"`: «análisis de malware», «sandbox», «análisis estático», «análisis dinámico», «imphash»,
  «ssdeep», «fuzzy hashing», «inteligencia de amenazas», «threat intelligence», «GCTI». Título de YouTube: «Lo que cuenta
  una muestra: triaje de malware en sandbox | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500.
- **Léxico nuevo:** `ssdeep` («ese ese dip»), `imphash` («imp jash»), `PDB` («pe de be»), `sandbox` («sánbox»).
- **Lo que se lee no se deletrea:** la voz dice «el programa», «la muestra», «su servidor de siempre», «uno de repuesto»,
  «la tarea», «la carpeta donde se hizo». Van solo en pantalla los dominios, el hash, la ruta del ejecutable, el nombre
  del pipe, el de la tarea, la ruta del PDB, la fecha de compilación y el número del informe. Ninguna excepción. «E7» sí
  se dice: es el nombre del evento y V4 ya lo dice en voz (`video/pivot-infra/narration.json:44`). La voz no nombra
  VELVET CICADA ni GLASS VIPER: dice «el atacante» o «su dueño», como V7.

**Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cuatro momentos: `no-hits` («check»),
`blackout` («error»), `triage` («block», el candado sobre los dos hosts del actor) y `label` («ping2»).

**Duración:** suma de `s` **218 s** (`wordBudget` a 2,7 palabras/s: 54, 103, 81, 130, 157 y 65; unas 590 en total). El
guion se queda en **unas 550 palabras**, por debajo del presupuesto: V8 tenía 559 con un solo mensaje, y V15 lleva dos,
que suman unos 4–5 s cada uno entre la espera y la voz del adversario. Un borrador de comprobación (no es el guion) da
41, 102, 67, 122, 155 y 62 palabras (549). Para llegar ahí, la frase del pipe de s03, que la revisión ponía la primera
en el orden de recorte, ya sale de la voz y se queda en pantalla. Estimado de `build-timeline --estimate`, **unos
250–255 s (~4:10–4:15)**, a partir de V8 (559 palabras, 4:13); con el ritmo de Lidia (V8 grabó al 92 % de su
estimado), **unos 230–235 s (~3:50–3:55)** renderizados. Dentro de 190–260. No se rellena. La suma no predice bien el
renderizado (V5 salió a 0,89 veces su suma y V4 a 1,22), así que el primer borrador se mide por los dos lados. Si el
estimado pasa de 255 s, se recorta en este orden: primero, en s04, la frase del C2 de repuesto (pasa a pantalla); solo
después, en s05, la de la fecha de compilación, porque la regla 3 del cierre la nombra. Si se acerca a 190 s, se alarga
s04, la de leer la lista de hosts.

**Inserción:** en `src/data/s3.ts`, lección s3m2, entre el párrafo del triaje («El triaje empieza separando
infraestructura del actor de ruido del sistema…», bloque `:346-349`, texto en `:348`) y el primer check («Of the five
contacted hosts, which should be actioned as C2…», `:350-364`), como bloque `youtube`:
`{ t: 'video', title: 'Lo que cuenta una muestra: triaje de malware en sandbox', youtube: '<id>', poster: 'videos/sandbox-muestra-poster.png', transcript: 'videos/sandbox-muestra-transcript.txt' }`.
Es el sitio de V3 y V7: justo antes de los cuatro checks que preguntan por los mismos datos (los cinco hosts; imphash y
ssdeep; ssdeep; el PDB). Para entonces la lección ya ha presentado todo lo que enseña el vídeo: estático y dinámico
(`:292`), hashes, imphash, ssdeep y PDB (`:297-301`), la regla de OPSEC (`:316`), el informe (`:327-344`, la fecha
falseable en `:331`) y el triaje con sus pivotes (`:348`). El párrafo de justo antes contesta la pregunta para pensar;
es el mismo caso que V7 y V8, y el vídeo la hace igual sobre la lista sin anotar. Se fija en la suite `lesson videos` de
`src/data/content.test.ts`, junto a los demás (`:270-284`).

**Enfoque («la copia del programa que llamó a casa»):** después de E7 (V3), la analista de Meridian tiene una copia del
programa que el EDR vio en `ENG-WS-041` el 5 de marzo. El vídeo hace el triaje entero en el orden en que se trabaja:
antes de abrirla, no la sube a ningún sitio público (busca el hash); la detona en un sandbox propio; lee las dos mitades
del informe; separa a quién llama ella de lo que Windows hace solo; y mira qué campos la unen a sus parientes. Es lo que
pide la lección: leer el informe «con ojo de triaje» y separar lo del actor del ruido (`src/data/s3.ts:321`). HOLLOW
LANTERN, el equipo de infraestructura del adversario (`src/data/course-gcti.ts:57`), propone dos atajos que le
convienen: que la subas a la vista de todos y que te rindas porque tiene dominios de sobra. Una frase sitúa a quien no
vio V3: el 5 de marzo, ese programa llamó a casa desde un equipo de ingeniería de Meridian. Nada lleva fecha más allá de
esa línea de V3 (ni la búsqueda, ni la detonación, ni ningún bloqueo), como V9.

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Una muestra dirigida no se sube a un servicio público a la ligera: los atacantes vigilan si sus muestras aparecen, y si la ven pueden saber que los has descubierto y cambiar de infraestructura. Primero se busca el hash, que no sube el fichero; se sube solo si compensa el riesgo de avisarle (`src/data/s3.ts:316`; s3m2q3 y q10, `:551`) | Un coche raro aparcado en tu calle: buscas la matrícula en silencio; no le dejas una nota en el parabrisas, porque mañana puede aparcar en otra calle | «Muestra dirigida: busca el hash; subirla puede avisarle» |
| 2 | El informe tiene dos mitades y no es un veredicto. Estático: lo que se lee sin ejecutarla, lo que lleva escrito. Dinámico: detonarla, o sea, ejecutarla en el sandbox (una máquina aislada, de usar y tirar) y mirar qué hace. El sandbox lo apunta todo, también lo que Windows hace solo: de cinco hosts, dos son del actor y tres son ruido del sistema, y bloquear los cinco deja a toda la flota sin hora ni comprobación de conexión (`:292`, `:321`, `:348`; s3m2q1 y q4) | Un teléfono de prestado donde apuntas cada llamada: salen las del invitado y las que el propio teléfono hace solo (ponerse en hora, comprobar si hay cobertura). Si cortas todos los números, el teléfono se queda hasta sin hora | «Estático: sin ejecutar. Dinámico: detonar y observar» · «Antes de bloquear, separa al actor del ruido» |
| 3 | Lo que lleva escrito te habla de sus parientes. El hash es esta copia exacta (un byte distinto y ya es otro); el imphash, la lista de lo que pide a Windows, apunta a la familia por toolchain (apunta, no demuestra: con tablas de imports pequeñas o binarios empaquetados se repite en ficheros sin relación); el ssdeep mide el parecido y delata una variante recompilada; la ruta del PDB no siempre está, pero si otra muestra trae la misma, es un enlace fuerte al entorno del autor; la fecha de compilación la pone quien compila y vale poco como enlace (`:297-301`, `:329-332`, `:348`; s3m2q2 y q7) | Ropa a medida: el hash es esta prenda exacta (la «ropa» de V7, que se cambia en un minuto); la ropa nueva se delata por las mismas piezas, casi el mismo patrón y, a veces, **la etiqueta del taller** cosida en el cuello, por dentro. Es la imagen común de la ruta del PDB en V13, V14 y V15 | «Variante recompilada: ssdeep. Mismos imports: imphash» |

**Escenas:** seis, en tres capítulos (La muestra · Leer el informe · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «La copia que llamó a casa» | I La muestra | 20 | Tira a media luz con las líneas del EDR de V3, tal cual y sin el campo `signed` (como V7): «05-03-2026 · 02:11:47Z · ENG-WS-041», `C:\ProgramData\UpdSvc\updsvc.exe`, `sha256=9f3a...e1` y, debajo, la conexión a `update-svc-cdn.com:443`; al lado, «Meridian Dynamics · aeroespacial». De la línea del hash se desprende una ficha, «muestra · SHA-256 `9f3a2c...e1`», que entra en una caja cerrada todavía apagada. Título «Lo que cuenta una muestra» hacia los 7 s (siempre antes de los 12), con «triaje de malware en sandbox» debajo. La promesa en tres chips: «sin avisarle · lo suyo y el ruido · sus parientes» | La promesa en los primeros 10 s y el puente con V3 en una sola frase (el 5 de marzo, ese programa llamó a casa desde un equipo de ingeniería de Meridian) · `edr, sample, title, promise` |
| s02-hash «Antes de abrirla» | I | 38 | La pantalla de un servicio público de análisis, genérico y sin marca («servicio público · decenas de antivirus»), con un botón «Subir muestra» que late. Mensaje interceptado. Respuesta: junto al botón, un ojo con «también puede mirar el atacante» y la cadena «si la ve · puede saber que lo has descubierto · cambia de dominios». La viñeta del coche: una calle con un coche aparcado; a la izquierda, una libreta con la matrícula («la buscas tú, en silencio»); a la derecha, tachada, una nota en el parabrisas («te he visto»). La búsqueda por hash: «buscar · `9f3a2c...e1`», con el chip «no sube el fichero», y el resultado, «sin resultados», a 60 px. Debajo, pequeño y en gris, la otra razón de la lección: «y lo que se sube, otros lo pueden descargar». La tarjeta, con la búsqueda ya quieta. Después, la caja cerrada de s01 se enciende: «sandbox interno de Meridian · máquina aislada, de usar y tirar» | No se sube a la ligera: se busca el hash, que no avisa a nadie, y la muestra se detona en casa. Nombres: hash (explicado antes: un código que sale del fichero y lo identifica) y sandbox. En voz, «nadie la ha subido **ahí**» (que no esté en un servicio no dice nada de los demás) y «la detonas», con su explicación (ejecutarla para ver qué hace), porque la tarjeta de s03 usa ese verbo · `upload, reply, car, lookup, no-hits, own-sandbox` · **intercept** |
| s03-mitades «Dos mitades» | I | 30 | El informe de la lección en extracto, con el rótulo «Informe de sandbox · extracto · GLASS VIPER stage-1 · MER-2026-023» y sin la línea `Signing cert`. Dos bandas: ESTÁTICO arriba (hash, imphash, ssdeep, fecha, PDB, imports) y DINÁMICO abajo (pipe, persistencia, hosts). La de arriba se ilumina y se atenúa enseguida con «la leemos luego». La de abajo, línea a línea: `schtasks /create /tn WindowsUpdateCheck` con «tarea para volver a arrancar»; el pipe `vc_pipe_4f8a1c9e` y, a su lado, en pequeño, el de E7 en V3, `vc_pipe_3a7f09c1`: el prefijo `vc_pipe_` en cian en los dos y los ocho caracteres finales en ámbar, con «mismo formato · otro número en cada ejecución» (solo en pantalla: la voz no lo comenta). Nombres: STATIC ANALYSIS · análisis estático y DYNAMIC ANALYSIS · análisis dinámico. La tarjeta, con las dos bandas ya quietas. Cierre del capítulo: las dos bandas con «lo que lleva escrito» y «lo que hace» | Estático, sin ejecutar; dinámico, detonar y mirar. La tarea, solo como lo que hace al ejecutarse en el sandbox; el pipe, solo en pantalla · `report, static, task, pipe, dynamic, wrap` |
| s04-llamadas «Cinco llamadas» | II Leer el informe | 48 | Se amplía la lista de hosts contactados, **sin** las anotaciones de la lección: cinco filas con su puerto (`update-svc-cdn.com:443`, `ocsp-verify-node.example:443`, `time.windows.com:123`, `ctldl.windowsupdate.com:80`, `www.msftconnecttest.com:80`). Pregunta para pensar, con la lista quieta. Respuesta: la viñeta del teléfono de prestado (un móvil y una libreta de llamadas: dos del invitado y tres que hace el propio teléfono, con un reloj, un escudo y un icono de cobertura). Dónde mirar, por pasos: dos filas se encienden en rosa, `update-svc-cdn.com` («su servidor de siempre · el de E7») y `ocsp-verify-node.example` («de repuesto»); las otras tres en gris, rotuladas en llano: «poner la hora», «certificados de confianza de Windows», «¿hay internet?», y encima «las hace Windows solo, con muestra o sin ella». Contrafactual: un candado sobre las cinco y, en un mapa de los equipos de Meridian, relojes en blanco y la conexión con interrogación: «gol en propia puerta». Se deshace y el candado queda solo sobre las dos rosas, sin fecha. La tarjeta. Después, el repuesto ampliado junto a las dos líneas de conexión de E7 en V3 (las dos a `update-svc-cdn.com`): «en la alerta de E7: no salía · lo ha dado el sandbox» | El sandbox lo apunta todo; el informe no es un veredicto; dos de cinco son del actor y bloquear los cinco es un gol en propia puerta. Además, el dinámico enseña infraestructura que la alerta no había visto · `hosts, phone, two, three, blackout, triage, spare` · **think** |
| s05-etiqueta «Lo que lleva escrito» | II | 58 | Mensaje interceptado, sobre las dos filas rosas de s04, que siguen con su candado. Respuesta: se vuelve a la banda ESTÁTICO. La viñeta de la ropa a medida: una prenda colgada, y cuatro cosas que se encienden al compás de la voz. Primero, la prenda entera en ámbar con `SHA-256 9f3a2c...e1` («esta prenda exacta · un byte y ya es otra»). Luego las piezas (botones, forro) junto a la línea `Imports` (`MapViewOfSection, CreateNamedPipeA, CreateProcessA`, o `NtMapViewOfSection` si Lidia acepta el cambio de la lección; ver decisiones) y `Imphash 1b8d4f2a... · comparte tabla de imports con 3 muestras previas`, con el rótulo «apunta a la familia». Luego el patrón de corte, superpuesto a otro casi igual, con `ssdeep · 94 % · variante de 2026-01`. Nombres IMPHASH y SSDEEP (fuzzy hashing). La tarjeta, con la prenda quieta. Después se da la vuelta al cuello y aparece **la etiqueta del taller** (el componente común a V13, V14 y V15), cosida por dentro: `D:\proj\cicada\loader\Release\ldr.pdb` en monoespaciada, sin resaltar ninguna parte, con «no siempre la lleva» y «si otra trae la misma: mismo taller · enlace fuerte». Nombre PDB PATH. Por último, `Compile time : 2026-02-19` con «la pone quien compila · a veces, falsa» y el chip «enlace débil». Cierre del capítulo: el dominio («se cambia en un rato») frente a la prenda nueva que se parece a la vieja | El hash es exacto y frágil; imphash y ssdeep apuntan a la familia y a la variante recompilada; el PDB, cuando está y se repite, une al autor; la fecha de compilación, poco. La voz dice la frase común de la etiqueta palabra por palabra (ver abajo) · `reply, garment, imports, imphash, ssdeep, label, pdb, date, close` · **intercept** |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas, cada una con su viñeta en miniatura (el coche, el teléfono, la prenda); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección» (s3m2, 10 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (dominio Collection), una por escena de s02 a s05, cada una seguida de al menos una frase (unos
  5 s de escena) antes de cambiar de escena:
  - «Muestra dirigida: busca el hash; subirla puede avisarle» (s02) (55)
  - «Estático: sin ejecutar. Dinámico: detonar y observar» (s03) (52)
  - «Antes de bloquear, separa al actor del ruido» (s04) (44)
  - «Variante recompilada: ssdeep. Mismos imports: imphash» (s05) (53)
- **Pregunta para pensar:** «Llamó a cinco sitios. ¿Bloqueas los cinco?» (s04) (42), con la lista de hosts sin anotar
  delante y `holdMs` 4500. Respuesta: no; dos son suyos, el servidor de siempre y uno de repuesto, y los otros tres los
  hace Windows solo (la hora, sus certificados de confianza y la prueba de conexión). Bloquearlos todos dejaría a todos
  los equipos de Meridian sin hora ni comprobación de conexión: el «autogol clásico» de la lección
  (`src/data/s3.ts:348`; el check de `:350-364`).
- **La frase común de la etiqueta del taller** (s05; la misma, palabra por palabra, que V14 dice en su s04; solo V15
  añade «cosida en el cuello»): «Al compilar, a veces se queda escrita dentro la carpeta donde se hizo. Es como la
  etiqueta del taller, cosida en el cuello, por dentro. No siempre la lleva. Pero si otra trae la misma, salen del mismo
  taller.» Después, el nombre: «Es la ruta del PDB». Nunca «la etiqueta» a secas (en V7 es el disfraz de la tarea,
  `video/attack-piramide/narration.json:77`), ni «no la puede quitar», ni «todas la llevan».
- **Mensajes interceptados** (HOLLOW LANTERN, `holdMs` 3500, uno por capítulo):
  - s02 (capítulo I): «Súbela a un servicio público. Cuantos más ojos, mejor.» (54). El error concreto que la narradora
    corrige: que publicar la muestra sale gratis. Más ojos, sí, y entre ellos pueden estar los suyos: los atacantes
    vigilan si sus muestras aparecen en público, y si la ven pueden saber que los has descubierto y cambiar de
    infraestructura (`src/data/s3.ts:316`; s3m2q3, `:443-452`). Con la ironía en el marco: quien lo propone es justo el
    equipo que cambiaría los dominios. Es la misma trampa que su «¿Por qué no vienes a verme?» de V4
    (`video/pivot-infra/narration.json:378`), ahora con la muestra en vez del servidor.
  - s05 (capítulo II): «Bloquea esos dos, analista. Tengo más esperando su turno.» (57). El error: que, como un dominio
    nuevo le sale barato, bloquear no sirve y cambiar de dominio le convierte en otro. La respuesta empieza por
    «Bloquearlos sigue valiendo: le obligas a gastar otro», porque s04 acaba justo bloqueando esos dos. Después le da la
    razón en el dato («un dominio lo cambia en un rato», como dice la lección: «rotar dominios es barato»,
    `src/data/s2.ts:895`) y se la quita en la conclusión: aunque cambie de dominio, la muestra sigue contándote de dónde
    viene. El imphash y el ssdeep la unen a muestras que ya tenías (`src/data/s3.ts:329-330`), y unos dominios distintos
    no rompen el grupo (la misma fila de `s2.ts:895`). Nunca que la muestra «encuentra» compilaciones futuras ni que te
    lleve a su próximo dominio. «Esperando su turno» encaja con los dominios que nacen en lote y se quedan dormidos de V4
    (`video/pivot-infra/narration.json:308`) sin enseñar ninguno.

  Los dos mantienen su voz de V4 y V8 (tutea, frases cortas, ironía, «analista»; registro §3) y no contradicen sus cuatro
  mensajes publicados. Ninguno marca el género de quien habla.
- **Cierre:** tres reglas y una sola tarea.
  1. Una muestra hecha a medida no se sube a la ligera: primero, su hash.
  2. En el informe, lo que Windows hace solo es ruido: sepáralo antes de bloquear.
  3. Para dar con sus parientes, imphash, ssdeep y la ruta del PDB; la fecha de compilación, no.

  Tarea: las preguntas de la lección (s3m2, 10 preguntas; las q1, q2, q3, q4, q7 y q10 tocan lo que cuenta el vídeo).
  No se manda a ningún laboratorio: ninguno de S3 practica s3m2 (ver «Laboratorios»).

**Se queda fuera** (y dónde está):
- **La firma de la muestra** y «firmado no es benigno»: `Signing cert` (`src/data/s3.ts:334`), el final del párrafo del
  triaje (`:348`) y las preguntas s3m2q6 (`:484-497`) y q9 (`:529-542`). Motivo: V3 enseña `signed=false` para el mismo
  hash (registro §5, punto 2); ver decisiones.
- **La evasión del sandbox** (la muestra que detecta la máquina virtual y no hace nada): s3m2 no la enseña y el plan no
  la pide (`docs/superpowers/plans/2026-09-25-lesson-videos.md:1524`). Solo sale en Security+
  (`src/data/secplus/sp4-part1.ts:134,141`) y en la pregunta de nivelación pl-s3q3
  (`src/data/placement-gcti-s3.ts:83-92`), que el vídeo no contesta.
- **El named pipe en voz:** sale solo en pantalla, en s03. Son dos ejecuciones de la misma compilación, así que no
  demuestran lo que dijo V3, que el patrón sigue ahí al recompilar (`video/diamond-e7/narration.json:97`).
- **Los vértices del diamante** de cada artefacto (el callout `:310`; s3m2q5 y q8, `:468-482`, `:514-527`): ya los contó
  V3 («de la muestra sacas el C2 que lleva escrito dentro», `video/diamond-e7/narration.json:255`).
- **El mutex único** del callout (`:310`): no está en el informe.
- **La segunda razón de OPSEC** (documentos internos al alcance de terceros, `:316`; s3m2q10, `:557`): solo en pantalla,
  en gris, en s02.
- **Qué hacer después con los indicadores** (normalizarlos, darles contexto y convertirlos en detecciones, `:392`): el
  vídeo se queda en «el informe no es un veredicto».
- **El ejemplo genérico de PDB** `C:\Users\kaz\dev\stage2\...` del último check (`:397`): es otro binario (registro §5,
  punto 22).
- **Los 14 dominios** de s3m2q4 (`:458`): bastan los cinco del informe.
- **El intervalo del beacon** (`jitter 60s`, `:340`): las anotaciones de la lista se sustituyen por rótulos en llano
  (registro §5, punto 3).

**Laboratorios:** ninguno de S3 practica s3m2, así que la tarea final son las preguntas de la lección. Los tres rozan algo
del vídeo y ninguno queda destripado:
- **Lab 3A** (Pivot Hunt, `src/data/labs.ts:98-113`; grafo en `:640-742`): el vídeo solo enseña `update-svc-cdn.com`, ya
  legible en V3 y V4 (registro §4), y `ocsp-verify-node.example`, que no está en el grafo. Ni `141.98.6.10`, ni el
  certificado, ni el correo de registro, ni ningún nombre del laboratorio.
- **Lab 3B** (YARA Forge, `src/data/labs.ts:114-124`; datos en `:765-843`; `src/components/labs/YaraLab.tsx`). Es la
  regla más estricta:
  - El vídeo no habla de YARA, ni de reglas, ni de qué cadenas sirven para una regla, ni de cadenas raras o comunes.
  - No enseña `vc_stage2.bin`, los bytes `{ 8B 45 FC 33 45 F8 8B 4D F4 }`, el user-agent, `kernel32.dll` ni
    `POST /api/v2/telemetry`.
  - No nombra `VC_Loader_v1.dll` ni `VC_Loader_v2.dll`, ni dice «variante 1» o «variante 2».
  - El PDB va con la frase común: «a veces se queda escrita», «no siempre la lleva», «si otra trae la misma». Es exacto
    (la ruta se puede quitar al compilar) y no destripa nada: el laboratorio ya imprime «raro» y «(solo variante 1)»
    junto a esa cadena (`src/data/labs.ts:775`; `src/components/labs/YaraLab.tsx:86-90`), y su solución está en otra
    cadena. Nunca «todas sus variantes la llevan», «no la puede quitar» ni que una búsqueda por el PDB encuentre la
    familia entera.
  - La ruta del PDB sale tal como la enseña la lección (`src/data/s3.ts:332`); el laboratorio ya la enseña como `$s1`
    (`labs.ts:771-776`).
  - La variante de enero del ssdeep no se relaciona con ninguna muestra del laboratorio.
  - El vídeo no dice que la muestra del informe sea la variante 1 «del incidente de Meridian» (`labs.ts:819`); eso sigue
    siendo solo para el registro (§7, V7).
- **Lab 3C** (CMF Builder, `src/data/labs.ts:125-135`; datos en `:394-445`): dos de sus casos tienen la respuesta
  «sandbox» (a qué C2 llama la muestra y qué persistencia crea, `:416-423`). El vídeo lo enseña porque lo dice la propia
  lección (`src/data/s3.ts:30`, `:292`, `:303`), pero nunca plantea qué fuente responde a qué pregunta ni dice qué
  responde el EDR (el caso de los 8.000 equipos, `labs.ts:426`). Las líneas de V3 de s01 son historia, no una respuesta.
- **Nivelación:** el vídeo no contesta pl-s3q3 (evasión) ni pl-s3q4 (compartir con el ISAC). pl-s3q12 (qué observable
  dura un año) tampoco: el pipe no se comenta en voz y, en pantalla, compara dos ejecuciones de la misma muestra, no
  recompilaciones.

**Canon nuevo que fija V15** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Sin fecha ni hora** (como V9), después de E7: ni la búsqueda del hash, ni la detonación, ni la decisión de bloquear
  llevan fecha. Las únicas horas en pantalla son las de V3 (`02:11:47Z` en s01 y las conexiones de `02:13:02Z` y
  `02:14:01Z` en s04).
- **La muestra del informe MER-2026-023 es la copia del programa que el EDR vio en `ENG-WS-041`** el 5-3
  (`C:\ProgramData\UpdSvc\updsvc.exe`, `9f3a...e1`; `video/diamond-e7/src/data/s03-victim.ts:25-32`). El registro ya
  decía que es la misma muestra (§3); V15 lo enseña en pantalla, con las dos grafías del hash, `9f3a...e1` en la tira
  de V3 y `9f3a2c...e1` en el informe. No se dice quién recogió la copia ni cuándo.
- **La búsqueda del hash** en un servicio público de análisis, sin nombre ni marca: «sin resultados». Meridian no sube
  la muestra. En voz, «nadie la ha subido ahí, lo normal en una hecha a medida»: no dice nada de otros servicios. Es
  compatible con que la familia ya se conozca (los vendors siguen a GLASS VIPER desde el 2025-11-03,
  `src/data/s4.ts:1023-1025`; el imphash la une a tres muestras previas, `src/data/s3.ts:329`): lo que no está en ese
  servicio es esta compilación exacta.
- **La detonación** en el sandbox interno de Meridian, la fila del CMF (`src/data/s3.ts:72`), rotulado «máquina aislada,
  de usar y tirar».
- **El pipe, en dos ejecuciones de la misma muestra:** `vc_pipe_4f8a1c9e` en el sandbox (`src/data/s3.ts:337`) y
  `vc_pipe_3a7f09c1` en E7 (`video/diamond-e7/src/data/s03-victim.ts:36-38`), juntos en pantalla: mismo formato
  `vc_pipe_%08x`, otro número en cada ejecución. Nada sobre recompilaciones.
- **La tarea `WindowsUpdateCheck`** sale solo como lo que la muestra hace en el sandbox. Nada dice que el 5-3 se creara
  en `ENG-WS-041` (V7 tampoco lo dice; registro §5, punto 1).
- **El C2 de repuesto** `ocsp-verify-node.example` no salía en las líneas de la alerta de E7 (V3 solo enseña dos
  conexiones a `update-svc-cdn.com`, `s03-victim.ts:42-45`): «lo ha dado el sandbox». No se dice si la red de Meridian
  llegó a hablar con él.
- **La decisión de triaje:** de los cinco hosts, los dos del actor llevan el candado; los tres de Windows, no. Sin
  fecha, y sin relación con E9 ni con el «last seen» del 2026-03-07 de `update-svc-cdn.com` (V4).
- **Dos mensajes nuevos de HOLLOW LANTERN**, sin fecha: «Súbela a un servicio público. Cuantos más ojos, mejor.» y
  «Bloquea esos dos, analista. Tengo más esperando su turno.» (`video/sandbox-muestra/narration.json`, s02 y s05).
- **Las imágenes:** la «ropa» sigue siendo el hash, como en V7. **La etiqueta del taller es la ruta del PDB**, la misma
  en V13, V14 y V15: un solo componente con la ruta en monoespaciada; en V15, cosida en el cuello de la prenda. Su frase
  en voz es común con V14 («no siempre la lleva» incluido). V15 no usa el «acento» (V3: el patrón del pipe; V7: nombres
  y rutas en disco), ni la llave (V4, V7), ni la carta (V8), ni los vecinos o el bloque de pisos (V4, V8), ni la «casa»
  (V13: Meridian), ni «la etiqueta» a secas (V7).
- Sin personas nuevas.

**No se toca:**
- El dosier de DEEP WELL (`src/data/course-gcti.ts:59`): ni certificados compartidos, ni `kazuo.tanji@`, ni «una sola
  organización».
- El dosier de BROKEN CHAIN (`src/data/course-gcti.ts:40`): ni «el mismo PDB en tres muestras», ni cuántas muestras
  comparten el PDB (registro §5, punto 11). Las «3 muestras previas» del imphash son de la lección (`src/data/s3.ts:329`)
  y no se relacionan con el PDB.
- Los dos loaders de s2m4 con el mismo PDB (`src/data/s2.ts:871-898`): es la demo de V14, que se graba en la misma
  sesión. V15 no enseña ningún acierto del PDB en otra muestra; dice qué significaría.
- `4c81...b3` y el árbol del 2-3 (V7): no salen. La fecha de compilación (2026-02-19) no se compara con ninguna otra
  compilación ni con ninguna fecha del caso (canon de V7, registro §7).
- El «cicada» de la ruta del PDB: ni se resalta ni se comenta. De dónde sale el nombre VELVET CICADA es un hallazgo del
  Lab 3A (`src/data/labs.ts:691`).
- La firma (registro §5, punto 2) y el intervalo del beacon (punto 3): no salen.
- Ningún servicio real: la pantalla de s02 es genérica y no imita la de VirusTotal, aunque la lección lo cite como
  ejemplo (`src/data/s3.ts:316`).
- No se dice qué pasó después del triaje: ni si E9 usó alguno de los dos hosts, ni por qué `update-svc-cdn.com` deja de
  verse el 7-3, ni que el atacante «no se enteró» por no subir la muestra.
- No se culpa a nadie de Meridian.

**Comprobación de límites** (perfil `capsula-yt`; caracteres y palabras contados con un script tras la revisión):
- Duración: suma 218 s; estimado ~250–255 s; renderizado previsto ~230–235 s; ventana 190–260. Sí, con el orden de
  recorte de «Duración» si el estimado pasa de 255 s.
- Capítulos: 3 (máximo 3). Sí.
- Conceptos clave: 3 (2–3). Sí.
- Tarjetas: 4 (3–5), una por escena de s02 a s05, ninguna en s06, todas con `"objective": "Collection"`. Caracteres: 55,
  52, 44 y 53 (máximo 58). Sí.
- Pregunta para pensar: 1, en s04; 42 caracteres (máximo 48); `holdMs` 4500. Sí.
- Mensajes interceptados: 2 (1–2), en los capítulos I (s02) y II (s05), ninguno en la escena final; 54 y 57 caracteres
  (máximo 70); `holdMs` 3500 (2500–4500). Sí.
- `video.json` lleva `"adversary": "HOLLOW LANTERN"`. Sí.
- Sin flechas, marcas de verificación, viñetas ni emoji en la narración, las tarjetas y los mensajes (las flechas de las
  anotaciones de la lección no salen). Sí.
- `wordBudget` por escena: 54, 103, 81, 130, 157 y 65; el borrador de comprobación da 41, 102, 67, 122, 155 y 62
  palabras (549), ninguna frase de más de 19 (máximo 22). Sí.
- Título antes de los 12 s (hacia los 7 s, tras la primera frase de 16 palabras). Sí.

---

### V16 · sp3m4 · Principal · «Zonas de seguridad: dónde va cada cosa y qué pasa si falla»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). La versión vigente de escenas y guion será
> `video/zonas-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en `video/zonas-halden/out/script-notes.md`.
>
> **Guion escrito, revisado y congelado el 2026-10-07** (aprobado por Lidia). **Producido y subido**: por la API el
> 2026-10-08 (YouTube `PcNk_XCJmOM`, privado hasta que Lidia lo publique; la primera subida, `2H9tDjWiRpc`, se quedó
> procesando para siempre por un fallo del script ya arreglado, y Lidia la borra); 8:26, 10 escenas, 7 tarjetas, 2 preguntas, 3
> mensajes de BLIND ARCHITECT (voz `sapi/Microsoft Helena` a `rate` −2 con el efecto nuevo `megafonia`), voz de Lidia,
> música de V4 y V5. En la lección sp3m4, donde dice «Inserción», con su línea de entrada.
>
> Primer vídeo de la sección sp3 y **primera aparición de BLIND ARCHITECT**. Comparte arco con V17 (sp3m5), que lo
> continúa la semana siguiente con una sola frase de puente; cada uno se entiende sin el otro. Decisiones, riesgos y la
> pregunta de la voz, en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V16).
>
> **Revisada el 2026-10-05** (exactitud y canon, `revision-V16-V17.md`): la tarjeta de las puertas lleva «cierra» escrito;
> el rótulo de fail-closed ya no dice «no pasa nada»; el plano de antes se acota a cuatro VLAN sin filtro entre ellas, con
> el cortafuegos interno de V1 (`fw-int01`, deducido) para Operaciones, Contratistas y el SSH de Administración; el hueco
> de los 38 GB queda explicado como deducción, aceptada en decisiones; la ventanilla de la DMZ tiene bandeja y alguien
> que mira; el jump server es la puerta de la sala de mandos de la red, no la sala de control; la VLAN «aparta el
> tráfico»; la OT es «crítica, pero frágil»; mensaje de s02 y tarjeta del tap reescritos; «más sensores»; el bloque es
> `t: 'video'`.

- **Carpeta:** `zonas-halden` · perfil `principal-yt` (380–600 s renderizados; objetivo ~8:30, sin rellenar) · objetivo
  **3.2** (cabecera de la lección, `src/data/secplus/sp3-part2.ts:298-299`, y su primera frase, `:316`) · adversario
  **BLIND ARCHITECT** (sección sp3, jefe LOAD BEARING, `src/data/secplus/sections.ts:81-88`), tres mensajes
  interceptados, su primera aparición en pantalla · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **voz nueva**,
  `sapi/Microsoft Helena` con `"rate": -2` y un efecto nuevo, `megafonia`. Es la misma voz que NULL CIPHER (V11,
  Helena a `rate` 0 con `cifrado`), así que se distinguen por el efecto y el ritmo, y BLIND ARCHITECT no tiene voz de
  reserva: la reserva `machine` es solo de V11. Qué es cada cosa y la pregunta del género, en decisiones · música
  `Go On Going - Stayloose.mp3` (la única pista de la biblioteca, `video/engine/music/LICENSES.md:13`) · en
  `video.json`, `"lesson": "sp3m4"` y `"adversary": "BLIND ARCHITECT"`.
- **Etiquetas** (`video.json` → `"tags"`): security zones, zonas de seguridad, DMZ, device placement, attack surface,
  jump server, bastion host, fail-open, fail-closed, fail-safe, fail-secure, inline, tap, Security+.
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cuatro momentos: `passes` («error»,
  el paquete cruza la garita vacía), `dmz` («whoosh», el portal se muda), `closes` («lock», fail-closed en gestión) y
  `drop` («block», el equipo en línea descarta el paquete).
- **Duración:** suma de `s` **472 s** (10 escenas); `wordBudget` = `s` × 2,7, unas 1.270 palabras. El estimado del motor
  sale ~1,2 veces la suma cuando el guion llena el presupuesto (V6: 520 s de escenas estimaban ~620 s; V10: 220 s,
  273 s), así que **~565 s estimados**, y con el ritmo de Lidia (85–93 % del estimado en V5b, V6, V7) **unos 480–525 s
  renderizados (8:00–8:45)**. Los dos extremos conocidos de render frente a suma (0,89 en V5, 1,22 en V4) dan 420–576 s:
  dentro de 380–600 por los dos lados. No se rellena. Si el primer borrador estima más de 590 s, se recorta primero
  s08 (a 30 s) y después s03; si queda cerca de 420 s, se alargan s07 (las dos decisiones) y s09.
- **Inserción:** en `src/data/secplus/sp3-part2.ts`, lección sp3m4, entre el último check («A new detection appliance is
  connected to a switch mirror port…», bloque `:464-478`) y el párrafo final «Con las zonas dibujadas, los dispositivos
  colocados y el modo de fallo decidido…» (`:479-482`), como bloque `t: 'video'` con su id de YouTube, su póster y su
  transcripción propios en `public/`, precedido de una línea: «Antes de pasar a
  los cortafuegos, júntalo todo en el puerto: zonas, colocación y qué pasa cuando un control se cae». Nada del vídeo va
  antes que la lección: las zonas, la DMZ y el jump server están en `:318-379`, los modos de fallo y las puertas en
  `:380-405` (la frase de las puertas, `:383`), inline/tap y active/passive en `:406-410` y el jump server otra vez en el
  catálogo (`:414`). El párrafo final ya hace de puente a sp3m5 y a V17. Se fija en la suite `lesson videos` de
  `src/data/content.test.ts` (`:248`), con su línea `toBe('sp3m4')` en el test que ata cada vídeo a su lección
  (`:267-284`), y sin compartir póster ni transcripción con otro vídeo (`:313-326`).
- **Enfoque («el plano de la servilleta»):** lunes 16-11, el puerto rehace el plano de su red y lo dibujas tú, la
  analista («la primera analista de seguridad», `src/data/tracks.ts:149`). Es la misión 3 del curso («rediseña la
  segmentación», `src/data/secplus/labs-sp3.ts:20-22`) y lo que anuncia la lección («ese plano es el que vas a
  rediseñar», `sp3-part2.ts:316`). No hay ataque: hay decisiones de diseño, y en cada una BLIND ARCHITECT propone el
  atajo «sencillo» que deja un camino de más. Lo de hoy, en pantalla: cuatro VLAN con nombre que el router central deja
  hablar entre sí, y Operaciones detrás del cortafuegos interno (el de V1); el portal público dentro de la red de
  oficinas; y la administración entrando en gestión desde cada puesto. Lo que se aprueba el viernes 20-11: seis zonas, el portal en la DMZ,
  una sola puerta para administrar, un modo de fallo decidido para cada control en línea y sensores que solo miran. Sin
  frase de puente: es el primer vídeo de sp3, y quien siga el curso en orden lo verá **antes** que cualquier vídeo de sp4
  aunque Halden lo feche después, así que no remite a ninguno («como ya viste…») ni nombra el caso de septiembre ni la
  noche del 21-10.

**Conceptos (5) y su imagen:**

Las cinco imágenes salen del propio puerto por fuera (vallas, garitas, ventanilla, sala de mandos, barrera, cámara): una
por concepto, todas del mismo mundo, para que la red se vea como el recinto que ya conoce quien trabaja allí.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Zona de seguridad (security zone): sistemas con la misma confianza y la misma política, y en cada frontera un control que decide qué pasa. Una VLAN con nombre que el router deja hablar con todas no es una zona: aparta el tráfico, pero si el router lo pasa todo de una a otra, nadie decide qué cruza. Lo que se gana: lo que cae en una zona se queda en ella. Cada servicio publicado, cada excepción y cada camino de más agrandan la superficie de ataque (attack surface), y las zonas la recortan | El puerto visto desde arriba: áreas con valla y una garita en cada paso. Una valla con la garita vacía y la barrera levantada no separa nada | «Zona: misma confianza y un control en cada frontera» · «Separar en zonas reduce la attack surface» |
| 2 | Colocación y DMZ: lo que Internet tiene que alcanzar va en la DMZ, entre Internet y la red interna, y desde ahí nunca abre conexiones libres hacia dentro, solo las imprescindibles y con regla (`:337`). Un servidor público dentro de la red interna es un atajo: quien lo rompa ya está dentro | La ventanilla de atención a navieras y transportistas, metida en la valla: se atiende desde fuera, no tiene puerta a las oficinas, solo una bandeja para pasar papeles, y detrás hay alguien que mira cada uno. Nadie cruza por ella | «Lo que Internet debe alcanzar, a la DMZ; nunca dentro» |
| 3 | Jump server (jump box, bastion host): un solo servidor endurecido, con MFA y sesión grabada, desde el que se administra todo; la zona de gestión solo le responde a él (`:355`, `:414`). Va en la zona de gestión, no en la DMZ: publicado, el único punto de control sería el único blanco desde Internet (`:377`) | La sala de mandos de la red (no la sala de control de Operaciones, que es otra cosa y otra zona) con una sola puerta: un torno con tarjeta y PIN, y todo queda apuntado y grabado | «Jump server: el único camino para administrar» |
| 4 | Modos de fallo. Todo control en el camino del tráfico se cae algún día. Fail-open deja pasar sin inspeccionar (gana la disponibilidad); fail-closed, o fail-secure, lo para todo (gana la seguridad). Ninguno es «el bueno»: decide lo que sale más caro. Y su primo físico, que el examen mezcla: una puerta fail-safe se abre al irse la luz para que salga la gente; una fail-secure se queda bloqueada para proteger lo que guarda (`:383`) | La barrera de la garita en un corte de luz: se queda arriba (pasan todos sin mirar) o abajo (no pasa nadie). Y la salida de emergencia, que se abre | «Fail-open gana disponibilidad; fail-closed, seguridad» · «Sin luz: fail-safe abre por la gente; fail-secure cierra» |
| 5 | Inline y active frente a tap y passive. Inline: el tráfico atraviesa el equipo; tap o puerto espejo: recibe una copia. Active interviene (corta, bloquea, reescribe); passive mira, registra y avisa. Para bloquear hacen falta las dos cosas, se llame como se llame el aparato. Y el modo de fallo solo se decide en lo que va en línea: un sensor pasivo que se cae no corta nada, te deja a ciegas (`:389`, `:409`) | La cámara de la valla: ve pasar a todos, avisa, y no baja ninguna barrera (la misma cámara con la que V1 explica el IDS, `video/capas-halden/narration.json:215`) | «Bloquear exige inline y active; en un tap, solo alerta» |

**Escenas:** diez, en cinco capítulos (El plano · Vallas con control · Dónde va cada cosa · Cuando un control falla · Ver o
parar). Como en V6, el cierre vive dentro del último capítulo de contenido, así que el mensaje de cierre del capítulo V va
en s09.

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «El plano de la servilleta» | I El plano | 40 | Sello «16-11 · lunes · rediseño de la red». Una servilleta con el plano de hoy, dibujado a mano: Internet, `fw-perimetro-01` y el router central `rt-core`; colgando de él, cuatro cajas de VLAN con su nombre: Oficinas, Administración, Producción y Pruebas; y aparte, Operaciones, detrás de un «cortafuegos interno» (sin «el único»). Entre el router y las cuatro cajas, una etiqueta: «entre estas VLAN: el router no filtra». El portal, atenuado dentro de Oficinas (lo recoge s04). Al acabar la primera frase, título «Zonas de seguridad» (hacia los 7–9 s, siempre antes de los 12) con «security zones · device placement · failure modes» debajo, y la promesa en tres chips: «qué va junto · dónde va cada control · qué pasa si falla». Entra la etiqueta del adversario: «BLIND ARCHITECT · sección 3», con una línea: «vive de los planos con atajos» | La promesa en los primeros 10 s: un plano con nombres no es todavía un plano con zonas · `napkin, title, promise, adversary` |
| s02-garita «Una valla con la garita vacía» | II Vallas con control | 52 | El puerto desde arriba: la calle, la terminal de pasajeros, las oficinas, el muelle y la sala de control de Operaciones (como un área más, no como la puerta de s05), cada área con su valla y una garita en el paso; una acreditación pasa la garita de las oficinas y no la del muelle. Rótulo: «zona: misma confianza dentro · un control en cada paso». Vuelve la servilleta: un paquete sale de Oficinas, cruza `rt-core` sin pararse y llega a Producción, y la valla del dibujo se queda con la garita vacía y la barrera levantada. Mensaje interceptado. Respuesta: «la VLAN aparta el tráfico; nadie decide qué cruza» y «una VLAN sin control no es una zona»; aparece un control en la frontera entre las dos y el mismo paquete se para, salvo que una regla lo deje pasar. Nombre SECURITY ZONE | Una zona es confianza y política compartidas, con un control en cada frontera; sin ese control, una VLAN es una etiqueta · `port, checkpoint, packet, passes, empty-gate, control, zone` · **intercept** |
| s03-alcance «Hasta dónde llega un portátil» | II | 48 | «Si cae un portátil de Oficinas, ¿hasta dónde llega?»: desde un portátil de Oficinas se encienden líneas a Administración, Producción, Pruebas y el portal; Operaciones queda fuera, detrás del cortafuegos interno. El plan nuevo: seis zonas en fila con su confianza, como la tabla de la lección (`sp3-part2.ts:325-363`) pero **sin su contenido**: Internet («ninguna»), DMZ («baja»), interna («media»), OT («crítica, pero frágil», `:348`), gestión («máxima») e invitados («ninguna»), con una garita entre cada dos. El mismo portátil: «alcanza: su zona y lo que una regla permita». Nombre ATTACK SURFACE y tres chips que la agrandan: «cada servicio publicado · cada excepción · cada camino de más». Cierre del capítulo | Las zonas recortan lo que alcanza un equipo caído: eso es reducir la superficie de ataque · `laptop, reach, six, reach-after, surface, wrap` |
| s04-dmz «La ventanilla» | III Dónde va cada cosa | 54 | Se amplía el portal: `hpa-portal-web-01` («portal público de reservas de atraque»), dentro de Oficinas, junto a los puestos de Importación. En `fw-perimetro-01`, su regla, en columnas: «origen: Internet · destino: `hpa-portal-web-01` · tcp/443 · permitir». Mensaje interceptado. Respuesta: una línea punteada de Internet al portal y del portal a los puestos de al lado, «si alguien lo rompe, ya está dentro». La imagen: la ventanilla de atención a navieras y transportistas, metida en la valla, sin puerta a las oficinas: solo una bandeja para pasar papeles, con alguien detrás que mira cada uno. El portal se muda a una caja nueva entre el perímetro y la red interna, con dos reglas: «de Internet a la DMZ: solo 443, al portal» · «de la DMZ a la red interna: solo lo imprescindible, con regla; nada más». Nombre DMZ | Lo que Internet tiene que alcanzar va en la DMZ, y desde ahí no abre caminos libres hacia dentro · `portal, rule-in, inside, counter, dmz, dmz-rules` · **intercept** |
| s05-jump «Una sola puerta» | III | 54 | Hoy: «Administración a gestión · SSH · desde cada puesto» (la regla 5 de V1, un ALLOW que cruza el cortafuegos interno, `video/capas-halden/src/scenes/S05Rules.tsx:24`; sin citar V1 en voz); de varios puestos de Administración, sin nombre, sale una línea cada uno hasta las interfaces de gestión: «un camino por puesto». La imagen: la sala de mandos de la red con una sola puerta, un torno con tarjeta y PIN, y un registro con cámara. El plan: la caja del jump server, «endurecido · MFA · sesión grabada», suelta entre los puestos y la zona de gestión, dentro de ninguna zona; en `converge`, todas las líneas convergen en ella y aparece al lado la zona de gestión con sus interfaces dentro, sin rótulo de acceso. Pregunta para pensar, con dos botones: «DMZ» y «gestión». Respuesta: «gestión»; la caja entra en la zona y aparece «zona de gestión: solo responde al jump server»; la DMZ, tachada: «lo alcanzaría cualquiera desde Internet · el único control, convertido en el único blanco». Nombre JUMP SERVER, con «jump box · bastion host» debajo. Cierre del capítulo | Un solo camino endurecido y vigilado para administrar, dentro de la zona de gestión · `today, many-paths, room, jump, converge, answer, bastion, wrap` · **think** |
| s06-barrera «Cuando se va la luz» | IV Cuando un control falla | 48 | «Lo que va en el camino del tráfico acabará fallando», con tres chips: «memoria · firmas corruptas · corriente». La barrera de la garita en un corte de luz (antes del corte, la garita con su vigilante y la barrera con corriente; no el dibujo vacío de s02), con dos finales: arriba (los camiones pasan y nadie mira) y abajo (cola de camiones, no pasa nadie). Nombres FAIL-OPEN («pasa sin inspeccionar · gana la disponibilidad») y FAIL-CLOSED («no pasa ni un camión · gana la seguridad», con «también: fail-secure» en pequeño). Mensaje interceptado. Respuesta: «¿siempre? Depende de qué sale más caro» | Qué hace un control en línea cuando se cae · `inline, causes, barrier, open, closed, depends` · **intercept** |
| s07-decidir «Dos controles, dos respuestas» | IV | 54 | Dos equipos en línea del plan. Primero, el cortafuegos nuevo delante de la zona de gestión. Pregunta para pensar, con dos botones: «abre» y «cierra». Respuesta: cierra; detrás están los mandos de cada switch y cada cortafuegos, un rato sin administrar sale más barato que dejarlos sin inspección, y el tráfico del puerto no pasa por ahí. Rótulo FAIL-CLOSED. Después, el equipo en línea que va a entrar en la red que mueve las bombas de las esclusas (el ejemplo de la lección, `sp3-part2.ts:391-405`), con la nota de Operaciones: «si se paran las bombas, se puede inundar un muelle»; rótulo «fail-open, o fuera del camino», y debajo «el riesgo se cubre separando y vigilando». Barra final: «ninguno es el bueno: decide lo que cuesta más» | La misma pregunta, dos respuestas, según lo que esté en juego · `mgmt-fw, closes, why, pumps, flood, opens, cost` · **think** |
| s08-puertas «La salida de emergencia» | IV | 38 | La misma pregunta en una puerta: corte de luz en el edificio de oficinas. La salida de emergencia se abre (FAIL-SAFE · «primero, la gente»); la puerta de la sala de servidores se queda bloqueada (FAIL-SECURE · «primero, lo que guarda»). Rótulo con la frase de la lección: «en las personas manda la vida; en los datos, la protección» (`:383`). Cierre del capítulo | El primo físico que el examen mezcla: puertas fail-safe y fail-secure · `power-cut, exit, server-room, life, wrap` |
| s09-camara «La cámara no baja la barrera» | V Ver o parar | 48 | El plan pone más sensores, en taps y puertos espejo (no los estrena: V1 ya tiene uno detrás del cortafuegos el 3-9, `video/capas-halden/narration.json:215`). La imagen: la cámara de la valla, que ve pasar a todos y no baja la barrera. Dos ejes en cruz: «dónde está: inline (el tráfico lo atraviesa) · tap (recibe una copia)» y «qué puede hacer: active (corta, bloquea, reescribe) · passive (mira, registra, avisa)». Un paquete por el tap: alerta, y sigue su camino; el mismo paquete por un equipo inline y active: descartado. Tachado: «un IPS en un puerto espejo no para nada, aunque se llame IPS». El sensor del tap se apaga: «punto ciego · no corta nada»; rótulo «el modo de fallo solo se decide para lo que va en línea». Nombres INLINE / TAP y ACTIVE / PASSIVE. Al final, el sello del plan: «plan de zonas · aprobado en el comité de cambios · 20-11 · lo ejecuta Infraestructura (L. Ferrer) · por fases desde el 1-12» | Para bloquear hay que estar en el camino y poder actuar; lo pasivo solo ve, y si falla deja a ciegas, no corta · `sensors, camera, axes, alert-passes, drop, blind, only-inline, approved` |
| s10-recap «Tres reglas» | V | 36 | Tres tarjetas de reglas, una cada vez, con su icono (valla, ventanilla, barrera); tarjeta final Alertópolis: «Tu turno: el laboratorio Zone Defense» (spl3a, 12 sistemas y cuatro zonas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 3.2), una por escena en s02–s06, s08 y s09; ninguna en s01, en s07 (la escena de la
  pregunta, con dos decisiones que comparar) ni en el cierre:
  - «Zona: misma confianza y un control en cada frontera» (s02) (51)
  - «Separar en zonas reduce la attack surface» (s03) (41)
  - «Lo que Internet debe alcanzar, a la DMZ; nunca dentro» (s04) (53)
  - «Jump server: el único camino para administrar» (s05) (45)
  - «Fail-open gana disponibilidad; fail-closed, seguridad» (s06) (53)
  - «Sin luz: fail-safe abre por la gente; fail-secure cierra» (s08) (56). El motivo de la puerta que cierra (lo que
    guarda) va en el rótulo de s08; en la tarjeta no, porque «por el activo» tras una coma se leía como «abre por el
    activo», y «(activo)» se confundiría con el eje active/passive de s09.
  - «Bloquear exige inline y active; en un tap, solo alerta» (s09) (54)
- **Preguntas para pensar** (`holdMs` 4500):
  - «¿El jump server, en la DMZ o en gestión?» (s05) (40). Respuesta: en la zona de gestión. La DMZ tienta porque se
    llega desde cualquier sitio, pero entonces cualquiera de Internet podría llamar a esa puerta: el único punto de
    control se convierte en el único blanco (la explicación del check de la lección, `sp3-part2.ts:377`).
  - «Cae el cortafuegos de gestión. ¿Abre o cierra?» (s07) (46). Respuesta: cierra. Detrás están los mandos de toda la
    red, y un rato sin poder administrar cuesta menos que dejarlos sin inspección; además, el tráfico del puerto no pasa
    por ese cortafuegos, así que la operación no se para. Justo después, el contraejemplo: el equipo de las bombas se
    queda abierto, o fuera del camino, porque ahí lo peligroso es parar (`:394`, `:403`).
- **Mensajes interceptados** (BLIND ARCHITECT, `holdMs` ~3800; uno por capítulo en II, III y IV, ninguno en el V):
  - s02: «¿Cortafuegos entre VLAN? Ya están separadas. Menos es más.» (58). El error que corrige la narradora: creer
    que la VLAN ya basta. La VLAN aparta el tráfico, pero si el router lo pasa todo de una a otra, nadie decide qué
    cruza: es una valla con la garita vacía. Una zona necesita un control en cada frontera (`sp3-part2.ts:321`; el fallo
    típico de la segmentación lógica, «reglas permisivas», `src/data/secplus/sp3-part1.ts:346`).
  - s04: «Deja el portal dentro, con su regla de entrada. Menos es más.» (61). El error: publicar un servidor de Internet
    desde la red interna. La regla de entrada abre el portal a cualquiera, y quien lo rompa aparece al lado de los
    puestos de Importación. En la DMZ, quien lo rompa se queda en la ventanilla (`:321`, `:337`).
  - s06: «Si se cae, que deje pasar: el puerto no se para. Menos es más.» (62). El error: una sola respuesta para todos
    los controles. Dejar pasar es lo correcto donde parar es el peligro (las bombas, s07) y lo peor delante de lo que
    guarda los mandos de la red (gestión, s07); se decide control a control, por lo que cuesta más (`:383`).
- **Cierre:** tres reglas y una sola tarea.
  1. Una zona es una valla con alguien en la garita: la misma confianza dentro y un control en cada paso.
  2. Lo que Internet tiene que alcanzar, a la DMZ; y para administrar, una sola puerta: el jump server.
  3. Cada control en línea decide qué hace al caerse según lo que cueste más; lo que solo mira una copia, ni corta ni para.

  Tarea: el laboratorio spl3a «Zone Defense», la misión 3 («rediseña la segmentación»): doce sistemas, nueve que el
  vídeo no toca y tres que ya da la tabla de la lección.
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído, porque va al final):
  - Forward y reverse proxy (`sp3-part2.ts:414`, tabla `:426-437`; quiz q5): el reverse proxy es además uno de los
    sistemas del laboratorio.
  - El load balancer (`:414`, `:450-455`; quiz q7).
  - El catálogo de sensores (taps, colectores de flujos, agentes de log, `:414`, `:456-461`): solo sale la cámara de s09.
  - Los cuatro atajos de conectividad de la lección (`:321`): el cable de un contratista en una sala de reuniones, el
    punto de acceso que llega al aparcamiento, el módem 4G que dejó un integrador y el túnel de acceso remoto sin MFA.
    Los cuatro rozan canon que no se toca (contratistas neutros y el final de sp5; la MFA del 30-11); el vídeo usa sus
    propios atajos: la VLAN sin control, el portal dentro y la administración directa.
  - Lo que contiene cada zona en la tabla (`:325-363`) y la zona de invitados más allá de su rótulo: es el laboratorio.
  - Las frases de traducción de la nota de examen (`:389`), el IPS inline en modo solo detección (`:409`) y el falso
    positivo que corta tráfico legítimo (`:448`).
- **Laboratorios:** spl3a «Zone Defense» clasifica doce sistemas en DMZ, red interna, OT y gestión
  (`src/data/secplus/labs-sp3.ts:9-23`, ítems `:61-122`), y es la tarea final. El vídeo enseña la regla y **no toca nueve
  de los doce**: el SFTP, el reverse proxy, el servidor de ficheros, la aplicación de RRHH, la impresión, el PLC de la
  grúa del muelle 3, la HMI de las compuertas, la pasarela de sensores y la consola de copias (por eso tampoco sale
  `backup01`). **Coloca tres casi literalmente**, y los tres ya los da la lección, cuya tabla reparte los doce por filas
  (`sp3-part2.ts:335-361`), antes del vídeo:
  - El portal de reservas en la DMZ (s04), frente al ítem de la web pública (`labs-sp3.ts:63-65`): «un servidor
    accesible desde internet va a la DMZ» (`sp3-part2.ts:321`) y «Web pública del puerto» en la fila de la DMZ (`:335`).
  - El jump server en gestión (s05), el ítem `:108-110`: lo responde el check de la lección (`:365-379`).
  - Las interfaces de gestión detrás del jump server (s05), el ítem `:113-116`: fila de gestión de la tabla (`:353-355`).

  spl3b (protección de datos) y spl3c (orden de recuperación) no tienen nada que ver. La frase de la misión «todo cuelga
  del mismo switch» (`labs-sp3.ts:21`) no se repite (ver «No se toca»).

**Canon nuevo que fija V16** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-11-16 (lunes): empieza el rediseño de la red.** Lo dibuja la analista, en segunda persona y sin nombre: todas las
  vías de entrada de cada zona, como pide la lección (`sp3-part2.ts:321`).
- **La red antes del plan** (en pantalla, nunca en voz): `fw-perimetro-01` en el perímetro (cola tranquila del SIEM,
  `video/siem/src/data/s08-triage.ts:14`); dentro, el router central `rt-core` (`video/siem/src/data/s02-collect.ts:78`).
  **Entre las VLAN de Oficinas, Administración, Producción y Pruebas, el router central no filtra.** Oficinas y
  Administración son **nuevas** como VLAN (Administración ya era un origen de las reglas de V1); Producción sale en el SIEM
  (`video/siem/src/scenes/parts/s10-contain/Topology.tsx:70`) y Pruebas en V5b
  (`video/ir-halden-pruebas/src/data/s03-simulacro.ts:10`). **El cortafuegos interno** (el de V1, «Cortafuegos · Zona
  Operaciones», `video/capas-halden/src/scenes/S05Rules.tsx:88`, y, deducido, el `fw-int01` del SIEM, «Firewall
  interno», `video/siem/src/data/s03-normalize.ts:66-88` y `s06-fatigue.ts:32`) tenía reglas para Operaciones, la salida
  de Contratistas y el SSH de Administración a gestión (`S05Rules.tsx:20-26`). Al registro, deducido: `srv-gis01`
  (`10.20.9.14`) queda detrás de ese cortafuegos. Es la versión de la «red plana» de la lección y del jefe que cabe con lo
  que V1 y el SIEM ya enseñan, y encaja con la q6 de la lección («the public port website, the customs office
  workstations… share one flat VLAN», `sp3-part2.ts:564`): el portal junto a los puestos de Importación, la oficina que
  trata con aduanas (`video/iam-halden/src/data/s03-leaver.ts:7`); lo único que V16 no dibuja son los PLC.
- **El hueco de los 38 GB queda explicado (deducido de V16, aceptado en decisiones):** la regla 3 vivía en el cortafuegos
  interno, y la VLAN de Producción, la de `srv-tc-app03`, cuelga de `rt-core` y sale por `fw-perimetro-01`, que el arreglo
  de V1 no tocó; así que la salida de Producción no pasaba por el cortafuegos de Operaciones. Va al registro como
  deducción; **ningún vídeo lo dice en voz ni lo enseña** (registro, «Por dónde salieron los 38 GB», `glass-harbor.md:281-283`).
- **`hpa-portal-web-01` vivía en la VLAN de Oficinas**, junto a los puestos de Importación, publicado con una regla de
  entrada 443 en `fw-perimetro-01` (**nuevo**; encaja con «internet-facing, sin WAF delante»,
  `src/data/secplus/sp4-part3.ts:57`, y con «la web pública y la ofimática de aduanas» de `sp3-part2.ts:316`). Precisa el
  «nada delante» de V10 (`docs/superpowers/plans/2026-09-25-lesson-videos.md:1477`), cuya voz congelada solo dice
  «Filtro, ninguno» (rama de V10, `video/logs-halden/narration.json:178`): al
  registro, «nada que mire dentro de la petición web (ni WAF ni filtro); delante, solo la regla 443 del cortafuegos del
  perímetro (V16)». Dos notas más, solo para el registro: con el portal en la sede, el «enlace de 1 Gb/s · 100 %» del
  21-10 (`video/logs-halden/src/data/s05-amp.ts:25`) era el del puerto (deducido); y ningún vídeo relaciona el FINDING #0147 ni el
  traversal del 21-10 con el caso de septiembre ni con nada dentro de la red.
- **Administración entraba en las interfaces de gestión por SSH desde cada puesto** (deducido): es la regla 5 de V1, un
  ALLOW que cruza el cortafuegos interno (`S05Rules.tsx:24`); que sea la forma de administrar de todo el puerto es
  lectura de V16. Sin puestos con nombre.
- **2026-11-20 (viernes): el comité de cambios aprueba el plan de zonas.** Lo ejecuta Infraestructura (L. Ferrer, ya en el
  registro, dueño de CHG-2041, `src/data/secplus/sp1-part3.ts:71`), **por fases desde el 2026-12-01 (martes)**. Seis zonas
  como las de la lección (Internet, DMZ, interna, OT, gestión, invitados); el portal a la DMZ; la zona de gestión solo
  alcanzable desde un jump server (endurecido, MFA, sesión grabada); un cortafuegos nuevo delante de gestión, fail-closed;
  el equipo en línea de la red de las bombas de las esclusas, fail-open (aviso de Operaciones: parar las bombas puede
  inundar un muelle, el check de `sp3-part2.ts:394`); más sensores pasivos en taps y puertos espejo (V1 ya tenía uno
  detrás del cortafuegos, `video/capas-halden/narration.json:215`).
- **Por qué el 1-12, fuera de la ventana 16–27-11:** así el jump server con MFA nunca está en marcha antes del 30-11, la MFA
  del proveedor de identidad (V10), y el vídeo no tiene que decir de dónde sale su segundo factor. Ningún hecho del vídeo
  pasa después del 20-11; el 1-12 solo sale en pequeño, en el sello de s09.
- **BLIND ARCHITECT, primera aparición.** Tutea a la analista y habla en frases cortas, como SILENT PAGER y RED MARROW,
  pero su registro es el del arquitecto con prisa: propone atajos de diseño que quitan una pared o ahorran un paso, y
  cierra siempre con «Menos es más.». La narradora presenta a BLIND ARCHITECT con lo que anuncia el jefe de sp3 antes
  del combate (`sections.ts:85`): vive de los planos con atajos y le basta con que falle un pilar. Ningún texto del vídeo
  marca su género («Es BLIND ARCHITECT»). El registro anota, como hizo con RED MARROW, que el dosier ya lo escribe en
  femenino («BLIND ARCHITECT derrotada», `sections.ts:87`) y qué voz lleva; si esa voz cuenta como canon, lo decide Lidia
  (decisiones).
- **Comprobado contra la cronología:** 16-11 lunes, 20-11 viernes y 1-12 martes (Node). Ninguna fecha choca con las del
  registro, V5 (11-9 a 31-10), V5b (2-10 a 16-10), V6 (19-10 a 28-10) ni V10 (20-21-10, MFA 30-11). No hay personas
  nuevas: L. Ferrer ya está en el registro, y la analista no tiene nombre.

**No se toca:**
- El caso `IR-2026-0147` (3-9 y 4-9): ni sus equipos (`OPS-WS-*`, `ADM-WS-*`, `srv-tc-app03`), ni la 01:52, ni los 38 GB.
  El plano de antes explica por dónde salieron (ver «Canon nuevo»), pero eso va al registro como deducción: ninguna
  pantalla junta Producción con la salida ni la voz lo dice. El vídeo no dice que las zonas habrían frenado nada en
  septiembre: en pantalla no hay ningún movimiento lateral fechado, y la VLAN de cuarentena del SIEM no sale.
- La noche del 20 al 21-10 (V10) y el FINDING #0147 del 1-9 (`sp4-part3.ts:55`): del portal solo se dice dónde estaba y a
  dónde va; en voz, «el portal».
- La MFA del proveedor de identidad (Sistemas, 30-11): el jump server lleva MFA como requisito del diseño, sin fecha de
  puesta en marcha anterior al 1-12, y el vídeo no dice nada del IdP.
- El dosier de sp3 (`sections.ts:87`): ningún camino de la wifi de invitados (ni de ninguna otra parte) a los PLC de las
  esclusas; ni «punto único de fallo» en voz ni en pantalla, tampoco en boca de BLIND ARCHITECT; ni «derrotada».
- **Cómo está conectada hoy la OT.** La lección se contradice (sus PLC de las esclusas están air-gapped en
  `sp3-part1.ts:394`, pero cuelgan del mismo switch que la web en `sp3-part2.ts:316` y en la misión,
  `labs-sp3.ts:21`; registro §5, punto 13). El plano de antes no tiene caja de OT, el plan nuevo la dibuja como zona sin
  decir de dónde viene, y el equipo de las bombas va «en la red de las bombas», sin línea hacia ninguna VLAN.
- Contratistas, integradores y proveedores: ninguno en ningún atajo (ver «Se queda fuera»); la caja «Contratistas» de las
  reglas de V1 no sale.
- El terreno de NULL CIPHER (sp1): certificados, claves, badges y cambios sin aprobar. El plan pasa por el comité de
  cambios y se aprueba; BLIND ARCHITECT nunca habla de cifrado.
- No se culpa a nadie de la red de antes: «nadie lo decidió», como los permisos de V6; el plano creció así.

**Comprobación de límites** (perfil `principal-yt`; recuento con Node, `[...texto].length`):
- Duración: suma 472 s; render esperado 480–525 s, extremos 420–576 s: dentro de 380–600.
- Capítulos: 5 (máximo 5). Escenas: 10.
- Conceptos clave: 5 (4–6), cada uno con como mucho dos tarjetas.
- Tarjetas de examen: 7 (5–8), de 41 a 56 caracteres (máximo 58), una por escena como mucho y ninguna en s10.
- Preguntas para pensar: 2 (exactamente 2), de 40 y 46 caracteres (máximo 48), `holdMs` 4500.
- Mensajes interceptados: 3 (2–4), uno por capítulo (II, III y IV) y ninguno en la escena final; de 58, 61 y 62
  caracteres (máximo 70); `holdMs` ~3800 (2500–4500).
- Recontado tras la revisión del 2026-10-05.
- Sin flechas, marcas de verificación, viñetas ni emoji en tarjetas, preguntas ni mensajes (comprobado con un patrón de
  Unicode).
- El título entra antes de los 12 s (s01, tras la primera frase).
- Ningún identificador en voz: `fw-perimetro-01`, `rt-core` y `hpa-portal-web-01` solo en pantalla; la voz dice «el
  cortafuegos del perímetro», «el router central» y «el portal».

---

### V17 · sp3m5 · Principal · «Por dónde se entra: 802.1X, VPN e IPSec»

> Propuesta del 2026-10-04; aprobada el 2026-10-05 con las opciones recomendadas (Lidia delegó las decisiones). La versión vigente de escenas y guion será
> `video/fronteras-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/fronteras-halden/out/script-notes.md`.
>
> Continúa V16 (sp3m4) una semana después, con una sola frase de puente: las zonas ya están dibujadas y ahora toca lo que
> llega a ellas desde fuera de la valla. Segunda aparición de BLIND ARCHITECT, con la voz que se decida en V16. Decisiones
> y riesgos, en `docs/reviews/2026-10-05-fichas-tanda3/decisiones.md` (apartado V17).
>
> **Revisada el 2026-10-05** (exactitud y canon, `revision-V16-V17.md`): la frase de puente dice que el puerto «aprobó»
> dividir su red; s04 enseña 802.1X como será desde el 1-12, nunca funcionando antes; el túnel entre la sede y la terminal
> queda como canon nuevo que «encaja» con el SIEM, sin deducir dónde está `srv-tc-app03`; la imagen de 802.1X pasa al
> control de la puerta del recinto (la garita queda para V16); el pasillo cubierto cruza la calle; «VLAN Oficinas» es una
> nota de la analista, no salida de consola; la razón del hotel es la red que solo deja web, nunca el NAT; el bloque es
> `t: 'video'`.

- **Carpeta:** `fronteras-halden` · perfil `principal-yt` (380–600 s renderizados; objetivo ~8:30, sin rellenar) ·
  objetivo **3.2** (cabecera de la lección, `src/data/secplus/sp3-part3.ts:4`, y su primera frase, `:21`) · adversario
  **BLIND ARCHITECT** (`src/data/secplus/sections.ts:81-88`), tres mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: la de V16 (`sapi/Microsoft Helena` con
  `"rate": -2` y `megafonia`; ver las decisiones de V16) · música `Go On Going - Stayloose.mp3`
  (`video/engine/music/LICENSES.md:13`) · en `video.json`, `"lesson": "sp3m5"` y `"adversary": "BLIND ARCHITECT"`.
- **Etiquetas** (`video.json` → `"tags"`): 802.1X, EAP, EAP-TLS, RADIUS, port security, VPN, site-to-site,
  remote access, IPSec, AH, ESP, tunnel mode, transport mode, TLS VPN, full tunnel, split tunnel, Security+.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos: `lease` («ding», la toma da IP sin preguntar),
  `reject` («block», Access-Reject), `box` («lock», ESP cierra la caja) e `ipsec-blocked` («error», el hotel corta IPSec).
- **Duración:** suma de `s` **476 s** (10 escenas); `wordBudget` = `s` × 2,7, unas 1.285 palabras. Con la misma cuenta
  que V16: **~570 s estimados** si el guion llena el presupuesto, y **unos 485–530 s renderizados (8:05–8:50)** con el
  ritmo de Lidia; los extremos conocidos (0,89 y 1,22) dan 424–581 s, dentro de 380–600 por los dos lados. No se rellena.
  Si el estimado pasa de 590 s, se recorta primero s06 (AH y ESP caben en 40 s) y después s04; si queda cerca de 424 s,
  se alargan s03 (el intercambio, paso a paso) y s09.
- **Inserción:** en `src/data/secplus/sp3-part3.ts`, lección sp3m5, entre el check del túnel completo («…every website
  visited from a corporate laptop is filtered and logged…», bloque `:205-214`) y la «Nota de examen: cada pista apunta a
  un control concreto» (`:215-220`), como bloque `t: 'video'` con su id de YouTube, su póster y su transcripción propios
  en `public/`, precedido de una línea, como V6: «Antes de la nota de examen,
  recórrelo en el puerto: quién se enchufa, cómo se unen dos sedes y cómo entra quien está fuera». Todo lo que enseña el
  vídeo va antes en la lección: 802.1X y EAP en `:69-120`, las VPN y los túneles en `:121-149`, IPSec y TLS en `:150-153`
  y la tabla en `:154-204`. La nota de examen lo remata, y además recoge lo que el vídeo deja fuera (WAF, UTM, NGFW,
  SD-WAN, SASE). Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:248`), con su línea
  `toBe('sp3m5')` en el test que ata cada vídeo a su lección (`:267-284`).
- **Enfoque («tres caminos hacia dentro»):** semana del 23 al 27-11. La semana anterior el puerto aprobó su plan de zonas
  (V16), que se ejecuta por fases desde el 1-12; las vallas ya están en el plano, y ahora la analista revisa lo que llega a ellas desde fuera: un cable en una
  toma, otra sede y una persona lejos. Tres escenas de trabajo, ningún incidente: una prueba suya en una toma libre, la
  revisión del túnel que ya une la sede con la terminal de contenedores y la configuración de la VPN de acceso remoto.
  BLIND ARCHITECT propone un atajo de diseño en cada camino. Frase de puente para quien no vio V16: «La semana pasada, el
  puerto aprobó dividir su red en zonas, cada una con su control.» (16 palabras). Nada de lo que se decide en V17 funciona
  antes del 1-12. El vídeo no habla de cómo se inicia sesión en la VPN (ni
  factores ni MFA) ni enseña el nombre de su servidor.

**Conceptos (5) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | 802.1X (port-based network access control): el puerto del switch, o la asociación wifi, se queda cerrado y solo deja pasar la autenticación hasta que el equipo demuestra quién es. Tres papeles: supplicant (el equipo que quiere entrar), authenticator (el switch, que transmite y obedece pero no decide) y authentication server (RADIUS, que decide). Con un sí, el puerto se abre y RADIUS puede asignarle la VLAN de su zona; con un no, sigue cerrado o cae a una VLAN de cuarentena, solo para arreglarse. Lo que viaja es EAP, un marco que lleva el método: EAP-TLS, con certificado en el equipo y en el servidor, es el más fuerte (`sp3-part3.ts:72`, `:78-104`) | El control de la puerta del recinto (la entrada, no una valla entre zonas, que es la garita de V16): el conductor enseña su acreditación; el vigilante no decide, llama a la oficina de acreditaciones, que mira la lista y contesta, y él solo abre o no. Con EAP-TLS, la oficina también enseña la suya | «Supplicant pide, authenticator transmite, RADIUS decide» · «802.1X con certificados en los dos lados: EAP-TLS» |
| 2 | Site-to-site frente a remote access: la site-to-site se monta una vez entre dos pasarelas y cifra sin que los equipos de cada lado instalen nada ni sepan que existe; la remote access la abre una persona desde su portátil, con un cliente (`:124`) | Un pasillo cubierto que cruza la calle (una calle que no es tuya, como Internet) entre dos edificios, y que usa cualquiera sin pensarlo, frente a una lancha que pides tú cada vez y que solo te lleva a ti | «Site-to-site: entre pasarelas; remote access: con cliente» |
| 3 | IPSec por dentro: trabaja en la capa de red y protege paquetes IP enteros. AH da integridad y autenticación del origen, pero no cifra; ESP añade la confidencialidad y es el que se usa. Modo transporte: cifra solo la carga y deja la cabecera original, de equipo a equipo; modo túnel: mete el paquete entero en uno nuevo, de pasarela a pasarela, que es el de una site-to-site (`:152`, tabla `:184-186`) | Un envío. AH es una bolsa transparente con precinto: sabes si la abrieron, pero todos ven qué lleva; ESP, una caja cerrada y precintada. En modo transporte, la carga va tapada y el camión enseña su matrícula; en modo túnel, el camión entero va dentro de un contenedor que solo dice de qué pasarela a qué pasarela | «AH: integridad sin cifrar; ESP añade confidencialidad» · «Modo túnel, entre pasarelas; transporte, entre equipos» |
| 4 | TLS para el acceso remoto: va por el 443 como cualquier web, así que cruza NAT, proxies y redes que cortan todo lo demás; IPSec necesita sus propios protocolos (ESP, e IKE por UDP 500 y 4500) y una red que solo deja salir web, y por un proxy, los bloquea (la razón es esa, no el NAT: ESP cruza un NAT encapsulado en UDP 4500). Por eso las VPN de acceso remoto suelen ir sobre TLS, y la del puerto también (la «VPN SSL» de CHG-2041, `src/data/secplus/sp1-part3.ts:74`) (`sp3-part3.ts:152`, quiz q5, `:295`) | El hotel con una sola puerta abierta, la de la web: TLS sale por ella; IPSec llama a otra, que está cerrada | «Red que solo deja pasar web: VPN sobre TLS» |
| 5 | Full tunnel frente a split tunnel: con el completo, todo el tráfico del portátil entra en el túnel y pasa por el filtrado web, el DLP y los registros del puerto, a cambio de más latencia y más ancho de banda en la sede; con el dividido, solo lo del puerto va por el túnel y el resto sale directo, sin inspección ni registro, y el portátil hace de puente entre una Internet sin vigilar y la red interna (`:124`, `:130-148`) | La aduana del puerto: con túnel completo, todo lo que entra y sale del portátil pasa por ella; con el dividido, solo lo del trabajo, y el portátil se queda con un pie a cada lado de la valla | «Full tunnel: todo el tráfico pasa por tu inspección» |

La imagen del concepto 2 es un pasillo, no un puente, a propósito: la lección dice que el portátil en túnel dividido «hace
de puente» (`:124`), y dos puentes con sentidos distintos en el mismo vídeo se confundirían.

**Escenas:** diez, en cinco capítulos (Por dónde se entra · El enchufe · Otra sede, la misma red · Desde fuera · Para el
examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Tres caminos hacia dentro» | I Por dónde se entra | 40 | El plano de zonas de V16, pequeño, con el sello «aprobado · 20-11» (frase de puente). Alrededor se encienden tres caminos, cada uno con su icono: una toma de pared, otra sede (la terminal de contenedores) y un portátil en un hotel. Título «Por dónde se entra» (hacia los 8–10 s, siempre antes de los 12) con «802.1X · VPN · IPSec» debajo, y la promesa en tres chips: «quién se enchufa · cómo se unen dos sedes · cómo entra quien está fuera». Vuelve la etiqueta «BLIND ARCHITECT · sección 3» | El puente con V16 en una frase y la promesa en los primeros 10 s · `plan, bridge, title, promise, paths, adversary` |
| s02-toma «Una toma en la sala de formación» | II El enchufe | 46 | «23-11 · lunes · 09:40 · sala de formación, planta de oficinas». Conectas `ptl-pruebas-02` a una toma libre de la pared; una salida de consola: «enlace: arriba» · «DHCP: 10.20.6.140 · 3 s»; aparte, como nota de la analista, «VLAN Oficinas» (el portátil ve su dirección, no su VLAN), y el rótulo «nadie ha preguntado quién es». Mensaje interceptado. Respuesta: la planta con salas de reuniones, visitas y tomas libres, «estar dentro del edificio no dice quién eres»; y el portátil, ya en la VLAN de Oficinas, la que el plan convierte en la zona interna a partir del 1-12 (el plan aún no está en marcha) | El problema que resuelve 802.1X: una toma que abre a cualquiera · `room, plug, lease, nobody, inside` · **intercept** |
| s03-8021x «Tres papeles en la puerta» | II | 56 | Tres carriles, como el diagrama de la lección (`sp3-part3.ts:78-104`): «equipo · supplicant», «switch de acceso · authenticator» y «RADIUS · authentication server». El puerto empieza «cerrado · solo pasa la autenticación (EAPOL)». Paso a paso, al compás de la voz y con lo anterior atenuado: el equipo pide entrar (`ask`), el switch le pasa la petición a RADIUS (`relay`) y RADIUS la comprueba contra el directorio (`check`), mientras el carril del switch marca «abre o cierra la toma»; la flecha de vuelta de RADIUS al switch, con «accept · reject», no entra hasta `decides`. La imagen: el control de la puerta del recinto, el conductor con su acreditación y el vigilante al teléfono con la oficina de acreditaciones. Pregunta para pensar, con dos botones: «el switch» y «RADIUS». Respuesta: RADIUS; el switch transmite y obedece. Nombre 802.1X, con «port-based network access control» debajo | El puerto se queda cerrado hasta demostrar quién eres; tres papeles, y decide el servidor · `lanes, closed, ask, relay, check, decides, gate, dot1x` · **think** |
| s04-eap «Sí, no o cuarentena» | II | 46 | Lo que viaja entre ellos: EAP, «el marco, no el método», con dos fichas: «EAP-TLS · certificado en el equipo y en el servidor · el más fuerte» y «PEAP · EAP-TTLS · credenciales dentro de un túnel TLS». Una etiqueta fija en toda la escena: «con 802.1X · así será desde el 1-12» (hoy no funciona). Dos finales: Access-Accept («puerto abierto · y la VLAN de su zona», con las zonas del plan de V16 dibujadas como plan) y Access-Reject («puerto cerrado · o VLAN de cuarentena, solo para que lo arreglen»). Un portátil que nadie ha dado de alta, en una toma con 802.1X: reject. La decisión, en una línea: «802.1X en los switches de acceso de la planta de oficinas · Infraestructura · desde el 1-12». Cierre del capítulo | EAP lleva el método, EAP-TLS pide certificados en los dos lados, y qué pasa con un sí o un no · `eap, methods, eaptls, accept, zone-vlan, reject, quarantine, wrap` |
| s05-sedes «Un pasillo y una lancha» | III Otra sede, la misma red | 50 | «25-11 · miércoles · revisión del túnel entre la sede y la terminal». Las dos sedes, la sede y la terminal de contenedores, unidas a través de Internet por un túnel entre sus dos pasarelas (la fila de la tabla de la lección, `sp3-part3.ts:184-186`); los equipos de cada lado: «no instalan nada · no saben que existe». La imagen: el pasillo cubierto que cruza la calle entre dos edificios. Al lado, un portátil con su cliente que abre su propio túnel: la lancha. Nombres SITE-TO-SITE VPN y REMOTE ACCESS VPN | Unir dos sedes se hace una vez, entre pasarelas; una persona lleva su cliente · `two-sites, gateways, transparent, corridor, client, launch, names` |
| s06-ah-esp «Precinto o caja cerrada» | III | 50 | La configuración del túnel, como en una consola: «protocolo: ESP · modo: túnel · extremos: pasarela de la sede, pasarela de la terminal» (sin nombres de equipo). IPSec, rotulado «capa de red · cualquier paquete IP». En el menú de protocolos, dos opciones: AH («integridad y origen · sin cifrar») y ESP («además, confidencialidad · el que se usa»). La imagen: una bolsa transparente con precinto (se nota si la abren; se ve qué lleva) y la misma carga en una caja cerrada y precintada | AH no cifra; ESP sí · `config, layer3, ah, seal, esp, box` |
| s07-modos «El camión dentro del contenedor» | III | 48 | Mensaje interceptado. Respuesta, dos esquemas: modo transporte, la carga cifrada y la cabecera original a la vista («de equipo a equipo»); modo túnel, el paquete entero, cabecera incluida, dentro de uno nuevo que solo dice «pasarela de la sede · pasarela de la terminal» («de pasarela a pasarela»). La imagen: la carga tapada en un camión con la matrícula a la vista, frente al camión entero dentro de un contenedor. Rótulo final: «el túnel se queda en modo túnel». Cierre del capítulo | Transporte, para dos equipos que hablan entre sí; túnel, para unir pasarelas · `transport, plates, tunnel, container, keep, wrap` · **intercept** |
| s08-hotel «Desde un hotel» | IV Desde fuera | 48 | Al empezar (`remote`), «Acceso remoto del puerto», sin nombre de servidor; «VPN sobre TLS · 443/tcp» se añade a ese rótulo en `tls`, después de la pregunta. Un portátil del puerto, de alguien de viaje, en la red de un hotel que solo deja salir web, y por un proxy. Pregunta para pensar, con dos botones: «IPSec» y «TLS». Respuesta: TLS, que sale por el 443 como cualquier página; IPSec, tachado, con lo que necesita en pequeño: «ESP · protocolo 50» e «IKE · UDP 500 y 4500», que una red que solo deja web corta (la voz da esa razón, nunca el NAT). Nombre TLS VPN | En una red que solo deja pasar web, la VPN de acceso remoto va sobre TLS · `remote, hotel, web-only, tls, ipsec-blocked, why` · **think** |
| s09-tunel «Un pie a cada lado» | IV | 56 | La VPN de acceso remoto, hoy: «túnel dividido». Mensaje interceptado. Los dos esquemas de la lección (`sp3-part3.ts:130-148`), uno cada vez: FULL TUNNEL, todo por el túnel y por la sede, «filtrado web · DLP · registros del SOC», con su precio, «más latencia · más ancho de banda en la sede»; SPLIT TUNNEL, solo lo del puerto por el túnel y el resto «directo · sin inspección · sin DLP · sin registro», con el portátil dibujado con un pie a cada lado de la valla: «hace de puente entre Internet sin vigilar y la red interna». La imagen: la aduana del puerto. La decisión: «portátiles del puerto: túnel completo · Sistemas». Al final, el sello: «aprobado · comité de cambios · 27-11 · desde el 1-12, con las fases del plan de zonas». Cierre del capítulo | Túnel completo: todo pasa por tu inspección; el dividido gana rendimiento y deja un puente sin vigilar · `today-split, full, inspect, price, split, bridge, decision, approved, wrap` · **intercept** |
| s10-recap «Tres reglas» | V Para el examen | 36 | Tres tarjetas de reglas, una cada vez, con su icono (puerta del recinto, contenedor, aduana); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección» (sp3m5, 8 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 3.2), una por escena de s03 a s09; ninguna en s01, s02 ni el cierre:
  - «Supplicant pide, authenticator transmite, RADIUS decide» (s03) (55)
  - «802.1X con certificados en los dos lados: EAP-TLS» (s04) (49)
  - «Site-to-site: entre pasarelas; remote access: con cliente» (s05) (57)
  - «AH: integridad sin cifrar; ESP añade confidencialidad» (s06) (53)
  - «Modo túnel, entre pasarelas; transporte, entre equipos» (s07) (54)
  - «Red que solo deja pasar web: VPN sobre TLS» (s08) (42)
  - «Full tunnel: todo el tráfico pasa por tu inspección» (s09) (51)
- **Preguntas para pensar** (`holdMs` 4500):
  - «¿Quién decide: el switch o el servidor RADIUS?» (s03) (46). Llega con los tres carriles ya dibujados. Respuesta:
    RADIUS. El switch es el authenticator: le pasa la petición al servidor y abre o cierra el puerto según le digan,
    pero no decide nada (`sp3-part3.ts:72`, `:104`; es la trampa de la q2, `:250`).
  - «La red del hotel solo deja web. ¿IPSec o TLS?» (s08) (45). Respuesta: TLS, porque va por el 443 como cualquier página
    y cruza el proxy y el NAT del hotel; IPSec necesita sus propios protocolos, que esa red corta (`:152`, `:295`).
- **Mensajes interceptados** (BLIND ARCHITECT, `holdMs` ~3800; uno por capítulo en II, III y IV, ninguno en el V):
  - s02: «¿Cerrar tomas? Quien llega al enchufe ya es de casa. Menos es más.» (66). El error que corrige la narradora:
    fiarse de quien está dentro del edificio. Hay salas de reuniones, visitas y tomas libres, y una toma no sabe quién se
    enchufa; con 802.1X se queda cerrada hasta que RADIUS dice quién es (`sp3-part3.ts:72`; el check de la sala de
    reuniones, `:109`).
  - s07: «Entre las dos sedes, modo transporte: menos cabeceras. Menos es más.» (68). El error: elegir el modo por lo que
    pesa la cabecera. El modo transporte deja la cabecera original y sirve entre dos equipos que hablan entre sí; entre
    dos pasarelas que protegen todo lo que tienen detrás, el modo túnel mete el paquete entero, con sus direcciones
    internas, en uno nuevo de pasarela a pasarela (`:152`, tabla `:184-186`).
  - s09: «Túnel dividido para todos: va más rápido. Menos es más.» (55). El error: medirlo solo por el rendimiento. Va más
    rápido porque lo que sale directo no pasa por el filtrado, el DLP ni los registros del puerto, y el portátil hace de
    puente entre esa Internet sin vigilar y la red interna (`:124`, `:140-148`; quiz q3, `:256-265`).
- **Cierre:** tres reglas y una sola tarea.
  1. Una toma no se abre hasta que alguien decide quién eres: el switch transmite y RADIUS decide.
  2. Dos sedes se unen una vez, entre pasarelas, con ESP y en modo túnel; una persona, con su cliente, y por TLS si la red
     solo deja web.
  3. Si todo tiene que pasar por tu inspección, túnel completo; el dividido deja el portátil con un pie a cada lado.

  Tarea: las 8 preguntas de la lección sp3m5 (las q2, q3, q5 y q7 tocan lo que cuenta el vídeo; ningún laboratorio de sp3
  practica 802.1X ni las VPN).
- **Se queda fuera** (sigue en la lección):
  - Los tipos de cortafuegos, WAF, UTM, NGFW y el filtrado de capa 4 frente a capa 7 (`sp3-part3.ts:21`, tabla `:24-53`,
    check del WAF `:54-68`; quiz q1, q6 y q8). Dan para su propio vídeo (ver decisiones).
  - SD-WAN y SASE (`:152`, tabla `:193-202`; quiz q4).
  - PEAP y EAP-TTLS, EAPOL, ESP como protocolo 50 e IKE por UDP 500 y 4500: solo en pantalla.
  - El check del visitante en la sala de reuniones el día de una licitación (`:106-120`): el vídeo usa una prueba de la
    analista, no repite el caso.
- **Laboratorios:** ninguno de sp3 toca 802.1X ni las VPN (spl3a zonas, spl3b protección de datos, spl3c orden de
  recuperación; `src/data/secplus/labs-sp3.ts`), así que no hay solución que destripar, y la tarea final son las
  preguntas. Dos precauciones fuera de la sección:
  - spl1c clasifica «Encrypt all bulk traffic inside a site-to-site VPN tunnel» como cifrado simétrico
    (`src/data/secplus/labs.ts:197-200`): el vídeo no dice con qué tipo de clave cifra ESP.
  - spl2a tiene un contratista de mantenimiento de grúas con credenciales de la VPN (`src/data/secplus/labs-sp2.ts:100`):
    quien se conecta desde el hotel es «alguien del puerto de viaje», nunca de mantenimiento ni de un proveedor.

**Canon nuevo que fija V17** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-11-23 (lunes), 09:40: la prueba de la toma.** La analista conecta `ptl-pruebas-02` (el portátil de pruebas del
  SIEM y del simulacro de V5b, `video/siem/src/data/s04-enrich.ts:77`, `video/ir-halden-pruebas/src/data/s03-simulacro.ts:11`)
  a una toma libre de la **sala de formación de la planta de oficinas** (lugar nuevo) y recibe en 3 s una dirección de
  la VLAN Oficinas, `10.20.6.140` (deducido: la subred de `a.soto`, 10.20.6.52, `video/siem/src/data/s03-normalize.ts:54-60`;
  la `.140` no la usa ningún archivo), sin que nadie le pregunte quién es. Es una prueba suya, no un incidente: nadie más
  se enchufa.
- **Las tomas de la planta de oficinas no pedían 802.1X.** El vídeo no dice dónde está el NAC que V1 enseña (el portátil
  de contratista que acaba en una VLAN de cuarentena, `video/capas-halden/src/scenes/S10Data.tsx:268-281`) ni lo
  contradice: solo que esta toma no preguntaba.
- **2026-11-25 (miércoles): revisión del túnel que ya une la sede con la terminal de contenedores.** Site-to-site entre sus
  dos pasarelas, IPSec con ESP en modo túnel, como la fila de la lección (`sp3-part3.ts:184-186`); se queda como está.
  **Ya existía (sin fecha de creación)**; encaja con el SIEM, que enseña la sede y la terminal dentro de la misma red
  interna (`10.20.0.0/16`, `video/siem/src/data/s07-tuning.ts:40`), y con la q7 de la lección, que no tiene fecha
  (`sp3-part3.ts:316`). Sin nombres de pasarela. Para el registro: la VLAN de Producción, la de `srv-tc-app03`, está en
  la sede (V16); la terminal de contenedores es otra sede, unida por este túnel; qué equipos hay físicamente en la
  terminal no consta. Las «nueve terminales pequeñas» con circuitos dedicados de la q4 (`sp3-part3.ts:271`) son otras.
- **La VPN de acceso remoto del puerto va sobre TLS, por el 443** (la «VPN SSL» de CHG-2041, `sp1-part3.ts:74`), y **hasta
  el plan era de túnel dividido** (nuevo). Nada dice que se escapara nada por él.
- **2026-11-27 (viernes): el comité de cambios aprueba** 802.1X en los switches de acceso de la planta de oficinas
  (Infraestructura) y el túnel completo para los portátiles del puerto (Sistemas), los dos **desde el 2026-12-01**, con
  las fases del plan de zonas de V16. Ninguno toca cómo se inicia sesión en la VPN.
- **BLIND ARCHITECT, segunda aparición**, con el registro y la firma de V16 («Menos es más.»).
- **Comprobado contra la cronología:** 23-11 lunes, 25-11 miércoles, 27-11 viernes y 1-12 martes (Node). Ninguna fecha
  choca con las del registro, V5, V5b, V6, V10 ni V16 (16-11 y 20-11). No hay personas nuevas: «alguien del puerto de
  viaje» no tiene nombre ni área.

**No se toca:**
- **Cómo se entra en la VPN:** ni sus factores (contraseña y pregunta secreta, el check sin fecha de
  `src/data/secplus/sp4-part4.ts:452`), ni MFA, ni el 30-11 (V10). Tampoco el nombre de su servidor
  (`vpn.puerto-halden.example`, `video/siem/src/data/s08-triage.ts:13`): no sale, para no ahondar en el choque de dominios
  públicos (registro §5, punto 2), como hizo V6 con el IdP. La fila «Inicios de sesión fallidos en la VPN» del SIEM sigue
  siendo ruido de fondo.
- El NAC de V1 y su portátil de contratista; ningún contratista, técnico de mantenimiento ni proveedor en ninguna
  escena (dosier de RED MARROW, `sections.ts:68`; final de sp5, `:125`).
- Ningún certificado concreto del puerto ni el estado de su PKI: EAP-TLS sale como concepto. Es el terreno de NULL CIPHER
  (el certificado raíz autofirmado de su dosier, `sections.ts:49`) y de V11–V12. BLIND ARCHITECT no habla de cifrado: su
  mensaje de s07 va del modo, no de AH ni ESP.
- El caso `IR-2026-0147`: el túnel de la sede a la terminal no se relaciona con la 01:52 ni con los 38 GB (cuya salida
  solo explica, como deducción para el registro, el plano de V16); el vídeo no dice por qué ni desde cuándo están unidas
  las dos redes.
- **Ninguna pantalla enseña 802.1X ni el túnel completo funcionando antes del 1-12**: s04 lleva la etiqueta «así será
  desde el 1-12», y la prueba del 23-11 es la única toma real.
- El dosier de sp3 (`sections.ts:87`) y la conexión de la OT (como en V16).
- La noche del 21-10 y el portal (V10): no salen.
- Ningún hecho después del 27-11; el 1-12 solo sale en el sello de s09.

**Comprobación de límites** (perfil `principal-yt`; recuento con Node, `[...texto].length`):
- Duración: suma 476 s; render esperado 485–530 s, extremos 424–581 s: dentro de 380–600.
- Capítulos: 5 (máximo 5). Escenas: 10.
- Conceptos clave: 5 (4–6), cada uno con como mucho dos tarjetas.
- Tarjetas de examen: 7 (5–8), de 42 a 57 caracteres (máximo 58), una por escena como mucho y ninguna en s10.
- Preguntas para pensar: 2 (exactamente 2), de 46 y 45 caracteres (máximo 48), `holdMs` 4500.
- Mensajes interceptados: 3 (2–4), uno por capítulo (II, III y IV) y ninguno en la escena final; de 66, 68 y 55
  caracteres (máximo 70); `holdMs` ~3800 (2500–4500).
- Sin flechas, marcas de verificación, viñetas ni emoji en tarjetas, preguntas ni mensajes (comprobado con un patrón de
  Unicode).
- El título entra antes de los 12 s (s01: la frase de puente tiene 16 palabras, unos 6 s).
- Recontado tras la revisión del 2026-10-05 (las tarjetas, preguntas y mensajes de V17 no cambian).
- Ningún identificador en voz: `ptl-pruebas-02` y `10.20.6.140` solo en pantalla («un portátil de pruebas», «una
  dirección de la red de oficinas»); 802.1X, 443 y UDP no son identificadores para el validador.

---


**Tanda 4** (abierta el 2026-10-08; 6 cápsulas, 4 de Security+ y 2 de GCTI: las filas 18 a 20 del ranking). Fichas completas
abajo, de V18 a V23. Las decisiones de cada una y lo que une a las seis, aprobado el 2026-10-08 (Lidia delegó):
`docs/reviews/2026-10-08-fichas-tanda4/decisiones.md`. Pasaron una revisión de exactitud y canon por campaña
(`revision-secplus.md`, `revision-gcti.md`) y la comprobación de límites con Node.

| Nº | Lección | Formato | Carpeta | Se graba con |
|---|---|---|---|---|
| V18 | sp4m5 · triaje de vulnerabilidades: el contexto manda sobre el número | Cápsula | `cvss-halden` | V19 |
| V19 | sp2m4 · SQL injection y XSS: cuando un texto se vuelve orden | Cápsula | `inyeccion-halden` | V18 |
| V20 | sp1m3 · Zero Trust: quién decide, quién comunica y quién aplica | Cápsula | `zero-trust-halden` | V21 |
| V21 | sp4m2 · WPA3-Enterprise: de una clave para todos a una identidad para cada uno | Cápsula | `wifi-halden` | V20 |
| V22 | s2m2 · Courses of Action: ¿cortas o miras? | Cápsula | `coa-precios` | V23 |
| V23 | s4m5 · atribución: ¿quién fue? Los tres niveles y las pistas falsas | Cápsula | `atribucion-cuadro` | V22 |



### V18 · sp4m5 · Cápsula · «Triaje de vulnerabilidades: el contexto manda sobre el número»

> Propuesta del 2026-10-08, lista para pegar tal cual en el plan de vídeos (§5, tras V17). Se graba con V19 (sp2m4): dos
> cápsulas de Security+ en la misma sesión, SILENT PAGER y RED MARROW, que no se parecen en la voz. La versión vigente de
> escenas y guion será `video/cvss-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/cvss-halden/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V18-V19.md` (apartado V18).
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`.

- **Carpeta:** `cvss-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  **4.3** (lo confirma la cabecera de la lección, `sp/sp4-part3.ts:5`) · adversario **SILENT PAGER** (sección sp4,
  `sp/sections.ts:101-106`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: la de siempre,
  `"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }` (V1, V5, V5b y V6) · música
  `Go On Going - Stayloose.mp3` · `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con
  `intercept.holdMs` 3800.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "SILENT PAGER"`, `"lesson": "sp4m5"` y
  `"tags"`: CVSS, CVE, priorización de vulnerabilidades, vulnerability management, gestión de vulnerabilidades,
  compensating controls, exception, rescan, false positive, Security+. Título de YouTube: «Triaje de vulnerabilidades:
  por qué el 9,8 no siempre va primero | CompTIA Security+ en español».
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cuatro momentos: `tie` («ding», las dos
  filas empatan), `no-patch` («block», «parchear» se tacha), `record` («lock», el registro de la excepción con su
  caducidad) y `closed` («check», el sello «cerrado · con prueba»).
- **Léxico nuevo** (lo confirma Lidia al grabar): `CVSS` («ce ve ese ese»), `CVE` («ce ve e»), `exploit`, `rescan`,
  `false positive`. Los números de CVE, los nombres de equipo y las versiones no se dicen nunca: van en pantalla.
- **Lo que se lee no se deletrea:** la voz dice «el primer servidor», «el segundo», «el grabador de las cámaras», «el
  servicio de mensajería», «el nombre del fallo» y «la nota». Van solo en pantalla los CVE, los equipos, los vectores
  CVSS, las versiones (`3.1.4`, `3.1.7`) y el banner. Ninguna excepción. «Nueve coma ocho» y «ocho coma uno»
  sí se dicen: son la nota, no un identificador.
- **Duración:** suma de `s` **210 s** (6 escenas; `wordBudget` a 2,7 palabras/s: 54, 113, 113, 119, 108 y 59, unas 566).
  Es la estructura de V12 (dos mensajes y una pregunta), que con 210 s estimó unos 260 s y renderizó unos 235–245 s
  (≈ 4:00): dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma) dan 187–256 s. La suma predice mal el
  renderizado, así que el primer borrador se mide por los dos lados: si el estimado pasa de 255 s, se recorta en este
  orden: primero, en s05, la frase que descarta el reinicio (se queda en la consola); después, en s04, la del seguro (queda
  tachada en pantalla, pero el mensaje ya la nombra). Si se acerca a 190 s, se alarga s03, que lee las cuatro preguntas
  una a una. No se rellena.
- **Inserción:** en `sp/sp4-part3.ts`, lección sp4m5, entre el callout de ejemplo «En la Autoridad Portuaria de Halden»
  (`:163-168`) y el párrafo de cierre «Con esto cierras el ciclo…» (`:169-172`), que salta a sp4m6, como bloque
  `{ t: 'video', title: 'Triaje de vulnerabilidades: el contexto manda sobre el número', youtube: '<id>', poster: 'videos/cvss-halden-poster.png', transcript: 'videos/cvss-halden-transcript.txt' }`,
  precedido de una línea: «Antes de cerrar el ciclo, hazlo con un informe nuevo: qué va primero, qué se hace con lo que
  no tiene parche y cuándo un hallazgo está cerrado de verdad». Todo lo que enseña el vídeo va antes en la lección: la
  nota CVSS frente al contexto (`:44-48`, el informe de `:53-80` y el check de `:85-96`), las respuestas (`:97-137`, la
  nota de examen `:141-142` y el check de `:145-158`) y la validación (`:160-161`). Se fija en la suite `lesson videos` de
  `src/data/content.test.ts` (`:267-296`) con su línea `toBe('sp4m5')`.
- **Enfoque («tres filas rojas, un solo parche»):** jueves 1-10, informe del escaneo mensual de esa noche (el que corre cada
  día 1, `credentialed`, como el de la lección). La cola trae tres filas rojas y esta semana cabe un solo parche. Dos son
  el mismo fallo en dos servidores, con la misma nota, y la tercera es de un equipo que no tiene parche. El vídeo hace el
  triaje entero en el orden en que se trabaja: pone el contexto al lado de la nota y decide, aísla y apunta una excepción
  con dueño y fecha, y comprueba el lunes siguiente que lo parcheado está cerrado de verdad. SILENT PAGER propone un atajo
  en cada uno de los dos primeros pasos. **No cuenta el escaneo de septiembre de la lección** (ni el portal, ni sus cifras):
  es un informe nuevo, con otros equipos, y la lección sigue siendo la del 1-9. No hace falta frase de puente: el vídeo no
  continúa ningún otro. En el orden del curso, V18 es el **segundo** vídeo de SILENT PAGER, tras V21 (sp4m2), y el primero de
  vulnerabilidades; se presenta desde cero, sin «otra vez».

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La nota CVSS mide severidad, no riesgo. El CVE es el nombre público del fallo; el CVSS, su nota de gravedad de 0 a 10, calculada sin saber nada de tu red (la nota base). Dos servidores con el mismo CVE y la misma nota pueden no tener la misma prisa: la prioridad la ponen la exposición (¿se llega?), el exploit, lo que hay delante y lo que se para si cae (`sp/sp4-part3.ts:44-48`, `:78-80`, nota `:141`, q3 `:206-219`, q4 `:221-234`) | El casco de un barco. El agujero es la nota: cuánto daño haría en abstracto. El mar es el contexto: el mismo agujero, del mismo tamaño, en un barco en dique seco puede esperar a la próxima reparación programada, y en alta mar, con temporal, no. El casco vuelve en los conceptos 2 y 3 | «CVSS mide severidad; el riesgo lo pone el contexto» · «Prioridad: exposición, exploit, controles e impacto» |
| 2 | «No se puede parchear» no es «no se hace nada». Se reduce la exposición (segmentation) y se compensa (compensating controls y vigilancia), y el riesgo que queda lo acepta alguien del negocio con una exception con dueño, justificación, controles, fecha de caducidad y revisión. Un seguro transfiere impacto financiero; no hace menos explotable el fallo (`:99-100`, tabla `:102-137`, nota `:142`, check `:145-158`, q5, q6, q8) | El mismo casco, que no se puede soldar porque el astillero ya no existe: mamparos (aislar) y bombas de achique (controles y vigilancia) mientras dure; el seguro paga parte de la reparación del barco, pero el agujero sigue ahí; y el acta del armador, firmada y con fecha de revisión (el armador es quien manda en el negocio, no el mecánico que lo encontró) | «Sin parche: aislar, compensar y excepción con caducidad» |
| 3 | Un hallazgo se cierra cuando se revalida (rescan, verification o audit), no cuando alguien dice que lo arregló. Si tras el parche sigue saliendo, antes de discutir se comprueba qué versión corre de verdad: puede faltar un reinicio o el escáner puede estar leyendo un dato viejo (`:160-161`). Hoy es lo segundo, y lo que se documenta es un false positive (q1 `:176-189`, q7 `:266-279`) | El taller dice «soldado»; tú botas el barco y miras la sentina, no el parte. Hoy el escáner leía el letrero del casco, no el casco | «Se cierra al revalidar: rescan, verification o audit» |

**Escenas:** seis, en tres capítulos (El número y el contexto · Sin parche y sin prueba · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Una cola, un solo parche» | I El número y el contexto | 20 | La cola del SOC, «01-10 · jueves · 09:00 · informe de escaneo mensual · credentialed», con tres filas rojas a media luz, cada una con su equipo y su nota: `srv-msg01` 9.8, `srv-msg02` 9.8 y `cam-nvr-02` 8.1, y un contador «esta semana cabe: 1 parche». La primera frase habla del informe entero («El informe del mes trae tres filas rojas, y esta semana solo cabe un parche»); al acabarla, título «Qué se arregla primero» (hacia los 7 s, siempre antes de los 12) y la promesa en tres chips: «el número y el contexto · lo que no tiene parche · cerrar con prueba». Después las tres filas se encienden juntas y el resto se atenúa | La promesa en los primeros 10 s: tres filas, un parche; al acabar, saber qué va primero, qué hacer cuando no hay parche y cuándo está cerrado · `report, rows, title, promise` |
| s02-contexto «El mismo fallo, dos servidores» | I | 42 | Se amplían las dos primeras filas: `srv-msg01` y `srv-msg02`, las dos «CVE-2026-40218 · ejecución remota de código en el servicio de mensajería · CVSS v3.1 9.8 CRITICAL · AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H». Dónde mirar, por pasos y con el resto atenuado: la columna CVE (la misma en las dos: «el nombre del fallo»), la nota (la misma: «gravedad en abstracto · de 0 a 10 · nota base») y, por último, lo que la nota no sabe y la ficha de cada equipo sí: «escucha en: la red interna» (`srv-msg01`) y «escucha en: solo este equipo» (`srv-msg02`). La imagen: dos barcos con el mismo agujero rotulado «9.8», uno en dique seco (`srv-msg02`) y otro en alta mar con temporal (`srv-msg01`). Nombres CVE y CVSS. La tarjeta, con las dos fichas ya quietas | El CVE nombra el fallo; el CVSS lo puntúa en abstracto; el mismo fallo no pesa lo mismo en dos servidores · `rows, cve, score, listens, hull, names` |
| s03-orden «¿Y ahora, cuál?» | I | 42 | Las dos filas empatadas, «9.8 · 9.8», con el chip «esta semana cabe: 1». La narradora presenta a SILENT PAGER con el anuncio del jefe de sp4 («cuenta con que tu SOC duerma», `sp/sections.ts:104`) y llega el mensaje interceptado. Respuesta: una moneda no mira nada de esto; cuatro preguntas, una por vez y aplicadas a las dos filas. «¿Se llega?» (`srv-msg01`: «sí · desde cualquier puesto de la red interna»; `srv-msg02`: «solo desde el propio equipo»); «¿Hay exploit?» (las dos: «público desde hace 9 días», porque es del fallo y no del servidor); «¿Hay algo delante?» (las dos: «nada»); «¿Qué se para si cae?» (las dos: «el intercambio de mensajes entre las aplicaciones del puerto»). Tres respuestas iguales y una distinta: decide la que distingue. Resultado en la fila de `srv-msg01`: «P1 · parche hoy · ventana de emergencia (24 h)», y en la de `srv-msg02`, «P3 · ciclo mensual». Nota: «Sistemas · parche en `srv-msg01` · hoy · 18:00». El barco de alta mar sube a primera fila | La nota empata; el contexto desempata. Se decide por exposición, exploit, controles e impacto, no tirando una moneda · `tie, coin, reach, exploit, front, impact, p1, p3` · **intercept** |
| s04-sinparche «Lo que no tiene parche» | II Sin parche y sin prueba | 44 | La tercera fila, ampliada: `cam-nvr-02` · «grabador de las cámaras del recinto» · «CVE-2026-38105 · CVSS v3.1 8.1 (AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H) · firmware sin soporte · el fabricante no publica parche». Cuatro opciones en fila que se tachan o se encienden una a una: «parchear» (tachada: no existe parche, `no-patch`), «seguro · insurance» (tachada tras el mensaje), «aislar · segmentation y compensar · compensating controls» y «excepción». Mensaje interceptado. Respuesta: junto al sello «seguro · insurance · transfiere el coste · el fallo sigue igual de explotable». Después, mamparos y bombas de achique sobre el casco (aislar y vigilar), y el registro de la excepción rellenándose campo a campo: «Qué: grabador de las cámaras · firmware sin soporte» · «Por qué: el fabricante no publica parche» · «Dueño: director de operaciones» (con la nota pequeña «quien manda en el negocio, no quien lo encontró») · «Controles: aislado · acceso solo desde un equipo autorizado · alertas reforzadas» · «Caduca: 01-04-2027» · «Revisión: cada 90 días» (`record`). La tarjeta, con el registro quieto | Sin parche se aísla y se compensa, y lo que queda lo firma el negocio con caducidad; un seguro no cierra el fallo · `unpatchable, options, no-patch, insurance, isolate, record, owner, expiry` · **intercept** |
| s05-despues «Después del parche» | II | 40 | «Lunes 5-10 · 08:30 · rescan». La fila de `srv-msg01` sigue en la lista: «CVE-2026-40218 · detectada de nuevo», y al lado «Sistemas · parche instalado el 1-10 · 18:00». Pregunta para pensar, con la fila quieta (el método y la versión detectada todavía no se ven) y dos botones: «volver a parchear» y «comprobar la versión». Respuesta: comprobar. Con ella aparece el método de la fila, «comprobación remota del servicio, sin sesión · versión que anuncia: `msgq/3.1.4`», con la frase de la voz «aunque el escaneo lleve credenciales, esta comprobación lee lo que el servicio anuncia por la red», y la consola de `srv-msg01`: `msgq --version` da `3.1.7`; paquete instalado `3.1.7`; servicio activo «desde 01-10 18:12» (descarta que falte un reinicio); y el banner que el servicio anuncia, `msgq/3.1.4`, ampliado: «texto de la configuración · nadie lo cambió». Rótulo: «el escáner leía el letrero, no el servicio». Veredicto: FALSE POSITIVE, «documentado», y «Sistemas corrige el texto · 5-10». Nuevo rescan: limpio, y el sello «cerrado · con prueba» (`closed`). La tarjeta, con el sello ya quieto | Un hallazgo se cierra con una comprobación, no con un parte; antes de dar por malo el parche se mira qué corre de verdad; si no existe, se documenta como false positive · `rescan, still, question, version, running, banner, false-positive, fix, closed` · **think** |
| s06-recap «Tres reglas» | III Para el examen | 22 | Tres tarjetas de reglas, cada una con su viñeta en miniatura (el casco con el agujero y el mar · el casco con mamparos y el acta · la sentina); tarjeta final Alertópolis: «Ahora te toca: el laboratorio de triaje» (Vulnerability Triage, spl4c); la voz dice «en el laboratorio lo aplicas con otros ocho hallazgos» | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 4.3), una por escena de s02 a s05, ninguna en la última y cada una con su cue antes de
  la última frase de la escena (`examTiming: sentence-end`):
  - «CVSS mide severidad; el riesgo lo pone el contexto» (s02) (50)
  - «Prioridad: exposición, exploit, controles e impacto» (s03) (51)
  - «Sin parche: aislar, compensar y excepción con caducidad» (s04) (55)
  - «Se cierra al revalidar: rescan, verification o audit» (s05) (52)
- **Pregunta para pensar:** «Parcheado y sigue saliendo. ¿Qué haces primero?» (s05) (47), `holdMs` 4500, con la fila de
  `srv-msg01` quieta y sin ningún rótulo que la conteste. Respuesta: comprobar la versión que corre. Sin ese paso no se
  sabe si falta un reinicio, si el escáner lee un dato viejo o si el parche no se aplicó; volver a parchear sin mirar
  repite el trabajo y no demuestra nada. Aquí la comprobación enseña lo segundo. **No es la pregunta de la lección**
  (`:85`, 9.8 frente a 7.5) ni la q7 (`:266-279`, «¿qué haces antes de cerrar por correo?»): trabaja la mitad que esas
  dos no cubren, qué hacer cuando el rescan contradice al parche. El título de la escena («Después del parche») no da la
  respuesta.
- **Mensajes interceptados** (SILENT PAGER, `holdMs` 3800, uno por capítulo en I y II; ninguno en el cierre):
  - s03: «Mismo 9.8, misma prisa. Que decida una moneda.» (46). El error concreto que corrige la narradora: que dos
    hallazgos con la misma nota tengan la misma prioridad. Una moneda no mira si se llega, si hay exploit, si hay algo
    delante ni qué se para; con esas cuatro preguntas, el que se alcanza va primero (nota `:141`, q3). Con la ironía en el
    marco: la que propone dejarlo al azar es justo quien, según el anuncio del jefe de sp4, «cuenta con que tu SOC duerma» (`sp/sections.ts:104`); no hay otra cita de ella.
  - s04: «¿Sin parche? Contrata un seguro y a otra cosa.» (46). El error: tomar el seguro por una respuesta a la
    vulnerabilidad. Cubre parte del coste de un incidente; el fallo sigue igual de explotable, y «a otra cosa» es justo lo que
    no es una excepción: la excepción lleva dueño, controles y fecha, y se vuelve a mirar (q8 `:281-294`, nota `:142`).
    Sin coletilla: ni «De nada.» (V5 s08, `video/ir-halden/narration.json`) ni «Duerme tranquila» (V5b) ni «Qué elegante.» (V21), para que la
    suya no se vuelva firma sin haberlo decidido.

  Los dos mantienen su voz de V1, V5, V5b y V6 (tutea, frases cortas, ironía, atajos que le convienen; ninguno de sus diez mensajes llama «analista» a la jugadora, que es el tic de HOLLOW LANTERN en GCTI) y no
  contradicen sus diez mensajes publicados (registro §4). Ninguno marca el género de quien habla: la voz de Pablo la hace «ella» como en
  los demás, y la narradora dice «la atacante» si la nombra (registro §5, notas de V5b y V6).
- **Cierre:** tres reglas y una sola tarea.
  1. La nota CVSS dice lo grave que es el fallo; el contexto, lo urgente que es en tu servidor. Dos hallazgos con la misma
     nota no tienen por qué ir juntos.
  2. Sin parche no se hace nada «a lo bruto»: se aísla, se compensa y el negocio firma una excepción con dueño y caducidad.
     Un seguro no cierra el fallo.
  3. Hasta que no lo compruebas, no está cerrado: rescan o verificación, no un correo. Si sigue saliendo, primero mira qué
     corre de verdad.

  Tarea: el laboratorio Vulnerability Triage (spl4c), que practica justo esta decisión con otros ocho hallazgos
  (`sp/labs-sp4.ts:35-45`). Las preguntas de la lección (8) tocan el vídeo casi todas (q1, q3, q4, q5, q6, q7 y q8), pero
  el laboratorio es la práctica que falta.
- **Se queda fuera** (sigue en la lección):
  - El false negative y por qué es el error peligroso: `:27`, check `:29-43`, q2. El false positive sí sale, en la práctica
    de s05; lo que no sale es su asimetría con el negativo.
  - La classification de la vulnerabilidad, el exposure factor y la risk tolerance como conceptos con nombre: `:47`. En
    pantalla salen las preguntas que los resumen, no sus nombres.
  - La tabla completa de respuestas (`:102-137`), el SLA de la política y la audit como forma de validación (solo en la
    tarjeta de s05).
  - El reporting al owner técnico y a la dirección, y el mean time to remediate: `:161`.
  - El ejemplo de septiembre con sus cifras (`:163-168`) y el informe del 1-9 con los hallazgos #0147 y #0203
    (`:53-80`): ni se citan ni se comparan.
- **Laboratorios:** el único relacionado es spl4c (`sp/labs-sp4.ts:35-45`, datos `:175-229`), de tipo `select`: ocho
  hallazgos, cuatro huecos. Al ya ejercitar la misma decisión (penalización L del ranking), el vídeo aporta el porqué
  (la nota frente al contexto, con el mismo CVE en dos equipos) y dos demos que el laboratorio no tiene: el registro de
  la excepción rellenándose y la comprobación de la versión tras un rescan que contradice al parche. Tres precauciones:
  - **Ninguno de los tres hallazgos del vídeo es una de las ocho opciones**: el portal de reservas con RCE, el
    concentrador de VPN con el bypass de autenticación, el controlador de dominio con escalada local, el servidor FTP con
    credenciales por defecto, la VM de laboratorio 9.8, el servidor de credenciales con control compensatorio, el TLS 1.0
    informativo y el servidor de nóminas con un falso positivo. Un servicio de mensajería (dos veces) y un grabador de
    cámaras no están.
  - **No se monta un juego de elegir cuatro de ocho.** Hay tres filas y un solo hueco; la decisión se enseña, no se
    juega.
  - **El falso positivo de s05 no es el del laboratorio** (el servidor de nóminas, ya investigado y confirmado): aquí se
    llega a él comprobando la versión, y es del propio hallazgo que se cerraba. Nada de nóminas ni de «ya investigado».

**Canon nuevo que fija V18** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Jueves 2026-10-01, 09:00: informe del escaneo mensual** (`credentialed`, el que corre cada día 1). Queda el día antes
  de la mesa de V5b (viernes 2-10, 09:30) y no toca nada del registro. Tres filas rojas, esta semana cabe un parche:
  - `srv-msg01` y `srv-msg02` (servicio de mensajería entre aplicaciones, nombres nuevos): `CVE-2026-40218`, ejecución
    remota de código, CVSS v3.1 9.8 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`), exploit público desde hace 9 días. En
    `srv-msg01` el servicio escucha en la red interna; en `srv-msg02`, solo en el propio equipo. Las dos con el mismo
    impacto, «el intercambio de mensajes entre las aplicaciones del puerto». Los CVE son inventados.
  - `cam-nvr-02` (grabador de las cámaras del recinto, nombre nuevo): `CVE-2026-38105`, CVSS v3.1 8.1
    (`AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`), firmware sin soporte, sin parche del fabricante. Sin proveedor con nombre.
- **Decisión de triaje (1-10):** `srv-msg01` es P1 (parche en la ventana de emergencia de 24 h) y Sistemas lo instala a las
  18:00; `srv-msg02` es P3 (ciclo mensual, sin fecha).
- **La excepción del grabador (1-10):** dueño, el director de operaciones (un cargo sin nombre, el de la lección,
  `sp/sp4-part3.ts:167`); controles, aislado, acceso solo desde un equipo autorizado y alertas reforzadas; caduca el
  1-04-2027 (jueves) y se revisa cada 90 días, como la exclusión EXC-01 del SIEM (`video/siem/src/data/s07-tuning.ts:53-58`).
  No se contrata ningún seguro: el seguro solo aparece tachado.
- **Lunes 2026-10-05, 08:30: el rescan** da `srv-msg01` otra vez, por el banner `msgq/3.1.4`. Verificación en
  el equipo: versión `3.1.7`, paquete `3.1.7`, servicio activo desde el 1-10 a las 18:12. El banner es un texto de la
  configuración que nadie había actualizado, y esa fila sale de una comprobación remota del servicio, sin sesión, aunque el escaneo
  sea `credentialed`: **false positive documentado**. Sistemas corrige el texto el 5-10 y el rescan
  lo da por cerrado. No es culpa de nadie.
- **SILENT PAGER**, con su registro de V1–V6: «Mismo 9.8, misma prisa. Que decida una moneda.» y «¿Sin parche?
  Contrata un seguro y a otra cosa.», sin fecha.
- **Comprobado contra la cronología (Node):** 1-10 jueves, 2-10 viernes, 5-10 lunes y 1-04-2027 jueves. Nada choca con la
  mesa del 2-10 (V5b), la copia de contactos del 5-10 (otra área, otro asunto) ni los plazos de V5 (18-09 a 31-10): el
  vídeo no usa ninguno de esos días para nada de ellos.

**No se toca:**
- **El portal y todo lo suyo:** `hpa-portal-web-01`, el FINDING #0147, `CVE-2026-31887`, el informe del 1-9 y el callout de
  septiembre de la lección (640, 180, 22, 6 y 3 hallazgos; el rescan de 5 de 6). El número 0147 no sale (el caso
  `IR-2026-0147` es otra cosa: registro §5, «Mismo número, otra cosa»). La lección se contradice a sí misma sobre el WAF
  del portal (`sp/sp4-part3.ts:57` «sin WAF delante» y `:65` «regla de virtual patching en el WAF»), y V10 («Filtro,
  ninguno») y V16 dan por hecho que no había nada delante: el vídeo no entra. El laboratorio de la lección (`lab-sandbox-07`,
  `CVE-2026-30114`) tampoco.
- **El caso `IR-2026-0147`** y todo lo suyo (`svc_tosreport`, `ADM-WS-*`, `srv-tc-app03`, los 38 GB). Nada relaciona los
  tres hallazgos con él.
- **El dosier de SILENT PAGER** (`sp/sections.ts:106`): ni el ASN ni «GH es una sola operación» ni los logs sin
  centralizar. Solo da consejos, no ataca nada, y no tiene IP, dominio ni equipo.
- **La OT y los proveedores:** ni PLC, esclusas ni grúas (V16 no dibuja la OT y el dosier de BLIND ARCHITECT los
  protege), ni imágenes médicas (q5), ni la megafonía de sp5, ni ningún contratista, técnico de mantenimiento o
  proveedor con nombre. El fabricante del grabador es «el fabricante».
- **El proveedor de identidad, la VPN y la MFA del 30-11**, el plan de zonas de V16 y V17: ningún hallazgo los toca. El
  aislamiento del grabador se dice «aislado», sin VLAN, zona ni equipo de salto.
- **El ruido del SIEM:** el escáner del informe es «el escaneo mensual», sin nombre de equipo. `vulnscan01`, la regla R-087 y
  la exclusión EXC-02 (`video/siem/src/data/s06-fatigue.ts:24`, `s07-tuning.ts:53-69`) son otra cosa.
- **Las mejoras de V5** («excepciones que caducan · Sistemas · 18-09», `video/ir-halden/src/data/s09-plan.ts:26-31`): la
  excepción del vídeo caduca, pero el vídeo no cita ni da por hecha esa mejora.
- Ninguna IP ni dominio en pantalla. No se culpa a nadie: ni a Sistemas por el texto del banner ni al fabricante.

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`):
- 6 escenas en 3 capítulos (máximo 3). Suma de `s`: 210 s; renderizado previsto 235–245 s (extremos 187–256), dentro de
  190–260.
- 3 conceptos (2–3), cada uno con como mucho dos tarjetas.
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en s06; de 50, 51, 55 y 52 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), 47 caracteres (máximo 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; de 46 y 46 caracteres (máximo
  70); `holdMs` 3800 (2500–4500); `video.json` lleva `"adversary": "SILENT PAGER"`.
- `wordBudget` por escena (`s` × 2,7): s01 54 · s02 113 · s03 113 · s04 119 · s05 108 · s06 59 (total 566).
- Título antes de los 12 s: la primera frase de s01 tiene 15 palabras («El informe del mes trae tres filas rojas, y esta
  semana solo cabe un parche»), unos 6 s a 2,7 palabras/s; con una frase de situar delante («Jueves, nueve de la mañana»)
  el título entra hacia los 8 s. Si cae después de los 12 s, se quita la frase de situar.
- Sin identificadores en la voz: CVE, equipos, versiones y banner solo en pantalla.

**Notas para el guion** (revisión de exactitud y canon del 2026-10-08, `revision-secplus.md`):
- **«Credentialed» frente al banner.** La lección enseña el falso positivo por banner como propio del escaneo sin credenciales
  (`sp/sp4-part3.ts:27`). El vídeo lo cuenta en un informe `credentialed` y por eso lo dice: la fila de s05 lleva «comprobación
  remota del servicio, sin sesión» y la voz, «aunque el escaneo lleve credenciales, esta comprobación lee lo que el servicio
  anuncia por la red». La contradicción ya está en la propia lección (`:53` rotula el informe del 1-9 como `credentialed` y `:167`
  atribuye sus 180 falsos positivos a «un escaneo sin credenciales»): va como cambio propuesto en las decisiones.
- **s01.** El gancho dice «tres filas rojas, un solo parche», pero la tercera no tiene parche: la capacidad de la semana compite
  solo entre las dos primeras. s04 lo aclara; si el revisor de naturalidad lo oye como engaño, la frase pasa a «tres filas
  rojas, y esta semana cabe un parche».
- **s04 (la escena más densa).** Si hay que recortar, el registro de la excepción: cuatro campos en voz (qué, dueño, controles,
  caducidad) y seis en pantalla; los mamparos y las bombas de achique no se tocan.
- **Capítulo II («Sin parche y sin prueba»).** Pasa la regla del título por poco, porque «sin prueba» empuja hacia «comprobar». Si
  suena a pista, «Lo que no se puede parchear».
- **Imagen del casco.** En la voz, ni «ancla» ni «a bordo»: son de V12.
- **Identificadores inventados.** `CVE-2026-40218` y `CVE-2026-38105` van rotulados «datos ficticios» y no se contrastan con CVE reales.
- **Términos de examen en pantalla.** «Segmentation», «compensating controls» e «insurance» salen escritos en inglés en los rótulos
  de s04; la voz dice «aislar», «compensar» y «seguro».

### V19 · sp2m4 · Cápsula · «SQL injection y XSS: cuando un texto se vuelve orden»

> Propuesta del 2026-10-08, lista para pegar tal cual en el plan de vídeos (§5, tras V18). Se graba con V18 (sp4m5): dos
> cápsulas de Security+ en la misma sesión, RED MARROW (voz de teléfono) y SILENT PAGER (voz de máquina). La versión
> vigente de escenas y guion será `video/inyeccion-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/inyeccion-halden/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V18-V19.md` (apartado V19).
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`.

- **Carpeta:** `inyeccion-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  **2.3** (lo confirma la cabecera de la lección, `sp/sp2-part2.ts:247`) · adversario **RED MARROW** (sección sp2,
  `sp/sections.ts:63-68`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: la de V10,
  `"adversaryVoice": { "voice": "sapi/Microsoft Laura", "rate": 0, "fx": "telefono" }` (`video/logs-halden/narration.json:11-15`);
  la voz no fija el género, decisión de Lidia del 2026-10-04 · música `Go On Going - Stayloose.mp3` ·
  `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "RED MARROW"`, `"lesson": "sp2m4"` y
  `"tags"`: SQL injection, SQLi, XSS, cross-site scripting, reflected XSS, stored XSS, parameterized queries, output
  encoding, input validation, vulnerabilidades web, Security+. Título de YouTube: «SQL injection y XSS: cuando un texto se
  vuelve orden | CompTIA Security+ en español».
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos: `bypass` («error», la sesión se abre sin contraseña),
  `blocked` («block», la misma entrada ya no entra), `cookie` («alarm», la cookie sale del navegador) y `vitrina` («lock»,
  el aviso queda dentro de la vitrina).
- **Léxico nuevo** (lo confirma Lidia al grabar): `SQL` («ese cu ele»), `SQLi` («ese cu ele i»), `XSS` («equis ese ese»),
  `cookie` («cuqui»), `script`, `stored` y `reflected` (se dicen en inglés, como `account lockout` en V10).
- **Lo que se lee no se deletrea:** la carga (`' OR 1=1 --`) y el script van solo en pantalla; la voz dice «una comilla,
  una condición que siempre se cumple y dos guiones» y «una etiqueta de script». Las direcciones, los parámetros y las
  consultas no se leen. Ninguna excepción: el texto de la carga es la pista central, pero la pista es lo que hace, no cómo
  se escribe.
- **Duración:** suma de `s` **210 s** (6 escenas; `wordBudget` a 2,7 palabras/s: 54, 113, 108, 140, 92 y 59, unas 566).
  Misma estructura que V10 y V12 (dos mensajes y una pregunta); con 210 s, V12 estimó unos 260 s y renderizó unos 235–245
  (≈ 4:00): dentro de 190–260. Los extremos conocidos dan 187–256 s. El primer borrador se mide por los dos lados: si el
  estimado pasa de 255 s, se recorta en este orden: primero, en s04, la segunda y la tercera persona que abren el listado
  (quedan en la pantalla); después, en s05, la frase de los complementos (validar la entrada y la política de contenido, que ya
  van en pantalla; la línea del examen sobre input validation **no** se recorta). Si se acerca a 190 s, se alarga s02, la lectura de la consulta. No se rellena. s04 es la escena más
  cargada (dos demos, una pregunta y una tarjeta): si el título de s01 entra después de los 12 s, se recorta s01 y no
  s04.
- **Inserción:** en `sp/sp2-part2.ts`, lección sp2m4, entre el check del XSS almacenado en el portal de tickets
  (`:324-332`) y la «Nota de examen: dos reflejos automáticos» (`:333-338`), como bloque
  `{ t: 'video', title: 'SQL injection y XSS: cuando un texto se vuelve orden', youtube: '<id>', poster: 'videos/inyeccion-halden-poster.png', transcript: 'videos/inyeccion-halden-transcript.txt' }`,
  precedido de una línea: «Antes de la nota de examen, míralo en una web de pruebas: dónde se cuela un texto y dónde se
  frena». Todo lo que enseña el vídeo va antes en la lección: la SQL injection (`:292-295`), su consulta y su corrección
  (`:296-318`), el XSS reflejado y el almacenado con su defensa (`:320-322`) y el check (`:324-332`). La nota de examen lo
  remata con los dos reflejos. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:267-296`) con su línea
  `toBe('sp2m4')`.
- **Enfoque («tres cajas de texto antes de publicar»):** jueves 5-11, 10:00. El equipo de desarrollo enseña a la analista la
  copia de pruebas del portal de citas de camiones (el que la lección sp4m4 ya tiene en desarrollo, `sp/sp4-part2.ts:413`;
  nunca salió en pantalla) antes de publicarlo. Datos ficticios, ningún atacante, ningún incidente: una revisión. Tres cajas
  donde la gente escribe y tres sorpresas: el login (SQL injection), el buscador de citas (XSS reflejado) y las
  observaciones para el personal de la puerta (XSS almacenado). RED MARROW da dos consejos de amigo que son mentira. **No es
  el portal de reservas** (`hpa-portal-web-01`): ese es el de V10 y V11. La fecha cae entre V11 (3-11) y V12 (9 al 12-11) y
  no toca nada. No hace falta frase de puente: el vídeo no continúa ningún otro. Quien sigue el curso ve V19 (sp2m4) antes
  que V10 (sp2m7), donde RED MARROW sale por primera vez: se presenta con una frase, solo «que vive de engañar» (la de V10 sigue con «y sí, cumple las normas», que aquí no vale), y nunca con «otra
  vez».

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | SQL injection. La web arma la consulta pegando el texto de la persona dentro de la frase; si ese texto trae sintaxis SQL, deja de ser un dato y pasa a ser parte de la orden. El caso de examen es saltarse el login (también leer o modificar tablas). Se corrige con parameterized queries: la consulta viaja con marcadores y el texto, aparte, como dato. Refuerzos: input validation con allow list y least privilege en la cuenta de la base (`sp/sp2-part2.ts:292-318`, q2 `:395-408`) | Un formulario del puerto. La consulta vulnerable es una frase con un hueco al que se pega tu texto: si lo que pegas cambia la frase, ya no rellenas una casilla, redactas la pregunta. La consulta parametrizada es el formulario impreso de antemano, con su casilla: lo que escribes se queda en la casilla y se lee siempre como un nombre | «SQL injection: el input se pega dentro de la consulta» · «SQLi se corrige con parameterized queries» |
| 2 | Cross-site scripting. Es la misma lógica, pero lo inyectado es JavaScript y lo ejecuta el navegador de otra persona, no el servidor. Reflected: el servidor devuelve el texto en la respuesta y la víctima tiene que pulsar un enlace preparado, por eso suele ir con phishing. Stored: el script queda guardado en el servidor y se ejecuta para todo el que abra la página, sin engañar a nadie. Con ello se roban cookies de sesión (`:320-321`, check `:324-332`, q3 `:410-418`) | El panel de avisos de la puerta de camiones. El buscador es el cartel que te repite lo que le has preguntado (reflected); las observaciones son el tablón donde lo que alguien clava lo lee todo el que pasa (stored). El navegador obedece lo que pone el aviso | «Reflected: viaja en el enlace. Stored: queda guardado» |
| 3 | Es la misma causa, y la defensa va donde el dato se encuentra con el código: parameterized queries en la consulta, output encoding en la página (el servidor convierte los caracteres especiales en texto inofensivo antes de mostrarlos), con input validation y la política de contenido (CSP) como complementos. **En el examen, si entre las opciones aparece input validation, esa es la respuesta** (nota `:337`). Cifrar la base de datos, un cortafuegos de red o una contraseña más larga no impiden que un texto se interprete como código (`:321`, nota de examen `:337`, q2) | La casilla del formulario (concepto 1) y, para la página, una vitrina: el aviso se lee, pero no se obedece. Los dos juntos: el dato en su sitio | «XSS: la defensa principal es output encoding» |

**Escenas:** seis, en tres capítulos (Cuando el texto manda · Lo que devuelve la página · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Tres cajas de texto» | I Cuando el texto manda | 20 | «05-11 · jueves · 10:00 · revisión antes de publicar» y, bajo ella, el rótulo «Citas de camiones · entorno de pruebas · datos ficticios». La copia aparece como tres pantallas pequeñas a media luz, con la caja de cada una resaltada: el login (usuario y contraseña), el buscador de citas (matrícula) y las observaciones para el personal de la puerta. Las dos primeras frases hablan del encargo entero («El equipo de desarrollo te enseña la nueva web de citas para camiones. Hoy pruebas las tres cajas donde la gente escribe»); al acabarlas, título «Cuando un texto se vuelve orden» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «el login · la búsqueda · las observaciones». Después, las tres cajas se encienden juntas y la voz añade «las herramientas ayudan, pero nada sustituye a probar la web» | La promesa en los primeros 10 s: tres cajas de una web sin publicar; al acabar, ver cómo un texto se convierte en orden y dónde se frena · `date, app, boxes, title, promise` |
| s02-sqli «Una comilla en el login» | I | 42 | La pantalla de acceso de la copia. Primero, un intento normal, con un usuario de prueba y una contraseña equivocada: «usuario o contraseña incorrectos». Después, lo que hay detrás, con la consulta de la lección (`:301`): `SELECT * FROM users WHERE name = '<input>' AND pass = '<input>'`, con el texto de la persona en cian y el programa en blanco. Dónde mirar, por pasos y con el resto atenuado: el hueco del nombre; lo que se escribe, `' OR 1=1 --`, cuya comilla cierra el nombre antes de tiempo (lo cian pasa a blanco: ya es parte de la orden); `OR 1=1`, una condición que siempre se cumple; y `--`, que apaga el resto, la contraseña incluida (se tacha en gris). La consulta resultante (`:306-307`): «devuelve todas las filas». La web abre sesión «sin contraseña» (`bypass`). La imagen: el formulario del puerto con un hueco al que se pega el texto de la persona; si lo que se pega cambia la frase, redactas la pregunta. Nombre SQL INJECTION. La tarjeta, con la consulta ya quieta | El texto de la persona se pega dentro de la consulta y deja de ser un dato · `login, fail, query, hole, quote, always-true, comment, result, bypass, form, name` |
| s03-casilla «Cada dato en su casilla» | I | 40 | «¿Cómo se arregla?» La narradora presenta a RED MARROW y llega el mensaje interceptado. Respuesta: «cifrar la base de datos» (el cifrado en reposo, el del disco) protege lo que hay en el disco si se lo llevan (rótulo «disco»), pero no cambia la consulta: la web abre la base con sus propios permisos y es ella quien lanza la consulta trucada (rótulo «la lanza la propia aplicación»). Lo que arregla es separar la orden del dato: la consulta sale con marcadores, `WHERE name = ? AND pass = ?` (`:312-313`), y el texto viaja aparte como dato. Se repite la misma entrada: ahora se compara tal cual con un nombre y no hay nadie con ese nombre, «usuario o contraseña incorrectos» (`blocked`). La imagen: el formulario impreso de antemano, con su casilla. Nombre PARAMETERIZED QUERIES; debajo, pequeño y en gris, los complementos de la lección (`:316-317`): «validar la entrada (allow list)» y «cuenta de la base con los permisos justos». La tarjeta, con la entrada ya repetida | Separar la orden del dato lo arregla; cifrar la base no toca la causa · `fix, db-encrypt, not-this, marks, data, replay, blocked, form-box, names` · **intercept** |
| s04-vuelve «Un texto que vuelve» | II Lo que devuelve la página | 52 | «Segunda caja: el buscador de citas». La dirección de la copia, sin dominio, con `buscar?matricula=` y detrás `<script>enviar(document.cookie)</script>`; la página de respuesta con «Resultados para:» y, en el código de la página, el mismo texto tal cual, sin tocar. Pregunta para pensar, con la página quieta y dos botones: «servidor» y «navegador». Respuesta: el navegador. El servidor solo devolvió el texto dentro de la página; el que lo ejecuta es el navegador de quien pulsó el enlace. Un dibujo de ese navegador, con una cookie que sale hacia «sitio externo» (`cookie`). Nombre CROSS-SITE SCRIPTING; y REFLECTED: «viaja en el enlace · alguien tiene que pulsarlo · suele ir con phishing». «Tercera caja: las observaciones.» El mismo script se guarda en la cita; el listado del día del personal de la puerta: lo abre una persona y su navegador lo ejecuta, la abre otra y otra. Nombre STORED: «queda guardado en el servidor · salta para todo el que abra la página». La imagen: el panel de avisos, con el cartel que repite lo que le preguntas y el tablón donde se clava lo que otro lee. La tarjeta, con los dos nombres ya quietos | El script lo ejecuta el navegador de otra persona. Reflected viaja en el enlace y hace falta un clic; stored se queda guardado y salta para todos · `search, link, echo, question, browser, cookie, xss, reflected, notes, saved, opens, stored, board` · **think** |
| s05-vitrina «Dentro de una vitrina» | II | 34 | «¿Y esto cómo se arregla?» La narradora vuelve a RED MARROW y llega el segundo mensaje interceptado. Respuesta: el navegador solo hace lo que la página le dice, y la página la escribe el servidor, con tu texto dentro. La misma página, ahora con el texto codificado: el `<script>` aparece como texto visible en pantalla y no se ejecuta (`vitrina`). Nombre OUTPUT ENCODING. La imagen: el aviso dentro de una vitrina, que se lee pero no se obedece. Debajo, pequeño y en gris, los complementos (`:321`): «validar la entrada · política de contenido (CSP)», y una línea: «en el examen, si entre las opciones ves input validation, esa es la respuesta» (nota `:337`). Una línea de acción: «consultas parametrizadas y codificación de salida en el portal de citas · Desarrollo · 13-11». Cierre del capítulo: la casilla y la vitrina juntas, «el dato en su sitio». La tarjeta, con el cierre ya quieto | La defensa del XSS es el output encoding, en el servidor; la misma raíz que la SQL injection · `fix, browser-obeys, server-writes, encoded, vitrina, output-enc, extras, exam-line, action, same-root` · **intercept** |
| s06-recap «Tres reglas» | III Para el examen | 22 | Tres tarjetas de reglas, cada una con su icono (la casilla · el enlace y el tablón · la vitrina); tarjeta final Alertópolis: «Tu turno: termina la lección y sus preguntas» (44) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 2.3), una por escena de s02 a s05, ninguna en la última y cada una con su cue antes de
  la última frase de la escena (`examTiming: sentence-end`):
  - «SQL injection: el input se pega dentro de la consulta» (s02) (53)
  - «SQLi se corrige con parameterized queries» (s03) (41)
  - «Reflected: viaja en el enlace. Stored: queda guardado» (s04) (53)
  - «XSS: la defensa principal es output encoding» (s05) (44)
- **Pregunta para pensar:** «¿Dónde corre el script: servidor o navegador?» (s04) (45), `holdMs` 4500. Llega con la
  dirección y el eco ya a la vista y sin rótulo que la conteste (los nombres XSS y REFLECTED salen con la respuesta).
  Respuesta: el navegador. El servidor solo devolvió el texto dentro de la página; es el navegador de quien abrió el
  enlace el que lo ejecuta, y por eso se llevan la cookie de esa persona. Es lo que distingue el XSS de la SQL injection,
  donde quien interpreta el texto es la base de datos. El título de la escena («Un texto que vuelve») no da la
  respuesta.
- **Mensajes interceptados** (RED MARROW, `holdMs` 3800, uno por capítulo en I y II; ninguno en el cierre):
  - s03: «Cifra la base de datos y no se llevan nada. Confía en mí.» (57). El error concreto que corrige la narradora:
    tomar el cifrado de la base de datos por la defensa. Protege lo que hay en el disco si se lo llevan; la web abre la
    base con sus propios permisos y es ella quien lanza la consulta trucada, así que el login sigue roto y la aplicación
    ve los datos descifrados. Lo arregla separar la orden del dato (nota de examen `:337`; es el distractor «full-disk
    encryption» de q2, `:395-408`). Sin «cifrar no sirve»: cifrar el disco sirve para otra cosa.
  - s05: «Si corre en el navegador, el fallo no es tuyo. Confía en mí.» (60). El error: culpar al navegador. Hace lo que la
    página le dice, y la página la escribe el servidor, con el texto de otro dentro; el fallo es cómo se devuelve ese
    texto, y la defensa se pone en el servidor (`:320-321`). La ironía va en el marco («qué amable»), no en el dato.

  Los dos mantienen su voz de V10 (consejos de amigo que son mentira, frases cortas, «Confía en mí») y no contradicen sus
  dos mensajes publicados. Se descartan a propósito las dos mentiras de V10 (contraseña que cumple las normas; borrar el
  texto de la URL), para que no suenen a un guion repetido. Ninguno marca el género de quien habla.
- **Cierre:** tres reglas y una sola tarea.
  1. Un texto que acaba dentro de la consulta es SQL injection: el texto debe viajar aparte, como dato, con parameterized
     queries.
  2. Un script que corre en el navegador de otra persona es XSS: reflected, si viaja en el enlace; stored, si se queda
     guardado.
  3. Se arregla donde el dato se encuentra con el código: parameterized queries en la consulta y output encoding en la
     página. Cifrar la base de datos no lo arregla, y en el examen, si entre las opciones aparece input validation, esa es.

  Tarea: terminar la lección y sus preguntas. El vídeo va a mitad de sp2m4, antes de la nota de examen, del sistema
  operativo y el hardware y del zero-day (`:333-377`), y cinco de las siete preguntas (la q1 del buffer overflow, la q4 del
  TOC/TOU, la q5 del fin de soporte, la q6 del zero-day y la q7 de la actualización maliciosa) tratan de lo que el vídeo
  deja fuera; las que tocan lo que cuenta son la q2 y la q3.
- **Se queda fuera** (sigue en la lección):
  - Memory injection, buffer overflow, race condition (TOC/TOU) y malicious update: `sp/sp2-part2.ts:266-274`, check
    `:276-290`; quiz q1, q4 y q7.
  - Sistema operativo y hardware (firmware, legacy y end-of-life) y la tabla de causas y correcciones: `:339-358`; quiz q5.
  - Zero-day y sus mitigaciones: `:360-377`; quiz q6.
  - Command injection y las demás inyecciones: solo como nombre en la nota de examen (`:337`).
  - Las cookies seguras y la validación en el servidor (`sp/sp4-part1.ts:378`, `:486`), el WAF como control compensatorio
    mientras se arregla el código (`sp/sp3-part3.ts:54-68`, `:231-240`) y el análisis de código y las pruebas de
    seguridad de la aplicación (`sp/sp4-part2.ts:455`): dan para otros vídeos. La CSP solo sale como complemento en pantalla.
- **Laboratorios:** ninguno de sp2 toca SQL injection ni XSS (spl2a clasifica actores, spl2b vectores de ingeniería
  social y spl2c elige mitigaciones tras un movimiento lateral, `sp/labs-sp2.ts:7-41`), así que no hay solución que
  destripar y la tarea final son las preguntas. Dos precauciones fuera de la sección:
  - spl2b clasifica técnicas de ingeniería social: el vídeo dice que el XSS reflejado «suele ir con phishing», que es la
    frase de la lección (`:320`), y no clasifica ningún mensaje.
  - Las preguntas q2 (el portal de seguimiento de buques) y q3 (el foro de servicios portuarios) y el check del portal de
    tickets (`:324-332`) tienen su escenario: el vídeo usa otro (el portal de citas) y no reproduce ninguno.

**Canon nuevo que fija V19** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Jueves 2026-11-05, 10:00: revisión de seguridad previa a la publicación del portal de citas de camiones.** El portal
  ya existía en la lección sp4m4, en desarrollo y con análisis de código en su pipeline (`sp/sp4-part2.ts:413`); V19 lo
  pone por primera vez en pantalla, **en una copia de pruebas con datos ficticios, sin fecha de publicación y sin decir
  dónde vivirá en la red**. El vídeo no habla del análisis de código ni de su pipeline. Queda entre V11 (martes 3-11) y V12
  (lunes 9 al jueves 12-11).
- **Tres fallos en el código de esa copia** (los tres, del portal de citas y de nadie más): la consulta del login se arma
  pegando el texto, el buscador de citas devuelve la matrícula tal cual (XSS reflejado) y las observaciones se guardan y
  se muestran sin codificar (XSS almacenado). Nada se ha explotado fuera de la revisión; ninguna cookie real.
- **Mejora con responsable y fecha: «consultas parametrizadas y codificación de salida en el portal de citas · Desarrollo ·
  13-11»** (viernes). «Desarrollo» es un área nueva en pantalla; en la lección es «el desarrollo del portal de citas de
  camiones» (`sp/sp4-part2.ts:413`). Ni el área ni la mejora se desarrollan.
- **El personal de la puerta** (sin nombres) abre cada día el listado de citas del portal.
- **RED MARROW, segunda aparición** (primera en el orden del curso): «Cifra la base de datos y no se llevan nada. Confía en
  mí.» y «Si corre en el navegador, el fallo no es tuyo. Confía en mí.», sin fecha. Sigue sin IP, dominio, equipo ni
  género.
- **Comprobado contra la cronología (Node):** 3-11 martes, 5-11 jueves, 9-11 lunes, 12-11 jueves y 13-11 viernes. Nada
  choca con V10 (20 al 21-10), V11 (3-11), V12 (9 al 12-11), V16 (16 y 20-11) ni V17 (23 al 27-11).

**No se toca:**
- **El portal de reservas** (`hpa-portal-web-01`, `reservas.haldenport.example`) y todo lo que V10 y V11 dicen de él: el
  login de las navieras, sus contraseñas, la noche del 21-10, el FINDING #0147. Ninguna SQL injection ni XSS se prueba, se
  insinúa ni se compara con él. V10 dijo en voz que el traversal «no es una inyección»; V19 no lo retoma ni dice «como la
  del portal».
- **Qué pudo leer el traversal del 21-10:** ningún vídeo lo dice, y V19 no pone ningún ejemplo que lo sugiera (nada de
  contraseñas de navieras ni de ficheros del sistema).
- **El caso `IR-2026-0147`**, `svc_tosreport`, SILENT PAGER y todo lo de septiembre.
- **El dosier de RED MARROW** (`sp/sections.ts:68`): los kits de phishing contra los operadores de grúas, el proveedor de
  mantenimiento y «GH compra acceso a través de terceros». Las víctimas del vídeo son el personal de la puerta y quien
  pulsa un enlace de prueba: nunca operadores de grúas ni un proveedor. Nada insinúa que RED MARROW lance los fallos, los
  encuentre, los venda o trabaje con otros: solo da consejos.
- **Ningún atacante con nombre, IP, dominio o equipo:** el script de las cajas es de prueba. Ninguna IP ni dominio en
  pantalla (la dirección de la copia va sin dominio). Nada en `203.0.113.0/24`, `192.0.2.157` ni `198.51.100.0/24`.
- **WAF:** el vídeo no dice que un cortafuegos «no sirve» contra esto. Dice que cifrar la base no arregla la causa. Un
  WAF frena estos ataques mientras se corrige el código (`sp/sp3-part3.ts:66`, `:240`); de él, ni palabra, para no
  contradecir sp3m5.
- **Cuentas reales:** el usuario de prueba y las cuentas de la copia son ficticios y no se parecen a `r.haugen`, `a.berg`,
  `j.solheim`, `m.lund` ni `k.nyborg`. La contraseña de prueba no es `Halden2026!`.
- **El check del portal de tickets, q2, q3 y el check del buffer overflow** (otros escenarios): no se reproducen ni se
  contradicen.
- **La imagen de la «nota en la ventanilla»** de V10 (el traversal), los restaurantes de la amplificación DNS y las
  puertas del spraying: no se reutilizan, para no confundir la inyección con el traversal.
- No se culpa a nadie: ni a Desarrollo por los tres fallos (son lo que una revisión previa está para encontrar) ni a quien
  escribió la consulta.

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`):
- 6 escenas en 3 capítulos (máximo 3). Suma de `s`: 210 s; renderizado previsto 235–245 s (extremos 187–256), dentro de
  190–260.
- 3 conceptos (2–3), cada uno con como mucho dos tarjetas (2, 1 y 1).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en s06; de 53, 41, 53 y 44 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), 45 caracteres (máximo 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; de 57 y 60 caracteres (máximo
  70); `holdMs` 3800 (2500–4500); `video.json` lleva `"adversary": "RED MARROW"`.
- `wordBudget` por escena (`s` × 2,7): s01 54 · s02 113 · s03 108 · s04 140 · s05 92 · s06 59 (total 566).
- Título antes de los 12 s: el encargo se dice en dos frases («El equipo de desarrollo te enseña la nueva web de citas para
  camiones. Hoy pruebas las tres cajas donde la gente escribe», 13 y 9 palabras, unos 8 s a 2,7 palabras/s) y el título
  entra tras la segunda, hacia los 9 s. Dicho en una sola frase de 25 palabras, entraría pasados los 12 s.
- Sin identificadores en la voz: la carga, el script, las direcciones y las consultas solo en pantalla.

**Notas para el guion** (revisión de exactitud y canon del 2026-10-08, `revision-secplus.md`):
- **Cues y efectos.** Cada `sfx` tiene su cue en la tabla de escenas: `bypass` (s02), `blocked` (s03), `cookie` (s04) y `vitrina`
  (s05). `sfxMapErrors` rechaza un efecto sin cue en el guion.
- **Input validation.** No es solo complemento: la nota de examen (`sp/sp2-part2.ts:337`) dice que, ante una pregunta de la
  familia injection, si entre las opciones aparece input validation (o su versión específica), esa es la respuesta. s05 lo dice
  en pantalla y la regla 3 del cierre, en voz.
- **Cookie y HttpOnly.** El script lee `document.cookie`; la lección enseña que `HttpOnly` lo impide (`sp/sp4-part1.ts:378`, q7
  `:483-496`). La voz dice «pueden llevarse la cookie de sesión», en condicional, nunca que el robo es inevitable ni que la
  cookie «siempre» sale.
- **«Cifrado en reposo».** En la respuesta a RED MARROW de s03 la voz dice «el cifrado en reposo» o «el del disco»: con cifrado a
  nivel de columna o de aplicación el resultado sería distinto.
- **SAST del pipeline.** La lección sp4m4 (`sp/sp4-part2.ts:413`) dice que el portal de citas lo incorpora. V19 se ve antes
  que sp4m4: s01 lleva la frase «las herramientas ayudan, pero nada sustituye a probar la web» y no habla del pipeline.
- **«Desarrollo».** Es una actividad de la lección que el vídeo convierte en área con responsable y fecha. Admisible (el registro
  ya admite áreas por función), pero el registro debe separar tres portales: el de reservas (`hpa-portal-web-01`), el de
  declaración de carga (`sp/sp4-part1.ts:384`) y el de citas de camiones (V19). En voz, «la web de citas», nunca «el portal» a secas.
- **«Suele ir con phishing» junto a RED MARROW.** Es la frase de la lección (`:320`), pero cerca de RED MARROW podría leerse como
  «RED MARROW lanza el enlace». En el guion no cae justo después del mensaje de s05 (va en s04, antes) y no se relaciona con él.
- **El personal de la puerta.** No se dice qué sistema de la puerta (`srv-accesos01`, `srv-bascula01`) lee el listado.
- **Presentación de RED MARROW.** Solo «que vive de engañar»; «y sí, cumple las normas» es del mensaje de V10.

### V20 · sp1m3 · Cápsula · «Zero Trust: quién decide, quién comunica y quién aplica»

> Propuesta del 2026-10-08 (tanda 4), con las opciones recomendadas ya elegidas; falta que Lidia diga qué cambia. La versión
> vigente de escenas y guion será `video/zero-trust-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/zero-trust-halden/out/script-notes.md`. Las decisiones, con lo descartado y los riesgos, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V20-V21.md` (apartado V20).
>
> **Orden del curso.** sp1m3 va antes que sp1m6 y sp1m7, así que quien sigue el curso ve V20 antes que V11 y V12: es lo
> primero de Halden que ve en sp1 y la primera aparición de NULL CIPHER *en su orden*, aunque V11 la estrene en la
> cronología. Por eso V20 no remite a ningún otro vídeo, no nombra el caso de septiembre y presenta el puerto y a NULL CIPHER
> desde cero, con la fórmula de V11.
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`, `v1/` = `video/capas-halden/`.

- **Carpeta:** `zero-trust-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  **1.2** (cabecera de la lección, `sp/sp1-part2.ts:4`) · adversario **NULL CIPHER** (sección sp1, `sp/sections.ts:43-50`),
  dos mensajes interceptados, con la voz con que se publicó V11 (`sapi/Microsoft Helena`, `rate` 0 y `cifrado`; la misma que
  V12: una sola voz por adversario, para siempre) · voz `recording/lidia` con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }`
  · música `Go On Going - Stayloose.mp3` · en `video.json`, `"lesson": "sp1m3"` y `"adversary": "NULL CIPHER"`.
- **Etiquetas** (`video.json`, clave `"tags"`): Zero Trust, never trust always verify, control plane, data plane, policy engine,
  policy administrator, policy enforcement point, PEP, PDP, adaptive identity, threat scope reduction, NIST SP 800-207,
  Security+.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos: `order` («lock», el encargado pasa la orden al mozo),
  `grant` («check», petición 1 concedida), `step-up` («ding», el engine pide un segundo factor) y `revoke` («block», la
  sesión se cierra).
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "NULL CIPHER"`, `"lesson": "sp1m3"`, la música de arriba y los
  `"tags"` de arriba. Título de YouTube: «Zero Trust: quién decide, quién comunica y quién aplica | CompTIA Security+ en
  español». Ritmo: `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800.
- **Léxico** (se reutiliza lo que Lidia ya dice y lo nuevo se confirma al grabar): ya fijados `TLS` («te ele ese»), `EDR`
  («e de erre»), `NULL` («nal»), `CIPHER` («sáifer»); nuevos, con la lectura habitual en España: `PEP` («pep»), `PDP`
  («pe de pe»), `ERP` («e erre pe»), `NIST` («nist»). `policy engine` y `policy administrator` se dicen en inglés, como
  `account lockout` en V10, y siempre después de la idea en llano («el que decide… es el policy engine»).
- **Lo que se lee no se deletrea:** `erp.local`, la regla del cortafuegos, la política y los campos de la petición van solo
  en pantalla; la voz dice «el ERP», «la regla de Operaciones», «un portátil del puerto» y «una cuenta de prueba».
  `SUBJECT/SYSTEM` y `IMPLICIT TRUST ZONE` son rótulos, no frases habladas. Ninguna excepción.
- **Duración:** suma de `s` **210 s** (6 escenas), la misma que V12, que tiene la misma estructura (dos mensajes, una
  pregunta, dos escenas de consola): estimado ~260 s y **unos 235–250 s renderizados (unos 4:00)**, dentro de 190–260. No se
  rellena. La suma predice mal (V5 salió a 0,89 veces la suya y V4 a 1,22), así que el primer borrador se mide por los
  dos lados: si el estimado pasa de 255 s, se recorta primero s04 (la política, solo en pantalla, sin leerla) y luego s02;
  si se acerca a 190 s, se alarga s03, la escena que más cuenta.
- **Inserción:** en `sp/sp1-part2.ts`, lección sp1m3, entre el check de adaptive identity (`:157-171`) y el párrafo que baja
  a la seguridad física (`:172-175`), como bloque `t: 'video'` con su id de YouTube, su póster y su transcripción propios en
  `public/`, precedido de una línea: «Antes de pasar a lo físico, míralo en el puerto: una petición al ERP y quién decide qué».
  Todo lo que enseña el vídeo va antes en la lección: el contraste con el perímetro (`:19-48`), los dos planos y sus
  componentes (`:49-85`), el flujo y el ejemplo (`:101-131`), la nota de examen (`:132-137`), los dos checks (`:86-100`,
  `:138-152`) y los matices de adaptive identity y threat scope reduction (`:153-171`). El vídeo **repasa en el puerto**
  lo que ya has leído. **Es casi un repaso uno a uno del ejemplo de la lección** (`:126-131`: ubicación inusual, segundo factor, solo lectura, token de 30 minutos y EDR a los diez minutos), con otra cuenta y **el mismo ERP**. Lo que aporta de más, que es poco pero es lo que lo hace un vídeo: la regla de V1 como «antes» (hoy se decide por el origen), un simulador donde se ve cada decisión con sus campos, los tres verbos como tres personas con un papel que caduca, y la revocación contada paso a paso; no adelanta nada que la lección no diga. Se fija en la suite
  `lesson videos` de `src/data/content.test.ts` (`:248`), con su línea `toBe('sp1m3')` en el test que ata cada vídeo a su
  lección.
- **Enfoque («tres peticiones al ERP»):** viernes 13-11, el día siguiente al último hecho de V12 y el fin de semana antes de
  que empiece el rediseño de la red de V16. Hoy, llegar al ERP depende de una línea del cortafuegos que mira de dónde vienes
  (la regla de V1, «Operaciones a `erp.local` por 443», sin citarlo). Seguridad ha escrito en papel cómo se decidiría el
  acceso si cada petición se verificara, y tú la pruebas en un simulador de políticas: **no funciona nada, el ERP no se
  toca**. Tres peticiones de una cuenta de prueba: la normal, la misma cuenta desde otro país a las tres de la madrugada, y
  un aviso del EDR a los diez minutos. NULL CIPHER trae dos atajos de manual. Registro de diseño y simulación, como el «plan»
  de V16: lo que el motor «decidiría», «pediría», «cerraría»; nada «ya funciona». Sin frase de puente: el vídeo no continúa
  ningún otro y se entiende solo.

**Conceptos (3) y su imagen:**

La imagen sale del almacén de un puerto, no de la valla, la garita ni la puerta del recinto (que ya son V16 y V17): un
mundo de pedidos y mercancía, con tres personas y un papel.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Dentro no es de fiar. El modelo de perímetro decide una vez, en el borde, y después confía; el atacante que roba una credencial o compromete un portátil **ya está dentro**. Zero Trust decide en cada petición, con identidad, dispositivo y contexto: «never trust, always verify». No es denegar a todo el mundo: es pedir pruebas en cada acceso (`sp/sp1-part2.ts:21`, tabla `:33-36`) | El chaleco amarillo: dentro del recinto lo lleva todo el que trabaja allí, y no abre ninguna mercancía; solo dice que estás dentro. La regla de hoy se comporta como si el chaleco bastara | «Never trust, always verify: se verifica cada petición» |
| 2 | Dos planos y tres verbos. El **policy engine decide**, el **policy administrator comunica** (crea y revoca la sesión, emite el token, ordena al PEP) y el **policy enforcement point aplica**. Engine y administrator son el PDP, en el control plane; el PEP es el único componente de control del data plane. Si la pregunta dice «quién decide», nunca es el PEP (`:52`, `:60-61`, `:69`, nota `:136`, q2, q3, q5) | Un almacén del puerto: la **oficina de pedidos** decide, el **encargado de turno** escribe la orden de salida y se la pasa, y el **mozo** del almacén entrega solo lo que dice la orden. El mozo ve pasar la mercancía, pero no tiene los datos ni las normas; la oficina sí, y son las mismas para todos los mozos. Todo va por el sistema de pedidos, **sin teléfono ni llamadas**: el mozo manda la petición, la oficina decide y la orden sale impresa, con su hora de caducidad, a la bandeja del mozo. No es el vigilante que llama a la oficina de acreditaciones de V17: aquí son tres personas y un papel que caduca | «Engine decide, administrator comunica, PEP aplica» · «PDP en el control plane; el PEP, en el data plane» |
| 3 | El contexto cambia la exigencia y el daño se acota. **Adaptive identity**: la autenticación no es un sí o un no fijo, se endurece o se relaja según ubicación, hora, salud del equipo y comportamiento. **Threat scope reduction**: mínimo privilegio, zona pequeña y sesión corta, para que un compromiso valga poco; no es un producto. Y la sesión se revoca si llega una señal nueva (`:57-58`, `:129-131`, `:153-156`, q4) | La misma orden de salida: de siempre, a las diez de la mañana, la orden es normal. Hoy llega a las tres de la madrugada y desde un sitio que nadie conoce: la oficina pide una comprobación más y la orden es solo para mirar, no para llevarse. Vale para esa mercancía y media hora, y si llega un aviso sobre quien la retira, el encargado la anula y el mozo la devuelve a su sitio | «Threat scope reduction: que un compromiso valga poco» |

**Escenas:** seis, en tres capítulos (Dentro no es de fiar · Quién decide y quién aplica · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Basta con estar en Operaciones» | I Dentro no es de fiar | 22 | Sello «13-11 · viernes · acceso al ERP · diseño y simulación». Una regla del cortafuegos, la de V1 sin citarlo: «Operaciones · a `erp.local` · tcp/443 · permitir». Al lado, tres rótulos atenuados con lo que la regla no mira: «quién eres · cómo está tu equipo · desde dónde y cuándo». La primera frase dice la regla en llano («Hoy, para llegar al ERP, basta con que tu equipo esté en Operaciones»); al acabarla, título «Zero Trust» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «verificar cada petición · quién decide y quién aplica · adaptarse y acotar». Entra la etiqueta «NULL CIPHER · sección 1» con «célula de acceso inicial» | La promesa en los primeros 10 s: hoy decide de dónde vienes, y Zero Trust lo cambia · `rule, blind, title, promise, adversary` |
| s02-dentro «Todos con chaleco» | I | 36 | El puerto visto de cerca, con gente de chaleco amarillo: «el chaleco no abre nada, solo dice que estás dentro». La regla de s01 vuelve dibujada así: «chaleco de Operaciones: pasa». Tres figuras con chaleco llegan a la misma regla y la pasan: quien trabaja allí, alguien con un chaleco que no es suyo («una credencial robada») y un portátil que ya no es de fiar («un equipo comprometido»); la regla las deja pasar a las tres con el mismo gesto. Mensaje interceptado. Respuesta: «estar dentro no dice si es de fiar». Dos columnas, con la fila de la lección (`sp/sp1-part2.ts:33-36`): «perímetro: se decide una vez, en el borde» frente a «Zero Trust: se decide en cada petición». Nombre ZERO TRUST, con «never trust, always verify» debajo | Una credencial robada o un portátil comprometido ya están dentro; Zero Trust verifica cada petición · `vest, same-rule, stolen, compromised, once, every, zerotrust` · **intercept** |
| s03-verbos «Una oficina, un encargado y un mozo» | II Quién decide y quién aplica | 46 | La nave de un almacén del puerto, con una línea que la parte en dos. Abajo, el mozo, la estantería y quien viene a recoger un pedido; arriba, vacía, la oficina de pedidos y el encargado de turno. Primero, solo el mozo con el pedido en la mano. Mensaje interceptado. Respuesta: el mozo ve pasar la mercancía, pero no tiene el historial de quien recoge ni las normas, que son las mismas para todos los mozos. Suben la oficina y el encargado y se dibuja la secuencia, con su nombre cada uno: el mozo manda la petición por el sistema de pedidos, sin llamar a nadie, la oficina decide (POLICY ENGINE · decide), el encargado imprime la orden de salida con su caducidad y se la deja en la bandeja del mozo (POLICY ADMINISTRATOR · comunica; `order`), y el mozo entrega solo lo que dice la orden (POLICY ENFORCEMENT POINT · aplica). Un corchete une oficina y encargado: PDP. Aparecen los dos planos: arriba CONTROL PLANE, abajo DATA PLANE, con el mozo como lo único de control en la parte de abajo | Engine decide, administrator comunica, PEP aplica; engine y administrator son el PDP, en el control plane · `warehouse, clerk-alone, desk, lead, order, planes, pdp, wrap` · **intercept** |
| s04-peticion «Una petición, paso a paso» | II | 38 | Consola: «simulador de políticas · propuesta de Seguridad · sin efectos: el ERP no se toca». La política, como una tarjeta que solo se lee en pantalla: «ERP · perfil Operaciones · equipo del puerto, cifrado y con EDR activo · ubicación y hora habituales · lectura y escritura · sesión de 30 min», con «policy-driven access control» en pequeño y sin explicar. Petición 1: «cuenta de prueba · perfil Operaciones · portátil del puerto, cifrado, EDR activo · 10:05 · desde la red del puerto», con el rótulo SUBJECT/SYSTEM (la persona más su equipo: los dos cuentan). Los cinco pasos del flujo de la lección (`sp/sp1-part2.ts:106-124`) se encienden en orden, dibujados como conectores entre el mozo, la oficina y el encargado de s03: la petición llega al PEP, el PEP consulta al PDP, el engine decide, el administrator emite la orden y el token de 30 minutos, y el tráfico va a una zona mínima. Resultado: «concedido · lectura y escritura · 30 min» (`grant`). Nombre IMPLICIT TRUST ZONE, con «zona pequeña y explícita: solo el ERP» | El PEP consulta y obedece; la decisión y la orden viven en el control plane; el tráfico, en el data plane · `sim, policy, request, consult, decide, order, traffic, zone, grant` |
| s05-contexto «Otro país, las tres de la madrugada» | II | 46 | El sello «diseño y simulación · sin efectos» **sigue visible en toda la escena**. Petición 2, la misma cuenta y el mismo portátil, ahora «otro país · 03:00». El engine pide un segundo factor («el proveedor de identidad lo pedirá desde el 30-11», nota pequeña y en futuro; `step-up`) y, superado, concede **solo lectura** durante 30 minutos. Nombre ADAPTIVE IDENTITY, con «la exigencia cambia con el contexto» (el check de la lección acaba de preguntarla: aquí solo se ve y se nombra). Evento de prueba a los 10 minutos: «EDR: malware en el equipo». Pregunta para pensar, con dos botones: «PEP» y «administrator». Respuesta: el administrator. El engine ve el aviso y decide cerrar, el administrator revoca la sesión y el PEP la corta: «sesión cerrada · 10 min» (`revoke`). Nombre THREAT SCOPE REDUCTION con tres chips: «solo lectura · 30 min · solo el ERP». Un sello al final: «siguiente paso · piloto con el ERP de pruebas · Seguridad · 11-12» | Adaptive identity ajusta lo que se exige; threat scope reduction hace que valga poco y se puede cerrar en cuanto cambia la señal: decide el engine, revoca el administrator, corta el PEP · `req2, odd, step-up, readonly, event, think, revoke, scope, pilot` · **think** |
| s06-recap «Tres reglas» | III Para el examen | 22 | Tres tarjetas de reglas, cada una con su icono (el chaleco · la oficina, el encargado y el mozo · la orden con su reloj); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección» (sp1m3, 6 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 1.2), una por escena de s02 a s05, cada una con su cue antes de la última frase de la
  escena (`examTiming: sentence-end`):
  - «Never trust, always verify: se verifica cada petición» (s02) (53)
  - «Engine decide, administrator comunica, PEP aplica» (s03) (49)
  - «PDP en el control plane; el PEP, en el data plane» (s04) (49)
  - «Threat scope reduction: que un compromiso valga poco» (s05) (52). Es un principio, no una estructura: la tarjeta no la
    junta con las zonas. Adaptive identity queda en la escena (con su nombre en pantalla) y en la regla 3 del cierre; la pregunta para pensar es la de la revocación.
- **Pregunta para pensar** (`holdMs` 4500): «El EDR avisa: ¿quién revoca la sesión?» (s05) (38). Llega con el aviso ya en
  pantalla y sin rótulo que la conteste. Respuesta: el administrator revoca (crea y revoca la sesión y ordena al PEP,
  `sp/sp1-part2.ts:61`, q3); el engine es quien ve la señal y decide cerrar, y el PEP, quien corta cuando se lo ordenan. La
  tentación es el PEP, que es el que «corta». No repite el check de adaptive identity que sale justo antes en la lección
  (`:157-171`, la misma situación de otro país a las 03:00) y trabaja lo que la lección solo nombra (la revocación,
  `:130`) con la trampa de q3.
- **Mensajes interceptados** (NULL CIPHER, `holdMs` ~3800; uno por capítulo en I y II, ninguno en el cierre; todos en
  infinitivo, sin persona y con «Lógico.», como los de V11 y V12; ni puertas ni llaves):
  - s02: «Confiar en todo equipo de la red interna. Ya pasó el control. Lógico.» (69). El error que corrige la narradora:
    creer que haber pasado el borde basta. Es verdad que pasó el control; por eso un equipo comprometido o una credencial
    robada también están dentro. Estar dentro no dice si es de fiar (`sp/sp1-part2.ts:21`).
  - s03: «Dejar que decida el punto de aplicación. Ve todo el tráfico. Lógico.» (68). El error: que decida el PEP porque
    está en medio. Ve el tráfico, sí, pero no tiene el contexto ni la política; decide el engine, el administrator comunica y
    el PEP aplica (`:136`, q5: «la respuesta nunca es el PEP»).
- **Cierre:** tres reglas y una sola tarea.
  1. Dentro no es de fiar: se verifica cada petición, con identidad, equipo y contexto. Verificar no es negar.
  2. El engine decide, el administrator comunica y el PEP aplica. Engine y administrator son el PDP, en el control plane; el
     PEP, en el data plane.
  3. La exigencia se adapta al contexto y el daño se acota: sesión corta, alcance mínimo y revocable. Zero Trust no es una
     caja que se compra: un proveedor puede vender un PEP o un PDP, pero la política y las señales las diseñas tú
     (`sp/sp1-part2.ts:155`).

  Tarea: las 6 preguntas de la lección sp1m3 (todas tocan lo que cuenta el vídeo: la q1 es la definición, la q2, q3 y q5 son
  los tres verbos, la q4 es threat scope reduction y la q6 se apoya en el rótulo SUBJECT/SYSTEM de s04).
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído, porque va al final):
  - La tabla completa del perímetro frente a Zero Trust (`sp/sp1-part2.ts:23-48`): solo sale la fila de dónde se decide.
  - Policy-driven access control como concepto propio (`:59`, `:78`): rótulo pequeño en s04, sin explicar.
  - NIST SP 800-207 y la tabla de componentes por plano (`:52`, `:72-85`); micro-segmentación como término (`:40`, `:58`).
  - Implicit trust zones y subject/system como conceptos con tarjeta: salen como rótulos en s04. La zona se dice «pequeña y
    explícita».
  - El matiz de que Zero Trust es una arquitectura y no una caja (`:155`): una frase en el cierre.
  - El puente a la seguridad física (`:172-175`), que queda justo después del vídeo.
- **Laboratorios:** ninguno de sp1 toca Zero Trust (`sp/labs.ts:16-55`: spl1a clasifica controles, spl1b ordena un cambio y
  spl1c elige familias criptográficas), así que no hay solución que destripar. Una precaución: s01 y s04 enseñan una regla
  de cortafuegos y una política, y el vídeo **no las clasifica** (technical, preventive, etc.), para no rozar spl1a.

**Canon nuevo que fija V20** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-11-13 (viernes): diseño y simulación del acceso al ERP.** Seguridad ha escrito una política por petición para el
  ERP (`erp.local`, el de la regla de V1, `v1/src/scenes/S05Rules.tsx:25`, y el «correo, web, ERP» del SIEM,
  `video/siem/src/data/s02-collect.ts:33`) y la analista, en segunda persona y sin nombre, la prueba en un simulador de
  políticas. **No funciona nada ni se toca el ERP real.** La política: perfil Operaciones; equipo del puerto, cifrado y con
  EDR activo; ubicación y hora habituales; lectura y escritura; sesión de 30 minutos; con otro contexto, segundo factor y solo
  lectura; si el EDR avisa, sesión cerrada. Sin nombres de equipo nuevos: ni del PEP ni del PDP.
- **Tres peticiones de prueba, con una cuenta de prueba** (sin nombre, no es de nadie): las 10:05 desde la red del puerto
  (concedida), la misma cuenta y equipo desde otro país a las 03:00 (segundo factor y solo lectura) y un evento de prueba
  del EDR a los 10 minutos (sesión cerrada). Son simulaciones, no sucesos.
- **El segundo factor lo pide el proveedor de identidad «desde el 30-11»**, en futuro, como en V10 (la mejora «MFA y lista de
  contraseñas prohibidas en el proveedor de identidad · Sistemas · 30-11»). El 13-11 el proveedor de identidad solo pide
  contraseña; la simulación supone que el 30-11 ya existirá, y lo dice.
- **Mejora con responsable y fecha: «piloto con el ERP de pruebas · Seguridad · 11-12»** (viernes). Es un entorno de pruebas,
  no el de producción, y se fecha después del 30-11 a propósito: el piloto necesita el segundo factor del proveedor de
  identidad. Ningún vídeo la enseña cumplida.
- **NULL CIPHER**, tercera aparición en la cronología (primera, en el orden del curso), con el registro de V11 y V12: manual
  de procedimiento en infinitivo, «Lógico.», sin IP, dominio ni equipo; solo da consejos.
- **Comprobado contra la cronología:** 13-11 viernes, 11-12 viernes, 30-11 lunes (Node). El 13-11 cae entre el último hecho
  de V12 (12-11) y el 16-11 de V16; el 11-12 queda después del 1-12 (fases del plan de zonas) sin relacionarse con ellas.

**No se toca:**
- **El dosier de NULL CIPHER** (`sp/sections.ts:49`): ningún lector de badges (la lección siguiente, sp1m4, es la seguridad
  física), ningún certificado autofirmado ni raíz «temporal», la palabra «inventario» no sale y nadie firma «GH». NULL CIPHER
  no tiene IP, dominio ni equipo; nada la relaciona con otro adversario. Y la regla de V11: **ni puertas ni llaves para NULL
  CIPHER** (es la imagen del spraying de RED MARROW en V10). La narradora puede hablar de «la puerta» al explicar el PEP
  si el guion lo pide; sus mensajes, no. La imagen de V20 evita las dos palabras.
- **El caso `IR-2026-0147`** (3-9 y 4-9): ni sus equipos (`OPS-WS-*`, `ADM-WS-*`, `srv-tc-app03`), ni `svc_tosreport`, ni la
  01:52, ni los 38 GB. **El vídeo no dice que Zero Trust, el segundo factor o el EDR habrían frenado nada de septiembre**
  (el registro, §5, ya lo prohíbe para la bóveda y el segundo factor). La señal «EDR activo» del equipo no insinúa que
  alguna estación no lo tuviera. Lucía no sale: la cuenta de la simulación no es de nadie.
- **La VPN** (V17: «cómo se entra en la VPN» no se toca): el «antes» es la regla de V1, no una VPN. Ni su servidor, ni sus
  factores, ni el túnel dividido o completo.
- **Las zonas y el jump server de V16:** el vídeo no los nombra ni dice que Zero Trust sustituya al plan de zonas. «Zona
  mínima» no es ninguna de las seis zonas de V16. Nada de lo de V16 y V17 funciona antes del 1-12 y V20 no lo adelanta.
- **La MFA del proveedor de identidad** (V10, Sistemas, 30-11): solo en futuro y como nota; ninguna pantalla pide un segundo
  factor real el 13-11, ni se enseña cumplida. El proveedor de identidad no tiene nombre de host.
- **El portal de reservas** (`hpa-portal-web-01`), la noche del 21-10, el certificado del 11-11 (V10–V12): no salen.
- **Contratistas, proveedores y mantenimiento:** ninguno en ninguna escena (dosier de RED MARROW; final de sp5). Nadie con
  nombre: ni `a.soto` ni `r.haugen` ni `c.navarro` ni `o.virta`; la cuenta es «de prueba».
- **Septiembre, ni de lejos:** «credencial robada» y «equipo comprometido» son el supuesto de la lección (`:21`), pero la pareja se parece a lo que pasó el 3 y el 4-9. El guion no dice «como pasó», «como en un caso real» ni «habría frenado».
- No se culpa a nadie de que la regla de hoy mire solo el origen: «la regla creció así», como la red de V16.

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`, por un script que lee esta ficha):
- Duración: suma 210 s; render esperado 235–250 s, dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma)
  dan 187–256 s: el alto cabe; el bajo queda 3 s por debajo del mínimo, pero V10 y V12, con la misma estructura,
  estimaron por encima de su suma (273 s con 220 y unos 260 con 210), así que se espera lo contrario. Si el primer
  borrador se acerca a 190, se alarga s03.
- 6 escenas en 3 capítulos (máximo 3). 3 conceptos (2–3).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última; de 49 a 53 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), 38 caracteres (máximo 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; 69 y 68 caracteres (máximo 70);
  `holdMs` ~3800 (2500–4500); `video.json` lleva `"adversary": "NULL CIPHER"`.
- `wordBudget` por escena (`s` × 2,7): s01 59 · s02 97 · s03 124 · s04 103 · s05 124 · s06 59 (total 566).
- Sin identificadores en la voz: `erp.local` solo en pantalla (la voz dice «el ERP»); sin hosts, IP ni cuentas. Siglas en
  voz que necesitan léxico (pronunciación, ver decisiones): PEP, PDP, EDR, ERP, NIST.
- El título entra antes de los 12 s (s01: una frase corta y el título).

### V21 · sp4m2 · Cápsula · «WPA3-Enterprise: de una clave para todos a una identidad para cada uno»

> Propuesta del 2026-10-08 (tanda 4), con las opciones recomendadas ya elegidas; falta que Lidia diga qué cambia. La versión
> vigente de escenas y guion será `video/wifi-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/wifi-halden/out/script-notes.md`. Las decisiones, con lo descartado y los riesgos, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V20-V21.md` (apartado V21).
>
> **Orden del curso.** sp4m2 es la segunda lección de sp4, anterior a sp4m6 (el SIEM) y a sp4m7 (V1): quien sigue el curso
> ve V21 antes que cualquier otro vídeo de SILENT PAGER y antes del caso de septiembre. Por eso V21 no remite a ningún
> vídeo, no nombra el caso ni a Lucía, y presenta a SILENT PAGER desde cero, con la fórmula de V1 («cuenta con que tu SOC
> duerma»). Ni siquiera necesita V17: explica el modo enterprise entero, en una frase, sin los nombres de los tres papeles.
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`.

- **Carpeta:** `wifi-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo **4.1**
  (cabecera de la lección, `sp/sp4-part1.ts:266`) · adversario **SILENT PAGER** (sección sp4, `sp/sections.ts:101-106`), dos
  mensajes interceptados, con la voz de V1, V5 y V5b (`sapi/Microsoft Pablo`, `rate` 0, `machine`;
  `video/ir-halden-pruebas/narration.json:11-15`) · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música `Go On Going - Stayloose.mp3` · en `video.json`,
  `"lesson": "sp4m2"` y `"adversary": "SILENT PAGER"`.
- **Etiquetas** (`video.json`, clave `"tags"`): WPA3, WPA2, SAE, four-way handshake, forward secrecy, WPA3-Enterprise, 802.1X,
  RADIUS, EAP-TLS, PEAP, site survey, heat map, seguridad wifi, Security+.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos: `spill` («error», la señal llega al aparcamiento), `captured`
  («glitch», el portátil graba el apretón de manos), `sealed` («lock», SAE: la captura no sirve) y `reject` («block», la
  tableta revocada no entra).
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "SILENT PAGER"`, `"lesson": "sp4m2"`, la música de arriba y los
  `"tags"` de arriba. Título de YouTube: «WPA3-Enterprise: de una clave para todos a una identidad para cada uno | CompTIA Security+ en
  español». Ritmo: `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800.
- **Léxico** (se reutiliza lo que Lidia ya dice y lo nuevo se confirma al grabar, porque el importador ancla cada frase a
  lo que ella diga): ya fijados `RADIUS` («rádius»), `EAP` («eap»), `EAP-TLS` («eap te ele ese»), `TLS` («te ele ese»),
  `802.1X` («ochocientos dos punto uno equis»), `VLAN`; nuevos, con la lectura habitual en España: `WPA3` («uve doble pe a
  tres»), `WPA2` («uve doble pe a dos»), `SAE` («ese a e»), `PEAP` («píap»), `TTLS` («te te ele ese»), `PSK` («pe ese ca»),
  `PKI` («pe ca i»), `AAA` («a a a»). `four-way handshake`, `forward secrecy`, `heat map` y `site survey` se dicen en inglés.
- **Lo que se lee no se deletrea:** `HALDEN-OPS`, `tableta 07`, `ptl-pruebas-02`, las direcciones del punto de acceso y las
  líneas del registro de RADIUS van solo en pantalla; la voz dice «la red de las tabletas», «una tableta», «tu portátil de
  pruebas» y «el servidor RADIUS». Las notas en dBm sí se dicen («menos cincuenta y cinco»): son el dato. Ninguna excepción.
- **Duración:** suma de `s` **210 s** (6 escenas), la estructura de V10 y V12 (dos mensajes, una pregunta y escenas de
  consola): estimado ~260 s y **unos 235–250 s renderizados (unos 4:00)**, dentro de 190–260. No se rellena. La suma predice
  mal (0,89 en V5 y 1,22 en V4), así que el primer borrador se mide por los dos lados: si el estimado pasa de 255 s, se
  recorta primero s02 (la repetición del mapa de calor, solo en pantalla) y luego s05 (la pantalla del punto de acceso
  falso, que se queda en media frase); si se acerca a 190 s, se alarga s03, la escena más densa. s03 es la escena crítica
  (el apretón de manos, el ataque sin conexión, SAE y forward secrecy en 50 s): si no cabe, el forward secrecy pasa a una
  frase y un rótulo.
- **Inserción:** en `sp/sp4-part1.ts`, lección sp4m2, entre el check de WPA3-Enterprise (`:310-324`) y el encabezado
  «Movilidad: MDM y los modelos BYOD, COPE y CYOD» (`:325`), como bloque `t: 'video'` con su id de YouTube, su póster y su
  transcripción propios en `public/`, precedido de una línea: «Antes de pasar a los móviles, míralo en la terminal: hasta dónde
  llega la señal, qué se lleva quien la escucha y qué cambia con WPA3». Todo lo que enseña el vídeo va antes en la lección: el
  site survey y el heat map (`:285-304`), WPA3, SAE, el modo enterprise y EAP (`:305-309`) y el check de enterprise
  (`:310-324`). **El vídeo llega antes que el recuadro de Halden de la lección** (`:380-385`, «Tres hallazgos de la auditoría de
  este trimestre»): lo que ese recuadro cuenta en presente («pasa a WPA3-Enterprise», «se bajan dos antenas»), el vídeo lo
  fecha y lo cuenta con detalle; no contradice nada, y se propone aparte dar fecha al recuadro (decisiones). Se fija en la
  suite `lesson videos` de `src/data/content.test.ts` (`:248`), con su línea `toBe('sp4m2')` en el test que ata cada vídeo
  a su lección.
- **Enfoque («una clave que sabe toda la terminal»):** lunes 14-12, revisión de campo de la auditoría del trimestre (la de
  la lección, `sp/sp4-part1.ts:384`). Recorres la terminal con el portátil de pruebas: el mapa de calor deja la señal de
  la red de las tabletas de las grúas, HALDEN-OPS, a −55 dBm en el aparcamiento de visitantes, y la red sigue en WPA2 con una
  clave que sabe toda la terminal y que no cambia desde 2022. Qué se llevaría quien la escucha, lo enseñas **tú misma,
  con una prueba autorizada en un punto de acceso de pruebas con la misma configuración** (nada se ataca en la red de
  verdad, ni sale ninguna clave de verdad). Tres movimientos: bajar lo que se oye fuera (el martes 15-12 Infraestructura
  baja la potencia de dos antenas y las gira hacia dentro, y el miércoles 16-12 la segunda medición deja −78 dBm), hacer
  que lo que se oiga valga poco (SAE) y quitar la clave que todos comparten (modo enterprise con EAP-TLS, decidido ese
  mismo día y con fecha de ejecución el martes 22-12, a cargo de Infraestructura). SILENT PAGER trae dos atajos de manual, sin atacar nada. Registro: auditoría y
  prueba de laboratorio; la mejora de fondo, en futuro. Sin frase de puente: el vídeo no continúa ningún otro.

**Conceptos (3) y su imagen:**

Las tres imágenes salen del propio puerto o de la vida diaria y no se mezclan con las de V16 y V17 (valla, garita, puerta del
recinto, aduana, ventanilla): un foco, un candado de combinación y el carné de cada uno. Nada de llaves ni de puertas para las
claves, que ya son otras cosas en el canal.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | La señal que se escapa (over-reach). El site survey mide la cobertura real y el heat map la dibuja, con dos problemas opuestos: las zonas sin cobertura y, el que interesa a seguridad, la señal que llega al aparcamiento, a la calle o al barco de enfrente. Se arregla con **colocación y potencia**: reubicar antenas, bajar la potencia, orientarlas hacia dentro. No con una clave más larga y no ocultando el SSID, que se descubre en cuanto un cliente legítimo se conecta (`sp/sp4-part1.ts:288`, check `:290-304`, q1) | Un foco del muelle que alumbra también al vecino de enfrente. No arreglas el foco poniéndole una cerradura ni tapando su etiqueta: lo bajas y lo giras hacia dentro | «Cobertura fuera del perímetro: colocación y potencia» |
| 2 | WPA3 personal frente a WPA2-PSK. En WPA2-PSK, quien captura el **four-way handshake** se lo lleva y prueba millones de claves **sin conexión** hasta acertar, sin que la red se entere. **SAE** (Simultaneous Authentication of Equals) sustituye ese apretón: capturarlo no sirve, cada intento exige hablar con la red, y además da **forward secrecy**: averiguar la clave hoy no abre el tráfico grabado ayer. Sigue siendo una clave compartida (`:308`, q2) | Un candado de combinación. En WPA2 es como si pudieras desmontarlo y llevártelo a casa a probar combinaciones sin que nadie te vea; con SAE el candado está atornillado a la taquilla del muelle y solo se prueba allí, uno a uno y a la vista | «SAE: frena el ataque offline y da forward secrecy» |
| 3 | Modo enterprise y método EAP. En lugar de una clave compartida, cada usuario o dispositivo se autentica individualmente contra un servidor AAA, normalmente RADIUS, con 802.1X: identidad en los registros, revocación individual sin cambiar nada al resto, políticas por perfil. El precio: un servidor RADIUS, un directorio y, si hay certificados, una PKI. El método lo pone EAP: **EAP-TLS** (certificado en el servidor y en el cliente, autenticación mutua, sin contraseñas) es el más fuerte; **PEAP** y **EAP-TTLS** llevan las credenciales dentro de un túnel TLS y dependen de que el cliente **valide el certificado del servidor**, o un punto de acceso falso las recoge a la primera (`:308`, check `:310-324`, q3) | El código de la escalera frente al carné de cada uno. Con la clave compartida, es el código de la escalera que sabe todo el edificio: echar a uno exige cambiarlo para todos. Con el modo enterprise, cada uno lleva su carné y se anula solo el que se pierde | «Modo enterprise: 802.1X y RADIUS, identidad individual» · «EAP-TLS, el más fuerte; PEAP exige validar al servidor» |

**Escenas:** seis, en tres capítulos (Lo que se oye fuera · De una clave a una identidad · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Una clave para toda la terminal» | I Lo que se oye fuera | 22 | Sello «14-12 · lunes · auditoría del trimestre · wifi de la terminal». Dos hallazgos en dos tarjetas: «la señal llega al aparcamiento de visitantes · −55 dBm» y «HALDEN-OPS · WPA2 · una clave que sabe toda la terminal · sin cambiar desde 2022». La primera frase dice el problema en llano («La clave del wifi de las tabletas la sabe toda la terminal, y lleva sin cambiar desde 2022»); al acabarla, título «WPA3» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «hasta dónde llega la señal · qué se lleva quien la escucha · una identidad para cada uno». Entra la etiqueta «SILENT PAGER · sección 4» con «cuenta con que tu SOC duerma» | La promesa en los primeros 10 s: dos hallazgos, una señal que se escapa y una clave de todos · `audit, findings, title, promise, adversary` |
| s02-foco «Un foco que alumbra al vecino» | I | 36 | El plano de la terminal con el mapa de calor: rojo y naranja dentro, y una mancha que sale del límite de la terminal hasta el aparcamiento de visitantes (`spill`). El portátil de pruebas en el aparcamiento enseña la lista de redes que oye: «HALDEN-OPS · WPA2 · −55 dBm». La imagen: un foco del muelle que alumbra también la casa de enfrente. Nombres SITE SURVEY y HEAT MAP. Mensaje interceptado. Respuesta: dos tachados, «ocultar el nombre» («se ve en cuanto una tableta se conecta») y «una clave más larga» («no baja la señal»). Lo que sí: «colocación y potencia»; el 15-12 dos antenas bajan potencia y giran hacia dentro, y el 16-12 la segunda medición deja el aparcamiento en «−78 dBm»: «se oye menos, pero se oye». Cierre del capítulo con la pregunta que abre el siguiente: ¿y lo que aún se oiga? | La fuga es un problema de colocación y potencia; ocultar el SSID no es un control y la clave no baja la señal · `survey, spill, scan, floodlight, hide, fix, remeasure, still` · **intercept** |
| s03-apreton «El apretón de manos» | II De una clave a una identidad | 50 | Rótulo fijo: «prueba autorizada · punto de acceso de pruebas · misma configuración que HALDEN-OPS · clave de prueba, corriente a propósito». Una tableta de pruebas se conecta y el four-way handshake se dibuja como cuatro intercambios entre la tableta y el punto de acceso; tu portátil de pruebas, cerca, los graba: «captura · 1 handshake» (`captured`). Se lleva el archivo «a casa» (otra pantalla, «sin conexión con la red»): contadores «claves probadas · 38.000.000» y, en el punto de acceso, «intentos recibidos · 0», **sin tiempos ni velocidades**, sin nombre de adaptador ni de modo de captura. El contador sigue y la escena **no enseña ningún resultado**: la voz dice qué pasaría («con una clave corriente acabaría acertando; una larga y aleatoria aguanta»). Nombres FOUR-WAY HANDSHAKE y OFFLINE. La imagen: el candado de combinación que te llevas a casa. Segunda mitad, WPA3 personal: el mismo intercambio, ahora con SAE (SIMULTANEOUS AUTHENTICATION OF EQUALS): el portátil graba y no tiene nada que probar; cada intento tiene que hacerse contra el punto de acceso, uno a uno y a la vista (`sealed`), con el candado atornillado a la taquilla. Una cinta del tráfico grabado ayer: con WPA2, la clave averiguada hoy la abre; con SAE sigue cerrada: FORWARD SECRECY. Rótulo final: «sigue siendo una clave para todos» | Quien captura el apretón de WPA2 lo ataca sin conexión; SAE lo impide y da forward secrecy; la clave sigue compartida · `lab-stamp, handshake, captured, offline, padlock, sealed, one-by-one, tape, still-shared` |
| s04-enterprise «La clave de todos» | II | 40 | La clave compartida, en un cartel: «HALDEN-OPS · una clave · toda la terminal · sin cambiar desde 2022». Mensaje interceptado. Respuesta: una clave larga ayuda contra el diccionario, pero sigue siendo la misma para todos: no sabes quién entra y no puedes echar a uno sin cambiarla en todos los demás. La imagen: el código de la escalera que sabe todo el edificio. Ejemplo (rotulado «ejemplo · sin fecha»): «si una tableta se pierde». Con la clave compartida, hay que cambiarla en todas las demás. Con el modo enterprise, el registro de RADIUS: «tableta 07 · EAP-TLS · certificado válido · Access-Accept»; «ejemplo: certificado de la tableta 07 revocado»; «tableta 07 · Access-Reject» (`reject`); «tableta 08 · Access-Accept». La imagen: cada uno con su carné. Nombres WPA3-ENTERPRISE, con «802.1X · RADIUS (AAA)» debajo. Tres chips con lo que hace falta: «servidor RADIUS · directorio · PKI». El sello: «HALDEN-OPS a WPA3-Enterprise · EAP-TLS · Infraestructura · 22-12» | Una identidad por usuario o dispositivo: registros por persona y revocación individual · `shared, long-key, lost, accept, revoke, reject, aaa, needs, decision` · **intercept** |
| s05-eap «Dos formas de entrar» | II | 42 | Dos carriles para la misma conexión. Primero, solo los títulos: «PEAP · TTLS» y «EAP-TLS». Pregunta para pensar, con dos botones: «PEAP» y «EAP-TLS». Respuesta: EAP-TLS, porque las tabletas ya tienen certificado (el dato de la lección) y se puede pedir lo más fuerte. Luego los carriles se llenan. PEAP: «usuario y contraseña dentro de un túnel TLS · certificado solo en el servidor»; la advertencia en grande, «el cliente tiene que validar el certificado del servidor». Un punto de acceso falso, dibujado fuera de la terminal y rotulado «hipótesis», con el mismo nombre de red: si la tableta no valida, recoge sus credenciales a la primera (el dibujo dice «credenciales», no «contraseña»). EAP-TLS: «certificado en la tableta y en el servidor · autenticación mutua · no hay contraseña que robar». Nombre EAP | EAP-TLS pide certificados en los dos lados y es el más fuerte; PEAP y TTLS dependen de validar el certificado del servidor · `lanes, think, answer, peap, validate, fake-ap, tls, mutual, wrap` · **think** |
| s06-recap «Tres reglas» | III Para el examen | 20 | Tres tarjetas de reglas, cada una con su icono (el foco · el candado atornillado · el carné); tarjeta final Alertópolis: «Tu turno: termina la lección y sus preguntas» | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 4.1), una por escena de s02 a s05, cada una con su cue antes de la última frase de la
  escena (`examTiming: sentence-end`):
  - «Cobertura fuera del perímetro: colocación y potencia» (s02) (52)
  - «SAE: frena el ataque offline y da forward secrecy» (s03) (49). «Frena», no «elimina»: SAE impide el diccionario
    sin conexión, pero se puede seguir adivinando contra la red, uno a uno.
  - «Modo enterprise: 802.1X y RADIUS, identidad individual» (s04) (54)
  - «EAP-TLS, el más fuerte; PEAP exige validar al servidor» (s05) (54). Repite a propósito la idea de la tarjeta de V17
    («802.1X con certificados en los dos lados: EAP-TLS») y añade lo que V17 deja solo en pantalla: la condición de PEAP.
- **Pregunta para pensar** (`holdMs` 4500): «Tabletas con certificado: ¿PEAP o EAP-TLS?» (s05) (42). Llega con los dos carriles
  solo con su título, para que el dibujo no la conteste. Respuesta: EAP-TLS. Las tabletas ya tienen certificado, así que el
  puerto puede pedir autenticación mutua y quitar las contraseñas de en medio; PEAP es lo razonable cuando no hay
  certificados de cliente, y más fácil de desplegar, pero más débil (`sp/sp4-part1.ts:308`, q3 `:422-435`).
- **Mensajes interceptados** (SILENT PAGER, `holdMs` ~3800; uno por capítulo en I y II, ninguno en el cierre; tutea a la
  analista y cierra con ironía, como en V1 y V5b; no ataca nada ni dice dónde está; no usa «Duerme tranquila» (es de V5b) ni
  «De nada» (V5 y V18)):
  - s02: «Oculta el nombre de la red. Si no la ven, no existe.» (52). El error que corrige la narradora: creer que
    ocultar el SSID es un control. El nombre se descubre en cuanto un cliente legítimo se conecta y la señal sigue
    llegando al aparcamiento; lo que se arregla es la cobertura (`sp/sp4-part1.ts:288`, check `:290-304`).
  - s04: «Una clave larga para toda la terminal. Qué elegante.» (52). El error: dar por resuelto un problema de
    identidad con una clave mejor. Una clave larga ayuda contra el diccionario, pero sigue siendo una para todos: no hay
    nombres en los registros y no se puede revocar a uno sin cambiarla en todos (`:308`, check `:310-324`).
- **Cierre:** tres reglas y una sola tarea.
  1. Si la señal se escapa, colocación y potencia. Ni una clave más larga ni ocultar el nombre.
  2. WPA3 cambia el apretón de manos de WPA2 por SAE: frena el ataque sin conexión y da forward secrecy. Pero la clave sigue
     siendo de todos.
  3. Una identidad para cada uno: modo enterprise con 802.1X y RADIUS. EAP-TLS, con certificados en los dos lados, es lo más
     fuerte; PEAP y TTLS exigen que el cliente valide el certificado del servidor.

  Tarea: terminar la lección y sus preguntas. El vídeo va a mitad de sp4m2, antes de los móviles y de las aplicaciones
  (`:325-379`); de las siete preguntas, las q1, q2 y q3 tocan lo que cuenta el vídeo y las q4 a q7 (CYOD, MDM, validación de
  entrada y cookies) tratan de lo que viene después.
- **Se queda fuera** (sigue en la lección):
  - Las zonas sin cobertura y la interferencia (`sp/sp4-part1.ts:287-288`): solo sale la fuga, que es la que interesa a
    seguridad.
  - MDM, containerization, remote wipe, jailbreak y los modelos BYOD, COPE y CYOD, y los métodos de conexión (`:325-368`; quiz
    q4 y q5).
  - La seguridad de aplicaciones (`:375-379`; quiz q6 y q7): validación de entrada, secure cookies, SAST y DAST y code signing.
    Es el vecindario de V19 (sp2m4) y del tercer hallazgo del recuadro de Halden, y el vídeo ni lo cuenta ni lo numera.
  - Los tres papeles de 802.1X (supplicant, authenticator y authentication server) y EAPOL, que cuenta V17; en V21, «el
    punto de acceso pregunta al servidor RADIUS».
  - WPA3-Enterprise de 192 bits, PMF y la protección de las tramas de gestión: no están en la lección.
- **Laboratorios:** ninguno de sp4 toca la seguridad inalámbrica (`sp/labs-sp4.ts`: spl4a Log Hunt, spl4b Incident Response
  Drill, spl4c Vulnerability Triage), así que no hay solución que destripar. Una precaución fuera de la sección: spl2a
  clasifica a un jefe de operaciones que enchufa un router wifi sin registrar en la red del patio «para que su equipo use
  tabletas» y que TI solo encuentra en un «wireless survey» (`sp/labs-sp2.ts:119-121`, shadow IT). **El survey de V21 no
  encuentra ningún aparato ni ningún router sin registrar**, y la voz no habla de shadow IT ni de nadie que instale redes.
- **Lo que enseñan las pantallas de la prueba** (precaución de producción): los contadores y rótulos de s03 no nombran
  ninguna herramienta, ni listan palabras ni enseñan una clave encontrada. La prueba es con un punto de acceso de pruebas y
  una clave de prueba; el vídeo no es una receta contra una red real.

**Canon nuevo que fija V21** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **2026-12-14 (lunes): revisión de campo de la auditoría del trimestre.** La analista (segunda persona, sin nombre) recorre
  la terminal con el portátil de pruebas: el mapa de calor deja **−55 dBm** en el aparcamiento de visitantes (el dato de la
  lección, `sp/sp4-part1.ts:384`) y la lista de redes que oye allí incluye **HALDEN-OPS**, en WPA2. Esa red, la de las
  tabletas de las grúas, comparte una sola clave entre toda la terminal, sin cambiar desde 2022 (también de la lección).
  No se dice quién hace la auditoría ni quién conoce la clave. Sin culpables: «creció así».
- **Prueba autorizada de la analista, en laboratorio:** un punto de acceso de pruebas con la configuración de HALDEN-OPS
  (WPA2-PSK, clave de prueba corriente a propósito). Captura de un handshake y un ataque de diccionario sin conexión con
  contadores inventados (38.000.000 de claves probadas, sin tiempo ni velocidad) que no encuentran ni enseñan ninguna clave, ni de verdad ni de prueba. **No se ataca
  HALDEN-OPS ni ninguna red real, y no sale ninguna clave real.**
- **2026-12-15 (martes): Infraestructura baja la potencia de dos antenas y las gira hacia el interior**, y el
  **2026-12-16 (miércoles)** la segunda medición deja el aparcamiento de visitantes en **−78 dBm**: «se oye menos, pero se
  oye». Concreta el «se bajan dos antenas de potencia y se giran hacia el interior» de la lección.
- **Mejora con responsable y fecha: «HALDEN-OPS a WPA3-Enterprise · EAP-TLS · Infraestructura · 22-12»** (martes), la del
  recuadro de la lección, que dice «pasa a WPA3-Enterprise con RADIUS y EAP-TLS para las tabletas de las grúas, que ya tienen
  certificado» sin fecha. **Desde el 22-12**, la red de las tabletas pasa a WPA3-Enterprise con EAP-TLS; hasta entonces sigue en WPA2
  con su clave compartida. Ningún vídeo la enseña cumplida.
- **Las tabletas «ya tienen certificado»** (el dato de la lección, en presente): el vídeo no dice quién se lo emitió, ni
  cuándo, ni con qué CA.
- **El ejemplo de la tableta perdida** (s04) es hipotético y está rotulado «ejemplo · sin fecha». No ha pasado, ni se ha
  revocado nada. Sus nombres, **«tableta 07» y «tableta 08»**, son nuevos y solo salen en pantalla, dentro del ejemplo; no son
  equipos del puerto ni de ningún registro.
- **SILENT PAGER**, con el registro y la voz de V1, V5 y V5b: tutea y cierra con ironía; sin IP, dominio ni equipo; solo da
  consejos equivocados.
- **Comprobado contra la cronología:** 14-12 lunes, 15-12 martes, 16-12 miércoles y 22-12 martes (Node). Queda después de todo
  lo fechado de Halden hasta ahora (V16–V17 del 16 al 27-11, la MFA del 30-11, el 1-12 del plan de zonas) sin tocarlo, y
  dentro del trimestre («este trimestre» de la lección).

**No se toca:**
- **El dosier de SILENT PAGER** (`sp/sections.ts:106`): el ASN de NULL CIPHER, el movimiento lateral con cuentas de servicio,
  los logs sin centralizar, «GH es una sola operación». SILENT PAGER no tiene aquí IP, dominio ni equipo, ni dice que esté
  en el aparcamiento, ni que haya oído o capturado nada: son consejos, no un ataque. Y nada de lo de V21 es un incidente.
- **El aparcamiento de RED MARROW** (`sp/sections.ts:63-68`: «USB en el aparcamiento»): el aparcamiento de visitantes sale solo
  como el sitio donde se mide la señal, y nadie aparca ni deja nada allí. Tampoco los kits contra los operadores de grúas
  (`:68`): las tabletas son «las tabletas de las grúas» de la lección, y la palabra «operadores» no sale.
- **El dosier de BLIND ARCHITECT y la OT** (`sp/sections.ts:87`): la wifi de invitados no sale ni se dibuja; HALDEN-OPS no
  tiene ninguna línea hacia PLC, esclusas ni zonas; el vídeo no dice a qué red llegan las tabletas ni qué hacen (no son el
  control de las grúas, que la lección aísla, `sp/sp3-part1.ts:288`; el servidor de planificación de grúas, R-014, y el
  servidor de control que habla con un dominio de fuera, `sp/sp2-part1.ts:147`, tampoco salen).
- **El caso `IR-2026-0147`** (3-9 y 4-9) y sus equipos; Lucía; el portal de reservas y la noche del 21-10; el FINDING #0147.
- **El dosier de NULL CIPHER:** ningún lector de badges, ningún autofirmado instalado como raíz. EAP-TLS sale como concepto,
  con «certificado de la tableta» y «certificado del servidor»: ninguna CA con nombre, ninguna raíz que se instale en
  nadie y ninguna «temporal». La CA interna del puerto sigue sin definir (V11–V12) y su raíz, si hiciera falta mencionarla,
  «la reparte el puerto».
- **V17:** el 802.1X de los switches de la planta de oficinas, el NAC de V1 y la VPN no salen; V21 no dice si el puerto tenía
  o no un servidor RADIUS antes del 22-12, ni desde cuándo. «Un servidor RADIUS» a secas.
- **Contratistas, proveedores y auditores externos:** ninguno en ninguna escena (PAPER GOVERNOR, `sp/sections.ts:125`; RED
  MARROW, `:68`). Ni shadow IT ni routers sin registrar (spl2a).
- **El tercer hallazgo del recuadro** (el portal de declaración de carga, `sp/sp4-part1.ts:384`) y todo lo de aplicaciones:
  vecindario de V19.
- **Una señal a −55 dBm no se presenta como un incidente.** Nada indica, ni se dice, que alguien hubiera capturado nunca el
  handshake de HALDEN-OPS; el vídeo no lo afirma ni lo niega.
- **Palabras:** «carné», nunca «badge» ni «pase» (dosier de NULL CIPHER, V6); «el código de la escalera», nunca «del portal» (el portal es el de reservas); no «valla y garita» juntas.
- No se culpa a nadie de la clave de 2022 ni de la cobertura: «creció así».

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`, por un script que lee esta ficha):
- Duración: suma 210 s; render esperado 235–250 s, dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma)
  dan 187–256 s: el alto cabe; el bajo queda 3 s por debajo del mínimo, pero V10 y V12, con la misma estructura,
  estimaron por encima de su suma, así que se espera lo contrario. Si el primer borrador se acerca a 190, se alarga s03.
- 6 escenas en 3 capítulos (máximo 3). 3 conceptos (2–3).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última; de 49 a 54 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), 42 caracteres (máximo 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; 52 y 52 caracteres (máximo 70);
  `holdMs` ~3800 (2500–4500); `video.json` lleva `"adversary": "SILENT PAGER"`.
- `wordBudget` por escena (`s` × 2,7): s01 59 · s02 97 · s03 135 · s04 108 · s05 113 · s06 54 (total 566).
- Sin identificadores en la voz: HALDEN-OPS, el nombre de la tableta («tableta siete») y `ptl-pruebas-02` solo en pantalla
  (la voz dice «la red de las tabletas» y «tu portátil de pruebas»). Siglas en voz que necesitan léxico: WPA3, SAE, EAP,
  PEAP, TTLS, TLS, PSK, PKI, AAA, RADIUS (ya fijada: «rádius»).
- El título entra antes de los 12 s (s01: una frase corta y el título).

### V22 · s2m2 · Cápsula · «Courses of Action: ¿cortas o miras?»

> Propuesta del 2026-10-08, con las opciones recomendadas ya elegidas; pendiente de que Lidia diga qué cambia. Tanda 4;
> rama prevista `video-coa-precios`, desde `main`. La versión vigente de escenas y guion será
> `video/coa-precios/storyboard.json` + `narration.json`; qué se quedó fuera, en `video/coa-precios/out/script-notes.md`.
> Las decisiones, con la alternativa descartada de cada una, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V22-V23.md` (apartado V22).
>
> **La penalización del ranking manda en el diseño** (L=1, plan §3, fila 20): el Lab 2C ya clasifica ocho medidas en su
> acción, y sus ocho ítems son casi las filas de la tabla de la lección (`src/data/labs.ts:352-392`;
> `src/data/s2.ts:285-294`). El vídeo no recita los siete verbos ni clasifica nada. Cuenta lo que el laboratorio no
> practica: por qué se confunden los dos pares del examen, cómo se lee la matriz (por filas) y lo que cuesta cada
> acción visible, con una sola decisión que tomar. Continúa V13, que dejó dicho «dónde cortar» sin nombrar ninguna
> acción de la matriz.

- **Carpeta:** `coa-precios` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo GCTI
  **Intrusion Analysis** (dominio del curso de S2, `src/data/course-gcti.ts:32`, y de las diez preguntas de s2m2,
  `src/data/s2.ts:390-520`); las tarjetas llevan `"objective": "Intrusion Analysis"` e insignia «GCTI» · adversario
  **GLASS VIPER** (`src/data/course-gcti.ts:36`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V3, V7 y V13
  (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`, `video/diamond-e7/narration.json:6`,
  `video/kill-chain-eslabon/narration.json`) · música de V4 a V9 (`Go On Going - Stayloose.mp3`). No hace falta voz ni
  efecto nuevos.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "gcti"`, `"adversary": "GLASS VIPER"`, `"lesson": "s2m2"`, la
  música de arriba y `"tags"`: «Courses of Action», «matriz de cursos de acción», «Cyber Kill Chain», «análisis de
  intrusiones», «intrusion analysis», «intelligence gain loss», «respuesta a incidentes», «threat intelligence»,
  «inteligencia de amenazas», «GCTI». Título de YouTube: «Courses of Action: ¿cortas o miras? | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500. En s05 el
  mensaje abre la escena y la pregunta llega unos segmentos después (el validador no deja los dos en el mismo segmento; V9, s08).
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y tres momentos con sonidos de la
  biblioteca que ya usan otros vídeos: `alarm` («alarm», la alarma de Detect), `deny` («block», la persiana que se echa) y
  `visible` («error», la celda marcada que gasta visibilidad).
- **Léxico nuevo** (formas propuestas; se confirman en la audición de Lidia, porque el léxico de verificación acepta lo
  que ella diga): `Discover` («discóver»), `Detect` («ditéct»), `Deny` («dinái»), `Disrupt` («disrópt»), `Degrade`
  («digréid»), `sinkhole` («sinkjol»). `Deceive` y `Destroy` solo salen en pantalla.
- **Duración:** suma de `s` **218 s** (como V7, V8 y V15); `wordBudget` a 2,7 palabras/s: 49, 103, 124, 92, 157 y 65 (590
  palabras). El guion se queda en **unas 550**, por debajo del presupuesto, porque lleva dos mensajes (unos 4–5 s cada
  uno entre la espera y la voz del adversario) y una pregunta de 4,5 s. Estimado de `build-timeline --estimate` ~4:10–4:15;
  con el ritmo de Lidia (V8 grabó al 92 %, V15 se espera al 93 %), **~3:50–3:55** renderizados. Dentro de 190–260. No se
  rellena. La suma predice mal (V5 salió a 0,89 veces y V4 a 1,22), así que el primer borrador se mide por los dos lados.
  Si el estimado pasa de ~255 s, se recorta en este orden: primero, en s04, la frase del ejemplo que falla (pasa a la
  pantalla); después, en s02, el ejemplo de Detect (se queda solo en pantalla); después, la frase de puente con V13 de s05; la rama de
  «si ya se llevan lo crítico» de s05 no se recorta nunca, porque es s2m2q8. Si baja de ~195 s, se alarga s03, leyendo
  la fila de Installation.
- **Inserción:** en `src/data/s2.ts`, lección s2m2, **después del tercer check** («Quarantining a host while its implant
  is actively beaconing…», `:379-388`), como último bloque de la lección y justo antes del `quiz` (`:390`), como bloque
  `youtube`:
  `{ t: 'video', title: 'Courses of Action: ¿cortas o miras?', youtube: '<id>', poster: 'videos/coa-precios-poster.png', transcript: 'videos/coa-precios-transcript.txt' }`.
  Como V9 en s4m3 y V13 en s2m1: el orden queda lección, checks, vídeo y laboratorio, porque el vídeo resume la lección
  entera (los verbos, la matriz y el precio) y acaba mandando al Lab 2C. Descartado ponerlo antes de los checks, como V3,
  V7 y V15: el primer check es literalmente la pregunta del sinkhole (`:355-367`) y la pregunta del vídeo la
  contestaría. Todo lo que enseña ya lo ha presentado la lección antes de ese punto (tabla `:285-294`, nota de examen
  `:297-301`, resiliencia `:303-305`, intelligence gain/loss `:306-315`, matriz `:316-353`). Se fija en la suite
  `lesson videos` de `src/data/content.test.ts` (`:267-296`), junto a los demás.
- **Lo que se lee no se deletrea:** los dominios (`update-svc-cdn.com`, `cdn-sync-status.example`), los nombres de
  regla y de política y los nombres de los verbos en pantalla van escritos; la voz dice «el servidor del atacante»,
  «el dominio del correo», «la regla que avisa». Los **nombres de los siete verbos se dicen en voz** (son términos de
  examen) pero solo los que el vídeo usa (Discover, Detect, Deny, Disrupt, Degrade). Ninguna otra excepción. La voz no
  nombra VELVET CICADA: dice «el atacante» o GLASS VIPER, nombre de seguimiento del implante y de quien lo usa, como en V3.
  La voz dice «tu visibilidad» y nunca «el hilo» (en la lección «quema el hilo», `:342`; «hilo» es el activity thread de
  V3 y V14).
- **Enfoque («cortar o mirar»):** el equipo de respuesta de Meridian (el IR, rol que ya existe en la lección,
  `src/data/s5.ts:66`; sin persona) le pregunta a la analista qué se puede hacer, ahora que se sabe en qué paso va la
  intrusión (el final de V13). La analista monta la matriz de la lección, la de Meridian para esta intrusión (extracto
  de trabajo), y la lee como un menú con precios. Primero los dos pares de verbos que más se confunden, cada uno con
  una imagen; después la matriz entera por filas, con su lección de resiliencia; y al final la decisión que de verdad
  cuesta: el C2 está a la vista y hay dos caminos, cortarlo o seguir mirando. GLASS VIPER provoca dos veces y la
  narradora le da la razón en el dato y se la quita en la conclusión. **El vídeo no dice qué decide Meridian, ni cuándo.**
  Una frase sitúa a quien no ha visto nada: eres la analista de inteligencia de Meridian, una aeroespacial, con una
  intrusión delante.

**Conceptos (3) y su imagen:**

Una sola imagen para todo el vídeo, con un detalle distinto en cada concepto: **la tienda del barrio** y sus medidas. **Regla
de la imagen (revisión del 2026-10-08): un gesto, un verbo, y cada objeto tiene una sola función.** Discover es la cinta
grabada de ayer (el archivo); Detect, la alarma y la cámara en directo (concepto 1); Deny, la persiana que se echa antes de
que entre alguien; Disrupt, sacar a alguien en plena faena (concepto 1). La puerta con cerradura, alarma, cámara en directo y
vigilante en vez de solo cerradura (concepto 2). Para el C2 (concepto 3) no se reutiliza ningún gesto de los anteriores: el
sospechoso habla por un walkie con su jefe; el sinkhole es que el walkie no conteste a nadie (Deny: ninguna llamada futura
llega a ninguna parte), y Detect más Degrade es dejarle hablar por una línea ruidosa y escuchar. Nunca «echar» ni «la
persiana» para el C2. No es la casa ni el ladrón de V13, ni la cocina de V9, ni el coche de V15.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Los dos pares que se confunden (nota de examen, `src/data/s2.ts:297-301`). **Discover** mira hacia atrás: busca en lo que ya guardas. **Detect** mira hacia delante: una alerta que salta cuando vuelva a ocurrir (la celda de Installation: alerta de `schtasks /create` fuera del inventario aprobado). **Deny** impide que la acción funcione (política que no deja a `explorer` crear procesos PowerShell); **Disrupt** corta lo que ya está en marcha (aislar el host en cuanto se crea la tarea). Una alarma sola no para a nadie (V13 ya lo decía en su s07; s2m2q1, q5 y q9, checks 2 y 3) | La tienda: la cinta grabada de ayer, que se rebobina (Discover), y la alarma con la cámara en directo (Detect); la persiana echada antes de que entre alguien (Deny) y sacar a alguien en plena faena (Disrupt) | «Discover mira atrás; Detect avisa hacia delante» · «Deny: no llega a funcionar; Disrupt: lo cortas en curso» |
| 2 | La matriz se lee por filas. Fases en filas (las cinco que normalmente tienes a tu alcance: faltan Reconnaissance y Weaponization), acciones en columnas, una acción concreta en cada celda, no una categoría. **Una fase con una sola celda poblada es un punto único de fallo**: si ese control falla o se esquiva, la fase queda sin oposición; con dos o tres celdas complementarias, pasivas y activas, la fase sobrevive al fallo de una (si una falla, otra avisa o atrapa; `src/data/s2.ts:303-305,352`; s2m2q6 y q7). Discover y Destroy no ocupan celda en este extracto | La puerta de la tienda con cerradura, alarma, cámara en directo y vigilante; con solo la cerradura, si falla, la puerta queda abierta | «Una sola celda por fase es un punto único de fallo» |
| 3 | **Intelligence gain/loss**: cada acción visible (`[!]`) le enseña al atacante lo que sabes y puede hacerle rotar su infraestructura, y tú pierdes visibilidad futura. El sinkhole del C2 es Deny: no mata la llamada de hoy, hace que las siguientes no lleguen a ninguna parte. Es lo más contundente y lo más caro; Detect más Degrade deja ver su operación con menos ruido (se parece más a una red lenta que a un bloqueo). Mirar vale mientras lo valioso esté protegido; **si ya se llevan lo crítico, al revés: contener ahora, recoger después** (s2m2q4 y q8). La decisión final no es del SOC, es una decisión de riesgo del negocio, informada por tu análisis (`:306-315,352`) | El sospechoso habla por un walkie con su jefe. Si haces que el walkie no conteste a nadie, mañana cambia de walkie y tú vuelves a empezar a ciegas; si lo dejas hablar por una línea ruidosa con la caja fuerte cerrada, te enteras de con quién habla y qué busca; si ya está vaciando la caja, se le corta el walkie y se asegura la tienda | «Intelligence gain/loss: lo visible avisa al atacante» |

**Escenas:** seis, en tres capítulos (Los verbos · Las celdas y su precio · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Qué hacemos con esto» | I Los verbos | 18 | La fila de pasos de la intrusión, en pequeño y atenuada (Delivery, Exploitation, Installation, Command & Control, Actions on Objectives), con una marca en C2: «llama a casa cada minuto» (sin ficha de alerta, sin fecha ni hora). Tira de contexto: «Meridian Dynamics · aeroespacial · tú, su analista de inteligencia» y, debajo, «equipo de respuesta: ¿qué hacemos con esto?». Título «Courses of Action» con «la matriz de decisiones» debajo, antes de los 8 s. La promesa en tres chips: «los verbos que se confunden · una matriz con huecos · cuánto cuesta cada acción» | La promesa en los primeros 10 s y el puente con V13 en una frase (ya sabes en qué paso va; ahora, qué haces y a qué precio) · `chain, ask, title, promise` |
| s02-atras «Atrás y adelante» | I | 38 | La tienda del barrio en alzado: una cinta grabada, una alarma con su cámara en directo y una persiana. La cinta de ayer se rebobina y se rotula DISCOVER, «mirar hacia atrás lo que ya pasó» (sin ejemplo ni hash). La alarma y la cámara en directo, desde ahora: DETECT, «avisar cuando vuelva a ocurrir», con un solo ejemplo, la celda de la matriz «alerta: schtasks /create fuera del inventario aprobado». Una línea de tiempo con un «hoy» en medio y dos conectores dibujados, uno hacia atrás y otro hacia delante. La tarjeta, con la línea ya quieta | Discover mira lo que ya pasó; Detect, lo que pase desde ahora · `shop, discover, tape, detect, alarm, live, example-s, pair` |
| s03-impedir «Impedir o cortar» | I | 46 | Mensaje interceptado. Respuesta: la alarma de s02 suena y la persiana sigue arriba (una alarma sola no para nada). Entra la matriz de la lección con su título «Matriz Courses of Action · extracto de trabajo (ficticia)»: cinco filas y las acciones que usa como columnas, que se encienden al nombrarse; sin Reconnaissance ni Weaponization, con «casi nunca a tu alcance». Se resaltan dos celdas: **Deny** de Exploitation, «política ASR: explorer no puede crear procesos PowerShell», con la persiana echada antes de que entre; y **Disrupt** de Installation, «aislamiento automático del host al crearse la tarea», con alguien sacado a la calle en plena faena. Rótulos: DENY «no llega a funcionar» y DISRUPT «lo cortas en curso». La tarjeta. Cierre del capítulo con el «o sea, que…»: «Discover y Detect miran · Deny y Disrupt paran» | Una alarma avisa, no para; Deny no deja que funcione y Disrupt corta lo que ya está en marcha · `reply-alarm, matrix, not-recon, deny, shutter, disrupt, inside, pair-ii, wrap-i` · **intercept** |
| s04-fase «Fase por fase» | II Las celdas y su precio | 34 | La matriz entera, con el recuento de celdas de cada fila (Delivery 3, Exploitation 2, Installation 2, C2 3, Actions on Objectives 3) y la nota «cada fila es una fase». Ejemplo de qué pasa con una sola celda: la fila de Delivery se queda con solo «bloquear el dominio del correo en el gateway»; llega un dominio que no está en la lista, el control falla y la fila queda en blanco: «la fase, desprotegida». Después vuelve a poblarse con las otras dos celdas de su fila (Detect y Deceive, esta atenuada), «si una falla, otra avisa o atrapa» (el correo habrá entrado, pero la fase no está sola). La tarjeta | Una fase con una celda es un punto único de fallo; con varias celdas complementarias, la fase sobrevive al fallo de una · `rows, counts, single, fails, unopposed, back, many` |
| s05-caminos «Dos caminos para el C2» | II | 58 | Mensaje interceptado. Respuesta: se amplía la fila de C2 con la leyenda «[!] = acción visible para el actor»: Detect, «anomalía: beacon TLS periódico hacia un dominio joven»; Deny, «sinkhole de `update-svc-cdn.com`», con [!] y «el actor lo sabrá en minutos»; Degrade, «throttling del egress hacia el C2». En voz, una frase entre la aparición de la celda y la pregunta: «el sinkhole no mata la llamada de hoy, hace que las siguientes no lleguen a ninguna parte: eso es Deny». La viñeta del walkie: que no conteste a nadie, o dejarle hablar por una línea ruidosa con la caja fuerte cerrada. Una frase de puente con V13: «ya no estás a tiempo de impedir los pasos de antes; lo que decides es qué haces con el que queda». Chips: «Supón que todavía no han sacado nada» y «Supón que lo importante está a salvo». Pregunta para pensar, con las dos opciones señaladas (la celda Deny del sinkhole y el par Detect más Degrade) y sin ninguna etiqueta de coste. Respuesta: se marca Detect más Degrade, «ves su operación, avisas menos», con «mientras lo valioso esté protegido». Sobre la fila de Actions on Objectives se enciende una alarma y la elegida pasa a ser la celda Deny del sinkhole (la fila de C2 sigue ampliada, para que nadie busque un Deny en Actions on Objectives): «si ya se llevan lo crítico: contener ahora, recoger después». Rótulo: «la decisión final es del negocio, no del SOC · tú pones los precios sobre la mesa». La tarjeta. Cierre del capítulo | Cada acción visible gasta visibilidad; mirar vale mientras lo valioso esté a salvo y se corta ya si se están llevando lo crítico; decide el negocio · `reply-move, row-c2, visible, sinkhole-deny, walkie, supose, answer, watch, flip, business, wrap-ii` · **intercept** · **think** |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas, cada una con su viñeta en miniatura (la cinta y la alarma, la fila con una sola celda, el walkie); tarjeta final Alertópolis: «Tu turno: Lab 2C · Courses of Action» | Reflejos · `recap, rule-1, rule-2, rule-3, lab2c, endcard` |

- **Tarjetas de examen** (dominio Intrusion Analysis), una por escena de s02 a s05, ninguna en s01 ni en el cierre. Cada una
  espera al final de su frase y lleva ~5 s de escena detrás (la de s03 y la de s05 llevan detrás el «o sea, que…» que
  cierra su capítulo):
  - «Discover mira atrás; Detect avisa hacia delante» (s02) (47)
  - «Deny: no llega a funcionar; Disrupt: lo cortas en curso» (s03) (55)
  - «Una sola celda por fase es un punto único de fallo» (s04) (50)
  - «Intelligence gain/loss: lo visible avisa al atacante» (s05) (52; sale después de la respuesta a la pregunta)
- **Pregunta para pensar:** «Nada robado y lo crítico a salvo: ¿cortas?» (s05) (42; `holdMs` 4500). Las dos condiciones de la
  lección («mientras proteges los activos», `src/data/s2.ts:309`; s2m2q8) van dentro de la propia pregunta, y se dicen en voz
  como una suposición («supón que todavía no han sacado nada y que lo importante está a salvo»), no como el estado de
  Meridian. Respuesta: no cortes; sigue mirando, con Detect y Degrade, porque cada celda visible gasta visibilidad; y si
  empiezan a salir los datos críticos, se corta ya (s2m2q4 y q8).
  Quien decide es el negocio. El título de la escena («Dos caminos para el C2») no da la respuesta.
- **Mensajes interceptados** (GLASS VIPER, uno en los capítulos I y II; ninguno en el cierre; registro de V3, V7 y V13:
  tutea, dos frases cortas, ironía en la segunda, sin marcar su género y sin decir «analista», que es de HOLLOW LANTERN y
  PAPER CRANE):
  - s03 (cap. I): «Ponme todas las alarmas que quieras. Para pararme ya habrá tiempo.» (66; sin la fórmula «Tú + imperativo» de V13). El error que corrige la narradora: creer que
    detectar ya es defender. La voz, más o menos así: «Tiene razón en una cosa: una alarma avisa. Pero una alarma sola no
    para a nadie. Para parar hay dos verbos…» y entra la matriz. Distinto del tercer mensaje de V13 («Tú vigila tus
    planos»): aquel era dónde mirar; este es qué haces cuando suena.
  - s05 (cap. II): «Córtame ya. Me mudo en cinco minutos y vuelves a empezar.» (57). El error: que cortar ya es siempre lo
    correcto. La voz: «Cortarlo ya es lo más contundente, sí. Y a él le viene bien: si lo cortas hoy, se muda, y tú pierdes
    lo que aún podías ver. Te lo pide para que gastes tu visibilidad.» (es un cebo, como el «Bloquea mi hash» de V7 y el «Bloquea esos dos» de V15: la respuesta lo dice, y no pasa de ahí) Nunca «bloquear no sirve» (V15: «Bloquearlos sigue valiendo»): cortar sirve y tiene un
    precio, y si ya se llevan lo crítico se corta. No repite el argumento de V7 (lo que le cuesta cambiar a él): aquí es
    lo que cuesta a quien corta. «Cinco minutos» es el ejemplo de la lección (`src/data/s2.ts:314`).
- **Cierre:** tres reglas y una sola tarea.
  1. Discover mira atrás y Detect mira hacia delante; Deny no deja que funcione y Disrupt corta lo que ya está en marcha. Una
     alarma sola no para nada.
  2. Una fase con una sola celda es un punto único de fallo: varias medidas por fase, pasivas y activas.
  3. Cada acción visible tiene un precio: ponlo sobre la mesa. Y si ya se están llevando lo crítico, corta primero y mira
     después.

  Tarea: el Lab 2C (ocho medidas por clasificar), que practica la clasificación, que el vídeo no hace.

**Se queda fuera** (y dónde está):
- La tabla completa de siete verbos con sus definiciones y ejemplos (`src/data/s2.ts:285-294`): no sale en
  pantalla (solo la imagen de la cinta y la alarma y un ejemplo de Detect), y la voz nombra solo los verbos que usa.
- **Deceive, Degrade y Destroy como definiciones** (s2m2q2, q3, q5 y q10): Deceive y Degrade salen en celdas de la matriz,
  sin definir; la voz dice la idea de Degrade antes de su nombre («frenar sin cortar», en s05, junto a «una red lenta»);
  **Destroy no sale** (el límite legal de q3 se queda en la lección). Discover y Destroy no ocupan celda
  en este extracto, y la pantalla lo dice en una tira.
- Las preguntas q1, q2, q3, q5, q9 y q10 (clasificar una medida): las practican el Lab 2C y el quiz.
- El ejemplo de la lección de «48 h» y «su horario de operación» (`:314`): la voz dice «un tiempo»; el horario de
  operación es terreno del Lab 4A y 4B.
- Cómo se priorizan las celdas de otra intrusión o quién las paga.
- La búsqueda de seis meses en DNS del segundo check (`:370-378`): el canon no da la retención del DNS interno de
  Meridian (V8), y la ficha no la fija.

**Laboratorios:**
- **Lab 2C** (`src/data/labs.ts:88-97,340-393`, clasifica 8 medidas en su acción): es la penalización L. **El vídeo enseña la
  matriz de la lección, que ya contiene seis de los ocho ítems** (el sinkhole como Deny, `labs.ts:368`; el aislamiento del
  host como Disrupt, `:373`; las celdas de limitar la salida y de planos señuelo, `:378,383`; y, si salen en pantalla, las
  otras dos), **sin añadir ninguno ni practicarlos**: no los lee como lista ni los clasifica. Solo se escapan el ítem 2 (DNS
  histórico) y el 8 (incautación legal). Para quitar peso, s02 no usa ejemplos del laboratorio (ni el hash en 90 días de EDR
  ni la regla Sigma del LNK) y el ejemplo de Detect es una celda que no es ítem. Lo que el vídeo da de más (el porqué de los
  pares, la lectura por filas, el precio) no lo practica el laboratorio. Por eso el Lab 2C es la tarea del final.
- **Lab 2A** (`:61-75`) y **Lab 2B** (`:77-86`): ni un evento del 2A (RAR, 650 MB, escaneo de la VPN, canal por la
  nube…), ni vértices del 2B.
- **Lab 3A, 3B y el final de la campaña:** nada.

**Canon nuevo que fija V22** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Sin fecha ni hora**, como V9 y V15. Es posterior a la reconstrucción de la cadena (V7 y V13) y no se ordena contra la
  cronología del registro. Ningún intervalo («48 horas»), ningún resultado y ninguna decisión: **la matriz de la lección es
  el menú de trabajo de la analista, no lo que Meridian tiene desplegado**, y el vídeo no dice si se corta el C2, se mira
  o se hace otra cosa.
- **El equipo de respuesta** (IR, sin persona) pregunta qué se puede hacer. Es el rol que la lección ya nombra
  (`src/data/s5.ts:66`; `src/data/s2.ts:421-434`); no se le da nombre ni postura (en la pregunta q4 el IR lead propone
  mirar, y aquí no propone nada).
- **La matriz de la lección con tres retoques en pantalla:** «hacia el C2» en lugar de «hacia la IP del C2» (la IP de
  `update-svc-cdn.com` es un alojamiento compartido con ~14.000 dominios de terceros, `src/data/s2.ts:585` y V3/V4), sin
  «quema el hilo» (se lee «el actor lo sabrá en minutos») y con la celda del buzón señuelo atenuada. Nada de esto cambia
  ninguna acción ni su celda. Si Lidia acepta los cambios de lección de las decisiones, la pantalla y el texto coinciden.
- **El «dominio que no está en la lista» de s04 es hipotético**: sin nombre, sin fecha y sin relación con ningún dominio del
  caso (el Lab 3A guarda un segundo dominio de phishing aún sin usar, `src/data/labs.ts:704-707`). No es un hecho de Meridian.
- **Dos mensajes nuevos de GLASS VIPER**, sin fecha, que pasan a ser canon de su voz: «Ponme todas las alarmas que quieras. Para
  pararme ya habrá tiempo.» y «Córtame ya. Me mudo en cinco minutos y vuelves a empezar.»
- **La imagen de la tienda** (cámara, alarma, persiana, vigilante, caja fuerte) es de la analogía, no del caso.
- Ninguna persona, fecha, equipo, hash ni IP nuevos. Sale `update-svc-cdn.com` (del C2, como en V3, V4 y la lección) y
  `cdn-sync-status.example` (del correo, como en V13 y la lección) solo como texto de las celdas de la matriz.

**No se toca:**
- **El dosier de BROKEN CHAIN** (`src/data/course-gcti.ts:40`): ni el PDB en ninguna forma, ni cuántas muestras hay, ni
  «VELVET CICADA ya tiene cara técnica».
- **E9 y el 7 de marzo**, ni «dos días» ni el último `last seen` de `update-svc-cdn.com` (V3, V4): el vídeo no dice
  cuándo ni si se corta el C2, ni que Meridian viera salir nada (registro §5, punto 7). La séptima fase queda como en
  V13: en el vídeo no hay ninguna prueba de ella.
- **El indicador propio de Meridian para `cdn-sync-status.example`** (V8; `src/data/s5.ts:596-607`) y cualquier cosa de la
  ola de abril: la celda de Delivery es un menú; no se dice que se haya bloqueado ni que no.
- **Las retenciones del CMF** (EDR 90 días, proxy 30; V8): solo sale «90 días de EDR», la cifra de la tabla de la lección,
  y sin ningún resultado.
- **Quién abrió el adjunto** (registro §5, punto 5): «RR. HH.» solo asoma en la celda del buzón señuelo, atenuada, y nunca
  junto a `ENG-WS-041`; ni equipo ni persona en ningún sitio. Ni el intervalo del beacon más allá de «cada minuto» (punto 3).
- **El Lab 2C**: sin clasificar ninguna medida del laboratorio ni mostrar su respuesta; **el Lab 2A**: ni un evento suyo.
- Ninguna acción ofensiva (Destroy): no se recomienda nada que un defensor privado no pueda hacer (s2m2q3).
- No se culpa a nadie: ni al SOC por no cortar ya ni al equipo de respuesta por preguntar. Mirar durante un tiempo es una
  decisión de riesgo, no un descuido.

**Comprobación de límites** (recuentos hechos con un script de Node, `check-limits.mjs`, no a ojo; perfil `capsula-yt`):
- Duración: suma 218 s (seis escenas: 18, 38, 46, 34, 58 y 24); estimado ~250 s; renderizado previsto ~230–235 s; ventana
  190–260. Sí.
- Capítulos: 3 (máximo 3). Sí.
- Conceptos clave: 3 (2–3), con como mucho dos tarjetas por concepto (2, 1 y 1). Sí.
- Tarjetas: 4 (3–5), una por escena de s02 a s05 y ninguna en s01 ni en s06, todas con `"objective": "Intrusion
  Analysis"`. Caracteres: 47, 55, 50 y 52 (máximo 58). Sí.
- Pregunta para pensar: 1, en s05; 42 caracteres (máximo 48); `holdMs` 4500 (mínimo 4000). Sí.
- Mensajes interceptados: 2 (1–2), en s03 (cap. I) y s05 (cap. II), uno por capítulo, ninguno en la escena final; 66 y
  57 caracteres (máximo 70); `holdMs` 3500 (2500–4500). Sí.
- `video.json` lleva `"adversary": "GLASS VIPER"`. Sí.
- Sin flechas, marcas de verificación, viñetas ni emoji (`FORBIDDEN_SYMBOLS` de
  `video/engine/scripts/lib/narration.mjs:23`) en tarjetas, pregunta, mensajes, rótulos nuevos y frases de voz de muestra;
  las flechas de tiempo de s02 se dibujan como conectores. Sí.
- Ningún identificador leído en voz (dominios, nombres de regla y de política solo en pantalla). Sí.
- `wordBudget` por escena: 49, 103, 124, 92, 157 y 65 (590 palabras); frases de voz de muestra de ≤ 22 palabras. El
  título de la escena de la pregunta no la destripa. Sí.

### V23 · s4m5 · Cápsula · «Atribución: ¿quién fue? Los tres niveles y las pistas falsas»

> Propuesta del 2026-10-08, con las opciones recomendadas ya elegidas; pendiente de que Lidia diga qué cambia. Tanda 4;
> rama prevista `video-atribucion-cuadro`, desde `main`. La versión vigente de escenas y guion será
> `video/atribucion-cuadro/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/atribucion-cuadro/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, están en
> `docs/reviews/2026-10-08-fichas-tanda4/decisiones-V22-V23.md` (apartado V23).
>
> **Es la secuela de dos promesas publicadas.** V3 dejó Adversary en UNKNOWN («UNKNOWN con un plan vale más que un nombre
> inventado», «el diamante no atribuye por sí solo», `video/diamond-e7/narration.json:157-159,351-353`) y la lección de V9
> (s4m3) manda aquí lo de las pruebas más fuertes que alguien podría plantar (`src/data/s4.ts:441`, «S4M5, PAPER CRANE»; V9
> lo dice en voz sin concretar, `video/ach-matriz/narration.json`, s08-03). V23 contesta a las dos: cuántas pruebas más pide
> poner un nombre y cuáles pesan. Ninguna fecha, ninguna atribución del caso
> y ninguna pista falsa sobre Meridian: la pared del dosier de HALL OF MIRRORS (`src/data/course-gcti.ts:78`) manda en todo
> el diseño.

- **Carpeta:** `atribucion-cuadro` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  GCTI **Analysis** (dominio del curso de S4, `src/data/course-gcti.ts:70`, y de las diez preguntas de s4m5,
  `src/data/s4.ts:1120-1269`); las tarjetas llevan `"objective": "Analysis"` e insignia «GCTI» · adversario **PAPER
  CRANE** (`src/data/course-gcti.ts:74-76`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario: **ya existe**, la de V9
  (`"adversaryVoice": { "voice": "sapi/Microsoft Laura", "rate": 0, "fx": "machine" }`, `video/ach-matriz/narration.json:11-15`)
  · música de V4 a V9 (`Go On Going - Stayloose.mp3`). No hace falta voz ni efecto nuevos.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "gcti"`, `"adversary": "PAPER CRANE"`, `"lesson": "s4m5"`, la
  música de arriba y `"tags"`: «atribución», «attribution», «false flag», «niveles de atribución», «intrusion set»,
  «operator», «sponsor», «análisis de inteligencia», «threat intelligence», «inteligencia de amenazas», «GCTI». Título de
  YouTube: «Atribución: ¿quién fue? Los tres niveles y las pistas falsas | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500. En s04
  el mensaje abre la escena y la pregunta llega más tarde (el validador no deja los dos en el mismo segmento).
- **Efectos (`sfx`):** los automáticos del motor y tres momentos con sonidos de la biblioteca que ya usan otros vídeos:
  `dark` («lock», el tercer nivel que queda a oscuras), `cheap` («glitch», la firma y la fecha que se pintan solas) y
  `note` («check», la nota del informe).
- **Léxico nuevo** (formas propuestas; se confirman en la audición de Lidia): `sponsor` («spónsor»), `operator`
  («óperéitor»), `customer` («cástomer»; V3 lo dice en voz, pero no está en su léxico), `false flag` («fols flag»), `intrusion set` («intrúshon set»),
  `HUMINT` («jiúmint»), `SIGINT` («sígint»), `opsec` («ópsec»). `PAPER`, `CRANE`, `CISO` y `UNKNOWN` ya están en los
  léxicos de V9 y V3.
- **Duración:** suma de `s` **218 s**; `wordBudget` a 2,7 palabras/s: 54, 140, 103, 130, 97 y 65 (589 palabras). El guion se
  queda en **unas 550**, por debajo del presupuesto, porque lleva dos mensajes (unos 4–5 s cada uno) y una pregunta de 4,5 s.
  Estimado de `build-timeline --estimate` ~4:10–4:15; con el ritmo de Lidia, **~3:50–3:55** renderizados. Dentro de
  190–260. No se rellena. La suma predice mal (V5 salió a 0,89 veces y V4 a 1,22), así que el primer borrador se mide por
  los dos lados. Si el estimado pasa de ~255 s, se recorta en este orden: primero, en s03, la fila del informe serio
  (pasa a pantalla); después, en s05, la frase de los seguros; la regla de «cada nivel pide otro tipo de evidencia» y la
  de lo barato frente a lo caro no se recortan. Si baja de ~195 s, se alarga s02 (la fila de Meridian en el primer nivel).
- **Inserción:** en `src/data/s4.ts`, lección s4m5, **después del último check** («For a private-sector defender, the MOST
  actionable attribution level is usually…», `:1099-1112`) y **antes del callout «Nota de examen»** (`:1114-1118`), como
  bloque `youtube`:
  `{ t: 'video', title: 'Atribución: ¿quién fue? Los tres niveles y las pistas falsas', youtube: '<id>', poster: 'videos/atribucion-cuadro-poster.png', transcript: 'videos/atribucion-cuadro-transcript.txt' }`.
  Como V6 en sp4m8 (después del check de MFA y antes de la nota de examen), V9 en s4m3 y V13 en s2m1: el orden queda
  lección, checks, vídeo y nota de examen, porque el vídeo resume la lección casi entera (los niveles, las pistas falsas y el
  valor de atribuir) y contesta dos de sus tres checks (la pista barata y el nivel más útil; el del STIX queda fuera).
  Descartado ponerlo antes de los checks, como V3 y V7: contestaría el segundo (strings en otro idioma) y el tercero antes de
  que se hagan. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:267-296`), junto a los demás.
- **Lo que se lee no se deletrea:** el vídeo casi no tiene identificadores. Los textos de los rótulos van en pantalla; la voz
  dice qué son («un informe serio», «un binario de ejemplo»). Los nombres de los niveles y términos de examen sí se dicen
  (máquina, operador, sponsor, false flag, intrusion set). La voz no nombra VELVET CICADA ni GLASS VIPER: dice «el
  atacante» o «el grupo que sigues»; en pantalla tampoco salen, porque la nota de s05 describe el grupo sin nombrarlo.
- **Enfoque («un nombre para el informe»):** el diamante del evento E7 dejó la esquina de Adversary en UNKNOWN (V3). Ahora
  que Meridian sabe cómo trabaja el atacante, el CISO (sin nombre, el de V9) quiere un nombre para el informe: «¿quién está
  detrás? ¿ponemos un país?». La analista no contesta con un nombre sino con una pregunta: ¿hasta dónde llega lo que tengo?
  Los tres niveles de la lección se explican con un cuadro (¿con qué se hizo, quién lo pintó, quién lo encargó?); la
  telemetría llega al primero y el tercero no deja rastro en tu red. PAPER CRANE, la célula que siembra pistas falsas
  (V9; también lo dice la sección, `src/data/course-gcti.ts:75-76`), empuja dos atajos, y la narradora los contesta con lo
  barato y lo caro de falsificar sobre un binario de ejemplo que no es el de Meridian. El cierre vuelve al CISO con lo que sí
  puedes escribir en el informe y lo que no, y con la pregunta del consejo de la lección: ¿qué decisión cambia con el nombre
  del país? **El vídeo no atribuye nada al caso: ni país, ni persona, ni confianza sobre quién.** Una frase sitúa a quien no
  ha visto nada: eres la analista de inteligencia de Meridian, una aeroespacial, y en el diamante del beacon del evento E7 la
  esquina de Adversary sigue sin nombre.

**Conceptos (3) y su imagen:**

Una sola imagen para todo el vídeo, con un detalle distinto en cada concepto: **atribuir un cuadro**, que es literalmente lo
que hace el mundo del arte («atribuido a»). Los tres niveles son tres preguntas sobre el cuadro, y los dibuja como tres
bandas del mismo lienzo, de abajo arriba, nunca como una escalera (la escalera es de V7). Lo barato de falsificar es la firma
y la fecha de la esquina; lo caro, el historial documentado año tras año. La cartela del museo («atribuido a…») es la
afirmación con su confianza. No es la casa ni el taller de V13 a V15, ni la carta de V8, ni la cocina de V9, ni la ropa y el
acento de V7.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | «¿Quién fue?» tiene tres respuestas de profundidad creciente (`src/data/s4.ts:983-1003`; s4m5q1). **Máquina / infraestructura**: qué equipos y herramientas actuaron; lo da tu telemetría, el malware y el C2; confianza alta. **Operador**: quién tecleó; lo regalan los errores humanos (una cuenta personal desde la infraestructura, un alias reutilizado) y los hábitos propios sostenidos durante años; lo alcanzan vendors con visibilidad global y años de seguimiento; confianza moderada. **Sponsor**: por cuenta de quién; hacen falta HUMINT, SIGINT, financiación y órdenes, registros legales y victimología plurianual alineada con intereses; gobiernos o fusión público-privada; confianza moderada, y solo con fuentes que tu red no tiene, siempre dicha con lenguaje estimativo explícito (el lenguaje estimativo es otro eje, no un grado de confianza). La victimología sola no basta para llegar a quién dirige. **Subir un nivel no pide más evidencia técnica, pide evidencia de otro tipo**; la técnica sola rara vez alcanza el sponsor, y no es falta de habilidad sino de acceso a ese tipo de prueba, por eso un informe serio se detiene en el intrusion set con solapamientos a nivel de operador (s4m5q2, q8 y q9). Ya lo dibujó V3: el vértice Adversary guarda al operator, que teclea, y al customer, que encarga y se queda el botín (`src/data/s2.ts:557`) | Un cuadro en un caballete: ¿con qué se hizo? (el lienzo y los pigmentos), ¿quién lo pintó? (la mano, con sus descuidos: la huella en el barniz) y ¿quién lo encargó y lo pagó? (el contrato, que no está en el cuadro sino en un archivo) | «Cada nivel pide evidencia de otro tipo, no solo más» · «Sponsor: la telemetría sola rara vez basta» |
| 2 | Lo barato y lo caro de falsificar. Los false flags atacan la evidencia barata: strings o idioma y compile times o horario, triviales de falsificar y de muy bajo peso aislados; tooling de otro grupo, fácil si es público o robado, de peso bajo; en cambio la victimología sostenida alineada con intereses concretos es cara de sostener (peso medio-alto) y el tradecraft estructural de años con errores de opsec es muy caro de falsificar (peso alto, en agregado). Caro no es imposible: V9 enseña que hasta la prueba más fuerte puede plantarse. Barato no es irrelevante: cuenta solo dentro de un cuerpo grande y coherente. El antídoto es el de V9: ACH con sensibilidad a la decepción, o sea, ¿qué pasa con mi conclusión si esta pista es un señuelo? (`src/data/s4.ts:1067-1082`; s4m5q3 y q5, check de `:1084-1097`) | La firma y la fecha de la esquina del cuadro, que un falsificador pinta en un minuto, frente a la procedencia documentada año tras año, que no se inventa de golpe | «False flag: ataca la evidencia barata de falsificar» |
| 3 | ¿Qué decisión cambia con el nombre? La atribución es inteligencia y existe para servir a una decisión; sin decisión, no hay requisito (s4m5q4). Para defender, lo más útil es el nivel del grupo: cómo trabaja y qué busca (check de `:1099-1112`); el país importa a gobiernos (respuesta diplomática o legal), seguros y decisiones geopolíticas de negocio (`:1008`). Si afirmas algo, viaja como afirmación analítica con su confianza, no como etiqueta (`:1050`; s4m5q10). Una atribución de un gobierno es una fuente más, con su base y su confianza (s4m5q6), no una verdad de partida | La cartela del museo: «atribuido a…» es una afirmación con su grado de seguridad. Quien necesita la cartela es quien va a vender, asegurar o exponer el cuadro; quien solo tiene que arreglar la puerta por la que entraron no la necesita para decidir | «Antes de atribuir: ¿qué decisión cambia con el nombre?» |

**Escenas:** seis, en tres capítulos (Los niveles · Pistas y decisión · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Un nombre para el informe» | I Los niveles | 20 | El diamante del evento E7 (el de V3), en pequeño a un lado, con la esquina «Adversary · UNKNOWN» encendida y el resto atenuado. Al otro lado, la tira del CISO, la misma de V9: «CISO» y «¿Quién está detrás? ¿Ponemos un país en el informe?». Título «Atribución: ¿quién fue?» con «tres niveles, pistas falsas y cuándo vale la pena» debajo, antes de los 10 s. La promesa en tres chips: «hasta dónde puedes llegar · qué pista pesa de verdad · si hace falta un nombre» | La promesa en los primeros 10 s y el puente con V3 en una frase (el diamante dejó Adversary en UNKNOWN y el CISO quiere un nombre) · `diamond, ciso, title, promise` |
| s02-niveles «Tres preguntas sobre un cuadro» | I | 52 | Un cuadro en un caballete, con su firma en una esquina. Tres preguntas se encienden una a una y cada una abre su banda del lienzo, de abajo arriba, rotulada: «¿con qué se hizo?» (lienzo y pigmentos), MÁQUINA / INFRAESTRUCTURA, «qué equipos y herramientas actuaron», con la evidencia de la lección, «tu telemetría, el malware, el C2» (confianza «alta»), y un chip «tu caso: el programa y su servidor»; «¿quién lo pintó?» (la mano, una huella en el barniz), OPERADOR, «quién tecleó», con «errores humanos: una cuenta personal desde la infraestructura, un alias reutilizado, hábitos propios años seguidos» (confianza «moderada»); «¿quién lo encargó y lo pagó?» (un contrato guardado fuera del cuadro), SPONSOR, «por cuenta de quién», con «dinero, órdenes, registros legales, años de victimología alineada con intereses» (confianza «moderada, y solo con fuentes que tu red no tiene»). Un chip hacia el diamante pequeño: «Capability + Infrastructure = máquina · Adversary = operator + customer». Tira: «subir un nivel pide evidencia de otro tipo, no más de lo mismo». La tarjeta | Tres niveles y cada uno pide otro tipo de evidencia; lo que tienes de Meridian es del primero · `canvas, machine, ours, hand, operator, slips, commission, sponsor, diamond, other-kind` |
| s03-techo «Hasta dónde llega lo que ves» | I | 38 | Mensaje interceptado. Respuesta: las tres bandas como un muro iluminado por un foco, la telemetría: ilumina del todo la primera, apenas la segunda y deja a oscuras la tercera, con «no deja rastro en tu red». En una ficha genérica, «así habla un informe serio: se detiene donde acaba su evidencia»: «[nombre del conjunto] · solapamiento a nivel de operador con actividad anterior · confianza moderada» y, debajo, «país: —». La tarjeta. Cierre del capítulo con el «o sea, que…» | Sponsor pide fuentes que tu red no tiene (HUMINT, SIGINT, dinero, registros legales); quien se para en el intrusion set no es débil, es riguroso · `reply-name, wall, beam, dark, vendor, ceiling, wrap-i` · **intercept** |
| s04-binario «Un binario sobre la mesa» | II Pistas y decisión | 48 | Mensaje interceptado, que abre la escena; el binario de ejemplo ya está sobre la mesa, con su rótulo «Ejemplo de la lección · no es el caso de Meridian», antes de que hable el mensaje, y la voz no dice que PAPER CRANE siembre nada mientras las pistas están a la vista. Respuesta corta: «pues vamos a ver cuánto dice». El binario lleva dos pistas: «textos en otro idioma» y «horas de compilación de una jornada de oficina concreta». Pregunta para pensar con las dos a la vista. Respuesta: en el cuadro, la firma y la fecha de la esquina; una mano las pinta en un minuto. La tabla de la lección se rellena fila a fila (evidencia · falsificable · peso): idioma y horario, triviales y de muy bajo peso; tooling de otro grupo, fácil y bajo; y, en contraste, «objetivos sostenidos durante años» (peso medio-alto) y «tradecraft de años con errores de opsec» (peso alto, en agregado), caros de sostener. Una pregunta final, la de V9: «si esta pista fuera un señuelo, ¿cambia tu conclusión?». La tarjeta | Lo barato de falsificar pesa poco aislado; lo caro pesa más; la pregunta de sensibilidad protege de los señuelos · `reply-crane, sample, lang, hours, signature, cheap, costly, sensitivity` · **intercept** · **think** |
| s05-decision «El nombre y la decisión» | II | 36 | Vuelve la tira del CISO. Dos columnas: «a quién le sirve el país: gobiernos (respuesta diplomática o legal), seguros» y «qué cambia en tu defensa: detectar, cazar y proteger rara vez cambian con el país». La cartela del museo del cuadro, «atribuido a…», con «lo que afirmas lleva su confianza». Una nota de tres líneas, lo que sí puedes escribir en el informe: «cómo trabajan: lo ves en tu red» · «qué buscan: la propiedad intelectual de propulsión de Meridian» · «quién teclea: desconocido» · «para quién trabajan: tu red no tiene esa clase de prueba; el juicio se emite con su confianza y diciendo qué falta, no se calla». La tarjeta | La atribución sirve a una decisión; lo que afirmas, con su confianza; lo que no sabes, UNKNOWN · `ciso-again, who-needs, ours, label, note, unknown` |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas con su viñeta en miniatura (las tres bandas del cuadro, la firma de la esquina, la cartela); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección (s4m5)» | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (dominio Analysis), una por escena de s02 a s05, ninguna en s01 ni en el cierre. Cada una espera al final
  de su frase y lleva ~5 s de escena detrás (la de s03 lleva detrás el «o sea, que…» que cierra el capítulo):
  - «Cada nivel pide evidencia de otro tipo, no solo más» (s02) (51)
  - «Sponsor: la telemetría sola rara vez basta» (s03) (42)
  - «False flag: ataca la evidencia barata de falsificar» (s04) (51; sale después de la respuesta a la pregunta)
  - «Antes de atribuir: ¿qué decisión cambia con el nombre?» (s05) (54)
- **Pregunta para pensar:** «Idioma y horario: ¿bastan para un país?» (s04) (39; `holdMs` 4500; las dos pistas del binario de ejemplo siguen a la
  vista). Respuesta: no. Cualquiera falsifica un idioma y una hora de compilación en un minuto, y aislados pesan muy poco, así
  que no alcanzan para un país. Tampoco son irrelevantes: suman dentro de un cuerpo grande y coherente (el check de `:1084-1097`). El
  título de la escena («Un binario sobre la mesa») no da la respuesta.
- **Mensajes interceptados** (PAPER CRANE; tutea, dos frases cortas, ironía; empuja atajos de método, nunca una hipótesis, y no
  confiesa nada; dice «analista», como en V9):
  - s03 (cap. I): «Ponle un país al informe, analista. Todo consejo adora un nombre.» (65; «consejos» se oía como «avisos», y el canon dice «el consejo»). El error que corrige la
    narradora: poner un país porque vende, sin la evidencia que pide ese nivel. La voz, más o menos así: «Claro que lo propone
    quien se dedica a sembrar pistas falsas: un nombre apresurado le viene de perlas. Y un país es el nivel de arriba, el de
    quién encarga, y esa prueba no pasa por tu red.» Nada de PAPER CRANE sembrando nada en el caso de Meridian.
  - s04 (cap. II): «Con la primera pista que encaje ya tienes bastante. ¿Para qué más?» (66). El error: pararte en la primera
    pista que encaja. La voz abre sin contestar: «Pues vamos a ver cuánto da una pista fácil»; la respuesta llega después de la
    pregunta (lo barato pesa poco; busca lo caro, y pregúntate qué pasa si es un señuelo). Distinto de los tres de V9: aquel era
    fiarse de todo, contar lo que encaja y tirarlo todo por una prueba falsa; este es parar pronto.
- **Cierre:** tres reglas y una sola tarea.
  1. Máquina, operador y sponsor: cada nivel pide evidencia de otro tipo. Tu red llega a la máquina; el país rara vez sale solo
     de tu telemetría.
  2. Un idioma o una hora se falsifican en un minuto; años de objetivos y de rutina cuestan mucho más (caro no es imposible).
     Antes de fiarte de una pista, pregunta qué pasa con tu conclusión si fuera un señuelo.
  3. Antes de poner un nombre, ¿qué decisión cambia? Y si lo pones, con su confianza.

  Tarea: las diez preguntas de la lección s4m5. La q7 (campaign frente a intrusion set) toca lo que el vídeo deja fuera, y la q10
  (la atribución como afirmación con su confianza dentro de STIX) solo en la idea: el objeto STIX queda fuera. Ningún laboratorio de S4 practica la atribución.

**Se queda fuera** (y dónde está):
- **Campaign frente a intrusion set y el modelo STIX con `attributed-to` y su `confidence`** (`src/data/s4.ts:1010-1051`,
  check de `:1052-1066`, s4m5q7 y el objeto STIX de q10; la idea de q10, que la atribución viaja con su confianza, sí está en s05): pediría enseñar el JSON con el `intrusion-set` llamado «GLASS VIPER», la campaña
  «PO-REVISION phishing wave» y `confidence: 75`. Choca con la lectura del registro (§5, punto 9: V8 muestra a GLASS VIPER
  como el loader y a VELVET CICADA como el intrusion set) y V8 y V14 dejaron fuera la campaña; el `75` caería en «alto» en la
  escala None/Low/Med/High de STIX 2.1 (de memoria, sin comprobar), frente a la «confianza media» con la que la propia
  lección describe el ejemplo (`:1050`). Se queda en la lección y en las preguntas, y es una segunda parte posible si se resuelve el punto 9.
- Los casos históricos de atribución (APT1, Sony, DNC, `src/data/s5.ts:822-901`) y la escala de confianza y probabilidad de
  ICD 203 (s5m2): son de S5.
- Cluster-A y Cluster-B (`src/data/s4.ts:729-744`): son de s4m4.
- Las atribuciones de un gobierno como fuente (s4m5q6): una línea como mucho en s05, sin tarjeta.
- Los nombres de personas y el nivel «threat-actor» de STIX (`:1050`).
- La tabla de ejemplos de false flags más allá de las cinco filas de la lección.

**Laboratorios:** ningún laboratorio de S4 practica la atribución, así que la tarea final son las preguntas de la lección. Cuatro
precauciones.
- **Lab 4A** (`src/data/labs.ts:137-146,447-501`): ninguna de sus ocho frases. En particular, ni el ancla en un informe que decía
  un país, ni las horas de compilación en un huso con el país detrás, ni «lo ha atribuido BigVendorCo» (`:461,481,486`). El vídeo no
  nombra ningún país, ni usa «UTC+8».
- **Lab 4B** (`:153-162,862-930`): ni sus ocho pruebas, ni el horario, ni el certificado de E4. El vídeo no dice qué pruebas del
  caso son plantables.
- **Lab 5B, hallazgo 2** (`:1056-1076`): «VELVET CICADA opera por cuenta de un estado extranjero» con solo victimología,
  horario e infraestructura se valora con confianza baja. El vídeo no valora ninguna afirmación de sponsor de Meridian ni la
  entrega por adelantado: la confianza que sale (alta, media, moderada) es la de la tabla de la lección y la de la ficha genérica
  de un informe, nunca la de un juicio del caso.
- **Lab 3A, 3B y el final de la campaña:** nada.

**Canon nuevo que fija V23** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Sin fecha ni hora**, como V9 y V15. No se ordena contra la cronología del registro.
- **El CISO** (sin nombre, el de V9) pregunta quién está detrás y si se pone un país en el informe. Es una pregunta, no una
  decisión: el vídeo no dice que el informe lleve o no un país más allá de lo que recomienda la analista.
- **Meridian, en los tres niveles:** del primero, tiene el programa y su servidor (V3, V4; el certificado no sale aquí, para no acercarlo a la prueba plantable de V9); en el diamante,
  Adversary sigue en UNKNOWN y el customer, sin conocerse. La nota de s05 dice que quién teclea es «desconocido» y que, para
  quién trabajan, tu red no tiene esa clase de prueba y el juicio se emite con su confianza y diciendo qué falta, no se calla; y
  que el país rara vez cambia las decisiones de defensa. El sponsor no se deja en «desconocido» a secas: el Lab 5B califica
  de erróneo no emitir el juicio (`src/data/labs.ts:1071-1074`) y la lección dice que los vendors serios lo emiten «con
  confianza explícita y matizada» (`src/data/s4.ts:1002`). Tampoco se adelanta la confianza que da el laboratorio. No se afirma nada de VELVET CICADA ni de GLASS VIPER.
- **Dos mensajes nuevos de PAPER CRANE**, sin fecha, que pasan a ser canon de su voz: «Ponle un país al informe, analista. Todo
  consejo adora un nombre.» y «Con la primera pista que encaje ya tienes bastante. ¿Para qué más?» Ninguno confiesa nada.
- **El binario de ejemplo** de s04 es de la lección, no del caso: lleva el rótulo «Ejemplo de la lección · no es el caso de
  Meridian» y no se relaciona con ninguna muestra de Meridian ni con el hash `9f3a...e1`.
- **La ficha del informe serio** de s03 (`[nombre del conjunto] · solapamiento a nivel de operador…`) es genérica: no
  existe ningún informe de ningún proveedor sobre Meridian.
- **La imagen del cuadro** (lienzo, mano, encargo, firma de la esquina, procedencia, cartela) es de la analogía, no del caso.
- Ninguna persona, fecha, equipo, hash ni IP nuevos.

**No se toca:**
- **El dosier de HALL OF MIRRORS** (`src/data/course-gcti.ts:78`): ni strings en cirílico ni horarios falsos, ni «PAPER CRANE
  los plantó», ni «espionaje industrial sistemático». Las dos pistas de s04 son un ejemplo etiquetado y sin país, y ningún
  mensaje habla de lo que PAPER CRANE haya sembrado. Tampoco se dice que el binario o las pruebas de Meridian sean señuelos.
- **El dosier de BROKEN CHAIN y el de DEEP WELL** (`src/data/course-gcti.ts:40,59`): ni el PDB, ni `kazuo.tanji@`, ni «una
  sola organización detrás de todas las campañas». El correo de registro no se usa como candidato a operador; la voz solo
  nombra el tipo de descuido (una cuenta personal, un alias reutilizado), y el único correo de registro que existe es el
  pivote de V3 y V4, sin identificar a nadie.
- **Lab 4A, 4B y 5B hallazgo 2:** ver «Laboratorios». Ningún país, y ni «Rusia», «Moscú», «China» ni «UTC+8».
- **El indicador y el grafo STIX** (campaña, intrusion set, `attributed-to`) y el punto 9 de §5.
- **«Entra por proveedores»** del callout de `src/data/s4.ts:1008` (registro §5, punto 4): el vídeo no cita esa frase; la
  nota de s05 dice solo «cómo trabajan» y «qué buscan». El vector de Meridian queda como en V13: el correo de s2m1.
- **Los casos reales** de S5 y los nombres de grupos reales.
- **El E4 de V9 y el certificado:** no se dice cuál de las pruebas del caso es plantable.
- **Cluster-A y Cluster-B.**
- No se culpa a nadie: ni al CISO por pedir un nombre ni a la sala por querer uno. Pedir un nombre es normal; el vídeo
  enseña a decir hasta dónde se puede llegar.

**Comprobación de límites** (recuentos hechos con un script de Node, `check-limits.mjs`, no a ojo; perfil `capsula-yt`):
- Duración: suma 218 s (seis escenas: 20, 52, 38, 48, 36 y 24); estimado ~250 s; renderizado previsto ~230–235 s; ventana
  190–260. Sí.
- Capítulos: 3 (máximo 3). Sí.
- Conceptos clave: 3 (2–3), con como mucho dos tarjetas por concepto (2, 1 y 1). Sí.
- Tarjetas: 4 (3–5), una por escena de s02 a s05 y ninguna en s01 ni en s06, todas con `"objective": "Analysis"`. Caracteres:
  51, 42, 51 y 54 (máximo 58). Sí.
- Pregunta para pensar: 1, en s04; 39 caracteres (máximo 48); `holdMs` 4500 (mínimo 4000); es un sí o no, no una palabra. Sí.
- Mensajes interceptados: 2 (1–2), en s03 (cap. I) y s04 (cap. II), uno por capítulo, ninguno en la escena final; 65 y 66
  caracteres (máximo 70); `holdMs` 3500 (2500–4500). Sí.
- `video.json` lleva `"adversary": "PAPER CRANE"`. Sí.
- Sin flechas, marcas de verificación, viñetas ni emoji (`FORBIDDEN_SYMBOLS` de
  `video/engine/scripts/lib/narration.mjs:23`) en tarjetas, pregunta, mensajes, rótulos nuevos y frases de voz de muestra. Sí.
- Ningún identificador leído en voz. Sí.
- `wordBudget` por escena: 54, 140, 103, 130, 97 y 65 (589 palabras); frases de voz de muestra de ≤ 22 palabras. El título
  de la escena de la pregunta no la destripa. Sí.

### V24 · sp3m7 · Cápsula · «Recuperación ante desastres: dónde sigues, qué prueba demuestra qué y cuándo una copia es una copia»

> Propuesta del 2026-10-14 (tanda 5), con las opciones recomendadas ya elegidas; falta que Lidia diga qué cambia. La versión
> vigente de escenas y guion será `video/recuperacion-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/recuperacion-halden/out/script-notes.md`. Las decisiones, con lo descartado, están al final de esta ficha (no hay
> fichero de decisiones de la tanda 5 para V24).
>
> **Orden del curso.** sp3m7 es la última lección de sp3 y va después de sp3m4 (V16) y sp3m5 (V17): quien sigue el curso ya
> ha visto a BLIND ARCHITECT dos veces, así que «vuelve» es verdad en el orden del curso y en el del calendario. Va **antes**
> que toda la sección sp4 (V1, V5, V5b, V6, V18, V21) y que sp5 (V25 y V26): V24 no remite a ningún vídeo ni al caso de
> septiembre, y no dice «como viste en V5b» aunque V5b ya esté publicado.
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`, `reg` = `docs/superpowers/canon/glass-harbor.md`,
> `plan` = `docs/superpowers/plans/2026-09-25-lesson-videos.md`, `eng/` = `video/engine/`.

- **Carpeta:** `recuperacion-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo
  **3.4** (cabecera de la lección, `sp/sp3-part4.ts:4-5`) · adversario **BLIND ARCHITECT** (sección sp3, `sp/sections.ts:81-88`),
  dos mensajes interceptados, con la voz de V16 y V17 (`sapi/Microsoft Helena`, `rate` −2, `megafonia`;
  `video/zonas-halden/narration.json:11-15`, `video/fronteras-halden/narration.json:11-15`: una voz por adversario, para
  siempre) · voz `recording/lidia` con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música
  `Go On Going - Stayloose.mp3` · `"lexicon": "lexicon.chatterbox.json"` (solo siglas) · en `video.json`, `"lesson": "sp3m7"` y
  `"adversary": "BLIND ARCHITECT"`.
- **Etiquetas** (`video.json`, clave `"tags"`): disaster recovery, recuperación ante desastres, hot site, warm site, cold
  site, geographic dispersion, tabletop exercise, simulation, parallel processing, fail over, backup, prueba de restauración,
  Security+. Ninguna etiqueta sobre RTO, RPO ni ALE: son de V26 y V25.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos, todos de la biblioteca (`eng/sfx/sfx.json`: glitch,
  typing, ding, whoosh, mail, check, error, block, alarm, ping2, lock; comprobado con Node contra `sounds`): `dark`
  («error», el centro de datos principal se apaga, cue de s01), `swap` («whoosh», la producción cambia de sitio, cue de
  s04), `green` («check», las copias salen en verde, cue de s05) y `unusable` («block», la restauración no vuelve, cue de
  s05). Cada clave es un cue de **su** escena (la tabla de escenas los lista) y ninguna está en dos escenas
  (`sfxMapErrors`, `eng/scripts/lib/sfx.mjs:36-60`). Ningún efecto nuevo ni ninguna voz nueva.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "BLIND ARCHITECT"`, `"lesson": "sp3m7"`,
  `"slug": "recuperacion-halden"`, `"composition": "RecuperacionHalden"`, `"poster": "RecuperacionHaldenPoster"`, la música de
  arriba y los `"tags"` de arriba. Título de YouTube (98 caracteres, tope de YouTube 100): «Recuperación ante desastres: hot,
  warm y cold site, y cómo probarla | CompTIA Security+ en español». Ritmo: `"examTiming": "sentence-end"`; pregunta con
  `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800.
- **Léxico** (`lexicon.chatterbox.json` es solo de siglas; los términos en inglés los dice Lidia en inglés y se confirman al
  grabar): ya fijados `BLIND` («bláind»), `ARCHITECT` («árquitect») y `DNS` («de ene ese»); `tabletop exercise` y
  `simulation` ya los dice Lidia en V5b. Nuevos, con la lectura habitual en España: `hot site` («jot sáit»), `warm site`
  («uarm sáit»), `cold site` («cóuld sáit»), `parallel processing` («parálel prósesing»), `fail over` («féil óuver»),
  `geographic dispersion` («yeográfic dispérshon») y `backup` («bákap»). **Colisión a vigilar:** V16 dice `fail-open`,
  `fail-closed`, `fail-safe` y `fail-secure`; en V24 solo se dice `fail over` y nunca ninguno de los otros cuatro (ni `fail
  back`, que sale en la lista de la lección pero no entra aquí). «CPD» y «DR» van solo en pantalla: la voz dice «centro de
  datos» y «recuperación ante desastres».
- **Lo que se lee no se deletrea:** no sale ningún host, IP, dominio ni cuenta. **No se dice ninguna cifra**: ni kilómetros
  (el «40 km» de la lección, `sp/sp3-part4.ts:80`, queda fuera: ver H5 en «Cambios de la revisión»), ni minutos de espera
  ni euros ni porcentajes. `CPD` y los rótulos HOT SITE, WARM SITE y COLD SITE son pantalla. Ninguna excepción.
- **Duración:** suma de `s` **210 s** (6 escenas), la misma que V20 y V21; estimado ~260 s y **unos 235–250 s renderizados
  (unos 4:00)**, dentro de 190–260. No se rellena. La suma predice mal (V5 salió a 0,89 veces la suya y V4 a 1,22): el
  primer borrador se mide por los dos lados. Si el estimado pasa de 255 s, se recorta primero la mitad de la mesa y del
  simulacro en s03 (a media frase cada uno) y luego el mapa de la dispersión de s02; si se acerca a 190 s, se alarga s04, la
  escena que más cuenta. Esta cápsula **no tiene escenas de consola**, así que la estimación es menos fiable que la de V20.
- **Inserción:** en `sp/sp3-part4.ts`, lección sp3m7, **después del tercer check (ransomware, `:123-137`) y antes del párrafo
  que cierra el dominio (`:138-141`)**, como bloque `t: 'video'` con su id de YouTube, su póster y su transcripción propios en
  `public/` (forma de `sp/sp3-part3.ts:219-225`), precedido de una línea: «Antes de cerrar el dominio, míralo en el puerto:
  dónde sigue todo si falta el centro de datos, qué prueba demuestra qué y cuándo una copia es una copia». **La pauta «después
  de los checks y antes de la nota de examen» no cabe en este fichero**: la nota de examen es `:117-122` y el tercer check
  viene **después**, en `:123-137`. Las dos posiciones posibles:
  1. **Entre la lista de activación y la nota (`:116`/`:117`).** Es lo que hacen V17, V6 y V23 (antes de la nota). Descartada:
     el vídeo llegaría antes del check de ransomware, que habla de snapshots, réplica y copias aisladas (`:126`), y s05 toca
     justo eso; V20 descartó expresamente poner un vídeo antes del check que su escena contesta (`decisiones-V20-V21.md:94-96`).
  2. **Después del tercer check y antes del párrafo de cierre (`:137`/`:138`).** Es la pauta dominante del repo (V5b, V10, V11,
     V16, V20: último check, vídeo, párrafo que da paso a lo siguiente). **Elegida.** Todo lo que enseña el vídeo va antes en la
     lección: los sitios y la dispersión (`:47`, `:49-72`), las pruebas (`:95`), las copias (`:99`), la lista de activación
     (`:101-116`), la nota de examen (`:117-122`) y los tres checks (`:29-43`, `:77-91`, `:123-137`). El vídeo **repasa en el
     puerto** lo que ya has leído: no adelanta nada ni contesta ningún check de antemano.
  Las citas de línea de esta ficha son las del fichero **sin** el bloque insertado; después van once líneas más abajo
  (un párrafo de 4 líneas y un bloque de 7, como `sp/sp3-part3.ts:215-226`).
  Se fija en la suite `lesson videos` de `src/data/content.test.ts` con una línea nueva junto a V21 (`:305-308`),
  `expect(youtubeVideos.find((v) => v.block.youtube === '<id>')?.module).toBe('sp3m7');`, con su comentario de dónde va.
- **Enfoque («si el centro de datos no está»):** sin fecha. La analista, en segunda persona y sin nombre, repasa el plan de
  recuperación del puerto con una ficha de tres filas: tres servicios **sin nombre** (uno que no puede parar, uno que aguanta
  una jornada y uno que aguanta semanas) y la pregunta de cada fila, que es la del examen: ¿qué sitio, a qué distancia y cómo
  sabes que funciona? Tres movimientos: elegir el sitio por lo que ya funciona allí (y que esté lejos), saber qué demuestra
  cada prueba (la mesa, el simulacro y el paralelo no tocan producción; solo el fail over cambia de sitio de verdad), y no
  creer una copia hasta que se ha restaurado. BLIND ARCHITECT trae dos atajos de manual, sin atacar nada. Registro de revisión y
  propuesta, como el «plan» de V16 y el simulador de V20: **nada se ejecuta, nada se mueve y no hay incidente**. Sin frase de
  puente: el vídeo no continúa ningún otro y se entiende solo.

**Conceptos (3) y su imagen:**

Las dos imágenes salen de la vida diaria, no del puerto, y no se mezclan con las ocupadas (§6 del registro y fichas
anteriores): ni valla, garita, puerta, llave, ventanilla, chaleco, almacén, foco, candado, carné, casco, temporal (V18), tienda (V22),
cocina (V9), ni el ensayo con el guion en la mano ni el simulacro de incendio de V5b, ni la casa con los grifos de V5b.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | El sitio se elige por lo que ya funciona allí, y se paga todo el año. **Hot**: réplica operativa, minutos, el más caro. **Warm**: espacio, conectividad y hardware, datos por restaurar, horas o un día. **Cold**: local con energía, refrigeración y red, hardware y datos los llevas tú, días o semanas, el más barato. Y debe estar **lo bastante lejos** para que un mismo suceso no alcance a los dos: el segundo sitio en el edificio de enfrente cumple el papeleo y no el objetivo (`sp/sp3-part4.ts:47`, tabla `:49-72`, nota `:121`, q1, q7) | **Un teatro de reserva.** Hot: otro teatro con el decorado montado y la función en cartel; warm: el escenario y la iluminación listos y el decorado guardado en el camerino, sin montar; cold: una sala vacía con luz y agua. El de enfrente, en la misma calle inundada, no es de reserva | «Hot minutos, warm horas, cold días: más rápido, más caro» |
| 2 | Cada prueba demuestra una cosa distinta, de menos a más real y de menos a más arriesgada. **Tabletop** valida el plan (roles, quién declara, a quién se llama), no la tecnología. **Simulation** ejecuta acciones reales y controladas sin mover producción. **Parallel processing** hace que el respaldo procese lo mismo que producción y compara, **sin interrumpir**. **Fail over** conmuta la producción de verdad: es la única que prueba el cambio extremo a extremo (DNS, certificados, integraciones, permisos) y la que más arriesga, así que lleva ventana y plan de vuelta atrás (`:95`, nota `:121`, q3, q4) | **Los mismos teatros.** El paralelo: los dos teatros dan la misma función a la vez, uno con público y otro vacío, y se comparan. El fail over: esta noche el público entra en el otro | «Parallel processing: prueba el respaldo sin parar nada» · «Tabletop valida el plan; fail over valida el sistema» |
| 3 | Una copia en verde no es una copia que vuelve. «Completada» solo prueba que el trabajo corrió; la copia se demuestra restaurándola, comprobando integridad y funcionamiento y cronometrando, de forma periódica y documentada. Y el snapshot (mismo almacenamiento) y la réplica (copia también el borrado y el cifrado) no son copias de seguridad (`:99`, nota `:121`, `:112`, q5) | **Un paraguas plegado en la entrada** con su pegatina «revisado» y que nadie ha abierto nunca. La prueba es abrirlo (paraguas: libre en el registro; sin gravedad y se prueba de verdad) | «Un backup que nunca se ha restaurado no es un backup» |

**Escenas:** seis, en tres capítulos (El sitio de respaldo · Probarlo · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Si el centro de datos no está» | I El sitio de respaldo | 22 | Sello «plan de recuperación · revisión · propuesta · sin efectos», **sin fecha**. Una sola caja, «CPD», que se apaga a media luz (`dark`), con un reloj sin hora y **sin pregunta** (el reloj corre; cuánto tarda es de s02, según el tipo de sitio, y el gancho de «cuánto tarda en volver» es de V26). **No sale ningún segundo CPD**: el hook es genérico. La primera frase dice la pregunta en llano («Si mañana el centro de datos del puerto ya no está, ¿dónde sigue todo? Y mientras tanto, el reloj corre.»); al acabarla, título «Recuperación ante desastres» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «qué sitio · qué prueba demuestra qué · una copia que vuelve». Entra la etiqueta «BLIND ARCHITECT · sección 3» con «los planos con atajos» | La promesa en los primeros 10 s: la pregunta, que el sitio se elige y se prueba · `stamp, dc, dark, title, promise, adversary` |
| s02-sitios «Un teatro de reserva» | I | 48 | Tres teatros pequeños en fila, de izquierda a derecha: decorado montado y cartel (HOT SITE), escenario e iluminación listos con el decorado guardado en el camerino, sin montar (WARM SITE), sala vacía con luz y agua (COLD SITE). Debajo, el tiempo («minutos», «horas o un día», «días o semanas») y, en sentido contrario, lo que cuesta cada uno («todo el año», «medio», «lo más barato»). Rótulo fijo: «lo que necesitaría cada servicio · propuesta»: las tres filas de la ficha se acomodan, cada una con el suyo (sin nombre de servicio); **los teatros no son sitios que el puerto tenga**. Después, un mapa genérico: un CPD y, pegado a él «en la misma calle», un segundo; una inundación los cubre a los dos. Mensaje interceptado. Respuesta de la narradora, que concede lo cierto antes del pero: es verdad, más cerca es más fácil replicar; pero un mismo suceso los alcanza a los dos. Nombre GEOGRAPHIC DISPERSION. **No hay dato de distancia ni línea sobre el segundo centro del puerto**: la dispersión se enseña con el «edificio de enfrente» y se cierra ahí | El sitio se elige por lo que ya funciona allí y se paga todo el año; debe estar lejos · `theatres, hot, warm, cold, price, far, dispersion` · **intercept** |
| s03-paralelo «Cuatro formas de probarlo» | II Probarlo | 40 | Cuatro escalones que suben en realismo y en riesgo, con una barra «toca producción» que se queda en «no». Primero, sentados a una mesa: TABLETOP EXERCISE, «el plan: roles, quién declara, a quién se llama». Segundo, el equipo con un escenario y acciones reales: SIMULATION, «sin mover producción». Tercero, los dos teatros dan la misma función a la vez, uno con público y el otro vacío, y se comparan columna a columna: PARALLEL PROCESSING, «el respaldo funciona, sin interrumpir». El cuarto escalón queda tapado con una interrogación | Las tres primeras no tocan producción; el paralelo prueba el respaldo sin parar nada, pero no el cambio · `ladder, tabletop, simulation, parallel, compare, hidden` |
| s04-conmutar «Quién demuestra qué» | II | 40 | Una petición escrita en pantalla: «demostrar que el segundo centro de datos corre la aplicación principal, con sus usuarios dentro, su DNS, sus certificados, sus integraciones y sus permisos». Cuatro chips: DNS · certificados · integraciones · permisos. Pregunta para pensar, con dos botones: «parallel» y «fail over». Respuesta: fail over; el paralelo prueba el respaldo, pero no el cambio de sitio. Se enciende el cuarto escalón: esta noche el público entra de verdad en el otro teatro (`swap`), con su rótulo «ventana de mantenimiento» y su «plan de vuelta atrás». Nombre FAIL OVER. La mesa, abajo: valida el plan; el fail over valida el sistema | Solo el fail over demuestra el cambio extremo a extremo, y por eso se planifica · `ask, chips, think, answer, swap, window, back, ladder-top` · **think** |
| s05-copia «La copia en verde» | II | 40 | Una cuadrícula de casillas, una por noche, todas «completada» en verde (`green`), **sin fechas ni horas y sin ser una tira de tres** (otra composición que la de V5, `v5/src/data/s07-recovery.ts:22-26`), con el rótulo fijo «ejemplo · sin fecha · no es el registro del puerto». Un paraguas plegado en la entrada con la pegatina «revisado» y que nadie ha abierto. Mensaje interceptado. Respuesta: verde dice que el trabajo corrió, no que la copia vuelva. El ejemplo de la lección: la restauración falla, «los archivos no sirven» (`unusable`). Después, la prueba: restaurar en un entorno aparte, comprobar que los datos están completos y que la aplicación responde, y cronometrar y apuntar. Dos chips: «snapshot · mismo almacenamiento» y «réplica · copia también el borrado y el cifrado» | Una copia solo es una copia cuando se ha restaurado; la réplica y el snapshot no cuentan (en la voz, el snapshot es «el que vive en el mismo almacenamiento», como el chip) · `green, umbrella, restore, unusable, check, copies` · **intercept** |
| s06-recap «Tres reglas» | III Para el examen | 20 | Tres tarjetas de reglas, cada una con su icono (el teatro · los cuatro escalones · el paraguas); tarjeta final Alertópolis: «Tu turno: el laboratorio Continuity Ladder» | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 3.4), una por escena de s02 a s05, cada una con su cue antes de la última frase de la
  escena (`examTiming: sentence-end`):
  - «Hot minutos, warm horas, cold días: más rápido, más caro» (s02) (56). Es la nota de examen (`sp/sp3-part4.ts:121`,
    reflejo cuatro). No lleva RTO ni RPO ni ninguna cifra.
  - «Parallel processing: prueba el respaldo sin parar nada» (s03) (54). «Sin interrumpir producción» es el reflejo tres.
  - «Tabletop valida el plan; fail over valida el sistema» (s04) (52). Es el reflejo tres de la nota (`:121`).
  - «Un backup que nunca se ha restaurado no es un backup» (s05) (52). Es el reflejo uno (`:121`).
- **Pregunta para pensar** (`holdMs` 4500): «Probar el cambio de DNS: ¿parallel o fail over?» (s04) (47). Llega con la
  petición y los cuatro chips en pantalla y sin rótulo que la conteste; el título de la escena («Quién demuestra qué») tampoco
  da la respuesta. Respuesta: fail over. La tentación es el paralelo, que también prueba el respaldo y no interrumpe, pero no
  cambia a los usuarios de sitio: solo el fail over prueba el cambio extremo a extremo (`sp/sp3-part4.ts:95`, q4 `:184-198`).
  La pregunta pone el discriminador en el **cambio de sitio**, no en «carga real», que se lee también como «datos reales»,
  y el paralelo procesa los mismos datos que producción (`:95`). No es la pregunta de q3 (mesa primero) ni la del check de
  platform diversity. **Descartadas:** «Con su DNS y carga real: ¿parallel o fail over?» (47), por la lectura de «carga
  real» y porque es q4 casi palabra por palabra y contesta de antemano una pregunta del test (H6); y «Demostrar que
  conmuta: ¿parallel o fail over?» (45): «conmutar» es la palabra con la que la lección define el fail over (`:95`) y la
  pregunta se contestaría sola. Que el revisor de naturalidad mire si «Probar el cambio de DNS» se lee como pregunta de
  verdad y no destripa la respuesta.
- **Mensajes interceptados** (BLIND ARCHITECT, `holdMs` ~3800; uno por capítulo en I y II, ninguno en el cierre; el registro
  de V16 y V17: un atajo de diseño que quita una pared o un paso, frases cortas, «Menos es más.» al final, sin cifrado, claves
  ni certificados; no tutea):
  - s02: «¿Un segundo centro lejos? Al lado replica mejor. Menos es más.» (62). Usa el contrapeso que da la lección, la
    latencia («cuanto más lejos, más difícil es la replicación síncrona», `sp/sp3-part4.ts:47`), y no un coste que la
    lección no menciona. La narradora lo concede («es verdad: más cerca, más fácil replicar») y corrige: un segundo centro
    en el edificio de enfrente cumple el papeleo y no el objetivo, porque un mismo suceso (una inundación, un corte
    regional) alcanza a los dos (`:47`, q7). La latencia sale una frase, sin tarjeta ni definición. «Respaldo» no aparece:
    es la palabra del paralelo y de las copias.
  - s05: «¿Probar las copias? Si salen en verde, ya valen. Menos es más.» (62). Un atajo que quita un paso sin describir
    el estado de las copias del puerto. El error: dar por buena una copia porque el trabajo salió bien. Eso solo prueba
    que el trabajo corrió; lo que prueba la copia es restaurarla (q5, `:212`).
- **Cierre:** tres reglas y una sola tarea.
  1. El sitio se elige por lo que ya funciona allí, y se paga todo el año: hot, minutos y el más caro; warm, horas; cold,
     días y el más barato. Y lejos: que un mismo suceso no alcance a los dos.
  2. Cada prueba demuestra una cosa: la mesa, el plan; el paralelo, que el respaldo funciona sin parar nada; el fail over, el
     cambio de verdad, y por eso se planifica.
  3. Una copia que no se ha restaurado no es una copia, y el snapshot y la réplica no cuentan: copian también el daño.

  Tarea: el laboratorio **Continuity Ladder** (`spl3c`, ordena los 8 pasos de la activación). El vídeo deja el orden de la
  activación a propósito para el laboratorio (penalización L del ranking). Alternativa: las 8 preguntas de la lección; el
  vídeo toca q1 (`:144-153`), q3 (`:169-183`), q4 (`:184-198`), q5 (`:199-213`) y q7 (`:229-243`), y no toca q2 (`:154-168`,
  load balancing y clustering), q6 (`:214-228`, UPS y generator) ni q8 (`:244-253`, capacity planning de personas).
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído, porque va al final):
  - **RTO y RPO** como conceptos, su definición y su cálculo (`sp/sp3-part4.ts:47`, `:57`, `:99`; `:121`): **frontera con
    V26**. V24 elige el sitio por «cuánto puede estar parado el puerto» y no pone nombre a la magnitud, no la define ni la
    cuantifica; la voz y las tarjetas no dicen RTO ni RPO, y el vídeo no copia la celda «RTO/RPO cercanos a cero» de la tabla
    (`:57`). La frecuencia de la copia como consecuencia del RPO (`:99`) también es de V26. V26 tiene su BIA, RTO, RPO, MTTR y
    MTBF (`sp/sp5-part2.ts:400`, nota `:406`, check `:411`) y **no vuelve a hot, warm ni cold** ni a la escalera de sitios
    (H13): la frontera es limpia en los dos sentidos.
  - **ALE:** sp3m7 no lo toca. Frontera con V25 (sp5m3, `sp/sp5-part2.ts:8`): nada de pérdida esperada ni de coste por hora.
  - Load balancing y clustering, active/active y active/passive (`:27`, check `:29-43`, q2): alta disponibilidad, no
    recuperación.
  - Platform diversity, multi-cloud, continuity of operations y las tres capacidades (`:75`, check `:77-91`, q8): fuera por
    duración. Es el vecindario de la «diversidad»: el vídeo no distingue las tres diversidades del reflejo cinco (`:121`).
  - Onsite y offsite, frecuencia, cifrado de las copias, journaling y el aislamiento con retención (`:99`, check `:123-137`):
    solo salen el snapshot y la réplica como «no son copias», en un chip.
  - UPS y generator (`:99`, q6): ni una palabra; BLIND ARCHITECT no aconseja nada sobre energía.
  - La lista de activación de 10 pasos (`:101-116`). La latencia solo sale **una frase**, en el mensaje de s02 y la
    concesión de la narradora, sin tarjeta, sin «replicación síncrona» y sin definirla (`:47`).
  - **Cualquier distancia en kilómetros**, incluido el «40 km» del segundo centro de la lección (`:80`): la lección no da
    un mínimo, el vídeo no afirma que una distancia sea suficiente ni dice de qué tipo es ese segundo centro (**a verificar
    con el material oficial** si se quisiera decir; no va en ninguna tarjeta).
- **Laboratorios:** `sp/labs-sp3.ts:36-45` (spl3c Continuity Ladder, `order`, datos `:202-247`) ejercita la **activación en
  orden**: detectar y confirmar (`:207`), declarar (`:212`), avisar (`:217`), fail over al warm site (`:222`), restaurar la
  copia verificada (`:227`), verificar (`:232`), redirigir (`:237`) y fail back con revisión (`:242`). **V24 no cuenta esa
  secuencia ni la de la lección (`sp/sp3-part4.ts:101-116`)**: aporta el porqué (qué demuestra cada prueba, por qué una copia
  en verde no basta) y deja el orden al laboratorio, que es la tarea. Ninguna escena es una lista de pasos. Tampoco usa su
  escenario (la sala de servidores sin refrigeración, `:204`). Con spl3b (`:25-34`, classify de protección de datos; copia
  y cintas en `:118` y `:139`) no hay solape: el vídeo no clasifica ninguna copia como cifrada, enmascarada ni restringida. Con
  spl3a (Zone Defense) tampoco: no dibuja ninguna zona.

**Canon nuevo que fija V24** (nada de esto estaba en los datos de los vídeos; lo posterior debe respetarlo):
- **Un «plan de recuperación» sin fecha**, revisado por la analista en segunda persona y sin nombre, con tres servicios **sin
  nombre** y una propuesta sin efectos. No es un incidente, no es un cambio y no hay dueño, plazo ni mejora con fecha (a
  diferencia de V20 y V21). Ninguna prueba se ha ejecutado: la mesa, el simulacro, el paralelo y el fail over son lo que se
  explica, no lo que se hizo.
- **El segundo centro de datos del puerto (a 40 km en la lección, `sp/sp3-part4.ts:80`) no entra en el canon de vídeo.**
  V24 no lo dibuja, no lo nombra y no da ninguna distancia (H5): el dato no hacía nada (sugería que 40 km es «lejos», que la
  lección no afirma, y dejaba colgada la pregunta del tipo de sitio) y creaba canon sin función. La dispersión se enseña
  con el «edificio de enfrente» y el mismo suceso (una inundación). Los tres teatros de s02 son lo que necesitaría cada
  servicio, no sitios que el puerto tenga. Opción descartada: llamarlo «warm» (es lo que encajaría con el laboratorio,
  `labs-sp3.ts:222`, y la definición de `:47` admite «replicación periódica»), pero fija un hecho de Halden que ninguna
  fuente fija, y `:126` lo contradice. Alternativa no elegida (**decide Lidia** si la quiere): conservar el dato al
  final de s02 con una frase de matiz («la lección no da una distancia mínima: lo que cuenta es qué suceso os alcanza a
  los dos»); recomendada: no conservarlo.
- **BLIND ARCHITECT, tercera aparición** (V16 y V17 la preceden en el calendario y en el curso), con el registro y la voz de
  V16 y V17: dos atajos de diseño, «Menos es más.» al final, sin IP, dominio ni equipo; solo da consejos. **Es el primer
  vídeo en el que BLIND ARCHITECT habla de copias** (el atajo de s05); al publicarlo se actualiza `reg:361` («no toca las
  copias») y su nota. Aun así, el atajo no describe el estado de las copias del puerto (H9).
- **«CPD» y «centro de datos» son la misma cosa** en el curso (`sp/sp1-part1.ts:114`, `sp/sp1-part2.ts:300`, «data centre»
  en `sp/labs-sp5.ts:88`); en V24, «CPD» solo en pantalla y la voz dice «centro de datos». Se anota en `reg` al publicar (H33).
- **«Ejemplo · sin fecha · no es el registro del puerto»** en la cuadrícula de copias de s05: el escenario de q5 (`:203`) es un
  ejemplo rotulado, no un hecho de Halden (misma técnica que «tableta 07» en V21). **Roce lección/V5 para el registro (§5):**
  q5 sí lo pone en el puerto («Nightly backup jobs at the Halden Port Authority … cannot be restored», `:203`) y V5
  restauró con éxito una copia (`reg:76`). El vídeo no lo resuelve: lo rotula como ejemplo.
- **Si Lidia prefiere fechar** (opción, no recomendada): **martes 12-01-2027** (Node: 2027-01-12 es martes; 11-01 es lunes).
  Cae después de todo lo fechado de Halden salvo la caducidad del 1-04-2027 y hereda las reglas de «no la da por cumplida sin
  enseñarla»: la MFA del 30-11 (V10, V20), el plan de zonas por fases desde el 1-12 (V16, V17), el piloto del ERP del 11-12
  (V20), el WPA3-Enterprise del 22-12 (V21) y los plazos de V19 y V18. V24 no toca ninguno, pero un sello de enero lo hace
  posterior a todos y obliga a no darlos por hechos. No se ata a ninguna fecha ya existente (añadirle algo al comité del
  27-11 sería canon retroactivo). Coordinar con V25 y V26 que no elijan el mismo día.
- **Tensión de la lección que V24 no resuelve** (para el registro, §5): el segundo centro de datos replica el clúster
  (`sp/sp3-part4.ts:80`; la definición de warm admite «replicación periódica», `:47`, así que hasta aquí encaja) y su réplica
  recibe los bloques «en segundos» (`:126`, un servidor de ficheros: afirmación más fuerte, propia de un sitio casi hot); el
  laboratorio habla de «fail over to the warm site» (`sp/labs-sp3.ts:222`). V24 no clasifica ese sitio **ni lo menciona**:
  la tensión sigue abierta en la lección, no en el vídeo.
- **Comprobado contra la cronología:** al ser sin fecha no cae en ningún día; la alternativa de enero se comprobó con Node.

**No se toca:**
- **El dosier de BLIND ARCHITECT** (`sp/sections.ts:87`): los PLC de las esclusas, la wifi de invitados, «Segmentación y
  backups probados le cerraron el paso», «derrotada» y «GH busca un punto único de fallo». Un vídeo sobre un segundo sitio
  roza ese punto: **la voz y la pantalla no dicen «punto único de fallo» ni «single point of failure» ni «pilar»** (el pilar
  salió una vez en V16, del anuncio del jefe, `reg:544-546`), y el cierre no es la derrota de nadie: ninguna regla dice que
  probar las copias le «cierre el paso». Tampoco se usa el flavor del jefe («backups sin probar», `sp/sections.ts:85`) como
  descripción del estado del puerto. Es el primero que trata las copias **como diseño**, no como recuperación de un caso (V5
  elige entre tres copias y restaura una, `reg:76`); V16 las dejó fuera a propósito (`reg:361`).
- **V5 y la restauración de septiembre:** V24 no dice que el puerto «nunca ha restaurado» una copia, ni que sus copias
  fueran inservibles: V5 restauró `srv-tc-app03` desde la copia del 2-9 (la restauración, sin fecha) y «hash coincide»
  (`reg:76`; `v5/src/data/s07-recovery.ts:51-57`). La tira de V5 era de tres copias con hora (1, 2 y 3-9 a las 23:00,
  `s07-recovery.ts:22-26`); la de V24 es otra composición, sin fechas ni horas (H21). Por eso la copia que no vuelve de s05 es **un ejemplo rotulado**, y la prueba de restauración se
  cuenta como una comprobación periódica que demuestra, no como un fallo descubierto. Tampoco elige entre copias (las tres
  de `reg:47`, `:49`, `:61`).
- **El caso `IR-2026-0147`** y sus equipos (`srv-tc-app03`, `ADM-WS-*`, `OPS-WS-*`), `svc_tosreport`, la 01:52, los 38 GB,
  Lucía; nada de «habría ayudado». Ni los manifiestos de carga (el check de la lección los pone en un servidor, `:32`, y V5
  verifica «manifiestos OK» tras la restauración, `reg:76`), ni `hpa-portal-web-01` (`:27`), ni la noche del 21-10.
- **`backup01`** (`reg:913`): es el host del «Barrido interno» ruidoso de la cola del SIEM; las copias del vídeo no llevan
  nombre de equipo.
- **V16 y V17:** el plan de zonas y su jump server no salen ni se dan en marcha; ni fail-open, fail-closed, fail-safe ni
  fail-secure; ni la barrera ni la puerta de la sala de servidores (V16 s08); ni la red de las bombas de las esclusas ni
  «si se paran las bombas, se puede inundar un muelle» (V16 s07): la inundación de s02 es el ejemplo de la lección
  (`:47`) y se dice en condicional. El túnel entre la sede y la terminal (V17, `reg:187`) no es el enlace con el segundo
  centro de datos, y nadie los relaciona.
- **V20, V21, V10 y V19:** ni el ERP, ni el segundo factor del 30-11, ni la wifi de las tabletas, ni los plazos del 13-11
  y 11-12. Ninguna mejora de Halden se da por cumplida.
- **V25 y V26:** ni el riesgo R-014 (el ransomware del servidor de grúas del muelle norte, `sp/sp5-part2.ts:113-114`) ni
  el «sistema de asignación de atraques» de sp5m4 (`sp/sp5-part2.ts:355`, `:411`): V24 **no pone nombre a ningún servicio**
  precisamente para no chocar con las cifras que V26 le dé a ese sistema.
- **Contratistas, proveedores y mantenimiento:** ninguno en ninguna escena (PAPER GOVERNOR, `sp/sections.ts:125`; RED MARROW,
  `:68`); nadie hospeda el segundo sitio ni lleva las copias. Nadie con nombre.
- **Imágenes ocupadas:** ni «escalera» en la voz (es el «código de la escalera» de V21; la voz dice «escalón»), ni «peldaño»
  (V7), ni cocina, tienda, casa, foco (ni «focos» en el teatro: la voz dice «iluminación»), candado, chaleco, almacén (el decorado del warm va «guardado en el camerino»), temporal (V18: «alta mar con temporal»; la voz dice «una inundación»), ensayo con el guion en la mano ni simulacro de incendio. Tampoco paracaídas (descartado en H23) ni llave (V10).
- No se culpa a nadie de nada: no hay culpable de que una copia no se haya probado ni de que un sitio esté cerca.

**Solapes con vídeos y lecciones ya hechas:**

| Vídeo / lección | Qué cuenta | Qué solapa con V24 | Cómo se evita |
|---|---|---|---|
| V5b (sp4m10) | La mesa del 2-10 y el simulacro del 8-10; tarjetas «Tabletop: se habla, no se toca nada» y «Simulation: se ejecuta de verdad, con coste» (`plan:627-628`) | Los dos primeros escalones de la lista de pruebas | V24 los nombra en ~10 s cada uno, sin su caso (el correo a las 03:00, la suplente, el botón de aislar), con otra imagen y otra tarjeta; gasta el tiempo en paralelo y fail over, que V5b no toca |
| V5 (sp4m10) | Recuperar `srv-tc-app03`: tres copias, elegir la del 2-9, verificar | La copia y la restauración | V24 no elige copia ni dice dónde se restauró; la verificación sale solo en genérico; la tira de tres copias con hora de V5 (`s07-recovery.ts:22-26`) no se repite: V24 dibuja una cuadrícula de noches sin fechas ni horas |
| V1 (sp4m7) | Capas de defensa | Ninguno sobre recuperación; solo la palabra «copia» (la del tap) | No se usa |
| V2 (sp4m11) | «los backups» en el orden de volatilidad (`video/forense-adquisicion/narration.json:57`) | La palabra | Es evidencia forense, otro uso; no se menciona |
| V16 (sp3m4) | Fallo de un control: fail-open y fail-closed | «Al caerse» | Vocabulario separado (arriba); V24 habla de sitios y copias, no de controles en línea |
| sp5m4 (V26) | BIA, RTO, RPO, MTTR y MTBF; el RTO «fija qué solución de recuperación» (`sp/sp5-part2.ts:400`, `:406`) | El «sitio alternativo caliente» | Frontera arriba |
| sp4m10 (lección) | Tabletop, simulation y failover completo (`sp/sp4-part5.ts:363-377`) | Las mismas pruebas | Va después en el curso; V24 sigue la redacción de sp3m7 |

**Decisiones y alternativas descartadas:**

1. **Sin fecha.** Un plan de recuperación revisado sin día, como las pruebas de V21. Descartado: fechar en enero de 2027, que
   hereda las reglas de todo lo de noviembre y diciembre sin aportar nada a la lección (queda como opción, arriba), y colgar la
   revisión del comité del 27-11, que sería canon retroactivo.
2. **Tres conceptos: sitios (con la dispersión), pruebas (con foco en paralelo y fail over) y copia restaurada.** Descartado
   un cuarto, UPS y generator: tiene su pregunta (q6) pero la energía no lleva a ninguna imagen común con el resto y haría
   pasar la cápsula de 260 s. También descartado repartir las cuatro pruebas a partes iguales: V5b ya cuenta la mesa y el
   simulacro, y los escalones nuevos son los de arriba.
3. **Los servicios no tienen nombre.** Tres filas genéricas por su espera, no el sistema de atraques ni los manifiestos.
   Descartado nombrarlos: el de atraques es de V26 (con sus cifras) y los manifiestos ligan el vídeo a `srv-tc-app03` y a
   septiembre. A cambio, la historia pesa menos; la sostiene el teatro y BLIND ARCHITECT.
4. **La imagen es un teatro de reserva y un paraguas plegado, no el puerto.** Descartado el muelle alternativo (se confunde con la
   operación portuaria real y con V16), el piso de reserva (la casa de V5b), la cocina de reserva (V9) y la rueda de repuesto
   (no sirve para el paralelo, que es lo nuevo) y el paracaídas (nadie lo pliega cada noche ni lo prueba abriéndolo en el suelo, y suena a gravedad; H23).
5. **Tarea: el laboratorio Continuity Ladder, no las preguntas.** Porque el vídeo deja el orden a propósito. Descartado
   repetir la lista de activación en escena: es penalización L y el laboratorio ya la ejercita.
6. **Dónde va: después del tercer check.** Descartado antes de la nota de examen (llegaría antes del check de snapshots y
   réplica, que s05 toca).

**Riesgos para quien escriba el guion y para el revisor:**

- **«Hot» no es «el bueno».** Es el más rápido y el más caro; el warm es el equilibrio habitual y el cold, la opción más barata
  para lo que aguanta semanas (`:49-72`). La voz no dice que haya que tener hot.
- **Parallel no prueba el cambio.** Prueba que el respaldo funciona sin interrumpir; el cambio extremo a extremo es del fail
  over. El revisor debe buscar frases que le atribuyan al paralelo DNS, certificados o integraciones.
- **Simulation no mueve producción** (`:95`): V5b la presenta como «con coste»; V24 no dice que «cuesta» ni que «toca
  producción».
- **Tabletop valida el plan, no la tecnología.** Y se hace primero (q3), con el plan recién escrito.
- **«Verde» no es mentira.** La copia salió bien; lo que no prueba es que vuelva. La narradora no llama «falsa» a una copia.
- **Ninguna distancia en kilómetros.** No se dice «a 40 km ya vale» ni «hay que estar a más de» ni ninguna cifra: la dispersión es un principio (el mismo suceso alcanza a los dos), no una norma (H5).
- **El ejemplo de la copia que no vuelve** (`:203`) es un ejemplo: rotulado y sin fecha. La lección sí lo pone en el puerto
  (arriba, roce con V5); la voz de V24 no lo hace.
- **Nada es un hecho de Halden.** La mesa, el paralelo y el fail over son «lo que se
  haría»; ningún «se hizo». Y una prueba de fail over de verdad no se enseña ejecutada.
- **«Fail over» y «fail-open».** Ver léxico: Lidia las dice parecido y V16 las usa; el guion cuida que solo salga la primera.
- **Duración.** s02 lleva tres sitios, la dispersión y un mensaje en 48 s: si el borrador se pasa, se recorta primero el
  mapa de la dispersión (a media frase) y se deja el mensaje con su respuesta. s03 y s04 son la columna del vídeo: no se tocan primero.

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`, por un script que lee esta ficha):
- Duración: suma 210 s; render esperado 235–250 s, dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma)
  dan 187–256 s: el alto cabe; el bajo queda 3 s por debajo del mínimo (esta cápsula no tiene consola, así que el
  extremo bajo es más plausible que en V20: si pasa, se alarga s04).
- 6 escenas en 3 capítulos (máximo 3). 3 conceptos (2–3).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última; de 52 a 56 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji.
- 1 pregunta para pensar (exactamente 1), «Probar el cambio de DNS: ¿parallel o fail over?», 47 caracteres (máximo 48), `holdMs` 4500 (recontada tras H6).
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; 62 y 62 caracteres (máximo 70; recontados tras H9 y H10);
  `holdMs` ~3800 (2500–4500); `video.json` lleva `"adversary": "BLIND ARCHITECT"`.
- `wordBudget` por escena (`s` × 2,7): s01 59 · s02 130 · s03 108 · s04 108 · s05 108 · s06 54 (total 567).
- Sin identificadores en la voz: ningún host, IP, dominio ni cuenta; `CPD` y `DR` solo en pantalla. Siglas en voz que
  necesitan léxico: DNS (ya fijada), BLIND y ARCHITECT (ya fijadas).
- El título entra antes de los 12 s (s01: una frase corta y el título).
- Efectos: `dark` (s01), `swap` (s04), `green` y `unusable` (s05) son cues de su escena y están en la biblioteca
  (`error`, `whoosh`, `check`, `block` en `eng/sfx/sfx.json`, `sounds`); ninguna clave en dos escenas.
- Recuento tras la revisión (script `check-v24-fix.mjs` del scratchpad, que lee esta ficha): tarjetas 56, 54, 52, 52;
  pregunta 47; mensajes 62 y 62; suma de `s` 22 + 48 + 40 + 40 + 40 + 20 = 210; `wordBudget` 59 + 130 + 108 + 108 +
  108 + 54 = 567. Ningún símbolo prohibido. La duración no cambia: ninguna escena cambia de `s` y el mensaje de s02
  tiene 4 caracteres más que el anterior (la concesión de la narradora cabe en el presupuesto de s02).

## Cambios de la revisión

Aplicados de `revision-secplus.md` (H1 a H33 son sus identificadores) y de `reconciliacion.md` (apartado V24):

- **H1 y reconciliación (almacén y foco):** el teatro warm lleva «escenario e iluminación listos» y el decorado «guardado en
  el camerino, sin montar»; las dos palabras se añaden a las que el guion no dice (junto a «temporal»).
- **H3 y reconciliación (cues):** `lights-out` pasa a `dark`; los cuatro cues de efectos comprobados contra `sfx.json`.
- **H5:** fuera la línea del «40 km» y el segundo centro de datos del puerto; el canon nuevo, las cifras, el apartado de
  lo que se queda fuera y los riesgos se corrigen en consecuencia. La alternativa, abajo, para Lidia.
- **H6:** pregunta «Probar el cambio de DNS: ¿parallel o fail over?» (47); la petición de s04 dice «con sus usuarios
  dentro» y no «carga real».
- **H9:** mensaje de s05 «¿Probar las copias? Si salen en verde, ya valen. Menos es más.» (62); canon: primer vídeo en
  el que BLIND ARCHITECT habla de copias y `reg:361` se actualiza al publicar.
- **H10:** mensaje de s02 «¿Un segundo centro lejos? Al lado replica mejor. Menos es más.» (62), con la concesión de la
  narradora; la latencia sale una frase, sin tarjeta.
- **H11 (opcional):** en la voz de s05, el snapshot es «el que vive en el mismo almacenamiento».
- **H12:** s01 deja el reloj sin pregunta («y mientras tanto, el reloj corre»); «cuánto tarda en volver» queda para V26.
- **H13 (la parte de F24):** fuera el «puede enlazar con el sitio caliente»; V26 no vuelve a hot, warm ni cold.
- **H21:** s05 dibuja una cuadrícula de noches sin fechas ni horas, no la tira de tres con hora de V5.
- **H22:** «una inundación» en lugar de «un temporal»; «temporal» a la lista de lo que no se dice.
- **H23:** el paracaídas pasa a un paraguas plegado en la entrada con su pegatina «revisado» (libre en el registro);
  cue `parachute` pasa a `umbrella`, y el icono de la tarjeta final también.
- **H31:** «once líneas» (párrafo de 4 y bloque de 7) en lugar de «unas trece».
- **H33:** anotado en el canon que «CPD» y «centro de datos» son lo mismo; la voz sigue diciendo «centro de datos».

**Pendiente para Lidia:**

- **Decide Lidia:** conservar o no el dato «el segundo centro de datos del puerto está a 40 km» al cierre de s02. Recomendada:
  no conservarlo (H5). Si lo conserva, con la frase de matiz «la lección no da una distancia mínima: lo que cuenta es qué
  suceso os alcanza a los dos»; hay que devolver el dato al canon nuevo, a las cifras y a la lista de riesgos.
- Que el revisor de naturalidad mire si «Probar el cambio de DNS» se lee como pregunta de verdad y no destripa la
  respuesta, y si el paraguas funciona mejor que el paracaídas.
- La voz de BLIND ARCHITECT no cambia (Helena + `megafonia`, `rate` −2): el revisor no dejó nada de voz para V24.

## Hallazgos no aplicados

Ninguno de los que citan F24 o V24. Los demás (H2, H4, H7, H8, H14 a H20, H24 a H30 y H32) son de V25 y V26. De H13 solo
se aplica la parte que corrige a F24; la que corrige a F26 va en la ficha de V26. H11 era opcional y se aplica en su forma
mínima (una nota para la voz, sin cambiar la regla 3 del cierre).

### V25 · sp5m3 · Cápsula · «Riesgo en euros: de un evento al año»

> Propuesta del 2026-10-14 (tanda 5), con las opciones recomendadas ya elegidas; falta que Lidia diga qué cambia. La versión
> vigente de escenas y guion será `video/ale-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/ale-halden/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, van al final de esta
> ficha (apartado «Decisiones»); la ronda de la tanda las reúne en su archivo de decisiones. **Revisada el 2026-10-14** con
> `revision-secplus.md` y `reconciliacion.md`: los cambios, en «Cambios de la revisión» (al final); lo que decide Lidia, en
> «Preguntas para Lidia» (justo antes).
>
> **Orden del curso.** Es la primera aparición de PAPER GOVERNOR en un vídeo, en el calendario y en el orden del curso
> (sp5m3 va antes que sp5m4, que será V26). Se presenta desde cero, sin «otra vez»; es V26 la que dice «Y vuelve PAPER
> GOVERNOR…» (`reconciliacion.md`, «Compartido entre V25 y V26», 3). Quien siga el curso llega con todo
> Halden de sp1 a sp4 ya visto, pero el vídeo no remite a ninguno: no nombra el caso de septiembre ni ningún vídeo.
>
> **Esta ficha es de la tanda 5 y se escribe a la vez que V24 (sp3m7, DR), V26 (sp5m4, RTO/RPO) y V27 (s5m3, YARA/Sigma).**
> Dónde acaba V25 y qué deja a V26, en «Dónde acaba V25 y qué es de V26» (más abajo).
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`, `registro` = `docs/superpowers/canon/glass-harbor.md`.

- **Carpeta:** `ale-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo **5.2**
  (cabecera de la lección, `sp/sp5-part2.ts:4-5`, y objetivos `:12-18`) · adversario **PAPER GOVERNOR** (sección sp5,
  `sp/sections.ts:119-125`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · voz del adversario **nueva, con piezas que ya existen** (el motor
  no tiene voz de PAPER GOVERNOR: `video/*/narration.json` → `adversaryVoice` solo la tiene en los otros cuatro): propuesta
  de la reconciliación `"adversaryVoice": { "voice": "sapi/Microsoft Laura", "rate": -1, "fx": "megafonia" }`; reserva,
  `sapi/Microsoft Pablo` con `cifrado` (la propuesta anterior de esta ficha), `rate` 0. Sin efectos nuevos: Laura es la voz
  de RED MARROW (con `telefono`) y de PAPER CRANE (con `machine`) y `megafonia` la textura de BLIND ARCHITECT (con
  Helena, `rate` −2); esta pareja no la usa nadie, y `rate` −1 («lee un acta») la separa de BLIND ARCHITECT (razones y riesgo
  en «Decisiones», 2; **decide Lidia**, tras la prueba de oído) · música `Go On Going - Stayloose.mp3` ·
  `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800.
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "secplus"`, `"adversary": "PAPER GOVERNOR"`, `"lesson": "sp5m3"`, la música de
  arriba y `"tags"`: SLE, ALE, ARO, single loss expectancy, annualized loss expectancy, annualized rate of occurrence,
  exposure factor, asset value, quantitative risk analysis, análisis cuantitativo del riesgo, gestión de riesgos, risk
  management, Security+, SY0-701. Título de YouTube: «SLE, ARO y ALE: cuánto cuesta un riesgo al año | CompTIA Security+ en
  español». Título del bloque de la lección: «Riesgo en euros: de un evento al año».
- **Efectos (`sfx`):** los automáticos del motor (mensaje, tarjetas, capítulos) y cuatro momentos: `sle` («ding», sale el
  coste de un evento), `ale` («ding», sale el coste al año), `fits` («check», el control cuesta menos que la ALE) y `over`
  («block», la barra de 90.000 € pasa la línea de la ALE).
- **Léxico nuevo** (lo confirma Lidia al grabar; **decide Lidia**, opción recomendada: la de abajo, igual que en V26): se
  leen **por letras** `SLE` («ese ele e»), `ALE` («a ele e»), `ARO` («a erre o»), `EF` («e efe») y `AV` («a uve»), porque
  «ale» y «aro» ya son palabras en español y un oyente las leería como «¡ale!» y «el aro». `GOVERNOR` («gávernor»; `PAPER`
  ya está fijado, «péiper», en `video/ach-matriz/lexicon.json`). `GOVERNOR` y `ARO` se leen **igual en V25 y V26**
  (V26 tenía «góvernor» y «aro»; la reconciliación los iguala a «gávernor» y «a erre o»).
  `exposure factor`, `asset value` y `annualized rate of occurrence` se dicen en inglés, siempre después de la idea en
  llano. `EDR` («e de erre») ya está fijado (V20).
- **Lo que se lee no se deletrea:** `R-014`, las cifras en la tabla y las fórmulas van en pantalla; la voz dice «el riesgo del
  servidor de planificación», «el paquete de copias y EDR», «la reconstrucción con alta disponibilidad» y las cifras en
  palabras («cuatrocientos mil euros», «el veinticinco por ciento», «cero coma cinco»). `SLE = AV × EF` y `ALE = SLE × ARO` se
  dicen «el SLE es el valor por el EF». Ninguna excepción. La voz no dice «muelle» a secas ni «muelle norte» (el «muelle 3»
  de V1 y V5 es otra sala; «muelle norte» solo en pantalla, como en la lección) ni «gestionado»: dice «el servidor de
  planificación de grúas» y «copias y EDR».
- **Duración:** suma de `s` **210 s** (6 escenas; `wordBudget` a 2,7 palabras/s: 54, 108, 124, 124, 97 y 59, unas 566). Es la
  estructura de V12, V18 y V20 (dos mensajes, una pregunta, dos escenas con cuenta en pantalla), que con 210 s estimaron unos
  260 s y renderizaron unos 235–250 s (≈ 4:00): dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma) dan
  187–256 s. La suma predice mal el renderizado, así que el primer borrador se mide por los dos lados: si el estimado pasa de
  255 s, se recorta en este orden: primero, en s05, la segunda palanca (el EF a 0,10; queda solo el ARO); después, en s04, la
  frase que compara 90.000 con 100.000 (queda el mensaje y su respuesta corta). Si se acerca a 190 s, se alarga s03 (el
  calendario de diez años, que es la imagen que más cuenta) o se añade el diagnóstico «200.000» que sigue en «Se queda
  fuera». No se rellena.
- **Inserción** (cambiada en la revisión, H7): en `sp/sp5-part2.ts`, lección sp5m3, **después del último check de la lección**
  (el del ALE de 120.000 €, `:164-178`) y antes del párrafo que salta a sp5m4 (`:179-182`), como bloque
  `{ t: 'video', title: 'Riesgo en euros: de un evento al año', youtube: '<id>', poster: 'videos/ale-halden-poster.png', transcript: 'videos/ale-halden-transcript.txt' }`,
  precedido de una línea: «Antes de pasar a la siguiente lección, míralo en el puerto: lo que cuesta un evento, lo que cuesta
  al año y cuándo un control sale a cuenta». Es la pauta del repo (último check, vídeo, párrafo: V5b, V10, V11, V16, V20, V24
  y V26) y la que aplican V24 y V26. **La primera propuesta lo ponía entre el check del SLE (`:143-157`) y la nota de examen
  (`:158-163`), con un check detrás** (`:164-178`), que el vídeo contestaba de antemano: s04 enseña justo su trampa,
  comparar el control con lo que cuesta un evento. Ya no hay excepción: **todo lo que enseña el vídeo va antes en la
  lección**, incluido el cálculo hacia atrás (la nota, `:162`, «Dos»), los cuatro términos y las dos fórmulas (`:105-108`),
  el ejemplo de R-014 entero (`:109-142`), los tres checks anteriores (`:38-52`, `:89-103`, `:143-157`), el del ALE
  (`:164-178`) y la tabla de cualitativo frente a cuantitativo (`:58-88`). El párrafo que sigue (`:179-182`) abre con «un
  cálculo no es una decisión» (`:181`): s05 **no** lo dice con esas palabras ni en voz ni en el sello (ver s05). Se fija en la
  suite `lesson videos` de `src/data/content.test.ts` (`:248`; las líneas de cada vídeo acaban en `:317` con V19) con su
  línea `toBe('sp5m3')`; la suite no mira la posición del bloque. **Numeración:** el bloque ocupa **11 líneas** (el párrafo
  de enlace, 4, y el bloque de vídeo, 7). Las citas de sp5m4 de V26 son las del archivo **sin** este vídeo; al fusionar
  las dos ramas hay que sumarles 11 (`:301` en adelante pasa a `:312`). Las citas de esta ficha también son del archivo
  sin el vídeo (las posteriores a `:178`, q1 a q8 incluidas, se desplazan igual).
- **Enfoque («una casilla roja y un número»):** sin fecha, el comité de riesgos tiene delante el riesgo R-014 en la matriz
  de riesgo (no «mapa de calor», que es el del site survey de V21), en la casilla roja, y alguien pregunta «¿cuánto?». La
  jugadora, en segunda persona, le pone número: lo que cuesta
  un evento, lo que cuesta al año y si el control que se estudia sale a cuenta. **Es un análisis, no un incidente: nada se ha
  cifrado, nada se ha comprado ni se ha decidido.** Registro de análisis, como el «diseño y simulación» de V20: «si un
  ransomware cifrara el servidor», «el control que se estudia». PAPER GOVERNOR llega con dos acuerdos de acta (atajos de despacho), uno por
  capítulo. Sin frase de puente: el vídeo no continúa ningún otro y se entiende solo. Termina en el número y su comparación
  con el coste anual del control; qué se hace con él es de la lección siguiente (sp5m4, V26).
- **Dónde acaba V25 y qué es de V26.** V25 es dueño de **la aritmética** (AV, EF, SLE, ARO, ALE), de **«la ALE es lo que se
  compara con el coste anual del control»** y del cálculo hacia atrás. Acaba con R-014 en **50.000 € al año** y el control de
  20.000 € «sale a cuenta en los números», que es el número con que empieza sp5m4 (`sp/sp5-part2.ts:316`, «terminó con un
  número: 50.000 €… R-014»). **V26 no recalcula** el SLE ni la ALE: arranca de ese número y lo que viene es suyo: el risk
  register, el risk owner, los KRIs y el threshold, apetito frente a tolerancia, mitigate/transfer/accept/avoid (con
  exception y exemption), el reporting y el BIA con RTO, RPO, MTTR y MTBF. V25 **no dice** ninguna de esas palabras ni
  «seguro», ni «dueño del riesgo», ni de dónde sale el ARO más allá de «la frecuencia que se espera». **DR (V24, sp3m7) y
  YARA/Sigma (V27) no se tocan:** las copias solo salen como el nombre de un control en una línea de coste («Backup
  inmutable + EDR gestionado»); no se explica qué es una copia inmutable ni se prueba una restauración.

**Conceptos (3) y su imagen:**

La imagen es un móvil, de la vida cotidiana y a la escala de 1 a 1.000 de las cifras del puerto: 400 € el móvil, 100 € la
pantalla, 50 € al año de golpes esperados, 20 € de funda que se amortiza en un año (se dice así **una sola vez**; no se
repite «al año» en las dos fundas, que no es como se compra una funda). No es del puerto ni de nadie con nombre. No usa ninguna de
las imágenes ocupadas del registro (casco, chaleco, almacén, foco, candado, carné, valla ni garita; §6) ni toca el aparcamiento
(de V21): el móvil se cae en la mano, no se deja en ningún sitio.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | Un evento no se lo lleva todo. El **asset value (AV)** es lo que vale el activo para el negocio (servidor, licencias y datos operativos: `sp/sp5-part2.ts:117`, `:107`); el **exposure factor (EF)** es el **porcentaje** de ese valor que se pierde en **un** evento (0,25: la cuarta parte); y el **SLE = AV × EF** es lo que cuesta **uno** (`:107`, `:122`, nota `:162` «Uno» y «Cuatro», q2 `:195-204`, q8 `:280-294`) | El móvil de 400 €: una caída no te lo destroza entero, se lleva la pantalla, que son 100 €. Perder el valor entero solo pasa con un EF de 1 | «SLE = AV × EF: lo que cuesta un solo evento» |
| 2 | Del evento al año. El **annualized rate of occurrence (ARO)** es una **frecuencia**, no un trozo del valor: 0,5 es una vez cada dos años, nunca «dos veces al año»; y **ALE = SLE × ARO** va después del SLE, en ese orden (`:107`, `:123`, `:138-141`, nota `:162`, q1 `:185-194`, q3 `:205-219`). Hacia atrás, dada la ALE y el ARO, se divide para llegar al SLE (nota `:162`) | La misma caída: una cada dos años. En diez años, cinco golpes esperados; repartidos como caigan, no en fila. Con un golpe de 100 € cada dos años, son 50 € por año en los que no se nota ninguno | «ALE = SLE × ARO: lo que se espera perder al año» · «EF es un porcentaje del valor; ARO, veces al año» |
| 3 | La ALE decide, y es una estimación. Se compara con el **coste anual** del control, porque los dos son anuales (`:107`, `:125-130`, `:132-136`, nota `:162` «Tres», check `:164-178`, q4 `:220-234`); si no sale a cuenta, hace falta otro argumento (obligación legal, seguridad de las personas, o que cubra además otros riesgos, `:107`). Y la cuenta vale lo que valen sus estimaciones: su valor está en obligar a escribir cuánto vale cada cosa y cada cuánto se cree que pasa (`:107`; falsa precisión, `:56`, `:80`) | La funda reforzada de 20 €, que se amortiza en un año, frente a los 50 € de golpes que espera evitarte: sale a cuenta. Una de 90 €, no, aunque «cueste menos que el móvil»: 90 frente a 50, y la cuenta es la que decide, no el precio a ojo. Y si te caes menos de lo que creías, la funda deja de compensar | «El control sale a cuenta si cuesta menos que la ALE» |

**Escenas:** seis, en tres capítulos (Del adjetivo al euro · Del evento al año · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Una casilla roja» | I Del adjetivo al euro | 20 | Sello «comité de riesgos · R-014 · datos ficticios», **sin fecha**. Una matriz de riesgo de tres por tres (no «mapa de calor») con una casilla roja rotulada «R-014 · ALTO». Al lado, la pregunta del comité, sin respuesta: «¿cuánto?». La primera frase habla del comité, no del cálculo («El comité de riesgos tiene una casilla roja, y con una casilla roja no se decide cuánto gastar»); al acabarla, título «El riesgo, en euros al año» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «lo que cuesta un evento · lo que cuesta al año · si el control sale a cuenta». Después la casilla roja se atenúa | La promesa en los primeros 10 s: un «alto» no se compara con el precio de nada (nota `:162` «Cinco»); al acabar sabrás poner el euro y compararlo · `heat, ask, title, promise` |
| s02-evento «Un golpe no se lo lleva todo» | I | 40 | La línea de R-014 rotulada «si un ransomware cifrara el servidor de planificación de grúas del muelle norte» (la de la lección, `sp/sp5-part2.ts:114`), «análisis · sin efectos». El bloque «AV · 400.000 €» con la nota «servidor + licencias + datos operativos». Entra la etiqueta «PAPER GOVERNOR · sección 5» con «vive en los huecos de tu gobernanza» (`sp/sections.ts:123`), presentada desde cero. Mensaje interceptado, en acta: «Se acuerda: el valor del servidor es la pérdida. Queda en acta.». Respuesta de la narradora: poner el valor entero como pérdida es un EF de 1, la pérdida total. El bloque pierde su cuarta parte: «EF · 0,25 · el 25 % del valor, en un solo evento». Resultado, en la línea de debajo: «SLE = AV × EF = 400.000 × 0,25 = 100.000 €», con el rótulo «lo que cuesta UN evento» (`sle`). El móvil de 400 € en miniatura, con la pantalla rota | Un evento no se lo lleva todo; el SLE es lo que cuesta uno; el EF es un porcentaje · `asset, adversary, ef, bite, sle, phone` · **intercept** |
| s03-año «Cuántas veces al año» | II Del evento al año | 46 | El SLE de 100.000 € baja a una línea de diez cuadrados, uno por año. «ARO · 0,5» y, debajo, «una vez cada dos años»; se marcan cinco años de diez, en posiciones desiguales y con el rótulo «esperados, no fijos». Debajo, «ALE = SLE × ARO = 100.000 × 0,5 = 50.000 € al año» (`ale`). Dos tarjetas pequeñas, lado a lado, que no se cruzan: «EF · 0,25 · un trozo del valor» y «ARO · 0,5 · veces al año». Pregunta para pensar, con dos botones: «12.000» y «108.000», sobre «otro riesgo · ejemplo · no es R-014» y «ALE 36.000 · ARO 3». Respuesta: 12.000, porque la ALE es el SLE por el ARO y, hacia atrás, se divide; los 108.000 salen de multiplicar | El ARO es una frecuencia; la ALE es el SLE por el ARO; hacia atrás se divide · `sle-in, years, aro, ale, factors, think, back` · **think** |
| s04-control «Lo que cuesta el control» | II | 46 | Dos barras anuales sobre la misma escala: «ALE de R-014 · 50.000 € / año» y, debajo, «Backup inmutable + EDR gestionado · 20.000 € / año» (la de la lección, `:126-127`), con «ALE que elimina (estimación)». Entre las dos, «50.000 − 20.000 = 30.000 € al año» (`:128`) y el veredicto «en los números, sale a cuenta» (`fits`), con el sello «recomendación al comité · no contratado». Después, una segunda barra de «Reconstrucción en alta disponibilidad · 90.000 € / año» (`:133`) que se pasa de la línea de la ALE (`over`). Mensaje interceptado, en acta: «Se acuerda: el control cuesta menos que un incidente. Queda en acta.». Respuesta de la narradora: el coste del control se compara con la ALE de 50.000, no con los 100.000 de un incidente; una cosa es un golpe y otra, un año (con ese atajo hasta los 90.000 «pasarían»). «Solo con estos números, no sale» y la nota pequeña «o hace falta otro argumento: una obligación legal, la seguridad de las personas, o que cubra además otros riesgos». El móvil con la funda de 20 € y la de 90 € (la de 20 se dice «se amortiza en un año»; la de 90, sin repetir «al año») | La ALE se compara con el coste anual; una opción más cara que la ALE necesita otra razón · `bars, control, net, fits, alt, over, intercept, annual` · **intercept** |
| s05-aguanta «¿Y si nos equivocamos?» | II | 36 | La misma cuenta, ahora con dos palancas que se mueven: «ARO 0,5, ahora 0,2» y la ALE cae a «20.000 €», **igual que el control**: el rótulo «aquí empata». Por debajo, el control cuesta más de lo que evita. Segunda palanca, «EF 0,25, ahora 0,10»: otra vez 20.000 €. Los dos ejes con su lectura: «0,2 · una vez cada cinco años» y «0,10 · el 10 % del valor». Rótulo: «la cuenta vale lo que valen sus estimaciones». Sello final: «R-014 · 50.000 € al año · una estimación para comparar». **Ya no cita «un cálculo no es una decisión»** (`:181`): con la inserción tras el último check, esa frase abre el párrafo que viene justo después del vídeo y no se adelanta ni en voz ni en pantalla (H7) | La ALE es una estimación; el EF y el ARO son cosas distintas aunque los dos se escriban 0,x; hasta dónde aguanta la cuenta · `lever, aro, empate, ef, below, estimate, stamp` |
| s06-recap «Tres reglas» | III Para el examen | 22 | Tres tarjetas de reglas, cada una con su icono (el móvil con la pantalla rota · el calendario de diez años · las dos barras anuales); tarjeta final Alertópolis con **una sola tarea**: «Tu turno: Risk Math» (spl5c). Sin «las preguntas de la lección» en la tarjeta ni en la voz (H8) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 5.2), una por escena de s02 a s05, cada una con su cue antes de la última frase de la
  escena (`examTiming: sentence-end`):
  - «SLE = AV × EF: lo que cuesta un solo evento» (s02) (43)
  - «ALE = SLE × ARO: lo que se espera perder al año» (s03) (47)
  - «El control sale a cuenta si cuesta menos que la ALE» (s04) (51)
  - «EF es un porcentaje del valor; ARO, veces al año» (s05) (48). Es la nota de examen «Uno» (`sp/sp5-part2.ts:162`) y la
    confusión que más puntos cuesta; sale en s05 y no en s03 porque s05 es donde los dos números 0,x se mueven por
    separado, y en s03 solo se ponen lado a lado.
- **Pregunta para pensar** (`holdMs` 4500): «ALE de 36.000 y ARO de 3: ¿cuánto es el SLE?» (s03) (44). Con dos botones
  («12.000» y «108.000»), llega con las dos cifras en pantalla y sin nada que la conteste. Respuesta: 12.000, porque
  ALE = SLE × ARO y, hacia atrás, SLE = ALE ÷ ARO (36.000 ÷ 3 = 12.000); los 108.000 son multiplicar. **No es una pregunta de
  la lección**: el check `:164-178` pide la ALE a partir del SLE y el ARO, y q1 y q4 también van hacia delante; el cálculo
  hacia atrás solo está en la nota (`:162`), sin ejercicio. Y **no usa cifras de R-014** a propósito: con las de R-014 se
  contestaría de memoria (los 100.000 acaban de salir en pantalla). El título de la escena («Cuántas veces al año») no da
  la respuesta. Las cifras son un ejemplo sin activo ni dueño: no son de Halden.
- **Mensajes interceptados** (PAPER GOVERNOR, `holdMs` 3800; uno en I y otro en II, ninguno en el cierre; sin cifras ni siglas,
  para que la voz de SAPI no tenga que leerlas, como el «9,8» de V18). **Registro de acta impersonal, sin tuteo**, de la
  forma «Se acuerda: … Queda en acta.», el mismo en los cuatro mensajes de V25 y V26 (reconciliación, «Compartido», 2):
  - s02: «Se acuerda: el valor del servidor es la pérdida. Queda en acta.» (63). El error concreto que corrige la narradora:
    tomar el valor del activo como la pérdida de un evento (error 1 de `:139`, q2). Solo valdría con un EF de 1.
  - s04: «Se acuerda: el control cuesta menos que un incidente. Queda en acta.» (68). El error: comparar el coste anual del
    control con lo que cuesta **un** evento (el SLE) en vez de con la ALE, que es anual. Con ese atajo hasta el control de
    90.000 € «pasa» (90.000 < 100.000) y no debería (nota `:162` «Tres», check `:164-178`).
  Ninguno tutea ni da órdenes: son lo que el acta registra, como los mensajes sin persona de NULL CIPHER y BLIND ARCHITECT,
  y no el imperativo de SILENT PAGER y RED MARROW. Ninguno llama «analista» a la jugadora (el anuncio del jefe de sp5
  sí la llama «analista», `sp/sections.ts:123`, pero es del jefe, no de ella; es el tic de HOLLOW LANTERN en GCTI y no se
  hereda). **«Queda en acta.» es una coletilla propuesta**, como el «Lógico.» de NULL CIPHER, el «Confía en mí.» de RED MARROW
  y el «Menos es más.» de BLIND ARCHITECT; **decide Lidia** (ver «Preguntas para Lidia» y «Decisiones», 3), y V26 la hereda.
  El primer mensaje es la frase de la prueba de oído (sin cifras ni siglas, 63 caracteres).
- **Cierre:** tres reglas y una sola tarea.
  1. Un evento no se lo lleva todo: el SLE es el valor del activo por el EF, y el EF es un porcentaje.
  2. Al año, se multiplica por el ARO, y el ARO es cuántas veces al año: 0,5 es una vez cada dos años. Hacia atrás, se divide.
  3. Se compara la ALE con lo que cuesta el control **al año**. Si no sale, hace falta otro argumento, y la cuenta vale lo que
     valen sus estimaciones.

  **Tarea (una sola, H8):** el laboratorio Risk Math (spl5c), que pone un riesgo del puerto y ocho afirmaciones
  (`sp/labs-sp5.ts:36-45`, datos `:203-251`). La tarjeta final y la voz del cierre solo nombran esa. Las preguntas de la
  lección (8) siguen en el texto de la lección y el vídeo no las propone: tocan el vídeo cinco, q1 (ALE), q2 (SLE), q3 (ARO),
  q4 (decisión) y q8 (EF); q5, q6 y q7 son de cualitativo, cadencias y controles ya existentes, y el vídeo no las trata.
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído o leerá justo después):
  - Identificación del riesgo (activos, amenazas, vulnerabilidades y controles existentes) y las magnitudes probability,
    likelihood e impact (`sp/sp5-part2.ts:24-28`, q7 `:265-279`). El vídeo parte de un riesgo ya identificado.
  - Las cuatro cadencias, ad hoc, recurring, one-time y continuous (`:29-37`, check `:38-52`, q6 `:250-264`).
  - La tabla completa de cualitativo frente a cuantitativo y la falsa precisión como concepto con nombre (`:53-88`, check
    `:89-103`, q5 `:235-249`); solo sale la idea de que «alto» no se compara con el precio de nada, en s01, y la frase de la
    estimación en s05.
  - El diagnóstico «200.000»: tres errores distintos (tomar el valor como SLE y multiplicar por 0,5; dividir el SLE por el
    ARO; leer 0,5 como dos veces al año) dan la misma cifra, 200.000 €. Es la lista de errores de la lección (`:138-141`)
    puesta en una línea. Candidato a entrar en s03 si el primer borrador queda corto; **si entra, destripa del todo dos
    afirmaciones de spl5c** (`sp/labs-sp5.ts:234-243`).
  - El nombre «risk register» y todo lo de la lección siguiente (ver «Dónde acaba V25»).
  - Cuánto reduce un control real (parte de la ALE, no toda): la lección habla de «la ALE que elimina» (`:127`) y no desarrolla
    el control que solo quita una parte. **A verificar con el material oficial; no entra en tarjetas ni en la voz.**
- **Laboratorios:** el único relacionado es **spl5c, «Risk Math»** (`sp/labs-sp5.ts:36-45`, datos `:203-251`), de tipo `select`:
  ocho afirmaciones, cuatro correctas. Comparte con la lección las cifras de R-014 (400.000 €, EF 0,25, ARO 0,5, control de
  20.000 €) pero con **otro activo**: el laboratorio habla del «sistema de gestión de la terminal de contenedores»
  (`:207`) y la lección, del «servidor de planificación de grúas del muelle norte» (`sp/sp5-part2.ts:114`); el vídeo usa
  el de la lección (ver «Contradicción nueva»). Al ya ejercitar la misma decisión (penalización L), el vídeo no juega a
  elegir cuatro de ocho, y aporta lo que el laboratorio no tiene: la cadena paso a paso con una imagen, el calendario de
  diez años que enseña por qué 0,5 no es dos veces al año, el cálculo hacia atrás (que el laboratorio no pide) y hasta dónde
  aguanta la cuenta. Tres precauciones:
  - **El vídeo repasa lo que la lección y el laboratorio comparten, y no lo oculta (H17).** Dice los números de R-014
    (100.000 y 50.000) y que 20.000 < 50.000, que son los de la lección (`:122-130`) y las tres primeras afirmaciones de
    spl5c (`:210-223`), y nombra como errores los de dos incorrectas («el SLE es 400.000», s02, y «ARO 0,5 = dos veces al
    año», s03 y s05). Por eso la tarea del cierre queda como repaso de lo que se acaba de ver, y se asume (penalización L): el
    laboratorio aporta ahí lo que el vídeo no, elegir cuatro de ocho sin guía. No trata la cuarta afirmación (seguro,
    transfer, `:225-228`) ni la del CVSS (`:245-247`, es de la lección sp4m5).
  - **No sale «seguro»**: la cuarta afirmación del laboratorio es transfer, y es de sp5m4 (V26).
  - **El ejemplo de la pregunta para pensar (36.000 y 3) no es ninguno de los de la lección ni del laboratorio**: ni
    el del check (30.000 y 4, `:167`), ni q1 (40.000 y 3, `:189`), ni q4 (600.000, 0,5 y 75.000, `:224`).

**Canon nuevo que fija V25** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **El comité de riesgos mira R-014 con la cuenta de la lección, sin fecha en pantalla ni en voz.** La lección la fecha el
  03-09-2026 (`sp/sp5-part2.ts:113`; registro §2, tabla «fondo», `registro:135`): V25 **no repite esa fecha** (ver «Decisiones», 1).
  El vídeo solo fija que los números de R-014 (AV 400.000 €, EF 0,25, ARO 0,5, SLE 100.000 €, ALE 50.000 €, control de 20.000 €
  al año y la alternativa de 90.000 €) son **un análisis que se presenta al comité, sin decisión tomada**: nada se ha
  contratado ni puesto en marcha, y el vídeo lo dice con «recomendación al comité · no contratado».
- **Canon deducido** (cálculo propio, no lo dice ninguna fuente; el registro lo anota como «(deducido)»): la ALE de R-014
  iguala el coste del control con un ARO de 0,2 (una vez cada cinco años) o con un EF de 0,10; con ARO 0,5, en diez años se
  esperan cinco eventos, 500.000 €, frente a 200.000 € de control (no sale en pantalla); el control de 90.000 € cuesta
  40.000 € al año más de lo que evita (tampoco sale). Ninguna es una cifra de Halden: son aritmética de los datos de la lección.
- **PAPER GOVERNOR**, primera aparición. Voz propuesta (reconciliación): Laura con `megafonia`, `rate` −1; reserva, Pablo con
  `cifrado`, `rate` 0; decide Lidia tras la prueba de oído. Dos acuerdos, uno por capítulo, en **registro de acta
  impersonal**: «Se acuerda: … Queda en acta.» (coletilla propuesta; V26 la hereda y dice «vuelve»). Presentación de la
  narradora **desde cero** con la frase del anuncio del jefe de sp5 («vive en los huecos de tu gobernanza»,
  `sp/sections.ts:123`) y, en pantalla, «PAPER GOVERNOR · sección 5». Sin IP, dominio ni equipo; no ataca nada.
- **La valoración cualitativa «ALTO» de R-014** (la casilla roja de s01): la lección no da ninguna valoración cualitativa de R-014
  (`:113-141` solo trae la cuantitativa); es un rótulo nuevo, solo en pantalla y sin voz. Si no se quiere, basta la casilla roja.
- **El ejemplo de la pregunta para pensar** («ALE 36.000 · ARO 3»): rotulado «otro riesgo · ejemplo · no es R-014»; no es
  de nadie ni del registro.
- **Comprobado contra la cronología:** nada de V25 se fecha. El 3-9-2026 es jueves (Node), el día de la tarde de V1; por eso
  no sale. Nada choca con ningún hecho fechado de §2. **La lección sí lo fecha** (`:113`, «03-09-2026 · comité de riesgos
  del puerto»; `registro:135`) y quien ve el vídeo acaba de leerlo (H18): el vídeo no lo dice y la voz no lo vincula con
  V1; **la voz no dice «hoy», «ese día» ni «aquel día»**.

**Contradicción nueva (para el registro, §5):** el laboratorio spl5c y la lección usan **las mismas cuatro cifras** (400.000 €, EF
0,25, ARO 0,5, control de 20.000 €) para dos activos distintos: «sistema de gestión de la terminal de contenedores»
(`sp/labs-sp5.ts:207`) y «servidor de planificación de grúas del muelle norte» (`sp/sp5-part2.ts:114`). El primero se lee fácil
como `srv-tc-app03` («servidor de la terminal de contenedores», `registro:178`). V25 no los junta ni arregla: usa el de la
lección y calla el del laboratorio. Cambio propuesto, fuera de esta ficha: que el laboratorio hable del mismo servidor que la
lección (o de otro activo con otras cifras).

**No se toca:**
- **La fecha del 3-9 y el caso.** La tarde de ese jueves es la de `OPS-WS-14`, Lucía y el correo (V1; `registro:50-52`):
  V25 no fecha el comité, no dice «aquel día» ni «esa mañana», y **nunca** sugiere que el comité «lo vio venir» ni que R-014
  guarde relación con septiembre. Tampoco `IR-2026-0147`, `srv-tc-app03`, `svc_tosreport`, los 38 GB ni el 4-9. Lo de
  septiembre fue una salida de datos, otra cosa: el vídeo no lo compara con R-014 y la voz no dice «como pasó», «habría
  frenado» ni si hubo o no ransomware.
- **El servidor de R-014 es de planificación, no de control, y no se dibuja conectado a nada.** Ni OT, ni PLC, ni esclusas, ni
  el servidor de control de grúas que habla con un dominio desconocido (`sp/sp2-part1.ts:147`; `registro:846`, `:800`), ni la
  red de las bombas de V16, ni zonas ni VLAN ni equipo. Se dice «servidor de planificación», no «sistema de control».
- **La vulnerabilidad del riesgo.** La lección escribe «aprovechando una VPN sin MFA» (`:27`): V25 **no la usa**. V17 no dice cómo se
  inicia sesión en la VPN y la MFA del proveedor de identidad es del 30-11 (V10); el vídeo solo dice «un ransomware cifra el
  servidor», que es la línea del ejemplo (`:114`).
- **El dosier de PAPER GOVERNOR** (`sp/sections.ts:125`): ni «contratista con acceso perpetuo» ni «sin due diligence» ni «el
  puerto vuelve a operar». Tampoco «GH». De su anuncio (`:123`) solo sale «vive en los huecos de tu gobernanza»; «riesgos sin
  registro» queda para V26 y «un proveedor sin contrato» no sale. La narradora no dice quién es GLASS HARBOR.
- **La voz de los otros cuatro:** ninguna textura nueva. Laura con `megafonia` no es la de RED MARROW (Laura con `telefono`),
  ni la de PAPER CRANE (Laura con `machine`), ni la de BLIND ARCHITECT (Helena con `megafonia`, `rate` −2); si en la prueba
  de oído se confunde con alguna, ver la reserva (Pablo con `cifrado`, que tampoco es la de SILENT PAGER ni la de NULL CIPHER).
- **Seguro, transfer, mitigate, accept, avoid, risk register, risk owner, KRI, appetite, tolerance, RTO, RPO, MTTR, MTBF, BIA.**
  Todo es de V26. «Control» sí; «mitigar» no se dice, porque en el examen es una estrategia con nombre. El puerto no tiene ni
  deja de tener seguro (`registro:614`).
- **Los equipos y los hechos de otros vídeos:** el ERP (V20), el portal de reservas y su noche (V10–V12, V16), `srv-msg01`,
  `srv-msg02` y `cam-nvr-02` (V18), HALDEN-OPS y las tabletas (V21), el túnel y la VPN (V17), el proveedor de identidad y la
  MFA del 30-11 (V10). R-014 sale como identificador **solo en pantalla**.
- **La imagen del móvil no es el «móvil de guardia»** de V5b (`registro:86`) ni «tu móvil» del segundo factor hipotético de V6
  (`registro:428-430`): aquí el móvil solo se cae. Sin segundo factor, sin guardia, sin llamadas.
- **«El control que se estudia» no es la mejora de V5** («gestor de contraseñas con rotación» ni «agente en todas las estaciones
  de administración», `registro:276`) ni dice nada de si el puerto tiene o no copias o EDR gestionado: es la línea de coste de
  la lección (`:126`) y nada más. **«Gestionado» solo en pantalla** (H20): la voz dice «copias y EDR» y nunca «gestionado por
  un proveedor» (un EDR gestionado es un servicio de tercero, territorio del dosier de PAPER GOVERNOR y de sp5m5); y V1 y V5
  ya tienen un EDR (el que aísla `OPS-WS-14` a las 16:11, `registro:56`) y copias (V5 restaura la del 2-9, `registro:76`):
  el vídeo no dice si el puerto las tiene.
- No se culpa a nadie: ni a quien puso el valor del servidor ni a quien estimó la frecuencia. La cuenta es «una estimación
  sobre estimaciones» (`:107`), no un reproche.
- Ninguna IP, dominio, cuenta ni equipo con nombre en pantalla (R-014 y el «muelle norte» son identificadores de la lección).

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`, por `check-v25-fix.mjs`, que lee
esta ficha; tras la revisión de 2026-10-14):
- Duración: suma 210 s; render esperado 235–250 s, dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma)
  dan 187–256 s: el alto cabe; el bajo queda 3 s por debajo del mínimo, pero V12, V18 y V20, con la misma estructura,
  estimaron por encima de su suma (unos 260 s con 210), así que se espera lo contrario. Si el primer borrador se acerca a 190,
  se alarga s03.
- 6 escenas en 3 capítulos (máximo 3). 3 conceptos (2–3), cada uno con como mucho dos tarjetas (1, 2 y 1).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última; de 43 a 51 caracteres (máximo 58), sin
  `{}[]|<>`, flechas, marcas, viñetas ni emoji (`×` y `;` no están en la lista de símbolos prohibidos).
- 1 pregunta para pensar (exactamente 1), 44 caracteres (máximo 48), `holdMs` 4500.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; de 63 y 68 caracteres (máximo 70),
  sin cifras ni siglas ni `{}[]|<>`, flechas, marcas ni emoji (`:` y `.` no están en la lista); `holdMs` 3800 (2500–4500);
  `video.json` lleva `"adversary": "PAPER GOVERNOR"`. Ninguno comparte segmento con la pregunta. Con `rate` −1 la voz
  dura algo más: se mide al voicear y, si un mensaje no cabe en 3800, `holdMs` sube (máximo 4500).
- Cues de `sfx`: `sle` («ding»), `ale` («ding»), `fits` («check») y `over` («block»), cada uno en su escena; los tres sonidos
  existen en `video/engine/sfx/sfx.json` (`ding`, `check`, `block`); sin cue repetido ni inexistente.
- Cierre: una sola tarea (Risk Math, spl5c); 3 reglas.
- Inserción: tras el último check de la lección (`:164-178`), 11 líneas de bloque + párrafo de enlace.
- `wordBudget` por escena (`s` × 2,7): s01 54 · s02 108 · s03 124 · s04 124 · s05 97 · s06 59 (total 566).
- Título antes de los 12 s: la primera frase de s01 («El comité de riesgos tiene una casilla roja, y con una casilla roja no
  se decide cuánto gastar») tiene 18 palabras, unos 7 s a 2,7 palabras/s; el título entra hacia los 8 s. Si cae después de los
  12 s, se quita «y con una casilla roja no se decide cuánto gastar».
- Sin identificadores en la voz: `R-014` solo en pantalla; sin hosts, IP ni cuentas.

**Notas para el guion:**
- **s02.** La narradora presenta a PAPER GOVERNOR con una sola frase y su etiqueta (el anuncio del jefe de sp5, `sp/sections.ts:123`,
  sin el resto del texto). La corrección del mensaje es «eso sería un EF de uno: perderlo todo».
- **s03, el ARO.** El calendario enseña un valor esperado, no un horario: «una vez cada dos años» no quiere decir «el año que
  viene no pasa». Cinco marcas en diez años, en posiciones desiguales, y «esperados, no fijos».
- **s04, «sale a cuenta».** Es una recomendación en los números, no una compra: «recomendación al comité · no contratado». El
  vídeo no dice que el comité lo apruebe ni que el puerto lo contrate (el registro llama «plan» a lo que aún no funciona).
- **s05, el empate.** Con la ALE igual al coste, el control «cuesta lo mismo que lo que evita»: no se dice ni «justificado» ni «no
  justificado» en el empate, porque la lección no lo dice (`:107`: «menos que» y «más que»). La lectura por debajo de 0,2 sí:
  «cuesta más de lo que evita». Es aritmética de la lección, **no un punto de examen**: sin tarjeta.
- **Palabras que no se dicen:** «mitigar», «transferir», «aceptar», «seguro», «dueño del riesgo», «registro de riesgos» (V26);
  «ransomware» sí, pero siempre en condicional («si cifrara»). Y, por la revisión: «hoy», «ese día» y «aquel día» (H18);
  «muelle» a secas y «gestionado» (H32, H20); «mapa de calor» (H19; es «la matriz de riesgo»); «un cálculo no es una
  decisión» (H7, ni en voz ni en pantalla); y «otra vez» y «vuelve» referidos a PAPER GOVERNOR (es su primera aparición).

**Decisiones** (con la alternativa descartada):
1. **Números de la lección, sin fecha en pantalla.** Los números salen de R-014 (`:116-136`), que son los que enlaza sp5m4 en su
   primera línea (`:316`, 50.000 €) y los únicos con canon existente: ninguna cifra nueva de Halden. La fecha de la lección
   (03-09-2026, `:113`) es la del jueves del correo de Lucía; V25 no la pone. Descartado **caso nuevo** (otro activo y otras
   cifras, p. ej. otro riesgo del comité): serían cuatro cifras y un activo de canon nuevo, con riesgo de chocar con el registro
   de riesgos que escribe V26 y con el hilo «50.000 €» con que empieza sp5m4; y la penalización L del ranking no se paga por
   usar el mismo ejemplo (el laboratorio juega a elegir, el vídeo no). Descartado también **fechar el vídeo el 3-9 con una frase
   de «sin relación con la tarde»**: la frase misma ya los junta. Descartado **volver a fechar R-014** más tarde: contradice
   la cabecera de la lección. Lo que el caso nuevo habría dado y el vídeo da igual es la variación: la pregunta para pensar y
   la sensibilidad usan cifras o palancas que ni la lección ni el laboratorio traen.
2. **Voz de PAPER GOVERNOR: Laura con `megafonia`, `rate` −1 (reserva: Pablo con `cifrado`, `rate` 0).** Cambiada en la
   reconciliación; la ficha original proponía Pablo con `cifrado`. Razón: el dosier dice «desenmascarada»
   (`sp/sections.ts:125`) y la regla de la tanda 3 es que la voz fija el género (Helena para NULL CIPHER y BLIND ARCHITECT);
   es una pareja que no usa nadie y no pide efecto nuevo (las cuatro texturas están ocupadas y no se admiten nuevas, así
   que la nueva comparte una pieza). Comparte la voz base con RED MARROW (`telefono`) y PAPER CRANE (`machine`) y el efecto
   con BLIND ARCHITECT (Helena, `rate` −2); `rate` −1 («lee un acta») la separa de BLIND ARCHITECT. Descartado **Pablo
   con `cifrado`** como primaria (suena a hombre y, sin `machine`, nada enmascara el tono; queda de reserva: es la más
   lejana de las cinco existentes en voz, textura y espacio), **Laura con `cifrado`** (más cerca de NULL CIPHER por la
   textura, y Laura ya es de dos adversarios), **Helena con `telefono`** (Helena ya es de dos adversarios, y `telefono` y
   `megafonia` son las dos bandas recortadas que la revisión de V16 y V17 ya vio parecidas) y **Pablo con `telefono` o
   `megafonia`**. **Riesgo:** que suene a RED MARROW o a BLIND ARCHITECT; el dosier de sp5 es el que junta a GLASS HARBOR en
   una sola operación (`registro:346`), y dos adversarios que suenan igual lo sugieren sin destriparlo. Es una decisión
   de Lidia (ver «Preguntas para Lidia»). **Prueba de oído antes de congelar** (`revision-secplus.md`, «Voz»): el primer
   mensaje, «Se acuerda: el valor del servidor es la pérdida. Queda en acta.», con las parejas candidatas y las tres anclas
   (NULL CIPHER, BLIND ARCHITECT y RED MARROW), una detrás de otra, también en contexto y con la compresión de YouTube.
3. **Coletilla «Queda en acta.».** Propuesta (y, en la reconciliación, ya puesta en los cuatro mensajes): cada adversario con
   voz propia tiene una (NULL CIPHER, RED MARROW, BLIND ARCHITECT) y el registro de PAPER GOVERNOR es el del acta. Descartado
   **sin coletilla**, como SILENT PAGER, cuyo registro se cuidó de no tener firma sin decidirla (`registro:616`): V18
   explica que una coletilla es decisión de Lidia, y aquí es la primera aparición. Si Lidia no la quiere, los dos mensajes
   acaban en el punto anterior («Se acuerda: …») y el resto no cambia. Con coma o sin coma delante, se prueba en la prueba
   de oído.
4. **El móvil, no un barco ni un almacén.** Imagen cotidiana a escala 1 a 1.000 de las cifras; no usa ninguna de las
   ocupadas. Descartados un coche aparcado (V21 deja el aparcamiento «sin coches», `registro:774`), una temporal (el mar de V18) y
   un contrato de mantenimiento (ningún proveedor ni técnico de mantenimiento con nombre, `registro:364`).
5. **El cálculo hacia atrás como pregunta, con cifras ajenas.** La lección solo lo dice en la nota (`:162`) y no tiene ejercicio.
   Descartada la pregunta «¿qué es el EF?» o «¿cuánto es el ARO?» (q3 y q8 las contestan) y descartada la misma pregunta con las
   cifras de R-014 (se contesta de memoria).
6. **El vídeo después del último check de la lección, no antes de la nota de examen.** (Cambiada en la revisión, H7.) El brief
   pedía «después de los checks y antes de la nota», pero en esta lección hay un check detrás de la nota (`:164-178`) que
   el vídeo contestaría de antemano: enseña la misma cadena y la trampa del check. Descartado **antes de la nota** (la
   primera propuesta: «es lo que la nota resume») por esa razón, y porque V24 y V26 aplican el criterio contrario; descartado
   **tras la nota y antes del check**, que lo deja igual de contestado. El vídeo va entre el check del ALE y el párrafo que
   salta a sp5m4, con la línea de enlace «Antes de pasar a la siguiente lección, míralo en el puerto: …».

**Riesgos de solape con V26 y los demás** (para quien revise la tanda):
- **V26 (sp5m4, RTO/RPO), el principal.** (a) R-014 y 50.000 € salen en los dos; V26 empieza ahí (`:316`) y no debe recalcular. (b) La
  tabla de V26 (`:349-377`) dice que mitigar es la respuesta equivocada cuando «el coste del control supera con creces la ALE»
  (`:356`): es la regla de V25 s04; V26 la nombra como criterio de elección, V25 la enseña como cuenta. (c) PAPER GOVERNOR:
  los dos vídeos usan **la misma voz, el mismo registro de acta y la misma coletilla** (reconciliación): V25 presenta
  desde cero y V26 dice «Y vuelve PAPER GOVERNOR…» (V25 va justo antes en el curso, H4); `GOVERNOR` («gávernor») y `ARO`
  («a erre o») se leen igual en los dos. Si V26 se viera antes que V25, su «vuelve» no tendría a qué volver, pero la
  presentación completa de V26 sigue en pantalla y se entiende sola. (d) «Backup inmutable» aparece aquí como etiqueta de coste y
  en la tabla de V26 como ejemplo de mitigación (`:355`, «copias inmutables» en «el sistema de asignación de atraques»):
  son activos distintos; V25 no los junta.
- **V24 (sp3m7, DR).** Ninguno salvo la palabra «copias» en la etiqueta del control. V25 no dice RTO ni «restaurar».
- **V27 (s5m3, YARA/Sigma).** Ninguno: otra pista.

**Preguntas para Lidia** (decide Lidia; la opción recomendada va primero):
1. **Voz de PAPER GOVERNOR.** Recomendada: Laura con `megafonia`, `rate` −1 (femenina, como el dosier; pareja nueva sin efecto
   nuevo). Alternativa: Pablo con `cifrado`, `rate` 0 (la más lejana en voz, textura y espacio, pero suena a hombre). Se
   decide tras la prueba de oído de `revision-secplus.md` («Voz»), con el primer mensaje y las tres anclas, y vale para
   V25 y V26.
2. **Coletilla «Queda en acta.».** Recomendada: sí, en los cuatro mensajes de V25 y V26 (como «Lógico.», «Confía en mí.» y
   «Menos es más.»). Alternativa: sin coletilla, y los mensajes acaban en «Se acuerda: …».
3. **Pronunciaciones** al grabar. Recomendadas: `GOVERNOR` «gávernor»; `ARO` «a erre o»; `SLE` «ese ele e»; `ALE`
   «a ele e»; `EF` «e efe»; `AV` «a uve»; y V26 las usa igual. Alternativa para `ARO`: «aro» (la de V26 antes de la
   reconciliación), que un oyente confunde con «el aro».

**Hallazgos no aplicados:**
- **H17, segunda opción** (cambiar las cifras de s03 y s04 por unas propias y dejar R-014 solo en el hook): no se aplica. Rompería
  el hilo «50.000 €» con que empieza sp5m4 (`sp/sp5-part2.ts:316`) y reabriría el caso nuevo que la decisión 1 descartó. Se
  aplica la primera opción (decirlo con claridad en la ficha, precaución de «Laboratorios»).
- **H3** no pide nada a esta ficha: sus cuatro cues (`sle`, `ale`, `fits`, `over`) ya son cues de su escena y los tres
  sonidos existen en `sfx.json`.
- **H4, «V26 dice vuelve»:** es de la ficha de V26; aquí solo se deja constancia (no se toca ese archivo).

**Cambios de la revisión** (2026-10-14; `revision-secplus.md` y `reconciliacion.md`):
- **H2** · Voz de PAPER GOVERNOR a Laura con `megafonia`, `rate` −1, con Pablo con `cifrado` de reserva; registro de acta
  impersonal («Se acuerda: … Queda en acta.»); pronunciaciones `GOVERNOR` y `ARO` iguales a las de V26. Los dos mensajes
  reescritos: «Se acuerda: el valor del servidor es la pérdida. Queda en acta.» (63) y «Se acuerda: el control cuesta menos
  que un incidente. Queda en acta.» (68), cada uno con el error concreto que corrige la narradora. Decisiones 2 y 3,
  canon nuevo, «No se toca» y enfoque coherentes; lo que decide Lidia, en «Preguntas para Lidia».
- **H4** · Presentación desde cero (sin «otra vez»), V26 dice «vuelve»; reflejado en cabecera, canon nuevo, escena s02 y
  riesgos de solape (c). `vuelve`/`otra vez` quedan en las palabras que no se dicen.
- **H7** · El vídeo pasa a ir después del último check (`:164-178`) y antes del párrafo que salta a sp5m4 (`:179-182`), con
  la línea «Antes de pasar a la siguiente lección, míralo en el puerto: …»; desaparece la excepción del cálculo hacia atrás;
  decisión 6 reescrita; el sello final de s05 ya no cita «un cálculo no es una decisión» (`:181`).
- **H8** · El cierre y la tarjeta final de s06 dan una sola tarea (Risk Math, spl5c); las preguntas de la lección quedan en
  el texto de la lección.
- **H17** · La precaución «el vídeo no trae ninguna afirmación del laboratorio» se sustituye por el reconocimiento de que
  repasa lo que lección y laboratorio comparten (el cierre queda como repaso, asumido).
- **H18** · Añadido que la lección fecha el comité el 3-9, que el vídeo no lo dice ni lo vincula con V1, y «hoy», «ese día»
  y «aquel día» fuera de la voz.
- **H19** · «Funda que se amortiza en un año», dicho una vez, sin repetir «al año» en las dos fundas; «matriz de riesgo»
  en lugar de «mapa de calor» (eco con el site survey de V21).
- **H20** · «Gestionado» solo en pantalla; la voz dice «copias y EDR».
- **H31** · Numeración: el bloque más el párrafo de enlace ocupan 11 líneas (4 + 7); las citas de la ficha y las de V26 son
  del archivo sin el vídeo.
- **H32** · La voz no dice «muelle» a secas; «el servidor de planificación de grúas».
- **Comprobación de límites** recontada con `check-v25-fix.mjs` (mensajes 63 y 68; tarjetas 43, 47, 51 y 48; pregunta 44;
  `wordBudget` 566; suma 210 s); sin otro cambio de cifras.

### V26 · sp5m4 · Cápsula · «RTO, RPO, MTTR y MTBF: lo que se promete y lo que se mide»

> Propuesta del 2026-10-14 (tanda 5), con las opciones recomendadas ya elegidas; falta que Lidia diga qué cambia. La versión
> vigente de escenas y guion será `video/bia-halden/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/bia-halden/out/script-notes.md`. Las decisiones, con lo descartado, van dentro de esta ficha (apartado «Decisiones»);
> no hay `decisiones-V26.md`.
>
> **Orden del curso.** sp5m4 es la segunda lección de riesgo de sp5, detrás de sp5m3 (ALE, V25) y antes de sp5m5 (terceros):
> quien sigue el curso ve V25 antes que V26. **V25 presenta a PAPER GOVERNOR desde cero**; V26 dice «Y vuelve PAPER GOVERNOR,
> que vive en los huecos de tu gobernanza» (reconciliación, punto 3; revisión H4), como V12 y V17 con NULL CIPHER y BLIND
> ARCHITECT, que son lecciones contiguas. La presentación completa sigue en pantalla («PAPER GOVERNOR · sección 5» y la frase del
> jefe de sección), así que el vídeo se entiende solo. Voz, registro y pronunciaciones son **canon compartido** con V25 (ver
> «Adversaria y voz»). No nombra ningún vídeo ni el caso de septiembre; el único guiño a V25 es ese «vuelve».
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`, `reg` = `docs/superpowers/canon/glass-harbor.md`,
> `v5/` = `video/ir-halden/`, `v5b/` = `video/ir-halden-pruebas/`, `v6/` = `video/iam-halden/`.

- **Carpeta:** `bia-halden` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) · objetivo **5.2**
  (comentario de cabecera de la lección, `sp/sp5-part2.ts:298-299`) · adversaria **PAPER GOVERNOR** (sección sp5,
  `sp/sections.ts:120-125`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música `Go On Going - Stayloose.mp3` · `"examTiming": "sentence-end"`;
  pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3800 · en `video.json`, `"lesson": "sp5m4"` y
  `"adversary": "PAPER GOVERNOR"`.
- **Etiquetas** (`video.json`, clave `"tags"`): RTO, RPO, MTTR, MTBF, BIA, business impact analysis, recovery time objective,
  recovery point objective, continuidad de negocio, business continuity, gestión de riesgos, Security+.
- **Título de YouTube:** «RTO, RPO, MTTR y MTBF: lo que se promete y lo que se mide | CompTIA Security+ en español» (88
  caracteres). Título del bloque de la lección y de la tarjeta final: «RTO, RPO, MTTR y MTBF: lo que se promete y lo que se
  mide» (57). Composición `BiaHalden`, póster `BiaHaldenPoster`.
- **Efectos (`sfx`):** los automáticos del motor y cuatro momentos. `sfx` es un mapa **cue → sonido**: la clave tiene que ser
  un cue de una sola escena (`sfxMapErrors`, `video/engine/scripts/lib/sfx.mjs:36-60`) y el sonido, uno de `video/engine/sfx/sfx.json`
  (glitch, typing, ding, whoosh, mail, check, error, block, alarm, ping2, lock). Comprobado con Node contra las dos cosas:
  - `both-set` → «lock» (s03: la fila del panel queda escrita, «RTO 30 min · RPO 24 h»). Es un **cue nuevo de s03**; el
    `promise` que había aquí es el de los chips de s01 y sonaría ahí.
  - `rpo-five` → «check» (s03: el RPO de 5 min aparece en el hueco de facturas).
  - `mean` → «ding» (s04: sale la media; la tarjeta de s04 suena con el `ding` automático, antes de la última frase).
  - `gap` → «block» (s04: el 80 contra el 30).
  Sin efecto nuevo. `promise` (s01) queda sin sonido propio.
- **Léxico** (lo nuevo lo confirma Lidia al grabar, porque el importador ancla cada frase a lo que ella diga): `RTO` («erre te
  o»), `RPO` («erre pe o»), `MTTR` («eme te te erre»), `MTBF` («eme te be efe») y `BIA` («bía» o «be i a»: a elegir en la
  grabación). Ya fijado en V9: `PAPER` («péiper»). Nuevo, **igual que en V25**: `GOVERNOR` («gávernor») y `ARO` («a erre
  o»; solo si se conserva la frase opcional de s05). Ninguna sigla de la lección anterior (`SLE`, `ALE`) sale en la voz.
  **El léxico no llega a la voz del adversario**: `tts-adversary.mjs` escribe `intercept.text` tal cual para SAPI. El mensaje
  de s04 lleva «RTO» sin léxico: va en la prueba de oído (ver «Adversaria y voz»).
- **Lo que se lee no se deletrea:** no hay equipos, IP, dominios, hashes ni cuentas en el vídeo. Las cifras (`30 min`, `48 h`,
  `5 min`, `24 h`, `80 min`) se dicen como cifras («media hora», «dos días», «cinco minutos», «un día», «ochenta minutos»), no
  como identificadores. Ninguna excepción.
- **Duración:** suma de `s` **210 s** (6 escenas), la misma estructura de V12, V18 y V20 (dos mensajes, una pregunta, una
  escena de consola): estimado ~255–260 s y **unos 235–250 s renderizados (~4:00)**, dentro de 190–260. La suma predice
  mal (0,89 y 1,22 veces la suya dan 187–256 s), así que el primer borrador se mide por los dos lados. Si el estimado pasa de
  255 s, se recorta en este orden: primero la frase opcional del ARO (s05), después la frase del técnico de la caja en s04; si
  se acerca a 190 s, se alarga s04 (la lectura de las cuatro averías una a una), que es la escena que más pesa. No se rellena.
  **s03 y s04 son las densas** (140 palabras en 52 s: 2,7 palabras/s sin contar los 4,5 s de la pregunta ni los 3,8 s del
  mensaje, es decir ~2,9–3,0 efectivas, igual que V24 s04 y V25 s03 y s04): cualquier recorte se decide en el borrador del
  guion, **antes de que Lidia grabe**, no después, y no se cuenta con que ella lea más deprisa.
- **Inserción:** en `sp/sp5-part2.ts`, lección sp5m4, **entre el último check (`:408-422`) y el párrafo que salta a sp5m5
  (`:423-426`)**, como bloque
  `{ t: 'video', title: 'RTO, RPO, MTTR y MTBF: lo que se promete y lo que se mide', youtube: '<id>', poster: 'videos/bia-halden-poster.png', transcript: 'videos/bia-halden-transcript.txt' }`,
  precedido de una línea: «Antes de pasar a los proveedores, míralo con el negocio: qué dos números se prometen y cómo se
  comprueba que se cumplen». **Ojo con la instrucción del encargo** («después de los checks y antes de la Nota de examen»): en
  esta lección no se puede cumplir al pie de la letra, porque la nota (`:402-407`) va *antes* del último check (`:408-422`, el
  de RTO y RPO). Poner el vídeo delante de la nota lo dejaría antes de un check que él mismo contesta (el de «qué valor manda
  sobre cada cuánto se replica»), que es justo lo que se descartó en V20. Todo lo que enseña el vídeo va antes en la lección:
  el BIA y las cuatro medidas (`:398-401`), la nota de examen (`:402-407`) y el check (`:408-422`). El vídeo **repasa y
  añade lo que la lección solo nombra**: que los dos números del BIA son independientes y que el MTTR se lee contra el RTO.
  Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:248`) con su línea `toBe('sp5m4')` junto a las de
  `:268-317`. **Numeración sin V25:** todas las citas de `sp/sp5-part2.ts` de esta ficha (`:398-426`, `:400`, `:406`, `:411`,
  q4 `:475-488`, q7 `:520-533`) son del archivo tal como está; al fusionar V25 se desplazan las once líneas de su bloque y su
  párrafo de enlace (4 + 7), y hay que sumarlas.
- **Cómo se diferencia de V24 (sp3m7) y de V25 (sp5m3):** las tres lecciones tocan RTO y RPO, y las tres son cápsulas de la
  misma tanda. El reparto, para que ninguna pise a otra:

  | | V24 · sp3m7 (DR) | V25 · sp5m3 (ALE) | **V26 · sp5m4 (BIA)** |
  |---|---|---|---|
  | Pregunta | ¿dónde se recupera y cómo se prueba? | ¿cuánto cuesta el riesgo y compensa el control? | **¿qué número se promete y cómo se lee frente a lo medido?** |
  | Usa RTO y RPO como | **no los nombra**: elige el sitio por «cuánto puede estar parado el puerto» y por lo que ya funciona allí (la lección sí los usa, `sp/sp3-part4.ts:47`, `:57`, `:99`) | no los usa | **el objeto: qué son, de dónde salen, qué manda cada uno** |
  | Unidad | sitios, copias, pruebas | euros al año (`sp/sp5-part2.ts:104-139`) | **minutos y horas, ningún euro** |
  | No sale aquí | | | hot, warm, cold (ni «caliente»: «capacidad de recuperación» es una frase, no un sitio); onsite, offsite, snapshots, replication, journaling; tabletop, fail over; la escalera de activación; EF, SLE, ARO, ALE; el coste de un control |

  «El RPO manda sobre cada cuánto se copia» está en las dos lecciones (`sp/sp5-part2.ts:400`, `sp/sp3-part4.ts:99`): en V26 es
  **una frase** y el vídeo no explica ningún mecanismo. V24 deja la frecuencia de la copia como consecuencia del RPO para V26 y
  trata el mecanismo (qué tipo de copia, dónde, cómo se prueba) sin nombrar RTO ni RPO. Otro reparto de gancho (revisión,
  H12; es lo que pide a V24): V24 abre con «¿dónde sigue todo?» y un reloj **sin pregunta**; la pregunta «¿cuánto tarda en volver?» con su
  «Enseguida.» y su «Poca cosa.» es de V26.
- **Enfoque («dos promesas y una media»):** sin fecha. «Análisis de impacto en el negocio · propuesta · ejemplo · datos
  ficticios» (el mismo sello en las dos consolas, ver canon).
  Cuando alguien pregunta cuánto tarda en volver un sistema, la respuesta de siempre es «enseguida», y a cuántos datos se
  pierden, «poca cosa»: ninguna de las dos es un número, y lo que no tiene número no se puede cumplir ni incumplir. Tú
  preguntas al negocio, no a los servidores: Facturación y Operaciones dicen cuánto aguantan parados y cuántos datos pueden
  perder en dos procesos, y de ahí salen las dos promesas. Después comparas la promesa de Operaciones con lo que dice el registro
  de averías del último año, y la media no llega. PAPER GOVERNOR trae un atajo en cada mitad: pedir cero minutos para todo y
  escribir de RTO lo que ya se tarda. Registro de diseño y propuesta, como V16 y V20: nada «funciona», nada «se cayó» en una
  fecha. Sin frase de puente.

**Conceptos (3) y su imagen:**

La imagen sale de una cafetería con su caja registradora, no del puerto: es cotidiana, no se parece a ningún lugar ni equipo de
Halden y no toma ninguna de las ocupadas (el almacén y el chaleco de V20, el foco y el candado de V21, el casco de V18, las
pinturas de V11, la cadena de V12, la valla y la garita de V16, la lancha de V17). Un reloj para el tiempo, una libreta para los
datos, el técnico de la caja para lo medido. **Vecinas, no iguales** (revisión, H30): «la tienda del barrio» de V22 (otra pista,
GCTI) y «la cocina» de V9 son también un local de barrio con caja y cocina detrás; la cafetería no toma de ninguna ni dice
«tienda» ni «cocina». Si la revisión de naturalidad la ve demasiado cerca, el cambio ya está decidido: **un taller o un puesto
sin caja registradora**, y «el técnico de la caja» pasa a «el técnico de la máquina»; los conceptos no se tocan.

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | El BIA parte del negocio y saca dos promesas distintas. **RTO**: tiempo máximo tolerable desde el fallo hasta que el proceso vuelve a estar operativo; marca la capacidad de recuperación que hay que tener lista. **RPO**: la cantidad máxima de datos que se puede perder, medida en tiempo; marca cada cuánto se copia o se replica. Uno no dice nada del otro: un proceso puede esperar mucho y no perder nada, y otro, volver en media hora y perder un día (`sp/sp5-part2.ts:400`, `:406`, check `:411`; `sp/sp5-cards.ts:27`) | La cafetería: el **reloj** de la pared es cuánto puede estar la caja sin servir antes de que la clientela se vaya; la **libreta** es cuántas ventas apuntadas desde la última copia aceptas perder si la caja se estropea. Dos preguntas, dos objetos | «El BIA parte del negocio, no de los servidores» · «RPO fija cada cuánto copias; RTO, la capacidad» |
| 2 | **Lo medido se compara con lo prometido.** El MTTR (tiempo medio de reparación) no es un objetivo, es una medida observada; se lee contra el RTO, y si el MTTR real es mayor, el plan de continuidad no se cumple y hay que mejorar la recuperación, no el papel. No se escribe de RTO lo que ya se tarda (`:400`, `:406` «Dos», q4 `:475-488`). **En la voz:** el MTTR es «lo que se tarda de media en dejarlo funcionando» y el RTO, «el plazo que se promete»; no se fija desde qué instante empieza a contar el cronómetro (revisión, H26) | Seguimos en la cafetería: el **técnico de la caja** tarda lo que tarda, y eso se mide; lo que el local aguanta sin servir lo decide el local, no el técnico | «MTTR es una medida: se compara con el RTO» |
| 3 | **MTBF: cada cuánto falla.** Tiempo medio entre fallos; mide fiabilidad y ayuda a planificar el mantenimiento y la sustitución; no es un objetivo y no se confunde con el MTTR (cuánto tarda en volver) (`:400`, q7 `:520-533`). Una sola frase, opcional, lo liga con el ARO de la lección anterior | La misma caja: cada cuánto se cuelga, frente a cuánto tarda el técnico en dejarla andando | «MTBF mide fiabilidad; MTTR, lo que tardas en reparar» |

**Escenas:** seis, en tres capítulos (Qué se promete · Qué se mide · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Enseguida» | I Qué se promete | 22 | Sello «análisis de impacto en el negocio · propuesta · ejemplo · datos ficticios». Dos globos sin autor: «¿Cuánto tarda en volver?» → «Enseguida.» y «¿Y cuántos datos se pierden?» → «Poca cosa.». Los dos se apagan: no son números. Primera frase: la respuesta de siempre; hacia los 8 s (siempre antes de los 12), título «RTO y RPO» y la promesa en tres chips: «qué se promete · cómo se mide · se compara». Entra la etiqueta «PAPER GOVERNOR · sección 5» con «vive en los huecos de tu gobernanza» y la narradora dice «Y vuelve PAPER GOVERNOR, que vive en los huecos de tu gobernanza» (la etiqueta lleva la presentación completa) | «Enseguida» no es un número y lo que no tiene número no se cumple ni se incumple · `ask-time, ask-data, fade, title, promise, adversary` |
| s02-negocio «Empiezas preguntando al negocio» | I | 34 | Dos tarjetas de proceso: «Emitir facturas a las navieras · Facturación» y «Seguir llegadas y salidas de buques · Operaciones». Bajo cada una, dos huecos: «cuánto puede estar parado» y «cuántos datos puede perder». A cada tarjeta le crece una barra de «cuánto duele cada hora parado», sin cifras ni euros. Mensaje interceptado. Respuesta: «cero minutos para todo» no es un plan: cuanto más corto el plazo, más capacidad hay que tener lista, y el análisis existe para ordenar qué proceso aguanta cuánto. Nombre BIA con «parte del negocio» | El BIA identifica procesos críticos y cuánto cuesta cada hora parados; de ahí salen los plazos, no de los servidores · `bia, proc-bills, proc-board, hour, intercept, order` · **intercept** |
| s03-promesas «Dos promesas por proceso» | I | 52 | La cafetería (rotulada «imagen · no es del puerto»): la caja se cae. A un lado un reloj, al otro una libreta. «RTO · cuánto puede estar sin servir» y «RPO · cuántas ventas desde la última copia». Vuelven las dos tarjetas de proceso, con los huecos: **Seguir llegadas y salidas** se llena con «RTO 30 min · RPO 24 h» y la nota «con una copia al día le basta» (`both-set`); **Emitir facturas** muestra solo «RTO 48 h» y «no puede perder casi nada». Pregunta para pensar con dos botones. Respuesta: más a menudo: el RPO es de 5 min (aparece en el hueco, `rpo-five`), y los dos días son otra cosa, el RTO. Dos mandos: «RPO → cada cuánto copias» y «RTO → qué recuperación tienes lista» (con palabras, sin flechas) | RTO es tiempo, RPO son datos, y cada uno manda sobre algo distinto; que un proceso espere mucho no relaja la copia · `cafe, till, clock, notebook, rto, rpo, rows, board, both-set, bills, think, rpo-five, two-dials` · **think** |
| s04-medida «Lo prometido y lo que mides» | II Qué se mide | 52 | Consola «registro de averías · seguimiento de llegadas y salidas · últimos 12 meses · propuesta · ejemplo · datos ficticios» (el mismo sello de las otras escenas). Cuatro filas con su barra: «40 min», «95 min», «120 min», «65 min». Una línea marca la promesa, «RTO 30 min». La media sale como «MTTR 80 min» (`mean`): «las cuatro pasaron de 30» (`gap`). Mensaje interceptado. Respuesta: el RTO sale de lo que el negocio aguanta, el MTTR de lo que hace tu equipo; si pones el 80 donde iba el 30, el papel cuadra y Operaciones no. Una frase: el técnico de la caja tarda lo que tarda, eso se mide, no se promete. Cierre en condicional: «si estos fueran los números, el plan no se cumpliría» y lo que habría que mejorar es la recuperación | El MTTR se compara con el RTO; si es mayor, el plan no se cumple y se invierte en la recuperación, no en el papel · `log, rows, promise-line, mean, gap, intercept, correct, fix, technician` · **intercept** |
| s05-fallos «Cada cuánto se cuelga» | II | 30 | La misma consola: «4 averías en 12 meses». Se dibuja la línea de los 12 meses con cuatro marcas y sale «MTBF · unos 3 meses». Dos etiquetas lado a lado, «cuánto tarda en volver · MTTR 80 min» y «cada cuánto falla · MTBF 3 meses», con «no se cambian» en pequeño. Opcional: «alimenta el ARO de la lección anterior» como nota gris | MTBF mide fiabilidad y no es un objetivo; no se confunde con el MTTR; planifica mantenimiento y sustitución · `four, line, mtbf, side, swap, aro` |
| s06-recap «Tres reglas» | III Para el examen | 20 | Tres tarjetas de reglas, cada una con su icono (el reloj y la libreta · el técnico con su media · el papel que no cuadra); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección» (sp5m4, 8 preguntas) | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (objetivo 5.2), una por escena de s02 a s05, cada una con su cue antes de la última frase de la
  escena (`examTiming: sentence-end`):
  - «El BIA parte del negocio, no de los servidores» (s02) (46)
  - «RPO fija cada cuánto copias; RTO, la capacidad» (s03) (46)
  - «MTTR es una medida: se compara con el RTO» (s04) (41)
  - «MTBF mide fiabilidad; MTTR, lo que tardas en reparar» (s05) (52). La que se juega en s05 no la repite el recap: allí se
    resume como regla. «RTO es tiempo, RPO son datos» no lleva tarjeta propia: es la voz de s03 y la regla 1 del cierre.
- **Pregunta para pensar** (`holdMs` 4500): «Dos días de espera: ¿basta una copia al día?» (s03) (44). Botones: «Basta una al
  día» y «Más a menudo». Llega con la fila de facturas a medias: se ve «RTO 48 h» y «no puede perder casi nada», y la
  fila de al lado acaba de decir que a Operaciones le basta una copia al día. Respuesta: más a menudo; el RPO es de 5
  minutos y manda sobre la copia, y los dos días son el RTO, que manda sobre otra cosa. La tentación es relajar la copia
  porque se puede esperar mucho. **No repite el check de la lección** (`:408-422`): allí hay dos números a la vista y se
  elige cuál manda; aquí solo se ve el que despista. Tampoco es la forma de la q5 del test de nivel (un compromiso cumplido y
  otro no, `sp/placement-sp5.ts:119-132`).
- **Mensajes interceptados** (PAPER GOVERNOR, `holdMs` ~3800; uno en el capítulo I y otro en el II, ninguno en el cierre;
  todos en forma de acta, impersonal, con «Queda en acta.»; sin tuteo, sin seguro, sin «formatear», sin puertas ni llaves):
  - s02: «Se acuerda: todo en cero minutos, sin excepciones. Queda en acta.» (65). El error que corrige la narradora: que el
    plazo más corto para todo es la respuesta segura. La lección dice que el RTO «determina la capacidad de recuperación que
    necesitas comprar» (`sp/sp5-part2.ts:400`) y que el BIA existe para saber qué procesos son críticos y cuánto cuesta cada hora
    (`:400`); que cero para todo no se sostiene es la consecuencia, sin euros.
  - s04: «Se acuerda: el RTO será lo que se tarda de media. Queda en acta.» (64). El error: confundir lo medido con lo
    prometido. El MTTR «no es un objetivo, es una medida observada» (`:400`, nota «Dos», `:406`, q4). Antes decía «lo que
    tardamos»: primera persona del plural, que no es de acta; ahora es impersonal («se tarda»), como «Se acuerda».
  - **Comprobación del registro (acta):** los dos empiezan por «Se acuerda:», acaban en «Queda en acta.», no tutean ni usan
    primera persona, y no llevan cifras, símbolos ni `{}[]|<>`. **El mensaje de s04 lleva «RTO» y SAPI lo recibe sin léxico**
    (`video/engine/scripts/tts-adversary.mjs:100-111`): no se quita la sigla, que es el término de examen que enseña el
    mensaje; entra en la prueba de oído y, solo si SAPI la deletrea mal, se prueba «R T O» o «el plazo» en el mensaje y la
    narradora nombra el RTO en su respuesta (revisión, H15).
- **Adversaria y voz (canon compartido con V25, ya decidido en la reconciliación, punto 1 a 4; lo confirma la prueba de oído).**
  V25 la presenta desde cero, un vídeo antes en el curso. Lo que sigue es lo mismo que debe decir la ficha de V25:
  - **Voz:** `"adversaryVoice": { "voice": "sapi/Microsoft Laura", "rate": -1, "fx": "megafonia" }`. Es una voz y un efecto que
    ya existen (Laura es la de RED MARROW con `telefono`, `video/logs-halden/narration.json:11-15`, y la de PAPER CRANE con
    `machine`, `video/ach-matriz/narration.json`; `megafonia` es el de BLIND ARCHITECT con Helena a `rate` −2,
    `video/zonas-halden/narration.json:11-15`). Pareja nueva, sin efecto nuevo ni trabajo de motor. Un comunicado leído por
    megafonía encaja con una gobernadora de papel, y el género sale del dosier («desenmascarada», `sp/sections.ts:125`) y de la
    voz; ningún texto lo marca. **`rate` −1** porque lee un acta, y para separarla de BLIND ARCHITECT (`rate` −2: comparte
    efecto, sala y otra voz femenina SAPI). Riesgo conocido: la revisión de la tanda 3 avisó de que «Laura no sirve para BLIND
    ARCHITECT» porque `megafonia` también es una banda recortada y sonarían parecidas
    (`docs/reviews/2026-10-05-fichas-tanda3/revision-V16-V17.md:236-240`); aquí es el mismo argumento al revés.
  - **Reserva: Pablo + `cifrado`** (la propuesta original de V25: la pareja más lejana de las cinco en voz, textura y espacio).
    Se descarta Laura + `machine` como reserva: es **PAPER CRANE** voz por voz, un duplicado (revisión, H16).
  - **Prueba de oído antes de congelar** (20 s; `revision-secplus.md`, apartado «Voz de PAPER GOVERNOR»): la misma frase sin
    cifras ni siglas («Se acuerda: el valor del servidor es la pérdida. Queda en acta.») en Laura + `megafonia` a `rate` −1, a
    0 y a −2, Pablo + `cifrado`, y como anclas BLIND ARCHITECT, RED MARROW y NULL CIPHER; después, con la frase de s04 («el RTO
    será lo que se tarda de media») para ver cómo lee SAPI la sigla (H15) y «Queda en acta.» con y sin coma. Si hay empate, se
    separa por textura, espacio y ritmo, no por uno solo (tanda 3, `revision-V16-V17.md:241-247`).
  - **Registro:** acta impersonal, sin tuteo: «Se acuerda…», «Se da por bueno…», frases cortas y siempre «Queda en acta.» al
    final (el tic, como «Lógico.», «Menos es más.» y «Confía en mí.»). Solo da consejos que hacen que el papel cuadre sin que
    cambie la realidad: lo que anuncia su jefe de sección es «políticas sin dueño, riesgos sin registro» (`sp/sections.ts:123`).
    Los dos mensajes de esta ficha ya están en ese registro (comprobado arriba); los de V25 se reescriben a él.
  - **Presentación:** V25 la presenta desde cero con la frase del jefe de sección. **V26 dice «Y vuelve PAPER GOVERNOR, que vive
    en los huecos de tu gobernanza»** (como V12 con NULL CIPHER y V17 con BLIND ARCHITECT, `video/fronteras-halden/narration.json:50`),
    y en pantalla lleva «PAPER GOVERNOR · sección 5» y «vive en los huecos de tu gobernanza», así que no depende de haber visto
    V25. Sin IP, dominio ni equipo, sin contratos, proveedores ni contratistas.
  - **Pronunciaciones, las mismas que en V25:** `GOVERNOR` «gávernor» y `ARO` «a erre o» (las confirma la audición de Lidia).
  - **Quién decide:** ya decidido (reconciliación); si la prueba de oído cambia la voz, cambia en las dos fichas a la vez. Ver
    «Preguntas para Lidia».
- **Cierre:** tres reglas y una sola tarea.
  1. Se pregunta al negocio y salen dos promesas distintas: el RTO es tiempo y manda sobre la capacidad de recuperación; el
     RPO son datos y manda sobre cada cuánto se copia. Una no dice nada de la otra.
  2. El MTTR y el MTBF se miden, no se prometen. El MTTR se compara con el RTO; el MTBF dice cada cuánto falla. No se cambian.
  3. Si lo medido no llega a lo prometido, se mejora la recuperación, no el papel.

  Tarea: las 8 preguntas de la lección sp5m4. Tres tocan lo que cuenta el vídeo: la q4 (el MTTR frente al RTO), la q7 (MTBF y
  MTTR) y la q8 (para qué sirve un BIA); las otras cinco son del registro, el apetito y las estrategias, y siguen en la lección.
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo ya ha leído, porque va al final):
  - El risk register con su dueño, los KRI y el umbral (`sp/sp5-part2.ts:318-337`), el apetito y la tolerancia (`:338-342`) y las
    cuatro estrategias con su tabla (`:343-392`).
  - El reporting a la dirección (`:393-397`).
  - De qué dependen los procesos (el BIA «identifica… qué los sostiene», `:400`): el vídeo solo pregunta por el plazo y por el
    dato; las dependencias son de la lección.
  - El «transferir no te libera» y «aceptar exige dueño y fecha» de la nota (`:406`, «Tres» y «Cuatro»).
  - El coste en euros de la parada y del control (V25, `:104-139`) y los sitios, las copias y las pruebas (V24,
    `sp/sp3-part4.ts:47-116`).
  - El MTTF, que solo está en la tarjeta de repaso (`sp/sp5-cards.ts:28`): no sale en el vídeo.
- **Laboratorios y preguntas que ya ejercitan el tema (penalización L):** ningún lab de sp5 toca RTO, RPO, MTTR ni MTBF:
  spl5a clasifica documentos de gobernanza (`sp/labs-sp5.ts:9-24`), spl5b elige acuerdos (`:25-35`) y spl5c, `select`, hace la
  aritmética de SLE y ALE (`:36-45`, datos `:204-`): es el terreno de V25 y el vídeo no la pisa. El lab vecino es **spl3c**
  (`sp/labs-sp3.ts:36-45`, datos `:202-`), un `order` de 8 pasos de activación del plan de recuperación que menciona el RPO y
  el RTO de pasada en dos pasos (`:229`, `:244`): V26 **no ordena pasos** y no repite la escalera. L = 0. Preguntas de la
  lección con las que el vídeo no coincide en datos: el check `:411` (4 h y 15 min, el sistema de asignación de atraques), la q4
  (2 h frente a 5 h, `:478`), la q7 (nueve meses y seis horas, `:523`) y la q5 del test de nivel (`sp/placement-sp5.ts:122-131`,
  2 h y 15 min). Ninguna cifra del vídeo es una de ellas: 30 min, 48 h, 5 min, 24 h, 40, 95, 120 y 65 min.

**Canon nuevo que fija V26** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Un análisis de impacto en el negocio, sin fecha, como propuesta.** Rotulado «análisis de impacto en el negocio · propuesta ·
  ejemplo · datos ficticios» (el mismo sello en las dos consolas: la del BIA, en s02 y s03, y la del registro de averías, en s04
  y s05, que dibuja la línea de la promesa y por eso lleva también «propuesta»). Dos procesos, sin nombre de equipo: **«Emitir
  facturas a las navieras»** (Facturación; RTO 48 h, RPO 5 min; «no puede perder casi nada») y **«Seguir llegadas y salidas de
  buques»** (Operaciones; RTO 30 min, RPO 24 h; «con una copia al día le basta»). Los pone el negocio, no los servidores. Es una
  propuesta: nada «se cumple» ni está en vigor, y lo que concluye s04 es condicional («si estos fueran los números, el plan no se
  cumpliría»), porque la promesa es una propuesta y el registro de averías, un ejemplo: son dos cosas distintas.
- **Un registro de averías de «los últimos 12 meses»** (relativo, sin fecha) del sistema que sostiene el seguimiento de llegadas y
  salidas, rotulado «ejemplo · datos ficticios»: cuatro averías de 40, 95, 120 y 65 minutos (MTTR 80 min, las cuatro pasan de los 30
  del RTO) y una media de una avería cada tres meses (MTBF unos 3 meses). Sin fechas, sin causa, sin equipo y sin responsable:
  nadie tiene la culpa. **Si algún día se fecha el vídeo** (el 17-12, por ejemplo), el registro no cuenta «el último año» sino
  «las cuatro últimas»: un año hacia atrás cubriría el 3 y el 4-9, y una avería de 95 o de 120 minutos podría leerse como la
  recuperación de septiembre, que el registro deja sin dato (`reg:840`; revisión, H24).
- **PAPER GOVERNOR**: segunda aparición en el curso (V25 la presenta; V26 dice «Y vuelve…»). Voz Laura+`megafonia` `rate` −1,
  registro de acta con «Queda en acta.», pronunciaciones «gávernor» y «a erre o». **Compartido con V25**, que se ve antes en el
  curso.
- **Comprobado con Node** (`check-v26-fix.mjs`, en el scratchpad): MTTR = (40 + 95 + 120 + 65) / 4 = 80 min = 2,67 veces el RTO; con
  365 días, 8 760 h menos 5,33 h de parada, entre 4 averías, el MTBF es de 2 188,7 h = 91,2 días = 3,0 meses; 48 h = 2 días; la
  suma de `s` y los demás límites, abajo.

**No se toca:**
- **Septiembre y el caso `IR-2026-0147`.** Ni `srv-tc-app03` ni sus copias de las 23:00 (`v5/src/data/s07-recovery.ts:23-25`),
  ni la restauración de la del 2-9 (`reg:76`). **Ningún vídeo dice cuánto tardó la recuperación ni qué datos faltaron**
  (`reg:840`, «Fechas de erradicación y recuperación: ninguna»), y el registro pide no decir qué contenía
  la copia del 3-9 (`reg:817-819`). El vídeo no dice que septiembre cumpliera o incumpliera un RTO o un RPO, ni «como pasó», ni «habría
  evitado». El RPO de 24 h del panel no es el de ninguna copia del puerto.
- **V5b:** ni «11 min» del simulacro como si fuera un MTTR (`v5b/src/data/s03-simulacro.ts:37-44`, `reg:420`), ni el
  cronómetro que sale allí: V26 habla de «reloj» y «libreta». Ni la mesa ni el simulacro.
- **V25 y sus euros:** nada de R-014, 400.000 €, 50.000 €, 20.000 €, 90.000 € ni de «alta disponibilidad» como compra
  (`sp/sp5-part2.ts:104-139`): V26 no pone ninguna cifra en euros ni dice «cuánto cuesta» más que «cuánto duele cada hora». La
  lección anterior solo se cita para el ARO, y sin cifras.
- **V24:** ningún hot, warm ni cold; ninguna copia onsite u offsite, snapshot, replicación ni journaling; ninguna prueba
  (tabletop, simulación, parallel processing, fail over); nada de la escalera de spl3c. «La capacidad de recuperación» es una
  frase, no un sitio.
- **El sistema de asignación de atraques** de la lección (`:355`, `:411`) y su 4 h y 15 min: el vídeo no lo usa, para no
  contradecir al check que va justo antes. «Seguir llegadas y salidas de buques» **no es** el sistema de asignación, ni el
  portal de reservas de atraque (`hpa-portal-web-01`, V10, V11, V12, V16), ni la app «Planificador de atraques» de un proveedor
  externo (V6), ni el correo «Turnos de atraque» (V1), ni la API pública de posiciones de buques (`:373`, q2).
- **Facturación** ya existe como área en V6 («Facturación · 2023», `v6/src/data/s02-creep.ts:15`): V26 la reutiliza, no la
  inventa. No es el permiso «facturas a navieras · emitir» (`:29`, `:39`, `reg:92`): ni sale `c.navarro` ni «permission creep». Es el
  área que emite las facturas, sin personas. El proceso «Emitir facturas a las navieras» se parece al rótulo de la puerta de V6
  («facturas a navieras · emitir», `s02-creep.ts:30`): es un eco, no una contradicción, y la narradora **no dice «aquella
  puerta»** ni remite a V6 (revisión, H29).
- **Operaciones** va sin «sala de control»: es un lugar con historia (V1, muelle 3, Lucía, `OPS-WS-14`; V16). No sale ninguna
  estación ni ninguna persona, y el panel de llegadas y salidas no está en el muelle 3 ni en ninguna sala.
- **Las puertas de acceso:** `srv-accesos01`, `srv-bascula01` y los controladores de acceso de la q7 (`:523`, `reg:189`); la
  voz no dice «controlador», «báscula» ni «acceso».
- **El seguro y transferir** (V18, `reg:614`; `:346`): ni en los mensajes ni en la respuesta.
- **El dosier de PAPER GOVERNOR** (`sp/sections.ts:125`): GLASS HARBOR, el contratista con acceso perpetuo, sin due diligence;
  nada de proveedores, contratos, SLA ni terceros (es sp5m5). Tampoco «GH es una sola operación» ni la firma «GH» (`reg:346`).
- **Culpas:** ni a Sistemas por el MTTR ni a nadie por el «enseguida». La respuesta de siempre es de siempre, sin autor.
- **«Temporada alta»** (`:341`) es un ejemplo de tolerancia de la lección: el vídeo no dice temporada ni estacionalidad.
- **Fecha.** Sin fecha (decidido; ver «Preguntas para Lidia»). Si Lidia prefiere un ancla, el **jueves 17-12** está libre en el
  registro: entre el 16-12 de V21 y el 22-12 (Node: 16-12 miércoles, 17-12 jueves, 22-12 martes). Cuesta un hecho más que
  coordinar con V24 y V25, que también pueden querer fecha, y obliga a cambiar el registro de averías de «el último año» a
  «las cuatro últimas» (ver canon; revisión, H24).

**Decisiones** (con la alternativa descartada y el motivo):
1. **Procesos nuevos y sin fecha, ni septiembre ni el sistema de asignación de atraques.** Descartado:
   - **Medir el RPO y el MTTR con la restauración de `srv-tc-app03` de V5** (copias de las 23:00, restaurada la del 2-9,
     «hash coincide», «manifiestos OK», `v5/src/data/s07-recovery.ts:23-25`, `:50-57`). Es la salida natural y la peor: el
     registro deja a propósito sin respuesta cuánto tardó y qué faltaba (`reg:840`), y poner un número convertiría un hueco
     en un hecho (el puerto «perdió» un día de datos, o «tardó» tantas horas) que V5 no cuenta.
   - **El sistema de asignación de atraques con los 4 h y 15 min de la lección.** Repetiría el check que va justo antes y,
     con otras cifras, lo contradiría.
2. **Dos procesos que separan el RTO del RPO, más una brecha medida.** Facturas espera mucho y no pierde casi nada; el
   panel vuelve pronto y puede perder un día; y al panel se le compara la media con su plazo. Descartado: **un solo proceso con
   los dos números** (más simple y más fiel al check), porque no deja ver que los dos números son independientes, que es lo que
   cae («RTO = tiempo, RPO = datos», `:406`) y lo que la pregunta para pensar necesita.
3. **PAPER GOVERNOR con Laura+`megafonia` a `rate` −1, el tic «Queda en acta.» y dos errores del propio tema.** «Todo en cero
   minutos» y «el RTO será lo que se tarda de media» son errores de la lección (la capacidad que se compra y la medida que no es
   objetivo). Descartado: **reutilizar Pablo+`machine`** (suena a SILENT PAGER y V18 ya tiene a SILENT PAGER aconsejando
   un seguro), **Helena+`machine`** (la reserva de V11 y V16, que ya se descartó por sonar igual que SILENT PAGER, `docs/reviews/2026-10-05-fichas-tanda3/revision-V16-V17.md:248-253`),
   **Laura+`machine`** (es PAPER CRANE) y mensajes sobre transferir o aceptar, que son de 5.2 pero de otra mitad de la lección y
   chocarían con el seguro de V18. Reserva: **Pablo+`cifrado`**.
4. **Una cafetería y su caja, no una oficina de registros ni un ascensor.** Descartado: **«la oficina de registros»** (el
   check de V25 usa «the port records office», `sp/sp5-part2.ts:146`), **un ascensor** (los números de la q7 son los de un
   ascensor en práctica: «cada nueve meses, seis horas») y **la ventanilla, la garita y la valla** (ocupadas). Vecinas que
   se vigilan: la tienda de V22 y la cocina de V9; plan B, un taller o un puesto sin caja (ver «Conceptos»).
5. **Inserción tras el último check, no antes de la nota** (ver «Inserción»). Descartado: delante de la nota o del
   check, que lo contestarían.
6. **«Y vuelve PAPER GOVERNOR» y no «aquí aparece».** V25 va justo antes en el curso (reconciliación, punto 3; H4). Descartado:
   repetir la presentación de V25 palabra por palabra en dos lecciones seguidas. La etiqueta en pantalla la lleva entera.

**Preguntas para Lidia** (**decide Lidia**; la opción recomendada ya está aplicada arriba):
1. **Voz de PAPER GOVERNOR: decide Lidia tras la prueba de oído.** Recomendada: Laura + `megafonia`, `rate` −1 (igual en V25 y
   V26). Alternativa ya preparada: Pablo + `cifrado`. Si cambia, cambia en las dos fichas a la vez.
2. **Presentación: decide Lidia si V26 puede depender de V25.** Recomendada: «Y vuelve PAPER GOVERNOR…», con la etiqueta
   completa en pantalla. Si prefiere que V26 no dependa de V25, hay que presentarla otra vez con otra frase del jefe de sección
   y decirlo en las dos fichas.
3. **Fecha: decide Lidia.** Recomendada: sin fecha. Con el 17-12, el registro cuenta «las cuatro últimas» y no «el último año».
4. **Cómo se dice `BIA`: decide Lidia al grabar.** «Bía» o «be i a»; recomendada, «bía» si el reconocimiento de su grabación lo
   acepta sin cortes (V26 es el único vídeo que la usa).
5. **Frase opcional del ARO (s05): decide Lidia.** Recomendada: conservarla solo si el borrador queda por debajo de 255 s; si
   se conserva, «a erre o».
6. **Pregunta para pensar: decide Lidia si la cambia por la del MTTR frente al RTO** (revisión, H27, no aplicada; ver abajo).
   Recomendada: mantener «Dos días de espera: ¿basta una copia al día?».
7. **«RTO» dentro del mensaje de s04: decide Lidia con la audición.** Recomendada: dejar la sigla; si SAPI la deletrea mal,
   probar «R T O» y, si tampoco, «el plazo» en el mensaje y el RTO en la respuesta.

**A verificar con el material oficial** (no van en tarjetas ni se dicen como afirmación; el vídeo no depende de ellos):
- Si el MTTR de CompTIA se cuenta desde el fallo o desde que se detecta, y si incluye el diagnóstico y la espera de la pieza. La
  lección dice «reparar y devolver el servicio» (`:400`) y la tarjeta de repaso, «una vez ocurrido el fallo»
  (`sp/sp5-cards.ts:28`). **La voz no fija desde cuándo cuenta** (revisión, H26): «lo que se tarda de media en dejarlo
  funcionando» (MTTR) y «el plazo que se promete» (RTO); el argumento descansa en que **las cuatro** averías pasan de 30.
- Que una **media** se compara con un **máximo tolerable**: es lo que hace la lección (`:400`, q4) y el vídeo; si la media
  fuera 25 y una avería llegara a 45, el plan tampoco cumpliría. La lección no lo dice, así que el vídeo se apoya en que **las
  cuatro** pasan de 30 y no en la media sola.
- La fórmula exacta del MTBF (tiempo operativo entre averías, no tiempo total) y su relación con el MTTF: la lección dice
  «cuánto aguanta de media un sistema entre fallos» (`:400`). El vídeo dice «una avería cada tres meses», que sale igual con
  las dos cuentas (12 / 4 = 3,0; 91,2 días).
- Que un RTO más corto cuesta más: es la consecuencia de «determina la capacidad de recuperación que necesitas comprar»
  (`:400`), no una frase de la lección. La voz lo dice sin cifras.

**Riesgos:**
- **PAPER GOVERNOR: igual que V25, y no suena a nadie más.** Voz, tic, presentación, género y pronunciaciones están fijados en
  la reconciliación; el riesgo que queda es que las dos fichas se escriban a la vez con un mensaje en otro registro: los
  cuatro mensajes (dos de V25, dos de V26) tienen que ser actas impersonales con «Queda en acta.».
- **Laura + `megafonia` se parece a dos vecinos.** Laura es la de RED MARROW (`telefono`) y PAPER CRANE (`machine`), y
  `megafonia` es el efecto de BLIND ARCHITECT (Helena, `rate` −2). El `rate` −1 y la prueba de oído son lo que la separan; si
  suena igual, la reserva es Pablo + `cifrado`, no Laura + `machine`.
- **«RTO» en el mensaje de s04 sin léxico.** SAPI recibe el texto tal cual: puede deletrearlo o leerlo como palabra. Va en la
  prueba de oído (ver «Adversaria y voz»).
- **Solape con V24 en «el RPO manda sobre la copia».** Una frase en V26 y ningún mecanismo. V24 no nombra RTO ni RPO y trata el
  mecanismo de la copia (dónde, cómo se prueba); no habla de frecuencia de copia («backups cada noche» no es de V24). La pregunta
  para pensar dice «copia al día» y la de V24 es «parallel o fail over»: no se pisan.
- **Un MTTR de 80 contra un RTO de 30 no es una avería real del puerto.** El rótulo «propuesta · ejemplo · datos ficticios» y la
  falta de fecha lo evitan; ninguna frase dice «se cayó el…», y s04 concluye en condicional.
- **«Cero minutos para todo no se sostiene» sin euros.** Cuesta no decir «caro»: «hay que tener lista más capacidad» es la
  forma. Quien revise la exactitud debe comprobar que no suena a una cifra.
- **El RTO no es lo que «se tarda»:** la respuesta al mensaje de s04 tiene que decir también que, si lo medido no llega, se mejora
  la recuperación, no que se relaje el plazo; la lección solo da esa salida (`:400`).
- **Dos objetos y una analogía.** La cafetería y el panel conviven en s03 y s04; la narradora los separa («en la cafetería…»,
  «en el puerto…») y la cafetería sale rotulada «imagen · no es del puerto».
- **s03 y s04 muy densas** (140 palabras cada una). Se recorta en el borrador, antes de grabar (ver «Duración»).

**Comprobación de límites** (perfil `capsula-yt`; recuento con Node, `[...texto].length`, con `FORBIDDEN_SYMBOLS` y
`/[{}[\]|<>]/` de `video/engine/scripts/lib/narration.mjs:23`, `:288`, `:323`; script `check-v26-fix.mjs` en el scratchpad de
la sesión, con las cadenas copiadas de esta ficha, comprobadas luego una a una contra el texto del fichero y los cues y sonidos
contra `video/engine/sfx/sfx.json`; **repetido tras la revisión de 2026-10-14, todo en verde**):
- Duración: suma 210 s; render esperado 235–250 s, dentro de 190–260. Los extremos conocidos (0,89 y 1,22 veces la suma) dan
  187–256 s: el alto cabe; el bajo queda 3 s por debajo del mínimo, pero V10 y V12, con la misma estructura, estimaron
  por encima de su suma (273 s con 220 y unos 260 con 210, según la ficha de V20). Si el primer borrador se acerca a 190, se alarga s04.
- 6 escenas en 3 capítulos (máximo 3). 3 conceptos (2–3).
- 4 tarjetas de examen (3–5), una por escena de s02 a s05, ninguna en la última ni en s01; de 41 a 52 caracteres (máximo 58),
  sin `{}[]|<>`, flechas, marcas, viñetas ni emoji. Sin cambios con la revisión: 46, 46, 41 y 52.
- 1 pregunta para pensar (exactamente 1), 44 caracteres (máximo 48), `holdMs` 4500 (≥ 4000); botones de 16 y 12 caracteres.
- 2 mensajes interceptados (1–2), uno por capítulo (I y II), ninguno en la escena final; **65 y 64 caracteres** (máximo 70; el de
  s04 cambió «tardamos» por «se tarda» y sigue en 64); `holdMs` ~3800 (2500–4500); `video.json` lleva `"adversary": "PAPER
  GOVERNOR"`. Los dos con la forma «Se acuerda: … Queda en acta.».
- **Efectos:** cuatro claves de `sfx`, cada una cue de **una sola escena** y con un sonido que existe en `sfx.json`:
  `both-set` (s03) → lock, `rpo-five` (s03) → check, `mean` (s04) → ding, `gap` (s04) → block. Los nombres anteriores
  `promise` (cue de s01), `average` y `pass` (no existían) quedan fuera del mapa. Cues por escena sin repetirse dentro de
  la escena: s01 6, s02 6, s03 13 (con `both-set`), s04 9, s05 6, s06 6.
- `wordBudget` por escena (`s` × 2,7): s01 59 · s02 92 · s03 140 · s04 140 · s05 81 · s06 54 (total 566; 210 × 2,7 = 567).
- Sin identificadores en la voz: ningún equipo, IP, dominio, cuenta ni nombre de fichero. Siglas en voz que necesitan léxico:
  RTO, RPO, MTTR, MTBF, BIA y GOVERNOR (ARO, solo si se conserva la frase opcional). En el mensaje de s04, «RTO» llega a SAPI
  sin léxico.
- El título entra antes de los 12 s (s01: una frase corta y el título). Título de YouTube: 88 caracteres (YouTube admite 100);
  título del bloque, 57. Título de s03 nuevo: «Dos promesas por proceso» (24).
- Aritmética: MTTR 80 min = 2,67 × 30; las cuatro averías pasan de 30; MTBF 2 188,7 h = 91,2 días = 3,0 meses; 48 h = 2 días.

**Cambios de la revisión** (`revision-secplus.md` y `reconciliacion.md`, 2026-10-14):
- **H2 (PAPER GOVERNOR sin fijar):** voz Laura + `megafonia` `rate` −1, reserva Pablo + `cifrado`, registro de acta en los dos
  mensajes (comprobado; «tardamos» pasa a «se tarda»), pronunciaciones «gávernor» y «a erre o», quién fija: ya decidido.
- **H4 («primera aparición» y «sin otra vez»):** V25 presenta desde cero; V26 dice «Y vuelve PAPER GOVERNOR, que vive en los
  huecos de tu gobernanza»; cabecera, escena s01, canon y decisión 6 coherentes.
- **H3 (efectos que no son cue):** `promise` → `both-set` (cue nuevo de s03), `average` → `mean`, `pass` → `rpo-five`; `gap`
  se queda. Verificado contra `sfx.json` y los cues por escena.
- **H12 (mismo gancho que V24):** V26 se queda con «Enseguida.» y «Poca cosa.»; V24 deja el reloj sin pregunta.
- **H13 (el cuadro de reparto describía mal a V24):** V24 no nombra RTO ni RPO; sin «caliente»; sin «backups cada noche».
- **H14:** la escena s03 pasa de «Cuánto esperas y cuánto pierdes» a «Dos promesas por proceso».
- **H15:** «RTO» en el mensaje de s04 se conserva; entra en la prueba de oído, con variantes de reserva.
- **H16 (reserva = PAPER CRANE):** sustituida por Pablo + `cifrado`; Laura + `machine` descartada en las decisiones.
- **H24 (fecharlo mete septiembre):** se mantiene sin fecha y el canon lo escribe: «las cuatro últimas» si se fecha.
- **H25 («propuesta» y «ejemplo»):** mismo sello en las dos consolas y cierre de s04 en condicional.
- **H26 (el cronómetro del MTTR):** la voz dice «lo que se tarda de media en dejarlo funcionando» y «el plazo que se
  promete», sin fijar desde cuándo cuenta.
- **H28 (s03 y s04 densas):** nota de recorte antes de grabar y ritmo efectivo de 2,9–3,0 palabras/s.
- **H29:** la narradora no dice «aquella puerta»; el eco con V6 queda anotado.
- **H30 (la cafetería):** vecinas anotadas (V22, V9) y plan B, un taller o puesto sin caja.
- **H31 (numeración):** «numeración sin V25; sumar las once líneas de su bloque» en la inserción.
- Arreglo menor: la frase rota de «Comprobación de límites» («script en el scratchpad de la sesión, que cadenas…»).

**Hallazgos no aplicados:**
- **H27 (la pregunta repite el check):** no se aplica el cambio propuesto («Si cada avería tarda 80 min y el RTO es de 30, ¿qué
  cambias: el RTO o la recuperación?»). Verificado en la lección: esa pregunta es la q4 casi palabra por palabra (`:475-488`,
  «RTO de dos horas frente a una media de cinco») y la misma que contesta la narradora en s04 después del mensaje; sería
  contestar de antemano una pregunta del test de la lección (el criterio de V20) y repetir dentro del mismo vídeo la
  respuesta de s04. Lo que el hallazgo señala (que quien acaba de resolver el check oiga una regla parecida) se mitiga con lo
  que ya hace la pregunta actual: aquí no hay dos números que elegir sino uno que despista (los dos días del RTO frente a la
  copia), y ni el check, ni la q4, ni la q5 del test de nivel (`sp/placement-sp5.ts:119-132`) tienen esa forma. Queda como
  pregunta marcada «decide Lidia» (punto 6).
- **H12, parte de V24** (que V24 deje el reloj sin pregunta) y **H13, parte de V24** (quitar el «puede enlazar» de F24): son
  cambios en `ficha-V24.md`, que no se toca desde aquí; esta ficha ya los da por hechos en el cuadro de reparto.

### V27 · s5m3 · Cápsula · «YARA y Sigma: del indicador a la regla»

> Propuesta del 2026-10-14, con las opciones recomendadas ya elegidas; pendiente de que Lidia diga qué cambia. Tanda 5;
> rama prevista `video-reglas-aeropuerto`, desde `main`. La versión vigente de escenas y guion será
> `video/reglas-aeropuerto/storyboard.json` + `narration.json`; qué se quedó fuera, en
> `video/reglas-aeropuerto/out/script-notes.md`. Las decisiones, con la alternativa descartada de cada una, van al final
> de esta ficha («Decisiones de esta ficha»). **Revisada el 2026-10-14** contra `revision-gcti.md` y `reconciliacion.md`;
> lo que cambió, al final («Cambios de la revisión»).
>
> **Es el único vídeo GCTI de la tanda y el primero de S5** (`src/data/s5.ts` no tiene ningún bloque `video`). Continúa a V7
> (qué detectar: comportamiento antes que hash) con lo que V7 dejó sin contar: **cómo se escribe una regla** y qué mira cada
> una. Recoge también la mitad que V8 dejó fuera de s3m5 («YARA entera… si hace falta, otra cápsula», plan
> `docs/superpowers/plans/2026-09-25-lesson-videos.md:1153-1154`), aunque aquí la lección es la de S5.
> **Dos penalizaciones mandan en el diseño:** el Lab 3B ya practica YARA (elegir cadenas y umbral frente a cuatro muestras,
> `src/data/labs.ts:114-124,746-843`) y s3m5 ya enseña la anatomía (`src/data/s3.ts:1123-1163`). El vídeo **no enseña a elegir
> cadenas**: lee dos reglas ya hechas, cuenta qué mira cada una y qué las rompe. **Ninguna fecha, ningún hash, ningún equipo
> y ningún resultado:** la pared del canon (hashes, `winhlp.exe`, el PDB) manda en todo.
> **Tercera penalización (V7):** el nombre original, el nombre del disco tachado y la regla de la cadena entera ya los contó
> V7 (`video/attack-piramide`, s03 y s05). V27 los menciona con **una frase** y gasta el tiempo en lo que V7 no hizo: cómo se
> lee una regla Sigma (`logsource`, `selection`, `filter_expected`, `condition`), la condición de la YARA y qué rompe cada
> regla.

- **Carpeta:** `reglas-aeropuerto` · perfil `capsula-yt` (190–260 s renderizados; objetivo ~4:00, sin rellenar) ·
  objetivo GCTI **Dissemination** (dominio del curso de S5, `src/data/course-gcti.ts:89`, y de las diez preguntas de s5m3,
  `src/data/s5.ts:671-811`); las tarjetas llevan `"objective": "Dissemination"` e insignia «GCTI» · adversario **VELVET
  CICADA** (el de la sección, `src/data/course-gcti.ts:93`), dos mensajes interceptados · voz `recording/lidia` con
  `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · **voz del adversario: ya existe, la de V3, V4, V7, V8, V13, V14, V15
  y V22** (`"adversaryVoice": { "voice": "sapi/Microsoft Pablo", "rate": 0, "fx": "machine" }`,
  `video/coa-precios/narration.json:11-15`) · música de V4 a V23 (`Go On Going - Stayloose.mp3`). No hace falta voz ni efecto
  nuevos. **Es la primera vez que VELVET CICADA habla** (ver «Canon nuevo» y «Decisiones»).
- **`video.json`:** `"profile": "capsula-yt"`, `"track": "gcti"`, `"adversary": "VELVET CICADA"`, `"lesson": "s5m3"`, la
  música de arriba y `"tags"`: «YARA», «Sigma», «reglas de detección», «ingeniería de detección», «detection engineering»,
  «inteligencia de amenazas», «threat intelligence», «diseminación», «SOC», «GCTI». Título de YouTube: «YARA y Sigma: del
  indicador a la regla | GIAC GCTI en español».
- **Ritmo:** `"examTiming": "sentence-end"`; pregunta con `think.holdMs` 4500; mensajes con `intercept.holdMs` 3500. En s04 el
  mensaje abre la escena y la pregunta llega muchos segmentos después (el validador no los deja en el mismo segmento).
- **Efectos (`sfx`):** los automáticos del motor y tres momentos con sonidos de la biblioteca que ya existen
  (`video/engine/sfx/`: `alarm`, `error`, `check`): `flood` («alarm», la pila de avisos falsos de s03), `miss` («error», la
  regla por nombre del fichero que no ve el nombre nuevo, s04) y `hit` («check», la regla por nombre original que sí avisa,
  s04). Los tres ids son únicos en todo el guion, que es lo que pide la tabla `sfx`.
- **Léxico nuevo** (formas propuestas; **se confirman con Lidia antes de congelar**, porque con su grabación el léxico solo
  debe llevar lo que ella dice): `YARA` («yara»), `Sigma` («sigma»), `certutil` («certútil»; V7 lo dice en voz sin entrada de
  léxico, `video/attack-piramide/narration.json`, s03-02). Reutiliza `SIEM` («síem», `video/capas-halden/lexicon.json`), `PDB`
  («pe de be», `video/hilos-pelicula/lexicon.json`), `EDR` («e de erre», `video/diamond-e7/lexicon.json`) y `SOC` («soc»,
  `video/attack-piramide/lexicon.json`). **Ninguna excepción de «lo que se lee no se deletrea»:** `OriginalFileName` va
  escrito en pantalla y la voz dice «el nombre original, el que el programa lleva por dentro». La voz **no dice «loader»**
  (sale solo en el nombre de la regla, como V8): dice «el programa».
- **Duración:** suma de `s` **218 s** (como V7, V8, V15, V22 y V23); `wordBudget` a 2,7 palabras/s: 49, 92, 124, 162, 97 y 65
  (589 palabras). El guion se queda en **unas 550**, por debajo del presupuesto, porque lleva dos mensajes (unos 4–5 s cada
  uno) y una pregunta de 4,5 s. Estimado de `build-timeline --estimate` ~4:10–4:15; con el ritmo de Lidia (V8 al 92 %, V9 al
  91 %), **~3:50–3:55** renderizados. Dentro de 190–260. No se rellena. s04 es la escena densa (60 s: mensaje, regla leída
  línea a línea, tres eventos de tres campos, pregunta y respuesta); el aligeramiento del solape con V7 libera ~5 s de ella
  (ya no explica el nombre original). Si el estimado pasa de ~255 s se recorta en este orden: primero, en s04, el evento del
  nombre legítimo (pasa a pantalla sin voz); después, en s04, la lectura de `falsepositives` (ya no se lee en voz, solo
  pantalla); después, en s05, los tres chips de la escalera (se quedan en pantalla, sin voz salvo la tira). **No se
  recortan** la regla de que una cadena genérica sola salta con medio mundo (es el check de `:568-582`), la frase de «si
  cambia de herramienta, la regla del nombre original ya no ve» (es s2m5q8, `src/data/s2.ts:1360-1373`) ni la de «una regla
  de YARA vive mientras el programa conserve esas piezas» (es lo que impide prometer de más). Si baja de ~195 s, se alarga
  s03, leyendo la condición línea a línea con más calma.
- **Inserción:** en `src/data/s5.ts`, lección s5m3, **después del primer check** («A YARA rule with condition `any of ($s*)`…»,
  `:568-582`) y **antes del encabezado «STIX/TAXII: el indicador empaquetado»** (`:583`), como bloque `youtube`:
  `{ t: 'video', title: 'YARA y Sigma: del indicador a la regla', youtube: '<id>', poster: 'videos/reglas-aeropuerto-poster.png', transcript: 'videos/reglas-aeropuerto-transcript.txt' }`.
  **El punto «después de los checks y antes de la Nota de examen» no existe en este fichero:** la nota de examen
  (`:630-635`) va antes de dos de los tres checks (TLP `:640-654` y «LONGEST-lived» `:655-669`). Se elige este hueco porque
  es el que cierra la mitad de la lección que el vídeo cuenta (`:488-567`, YARA, Sigma y su tabla) justo después de su check,
  como V8 cerró la mitad de STIX de s3m5 (`src/data/s3.ts:1116-1123`); el vídeo no habla de STIX, TLP ni de caducidad de
  indicadores, que son lo que viene después. **Coste que se acepta:** el vídeo queda antes del check 3 (`:655-669`, «¿qué
  forma de diseminación vive más?»), cuya respuesta (reglas de comportamiento) ya está en el texto de la lección
  (`:484`, `:564-565`) y es la idea del vídeo. Descartado ponerlo como último bloque, tras el check 3 y antes del `quiz`
  (`:669-671`, como V22): quedaría a tres secciones de lo que resume. Hay un tercer hueco, entre la tabla (`:558-567`) y el
  check 1, descartado porque destripa el check 1. Si Lidia prefiere no adelantar el check 3, el segundo hueco es el de
  después del check 3. Se fija en la suite `lesson videos` de `src/data/content.test.ts` (`:267-319`) con una línea
  `youtubeVideos.find(... '<id>')?.module → 's5m3'`.
- **Lo que se lee no se deletrea:** los nombres de regla, de campo y de fichero (`GLASSVIPER_Loader_MemMap`,
  `OriginalFileName`, `wcssvc.exe`, `vc_pipe_%08x`, la ruta del PDB) van en pantalla; la voz dice qué son («la regla del
  programa», «el nombre original», «el molde del nombre del canal interno, no el nombre de cada ejecución», «la ruta del
  PDB»). Las tres partes de YARA se dicen **una vez con el par** («el contexto, `meta`; las cadenas, `strings`; y la
  condición, `condition`»), porque el examen las pregunta en inglés (s3m5q4, `src/data/s3.ts:1211-1224`) y la pantalla tiene
  el término encendido. La voz **nunca** dice GLASS VIPER ni VELVET CICADA: dice «el atacante», «el programa de la primera
  etapa» o «el grupo» (y **nunca «cargador»**, que se confunde con el objeto de la analogía; la analogía tampoco usa
  cargadores). Los nombres de las reglas llevan GLASS VIPER en pantalla tal como los escribe la lección (la lectura de V8,
  registro §5 punto 9: GLASS VIPER es el nombre del programa de primera etapa, el loader); la firma del mensaje es VELVET CICADA, como en
  el grafo de V8.
- **Enfoque («una regla que dure más que el hash»):** el SOC de Meridian (equipo que ya existe, registro §3) pregunta a la
  analista qué se le puede dar que no caduque cada vez que el atacante cambia algo. La respuesta no es otra lista de
  indicadores sino dos reglas del equipo de la analista (**el autor de la YARA es «Meridian CTI»**, `src/data/s5.ts:500`; la
  regla Sigma de la lección **no lleva autor**, `:531-551`; `cti@` y el resto del contacto no salen): una que mira **dentro
  de un fichero** y otra que mira **lo que ocurre en los registros**. VELVET CICADA empuja dos atajos (una palabra suelta;
  fiarse del nombre del fichero) y la narradora los contesta con la condición de la regla de YARA y con el nombre original
  de Sigma. El cierre dice honestamente que ninguna regla es para siempre: si el atacante cambia de herramienta, hay que
  subir de nivel, y mides si dispara (`:636-639`). **El vídeo no dice que el SOC las despliegue, que hayan saltado alguna
  vez ni cuándo se escribieron:** los eventos de pantalla son «evento de ejemplo» y la voz habla de lo que pasaría «si llega
  un evento así», nunca en pasado. Una frase sitúa a quien no ha visto nada: eres la analista de inteligencia de Meridian,
  una aeroespacial, y el SOC te pide algo que dure.

**Conceptos (3) y su imagen:**

Una sola imagen para todo el vídeo, con un detalle distinto en cada concepto: **el aeropuerto y sus dos controles**. El
escáner de equipaje abre la maleta y mira lo que hay dentro (YARA); el registro de la puerta de embarque anota quién pasa,
con qué tarjeta y con qué pasaporte (Sigma). **Regla de la imagen: un objeto, una función.** El escáner solo mira dentro
(nunca «cámara» ni «registro»); la tarjeta de embarque es el nombre del fichero en el disco y el pasaporte es el nombre
original que lleva por dentro; **una botella de agua, un paraguas o un libro** son las cadenas genéricas (los lleva
cualquiera), y una pieza que casi nadie lleva es el artefacto único. **Ningún objeto con doble sentido** («cargador»,
«llave», «carga»). No es la ropa, el acento ni «cómo anda» de V7, ni la casa, el taller o la etiqueta de V13 a V15, ni la
tienda, la alarma y el walkie de V22, ni el cuadro y la cartela de V23, ni el diamante de V3, ni la carta de V8, ni el
coche de V15. La voz no usa «alarma» para el escáner (es de V22): el escáner «salta» o «avisa».

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | **Dos reglas, dos miradas** (`src/data/s5.ts:491,525`, tabla `:558-567`). **YARA** describe contenido de ficheros o memoria; **Sigma** mira eventos de los registros. YARA corre en un escáner, un sandbox, un EDR o un repositorio de muestras; Sigma es un YAML genérico que **se convierte** al lenguaje del SIEM: no corre en el SIEM tal cual (`:525`, nota de examen `:634`). Primero la idea, luego el nombre: «mirar dentro» y «mirar lo que pasa» antes de decir YARA y Sigma | El escáner abre la maleta y mira dentro; el registro de la puerta anota quién pasa y con qué documento | «YARA mira contenido; Sigma mira eventos» · «Sigma no corre en el SIEM tal cual: se convierte» |
| 2 | **La condición es el arte** (`:520`, check `:568-582`). Una cadena genérica como `MapViewOfSection` aparece en miles de programas legítimos y, sola, haría saltar a medio mundo; la regla pide **compañía** (`2 of ($api, $pipe, $op)`: dos señales corrientes juntas bajan mucho el ruido) o **una pieza única que va sola** (la ruta del PDB, `$pdb`). Ojo: `$pipe` y `$op` **tampoco van solos** en esta regla (`2 of`), y dos genéricas se bastan: lo raro de verdad es el PDB (`:520` dice que el pipe «puede disparar solo»; la regla en pantalla le pide compañía, y el vídeo lee la regla). `uint16(0) == 0x5A4D` ancla el ejecutable y `filesize` acota el coste. La voz dice que el PDB «a veces se queda escrito» (V14, V15) y que por eso la regla tiene un segundo camino. La pantalla marca `$pdb` «único» y `$api`, `$pipe`, `$op` «de compañía». **El vídeo lee una regla hecha; no pide elegir cadenas** (eso es el Lab 3B) | El escáner: una botella de agua o un paraguas los lleva cualquiera y, solos, no dicen nada; una pieza que casi nadie lleva pita sola; dos objetos corrientes juntos ya llaman la atención | «Cadena genérica, acompañada. El PDB, que es único, solo» |
| 3 | **La regla mira lo que cuesta cambiar** (`:555`; s5m3q7 y q9, `:758-796`). La regla Sigma selecciona por `OriginalFileName` (que va en el programa, no en el nombre del disco) y excluye el uso con su nombre legítimo (`filter_expected`). El vídeo se apoya en V7 con una frase y se dedica a **qué rompe cada regla**: (a) una YARA **vive mientras el programa conserve esas piezas** (`:564` la hace sobrevivir a la *rotación de infraestructura*, no a un cambio de compilación; si compilan desde otra carpeta, `$pdb` desaparece); (b) la Sigma por nombre original **no ve otra herramienta** (s2m5q8 `:1360-1373`: «si cambia de herramienta, la regla del nombre original ya no ve»); (c) el filtro por nombre **admite cualquier carpeta** (`endswith '\certutil.exe'`). Tres escalones, **sin nombres de nivel de la pirámide**: «el nombre del disco», «el nombre original», «la cadena entera» (la regla del árbol de procesos que V7 ya contó, `src/data/s2.ts:1200`). Ninguna regla es para siempre: se mide si dispara (`s5.ts:636-639`) | La tarjeta de embarque lleva el nombre que cada cual quiera; el pasaporte no cambia al cambiar la tarjeta; quien viaja con su tarjeta normal pasa sin que el registro avise; si cambia de pasaporte, otro control | «OriginalFileName viene del PE header, no del disco» |

**Qué regla es la más ruidosa o la más cara de esquivar (decidido):**

| Regla | Más ruidosa o más barata de esquivar (sale en el vídeo) | Con menos ruido (sale en el vídeo) | Qué la rompe | Dónde está |
|---|---|---|---|---|
| YARA | Una cadena genérica sola (`any of`): ruido, no evasión | La condición de la lección: `$pdb or 2 of (...)` | La genérica sola: el SOC se cansa de avisos falsos. La de la lección: que el programa deje de conservar esas piezas (otra ruta de compilación quita `$pdb`; otro compilador cambia `$op`, de memoria) | `s5.ts:520,564,571-582` |
| Sigma | `Image|endswith` sobre `wcssvc.exe`, la regla A (ejemplo, no de Meridian) | `OriginalFileName` + banderas de uso + filtro del uso legítimo | A: cambiar el nombre, que cuesta cero. B: cambiar de herramienta; y el filtro por nombre, que admite cualquier carpeta | `s5.ts:531-551,555,786-796`; `s2.ts:1360-1373` |
| Hash | **No sale** (ni `4c81...b3` ni `9f3a...e1`, ni un valor ilegible) | — | — | V7 s04 y s05 ya lo hicieron: `video/attack-piramide/src/data/s05-otra-ropa.ts:24` («regla: hash», «0 coincidencias») |

La regla por hash es el peldaño de la base de V7 y V27 no la repite: enseñarla de nuevo obligaría a decidir sobre qué foto
pasa (§5 punto 1) y no aporta nada. **La pirámide no se redibuja ni se nombran sus niveles** (ni «artefactos», ni
«herramienta», ni «cima»): la lección está partida (la tabla de s5m3 pone Sigma entera en TTPs, `s5.ts:565`; el árbol de
s2m5 pone la propia línea `wcssvc.exe -decode …` en `TTP - tough`, `s2.ts:1182-1185`; V7 puso el nombre `wcssvc.exe
(CertUtil)` en Tools, `s04-piramide.ts:38`) y cualquier nivel que V27 rotule contradice una de las tres. La escalera lleva
solo tres rótulos de lo que mira cada regla (ver decisión 5).

**Escenas:** seis, en tres capítulos (Dos miradas · Qué mira cada regla · Para el examen).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «¿Qué le damos al SOC?» | I Dos miradas | 18 | Tira de contexto: «Meridian Dynamics · aeroespacial · tú, su analista de inteligencia». Tres fichas de indicador sueltas y apagadas, sin ningún valor («un dominio», «una dirección IP», «un hash»), cada una con un reloj de caducidad. Tira del SOC: «el SOC: ¿y qué le damos que dure?». Título «YARA y Sigma» con «del indicador a la regla» debajo, antes de los 8 s. La promesa en tres chips: «qué mira cada una · cuándo salta de más · qué rompe cada regla» | La promesa en los primeros 10 s y el puente con V7 en una frase (ya sabes qué detectar; ahora, cómo se escribe) · `pile, soc, title, promise` |
| s02-miradas «Un escáner y un registro» | I | 34 | El aeropuerto en alzado. El escáner de equipaje abre una maleta y mira dentro, rotulado YARA: «mira dentro: ficheros y memoria». El registro de la puerta de embarque anota un pasajero con su tarjeta, rotulado SIGMA: «mira lo que ocurre: los registros». Dos chips: «YARA: lo que hay dentro» y «Sigma: lo que ha pasado». La tarjeta | YARA y Sigma miran cosas distintas · `airport, scanner, yara-inside, gate, sigma-events, pair` |
| s03-condicion «La condición decide» | I | 46 | **Mensaje interceptado** (VELVET CICADA) y su respuesta. Entra la regla YARA, `GLASSVIPER_Loader_MemMap`, con el rótulo «extracto de la lección · ficticia» y su `author = "Meridian CTI"` tal como está en la lección: contexto (`meta`), cadenas (`strings`) y condición (`condition`) se iluminan una a una, con el término del examen encendido. `$api` se resalta, «está en miles de programas legítimos», y una pila de avisos falsos cae sobre la tira del SOC (sfx `flood`). `$pdb` se rotula «único» y `$api`, `$pipe`, `$op` «de compañía». La condición se lee en tres líneas: «que sea un ejecutable (empieza por MZ)», «que no pese más de 250 KB» y «o el PDB, que es único y va solo, o dos señales de las otras tres». La tarjeta. Cierre del capítulo con el «o sea, que…» | Una cadena genérica sola salta con todos; la regla pide compañía o una pieza única · `reply-word, rule, meta, strings, generic, flood, tags-company, cond-mz, cond-size, cond-or, wrap-i` · **intercept** |
| s04-sigma «Sigma, línea a línea» | II Qué mira cada regla | 60 | **Mensaje interceptado** que abre la escena; respuesta neutra («pues vamos a ver qué mira esta regla»). La regla Sigma, rotulada «extracto de la lección · ficticia» (**sin autor**: la lección no lo da), se lee por partes: de qué registro habla (creación de procesos de Windows), `selection` (el nombre original `CertUtil.exe` más una de dos banderas de uso, «decodificar o descargar»), `filter_expected` («el uso con su nombre normal no salta»; es lo que explica los eventos) y `condition`; `falsepositives` queda en pantalla sin voz. **Tres eventos de ejemplo** como tarjeta de tres campos (`Image`, `OriginalFileName`, `CommandLine`), rotulados «evento de ejemplo», sin equipo ni hora, con la misma línea de comando: el primero, `certutil.exe` / `CertUtil.exe` (el filtro lo cubre: «no avisa»); el segundo, `wcssvc.exe` / `CertUtil.exe` («avisa»). Después, la pregunta con las dos reglas a la vista, A por el nombre del fichero (`Image|endswith` `wcssvc.exe`) y B la de la lección, y un tercer evento: `otro-nombre.exe` / `CertUtil.exe` (placeholder de la analogía, no un fichero de Meridian). Respuesta: sobre ese evento, A no ve y B sí (sfx `miss` en A, `hit` en B), con el filtro marcado porque `otro-nombre.exe` no cuadra con él. La tarjeta, después de la respuesta | El nombre del disco lo cambia el atacante gratis; el nombre original va dentro del programa; el filtro por nombre admite cualquier carpeta · `reply-m2, sigma, logsource, selection, flags, filter, cond, ev-legit, ev-renamed, rule-a, rule-b, ev-new, answer, miss, hit` · **intercept** · **think** |
| s05-aguanta «Dónde corre y qué la rompe» | II | 36 | Dos columnas: YARA, «corre en: escáner, sandbox, EDR, repositorio de muestras»; Sigma, «se traduce a la consulta de tu SIEM, y esa corre» (chips genéricos «tu SIEM»; sin nombres de producto, como V15 con el servicio público de análisis). La tarjeta. Después, **«qué la rompe»** en tres filas cortas: YARA, «el programa deja de conservar esas piezas»; Sigma por nombre original, «otra herramienta»; el filtro por nombre, «una copia en otra carpeta». Sigue una **tira de tres chips**, sin nombres de nivel: «el nombre del disco» · «el nombre original» · «la cadena entera» (en voz, «la regla del árbol de procesos, la que ya viste»: nunca un id de módulo leído), con la tira «si cambia de herramienta, la regla del nombre original ya no ve». Y una línea de cierre del capítulo: «mide si dispara» | Dónde corre cada una; qué rompe cada una; ninguna regla es para siempre · `where, yara-runs, sigma-runs, convert, breaks, breaks-yara, breaks-sigma, breaks-filter, ladder, limit, loop, wrap-ii` |
| s06-recap «Tres reglas» | III Para el examen | 24 | Tres tarjetas de reglas con su viñeta en miniatura (el escáner y el registro, la maleta con una botella, el pasaporte); tarjeta final Alertópolis: «Tu turno: las preguntas de la lección (s5m3)» | Reflejos · `recap, rule-1, rule-2, rule-3, next, endcard` |

- **Tarjetas de examen** (dominio Dissemination), una por escena de s02 a s05, ninguna en s01 ni en el cierre. Cada una espera
  al final de su frase y lleva ~5 s de escena detrás (la de s05 lleva detrás la explicación del SIEM):
  - «YARA mira contenido; Sigma mira eventos» (s02) (39)
  - «Cadena genérica, acompañada. El PDB, que es único, solo» (s03) (55)
  - «OriginalFileName viene del PE header, no del disco» (s04) (50; sale después de la respuesta a la pregunta)
  - «Sigma no corre en el SIEM tal cual: se convierte» (s05) (48)
- **Pregunta para pensar:** «Otro nombre de fichero: ¿cuál sigue saltando?» (s04) (45; `holdMs` 4500; las dos reglas, A por
  el nombre del fichero y B por el nombre original, siguen a la vista, junto a un tercer evento de tres campos con un nombre
  cualquiera, `otro-nombre.exe`, y el mismo nombre original). **La hipótesis va dicha en la propia pregunta**: en el evento
  que ya se enseñó (`wcssvc.exe`) las dos reglas avisan, y la pregunta solo funciona si el nombre cambia otra vez. Es una
  elección de verdad entre dos reglas, no un sí o no. Respuesta: B. El nombre del disco lo cambia el atacante cuando quiere;
  el nombre original va dentro del programa y renombrar no lo toca (s5m3q9, `:782-796`); y B no se libra del filtro por
  casualidad, sino porque `otro-nombre.exe` no es `certutil.exe`. **El título de la escena («Sigma, línea a línea») no da la
  respuesta**, y el mensaje de VELVET CICADA se contesta en neutro («pues vamos a ver qué mira esta regla») para que la
  pregunta no llegue ya contestada. La respuesta no promete que el campo sea inalterable: dice «renombrar no lo toca». **Aviso
  de la revisión:** la pregunta casi se contesta sola (A pide `wcssvc.exe` y el evento es otro); la variante que obliga a
  usar lo contado está en la decisión 7 y en la pregunta 4 para Lidia.
- **Mensajes interceptados** (VELVET CICADA; tutea, ironía, **dice «analista»**: la sección ya lo hace en su ficha de jefe,
  `src/data/course-gcti.ts:95`; empuja atajos de método, nunca una hipótesis, y no confiesa nada; no repite el «Bloquea…» de
  V7 y V15 ni el «Córtame ya» de V22: el primero es un cebo en tono de burla y el segundo, una fanfarronada):
  - s03 (cap. I): «Una palabra de mi programa y ya me pillas. Qué fácil, analista.» (63). El error: una regla de una sola
    cadena. La voz, más o menos así: «Una palabra que lleva medio mundo salta con todos. Una que solo lleva él puede saltar sola.
    Por eso la condición tiene dos caminos.» (la respuesta deja las dos ramas, para no contradecir la tarjeta de s03 ni la lección,
    `:520`). Nada de «el atacante quiere que fallen tus reglas»: es un cebo, no una confesión.
  - s04 (cap. II): «A mis herramientas las llamo como quiero. Tu regla no lo verá.» (62; «herramientas» y no «mi programa»,
    porque lo que la regla B ve es una herramienta de Windows renombrada, y para que no se lea como si el grupo cambiase de
    nombre, que es el «Llámame GLASS VIPER» de V3). El error: creer que renombrar esquiva cualquier regla. La respuesta
    neutra de apertura: «Pues vamos a ver qué mira esta regla.»; la de verdad llega tras la pregunta («Una regla por el nombre
    del fichero, quizá. Esta, no.»; **que no sea la frase de V22** «tiene razón en algo»: M2 es de la familia de «Bloquea mi
    hash» de V7 y «Me mudo en cinco minutos» de V22, y la respuesta tiene que ser otra).
- **Cierre:** tres reglas y una sola tarea.
  1. YARA mira dentro de un fichero y Sigma mira lo que ocurre en los registros. Y Sigma no corre en el SIEM tal cual: se
     convierte.
  2. Una cadena genérica sola salta con medio mundo: pídele compañía, o apóyate en una pieza única, como el PDB.
  3. Apóyate en lo que cuesta cambiar: el nombre original, no el del disco. Entre estas, la que más aguanta; pero ninguna dura
     para siempre, así que mide si tu regla dispara.

  Tarea: las diez preguntas de la lección s5m3 (las q7 y q9 contestan la base de este vídeo; la q10, STIX y TAXII, es de V8).
  El Lab 3B queda como práctica de lo que el vídeo no hace (elegir cadenas y umbral): se nombra en las notas, no en el cierre,
  porque el cierre lleva una sola acción.

**Se queda fuera** (y dónde está):
- **STIX y TAXII** (`src/data/s5.ts:583-623`, s5m3q8 y q10): es la mitad de la lección que V8 ya cuenta. Ni el indicador de
  `cdn-sync-status.example` del JSON (`:592-618`, `confidence: 80`, `valid_until` de 2026-07-18): V8 y V22 lo dejaron fuera a
  propósito (registro §7, V8).
- **El TLP aplicado** (`:624-629`, check `:640-654`): solo asoma `tlp = "AMBER"` como texto de la regla, sin explicarlo. El
  anexo técnico de la lección (`src/data/labs.ts:1032,1123`) es del Lab 5B.
- **Los tres tipos de diseminación táctica y el contexto mínimo** (`:477-487`, s5m3q1 a q5): una frase en s01, «un indicador
  caduca»; el detalle, en la lección.
- **Los bytes `$op`** (`6A 40 68 00 30 00 00`), los modificadores `ascii` y `wide` y el significado de «section map»: la
  lección no los explica y el vídeo tampoco (a verificar con el material oficial).
- **Cómo se convierte Sigma** y a qué productos (Splunk, Sentinel, Elastic, `:525`): ni el proceso ni los nombres de producto
  salen; la pantalla dice «tu SIEM». Tampoco sale que haya herramientas que evalúan Sigma sin SIEM (de memoria): por eso la
  frase es «no corre en el SIEM tal cual» y no «no se ejecuta».
- **El Lab 3B y las preguntas de YARA de s3m5** (`src/data/s3.ts:1123-1163,1209-1236`): ver «Laboratorios».
- **La regla de s2m5 de la cadena entera como regla escrita ni los niveles de la pirámide**: sale como tercer escalón, solo
  con su nombre; no se escribe en Sigma ni se muestra su texto (`src/data/s2.ts:1200`, V7).

**Laboratorios y preguntas que ya ejercitan el tema (penalización L):**
- **Lab 3B · YARA Forge** (`src/data/labs.ts:114-124`; datos `:746-843`; `src/components/labs/YaraLab.tsx`): elegir cadenas y
  `any`/`2`/`all` frente a cuatro muestras. **No se repite** la selección, ni sus seis cadenas (`vc_stage2.bin`, los bytes
  `{ 8B 45 FC 33 45 F8 8B 4D F4 }`, el user-agent con `MSIE 9.0`, `kernel32.dll`, `POST /api/v2/telemetry`), ni sus cuatro
  muestras (`VC_Loader_v1.dll`, `VC_Loader_v2.dll`, `VendorUpdater.exe`, `ChatHelper.exe`), ni las palabras «variante 1» y
  «variante 2». **Una coincidencia que se acepta:** su cadena `s1` es la misma ruta del PDB que `$pdb` de la regla de la lección
  (`labs.ts:772`, con la nota «solo variante 1», `:775`); el vídeo la enseña como la enseña la lección y dice «a veces se
  queda escrita», nunca «la llevan todas» ni «la regla encuentra la familia entera». Las otras tres cadenas de la regla
  (`$api`, `$pipe`, `$op`) son de la lección, no del laboratorio.
- **Lab 2C** (`labs.ts:88-97,340-393`, ítem `:363`: «Create a Sigma rule alerting whenever an LNK spawns PowerShell»,
  Detect): **no sale** esa regla ni se clasifica nada en verbos de la matriz.
- **Lab 5A** (`labs.ts:163-173`, calibración) y **Lab 5B** (`labs.ts:174-189`; anexo técnico y marcas TLP, `:1032,1115-1130`):
  nada. No se pone TLP a ningún producto ni se valora ningún hallazgo.
- **Preguntas de s3m5** (`src/data/s3.ts:1135-1163` y q4, q5 en `:1209-1236`): es el mismo tema en la sección anterior. El vídeo
  da la misma idea (compañía) con otro ejemplo y otra pregunta; no repite «Mozilla/5.0» ni «any of them».
- **Preguntas de colocación** `pl-s5q7` (`src/data/placement-gcti-s5.ts:131-144`), `pl-s3q10` (`placement-gcti-s3.ts:180-193`) y
  `pl-s3q12` (`:210`): no se usan sus escenarios (un servidor de ficheros retirado, una cervecería, un operador de
  transbordadores) ni se restan sus respuestas.
- **s2m5** (`src/data/s2.ts:1212-1223`, q8 `:1360-1373`): V7 ya contestó el check de «dónde va el esfuerzo»; el vídeo cita la
  frontera de q8 («si cambia de herramienta, esa regla ya no ve») y no la regla de la cadena entera.
- **s5m3** (`src/data/s5.ts:568-582,655-669`, q7 `:758-772`, q9 `:782-796`): el vídeo es su explicación. El check de
  `:568-582` llega **antes** que el vídeo; el de `:655-669` queda contestado (ver «Inserción»). La q7 dice «la inversión más
  duradera» y el vídeo «ninguna regla es para siempre»: no se contradicen (la q7 compara con listas y hashes); la frase de
  cierre dice «entre estas, la que más aguanta».

**Canon nuevo que fija V27** (nada de esto estaba en los datos del curso; lo posterior debe respetarlo):
- **Sin fecha ni hora**, como V9, V15, V22 y V23. No se ordena contra la cronología del registro. Es posterior a V7 en lo que
  cuenta (la regla habla del `wcssvc.exe` que V7 enseñó) y no se coloca más.
- **VELVET CICADA habla por primera vez**, con la voz de Pablo y el efecto `machine`, con dos mensajes sin fecha que pasan a ser
  canon de su voz: «Una palabra de mi programa y ya me pillas. Qué fácil, analista.» y «A mis herramientas las llamo como
  quiero. Tu regla no lo verá.» Ninguno confiesa nada ni dice qué es VELVET CICADA; la voz de la narradora sigue sin nombrarlo.
- **El SOC de Meridian pregunta** «¿qué le damos que dure?»: es el equipo de §3, sin persona, con una pregunta y ninguna
  decisión ni postura.
- **Las dos reglas de la lección salen en pantalla como «extracto de la lección · ficticia»** (el rótulo que V9 usó para su
  matriz), **sin cuatro líneas que la lección sí lleva** (retoque a propósito): `date = "2026-04-18"` y `reference =
  "Internal report MER-2026-011"` de la regla YARA (`s5.ts:502-503`) y `id` y `references` de la regla Sigma (`:532,535-536`).
  Motivos: la numeración MER-2026-011 choca con MER-2026-019 y MER-2026-023 (registro §5 punto 17), la fecha ordenaría el
  vídeo y el `id` de la lección no es un UUID válido (`4b8d2f6a-9c31-4e02-b7aa-meridian0042`). Las dos reglas siguen siendo
  válidas sin esas líneas (ver «Reglas en pantalla»). **El vídeo no dice que estén desplegadas ni que hayan saltado.**
- **El autor «Meridian CTI» es solo el de la regla YARA** (`s5.ts:500`); la regla Sigma de la lección **no lleva autor** y el
  vídeo no se lo pone. El registro (`velvet-cicada.md:98`) dice «autor de flash alert, YARA y Sigma»: al congelar, **apuntar
  allí que el autor de la Sigma no consta** (esa edición no es de esta ficha).
- **`wcssvc.exe` y su comando ya son canon** (V7 s03 y `s2.ts:1182`, registro §3 «Capacidades»): V27 no los inventa y no
  añade nada sobre ellos. **Lo nuevo es** la regla A (`Image|endswith` `wcssvc.exe`, solo del vídeo), el evento con el
  nombre normal (`certutil.exe` con el mismo comando) y el de `otro-nombre.exe`, que es un placeholder de la analogía y no
  sugiere que el actor haya usado un tercer nombre. Los tres eventos son «evento de ejemplo», sin equipo, hora ni cuenta, y la
  voz habla en condicional («si llega un evento así»), nunca «salta» en pasado: un acierto retrospectivo de una regla nueva es
  justo lo que V7 declaró «sin fecha ni dueño».
- **La imagen del aeropuerto** (escáner, registro de la puerta, tarjeta de embarque, pasaporte) es de la analogía, no del caso.
- Ninguna persona, fecha, equipo, hash, dominio ni IP nuevos.

**Reglas en pantalla (escritas completas y comprobadas con `check-v27-fix.mjs`, que las extrae de esta ficha y las compara con
la plantilla de `src/data/s5.ts`):**

Regla YARA, rótulo «extracto de la lección · ficticia» (`src/data/s5.ts:497-516`, sin `date` ni `reference`; llaves 2/2,
paréntesis 3/3, las tres secciones presentes; la pantalla rotula `$pdb` «único» y `$api`, `$pipe`, `$op` «de compañía»):

```
rule GLASSVIPER_Loader_MemMap
{
    meta:
        author      = "Meridian CTI"
        description = "GLASS VIPER stage-1 loader: section map + named pipe"
        tlp         = "AMBER"

    strings:
        $api  = "MapViewOfSection" ascii
        $pipe = "vc_pipe_%08x" ascii wide
        $op   = { 6A 40 68 00 30 00 00 }
        $pdb  = "D:\\proj\\cicada\\loader\\Release\\ldr.pdb"

    condition:
        uint16(0) == 0x5A4D
        and filesize < 250KB
        and ( $pdb or 2 of ($api, $pipe, $op) )
}
```

Regla Sigma, rótulo «extracto de la lección · ficticia», sin autor (`src/data/s5.ts:531-551`, sin `id` ni `references`; el
`'\certutil.exe'` es como queda tras el escape de la plantilla de la lección):

```
title: GLASS VIPER Staging via Renamed Certutil
status: experimental
description: Renamed certutil.exe decoding a staged payload
logsource:
    product: windows
    category: process_creation
detection:
    selection:
        OriginalFileName: 'CertUtil.exe'
        CommandLine|contains:
            - '-decode'
            - '-urlcache'
    filter_expected:
        Image|endswith: '\certutil.exe'
    condition: selection and not filter_expected
falsepositives:
    - Admin tooling that copies certutil under another name (rare)
level: high
```

Regla ingenua A de la pregunta (solo en pantalla, «ejemplo»; mismo formato, mismo `logsource`):

```
title: Renamed Certutil by file name (example)
logsource:
    product: windows
    category: process_creation
detection:
    selection:
        Image|endswith: '\wcssvc.exe'
    condition: selection
level: high
```

Los tres eventos de ejemplo, como tarjeta de tres campos (el evento legítimo lleva **el mismo nombre original** que el
renombrado y distinta `Image`; lo que lo libra es el filtro, no el nombre original):

| Evento de ejemplo | `Image` | `OriginalFileName` | `CommandLine` | Regla A | Regla B |
|---|---|---|---|---|---|
| 1 · nombre normal | `certutil.exe` | `CertUtil.exe` | `-decode a.txt payload.bin` | no avisa | no avisa (lo cubre `filter_expected`) |
| 2 · ya conocido de V7 | `wcssvc.exe` | `CertUtil.exe` | `-decode a.txt payload.bin` | avisa | avisa |
| 3 · el de la pregunta | `otro-nombre.exe` | `CertUtil.exe` | `-decode a.txt payload.bin` | no avisa | avisa |

- **Qué no es de la lección:** solo la regla A y los tres eventos. El `$pdb` va con `\\` doble porque así se escribe una barra
  en YARA; en la pantalla de V14 la ruta sale con una barra, que es como se escribe fuera de una regla. `MapViewOfSection` es
  subcadena de `NtMapViewOfSection` (V15 cambió la lección de s3m2 a esa forma, `src/data/s3.ts:333`; registro §3
  «Capacidades»), así que la cadena sigue valiendo.
- **A verificar con el material oficial** (no van en tarjeta ni en voz): que `title`, `logsource` y `detection` sean los tres
  campos obligatorios de una regla Sigma y que `id` y `references` sean opcionales (lo que se afirma aquí es solo «sigue siendo
  YAML válido»); que `OriginalFileName` sea técnicamente un campo del recurso de versión del PE y no de su «header» (la lección
  y la q9 lo llaman «PE header», `s5.ts:555,789`; V7 ya dijo «cabecera PE»; la tarjeta copia la lección y la voz dice «por
  dentro del programa»); que un actor no pueda reescribir ese campo al recompilar (la lección solo dice «renombrar no lo
  cambia»; en una copia de `certutil` no se puede tocar sin invalidar la firma de Microsoft, de memoria); que `-urlcache`
  **descargue** y no decodifique (de memoria; por eso la voz dice «decodificar o descargar» y nunca «las banderas de
  decodificar»); que Chainsaw, Hayabusa y Zircolite evalúen Sigma sin SIEM (de memoria; la frase es «no corre en el SIEM tal
  cual»); que `$op` sea `push 0x40; push 0x3000` (de memoria; el vídeo no lo explica); y que `OriginalFileName` lo dé Sysmon
  y la mayoría de EDR pero no el evento 4688 de Seguridad (aviso para las notas, no para la voz).
- **Notas para `script-notes.md`:** el filtro `endswith '\certutil.exe'` admite cualquier carpeta (un `certutil.exe` copiado
  a otra ruta queda filtrado) y sale en s05 como «una copia en otra carpeta»; `vc_pipe_%08x` es el molde que está en el
  binario, no el nombre ya con número que enseñaron V3 y V15; la ruta del PDB es la «etiqueta del taller» de V13 a V15 y
  V27 no la nombra así (decisión 9).

**No se toca:**
- **Ningún hash, en pantalla ni en voz:** ni `4c81...b3` ni `9f3a...e1`/`9f3a2c...e1`, ni un valor ilegible (registro §5
  puntos 1 y 11; V7 s05 ya hizo la comparación). **No se dice qué muestra cumple la regla YARA**: V15 dejó dicho qué
  significaría un acierto y no enseñó ninguno, y V14 decidió que `4c81...b3` lleva el PDB «solo para el registro». El vídeo
  no pasa ninguna regla por ninguna foto. Los bytes de `$op` son código, no un hash.
- **`winhlp.exe` y `updsvc.exe` no salen.** `wcssvc.exe` sí (V7 y la lección), pero **sin hora, sin equipo y sin añadirlo a la
  cadena de s2m1/V13** (registro §5 punto 19). La voz dice «un programa de Windows, con otro nombre».
- **El dosier de BROKEN CHAIN** (`src/data/course-gcti.ts:40`): ni «el mismo PDB en tres muestras», ni cuántas lo comparten, ni
  «VELVET CICADA ya tiene cara técnica». La palabra «cicada» de la ruta sale tal cual y la voz no la comenta (como V14).
- **La solución del Lab 3B** (registro §4, «sin regla escrita»): nada de lo que ya se enumeró arriba.
- **El dosier de LAST WORD** (`src/data/course-gcti.ts:96-97`): ni «espionaje dirigido al programa de propulsión», ni «caso
  cerrado», ni el informe al consejo. Los mensajes no dicen qué hará VELVET CICADA.
- **Fecha 2026-04-18, MER-2026-011, el flash alert MER-FA-2026-014** (`src/data/s5.ts:47-69`) y la ola de phishing de abril.
- **El C2, el certificado y el correo de registro** (`update-svc-cdn.com`, `CN=updatesvc`, `kazuo.tanji@`): no salen.
- **Lab 5B**: ningún juicio ni marca TLP. **Los casos reales de S5** (`src/data/s5.ts:836,855`).
- **Los niveles de la pirámide** («artefactos», «herramienta», «cima», «TTP»): no se rotula ninguno (decisión 5).
- **La voz no dice «cargador» ni «loader»** y la analogía no tiene ningún objeto con ese nombre.
- No se culpa a nadie: ni al SOC por pedir algo que dure ni al equipo por escribir primero la regla ingenua. Casi todo el mundo
  empieza por el nombre.

**Comprobación de límites** (recuentos hechos con un script de Node, `check-v27-fix.mjs` en el directorio temporal de la
sesión, no a ojo; perfil `capsula-yt`, `profiles.mjs:58-70`; las reglas de pantalla se extraen de esta ficha y se comparan con
la plantilla de la lección evaluada desde `src/data/s5.ts`):
- Duración: suma 218 s (seis escenas: 18, 34, 46, 60, 36 y 24); estimado ~250 s; renderizado previsto ~230–235 s; ventana
  190–260. Sí.
- Capítulos: 3 (máximo 3). Sí.
- Conceptos clave: 3 (2–3), con como mucho dos tarjetas por concepto (2, 1 y 1). Sí.
- Tarjetas: 4 (3–5), una por escena de s02 a s05 y ninguna en s01 ni en s06, todas con `"objective": "Dissemination"`.
  Caracteres: 39, 55, 50 y 48 (máximo 58, `EXAM_TEXT_MAX`). Sí.
- Pregunta para pensar: 1, en s04; 45 caracteres (máximo 48); `holdMs` 4500 (mínimo 4000); es una elección entre dos reglas, no
  un sí o no. Sí.
- Mensajes interceptados: 2 (1–2), en s03 (cap. I) y s04 (cap. II), uno por capítulo, ninguno en la escena final; 63 y 62
  caracteres (máximo 70); `holdMs` 3500 (2500–4500). Sí.
- `video.json` lleva `"adversary": "VELVET CICADA"`, que es el de S5 (`course-gcti.ts:93`). Sí.
- Sin flechas, marcas de verificación, viñetas ni emoji (`FORBIDDEN_SYMBOLS` de
  `video/engine/scripts/lib/narration.mjs:23`) ni `{}[]|<>` en tarjetas, pregunta y mensajes (`:288,323`). El carácter `|` de
  `Image|endswith` va solo en la pantalla de la regla, no en ninguno de esos tres campos. Sí.
- Reglas en pantalla: YARA y Sigma idénticas a la lección salvo las cuatro líneas retiradas; llaves 2/2 y paréntesis 3/3 en la
  YARA; las cuatro cadenas se usan; sin ningún hash en reglas, tarjetas, mensajes ni pregunta. Sí.
- Ningún identificador leído en voz (`IDENTIFIER_PATTERNS`, `narration.mjs:135-143`): `certutil` suelto no encaja con el
  patrón de dominio; `OriginalFileName`, `wcssvc.exe` y `vc_pipe_%08x` solo en pantalla. Sí.
- `wordBudget` por escena: 49, 92, 124, 162, 97 y 65 (589 palabras); frases de voz de muestra de ≤ 22 palabras. El título de la
  escena de la pregunta y el del capítulo II («Qué mira cada regla») no la destripan. Sí.

**Decisiones de esta ficha** (con la alternativa descartada de cada una):
1. **Se muestra la regla frágil de Sigma por nombre de fichero, no la de hash.** Alternativa descartada: repetir la regla por
   hash de V7 como «suelo» (`s05-otra-ropa.ts:24`): ya está contada, obligaría a elegir qué foto y qué hash, y roza §5 puntos
   1 y 11. La frágil de YARA es la cadena genérica sola (la del check de la lección).
2. **VELVET CICADA habla, con la voz de Pablo.** Alternativas descartadas: (a) GLASS VIPER, que es el adversario de S2 y no
   el de la sección (la lección lo nombra en las reglas, pero la convención es el de la sección, §1 del plan); (b) la voz de
   Laura, que es la de PAPER CRANE y acaba de oírse en V23 el mismo día. Riesgo, y es mayor de lo que parecía: Pablo +
   `machine` es la voz **por defecto** del adversario y la usan GLASS VIPER (V3, V7, V13, V14, V22), HOLLOW LANTERN (V4, V8,
   V15) y SILENT PAGER en Security+, así que VELVET CICADA sonará igual que dos de los otros tres adversarios GCTI; se
   compensa con la firma «VELVET CICADA» en pantalla y con el «analista». Si Lidia quiere que el jefe de S5 suene distinto, el
   hueco es un `fx` propio (como en Security+: `cifrado`, `telefono`, `megafonia`), no otra voz.
3. **El vídeo va tras el primer check y antes de STIX/TAXII**, no al final de la lección. Alternativa descartada: último
   bloque tras el check 3 (como V22): resumiría lo que quedó a tres secciones de distancia. Coste aceptado: el check 3 queda
   contestado.
4. **Reglas en pantalla recortadas en cuatro líneas** (`date`, `reference`, `id`, `references`) y rotuladas «extracto».
   Alternativa descartada: copiarlas tal cual, que afirma 2026-04-18 y MER-2026-011 en pantalla (§5 punto 17); y descartado
   también el rótulo «ejemplo de la lección» a secas, que sugiere copia literal.
5. **No se redibuja la pirámide y no se rotula ningún nivel.** Las fuentes se contradicen (la tabla de s5m3 pone Sigma en
   TTPs, `s5.ts:565`; el árbol de s2m5 pone la línea de `wcssvc.exe` en `TTP - tough`, `s2.ts:1182-1185`; V7 puso el nombre
   en Tools). Alternativas descartadas: (a) rotular el escalón 2 «herramienta» con los nombres de V7, que choca con las otras
   dos; (b) nombrar las dos líneas y decir que V27 sigue a V7, que mete en un vídeo de reglas un debate de la pirámide. La
   escalera lleva tres rótulos de lo que mira cada regla y la frase de s2m5q8.
6. **La tarea es las diez preguntas de la lección, no el Lab 3B.** Alternativa descartada: mandar al Lab 3B, que es de S3
   y practica algo que el vídeo no hace; sale en las notas, no en el cierre (una sola acción).
7. **La pregunta se queda en «¿cuál sigue saltando?» con la regla A frente a la B, y el filtro es lo que la contesta.**
   Es válida y sin error técnico, pero casi se contesta sola. Alternativa (no elegida, decisión de Lidia): «Decodificador
   propio: ¿cuál sigue viéndolo?» (43), con A, B y el evento de un programa del actor con otro nombre *y* otro original;
   respuesta «Ninguna de las dos. Hace falta subir un nivel», con `miss` en A y en B y `hit` en la regla de la cadena entera
   (s2m5q8). Cambia el mensaje 2, la respuesta de s04 y la escalera de s05 (que pasaría a ser el cuerpo de la respuesta).
8. **No se funde ni se recorta ninguna escena para quitar el solape con V7; se cambia lo que lleva s05.** El escalón del
   nombre original y el del disco (V7 s03) pasan a una frase en s04; la escalera (V7 s05) queda en tres chips de ~6 s; el tiempo
   de s05 va a «qué la rompe» (YARA, Sigma por nombre original, filtro). Alternativas descartadas: (a) quitar la escalera por
   completo (se queda como puente a la q8 y a V7); (b) fundir s05 en s06, que dejaría la tarjeta de Sigma en el cierre, donde
   el validador no admite tarjeta; (c) fundir s04 y s05 en una escena de 96 s, que supera el techo de densidad. La suma sigue
   en 218 s.
9. **La ruta del PDB no se nombra como «la etiqueta del taller» de V13 a V15.** La regla de «una imagen por concepto» lo
   impide y el taller es de V14. Alternativa descartada: una referencia de una frase («la etiqueta del taller de V14»), que ata
   el hilo pero añade una imagen más a un vídeo que ya tiene el aeropuerto.

**Riesgos de solape:**
- **V7** (`video/attack-piramide`): el nombre original, `wcssvc.exe` y la cadena entera ya salen en s03 y s05 de V7. V27 no
  repite su tarjeta («Detecta el comportamiento: sobrevive a recompilar») ni la ropa, el acento y «cómo anda», ni la regla de la
  cadena entera como texto; el nombre original va en **una frase**, la escalera en **tres chips**, y añade cómo se escribe la
  regla de nombre original (lectura línea a línea del filtro y la condición) y qué rompe cada regla. Lo nuevo es más de la
  mitad de s04 y s05; lo repetido es una frase y los tres chips.
- **V3** (`video/diamond-e7/narration.json`, s03-04): ya dijo en voz que el patrón del pipe suele seguir aunque recompilen
  (`vc_pipe_%08x`). V27 lo usa como línea de la regla, dice «el molde», sin repetir la frase y sin la imagen del acento.
- **V8** (`video/stix-isac`): comparte la lección de origen en espíritu (reglas, indicadores). V27 no enseña STIX ni TAXII, ni
  caducidad ni el indicador de `cdn-sync-status.example`.
- **V22/V23**: tres vídeos con un adversario que empuja un atajo. M1 y M2 son uno de método («una palabra») y una
  fanfarronada («me cambio el nombre»), no un «bloquea».

**Preguntas para Lidia** (ninguna bloquea; recomendadas entre paréntesis): (1) ¿El vídeo va tras el primer check de la lección
y antes de STIX/TAXII (**recomendado**), o al final, tras el check 3? (2) ¿VELVET CICADA habla ya en este vídeo, con la voz de
Pablo (**recomendado**), o se queda en GLASS VIPER por ahora? (3) ¿Cómo dices YARA, Sigma y certutil? (4) ¿La pregunta se queda
como «¿cuál sigue saltando?» (**recomendado**, es válida) o se cambia por la del decodificador propio, que obliga a usar la
escalera (decisión 7)?

**Cambios de la revisión** (2026-10-14, `revision-gcti.md` y `reconciliacion.md`):
- **Corregir 1 · escalera:** quitados «artefactos», «herramienta» y «cima»; tres rótulos («el nombre del disco», «el nombre
  original», «la cadena entera») y la frase de s2m5q8. Concepto 3, tabla de escenas, tabla frágil/robusta, párrafo de la
  pirámide y decisión 5 reescritos.
- **Corregir 2 · `wcssvc.exe`:** «no son hechos de Meridian» retirado; ahora el canon dice que `wcssvc.exe` y su comando ya
  son de V7 y que lo nuevo es la regla A y los eventos con el nombre normal y `otro-nombre.exe`. Rótulo «evento de ejemplo»
  en pantalla y condicional en voz.
- **Corregir 3 · `-urlcache`:** «banderas de decodificar» fuera; «una de dos banderas de uso» y «decodificar o descargar»;
  añadido a «A verificar».
- **Corregir 4 · «cargador»:** analogía con botella de agua, paraguas y libro; la voz dice «el programa» y no «cargador» ni
  «loader» (el nombre de la regla lleva «Loader» solo en pantalla).
- **Corregir 5 · compañía y PDB:** tarjeta 2 «Cadena genérica, acompañada. El PDB, que es único, solo» (55); la pantalla marca
  `$pdb` «único» y `$api`, `$pipe`, `$op` «de compañía»; la imagen ya no promete que cualquier pareja sea rara.
- **Corregir 6 · autor:** «extracto de la lección · ficticia»; autor solo en la YARA; la Sigma, sin autor; apuntado el aviso
  para el registro de §3.
- **Corregir 7 · recompilar:** «sobrevive a recompilar» fuera; entra la frase «una regla de YARA vive mientras el programa
  conserve esas piezas» (ya no se recorta); columna «Robusta» pasa a «Con menos ruido»; cierre regla 3 matizada.
- **Corregir 8 · eventos:** tarjetas de tres campos (`Image`, `OriginalFileName`, `CommandLine`); el legítimo lleva el mismo
  original; el filtro marcado; el hueco de «cualquier carpeta» sale en s05 y en las notas.
- **Corregir 9 · mensaje 2:** «A mis herramientas las llamo como quiero. Tu regla no lo verá.» (62).
- **Solape con V7:** una frase en s04 y tres chips en s05; s05 se dedica a «qué la rompe»; suma 218 s sin cambios; decisión 8.
- **De «a tener en cuenta» (aplicados):** 2 (Sigma «no corre en el SIEM tal cual», tarjeta de 48 y columna «se traduce»), 4
  (decisión 2 y respuesta distinta de la de V22), 5 (capítulo II «Qué mira cada regla»), 6 (`falsepositives` al orden de
  recorte), 8 (par `meta`/`strings`/`condition` en voz), 9 (el molde del pipe), 10 (cierre «entre estas, la que más aguanta»).
- **Recontado** con `check-v27-fix.mjs` (tarjetas 39, 55, 50, 48; pregunta 45; mensajes 63 y 62; suma 218 s).

**Hallazgos no aplicados:**
- **A tener en cuenta 3 (tarjeta «PE header»):** se deja la tarjeta como la lección y V7 (50 caracteres); el examen usa «PE
  header» y la voz ya dice «por dentro del programa». Pasa a «A verificar» con el aviso de Sysmon, EDR y el evento 4688.
- **A tener en cuenta 1 (pregunta que casi se contesta sola):** no aplicado en la propuesta, por ser decisión de Lidia según el
  revisor; queda como decisión 7 y pregunta 4, con la variante lista.
- **A tener en cuenta 7 (etiqueta del taller):** resuelto como decisión explícita (9), no como frase nueva.
- Ninguna de las nueve correcciones resultó equivocada al contrastarla con `src/data/s5.ts` y `src/data/s2.ts`.

## 6. Prerrequisitos (bloqueantes, en orden)

- **P0 · Commit del trabajo de vídeo actual.**
  - Nada de `video/` ni de `public/videos/` está en git.
  - Hay 9 archivos modificados sin commit: tipos, BlockRenderer, tests, sp4-part3/4 y package.json.
  - Lo decide la usuaria; yo no hago commit sin que lo pida.
- **P1 · Esperar a la integración de ElevenLabs, que está en curso en otra sesión.**
  - Esa sesión está cambiando `video/siem/scripts/lib/*` y `video/edr/generate-elevenlabs.mjs`.
  - Los briefs son agnósticos respecto a la voz: se usará la que fije ese trabajo, la misma en todos los vídeos.
  - No se toca `scripts/lib` hasta que ese trabajo esté integrado.
- **P2 · Generalizar la tubería SIEM antes de V1**, que es el segundo vídeo sobre ella. Si no, acabaremos con N copias bifurcadas.
  - **HECHO (2026-09-25), salvo la retirada de `video/edr/`, que queda para V1.**
    - Motor en `video/engine/` y un `video.json` por vídeo (en vez de ampliar `storyboard.json`, para no
      alterar el `sourceHash` del SIEM).
    - Todos los scripts aceptan `--video <slug>`.
    - Los perfiles viven en `scripts/lib/profiles.mjs`.
    - Regresión del SIEM comprobada:
      - timeline, transcripción y VTT regenerados byte a byte idénticos;
      - 10 fotogramas renderizados antes y después, idénticos salvo 6 píxeles de la barra de progreso (±2/255).
  - **Retirar `video/edr/`** y sus scripts `video:*` de `package.json` solo cuando el código de ElevenLabs de `video/edr/generate-elevenlabs.mjs` se haya migrado al motor compartido.
  - **Motor compartido y una carpeta por vídeo.** Cada carpeta `video/<slug>/` lleva `storyboard.json`, `narration.json`, `lexicon.json`, `scenes/`, `data/` y `Poster`.
  - **Parametrizar los valores fijos:**
    - `paths.mjs`: nombres de salida `siem-blue-team-*`, `COMPOSITION` y `POSTER_STILL`;
    - `SCENE_IDS` en `validate-timeline.mjs` y la unión `SceneId` en `src/timeline/types.ts`: derivarlos del storyboard;
    - el límite de 5 capítulos;
    - título y descargo del transcript: descargo **por pista**;
    - ventana de duración, reglas de estilo y objetivo de tamaño: un **perfil** `principal`/`capsula` en `storyboard.json`;
    - `DEFAULTS` de `tts.py`.
  - **Reutilizar tal cual:** `ui/*`, `overlay/*`, `theme/*`, `timeline/load.ts`, `scene-props.ts` y `lib/{text,align,captions,remotion,narration,freshness}.mjs`.
- **P3 · Tests.** **HECHO en parte (2026-09-25):** la suite `lesson videos` recorre todos los bloques
  `t:'video'`. La comprobación «sin `.wav`/`.mp3` bajo `public/videos/`» queda para V1, porque hoy falla
  en local por `public/videos/edr/voice/*.wav`, que está ignorado por git.
  - Convertir la suite `SIEM lesson video` (`src/data/content.test.ts:247-284`) en una que recorra **todos** los bloques `t:'video'` de ambas pistas.
  - Añadir una comprobación de que no hay `.wav`/`.mp3` bajo `public/videos/`.
  - Los tests `node:test` de `video/**/scripts/lib` siguen fuera de vitest; se ejecutan a mano.
  - Nota: el VTT del EDR antiguo (ids `01-intro-1`) no pasaría la comprobación `^WEBVTT\n\n1\n`, otro motivo para rehacerlo.
- **P4 · Corrección del canon de VELVET CICADA — HECHO (2026-09-25).** Un vídeo congela el canon, así que esto iba antes de cualquier guion GCTI.

  | Dato | Conflicto | Corrección aplicada |
  |---|---|---|
  | `141.98.6.10` | VPS de `meridian-sso-portal.com` en s1m1 y lab3a; VPS de `update-svc-cdn.com` en E7 (s2m3) | Se mantienen s1m1 y lab3a. En E7 (s2m3), `update-svc-cdn.com` pasa a 185.220.x.x (shared hosting), «Resources» pasa a «hosting, dominio, cert TLS» y el párrafo dice «~14.000 dominios» en vez de «400». En lab2b, el ítem de Infrastructure pasa a «update-svc-cdn.com and the self-signed TLS certificate it presents» |
  | Hash del implante / huella del cert | SHA-256 `9f3a...e1` (E7) frente a SHA1 `9f:3a:c1…` (lab3a): casi idénticos | Se cambió la **huella del cert** en lab3a a `d4:7e:02…`, no el hash del implante. El hash `9f3a...e1` de E7 coincide a propósito con el `9f3a2c...e1` del informe de sandbox de s3m2, porque es la misma muestra |
  | `winhlp.exe` | Loader en s2m1, s2m2 y s2m5; certutil renombrado en s5m3 | Loader = `winhlp.exe`, certutil renombrado = `wcssvc.exe`; corregidos el párrafo de Sigma de s5m3 y la pregunta s5m3q9 |
  | Ruta PDB | 4 variantes (s2m4, s3m2, callout de s3m2, Lab 3B, lab2b) | Canon `D:\proj\cicada\loader\Release\ldr.pdb` en s2m4 (eventos y tabla), el callout de s3m2, lab2b y el string `s1` de Lab 3B. Las muestras del lab referencian el string por id, no por texto, así que el lab sigue funcionando |
  | `cdn-sync-status.example` | Relay, C2, phishing y harvest | Queda como infraestructura de entrega (relay en s2m1, phishing en s3m4/s3m5, harvest en s5m1). En s2m4, el beacon de Victim 1 pasa a `update-svc-cdn.com`. En s3m2, el C2 de respaldo pasa a un dominio propio, `ocsp-verify-node.example` (texto y check) |

  **Se deja sin tocar:**
  - `winhlp.exe SHA-256 4c81...b3` en el árbol de procesos de s2m5, frente al `9f3a...e1` de E7 y s3m2. Se puede leer como una variante recompilada (la propia lección enseña que los hashes rotan). Si V3 o la cápsula de s2m5 muestran ambos, conviene unificarlos.
  - El ejemplo genérico de PDB de stage 2 en la pregunta de s3m2 (`...\kaz\dev\stage2\...`): es otro binario.

  Verificado con `npm test` (133 en verde), `tsc` y la vista previa (Lab 3B muestra el nuevo `$s1`; E7 en s2m3 muestra 185.220.x.x). Ningún id cambia, así que el progreso guardado no se ve afectado.
- **P5 · Canon Sec+.**
  - Fijar el dominio público `haldenport.example`.
  - Anotar sin corregir la mezcla de TLD con los `haldenp0rt.com` de los quizzes de sp2.
  - Verificar la línea temporal V1 → SIEM → sp4m11 (3-9 por la tarde, 01:52, 04:12) contra sp4m10. Contra sp4m6 ya está comprobada.

## 7. Presupuesto del repositorio

- **Hoy:** `public/videos/` ocupa ~44 MB.
- **Tras la tanda 1:** ~+80 MB (3 × ≤25 + 1 × ≤12), menos ~10 MB del EDR retirado. Total ≈ 115 MB.
- **Tras la tanda 2:** ≈ 225 MB.
- GitHub Pages no tiene LFS y todo lo de `public/` se despliega. Si se superan unos 300 MB, conviene replantear el hospedaje de los MP4 antes de la tanda 3. Esto refuerza la disciplina de duración y de crf.

## 8. Flujo de producción por vídeo (recetario)

**Procedimiento vigente para los vídeos nuevos de las tres pistas.** Sigue la
[guía de producción y control de calidad](../../../video/engine/docs/produccion-blender.md) desde la selección
del guion hasta la comprobación en la lección. El mínimo es «NTP y la hora». Para síntesis, parte de Norte
en español de España. Respeta las grabaciones encargadas y conserva intactos los episodios ya grabados.
Los pasos siguientes conservan la preparación editorial y las instrucciones específicas de Remotion.
Para Blender cambia al procedimiento de la guía después de congelar el guion.

### Orden de trabajo (desde V5b, 2026-10-01)

**Vídeos pendientes de grabar en Remotion.** Al preparar cada `video.json`, activar `"clarity": true` y conservar
la pista `"music"`. Aplicar [Voz y lectura](../../../video/engine/README.md#voz-y-lectura) aunque una
ficha antigua recomiende otra mezcla. Partir sin `"mix"`. Comprobar el texto a 800 y 480 px de ancho,
las preguntas desplegadas y el espacio de subtítulos antes de grabar. Dejar intactos los vídeos ya grabados.

Sale de lo que costó V5: tres versiones de la hoja de grabación y dos frases regrabadas porque el canon de los
vídeos publicados vivía solo en sus datos en pantalla; cuatro horas de escenas con tres agentes y Whisper peleando
por la misma CPU; cuatro cortes a mano en la grabación. Los pasos detallados siguen más abajo.

0. **Saber en qué estado está cada vídeo antes de encargar nada** (desde el 2026-10-22). `node
   scripts/pending-scripts.mjs <salida.html>` (y se republica en la página «Guiones pendientes») hace `git fetch` y
   compara con **`origin/main`**, no con el `main` local de la copia principal, que puede ir muy por detrás (134 commits
   el 2026-10-22). Busca cada vídeo en **todas sus ramas** (`video-<slug>`, `video-<slug>-voz`…) y en **todos los
   worktrees** de `git worktree list`, también los de los scratchpads, porque la voz se importa y se renderiza en una
   rama `-voz` en un repo NTFS, no en el worktree del guion: el `tts/` vacío de `.claude/worktrees/video-<slug>` no
   quiere decir que esté sin importar. Un vídeo está en su lección cuando un bloque `t: 'video'` de `src/data` en
   `origin/main` lleva su póster (`videos/<slug>-poster.png`); si no, el id de YouTube sale del `youtube-upload.json`
   más reciente o de un commit propio de la rama `-voz`, y `oembed` dice si es público. Ese día, un encargo de
   «importar y producir nueve voces sin importar» salió de la página anterior, que solo miraba el worktree del guion y
   el `main` local: los nueve llevaban dos días renderizados, publicados y, ocho de ellos, enlazados en su lección.
   Si un encargo no cuadra con lo que dice la página, manda la página, después de regenerarla.
   **Desde el 2026-10-26 las hojas de grabación salen del texto de `origin/main`**, no del `out/guion-grabacion.md`
   del worktree del guion, y la tarjeta marca «Texto de main · fecha» y avisa en rosa si una rama `video-<slug>*` o la
   carpeta de trabajo tiene otro texto. Motivo: Lidia grabó V39 y V43 (2026-10-25) con el texto del 20-10 mientras main
   ya tenía el del 23-10 y las escenas se habían hecho sobre este; hubo que recuear 21 anclajes a mano. **Si una hoja
   cambia después de entregada, avisar antes de que grabe; si ya grabó, el texto grabado manda** (decisión de Lidia
   del 23-10) y se recuean las escenas, no se regraba.
1. **Diseño en una ronda.** Claude pasa la ficha entera (conceptos e imágenes, historia y canon nuevo, escenas,
   producción) con las opciones recomendadas ya elegidas; Lidia dice solo qué cambia.
2. **Guion contra el registro de canon.** Antes de escribir, se lee `docs/superpowers/canon/<campaña>.md`
   (`glass-harbor` en Security+, `velvet-cicada` en GCTI). Con el guion escrito, `canon-check.mjs --video <slug>`
   escribe `out/canon-refs.md`: cada equipo, cuenta, IP, dominio, hash, caso y hora del guion, con las líneas de los
   otros vídeos, lecciones y registro que ya lo usan.
3. **Dos revisiones en paralelo** (exactitud y naturalidad). La de exactitud lee el registro y `out/canon-refs.md`,
   además de la lección y el objetivo.
4. **Congelar el guion.** Con las revisiones aplicadas y `canon-refs.md` leído, `video.json` → `"frozen":
   "AAAA-MM-DD"`. Solo entonces la hoja de grabación sale como «versión definitiva»; antes es un «BORRADOR · no
   grabes todavía» y `script-sheets.mjs` avisa. Lidia recibe una sola hoja.
4b. **Arte con Magnific (opcional, desde el 2026-11-25).** Después de congelar el guion y antes de las escenas, las
   imágenes de las analogías se pueden encargar a Magnific; el piloto fue `vlan-arcedo` (encargo
   `docs/superpowers/plans/fichas-redes/R03-arte-magnific.md`, cuenta de créditos en
   `video/vlan-arcedo/public/art/CREDITOS.md`). Reglas de Lidia, sin excepción:
   - **Magnific pone la imagen; el motor pone todo lo demás.** Cada encargo pide «sin texto, sin letras, sin números,
     sin logotipos» y sin personas reconocibles. Ningún diagrama técnico se genera (puertos, tramas, etiquetas,
     subredes y preguntas siguen en código), ni voz, ni música.
   - **Qué se encarga:** una ilustración por analogía que la voz sostiene (la planta, la sala de correo, la puerta),
     el fondo de la miniatura y, como mucho, uno o dos clips de 5 s para un movimiento que el motor no dibuja bien.
     Las escenas de pregunta y los diagramas no llevan arte nuevo.
   - **Estilo de la serie:** «isométrico plano» sobre azul noche (referencia: `estilo-A` del piloto). Modelo explícito
     (Nano Banana 2.1, 16:9, 2k), nunca «auto». Las variantes de una imagen se sacan **editando** la buena, no
     generando de cero: así no se mueven las mesas.
   - **Clips:** siempre con fotograma inicial **y** final (el final se genera antes, editando el inicial); cámara
     fija; Kling 2.5, 5 s, 1080p, sin audio. Sin fotograma final el modelo inventa.
   - **Paradas:** Lidia elige el estilo si es una serie nueva y da el visto bueno al gasto antes de lanzar vídeo.
     Costes de referencia: imagen 65 créditos, clip 325; el piloto entero, 1.690.
   - **Dónde vive:** `video/<slug>/public/art/` (solo lo que usa el vídeo; descartes y pruebas de estilo fuera, porque
     Remotion empaqueta toda la carpeta) con un `CREDITOS.md` que apunta el gasto de cada pieza.
   - **En las escenas** (README del motor, «Arte generado»): la pieza `Illustration`; rótulo «imagen · no es el
     <escenario>» sobre cada analogía; donde el arte convive con colores que significan algo, va en un solo tono
     (`mono`); las escenas de pregunta lo usan apagado y quieto.
   - **Al subir:** `video.json` → `"credits": ["Ilustraciones generadas con IA."]`, que `youtube-meta` pone en la
     descripción.
5. **Escenas mientras se graba.** `scene-brief.mjs` copia en el bloque «Canon» del encargo lo que la ficha del vídeo
   (la de `fichas-*/` cuya línea «Carpeta» nombra la carpeta) dice del caso, las imágenes, el sello y los datos en
   pantalla (desde el 2026-12-10, F5 `donde-corre`): el autor lo revisa y añade colores y anti-spoilers, ya no lo
   copia a mano. Y en cuanto empieza la importación de la voz se lanzan los constructores, sin esperarla: Las piezas comunes y las escenas se montan sobre la línea de tiempo estimada, que ya
   tiene todas las marcas, mientras Lidia graba; con la voz real basta un repaso de fotogramas. Los trabajos pesados
   (render, `qa-frames`, la transcripción de Whisper, `verify-voice`) hacen cola solos (`lib/heavy-lock.mjs`, un
   candado en la carpeta temporal compartido por todas las copias del repo; `RENDER_LOCK=0` lo salta).
6. **Importar y verificar.** `master_voice.py` → `import-recording.mjs` → `audio.mjs` (línea de tiempo y
   `verify-voice`). Si `verify-voice` marca una frase, primero se mira si hay una toma limpia en la grabación:
   `recut_recording.py --map <wav>@<a>-<b>` enseña dónde están los silencios y `--part` monta las tomas buenas en un
   archivo corto que se importa con `--only`. Solo si no la hay, se regraba esa frase.
   Casos vistos el 2026-10-22 (V48–V51), todos sin regrabar:
   - **Falta s01-01.** Whisper se salta el arranque cuando repite su pista; el importador da los dos comandos
     (`recut_recording.py --part` y `import-recording --only s01-01 --lufs=…`). Antes, `--map` confirma que en ese
     tramo hay una sola lectura.
   - **«Stops inside a word» al final de un clip.** Whisper se inventa una palabra corta tras la última («persona.
     1.») y el corte cae dentro de esta. `--map` enseña dónde acaba de verdad la voz; se recorta hasta el silencio
     y se importa con `--only` y la ganancia de la importación completa. **Desde el 2026-10-26 el importador lo hace
     solo** (palabra fantasma recortada, borde empujado al silencio, «Comprobación de bordes» al final) y guarda la
     ganancia en `import-gain.json` para las reimportaciones con `--only`; ver el README del motor, «Guardias del
     importador».
   - **Frase que nunca se grabó** (V39 s06-03, 2026-10-25): el importador dice «no voice between the sentences»; en el WAV
     original hay silencio digital (−90 dB) donde debería estar. Se pide esa frase suelta, se masteriza con
     `master_voice.py` y se importa con `--only` (misma ganancia).
   - **Racha de palabras sin duración** (V43 s02-02): alucinación de Whisper; el importador las descarta solo.
   - **«Exam card … leaves its scene».** Con la voz real, la frase que ancla la tarjeta acaba antes que sus 5 s.
     Se alarga su `pauseAfterMs` (no cambia lo que se dice ni la grabación), no se acorta la tarjeta.
   - **«timeline.json is stale».** Cualquier cambio en `storyboard.json` o `narration.json` (aunque sea el orden
     de `requiredCues`) obliga a `audio.mjs` antes de renderizar; los efectos y su orden se ponen antes de importar.
   - **Palabra sin duración dentro de un clip** (vlan-arcedo s08-03, «la misma VLAN»: «VLAN» quedó con 0 ms y no se
     oye en el vídeo publicado). Antes de producir, busca en `tts/<id>.json` palabras de 0 ms que no sean fantasmas
     de Whisper y compara el principio y el final de cada clip con el guion.
   - **Equilibrar la voz.** Con los arreglos hechos, revisar `balance_voice.py --video <slug> --dry-run`
     y repetir sin `--dry-run` antes de producir. Escuchar las frases más débiles y más fuertes. Reservar
     `"mix"` para excepciones comprobadas de oído. Sin `duckDb`, la música baja según cada frase.
7. **Render en Remotion, YouTube y lección.** Desde el 2026-10-26 los pasos 6–7 hasta el MP4 masterizado son un solo comando,
   `node video/engine/scripts/produce.mjs --video <slug>` (audio → WAV del programa → master 1 → fotogramas → master 2 →
   resumen), que se para en el primer error y dice con qué `--from` retomar. En vídeos nuevos, separar la
   revisión del MP4 completo y la subida privada autorizada. Producir sin `--upload`.
   `produce.mjs` se niega a renderizar escenas que aún pintan `<Placeholder>`, a pasar por audio en un worktree
   sin la unión `.cache` y avisa de las palabras de 0 ms dentro de un clip (2026-12-10).
   Antes de renderizar, `video.json` lleva `"music": "Go On Going - Stayloose.mp3"`
   (desde el 2026-10-22 `render.mjs --master` se para sin ella: el ambiente generado sonaba a ruido y bajaba la voz
   a −18 LUFS en V47 y AP01–AP04; README del motor, «Masterización»). El registro tiene que decir `bed (music)` y el
   MP4 apuntar a −16 LUFS con techo de −1,5 dBTP. Comparar los mismos pasajes antes y después, revisar
   texto pequeño, sincronía y VTT con el reproductor y anotar tiempos y niveles antes de publicar.
   La miniatura no la renderizan los constructores de escenas: se mira entera antes de
   subir (la de V48 se salía por el borde derecho). `render.mjs --master`; `youtube-meta.mjs` (las etiquetas de tema salen de
   `video.json` → `"tags"`); subida con Lidia (ella arrastra el MP4, que pasa del límite de 10 MB de las herramientas
   del navegador, y la miniatura si el navegador integrado no puede elegir archivos) o, desde el 2026-10-05, por la
   API con `youtube-upload.mjs` (privado, README del motor, «Subida a YouTube por la API»). Tras confirmar la
   publicación, seguir [YouTube y plataforma](../../../video/engine/docs/produccion-blender.md#youtube-y-plataforma).
8. **Cerrar antes de abrir el siguiente.** El canon nuevo del vídeo se apunta en el registro de su campaña, y su PR
   se fusiona antes de empezar el vídeo siguiente, para que cada rama lleve solo lo suyo.

### Pasos detallados

Esta receta corresponde a Remotion. El cálculo de cuota solo se usa cuando se estudian esas voces alternativas.

1. **`storyboard.json`:** perfil, capítulos, escenas, `targetSec`, `wordBudget` y `requiredCues`, copiados de este plan.
   En los vídeos `-yt`, antes de escribirlo se recorta el brief a **4–6 conceptos clave** (2–3 en una cápsula) y
   `out/script-notes.md` dice qué se quedó fuera y dónde está en la lección (§1, «Narración hablada»).
2. **`narration.json` + `lexicon.json`:**
   - con marcado `{cue}` y `[display|spoken]`;
   - nuevas entradas de léxico para la pista (p. ej. Diamond, WHOIS, pDNS, DMARC);
   - exam cards y think prompts, que valida `analyzeNarration`.

   **Para los vídeos con perfil `-yt` (YouTube), además:**
   - `video.json` lleva `"profile": "principal-yt"` o `"capsula-yt"`, y también `"adversary"` (obligatorio en
     cuanto un segmento use `intercept`) y `"lesson"` (el id de módulo que enlaza la descripción de YouTube).
   - **Presupuesto opcional.** `node video/engine/scripts/voice-plan.mjs --video <slug>` calcula si el
     guion cabe en el crédito de ElevenLabs (con el 15 % de margen para repetir tomas). Elegir la voz
     por comparación de las mismas frases y registrar la seleccionada. Si se usa Chatterbox, `narration.json` debe fijar
     además `"lexicon": "lexicon.chatterbox.json"` (solo siglas: las reescrituras de `lexicon.json`, «jash»,
     «jóuld», son para edge-tts y con Chatterbox se leen peor). `build-timeline.mjs` usa ese mismo léxico —
     por eso se fija en `narration.json` en vez de cambiarlo por su cuenta — y `tts-chatterbox.mjs` avisa si
     no está puesto.
   - **Revisores** (paso 3): el de exactitud comprueba además que ninguna analogía ni chiste falsee el concepto,
     y en paralelo un **revisor de naturalidad** repasa el guion contra las reglas de «Narración hablada» (§1).
   - **Con grabación propia** (`"voice": "recording/<nombre>"`): `narration.json` lleva
     `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` (valores provisionales, §1) y
     `import-recording.mjs` los aplica al cortar los clips.
   - **Después de `render`** (paso 5): `node video/engine/scripts/youtube-meta.mjs --video <slug>` escribe
     `out/youtube.md` (título, descripción con capítulos, etiquetas y la lista de archivos a subir). Publicación:
     - Lidia inicia sesión en YouTube Studio en su Chrome;
     - Claude, con Claude in Chrome, sube el MP4, rellena los datos de `out/youtube.md`, sube los subtítulos y
       la miniatura, y **pide confirmación antes de pulsar «Publicar»**, vídeo a vídeo;
     - nunca se usa ni se pide la contraseña de Lidia.
   - **En la app** (paso 6): en vez de copiar el MP4, se añade o sustituye un bloque
     `{ t: 'video', title, youtube: '<id>', poster, transcript }`, con el póster y la transcripción en
     `public/videos/` y **sin copiar el MP4** (se queda en `video/<slug>/out/`, ignorado por git).
3. **Revisión de exactitud** por un subagente de solo lectura contra la lección y el objetivo oficial, *antes* de sintetizar o grabar la voz; en los vídeos `-yt`, a la vez que la **revisión de naturalidad** (§1).
4. `build-timeline --estimate`, escenas en Remotion (reutilizando `ui/*`) y `qa-frames`. Antes del render final se
   revisan a tamaño móvil (480 px) una escena densa, una pregunta completa y el cierre.
5. Audio con la voz fijada en P1, `render --draft` y después `render`, que comprueba duración, tamaño y sincronía A/V.
6. Copiar el MP4, el póster, el transcript y el VTT a `public/videos/<slug>*` y añadir o sustituir el bloque `t:'video'` en el punto de inserción indicado.
7. `npm test`, `npm run build` y vista previa en el navegador.

## 9. Qué hago al aprobar este plan

Solo esto:
1. Guardar este plan en `docs/superpowers/plans/2026-09-25-lesson-videos.md`, junto a los planes de dominio, **sin commit** salvo que se pida.
2. Parar.

La producción empieza tanda a tanda y con aprobación explícita, porque P0 (commit) y P1 (ElevenLabs) dependen de la usuaria y de otra sesión en curso.

## 10. Verificación

- **Del plan (ahora):** un script de solo lectura sobre este archivo comprueba:
  - todas las exam cards tienen ≤58 caracteres y los think prompts ≤48;
  - hay como máximo 1 exam card por escena y ninguna en la última;
  - la suma de segundos de cada vídeo cae en la ventana de su perfil;
  - ningún texto de narración o de exam card lleva flechas ni emoji.
  - la ventana de duración de cada perfil, los seis: `principal` 280–340 s, `capsula` 140–200 s, `principal-yt` 380–600 s,
    `capsula-yt` 190–260 s, `caso-yt` 240–330 s y `caso-principal-yt` 420–600 s (`scripts/lib/profiles.mjs`);
  - en los perfiles `caso-*`: ninguna pausa para pensar, las preguntas del perfil (3 en `caso-yt`, 4–5 en
    `caso-principal-yt`; ≤1 por escena y ninguna en la última) y los límites de `question` (escenario ≤160, pregunta
    ≤110, opciones ≤70, `why`/`trapWhy` ≤90, cuenta atrás 4–7 s).
- **De cada vídeo (al producirlo):**
  - `npm test`, con la suite generalizada de P3;
  - `node --test "video/<slug>/scripts/lib/*.test.mjs"` o los del motor compartido;
  - las comprobaciones de `render.mjs` (duración ±0,2 s, h264 1080p30, AAC, tamaño del perfil, sincronía A/V ±2 frames);
  - `npm run build`;
  - vista previa con `intelforge-dev`: reproducción, subtítulos en español, transcript desplegable, descarga y pantalla completa, en modo claro y oscuro y a ancho de móvil.

## Tanda 6 · vídeos de casos y examen (Security+)

Formato «caso y examen», perfiles `caso-yt` y `caso-principal-yt`, preguntas tipo examen y orden de las tandas 6 a 10: diseño
`docs/superpowers/specs/2026-10-16-secplus-casos-examen-design.md`. Abre la tanda el **piloto del formato** (diseño §6 y §9.1),
sp1m1, aunque no sea de D4: los cuatro vídeos de D4 (sp4m4, sp4m1, sp4m9, sp4m3) pueden tener ficha mientras tanto, pero ningún
guion se congela hasta que Lidia dé por bueno el piloto en privado.

### V28 · sp1m1 · Cápsula de casos · «Un control, dos etiquetas: categoría y tipo»

> **Aprobada por Lidia el 2026-10-16, tal como está** (tanda 6, piloto), con las opciones recomendadas; guion congelado el mismo
> día, después de las revisiones de exactitud y naturalidad. Lidia ve el piloto dos veces (la ficha y el guion congelado antes de
> grabar; el render con su voz, en privado, antes de publicar; diseño §9.1). La versión vigente de escenas y guion es
> `video/controles-halden/storyboard.json` + `narration.json` (las revisiones cambiaron la pregunta 3, sin «aun así», y la tarjeta
> de s07 y el título del capítulo 3, «el principal» en vez de «lo que toca»); qué se quedó fuera, en
> `video/controles-halden/out/script-notes.md`.
>
> **Orden del curso.** sp1m1 es la primera lección de Security+, así que V28 pasa a ser **el primer vídeo de Halden en el orden
> del curso**, por delante de V20 (sp1m3), que lo es hoy (`reg:37`). Presenta el puerto desde cero, con una frase, y no remite a
> ningún vídeo, al caso de septiembre ni a ningún adversario.
>
> **Depende del PR de motor** (diseño §5 y §9.2): el perfil `caso-yt`, las preguntas en `narration.json` (`examQuestions`), el
> componente de pregunta y las opciones en el VTT. Nada de eso existe todavía; las cifras de esta ficha son las del diseño §4.2.
>
> Rutas relativas a la raíz del repo; `sp/` = `src/data/secplus/`, `reg` = `docs/superpowers/canon/glass-harbor.md`,
> `diseño` = el diseño de arriba.

- **Carpeta:** `controles-halden` · perfil `caso-yt` (240–330 s renderizados; objetivo ~5:00, sin rellenar) · objetivo **1.1**
  (cabecera de la lección, `sp/sp1-part1.ts:3-4`, y objetivos `:11-17`) · **sin adversario ni mensajes interceptados**
  (decisión 1) · voz `recording/lidia` con `"recording": { "tempo": 1.08, "maxPauseMs": 250 }` · música de biblioteca, a elegir al
  montar (otra que la de V25 y V26) · `"examTiming": "sentence-end"` · **sin think prompts**: las tres preguntas tipo examen
  ocupan su sitio (diseño §4.2), cada una con 5 s de cuenta atrás.
- **`video.json`:** `"profile": "caso-yt"`, `"track": "secplus"`, `"lesson": "sp1m1"`, sin `"adversary"`; `"tags"`: security
  controls, control categories, control types, technical, managerial, operational, physical, preventive, deterrent, detective,
  corrective, compensating, directive, controles de seguridad, Security+, SY0-701. Título de YouTube: «Categorías y tipos de
  controles de seguridad | CompTIA Security+ en español» (75). Título del bloque de la lección y de la tarjeta final: «Un
  control, dos etiquetas: categoría y tipo» (43). Composición `ControlesHalden`, póster `ControlesHaldenPoster`. **El título no
  dice «aplica»**: V20, dos lecciones después, se llama «quién decide, quién comunica y quién aplica» (`reg:37`) y habla de otra
  cosa (los planos de Zero Trust); con «aplica» en los dos, se leerían como el mismo tema.
- **Efectos (`sfx`):** los automáticos del motor y, en cada pregunta, `ok-N` («check», sale la correcta) y `trap-N` («block», se
  marca la trampa), N = 1, 2, 3; los dos sonidos existen en `video/engine/sfx/sfx.json`. Si el componente de pregunta del PR de
  motor trae sus propios sonidos, estos seis cues se quitan.
- **Léxico nuevo:** los diez términos del objetivo, que Lidia dice en inglés y que `verify-voice` tiene que reconocer: technical,
  managerial, operational, physical, preventive, deterrent, detective, corrective, compensating y directive (los cuatro últimos
  solo salen como opciones o de pasada). La pronunciación la fija la primera toma de Lidia; el léxico (`video/controles-halden/lexicon.json`,
  como el de V25) la recoge después. «SY0-701» y «1.1» solo van en pantalla.
- **Lo que se lee no se deletrea:** no hay equipos, IP, dominios ni cuentas. La voz lee el escenario y la pregunta, **no las
  cuatro opciones** (diseño §4.3): van en pantalla y en el VTT. Ninguna excepción.
- **Duración:** suma de `s` **258 s** (8 escenas, tres de ellas de pregunta). No hay precedente de `caso-yt`; con la razón
  render/suma de `capsula-yt` (1,12–1,19 en V12, V18, V20 y V25) da **unos 290–305 s (~5:00)**, en mitad de 240–330; los
  extremos conocidos (0,89 y 1,22) dan 230–315 s, y el bajo queda 10 s por debajo del mínimo. Esa razón **no está comprobada**
  para este perfil (cada pregunta lleva 5 s de silencio y opciones que no se leen), así que el primer borrador se mide por los dos
  lados con `build-timeline --estimate`. Si pasa de 325 s, se recorta en este orden: primero, en s04, la frase de la cerradura
  que vuelve (queda solo en pantalla); después, en s06, la receta (queda la aplicación sola). Si se acerca a 240 s, se alarga
  s04 con la regla de los verbos de la nota de examen (`sp/sp1-part1.ts:123`: «discourage», «identify», «stop») o s02 con la
  pregunta que se hace el examen en cada categoría. No se rellena.
- **`wordBudget`** (`s` × 2,7): s01 54 · s02 108 · s03 92 · s04 103 · s05 92 · s06 97 · s07 97 · s08 54 (697). **Propuesta para
  el PR de motor** (el validador tiene que elegir una regla): en una escena de pregunta, lo hablado se cuenta sobre `s − 8`
  (5 s de cuenta atrás y unos 3 s para leer las opciones, que la voz no dice), o sea 70, 70 y 76 palabras en s03, s05 y s07. El
  escenario y la pregunta de las tres ocupan 48, 38 y 42 palabras (contadas con Node): la resolución tiene que caber en unas
  20–30. El script de verificación del plan (§10) no conoce `caso-yt`; habrá que añadírselo o no pasarle esta ficha.
- **Inserción:** en `sp/sp1-part1.ts`, lección sp1m1, **después del callout «Deterrent no es preventive» (`:176-181`)** y antes
  del párrafo que salta a sp1m2 (`:182-185`), como bloque
  `{ t: 'video', title: 'Un control, dos etiquetas: categoría y tipo', youtube: '<id>', poster: 'videos/controles-halden-poster.png', transcript: 'videos/controles-halden-transcript.txt' }`,
  precedido de una línea: «Antes de pasar a la siguiente lección, míralo en el puerto y ponte a prueba con tres preguntas como
  las del examen». Así **todo lo que enseña el vídeo va antes en la lección**: las cuatro categorías (`:23-49`) y el truco de
  managerial frente a operational (`:50-55`), los seis tipos (`:66-77`) y la matriz (`:78-118`), la nota de examen (`:119-124`),
  compensating (`:140-150`), el callout de deterrent y preventive (`:176-181`) y los cuatro checks (`:56-65`, `:125-139`,
  `:151-160`, `:161-175`). El quiz de la lección (`:187-262`) queda después, y es la tarea del cierre. Es la pauta del repo
  (último check, vídeo, párrafo); aquí el último check (`:161-175`) va seguido de un callout que el vídeo usa, y el vídeo se pone
  detrás del callout. **Numeración:** 11 líneas (la línea de enlace, 4, y el bloque, 7); las citas de esta ficha son del archivo
  sin el vídeo. Al publicarlo, la suite `lesson videos` de `src/data/content.test.ts` lleva su línea `toBe('sp1m1')`.
- **Enfoque («tres casos cortos y tres preguntas»):** en vez de un caso largo, tres cosas pequeñas del día a día del puerto (diseño
  §4.1, lecciones que son listas), cada una seguida de una pregunta tipo examen que la pone a prueba **con otro escenario**, para
  que no se conteste de memoria (como la pregunta de V25 con «otro riesgo · ejemplo»). Cada control que sale lleva **una ficha con
  dos casillas**, «¿quién lo hace funcionar?» y «¿qué hace aquí?», que es el hilo del vídeo: primero se rellena la de arriba
  (categoría), luego la de abajo (tipo), y al final se aprende cuándo la de abajo dice compensating. Sin incidente, sin
  adversario y sin fechas: «caso de ejemplo · sin fecha» en los casos y «pregunta tipo examen · ejemplo» en las preguntas.
- **Qué añade** a la lección y al laboratorio. spl1a, «Control Matrix» (`sp/labs.ts:16-32`, ítems `:70-131`), ya entrena la
  categoría con doce controles del puerto, y sigue siendo el ejercicio de esa casilla. El vídeo aporta lo que ni el laboratorio
  ni las tablas tienen: **las dos casillas sobre el mismo control** (la lección las da en dos tablas y una matriz, `:24-49` y
  `:78-118`); **la raya entre deterrent, preventive y detective decidida por el escenario**, con una misma cámara que hace dos
  cosas; **compensating con su caso positivo y su límite** (la lección solo trae positivos, `:140-160`, y q1); y **tres preguntas
  con la forma del examen**, una trampa marcada y el primer «MEJOR» explicado, que el laboratorio (de clasificar) no pone.

**Conceptos (3) y su imagen:**

| # | Concepto | Imagen que se mantiene | Tarjetas |
|---|---|---|---|
| 1 | **La categoría dice quién o qué hace funcionar el control.** Decidirlo, planificarlo o aprobarlo es **managerial**; hacerlo cada día una persona es **operational**; si lo hace un sistema solo, **technical**; si es algo que se toca, **physical** (`sp/sp1-part1.ts:21`, tabla `:24-49`, truco `:50-55`, q2 `:198-207`, q6 `:238-247`, q7 `:248-262`) | La puerta del cuarto de comunicaciones con sus cuatro respuestas, cada una con la casilla de arriba rellena | «Categoría: quién o qué lo hace funcionar» (s02) · «Decidir es managerial; hacerlo, operational» (s03) |
| 2 | **El tipo dice qué hace el control en ese escenario, y cada control lleva las dos etiquetas a la vez.** Una misma cámara puede disuadir y descubrir; manda lo que hace en el caso. **Deterrent** solo funciona si la persona decide parar; **preventive** funciona aunque lo intente; **detective** descubre durante o después (`:21`, lista `:66-77`, nota `:119-124`, callout `:176-181`, q3 `:208-217`, q4 `:218-227`) | La cámara del depósito, de noche (quien se acerca la ve y se da la vuelta) y a la mañana siguiente (la grabación cuenta qué pasó) | «Tipo: lo que hace el control en ese escenario» (s04) · «Deterrent solo disuade: ni impide ni descubre» (s05) |
| 3 | **Compensating es el control que va en lugar del que toca, cuando ese no se puede poner**, y cubre el mismo riesgo (`:140-144`, ejemplos `:145-150`, q1 `:188-197`). Lo que decide es el porqué, no la forma: la misma medida, sola, sería preventive. Y al revés: si el control principal está y funciona, lo que se añade **no** es compensating, aunque en español «compensar» suene a «poner algo más» | La receta sin huevo: algo tiene que ligar la masa y usas otra cosa que haga ese trabajo. Si tienes huevo y además le echas otra cosa, no sustituyes nada | «Compensating: solo si el que toca no se puede» (s07) |

**Escenas:** ocho, en tres capítulos (Quién lo hace funcionar · Qué hace · Cuando lo que toca no se puede).

| Escena | Cap. | s | Qué se ve | Qué se aprende · cues |
|---|---|---|---|---|
| s01-hook «Una cerradura, dos preguntas» | I Quién lo hace funcionar | 20 | Sello «Autoridad Portuaria de Halden · caso de ejemplo · datos ficticios», sin fecha. Una cerradura de puerta en primer plano con una ficha colgada de dos casillas vacías: «¿quién lo hace funcionar?» y «¿qué hace aquí?». La primera frase presenta el puerto y el problema (el examen te pregunta por un mismo control de dos maneras, y mezclarlas cuesta puntos); al acabarla, título «Un control, dos etiquetas» (hacia los 8 s, siempre antes de los 12) y la promesa en tres chips: «quién lo hace funcionar · qué hace · cuándo compensa». Plaquita «SY0-701 · 1.1» | La promesa en los primeros 10 s · `lock, tag, title, promise` |
| s02-cuarto «La puerta del cuarto de comunicaciones» | I | 40 | La planta del edificio de oficinas, en esquema y sin nombres de equipo. «Una mañana · sin fecha»: la puerta del cuarto de comunicaciones está abierta y nadie sabe quién la dejó así (no falta nada y no se dice que entrara nadie). Cuatro respuestas del puerto entran una a una, cada una con su ficha y solo la casilla de arriba rellena: «la dirección decide quién puede entrar» → Managerial; «el técnico de guardia acompaña a quien entre sin permiso propio» → Operational; «la puerta se cierra sola y lleva cerradura» → Physical; «los equipos de dentro solo aceptan cambios con una cuenta de Sistemas» → Technical. Al final, las cuatro fichas juntas con la regla en llano: «decidir · hacer · un sistema solo · algo que se toca» | La categoría dice quién o qué hace funcionar el control; decidir es managerial y hacerlo, operational · `open, decide, do, touch, system, four` · **tarjeta 1** |
| s03-p1 «Al cerrar la oficina» | I | 34 | **Componente de pregunta** (diseño §5): rótulo «pregunta tipo examen · ejemplo», plaquita «SY0-701 · 1.1», el escenario y la pregunta 1 y las cuatro opciones; anillo de 5 s con «pausa si quieres»; revelación: la correcta en verde con su porqué, la trampa marcada «trampa» con su frase, las otras dos atenuadas. La tarjeta de examen entra después de la revelación, nunca durante la cuenta atrás ni mientras se leen las opciones | Practicar «decidir» frente a «hacer» · `q1, options, pause, ok-1, trap-1` · **pregunta 1** · **tarjeta 2** |
| s04-camara «La cámara del depósito» | II Qué hace | 38 | Vuelve la cerradura de s01 y su ficha se completa: «Physical» arriba, «Preventive» abajo; dos etiquetas a la vez. Después, el depósito de contenedores vacíos con una cámara bien visible en la entrada (sin grabador ni nombre de equipo). Dos viñetas de la misma cámara: «de noche · quien se acerca la ve y se da la vuelta» → Deterrent; «a la mañana siguiente · la grabación cuenta qué pasó» → Detective. La regla: el tipo es lo que hace el control en ese escenario. Y la raya entre disuadir e impedir: la cámara depende de que la persona decida parar; la cerradura funciona aunque lo intente | El tipo depende de lo que hace en el escenario; categoría y tipo van a la vez; deterrent frente a preventive y detective · `both, depot, night, morning, scenario, line` · **tarjeta 3** |
| s05-p2 «Otra entrada del depósito» | II | 34 | Componente de pregunta, pregunta 2. Es el **primer calificador**: «MEJOR» resaltado en la pregunta y, debajo, la línea «MEJOR: la que encaja con este caso, aunque otra suene bien»; la voz lo explica en una frase antes de la cuenta atrás. Tarjeta después de la revelación | Deterrent frente a detective cuando el escenario decide; qué cambia «MEJOR» · `q2, best, options, pause, ok-2, trap-2` · **pregunta 2** · **tarjeta 4** |
| s06-sustituto «Una aplicación sin segundo factor» | III Cuando lo que toca no se puede | 36 | La pantalla de entrada de «una aplicación antigua de RR. HH. · expedientes de la plantilla», sin nombre de producto. La casilla «segundo factor» tachada, con «la aplicación no lo admite · se cambiará por otra» (sin fecha). La medida: «solo se entra desde tres ordenadores de RR. HH.; desde cualquier otro, no». Una contraseña robada, probada desde otro ordenador: la entrada se corta, así que cubre el mismo riesgo que cubriría el segundo factor. La ficha: «Technical» arriba, «Compensating» abajo, y a su lado, a media luz, «sola sería Preventive». La receta sin huevo, en miniatura | Compensating: lo que toca no se puede poner y otra medida cubre el mismo riesgo; manda el porqué, no la forma · `mfa, cannot, instead, stolen, same-risk, recipe` · sin tarjeta (la del concepto 3 llega en s07, con su límite) |
| s07-p3 «El archivo de planos» | III | 36 | Componente de pregunta, pregunta 3. En la resolución vuelve la receta en una línea («tienes huevo y además echas otra cosa: no sustituyes nada»). Tarjeta después de la revelación | El límite de compensating: si no falta nada, no se compensa nada · `q3, options, pause, ok-3, trap-3` · **pregunta 3** · **tarjeta 5** |
| s08-cierre «Para el examen» | III | 20 | Tres reglas, cada una con su icono (la ficha de dos casillas · la cámara de noche y de día · la receta sin huevo), y la frase para el examen: «Antes de contestar, pregúntate quién lo hace funcionar y qué hace en ese caso». Tarjeta final Alertópolis con **una sola tarea**: «Tu turno: las preguntas de la lección» (el quiz de sp1m1, siete preguntas, diseño §4.1). Sin tarjeta de examen | Reflejos · `recap, rule-1, rule-2, rule-3, phrase, next, endcard` |

**Las tres preguntas tipo examen** (no van al quiz de la app, diseño §4.3; en pantalla, en el VTT y en `narration.json`, junto a
su escena). Escenario y pregunta los lee la voz; las opciones solo se ven. Ninguna opción pasa de una palabra.

**Pregunta 1 · s03 · managerial frente a operational** (la confusión del truco de la lección, `sp/sp1-part1.ts:50-55`)

> La dirección del puerto aprueba una norma de mesa limpia. Cada tarde, al cerrar, alguien de la oficina repasa las mesas, guarda
> los papeles que se han quedado a la vista y lo anota en una hoja.
>
> ¿A qué categoría de control pertenece el repaso de cada tarde?
>
> A) *Technical* · B) *Managerial* · C) *Operational* · D) *Physical*

- **Correcta, C (*Operational*):** es una persona que cumple un procedimiento en el día a día.
- **Trampa, B (*Managerial*):** tienta porque la norma la aprobó la dirección y el repaso existe por ella. Falla porque la pregunta
  es por el repaso, no por la norma: aprobar la norma es managerial; hacerla cumplir cada tarde, operational.
- **Las otras dos:** *Technical* (ningún sistema lo hace solo) y *Physical* (no hay barrera ni dispositivo: los papeles son lo que
  se protege, no el control). Se apagan sin comentario.
- **Banco más cercano y por qué no es copia:** q2 (`:198-207`, la política de formación es managerial, con la trampa operational),
  q7 (`:248-262`, las rondas del vigilante son operational), el check del guardia (`:57-65`) y `pl-sp1q2`
  (`sp/placement-sp1.ts:35-44`, el esquema de clasificación es managerial). Ninguno trae la mesa limpia ni un escenario con los
  dos lados (la norma y quien la cumple) en el que se pregunte por el que hace. Sin vigilante, ronda ni formación. Tampoco es un
  ítem de spl1a (`sp/labs.ts:70-131`), que ya tiene las copias de cada mañana, la escolta de visitas y las rondas.

**Pregunta 2 · s05 · deterrent frente a detective** (el reflejo «cámara = detective»; primer «MEJOR»)

> En una entrada del depósito de contenedores vacíos, seguridad cuelga una carcasa de cámara bien a la vista. Por dentro está
> vacía: no graba ni manda imagen a ningún sitio.
>
> ¿Qué tipo de control describe MEJOR la carcasa?
>
> A) *Preventive* · B) *Detective* · C) *Corrective* · D) *Deterrent*

- **Correcta, D (*Deterrent*):** lo único que puede hacer es que quien la vea se lo piense.
- **Trampa, B (*Detective*):** tienta porque «cámara» suena a detective, y la de s04 lo era a la mañana siguiente. Falla porque esta
  no graba: no puede descubrir nada, ni durante ni después.
- **Las otras dos:** *Preventive* (no impide entrar a quien decida seguir) y *Corrective* (no arregla nada).
- **Una sola respuesta:** la cámara de verdad es a la vez deterrent y detective (nota de examen, `:123`), y eso es lo que CompTIA
  deja abierto (diseño §9.3); aquí el escenario lo cierra, porque la carcasa no graba.
- **Se entiende sola** y pasa en el mismo depósito que s04 a propósito (la cámara de verdad y la que no lo es, lado a lado). La
  carcasa es un ejemplo de pregunta, no canon: el depósito sí lo fija s04, la carcasa no.
- **Banco más cercano y por qué no es copia:** q4 (`:218-227`, un cartel de «vigilancia 24 horas» es deterrent, con la trampa
  detective) y q3 (`:208-217`, el CCTV revisado tras un robo es detective). q4 no tiene cámara, solo un cartel que la anuncia; q3
  tiene una cámara de verdad que descubre. La pregunta 2 ataca el reflejo que deja q3: algo que parece una cámara y no lo es.

**Pregunta 3 · s07 · compensating frente a un control que se suma** (compensating como trampa)

> La sala del archivo de planos ya tiene lector de tarjetas en la puerta, y funciona bien. Aun así, la responsable del archivo
> guarda los planos más delicados en armarios con llave.
>
> ¿Qué tipo de control describe MEJOR los armarios con llave?
>
> A) *Directive* · B) *Preventive* · C) *Detective* · D) *Compensating*

- **Correcta, B (*Preventive*):** impiden abrirlos a quien no tiene la llave, y no sustituyen a nada.
- **Trampa, D (*Compensating*):** tienta porque es un control de más y porque «compensar» suena a «añadir». Falla porque no falta
  nada: el lector está y funciona. Compensating solo es el que va en lugar del que toca cuando ese no se puede poner; esto es una
  capa más.
- **Las otras dos:** *Directive* (no le dice a nadie cómo comportarse) y *Detective* (no descubre nada).
- **Banco más cercano y por qué no es copia:** q1 (`:188-197`) y el check de las imágenes médicas (`:151-160`) son los dos el caso
  positivo y con la misma forma (sistema antiguo sin parches, aislar y vigilar, la respuesta es compensating). La pregunta 3 es el
  caso negativo: el control principal está en su sitio, no hay sistema, parche ni aislamiento, y compensating es la trampa.
  `pl-sp1q1` (`sp/placement-sp1.ts:25-34`) lleva compensating como opción, pero su confusión es otra (las vacaciones obligatorias
  son detective).

**Comprobado contra «el banco»** (diseño §9.4): las siete preguntas del quiz, `sp1m1q1`–`sp1m1q7` (`sp/sp1-part1.ts:188-262`);
los cuatro checks en línea (`:57-65` guardia y carnés, `:125-139` bolardos, `:151-160` imágenes médicas, `:161-175` banner de
login); y las dos preguntas de 1.1 de la colocación, `pl-sp1q1` y `pl-sp1q2` (`sp/placement-sp1.ts:25-44`; el resto del bloque es
de 1.2–1.4). Ninguna de las tres copia ni parafrasea a ninguna. Fuera del banco, pero mirado igual: spl1a, «Control Matrix»
(`sp/labs.ts:16-32`, ítems `:70-131`), y los ejemplos de compensación de la lección (`:145-150`); ninguna pregunta usa sus
escenarios. Ninguna es una flashcard con opciones.

- **Tarjetas de examen** (objetivo 1.1), una por escena como mucho, ninguna en s01, s06 ni s08, y las de pregunta siempre
  después de la revelación:
  - «Categoría: quién o qué lo hace funcionar» (s02) (40)
  - «Decidir es managerial; hacerlo, operational» (s03) (43)
  - «Tipo: lo que hace el control en ese escenario» (s04) (45)
  - «Deterrent solo disuade: ni impide ni descubre» (s05) (45)
  - «Compensating: solo si el que toca no se puede» (s07) (45)
- **Mensajes interceptados:** ninguno (decisión 1).
- **Cierre:** tres reglas, la frase para el examen y una sola tarea.
  1. La categoría es quién o qué lo hace funcionar: decidir es managerial y hacerlo, operational.
  2. El tipo es lo que hace en ese caso, y cada control lleva las dos etiquetas.
  3. Compensating es el que va en lugar del que no se puede poner; si no falta nada, no compensa nada.

  Frase: «Antes de contestar, pregúntate quién lo hace funcionar y qué hace en ese caso». **Tarea:** las siete preguntas de la
  lección (diseño §4.1). spl1a no se nombra (una sola tarea, plan §1, «Claridad y ritmo», 6).
- **Se queda fuera** (sigue en la lección, que quien ve el vídeo acaba de leer):
  - **Corrective y directive** como conceptos: salen como opciones, una vez cada uno, y la norma de s02 no se clasifica por tipo.
    Están en la lista (`:66-77`), la matriz (`:78-118`) y q5 (`:228-237`).
  - **La matriz entera** de categoría por tipo (`:78-118`): el vídeo rellena cinco fichas, no la tabla.
  - **El banner con dos tipos** (check `:161-175`): un control que es dos tipos a la vez solo sale con la cámara de s04.
  - **La lista de verbos** de la nota de examen (`:123`): solo si el primer borrador queda corto (ver «Duración»).
  - **Los ejemplos de compensación de la lección** (`:145-150`) y el sistema sin parches de q1 y del check: el vídeo usa otro caso
    para no repetirlos y porque V18 ya enseña ese («lo compensas con alertas reforzadas», `reg:85`).
  - **El puente a sp1m2** (CIA, AAA, gap analysis, `:182-185`).

**Canon que usa:**
- **La Autoridad Portuaria de Halden** (`reg:1`), presentada desde cero en s01.
- **El edificio de oficinas** (`reg:1039`, nombre libre de V16). El cuarto de comunicaciones es nuevo y **no** es la sala de
  servidores de V16 (s08, la puerta fail-secure): otro cuarto, sin modo de fallo ni corte de luz.
- **RR. HH. y la plantilla.** Las lecciones dicen que la nómina la calcula un SaaS (`sp/sp5-part3.ts:22`, `:147`;
  `sp/sp5-part1.ts:312`): la aplicación de s06 es de **expedientes**, no de nóminas, y no es un SaaS ni un proveedor.
- **El segundo factor.** El proveedor de identidad solo pide contraseña hasta el 30-11 (`reg:122-123`, `:198`): V28 no dice si el
  puerto tiene segundo factor en otro sitio ni pone fecha; solo que esa aplicación no lo admite.
- **Las cámaras.** `cam-nvr-02` es el grabador de las cámaras del recinto, con su excepción de V18 (`reg:85`, `:204`): la cámara
  del depósito no se dibuja conectada a ningún grabador ni tiene nombre, y la voz no dice dónde graba.
- **NULL CIPHER** es la adversaria de sp1 (`sp/sections.ts:43-50`, `reg:309`): no sale (decisión 1).

**Canon nuevo que fija V28** (todo «caso de ejemplo · sin fecha», sin personas con nombre):
- **Primer vídeo de Halden en el orden del curso** (sp1m1). La fila de V20 en `reg:37` deja de decir que es el primero.
- **El cuarto de comunicaciones del edificio de oficinas**, con su puerta que se cierra sola, y la mañana sin fecha en que apareció
  abierta. No falta nada, no se dice que entrara nadie y no es un incidente del caso de septiembre ni de ningún otro.
- **El depósito de contenedores vacíos**, con una cámara visible en una entrada. Lugar nuevo; no es el aparcamiento de visitantes
  (`reg:210`) ni el del USB de RED MARROW (`reg:369`).
- **La aplicación antigua de expedientes de RR. HH.**, sin segundo factor, a la que solo se entra desde tres ordenadores de
  RR. HH., hasta que se cambie (sin fecha). Sin nombre de producto ni de equipo.
- **Los escenarios de las tres preguntas** (la mesa limpia, la carcasa en una entrada del depósito, el archivo de planos con
  lector y armarios) van rotulados «pregunta tipo examen · ejemplo»: son ejemplos y no hechos del puerto, como «otro riesgo ·
  ejemplo · no es R-014» de V25 (`reg:1052`).

**No se toca:**
- **La red.** Ni VLAN, ni segmento, ni zona, ni cortafuegos con nombre: V16 fija el plano de antes (cuatro VLAN sin filtro entre
  ellas, `reg:117`, `:188-190`) y un plan de zonas que no funciona hasta el 1-12 (`reg:118`), y un vídeo sin fecha que «aísla en
  su VLAN» chocaría con uno de los dos. La medida de s06 se dice como V18: «solo desde tres ordenadores», sin decir cómo.
- **OT, grúas, esclusas y PLC** (sp3m3), **proveedores, contratistas y mantenimiento** (`reg:366-368`, `:652`) y **seguro**
  (V18, `reg:85`).
- **Las imágenes ocupadas** (`reg:1038-1056`): ni chaleco, foco, candado, carné, código de la escalera, móvil, funda, cuadrados,
  cafetería, casco de barco, almacén, garita ni valla. El lector de s07 es «de tarjetas», nunca «carné» ni «badge» (`reg:1048`).
- **La copia de cada mañana, la escolta y las rondas como pregunta** (son ítems de spl1a y del quiz); la escolta sí sale en s02,
  como ejemplo, no como pregunta.
- **«Suplente»**: es una persona y un hallazgo de V5b y V5 (`reg:90`, `:284`); por eso la imagen de compensating es la receta y
  no el jugador suplente.
- **«El técnico» de V26.** La cafetería de V26 tiene «el técnico» que «tarda lo que tarda» como imagen ocupada, rotulada «imagen ·
  no es del puerto» (`reg:1053`). «El técnico de guardia» de s02 es un puesto del puerto, sin nombre, y no esa imagen: no tarda ni
  arregla nada, solo acompaña a quien entra.
- Ninguna IP, dominio, cuenta, equipo ni persona con nombre en pantalla.

**Riesgos de solape** (para quien revise la tanda):
- **V20 (sp1m3).** Su «quién decide, quién comunica y quién aplica» habla de Zero Trust (la oficina decide y el mozo aplica,
  `reg:1041`); el «decidir frente a hacer» de V28 es de categorías. La voz de V28 dice «hacerlo», no «aplicarlo», y el título
  evita «aplica».
- **V18 (sp4m5).** Ya enseña a compensar un sistema sin parche con alertas reforzadas (`video/cvss-halden/narration.json:160`,
  `reg:85`). V28 llega antes en el curso y usa otro caso (una aplicación sin segundo factor); lo que V18 dice cabe en la
  definición de V28, así que no se pisan.
- **sp1m4 (seguridad física, tanda 10).** La carcasa de cámara y la cámara del depósito quedan ocupadas; el vídeo de sp1m4 no las
  repite para enseñar otra cosa.

**Decisiones** (con la alternativa descartada):
1. **Sin mensajes interceptados.** El caso no lo pide (diseño §4.2) y el piloto se juzga mejor limpio. Además, NULL CIPHER se
   presenta desde cero en V20 (sp1m3); meterla aquí, dos lecciones antes, abriría la misma costura de V18 y V21 con SILENT PAGER
   (`reg`, «Notas de V18»): dos presentaciones seguidas. Descartado **un mensaje de NULL CIPHER** (Helena con `cifrado`, «Lógico.»,
   en infinitivo; p. ej. sobre que una cámara siempre es detective): si Lidia lo quiere, iría en s04, `video.json` llevaría
   `"adversary": "NULL CIPHER"` y V20 tendría que dejar de presentarla desde cero.
2. **La pregunta 3 es el caso negativo de compensating.** El banco ya trae dos positivos con la misma forma (q1 y el check de las
   imágenes médicas); un tercero sería casi una paráfrasis. Y un positivo con una medida que, sola, es preventive deja dos
   respuestas que alguien puede defender (diseño §9.3); el negativo solo tiene una. El positivo se enseña en s06, sin pregunta.
   Descartados **el lector que no se puede instalar en un edificio protegido** (positivo, con la trampa preventive) y **la
   separación de funciones en una oficina pequeña** (positivo, y demasiado cerca de `pl-sp1q1`: finanzas, pagos y una revisión).
3. **La carcasa vacía para deterrent.** El escenario decide (no graba). Descartada **una cámara de verdad** «desde que está, hay
   menos intentos»: es deterrent y detective a la vez, lo que CompTIA deja abierto (diseño §9.3).
4. **La mesa limpia para managerial frente a operational.** No sale en la lección, el quiz, la colocación ni spl1a. Descartados
   **la charla de formación** (es la otra mitad de q2 y del truco de la lección), **comprobar las copias de cada mañana** y **la
   escolta** (ítems de spl1a), **las rondas** (q7) y **la revisión de cuentas nuevas** (rozaría la revisión trimestral de V6,
   `reg:94`).
5. **Tres casos cortos, no uno largo.** sp1m1 es una lista de cosas parecidas (diseño §4.1); un caso largo haría pasar las diez
   palabras por la misma escena. Cada pregunta usa otro escenario que su caso, para que no se conteste de memoria.
6. **El vídeo después del callout «Deterrent no es preventive»** (`:176-181`), no justo tras el último check (`:161-175`): el
   callout es contenido que el vídeo usa (s04), y así todo lo que enseña va antes.

**Preguntas para Lidia** (decide Lidia; la opción recomendada va primero):
1. **Las opciones en inglés y solas** («A) *Managerial*»), como en el examen. Alternativa: con una glosa pequeña en español debajo
   («decide la dirección»), que ayuda al principio pero no es como lo verás el día del examen.
2. **Sin mensajes interceptados.** Alternativa: uno de NULL CIPHER en s04 (decisión 1), con el coste para V20.
3. **La pregunta 3 como caso negativo** (compensating de trampa). Alternativa: un caso positivo (el lector que no se puede
   instalar), que es como lo pregunta casi siempre el banco.
4. **La receta sin huevo** como imagen de compensating. Alternativa: sin imagen cotidiana, solo la aplicación.
5. **Pronunciación** de los diez términos en inglés: la que salga en tu primera toma; el léxico la recoge.

**Comprobación de límites** (perfil `caso-yt` según diseño §4.2; recuento con Node, `[...texto].length` y palabras por espacios):
- Duración: suma 258 s; render esperado 290–305 s (razón de `capsula-yt`, sin comprobar en este perfil); extremos 230–315 s.
- 8 escenas en 3 capítulos. 3 conceptos (2–3), con 2, 2 y 1 tarjetas (como mucho dos por concepto).
- 3 preguntas tipo examen (exactamente 3), cada una con cuatro opciones de una palabra, una correcta, una trampa marcada y una
  explicación de cada; dos con «MEJOR» (s05 y s07), explicado la primera vez (s05). Correctas C, D y B; trampas B, B y D.
  Escenario y pregunta: 48, 38 y 42 palabras (256, 219 y 239 caracteres).
- 5 tarjetas de examen (3–5), como mucho una por escena, ninguna en la última ni durante una cuenta atrás; de 40 a 45 caracteres
  (máximo 48 que pide el encargo; 58 en el plan), sin `{}[]|<>`, flechas, marcas ni emoji.
- 0 think prompts (diseño §4.2) y 0 mensajes interceptados (0–1).
- Títulos: del bloque, 43 caracteres; de YouTube, 75. Ningún título de escena de pregunta da la respuesta («Al cerrar la oficina»,
  «Otra entrada del depósito», «El archivo de planos»).
- `wordBudget` por escena (`s` × 2,7): 54 · 108 · 92 · 103 · 92 · 97 · 97 · 54 (697); en las escenas de pregunta, propuesta de
  contar lo hablado sobre `s − 8`: 70 · 70 · 76.
- Título antes de los 12 s (s01). Cierre: una sola tarea y tres reglas.
- Sin identificadores en la voz ni en pantalla: no hay ninguno.

## Ampliaciones prácticas · AP01–AP07 (19-10-2026)

Los [siete guiones de las ampliaciones prácticas](2026-10-19-videos-ampliaciones/README.md)
cubren identidad y tokens, respuesta a infostealers, evaluación de feeds, pivotes,
escritura YARA, validación y entrega, y métricas de infostealers. Conservan el
patrón narrativo `principal-yt` con cinco capítulos, diez escenas, dos decisiones
y dos mensajes interceptados. Sus cinco tarjetas por vídeo llevan rótulo de
práctica complementaria y no emplean insignias de examen. AP es una numeración
independiente de las reservas V29–V38. Las fichas, hojas de grabación y fuentes de
producción están enlazadas en el índice de la tanda.
