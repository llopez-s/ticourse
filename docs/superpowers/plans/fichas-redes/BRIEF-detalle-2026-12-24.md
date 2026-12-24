# Encargo: guiones más detallados y con casos reales (2026-12-24)

Lidia pide «explicaciones más detalladas y ejemplos más realistas y aplicables al contexto real». Ha aprobado el estilo
de tres muestras. **Léelas primero, enteras:** `hojas/muestras-2026-12-24.md` (voz y preguntas) y
`video/directivas-arcedo/storyboard.json` (cómo se escriben los `goal`). Los guiones largos se parten en dos vídeos; los
cortos crecen. No se tocan `examen-indice` ni `quien-puede`.

## Medidas

- Perfil `caso-principal-yt`: 420–600 s, 4 preguntas (5 como mucho), 5–8 tarjetas, como mucho 5 capítulos. Apunta a
  7:30–9:15, unas 1.050–1.230 palabras. Cada mitad llega por contenido propio, nunca con relleno. La primera conserva
  la carpeta de hoy; la segunda estrena un nombre descriptivo acabado en `-arcedo`.
- `scenario` ≤160 caracteres, `q` ≤110, 4 opciones ≤70, `why` y `trapWhy` ≤90. Una pregunta por escena como mucho;
  ninguna en la última. Una tarjeta por escena como mucho.
- 3–6 efectos de historia (ding, lock, ping2, whoosh, alarm, error, glitch, mail, typing), además de los de las preguntas.

## Qué hace buena una explicación

1. **Un hilo real de principio a fin:** un aviso, una avería, un encargo o una llamada que se resuelve. Lo que se
   enseña sale porque hace falta para resolverlo, y el cierre vuelve al caso.
2. **Explica el porqué y el paso siguiente:** qué se nota, qué se mira primero, qué se hace y qué error comete la gente.
3. **Cada término se presenta antes de usarlo.** Primero la idea, luego el nombre. Quien escucha no conoce el tema.
4. **De 4 a 6 conceptos por vídeo.** Más detalle no es más lista: si una escena enumera cuatro piezas, sobra algo.
5. **El ejemplo no va al revés de la vida real** ni es decorativo. Si basta un caso de trabajo, no metas una metáfora. Una
   imagen cotidiana por concepto difícil, la misma siempre que vuelva, y que no use la palabra que explica.
6. **Las preguntas son situaciones** que se responden razonando. La trampa es el error que alguien cometería de verdad.

## Cómo suena

- Español de España hablado, natural y variado. Frases de 20 palabras o menos. Sin «:» ni «;» en la voz. Sin
  anglicismos evitables. Una emoción por segmento, `<curious>` `<confident>` `<clear>` `<steady>` `<engaging>`
  `<thoughtful>` `<warm>` `<intrigued>` `<firm>` `<calm>` `<cheerful>` `<serious>`, nunca la misma dos veces seguidas.
- Sujetos claros («Mira si llega», ¿quién?). La misma palabra no cambia de sentido («puesto», «cuenta», «sitio», «dominio»).
- Direcciones, nombres de equipos y grupos, siglas raras y fabricantes, solo en pantalla.
- Si la voz corrige una opción falsa, primero dice cuál es. La respuesta se da con el dato, no con la metáfora.
- Título antes del segundo 12 (primer segmento de unas 23 palabras) y promesa en tres chips que la voz también dice.
- Evita aperturas sin verbo («Primer día en…»), remates sentenciosos en cada escena, «ojo», «no pinta nada», «Quédate
  con», «Pongamos que», «Prueba tú», «te toca a ti», «Cuando te llegue X, piensa Y». Compara tus entradas, aperturas y
  cierres con `video/*-arcedo/narration.json`.

## Exactitud

- Los datos salen de la lección, sus dosieres (`docs/superpowers/sources/`) y `docs/superpowers/canon/arcedo.md`. Nunca
  de memoria. Lo que sea deducción se apunta en la ficha. Si la lección parece equivocada, no la toques: apúntalo.
- Del Consorcio, solo hechos del registro; lo demás va rotulado «ejemplo» o «supuesto» en pantalla y en el `tag`.
- Una sola respuesta defendible. Voz, pregunta en pantalla, tarjeta y rótulos dicen lo mismo, con las mismas condiciones.
- Ninguna pregunta se contesta con el mismo razonamiento que un `check`, el `quiz`, el banco (`src/data/opo/bank/`), los
  supuestos, los labs, las tarjetas de estudio o las preguntas de otro vídeo. Las del guion actual se conservan solo si lo cumplen.
- Las cuentas se comprueban con un script. Pronunciaciones: solo las que ya estén en algún `video/*/lexicon.json`; si
  falta una, se deja como pregunta abierta en la ficha.
- El `goal` describe lo que se ve, marca a marca, y cita entre acentos graves todas las marcas de la escena y ninguna más.
  Los rótulos ajenos al Consorcio dicen «imagen · no es el Consorcio».
- `tags[1]` es el título del vídeo en el inventario: que sea un nombre legible del tema.
