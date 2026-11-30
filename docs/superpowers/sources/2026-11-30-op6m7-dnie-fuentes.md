# Dossier de fuentes · ampliación de `op6m7`: DNIe, FNMT-RCM y Cl@ve

> Consultado el **2026-11-30**. Mapa de estudio, no copia de la ley: paráfrasis breves; solo se citan
> literalmente cifras, plazos, términos definidos y nombres. Complementa el dossier
> `2026-11-26-op6-fuentes.md` (§7 eIDAS, §9 Ley 6/2020, §10 Leyes 39 y 40/2015, §11 RD 203/2021, §12 Cl@ve),
> que no se repite aquí salvo lo que cambia o se precisa. Lo que lleva `⚠ sin fuente` no se pregunta como
> norma.
>
> **Cómo se leyó cada texto.**
> - **BOE**: API de datos abiertos de legislación consolidada
>   (`https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/<ID>`), XML con todas las versiones de
>   cada precepto; se tomó la última versión de cada bloque y, cuando importaba la historia, también las
>   anteriores. Página humana equivalente: `https://www.boe.es/buscar/act.php?id=<ID>`.
> - **Derecho de la UE**: texto español descargado del repositorio Cellar
>   (`http://publications.europa.eu/resource/celex/<CELEX>`). La sentencia del TJUE C-61/22 se leyó en su
>   **comunicado de prensa oficial** n.º 50/24 (PDF de curia.europa.eu, texto extraído con `pdftotext`), no
>   en la sentencia completa.
> - **Lista de confianza española (TSL)**: XML oficial `https://tsl.digital.gob.es/TSL.xml`, cuya ubicación
>   se tomó de la lista de listas de la Comisión (`https://ec.europa.eu/tools/lotl/eu-lotl.xml`). El
>   navegador de la UE (`https://eidas.ec.europa.eu/efda/tl-browser/`) es una aplicación JavaScript que no
>   devuelve contenido a una lectura automática; no se usó.
> - **Portales oficiales** (dnielectronico.es, sede.fnmt.gob.es, clave.gob.es, administracionelectronica.gob.es):
>   primera lectura con WebFetch y, después, **descarga con `curl` del HTML de cada página citada** y búsqueda
>   de cada cadena que aquí va entre comillas (las citas de §6, §9 y §10 están comprobadas así en el HTML
>   original). Los PDF oficiales (Declaración de Prácticas y Políticas de Certificación de la DGP v3.4,
>   manuales de cambio de PIN, guía NFC de la FNMT, Políticas de Certificación de la FNMT) se descargaron y
>   se leyeron con `pdftotext`. Lo que solo consta en un portal se etiqueta **«portal oficial»**: no es
>   norma y puede cambiar sin BOE. Las Declaraciones de Prácticas de Certificación (DGP, FNMT) son
>   documentos oficiales del prestador, tampoco norma: se etiquetan **«DPC»**.
> - **No se pudo leer**: `https://www.midni.gob.es` (la página devuelve solo el título «DniMovil»; es una
>   aplicación JavaScript); la lista de avisos del CTT
>   `listas-ctt.administracionelectronica.gob.es` (error de certificado TLS); el TL browser de la UE (ver arriba).

## Índice

1. [Hallazgo principal: el RD 1553/2005 está derogado](#1-hallazgo-principal-el-rd-15532005-está-derogado)
2. [Real Decreto 255/2025 (DNI)](#2-real-decreto-2552025-documento-nacional-de-identidad)
3. [Real Decreto 1553/2005 (derogado): solo historia](#3-real-decreto-15532005-derogado-solo-historia)
4. [Reglamentos (UE) 2019/1157 y 2025/1208 (seguridad de los documentos de identidad)](#4-reglamentos-ue-20191157-y-20251208)
5. [Ley 6/2020, Ley 39/2015 y RD 203/2021: preceptos que nombran el DNI](#5-ley-62020-ley-392015-y-rd-2032021-preceptos-que-nombran-el-dni)
6. [Portal oficial del DNIe (dnielectronico.es)](#6-portal-oficial-del-dnie-dnielectronicoes)
7. [FNMT-RCM: base legal (Ley 66/1997, art. 81)](#7-fnmt-rcm-base-legal-ley-661997-art-81)
8. [Lista de confianza española (TSL)](#8-lista-de-confianza-española-tsl)
9. [FNMT-RCM: sede y Políticas de Certificación](#9-fnmt-rcm-sede-y-políticas-de-certificación)
10. [Cl@ve: portal oficial](#10-clve-portal-oficial)
11. [Trampas habituales](#11-trampas-habituales)
12. [Lista de `⚠ sin fuente`](#12-lista-de--sin-fuente)

---

## 1. Hallazgo principal: el RD 1553/2005 está derogado

El encargo partía del **Real Decreto 1553/2005**. La API del BOE lo da como **derogado el 2-4-2025**
(`estatus_derogacion = S`, `fecha_derogacion = 20250402`) por la **disposición derogatoria única del Real
Decreto 255/2025, de 1 de abril, por el que se regula el Documento Nacional de Identidad**. La norma vigente
sobre el DNI y sus certificados es, por tanto, el **RD 255/2025** (§2). El RD 1553/2005 solo sirve para
explicar de dónde vienen cifras antiguas que circulan en temarios (§3).

---

## 2. Real Decreto 255/2025 (Documento Nacional de Identidad)

| Campo | Valor |
|---|---|
| Identificador | BOE-A-2025-6601 · BOE núm. 80, 2-4-2025 · vigor **2-4-2025** (df 5.ª: «el mismo día de su publicación») · Ministerio del Interior |
| Versión consolidada | Texto original, sin modificaciones (estado de consolidación «Finalizado»; última actualización de la ficha 20-12-2025) |
| Vigencia | Vigente. Deroga el RD 1553/2005; modifica el RD 991/2024 (arts. 1.5 y 2.4) y el **RD 203/2021 (arts. 27.1 y 28.1)**; se dicta de conformidad con la Ley 6/2020, el Reglamento (UE) 2019/1157 y los arts. 8, 9 y 16 de la LO 4/2015 |
| Cómo se leyó | API de datos abiertos del BOE, XML, versión vigente de cada precepto |

| Artículo / apartado | Qué regula | Literal |
|---|---|---|
| 1 | Objeto: expedición, gestión y desarrollo del DNI en versiones **física y digital** | — |
| 2.1 | Documento personal e intransferible emitido por el **Ministerio del Interior, a través de la Dirección General de la Policía**; protección de documento público y oficial | — |
| 2.2 | Número personal: identificador numérico personal de carácter general | — |
| 2.3 | El DNI es una tarjeta inteligente que permite la identificación física (exhibición) y la identificación digital mediante un dispositivo móvil, presencial o remota | «tarjeta inteligente certificada» |
| 3.1 | Único documento con valor por sí solo para acreditar la identidad; **permite la identificación electrónica y la firma electrónica** de documentos | «el único documento con suficiente valor por sí solo» |
| 3.2 | Todas las personas físicas o jurídicas, públicas o privadas, reconocen su eficacia para acreditar identidad, firma e integridad de lo firmado con sus certificados | — |
| 4.2 | Obligatorio para mayores de catorce años residentes en España (y para quienes residiendo fuera se trasladen a España por cierto tiempo) | «mayores de catorce años»; «no inferior a seis meses» |
| 5 | Competencia exclusiva del Ministerio del Interior, ejercida por la **Dirección General de la Policía** | — |
| 6.2.a | Tramitación con **presencia física**, con cita previa (excepcionalmente sin ella) | — |
| 6.2.d.4.º | Fotografía | «32 por 26 milímetros» |
| 6.2.f | Medio de almacenamiento de alta seguridad con imagen facial y **dos impresiones dactilares** (índices; si no es posible, medio, anular o pulgar); exentos los menores de seis años | «a excepción de los menores de seis años» |
| 7.1 | **Validez del documento** según la edad en la expedición o renovación | a) «Dos años» si no ha cumplido cinco; b) «Cinco años» de 5 a 30 no cumplidos; c) «Diez años» de 30 a 70 no cumplidos; d) «Más de diez años cuando la persona titular haya cumplido los setenta años, consignando una fecha» |
| 7.2 | Validez excepcional de un año (imposibilidad temporal de tomar huellas; documentación incompleta del art. 6.2.e) | «validez de un año» |
| 8.1 | Pasado el plazo el DNI caduca y pierde sus efectos; obligación de renovarlo | — |
| 8.2 | Renovación anticipada y con presencia física | «dentro de los últimos 180 días de su vigencia» |
| 9.1 | Duplicados (extravío, sustracción, destrucción, deterioro); misma validez que el sustituido salvo si está al final de su vigencia | «últimos 90 días» |
| 11.1 | Material, formato y diseño por orden del Ministerio del Interior, conforme al Reglamento (UE) 2019/1157 | — |
| 11.2.a | El **chip** contiene, por separado, los **certificados electrónicos cualificados** que funcionan con un **dispositivo cualificado de creación de firma** (eIDAS modificado por el Reglamento 2024/1183 y Ley 6/2020), para identificación y firma; permiten firma **avanzada y cualificada**. Órgano de supervisión de la DGP en esto: **Ministerio para la Transformación Digital y de la Función Pública** | «dispositivo cualificado de creación de firma electrónica» |
| 11.2.b | El chip contiene también fotografía, datos personales y las dos impresiones dactilares | — |
| **11.3** | **Validez de los certificados del DNI** | «El plazo de validez de los certificados electrónicos contenidos en el Documento Nacional de Identidad será de **dos años**» |
| 11.4 | La DGP formula una **Declaración de Prácticas y Políticas de Certificación**, pública en la web de la Policía Nacional | — |
| 12 | Contenido del anverso y reverso; reverso con zona MRZ | «Tres líneas MRZ que contienen 30 caracteres OCR-B cada una» |
| 13 | **Versión digital del DNI** (dispositivo móvil): responsable el Ministerio del Interior a través de la DGP; se obtiene por actuación administrativa automatizada; solo si se tiene el **DNI físico vigente**; mismos plazos de validez que el físico (art. 7); misma eficacia jurídica **a efectos de identificación** ante autoridades, administraciones y sector privado | — |
| 14 | Datos personales: RGPD, LOPDGDD (o LO 7/2021) | — |
| DA 3.ª | Imposibilidad de expedir: certificaciones anuales | «certificaciones anuales» |
| DT 1.ª | Los DNI expedidos antes siguen siendo válidos según la norma de su expedición | — |
| DT 3.ª | Sector público y privado deben adaptarse a la versión digital | «en el plazo de doce meses» desde la entrada en vigor |
| DF 2.ª | Nueva redacción de **RD 203/2021, art. 27.1** (certificados cualificados de identificación de persona física: nombre, apellidos y DNI, NIE, **Número de Identificación Consular Central** o NIF; comprobación de identidad según el **art. 7 de la Ley 6/2020**) y **art. 28.1** (clave concertada: ajustada al ENS; mismos atributos y, si se define, pasaporte) | — |
| DF 1.ª | RD 991/2024: Exteriores habilitará una **Autoridad de Certificación Consular** para certificados cualificados de españoles residentes en el exterior sin DNI en vigor | — |

Notas de lectura:

- El RD 255/2025 **no usa** las expresiones «certificado de autenticación», «certificado de firma», «PIN»,
  «puntos de actualización» ni «DNIe 3.0/4.0». Dice solo «certificados electrónicos cualificados» para
  «identificación y firma» (art. 11.2.a). Los nombres concretos de los certificados y los PAD vienen del
  portal oficial (§6) o de la norma derogada (§3).
- La versión digital (art. 13) se describe a efectos de **identificación**; el artículo no le atribuye firma
  electrónica.

---

## 3. Real Decreto 1553/2005 (derogado): solo historia

| Campo | Valor |
|---|---|
| Identificador | BOE-A-2005-21163 · BOE 24-12-2005 · vigor 25-12-2005 |
| Estado | **Derogado** el 2-4-2025 por el RD 255/2025 («vigencia agotada»). Modificado antes por RD 1586/2009 (art. 5.1), **RD 869/2013** (arts. 1, 5, 6 y 9) y **RD 414/2015** (art. 12.1) |
| Cómo se leyó | API del BOE; se leyeron todas las versiones del art. 12 y la original del art. 1 |

| Artículo (versión) | Qué regulaba | Literal |
|---|---|---|
| 1.4 (redacción RD 869/2013) | Identificación electrónica y firma para mayores de edad con plena capacidad; para menores o sin plena capacidad, **solo identificación**, con el certificado de autenticación activado | «únicamente, la utilidad de la identificación electrónica» |
| 1.5 | Firma con el DNI: mismo valor que la manuscrita | — |
| 6.1.d (redacción RD 869/2013) | Validez para mayores de setenta años | «Permanente» (hoy, art. 7.1.d RD 255/2025: «Más de diez años … consignando una fecha») |
| 9.2 (redacción RD 869/2013) | Activación del certificado de **firma voluntaria**; uso mediante una clave que el titular introduce reservadamente (el RD no usa la palabra «PIN»; la DPC de la DGP la llama «clave personal de acceso (PIN)») | «clave personal y secreta» |
| 11.4 | El chip contenía «Certificados reconocidos de autenticación y de firma», el certificado de la autoridad emisora y las claves privadas | — |
| 12.1 (original, 2005) | Vigencia de los certificados | «treinta meses» |
| 12.1 (RD 414/2015, vigor 31-5-2015) | Vigencia de los certificados | «no podrá ser superior a cinco años» |
| 12.1 y 12.3 | Renovación de certificados con presencia física manteniendo la tarjeta; perder la validez del DNI hace perder la de los certificados; renovar el DNI o un duplicado implica certificados nuevos | — |

**Uso en el curso:** «30 meses» y «hasta cinco años» son cifras **históricas**; la cifra vigente es
**dos años** (RD 255/2025, art. 11.3).

---

## 4. Reglamentos (UE) 2019/1157 y 2025/1208

| Campo | Reglamento (UE) 2019/1157 | Reglamento (UE) 2025/1208 |
|---|---|---|
| Identificador | CELEX 32019R1157 · DO L 188 de 12-7-2019 · Parlamento y Consejo, 20-6-2019 | CELEX 32025R1208 · DO serie L de 20-6-2025 · **Reglamento del Consejo**, 12-6-2025 |
| Aplicación | «a partir del 2 de agosto de 2021» (art. 16) | Entra en vigor «a los veinte días de su publicación» (art. 16) |
| Estado | **Declarado inválido** por el TJUE (asunto **C-61/22**, *Landeshauptstadt Wiesbaden*, sentencia de **21-3-2024**) por base jurídica errónea (procedimiento ordinario en lugar del especial con unanimidad en el Consejo); el Tribunal **mantuvo sus efectos** «como muy tarde hasta el 31 de diciembre de 2026», hasta un nuevo reglamento sobre la base correcta (comunicado de prensa n.º 50/24). La obligación de las dos huellas se declaró **compatible** con la Carta | Adoptado por el Consejo; su texto reproduce los arts. 3, 4 y 5 del anterior. ⚠ No se leyó en él una cláusula que derogue o sustituya expresamente el 2019/1157 (ver §12) |
| Cómo se leyó | Cellar (ES) + comunicado del TJUE | Cellar (ES) |

| Artículo | Qué regula | Literal |
|---|---|---|
| 3.1 | Formato **ID-1**, zona de lectura mecánica, documento 9303 de la OACI | — |
| 3.4 | Código del Estado en negativo en rectángulo azul con doce estrellas | «doce estrellas amarillas» |
| 3.5 | Medio de almacenamiento de alta seguridad con imagen facial y **dos impresiones dactilares** | — |
| 3.6 | Datos accesibles **sin contacto** y de forma segura | «en formato sin contacto y seguro» |
| 3.7 | Exención de huellas | «menores de 12 años» podrán; «menores de seis años» estarán exentos |
| 4.1 | Validez del documento de identidad | «cinco años como mínimo y de diez años como máximo» |
| 4.2 | Excepciones: menos de cinco años para menores o casos excepcionales; más de diez para 70 años o más | — |
| 4.3 | Documento temporal si es imposible tomar huellas | «igual o inferior a 12 meses» (2025/1208: «doce meses») |
| 5 | Eliminación progresiva de documentos no conformes | «3 de agosto de 2031»; los que no cumplen la parte 2 del doc. 9303 o sin MRZ funcional, «3 de agosto de 2026» |

Relevancia: el RD 255/2025 (art. 11.1 y preámbulo) cita expresamente el Reglamento 2019/1157 como base del
diseño de la tarjeta. El portal del DNIe (§6) dice que el **DNI 4.0** «formato europeo» nace por ese
reglamento.

---

## 5. Ley 6/2020, Ley 39/2015 y RD 203/2021: preceptos que nombran el DNI

Ya resumidas en el dossier del 2026-11-26; aquí, solo lo que toca a este tema, releído hoy.

| Norma · precepto | Qué regula | Literal |
|---|---|---|
| Ley 6/2020 (BOE-A-2020-14046) art. 4.2 | Tope de vigencia de **todo** certificado cualificado | «no será superior a cinco años» |
| Ley 6/2020 art. 7.1 | Identificación del solicitante de un certificado cualificado: **personación**, acreditada con DNI, pasaporte u otros medios; se puede prescindir de ella si la firma de la solicitud está **legitimada notarialmente** | — |
| Ley 6/2020 art. 7.2 | Identificación a distancia (videoconferencia, vídeo-identificación) por **orden ministerial**, con seguridad equivalente a la presencia física certificada por un organismo de evaluación de la conformidad | — |
| Ley 6/2020 art. 7.6 | Relación preexistente con el prestador: no hace falta repetir si la identificación presencial es reciente | «menor de cinco años» |
| Ley 6/2020 **DA 3.ª** | Define el **«Documento Nacional de Identidad electrónico»**: acredita electrónicamente la identidad y permite firmar; reconocimiento general; los órganos del Ministerio del Interior que lo expiden cumplen las obligaciones de los **prestadores que expiden certificados cualificados**; el DNI se rige por su normativa específica | «Documento Nacional de Identidad electrónico» |
| Ley 39/2015 (BOE-A-2015-10565) art. 9.1 | Las administraciones verifican la identidad con el nombre y apellidos que constan en el **DNI** o documento equivalente | — |
| Ley 39/2015 art. 9.2.a–c | Sistemas de identificación: certificados cualificados de firma (a), de sello (b), y otros sistemas con registro previo (c, «clave concertada»: aquí encaja Cl@ve, aunque la ley no la nombra) | — |
| RD 203/2021 (BOE-A-2021-5032) art. 22.3 | **Certificados de empleado público** | «serán cualificados» |
| RD 203/2021 art. 23 | **Certificado de empleado público con número de identificación profesional** (información clasificada, seguridad pública, defensa…); también cualificado | «certificados electrónicos de empleado público con número de identificación profesional» |
| RD 203/2021 art. 27.1 (RD 255/2025) | Atributos mínimos de los certificados cualificados de identificación de persona física; comprobación de identidad según el art. 7 de la Ley 6/2020 | — |
| RD 203/2021 art. 28.1 (RD 255/2025) | Clave concertada: ajustada al ENS y con atributos mínimos | — |

Ni la Ley 39/2015 ni el RD 203/2021 consolidados contienen la cadena «Cl@ve» (búsqueda en el XML completo
de ambos, todas las versiones de todos los preceptos y el preámbulo: 0 apariciones).

---

## 6. Portal oficial del DNIe (dnielectronico.es)

Fuente: `https://www.dnielectronico.es/PortalDNIe/` (Ministerio del Interior · Dirección General de la
Policía). Páginas versionadas «v.20260505». **Todo lo de esta sección es «portal oficial», no norma.**

| Página | Qué dice | Literal |
|---|---|---|
| Certificados electrónicos › Qué son (`REF_430`) | La obtención del DNI 3.0 lleva asociados **dos certificados**: **de Autenticación** (garantiza electrónicamente la identidad del ciudadano en una transacción telemática) y **de Firma** (permite firmar trámites o documentos y sustituir la firma manuscrita); funcionan con un dispositivo seguro de creación de firma | «Certificado de Autenticación»; «Certificado de Firma» |
| Validez DNIe (`REF_1070`) | Distingue validez de la tarjeta (art. 7.1 RD 255/2025, mismas bandas) y validez de los certificados (art. 11.3 RD 255/2025) | «será de dos años» |
| Descripción DNI 3.0 (`REF_103`) | Desde diciembre de 2015 es el único que se expide; tarjeta de policarbonato con chip | «desde diciembre de 2015»; «85,60 mm de ancho X 53,98 mm de alto» |
| Certificados electrónicos › Renovación de certificados (`REF_1028`) | Renovación **voluntaria, gratuita** y a iniciativa del ciudadano; aviso por correo un mes antes de caducar; con **presencia física** en la Oficina de expedición, en los **Puntos de Actualización del DNIe (PAD)**, tras verificar identidad con la tarjeta y las huellas, de forma desatendida; el certificado de autenticación no se puede rechazar | «actualmente el plazo de validez de los certificados electrónicos contenidos en el DNI serán de 24 meses»; menciona un máximo de «60 meses» |
| FAQ › Certificados en el DNI (`REF_1004`) | Renovación presencial sin cita previa; **no hay renovación telemática**; perder la validez del DNI hace perder la de los certificados; validación del DNI por la **FNMT** (ámbito universal) y por el Ministerio de Hacienda y Administraciones Públicas (para administraciones), gratuita, 24×7 | «período de vigencia máximo de 60 meses» (texto que reproduce la redacción derogada del RD 1553/2005) |
| Cómo utilizar › Cambiar el PIN (`REF_330`) | El PIN se entrega en «sobre ciego»; **no se puede cambiar por Internet**; se cambia en los PAD de las Oficinas de expedición, sin cita | «NO ES POSIBLE cambiar el PIN a través de Internet» |
| Manuales PDF «Cambio de PIN conociendo el PIN actual» y «… sin conocer el PIN actual (o PIN bloqueado tras varios intentos fallidos)» | En el PAD: con el PIN actual, o, si se ha olvidado o está **bloqueado**, verificando la **huella dactilar** contra la almacenada en el chip; nuevo PIN de 12 a 16 caracteres, a ser posible alfanumérico | «un mínimo de 12 y un máximo 16 caracteres» |
| Guía PDF «Descripción técnica de aplicaciones Android sobre DNIe v3.0» (FNMT, enlazada como «Implementación NFC DNI 3.0») | El DNIe 3.0 tiene chip **dual interface** (contacto y NFC); la app pide el **CAN** (*Card Access Number*), que sirve para establecer el canal cifrado **PACE** entre el documento y el dispositivo | «Card Access Number»; «PACE» |
| Cómo utilizar › Qué hace falta (`REF_300`) | **Con contacto**: lector de tarjetas inteligentes ISO 7816 (1, 2 y 3), PC/SC, protocolos T=0 (y T=1), mínimo 9.600 bps; módulos criptográficos Minidriver/CardModule y **PKCS#11** (Windows) o PKCS#11 (Linux, Mac, Unix). **Sin contacto (NFC)**: dispositivo ISO 14443 tipo A o B, protocolo T=CL, distancia menor de 1 cm, app de repositorio oficial | «menor a 1 cm» |
| Descripción DNI 4.0 (`REF_110`) | Presentado el **2-6-2021** en Móstoles; «formato europeo» por el Reglamento 2019/1157 (bandera de la UE con las iniciales del país, título en otra lengua de la UE); chip de interfaz dual | «chip de interfaz dual» |
| App MiDNI (`REF_2150`) | App oficial de la Policía Nacional (iOS y Android); requiere **registro previo**: en línea con DNIe con certificados en vigor y lector, o presencial en los PAD o en las oficinas de expedición | «la única App oficial de Policía Nacional» |
| Inicio (avisos) | Aviso 02-04-2025: nueva app MiDNI; aviso 05-04-2026: el DNI digital se puede usar en el móvil para identificarse desde el **2-4-2026** (cita la DT 3.ª del RD 255/2025) y las entidades públicas y privadas tienen obligación de aceptarlo | — |

### 6.1 Declaración de Prácticas y Políticas de Certificación de la DGP (DPC)

| Campo | Valor |
|---|---|
| Documento | «Infraestructura de clave pública DNI electrónico y firma centralizada · Declaración de Prácticas y Políticas de Certificación», **versión 3.4, junio de 2026**, OID 2.16.724.1.2.2.2.1.3.4 |
| Dónde | `https://www.dnielectronico.es/PDFs/Politicas_de_certificacion_v3.4.pdf` (última de la lista de `REF_501`); la exige el art. 11.4 RD 255/2025 |
| Naturaleza | Documento oficial del prestador (DGP), **no norma** |

| Apartado | Qué dice | Literal |
|---|---|---|
| Nota informativa | Por la vulnerabilidad **ROCA** (DNIe 2.0 y 3.0 afectados), en soportes afectados nuevos certificados RSA de 1920 bits, 24 meses **no** renovables; en soportes nuevos, RSA 2048 bits y 24 meses renovables hasta la caducidad del documento; en soportes no afectados ya expedidos se mantenían hasta 60 meses | «24 meses no renovables»; «hasta 60 meses» |
| 1.4.1 | Uso conjunto: **Certificado de Autenticación** (autenticidad de origen; la clave privada no sale del DNI; hace falta el DNI y el PIN) y **Certificado de Firma** (no repudio de origen) | «clave personal de acceso (PIN)» |
| 3.2.5 y 4.1.1 | **Menores de edad o sin plena capacidad de obrar**: el DNI contiene **solo la identificación electrónica**, con el certificado de autenticación activado. La DPC lo presenta en 4.1.1 «como recoge el Real Decreto 255/2025», pero ese texto no está en el RD 255/2025 (§2); en 1.4.1 la propia DPC lo cita como lo que «establecía» el RD 1553/2005 | «únicamente la utilidad de la identificación electrónica» |
| 4.1.2 | Las claves se generan en la tarjeta, en presencia del titular, tras habilitar un PIN aleatorio entregado en sobre ciego; un par de claves para autenticación y otro para firma | «sobre ciego» |
| 4.7.1–4.7.3 | Certificados del DNI: vigencia no superior a 24 meses **sin superar la del soporte** (si el DNI caduca antes, manda su fecha); renovación sin cambio de tarjeta en los **PAD**, con autenticación por **huellas**; los certificados anteriores se borran de la tarjeta | «no superior a 24 meses» |
| 4.7.1–4.7.3 | **Firma centralizada** (la de Cl@ve Firma): máximo 24 meses sin superar el documento; renovación telemática automática por el sistema Cl@ve al firmar, si está caducado o le quedan menos de 2 meses, mientras no se superen los plazos legales desde el registro presencial | «hasta 2 meses antes» |

Lo que **no** se encontró en lo leído: número exacto de intentos antes del bloqueo del PIN, PUK, fecha
de comienzo de expedición del DNI 4.0.

---

## 7. FNMT-RCM: base legal (Ley 66/1997, art. 81)

| Campo | Valor |
|---|---|
| Identificador | BOE-A-1997-28053 · Ley 66/1997, de 30 de diciembre, de Medidas Fiscales, Administrativas y del Orden Social · vigor 1-1-1998 |
| Versión consolidada del art. 81 | Redacción vigente desde el **20-3-2004** (apartado Doce añadido por la DA 5.ª de la **Ley 59/2003**); antes, Leyes 55/1999, 14/2000, 44/2002 y 53/2002 |
| Vigencia | Ley y artículo vigentes |
| Cómo se leyó | API del BOE (todas las versiones del art. 81) |

| Apartado | Qué regula | Literal |
|---|---|---|
| Uno | Faculta a la FNMT para prestar los servicios técnicos y administrativos que garanticen la seguridad, validez y eficacia de comunicaciones y documentos por medios electrónicos, informáticos y telemáticos (EIT) entre órganos de la AGE y con personas físicas y jurídicas | «técnicas y medios electrónicos, informáticos y telemáticos (EIT)» |
| Dos | Puede prestarlos a comunidades autónomas y entidades locales **previo convenio** | — |
| Cinco | Procurará la máxima extensión de estos servicios; convenios con administraciones y con Correos | — |
| Siete | También para órganos jurisdiccionales y partes en actos de comunicación procesal | — |
| Ocho | Otros prestadores pueden prestar los mismos servicios en condiciones no discriminatorias | — |
| Nueve | Convenios con entidades que ejercen funciones públicas para participar en la **identificación y registro** de solicitantes de certificados | — |
| Diez | La acreditación de la identidad puede exigir comparecer ante una oficina pública | — |
| Once | En **libre competencia**, servicios de certificación de firma electrónica entre particulares | — |
| Doce | Exenta de la garantía del art. 20.2 de la Ley 59/2003 | — |

Nota: el artículo remite a normas hoy derogadas o desaparecidas (Ley 30/1992, Consejo Superior de
Informática, Ley 59/2003, RDL 14/1999). Usarlo solo como **habilitación** de la FNMT; su condición de
prestador **cualificado** viene de la lista de confianza (§8), no de este artículo.

---

## 8. Lista de confianza española (TSL)

| Campo | Valor |
|---|---|
| Fuente | `https://tsl.digital.gob.es/TSL.xml` (ubicación oficial según la LOTL de la Comisión) |
| Versión leída | Número de secuencia **190**, emitida **2026-11-04**, próxima actualización 2027-04-26 |
| Base legal | Lista de confianza del art. 22 eIDAS, mantenida por el Ministerio (Ley 6/2020, art. 16; dossier 2026-11-26 §9) |

Servicios con estado **«granted»** (cualificado vigente) en la lectura de hoy:

| Prestador | Servicio (nombre en la TSL) | Desde |
|---|---|---|
| **Dirección General de la Policía** | Qualified Certificates issued by subordinated CA under the root CA **DNIe 2** | 2016-06-30 |
| Dirección General de la Policía | Qualified Certificates issued by **AC DGP 004** | 2025-08-06 |
| Dirección General de la Policía | OCSP Responses issued by Autoridad de Certificación AC RAIZ DNIE 2 | 2021-04-21 |
| **FNMT-RCM** | Qualified certificates for individuals issued by **AC FNMT Usuarios** | 2016-06-30 |
| FNMT-RCM | AC Representación; AC Componentes Informáticos | 2023 |
| FNMT-RCM | AC Servidores Seguros Tipo 1 | 2019-07-15 |
| FNMT-RCM | **AC Sector Público** | 2024-08-22 |
| FNMT-RCM | AC Consulares | 2025-05-21 |
| FNMT-RCM | Nueva jerarquía **G2**: AC Usuarios G2, AC Representación G2, AC Entidades G2, AC Sector Público G2, AC TSA Clientes; sellos de tiempo TSU 2025 | 2025-07-17 |
| FNMT-RCM | Servidores Seguros G2 (Tipo 1 ECC, Tipo 2 RSA y ECC) | 2026-08-06 |

Servicios antiguos «withdrawn» de ambos (p. ej., la antigua AC de Administración Pública de la FNMT, retirada
2022-10-10; la AC del DNIe para Administración Pública de la DGP, retirada 2022-06-29). Conclusión con fuente:
**la DGP (DNIe) y la FNMT-RCM figuran hoy como prestadores cualificados en la lista española.**

---

## 9. FNMT-RCM: sede y Políticas de Certificación

### 9.1 Documentos leídos

| Documento | Versión | Estado | Cómo se leyó |
|---|---|---|---|
| Sede `https://www.sede.fnmt.gob.es/certificados` y subpáginas | — | Portal oficial | WebFetch |
| Políticas y Prácticas de Certificación Particulares de los **Certificados para Ciudadanos** (`dpc_personasfisicas.pdf`, enlace «vigente» de la sede) | Portada: aprobada el **10-11-2026**, historial hasta la **2.1 (10-11-2026, «Revisión general»)**; la 2.0 (11-11-2025) introdujo la nueva jerarquía y la validez RSA «hasta 31 de diciembre de 2028». Las cabeceras de página aún dicen «Versión 2.0»; ref. DPC/CPUS0201/SGPSC/2026 | Vigente | PDF + `pdftotext` |
| Políticas y Prácticas de Certificación Particulares de **Certificados para el Sector Público** (`dpc_sector_publico.pdf`) | **2.0 de 19-01-2026**; ref. DPC/DPCSP_0200/SGPSC/2026 | Vigente | PDF + `pdftotext` |
| Declaración General de Prácticas de Certificación (DGPC) | 7.1 de 18-12-2025 (última del histórico) | Solo se leyó el índice de la sede | — |

### 9.2 Tipos de certificado que ofrece la sede (portal oficial)

| Bloque de la sede | Certificados |
|---|---|
| **Persona física** («Cert. Electrónico Ciudadano») | Certificado de persona física, por cuatro vías: **acreditación presencial** en oficina, **con DNIe**, **vídeo-identificación**, **app móvil** |
| **Representante** («Cert. Electrónico Empresa») | Administrador único o solidario; persona jurídica; entidad sin personalidad jurídica |
| **Administración pública** («Cert. Electrónico Sector Público») | Empleado público; con seudónimo; seudónimo de la Administración de Justicia; **firma centralizada**; seudónimo de Justicia con firma centralizada. Requiere que la administración tenga **acuerdo con la FNMT-RCM** |
| Componentes | Enlace aparte a `www.cert.fnmt.es/componente` |
| Sello electrónico, sede (sitio web) | La sede los tiene en Políticas propias («Certificados de Sello Electrónico», «AC Servidores Seguros Tipo 1 (EV)/Tipo 2 (OV)»); no se leyeron hoy |

### 9.3 Certificado de ciudadano (persona física)

| Fuente · apartado | Qué dice | Literal |
|---|---|---|
| Política Ciudadanos, definiciones | «Certificado de Ciudadano»: **certificado cualificado de firma electrónica** expedido por la AC FNMT Usuarios o la AC Usuarios G2 | — |
| Sede (persona física) y condiciones | Gratuito; solo para mayores de edad o menores emancipados con DNI o NIE | «mayor de edad o menor emancipado» |
| Política Ciudadanos 3.2.3.1 | **Presencia física** ante una Oficina de Registro autorizada con DNI, pasaporte u otro medio admitido (españoles); TIE/certificado de registro UE + pasaporte (UE); TIE o NIF + pasaporte (extranjeros). No hace falta personarse si la firma de la solicitud está **legitimada notarialmente** | — |
| Política Ciudadanos 3.2.3.2 | Sin comparecencia si el solicitante se identifica con un **certificado de ciudadano FNMT** o con un **certificado del DNIe**, siempre que no se haya superado «el plazo máximo establecido por la legislación vigente» desde la última personación (la Política no cita artículo; lectura propia: es el plazo «menor de cinco años» del art. 7.6 de la Ley 6/2020) | — |
| Política Ciudadanos 3.2.3.3 | **Vídeo-identificación** no asistida (asíncrona) con reconocimiento facial, conforme a eIDAS art. 24.1.d, **Ley 6/2020 art. 7.2** y la **Orden ETD/465/2021, de 6 de mayo** | «Orden ETD/465/2021» |
| Sede › acreditación presencial | Cuatro pasos en orden: configuración previa, solicitud por Internet (se recibe un **Código de Solicitud** por correo), acreditación en una **Oficina de Acreditación de Identidad** (AEAT, Seguridad Social y otras, con cita previa), descarga | Descarga «Aproximadamente 1 hora después» |
| Sede › renovar | Renovación en línea con el certificado en vigor, no revocado | «durante los 60 días previos a la fecha de caducidad» |
| Sede › renovar | Si el certificado se obtuvo con otro certificado, DNIe o vídeo-identificación, o **ya se renovó una vez**, la siguiente expedición exige acreditar la identidad presencialmente (oficina, vídeo-identificación o lectura del DNIe) | — |
| Política Ciudadanos 6.3.2 | **Periodos de operación**: jerarquía RSA, certificados de firma «hasta 31 de diciembre de 2028»; jerarquía de curvas elípticas (G2), certificados de firma «no superior a 4 años» | «no superior a 4 años» |
| Sede › FAQ 1146 | Validez del certificado de ciudadano de la AC FNMT Usuarios | «hasta el 31 de diciembre de 2028» |

### 9.4 Certificados del sector público (FNMT)

| Fuente · apartado | Qué dice | Literal |
|---|---|---|
| Política Sector Público, ap. 10 | Todos los certificados de esta política son **cualificados** salvo el de firma de código | — |
| Política Sector Público, definiciones | Son «Certificados de Firma Electrónica»: de **empleado público**, de empleado público en QSCD nivel medio, de firma de empleado público en QSCD nivel alto, de **firma centralizada** para empleado público, con **seudónimo**, con seudónimo de la Administración de Justicia y de firma centralizada con seudónimo de Justicia | «QSCD» = dispositivo cualificado de creación de firma |
| Política Sector Público, historial | El certificado de firma y el de **autenticación** de empleado público en QSCD nivel alto se incorporaron en 2023 (versión 1.4 o 1.5: el maquetado del historial no permite asignarlo con certeza); la 2.0 (19-01-2026) incorpora la nueva jerarquía y la «Nueva validez de Certificados emitidos por Jerarquía RSA» | — |
| Política Sector Público 6.3.2 | Periodos: RSA, certificados de firma y de autenticación «hasta 31 de diciembre de 2028»; firma de código «no superior a 1 año»; G2 (curva elíptica), certificados de firma «no superior a 3 años» | «no superior a 3 años» |

---

## 10. Cl@ve: portal oficial

Fuentes: `https://clave.gob.es` (portal Cl@ve, Gobierno de España) y la ficha de la solución en el CTT
`https://administracionelectronica.gob.es/ctt/clave`. **Todo «portal oficial».** La base normativa sigue
siendo la del dossier 2026-11-26 §12 (Orden PRE/1838/2014) y la «clave concertada» de los arts. 9.2.c
Ley 39/2015 y 26–28 RD 203/2021.

| Página | Qué dice | Literal |
|---|---|---|
| `clave/que-es` | Sistema para unificar y simplificar el acceso electrónico a los servicios públicos; plataforma común de identificación, autenticación y firma; **complementa** el DNIe y el certificado electrónico | — |
| `clave-movil/que-es` | **Cl@ve Móvil**: «el nuevo sistema de acceso electrónico a los servicios públicos»; QR o confirmación en la **app Cl@ve** (notificación push); si no se usa la app, **PIN por SMS**; exige estar registrado en Cl@ve | — |
| `clave-movil/que-es/aviso-clave-movil` | Cl@ve Móvil unifica los IdP de **Cl@ve PIN** y **Cl@ve Permanente**; por ahora conviven **tres IdP**; la app Cl@ve es una nueva versión de la app Cl@ve PIN; no hay que registrarse de nuevo. El aviso no indica el año | «aproximadamente el 4 de julio» |
| `clave-pin/obtencion-clave-pin` | **Cl@ve PIN** sigue descrito como método: PIN de un solo uso por app o SMS | Usar el PIN por SMS «antes de 10 minutos» |
| `clave-permanente/que-es` | **Cl@ve Permanente**: usuario = DNI o NIE + contraseña fijada en la activación; para servicios de nivel superior añade un **OTP por SMS** | «código numérico de un solo uso (One Time Password, OTP)» |
| `dnin/que-es` (Cl@ve Firma) | **Cl@ve Firma**: firma con **certificados en la nube** almacenados y custodiados por la Administración; los custodia la **Dirección General de la Policía**, que además es «Autoridad de Firma», y la **GISS** es prestador junto a la DGP y guarda una copia de seguridad; requisitos: registro **avanzado**, Cl@ve Permanente activada y generación del certificado (automática en la primera firma); la firma pide usuario, contraseña y OTP; «La caducidad de estos documentos llevará aparejada la caducidad de los certificados asociados». La página cita como base la Ley 11/2007 (derogada) y el Reglamento 910/2014. La DPC de la DGP (§6.1) se titula «DNI electrónico y firma centralizada» y fija para estos certificados un máximo de 24 meses | «certificados en la nube» |
| `registro/como-puedo-registrarme` | **Dos niveles**: **registro básico** (vídeo-identificación automática; carta de invitación) — «no es válido para todos» y no permite Cl@ve Firma; **registro avanzado** (vídeo-identificación con revisión manual; por Internet con **certificado electrónico o DNIe**; **presencial en oficina de registro**) para trámites de mayor seguridad | «cuatro modalidades» (el menú lista cinco vías) |
| CTT › Cl@ve | Organismo responsable: **Secretaría General de Administración Digital** (Ministerio para la Transformación Digital y de la Función Pública); contempla «certificados electrónicos (incluyendo el DNI-e)», Cl@ve PIN y Cl@ve permanente; oficinas de registro de la AEAT y de la Seguridad Social; las aplicaciones fijan el **nivel QAA** según el ENS; noticia 11-06-2018: Cl@ve 2.0 permite la conexión con el **nodo eIDAS español** para identificar a ciudadanos de la UE | — |

---

## 11. Trampas habituales

Construidas solo con lo confirmado arriba.

| Se confunde… | …con… | Lo correcto, con fuente |
|---|---|---|
| Validez de los **certificados del DNIe**: «30 meses» | — | 30 meses era la redacción **original de 2005**; desde 2015, «no … superior a cinco años»; **hoy, dos años** (RD 255/2025, art. 11.3; el portal: «24 meses») |
| Validez del **documento DNI** (2 / 5 / 10 / más de 10 años por edad) | Validez de sus certificados (dos años) | Son plazos distintos (RD 255/2025, arts. 7.1 y 11.3); si el DNI caduca, caen los certificados (portal, FAQ) |
| Tope de la **Ley 6/2020** («no superior a cinco años», art. 4.2) | Plazo de los certificados del DNIe o de la FNMT | El tope legal es un máximo para cualquier certificado cualificado; DNIe = 2 años; FNMT G2 ciudadano ≤ 4 años, sector público ≤ 3 años |
| DNI para mayores de 70 «permanente» | — | Así decía el RD 1553/2005 (redacción 2013); el RD 255/2025 dice «Más de diez años … consignando una fecha»; el Reglamento 2019/1157 / 2025/1208 permite más de diez años desde los 70 |
| Validez del documento de identidad en la UE | Validez española | UE: entre «cinco años como mínimo» y «diez años como máximo», con excepciones (menores, ≥ 70) (art. 4) |
| Renovar el **DNI** (últimos 180 días) | Renovar el **certificado FNMT** (60 días previos) o pedir un **duplicado** (últimos 90 días) | RD 255/2025 arts. 8.2 y 9.1; sede FNMT |
| «Se puede cambiar el PIN del DNIe por Internet» | — | Falso según el portal: solo en los PAD (portal oficial, `REF_330`) |
| «La renovación de certificados del DNIe se hace en línea» | — | Falso según el portal: presencial en oficina de expedición, en el PAD, sin cita (portal oficial) |
| El DNI lo «emite la FNMT» | — | Lo emite el **Ministerio del Interior a través de la Dirección General de la Policía** (RD 255/2025, arts. 2.1 y 5); la DGP figura como prestador cualificado en la TSL; la FNMT presta un servicio de **validación** del DNI (portal) |
| Supervisor de la DGP como prestador | Ministerio del Interior | **Ministerio para la Transformación Digital y de la Función Pública** (RD 255/2025, art. 11.2.a) |
| La **versión digital** (MiDNI) firma documentos | — | El art. 13 del RD 255/2025 le da eficacia **a efectos de identificación**; firma, solo los certificados del chip (art. 11.2.a) |
| Certificado FNMT de ciudadano solo presencial | — | Cuatro vías: presencial, DNIe (o certificado FNMT previo), vídeo-identificación (Orden ETD/465/2021) y app móvil (sede); base: Ley 6/2020 art. 7 |
| Base legal de la FNMT = Ley 6/2020 | — | Habilitación: **Ley 66/1997, art. 81**; condición de cualificado: **TSL** española |
| Cl@ve Firma la firma la FNMT | — | Según el portal, los certificados de Cl@ve Firma los **custodia la DGP** («Autoridad de Firma»), con la GISS como prestador y copia de seguridad; la DPC de la DGP los incluye («firma centralizada») |
| Cl@ve básico vale para todo | — | El registro **básico** no permite Cl@ve Firma; hace falta el **avanzado** (portal) |
| Certificados del DNIe para menores | — | Según la **DPC de la DGP**, menores o sin plena capacidad: solo identificación (certificado de autenticación); la DPC lo atribuye al RD 255/2025, cuyo texto no lo dice: preguntar solo como práctica del prestador, nunca como artículo del RD |
| PIN del DNIe olvidado o bloqueado | — | Se cambia en el PAD verificando la **huella**; nuevo PIN de 12 a 16 caracteres (manual oficial del portal) |
| CAN | PIN | El **CAN** abre el canal cifrado PACE en la lectura sin contacto (NFC); el **PIN** protege las claves privadas (guía FNMT / DPC de la DGP) |
| «Cl@ve PIN ya no existe» | — | El portal describe Cl@ve Móvil como el nuevo sistema que unifica PIN y Permanente, pero dice que **conviven tres IdP** y mantiene la página de Cl@ve PIN |
| Reglamento 2019/1157 «anulado, no aplica» | — | Inválido (TJUE C-61/22) pero con efectos mantenidos «como muy tarde hasta el 31 de diciembre de 2026»; existe el Reglamento del Consejo 2025/1208 con el mismo contenido en arts. 3–5 |

---

## 12. Lista de `⚠ sin fuente`

No se afirma como hecho en el curso:

1. Que la **norma** (RD 255/2025) nombre los certificados «de autenticación» y «de firma»: no lo hace; esos
   nombres vienen del portal (`REF_430`) y de la DPC de la DGP. Enseñarlos con esa etiqueta.
2. **Regla de los menores** como artículo del RD 255/2025: no está en su texto; consta solo en la DPC de la DGP
   (que se la atribuye) y en el art. 1.4 del RD 1553/2005 derogado.
3. **Número de intentos** antes del bloqueo del PIN y existencia de un PUK: no aparecen en lo leído (el manual
   solo dice «tras varios intentos fallidos»).
4. Fecha de comienzo de expedición del **DNI 4.0** (el portal da solo su presentación, 2-6-2021) y fecha de
   la primera versión con NFC (consta que el DNI 3.0 tiene interfaz dual y que es el único que se expide
   «desde diciembre de 2015», no cuándo empezó).
5. **MiDNI**: niveles de datos o modos de verificación (QR, niveles), requisitos del móvil y si sirve para
   viajar: midni.gob.es no se pudo leer.
6. Si el Reglamento (UE) **2025/1208** **deroga o sustituye expresamente** al 2019/1157 (en el texto leído no
   aparece la cita «2019/1157»; su art. 16 no aplaza la aplicación: entra en vigor a los veinte días de su
   publicación); su estado en EUR-Lex no se comprobó. El RD 255/2025 (abril de 2025) cita el 2019/1157 porque
   es anterior al nuevo reglamento (junio de 2025).
7. Validez de los certificados FNMT de **representante**, **sello**, **sede/sitio web** y **componente**: sus
   Políticas no se leyeron hoy.
8. Validez del certificado FNMT de ciudadano en la jerarquía RSA expresada como **duración** («cuatro años»
   aparece solo en un PDF de condiciones de la sede que aún cita la Ley 59/2003, derogada: no se usa).
9. **Año** del aviso de despliegue de Cl@ve Móvil y fecha de retirada de Cl@ve PIN (si la hay).
10. **Contraseña de Cl@ve Permanente**: longitud, reglas y caducidad.
11. (Resuelto en parte) Validez de los certificados de **Cl@ve Firma**: la DPC de la DGP da un máximo de 24
    meses sin superar el documento; el portal de Cl@ve no da cifra.
12. Estado actual del **nodo eIDAS** español en Cl@ve más allá de la noticia de 2018 de la ficha del CTT.
13. Base legal de la FNMT como «medio propio» y su estatuto (Real Decreto de estatuto no leído).
