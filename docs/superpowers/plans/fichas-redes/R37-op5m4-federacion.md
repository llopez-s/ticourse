### R37 · op5m4 (segunda parte) · «Entrar en aplicaciones de otros, y dejar de entrar»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `nube-arcedo` (R31), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/federacion-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op5-m4.ts`, `reg` = `docs/superpowers/canon/arcedo.md`,
> `dos` = `docs/superpowers/sources/2026-11-29-op5-fuentes.md`.

- **Carpeta:** `federacion-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op5m4` · 4 preguntas, 8 tarjetas,
  4 capítulos · estimación 554,9 s (09:14, 1250 palabras). Revisión de voz aplicada el 2026-12-24.
- **Hilo:** una persona deja el Consorcio un viernes y el lunes sigue entrando en la plataforma de cursos. La plataforma
  tenía su propia contraseña. SAML corta la entrada, pero no borra la cuenta; eso lo resuelve el aprovisionamiento.
- **Imagen:** el volante del médico de cabecera, para la aserción SAML (quién eres, para qué especialista, fecha y firma).
  OAuth, OpenID Connect y SCIM van con casos de trabajo. Se van la carta con lacre y la llave del aparcacoches.
- **Supuesto:** el Consorcio no tiene esa plataforma ni cuentas en la nube. Lo dice `s01-02` y lo rotulan las escenas y los
  `tag`; las preguntas 2 y 3 son de otra organización.
- **Solo en pantalla:** PKCE, SCIM, IdP, SP, `iss`, `sub` y los números de RFC, porque no tienen pronunciación fijada.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | IdP y SP, recorrido por el navegador, segundo factor en el IdP; firma, audiencia y caducidad | `les:157`, `:188`, `:207-212` |
| s04 | Actuar sin conocer la contraseña; no darla a la aplicación; alcance; una hora o menos; portador | `les:243`, `:247`, `:286` |
| s05 | Código de un solo uso, verificador y resumen S256 | `les:252`, `:258-264`; `dos` §7 |
| s07 | El token de acceso no es para el cliente; `openid`; ID Token firmado; `sub` nunca se reasigna | `les:320`, `:324` |
| s09 | Alta, cambio y baja; `active` y borrado; cada aplicación, a su ritmo | `les:376`, `:391` |

**Las cuatro preguntas**

1. **Otro viernes, con SAML** (supuesto). Sin cuenta en el IdP no hay aserción nueva, pero la cuenta sigue en la
   plataforma. Nueva. Sustituye a la de los metadatos, que repetía `ob-op5-027`. El escenario descarta sesiones abiertas.
2. **El que llega primero** (otra organización). Capturan el código y lo canjean antes: falta el verificador. Viene del
   guion anterior, con otra trampa. `op5m4q7` va de `plain` y el check `les:302` de la concesión de contraseña.
3. **Los documentos de otra persona** (otra organización). La app reconoce por `email` y no por `iss` y `sub`. La del
   guion anterior, ahora como avería. `ob-op5-031` y `fco524` dan el dato de `sub`; aquí hay que encontrar el fallo.
4. **La web de encuestas** (supuesto). La baja no llega a una aplicación sin conectar. Nueva. `ob-op5-032` pide la petición
   SCIM que conserva la cuenta, y el check `les:393`, el código 409.

**Deducciones** (no están escritas así en la lección)

- SAML no borra cuentas: la lección dice que la cuenta tiene que existir y desaparecer aparte (`les:376`).
- La lista de aplicaciones, preguntar por PKCE al contratar y comprobar a mano una baja delicada son consejos prácticos.
- Que una aplicación con el calendario pueda pedir permiso por OAuth es un ejemplo propio, sin producto.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Una persona deja el Consorcio y el lunes entra en una plataforma de cursos; después salen otras dos | Supuesto, personas sin nombre |
| Plataforma de cursos con SAML y SCIM, que quiere apuntar cursos en un calendario | Supuesto, sin marca ni nombre |
| Web de encuestas donde alguien se registró con otra contraseña | Supuesto |
| App móvil con PKCE; correo que pasa a una persona nueva | Otra organización |

**Para el registro §9:** ninguna errata nueva en la lección. `reg` punto 132 cita la llave del aparcacoches, que ya no está.

**Preguntas abiertas para Lidia**

1. «OAuth» va como «óuaz» y «OpenID» como «open ai di», igual que en `iam-halden`. En `tokens-correo` se dijo de otra
   manera. ¿Te vale?
2. ¿Quieres decir en voz SCIM y PKCE? Hoy la voz dice «el aprovisionamiento, y tiene su estándar» y «esta protección».
