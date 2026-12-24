# Revisión de cómo suena · Identidad (ldap, bind, kerberos, defensas, nube, federacion)

Cada propuesta conserva la emoción y las marcas del segmento, salvo donde se dice. No se repiten las pronunciaciones que
las fichas ya tienen como pregunta abierta. Lo que hay que mirar en datos va al final.

## ALTA

### A1 · defensas-arcedo · s04-04 y s07-02 · tickets y Kerberos sin presentar
La voz dice «Kerberos lo mejora» y «Recuerda que el ticket de un servicio va cerrado…», pero en este vídeo nadie ha
explicado qué es Kerberos ni qué es un ticket. Quien llega directo se pierde justo en el kerberoasting, y de eso va la
pregunta 3. Los otros vídeos sí vuelven a presentar en media frase lo heredado (bind s02-03, nube s02-03). El encargo
pide presentar cada término antes de usarlo.

- s04-04: `<engaging> {mutual}Kerberos, el otro protocolo del dominio, lo mejora. Con él, el puesto puede pedir al servidor que también se identifique.`
- s07-02: `<steady> {sealed}Con Kerberos, para usar un servicio recibes un ticket, una especie de pase. Va cerrado con la clave de la cuenta de ese servicio, y esa clave sale de la contraseña.`

### A2 · defensas-arcedo · s09-04 a s09-06 · el sujeto apunta a las cuentas equivocadas
s09-04 acaba en «Las de los programas no van en ese grupo», y enseguida viene «Tampoco se delegan» y «Y tienen un límite
de tiempo». Al oído, las que no se delegan y duran cuatro horas son las de los programas, que es lo contrario. Se arregla
pasando `nosvc` al final de la escena (hay que moverla también en `requiredCues` y en el `goal`, después de `four`).

- s09-04: `<engaging> {protected}Y meter esas cuentas en el grupo de usuarios protegidos. Con ellas no se puede usar NTLM, y el equipo no guarda su contraseña.`
- s09-05: `<thoughtful> {deleg}Las cuentas de ese grupo tampoco se delegan. Delegar es dejar que un servicio actúe en tu nombre. Con una cuenta así, quien controlase ese servicio podría llegar a administrar el dominio.`
- s09-06: `<calm> {four}Y su primer ticket, el que sirve para pedir los demás, dura cuatro horas y no se renueva más allá. {nosvc}Eso sí, las cuentas de los programas no se meten en ese grupo.`

### A3 · bind-arcedo · s06-06 · parece contradecir a s06-04
s06-04 termina con el bind anónimo, «tiene que admitirlo cualquier servidor». Dos segmentos después, «el servidor debería
rechazar ese bind». Quien escucha entiende que es el mismo, y son dos: el anónimo y el que lleva nombre sin contraseña.

- s06-06: `<firm> {client}Se arregla por los dos lados. La aplicación tiene que parar una contraseña vacía antes de enviarla. {server}Y el servidor, por defecto, debería rechazar un nombre que llega sin contraseña.`

## MEDIA

### M1 · kerberos-arcedo · s02-03 y s02-07 · «tickets» antes de explicarse, en la escena más cargada
«A quien reparte los tickets…» sale antes de decir qué es un ticket (llega en s02-05). Además, s02 dura unos 93 s, la más
larga de los seis vídeos, y junta clave, centro de distribución, pulsera, dos tickets, dos candados, grupos y tres pasos.

- s02-03: `<thoughtful> {kdc}Si todo cuadra, el controlador le da un ticket, un pase cifrado. A quien reparte esos pases se le llama centro de distribución de claves.`
- s02-07: `<steady> {groups}Dentro van también los grupos de Ana, y con ellos el servidor decide qué puede leer.`

### M2 · kerberos-arcedo · s08-02 · «está registrado» y luego resulta que no
Dice que el nombre «está registrado en la cuenta con la que funciona el servicio, y en ninguna otra». Dos segmentos
después puede estar en una equivocada, y esa es la avería. Es una condición, no un hecho.

- s08-02: `<steady> {spn}En el segundo, el puesto pide el ticket con el nombre del servicio. {account}Ese nombre tiene que estar registrado en la cuenta con la que funciona el servicio, y en ninguna otra.`

### M3 · kerberos-arcedo · s01-01 y s08-05 · ayer funcionaba, y ayer cambió
El gancho dice «ayer funcionaba», y la causa es un cambio de ayer. Quien siga el hilo pensará que no puede ser ese.
Con «anoche» cuadra.

- s08-05: `<curious> {change}¿Y qué ha cambiado desde ayer? En la hoja de cambios hay una línea. Anoche, la aplicación empezó a usar una cuenta nueva.`
- `scenario` de s09-01: «Supuesto: una aplicación que solo admite Kerberos usa desde anoche una cuenta nueva. Su SPN sigue registrado en la cuenta vieja.»
- `goal` de s08: «anoche: el servicio arranca con una cuenta nueva».

### M4 · kerberos-arcedo · s04-01, s06-01 y s08-01 · los pasos se cuentan 3, 1 y 2 sin avisar
Acaban de decir «son tres pasos», y se salta al tercero, luego al primero y luego al segundo. Basta con avisar.

- s04-01: `<clear> {copy}Empecemos por el último paso, cuando Ana entra con su ticket. Va cifrado, pero alguien podría copiarlo por el camino y enviarlo después.`
- s06-01: `<clear> {find}Volvamos ahora al primer paso. Al iniciar sesión, el puesto pregunta al DNS dónde hay un controlador y lo llama por el puerto ochenta y ocho.`
- s08-01, para no repetir «Volvamos»: `<clear> {case}Y ahora, la aplicación de hoy. Todos han iniciado sesión y abren sus carpetas, así que tienen el primer ticket. {narrow}El fallo está en los otros dos pasos.`

### M5 · kerberos-arcedo · s06-03 · «Trae», «con ella», «su clave»
No se sabe quién trae, ni si «ella» es Ana, la clave o la respuesta.

- s06-03: `<thoughtful> {why}Sin esa prueba, cualquiera podría pedir una respuesta a nombre de Ana. Una parte llega cifrada con la clave de Ana, y sobre esa copia podría probar contraseñas con toda la calma.`

### M6 · nube-arcedo · s03-01 (opción a) y s03-03 · la sincronización sale antes de explicarse
La trampa de la pregunta 1 y su explicación hablan de «la sincronización», que no se presenta hasta s04-02.

- Opción a: «Falta esperar a que la GPO se copie a la nube»
- s03-03: `<firm> {trap-1}Esperar a que la directiva se copie a la nube no sirve. De casa se copian usuarios y grupos, no directivas. {rule-a}Antes de revisar la directiva, mira a qué está unido el equipo.`

### M7 · nube-arcedo · s02-06 · la conclusión no sale de lo anterior
«Para eso hay un servicio aparte… O sea, el correo se muda, pero el directorio de casa sigue haciendo falta.» Si la nube
tiene un servicio para eso, lo lógico sería deducir lo contrario.

- s02-06: `<firm> {service}El fabricante ofrece un dominio de los clásicos, pero es otro servicio. {moves}Aquí solo se muda el correo. Las nóminas y los puestos siguen con el directorio de casa.`

### M8 · nube-arcedo · s08 · pregunta de memoria
Repite la definición de s07-06 (te lleva a la página de tu organización, escribes la contraseña y vuelves) y pide el
nombre. Dándole la vuelta, hay que razonar con la diferencia entre las dos opciones.

- s08-01: `<intrigued> {q3}En tu nueva empresa usan el paso a través. Un día, la página de la nube te lleva a otra. Tiene el logotipo de la empresa y te pide la contraseña. ¿Qué haces?`
- `scenario`: «Otra organización, con PTA: un día, la página de la nube te lleva a otra con el logotipo de tu empresa, y te pide la contraseña.»
- `q`: «¿Qué haces?»
- a) «Escribirla: la contraseña la comprueba tu empresa» (trampa)
- b) «Escribirla: será la página de uno de los agentes»
- c) **«No escribirla y avisar: con PTA no sales de la página de la nube»**
- d) «Escribirla y cambiarla después, por si acaso»
- `why`: «Con PTA la contraseña se escribe en la página de la nube; ese salto no encaja»
- `trapWhy`: «La comprueba tu dominio, sí, pero tú no sales de la página de la nube»
- s08-02: `<confident> {ok-3}No la escribes y avisas. Con el paso a través, la contraseña se pone en la página de la nube. De ahí no se sale.`
- s08-03: `<firm> {trap-3}Es verdad que la comprueba tu empresa, pero lo hacen los agentes por detrás. {rule-c}Ese salto solo es normal con la federación. Y aun así, mira la dirección antes de escribir.`
- Cambia también el `goal` de s08. Falta comprobar que no repite otra pregunta (ver el final).

### M9 · nube-arcedo · s09-06 y s10-03 · la pregunta 4 no se puede razonar
Nadie ha dicho por qué el corte de la nube tiene que durar más, y la respuesta se apoya en «la regla», que nunca se
presentó. Con una frase antes, se deduce.

- s09-06: `<calm> {time}Falta decidir cuánto dura ese corte. De fábrica, el primero es de un minuto. Si la nube abre antes de que el dominio olvide los fallos, los nuevos se suman.`
- s10-03: `<firm> {trap-4}Poner quince en los dos parece lo más ordenado, pero el fabricante pide más, no lo mismo. {rule-d}Con los agentes, la nube corta antes y tarda más en abrir. Con la copia del hash, esto no hace falta.`

### M10 · federacion-arcedo · s03-02 y s11-02 · se responde con la metáfora
El encargo pide dar la respuesta con el dato. «Ya nadie le firma un volante» y «un volante firmado» dejan fuera la palabra
que hay que recordar, aserción.

- s03-02: `<confident> {ok-1}No entra, porque sin identificarse no hay una aserción nueva. Pero su cuenta sigue en la plataforma, con todo lo que tenía.`
- s11-02: `<clear> {rule-1}Con SAML, tu organización responde por ti con una aserción firmada. {rule-2}Con OAuth das un permiso concreto, y te guardas la contraseña.`

### M11 · federacion-arcedo · s03-01 · «lo intenta desde cero»
Se puede entender que se registra de nuevo, y entonces cambia la respuesta. La pantalla dice «sin sesiones abiertas».

- s03-01: `<curious> {q1}Ahora la plataforma solo deja entrar con SAML. Otra persona se va, y el viernes deshabilitan su cuenta en el proveedor de identidad. El lunes lo intenta, sin ninguna sesión abierta. ¿Qué pasa?`

### M12 · federacion-arcedo · s09-03 · «aprovisionamiento» sin explicar
Se nombra antes de contar qué hace, y vuelve en el cierre.

- s09-03: `<engaging> {scim}Para no depender de la memoria, el directorio puede avisar a la aplicación de cada novedad. Es el aprovisionamiento, y tiene su estándar. {cycle}Llega alguien y se crea su cuenta, cambia de área y se actualiza, se va y se da de baja.`

### M13 · ldap-arcedo · s02-03 · la voz nunca dice «unidad organizativa»
Todo el vídeo habla de cajones, y las preguntas enseñan «OU=» sin que nadie lo haya relacionado. «Dominio» también llega
sin una pista, y esta lección va antes que la del dominio.

- s02-03: `<warm> {tree}Las fichas van en cajones, las unidades organizativas, y unas están dentro de otras. La de Ana está en Sede, y Sede, en Personal. Por fuera está el dominio, que lo reúne todo.`

### M14 · ldap-arcedo · s08-05 y dos tarjetas · la barra cambia de sentido
En s06-04 «la barra vertical» es un signo del filtro. Aquí salen «la barra invertida», «una barra» y «la barra delante»
sin aclarar cuál. La tarjeta de s06 dice «con la barra, basta una», y la de s08, «barra y código».

- s08-05: `<steady> {filter}En un filtro, el asterisco y los paréntesis se cambian por una barra invertida y un código. {comma}En un nombre distinguido el peligro es la coma, y basta con ponerle delante la barra invertida.`
- Tarjeta de s08-05: «Filtro: \ y un código. DN: \ y el propio signo»
- Tarjeta de s06-04: «Filtro: con & se cumplen todas; con |, basta una»

### M15 · ldap-arcedo · s08-06 y s09-01 · salta de buscar a iniciar sesión
Hasta ahora era un buscador de personas. Que al iniciar sesión también se busca una ficha se explica en el vídeo siguiente.

- s08-06: `<thoughtful> {count}Y además conviene contar. Cuando alguien inicia sesión, la aplicación busca su ficha y espera una sola. Si pide dos como máximo y llegan las dos, no deja entrar a nadie.`
- s09-01, última frase: «¿Qué hace la aplicación?» («¿Qué hace?» a secas puede ser el filtro).

### M16 · bind-arcedo · s08-01 · «Entran dos» y la segunda no entra
Se contradice, y «no aparece» no dice dónde.

- s08-01: `<clear> {first}Tercera prueba, dos personas seguidas. La primera entra sin problemas. {nobody}A la segunda, la aplicación le dice que no existe.`

### M17 · bind-arcedo · s04-05 · una nota de fuentes en medio del arreglo
«Solo está en la lista oficial de puertos y en la documentación de algún fabricante» es para la ficha. Oído, no se sabe
qué hacer con eso.

- s04-05: `<steady> {ldaps}El segundo es entrar por el seiscientos treinta y seis, cifrado desde el principio. {iana}Las normas de LDAP no lo describen, pero está en la lista oficial de puertos.`

### M18 · bind-arcedo · s10-04 · cierre sentencioso que no enlaza
«Lo demás sale cuando pruebas lo que nadie te ha enseñado. Haz lo mismo con este tema» suena a que pruebes lo que no te
han enseñado del tema.

- s10-04: `<engaging> {phrase}Una demostración enseña lo que funciona. Antes de aceptar una aplicación, prueba también lo que no te enseñan. {next}Y para repasar todo esto, {endcard}tienes el cuestionario de la lección.`

### M19 · bind-arcedo s09-03 y kerberos-arcedo s10-03 · la misma moraleja
«Pregunta siempre si le pasa a una persona o a todas» y «pregunta si falla todo o solo una cosa». En kerberos es el hilo
del caso, y ahí se queda. En bind basta con el dato.

- bind s09-03: `<firm> {trap-4}La cuenta de consulta funciona, porque con ella se encontró a Ana. {rule-d}Además, si fallara esa cuenta, no entraría nadie, y aquí solo falla Ana.`

### M20 · defensas-arcedo · s05-01 y s05-02 · «la respuesta de una técnica»
En un vídeo de ataques, «una técnica» se oye como una técnica de ataque. Y «él» queda lejos.

- s05-01: `<curious> {q2}Un intruso recoge la respuesta de una compañera. La pasa a un controlador, por una conexión cifrada que ha abierto el propio intruso. El controlador exige el enlace de canal. ¿Qué ocurre?`
- s05-02: `<confident> {ok-2}La rechaza. Esa respuesta va unida a la conexión de tu compañera, y ha llegado por la del intruso.`
- `scenario`: donde dice «de una técnica», «de una compañera».

### M21 · defensas-arcedo · s06-01 · se entiende al revés
«Ha retirado la versión uno de sus sistemas más nuevos» suena a la primera versión de esos sistemas, no a la de NTLM.

- s06-01: `<curious> {switch}¿Y por qué no apagar NTLM y ya está? {states}El fabricante va por ese camino. Sus sistemas más nuevos ya no traen la versión uno. Las demás funcionan, pero ya no las desarrolla.`

### M22 · defensas-arcedo · s10-03 · corrige diez horas que nadie ha dicho
La voz habla de «las diez horas» como si ya hubieran salido, pero solo están en la opción de la pantalla. El encargo pide
decir antes cuál es la falsa.

- s10-03: `<firm> {trap-4}No es una avería. El ticket de las demás cuentas dura diez horas con los ajustes de fábrica, y el suyo, cuatro. {gain}Molesta un poco, pero si se lo roban, también caduca antes.`

### M23 · defensas-arcedo · s11-01 · la escena se suelta del caso
Es el vídeo con más conceptos, y el controlador llega sin relación con el puesto infectado.

- s11-01: `<serious> {dc}¿Y si desde aquel puesto hubieran llegado a un controlador? Allí está la clave que cierra el primer ticket de todo el mundo. {forged}Quien la tenga puede fabricarse uno a su gusto.`

## BAJA

- **B1 · nube s01-02 y federacion s01-02.** La misma aclaración casi con las mismas palabras, y se parece a la de
  `mfa-arcedo`. En nube, además, se puede oír que el Consorcio no tiene correo.
  nube s01-02: `<confident> {title}Es un supuesto, porque hoy ese correo no está allí, ni las cuentas tampoco. {promise}Vamos a ver qué directorio hay en la nube y quién comprueba la contraseña. Y qué pasa si alguien prueba claves desde fuera.`
- **B2 · nube s09-04.** «Umbral» no se ha explicado.
  `<engaging> {lower}La nube tiene que cortar antes. El fabricante pide que el dominio aguante, como poco, el doble o el triple de fallos que la nube. {five}Con diez en casa, en la nube pones cinco.`
- **B3 · nube s07-07.** «Tiene el suyo» no se entiende.
  `<calm> {adfs}El fabricante tiene un sistema para hacerlo, pero aconseja ir dejándolo.`
- **B4 · nube s05-02 y s05-03.** Al hash se le llama «código», y en `defensas`, «resumen». Mejor una sola palabra.
  s05-02: `<steady> {hash}Tu directorio guarda su hash, que es un resumen calculado a partir de ella. Está pensado para que del resumen no se saque la contraseña.`
  En s05-03, «ni siquiera ese resumen».
- **B5 · federacion s04-03.** «Token» llega sin explicar. Última frase: «Si aceptas, le da un token de acceso, un pase que no lleva tu contraseña.»
- **B6 · federacion s11-04.** Es el molde «Cuando X, haz Y» que el encargo pide evitar.
  `<engaging> {phrase}Antes de contratar una aplicación nueva, que te expliquen cómo se entra y también cómo se sale. {next}Tienes más casos {endcard}en el cuestionario de la lección.`
- **B7 · bind s05-03.** Sin comillas, «no te vale cifrar si se puede» no se sigue. Desde `rule-b`: «Así que la opción de cifrar solo si se puede no te vale. Pide que sea obligatorio.»
- **B8 · bind s09-01.** Ana no ha salido antes en la voz de este vídeo. Primera frase: «Repites las pruebas con más gente, y hay una persona, Ana, que no puede entrar.»
- **B9 · kerberos s01-02.** «Esas entradas» choca con la entrada de LDAP y con la del festival.
  `<confident> {title}De comprobar quién entra se encarga Kerberos, y va por pasos. {promise}Veremos cómo se entra una sola vez, qué avería da cada paso y cuál es la de hoy.`
- **B10 · kerberos s04-03 y s04-04.** «No la había visto» parece hablar de la hora, y hasta aquí lo copiado era el ticket, no la nota.
  s04-03, desde `fresh`: «Si la hora es de ahora y esa nota es nueva, deja pasar.»
  s04-04: `<serious> {thief}Si alguien reenvía el ticket con la misma nota, el servidor ve que ya está usada y la rechaza. {nokey}Y no puede escribir otra, porque le falta la clave.`
- **B11 · kerberos s07-03.** «Por los dos», ¿qué dos? Desde `rule-c`: «Abre el ochenta y ocho por UDP y por TCP. El cuatrocientos sesenta y cuatro es aparte, para cambiar la contraseña.»
- **B12 · defensas s03-03.** Lo que se comparte es la contraseña, no la cuenta: «pero el robo afecta a todos los que comparten esa contraseña».
- **B13 · defensas s04-05.** «Cifradas con un controlador» se entiende mal.
  `<steady> {cbt}Y cuando la conexión con un controlador va cifrada, se puede exigir algo más, el enlace de canal. Une tu respuesta a la conexión en la que la diste.`
- **B14 · defensas s12-03.** «Para repasarlas» parece hablar de las cuentas. Desde `next`: «Y si quieres repasar, tienes las preguntas de la lección.»
- **B15 · ldap s10-04.** En el cuestionario hay preguntas, no respuestas, y «Mientras» cierra también `kerberos`. Desde `endcard`: «Lo de hoy puedes repasarlo con el cuestionario de la lección.»

## Para la revisión de datos (sin resolver aquí)

- nube s02: la tarjeta dice «sin OU, GPO, LDAP ni Kerberos», y la voz no nombra Kerberos.
- nube s08 (M8): comprobar que no repite un `check`, el quiz, el banco ni la pregunta de phishing de `mfa-arcedo`.
- nube s09-06 (M9): que los fallos nuevos se sumen lo deduzco del contador del dominio (a cero tras 15 minutos sin fallos). Confirmarlo y apuntarlo en la ficha.
- kerberos (M3): cambiar «ayer» por «anoche» también en la ficha.
