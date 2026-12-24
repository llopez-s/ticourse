### R42 · op6m1 (segunda parte) · «Responsables y política de seguridad: la hoja que nadie quiere firmar»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `ens-arcedo` (R21), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/responsables-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `L` = `src/data/opo/op6-m1.ts`, `dos` = `docs/superpowers/sources/2026-11-26-op6-fuentes.md`,
> `reg` = `docs/superpowers/canon/arcedo.md`.

- **Carpeta:** `responsables-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op6m1` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 498,6 s (08:18, 1113 palabras).
- **Hilo:** tras una mañana sin registro electrónico, una hoja pregunta cuántas horas puede estar parado. Pasa por cuatro
  mesas y nadie la firma. Se ve de quién es la decisión, por qué seguridad y sistema van separados, dónde estaba escrito y
  qué pasa con la empresa que mantiene la plataforma.
- **Sin metáfora:** el caso basta. La obra de los roles se queda en `categoria-arcedo`.
- **Voz:** ningún número de artículo; van en rótulos y tarjetas. «POC» solo sale en pantalla.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Funciones de los cuatro responsables y quién los ocupa en el Consorcio | `L:131`, `L:137-140`, `dos:127-133` |
| s02 | Valoran información y servicio; determina la categoría el de la seguridad (art. 41): solo en una nota pequeña de pantalla, sin voz | `L:131`, `dos:110` |
| s04 | Art. 13.3; la Unidad depende de la Gerencia y no de Informática | `L:131`, `L:148`, `dos:82` |
| s04, s05 | Excepción por «ausencia justificada de recursos», con medidas compensatorias | `L:131`, `L:184` |
| s06 | Contenido mínimo de la política (12.1), aprobación formal (12.2) y política común para municipios (12.5). La política que se abre es un ejemplo y va rotulada «no es la política del Consorcio» | `L:103`, `dos:81` |
| s07 | La lista de medidas va en la Declaración de Aplicabilidad, que firma el responsable de la seguridad | `L:103`, `dos:97` |
| s08 | POC en servicios externalizados, «salvo por causa justificada y documentada» | `L:131`, `dos:82` |
| s08, s09 | Una empresa mantiene la plataforma del registro; la Secretaría General es la responsable del servicio y decide qué requisitos tiene que cumplir | `L:138`, `L:276`, `reg` §7b, `src/data/opo/supuestos/op6s2.ts:378` |

**Las cuatro preguntas**

1. **Dos frases** (supuesto). La Secretaría fija el límite y también la solución: se pasa en la solución. `op6s1` y `op6s2`
   piden emparejar tareas con cargos, y en `op6s2` quien quiere decidir las medidas es Informática.
2. **Un solo técnico** (otra administración). Hay que elegir qué medida compensa de verdad que un solo técnico tenga
   las dos funciones. `q2` pide la regla general y `q7` niega la excepción por agilidad; aquí se razona para qué sirve separar.
3. **Cuarenta páginas** (ejemplo, otra entidad). Lo que no puede salir de la política es el marco regulatorio. El check
   `L:116` pregunta por el comité y el de `src/data/opo/op6-m6.ts:74`, por los riesgos de los datos personales.
4. **Que firme otro** (supuesto). Contratar el mantenimiento no cambia quién responde del servicio. La explicación en pantalla cita el art. 13.5. `ob-op6-004` y `fco641`
   preguntan qué designa la empresa; aquí el POC es la trampa.

**Lo que se deja a `gobierno-arcedo`:** quién aprueba cada documento, los procedimientos para resolver conflictos y la cadena
de normativa y procedimientos. Aquí se dice que la política la aprueba el órgano competente, pero no se pregunta.

**Deducciones** (no escritas tal cual en la lección)

- Cuánto puede estar parado un servicio es un «requisito del servicio», y por eso lo fija su responsable.
- Que otra persona revise el trabajo es un ejemplo de medida compensatoria, no una lista de la norma. Va rotulado.
- El detalle técnico fuera de la política es una recomendación práctica; la norma solo fija el contenido mínimo.
- Pregunta 2: la opción buena sale de «quien opera el sistema no debería ser quien se audita a sí mismo» (`L:131`).
- Pregunta 4: el art. 13.5 habla de la entidad pública. Que dentro de ella sea la Secretaría General sale de unirlo con el 13.2
  y con `L:138` y `L:276`.

**Contraste con el BOE** (arts. 11, 12, 13 y 28, texto consolidado, 2026-12-24). Todo coincide. El art. 13.5 dice además que la
responsabilidad última reside en la entidad pública destinataria del servicio, lo que respalda la pregunta 4, y que el POC será
el responsable de seguridad de la contratada, de su área o alguien en contacto directo con ella. El art. 11.3 dice que la política detalla las atribuciones de cada
responsable y cómo se resuelven los conflictos. Ni la lección ni el dosier
recogen esas dos frases. La del 13.5 sí sale en el vídeo, en la explicación de la pregunta 4; la del 11.3, no.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Una mañana entera sin registro electrónico y una hoja con el límite de horas sin firmar | Supuesto, sin fecha: una avería. Un rótulo la separa del ataque de `op6s2` (05:10 a 14:30) |
| La Secretaría General fija 4 horas como máximo | Supuesto; ninguna pieza fija ese límite (buscado en `reg`, `op4s1`, `op4-m1` y `op6s2`) |
| Una medida sin hacer un mes después, un domingo con la plataforma caída y la revisión del año siguiente | Supuesto |
| La empresa que mantiene la plataforma ya tiene POC | Supuesto; sigue sin constar en las lecciones (punto 68) |
| Una mancomunidad con un solo técnico y otra entidad con un borrador de 40 páginas | Otras entidades, no el Consorcio |

**Para el registro §9**

- **Punto 20** (episodios con el registro parado): añadir que la avería de este vídeo es un tercero, aparte del ataque y del portátil.
- **Punto 64.** La política de s06 es un ejemplo rotulado, sin cargos del Consorcio. El vídeo dice que la política «tiene que decir» cómo se forma el comité, no que la del Consorcio ya lo diga.
- **Punto 67.** La política común de los municipios se explica sin unirla al Consorcio.

**Lo que le falta a la lección y al dosier** (no es errata; `src/` no se ha tocado)

| Artículo | Texto del BOE | Texto propuesto para la lección |
|---|---|---|
| 13.5, última frase | «Todo ello sin perjuicio de que la responsabilidad última resida en la entidad del sector público destinataria de los citados servicios.» | «Aunque el servicio lo preste una empresa y tenga su POC, la responsabilidad última sigue siendo de la entidad pública que lo recibe (art. 13.5).» |
| 11.3 | «La política de seguridad de la organización detallará las atribuciones de cada responsable y los mecanismos de coordinación y resolución de conflictos.» | «La política detalla qué le corresponde a cada responsable, cómo se coordinan y cómo se resuelven los conflictos entre ellos (art. 11.3).» |

**Segunda lectura del 2026-12-24, aplicada.** En s06, el rótulo «no es la política del Consorcio» entra con `policy`, porque en `s06-01` el documento con polvo sí es la suya.

**Preguntas abiertas para Lidia**

1. ¿Te vale el límite de 4 horas como supuesto, o prefieres que la hoja no lleve cifra?
2. Dónde va cada vídeo en la lección. Propuesta: `ens-arcedo` antes del apartado «Política de seguridad y requisitos mínimos»
   y este al final, antes del cuestionario.
