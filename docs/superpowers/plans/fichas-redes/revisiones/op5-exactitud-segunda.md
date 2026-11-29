# Segunda pasada de exactitud · op5 «Identidad» · arreglos del 2026-11-29

Revisión de solo lectura sobre `git diff 1d75639f 644e095b -- video/` (borrador → arreglado) de `ldap-arcedo`,
`dominio-arcedo`, `kerberos-arcedo`, `nube-arcedo` y `mfa-arcedo`, con las fichas R28–R32 («Revisiones aplicadas») y
los informes `op5-exactitud-a/b/c.md`. Contrastado con `src/data/opo/op5-m1..m5.ts`, los dos dosieres op5, el
registro `canon/arcedo.md` §7f, `op5s1`, `op5s2`, `labs-op5.ts` y `op5-cards.ts`. La regla del bloqueo inteligente,
releída hoy en la página original de Microsoft («Prevent attacks using smart lockout», ms.date 2026-06-03).

Resumen: **0 BLOQUEA · 2 MEDIA · 7 BAJA.** Todos los BLOQUEA y MEDIA de la primera pasada están arreglados de verdad,
salvo un matiz de M2 de `mfa-arcedo` (BAJA abajo). Ninguna pregunta cambiada ha pasado a tener dos respuestas, y
ninguna repite un check, el quiz, `op5s1`/`op5s2` ni los labs.

---

## Duraciones (`build-timeline.mjs --estimate`; lo generado se ha borrado después)

| Vídeo | Perfil | Estimado | Ventana | Estado |
|---|---|---|---|---|
| ldap-arcedo | caso-yt | 330,9 s | 240–330 s | **0,9 s fuera** (aviso del validador) |
| dominio-arcedo | caso-principal-yt | 574,7 s | ≤ 600 s | dentro |
| kerberos-arcedo | caso-principal-yt | 581,0 s | ≤ 600 s | dentro |
| nube-arcedo | caso-principal-yt | 586,1 s | ≤ 600 s | dentro |
| mfa-arcedo | caso-yt | 328,6 s | 240–330 s | dentro, 1,4 s de margen |

---

## MEDIA

### 1 · MEDIA · `ldap-arcedo` · total 330,9 s, fuera de la ventana de `caso-yt`

- **Qué pasa:** el validador avisa «total length 05:30 (330.9 s) is outside the "caso-yt" window». Los arreglos
  netos (+3 en s02-05, +3 en s05-03, −2 en s02-06, −1 en s04-05, −2 en s08) bajaron de 332,9 a 330,9 s, pero no
  bastan.
- **Arreglo (≈ −2 s, sin tocar hechos):** s04-05 «Curiosamente, ninguna norma de LDAP lo define…» → «Ninguna norma de
  LDAP lo define. Lo recoge el registro de puertos.» (el recorte que ya preveía R28) y s06-01 «Volvamos al principio.
  ¿Cómo comprueba…» → «¿Cómo comprueba la aplicación una contraseña que no guarda? En dos pasos.» (−4 palabras en
  total, ≈ −1,5 s más la pausa de la frase). Si no llega, quitar de s08-03 «Que no lo oiga la mesa de al lado.»

### 2 · MEDIA · `nube-arcedo` P2 · ahora el vídeo contradice a la lección (fuera del vídeo, pero bloquea publicar sin la errata)

- **Comprobado contra Microsoft:** la regla está bajo «When using pass-through authentication, the following
  considerations apply»: umbral de Entra «must be **less**» que el de AD DS, con el de AD DS «at least two or three
  times greater», y duración de Entra «must be **longer**» que la de AD DS. El párrafo anterior solo dice que el
  bloqueo inteligente se puede integrar con PHS o PTA. El replanteo con PTA es correcto: s04-07 nombra la segunda
  manera antes de la pregunta, «con la segunda manera» de s05-01 la identifica, el escenario y `q` dicen PTA, y la
  única respuesta es «Bajarlo a 5» (10/5 = 2; 10/10 = 1 no es menor; 20 invierte la regla; «quitarlo» es imposible,
  «Smart lockout is always on»). El rótulo `rule-b` incluye ya «al menos» y la regla de la duración.
- **Qué falla:** el callout `op5-m4.ts:136` sigue diciendo «Si un día hubiera inquilino con PHS… no cumpliría lo que
  pide Microsoft para el híbrido», y `:130` «en híbrido Microsoft pide…». Quien pase del vídeo a la lección encuentra
  la misma regla atada a otro método. El registro (`arcedo.md:557`) y el dosier (`ms:465`) dicen lo mismo.
- **Arreglo:** antes de publicar el vídeo (o en el mismo PR que lo enlace), aplicar la errata que ya propuso la
  primera pasada: `op5-m4.ts:130` «y, **con PTA**, Microsoft pide que su umbral sea **menor** que el de AD DS, que el
  de AD DS sea al menos dos o tres veces mayor y que la duración del bloqueo de Entra sea **más larga** que la del AD»;
  reescribir `:136` para PTA (con PHS los fallos no llegan al dominio; con PTA tampoco cuadra la duración: 60 s de
  Entra frente a 15 min del dominio); corregir `ms:465` y `arcedo.md:557` y cerrar el punto en §9.

---

## BAJA

### 3 · BAJA · `kerberos-arcedo` s03-01 → s03-02 · el pronombre quedó colgando

- **Qué dice:** s03-01 pasó a «**La ficha** viaja tal cual en cada petición, cifrada…», pero s03-02 sigue con «Por eso
  Ana **lo** acompaña de una nota…, cifrada con la clave de sesión que recibió con **el ticket**». El «lo» ya no tiene
  antecedente masculino.
- **Arreglo:** s03-02 «Por eso Ana **la** acompaña de una nota con la hora, cifrada con la clave de sesión que recibió
  con la ficha.»

### 4 · BAJA · `kerberos-arcedo` s13-04 · la frase final nueva se pasa

- **Qué dice:** «En esta feria, la contraseña nunca sale del puesto. Solo viajan papeles sellados.»
- **Qué está mal:** el propio vídeo dice en s05-01 que «la petición de Ana va en claro» (`KRB_AS_REQ`, `op5-m3.ts:53`),
  y el `KRB_ERROR` va sin cifrar (`:271`); no todo lo que viaja va sellado. Y «nunca» choca con el 464 que el vídeo
  presenta como el del cambio de contraseña, donde la contraseña nueva sí viaja (cifrada). La idea buena (al entrar, la
  contraseña no cruza la red) ya la dicen s01-02 y s02-01.
- **Arreglo (voz y rótulo `phrase`):** «En esta feria, para entrar, la contraseña no sale del puesto. Viajan la
  pulsera, las fichas y las notas.»

### 5 · BAJA · `nube-arcedo` s02-07 · «un dominio que no administras tú»

- **Qué dice:** «Y para lo de antes hay un servicio aparte, con un dominio que no administras tú.»
- **Qué está mal:** la lección dice «dominio administrado» y, en la tabla, que con Entra Domain Services los equipos se
  gestionan con **directiva de grupo** (`op5-m4.ts:61`, `:71`, `:433`): algo sí administras. Lo que no llevas tú son
  los controladores. Quitar «el fabricante» (decisión de naturalidad) dejó la frase más absoluta que la fuente.
- **Arreglo:** «Y para lo de antes hay un servicio aparte, un dominio cuyos controladores no mantienes tú.»

### 6 · BAJA · `nube-arcedo` s05-02 · falta «al menos»

- **Qué dice:** «Y el del dominio, dos o tres veces mayor.»
- **Qué está mal:** Microsoft dice «at least two or three times greater»; el rótulo `rule-b` ya lleva «al menos». Con
  la respuesta no cambia nada (10 es el doble de 5), pero dicho así suena a rango cerrado.
- **Arreglo:** «Y el del dominio, al menos dos o tres veces mayor.» (+2 palabras; `nube` tiene 14 s de margen).

### 7 · BAJA · `mfa-arcedo` P2 · M2 aplicado a medias

- **Qué se aplicó:** la herencia queda fuera («con el permiso de aprobar asignado directamente, sin herencia»), que era
  lo que hacía defendible el «No». Bien, y respaldado por NISTIR 7316 §3.4.5 (dosier `:628`; `op5-m5.ts:240`).
- **Qué falta:** la primera pasada pedía también «y nadie lo declara excluyente con «Prepara»». Sin eso, quien piense
  que al crear el rol se añadió la restricción puede defender «No». La opción marcada lo insinúa («la regla solo
  excluye los dos roles originales»), pero el escenario debería cerrarlo.
- **Arreglo (`scenario`, sin tocar la voz):** «Supuesto: «Prepara» y «Aprueba» son excluyentes (estática). Se crea
  «Revisión», con el permiso de aprobar asignado directamente, sin herencia, y la regla no se toca.»

### 8 · BAJA · `kerberos-arcedo` s08-04 · rótulo coherente, voz bien (sin cambio, solo constancia)

- La voz «Con RC4, el ataque lo tiene más fácil. Mejor AES.», la tarjeta «Kerberoasting: RC4 lo facilita. Microsoft:
  pasar a AES», el `why` («pasar a AES lo dificulta»), s08-02 («El fabricante dice que eso ayuda») y s13-02 («mejor AES
  que RC4») ya dicen lo que respalda Microsoft («helps protect») y la lección (`op5-m3.ts:143`, «mitigación»). La
  respuesta de P3 sigue siendo única. Solo un detalle: el rótulo `rule-c` dice «Microsoft: AES ayuda (helps protect)»,
  mezcla de idiomas en pantalla. **Arreglo opcional:** «Microsoft: AES ayuda a proteger».

### 9 · BAJA · ficha R29 · nota cruzada caducada que la primera pasada pidió cambiar

- **Qué dice:** `R29-op5m2.md:116`, en la pregunta 1: «La persona no tiene nombre: **Pablo Sanz ya se cambia de OU en
  `ldap-arcedo`** y Marta Gil trabaja en `op5s2`.» Y `:224-225`: «para no contradecir `ldap-arcedo` (Pablo se cambia de
  OU)…». R28 sí se corrigió (`:127-129`).
- **Arreglo:** en las dos líneas, «Marta Gil se traslada (supuesto) en `ldap-arcedo`, sin tocar su oficina en
  `op5s2`».

---

## Comprobado y bien (no tocar)

**Hallazgos de la primera pasada, arreglados de verdad**

- `ldap-arcedo` A1 (P1 como supuesto: `tag`, escenario «Supuesto:», voz «Supón que…», rótulo «traslado inventado (en
  op5s2 Marta Gil sigue en su oficina)»), A2 («el cajón mismo y nada más» = `baseObject`, `op5-m1.ts:212`), A3 (rótulo
  de riesgo en `bind`/`plain`/`sniff` y «cómo debe hacerse» desde `starttls`), A4–A6 (sin «solo», «en cuanto el
  directorio dice que sí», numeración 1–4 de `op5-m1.ts:369-385`). s03-03 nuevo («El nombre distinguido no se fija en
  el alta… si la entrada cambia de cajón, cambia con ella») es la trampa bien explicada.
- `dominio-arcedo` A1 (opción 3 «Ni grupos ni permisos…», `why`, s04-02, `ok-1`; las otras tres siguen siendo falsas:
  P1 tiene una respuesta), A2 (multimaestro = cualquier DC escribe, `op5-m2.ts:87`), A3 (el maestro RID reparte a los
  controladores, `:110`, `:117`), A4 («para poder darles»), A5 (esquinas «valor del fabricante»), A6 (42 días / 1 día
  / Habilitado, `:273-275`), A7 (s11-05 sin «un tipo concreto»). La fusión de s07-05/s07-06 quita de la voz «costumbre
  del oficio, no un nombre del fabricante», pero el rótulo `habit` lo sigue diciendo y s08-01 («la costumbre de la
  casa») y s12-03 siguen entendiéndose con s07-04 («El Consorcio hace lo mismo»): no se pierde contexto.
- `kerberos-arcedo` B1 (AES como mitigación, ver 8), B2 («Las dos ventanillas atienden en el ochenta y ocho»,
  `op5-m3.ts:43`), B3 («cifrada con la clave de Ana… forma básica», `:53`, `:92`), B4 («aceptan LDAP cifrado con TLS»,
  `arcedo.md` §7f), B5 (cortafuegos de la sede, del lado del CPD), B6 (sin `adm-reg`, `reg` §9.105), B7 («guía de
  recuperación del bosque… la clave que sella las pulseras… diez horas», `:243`), B8 («vida máxima 600 minutos»), B9
  (`tag` con «supuesto» en P4). P3 y P4 conservan una sola respuesta; el `why` de P3 ya no exagera. s07-01/s07-02
  dejan de decir «SPN» y «PAC» en voz, pero los rótulos los nombran y ninguna frase posterior los usa; la opción 3 de
  P1 («si el PAC de Kerberos sigue siendo válido») es un distractor y ya iba antes de s07. s07-04 («desaconsejan los
  cifrados viejos, RC4 incluido») coincide con RFC 6649/8429 (`op5-m3.ts:22`, `:332`). s11-05, s12-02 y s12-03
  reformulados sin cambio de hecho.
- `nube-arcedo` N1 (BLOQUEA → PTA, ver 2), N2 (`client_id` en `rule-d`), N3 («no acepta ninguna»). s04-07 nuevo
  («autenticación de paso a través… la nube le pasa la pregunta a casa») es exacto (`op5-m4.ts:416`, agentes que
  preguntan al AD). s03-02 sin «acceso condicional» no es falso (la opción marcada lo lleva). s08-06 sin «hay que
  pedirlo siempre»: nada posterior dependía de ello y el rótulo lo conserva. s10-01, s11-01 (P5 sigue con una sola
  respuesta, `sub` + `iss`), s12-01, s12-04 y la fusión de s13 (la deducción «sin OU, GPO, LDAP ni Kerberos» sigue en
  s02-04 y en el rótulo `rule-1`) están bien.
- `mfa-arcedo` M1 (voz «El tres sigue con dos factores, y uno, criptográfico…» y peldaño «sigue siendo multifactor»;
  63B-4 §2.3, dosier `:583`), M2 (ver 7), M3 («bloquean o restringen», `op5-m5.ts:321`). s01-02 «¿Cuál aguanta?»
  engancha con s01-01 («no todo segundo factor aguanta una página falsa»). La tarjeta del gimnasio (s02-05) y el
  «token» del portero (s06-03, s07-02) no cambian ningún hecho.

**Repeticiones:** ninguna pregunta cambiada coincide con un check, el quiz, `op5s1`/`op5s2` ni `opl5a/b/c`. En concreto,
`op5s1` dice expresamente que no trata la regla del umbral (`op5s1.ts:37-38`), el quiz de op5m5 pregunta la diferencia
estática/dinámica (`op5-m5.ts:428`), no el tercer rol, y `opl5b` solo clasifica la separación estática
(`labs-op5.ts:153`).

**Fuera del alcance de exactitud (para la revisión de naturalidad):** el validador avisa de segmentos largos
(`mfa` s05-01, 43 palabras; s07-01, 41; `kerberos` s06-01, 36; `dominio` s10-01, 34) y de tokens fuera del léxico
(StartTLS, SID, PDC, RC4, NTLM).
