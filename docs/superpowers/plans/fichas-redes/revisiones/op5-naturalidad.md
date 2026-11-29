# Revisión de naturalidad · bloque op5 «Identidad» (R28–R32)

Revisor de naturalidad, solo lectura, 2026-11-29. Vídeos: `ldap-arcedo` (R28, cápsula), `dominio-arcedo` (R29,
principal), `kerberos-arcedo` (R30, principal), `nube-arcedo` (R31, principal) y `mfa-arcedo` (R32, cápsula). Los he
leído juntos y comparados, con un script, con los 27 `video/*-arcedo` anteriores (op1–op4 y op6). Reglas: «Narración
hablada» (`docs/superpowers/plans/2026-09-25-lesson-videos.md:49-121`), lo que R03 corrigió en vlan-arcedo y los
informes `revisiones/op2`, `op3`, `op4` y `op6-naturalidad.md`, para no volver a meter fórmulas que ya se quitaron.

Cómo leer las citas: `dominio:98` = `video/dominio-arcedo/narration.json`, línea donde empieza el segmento. Las palabras
están contadas con un script (sin etiquetas `<…>` ni cues `{…}`) y cada propuesta lleva su **Δ** (2,7 palabras ≈ 1 s).
En las propuestas **la etiqueta de emoción `<…>` del segmento se queda como está**; solo cambia el texto. Los cues van
en el mismo orden que ahora salvo donde lo digo. Ninguna frase propuesta pasa de 20 palabras ni lleva «:» o «;».
Lo que toca contenido técnico va marcado **(a exactitud)**. Si un arreglo cambia una imagen o un texto que el `goal`
del `storyboard.json` copia literalmente, lo digo. Las entradas de pregunta que ya marcan un supuesto en voz
(«Imagina», «Pongamos», «supuesto») lo siguen marcando en las propuestas. **Alcance:** la voz. De la pantalla solo he
mirado si las tarjetas se repiten entre vídeos (no se repiten) y los anglicismos de los enunciados: «claim», «state» y
«token» son términos de la lección y del examen, y se quedan.

**Cómo se cuentan los hallazgos.** Los temas de bloque (apartado A) no cuentan aparte: cada uno se cuenta en el vídeo
donde cae el arreglo (apartado B). No hay ningún **BLOQUEA**: nada de lo que he visto es falso por cómo está dicho, ni
deja una pregunta con dos respuestas.

Valoración general: los cinco suenan a persona hablando, y bastante mejor que los bloques anteriores en lo que más se
repetía. **Ninguna de las 21 trampas usa «tienta», «despista», «suena» ni «Lo fácil»**, y casi todas dicen qué es de
verdad la opción falsa (el modelo que pedían op2 A2 y op6 A2). Las imágenes son buenas y se mantienen (la feria de
Kerberos, el archivador de dominio, el piso de alquiler y la carta sellada de nube). Lo que más pesa: los dos
principales más largos (kerberos y nube) amontonan nombres esquivados y «el fabricante»; hay cruces de imágenes entre
vídeos (club, pase, carné, cerradura); las cinco promesas usan la misma terna; y ldap pasa de 330 s.

---

## A. Temas de bloque

**A1 · Las llaves (lo que pedían juzgar los escritores).** Salen en cuatro vídeos, pero no son lo mismo:
- *dominio* («su llave se la das a quien quieras», `dominio:50`, delegar un cajón) y *kerberos* (la llave maestra que
  no va en el llavero de diario, `kerberos:420`, ligada al jefe LLAVE MAESTRA del registro) **significan lo mismo**:
  poder de administración sobre un trozo. Se refuerzan. Se quedan.
- *mfa*: la «llave de seguridad» es el nombre del objeto real. No se puede quitar.
- *nube*: la llave del aparcacoches es la imagen clásica de OAuth, y es otro objeto (un coche). Se queda.
- **Lo que sí choca:** (1) la promesa de kerberos dice «qué **llave** cierra cada cosa» (`kerberos:32`), cuando en el
  cuerpo esas son **claves** que **sellan** (krbtgt, la del servicio); así «llave» tiene dos sentidos en el mismo vídeo
  (arreglo K1). (2) mfa explica la llave atada al dominio con «la de tu portal, que solo gira en su cerradura»
  (`mfa:58`), y kerberos, dos vídeos antes, usa «cada piso tiene su cerradura» para LAPS (`kerberos:420`, `:499`). Es la
  misma imagen para dos mecanismos distintos. Es leve, porque las dos dicen «una llave, una cerradura» (arreglo
  opcional M4).

**A2 · «Cajones» en ldap y dominio.** Compartirlo **funciona**: es el mismo concepto (la OU) con la misma imagen en dos
vídeos seguidos, como la obra que op2 celebró en mpls-sara. ldap lo usa de pasada (`ldap:34`, `:58`) y dominio lo
convierte en archivador (`dominio:50`). El problema está **dentro de ldap**: ahí la OU es a la vez «cajón» y «fila»
(del teatro: butaca, fila, platea), y la pregunta 1 junta las dos y además dice «un cambio de **butaca**»
(`ldap:70`), que apunta a la respuesta falsa (lo que no cambia es justo la butaca, el RDN). Arreglo en L1. En dominio,
«cajón» sale en 14 segmentos, incluidos el resumen («Cinco cosas para el cajón») y la despedida («ocho preguntas para
abrir cajones»). Es mucho, pero es su imagen y no estorba: se queda.

**A3 · Siglas esquivadas.** En general se entiende, porque cada perífrasis va con su sigla en pantalla. Dónde funciona y
dónde no:
- *Bien, se quedan:* «la pulsera» y «la ficha» (TGT y ticket de servicio; la feria las hace naturales), «los roles de
  maestro único» (FSMO), «sincronización del hash de la contraseña» (PHS), «proveedor de identidad / de servicio»,
  «unidades organizativas», «directivas de grupo», «el control por roles», «cuentas de servicio administradas».
- *Forzado:* «su nombre principal de servicio» (`kerberos:244`) es un trabalenguas que la voz no vuelve a usar (K2);
  «el PAC de Kerberos» se dice como sigla sin explicar (`kerberos:250`, K5); «la cuenta especial del dominio» para
  krbtgt sale cuatro veces y al final ya no se sabe cuál era (K8); «la herramienta del administrador local» es la
  *respuesta* de la pregunta 5 y suena vaga (`kerberos:487`, K13); dominio anuncia «Esta forma de trabajar tiene una
  sigla» y no la dice (`dominio:262`, D2); nube no nombra la autenticación de paso, aunque nombra las otras dos (N5).
- *Basta la sigla en pantalla* (y la voz dice lo que hace): SPN, PAC, DES y triple DES, LAPS (si Lidia no da
  pronunciación), AGDLP, PKCE, SCIM, OIDC, AAL. SID y PDC (dominio) sí pueden decirse: son cortas y la voz las necesita
  en la trampa y el resumen. Solo falta su pronunciación en el léxico (pregunta abierta de R29).

**A4 · Aperturas y entradas de pregunta.**
- «Ahora,» abre 7 segmentos del bloque (dominio ×3, nube ×2, ldap ×1, kerberos ×1), tres de ellos entradas de pregunta
  («Ahora, un cambio de butaca», «Ahora, una mañana sin…», «Ahora, dos números…»). En op1–op4 y op6 ya empiezan por
  «Ahora» 33 segmentos, catorce de ellos entradas de pregunta. Arreglos en L1, D6 y N2.
- «Un detalle que…» en nube (`nube:396`) y mfa (`mfa:240`). Arreglos en N7 y M3.
- «Toca elegir defensa» (`kerberos:268`) repite la entrada de nueves «Toca elegir entre dos propuestas» (K4). «Una de
  directorio» (`kerberos:365`) es la fórmula «Una de X» que ya abre varias preguntas de op1–op4 («Una de averías»,
  «una de etiquetas», «una de pesos», «una de nombres») (K9). «Esta va de…» (`dominio:98`) es el
  «va de» que op6 A6 quitó (D4).
- «Volvamos…» sale tres veces en el bloque (kerberos ×2, ldap ×1) y ninguna en el resto (K2).
- «Falta una pieza» (`nube:457`) y «Y la última pieza» (`dominio:396`) (N8).
- Fórmula «¿Y X? Respuesta» que el validador marca: `dominio:141`, `nube:262`, `mfa:119` (D8, N9, M7).
- «Ya estás dentro» (`nube:226`) y «Ya has entrado» (`mfa:119`) abren capítulo en vídeos seguidos (M7).

**A5 · Promesas en terna.** Las cinco promesas son la misma lista de tres «qué… quién… cómo» (`ldap:28`, `dominio:32`,
`kerberos:32`, `nube:38`, `mfa:28`), el molde que op3 A6 ya señaló. Y dominio y kerberos empiezan igual: «lo abrimos».
Cambio dos, las que tienen además otro problema: kerberos (K1, la llave) y mfa (M1, «El tema es la identidad»). Las
de ldap, dominio y nube se quedan; tres ternas en cinco vídeos se aguantan.

**A6 · Trampas.** Lo dicho arriba: están bien. Solo un molde suave, «X también…, pero…», en cuatro de 21
(`kerberos:226`, `:493`, `dominio:299`, y `mfa:107` con «sí. Pero»). Cambio una (K11).

**A7 · Resúmenes y despedidas.**
- ldap cuenta el resumen en voz («Una… Dos… Y tres», `ldap:277-283`): es la fórmula de op1 que op2 R10-7 quitó a
  mpls-sara (L3).
- «Antes de cerrar sesión, cinco ideas» (`nube:487`) está muy cerca de «Cinco ideas antes de irte» (ens) (N11).
- El cierre de kerberos, «Cuando un inicio de sesión falle, busca en qué ventanilla…» (`kerberos:529`), es el molde
  «Si/Cuando X, haz Y» que op3 A3 contó cuatro veces (hora: «Cuando dos registros no casan… busca su reloj») (K10).
- «Ahora es tu turno, con las preguntas de la lección» (`nube:511`) es casi «Ahora te toca a ti, con las preguntas de la
  lección», que ya llevan rutas, subredes, trama, vlan y wan-wifi (N12). Las otras cuatro despedidas varían bien.

**A8 · Imágenes que se cruzan.**
- *«Club» con dos sentidos en dominio:* el club del número de socio es el dominio y el número, el SID (`dominio:92`).
  Dos capítulos después, «el pase se le da a un club entero» (`dominio:238`), y ahí el club es un grupo global (D1).
- *«Pase»:* en dominio es el permiso del museo (grupo de dominio local); en mfa, el token del portero (`mfa:216`,
  `:265`). Y el token ya tenía imagen en nube, la llave del aparcacoches (`nube:317`). En vídeos seguidos, «el token»
  tendría dos imágenes (M2).
- *«Carné»:* en kerberos es lo que enseñas en la entrada de la feria (`kerberos:50`, `:171`); en la trampa 1 de ldap,
  «un número de carné» es una imagen nueva que solo sale ahí (`ldap:101`), y en dominio ese número fijo desde el alta
  es «el número de socio» (L2).
- *El mismo caso en dos vídeos:* la pregunta 1 de dominio (vuelve una persona con el mismo nombre y tiene otro SID) y la
  5 de nube (el correo pasa a alguien que se llama igual; se usa el sujeto). Enseñan la misma idea, «un nombre se
  repite y el identificador no», en dos sistemas, y no se contestan copiándose. **Funciona como eco; se queda.**

**A9 · Duración.** Con todas las propuestas (incluidas las BAJA):

| Vídeo | Estimación ahora | Δ palabras | Estimación después | Tope |
| --- | --- | --- | --- | --- |
| ldap | 332,9 s | −11 | ≈ 328,8 s | 330 |
| dominio | 587,8 s | −28 | ≈ 577,4 s | 600 |
| kerberos | 595,4 s | −29 | ≈ 584,7 s | 600 |
| nube | 590,4 s | −27 | ≈ 580,4 s | 600 |
| mfa | 327,0 s | −1 | ≈ 326,6 s | 330 |

Si el escritor aplica solo las MEDIA, ldap queda en ≈ 329,9 s (−8 palabras) y conviene sumar L3 (−3).

**Avisos del validador por longitud de segmento (guía 10–26 palabras).** Bajan, pero no todos desaparecen: dominio
s04-01 pasa de 40 a 28, dominio s10-01 de 36 a 34, nube s11-01 de 31 a 28 y mfa s07-01 de 42 a 41. Esos avisos se
quedan, porque cada uno es el segmento que plantea la pregunta (el caso entero y el marcador de supuesto tienen que
caber) y ninguna frase pasa de 20 palabras. mfa s05-01 (39) se queda como está por lo mismo.

---

## B. Por vídeo

### `ldap-arcedo` (R28, cápsula, 332,9 s)

**L1 · MEDIA · s03-01 (`ldap:70`). «Ahora, un cambio de butaca.»** En el teatro de s02 la butaca es el RDN, y lo que no
cambia al moverse es justo la butaca. La entrada sopla la respuesta falsa («cambia el RDN»). Además mezcla las dos
imágenes de la OU (cambio de butaca… cambia de cajón) y abre con «Ahora,» (A4). Propuesta:
«{q1}Marta Gil cambia de fila. Se va de una oficina comarcal a la sede, y su entrada pasa a otro cajón. ¿Qué le pasa
a su nombre?» **Δ −1.** Así «fila» y «cajón» son lo mismo dicho de dos formas, y la trampa («si cambias de fila,
cambia») cierra con la misma palabra.

**L2 · MEDIA · s03-03 (`ldap:101`). «Un nombre fijo desde el alta sería un número de carné, y este no lo es.»** Es una
imagen nueva que solo sale aquí, y choca con dos del bloque: el carné de la feria (kerberos) y el número de socio, que
en dominio es justo ese número fijo desde el alta (A8). También es la frase más larga de la trampa. Propuesta:
«{trap-1}El nombre distinguido no se fija en el alta. {rule-a}Es un camino, y si cambias de fila, cambia.» **Δ −7.**

**L3 · BAJA · resumen s08-01 y s08-02 (`ldap:277`, `:283`). Ordinales en voz** (A7). Los cues `rule-1…3` ya los
numeran en pantalla.
- s08-01: «{recap}Y cerramos la conversación. {rule-1}A cada persona se la nombra por su camino, como a una butaca.»
  **Δ −1.**
- s08-02: «{rule-2}Primero el cifrado y luego la contraseña. {rule-3}Y un sí a una contraseña vacía no autentica a
  nadie.» **Δ −2.**

**Neto ldap: Δ −11 palabras (≈ −4,1 s → 328,8 s).** Con esto ya no hace falta el primer recorte que propone la ficha
(«Curiosamente…», s04-05), que puede quedarse.

### `dominio-arcedo` (R29, principal, 587,8 s)

**D1 · MEDIA · s07-03 (`dominio:238`). «Y el pase se le da a un club entero.»** El club ya era la imagen del dominio y
el número de socio, la del SID (`dominio:92`). Aquí el club es un grupo global (A8). Propuesta: «{museum}Imagínate la
taquilla de un museo con pases de grupo. La taquilla no apunta nombres, apunta el pase. {pass}Y el pase se le da a una
clase entera.» **Δ 0.** (No uso «excursión»: medidas-arcedo ya la usa como imagen). En el `goal` de s07, «un club
entero recibe un solo pase» pasa a «una clase entera recibe un solo pase».

**D2 · MEDIA · s07-06 (`dominio:262`). «Esta forma de trabajar tiene una sigla, y es costumbre del oficio…»** La voz
anuncia una sigla y no la dice, así que queda un hueco raro. El matiz («costumbre del oficio, no nombre del
fabricante») ya lo lleva el rótulo `habit`, y la pregunta 3 lo recoge en voz («Siguiendo la costumbre de la casa»).
Es además el primer recorte que propone la ficha. Arreglo: quitar s07-06 y llevar el cue `{habit}` a s07-05, que pasa
a cerrar capítulo (pausa 400):
«{join}Así, cuando alguien entra en nóminas, solo se le mete en el global. {habit}Y en la carpeta, como en la
taquilla, no se toca nada.» **Δ −17.**

**D3 · MEDIA · s05-02 (`dominio:147`). «Si dos cambios chocan, gana el último que escribió. Por eso se dice que es
multimaestro.»** El «por eso» cuelga de lo que no es: se llama multimaestro porque escribe cualquier controlador
(s05-01), no porque gane el último. Basta con dar la vuelta a las dos frases: «Por eso se dice que es multimaestro.
{last}Y si dos cambios chocan, gana el último que escribió.» **Δ +1.** **(a exactitud:** «gana el último» simplifica la
resolución de conflictos de la replicación; si el otro revisor lo da por bueno, se queda).

**D4 · MEDIA · s04-01 (`dominio:98`). Entrada de 40 palabras (aviso del validador).** «Esta va de alguien que se fue y
vuelve» dice lo mismo que la frase siguiente, y es el «va de» de op6 A6. Propuesta: «{q1}Una compañera deja el
Consorcio y borran su cuenta. Al año vuelve, y le crean otra con el mismo nombre, correo y cajón. ¿Qué conserva de la
antigua?» **Δ −12** (queda en 28; el aviso se queda, ver A9). No es un supuesto (el `tag` dice «ejemplo»), así que no
necesita marcador.

**D5 · MEDIA · s10-01 (`dominio:353`). Entrada de 36 palabras (aviso del validador).** «Dos directivas en el mismo
cajón» y «imagina dos que…» dicen dos veces lo mismo. Propuesta: «{q4}Imagina que en el cajón de los puestos hay dos
directivas que fijan el mismo ajuste, con valores distintos. Una tiene orden de vínculo uno, y la otra, dos. ¿Qué
valor recibe un puesto?» **Δ −2** (34; el aviso se queda). El «Imagina» se mantiene porque s09-07 dice que no se sabe
qué directivas tiene el Consorcio.

**D6 · BAJA · s09-01 (`dominio:305`). Tercer «Ahora,» que abre capítulo** (con s03-01 y s06-01; A4). Propuesta:
«{gpo}Llegan las directivas de grupo. Son paquetes de ajustes, y se vinculan a un sitio, al dominio o a un cajón.»
**Δ 0.** (No «Pasamos a…»: lo usa ldap s04-01).

**D7 · BAJA · s09-07 (`dominio:347`). «En el Consorcio no está fijado qué directivas hay.»** Suena a acta o a registro,
no a persona. Propuesta: «{fact}El caso no dice qué directivas tiene el Consorcio. Lo que sí hace es separar puestos y
servidores en cajones distintos, para darles directivas distintas.» **Δ +3.**

**D8 · BAJA · s05-01 (`dominio:141`). «¿Y quién escribe en el directorio? Cualquier controlador.»** Es la fórmula «¿Y X?
Respuesta» que marca el validador (A4). Propuesta: «{multi}En el directorio puede escribir cualquier controlador. El
cambio se hace en uno y se copia a los demás.» **Δ −1.** Va bien con D3: así «Por eso…» cuelga de esta frase.

**Neto dominio: Δ −28 palabras (≈ −10,4 s → 577,4 s).**

### `kerberos-arcedo` (R30, principal, 595,4 s)

**K1 · MEDIA · s01-02 (`kerberos:32`). La promesa.** Junta tres cosas: «qué llave cierra cada cosa», cuando en el cuerpo
son claves que sellan (A1); la terna «qué… qué… cómo» de los cinco vídeos (A5); y «Lo abrimos», igual que dominio.
Propuesta: «{title}Lo ha hecho Kerberos, sin que su contraseña cruce la red. {promise}Seguimos a Ana paso a paso, a ver
qué clave sella cada cosa. Y al final, cómo se protege el dominio.» **Δ −1.** (Sin «Vamos a…», que abre cuatro
promesas de op2–op6). En el `goal` de s01, el segundo chip pasa de «qué llave cierra cada cosa» a «qué clave sella cada
cosa».

**K2 · MEDIA · s07-01 (`kerberos:244`). «Volvamos a la ficha. Ana nombra el servicio con un identificador único, su
nombre principal de servicio.»** «Nombre principal de servicio» es un calco largo que la voz no vuelve a usar; el SPN ya
va en pantalla. Y es el segundo «Volvamos» del vídeo (s05-01). Propuesta: «{spn}Otra vez en la segunda ventanilla. Ana
pide la ficha por el nombre del servicio, que es único. {account}Va registrado en la cuenta del servicio, y solo en
una.» **Δ +1.** **(a exactitud:** que «el nombre del servicio, único» describa bien el SPN).

**K3 · MEDIA · s11-03 a s11-08 (`kerberos:426-456`). Seis defensas seguidas,** una por frase: estación endurecida,
usuarios protegidos, delegación, LAPS, gMSA y krbtgt. Suena a enumeración leída (regla 8: una lista de más de tres va a
pantalla), y es el vídeo más pegado al tope. La pregunta 5 usa LAPS y gMSA, y la trampa 3 anuncia krbtgt («sale al
final»), así que esas se quedan. La que no vuelve en ningún sitio es la delegación. Arreglo: **quitar s11-05**
(«Delegar es dejar que un servicio actúe…», `kerberos:438`), **Δ −23**, y, como s11-04 dice «no se delegan» y ya nadie
lo explica, glosarlo ahí: «{protected}Esas cuentas pueden ir al grupo de usuarios protegidos. No usan NTLM, ningún
servicio actúa en su nombre y su pulsera no se renueva más allá de cuatro horas. {nosvc}Las de servicio, nunca.»
**Δ +3** (a exactitud). Total **Δ −20**. Las tres filas de delegación del `goal` salen de la escena o se quedan sin
voz, bajo `protected`; el rótulo de usuarios protegidos puede seguir diciendo «no se delegan».
**(Al coordinador:** la ficha propone recortar antes s09-05, s05-03 y s02-02, pero s05-03 trae de vuelta la feria
(regla 6) y s02-02 presenta las ventanillas en las que se apoya el cierre. Esto queda en la lección).

**K4 · BAJA · s08-01 (`kerberos:268`). «Toca elegir defensa. Pongamos que…»** «Toca elegir» ya abre la pregunta de
nueves (A4). Propuesta, que conserva el marcador de supuesto: «{q3}Pongamos que un análisis da la alarma. La cuenta de
una aplicación interna está expuesta al kerberoasting. ¿Qué cambio documenta el fabricante?» **Δ −3.**

**K5 · BAJA · s07-02 (`kerberos:250`). «Dentro va el PAC de Kerberos…»** La sigla se dice sin explicar y no tiene léxico.
La idea es que los grupos viajan en la ficha. Propuesta: «{pac}Y dentro de la ficha van los grupos de Ana. Así el
servidor no pregunta al controlador en cada conexión.» **Δ −2.** «PAC» va en el rótulo `pac`.

**K6 · BAJA · s07-04 (`kerberos:262`). «el DES, el triple DES y RC4»:** tres siglas seguidas. Solo RC4 vuelve (pregunta
3). Propuesta: «{ciphers}Por eso importa con qué se cifran. Las normas de Kerberos ya desaconsejan los cifrados viejos,
RC4 incluido. {aes}Lo que queda es AES.» **Δ −2.** DES y triple DES, en pantalla. **(a exactitud)**

**K7 · BAJA · s02-03 (`kerberos:50`). «En la entrada… en la caseta…»** y, justo después, la voz habla de «la primera
ventanilla» y «la segunda» (s02-02, s02-04, s07, y el cierre «en qué ventanilla se ha quedado»). Son dos juegos de
nombres para los mismos dos sitios. Propuesta: «{fair}Es como un recinto de ferias. En la primera ventanilla enseñas el
carné y te ponen una pulsera. Con ella, en la segunda, te dan una ficha por atracción.» **Δ +1.** En el `goal` de s02,
la entrada y la caseta se rotulan «ventanilla 1» y «ventanilla 2».

**K8 · BAJA · s11-08 (`kerberos:456`). «la clave de la cuenta especial se cambia dos veces»:** es la cuarta «cuenta
especial» y, a estas alturas, no se sabe cuál era. Atarla a la imagen la devuelve. Además la primera frase tiene 22
palabras. Propuesta: «{krbtgt2}Y si comprometen un controlador, la clave que sella las pulseras se cambia dos veces.
Entre una y otra, diez horas. Lo pide la guía de recuperación.» **Δ +1.**

**K9 · BAJA · s10-01 (`kerberos:365`). «Una de directorio.»** Es la fórmula «Una de X» (A4). Se quita y se entra directo:
«{q4}Los controladores ya cifran el LDAP con TLS, y alguien propone exigir además el enlace de canal. ¿Qué se gana?»
**Δ −3.**

**K10 · BAJA · s13-04 (`kerberos:529`). Cierre con el molde «Cuando X, busca Y»** (op3 A3; hora, dhcp, vlan). Propuesta,
con la idea que abre el vídeo: «{phrase}En esta feria, la contraseña nunca sale del puesto. Solo viajan papeles
sellados. {next}El siguiente paso es tuyo, {endcard}en el cuestionario de la lección.» **Δ 0.** El `goal` de s13
copia la frase antigua en el rótulo `phrase`: se cambia por la nueva.

**K11 · BAJA · s12-03 (`kerberos:493`). Trampa «también…, pero…»** (A6), la segunda del vídeo con ese molde (s06-03).
Propuesta: «{trap-5}Las cuentas de servicio administradas cambian solas de contraseña, pero son para servicios. El
administrador del puesto es otra cuenta.» **Δ −1.**

**K12 · BAJA · s03-01, s03-04 (`kerberos:86`, `:104`). «El ticket» y «un ticket copiado»** son la ficha de la feria, pero
ahí la voz deja la imagen y vuelve al término. Para que la nota fresca se pegue a la ficha:
- s03-01: «{copy}Ahora, un problema. La ficha viaja tal cual en cada petición, cifrada, pero se puede copiar.» **Δ 0.**
- s03-04: «{skew}Y una con la hora muy desviada, también. O sea, que una ficha copiada, sin nota fresca, no abre
  nada.» **Δ 0.**
La tarjeta y `rule-a` («El ticket se puede copiar…») pueden quedarse con «ticket», que es el término del examen.

**K13 · BAJA · s12-02 (`kerberos:487`). «La herramienta del administrador local.»** Es la respuesta de la pregunta 5 y
suena vaga. Si Lidia contesta la pregunta abierta 2 de R30 y da pronunciación para LAPS (se lee como palabra, «laps»):
«{ok-5}LAPS, la herramienta del administrador local. Guarda una contraseña distinta en cada equipo y la rota, así que la
de uno no abre los demás.» **Δ +1.** Si no, se queda como está. (No lo sumo al neto).

**Neto kerberos: Δ −29 palabras (≈ −10,7 s → 584,7 s).**

### `nube-arcedo` (R31, principal, 590,4 s)

**N1 · MEDIA · «el fabricante» seis veces** (`nube:56`, `:62`, `:86`, `:117`, `:177`, `:493`). El bloque entero lo dice
11 veces y el resto de vídeos, 3. Seis en un vídeo suena a evasiva. Se quedan las de s02-04 («lo que documenta el
fabricante… es una deducción») y s04-08 («El fabricante recomienda la primera»), que son atribuciones de verdad. El resto:
- s02-03: «{tenant}En la nube hay otro directorio, donde cada organización abre su inquilino. Y no es el de casa subido
  allí.» **Δ −3.**
- s02-07: «{ds}Y para lo de antes hay un servicio aparte, con un dominio que no administras tú.» **Δ 0.** Cuadra con el
  piso de alquiler («la caldera ya no la tocas tú»). **(a exactitud:** dominio administrado).
- s13-02 (`nube:493`): **quitar el segmento.** Repite la lista de cuatro de s02-04, no tiene cue y alarga el resumen;
  `rule-1` («El directorio de la nube no es el de casa») ya basta. **Δ −16.**
- s03-02: ver N3.

**N2 · MEDIA · «supuesto» cuatro veces en voz** (`nube:32`, `:92`, `:135`, `:189`), además del rótulo fijo de s01.
El supuesto se anuncia bien en s01-02. Además, en s05-01 «En el supuesto, el dominio bloquea…
tras diez fallos» presenta como supuesto un dato real del Consorcio (el escenario dice «dato del Consorcio»). Se queda
el de s04-01 («En el supuesto, una herramienta copia…»), y s03-01 lo dice más corto.
- s03-01: «{q1}Arrancamos con unos portátiles, siempre en el supuesto. El Consorcio los une a su inquilino, no al
  dominio. ¿Cómo se gestionan?» **Δ −3.**
- s05-01: «{q2}Dos números que cuadrar. El dominio bloquea una cuenta tras diez fallos, y la nube trae diez de fábrica.
  ¿Qué haces con el umbral de la nube?» **Δ +2** (quita también el «Ahora,» de A4 y dice de qué umbral se habla; «¿Qué
  haces?» a secas quedaba abierto).

**N3 · MEDIA · s03-02 (`nube:117`). «…y con el acceso condicional.»** El término se usa sin explicar, y lo explica mfa,
que va después (op5m5). En la respuesta sobra: la opción de pantalla ya lo lleva. Propuesta: «{ok-1}Con la gestión de
dispositivos de la propia nube. Su nombre comercial lo tienes en pantalla.» **Δ −3.** **(a exactitud)**

**N4 · MEDIA · s11-01 (`nube:420`). Entrada de 31 palabras (aviso del validador) y pregunta poco clara.** «¿Con qué dato
del token guardas las cuentas?» no se entiende a la primera: lo que se pregunta es qué dato identifica la cuenta. Y
«En otra organización» sale en s09-01 y s11-01 seguidos.
- s11-01: «{q5}Un buzón con dueño nuevo. En otra organización, el correo de quien se va pasa a alguien que se llama
  igual. ¿Qué dato del token identifica la cuenta?» **Δ −3** (28; el aviso se queda, ver A9).
- s09-01 (`nube:359`): «{q4}Un polizón en el móvil, también fuera del Consorcio. Una aplicación móvil usa este flujo
  con su extensión. Un programa malicioso se queda con el código. ¿Por qué no le sirve?» **Δ +1.**

**N5 · BAJA · s04-06 (`nube:165`). La segunda forma no tiene nombre en voz,** y la primera y la tercera sí (regla 3:
idea y luego nombre). Propuesta: añadir al final «Es la autenticación de paso a través.» **Δ +7.** Es el nombre que usa la
lección (`src/data/opo/op5-m4.ts:111`).

**N6 · BAJA · s08-06 (`nube:341`). «Ese método seguro hay que pedirlo siempre.»** No tiene antecedente: la voz no ha dicho
que haya dos métodos. Es el segundo recorte que propone la ficha, y el rótulo lo dice. Propuesta: «{challenge}Y al pedir
el código solo manda un resumen de él, hecho con un hash.» **Δ −7.**

**N7 · BAJA · s10-01 (`nube:396`). «Un detalle que se pasa por alto»** repite la entrada de mfa (A4), y «el servidor de
recursos» sale sin presentar (en s08 solo se presentó el servidor de autorización). Propuesta: «{who}Y aquí se confunde
mucha gente. El token de acceso va al servidor que guarda los datos. Dice qué puede hacer la aplicación, no quién
eres.» **Δ 0.** **(a exactitud)**

**N8 · BAJA · s12-01 (`nube:457`). «Falta una pieza.»** Choca con «Y la última pieza» de dominio (A4). Propuesta:
«{exists}Y ahora, lo menos vistoso. Para entrar en una aplicación, tu cuenta tiene que existir allí. Y tiene que
desaparecer cuando te vas.» **Δ +2.** (El humor va en el marco, no en el dato).

**N9 · BAJA · s06-06 (`nube:262`). «¿Y cómo reconoce la empresa el sello? Porque…»** es la fórmula «¿Y X?» (A4).
Propuesta: «{metadata}La empresa reconoce el sello porque tiene archivada una muestra. Son los metadatos, que llevan la
clave pública de quien firma.» **Δ −2.**

**N10 · BAJA · s12-04 (`nube:475`). «Es justo la cuenta que nadie dio de baja»** repite la frase anterior. Propuesta para
la segunda frase: «{nobody}Y una cuenta olvidada es una puerta abierta.» **Δ −1.**

**N11 · BAJA · s13-01 (`nube:487`). «Antes de cerrar sesión, cinco ideas»** se parece mucho a «Cinco ideas antes de irte»
(ens) (A7). Propuesta: «{recap}Antes de cerrar sesión, un último vistazo. {rule-1}El directorio de la nube no es el
de casa.» **Δ +1.** (No «lo esencial», que op3 A5 ya quitó).

**N12 · BAJA · s13-05 (`nube:511`). «Ahora es tu turno, con las preguntas de la lección»** (A7). Propuesta para la
despedida: «{next}Lo comprobarás {endcard}en las preguntas de la lección.» **Δ −2.** (No «a practicar», que ya usan
campus y capa4). La frase final («quién responde de
ti y quién se fía de su palabra») es de las mejores del bloque y se queda.

**Neto nube: Δ −27 palabras (≈ −10,0 s → 580,4 s).**

### `mfa-arcedo` (R32, cápsula, 327,0 s)

**M1 · MEDIA · s01-02 (`mfa:28`). «El tema es la identidad.»** Suena a titular leído, y la promesa es la terna de los
cinco (A5). Propuesta, enganchada a «no todo segundo factor aguanta» de s01-01: «{title}¿Cuál aguanta? {promise}Lo
vemos, y también, ya dentro, quién decide lo que abres y qué reglas pueden pedirte algo más.» **Δ −4.** (Sin «Vamos a
ver…», que abre cuatro promesas de op2–op6). Los tres chips del
`goal` pueden quedarse como están: las tres ideas son las mismas.

**M2 · MEDIA · s06-03 y s07-02 (`mfa:216`, `:265`). El token como «pase».** Dos vídeos antes, el token es la llave del
aparcacoches (`nube:317`), y en dominio «el pase» es el permiso del museo (A8). Además «A quien pasa le da un pase»
suena a trabalenguas. El portero se queda; el token se dice sin imagen nueva.
- s06-03: «{porter}Como el portero de unas oficinas, que te deja pasar, te pide algo más o te para. Y a quien entra le
  da un token.» **Δ −1.**
- s07-02: «{ok-3}Porque las reglas del grupo no le alcanzan hasta que tenga un token nuevo. Sigue con el de antes.»
  **Δ −1.**
En el `goal` de s06 y s07, el colgante puede seguir dibujado con el rótulo «token»; lo que cambia es que la voz ya no lo
llama pase.

**M3 · MEDIA · s07-01 (`mfa:240`). «Un detalle que pilla a muchos»** repite la entrada de nube s10-01 (A4).
Propuesta, que conserva el marcador de supuesto: «{q3}Esta pilla a muchos, y seguimos en el supuesto. Una regla activa
pide al grupo de administración un factor resistente al phishing. Meten en el grupo a un técnico con la sesión
abierta, y no le piden la llave. ¿Por qué?» **Δ −1.** El aviso del validador (41 palabras) se queda: ver A9.

**M4 · BAJA · s02-05 (`mfa:58`). La llave del portal que solo gira en su cerradura** es casi la misma imagen que «cada
piso tiene su cerradura» de kerberos (A1). Opcional, con una imagen que además enseña el engaño (la página falsa se
parece): «{key}Una llave de seguridad funciona como la tarjeta del gimnasio. En el torno de enfrente no abre, aunque se
parezca.» **Δ +2.** Si se aplica, cambian el `goal` de s02 (la tarjeta y dos tornos en lugar de la llave del portal), el
icono del resumen («la llave del portal») y el nombre del efecto `lock` (puede quedarse, solo es el nombre). Si no se
aplica, no pasa nada grave.

**M5 · BAJA · s05-03 (`mfa:192`). «El no parece lo seguro»:** «el no» como sustantivo cuesta al oído. Propuesta:
«{trap-2}Decir que no parece lo prudente, pero la regla prohíbe juntar roles, no permisos. {rule-b}Un tercer rol con el
permiso que choca abre el agujero.» **Δ +1.**

**M6 · BAJA · s02-03 (`mfa:46`). «cuya clave»:** registro escrito. Propuesta: «{aal3}Y el tres, un autenticador
criptográfico, con una clave que no sale del aparato y que resista el phishing.» **Δ +2.**

**M7 · BAJA · s04-01 (`mfa:119`). «Ya has entrado. ¿Y qué puedes abrir?»** Es la fórmula «¿Y X?», y nube abre capítulo con
«Ya estás dentro» (A4). Propuesta: «{who}Una vez dentro, falta saber qué puedes abrir. Hay cuatro formas de decidirlo.»
**Δ +1.**

**Neto mfa: Δ −1 palabra (≈ −0,4 s → 326,6 s).** Si al grabar hiciera falta, el primer recorte de la ficha
(«como las claves de acceso», s02-06) sigue disponible.

---

## C. Lo que está bien y no hay que tocar

- **Las trampas de los cinco.** Ninguna anuncia que «tienta» o «despista»; dicen qué es de verdad la opción falsa. Las
  mejores: «Vacía y cifrada, sigue vacía» (ldap), «El emisor es solo un nombre escrito dentro de la carta. Lo que prueba
  quién la escribió es el sello» (nube), «La costumbre de los permisos no vale para las contraseñas» (dominio).
- **Kerberos:** la feria entera (carné, pulsera, ficha, «el carné se enseña antes de la pulsera»), la nota fresca como
  autenticador y la llamada del falso banco para NTLM. La pulsera y la ficha son las perífrasis mejor resueltas del
  bloque.
- **dominio:** el archivador que vuelve en directivas y PSO; el socio que vuelve y estrena número; la oficina de
  impresos y talonarios (incluida la trampa 2, «ya tiene su talonario»); «Un dominio ordenado se nota en que, para
  cambiar algo, tocas un solo sitio».
- **ldap:** el teatro para el DN, la cafetería para StartTLS («Esa frase la oye la mesa de al lado») y el cierre que
  vuelve a ella. El «Curiosamente…» de s04-05 puede quedarse si se aplican L1–L3.
- **nube:** casa frente a piso de alquiler (y que el directorio de la nube tenga «inquilino» encaja con la imagen), la
  carta de recomendación con sello, «Sello nuevo, muestra nueva», la llave del aparcacoches y el aviso de supuesto de
  s01-02.
- **mfa:** «Resistir el phishing es no depender de que notes la página falsa» y su eco en el cierre; el portero y el
  modo «solo informe» («apunta a quién habría parado»); el cajero que no puede ser su supervisor. La lista de cuatro
  modelos de acceso (s04-02 a s04-04) se queda: cada uno va con un solo rasgo y la cápsula no tiene sitio para imágenes.
- **Ganchos.** Variados y con caso: kerberos con la hora («Son las ocho y cuarto»), dominio con la persona que empieza
  mañana. Que cuatro de los cinco nombren «el Consorcio de Arcedo» en la primera frase es la marca de la serie.
- **Cajones compartidos** entre ldap y dominio (A2) y **llaves** de dominio, kerberos y nube (A1).
- Las preguntas «fuera del Consorcio» lo dicen en voz y en el `tag`, sin repetir siempre la misma fórmula.
