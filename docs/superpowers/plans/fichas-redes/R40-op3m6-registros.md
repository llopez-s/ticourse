### R40 · op3m6 (segunda parte) · «Syslog, hora y flujos: la noche en que se cortó la copia»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `gestion-arcedo` (R33), que se partió en dos por
> decisión de Lidia. La versión vigente es `video/registros-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op3-m6.ts`, `banco` = `src/data/opo/bank/op3.ts`, `reg` = `docs/superpowers/canon/arcedo.md`.

- **Carpeta:** `registros-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op3m6` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 495,0 s (08:15, 1101 palabras), con la revisión del 24 de diciembre aplicada.
- **Hilo:** una copia nocturna se quedó a medias y por la mañana todo funciona. Con los registros se sabe qué pasó, con la zona
  horaria se ordena, con SNMP se confirma que el enlace volvió y con los flujos se ve cuánto se copió. Una llamada confirma la
  causa: un cambio previsto, hecho en el enlace de al lado.
- **Imágenes:** el cuaderno de un vigilante de noche (syslog; sustituye al diario de a bordo), la factura detallada del móvil
  (flujos) y una encuesta (muestreo).

**La noche, en hora local (ejemplo)**

| Hora | Qué pasa | De dónde se sabe |
|---|---|---|
| 01:30:02 | Empieza la copia, del servidor A al B | Flujo |
| 02:41:08 | Inicio de sesión de administración en DIST1 (6) | Syslog |
| 02:43:05 | Cambio de configuración guardado (5) | Syslog |
| 02:43:11 | Último paquete de la copia, con unos 40 GB pasados | Flujo |
| 02:43:12 | Interfaz sin enlace (3) | Syslog |
| 02:43:57 | Error en el servidor de copias, que lo apunta como 01:43:57+00:00 | Syslog |
| 02:45 y 02:50 | La interfaz, caída y después levantada | Sondeo SNMP |

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Severidades de 0 a 7 y ejemplos 3, 5 y 6; PRI = facilidad × 8 + severidad | `les:143`, `:149-156`, `:166-167` |
| s04 | Marca con fecha, hora y desplazamiento; formato BSD sin año ni zona; `timeQuality` | `les:143`, `:164`, `:173-176` |
| s06 | UDP 514 sin confirmación; TLS en TCP 6514, que pierde menos pero no garantiza todo (RFC 5425 §6.3); sondeo cada 5 minutos; `op.exp.8`, sin plazo, que se deja por escrito por el refuerzo R3, desde nivel MEDIO | `les:32`, `:195`, `:201`, `:409`; `src/data/opo/op6-m3.ts:184`; `docs/superpowers/sources/`, dosier de op6 |
| s07 | Flujo y clave; exportador y colector; IPFIX; SCTP obligatorio de implementar, UDP y TCP opcionales, solo en pantalla | `les:221`, `:225` |
| s08 | Cada sentido es un flujo aparte | `les:243-244` |
| s09 | Muestreo de uno de cada N, a costa de los flujos pequeños | `les:221` |

**Cuentas** (comprobadas con un script): 187 = 23 × 8 + 3. De 02:41:08 a 02:43:05 van 117 s («dos minutos»), y de ahí a
02:43:12, 7 s. De 02:43:12+01:00 a 01:43:57+00:00, 45 s. 40 GB en 4389 s son 72,9 Mbit/s, unos 27 millones de paquetes de 1500
octetos. Con muestreo aleatorio de 1 de cada 1000, una conexión de 5 paquetes aparece el 0,5 % de las veces.

**Las cuatro preguntas**

1. **Guardar solo lo grave** (supuesto). Con un filtro de 0 a 3 queda la caída, sin lo que la explica. El guion anterior pedía
   el rango del filtro; aquí el rango está dado y se pregunta qué se pierde. `q5`, `ob-op3-035` y el check `les:178-191`
   calculan un PRI.
2. **Qué fue antes** (ejemplo). Dos marcas con distinto desplazamiento, separadas 45 s. `ob-op3-040` pregunta qué significa
   `timeQuality`. En `op3s2` el reloj está mal; aquí los dos van en hora, y lo dice el escenario.
3. **El otro registro** (ejemplo). Los 600 MB de B hacia A son las respuestas. El check `les:248-261` y `q8` preguntan qué
   fuente usar y qué aporta un flujo; el sentido solo se comenta en el ejemplo de la lección (`les:243-244`).
4. **No sale nada** (otra red). Con muestreo de 1 de cada 1000, no ver una conexión de 5 paquetes no prueba nada. Viene de «uno
   de cada mil», convertida en una búsqueda real. En `q8` el muestreo solo sale en una opción falsa.

**Deducciones** (no están escritas en la lección)

- El sondeo de SNMP sirve para confirmar que un enlace volvió. Sale de que SNMP da el estado de la interfaz (`les:21`).
- Una conversación larga puede salir en varios registros, porque también se envían cuando el flujo caduca (`les:221`). Por eso
  el rótulo dice «40 GB, sumados todos sus registros».
- Guardar lo normal y alarmar solo con lo grave es un consejo del guion, no de una norma.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Toda la noche de la tabla, la copia de 40 GB y los servidores A y B | Ejemplo. No es la copia diaria del registro electrónico, que es a las 22:00 (`reg:242`) |
| DIST1 manda sus registros por UDP 514 | Ejemplo, igual que en el check `les:206`. El registro no dice qué equipos admiten TLS |
| MON1 guarda solo de 0 a 3 | Supuesto; no hay ningún filtro fijado |
| Red con muestreo de 1 de cada 1000 | Otra red, no el Consorcio |
| `02:45` y `02:50` | Horas nuevas según `canon-check`, solo de este ejemplo |

**Para el registro §9.** Ninguna errata. Sin fijar: si DIST1 usa UDP 514 o TLS. El check `les:206` lo pone en UDP y `q6`
(`les:394`) busca cómo protegerlo; no se contradicen, pero el registro no lo recoge.

**Segunda lectura del 2026-12-24, aplicada.** `s05-02` empieza por «El servidor apunta…».

**Preguntas abiertas para Lidia**

1. **syslog** «sis log» e **IPFIX** «i pe fix» vienen de `video/siem/lexicon.json` y `video/fuentes-analista/lexicon.json`. ¿Los
   lees así?
2. Dónde va en la lección. Propuesta: al final, antes del cuestionario, con `gestion-arcedo` tras la seguridad de SNMP.
