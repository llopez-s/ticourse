# Vídeos de la pista «Redes y ENS» · bloque op5 (Identidad corporativa)

> Diseño corto del 2026-11-29. Lidia pidió «haz los guiones que faltan». Tras fusionar op5 (PR #143), las cinco
> lecciones `op5m1`–`op5m5` son las únicas de la pista (y del curso) sin guion. Amplía
> `2026-11-28-redes-videos-bloques-2-6-design.md`, cuyas reglas (§3) y orden de trabajo siguen valiendo tal cual.
> Lo marcado *(propuesta de Claude)* no lo ha dicho ella: lo aprueba o lo cambia al leer esto.

## 1. Los cinco vídeos *(propuesta de Claude)*

Plaquita de preguntas y tarjetas: «Identidad». Fichas R28–R32.

| Lección | Carpeta | Tamaño | Lo que se confunde y el vídeo aclara |
|---|---|---|---|
| op5m1 Directorios y LDAP | `ldap-arcedo` | cápsula | DN, RDN y la base de búsqueda · buscar con la cuenta de consulta y luego hacer bind como la persona · bind anónimo/simple sin contraseña · StartTLS (389) frente a LDAPS (636) y «firmar no es cifrar» |
| op5m2 Active Directory | `dominio-arcedo` | principal | dominio, bosque y OU (la OU no es un límite de seguridad) · roles FSMO y catálogo global · sAMAccountName, UPN y SID · AGDLP · orden LSDOU de las GPO · directiva de contraseñas frente a PSO |
| op5m3 Kerberos y la seguridad del dominio | `kerberos-arcedo` | principal | AS, TGS y AP: qué pide cada mensaje y qué devuelve · TGT, ticket de servicio y `krbtgt` · SPN y preautenticación · NTLM, firma LDAP y enlace de canal · delegación · defensas del dominio (ataques solo por nombre) |
| op5m4 Identidad en la nube y federación | `nube-arcedo` | principal | lo que Entra ID no tiene (OU, GPO, LDAP, Kerberos) · PHS, PTA y federación · SAML (aserción, IdP/SP) frente a OAuth (autoriza) y OIDC (identifica) · código de autorización con PKCE · SCIM. Siempre «supuesto»: el Consorcio no tiene inquilino |
| op5m5 MFA, control de acceso y acceso condicional | `mfa-arcedo` | cápsula | AAL y resistencia al *phishing* (SMS, TOTP, FIDO2/claves de acceso) · DAC, obligatorio, RBAC y ABAC · acceso condicional: señales, concesión, solo informe y cuentas de emergencia |

## 2. Reglas que se añaden *(propuesta de Claude)*

- **Mismo caso y mismo registro**: `canon/arcedo.md` §7f (fijado antes de escribir las lecciones) y §9 puntos 99–121.
  Datos nuevos en pantalla → §8; huecos → §9.
- **Fabricante rotulado**: lo de Active Directory y Entra ID va en pantalla como «valor del fabricante: Microsoft»; la
  voz no nombra fabricantes (decisión ya tomada en op2–op6).
- **La nube es supuesto**: `nube-arcedo` y la parte de acceso condicional de `mfa-arcedo` lo dicen en voz y rótulo.
- **Ataques solo por nombre** (kerberoasting, pass-the-hash, ticket dorado): para justificar la defensa, sin pasos.
- **Siglas que chocan**, como en las lecciones: «control de acceso obligatorio» sin sigla MAC; «el PAC de Kerberos»;
  «servicio de autenticación» y no AS; el acceso condicional nunca en siglas.
- **No repetir el supuesto `op5s2`** (la cuenta `svc-nominas` que se bloquea) como pregunta: puede ser el hilo del caso
  en `ldap-arcedo`, pero las decisiones del supuesto no se convierten en preguntas.

## 3. Orden

Igual que op2–op6: fichas y guiones (un escritor por vídeo) → exactitud (contra lección, dosier
`sources/2026-11-29-op5-fuentes*.md` y registro) y naturalidad → arreglos → segunda pasada de exactitud sobre los
arreglos → fusión al registro. Una rama y un PR, sin congelar (hojas «BORRADOR»). Escenas, grabación y render fuera.
