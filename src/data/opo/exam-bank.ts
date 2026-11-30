import type { Question } from '../../lib/types';

// ---------------------------------------------------------------------------
// Banco reservado del simulacro de «Redes y ENS»: preguntas que no salen en
// ningún quiz de lección, para que quien ha hecho todas las lecciones siga
// encontrando preguntas nuevas. `sampleExam` llena cada dominio primero desde
// aquí. Ids `opx<bloque>q<n>`.
//
// Bloque 6 (DNIe, FNMT-RCM y Cl@ve, ampliación de op6m7, 2026-11-30): fuentes en
// docs/superpowers/sources/2026-11-30-op6m7-dnie-fuentes.md.
// ---------------------------------------------------------------------------
export const OP_EXAM_BANK: Question[] = [
  {
    id: 'opx6q1',
    domain: 'ENS y normativa',
    prompt:
      'Según el Real Decreto 255/2025, ¿cuál es el plazo de validez de los certificados electrónicos que lleva el chip del DNI?',
    choices: ['Treinta meses', 'Dos años', 'Cinco años', 'Diez años'],
    answer: 1,
    explain:
      'El artículo 11.3 del RD 255/2025 fija «dos años». Los treinta meses eran la redacción original del RD 1553/2005, hoy derogado, y cinco años es el tope de cualquier certificado cualificado en la Ley 6/2020 (art. 4), no la cifra del DNI.',
  },
  {
    id: 'opx6q2',
    domain: 'ENS y normativa',
    prompt:
      'Una funcionaria de 35 años renueva su DNI. Según el artículo 7.1 del Real Decreto 255/2025, ¿qué validez tiene el documento?',
    choices: ['Cinco años', 'Diez años', 'Dos años', 'Permanente'],
    answer: 1,
    explain:
      'De 30 a 70 años no cumplidos, el documento vale diez años. Cinco años es la banda de 5 a 30, dos años la de menores de cinco, y «permanente» era la regla derogada para mayores de setenta: hoy es «más de diez años», con una fecha en el documento.',
  },
  {
    id: 'opx6q3',
    domain: 'ENS y normativa',
    prompt:
      'Un ciudadano llega al registro del Consorcio con el DNI digital en el móvil. Según el artículo 13 del Real Decreto 255/2025, ¿para qué le sirve?',
    choices: [
      'Para identificarse, con la misma eficacia que el documento físico',
      'Para identificarse y firmar, porque lleva los mismos certificados',
      'Para nada ante una administración, que solo admite la tarjeta física',
      'Para firmar documentos, pero no para identificarse en persona',
    ],
    answer: 0,
    explain:
      'El artículo 13 le da la misma eficacia jurídica que al DNI físico a efectos de identificación, y el sector público y el privado tenían doce meses para preparar su buen funcionamiento (DT 3.ª). La firma sigue saliendo de los certificados del chip (art. 11.2.a), no de la versión digital.',
  },
  {
    id: 'opx6q4',
    domain: 'ENS y normativa',
    prompt:
      'Una técnica del Consorcio ha olvidado el PIN de su DNI. Según el portal oficial del DNIe, ¿cómo puede cambiarlo?',
    choices: [
      'Por Internet, en la web de la Policía, entrando con su certificado de autenticación',
      'En la sede de la FNMT-RCM, tras una vídeo-identificación y un código por SMS',
      'Desde la app Cl@ve, que regenera el PIN si tiene activada Cl@ve Permanente',
      'En un Punto de Actualización de una oficina de expedición, verificando su huella',
    ],
    answer: 3,
    explain:
      'El portal dice que el PIN no se puede cambiar por Internet: se cambia en los Puntos de Actualización del DNI, sin cita, y si se ha olvidado o bloqueado la máquina comprueba la huella contra la guardada en el chip. Ni la FNMT ni Cl@ve gestionan el PIN del DNI.',
  },
  {
    id: 'opx6q5',
    domain: 'ENS y normativa',
    prompt:
      '¿Quién expide el DNI y qué papel tiene en la firma electrónica, según el Real Decreto 255/2025 y la Ley 6/2020?',
    choices: [
      'La FNMT-RCM, como prestador cualificado de los certificados del chip',
      'El Ministerio del Interior, por la Dirección General de la Policía, como prestador cualificado',
      'La Secretaría General de Administración Digital, como parte del sistema Cl@ve',
      'La Dirección General de la Policía, pero sus certificados no llegan a ser cualificados',
    ],
    answer: 1,
    explain:
      'El RD 255/2025 atribuye la expedición al Ministerio del Interior a través de la Dirección General de la Policía (arts. 2.1 y 5), y la disposición adicional 3.ª de la Ley 6/2020 dice que quien lo expide cumple las obligaciones de un prestador de certificados cualificados. Los certificados del chip son cualificados (art. 11.2.a). La FNMT no expide el DNI.',
  },
  {
    id: 'opx6q6',
    domain: 'ENS y normativa',
    prompt:
      '¿Qué norma habilita a la FNMT-RCM para prestar servicios que garanticen la seguridad de las comunicaciones electrónicas de la administración?',
    choices: [
      'El artículo 4 de la Ley 6/2020',
      'El artículo 81 de la Ley 66/1997',
      'El artículo 11 del Real Decreto 255/2025',
      'El artículo 42 de la Ley 40/2015',
    ],
    answer: 1,
    explain:
      'El artículo 81 de la Ley 66/1997 faculta a la FNMT-RCM para esos servicios ante la Administración General del Estado y sus organismos y, previo convenio o acuerdo, ante comunidades autónomas, entidades locales y entidades de Derecho público vinculadas o dependientes de ellas. Su condición de prestador cualificado viene de la lista de confianza, no de ese artículo. El art. 4 de la Ley 6/2020 trata de la vigencia de los certificados y el art. 11 del RD 255/2025, del DNI.',
  },
  {
    id: 'opx6q7',
    domain: 'ENS y normativa',
    prompt:
      'Según la sede de la FNMT-RCM, ¿cuándo puede renovarse en línea un certificado de ciudadano que sigue en vigor?',
    choices: [
      'Durante los últimos 180 días de su vigencia',
      'En cualquier momento y tantas veces como quiera',
      'Durante los 60 días previos a su caducidad',
      'Durante los últimos 90 días de su vigencia',
    ],
    answer: 2,
    explain:
      'La sede permite renovarlo durante los 60 días previos a la caducidad, y si ya se renovó una vez la siguiente expedición exige acreditar de nuevo la identidad. Los 180 días son los de la renovación del DNI (art. 8.2 del RD 255/2025) y los 90, la regla de sus duplicados (art. 9.1).',
  },
  {
    id: 'opx6q8',
    domain: 'ENS y normativa',
    prompt:
      'Un vecino está registrado en Cl@ve con nivel básico. Según el portal oficial de Cl@ve, ¿qué no puede hacer todavía?',
    choices: [
      'Confirmar el acceso desde la app Cl@ve',
      'Firmar con Cl@ve Firma en la nube',
      'Recibir un PIN de un solo uso por SMS',
      'Entrar con su DNIe en vez de con Cl@ve',
    ],
    answer: 1,
    explain:
      'El portal dice que el registro básico no permite Cl@ve Firma, que exige el nivel avanzado y tener activada Cl@ve Permanente. El nivel básico sí permite usar la app Cl@ve en los servicios que lo admiten; el DNIe no depende del registro en Cl@ve, y la plataforma lo admite como método de identificación.',
  },
  {
    id: 'opx6q9',
    domain: 'ENS y normativa',
    prompt:
      'Al leer el DNIe sin contacto con el móvil (NFC), la aplicación pide el CAN impreso en la tarjeta. ¿Para qué sirve?',
    choices: [
      'Para proteger la clave privada del certificado de firma',
      'Para abrir el canal cifrado entre la tarjeta y el móvil',
      'Para renovar los certificados sin ir a la oficina de expedición',
      'Para desbloquear el PIN cuando se ha bloqueado por fallos',
    ],
    answer: 1,
    explain:
      'El CAN (número de acceso a la tarjeta) establece el canal cifrado de la lectura sin contacto. Las claves privadas las protege el PIN, los certificados se renuevan en persona y un PIN bloqueado se cambia en un Punto de Actualización verificando la huella.',
  },
];
