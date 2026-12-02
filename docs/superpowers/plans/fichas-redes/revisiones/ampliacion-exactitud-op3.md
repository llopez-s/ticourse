# Revisión de exactitud de la ampliación · `gestion-arcedo` (op3m6) y `dns-ad-arcedo` (op3m2)

Revisor de exactitud, 2026-12-02, solo lectura. Alcance: lo que cambia respecto a `origin/main` y sus costuras; lo antiguo
solo se ha mirado para el cuestionario. Rutas: `m6` = `src/data/opo/op3-m6.ts`, `m2` = `src/data/opo/op3-m2.ts`, `banco` =
`src/data/opo/bank/op3.ts`, `canon` = `docs/superpowers/canon/arcedo.md`. Consultadas hoy en rfc-editor.org: RFC 3413, 3416,
3584, 3826, 4033, 5424, 7011 y 8945.

**Recuento:** 0 BLOQUEA · 3 MEDIA (2 gestión, 1 DNS) · 8 BAJA (3 gestión, 5 DNS). Las diez preguntas tienen una sola
respuesta defendible. Ningún arreglo pasa de +1 palabra en la voz.

**Otros vídeos de la pista:** buscados TSIG, DNSSEC, ancla, NOTIFY, amplificación, SNMP, inform, syslog, IPFIX, MON1, 6514 y
853 en los demás `video/*-arcedo`. Solo sale NOTIFY en `dns-arcedo` («OPCODE 4 · solo adelanta la comprobación»), que casa con
s06-03. Ninguna contradicción.

---

## `gestion-arcedo` (op3m6)

1. **MEDIA · s10-flujos, `goal`, cue `sctp` (solo pantalla).** «Tres carriles hacia **MON1**: «SCTP…», **encendido**, y
   «UDP · opcional» y «TCP · opcional», **a media luz**». Dibujado así, dice que DIST1 exporta a MON1 por SCTP. La lección
   dice lo contrario: «MON1 decodifica un registro IPFIX exportado por DIST1 (**UDP 4739**)» (`m6:230`), y ese mismo registro
   está en pantalla un segundo antes (`record`). Lo que es obligatorio es *implementar* SCTP, no usarlo (`m6:225`; RFC 7011
   §10.1, «MUST be implemented», «MAY also be implemented»). Cambiar en el `goal` desde «Tres carriles hacia MON1» hasta
   «(`sctp`)» por:
   `Aparte, sin equipos del Consorcio, tres carriles de «exportador» a «colector», rotulados «lo que la norma obliga a admitir · no lo que usa cada red»: «SCTP, con la extensión PR-SCTP · obligatorio de implementar», resaltado, y «UDP · opcional» y «TCP · opcional», con «IPFIX · RFC 7011 · el colector escucha en el 4739» (`sctp`)`
   La voz de s10-06 es correcta y no se toca. El cue sigue en el mismo sitio.

2. **MEDIA · s06-seguridad, `goal`, cues `whoasks` a `rw` (solo pantalla).** La escena empieza con «Un agente dentro de
   **DIST1**», una silueta sin nombre que le pregunta, la orden `SetRequest` y, enseguida, la comunidad en claro con «escritura: cambia
   la configuración». Se entiende que DIST1 acepta comunidades y escrituras. En el Consorcio, v1 y v2c están desactivadas y
   MON1 no tiene vista de escritura (`m6:201`, `canon` §7c «Gestión y monitorización»). Desactivadas se dice en `rule-c`, pero 50 s
   después, y la ficha pide no adelantarlo. Arreglo sin adelantar nada: en el `goal`, «Un agente dentro de **un conmutador
   cualquiera** y dos siluetas que le preguntan lo mismo, **una es su gestor** y la otra no tiene nombre (`whoasks`)», y al
   principio «Esquina con el rótulo «explicación general»» hasta el cue `newer` (como en s08 de `dns-ad-arcedo`). El sello
   pequeño de VACM puede seguir: ya dice «Consorcio: el usuario de MON1 solo lee».

3. **BAJA · s08-06, voz.** «junto con la facilidad, que es **la familia del aviso**». No es falso, y la ficha pedía
   confirmarlo. Pero «familia del aviso» puede sonar a clase de suceso, y la facilidad dice qué parte del sistema o
   qué tipo de programa lo genera: kernel, seguridad, subsistema NTP, local0 a local7 (`m6:143`; RFC 5424 §6.2.1, tabla 1).
   Texto (Δ +1):
   `<steady> {pri}La severidad viaja en un número, junto con la facilidad, que dice qué clase de programa avisa.`
   Si no hay sitio, se puede quedar como está.

4. **BAJA · ficha, «Para el registro §8 (lo nuevo)».** Falta la renumeración. El registro cita el filtro como «Pregunta 2»,
   `s05-01`, y el muestreo como «Pregunta 3», `s07-01` (`canon:773-774`), y el proxy del IPFIX como `s06-05` (`canon:766`).
   Hoy son la pregunta 4 (`s09-01`), la 5 (`s11-01`) y `s10-05`. Añadir una línea: «Renumeración sin cambio de contenido:
   filtro, de pregunta 2 (`s05-01`) a 4 (`s09-01`); muestreo, de 3 (`s07-01`) a 5 (`s11-01`); registro IPFIX, de `s06-05` a
   `s10-05`. Las líneas `narration.json:NNN` que cita el registro también cambian.»

5. **BAJA · s10-flujos, `goal`, al final.** «la conversación que se escapa se guarda para **`rule-c`**»: es el nombre antiguo
   del cue. Hoy `rule-c` es la puerta tapiada de s07 (SNMPv3) y la regla del muestreo es `rule-e`, en s11. Cambiar por
   `la conversación que se escapa se guarda para `rule-e``. El resto de referencias entre escenas de los dos storyboards están
   al día.

### Preguntas nuevas

| Pregunta | ¿Única? | Comprobación |
|---|---|---|
| 2, la respuesta perdida (clave 3, trampa 0) | Sí | La inferencia declarada es correcta: la única señal del emisor es la Response; si vence el plazo, reenvía hasta agotar los reintentos (RFC 3413 §3.3). «Lo guarda hasta que MON1 le pregunte» sigue siendo falsa aunque el agente guarde el inform, porque lo guarda hasta la Response, no hasta el sondeo. El «no es garantizar» de s04-06 cubre que los reintentos se acaban |
| 3, la puerta vieja (clave 2, trampa 0) | Sí | La inferencia declarada es correcta: la RFC 3584 §4.2 describe agentes que atienden varias versiones a la vez. La comunidad larga no vale porque va en claro (s06-04) |

**Copias:** ninguna. La 2 no repite el check `m6:102-114` (elegir notificación) ni q4 (en qué se diferencian); la 3 no repite q2
(comunidades sin v3), q3, el check `:126-138` ni `ob-op3-037`. La tarjeta del PRI y el 187 no dan q5 (134), el check (164) ni
`ob-op3-035` (98). En `labs-op3.ts` y en los supuestos op3s1 y op3s2 no hay SNMP, syslog ni flujos.

### Prueba del quiz

| id | ¿Se razona solo con el vídeo? | Con qué / qué falta |
|---|---|---|
| op3m6q1 | sí | s04-02 (161 preguntas, 162 avisos). Que es UDP, en los rótulos de `ports`, que la voz está describiendo. El rótulo tiene que decir «UDP» grande: es lo que separa la clave de la opción con TCP |
| op3m6q2 | sí | s06-02 a s06-04 |
| op3m6q3 | sí | s06-06, tarjeta «auth/priv» y s06-07 (SHA-256, AES de 128). Los peldaños `authNoPriv`/`authPriv` y «antiguos: MD5 y DES», en los rótulos a los que remite la voz |
| op3m6q4 | sí | s04-02, s04-04, s04-05 y tarjeta |
| op3m6q5 | sí | s08-06, s08-07 y tarjeta: 134 ÷ 8 = 16 y sobran 6, y solo una opción da 16 y 6. Los nombres local0 e Informational, en rótulos |
| op3m6q6 | sí | s08-08 y s08-09 (TLS, fiable, cifrado, 6514) |
| op3m6q7 | sí | s10-06: UDP y TCP son opcionales, y las otras tres opciones los dan por obligatorios. SCTP y 4739, en el rótulo al que remite la voz («el de la pantalla»); no quitarlo |
| op3m6q8 | sí | s10-01 a s10-04 |

### Está bien, no tocar

- s04-02 a s04-06: puertos, trap sin confirmar, inform con reenvío. «Confirmar no es garantizar» es literalmente la RFC 3416
  §4.2.7 («confirmed notification delivery mechanism, although there is, of course, no guarantee of delivery»).
- s06-05 a s06-07: los tres niveles, la integridad en «el de en medio», y «AES de ciento veintiocho bits». La RFC 3826 solo define
  clave de 128 bits; el rótulo «que solo define esa longitud» es correcto.
- s08-01 «no pregunta nunca» separa bien syslog de los avisos de SNMP; s08-07 (187 = 23 × 8 + 3) está comprobado.
- s10-06, voz: correcta con la RFC 7011 §10.1. s10-04 conserva «normalmente sin el contenido».
- s12-02: el resumen no afirma nada nuevo. Los cues de voz y storyboard coinciden uno a uno en las doce escenas.

---

## `dns-ad-arcedo` (op3m2)

1. **MEDIA · s09-02, voz, y `goal` de s09 (`upper`).** «con un **resumen de la firma** de cada ayuntamiento». El DS resume la
   **clave pública** de la hija, no una firma (`m2:144`, `m2:149`). s09-04 lo dice bien, pero la imagen deja antes la frase
   equivocada, justo sobre el dato que pregunta q7, que tiene como distractor «contiene la firma de cada conjunto de registros» (eso es el RRSIG). La
   palabra «resumen» conviene guardarla para s09-04. Texto (Δ −2):
   `<warm> {upper}Imagina que la provincia tiene otro tablón, que enseña cómo firma cada ayuntamiento. {uppersig}Y que ese tablón también va firmado.`
   En el `goal`: «con una ficha por ayuntamiento y «**así firma**»» en lugar de «resumen de su firma» (`upper`). No usar
   «muestra», que es de `nube-arcedo`. En el concepto 4 de la ficha, «en un tablón de la provincia se ve cómo firma cada
   ayuntamiento». s10-02 («la zona padre guarda el resumen de la clave buena») ya es correcta.

2. **BAJA · s06-04, voz.** «Pero si **la** agenda admite cambios de cualquiera…». En la voz, «la agenda» es la zona interna del
   Consorcio, y lo que sigue (clave secreta compartida) es TSIG, que la lección solo pone en «otra red» con un DNS que no es de
   Active Directory (`m2:120`). La esquina ya dice «otra red, no el Consorcio», pero la voz no se separa. Texto (Δ 0):
   `<thoughtful> {anyone}Pero si una agenda admite cambios de cualquiera, cualquiera puede falsearla. {key}Una solución es firmar cada mensaje con una clave secreta, la misma en los dos extremos.`

3. **BAJA · s10-01, `question.scenario`.** «El atacante la firma con su clave y **la** adjunta»: el segundo «la» puede ser la
   respuesta. Texto (147 caracteres, máximo 160):
   `A un resolutor que valida le llega una respuesta falsa de una zona con cadena hasta la raíz. El atacante la firma con su clave y adjunta esa clave.`
   La voz ya lo dice bien («y mandas también esa clave»).

4. **BAJA, heredado · s02-dentro-fuera, `goal`, cue `forward` (solo pantalla).** La consulta «www.arcedo.example» que llega a
   DC1 y sale con «RD = 1» hacia los resolutores del operador es el caso y la respuesta de q3, casi con su redacción
   (`m2:262`, clave `m2:267`). Ya estaba en `origin/main`, pero el brief de ampliación pide no reproducir el caso de un ítem
   (regla 4). Basta con no dar nombre: `Una consulta rotulada «un nombre de Internet» llega a DC1`. Sigue
   siendo «lo que no es suyo» (`m2:46`) y no añade ningún identificador al registro. En la ficha, quitar `www.arcedo.example` de «Datos de Arcedo en
   pantalla». q3 sigue saliendo.

5. **BAJA · s07-01, `trapWhy` y s07-03.** «Solo comprobar es lo que permite una clave **pública**…» usa el par de claves, que
   no se explica hasta s09-03, un minuto después. Es cierto, pero quien no sepa nada no lo entiende aquí. Texto del `trapWhy`
   (72 caracteres):
   `No hay una clave para comprobar y otra para firmar: las dos copias valen`
   La voz de s07-03 ya se entiende sin saberlo; no se toca.

6. **BAJA · s06-cambios, `goal` (`moves`, `update`) y ficha, «Para el registro §8 (ampliación)».** La ficha da como «Hecho» que
   «los puestos de la sede actualizan solos su registro», pero la fuente (`op3s1.ts:340`) solo lo dice de los puestos del **anexo**.
   Ni el registro ni la lección fijan quién lo hace en la sede: `m2:40` dice que la zona tiene los registros de los puestos, no quién los
   escribe, y `m2:111` admite el equipo o el DHCP. La voz es correcta («el puesto, o el servidor que le da la dirección») y no se toca. En
   el `goal`, «Los puestos **de la sede** estrenan dirección» pasa a «**Unos puestos** estrenan dirección», y el rótulo «explicación
   general» entra ya en `moves`, no en `anyone` (ahí se amplía a «· otra red, no el Consorcio»). En la ficha, quitar esa fila de §8 y
   ponerla en §9: «Quién registra los nombres de los puestos de la sede, sin fijar (solo consta en el anexo)»; y en la
   tabla de afirmaciones, fila s06-01/s06-02, cambiar «Los puestos del Consorcio se registran solos» por «los del anexo».

### Preguntas nuevas

| Pregunta | ¿Única? | Comprobación |
|---|---|---|
| 3, un robo en el servidor DNS (clave 0, trampa 2) | Sí | La deducción declarada en la ficha es correcta y está en la RFC 8945 §1.1: las claves se protegen como las privadas «lest a third party masquerade as one of the intended parties (by forging the MAC)». Ni cifra (`m2:314`) ni cambia la clave en cada mensaje (`m2:115`) |
| 4, haz de impostor (clave 3, trampa 1) | Sí | RFC 4033 §2 y `m2:149`: el DNSKEY solo queda autenticado si coincide con el DS del padre. Al decir «con cadena hasta la raíz» se descarta la isla de seguridad, que haría defendible la trampa; no quitar esas palabras |

**Copias:** ninguna. La 3 no repite q6 (qué afirmación sobre TSIG), el check de BADTIME ni `ob-op3-013`/`-014`. La 4 no
pregunta dónde está el DS ni qué contiene (q7). Con `ob-op3-009` comparte la idea de que una clave no se avala a sí misma (su
distractor «sus RRSIG se comprueban con su propio DNSKEY» se parece a la trampa 1), pero el caso es el contrario: allí falta el
DS y aquí la cadena está entera. Se puede dejar. La 2, heredada, sigue siendo vecina de `ob-op3-004`, como anota la ficha.

### Prueba del quiz

| id | ¿Se razona solo con el vídeo? | Con qué / qué falta |
|---|---|---|
| op3m2q1 | sí | s08-02 y s08-04: origen e integridad, sin cifrar. Solo una opción lo cumple. La negación autenticada está en el rótulo `dnssec`, no en la voz |
| op3m2q2 | sí | s11-01, «va por TCP, con puerto propio, el ochocientos cincuenta y tres» |
| op3m2q3 | sí | s02-06; «RD = 1», en el rótulo `mail` |
| op3m2q4 | sí | s04-02 y s04-03: se pregunta por un servicio y responde un SRV. El nombre bajo `_msdcs` y el 389, en rótulos |
| op3m2q5 | sí | s06-02, s06-03 y la tarjeta «UPDATE cambia la zona. NOTIFY solo avisa»; el 5 y el 4, en rótulos |
| op3m2q6 | sí | s06-04 a s06-06 (secreto compartido, no se guarda, no tapa nada) y s09-03 (la clave privada es de DNSSEC). El tipo 250 y la 2845 obsoleta, en el rótulo `tsig` |
| op3m2q7 | sí | s09-04. Con el hallazgo 1 desaparece el único tropiezo, «resumen de la firma» |
| op3m2q8 | sí | s02-07, «resolutor abierto a cualquiera», y el rótulo «amplificación». «Reflector» y «recursivas» no se dicen, pero no hacen falta para elegir |

### Está bien, no tocar

- s02-07: la amplificación está bien contada (pregunta pequeña, origen falso, respuesta grande al otro) y separa al Consorcio, que solo
  atiende a los suyos (`m2:39`, `m2:211`), de la viñeta general.
- s06-02: lo manda el puesto o el servidor que le da la dirección (`m2:111`). s06-03: UPDATE cambia, NOTIFY avisa.
- s06-05: la imagen aguanta. Cambiar una cifra del DNI cambia siempre la letra (d·10^k nunca es múltiplo de 23, comprobado con
  un script para k de 0 a 7), y «aquí hace falta la clave» marca la diferencia con un simple dígito de control.
- s06-06: «viaja pegado al mensaje, y en la zona no se guarda» y «no tapa nada» (RFC 8945 §4, meta-RR; `m2:115`, `m2:314`).
- s09-03 a s09-05: pares de claves, DS en el padre y firmado, ancla puesta «no por DNS» (RFC 4033 §2, «outside the DNS
  protocol»). No hablar de KSK y ZSK es una simplificación admisible.
- Costuras: s08-01 («Hasta aquí, los cambios. Ahora, las respuestas») separa bien TSIG de DNSSEC, y s11-01 enlaza con «no cifra».
- DNSSEC y DNS cifrado siguen rotulados «en el Consorcio, solo como supuesto». La renumeración del registro está en la
  ficha. Los cues de voz y storyboard coinciden uno a uno en las trece escenas.
