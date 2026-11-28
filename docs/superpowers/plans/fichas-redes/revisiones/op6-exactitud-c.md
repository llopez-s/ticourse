# Revisión de exactitud · op6 (c): `datos-arcedo` (R25, op6m5) y `firma-arcedo` (R27, op6m7)

Revisor de exactitud, 2026-11-28. Solo lectura. Contrastado con `src/data/opo/op6-m5.ts`, `src/data/opo/op6-m7.ts`,
el dosier `docs/superpowers/sources/2026-11-26-op6-fuentes.md` (§5, §6, §7, §10, §14), los supuestos
`src/data/opo/supuestos/op6s1.ts` y `op6s2.ts` y, donde había duda, el BOE consolidado:

- Ley 39/2015 (BOE-A-2015-10565), arts. 9 y 10, redacción de la Ley 11/2022 (vigor 30-6-2022).
- LOPDGDD (BOE-A-2018-16673), arts. 33.5, 73.r y 77.

No hay cálculos que rehacer en estos dos guiones: solo plazos literales, y los he comprobado uno a uno.

**Resumen.** No hay nada que BLOQUEE. Las ocho preguntas tienen una sola respuesta correcta, y los puntos que
pedía el encargo están bien: plazos, art. 77, gravedad de no notificar una brecha, subencargado, consulta previa,
arts. 9 y 10 de la Ley 39/2015 y el control exclusivo. Hay dos hallazgos MEDIA en `datos-arcedo`: el art. 33.5 de la
LOPDGDD aplicado a una empresa privada, y el `trapWhy` de la pregunta 2. El resto es BAJA.

---

## 1. `datos-arcedo` (op6m5, R25)

### Puntos que pedía el encargo: comprobados y correctos

- **Plazos.** Derechos: un mes, prorrogable otros dos (art. 12.3; dosier `§5`, tabla, fila 12). Brecha: «sin
  dilación indebida y, de ser posible, a más tardar 72 horas» desde la constancia (art. 33; `op6-m5.ts:118`).
  Consulta previa: ocho semanas, prorrogables seis (art. 36; `op6-m5.ts:124`). Bien en la voz (s04-02, s08-04/05,
  s10-02), las tarjetas y los `goal`.
- **Art. 77 LOPDGDD.** Comprobado en el BOE: 77.1 c) AGE, CC. AA. y entidades locales; d) organismos públicos;
  i) universidades públicas; j) «Los consorcios». 77.2 (redacción de 2023): resolución que declara la infracción y
  fija medidas, «con excepción de la prevista en el artículo 58.2.i». 77.3: actuaciones disciplinarias y
  amonestación. 77.5: Defensor del Pueblo. El `goal` de s11-multa y la voz de s11-02 a s11-04 son correctos.
- **Gravedad de no notificar una brecha (pregunta 5).** Comprobado en el BOE: art. 73.r) es grave («El
  incumplimiento del deber de notificación a la autoridad de protección de datos de una violación de seguridad…»).
  El 77.2 remite a los arts. 72 a 74, así que para un consorcio la calificación es la misma (`op6-m5.ts:175`). La
  marcada (1, «Grave») es la única correcta. «Muy grave», «leve» y «no es infracción» son falsas. El enunciado
  dice «con riesgo para las personas», que descarta la excepción del «improbable». Bien.
- **Subencargado (pregunta 3).** Art. 28.2: autorización previa por escrito (`op6-m5.ts:89`). Que la opción B
  («Nada: su contrato ya la cubre») no sea defendible se sostiene incluso con una autorización general en el
  contrato, porque el 28.2 obliga entonces a informar al responsable de cada cambio previsto. Así que «nada» sigue
  siendo falso. Una sola respuesta.
- **Consulta previa (pregunta 4).** Art. 36 tras una EIPD con riesgo alto (`op6-m5.ts:124`). La C (el DPD aprueba)
  contradice el papel asesor de los arts. 38 y 39. Una sola respuesta.
- **Pregunta 1 (consentimiento).** Art. 7.3: retirarlo, tan fácil como darlo (`op6-m5.ts:28`). Una sola respuesta.
- **Repeticiones.** Ninguna pregunta repite un `check` ni el `quiz` de la lección. Tampoco repiten las decisiones
  de `op6s1`/`op6s2`: `op6s2.ts:348-357` trata las 72 horas en un multi, pero el vídeo no lo pregunta.

### Hallazgos

**D1 · MEDIA · s06-04 (voz) y `goal` de s06-encargo (`contract`). La norma reguladora del art. 33.5 no sirve para
una empresa privada.**
- *Qué dice.* Voz: «Esa relación se fija en un contrato u otro acto jurídico, con un contenido mínimo. En el sector
  público también vale una norma que la regule.» Rótulo: «sector público: también una norma reguladora (LOPDGDD
  art. 33.5)». Los dos van justo después de la empresa de nóminas.
- *Qué está mal.* Comprobado en el BOE: el 33.5 permite atribuir las competencias de encargado mediante norma
  reguladora solo a «un determinado órgano» de la AGE, de las CC. AA. o de la Administración Local, o a sus
  organismos vinculados o dependientes. A una empresa privada, no. Tal como está, se entiende que el Consorcio podría
  encargar las nóminas a la empresa con una norma, y eso es falso. La lección (`op6-m5.ts:89`) y el dosier (`§6`,
  fila 33) lo dicen en genérico, pero no lo atan a la empresa. Sería bueno que alguien precise también la lección:
  es un aviso, no un encargo para el escritor.
- *Arreglo.*
  - Voz s06-04: «Esa relación se fija en un contrato u otro acto jurídico, con un contenido mínimo. Y si el
    encargado es otro organismo público, también vale una norma que lo regule.» (+3 palabras)
  - Rótulo: «contrato u otro acto jurídico · contenido del art. 28.3 · si el encargado es un órgano u organismo
    público: también una norma reguladora (LOPDGDD art. 33.5)».
  - Si no hay sitio, quitar la segunda frase de la voz y dejar solo el rótulo corregido.

**D2 · MEDIA · s05-p2, `trapWhy` de la pregunta 2 (y matiz en s05-03).**
- *Qué dice.* `trapWhy`: «La base en la ley quita la portabilidad, pero no los demás derechos».
- *Qué está mal.* «No los demás derechos» es demasiado amplio. El art. 17.3.b del RGPD excluye también la
  **supresión** cuando el tratamiento es necesario para cumplir una obligación legal o una misión de interés público
  (RGPD consolidado, EUR-Lex 02016R0679, art. 17.3.b). Ni la lección ni el dosier lo recogen, pero el `trapWhy`
  afirma algo que el reglamento contradice.
- *Arreglo.* `trapWhy`: «La base en la ley quita la portabilidad, pero no la oposición». En la voz de s05-03 («Lo
  que se cae es la portabilidad») el riesgo es menor, porque la regla que sigue lo acota («oposición sí,
  portabilidad no»). Puede quedarse. Si se quiere afinar, sin alargar: «Lo que no cabe es la portabilidad».

**D3 · BAJA · `goal` de s06-encargo (`who`): artículo de la definición.**
- *Qué dice.* «responsable del tratamiento · decide para qué y cómo · art. 24 RGPD · y tiene que poder demostrarlo».
- *Qué está mal.* La definición («determine los fines y medios») es del art. 4.7. El 24 es la obligación de aplicar
  medidas y poder demostrarlo. La lección hace la misma yuxtaposición (`op6-m5.ts:89`), así que no es falso, pero el
  rótulo atribuye la definición al 24.
- *Arreglo.* «responsable del tratamiento · decide para qué y cómo (art. 4.7) · y tiene que poder demostrar que
  cumple (art. 24)».

**D4 · BAJA · `goal` de s07-p3 (`rule-c`): autorización «específica o general».**
- El art. 28.2 dice «autorización previa por escrito, específica o general». El rótulo («subencargado: autorización
  previa por escrito del responsable») es correcto. Si cabe, añadir «específica o general», para que nadie piense que
  cada subencargado necesita un papel nuevo. Opcional.

**D5 · BAJA · s13-05, frase final.**
- *Qué dice.* «Antes de tocar un dato personal, busca la norma que te lo encarga».
- *Qué está mal.* Choca con la pregunta 1 del mismo vídeo: el boletín voluntario se apoya en el consentimiento, no
  en una norma que lo encargue. Como lema de una administración que ejerce competencias se entiende, pero en
  absoluto no es cierto.
- *Arreglo* (si se quiere afinar; mismas palabras): «Antes de tocar un dato personal, busca en qué te apoyas para
  tratarlo». En pantalla, lo mismo.

**D6 · BAJA · s01-01, «nadie le multa».**
- Es exacto en lo jurídico. Gramaticalmente, el objeto directo de «multar» referido al Consorcio (una cosa, no una
  persona) pide «lo»: «nadie lo multa». Lo dejo a la revisión de naturalidad.

**D7 · BAJA · s08-04, «Sin dilación».**
- El art. 33 dice «sin dilación indebida». Simplificarlo en la voz es aceptable, porque el rótulo de s08 (`clock`)
  lo da literal. Sin cambio obligatorio.

---

## 2. `firma-arcedo` (op6m7, R27)

### Punto clave del encargo: dónde dice la ley que siempre debe poder usarse un certificado cualificado

Comprobado en el BOE (Ley 39/2015, texto consolidado; arts. 9 y 10 en la redacción de la Ley 11/2022, en vigor
desde el 30-6-2022):

- **Art. 9.2, párrafo que sigue a la letra c)** (identificación): «Las Administraciones Públicas deberán garantizar
  que la utilización de uno de los sistemas previstos en las letras a) y b) sea posible para todo procedimiento, aun
  cuando se admita para ese mismo procedimiento alguno de los previstos en la letra c)».
- **Art. 10.2, párrafo que sigue a la letra c)** (firma): la regla equivalente, «para todos los procedimientos en
  todos sus trámites».

Por tanto, la pregunta 3 es correcta. Su respuesta («siempre debe poder usarse un certificado cualificado, de firma
o de sello») coincide con el texto: basta con **uno** de los sistemas a) o b), así que «o» es correcto. La lección
(`op6-m7.ts:124`, «Siempre debe poder usarse un sistema de las letras a) o b)») y el dosier (`§10`, fila del art. 9)
lo respaldan. Ojo: la redacción original de 2015 decía otra cosa (admitir uno de la c) «conllevará la admisión de
todos» los de a) y b)). No hay que volver a ella.

Las opciones de la pregunta 3: la A («ya es eficaz») es la trampa y es falsa, porque la eficacia no exime del
párrafo citado. La B (lo acepta el interesado) y la D (solo el Estado) son falsas. Una sola respuesta.

### Punto clave del encargo: ¿prestar tarjeta y PIN rompe el control exclusivo del art. 26?

Sí, es defendible. El art. 26.c exige que la firma se cree con datos que el firmante puede usar «con un alto nivel
de confianza, bajo su control exclusivo» (dosier `§7`, fila 26; `op6-m7.ts:44`). Con la tarjeta y el PIN en manos
del equipo, otras personas pueden crear firmas a su nombre, así que ese control ya no es exclusivo.

Podría discutirse que también se resienten a) «vinculada al firmante de manera única» o b) «permite
identificarlo». Pero ninguna de las dos está entre las opciones. Las que hay son d) detección de cambios (no se ve
afectada), certificado cualificado (requisito de la cualificada), control exclusivo y sello de tiempo (no es
requisito). Así que la marcada (2) es la única correcta. La trampa (certificado cualificado) y su `trapWhy` son
exactos (art. 3.12; `op6-m7.ts:37`).

La lección no trata el caso del préstamo. Es una aplicación del art. 26.c, no un dato nuevo, y el rótulo
«fuera del Consorcio» evita atribuírselo al escenario. Sin cambios.

### Resto, comprobado y correcto

- Peldaños: firma electrónica 3.10, avanzada 3.11/26, cualificada 3.12 = avanzada + certificado cualificado (art. 28,
  anexo I) + dispositivo cualificado (arts. 29–31, anexo II). «Firma simple» no es término del Reglamento (dosier
  `§7` y `§14.16`).
- Art. 25.2: solo la cualificada equivale a la manuscrita. Firma de persona física (art. 3.9), sello de persona
  jurídica. Sello de tiempo, art. 41.2.
- Ley 40/2015: arts. 41 y 42 (sello electrónico o CSV comprobable en la sede) (`op6-m7.ts:154`).
- Ley 39/2015: art. 9.2 (tres vías), art. 11 (basta identificarse; firma para solicitudes, declaraciones
  responsables o comunicaciones, recursos, desistimientos y renuncias), arts. 9.2.c y 10.2.c (previa comunicación a
  la SGAD y eficacia a los dos meses). Comprobado en el BOE.
- Pregunta 2: el art. 25.1 no niega efectos ni admisibilidad como prueba por ser electrónica o no cualificada. Una
  sola respuesta. Ninguna de las tres preguntas repite un `check`, el `quiz` ni el emparejamiento de
  `op6s1.ts:370-392`, que trata sede, sello, empleado público y CSV, no lo que preguntan.

### Hallazgos

**F1 · BAJA · `goal` de s07-p3: falta la fuente de la regla.**
- El rótulo de la pregunta 3 no cita dónde está la regla, y es justo lo que un opositor querrá apuntar.
- *Arreglo.* Rótulo pequeño en `ok-3`: «Ley 39/2015, art. 9.2, párrafo final (y 10.2 para la firma) · uno de los
  sistemas a) o b), posible en todo procedimiento». Sin coste de voz.

**F2 · BAJA · s05-02 y `options[2]` de la pregunta 2: «valor de prueba».**
- El art. 25.1 habla de «admisibilidad como prueba en procedimientos judiciales» (dosier `§7`, fila 25), no del
  «valor» probatorio, que lo pondera el juez. La lección usa «valor de prueba» (`op6-m7.ts:35`), así que no es
  contradicción con la fuente del curso. Aun así, en un test, «valor» puede leerse como peso probatorio.
- *Arreglo* (opcional): opción C «No se le niegan efectos ni se rechaza como prueba por ser electrónica». Voz
  s05-02: «No se le pueden negar efectos ni rechazarla como prueba solo por ser electrónica, o por no ser
  cualificada». Mismas palabras, más o menos.

**F3 · BAJA · s06-05, «Y a los dos meses, ya vale».**
- Es exacto como regla de eficacia. Omite que, durante esos dos meses, el órgano estatal puede acudir a la vía
  judicial por seguridad pública, con informe vinculante de la Secretaría de Estado de Seguridad en diez días
  (`op6-m7.ts:130`; BOE, art. 9.2.c). No hace falta decirlo en voz.
- *Arreglo* (opcional): rótulo `two`: «eficaz a los dos meses de la comunicación, si el Estado no acude a la vía
  judicial».

**F4 · BAJA · s02-01, «Todo esto lo ordena un reglamento europeo».**
- «Todo esto» sigue al gancho, que incluye la sede, los justificantes y la identificación. Eso es de las Leyes 39 y
  40/2015, no del eIDAS. Lo que ordena el reglamento son los tipos de firma y sello.
- *Arreglo* (mismas palabras): «Los tipos de firma los ordena un reglamento europeo. Y la firma, piénsala como una
  escalera.»

**F5 · BAJA · `goal` de s04-sello (`company`): «sello electrónico · persona jurídica · art. 3.25».**
- La persona jurídica aparece en el 3.24 («creador de un sello»). El 3.25 define el sello por su función: origen e
  integridad. Así, el rótulo atribuye al 3.25 lo que dice el 3.24.
- *Arreglo.* «sello electrónico · de una persona jurídica · arts. 3.24 y 3.25».

---

## 3. Lo que está bien y no hay que tocar

**`datos-arcedo`**
- Las cinco preguntas, con sus `answer` y `trap`. Solo cambia el `trapWhy` de la pregunta 2 (D2).
- Las seis tarjetas de examen.
- Todos los plazos (1 + 2 meses, 72 h desde la constancia, 8 + 6 semanas).
- La lista y los efectos del art. 77, con 77.3 y 77.5 en pantalla.
- La DA 1.ª (s06-05/06) y el inventario del art. 31.
- El DPD: obligatorio, sin instrucciones, más alto nivel jerárquico, protección del art. 38. Distinto de la USI.
- El cifrado y la exención del 34.3 con documentación del 33.5.
- La AEPD como autoridad porque la comunidad no tiene una propia (`op6-m5.ts:130`).
- La regla final «misma infracción, otro final».

**`firma-arcedo`**
- Las tres preguntas tal cual, incluida la pregunta 3: confirmada contra el texto vigente del BOE.
- Las cinco tarjetas.
- La escalera y el «cualificada = avanzada + certificado cualificado + dispositivo cualificado».
- Firma de persona y sello de organización.
- La diferencia entre sello y sello de tiempo.
- Las dos vías del art. 42.
- La lista de actos del art. 11.
- El régimen de comunicación previa con eficacia a los dos meses (correcto frente a la «previa autorización» del
  RD 203/2021, dosier `§14.1`).
- Los rótulos «fuera del Consorcio» y «supuesto».
