### R36 · op5m1 (segunda parte) · «LDAP: qué hace una aplicación con tu contraseña»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `ldap-arcedo` (R28), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/bind-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op5-m1.ts`, `reg` = `docs/superpowers/canon/arcedo.md`,
> `dos` = `docs/superpowers/sources/2026-11-29-op5-fuentes.md`.

- **Carpeta:** `bind-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op5m1` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 492,0 s (08:12, 1099 palabras).
- **Hilo:** un proveedor trae una aplicación para reservar salas. Antes de aceptarla se le hacen tres pruebas con un
  directorio de pruebas: grabar el tráfico, dejar la contraseña en blanco y entrar dos personas seguidas. Falla las tres.
- **Imágenes:** la cafetería («a partir de ahora, en clave») para StartTLS y la tele con perfiles para la identidad de la
  sesión. Las dos vienen del guion anterior.
- **Por qué no es NOM-APP:** su configuración, la captura y los bloqueos son datos y tareas de `op5s2`. El servidor
  tampoco es DC1 ni DC2, porque ninguna fuente dice qué hacen con un bind no autenticado (`reg`, punto 149).

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Cuenta de consulta, búsqueda y segundo bind; en el bind va un DN; `success` e `invalidCredentials` | `les:351`, `:354-363`, `:180`, `:282`, `:292` |
| s04 | Bind simple en claro; StartTLS en el 389 y antes del bind; el 636, solo en IANA y en la documentación de Microsoft; validar el certificado | `les:310`, `:314`, `:323`; `dos:161`, `:232` |
| s05 | `protocolError` si el servidor no admite TLS | `les:310`; `dos:84` |
| s06 | Bind no autenticado (nombre sin contraseña) y anónimo (ni nombre ni contraseña), distinguidos en voz y en pantalla; defensas en la aplicación y en el servidor | `les:178`, `:179`, `:188` |
| s08 | Un bind sustituye al anterior; otro bind u otra sesión; Unbind cierra la sesión | `les:139`, `:140`, `:362` |

**Las cuatro preguntas**

1. **El atajo** (supuesto). Quien monta el DN a mano con `OU=Sede` deja fuera a la gente de `OU=Oficinas`. El check
   `les:116` pide cuál es el RDN; aquí se razona para qué sirve buscar antes.
2. **Si está disponible** (supuesto). StartTLS falla y la aplicación debe cortar. `op5m1q7` y la opción d de `f3t3`
   (`op5s2`) preguntan por el orden entre StartTLS y bind, no por qué hacer cuando se rechaza.
3. **Un solo intento** (supuesto). Qué prueba demuestra el arreglo de la contraseña vacía. La trampa es el usuario
   inventado: sin ficha no hay segundo bind. El intento enseña que ya no se entra, no quién para la contraseña. El check `les:195`, `op5m1q5` y
   `fco502` preguntan en qué estado queda la sesión. Comparten tema, no razonamiento.
4. **Ana no entra** (ejemplo). Leer tres líneas de registro y ver qué paso falla. `op5s2` trata la contraseña de la cuenta
   de servicio (`f1t1`, `f1t5`) y muestra el caso contrario, en el que no entra nadie; aquí esa cuenta funciona.

De las del guion anterior no queda ninguna. La de quién lee la sesión pasa a explicación (la cafetería), la de la
contraseña vacía la contestaba `fco502` y la del bind vacío repetía `op5m1q6`. Por eso s08 no lleva pregunta sobre la sesión.

**Deducciones** (no escritas así en la lección)

- Cortar cuando StartTLS falla sale de juntar `les:310` y `les:180`. La RFC 4513, consultada aparte, va en la misma línea:
  clientes y servidores deberían poder configurarse para exigir la protección.
- Que un certificado sin comprobar acabe en un impostor sale de `les:323`; lo dice también el supuesto `op5s2` (`f3t3`).
- Si falla la cuenta de consulta no entra nadie, porque sin ella no hay búsqueda.
- A la segunda persona se le dice que no existe solo si la primera no tiene permiso para buscar. Lo dicen la voz y el rótulo.
- El bind anónimo «se puede cerrar»: la RFC 4513 §2 pide a las implementaciones que sepan hacerlo, y la lección da un código
  para cuando se exigen credenciales.
- La voz dice que en el bind va el nombre distinguido, como en la norma. Qué otros nombres acepta Active Directory no está
  en las fuentes del bloque.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Una aplicación de reserva de salas y un directorio de pruebas del proveedor | Ejemplo rotulado; el directorio lleva una copia del árbol del Consorcio, y no es un hecho del registro |
| Un programa que monta el DN con `OU=Sede` | Supuesto; Marta Gil, persona de ejercicio de una oficina, solo en pantalla |
| Ana Ruiz no puede entrar y su bind se rechaza | Ejemplo; persona de ejercicio |

**Para el registro §9:** ninguna errata. Los puntos 109, 149 y 152 siguen igual, y el vídeo los evita: no hay cuentas
bloqueadas ni contraseñas antiguas. El punto 130 (StartTLS en DC1 y DC2) tampoco se toca.

**Fuera del vídeo:** SASL, la firma LDAP (la compara `kerberos-arcedo`), la negociación de versión y las referencias.

**Preguntas abiertas para Lidia**

1. ¿Cómo dices «bind» y «unbind»? No están en ningún léxico, y aquí salen a menudo.
2. ¿Cómo dices «StartTLS»? El léxico solo tiene «TLS», «te ele ese».
3. ¿Vale `bind-arcedo` como nombre de carpeta?
4. Dónde va en la lección: la propuesta es `ldap-arcedo` tras la búsqueda y los filtros, y este al final, antes del
   cuestionario.
