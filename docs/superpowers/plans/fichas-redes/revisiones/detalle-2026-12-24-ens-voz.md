# Cómo suena · ENS (ens, responsables, medidas, compensar, gobierno, firma)

Revisado el 2026-12-24 sobre los `narration.json` y `storyboard.json` del repo. Los textos van completos, con su emoción y sus
marcas, listos para pegar. Si cambian las marcas o la pantalla, se dice. Es una revisión de oído: los datos solo se han
contrastado donde el texto propuesto los toca.

## ALTA

### A1 · medidas-arcedo · s04-01 y s04-02 · «dimensión», «nivel» y «categoría» se usan sin explicarlos
- **Qué falla:** todo el vídeo cuelga de esas tres palabras. La voz dice «la categoría es media, pero no todo está en medio», y en
  s04-03, «por alguna dimensión». Nunca dice que la trazabilidad y la disponibilidad *son* dimensiones, ni de dónde sale la
  categoría. Sin eso no se siguen ni la escena, ni la pregunta 2, ni la 3.
- **Fuente:** `src/data/opo/op6-m2.ts:57` (los niveles son de cada dimensión, las categorías son del sistema) y `op6-m2.ts:77` (la
  categoría sale de la dimensión con el nivel más alto).
- **s04-01:** `<clear> {levels}Volvemos a las nóminas. La seguridad de un sistema se valora en cinco aspectos, las dimensiones, y cada una tiene su nivel. El más alto decide la categoría. Aquí es media.`
- **s04-02:** `<warm> {remind}Pero dos dimensiones están en bajo. Una es la trazabilidad, poder saber quién hizo qué. La otra, la disponibilidad, que el sistema esté cuando hace falta.`
- La pantalla no cambia.

### A2 · firma-arcedo · s02-02 y s04-06 · «certificado cualificado» no se explica, y de él dependen las preguntas 2 y 4
- **Qué falla:** la voz explica el prestador cualificado, pero no qué es un certificado cualificado. Luego dice «con certificado,
  acepta la avanzada y la cualificada, siempre que ese certificado sea cualificado», que de oído es un trabalenguas.
- **Fuente:** Reglamento (UE) 910/2014, art. 3.15, consultado hoy en el BOE: lo expide un prestador cualificado y cumple el anexo I.
  Para la regla de la ley, el `why` de la pregunta 2.
- **s02-02:** `<steady> {list}¿Y quién responde de ese prestador? Cada país de la Unión publica una lista de confianza. Los que salen ahí como cualificados están supervisados y pasan auditorías. Solo ellos pueden dar certificados cualificados.`
- **s04-06:** `<calm> {law39}Ahora bien, qué firma te admite una administración lo dice otra ley, la de procedimiento. {accepts}Si firmas con certificado, tiene que ser cualificado. Con uno así, te valen la avanzada y la cualificada.`
- La pantalla no cambia.

## MEDIA

### M1 · ens-arcedo · s06-03 y s06-04 · «esos mismos tres pisos», y nadie ha hablado de pisos
- **Qué falla:** la cocina se cuenta seguida (que nadie enferme, conservar la comida, una nevera). Los tres pisos solo están en el
  dibujo. De oído, «esos mismos» no se refiere a nada, y es la imagen que sostiene el capítulo y el cierre.
- **s06-03:** `<cheerful> Y para conseguirlo, una nevera y una hoja donde apuntar la temperatura. O sea, la idea, lo que hace falta y lo que pones en marcha.`
- **s06-04:** `<steady> {principles}El decreto está montado igual, en tres pisos. Arriba están los principios básicos, siete ideas que guían todo lo demás.`

### M2 · ens-arcedo · s06-09 · sobra en la escena más cargada (88 s)
- **Qué falla:** «si cuentas los artículos de los principios, te saldrán seis» resuelve una duda que no tiene quien lo oye por
  primera vez. No ayuda a la empresa ni vuelve a salir.
- **Arreglo:** quitar el segmento, y `door` del `goal` y de `requiredCues`. Puede quedar como nota pequeña en `principles`:
  «art. 10: dos principios en un artículo». Sale de la voz que el art. 10 reúne dos principios; se queda en esa nota. El vídeo queda en unos 495 s, dentro del perfil.

### M3 · ens-arcedo · s02-02 · no dice qué es el Esquema
- **Qué falla:** se cuenta quién lo establece y quién lo regula antes de decir qué es. «Sirve para» llega al final y suelto.
- **s02-02:** `<steady> {law}El Esquema son las reglas para proteger la información y los servicios. Lo establece una ley, y un real decreto de dos mil veintidós lo regula.`

### M4 · ens-arcedo · s04-02 · pide que lo demuestre y no dice con qué
- **Qué falla:** la voz dice qué papel no sirve y sigue con otra cosa. Quien prepara el pliego se queda sin saber qué pedir.
- **Fuente:** `src/data/opo/op6-m4.ts:27` (Declaración de Conformidad o Certificación, según la categoría).
- **s04-02:** `<thoughtful> {iso}A lo mejor te enseña un certificado de otra norma de seguridad. Es buena señal, pero no basta. Lo que lo demuestra es una declaración o una certificación de conformidad con el Esquema.`
- **Pantalla:** al caer el certificado ISO, el hueco del sello dice «declaración o certificación de conformidad, según la categoría».

### M5 · ens-arcedo · s08-04 · la pregunta 4 usa un análisis que no se ha presentado
- **Qué falla:** en s09-01 aparece «el análisis de protección de datos» como si ya se conociera. Antes solo se ha dicho que esa norma
  «hace sus preguntas». «Hay que hacer algo» tampoco dice quién lo manda.
- **Fuente:** `src/data/opo/op6-m3.ts:115` (art. 3: si el análisis de riesgos del RGPD pide más, prevalece).
- **s08-04:** `<engaging> {strict}La protección de datos tiene su propio análisis de riesgos. Imagina que pide tapar esos nombres en los informes que salen fuera, y el Esquema no lo pedía. Pues se tapan.`

### M6 · responsables-arcedo · s02-01 · nunca se dice de qué norma se habla
- **Qué falla:** la voz no nombra el Esquema en todo el vídeo, solo «la norma». Y las cuatro mesas salen sin avisar de que hay un
  reparto entre cuatro responsables: parece un paseo por la oficina.
- **s02-01:** `<clear> {outage}Todo empezó con una avería, y una mañana entera sin registro. Cuánto gastar para que no se repita depende de las horas que se puedan aguantar. El Esquema Nacional de Seguridad reparte estas decisiones entre cuatro responsables.`

### M7 · responsables-arcedo · s02-02, s02-04, s02-05 y s02-07 · «la Gerencia. Es el responsable»
- **Qué falla:** cuatro veces el mismo molde, y sin concordancia al oído («la Unidad de Seguridad. Es el responsable»).
- **s02-02:** `<steady> {systemdesk}Primera mesa, la jefatura de Informática, responsable del sistema. Pone en marcha la seguridad y supervisa el día a día.`
- **s02-04:** `<engaging> {securitydesk}Segunda mesa, la Unidad de Seguridad, responsable de la seguridad. Decide cómo se cumple lo que hace falta. Pero alguien tiene que decirle antes qué hace falta.`
- **s02-05:** `<warm> {infodesk}Tercera, la Gerencia, responsable de la información. Dice qué cuidado piden los datos. Que no los lea cualquiera, por ejemplo.`
- **s02-07:** `<confident> {servicedesk}Y cuarta mesa, la Secretaría General, responsable del servicio. Dice qué necesita el registro para atender bien. Aquí se queda la hoja. Esta firma es suya.`

### M8 · responsables-arcedo · s02-09 · un tema nuevo al final de la escena más larga (90 s)
- **Qué falla:** la hoja ya tiene dueño y el orden está resumido. Entonces entra «categorizar un sistema», sin explicar, con tres
  responsables otra vez. No se usa después, y `categoria-arcedo` ya promete contar «quién decide y firma».
- **Qué sale:** que información y servicio valoran y seguridad determina la categoría. Es materia de examen, así que conviene dejarlo
  como nota pequeña en `order`, «art. 41», sin voz.
- **Arreglo:** quitar el segmento, y `category` del `goal` y de `requiredCues`. El vídeo queda en unos 497 s, dentro del perfil.

### M9 · responsables-arcedo · s06-04 · «en qué marco tiene que moverse»
- **Qué falla:** no se entiende que habla de leyes, y la pregunta 3 pide justo eso. Así, o te sabes el artículo o no la sacas.
- **s06-04:** `<warm> {purpose}Antes de eso va lo básico. Para qué existe la organización, y qué leyes tiene que cumplir. Sin eso, no sabes qué estás protegiendo ni qué te pueden exigir.`

### M10 · medidas-arcedo · s02-06 · el código y los grupos salen de la nada
- **Qué falla:** «El código te dice dónde buscar», pero nadie ha dicho que las medidas lleven código ni que haya grupos, y la
  pregunta 1 va de grupos. El «O sea, que» final tampoco se deduce de lo anterior.
- **s02-06:** `<warm> {code}Cada medida lleva un código que te dice dónde está. Empieza por el bloque y acaba en un número. En medio, casi siempre, va el grupo, como el de control de acceso. Para encontrarla, piensa primero qué protege.`

### M11 · medidas-arcedo · s06-02, s06-04 y s06-05 · «refuerzo» y «esperan hasta el alto»
- **Qué falla:** «un más y un refuerzo» usa la palabra antes de explicarla, y vuelve en las preguntas 3 y 4. «Empieza con la
  disponibilidad en medio» y «esperan hasta el alto» no los diría nadie; hay que mirar la tabla para entenderlos.
- **s06-02:** `<steady> {plus}Si lleva también un más, hay un refuerzo, algo que se suma a lo de base. En las copias, el primer refuerzo es comprobar que se pueden recuperar.`
- **s06-04:** `<thoughtful> {na}Otras celdas dicen que no aplica, o sea, que no se exige. El análisis de impacto calcula qué daño haría una parada. Se pide con la disponibilidad en medio o en alto.`
- **s06-05:** `<engaging> {jump}El plan de continuidad, sus pruebas y los medios de repuesto solo se piden en alto.`

### M12 · medidas-arcedo · s07-01 · «Su responsable lo revalora»
- **Qué falla:** no se sabe responsable de qué, ni qué es «lo». Tampoco por qué sube el nivel, que es lo que hace creíble el caso.
- **s07-01:** `<intrigued> {q3}Supón que una avería retrasa el pago de las nóminas. El responsable del servicio ve que una parada hace más daño del que creía. Sube la disponibilidad de bajo a medio, y la categoría sigue siendo media. ¿Qué haces con la lista?`

### M13 · compensar-arcedo · s02-02 y s04-02 · la voz no nombra el Esquema en todo el vídeo
- **Qué falla:** se habla de «el anexo dos», «la tabla», «la norma» y «el real decreto» sin decir de qué. Quien entre por este vídeo
  no sabe qué está estudiando.
- **s02-02:** `<engaging> {scale}El Esquema Nacional de Seguridad lo mide con la madurez. Es una escala del cero al cinco, y se mira medida por medida.`
- **s04-02:** `<serious> {required}La tabla de medidas del Esquema exige protegerlo del código dañino, o sea, de los programas maliciosos. Dejar una nota que diga que es muy viejo no arregla nada.`

### M14 · compensar-arcedo · s04-05, s06-04 y s07-01 · tres términos del primer vídeo, sin una palabra de recuerdo
- **Qué falla:** «Declaración de Aplicabilidad», «refuerzos» y «la disponibilidad está en bajo» se dan por sabidos. La pregunta 3
  depende del último.
- **Fuente:** `src/data/opo/op6-m2.ts:48` (BAJO es «perjuicio limitado»). El Consorcio tiene D en BAJO en nóminas (canon, §7b).
- **s04-05:** `<steady> {write}Después lo justificas por escrito. Y en la lista firmada, la Declaración de Aplicabilidad, apuntas qué has puesto y a qué medida sustituye.`
- **s06-04:** `<steady> {who}La puede añadir el responsable de la seguridad, según los riesgos que vea. El anexo trae incluso refuerzos opcionales, exigencias de más que puedes sumar a una medida.`
- **s07-01:** `<curious> {q3}Volvemos a las copias de las nóminas. Una parada haría un daño limitado, y por eso la disponibilidad está en bajo. La tabla solo pide hacer copias. La Unidad de Seguridad quiere, además, probar que se recuperan. ¿Qué hace falta?`

### M15 · compensar-arcedo · s08-01 y s08-02 · el nombre antes que la idea, y pregunta el perfil
- **Qué falla:** «Es un perfil de cumplimiento específico, y pregunta si vale» suena a que pregunta el perfil.
- **s08-01:** `<clear> {profile}Con todo en marcha, alguien trae otra lista de medidas, ya hecha, y pregunta si vale para las nóminas. Se llama perfil de cumplimiento específico.`
- **s08-02:** `<steady> {forwhom}Un perfil se prepara para ciertas entidades o para un sector, y para una categoría concreta. Lo valida y lo publica el Centro Criptológico Nacional.`

### M16 · gobierno-arcedo · s04-02 · la respuesta no se entiende sin mirar
- **Qué falla:** «La de Informática» señala una frase que la voz no ha leído. El encargo pide dar la respuesta con el dato.
- **s04-02:** `<confident> {ok-1}La que dice que Informática borra el lápiz y lo anota. Cuenta qué se hace, en qué orden y quién lo hace. Las otras tres dicen qué está prohibido, de qué respondes y qué te puede pasar.`

### M17 · gobierno-arcedo · s11-04 y s11-05 · la ISO entra sin venir a cuento
- **Qué falla:** el caso acaba de resolverse y «Quizá te suene la ISO» abre otro tema a un minuto del final. Con un motivo dentro
  de la historia y menos palabras, se sigue.
- **s11-04:** `<calm> {iso}Con esto en marcha, alguien propone certificarse en la ISO veintisiete mil uno. Es un estándar internacional para gestionar la seguridad.`
- **s11-05:** `<firm> {both}Se puede hacer, y es voluntario. El Esquema, en cambio, es obligatorio para el sector público. El certificado de la ISO no te libra de cumplirlo.`
- El rótulo «supuesto de ejemplo» que ya lleva la escena cubre la propuesta.

### M18 · firma-arcedo · s04-05 · «solo por no serlo»
- **Qué falla:** ¿por no ser qué? El sujeto queda dos frases atrás, y en medio está la firma de puño y letra.
- **s04-05:** `<warm> {value}¿Y qué gana la cualificada? Que equivale a tu firma de puño y letra. {evidence}Las otras dos también tienen valor. No se pueden rechazar como prueba solo por no ser cualificadas.`

### M19 · firma-arcedo · s09-01 · pregunta de memoria
- **Qué falla:** nada de lo anterior deja razonar que el certificado tiene que seguir valiendo. O te sabes el artículo 9 o fallas.
  Con una frase sobre a quién perjudica, se puede pensar.
- **s09-01:** `<curious> {q4}La clave es cómoda, y alguien propone que en la sede del Consorcio sea la única forma de identificarse. Ya está comunicada y han pasado los dos meses. Rosa ya no podría entrar con su certificado. ¿Lo permite la ley?`

### M20 · gobierno-arcedo · s07-05 · «semiformal» y «formal», sin decir qué son
- **Qué falla:** en un segmento caben el método, qué es la categoría y dos grados que nadie entiende de oído. Llega en la escena más
  larga (65 s) del vídeo más largo (1.240 palabras). Para la pregunta 3 basta con saber que el rigor sube.
- **Fuente:** `src/data/opo/op6-m6.ts:142` (op.pl.1 en todas las categorías, con R1 en MEDIA y R2 en ALTA).
- **s07-05:** `<calm> {method}Cada organización hace el suyo, con un método reconocido internacionalmente. {levels}Y el rigor sube con la categoría del sistema, que depende del daño que haría un fallo. A más daño, más a fondo.`
- **Qué sale de la voz:** «semiformal» en MEDIA y «formal» en ALTA. Se quedan en los rótulos de `levels` y de `rule-c`, sin cambios.

## BAJA

### B1 · ens-arcedo · s02-06 · «hasta dónde llega», ¿quién?
- **s02-06:** `<calm> {inside}Falta saber a qué parte de la empresa le afecta. Porque el Consorcio no será su único cliente.`

### B2 · responsables-arcedo · s04-07, s09-02 y s10-03 · «papel» son dos cosas, y un sujeto que falta
- **Qué falla:** «papel» es documento en s06-05 y s10-04, y función en s04-07 y s10-03. En s09-02, «Ha contratado», ¿quién?
- **s04-07:** `<calm> {exception}¿Y donde no hay gente para separarlos? La norma admite una excepción, si faltan recursos y se justifica. Pero entonces hay que compensarlo con otras medidas.`
- **s09-02:** `<confident> {ok-4}No. El Consorcio solo ha contratado el mantenimiento de la plataforma. El registro sigue siendo un servicio suyo, y la Secretaría responde de él.`
- **s10-03:** `<steady> {rule-4}Lo que hace cada uno está en la política, aprobada como toca. Y la empresa de fuera pone su contacto.`

### B3 · medidas-arcedo · s04-04 y s10-03 · «La contratación va así», y un nombre nuevo en el cierre
- **s04-04:** `<steady> {bycat}Si pone categoría, lees la columna de la categoría. Así va la medida sobre contratos con empresas de fuera. Las nóminas las lleva una, y en categoría media esa medida se exige.`
- **s10-03:** `<steady> {sign}Cuando esté bien, la firma la Unidad de Seguridad. Esa lista firmada se llama Declaración de Aplicabilidad.`

### B4 · compensar-arcedo · s06-06 y s10-03 · «Te sonará otro nombre» y un cierre vago
- **Qué falla:** a quien empieza no le suena. En el cierre, «ya sabes qué le enseñarías» no dice qué, y nadie dice «el cuestionario te lo dirá».
- **s06-06:** `<calm> {classified}Y no confundas las adicionales con las complementarias. El real decreto solo usa ese segundo nombre para sistemas con información clasificada.`
- **s10-03:** `<engaging> {phrase}Un día alguien abrirá esa carpeta y preguntará si lo que pone sigue siendo verdad. {next}Enséñale el procedimiento escrito y quién aprobó cada cambio. {endcard}Para practicar, tienes el cuestionario de la lección.`

### B5 · gobierno-arcedo · s03-06, s09-05 y s11-01 · dos frases de más de 20 palabras y una coja
- **Qué falla:** 21 y 22 palabras, con el tope en 20. «Alguien va a preguntar» se entiende como que alguien hará preguntas.
- **s03-06:** `<confident> {chain}Política, normativa y procedimientos. Cada uno concreta el anterior. El Esquema Nacional de Seguridad pide los tres en cualquier sistema al que se aplique.`
- **s09-05:** `<steady> {ines}Esos datos sirven para algo más. Al menos una vez al año, la Unidad de Seguridad comunica cómo está la seguridad del Consorcio. Lo hace con una herramienta, INES.`
- **s11-01:** `<clear> {rest}Queda ese quince por ciento. De los dieciocho puestos, catorce están en la misma oficina. Así que alguien se acerca a preguntar por qué.`

### B6 · firma-arcedo · s05-01 (opción 3) y s07-01 · «sello de tiempo» antes de explicarse, y un código que no ha salido
- **Qué falla:** el sello de tiempo no se explica hasta s06-06. En s07-01, «con ese mismo código», y nadie ha dicho que el papel lo lleve.
- **Opción 3 de s05-01:** «Sí, pero solo si lleva también fecha y hora certificadas»
- **s07-01:** `<intrigued> {q3}Pasan unas semanas y se concede la ayuda. A un banco le llega una copia en papel, con su código, que dice siete mil doscientos euros. Escriben el código en la sede, y ahí pone mil doscientos. ¿Qué concluye el banco?`

### B7 · entradas y cierres repetidos
- **Qué falla:** cinco de los seis hacen la promesa con «Vamos a ver», igual que la mayoría de los demás de Arcedo (firma, con
  «Veamos»). Y responsables, medidas y firma cierran con el mismo molde, «en el cuestionario de la lección tienes más…».
  `federacion-arcedo` también. Con cambiar cuatro basta.
- **responsables s01-02:** `<confident> {title}Nadie quiere firmarla, y cada cual tiene su excusa. {promise}Habrá que averiguar a quién le toca, quién no puede mandar sobre quién y dónde debería estar escrito.`
- **gobierno s01-02:** `<confident> {title}Está escrita, pero nadie la cumple. {promise}¿Quién tiene que aprobarla? ¿Cómo llega hasta ese puesto? ¿Y cómo se sabe si funciona?`
- **medidas s10-04:** `<engaging> {next}¿Y si luego una medida no se puede poner? De eso va el segundo vídeo. {endcard}Antes, practica con las preguntas de la lección.`
- **firma s10-04:** `<engaging> {phrase}Una firma avanzada te dice quién responde del documento y si ha cambiado desde entonces. Lo que pone dentro lo tienes que leer tú. {next}Cuando quieras, {endcard}empieza el cuestionario de la lección.`

### B8 · responsables-arcedo · s08-02 · el contacto de seguridad suena a teléfono de averías
- **Qué falla:** se para la plataforma, no contestan en atención al cliente, y lo siguiente es el contacto de seguridad. El ejemplo es
  defendible, porque la disponibilidad también es seguridad. Pero una avería corriente iría antes al soporte que diga el contrato.
- **Fuente:** RD 311/2022, art. 13.5, consultado hoy en el BOE: canaliza los requisitos y las comunicaciones de seguridad y la gestión
  de incidentes del servicio. Lo del soporte es razonamiento de trabajo.
- **s08-02:** `<thoughtful> {night}Un domingo, la plataforma se para, y no sabes si es una avería o algo peor. ¿A quién llamas? Si solo tienes el teléfono de atención al cliente, te contesta una grabación. Y las cuatro horas ya están corriendo.`

## Al aplicarlos

- M2 y M8 quitan un segmento: hay que rehacer `wordBudget` y `targetSec` de esas escenas.
- Los demás cambian la duración en pocos segundos, sin medir. Conviene volver a pasar la estimación.
- No se ha generado ningún audio ni se ha tocado el repo.
