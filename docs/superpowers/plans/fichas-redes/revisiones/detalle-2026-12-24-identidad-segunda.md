# Segunda lectura · identidad

Leídos enteros en disco `narration.json` y `storyboard.json` de los seis. **1 MEDIA y 1 BAJA.** `ldap`, `bind`, `kerberos` y
`federacion`, sin nada que corregir.

## MEDIA

### 1. `nube-arcedo` · s08-01 y su `scenario`: el logotipo no distingue una página de la otra
- **Qué falla.** El caso dice que «la página de la nube te lleva a otra» con el logotipo de la empresa, pero no que hayas salido de
  la nube. La propia página de Microsoft puede llevar el logotipo de la organización, y al entrar pasas de una pantalla a otra.
  Leído así, escribir la contraseña sería lo normal con PTA, y «no escribirla y avisar» deja de ser la única defendible.
- **Fuentes**, abiertas el 2026-12-24. El logotipo en la página de Entra ID:
  https://learn.microsoft.com/en-us/entra/fundamentals/how-to-customize-branding
  Con PTA, usuario y contraseña se escriben en la página de Entra ID:
  https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-pta-how-it-works
- **Propuesta.** Decir que cambia la dirección. Opciones, clave, `why`, `trapWhy`, s08-02 y s08-03 quedan igual.
  - s08-01: `<intrigued> {q3}En tu nueva empresa usan el paso a través. Un día, la página de la nube te manda a otra dirección. Tiene el logotipo de la empresa y te pide la contraseña. ¿Qué haces?`
  - `scenario` (139): `Otra organización, con PTA: un día, la página de la nube te manda a otra dirección, con el logotipo de tu empresa, y te pide la contraseña.`
  - `goal` de s08, junto a la regla (`rule-c`), nota pequeña: «la página de la nube también puede llevar el logotipo de tu empresa · valor del fabricante: Microsoft».

## BAJA

### 2. `defensas-arcedo` · s11-02: la tarjeta entra antes de tiempo
- La tarjeta «krbtgt: dos cambios, con 10 horas de espera» lleva `"at":"twice"`, cuando la voz aún no ha hablado de la espera. El
  `goal` la pone después de `wait`.
- **Propuesta:** `"at":"wait"`. El texto no cambia.

## Lo que se pidió mirar

- **`nube` 3, repetición:** no repite los checks, el quiz, el banco, `mfa-arcedo`, los laboratorios ni `op5s1`, que pide elegir método.
- **`nube` s09-06 y s10-02:** la explicación se sostiene. Con la nube cerrada no llegan fallos al dominio, y a los 15 minutos su
  contador vuelve a cero. Si la nube abre antes, los nuevos se suman a los cinco. Microsoft da la regla, no este motivo; la ficha R31
  ya lo apunta como deducción. Solo 20 minutos cumple.
- **`bind` s06:** los dos binds quedan separados en voz, `goal` y rótulos. El anónimo se puede cerrar; el que lleva nombre sin
  contraseña se rechaza por defecto. No se contradicen.
- **`ldap`, hilo de Ana:** cuadra de s01 a s10. El fallo era el ámbito, s07 es otro buscador y s08 vuelve al del principio.
- **Laboratorios `opl5a`, `opl5b`, `opl5c` y supuestos `op5s1`, `op5s2`:** ninguna de las 24 preguntas se repite. Comparten tema, con
  otro razonamiento: `bind` 4 y `op5s2` f1 (allí falla la cuenta de consulta; aquí, la persona), `federacion` 2 y 4 y `opl5c`
  (allí se elige protocolo).
- **Comprobado con script:** límites de caracteres, emociones seguidas, y marcas iguales y en el mismo orden en voz, `goal` y
  `requiredCues`. Todo bien. Nueve frases pasan de 20 palabras por una o dos: `ldap` s03-02, s03-03 y s06-01; `bind` s09-01; `kerberos`
  s06-01; `defensas` s04-01; `federacion` s01-03, s02-02 y s10-03. No las propongo como cambio.
