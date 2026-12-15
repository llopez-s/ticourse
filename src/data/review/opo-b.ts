import type { ReviewOverlay } from './types';

export const OPO_B_REVIEW: ReviewOverlay = {
  op4m1q1: {
    heading: "Disponibilidad y «nueves»",
  },
  op4m1q2: {
    heading: "MTBF y MTTR",
  },
  op4m1q3: {
    heading: "En serie y en paralelo",
  },
  op4m1q4: {
    heading: "En serie y en paralelo",
  },
  op4m1q5: {
    heading: "Quórum, testigo y cerebro dividido",
  },
  op4m1q6: {
    heading: "El caso del Consorcio",
  },
  op4m1q7: {
    heading: "Cómo se monta la redundancia",
  },
  op4m1q8: {
    heading: "El caso del Consorcio",
  },
  op4m2q1: {
    heading: "Algoritmos: cómo se elige el miembro",
  },
  op4m2q2: {
    heading: "Algoritmos: cómo se elige el miembro",
  },
  op4m2q3: {
    heading: "Modos de reenvío: qué se reescribe y por dónde vuelve la respuesta",
  },
  op4m2q4: {
    heading: "Modos de reenvío: qué se reescribe y por dónde vuelve la respuesta",
  },
  op4m2q5: {
    heading: "Lo que la capa 4 ve, y lo que no",
  },
  op4m2q6: {
    heading: "IP virtual, grupo y miembros",
  },
  op4m2q7: {
    heading: "Algoritmos: cómo se elige el miembro",
  },
  op4m2q8: {
    heading: "Algoritmos: cómo se elige el miembro",
  },
  op4m3q1: {
    heading: "Un proxy inverso que entiende HTTP",
  },
  op4m3q2: {
    heading: "Quién era el cliente: Forwarded y X-Forwarded-For",
  },
  op4m3q3: {
    heading: "Quién era el cliente: Forwarded y X-Forwarded-For",
  },
  op4m3q4: {
    heading: "El protocolo PROXY: la dirección del cliente cuando no hay HTTP",
  },
  op4m3q5: {
    heading: "Persistencia de sesión: por qué hace falta y cómo se consigue",
  },
  op4m3q6: {
    heading: "Persistencia de sesión: por qué hace falta y cómo se consigue",
  },
  op4m3q7: {
    heading: "Cuando cae un miembro: lo que la persistencia no puede salvar",
  },
  op4m3q8: {
    heading: "Cuando cae un miembro: lo que la persistencia no puede salvar",
  },
  op4m4q1: {
    heading: "Niveles: L3, L4 y L7",
  },
  op4m4q2: {
    heading: "Intervalo, umbrales y la cuenta del tiempo",
  },
  op4m4q3: {
    heading: "Intervalo, umbrales y la cuenta del tiempo",
  },
  op4m4q4: {
    heading: "Cuando caen todos",
  },
  op4m4q5: {
    heading: "Comprobaciones que mienten",
  },
  op4m4q6: {
    heading: "Drenaje de conexiones y estados administrativos",
  },
  op4m4q7: {
    heading: "Drenaje de conexiones y estados administrativos",
  },
  op4m4q8: {
    heading: "BFD: otra cosa que también vigila",
  },
  op4m5q1: {
    heading: "Tres formas de tratar el TLS en el balanceador",
  },
  op4m5q3: {
    heading: "SNI y ALPN: varios nombres y protocolos detrás de una dirección",
  },
  op4m5q4: {
    heading: "SNI y ALPN: varios nombres y protocolos detrás de una dirección",
  },
  op4m5q5: {
    heading: "TLS mutuo: cuando el servidor también pide certificado",
  },
  op4m5q6: {
    heading: "Tres formas de tratar el TLS en el balanceador",
  },
  op4m5q7: {
    heading: "Otra red: repartir entre sitios",
  },
  op4m5q8: {
    heading: "Otra red: repartir entre sitios",
  },
  op5m1q1: {
    heading: "El modelo de datos: entradas, DIT, RDN y DN",
  },
  op5m1q2: {
    heading: "El modelo de datos: entradas, DIT, RDN y DN",
  },
  op5m1q3: {
    heading: "Bind: anónimo, no autenticado, nombre y contraseña, SASL",
  },
  op5m1q4: {
    heading: "La búsqueda: base, ámbito, filtro y atributos",
  },
  op5m1q5: {
    heading: "Bind: anónimo, no autenticado, nombre y contraseña, SASL",
  },
  op5m1q6: {
    heading: "Cómo se integra una aplicación con el directorio",
  },
  op5m1q7: {
    heading: "Cómo se integra una aplicación con el directorio",
  },
  op5m1q8: {
    why: [
      "Una búsqueda de subárbol desde la raíz del dominio devuelve las entradas del directorio, pero el DSE raíz no pertenece a ningún contexto de nombres y no aparece en ella. Serviría para listar las entradas del dominio, no para describir al servidor.",
      "La base vacía es correcta, pero el DSE raíz no sale en una búsqueda de subárbol. El filtro por subschema corresponde a la lectura del esquema, que se hace sobre la subentrada de subesquema con su propio DN como base.",
      "El DSE raíz tiene como DN la cadena vacía y se lee solo con ámbito baseObject y filtro (objectClass=*). Entre sus atributos están namingContexts, con los subárboles que sirve el servidor, y supportedSASLMechanisms.",
      "El DSE raíz se consulta con una búsqueda, que devuelve sus atributos. supportedLDAPVersion es uno de ellos, pero indica las versiones del protocolo; los subárboles y los mecanismos SASL están en namingContexts y supportedSASLMechanisms.",
    ],
    heading: "El modelo de datos: entradas, DIT, RDN y DN",
  },
  op5m2q1: {
    heading: "Los cinco roles FSMO",
  },
  op5m2q2: {
    heading: "Los cinco roles FSMO",
  },
  op5m2q3: {
    heading: "Directiva de grupo: qué se aplica y en qué orden",
  },
  op5m2q4: {
    heading: "Directiva de grupo: qué se aplica y en qué orden",
  },
  op5m2q5: {
    heading: "Contraseñas y bloqueo: valor por defecto frente a decisión del Consorcio",
  },
  op5m2q6: {
    heading: "Grupos: tipo y ámbito",
  },
  op5m2q7: {
    heading: "Catálogo global y puertos de un controlador",
  },
  op5m2q8: {
    heading: "Confianzas y niveles funcionales",
  },
  op5m3q1: {
    heading: "Tres intercambios y un tercero de confianza",
  },
  op5m3q2: {
    why: [
      "El puerto y el transporte son asunto de la conexión con el KDC y no tienen nada que ver con este campo. La preautenticación existe para que el KDC no entregue material atacable a quien no ha probado conocer la clave.",
      "Tienta porque interviene el cifrado, pero la contraseña nunca viaja, ni siquiera cifrada. Con PA-ENC-TIMESTAMP el cliente cifra una marca de tiempo con su propia clave, derivada de la contraseña, y así prueba que la conoce.",
      "El autenticador pertenece a otro intercambio y sigue haciendo falta en el KRB_AP_REQ ante el servidor. La preautenticación actúa antes, en la petición inicial al servicio de autenticación, y no lo reemplaza.",
      "El KRB_AS_REQ va en claro. Si el KDC contestara a cualquiera, un atacante pediría respuestas en nombre de una cuenta y probaría contraseñas sin conexión contra la clave derivada. La preautenticación obliga a demostrar antes que se conoce esa clave.",
    ],
    heading: "Preautenticación y errores que conviene saber leer",
  },
  op5m3q3: {
    heading: "Cuánto vale un ticket: la RFC y la directiva de Windows",
  },
  op5m3q4: {
    heading: "Cifrados: lo que la RFC 4120 aún dice y lo que ya no vale",
  },
  op5m3q5: {
    heading: "NTLM: en desuso, y con calendario",
  },
  op5m3q6: {
    heading: "LDAP: firma, TLS y enlace de canal",
  },
  op5m3q7: {
    heading: "Delegación: cuando un servicio actúa en nombre de Ana",
  },
  op5m3q8: {
    heading: "Defensas del dominio",
  },
  op5m4q1: {
    heading: "Microsoft Entra ID: un directorio en la nube que no es Active Directory",
  },
  op5m4q2: {
    heading: 'Dónde se comprueba la contraseña (PHS, PTA, federación) y el inicio de sesión único',
  },
  op5m4q3: {
    heading: 'Dónde se comprueba la contraseña (PHS, PTA, federación) y el inicio de sesión único',
  },
  op5m4q4: {
    heading: "SAML 2.0: una aserción firmada que viaja por el navegador",
  },
  op5m4q5: {
    heading: "SAML 2.0: una aserción firmada que viaja por el navegador",
  },
  op5m4q6: {
    heading: "El código de autorización con PKCE, paso a paso",
  },
  op5m4q7: {
    heading: "El código de autorización con PKCE, paso a paso",
  },
  op5m4q8: {
    heading: "OpenID Connect: la identidad encima de OAuth",
  },
  op5m5q1: {
    heading: "Contraseñas: lo que pide la SP 800-63B-4",
  },
  op5m5q2: {
    heading: "NIST SP 800-63-4: tres ejes con tres niveles cada uno",
  },
  op5m5q3: {
    heading: "WebAuthn y las claves de acceso",
  },
  op5m5q4: {
    heading: "Contraseñas de un solo uso: HOTP y TOTP",
  },
  op5m5q5: {
    heading: "WebAuthn y las claves de acceso",
  },
  op5m5q6: {
    heading: "Modelos de control de acceso según NIST",
  },
  op5m5q7: {
    heading: "Modelos de control de acceso según NIST",
  },
  op5m5q8: {
    heading: "Acceso condicional de Microsoft Entra ID",
  },
  op6m1q1: {
    heading: "Los principios básicos: siete principios en seis artículos",
  },
  op6m1q2: {
    heading: "Los cuatro responsables y su separación",
  },
  op6m1q3: {
    heading: "Objeto y ámbito: de la Ley 40/2015 al sector privado",
  },
  op6m1q4: {
    heading: "Objeto y ámbito: de la Ley 40/2015 al sector privado",
  },
  op6m1q5: {
    heading: "Los cuatro responsables y su separación",
  },
  op6m1q6: {
    heading: "Política de seguridad y requisitos mínimos",
  },
  op6m1q7: {
    heading: "Los cuatro responsables y su separación",
  },
  op6m1q8: {
    heading: "Cómo está construido el real decreto",
  },
  op6m2q1: {
    heading: "Quién valora, quién determina y cuándo se revisa",
  },
  op6m2q2: {
    heading: "Las cinco dimensiones",
  },
  op6m2q3: {
    heading: "De los niveles a la categoría: la regla del anexo I",
  },
  op6m2q4: {
    heading: "Declaración de Aplicabilidad y perfiles de cumplimiento específicos",
  },
  op6m2q5: {
    heading: "Quién valora, quién determina y cuándo se revisa",
  },
  op6m2q6: {
    heading: "De los niveles a la categoría: la regla del anexo I",
  },
  op6m2q7: {
    heading: "Ejemplo resuelto: el sistema de gestión de nóminas",
  },
  op6m2q8: {
    heading: "Declaración de Aplicabilidad y perfiles de cumplimiento específicos",
  },
  op6m3q1: {
    heading: "Tres bloques y sus grupos",
  },
  op6m3q2: {
    heading: "Compensatorias, adicionales y complementarias",
  },
  op6m3q3: {
    heading: "Niveles mínimos de madurez",
  },
  op6m3q4: {
    heading: "Los códigos que más se citan",
  },
  op6m3q5: {
    heading: "Los códigos que más se citan",
  },
  op6m3q6: {
    heading: "Compensatorias, adicionales y complementarias",
  },
  op6m3q7: {
    heading: "Cómo se seleccionan: por categoría o por dimensión",
  },
  op6m3q8: {
    heading: "Los códigos que más se citan",
  },
  op6m4q1: {
    heading: "Declarar o certificar: el artículo 38",
  },
  op6m4q2: {
    heading: "Auditoría ordinaria y extraordinaria: el artículo 31 y el anexo III",
  },
  op6m4q3: {
    heading: "Auditoría ordinaria y extraordinaria: el artículo 31 y el anexo III",
  },
  op6m4q4: {
    heading: "Auditoría ordinaria y extraordinaria: el artículo 31 y el anexo III",
  },
  op6m4q5: {
    heading: "El informe del estado de la seguridad: el artículo 32",
  },
  op6m4q6: {
    heading: "Incidentes: el artículo 33 y la ITS de Notificación",
  },
  op6m4q7: {
    heading: "Incidentes: el artículo 33 y la ITS de Notificación",
  },
  op6m4q8: {
    why: [
      "El RDL 12/2018 traspuso la primera directiva NIS, la 2016/1148, que NIS2 derogó. Sigue aplicándose porque nadie lo ha derogado, pero no es la transposición de la directiva de 2022.",
      "A la fecha de la consulta, el BOE no tiene ninguna ley que trasponga NIS2 y EUR-Lex no registra medidas nacionales españolas. El RDL 12/2018 y el RD 43/2021 siguen sin derogar.",
      "La directiva está en vigor (se publicó en el DO de 27-12-2022) y su artículo 41 daba a los Estados hasta el 17 de octubre de 2024. Sin transposición española, en España sigue aplicándose el régimen de 2018 y su reglamento de 2021.",
      "El asunto C-1080/26 existe, pero va en sentido contrario: es el recurso por incumplimiento que la Comisión interpuso el 1 de octubre de 2026 contra España por no trasponerla. La vigencia de la directiva no está en cuestión.",
    ],
    heading: "El encaje con NIS: RDL 12/2018, RD 43/2021 y Directiva NIS2",
  },
  op6m5q1: {
    heading: "Seguridad, brechas y evaluación de impacto",
  },
  op6m5q2: {
    heading: "Régimen sancionador: a las administraciones no se las multa",
  },
  op6m5q3: {
    heading: "Principios y bases jurídicas: en qué se apoya una administración",
  },
  op6m5q4: {
    heading: "Derechos de los interesados (arts. 12 a 22)",
  },
  op6m5q5: {
    heading: "El delegado de protección de datos",
  },
  op6m5q6: {
    heading: "Seguridad, brechas y evaluación de impacto",
  },
  op6m5q7: {
    heading: "Categorías especiales y menores",
  },
  op6m5q8: {
    heading: "ENS y protección de datos; autoridades de control",
  },
  op6m6q1: {
    heading: "Los requisitos mínimos que son de gobierno",
  },
  op6m6q2: {
    heading: "De la política al procedimiento: el marco organizativo del anexo II",
  },
  op6m6q3: {
    heading: "Medir para mejorar: métricas e informe del estado de la seguridad",
  },
  op6m6q4: {
    heading: "De la política al procedimiento: el marco organizativo del anexo II",
  },
  op6m6q5: {
    heading: "Medir para mejorar: métricas e informe del estado de la seguridad",
  },
  op6m6q6: {
    heading: "El sistema de gestión: el ENS y las normas ISO/IEC 27001 y 27002",
  },
  op6m6q7: {
    heading: "La política de seguridad: qué es y quién la aprueba",
  },
  op6m6q8: {
    heading: "Medir para mejorar: métricas e informe del estado de la seguridad",
  },
  op6m7q1: {
    heading: "Ley 6/2020: los servicios de confianza en España",
  },
  op6m7q2: {
    heading: "El Reglamento eIDAS tras la reforma de 2024",
  },
  op6m7q3: {
    heading: "Prestadores cualificados, supervisión y listas de confianza",
  },
  op6m7q4: {
    heading: "La administración: sede, sello de órgano y CSV (Ley 40/2015 y RD 203/2021)",
  },
  op6m7q5: {
    heading: "La administración: sede, sello de órgano y CSV (Ley 40/2015 y RD 203/2021)",
  },
  op6m7q6: {
    heading: "Los interesados: identificarse no es firmar (Ley 39/2015)",
  },
  op6m7q7: {
    heading: "El Reglamento eIDAS tras la reforma de 2024",
  },
  op6m7q8: {
    heading: "Los interesados: identificarse no es firmar (Ley 39/2015)",
  },
};
