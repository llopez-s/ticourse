### R34 · op5m2 (segunda parte) · «Grupos, directivas y contraseñas»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `dominio-arcedo` (R29), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/directivas-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op5-m2.ts`, `reg` = `docs/superpowers/canon/arcedo.md`,
> `ms` = `docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md`.

- **Carpeta:** `directivas-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op5m2` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 487,5 s (08:07, 1087 palabras).
- **Hilo:** alguien empieza en nóminas y la carpeta le dice que no. De ahí, a los grupos, a los ajustes de los puestos, a
  cuánto tardan en llegar y a las cuentas que se bloquean.
- **Imagen:** un colegio que va a un museo. En la taquilla apuntan al colegio (el local de dominio y el permiso), y el
  colegio decide quién va (el grupo global). Sustituye al «bono de grupo» del guion anterior, que metía la palabra
  «grupo» en la imagen de los grupos.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Seguridad y distribución, ámbitos, cadena `GG-Nominas` → `DL-NOM-Lectura`; AGDLP, solo en pantalla, «práctica habitual y convención del Consorcio · no es término de Microsoft» | `les:194`, `:200-202`, `:207` |
| s04 | Orden local, sitio, dominio y OU; Exigido; bloqueo de herencia; orden de vínculo | `les:227`, `:233-236`, `:241`; `ms` A.9 |
| s06 | Equipo al arrancar, usuario al iniciar sesión; 90 min más 0–30; controladores cada 5 min | `les:245`; `ms:188` |
| s08 | 7 y 0 por defecto frente a 12, 10, 15 y 15 min; PSO de 15 para las `adm-*`; a usuarios o a grupos globales de seguridad | `les:265`, `:271-278`, `:283`, `:287`, `:293` |

**Las cuatro preguntas**

1. **Sigue leyendo la carpeta** (ejemplo). Sale del global, vuelve a entrar y aún lee: permiso directo u otro grupo. El
   check `les:210-222` es la entrada de una persona nueva; aquí se busca un acceso que sobra.
2. **Dos GPO en la misma OU** (supuesto). Viene del guion anterior, con minutos en vez de «un valor distinto». Dice «el
   mismo ajuste de equipo» porque, entre equipo y usuario, prevalece el de equipo (`les:241`). `q3` compara el dominio con
   la OU, y `ob-op5-010` pregunta por el filtrado de seguridad.
3. **La hora tope** (ejemplo). 09:00 + 90 min + 30 min = 11:00. La pregunta en pantalla pide la hora «como muy tarde».
4. **El décimo fallo** (ejemplo con la directiva del Consorcio). Nueve fallos a las 08:00 y uno a las 08:20: el contador
   volvió a 0 a los 15 min. Sustituye a la pregunta del grupo de la PSO, que el check `les:296-308` y la tarjeta `fco512`
   ya contestaban. `op5s2` calcula lo contrario, cuándo llega el décimo fallo con intentos seguidos.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Alguien empieza en nóminas y no puede abrir la carpeta; otra persona sale del área y aún la lee | Ejemplo, personas sin nombre |
| Pantalla a 10 min en el dominio y a 20 en una OU sin nombre; dos GPO de 15 y 5 min en `OU=Puestos` | Ejemplo y supuesto; qué GPO hay vinculadas sigue sin fijar (punto 121) |
| Nueve fallos a las 08:00 y uno a las 08:20 | Ejemplo; la directiva sí es la del Consorcio |

**Para el registro §9 · posible errata en `op5s2`.** Microsoft documenta (cc780271, Windows Server 2003 con SP1,
apartado «Password history check (N-2)») que un intento con una de las dos últimas contraseñas del historial no aumenta
`badPwdCount`, ni con NTLM ni con Kerberos. El supuesto `op5s2`, `les:121` y `src/data/opo/op5-m5.ts:101` hacen que una
contraseña recién cambiada bloquee la cuenta. No se ha comprobado en documentación de versiones actuales ni para el bind
LDAP. El vídeo evita el caso: habla de una contraseña «mal guardada» (s08-03).

**Preguntas abiertas para Lidia**

1. ¿«Exigido» en la voz, tal cual?
2. Dónde va este vídeo en la lección: la propuesta es `dominio-arcedo` tras el bloque de identificadores (antes de los
   grupos) y este al final, antes del cuestionario.
