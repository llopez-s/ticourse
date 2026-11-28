# Brief para aplicar las revisiones (escritor del guion)

Los informes de tu bloque están en `docs/superpowers/plans/fichas-redes/revisiones/` (`<bloque>-exactitud-*.md` y
`<bloque>-naturalidad.md`). Aplica a TU vídeo, solo en tus ficheros (`video/<slug>/*` y tu ficha):

1. **Todo BLOQUEA y MEDIA** de los dos informes. Si discrepas de uno con fuente (`path:línea`), no lo apliques y
   explícalo en la ficha.
2. **Los BAJA** que mejoren sin alargar.
3. **Repeticiones entre vídeos**: si el informe de naturalidad dice que tu entrada, trampa o cierre se repite con otro
   vídeo, cámbialo tú (no esperes al otro). Para las trampas, sigue el modelo «di qué es de verdad la opción falsa»
   en vez de «suena / parece / tienta / despista».
4. **Decisiones de criterio ya tomadas por el coordinador:** fabricantes y organismos (Cisco, Microsoft, NIST,
   HAProxy…) solo en pantalla, no en la voz. Siglas sin pronunciación conocida: o solo en pantalla o pregunta
   abierta; no inventes léxico. «Edge» se queda como está hasta que Lidia responda.
5. Si cambias una pregunta, vuelve a comprobar que no repite checks, `quiz`, supuestos ni preguntas de otros vídeos
   del bloque, y que tiene una sola respuesta defendible.
6. Vuelve a ejecutar `build-timeline --estimate` y `canon-check`; la estimación debe seguir en la ventana (cápsula
   ≤ ~340 s). Borra luego `video/<slug>/src/`, `out/`, `public/` y `public/videos/<slug>-*`.
7. Añade a la ficha un apartado **«Revisiones aplicadas (2026-11-28)»** con lo aplicado (id del hallazgo → qué
   cambió) y **«No aplicado, y por qué»**. Si el hallazgo afecta a §8/§9 del registro, actualiza esos apartados de
   la ficha.
8. Sin commit. Informe final breve: estimación nueva, qué preguntas cambiaron, qué no aplicaste.
