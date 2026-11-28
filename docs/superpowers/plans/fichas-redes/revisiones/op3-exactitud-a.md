# Revisión de exactitud · op3 (a): dns-arcedo, dns-ad-arcedo, hora-arcedo

Revisor de exactitud, 2026-11-28. Fuentes contrastadas: `src/data/opo/op3-m1.ts`, `op3-m2.ts`, `op3-m4.ts`, el dosier
`docs/superpowers/sources/2026-11-26-op3-fuentes.md` (`dos`), el registro `docs/superpowers/canon/arcedo.md` (`reg`), los
supuestos `src/data/opo/supuestos/op3s1.ts` y `op3s2.ts`, `labs-op3.ts` y `op3-cards.ts`. No he ejecutado
build-timeline ni he tocado ningún otro fichero.

**Cálculos rehechos** con `node -e`:

- Ejemplo de la lección en pantalla (hora-arcedo s04): θ(0, 130, 131, 21) = 120 ms, δ = 20 ms. Correcto.
- Pregunta 2 de hora-arcedo: T1 = 0, T2 = 5 + θ, T3 = 45 + θ, T4 = 50. δ = (T4 − T1) − (T3 − T2) = 50 − 40 = **10 ms**
  para θ = 0, 300, −1234 y 600 000 ms (no depende del desfase). La marcada (10 ms) es la buena; 50 ms es la espera total
  (trampa), 5 ms un solo sentido y 45 ms no sale de ninguna lectura de la fórmula.
- 125 ms = 0,125 s = 1/8 s («un octavo de segundo»); 1000 s = 16,67 min («unos diecisiete minutos»). Correctos.
- dns-arcedo: min(900, 3600) = 900 s = 15 min; 3600 s = 1 h; 1 209 600 s = 14 días. Correctos.

Ningún vídeo tiene un hallazgo que BLOQUEE. Todas las respuestas marcadas son correctas y únicas.

---

## dns-arcedo (op3m1, R11)

1. **BAJA · s07-01, pregunta 3 (opción 3).** «Le manda solo el SOA nuevo, para que espere al REFRESH». La razón es falsa
   y no hay dos respuestas, pero ojo: la RFC 1995 §2 sí hace que el primario conteste **con un único SOA** cuando el IXFR
   va por UDP y la respuesta no cabe (es la señal para repetirlo por TCP; `dos:190`). Un opositor que se sepa eso puede
   dudar, porque el enunciado no dice el transporte. Arreglo: fijarlo en el `scenario` (solo pantalla, no cambia la voz):
   «El secundario de arcedo.example pide por TCP un IXFR desde la versión que tiene. El primario ya no guarda las
   diferencias desde esa versión.»
2. **BAJA · s04-03, voz.** «durante una hora habrá resolutores que den la antigua». El TTL es un máximo (lo acaba de decir
   s04-02) y el rótulo dice «hasta 1 hora»; la voz suena a duración fija. Arreglo (mismo número de palabras más una):
   «Si mañana cambia la dirección de su web, durante una hora como mucho habrá resolutores que den la antigua.»
3. **BAJA · s04-05, voz.** «Con la negativa llega el registro que abre la zona. Y dura el menor de dos números…». El
   sujeto de «dura» es ambiguo (parece el SOA). Las dos lecturas son ciertas (RFC 2308 §3: el SOA de la negativa también
   lleva ese TTL, `dos:131-132`), pero la regla que se enseña es la de la negativa. Arreglo: «Y la negativa dura el menor
   de dos números, uno de sus campos y su propio TTL.»
4. **BAJA · s02-01, voz.** «No sabe buscar nombres». El stub sí pregunta; lo que no sabe es recorrer el árbol
   (`op3-m1.ts:66`, y el propio rótulo «no recorre el árbol»). Arreglo: «No sabe ir de servidor en servidor, así que le
   pasa el encargo entero a un resolutor, el de su operador.»

**Bien, no tocar:** la pregunta 1 (AA = 0 en la respuesta del resolutor: `op3-m1.ts:81`; la opción «no pidió recursión»
queda desmentida por el RD = 1 del enunciado; no repite el check `:99-112` ni el quiz q2); la pregunta 2 (NODATA: RCODE 0,
respuesta vacía, SOA en autoridad, `op3-m1.ts:117`, `dos:66`; www sin AAAA, `:135`, `:178`; el «mismo cuarto de hora» de
s05-03 es correcto); la pregunta 3 en lo esencial (zona completa, RFC 1995 §2, `op3-m1.ts:201`; Refused es la negativa por
política); recursiva frente a iterativa y las remisiones; TTL como máximo y su rango; SOA del Consorcio, códigos 251/252,
OPCODE 4, NOTIFY que solo adelanta la comprobación, AXFR solo TCP, IXFR UDP si cabe, 512 octetos sin EDNS, TC = 1 y TCP
obligatorio (RFC 7766); las cuatro tarjetas; ns1 primario por MNAME. Ningún dato contradice §7c del registro ni otro
vídeo.

---

## dns-ad-arcedo (op3m2, R12)

1. **MEDIA · s06-01 (voz) y `goal` de s06-firma-cifra.** «Imagina que alguien, por el camino, cambia una respuesta del
   DNS. El puesto acabaría en un servidor ajeno. Para eso existe DNSSEC.» Y en pantalla, «una mano la cambia por el camino»
   de una respuesta que **viaja hacia un puesto**. Tal como está, sugiere que DNSSEC protege el último tramo hasta el
   puesto, y no es así: lo que valida es el resolutor (s06-02 lo dice bien), y una respuesta cambiada entre el resolutor y
   el puesto no la detecta DNSSEC (ese tramo es justo el que cubren DoT y DoH, s06-05/06). La lección pone el ejemplo en
   la caché del resolutor (`op3-m2.ts:211`: envenenamiento; «permite al resolutor que valida detectar la falsificación»).
   Arreglo de voz (misma longitud): «Y ahora, la firma y el cifrado. Imagina que alguien cuela una respuesta falsa en el
   resolutor. Todos los que le preguntan acabarían en un servidor ajeno.» Arreglo del `goal`: «Una respuesta del DNS viaja
   de un servidor autoritativo hacia el resolutor y una mano la cambia por el camino; desde el resolutor, los puestos
   acaban en un servidor ajeno (`fake`)».
2. **MEDIA · `goal` de s04-srv.** Rótulo «puertos 389 LDAP · 88 Kerberos (valores de Microsoft)». Los puertos no son de
   Microsoft: 389 es el puerto de LDAP y 88 el de Kerberos (RFC 4120), y la lección los da así (`op3-m2.ts:88-89`, columna
   «Puerto»: «389 (LDAP)», «88 (Kerberos, RFC 4120)»). Lo que es de Microsoft son los nombres bajo `_msdcs`. Arreglo:
   «puertos 389 LDAP · 88 Kerberos (RFC 4120) · nombres bajo `_msdcs`: de Microsoft».
3. **MEDIA · s03-01, pregunta 1 (trampa).** Lo que pedía el encargo: ¿se distinguen «se ve desde fuera» (correcta) y
   «queda abierto a Internet» (trampa)? **En el fondo sí**: la correcta es fuga de información (`op3-m2.ts:27`, «enseñar
   fuera nombres y direcciones internas») y la trampa es alcance, que una dirección privada no tiene en Internet
   (`op1-m2.ts:114`, `:160`; el `trapWhy` lo dice bien). Pero en español «queda abierto a Internet» se puede leer como
   «queda expuesto», y un opositor que piense en exposición la marcaría como sinónimo de la correcta. Conviene que la
   trampa hable sin ambigüedad de conectarse. Arreglo de la opción 0: «Que desde Internet ya se puede conectar al
   servidor de expedientes». Voz de s03-03 a juego: «Lo que más tienta es pensar que ya se puede entrar al servidor desde
   fuera. Pero una dirección privada no se alcanza desde Internet.» El resto de la pregunta está bien: «desde la sede
   funciona» es cierto (DC1 reenvía `arcedo.example` y el proveedor contesta, `op3-m2.ts:46`, quiz q3); `10.20.72.10` es
   el servidor de expedientes (`reg:111`); el nombre `expedientes.arcedo.example` va rotulado «supuesto».
4. **BAJA · s07-02 y rótulo de s07-p3.** «Entre su servidor y el del operador. Ese tramo sigue yendo como siempre, a la
   vista.» Es la única opción buena de las cuatro, pero no el único tramo en claro: el resolutor del operador sigue
   preguntando sin cifrar a la raíz, al TLD y a los autoritativos. No cambia la respuesta. Arreglo opcional, solo en
   pantalla: en `ok-3`, el segundo tramo con «reenvío de siempre, sin cifrar» y, en pequeño, «y del operador a los
   autoritativos, tampoco».

**Bien, no tocar:** el reparto interno/externo y el horizonte dividido (`op3-m2.ts:31`, con «la RFC 9499 lo nombra sin
definirlo»); el reenvío con RD = 1 a `198.51.100.53` y `.54` (`reg:285`); SRV con prioridad más baja primero y peso entre
iguales (RFC 2782, `dos:162-163`), destino nunca alias, `_msdcs` como comportamiento de Microsoft; la pregunta 2 (a DC1 y
a DC2 solo si DC1 no contesta; única correcta; no repite el quiz q4 ni el check del CNAME); DNSSEC: origen, integridad y
negación autenticada, «no da confidencialidad · decisión de diseño (RFC 4033 §12)» (cita exacta, `dos:245`); DoT 853/tcp
nunca el 53, DoH sin puerto propio; la pregunta 3 en lo esencial (DoT cifra hasta el primer resolutor, `op3-m2.ts:176`,
`:191`; el cuarto distractor desmontado por `:135`); las cuatro tarjetas.

---

## hora-arcedo (op3m4, R14)

1. **MEDIA · s07-01, pregunta 3 (cuánto se falsea).** Lo que pedía el encargo: la hora firmada dentro del dominio. La
   lógica es correcta: Windows firma los paquetes con la clave de Kerberos o Net Logon (`op3-m4.ts:134`), lo que autentica
   **quién** da la hora, no **que sea buena**; la cabeza del dominio la toma de NTP1 y NTP2 (`:141`) y lo de fuera del
   dominio va directo (`:143`), así que la hora falsa llega a todos (`:150`, casi literal). La trampa («solo los que no son
   del dominio») no es defendible. **El hueco es otro:** el enunciado no dice cuánto se falsea, y el propio vídeo acaba de
   enseñar en s04-07 que, pasados mil segundos, el programa «debería pararse y avisar» (RFC 5905, PANICT, `dos:476`). Con
   un salto de horas, un opositor atento puede defender «Solo NTP1 y NTP2» (los clientes se negarían a seguirlos). Arreglo:
   poner una magnitud por debajo de 1000 s y por encima de los 5 minutos de Kerberos, que además le da peso al gancho.
   `scenario`: «Supuesto: alguien adelanta diez minutos la hora en el tramo entre Internet y NTP1 y NTP2, y los dos
   servidores la dan por buena.» Voz de s07-01: «Alguien adelanta diez minutos la hora en el camino entre Internet y esos
   dos servidores. ¿A quién le llega la hora mala?» (600 s: entre STEPT y PANICT, se corrige de un salto si persiste).
2. **BAJA · s07-03, voz.** «Por eso ese tramo hacia Internet es el primero que se protege.» La lección lo da como
   recomendación, «el primer candidato a protegerse con NTS» (`op3-m4.ts:150`), no como algo que ya se haga. Arreglo:
   «Por eso ese tramo hacia Internet es el primero que conviene proteger.»
3. **BAJA · s03-01, pregunta 1.** «conecta un receptor GPS directamente a NTP1». Correcta la marcada (estrato 1,
   `op3-m4.ts:58`, «el estrato 1 es el servidor, no el GPS»); el 0 y el 16 no son defendibles. Para cerrar la lectura de
   que NTP1 siga tomando la hora de los públicos y anuncie el 2, se puede añadir al `scenario` (solo pantalla): «…a NTP1,
   que pasa a tomar la hora de él. Hoy anuncia estrato 2 porque la toma de servidores públicos.» Opcional.
4. **BAJA · pregunta 2, parecido con un supuesto (sin cambio).** La idea que mide (el retardo no cuenta lo que tarda el
   servidor) es la misma explicación de `op3s2` f2t3 (`supuestos/op3s2.ts:442-448`), pero la forma es distinta (allí se
   dan cuatro marcas; aquí, tiempos de ida, servidor y vuelta, con la espera total como trampa). No es repetición; lo dejo
   anotado por si el escritor quiere cambiar los números para que no se parezcan (allí da 8 ms; aquí 10 ms: ya distintos).

**Bien, no tocar:** estratos 0/1/2–15/16 y LI 3 en pantalla (`op3-m4.ts:58`, `:64-74`); NTP1 y NTP2 en estrato 2 con
referencias públicas de estrato 1 (no está en la lección, pero sí en el registro, `reg:300`, y en `op3s2.ts:172-176`, así
que la voz de s02-04 está respaldada); las cuatro marcas y las dos fórmulas; «la media» del desfase (θ es la media de las
dos diferencias); umbrales STEPT 125 ms y PANICT 1000 s con «si el desfase persiste»; la jerarquía del Consorcio (DC1
emulador de PDC, miembros por la jerarquía, impresoras y equipos fuera del dominio directos a NTP1/NTP2, `reg:300-304`);
KRB_AP_ERR_SKEW y los 5 minutos rotulados como valor de Microsoft con la RFC 4120 configurable; «UDP 123» y «se puede
limitar» (posibilidad, como en `:150`); las cinco tarjetas. Ningún dato contradice §7c ni el punto 23 de §9 del registro.
