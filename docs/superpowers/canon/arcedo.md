# Canon · Consorcio Provincial de Arcedo (pista «Redes y ENS»)

Registro de los hechos fijos del escenario que usan las lecciones del bloque 1 (`op1`, Redes de comunicaciones); los de los bloques 6 (§7b), 3 (§7c, Servicios de red), 4 (§7d, Balanceo y alta disponibilidad), 2 (§7e, Infraestructuras de comunicaciones) y 5 (§7f, Identidad corporativa) se añadieron después.
Los guiones de vídeo se escriben contra este registro: lo que salga en pantalla tiene que coincidir con la lección.

Última revisión: 2026-11-25, sobre la rama `video-redes-guiones` (commit `1f76b337`). Fuentes leídas enteras:
`src/data/opo/op1-m1.ts` … `op1-m5.ts`, `src/data/opo/labs-op1.ts`, `src/data/opo/sections.ts`,
`docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md`, y de `src/data/opo/op1-cards.ts` solo las entradas con
direcciones o sedes del escenario. Las citas van como `ruta:línea`; si una lección cambia, la numeración se mueve
y hay que repasarlas.

Cómo se usa: si un guion necesita algo que no está aquí, no se inventa; se mira la lección y, si tampoco está,
se apunta en §9 como hueco. Las tablas separan el **hecho del Consorcio** (la lección se lo atribuye: un callout
de ejemplo, una pregunta que empieza por «En el Consorcio…») del **dato de ejercicio** (una dirección o un equipo
que solo sale en un cálculo o en una pregunta genérica dentro de `10.20.0.0/16`: vale para repetir ese ejercicio
en pantalla, no para dar por hecho que esa red existe). No hay cronología ni personas con nombre (§7).

## 1. Reglas del escenario

| Regla | Fuente |
|---|---|
| Organización ficticia: sede central, tres oficinas comarcales y CPD propio | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:34`, `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:35` |
| Redes de ejemplo dentro de `10.20.0.0/16` | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:35` |
| IP públicas solo de documentación: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`; IPv6 `2001:db8::/32` | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:35`, `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:36` |
| Nada de marcas ni organismos reales | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:36` |
| Excepción de op6: «Nada de marcas ni organismos reales» se aplica a las entidades del escenario (proveedores, equipos, empresas). Los organismos que nombra la ley (CCN, CCN-CERT, AEPD, INCIBE-CERT, autoridades autonómicas de protección de datos, Cl@ve como sistema de la AGE) se nombran tal cual | `docs/superpowers/specs/2026-11-26-opo-op6-ens-design.md:140` |
| Solo hechos de estándares (RFC, IEEE 802). Si un dato depende del fabricante, se dice. Nada inventado ni «aproximado» | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:37`, `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:38` |
| Todo en español; protocolos y siglas en su forma habitual; «conmutador (switch)» y «encaminador (router)» la primera vez | `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:28`, `docs/superpowers/plans/2026-11-24-redes-ens-bloque1.md:31` |

Datos que las lecciones marcan como dependientes del fabricante (en pantalla hay que marcarlos igual):

| Dato | Cómo lo marca la lección | Fuente |
|---|---|---|
| Distancias administrativas 0, 1, 20, 110, 120, 200, 255 | «valores por defecto de Cisco», no están en ningún estándar | `src/data/opo/op1-m4.ts:81`, `src/data/opo/op1-m4.ts:85` |
| Distancia 110 de OSPF y 130 de la estática flotante | «en equipos Cisco» | `src/data/opo/op1-m4.ts:115` |
| Coste de OSPF = 100 Mb/s entre el ancho de banda | por defecto en equipos Cisco; el estándar no fija la fórmula | `src/data/opo/op1-m4.ts:124` |
| SVI | nombre de Cisco que se ha generalizado | `src/data/opo/op1-m3.ts:153` |
| VLAN nativa y VLAN de voz | nombre y función de los fabricantes, no del IEEE | `src/data/opo/op1-m3.ts:133` |
| HSRP | propietario de Cisco | `src/data/opo/op1-m4.ts:179` |
| Tabla MAC y configuración de puertos | «salida ilustrativa, sin sintaxis de fabricante»; «cada fabricante usa sus propias órdenes» | `src/data/opo/op1-m3.ts:31`, `src/data/opo/op1-m3.ts:158` |
| Tabla de rutas del encaminador central | «sintético» | `src/data/opo/op1-m4.ts:31` |

Patrón observado, no regla escrita: todas las MAC de equipos de las lecciones empiezan por `00:00:5e:00:53`.

## 2. Sedes

| Sede | Qué fija la lección | Fuente |
|---|---|---|
| Sede central | Una sola; 200 puestos numerados en `10.20.10.0/24`; al menos dos plantas, con un conmutador por planta | `src/data/opo/op1-m1.ts:21`, `src/data/opo/op1-m2.ts:300`, `src/data/opo/op1-m3.ts:295` |
| CPD | Propio. «La sede central, con su CPD»: las cuatro sedes de la WAN son la central y las tres oficinas | `src/data/opo/op1-m1.ts:21`, `src/data/opo/op1-m5.ts:119` |
| Oficinas comarcales | Tres, sin nombre. La primera tiene 100 puestos, 50 teléfonos IP y 20 impresoras y equipos de gestión | `src/data/opo/op1-m1.ts:21`, `src/data/opo/op1-m2.ts:94` |
| Oficina del laboratorio `opl1a` | «Una de las oficinas comarcales» que se muda de edificio; usa el bloque `10.20.8.0/24` | `src/data/opo/labs-op1.ts:21`, `src/data/opo/labs-op1.ts:17` |
| Centro de formación de Valdecierzo | Red `10.20.40.0/22`; unido a la sede por fibra y por un enlace de respaldo | `src/data/opo/op1-m4.ts:115` |
| CPD de respaldo / segundo centro | Solo hipótesis: «si el Consorcio montara un CPD de respaldo en la misma ciudad»; «un segundo centro situado a pocos kilómetros» | `src/data/opo/op1-m5.ts:119`, `src/data/opo/op1-m5.ts:124` |

## 3. Direccionamiento

### Hechos del Consorcio

| Red | Uso | Detalle | Fuente |
|---|---|---|---|
| `10.20.0.0/16` | Toda la red interna | — | `src/data/opo/op1-m1.ts:21`, `src/data/opo/op1-m2.ts:21` |
| `10.20.10.0/24` | Sede · VLAN 10 Usuarios | Puerta de enlace `10.20.10.1` | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:174` |
| `10.20.20.0/24` | Sede · VLAN 20 Servidores | Puerta de enlace `10.20.20.1` | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:176` |
| `10.20.30.0/24` | Sede · VLAN 30 Voz | Sin puerta de enlace escrita | `src/data/opo/op1-m3.ts:190` |
| `10.20.99.0/24` | Sede · VLAN 99 Gestión | Sin puerta de enlace escrita | `src/data/opo/op1-m3.ts:190` |
| `10.20.72.0/21` | CPD | Sale del servidor `10.20.77.200/21`: red `10.20.72.0`, difusión `10.20.79.255` | `src/data/opo/op1-m2.ts:246`, `src/data/opo/op1-m2.ts:250` |
| `10.20.8.0/24` … `10.20.11.0/24` | Oficinas comarcales: una por oficina y una de reserva | La sede las anuncia hacia el núcleo como `10.20.8.0/22` | `src/data/opo/op1-m2.ts:94` |
| `10.20.40.0/22` | Centro de formación de Valdecierzo | De `10.20.40.0` a `10.20.43.255` | `src/data/opo/op1-m4.ts:115`, `src/data/opo/op1-m4.ts:53` |
| `10.20.255.0/31` | Enlace punto a punto entre dos encaminadores del Consorcio | Extremos `10.20.255.0` y `10.20.255.1` (RFC 3021) | `src/data/opo/op1-m2.ts:330`, `src/data/opo/op1-m2.ts:335` |

Plan VLSM de la primera oficina comarcal (`10.20.8.0/24`), igual en la lección y en el laboratorio:

| Subred | Máscara | Para qué | Equipos | Difusión | Fuente |
|---|---|---|---|---|---|
| `10.20.8.0/25` | 255.255.255.128 | 100 puestos de trabajo | `.1` – `.126` | `.127` | `src/data/opo/op1-m2.ts:94`, `src/data/opo/labs-op1.ts:45` |
| `10.20.8.128/26` | 255.255.255.192 | 50 teléfonos IP | `.129` – `.190` | `.191` | `src/data/opo/op1-m2.ts:94`, `src/data/opo/labs-op1.ts:46` |
| `10.20.8.192/27` | 255.255.255.224 | 20 impresoras y equipos de gestión | `.193` – `.222` | `.223` | `src/data/opo/op1-m2.ts:94`, `src/data/opo/labs-op1.ts:47` |
| `10.20.8.224/30` | 255.255.255.252 | Enlace punto a punto con la sede central | `.225` y `.226` | `.227` | `src/data/opo/op1-m2.ts:94`, `src/data/opo/labs-op1.ts:48` |
| `10.20.8.228` – `10.20.8.255` | — | Libre para crecer | — | — | `src/data/opo/op1-m2.ts:94` |

### Direcciones públicas e IPv6

| Dato | Uso | Fuente |
|---|---|---|
| `203.0.113.10` | La única dirección pública que da el operador; los 200 puestos de la sede salen con PAT | `src/data/opo/op1-m2.ts:300` |
| `203.0.113.1` | Siguiente salto de la ruta por defecto del encaminador central, por `wan0` | `src/data/opo/op1-m4.ts:33` |
| `10.20.20.10` → `203.0.113.20` | Ejemplo de NAT estático para publicar un servidor (va con «por ejemplo», sin nombrar al Consorcio) | `src/data/opo/op1-m2.ts:160` |
| `192.0.2.0/24`, `198.51.100.0/24` | Permitidas por las reglas; ninguna lección usa una dirección concreta | `src/data/opo/op1-m2.ts:142` |
| IPv6 | El Consorcio no tiene ningún prefijo asignado. Ejemplos sueltos: `2001:db8::1` y la link-local `fe80::200:5eff:fe00:532a`, que sale de la MAC `00:00:5e:00:53:2a` | `src/data/opo/op1-m2.ts:180`, `src/data/opo/op1-m2.ts:213` |

### Datos de ejercicio (dentro de `10.20.0.0/16`, sin uso asignado)

| Dato | Dónde aparece | Fuente |
|---|---|---|
| `10.20.37.150/20` → red `10.20.32.0`, difusión `10.20.47.255` | Cálculo paso a paso y tarjeta `fco108` | `src/data/opo/op1-m2.ts:61`, `src/data/opo/op1-cards.ts:15` |
| `10.20.8.141/26` → red `10.20.8.128`, difusión `10.20.8.191` | Cálculo paso a paso (cae en la subred de teléfonos de la oficina) | `src/data/opo/op1-m2.ts:73` |
| `10.20.16.0/24` en subredes /27; equipo `10.20.16.100` | Pregunta de cálculo | `src/data/opo/op1-m2.ts:265` |
| `10.20.16.0/24` … `10.20.23.0/24` → `10.20.16.0/21` | «El Consorcio quiere anunciar» esas ocho redes con una ruta; no dice de qué son | `src/data/opo/op1-m2.ts:290` |
| `10.20.12.0/24`, `10.20.12.128/25`, `10.20.12.192/26` | Tabla del encaminador central, para el prefijo más largo | `src/data/opo/op1-m4.ts:35`, `src/data/opo/op1-m4.ts:36`, `src/data/opo/op1-m4.ts:37` |
| `10.20.40.0/24` por RIP frente a `10.20.40.0/22` por OSPF | Pregunta sobre prefijo más largo, sin nombrar al Consorcio | `src/data/opo/op1-m4.ts:99` |
| `10.21.0.5` | Destino fuera de la red, que sale por la ruta por defecto | `src/data/opo/op1-m4.ts:60` |

## 4. Equipos, interfaces y direcciones

### Hechos del Consorcio

| Equipo | Dirección o dato | Fuente |
|---|---|---|
| Puesto de la sede central | `10.20.10.25/24`; abre la aplicación de expedientes; puerto de origen 51514 | `src/data/opo/op1-m1.ts:76`, `src/data/opo/op1-m1.ts:143` |
| Servidor de la aplicación de expedientes (CPD) | `10.20.72.10`, puerto 443 | `src/data/opo/op1-m1.ts:76`, `src/data/opo/op1-m1.ts:143` |
| Servidor del CPD | `10.20.77.200/21` | `src/data/opo/op1-m2.ts:246` |
| Puerta de enlace de la VLAN 10 | `10.20.10.1`, MAC `00:00:5e:00:53:01` («el encaminador responde con su MAC») | `src/data/opo/op1-m1.ts:76` |
| PC-1 | `10.20.10.21/24`, puerto de acceso de la VLAN 10, conmutador de la planta 1 | `src/data/opo/op1-m3.ts:295` |
| PC-2 | `10.20.10.37/24`, puerto de acceso de la VLAN 10, conmutador de la planta 2 | `src/data/opo/op1-m3.ts:295` |
| Conmutadores de planta (sede) | De capa 2 | `src/data/opo/op1-m3.ts:190` |
| Conmutadores de distribución (sede) | Dos, de capa 3, con una SVI por VLAN; uno con prioridad 4096 para ser el puente raíz | `src/data/opo/op1-m3.ts:190` |
| Conmutadores del CPD | Dos unidos por cuatro enlaces de 10 Gbit/s agrupados con LACP | `src/data/opo/op1-m3.ts:342` |
| Encaminador central | Interfaces `wan0`, `core0`, `core1`, `core2`, `core3` y `lan3` | `src/data/opo/op1-m4.ts:26`, `src/data/opo/op1-m4.ts:33` |

Equipos de la oficina comarcal del laboratorio `opl1a`:

| Equipo | Dirección | Subred | Fuente |
|---|---|---|---|
| Portátil de la secretaría | `10.20.8.1` | /25 | `src/data/opo/labs-op1.ts:87` |
| Puesto de registro de entrada | `10.20.8.77` | /25 | `src/data/opo/labs-op1.ts:52` |
| Puesto de la oficina técnica | `10.20.8.126` | /25 | `src/data/opo/labs-op1.ts:72` |
| Teléfono IP de la centralita | `10.20.8.129` | /26 | `src/data/opo/labs-op1.ts:57` |
| Teléfono IP del mostrador de atención | `10.20.8.150` | /26 | `src/data/opo/labs-op1.ts:102` |
| Teléfono IP de la sala de juntas | `10.20.8.190` | /26 | `src/data/opo/labs-op1.ts:82` |
| Cámara IP del aparcamiento | `10.20.8.193` | /27 | `src/data/opo/labs-op1.ts:77` |
| Punto de acceso de la sala de plenos | `10.20.8.200` | /27 | `src/data/opo/labs-op1.ts:62` |
| Pantalla informativa del vestíbulo | `10.20.8.210` | /27 | `src/data/opo/labs-op1.ts:107` |
| Impresora de la primera planta | `10.20.8.222` | /27 | `src/data/opo/labs-op1.ts:97` |
| Interfaz del encaminador de salida | `10.20.8.225` | /30 | `src/data/opo/labs-op1.ts:67` |
| Interfaz del encaminador de la sede central | `10.20.8.226` | /30 | `src/data/opo/labs-op1.ts:92` |

### Datos de ejercicio

| Dato | Detalle | Fuente |
|---|---|---|
| Equipo A y equipo B (`opl1b`) | A: VLAN 10, `10.20.10.25/24`. B: VLAN 20, `10.20.20.40/24`. Mismo conmutador de acceso, troncal a un conmutador de capa 3 con las SVI `10.20.10.1` y `10.20.20.1` | `src/data/opo/labs-op1.ts:122` |
| Conmutador de acceso | `P3`: acceso VLAN 10, voz VLAN 30, puerto de borde. `P24`: troncal hacia distribución | `src/data/opo/op1-m3.ts:160`, `src/data/opo/op1-m3.ts:165` |
| Tabla MAC de ese conmutador | VLAN 10: `…:0a` en P3, `…:0b` en P4, `…:1f` en P24. VLAN 20: `…:2c` en P24. VLAN 30: `…:7d` en P3. VLAN 99: `…:01` estática en P24 | `src/data/opo/op1-m3.ts:34`, `src/data/opo/op1-m3.ts:39` |
| Subinterfaces del encaminador (opción B) | `G0.10` con `10.20.10.1/24` y `G0.20` con `10.20.20.1/24` | `src/data/opo/op1-m3.ts:179`, `src/data/opo/op1-m3.ts:182` |
| Mismos PC en VLAN distintas | `10.20.10.21/24` en VLAN 10 y `10.20.10.37/24` en VLAN 20, en el mismo conmutador (no nombra al Consorcio) | `src/data/opo/op1-m3.ts:138` |
| SW-A, SW-B, SW-C | 32768 y `…:0c`; 32768 y `…:03`; 4096 y `…:9f` | `src/data/opo/op1-m3.ts:265` |
| R1 a R4 | Prioridad 1, 1, 0 y 5; Router ID `10.20.255.1`, `.9`, `.200` y `.3` | `src/data/opo/op1-m4.ts:258` |

## 5. VLAN y conmutación

| VLAN | Nombre | Subred | Nota | Fuente |
|---|---|---|---|---|
| 10 | Usuarios | `10.20.10.0/24` | Puerta de enlace `10.20.10.1` | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:174` |
| 20 | Servidores | `10.20.20.0/24` | Puerta de enlace `10.20.20.1` | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:176` |
| 30 | Voz | `10.20.30.0/24` | VLAN de voz del puerto P3 | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:168` |
| 40 | Impresoras | — | Dada de alta en dos plantas; falta en las VLAN permitidas del troncal | `src/data/opo/op1-m3.ts:190` |
| 99 | Gestión | `10.20.99.0/24` | — | `src/data/opo/op1-m3.ts:190` |
| 999 | Nativa de los troncales | — | Sin ningún puerto de acceso | `src/data/opo/op1-m3.ts:190`, `src/data/opo/op1-m3.ts:163` |

- Troncal del conmutador de acceso: VLAN permitidas 10, 20, 30 y 99; nativa 999 (`src/data/opo/op1-m3.ts:162`).
- En la pregunta de las dos plantas, el troncal solo permite 20, 30 y 99, con nativa 999 en los dos extremos: esa es la avería (`src/data/opo/op1-m3.ts:295`).
- La sede pasa de 4 a 30 VLAN y «hoy» las comunica un encaminador con subinterfaces por un único troncal de 1 Gbit/s, saturado (`src/data/opo/op1-m3.ts:311`).

## 6. Encaminamiento, WAN y WLAN

Tabla de rutas del encaminador central (`src/data/opo/op1-m4.ts:33` a `:38`):

| Destino | Siguiente salto | Interfaz | Origen | [dist./métrica] |
|---|---|---|---|---|
| `0.0.0.0/0` | `203.0.113.1` | `wan0` | estática | [1/0] |
| `10.20.0.0/16` | `10.20.255.2` | `core0` | ospf | [110/20] |
| `10.20.12.0/24` | `10.20.255.6` | `core1` | ospf | [110/30] |
| `10.20.12.128/25` | `10.20.255.10` | `core2` | ospf | [110/40] |
| `10.20.12.192/26` | (directa) | `lan3` | conectada | [0/0] |
| `10.20.40.0/22` | `10.20.255.14` | `core3` | ospf | [110/25] |

| Tema | Hecho | Fuente |
|---|---|---|
| OSPF | Protocolo interior. La sede aprende `10.20.40.0/22` de Valdecierzo por OSPF a través de la fibra | `src/data/opo/op1-m4.ts:115` |
| Ruta estática flotante | Hacia `10.20.40.0/22` por el enlace de respaldo, con distancia 130 (valor de Cisco) | `src/data/opo/op1-m4.ts:115` |
| Áreas de OSPF | Solo un deseo: tres áreas (sede central, oficinas comarcales y CPD), con una de ellas como área 0. Sin números de área | `src/data/opo/op1-m4.ts:144` |
| BGP | eBGP «el Consorcio con su operador»; iBGP entre dos encaminadores de borde del Consorcio | `src/data/opo/op1-m4.ts:159` |
| Operadores | En las preguntas: sistema autónomo propio y dos operadores, A y B; salida preferida por A con LOCAL_PREF más alto. Sin número de AS ni bloque público | `src/data/opo/op1-m4.ts:164`, `src/data/opo/op1-m4.ts:273` |
| VRRP / HSRP | Ningún dato del Consorcio; el ejercicio usa los encaminadores A (120) y B (100) | `src/data/opo/op1-m4.ts:302` |
| WAN principal | VPN de capa 3 sobre MPLS: un acceso por sede (central y tres oficinas), todas con todas, clase de servicio para la voz | `src/data/opo/op1-m5.ts:119` |
| WAN de respaldo | Cada oficina, un acceso a Internet barato con un túnel IPsec hacia la sede; solo si cae el principal | `src/data/opo/op1-m5.ts:119` |
| Líneas dedicadas | Descartadas: harían falta seis circuitos para la malla completa | `src/data/opo/op1-m5.ts:119` |
| Recorrido MPLS | Oficina (`10.20.8.0/24`) → sede (`10.20.10.0/24`): CE-oficina, PE1, P, PE2, CE-sede; etiquetas `[304][72]`, cambio 304 → 511; la 72 indica la VRF | `src/data/opo/op1-m5.ts:74`, `src/data/opo/op1-m5.ts:80`, `src/data/opo/op1-m5.ts:82` |
| Fibra oscura con DWDM | Solo para la réplica con un CPD de respaldo que no existe | `src/data/opo/op1-m5.ts:119` |
| WLAN | Lo único fijo es un punto de acceso en la oficina comarcal, `10.20.8.200` | `src/data/opo/labs-op1.ts:62` |
| WLAN, ejercicios | Tres AP en los canales 1, 4 y 8 que pasan a 1-6-11; pasillo con cuatro AP en 1-6-11-1; teléfonos wifi «en la sede» que se quedan pegados al AP de origen; AP de 22 W con conmutadores 802.3af | `src/data/opo/op1-m5.ts:158`, `src/data/opo/op1-m5.ts:264`, `src/data/opo/op1-m5.ts:279`, `src/data/opo/op1-m5.ts:308` |

## 7. Personas y jefe de sección

- Nadie tiene nombre. Aparece «una técnica» que da de alta la VLAN 40 (`src/data/opo/op1-m3.ts:190`) y «la administradora» que escribe las rutas estáticas (`src/data/opo/op1-m4.ts:88`).
- Jefe de `op1`: nombre en clave PLANO EN BLANCO, adversario LA RED HEREDADA: subredes que se pisan, un troncal que deja pasar todas las VLAN y una ruta estática que apunta a un equipo retirado (`src/data/opo/sections.ts:52`, `src/data/opo/sections.ts:53`, `src/data/opo/sections.ts:55`).
- Al cerrar: plan sin solapes, cada VLAN con su puerta de enlace, la ruta huérfana eliminada y la nota «no apagar, nadie sabe qué cuelga de aquí» (`src/data/opo/sections.ts:57`).

## 7b. Organización de la seguridad y normativa (bloque op6)

Hechos que fija el bloque 6, «ENS y normativa» (`op6m1`–`op6m7`, `opl6a`–`opl6c`, supuestos `op6s1` y `op6s2`). Solo los
hechos del Consorcio; los artículos y plazos de la norma no se copian aquí. Revisión de 2026-11-26, sobre la rama `op6-ens`.
Los roles los fijó el controlador y los repiten las lecciones y los dos supuestos; en cada fila van las fuentes principales.

### Roles y órganos

| Rol o figura | Quién lo ocupa en el Consorcio | Fuente |
|---|---|---|
| Comité de Seguridad de la Información | Presidido por la Gerencia | `src/data/opo/op6-m1.ts:141`, `src/data/opo/op6-m3.ts:54`, `src/data/opo/supuestos/op6s2.ts:126` |
| Responsable de la información | La Gerencia | `src/data/opo/op6-m1.ts:137`, `src/data/opo/supuestos/op6s2.ts:121` |
| Responsable del servicio (sede electrónica y registro electrónico) | La Secretaría General | `src/data/opo/op6-m1.ts:138`, `src/data/opo/supuestos/op6s2.ts:122` |
| Responsable de la seguridad | La Unidad de Seguridad de la Información, que depende de la Gerencia y no del Servicio de Informática (por el art. 13.3 no puede haber dependencia jerárquica con el responsable del sistema). Determina la categoría y firma la Declaración de Aplicabilidad | `src/data/opo/op6-m1.ts:139`, `src/data/opo/op6-m1.ts:148`, `src/data/opo/op6-m2.ts:166`, `src/data/opo/supuestos/op6s2.ts:123` |
| Responsable del sistema | La jefatura del Servicio de Informática y Comunicaciones | `src/data/opo/op6-m1.ts:140`, `src/data/opo/supuestos/op6s2.ts:124` |
| Delegado de protección de datos (DPD) | Designado por el Consorcio; es una persona distinta del responsable de la seguridad | `src/data/opo/op6-m1.ts:148`, `src/data/opo/supuestos/op6s2.ts:125` |
| Autoridad de control de protección de datos | La AEPD, porque la comunidad autónoma del Consorcio no tiene autoridad de protección de datos propia | `src/data/opo/op6-m5.ts:190`, `src/data/opo/labs-op6.ts:59` |
| Operador de servicios esenciales | El Consorcio **no** lo es: notifica al CCN por el art. 33.2 del RD 311/2022 y la ITS de Notificación, no por el RD 43/2021 | `src/data/opo/op6-m4.ts:219`, `src/data/opo/op6-m4.ts:344` |
| Quién firma las comunicaciones a la AEPD y a los afectados | La Gerencia, en nombre del Consorcio y con el asesoramiento del DPD (procedimiento propio del Consorcio, no la norma) | `src/data/opo/supuestos/op6s2.ts:138` |
| Aprobación de la política y de la normativa de seguridad | «El órgano competente del Consorcio» y «la dirección del Consorcio», sin decir cuál (ver §9, punto 22) | `src/data/opo/op6-m6.ts:131`, `src/data/opo/op6-m6.ts:132` |

### Sistemas y categorías

| Sistema | Categoría y niveles | Fuente |
|---|---|---|
| Gestión de nóminas (en el CPD de la sede central) | **MEDIA**. Niveles del sistema: C MEDIO, I MEDIO, T BAJO, A MEDIO, D BAJO. Se acredita por certificación (auditoría), no por autoevaluación | `src/data/opo/op6-m2.ts:124`, `src/data/opo/op6-m2.ts:339`, `src/data/opo/op6-m4.ts:52` |
| Web informativa (noticias, horarios de las oficinas, cursos de Valdecierzo) | **BÁSICA**. Sin nivel en C; I, A y D en BAJO. Se acredita por autoevaluación | `src/data/opo/op6-m2.ts:158`, `src/data/opo/op6-m3.ts:158` |
| Gestión de expedientes (de contratación y tablón interno de avisos) | **MEDIA**. C MEDIO, I MEDIO, D BAJO (el laboratorio ya no lo contradice: §9, punto 16, resuelto) | `src/data/opo/op6-m2.ts:324` |
| Sede electrónica (en el CPD de la sede central; la gestiona técnicamente el Servicio de Informática y Comunicaciones) | **MEDIA**. C, I, A y D en MEDIO; T en BAJO. La Gerencia propone ALTA por su visibilidad; la Unidad de Seguridad la determina MEDIA, porque ninguna dimensión llega a ALTO. Declaración de Aplicabilidad firmada por la Unidad de Seguridad | `src/data/opo/supuestos/op6s1.ts:18`, `src/data/opo/supuestos/op6s1.ts:96`, `src/data/opo/supuestos/op6s1.ts:109`, `src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/supuestos/op6s1.ts:337`, `src/data/opo/supuestos/op6s1.ts:526` |
| Registro electrónico de entrada | **MEDIA**, con D en MEDIO y T en BAJO | `src/data/opo/supuestos/op6s2.ts:101`, `src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/op6-m3.ts:350` |

Servicios de la sede electrónica: acceso al registro electrónico de entrada, que es un sistema propio (con justificante automático de cada presentación), notificaciones por comparecencia, tablón electrónico de anuncios y comprobación de copias con CSV (`src/data/opo/supuestos/op6s1.ts:83`, `src/data/opo/op6-m7.ts:164`). Valoraciones del supuesto: acceso al registro electrónico C BAJO, I BAJO, T BAJO, A MEDIO, D MEDIO; notificaciones, todo BAJO; solicitudes presentadas C MEDIO, I MEDIO, T BAJO, A BAJO; anuncios del tablón I MEDIO, T BAJO, A BAJO (`src/data/opo/supuestos/op6s1.ts:109`, `src/data/opo/supuestos/op6s1.ts:110`, `src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/supuestos/op6s1.ts:126`).

### Auditoría y empresas contratadas

| Hecho | Fuente |
|---|---|
| El registro electrónico de entrada superó su auditoría ordinaria «hace ocho meses» (op6m4); ahora se integra con una plataforma nueva (modificación sustancial) | `src/data/opo/op6-m4.ts:299` |
| Primera auditoría para la certificación de la sede electrónica: dictamen FAVORABLE CON NO CONFORMIDADES. Tres no conformidades menores (op.cont.1: sin análisis de impacto; mp.info.6: copias sin pruebas de recuperación; org.1: la política no recoge la estructura del comité) y una observación (mp.info.4: sellos de tiempo en el tablón). Plan de acciones correctivas ante la entidad certificadora en un mes como máximo | `src/data/opo/supuestos/op6s1.ts:190`, `src/data/opo/supuestos/op6s1.ts:195`, `src/data/opo/supuestos/op6s1.ts:196`, `src/data/opo/supuestos/op6s1.ts:197`, `src/data/opo/supuestos/op6s1.ts:198`, `src/data/opo/supuestos/op6s1.ts:450` |
| Una empresa privada mantiene, por contrato, la infraestructura de las oficinas comarcales; su incidente lo notifica a INCIBE-CERT, que lo traslada al CCN-CERT (art. 33.7) | `src/data/opo/op6-m4.ts:359`, `src/data/opo/op6-m4.ts:368` |
| Otras empresas contratadas, sin nombre: mantenimiento de la plataforma del registro electrónico, gestión de las nóminas, gestión de la plataforma de formación, vigilancia de la red | `src/data/opo/op6-m1.ts:258`, `src/data/opo/op6-m5.ts:343`, `src/data/opo/labs-op6.ts:166`, `src/data/opo/op6-m6.ts:54` |
| Un portátil con una copia del registro de entrada desaparece de una oficina comarcal (caso del DPD: disco cifrado) | `src/data/opo/op6-m5.ts:130` |
| Copias del registro (REG-APP y REG-DOC): la diaria, a las 22:00, en la cabina del CPD conectada a la red; la semanal, los domingos a las 22:00, en un soporte desconectado en el centro de formación de Valdecierzo. Las pruebas de recuperación de estas copias empezaron después de que la auditoría de la sede electrónica (`op6s1`) echara en falta las de la sede; la última, hace tres meses, salió bien | `src/data/opo/supuestos/op6s2.ts:186`, `src/data/opo/supuestos/op6s2.ts:187` |

### Incidente de ransomware en el registro de entrada (`op6s2`, un lunes sin fecha)

| Hora | Hecho | Fuente |
|---|---|---|
| Jueves anterior | Correo de suplantación con el que, según el análisis preliminar, se obtuvo la contraseña de `adm-reg` | `src/data/opo/supuestos/op6s2.ts:205` |
| 01:58 | Sesión de la VPN de administración, usuario `adm-reg`, desde `198.51.100.77` | `src/data/opo/supuestos/op6s2.ts:82` |
| 02:12 – 04:41 | `10.20.72.31` (REG-DOC) envía 14,2 GB a `198.51.100.77:443` | `src/data/opo/supuestos/op6s2.ts:84`, `src/data/opo/supuestos/op6s2.ts:85` |
| 05:03 | Los ficheros de la copia diaria del CPD aparecen cifrados | `src/data/opo/supuestos/op6s2.ts:186` |
| 05:10 | REG-APP (`10.20.72.30`) deja de responder; a esa hora no hay nadie de guardia | `src/data/opo/supuestos/op6s2.ts:64` |
| 07:55 | La oficina de registro avisa de que la aplicación no abre | `src/data/opo/supuestos/op6s2.ts:65` |
| 08:10 | Un técnico confirma el cifrado de REG-APP y REG-DOC y el mensaje de rescate | `src/data/opo/supuestos/op6s2.ts:66` |
| 08:15 | El CPD tiene 46 servidores; 2 afectados | `src/data/opo/supuestos/op6s2.ts:67` |
| 09:30 / 10:00 / 10:15 | La Unidad valora el incidente / se reúne el Comité / el Servicio de Informática entrega el informe de copias | `src/data/opo/supuestos/op6s2.ts:219`, `src/data/opo/supuestos/op6s2.ts:367`, `src/data/opo/supuestos/op6s2.ts:420` |
| 14:30 | El registro vuelve a dar servicio, en dos servidores nuevos y con la copia del domingo de Valdecierzo | `src/data/opo/supuestos/op6s2.ts:204` |
| 18:00 | Informe de cierre: unas 18.400 personas y unas 900 solicitudes de ayudas con informe de discapacidad; no consta que se hayan publicado los datos | `src/data/opo/supuestos/op6s2.ts:207` |

La interrupción cuenta desde las 05:10 (el registro atiende a todas horas): 9 h 20 min hasta las 14:30, con el 100 % de los usuarios, nivel MUY ALTO por interrupción (`src/data/opo/supuestos/op6s2.ts:512`). Los nombres y direcciones del incidente (`REG-APP`, `REG-DOC`, `adm-reg`, `198.51.100.77`) son datos del supuesto: ver §9, punto 18.

### Jefe de sección

- Jefe de `op6`: nombre en clave PAPEL MOJADO, adversario EL CUMPLIMIENTO DE FACHADA: política firmada, declaración de aplicabilidad e informe de auditoría en una carpeta, pero nadie sabe quién valoró los sistemas y el registro de incidentes lleva meses vacío (`src/data/opo/sections.ts:88`, `src/data/opo/sections.ts:90`).
- Al cerrar: cada sistema con sus dimensiones valoradas por quien debe, su categoría determinada por la Unidad de Seguridad de la Información y su declaración de aplicabilidad firmada; en el archivo del comité, un acta antigua con una línea subrayada: «revisar la red de las oficinas comarcales antes de la próxima auditoría» (`src/data/opo/sections.ts:92`).

## 7c. Servicios de red (bloque op3)

Hechos que fija el bloque 3, «Servicios de red» (`op3m1`–`op3m5`, `opl3a`–`opl3c`, supuestos `op3s1` y `op3s2`). Solo los
hechos del Consorcio; los puertos, códigos y valores de los estándares no se copian aquí. Revisión de 2026-11-26, sobre la
rama del bloque `op3`. Los valores que son del fabricante (Windows Server, Cisco) siguen rotulados así en las lecciones.

### DNS y dominios

| Hecho | Fuente |
|---|---|
| Dominio público `arcedo.example`, con la zona autoritativa en el proveedor de DNS externo; los servidores son `ns1.proveedor-dns.example` y `ns2.proveedor-dns.example` | `src/data/opo/op3-m1.ts:31`, `src/data/opo/op3-m1.ts:35`, `src/data/opo/op3-m1.ts:36`, `src/data/opo/op3-m1.ts:40` |
| SOA con primario `ns1.proveedor-dns.example`, responsable `hostmaster.arcedo.example`, SERIAL `2026112601`, MINIMUM 900 s | `src/data/opo/op3-m1.ts:156`, `src/data/opo/op3-m1.ts:167`, `src/data/opo/op3-m1.ts:168`, `src/data/opo/op3-m1.ts:172` |
| MX `10 correo.arcedo.example.`; CAA `0 issue "ca.example"` y `0 iodef "mailto:seguridad@arcedo.example"`; TTL 3600 | `src/data/opo/op3-m1.ts:175`, `src/data/opo/op3-m1.ts:176`, `src/data/opo/op3-m1.ts:177` |
| `www` y `correo` resuelven a `203.0.113.10`, la única dirección pública; el encaminador reenvía cada puerto al servidor que toca. `portal` es un CNAME de `www` | `src/data/opo/op3-m1.ts:178`, `src/data/opo/op3-m1.ts:179`, `src/data/opo/op3-m1.ts:180`, `src/data/opo/op3-m1.ts:184`, `src/data/opo/supuestos/op3s2.ts:17` |
| El PTR de `203.0.113.10` lo publica el operador, dueño del bloque | `src/data/opo/op3-m1.ts:148` |
| `encuestas.arcedo.example` es un CNAME hacia `arcedo.encuestas-proveedor.example`, nombre que asigna el proveedor externo que aloja el servicio de encuestas | `src/data/opo/labs-op3.ts:166` |
| Dominio de Active Directory `ad.arcedo.example`, subdominio del público; lo sirven solo DC1 y DC2 y no se publica fuera | `src/data/opo/op3-m2.ts:37`, `src/data/opo/op3-m2.ts:54`, `src/data/opo/supuestos/op3s1.ts:22` |
| DC1 `10.20.72.11` (`dc1.ad.arcedo.example`) y DC2 `10.20.72.12` (`dc2.ad.arcedo.example`), en el CPD, con DNS interno; lo que no es suyo lo reenvían a los resolutores del operador | `src/data/opo/op3-m2.ts:38`, `src/data/opo/op3-m2.ts:41`, `src/data/opo/op3-m2.ts:78`, `src/data/opo/op3-m2.ts:79` |
| Resolutores del operador `198.51.100.53` y `198.51.100.54`; no conocen `ad.arcedo.example` | `src/data/opo/supuestos/op3s1.ts:20`, `src/data/opo/supuestos/op3s1.ts:112`, `src/data/opo/supuestos/op3s2.ts:104` |
| El cortafuegos solo deja salir DNS desde DC1 y DC2 | `src/data/opo/op3-m2.ts:196` |

### DHCP

| Hecho | Fuente |
|---|---|
| DHCP1 `10.20.72.21` y DHCP2 `10.20.72.22` (CPD), Windows Server, en conmutación por error; con los valores por defecto de Microsoft, en equilibrio de carga 50:50 | `src/data/opo/op3-m3.ts:22`, `src/data/opo/op3-m3.ts:212`, `src/data/opo/supuestos/op3s1.ts:28` |
| Hacen de agente relay las SVI de los conmutadores de distribución de la sede y los encaminadores de cada oficina comarcal, con dos destinos (DHCP1 y DHCP2) | `src/data/opo/op3-m3.ts:22`, `src/data/opo/op3-m3.ts:160`, `src/data/opo/op3-m3.ts:161`, `src/data/opo/op3-m3.ts:212` |
| Ámbito de la VLAN 10: `10.20.10.100`–`10.20.10.250` (151 direcciones), puerta `10.20.10.1`, DNS `10.20.72.11` y `10.20.72.12`, concesión de 8 horas (decisión del Consorcio); el equipo de videoconferencia de la sala de reuniones tiene una reserva en `10.20.10.200` | `src/data/opo/op3-m3.ts:129`, `src/data/opo/labs-op3.ts:194` |

### Hora (NTP)

| Hecho | Fuente |
|---|---|
| NTP1 `10.20.72.41` y NTP2 `10.20.72.42` (CPD); se sincronizan con servidores públicos de referencia, de estrato 1; ellos anuncian estrato 2 | `src/data/opo/op3-m4.ts:140`, `src/data/opo/supuestos/op3s1.ts:23`, `src/data/opo/supuestos/op3s2.ts:23`, `src/data/opo/supuestos/op3s2.ts:24` |
| Emulador de PDC: DC1, en la lección y en los dos supuestos; toma la hora de NTP1 y NTP2 (fuente externa fiable que pide Microsoft) | `src/data/opo/op3-m4.ts:141`, `src/data/opo/supuestos/op3s1.ts:24`, `src/data/opo/supuestos/op3s1.ts:131`, `src/data/opo/supuestos/op3s2.ts:20` |
| Miembros del dominio (DC2, puestos y servidores, **incluidos DHCP1 y DHCP2**): por la jerarquía de hora de Windows (valor del fabricante). DC2 la toma de DC1; los puestos, de un controlador del dominio, y en `op3s2`, con DC2 sin sincronizar, de DC1 | `src/data/opo/op3-m4.ts:142`, `src/data/opo/supuestos/op3s1.ts:131`, `src/data/opo/supuestos/op3s2.ts:21`, `src/data/opo/supuestos/op3s2.ts:110` |
| Equipos fuera del dominio (conmutadores, cortafuegos, encaminadores de las oficinas, impresoras, servidores que no son del dominio): directamente a NTP1 y NTP2. La opción 42 de DHCP sirve para anunciárselos a los que toman su configuración por DHCP | `src/data/opo/op3-m4.ts:143`, `src/data/opo/op3-m4.ts:150`, `src/data/opo/op3-m3.ts:349`, `src/data/opo/op3-m4.ts:322`, `src/data/opo/supuestos/op3s1.ts:131` |
| Solo NTP1 y NTP2 hablan con el exterior por NTP | `src/data/opo/op3-m4.ts:150`, `src/data/opo/op3-m4.ts:164` |
| Estratos del supuesto `op3s2`: NTP1 y NTP2 en 2, DC1 en 3 y DC2, ya corregido, en 4 | `src/data/opo/supuestos/op3s2.ts:23`, `src/data/opo/supuestos/op3s2.ts:24` |

### Proxy, 802.1X y servicios de conectividad

| Hecho | Fuente |
|---|---|
| Proxy web corporativo `10.20.72.50`, puerto 8080 (decisión del Consorcio); toda la navegación sale por él | `src/data/opo/op3-m5.ts:21`, `src/data/opo/op3-m5.ts:28`, `src/data/opo/op3-m5.ts:41` |
| Los navegadores reciben la URL concreta de un archivo PAC (`proxy.pac`), publicado en un servidor interno que controla el Servicio de Informática y Comunicaciones; DIRECT para nombres sin dominio, `.ad.arcedo.example` y `10.20.*`, el resto a `PROXY 10.20.72.50:8080` | `src/data/opo/op3-m5.ts:125`, `src/data/opo/op3-m5.ts:136`, `src/data/opo/op3-m5.ts:150` |
| Sin WPAD: ni por DNS ni por DHCP (opción 252) | `src/data/opo/op3-m5.ts:149`, `src/data/opo/op3-m5.ts:150`, `src/data/opo/op3-m5.ts:155` |
| El cortafuegos de salida solo admite tráfico web desde el proxy; un navegador que no encuentra el PAC no sabe que debe ir por él y se queda sin salida | `src/data/opo/labs-op3.ts:239` |
| Servidor RADIUS `10.20.72.60` (CPD); 802.1X en los puestos de la VLAN 10, con asignación de VLAN en el `Access-Accept` (ejemplo: VLAN 10) | `src/data/opo/op3-m5.ts:209`, `src/data/opo/op3-m5.ts:211`, `src/data/opo/op3-m5.ts:221`, `src/data/opo/op3-m5.ts:224` |

### Gestión y monitorización de red (`op3m6`, 2026-11-30)

| Hecho | Fuente |
|---|---|
| MON1 `10.20.72.65` (CPD): gestor SNMP, colector syslog y colector de flujos; sondea cada 5 minutos | `src/data/opo/op3-m6.ts:32`, `src/data/opo/op3-m6.ts:47`, `src/data/opo/op3-m6.ts:201` |
| Interfaces de gestión de la distribución de la sede en la VLAN 99: DIST1 `10.20.99.2`, DIST2 `10.20.99.3` | `src/data/opo/op3-m6.ts:47`, `src/data/opo/op3-m6.ts:201` |
| Decisiones del Consorcio: SNMPv1 y v2c desactivados; usuario USM de solo lectura `mon-ro`, authPriv con HMAC-SHA-256 y AES-128, vista VACM de `mib-2` sin escritura; informs a MON1 en UDP 162; syslog sobre TLS en TCP 6514 donde se admite y UDP 514 en el resto, solo en la red de gestión; IPFIX desde DIST1 y DIST2 a MON1 en el 4739 | `src/data/opo/op3-m6.ts:48`, `src/data/opo/op3-m6.ts:201` |

### Edificio anexo (`op3s1`)

| Hecho | Fuente |
|---|---|
| La sede central estrena un edificio anexo, unido por fibra a los dos conmutadores de distribución de la sede, DIST1 y DIST2 | `src/data/opo/supuestos/op3s1.ts:13`, `src/data/opo/supuestos/op3s1.ts:83` |
| VLAN 50 «Usuarios del anexo», red `10.20.50.0/23`; VRRP solo en esta VLAN: puerta virtual `10.20.50.1`, SVI de DIST1 `10.20.50.2` y de DIST2 `10.20.50.3`; las 20 primeras direcciones quedan fuera del reparto | `src/data/opo/supuestos/op3s1.ts:15`, `src/data/opo/supuestos/op3s1.ts:17`, `src/data/opo/supuestos/op3s1.ts:18`, `src/data/opo/supuestos/op3s1.ts:88`, `src/data/opo/supuestos/op3s1.ts:126` |
| Servidor de impresión `IMP-ANX`, `10.20.50.10`, con el alias «impresion» | `src/data/opo/supuestos/op3s1.ts:19`, `src/data/opo/supuestos/op3s1.ts:90`, `src/data/opo/supuestos/op3s1.ts:387` |
| Zonas inversas internas `50.20.10.in-addr.arpa` y `51.20.10.in-addr.arpa`, en DC1 y DC2 | `src/data/opo/supuestos/op3s1.ts:21`, `src/data/opo/supuestos/op3s1.ts:342` |

### Oficina del supuesto `op3s2`

| Hecho | Fuente |
|---|---|
| Oficina comarcal en `10.20.9.0/24`: puerta `10.20.9.1`, intervalo `10.20.9.20`–`10.20.9.120`, concesión de 8 horas (la `10.20.8.0/24` ya es la de `opl1a`) | `src/data/opo/supuestos/op3s2.ts:13`, `src/data/opo/supuestos/op3s2.ts:14`, `src/data/opo/supuestos/op3s2.ts:15`, `src/data/opo/supuestos/op3s2.ts:314`, `src/data/opo/supuestos/op3s2.ts:316` |
| Puestos que usan los textos: `10.20.9.57` y `10.20.9.64` (oficina), `10.20.10.137` y `10.20.10.212` (VLAN 10, supuesto), `10.20.10.157` y `10.20.10.143` (VLAN 10, lecciones): datos de ejercicio dentro de los ámbitos | `src/data/opo/supuestos/op3s2.ts:79`, `src/data/opo/supuestos/op3s2.ts:80`, `src/data/opo/supuestos/op3s2.ts:209`, `src/data/opo/op3-m5.ts:43`, `src/data/opo/op3-m5.ts:188` |

### Jefe de sección

- Jefe de `op3`: nombre en clave NOMBRE EQUIVOCADO, adversario EL RELOJ QUE ADELANTA: nadie puede iniciar sesión, los puestos nuevos no reciben dirección y los registros cuentan una historia imposible (`src/data/opo/sections.ts:68`, `src/data/opo/sections.ts:69`, `src/data/opo/sections.ts:71`).
- Al cerrar: cada nombre resuelve donde debe, cada ámbito reparte su puerta y su DNS y todos los relojes coinciden; en el registro del proxy queda una línea: un equipo de la red de gestión pidiendo, de madrugada, un archivo de configuración que el Consorcio ya no publica (`src/data/opo/sections.ts:73`).

## 7d. Balanceo y alta disponibilidad (bloque op4)

Hechos que fija el bloque 4, «Balanceo y alta disponibilidad» (`op4m1`–`op4m5`, `opl4a`–`opl4c`, supuestos `op4s1` y
`op4s2`, jefe de sección). Revisión de 2026-11-27, sobre la rama `opo-op4-balanceo` (sin commit propio: los números de
línea son los del árbol de trabajo de ese día). El controlador fijó la publicación antes de escribir; los dos supuestos
añadieron hechos nuevos, que van aquí con su cita. Solo se citan líneas visibles (lecciones, documentos del expediente,
contextos, `carry`, opciones y explicaciones), no los comentarios de cabecera de los archivos. Lo que es del fabricante
(protocolo de alta disponibilidad de la pareja, valores de las comprobaciones, estados de drenaje) va rotulado como tal,
igual que en las piezas. Lo que aún no encaja está en §9, puntos 31 a 48. Ojo: la tabla de grupos recoge los 2 s, 3 y 2
del grupo `sede` tal como los fija `op4s2`, aunque la lección `op4m4` los da aún por no decididos (punto 31, abierto).

### Publicación y balanceadores

| Hecho | Fuente |
|---|---|
| Pareja de balanceadores (ADC, *Application Delivery Controller*) en el CPD: ADC1 `10.20.72.71` y ADC2 `10.20.72.72`, **activo-pasivo**, con el protocolo de alta disponibilidad de su fabricante y un enlace de latido directo entre los dos; comparten la VIP interna `10.20.72.70`, que tiene el activo | `src/data/opo/op4-m1.ts:221`, `src/data/opo/op4-m2.ts:32`, `src/data/opo/op4-m4.ts:220`, `src/data/opo/op4-m5.ts:22`, `src/data/opo/op4-cards.ts:60`, `src/data/opo/supuestos/op4s1.ts:114`, `src/data/opo/supuestos/op4s2.ts:115`, `src/data/opo/supuestos/op4s2.ts:125` |
| ADC1 es el activo en condiciones normales (prioridad mayor); ADC2, el pasivo. La configuración se hace en ADC1 y el propio ADC la copia a ADC2 | `src/data/opo/supuestos/op4s2.ts:116`, `src/data/opo/supuestos/op4s2.ts:117`, `src/data/opo/supuestos/op4s2.ts:127` |
| MAC de las interfaces de datos: ADC1 `00:00:5e:00:53:71`, ADC2 `00:00:5e:00:53:72` (siguen el patrón de §1 y no chocan con ninguna otra MAC del canon). Cada ADC anuncia la VIP con la MAC de su propia interfaz, no con una MAC virtual: comportamiento del protocolo de su fabricante, según la configuración del Consorcio | `src/data/opo/supuestos/op4s2.ts:116`, `src/data/opo/supuestos/op4s2.ts:117`, `src/data/opo/supuestos/op4s2.ts:125` |
| Enlace de latido: un único cable directo entre ADC1 y ADC2, sin conmutador por medio, que pasa por el **panel de parcheo P3, puerto 22, del bastidor B** del CPD. El protocolo de la pareja da por caído al otro tras **3 s** sin latido (valor del protocolo del fabricante, configurado así por el Consorcio) | `src/data/opo/supuestos/op4s2.ts:126`, `src/data/opo/supuestos/op4s2.ts:326` |
| El encaminador reenvía el puerto 443 de `203.0.113.10` a la VIP `10.20.72.70:443`; el correo sigue con su propio reenvío de puertos (§7c, punto 25). WEB1, WEB2, SEDE1 y SEDE2 no tienen reenvío propio: el ADC es lo único que se ve desde Internet | `src/data/opo/op4-m2.ts:32`, `src/data/opo/op4-m5.ts:166`, `src/data/opo/op4-cards.ts:41`, `src/data/opo/supuestos/op4s2.ts:114` |
| No hay DMZ fijada: la pareja de ADC está en el CPD, con su VIP en `10.20.72.0/21` | `src/data/opo/op4-m5.ts:166` |
| Detrás del 443 hay dos nombres: `www.arcedo.example` (web informativa, BÁSICA) y `sede.arcedo.example` (sede electrónica, MEDIA). Los dos resuelven a `203.0.113.10` (ver §9, punto 35); el ADC elige el certificado por SNI y el grupo por `Host` | `src/data/opo/op4-m3.ts:55`, `src/data/opo/op4-m5.ts:22`, `src/data/opo/op4-m5.ts:103`, `src/data/opo/op4-cards.ts:41`, `src/data/opo/supuestos/op4s2.ts:115` |
| Certificados públicos de `www` y `sede` instalados en la pareja de ADC, emitidos por `ca.example` (el del registro CAA de §7c) | `src/data/opo/op4-m5.ts:91`, `src/data/opo/op4-m5.ts:103`, `src/data/opo/supuestos/op4s2.ts:210` |
| Sin redundancia alrededor: un solo operador, una sola dirección pública y un solo CPD, sin CPD de respaldo; las dos parejas (ADC y servidores) comparten sala, línea, edificio y suministro | `src/data/opo/op4-m1.ts:231`, `src/data/opo/supuestos/op4s1.ts:100` |

### Grupos detrás de la VIP `10.20.72.70`

| Grupo | Miembros | TLS | Persistencia y reparto | Comprobación | Fuente |
|---|---|---|---|---|---|
| `www` | WEB1 `10.20.72.81` y WEB2 `10.20.72.82`, puerto 80 | **Terminado** en el ADC (descarga); los servidores reciben HTTP en el 80 | Sin persistencia; **menos conexiones** | HTTP a `/` que espera exactamente `200` | `src/data/opo/op4-m2.ts:32`, `src/data/opo/op4-m3.ts:235`, `src/data/opo/op4-m4.ts:220`, `src/data/opo/op4-m5.ts:29`, `src/data/opo/supuestos/op4s2.ts:118` |
| `sede` | SEDE1 `10.20.72.91` y SEDE2 `10.20.72.92`, puerto 443, peso 1 cada uno | Terminado en el ADC y **recifrado** hacia los servidores: decisión del Consorcio (el ENS no lo prescribe), porque la sede tiene C MEDIO y `mp.com.2` se exige por C | *Cookie* que inserta el ADC, `SEDE_SRV`, de sesión, `Secure` y `HttpOnly`, valores `s1` y `s2`, porque la aplicación guarda la sesión en la memoria de cada servidor (su propia *cookie* es `SESION_APP`). Algoritmo del perfil `perfil-sede`: **round robin** con pesos iguales | `GET /salud` por TLS que espera exactamente `200` (`/salud` responde `{"estado":"ok"}` cuando va bien); intervalo **2 s**, **3** fallos para salir y **2** aciertos para volver, valores que el Servicio copió de los valores por defecto de HAProxy 3.4 (valor del fabricante; el ADC del Consorcio no es HAProxy) | `src/data/opo/op4-m3.ts:235`, `src/data/opo/op4-m4.ts:220`, `src/data/opo/op4-m5.ts:30`, `src/data/opo/op4-m5.ts:172`, `src/data/opo/supuestos/op4s2.ts:119`, `src/data/opo/supuestos/op4s2.ts:178`, `src/data/opo/supuestos/op4s2.ts:189`, `src/data/opo/supuestos/op4s2.ts:211`–`217`, `src/data/opo/supuestos/op4s2.ts:252`–`256`, `src/data/opo/supuestos/op4s2.ts:290` |
| `registro` (lo crea `op4s1`) | REG1 `10.20.72.101` y REG2 `10.20.72.102`, puerto 443; el tramo `10.20.72.100`–`10.20.72.119` queda para nodos del registro | Terminado en el ADC y recifrado hacia los nodos por el 443 (decisión del Consorcio, con el mismo criterio que la sede) | Activo-activo; *cookie* insertada por el ADC, con nombre propio distinto de `SEDE_SRV` (sin fijar), `Secure` y `HttpOnly` | `GET /salud` por TLS que espera `200`; intervalo **5 s**, **3** fallos, **2** aciertos (decisión del Consorcio) | `src/data/opo/supuestos/op4s1.ts:117`, `src/data/opo/supuestos/op4s1.ts:213`–`218`, `src/data/opo/supuestos/op4s1.ts:345`, `src/data/opo/supuestos/op4s1.ts:415`, `src/data/opo/supuestos/op4s1.ts:480` |

- Las dos comprobaciones de `www` y `sede` son de capa 7 y piden un código exacto, no «cualquier 2xx o 3xx». La lección
  `op4m4` dice todavía que los intervalos y los umbrales «no están decididos» (`src/data/opo/op4-m4.ts:220`): ver §9, punto 31.
- Los servidores solo creen la dirección del ciudadano que les añade el ADC (`Forwarded` o `X-Forwarded-For`), porque la
  conexión viene de `10.20.72.71` o `10.20.72.72` (`src/data/opo/op4-m3.ts:107`, `src/data/opo/supuestos/op4s1.ts:480`).
- No consta que la sede pida certificado de cliente (`src/data/opo/op4-m5.ts:146`).
- Si cae un miembro con persistencia, lo normal es que el ADC mande la petición al otro, que no tiene la sesión; el
  comportamiento exacto depende del fabricante (`src/data/opo/op4-m3.ts:206`). Si el ADC1 cae, es razonable esperar que la
  *cookie* insertada siga valiendo en ADC2, porque tiene la misma configuración (deducción rotulada, `src/data/opo/op4-m3.ts:210`).

### El registro electrónico en alta disponibilidad (`op4s1`)

| Hecho | Fuente |
|---|---|
| Lo encarga la jefatura del Servicio de Informática y Comunicaciones después del cifrado «del lunes» (`op6s2`), a petición de la Secretaría General y la Gerencia. El Consorcio ya ha comprado REG1 y REG2 | `src/data/opo/supuestos/op4s1.ts:88`, `src/data/opo/supuestos/op4s1.ts:91` |
| Hoy el registro depende de una sola máquina de aplicación, REG-APP `10.20.72.30`, que se retira cuando entren REG1 y REG2; REG-DOC `10.20.72.31` (base de datos y anexos) sigue siendo un solo servidor y su alta disponibilidad queda para un proyecto aparte (ver §9, punto 32) | `src/data/opo/supuestos/op4s1.ts:91`, `src/data/opo/supuestos/op4s1.ts:118`, `src/data/opo/supuestos/op4s1.ts:119` |
| Dos públicos: el personal (oficina de registro de la sede y las tres oficinas comarcales, por la WAN) y la ciudadanía (desde la sede electrónica). Muchos escritos llegan de ayuntamientos que salen a Internet con una sola dirección pública cada uno | `src/data/opo/supuestos/op4s1.ts:96`, `src/data/opo/supuestos/op4s1.ts:97` |
| El personal entra por una VIP nueva, `10.20.72.73:443`, con el nombre `registro.ad.arcedo.example` en la zona interna de DC1 y DC2 (quién emite su certificado: §9, punto 44) | `src/data/opo/supuestos/op4s1.ts:116`, `src/data/opo/supuestos/op4s1.ts:413` |
| La ciudadanía entra por `https://sede.arcedo.example/registro/`: una regla por ruta del ADC manda esa ruta al grupo `registro` (no hay segunda dirección pública) | `src/data/opo/supuestos/op4s1.ts:415`, `src/data/opo/supuestos/op4s1.ts:423` |
| Ficha de la aplicación: la sesión vive en la memoria del nodo que la abrió y caduca tras 20 minutos sin actividad (sin sesión compartida); REG-DOC asigna cada número de asiento y el nodo no guarda datos propios; hasta 300 sesiones simultáneas por nodo; cada nodo firma el justificante con el certificado del **sello electrónico del Consorcio**, instalado en el propio nodo; la aplicación anota en cada asiento la dirección IP desde la que se presentó; atiende por HTTPS en el 443 y expone `/salud` | `src/data/opo/supuestos/op4s1.ts:135`–`141` |
| Pico: hasta **260 sesiones** a la vez el último día de plazo de la línea de ayudas; los parches se aplican cada mes | `src/data/opo/supuestos/op4s1.ts:98`, `src/data/opo/supuestos/op4s1.ts:99` |
| El `/salud` que dejó el equipo de desarrollo responde siempre 200 con «OK», sin consultar nada; el bueno debe comprobar la aplicación, REG-DOC y el certificado del sello | `src/data/opo/supuestos/op4s1.ts:205`–`207`, `src/data/opo/supuestos/op4s1.ts:543` |
| Procedimiento de parcheo: los martes desde las 07:00, un nodo cada vez; drenaje de 30 minutos como máximo y después mantenimiento aunque quede alguien. Estados con los nombres de HAProxy 3.4 (`ready`, `drain`, `maint`), y el ADC del Consorcio se comporta como él (valor del fabricante) | `src/data/opo/supuestos/op4s1.ts:230` |
| Primer parcheo: REG1 drena de 07:00 a 07:30 y pasa a `maint` con 2 sesiones; vuelve a las 07:51 (recibe sesiones a las 07:51:10). REG2 pasa a `maint` a las 08:00 sin drenar, con 23 sesiones, y vuelve a las 08:22. En total, 25 personas vuelven a identificarse | `src/data/opo/supuestos/op4s1.ts:236`–`246`, `src/data/opo/supuestos/op4s1.ts:670` |
| Las disponibilidades de los componentes del expediente (línea y encaminador 99,9 %, cada ADC 99,95 %, cada nodo 99,5 %, REG-DOC 99,95 %) son supuestas para el ejercicio, no medidas del Consorcio (ver §9, punto 42) | `src/data/opo/supuestos/op4s1.ts:151`–`161` |

### La avería del último día de plazo (`op4s2`, un miércoles y un jueves sin fecha)

El plazo de unas ayudas cierra el jueves a las 23:59, el día de más tráfico del año en la sede (`src/data/opo/supuestos/op4s2.ts:87`).

| Cuándo | Hecho | Fuente |
|---|---|---|
| Lunes 10:05 | Prueba de archivo de la sede: `SEDE_SRV=s2` en la primera respuesta y todo el trámite en SEDE2 | `src/data/opo/supuestos/op4s2.ts:184`–`193` |
| Martes 11:00 | Actualización de firmas del cortafuegos de la sede, sin incidencias | `src/data/opo/supuestos/op4s2.ts:232` |
| Miércoles 18:40 | Al servicio virtual `sede` se le aplica una copia de `perfil-www` (sin persistencia, menos conexiones) «para unificar las cabeceras de seguridad»; solo se comprueba la portada | `src/data/opo/supuestos/op4s2.ts:211`–`214`, `src/data/opo/supuestos/op4s2.ts:233` |
| Miércoles 20:52 y 22:15 | Primeras quejas de formularios que vuelven a la identificación | `src/data/opo/supuestos/op4s2.ts:92`, `src/data/opo/supuestos/op4s2.ts:93` |
| Jueves 02:05 – 02:25 | Una empresa de mantenimiento del CPD, por contrato, cambia los latiguillos del panel P3, puertos 17 a 24, en el bastidor B; su parte dice «Ninguna» incidencia. Sus trabajos no pasan por el registro de cambios y nadie del Servicio sabía que se hacían esa noche | `src/data/opo/supuestos/op4s2.ts:237`, `src/data/opo/supuestos/op4s2.ts:370`–`373` |
| Jueves 02:13:18 – 02:17:29 | Los dos ADC dejan de oírse; a las 02:13:21 ADC2 se declara activo y anuncia la VIP con su MAC mientras ADC1 sigue activo; el encaminador central cambia 8 veces la MAC de `10.20.72.70`; a las 02:17:29 vuelve el latido y ADC2 pasa a pasivo por prioridad. **248 s** con dos activos y conexiones cortadas; ninguno se reinició. La causa (el cable del latido en P3) es la hipótesis más probable, **no confirmada** | `src/data/opo/supuestos/op4s2.ts:327`–`339`, `src/data/opo/supuestos/op4s2.ts:352`–`360`, `src/data/opo/supuestos/op4s2.ts:613`, `src/data/opo/supuestos/op4s2.ts:644` |
| Jueves 02:18 | Aviso de la empresa de vigilancia de la red (§7b) sobre el cambio de MAC | `src/data/opo/supuestos/op4s2.ts:95` |
| Jueves 07:40 | Prueba del técnico de guardia desde una línea móvil: sin `SEDE_SRV`, la segunda petición va a SEDE2 y responde «sesión no encontrada» | `src/data/opo/supuestos/op4s2.ts:174`–`182` |
| Jueves 07:58:12 – 07:58:16 | SEDE2 responde 500 a `/salud` («almacén temporal de sesiones lleno») y sale del grupo tras 3 fallos | `src/data/opo/supuestos/op4s2.ts:269`–`271`, `src/data/opo/supuestos/op4s2.ts:295` |
| Jueves 08:18:40 – 08:18:44 | La guardia cambia la comprobación por una conexión TCP al 443 («SEDE2 responde al *ping*») y SEDE2 vuelve al reparto con la aplicación rota | `src/data/opo/supuestos/op4s2.ts:234`, `src/data/opo/supuestos/op4s2.ts:272`–`274` |
| Jueves 10:00 – 10:15 | SEDE1 1840 peticiones sin errores (180 ms, 31 conexiones de media); SEDE2 2760, todas 500 (4 ms, 2 conexiones): el 60 % de las peticiones acaba en error | `src/data/opo/supuestos/op4s2.ts:310`–`314`, `src/data/opo/supuestos/op4s2.ts:528` |
| Jueves 10:40 – 12:30 | Corrección en orden: comprobación `/salud`, *cookie* `SEDE_SRV` y round robin, reparación de SEDE2; segundo camino de latido y desempate, después del plazo. A las 12:30 todo funciona | `src/data/opo/supuestos/op4s2.ts:682`, `src/data/opo/supuestos/op4s2.ts:690`–`696`, `src/data/opo/supuestos/op4s2.ts:741` |

Datos del supuesto, no del Consorcio: las direcciones de los ciudadanos (`192.0.2.41`, `.77`, `.130`, `.200`), el
ayuntamiento de `198.51.100.120` y el portátil de pruebas de `198.51.100.140` (todas de documentación), `SESION_APP` y la
cabecera de diagnóstico `X-Servidor` (`src/data/opo/supuestos/op4s2.ts:92`–`97`, `src/data/opo/supuestos/op4s2.ts:173`–`178`).

### Jefe de sección

- Jefe de `op4`: nombre en clave SESIÓN PERDIDA, adversario EL NODO QUE MIENTE: el último día de unas ayudas, formularios que vuelven a la casilla de salida, errores a medias y un balanceador que jura que los dos servidores están sanos (`src/data/opo/sections.ts:87`, `src/data/opo/sections.ts:88`, `src/data/opo/sections.ts:90`). Es la misma historia que `op4s2`.
- Al cerrar: cada sesión vuelve a su servidor, la comprobación pregunta lo que importa y solo un balanceador responde por la VIP; en el registro de ADC2 queda una línea sin explicar: «durante cuatro minutos, de madrugada», los dos se creyeron el activo (`src/data/opo/sections.ts:92`). Encaja con los 248 s de `op4s2` (4 min 8 s) y con la causa sin confirmar.

## 7e. Infraestructuras de comunicaciones (bloque op2)

Hechos que fija el bloque 2, «Infraestructuras de comunicaciones» (`op2m1`–`op2m5`, `opl2a`–`opl2c`, supuestos `op2s1`
y `op2s2`, jefe de sección). El controlador fijó las cuatro primeras filas antes de escribir; los dos supuestos añadieron
hechos nuevos, que van aquí con su cita. Revisión de 2026-11-27, sobre la rama `opo-op2-infraestructuras` (sin commit
propio: los números de línea son los del árbol de trabajo de ese día). Como en §7d, solo se citan líneas visibles
(lecciones, documentos del expediente, contextos, `carry`, opciones y explicaciones), no los comentarios de cabecera. Lo
que es del fabricante (ficha del encaminador central, distancias administrativas, MTU de una línea, NAT y filtro del
proveedor) va rotulado como tal, igual que en las piezas. Lo que aún no encaja está en §9, puntos 49 a 63. Parte de §6
(WAN principal MPLS de capa 3 y respaldo IPsec por Internet en cada oficina).

### WAN de las oficinas y respaldo

| Hecho | Fuente |
|---|---|
| El encaminador central de la sede termina los túneles IPsec de respaldo en `203.0.113.10`, con IKEv2 por UDP 500 y 4500; los atiende él mismo (no los reenvía a otro equipo). El reenvío del 443 a la VIP de los ADC (§7d) no cambia | `src/data/opo/op2-m2.ts:30`, `src/data/opo/op2-m5.ts:213`, `src/data/opo/supuestos/op2s1.ts:113`, `src/data/opo/supuestos/op2s1.ts:114`, `src/data/opo/supuestos/op2s2.ts:120` |
| Cada oficina comarcal tiene su encaminador propio con dos salidas: el acceso MPLS del operador (principal) y un acceso a Internet de **otro proveedor**, que solo lleva el túnel de respaldo; mientras funciona el MPLS, el túnel no se usa. Hoy no hay salida directa a Internet desde las oficinas | `src/data/opo/op2-m2.ts:30`, `src/data/opo/op2-m4.ts:161`, `src/data/opo/op2-m5.ts:213`, `src/data/opo/supuestos/op2s2.ts:119` |
| Direcciones públicas de los accesos de respaldo: `198.51.100.31`, `198.51.100.32` y `198.51.100.33`, una por oficina. `198.51.100.31` es la de la primera oficina, `10.20.8.0/24`; `198.51.100.32`, la de la oficina `10.20.9.0/24`; `198.51.100.33` no tiene red asignada | `src/data/opo/op2-m2.ts:30`, `src/data/opo/op2-m2.ts:228`, `src/data/opo/op2-m5.ts:213`, `src/data/opo/supuestos/op2s1.ts:114`, `src/data/opo/supuestos/op2s2.ts:119` |
| Oficinas con red fija: `10.20.8.0/24` (`opl1a`) y `10.20.9.0/24` (`op3s2`, puerta `10.20.9.1`); las lecciones y los laboratorios del bloque solo usan esas dos | `src/data/opo/op2-m2.ts:30`, `src/data/opo/op2-m4.ts:161`, `src/data/opo/labs-op2.ts:54`, `src/data/opo/supuestos/op2s2.ts:145` |
| Ficha de diseño de la WAN de las oficinas (dato de `op2s2`, rotulado en el propio expediente como «datos de este caso»): rutas con el PE por **eBGP** en cada sede; VPN **por ruta** con selectores `0.0.0.0/0` ↔ `0.0.0.0/0` y **clave precompartida**; rutas estáticas de respaldo por la interfaz del túnel en los dos extremos; el túnel arranca cuando cae la sesión eBGP y se queda arriba hasta que alguien lo baja; en la sede, la interfaz del túnel de la oficina `10.20.9.0/24` se llama `tun-32` (nombres de interfaz ilustrativos) | `src/data/opo/supuestos/op2s2.ts:118`, `src/data/opo/supuestos/op2s2.ts:120`, `src/data/opo/supuestos/op2s2.ts:121`, `src/data/opo/supuestos/op2s2.ts:122`, `src/data/opo/supuestos/op2s2.ts:128` |
| Distancias administrativas en la escala del fabricante de los encaminadores, iguales a los valores por defecto de Cisco de `op1m4`: eBGP 20, estática 1. La estática de respaldo de la sede hacia `10.20.9.0/24` (por `tun-32`) va con **250**; la de la oficina hacia `10.20.0.0/16` quedó con 1 tras rehacerla y se sube por encima de 20 (250 como ejemplo). Con la estática flotante de 130 hacia Valdecierzo (§6) no choca: cada una está por encima del protocolo al que respalda (OSPF 110, eBGP 20) | `src/data/opo/supuestos/op2s2.ts:480`, `src/data/opo/supuestos/op2s2.ts:482`, `src/data/opo/supuestos/op2s2.ts:490`, `src/data/opo/supuestos/op2s2.ts:809`, `src/data/opo/supuestos/op2s2.ts:858`, `src/data/opo/op1-m4.ts:115` |
| Perfil IKEv2 «OFICINAS» del encaminador central, endurecido **hace dos meses**: SA IKE con `ENCR_AES_GCM_16` o `ENCR_AES_CBC` de 256 bits, `PRF_HMAC_SHA2_256` o `_512`, `AUTH_HMAC_SHA2_256_128` (solo con CBC) y grupos 19 y 14; SA hija con ESP `ENCR_AES_GCM_16` o CBC con `AUTH_HMAC_SHA2_256_128`. Las oficinas `198.51.100.31` y `.33` se actualizaron y probaron entonces; la `.32` quedó pendiente con el perfil «oficina-v1», importado de IKEv1 (3DES, SHA-1, grupo 2), hasta el martes de la avería, en que pasa a «oficina-v2» (AES-GCM-16, `PRF_HMAC_SHA2_256`, grupos 19 y 14) | `src/data/opo/supuestos/op2s2.ts:308`–`318`, `src/data/opo/supuestos/op2s2.ts:334`, `src/data/opo/supuestos/op2s2.ts:335`, `src/data/opo/supuestos/op2s2.ts:352`, `src/data/opo/supuestos/op2s2.ts:619` |
| Acceso de respaldo de la oficina `10.20.9.0/24` desde el **lunes de la semana anterior** a la avería (dato del proveedor, no de una norma): equipo del proveedor con NAT y cortafuegos básico, que tiene la pública `198.51.100.32` y la red interna `192.168.1.0/24` (`192.168.1.1` el equipo, `192.168.1.2` fija el encaminador de la oficina, interfaz `inet0`); el NAT puede cambiar el puerto de origen; entradas UDP que caducan a los 60 s; filtro de salida «paso de IPsec» (UDP 500 y protocolo 50), DNS, web y eco ICMP, y desde la avería también UDP 4500; MTU 1500. El cambio se dio por bueno con un *ping* a `203.0.113.10`, sin probar el túnel | `src/data/opo/supuestos/op2s2.ts:200`, `src/data/opo/supuestos/op2s2.ts:216`, `src/data/opo/supuestos/op2s2.ts:217`, `src/data/opo/supuestos/op2s2.ts:231`–`235`, `src/data/opo/supuestos/op2s2.ts:253` |
| Entre el encaminador central y el CPD está el cortafuegos de la sede (dato de `op2s2`); su regla 14 «ICMP hacia el CPD: solo eco» tiraba los ICMP tipo 3, código 4, y desde la avería los deja pasar hacia el CPD. Choca con `op4s2`: ver §9, punto 49 | `src/data/opo/supuestos/op2s2.ts:123`, `src/data/opo/supuestos/op2s2.ts:437`–`442`, `src/data/opo/supuestos/op2s2.ts:704` |
| La oficina `10.20.9.0/24` tiene unas veinte personas atendiendo al público; puesto de ejemplo `10.20.9.57` (dato de ejercicio, ya en §7c) | `src/data/opo/supuestos/op2s2.ts:105`, `src/data/opo/supuestos/op2s2.ts:387` |
| El Consorcio pidió al operador de la WAN una **segunda fibra por otro trazado** para esa oficina; el presupuesto sigue pendiente (propuesta sin aprobar) | `src/data/opo/supuestos/op2s2.ts:455`, `src/data/opo/sections.ts:73` |

### La avería del túnel de respaldo (`op2s2`, un martes y el miércoles siguiente, sin fecha)

| Cuándo | Hecho | Fuente |
|---|---|---|
| Martes 09:14:04 | Una excavadora de unas obras municipales corta la fibra del operador: cae el acceso MPLS de la oficina `10.20.9.0/24` y su sesión eBGP; las demás sedes no se ven afectadas. El túnel intenta arrancar cada 30 s (valor configurado), pero su dirección local `198.51.100.32` ya no existe en el encaminador | `src/data/opo/supuestos/op2s2.ts:90`, `src/data/opo/supuestos/op2s2.ts:172`–`179` |
| 09:25 / 09:31 / 09:40 | Llama la oficina / aviso del operador (reparación estimada hacia las 17:00) / la guardia empieza a revisar | `src/data/opo/supuestos/op2s2.ts:96`, `src/data/opo/supuestos/op2s2.ts:85`, `src/data/opo/supuestos/op2s2.ts:105` |
| 10:05 – 10:20 | La guardia pone `192.168.1.2` como dirección local; el Consorcio pide UDP 4500 y el proveedor lo abre a las 10:20. La sede rechaza IKE_SA_INIT por falta de propuesta aceptable (la ve en `198.51.100.32:61702`) | `src/data/opo/supuestos/op2s2.ts:251`–`253`, `src/data/opo/supuestos/op2s2.ts:268`–`273`, `src/data/opo/supuestos/op2s2.ts:287`–`294` |
| 10:48:02 – 10:48:04 | Perfil «oficina-v2»; IKE_SA_INIT por el 500, IKE_AUTH y ESP por el 4500; SA hija establecida. La oficina estuvo **94 minutos** sin camino hacia la sede | `src/data/opo/supuestos/op2s2.ts:352`–`362`, `src/data/opo/supuestos/op2s2.ts:837` |
| 11:05 – 11:50 | Descargas colgadas: el encaminador central descarta los paquetes de 1500 con DF y la regla 14 tira sus 1284 ICMP; a las 11:50 se permiten esos ICMP hacia el CPD y se ajusta el MSS a 1395 en las dos interfaces del túnel | `src/data/opo/supuestos/op2s2.ts:374`, `src/data/opo/supuestos/op2s2.ts:415`–`423`, `src/data/opo/supuestos/op2s2.ts:704` |
| 17:02 / 17:06:30 | Empalme terminado / la sede vuelve a aprender `10.20.9.0/24` del PE y deja la estática de 250; la oficina sigue en la estática de distancia 1 | `src/data/opo/supuestos/op2s2.ts:455`, `src/data/opo/supuestos/op2s2.ts:482`–`486` |
| Miércoles 08:50 – 08:56:30 | «Nos oyen a trozos»: tras **950 minutos** de ida por el túnel y vuelta por el MPLS, se sube la distancia de la estática de la oficina y los dos sentidos vuelven al MPLS | `src/data/opo/supuestos/op2s2.ts:467`, `src/data/opo/supuestos/op2s2.ts:488`–`493`, `src/data/opo/supuestos/op2s2.ts:809`, `src/data/opo/supuestos/op2s2.ts:849` |

Datos del supuesto, no del Consorcio: el puerto 61702 del NAT, los SPI `0xc1a4e2b7` y `0x5d0e9f13`, los contadores
(1284, 37, 2 913 448, 1 206) y el puesto `10.20.9.57` (`src/data/opo/supuestos/op2s2.ts:287`, `src/data/opo/supuestos/op2s2.ts:416`, `src/data/opo/supuestos/op2s2.ts:421`, `src/data/opo/supuestos/op2s2.ts:361`,
`src/data/opo/supuestos/op2s2.ts:362`, `src/data/opo/supuestos/op2s2.ts:507`, `src/data/opo/supuestos/op2s2.ts:508`).

### Teletrabajo y VPN del personal (`op2s1`)

| Hecho | Fuente |
|---|---|
| La Gerencia aprueba el teletrabajo: **150 personas** autorizadas y hasta **90 conectadas a la vez** en la hora punta, con portátiles del Consorcio, miembros del dominio, gestionados y con el disco cifrado; algunas se conectan desde hoteles y estaciones | `src/data/opo/supuestos/op2s1.ts:90` |
| La VPN del personal es aparte de la **VPN de administración**, que sigue como está; esta tiene una entrada propia en `203.0.113.10` que el supuesto no detalla (puerto y equipo sin fijar) | `src/data/opo/supuestos/op2s1.ts:95`, `src/data/opo/supuestos/op2s1.ts:116` |
| Qué recibe `203.0.113.10`: TCP 443 a la VIP `10.20.72.70:443`; UDP 500 y 4500, el propio encaminador central (túneles de las tres oficinas); el puerto del correo, a su servidor; la entrada de la VPN de administración; el resto, descartado. **TCP 4500 no está abierto.** Los puestos de la sede salen con PAT por esa misma dirección | `src/data/opo/supuestos/op2s1.ts:113`–`117`, `src/data/opo/supuestos/op2s1.ts:120` |
| Ficha del encaminador central (valor del fabricante, sin marca): túneles entre sedes y de acceso remoto en la misma dirección y puertos, con perfiles separados; mientras atiende IKE no puede reenviar UDP 500 y 4500; EAP con RADIUS externo; entrega dirección interna y DNS; hasta **200 túneles** y **400 Mbit/s** de IPsec; encapsulación TCP (RFC 9329) en TCP 4500, desactivada de fábrica | `src/data/opo/supuestos/op2s1.ts:128`, `src/data/opo/supuestos/op2s1.ts:133`–`136` |
| Acceso a Internet de la sede: **300 Mbit/s simétricos**, un solo operador. Hora punta medida sin el teletrabajo: 120 Mbit/s de bajada y 60 de subida. Consumos por persona (0,5 Mbit/s internos y 1,5 de Internet) supuestos para el diseño | `src/data/opo/supuestos/op2s1.ts:146`, `src/data/opo/supuestos/op2s1.ts:151`–`155` |
| Plan de direccionamiento: según el Servicio, de `10.20.54.0` a `10.20.71.255` no hay nada asignado. No choca con nada del canon (se comprobó contra §3, §7c, §7d y todo `src/data/opo`) | `src/data/opo/supuestos/op2s1.ts:194` |
| Diseño decidido: la VPN del personal termina en el encaminador central con un perfil propio (IKEv2 con EAP; el encaminador se presenta con su certificado), sin equipo nuevo ni puerto nuevo; el encaminador pasa la autenticación al RADIUS `10.20.72.60` con una política propia del teletrabajo (contraseña del dominio y segundo factor en otro dispositivo); túnel completo; conjunto de direcciones **`10.20.64.0/24`**, que el encaminador central anuncia al resto de la red; DNS DC1 y DC2; MSS rebajado a 1387 como mucho; la encapsulación TCP queda fuera por ahora, anotada | `src/data/opo/supuestos/op2s1.ts:280`, `src/data/opo/supuestos/op2s1.ts:339`, `src/data/opo/supuestos/op2s1.ts:421`, `src/data/opo/supuestos/op2s1.ts:504` |
| Con el diseño, en la hora punta: 255 Mbit/s de bajada (85 %) y 240 de subida (80 %); el encaminador cifra 180 de sus 400 Mbit/s y lleva 93 túneles de 200 si los de las oficinas estuvieran arriba | `src/data/opo/supuestos/op2s1.ts:421`, `src/data/opo/supuestos/op2s1.ts:492` |
| Piloto de una semana con tres portátiles: A en una línea de MTU 1500, sin incidencias; B en una de 1492 (dato del operador de esa persona), subidas grandes colgadas; C en la wifi de un hotel que bloquea UDP | `src/data/opo/supuestos/op2s1.ts:222`–`224`, `src/data/opo/supuestos/op2s1.ts:227` |
| Conexión de ejemplo del piloto (datos del supuesto): `p0142` desde `192.0.2.150`, dirección interna `10.20.64.37`; el reloj del encaminador central iba **220 s atrasado** respecto a la hora del dominio, y se corrige haciendo que tome la hora de NTP1 y NTP2, como los demás equipos fuera del dominio (§7c) | `src/data/opo/supuestos/op2s1.ts:240`–`243`, `src/data/opo/supuestos/op2s1.ts:249`–`252`, `src/data/opo/supuestos/op2s1.ts:600`, `src/data/opo/supuestos/op2s1.ts:609` |

### Sede, CPD y gestión (lecciones)

| Hecho | Fuente |
|---|---|
| Núcleo colapsado en la sede: conmutadores de planta de capa 2 y **DIST1 y DIST2**, de capa 3, que encaminan entre las VLAN y hacen de núcleo. El CPD está en una sala del mismo edificio; cómo se une con DIST1 y DIST2 no está fijado | `src/data/opo/op2-m1.ts:48` |
| La red de gestión es la VLAN 99 de la sede, dentro de banda; el Consorcio no tiene red de gestión fuera de banda ni bastión fijados | `src/data/opo/op2-m1.ts:163`, `src/data/opo/op2-m3.ts:252` |
| El Consorcio no tiene SD-WAN, ni VPLS/EVPN, ni CPD de respaldo: lo que los aplica al Consorcio va como «supuesto» u «otra red» | `src/data/opo/op2-m1.ts:110`, `src/data/opo/op2-m4.ts:161`, `src/data/opo/op2-m5.ts:209` |
| El canon no dice si el Consorcio está conectado a la Red SARA; la lección solo razona qué prevé la NTI para una entidad local | `src/data/opo/op2-m5.ts:292` |

### Jefe de sección

- Jefe de `op2`: nombre en clave TÚNEL APAGADO, adversario EL RESPALDO QUE NADIE PROBÓ: una excavadora corta la fibra del operador, una oficina se queda sola y el túnel no levanta; a la vez, el teletrabajo tiene que aguantar desde el primer día (`src/data/opo/sections.ts:68`, `src/data/opo/sections.ts:69`, `src/data/opo/sections.ts:71`). Es la historia de `op2s2` más la de `op2s1`.
- Al cerrar: el túnel negocia a la primera, el tráfico vuelve por el MPLS al repararse la fibra y cada persona que teletrabaja entra con su segundo factor; en la libreta del técnico del operador, «el cliente pidió una segunda fibra por otro trazado; presupuesto pendiente» (`src/data/opo/sections.ts:73`), como en el aviso de `op2s2`.

## 7f. Identidad corporativa (bloque op5)

Hechos que fija el bloque 5, «Identidad corporativa» (`op5m1`–`op5m5`, `opl5a`–`opl5c`, supuestos `op5s1` y `op5s2`, jefe
de sección). El controlador fijó las filas de «Directorio», «Aplicación de nóminas» y «Nube» el 2026-11-29, **antes de
escribir**, para que las piezas no se contradigan. Revisión de 2026-11-29 sobre la rama `opo-op5-identidad` (commit
`d57d226a`): se añadió la columna «Fuente» con las citas `ruta:línea` y las filas de los hechos de escenario que
introducen las piezas, marcadas como **hecho del Consorcio** o **dato del supuesto**. Como en §7d y §7e, solo se citan líneas
visibles (lecciones, documentos del expediente, contextos, `carry`, opciones y explicaciones), no los comentarios de
cabecera. Lo que aún no encaja está en §9, puntos 99 a 121. Ya estaban fijados y no se tocan: el dominio
`ad.arcedo.example`, DC1 `10.20.72.11` (emulador de PDC) y DC2 `10.20.72.12` (§7c), el RADIUS `10.20.72.60` (§7c), la
política del teletrabajo (contraseña del dominio y segundo factor en otro dispositivo, §7e), la cuenta `adm-reg` y la VPN
de administración (§7b, `op6s2`) y el correo propio `correo.arcedo.example` con reenvío de puertos (§7c). Todo lo de
Active Directory y Entra ID es comportamiento del fabricante y va rotulado «valor del fabricante: Microsoft».

### Directorio (decisión del controlador)

| Hecho | Nota | Fuente |
|---|---|---|
| Un bosque con un solo dominio, `ad.arcedo.example`; nombre NetBIOS `ARCEDO`; DN base `DC=ad,DC=arcedo,DC=example` | Sin dominios hijos ni confianzas con otras organizaciones: lo contrario es «supuesto» | `src/data/opo/op5-m2.ts:49`, `src/data/opo/op5-m2.ts:313`, `src/data/opo/op5-m1.ts:65`, `src/data/opo/op5-cards.ts:68`, `src/data/opo/supuestos/op5s1.ts:138` |
| DC1 tiene los cinco roles FSMO; DC1 y DC2 son los dos catálogo global y servidores DNS (§7c) | Mover un rol a DC2 solo como «supuesto» o como paso de un supuesto | `src/data/opo/op5-m2.ts:108`–`112`, `src/data/opo/op5-m2.ts:117`, `src/data/opo/op5-m2.ts:121`, `src/data/opo/op5-m2.ts:141`, `src/data/opo/op5-cards.ts:16`, `src/data/opo/supuestos/op5s1.ts:139`, `src/data/opo/supuestos/op5s2.ts:135` |
| Un solo sitio de Active Directory (la sede con su CPD). Las oficinas comarcales y Valdecierzo no tienen controlador: autentican contra DC1 y DC2 a través de la WAN | | `src/data/opo/op5-m2.ts:97`, `src/data/opo/op5-cards.ts:69`, `src/data/opo/supuestos/op5s1.ts:139` |
| Árbol de OU bajo el DN base: `OU=Personal` (con `OU=Sede` y `OU=Oficinas`), `OU=Equipos` (con `OU=Puestos` y `OU=Servidores`), `OU=Cuentas de servicio`, `OU=Administracion` (sin tilde en el DN) y `OU=Grupos` | Ejemplo de DN: `CN=Ana Ruiz,OU=Sede,OU=Personal,DC=ad,DC=arcedo,DC=example` (persona de ejercicio, sin cargo) | `src/data/opo/op5-m1.ts:71`–`86`, `src/data/opo/op5-m2.ts:54`–`63`, `src/data/opo/op5-cards.ts:67`, `src/data/opo/supuestos/op5s1.ts:154`–`158` |
| Cuentas personales: `sAMAccountName` `nombre.apellido` y UPN `nombre.apellido@arcedo.example` (sufijo UPN alternativo `arcedo.example`, igual que el correo) | Choca con el usuario `p0142` de `op2s1` (§9, punto 104) | `src/data/opo/op5-m1.ts:239`, `src/data/opo/op5-m2.ts:168`, `src/data/opo/op5-m2.ts:174`, `src/data/opo/op5-m4.ts:50`, `src/data/opo/supuestos/op5s1.ts:142`, `src/data/opo/supuestos/op5s2.ts:91` |
| Cuentas de administración separadas, `adm-<nombre>`, en `OU=Administracion`; cuentas de servicio `svc-<aplicación>` en `OU=Cuentas de servicio` | `adm-reg` (§7b) no sigue `adm-<nombre>`, está desactivada desde `op6s2` y ya no se pone como ejemplo de la convención (§9, punto 105, resuelto) | `src/data/opo/op5-m1.ts:80`–`81`, `src/data/opo/op5-m2.ts:61`–`62`, `src/data/opo/op5-m3.ts:232`, `src/data/opo/supuestos/op5s1.ts:143`, `src/data/opo/supuestos/op5s1.ts:144` |
| Grupos con la estrategia AGDLP: globales `GG-<área>` (personas), de dominio local `DL-<recurso>-<permiso>` (permisos) | Ejemplo: `GG-Nominas` miembro de `DL-NOM-Lectura`. AGDLP va rotulada como práctica habitual, no término de Microsoft | `src/data/opo/op5-m2.ts:207`, `src/data/opo/op5-m5.ts:250`, `src/data/opo/labs-op5.ts:148`, `src/data/opo/op5-cards.ts:74` |
| Directiva de contraseñas y bloqueo del dominio (dato del Consorcio, no el valor por defecto): longitud mínima **12**, historial **24**, umbral de bloqueo **10** intentos fallidos, duración del bloqueo **15 min**, restablecer el contador tras **15 min**. Las cuentas `adm-*` tienen una PSO con longitud mínima **15**. La caducidad periódica no está fijada | Las piezas que comparen con el valor por defecto de Microsoft lo rotulan (7 / 24 / 0 / sin definir, documentación archivada). A qué se asigna la PSO (cuentas o grupo global) no está fijado | `src/data/opo/op5-m2.ts:271`–`278`, `src/data/opo/op5-m2.ts:293`, `src/data/opo/op5-m5.ts:27`, `src/data/opo/op5-m5.ts:101`, `src/data/opo/op5-m4.ts:136`, `src/data/opo/op5-cards.ts:20`, `src/data/opo/supuestos/op5s1.ts:145`, `src/data/opo/supuestos/op5s2.ts:126`–`130` |
| Los DC tienen certificado de servidor emitido por una **CA interna** del Consorcio (raíz propia, sin nombre de equipo fijado), y por tanto aceptan LDAPS en 636 | Quién emite `registro.ad.arcedo.example` sigue abierto (§9, punto 44). «Raíz propia»: sin cita en las piezas (`op5s2` habla de «la raíz de la CA interna», `src/data/opo/supuestos/op5s2.ts:615`) | `src/data/opo/op5-m1.ts:314`, `src/data/opo/op5-m2.ts:160`, `src/data/opo/op5-m3.ts:179`, `src/data/opo/labs-op5.ts:191`, `src/data/opo/op5-cards.ts:93`, `src/data/opo/supuestos/op5s2.ts:335` |
| Qué versión de Windows Server ejecutan DC1 y DC2, con qué nivel funcional, qué GPO están vinculadas y la directiva Kerberos del dominio: **no fijados**. `op5m3` trabaja con el supuesto de que el dominio conserva los valores Kerberos por defecto de Windows | Hecho del Consorcio (hueco declarado) | `src/data/opo/op5-m2.ts:245`, `src/data/opo/op5-m2.ts:317`, `src/data/opo/op5-m3.ts:124`, `src/data/opo/op5-m3.ts:194` |
| La convención `nombre.apellido` no tiene regla para nombres de más de 20 caracteres (límite de `sAMAccountName`, valor del fabricante); el ejemplo es la persona de ejercicio **María Fernández-Castellanos** (`maria.fernandez-castellanos`, 27 caracteres) | Hecho del Consorcio (decisión pendiente) con persona de ejercicio | `src/data/opo/op5-m2.ts:179`, `src/data/opo/op5-m2.ts:188` |
| Personas de ejercicio del bloque, sin cargo: **Ana Ruiz** (`ana.ruiz`, `OU=Sede`; la del canon), **Pablo Sanz** (`pablo.sanz`, `CN=Pablo Sanz,OU=Sede,...`), **Marta Gil** (`marta.gil`, de una oficina comarcal) y **María Fernández-Castellanos** (solo en el check de `op5m2`). Ninguna es hecho del Consorcio | Personas de ejercicio | `src/data/opo/op5-m1.ts:74`, `src/data/opo/op5-m3.ts:29`, `src/data/opo/supuestos/op5s2.ts:85`–`87`, `src/data/opo/supuestos/op5s2.ts:91`, `src/data/opo/supuestos/op5s2.ts:320`, `src/data/opo/op5-m2.ts:179` |
| Ana Ruiz usa un puesto de la VLAN 10 de la sede; en `opl5a`, el puesto `10.20.10.157` (dato de ejercicio ya usado en `op3m5`, §7c) contra DC1 | Dato de ejercicio | `src/data/opo/op5-m3.ts:29`, `src/data/opo/labs-op5.ts:55` |
| Defensas del dominio (modelo de acceso empresarial, estación privilegiada, Windows LAPS con copia en AD, Protected Users para las `adm-*`, gMSA/dMSA para las `svc-*`, restablecer `krbtgt`): **propuesta** de la lección, no hecho del canon | Propuesta | `src/data/opo/op5-m3.ts:232`, `src/data/opo/op5-m3.ts:238`–`243` |

### Aplicación de nóminas (`op5s2`)

| Hecho | Nota | Fuente |
|---|---|---|
| `NOM-APP`, servidor de la aplicación de gestión de nóminas (sistema MEDIA, §7b), en `10.20.72.14`, CPD; la mantiene la empresa contratada de nóminas (§7b) | Dirección libre comprobada el 2026-11-29. Hecho del Consorcio | `src/data/opo/op5-m1.ts:27`, `src/data/opo/op5-m1.ts:368`, `src/data/opo/supuestos/op5s2.ts:96`, `src/data/opo/supuestos/op5s2.ts:113` |
| La aplicación valida a las personas contra el directorio por LDAP: se conecta con la cuenta `svc-nominas`, busca a la persona y repite el bind con sus credenciales | Hecho del Consorcio. La secuencia de `op5m1` (StartTLS, UPN, `sizeLimit` 2) es un **ejemplo de cómo debe hacerse**, no la configuración real | `src/data/opo/op5-m1.ts:27`, `src/data/opo/op5-m1.ts:351`, `src/data/opo/labs-op5.ts:189`–`191`, `src/data/opo/supuestos/op5s2.ts:113` |
| Configuración actual de NOM-APP en `nomina.conf`: `ldap://10.20.72.11:389`, sin cifrado, bind simple, solo DC1, base `OU=Personal`, ámbito `sub`, filtro `(sAMAccountName=%u)`, contraseña de `svc-nominas` escrita en el archivo. Los eventos 2887/2889 de DC1 solo muestran a NOM-APP como cliente con binds simples en claro | Dato del supuesto `op5s2` | `src/data/opo/supuestos/op5s2.ts:269`–`277`, `src/data/opo/supuestos/op5s2.ts:291`–`302`, `src/data/opo/supuestos/op5s2.ts:316`–`321`, `src/data/opo/supuestos/op5s2.ts:336` |
| Procesos de NOM-APP que usan `svc-nominas`: `nom-web` (valida a las personas), `nom-sync` (altas y bajas), `nom-avisos` (avisos de recibos) y `nom-informes` (informes programados), que leen la contraseña de `nomina.conf` al arrancar; y la tarea mensual `nom-cierre` (último día hábil), con la contraseña en su propio script. Los tres intermedios arrancaron el viernes anterior a las 19:10 y reintentan el bind cada 120 s mientras falle | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:233`–`237`, `src/data/opo/supuestos/op5s2.ts:242` |
| `svc-nominas` es miembro de **Domain Admins** desde la instalación de NOM-APP («la empresa lo pide para que la sincronización no falle por permisos»), aunque la aplicación solo busca y lee en `OU=Personal` y solo la usa desde `10.20.72.14`. La corrección sale de Domain Admins | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:352`–`354`, `src/data/opo/supuestos/op5s2.ts:565` |
| Contrato de mantenimiento de la aplicación de nóminas (cláusulas del caso, «no de una norma»): el Servicio administra el directorio y sus cuentas, incluidas las de servicio, y vigila los DC; la empresa mantiene la aplicación, su configuración y la documentación de sus componentes (lista de procesos, tareas y scripts por credencial), hace los cambios en la ventana acordada y avisa en el día de la salida de quien conozca credenciales; la Unidad de Seguridad revisa los procedimientos | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:370`–`374`, `src/data/opo/supuestos/op5s2.ts:377` |
| La avería, un **jueves sin fecha**: 07:30 el Servicio restablece la contraseña de `svc-nominas` (un técnico de la empresa que la conocía dejó el proyecto), se la dicta por teléfono a la empresa y esta solo reinicia `nom-web`; fallos cada 40 s entre los tres procesos; bloqueos 07:36:20 y 07:57:40, desbloqueos 07:51:20 y 08:12:40; 380 s del desbloqueo al nuevo bloqueo; jornada desde las 08:00; contención 08:31 (reinicio), 08:33 (desbloqueo), 08:34 (primera persona dentro). Con la cuenta bloqueada, los binds se rechazan sin contar como fallos (observado en el registro de DC1, no regla del fabricante) | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:104`–`107`, `src/data/opo/supuestos/op5s2.ts:149`–`158`, `src/data/opo/supuestos/op5s2.ts:191`–`211`, `src/data/opo/supuestos/op5s2.ts:215`, `src/data/opo/supuestos/op5s2.ts:389`, `src/data/opo/supuestos/op5s2.ts:486` |
| La Unidad de Seguridad exigirá en DC1 y DC2, «dentro de un mes», la firma LDAP (Require signing) y el enlace de canal en Always (`LdapEnforceChannelBinding` = 2). Que hoy DC1 no los exija es coherente con no fijar su versión (§9, punto 113) | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:316`, `src/data/opo/supuestos/op5s2.ts:334` |
| La sede tiene una «unidad de personal» de cinco personas que valida las incidencias del mes en nóminas | Dato del supuesto | `src/data/opo/supuestos/op5s2.ts:88` |

### Nube (`op5s1`, siempre «supuesto»)

| Hecho | Nota | Fuente |
|---|---|---|
| El Consorcio **no** tiene hoy inquilino de Microsoft Entra ID ni correo en la nube. `op5s1` es el estudio de esa migración y las lecciones que pongan ejemplos en Entra ID dicen «supuesto» | Hecho del Consorcio | `src/data/opo/op5-m4.ts:29`, `src/data/opo/op5-m4.ts:50`, `src/data/opo/op5-m5.ts:289`, `src/data/opo/op5-cards.ts:95`, `src/data/opo/supuestos/op5s1.ts:95`, `src/data/opo/supuestos/op5s1.ts:141` |
| Si el supuesto necesita servidor de sincronización: `SYNC1`, `10.20.72.13`, CPD | Dirección libre comprobada el 2026-11-29; solo dentro de `op5s1`. Ahí, el Servicio «ya ha reservado» `SYNC1`, sin nada instalado | `src/data/opo/supuestos/op5s1.ts:106`, `src/data/opo/supuestos/op5s1.ts:141`, `src/data/opo/supuestos/op5s1.ts:382` |
| No hay AD FS ni ningún otro servidor de federación | Hecho del Consorcio (lo dice la ficha de `op5s1`) | `src/data/opo/supuestos/op5s1.ts:140` |
| Recuento de cuentas de usuario por OU: `OU=Sede` **214**, `OU=Oficinas` **131** (las tres oficinas), `OU=Cuentas de servicio` **18**, `OU=Administracion` **7**; se sincronizarían 345 y quedarían fuera 25 | Dato del supuesto («son datos de este supuesto») | `src/data/opo/supuestos/op5s1.ts:133`, `src/data/opo/supuestos/op5s1.ts:154`–`157`, `src/data/opo/supuestos/op5s1.ts:424`–`428` |
| **Siete técnicos** en el Servicio de Informática y Comunicaciones, con las siete cuentas `adm-*` de `OU=Administracion`; administrarían el inquilino también desde casa | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:157`, `src/data/opo/supuestos/op5s1.ts:228`, `src/data/opo/supuestos/op5s1.ts:266` |
| Algunas personas de las oficinas usan aún un **programa de correo antiguo** que solo pide usuario y contraseña (autenticación heredada) | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:229`, `src/data/opo/supuestos/op5s1.ts:560` |
| Propuesta inicial del Servicio para el segundo factor: SMS para todos | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:227` |
| Propuesta inicial del Servicio: los siete técnicos con Global Administrator permanente en su cuenta personal. Diseño resultante: dos cuentas de emergencia solo en la nube (`*.onmicrosoft.com`, Global Administrator activo permanente, método sin contraseña resistente al *phishing*) y dos técnicos con Global Administrator **elegible** en PIM, cada uno con una cuenta de administración solo en la nube (sin nombre fijado); el resto, roles concretos elegibles | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:266`, `src/data/opo/supuestos/op5s1.ts:626`, `src/data/opo/supuestos/op5s1.ts:632` |
| La Unidad de Seguridad determina para el servicio de correo y ofimática en la nube la categoría **MEDIA**: C, I y A en MEDIO, T en BAJO (D sin valorar) | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:296` |
| Diseño del supuesto: PHS; Cloud Sync con su agente en `SYNC1` y salida hacia Microsoft prevista en el cortafuegos de salida; se sincronizan solo `OU=Sede` y `OU=Oficinas`; `arcedo.example` como dominio personalizado verificado con TXT en la zona del proveedor, sin tocar el MX; MFA para todos (Authenticator con coincidencia de número; resistentes al *phishing* para quien administra; SMS solo como excepción); directivas de acceso condicional en solo informe primero (bloquear autenticación heredada, MFA para todos, intensidad resistente para administración) | Dato del supuesto | `src/data/opo/supuestos/op5s1.ts:318`, `src/data/opo/supuestos/op5s1.ts:382`, `src/data/opo/supuestos/op5s1.ts:459`, `src/data/opo/supuestos/op5s1.ts:527` |
| El umbral del bloqueo del dominio (10) y el del bloqueo inteligente de Entra (10 por defecto): con **PTA**, Microsoft pide el de Entra por debajo (el del AD, al menos 2-3 veces mayor) y una duración de Entra más larga; con PHS la regla no se aplica. `op5m4` lo explica así y dice que `op5s1` (PHS) no la necesita; con PTA habría que bajar el de Entra a 5 o menos (§9, puntos 102 y 122, resueltos) | Supuesto de lección | `src/data/opo/op5-m4.ts:130`, `src/data/opo/op5-m4.ts:136` |

### Jefe de sección

- Jefe de `op5`: nombre en clave LLAVE MAESTRA, adversario LA CUENTA QUE NADIE DIO DE BAJA (`src/data/opo/sections.ts:125`, `src/data/opo/sections.ts:126`).
- Historia: «Un jueves» nadie puede entrar en la aplicación de nóminas y «una cuenta de servicio se bloquea una y otra vez», como en `op5s2`; a la vez, la Gerencia «estudia» llevar el correo a la nube «sin que cambie nada para nadie», como en el supuesto `op5s1` (`src/data/opo/sections.ts:128`). Antes decía «un lunes» y «el directorio se llena de cuentas bloqueadas» (§9, punto 99, resuelto).
- Al cerrar: NOM-APP consulta el directorio cifrado y con una cuenta de solo lectura, la contraseña de servicio cambia con un procedimiento, cada persona que administra entra con su cuenta `adm` y su segundo factor; en la revisión de accesos, «svc-antiguo-registro: último uso, hace catorce meses» (`src/data/opo/sections.ts:130`). `svc-antiguo-registro` es una cuenta nueva, solo aquí (§9, punto 100).

## 8. Datos que añaden los guiones de vídeo (borradores sin congelar, 2026-11-28, 2026-11-29, 2026-12-01 y 2026-12-02)

Lo que cada guion pone en pantalla o en una pregunta y ninguna lección fija. Comprobado contra los JSON de cada
carpeta; la fuente es una escena de `storyboard.json` (`s04-arp`) o un segmento de `narration.json` (`s04-01`).
Los cinco vídeos de `op1` se apuntaron el 2026-11-25; los 22 de los bloques op2, op3, op4 y op6 (`video/*-arcedo`
con lección `op2m*`, `op3m*`, `op4m*` y `op6m*`), el 2026-11-28, a partir del apartado «Para el registro §8» de su
ficha (`docs/superpowers/plans/fichas-redes/R06-…` a `R27-…`) corregido con sus «Revisiones aplicadas» y «Segunda
revisión» y, donde no coincidían, con el `narration.json` y el `storyboard.json` de ese día (la ficha se cita como
`R06`, `R07`…). Los cinco del bloque op5 (`video/*-arcedo` con lección `op5m*`), el 2026-11-29, del mismo modo a partir de
`R28` a `R32`; en ellos la fuente lleva además la línea del JSON (`narration.json:72`, `s03-01`). El de `op3m6`
(`video/gestion-arcedo`), el 2026-12-01, del mismo modo a partir de `R33` (`docs/superpowers/plans/fichas-redes/R33-op3m6.md`),
también con la línea del JSON. El 2026-12-02 se ampliaron siete guiones, de cápsula a principal (`campus-arcedo`,
`remoto-arcedo`, `dns-ad-arcedo`, `proxy-arcedo`, `gestion-arcedo`, `medidas-arcedo` y `ldap-arcedo`): sus entradas llevan los
datos nuevos y la numeración de escenas, segmentos y preguntas de ese día, comprobada contra sus JSON. El estado de las
preguntas sale del `tag` y del escenario del JSON; cuando la ficha dice otra cosa, la fila lo indica.
El estado sale del rótulo que lleva la escena: sin rótulo de ejemplo, el vídeo lo da como **hecho del Consorcio**;
con «ejemplo», «supuesto», «montaje de ejemplo» o «diseño de ejemplo», es **supuesto o ejemplo rotulado**; con
«otra red», **otra red, no el Consorcio**. No se listan los hechos de estándares (RFC, puertos de protocolo,
tamaños de cabecera), las imágenes rotuladas «imagen · no es el Consorcio» (la sala de mesas de 2,2 m, el coro,
el maletero…) ni lo que la lección ya trae, como el segundo CPD «a pocos kilómetros», que sigue siendo hipótesis.

### `video/trama-arcedo` (op1m1)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| `00:00:5e:00:53:19` | MAC del puesto `10.20.10.25`, destino de la respuesta ARP | Hecho del Consorcio en el vídeo | `video/trama-arcedo/storyboard.json` `s04-arp` |
| `10.20.72.10` dentro de «CPD · `10.20.72.0/21` · otra subred» | La lección saca el /21 de otro servidor (`10.20.77.200/21`); el vídeo mete en él al de expedientes | Hecho del Consorcio en el vídeo | `video/trama-arcedo/storyboard.json` `s04-arp` |
| «Red interna, sin traducción de direcciones (NAT)» | Entre el puesto de la sede y el servidor del CPD no hay NAT | Hecho del Consorcio en el vídeo | `video/trama-arcedo/storyboard.json` `s04-arp`; `video/trama-arcedo/narration.json` `s05-01` |

### `video/subredes-arcedo` (op1m2)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| `10.20.8.141/26` | Pasa de dato de ejercicio a «un teléfono IP de la oficina»; vuelve a verse dentro de `10.20.8.128/26` | Hecho del Consorcio en el vídeo | `video/subredes-arcedo/storyboard.json` `s02-prefijo`, `s05-vlsm` |
| `10.20.9.203/28` | Equipo de «otra oficina comarcal» (pregunta 1). Opciones `10.20.9.206` (correcta), `10.20.9.207`, `10.20.9.208` y `10.20.9.254` | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/subredes-arcedo/narration.json` `s04-01`; `video/subredes-arcedo/storyboard.json` `s04-p1` |
| `10.20.9.0/26` y `10.20.9.64/27` | Subredes ya asignadas en «otra oficina», a la que le falta una para 15 equipos de gestión (pregunta 2). Opciones `10.20.9.96/27` (correcta), `10.20.9.96/28`, `10.20.9.64/27` y `10.20.9.128/25` | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/subredes-arcedo/narration.json` `s06-01`; `video/subredes-arcedo/storyboard.json` `s06-p2` |
| `10.20.10.26`, puerto de origen 51514 | Segundo puesto de la sede, con el mismo puerto de origen que `10.20.10.25` | Hecho del Consorcio en el vídeo | `video/subredes-arcedo/storyboard.json` `s08-pat` |
| `198.51.100.80:443` | Destino en Internet de los dos puestos | Hecho del Consorcio en el vídeo (sin rótulo propio) | `video/subredes-arcedo/storyboard.json` `s08-pat` |
| `203.0.113.10:40001` y `203.0.113.10:40002` | Puertos traducidos por PAT para `10.20.10.25:51514` y `10.20.10.26:51514` | Supuesto o ejemplo rotulado (tabla «ejemplo») | `video/subredes-arcedo/storyboard.json` `s08-pat` |
| Dos puestos de la sede abren a la vez la misma web con el mismo puerto de origen | Supuesto de la pregunta 3, sin direcciones | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/subredes-arcedo/narration.json` `s09-01` |

### `video/vlan-arcedo` (op1m3)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| 60 equipos en un solo conmutador y una sola VLAN | «Una planta» de la pregunta 1; no dice de qué sede | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/vlan-arcedo/narration.json` `s03-01` |
| Troncal con nativa 10 en el extremo A y 20 en el B; un equipo de la VLAN 10 conectado en A | Pregunta 2 | Otra red, no el Consorcio | `video/vlan-arcedo/narration.json` `s05-01`; `video/vlan-arcedo/storyboard.json` `s05-p2` |
| Puesto de la VLAN de Usuarios con la dirección puesta a mano y la puerta de enlace en blanco | Pregunta 3, sin dirección concreta | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/vlan-arcedo/narration.json` `s07-01` |

### `video/rutas-arcedo` (op1m4)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| «Otro encaminador» con solo `10.20.8.0/22` por `core1` y `10.20.72.0/21` por `core2`, sin ruta por defecto; destino `10.20.7.200` | Pregunta 1. Los prefijos son los de las oficinas y el CPD, en un equipo que la lección no tiene | Supuesto o ejemplo rotulado («ejemplo · otro encaminador») | `video/rutas-arcedo/narration.json` `s03-01`; `video/rutas-arcedo/storyboard.json` `s03-p1` |
| Segundo camino de OSPF a `10.20.40.0/22` con coste 60 | Se compara con el de coste 25 de la lección | Supuesto o ejemplo rotulado («coste 60 · ejemplo») | `video/rutas-arcedo/storyboard.json` `s04-fuentes` |
| Rutas de OSPF con costes 40 y 90, una de RIP a 3 saltos y una estática | Las cuatro parejas de la pregunta 2, sin direcciones | Supuesto o ejemplo rotulado («ejemplo · otro encaminador») | `video/rutas-arcedo/narration.json` `s05-01`; `video/rutas-arcedo/storyboard.json` `s05-p2` |
| Distancia 50 en la estática de respaldo hacia `10.20.40.0/22`, con los dos enlaces en servicio | Pregunta 3; la de la lección es 130 | Supuesto o ejemplo rotulado («supuesto, no es la configuración del Consorcio») | `video/rutas-arcedo/narration.json` `s07-01`; `video/rutas-arcedo/storyboard.json` `s07-p3` |
| Cinco encaminadores y tres áreas sin nombre; la del centro es el área 0 | Dibujo de OSPF; en la lección las áreas son solo un deseo | Supuesto o ejemplo rotulado («áreas · diseño de ejemplo») | `video/rutas-arcedo/storyboard.json` `s08-ospf` |
| Sesión de BGP entre el Consorcio y su operador | La voz lo dice en condicional («el que usaría») | Supuesto o ejemplo rotulado («el Consorcio y su operador · supuesto») | `video/rutas-arcedo/storyboard.json` `s09-bgp`; `video/rutas-arcedo/narration.json` `s09-02` |
| AS 64500, AS 64501 y AS 64502 | Lista de sistemas autónomos de un anuncio de BGP. El Consorcio sigue sin número de AS | Supuesto o ejemplo rotulado («números de AS de documentación») | `video/rutas-arcedo/storyboard.json` `s09-bgp` |
| Empresa con OSPF en cuatro áreas, una de ellas el área 0 | Pregunta 4 | Otra red, no el Consorcio | `video/rutas-arcedo/narration.json` `s10-01`; `video/rutas-arcedo/storyboard.json` `s10-p4` |
| VRRP en Servidores (`10.20.20.0/24`): IP virtual `10.20.20.1`, MAC virtual `00-00-5E-00-01-14`, VRID 20, direcciones propias `10.20.20.2` y `10.20.20.3` | En la lección `10.20.20.1` es la puerta de enlace de la VLAN 20, sin VRRP; el montaje la convierte en virtual | Supuesto o ejemplo rotulado («montaje de ejemplo · no es la configuración actual del Consorcio») | `video/rutas-arcedo/storyboard.json` `s11-vrrp` |
| A activo con prioridad 120 y B de respaldo con 100 | Los valores del ejercicio de la lección (`src/data/opo/op1-m4.ts:302`), puestos ahora en la subred de Servidores | Supuesto o ejemplo rotulado (mismo montaje) | `video/rutas-arcedo/storyboard.json` `s11-vrrp` |
| Subred con dos encaminadores de fabricantes distintos | Pregunta 5; el enunciado no dice de quién es la red | Otra red, no el Consorcio (lo dice solo el rótulo de la escena) | `video/rutas-arcedo/narration.json` `s12-01`; `video/rutas-arcedo/storyboard.json` `s12-p5` |

### `video/wan-wifi-arcedo` (op1m5)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Wifi en las cuatro sedes, con varios puntos de acceso en una planta | La lección solo fija un punto de acceso, el de la oficina (`10.20.8.200`) | Hecho del Consorcio en el vídeo | `video/wan-wifi-arcedo/narration.json` `s01-01`; `video/wan-wifi-arcedo/storyboard.json` `s01-hook` |
| Una oficina comarcal pierde el acceso MPLS y trabaja por el túnel de respaldo, con llamadas a la sede | Pregunta 1. La lección solo dice que el respaldo se usa si cae el principal | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/wan-wifi-arcedo/narration.json` `s03-01`; `video/wan-wifi-arcedo/storyboard.json` `s03-p1` |
| Dos AP vecinos de 2,4 GHz en el canal 1; uno pasa al canal 3 | Pregunta 2 | Otra red, no el Consorcio | `video/wan-wifi-arcedo/narration.json` `s05-01`; `video/wan-wifi-arcedo/storyboard.json` `s05-p2` |
| Controlador de WLAN en la sede que gestiona los AP con CAPWAP; hay que cambiar el canal a doce | Pregunta 3. El Consorcio no tiene controlador fijado (§9, punto 13) | Supuesto o ejemplo rotulado («ejemplo · supuesto»; la voz dice «Supón que…») | `video/wan-wifi-arcedo/narration.json` `s07-01`; `video/wan-wifi-arcedo/storyboard.json` `s07-p3` |

### `video/campus-arcedo` (op2m1)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Una planta de la sede sube solo a DIST1 y las demás a DIST1 y DIST2; DIST1 se avería y DIST2 sigue bien | Pregunta 1 | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo · supuesto»; el escenario empieza por «Supuesto:») | R06; `video/campus-arcedo/narration.json` `s03-01` |
| Cada conmutador de planta con una subida a DIST1 y otra a DIST2 | Dibujo de la redundancia; ninguna pieza fija las subidas (§9, punto 90) | Rotulado «práctica recomendada de redundancia · no fijado para cada planta de la sede» | R06; `video/campus-arcedo/storyboard.json` `s02-capas`; `narration.json` `s02-06` |
| Frontera de capa 3 en el conmutador de cada planta, y dos distribuciones en un mismo armario con un solo enchufe | Esquema de los dominios de fallo; en la sede los conmutadores de planta son de capa 2 (§7e) | Rotulado «esquema genérico · no es la sede» y «ejemplo genérico, no la sede» | R06; `video/campus-arcedo/storyboard.json` `s04-fallo` |
| Campus de dos edificios con acceso, distribución y núcleo y una VLAN extendida a través del núcleo | Pregunta 2 | Otra red, no el Consorcio | R06; `video/campus-arcedo/narration.json` `s05-01` |
| Pila de acceso de 96 puertos de 1 Gbit/s, subidas de 10 Gbit/s y criterio propio de 4:1 con un enlace caído | Pregunta 3 | Otra red, no el Consorcio | R06; `video/campus-arcedo/narration.json` `s07-01` |
| 48 puertos de 1 Gbit/s y 2 subidas de 10 Gbit/s | Ejemplo resuelto de la lección (`src/data/opo/op2-m1.ts:186`–`203`) | Rotulado «cifras del ejercicio, no del Consorcio» | R06; `video/campus-arcedo/storyboard.json` `s06-sobre` |
| El CPD del Consorcio son dos conmutadores y no es hoja-espina | Punto de partida de s08; ya en la lección (`src/data/opo/op2-m1.ts:110`) | Hecho del Consorcio («CPD del Consorcio · 2 conmutadores · no es hoja-espina») | R06; `video/campus-arcedo/storyboard.json` `s08-espina`; `narration.json` `s08-01` |
| Polígono de cuatro hojas y tres espinas; aparte, otra hoja con 32 puertos de bajada y 16 de subida (2:1) | Esquema de hoja-espina y ejemplo de N/M | Otra red, no el Consorcio; la hoja, rotulada «otro ejemplo · cifras del ejercicio, no del Consorcio» | R06; `video/campus-arcedo/storyboard.json` `s08-espina`; `narration.json` `s08-05` |
| CPD en hoja y espina al que le falta capacidad entre servidores de hojas distintas | Pregunta 4 | Otra red, no el Consorcio | R06; `video/campus-arcedo/narration.json` `s09-01` |
| VLAN 10 y VLAN 20 de la sede en la misma tabla de rutas de DIST1 y DIST2 | Punto de partida de s10; ya en la lección (`src/data/opo/op2-m1.ts:130`, `:148`). Que se pase de una a otra va en condicional (punto 140) | Hecho del Consorcio | R06; `video/campus-arcedo/narration.json` `s10-01`, `s10-02` |
| Conmutador de capa 3 con dos VRF | Esquema de s10 (punto 141) | Rotulado «esquema genérico · el Consorcio no tiene ninguna VRF fijada» | R06; `video/campus-arcedo/storyboard.json` `s10-vrf` |
| Cámaras y grabador en dos VLAN del mismo conmutador; solo la de las cámaras pasa a una VRF nueva | Pregunta 5 | Otra red, no el Consorcio | R06; `video/campus-arcedo/narration.json` `s11-01` |

### `video/ipsec-arcedo` (op2m2)

Ningún hecho nuevo del Consorcio salvo el reparto de papeles en IKEv2. El fondo es la oficina `10.20.8.0/24` con su
acceso `198.51.100.31`, el puesto `10.20.8.77` y WEB1 `10.20.72.81`, todo de la lección (`src/data/opo/op2-m2.ts:30`, `:67`–`69`).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Túnel de respaldo con ESP en modo túnel y **sin NAT**; un puesto de la oficina abre una web del CPD y alguien captura en Internet | Pregunta 2. No dice qué oficina, pero el dibujo de fondo es el de `10.20.8.0/24`, a la que `opl2a` le supone un NAT (§9, punto 53) | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo»; el escenario empieza por «Supón») | R07; `video/ipsec-arcedo/narration.json` `s05-01`; `storyboard.json` `s05-p2` |
| La sede no acepta las redes que la oficina pide para la SA hija, con la autenticación correcta | Pregunta 3, sin oficina concreta | Supuesto o ejemplo rotulado | R07; `video/ipsec-arcedo/narration.json` `s07-01` |
| Grabación pasiva del túnel de una oficina y robo, un año después, de las claves de larga duración de los dos encaminadores | Pregunta 4 | Supuesto o ejemplo rotulado | R07; `video/ipsec-arcedo/narration.json` `s09-01` |
| La oficina inicia y la sede responde en el diagrama de IKEv2 | Igual que `opl2a` y `op2s2` (la oficina intenta arrancar cada 30 s); la lección no lo fija para el Consorcio | Hecho del Consorcio en el vídeo (sin rótulo propio) | R07; `video/ipsec-arcedo/storyboard.json` `s06-ike` |

### `video/remoto-arcedo` (op2m3)

Ningún dato nuevo del Consorcio. Repite la línea del lunes del registro (01:58, VPN de administración, `adm-reg`,
`198.51.100.77`, contraseña robada el jueves) con el rótulo «el lunes del registro · supuesto de ejemplo» (`s01-hook`) y
«Consorcio: no consta ningún bastión · gestión por la VLAN 99, dentro de banda» (`s11-escritorio`), los dos ya en §7b y
§7e. La pasarela de VPN de `s02-alcance` no lleva nombre ni dirección, y el vídeo no dice dónde termina ninguna VPN del
Consorcio ni con qué método EAP (punto 55). Las preguntas 1 a 4 son genéricas, sin el Consorcio: dos capturas de una VPN de
cliente (`narration.json` `s03-01`), una VPN que hay que reconocer por su captura (`s06-01`), el túnel dividido prohibido
(`s08-01`) y la revocación de un acceso (`s10-01`). La 5 es de otra red (treinta servidores administrados por escritorio
remoto, `s12-01`). Fuente: R08; `video/remoto-arcedo/storyboard.json`.

### `video/sdwan-arcedo` (op2m4)

El gancho enseña como hecho de hoy lo que ya está en §7e (tres oficinas con «MPLS · operador · principal» e «Internet ·
otro proveedor · solo respaldo», `198.51.100.31` a `.33` y el túnel hacia `203.0.113.10`; `narration.json` `s01-01`).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Edges en las oficinas y en la sede, con túneles por el MPLS y por Internet, gestionados por el Consorcio o su proveedor | Pregunta 1 («¿Quién gestiona esa red de túneles?») y escenas s02–s04; la lección trae el mismo supuesto (`src/data/opo/op2-m4.ts:161`) | Supuesto o ejemplo rotulado («supuesto · el Consorcio no tiene SD-WAN»; tag «… · supuesto») | R09; `video/sdwan-arcedo/narration.json` `s03-01`; `storyboard.json` `s02-capas`, `s03-p1` |
| Controlador sin lugar fijo y un Edge nuevo que llega a una oficina del Consorcio con ZTP | Pregunta 3 y s06; la oficina no se dice | Supuesto o ejemplo rotulado (tag «… · supuesto») | R09; `video/sdwan-arcedo/narration.json` `s07-01`; `storyboard.json` `s06-control`, `s07-p3` |
| Oficina con SD-WAN que manda el correo en la nube por el túnel de Internet hasta la central y sale allí | Pregunta 2 | Otra red, no el Consorcio | R09; `video/sdwan-arcedo/narration.json` `s05-01` |

### `video/mpls-sara-arcedo` (op2m5)

Repite el recorrido de `op1m5` (CE-oficina · PE1 · P · PE2 · CE-sede, `[304][72]`, 304 → 511; §6). Lo nuevo:

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| «Otro cliente del operador» con `10.20.8.0/24`, la misma red que una oficina del Consorcio | Ya en la lección como ejemplo (`src/data/opo/op2-m5.ts:56`, check `:73`); el vídeo lo dibuja en el gancho y en s04 | Supuesto o ejemplo rotulado («otro cliente del operador · ejemplo») | R10; `video/mpls-sara-arcedo/storyboard.json` `s01-hook`, `s04-vrf`; `narration.json` `s01-01`, `s04-01` |
| «RD del Consorcio», «RD del otro cliente» y Route Targets como colores, sin valores; cuatro VRF de un cliente con el mismo RT (malla completa) | Dibujo del RD y del RT | Supuesto o ejemplo rotulado («ejemplo · el canon no fija los Route Targets del Consorcio») | R10; `video/mpls-sara-arcedo/storyboard.json` `s04-vrf` |
| Un conmutador de capa 2 entre el encaminador de una oficina y su PE | Pregunta 1 | Supuesto o ejemplo rotulado (tag «… · supuesto») | R10; `video/mpls-sara-arcedo/narration.json` `s03-01` |
| PE1 con la VRF del Consorcio y la de otro cliente con las mismas direcciones | Pregunta 2 | Supuesto o ejemplo rotulado | R10; `video/mpls-sara-arcedo/narration.json` `s05-01` |
| PE-A, P1, P2, PE-B; etiquetas 210 y 35, cambio 210 → 480, *penultimate hop popping* en P2 | Pregunta 3 | Otra red, no el Consorcio | R10; `video/mpls-sara-arcedo/narration.json` `s07-01` |
| Dos centros de datos con la misma red local y una máquina virtual que pasa de uno a otro; dos sedes con VPLS y un bucle | Dibujo de VPLS/EVPN y pregunta 4 | Otra red, no el Consorcio («el Consorcio no tiene VPLS ni EVPN») | R10; `video/mpls-sara-arcedo/storyboard.json` `s08-capa2`; `narration.json` `s09-01` |
| El Consorcio, con una línea de puntos hacia el Proveedor de Acceso (PAS) de su comunidad autónoma | Lo que prevé la NTI si se tratara como entidad local (`src/data/opo/op2-m5.ts:292`); la voz va en condicional | Supuesto rotulado («lo que prevé la norma · el canon no dice que el Consorcio esté conectado ni lo trata como entidad local») | R10; `video/mpls-sara-arcedo/storyboard.json` `s10-sara`; `narration.json` `s10-06` |

### `video/dns-arcedo` (op3m1)

Ningún dato nuevo del Consorcio: la zona en el proveedor, ns1 primario y ns2 secundario, `www` en `203.0.113.10` con TTL
3600, el SOA y la falta de IPv6 ya están en §7c. Supuestos rotulados: un cambio de dirección de la web «mañana», sin
número nuevo (`storyboard.json` `s04-cache`), la consulta AAAA de `www` desde Internet (pregunta 2) y el IXFR por TCP sin
diferencias guardadas en el primario (pregunta 3). La vecina que busca la web desde casa es la de la lección
(`src/data/opo/op3-m1.ts:71`). Fuente: R11; `video/dns-arcedo/narration.json` `s04-03`, `s05-01`, `s07-01`.

### `video/dns-ad-arcedo` (op3m2)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| `expedientes.arcedo.example` · A · `10.20.72.10` en la zona pública del proveedor | Pregunta 1: un técnico da de alta, con prisas, el registro equivocado (el nombre interno es `expedientes.ad.arcedo.example`, `src/data/opo/labs-op3.ts:202`) | Supuesto o ejemplo rotulado (tag «… · supuesto») | R12; `video/dns-ad-arcedo/narration.json` `s03-01`; `storyboard.json` `s03-p1` |
| SRV de DC1 con prioridad 0 y de DC2 con prioridad 10, peso 100 los dos | Pregunta 2. La lección (ejemplo) da prioridad 0 a los dos (`src/data/opo/op3-m2.ts:73`–`76`) | Supuesto o ejemplo rotulado («Supuesto:») | R12; `video/dns-ad-arcedo/narration.json` `s05-01` |
| Un servidor de archivos actualiza su nombre en el DNS con mensajes firmados con TSIG, y alguien roba la copia de la clave que guarda el servidor DNS | Pregunta 3 (punto 142) | Otra red, no el Consorcio | R12; `video/dns-ad-arcedo/narration.json` `s07-01`; `storyboard.json` `s07-p3` |
| A un resolutor que valida le llega una respuesta falsa de una zona con cadena hasta la raíz, con la clave del atacante adjunta | Pregunta 4; sin nombres del Consorcio | Supuesto o ejemplo rotulado (tag «… · supuesto») | R12; `video/dns-ad-arcedo/narration.json` `s10-01`; `storyboard.json` `s10-p4` |
| Los puestos consultan a DC1 con DoT y DC1 reenvía como siempre | Pregunta 5 | Supuesto o ejemplo rotulado («Supuesto:») | R12; `video/dns-ad-arcedo/narration.json` `s12-01` |

### `video/dhcp-arcedo` (op3m3)

Ningún hecho nuevo del Consorcio. El portátil `10.20.10.130` y su concesión de 08:00 a 16:00 son los de la lección
(`src/data/opo/op3-m3.ts:78`); el DHCP snooping del conmutador de acceso de la VLAN 10, con solo el troncal hacia
distribución de confianza, es el del check de la lección (`src/data/opo/op3-m3.ts:263`–`277`).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Dos servidores DHCP, A y B, en la misma subred que el puesto, que responden los dos | Pregunta 1 | Otra red, no el Consorcio (lo dice el escenario, «Otra red:»; el tag solo dice «ejemplo») | R13; `video/dhcp-arcedo/narration.json` `s03-01` |
| Concesión de 8 h con opciones 58 = 3 h y 59 = 6 h; concesión a las 08:00, T1 11:00, T2 14:00 | Pregunta 2, sin decir qué ámbito | Supuesto o ejemplo rotulado («Supón…»; rótulo «supuesto · no es la configuración del Consorcio») | R13; `video/dhcp-arcedo/narration.json` `s05-01`; `storyboard.json` `s05-p2` |
| DHCP1 y DHCP2 en estado NORMAL; cada DHCPDISCOVER de la VLAN 10 llega a los dos y responde el que asigna el *hash* | Pregunta 3; configuración de la lección (`src/data/opo/op3-m3.ts:163`, `:212`) con el estado del borrador | La ficha lo da como hecho del Consorcio; en el JSON, tag «pregunta tipo test · ejemplo» y escenario sobre la configuración del Consorcio | R13; `video/dhcp-arcedo/narration.json` `s08-01` |
| Prefijo `2001:db8:0:1::/64` con el flag A, en un enlace con M = 0 y O = 0 | Capítulo 4 y pregunta 4 | Otra red, no el Consorcio («otra red · el Consorcio no tiene prefijo IPv6») | R13; `video/dhcp-arcedo/storyboard.json` `s09-ipv6`, `s10-p4` |
| Equipo de pruebas con un servidor DHCP encendido por descuido en una mesa de la sede, en la VLAN 10 | Capítulo 5; la lección habla de un servidor falso «por error o con mala intención» (`src/data/opo/op3-m3.ts:261`) | Supuesto o ejemplo rotulado («supuesto») | R13; `video/dhcp-arcedo/narration.json` `s11-01`; `storyboard.json` `s11-snooping` |

### `video/hora-arcedo` (op3m4)

Separa en voz y en pantalla las dos ramas de §7c (fuera del dominio, directo a NTP1 y NTP2; miembros del dominio,
DHCP1 y DHCP2 incluidos, por la jerarquía de Windows). DC1 y DC2 van sin estrato y los dos registros desacompasados
del gancho, sin cifras.

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| El Consorcio conecta un receptor GPS directamente a NTP1, que pasa a estrato 1 | Pregunta 1; el escenario empieza por lo de hoy («Hoy NTP1 anuncia estrato 2») | Supuesto o ejemplo rotulado (tag «… · supuesto») | R14; `video/hora-arcedo/narration.json` `s03-01` |
| Alguien adelanta diez minutos la hora en el tramo entre Internet y NTP1/NTP2, y los dos la dan por buena | Pregunta 3; la lección lo plantea como hipótesis (`src/data/opo/op3-m4.ts:150`). Diez minutos no coincide con ningún desfase de las lecciones ni de los supuestos (puntos 28 y 56) | Supuesto o ejemplo rotulado (tag «… · supuesto») | R14; `video/hora-arcedo/narration.json` `s07-01` |
| Cliente con 5 ms de ida, servidor que tarda 40 ms y 5 ms de vuelta | Pregunta 2 | Otra red, no el Consorcio | R14; `video/hora-arcedo/narration.json` `s05-01` |
| «La salida de NTP (UDP 123) se puede limitar a NTP1 y NTP2» en el cortafuegos | La lección dice «puede limitar» (`src/data/opo/op3-m4.ts:150`), no que ya esté hecho; encaja con «solo NTP1 y NTP2 hablan con el exterior» de §7c | Hecho del Consorcio tal como lo da la lección (posibilidad) | R14; `video/hora-arcedo/storyboard.json` `s06-casa` |

### `video/proxy-arcedo` (op3m5)

El proxy `10.20.72.50:8080`, el RADIUS `10.20.72.60`, `proxy.pac`, el servidor interno del Servicio, la falta de WPAD,
el `Access-Accept` hacia la VLAN 10 y que el PAC solo da una salida para Internet, el proxy (`narration.json` `s08-06`), ya
están en §7c. El vídeo no dice si ese proxy pide credenciales (punto 144).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Un portátil traído de casa, sin cliente 802.1X, se enchufa en una toma de una planta de la sede y no obtiene ni dirección | Gancho; supone que esa toma tiene 802.1X (§7c solo dice «en los puestos de la VLAN 10») | Supuesto o ejemplo rotulado («supuesto de ejemplo») | R15; `video/proxy-arcedo/storyboard.json` `s01-hook`; `narration.json` `s01-01` |
| La sede electrónica se publica detrás de un equipo del Consorcio que recibe cada petición y elige servidor; el vídeo lo llama *gateway* (RFC 9110) o proxy inverso | Pregunta 2; es la pareja de ADC de §7d, que `op3m5` solo da como «Ejemplo» (`src/data/opo/op3-m5.ts:29`; §9, punto 87) | Hecho del Consorcio en el vídeo (tag «pregunta tipo test · ejemplo», sin rótulo de supuesto) | R15; `video/proxy-arcedo/narration.json` `s05-01`, `s05-02` |
| `http://biblioteca.example/horarios` | Ejemplo de la petición al servidor (la ruta) y al proxy (la URL entera); nombre nuevo en la campaña | Ejemplo genérico, sin el Consorcio («web sin cifrar (HTTP) · ejemplo») | R15; `video/proxy-arcedo/storyboard.json` `s06-habla` |
| Un navegador abre una web sin cifrar por el proxy: recibe un 407, repite con su credencial y le llega un 401 | Pregunta 3 | Otra red, no el Consorcio | R15; `video/proxy-arcedo/narration.json` `s07-01` |
| Dos proxies, p1 y p2, en el 8080, y una lista que no debe mandar a nadie sin proxy | Pregunta 4 | Otra red, no el Consorcio | R15; `video/proxy-arcedo/narration.json` `s09-01` |
| Red con WPAD por DNS y el nombre `wpad` desviado a un servidor ajeno | Pregunta 5 | Otra red, no el Consorcio | R15; `video/proxy-arcedo/narration.json` `s11-01` |

### `video/gestion-arcedo` (op3m6)

**Guion sin congelar** (borrador del 2026-12-01, ampliado el 2026-12-02, ficha `R33`, con las revisiones de exactitud y de
naturalidad de las dos versiones aplicadas; `video/gestion-arcedo/video.json` sin `"frozen"`). Ningún hecho nuevo del Consorcio: MON1
`10.20.72.65` en el CPD, el sondeo cada 5 minutos, la VLAN 99 Gestión con DIST1 `10.20.99.2` y DIST2 `10.20.99.3`, SNMPv3
authPriv con HMAC-SHA-256 y AES-128 y usuario de solo lectura, v1 y v2c desactivados (en la voz, `s07-03`), informs a MON1 en
UDP 162 (en la voz, `s04-06`), syslog por TLS en el 6514 donde se
admite y UDP 514 en el resto, e IPFIX de DIST1 y DIST2 a MON1 en el 4739 ya están en §7c («Gestión y monitorización de
red»). Las dos lecturas de `ifHCInOctets.10`, el mensaje `<187>1 … LINKDOWN` de DIST1 y el registro IPFIX del puesto
`10.20.10.143` con el proxy `10.20.72.50:8080` son los de la lección (`src/data/opo/op3-m6.ts:47-63`, `:164`, `:231-245`) y
van solo en pantalla; la pregunta 1 (una sola lectura de `ifHCInOctets` de «una interfaz de DIST1», tag «pregunta tipo test ·
ejemplo», `video/gestion-arcedo/narration.json:98`, `:100`, `s03-01`) usa la primera de esas lecturas. El vídeo no da sentido
al flujo del registro IPFIX («un puesto de la sede hablando con el proxy», `narration.json:441`, `s10-06`; punto 134; `10.20.10.143` es una dirección de ejercicio, punto 29) ni
velocidad a la interfaz (punto 137). Las cinco imágenes (el total de kilómetros de un coche, las notas del colegio, el garaje
de vecinos, el diario de a bordo y la factura detallada del móvil) van rotuladas «imagen · no es el Consorcio» y no se listan. `canon-check`: 8 identificadores, los 8 ya
usados, ninguno nuevo.

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| DIST1 manda un inform a MON1, MON1 lo recibe y contesta, y su Response se pierde | Pregunta 2; el caso lo pone el vídeo | Supuesto o ejemplo rotulado (tag «… · supuesto», escenario «Supuesto:») | R33; `video/gestion-arcedo/narration.json:177`, `:179` (`s05-01`) |
| Conmutadores con SNMPv3 authPriv que siguen atendiendo a SNMPv2c con la comunidad de siempre | Pregunta 3; en el Consorcio, v1 y v2c están desactivados (§7c) | Otra red, no el Consorcio (tag «… · otra red, no el Consorcio») | R33; `video/gestion-arcedo/narration.json:268`, `:270` (`s07-01`) |
| El Consorcio quiere que MON1 le avise de los mensajes syslog de severidad Error y de todos los más graves | Pregunta 4; la lección no fija ningún filtro ni ninguna alerta de MON1 | Supuesto o ejemplo rotulado (tag «… · supuesto», escenario «Supuesto:») | R33; `video/gestion-arcedo/narration.json:371`, `:373` (`s09-01`) |
| Un encaminador que exporta flujos mirando solo uno de cada mil paquetes | Pregunta 5; la lección no dice que DIST1 ni DIST2 muestreen | Otra red, no el Consorcio (tag «… · otra red, no el Consorcio») | R33; `video/gestion-arcedo/narration.json:456`, `:458` (`s11-01`) |

### `video/nueves-arcedo` (op4m1)

Ningún hecho nuevo del Consorcio: la publicación de §7d (VIP, ADC1 y ADC2 en activo-pasivo con el protocolo de su
fabricante, un solo operador, una sola dirección pública, CPD en el edificio de la sede central, sin CPD de respaldo).
Las disponibilidades del ejemplo resuelto son las de la lección, rotuladas «SUPUESTAS para el ejercicio» (punto 42).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Contrato que pasa de 99,9 % a 99,99 % anual; servidor con MTBF 2000 h y MTTR 2 h; servicio con encaminador y servidor al 99,9 % y servidor doblado | Preguntas 1, 2 y 3, sin dueño | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | R16; `video/nueves-arcedo/narration.json` `s03-01`, `s05-01`, `s07-01` |
| Dos servidores redundantes y cuatro colocaciones; clúster de cinco nodos partido en tres y dos | Preguntas 4 y 5 | Otra organización, no el Consorcio (tag «… · otra organización») | R16; `video/nueves-arcedo/narration.json` `s09-01`, `s11-01` |
| Corte del cable del latido entre ADC1 y ADC2 con los dos encendidos | El callout «imagina» de la lección (`src/data/opo/op4-m1.ts:227`); no se cuentan los 248 s de `op4s2` (punto 88) | Supuesto o ejemplo rotulado («imagina · ejemplo de la lección») | R16; `video/nueves-arcedo/storyboard.json` `s10-latido` |

### `video/capa4-arcedo` (op4m2)

Ningún dato nuevo del Consorcio: ADC1, ADC2, la VIP, el reenvío del 443 y el grupo `www` (menos conexiones, sin
persistencia) son los de §7d, y la nota de s06 («SEDE1 y SEDE2 reciben las conexiones desde `10.20.72.71` o
`10.20.72.72`») es la de `src/data/opo/op4-m3.ts:107`. Ejemplos de otra red: los pesos 3 y 1 de s02, el grupo A/B/C de
la pregunta 1, los cuatro servidores con `first` de HAProxy de la pregunta 2 y el servicio de descargas de la 3 (lo dice
el escenario; el tag solo dice «ejemplo»). Fuente: R17; `video/capa4-arcedo/narration.json` `s03-01`, `s05-01`, `s07-01`.

### `video/capa7-arcedo` (op4m3)

Ningún hecho nuevo del Consorcio: los grupos, la *cookie* `SEDE_SRV` y «sesión no encontrada» (el mensaje de la prueba
del jueves de `op4s2`) ya están en §7d; `192.0.2.43`, el `Forwarded` y `198.51.100.200` son datos de ejercicio de la
lección (punto 48). Las tres preguntas son de otra red.

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| `PROXY TCP4 192.168.0.1 192.168.0.11 56324 443` | Ejemplo literal de la especificación del protocolo PROXY (`src/data/opo/op4-m3.ts:134`), fuera de `10.20.0.0/16` | Rotulado como ejemplo de la especificación | R18; `video/capa7-arcedo/storyboard.json` `s04-cliente` |
| Un ayuntamiento entero tras un NAT que cae en SEDE1 | Ilustración de la persistencia por IP de origen, que el Consorcio no usa; la lección dice «en SEDE1 o en SEDE2» (`src/data/opo/op4-m3.ts:182`) | Ilustración, no hecho | R18; `video/capa7-arcedo/storyboard.json` `s06-persistencia` |

### `video/salud-arcedo` (op4m4)

Ningún dato nuevo del Consorcio: la comprobación `GET /salud`, los 2 s / 3 / 2 copiados de HAProxy 3.4 y la secuencia
drenaje → mantenimiento de la sede son los de §7d y `src/data/opo/op4-m4.ts:220`; los nombres de estado van rotulados
«nombres de estado de HAProxy 3.4 · valor del fabricante». Las tres preguntas son de otra red. Fuente: R19;
`video/salud-arcedo/narration.json` `s03-01`, `s05-01`, `s07-01`.

### `video/tls-arcedo` (op4m5)

Ningún dato nuevo del Consorcio: la publicación de §7d tal cual (VIP, pareja de ADC, `www` con descarga y `sede` con
recifrado, certificados de `ca.example`) y «no consta que la sede pida certificado de cliente». El correo no se dibuja
detrás del ADC. Las preguntas 1 y 3 son de otra red. Fuente: R20; `video/tls-arcedo/storyboard.json` `s02-modos`, `s06-mutuo`.

### `video/ens-arcedo` (op6m1)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| La empresa que mantiene por contrato la infraestructura de las oficinas comarcales subcontrata una parte | Pregunta 1 | Supuesto o ejemplo rotulado («Supón que…») | R21; `video/ens-arcedo/narration.json` `s03-01` |
| La Unidad de Seguridad de la Información prepara una ficha del requisito mínimo «incidentes de seguridad» | Pregunta 2, sin consecuencias | La ficha lo da como hecho del Consorcio; en el JSON, tag «pregunta tipo test · ejemplo» | R21; `video/ens-arcedo/narration.json` `s05-01` |
| El Consorcio adjudica el **nuevo** contrato de vigilancia de su red a una empresa sin causa para la excepción del 13.5 | Pregunta 4; sigue a la pregunta de `src/data/opo/op6-m6.ts:54` (punto 69) | La ficha lo da como hecho del Consorcio; en el JSON, tag «pregunta tipo test · ejemplo» | R21; `video/ens-arcedo/narration.json` `s09-01` |
| Un ayuntamiento pequeño sin política y una mancomunidad con un solo técnico | Preguntas 3 y 5 | Otra administración, no el Consorcio (lo dice el escenario) | R21; `video/ens-arcedo/narration.json` `s07-01`, `s11-01` |
| Informe «auditoría · fallos de configuración en el CPD» junto a la Unidad en el organigrama | Sale de una frase condicional de la lección (`src/data/opo/op6-m1.ts:148`); ninguna auditoría del canon tiene ese hallazgo (punto 70) | Hecho del Consorcio en el vídeo (sin rótulo propio) | R21; `video/ens-arcedo/storyboard.json` `s10-separacion` |

### `video/categoria-arcedo` (op6m2)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Un servicio cuya caída causaría al Consorcio un perjuicio grave, con las funciones muy mermadas | Pregunta 1, sin decir qué servicio | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | R22; `video/categoria-arcedo/narration.json` `s04-01` |
| La Unidad cree infravalorada la disponibilidad del servicio de cálculo y pago de la nómina | Pregunta 3. Choca a propósito con el D BAJO de la lección (`src/data/opo/op6-m2.ts:124`) | Supuesto o ejemplo rotulado («Supuesto:») | R22; `video/categoria-arcedo/narration.json` `s08-01` |
| Una información nueva en nóminas con C ALTO, que subiría el sistema a ALTA | Pregunta 4; nóminas sigue siendo MEDIA en el canon | Supuesto o ejemplo rotulado («Supuesto:») | R22; `video/categoria-arcedo/narration.json` `s10-01` |
| Una red de ayuntamientos pequeños oye hablar de un perfil de cumplimiento específico | Pregunta 5 (la tabla de la ficha aún trae la pregunta anterior, «una medida que el anexo II no pide») | Otra organización, no el Consorcio (lo dice el escenario) | R22, «Revisiones aplicadas» (M6); `video/categoria-arcedo/narration.json` `s12-01` |

### `video/medidas-arcedo` (op6m3)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| La Unidad de Seguridad prepara la Declaración de Aplicabilidad de nóminas (carpeta «Declaración de Aplicabilidad · borrador») | Gancho; ninguna lección dice que exista ese borrador (punto 74) | Escena del caso, sin rótulo de supuesto | R23; `video/medidas-arcedo/storyboard.json` `s01-hook` |
| Una auditora revisa quién entra en la sala del CPD y quién en la aplicación de nóminas | Pregunta 1; sin fijar cuándo (punto 74) | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | R23; `video/medidas-arcedo/narration.json` `s03-01` |
| A nóminas le tocan `op.pl.1` con R1 y `op.ext.1`, y no `mp.info.4` ni `mp.if.6` | s04 y pregunta 2: conclusiones de la tabla con los niveles de la lección; `mp.if.6` rotulado «lo que la fila pide a este sistema» (punto 73) | Deducción del vídeo a partir de §7b | R23; `video/medidas-arcedo/narration.json` `s04-03`, `s04-04`, `s05-01` |
| A nóminas le tocan `mp.info.6` y `op.exp.8` sin refuerzos (D y T en BAJO) | s06: conclusiones de la tabla con los niveles de la lección | Deducción del vídeo a partir de §7b | R23; `video/medidas-arcedo/narration.json` `s06-02`, `s06-03` |
| A la sede electrónica (MEDIA) le toca en `mp.s.2` un refuerzo a elegir, R1 o R2 | s06: conclusión de la tabla; el vídeo no dice cuál ha elegido | Deducción del vídeo a partir de §7b | R23; `video/medidas-arcedo/narration.json` `s06-06` |
| Un sistema de categoría ALTA con R3 de `mp.com.4` ya puesto | Pregunta 3; sin nombre, y la voz dice que no es el de nóminas (punto 147) | Supuesto o ejemplo rotulado (tag «… · supuesto»; «Supuesto:») | R23; `video/medidas-arcedo/narration.json` `s07-01` |
| Madurez en nóminas: concienciación en L2, gestión de incidentes en L3 e inventario de activos en L4 | Pregunta 4; ninguna pieza fija la madurez de nóminas | Supuesto o ejemplo rotulado (tag «… · supuesto»; «Supuesto:») | R23; `video/medidas-arcedo/narration.json` `s09-01`; `storyboard.json` `s09-p4` |
| La Unidad aplica en nóminas un refuerzo que el anexo II no le exige | Pregunta 5 | Supuesto o ejemplo rotulado (tag «… · supuesto»; «Supuesto:») | R23; `video/medidas-arcedo/narration.json` `s11-01` |

### `video/conformidad-arcedo` (op6m4)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| La web informativa luce en su pie un Distintivo de Declaración de Conformidad que firma el propio Consorcio | Gancho. Se deduce de su categoría BÁSICA (§7b), pero ninguna lección dice que ya lo tenga (punto 75) | Hecho del Consorcio en el vídeo | R24; `video/conformidad-arcedo/storyboard.json` `s01-hook`; `narration.json` `s01-01` |
| Las nóminas (MEDIA) no pueden llevar ese distintivo; su hoja dice «Certificación de Conformidad · pendiente de auditoría» | Gancho; no se fija que ya estén certificadas (punto 74) | Hecho del Consorcio en el vídeo | R24; `video/conformidad-arcedo/storyboard.json` `s01-hook` |
| El Consorcio decide certificar la web informativa y la auditoría sale bien | Pregunta 1 | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | R24; `video/conformidad-arcedo/narration.json` `s03-01` |
| Un sistema MEDIA con la ordinaria hace 14 meses y una extraordinaria hoy | Pregunta 2, sin nombrar el sistema | Supuesto o ejemplo rotulado | R24; `video/conformidad-arcedo/narration.json` `s05-01` |
| Una semana con el informe anual del estado de la seguridad y un incidente ALTO a la vez | Pregunta 3 | Supuesto o ejemplo rotulado | R24; `video/conformidad-arcedo/narration.json` `s07-01` |

### `video/datos-arcedo` (op6m5)

Las tres carpetas (nóminas, expedientes, inscripciones de Valdecierzo), el portátil perdido «un lunes» de una oficina
comarcal, la AEPD y el DPD distinto de la Unidad son de la lección (`src/data/opo/op6-m5.ts:23`, `:130`, `:150`, `:190`).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Boletín voluntario de Valdecierzo con consentimiento: alta con una casilla en la web, baja con un escrito en el registro | Pregunta 1 | Supuesto o ejemplo rotulado («Supón que…») | R25; `video/datos-arcedo/narration.json` `s03-01` |
| Los datos de quien pide plaza en Valdecierzo se tratan como misión de interés público atribuida por ley; una solicitante se opone | Pregunta 2; la lección no fija esa base (punto 76) | Supuesto o ejemplo rotulado (escenario «Supón que…») | R25; `video/datos-arcedo/narration.json` `s05-01` |
| La empresa de las nóminas quiere subcontratar parte del trabajo | Pregunta 3; la lección solo pone esa empresa como encargada en un ejemplo (`src/data/opo/op6-m5.ts:89`) | Supuesto o ejemplo rotulado solo por el tag («pregunta tipo test · ejemplo»); ni la voz ni el escenario dicen «supón» | R25; `video/datos-arcedo/narration.json` `s07-01` |
| Evaluación de impacto de un tratamiento nuevo con riesgo residual alto | Pregunta 4, sin decir qué tratamiento | Supuesto o ejemplo rotulado («Imagina que…») | R25; `video/datos-arcedo/narration.json` `s10-01` |
| Violación de datos del Consorcio con riesgo para las personas que no se notifica a la autoridad | Pregunta 5 | Supuesto o ejemplo rotulado («Pongamos que…») | R25; `video/datos-arcedo/narration.json` `s12-01` |

### `video/gobierno-arcedo` (op6m6)

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Carpeta con la política firmada, la declaración de aplicabilidad y el informe de auditoría, y una ficha de sistema con «valorado por» vacío | Gancho; es la imagen del jefe de op6 (`src/data/opo/sections.ts:125`–`130`) | Supuesto o ejemplo rotulado («ejemplo») | R26; `video/gobierno-arcedo/storyboard.json` `s01-hook` |
| La auditoría de la sede electrónica revisa la organización y ya ha comprobado que la política define los roles | Pregunta 1; encaja con la primera auditoría de la sede (`op6s1`), sin resultado nuevo, pero ver punto 64 | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | R26; `video/gobierno-arcedo/narration.json` `s03-01` |
| Procedimiento del Consorcio para recuperar un fichero borrado (lo pide el usuario a Informática, un técnico lo restaura de la copia y anota el resultado) | Pregunta 2 («un papel con el membrete del Consorcio»); encaja con el procedimiento de copias del CPD (`src/data/opo/op6-m6.ts:97`), sin periodicidad | Supuesto o ejemplo rotulado | R26; `video/gobierno-arcedo/narration.json` `s05-01` |

### `video/firma-arcedo` (op6m7)

La escena s04 enseña las dos vías del art. 42 para los justificantes y no dice cuál usa el Consorcio (punto 77).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Al registro electrónico llegan escritos «de vecinos y empresas» | Gancho; glosa de «alguien presenta un escrito» (`src/data/opo/op6-m7.ts:24`) | Hecho del Consorcio en el vídeo | R27; `video/firma-arcedo/narration.json` `s01-01` |
| Propuesta de que en la sede los interesados solo puedan identificarse con una clave concertada propia, comunicada hace más de dos meses | Pregunta 3 | Supuesto o ejemplo rotulado (tag «… · supuesto»; «Supuesto:») | R27; `video/firma-arcedo/narration.json` `s07-01` |
| Jefa de unidad que presta tarjeta y PIN; venta de una bici entre particulares | Preguntas 1 y 2 | Fuera del Consorcio (tag «… · fuera del Consorcio») | R27; `video/firma-arcedo/narration.json` `s03-01`, `s05-01` |

### `video/ldap-arcedo` (op5m1)

Ningún hecho nuevo del Consorcio: NOM-APP `10.20.72.14` y que «no guarda las contraseñas» de quien entra
(`src/data/opo/op5-m1.ts:27`), DC1, DC2, el árbol de OU, el DN de Ana Ruiz y la CA interna son de §7f. La secuencia de
s08 (StartTLS, bind de `svc-nominas` como «cuenta de consulta», búsqueda por UPN con `sizeLimit` 2) es la de la lección
(`src/data/opo/op5-m1.ts:351`), rotulada «ejemplo de cómo debe hacerse (lección op5m1) · no es la configuración actual»
(`video/ldap-arcedo/storyboard.json:150`); el riesgo del bind en claro de s06 va rotulado «ejemplo de riesgo, no la
configuración actual de NOM-APP» (`storyboard.json:116`). No contradice el Domain Admins ni el `nomina.conf` de `op5s2`.
Los binds anónimo y no autenticado y el cambio de identidad de s10 van con «un servidor LDAP, según la norma · no es DC1 ni
DC2» (`storyboard.json:182`; punto 149).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Marta Gil se traslada de su oficina comarcal a la sede: `CN=Marta Gil,OU=Oficinas,OU=Personal,DC=ad,DC=arcedo,DC=example` pasa a `CN=Marta Gil,OU=Sede,OU=Personal,…` | Pregunta 1. Marta Gil es persona de ejercicio de §7f («de una oficina comarcal», `src/data/opo/supuestos/op5s2.ts:86`) y sigue en su oficina en `op5s2`; el DN la cuelga directamente de `OU=Oficinas`, sin OU por oficina (punto 124) | Supuesto rotulado (tag «… · ejemplo · supuesto», escenario «Supuesto:», voz «Supón que…», rótulo «supuesto · traslado inventado (en op5s2 Marta Gil sigue en su oficina)») | R28; `video/ldap-arcedo/narration.json:83`, `:86`, `:88` (`s03-01`); `storyboard.json:69` (`s03-p1`) |
| Un buscador de personas en el que alguien teclea un asterisco, `(cn=*)`, y un cajón «Cultura, Deportes» (`OU=Cultura\, Deportes`) | Escena de los escapes; no toca el filtro de NOM-APP (punto 101) | Otra organización, no el Consorcio (rótulo de toda la escena) | R28; `video/ldap-arcedo/storyboard.json:83` (`s04-escape`) |
| Un grupo «Guardias (verano), sede», buscado con un filtro `(cn=…)` | Pregunta 2 | Otra organización, no el Consorcio (tag y escenario) | R28; `video/ldap-arcedo/narration.json:168`, `:171`, `:173` (`s05-01`) |
| Una aplicación que pide StartTLS en el 389 y alguien que graba la sesión desde el primer paquete | Pregunta 3, sin dueño (la ficha no la apunta) | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/ldap-arcedo/narration.json:259`, `:262`, `:264` (`s07-01`); `storyboard.json:136` (`s07-p3`) |
| Un servidor que acepta el bind con DN y contraseña vacía; alguien entra como una compañera | Pregunta 4 | Otra organización, no el Consorcio (tag y escenario) | R28; `video/ldap-arcedo/narration.json:338`, `:341`, `:343` (`s09-01`) |
| Una aplicación entra con su cuenta de consulta y, al acabar, manda en la misma sesión un bind sin nombre ni contraseña, que le aceptan | Pregunta 5 | Otra organización, no el Consorcio (tag y escenario) | R28; `video/ldap-arcedo/narration.json:417`, `:420`, `:422` (`s11-01`) |

### `video/dominio-arcedo` (op5m2)

Ningún hecho nuevo del Consorcio. Son de la lección o de §7f: la cuenta de Ana Ruiz creada antes de su primer día
(gancho, `src/data/opo/op5-m2.ts:30`; `video/dominio-arcedo/storyboard.json:36`), el bosque de un solo dominio, el
`sAMAccountName`/UPN, los cinco FSMO en DC1 y los dos catálogo global (`narration.json:185`, `s05-07`), la cadena
`GG-Nominas` → `DL-NOM-Lectura` y la tabla de s11 (12 / 10 / 15 min / 15 min / 24 del Consorcio frente a 7 / 0 / sin
definir / 24 por defecto, `storyboard.json:194`). AGDLP va rotulada «práctica habitual y convención del Consorcio · no es
término de Microsoft» y no se dice en voz (punto 126).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Una compañera deja el Consorcio, borran su cuenta y al año le crean otra con el mismo nombre de inicio de sesión, UPN y OU | Pregunta 1; persona sin nombre. La respuesta («ni grupos ni permisos») es deducción de la lección (punto 125) | Supuesto o ejemplo rotulado (tag «… · ejemplo», escenario «Ejemplo:») | R29; `video/dominio-arcedo/narration.json:100`, `:103`, `:105` (`s04-01`); `storyboard.json:82` (`s04-p1`) |
| Una mañana DC1 se avería y queda apagado; DC2 funciona y nadie mueve los roles FSMO | Pregunta 2. DC1 no se ha averiado en ninguna pieza; mover roles solo como supuesto (§7f) | Supuesto rotulado (tag «… · supuesto», escenario «Supuesto:») | R29; `video/dominio-arcedo/narration.json:191`, `:194`, `:196` (`s06-01`); `storyboard.json:116` (`s06-p2`) |
| Carpeta nueva con los recibos de nóminas de años anteriores, de solo lectura para el área de nóminas; un local de dominio nuevo, sin nombre | Pregunta 3; el vídeo no inventa el nombre del grupo nuevo | Supuesto o ejemplo rotulado (tag «… · ejemplo», escenario «Ejemplo:») | R29; `video/dominio-arcedo/narration.json:264`, `:267`, `:269` (`s08-01`); `storyboard.json:147` (`s08-p3`) |
| Dos GPO vinculadas a `OU=Puestos`, ninguna exigida, con el mismo ajuste de equipo y órdenes de vínculo 1 y 2 | Pregunta 4. Qué GPO hay vinculadas no está fijado (punto 121) | Supuesto rotulado | R29; `video/dominio-arcedo/narration.json:349`, `:352`, `:354` (`s10-01`); `storyboard.json:180` (`s10-p4`) |
| La PSO de 15 asignada a un grupo que reúne las cuentas `adm-*` | Pregunta 5. A qué se asigna la PSO no está fijado (punto 121) | Supuesto rotulado | R29; `video/dominio-arcedo/narration.json:428`, `:431`, `:433` (`s12-01`); `storyboard.json:210` (`s12-p5`) |

### `video/kerberos-arcedo` (op5m3)

Ningún hecho nuevo del Consorcio salvo el de la tercera fila. Son de la lección o de §7f: Ana Ruiz a las 08:15 en un
puesto de la VLAN 10, sin dirección (`src/data/opo/op5-m3.ts:29`; `video/kerberos-arcedo/narration.json:28`, `s01-01`;
`storyboard.json:36`; punto 128), el servidor de archivos rotulado «supuesto», sin nombre ni SPN, DC1 y DC2, «quien
administra ya usa una cuenta aparte» (`narration.json:416`, `s11-01`; la convención `adm-<nombre>`) y el árbol con la PSO de 15.
`adm-reg` ya no sale en s11 (la «Datos de Arcedo en pantalla» de R30 aún la cita).

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Alguien captura el `KRB_AP_REQ` de Ana y lo reenvía igual un minuto después, con la holgura por defecto (5 min) | Pregunta 1 | Supuesto rotulado (tag «… · supuesto», escenario «Supuesto:»; rótulo «directiva Kerberos por defecto (valor del fabricante: Microsoft)») | R30; `video/kerberos-arcedo/narration.json:112`, `:115`, `:117` (`s04-01`); `storyboard.json:84` (`s04-p1`) |
| Un cortafuegos que solo deja pasar el 88 por UDP; un puesto de una oficina recibe el `KRB_ERROR` 52 | Pregunta 2. La voz y el escenario lo ponen «entre una oficina comarcal y el CPD»; la pantalla lo dibuja como el cortafuegos de la sede de `op2s2` (§7e), «entre el encaminador central y el CPD», con una regla supuesta (punto 129) | Supuesto rotulado («regla supuesta: 88/UDP sí, 88/TCP no») | R30; `video/kerberos-arcedo/narration.json:197`, `:200`, `:202` (`s06-01`); `storyboard.json:115` (`s06-p2`) |
| DC1 y DC2 rotulados «LDAPS 636 · StartTLS 389 · certificado de la CA interna del Consorcio» | s09. §7f solo fija que aceptan LDAPS en 636; que acepten StartTLS en el 389 no lo dice ninguna lección (punto 130) | Hecho del Consorcio en el vídeo (sin rótulo de supuesto) | `video/kerberos-arcedo/storyboard.json:159` (`s09-ntlm`); la voz solo dice «aceptan conexiones cifradas con TLS», `narration.json:355` (`s09-06`), `:367` (`s10-01`) |
| La cuenta de una aplicación interna, con su SPN, que un análisis da por expuesta al kerberoasting | Pregunta 3; no dice qué aplicación ni qué cuenta (no es `svc-nominas`) | Supuesto rotulado | R30; `video/kerberos-arcedo/narration.json:270`, `:273`, `:275` (`s08-01`) |
| Alguien propone exigir el enlace de canal en DC1 y DC2 | Pregunta 4; no es la decisión de la Unidad en `op5s2` (`src/data/opo/supuestos/op5s2.ts:334`). El `goal` de `s10-p4` aún dice «pregunta tipo test · ejemplo»; manda el `tag` | La parte de LDAPS, hecho del Consorcio (§7f); la propuesta, supuesto rotulado (tag «… · ejemplo · supuesto») | R30; `video/kerberos-arcedo/narration.json:367`, `:370`, `:372` (`s10-01`); `storyboard.json:177` (`s10-p4`) |
| Todos los equipos de `OU=Puestos` comparten la contraseña del administrador local de la imagen de instalación | Pregunta 5 | Supuesto rotulado | R30; `video/kerberos-arcedo/narration.json:464`, `:467`, `:469` (`s12-01`); `storyboard.json:210` (`s12-p5`) |
| Windows LAPS con copia en AD en `OU=Puestos`, Protected Users para las `adm-*`, gMSA/dMSA para las `svc-*`, estación privilegiada, doble cambio de `krbtgt` | Las defensas de la lección (`src/data/opo/op5-m3.ts:238`–`243`, §7f) | Propuesta («Lo que sigue es una propuesta»; rótulo «propuesta, no hecho del canon») | R30; `video/kerberos-arcedo/narration.json:428` (`s11-03`); `storyboard.json:191` (`s11-defensas`) |

### `video/nube-arcedo` (op5m4)

Ningún hecho nuevo del Consorcio. Son de §7f: el dominio con DC1 y DC2, el árbol de OU, el umbral de 10 intentos del
dominio y que hoy no hay inquilino ni correo en la nube (voz «Ojo, es un supuesto», `video/nube-arcedo/narration.json:34`, `s01-02`, y rótulo fijo).
Las directivas de grupo se dicen de «un directorio así», no del Consorcio, con el rótulo «qué GPO tiene el Consorcio no
está fijado» (`narration.json:52`, `s02-02`; `storyboard.json:50`; punto 121). El vídeo no nombra `SYNC1`, las 345
cuentas, las cuentas de emergencia ni la categoría del servicio de `op5s1`.

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| La Gerencia pide llevar el correo (y la ofimática, en pantalla) a la nube «sin que cambie nada para nadie» | Gancho; el encargo de `op5s1` (`src/data/opo/supuestos/op5s1.ts:96`) y la historia del jefe (`src/data/opo/sections.ts:128`) | Supuesto (voz y rótulo fijo «SUPUESTO · hoy el Consorcio no tiene inquilino…») | R31; `video/nube-arcedo/narration.json:28`, `:34` (`s01-01`, `s01-02`); `storyboard.json:36` (`s01-hook`) |
| Portátiles nuevos unidos al inquilino del supuesto y no al dominio | Pregunta 1 | Supuesto (tag «… · supuesto · valor del fabricante: Microsoft», escenario «Supuesto:») | R31; `video/nube-arcedo/narration.json:94`, `:97`, `:99` (`s03-01`); `storyboard.json:69` (`s03-p1`) |
| Inquilino con autenticación de paso a través (PTA) y bloqueo inteligente en su valor por defecto (10) frente a los 10 del dominio; respuesta «bajarlo a 5» | Pregunta 2. No es el diseño de `op5s1` (PHS, punto 123) y coincide con la lección, el dosier y §7f desde la corrección del punto 122 | Supuesto (tag y escenario); el 10 del dominio, dato del Consorcio | R31; `video/nube-arcedo/narration.json:197`, `:200`, `:202` (`s05-01`), `:222` (`s05-02`); `storyboard.json:103` (`s05-p2`) |
| Una aplicación web «de otra empresa» en la que se entra con SAML desde la nube del supuesto | s06, ejemplo sin nombre | Supuesto (rótulo «aplicación de otra empresa · supuesto») | R31; `video/nube-arcedo/narration.json:234` (`s06-01`); `storyboard.json:117` (`s06-saml`) |
| IdP de una aplicación SAML que cambia de clave; app móvil con PKCE y un programa malicioso; aplicación con OpenID Connect cuyo correo se reasigna | Preguntas 3, 4 y 5 | Otra organización, no el Consorcio (tag y escenario) | R31; `video/nube-arcedo/narration.json:276`, `:281` (`s07-01`), `:367`, `:372` (`s09-01`), `:428`, `:433` (`s11-01`) |

### `video/mfa-arcedo` (op5m5)

Ningún hecho nuevo del Consorcio: el teletrabajo con «contraseña del dominio + segundo factor en otro dispositivo», sin
decir de qué tipo (§7e; `video/mfa-arcedo/narration.json:24`, `s01-01`; `storyboard.json:28`), `GG-Nominas` en `DL-NOM-Lectura`
rotulado «parecido a RBAC» (`narration.json:145`, `s04-05`) y el rótulo fijo «supuesto · el Consorcio no tiene hoy
inquilino…» del capítulo 3 (`narration.json:206`, `s06-01`; `storyboard.json:106`). La página falsa del gancho es imagen rotulada «no es el
Consorcio» y no se lista.

| Dato | Qué es | Estado en el vídeo | Fuente |
|---|---|---|---|
| Un servicio que quiere AAL2 con dos autenticadores de un solo factor | Pregunta 1, sin dueño (la ficha no la apunta) | Supuesto o ejemplo rotulado («pregunta tipo test · ejemplo») | `video/mfa-arcedo/narration.json:78`, `:81`, `:83` (`s03-01`) |
| Roles «Prepara» y «Aprueba» de la aplicación de nóminas, excluyentes por separación estática que no se toca; rol nuevo «Revisión» con el permiso de aprobar asignado directamente, sin herencia | Pregunta 2. La lección ya plantea la separación en nóminas como supuesto (`src/data/opo/op5-m5.ts:250`); los nombres de rol son nuevos y ninguno es del canon (punto 131) | Supuesto rotulado (tag «… · supuesto», escenario «Supuesto:», voz «Un supuesto en nóminas») | R32; `video/mfa-arcedo/narration.json:163`, `:166`, `:168` (`s05-01`); `storyboard.json:92` (`s05-p2`) |
| Directiva activa de Entra ID que exige MFA resistente al *phishing* al «grupo de administración»; un técnico entra en el grupo con la sesión abierta | Pregunta 3. En `op5s1` la directiva va a los «roles de administración» (punto 123) | Supuesto, valor del fabricante: Microsoft (tag y escenario «Supuesto en Entra ID:») | R32; `video/mfa-arcedo/narration.json:242`, `:245`, `:247` (`s07-01`); `storyboard.json:124` (`s07-p3`) |

Todos estos datos son provisionales hasta que se congele cada guion. Al congelarlo, los que queden como hecho del
Consorcio pasan a las tablas de §2 a §6, con su cita, y se borran de aquí.

## 9. Contradicciones y huecos

### Contradicciones entre fuentes (no resueltas)

1. **Enlace de la oficina comarcal con la sede.** Es un /30 punto a punto dentro del bloque de la oficina, con la interfaz de la sede en `10.20.8.226` (`src/data/opo/op1-m2.ts:94`, `src/data/opo/labs-op1.ts:92`); es fibra con OSPF y una estática de respaldo (`src/data/opo/op1-m4.ts:243`); y es una VPN de capa 3 sobre MPLS con un túnel IPsec de respaldo (`src/data/opo/op1-m5.ts:119`). Un guion tiene que elegir una y decirlo.
   - En los borradores de vídeo (§8): `subredes-arcedo` sigue el /30 de la lección de direccionamiento (`video/subredes-arcedo/storyboard.json` `s05-vlsm`, con la etiqueta «plan de la lección de direccionamiento»), y `wan-wifi-arcedo`, el MPLS con respaldo IPsec de la lección de WAN (`video/wan-wifi-arcedo/storyboard.json` `s02-wan`, «diseño de la lección de WAN»). En `10.20.9.0/24` ya solo pone direcciones un borrador, `subredes-arcedo` (preguntas 1 y 2: `video/subredes-arcedo/narration.json` `s04-01` y `s06-01`); `rutas-arcedo` usaba antes `10.20.9.77` y ahora pregunta por `10.20.7.200` (`video/rutas-arcedo/narration.json` `s03-01`).
   - Borradores de los bloques 2 a 6 (2026-11-28): `ipsec-arcedo`, `sdwan-arcedo` y `mpls-sara-arcedo` siguen la versión MPLS con respaldo IPsec (R07, R09, R10; `video/sdwan-arcedo/narration.json` `s01-01`). Ninguno usa el /30 de `op1m2`.
2. **Quién encamina entre las VLAN de la sede.** Dos conmutadores de distribución de capa 3 con SVI (`src/data/opo/op1-m3.ts:190`); «hoy», un encaminador con subinterfaces por un troncal de 1 Gbit/s (`src/data/opo/op1-m3.ts:311`); y «el encaminador» que responde por `10.20.10.1` (`src/data/opo/op1-m1.ts:76`).
3. **Salida a Internet.** Un operador, una sola dirección pública y una ruta por defecto estática (`src/data/opo/op1-m2.ts:300`, `src/data/opo/op1-m4.ts:33`) frente a sistema autónomo propio, bloque público propio y dos operadores con BGP (`src/data/opo/op1-m4.ts:164`, `src/data/opo/op1-m4.ts:273`). Además, el ejemplo de NAT estático publica un servidor como `203.0.113.20` (`src/data/opo/op1-m2.ts:160`), una segunda dirección pública.
4. **Dónde están los servidores.** En la VLAN 20 de la sede, `10.20.20.0/24` (`src/data/opo/op1-m3.ts:190`), y en el CPD, `10.20.72.10` y `10.20.77.200/21` (`src/data/opo/op1-m1.ts:76`, `src/data/opo/op1-m2.ts:246`), cuando el CPD está en la propia sede (`src/data/opo/op1-m5.ts:119`). Ninguna lección dice cómo se reparten.
5. **Valdecierzo no está en la lista de sedes.** El centro de formación (`src/data/opo/op1-m4.ts:115`) no cuenta entre la sede y las tres oficinas (`src/data/opo/op1-m1.ts:21`, `src/data/opo/op1-m5.ts:119`), y la pregunta que repite su caso habla de «una oficina comarcal» (`src/data/opo/op1-m4.ts:243`).
6. **`10.20.10.0/24` tiene dos dueños.** Es una de las cuatro redes reservadas para las oficinas comarcales, de `10.20.8.0/24` a `10.20.11.0/24`, una por oficina y una de reserva (`src/data/opo/op1-m2.ts:94`), y a la vez la VLAN 10 Usuarios de la sede central (`src/data/opo/op1-m3.ts:190`; también en el recorrido MPLS, `src/data/opo/op1-m5.ts:74`). Ninguna fuente dice qué red es la de reserva.
   - El supuesto `op1s1` usa `10.20.11.0/24` para el edificio nuevo de una oficina, sin llamarlo «de reserva», para no pisar ninguna de las dos (`src/data/opo/supuestos/op1s1.ts`).

### Huecos y ambigüedades

7. **Enlaces entre encaminadores.** Uno se numera `10.20.255.0/31` (`src/data/opo/op1-m2.ts:330`); los siguientes saltos del encaminador central son `10.20.255.2`, `.6`, `.10` y `.14`, de cuatro en cuatro y sin máscara (`src/data/opo/op1-m4.ts:34`). No se dice qué prefijo usan esos enlaces. Además, `10.20.255.1`, `.3`, `.9` y `.200` son Router ID en un ejercicio (`src/data/opo/op1-m4.ts:258`).
8. **La MAC `00:00:5e:00:53:01`** es la de la puerta de enlace de la VLAN 10 (`src/data/opo/op1-m1.ts:76`) y también una entrada estática de la VLAN 99 en P24 (`src/data/opo/op1-m3.ts:39`). Puede ser el mismo equipo, pero no se dice.
9. **La VLAN 40 Impresoras no tiene subred** (`src/data/opo/op1-m3.ts:190`), y `10.20.40.0/22`, que tentaría por el número, es Valdecierzo (`src/data/opo/op1-m4.ts:115`).
10. **Puertas de enlace de la oficina sin fijar.** En el laboratorio, `10.20.8.1`, `.129` y `.193` son equipos finales (`src/data/opo/labs-op1.ts:87`, `src/data/opo/labs-op1.ts:57`, `src/data/opo/labs-op1.ts:77`). Tampoco hay números de VLAN para las oficinas: la lección solo dice que cada subred del plan se convierte en una VLAN (`src/data/opo/op1-m2.ts:238`).
11. **`10.20.10.25` se repite:** es el puesto de la sede (`src/data/opo/op1-m1.ts:76`) y el equipo A del laboratorio (`src/data/opo/labs-op1.ts:122`). Ninguna fuente dice si es el mismo.
12. **Redes sin dueño.** `10.20.12.x` (`src/data/opo/op1-m4.ts:35`) y `10.20.16.0/24` a `10.20.23.0/24` (`src/data/opo/op1-m2.ts:290`) aparecen en tablas y preguntas sin decir qué son.
13. **Nunca se fija:** un prefijo IPv6 del Consorcio, direcciones de `192.0.2.0/24` o `198.51.100.0/24` (salvo `198.51.100.77`, dato del supuesto `op6s2`, punto 18, y los resolutores del operador `198.51.100.53` y `198.51.100.54`, hecho de `op3`, §7c), un número de AS, números de área de OSPF, puertas de enlace de las VLAN 30 y 99, un controlador de WLAN, un SSID, canales de los AP del Consorcio, conmutadores PoE concretos ni nombres de las oficinas comarcales.
14. **Solo hipótesis:** el CPD de respaldo (`src/data/opo/op1-m5.ts:119`, `src/data/opo/op1-m5.ts:124`) y las tres áreas de OSPF (`src/data/opo/op1-m4.ts:144`). No se pueden enseñar como algo que ya existe.

### Bloque op6 (ENS y normativa)

15. **Cuatro sistemas «en ALTA» que el resto del bloque no conoce.** El laboratorio `opl6a` da doce sistemas «del Consorcio» y cuatro salen ALTA: expedientes de contratación, telefonía IP de las oficinas, contabilidad y tesorería, y gestión de personal (`src/data/opo/labs-op6.ts:84`, `src/data/opo/labs-op6.ts:94`, `src/data/opo/labs-op6.ts:104`, `src/data/opo/labs-op6.ts:114`). Ninguna otra pieza fija esos sistemas ni su categoría, y `op6m3` habla de «un sistema hipotético con alguna dimensión en ALTO» (`src/data/opo/op6-m3.ts:158`), lo que sugiere que el Consorcio no tiene ninguno. Hueco: los doce de `opl6a` son sistemas de ejemplo, no canónicos, salvo nóminas y web informativa (ver punto 16); un guion no debe presentarlos como el inventario del Consorcio.
   - **Resuelto (2026-11-26).** «Expedientes de contratación» sale del laboratorio y lo sustituye el «portafirmas electrónico de resoluciones» (I ALTO, ALTA), que no es ninguno de los sistemas canónicos (`src/data/opo/labs-op6.ts:84`). El `brief` de `opl6a` dice ahora que, salvo nóminas y la web informativa, las valoraciones son supuestas para el ejercicio (`src/data/opo/labs-op6.ts:17`). Telefonía IP, contabilidad y personal siguen en ALTA como sistemas de ejercicio, no del inventario del Consorcio.
16. **Expedientes: MEDIA o ALTA.** `op6m2` categoriza el sistema de expedientes como MEDIA, con la integridad en MEDIO (`src/data/opo/op6-m2.ts:324`); `opl6a` pone a «gestión de expedientes de contratación» con la integridad en ALTO y categoría ALTA (`src/data/opo/labs-op6.ts:84`, `src/data/opo/labs-op6.ts:85`). Tampoco coinciden en nóminas: la lección da la trazabilidad en BAJO (`src/data/opo/op6-m2.ts:124`) y el laboratorio en MEDIO (`src/data/opo/labs-op6.ts:79`); la categoría, MEDIA, es la misma. En la web informativa sí coinciden: BÁSICA y T BAJO (`src/data/opo/op6-m2.ts:158`, `src/data/opo/labs-op6.ts:74`).
   - **Resuelto (2026-11-26).** El laboratorio ya no tiene un sistema de expedientes (punto 15), y nóminas lleva T en BAJO, como la lección; la categoría sigue siendo MEDIA (`src/data/opo/labs-op6.ts:79`).
17. **El registro electrónico, ¿sistema aparte o servicio de la sede?** `op6s1` lo valora como un servicio de la sede electrónica, dentro de un sistema MEDIA que se audita por primera vez para la certificación (`src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/supuestos/op6s1.ts:190`). `op6s2`, `op6m3` y `op6m4` lo tratan como un sistema propio, de categoría MEDIA, y `op6m4` dice que superó su auditoría ordinaria hace ocho meses (`src/data/opo/supuestos/op6s2.ts:101`, `src/data/opo/op6-m3.ts:350`, `src/data/opo/op6-m4.ts:299`). Además, `op6m1` habla de la Declaración de Aplicabilidad «del registro electrónico» (`src/data/opo/op6-m1.ts:148`). Los niveles del registro no se contradicen: D MEDIO (`src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/supuestos/op6s2.ts:101`) y T BAJO (`src/data/opo/supuestos/op6s1.ts:125`, `src/data/opo/op6-m3.ts:350`). Tampoco encajan las copias: la auditoría de la sede anota copias sin pruebas de recuperación (`src/data/opo/supuestos/op6s1.ts:196`), y el informe de `op6s2` dice que la última prueba de las copias del registro salió bien hace tres meses (`src/data/opo/supuestos/op6s2.ts:187`).
   - **Resuelto (2026-11-26).** El registro electrónico de entrada es un sistema propio (MEDIA) y la sede da acceso a él: `op6s1` lo dice en el memorando y valora el servicio «Acceso al registro electrónico» (`src/data/opo/supuestos/op6s1.ts:88`, `src/data/opo/supuestos/op6s1.ts:125`). La auditoría de hace ocho meses de `op6m4` es la del registro y la de `op6s1` es la primera de la sede; ninguna frase las une. Copias: `op6s2` dice ahora que las pruebas de recuperación de las copias del registro empezaron después de que la auditoría de la sede echara en falta las suyas, y que la última, hace tres meses, salió bien (`src/data/opo/supuestos/op6s2.ts:187`). Eso pone el supuesto `op6s1` más de tres meses antes que `op6s2`.
18. **Servidores del registro en la VLAN 20, «en el CPD».** `op6s2` pone REG-APP y REG-DOC en `10.20.20.30` y `10.20.20.31`, dentro de la VLAN 20 Servidores de la sede (§5), y a la vez «en el CPD de la sede» (`src/data/opo/supuestos/op6s2.ts:102`), cuando el canon sitúa el CPD en `10.20.72.0/21` (§3). Es el punto 4 con un ejemplo más. También hay que tratar como datos del supuesto, no del Consorcio, a `198.51.100.77` (dirección de documentación permitida), `adm-reg` y los 46 servidores del CPD.
   - **Resuelto (2026-11-26).** REG-APP y REG-DOC pasan a `10.20.72.30` y `10.20.72.31`, dentro del CPD `10.20.72.0/21` y sin chocar con `10.20.72.10` ni `10.20.77.200`, en la ficha, el registro del cortafuegos y la explicación de f1t3 (`src/data/opo/supuestos/op6s2.ts:83`–`86`, `src/data/opo/supuestos/op6s2.ts:102`, `src/data/opo/supuestos/op6s2.ts:268`). La ficha sigue siendo la única pieza que une dirección y servidor, así que los `cite` de f1t3 y f4t2 no cambian. `198.51.100.77`, `adm-reg` y los 46 servidores siguen siendo datos del supuesto.
19. **Valdecierzo sí cuenta como sede del Consorcio, solo aquí.** `op6m1` lo incluye en la lista de sedes junto a la central, el CPD y las tres oficinas (`src/data/opo/op6-m1.ts:23`); `op1` no (punto 5). No se resuelve. `op6s2` le da además un uso nuevo, el soporte desconectado de las copias semanales (`src/data/opo/supuestos/op6s2.ts:187`).
   - **Resuelto (2026-11-26).** `op6m1` describe ahora una sede central con su CPD y tres oficinas comarcales, y aparte un centro de formación en Valdecierzo «que no es una sede ni una oficina» (`src/data/opo/op6-m1.ts:23`). El uso de Valdecierzo para las copias semanales de `op6s2` se mantiene.
20. **Cronología.** El canon dice que no hay cronología (§7); `op6s2` fija un lunes con horas minuto a minuto y un jueves anterior (`src/data/opo/supuestos/op6s2.ts:64`, `src/data/opo/supuestos/op6s2.ts:205`), y `op6m4` una auditoría «hace ocho meses» (`src/data/opo/op6-m4.ts:299`), sin ninguna fecha.
   - **Dos lunes con el registro de entrada.** El del cifrado de `op6s2` (que repite `video/remoto-arcedo` en su gancho) y el del portátil perdido de una oficina comarcal, con una copia del registro (`src/data/opo/op6-m5.ts:130`, que §7b recoge sin el «un lunes»; lo repite `video/datos-arcedo`). Son dos episodios distintos y ninguna pieza los relaciona; un guion que use los dos tiene que separarlos.
21. **La red de las oficinas comarcales.** El acta del jefe de `op6` manda revisar «la red de las oficinas comarcales antes de la próxima auditoría» (`src/data/opo/sections.ts:92`), y `op6m4` pone esa infraestructura en manos de una empresa contratada (`src/data/opo/op6-m4.ts:359`); en `op1` la red de las oficinas es la «heredada» del jefe PLANO EN BLANCO (§7). Ninguna pieza dice si el acta apunta a ese problema.
22. **Huecos del bloque.** Nunca se fija: qué órgano aprueba la política de seguridad (`src/data/opo/op6-m6.ts:131`, `src/data/opo/op6-m6.ts:132`); cuántas personas emplea el Consorcio (`src/data/opo/op6-m5.ts:98`); quién es el DPD ni si es de plantilla o por contrato (`src/data/opo/op6-m5.ts:150`); el nombre de ninguna empresa contratada ni si son una o varias (§7b); el nombre de la comunidad autónoma.

Añadidos el 2026-11-28 con las fichas de los siete vídeos de op6 (R21–R27) y la pasada de coherencia entre vídeos. Abiertos.

64. **Lo que dice la política sobre el comité.** `op6m6` dice que la política del Consorcio «nombra al Comité de Seguridad de la Información y a los cuatro responsables» (`src/data/opo/op6-m6.ts:95`), pero la auditoría de la sede (`op6s1`) anota la no conformidad «org.1: la política no recoge la estructura del comité» (§7b) y un check de `op6m1` plantea el mismo hueco (`src/data/opo/op6-m1.ts:116`). Encaja si nombrar el comité no es describir su estructura, pero ninguna pieza lo dice. `video/gobierno-arcedo` dice que la política «tiene que decir» quién se sienta en él (no que ya lo diga), y su pregunta 1 da por hecho que esa auditoría «ya ha comprobado que la política define los roles» (`video/gobierno-arcedo/narration.json` `s03-01`): compatible con org.1 solo si los roles son los cuatro responsables y no la composición del comité (R26).
   - **Resuelto (2026-11-28): manda `op6s1`.** La fila de org.1 de `op6m6` dice ahora que la política define los roles de los cuatro responsables y debe recoger además la estructura y composición del Comité, y que en `op6s1` la auditoría de la sede anota que todavía no la recoge (no conformidad de org.1). El check de `op6-m6.ts:74` habla de otro borrador hipotético que sí cumple org.1. Encaja con el check de `op6m1` y con el anexo III 1.1.a.
65. **Qué aprueba el Comité.** La lección le da a la Unidad la tarea de presentarle indicadores («es natural… aunque la norma no lo exige», `src/data/opo/op6-m6.ts:158`) y en `op6s2` el Comité se reúne y reparte tareas, pero ninguna pieza dice qué aprueba. Junto con el punto 22 (el órgano que aprueba la política sigue sin nombre), un guion no debe decir que el Comité aprueba la política (R26).
66. **Revisión anual del análisis de riesgos: solo la constata la auditoría de MEDIA y ALTA.** `video/gobierno-arcedo` dice que la auditoría la comprueba «en los sistemas que se auditan» y rotula «MEDIA y ALTA» (anexo III, 1.1.d). Las lecciones la presentan como plazo general (`src/data/opo/op6-m6.ts:164`, `src/data/opo/op6-m4.ts:261`). Aviso para las lecciones (R26).
   - **Resuelto (2026-11-28).** `op6-m4.ts:261` y `op6-m6.ts:164` (y la frase de `op6-m6.ts:142`) atan ahora el plazo anual a la auditoría de MEDIA y ALTA y recuerdan que la BÁSICA no se audita (anexo III 2.1).
67. **El Consorcio y el art. 12.5.** El Consorcio es «Provincial», pero ninguna pieza dice si es la entidad comarcal o provincial que asume la seguridad de los municipios y les hace una política común. `video/ens-arcedo` lo evita: su pregunta 3 es de un ayuntamiento sin relación con el Consorcio (R21).
68. **El punto de contacto (POC) de las empresas contratadas.** Ninguna pieza dice si las empresas de §7b (infraestructura de las oficinas, plataforma del registro, nóminas, formación, vigilancia de la red) ni la de mantenimiento del CPD (punto 45) han designado su POC del art. 13.5. `video/ens-arcedo` solo pregunta qué deben designar (R21).
69. **El «nuevo» contrato de vigilancia de la red.** La pregunta de `src/data/opo/op6-m6.ts:54` habla del pliego del «nuevo contrato de vigilancia de la red», y la pregunta 4 de `video/ens-arcedo` dice que el Consorcio «adjudica a una empresa el nuevo contrato» (`video/ens-arcedo/narration.json` `s09-01`). En `op4s2`, la empresa de vigilancia ya avisa del cambio de MAC a las 02:18 del jueves (§7d). No chocan si el contrato nuevo sustituye o renueva al que ya hay, pero ninguna pieza lo dice, ni si la adjudicataria es la misma empresa (pasada de coherencia).
70. **Un informe de auditoría con «fallos de configuración en el CPD».** `video/ens-arcedo` pone en el organigrama del Consorcio, junto a la Unidad y sin rótulo de ejemplo, un informe «auditoría · fallos de configuración en el CPD» (`video/ens-arcedo/storyboard.json` `s10-separacion`). Sale de una frase condicional de la lección («cuando la Unidad… analiza un informe de auditoría que señala fallos de configuración en el CPD», `src/data/opo/op6-m1.ts:148`). Ninguna auditoría del canon trae ese hallazgo: la de la sede (`op6s1`) tiene op.cont.1, mp.info.6 y org.1 y una observación en mp.info.4, y de la ordinaria del registro de hace ocho meses no se da el resultado (§7b). Propuesta: rotular el informe «ejemplo de la lección» (pasada de coherencia).
71. **El responsable del servicio de nóminas.** La lección dice «cada servicio, su responsable del servicio» y solo nombra a la Secretaría General para la sede electrónica y el registro (`src/data/opo/op6-m2.ts:165`). La pregunta 3 de `video/categoria-arcedo` dice «el responsable de ese servicio» sin nombrarlo; si un guion necesita hacerlo, es un hueco (R22).
72. **Trazabilidad de la web informativa.** §7b da a la web «sin nivel en C; I, A y D en BAJO» y no dice nada de la T; `op6m2` tampoco la valora en el texto (solo C, I, A y D, `src/data/opo/op6-m2.ts:158`) y `opl6a` la pone en BAJO (`src/data/opo/labs-op6.ts:74`). El punto 16 dice que lección y laboratorio «coinciden» en T BAJO: la T solo está en el laboratorio. Propuesta: añadir a esa fila de §7b «T BAJO (laboratorio `opl6a`)». Ningún vídeo dibuja la T de la web (R22).
73. **`mp.if.6` y el CPD compartido.** La pregunta 2 de `video/medidas-arcedo` dice que el anexo II no exige `mp.if.6` (inundaciones) a nóminas, porque su D es BAJO; en el mismo CPD de la sede están la sede electrónica y el registro, los dos con D MEDIO (§7b), a los que sí se les exige. La sala tendrá esa protección de todos modos; el vídeo pone una nota bajo `mp.if.6` («lo que la fila pide a este sistema») para que no se lea como «el CPD no se protege» (R23).
74. **Nóminas: declaración de aplicabilidad, auditoría y empresa.** Ninguna pieza dice si nóminas tiene ya una Declaración de Aplicabilidad firmada (solo constan la del registro, `src/data/opo/op6-m1.ts:148`, y la de la sede, `op6s1`) ni si ha pasado su auditoría (solo que se acredita así, `src/data/opo/op6-m4.ts:52`). Los vídeos casan entre sí si se leen en orden: `video/medidas-arcedo` enseña la declaración «en borrador» y, como ejemplo, una auditora que revisa los accesos de nóminas, y `video/conformidad-arcedo` rotula nóminas «Certificación de Conformidad · pendiente de auditoría». Con eso hay tres sistemas MEDIA con historias de auditoría distintas: el registro (ordinaria hace ocho meses), la sede (primera certificación, `op6s1`) y nóminas (pendiente); la pregunta 2 de `conformidad` no nombra su sistema para no añadir una cuarta. Tampoco se dice qué hace la empresa de nóminas: «gestionar sus nóminas» (`src/data/opo/op6-m5.ts:343`) no aclara si opera el sistema del CPD o presta el servicio fuera, y la lección solo la pone como encargada «si el Consorcio contrata» (`src/data/opo/op6-m5.ts:89`), aunque `op6m5q8` dice que la contrata; `video/datos-arcedo` la trata como existente en la voz y pone su subcontrata como pregunta de ejemplo. Y su estado no es el mismo en los dos vídeos: `video/medidas-arcedo` la da como hecho («las gestiona una empresa contratada», como §7b), y `video/datos-arcedo` la rotula «empresa contratada · gestión de nóminas · supuesto de la lección» (`video/datos-arcedo/storyboard.json` `s06-encargo`). Conviene elegir uno (R23, R24, R25, pasada de coherencia).
75. **El distintivo de la web informativa.** `video/conformidad-arcedo` abre con la web luciendo en su pie un Distintivo de Declaración de Conformidad que firma el propio Consorcio (`video/conformidad-arcedo/narration.json` `s01-01`). Es coherente con su categoría BÁSICA y su autoevaluación (§7b), pero ninguna lección dice que ya lo tenga; queda como hecho del vídeo hasta que se congele (R24).
76. **Base jurídica de las inscripciones de Valdecierzo.** Ninguna pieza la fija; la pregunta 2 de `video/datos-arcedo` la da como supuesto (misión de interés público) para que quepa la oposición. Si otra pieza la fija como obligación legal, esa pregunta tendría que cambiar de tratamiento (R25).
77. **Con qué firma el Consorcio los justificantes del registro.** La lección deja abiertas las dos vías del art. 42 (`src/data/opo/op6-m7.ts:164`) y `video/firma-arcedo` no elige. Pero ya hay dos supuestos que eligen el sello: `op6s1` (`src/data/opo/supuestos/op6s1.ts:366`) y `op4s1`, donde cada nodo del registro firma el justificante con el certificado del sello electrónico del Consorcio (§7d). La ficha R27 solo cita el primero. No es contradicción; si se quiere, el sello puede pasar a hecho del Consorcio (R27, pasada de coherencia).
78. **«Sello = persona jurídica».** Vale para el eIDAS (arts. 3.24 y 3.25); la Ley 40/2015 habla de sello «de administración, órgano u organismo» (`src/data/opo/op6-m7.ts:154`, `:212`). `video/firma-arcedo` dice «las organizaciones sellan», que cubre los dos sentidos (R27).

Añadidos el 2026-12-02 con la ampliación de `video/medidas-arcedo` (R23).

147. **La fila de `mp.com.4`, en dos vídeos.** `video/medidas-arcedo` pregunta por la celda de ALTA con R3 ya puesto (pregunta 3, `video/medidas-arcedo/narration.json` `s07-01`) y `video/campus-arcedo` enseña las tres celdas (`video/campus-arcedo/storyboard.json` `s12-ens`). R23 pide que `campus` no pregunte también qué falta con R3 puesto.
   - **Comprobado (2026-12-02).** Las cinco preguntas de `campus-arcedo` son de otras cosas, y los dos vídeos dan la misma celda de ALTA («+ [R2 o R3] + R4»). Si una cambia, la otra tiene que seguirla.
148. **Corregido en el PR 165 (2026-12-02). La pregunta 2 de `medidas-arcedo` y el banco.** `ob-op6-015` pregunta por `mp.if.5` y `mp.if.6` en nóminas, con D en BAJO (`src/data/opo/bank/op6.ts:229`), y comparte sistema y medida con la pregunta 2 del vídeo (`op.ext.1` y `mp.if.6`, `video/medidas-arcedo/narration.json` `s05-01`), que es anterior. La pregunta se queda como está; el ítem del banco pasa a `mp.info.2` y `mp.info.4` (R23).

### Bloque op3 (servicios de red)

23. **«El resto de equipos se sincroniza con NTP1/NTP2»: resuelto en parte.** La frase simplificada (resumen del controlador de op3: «el resto de equipos se sincroniza con ellos») es cierta solo para los equipos fuera del dominio (`src/data/opo/op3-m4.ts:143`); los miembros del dominio, incluidos DHCP1, DHCP2 y DC2, siguen la jerarquía de Windows (`src/data/opo/op3-m4.ts:142`, `src/data/opo/supuestos/op3s1.ts:131`). Corregido: la lección de hora dice ahora que todo lo demás se sincroniza con ellos «directamente o a través de la jerarquía del dominio» (`src/data/opo/op3-m4.ts:134`), y las dos preguntas de la opción 42 hablan de las impresoras y demás equipos que no son del dominio y toman su configuración por DHCP (`src/data/opo/op3-m3.ts:349`, `src/data/opo/op3-m4.ts:322`), como el recuadro de la lección (`src/data/opo/op3-m4.ts:150`). De qué equipo toman la hora los puestos de la sede: `op3s2` dice que de un controlador del dominio y, con DC2 sin sincronizar, de DC1, rotulado como comportamiento de Windows (`src/data/opo/supuestos/op3s2.ts:110`). Sigue abierto para otras piezas: un guion debe separar «fuera del dominio, directo a NTP1/NTP2» de «miembros del dominio, por la jerarquía de Windows».
   - **Estaba abierto en dos sitios (2026-11-28; ya corregido, ver abajo).** El callout del Consorcio de la lección de DHCP dice que DHCP1 y DHCP2 «sincronizan con los NTP internos `10.20.72.41` y `10.20.72.42`» (`src/data/opo/op3-m3.ts:212`), y la explicación de un ítem de `opl3c`, que «Todos los equipos deben sincronizarse con 10.20.72.41 y 10.20.72.42» (`src/data/opo/labs-op3.ts:224`). `video/hora-arcedo` separa las dos ramas y `video/dhcp-arcedo` no dice de dónde toman la hora los servidores (R13, R14). Propuestas: en `op3-m3.ts:212`, «los dos tienen la hora sincronizada por la jerarquía del dominio, que parte de NTP1 y NTP2»; en `labs-op3.ts:224`, «directamente o a través de la jerarquía del dominio», como `src/data/opo/op3-m4.ts:134`.
   - **Resuelto (2026-11-28, PR de erratas).** `op3-m3.ts:212` dice ahora que DHCP1 y DHCP2 «tienen la hora sincronizada por la jerarquía del dominio, que parte de los NTP internos», y `labs-op3.ts:224`, «directamente o a través de la jerarquía del dominio».
24. **Emulador de PDC: DC1 o DC2. Resuelto.** La lección lo dejaba abierto, «DC1 o DC2»; ahora fija DC1 (`src/data/opo/op3-m4.ts:141`), como los dos supuestos (`src/data/opo/supuestos/op3s1.ts:24`, `src/data/opo/supuestos/op3s2.ts:20`), y nombra a DC2 entre los miembros del dominio (`src/data/opo/op3-m4.ts:142`). DC1 es el canónico.
25. **Una sola dirección pública frente a tres usos.** `203.0.113.10` hace de dirección de salida de los 200 puestos (PAT, `src/data/opo/op1-m2.ts:300`) y ahora además sirve `www` y `correo` con reenvío de puertos (`src/data/opo/op3-m1.ts:178`, `src/data/opo/op3-m1.ts:184`), mientras que `op1m2` publica un servidor como `203.0.113.20` (`src/data/opo/op1-m2.ts:160`, punto 3). Dónde está el servidor de correo tras el reenvío no se dice: ninguna pieza le da dirección interna.
26. **VRRP solo en la VLAN 50.** `op3s1` pone VRRP únicamente en la VLAN 50 del anexo, con `10.20.50.1` virtual, como decisión del escenario («solo en esta VLAN», `src/data/opo/supuestos/op3s1.ts:16`, `src/data/opo/supuestos/op3s1.ts:17`). El borrador de vídeo `rutas-arcedo` monta VRRP en Servidores (`10.20.20.0/24`) con `10.20.20.1` como IP virtual (§8, `video/rutas-arcedo/storyboard.json` `s11-vrrp`), rotulado como montaje de ejemplo: no coinciden y el vídeo no debe presentarse como la configuración del Consorcio. La nota de §6 («VRRP / HSRP: ningún dato del Consorcio») queda matizada solo para la VLAN 50, y en un supuesto.
27. **La reserva `10.20.10.200` de la VLAN 10. Resuelto.** Era de una impresora de la planta 2, que chocaba con la VLAN 40 Impresoras de §5 (punto 9). Ahora es del equipo de videoconferencia de la sala de reuniones, un equipo de usuarios dentro del ámbito de la VLAN 10 (`src/data/opo/op3-m3.ts:129`).
28. **El reloj atrasado o adelantado de los dos supuestos.** En `op3s1`, DHCP2 va 250 s por detrás con su reloj local (`src/data/opo/supuestos/op3s1.ts:520`); en `op3s2`, DC2 va 400 s adelantado (`src/data/opo/supuestos/op3s2.ts:8`–`10`). Son dos averías de dos supuestos distintos, no la misma, y no hay una cronología común entre ambos (punto 20). Un guion tiene que elegir uno.
29. **Fecha y direcciones de ejercicio.** El SERIAL `2026112601` (`src/data/opo/op3-m1.ts:168`) es una fecha, y §7 dice que el escenario no tiene cronología (punto 20). Las direcciones de equipo `10.20.10.137`, `.143`, `.157` y `.212` y `10.20.9.57` y `.64` son datos de ejercicio dentro de los ámbitos, no equipos con nombre del Consorcio.
30. **`10.20.9.0/24` tiene dos repartos.** `op3s2` fija la oficina comarcal en `10.20.9.0/24`, con puerta `10.20.9.1` e intervalo `10.20.9.20`–`10.20.9.120` (`src/data/opo/supuestos/op3s2.ts:13`, `src/data/opo/supuestos/op3s2.ts:14`, `src/data/opo/supuestos/op3s2.ts:15`). El borrador de vídeo `subredes-arcedo` (rama no fusionada `video-redes-guiones`) reparte esa misma red en `10.20.9.0/26` y `10.20.9.64/27` en «otra oficina comarcal», como ejemplo rotulado (§8, `video/subredes-arcedo/narration.json` `s06-01`), y usa `10.20.9.203/28` en la pregunta 1. Los dos usos no caben a la vez (el intervalo hasta `.120` cruza el `/27` de `.64` a `.95` y llega a la zona de `.96`). Se resuelve con el rótulo del vídeo («otra oficina»), pero el punto 1 sigue siendo válido: ninguna fuente dice qué oficina usa cuál.

Añadidos el 2026-11-28 con las fichas de los cinco vídeos de op3 (R11–R15). Abiertos.

79. **El resolutor de la vecina.** La lección solo dice que la vecina usa «el resolutor recursivo del operador» (`src/data/opo/op3-m1.ts:72`); los resolutores del operador del Consorcio, `198.51.100.53` y `.54` (§7c), son otra cosa (los que reciben lo que reenvían DC1 y DC2). `video/dns-arcedo` no le pone dirección al de la vecina para no mezclarlos (R11).
80. **TTL de un día frente a una hora.** El ejemplo del cambio de dirección de la lección supone «su TTL es de un día» (`src/data/opo/op3-m1.ts:117`), mientras que la zona del Consorcio da 3600 s a `www` (`src/data/opo/op3-m1.ts:178`). El párrafo es condicional y `video/dns-arcedo` usa la hora de la zona. Propuesta opcional: «si su TTL fuera de un día» (R11).
   - **Resuelto (2026-11-28):** la lección dice ahora «si su TTL fuera de un día».
81. **Los SRV del Consorcio son un ejemplo.** El bloque de código de la lección se titula «(ejemplo)» (`src/data/opo/op3-m2.ts:71`), así que no está fijado que DC1 y DC2 tengan prioridad 0 y peso 100. `video/dns-ad-arcedo` lo dice así en la voz y en el rótulo, y su pregunta 2 cambia la prioridad de DC2 como supuesto (R12).
82. **DNSSEC y DNS cifrado en el Consorcio, sin fijar.** La lección solo habla en condicional de firmar `arcedo.example` (`src/data/opo/op3-m2.ts:149`) y de ofrecer DoT o DoH desde el resolutor de la casa (`src/data/opo/op3-m2.ts:191`). Ningún guion debe enseñarlos como desplegados (R12).
83. **Dos nombres para el servidor de expedientes.** Dentro es `expedientes.ad.arcedo.example` (`src/data/opo/labs-op3.ts:202`); `video/dns-ad-arcedo` usa `expedientes.arcedo.example` solo como el registro equivocado de su pregunta 1. No choca, pero un guion que enseñe el nombre bueno tiene que usar el de `ad.arcedo.example` (R12).
84. **Estrato de las referencias públicas.** La lección solo dice «servidores públicos de referencia» (`src/data/opo/op3-m4.ts:140`); que sean de estrato 1 y que NTP1 y NTP2 anuncien el 2 sale de los dos supuestos (`src/data/opo/supuestos/op3s1.ts:23`, `src/data/opo/supuestos/op3s2.ts:23`–`24`) y de §7c. `video/hora-arcedo` lo dice en la voz (s02-04); si se prefiere atarlo a la lección, la frase pasaría a «así que los suyos están un escalón por debajo» (R14).
85. **Dónde está el PAC.** Ninguna fuente da el nombre del servidor interno ni la URL del archivo: solo «la URL concreta del archivo PAC… en un servidor interno controlado por el Servicio de Informática y Comunicaciones» (`src/data/opo/op3-m5.ts:150`) y el título `proxy.pac` (`src/data/opo/op3-m5.ts:125`). `video/proxy-arcedo` enseña solo `proxy.pac` y «servidor interno», y no usa el archivo «que el Consorcio ya no publica» del cierre del jefe. Ojo con las citas a `sections.ts`: hoy los nombres en clave están en las líneas 49 (op1), 68 (op2), 87 (op3), 106 (op4) y 125 (op6). Las de §7e están bien; las de §7 se han movido unas tres líneas y las de §7b (op6, `:88`–`92`), §7c (op3, `:68`–`73`) y §7d (op4, `:87`–`92`) apuntan a otro jefe, así que hay que repasarlas (R15, pasada de coherencia).
86. **Qué tomas tienen 802.1X.** §7c dice «en los puestos de la VLAN 10»; no se fija si lo tienen todas las tomas de las plantas, ni si hay VLAN de invitados o autenticación por MAC para equipos sin cliente (la lección dice que algunos productos lo ofrecen, `src/data/opo/op3-m5.ts:203`), ni el método EAP de los puestos. `video/proxy-arcedo` lo resuelve con un gancho rotulado «supuesto de ejemplo» y sin VLAN de invitados (R15).
87. **El proxy inverso del Consorcio.** `op3m5` lo da como «Ejemplo: un proxy inverso delante de una aplicación del CPD publicada en Internet» (`src/data/opo/op3-m5.ts:29`), mientras que op4 fija la pareja de ADC como lo único que se ve desde Internet y la trata como *gateway* de la RFC 9110 (`src/data/opo/op4-m2.ts:21`, `src/data/opo/op4-m5.ts:36`, §7d). `video/proxy-arcedo` ya la presenta como el equipo del Consorcio que publica la sede. No chocan. Propuesta: en `op3-m5.ts:29`, «Los balanceadores del CPD que publican la web y la sede electrónica (lección op4m2)» (R15).
   - **Resuelto (2026-11-28):** la fila de `op3-m5.ts:29` dice ahora «Los balanceadores del CPD que publican la web y la sede electrónica (lección `op4m2`)».

Los puntos 134 a 139 salen del guion `video/gestion-arcedo` (op3m6, §8), del apartado «Para el registro §9» de su ficha
`R33` (`docs/superpowers/plans/fichas-redes/R33-op3m6.md`) en su versión del 2026-12-01, tras la segunda revisión de exactitud.
El guion sigue sin congelar. Los puntos 134, 135, 138 y 139 son erratas de la lección: por decisión del coordinador quedan
**pendientes** y no se tocó `src/` en la rama del guion. Ninguno está resuelto. La ampliación de este guion (2026-12-02) no añade puntos;
las escenas y los segmentos que se citan llevan ya su numeración.

134. **Corregido en el PR 165 (2026-12-02). Errata: sentido del flujo del ejemplo IPFIX.** La lección lee el registro como «el puesto 10.20.10.143 descargó unos 48 MB a través del proxy 10.20.72.50:8080» (`src/data/opo/op3-m6.ts:243`), pero el registro tiene `sourceIPv4Address 10.20.10.143`, `destinationIPv4Address 10.20.72.50` y puerto de destino 8080 (`src/data/opo/op3-m6.ts:233`–`236`). Con la clave de flujo de la propia lección, que distingue origen y destino (`src/data/opo/op3-m6.ts:221`), esos 48 211 337 octetos van **del puesto al proxy**, que parece una subida y no una descarga (para NetFlow v9 la RFC 3954 define el flujo como «unidirectional», `docs/superpowers/sources/2026-11-30-gcti-fuentes.md` [F11]; para la RFC 7011 el dosier no recoge esa palabra). Puede que la lección pensara en un registro bidireccional, pero no lo dice. `video/gestion-arcedo` no da sentido («un puesto de la sede hablando con el proxy», `video/gestion-arcedo/narration.json:441`, `s10-06`) y el `goal` de `s10-flujos` pide no dibujar la flecha de descarga. Propuesta: en `:243`, «el puesto 10.20.10.143 envió unos 48 MB hacia el proxy…», o invertir origen y destino en `:233`–`236` (origen `10.20.72.50`, puerto de origen 8080) si se quiere una descarga.
135. **Corregido en el PR 165 (2026-12-02). Errata: «ningún flujo trae contenido».** La lección lo afirma sin matiz: «Lo que ningún flujo trae es el **contenido**: solo cabeceras y contadores» (`src/data/opo/op3-m6.ts:225`); lo repiten la tarjeta `fco336` («No llevan contenido», `src/data/opo/op3-cards.ts:51`) y la explicación de q8 (`src/data/opo/op3-m6.ts:407`–`408`). El dosier de GCTI dice que eso no se puede afirmar con la RFC 7011 y que el registro de la IANA tiene elementos opcionales con contenido, `ipPayloadPacketSection` (IE 314) y `dataLinkFrameSection` (IE 315) (`docs/superpowers/sources/2026-11-30-gcti-fuentes.md` [F12], [F23]). La lección s1m6 de GCTI dice «Normalmente» en su tabla y, en su párrafo de IPFIX, que hay elementos opcionales que pueden llevar trozos del paquete, pero «nunca contenido» en su resumen (registro de VELVET CICADA, §5 punto 73). El vídeo dice «normalmente sin el contenido» (`video/gestion-arcedo/narration.json:429`, `s10-04`) y ninguna pregunta depende de ello. Propuesta: «normalmente» en `:225`, `fco336` y q8.
136. **Las fuentes de op3m6, sin dosier.** El dosier de op3 (`docs/superpowers/sources/2026-11-26-op3-fuentes.md`, 2026-11-26) es anterior a la lección y no tiene entradas de SNMP, syslog ni flujos (cero coincidencias de «snmp», «syslog», «ipfix» y «netflow»); la lección cita las RFC (2578, 2863, 3411–3418, 3826, 5424–5426, 6353, 7011, 7860) sin un dosier que las respalde. Las dos revisiones de exactitud de `video/gestion-arcedo` (2026-12-01) contrastaron el guion con las RFC y de ahí salen los puntos 138 y 139; sigue abierto que el bloque no tiene dosier para estos temas.
137. **Qué interfaz es cuál en DIST1.** La lección usa `ifInOctets.10` / `ifHCInOctets.10` (ifIndex 10, unos 50 Mbit/s, `src/data/opo/op3-m6.ts:47`–`63`), «el enlace de 1 Gbit/s de DIST1 hacia el CPD» (check, `src/data/opo/op3-m6.ts:70`) y la «Interfaz 1/0/24» del aviso syslog (`src/data/opo/op3-m6.ts:164`), sin decir si alguna es la misma ni qué velocidad tiene la 10. §7e («Sede, CPD y gestión») no fija cómo se une el CPD con DIST1 y DIST2 (`src/data/opo/op2-m1.ts:48`). `video/gestion-arcedo` no los une: dice «una interfaz de la sede», sin velocidad. Sin fijar.
138. **Corregido en el PR 165 (2026-12-02). Errata: umbral de los contadores de 64 bits.** La lección dice que son obligatorios «por encima de **20 Mbit/s**, los de octetos» (`src/data/opo/op3-m6.ts:42`) y la tarjeta `fco332` lo repite (`src/data/opo/op3-cards.ts:47`); en la RFC 2863 el umbral es la velocidad de la **interfaz** (ifSpeed), no el tráfico, y lo obligatorio es que el agente implemente el contador (hallazgo 2 de la revisión de exactitud de `R33`). Propuesta: «en interfaces de más de 20 Mbit/s, los de octetos; desde 650 Mbit/s, también los de paquetes». El rótulo `hc` de `video/gestion-arcedo` ya lo dice así.
139. **Corregido en el PR 165 (2026-12-02). Errata: valor inicial de un contador.** La lección dice que un contador dice «cuánto se ha contado desde que se reinició» (`src/data/opo/op3-m6.ts:42`); la RFC 2578 §7.1.6 (y §7.1.10 para Counter64), consultada por el revisor en rfc-editor.org, dice «Counters have no defined "initial" value» (hallazgo 3 de la revisión de exactitud de `R33`). Ni el `trapWhy` de la pregunta 1 ni la voz de `s03-03` lo afirman ya («ese número lleva sumando desde mucho antes»). Propuesta opcional para `:42`: «cuánto se ha contado desde un origen cualquiera, normalmente el reinicio».

Añadidos el 2026-12-02 con las ampliaciones de `video/dns-ad-arcedo` y `video/proxy-arcedo` (R12, R15). Abiertos.

142. **Cómo protege el Consorcio sus actualizaciones dinámicas, sin fijar.** La lección solo pone TSIG en «otra red», con un DNS que no es de Active Directory (`src/data/opo/op3-m2.ts:120`). Ningún guion debe decir que DC1 y DC2 usan TSIG con clave compartida; `video/dns-ad-arcedo` lo cuenta como explicación general y su pregunta 3 es de otra red (R12).
143. **Quién registra los nombres de los puestos de la sede, sin fijar.** Que los puestos se registren solos con actualizaciones dinámicas solo consta en el anexo (`src/data/opo/supuestos/op3s1.ts:340`); la lección dice qué registros tiene la zona interna (`src/data/opo/op3-m2.ts:40`), no quién los escribe, y admite que lo haga el equipo o el servidor DHCP (`src/data/opo/op3-m2.ts:111`). `video/dns-ad-arcedo` habla de «unos puestos», con el rótulo «explicación general» (`video/dns-ad-arcedo/storyboard.json` `s06-cambios`) (R12).
144. **Corregido en el PR 165 (2026-12-02). ¿Pide credenciales el proxy del Consorcio?** La lección lo deja en condicional («Si el proxy exige credenciales», `src/data/opo/op3-m5.ts:68`), pero el laboratorio tiene a la usuaria de un puesto nuevo con un 407 (`src/data/opo/labs-op3.ts:232`) y el banco dice que `10.20.72.50:8080` las exige (`src/data/opo/bank/op3.ts:451`). `video/proxy-arcedo` no lo afirma: s06 dice «puede que» (`video/proxy-arcedo/narration.json` `s06-05`) y la pregunta 3 es de otra red (R15).
145. **Corregido en el PR 165 (2026-12-02). Errata: el PAC de q5 no es el del Consorcio.** q5 dice que «El archivo PAC del Consorcio devuelve «PROXY 10.20.72.50:8080; DIRECT» para los destinos de Internet» (`src/data/opo/op3-m5.ts:327`), y el de la lección devuelve solo el proxy (`src/data/opo/op3-m5.ts:136`, §7c); el DIRECT va en un «Si se escribiera…» (`src/data/opo/op3-m5.ts:139`). `video/proxy-arcedo` sigue a la lección (`video/proxy-arcedo/narration.json` `s08-06`). Propuesta: que q5 empiece por «Supuesto: el archivo PAC del Consorcio pasa a devolver…» (R15).
146. **Preguntas de vídeo frente al banco, que es posterior (2026-12-01).** La pregunta 1 de `proxy-arcedo` repetía `ob-op3-033` (`src/data/opo/bank/op3.ts:510`) y se ha sustituido: ahora pregunta qué viaja en cada tramo (`video/proxy-arcedo/narration.json` `s03-01`). Quedan dos parecidos que los revisores dan por distintos: la 5 de `proxy-arcedo` y `ob-op3-031` (WPAD por DNS; el banco pregunta qué nombres se consultan y el vídeo, qué gana quien desvía uno), y la 2 de `dns-ad-arcedo` y `ob-op3-004` (prioridad y peso de los SRV). No hay que hacer nada salvo que se cambie alguna de esas piezas (R12, R15).

### Bloque op4 (balanceo y alta disponibilidad)

Abiertos a 2026-11-27. Donde hay un arreglo propuesto, va como propuesta: ninguno está aplicado todavía.

31. **Intervalos y umbrales de las comprobaciones: «no decididos» frente a tres cifras.** `op4m4` dice que los intervalos y los umbrales de los grupos `www` y `sede` «no están decididos en este escenario» (`src/data/opo/op4-m4.ts:220`). Pero `op4s2` fija el grupo `sede` en 2 s, 3 fallos y 2 aciertos, copiados de los valores por defecto de HAProxy 3.4 (`src/data/opo/supuestos/op4s2.ts:252`–`256`), y su registro sigue ese ritmo (`src/data/opo/supuestos/op4s2.ts:269`–`274`); `op4s1` fija el grupo `registro` en 5 s, 3 y 2 (`src/data/opo/supuestos/op4s1.ts:215`–`218`); y el laboratorio `opl4a` usa para el grupo `sede` los valores por defecto de HAProxy 3.4 como supuesto (`src/data/opo/labs-op4.ts:53`). `op4s2` y `opl4a` dan los mismos números y `op4s1` habla de otro grupo, así que solo choca la lección. Propuesta: en `op4m4:220`, cambiar «Los intervalos y los umbrales no están decididos en este escenario: dependen del fabricante del ADC.» por «Los intervalos y los umbrales los pone el Consorcio en su ADC: en el grupo `sede`, 2 s, 3 fallos para salir y 2 aciertos para volver, copiados de los valores por defecto de HAProxy 3.4 (valor del fabricante); los de `www` no se fijan.»
   - **Resuelto (2026-11-27).** `op4m4` dice ahora que el Consorcio fija en el grupo `sede` 2 s, 3 fallos y 2 aciertos (copiados de HAProxy 3.4, valor del fabricante) y que los de `www` no se fijan; `op4s2` y `opl4b` coinciden; `op4s1` fija otros (5 s / 3 / 2) para el grupo `registro`.
32. **REG-APP y REG-DOC después del ataque.** `op6s2` dice que el registro volvió «en los dos servidores nuevos» y que REG-APP y REG-DOC (`10.20.72.30` y `10.20.72.31`) «siguen aislados» como evidencia (`src/data/opo/supuestos/op6s2.ts:204`, `src/data/opo/supuestos/op6s2.ts:206`). `op4s1` llama REG-APP, en `10.20.72.30`, al servidor de aplicación «actual», y deja REG-DOC en `10.20.72.31` como la base de datos en servicio (`src/data/opo/supuestos/op4s1.ts:91`, `src/data/opo/supuestos/op4s1.ts:118`, `src/data/opo/supuestos/op4s1.ts:119`). No se dice si los servidores nuevos heredaron nombre y dirección, y no pueden estar en la red con la misma dirección que los aislados. Propuesta: en `op4s1:118`, «Servidor de aplicación con el que volvió el registro tras el cifrado: uno de los dos servidores nuevos, que conserva el nombre y la dirección del anterior (el cifrado sigue aislado, fuera de la red). Se retira cuando entren REG1 y REG2.», y lo mismo para REG-DOC en `op4s1:119`.
   - **Resuelto (2026-11-27).** La ficha de `op4s1` dice que REG-APP y REG-DOC son los dos servidores nuevos con los que volvió el registro, con el nombre y la dirección de los anteriores, y que los cifrados siguen aislados.
33. **Orden de `op6s2`, `op4s1` y `op4s2`.** `op4s1` va después de `op6s2`: habla del cifrado «del lunes» (`src/data/opo/supuestos/op4s1.ts:91`). `op4s2` no tiene grupo `registro`, ni VIP `10.20.72.73`, ni regla `/registro/` en el servicio virtual `sede` (`src/data/opo/supuestos/op4s2.ts:114`–`127`, `src/data/opo/supuestos/op4s2.ts:207`–`218`), así que, si comparte línea temporal con `op4s1`, tiene que ser anterior a que se publique el grupo `registro`. Ninguna pieza fija si `op4s2` va antes o después de `op6s2`, ni si las ayudas de los dos supuestos de op4 son la misma línea. Hasta que se fije, un guion trata los tres como episodios sin orden común (punto 20).
34. **¿Dónde se presentan las ayudas: en la sede o en el registro?** En `op4s2` el formulario de ayudas lo sirven SEDE1 y SEDE2 (`/ayudas/solicitud`, botón «Presentar», `src/data/opo/supuestos/op4s2.ts:97`, `src/data/opo/supuestos/op4s2.ts:176`). En `op4s1` el pico del último día de plazo de «la línea de ayudas» cae en el registro electrónico (`src/data/opo/supuestos/op4s1.ts:98`), y en `op6s2` las solicitudes de ayudas están en los asientos del registro (`src/data/opo/supuestos/op6s2.ts:207`). Puede que la sede recoja el formulario y lo entregue al registro, pero ninguna pieza lo dice.
35. **`sede.arcedo.example` no aparece en la zona pública (hueco, no contradicción).** El bloque op4 da por hecho que `sede.arcedo.example` resuelve a `203.0.113.10` (`src/data/opo/op4-m3.ts:55`, `src/data/opo/op4-cards.ts:41`). El fichero de zona de `op3m1` va rotulado como «extracto» (`src/data/opo/op3-m1.ts:166`) y solo trae `www`, `correo` y `portal` (`src/data/opo/op3-m1.ts:178`–`180`), así que no lo contradice, pero tampoco lo recoge; y su comentario dice que el encaminador «reenvía cada puerto al servidor que toca» (`src/data/opo/op3-m1.ts:184`–`185`), cuando el 443 ya va a la VIP del ADC y no a un servidor. Ninguna prueba fija esa lista de registros. Propuesta opcional: añadir `sede.arcedo.example.   3600 IN A     203.0.113.10` al extracto de `op3m1` y cambiar el comentario por «www, sede y correo comparten la única dirección pública: el encaminador reenvía el 443 a la VIP de los balanceadores y el puerto del correo a su servidor.»
   - **Resuelto (2026-11-27).** `op3m1` publica ahora `sede.arcedo.example. 3600 IN A 203.0.113.10` y su comentario dice que el encaminador reenvía el 443 a la VIP de los balanceadores y el puerto del correo a su servidor.
36. **El encaminador central y el CPD.** En `op4s2` el «encaminador central» reenvía el 443 de `203.0.113.10` y tiene una entrada ARP para `10.20.72.70` (`src/data/opo/supuestos/op4s2.ts:114`, `src/data/opo/supuestos/op4s2.ts:352`), lo que le da una interfaz en el CPD `10.20.72.0/21`; la tabla de rutas del encaminador central de `op1m4` no tiene ninguna red conectada en el CPD y llega a `10.20.0.0/16` por OSPF (`src/data/opo/op1-m4.ts:33`–`38`, §6). `op4s1` lo llama «encaminador de salida» (`src/data/opo/supuestos/op4s1.ts:157`). No se dice si es el mismo equipo ni por qué interfaz llega a la VIP.
37. **«P3» con dos significados.** En `op1m3` P3 es un puerto del conmutador de acceso (§4, `src/data/opo/op1-m3.ts:34`, `src/data/opo/op1-m3.ts:44`); en `op4s2`, el panel de parcheo P3 del bastidor B del CPD (`src/data/opo/supuestos/op4s2.ts:126`). No chocan, pero un guion que use los dos tiene que decir de cuál habla.
38. **`option persist`, sin fuente.** `op4s1` (f2t4) y `opl4a` atribuyen a «HAProxy sin `option persist`» que una petición con *cookie* hacia un miembro caído acabe en el otro (`src/data/opo/supuestos/op4s1.ts:403`, `src/data/opo/labs-op4.ts:73`). El dossier de op4 no recoge `option persist` (`docs/superpowers/sources/2026-11-27-op4-fuentes.md`, §9.3), y la lección lo deja en «lo normal es…» con «el comportamiento exacto depende del fabricante» (`src/data/opo/op4-m3.ts:206`). Propuesta: en los dos sitios, sustituir esa frase por «Lo normal es que el ADC mande esas peticiones al otro miembro; el comportamiento exacto depende del fabricante.» En el laboratorio hay que cambiar a la vez la prueba que fija el texto actual (`src/data/opo/op4-labs.test.ts:77`).
   - **Resuelto (2026-11-27).** `op4s1` (f2t4) y `opl4b` dicen ahora «lo normal es que… el comportamiento exacto depende del fabricante», como `op4m3`; la prueba de `op4-labs.test.ts` ya no fija `option persist`.
39. **Atributos de la *cookie* de la sede: recomendación o hecho.** `op4m3` dice que `Secure` y `HttpOnly` son una recomendación que «no es un dato del canon» (`src/data/opo/op4-m3.ts:235`), pero `op4s2` fija `SEDE_SRV` como *cookie* de sesión con `Secure` y `HttpOnly` (`src/data/opo/supuestos/op4s2.ts:189`, `src/data/opo/supuestos/op4s2.ts:212`–`213`). Propuesta: en `op4m3:235`, cambiar «Como recomendación (no es un dato del canon), conviene que la *cookie* lleve» por «La *cookie* lleva».
   - **Resuelto (2026-11-27).** `op4m3` dice ahora que la *cookie* lleva `Secure` y `HttpOnly`, como fija `op4s2` para `SEDE_SRV`.
40. **Tres mañanas en que SEDE2 suspende `/salud`.** El laboratorio `opl4a` (una mañana sin día: falla a las 10:15:00 y se arregla hacia las 10:31; `src/data/opo/labs-op4.ts:53`, `src/data/opo/labs-op4.ts:58`, `src/data/opo/labs-op4.ts:78`), `op4s2` (jueves: falla a las 07:58:12 y a las 10:15 sigue roto y dentro del grupo; `src/data/opo/supuestos/op4s2.ts:269`, `src/data/opo/supuestos/op4s2.ts:310`–`311`) y el jefe de sección (`src/data/opo/sections.ts:90`). El laboratorio va rotulado como supuesto y no es la misma avería que la de `op4s2`: un guion tiene que elegir una.
   - `video/salud-arcedo` no cuenta ninguna de las tres (R19).
41. **Drenaje: hasta que terminen o 30 minutos.** `op4m4` dice que para actualizar SEDE1 se drena y solo se pasa a mantenimiento cuando sus usuarios han terminado (`src/data/opo/op4-m4.ts:220`); el procedimiento de `op4s1` para el grupo `registro` corta el drenaje a los 30 minutos «aunque quede alguien» (`src/data/opo/supuestos/op4s1.ts:230`). Son grupos distintos y no se contradicen, pero no hay un procedimiento único del Consorcio: el de 30 minutos solo vale para `registro`.
   - `video/salud-arcedo` aplica a la sede la secuencia de `op4m4` («cuando sus usuarios terminan, lo pasas a mantenimiento»), no el límite de 30 minutos, y rotula los nombres de estado como de HAProxy 3.4, no como del ADC de la sede (R19).
42. **Disponibilidades de ejercicio distintas.** `op4m1` calcula con cada ADC al 99,9 % y cada SEDE al 99 % (`src/data/opo/op4-m1.ts:121`, `src/data/opo/op4-m1.ts:125`, `src/data/opo/op4-m1.ts:126`); `op4s1`, con cada ADC al 99,95 % y cada nodo del registro al 99,5 % (`src/data/opo/supuestos/op4s1.ts:151`–`161`). Las dos van rotuladas como supuestas: no son datos del Consorcio y no hay que reconciliarlas.
   - `video/nueves-arcedo` usa solo las de `op4m1`, rotuladas como supuestas (R16).
43. **Nivel de confidencialidad del registro.** `op4m5` justifica el recifrado de la sede porque tiene C MEDIO (`src/data/opo/op4-m5.ts:172`). `op4s1` recifra el registro «con el mismo criterio», por la categoría MEDIA y los datos personales (`src/data/opo/supuestos/op4s1.ts:478`), pero el canon no fija la C del registro: §7b solo da su D en MEDIO y su T en BAJO, y `op6s1` da C MEDIO a las solicitudes que presentan los interesados (`src/data/opo/supuestos/op6s1.ts:109`). Propuesta: en `op4s1:478`, después de «informes de discapacidad», añadir «; esas solicitudes tienen la confidencialidad en nivel MEDIO».
   - **Resuelto (2026-11-27).** `op4s1` dice ahora que las solicitudes del registro tienen la confidencialidad en nivel MEDIO (como valora `op6s1`), así que el recifrado sigue el mismo criterio que la sede.
44. **Datos de la publicación que nadie fija.** El algoritmo del grupo `registro`; el nombre de su *cookie* (solo se sabe que no es `SEDE_SRV`); quién emite el certificado de `registro.ad.arcedo.example` (solo lo dice un comentario de cabecera de `op4s1`, no el expediente); qué dirección de origen usa el ADC hacia los servidores (las piezas dicen `10.20.72.71` o `10.20.72.72`, `src/data/opo/op4-m3.ts:107`, sin dirección flotante); el fabricante del ADC y el nombre de su protocolo de alta disponibilidad (`op4s2` solo dice que no es HAProxy, `src/data/opo/supuestos/op4s2.ts:256`); y los intervalos y umbrales de `www`.
   - **Dos más (R17, 2026-11-28).** Qué dirección de origen ven WEB1 y WEB2: las piezas solo lo dicen de SEDE1 y SEDE2 (`src/data/opo/op4-m3.ts:107`), aunque el ADC también termina TLS para `www` y manda HTTP al 80; por eso `video/capa4-arcedo` nombra la sede y no la web en su nota de s06. Y el peso de WEB1 y WEB2, que nadie fija (el de SEDE1 y SEDE2 es 1).
45. **Una empresa contratada más.** `op4s2` añade una empresa de mantenimiento del CPD, por contrato y sin nombre, cuyos trabajos no pasan por el registro de cambios (`src/data/opo/supuestos/op4s2.ts:237`, `src/data/opo/supuestos/op4s2.ts:373`). No está entre las de §7b (punto 22) y sigue sin saberse si alguna es la misma.
46. **El ADC no usa VRRP.** La pareja anuncia la VIP con la MAC propia de cada ADC (`src/data/opo/supuestos/op4s2.ts:125`), no con una MAC virtual `00-00-5E-00-01-{VRID}` como VRRP (§6, punto 26). Es coherente con «el protocolo de alta disponibilidad de su fabricante», pero un guion no debe dibujar la pareja como un grupo VRRP.
   - `video/nueves-arcedo` y `video/salud-arcedo` la dibujan sin MAC virtual ni grupo VRRP, y `nueves` sin testigo propio (R16, R19).
47. **Cronología y personas.** `op4s2` fija una semana de lunes a jueves con horas al segundo, sin fecha (punto 20), y personas sin nombre, «el técnico de guardia» y «la guardia» (`src/data/opo/supuestos/op4s2.ts:99`, `src/data/opo/supuestos/op4s2.ts:234`); `op4s1`, un martes de parcheo con «el técnico de guardia» (`src/data/opo/supuestos/op4s1.ts:245`). Nadie tiene nombre, como pide §7. La guardia es compatible con `op6s2`, donde a las 05:10 no había nadie de guardia (`src/data/opo/supuestos/op6s2.ts:64`): en op4 la guardia aparece de mañana (martes de 07:00 a 08:22, jueves a las 07:40, 08:18 y 09:30), y ninguna pieza dice que cubra la madrugada.
48. **Direcciones de documentación en el bloque op4.** §3 y el punto 13 decían que ninguna lección usa direcciones concretas de `192.0.2.0/24` ni de `198.51.100.0/24`. Ahora las usan, como datos de ejercicio y sin dueño en el Consorcio: `192.0.2.43` (ciudadano de ejemplo, `src/data/opo/op4-m3.ts:61`, `src/data/opo/op4-m5.ts:181`), `198.51.100.200` (dirección inventada por un cliente en `X-Forwarded-For`, `src/data/opo/op4-m3.ts:112`) y, en `op4s2`, `192.0.2.41`, `.77`, `.130`, `.200`, `198.51.100.120` (un ayuntamiento) y `198.51.100.140` (el portátil de pruebas en una línea móvil) (`src/data/opo/supuestos/op4s2.ts:92`–`97`, `src/data/opo/supuestos/op4s2.ts:174`). Ninguna choca con `198.51.100.53`, `.54` ni `.77` (§7b, §7c).

Añadidos el 2026-11-28 con las fichas de los cinco vídeos de op4 (R16–R20) y la pasada de coherencia. Abiertos.

88. **El corte del latido: «imagina» en la lección, hecho en el supuesto.** `op4m1` plantea el corte del cable del latido como «imagina» (`src/data/opo/op4-m1.ts:227`) y `op4s2` lo convierte en hecho (248 s con dos activos, panel P3, causa sin confirmar; §7d). `video/nueves-arcedo` se queda con el «imagina», sin cifras ni horas (`video/nueves-arcedo/storyboard.json` `s10-latido`), mientras que `video/capa7-arcedo` usa el «sesión no encontrada» de la prueba del jueves de ese mismo `op4s2`. No chocan, porque `nueves` no dice que no haya pasado; si se quiere enlazar, bastaría un rótulo en s10 («pasó una madrugada: ver el supuesto 2 del bloque») (R16, pasada de coherencia).
89. **La sede y la sesión compartida.** La lección dice que la sede, «como el Consorcio hoy», sigue con la *cookie* mientras la aplicación guarde la sesión en memoria (`src/data/opo/op4-m3.ts:214`, `:235`); `video/capa7-arcedo` rotula «la sede del Consorcio hoy no la tiene». Ninguna pieza dice si hay plan de tenerla. El mismo vídeo dibuja un ayuntamiento tras un NAT cayendo en SEDE1 solo como ilustración de la persistencia por IP de origen, que el Consorcio no usa (la lección dice «en SEDE1 o en SEDE2», `src/data/opo/op4-m3.ts:182`): no es un hecho (R18).

### Bloque op2 (infraestructuras de comunicaciones)

Abiertos a 2026-11-27. Donde hay un arreglo propuesto, va como propuesta: ninguno está aplicado todavía.

49. **Un cortafuegos entre el encaminador central y el CPD, y a la vez una entrada ARP de la VIP.** `op2s2` pone el cortafuegos de la sede entre el encaminador central y el CPD, con la regla 14 que deniega «encaminador central (interfaz interior) → `10.20.72.10`» (`src/data/opo/supuestos/op2s2.ts:123`, `src/data/opo/supuestos/op2s2.ts:149`, `src/data/opo/supuestos/op2s2.ts:158`, `src/data/opo/supuestos/op2s2.ts:437`–`442`). En `op4s2` el mismo encaminador tiene una entrada ARP para `10.20.72.70` y ve los anuncios ARP de los ADC (`src/data/opo/supuestos/op4s2.ts:95`, `src/data/opo/supuestos/op4s2.ts:344`), así que está en la misma red de capa 2 que la VIP: un cortafuegos que fuera un salto de encaminamiento entre los dos lo impediría. Es el punto 36 con un dato más. Propuesta (a elegir): en `op2s2:123`, «Entre el encaminador central y el CPD está el cortafuegos de la sede, que filtra sin ser un salto de encaminamiento: el encaminador sigue teniendo una interfaz en la red del CPD (cómo se monta así depende del fabricante del cortafuegos)»; o bien dejar `op2s2` como está y decir en `op4s2` que la entrada ARP es la del cortafuegos. Mientras no se elija, un guion no debe dibujar a la vez las dos cosas.
   - **Resuelto (2026-11-27).** `op2s2` dice ahora que el cortafuegos de la sede filtra sin ser un salto de encaminamiento y que el encaminador central sigue teniendo una interfaz en la red del CPD, compatible con la entrada ARP de `op4s2`.
50. **El encaminador central como CE del MPLS.** `op2s2` hace del encaminador central el extremo de la sede en la VPN MPLS: aprende `10.20.9.0/24` del PE del operador por eBGP con distancia 20 (`src/data/opo/supuestos/op2s2.ts:118`, `src/data/opo/supuestos/op2s2.ts:482`). La tabla de rutas del encaminador central de `op1m4` (§6) no tiene interfaz hacia el MPLS ni rutas de BGP: solo `wan0` hacia Internet, cuatro enlaces `core` por OSPF y `lan3` (`src/data/opo/op1-m4.ts:33`–`38`), y está rotulada como «sintética». Tampoco tiene la interfaz `tun-32` (`src/data/opo/supuestos/op2s2.ts:120`). No se contradicen si la tabla de `op1m4` es solo un extracto, pero ninguna pieza lo dice; un guion que enseñe la tabla del encaminador central tiene que elegir una de las dos.
51. **PE-CE por eBGP y sin número de AS; §9.1 con una cita movida.** `op2m5` dice que el canon no fija qué opción PE-CE usa la WAN ni ningún número de sistema autónomo (`src/data/opo/op2-m5.ts:140`); `op2s2` usa eBGP en las dos puntas y lo rotula como dato «de este caso» (`src/data/opo/supuestos/op2s2.ts:118`, `src/data/opo/supuestos/op2s2.ts:128`). No chocan, pero el eBGP necesita un AS del Consorcio y sigue sin número (punto 13); la RFC 4364 §7 permite que los CE compartan un AS privado, y el dossier lo recoge, pero ninguna pieza lo aplica al Consorcio. Además, `op2s2` y `op2m5:213` refuerzan para las oficinas la versión MPLS con respaldo IPsec del punto 1; la cita de ese punto a `op1-m4.ts:243` («fibra con OSPF y una estática de respaldo») ya no habla de una oficina, sino de Valdecierzo (`src/data/opo/op1-m4.ts:243`), así que el punto 1 se queda con dos versiones: el /30 de `op1m2` y el MPLS de `op1m5`, `op2m5` y `op2s2`.
52. **VPN por ruta y clave precompartida frente a «el canon no lo fija».** La ficha de diseño de `op2s2` dice que la WAN de las oficinas usa VPN por ruta, selectores `0.0.0.0/0` ↔ `0.0.0.0/0` y clave precompartida (`src/data/opo/supuestos/op2s2.ts:121`), y lo rotula como dato del caso (`src/data/opo/supuestos/op2s2.ts:128`). `op2m2` dice que el canon no fija si el túnel es por política o por ruta (`src/data/opo/op2-m2.ts:30`) y pregunta por un túnel de respaldo «por política cuyos selectores son solo `10.20.8.0/24` ↔ `10.20.72.0/21`» como si fuera el del Consorcio (`src/data/opo/op2-m2.ts:208`); el laboratorio `opl2a` habla de «los selectores» del tráfico «entre `10.20.8.0/24` y la sede» (`src/data/opo/labs-op2.ts:84`). Como la ficha se titula «de la WAN de las oficinas», vale para las tres. Propuesta: en `op2m2:208`, empezar la pregunta por «Supón que el Consorcio quisiera que OSPF aprendiera las redes de las oficinas a través de túneles de respaldo por política cuyos selectores fueran solo 10.20.8.0/24 ↔ 10.20.72.0/21: así no funciona.»; o, en `op2s2:121`, acotar la fila a «el túnel de esta oficina».
   - **Resuelto (2026-11-27).** La pregunta de `op2m2` sobre OSPF por túneles por política va ahora como supuesto («Supón que el Consorcio quisiera…»), así que no contradice el diseño por ruta de `op2s2`.
   - `video/ipsec-arcedo` no dice si el Consorcio decide por política o por ruta (los selectores solo salen como rótulo de IKE_AUTH) ni nombra la clave precompartida (R07).
53. **NAT delante de las oficinas: uno fijo, uno supuesto, uno sin dato.** `op2m2` calcula «con y sin NAT-T» porque el canon no dice si el proveedor de respaldo pone un NAT delante de la oficina (`src/data/opo/op2-m2.ts:223`). Ahora `op2s2` fija un NAT delante de la oficina `10.20.9.0/24` (`198.51.100.32`) desde el lunes de la semana anterior a la avería (`src/data/opo/supuestos/op2s2.ts:231`, `src/data/opo/supuestos/op2s2.ts:232`), y `opl2a` supone otro delante de la `10.20.8.0/24` (`198.51.100.31`), rotulado como supuesto (`src/data/opo/labs-op2.ts:54`). De la tercera no se sabe nada. No se contradicen; un guion tiene que decir de qué oficina habla.
   - **Abierto con `video/ipsec-arcedo` (R07, 2026-11-28).** La cuenta del túnel de `10.20.8.0/24` enseña las dos columnas, sin NAT y con NAT-T, como la lección; pero la pregunta 2 supone un túnel de respaldo «sin NAT» sin decir de qué oficina y con el dibujo de `10.20.8.0/24` de fondo, la oficina a la que `opl2a` supone un NAT (`video/ipsec-arcedo/narration.json` `s05-01`). Va rotulada como supuesto, pero si el vídeo tiene que casar con el laboratorio, la pregunta debería hablar de «otra oficina» o de «otra red», o quitar ese fondo.
54. **`192.168.1.0/24`, la primera red privada fuera de `10.20.0.0/16`.** §1 pide redes de ejemplo dentro de `10.20.0.0/16`. `op2s2` usa `192.168.1.0/24` (`192.168.1.1` y `192.168.1.2`) como red interna del equipo del proveedor de respaldo (`src/data/opo/supuestos/op2s2.ts:200`, `src/data/opo/supuestos/op2s2.ts:232`). No es una red del Consorcio sino del equipo del proveedor, así que no rompe la regla, pero conviene que un guion lo diga igual.
55. **La VPN de administración tiene entrada en `203.0.113.10`.** §7e decía que la VPN de administración termina en la sede, sin decir en qué equipo. `op2s1` la pone en la tabla de lo que recibe `203.0.113.10`, en una fila propia y distinta de UDP 500 y 4500 (que solo atienden los túneles de las oficinas) (`src/data/opo/supuestos/op2s1.ts:114`, `src/data/opo/supuestos/op2s1.ts:116`). Siguen sin fijarse su puerto, su protocolo y su equipo. Es otro uso más de la única dirección pública (punto 25): salida con PAT, 443 a la VIP, correo, UDP 500 y 4500 y la VPN de administración.
   - `video/remoto-arcedo` no dice dónde termina, ni su puerto, ni qué pedía además de la contraseña (R08).
56. **Un tercer reloj desviado.** En `op2s1` el reloj del encaminador central va 220 s atrasado durante el piloto (`src/data/opo/supuestos/op2s1.ts:600`). Se suma a los 250 s de DHCP2 en `op3s1` y los 400 s de DC2 en `op3s2` (punto 28). Son tres averías de tres supuestos; un guion tiene que elegir una.
57. **Orden de los episodios.** `op2s1` va después de `op6s2` (recuerda «el lunes del registro», `src/data/opo/supuestos/op2s1.ts:337`) y de `op4s1` (usa la VIP `10.20.72.73` del registro, `src/data/opo/supuestos/op2s1.ts:183`). `op2s2` no se sitúa respecto a ningún otro (un martes y un miércoles sin fecha, punto 20). Si el piloto de `op2s1` fuera anterior a la corrección de la regla 14 de `op2s2` (`src/data/opo/supuestos/op2s2.ts:704`), las descargas grandes hacia el portátil A, en una línea de 1500 y aún sin MSS rebajado, deberían haberse colgado como las de la oficina, y el informe dice «sin incidencias» (`src/data/opo/supuestos/op2s1.ts:222`); el orden más coherente es `op2s2` antes que el piloto de `op2s1`. Ninguna pieza lo fija.
58. **¿Cuántos cortafuegos tiene la sede?** `op3` y `op2s1` hablan del «cortafuegos de salida», que solo deja salir DNS desde DC1 y DC2 y tráfico web desde el proxy (`src/data/opo/supuestos/op2s1.ts:178`, §7c); `op2s2`, del «cortafuegos de la sede» entre el encaminador central y el CPD, con su regla 14 (`src/data/opo/supuestos/op2s2.ts:123`, `src/data/opo/supuestos/op2s2.ts:437`). No se dice si es el mismo equipo.
59. **Un solo operador en la sede.** `op2s1` da a la sede un acceso a Internet de 300 Mbit/s simétricos «de un solo operador» (`src/data/opo/supuestos/op2s1.ts:151`), lo que refuerza la versión de un operador y una dirección del punto 3. Ninguna pieza dice si el operador de Internet de la sede es el mismo que presta la VPN MPLS.
60. **Los túneles de las oficinas en la cuenta de `op2s1`.** `op2s1` suma 90 túneles del personal y 3 de las oficinas, 93 de 200 (`src/data/opo/supuestos/op2s1.ts:492`), pero según `op2s2` el túnel de una oficina solo arranca cuando cae su sesión eBGP (`src/data/opo/supuestos/op2s2.ts:122`). Es una cota y la propia explicación dice que solo llevan tráfico si cae el MPLS, pero suena a que están siempre arriba. Propuesta: en `op2s1:492`, cambiar «90 del personal y 3 de las oficinas» por «90 del personal y, si cayera el MPLS de las tres oficinas, 3 más» (la prueba de cálculo solo fija «93 de los 200»).
   - **Resuelto (2026-11-27).** `op2s1` (f3t5) cuenta ahora los 3 túneles de las oficinas solo «si cayera el MPLS de las tres oficinas».
61. **El acceso de respaldo «solo para el túnel» con un filtro que deja salir web.** Las lecciones dicen que la línea de Internet de cada oficina solo lleva el túnel y que hoy no hay salida directa a Internet (`src/data/opo/op2-m4.ts:161`); el filtro por defecto del proveedor de `op2s2` deja salir además DNS, web y eco ICMP (`src/data/opo/supuestos/op2s2.ts:234`). No chocan (es el filtro del proveedor, no lo que usa el encaminador), pero un guion no debe presentar ese filtro como una salida a Internet de la oficina.
   - `video/sdwan-arcedo` no enseña ese filtro (R09).
62. **ESP de 37: margen o máximo.** `op2m2` calcula con 37 «con margen» y dice que la cuenta exacta da un MSS de 1398 con NAT-T y que un paquete de 1500 encapsulado ocupa 1564 (`src/data/opo/op2-m2.ts:233`–`244`). Los supuestos preguntan con 37 por «el MSS máximo que cabe» o «el más grande que cabe» (clave 1395 y 1387) y por cuánto se pasa ese paquete (clave 65, es decir, 1565) (`src/data/opo/supuestos/op2s1.ts:504`, `src/data/opo/supuestos/op2s1.ts:544`, `src/data/opo/supuestos/op2s1.ts:557`, `src/data/opo/supuestos/op2s2.ts:746`, `src/data/opo/supuestos/op2s2.ts:752`, `src/data/opo/supuestos/op2s2.ts:759`). Las claves valen si el enunciado fija el peor caso de 37 como dato; el arreglo es de redacción (ver el informe de revisión de `op2s1` y `op2s2`).
   - **Resuelto (2026-11-27).** `op2s1` y `op2s2` calculan con los 37 octetos como margen y dicen que la cuenta exacta da algo más (MSS 1398), como `op2m2`; la tarea de los octetos de más pide contar el peor caso y explica los 64 reales.
   - `video/ipsec-arcedo` rotula el 37 «con margen» y enseña debajo la cuenta exacta (1406/1398), como la lección (R07).
63. **Nombres de interfaz nuevos.** `op2s2` usa `tun-respaldo`, `inet0`, `mpls0` y `lan0` en el encaminador de la oficina y `tun-32` en el central, rotulados como ilustrativos (`src/data/opo/supuestos/op2s2.ts:128`, `src/data/opo/supuestos/op2s2.ts:200`, `src/data/opo/supuestos/op2s2.ts:491`, `src/data/opo/supuestos/op2s2.ts:492`). El encaminador central de §4 tiene `wan0`, `core0`–`core3` y `lan3`; `tun-32` no choca, pero tampoco está en esa lista (punto 50).

Añadidos el 2026-11-28 con las fichas de los cinco vídeos de op2 (R06–R10). Abiertos.

90. **Subidas de los conmutadores de planta a DIST1 y DIST2.** Ninguna pieza dice cuántos enlaces de subida tiene cada conmutador de planta de la sede ni a qué distribución van; la lección lo da como receta general de redundancia (`src/data/opo/op2-m1.ts:68`). `video/campus-arcedo` lo dibuja como práctica recomendada, no como hecho, y su pregunta 1 lo plantea como supuesto (R06).
91. **La puerta de enlace redundante de la sede.** La lección lista la puerta de enlace redundante con VRRP entre las piezas de la redundancia (`src/data/opo/op2-m1.ts:68`), y §6 dice que no hay ningún dato de VRRP del Consorcio (fuera de la VLAN 50 del anexo, punto 26). No se dice si DIST1 y DIST2 comparten la puerta de enlace de cada VLAN; `video/campus-arcedo` no nombra VRRP para no tener que decirlo (R06).
92. **El puente raíz: DIST1 o DIST2.** Un conmutador de distribución tiene prioridad 4096 (§4), sin decir cuál. Ningún vídeo lo usa; si una pregunta hace caer una distribución concreta, tendrá que fijarlo o rotularlo como supuesto (R06).
93. **¿DIST1 y DIST2 en el mismo armario?** La lección pone el armario compartido como ejemplo general (`src/data/opo/op2-m1.ts:68`) y no se dice dónde están las dos distribuciones. `video/campus-arcedo` lo dibuja con el rótulo «ejemplo genérico, no la sede» (R06).
94. **El proxy y el túnel dividido.** El callout de `op2m3` dice que un túnel dividido «sacaría la navegación del teletrabajo fuera de ese control» (`src/data/opo/op2-m3.ts:120`), pero la opción correcta de la tarea f3t4 de `op2s1` dice que, con el PAC actual, un túnel dividido que solo llevara `10.20.0.0/16` seguiría mandando la navegación al proxy por el túnel (`src/data/opo/supuestos/op2s1.ts:474`). No chocan si el callout supone que también se cambia el PAC, pero no lo dice; `video/remoto-arcedo` no usa ese argumento. Propuesta: en `op2-m3.ts:120`, «un túnel dividido que sacara la navegación por la línea de casa (lo que exige cambiar también el PAC) la dejaría fuera de ese control» (R08).
   - **Resuelto (2026-11-28):** el callout dice ahora «un túnel dividido que sacara la navegación por la línea de casa (lo que exige cambiar también el PAC) la dejaría fuera de ese control».
95. **¿Es el Consorcio una entidad local a efectos de la Red SARA?** La lección razona en condicional («si el Consorcio se tratara como entidad local a estos efectos», `src/data/opo/op2-m5.ts:292`) y el canon no lo dice (§7e, última fila). Mientras no se fije, todo guion que hable de la Red SARA va en condicional, como `video/mpls-sara-arcedo` (R10).
96. **Route Targets de la WAN.** La WAN es «todas con todas» (§6) y la lección explica que con el mismo Route Target se monta una malla completa (`src/data/opo/op2-m5.ts:60`), pero no dice qué Route Targets usa el operador para el Consorcio. `video/mpls-sara-arcedo` dibuja la malla como ejemplo y sin valores (R10).
97. **Nombres de los PE.** PE1 es el de la oficina y PE2 el de la sede (`src/data/opo/op2-m5.ts:41`–`47`, §6), pero solo para la primera oficina, `10.20.8.0/24`; las otras dos no tienen PE nombrado (R10).
98. **Qué hay entre el CE y el PE.** El canon no dice cómo es el circuito de acceso de cada sede; la pregunta 1 de `video/mpls-sara-arcedo` pone un conmutador de capa 2 como supuesto (R10).

Añadidos el 2026-12-02 con la ampliación de `video/campus-arcedo` (R06). Abiertos.

140. **Filtros entre las VLAN de la sede.** La lección dice que entre la VLAN 10 y la 20 hay comunicación en cuanto DIST1 o DIST2 encaminan, «salvo que se filtre» (`src/data/opo/op2-m1.ts:130`), y ninguna pieza dice si filtran. `video/campus-arcedo` lo deja en condicional («Si nadie pone un filtro», `video/campus-arcedo/narration.json` `s10-02`) (R06).
141. **VRF en los equipos del Consorcio.** Ninguna pieza fija una; las únicas son las del operador en la VPN MPLS (§6). `video/campus-arcedo` rotula el esquema «el Consorcio no tiene ninguna VRF fijada» (`video/campus-arcedo/storyboard.json` `s10-vrf`); si otra pieza le pone una, hay que cambiar ese rótulo (R06).

### Bloque op5 (identidad corporativa)

Revisión de 2026-11-29 sobre la rama `opo-op5-identidad` (commit `d57d226a`). Ninguno de estos puntos está resuelto todavía
salvo donde se dice.

99. **El jefe de sección cuenta otra avería.** La historia del jefe dice que «un lunes» nadie puede entrar en nóminas y que «el directorio se llena de cuentas bloqueadas» (`src/data/opo/sections.ts:128`). En `op5s2` es un **jueves** (`src/data/opo/supuestos/op5s2.ts:387`) y solo se bloquea `svc-nominas`; las cuentas de las personas no tienen fallos (`src/data/opo/supuestos/op5s2.ts:172`–`175`, `:389`). Además, el lunes ya es el del cifrado del registro (`op6s2`, §7b). La misma frase pone la nube («la Gerencia quiere llevar el correo a la nube») sin rotularla como supuesto, cuando §7f dice que siempre lo es. Propuesta: «Un jueves, nadie… puede entrar en la aplicación de nóminas y una cuenta de servicio se bloquea una y otra vez. A la vez, la Gerencia estudia llevar el correo a la nube…».
   - **Resuelto (2026-11-29).** La historia del jefe dice ahora «Un jueves» y que «una cuenta de servicio se bloquea una y otra vez», como en `op5s2`, y la Gerencia «estudia» llevar el correo a la nube, que es lo que hace `op5s1` (`src/data/opo/sections.ts:128`).
100. **`svc-antiguo-registro`, una cuenta que solo existe en el cierre del jefe.** «svc-antiguo-registro: último uso, hace catorce meses» (`src/data/opo/sections.ts:130`) añade una cuenta de servicio y una cronología (§7, punto 20) que ninguna otra pieza conoce. Sigue la convención `svc-<aplicación>`, pero no se dice qué aplicación era ni si tiene que ver con REG-APP (§7b). Ningún guion debe usarla como hecho fuera del cierre.
101. **Dos filtros para NOM-APP: UPN en la lección, `sAMAccountName` en el supuesto. Resuelto por rotulado.** `op5m1` busca con `(userPrincipalName=…)` y `sizeLimit` 2 (`src/data/opo/op5-m1.ts:229`, `:377`), pero lo presenta como «un ejemplo de cómo debe hacerse» y deja la elección a quien configura (`src/data/opo/op5-m1.ts:239`, `:351`); `nomina.conf` usa `(sAMAccountName=%u)` (`src/data/opo/supuestos/op5s2.ts:276`). No chocan. Hueco: el supuesto no dice si NOM-APP escapa `%u` (RFC 4515), que es el tercer riesgo que enseña `op5m1` (`src/data/opo/op5-m1.ts:245`).
102. **El umbral del bloqueo inteligente: promesa sin cumplir.** `op5m4` dice que, con el umbral del dominio en 10, el de Entra (10 por defecto) no cumple lo que pide Microsoft para el híbrido y que «es una de las decisiones del supuesto `op5s1`» (`src/data/opo/op5-m4.ts:130`, `:136`). `op5s1` no la toma en ninguna fase (diseño en `src/data/opo/supuestos/op5s1.ts:318`, `:382`, `:459`, `:527`), y su comentario de cabecera dice que esa regla «no está en los dossiers», cuando el dossier de Microsoft sí la trae (D20, `docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md:465`). O se añade una tarea a `op5s1`, o la lección deja de prometerla.
   - **Resuelto (2026-11-29).** La lección deja de prometerla: «Es una decisión que un diseño real tendría que tomar; el supuesto `op5s1` no la trata» (`src/data/opo/op5-m4.ts:136`). El comentario de cabecera de `op5s1` ya no cuenta esa regla entre lo que «no está en los dossiers»: dice que está en D20 y que el supuesto no la trata.
103. **El personal de Valdecierzo no tiene unidad organizativa.** §7f dice que Valdecierzo autentica contra DC1 y DC2 (`src/data/opo/op5-m2.ts:97`), pero `OU=Personal` solo tiene `OU=Sede` y `OU=Oficinas`, y `op5s1` describe `OU=Oficinas` como «personal de las tres oficinas comarcales» (`src/data/opo/supuestos/op5s1.ts:155`). Encaja con el punto 5 (Valdecierzo no cuenta como sede en `op1`) y choca con el 19 (`op6m1` sí lo cuenta). Sin fijar dónde van sus cuentas.
104. **`p0142`: un usuario del dominio que no sigue `nombre.apellido`.** En `op2s1`, la persona que teletrabaja entra con la contraseña del dominio y el RADIUS registra el usuario `p0142` (`src/data/opo/supuestos/op2s1.ts:241`, `:249`). §7f fija `sAMAccountName` = `nombre.apellido` (`src/data/opo/op5-m2.ts:168`). Si `p0142` es un identificador de la política del RADIUS y no el nombre de la cuenta, `op2s1` no lo dice. Propuesta: en `op2s1`, un usuario `nombre.apellido` de ejercicio, o una nota de que el registro usa un identificador interno.
105. **`adm-reg` como ejemplo de `adm-<nombre>`.** La convención es `adm-<nombre>` y el ejemplo que repiten §7f y las piezas es `adm-reg` (`src/data/opo/op5-m2.ts:62`, `src/data/opo/supuestos/op5s1.ts:143`), que lleva el nombre de un sistema (el registro), no de una persona. Además, `op6s2` la desactiva tras el incidente (`src/data/opo/supuestos/op6s2.ts:205`) y `op5s1`, que va después, cuenta en `OU=Administracion` siete cuentas, «las de los siete técnicos» (`src/data/opo/supuestos/op5s1.ts:157`): o `adm-reg` es la de un técnico y ya no se ajusta a la convención, o está desactivada y fuera de la cuenta. Propuesta: tratar `adm-reg` como cuenta heredada anterior a la convención y poner otro ejemplo de `adm-<nombre>`.
   - **Resuelto (2026-11-29).** `adm-reg` deja de ser el ejemplo de la convención: el árbol de OU de `op5m2` dice solo `adm-<nombre>` (`src/data/opo/op5-m2.ts:62`) y la ficha de `op5s1` también (`src/data/opo/supuestos/op5s1.ts:143`); no se pone otro ejemplo. `adm-reg` queda como la cuenta del incidente de `op6s2` (§7b), que las piezas siguen citando como tal (`src/data/opo/op5-m3.ts:232`, `src/data/opo/supuestos/op5s1.ts:120`). El usuario `p0142` de `op2s1` no se ha tocado (punto 104, abierto).
106. **Cuentas frente a puestos.** `op5s1` da 214 cuentas en `OU=Sede` y 131 en `OU=Oficinas` (`src/data/opo/supuestos/op5s1.ts:154`, `:155`). La sede tiene 200 puestos en `10.20.10.0/24` (§2), más el anexo (§7c); la primera oficina, 100 puestos (`src/data/opo/op1-m2.ts:94`), y la `10.20.9.0/24`, unas veinte personas (`src/data/opo/supuestos/op2s2.ts:105`): para la tercera quedarían como mucho once personas si cada puesto de la primera fuera una persona. Puestos no son personas y el punto 22 dice que la plantilla no está fijada, así que no es contradicción; un guion que cite 345 personas debe decir «dato de `op5s1`».
107. **Orden de los episodios y horas.** `op5s1` va después de `op6s2` («lo del lunes del registro», `src/data/opo/supuestos/op5s1.ts:120`) y de `op2s1` (la política del teletrabajo ya existe, `src/data/opo/supuestos/op5s1.ts:226`). `op5s2` no se sitúa respecto a nada: un jueves con horas al segundo y un viernes anterior (`src/data/opo/supuestos/op5s2.ts:234`), sin fecha (punto 20). `op5m3` abre «a las ocho y cuarto» con Ana Ruiz (`src/data/opo/op5-m3.ts:29`), otro día sin fecha; en `op5s2` Ana entra en su puesto a las 07:58 (`src/data/opo/supuestos/op5s2.ts:176`). No chocan.
108. **El servicio en la nube se categoriza sin D.** `op5s1` da C, I y A en MEDIO y T en BAJO y la categoría MEDIA, sin valorar la disponibilidad (`src/data/opo/supuestos/op5s1.ts:296`). Las medidas que pregunta se exigen por C I T A, así que no cambia ninguna respuesta, pero la categoría depende de todas las dimensiones. Propuesta: añadir «D en MEDIO» (o BAJO) o decir que no se ha valorado.
109. **Qué código devuelve un bind contra una cuenta bloqueada.** `op5m1` dice que el código que da Active Directory con una cuenta bloqueada no está en las fuentes (`src/data/opo/op5-m1.ts:300`). El registro de NOM-APP de `op5s2` deja a los procesos «igual» tras el bloqueo de las 07:36:20, es decir, con 49 (`src/data/opo/supuestos/op5s2.ts:155`), y la tarea f1t1 se apoya en que la RFC permite al servidor ocultar el motivo (`src/data/opo/supuestos/op5s2.ts:407`). Es coherente si se lee como dato del caso; un guion no debe dar el 49 como comportamiento documentado de Microsoft.
110. **La empresa de nóminas, en parte resuelto.** `op5s2` fija cláusulas de un contrato de mantenimiento de la aplicación (`src/data/opo/supuestos/op5s2.ts:370`–`374`) y las rotula como «del contrato de este caso, no de una norma» (`:377`). Siguen abiertos los puntos 68 (punto de contacto), 71 (responsable del servicio de nóminas: el supuesto solo nombra a la Unidad como responsable de la seguridad, `:374`) y 74 (declaración de aplicabilidad y auditoría de nóminas). También queda sin fijar en qué sistema operativo corre NOM-APP (`src/data/opo/supuestos/op5s2.ts:656`).
111. **op.acc.3 «desde MEDIA» y op.acc.4 «en MEDIA».** `opl5b` dice que op.acc.3 «aplica desde MEDIA» (`src/data/opo/labs-op5.ts:153`), pero se exige por C I T A y la lección la da como «aplica desde MEDIO» (`src/data/opo/op6-m3.ts:178`); `op5s2` dice que op.acc.4 «aplica en MEDIA» (`src/data/opo/supuestos/op5s2.ts:717`), y se exige por C I T A en los tres niveles (`docs/superpowers/sources/2026-11-26-op6-fuentes.md:206`). Las respuestas no cambian, porque nóminas tiene C, I y A en MEDIO (§7b), pero la vía de exigencia queda mal enseñada.
   - **Resuelto (2026-11-29).** `opl5b` dice ahora que op.acc.3 «se exige por C I T A y aplica desde el nivel MEDIO (nóminas tiene C, I y A en MEDIO)» (`src/data/opo/labs-op5.ts:153`). En `op5s2`, la opción c de f4t3 y su explicación dicen que `op.acc.4` «Proceso de gestión de derechos de acceso» se exige por C I T A en todos los niveles y que `op.ext.2` «Gestión diaria» se exige por categoría desde MEDIA, y que las dos «aplican a nóminas» (`src/data/opo/supuestos/op5s2.ts:717`, `:725`; títulos y vías en `docs/superpowers/sources/2026-11-26-op6-fuentes.md:206`, `:222`). La opción c sigue siendo correcta y las respuestas no cambian.
112. **Una oficina sin WAN se queda sin controlador.** `op5m2` dice que una caída de la WAN de una oficina deja a sus puestos sin ningún controlador (`src/data/opo/op5-m2.ts:97`). En `op2s2` la oficina `10.20.9.0/24` estuvo 94 minutos sin camino hacia la sede (§7e) y nadie se queja de los inicios de sesión. No choca (los inicios de sesión en caché no están fijados), pero un guion de `op2s2` que mencione el dominio debe tenerlo en cuenta.
113. **La versión de DC1 y DC2 y lo que hacen por defecto.** El canon no fija la versión (`src/data/opo/op5-m2.ts:317`, `src/data/opo/op5-m3.ts:194`). `op5s2` muestra a DC1 sin exigir la firma (evento 2886, `src/data/opo/supuestos/op5s2.ts:316`), lo que descarta un Windows Server 2025 instalado desde cero con sus valores por defecto (`src/data/opo/op5-m3.ts:184`). Si una pieza fija la versión, tiene que ser compatible con eso.
114. **Las cuentas de administración solo en la nube no tienen nombre.** El diseño de `op5s1` da a dos técnicos «una cuenta de administración solo en la nube» (`src/data/opo/supuestos/op5s1.ts:626`) sin convención de nombre (las de emergencia van en `*.onmicrosoft.com`, `:632`). Sin fijar; un guion que las nombre debe decir «supuesto».
115. **La CA interna sigue sin nombre.** §7f fija una CA interna con raíz propia, sin equipo; ninguna pieza de op5 la nombra ni dice si es la que emite `registro.ad.arcedo.example` (punto 44, abierto).
116. **Segundo factor en las cuentas `adm` del dominio.** El cierre del jefe dice que «cada persona que administra entra con su cuenta adm y su segundo factor» (`src/data/opo/sections.ts:130`). Ninguna pieza fija MFA para las `adm-*` en el dominio local: `op2s1` deja la VPN de administración «como está» (`src/data/opo/supuestos/op2s1.ts:95`), `op5m3` solo propone defensas (`src/data/opo/op5-m3.ts:232`) y el MFA resistente de `op5s1` es para el inquilino del supuesto. Es el estado al cerrar el bloque, no el de hoy.
117. **Fechas en los ejemplos.** La aserción SAML de `op5m4` lleva `IssueInstant` 2026-11-29 (`src/data/opo/op5-m4.ts:163`), rotulada «horas de ejemplo» y con emisor genérico; no es del Consorcio. Las fechas de las normas (WebAuthn L3, OAuth 2.1 -17, CTAP 2.3) son de las fuentes, no del escenario. Como el SERIAL del punto 29.
118. **«La unidad de personal».** `op5s2` añade en la sede una unidad de personal de cinco personas que valida las incidencias del mes (`src/data/opo/supuestos/op5s2.ts:88`, `:248`). No está en el organigrama de §7b (Gerencia, Secretaría General, Unidad de Seguridad, Servicio de Informática). Dato del supuesto.
119. **El puesto `10.20.10.157`, otra vez.** `opl5a` sienta a Ana Ruiz en `10.20.10.157` (`src/data/opo/labs-op5.ts:55`), la dirección de ejercicio de `op3m5` (§7c, punto 29). No choca, porque las dos son de ejercicio, pero no debe leerse como «el puesto de Ana».
120. **El bloqueo se procesa en DC1 aunque el puesto hable con DC2.** `op5m2` y `fco508` lo dan como comportamiento de Microsoft (`src/data/opo/op5-m2.ts:126`–`135`, `src/data/opo/op5-cards.ts:17`), y `op5s2` mira el registro de DC1 (`src/data/opo/supuestos/op5s2.ts:461`). Coherente con §7c (DC1 emulador de PDC). Resuelto: no hay pieza que diga lo contrario.
121. **Lo que el bloque deja sin fijar a propósito.** Qué GPO hay vinculadas (`src/data/opo/op5-m2.ts:245`), a qué se asigna la PSO de las `adm-*` (`src/data/opo/op5-m2.ts:293`), si el dominio exige complejidad o caducidad (`src/data/opo/op5-m5.ts:101`), la directiva Kerberos real (`src/data/opo/op5-m3.ts:124`), qué inicios de sesión son de un solo factor (`src/data/opo/op5-m5.ts:101`) y qué regla sigue la convención con nombres de más de 20 caracteres (`src/data/opo/op5-m2.ts:188`). Un guion que necesite uno de estos datos lo rotula como supuesto.

Los puntos 122 a 133 salen de los cinco guiones de vídeo del bloque (`video/ldap-arcedo`, `dominio-arcedo`,
`kerberos-arcedo`, `nube-arcedo` y `mfa-arcedo`, §8), de los apartados «Para el registro §9» de sus fichas `R28` a `R32`
en su versión final, comprobados el 2026-11-29 contra el `narration.json` y el `storyboard.json` de ese día. Donde una
nota de la ficha quedó caducada por un cambio posterior, el punto lo dice. Las referencias a `ldap-arcedo` llevan la
numeración de su ampliación del 2026-12-02.

122. **Errata: la regla del umbral del bloqueo inteligente es de PTA, no del híbrido ni de PHS. Resuelta el 2026-11-30** (lección `op5-m4.ts:130`/`:136`, dosier D20 y §7f corregidos; ya no bloquea `video/nube-arcedo`). Microsoft («Prevent attacks using smart lockout», `howto-password-smart-lockout`, releída el 2026-11-29) pone la regla bajo «When using pass-through authentication, the following considerations apply»: el umbral de Entra tiene que ser **menor** que el de AD DS, el de AD DS «at least two or three times greater», y la duración del bloqueo de Entra **más larga** que la de AD DS. El párrafo anterior solo dice que el bloqueo inteligente se puede integrar con PHS o con PTA; con PHS los fallos no llegan al dominio, así que la regla no aplica. La atan al híbrido en general o a PHS: `src/data/opo/op5-m4.ts:130` («en híbrido Microsoft pide que su umbral sea menor…»), el callout `src/data/opo/op5-m4.ts:136` («Si un día hubiera inquilino con PHS… no cumpliría lo que pide Microsoft para el híbrido»), el dosier `docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md:465` (D20, «En híbrido…») y la fila del umbral de §7f «Nube» (esta misma página; ahora con una remisión a este punto). La resolución del punto 102 también la da por buena para el híbrido. Con PTA tampoco cuadraría la duración: Entra trae 60 s para el primer bloqueo y el dominio, 15 min (900 s). Y el diseño de `op5s1` es PHS (`src/data/opo/supuestos/op5s1.ts:318`), así que para él la regla no es una decisión pendiente. `video/nube-arcedo` ya plantea la pregunta 2 con PTA (`video/nube-arcedo/narration.json:202`, `s05-01`) y, frente a la lección, ahora la contradice. Arreglo: en `op5-m4.ts:130`, «y, con PTA, Microsoft pide que su umbral sea menor que el de AD DS, que el de AD DS sea al menos dos o tres veces mayor y que la duración del bloqueo de Entra sea más larga que la del AD»; reescribir el callout `:136` para PTA (con PHS los fallos no llegan al dominio; con PTA tampoco cuadra la duración); corregir D20 en el dosier y la fila de §7f, y cerrar este punto. **No publicar `nube-arcedo` ni enlazarlo en la lección hasta que la errata esté aplicada** (como muy tarde, en el mismo PR que lo enlace). Fuentes: `docs/superpowers/plans/fichas-redes/revisiones/op5-exactitud-c.md` (N1) y `op5-exactitud-segunda.md` (MEDIA 2); R31, «Para el registro §9» y «Segunda revisión».
123. **Supuestos de vídeo que no son el diseño de `op5s1`.** Dos preguntas montan un supuesto distinto dentro del supuesto de la nube: la pregunta 2 de `nube-arcedo` usa PTA (`video/nube-arcedo/narration.json:202`, `s05-01`), cuando `op5s1` diseña PHS, y su respuesta (bajar el umbral de Entra a 5) no es una decisión del Consorcio; 4 también cumpliría la regla. La pregunta 3 de `mfa-arcedo` pone la directiva resistente al *phishing* sobre un «grupo de administración» (`video/mfa-arcedo/narration.json:247`, `s07-01`), porque la regla del token nuevo es de grupo o rol (`docs/superpowers/sources/2026-11-29-op5-fuentes-microsoft.md:579`), cuando `op5s1` la asigna a los «roles de administración» (`src/data/opo/supuestos/op5s1.ts:542`). No chocan (los dos van rotulados «supuesto»), pero un guion posterior no debe dar ninguno de los dos como el diseño de `op5s1` (R31, R32).
124. **`OU=Oficinas` sin subdivisión.** El canon dice que `OU=Oficinas` reúne al personal de las tres oficinas comarcales (`src/data/opo/supuestos/op5s1.ts:155`), no si hay una OU por oficina. La pregunta 1 de `ldap-arcedo` cuelga a Marta Gil directamente de `OU=Oficinas` (`video/ldap-arcedo/narration.json:88`, `s03-01`; `storyboard.json:69`). La respuesta no cambia con una OU intermedia, pero el DN de pantalla sí; si se fija una OU por oficina, hay que corregir ese DN (R28).
125. **Dos deducciones en `dominio-arcedo`.** La respuesta de la pregunta 1, «Ni grupos ni permisos: es otra entidad de seguridad, con otro SID», añade a la lección, que solo dice que la cuenta creada de nuevo es «otra entidad de seguridad, con otro SID» (`src/data/opo/op5-m2.ts:174`; el SID «nunca se reutiliza», `:169`), que no hereda grupos ni permisos: se deduce, no está escrito. La pregunta 2 da por hecho que DC2 tiene RID libres de su último bloque, que es lo que implican `src/data/opo/op5-m2.ts:117` (bloques de 500) y `:169`; ninguna pieza dice cuántos le quedan. Ninguna de las dos choca con nada (R29).
126. **Rótulos de `dominio-arcedo` que dependen de fuentes archivadas o ausentes.** El límite de 0 a 14 de la GPO de contraseñas sale de una ficha archivada (`src/data/opo/op5-m2.ts:293`); el vídeo lo pone solo en pantalla, rotulado «ficha archivada», y no lo pregunta, sin comprobar si las versiones actuales de Windows Server lo mantienen. «AGDLP no es término de Microsoft» lo dicen la lección (`src/data/opo/op5-m2.ts:207`) y el dosier (lista de «sin fuente»); el vídeo lo deja en el rótulo `habit` de s07 y ya no en la voz: si una fuente de Microsoft usara la sigla, habría que cambiar a la vez el rótulo y la lección. Y «la OU no es un límite de seguridad», que la fila del diseño ponía entre lo que el vídeo aclara, no tiene fuente: la lección solo dice que las OU sirven para aplicar directiva de grupo y delegar autoridad (`src/data/opo/op5-m2.ts:45`) y ningún dosier op5 trae «límite» ni «frontera» de seguridad. El vídeo no lo dice; si se quiere enseñar, hace falta antes una fuente de Microsoft en el dosier (R29).
127. **Personas de ejercicio en los vídeos del bloque, y una nota caducada.** Ana Ruiz sale en los ganchos de `dominio-arcedo` (solo en pantalla) y `kerberos-arcedo`, y en la secuencia de `ldap-arcedo`; Marta Gil se traslada a la sede solo como supuesto en la pregunta 1 de `ldap-arcedo`, sin tocar su oficina de `op5s2` (`src/data/opo/supuestos/op5s2.ts:86`); Pablo Sanz no sale en ningún vídeo, y la persona de la pregunta 1 de `dominio-arcedo` no tiene nombre. La nota de R29 que dice que el vídeo evita a Pablo Sanz «para no contradecir `ldap-arcedo` (Pablo se cambia de OU)» (`docs/superpowers/plans/fichas-redes/R29-op5m2.md:224`–`225`) está caducada: es Marta Gil, y como supuesto (R28; segunda revisión, BAJA 9). §7f no cambia.
128. **Las 08:15, dos veces.** `kerberos-arcedo` abre con Ana Ruiz entrando «a las ocho y cuarto» (`video/kerberos-arcedo/narration.json:28`, `s01-01`), la hora de la lección (`src/data/opo/op5-m3.ts:29`); `op6s2` tiene otra 08:15, la revisión de los 46 servidores del CPD (`src/data/opo/supuestos/op6s2.ts:67`, §7b). Son días distintos y sin fecha (punto 107); no chocan, pero ningún guion debe unir los dos episodios (R30).
129. **El cortafuegos de la pregunta 2 de `kerberos-arcedo`.** La voz y el escenario lo ponen «entre una oficina comarcal y el CPD» (`video/kerberos-arcedo/narration.json:197`, `:202`, `s06-01`); la pantalla lo dibuja como el cortafuegos de la sede de `op2s2`, «entre el encaminador central y el CPD» (§7e, `src/data/opo/supuestos/op2s2.ts:123`), con «regla supuesta: 88/UDP sí, 88/TCP no» (`storyboard.json:115`). Encaja, porque el tráfico de una oficina hacia DC1 y DC2 pasa por ahí, y la regla va rotulada como supuesta; no debe leerse como una regla de ese cortafuegos (su regla 14 es de ICMP, punto 49). Sigue abierto cuántos cortafuegos tiene la sede (punto 58). La nota de R30 «no he cotejado §7e» está superada por la revisión de exactitud (B5).
130. **StartTLS en DC1 y DC2.** La escena s09 de `kerberos-arcedo` rotula los dos controladores con «LDAPS 636 · StartTLS 389 · certificado de la CA interna del Consorcio» (`video/kerberos-arcedo/storyboard.json:159`), sin rótulo de supuesto. §7f solo fija que aceptan LDAPS en el 636 (`src/data/opo/op5-m1.ts:314`); `op5m3` cuenta StartTLS en el 389 como una de las vías de TLS que documenta Microsoft (`src/data/opo/op5-m3.ts:179`), y la secuencia de `op5m1` lo usa contra el DC como «ejemplo de cómo debe hacerse». Con un certificado de servidor, que un DC acepte StartTLS es coherente, pero ninguna pieza lo fija para el Consorcio: o se añade a §7f con una cita, o el rótulo lo marca como valor del fabricante. La voz solo dice «aceptan conexiones cifradas con TLS» (`narration.json:355`, `s09-06`).
131. **Lo que `mfa-arcedo` deja sin fijar.** Los roles «Prepara», «Aprueba» y «Revisión» de la aplicación de nóminas son del supuesto de la pregunta 2 (`video/mfa-arcedo/narration.json:168`, `s05-01`), no del canon; se evitó un nombre con «cierre», por la tarea `nom-cierre` de `op5s2` (`src/data/opo/supuestos/op5s2.ts:237`), y «Supervisión», porque la imagen del banco hace del supervisor el rol excluido. Cuánto tarda el token nuevo tras un cambio de grupo no lo dicen ni la lección ni el dosier: con evaluación continua los tokens pueden durar hasta 28 horas (`src/data/opo/op5-m5.ts:325`) y el cambio de grupo no es evento crítico, así que ningún guion debe poner un plazo. Y el canon no dice qué tipo de segundo factor usa el teletrabajo (§7e); el gancho no lo sugiere débil ni fuerte (R32).
132. **Imágenes compartidas del bloque.** `ldap-arcedo` y `dominio-arcedo` llaman «cajón» a la OU; es la misma imagen para el mismo concepto, y si uno la cambia, el otro tiene que seguirlo (R28). Hay llaves en tres vídeos: la del cajón de una OU que se da a quien se delega (`video/dominio-arcedo/narration.json:52`, `s02-03`), la llave maestra y las cerraduras de cada piso de `kerberos-arcedo` (`video/kerberos-arcedo/narration.json:422`, `s11-02`) y la del aparcacoches para el token de OAuth de `nube-arcedo` (`video/nube-arcedo/narration.json:325`, `s08-02`); `mfa-arcedo` habla de una «llave de seguridad», el objeto, con la imagen de la tarjeta del gimnasio (`video/mfa-arcedo/narration.json:60`, `s02-05`). Las notas de R30 (la llave de `mfa-arcedo` «que solo gira en su cerradura») y de R32 (el «pase» de `dominio-arcedo`) están caducadas: `mfa-arcedo` cambió la cerradura por el torno del gimnasio y el token ya no es un «pase», y `dominio-arcedo` usa «bono» (`video/dominio-arcedo/narration.json:240`, `s07-03`). Quien revise la naturalidad del bloque decide si sobran llaves (R30, R32).
133. **Restos de versiones anteriores en los `storyboard.json`.** El `goal` de `s10-p4` de `kerberos-arcedo` aún da el rótulo «pregunta tipo test · ejemplo» (`video/kerberos-arcedo/storyboard.json:177`), cuando el `tag` del JSON dice «… · ejemplo · supuesto» (`narration.json:370`); los de `s04-p1` y `s06-p2` de `dominio-arcedo` citan entradas de pregunta que ya no dice la voz, «Esta va de alguien que se fue y vuelve» y «Ahora, una mañana sin el primer controlador» (`video/dominio-arcedo/storyboard.json:82`, `:116`). El motor dibuja el `tag`, así que el estado de §8 no cambia; conviene igualarlos al congelar.

Añadidos el 2026-12-02 con la ampliación de `video/ldap-arcedo` (R28). Abiertos.

149. **Qué hacen DC1 y DC2 con un bind anónimo o no autenticado.** No lo dice ninguna fuente (ni el dosier de Microsoft ni §7f); la lección solo da lo que pide la RFC 4513 a cualquier servidor (`src/data/opo/op5-m1.ts:178`, `:179`). `video/ldap-arcedo` lo cuenta con un servidor genérico (`video/ldap-arcedo/storyboard.json:182`, `s10-sesion`) y pone las preguntas 4 y 5 en otra organización (R28).
150. **Corregido en el PR 165 (2026-12-02). Errata: falta el carácter nulo entre los escapes del DN.** La lección (`src/data/opo/op5-m1.ts:90`) y la tarjeta `fco505` (`src/data/opo/op5-cards.ts:13`) dan la lista de lo que hay que escapar en un DN sin el carácter nulo, que la RFC 4514 §2.4 incluye (`docs/superpowers/sources/2026-11-29-op5-fuentes.md:179`); la tarjeta sí lo pone en la del filtro. `video/ldap-arcedo` lo enseña en pantalla (`video/ldap-arcedo/storyboard.json:83`, `s04-escape`). Propuesta: añadir «y el carácter nulo» en los dos sitios (R28).
