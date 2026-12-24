# Revisión de datos: ENS (24-12-2026)

Vídeos: `ens-arcedo`, `responsables-arcedo`, `medidas-arcedo`, `compensar-arcedo`, `gobierno-arcedo` y `firma-arcedo`.
Las 24 claves son correctas y no he encontrado ninguna pregunta con dos respuestas defendibles. No he tocado el repo.

**Recuento:** ALTA 0 · MEDIA 3 · BAJA 5.

## Lo que se pidió comprobar

1. **Tabla de `medidas-arcedo`: correcta.** Contada con un script sobre el texto del BOE: 73 medidas (org 4, op 33, mp 36),
   45 por categoría y 28 por dimensión. Las siete filas que van solo por D o solo por T y cambian entre BAJO y MEDIO son las
   del vídeo: op.pl.4, op.exp.8, op.cont.1, mp.if.4, mp.if.6, mp.info.6 y mp.s.4. También cuadran las celdas que se enseñan
   (op.ext.1, op.cont.1 a 4, mp.info.6, mp.s.2 y mp.com.4).
2. **Pregunta 4 de `responsables-arcedo`: la clave se sostiene.** El artículo 13.5 acaba así: «la responsabilidad última
   resida en la entidad del sector público». El artículo habla de la entidad. Que dentro de ella sea la Secretaría General
   sale de unirlo con el 13.2 (el responsable del servicio determina sus requisitos) y con el canon. Ver B1.
3. **Qué admite la administración en `firma-arcedo`: correcto.** El artículo 10.2.a de la Ley 39/2015 admite la firma
   «cualificada y avanzada basados en certificados electrónicos cualificados»; el 10.2.c, otros sistemas con registro
   previo. La pregunta 4 también: el 9.2 obliga a que se pueda usar a) o b) en todo procedimiento, y los dos meses están en el 9.2.c.
4. **Supuestos que chocan con el registro.** Están rotulados la D de nóminas en MEDIO, la sede en ALTA, el equipo antiguo de
   nóminas, los accesos «de memoria», la clave como única vía y los lápices de memoria. Falta uno: M1.
5. **Vídeos ya producidos.** Con `conformidad-arcedo` y `datos-arcedo` no hay choques. Con `categoria-arcedo` hay uno: M3.

## MEDIA

### M1 · `responsables-arcedo`, `goal` de `s06-politica` (`roles`, `committee`)
- **Qué falla:** se abre la política con las mesas del Consorcio y una página «Comité de Seguridad de la Información ·
  preside la Gerencia · su estructura y composición van en la política». Parece la política del Consorcio y parece que ya lo recoge.
- **Por qué:** en el registro es al revés. La auditoría de la sede anota la no conformidad «org.1: la política no recoge la
  estructura del comité» (`op6s1`, canon punto 64). La voz está bien, porque dice «tiene que decir».
- **Propuesta (`goal`, sin tocar la voz):** añadir al principio «Rótulo fijo «qué debe llevar una política · ejemplo · no es la
  del Consorcio»». Y dejar la segunda página en «comité de seguridad · estructura y composición · art. 12.1» (`committee`),
  sin «preside la Gerencia».

### M2 · `compensar-arcedo`, `s03-03` (`rule-a`) y los `goal` de `s03-p1` y `s10-cierre`
- **Qué falla:** «Medir también está bien, pero eso se exige en categoría alta».
- **Por qué:** op.mon.2, Sistema de métricas, se aplica en las tres categorías, y `gobierno-arcedo` lo dice en `s09-04` y lo
  rotula «todas las categorías». Además, el anexo II (apartado 6) ya pone «métricas básicas» en L2. Lo propio de L4 es usarlas
  «de modo sistemático para la toma de decisiones».
- **Propuesta, voz de `rule-a`:** «Comprobar con datos si es eficaz, y decidir con ellos, ya es del cuatro, el mínimo de la categoría alta.»
- **Propuesta, `goal` de s03:** «decidir con métricas de eficacia: L4, el mínimo de ALTA» (`rule-a`).
- **Propuesta, `goal` de s10:** «MEDIA: escrito · ALTA: medido y usado para decidir» (`rule-3`). Así casa con la pregunta 4 del vídeo.

### M3 · `medidas-arcedo`, `s07-01`
- **Qué falla:** «Supón que una avería retrasa el pago de las nóminas», y por eso la disponibilidad sube a MEDIO.
- **Por qué:** `categoria-arcedo` (`s03-02`) pone «cobrar la nómina con un día de retraso» como ejemplo de nivel BAJO. Quien
  vea los dos oye el mismo daño con dos niveles. MEDIO pide un perjuicio grave (anexo I).
- **Propuesta, voz:** «Supón que una avería deja a la plantilla varias semanas sin cobrar. El responsable del servicio lo
  revalora, y sube la disponibilidad de bajo a medio.» El resto, igual. La pregunta en pantalla no cambia.

## BAJA

### B1 · `responsables-arcedo`, `s09-01`, `why`
- **Qué falla:** la explicación no cita la norma que sostiene la respuesta.
- **Propuesta (`why`):** «La responsabilidad última sigue en la entidad pública (artículo 13.5)».

### B2 · `firma-arcedo`, `s06-02`
- **Qué falla:** «La firma es siempre de una persona, con nombre y apellidos» es más rotundo que la fuente.
- **Por qué:** según el artículo 3.14 del eIDAS, el certificado de firma confirma «el nombre o el seudónimo» de la persona.
- **Propuesta:** «La firma es siempre de una persona concreta, de carne y hueso.»

### B3 · `firma-arcedo`, `s10-01` (`rule-1`)
- **Qué falla:** «la firma avanzada le bastaba», sin la condición. La avanzada sola no cumple el artículo 10.2.a. La ficha de
  pantalla sí lo dice («avanzada + certificado cualificado»), y la voz no.
- **Propuesta:** «El aviso salía porque cambió el documento después de firmarlo. Y su firma avanzada, con certificado cualificado, le bastaba.»

### B4 · `firma-arcedo`, `s08-07` (`clerk`)
- **Qué falla:** solo se nombra el consentimiento. El artículo 12.2 pide dos cosas, que el interesado «se identifique ante el
  funcionario» y que consienta.
- **Propuesta:** «Un funcionario habilitado comprueba quién es, y lo identifica o firma por él.» Y después: «Eso sí, necesita
  su consentimiento expreso.»

### B5 · Ficha `R27-op6m7.md`, «Para el registro §9» (no afecta al vídeo)
- **Qué falla:** dice que no consta que el Consorcio conceda ayudas. Sí consta una línea de ayudas para adaptar viviendas, con
  unas 900 solicitudes (`op6s2`, canon §7).
- **Propuesta:** «Consta una línea de ayudas para adaptar viviendas (`op6s2`). La de Rosa es inventada y va rotulada como ejemplo.»

## Fuentes abiertas

- **boe.es:** RD 311/2022 (articulado y anexos I a III), Ley 39/2015 (arts. 9 a 12), Ley 40/2015 (arts. 40 a 42), RD 203/2021
  (arts. 20 y 21) e ITS de Informe del Estado de la Seguridad (III.2 y III.3: al menos anual, con INES).
- **eIDAS:** EUR-Lex devolvió una página vacía. Leí en boe.es el texto **original de 2014** (arts. 3, 22, 25, 26 y 35). El
  consolidado, con la reforma de 2024, no lo he podido abrir; ahí me apoyo en la lección.
- **Repeticiones:** comparadas las 24 preguntas con los `check` y `quiz` de op6m1, m3, m6 y m7, el banco de op6, los
  laboratorios, los supuestos `op6s1` y `op6s2`, las tarjetas y los tres vídeos producidos. No hay ninguna repetida.
