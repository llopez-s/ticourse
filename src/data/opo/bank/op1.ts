import type { Question } from '../../../lib/types';

// Preguntas reservadas del simulacro para el bloque op1: nunca salen en el
// test de una lección. Ids ob-op1-NNN. Ocho por lección (op1m1 … op1m5), en
// ese orden; cada clave sale de las lecciones del bloque (op1 no tiene dosier).
const D = 'Redes de comunicaciones' as const;

export const OP1_BANK: Question[] = [
  // ── op1m1 · OSI, TCP/IP, Ethernet, IPv4, ICMP, TCP ──────────────────────
  {
    id: 'ob-op1-001',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la trama Ethernet II, señale la respuesta INCORRECTA.',
    choices: [
      'El EtherType 0x86DD indica que la trama transporta un paquete IPv6',
      'Si el paquete ocupa menos de 46 bytes, se añade relleno hasta completar el campo de datos',
      'Con una etiqueta 802.1Q, la trama máxima pasa de 1518 a 1526 bytes',
      'Una trama con el FCS erróneo se descarta: el CRC detecta errores, pero no los corrige',
    ],
    answer: 2,
    explain:
      'Es falsa la de 1526 bytes: la etiqueta 802.1Q añade 4 bytes, así que la trama máxima pasa de 1518 a 1522. Las otras tres son ciertas: 0x86DD es el EtherType de IPv6, el campo de datos tiene un mínimo de 46 bytes que se completa con relleno y el FCS solo detecta errores, de modo que la trama dañada se descarta.',
  },
  {
    id: 'ob-op1-002',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En una captura, la cabecera de un paquete IPv4 lleva el campo IHL con el valor 7. ¿Cuánto mide esa cabecera?',
    choices: ['28 bytes', '7 bytes', '56 bytes', '14 bytes'],
    answer: 0,
    explain:
      'IHL expresa la longitud de la cabecera en palabras de 32 bits, es decir, de 4 bytes: 7 × 4 = 28 bytes, los 20 fijos más 8 de opciones. Leer el valor directamente como bytes (7) es el error más tentador; 56 saldría contando unidades de 8 bytes, que son las del desplazamiento del fragmento, no las de IHL.',
  },
  {
    id: 'ob-op1-003',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Un traceroute clásico, que envía sondas UDP dirigidas a un puerto alto, deja de enviar sondas cuando recibe un mensaje concreto del equipo de destino. ¿Cuál?',
    choices: [
      'Tiempo excedido (tipo 11, código 0)',
      'Destino inalcanzable, equipo (tipo 3, código 1)',
      'Respuesta de eco (tipo 0)',
      'Destino inalcanzable, puerto (tipo 3, código 3)',
    ],
    answer: 3,
    explain:
      'Las sondas UDP van a un puerto alto en el que no escucha nadie; al llegar al destino, este responde con un destino inalcanzable por puerto (tipo 3, código 3) y traceroute sabe que ha terminado. El tiempo excedido es lo que devuelven los saltos intermedios al agotarse el TTL, y la respuesta de eco solo cierra la variante que usa peticiones de eco.',
  },
  {
    id: 'ob-op1-004',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la cabecera IPv4 y la fragmentación, señale la respuesta INCORRECTA.',
    choices: [
      'Cada encaminador resta 1 al TTL y recalcula la suma de comprobación de la cabecera',
      'El campo identificación cambia en cada fragmento para que el destino pueda ordenarlos',
      'Los fragmentos solo se reensamblan en el destino final, nunca en los encaminadores',
      'Con 16 bits de longitud total, un datagrama no puede superar los 65 535 bytes',
    ],
    answer: 1,
    explain:
      'Es falsa la del campo identificación: vale lo mismo en todos los fragmentos de un datagrama, y así el destino sabe qué fragmentos van juntos; la posición de cada uno la da el desplazamiento. Las demás son ciertas: el TTL baja en cada salto y obliga a recalcular la suma, solo reensambla el destino y la longitud total tiene 16 bits.',
  },
  {
    id: 'ob-op1-005',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Llega a un equipo un fragmento IPv4 con el indicador MF a 0 y el campo de desplazamiento del fragmento a 185. ¿Qué se deduce?',
    choices: [
      'Es un datagrama sin fragmentar, porque MF vale 0',
      'Es el primer fragmento y le siguen otros 185',
      'Es el último fragmento y sus datos empiezan en el byte 1480',
      'Es el último fragmento y sus datos empiezan en el byte 185',
    ],
    answer: 2,
    explain:
      'MF a 0 indica que no quedan más fragmentos, y un desplazamiento distinto de 0 descarta que sea un datagrama entero: es el último. El desplazamiento se mide en unidades de 8 bytes, así que sus datos empiezan en 185 × 8 = 1480. Leer 185 como bytes es la trampa; un datagrama sin fragmentar llevaría MF a 0 y desplazamiento 0.',
  },
  {
    id: 'ob-op1-006',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un segmento TCP con número de secuencia 7000 transporta 500 bytes de datos y llega sin errores. ¿Qué número de acuse envía el receptor?',
    choices: ['7499', '7500', '7501', '7001'],
    answer: 1,
    explain:
      'El acuse indica el siguiente byte que se espera. Los 500 bytes ocupan los números 7000 a 7499, de modo que el receptor pide el 7500. El 7499 tienta porque es el último byte recibido, no el siguiente; el 7501 sumaría un número de más, como si el segmento llevara SYN o FIN, que consumen uno aunque no lleven datos.',
  },
  {
    id: 'ob-op1-007',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre TCP, señale la respuesta INCORRECTA.',
    choices: [
      'Un segmento con el indicador RST aborta la conexión sin cierre ordenado',
      'Sin la opción de escalado de ventana, la ventana anunciada no pasa de 65 535 bytes',
      'La RFC 9293 es la norma de TCP que sustituye a la RFC 793',
      'El cierre ordenado necesita normalmente tres segmentos, igual que la apertura',
    ],
    answer: 3,
    explain:
      'Es falsa la del cierre: cada sentido se cierra por separado con un FIN y su ACK, así que el cierre ordenado necesita normalmente cuatro segmentos, no tres. Las demás son ciertas: RST corta la conexión, la ventana tiene 16 bits y solo pasa de 65 535 con el escalado de la RFC 7323, y la RFC 9293 sustituye a la 793.',
  },
  {
    id: 'ob-op1-008',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Por qué una petición ARP nunca llega a un equipo situado al otro lado de un encaminador?',
    choices: [
      'Porque viaja directamente sobre Ethernet, con su propio EtherType y sin cabecera IP',
      'Porque sale con TTL 1 y el primer encaminador la descarta al restarle 1',
      'Porque va dirigida a un puerto UDP que los encaminadores filtran por defecto',
      'Porque se envía a una dirección de multidifusión que solo existe en el enlace',
    ],
    answer: 0,
    explain:
      'ARP no va dentro de un paquete IP: se transporta directamente en la trama Ethernet, con EtherType 0x0806, y un encaminador solo reenvía paquetes IP. Lo del TTL tienta, pero ARP no tiene TTL porque no lleva cabecera IP; tampoco usa puertos, y la petición va a la dirección de difusión, no a una de multidifusión.',
  },

  // ── op1m2 · Direccionamiento IPv4 e IPv6 y subredes ──────────────────────
  {
    id: 'ob-op1-009',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: en la red de reserva de las oficinas comarcales, un equipo tiene la dirección `10.20.11.77/28`. ¿Cuál es la dirección de difusión de su subred?',
    choices: ['10.20.11.79', '10.20.11.255', '10.20.11.63', '10.20.11.80'],
    answer: 0,
    explain:
      'Un /28 es la máscara 255.255.255.240, con bloques de 16 en el cuarto octeto: 0, 16, 32, 48, 64, 80… El 77 cae en el bloque que empieza en 64, así que la red es 10.20.11.64 y la difusión, una antes de la siguiente red: 10.20.11.79. El .255 sería la difusión con un /24, y el .80 ya es la red siguiente.',
  },
  {
    id: 'ob-op1-010',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Supuesto: otra oficina comarcal del Consorcio recibe `10.20.9.0/24` y debe alojar 60 puestos, 25 teléfonos IP y el enlace punto a punto con el operador. Se aplica VLSM de mayor a menor, cada necesidad en el primer bloque libre. ¿Qué subred reciben los teléfonos?',
    choices: ['10.20.9.64/26', '10.20.9.64/27', '10.20.9.32/27', '10.20.9.96/27'],
    answer: 1,
    explain:
      'Los 60 puestos necesitan un /26 (62 utilizables) y ocupan 10.20.9.0/26, hasta la .63. Los 25 teléfonos caben en un /27 (30 utilizables) y el primer bloque libre es 10.20.9.64/27; el enlace irá después, en 10.20.9.96/30. 10.20.9.32/27 se solaparía con los puestos, y un /26 para los teléfonos desperdiciaría 32 direcciones.',
  },
  {
    id: 'ob-op1-011',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un administrador quiere anunciar con una sola ruta las redes `10.20.48.0/24`, `10.20.49.0/24` y `10.20.50.0/24`, y propone el resumen `10.20.48.0/22`. ¿Qué problema tiene esa propuesta?',
    choices: [
      'No cubre 10.20.50.0/24, porque un /22 solo abarca dos redes /24',
      'No es válida, porque 48 no es múltiplo del tamaño de bloque de un /22',
      'Se queda corta: para cubrir tres redes /24 hace falta un /21',
      'Incluye también 10.20.51.0/24, que no está entre las tres redes',
    ],
    answer: 3,
    explain:
      'Un /22 abarca cuatro redes /24 y, como 48 es múltiplo de 4, 10.20.48.0/22 va de 10.20.48.0 a 10.20.51.255: cubre las tres, pero también 10.20.51.0/24, que no es de la lista. El resumen solo es exacto cuando el número de redes es potencia de dos. Un /21 cubriría ocho redes, con más desperdicio todavía.',
  },
  {
    id: 'ob-op1-012',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los rangos IPv4 de uso especial, señale la respuesta INCORRECTA.',
    choices: [
      'El bloque privado 172.16.0.0/12 llega hasta 172.31.255.255',
      'El bloque 100.64.0.0/10 es el espacio compartido para CGNAT de la RFC 6598',
      'El bloque 169.254.0.0/16 es uno de los rangos privados de la RFC 1918',
      'El bloque 192.0.2.0/24 está reservado para documentación por la RFC 5737',
    ],
    answer: 2,
    explain:
      'Es falsa la de 169.254.0.0/16: es el bloque de enlace local de la RFC 3927, el que Microsoft llama APIPA, y el equipo se lo asigna cuando no obtiene dirección por DHCP. La RFC 1918 define solo 10.0.0.0/8, 172.16.0.0/12 y 192.168.0.0/16. Las otras tres afirmaciones son ciertas.',
  },
  {
    id: 'ob-op1-013',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la traducción de direcciones (NAT), señale la respuesta INCORRECTA.',
    choices: [
      'El NAT estático fija una correspondencia uno a uno y permanente, útil para publicar un servidor',
      'Con NAT dinámico, si se agota el conjunto de direcciones públicas, el siguiente equipo no sale',
      'PAT distingue las conversaciones de los distintos equipos por su puerto de destino',
      'La RFC 3022 llama NAPT a la traducción que cambia a la vez la dirección y el puerto',
    ],
    answer: 2,
    explain:
      'Es falsa la de PAT: lo que reescribe y usa para distinguir cada conversación es el puerto de origen, no el de destino, que suele ser el mismo para todos. Las demás son ciertas: el NAT estático es uno a uno y admite conexiones iniciadas desde fuera, el dinámico deja sin salida al agotar el conjunto y NAPT es el nombre de la RFC 3022.',
  },
  {
    id: 'ob-op1-014',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      '¿Cuál es la forma canónica, según la RFC 5952, de la dirección `2001:0DB8:0000:0000:0001:0000:0000:0000`?',
    choices: ['2001:db8:0:0:1::', '2001:db8::1:0:0:0', '2001:0db8:0:0:1::', '2001:db8::1::'],
    answer: 0,
    explain:
      'Hay dos secuencias de ceros: los grupos 3 y 4 (dos grupos) y los grupos 6 a 8 (tres). La RFC 5952 manda usar «::» en la más larga, quitar los ceros a la izquierda y escribir en minúsculas: 2001:db8:0:0:1::. 2001:db8::1:0:0:0 es la misma dirección, pero abrevia la secuencia corta; la que conserva 0db8 no es canónica y la de dos «::» es inválida.',
  },
  {
    id: 'ob-op1-015',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: '¿Con qué mensajes ICMPv6 descubre un equipo IPv6 los encaminadores de su enlace?',
    choices: [
      'Neighbor Solicitation (tipo 135) y Neighbor Advertisement (tipo 136)',
      'Router Solicitation (tipo 133) y Router Advertisement (tipo 134)',
      'Router Solicitation (tipo 134) y Router Advertisement (tipo 133)',
      'Router Solicitation (tipo 133) y Neighbor Advertisement (tipo 136)',
    ],
    answer: 1,
    explain:
      'NDP descubre los encaminadores con Router Solicitation (133), que envía el equipo, y Router Advertisement (134), con el que responde el encaminador y anuncia el prefijo. El par 135/136 tienta porque también es de NDP, pero sirve para averiguar la MAC de un vecino; la opción con 134 y 133 invierte los números.',
  },
  {
    id: 'ob-op1-016',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un equipo con la MAC `00:00:5e:00:53:10` forma su identificador de interfaz IPv6 con EUI-64 modificado. ¿Cuál obtiene?',
    choices: [
      '0000:5eff:fe00:5310',
      '0200:5e00:53ff:fe10',
      '0200:5efe:ff00:5310',
      '0200:5eff:fe00:5310',
    ],
    answer: 3,
    explain:
      'Se parte la MAC en dos mitades (00:00:5e y 00:53:10), se insertan los bytes ff:fe entre ellas y se invierte el séptimo bit del primer byte, que pasa de 00 a 02: 0200:5eff:fe00:5310. La primera opción olvida invertir ese bit, que es el fallo más habitual; las otras colocan ff:fe en otro sitio o en otro orden.',
  },

  // ── op1m3 · Conmutación, STP, VLAN y 802.1Q ──────────────────────────────
  {
    id: 'ob-op1-017',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la etiqueta IEEE 802.1Q, señale la respuesta INCORRECTA.',
    choices: [
      'Su TPID vale 0x8100 e indica que la trama va etiquetada',
      'Se inserta entre el campo EtherType y el campo de datos de la trama',
      'Su campo PCP tiene 3 bits y es lo que se conoce como 802.1p',
      'Su bit DEI marca las tramas que pueden descartarse antes si hay congestión',
    ],
    answer: 1,
    explain:
      'Es falsa la de la posición: la etiqueta se inserta entre la MAC de origen y el EtherType, y su TPID ocupa justo el lugar donde una trama sin etiqueta lleva el EtherType; por eso hay que recalcular el FCS. Las otras tres son ciertas: TPID 0x8100, PCP de 3 bits (802.1p) y DEI para el descarte preferente.',
  },
  {
    id: 'ob-op1-018',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Con sus temporizadores por defecto, ¿cuánto tarda el árbol de expansión original (IEEE 802.1D) en recuperar la conectividad tras un cambio de topología?',
    choices: [
      'Entre 2 y 6 segundos',
      'Entre 15 y 20 segundos',
      'Entre 30 y 50 segundos',
      'Entre 60 y 90 segundos',
    ],
    answer: 2,
    explain:
      'Con hello de 2 s, forward delay de 15 s y max age de 20 s, el STP original tarda entre 30 y 50 segundos en volver a reenviar tras un cambio. Converger en pocos segundos o menos es justo la mejora de RSTP (802.1w), gracias a la negociación directa entre vecinos y a los puertos de borde, y por eso tienta la primera opción.',
  },
  {
    id: 'ob-op1-019',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'Un equipo conectado a un conmutador deja de transmitir. Con el valor de envejecimiento recomendado por IEEE 802.1D, ¿cuándo se borra su entrada aprendida de la tabla MAC?',
    choices: [
      'Tras 300 segundos sin ver tramas con esa dirección de origen',
      'Tras 30 segundos sin ver tramas con esa dirección de origen',
      'Tras 120 segundos sin ver tramas con esa dirección de origen',
      'Tras 600 segundos sin ver tramas con esa dirección de origen',
    ],
    answer: 0,
    explain:
      '802.1D recomienda un envejecimiento de 300 segundos: si en ese tiempo no llega ninguna trama con esa MAC como origen, la entrada dinámica caduca y una trama dirigida a ella volverá a inundarse. Las entradas estáticas no caducan, pero aquí se trata de una aprendida. Las demás cifras no corresponden al valor recomendado por el estándar.',
  },
  {
    id: 'ob-op1-020',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre el árbol de expansión (STP y RSTP), señale la respuesta INCORRECTA.',
    choices: [
      'Se elige como puente raíz el conmutador con el menor identificador de puente',
      'La prioridad por defecto es 32768 y se configura en múltiplos de 1024',
      'Cada conmutador que no es raíz elige como puerto raíz el de menor coste hacia la raíz',
      'En RSTP, los puertos de borde que dan a equipos finales pasan a reenviar de inmediato',
    ],
    answer: 1,
    explain:
      'Es falsa la de los múltiplos: la prioridad por defecto es 32768, pero se configura en múltiplos de 4096, no de 1024. Las demás son ciertas: gana el menor identificador de puente (primero la prioridad y después la MAC), el puerto raíz es el de menor coste hacia la raíz y los puertos de borde de RSTP reenvían sin esperar.',
  },
  {
    id: 'ob-op1-021',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: en un enlace troncal 802.1Q, un extremo tiene como VLAN nativa (el nombre que dan los fabricantes al PVID del troncal) la 999 y el otro, la VLAN 1. ¿Qué consecuencia tiene?',
    choices: [
      'El troncal deja de transportar las tramas etiquetadas de todas las VLAN',
      'Los dos conmutadores acuerdan mediante LACP una VLAN nativa común',
      'Las tramas de la VLAN 999 llegan duplicadas, una con etiqueta y otra sin ella',
      'Las tramas sin etiqueta salen de una VLAN en un extremo y entran en otra en el otro',
    ],
    answer: 3,
    explain:
      'En un troncal, la VLAN nativa viaja sin etiqueta y cada extremo asigna lo que recibe sin etiqueta a su propia nativa. Si no coinciden, el tráfico sin etiqueta salta de la VLAN 999 a la 1 y al revés. Las tramas etiquetadas no se ven afectadas, porque llevan su VID; LACP agrega enlaces y no negocia VLAN.',
  },
  {
    id: 'ob-op1-022',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En el puerto P3 de un conmutador de acceso de la sede hay un teléfono IP y, detrás de él, un PC. El puerto es de acceso en la VLAN 10 con la VLAN de voz 30, una función de los fabricantes. ¿Cómo llegan al conmutador las tramas de cada equipo?',
    choices: [
      'Las del PC etiquetadas con la VLAN 10 y las del teléfono con la VLAN 30',
      'Las del PC con la etiqueta de la VLAN 10 y las del teléfono sin etiqueta',
      'Las del PC sin etiqueta y las del teléfono etiquetadas con la VLAN 30',
      'Las dos sin etiqueta, y el conmutador separa voz y datos por la MAC',
    ],
    answer: 2,
    explain:
      'El puerto sigue siendo de acceso para el PC, que envía sin etiqueta y no sabe en qué VLAN está; el teléfono etiqueta sus tramas con la VLAN de voz, normalmente con un PCP más alto, y suele aprender esa VLAN por LLDP-MED. Que el PC etiquete es el error tentador: en un puerto de acceso el equipo final no etiqueta.',
  },
  {
    id: 'ob-op1-023',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre la agregación de enlaces con LACP, señale la respuesta INCORRECTA.',
    choices: [
      'Se definió originalmente en IEEE 802.1w y hoy forma parte de 802.1AX',
      'Un extremo en modo activo inicia la negociación y uno en modo pasivo solo responde',
      'Los enlaces miembros deben ser punto a punto, de igual velocidad y en dúplex completo',
      'Solo se agrupan los enlaces que conectan con el mismo vecino',
    ],
    answer: 0,
    explain:
      'Es falsa la del origen: LACP se definió en IEEE 802.3ad, en el año 2000, y pasó en 2008 a 802.1AX; 802.1w es RSTP. Las demás son ciertas: el modo activo inicia y el pasivo responde, los miembros han de ser punto a punto, de la misma velocidad y en dúplex completo, y solo se agrupan enlaces hacia el mismo vecino.',
  },
  {
    id: 'ob-op1-024',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El CPD de otra organización sigue un diseño spine-leaf con cuatro conmutadores spine. ¿Qué se cumple entre dos servidores conectados a hojas distintas?',
    choices: [
      'Hay un único camino activo, porque el árbol de expansión bloquea los demás',
      'Hay cuatro caminos de igual coste, y todos pasan por hoja, spine y hoja',
      'Hay cuatro caminos, pero el número de saltos depende de qué hojas sean',
      'Hay dos caminos, porque cada hoja se conecta solo a dos de los cuatro spines',
    ],
    answer: 1,
    explain:
      'En spine-leaf cada hoja se conecta a todos los spines y no hay enlaces hoja-hoja ni spine-spine, así que entre dos hojas hay tantos caminos de igual coste como spines, cuatro, y todos tienen la misma longitud: hoja, spine, hoja. La opción de los saltos variables describe una red sin ese patrón; conectar cada hoja a solo dos spines rompe el diseño.',
  },

  // ── op1m4 · Encaminamiento: estático, OSPF, BGP, VRRP ────────────────────
  {
    id: 'ob-op1-025',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre los tipos de LSA de OSPF, señale la respuesta INCORRECTA.',
    choices: [
      'El LSA tipo 1 lo genera cada encaminador y describe sus enlaces dentro de su área',
      'El LSA tipo 2 lo genera el ABR y describe los encaminadores de una red de difusión',
      'El LSA tipo 3 lo genera el ABR y describe redes de otras áreas',
      'El LSA tipo 4 lo genera el ABR e indica cómo llegar a un ASBR de otra área',
    ],
    answer: 1,
    explain:
      'Es falsa la del tipo 2: el LSA de red lo genera el DR del segmento, no el ABR, y describe los encaminadores conectados a esa red de difusión, sin salir de su área. Las demás son ciertas: el tipo 1 lo emite cada encaminador sobre sus propios enlaces, y el ABR genera los tipos 3 (redes de otras áreas) y 4 (cómo llegar a un ASBR).',
  },
  {
    id: 'ob-op1-026',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'En un segmento Ethernet donde OSPF ya ha elegido DR y BDR, arranca un encaminador nuevo con una prioridad mayor que la de los dos. ¿Qué ocurre con el papel de DR?',
    choices: [
      'El nuevo desplaza al DR en cuanto forma la adyacencia, por tener más prioridad',
      'Se repite la elección y gana el encaminador con el Router ID más alto',
      'El DR actual conserva su papel, porque la elección no es expropiativa',
      'El DR actual deja de serlo y el segmento queda sin DR hasta otra elección',
    ],
    answer: 2,
    explain:
      'En OSPF la elección de DR no es expropiativa: un encaminador que arranca después, aunque tenga más prioridad, no le quita el papel al DR que ya estaba. Desplazarlo es lo que tienta, porque es lo que hace VRRP con su expropiación activada por defecto. El Router ID solo desempata entre prioridades iguales y no provoca una nueva elección.',
  },
  {
    id: 'ob-op1-027',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿A qué dirección de multidifusión envía OSPF los mensajes dirigidos solo al DR y al BDR?',
    choices: ['224.0.0.5', '224.0.0.9', '224.0.0.18', '224.0.0.6'],
    answer: 3,
    explain:
      'OSPF usa 224.0.0.6 para hablar con el DR y el BDR, y 224.0.0.5 para todos los encaminadores OSPF del enlace, que es el distractor más cercano. 224.0.0.9 es la dirección de multidifusión de RIPv2 y 224.0.0.18, la que usa VRRP para sus anuncios periódicos.',
  },
  {
    id: 'ob-op1-028',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'El encaminador central del Consorcio tiene estas rutas: `0.0.0.0/0` por wan0; `10.20.0.0/16` por core0; `10.20.12.0/24` por core1; `10.20.12.128/25` por core2; `10.20.12.192/26` por lan3; `10.20.40.0/22` por core3. ¿Por dónde sale un paquete con destino `10.20.13.5`?',
    choices: ['Por core0', 'Por core1', 'Por core3', 'Por wan0'],
    answer: 0,
    explain:
      '10.20.13.5 no pertenece a 10.20.12.0/24, que acaba en 10.20.12.255, ni a sus subredes /25 y /26, ni a 10.20.40.0/22. Solo la contienen 10.20.0.0/16 y la ruta por defecto, y gana el /16 por ser más largo: sale por core0. core1 tienta por el parecido del tercer octeto; wan0 solo se usa fuera de 10.20.0.0/16.',
  },
  {
    id: 'ob-op1-029',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: en el encaminador de la sede que da salida a Internet se introduce en OSPF la ruta por defecto estática hacia el operador, para que la aprendan los demás encaminadores. ¿Qué papel adquiere en OSPF y con qué tipo de LSA anuncia esa ruta?',
    choices: [
      'ABR, con un LSA tipo 5 externo',
      'ABR, con un LSA tipo 4 de resumen de ASBR',
      'ASBR, con un LSA tipo 3 de resumen',
      'ASBR, con un LSA tipo 5 externo',
    ],
    answer: 3,
    explain:
      'El encaminador que introduce en OSPF rutas de fuera, como una estática o las de BGP, es un ASBR, y las anuncia con LSA tipo 5, externos, que llegan a todo el dominio salvo a las áreas stub. El ABR es el que une áreas distintas y genera los resúmenes, así que no corresponde aquí: tener una ruta externa no convierte a nadie en ABR.',
  },
  {
    id: 'ob-op1-030',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre BGP versión 4, señale la respuesta INCORRECTA.',
    choices: [
      'Los vecinos no se descubren solos: se configuran de forma explícita',
      'Las sesiones entre vecinos se establecen sobre TCP, en el puerto 179',
      'El número de sistema autónomo tiene siempre 16 bits',
      'Un encaminador que ve su propio AS en el AS_PATH descarta el anuncio',
    ],
    answer: 2,
    explain:
      'Es falsa la del tamaño: el número de AS tenía 16 bits en origen, pero hoy puede tener 32. Las demás son ciertas: los vecinos BGP se configuran a mano, la sesión va sobre TCP en el puerto 179, lo que le ahorra un mecanismo propio de entrega fiable, y ver el propio número en AS_PATH revela un bucle y hace descartar el anuncio.',
  },
  {
    id: 'ob-op1-031',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En VRRP, ¿qué prioridad tiene el encaminador que usa la dirección IP virtual como dirección real de su interfaz?',
    choices: ['255', '254', '100', '1'],
    answer: 0,
    explain:
      'El valor 255 se reserva para el encaminador que tiene la IP virtual configurada como dirección real de su interfaz. La prioridad configurable va de 1 a 254, con 100 por defecto; por eso 254 es el distractor más tentador, ya que es el máximo que se puede configurar a mano, y 100 es solo el valor de partida.',
  },
  {
    id: 'ob-op1-032',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Un encaminador virtual VRRP para IPv4 se configura con el VRID 10 (en decimal). ¿Qué dirección MAC virtual usan los equipos de la subred para llegar a su puerta de enlace?',
    choices: [
      '00-00-5E-00-01-10',
      '00-00-5E-00-01-0A',
      '00-00-5E-00-53-0A',
      '01-00-5E-00-00-12',
    ],
    answer: 1,
    explain:
      'La MAC virtual de VRRP en IPv4 empieza por 00-00-5E-00-01 y su último byte es el VRID; un byte de MAC se escribe en hexadecimal, y 10 en decimal es 0A: 00-00-5E-00-01-0A. La opción terminada en 10 tienta porque copia el número sin convertirlo. Los equipos ven siempre esa MAC, actúe quien actúe como maestro.',
  },

  // ── op1m5 · WAN y WLAN ────────────────────────────────────────────────────
  {
    id: 'ob-op1-033',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre MPLS y las VPN de capa 3, señale la respuesta INCORRECTA.',
    choices: [
      'El LER pone o retira etiquetas en el borde y el LSR las intercambia en el núcleo',
      'El PE mantiene una tabla de rutas separada (VRF) para cada cliente',
      'Los PE intercambian entre sí las rutas de cada cliente mediante BGP',
      'El CE del cliente asigna la etiqueta interior que identifica su VPN',
    ],
    answer: 3,
    explain:
      'Es falsa la del CE: el equipo del cliente no sabe nada de etiquetas y entrega y recibe paquetes IP normales; las dos etiquetas las pone el PE de entrada. Las demás son ciertas: el LER trabaja en el borde y el LSR en el núcleo, el PE guarda una VRF por cliente y los PE se pasan las rutas de cada cliente por BGP.',
  },
  {
    id: 'ob-op1-034',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'En la jerarquía europea, ¿qué caudal tiene un circuito E1 y cómo se compone?',
    choices: [
      '2,048 Mbit/s, en 16 intervalos de 128 kbit/s',
      '2,048 Mbit/s, en 32 intervalos de 64 kbit/s',
      '1,544 Mbit/s, en 24 intervalos de 64 kbit/s',
      '64 kbit/s, en un único intervalo de tiempo',
    ],
    answer: 1,
    explain:
      'El E1 es el punto de partida de la jerarquía europea: 2,048 Mbit/s repartidos en 32 intervalos de 64 kbit/s (32 × 64 = 2048). La opción de 16 intervalos de 128 kbit/s da la misma cifra y por eso tienta, pero no es su estructura. Los 64 kbit/s son la capacidad de un solo intervalo, no la del circuito, y 1,544 Mbit/s no es el caudal del E1.',
  },
  {
    id: 'ob-op1-035',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      '¿Qué recomendaciones de la UIT-T fijan las rejillas de la multiplexación por longitud de onda densa (DWDM) y de la poco densa (CWDM)?',
    choices: [
      'DWDM en la G.694.2 y CWDM en la G.694.1',
      'Las dos en la G.694.1, con distinta separación',
      'DWDM en la G.694.1 y CWDM en la G.694.2',
      'Las dos en la G.694.2, con distinta separación',
    ],
    answer: 2,
    explain:
      'La rejilla de frecuencias de DWDM, la variante densa con la que se ilumina la fibra oscura, está en la UIT-T G.694.1; la de CWDM, con canales separados 20 nm, en la G.694.2. La primera opción invierte los números y es la confusión más habitual. Son dos recomendaciones hermanas, no una sola con dos separaciones.',
  },
  {
    id: 'ob-op1-036',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Supuesto: el Consorcio abre dos oficinas comarcales más y pasa a tener seis sedes. ¿Cuántos circuitos dedicados harían falta para unirlas todas con todas en malla completa?',
    choices: ['6', '12', '30', '15'],
    answer: 3,
    explain:
      'Una malla completa necesita un circuito por cada pareja de sedes: n × (n − 1) / 2. Con seis sedes son 6 × 5 / 2 = 15. El 30 olvida dividir entre dos y cuenta cada circuito dos veces; el 6 es la cifra de hoy, con cuatro sedes. Por eso una VPN de capa 3 sobre MPLS, con un acceso por sede, escala mejor.',
  },
  {
    id: 'ob-op1-037',
    domain: D,
    cognitiveLevel: 'understand',
    prompt: 'Sobre las enmiendas de IEEE 802.11, señale la respuesta INCORRECTA.',
    choices: [
      '802.11g trabaja en la banda de 5 GHz con OFDM',
      '802.11ac (Wi-Fi 5) trabaja solo en la banda de 5 GHz',
      '802.11n (Wi-Fi 4) trabaja en las bandas de 2,4 y 5 GHz',
      '802.11be (Wi-Fi 7) admite canales de hasta 320 MHz',
    ],
    answer: 0,
    explain:
      'Es falsa la de 802.11g: usa OFDM, pero en 2,4 GHz, y es compatible con 802.11b; la enmienda que usa OFDM en 5 GHz sin nombre comercial es 802.11a. Las demás son ciertas: 802.11ac solo trabaja en 5 GHz, 802.11n en las dos bandas y 802.11be (Wi-Fi 7) llega a canales de 320 MHz.',
  },
  {
    id: 'ob-op1-038',
    domain: D,
    cognitiveLevel: 'apply',
    prompt:
      'Una técnica recorre la sede con un portátil conectado a la red wifi corporativa y pasa de un punto de acceso a otro que anuncia el mismo SSID. ¿Qué cambia en su asociación?',
    choices: [
      'Cambia el SSID, porque cada punto de acceso anuncia su propio nombre',
      'Cambia el ESS, pero conserva el BSSID del primer punto de acceso',
      'Cambia el BSSID, pero sigue en el mismo SSID y en el mismo ESS',
      'Cambia el BSS, pero el BSSID es el mismo porque coincide con el SSID',
    ],
    answer: 2,
    explain:
      'Cada punto de acceso forma su propio BSS, identificado por su BSSID, que tiene formato de MAC de 48 bits: la de su radio. Varios BSS con el mismo SSID unidos por la red cableada forman un ESS, que para la usuaria es una sola red. Al cambiar de AP cambia el BSSID, no el SSID ni el ESS; el BSSID no es el nombre de la red.',
  },
  {
    id: 'ob-op1-039',
    domain: D,
    cognitiveLevel: 'understand',
    prompt:
      'En una WLAN gestionada por controlador con CAPWAP, ¿qué reparto de funciones permite que el punto de acceso procese toda la capa MAC y entregue el tráfico directamente en su conmutador?',
    choices: ['Local MAC', 'Split MAC', 'AP autónomo', 'Modo de distribución'],
    answer: 0,
    explain:
      'CAPWAP (RFC 5415) define dos repartos: en Local MAC el AP procesa toda la capa MAC y puede entregar el tráfico en su propio conmutador; en Split MAC solo hace lo que exige tiempo real, como balizas y ACK, y envía las tramas 802.11 por el túnel al controlador. Un AP autónomo no depende de ningún controlador, así que no es un modo de CAPWAP.',
  },
  {
    id: 'ob-op1-040',
    domain: D,
    cognitiveLevel: 'analyze',
    prompt:
      'Un punto de acceso necesita 28 W en su entrada de alimentación. ¿Cuál es el estándar PoE más bajo que garantiza esa potencia en el equipo alimentado?',
    choices: ['IEEE 802.3at (PoE+)', 'IEEE 802.3bt tipo 4', 'IEEE 802.3af (PoE)', 'IEEE 802.3bt tipo 3'],
    answer: 3,
    explain:
      '802.3at entrega 30 W en el PSE, pero solo garantiza 25,5 W en el PD por la pérdida en el cable, así que se queda corto para 28 W: es la trampa de mirar la potencia del puerto. El siguiente escalón, 802.3bt tipo 3, entrega 60 W y garantiza 51 W. El tipo 4 también serviría, pero no es el más bajo.',
  },
];
