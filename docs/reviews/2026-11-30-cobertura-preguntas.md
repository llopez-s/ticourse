# ¿Preparan las lecciones para acertar todas las preguntas? — 2026-11-30

Revisión de solo lectura sobre `origin/main` (45390116) más el arreglo de op5m4 (PR #146). Se volcó, por sección,
el texto de cada lección (sin vídeos) junto a sus preguntas de control, su quiz y su nivelación. Once revisores
clasificaron las **1.382 preguntas** una por una:

- **A, cubierta:** el texto enseña lo necesario para elegir la correcta y descartar las demás.
- **B, parcial:** se puede deducir, pero falta un dato o un matiz que separa dos opciones.
- **C, no cubierta:** la respuesta depende de algo que la lección no dice.
- **X, clave dudosa:** la respuesta marcada choca con la lección o hay dos defendibles.

No se revisaron los supuestos prácticos de Redes y ENS (tienen su propio motor y su propia corrección).

## Resultado

| Pista | Preguntas | A | B | C | X |
|---|---|---|---|---|---|
| GCTI (s1–s6) | 359 | 348 | 10 | 0 | 1 |
| Security+ (sp1–sp7) | 601 | 592 | 8 | 1 | 0 |
| Redes y ENS (op1–op6) | 422 | 420 | 2 | 0 | 0 |
| **Total** | **1.382** | **1.360 (98,4 %)** | **20** | **1** | **1** |

Dónde están los problemas:

| Tipo de pregunta | Preguntas | Con problema |
|---|---|---|
| Controles y quiz de las lecciones | ~1.262 | 6 (0,5 %) |
| Nivelación (GCTI y Security+; Redes no tiene) | 120 | 16 (13 %) |

**Conclusión.** Las lecciones sí preparan para sus propios controles y quizzes: casi todas las preguntas repiten una
tabla, una nota de examen o un ejemplo resuelto, y los distractores son las trampas que la propia lección avisa.
Como el simulacro principal sale de esos quizzes, también queda cubierto. La nivelación es otra cosa: son escenarios
largos, y uno de cada ocho mete un matiz o un término que la lección no enseña, o que solo está en la explicación.
Quien se lea bien las lecciones aprobará la nivelación con holgura, pero puede fallar alguna pregunta por culpa del
material.

## Lo que hay que arreglar

### Clave dudosa (X)

- **`pl-s1q5`** (GCTI, nivelación). La ingeniera de detección que quiere reglas de comportamiento: la clave dice
  *Operational*. Pero `s1m3` dice que la audiencia define el nivel y pone «detection rules — SOC and detection teams»
  en *Tactical* (`src/data/s1.ts:485`), y la explicación dice lo contrario («not by the consumer's team»). Arreglo:
  en `s1m3`, aclarar que el nivel lo fija la pregunta y su horizonte, y que las reglas de comportamiento salen de
  inteligencia operacional (TTP); o cambiar la pregunta.

### No cubierta (C)

- **`pl-sp1q1`** (Security+, nivelación). Pide clasificar las vacaciones obligatorias como control *detective*.
  Ninguna lección de Security+ menciona *mandatory vacation* ni *job rotation*: solo aparecen en
  `placement-sp1.ts`. Arreglo: añadirlas a la tabla de tipos de control de `sp1m1`.

### Parciales (B)

| Id | Tipo | Qué falta | Dónde añadirlo |
|---|---|---|---|
| `pl-s1q2` | nivelación | Filtrar un *feed* contra un requisito sigue siendo información; inteligencia es el juicio | `s1m1` |
| `s2m3` control 2 y `s2m3q6` | control y quiz | Usan «activity thread», que no se define hasta `s2m4` | `s2m3` (adelanto) |
| `pl-s2q10` | nivelación | Agrupar no es atribuir: misma mano no dice quién encargó | `s2m4` |
| `s3m1q6` | quiz | La escala datos → información → inteligencia no está definida | `s3m1` |
| `pl-s3q7` | nivelación | Señales de cada fase del dominio (MX + certificado en CT = a punto de activarse) | `s3m3` |
| `pl-s4q7` | nivelación | ACH solo ordena las hipótesis que contiene: omitir una plausible es el fallo más grave | `s4m3` |
| `pl-s5q6` | nivelación | IP de *hosting* compartido: el contexto y la confianza deciden si se bloquea o se caza | `s5m3` |
| `pl-s5q7` | nivelación | La tabla de `s5m3` dice que Sigma, no YARA, sobrevive a la recompilación; el enunciado razona lo contrario | `s5m3` |
| `pl-s5q11` | nivelación | Madurez = decisiones que citan evaluaciones, no asistir a comités | `s5m5` |
| `pl-sp1q12` | nivelación | Por qué separar la RA de la CA (aislar la firma de la verificación de identidad) | `sp1m7` |
| `pl-sp2q3` | nivelación | *Bluebugging* y suplantación de dispositivo Bluetooth no definidos | `sp2m2` |
| `pl-sp3q5` | nivelación | *Fail-safe/secure* es de puertas; *fail-open/closed*, de dispositivos de red | `sp3m4` |
| `pl-sp3q9` | nivelación | *Restricted* frente a *Confidential*/*Sensitive*: la gravedad del daño manda sobre el tipo de dato | `sp3m6` |
| `pl-sp4q12` | nivelación | Los registros de DHCP ligan una IP dinámica con un equipo a una hora | `sp4m11` |
| `pl-sp5q6` | nivelación | BPA reparte beneficios y pérdidas; MOA solo compromisos y recursos | `sp5m5` |
| `pl-sp5q11` | nivelación | En un pentest autoriza el propietario, no el rango: ante un host ajeno, parar y consultar | `sp5m5`/`sp5m7` |
| `sp5m8q6` | quiz | Enchufar un USB encontrado es *risky*, no *unintentional* | `sp5m8` |
| `op4m3q6` | quiz | `cookie prefix` de HAProxy solo se explica en la explicación | `op4m3` |
| `op6m3q8` | quiz | `op.exp.8` con T en BAJO: aplica sin refuerzos | `op6m3` |

### Otros hallazgos (no son preguntas)

- **`sp6` (examen de Security+):** la lección promete «cinco preguntas de dominios distintos» y solo tiene dos
  controles de estrategia; el quiz está vacío. GCTI `s6` tampoco tiene quiz.
- **`sp7`:** el SY0-801 salió el 17-11-2026, pero las lecciones lo siguen escribiendo como futuro o «borrador»,
  mientras `sp7m1q2` dice «already out». Hay que comprobarlo en comptia.org y actualizar `sp7m1` y los avisos.
- **`op6m5`:** dice que el procedimiento sancionador de la AEPD se resuelve en «doce meses» (art. 64 LOPDGDD).
  Un revisor cree que son nueve. Ninguna pregunta lo usa; hay que comprobarlo en el BOE.
- **`op5m4`:** ninguna pregunta evalúa la regla del bloqueo inteligente con PTA corregida hoy.
- Términos que solo están en la explicación, sin que hagan falta para acertar: IKE en UDP 500/4500 (`sp3m5q5`),
  «virtual IP» (`sp3m7q2`), TLP:CLEAR en lugar de WHITE (`s3m4q2`).
- `s4m4` control 2 remite a «la lección DNC de S5M4», que el alumno aún no ha leído.
- `sp2m6` control 5: la explicación está en español y la pregunta en inglés.

Informes completos de cada revisor: `%TEMP%\alertopolis-voz\qa-dump\reports\`.
