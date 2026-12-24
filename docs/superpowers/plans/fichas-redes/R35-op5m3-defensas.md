### R35 · op5m3 (segunda parte) · «Un puesto infectado y las defensas del dominio»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `kerberos-arcedo` (R30). La versión vigente es
> `video/defensas-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op5-m3.ts`, `ms` = `docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md`,
> `reg` = `docs/superpowers/canon/arcedo.md`, `sec` = `src/data/secplus/`.

- **Carpeta:** `defensas-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op5m3` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 494,6 s (08:14, 1099 palabras).
- **Hilo:** el puesto infectado ya está desconectado. ¿Asunto cerrado? Se sigue lo que han podido llevarse, de menos a más:
  la contraseña local, una respuesta NTLM, la de un programa, la de quien administra y la clave del dominio.
- **Punto de vista:** el de quien protege. Ni la voz ni la pantalla nombran órdenes, herramientas o pasos de ataque.
- **Se entiende sin ver antes `kerberos-arcedo`:** Kerberos (s04) y el ticket (s07) se presentan otra vez en media frase.
- **Imagen:** la llamada del banco, para NTLM. Se quita la llave maestra: ya había llaves en otros vídeos del bloque
  (`reg` §9.132).

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02, s03 | Con NTLM, el hash basta para entrar; LAPS pone y rota una contraseña por equipo y protege del pass-the-hash | `les:240`; `ms:368`, `:369`; `sec` `sp2-part4.ts:35` |
| s04, s05 | Desafío y respuesta; el cliente no verifica al servidor; autenticación mutua; enlace de canal contra la retransmisión | `les:58`, `:148`, `:179` |
| s06 | NTLMv1 retirado, el resto en desuso; auditoría disponible; apagarlo por defecto, anunciado y sin fecha | `les:154-158` |
| s07, s08 | Kerberoasting, RC4 frente a AES; lo puede hacer cualquier cuenta del dominio, sin fallos ni bloqueos; alerta ante ráfagas de peticiones, que no siempre aparecen | `les:139`, `:143`; `ms:367`; `sec` `sp4-cards.ts:50`, `:187` |
| s07 | Cuentas de servicio administradas: la contraseña la gestiona Windows | `les:242` |
| s08 | Bloqueo a los 10 fallos | `reg` §7f |
| s09, s10 | Cuentas `adm-*` aparte; estación privilegiada; Protected Users (sin NTLM, sin delegar, 4 h, sin cuentas de servicio); delegación | `les:205`, `:212`, `:232`, `:239`, `:241`; `ms:283` |
| s11 | `krbtgt`, dos cambios con 10 h de espera; ticket dorado como nombre de uso común | `les:64`, `:243`, `:250` |

**Deducciones**

- Al reinstalar un puesto, los que comparten contraseña siguen expuestos, porque su hash no cambia.
- Entrar con la cuenta de administración en el puesto infectado, antes de desconectarlo, pudo exponerla (s09-02). Con el
  puesto ya fuera de la red, lo robado no podría salir por ella.
- La ráfaga de tickets no siempre se ve: contra una sola cuenta basta con uno (s08-03).
- «Auditar, arreglar y apagar» es el orden que sugieren las fases de Microsoft; la lección no lo escribe como procedimiento.
- Quien controle un servicio con delegación sobre una cuenta que administra podría llegar a administrar el dominio.
- Un ticket robado de Protected Users caduca antes, por el límite de 4 horas.
- La guía del doble cambio de `krbtgt` no habla del ticket dorado. La pantalla lo dice, y la voz no liga una cosa a la otra
  más allá de contarlas seguidas.

**Las cuatro preguntas**

| Pregunta | De qué va | En qué se diferencia |
|---|---|---|
| 1 · Los otros 39 (supuesto) | Limpiar un equipo no arregla la contraseña compartida | `ob-op5-024` pide la herramienta (LAPS); aquí, el riesgo que queda. LAPS no está entre las opciones |
| 2 · La respuesta prestada (supuesto) | El controlador rechaza la autenticación de una compañera, retransmitida por la sesión TLS del intruso | `ob-op5-023` y la tabla de `op5s2` tratan el bind simple y la firma; `op5m3q6`, los valores por defecto |
| 3 · Ni un solo fallo (supuesto) | Sin fallos no se descarta el kerberoasting | `op5m3q4` pregunta por RC4 en las RFC. En Security+ hay una parecida (`sec` `sp4-part4.ts:723`), que pide el nombre del ataque |
| 4 · A las doce y diez (supuesto) | 08:00 + 4 h = 12:00 | `ob-op5-022` trata NTLM en ese grupo; `op5m3q8`, qué cuentas entran; `op5m3q3`, las 10 h |

La de LAPS del guion anterior se quita porque repetía `ob-op5-024`.

**Se queda fuera:** la firma LDAP y sus eventos (están en `op5s2`), la delegación restringida y la basada en recursos (check
y `op5m3q7`), los planos del modelo de acceso, los valores de LAPS y la dMSA.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Un puesto con un programa malicioso, ya desconectado | Supuesto, sin fecha, oficina ni nombre; no es el incidente de `op6s2` |
| 40 puestos con la misma contraseña de administrador local | Supuesto |
| El controlador exige el enlace de canal | Supuesto; no es la decisión de la Unidad en `op5s2` |
| Una cuenta `adm-*` en Protected Users entra a las 08:00 y a las 12:10 le piden identificarse | Supuesto |
| LAPS, estación privilegiada, Protected Users y cuentas administradas | Propuesta, rotulada |

**Para el registro §9**

- El punto 130 se resuelve en el vídeo: la pantalla solo rotula «LDAPS 636», sin StartTLS.
- El punto 152 no se toca: no hay contraseñas antiguas que bloqueen cuentas.
- El punto 132 pierde la llave maestra de `kerberos-arcedo`.
- `op5m3` no define el pass-the-hash ni explica la retransmisión; el vídeo sí, con las fuentes de arriba. La lección remite a
  `sp4m8`, donde el pass-the-hash solo sale como opción de un test.

**Preguntas abiertas para Lidia**

1. Cómo dice «NTLM», «RC4» y «kerberoasting». No están en ningún léxico. «Pass-the-hash» va solo en pantalla.
2. La voz no dice LAPS: habla de «una herramienta del sistema». ¿Prefiere nombrarla?
