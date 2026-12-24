### R41 · op3m5 (segunda parte) · «Quién entra en la red y quién tuvo cada dirección»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `proxy-arcedo` (R15), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/acceso-red-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op3-m5.ts`, `reg` = `docs/superpowers/canon/arcedo.md`,
> `dos` = `docs/superpowers/sources/2026-11-26-op3-fuentes.md`.

- **Carpeta:** `acceso-red-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op3m5` · 4 preguntas, 8 tarjetas,
  4 capítulos, 11 escenas · estimación 509,3 s (08:29, 1139 palabras).
- **Hilo:** llaman de una sala de reuniones porque «la toma está rota». Una visita ha enchufado su portátil. La toma hace su
  trabajo, y un portátil de la casa lo demuestra. Después llegan una impresora sin cliente y, el viernes, un aviso que solo
  da una dirección.
- **Imagen:** el telefonillo de un portal, para la toma cerrada, los tres papeles y la VLAN (el piso). Es la única.
- **Solo en pantalla:** EAPOL, EAP, IPAM, NAC, Access-Accept y los atributos `Tunnel-*`.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Hasta autenticarse solo pasa EAPOL; el DHCPDISCOVER no pasa; 802.1X-2020, basado en puerto | `les:203`; `dos` §14 |
| s03 | Suplicante, autenticador y servidor; RADIUS `10.20.72.60`; UDP 1812 y 1813; inicio y fin de sesión | `les:203`, `:209-211`, `:216`, `:405`; `reg:315` |
| s05 | La respuesta puede llevar la VLAN; tres atributos; después, el DHCP | `les:216`, `:222-229` |
| s07 | Autenticación por MAC y VLAN de invitados: solo en algunos productos | `les:203` |
| s08 | Muchos productos NAC añaden la comprobación del estado del equipo | `les:203` |
| s09 | Qué reúne un IPAM, planificar sin solapes, historial, sin norma; concesión de 8 horas | `les:183`, `:188-197`; `dos` §15; `reg:294` |

**Las cuatro preguntas**

1. **Falta una regla** (otra red). El origen de la consulta RADIUS es el conmutador. `q7` da los dos extremos y pide los
   puertos; el check `les:240-254` pregunta qué papel tiene el conmutador. Sustituye a «dos tramos», que `fco329` contestaba.
2. **En la red equivocada** (otra red). La toma está en la 10, la respuesta trae la 50 y el puesto acaba en la 50. `q8` y `fco330` piden los
   atributos; aquí se busca dónde está la avería.
3. **Un año en el armario** (otra red). Credencial válida y equipo sin actualizar: entra. No la he encontrado en la pista ni en `confianza-cero-arcedo`.
4. **El reloj del cortafuegos** (supuesto). Dos concesiones y una hora apuntada con un reloj que adelanta 40 minutos: hay que
   corregir la hora antes de leer el historial. El check `les:186-198` pregunta para qué sirve un IPAM y no da ese segundo
   dato. `registros-arcedo` s05 compara dos horas con distinto huso y los relojes bien; `mfa-arcedo` s06 y `kerberos-arcedo`
   s05 también hablan de relojes, pero de códigos y de tickets.

**Cuentas, con un script:** 07:40–15:40 y 15:52–23:52 son 8 horas cada una; 16:10 menos 40 minutos son las 15:30,
que caen en la primera.

**Deducciones** (no están escritas así en la lección)

- Una dirección puesta a mano no abre la toma: sale de que solo pasa EAPOL.
- La VLAN que llega en el Access-Accept, si el conmutador la acepta, vale por encima de la configurada en la toma. Es
  comportamiento de fabricante (Cisco y Junos, según la revisión de datos); la RFC 3580 §3.31 no dice cuál gana. `les:210` dice que el autenticador
  «aplica la VLAN que le indiquen», pero no nombra ese choque. Es lo que decide la pregunta 2.
- Que 802.1X, por sí solo, no mira el estado del equipo (la RFC 5209 admite revisarlo en redes con 802.1X): `les:203` solo dice que muchos productos NAC añaden esa comprobación. Es lo que
  decide la pregunta 3.
- Que, sin historial en el IPAM, haya que buscar en los registros del DHCP: razonamiento, sin fuente en el dosier.
- Una excepción es «una puerta menos vigilada» y conviene apuntarla: es consejo del guion, no de la lección.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Una visita enchufa su portátil en una sala de reuniones y no tiene red; la toma usa 802.1X | Supuesto rotulado: el registro solo fija 802.1X «en los puestos de la VLAN 10» |
| «Esa red es para equipos de la casa» (cierre) | Supuesto, con rótulo fijo en s11 |
| Impresora antigua sin cliente 802.1X | Ejemplo; no dice qué excepción usa el Consorcio |
| `10.20.10.176`, un martes; 16:10 en el cortafuegos, con 40 minutos de adelanto; equipos A (07:40–15:40) y B (15:52–23:52) | Supuesto: los equipos del Consorcio toman la hora de NTP1 y NTP2 (`reg:303`). Dirección nueva dentro del ámbito de la VLAN 10. No se usa `10.20.10.157` porque en `opl5a` es el puesto de Ana Ruiz |
| VLAN 50, cortafuegos entre plantas y RADIUS, portátil sin actualizar | Otra red, no el Consorcio |

**Para el registro §9:** sigue abierto el punto 86 (qué tomas tienen 802.1X, invitados, MAC, método EAP). Dato nuevo sin
fijar: si el Consorcio tiene un IPAM y si guarda el historial; la voz habla de estas herramientas en general. Ninguna
errata nueva en la lección.

**Segunda lectura del 2026-12-24, aplicada.** La pregunta 3 dice «un portátil de la casa», no «propio».

**Preguntas abiertas para Lidia**

1. ¿Tiene el Consorcio una red de invitados? Si la hubiera, el cierre podría decir qué se le ofrece a la visita.
2. **VLAN** va como «vilan», tu lectura de los vídeos de Arcedo; otros léxicos de la carpeta dicen «uve lan».
3. Dónde va cada vídeo en la lección. Propuesta: `proxy-arcedo` tras el check de WPAD (`les:152-166`) y este al final,
   antes del cuestionario.
