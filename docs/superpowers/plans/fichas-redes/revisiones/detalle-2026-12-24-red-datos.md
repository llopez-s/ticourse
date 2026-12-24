# Revisión de datos: red (24-12-2026)

Vídeos: `mpls-sara-arcedo`, `capa2-sara-arcedo`, `remoto-arcedo`, `confianza-cero-arcedo` y `sdwan-arcedo`.
Las 20 claves de las preguntas son correctas y no he encontrado ninguna con dos respuestas defendibles. No he tocado el repo.

**Recuento:** ALTA 1 · MEDIA 7 · BAJA 5. Aparte, 3 huecos de la lección y los dosieres.

## Lo que se pidió comprobar

**1. `capa2-sara-arcedo`, pregunta 4: la clave se confirma en el BOE.** NTI de requisitos de conexión, Resolución de
19-7-2011, BOE-A-2011-13173, leída en boe.es.
- §IV.3.1: para los servicios «verticales o de negocio» y los «comunes de administración electrónica», las condiciones son
  a) «Acuerdo previo entre la Administración pública que presta el servicio y la beneficiaria», b) comunicación al Centro de
  Soporte y c) «si procede», las condiciones de la plataforma de intermediación.
- §IV.1.1: quien tiene conexión «podrá solicitar» cualquier servicio. La trampa («conectado, ya puedo usarlo») está bien.
- Falta atribuirlo en la voz y contar la letra c): hallazgo M1. También falta en la lección: hueco L1.
- La pregunta 3 también se sostiene: la NTI dice «accesible desde la Red SARA» (§IV.1.2). Que *solo* se abra desde
  allí lo dice la lección, no la NTI. Desde este equipo, por Internet, `www.redsara.es` ni siquiera se resuelve en el DNS.

**2. `mpls-sara-arcedo`, pregunta 4: la clave se confirma en la RFC 4364** (rfc-editor.org). §1.6: los métodos «do not by
themselves encrypt the data for privacy», y si se quiere, se añade cifrado aparte. §13.1: la arquitectura es compatible con
cifrar de CE a CE, que es la respuesta («IPsec entre las sedes»).

**3. `sdwan-arcedo`, controlador caído: lo que dice es prudente y correcto.** He leído la RFC 10090 en lo que toca al
controlador y he buscado en todo el texto caída, reinicio o rutas caducadas. **No dice qué hacen los Edges sin controlador.** Dice esto:
- El control puede repartirse en varias instancias por «scalability, resiliency, and geographic redundancy». Apoya `s08-05`.
- En la sección de seguridad, el fallo o el abuso del RR «could impact the entire network». Apoya que la avería importe.
- No hace falta cambiar `s08-03`, `s08-04` ni `s08-05`. La ficha R09 puede cerrar su «falta comprobarlo a mano».

**4. `sdwan-arcedo`, quién elige el camino: correcto, con una imagen que despista.** El Edge elige, según la lección y la
RFC 10090 §4.2 (decisiones «at the ingress SD-WAN edge»). El controlador gestiona la superposición y puede entregar las
reglas. La sección de seguridad dice que el RR «governs all routing and policy decisions», así que no conviene decir que el
controlador no decide nada. El «jefe de reparto» es el problema: hallazgo M2.

---

## ALTA

**A1 · `mpls-sara-arcedo` · `s02-06`** — Culpa al cliente de una línea caída.
- Dice que, si la línea no está activa, «el arreglo empieza en tu lado». El acceso es del operador: el registro habla del
  «acceso MPLS del operador» (`arcedo.md:448`) y de una excavadora que «corta la fibra del operador» (`:463`). También choca
  con `s10-01`. Es justo la duda del gancho, a quién llamar.
- Propuesto: `<firm> {check}Entra primero en tu encaminador. Si no le cuentas al PE la red de la oficina, lo arreglas tú. Si la línea está caída y tu equipo funciona, avisa al operador.`
- `goal`: «¿línea activa? si no, y tu equipo va bien: operador · ¿anuncia el CE la red de la oficina? si no: tú».

## MEDIA

**M1 · `capa2-sara-arcedo` · `s11-02`** — La voz da el acuerdo como regla general; la pantalla lo atribuye a la NTI.
- Además, una consulta de datos puede pasar por una plataforma de intermediación, con sus propias condiciones (§IV.3.1 c).
- Propuesto: `<confident> {ok-4}La norma de conexión pide un acuerdo previo con el ministerio que presta el servicio. Y hay que comunicarlo al soporte de la red.`
- `goal`, añadir a la nota: «si pasa por una plataforma de intermediación, también sus condiciones · §IV.3.1 c)».

**M2 · `sdwan-arcedo` · `s06-03`** — «Jefe de reparto» contradice la idea del vídeo.
- Si el controlador es el jefe de reparto, se entiende que elige él el camino, y `s08-04` y `s12-02` dicen que lo elige el
  equipo. Tampoco se cuenta de dónde salen «las reglas que ya tiene» de `s08-04`.
- Propuesto: `<engaging> {controller}¿Y quién lleva los túneles de todas las sedes? El controlador. Puede repartir también las reglas, pero el camino lo elige cada equipo de borde. Habla con ellos por un canal que tiene que ser seguro.`
- Fuente: RFC 10090. Quitar al jefe de reparto de las imágenes de la ficha R09.

**M3 · `sdwan-arcedo` · `s06-04`** — El vídeo cambia de línea sin saber cómo está la otra.
- Solo se da la pérdida del MPLS. Con esta política, el cambio tiene sentido si Internet cumple el límite. La pregunta 2
  obliga después a mirar justo eso.
- Propuesto: `<warm> {limit}Vamos con la llamada de la vecina. Supón que al vídeo le permites perder uno de cada cien paquetes. La línea del operador pierde tres, y la de Internet, ninguno. {switch}El vídeo cambia de línea. Las copias, que no tienen prisa, se quedan.`
- `goal`: «límite del vídeo: 1 % de pérdida · MPLS ahora: 3 % · Internet ahora: 0 %» (supuesto, con su rótulo).

**M4 · `capa2-sara-arcedo` · `s07-03` (tarjeta)** — «Para hablarse, las direcciones no se pueden repetir» es más rotunda que la fuente.
- Lo que dicen el Real Decreto 4/2010 (disposición adicional primera, letra q) y la NTI §III.3 es que el plan evita
  duplicados. Dos redes con direcciones repetidas pueden hablarse si se traducen (esto es saber general, no de la norma).
- Propuesto (tarjeta): `El plan de direccionamiento evita direcciones repetidas`

**M5 · `capa2-sara-arcedo` · `s08-02`** — Parece que todo el camino va cifrado.
- La NTI §III.1.4 habla de los túneles hacia las demás sedes de la Red SARA. El tramo del ayuntamiento a su comunidad
  depende de lo que disponga el proveedor (§II.4.2).
- Propuesto: `<steady> {tunnels}De ahí a las demás sedes de la Red SARA, todo va en túneles cifrados. Y eso aunque la línea sea de un operador.`
- `goal`, añadir: «del ayuntamiento a su comunidad: según lo que disponga el proveedor · §II.4.2».

**M6 · `confianza-cero-arcedo` · `s06-01` y `s06-02`** — La voz da por seguro lo que la pantalla da por posible.
- Pantalla: «¿Qué puede explicarlo?». Voz: «¿Qué lo explica?» y «Que hoy su equipo no cumple». La política puede mirar
  también el comportamiento y el entorno (SP 800-207 §2.1, principio 4), así que el equipo es una causa posible, no la única.
- Propuesto `s06-01`: cambiar solo el final por `¿Qué puede explicarlo?`
- Propuesto `s06-02`: `<confident> {ok-2}Que hoy su equipo no cumpla lo que pide la política. El sí de ayer valía para ayer, y el portátil también cuenta.`

**M7 · `confianza-cero-arcedo` · `s07-07`** — Falta un requisito del ENS que toca de lleno este caso.
- Real Decreto 311/2022, op.acc.6 R9, en todos los niveles (leído en boe.es): el acceso remoto lo autoriza quien
  corresponda y, si no se usa de manera constante, estará «inhabilitado» y se habilitará «únicamente cuando sea necesario».
  La medida alcanza al personal «propio o contratado»; si a la empresa se la trata como usuaria externa (op.acc.5), hay que
  revisarlo.
- Propuesto: `<calm> {none}En el Consorcio no consta ninguno, así que habría que montarlo. Y si la empresa no entra a diario, su acceso se abre cuando haga falta y luego se cierra.`
- `goal`, añadir: «ENS · op.acc.6 R9: si no es constante, inhabilitado hasta que haga falta».

## BAJA

**B1 · `confianza-cero-arcedo` · `s09-05`** — «No fija cuánto tiempo guardarlo» es cierto, pero se queda a medias.
- op.exp.8 R3, desde el nivel MEDIO, obliga a escribir el tiempo de retención en la documentación de seguridad.
- Propuesto: `<firm> {ens}El Esquema Nacional de Seguridad pide que consten el usuario, la fecha y el resultado, entre otras cosas. {term}El plazo para guardarlo lo pone cada organización, y desde el nivel medio tiene que dejarlo escrito.`
- `goal`: «plazo de conservación: lo fija la organización · op.exp.8 R3, desde nivel MEDIO».

**B2 · `mpls-sara-arcedo` · `s02-04`** — Cada oficina sí tiene un túnel con la sede, el IPsec de respaldo (`arcedo.md:448`).
- Propuesto: `<warm> {few}Con los encaminadores de las otras sedes, el tuyo no habla de rutas. Por eso, en esta VPN, abrir una oficina no obliga a montar un túnel con cada una de las otras.`

**B3 · `capa2-sara-arcedo` · `s04-05`** — «Sin esperar a verlas pasar» solo vale entre equipos del operador.
- Cada uno puede aprender las MAC de su lado mirando el tráfico; lo que llega por BGP son las de los demás (`op2m5q6`, RFC 7432 §9).
- Propuesto: `<engaging> {evpn}La otra forma es EVPN. Los equipos del operador se cuentan por BGP qué direcciones MAC tiene cada uno en su lado. Así las conocen antes de que llegue tráfico del otro centro.`

**B4 · `remoto-arcedo` · `s06-03` (tarjeta)** — «No hay DTLS 1.1» es cierto, pero la voz no lo dice ni hace falta para la pregunta.
- Propuesto (tarjeta): `DTLS: TLS para datagramas, sobre UDP`

**B5 · `sdwan-arcedo` · `s06-02`** — La hoja tiene dos firmas posibles, la organización o su proveedor, y la voz solo nombra una.
- Propuesto, última frase: `{write}Eso lo decide tu organización, o quien le lleve la SD-WAN, no el aparato.`

---

## Huecos en la lección y los dosieres (antes de grabar)

**L1 · `op2-m5.ts` y dosier §14.** Faltan el acuerdo previo y el aviso al Centro de Soporte. Sin ellos, la pregunta 4 de
`capa2-sara-arcedo` no se puede contestar con la lección. Texto para la lección:
> Estar conectado permite **solicitar** cualquier servicio del catálogo (NTI §IV.1), no usarlo sin más. Para los servicios de
> negocio y los comunes de administración electrónica hacen falta un **acuerdo previo** entre la administración que lo presta y
> la que lo recibe, comunicarlo al **Centro de Soporte de la Red SARA** y, si procede, cumplir las condiciones de la plataforma
> de intermediación (§IV.3.1). La solicitud de conexión se dirige al PAS y también se comunica al Centro de Soporte (§II.4.3).

**L2 · `op2-m5.ts` y dosier §12.1.** La lección del vídeo no dice que la VPN MPLS no cifra; solo sale en una explicación de
`op2-m4.ts`. Texto para la lección:
> Separar no es cifrar. La RFC 4364 (§1.6) avisa de que sus métodos **no cifran** los datos por sí mismos. Si hace falta
> confidencialidad frente al operador, se añade aparte, por ejemplo con IPsec entre los CE (§13.1).

**L3 · `op2-m3.ts:157`.** Dice que las fuentes solo dan el nombre de R8 y que R9 no está resumido. El BOE lo aclara: R8.1
exige «R2, R3 o R4»; R9 pide autorización, cifrado, acceso inhabilitado si no es constante y registros de auditoría.
Conviene añadirlo a la lección y al dosier `op6`.

## Sin cambio, para la ficha

- `mpls-sara-arcedo` `s08-02`: la etiqueta interior «dice a qué tabla va» es una simplificación, la misma de la lección. Según
  la RFC 4364 §4.3.2 y §5, puede señalar directamente el circuito de salida, sin buscar en la VRF.
- `confianza-cero-arcedo` pregunta 1: la SP 800-207 §2.1 lo dice casi igual, entrar en un recurso «will not automatically
  grant access to a different resource».
- `confianza-cero-arcedo` pregunta 4: tiene apoyo en el ENS, op.acc.1.3 y 1.4: identificador singular por usuario y
  cuenta inhabilitada cuando deja la organización.
- `remoto-arcedo` `s07-06`: el consejo del NIST sobre el túnel dividido está en las SP 800-77r1 («strongly discouraged») y
  800-46r2 («should consider disabling»).

## Fuentes abiertas y límites

- Abiertas: boe.es (NTI de 2011, Real Decreto 4/2010 y Real Decreto 311/2022), rfc-editor.org (4364, 7432 y 10090) y
  nvlpubs.nist.gov (800-207, 800-77r1 y 800-46r2). Consultadas por apartados, no leídas enteras. En el PDF de MEF 70.2 solo
  he buscado «controller» y «orchestrator».
- No contrastadas en origen: Mplify 117.1, Microsoft Learn, WireGuard, la ficha del PAe y las RFC 9147, 9329 y 4761. Las 7296 y
  4762 están descargadas, pero no revisadas. Ahí el contraste es con la lección y el dosier.
- Las repeticiones de preguntas se han mirado en la lección, el banco `op2`, las tarjetas y las preguntas de otros vídeos `-arcedo`.
  En los supuestos y los labs, solo por búsquedas y por lo que apuntan las fichas.
