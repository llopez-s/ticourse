# Segunda lectura: red (24-12-2026)

Leídos enteros `narration.json` y `storyboard.json` de `mpls-sara`, `capa2-sara`, `remoto`, `confianza-cero` y `sdwan`.
Repo sin tocar. **ALTA 0 · MEDIA 0 · BAJA 3.** Nada que cambiar en voz, preguntas ni tarjetas.

## Lo que se pidió mirar

**1. `capa2-sara-arcedo`, pregunta 2: solo vale la primera opción.**
- «No: hay que seguir el plan común…»: artículo 14 del Real Decreto 4/2010 y NTI §III.3, leídos en boe.es. La NTI obliga a
  aplicar el plan a quien se conecte, y la disposición adicional primera, letra q, le da el fin de «evitar el uso de
  direcciones duplicadas».
- «Al ser privadas, no salen de cada organismo»: falsa, porque el enunciado dice que van a hablar entre sí.
- «El operador las distingue por la línea»: falsa aquí. Eso separa redes que no se hablan; estos dos sí tienen que hablarse.
- «Los dos tienen que pasar a direcciones públicas»: falsa, porque nada lo exige.
- «No se traducen direcciones» está en la voz y en el enunciado, y cierra la única salida que haría defendible un «sí».
- No repite otra pieza: el check de `op2-m5.ts` y `bank/op2.ts:108` tratan redes que no deben verse.

**2. `mpls-sara-arcedo`, s08: el nuevo orden es correcto.**
- Las marcas de la voz, el `goal` y `requiredCues` van en el mismo orden (comprobado con un script).
- «Esa etiqueta», en s08-05, señala la de dentro, que es la que se acaba de contar. Es lo que toca.
- El camión coincide con las etiquetas: la nota de fuera cambia en cada parada; la de dentro dice el trastero, que es la VRF.
- El recuadro `[304][72]` y `[511][72]` coincide con `op1-m5.ts:81`–`83`.

**3. `confianza-cero-arcedo`, s07: el rótulo «op.acc.6 R9» es correcto. No toca op.acc.5.**
- Glosario del Real Decreto 311/2022 (boe.es): «Usuarios de la organización: personal del organismo, propio o contratado,
  estable o circunstancial», que accede para hacer las funciones que la organización le encomienda. Los externos son los
  demás, «en particular, los ciudadanos administrados».
- La propia op.acc.6 empieza con la misma frase, y mp.per.2.4 habla de «personal contratado a través de un tercero».
- Incluir ahí a los técnicos de una empresa de mantenimiento es una lectura del texto: el Real Decreto no pone ese ejemplo.
  Es la lectura natural, porque administran el sistema por encargo.
- op.acc.5 no tiene ningún refuerzo de acceso remoto; acaba en R7.
- Retiro la duda que dejé en M7 de `red-datos.md`.

## BAJA

**B1 · ficha R39, «Para el registro §9».** Sigue la duda sobre op.acc.5, que ya está resuelta. Cambiar la frase «Si a la
empresa se la trata como usuaria externa…» por:
> Los técnicos de la empresa entran en op.acc.6: el glosario del Real Decreto 311/2022 cuenta como usuarios de la organización
> al personal «propio o contratado», y mp.per.2.4 prevé el contratado a través de un tercero. El rótulo de R9 en `s07-salto`
> vale. Es una lectura del texto, que no pone este ejemplo.

**B2 · `remoto-arcedo` · `goal` de s05-hotel.** Dice «una tabla de tres filas», pero enumera cuatro: IPsec, TLS, DTLS y
WireGuard. La pregunta 2 también ofrece cuatro VPN («la única de las cuatro»).
- Propuesto: «Una tabla de tres familias y cuatro filas que se completa: …», con el resto igual. El `goal` de s06 («las tres
  familias») queda bien.

**B3 · ficha R08, pregunta abierta 1.** Cita «la última de la tabla», y la voz ya no lo dice. Propuesto: «Ahora van solo en
pantalla («La tabla acaba con otra VPN», «una versión pensada para UDP»).»

## Comprobado sin hallazgos

- Marcas: voz, `goal` y `requiredCues` coinciden en las 56 escenas, también al quitar `radio` y `only` de `remoto-arcedo`.
- Límites de texto, emociones seguidas y signos prohibidos: `check.mjs` no da avisos.
- Datos cambiados en varios sitios: la línea del operador (s02-06, s10-01 y ficha de cierre), el 0 % de Internet en `sdwan-arcedo`
  (voz y `goal`), quién elige el camino (s06-03, s08-04 y s12-02) y el plazo de los registros. Coinciden.
- «Registro» en la voz de `confianza-cero-arcedo` queda solo para el electrónico.
- Pendiente de antes, sin cambio: los huecos L1, L2 y L3 de la lección siguen sin aplicar. De L1 y L2 dependen la pregunta 4 de
  `capa2-sara-arcedo` y la de `mpls-sara-arcedo`.
