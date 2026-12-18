"""Cambiar de compañía con tu número, en porcelana y violeta (analogía, «imagen · no es el Consorcio»).

A la izquierda, la tienda de siempre: toldo celeste y una antena con ondas. A la derecha, sobre una plataforma
giratoria, la tienda nueva: toldo violeta de ondas y un móvil por rótulo. Detrás de su pared espera un edificio público
de columnas. El número es una tarjeta gigante con una fila de cuentas de colores. El mostrador de la tienda nueva tiene
arriba una ranura con trampilla y, en el escalón, dos candados con su propia entrada: cualquiera la abre solo.

- `cambia`: el cliente saca su tarjeta de la primera tienda, se la echa al hombro y la encaja en la segunda. Al pasar se
  ilumina el contrato que firmó: es suya porque la eligió él.
- `contrato`: (corte) la trampilla está cerrada. La abre la ficha del visto, que pone el cliente; se retira, vuelve a
  cerrarse y entonces la abre el contrato, que pone la dependienta. Vale una cosa o la otra.
- `ley`: (sigue) la plataforma gira y aparece el edificio. Su zócalo mide lo mismo que el mostrador, pero es liso: la
  tarjeta baja igual y choca. Tras la puerta se ilumina el libro de leyes y el cliente se queda con la tarjeta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cambia     1 el cliente sale de la primera tienda y se planta ante su mostrador (10)
            14 tira de la tarjeta (sale en 19; la tienda se apaga) y se la echa al hombro (23)
            27 pasa ante el atril (32); se enciende el contrato, él lo señala, y enfrente se abre la trampilla
            39 cruza, la pasa por delante y la encaja (45); el toldo violeta se enciende
  contrato  51 la tarjeta cae sobre la trampilla cerrada (56), rebota y los dos candados tiemblan
            63 la ficha entra (68): se abre su candado, se abate la trampilla y baja la tarjeta (73)
            77 ficha y tarjeta salen y se cierra; entra el contrato (82), se abre el otro candado y baja (86)
  ley       91 saca la tarjeta, la plataforma da media vuelta (95-100) y suben la bandera y el edificio
           104 la tarjeta baja sobre el zócalo liso (108) y otra vez, ladeada (112): una ranura coral que no existe
           117 se abre la puerta (121), sale el libro con su luz (124) y el cliente abraza su tarjeta

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira. La tienda
nueva y el edificio cuelgan de «Plataforma»; en ella, la tienda mira a -y y el edificio a +y.
"""

from math import acos, atan2, cos, degrees, pi, radians as deg, sin, sqrt
from props import (
    Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, lit, mint, move, ring, rims, spin,
    violet, zoom,
)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.3, 1.0, 26, 24)
ACCIONES = dict(cambia=[1, 50], contrato=[51, 90], ley=[91, 130])
# Cada punto solo existe desde su pose: el contrato del atril, hasta la 50.
LATE_ANCHORS = {"tarjeta": 45, "contrato": 82, "cambia": 45, "edificio": 101, "ley": 124}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "tarjeta": (1.0562, 0.3053, 1.571),
    "ranura": (0.9654, 0.1239, 1.197),
    "contrato": (1.4482, 0.0516, 1.131),
    "atril": (-0.5678, 0.562, 1.747),
    "cambia": (1.7365, 0.3049, 2.429),
    "edificio": (1.4163, 0.225, 2.275),
    "ley": (1.4244, 0.4198, 1.307),
    "foco": (0.2216, -0.2034, 1.395),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["ley"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

LILA = "#b9a5f7"
MORADO = "#5b41b5"
PIEDRA, PIEDRA_2 = "#f1e6cf", "#d8c7a4"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel y sobre menta
CALIDA = "#ffd27a"
HOJA = "#2f9c85"
MARFIL, CUERO, CUERO_2 = "#efe1bd", "#8a5430", "#a3673b"  # los del libro de `pasaportes`
CUENTAS = (amber, violet, co, "#f2f0e6", "#3f7fe0", amber, "#d66fd0")

# Primera tienda: centro de su fachada y giro. Segunda: centro de la plataforma, radio, tapa y giro en reposo.
T1, T1_GIRO = (-1.62, 0.62), 24
P, P_R, SP = (1.38, 0.5), 1.34, S + 0.09
P_GIRO = -12
# La tarjeta: ancho, alto y cuánto se hunde. Los mostradores: centro y altura de su tapa.
TW, TH, HUNDE = 1.05, 0.64, 0.26
M1, M1_Z = (0.3, -0.7), 1.08
M2, M2_Z = (-0.3, -0.45), 1.2
ESCALON_Y, ESCALON_Z = -0.77, 0.86
FICHA_X, HOJA_X = -0.69, -0.01
ZOCALO = (-0.3, -0.77)  # dónde baja la tarjeta en el edificio, sobre un zócalo de la altura del escalón
ATRIL = (-0.24, 1.0)
LIBRO_Y, LIBRO_K = -0.172, 0.62  # el libro, en el fondo del hueco de la puerta
E = 1.08  # escala de las personas
# Todo el decorado va en «Escena», algo ampliado desde el suelo y adelantado.
K, AVANZA = 1.1, -0.28


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def unidad(v):
    n = max(largo(v), 1e-9)
    return tuple(c / n for c in v)


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    x, y, z = unidad(v)
    return (acos(max(-1, min(1, z))), 0.0, atan2(x, -y) if x * x + y * y > 1e-9 else 0.0)


def curva(*claves):
    """Valor por pose a partir de [(pose, valor, llegada)]. Llegada: "s" suave, "a" acelera, "d" frena, "l" recta."""
    formas = dict(s=lambda t: t * t * (3 - 2 * t), a=lambda t: t * t, d=lambda t: t * (2 - t), l=lambda t: t)

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a, *_), (f1, b, *forma) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(a, b, formas[forma[0] if forma else "s"]((f - f0) / (f1 - f0)))
        return claves[-1][1]

    return valor


def por_accion(*partes):
    """Una función de la pose por acción, en orden: en cada corte se salta de una a otra. Admite claves o un valor."""
    fs = [curva(*p) if isinstance(p, list) else p if callable(p) else (lambda f, p=p: p) for p in partes]
    finales = [b for _, b in ACCIONES.values()]
    return lambda f: fs[next(i for i, b in enumerate(finales) if f <= b)](f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def mundo(p):
    """De la escena (girada como la cámara, ampliada y adelantada) al mundo."""
    return gira((p[0] * K, p[1] * K + AVANZA, S + (p[2] - S) * K), (0, 0, deg(GIRO)))


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada acción."""

    def limpio(v):
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [limpio(valor(f)) for f in range(1, FIN + 1)]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def enciende(ob, *tramos, salto=(0.7, 1.1, 1)):
    """Solo se ve en los tramos [(primera pose, última, con salto)]. Con salto, al aparecer crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, codos y cuello articulados. Cada mano va a un
    punto del grupo en el que está la persona, así toca lo que lleva."""

    HUESO = 0.215

    def __init__(self, parent, nombre, chaqueta, pelo, piel="#be7556", suelo=S, camisa=ice):
        self.raiz, self.suelo = group(nombre, parent), suelo
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), camisa, 0.012)
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0, salta=lambda f: 0, niega=lambda f: 0):
        """Por pose: sitio (x, y), giro e inclinación, punto al que mira, apertura de piernas, salto y giro añadido
        de la cabeza (para negar)."""
        self.sitio, self.giro, self.inclina, self.paso, self.salta = sitio, giro, inclina, paso, salta
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-70, min(70, degrees(atan2(x, -y)))) + niega(f)
            return (deg(max(-28, min(28, degrees(atan2(1.13 - z, sqrt(x * x + y * y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48) + self.salta(f)
        return suma((*self.sitio(f), self.suelo + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en su grupo."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def dentro(self, p, f):
        """La inversa de `punto`."""
        r = self.vuelta(f)
        v = gira(gira(suma(p, self.apoyo(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return tuple(c / E for c in v)

    def mano(self, i, gesto, objeto=None, toca=lambda f: 0):
        """La mano `i` (0, la de -x; 1, la de +x) hace su `gesto(f)`, en el cuerpo y con x hacia fuera, o va al punto
        `objeto(f)` de la escena, según `toca(f)` (de 0 a 1)."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            x, y, z = gesto(f)
            t = toca(f)
            destino = (s * x, y, z) if t == 0 else mezcla((s * x, y, z), self.dentro(objeto(f), f), t)
            d = suma(destino, hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = (s * 0.8, 0.25, -0.55)
            fuera = unidad(suma(fuera, u, -sum(a * b for a, b in zip(fuera, u))))
            codo = suma(suma(hombro, u, n / 2), fuera, sqrt(max(h * h - n * n / 4, 0)))
            return codo, rumbo_a(suma(codo, hombro, -1)), rumbo_a(suma(suma(hombro, u, n), codo, -1)), k

        brazo, ante = self.brazos[i]
        graba(brazo, "rotation_euler", lambda f: huesos(f)[1])
        graba(brazo, "scale", lambda f: (1, 1, huesos(f)[3]))
        graba(ante, "location", lambda f: huesos(f)[0])
        graba(ante, "rotation_euler", lambda f: huesos(f)[2])
        graba(ante, "scale", lambda f: (1, 1, huesos(f)[3]))


def desde(origen, giro, p):
    """Punto de un grupo plantado en `origen` (x, y) y girado `giro` grados, en la escena."""
    return suma(gira(p, (0, 0, deg(giro))), (*origen, 0))


def en_t1(x, y, z=0.0):
    return desde(T1, T1_GIRO, (x, y, z))


def en_p(x, y, z=0.0):
    """Punto de la plataforma en reposo; vale igual para el edificio cuando da la cara."""
    return desde(P, P_GIRO, (x, y, z))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    tarjeta: las cuentas, con la tarjeta encajada en la tienda nueva (45-50, 73-76, 86-91). ranura: la trampilla, por
    delante y bajo la tarjeta (1-91). contrato: la hoja dentro de su candado (82-91). atril: el contrato grande (1-50;
    encendido en 32). cambia: el toldo violeta (encendido desde 45). edificio: el frontón (desde 101). ley: el libro,
    ya fuera (desde 124)."""
    escena = dict(
        tarjeta=en_p(M2[0], M2[1] - 0.04, 1.46),
        ranura=en_p(-0.42, -0.63, 1.12),
        contrato=en_p(HOJA_X, ESCALON_Y - 0.03, 1.06),
        atril=(ATRIL[0], ATRIL[1] - 0.06, 1.62),
        cambia=en_p(0.3, -0.64, 2.24),
        edificio=en_p(0.0, -0.64, 2.1),
        ley=en_p(0.05, -0.47, 1.22),
        foco=(0.1, 0.0, 1.3),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


# Trayectorias ----------------------------------------------------------------------------------------

giro_p = curva((94, P_GIRO), (95, P_GIRO - 7), (100, P_GIRO + 187), (101, P_GIRO + 177), (102, P_GIRO + 180))

# Alto del centro de la tarjeta sobre la ranura de la tienda nueva, y sobre el zócalo del edificio.
DENTRO = M2_Z - HUNDE + TH / 2
ENCIMA = M2_Z + 0.028 + TH / 2  # apoyada en la trampilla cerrada
ALTA = ENCIMA + 0.17
_alto = por_accion(
    [(44, ALTA), (45, DENTRO, "a"), (46, DENTRO + 0.03), (47, DENTRO)],
    [(51, ALTA), (54, ALTA + 0.08), (56, ENCIMA, "a"), (57, ENCIMA + 0.07, "d"), (58, ENCIMA, "a"), (68, ENCIMA),
     (70, ALTA, "d"), (71, ALTA), (73, DENTRO, "a"), (74, DENTRO + 0.03), (75, DENTRO), (77, DENTRO), (79, ALTA),
     (84, ALTA), (86, DENTRO, "a"), (87, DENTRO)],
    [(91, DENTRO), (93, ALTA)],
)
LISO = ESCALON_Z + TH / 2
_zocalo = curva(
    (106, (0, 0.46, 0)), (108, (0, 0, 0), "a"), (109, (0.01, 0.13, 4), "d"), (110, (0.06, 0.34, 10)),
    (112, (0.06, 0.103, 12), "a"), (113, (0.06, 0.15, 6), "d"), (114, (0, 0, 0), "a"),
)  # desplazamiento, altura sobre el zócalo y ladeo


def _hombro(p, f):
    """La tarjeta en el hombro del fondo, asomando por detrás: la cabeza queda delante. Cabecea al andar."""
    rot = (0.0, deg(4 + 0.15 * p.paso(f)), deg((p.giro(f) - 78) * 0.6))
    apoyo_ = p.punto((0.275, -0.02, 0.945), f)
    return suma(apoyo_, gira((-0.34, 0, TH / 2), rot)), rot


def _abrazo(p, f):
    """La tarjeta contra el pecho, de cara a quien mira."""
    rot = (0.0, deg(-4), deg(p.giro(f)))
    return p.punto((0, -0.3, 0.7), f), rot


def _pasa(f, a, b, desde_, hasta, arco):
    """Viaje de una pose a otra entre `a` y `b`, con un arco (x, y, z)."""
    t = curva((a, 0.0), (b, 1.0))(f)
    k = 4 * t * (1 - t)
    return suma(mezcla(desde_[0], hasta[0], t), arco, k), mezcla(desde_[1], hasta[1], t)


def tarjeta(p, f):
    """Centro y rotación de la tarjeta en la escena. `p` es el cliente, que la lleva."""
    r1, r2 = (0.0, 0.0, deg(T1_GIRO)), (0.0, 0.0, deg(P_GIRO))
    en_2 = (en_p(M2[0], M2[1], _alto(f)), r2)
    if f <= 50:
        sube = curva((15, 0), (16, -0.02), (19, 0.46, "d"))(f)
        en_1 = (en_t1(M1[0], M1[1], M1_Z - HUNDE + TH / 2 + sube), r1)
        if f <= 19:
            return en_1
        if f <= 23:
            return _pasa(f, 19, 23, en_1, _hombro(p, f), (0, 0.04, 0.1))
        if f <= 39:
            return _hombro(p, f)
        return _pasa(f, 39, 44, _hombro(p, f), en_2, (0.0, 0.04, 0.02)) if f <= 44 else en_2
    if f <= 93:
        return en_2
    if f <= 104:
        return _pasa(f, 93, 97, en_2, _hombro(p, f), (0.0, 0.04, 0.02)) if f < 97 else _hombro(p, f)
    dx, dz, ladeo = _zocalo(f)
    choca = (en_p(ZOCALO[0] + dx, ZOCALO[1], LISO + dz), (0.0, deg(ladeo), deg(P_GIRO)))
    if f <= 106:
        return _pasa(f, 104, 106, _hombro(p, f), choca, (0.0, 0.0, 0.0))
    return choca if f <= 118 else _pasa(f, 118, 122, choca, _abrazo(p, f), (0.0, -0.1, 0.16))


def en_tarjeta(p, punto_):
    """Función que da, por pose, un punto de la tarjeta (x, y, z suyos; puede cambiar con la pose)."""

    def sitio(f):
        c, r = tarjeta(p, f)
        return suma(c, gira(punto_(f) if callable(punto_) else punto_, r))

    return sitio


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (sqrt(dx * dx + dz * dz) + ancho * 0.7, fondo, ancho), color,
        0.008, (0, -atan2(dz, dx), 0))


def visto(par, x, y, z, k, color, ancho=0.08, fondo=0.02):
    """Marca de visto de frente, centrada en (x, z)."""
    a, b, c = (x - 0.17 * k, z), (x - 0.05 * k, z - 0.12 * k), (x + 0.18 * k, z + 0.14 * k)
    barra(par, a, b, y, ancho * k, fondo, color)
    barra(par, b, c, y, ancho * k, fondo, color)


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def tornillos(par, y, sitios, r=0.02):
    for x, z in sitios:
        cyl(par, (x, y, z), r, 0.016, brass(gold), 0.004, FRONT, n=14)


def movil(par, pos, k, color, y=0.0):
    """Teléfono de frente: marco, pantalla y tres renglones de iconos."""
    g = group("Móvil", par, pos, Z, k)
    box(g, (0, y, 0), (0.34, 0.07, 0.56), CARA, 0.04)
    box(g, (0, y - 0.036, 0.02), (0.29, 0.012, 0.44), color, 0.005)
    for i in range(6):
        box(g, (-0.085 + (i % 3) * 0.085, y - 0.045, 0.14 - (i // 3) * 0.1), (0.055, 0.012, 0.055), ice, 0.005)
    box(g, (0, y - 0.045, -0.12), (0.2, 0.012, 0.05), ice, 0.005)
    box(g, (0, y - 0.038, -0.235), (0.1, 0.012, 0.02), rims, 0.004)
    return g


def hacer_toldo(par, ancho, z, colores, ondas):
    """Toldo a rayas, con caída recta o de ondas. Devuelve el gemelo encendido."""
    n = 8
    w = ancho / n
    fondo, cae = 0.58, 0.24
    a = atan2(cae, fondo)
    g = group("Toldo", par, (0, -0.06, z))
    luz = group("Toldo encendido", g, (0, -0.006, 0.012))
    for capa, (grupo, tono) in enumerate(((g, colores), (luz, (lit(violet, 1.0), lit(ice, 0.9))))):
        for i in range(n):
            x, c = -ancho / 2 + w * (i + 0.5), tono[i % 2]
            box(grupo, (x, -fondo / 2, -cae / 2), (w * 0.985, fondo / cos(a), 0.035), c, 0.01, (a, 0, 0))
            box(grupo, (x, -fondo, -cae - 0.05), (w * 0.985, 0.03, 0.1), c, 0.01)
            if ondas:
                cyl(grupo, (x, -fondo, -cae - 0.1), w * 0.49, 0.03, c, 0.006, FRONT, n=28)
        if capa:
            for i in range(n + 1):
                ball(grupo, (-ancho / 2 + w * i, -fondo - 0.03, -cae - 0.01), 0.034, lit(CALIDA, 3.0), n=14)
    for s in (-1, 1):
        cyl(g, (s * (ancho / 2 - 0.02), -fondo / 2, -cae / 2 - 0.05), 0.014, fondo / cos(a), rims, 0.004,
            (a + pi / 2, 0, 0), n=12)
    cyl(g, (0, 0.02, 0.02), 0.035, ancho, brass(gold), 0.01, (0, pi / 2, 0), n=20)
    return luz


def estante(par, x, y, z, ancho, n, colores):
    """Balda con teléfonos pequeños de pie."""
    box(par, (x, y, z), (ancho, 0.14, 0.03), brass(gold), 0.008)
    for i in range(n):
        dx = (i - (n - 1) / 2) * ancho / n
        box(par, (x + dx, y - 0.01, z + 0.1), (0.1, 0.03, 0.17), CARA, 0.012, (deg(-8), 0, 0))
        box(par, (x + dx, y - 0.028, z + 0.103), (0.08, 0.012, 0.125), colores[i % len(colores)], 0.004,
            (deg(-8), 0, 0))


def hacer_tienda_1(escena):
    """La tienda de siempre, recta y celeste. Devuelve la puerta, las luces y la antena."""
    g = group("Tienda de siempre", escena, (*T1, 0), (0, 0, deg(T1_GIRO)))
    box(g, (0, -0.43, S + 0.02), (1.96, 1.02, 0.04), NIEBLA, 0.015)
    for i in range(7):
        box(g, (-0.84 + i * 0.28, -0.43, S + 0.042), (0.012, 0.98, 0.006), rims, 0.002)
    s0, alto = S + 0.04, 2.56
    # Pared con el vano de la puerta a la izquierda.
    for x0, x1, z0, z1 in ((-0.95, -0.82, s0, alto), (-0.28, 0.95, s0, alto), (-0.82, -0.28, 1.98, alto)):
        box(g, ((x0 + x1) / 2, 0, (z0 + z1) / 2), (x1 - x0, 0.1, z1 - z0), PORCELANA, 0.012)
    box(g, (-0.55, 0.26, 1.2), (0.62, 0.04, 1.62), CARA, 0.01)
    for s in (-1, 1):
        box(g, (-0.55 + s * 0.3, 0.14, 1.2), (0.03, 0.24, 1.62), CARA, 0.008)
        box(g, (-0.55 + s * 0.275, -0.055, 1.18), (0.05, 0.05, 1.6), CELESTE, 0.012)
        box(g, (s * 0.93, -0.2, 1.46), (0.06, 0.36, 2.14), PORCELANA, 0.015)
    box(g, (-0.55, -0.055, 1.985), (0.6, 0.05, 0.05), CELESTE, 0.012)
    box(g, (0.33, -0.056, 1.5), (1.1, 0.014, 1.0), CELESTE, 0.006)
    estante(g, 0.33, -0.12, 1.96, 0.9, 5, (ice, co))
    box(g, (0, 0.0, alto + 0.04), (2.0, 0.18, 0.09), CELESTE, 0.025)
    puerta = group("Puerta de cristal", g, (-0.8, -0.07, s0))
    box(puerta, (0.25, 0, 0.78), (0.48, 0.03, 1.52), CELESTE, 0.01)
    box(puerta, (0.25, -0.004, 0.84), (0.38, 0.03, 1.26), NIEBLA, 0.008)
    for k in range(2):
        box(puerta, (0.2 + k * 0.09, -0.022, 0.95), (0.025, 0.008, 0.7), ice, 0.003, (0, deg(14), 0))
    cyl(puerta, (0.43, -0.04, 0.8), 0.016, 0.3, brass(gold), 0.005, n=14)
    toldo_luz = hacer_toldo(g, 1.96, 2.5, (CELESTE, ice), False)
    enciende(toldo_luz)
    # Mostrador recto, con una ranura y su testigo.
    x, y = M1
    box(g, (x, y, s0 + 0.03), (1.12, 0.28, 0.06), CARA, 0.015)
    box(g, (x, y, (s0 + 0.06 + M1_Z) / 2), (1.18, 0.32, M1_Z - s0 - 0.06), PORCELANA, 0.035)
    for s in (-1, 1):  # la tapa deja el hueco de la ranura
        box(g, (x, y + s * 0.11, M1_Z - 0.02), (1.24, 0.13, 0.06), CELESTE, 0.015)
    box(g, (x, y, M1_Z - 0.006), (1.1, 0.085, 0.012), ink, 0.003)
    for i in range(3):
        box(g, (x - 0.38 + i * 0.38, y - 0.163, 0.7), (0.33, 0.016, 0.4), NIEBLA, 0.006)
        box(g, (x - 0.38 + i * 0.38, y - 0.172, 0.83), (0.16, 0.02, 0.03), brass(gold), 0.007)
    testigo = group("Tienda encendida", g)
    box(testigo, (x, y - 0.18, M1_Z - 0.02), (1.2, 0.02, 0.035), lit(co, 1.8), 0.006)
    for s in (-1, 1):
        box(testigo, (-0.55 + s * 0.275, -0.085, 1.18), (0.022, 0.014, 1.5), lit(co, 1.6), 0.004)
    # Antena con ondas sobre la cornisa.
    ant = group("Antena", g, (0.45, 0.0, alto + 0.08))
    cyl(ant, (0, 0, 0.03), 0.1, 0.06, CARA, 0.015, n=32)
    cyl(ant, (0, 0, 0.16), 0.028, 0.24, rims, 0.008, n=18)
    ball(ant, (0, 0, 0.3), 0.07, CELESTE)
    ondas = group("Ondas", ant, (0, 0, 0.3))
    ball(ondas, Z, 0.085, lit(co, 2.2))
    for r in (0.17, 0.27):
        for lado in (0, pi):
            ring(ondas, Z, r, 0.02, lit(co, 2.0), a0=lado - 0.7, a1=lado + 0.7, rot=FRONT)
    return puerta, (testigo, ondas), ant


def hacer_candado(par, x, dibujo):
    """Candado de frente en el escalón, con su entrada encima. Devuelve el arco y su gemelo encendido."""
    g = group("Candado", par, (x, ESCALON_Y - 0.17, 0.585))
    box(g, (0, 0, 0), (0.33, 0.07, 0.22), brass(gold), 0.03)
    box(g, (0, -0.036, 0), (0.27, 0.012, 0.16), CARA, 0.006)
    arco = group("Arco", g, (0, 0, 0.1))
    ring(arco, (0, 0, 0.03), 0.095, 0.024, brass(rims), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(arco, (s * 0.095, 0, 0), 0.024, 0.07, brass(rims), 0.006, n=16)

    def simbolo(p, y, color):
        if dibujo == "visto":
            visto(p, 0, y, -0.005, 0.42, color, 0.1, 0.014)
        else:
            for k, w in enumerate((0.17, 0.12, 0.17)):
                box(p, (-0.085 + w / 2, y, 0.045 - k * 0.045), (w, 0.014, 0.022), color, 0.004)

    simbolo(g, -0.046, ice)
    luz = group("Candado abierto", g, (0, -0.012, 0))
    box(luz, (0, 0, 0), (0.35, 0.075, 0.24), lit(mint, 1.7), 0.03)
    simbolo(luz, -0.046, CARA)
    ambar = group("Candado en espera", g, (0, -0.044, 0))
    marco(ambar, 0, 0, 0, 0.3, 0.19, 0.03, lit(amber, 2.0), 0.02)
    return arco, luz, ambar


def hacer_tienda_2(plat):
    """La tienda nueva, sobre la plataforma: pared, toldo de ondas, mostrador con ranura y los dos candados."""
    g = group("Tienda nueva", plat)
    alto = 2.6
    box(g, (0, -0.035, (SP + alto) / 2), (1.86, 0.07, alto - SP), PORCELANA, 0.012)
    box(g, (0, -0.076, 1.5), (1.7, 0.014, 1.5), LILA, 0.006)
    for i in range(6):
        box(g, (-0.7 + i * 0.28, -0.085, 1.5), (0.018, 0.008, 1.48), violet, 0.002)
    estante(g, 0.0, -0.15, 1.93, 1.5, 7, (violet, ice, co))
    estante(g, 0.52, -0.15, 1.56, 0.5, 3, (co, ice))
    for s in (-1, 1):
        box(g, (s * 0.9, -0.2, (SP + 2.3) / 2), (0.06, 0.3, 2.3 - SP), violet, 0.015)
    rotulo = group("Rótulo", g, (0, 0.0, alto))
    movil(rotulo, (0, 0, 0.2), 0.95, lit(violet, 1.2))
    toldo = hacer_toldo(g, 1.9, 2.5, (violet, ice), True)
    # Mostrador: cuerpo con la ranura y, delante, el escalón de los candados.
    x, y = M2
    w = 1.2
    box(g, (x, y, (SP + M2_Z - 0.04) / 2), (w, 0.34, M2_Z - SP - 0.04), PORCELANA, 0.03)
    for s in (-1, 1):
        box(g, (x, y + s * 0.145, M2_Z - 0.02), (w + 0.04, 0.07, 0.05), violet, 0.015)
        box(g, (x + s * (w / 2 - 0.025), y, M2_Z - 0.02), (0.07, 0.34, 0.05), violet, 0.015)
    box(g, (x, y, M2_Z - 0.03), (1.1, 0.24, 0.014), ink, 0.003)
    box(g, (x, ESCALON_Y, SP + 0.03), (w - 0.02, 0.28, 0.06), CARA, 0.015)
    box(g, (x, ESCALON_Y, (SP + ESCALON_Z) / 2 + 0.02), (w, 0.3, ESCALON_Z - SP - 0.04), PORCELANA, 0.03)
    box(g, (x, ESCALON_Y, ESCALON_Z - 0.012), (w + 0.04, 0.33, 0.035), LILA, 0.012)
    tornillos(g, ESCALON_Y - 0.152, [(x + s * 0.56, z) for s in (-1, 1) for z in (0.56, 0.78)])
    for cx, ancho in ((FICHA_X, 0.3), (HOJA_X, 0.48)):
        box(g, (cx, ESCALON_Y, ESCALON_Z + 0.008), (ancho + 0.06, 0.12, 0.02), brass(gold), 0.008)
        box(g, (cx, ESCALON_Y, ESCALON_Z + 0.014), (ancho, 0.05, 0.014), ink, 0.003)
    candados = [hacer_candado(g, FICHA_X, "visto"), hacer_candado(g, HOJA_X, "hoja")]
    # Trampilla: dos hojas largas con bisagra en los cantos; por dentro son menta.
    hojas = []
    for s in (-1, 1):
        t = group("Trampilla", g, (x, y + s * 0.165, M2_Z + 0.012))
        box(t, (0, -s * 0.08, 0), (1.07, 0.155, 0.026), MORADO, 0.008)
        for k in range(5):
            box(t, (-0.4 + k * 0.2, -s * 0.08, 0.014), (0.05, 0.13, 0.008), amber, 0.003, (0, 0, deg(s * 28)))
        box(t, (0, -s * 0.08, -0.015), (1.03, 0.13, 0.01), lit(mint, 1.8), 0.003)
        cyl(t, Z, 0.018, 1.08, brass(gold), 0.005, (0, pi / 2, 0), n=14)
        hojas.append(t)
    return toldo, candados, hojas, rotulo


def hacer_libro(par):
    """El libro de leyes de `pasaportes`, a menor escala y de frente: cuero, cantos y nervios de latón y una balanza.
    El origen es el centro de su base."""
    raiz = group("Libro de leyes", par)
    w, d, h = 1.25, 0.24, 0.98
    g = group("Libro", raiz, (0, d / 2 * LIBRO_K, 0), Z, LIBRO_K)
    box(g, (0.01, -d / 2, h / 2), (w - 0.06, d - 0.08, h - 0.07), MARFIL, 0.012)
    for k in range(5):  # cantos de las hojas
        box(g, (0.02, -0.055 - k * 0.033, h / 2), (w - 0.05, 0.006, h - 0.06), CUERO_2, 0.002)
    for y in (-0.02, -d + 0.02):
        box(g, (0, y, h / 2), (w, 0.04, h), CUERO, 0.016)
    box(g, (-w / 2 + 0.03, -d / 2, h / 2), (0.06, d, h), CUERO, 0.016)
    for z in (0.16, 0.38, 0.6, 0.82):
        box(g, (-w / 2 + 0.1, -d / 2, z), (0.22, d + 0.022, 0.045), brass(gold), 0.012)
    y = -d - 0.002
    for s in (-1, 1):
        box(g, (w / 2 - 0.075, y, h / 2 + s * (h / 2 - 0.075)), (0.16, 0.026, 0.16), brass(gold), 0.02)
    marco(g, 0.09, y, h / 2, w - 0.42, h - 0.22, 0.02, brass(gold), 0.016)
    b = group("Balanza", g, (0.09, -d - 0.012, h / 2 - 0.02))
    box(b, (0, 0, 0.02), (0.035, 0.026, 0.5), brass(gold), 0.008)
    box(b, (0, 0, -0.24), (0.26, 0.026, 0.045), brass(gold), 0.01)
    box(b, (0, 0, 0.21), (0.6, 0.026, 0.035), brass(gold), 0.01)
    ball(b, (0, 0, 0.29), (0.04, 0.02, 0.04), brass(gold), n=16)
    for s in (-1, 1):
        for q in (-1, 1):
            barra(b, (s * 0.28, 0.2), (s * 0.28 + q * 0.085, -0.02), 0, 0.012, 0.014, brass(gold))
        ring(b, (s * 0.28, 0, -0.02), 0.1, 0.018, brass(gold), a0=pi, a1=2 * pi, rot=FRONT)
        box(b, (s * 0.28, 0, -0.02), (0.22, 0.022, 0.026), brass(gold), 0.006)
    return raiz


def hacer_edificio(plat):
    """El edificio público, en la otra cara de la pared: columnas, frontón, puerta corredera y zócalo sin ranura."""
    g = group("Edificio público", plat, Z, (0, 0, pi))
    alto = 2.6
    box(g, (0, -0.035, (SP + alto) / 2), (1.86, 0.07, alto - SP), PIEDRA, 0.012)
    for i in range(5):  # hiladas de piedra
        box(g, (0, -0.072, 0.72 + i * 0.3), (1.86, 0.006, 0.014), PIEDRA_2, 0.002)
    box(g, (0, -0.02, alto + 0.02), (1.94, 0.14, 0.08), CELESTE, 0.02)
    box(g, (0, -0.31, SP + 0.03), (1.9, 0.6, 0.06), PIEDRA_2, 0.015)
    box(g, (0, -0.3, SP + 0.085), (1.84, 0.56, 0.05), PIEDRA, 0.012)
    # Fachada adelantada, con un hueco hondo para el libro.
    z0, zp, yf = SP + 0.11, 1.68, -0.335
    zc, hp = (z0 + zp) / 2, zp - z0
    for s in (-1, 1):
        box(g, (s * 0.66, yf, (z0 + 1.76) / 2), (0.5, 0.05, 1.76 - z0), PIEDRA, 0.01)
        box(g, (s * 0.885, -0.19, (z0 + 1.76) / 2), (0.05, 0.28, 1.76 - z0), PIEDRA, 0.01)
        for i in range(4):
            box(g, (s * 0.66, yf - 0.026, 0.8 + i * 0.26), (0.48, 0.006, 0.012), PIEDRA_2, 0.002)
        for x in (0.57, 0.84):
            cyl(g, (s * x, -0.49, 1.14), 0.07, 1.14, PORCELANA, 0.01, n=28, top=0.058)
            for z in (0.58, 1.72):
                box(g, (s * x, -0.49, z), (0.17, 0.17, 0.06), PIEDRA_2, 0.012)
        box(g, (s * 0.71, yf - 0.03, 1.3), (0.15, 0.02, 0.5), PANTALLA, 0.008)
        box(g, (s * 0.44, yf - 0.03, zc), (0.06, 0.06, hp + 0.04), PIEDRA_2, 0.012)
    box(g, (0, yf, 1.72), (0.86, 0.05, 0.08), PIEDRA, 0.008)
    box(g, (0, yf - 0.03, zp + 0.02), (0.94, 0.06, 0.06), PIEDRA_2, 0.012)
    box(g, (0, -0.33, 1.82), (1.9, 0.56, 0.14), PORCELANA, 0.02)
    box(g, (0, -0.612, 1.82), (1.8, 0.012, 0.05), CELESTE, 0.005)
    # Frontón: relleno en escalones, dos aguas celestes y un medallón.
    for k in range(5):
        box(g, (0, -0.33, 1.925 + k * 0.066), (1.6 - k * 0.34, 0.5, 0.07), PIEDRA if k % 2 else PORCELANA, 0.008)
    a = atan2(0.42, 0.98)
    for s in (-1, 1):
        box(g, (s * 0.49, -0.34, 2.11), (1.09, 0.62, 0.055), CELESTE, 0.018, (0, s * a, 0))
    cyl(g, (0, -0.6, 2.06), 0.12, 0.04, brass(gold), 0.01, FRONT, n=36)
    cyl(g, (0, -0.625, 2.06), 0.085, 0.02, CARA, 0.005, FRONT, n=32)
    # Fondo del hueco y dos hojas correderas que se esconden detrás de la fachada.
    box(g, (0, -0.076, zc), (0.86, 0.014, hp), ink, 0.004)
    luz = group("Puerta encendida", g, (0, -0.086, zc))
    box(luz, Z, (0.84, 0.012, hp - 0.02), lit(CALIDA, 1.7), 0.004)
    hojas = []
    for s in (-1, 1):
        h = group("Hoja de la puerta", g, (s * 0.205, -0.287, z0))
        box(h, (0, 0, hp / 2), (0.41, 0.03, hp - 0.02), CELESTE, 0.01)
        for z in (0.3, 0.82):
            box(h, (0, -0.016, z), (0.27, 0.012, 0.4), CARA, 0.005)
            box(h, (0, -0.02, z), (0.2, 0.012, 0.32), CELESTE, 0.005)
        ball(h, (-s * 0.165, -0.03, 0.56), 0.03, brass(gold), n=14)
        hojas.append(h)
    # Peana y libro, dentro del hueco.
    carro = group("Peana del libro", g)
    box(carro, (0, LIBRO_Y, (z0 + 0.9) / 2), (0.44, 0.12, 0.9 - z0), PIEDRA_2, 0.015)
    box(carro, (0, LIBRO_Y, 0.9), (0.8, 0.17, 0.04), brass(gold), 0.01)
    libro = hacer_libro(carro)
    halo = group("Halo del libro", carro, (0, LIBRO_Y + 0.05, 1.245))
    marco(halo, 0, 0, 0, 0.76, 0.68, 0.04, lit(CALIDA, 2.6), 0.03)
    # Zócalo: las medidas del mostrador de la tienda, sin ranura.
    box(g, (-0.1, ESCALON_Y, SP + 0.03), (1.36, 0.28, 0.06), PIEDRA_2, 0.015)
    box(g, (-0.1, ESCALON_Y, (SP + ESCALON_Z) / 2 + 0.02), (1.32, 0.3, ESCALON_Z - SP - 0.04), PIEDRA, 0.03)
    box(g, (-0.1, ESCALON_Y, ESCALON_Z - 0.02), (1.38, 0.33, 0.04), PORCELANA, 0.012)
    for x in (-0.43, 0.23):
        box(g, (x, ESCALON_Y - 0.15, 0.65), (0.012, 0.01, 0.32), PIEDRA_2, 0.002)
    no = group("Ranura que no existe", g, (ZOCALO[0], ESCALON_Y - 0.168, 0.7))
    for k in range(6):  # contorno a trazos
        for s in (-1, 1):
            box(no, (-0.45 + k * 0.18, 0, s * 0.085), (0.11, 0.024, 0.034), lit(coral, 2.2), 0.008)
    for s in (-1, 1):
        box(no, (s * 0.54, 0, 0), (0.034, 0.024, 0.1), lit(coral, 2.2), 0.008)
    bandera = group("Bandera", g, (0.62, -0.02, alto))
    cyl(bandera, (0, 0, 0.16), 0.02, 0.72, brass(gold), 0.005, n=16)
    ball(bandera, (0, 0, 0.53), 0.035, brass(gold), n=14)
    tela = group("Tela", bandera, (0.02, 0, 0.37))
    box(tela, (0.17, 0, 0), (0.34, 0.024, 0.24), violet, 0.006)
    cyl(tela, (0.17, 0, 0), 0.07, 0.034, amber, 0.005, FRONT, n=24)
    return hojas, luz, carro, libro, halo, no, bandera, tela


def hacer_tarjeta(escena):
    """La tarjeta: violeta, con una esquina cortada, chip y una fila de siete cuentas de colores (el número)."""
    g = group("Tarjeta", escena)
    c = 0.16  # esquina
    for y, d, k, color in ((0, 0.055, 1.0, violet), (-0.03, 0.012, 0.9, PORCELANA)):
        w, h = TW * k if k == 1 else TW - 0.08, TH if k == 1 else TH - 0.08
        box(g, (0, y, -c / 2), (w, d, h - c), color, 0.012)
        box(g, (-c / 2, y, h / 2 - c), (w - c, d, 2 * c), color, 0.012)
        box(g, (w / 2 - c, y, h / 2 - c), (c * sqrt(2), d, c * sqrt(2)), color, 0.006, (0, deg(45), 0))
    box(g, (-0.015, -0.04, 0.12), (0.93, 0.018, 0.19), CARA, 0.008)
    for i, color in enumerate(CUENTAS):
        ball(g, (-0.405 + i * 0.13, -0.062, 0.12), (0.058, 0.04, 0.058), lit(color, 0.9))
    box(g, (-0.28, -0.042, -0.14), (0.24, 0.02, 0.2), brass(gold), 0.02)
    for x in (-0.06, 0.06):
        box(g, (-0.28 + x, -0.054, -0.14), (0.01, 0.006, 0.18), CARA, 0.002)
    for z in (-0.04, 0.04):
        box(g, (-0.28, -0.054, -0.14 + z), (0.22, 0.006, 0.01), CARA, 0.002)
    for k in range(4):  # cobertura
        box(g, (0.14 + k * 0.075, -0.042, -0.21 + k * 0.025), (0.045, 0.016, 0.06 + k * 0.05), violet, 0.006)
    box(g, (0, 0.03, 0.12), (0.9, 0.012, 0.16), CARA, 0.006)  # banda del dorso
    return g


def hacer_contrato(par, w, h):
    """Contrato de frente: cabecera violeta, renglones, sello y firma. El origen es su centro."""
    g = group("Contrato", par)
    box(g, Z, (w, 0.016, h), PORCELANA, 0.006)
    box(g, (0, -0.01, h * 0.41), (w * 0.94, 0.01, h * 0.13), violet, 0.004)
    movil(g, (-w * 0.36, -0.004, h * 0.41), w * 0.22, ice)
    for i, a in enumerate((0.8, 0.66, 0.8, 0.52)):
        box(g, (-w * 0.4 + w * a / 2, -0.01, h * (0.25 - i * 0.09)), (w * a, 0.008, h * 0.04), rims, 0.003)
    ring(g, (w * 0.28, -0.012, -h * 0.32), w * 0.12, w * 0.028, MORADO, rot=FRONT)
    firma = [(-0.4, -0.3), (-0.3, -0.2), (-0.26, -0.38), (-0.14, -0.22), (-0.1, -0.36), (0.02, -0.26), (0.1, -0.31)]
    for a, b in zip(firma, firma[1:]):
        barra(g, (a[0] * w, a[1] * h), (b[0] * w, b[1] * h), -0.012, w * 0.035, 0.01, CARA)
    box(g, (-w * 0.15, -0.01, -h * 0.42), (w * 0.56, 0.008, h * 0.014), rims, 0.002)
    return g


def hacer_atril(escena):
    """El contrato que firmó, en grande, en un atril entre las dos tiendas. Devuelve el contrato y su luz."""
    g = group("Atril", escena, (*ATRIL, S))
    cyl(g, (0, 0, 0.025), 0.24, 0.05, CARA, 0.015, n=40)
    cyl(g, (0, 0, 0.45), 0.032, 0.86, brass(gold), 0.008, n=20)
    tabla = group("Tabla", g, (0, -0.02, 1.27), (deg(-10), 0, 0))
    box(tabla, (0, 0.03, 0), (0.68, 0.04, 0.88), CARA, 0.02)
    box(tabla, (0, -0.02, -0.43), (0.7, 0.09, 0.035), brass(gold), 0.01)
    c = hacer_contrato(tabla, 0.6, 0.78)
    luz = group("Contrato encendido", tabla, (0, -0.012, 0.005))
    marco(luz, 0, 0, 0, 0.64, 0.82, 0.05, lit(mint, 2.2), 0.05)
    return c, luz


def hacer_contexto(escena):
    """Baldosas entre las dos tiendas, una planta y un cartel de caballete."""
    for x, y in ((-1.95, -1.3), (-1.5, -1.42), (-1.02, -1.45), (-0.55, -1.42), (-0.2, -1.05), (-0.14, -0.6)):
        cyl(escena, (x, y, S + 0.01), 0.17, 0.026, NIEBLA, 0.008, n=36)
    x, y = 0.2, -1.85
    cyl(escena, (x, y, S + 0.15), 0.15, 0.3, MORADO, 0.025, n=44, top=0.2)
    cyl(escena, (x, y, S + 0.29), 0.215, 0.05, violet, 0.016, n=44)
    cyl(escena, (x, y, S + 0.32), 0.17, 0.02, "#5a3d2b", 0.005, n=36)
    planta = group("Planta", escena, (x, y, S + 0.32))
    for i in range(9):
        h = group("Hoja verde", planta, Z, (deg((30, 16)[i % 2] if i else 0), 0, 2 * pi * i / 8))
        ball(h, (0, 0, 0.17), (0.055, 0.026, 0.19), (HOJA, "#257a6b")[i % 2])
    cartel = group("Cartel", escena, (1.9, -1.32, S), (0, 0, deg(-16)))
    for s in (-1, 1):
        t = group("Tablero", cartel, (0, 0, 0.62), (deg(s * 13), 0, 0))
        box(t, (0, 0, -0.31), (0.46, 0.035, 0.62), CARA, 0.015)
        if s < 0:
            box(t, (0, -0.02, -0.28), (0.38, 0.014, 0.46), PORCELANA, 0.008)
            movil(t, (-0.08, -0.028, -0.26), 0.62, violet)
            visto(t, 0.1, -0.034, -0.36, 0.42, OSCURO, 0.1)
    cyl(cartel, (0, 0, 0.62), 0.022, 0.48, brass(gold), 0.006, (0, pi / 2, 0), n=16)
    return planta, cartel


# Gestos ----------------------------------------------------------------------------------------------

ABAJO, PEGADA, CADERA = (0.29, -0.1, 0.47), (0.25, -0.1, 0.46), (0.3, -0.1, 0.58)
FICHA_R = 0.19
FICHA_DENTRO = ESCALON_Z + 0.1


def anima_cliente(escena):
    """El cliente, su tarjeta y la ficha de consentimiento."""
    p = Persona(escena, "Cliente", "#e0a030", "#3a2418", "#c98a62")
    ball(p.cabeza, (0, 0.02, 0.33), (0.17, 0.15, 0.08), "#3a2418")  # tupé
    sale, junto_1, pasa, junto_2 = en_t1(-0.55, 0.02)[:2], en_t1(-0.5, -1.05)[:2], (-0.5, -1.02), en_p(-1.2, -0.92)[:2]
    aparte = suma(junto_2, (-0.2, -0.42))
    m1, m2 = en_t1(M1[0], M1[1], 1.3), en_p(M2[0], M2[1], 1.3)
    hoja, edif = (ATRIL[0], ATRIL[1], 1.7), en_p(0, -0.3, 1.5)
    frente, llano = (0.2, -6.0, 1.6), en_p(0, ESCALON_Y, 0.9)
    p.anda(
        sitio=por_accion(
            [(2, sale), (4, en_t1(-0.57, -0.38)[:2], "a"), (6, en_t1(-0.62, -0.82)[:2], "l"), (9, junto_1, "d"),
             (27, junto_1), (32, pasa), (39, pasa), (43, junto_2)],
            junto_2,
            [(118, junto_2), (122, aparte)],
        ),
        giro=por_accion(
            [(1, 6), (5, 2), (9, 130), (19, 130), (23, 74), (27, 74), (30, 84), (34, 66), (39, 66), (42, 84), (44, 72)],
            [(51, 72), (62, 72), (65, 62), (68, 76), (74, 72)],
            [(91, 72), (95, 72), (99, 74), (104, 74), (107, 74), (118, 74), (122, 16)],
        ),
        inclina=por_accion(
            [(1, 0), (2, -5), (4, 7), (8, 5), (10, 0), (14, 0), (16, 13), (19, -9, "d"), (21, -5), (23, 4), (25, 0),
             (27, 0), (28, -4), (30, 7), (33, -3), (35, 0), (39, 0), (40, -4), (42, 9), (45, 17, "a"), (47, 14)],
            [(51, 10), (54, 4), (56, 15, "a"), (59, 12), (63, 12), (65, 4), (68, 18, "a"), (70, 12), (73, 17), (75, 14),
             (77, 14), (79, 8), (84, 8), (86, 16, "a"), (87, 14)],
            [(91, 14), (93, 6), (95, -6), (98, 0), (104, 0), (106, 4), (108, 16, "a"), (110, 6), (112, 15, "a"),
             (114, 14), (118, 14), (120, 2), (122, -5), (125, 0)],
        ),
        mira=por_accion(
            [(1, frente), (4, frente), (8, m1), (27, m1), (28, frente), (31, (0.6, -2.0, 1.5)), (33, hoja), (38, hoja),
             (41, m2)],
            [(51, m2), (62, m2), (65, en_p(FICHA_X, ESCALON_Y, 1.0)), (70, m2), (77, m2), (81, en_p(0.2, -0.8, 1.2)),
             (84, m2)],
            [(91, m2), (96, edif), (104, edif), (106, llano), (116, llano), (120, edif), (123, edif), (126, frente)],
        ),
        paso=por_accion(
            [(2, 0), (4, 22), (6, -22), (8, 16), (9, 0), (27, 0), (28, 20), (30, -22), (32, 0), (39, 0), (40, 24),
             (42, -22), (43, 0)],
            0,
            [(118, 0), (119, 16), (121, -16), (122, 0)],
        ),
        salta=por_accion([(19, 0), (20, 0.05, "d"), (21, 0, "a"), (45, 0), (46, 0.05, "d"), (47, 0, "a")], 0,
                         [(107, 0), (108, 0.0), (109, 0.04, "d"), (110, 0, "a")]),
    )

    carta = hacer_tarjeta(escena)
    graba(carta, "location", lambda f: tarjeta(p, f)[0])
    graba(carta, "rotation_euler", lambda f: tarjeta(p, f)[1])

    # Dónde agarra cada mano la tarjeta (x, y, z de la tarjeta). Por el canto, tan abajo como deja el mostrador.
    hombro, pecho = (0.34, -0.03, -TH / 2 - 0.03), (TW / 2 + 0.01, -0.02, 0.0)

    def canto(f, y, sube):
        tapa = M1_Z if f <= 30 else M2_Z if f <= 100 else ESCALON_Z
        return (-TW / 2 - 0.03, y, max(-0.22, min(0.12, tapa + 0.08 - tarjeta(p, f)[0][2])) + sube)

    al_hombro = por_accion([(19, 0), (23, 1), (39, 1), (43, 0)], 0, [(93, 0), (97, 1), (104, 1), (106, 0)])
    al_pecho = por_accion(0, 0, [(118, 0), (122, 1)])

    def cerca(f):
        return mezcla(canto(f, -0.02, 0), (-pecho[0], *pecho[1:]), al_pecho(f))

    def lejos(f):
        return mezcla(mezcla(canto(f, 0.02, 0.1), hombro, al_hombro(f)), pecho, al_pecho(f))

    # La ficha del visto: en la mano, dentro de su candado y otra vez en la mano.
    f_dentro = en_p(FICHA_X, ESCALON_Y, FICHA_DENTRO)
    f_alta = suma(f_dentro, (0, 0, 0.36))
    viaje = por_accion(0, [(63, 0), (65, 0.45), (67, 0.75), (68, 1, "a"), (77, 1), (79, 0.5), (81, 0)], 0)

    def ficha(f):
        mano = p.punto((-0.42, -0.2, 0.62), f)
        t = viaje(f)
        if t >= 0.75:
            return mezcla(f_alta, f_dentro, (t - 0.75) * 4)
        return suma(mezcla(mano, f_alta, t / 0.75), (0, 0, 0.1 * 4 * t / 0.75 * (1 - t / 0.75)))

    disco = group("Ficha del visto", escena, Z, (0, 0, deg(P_GIRO)))
    cyl(disco, Z, FICHA_R, 0.05, brass(gold), 0.012, FRONT, n=44)
    cyl(disco, (0, 0, 0), FICHA_R - 0.025, 0.062, ice, 0.008, FRONT, n=40)
    visto(disco, 0, -0.034, 0, 0.62, CARA, 0.11, 0.016)
    visto(disco, 0, 0.034, 0, 0.62, CARA, 0.11, 0.016)
    graba(disco, "location", ficha)
    enciende(disco, (51, 90, False))

    def en_ficha(f):
        return suma(ficha(f), gira((-FICHA_R * 0.82, -0.02, FICHA_R * 0.55), (0, 0, deg(P_GIRO))))

    toca_cerca = por_accion([(13, 0), (15, 1), (20, 1), (22, 0)], 1,
                            [(104, 0), (106, 1)])
    p.mano(
        0,
        por_accion(
            [(1, PEGADA), (3, suma(PEGADA, (0, -0.16, 0.05))), (5, suma(PEGADA, (0, 0.12, 0.05))),
             (7, suma(PEGADA, (0, -0.14, 0.05))), (9, ABAJO), (27, ABAJO), (29, suma(ABAJO, (0, 0.16, 0.05))),
             (31, suma(ABAJO, (0, -0.12, 0.1))), (34, (0.36, -0.36, 1.04), "d"), (36, (0.36, -0.34, 0.98)),
             (38, (0.36, -0.34, 0.98)), (41, ABAJO), (45, ABAJO), (47, CADERA)],
            CADERA,
            [(91, (0.42, -0.2, 0.62)), (94, ABAJO), (97, (0.4, -0.3, 0.92)), (101, ABAJO)],
        ),
        por_accion(en_tarjeta(p, cerca), en_ficha, en_tarjeta(p, cerca)),
        toca_cerca,
    )
    p.mano(
        1,
        por_accion(
            [(1, PEGADA), (3, suma(PEGADA, (0, 0.12, 0.05))), (5, suma(PEGADA, (0, -0.16, 0.05))),
             (7, suma(PEGADA, (0, 0.12, 0.05))), (9, ABAJO)],
            ABAJO, ABAJO,
        ),
        en_tarjeta(p, lejos),
        por_accion([(13, 0), (15, 1)], 1, 1),
    )


def anima_dependientas(escena, plat):
    """Quien atiende cada tienda. La segunda vive en la plataforma y trae el contrato a su candado."""
    g = group("Sitio de la primera", escena, (*T1, 0), (0, 0, deg(T1_GIRO)))
    a = Persona(g, "Dependienta de siempre", "#3f86cf", "#8a4b2a", "#e0ab86", S + 0.04)
    for s in (-1, 1):
        ball(a.cabeza, (s * 0.17, 0.05, 0.1), (0.07, 0.11, 0.15), "#8a4b2a")
    puerta, carta, lejos, frente = (-0.55, -0.5, 1.5), (M1[0], -0.8, 1.45), (2.2, -1.5, 1.5), (0.6, -4, 1.6)
    sale = (-1.2, -1.6, 1.6)
    a.anda(
        sitio=lambda f: (0.36, -0.34),
        giro=por_accion([(1, -12), (3, -22), (9, -14), (13, -14), (19, 0), (24, 8), (28, 8), (34, 14)], 14, 14),
        inclina=por_accion([(14, 0), (17, 6), (20, -7), (23, 0), (39, 0), (43, 5), (46, 5)], 0, 0),
        mira=por_accion([(1, frente), (3, puerta), (9, carta), (17, carta), (21, sale), (27, sale), (34, lejos)],
                        lejos, lejos),
    )
    apoyada, saluda, agita = (0.28, -0.17, 0.71), (0.42, -0.22, 1.16), (0.33, -0.22, 1.14)
    a.mano(0, lambda f: apoyada)
    a.mano(1, por_accion(
        [(1, apoyada), (19, apoyada), (23, saluda, "d"), (24, agita), (25, saluda), (28, saluda), (30, agita),
         (32, saluda), (35, apoyada)], apoyada, apoyada))

    b = Persona(plat, "Dependienta nueva", "#6c4fd0", "#2b2230", "#a86a48", SP)
    ball(b.cabeza, (0, 0.19, 0.24), 0.12, "#2b2230")  # moño
    ring(b.cabeza, (0, 0.14, 0.23), 0.1, 0.018, amber, rot=(deg(70), 0, 0))
    cliente, ranura, hueco = (-1.4, -0.9, 1.6), (M2[0] + 0.2, M2[1], 1.2), (HOJA_X, ESCALON_Y, 0.95)
    b.anda(
        sitio=lambda f: (0.71, -0.66),
        giro=por_accion(
            [(1, 0), (14, 0), (20, -26), (39, -26), (44, -40), (46, -12)],
            [(51, -16), (56, -26), (59, -20), (68, -20), (72, -32), (77, -32), (79, -8), (82, -48, "a"), (87, -40)],
            [(91, -40), (95, -20), (100, 0)],
        ),
        inclina=por_accion(
            [(43, 0), (45, 6), (47, -7, "d")],
            [(51, 0), (54, 0), (57, -6), (60, 0), (77, 0), (79, -6), (82, 13, "a"), (84, 8), (87, 4)],
            [(91, 4), (95, 0)],
        ),
        mira=por_accion(
            [(1, frente), (14, frente), (20, (-2.6, -0.6, 1.6)), (27, (-2.6, -0.6, 1.6)), (34, (-2.0, -1.0, 1.6)),
             (39, (-2.0, -1.0, 1.6)), (42, cliente), (44, ranura), (46, cliente)],
            [(51, ranura), (66, ranura), (69, (FICHA_X, ESCALON_Y, 1.0)), (73, ranura), (78, ranura), (80, hueco),
             (84, hueco), (86, ranura)],
            [(91, ranura), (96, frente)],
        ),
        salta=por_accion([(45, 0), (46, 0.1, "d"), (47, 0, "a")], 0, 0),
    )
    # La hoja pequeña del contrato: en sus manos y, en 82, dentro del candado. Luego gira con la plataforma.
    h = hacer_contrato(plat, 0.42, 0.56)
    dentro = (HOJA_X, ESCALON_Y, ESCALON_Z - 0.1 + 0.28)
    mete = por_accion(0, [(77, 0), (79, -0.12), (81, 0.8), (82, 1, "a")], 1)

    def hoja(f):
        t = mete(f)
        mano = b.punto((-0.06, -0.34, 0.8), f)
        alta = suma(dentro, (0, 0, 0.34))
        if t > 0.8:
            return mezcla(alta, dentro, (t - 0.8) * 5), 0.0
        u = t / 0.8
        return suma(mezcla(mano, alta, u), (0, -0.05, 0.12 * 4 * u * (1 - u) if u > 0 else 0)), mezcla(-6.0, 0.0, u)

    graba(h, "location", lambda f: hoja(f)[0])
    graba(h, "rotation_euler", lambda f: (0, 0, deg(hoja(f)[1])))
    enciende(h, (51, 130, False))

    def agarre(x, z):
        return lambda f: suma(hoja(f)[0], gira((x, -0.015, z), (0, 0, deg(hoja(f)[1]))))

    abre, reposo = (0.38, -0.16, 1.16), (0.23, -0.2, 0.6)
    fiesta = [(1, reposo), (43, reposo), (45, (0.23, -0.22, 0.52)), (47, abre, "d")]
    sube = curva((79, -0.12), (82, 0.21))
    canto_x = curva((79, -0.2), (81, 0.2, "l"))
    b.mano(0, por_accion(fiesta, reposo, reposo), lambda f: agarre(canto_x(f), sube(f))(f),
           por_accion(0, 1, [(91, 1), (94, 0)]))
    b.mano(1, por_accion(fiesta, reposo, reposo), agarre(0.21, -0.12), por_accion(0, [(51, 1), (77, 1), (79, 0)], 0))


def anima_mostrador(candados, hojas):
    """Los dos candados y la trampilla. Cada candado la abre por su cuenta."""
    sacude = temblor((56, 11))
    abiertos = (por_accion(0, [(67, 0), (69, 1.2, "d"), (70, 1), (77, 1), (79, 0, "a")], 0),
                por_accion([(31, 0), (33, 1.2, "d"), (34, 1)], [(81, 0), (83, 1.2, "d"), (84, 1)], 1))
    luces = (((68, 77, True),), ((32, 50, True), (82, 90, True), (91, 130, False)))
    esperas = (((56, 67, True),), ((56, 81, True),))
    for i, (arco, luz, ambar) in enumerate(candados):
        graba(arco, "location", lambda f, i=i: (0, 0, 0.1 + 0.055 * abiertos[i](f)))
        graba(arco, "rotation_euler", lambda f, i=i: (0, deg(sacude(f) + 24 * abiertos[i](f)), 0))
        enciende(luz, *luces[i])
        enciende(ambar, *esperas[i])
    abre = por_accion([(32, 0), (33, -0.02), (35, 1.06, "a"), (36, 1)],
                      [(68, 0), (69, 0.0), (71, 1.06, "a"), (72, 1), (79, 1), (81, 0, "a"), (82, 0), (84, 1.06, "a"),
                       (85, 1)],
                      [(93, 1), (95, 0, "a")])
    for s, t in zip((-1, 1), hojas):  # la de delante cuelga del canto; la de detrás queda de pie
        tope = 255 if s < 0 else -112
        graba(t, "rotation_euler", lambda f, tope=tope: (deg(tope * abre(f)), 0, 0))


def anima_edificio(partes):
    hojas, luz, carro, libro, halo, no, bandera, tela = partes
    golpe = temblor((108, 4), (111, 5))
    abre = curva((117, 0), (118, 0.0), (121, 0.44, "a"), (122, 0.4), (123, 0.42))
    for s, h in zip((-1, 1), hojas):  # los golpes en el zócalo hacen temblar la puerta
        graba(h, "location", lambda f, s=s: (s * (0.205 + abre(f) + max(0, 0.008 * golpe(f))), -0.287, SP + 0.11))
    enciende(luz, (119, 130, False))
    enciende(halo, (122, 130, True))
    sale = curva((119, 0), (121, 0.02), (124, -0.24, "d"), (125, -0.21))
    graba(carro, "location", lambda f: (0, sale(f), 0))
    bota = curva((122, 0), (124, 0.07, "d"), (125, 0, "a"))
    graba(libro, "location", lambda f: (0, LIBRO_Y, 0.92 + bota(f)))
    enciende(no, (108, 108, False), (110, 110, False), (112, 130, False))
    iza = curva((1, -0.72), (97, -0.72), (101, 0.04, "d"), (102, 0))
    graba(bandera, "location", lambda f: (0.62, -0.02, 2.6 + iza(f)))
    graba(tela, "rotation_euler", lambda f: (0, 0, deg(temblor((98, 22), (120, 14))(f))))


def build(parent, cfg):
    base(parent, 3.1, accent=violet)
    escena = group("Escena", parent, gira((0, AVANZA, S * (1 - K)), (0, 0, deg(GIRO))), (0, 0, deg(GIRO)), K)
    puerta, luces, antena = hacer_tienda_1(escena)
    entorna = curva((1, 66), (3, 100, "d"), (6, 100), (9, 18), (11, 24))
    graba(puerta, "rotation_euler", lambda f: (0, 0, -deg(entorna(f))))
    for k, luz in enumerate(luces):  # al irse el cliente, la primera tienda se apaga
        enciende(luz, (1, 18 + k, False), (20 + k, 20 + k, False))
    mece = temblor((19, 12))
    graba(antena, "rotation_euler", lambda f: (0, deg(mece(f)), 0))

    contrato, aro = hacer_atril(escena)
    bota = curva((30, 0), (32, 0.12, "d"), (34, 0, "a"))
    graba(contrato, "location", lambda f: (0, -0.004 - 0.2 * bota(f), bota(f)))
    enciende(contrato, (1, 50, False))
    enciende(aro, (32, 50, True))

    # La plataforma: peana fija con rodillos y disco que gira con la tienda a un lado y el edificio al otro.
    cyl(escena, (*P, S + 0.015), P_R - 0.06, 0.03, ink, 0.008, n=96)
    plat = group("Plataforma", escena, (*P, 0))
    graba(plat, "rotation_euler", lambda f: (0, 0, deg(giro_p(f))))
    cyl(plat, (0, 0, S + 0.055), P_R, 0.07, MORADO, 0.02, n=96)
    ring(plat, (0, 0, S + 0.085), P_R - 0.05, 0.012, brass(gold))
    for k in range(24):
        a = 2 * pi * k / 24
        r = P_R - 0.002
        box(plat, (r * cos(a), r * sin(a), S + 0.055), (0.02, 0.06, 0.04), LILA, 0.006, (0, 0, a))
    toldo, candados, hojas, rotulo = hacer_tienda_2(plat)
    enciende(toldo, (45, 50, True), (51, 94, False))
    baja = curva((1, 0), (44, 0), (46, 0.12, "d"), (47, 0, "a"), (91, 0), (95, -0.5, "a"))
    graba(rotulo, "location", lambda f: (0, 0, 2.6 + baja(f)))
    anima_mostrador(candados, hojas)
    anima_edificio(hacer_edificio(plat))
    anima_cliente(escena)
    anima_dependientas(escena, plat)
    planta, cartel = hacer_contexto(escena)
    aire = temblor((20, 5), (43, 6), (96, 12), (98, -7), (108, 5), (110, 6))
    graba(planta, "rotation_euler", lambda f: (deg(0.4 * aire(f)), deg(aire(f)), 0))
    tiembla = temblor((97, 5), (111, 3))
    graba(cartel, "rotation_euler", lambda f: (0, 0, deg(-16 + tiembla(f))))
    return dict(ACCIONES)
