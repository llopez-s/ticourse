# Producción de vídeos para Alertópolis

Esta guía sirve a quien prepara, monta o revisa el siguiente vídeo de **Redes y ENS, Security+ o GCTI**.
El mínimo es la edición publicada de [«NTP y la hora»](https://llopez-s.github.io/ticourse/#/learn/op3m4?video=hora-arcedo&start=0).
Usa Blender para la puesta en escena y la voz Locutor para la locución sintética en español de España.
Si el encargo incluye una grabación humana u otro formato, respétalo y conserva el mismo nivel de
claridad, sincronía, accesibilidad y revisión. Deja intactos los episodios ya grabados, aprobados o publicados.

Usa la [ficha de revisión](ficha-calidad.md) para recoger evidencias desde el primer boceto.
Al terminar la reproducción, el estudio deja una ficha por versión en `revision/fichas/`.
Completa las decisiones y comprobaciones pendientes en esa copia. En otros flujos guarda la
ficha con la entrega privada en `video/<slug>/out/`. Solo se entrega una versión cuando ha pasado el control técnico **y**
se ha visto y escuchado completa. Si falta una comprobación, identifícala como pendiente.

## Encargo común para las tres pistas

> Produce el siguiente vídeo pendiente de Alertópolis en local.

Esta frase sirve en Codex y Claude Code desde la raíz de la copia que tiene acceso a los medios.
Si el encargo ya identifica un vídeo o una pista, respeta esa elección. Si pide continuar, recupera el
diseño, el alcance, el estado y la ficha de esa producción. Para un **vídeo nuevo** sin título indicado
actualiza las referencias con `git fetch origin main` y ejecuta `npm run video:studio -- siguiente`.
Puedes acotar la búsqueda con `--pista opo`, `--pista gcti` o `--pista secplus`.

1. **Elegir y comprobar.** `siguiente` solo lee. Dentro de cada pista ofrece antes las primeras partes que faltan en
   lecciones que ya enseñan otro vídeo y después sigue el orden del curso: lección y parte. Una segunda parte lo dice
   en su `video.json` con `"part": "2"`. Una prioridad editorial explícita manda sobre ese orden. Descarta los que ya tienen un
   piloto o episodio local iniciado y los protegidos por las comprobaciones del estudio. Usa `selected.slug`
   para todo el encargo. Si no queda ninguno, informa de ello. Contrasta los encargos de grabación y los
   materiales externos antes de sintetizar. No sustituyas por otro un vídeo pedido por nombre.
2. **Preparar y dirigir.** Ejecuta la orden `next` que devuelve el selector o `validar` para el identificador
   elegido. Comprueba el equipo con `doctor` y crea el desglose con `preparar`. Sigue la guía de diseño para
   resolver la historia, el [reparto de maquetas](estudio-local.md#ambición-y-variedad), sus acciones 3D, los viajeros y sellos y la pregunta. Conserva el mismo `--design` cuando lo uses.
3. **Producir y revisar.** Comprueba la previa y ejecuta `producir` y `revisar --detalle`. Revisa de principio
   a fin el MP4 con subtítulos y sonido, compara con NTP y completa la ficha. Si hay fallos, corrige solo
   lo afectado y vuelve a verificar. Si el encargo es de piloto, termina aquí. Para un episodio, tras la
   revisión del piloto completa la dirección de todas las escenas y repite con `--episodio`.
4. **Entregar en local.** Devuelve los enlaces al visor con subtítulos, MP4, editable y ficha de la versión
   final. Indica qué se verificó, qué necesita escucha o decisión humana y cualquier bloqueo. Conserva las
   referencias y medios fuera de Git. La orden común no autoriza subida, publicación ni cambio del curso.

Las instrucciones siguientes son la referencia técnica tanto para el piloto como para el episodio entero.

## Producción local con el motor compartido

Sigue la [guía del estudio](estudio-local.md) para configurar las herramientas, diseñar las acciones,
reanudar trabajos y corregir una sola toma. El [informe de producción](mediciones-blender.md) recoge
la reconstrucción de NTP. Usa el [balance del piloto](balance-piloto.md) para estimar costes y los
[ensayos por componente](resultados-estudio.md) para aislar una corrección.
Desde la raíz, empieza con la última copia de `origin/main`.
Estas órdenes suponen un guion pendiente y un equipo preparado.

```sh
npm run video:studio -- --video <slug> validar
npm run video:studio -- --video <slug> preparar
npm run video:studio -- --video <slug> producir
npm run video:studio -- --video <slug> revisar
```

Por defecto se produce el **piloto**. `producir` resuelve las dependencias, genera la previa, monta el
máster local con la voz del episodio y comprueba el archivo y los paquetes. Para una primera dirección visual
intercala `maquetas`, `bocetos`, `previa` y `revisar --previa` antes de `producir`. La revisión en
navegador reproduce el vídeo silenciado con subtítulos. Escucha además **toda la entrega con sonido**
y completa la ficha. Solo tras la revisión del piloto pasa a `producir --episodio` y repite las pruebas
con `--episodio`. El comando no toca YouTube, el inventario ni la aplicación.
Con maquetas nuevas, sigue el [orden de un episodio nuevo](estudio-local.md#orden-de-un-episodio-nuevo): comprueba
lo barato antes de gastar horas en las poses y la voz.

## Qué comparar

Abre el [episodio de referencia](https://www.youtube.com/watch?v=K87EvevUQjk) y el piloto nuevo al
mismo volumen y ancho. Usa estos momentos para decidir si el piloto está a la altura.

| Momento de NTP | Prueba en el episodio nuevo | Cuándo repetir |
| --- | --- | --- |
| [00:00 · Los relojes](https://www.youtube.com/watch?v=K87EvevUQjk&t=0s) | ¿Se entiende el problema, qué cambia y qué aprenderemos? Escucha la enumeración y el énfasis de «Y todos». | La voz suena leída, pierde sílabas o la imagen podría ilustrar cualquier tema. |
| [01:44 · La carta](https://www.youtube.com/watch?v=K87EvevUQjk&t=104s) | Sigue el objeto en movimiento. Al nombrar cada dato se ve su origen y, al calcular, se pueden comparar los valores. | La animación llega tarde, distrae o hay que recordar un dato que desapareció. |
| [02:45 · El retardo](https://www.youtube.com/watch?v=K87EvevUQjk&t=165s) | Resuelve la pregunta a 480 px con subtítulos. Comprueba enunciado, cuatro opciones, pausa, solución y distractor. | Falta una unidad, se tapa una opción o un sonido, color o subtítulo desvela la respuesta. |
| [04:08 · Hora equivocada](https://www.youtube.com/watch?v=K87EvevUQjk&t=248s) y [04:43 · Resumen](https://www.youtube.com/watch?v=K87EvevUQjk&t=283s) | Compara el timbre con la apertura. Explica la consecuencia y qué hacer después. | Cambia la voz, el caso se contradice o el cierre añade materia. |

NTP tuvo 14 maquetas, 33 tomas, 50 marcas, 5 tarjetas, 3 preguntas y 8 capítulos navegables en 318,4 s.
Son datos de esa edición. Ajusta la extensión, los conceptos y las preguntas al [perfil del vídeo](../README.md#perfiles).
Distingue los bloques didácticos del guion de los puntos de navegación. NTP tiene tres bloques y ocho accesos.

## Preparar el guion y el piloto

1. Confirma la versión de `origin/main`, la ficha de campaña, la lección, el inventario, las ramas de voz y
   las entregas locales. Sigue el [paso 0 del plan](../../../docs/superpowers/plans/2026-09-25-lesson-videos.md#8-flujo-de-producción-por-vídeo-recetario).
   Una carpeta sin clips puede corresponder a un vídeo ya publicado. Si hay una grabación encargada o en curso, consérvala.
2. Revisa `video.json`, `storyboard.json`, `narration.json` y el léxico. Contrasta
   los datos, las fórmulas, los supuestos y las respuestas con la lección, las fuentes y el canon en pantalla.
   Lee el guion en voz alta. Plantea una situación concreta, muestra el efecto y después nombra el concepto.
   Define qué se ve antes y después de cada marca y qué dato debe seguir visible. Deja constancia de
   la versión congelada en `frozen` al cerrar las revisiones de exactitud y naturalidad.
3. En los manifiestos nuevos activa `"clarity": true`, indica `music` de la [biblioteca](../music/LICENSES.md)
   y empieza sin ajustes heredados de `mix`. El estudio escribe `entrega/blender/produccion.json` en su carpeta de trabajo.
   En NTP el guion decía `recording/lidia`. El máster usa Norte. Para créditos y auditoría manda la toma utilizada.
4. Antes de sintetizar o renderizar el episodio entero, monta la apertura, el pasaje más denso y una
   pregunta completa o la decisión equivalente. Incluye la voz candidata, la música, los subtítulos y
   una transición. Prueba los tres fragmentos al tamaño de lectura y corrige el piloto si pierde claridad.

Desde la raíz, sustituye `<slug>` por el nombre de la carpeta. Revisa primero el desglose de tomas.

```sh
node video/engine/scripts/qa-blender.mjs --video <slug> --guion
```

Esta orden usa el validador del guion y su léxico. Devuelve JSON con el texto visible (`display`),
el pronunciado (`spoken`), la intención, los avisos, las marcas y las pausas. Envía a síntesis solo
`spoken`. Si aparece una sigla sin lectura, completa el léxico y repite la prueba. Revisa las tomas largas
escuchándolas antes de decidir dónde dividirlas. Las marcas y la cuenta atrás se aplican al montar.
`frozen: null` indica que el manifiesto carece de fecha de cierre. Esta consulta no graba, renderiza
ni cambia el estado del guion.

## Corregir un vídeo ya subido

Solo cuando la propietaria lo pide. YouTube no permite cambiar el archivo: la corrección se sube como vídeo nuevo, con otro ID.

1. Si `origin/main` ya lo muestra como integrado, el estudio no lo deja rehacer. Acuerda antes con ella cómo retirarlo de la lección.
2. Copia `episodio/entrega`, los controles, el diseño y `youtube-upload.json` en `out/estudio/anteriores/<id de YouTube>/`.
3. Localiza la causa y corrige solo las tomas afectadas. Deja una comparación de antes y después para que ella la escuche.
4. Añade `--rehacer <id de YouTube>` a cada orden. El estudio comprueba que ese ID es el registrado y que la copia guardada es
   exactamente el vídeo subido. Sin esa opción, o si hay una grabación o una marca de aprobado, sigue bloqueado.
5. Empieza por `subtitulos` y `bocetos`, y compara duraciones: si cambian, se mueven capítulos y subtítulos.
6. Tras `producir` y `revisar --detalle`, sube el vídeo nuevo en privado y sustituye en la lección el ID, los segundos de los capítulos,
   los subtítulos, la transcripción, las huellas y la prueba que los fija. Regenera el inventario.
7. El vídeo anterior se queda como está hasta que ella decida. No lo borres ni cambies su privacidad.

## Voz

**Qué voz habla.** Los vídeos nuevos usan el **Locutor** (`qwc-locutor-radio`), elegido a ciegas entre seis voces el
2026-12-31. Los ya hechos con **Norte** la conservan, también si se rehacen: [voces.json](../studio/voces.json) guarda su lista,
la voz habitual, las huellas y las emociones de cada una. Para apartarte de eso en un episodio, pon `"narrator": "norte"` o
`"narrator": "locutor"` en su `video.json`. Los créditos, la ficha de subida y la transcripción nombran la voz que habla.
Las dos carpetas están en `video/engine/voices/`, fuera de Git. La del Locutor no tiene ZIP: en otro equipo, cópiala entera.

```sh
node video/engine/scripts/qa-blender.mjs --voz video/engine/voices/qwc-locutor-radio
```

**Recuperar Norte.** El perfil sintético `qwc-norte-plaza` se conserva localmente en
`video/engine/voices/qwc-norte-plaza/`. Comprueba la referencia desde la raíz con Node 22 o posterior.

```sh
node video/engine/scripts/qa-blender.mjs --voz video/engine/voices/qwc-norte-plaza
```

En otro equipo, recupera el paquete privado `hora-arcedo-voz.zip` de la entrega. En PowerShell, con el ZIP
en la ubicación original, este bloque prepara la carpeta solo si falta y verifica la identidad de la voz.

```powershell
$ErrorActionPreference = 'Stop'
$perfil = 'video/engine/voices/qwc-norte-plaza'
$zip = 'video/hora-arcedo/out/hora-arcedo-voz.zip'
if (-not (Test-Path -LiteralPath $perfil)) {
  git check-ignore -q -- "$perfil/referencia.wav"
  if ($LASTEXITCODE -ne 0) { throw 'El destino debe quedar fuera de Git' }
  if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne 'fd2051570a4ec51fbb2ccbe2ee3e27f2d109cbcb2a9ec8ad480a2d6d88c8e18b') {
    throw 'El ZIP no coincide con la entrega de Norte'
  }
  Expand-Archive -LiteralPath $zip -DestinationPath $perfil
}
node video/engine/scripts/qa-blender.mjs --voz $perfil
if ($LASTEXITCODE -ne 0) { throw 'Revisa la referencia de voz' }
```

- **Timbre.** [VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) creó la voz una vez.
  Usa [Qwen3-TTS Base 1.7B](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base), idioma `Spanish`, con
  `referencia.wav` limpio (mono, 24 kHz) y la transcripción literal `referencia.txt`. Mantén esa pareja
  para todas las tomas sin emoción. La ruta ONNX local conserva también `referencia.npy`. `perfil.json` documenta
  revisiones, semillas, léxico y ajustes. Para repetir el piloto con ONNX, parte del modo `contexto`
  y los ajustes de la primera toma en `sintesis.tomas`. `muestra.wav` sirve para comparar de oído. Diseñar otra vez con
  la misma descripción puede cambiar el timbre.
- **Emoción por toma.** Cada toma puede tomar la entonación de otro ejemplo de su voz sin cambiar de persona. Declárala en el
  diseño del episodio, junto a la semilla: `"takes": {"s01-01": {"emocion": "sorpresa"}}`. El **Locutor** tiene
  `sorpresa`, `calidez` y `complicidad`; Norte, `intriga`, `sorpresa`, `calidez` y `alegria` ([emociones.json](../studio/emociones.json) describe la
  intención de cada una). Se eligieron a ciegas, y en las demás ganó la lectura de siempre: déjalas sin declarar. Pedir una que la voz no tiene se detiene en `validar`. Sin declarar, o con `neutra`, la toma sale como siempre. Cada ejemplo ocupa
  `emociones/<clave>/` dentro del perfil, fuera de Git, con `referencia.npy` (códigos `[tramas, 16]`, int64), `referencia.txt` (su
  transcripción literal) y `referencia.wav` (mono, 24 kHz, solo para escuchar). El timbre sale siempre del
  `referencia.wav` original. Usa solo ejemplos sintéticos de la misma voz. El ZIP
  de Norte es anterior a ellos: en otro equipo, copia también la carpeta `emociones`. La fase de voz comprueba los tres archivos
  antes de cargar modelos. Cambiar la emoción, los códigos o el texto del ejemplo renueva solo las tomas que
  lo usan. Las etiquetas del guion, como `<curious>`, no eligen emoción. Escucha cada toma emotiva junto a sus vecinas y compárala
  con la neutra mediante `escuchar --contra`. El aviso `timbre` de `diccion.json` mide el parecido con la referencia original.
- **Español de España.** El modelo solo recibe `Spanish`: el acento lo aprende del ejemplo y aun así puede irse con la semilla.
  Whisper no lo nota, escribe «vecina» aunque suene «vesina». Por eso `acento.py` mide si cada ce o zeta suena como una ese.
  Primero revisa los ejemplos de emoción que usa el episodio, antes de sintetizar, y después cada toma, antes de gastar horas
  en la imagen. `previa`, `render` y `producir` se detienen si hay seseo; `alinear`, `subtitulos` y `qa` solo avisan. El detalle
  queda en `acento.json`. Para corregirlo cambia la semilla, o la emoción si falla el ejemplo. Si alguien ha **escuchado** la
  toma y está bien, guarda su «vale» con [`dudas --respuestas`](estudio-local.md#escuchar-solo-lo-dudoso): vale para esa
  toma exacta y caduca si cambia. No lo guardes sin que una persona la oiga.
  Un ejemplo nuevo debe llevar al menos dos ces o zetas claras y pasar el control. `sorpresa` y `calidez` del Locutor solo llevan una cada
  una, bien pronunciada: quedaron porque ganaron de oído. Además del seseo claro,
  el control avisa con «Escucha» de las ces y zetas dudosas (`doubtful`) y de las eses finales flojas (`weak`), con su segundo.
  Esos avisos no detienen nada: se escuchan o se prueba otra semilla. Una ce castellana es un soplido suave y sin voz; si
  aparece justo después del silbido acusado, este era la ese de la palabra anterior («otras veces») y no hay aviso. No mide la melodía: las tomas «sin medir» y las que no tienen ce ni zeta también hay que escucharlas.
  Medido el 2026-12-24 en siete vídeos: 20 de 33 ces y zetas con el primer ejemplo de intriga, 4 de 401 en neutra y 0 de 47 en el resto.
  Ese día se cambió la muestra de intriga por `intriga-c15418`, elegida de oído: con la misma frase y semilla pasó de 3 de 3 a 0 de 3.
  Los vídeos anteriores al cambio conservan sus tomas; al rehacerlos, las de intriga se vuelven a grabar.
- **Si falta el paquete**, intenta recuperarlo de la copia privada. Puedes avanzar con guion y diseño.
  Para usar otra voz, compara las mismas frases a ciegas, sin música y a igual sonoridad (en NTP, −18 LUFS
  en las muestras). Exige continuidad, naturalidad y dicción al menos equivalentes. Documenta la elección
  y su procedencia. Regístrala en `voces.json` con su nombre y sus huellas. No le pongas el nombre de otra ni clones a una persona.
- **Dicción.** Prueba una enumeración, una pregunta, un nombre propio, siglas, cifras y unidades. Separa
  texto visible y hablado con `[mostrar|decir]` y el léxico. En NTP se escribió «CPD» y se leyó «ce pe de».
  Con el Locutor, si una sigla suena atropellada, prueba guiones: «be-ge-pe» ganó de oído y está en el [léxico común](../studio/lexicon.json).
  Conserva acentos, pausas, respiraciones naturales e intención. Escucha el cambio entre explicación y test.
- **Tomas.** Guarda por identificador el original sin pérdidas, texto, pronunciación, referencia, modelo,
  parámetros, semilla, duración y huella. Compara comienzo y final de cada bloque con el piloto.
  Transcribe cada toma por separado con Whisper y escucha **todas** al tempo final. Resuelve discrepancias
  y palabras de duración cero de oído, también en las uniones. En NTP, «fía» y «CPD salen» confundieron
  al reconocedor. Repite solo las tomas afectadas y vuelve a comprobar sus dos empalmes.
- **Respiraciones.** Si una distracción se confirma al escucharla, baja solo ese tramo con rampas suaves.
  En NTP se atenuaron entre 5 y 7 dB algunas respiraciones de cinco tomas sin recortar el tiempo.
  Vuelve a escuchar la frase completa para conservar su cadencia.

## Montaje en Blender

- **Escena.** Usa maquetas 3D originales, materiales e iluminación coherentes, cámara estable y movimiento
  con una función didáctica. Sigue un mismo objeto o señal. Por ejemplo, la carta enseña qué reloj marca
  cada instante. Anima la geometría y la cámara en Blender. Dibuja fórmulas, flechas, rótulos y datos
  técnicos en capas independientes. Revisa cada signo y unidad. Evita láminas estáticas con zoom constante.
- **Variedad.** Antes de las escenas, haz el reparto de maquetas: una distinta por cada 100 palabras (unos 40 s), ninguna
  en más del 30 % de los pasos, acción 3D en el 80 % y ningún gesto más de dos veces. Cada escena explicativa dirige
  al menos una acción y, en la versión 2, usa más de una composición. `validar` avisa si algo falta; no pases al
  render con avisos de variedad sin corregir o explicar. Marca como imagen lo que no es el caso.
- **Detalle.** Cada maqueta tiene un protagonista que se reconoce a 480 px, piezas y acabados, color y cámara propios y
  al menos tres acciones en las que una pieza provoca la reacción de otra. Con maquetas nuevas, trabaja en paralelo desde un contrato: voz en segundo plano, un subagente por maqueta y por bloque de
  escenas, y una revisión de exactitud de los rótulos (ver [Ambición y variedad](estudio-local.md#ambición-y-variedad)).
- **Movimiento que cuenta.** Lo que viaja en el guion (una petición, un aviso, un contrato) se ve viajar con su
  icono, en arco y con estela si es el protagonista del paso. Un sello marca el veredicto que hay que recordar
  (prohibido, un plazo, «por escrito»): unos diez por vídeo como mucho y nunca antes de la respuesta de una pregunta.
  Coral es fallo, ámbar es aviso y cian es correcto. Pon al menos un viajero o un sello en cada escena explicativa
  (ver [Ambición y variedad](estudio-local.md#ambición-y-variedad)).
- **Lectura.** Mantén la identidad de Alertópolis, azul noche, títulos claros, cian y ámbar con significado
  estable. Acompaña el color con texto o forma. Usa Inter y monoespaciada para cifras. A 1920 × 1080,
  respeta 32 px mínimos en el texto necesario tras escalar, 48–60 px en los datos clave y la banda
  vertical 872–1046 px libre para subtítulos. Recompón si se pierde algo al verlo a 800 o 480 px.
- **Ritmo.** Calcula las marcas con la voz definitiva. La imagen muestra el dato al oírlo, mantiene
  la comparación y deja leer la regla. En los casos con test, da al menos cinco segundos completos
  tras terminar la pregunta y mostrar las cuatro opciones. Retrasa la solución y sus pistas visuales,
  sonoras y escritas. Explica tanto el acierto como el error tentador. Cierra con una síntesis y
  una sola acción vinculada a la lección.
- **Edición.** En el secuenciador separa maquetas, pases RGBA, diagramas, textos editables y marcadores.
  Conserva las escenas 3D y una portada editable. Usa rutas relativas. Mantén voz, música y efectos
  por separado y activa únicamente la mezcla final al exportar. Al cambiar la voz, recalcula las dependencias.
  Conserva las escenas con contenido local y tiempos relativos idénticos aunque cambie su inicio absoluto.
- **Quietud.** En el diseño de versión 2, ninguna imagen se queda sin cambios más de 10 s. Lo comprueba
  el validador del montaje y, sobre el vídeo terminado, el informe de revisión (porcentaje quieto, tramo más
  largo, banda y hoja de contactos). Solo quedan exentos la lectura de una pregunta, entre `from` y `answerAt`,
  y los pasos o las respuestas (`reveal`) marcados `still` con su `stillWhy`. Rellena el resto con movimiento que explique algo: un viajero,
  un anillo sobre el ancla, un rótulo anclado o un acercamiento.
- **La imagen en la respuesta.** Al dar la solución, la maqueta de la escena vuelve a la pantalla junto a la respuesta
  y la explicación, y puede dirigirse con `reveal`. Nada de ello aparece antes de `answerAt`. Si la explicación
  no cabe en una columna, se mantiene la composición de ancho completo.
- **Coste.** Prueba primero ambos extremos de cada plano, sus momentos de máxima extensión y un corte
  corto con varias uniones. Revisa un pase completo a media resolución antes del definitivo. En CPU,
  limita hilos y prioridad, mide el primer tramo y deja memoria libre. Alterna síntesis, Whisper y Cycles.
  Un episodio nuevo puede usar EEVEE, unas dos veces más rápido por imagen, con `"renderer": "eevee"` en su `video.json`; ver
  [Elegir el motor de imagen](estudio-local.md#elegir-el-motor-de-imagen).
  El estudio usa `heavy-lock` en todas las fases de cálculo. Blender iniciado aparte queda fuera del candado. Reanuda por escenas
  solo si coinciden proyecto, medios, ajustes, intervalo, fotogramas y huellas. Nunca cierres sesiones ajenas.

## Mezcla y entrega

1. **Mezcla.** Equilibra las tomas y controla las consonantes sin cortar finales. Atenúa la música de
   biblioteca durante la voz (punto de partida de 8 a 14 dB, con rampas). Escucha a igual volumen voz
   sola, programa y AAC en los mismos segundos, incluyendo frase suave, frase fuerte, silencio, efecto,
   cambio de capítulo y cierre. Verifica también en altavoz pequeño.
2. **Subtítulos.** Corta por sentido, mantén juntos número y unidad, y usa exactamente el texto visible
   del guion. Máximo dos líneas de 42 caracteres, 17 caracteres/s y entre 1,4 y 6,2 s por entrada.
   Sin solapamientos ni adelantos. Exporta VTT, SRT, pista opcional en español y transcripción con las
   opciones en su orden. Si cuesta seguirlo, espacia la voz o divide la frase y vuelve a montar.
3. **Imagen y sonido.** Renderiza 1920 × 1080, 30 fps constantes, H.264, YUV 4:2:0, Rec. 709.
   NTP usó Cycles, secuenciador y CRF 15. Une tramos compatibles sin recomprimir imagen, con un
   fotograma clave al comienzo de cada capítulo, `faststart`, AAC estéreo de 48 kHz a 256 kb/s
   y subtítulos `mov_text` opcionales. En el MP4 decodificado exige **−16 LUFS ±0,4 LU y pico real
   ≤ −1,5 dBTP**. NTP dio −16,0 LUFS y −4,4 dBTP. Conserva el margen si la voz ya se entiende.
4. **Entrega local.** Guarda el MP4, el póster 16:9, la transcripción, VTT y SRT en `out/estudio/piloto/entrega/`
   o `out/estudio/episodio/entrega/`. Conserva un
   ZIP editable con `.blend`, medios, fuentes y licencias, guion, datos y guía. Extráelo en una carpeta
   distinta y comprueba la portada y fotogramas de inicio, centro, preguntas y cierre. Rechaza rutas rotas,
   material fucsia, huecos, recortes y audio duplicado. En una entrega completa incluye el visor de estudio
   junto al MP4, póster, transcripción y subtítulos en su propio ZIP. Pruébalo extraído y sin red, incluidos
   teclado, transcripción, pausa voluntaria y continuación tras cada respuesta.

### Control del archivo final

Ejecuta desde la raíz con Node 22+, FFprobe y una compilación completa de FFmpeg con `ebur128`, `blackdetect`
y SRT. Se acepta `FFMPEG` con la ruta del ejecutable o `ffmpeg` en PATH. Para FFprobe se busca `FFPROBE`,
el compositor instalado con `npm ci` y después `ffprobe` en PATH. El FFmpeg reducido de Remotion puede
carecer de filtros. Este control lee los archivos existentes, sin renderizar ni subir nada.

```sh
node video/engine/scripts/qa-blender.mjs --video <slug>
```

En el equipo de producción de NTP se usó el ejecutable de `imageio-ffmpeg` que quedó en el área local
del proyecto. Para repetir la comprobación de la referencia en esa copia, usa PowerShell desde la raíz.

```powershell
$env:FFMPEG = (Resolve-Path -LiteralPath 'video/hora-arcedo/out/blender/tools/lib/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe' -ErrorAction Stop).Path
node video/engine/scripts/qa-blender.mjs --video hora-arcedo
```

El comando sin `--studio` lee la estructura histórica de NTP en `video/<slug>/out/`. Para el estudio usa
`--studio piloto --design <plan.json>` o `--studio episodio` en el mismo comando. Lee los siguientes
archivos en la carpeta `entrega/` del alcance pedido. El control de archivo es de solo lectura.
La fase `qa` del estudio también reconstruye dependencias si faltan y repite la apertura del ZIP y el análisis de imagen.

| Entrada | Contenido que debe preparar el montaje |
| --- | --- |
| `<output>.mp4`, `<output>-captions.vtt` y `<output>-captions.srt` | Copia final y subtítulos de texto plano sin estilos. `output` viene del manifiesto. |
| `<output>-transcript.txt` | Texto en orden de locución. Tras cada pregunta, las opciones con prefijos `A.` a `D.` antes de la explicación. |
| `blender/produccion.json` | Copia efectiva del manifiesto con `clarity`, `music` y `locucion` con `id` e `idioma` (`es-ES`). |
| `blender/timeline.json` | `draft: false`, `fps`, `durationInFrames`, `scenes`, `segments`, `cues`, `questions` y `captions`. |
| `blender/media/audio/Mezcla.wav` | Mezcla final usada para el AAC. |

Usa fotogramas desde cero y fin exclusivo. Cada escena lleva `id, from, end, durationInFrames`.
Cada toma conserva `id, from, audioFrames, text` y `wordFrames` con el inicio absoluto de cada palabra
visible y un último valor para el fin de voz. Alinea las marcas de `cues` con su palabra. Las palabras
deben tener duración positiva. Ajusta cada extremo de subtítulo a un máximo de cuatro fotogramas
de su límite hablado, como en NTP.
Copia las preguntas del guion y añade `from` de la toma y `count` de inicio de la cuenta.
Cada subtítulo lleva `a, b, text`. Usa listas vacías para las preguntas que el perfil no incluya.
Los comandos `produce.mjs` y `qa-frames.mjs` son para [Remotion](../README.md#voz-y-lectura).
Los scripts locales de NTP contienen identificadores propios del episodio. Evita ejecutarlos sobre otro guion.

El control decodifica el MP4 entero, mide el AAC y compara tres versiones de los subtítulos con la
cronología. Comprueba `faststart`, continuidad, fotogramas clave y posibles imágenes negras. Compara la mezcla
con el AAC en ventanas de tres segundos al principio de cada capítulo y cerca del final. Exige una
correlación superior a 0,98 y un desfase máximo de 48 muestras a 48 kHz. NTP dio cero muestras
de desfase en los nueve puntos.

**Si falla**, corrige el origen y repite el control. Si pasa, guarda en la ficha el informe con capítulos,
niveles, fotogramas y SHA-256. Contrasta los ajustes del codificador con el resultado. En NTP el objetivo
de 256 kb/s produjo 255,1 kb/s de media en `audioKbps`. Revisa en movimiento las uniones, el contraste, la sincronía visual y la voz,
reabre el editable y ve el MP4 entero con subtítulos. El comando cubre solo la parte técnica.

## YouTube y plataforma

1. **Preparar.** Comprueba a tamaño pequeño que el título y el objeto del póster se leen con el botón
   de reproducción. Conserva la portada original y crea una copia comprimida para el canal. Escribe
   título, descripción, capítulos, idioma, créditos reales de voz, música e imágenes, aviso de
   simulación cuando proceda y material independiente. Revisa derechos, declaración de contenido
   sintético, pista, canal Alertópolis y lista de reproducción. `--preparar` crea `out/ficha-subida.md` con todo
   menos el resumen, y la miniatura. Si la ficha ya existe, solo pone al día los capítulos y la versión.
2. **Subir y publicar.** No copies scripts de otro episodio: estas órdenes sirven para todos.

   ```sh
   npm run video:subir -- --video <slug> --preparar
   npm run video:subir -- --video <slug> --comprobar
   npm run video:subir -- --video <slug> --subir
   npm run video:subir -- --video <slug> --estado
   ```

   Las dos primeras no usan la red. `--subir` siempre deja el vídeo en privado, declara la voz sintética y, si se corta,
   sigue donde estaba sin subirlo dos veces. `--publicar <id>` lo hace público: solo si la propietaria lo pide para ese vídeo. Si se ha pedido subir, verifica la huella del archivo revisado y empieza en
   privado. El cargador de Remotion espera sus propios archivos: no lo uses aquí. Verifica procesamiento HD, miniatura, subtítulos servidos y capítulos. Publica solo con
   autorización para hacerlo. Si ya está publicado, confirma el ID del canal y del vídeo, estado público
   e inserción disponible y continúa con ese ID.
3. **Integrar.** Cuando se solicite incorporarlo, en una rama nueva:

   ```sh
   npm run video:integrar -- --video <slug>
   npm run video:integrar -- --video <slug> --aplicar
   ```

   La primera orden solo dice qué cambiaría. La segunda copia al sitio póster, transcripción y VTT, añade el registro con sus
   huellas a [produced-videos.json](../../../src/data/security/produced-videos.json), pone el vídeo y sus capítulos en la
   lección y rehace el inventario. Se detiene si el vídeo subido no es la entrega revisada o si ya está registrado, y
   avisa si aún no es público. No toca Git.
4. **Lección.** Revisa el resultado con `git diff`. Una primera parte queda delante de la segunda. Los enlaces salen de
   `chapterLinks` y del inventario, y una prueba común comprueba que cada lista de capítulos abre su vídeo en su lección:
   no hace falta escribir una por episodio. Conserva los enlaces existentes y el progreso. No edites los derivados a mano.

```sh
node scripts/build-security-inventory.mjs
node scripts/build-security-inventory.mjs --check
npm run check
```

5. **Comprobar el despliegue.** Verifica la revisión publicada en Pages. Abre la lección sin sesión a
   ancho de escritorio y móvil. Comprueba que YouTube se carga al pulsar, que hay un único reproductor,
   que todos los accesos llegan a su escena y que subtítulos, transcripción y cuestionario funcionan.
   Reproduce de principio a fin sin saltar. Si una prueba automática da pantalla negra, compara el mismo
   instante en un navegador interactivo y en YouTube. Registra el resultado real y los fallos pendientes.

El repositorio es público. Mantén fuera de Git las referencias de voz, grabaciones, modelos, música de
biblioteca, credenciales, proyectos de Blender, MP4 de YouTube y ZIP. Conserva una copia privada
recuperable de los originales y del perfil. Las carpetas ignoradas solo existen en el equipo que las creó.
