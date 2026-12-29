### R39 · op2m3 (segunda parte) · «Confianza cero y administración desde fuera»

> **Producido el 2026-12-29** en el estudio de Blender (7:55) y añadido al final de op2m3. Guion del 2026-12-24. Es la segunda mitad del antiguo `remoto-arcedo` (R08), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/confianza-cero-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op2-m3.ts`, `s6` = `src/data/opo/supuestos/op6s2.ts`, `reg` =
> `docs/superpowers/canon/arcedo.md`.

- **Carpeta:** `confianza-cero-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op2m3` · 4 preguntas,
  7 tarjetas, 4 capítulos, 11 escenas · estimación 509,3 s (08:29, 1135 palabras).
- **Hilo:** la empresa que mantiene el registro electrónico pide entrar en un servidor desde fuera. El lunes del registro
  enseña qué pasa cuando una cuenta llega a varios servidores. El cierre es la respuesta a la empresa.
- **Imagen:** un archivo histórico con mostrador. Se pide documento a documento, y tres papeles se reparten el trabajo
  (motor, administrador y PEP). Evita el portero de `mfa-arcedo` y el almacén de `zero-trust-halden`.
- **Supuesto:** en el Consorcio no consta confianza cero ni bastión. Lo dice `s03-05`, y `s07-07` lo deja en condicional.
- **Palabra «registro»:** en la voz, solo el registro electrónico. El de accesos y el del motor van con apellido en pantalla.
- **Solo en pantalla:** ZTNA, RDP, RD Gateway, los puertos, las direcciones, `adm-reg` y los nombres de los servidores.
- **Cálculos** (con un script): de 01:58:41 a 02:03:10 van 4 min 29 s («en menos de cinco minutos»), y hasta 04:52:19,
  2 h 53 min 38 s («casi tres horas después»).

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s01 | Empresa contratada para mantener la plataforma del registro electrónico | `src/data/opo/op6-m1.ts:276` |
| s02 | Horas, cuenta y servidores del lunes; contraseña robada | `s6:82`–`87`; `les:25` |
| s02 | El segundo factor; zona de confianza implícita mínima | `les:140`, `les:182` |
| s03 | Principios 1, 2 y 3: recurso, ubicación y sesión con mínimo privilegio | `les:188`–`194` |
| s05 | PDP (motor y administrador) y PEP; postura; agente y pasarela o portal; las dos lecturas de ZTNA | `les:177`, `les:199`, `les:205`–`208`, `les:215` |
| s07 | Directo e indirecto; TCP 443, UDP 3391 y 3389; bastión como idea de diseño; VLAN 99 | `les:235`, `les:241`–`248`, `les:252` |
| s07 | Acceso que se abre cuando hace falta y luego se cierra | Real Decreto 311/2022, op.acc.6 R9, leído en boe.es por la revisión |
| s09 | Qué registrar; R5 desde MEDIO | `les:272`–`282` |
| s09 | El plazo lo pone la organización y, desde MEDIO, lo deja escrito | op.exp.8 R3, según la revisión de datos |

**Las cuatro preguntas**

1. **El segundo servidor** (supuesto). Cada acceso se decide aparte. `ob-op2-020` pide reconocer un principio falso; aquí
   se aplica el de sesión a un caso.
2. **Ayer sí, hoy no** (supuesto). La postura ha cambiado. El check del motor y `ob-op2-021` preguntan qué componente
   actúa; `opl2c` pide clasificar un corte a mitad de sesión.
3. **El camino corto** (supuesto). Con equipo de salto, los servidores siguen aceptando conexiones directas. Ni la lección
   ni el banco lo preguntan. Sustituye a los treinta servidores, que daban la definición.
4. **Cuatro personas y una cuenta** (ejemplo). El registro identifica la cuenta, no a la persona. `op2s1` pregunta qué
   anotar y qué registros cruzar, no este límite.

**Deducciones** (no escritas en la lección): cerrar el camino directo a los servidores y probarlo; que abrir el escritorio
remoto a Internet invita a probar contraseñas; actualizar y vigilar primero el equipo de salto; una cuenta por persona y
su baja; que muchos fallos seguidos puedan ser un aviso; y mirar el registro del motor para saber qué condición falló.

**Para el registro §8**

| Dato | Estado |
|---|---|
| La empresa que mantiene el registro electrónico pide entrar en un servidor desde fuera; tiene cuatro técnicos y una cuenta | Ejemplo. El contrato sí consta; la petición, el número y la cuenta, no |
| Líneas del lunes (01:58:41, 02:03:10, 04:52:19 y 14,2 GB) | Ya en el registro y en `op6s2`, con el rótulo «supuesto de ejemplo» |
| Confianza cero y equipo de salto | Supuesto; no constan en el Consorcio |

**Para el registro §9.** El hueco de la lección en R8 y R9 está en R08, con el texto propuesto. Los técnicos de
la empresa entran en op.acc.6: el glosario del Real Decreto 311/2022 cuenta como usuarios de la organización al personal
«propio o contratado», y mp.per.2.4 prevé el contratado a través de un tercero. Es una lectura del texto, que no pone este
ejemplo. El rótulo de R9 en `s07-salto` vale. El vídeo no dice qué pedía la VPN de administración además de la contraseña, ni su
puerto, ni su equipo (punto 55): lo rotula en `s02-lunes`. El bastión sigue sin fuente primaria (`les:252`).

**Para integrar:** falta dar de alta el vídeo en `src/data/security/video-inventory.ts`, que se regenera aparte.

**Preguntas abiertas para Lidia**

1. PDP se dice «pe de pe» y PEP, «pep», como en `zero-trust-halden`. ¿Vale también aquí?
2. ¿Cómo dices «ZTNA»? Ahora la voz dice «acceso de confianza cero».
