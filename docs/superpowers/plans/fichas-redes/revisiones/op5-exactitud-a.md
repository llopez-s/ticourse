# Revisión de exactitud A · op5 · `ldap-arcedo` (op5m1) y `dominio-arcedo` (op5m2)

Revisión de solo lectura del 2026-11-29 sobre `video/<slug>/narration.json`, `storyboard.json` y las fichas
`R28-op5m1.md` y `R29-op5m2.md`, contrastados con `src/data/opo/op5-m1.ts`, `op5-m2.ts`, los dos dosieres
(`dos` = `docs/superpowers/sources/2026-11-29-op5-fuentes.md`, `dosMS` = `…-op5-fuentes-microsoft.md`), el registro
(`reg` = `docs/superpowers/canon/arcedo.md` §7c, §7f, §9), `op5s1.ts`, `op5s2.ts`, `labs-op5.ts` y `op5-cards.ts`.

Comprobado con script: la lección op5m1 tiene 8 preguntas de quiz y 5 checks; op5m2, 8 de quiz y 6 checks («ocho
preguntas para abrir cajones», s13-04, es correcto). `ldap-arcedo` lleva 4 tarjetas y 3 preguntas (respuestas en las
posiciones 1, 1, 2); `dominio-arcedo`, 8 tarjetas y 5 preguntas (3, 3, 2, 0, 0). `maria.fernandez-castellanos` = 27
caracteres (la lección dice 27). Ningún vídeo hace cálculos propios: 500, 20, 7, 12, 10, 15, 24, 0, 1/2, 389, 636, 0,
49 y 53 se copian de la lección y coinciden.

Ninguna pregunta de los dos vídeos tiene dos respuestas defendibles ni atribuye a una RFC lo que es de Microsoft (o al
revés) en la voz. No hay hallazgos BLOQUEA.

---

## `ldap-arcedo` (op5m1)

### 1 · MEDIA · s03-01 / `question` 1 / `rule-a` · Marta Gil trasladada a la sede, dicho como hecho

- **Qué dice:** «Marta Gil se va de una oficina comarcal a la sede, y su entrada cambia de cajón». El `tag` es solo
  «pregunta tipo test · ejemplo»; el «traslado supuesto» solo aparece en el rótulo de `rule-a`, después de la respuesta.
- **Qué está mal:** Marta Gil es persona de ejercicio «de una oficina comarcal» (`reg:525`) y el supuesto `op5s2` la
  tiene trabajando en su oficina (`src/data/opo/supuestos/op5s2.ts:86`, `:157`). La voz afirma un traslado que ninguna
  pieza recoge. La ficha R29 evitó a Marta Gil en `dominio-arcedo` justo «para no contradecir `op5s2`»; este vídeo no
  sigue el mismo criterio. Además, las dos fichas tienen una nota cruzada caducada: R28 dice que `dominio-arcedo` usa a
  Pablo Sanz en su P1 (ya no: la persona no tiene nombre) y R29 dice que «Pablo Sanz ya se cambia de OU en
  `ldap-arcedo`» (es Marta Gil).
- **Arreglo:**
  - `question.tag`: «pregunta tipo test · ejemplo · supuesto».
  - `question.scenario`: «Supuesto: Marta Gil pasa de su oficina comarcal a la sede. Su entrada se mueve de OU=Oficinas a
    OU=Sede, las dos bajo OU=Personal.»
  - Voz s03-01: «Ahora, un cambio de butaca inventado. Marta Gil se va de su oficina comarcal a la sede, y su entrada
    cambia de cajón. ¿Qué le pasa a su nombre?» (+1 palabra).
  - R28 «Para el registro §9», punto «Pablo Sanz en dos vídeos»: sustituir por «`dominio-arcedo` no pone nombre a la
    persona de su P1; aquí Marta Gil se traslada solo como supuesto, sin tocar su oficina en `op5s2`». R29, «Las cinco
    preguntas» P1 y «Personas de ejercicio»: cambiar «Pablo Sanz ya se cambia de OU en `ldap-arcedo`» por «Marta Gil se
    traslada (supuesto) en `ldap-arcedo`».

### 2 · MEDIA · s02-05 · «solo ese cajón» se oye como `singleLevel`

- **Qué dice:** «Y hasta dónde baja, solo ese cajón, lo de justo debajo o todo.»
- **Qué está mal:** `baseObject` devuelve solo la entrada base, el propio cajón como objeto, no lo que guarda
  (`op5-m1.ts:212`; `dos:73`). Quien oye «solo ese cajón» entiende «lo que hay en ese cajón», que es `singleLevel`, la
  confusión que la lección trabaja en el check `:259-271` y en `fco501`. El rótulo `scope` está bien; la voz no.
- **Arreglo (voz s02-05, segunda frase, sin dos puntos):** «Y hasta dónde baja, el cajón mismo y nada más, lo de
  justo debajo o todo. Eso es el ámbito.» (+3 palabras). Para compensar, s02-06: «Conviene empezar en Personal y bajar
  hasta el fondo. Así salen las personas, y ningún equipo.» («Lo sensato es» → «Conviene», −2 palabras).

### 3 · MEDIA · s04-canal (`plain`, `sniff`) · el rótulo «cómo debe hacerse» encima de una contraseña robada en el cable de NOM-APP

- **Qué dice el `goal`:** NOM-APP y DC1 con el rótulo fijo «ejemplo de cómo debe hacerse (lección op5m1) · no es la
  configuración actual de NOM-APP»; en `sniff`, en ese mismo cable, alguien copia una contraseña legible.
- **Qué está mal:** la imagen contradice su propio rótulo: lo que se ve en `plain` y `sniff` es justo lo que **no**
  debe hacerse. NOM-APP puede ser el hilo de la escena (diseño, `2026-11-29-redes-videos-bloque-5-design.md:30-31`), así
  que el problema es solo el rótulo, que además deja dudar de si eso es lo que hace hoy NOM-APP (`op5s2.ts:269-277`).
- **Arreglo (`goal` s04-canal):** los hosts se quedan. En `bind`, `plain` y `sniff`, el rótulo fijo pasa a ser «si no se
  protege el canal · ejemplo de riesgo, no la configuración actual de NOM-APP»; el rótulo «ejemplo de cómo debe hacerse
  (lección op5m1) · no es la configuración actual de NOM-APP» entra en `starttls`, con el candado, y se queda hasta el
  final de la escena. La voz no cambia (ya habla en condicional, «Si nadie protege el camino…»).

### 4 · BAJA · s04-05 · «Solo lo recoge el registro de puertos» mientras la pantalla dice que Microsoft lo documenta

- **Qué dice:** «Curiosamente, ninguna norma de LDAP lo define. Solo lo recoge el registro de puertos.» A la vez, el
  rótulo `iana` enseña «‹LDAP SSL›, TCP 636 · valor del fabricante: Microsoft».
- **Qué está mal:** la lección dice que el 636 figura «en el registro de IANA y en la documentación de Microsoft»
  (`op5-m1.ts:21`, `:314`; `dosMS:125`). El «solo» es cierto entre normas, pero suena a que nadie más lo recoge, y choca
  con el rótulo que se ve en ese momento.
- **Arreglo:** «Curiosamente, ninguna norma de LDAP lo define. Lo recoge el registro de puertos.» (−1 palabra).

### 5 · BAJA · s05-03 · «se cifra en cuanto se pide»

- **Qué dice:** «El trescientos ochenta y nueve empieza en claro, pero esa conversación se cifra en cuanto se pide.»
- **Qué está mal:** la respuesta a StartTLS también va en claro; TLS empieza después de la respuesta
  (`op5-m1.ts:322`, `:369-370`). Es lo que la propia pregunta 2 decide («la petición … y su respuesta»), así que la
  trampa no debería desdibujarlo.
- **Arreglo:** «…pero esa conversación se cifra en cuanto el directorio dice que sí.» (+3 palabras).

### 6 · BAJA · s06-binds (`svc`, `second`) · numeración distinta de la lección

- **Qué dice el `goal`:** «1 · Bind · svc-nominas», «2 · Search», «3 · Bind · CN=Ana Ruiz…», con el candado ya puesto.
- **Qué está mal:** en la secuencia de la lección el 1 es StartTLS, 2 el Bind de `svc-nominas`, 3 el Search, 4 el Bind
  de la persona y 5 el Unbind (`op5-m1.ts:369-385`). Quien vaya del vídeo a la lección encuentra los números corridos.
- **Arreglo:** numerar como la lección: «1 · StartTLS ✓» en pequeño junto al candado, y después «2 · Bind
  svc-nominas», «3 · Search», «4 · Bind CN=Ana Ruiz… · la contraseña tecleada». Opcional, para cerrar el bucle con
  `:382`: en `rule-c` (después de la pregunta 3, no antes, para no dar la respuesta) volver a enseñar la línea 4 con
  «(comprobada no vacía)».

**Nota de duración (no es hallazgo):** los hallazgos 1, 2, 4 y 5 suman +4 palabras netas (+1, +1, −1, +3), poco más de
1 s sobre los 332,9 s estimados. El recorte previsto en R28 («Curiosamente…», s04-05) sigue siendo el primero.

### Lo que está bien y no hay que tocar (`ldap-arcedo`)

- Las tres preguntas tienen una sola respuesta: P1 (DN = RDN + DN del padre, `:65`; ModifyDN con `newSuperior`, `:144`),
  P2 (solo la ExtendedRequest/Response de StartTLS va en claro, `:322`, `:369-370`; «mensajes LDAP» descarta el saludo
  TLS) y P3 (el cliente impide la contraseña vacía, RFC 4513 §5.1.2 y §6.3.1, `:188`, `:358`, `dos:165`, `:169`; las
  otras tres opciones son buenas prácticas que no cortan este fallo). Ninguna repite un check (`:116`, `:156`, `:196`,
  `:260`, `:335`), el quiz (q2, q5, q6, q7), `fco501`/`fco502`/`fco503` ni las tareas f3t2/f3t3 de `op5s2`
  (`op5s2.ts:590`, `:611`).
- Citas de pantalla correctas: RFC 4514 (DN de la hoja a la raíz), RFC 4512 §2.3.1 (RDN único entre hermanas), RFC 4511
  §6 (bind simple en claro), §4.14 (StartTLS), RFC 4513 §3.1.1 (primero StartTLS), §5.1.2 (no autenticado, anónimo,
  `unwillingToPerform` 53), §6.3.1, RFC 4511 §4.3 (Unbind), §4.9 (ModifyDN), códigos 0 y 49; IANA `ldaps` «ldap protocol
  over TLS/SSL (was sldap)» sin RFC (`dos:232`, `:238`).
- Rótulos «valor del fabricante: Microsoft» presentes donde tocan: `userPrincipalName`, «LDAP SSL» TCP 636 y la firma
  LDAP («solo sesiones SASL sin TLS en el 389 · no protege los binds simples», `dosMS:310`). La voz no nombra a
  Microsoft ni a IANA, y «firmar no es cifrar» se dice en general, que es cierto.
- Datos del Consorcio fieles a §7c/§7f: NOM-APP `10.20.72.14` en el CPD, DC1 `.11`, DC2 `.12`, `ad.arcedo.example`, el
  árbol de OU completo, `CN=svc-nominas,OU=Cuentas de servicio,…`, la búsqueda del ejemplo (`OU=Personal`,
  `wholeSubtree`, `sizeLimit` 2, UPN), «DC1 y DC2 … CA interna … aceptan LDAPS». El gancho («no guarda las contraseñas
  de quien entra») respeta que la de `svc-nominas` sí está guardada.
- La aclaración «DC= es un componente de dominio, no DC1 ni DC2» (`:65`) y la ausencia de códigos de AD para cuentas
  bloqueadas (`:300`, `reg` §9.109).

---

## `dominio-arcedo` (op5m2)

### 1 · MEDIA · s04-01 / `question` 1 / s04-02 · «Nada de lo que tenía» es más de lo que dice la fuente

- **Qué dice:** respuesta «Nada de lo que tenía: es otra entidad de seguridad, con otro SID»; voz s04-02 «Nada de lo
  que tenía la antigua».
- **Qué está mal:** la lección solo dice que la cuenta recreada «es otra entidad de seguridad, con otro SID»
  (`op5-m2.ts:174`; `dosMS` A16). «Nada» es absoluto y discutible: la cuenta nueva tiene el mismo nombre, UPN y OU (lo
  dice el propio enunciado), y una aplicación que autorice por nombre de inicio de sesión (como el filtro
  `(sAMAccountName=%u)` de NOM-APP, `reg` §7f) la reconocería como la antigua. La ficha R29 §9 ya admite que es
  deducción. «Ni grupos ni permisos» también se deduce de `:174` (son de la otra entidad, que se identifica por SID),
  pero es la deducción más corta y la que se sostiene; que la ficha R29 §9 lo siga diciendo así.
- **Arreglo:**
  - Opción 3: «Ni sus grupos ni sus permisos: es otra entidad de seguridad, con otro SID».
  - `why`: «Un SID nunca se reutiliza: la cuenta nueva es otra entidad de seguridad, y grupos y permisos eran de la
    antigua».
  - Voz s04-02: «Ni sus grupos ni sus permisos. Es otra cuenta, con otro SID, como el socio que vuelve y estrena número.»
  - Storyboard `ok-1`: «se marca la correcta (ni grupos ni permisos: otra entidad de seguridad, con otro SID)».

### 2 · MEDIA · s05-02 · «Por eso se dice que es multimaestro» cuelga de la regla equivocada

- **Qué dice:** «Si dos cambios chocan, gana el último que escribió. Por eso se dice que es multimaestro.»
- **Qué está mal:** multimaestro significa que cualquier DC acepta cambios (`op5-m2.ts:87`; `dosMS` A5); «gana la
  última escritura» es cómo se resuelven los choques, no el motivo del nombre. Tal como está, la causa es falsa.
- **Arreglo:** s05-01 «¿Y quién escribe en el directorio? Cualquier controlador, por eso se dice que es multimaestro. El
  cambio se hace en uno y se copia a los demás.» · s05-02 «Si dos cambios chocan, gana el último que escribió.»
  (mismas palabras).

### 3 · BAJA · s05-05 · el maestro RID no da números a las cuentas

- **Qué dice:** «Otro reparte los números de las cuentas nuevas, en talonarios de quinientos.»
- **Qué está mal:** el maestro RID reparte **bloques a los DC**, y es cada DC el que da el RID a la cuenta
  (`op5-m2.ts:110`, `:117`, `:169`). La pregunta 2 depende justo de eso (DC2 crea la cuenta con su talonario), así que
  conviene decirlo bien antes.
- **Arreglo:** «Otro reparte a los controladores los números para las cuentas nuevas, en talonarios de quinientos.»
  (+2 palabras).

### 4 · BAJA · s09-07 · «para darles directivas distintas» da por hecho que existen

- **Qué dice:** «Sí que separa puestos y servidores en cajones distintos, para darles directivas distintas.»
- **Qué está mal:** la lección dice que la separación «permite» vincular directivas distintas y que qué GPO hay no está
  fijado (`op5-m2.ts:245`; `reg` §9.121). La frase anterior ya dice «no está fijado qué directivas hay»; esta lo
  contradice a medias.
- **Arreglo:** «…en cajones distintos, para poder darles directivas distintas.» (+1 palabra).

### 5 · BAJA · rótulos «valor del fabricante: Microsoft» que faltan

- **s07-grupos `types`:** las dos columnas «seguridad / distribución» son de Microsoft (`op5-m2.ts:194`, página
  «Active Directory security groups»), pero la esquina solo se pide para la tabla de ámbitos. **Arreglo:** «Esquina fija
  durante toda la escena: valor del fabricante: Microsoft», salvo el rótulo `habit`, que lleva el suyo.
- **s11-claves `notou`:** «la PSO no se pone al cajón; va a las cuentas o a un grupo» es comportamiento de Microsoft
  (`op5-m2.ts:287`, `:293`; `dosMS` A28) y no lleva rótulo. **Arreglo:** añadir «valor del fabricante: Microsoft» junto
  a la PSO tachada.
- **s06-p2 `talon`:** «el DC pide los RID en bloques de 500 · el SID nuevo = SID del dominio + un RID de su bloque»
  es Microsoft; la esquina del capítulo se pide en el `goal` de s05, pero el de s06 no lo dice. **Arreglo:** añadir al
  `goal` de s06 «la esquina del capítulo, valor del fabricante: Microsoft, sigue puesta».

### 6 · BAJA · s11-claves `consorcio` · filas sin valor por defecto

- **Qué dice el `goal`:** «vigencia y complejidad, ‹sin fijar› en la columna del Consorcio».
- **Qué está mal:** no dice qué va en la columna del valor por defecto para esas filas. Si se dibujan, tienen que llevar
  los de la lección: vigencia máxima **42 días**, mínima **1 día**, complejidad **Habilitado** (`op5-m2.ts:273-275`).
- **Arreglo:** «filas ‹vigencia máxima · 42 días · sin fijar›, ‹vigencia mínima · 1 día · sin fijar› y ‹requisitos de
  complejidad · Habilitado · sin fijar›».

### 7 · BAJA · s12-p5 · el solapamiento con el check `op5-m2.ts:296-308` (juicio pedido)

- **Hecho:** la respuesta correcta del check ya dice «a los objetos de usuario o a un grupo global de seguridad», y s11-05
  y s12-02 lo repiten. Quien haya hecho el check contesta P5 de memoria.
- **Juicio: aceptable, no bloquea.** El check decide «OU sí / OU no» y sus distractores son la OU, «solo Domain Admins»
  y un grupo de distribución; P5 decide entre **ámbitos** (global, local de dominio, universal, «cualquiera de
  seguridad») y su trampa viene de AGDLP, que el vídeo acaba de enseñar: es la confusión entre dos reglas distintas
  (permisos al local, PSO al global), algo que ningún ítem de la lección pregunta. No parafrasea el enunciado del check
  y tiene una sola respuesta según `:287` y `dosMS` A28. Dos ajustes para que el parecido se note menos:
  - Voz s11-05: quitar la pista del final. «Y fíjate, esa no se le pone al cajón. Va a las cuentas, o a un grupo.»
    (−3 palabras), para que «un tipo concreto» no anticipe que el ámbito importa.
  - Ficha R29, fila del check `:296-308`: dejar la justificación tal cual y añadir «Revisión de exactitud A: aceptado».

### Lo que está bien y no hay que tocar (`dominio-arcedo`)

- Las cinco preguntas tienen una sola respuesta. P2 en especial está bien cerrada: «nadie mueve los roles» quita la
  lectura de transferir el rol, el alta se puede hacer con el bloque de RID de DC2 (`:117`, `:169`), el teléfono por
  multimaestro (`:87`) y el inicio de sesión porque el KDC corre en cada DC (`:150`, `:321`); las opciones evitan
  bloqueo y cambio de contraseña. P4 (orden de vínculo más bajo, `:241`, `dosMS` A19) se distingue de q3, y P3 (un
  recurso nuevo) es el caso inverso del check `:210-222` y no pregunta la regla de q6.
- Datos del Consorcio de §7f bien citados: un solo dominio `ad.arcedo.example`, NetBIOS `ARCEDO`, sin hijos ni
  confianzas; árbol de OU; los **cinco** FSMO en DC1, que toma la hora de NTP1 y NTP2; DC1 y DC2 catálogo global;
  `GG-Nominas` → `DL-NOM-Lectura` → carpeta; directiva **12 / 24 / 10 / 15 / 15**, vigencia y complejidad sin fijar, PSO
  de **15** para las `adm-*` y «a qué se asigna no está fijado» (P5 como supuesto).
- La separación de los tres rótulos que pide la lección: valor del fabricante (FSMO con «literal» solo para esquema y
  RID y «deducido» para los otros tres, `:102`), práctica habitual (AGDLP, LSDOU, PSO) y decisión del Consorcio; el 10 y
  el contador de 15 rotulados como recomendación de las líneas base (`:283`); umbral por defecto 0 = sin bloqueo y 7
  caracteres con «documentación archivada» (`:271-278`); 0–14 frente a 0–255 solo en pantalla.
- Catálogo global en 3268/3269 con «cuál lleva SSL lo dice IANA, no la tabla de Microsoft» (`:149`), el maestro de
  infraestructura en un GC «sin problema, porque los dos DC lo son» (`:117`), Exigido como propiedad del vínculo y
  bloqueo de herencia del contenedor (`:241`), refresco 90 + 0–30 min y DC cada 5 (`:245`).
- No dice «la OU no es un límite de seguridad», que no tiene fuente (R29 §9): correcto dejarlo fuera.
- El rótulo `habit` («AGDLP … no es término de Microsoft») y la voz de s07-06 siguen al registro (`reg` §7f, fila de
  grupos), al callout `op5-m2.ts:327` y a la tarjeta `op5-cards.ts:74`: no se tocan.
- Repeticiones fuera de checks, quiz y supuestos: P4 coincide con el dorso de la tarjeta `fco510` y P5 con `fco512`, y
  `labs-op5.ts:148` usa `GG-Nominas` para RBAC; son tarjetas y un lab de otro asunto, no ítems que el brief pida evitar.
  Ninguna opción de `op5s1`/`op5s2` trata el SID, el orden de vínculo, la PSO por ámbito ni una carpeta nueva.

**Nota para el registro §9 (sin cambio en el guion):** el registro (§7f), `op5-m2.ts:327` y `op5-cards.ts:74` dicen que
AGDLP «no es término de Microsoft», pero el dosier solo afirma que no aparece en las páginas de Learn leídas
(`dosMS:174`, `:697`) y el párrafo de la lección dice eso mismo (`op5-m2.ts:207`). Si se quiere afinar, es un cambio de
registro, lección y tarjeta a la vez, no de este vídeo.
