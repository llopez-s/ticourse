import type { Module } from '../../lib/types';

// ---------------------------------------------------------------------------
// OP4M4 — Comprobaciones de salud: activas y pasivas, niveles, umbrales,
// drenaje, todos caídos, comprobaciones que mienten y BFD
// Fuente única: docs/superpowers/sources/2026-11-27-op4-fuentes.md
// (§1 RFC 9110, §7 BFD, §9.1–§9.2 HAProxy 3.4, §11 NGINX, §12 AWS ELB, §17, §18)
// Escenario: docs/superpowers/canon/arcedo.md §7d
// ---------------------------------------------------------------------------
export const OP4_M4: Module = {
  id: 'op4m4',
  sectionId: 'op4',
  title: 'Comprobaciones de salud',
  minutes: 25,
  objectives: [
    'Distinguir las comprobaciones de salud activas de las pasivas y las de nivel L3, L4 y L7, y decir qué fallo ve y qué fallo no ve cada una',
    'Calcular, con los valores por defecto de un fabricante concreto (HAProxy 3.4, AWS ALB), cuánto tarda un miembro caído en salir del grupo y cuánto en volver, y explicar el papel de los umbrales frente al flapping',
    'Retirar un miembro sin cortar a sus usuarios con el drenaje de conexiones, y separar los estados de HAProxy drain y maint y el retraso de baja de AWS',
    'Contrastar qué hace un balanceador cuando caen todos los miembros: el 503 de HAProxy frente al fail open del ALB de AWS',
    'Reconocer las comprobaciones que mienten y diseñar un punto de salud con sentido, aplicado a los grupos www y sede del Consorcio',
  ],
  blocks: [
    {
      t: 'p',
      md: 'Un balanceador reparte peticiones entre los miembros de un grupo (*pool*), como se vio en la lección de capa 4. Pero repartir solo tiene sentido si sabe **qué miembros pueden atender**: mandar un tercio de los usuarios a un servidor apagado es peor que no tener balanceador. Para saberlo hace **comprobaciones de salud** (*health checks*): pregunta a cada miembro, cada cierto tiempo, si está bien, y lo saca del reparto cuando deja de estarlo. Parece sencillo, y casi todo lo interesante está en los detalles: **qué** se pregunta, **cada cuánto**, **cuántos fallos** hacen falta para dar a alguien por muerto y qué pasa cuando la respuesta engaña. Un aviso antes de empezar: las comprobaciones de salud **no están normalizadas**. No hay RFC que fije intervalos ni umbrales; cada cifra de esta lección es un **valor del fabricante**, con el fabricante y la versión al lado.',
    },
    { t: 'h', text: 'Activas y pasivas' },
    {
      t: 'p',
      md: 'Una comprobación **activa** la genera el propio balanceador: abre una conexión o envía una petición de prueba a cada miembro, haya clientes o no. Una comprobación **pasiva** no envía nada: **observa el tráfico real** de los clientes y, si un miembro empieza a fallar (no acepta conexiones, devuelve errores, no contesta a tiempo), lo aparta. La activa detecta un miembro roto **antes** de que le llegue un usuario; la pasiva lo detecta **porque** le ha llegado, y algún usuario se lleva el error. A cambio, la pasiva ve exactamente lo que ven los clientes y no carga los servidores con peticiones de prueba. Los fabricantes las combinan de forma distinta, y es fácil equivocarse: la versión libre de NGINX **solo** tiene comprobaciones pasivas; la activa, la directiva `health_check`, es de NGINX Plus. Y AWS, en sus balanceadores **ALB** (*Application Load Balancer*, que trabaja en capa 7) y **NLB** (*Network Load Balancer*, en capa 4), hace comprobaciones activas.',
    },
    {
      t: 'table',
      headers: ['Fabricante', 'Activa', 'Pasiva', 'Valores por defecto (valor del fabricante)'],
      rows: [
        ['**HAProxy 3.4**', '`check` en cada servidor; sin `check`, el servidor se da **siempre por disponible**', '`observe layer4` o `observe layer7`: desactivada por defecto y exige `check`', '`inter` 2000 ms, `fall` 3, `rise` 2; `error-limit` 10 errores seguidos y `on-error fail-check`'],
        ['**NGINX** (libre)', 'No la tiene', 'Integrada: `max_fails` y `fail_timeout` en cada servidor del `upstream`', '`max_fails` **1**, `fail_timeout` **10 s**: un fallo en 10 s y el servidor queda 10 s como no disponible; luego se le prueba con peticiones reales'],
        ['**NGINX Plus**', '`health_check` (módulo `ngx_http_upstream_hc_module`)', 'La misma de la versión libre', '`interval` 5 s, `fails` 1, `passes` 1, `uri` /; falla todo lo que no sea 2xx o 3xx'],
        ['**AWS** (ALB y NLB)', 'Comprobaciones del grupo de destinos (*target group*)', 'La documentación del NLB las menciona (no se usan con persistencia); no se detallan aquí', 'Ver la tabla de umbrales más abajo'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'Una organización publica una aplicación detrás de NGINX en su versión libre, sin directivas especiales. Uno de los servidores se cuelga. ¿Cómo se entera NGINX?',
        choices: [
          'Por una comprobación activa que envía cada 5 segundos una petición a / y espera un 2xx o 3xx',
          'Por una comprobación ICMP que la versión libre trae activada por defecto',
          'No se entera nunca: sin health_check no hay ninguna comprobación y le sigue mandando tráfico',
          'Por la comprobación pasiva: cuando falla una petición real, lo aparta durante fail_timeout',
        ],
        answer: 3,
        explain:
          'La versión libre de NGINX solo tiene la comprobación pasiva integrada: con los valores por defecto, max_fails 1 y fail_timeout 10 s, el primer fallo de una petición real deja el servidor fuera 10 s, y después se le vuelve a probar con tráfico de clientes. La comprobación activa cada 5 segundos a / es health_check, que tiene esos valores (5 s y /) pero es de NGINX Plus. Que no haya comprobación activa no significa que no haya ninguna.',
      },
    },
    { t: 'h', text: 'Niveles: L3, L4 y L7' },
    {
      t: 'p',
      md: 'La segunda pregunta es **qué** se comprueba, y cada nivel ve un poco más que el anterior. Una comprobación de **capa 3** con ICMP (*Internet Control Message Protocol*), es decir, un *ping*, solo dice que el equipo responde en la red: el sistema operativo contesta aunque la aplicación esté parada. Ninguno de los fabricantes de esta lección la documenta como método de comprobación (HAProxy y AWS comprueban por TCP o HTTP; NGINX, por HTTP), así que aquí queda como concepto. Una comprobación de **capa 4** abre una **conexión TCP** al puerto del servicio: si el saludo se completa, hay un proceso escuchando. Es lo que hace HAProxy con un `check` a secas: «disponible» significa que la conexión se puede **establecer** (TCP, o TLS si se añade `check-ssl`). Es también la comprobación por defecto del NLB de AWS. Una comprobación de **capa 7** va más allá: envía una **petición HTTP** y mira el **código de estado** y, si se pide, el **contenido** de la respuesta. En HAProxy se activa con `option httpchk`, que por defecto envía **OPTIONS /** en **HTTP/1.0** y sin cabecera `Host`, y da por buenas las respuestas **2xx y 3xx**; con `http-check expect` se puede exigir un código concreto (`status`, `rstatus`), una cabecera (`hdr`, `fhdr`) o un texto en el cuerpo (`string`, `rstring`), y cualquiera de esas condiciones se puede negar con `!`. El ALB de AWS comprueba por defecto con **GET /** y solo acepta **200**.',
    },
    {
      t: 'table',
      headers: ['Nivel', 'Qué hace', 'Qué demuestra', 'Qué no ve'],
      rows: [
        ['**L3** (ICMP)', 'Envía un eco y espera la respuesta', 'Que el equipo está encendido y alcanzable', 'Que el servicio escuche; que la aplicación funcione'],
        ['**L4** (TCP)', 'Abre una conexión al puerto del servicio', 'Que hay un proceso aceptando conexiones en ese puerto', 'Que la aplicación responda bien: un servidor web que devuelve **500** a todo sigue aceptando conexiones'],
        ['**L7** (HTTP)', 'Envía una petición y comprueba código y, opcionalmente, contenido', 'Que la aplicación contesta lo esperado a esa petición', 'Lo que esa petición concreta no toque: si la URL no usa la base de datos, una base de datos caída pasa inadvertida'],
      ],
    },
    {
      t: 'check',
      q: {
        q: 'En un balanceador, un grupo se comprueba solo con ping. El servicio web de uno de los miembros se detiene, pero el sistema operativo sigue en marcha. ¿Qué pasa?',
        choices: [
          'El balanceador saca al miembro enseguida, porque el ping falla',
          'Sigue en el reparto: el ping solo prueba que el equipo responde, no el servicio',
          'El balanceador lo saca tras tres ping fallidos, porque el umbral fall vale 3 por defecto',
          'El miembro sale del reparto porque la comprobación ICMP mira también el puerto 80',
        ],
        answer: 1,
        explain:
          'Una comprobación de capa 3 solo ve que el equipo contesta en la red, y el sistema operativo sigue contestando al eco aunque el servicio esté parado: el miembro recibe peticiones que fallarán. Sacarlo tras tres ping fallidos mezcla un valor de HAProxy, fall 3, que cuenta comprobaciones fallidas, con una comprobación que aquí no falla. ICMP no tiene puertos.',
      },
    },
    { t: 'h', text: 'Intervalo, umbrales y la cuenta del tiempo' },
    {
      t: 'p',
      md: 'Toda comprobación activa tiene cuatro mandos. El **intervalo** dice cada cuánto se comprueba. El ***timeout*** dice cuánto se espera una respuesta antes de dar la comprobación por fallida. El **umbral de bajada** dice cuántos fallos **seguidos** hacen falta para sacar a un miembro, y el **umbral de subida**, cuántos aciertos seguidos para volver a meterlo. En HAProxy son `inter`, `timeout check` (si no se fija, el propio `inter` hace de *timeout*), `fall` y `rise`; en AWS, *interval*, *timeout*, *unhealthy threshold* y *healthy threshold*. Que haga falta **más de un** fallo evita sacar a un miembro por una petición perdida; que la subida pida varios aciertos evita meter a uno que todavía no está estable. Lo que cambia de un fabricante a otro son los números, y cambian mucho.',
    },
    {
      t: 'table',
      headers: ['Fabricante (valor del fabricante)', 'Intervalo', 'Timeout', 'Para salir', 'Para volver', 'Qué vale como bueno'],
      rows: [
        ['**HAProxy 3.4** (`check`)', '2 s (`inter`)', 'El propio `inter`, si no hay `timeout check`', '3 fallos (`fall`)', '2 aciertos (`rise`)', 'TCP: conectar; con `httpchk`: 2xx y 3xx'],
        ['**NGINX Plus** (`health_check`)', '5 s', '—', '1 (`fails`)', '1 (`passes`)', '2xx y 3xx'],
        ['**NGINX** libre (pasiva)', '—', '—', '1 fallo en 10 s (`max_fails`, `fail_timeout`)', 'Tras 10 s se le prueba con tráfico real', 'Lo que decida `proxy_next_upstream`'],
        ['**AWS ALB**', '30 s (de 5 a 300)', '5 s (de 2 a 120)', '2 (*unhealthy*)', '5 (*healthy*)', '200 (configurable de 200 a 499)'],
        ['**AWS NLB**', '30 s (de 5 a 300)', '10 s en TCP y HTTPS; 6 s en HTTP', '2', '5', 'TCP: conectar; HTTP: 200–399'],
      ],
    },
    {
      t: 'code',
      lang: 'text',
      title: 'Cuánto tarda un miembro caído en salir y en volver (aritmética con valores por defecto)',
      text: `HAProxy 3.4 (valores del fabricante): inter = 2 s, fall = 3, rise = 2
(fastinter y downinter no fijados: valen lo mismo que inter)

Salida. El servidor cae justo después de una comprobación buena:
  t = 0 s   última comprobación buena; el servidor cae
  t = 2 s   1.er fallo
  t = 4 s   2.º fallo
  t = 6 s   3.er fallo  -> DOWN, sale del reparto
  Peor caso, contando solo intervalos: fall x inter = 3 x 2 s = 6 s
  Si cae justo antes de una comprobación: (fall - 1) x inter = 2 x 2 s = 4 s
  Si el servidor no contesta (en vez de rechazar la conexión), cada comprobación
  tiene que agotar su timeout antes de fallar, y la cuenta puede alargarse.

Vuelta. El servidor se recupera:
  rise x inter = 2 x 2 s = 4 s como máximo, contando solo intervalos

AWS ALB (valores del fabricante): intervalo 30 s, 2 fallos, 5 aciertos
  Salida:  2 x 30 s =  60 s
  Vuelta:  5 x 30 s = 150 s (2 min 30 s)

Mientras tanto, las peticiones que el reparto envía al miembro caído fallan.`,
    },
    {
      t: 'p',
      md: 'La cuenta enseña el compromiso. Bajar el intervalo o el umbral de bajada saca antes al miembro roto, pero multiplica las comprobaciones y hace más fácil que un fallo pasajero lo deje fuera. Lo peor es el ***flapping***: un miembro sobrecargado que contesta a veces a tiempo y a veces no **entra y sale** del grupo una y otra vez, y cada vez que vuelve recibe de golpe su parte de la carga, se vuelve a saturar y vuelve a caer. Los umbrales son la defensa: con `fall` 3 un fallo suelto no saca a nadie, y un `rise` más alto exige más tiempo bueno antes de volver. HAProxy añade dos ayudas: `fastinter`, un intervalo distinto mientras el servidor está **en transición** (bajando o subiendo), y `slowstart`, que al volver de un fallo sube el peso y el `maxconn` del servidor de forma **lineal, de 0 a 100 %**, durante el tiempo que se indique, en lugar de darle toda su parte en el primer segundo.',
    },
    {
      t: 'check',
      q: {
        q: 'Un servidor de un grupo de HAProxy 3.4 con los valores por defecto de inter, fall y rise se recupera tras una avería. Contando solo los intervalos, ¿cuánto tarda como máximo en volver al reparto?',
        choices: [
          'Unos 4 segundos: 2 comprobaciones correctas seguidas cada 2 segundos',
          'Unos 6 segundos: 3 comprobaciones correctas seguidas cada 2 segundos',
          'Unos 150 segundos: 5 comprobaciones correctas cada 30 segundos',
          'Vuelve en cuanto pasa la primera comprobación correcta',
        ],
        answer: 0,
        explain:
          'Para volver cuenta rise, que en HAProxy 3.4 vale 2 por defecto, con inter de 2000 ms: 2 × 2 s = 4 s. Los 6 segundos vienen de usar fall, que es el umbral para salir, no para volver. Los 150 s son la vuelta con los valores por defecto del ALB de AWS, otro fabricante. Y volver con un solo acierto es justo lo que el umbral de subida evita.',
      },
    },
    { t: 'h', text: 'Drenaje de conexiones y estados administrativos' },
    {
      t: 'p',
      md: 'Hasta aquí, el balanceador saca a un miembro porque **falla**. Pero a menudo es el administrador quien quiere sacarlo, para actualizarlo o reiniciarlo, y entonces no conviene cortar de golpe a los usuarios que están trabajando con él. Para eso está el **drenaje de conexiones** (*connection draining*): el miembro deja de recibir clientes nuevos, pero se le deja terminar lo que tiene en curso. HAProxy lo ofrece como estado administrativo, que se cambia desde su interfaz de gestión con `set server <backend>/<server> state ready | drain | maint`. En **drain**, el servidor sale del reparto, **se sigue comprobando** y **sigue aceptando conexiones persistentes nuevas**, es decir, las de clientes que la persistencia ya ata a él. En **maint**, no recibe tráfico **ni comprobaciones**: es el estado para trabajar en la máquina. Hay otras dos formas de llegar a lo mismo en HAProxy: poner el peso a **0** (no recibe reparto, sí conexiones persistentes) y `http-check disable-on-404`, con la que el propio servidor pide salir respondiendo **404** a la comprobación y queda en el estado «NOLB», atendiendo solo a sus conexiones persistentes. En AWS, dar de baja un destino lo pasa al estado `draining` durante el **retraso de baja** (*deregistration delay*), que por defecto es de **300 s** (si no le quedan peticiones en curso, la baja termina antes).',
    },
    {
      t: 'table',
      headers: ['Estado o mecanismo (valor del fabricante)', '¿Recibe reparto nuevo?', '¿Atiende a sus clientes persistentes?', '¿Se comprueba?'],
      rows: [
        ['HAProxy **ready**', 'Sí', 'Sí', 'Sí'],
        ['HAProxy **drain**', 'No', 'Sí, incluidas conexiones persistentes nuevas', 'Sí'],
        ['HAProxy **maint**', 'No', 'No', 'No'],
        ['HAProxy peso **0**', 'No', 'Sí', 'Sí (si tiene `check`)'],
        ['HAProxy **NOLB** (respuesta 404 con `disable-on-404`)', 'No', 'Sí', 'Sí: es la propia comprobación la que lo pone ahí'],
        ['AWS **draining** (retraso de baja, *deregistration delay*)', 'No: AWS deja de enviarle peticiones', 'No: deja terminar las peticiones en curso (300 s por defecto), pero una petición nueva con *cookie* de ese destino va a otro destino sano (al revés que el drain de HAProxy)', '—'],
      ],
    },
    {
      t: 'p',
      md: 'La relación con la **persistencia** de la lección anterior es directa. Si la aplicación guarda la sesión **en la memoria de cada servidor**, sacar a un miembro con **maint** tira la sesión de todos sus usuarios; con **drain**, los que ya tenían *cookie* de ese servidor siguen llegando a él hasta que terminan, y los nuevos van a los demás. El precio es que el drenaje dura lo que duren esas sesiones: si la *cookie* insertada es de sesión (en HAProxy, `cookie <name> insert` crea una *cookie* que no se guarda en disco), hay que esperar a que los usuarios cierren el navegador o a que la aplicación caduque su sesión, y en algún momento decidir pasar a **maint**. Cuando el servidor vuelve, pasa a **ready** y, si hay `slowstart`, recupera su parte poco a poco. Si un servidor **cae** en vez de retirarse, no hay drenaje posible: las sesiones que vivían en su memoria se pierden igual.',
    },
    {
      t: 'check',
      q: {
        q: 'En un grupo de HAProxy con persistencia por cookie y sesiones guardadas en la memoria de cada servidor, hay que reiniciar uno de los dos servidores a media mañana sin que nadie pierda lo que está haciendo. ¿Qué secuencia es la correcta?',
        choices: [
          'Ponerlo en maint, reiniciarlo y ponerlo en ready, porque maint ya conserva las sesiones',
          'Apagarlo y dejar que la comprobación de salud lo saque tras tres fallos, sin tocar su estado',
          'Ponerlo en drain, esperar a que acaben sus sesiones, pasarlo a maint, reiniciarlo y volver a ready',
          'Ponerlo en drain y reiniciarlo enseguida, porque drain ya protege las sesiones de sus usuarios',
        ],
        answer: 2,
        explain:
          'En drain el servidor deja de recibir usuarios nuevos pero sigue atendiendo a los que la persistencia ata a él; cuando terminan, maint lo deja sin tráfico ni comprobaciones para trabajar, y ready lo devuelve. Pasar directamente a maint, o apagarlo, corta a los usuarios cuya sesión vive en su memoria. Y drenar no sirve de nada si se reinicia antes de que las sesiones acaben.',
      },
    },
    { t: 'h', text: 'Cuando caen todos' },
    {
      t: 'p',
      md: 'Queda el caso extremo: **todos** los miembros fallan la comprobación. Los fabricantes no se ponen de acuerdo, y la diferencia importa. HAProxy, si tiene servidores de reserva (`backup`), recurre primero a ellos: solo se usan cuando no queda ningún servidor normal, y por defecto solo el **primero** que esté operativo. Si tampoco hay reserva, HAProxy responde **503** cuando no hay ningún servidor disponible para atender la petición. El ALB de AWS hace lo contrario: si todos los destinos fallan, **«falla abierto»** (*fail open*) y reparte entre **todos**, como si estuvieran sanos. La documentación solo describe el comportamiento, pero cada uno tiene su lectura: con el 503, el usuario recibe un error claro en vez de ir a un servidor que se cree roto; con el *fail open*, si todos fallan a la vez y lo que falla es la comprobación y no los servidores, el servicio sigue funcionando. Ninguna de las dos es «la de los balanceadores»: hay que saber cuál tiene el equipo propio.',
    },
    {
      t: 'p',
      md: 'El código 503 sí está normalizado. La RFC 9110 (§15.6.4) define **503 Service Unavailable** como la respuesta de un servidor que no puede atender **ahora** por sobrecarga temporal o mantenimiento programado, y dice que **puede** (*MAY*) acompañarla de **`Retry-After`** (§10.2.3), con una fecha o un número de segundos: `Retry-After: 120` pide esperar 2 minutos. Que el balanceador añada esa cabecera depende de su configuración. No hay que confundir el 503 con sus vecinos, que también salen del balanceador: **502 Bad Gateway** es que el servidor de dentro dio una respuesta **no válida** (en HAProxy, vacía, no válida o incompleta) y **504 Gateway Timeout**, que **no respondió a tiempo**.',
    },
    { t: 'h', text: 'Comprobaciones que mienten' },
    {
      t: 'p',
      md: 'Una comprobación de salud solo vale lo que vale la pregunta que hace. Hay varias formas clásicas de que diga «todo bien» cuando no lo está. La primera, la **comprobación TCP con la aplicación rota**: el servidor web acepta la conexión, porque el proceso sigue vivo, pero devuelve **500** a todas las peticiones; un `check` a secas de HAProxy, que solo mira si la conexión se establece, lo mantiene en el reparto. La segunda, la **petición que no toca nada**: el `OPTIONS /` por defecto de `option httpchk` lo puede contestar el servidor web sin llegar a la aplicación. La tercera, los **códigos que se aceptan sin mirar**: como `httpchk` da por buenos los 3xx, un servidor que redirige todas las peticiones a una página de error o de acceso sigue «sano». La cuarta es la más traicionera, porque la escribe el propio equipo: un **punto de salud que siempre dice 200**, por ejemplo un `/salud` que devuelve un texto fijo sin comprobar nada, de modo que la base de datos puede estar caída y el balanceador seguirá mandando usuarios a un servidor que no puede atenderlos.',
    },
    {
      t: 'p',
      md: 'Un punto de salud con sentido responde con **200 solo si el servidor puede atender de verdad** una petición normal, y con otro código si no. En la práctica eso significa comprobar lo que el servidor necesita y es **suyo**: que la aplicación está cargada, que tiene conexión con su base de datos, que le queda espacio para sesiones. Conviene que sea **barato**, porque se va a llamar cada pocos segundos desde el balanceador, y que no exija iniciar sesión. Y hay que pensar en una trampa del otro lado: si el punto de salud comprueba algo **común a todos** los miembros, como una base de datos compartida, cuando ese algo cae **todos** los miembros suspenden a la vez, y se entra en el caso anterior: 503 para todo el mundo en HAProxy, o reparto a ciegas en un ALB. A veces eso es lo correcto, porque sin base de datos no hay servicio; otras veces se prefiere que el punto de salud mire solo lo que distingue a un miembro de otro y vigilar lo común por otra vía. En el lado del balanceador, una comprobación L7 se afina pidiendo el **código exacto** (`http-check expect status 200` en HAProxy) o un **texto** del cuerpo que solo aparezca cuando todo va bien. Y las comprobaciones pasivas ayudan a cazar lo que la activa no ve: en HAProxy, `observe layer7` da por buenos los códigos 100–499, 501 y 505, así que una racha de 500 reales cuenta como errores.',
    },
    {
      t: 'check',
      q: {
        q: 'Un equipo de desarrollo publica un /salud que devuelve siempre «OK» con código 200, sin comprobar nada más. Una noche la aplicación de un servidor pierde la conexión con la base de datos y empieza a dar errores a los usuarios. ¿Qué hace el balanceador, que comprueba GET /salud esperando un 200?',
        choices: [
          'Lo saca del reparto, porque al ser de capa 7 la comprobación ve la aplicación entera',
          'Lo deja en el reparto: /salud no mira la base de datos y sigue devolviendo 200',
          'Lo saca, porque las comprobaciones HTTP detectan cualquier error 500 del servidor',
          'Lo pasa a drain automáticamente hasta que la base de datos vuelve a responder',
        ],
        answer: 1,
        explain:
          'Una comprobación de capa 7 solo ve lo que toca la petición que hace: si /salud contesta 200 sin mirar la base de datos, el balanceador no tiene forma de saber que el servidor no puede atender. Ser L7 no basta; lo que cuenta es qué comprueba esa URL. Los 500 de las peticiones de los usuarios solo los vería una comprobación pasiva, y el estado drain lo pone el administrador, no la comprobación.',
      },
    },
    {
      t: 'callout',
      kind: 'example',
      title: 'En el Consorcio de Arcedo: las comprobaciones de www y sede',
      md: 'La pareja de balanceadores del CPD, el **ADC** (*Application Delivery Controller*, controlador de entrega de aplicaciones) ADC1 `10.20.72.71` y ADC2 `10.20.72.72`, funciona en activo-pasivo con la IP virtual (VIP) `10.20.72.70`, y detrás del puerto 443 hay dos grupos. El grupo **`www`**, WEB1 `10.20.72.81` y WEB2 `10.20.72.82` en el puerto 80, se comprueba con una **petición HTTP a `/` que espera un `200`**. El grupo **`sede`**, SEDE1 `10.20.72.91` y SEDE2 `10.20.72.92` en el puerto 443, con TLS recifrado hacia los servidores, se comprueba con **`GET /salud` esperando un `200`**, así que la comprobación también tiene que ir por TLS. Las dos son de capa 7 y piden un código exacto, no «cualquier 2xx o 3xx». Los intervalos y los umbrales los pone el Consorcio en su ADC: en el grupo `sede`, 2 s, 3 fallos para salir y 2 aciertos para volver, copiados de los valores por defecto de HAProxy 3.4 (valor del fabricante); los de `www` no se fijan. Tres consecuencias de diseño. Primera: si un día la portada de `www` pasa a **redirigir** (un 301 o un 302), una comprobación que espera 200 suspenderá a WEB1 y WEB2 a la vez y el grupo se quedará vacío; hay que comprobar una URL que conteste 200 directamente. Segunda: `/salud` en SEDE1 y SEDE2 solo es útil si comprueba de verdad que la sede puede atender (aplicación y base de datos), y si la base de datos es común, su caída vaciará el grupo entero. Tercera: la sede guarda la sesión en la memoria de cada servidor y usa persistencia por *cookie* que inserta el ADC, así que para actualizar SEDE1 se **drena** primero y solo se pasa a mantenimiento cuando sus usuarios han terminado.',
    },
    {
      t: 'check',
      q: {
        q: 'En el Consorcio, el grupo www se comprueba con una petición HTTP a / que espera exactamente un 200. Se publica en WEB1 y WEB2 una versión nueva de la web en la que / responde con una redirección 301 a /inicio. ¿Qué pasa con el grupo?',
        choices: [
          'Nada: una redirección es una respuesta correcta y la comprobación la acepta como sana',
          'Solo cae el servidor en el que se publicó primero la versión nueva; el otro sigue en el grupo',
          'El ADC pasa a comprobar /inicio automáticamente, siguiendo la redirección',
          'Los dos suspenden la comprobación y el grupo se queda sin miembros sanos, aunque funcionen',
        ],
        answer: 3,
        explain:
          'La comprobación del Consorcio pide un 200 exacto; un 301 no lo es, así que en cuanto la versión nueva esté en los dos servidores ambos suspenden, y el grupo se vacía por una comprobación mal elegida, no por una avería. Dar la redirección por buena sería acertado con el criterio por defecto de option httpchk de HAProxy, que acepta 2xx y 3xx, pero aquí se espera un código concreto. Ningún balanceador sigue la redirección por su cuenta para cambiar la URL de la comprobación.',
      },
    },
    { t: 'h', text: 'BFD: otra cosa que también vigila' },
    {
      t: 'p',
      md: 'En redes aparece a veces **BFD** (*Bidirectional Forwarding Detection*, detección bidireccional de reenvío), y conviene saber qué es para no confundirlo con una comprobación de salud. La RFC 5880 lo define como un mecanismo para detectar **en poco tiempo y con poca carga** los fallos del **camino de reenvío** entre dos equipos **adyacentes**, en cualquier medio y capa; su motivo es que los mensajes de saludo de los protocolos de encaminamiento no bajan de un segundo. En su modo **asíncrono**, cada extremo envía paquetes periódicos y, si faltan varios seguidos, da la sesión por caída; el **tiempo de detección** es el multiplicador que anuncia el otro extremo (`Detect Mult`) por el intervalo de transmisión acordado. La RFC 5881 lo lleva sobre IPv4 e IPv6 a un salto, con el puerto UDP **3784** para los paquetes de control. Lo que BFD responde es «¿puedo seguir reenviando hacia ese vecino?», no «¿la web contesta?»: un servidor con la aplicación rota tiene el camino de red en perfecto estado.',
    },
    {
      t: 'links',
      title: 'Lo que se explica en otras lecciones',
      items: [
        { label: 'Alta disponibilidad: activo-pasivo, latido, conmutación y vuelta (lección op4m1)', href: '/learn/op4m1' },
        { label: 'Balanceo en capa 4: VIP, grupos, miembros y algoritmos (lección op4m2)', href: '/learn/op4m2' },
        { label: 'Balanceo en capa 7 y persistencia de sesión por cookie (lección op4m3)', href: '/learn/op4m3' },
        { label: 'VRRP y sus temporizadores: cómo detecta un encaminador de respaldo que el activo ha caído (lección op1m4)', href: '/learn/op1m4' },
      ],
    },
    {
      t: 'callout',
      kind: 'exam',
      title: 'Lo que más se confunde',
      md: '**Nada de esto está normalizado:** cada intervalo y cada umbral es de un fabricante concreto, en una versión concreta; una cifra sin su fabricante no significa nada. **HAProxy 3.4:** `inter` 2000 ms, `fall` 3, `rise` 2; `check` solo = **conexión establecida**; `option httpchk` = **OPTIONS /** en HTTP/1.0, valen **2xx y 3xx**. **NGINX libre:** solo **pasiva**, `max_fails` 1, `fail_timeout` 10 s; `health_check` es de **NGINX Plus**. **AWS ALB:** 30 s, *timeout* 5 s, **2** para caer, **5** para volver, código 200; **NLB:** TCP por defecto. **Aritmética:** salir ≈ `fall` × `inter` (6 s en HAProxy, 60 s en ALB); volver ≈ `rise` × intervalo (4 s en HAProxy, 150 s en ALB). **Drain ≠ maint:** drain saca del reparto pero se sigue comprobando y **acepta conexiones persistentes nuevas**; maint, ni tráfico ni comprobaciones. **AWS:** retraso de baja de **300 s**. **Todos caídos:** HAProxy, **503** (antes, los `backup`); ALB, **fail open**. **503** (RFC 9110) puede llevar `Retry-After`; **502** respuesta no válida, **504** sin respuesta a tiempo. **Comprobaciones que mienten:** TCP abierto con la aplicación dando 500; `/salud` que siempre dice 200. **ICMP** como método de comprobación: ni HAProxy, ni NGINX, ni AWS lo documentan. **BFD** vigila el camino de reenvío entre vecinos, no la aplicación.',
    },
  ],
  quiz: [
    {
      id: 'op4m4q1',
      domain: 'Balanceo y alta disponibilidad',
      prompt: 'En HAProxy 3.4, un servidor de un backend lleva la palabra check y no hay ninguna otra opción de comprobación (ni option httpchk ni check-ssl). ¿Qué considera HAProxy que es estar disponible?',
      choices: [
        'Que el servidor responda a un ping',
        'Que el servidor conteste 200 a una petición GET /',
        'Que se pueda establecer una conexión TCP con el puerto del servidor',
        'Que el servidor no haya devuelto ningún error 500 en el tráfico real',
      ],
      answer: 2,
      choiceExplanations: [
        'Un eco ICMP podría indicar que responde el equipo aunque el proceso del servicio esté detenido. La sonda de este caso se dirige a un puerto.',
        'Para evaluar la respuesta de una página habría que enviar una petición HTTP y decidir qué estados se aceptan. El servidor aún no ha recibido ese GET.',
        'El establecimiento de TCP acredita que se pudo conectar al servicio en ese momento. El contenido de la aplicación queda por comprobar.',
        'Observar los códigos de peticiones reales sería supervisión pasiva. Aquí la sonda inicia su propia conexión incluso cuando no hay usuarios.',
      ],
      explain:
        'Una comprobación básica puede dar resultado positivo aunque la página falle. Pregúntate hasta dónde ha llegado la prueba. Con check sin opciones adicionales basta con poder abrir la conexión TCP al puerto configurado.',
    },
    {
      id: 'op4m4q2',
      domain: 'Balanceo y alta disponibilidad',
      prompt:
        'Un servidor de un grupo de HAProxy 3.4, con inter, fall y rise en sus valores por defecto, se apaga justo después de pasar una comprobación y rechaza las conexiones desde ese momento. Contando solo los intervalos, ¿cuántas comprobaciones fallidas hacen falta y cuánto tarda como máximo en salir del reparto?',
      choices: [
        '3 comprobaciones fallidas; unos 6 segundos (3 × 2 s)',
        '2 comprobaciones fallidas; unos 4 segundos (2 × 2 s)',
        '1 comprobación fallida; unos 2 segundos',
        '3 comprobaciones fallidas; unos 90 segundos (3 × 30 s)',
      ],
      answer: 0,
      choiceExplanations: [
        'Tres fallos consecutivos separados por el ritmo de dos segundos completan el umbral. La avería justo después de la prueba buena obliga a esperar casi todo el primer intervalo.',
        'Dos aciertos son el valor de rise para recuperar un miembro caído. Para retirarlo se cuentan fallos con otro umbral.',
        'A los dos segundos llega la primera señal de fallo. Una sola muestra podría corresponder a una interrupción transitoria y todavía no alcanza fall.',
        'Has contado bien los rechazos. Los 30 segundos son habituales en un ALB para instancias, mientras que aquí inter vale 2000 milisegundos.',
      ],
      explain:
        'Toma como segundo cero la última comprobación buena. Con inter de 2 s los rechazos llegan aproximadamente en los segundos 2, 4 y 6. Al tercero se alcanza fall. La estimación deja fuera los tiempos de espera, como pide el caso.',
    },
    {
      id: 'op4m4q3',
      domain: 'Balanceo y alta disponibilidad',
      prompt:
        'Un destino de un Application Load Balancer de AWS, con la comprobación de salud en sus valores por defecto, se recupera tras una avería. Contando solo los intervalos, ¿cuántas comprobaciones correctas seguidas necesita y cuánto tarda en volver?',
      choices: [
        '2 comprobaciones; unos 60 segundos',
        '2 comprobaciones; unos 4 segundos',
        '3 comprobaciones; unos 90 segundos',
        '5 comprobaciones; unos 150 segundos',
      ],
      answer: 3,
      choiceExplanations: [
        'El ALB usa dos fallos consecutivos para retirar una instancia. Volver a admitirla requiere una serie de éxitos más larga.',
        'Dos aciertos cada dos segundos encajan con rise e inter de HAProxy. El enunciado cambia de producto y con él cambian ambos valores.',
        'El intervalo de medio minuto encaja para instancias, pero al tercer éxito todavía faltarían dos para recuperar la condición de saludable.',
        'Cinco intervalos de medio minuto dan dos minutos y medio. Se está recuperando un destino averiado, un caso distinto del alta inicial.',
      ],
      explain:
        'Para un destino de tipo instancia o IP ya declarado no saludable, AWS exige cinco éxitos seguidos. Si la recuperación ocurre justo después de una sonda, estima 5 × 30 s = 150 s. Puede tardar menos si la próxima sonda es inminente. Lambda tiene otro intervalo.',
    },
    {
      id: 'op4m4q4',
      domain: 'Balanceo y alta disponibilidad',
      prompt: 'Todos los miembros de un grupo suspenden a la vez la comprobación de salud y no hay servidores de reserva. ¿Qué hacen HAProxy y el Application Load Balancer de AWS, según su documentación?',
      choices: [
        'Los dos devuelven 503 Service Unavailable a los clientes hasta que vuelva algún miembro',
        'HAProxy devuelve 503; el ALB «falla abierto» y reparte entre todos como si estuvieran sanos',
        'HAProxy reparte entre todos los miembros como si estuvieran sanos; el ALB devuelve 503 a los clientes',
        'Los dos devuelven 504 Gateway Timeout hasta que algún miembro vuelve a estar sano',
      ],
      answer: 1,
      choiceExplanations: [
        'Un grupo sin destinos registrados puede dar 503 en el ALB. En este caso sí quedan destinos registrados, aunque todos hayan fallado la prueba.',
        'La política de apertura del ALB permite que un destino aún atienda peticiones si lo único que falla es la ruta de comprobación. HAProxy en HTTP se queda sin candidato y responde 503.',
        'Has identificado dos comportamientos posibles, pero es AWS quien documenta el reparto entre todos cuando cada destino registrado figura como no saludable.',
        'Un 504 indicaría una espera agotada al tratar de obtener respuesta. El estado del grupo puede conocerse antes de que llegue la petición del usuario.',
      ],
      explain:
        'En modo HTTP, HAProxy puede devolver 503 al quedarse sin servidores disponibles. En AWS, si todos los destinos registrados fallan las comprobaciones en todas las zonas habilitadas, el ALB sigue enviándoles peticiones. El resultado que reciba cada cliente dependerá de la aplicación.',
    },
    {
      id: 'op4m4q5',
      domain: 'Balanceo y alta disponibilidad',
      prompt:
        'Un grupo de dos servidores web se comprueba solo con una conexión TCP al puerto 80. En uno de ellos, el proceso web sigue escuchando pero la aplicación devuelve 500 a todas las peticiones. ¿Qué ocurre y cómo se corrige?',
      choices: [
        'El balanceador lo saca enseguida, porque una conexión TCP también detecta los errores 500',
        'El balanceador lo saca tras tres comprobaciones, porque el servidor tarda más en contestar',
        'Sigue en el reparto, porque conecta; se corrige con una comprobación HTTP que exija el código esperado',
        'Sigue en el reparto; se corrige bajando el intervalo de comprobación a 1 segundo para detectarlo antes',
      ],
      answer: 2,
      choiceExplanations: [
        'El 500 viaja dentro de la respuesta HTTP. La prueba TCP ya ha terminado cuando la aplicación produce ese código.',
        'Un error puede llegar con rapidez. Aunque se exigieran tres fallos, el contador no avanzaría mientras el puerto siga aceptando conexiones.',
        'Una petición a la ruta afectada permite observar el 500 y contrastarlo con el estado admitido. Conviene elegir una ruta que ejercite la función que interesa.',
        'Aumentar la frecuencia reduce la espera solo si la prueba puede detectar la avería. Aquí se repetiría con más frecuencia una conexión satisfactoria.',
      ],
      explain:
        'El proceso acepta la conexión antes de generar la página que devuelve el error 500. Para detectar este fallo, comprueba por HTTP una ruta representativa y valida su estado, por ejemplo 200 si esa ruta debe responder así.',
    },
    {
      id: 'op4m4q6',
      domain: 'Balanceo y alta disponibilidad',
      prompt:
        'Según la guía de gestión de HAProxy 3.4, ¿en qué se diferencia el estado administrativo drain del estado maint?',
      choices: [
        'En drain sale del reparto, sigue comprobándose y acepta a sus clientes persistentes; en maint, ni tráfico ni comprobaciones',
        'En drain el servidor no recibe tráfico ni comprobaciones; en maint sigue atendiendo a sus clientes persistentes',
        'Son el mismo estado con dos nombres; maint es el nombre antiguo que se conserva por compatibilidad',
        'Drain corta todas las conexiones en curso; maint, en cambio, deja que terminen antes de parar',
      ],
      answer: 0,
      choiceExplanations: [
        'En drain aún pueden volver clientes con persistencia y se conserva la vigilancia del servidor. Maint impide nuevas asignaciones y suspende las comprobaciones.',
        'La persistencia es la excepción que admite el drenaje. Si ya hay tareas de mantenimiento, usar maint evita que una afinidad previa atraiga nuevas peticiones.',
        'Ambos estados retiran al miembro del reparto ordinario. La actividad de las sondas permite distinguirlos incluso sin tráfico de usuarios.',
        'La orden de drenar actúa sobre la selección de destino. Cerrar a la fuerza las sesiones que ya están abiertas es una operación diferente.',
      ],
      explain:
        'Para retirar un servidor de forma gradual, distingue tres preguntas. ¿Puede recibir una visita nueva sin afinidad? ¿Puede volver un cliente asociado? ¿Siguen las sondas? En drain se permiten las dos últimas. En maint se suspenden las tres.',
    },
    {
      id: 'op4m4q7',
      domain: 'Balanceo y alta disponibilidad',
      prompt:
        'En AWS Elastic Load Balancing, un administrador da de baja un destino de un grupo para sustituirlo. Con los valores por defecto, ¿qué ocurre?',
      choices: [
        'El destino desaparece del grupo al instante y se cortan las peticiones en curso',
        'El destino sigue recibiendo peticiones nuevas durante 300 s y luego sale',
        'El destino queda en mantenimiento indefinido hasta que se borre a mano',
        'El destino pasa a draining durante el retraso de baja, 300 s por defecto',
      ],
      answer: 3,
      choiceExplanations: [
        'Una descarga en curso ilustra para qué sirve el plazo de gracia. El balanceador deja tiempo para terminarla en lugar de exigir un corte inmediato.',
        'Los 300 segundos corresponden al margen para el trabajo iniciado. Las nuevas solicitudes se dirigen a otros destinos.',
        'La baja ya se ha solicitado y tiene un plazo configurado. No hace falta una segunda orden para salir del drenaje.',
        'Draining señala la transición entre recibir tráfico y quedar fuera del grupo. El retraso inicial de cinco minutos se puede ajustar.',
      ],
      explain:
        'En un grupo de destinos de ALB, el retraso de baja deja margen para las solicitudes en curso. El valor inicial de 300 s equivale a cinco minutos. Si ya no queda actividad, la baja efectiva puede acabar antes aunque la consola siga indicando draining.',
    },
    {
      id: 'op4m4q8',
      domain: 'Balanceo y alta disponibilidad',
      prompt: '¿Qué detecta BFD (RFC 5880)?',
      choices: [
        'Si una aplicación web responde con el código HTTP esperado en la ruta comprobada',
        'Si un servidor tiene espacio libre para nuevas sesiones antes de recibir más reparto',
        'Si un balanceador debe aplicar fail open cuando caen todos los miembros',
        'Los fallos del camino de reenvío entre equipos adyacentes, en poco tiempo',
      ],
      answer: 3,
      choiceExplanations: [
        'Validar una ruta web exige interpretar una respuesta de aplicación. Una sesión BFD puede seguir activa mientras una página devuelve errores.',
        'Las sesiones libres son una medida de capacidad del servidor. Un camino operativo puede llevar a un servicio saturado.',
        'El balanceador decide qué hacer cuando faltan destinos aptos. Detectar una interrupción del camino aporta información, pero no determina esa política.',
        'En el caso de vecinos, BFD permite advertir con rapidez que ha fallado el reenvío entre ellos. El alcance se refiere al trayecto vigilado.',
      ],
      explain:
        'BFD comprueba la continuidad bidireccional del camino de reenvío. Dos equipos pueden conservar sus interfaces activas y aun así dejar de intercambiar tráfico por ese camino. La RFC también contempla trayectos de varios saltos.',
    },
  ],
};
