# Auditoría de contenido y nivel de exámenes — 2026-11-30

Revisión de solo lectura sobre `origin/main` (45390116), las tres pistas. No se ha tocado
contenido. «Comprobado» = con evidencia (grep, script o fuente oficial). «Criterio» = juicio del
revisor. Ordenado por impacto en aprobar el examen real.

## Resumen

| Pista | ¿Falta temario? | ¿Nivel de preguntas? | ¿El simulacro mide de verdad? |
|---|---|---|---|
| Security+ | Muy poco en objetivos; huecos en la **lista oficial de acrónimos** | Bueno (escenarios, BEST/MOST/FIRST) | **No**: repite preguntas ya vistas |
| GCTI | Huecos de **herramientas y métodos** de FOR578 | **Bajo**: memoria, distractores de broma, la respuesta larga es la buena en el 88 % | **No**, y el ritmo no se parece al real |
| Redes y ENS | Tabla del temario cubierta; faltan MAGERIT, gestión de red y la parte española de los temas 6–8 | Adecuado; muy bueno en artículos y plazos de op6 | **No**: sin penalización, sin temas 6–8 y la respuesta larga es la buena en el 66 % |

## Problema común a las tres pistas (el más grave)

1. **El simulacro principal solo usa las preguntas de los quizzes de lección.** (Comprobado:
   `sampleExam` en `src/data/course.ts:155` solo lee `modules[].quiz`.) Quien ha hecho las lecciones
   ya ha visto todas las preguntas del simulacro, así que la nota mide memoria y sobrevalora la
   preparación. Las preguntas de nivelación (60 por pista en GCTI y Security+) nunca entran.
2. **El orden de las opciones es el mismo en cada intento.** (Comprobado: semilla fija por id en
   `QuizEngine.tsx:57`.)

## Security+ (SY0-701)

**Formato (comprobado, comptia.org):** hasta 90 preguntas, 90 min, aprobado 750 sobre 100–900.
El SY0-701 se retira el 11-6-2027 en inglés y el **13-8-2027 en español**. El SY0-801 salió el
17-11-2026, solo en inglés. Excluir sp7 del simulacro es correcto si se examina antes de esas fechas.
El 85 % de la app es un margen razonable, pero solo con preguntas no vistas.

**Temario (comprobado):** los ~190 subpuntos de los objetivos tienen lecciones. Los huecos están en la
**lista oficial de acrónimos**. Estos tienen 0 apariciones en `secplus/`, `security/` y `practical/`:

- TACACS+, CHAP/PAP/MS-CHAP
- HOTP/TOTP y HMAC
- **PII/PHI** (0 en todo `src`)
- STIX/TAXII/AIS
- OWASP
- PKCS/P12/PEM, OID
- L2TP/PPTP/GRE
- WPS (TKIP/CCMP solo en el glosario)
- BPDU guard/STP
- VDI, VPC, UEM
- Menores: VoIP/SRTP, RTBH, DNAT/PAT, PUP, SPIM, SEH, EULA, SDK, UAT, DPO/ISSO, MaaS, FPGA, KEK

Solo de pasada: CASB, SWG, ASLR/DEP, NTLM, SNMPv3, measured boot, SDLC, SCEP, RAID.

**Nivel:**

- Banco de lecciones a nivel de examen; sin claves erróneas en ~75 preguntas revisadas (criterio).
- La respuesta correcta a veces se delata por el estilo. En 36/308 es una etiqueta corta cuando los
  distractores llevan «because…». Es la única más corta en el 95/308 (31 %), así que el arreglo de la
  respuesta larga se pasó de rosca (comprobado). Ejemplos: sp5m4q5, sp5m4q1, sp4m8q3, sp2m8q7.
- Distractores flojos en D3: sp3m4q3, sp3m4q6, sp3m2q7.
- Las formas A/B/C son más fáciles que el examen real aunque estén etiquetadas «analyze»: casi todo es
  emparejar definiciones (exam-A-d2-12, exam-A-d4-3) (criterio).

**Formas A/B/C (comprobado):**

- Las tres usan las mismas 86 semillas con el mismo juego de opciones y solo cambian el caso.
- Cada caso tiene una respuesta correcta distinta, así que en la tercera forma se acierta por
  descarte.
- La puerta de preparación (`securityLearning.ts:160`) compara ids de pregunta y no detecta esa
  reutilización.
- Hay 12 PBQ (4 por forma) y 15 labs. No hay arrastrar y soltar para colocar dispositivos (3.2) ni para
  relacionar ataques con indicadores (2.4).

**Errores menores (comprobado):**

- sp3m4q3 pide «two conditions» pero solo admite una respuesta.
- El texto `why.en` de las PBQ está en castellano.
- La familia de PBQ 6 cambia de objetivo entre formas: 4.8 en la B, 3.4 en la C.

## GCTI (GIAC)

**Formato (comprobado, giac.org):** 82 preguntas, 3 h, aprobado 71 %, a libro abierto (solo papel).
Solo se pueden saltar unas pocas preguntas y no se puede volver a las ya respondidas. La app lo explica
bien en s6m1, pero:

- El simulacro es de 50 preguntas en 60 min (1,2 min/pregunta frente a ~2,2) y dice «como el examen
  real».
- s6m1 aconseja «marca y salta, vuelve al final», y en el examen real no se puede volver.

**Nivel (el punto más débil de todo el curso):**

- **La respuesta correcta es la opción más larga en 185/210** (comprobado). Ejemplos de longitudes,
  con la correcta marcada con *:
  - s4m5q8: 24/*134/17/26
  - s3m4q10: 70/*171/56/52
  - s5m1q8: 32/*138/22/30
  - s1m5q2: 38/*141/63/45

  Suele ser la única opción con justificación. Se puede aprobar sin saber.
- Los enunciados son muy cortos (88 caracteres de media) y solo 4 de 210 son casos (comprobado). Cerca
  del 75–80 % es de memoria o definición (criterio).
- Hay distractores de broma que no obligan a discriminar: s4m3q3 «Which font the report uses»,
  s5m5q2 «Salary negotiations», s5m2q1, s5m5q3, s5m4q6.
- Ambiguas: s1m1q4 (la opción «HUMINT/OSINT» junta dos disciplinas) y s3m5q5 (enunciado confuso).
- No se ha visto ninguna clave errónea.

**Temario (comprobado contra los objetivos de GIAC y el temario de FOR578):** los marcos principales
están bien cubiertos: Kill Chain, Diamond, ATT&CK, STIX/TAXII, ACH, sesgos y atribución. Faltan:

1. Almacenar inteligencia, MISP u OpenCTI (0).
2. Herramientas de análisis de enlaces, Maltego (0).
3. Pivotar sobre certificados TLS con JA3/JARM, Censys o crt.sh (0).
4. Modelado de amenazas y plan de colección (0–1).
5. Rule of 2, guía de estilo y reglas de clustering (0).
6. Construir un modelo de atribución (solo hay niveles).
7. Generación de hipótesis y lagunas de conocimiento.
8. Los cuatro tipos de detección de amenazas.
9. Varias kill chains enlazadas.
10. Fuentes de memoria y red: Volatility, Zeek, PCAP (0–2).
11. Casos de estudio del temario: Aurora, Carbanak, HEXANE… (0).
12. Repositorios y agregación (Excel).

La sección s1 es la más corta (5 lecciones, ~2.000 palabras, 30 preguntas).

## Redes y ENS

**Temario:** cada línea de la tabla del diseño tiene lección (comprobado). El temario literal no está
en el repo, así que lo que sigue son sondeos (criterio):

- **MAGERIT (0, comprobado)**, el método de análisis de riesgos del ENS
- SNMP, syslog y NetFlow (0)
- VoIP/SIP (0)
- TACACS (0)
- CPSTIC (0)
- DNIe/FNMT (0)
- QoS/DiffServ (poco)
- Transición a IPv6 (poco)
- ENI, RD 4/2010 (sin preguntas)

**Temas 6–8 vía Security+ (comprobado):**

- No entran en el simulacro de esta pista.
- Solo se practican en inglés.
- No tienen ningún ángulo español: CCN-CERT y sus herramientas (CLAUDIA, CARMEN, GLORIA…), guías
  CCN-STIC de SOC, forense o pentest, UNE 71505/71506, ISO 27037, LECrim y Código Penal (todo 0).

**Nivel:**

- Adecuado: cifras exactas en op1–op5, y artículos y plazos en op6, varios comprobados contra el BOE.
- Solo 56/256 preguntas son de literalidad normativa.
- op1 tiene un supuesto; los demás bloques tienen dos.

**Simulacro (comprobado):**

- **No penaliza los fallos**, así que premia contestar al azar y nunca se practica cuándo dejar en
  blanco.
- Pesos iguales (1/6).
- La respuesta correcta es la más larga en 169/256. Ejemplos: op2m4q3 42/40/*150/39,
  op5m4q8 36/54/52/*127, op4m3q6 *178/76/71/58.

**Pendiente de verificar:**

- op6m4q6: la cita «en el momento en que se produzcan».
- op6m4q4: el plazo de un mes del plan de acciones correctivas.
- op6m4q8: si NIS2 ya se ha traspuesto. Depende de la fecha; revisarlo antes de cada convocatoria.
- op2m3: TLS 1.3 «RFC 9846». La referencia clásica es la RFC 8446.

**Errata (comprobado):** `tracks.ts:184` sigue diciendo «En construcción: disponible el bloque de
redes».

## Prioridades propuestas

1. **Simulacros con preguntas no vistas** en las tres pistas: un banco reservado (que puede empezar
   con las de nivelación) y opciones barajadas en cada intento.
2. **GCTI: reescribir las opciones** para que tengan longitud y estilo parecidos, cambiar los
   distractores de broma y añadir preguntas de caso largas. Ajustar el simulacro a 82 preguntas en
   3 h (o el mismo ritmo) y quitar «vuelve al final».
3. **Redes y ENS:** igualar la longitud de las opciones, añadir penalización configurable cuando se
   conozcan las bases y meter los temas 6–8 con ángulo español (CCN-CERT, MAGERIT, marco forense)
   en el simulacro.
4. **Security+:** cubrir la lista de acrónimos (TACACS+, PII/PHI, TOTP/HMAC, OWASP, STIX/TAXII, L2TP,
   WPS, PKCS…) y dar distractores propios a cada forma.
5. **GCTI:** huecos de FOR578 (MISP, Maltego, plan de colección, modelo de atribución, Rule of 2).
6. Erratas menores (sp3m4q3, `why.en` de las PBQ, lema de la pista opo).
