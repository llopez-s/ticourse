# Segunda pasada de exactitud · `proxy-arcedo` (op3m5) y `ldap-arcedo` (op5m1) · 2026-12-02

Solo lectura, salvo este informe. Leídos enteros los dos `narration.json` y los dos `storyboard.json`, contra
`src/data/opo/op3-m5.ts` (`op3`), `op5-m1.ts` (`op5`), los dosieres de op3 y op5, `bank/op3.ts`, `bank/op5.ts`, `labs-op3.ts`,
`labs-op5.ts` y las RFC 4511, 4513 y 4514 (rfc-editor.org). Supuestos: EAPOL no sale en ninguno; para ldap, la búsqueda de la primera pasada.
No he relanzado `build-timeline`; cues y longitudes, con un script.

| Vídeo | BLOQUEA | MEDIA | BAJA |
|---|---|---|---|
| proxy-arcedo | 0 | 0 | 3 |
| ldap-arcedo | 0 | 0 | 2 |

## 1. Las MEDIA de exactitud, una a una

| Id | ¿Resuelta? | Comprobación |
|---|---|---|
| PX1, pregunta 1 de proxy | Sí | Las cuatro opciones son las cuatro combinaciones y solo una es cierta (`op3:203`, `:209-211`, `:259`). `answer` 2 y `trap` 0 coinciden con `ok-1`, `trap-1` y el `goal`. Ya no comparte clave ni trampa con `ob-op3-033` |
| PX2, *absolute-form* solo con HTTP | Sí | Tarjeta de s06-04 y rótulos `absolute` y `rule-2b`, ciertos (`op3:68`). La frase de s12-02 se puede afinar (P1) |
| PX3, PAC con dos proxies | Sí | Voz, escenario y trampa hablan de lo que manda la lista. Queda un «nunca» demasiado amplio (P2) |
| E1, nulo en la lista del DN | Sí | RFC 4514 §2.4. Al juntarlo con la forma «barra y signo» sale un matiz (L1) |
| E2, «una aplicación» | Sí | s04-01, y el rótulo «otra organización» en toda la escena |

Los BAJA aplicados están bien: PX4, PX5 y el rótulo `ping`; E3 y E5 a E9. No aplicar el texto de E4 es correcto: la RFC 4513 §4
dice que, al recibir un Bind, la sesión pasa a anónima, y ahí se queda si falla. La tarjeta nueva, «Un bind no se suma al
anterior, lo sustituye», es cierta (`op5:139`; RFC 4511 §4.2.1).

## 2. Hallazgos

### P1 · BAJA · proxy s12-02 · la credencial parece depender de que no vaya cifrado

- **Dice:** «{rule-2b}Y al proxy, si no va cifrado, la dirección entera, y la credencial que pida él.»
- **Problema:** de oído, la condición se pega a las dos cosas. El 407 no depende de que la web vaya cifrada (`op3:68` lo da sin
  esa condición).
- **Texto propuesto (solo la segunda frase del segmento; la de `{rule-2}` se queda):** «{rule-2b}Al proxy, si la web no va cifrada, le das la dirección entera. Y si te pide credencial, la suya.»

### P2 · BAJA · proxy s09-p4 · «nunca a nadie sin proxy» incluye lo interno

- **Dice:** `scenario`, «…y que la lista no mande nunca a nadie sin proxy»; s09-01, «Y la lista no manda a nadie sin proxy».
- **Problema:** s08-02 acaba de decir «Lo interno, directo». La `q` acota a «los destinos de Internet», así que la respuesta sigue
  siendo única, pero el requisito está dicho de más.
- **Texto propuesto, `scenario`:** «Otra red tiene dos proxies, p1 y p2. Quiere usar p2 solo si falla p1, y que la lista no mande
  nunca a nadie a Internet sin proxy.» (129 caracteres)
- **Texto propuesto, s09-01:** «<curious> {q4}Ahora escribes tú la lista, la de una red con dos proxies. Si cae el primero, se usa el segundo. Y
  a Internet, la lista no manda a nadie sin proxy. ¿Qué pones?»
- **Fuente:** `op3:120`, `:126-140`.

### P3 · BAJA · ficha R15 · referencias que se han quedado viejas

- `R15-op3m5.md:96`, «la pegaba al check `:71-84` y a la pregunta 3»: esa pregunta 3 era la de WPAD. Texto: «…y a la pregunta 5
  (entonces la 3)».
- Entrada de «Las cinco preguntas», «la 3 y la 4 se añadieron el 2026-12-02. Las otras tres: ninguna repite…». Texto: «la 3 y la 4 se
  añadieron el 2026-12-02, y la 1 se sustituyó ese día. Ninguna repite…».
- «el mostrador de una tienda (s04) la papelería (s06)»: falta la coma tras «(s04)».

### L1 · BAJA · ldap, `goal` de s04, cue `lists` · el nulo no admite «barra y signo»

- **Dice:** la lista del DN, que ya incluye «carácter nulo», con «\ delante del signo» y, en pequeño, «también vale \ y el código».
- **Problema:** la barra delante solo vale para una lista cerrada de signos en la que no está el nulo; el nulo se escribe únicamente
  `\00` (RFC 4514 §2.4; dosier de op5, `:179`). «También vale» no lo dice. Lo trajo el arreglo E1.
- **Texto propuesto:** «también vale \ y el código; el nulo, solo así (\00)». En el JSON, con las barras dobladas. La voz y la tarjeta
  no cambian.

### L2 · BAJA · ficha R28:262 · q2 cita el segmento de antes

- **Dice:** «s04-05 y s04-07 (la coma parte el nombre; barra delante)». La barra delante está ahora en s04-06.
- **Texto propuesto:** «s04-05 y s04-06 (la coma parte el nombre; barra delante)».

## 3. Preguntas: una sola respuesta y sin copias

| Pregunta | ¿Una respuesta? | Lo más cercano | Veredicto |
|---|---|---|---|
| proxy 1 (sustituida) | Sí | check `op3:241`, `ob-op3-033`, `ob-op3-034`, `labs-op5.ts:239`; en Security+, `sp3-part3.ts:257` | Nueva. Esos ítems piden el papel del conmutador, qué pasa con el DHCPDISCOVER, la afirmación falsa o el nombre del protocolo; ninguno, qué va por cada tramo |
| proxy 3 (retocada) | Sí; «sin cifrar» deja fuera el túnel | q3, `ob-op3-029`, `labs-op3.ts:232` | Nueva |
| proxy 4 (retocada) | Sí; el orden descarta la cuarta, y DIRECT, la segunda y la tercera | q5, `ob-op3-030`, `labs-op3.ts:237` | Nueva |
| ldap 2 y 5 (el enunciado no cambia; en la 5, voz y tarjeta) | Sí | q4, q2; check `op5:157`, q6, `ob-op5-001` | Nuevas |

s06-02 de `ldap` (la versión en el bind) enseña lo que pregunta q3 sin reproducirla: ni versión 2 ni código. Es cierta (`op5:172`;
dosier de op5, RFC 4511 §4.2).

## 4. Costuras

- En las 24 escenas, los `requiredCues` coinciden uno a uno y en el mismo orden con los cues de la voz, y todos salen en su `goal`.
  Los `revealAt`, `trapAt`, `exam.at` y `sfx` existen. Ningún cue repetido. Los objetivos suman 496 y 545 s.
- 55 segmentos en cada vídeo, con 5 preguntas y 7 tarjetas (proxy) o 6 (ldap). Panel y tarjetas, dentro de los límites
  (tarjeta más larga, 58; escenario más largo, 157).
- Sin ordinales huérfanos. «Tres paradas» vale para los cuatro capítulos de proxy; «dos pasos» y «se presenta dos veces», para s08
  de ldap.
- s04-06 y s04-07 de ldap, reordenados, casan con `lists` y `forms`, y la pregunta 2 sigue saliendo de ahí. El corrimiento de s06 no
  deja cues colgados.

## 5. Prueba del quiz (solo con el vídeo)

| proxy | ¿Se razona? | Con qué |
|---|---|---|
| op3m5q1 | sí | s04-02, s04-05, s04-07 y tarjeta de s05 |
| op3m5q2 | sí | s06-03, s06-04 y su tarjeta |
| op3m5q3 | sí | s06-05 a s06-07 |
| op3m5q4 | **no** | Nada dice que el proxy no tenga puerto oficial (fuera del encargo) |
| op3m5q5 | sí | s08-04 y s08-05. El enunciado atribuye al Consorcio un PAC que no es el suyo: errata de la lección, ya en la ficha |
| op3m5q6 | sí | s10-03 y el rótulo `ping`, que ahora trae el puerto 80 y `/wpad.dat`; tiene que leerse |
| op3m5q7 | sí | s02-06 |
| op3m5q8 | sí | s02-08 y los tres renglones de `attrs`; tienen que leerse |

| ldap | ¿Se razona? | Con qué |
|---|---|---|
| op5m1q1 | **no** | Clases auxiliares, fuera del encargo |
| op5m1q2 | sí | s02-03, s04-05 y s04-06 |
| op5m1q3 | sí | s06-02: «no hay regateo» descarta la negociación, y «error de protocolo» es la clave |
| op5m1q4 | sí | s04-02, s04-07 y la tarjeta de s05 |
| op5m1q5 | sí | s08-04, s08-05, s10-01 y s10-02 |
| op5m1q6 | sí | s10-03 a s10-06 y s11-03 |
| op5m1q7 | sí | s06-05, s07-03 y su tarjeta |
| op5m1q8 | sí | s02-07 y el rótulo `dse` |

Resultado: proxy, 7 sí y 1 no; ldap, 7 sí y 1 no. Ningún parcial.
