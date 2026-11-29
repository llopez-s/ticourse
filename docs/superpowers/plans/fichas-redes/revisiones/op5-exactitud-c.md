# Revisión de exactitud (c) · `nube-arcedo` (op5m4) y `mfa-arcedo` (op5m5)

Revisora de solo lectura, 2026-11-29. Brief: `BRIEF-revisores-bloques-2-6.md` («Revisión de exactitud» y «Formato del
informe»), en el repositorio `op5-guiones`. Contrastado con: `src/data/opo/op5-m4.ts`, `op5-m5.ts`, los dos dosieres
`docs/superpowers/sources/2026-11-29-op5-fuentes*.md`, `canon/arcedo.md` §7e, §7f y §9, `supuestos/op5s1.ts` y
`op5s2.ts`, `labs-op5.ts` (opl5b, opl5c) y `op5-cards.ts`. Para el bloqueo inteligente he releído además la página
original de Microsoft que cita el dosier (D20, `howto-password-smart-lockout`, ms.date 2026-06-03), porque el
dosier la resume mal (ver N1). Cálculos rehechos con script (abajo).

ENS: ninguno de los dos guiones nombra op.acc.* ni otra medida del ENS, así que no hay nada que comprobar de nivel por
dimensión frente a categoría. Si en los arreglos entra alguna mención, recordar que op.acc.5 y op.acc.6 se exigen por
dimensiones (C I T A) y se leen con el **nivel** de esas dimensiones, no con la categoría del sistema
(`op5-m5.ts:195`).

---

## nube-arcedo (op5m4)

### N1 · BLOQUEA · s05-p2 (pregunta 2), s05-02, s05-03 y el `goal` de `rule-b`

**Qué dice.** Escenario «Supuesto: hay inquilino con PHS…»; pregunta «Según lo que pide el fabricante para la
identidad híbrida, ¿qué umbral encaja en la nube?», respuesta «Bajarlo a 5»; voz «El de la nube tiene que quedar por
debajo del dominio. Y el del dominio, dos o tres veces mayor»; rótulo «híbrido: el de Entra por debajo, el de AD DS 2-3
veces mayor».

**Qué está mal.** En la página de Microsoft la regla **no es de «híbrido» en general ni de PHS**: está bajo el
encabezado «When using pass-through authentication, the following considerations apply», y es doble. Dice que el
umbral de Entra «must be less» que el de AD DS, con el de AD DS «at least two or three times greater», y además que
la duración del bloqueo de Entra «must be longer» que la de AD DS. El párrafo anterior solo dice que el bloqueo
inteligente *se puede integrar* con PHS o PTA para proteger las cuentas del AD. Tiene sentido: con PHS la contraseña
se comprueba en la nube y los fallos no llegan al dominio, así que no hay nada que cuadrar. Con el escenario «PHS», la
respuesta marcada no tiene respaldo en el fabricante, y «dejarlo en 10» pasa a ser defendible. El error viene de la
fuente del propio curso: el dosier (`2026-11-29-op5-fuentes-microsoft.md:465`, «En híbrido…») y la lección
(`op5-m4.ts:130` «en híbrido Microsoft pide…»; `op5-m4.ts:136` «Si un día hubiera inquilino con PHS… no cumpliría lo
que pide Microsoft para el híbrido»). El guion lo copia bien, pero copia algo falso.

**Arreglo en el vídeo** (pasar la pregunta a PTA; sigue siendo supuesto, y encaja con s04, que acaba de presentar las
tres maneras):
- s05-01 voz: «<curious> {q2}Ahora, dos números que cuadrar. Supón que se eligiera la segunda manera, la de los
  agentes. El dominio del Consorcio bloquea una cuenta tras diez fallos, y la nube trae diez de fábrica. ¿Qué haces?»
  (Además, así el 10 del dominio deja de ir rotulado como supuesto: es un dato del Consorcio, `canon/arcedo.md:521`.)
- `scenario`: «Supuesto: inquilino con autenticación de paso a través (PTA). El dominio bloquea tras 10 intentos
  fallidos (dato del Consorcio) y el bloqueo inteligente viene con 10 por defecto (Azure público).»
- `q`: «Según lo que pide el fabricante cuando se usa PTA, ¿qué umbral encaja en la nube?»
- Opciones, `answer`, `trap`, `why` y `trapWhy`: se quedan igual.
- s05-02: «<confident> {ok-2}Bajarlo a cinco. Con los agentes, el de la nube tiene que quedar por debajo del dominio.
  Y el del dominio, dos o tres veces mayor.»
- s05-03: se queda igual.
- `goal` de `rule-b`: «bloqueo inteligente de Entra ID: por defecto 10 · con PTA: el de Entra por debajo, el de AD DS
  al menos 2-3 veces mayor, y la duración de Entra más larga que la del AD · valor del fabricante: Microsoft».
- Duración: unas 6 palabras más (≈ +2 s). Si hace falta, se quitan de s05-01 «Ahora,» y de s05-02 «Y».

**Arreglo fuera del vídeo** (para quien lleve las erratas; no lo toca el escritor del guion): en `op5-m4.ts:130`,
cambiar «y en híbrido Microsoft pide que su umbral sea **menor**…» por «y, **con PTA**, Microsoft pide que su umbral
sea **menor** que el de AD DS, que el de AD DS sea al menos dos o tres veces mayor y que la duración del bloqueo de
Entra sea **más larga** que la del AD». Reescribir el callout `op5-m4.ts:136` para PTA (con PHS los fallos no llegan
al dominio), y señalar que con PTA tampoco cuadra la duración: Entra trae 60 s y el dominio 15 min (900 s). Corregir
también el dosier `ms:465` y la fila `canon/arcedo.md:557`, y anotarlo en §9.

**Cálculo (script).** Con el dominio en 10: dejar 10 → 10/10 = 1, no es menor; subir a 20 → 10/20 = 0,5; bajar a 5 →
10/5 = 2, cumple. Los enteros con 2 ≤ 10/t ≤ 3 son 4 y 5, y entre las opciones solo está 5 (coincide con la ficha
`R31-op5m4.md:146-147`). «Quitarlo» no es posible: el bloqueo inteligente «is always on». La duración: 60 s de Entra
frente a 900 s del AD, así que con PTA tampoco se cumpliría «Entra más larga». La pregunta no lo pregunta, pero el
rótulo debería nombrarlo para no presentar la regla a medias.

### N2 · BAJA · s09-p4, `goal` de `rule-d`

**Qué dice.** «al punto de token van grant_type, code, redirect_uri y code_verifier».

**Qué está mal.** Para un cliente **público** (la app móvil de la pregunta), la RFC 6749 §4.1.3 exige también
`client_id` en la petición al punto de token, porque no se autentica. La lección lo cubre con «(más la autenticación
del cliente, si es confidencial)» (`op5-m4.ts:262`). La lista del rótulo es incompleta, no falsa.

**Arreglo.** «al punto de token van grant_type, code, redirect_uri, client_id y code_verifier · state no».

### N3 · BAJA · s07-02

**Qué dice.** «Nadie entra hasta que tenga los metadatos nuevos.»

**Qué está mal.** Lo que respalda la lección es que el SP no puede verificar la firma y no debe fiarse
(`op5-m4.ts:222`). «Nadie» es correcto en el escenario, porque el IdP solo firma ya con la clave nueva. Se puede dejar.
Si se quiere más exacto: «Hasta que tenga los metadatos nuevos, no acepta ninguna.»

---

## mfa-arcedo (op5m5)

### M1 · MEDIA · s02-03 (voz) y `goal` de `aal3` en s02-factores

**Qué dice.** Voz: «Y el tres, un autenticador criptográfico cuya clave no sale del aparato, y que resista el
phishing.» Peldaño 3: «autenticador criptográfico · clave no exportable · resistente al phishing · FIPS 140 nivel 1 o
superior».

**Qué está mal.** En la escalera, el peldaño 2 dice «multifactor o dos factores» y el 3 no lo repite, así que se lee
como si en AAL3 bastara una llave sola de un factor. Según la 63B-4 §2.3, AAL3 es un autenticador criptográfico
**multifactor**, o uno de un factor más contraseña o biométrico (dosier `2026-11-29-op5-fuentes.md:583`; la lección lo
dice en el quiz, `op5-m5.ts:393`). La voz no es falsa, pero se queda corta, y el rótulo la puede hacer falsa.

**Arreglo.**
- Rótulo del peldaño 3: «sigue siendo multifactor · autenticador criptográfico con clave no exportable · resistente al
  phishing · FIPS 140 nivel 1 o superior».
- Voz (opcional, +3 palabras): «Y el tres, también con dos factores, un autenticador criptográfico cuya clave no sale
  del aparato, y que resista el phishing.»

### M2 · MEDIA · s05-p2 (pregunta 2), `scenario` y voz de s05-01

**Qué dice.** «Se crea el rol «Revisión», que incluye aprobar.» Respuesta: «Sí, porque la regla solo excluye los dos
roles originales.»

**Qué está mal.** «Incluye aprobar» se puede leer como herencia: «Revisión» contiene al rol «Aprueba», como en el RBAC
jerárquico que la lección explica dos párrafos antes (`op5-m5.ts:246`) y que el lab opl5b ilustra con «incluye todos
los permisos del perfil de técnico» (`labs-op5.ts`, ítem del perfil de jefatura). Con herencia, una restricción
estática bien implementada mira los roles autorizados, también los heredados, y la respuesta «No» se vuelve
defendible. El hueco de la NISTIR 7316 §3.4.5 (dosier `:628`, «un tercer rol con el permiso conflictivo») es el de un
rol que lleva **el permiso** asignado directamente. La marcada es correcta solo si el escenario lo dice.

**Arreglo.**
- `scenario`: «Supuesto: en nóminas, los roles «Prepara» y «Aprueba» son excluyentes por separación estática. Se crea
  el rol «Revisión», con el permiso de aprobar asignado directamente (no hereda de «Aprueba»), y nadie lo declara
  excluyente con «Prepara».»
- s05-01 voz: «… Alguien crea un rol nuevo, de revisión, con el permiso de aprobar puesto a mano. ¿Se lo puede asignar
  a quien prepara?» (sustituye «que también aprueba»; +4 palabras).
- `goal` de `rule-b`: la tercera ficha, «Revisión · permiso de aprobar (sin heredar de Aprueba)».
- `why`, `trapWhy`, s05-02 y s05-03: se quedan igual.

### M3 · BAJA · s06-06

**Qué dice.** «Y de las reglas que bloquean quedan fuera al menos dos cuentas de emergencia, solo en la nube.»

**Qué está mal.** Microsoft dice que se excluyen de las directivas que **bloquean o restringen** (`op5-m5.ts:321`), y
el rótulo de la escena ya lo dice así. La voz se queda con la mitad.

**Arreglo** (opcional, +2 palabras): «Y de las reglas que bloquean o restringen quedan fuera al menos dos cuentas de
emergencia, solo en la nube.»

---

## Lo que está bien y no hay que tocar

**nube-arcedo**
- P1 (portátiles unidos al inquilino → Intune y acceso condicional): una sola respuesta; respaldada por `op5-m4.ts:54`
  y `:61`. No repite el check LDAP (`:74-87`) ni `op5m4q1`, y `op5s1` deja los equipos para «una segunda fase».
- La deducción «sin OU, GPO, LDAP ni Kerberos» va rotulada como deducción en voz, rótulo y tarjeta (`op5-m4.ts:68-72`).
  Entra Domain Services aparece como servicio aparte que no sustituye al AD.
- PHS: «a la nube no viaja tu contraseña, ni su hash; viaja un hash de ese hash» es exacto (`:107`), y la cadena del
  rótulo (MD4 → sal de 10 bytes → PBKDF2 con 1.000 iteraciones de HMAC-SHA256 → cada 2 min) también. PTA (agentes
  salientes por 443, 3 a 40) y AD FS («recomienda encarecidamente migrar, sin fecha de retirada en lo leído») también
  son exactos.
- SAML: audiencia y caducidad; la `<Response>` por POST o Artifact y nunca por Redirect porque no cabe (`:210`); la
  clave de firma en `<KeyDescriptor use="signing">`. P3 (clave nueva con metadatos viejos) tiene una sola respuesta y
  no repite el check de la aserción sin firmar por POST.
- OAuth/PKCE: S256, «si falta, vale plain», el servidor recalcula y compara. P4 tiene una sola respuesta, y la trampa
  `state` se explica bien: no va al punto de token (`:261-262`). Los 10 minutos del código son un distractor legítimo:
  es una vida máxima recomendada, no lo que frena al atacante.
- OIDC: `openid` en el alcance, ID Token firmado, `sub` único en su emisor y nunca reasignado, como mucho 255
  caracteres. P5 (`iss` + `sub` frente a `email`) tiene una sola respuesta y no repite `op5m4q8` ni el check
  `at+jwt`.
- SCIM: `PATCH active → false`, luego `DELETE → 204`, y la 7643/7644 actualizadas por la 9865 y la 9967.
- Rótulos: «supuesto · valor del fabricante: Microsoft» desde el primer fotograma de s01 y en s02, s04, s05 y s13.
  Las preguntas 3, 4 y 5 son de «otra organización». La voz no nombra al fabricante. Los datos del Consorcio (DC1 y
  DC2 con sus direcciones, árbol de OU, sin AD FS, GPO «no fijadas») coinciden con el canon §7f.
- Ninguna pregunta convierte en pregunta una decisión de `op5s1` u `op5s2`.

**mfa-arcedo**
- P1 (dos de un factor para AAL2 → contraseña y código de una aplicación): una sola respuesta según la 63B-4 §2.2.1
  (dosier `:580`, lección `op5-m5.ts:56`): uno tiene que ser algo que se tiene y el biométrico nunca va solo. La
  contraseña con la huella, las dos contraseñas y la huella con la cara fallan. No repite el check de resistencia al
  phishing ni `op5m5q3`.
- P3 (un técnico entra en el grupo de administración y no se le pide la llave → hasta tener un token nuevo): respaldada
  tal cual por el dosier Microsoft G2 (`ms:579`) y la lección (`op5-m5.ts:302`). La trampa de los 90 días es la
  frecuencia de inicio de sesión por defecto (G11, `ms:586`), y «antes del primer factor» es falso (`op5-m5.ts:289`).
  Lleva la etiqueta de supuesto y la de Microsoft. No repite `op5s1` f4t2 ni f4t3.
- «Lo que se teclea a mano no resiste el phishing» (§3.2.5); la llave atada al dominio con el que se registró (RP ID).
- Los cuatro modelos (DAC, obligatorio sin sigla MAC, ABAC, RBAC) y la separación estática con el cajero y su
  supervisor coinciden con la NISTIR 7316 §3.4. El ejemplo `GG-Nominas` → `DL-NOM-Lectura` sale del canon. P2 va
  más allá del ítem de opl5b (que solo clasifica la separación estática), así que no lo repite.
- Acceso condicional: después del primer factor, solo informe (evalúa sin aplicar), What If, al menos dos cuentas de
  emergencia solo en la nube. La escena va rotulada como supuesto, en voz y en pantalla.
