# Segunda lectura · `latido-arcedo` (R44)

0 ALTA, 1 MEDIA, 4 BAJA. Las cuatro claves son correctas y únicas.

## MEDIA

**M1 · `s04-01` · la vuelta automática contradice la escena anterior** — Al decir que el A «se reinicia solo cada poco», ya no cuadra el orden. En `s03` el B sigue atendiendo mientras se instala la impresora y se mira el A, y `s03-05` dice que «falta decidir cuándo recupera su puesto». La frase siguiente es «La vuelta está puesta en automático»: si ya lo estaba, el A habría recuperado el servicio en su primer reinicio, antes de tocar la impresora.
Propuesto: «<intrigued> {q1}Supón que la pones en automático. El A arranca, recupera el servicio y, a los veinte minutos, se reinicia otra vez. ¿Qué cambias hasta que lo reparen?»
El `scenario`, la `q`, las opciones y el `goal` no cambian. El texto actual de `s04-01` salió de mi primera revisión.

## BAJA

**B1 · `s08-07` · «los dos balanceadores que reparten las visitas» suena a activo-activo** — `s05-02` ha definido activo-activo con «se reparten las peticiones». De oído, la pareja de Arcedo parece de ese tipo, y es activo-pasivo (`op4-m1.ts:221`); el `goal` sí lo dice.
Propuesto: «<calm> {consorcio}En Arcedo hay otra pareja activo-pasivo con latido, los balanceadores, que mandan cada visita a un servidor. {vendor}Cómo evitan atender los dos a la vez depende de su fabricante. {paths}Y en cualquier pareja conviene que el latido tenga dos caminos distintos.»

**B2 · `s08-06` y `goal` de s08 (`cut`) · «deja de atender» solo vale para uno de los dos casos** — No se dice a quién da el testigo su voto. Si se lo da al A, «el otro» es el B, que no estaba atendiendo y no puede dejar de hacerlo ni soltar la dirección.
Propuesto, voz: «<firm> {cut}Y si solo se corta el latido, el testigo da su voto a uno de los dos. El otro, aunque esté sano, no puede atender.»
Propuesto, `goal`: cambiar «y el otro, encendido, suelta la dirección» por «y el otro, encendido, se queda sin la dirección». El rótulo «sano, pero sin mayoría: no atiende» ya sirve.

**B3 · `s11-01` y `s11-02` · la voz y la tarjeta preguntan cosas distintas** — La voz dice «¿De dónde los recuperas?» y la pantalla «¿Cómo se recuperan esos análisis?». Las opciones («Con…», «Pasando…») contestan a «cómo», y «de dónde» empuja hacia la copia. También venía de mi primera revisión.
Propuesto, final de `s11-01`: «¿Cómo los recuperas?»
Propuesto, `s11-02`: «<confident> {ok-4}Con una copia de seguridad hecha antes del borrado. Es la única que los tiene como estaban.»

**B4 · `goal` de s03 (`same`) · queda una nota del Consorcio** — «en el Consorcio, el balanceador activo copia su configuración al otro» sigue bajo el rótulo fijo «no es el Consorcio», y la ficha R44 dice que el Consorcio sale una sola vez, al final de s08.
Propuesto: quitar la nota de s03. Si se quiere conservar el dato, va en `consorcio`, en s08.

## Lo que se pidió mirar, sin nada que corregir

- **Pregunta 4**: clave única. `s10-02` no la regala, porque habla de volver atrás en la prueba y no nombra las copias. Los datos comunes salen en `s02-02` y en el `scenario`, que es lo que hace falta para contestar.
- **`s02-02`**: el almacenamiento común está en la voz, la marca `data` y el `goal`, y sostiene `s05-04`, `s07-06` y la pregunta 4.
- **`s03` y `s04`**: no queda ningún «se apaga solo» ni el taller.
- **`s07`**: «eliges cuál, paras el programa en el otro» coincide con el `goal` y la tarjeta.
- **Cierre**: recoge las etiquetas, los votos, la prueba de ida y vuelta y las copias; no contradice nada.
- Las marcas de la voz, `requiredCues` y los `goal` coinciden en las doce escenas. No hay emociones repetidas seguidas.

Mis textos suman unas 3 palabras (1 s). La ficha estima 559,2 s, así que el total quedaría algo por encima de 560: hay que volver a medir. Nada tocado en el repositorio.
