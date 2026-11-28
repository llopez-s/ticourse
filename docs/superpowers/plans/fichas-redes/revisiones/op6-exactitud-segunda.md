# Revisión de exactitud, segunda pasada (bloque op6)

Alcance: solo lo que cambió al aplicar la primera revisión, `git diff 18264508 26211185 -- video/ docs/superpowers/plans/fichas-redes/R2*`.
Contrastado con `src/data/opo/op6-m*.ts`, el dosier `docs/superpowers/sources/2026-11-26-op6-fuentes.md` y
`docs/superpowers/canon/arcedo.md` §7b. Las citas `op6-mN.ts:línea` son de la rama revisada.

## categoria-arcedo

1. **BLOQUEA · s11-05 contesta la pregunta 5 justo antes de hacerla.** La voz dice «Y para algunos sectores hay
   paquetes de medidas que, desde el análisis de riesgos, sirven para una categoría concreta. Son los perfiles de
   cumplimiento», y el `goal` de s11 lo pone además en pantalla («perfiles de cumplimiento específicos · art. 30 ·
   partiendo del análisis de riesgos, medidas idóneas para una categoría concreta, en determinadas entidades o
   sectores»). Tres segundos después, s12-01 pregunta «¿Qué es un perfil de cumplimiento específico?», y la respuesta
   marcada («Un conjunto de medidas idóneas para una categoría concreta») es esa misma frase. La ficha R22 dice que
   s11-05 «presenta el concepto sin decir quién publica los perfiles», pero lo que presenta es justo la definición que
   se pregunta. La pregunta no prueba nada.
   Arreglo: **quitar s11-05** de `narration.json` y, en el `goal` de s11, quitar la frase «Abajo, aparte: «perfiles de
   cumplimiento específicos · art. 30 · …» (`profile`), sin decir aún quién los publica» y el cue `profile` de la lista
   de cues de la escena. s12-01 se queda como está («Por último, un nombre que se confunde…»): ahora sí presenta el
   término por primera vez. Ahorra unos 7 s. La definición llega en s12-02 y en la tarjeta de s12-03, después de la
   respuesta.
   Si se prefiere no dejar s11 sin la mención, la única variante aceptable es nombrar sin definir:
   «<warm> {profile}Y queda un nombre más de esta familia, que se confunde mucho. Ahora lo vemos.», y en pantalla solo
   «perfiles de cumplimiento específicos · art. 30», sin la glosa. (Pero entonces s12-01 repite «un nombre que se
   confunde»; mejor quitarla.)

   Lo demás de la pregunta 5, comprobado: una sola respuesta defendible (art. 30: medidas que, partiendo del análisis de
   riesgos, son idóneas para una categoría concreta, en determinadas entidades o sectores, `op6-m2.ts:197`; solo hay
   tres categorías; el perfil no sustituye la auditoría ni es la Declaración de Aplicabilidad de un sistema). No repite
   ningún check (ninguno trata el art. 30), ni la pregunta del quiz `op6-m2.ts:354` (pregunta quién valida y publica,
   no qué es), ni el distractor del check de `op6-m3.ts:129` (pregunta por compensatorias), ni `op6s1`/`op6s2` (no
   hablan de perfiles), ni ninguna pregunta de los demás `video/*-arcedo` (grep de «perfil» en narraciones y
   storyboards: solo sale aquí). s12-02 («Lo valida y lo publica el organismo que tienes en pantalla») y el rótulo de
   `rule-e` (CCN) coinciden con `op6-m2.ts:197` y `:363` (art. 30.3). `why` y `trapWhy`, correctos.

2. **BAJA · s13-03, «decide y firma el de la seguridad» sin complemento.** Puede oírse como que firma la categoría.
   Lo que firma es la Declaración de Aplicabilidad (art. 28.2, `op6-m2.ts:226`). Propuesta: «Y valoran los
   responsables, y el de la seguridad decide la categoría y firma la declaración.» (+3 palabras.)

Comprobado sin objeción: s02-05 (siete propiedades del art. 1 frente a cinco dimensiones, `op6-m2.ts:226`); s03-03 y
rótulo `mid` («a una persona: significativo, de difícil reparación», anexo I); s05-03 (máximo por dimensión entre
informaciones y servicios); s07-02/s08-03/s11-03 (la obra, coherente con el reparto de ens-arcedo s08: quien encarga =
responsables de información y servicio, dirección = seguridad, constructora = sistema); s07-04 sin tarjeta; pregunta 2,
opción B nueva («categoría BAJA y su integridad tiene nivel BÁSICO»: falsa, no compite con la C); s08-01 (escenario
reformulado, misma respuesta); s10-03 y s13-03 (reevaluación anual o ante modificaciones significativas, anexo I,
`op6-m2.ts:226`, `op6-m6.ts:164`); s13-04.

## gobierno-arcedo

1. **BAJA · s02-06, «la auditoría comprueba que todo está escrito en la política».** «Todo» generaliza: lo que el
   anexo III, 1.1, manda constatar es que la política define los roles, que hay procedimientos para resolver conflictos
   y que se ha designado a personas según la diferenciación de responsabilidades (`op6-m6.ts:125`). No es falso como
   resumen, pero es vago. Propuesta, que no adelanta la respuesta de la pregunta 1: «<firm> {audit}Y la auditoría
   comprueba que la política define esos papeles.» (El escenario de P1 parte de ahí: «Ya ha comprobado que la política
   define los roles», y pregunta qué más.)

Comprobado sin objeción: s02-02 (Gerencia = información; Secretaría General = sede y registro, §7b); quitar del guion
el «procedimiento por si dos responsables chocan» deja la **pregunta 1** sin respuesta previa, y su respuesta sigue
siendo la única del anexo III, 1.1 (`op6-m6.ts:125`); s02-03 sin tarjeta; s06-04 («en los sistemas que se auditan,
la auditoría comprueba que se revisa y aprueba cada año», anexo III 1.1.d, `op6-m6.ts:142`); s06-06 (INES, al menos
anual, lo envía la Unidad, `op6-m6.ts:158`); **pregunta 3** con la sede electrónica en MEDIA (canon §7b, `op6s1.ts:18`)
y la escalera informal/semiformal/formal de op.pl.1 en el rótulo; s08-02.

## ens-arcedo

Nada que objetar. Comprobado:
- Las paráfrasis que sustituyen números de artículo no cambian el sentido: s02-01 (156.2 solo en pantalla), s02-06 y
  s03-03 («la norma» por art. 2.3), s04-06 (quince requisitos «en una misma lista», art. 12.6 en pantalla), s07-02
  (art. 12.5: «entidad de su comarca o de su provincia»), s09-02 (art. 13.5: «cuando un servicio se saca fuera de
  casa»), s10-01 (13.3 en pantalla) — `op6-m1.ts:28`, `:103`, `:131`.
- s02-07 («el análisis de riesgos de esos datos»), s04-08 («según la categoría y los niveles»), s05-02 (la m es la
  decimotercera letra: 13 + 12 = 25, art. 25 incidentes), s05-03 (art. 33, fuera del bloque 13–27), s10-02 («ninguno
  puede mandar sobre el otro» = sin dependencia jerárquica, `op6-m1.ts:131`).
- **Pregunta 3**: `trapWhy` nuevo («org.1 se aplica también en BÁSICA») y s07-03 son correctos; rótulo de 12.5 más fiel
  al texto. **Pregunta 4**: «adjudica el nuevo contrato» no choca con la empresa de vigilancia de §7b; s09-03 («el
  responsable de la información fija lo que necesitan los datos», en la Gerencia) coincide con `op6-m1.ts:137` y la
  obra de s08-03. **Pregunta 5**: «responsable de sus sistemas» encaja mejor con el art. 13.3 que «administra»; una
  sola respuesta; s11-03 coherente.

## datos-arcedo

1. **MEDIA · pregunta 2, `trapWhy`: «La base en la ley quita la portabilidad, pero no la oposición».** «La base en la
   ley» abarca también la obligación legal (6.1.c), y frente a ella **no** cabe la oposición: el art. 21 solo la da
   frente a tratamientos basados en el 6.1 e) o f) (`op6-m5.ts:63`, `:69`). El propio vídeo llama «una ley le obliga»
   a la letra c (s02-04). En el escenario (misión de interés público) la respuesta es correcta, pero la explicación
   generaliza a algo falso. Propuesta: `"trapWhy": "La misión de interés público quita la portabilidad, pero no la oposición"`.
   (La voz de s05-03, «frente a la ley no cabe nada… oposición sí, portabilidad no», va pegada al escenario y a la
   tarjeta «Interés público: …»; se puede quedar.)

2. **BAJA · s11-03, «declarar la infracción, por escrito».** El art. 77.2 LOPDGDD habla de una **resolución**
   «declarando la infracción y estableciendo, en su caso, las medidas» (`op6-m5.ts:172`, `:262`). «Por escrito» no es
   falso, pero pierde el término que se pregunta en el examen. Propuesta: «Lo que hace es declarar la infracción, con
   una resolución, y si hace falta, fijar las medidas que hay que tomar.»

Comprobado sin objeción: s02-06 fusionado (interés legítimo negado a autoridades públicas en sus funciones, art. 6.1
último párrafo) y el art. 8 LOPDGDD solo en pantalla; s03-03 y su `trapWhy` (el registro es cauce válido, pero hace la
baja más difícil); s06-04 («si el encargado es otro organismo público, también vale una norma», art. 33.5 LOPDGDD,
`op6-m5.ts:89`); s06-05 (disposición adicional primera); s08-03 y s08-04 (art. 33 RGPD: salvo improbable riesgo, sin
dilación indebida y, si es posible, 72 h); s09-06; s10-03; s11-02; s12-03; s13-05.

## conformidad-arcedo

Nada que objetar. Comprobado: s01-01 y s03-03 («distintivo que firma el propio Consorcio»: el de declaración va
«firmado o sellado por la entidad responsable del sistema», el de certificación lo firma la entidad certificadora,
`op6-m4.ts:38`, `:45`; nóminas, MEDIA, no puede declarar); s04-05 (prórroga de tres meses por fuerza mayor); s06-02 y
s06-03 (CCN, obligatorio para ALTO, MUY ALTO y CRÍTICO «en el momento en que se produzcan», `op6-m4.ts:163`; «sin
esperar a tenerlo todo claro» es glosa sin cita literal, pero no contradice la ITS); s06-07 con la tarjeta movida a
`any` (AEPD «sea cual sea el nivel en el ENS», 72 h si es posible, `op6-m4.ts:169`); la vía INCIBE-CERT queda solo en
pantalla y sigue siendo correcta (art. 33.7); pregunta 3, `trapWhy` y s07-03 (INES recoge el informe anual; LUCIA,
los incidentes).

## firma-arcedo

Nada que objetar. Comprobado: s02-01; pregunta 2, opción C y s05-02 (art. 25.1 eIDAS: no se niegan efectos ni
admisibilidad como prueba); s06-02 («sistemas en los que te registras antes» = registro previo como usuario);
s06-05 («se comunica antes al Estado, al organismo que tienes en pantalla»: SGAD; y «si el Estado no acude a la vía
judicial» del rótulo coincide con `op6-m7.ts:130`); pregunta 3, `why` («Ley 39/2015, art. 9.2 (y 10.2): siempre debe
poder usarse un certificado cualificado»: el art. 9.2 garantiza las letras a) y b), firma o sello, dosier `:714`);
s07-03.

## medidas-arcedo

Nada que objetar. Comprobado: s02-06 («casi siempre» sigue el grupo: org.1–4 no lo llevan; 4 + 33 + 36 = 73);
s03-03; s04-03 sin «erre uno» (el rótulo lo mantiene); s04-05 (la mochila conserva las dos vías: categoría y una
dimensión); s05-03 (nóminas con D en BAJO, canon §7b; inundaciones van por D); s06-02 (compensatoria: «una medida de
la tabla se cambia por otra que proteja igual o mejor», art. 28.3).

## Lo que está bien y no hay que tocar

- Ninguna paráfrasis que sustituye un número de artículo en voz (ens, categoria, firma) cambia el sentido; los números
  siguen en pantalla.
- Ningún arreglo deja frases incoherentes con las de alrededor, salvo s11-05 → s12-01 de categoria (hallazgo 1).
- Preguntas tocadas fuera de categoria P5 (gobierno P1 y P3, ens P3–P5, datos P2): una sola respuesta defendible
  cada una, sin respuesta previa en la voz y sin repetir checks, quiz ni supuestos.
- El reparto de la obra (ens s08 y categoria s07) es el mismo en los dos vídeos y coincide con §7b.
