import type { ReviewOverlay } from './types';

/** Redes y ENS, bloques op1 a op3: apartado que repasar y explicaciones que faltaban. */
export const OPO_A_REVIEW: ReviewOverlay = {
  op1m1q1: {
    heading: 'Dos modelos y una misma idea: encapsular',
  },
  op1m1q2: {
    heading: 'Capa de enlace: la trama Ethernet II y ARP',
  },
  op1m1q3: {
    heading: 'Capa de red: la cabecera IPv4 e ICMP',
  },
  op1m1q4: {
    heading: 'Capa de red: la cabecera IPv4 e ICMP',
  },
  op1m1q5: {
    heading: 'Capa de transporte: TCP, UDP y los puertos',
  },
  op1m1q6: {
    heading: 'Capa de transporte: TCP, UDP y los puertos',
  },
  op1m1q7: {
    heading: 'Capa de transporte: TCP, UDP y los puertos',
  },
  op1m1q8: {
    heading: 'Capa de red: la cabecera IPv4 e ICMP',
  },
  op1m2q1: {
    heading: 'CIDR: máscara, red, difusión y rango de hosts',
  },
  op1m2q2: {
    heading: 'CIDR: máscara, red, difusión y rango de hosts',
  },
  op1m2q3: {
    heading: 'CIDR: máscara, red, difusión y rango de hosts',
  },
  op1m2q4: {
    heading: 'IPv6: 128 bits y sin difusión',
  },
  op1m2q5: {
    heading: 'VLSM, superredes y resumen de rutas',
  },
  op1m2q6: {
    heading: 'Rangos de uso especial y NAT',
  },
  op1m2q7: {
    heading: 'IPv6: 128 bits y sin difusión',
  },
  op1m2q8: {
    heading: 'CIDR: máscara, red, difusión y rango de hosts',
  },
  op1m3q1: {
    heading: 'VLAN y la etiqueta 802.1Q',
  },
  op1m3q2: {
    heading: 'La tabla MAC: aprender, reenviar e inundar',
  },
  op1m3q3: {
    heading: 'Enlaces redundantes sin bucles: STP y RSTP',
  },
  op1m3q4: {
    heading: 'Enlaces redundantes sin bucles: STP y RSTP',
  },
  op1m3q5: {
    heading: 'Comunicar VLAN, agregar enlaces y diseñar la red',
  },
  op1m3q6: {
    heading: 'Comunicar VLAN, agregar enlaces y diseñar la red',
  },
  op1m3q7: {
    why: [
      'El envejecimiento decide cuánto tiempo conserva el conmutador una dirección aprendida. Acortarlo cambia cuándo se inunda una trama, pero el conmutador seguiría retirando la etiqueta exterior de la trama del atacante.',
      'La prioridad interviene en la elección del puente raíz y, con ella, en qué enlaces redundantes quedan bloqueados. No cambia cómo trata un troncal las tramas de su VLAN nativa, que es de lo que se aprovecha el doble etiquetado.',
      'LACP agrupa varios enlaces físicos en uno lógico para ganar capacidad y tolerancia a fallos. El grupo sigue siendo un troncal con su VLAN nativa, así que la trama con dos etiquetas lo atravesaría igual.',
      'El ataque necesita que el puerto del atacante esté en la VLAN nativa del troncal: el primer conmutador retira la etiqueta exterior y el segundo lee la interior. Si la nativa no tiene puertos de acceso, nadie puede emitir desde ella.',
    ],
    heading: 'VLAN y la etiqueta 802.1Q',
  },
  op1m3q8: {
    heading: 'Comunicar VLAN, agregar enlaces y diseñar la red',
  },
  op1m4q1: {
    heading: 'La tabla de rutas: prefijo más largo, distancia administrativa y métrica',
  },
  op1m4q2: {
    heading: 'La tabla de rutas: prefijo más largo, distancia administrativa y métrica',
  },
  op1m4q3: {
    heading: 'La tabla de rutas: prefijo más largo, distancia administrativa y métrica',
  },
  op1m4q4: {
    heading: 'La tabla de rutas: prefijo más largo, distancia administrativa y métrica',
  },
  op1m4q5: {
    heading: 'Protocolos interiores: del vector distancia de RIP al estado de enlace de OSPF',
  },
  op1m4q6: {
    heading: 'BGP: encaminar entre sistemas autónomos',
  },
  op1m4q7: {
    heading: 'Protocolos interiores: del vector distancia de RIP al estado de enlace de OSPF',
  },
  op1m4q8: {
    heading: 'Redundancia de la puerta de enlace: VRRP y HSRP',
  },
  op1m5q1: {
    heading: 'WAN: cuatro maneras de unir sedes',
  },
  op1m5q2: {
    heading: 'WAN: cuatro maneras de unir sedes',
  },
  op1m5q3: {
    heading: 'WLAN: enmiendas 802.11, bandas y canales',
  },
  op1m5q4: {
    heading: 'WLAN: enmiendas 802.11, bandas y canales',
  },
  op1m5q5: {
    heading: 'Arquitectura de la WLAN: controlador, itinerancia y PoE',
  },
  op1m5q6: {
    heading: 'Arquitectura de la WLAN: controlador, itinerancia y PoE',
  },
  op1m5q7: {
    heading: 'Arquitectura de la WLAN: controlador, itinerancia y PoE',
  },
  op1m5q8: {
    heading: 'WLAN: enmiendas 802.11, bandas y canales',
  },
  op2m1q1: {
    heading: 'El modelo jerárquico: acceso, distribución y núcleo',
  },
  op2m1q2: {
    heading: 'El modelo jerárquico: acceso, distribución y núcleo',
  },
  op2m1q3: {
    heading: 'Dimensionado: la sobresuscripción',
  },
  op2m1q4: {
    heading: 'Dimensionado: la sobresuscripción',
  },
  op2m1q5: {
    heading: 'Dimensionado: la sobresuscripción',
  },
  op2m1q6: {
    heading: 'Campus y CPD: del árbol a la hoja-espina',
  },
  op2m1q7: {
    heading: 'Segmentación: VLAN, VRF y separación física',
  },
  op2m1q8: {
    heading: 'Segmentación: VLAN, VRF y separación física',
  },
  op2m2q2: {
    heading: 'Cuando hay un NAT por medio: detección, UDP 4500 y TCP',
  },
  op2m2q3: {
    heading: 'IKEv2: cómo se ponen de acuerdo los dos extremos',
  },
  op2m2q4: {
    heading: 'Reclave y secreto perfecto hacia delante',
  },
  op2m2q5: {
    heading: 'Reclave y secreto perfecto hacia delante',
  },
  op2m2q6: {
    heading: 'Qué algoritmos elegir',
  },
  op2m2q7: {
    heading: 'MTU y MSS: lo que cabe por el túnel de respaldo',
  },
  op2m2q8: {
    heading: 'VPN por política, VPN por ruta y GRE sobre IPsec',
  },
  op2m3q1: {
    heading: 'Qué es acceso remoto para NIST',
  },
  op2m3q2: {
    heading: 'VPN de cliente con IPsec e IKEv2',
  },
  op2m3q3: {
    heading: 'VPN sobre TLS o DTLS, y WireGuard',
  },
  op2m3q4: {
    heading: 'VPN sobre TLS o DTLS, y WireGuard',
  },
  op2m3q5: {
    heading: 'Túnel completo o túnel dividido',
  },
  op2m3q6: {
    heading: 'Autenticación, MFA y el ENS',
  },
  op2m3q7: {
    heading: 'Confianza cero según NIST SP 800-207',
  },
  op2m3q8: {
    heading: 'Escritorio remoto, pasarela y bastión',
  },
  op2m4q1: {
    heading: 'Elegir el camino por aplicación',
  },
  op2m4q2: {
    heading: 'Qué es una SD-WAN según MEF 70.2',
  },
  op2m4q3: {
    heading: 'Superposición y subyacente',
  },
  op2m4q4: {
    heading: 'Edge, controlador y orquestador',
  },
  op2m4q5: {
    heading: 'Elegir el camino por aplicación',
  },
  op2m4q6: {
    heading: 'Elegir el camino por aplicación',
  },
  op2m4q7: {
    heading: 'Seguridad de la superposición',
  },
  op2m4q8: {
    heading: 'SASE y SSE: términos de analista y de fabricante',
  },
  op2m5q1: {
    heading: 'VRF, RD y Route Target',
  },
  op2m5q2: {
    heading: 'VRF, RD y Route Target',
  },
  op2m5q3: {
    heading: 'Los tres papeles: CE, PE y P',
  },
  op2m5q4: {
    heading: 'Base legal: el artículo 13 del Esquema Nacional de Interoperabilidad',
  },
  op2m5q5: {
    heading: 'Base legal: el artículo 13 del Esquema Nacional de Interoperabilidad',
  },
  op2m5q6: {
    heading: 'Cuando se quiere capa 2 entre sitios: VPLS y EVPN',
  },
  op2m5q7: {
    heading: 'Cuando se quiere capa 2 entre sitios: VPLS y EVPN',
  },
  op2m5q8: {
    heading: 'Los tres papeles: CE, PE y P',
  },
  op3m1q1: {
    heading: 'Un árbol de nombres repartido en zonas',
  },
  op3m1q2: {
    heading: 'Quién pregunta y quién responde: resolución recursiva e iterativa',
  },
  op3m1q3: {
    heading: 'Caché y TTL, también para decir «no existe»',
  },
  op3m1q4: {
    heading: 'Primario, secundarios y transferencias de zona',
  },
  op3m1q5: {
    heading: 'Transporte: UDP y TCP en el puerto 53, y EDNS',
  },
  op3m1q6: {
    heading: 'Tipos de registro: qué guarda cada uno',
  },
  op3m1q7: {
    heading: 'Tipos de registro: qué guarda cada uno',
  },
  op3m1q8: {
    heading: 'Transporte: UDP y TCP en el puerto 53, y EDNS',
  },
  op3m2q1: {
    heading: 'DNSSEC: qué firma y qué no',
  },
  op3m2q2: {
    heading: 'DNS cifrado: DoT y DoH',
  },
  op3m2q3: {
    heading: 'DNS interno y DNS externo',
  },
  op3m2q4: {
    heading: 'El DNS de Active Directory y los registros SRV',
  },
  op3m2q5: {
    heading: 'Actualización dinámica (DDNS) y TSIG',
  },
  op3m2q6: {
    heading: 'Actualización dinámica (DDNS) y TSIG',
  },
  op3m2q7: {
    heading: 'DNSSEC: qué firma y qué no',
  },
  op3m2q8: {
    why: [
      'La transferencia de zona se pide al servidor autoritativo, y es él quien decide a quién se la entrega. DC1 no tiene la zona arcedo.example, que está en el proveedor, y aceptar recursión no da permiso para transferir nada.',
      'Un resolutor que atiende a cualquier cliente es un resolutor abierto. El atacante le envía consultas pequeñas con la dirección de origen falsificada, la de su víctima, y las respuestas, mucho mayores, caen sobre ella. Por eso DC1 solo debe atender a la red del Consorcio.',
      'Es cierto que el DNS clásico entre un puesto y DC1 va sin cifrar, y eso se resolvería con DNS cifrado. Pero ocurre igual con la recursión limitada a la red interna: no es lo que cambia al abrirla a Internet.',
      'La validez de una firma DNSSEC la fija quien firma la zona, y arcedo.example no está en DC1. Atender consultas recursivas de fuera no altera esas fechas.',
    ],
    heading: 'Ataques habituales: qué son',
  },
  op3m3q1: {
    heading: 'La concesión y su renovación: T1 y T2',
  },
  op3m3q2: {
    heading: 'DORA: cuatro mensajes para conseguir una dirección',
  },
  op3m3q3: {
    heading: 'El agente relay: giaddr, hops y la opción 82',
  },
  op3m3q4: {
    heading: 'El agente relay: giaddr, hops y la opción 82',
  },
  op3m3q5: {
    heading: 'Opciones habituales y el «ámbito»',
  },
  op3m3q6: {
    heading: 'Dos servidores a la vez: la conmutación por error',
  },
  op3m3q7: {
    heading: 'IPv6: SLAAC, los flags M y O, y DHCPv6',
  },
  op3m3q8: {
    heading: 'DHCP snooping: que solo responda quien debe',
  },
  op3m4q1: {
    heading: 'NTPv4: cuatro marcas de tiempo, desfase y retardo',
  },
  op3m4q2: {
    heading: 'Estratos y el indicador LI',
  },
  op3m4q3: {
    heading: 'NTPv4: cuatro marcas de tiempo, desfase y retardo',
  },
  op3m4q4: {
    heading: 'Por qué importa la hora',
  },
  op3m4q5: {
    heading: 'NTS y PTP',
  },
  op3m4q6: {
    heading: 'La jerarquía de hora en una organización',
  },
  op3m4q7: {
    heading: 'Por qué importa la hora',
  },
  op3m5q1: {
    heading: 'Tres intermediarios: proxy, gateway y túnel',
  },
  op3m5q2: {
    heading: 'Tres intermediarios: proxy, gateway y túnel',
  },
  op3m5q3: {
    heading: 'Lo que deja el proxy en los mensajes: Via, Forwarded y los códigos de error',
  },
  op3m5q4: {
    heading: 'Tres intermediarios: proxy, gateway y túnel',
  },
  op3m5q5: {
    heading: 'Cómo sabe el navegador qué proxy usar: PAC y WPAD',
  },
  op3m5q6: {
    heading: 'Cómo sabe el navegador qué proxy usar: PAC y WPAD',
  },
  op3m5q7: {
    heading: 'Control de acceso a la red: 802.1X y RADIUS',
  },
  op3m5q8: {
    heading: 'Control de acceso a la red: 802.1X y RADIUS',
  },
  op3m6q1: {
    heading: 'Operaciones y notificaciones',
  },
  op3m6q2: {
    why: [
      'SetRequest es una de las operaciones de SNMPv2c. Con la comunidad de escritura, quien la conozca puede cambiar la configuración del conmutador, así que «private» sí tiene efecto.',
      'En SNMPv1 y SNMPv2c la comunidad hace de contraseña compartida y viaja en claro en cada mensaje. Basta capturar una petición para leer los equipos y, con la de escritura, enviar SetRequest.',
      'DES tienta porque aparece en SNMP, pero en el USM original de SNMPv3 (RFC 3414), donde cifra los mensajes. Las comunidades de SNMPv2c no se cifran con ningún algoritmo, ni débil ni fuerte.',
      'En UDP 162 escucha el receptor de traps e informs; las peticiones, también las de SNMPv2c, van al UDP 161 del agente. El hallazgo trata de quién puede consultar y escribir, no de las notificaciones.',
    ],
    heading: 'Seguridad: de las comunidades a SNMPv3',
  },
  op3m6q3: {
    heading: 'Seguridad: de las comunidades a SNMPv3',
  },
  op3m6q4: {
    heading: 'Operaciones y notificaciones',
  },
  op3m6q5: {
    heading: 'Syslog: el formato de la RFC 5424',
  },
  op3m6q6: {
    heading: 'Syslog: el formato de la RFC 5424',
  },
  op3m6q7: {
    heading: 'Flujos: NetFlow e IPFIX',
  },
  op3m6q8: {
    heading: 'Flujos: NetFlow e IPFIX',
  },
};
