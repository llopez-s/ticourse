### R38 · op2m5 (segunda parte) · «Capa 2 entre centros y Red SARA»

> **Guion sin congelar** (2026-12-24). Es la segunda mitad del antiguo `mpls-sara-arcedo` (R10), partido en dos por decisión
> de Lidia. La versión vigente es `video/capa2-sara-arcedo/narration.json` + `storyboard.json`.
>
> Rutas: `les` = `src/data/opo/op2-m5.ts`, con las líneas del 2026-12-24; `reg` = `docs/superpowers/canon/arcedo.md`;
> `dosier` = `docs/superpowers/sources/2026-11-27-op2-fuentes.md`; `NTI` = Resolución de 19 de julio de 2011,
> BOE-A-2011-13173, leída en boe.es el 2026-12-24.

- **Carpeta:** `capa2-sara-arcedo` · perfil `caso-principal-yt` · pista `opo` · lección `op2m5` · 4 preguntas, 8 tarjetas,
  4 capítulos · estimación 551,1 s (09:11, 1236 palabras).
- **Hilo:** un ayuntamiento de ejemplo tiene dos encargos, mudar un servidor que no puede cambiar de dirección y consultar un
  dato que tiene un ministerio. Los dos se resuelven, y la idea común es saber qué se quiere unir, dos centros propios o dos administraciones.
- **Por qué un ayuntamiento:** el Consorcio no tiene VPLS, EVPN ni segundo centro, y no está fijado que sea entidad local ni
  que esté en la Red SARA. Sale solo en s06, en condicional.
- **Imagen:** la misma megafonía en dos edificios, para el dominio de difusión. Sustituye a la planta diáfana.
  `dhcp-arcedo` habla de megafonía para otra cosa, quién puede hacer los anuncios.

**Lo que explica y de dónde sale**

| Escena | Dato | Fuente |
|---|---|---|
| s02 | Capa 3 une redes; capa 2 comparte la misma, por ejemplo para mover un equipo sin cambiarle la dirección | `les:160` |
| s04 | VPLS aprende MAC del tráfico e inunda; EVPN anuncia por BGP las que cada equipo del operador tiene en su lado y admite doble acceso; un solo dominio de difusión | `les:164`, `les:168`, `les:172`, `les:187`; `dosier` §12.2 (RFC 4762 §4.1) |
| s05 | Qué es la Red SARA, artículo 13 y Ley 11/2007 derogada | `les:262`, `les:274`, `les:309` |
| s06, s08 | La comunidad autónoma como proveedora de acceso; el área de conexión y los túneles | `les:285`, `les:286`, `les:293` |
| s06 | La solicitud se comunica al Centro de Soporte, y las condiciones las pone cada proveedor | NTI §II.4.2 y §II.4.3 |
| s07 | Plan de direccionamiento, para evitar duplicados | `les:274`; NTI §III.3; Real Decreto 4/2010, disposición adicional primera, letra q |
| s08 | Cifrado entre sedes de la Red SARA; el tramo del ayuntamiento a su comunidad, según el proveedor (solo en rótulo) | NTI §III.1.4 y §II.4.2 |
| s09, s10 | Portal accesible desde la Red SARA y catálogo; cualquier organización conectada puede pedir un servicio | `les:266`; `dosier:493`; NTI §IV.1 |
| s11 | Acuerdo previo con quien presta el servicio (servicios de negocio y comunes de administración electrónica) y comunicación al Centro de Soporte | NTI §IV.3.1 a) y b); las condiciones de la plataforma de intermediación, §IV.3.1 c), solo en rótulo |

**Las cuatro preguntas** (todas, «otra red, no el Consorcio»)

1. **En el mismo edificio.** El servidor mudado envía a otra red de su mismo edificio: va al centro viejo, donde está la
   única puerta de enlace, y vuelve. `vlan-arcedo` pregunta por un puesto sin puerta de enlace; aquí la hay, pero lejos.
2. **Las mismas direcciones.** Dos organismos con direcciones repetidas tienen que hablarse, y no pueden seguir así. El
   enunciado dice que no se traducen direcciones, porque con traducción sí podrían. El check `les:73`, `opl2b` y
   `ob-op2-007` tratan el caso contrario, dos redes que no deben verse.
3. **El portal que no se abre.** Desde casa y sin VPN, no abrir `www.redsara.es` no dice nada de la conexión, porque solo se
   ve desde dentro. Que *solo* se abra desde allí lo dice la lección (`les:266`); la NTI §IV.1.2 dice «accesible desde la Red
   SARA». Ningún ítem revisado lo pregunta. Una pregunta sobre qué tráfico va por la Red SARA se
   descartó porque repetía `op2m5q4` y el check `les:232`.
4. **Falta algo.** Conectado y con el servicio en el catálogo, falta el acuerdo previo. Ningún ítem revisado lo pregunta.

- **Deducciones:** cambiar el DNS al mudar un servidor; el rodeo por la puerta de enlace y el corte entre los dos equipos; que con EVPN
  siga habiendo un solo dominio de difusión; sustituir el programa y poner fecha para separar los centros; que el operador ponga la línea; hablar del acuerdo
  mientras se tramita la conexión. La pregunta 1 dice «su única puerta de enlace» porque hay diseños con una en cada centro.

**Para el registro §8**

| Dato | Estado |
|---|---|
| Ayuntamiento con dos centros de datos, un servidor que se muda y un programa con su dirección fija | Ejemplo, otra red |
| Consulta de un dato a un ministerio; no se nombra ningún servicio real | Ejemplo, otra red |
| El Consorcio pediría la conexión a su comunidad autónoma si se tratara como entidad local | Supuesto en condicional (`reg` §9, punto 95) |

**Para el registro §9**

- Sin erratas en la lección. Faltan en ella y en el dosier dos pasos prácticos de la NTI: la comunicación de la solicitud al
  Centro de Soporte (§II.4.3) y el acuerdo previo para usar un servicio (§IV.3.1). La pregunta 4 depende del segundo.
  Es el hueco **L1** de la revisión (`les` y `dosier` §14). Aplicado el 27-12-2026 en op2m5, contrastado con el BOE. Texto propuesto:

  > Estar conectado permite **solicitar** cualquier servicio del catálogo (NTI §IV.1), no usarlo sin más. Para los servicios de
  > negocio y los comunes de administración electrónica hacen falta un **acuerdo previo** entre la administración que lo presta
  > y la que lo recibe, comunicarlo al **Centro de Soporte de la Red SARA** y, si procede, cumplir las condiciones de la
  > plataforma de intermediación (§IV.3.1). La solicitud de conexión se dirige al PAS y también se comunica al Centro de
  > Soporte (§II.4.3).

- La NTI habla del MPTAP, un ministerio que ya no existe con ese nombre. La voz dice solo «el soporte de la red».

**Preguntas abiertas para Lidia**

1. Cómo se dicen VPLS, EVPN y SARA (¿«Sara», como el nombre?). No están en ningún léxico.
2. ¿Añadimos a la lección el acuerdo previo y la comunicación al Centro de Soporte?
3. Orden en la lección: `mpls-sara-arcedo` tras «Cómo habla el CE con el PE» y este al final, antes del cuestionario.
