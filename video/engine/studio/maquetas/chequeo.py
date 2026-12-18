"""El chequeo médico en porcelana (analogía, «imagen · no es el Consorcio»).

Al fondo, un calendario de pared gigante en su soporte: cabecera violeta, anillas de latón, cuadrícula de días y
hojas que se doblan de abajo arriba y pasan por encima de las anillas. Delante, la consulta: camilla con ruedas,
monitor de pulso, quien atiende (bata blanca y fonendoscopio) y el paciente de chaqueta cian.

- `cita`: pasan dos hojas, un aro ámbar cae en un día lejano y rebota; la bata lo señala y el paciente asiente.
- `operacion`: (corte) la camilla entra rodando con el paciente tumbado, la bata se acerca, el monitor late y el
  aro salta del día lejano a uno anterior.
- `reinicia`: (corte) el paciente está de pie y vendado; el aro ámbar se suelta y cae, las hojas vuelven, y un aro
  menta se coloca en el primer día. El paciente levanta un brazo.

La escena se escribe en ejes de cámara (x a la derecha de la pantalla, y hacia el fondo) dentro de un grupo girado.
Las hojas son lamas rígidas que siguen una curva; todo el movimiento son transformaciones con clave.
"""

from math import atan2, cos, degrees, exp, hypot, pi, radians as deg, sin
from props import (Z, amber, ball, base, box, brass, co, cyl, group, ice, ink, line, lit, mint, move, ring, rims, spin,
    violet, zoom)
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA

CAMERA = (7.0, 1.05, -26, 22)
ACCIONES = dict(cita=[1, 50], operacion=[51, 100], reinicia=[101, 150])
# ETAPAS: primera y última pose de cada una. La última es un reposo limpio, donde el montaje puede esperar a la voz.
#   cita       1-17  pasan dos hojas (quieto desde la 15) · 18-32 el aro ámbar cae en el día lejano (toca en la 25,
#              quieto desde la 31) · 33-50 la bata lo señala y el paciente asiente (quieto desde la 46)
#   operacion  51-67 la camilla entra y frena (quieto en la 67) · 68-82 la bata se acerca y el monitor late (quieto
#              desde la 80) · 83-100 el aro salta al día anterior (toca en la 92, quieto desde la 97)
#   reinicia   101-118 el aro ámbar se suelta, rueda y se tumba (quieto desde la 117) · 119-135 vuelven las dos hojas
#              (quieto desde la 134) · 136-150 se coloca el aro menta (toca en la 142) y sube el brazo (quieto
#              desde la 147)
ETAPAS = ((1, 17), (18, 32), (33, 50), (51, 67), (68, 82), (83, 100), (101, 118), (119, 135), (136, 150))
# Desde qué pose está en su sitio el aro en el día lejano, la mano que señala, el aro en el día anterior y el aro menta.
LATE_ANCHORS = {"lejano": 25, "cita": 43, "operacion": 92, "reinicia": 142}

# Coordenadas del mundo (maqueta en el origen, escala 1). calendario: la cabecera. lejano: el día del aro ámbar, de la
# pose 25 a la 85. paciente: su cabeza, sentado (1-50) o de pie (101-150); tumbado (51-100) no está ahí. cita: la mano
# que señala (43-50). operacion: el día anterior (92-103). reinicia: el primer día (142-150). foco: el centro.
ANCHORS = {
    "calendario": (0.605, 1.2403, 3.055),
    "lejano": (1.3994, 0.9074, 1.33),
    "paciente": (-2.0544, -1.2522, 1.9424),
    "cita": (0.5948, -1.0701, 1.8055),
    "operacion": (0.6264, 1.2844, 2.23),
    "reinicia": (-0.533, 1.8499, 2.53),
    "foco": (0.0877, 0.1798, 1.6),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]  # la escena se alinea con la cámara

# Calendario, en sus ejes: x a la derecha, y hacia el fondo, z desde el origen de la maqueta.
CAL = (0.0, 1.55)
ALTO_EJE = 3.28  # el eje de las anillas, de donde cuelgan el tablero y las hojas
ANCHO, LAMA, LAMAS = 3.08, 0.15, 14  # cada hoja: 14 lamas (3 de cabecera, 1 de días de la semana, 10 de cuadrícula)
LARGO = LAMA * LAMAS
PASO_X, PASO_Z = 0.43, 0.3
HOJA_Y = (-0.165, -0.143, -0.121)  # plano de las hojas A, B y C (la de delante, la siguiente y la fija)
HOJA_ATRAS = (0.075, 0.1)  # A y B, una vez pasadas, cuelgan detrás del tablero
HOJA_ARCO = (0.15, 0.17)  # alto del arco sobre las anillas
ARO_R, ARO_T = 0.25, 0.042
LEJANO, ANTERIOR, PRIMERO = (5, 4), (3, 1), (0, 0)  # columna y fila de cada día con aro

# Consulta, en ejes de cámara.
CAMILLA_Y = -1.8
CAMILLA_IZQ, CAMILLA_FIN = -1.15, 0.45
ALFOMBRA = S + 0.015
COLCHON = 0.66  # tapa de la colchoneta sobre el suelo de la camilla
PACIENTE_X = -1.3
SENTADO = (PACIENTE_X, -2.02, 0.53)
DE_PIE = (PACIENTE_X, -1.8, ALFOMBRA)
ESC_P, ESC_B = 1.25, 1.2  # paciente y bata, grandes para leerse a 480 px
BATA_CITA, BATA_ENTRA, BATA_JUNTO, BATA_FIN = (1.46, -0.95), (1.95, -0.8), (0.35, -0.87), (1.0, -0.9)
RUEDA = 0.075

PASAN = ((3, 11), (6, 14))  # hojas A y B en `cita`
VUELVEN = ((122, 129), (119, 125))  # hojas A y B en `reinicia`
CAE, LLEGA = 19, 25  # aro ámbar en `cita`
SALTA, ATERRIZA = 86, 92
SUELTA, SUELO, TUMBA = 103, 108, 113
NUEVO, COLOCA = 136, 142
# Golpes que mecen el tablero: (pose, grados); + empuja el borde de abajo hacia el fondo.
GOLPES = ((5, -1.3), (9, -1.3), (LLEGA, 2.4), (SALTA, -1.6), (ATERRIZA, 2.4), (SUELTA, -1.2), (125, 1.3), (129, 1.5),
    (COLOCA, 2.0))
LATIDOS = (6, 12, 22, 28, 37, 43, 55, 61, 71, 77, 86, 92, 105, 112, 123, 129, 139, 143)

LAVANDA = "#cdbffa"
REVERSO = "#a58cf0"
HOJA_PLANTA = "#3f8f78"
# Cada hoja con su tono de cabecera, sus días y los huecos del mes: se nota que cambia al pasar.
HOJAS = (
    dict(cabecera=violet, dias=LAVANDA, titulo=0.8, faltan={(3, 4), (4, 4), (5, 4), (6, 4)}, marca="disco"),
    dict(cabecera="#6f58d8", dias="#b7d6f3", titulo=0.5, faltan={(0, 0), (1, 0), (2, 0)}, marca="cuadro"),
    dict(cabecera="#b184f2", dias="#dcc6f8", titulo=1.05, faltan={(0, 0)}, marca="rombo"),
)


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# ---------------------------------------------------------------- geometría pura


def dia(celda):
    """Centro de un día (columna, fila) en el calendario: x y altura."""
    c, f = celda
    return (c - 3) * PASO_X, ALTO_EJE - 4 * LAMA - PASO_Z * (f + 0.5)


def suave(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def vaiven(f):
    """Giro del tablero (grados) en la pose f: cada golpe lo mece cuatro poses y se apaga."""
    return sum(amp * exp(-0.25 * (f - f0)) * cos((f - f0) * pi / 1.8) * (1 - (f - f0) / 5) for f0,
        amp in GOLPES if 0 <= f - f0 < 5)


def en_tablero(p, f):
    """Punto del tablero mecido, en los ejes del calendario."""
    a = deg(vaiven(f))
    y, z = p[1], p[2] - ALTO_EJE
    return (p[0], y * cos(a) - z * sin(a), ALTO_EJE + y * sin(a) + z * cos(a))


def curva(i, avance):
    """La curva (y, z sobre el eje) que sigue la hoja i y desde dónde la recorre, con avance 0 (colgada delante) a
    1 (colgada detrás). El doblez sube desde el borde de abajo, la hoja asoma por arriba y acaba resbalando."""
    yf, yb, alto = HOJA_Y[i], HOJA_ATRAS[i], HOJA_ARCO[i]
    q = min(avance / 0.8, 1)
    corre = max(avance - 0.8, 0) / 0.2
    cuelga = LARGO * (1 - q)
    r = 0.05 + 0.22 * sin(pi * q)
    n = 16
    puntos = [(yf, 0.0)]
    if cuelga > 1e-6:
        puntos.append((yf, -cuelga))
    puntos += [(yf - r + r * cos(pi * k / n), -cuelga - r * sin(pi * k / n)) for k in range(1, n + 1)]
    frente = yf - 2 * r
    medio, semi = (frente + yb) / 2, (yb - frente) / 2
    if cuelga > 1e-6:
        puntos.append((frente, 0.0))
    puntos += [(medio - semi * cos(pi * k / n), alto * sin(pi * k / n)) for k in range(1, n + 1)]
    vuelta = sum(hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(puntos, puntos[1:]))
    puntos.append((yb, -LARGO - 1))
    return puntos, vuelta * corre


def lamas(i, avance):
    """Posición (y, z sobre el eje) y giro en x de cada lama de la hoja i."""
    puntos, s0 = curva(i, avance)
    tramos, s = [], 0.0
    for a, b in zip(puntos, puntos[1:]):
        d = hypot(b[0] - a[0], b[1] - a[1])
        tramos.append((s, d, a, b))
        s += d

    def en(s):
        for s1, d, a, b in tramos:
            if s <= s1 + d + 1e-9:
                return mezcla(a, b, (s - s1) / d if d else 0)
        return tramos[-1][3]

    sale, antes = [], 0.0
    for k in range(LAMAS):
        a, b = en(s0 + k * LAMA), en(s0 + (k + 1) * LAMA)
        giro = degrees(atan2(b[0] - a[0], a[1] - b[1]))
        if k == 0:
            # La primera lama fija la vuelta: de 0 (delante) a -360 (detrás).
            giro = giro - 360 if giro > 1 or (avance > 0.9 and giro > -1) else giro
        else:
            giro += 360 * round((antes - giro) / 360)
        antes = giro
        sale.append((((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), giro))
    return sale


# ---------------------------------------------------------------- claves


class Claves:
    """Claves por objeto y canal, escritas al final y en orden. En la primera y la última pose de cada etapa hay
    siempre clave, con el valor que el objeto tenía: así los reposos no derivan y los cortes no arrastran nada."""

    def __init__(self):
        self.d = {}

    def __call__(self, ob, campo, f, v):
        self.d.setdefault((ob, campo), {})[f] = v

    def giro(self, ob, *pasos):
        """Gestos en grados: (pose, x, y, z)."""
        for f, *g in pasos:
            self(ob, "rotation_euler", f, tuple(deg(a) for a in g))

    def visible(self, ob, a, b):
        """Visible solo de la pose a la b."""
        for f in (1, a - 1, b + 1):
            if 1 <= f <= ETAPAS[-1][1] and not a <= f <= b:
                self(ob, "scale", f, HIDE)
        self(ob, "scale", a, 1)
        self(ob, "scale", b, 1)

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        for (ob, campo), claves in self.d.items():
            for f in (f for etapa in ETAPAS for f in etapa):
                if f not in claves:
                    antes = [g for g in claves if g < f]
                    claves[f] = claves[max(antes) if antes else min(claves)]
            hacer[campo](ob, *sorted(claves.items()))


# ---------------------------------------------------------------- calendario


def hoja(parent, i):
    """Una hoja completa en lamas: cara clara con cabecera, días de la semana y cuadrícula; reverso violeta."""
    h = HOJAS[i]
    g = group("Hoja %s" % "ABC"[i], parent, (0, 0, ALTO_EJE))
    piezas = []
    for k in range(LAMAS):
        t = group("Lama %d" % k, g, (0, HOJA_Y[i], -LAMA * (k + 0.5)))
        piezas.append(t)
        box(t, (0, -0.001, 0), (ANCHO, 0.006, LAMA + 0.002), PORCELANA, 0)
        box(t, (0, 0.005, 0), (ANCHO, 0.006, LAMA + 0.002), REVERSO, 0)
        if k < 3:
            # La cabecera ocupa las tres primeras lamas; en la de en medio, el título y dos flechas de mes.
            box(t, (0, -0.006, 0), (ANCHO, 0.006, LAMA + 0.002), h["cabecera"], 0)
            if k == 1:
                box(t, (0, -0.012, 0), (h["titulo"], 0.008, 0.09), ice, 0.003)
                for s in (-1, 1):
                    cyl(t, (s * 1.3, -0.012, 0), 0.07, 0.008, ice, 0.002, (pi / 2, deg(90 - 90 * s), 0), n=3)
                x = -h["titulo"] / 2 - 0.16
                if h["marca"] == "disco":
                    cyl(t, (x, -0.012, 0), 0.06, 0.008, ice, 0.002, FRONT, n=24)
                else:
                    box(t, (x, -0.012, 0), (0.1, 0.008, 0.1), ice, 0.002,
                        (0, deg(45 if h["marca"] == "rombo" else 0), 0))
        elif k == 3:
            for c in range(7):
                box(t, ((c - 3) * PASO_X, -0.006, 0), (0.22, 0.006, 0.05), h["cabecera"], 0.002)
        else:
            fila, baja = divmod(k - 4, 2)
            for c in range(7):
                if (c, fila) in h["faltan"]:
                    continue
                x = (c - 3) * PASO_X
                box(t, (x, -0.006, 0.01 if baja else -0.01), (0.38, 0.006, 0.13), REVERSO if c == 6 else h["dias"], 0)
                if baja:
                    box(t, (x + 0.03, -0.01, 0.02), (0.24, 0.004, 0.022), ice, 0)
                else:
                    box(t, (x - 0.11, -0.01, 0.005), (0.09, 0.004, 0.05), CARA, 0)
    return piezas


def calendario(parent, giro):
    """Soporte con ruedas, tablero colgado de su eje, taco, anillas de latón, bandeja y las tres hojas."""
    g = group("Calendario", parent, (CAL[0], CAL[1], 0), (0, 0, deg(giro)))
    for s in (-1, 1):
        x = s * 1.71
        cyl(g, (x, 0, (S + 0.1 + ALTO_EJE) / 2), 0.055, ALTO_EJE - S - 0.1, PORCELANA, 0.015, n=32)
        for z in (0.95, 2.1):
            cyl(g, (x, 0, z), 0.066, 0.05, brass(), 0.01, n=32)
        ball(g, (x, 0, ALTO_EJE + 0.03), 0.085, brass())
        box(g, (x, 0, S + 0.12), (0.12, 0.95, 0.08), CELESTE, 0.03)
        for y in (-0.4, 0.4):
            cyl(g, (x, y, S + 0.045), 0.045, 0.06, ink, 0.012, (0, pi / 2, 0), n=24)
    cyl(g, (0, 0, ALTO_EJE), 0.028, 3.42, brass(rims), 0.008, (0, pi / 2, 0), n=24)
    cyl(g, (0, 0, 0.72), 0.035, 3.42, CELESTE, 0.01, (0, pi / 2, 0), n=24)
    t = group("Tablero", g, (0, 0, ALTO_EJE))
    d = group("Cuelga del eje", t, (0, 0, -ALTO_EJE))
    medio = ALTO_EJE - LARGO / 2
    box(d, (0, 0, medio - 0.03), (3.24, 0.08, LARGO + 0.14), PORCELANA, 0.035)
    box(d, (0, -0.075, medio), (ANCHO, 0.07, LARGO - 0.01), NIEBLA, 0.008)  # el taco de hojas
    for s in (-1, 1):
        for z in (ALTO_EJE - LARGO - 0.04, ALTO_EJE - 0.08):
            box(d, (s * 1.585, -0.01, z), (0.08, 0.1, 0.13), brass(), 0.015)
            cyl(d, (s * 1.585, -0.065, z), 0.02, 0.014, ink, 0.004, FRONT, n=16)
    # Bandeja de abajo, con dos rotuladores.
    box(d, (-0.35, -0.13, ALTO_EJE - LARGO - 0.15), (1.5, 0.2, 0.035), CELESTE, 0.012)
    box(d, (-0.35, -0.225, ALTO_EJE - LARGO - 0.125), (1.5, 0.02, 0.07), CELESTE, 0.008)
    for x, color in ((-0.7, violet), (-0.15, CELESTE)):
        cyl(d, (x, -0.15, ALTO_EJE - LARGO - 0.1), 0.03, 0.4, color, 0.01, (0, pi / 2, 0), n=20)
        cyl(d, (x + 0.22, -0.15, ALTO_EJE - LARGO - 0.1), 0.032, 0.1, ink, 0.01, (0, pi / 2, 0), n=20)
    paginas = [hoja(d, i) for i in range(3)]
    for k in range(9):
        ring(d, ((k - 4) * 0.35, -0.035, ALTO_EJE - 0.01), 0.125, 0.018, brass(), "Anilla", rot=(0, pi / 2, 0))
    luces = []
    for celda, color, y in ((LEJANO, "#ffe3b3", HOJA_Y[2]), (ANTERIOR, "#ffe3b3", HOJA_Y[2]),
        (PRIMERO, "#c4f3e6", HOJA_Y[0])):
        x, z = dia(celda)
        e = group("Día encendido", d, (x, y - 0.014, z))
        box(e, Z, (0.4, 0.01, 0.28), lit(color, 0.35), 0.004)
        luces.append(e)
    return g, t, paginas, luces


def aro(parent, nombre, color):
    """Aro grueso y encendido, con su pestaña de latón (así se nota cuando rueda). El grupo de dentro es la rueda."""
    g = group(nombre, parent)
    r = group("Rueda", g)
    ring(r, Z, ARO_R, ARO_T, lit(color, 1.5), rot=FRONT)
    box(r, (0, 0, ARO_R + 0.02), (0.1, 0.1, 0.07), brass(), 0.015)
    return g, r


# ---------------------------------------------------------------- consulta


def figura(parent, nombre, escala, chaqueta, pelo, piel, pos=Z, rot=Z, bata=False):
    """Persona articulada: cadera y rodilla, hombro y codo, y cuello. El soporte se traslada, el cuerpo gira y el
    tronco se inclina desde la cadera, con los pies en el suelo."""
    raiz = group(nombre, parent, pos)
    cuerpo = group("Cuerpo", raiz, Z, rot, escala)
    tronco = group("Tronco", cuerpo, (0, 0, 0.48))
    busto = group("Busto", tronco, (0, 0, -0.48))
    piernas, brazos = [], []
    tela = "#5b48a8" if bata else CARA
    for s in (-1, 1):
        p = group("Cadera", cuerpo, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.12), 0.088, 0.26, tela, 0.03)
        ball(p, (0, 0, -0.24), 0.086, tela)
        r = group("Rodilla", p, (0, 0, -0.24))
        cyl(r, (0, 0, -0.1), 0.078, 0.22, tela, 0.02, top=0.086)
        box(r, (0, -0.04, -0.2), (0.15, 0.25, 0.08), ice if bata else ink, 0.035)
        piernas.append((p, r))
    if bata:
        cyl(busto, (0, 0, 0.59), 0.26, 0.66, ice, 0.06, top=0.175)
        box(busto, (0, -0.185, 0.8), (0.12, 0.05, 0.2), violet, 0.02, (deg(-9), 0, 0))
        for s in (-1, 1):
            box(busto, (s * 0.075, -0.2, 0.8), (0.05, 0.03, 0.24), NIEBLA, 0.01, (deg(-9), deg(-16 * s), 0))
            box(busto, (s * 0.12, -0.215, 0.47), (0.12, 0.03, 0.1), NIEBLA, 0.012, (deg(-8), 0, deg(26 * s)))
        for z in (0.63, 0.52, 0.41):
            ball(busto, (0, -0.2 - (0.7 - z) * 0.13, z), 0.016, rims)
        # Fonendoscopio: el arco al cuello, dos tubos que se unen y la campana de latón.
        ring(busto, (0, -0.015, 0.925), 0.135, 0.02, "#4a3a96", rot=(deg(14), 0, 0))
        for s in (-1, 1):
            line(busto, [(s * 0.1, -0.12, 0.9), (s * 0.09, -0.21, 0.78), (0.0, -0.24, 0.68)], 0.016, "#4a3a96",
                soft=True)
        line(busto, [(0, -0.24, 0.68), (0.02, -0.255, 0.62), (0.07, -0.265, 0.58)], 0.016, "#4a3a96", soft=True)
        cyl(busto, (0.07, -0.265, 0.565), 0.045, 0.03, brass(), 0.008, FRONT, n=28)
    else:
        cyl(busto, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        box(busto, (0, -0.2, 0.68), (0.022, 0.02, 0.36), ice, 0.006, (deg(-5), 0, 0))
        ring(busto, (0, 0, 0.9), 0.12, 0.03, chaqueta)
        box(busto, (0.1, -0.185, 0.76), (0.08, 0.02, 0.05), CELESTE, 0.008, (deg(-5), 0, deg(26)))
    for s in (-1, 1):
        h = group("Hombro", busto, (s * 0.225, -0.01, 0.85))
        ball(h, Z, 0.08, chaqueta)
        cyl(h, (0, 0, -0.1), 0.068, 0.2, chaqueta, 0.015)
        ball(h, (0, 0, -0.2), 0.068, chaqueta)
        c = group("Codo", h, (0, 0, -0.2))
        cyl(c, (0, 0, -0.08), 0.06, 0.18, chaqueta, 0.015, top=0.066)
        cyl(c, (0, 0, -0.165), 0.066, 0.03, NIEBLA if bata else CELESTE, 0.01)
        ball(c, (0, 0, -0.22), 0.075, piel)
        ball(c, (-s * 0.055, -0.02, -0.2), 0.032, piel)
        brazos.append((h, c))
    cyl(busto, (0, 0, 0.94), 0.08, 0.1, piel)
    cabeza = group("Cabeza", busto, (0, 0, 0.98))
    ball(cabeza, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(cabeza, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
    ball(cabeza, (0, -0.19, 0.12), (0.028, 0.028, 0.03), piel)
    for s in (-1, 1):
        ball(cabeza, (s * 0.075, -0.18, 0.16), (0.022, 0.014, 0.032), ink)
        ball(cabeza, (s * 0.2, 0, 0.14), (0.03, 0.04, 0.05), piel)
    if bata:
        ball(cabeza, (0, 0.23, 0.27), (0.1, 0.09, 0.1), pelo)  # el moño
    return dict(raiz=raiz, cuerpo=cuerpo, tronco=tronco, piernas=piernas, brazos=brazos, cabeza=cabeza)


def vendajes(pac):
    """Venda en la cabeza con su tirita y venda en el antebrazo que se levanta."""
    v = group("Venda de la cabeza", pac["cabeza"], (0, 0.02, 0.25), (deg(-6), 0, 0))
    cyl(v, Z, 0.226, 0.085, ice, 0.02)
    for z in (-0.016, 0.016):
        ring(v, (0, 0, z), 0.226, 0.005, NIEBLA)
    box(v, (0.08, -0.215, 0), (0.15, 0.02, 0.06), "#ffd2a0", 0.008, (0, deg(24), deg(18)))
    box(v, (0.08, -0.228, 0), (0.05, 0.01, 0.045), "#e3aa78", 0.004, (0, deg(24), deg(18)))
    a = group("Venda del brazo", pac["brazos"][0][1], (0, 0, -0.08))
    cyl(a, Z, 0.078, 0.14, ice, 0.02)
    for z in (-0.035, 0, 0.035):
        ring(a, (0, 0, z), 0.078, 0.005, NIEBLA)
    return v, a


def camilla(parent):
    """Camilla de 1,9 de largo: cuatro ruedas, tijera, bandeja con botiquín, colchoneta con costuras, barandilla
    alzada al fondo y plegada delante, cabecero y un gotero que se balancea."""
    g = group("Camilla", parent, (CAMILLA_IZQ, CAMILLA_Y, ALFOMBRA))
    ruedas = []
    for x in (-0.72, 0.72):
        for y in (-0.27, 0.27):
            box(g, (x, y, 0.16), (0.05, 0.09, 0.06), rims, 0.015)
            w = group("Rueda de camilla", g, (x, y, RUEDA))
            cyl(w, Z, RUEDA, 0.05, ink, 0.015, FRONT, n=32)
            cyl(w, Z, 0.042, 0.058, brass(rims), 0.008, FRONT, n=24)
            box(w, Z, (0.1, 0.062, 0.018), ice, 0.004)
            ruedas.append(w)
    for y in (-0.27, 0.27):
        box(g, (0, y, 0.2), (1.56, 0.06, 0.05), PORCELANA, 0.015)
        for s in (-1, 1):
            line(g, [(-0.5 * s, y * 0.85, 0.21), (0.5 * s, y * 0.85, 0.48)], 0.024, rims)
        cyl(g, (0, y, 0.345), 0.04, 0.05, brass(), 0.01, FRONT, n=24)
    for x in (-0.7, 0.7):
        box(g, (x, 0, 0.2), (0.06, 0.54, 0.05), PORCELANA, 0.015)
    box(g, (0, 0, 0.215), (1.3, 0.48, 0.02), NIEBLA, 0.008)
    box(g, (0.48, -0.06, 0.31), (0.34, 0.26, 0.17), violet, 0.03)  # el botiquín de la bandeja
    box(g, (0.48, -0.195, 0.31), (0.1, 0.012, 0.03), ice, 0.003)
    box(g, (0.48, -0.195, 0.31), (0.03, 0.012, 0.1), ice, 0.003)
    box(g, (0, 0, 0.505), (1.88, 0.76, 0.07), CELESTE, 0.025)
    for s in (-1, 1):
        box(g, (s * 0.462, 0, 0.6), (0.915, 0.64, 0.12), violet, 0.045)
        box(g, (s * 0.462, 0, 0.6), (0.925, 0.65, 0.016), LAVANDA, 0.006)
    box(g, (0.7, 0, 0.69), (0.32, 0.5, 0.09), ice, 0.04)
    for s in (-1, 1):
        line(g, [(s * 0.93, -0.28, 0.5), (s * 0.97, -0.28, 0.82), (s * 0.97, 0.28, 0.82), (s * 0.93, 0.28, 0.5)],
            0.026, PORCELANA)
        box(g, (s * 0.955, 0, 0.7), (0.03, 0.48, 0.17), CELESTE, 0.012)
    for y, z0, z1 in ((0.4, 0.5, 0.92), (-0.4, 0.5, 0.3)):
        for x in (-0.55, -0.18, 0.18, 0.55):
            cyl(g, (x, y, (z0 + z1) / 2), 0.016, abs(z1 - z0), rims, 0.004, n=16)
        for z in (z1, (z0 + z1) / 2 + 0.03):
            cyl(g, (0, y, z), 0.024, 1.24, PORCELANA if z == z1 else rims, 0.008, (0, pi / 2, 0), n=20)
    cyl(g, (-0.84, 0.31, 1.07), 0.02, 1.16, rims, 0.006, n=16)
    line(g, [(-0.84, 0.31, 1.64), (-0.8, 0.31, 1.7), (-0.7, 0.31, 1.68)], 0.018, rims)
    bolsa = group("Gotero", g, (-0.7, 0.31, 1.67))
    ring(bolsa, (0, 0, -0.03), 0.03, 0.01, rims, rot=FRONT)
    box(bolsa, (0, 0, -0.2), (0.2, 0.08, 0.28), NIEBLA, 0.035)
    box(bolsa, (0, -0.002, -0.245), (0.17, 0.085, 0.17), CELESTE, 0.03)
    cyl(bolsa, (0, 0, -0.38), 0.022, 0.1, ice, 0.006, n=16)
    line(bolsa, [(0, 0, -0.42), (-0.03, 0.05, -0.56), (-0.1, 0.09, -0.74)], 0.009, ice, soft=True)
    return g, ruedas, bolsa


def tumbado(cama):
    """El paciente tumbado, cabeza a la derecha y cara arriba, con la manta lavanda hasta la cintura."""
    pac = figura(cama, "Paciente tumbado", ESC_P, co, "#332435", "#be7556", (-0.84, -0.03, COLCHON + 0.27),
        (deg(-90), 0, deg(-90)))
    manta = group("Manta", pac["raiz"], (0.24, 0, 0.0))
    box(manta, Z, (0.66, 0.68, 0.45), LAVANDA, 0.14)
    box(manta, (0.29, 0, 0.005), (0.14, 0.69, 0.46), ice, 0.06)
    return pac


TRAZO = ((-0.4, 0), (-0.2, 0), (-0.15, 0.04), (-0.1, 0), (-0.06, -0.06), (0.0, 0.2), (0.06, -0.11), (0.1, 0),
    (0.17, 0.05), (0.23, 0), (0.4, 0))


def monitor(parent, pos):
    """Monitor de pulso en su pie con ruedas: pantalla oscura, línea de pulso, corazón, barras y botones."""
    g = group("Monitor", parent, (pos[0], pos[1], S))
    for k in range(5):
        a = 2 * pi * k / 5 + 0.3
        line(g, [(0, 0, 0.1), (0.34 * cos(a), 0.34 * sin(a), 0.085)], 0.026, rims)
        ball(g, (0.34 * cos(a), 0.34 * sin(a), 0.042), 0.042, ink)
    cyl(g, (0, 0, 0.11), 0.07, 0.07, CARA, 0.02, n=28)
    cyl(g, (0, 0, 0.83), 0.034, 1.4, PORCELANA, 0.01, n=24)
    cyl(g, (0, 0, 0.6), 0.05, 0.06, brass(), 0.012, n=24)
    box(g, (0, -0.06, 0.95), (0.46, 0.32, 0.05), NIEBLA, 0.018)
    box(g, (0, -0.06, 1.05), (0.4, 0.26, 0.14), PORCELANA, 0.03)
    box(g, (0, -0.194, 1.05), (0.14, 0.02, 0.025), CARA, 0.006)
    line(g, [(0.2, -0.02, 1.6), (0.34, -0.05, 1.3), (0.28, -0.05, 0.9), (0.06, -0.02, 0.7)], 0.014, violet, soft=True)
    m = group("Pantalla", g, (0, -0.04, 1.85))
    box(m, Z, (1.0, 0.13, 0.7), PORCELANA, 0.05)
    box(m, (0, 0.08, 0), (0.6, 0.08, 0.44), CELESTE, 0.03)
    box(m, (0, -0.066, 0.035), (0.9, 0.014, 0.54), PANTALLA, 0.005)
    line(m, [(-0.16, 0, 0.35), (-0.14, 0, 0.42), (0.14, 0, 0.42), (0.16, 0, 0.35)], 0.022, CELESTE)
    for k in range(4):
        cyl(m, (-0.36 + 0.1 * k, -0.07, -0.29), 0.028, 0.02, violet if k == 0 else CELESTE, 0.006, FRONT, n=20)
    box(m, (0.3, -0.07, -0.29), (0.2, 0.016, 0.035), CARA, 0.006)
    for z in (-0.12, 0.0, 0.12, 0.24):
        box(m, (0, -0.0745, z), (0.86, 0.002, 0.005), "#2d6388", 0)
    traza = group("Pulso", m, (-0.01, -0.09, -0.04))
    line(traza, [(x, 0, z) for x, z in TRAZO], 0.017, lit(mint, 2.2))
    punto = group("Punto del pulso", m, (0.39, -0.1, -0.04))
    ball(punto, Z, 0.034, lit(ice, 2.4))
    cor = group("Corazón", m, (0.31, -0.085, 0.2))
    for s in (-1, 1):
        cyl(cor, (s * 0.034, 0, 0.034), 0.048, 0.016, lit(violet, 2.0), 0.004, FRONT, n=24)
    box(cor, Z, (0.096, 0.016, 0.096), lit(violet, 2.0), 0.004, (0, deg(45), 0))
    for k, w in enumerate((0.3, 0.2)):
        box(m, (-0.4 + w / 2, -0.08, 0.245 - 0.065 * k), (w, 0.008, 0.032), lit(CELESTE, 0.9), 0.003)
    return traza, punto, cor


def planta(parent, pos):
    """Maceta de porcelana con aro de latón y hojas largas en corona."""
    g = group("Planta", parent, (pos[0], pos[1], S))
    cyl(g, (0, 0, 0.17), 0.17, 0.34, PORCELANA, 0.03, top=0.23)
    cyl(g, (0, 0, 0.3), 0.232, 0.035, brass(), 0.01)
    cyl(g, (0, 0, 0.335), 0.2, 0.02, "#4a3328", 0.005)
    for k, (giro, cae, largo) in enumerate(((0, 12, 0.42), (75, 34, 0.38), (150, 30, 0.4), (215, 36, 0.36),
        (290, 32, 0.4), (35, 20, 0.36))):
        a = group("Hoja de planta", g, (0, 0, 0.32), (0, deg(cae), deg(giro)))
        cyl(a, (0, 0, largo * 0.55), 0.014, largo * 1.1, HOJA_PLANTA, 0.004, n=12)
        ball(a, (0, 0, largo * 1.3), (0.05, 0.12, largo * 0.62), HOJA_PLANTA if k % 2 else "#5aa88c")


def taburete(parent, pos):
    """Taburete redondo de consulta con asiento violeta y cinco ruedas."""
    g = group("Taburete", parent, (pos[0], pos[1], S))
    for k in range(5):
        a = 2 * pi * k / 5
        line(g, [(0, 0, 0.12), (0.21 * cos(a), 0.21 * sin(a), 0.08)], 0.022, rims)
        ball(g, (0.21 * cos(a), 0.21 * sin(a), 0.036), 0.036, ink)
    cyl(g, (0, 0, 0.28), 0.032, 0.36, rims, 0.008, n=20)
    cyl(g, (0, 0, 0.47), 0.21, 0.03, brass(rims), 0.01)
    cyl(g, (0, 0, 0.53), 0.225, 0.1, violet, 0.035)


def carpeta(codo):
    """Carpeta que la bata lleva apoyada en el antebrazo doblado."""
    g = group("Carpeta", codo, (0, -0.1, -0.27), (deg(12), 0, 0))
    box(g, Z, (0.28, 0.36, 0.02), "#6f58d8", 0.008)
    box(g, (0, 0.005, 0.014), (0.24, 0.31, 0.012), ice, 0.003)
    for k in range(4):
        box(g, (0, -0.1 + 0.06 * k, 0.022), (0.17, 0.018, 0.004), CARA, 0.001)
    box(g, (0, -0.175, 0.0), (0.12, 0.04, 0.045), brass(), 0.01)


# ---------------------------------------------------------------- animación


def mueve_hojas(clave, paginas):
    """Las hojas A y B, una clave por pose mientras se doblan."""
    def pon(i, f, avance):
        for t, ((y, z), giro) in zip(paginas[i], lamas(i, avance)):
            clave(t, "location", f, (0, y, z))
            clave(t, "rotation_euler", f, (deg(giro), 0, 0))

    for i in (0, 1):
        (a, b), (c, d) = PASAN[i], VUELVEN[i]
        for f in range(a, b + 1):
            pon(i, f, suave((f - a) / (b - a)))
        for f in range(c, d + 1):
            pon(i, f, 1 - suave((f - c) / (d - c)))


# Rebote sobre la hoja, por poses desde el golpe: cuánto se separa el aro y cuánto sube.
BOTE = ((0, 0), (0.2, 0.1), (0.28, 0.15), (0.17, 0.09), (0, 0), (0.06, 0.03), (0, 0))


def mueve_aros(clave, ambar_, menta_, luces):
    """Los aros, con una clave por pose: caída y rebote, salto con voltereta, caída al suelo y relevo menta."""
    (g, rueda), (n, _) = ambar_, menta_
    en_c, en_a = HOJA_Y[2] - 0.052, HOJA_Y[0] - 0.052
    xl, zl = dia(LEJANO)
    xa, za = dia(ANTERIOR)
    xp, zp = dia(PRIMERO)

    def pon(ob, f, p, giro=Z, esc=1.0, pegado=True):
        """Pegado: el aro sigue el vaivén del tablero."""
        clave(ob, "location", f, en_tablero(p, f) if pegado else p)
        clave(ob, "rotation_euler", f, (deg(giro[0] + (vaiven(f) if pegado else 0)), deg(giro[1]), deg(giro[2])))
        clave(ob, "scale", f, esc)

    # cita: aparece en alto, cae en arco hasta el día lejano y rebota.
    for f in (1, CAE - 1):
        pon(g, f, (0.1, -0.85, 3.15), esc=HIDE, pegado=False)
    for f in range(CAE, LLEGA):
        t = (f - CAE) / (LLEGA - CAE)
        p = (0.1 + (xl - 0.1) * t, -0.85 + (en_c + 0.85) * t**1.4, 3.15 + (zl - 3.15) * t**1.9)
        pon(g, f, p, (-50 * (1 - t), 0, 0), 0.5 + 0.9 * suave(t * 2.2) - 0.4 * t, pegado=False)
    for d, (fuera, sube) in enumerate(BOTE):
        pon(g, LLEGA + d, (xl, en_c - fuera, zl + sube), (-60 * fuera, 0, 0))

    # operacion: quieto en el día lejano; se sacude, se encoge, salta con voltereta al día anterior y rebota.
    pon(g, 51, (xl, en_c, zl))
    for f, baja, esc, lado in ((SALTA - 3, 0.02, 1.12, 12), (SALTA - 2, 0.05, 0.98, -12), (SALTA - 1, 0.09, 0.86, 0)):
        pon(g, f, (xl, en_c, zl - baja), (0, lado, 0), esc)
    for f in range(SALTA, ATERRIZA):
        t = (f - SALTA + 1) / (ATERRIZA - SALTA + 1)
        arco = 4 * t * (1 - t)
        p = (xl + (xa - xl) * t, en_c - 0.95 * arco, zl - 0.09 + (za - zl + 0.09) * t + 0.42 * arco)
        pon(g, f, p, (-360 * suave(t), 0, 0), 0.86 + 0.14 * t + 0.4 * arco, pegado=False)
    for d, (fuera, sube) in enumerate(BOTE[:5]):
        pon(g, ATERRIZA + d, (xa, en_c - fuera, za + sube), (-360 - 60 * fuera, 0, 0))

    # reinicia: se afloja, cae al suelo, rueda hacia la izquierda y se tumba.
    for f, lado in ((101, 0), (102, 16), (SUELTA, -16)):
        pon(g, f, (xa, en_c, za), (0, lado, 0))
    de_pie = S + ARO_R + ARO_T
    fondo, x0, x1 = -0.45, -0.06, -0.72
    for f in range(SUELTA + 1, SUELO):
        t = (f - SUELTA) / (SUELO - SUELTA)
        pon(g, f, (x0 * t, en_c + (fondo - en_c) * suave(t * 1.5), za + (de_pie - za) * t * t), pegado=False)
    clave(rueda, "rotation_euler", 1, Z)
    for f in range(SUELO, TUMBA + 1):
        t = (f - SUELO) / (TUMBA - SUELO)
        x = x0 + (x1 - x0) * (1 - (1 - t) ** 1.6)
        pon(g, f, (x, fondo, de_pie + (0, 0.2, 0.26, 0.14, 0, 0)[f - SUELO]), pegado=False)
        clave(rueda, "rotation_euler", f, (0, (x - x0) / ARO_R, 0))
    # Cae de espaldas, hacia el fondo, y da un golpecito antes de quedar plano.
    for f, cae in ((TUMBA + 1, 45), (TUMBA + 2, 90), (TUMBA + 3, 78), (TUMBA + 4, 90)):
        a = deg(cae)
        pon(g, f, (x1, fondo + ARO_R * sin(a), S + ARO_T + 0.012 + ARO_R * cos(a)), (-cae, 0, 0), pegado=False)

    # El aro menta entra por arriba a la derecha, dando una vuelta, y se coloca en el primer día.
    pon(n, 1, (0.5, -1.1, 3.05), esc=HIDE, pegado=False)
    pon(n, NUEVO - 1, (0.5, -1.1, 3.05), esc=HIDE, pegado=False)
    for f in range(NUEVO, COLOCA):
        t = (f - NUEVO) / (COLOCA - NUEVO)
        arco = 4 * t * (1 - t)
        p = (0.5 + (xp - 0.5) * t, -1.1 + (en_a + 1.1) * t**1.5, 3.05 + (zp - 3.05) * t + 0.1 * arco)
        pon(n, f, p, (0, 0, -360 * (1 - suave(t))), 0.5 + 0.5 * t + 0.4 * arco, pegado=False)
    for d, (fuera, sube) in enumerate(BOTE[:5]):
        pon(n, COLOCA + d, (xp, en_a - fuera, zp + sube), (-60 * fuera, 0, 0))

    # El día de debajo se enciende con el aro y se apaga cuando se va.
    for ob, a, b in zip(luces, (LLEGA, ATERRIZA, COLOCA), (SALTA - 1, SUELTA, 150)):
        clave.visible(ob, a, b)
        for d, esc in ((0, 0.5), (2, 1.12), (4, 1)):
            clave(ob, "scale", a + d, esc)


def mueve_camilla(clave, cama, ruedas, bolsa):
    """Entra rodando con arranque contrario, frenada con cabeceo y el gotero que sigue meciéndose."""
    def en(f, x, cabeceo=0.0):
        clave(cama, "location", f, (x, CAMILLA_Y, ALFOMBRA))
        clave(cama, "rotation_euler", f, (0, deg(cabeceo), 0))
        for w in ruedas:
            clave(w, "rotation_euler", f, (0, (x - CAMILLA_IZQ) / RUEDA, 0))

    tope = CAMILLA_FIN + 0.07
    en(51, CAMILLA_IZQ)
    en(52, CAMILLA_IZQ - 0.03, -0.3)
    en(53, CAMILLA_IZQ - 0.04, -0.5)
    for f in range(54, 64):
        en(f, CAMILLA_IZQ - 0.04 + (tope - CAMILLA_IZQ + 0.04) * suave((f - 53) / 10), -0.6 if f < 58 else 0.8)
    en(64, CAMILLA_FIN + 0.02, 0.2)
    en(65, CAMILLA_FIN - 0.02, -0.3)
    en(66, CAMILLA_FIN)
    # El gotero se queda atrás al arrancar, se adelanta al frenar y se apaga con la camilla.
    clave.giro(bolsa, (1, 0, 0, 0), (51, 0, 0, 0), (53, 0, -6, 0), (57, 0, 24, 0), (60, 0, -4, 0), (63, 0, -30, 0),
        (65, 0, 12, 0), (66, 0, -4, 0), (67, 0, 0, 0))


def mueve_monitor(clave, traza, punto, cor):
    """Cada latido: la línea pega el pico, el corazón crece y el punto barre la pantalla."""
    def barre(x, alto):
        for (xa, za), (xb, zb) in zip(TRAZO, TRAZO[1:]):
            if x <= xb:
                return (x - 0.01, -0.1, -0.04 + alto * (za + (zb - za) * (x - xa) / (xb - xa)))

    for b in LATIDOS:
        for d, alto, esc in ((-2, 0.45, 1), (0, 1.15, 1.55), (1, 1.0, 1.3), (2, 0.45, 1)):
            clave(traza, "scale", b + d, (1, 1, alto))
            clave(cor, "scale", b + d, esc)
        for d, x in ((-3, 0.4), (-2, -0.4), (-1, -0.2), (0, 0.0), (1, 0.17), (2, 0.4)):
            clave(punto, "location", b + d, barre(x, 1.15 if d == 0 else 0.6))


def mueve_bata(clave, b):
    """La bata señala el día lejano, se acerca a la camilla y señala el salto, y celebra el nuevo comienzo."""
    raiz, cuerpo, tronco, cabeza = b["raiz"], b["cuerpo"], b["tronco"], b["cabeza"]
    (senala, codo), (otro, codo_otro) = b["brazos"]  # el de la izquierda en pantalla, y el de la carpeta
    cadera_i, cadera_d = b["piernas"][0][0], b["piernas"][1][0]

    def en(sitio, *pasos):
        for f, giro, inclina in pasos:
            clave(raiz, "location", f, (sitio[0], sitio[1], S))
            clave.giro(cuerpo, (f, 0, 0, giro))
            clave.giro(tronco, (f, inclina, 0, 0))

    clave.giro(otro, (1, 12, -10, 0))
    clave.giro(codo_otro, (1, -98, 0, 0))
    for c in (cadera_i, cadera_d):
        clave.giro(c, (1, 0, 0, 0), (70, 0, 0, 0))

    # cita: acompaña las hojas con dos pasadas del brazo, sigue el aro con la vista y lo señala, echándose atrás.
    en(BATA_CITA, (1, -14, 0), (3, -8, 3), (7, -28, -4), (10, -22, -1), (13, -30, -4), (15, -28, -3))
    en(BATA_CITA, (19, -30, -6), (25, -24, 3), (27, -24, 5), (30, -24, 0), (36, -10, 5), (40, -38, -9), (43, -31, -4))
    clave.giro(senala, (1, -6, 10, 0), (3, 14, -4, 0), (7, -30, 134, 0), (10, -20, 88, 0), (13, -30, 138, 0),
        (15, -28, 128, 0))
    clave.giro(senala, (21, -20, 40, 0), (25, -44, 24, 0), (30, -14, 12, 0), (36, 24, -6, 0), (40, -6, 168, 0),
        (43, -6, 150, 0))
    clave.giro(codo, (1, -30, 0, 0), (3, -50, 0, 0), (7, -16, 0, 0), (10, -44, 0, 0), (13, -14, 0, 0), (15, -18, 0, 0))
    clave.giro(codo, (25, -64, 0, 0), (30, -34, 0, 0), (36, -70, 0, 0), (40, 0, 0, 0), (43, -4, 0, 0))
    clave.giro(cabeza, (1, 0, 0, -10), (3, 4, 0, -14), (7, -16, 0, -44), (15, -14, 0, -42), (20, -20, 0, -30),
        (25, 4, 0, -24))
    clave.giro(cabeza, (30, 0, 0, -30), (36, 4, 0, 6), (40, -14, 0, -14), (43, -2, 0, -30))

    # operacion: hace sitio a la camilla con el brazo, se acerca, se inclina y señala el aro que salta.
    camino = degrees(atan2(BATA_JUNTO[0] - BATA_ENTRA[0], BATA_ENTRA[1] - BATA_JUNTO[1]))
    en(BATA_ENTRA, (51, -35, 0), (54, -28, -3), (59, -44, 3), (64, -38, 0), (70, camino, 5))
    for i in range(1, 9):
        f, t = 70 + i, i / 8
        x, y = mezcla(BATA_ENTRA, BATA_JUNTO, t)
        clave(raiz, "location", f, (x, y, S + (0.045 if i % 2 else 0)))
        clave.giro(cuerpo, (f, 0, 0, camino))
        paso = 0 if i % 2 or i == 8 else (26 if i % 4 else -26)
        clave.giro(cadera_i, (f, -paso, 0, 0))
        clave.giro(cadera_d, (f, paso, 0, 0))
    en(BATA_JUNTO, (80, 4, 9), (84, 10, 12), (88, -18, -7), (92, -6, -7), (95, -10, -2))
    clave.giro(senala, (51, -6, 10, 0), (54, 14, 2, 0), (58, -62, 34, 0), (61, -50, 20, 0), (65, -10, 10, 0),
        (72, -26, 8, 0), (74, 24, 8, 0))
    clave.giro(senala, (76, -26, 8, 0), (78, -6, 8, 0), (80, -82, 6, 0), (84, -20, -2, 0), (88, -8, 176, 0),
        (91, -6, 152, 0), (94, -6, 160, 0))
    clave.giro(codo, (51, -25, 0, 0), (58, -4, 0, 0), (65, -25, 0, 0), (78, -25, 0, 0), (80, -18, 0, 0),
        (84, -50, 0, 0), (88, 0, 0, 0), (94, -4, 0, 0))
    clave.giro(cabeza, (51, 0, 0, -36), (54, 2, 0, -42), (63, 8, 0, 10), (66, 6, 0, 4), (70, 4, 0, 0), (78, 4, 0, 0),
        (80, 22, 0, 24))
    clave.giro(cabeza, (84, 8, 0, 34), (88, -18, 0, 24), (92, -16, 0, -42), (95, -8, 0, -30))

    # reinicia: sigue la caída del aro, acompaña las hojas que vuelven y levanta el brazo en señal de visto bueno.
    en(BATA_FIN, (101, -12, 0), (104, -10, -3), (108, -28, 6), (113, -32, 5), (117, -22, 0), (122, -26, -5),
        (128, -22, 3), (132, -22, 0))
    en(BATA_FIN, (138, -12, 5), (142, -24, -6), (146, -18, 0))
    clave.giro(senala, (101, -6, 10, 0), (103, 6, 4, 0), (107, -62, 46, 0), (112, -30, 34, 0), (116, -8, 12, 0),
        (122, -28, 138, 0), (126, -30, 60, 0))
    clave.giro(senala, (128, -28, 84, 0), (132, -8, 14, 0), (138, 22, 0, 0), (142, -16, 136, 0), (144, -14, 108, 0),
        (146, -16, 120, 0))
    clave.giro(codo, (101, -20, 0, 0), (107, -12, 0, 0), (116, -24, 0, 0), (122, -8, 0, 0), (132, -24, 0, 0),
        (138, -60, 0, 0), (142, -6, 0, 0), (146, -16, 0, 0))
    clave.giro(cabeza, (101, -4, 0, -24), (103, -12, 0, -30), (109, 20, 0, -34), (113, 18, 0, -44), (117, 4, 0, -34),
        (122, -18, 0, -44), (128, -2, 0, -44))
    clave.giro(cabeza, (132, -8, 0, -38), (138, -16, 0, -36), (142, 12, 0, -34), (144, -6, 0, -34), (146, 0, 0, -34))


def mueve_paciente(clave, p, vendas):
    """Sentado en la camilla, mira el calendario y asiente; tras la operación, de pie y vendado, alza el brazo."""
    raiz, cuerpo, tronco, cabeza = p["raiz"], p["cuerpo"], p["tronco"], p["cabeza"]
    for f, e in ((1, 1), (50, 1), (51, HIDE), (100, HIDE), (101, 1), (150, 1)):
        clave(raiz, "scale", f, e)
    for v in vendas:
        clave.visible(v, 101, 150)
    clave(raiz, "location", 1, SENTADO)
    for f, lado, x in ((1, 16, 0), (3, 13, 4), (7, 28, -6), (15, 26, -4), (19, 28, -8), (25, 18, 4), (27, 18, 6),
        (30, 22, 0), (37, 22, -5), (40, 22, 9), (42, 22, 0), (44, 22, 6), (46, 22, 2)):
        clave.giro(cuerpo, (f, 0, 0, lado))
        clave.giro(tronco, (f, x, 0, 0))
    clave.giro(cabeza, (1, 2, 0, 6), (3, 8, 0, 0), (7, -20, 0, 46), (11, -26, 0, 52), (15, -18, 0, 48),
        (20, -28, 0, 40), (25, -4, 0, 48), (27, -14, 0, 48), (30, -10, 0, 44))
    clave.giro(cabeza, (37, -20, 0, 32), (40, 26, 0, 28), (42, -14, 0, 28), (44, 22, 0, 28), (46, 2, 0, 28))
    for k, (cadera, rodilla) in enumerate(p["piernas"]):
        s = 1 if k else -1
        clave.giro(cadera, (1, -88, 0, 0), (101, 0, 0, 0))
        # Los pies se mecen mientras mira.
        for f, a in ((1, 0), (5, 16), (9, -14), (13, 8), (15, 0), (21, 14), (25, -16), (28, 8), (31, 0)):
            clave.giro(rodilla, (f, 80 + min(a * s, 4), 0, 0))
        clave.giro(rodilla, (101, 0, 0, 0))
    (hi, ci), (hd, cd) = p["brazos"]
    for ob, s in ((hi, -1), (hd, 1)):
        clave.giro(ob, (1, 12, -26 * s, 0))
    for ob in (ci, cd):
        clave.giro(ob, (1, -8, 0, 0))

    # reinicia: sigue la caída del aro, mira volver las hojas, coge impulso y levanta el brazo vendado con un saltito.
    for f, z, lado, x in ((101, 0, 14, 0), (104, 0, 10, 4), (108, 0, 24, -6), (113, 0, 26, 5), (117, 0, 16, 0),
        (122, 0, 22, -5), (128, 0, 18, 2), (132, 0, 16, 0), (139, 0, 10, 9), (141, 0.11, 6, -5), (143, 0, 6, 4), (146,
        0, 8, 0)):
        clave(raiz, "location", f, (DE_PIE[0], DE_PIE[1], DE_PIE[2] + z))
        clave.giro(cuerpo, (f, 0, 0, lado))
        clave.giro(tronco, (f, x, 0, 0))
    clave.giro(cabeza, (101, -4, 0, 30), (104, -14, 0, 40), (109, 20, 0, 50), (113, 24, 0, 36), (117, 4, 0, 34),
        (122, -22, 0, 42), (128, -6, 0, 42), (132, -12, 0, 38))
    clave.giro(cabeza, (139, 10, 0, 22), (142, -22, 0, 6), (146, -12, 0, 10))
    clave.giro(hi, (101, -6, 10, 0), (108, -30, 30, 0), (115, -6, 10, 0), (139, 30, 2, 0), (142, -8, 162, 0),
        (144, -6, 130, 0), (146, -6, 144, 0))
    clave.giro(ci, (101, -14, 0, 0), (139, -54, 0, 0), (142, 0, 0, 0))
    clave.giro(hd, (101, -4, -10, 0), (104, 6, -8, 0), (108, -40, -30, 0), (115, -4, -10, 0), (139, 20, -14, 0),
        (142, -12, -46, 0), (146, -8, -34, 0))
    clave.giro(cd, (101, -14, 0, 0), (139, -14, 0, 0), (142, -100, 0, 0), (146, -90, 0, 0))


def mueve_tumbado(clave, t):
    """Tumbado, mira a quien se acerca y, cuando salta el aro, se vuelve hacia el calendario y levanta la mano."""
    clave.visible(t["raiz"], 51, 100)
    clave.giro(t["cabeza"], (1, 0, 0, 0), (51, 0, 0, 0), (54, 0, 0, 14), (63, 6, 0, -10), (66, 0, 0, 0), (72, 0, 0, 8),
        (79, 8, 0, -26))
    clave.giro(t["cabeza"], (85, 4, 0, -10), (92, 18, 0, -44), (95, 12, 0, -36))
    (_, _), (h, c) = t["brazos"]
    clave.giro(h, (1, -14, -14, 0), (85, -4, -14, 0), (91, -68, -10, 0), (94, -56, -10, 0))
    clave.giro(c, (1, -18, 0, 0), (85, -6, 0, 0), (91, -50, 0, 0), (94, -40, 0, 0))


def build(parent, cfg):
    clave = Claves()
    base(parent, 3.1)
    escena = group("Consulta", parent, Z, (0, 0, deg(GIRO)))
    box(escena, (0, CAMILLA_Y, S + 0.003), (3.24, 1.1, 0.016), REVERSO, 0.006)
    box(escena, (0, CAMILLA_Y, S + 0.007), (3.08, 0.94, 0.016), LAVANDA, 0.006)
    planta(escena, (-2.35, 0.5))
    taburete(escena, (2.05, -1.75))

    cal, tablero, paginas, luces = calendario(escena, cfg.get("angle", GIRO) - GIRO)
    for f in sorted({f0 + d for f0, _ in GOLPES for d in range(-1, 6)} | {1}):
        clave.giro(tablero, (f, vaiven(f), 0, 0))
    mueve_hojas(clave, paginas)
    mueve_aros(clave, aro(cal, "Aro ámbar", amber), aro(cal, "Aro menta", mint), luces)

    cama, ruedas, bolsa = camilla(escena)
    mueve_camilla(clave, cama, ruedas, bolsa)
    mueve_tumbado(clave, tumbado(cama))
    mueve_monitor(clave, *monitor(escena, (2.32, 0.2)))

    bata = figura(escena, "Bata blanca", ESC_B, ice, "#6b3f2a", "#e0a883", bata=True)
    carpeta(bata["brazos"][1][1])
    mueve_bata(clave, bata)
    pac = figura(escena, "Paciente", ESC_P, co, "#332435", "#be7556")
    mueve_paciente(clave, pac, vendajes(pac))

    clave.aplica()
    return dict(ACCIONES)
