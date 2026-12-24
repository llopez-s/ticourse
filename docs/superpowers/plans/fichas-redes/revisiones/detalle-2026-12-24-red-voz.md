# Cómo suena · red (mpls-sara, capa2-sara, remoto, confianza-cero, sdwan)

Revisado el 2026-12-24 sobre los `narration.json` y `storyboard.json` de las 14:09. Los textos propuestos van completos, con
su emoción y sus marcas, listos para pegar. Si cambian las marcas o la pantalla, se dice.

## ALTA

### A1 · mpls-sara-arcedo · s02-06 y s10-01 · el consejo va al revés de la vida real
- **Qué falla:** «Mira si la línea está activa, y si le cuentas al PE la red. Si falla una de las dos, el arreglo empieza en tu
  lado». Con la línea caída, lo normal es mirar el cable y llamar al operador. Además, es la respuesta a la pregunta del
  gancho («¿llamas al operador, o el fallo es tuyo?»), y sale mal contestada.
- **Fuente:** razonamiento de trabajo, no texto de la lección. El goal de s02 deja el circuito de acceso entre los dos lados.
- **s02-06:** `<firm> {check}Así que entra primero en tu encaminador. Si la línea está caída, revisa el cable y avisa al operador. Si está activa, mira si le cuentas al PE la red de la oficina. Eso sí es cosa tuya.`
- **s10-01:** `<cheerful> {recap}La cuarta oficina ya funciona. {rule-1}Tu encaminador lo revisas tú. La línea y lo que hay detrás, el operador.`

### A2 · confianza-cero-arcedo · s07-04 · de oído no se entiende
- **Qué falla:** «El del ejemplo abre hacia fuera esos dos puertos. El del escritorio remoto se queda dentro». No ha salido
  ningún ejemplo ni ningún puerto, y «el del escritorio remoto» parece otro producto. Solo se entiende mirando el rótulo.
- **s07-04:** `<engaging> {gateway}Hay productos hechos para eso, las pasarelas de escritorio remoto. Desde Internet solo se llega a la pasarela. El escritorio remoto del servidor se queda dentro.`
- Los puertos siguen en el rótulo y en la tarjeta, sin cambios.

### A3 · confianza-cero-arcedo · s06-03, s09-04, s10-01, s10-02 · «registro» son tres cosas
- **Qué falla:** el vídeo va del «registro electrónico», y luego «registro» pasa a ser el del motor y el de accesos. «Un cambio
  ha roto el servidor, y vas al registro» suena a ir a la oficina de registro. El encargo pide que la palabra no cambie de sentido.
- **Arreglo:** en la voz, «registro» solo para el electrónico. En pantalla puede seguir, con apellido («registro de accesos»).
- **s06-03:** `<firm> {trap-2}Tener bien la contraseña y el segundo factor es solo una parte. {rule-b}No le cambies la contraseña. Busca en lo que apuntó el motor qué condición ha fallado, y dile qué tiene que arreglar.`
- **s09-04:** `<thoughtful> {reach}Y a qué servidores llega cada sesión. {clock}Todo con los relojes en hora, o luego no podrás casar lo que apuntó un equipo con lo de otro.`
- **s10-01:** `<curious> {q4}La empresa tiene cuatro técnicos y usa una sola cuenta para todos. Un cambio ha roto el servidor, y repasas los accesos anotados. ¿Qué no vas a encontrar?`
- **s10-02:** `<confident> {ok-4}Cuál de los cuatro fue. Lo que se anota es la cuenta, y es la misma para todos.`
- En el `scenario` de s10-01, «El registro guarda» → «El registro de accesos guarda».

## MEDIA

### M1 · mpls-sara-arcedo · s04-05 y s09-03 · «Esta VPN» sale pasado el minuto siete y nunca se ha dicho qué es
- **Qué falla:** es el título del vídeo, y la voz no usa la palabra hasta esa frase. Hay que nombrarla cuando la idea ya está hecha.
- **s04-05:** `<engaging> {lookup}Si un paquete entra por la línea de tu oficina, el PE busca el destino en vuestra tabla. Las de los demás, ni las abre. Así tenéis una red privada dentro de la del operador, una VPN.`
- **s09-03:** igual que ahora.

### M2 · mpls-sara-arcedo · s08-02 a s08-06 · la imagen llega después de la parte difícil
- **Qué falla:** primero la etiqueta de dentro, elegida por un «PE de salida» que no se ha presentado, luego la de fuera, y al
  final el camión que lo aclara. El encargo pide la idea antes que el nombre.
- **s08-02:** `<warm> {truck}Imagina un mueble que va en camión a otro guardamuebles. Lleva dos notas. La de fuera dice adónde sigue el camión, y la cambian en cada parada. La de dentro dice en qué trastero se deja.`
- **s08-03:** `<steady> {two}El paquete también lleva dos, y se las pone el PE al entrar. {outer}La de fuera sirve para llegar hasta el PE de la sede. {swap}Los P la leen, la cambian por otra y pasan el paquete al siguiente.`
- **s08-04:** `<engaging> {inner}La de dentro dice en qué tabla hay que buscar, y no cambia por el camino. La eligió el propio PE de la sede cuando anunció la ruta.`
- **s08-05:** igual que ahora.
- **s08-06:** `<clear> {php}Y hay un atajo. El último P puede quitar la de fuera, porque al PE de la sede le basta con la de dentro.`
- Mismas marcas en otro orden: hay que ordenar igual el `goal` y `requiredCues` (`works`, `trip`, `truck`, `two`, `outer`,
  `swap`, `inner`, `pblind`, `php`).

### M3 · mpls-sara-arcedo · s06-05 · «otra marca» sin que haya habido una primera
- **Qué falla:** al RD se le ha llamado «número». «Otra marca» obliga a buscar cuál era la anterior, en la escena más cargada
  (81 s), y «pone la suya» no deja claro qué pone.
- **s06-05:** `<thoughtful> {rt}Eso lo decide una marca que viaja con la ruta, el route target. {list}Cada tabla marca las rutas que anuncia, y tiene una lista con las marcas que acepta. Si la marca no está en la lista, la ruta no entra.`

### M4 · mpls-sara-arcedo · s04-01 y s02-05 · sujetos poco claros
- «Su técnica abre la tabla» se oye como «su forma de trabajar». «Ese intercambio» queda lejos de lo que nombra, con otro
  segmento en medio.
- **s04-01:** `<clear> {call}Volvemos a la oficina nueva. Tu lado está bien, así que llamas al operador. {table}Te atiende una técnica, y abre la tabla de rutas del Consorcio.`
- **s02-05:** `<thoughtful> {how}Tu encaminador y el PE se pueden contar las redes con un protocolo, como BGP. Si algo cambia, avisa él solo. {static}O con rutas escritas a mano en cada extremo.`

### M5 · capa2-sara-arcedo · s07-01 y s07-02 · pregunta de memoria
- **Qué falla:** la respuesta es un plan que la voz no ha nombrado antes. O lo sabes, o lo sacas porque la opción lleva escrito
  «que evita duplicados». Se puede razonar si se pregunta lo que se preguntaría alguien en el trabajo.
- **s07-01:** `<curious> {q2}Antes de conectarse, alguien repasa las direcciones. El ayuntamiento y otro organismo usan por dentro las mismas, y van a tener que hablarse. ¿Se pueden quedar como están?`
- **s07-02:** `<confident> {ok-2}No. Hay un plan de direcciones común para la Administración, y sirve justo para que no se repitan.`
- **q:** «¿Pueden seguir los dos con esas direcciones?» La correcta sigue siendo la primera, y la trampa, la segunda:
  1. «No: hay que seguir el plan común, que evita repetirlas»
  2. «Sí: al ser privadas, no salen de cada organismo»
  3. «Sí: el operador las distingue por la línea de cada uno»
  4. «No: los dos tienen que pasar a direcciones públicas»
- **why:** «Van a compartir red: una dirección repetida no dice a cuál de los dos vas». `trapWhy`, igual.
- **Fuente:** artículo 14 del Real Decreto 4/2010 y NTI §III.3, según la lección (`src/data/opo/op2-m5.ts`) y el dosier. No los he abierto en el BOE.

### M6 · capa2-sara-arcedo · s04-02 y s04-04 · MAC, trama y bucle sin presentar
- **Qué falla:** «apunta de qué centro viene esa dirección MAC», y no se ha hablado de ninguna. Hasta aquí «dirección» era la
  que cambia al mudarse. El bucle tampoco se explica, así que no se ve de dónde sale «el ruido».
- **s04-02:** `<steady> {learn}Aprende igual que él. Cuando un equipo envía algo, apunta de qué centro viene y su dirección MAC, la de su tarjeta de red. {flood}Y si no sabe dónde está un equipo, lo manda a todos los demás centros.`
- **s04-04:** `<serious> {storm}Y las averías también. Si alguien conecta mal un cable y forma un bucle, los avisos dan vueltas sin parar. El ruido llega a los dos centros.`

### M7 · capa2-sara-arcedo · s08-01, s08-02 y s08-03 · de quién es cada cosa, y qué portal
- **Qué falla:** «cada proveedor» suena al operador, y aquí es la comunidad autónoma. «Su propia red» y «las demás sedes» no
  dicen de quién. Y la pregunta 3 habla de «el portal de la Red SARA», que no se presenta hasta la escena siguiente.
- **s08-01:** `<clear> {area}La comunidad tiene su propia entrada a la Red SARA, el área de conexión. Es una zona protegida entre dos barreras. Una da a la Red SARA, y la otra, a la red de la comunidad.`
- **s08-02:** `<steady> {tunnels}Desde ahí hasta las demás entradas, todo va en túneles cifrados, aunque por debajo la línea sea de un operador.`
- **s08-03:** `<cheerful> {connected}Un tiempo después, la comunidad avisa. La conexión del ayuntamiento está activa. Falta comprobarlo, y sirve el portal de la Red SARA, una web con su catálogo de servicios.`

### M8 · remoto-arcedo · s07-06 a s07-08 · la escena más cargada (90 s, 12 marcas)
- **Qué falla:** túnel completo, dividido, tres guías y, cuando parecía cerrada, los datos móviles. s07-08 vuelve al túnel
  completo después de haberlo dejado cuatro segmentos antes.
- **Arreglo:** quitar s07-08 (unos 15 s), con `radio` y `only` fuera del `goal` y de `requiredCues`. Ese detalle ya está en la
  tabla de la lección (`src/data/opo/op2-m3.ts`, fila SP 800-77r1). Y enlazar las guías con una pregunta.
- **s07-06:** `<steady> {g1}¿Y cuál es mejor? Las guías técnicas no coinciden. La de VPN desaconseja con fuerza el dividido. {g2}La de teletrabajo pide plantearse quitarlo en redes poco fiables, como una wifi pública.`
- **s07-07:** `<calm> {g3}La de confianza cero, el tema del segundo vídeo, va por otro lado. Prefiere que llegues a lo que usas sin pasar por la sede. Si te preguntan, di de qué guía hablas.`

### M9 · remoto-arcedo · s03-02, s03-04 y s03-05 · quién es «ella», y un dato que no sirve en ninguna llamada
- **s03-02:** «se presenta ella» viene detrás de «una persona» y parece esa persona. El certificado tampoco se explica.
  `<clear> {cert}Pero primero se presenta la pasarela. Enseña su certificado, que es como un carné digital, y el portátil comprueba que es la del Consorcio.`
- **s03-04:** pasar de cuatro mensajes a ocho es un dato de memoria. La escalera se puede quedar en pantalla.
  `<thoughtful> {eap}Ese diálogo con la persona se llama EAP. Entre dos oficinas no hace falta, porque allí no hay nadie a quien pedirle la contraseña.`
- **s03-05:** «zona no controlada» y «nivel bajo» se dicen como si ya se conocieran.
  `<firm> {ens}El segundo factor no es opcional. Si entras desde una red que la organización no controla, el Esquema Nacional de Seguridad lo pide. Y lo pide ya en el nivel bajo, el menos exigente.`

### M10 · remoto-arcedo · s05-04 y s05-06 · «la guía» y «la última de la tabla»
- **Qué falla:** «la guía» sale sin haber hablado de ninguna. Y la voz se refiere a WireGuard como «la última de la tabla», sin
  nombre, justo antes de una pregunta donde es una de las opciones.
- **s05-04:** `<engaging> {fix}Por ahora, que use los datos del móvil. {tcp}IPsec también puede ir por TCP, pero una guía técnica lo deja como último recurso. Y el Consorcio tendría que abrir un puerto nuevo.`
- **s05-06:** `<warm> {wg}Queda WireGuard, que va por UDP. {menu}Con las otras, los dos extremos acuerdan cómo cifrar, como quien come a la carta. Esta es un menú cerrado.`
- **Pendiente de Lidia:** «WireGuard» no está en ningún léxico y el encargo deja los nombres raros en pantalla. Si no se dice:
  `<warm> {wg}La tabla acaba con otra VPN, que también va por UDP. {menu}Con las demás, los dos extremos acuerdan cómo cifrar, como quien come a la carta. Esta es un menú cerrado.`

### M11 · confianza-cero-arcedo · s05-01, s05-02, s05-03 y s05-06 · papeles, siglas y «las siglas de la pantalla»
- **s05-01:** en un archivo histórico, «hay tres papeles» se entiende como tres documentos.
  `<clear> {counter}¿Y quién decide? En ese archivo trabajan tres personas. Una mira las normas, otra pasa el encargo y la tercera atiende el mostrador.`
- **s05-02 y s05-03:** PDP y PEP se dicen sin explicar qué nombran.
  `<steady> {pdp}La primera es el motor de políticas. Dice sí o no, y lo deja apuntado. {pa}La segunda, el administrador de políticas, convierte ese sí en una orden. Juntas son el PDP, el punto donde se decide.`
  `<engaging> {pep}El mostrador es el PEP, el punto donde se cumple lo decidido. Abre la conexión, la vigila y la corta cuando se lo mandan.`
- **s05-06:** nadie diría «te lo vende con las siglas de la pantalla», y «te lo» no tiene a qué referirse.
  `<calm> {ztna}Hay productos que se anuncian como acceso de confianza cero. Pregunta qué incluyen. Para unos es controlar todo acceso. Para otros, solo un recambio de la VPN.`

### M12 · confianza-cero-arcedo · s03-05 y s07-07 · «no consta», dos veces
- Suena a informe, no a alguien hablando. Tampoco se puede afirmar que no lo tenga, porque el canon solo no lo recoge.
- **s03-05:** `<calm> {nothere}Que sepamos, el Consorcio no tiene nada montado así, de modo que lo que viene es un supuesto.`
- **s07-07:** `<calm> {none}Si en Arcedo no hay ninguno, habría que montarlo.`

### M13 · sdwan-arcedo · s02-01, s02-02, s06-04, s08-01 y s10-03 · «la línea del operador» podría ser cualquiera
- **Qué falla:** la de Internet también es de un operador, y s03-03 y s03-04 lo dicen («las líneas, que son de los operadores»).
  Además, «MPLS» se suelta sin decir qué es, y la pregunta 2 ya lo usa como nombre.
- **Arreglo:** presentarlo una vez y llamarlo siempre igual, el MPLS.
- **s02-01:** `<clear> {detour}¿Por dónde va esa llamada? Primero, de la oficina a la sede central. Va por el MPLS, la línea contratada para unir las sedes. Y desde la sede sale a Internet.`
- **s02-02:** `<thoughtful> {lossy}Esa mañana, el MPLS pierde paquetes. No se ha caído. Funciona, pero mal, y en una videollamada se nota enseguida.`
- **s06-04:** `<warm> {limit}Vamos con la llamada de la vecina. Supón que al vídeo le permites perder uno de cada cien paquetes. El MPLS pierde tres. {switch}El vídeo pasa a la otra línea. Las copias, que no tienen prisa, se quedan.`
- **s08-01:** `<serious> {cut}Ahora, una avería de verdad. Una obra corta el MPLS. {remain}Queda la línea de Internet, y los equipos de borde mandan por ahí lo que cabe.`
- **s10-03:** `<clear> {encrypt}Pregunta también qué va cifrado. Lo que cruza Internet tiene que ir cifrado. Lo que va por el MPLS también puede ir así, y la protección ya no depende del camino.`

### M14 · sdwan-arcedo · s06-03 · el «jefe de reparto» confunde quién elige
- **Qué falla:** un jefe de reparto decide qué va por dónde. Pero el vídeo insiste en que elige el equipo de cada oficina
  (s06-01, s08-04, s12-02), y de eso depende la avería del controlador. La lección dice que el controlador gestiona la
  superposición y que el Edge elige el camino (`src/data/opo/op2-m4.ts`, tabla de piezas).
- **s06-03:** `<engaging> {controller}¿Y quién lleva los túneles de todas las sedes? El controlador. No elige el camino de cada llamada, eso lo hace el equipo de la oficina. Habla con cada equipo por un canal que tiene que ser seguro.`

### M15 · capa2-sara-arcedo · s12-04 y s05-05 · un cierre que no sale de lo contado
- **s12-04:** «Lo demás se decide a partir de ahí» es una sentencia, y en el primer encargo lo que decidió fue la dirección fija,
  no quién había en cada extremo. El rótulo «¿quién hay en cada extremo?» vale igual.
  `<engaging> {phrase}Antes de pedir nada, ten claro qué quieres unir, dos centros tuyos o dos administraciones. Cambia la red, y cambia a quién se la pides. {next}En la lección están las normas con su número, {endcard}y el cuestionario para comprobar lo que recuerdas.`
- **s05-05:** nadie corrige un informe viejo; lo que pasa es que se copia.
  `<calm> {old}Si copias de un informe viejo, puede que cite la Ley once de dos mil siete. Cámbialo, porque esa ley está derogada.`

### M16 · capa2-sara-arcedo · s04-07 · no se sabe qué es «la»
- **Qué falla:** «la megafonía sigue siendo común. Si solo la necesitas para la mudanza». «La» es la megafonía, y nadie la
  necesita. Además, lo que obliga a compartir red es el programa con la dirección escrita dentro (s02-03), y «ese
  programa» vuelve dos minutos después sin recordarlo.
- **s04-07:** `<firm> {plan}Pero la megafonía sigue siendo común. Si compartes red solo por aquel programa antiguo, busca con qué sustituirlo. Y pon fecha para volver a separar los dos centros.`

### M17 · remoto-arcedo · s05-03 · UDP y TCP, sin una palabra que los presente
- **Qué falla:** la escena y la pregunta 2 dependen de saber que son dos caminos distintos. Se explican en el bloque 1
  (`trama-arcedo`), así que basta con recordarlo en una frase.
- **s05-03:** `<steady> {ipsec}La VPN del Consorcio usa IPsec, como los túneles de las oficinas. Va por UDP, una de las dos formas más comunes de enviar datos por Internet. La otra es TCP. {blocked}Hay redes que bloquean todo el UDP, y el primer mensaje no pasa.`

## BAJA

- **B1 · capa2-sara · s01-02.** Los encargos no son «formas de unir redes». La promesa va en dos frases porque en una son 22 palabras.
  `<confident> {title}Son dos encargos, y cada uno pide unir redes de una forma distinta. {promise}Vas a ver cuándo compartir la red local entre dos centros y qué riesgo trae. Y después, cómo se entra en la Red SARA.`
- **B2 · capa2-sara · s06-04.** El Consorcio aparece de golpe, sin que quien ve solo este vídeo sepa qué es.
  `<warm> {cons}¿Y el Consorcio de Arcedo, el de los otros vídeos? Si se tratara como entidad local, haría lo mismo. Se lo pediría a su comunidad.`
- **B3 · mpls-sara · s07-01 y s07-03.** «Ping» sin explicar, y «sabría volver» dicho de un equipo que no se mueve.
  `<intrigued> {q3}Pero falta la mitad. La tabla de la oficina todavía no acepta las rutas de la sede. Haces un ping a la sede, un mensaje de prueba que espera respuesta. ¿Dónde se pierde?`
  `<firm> {trap-3}El PE de la sede sí sabría devolver la respuesta, porque esa ruta ya la tiene. {rule-c}Para que un ping conteste hacen falta las dos rutas, la de ida y la de vuelta.`
- **B4 · confianza-cero · s09-02.** «El servidor», cuando aquel lunes hubo dos. Los datos salieron de uno
  (`src/data/opo/supuestos/op6s2.ts:84`–`85`).
  `<steady> {flow}Con esa dirección se encontró lo demás. Más de catorce gigas habían salido de uno de los servidores hacia ella.`
- **B5 · confianza-cero · s05-05.** «Un portátil de la casa», en un vídeo sobre trabajar desde fuera, se entiende como el de tu casa.
  `<warm> {agent}En un portátil de la organización se puede instalar un programa que informe de eso. {portal}En los de la empresa, quizá no. Para ellos encaja mejor un portal, sin instalar nada, aunque del equipo se sabe menos.`
- **B6 · sdwan · s06-05.** «Las normas del tema» es hablar del temario, no del trabajo.
  `<thoughtful> {owner}Ese límite del uno por ciento es inventado para el ejemplo. Las normas de SD-WAN que hemos mirado no imponen ninguna cifra. La tienes que fijar tú.`
- **B7 · sdwan · s08-03 y s08-04.** «Se piensa menos» no se entiende, y falta quién lo confirma.
  `<intrigued> {brain}Y hay otra avería en la que casi nadie piensa. Las dos líneas van bien, pero nadie llega al controlador. ¿Qué hacen las oficinas?`
  `<thoughtful> {unknown}Quien elige el camino es el equipo de cada oficina, así que podría seguir con las reglas que ya tiene. Pero no lo des por hecho. Que el proveedor te lo confirme por escrito, y que te lo enseñe en una prueba.`
- **B8 · sdwan · s12-03.** «Otro folleto», y la voz no ha hablado de ninguno.
  `<warm> {phrase}Si el proveedor contesta a todo con un folleto, pide una prueba con tus líneas. {next}Mientras llega, {endcard}en la lección tienes el cuestionario.`

- **B9 · mpls-sara, remoto y confianza-cero · s01-02.** Cuatro de los cinco abren la promesa con «Vamos a ver». Las muestras
  aprobadas también lo usan, así que solo importa si se quiere variar. En `mpls-sara` ya no cabe en una frase.
  - **mpls-sara:** `<confident> {title}¿Llamas al operador, o el fallo es tuyo? {promise}Para saberlo hay que ver hasta dónde llega lo tuyo y cómo se separan los clientes. Y después, cómo viaja un paquete por dentro.`
  - **remoto:** `<confident> {title}Las dudas son sobre la VPN. {promise}Para contestarlas hay que saber hasta dónde protege, con qué se construye y qué tráfico lleva.`
- **B10 · confianza-cero · s05-04 y s06-02.** «Cuenta» es la de usuario en todo el vídeo, y aquí es el verbo contar. El encargo
  la cita entre las palabras que no deben cambiar de sentido.
  `<thoughtful> {identity}Para decidir no basta con saber quién eres. {posture}También importa cómo está tu equipo, por ejemplo, si tiene el cortafuegos encendido. A ese estado se le llama postura.`
  `<confident> {ok-2}Que hoy su equipo no cumple. El sí de ayer valía para ayer, y el estado del portátil también importa.`

## Lo que no hace falta tocar

- Los cinco guiones cumplen las reglas fijas de la voz: sin «:» ni «;», sin emociones repetidas seguidas y sin frases de más de
  22 palabras (hay cuatro de 21 o 22, todas en `capa2-sara`).

- Las imágenes no chocan entre sí ni con otros vídeos: guardamuebles, archivo con mostrador, mensajería y megafonía. La de
  `dhcp-arcedo` explica otra cosa, quién puede hablar.
- Los hilos se sostienen y los cierres vuelven al caso, salvo el de `capa2-sara` (M15).
- Pronunciación pendiente (no está en ningún léxico): CE, PE, RD, VPLS, EVPN, SARA, SD-WAN y, si se acepta M10, WireGuard.
