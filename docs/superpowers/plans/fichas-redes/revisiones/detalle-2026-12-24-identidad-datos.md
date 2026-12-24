# Revisión de datos · identidad (ldap, bind, kerberos, defensas, nube, federacion)

Solo lectura en el repo. Contrastado con `op5-m1.ts`, `op5-m3.ts`, `op5-m4.ts`, los dosieres de op5, el registro, las fichas
R28, R30, R31, R35, R36 y R37, el banco `ob-op5-*` y las preguntas de los demás vídeos.
**Resumen: 1 ALTA · 6 MEDIA · 5 BAJA.** `federacion-arcedo` queda sin hallazgos.

## ALTA

### 1. `ldap-arcedo` · s07-01 y su pregunta: el buscador que encontró a Ana no podía encontrarla
- **Qué falla.** La voz dice «Este buscador compara lo que escribes con el nombre completo y con el apellido», y el escenario
  le da el filtro `(&(cn=Gil)(sn=Gil))`. Es el buscador de s01–s04, donde se escribe «Ana Ruiz» y Ana sale solo con cambiar
  el ámbito (`s04-06`). Con ese filtro sería `(&(cn=Ana Ruiz)(sn=Ana Ruiz))`. Su apellido es «Ruiz», así que no saldría con
  ningún ámbito. Tampoco cuadra con `s06-01` («buscar por el nombre te trae a las dos») ni con el `(cn=*)` de s08.
- **Por qué.** `&` exige todas las condiciones (`op5-m1.ts`, RFC 4515 §3), y la ficha de s02 pone `cn: Ana Ruiz · sn: Ruiz`.
- **Propuesta.** Que sea otro buscador. Las opciones y la clave quedan igual. s08-01 tiene que decir de cuál habla.
  - Voz s07-01: `<curious> {q3}Otro buscador compara lo que escribes con el nombre completo y con el apellido. Pones Gil, sin más, y no sale Marta Gil. ¿Qué cambias en el filtro?`
  - `scenario` (134): `Supuesto: otro buscador monta (&(cn=Gil)(sn=Gil)) cuando escribes Gil. La entrada tiene cn «Marta Gil» y sn «Gil», y no devuelve nada.`
  - Voz s08-01: `<clear> {star}El buscador del principio ya va bien. Hasta que alguien escribe un asterisco, le da a buscar y {flood}le sale la lista entera.`
  - `goal` de s07: «Es un supuesto, con otro buscador, no el de s01».

## MEDIA

### 2. `kerberos-arcedo` · s08-05 y escenario de s09-01: «ayer funcionaba» y «cambió ayer»
- **Qué falla.** s01-01 dice que ayer funcionaba; s08-05, que la cuenta cambió ayer; el escenario, «usa desde ayer una cuenta
  nueva». El fallo empieza en cuanto el servicio arranca con la cuenta nueva: no abre los tickets cerrados con la clave de la
  vieja, ni los nuevos ni los ya repartidos (deducción). Solo encaja si el cambio fue al final del día, y nadie lo dice.
- **Propuesta.**
  - s08-05: `<curious> {change}¿Y qué cambió? En la hoja de cambios hay una línea de anoche. La aplicación empezó a funcionar con una cuenta nueva.`
  - `goal` de s08: «anoche: el servicio arranca con una cuenta nueva».
  - `scenario` (128): `Supuesto: una aplicación que solo admite Kerberos usa desde anoche una cuenta nueva. Su SPN sigue registrado en la cuenta vieja.`

### 3. `kerberos-arcedo` · s08-04 (`wrong`): falta el error de la avería de hoy
- **Qué falla.** La pantalla da número y nombre al SPN que no existe (7), pero no al caso del vídeo.
- **Dato comprobado.** En Windows es `KRB_AP_ERR_MODIFIED` (41): el servidor no puede descifrar el ticket, el cliente apunta
  el evento 4 y la persona suele ver «acceso denegado» (error 5). Coincide con s01. Fuente abierta el 2026-12-24:
  https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/kerberos-event-4-access-denied
  El 41 está en el dosier (`2026-11-29-op5-fuentes.md:301`), sin ligarlo al SPN. La RFC 4120 §3.2.3 prevé otro código cuando
  falla el descifrado, `KRB_AP_ERR_BAD_INTEGRITY` (31). Por eso el rótulo tiene que decir que es de Microsoft.
- **Propuesta.** Solo pantalla, `goal` de s08: «el nombre está en otra cuenta · hay ticket, y el servicio no lo puede abrir ·
  41 · KRB_AP_ERR_MODIFIED · valor del fabricante: Microsoft» (`wrong`). La voz no cambia.

### 4. `kerberos-arcedo` · s10-02 y `rule-1`: la hora también corta el primer paso
- **Qué falla.** El resumen pone la hora solo en el paso 3. Quien tenga el reloj mal y no pueda ni iniciar sesión miraría el
  DNS, el puerto y la contraseña.
- **Por qué.** `s06-02` ya cuenta que la primera petición lleva la hora cifrada, y el quiz de `op3-m4.ts:368` es ese caso: un
  puesto con 9 minutos de atraso no inicia sesión y sale el error 37.
- **Propuesta.** s10-02: `<clear> {rule-1}Si no pasas del primer ticket, mira el DNS, el puerto, la hora y la contraseña. {rule-2}Si falta el del servicio, busca su nombre. {rule-3}Y si lo tienes y te rechazan, repasa la hora y la cuenta.`
  Ficha en pantalla: «1 · primer ticket: DNS, 88, hora, contraseña».

### 5. `nube-arcedo` · tarjeta de s02-05: «ni Kerberos» no se sostiene
- **Qué falla.** La tarjeta dice «Entra ID: sin OU, GPO, LDAP ni Kerberos (deducción)». Microsoft documenta **Microsoft Entra
  Kerberos**, que convierte Entra ID en un centro de distribución de claves en la nube y emite tickets. Abierta el 2026-12-24:
  https://learn.microsoft.com/en-us/entra/identity/authentication/kerberos
  Rotularlo «deducción» no lo salva, porque la fuente dice lo contrario. La voz no nombra Kerberos.
- **Propuesta.** Tarjeta: `Entra ID: sin OU, GPO ni LDAP (deducción)`.
- **Posible errata en la lección** (no tocada): `op5-m4.ts` repite la idea en el primer objetivo, en el aviso «Entra ID no
  tiene OU, GPO, LDAP ni Kerberos» y en «Lo que se confunde a menudo». Conviene anotarla en el registro §9.

### 6. `defensas-arcedo` · s09-02: entrar con la cuenta de administración en un puesto ya desconectado
- **Qué falla.** El puesto está fuera de la red desde s01. Ahí, un inicio de sesión del dominio solo saldría con credenciales
  guardadas de antes, y lo robado no podría salir por la red. «Acaba de dejar allí justo lo que buscaban» es, además, más
  rotundo que la ficha R35, que lo da como deducción.
- **Propuesta.** Ponerlo antes de la desconexión. Así prepara la tercera pregunta del cierre (s12-02).
  - s09-02: `<serious> {mistake}Pero imagina que, antes de desconectar el puesto, alguien entró en él con esa cuenta, para ver qué pasaba. Pudo dejar allí justo lo que buscaban.`
  - `goal` de s09: «El puesto infectado de s01, aún conectado, y alguien que inicia sesión en él con «adm-(nombre)»» (`mistake`).

### 7. `bind-arcedo` · s07-03: la prueba no enseña quién rechaza la contraseña vacía
- **Qué falla.** «La aplicación debe rechazar la contraseña vacía antes de enviarla, y eso solo se ve así». El intento
  demuestra que ya no se entra, no que la aplicación la pare antes: el mismo error saldría si la enviase y la rechazara el
  servidor con el 53, que es el otro arreglo de `s06-06`. La clave de la pregunta sigue siendo buena.
- **Propuesta.** s07-03: `<firm> {trap-3}Con un usuario inventado también da error, pero ya lo daba antes. Si no hay ficha, no hay segundo bind. {rule-c}Que ya no se entra con la casilla en blanco solo se ve con un usuario que exista.`
  Regla en pantalla: «contraseña vacía: ya no entra · quien debe pararla, la aplicación». La tarjeta vale tal cual.

## BAJA

### 8. `defensas-arcedo` · s08-03: la ráfaga no siempre aparece
- Se sospecha de un robo contra **una** cuenta de servicio, y para eso basta un ticket. «Aquí se nota otra cosa, una misma
  cuenta que pide muchos tickets» puede entenderse como que sin ráfaga no hay ataque: el error que corrige la pregunta.
- s08-03: `<firm> {trap-3}El bloqueo a los diez fallos solo cuenta los que le llegan a él. {rule-c}A veces te avisa otra cosa, una misma cuenta que pide muchos tickets en muy poco rato.`

### 9. `bind-arcedo` · s06-04: saber hacer el bind anónimo no es tenerlo abierto
- La RFC 4513 §2 obliga a las **implementaciones** a soportarlo. La propia lección recoge el código 48 para un «bind anónimo o
  sin credenciales cuando se exigen».
- s06-04: `<steady> {same}Lo mismo que si no hubieras dado ni nombre ni contraseña, que es el bind anónimo de toda la vida. La norma pide que todo servidor sepa hacerlo, aunque se puede cerrar.`

### 10. `nube-arcedo` · s06-01: el bloqueo de la nube no siempre alcanza a la persona
- Microsoft lleva contadores separados para ubicaciones conocidas y desconocidas, para distinguir a quien ataca de la persona
  legítima. Abierta el 2026-12-24: https://learn.microsoft.com/en-us/entra/identity/authentication/howto-password-smart-lockout
  La respuesta sobre el puesto no cambia, pero «le bloquea la cuenta a ella» afirma de más.
- Voz: `<curious> {night}Con esta opción en marcha, alguien se pasa la noche probando claves en el correo de una compañera. La nube corta los intentos y bloquea la cuenta allí. {q2}A las ocho llega ella a la sede. ¿Puede entrar en su puesto?`
- `goal` de s06, nota pequeña: «la nube cuenta aparte las ubicaciones conocidas · valor del fabricante: Microsoft».

### 11. `kerberos-arcedo` · s08: «solo admite Kerberos» aparece tarde
- Lo dice solo el escenario de s09. Sin esa condición, Windows puede recurrir a NTLM cuando Kerberos no sale (`op5-m3.ts`,
  tabla de NTLM, «Negotiate»), y la avería `missing` no tendría por qué dejar fuera a nadie.
- `goal` de s08: «Vuelve la aplicación de s01, «supuesto · solo admite Kerberos»» (`case`).

### 12. Registro §8
- Las tablas de `kerberos-arcedo` y `nube-arcedo` describen aún los guiones del 2026-11-29 (preguntas y escenas que ya no están).

## Lo que se pidió mirar en especial

- **Caso de `kerberos-arcedo`.** La causa, la clave y la trampa son correctas. Microsoft da el mismo arreglo: quitar el SPN de
  la cuenta equivocada y ponerlo en la buena. Hay que ajustar cuándo fue el cambio (2) y poner el error (3).
- **Sus fuentes de fuera del dosier**, abiertas en Microsoft Learn. La del evento 4 confirma la causa y el arreglo. La KB
  244474 confirma que los grupos agrandan los paquetes y que, desde Windows Vista, se prueba antes por TCP. Por eso está bien
  que la pregunta 3 sea de otra red que pregunta primero por UDP.
- **`defensas-arcedo` no da instrucciones de ataque.** Ni la voz ni los `goal` nombran órdenes, herramientas o pasos
  reproducibles, y los robos se cuentan por su efecto, con su defensa. También confirmado en Microsoft: el enlace de canal
  rechaza lo retransmitido por otra sesión TLS; Protected Users fija 240 minutos; `krbtgt`, dos cambios con 10 horas.
- **`nube-arcedo`, bloqueo con PTA.** Confirmado: umbral de la nube menor (el de AD DS, 2 o 3 veces mayor) y duración más
  larga. 5 fallos y 20 minutos cumplen, y solo la cuarta opción es defendible.
- **Choques con `dominio`, `directivas` y `mfa`:** no he visto ninguno en la voz ni en las preguntas. Coinciden los cajones, los 10 fallos y 15 minutos, el contador, las
  cuentas de administración aparte y que hoy no hay correo en la nube.
- **Preguntas repetidas:** no he encontrado ninguna que se conteste con el mismo razonamiento que otra pieza. La más cercana es
  la 3 de `defensas` con `sp4m8q10` (Security+): allí se pide el nombre del ataque; aquí, si la falta de fallos lo descarta.

## No comprobado

- Los `goal` de `directivas-arcedo` y `mfa-arcedo`: de esos dos solo leí la voz y las preguntas.
- Repeticiones con los laboratorios, y con los supuestos `op5s1` y `op5s2` más allá de sus enunciados. De Security+ solo vi lo que
  salió al buscar por tema.
- Que cerrar la sesión y volver a entrar (`kerberos-arcedo` s09-03) lo pida Microsoft para el SPN equivocado. La página del evento 4
  no lo dice. La guía general solo lo trae como preparación para capturar tráfico. Es una deducción razonable, como ya la rotula R30.
