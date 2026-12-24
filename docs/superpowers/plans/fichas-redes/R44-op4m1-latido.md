### R44 · op4m1 (segunda parte) · «Dos equipos y un relevo: latido, cerebro dividido y quórum»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `nueves-arcedo` (R16, escenas s10 y s11), que se
> parte en dos. La versión vigente es `video/latido-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op4-m1.ts`, `reg` = `docs/superpowers/canon/arcedo.md`,
> `ms` = `docs/superpowers/sources/2026-11-27-op4-fuentes.md`, `ens` = `docs/superpowers/sources/2026-11-26-op6-fuentes.md`.

- **Carpeta:** `latido-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op4m1` · 4 preguntas, 7 tarjetas,
  4 capítulos · estimación 560,0 s (09:20, 1256 palabras), con las dos revisiones y la segunda lectura aplicadas.
- **Hilo:** una guardia en un hospital de ejemplo. El programa del laboratorio se para un minuto y lo levanta el segundo
  servidor, pero las etiquetas de urgencias no salen, porque esa impresora solo se instaló en el primero. De ahí, a la
  vuelta, a la idea de que trabajen los dos, al cable del latido que alguien suelta, a la prueba acordada y a unos
  análisis borrados que el relevo no devuelve. El cierre es
  otra noche con la misma avería, y esta vez sale bien.
- **Imagen:** dos personas que se turnan en un mostrador con una radio que se queda muda. Viene del guion anterior y
  solo sale en el cerebro dividido.
- **Consorcio:** sale una sola vez, al final de s08, con dos datos de registro (pareja activo-pasivo con cable directo; evitar el doble activo depende del
  fabricante). No se dibuja VRRP, ni MAC compartida, ni testigo en su pareja, y no se cuentan los 248 s de `op4s2`.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Activo-pasivo, latido, conmutación automática | `les:160`, tabla que sigue; `ms:443` |
| s08 | ADC1 y ADC2, activo-pasivo, enlace directo, protocolo del fabricante | `les:221`; `reg:361`, `reg:364` |
| s03 | Vuelta automática o manual | tabla de `les` |
| s05 | Activo-activo reparte y aprovecha; activo-pasivo, más simple y previsible | `les:160`; `ms:443` |
| s07 | El que deja de oír no sabe si ha caído el otro o el camino; los dos atienden y escriben | `les:197` |
| s08 | Más de la mitad de los votos; testigo como tercer voto; 2 de 3; tres tipos de testigo | `les:197`, `les:201`; `ms:454`, `ms:463-465` |
| s09 | El testigo, separado de los nodos en red, corriente, armario y sala | Microsoft, «Deploy a quorum witness» (consultada en la revisión de datos) |
| s08 | Cómo se evita depende del fabricante; dos caminos de latido, práctica de diseño | `les:224-228` |
| s10 | `op.cont.3`, pruebas periódicas del plan de continuidad, no de los relevos: disponibilidad de nivel ALTO | `ens:230`; RD 311/2022, op.cont.3.1 |

**Las cuatro preguntas**

1. **Va y vuelve** (ejemplo). Un servidor averiado recupera el servicio cada vez que arranca: la vuelta, a mano. La
   lección y `ob-op4-005` solo dicen que existen las dos formas; aquí hay que elegir una.
2. **Tres al 70 %** (ejemplo). 70 ÷ 2 = 35 y 70 + 35 = 105 %. `op4s1` calcula 260 de 300 sesiones en el único nodo que
   queda, y aguanta; aquí el trabajo se reparte entre dos y no cabe. El check de climatización pide el nombre «N+1».
3. **El testigo en el armario del primero** (ejemplo). Caen dos votos a la vez y queda 1 de 3. El check `les:204-216` es
   el caso contrario (2 de 3), y la `q5` de la lección pregunta si hace falta un testigo, no dónde se pone.
4. **Los análisis de ayer** (ejemplo). Alguien borra datos del almacenamiento común y los dos servidores funcionan: hace
   falta una copia de seguridad. Sustituye a «Un año en verde», que repetía la regla de `salud-arcedo`. No se pregunta en
   los bancos `op` ni en los vídeos de Arcedo. Lo más cercano: `op6s2`, qué copia se restaura tras un ataque
   (`src/data/opo/supuestos/op6s2.ts:457`), y una frase de `op4s1.ts:683`, que lo afirma sin preguntarlo.

La pregunta de los cinco nodos (3 y 2) del guion anterior **se descarta**: es la misma que `ob-op4-008`
(`src/data/opo/bank/op4.ts:111`).

**Deducciones, sin fuente propia**

- Orden de trabajo ante un cerebro dividido (que quede uno, reparar el latido, revisar los datos), rotulado en pantalla
  «orden de trabajo del ejemplo · no es una norma».
- La vuelta también corta el servicio y el relevo se prueba con el trabajo real: práctica de diseño que se sigue de lo
  que dice la lección.
- Un relevo no sustituye a la copia de seguridad: se sigue de que los dos servidores usan los mismos datos.
- «Mayoría simple» en s08: Windows, sin testigo, anula el voto de uno de los dos (`les:201`). Va como nota en pantalla.
- En la pregunta 3, el quórum dinámico de Windows no la cambia mientras los dos votos caigan **a la vez**. Por eso el
  escenario dice «de golpe» y la pregunta fija «mayoría sobre esos tres votos».

**Para el registro §8**

| Dato | Estado |
|---|---|
| Hospital, laboratorio, servidores A y B con almacenamiento común, impresora de etiquetas de urgencias | Ejemplo, sin nombres; no es el Consorcio |
| Un minuto de corte, reinicios cada 20 min, impresora instalada hace un mes, relevo probado hace una semana | Cifras del ejemplo |
| Tres servidores al 70 % | Ejemplo |

**Para el registro §9.** No se ha encontrado ninguna errata en la parte de `op4m1` que usa este vídeo. Un matiz: la
lección dice que `op.cont.1` a `op.cont.4` se aplican «según el nivel»; es correcto, y `op.cont.3` en concreto solo se
aplica en ALTO, que es lo que dice la voz.

**Dónde va cada mitad en la lección (propuesta)**

- `nueves-arcedo`, al terminar «En serie y en paralelo», justo antes del título «Cómo se monta la redundancia» (`les:157`).
- `latido-arcedo`, al final de `blocks`, después del recuadro «Lo que más se confunde» (`les:266`) y antes del
  cuestionario. Así llega con el quórum y el caso del Consorcio ya leídos.

**Preguntas abiertas para Lidia**

1. ¿Te vale el laboratorio de un hospital como ejemplo, o prefieres otro sitio?
2. Los términos ingleses (*heartbeat*, *failover*, *failback*, *split-brain*, *witness*) salen solo en pantalla. ¿Quieres
   que la voz diga alguno?
