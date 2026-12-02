# Brief para ampliar siete guiones de Redes (2026-12-02)

Una revisión comparó cada quiz con su vídeo: en estos siete guiones, sin grabar ni congelar, faltan temas enteros que
la lección explica y el quiz pregunta. Como están al tope de la cápsula (~330 s), **pasan de `caso-yt` a
`caso-principal-yt`** (420–600 s, 4–5 preguntas, 5–8 tarjetas `exam`, máx. 5 capítulos).

Copia de trabajo: `C:/Users/lidie/AppData/Local/Temp/claude/0c51414631e0e4dd/c9011dbb-c2b6-4963-b324-cee524a624f8/scratchpad/wt`
(rama `video-opo-guiones-ampliados`). Donde otros briefs digan otra ruta, usa esta.

## Reglas

1. Valen todas las de `BRIEF-escritores-bloques-2-6.md` (hechos solo de la lección y el dosier, voz hablada, preguntas
   nuevas que no copian checks, quiz, supuestos ni el banco `src/data/opo/bank/`, fabricantes solo en pantalla…). Léelo
   antes, con su ficha modelo, tu ficha actual y los informes de revisión de tu bloque: no deshagas lo corregido.
2. **Conserva lo que hay.** El guion actual está revisado: mantén sus escenas, frases y preguntas, salvo lo necesario
   para encajar lo nuevo (gancho/promesa, transiciones, cierre, numeración de escenas y capítulos).
3. **Añade escenas**, 1 o 2 temas nuevos (los de tu fila), cada uno contado como el resto: la idea, una imagen cotidiana
   que no use ya otro vídeo `*-arcedo`, el nombre, y 1 pregunta nueva por tema (total 4 o 5). Objetivo de estimación:
   450–540 s; no rellenes para llegar ni recites listas.
4. **La prueba:** quien solo vea el vídeo debe poder razonar las preguntas del quiz de «Temas», sin que la voz, las
   tarjetas o las preguntas reproduzcan un ítem del quiz (ni su caso ni su redacción). Enseña la idea y la distinción
   que decide; para los datos (puertos, niveles), dilos una vez en la voz o en una tarjeta, dentro de una frase con sentido.
   Los «de paso» son una frase cada uno, y solo si entran con naturalidad; si no, fuera, y dilo en la ficha.
5. Ficha: actualiza cabecera (perfil, duración, preguntas, tarjetas) y las tablas, y añade un apartado «Ampliación
   (2026-12-02)» con lo añadido, fuente `path:línea` de cada afirmación nueva, de qué ítem se distingue cada pregunta
   nueva, qué preguntas del quiz quedan cubiertas, y «Para el registro §8/§9» con lo nuevo. No edites `canon/arcedo.md`.
   No cambies el nombre de los ficheros ni añadas `frozen`.
6. Pronunciaciones nuevas: no inventes; si no existe en ningún `video/*/lexicon.json`, pregunta abierta en la ficha.
7. Valida con `build-timeline --estimate` y `canon-check`; corrige errores y borra lo generado (`video/<slug>/src`,
   `out`, `public`, `public/videos/<slug>-*`). Sin commit. Solo tocas tus ficheros.

## Temas

| Slug | Lección | Temas nuevos (preguntas del quiz) | De paso |
|---|---|---|---|
| `gestion-arcedo` | op3m6 | SNMP: avisos del agente, con y sin acuse (q4), y cómo se protege: comunidades en claro y versión 3 con sus niveles (q2, q3) | puertos 161/162 (q1), facilidad en syslog y la cuenta (q5), 6514 (q6), transporte de IPFIX (q7) |
| `ldap-arcedo` | op5m1 | Escapar lo que se teclea en un DN y en un filtro (q2, q4) · qué identidad tiene la sesión: anónimo, no autenticado y un segundo Bind (q5, q6) | DSE raíz (q8) |
| `remoto-arcedo` | op2m3 | La VPN de cliente: hasta dónde llega el cifrado (q1) y con qué se construye, IKEv2 con EAP, TLS/DTLS y WireGuard (q2, q3, q4) | ZTNA como nombre y su relación con la guía (q7), doble factor en el ENS (q6) |
| `proxy-arcedo` | op3m5 | Cómo habla el navegador con el proxy: URL completa, autenticarse ante él con 407, y lista de alternativas del PAC (q2, q3, q5) | puertos de RADIUS (q7), atributos de la VLAN (q8) |
| `dns-ad-arcedo` | op3m2 | Actualización dinámica y mensajes firmados con clave compartida (q5, q6) · la cadena de confianza y el registro DS (q7) | resolutor abierto y amplificación (q8), puerto de DoT (q2) |
| `medidas-arcedo` | op6m3 | Leer una fila completa de la tabla, con refuerzos, corchetes y signo más (q4, q7, q8) · niveles de madurez y cuál se pide por categoría (q3) | |
| `campus-arcedo` | op2m1 | El CPD en hoja-espina: cómo se conecta, sobresuscripción y qué protocolo se usa (q5, q6) · separar de verdad: VLAN frente a VRF, y la medida de separación de flujos del ENS (q7, q8) | |

## Informe final (breve)

Estimación, nº de preguntas y tarjetas, qué preguntas del quiz quedan cubiertas, qué dejaste fuera y por qué,
preguntas abiertas para Lidia.
