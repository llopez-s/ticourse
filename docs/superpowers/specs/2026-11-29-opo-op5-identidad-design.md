# Pista «Redes y ENS» · Bloque `op5`: Identidad corporativa (diseño corto)

> 2026-11-29. Alcance aprobado (fila `op5` del diseño de la pista: «directorios corporativos (LDAP, Active Directory,
> Entra ID), MFA, modelos de control de acceso, acceso condicional») y orden de trabajo de Lidia (op5 es el último
> bloque por tema). El reparto en lecciones, los hechos nuevos del escenario y los dos supuestos son decisión mía.
> Sigue la receta de `op2` y `op4`. Repositorio genérico: ninguna convocatoria.

## Intención

Cubrir el tema 5 del temario de referencia con nivel de técnico superior de sistemas y redes: cómo se construye y se
opera la identidad de una organización, no solo qué es.

## Qué ya está enseñado (y se enlaza, no se repite)

| Pieza | Qué cubre | Cómo lo usa `op5` |
|---|---|---|
| Security+ `sp4m8` | IAM a nivel de examen: verificación de identidad, ciclo de vida, SSO, tabla SAML/OAuth/OIDC, Kerberos en un párrafo, los cinco modelos de acceso por «quién decide», factores de MFA, PAM | `links` en cada lección; aquí se baja a protocolo, mensajes, atributos, flujos y diseño |
| `op3m2` | DNS de Active Directory, registros SRV `_ldap`/`_kerberos`, DC1 y DC2 como DNS interno | enlace en `op5m2` |
| `op3m4`, `opl3c` | hora y error 37 de Kerberos por desfase | enlace en `op5m3`; no se repite el caso |
| `op3m5` | 802.1X, RADIUS `10.20.72.60`, VLAN dinámica | enlace en `op5m5` |
| `op2m3`, `op2s1` | MFA de la VPN (ENS `op.acc.6` R8/R9), confianza cero (SP 800-207: PDP/PEP) | enlace en `op5m5`; ABAC reutiliza PDP/PEP |
| `op6m3`, `op6m7` | medidas `op.acc.*` del ENS; Cl@ve e identificación eIDAS | enlace en `op5m4` y `op5m5` |

## Contenido

| Id | Lección | Mínimo |
|---|---|---|
| `op5m1` | Directorios y LDAP | modelo de datos (DIT, entrada, DN y RDN, atributos, `objectClass` estructural/auxiliar, esquema y OID), LDAPv3 (RFC 4510–4519): operaciones, bind anónimo/simple/SASL, búsqueda (base, ámbito, filtro RFC 4515, atributos), códigos de resultado, puertos 389/636, StartTLS frente a LDAPS, referencias; cómo se integra una aplicación (cuenta de consulta, buscar y luego hacer bind como la persona) |
| `op5m2` | Active Directory | dominio, árbol, bosque, OU; DC, réplica multimaestro, sitios; los cinco roles FSMO; catálogo global (3268/3269); identificadores (sAMAccountName, UPN, SID/RID); grupos (tipos, ámbitos, AGDLP); GPO (LSDOU, herencia, bloquear, exigir, filtrado); directiva de contraseñas y bloqueo, PSO; confianzas y niveles funcionales. Todo rotulado «valor del fabricante: Microsoft» |
| `op5m3` | Kerberos y la seguridad del dominio | RFC 4120: AS, TGS y AP con sus mensajes, TGT, ticket de servicio, autenticador, SPN, `krbtgt`, preautenticación, puerto 88; PAC (Microsoft); valores de la directiva Kerberos; NTLM y su retirada; firma LDAP y enlace de canal; delegación (sin restricciones, restringida, basada en recursos); defensas: modelo de niveles, PAW, Windows LAPS, Protected Users, gMSA, rotación de `krbtgt`; los ataques por nombre (kerberoasting, pass-the-hash, ticket dorado) solo para justificar la defensa, con enlace a Security+ |
| `op5m4` | Identidad en la nube y federación | Entra ID (inquilino, lo que no tiene: OU, GPO, LDAP/Kerberos), identidad híbrida (Connect Sync / Cloud Sync, PHS, PTA, federación y su estado), SAML 2.0 (aserción, IdP/SP, enlaces Redirect/POST, metadatos), OAuth 2.0 (roles, código de autorización + PKCE, tokens, BCP RFC 9700), OIDC (`id_token`, JWT), SCIM 2.0; Cl@ve como federación de las administraciones (enlace `op6m7`) |
| `op5m5` | MFA, modelos de control de acceso y acceso condicional | NIST SP 800-63B vigente (AAL1–3, resistencia al *phishing*, contraseñas), HOTP/TOTP, WebAuthn/FIDO2 y claves de acceso (*passkeys*); ENS `op.acc.*` (punteros); DAC, MAC, RBAC (núcleo, jerárquico, SSD/DSD), ABAC (SP 800-162: PDP, PEP, PIP, PAP); acceso condicional de Entra (señales, concesión, sesión, solo informe, cuentas de emergencia, bloqueo de autenticación heredada) |

Forma de cada lección: la de `op2` (≥ 4 objetivos, ≥ 4 checks, ≥ 2 tablas, 8 preguntas de 4 opciones, correcta en ≥ 3
posiciones, dominio `Identidad corporativa`).

- Labs (3): `opl5a` ordenar un inicio de sesión Kerberos hasta el acceso a un recurso (8 momentos); `opl5b` clasificar
  requisitos por modelo de control de acceso (DAC, MAC, RBAC, ABAC); `opl5c` clasificar situaciones por el protocolo de
  identidad que resuelven (LDAP, Kerberos, SAML, OIDC/OAuth, SCIM, RADIUS).
- Tarjetas (~30, `fco501…`) y glosario (~55; `ca` solo confirmado en la Viquipèdia).
- Supuestos: `op5s1` de diseño, «El correo se muda a la nube» (supuesto rotulado: el Consorcio estudia llevar correo y
  ofimática a la nube; elige método de identidad híbrida, MFA y políticas de acceso condicional, cuentas de emergencia,
  medidas del ENS); `op5s2` de avería, «La cuenta que bloquea a todos» (una aplicación interna autentica contra el
  directorio con una cuenta de servicio; tras rotar su contraseña, la aplicación reintenta con la vieja, la cuenta se
  bloquea y nadie entra; además el bind es simple por 389 y hay que llevarlo a LDAPS/firma). No repite `op3s2` (hora y
  nombres). Cada uno con su `op5sN.calc.test.ts` si lleva cifras.
- Jefe de sección: LLAVE MAESTRA / LA CUENTA QUE NADIE DIO DE BAJA.

## Decisiones mías

- **Lecciones definidas por lo que no hace `sp4m8`**: aquí van mensajes, atributos, puertos, valores por defecto y
  diseño; la definición de examen se enlaza.
- **La nube es un supuesto.** El canon no tiene inquilino de Entra ID y el correo es propio (`correo.arcedo.example`
  con reenvío de puertos). Las lecciones que pongan un ejemplo en Entra ID dicen «supuesto»; `op5s1` es el caso de
  diseño de esa migración. No se inventa un inquilino «real».
- **Hechos nuevos del directorio en §7f del canon**, fijados antes de escribir (bosque de un dominio, roles FSMO,
  árbol de OU, directiva de contraseñas y bloqueo, convención de cuentas de servicio).
- **Siglas que chocan**, resueltas así en este bloque: MAC = dirección MAC; el modelo se escribe «control de acceso
  obligatorio» sin sigla. PAC = Proxy Auto-Config; el de Kerberos es «el PAC de Kerberos (Privilege Attribute
  Certificate)» con su propia entrada. AS = sistema autónomo; el de Kerberos va como «servicio de autenticación» y los
  mensajes `AS-REQ`/`AS-REP`. CA = autoridad de certificación; el acceso condicional nunca va en siglas. DC = controlador
  de dominio (ya en el glosario). PDP/PEP ya existen (op2): ABAC los reutiliza con el mismo sentido.

## Reglas

- Dossier antes de escribir: `docs/superpowers/sources/2026-11-29-op5-fuentes.md` (estándares) y
  `…-op5-fuentes-microsoft.md` (Microsoft Learn, rotulado «valor del fabricante: Microsoft»). Nada fuera de ellos.
- Todo en español; nunca «como en el examen»; ninguna convocatoria.
- Sección `op5` (`num: 5`) entre `op4` y `op6`. Ids `op5m1…`, `fco501…`, `opl5a…`, `op5s1/op5s2`.
- Subagentes en paralelo, revisión de exactitud por pieza, pasada de coherencia con el canon, PR sin merge hasta que
  Lidia lo pida.
