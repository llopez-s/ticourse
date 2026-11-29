# Revisión de exactitud · `kerberos-arcedo` (op5m3) · revisor B

Revisión de solo lectura, 2026-11-29, sobre `video/kerberos-arcedo/narration.json` y `storyboard.json` (rama de
`op5-guiones`, commit `1d75639f`). Contrastado con `src/data/opo/op5-m3.ts`, los dos dosieres op5, el registro
`docs/superpowers/canon/arcedo.md` (§7e, §7f, §9), `op5s1`, `op5s2`, `labs-op5.ts` (opl5a), `op5-cards.ts`, las
narraciones de los demás vídeos `*-arcedo` del árbol y, para el kerberoasting, la página B19 de Microsoft releída hoy
(«Detect and remediate RC4 usage in Kerberos», ms.date 2026-02-06).

Resultado: **0 BLOQUEA · 4 MEDIA · 5 BAJA.** Las cinco preguntas tienen una sola respuesta defendible y ninguna repite
un check, el quiz, una decisión de `op5s1`/`op5s2` ni el orden de `opl5a`.

## Hallazgos

### 1. MEDIA · s08-02, s08-04 (voz y tarjeta), `why` de la pregunta 3 y s13-02 · AES presentado como «la defensa» del kerberoasting

- **Qué dice:** s08-04 «Ficha en RC4, ficha expuesta. Que pase a AES.» (`narration.json:305`); tarjeta «Kerberoasting:
  tickets de servicio en RC4. Defensa: AES» (`narration.json:311`); `why` de la pregunta 3 «…la defensa es AES»
  (`narration.json:285`); s13-02 «Contra el kerberoasting, AES» (`narration.json:517`).
- **Qué está mal:** da a entender que un ticket de servicio en AES ya no está expuesto. El ataque es un ataque de
  diccionario sin conexión contra la clave que sale de la contraseña de la cuenta del servicio: con AES se puede seguir
  probando contraseñas, solo que cuesta mucho más. Microsoft no dice que AES lo frene; dice que **ayuda**: «Changing
  the encryption type of Kerberos to use AES-SHA1 by default instead of RC4 helps protect customers against this
  attack» (página B19). La lección dice «La mitigación que documenta es pasar de RC4 a AES» (`op5-m3.ts:143`) y el
  dosier «la mitigación documentada es pasar de RC4 a AES-SHA1» (`2026-11-29-op5-fuentes-microsoft.md:367`): mitigación,
  no defensa completa. Lo que de verdad frena el ataque (contraseñas largas y aleatorias en las cuentas con SPN, que es
  lo que dan las gMSA) no está en las fuentes de la lección, así que no hay que añadirlo; basta con no exagerar.
  La respuesta marcada de la pregunta 3 sigue siendo la única correcta: ninguna otra opción es una mitigación.
- **Arreglo:**
  - s08-04: «Ficha en RC4, la más fácil de romper. Que pase a AES.»
  - Tarjeta s08-04: «Kerberoasting: RC4 lo facilita. Microsoft: pasar a AES»
  - `why` de la pregunta 3: «El ataque rompe sin conexión el cifrado del ticket de servicio; pasar a AES lo dificulta»
  - s13-02: «Contra el kerberoasting, mejor AES que RC4, y NTLM, en retirada.»
  - s08-02 puede quedarse; si se quiere afinar: «Que sus fichas usen AES, y no RC4. El ataque va contra el cifrado de la
    ficha, y con AES cuesta mucho más romperlo.»

### 2. MEDIA · s05-06 · «Todo va por el puerto ochenta y ocho»

- **Qué dice:** «Todo va por el puerto ochenta y ocho, por UDP y por TCP.» (`narration.json:189`).
- **Qué está mal:** el 88 es el del KDC (las dos ventanillas). El tercer intercambio, el `KRB_AP_REQ` que Ana presenta
  al servidor de archivos (s02-07), no va al 88: viaja dentro del protocolo de la aplicación, hacia el servidor. Y el
  cambio de contraseña va por el 464, que la propia pregunta 2 recuerda. La lección dice «Escucha en el puerto 88: la
  RFC obliga al KDC a aceptar UDP y TCP» (`op5-m3.ts:43`), y el dosier «El KDC MUST aceptar UDP y TCP y SHOULD escuchar
  en el 88» (`2026-11-29-op5-fuentes.md:273`, fila 4120 §7.2.1–2). El rótulo de la pantalla ya dice «KDC · puerto 88».
- **Arreglo:** «Las dos ventanillas atienden en el puerto ochenta y ocho, por UDP y por TCP.»

### 3. MEDIA · s05-04 · «el puesto mete ya en la petición la hora, cifrada con su clave»

- **Qué dice:** «Así que el puesto mete ya en la petición la hora, cifrada con su clave. Eso es la preautenticación.»
  (`narration.json:177`).
- **Qué está mal:** con «el puesto» de sujeto, «su clave» se oye como la clave del equipo. La que cifra la marca de
  tiempo es la de Ana, la que sale de su contraseña: «la marca de tiempo cifrada con la clave de Ana» (`op5-m3.ts:53`),
  «la marca de tiempo del cliente cifrada con su clave secreta» (`op5-m3.ts:92`; dosier §5.2.7.2). En un dominio el
  equipo tiene su propia clave y su propio intercambio con el KDC, así que la confusión no es inocente. Además,
  `PA-ENC-TIMESTAMP` es «el método básico» de preautenticación (`op5-m3.ts:92`), no «la» preautenticación (FAST y
  PKINIT también lo son, y salen en el rótulo de la misma escena).
- **Arreglo:** «Así que el puesto mete ya en la petición la hora, cifrada con la clave de Ana. Es la forma básica de
  preautenticación.»

### 4. MEDIA · s10-01 · «Los controladores ya cifran el LDAP con TLS»

- **Qué dice:** «Una de directorio. Los controladores ya cifran el LDAP con TLS, y alguien propone exigir además el
  enlace de canal.» (`narration.json:365`).
- **Qué está mal:** el canon dice que los DC **aceptan** LDAPS en el 636 (`arcedo.md` §7f, fila de la CA interna), no
  que todo su LDAP vaya cifrado. En `op5s2`, NOM-APP consulta DC1 por `ldap://10.20.72.11:389`, sin cifrado y con bind
  simple, y los eventos 2887/2889 lo muestran (`arcedo.md` §7f, «Configuración actual de NOM-APP»;
  `src/data/opo/supuestos/op5s2.ts:269`–`277`). El escenario de la pregunta en pantalla sí está bien («aceptan LDAPS»);
  solo la voz se pasa.
- **Arreglo:** «Una de directorio. Los controladores ya aceptan LDAP cifrado con TLS, y alguien propone exigir además el
  enlace de canal. ¿Qué se gana?»

### 5. BAJA · s06-p2 (pregunta 2, `storyboard.json:110`) · dónde se dibuja el cortafuegos (registro §7e, que pedía comprobar el escritor)

- **Qué dice:** «una oficina comarcal unida al CPD por la WAN, con un cortafuegos en medio rotulado «supuesto · 88/UDP
  permitido · 88/TCP bloqueado»».
- **Qué hay en el canon:** no choca con nada: ninguna pieza fija reglas para el 88. Pero en el camino de una oficina al
  CPD el canon solo tiene **un** cortafuegos: el de la sede, entre el encaminador central y el CPD (`arcedo.md` §7e,
  fila «Entre el encaminador central y el CPD está el cortafuegos de la sede», `op2s2.ts:123`; ver §9, punto 49). Las
  oficinas llegan por el MPLS a su encaminador propio, sin cortafuegos en el camino principal (el único equipo con
  cortafuegos en una oficina es el del proveedor del acceso de respaldo de `10.20.9.0/24`, que solo lleva el túnel).
  Si la escena dibuja una caja nueva junto a la oficina o en la nube de la WAN, inventa un equipo.
- **Arreglo (solo pantalla):** dibujar el cortafuegos del lado del CPD, con el rótulo «cortafuegos de la sede (entre el
  encaminador central y el CPD) · regla supuesta: 88/UDP sí, 88/TCP no». La voz y el escenario de la pregunta («un
  cortafuegos entre una oficina comarcal y el CPD») pueden quedarse como están.

### 6. BAJA · s11-defensas (`storyboard.json:186`, cue `admins`) · `adm-reg` junto a la convención `adm-<nombre>`

- **Qué dice:** el árbol con «OU=Administracion · cuentas adm-<nombre>» y, en una esquina, la ficha del incidente «según
  el análisis preliminar, todo empezó con la contraseña robada de adm-reg».
- **Qué está mal:** puestas juntas, `adm-reg` se lee como ejemplo de `adm-<nombre>`. El registro dice que no sigue la
  convención, que está desactivada desde `op6s2` y que «ya no se pone como ejemplo de la convención» (`arcedo.md` §7f,
  fila de cuentas de administración; §9, punto 105).
- **Arreglo:** rótulo de la ficha: «incidente del registro de entrada (op6s2) · según el análisis preliminar, empezó con
  la contraseña robada de adm-reg · cuenta anterior a la convención, desactivada desde entonces».

### 7. BAJA · s11-08 · «si comprometen un controlador … Lo pide la guía de recuperación»

- **Qué dice:** «Y si comprometen un controlador, la clave de la cuenta especial se cambia dos veces, con diez horas de
  espera. Lo pide la guía de recuperación.» (`narration.json:456`).
- **Qué está mal:** el doble cambio con 10 h viene de la guía de **recuperación del bosque** (el dosier lo subraya:
  «Contexto: recuperación de bosque, no "golden ticket"», `2026-11-29-op5-fuentes-microsoft.md:365`, y aviso 7 en
  `:691`). Para un compromiso, B7 dice cambiarla con regularidad y llamar a respuesta profesional a incidentes (`:366`).
  La lección lo cuelga de «un compromiso de DC1 o DC2» como plan propuesto (`op5-m3.ts:243`, check `:255`), así que no
  es falso, pero la voz recorta «del bosque» y queda como regla general ante cualquier compromiso.
- **Arreglo:** «Y si comprometen un controlador, la guía de recuperación del bosque pide cambiar la clave de la cuenta
  especial dos veces, con diez horas de espera.»

### 8. BAJA · s04-p1 (`storyboard.json:79`, cue `rule-a`) · «vigente hasta 600 minutos»

- **Qué dice:** «ticket · vigente hasta 600 minutos (valor del fabricante)».
- **Qué está mal:** 600 minutos es la **vida máxima** del ticket de servicio en la directiva por defecto
  (`op5-m3.ts:130`), no el tiempo que le queda al de Ana. Cálculo rehecho: 600 min = 10 h; si Ana pidió la ficha
  hacia las 08:15, valdría como mucho hasta las 18:15, y un minuto después sigue de sobra vigente; 1 min < 5 min de
  holgura, así que tampoco hay error 37. La pregunta queda bien.
- **Arreglo:** «ticket · vigente (vida máxima 600 minutos, valor del fabricante) · se puede copiar».

### 9. BAJA · s10-p4 · rótulo de la pregunta 4 sin «supuesto»

- **Qué dice:** `tag` «pregunta tipo test · ejemplo»; escenario «DC1 y DC2 aceptan LDAPS… Alguien propone exigir además
  el enlace de canal.»
- **Qué está mal:** la parte de LDAPS es hecho del canon, pero la propuesta es inventada; la única decisión del canon
  sobre el enlace de canal es la de la Unidad de Seguridad en `op5s2` (exigirlo en Always «dentro de un mes», dato del
  supuesto, `arcedo.md` §7f). No se contradicen, pero sin rótulo la propuesta anónima se lee como hecho.
- **Arreglo (cualquiera de los dos):** `tag` «pregunta tipo test · ejemplo · supuesto», o dejar el `tag` y cambiar el
  escenario a «DC1 y DC2 aceptan LDAPS con el certificado de la CA interna del Consorcio. En el supuesto `op5s2`, la
  Unidad de Seguridad decide exigir además el enlace de canal.»

## Comprobado y bien (no tocar)

- Mensajes y números: AS-REQ 10 / AS-REP 11, TGS-REQ 12 / TGS-REP 13, AP-REQ 14 / AP-REP 15 (opcional, solo con
  `MUTUAL-REQUIRED`, repite la marca de tiempo), `KRB_ERROR` 30 (RFC 4120 §7.5.7; `op5-m3.ts:53`–`59`).
- Qué cifra cada pieza: TGT con `krbtgt`, ticket de servicio con la cuenta del servicio, autenticador con la clave de
  sesión recibida con el ticket; el ticket viaja copiable (s02-05, s02-06, s03-01/02; `op5-m3.ts:54`–`57`, `:64`, `:68`).
- Errores: 25 `KDC_ERR_PREAUTH_REQUIRED` normal, 34 `KRB_AP_ERR_REPEAT` «Request is a replay», 37 `KRB_AP_ERR_SKEW`,
  52 `KRB_ERR_RESPONSE_TOO_BIG` «retry with TCP»; el 464 es `kpasswd` (dosier §4, tabla de códigos).
- Pregunta 1 (autenticador repetido), 2 (52 y TCP cortado), 3 (AES frente a `krbtgt`), 4 (enlace de canal frente a
  firma LDAP) y 5 (LAPS frente a gMSA): una sola respuesta defendible cada una; trampas con su explicación correcta
  (`krbtgt` cifra los TGT; la firma LDAP es integridad sin TLS en sesiones SASL del 389; la gMSA es cuenta de servicio
  del dominio, no el administrador local). No repiten checks (`op5-m3.ts:75`–`88`, `:107`–`119`, `:162`–`174`,
  `:215`–`227`, `:253`–`265`), quiz `op5m3q1`–`q8`, la tabla de `op5s2.ts:590`–`606`, las decisiones de gMSA/Protected
  Users de `op5s2`, `opl5a` ni las preguntas de `hora-arcedo`.
- Cifrados en pantalla (s07): DES 1/2/3 y RC4-HMAC-EXP 24 (RFC 6649); 3DES 5/7/16 y RC4-HMAC 23 (RFC 8429), 4757
  HISTORIC; AES 17/18 (3962) y 19/20 (8009); obligatorio de la 4120 el 18; Windows Server 2025 sin TGT en RC4; el
  anuncio de RC4 para el segundo trimestre de 2026 rotulado «anunciado» (confirmado en B19).
- NTLM (s09): v1 retirado en Windows 11 24H2 y Server 2025, el resto en desuso y funcionando, fase 3 sin fecha; sin
  autenticación mutua; tarjeta exacta (`op5-m3.ts:154`–`158`).
- Enlace de canal: ata la autenticación a la sesión TLS, sobre todo contra la retransmisión NTLM;
  `LdapEnforceChannelBinding` 0/1/2; cuatro capas de Microsoft (`op5-m3.ts:179`, `:186`).
- Defensas (s11): rotuladas «propuesta»; Protected Users (RID 525, sin NTLM, sin DES/RC4 en la preautenticación, no se
  delegan, TGT no renovable más allá de 4 h = 240 min, nunca cuentas de servicio); delegación sin restricciones «la
  alternativa insegura»; RBCD desde Windows Server 2012; LAPS contra el pass-the-hash; gMSA con clave raíz KDS; `krbtgt`
  dos veces, 10 h = 600 min = vida máxima de los tickets, historial 2 (`op5-m3.ts:238`–`243`).
- Canon: DC1/DC2 y direcciones, `ad.arcedo.example`, DN de Ana, PSO 15 frente a 12, oficinas sin controlador que
  autentican por la WAN, rótulo de versión no fijada (§7f, §9.113), 08:15 sin choque (§9.107).
- Cálculos rehechos con script: 1 min < 5 min; 600 min = 10 h; 08:15 + 10 h = 18:15; 4 h = 240 min; espera de 10 h ≥
  vida máxima de usuario y de servicio; título de YouTube 64 caracteres.
