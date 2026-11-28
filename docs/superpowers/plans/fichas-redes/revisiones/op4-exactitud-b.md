# Revisión de exactitud · op4 (b): capa7-arcedo, salud-arcedo, tls-arcedo

Revisor de exactitud, 2026-11-28. Solo lectura; no se ejecutó `build-timeline`. Fuentes contrastadas:
`src/data/opo/op4-m3.ts`, `op4-m4.ts`, `op4-m5.ts` (`L3`, `L4`, `L5` abajo), `src/data/opo/op4-cards.ts`,
`src/data/opo/supuestos/op4s1.ts` y `op4s2.ts`, `src/data/opo/labs-op4.ts`, el dosier
`docs/superpowers/sources/2026-11-27-op4-fuentes.md` (`dos`) y el registro `docs/superpowers/canon/arcedo.md` §7d (`reg`).

**Cálculos rehechos con un script** (`node`, simulación con comprobaciones cada `inter` y caída o recuperación en
cualquier instante del intervalo; 600 000 valores para el *hash*):

```
sede (2 s, 3, 2):   salida entre 4,00 y 6,00 s · vuelta entre 2,00 y 4,00 s
ALB (30 s, 2, 5):   salida entre 30 y 60 s     · vuelta entre 120 y 150 s
otra red (2 s, 1, 1): salida y vuelta entre 0 y 2 s
hash por módulo 2 -> 3 servidores: cambian 66,67 % (33,33 % al nuevo, 33,33 % entre los dos de siempre)
```

Coinciden con la lección (`L4:103-127`), con la ficha R19 y con la ficha R18. El 66,67 % cuadra además con la tarjeta
`fco411` (RFC 2991, Modulo-N mueve (N−1)/N, `op4-cards.ts:18`). Ningún número del vídeo está mal; dos frases pierden
el «como máximo» (salud, hallazgo 2).

Ningún hallazgo **BLOQUEA**: en los tres vídeos la opción marcada es la única correcta y ninguna otra es defendible.

---

## capa7-arcedo (op4m3, R18)

Lo que se pidió mirar en especial: protocolo PROXY y X-Forwarded-For frente a Forwarded. El protocolo PROXY está bien
contado (especificación de HAProxy Technologies, no RFC; al principio de cada conexión; acuerdo de los dos extremos;
sin autodetección, §5; solo de fuentes conocidas: `L3:127`, `L3:148`, `dos` §10). Los fallos están en cómo la voz
reparte la confianza y el grado entre las dos cabeceras.

1. **MEDIA · s04-03 · la desconfianza solo recae en X-Forwarded-For.** Dice: «Ojo, que **esa cabecera** la puede
   escribir cualquiera, también el propio cliente». Justo antes, s04-02 acaba en «y hay otra más extendida que no lo
   es», así que «esa cabecera» se refiere a X-Forwarded-For y da a entender que Forwarded, la estándar, sí es fiable.
   Es falso: la RFC 7239 §8.1 lo dice de `Forwarded` y la lección lo resume como «Ninguna de las dos es fiable por sí
   sola» (`L3:107`; `dos` §2, fila 7239 §8.1). La tarjeta («Solo vale la dirección que añade tu propio balanceador») sí
   está bien. Arreglo, mismas palabras:
   > «Ojo, que **estas cabeceras** las puede escribir cualquiera, también el propio cliente. {trust}El servidor solo
   > cree lo que añade su balanceador.»

2. **BAJA · s04-02 · «más extendida».** «Hay otra más extendida que no lo es» compara con Forwarded. Ninguna fuente lo
   compara: la RFC 7239 §8.3 dice «widely used» (`L3:98`, `dos` §2), la lección y la tarjeta dicen «muy extendida»
   (`op4-cards.ts:23`) y el propio `goal` de s04 rotula «muy extendida». Además, sin comas se puede oír «otra más»
   (una adicional). Arreglo:
   > «La cabecera estándar es Forwarded, {xff}y hay otra, muy usada, que no lo es.»

3. **BAJA · goal de s04 (`xff`, `fake`, `trust`) · el ADC no tiene fijada una sola cabecera.** El rótulo pone a la
   vez la línea `Forwarded` que añade el ADC y, «al lado», `X-Forwarded-For: 192.0.2.43`, y después resalta la última
   dirección de X-Forwarded-For como «la del ADC». Visto así, el ADC del Consorcio mete las dos. El registro solo dice
   «`Forwarded` o `X-Forwarded-For`» (`reg` §7d, nota tras la tabla de grupos; `L3:235`) y el ejemplo de la lección
   pone solo `Forwarded` (`L3:69`). Arreglo en el `goal`: rotular la segunda línea como alternativa, «o, en su lugar,
   X-Forwarded-For: 192.0.2.43 · no estándar (RFC 7239 §1), muy extendida», y en `trust` decir «la última, la que
   añadió el ADC» (no «la del ADC», que se puede leer como la dirección del propio ADC).

4. **BAJA · s03-p1 (pregunta 1) · en HTTP/2 el nombre de cada petición suele ir en `:authority`.** El `trapWhy`
   («el nombre de cada una va en Host») y la línea de `rule-a` («Host: en cada petición HTTP») se aplican a un caso que
   el enunciado sitúa en HTTP/2, donde el navegador manda el pseudo-campo `:authority` en lugar de `Host`
   (RFC 9110 §7.2; `L3:46`; `dos` §1, fila 9110 §7.2). La respuesta no cambia. Arreglo solo en pantalla, en `rule-a`:
   «Host (en HTTP/2, :authority): en cada petición». La voz y la tarjeta pueden quedarse como están.

5. **BAJA · s05-p2 (pregunta 2) · respuesta muy pegada a la frase de la lección.** La correcta («toma esa cabecera por
   basura al principio de la conexión») copia `L3:148` casi palabra por palabra. No repite ningún `check` ni el `quiz`
   (el check `L3:151-163` pregunta otra cosa) y la pregunta se sostiene. Lo dejo anotado por si se quiere reformular
   la opción con palabras propias, por ejemplo «El servidor recibe delante de los datos algo que no espera y no lo
   entiende». No es obligatorio.

6. **BAJA · s07-p3 (pregunta 3) · la idea ya está en una tarjeta.** «El hash de origen solo es estable mientras no
   cambie el número de servidores» es la «Trampa» de la tarjeta `fco409` (`op4-cards.ts:16`) y de la entrada del
   glosario `op4-cards.ts:72`. El brief solo prohíbe repetir `check`, `quiz` y supuestos, así que la pregunta vale. La
   cuenta (66,67 %) sostiene el «muchos» de la correcta, y «hash simple» en el enunciado deja fuera la variante
   consistente. Sin cambios.

**Bien, no tocar (capa7):** la pregunta 1 y su fuente (`L3:55`; `dos` §1, 9113 §9.1.1, que avisa justo de que un
intermediario que elige servidor por SNI puede mandar peticiones al origen equivocado); el retrato de la capa 7 y de
la terminación de TLS (`L3:22`, `:36`, `:40`); «el servidor ve la dirección del balanceador» (`L3:92`); toda la
explicación del protocolo PROXY (s04-04 a s04-06) y su rótulo (v1 texto, v2 binario, HAProxy Technologies, NGINX y NLB
de AWS, la línea literal de la especificación); la nota «el Consorcio no lo necesita» (`L3:148`); la persistencia
(s06): sesión en memoria, NAPT con RFC 3022 §2.2, `SEDE_SRV` de sesión con `Secure` y `HttpOnly` (`reg` §7d), «la
cookie solo dice a qué servidor ir» (`L3:206`), sesión compartida sin norma y con alta disponibilidad (`L3:214`), «la
sede del Consorcio hoy no la tiene»; las tres tarjetas; el cierre.

---

## salud-arcedo (op4m4, R19)

7. **MEDIA · s04-04 · «Son los valores por defecto de un fabricante».** Dicho justo después de los valores de la sede,
   se entiende que son los valores por defecto del fabricante del ADC. No: el Consorcio los **copió** de los de HAProxy
   3.4, y el ADC del Consorcio **no es** HAProxy (`L4:220`; `reg` §7d, fila `sede`; `op4s2.ts:256`). El rótulo `vendor`
   lo dice bien; la voz no. Arreglo, misma longitud:
   > «{vendor}Los copiaron de los valores por defecto de un fabricante. {norm}Ninguna norma los fija.»

8. **BAJA · s04-06 y goal de s04 · la vuelta es un máximo.** «Para volver, dos aciertos, o sea, cuatro segundos» y el
   rótulo «vuelta: 2 × 2 s = 4 s». La cuenta da entre 2 y 4 s según cuándo se recupere el servidor; la lección dice
   «4 s como máximo, contando solo intervalos» (`L4:120`) y su check pregunta «como máximo» (`L4:135`). La salida sí
   va bien rotulada como peor caso (s04-05). Arreglo:
   > «{four}Para volver, dos aciertos, o sea, como mucho cuatro segundos.»

   y en el `goal`: «vuelta: 2 × 2 s = 4 s como máximo».

9. **BAJA · ficha R19 frente al `goal` de s04.** La ficha (línea «Cálculos») dice que «el “4 s si cae justo antes” y
   los 60/150 s del ALB van en pantalla», pero el `goal` de s04 no los tiene: solo muestra «AWS ALB: 30 s, 2, 5» y la
   línea del peor caso. O se añaden al `goal` («si cae justo antes de una comprobación: 4 s» y «ALB: sale en 60 s,
   vuelve en 150 s»), o se corrige la ficha. Lo más barato es corregir la ficha; si se añaden, ojo con cargar una
   escena que ya va llena.

10. **MEDIA · s07-p3 (pregunta 3) · parafrasea la decisión f6t1 de `op4s1`.** f6t1 (`op4s1.ts:628-640`) pregunta qué
    le pasa a una ciudadana con *cookie* hacia un nodo que se está retirando (en `drain`), con la correcta «sigue en ese
    nodo» y los distractores «va al otro con la misma sesión» y «recibe un 503». La pregunta 3 cambia `drain` por peso
    0 pero conserva la estructura y dos distractores casi iguales («Pasan al otro servidor, que recibe también su
    sesión» y «Reciben un error hasta que el peso vuelve a 1»). La ficha lo reconoce («comparte el principio»). La
    marcada es correcta (`L4:150`, tabla `L4:159`; `dos` §9.1, `weight` 0). Arreglo: cambiar los dos distractores por
    otros que pongan a prueba lo propio del peso 0, que es que **no** equivale a `maint` (tabla `L4:158-159`):
    - opción 2 (índice 2): «Siguen en ese servidor, pero el balanceador deja de comprobarlo»
      (falso: con peso 0 se sigue comprobando si tiene `check`, `L4:159`);
    - opción 3 (índice 3): «Pasan al otro servidor, como cuando se pone en mantenimiento»
      (falso: eso es `maint`, `L4:158`).

    La correcta, la trampa, `why`, `trapWhy` y la voz siguen valiendo; la voz de s07-01 no lee las opciones.

11. **BAJA · s06-05 · «Cuando se vacía».** Con una *cookie* de sesión, el drenaje puede no vaciarse nunca: los
    usuarios que siguen trabajando mantienen su sesión, y hay que decidir cuándo pasar a mantenimiento (`L4:166`;
    `op4s1.ts:653`, explicación de f6t2). El callout de la sede dice «cuando sus usuarios han terminado» (`L4:220`).
    Arreglo, misma longitud:
    > «{maint}Cuando sus usuarios terminan, lo pasas a mantenimiento. Ahí no le llega nada, ni gente ni
    > comprobaciones, y ya puedes trabajar en él.»

12. **BAJA · s03-p1 (pregunta 1) · caso espejo de un check.** Es el espejo del check `L4:223-236`, cuya explicación
    dice que «la primera opción sería cierta con el criterio por defecto de option httpchk, que acepta 2xx y 3xx», y la
    lección lo cuenta en `L4:195`. La ficha lo declara y no copia el enunciado; la marcada es la única correcta
    (el enunciado fija el criterio y «también esa» cierra la puerta a otra URL). Se puede quedar.

13. **BAJA · s04-02 · «Una vez sin respuesta no la cierra».** Literalmente dice que una llamada no cierra la tienda;
    lo que se quiere decir es que una sola llamada sin respuesta no basta para darla por cerrada. Arreglo:
    > «{call}Como cuando llamas a la tienda. Una vez sin respuesta no la das por cerrada. Tres seguidas, ya sí.»

**Bien, no tocar (salud):** los tres niveles y lo que ve cada uno (`L4:60`, tabla `L4:63-70`), con el L3 rotulado
como concepto sin fabricante; «un servidor puede aceptar la conexión y dar error a todo» (`L4:67`, `L4:195`); la sede
con `GET /salud` por TLS y 200 exacto (`L4:220`, `reg` §7d); el peor caso de salida, 6 s con fallos a los 2, 4 y 6 s
(`L4:109-114`), y el aviso del *timeout* en pantalla; los mandos y el rótulo «sin norma» con HAProxy 3.4 y ALB
(`L4:25`, tabla `L4:95-98`); el *flapping* y los umbrales como freno (`L4:130`); la pregunta 2 entera (la trampa
«comprobar cada segundo» está respaldada por `L4:130`); `drain` frente a `maint` con el rótulo de fabricante y la nota
de AWS (`L4:150`, tabla `L4:156-161`); la secuencia de la sede (`L4:220`); no usar el límite de 30 minutos del
registro; las cuatro tarjetas.

---

## tls-arcedo (op4m5, R20)

14. **MEDIA · s02-03 frente a s03 y s06 · «terminar el TLS» cambia de sentido.** s02-03 presenta solo el primer modo
    como «Eso es terminar el TLS, o descargarlo», y s02-04 no dice que el recifrado también termina el TLS. Después, la
    correcta de la pregunta 1 es «que el balanceador termine el TLS, con descarga **o con recifrado**», la tarjeta dice
    «Para leer la petición, el balanceador termina el TLS» y s06-02 dice que el certificado lo pide «quien termina el
    TLS», también con recifrado (s06-03). La lección usa las dos lecturas, pero deja claro que en el recifrado el TLS
    del cliente **termina en el balanceador** (tabla `L5:28-31`, columna «Dónde termina el TLS del cliente»; `L5:36`,
    `L5:255`). Quien solo oiga el vídeo puede creer que el recifrado no termina el TLS y dudar en la pregunta 1.
    Arreglo en s02-04 (añade dos palabras):
    > «{reseal}La segunda, entenderlo **también** y repetirlo dentro con otra clave, que comparte con el servidor.
    > {name2}Eso es recifrar: termina el TLS y abre otro. Hay cifrado en los dos tramos, pero el intérprete lo ha oído
    > todo.»

    Si no cabe, basta con cambiar s02-03 a «Eso es la descarga: termina el TLS y no vuelve a cifrar».

15. **BAJA · s06-03 · «la segunda clave es del balanceador».** Lo que la lección dice es que la sesión TLS interna
    **la abre el balanceador**, y por eso el certificado del cliente no viaja en ella (`L5:140`, check `L5:153`).
    «Clave» funciona dentro de la imagen (s02-01 define la clave como el TLS), pero fuera de ella suena a la clave
    privada. Arreglo, misma longitud:
    > «Ni siquiera con recifrado, porque la segunda conexión cifrada la abre el balanceador, no el visitante.»

16. **BAJA · s05-03 · «para elegir servidores».** El `Host` elige el **grupo** (`L5:103`, código `L5:93-94`), y la
    misma frase lo dice así en la regla. Arreglo: «El balanceador la mira después, para elegir el grupo.»

17. **BAJA · goal de s04 · ECH protege también la lista ALPN.** La esquina dice «con ECH (RFC 9849), el nombre real va
    cifrado». La lección y el dosier dicen que ECH protege el SNI **y la lista ALPN** (`L5:113`; `dos` §4, 9849 §1), y
    el vídeo acaba de decir que ALPN «también va en claro». Arreglo en pantalla: «con ECH (RFC 9849), el nombre real y
    la lista ALPN van cifrados».

18. **BAJA · s07-p3 (pregunta 3) · cita más débil de lo que podría ser.** La regla «el proxy quita la Client-Cert que
    traiga el cliente» va rotulada «por la misma lógica que la RFC 7239 §8.1», igual que la lección (`L5:146`). Hasta
    donde recuerdo, la propia RFC 9440 (§2.4) ya obliga al proxy a quitar o sobrescribir las `Client-Cert` y
    `Client-Cert-Chain` que traiga la petición. **No lo he podido comprobar en el dosier**, que no recoge ese apartado.
    El vídeo es coherente con la lección y no está mal; si alguien lo confirma en la RFC, conviene citarla en la
    lección y en el rótulo («RFC 9440 §2.4»). Si no, se deja como está.

19. **BAJA · entre vídeos · capa7 y tls cuentan lo mismo del SNI y el `Host`.** No hay contradicción: capa7 s02-06 («con
    el nombre del saludo elige el certificado, y con la cabecera Host de cada petición, el grupo») y la tarjeta de tls
    s05 («El SNI elige el certificado. El Host, el grupo») dicen lo mismo, y los dos rotulan la RFC 9113 §9.1.1 con el
    421. Lo anoto para el revisor de naturalidad, por si se quiere que una de las dos tarjetas diga otra cosa.

**Bien, no tocar (tls):** los tres modos y lo que gana o pierde cada uno (tablas `L5:28-31` y `L5:41-47`), con los
nombres rotulados como de producto; la web en descarga (80) y la sede en recifrado (443) como decisión del Consorcio,
con BÁSICA sin nivel en C y MEDIA con C MEDIO y `mp.com.2` (`L5:172`, `reg` §7d); la pregunta 1 (`L5:43`, `L5:172`),
con distractores no defendibles («cada servidor guarde la clave» ya pasa en paso directo); SNI (RFC 6066 §3, solo
nombres DNS) y ALPN (RFC 7301, exactamente uno, en claro, §4) con sus rótulos; repartir por SNI en paso directo como
valor del fabricante (`L5:107`); la pregunta 2 y su trampa (`L5:72`, `L5:103`; ALPN fuera de las opciones, bien
pensado por `L5:76`); el TLS mutuo con CertificateRequest (RFC 9846 §4.4.2), Client-Cert y Client-Cert-Chain como RFC
9440 informativa (`L5:133`); «no consta que la sede pida certificado» (`L5:146`); la pregunta 3 (la marcada es la
única correcta; no hay opción «rechazar», que sería defendible); el cierre.

---

## Resumen para el escritor

| Vídeo | MEDIA | BAJA |
|---|---|---|
| capa7-arcedo | 1 (s04-03, «esa cabecera») | 2–6 |
| salud-arcedo | 7 (s04-04, valores copiados), 10 (P3 frente a f6t1) | 8, 9, 11, 12, 13 |
| tls-arcedo | 14 (qué es «terminar el TLS») | 15–19 |

Los arreglos de voz mantienen la duración o la alargan muy poco: el hallazgo 8 añade dos palabras y el 14 unas seis
(su variante corta, en s02-03, no añade ninguna). Si el 14 completo no cabe en tls, usar la variante corta.
