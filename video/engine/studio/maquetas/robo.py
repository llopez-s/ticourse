"""El robo en casa, en porcelana, teja y madera (analogía, «imagen · no es el Consorcio»).

A la izquierda, una casa grande en corte: tejado de teja, hastial con ventana y un salón a la vista con la puerta al
fondo. A la derecha, dos mostradores distintos: detrás la comisaría (farol azul, agente con gorra) y delante el seguro
(paraguas violeta, agente y una casita en miniatura). De la casa salen dos caminos de losas, uno a cada mostrador.

- `entra`: la puerta se abre de golpe y queda torcida; se hace la luz y en la pared solo está la marca del cuadro, con
  un cajón colgando. La persona de la casa entra, se para y se sobresalta: se le cae la bolsa. No se ve a nadie más.
- `denuncia`: lleva una hoja azul al primer mostrador; el agente la sella y se enciende el farol.
- `seguro`: (corte, farol y primer camino encendidos) lleva otra hoja, violeta, al segundo mostrador; el paraguas se
  abre sobre la casita. Los dos mostradores quedan activos: un aviso no sustituye al otro.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  entra       1 tiembla el pomo y la puerta se abre de golpe (salta en 5, tope en 8)            reposo 12-13
             14 luz (fija desde 17): marca del cuadro con esquinas coral; el cajón cae (21)     reposo 24-25
             26 la persona aparece en la puerta (29), entra y mira la pared                     reposo 37-38
             39 salta, se lleva las manos a la cabeza (42) y la bolsa cae (44)                  reposo 47-50
  denuncia   51 levanta la hoja azul (arriba en 57) y la baja al pecho                          reposo 61-62
             63 va hasta la comisaría; las losas se encienden                                   reposo 75-76
             77 deja la hoja en el atril (apoya en 82)                                          reposo 85-86
             87 sube el sello y golpea (92); se enciende el farol (93)                          reposo 97-100
  seguro    101 saca otra hoja, la violeta, y la alza a un lado (arriba en 107)                 reposo 111-112
            113 va hasta el seguro por el otro camino                                           reposo 125-126
            127 deja la hoja en el atril (apoya en 132); la agente coge la corredera            reposo 135-136
            137 se abre el paraguas (abierto en 143), la casita da un salto y se ilumina        reposo 147-150

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, hypot, pi, sin, sqrt, tan, radians as deg
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring, rims
from props import spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (7.0, 1.1, -24, 20)
ACCIONES = dict(entra=[1, 50], denuncia=[51, 100], seguro=[101, 150])
# La marca se ve con la luz dada; la hoja, sellada y sin el sello encima; el paraguas, ya abierto.
LATE_ANCHORS = {"hueco": 17, "denuncia": 97, "seguro": 143}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "casa": (-1.1307, 0.6567, 2.56),  # la ventana del hastial (siempre)
    "hueco": (-0.173, 0.9637, 1.53),  # la marca del cuadro (desde 17)
    "comisaria": (1.1093, 0.8197, 2.36),  # el farol (siempre; encendido desde 93)
    "aseguradora": (1.6691, -1.783, 0.72),  # el emblema del mostrador (siempre; aro menta desde 143)
    "entra": (-1.4489, 1.5646, 1.25),  # el vano de la puerta (8-27; después, la persona está delante)
    "denuncia": (1.35, 0.3278, 1.1964),  # la hoja en el atril (97-150, ya sellada)
    "seguro": (1.8306, -1.6907, 2.5),  # la cúpula abierta, por delante (143-150)
    "foco": (0.0914, -0.0407, 1.35),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["seguro"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

MARFIL = "#f0dfb8"
TEJA, TEJA_2, TEJA_3 = "#b8481d", "#cc5d2a", "#9c3a17"
MADERA, MADERA_2, NOGAL = "#a96a35", "#935828", "#6d3f1d"
PARED, PARED_LUZ, RAYA = "#264457", "#4d8598", "#5f99aa"
AZUL = "#2c5fd0"
OSCURO = "#08615a"  # verde azulado: se lee sobre papel y sobre menta
HOJA = "#3f8f78"

# La casa: eje del tejado, muros y piso.
CX, MEDIO = -1.3, 1.5
PISO = S + 0.1
FONDO, FRENTE, CORTE = 0.84, -0.52, 0.24  # cara de la pared del fondo, borde del piso y plano del hastial
TECHO = 2.2
CUMBRE, ALERO, PENDIENTE = 3.12, 1.6, 28.5
# La puerta, en la pared del fondo: bisagra abajo a la izquierda. El hueco del cuadro, sobre el sofá.
BISAGRA, HOJA_W, HOJA_H = (-2.3, FONDO - 0.01, PISO + 0.015), 0.68, 1.45
HUECO, HUECO_W, HUECO_H = (-0.55, FONDO, 1.53), 0.8, 0.58
COMODA = (-1.27, 0.62)
# Los dos atriles: centro de la hoja apoyada e inclinación desde la horizontal.
ATRIL_1, ATRIL_2, INCL = (1.1, 0.86, 1.18), (1.96, -0.72, 1.18), 35
NORMAL = (0, -sin(deg(INCL)), cos(deg(INCL)))
HOJA_A, HOJA_B = 0.42, 0.54  # ancho y alto de las hojas
FAROL = (0.68, 1.2, 2.36)
MASTIL, CUPULA = (2.36, -0.38), 2.66  # pie del paraguas y altura de su punta
CASITA = (2.57, -0.68, 1.22)
E = 1.05  # escala de las personas


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def desgira(v, r):
    """La inversa de `gira` cuando no hay giro en y."""
    return gira(gira(v, (0, 0, -r[2])), (-r[0], 0, 0))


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


def por_accion(entra, denuncia, seguro):
    """Una función de la pose por acción: en cada corte se salta de una a otra. Admite listas de claves o un valor."""
    partes = [curva(*p) if isinstance(p, list) else (lambda f, p=p: p) for p in (entra, denuncia, seguro)]
    return lambda f: partes[(f > 50) + (f > 100)](f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada."""
    x, y, z = HUECO
    escena = dict(
        casa=(CX, CORTE - 0.1, 2.56),
        hueco=(x, y - 0.03, z),
        comisaria=FAROL,
        aseguradora=(2.25, -0.95, 0.72),
        entra=(BISAGRA[0] + HOJA_W / 2, FONDO, 1.25),
        denuncia=suma(ATRIL_1, NORMAL, 0.02),
        seguro=(MASTIL[0], MASTIL[1] - 0.42, CUPULA - 0.16),
        foco=(0.1, 0.0, 1.35),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: 1 if any(a <= f <= b for a, b in tramos) else HIDE)


def enciende(ob, desde, hasta=FIN):
    """Aparece en la pose `desde` con un salto que se asienta, y sigue encendido hasta `hasta`."""
    salto = (0.4, 0.85, 1.14, 0.97, 1)
    graba(ob, "scale", lambda f: salto[min(f - desde, 4)] if desde <= f <= hasta else HIDE)


class Persona:
    """Persona con las proporciones de `piezas.persona`, con piernas, brazos y cuello articulados. Los brazos apuntan
    a un punto de la escena en cada pose, así la mano toca lo que lleva."""

    BRAZO = 0.42

    def __init__(self, parent, nombre, chaqueta, pelo, piel, detalle=ice):
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, Z, Z, E)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", c, (s * 0.1, 0, 0.48))
            cyl(p, (0, 0, -0.24), 0.085, 0.48, CARA, 0.04, top=0.09)
            box(p, (0, -0.04, -0.44), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append(p)
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
        for s in (-1, 1):
            b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, -0.18), 0.066, 0.36, chaqueta, 0.03)
            ball(b, (0, 0, -self.BRAZO), 0.074, piel)
            self.brazos.append(b)
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0, alto=lambda f: 0):
        """sitio (x, y), giro e inclinación del cuerpo, mirada (cabeceo, lado), apertura de piernas y altura."""
        self.sitio, self.giro, self.inclina, self.paso, self.alto = sitio, giro, inclina, paso, alto
        graba(self.raiz, "location", self.apoyo)
        graba(self.cuerpo, "rotation_euler", lambda f: (deg(inclina(f)), 0, deg(giro(f))))
        graba(self.cabeza, "rotation_euler", lambda f: (deg(mira(f)[0]), 0, deg(mira(f)[1])))
        for s, p in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(s * paso(f) - inclina(f)), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def apoyo(self, f):
        """Origen del cuerpo: la cadera no se mueve al inclinarse y el pie más bajo toca el suelo al andar."""
        a = deg(self.paso(f))
        cadera = (0, 0, 0.48 * E)
        pie = E * (0.16 * abs(sin(a)) + 0.48 * cos(a) - 0.48)
        return suma((*self.sitio(f), S + self.alto(f) + pie), suma(cadera, gira(cadera, self.vuelta(f)), -1))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar) en la escena."""
        return suma(self.apoyo(f), gira(tuple(E * c for c in p), self.vuelta(f)))

    def mano(self, i, destino):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la de -x; 1, la de +x)."""

        def brazo(f):
            hombro = self.punto(((-0.24, 0.24)[i], -0.02, 0.86), f)
            d = desgira(suma(destino(f), hombro, -1), self.vuelta(f))
            n = max(largo(d), 1e-6)
            return (-acos(max(-1, min(1, -d[2] / n))), 0, atan2(d[0], -d[1])), n / E / self.BRAZO

        graba(self.brazos[i], "rotation_euler", lambda f: brazo(f)[0])
        graba(self.brazos[i], "scale", lambda f: (1, 1, min(max(brazo(f)[1], 0.42), 1.4)))


# Piezas ----------------------------------------------------------------------------------------------


def barra(par, a, b, y, ancho, fondo, color):
    """Barra de frente entre dos puntos (x, z)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    box(par, ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), (hypot(dx, dz) + ancho * 0.8, fondo, ancho), color, 0.012,
        (0, -atan2(dz, dx), 0))


def visto(par, x, y, z, k, color, ancho=0.075, fondo=0.02):
    """Marca de visto de frente, centrada en (x, z)."""
    a, b, c = (x - 0.17 * k, z), (x - 0.05 * k, z - 0.12 * k), (x + 0.18 * k, z + 0.14 * k)
    barra(par, a, b, y, ancho * k, fondo, color)
    barra(par, b, c, y, ancho * k, fondo, color)


def marco(par, x, y, z, w, h, grosor, color, fondo=0.03):
    for s in (-1, 1):
        box(par, (x, y, z + s * h / 2), (w + grosor, fondo, grosor), color, 0.01)
        box(par, (x + s * w / 2, y, z), (grosor, fondo, h - grosor), color, 0.01)


def escudo(par, pos, k, color):
    """Escudo liso de frente: bloque y punta."""
    g = group("Escudo", par, pos, Z, k)
    box(g, (0, 0, 0.1), (0.5, 0.08, 0.32), color, 0.04)
    box(g, (0, 0, -0.06), (0.354, 0.08, 0.354), color, 0.03, (0, deg(45), 0))
    return g


def faldon(par, medio, hondo, filas, trozos, r):
    """Las dos aguas de un tejado con la cumbrera en el origen: tabla de madera y canales de teja árabe."""
    a = deg(PENDIENTE)
    caida = medio / cos(a)
    paso = hondo / filas
    for s in (-1, 1):
        g = group("Faldón", par, Z, (0, s * a, 0))
        box(g, (s * caida / 2, 0, -r * 0.9), (caida, hondo, r * 0.9), NOGAL, r * 0.25)
        for i in range(filas):
            for k in range(trozos):
                tono = (TEJA, TEJA_2, TEJA, TEJA_3)[(i * 3 + k * 2 + (s > 0)) % 4]
                ancha, fina = r * 1.06, r * 0.86
                cyl(g, (s * caida * (k + 0.5) / trozos, (i - (filas - 1) / 2) * paso, 0),
                    fina if s > 0 else ancha, caida / trozos * 1.04, tono, r * 0.2, (0, pi / 2, 0), n=20,
                    top=ancha if s > 0 else fina)
    cyl(par, (0, 0, r * 0.75), r * 1.35, hondo * 1.04, TEJA_3, r * 0.3, FRONT, n=28)


def hacer_casa(escena):
    """La casa en corte. Devuelve sus partes animables."""
    g = group("Casa", escena)
    izq, der = CX - MEDIO, CX + MEDIO
    # Cimiento, hilada de ladrillo y tarima.
    hondo = 0.94 - FRENTE
    box(g, (CX, FRENTE + hondo / 2, S + 0.035), (2 * MEDIO, hondo, 0.07), CARA, 0.02)
    for i in range(12):
        box(g, (izq + 0.125 + i * 0.25, FRENTE - 0.005, S + 0.045), (0.235, 0.05, 0.085),
            (TEJA_2, TEJA, TEJA_3)[i % 3], 0.014)
    for i in range(7):
        box(g, (CX, FRENTE + 0.115 + i * 0.195, PISO - 0.02), (2 * MEDIO - 0.02, 0.188, 0.04),
            MADERA if i % 2 else MADERA_2, 0.008)
        for x in (izq + 0.3 + (i % 3) * 0.2, der - 0.35 - (i % 2) * 0.3):
            cyl(g, (x, FRENTE + 0.115 + i * 0.195, PISO + 0.001), 0.012, 0.006, NOGAL, 0.002, n=12)
    # Muros laterales: enteros al fondo y en escalera hacia el frente, con el ladrillo visto en el corte.
    for x in (izq + 0.05, der - 0.05):
        box(g, (x, (CORTE + 0.94) / 2, (PISO + TECHO) / 2), (0.1, 0.94 - CORTE, TECHO - PISO), MARFIL, 0.012)
        box(g, (x, CORTE - 0.006, (PISO + TECHO) / 2), (0.104, 0.03, TECHO - PISO), TEJA, 0.01)
        for k, (y, alto) in enumerate(((0.12, 0.86), (-0.07, 0.56), (-0.26, 0.3))):
            box(g, (x, y, PISO + alto / 2), (0.1, 0.2, alto), MARFIL, 0.012)
            box(g, (x, y, PISO + alto + 0.02), (0.112, 0.205, 0.05), (TEJA_2, TEJA)[k % 2], 0.014)
    # Pared del fondo, con el vano de la puerta.
    x0, x1 = BISAGRA[0], BISAGRA[0] + HOJA_W
    alto_vano = BISAGRA[2] + HOJA_H + 0.015
    trozos = ((izq + 0.1, x0, PISO, TECHO), (x1, der - 0.1, PISO, TECHO), (x0, x1, alto_vano, TECHO))
    for a, b, z0, z1 in trozos:
        box(g, ((a + b) / 2, FONDO + 0.05, (z0 + z1) / 2), (b - a, 0.1, z1 - z0), PARED, 0.004)
    clara = group("Pared iluminada", g)
    for a, b, z0, z1 in trozos:
        box(clara, ((a + b) / 2, FONDO - 0.004, (z0 + z1) / 2), (b - a, 0.012, z1 - z0), lit(PARED_LUZ, 0.3), 0.003)
    for i in range(9):
        box(clara, (x1 + 0.14 + i * 0.185, FONDO - 0.011, (PISO + TECHO) / 2), (0.03, 0.006, TECHO - PISO),
            lit(RAYA, 0.35), 0.002)
    for a, b in ((izq + 0.1, x0 - 0.05), (x1 + 0.05, der - 0.1)):
        box(g, ((a + b) / 2, FONDO - 0.02, PISO + 0.05), (b - a, 0.03, 0.1), MARFIL, 0.01)
    # Cerco de la puerta, bisagras y cerradero roto.
    for x in (x0 - 0.025, x1 + 0.025):
        box(g, (x, FONDO - 0.02, (PISO + alto_vano) / 2), (0.06, 0.07, alto_vano - PISO), NOGAL, 0.014)
    box(g, ((x0 + x1) / 2, FONDO - 0.02, alto_vano + 0.025), (HOJA_W + 0.11, 0.07, 0.06), NOGAL, 0.014)
    for z in (0.3, 1.2):
        cyl(g, (x0, FONDO - 0.06, PISO + z), 0.022, 0.12, brass(gold), 0.006, n=16)
    roto = group("Cerradero roto", g, (x1 + 0.015, FONDO - 0.065, PISO + 0.72))
    box(roto, Z, (0.07, 0.03, 0.2), lit(coral, 1.6), 0.01, (0, deg(7), 0))
    box(roto, (0.035, -0.005, 0.12), (0.03, 0.03, 0.12), NOGAL, 0.008, (0, deg(24), 0))
    # Techo, viga, hastial de tablas y ventana.
    box(g, (CX, (CORTE + 0.94) / 2, TECHO + 0.025), (2 * MEDIO, 0.94 - CORTE, 0.05), MADERA_2, 0.01)
    box(g, (CX, CORTE, TECHO + 0.005), (2 * MEDIO + 0.06, 0.09, 0.12), NOGAL, 0.02)
    for i in range(7):
        box(g, (izq + 0.3 + i * 0.4, CORTE - 0.05, TECHO + 0.005), (0.07, 0.03, 0.07), brass(gold), 0.012)
    for i in range(8):
        z = TECHO + 0.115 + i * 0.1
        medio = (CUMBRE - 0.06 - z) / tan(deg(PENDIENTE)) - 0.02
        if medio > 0.05:
            box(g, (CX, CORTE + 0.03, z), (2 * medio, 0.05, 0.108), MARFIL if i % 2 else PORCELANA, 0.014,
                (deg(-5), 0, 0))
    box(g, (CX, CORTE + 0.35, 2.5), (1.3, 0.3, 0.5), CARA, 0.02)
    v = group("Ventana", g, (CX, CORTE - 0.03, 2.56))
    box(v, Z, (0.5, 0.05, 0.42), PARED, 0.01)
    luz = group("Ventana encendida", v, (0, -0.02, 0))
    box(luz, Z, (0.48, 0.03, 0.4), lit("#ffc766", 1.5), 0.008)
    marco(v, 0, -0.045, 0, 0.5, 0.42, 0.055, NOGAL, 0.05)
    box(v, (0, -0.045, 0), (0.035, 0.04, 0.4), NOGAL, 0.01)
    box(v, (0, -0.045, 0.02), (0.48, 0.04, 0.03), NOGAL, 0.01)
    box(v, (0, -0.08, -0.245), (0.66, 0.12, 0.05), MADERA, 0.015)
    for s in (-1, 1):  # contraventanas
        c = group("Contraventana", v, (s * 0.28, -0.04, 0), (0, 0, deg(s * 14)))
        box(c, (s * 0.09, 0, 0), (0.17, 0.035, 0.42), MADERA, 0.012)
        for k in range(4):
            box(c, (s * 0.09, -0.02, -0.135 + k * 0.09), (0.12, 0.014, 0.035), MADERA_2, 0.005)
    # Tejado y chimenea.
    t = group("Tejado", g, (CX, (CORTE - 0.06 + 0.95) / 2, CUMBRE))
    faldon(t, ALERO, 0.95 - CORTE + 0.06, 7, 5, 0.062)
    box(g, (CX - 0.86, 0.62, 2.98), (0.26, 0.24, 0.66), TEJA_2, 0.02)
    for k in range(3):
        box(g, (CX - 0.86, 0.62, 2.84 + k * 0.15), (0.266, 0.246, 0.016), MARFIL, 0.004)
    box(g, (CX - 0.86, 0.62, 3.33), (0.34, 0.32, 0.06), PORCELANA, 0.02)
    for s in (-1, 1):
        cyl(g, (CX - 0.86 + s * 0.065, 0.62, 3.4), 0.05, 0.1, TEJA_3, 0.012, n=20)

    # La hoja de la puerta: el origen es su esquina inferior, junto a la bisagra.
    p = group("Puerta", g, BISAGRA)
    box(p, (HOJA_W / 2, 0, HOJA_H / 2), (HOJA_W - 0.01, 0.055, HOJA_H), MADERA, 0.016)
    for lado in (-1, 1):  # las dos caras, con cuarterones, montante de vidrio y pomo
        for x in (0.19, 0.49):
            for z, h in ((0.33, 0.46), (0.84, 0.36)):
                box(p, (x, lado * 0.03, z), (0.22, 0.016, h), MADERA_2, 0.007)
                box(p, (x, lado * 0.036, z), (0.14, 0.018, h - 0.1), MADERA, 0.008)
        box(p, (HOJA_W / 2, lado * 0.03, 1.23), (0.5, 0.014, 0.24), NIEBLA, 0.006)
        box(p, (HOJA_W / 2, lado * 0.036, 1.23), (0.03, 0.018, 0.24), NOGAL, 0.006)
    pomo = group("Pomo", p, (0.6, 0, 0.66))
    for lado in (-1, 1):
        box(pomo, (0, lado * 0.034, 0), (0.07, 0.02, 0.2), brass(gold), 0.008)
        ball(pomo, (0, lado * 0.075, 0.02), 0.045, brass(gold), n=16)
    astilla = group("Astilla", p, (HOJA_W - 0.02, 0, 0.72))
    box(astilla, Z, (0.05, 0.07, 0.22), lit(coral, 1.6), 0.01, (0, deg(-9), 0))

    # La marca del cuadro: rectángulo claro, esquinas coral, clavo y cordel roto.
    hx, hy, hz = HUECO
    marca = group("Marca del cuadro", g, (hx, hy, hz))
    box(marca, (0, -0.016, 0), (HUECO_W + 0.05, 0.008, HUECO_H + 0.05), "#2f5566", 0.003)
    box(marca, (0, -0.022, 0), (HUECO_W, 0.01, HUECO_H), lit("#ffedcc", 0.95), 0.004)
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * (HUECO_W / 2 + 0.005), sz * (HUECO_H / 2 + 0.005)
            box(marca, (x - sx * 0.075, -0.035, z), (0.19, 0.03, 0.045), lit(coral, 1.5), 0.01)
            box(marca, (x, -0.035, z - sz * 0.06), (0.045, 0.03, 0.16), lit(coral, 1.5), 0.01)
    cyl(g, (hx, hy - 0.045, hz + 0.2), 0.024, 0.07, brass(gold), 0.006, FRONT, n=16)
    cordel = group("Cordel", g, (hx, hy - 0.07, hz + 0.2))
    line(cordel, [(0, 0, 0), (-0.05, -0.005, -0.1), (-0.035, -0.005, -0.2), (-0.075, -0.005, -0.27)], 0.011, NOGAL,
         soft=True)
    line(cordel, [(0, 0, 0), (0.035, -0.005, -0.07), (0.07, -0.005, -0.13)], 0.011, NOGAL, soft=True)

    # Sofá, alfombra y cojines (uno por el suelo).
    s = group("Sofá", g, (-0.52, 0.5, PISO))
    for x in (-0.44, 0.44):
        for y in (-0.16, 0.18):
            cyl(s, (x, y, 0.03), 0.028, 0.06, NOGAL, 0.008, n=16)
    box(s, (0, 0, 0.14), (1.06, 0.46, 0.16), MARFIL, 0.05)
    for x in (-0.22, 0.22):
        box(s, (x, -0.02, 0.26), (0.43, 0.42, 0.13), "#f7ead0", 0.05)
        box(s, (x, 0.18, 0.45), (0.43, 0.14, 0.32), "#f7ead0", 0.06)
    box(s, (0, 0.24, 0.4), (1.06, 0.12, 0.48), MARFIL, 0.05)
    for x in (-0.5, 0.5):
        box(s, (x, 0, 0.27), (0.13, 0.48, 0.34), MARFIL, 0.055)
    box(s, (0.27, 0.06, 0.43), (0.26, 0.1, 0.24), TEJA_2, 0.045, (deg(-18), deg(14), 0))
    cyl(g, (-0.62, -0.08, PISO + 0.006), 0.42, 0.014, "#d98e54", 0.005, n=64)
    ring(g, (-0.62, -0.08, PISO + 0.014), 0.34, 0.014, MARFIL)
    box(g, (-0.3, -0.16, PISO + 0.065), (0.27, 0.25, 0.1), TEJA_2, 0.045, (deg(8), 0, deg(28)))

    # Cómoda con lámpara; el cajón de arriba cuelga en `entra`.
    c = group("Cómoda", g, (*COMODA, PISO))
    for x in (-0.17, 0.17):
        for y in (-0.12, 0.14):
            cyl(c, (x, y, 0.03), 0.024, 0.06, brass(gold), 0.006, n=16)
    box(c, (0, 0.02, 0.32), (0.46, 0.36, 0.54), MADERA, 0.025)
    box(c, (0, 0.01, 0.6), (0.5, 0.42, 0.04), NOGAL, 0.015)
    box(c, (0, -0.162, 0.48), (0.4, 0.012, 0.15), ink, 0.004)
    for k, z in enumerate((0.16, 0.32)):
        box(c, (0, -0.17 - 0.03 * k, z), (0.4, 0.04 + 0.06 * k, 0.14), MADERA_2, 0.012)
        ball(c, (0, -0.205 - 0.06 * k, z), 0.026, brass(gold), n=14)
    cajon = group("Cajón", c, (0, -0.17, 0.43))
    box(cajon, (0, 0.14, 0.012), (0.36, 0.32, 0.024), MARFIL, 0.006)
    for x in (-0.18, 0.18):
        box(cajon, (x, 0.14, 0.06), (0.02, 0.32, 0.11), MARFIL, 0.006)
    box(cajon, (0, -0.015, 0.055), (0.42, 0.04, 0.16), MADERA_2, 0.012)
    ball(cajon, (0, -0.05, 0.055), 0.03, brass(gold), n=14)
    ropa = group("Ropa revuelta", cajon)
    box(ropa, (-0.09, 0.0, 0.14), (0.15, 0.12, 0.04), violet, 0.015)
    box(ropa, (-0.09, -0.052, 0.07), (0.15, 0.02, 0.16), violet, 0.008)
    box(ropa, (0.09, 0.1, 0.12), (0.13, 0.16, 0.06), PORCELANA, 0.025, (0, deg(8), 0))
    lampara = group("Lámpara", c, (0, 0.04, 0.62))
    cyl(lampara, (0, 0, 0.015), 0.09, 0.03, brass(gold), 0.01, n=32)
    cyl(lampara, (0, 0, 0.14), 0.022, 0.24, brass(gold), 0.006, n=20)
    ball(lampara, (0, 0, 0.1), 0.05, CELESTE, n=20)
    cyl(lampara, (0, 0, 0.34), 0.18, 0.24, "#c9b48a", 0.012, n=40, top=0.11)
    foco = group("Pantalla encendida", lampara, (0, 0, 0.34))
    cyl(foco, Z, 0.188, 0.25, lit("#ffd27a", 3.2), 0.012, n=40, top=0.117)
    return dict(puerta=p, pomo=pomo, astilla=astilla, roto=roto, clara=clara, ventana=luz, marca=marca, cordel=cordel,
                cajon=cajon, ropa=ropa, lampara=lampara, foco=foco)


def hacer_mostrador(par, x, y, ancho, color, atril_x, atril_w):
    """Mueble de porcelana con encimera de madera y un atril inclinado donde se apoya la hoja."""
    g = group("Mostrador", par)
    box(g, (x, y, S + 0.04), (ancho - 0.06, 0.42, 0.08), CARA, 0.02)
    box(g, (x, y, S + 0.34), (ancho, 0.46, 0.54), PORCELANA, 0.05)
    for s in (-1, 1):
        box(g, (x + s * (ancho / 2 - 0.13), y - 0.232, S + 0.34), (0.13, 0.025, 0.4), color, 0.012)
        for z in (0.18, 0.5):
            cyl(g, (x + s * (ancho / 2 - 0.13), y - 0.248, S + z), 0.018, 0.014, brass(gold), 0.004, FRONT, n=14)
    box(g, (x, y, S + 0.63), (ancho + 0.06, 0.52, 0.05), MADERA, 0.018)
    box(g, (x, y - 0.255, S + 0.595), (ancho, 0.015, 0.018), brass(gold), 0.005)
    a = group("Atril", g, (atril_x, y, ATRIL_1[2]), (deg(INCL), 0, 0))
    box(a, (0, 0, -0.035), (atril_w, 0.6, 0.05), MADERA_2, 0.016)
    box(a, (0, 0, -0.008), (atril_w - 0.06, 0.55, 0.008), CARA, 0.003)
    box(a, (0, -0.295, 0.005), (atril_w, 0.03, 0.06), brass(gold), 0.01)
    for s in (-1, 1):  # patas del atril
        box(g, (atril_x + s * (atril_w / 2 - 0.05), y + 0.17, S + 0.77), (0.05, 0.05, 0.26), NOGAL, 0.012)
    return g


def emblema(par, pos, color):
    """Placa redonda en la cara del mostrador. Devuelve el grupo del símbolo y el aro que se enciende."""
    g = group("Emblema", par, pos)
    cyl(g, (0, 0.012, 0), 0.2, 0.03, color, 0.008, FRONT, n=48)
    ring(g, (0, 0, 0), 0.2, 0.018, rims, rot=FRONT)
    aro = group("Aro encendido", g, (0, -0.008, 0))
    ring(aro, Z, 0.205, 0.034, lit(mint, 2.2), rot=FRONT)
    return g, aro


def hacer_comisaria(escena):
    g = group("Comisaría", escena)
    # Panel del fondo, con cabecera azul.
    box(g, (1.36, 1.62, S + 0.9), (1.0, 0.08, 1.76), PORCELANA, 0.03)
    box(g, (1.36, 1.575, S + 1.64), (1.0, 0.05, 0.24), AZUL, 0.02)
    for k in range(3):
        box(g, (1.36, 1.572, S + 0.55 + k * 0.3), (0.86, 0.014, 0.02), CELESTE, 0.005)
    hacer_mostrador(g, 1.3, 0.86, 0.96, AZUL, 1.3, 0.94)
    e, aro = emblema(g, (1.3, 0.612, S + 0.34), CARA)
    escudo(e, (0, -0.02, 0.0), 0.42, ice)
    escudo(e, (0, -0.04, 0.005), 0.24, AZUL)
    # Farol azul en su poste.
    x, y, z = FAROL
    cyl(g, (x, y, S + 0.03), 0.13, 0.06, CARA, 0.02, n=40)
    cyl(g, (x, y, S + 0.12), 0.07, 0.14, rims, 0.02, n=32)
    cyl(g, (x, y, (S + z - 0.2) / 2), 0.034, z - 0.2 - S, CARA, 0.008, n=28)
    for h in (0.9, 1.7):
        cyl(g, (x, y, S + h), 0.05, 0.05, brass(gold), 0.012, n=28)
    f = group("Farol", g, (x, y, z))
    box(f, (0, 0, -0.2), (0.24, 0.24, 0.05), CARA, 0.015)
    box(f, (0, 0, 0), (0.25, 0.25, 0.36), "#24479a", 0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(f, (sx * 0.135, sy * 0.135, 0), (0.03, 0.03, 0.38), CARA, 0.008)
    box(f, (0, 0, 0.2), (0.36, 0.36, 0.045), CARA, 0.015)
    cyl(f, (0, 0, 0.265), 0.16, 0.09, CARA, 0.015, n=32, top=0.05)
    ball(f, (0, 0, 0.33), 0.04, brass(gold), n=16)
    luz = group("Farol encendido", f)
    box(luz, Z, (0.262, 0.262, 0.35), lit("#4f93ff", 3.4), 0.03)
    for a in (-30, 0, 30, 150, 180, 210):  # destellos a los dos lados, de frente
        a = deg(a)
        box(luz, (0.33 * cos(a), -0.05, 0.38 * sin(a)), (0.14, 0.03, 0.04), lit("#8fbcff", 2.6), 0.01, (0, -a, 0))
    # Sello: base en el origen y mango hacia arriba.
    sello = group("Sello", g)
    box(sello, (0, 0, 0.03), (0.22, 0.22, 0.06), CARA, 0.015)
    box(sello, (0, 0, 0.07), (0.17, 0.17, 0.03), brass(gold), 0.01)
    cyl(sello, (0, 0, 0.14), 0.035, 0.14, MADERA, 0.01, n=24)
    ball(sello, (0, 0, 0.24), 0.07, MADERA, n=20)
    t = group("Tampón", g, suma(suma(ATRIL_1, (0.42, 0, 0)), NORMAL, 0.012), (deg(INCL), 0, 0))
    box(t, (0, 0, 0.005), (0.25, 0.25, 0.03), AZUL, 0.01)
    return aro, luz, sello


# Perfil de la cúpula: radio y caída desde la punta.
PERFIL = ((0.03, 0.0), (0.2, -0.04), (0.38, -0.12), (0.53, -0.235), (0.63, -0.36))


def hacer_paraguas(par):
    """Paraguas en su mástil. La cúpula se pliega al estrecharla y alargarla desde la punta."""
    g = group("Paraguas", par, (*MASTIL, 0))
    cyl(g, (0, 0, S + 0.68), 0.11, 0.06, CARA, 0.02, n=36)
    cyl(g, (0, 0, S + 0.73), 0.06, 0.08, brass(gold), 0.015, n=28)
    cyl(g, (0, 0, (S + 0.7 + CUPULA) / 2), 0.026, CUPULA - S - 0.7, rims, 0.006, n=24)
    cyl(g, (0, 0, CUPULA + 0.05), 0.022, 0.14, brass(gold), 0.006, n=20, top=0.01)
    corredera = group("Corredera", g)
    cyl(corredera, Z, 0.05, 0.12, brass(gold), 0.012, n=28)
    cyl(corredera, (0, 0, 0.07), 0.07, 0.025, CARA, 0.008, n=28)
    c = group("Cúpula", g, (0, 0, CUPULA))
    for k, ((r0, z0), (r1, z1)) in enumerate(zip(PERFIL, PERFIL[1:])):
        cyl(c, (0, 0, (z0 + z1) / 2), r1, z0 - z1 + 0.004, "#c9b8ff" if k == 2 else violet, 0.003, n=48, top=r0)
    for k in range(8):
        a = 2 * pi * (k + 0.5) / 8
        line(c, [((r + 0.004) * cos(a), (r + 0.004) * sin(a), z + 0.006) for r, z in PERFIL], 0.013, PORCELANA,
             soft=True)
        r, z = PERFIL[-1]
        ball(c, (r * cos(a), r * sin(a), z), 0.026, brass(gold), n=12)
    r, z = PERFIL[-1]
    ring(c, (0, 0, z + 0.004), r, 0.018, PORCELANA)
    return c, corredera


def hacer_casita(par):
    """La casa en miniatura, con su tejado de teja. Devuelve el grupo y su luz."""
    x, y, z = CASITA
    cyl(par, (x, y, z - 0.1), 0.2, 0.18, PORCELANA, 0.02, n=48, top=0.23)
    cyl(par, (x, y, z - 0.015), 0.25, 0.03, brass(gold), 0.008, n=48)
    g = group("Casita", par, CASITA, (0, 0, deg(-8)))
    box(g, (0, 0, 0.12), (0.34, 0.26, 0.24), MARFIL, 0.015)
    for k in range(3):
        box(g, (0, -0.115, 0.255 + k * 0.032), (0.3 - k * 0.11, 0.03, 0.034), PORCELANA, 0.006)
    box(g, (-0.075, -0.135, 0.085), (0.085, 0.02, 0.16), MADERA, 0.008)
    ball(g, (-0.05, -0.15, 0.085), 0.011, brass(gold), n=10)
    box(g, (0.08, -0.135, 0.13), (0.12, 0.02, 0.1), PARED, 0.006)
    faldon(group("Tejadito", g, (0, 0, 0.375)), 0.225, 0.32, 5, 2, 0.032)
    box(g, (-0.11, 0.05, 0.385), (0.05, 0.05, 0.13), TEJA_2, 0.008)
    luz = group("Casita encendida", g, (0.08, -0.142, 0.13))
    box(luz, Z, (0.11, 0.02, 0.09), lit("#ffc766", 2.2), 0.005)
    return g, luz


def hacer_seguro(escena):
    g = group("Seguro", escena)
    hacer_mostrador(g, 2.25, -0.72, 1.18, violet, 1.96, 0.54)
    e, aro = emblema(g, (2.25, -0.968, S + 0.34), CARA)
    for r in (0.03, 0.065, 0.1):  # un paraguas pequeño
        ring(e, (0, -0.02, 0.0), r, 0.02, ice, a0=0, a1=pi, rot=FRONT)
    box(e, (0, -0.02, -0.045), (0.022, 0.02, 0.11), ice, 0.006)
    ring(e, (0.028, -0.02, -0.1), 0.028, 0.011, ice, a0=pi, a1=2 * pi, rot=FRONT)
    cupula, corredera = hacer_paraguas(g)
    casita, luz = hacer_casita(g)
    return aro, cupula, corredera, casita, luz


def hacer_hoja(par, color, dibujo):
    """Hoja de frente, con banda de color y renglones. Devuelve el grupo y la marca que se le pone después."""
    g = group("Hoja", par)
    w, h = HOJA_A, HOJA_B
    box(g, Z, (w, 0.012, h), PORCELANA, 0.005)
    box(g, (0, -0.008, h / 2 - 0.06), (w - 0.02, 0.008, 0.1), color, 0.003)
    if dibujo == "escudo":
        escudo(g, (-w / 2 + 0.075, -0.014, h / 2 - 0.062), 0.14, ice)
    else:
        for r in (0.012, 0.03):
            ring(g, (-w / 2 + 0.075, -0.014, h / 2 - 0.075), r, 0.009, ice, a0=0, a1=pi, rot=FRONT)
        box(g, (-w / 2 + 0.075, -0.014, h / 2 - 0.088), (0.01, 0.008, 0.04), ice, 0.003)
    for i, ancho in enumerate((0.34, 0.28, 0.34, 0.2)):
        box(g, (-w / 2 + 0.04 + ancho / 2, -0.008, 0.11 - i * 0.065), (ancho, 0.006, 0.026), rims, 0.002)
    marca = group("Marca", g, (0.02, -0.014, -0.1))
    return g, marca


def hacer_losas(escena, sitios):
    """Camino de losas; cada una lleva encima su gemela encendida."""
    luces = []
    for x, y in sitios:
        cyl(escena, (x, y, S + 0.012), 0.145, 0.03, NIEBLA, 0.01, n=36)
        luz = group("Losa encendida", escena, (x, y, S + 0.024))
        cyl(luz, Z, 0.15, 0.026, lit(mint, 1.3), 0.008, n=36)
        luces.append(luz)
    return luces


def hacer_bolsa(escena):
    """Bolsa de la compra con pan; cuelga de su asa, que es el origen."""
    b = group("Bolsa", escena)
    box(b, (0, 0, -0.26), (0.25, 0.16, 0.28), "#c89a5f", 0.012)
    box(b, (0, -0.082, -0.27), (0.13, 0.008, 0.1), TEJA_2, 0.003)
    for y in (-0.06, 0.06):
        ring(b, (0, y, -0.12), 0.07, 0.01, NOGAL, a0=0, a1=pi, rot=FRONT)
    cyl(b, (-0.05, 0.0, -0.1), 0.035, 0.2, gold, 0.015, (0, deg(-12), 0), n=20)
    ball(b, (0.06, 0.01, -0.11), (0.06, 0.05, 0.05), HOJA, n=16)
    return b


def hacer_planta(escena, x, y):
    cyl(escena, (x, y, S + 0.17), 0.14, 0.34, TEJA_2, 0.025, n=44, top=0.19)
    cyl(escena, (x, y, S + 0.33), 0.205, 0.06, TEJA, 0.018, n=44)
    cyl(escena, (x, y, S + 0.36), 0.165, 0.025, NOGAL, 0.006, n=36)
    g = group("Planta", escena, (x, y, S + 0.36))
    for i in range(7):
        h = group("Hoja verde", g, Z, (deg(26 if i else 0), 0, 2 * pi * i / 7))
        ball(h, (0, 0, 0.18), (0.06, 0.03, 0.19), (HOJA, "#2b7561")[i % 2])
    return g


# Gestos ----------------------------------------------------------------------------------------------


def pose_hoja(p, f, rel, rz, apoya, atril):
    """Centro y rotación de la hoja que lleva la persona `p`: en la mano hasta que se tiende en el atril."""
    centro = p.punto(rel(f), f)
    t = apoya(f)
    if t > 0:
        centro = suma(mezcla(centro, suma(atril, NORMAL, 0.006), t), (0, 0, 0.2 * 4 * t * (1 - t)))
    return centro, (deg(-(90 - INCL) * t), 0, deg(rz(f) * (1 - t)))


def anima_casa(casa):
    """La puerta, la luz, la marca, el cordel y el cajón: solo se mueven en `entra`."""
    abre = curva((4, 0), (5, 14, "a"), (8, 122, "l"), (10, 102), (12, 112))
    tiembla = {2: 1.5, 3: -0.5, 4: 2.5}
    cae = curva((6, 0), (8, 12), (9, 8), (11, 10))
    graba(casa["puerta"], "rotation_euler", lambda f: (0, deg(cae(f)), -deg(abre(f) + tiembla.get(f, 0))))
    # Al torcerse sube por la bisagra rota y se apoya en la otra esquina.
    graba(casa["puerta"], "location", lambda f: suma(BISAGRA, (0, 0, HOJA_W * sin(deg(cae(f))))))
    graba(casa["pomo"], "rotation_euler", lambda f: (0, deg({2: 22, 3: -22, 4: 26}.get(f, 0)), 0))
    visible(casa["astilla"], (5, FIN))
    visible(casa["roto"], (5, FIN))
    for pieza in ("foco", "clara", "ventana", "marca"):
        visible(casa[pieza], (15, 15), (17, FIN))
    vaiven = temblor((8, 13), (43, 5))
    graba(casa["lampara"], "rotation_euler", lambda f: (0, deg(vaiven(f)), 0))
    cuerda = curva((7, 0), (9, 20), (11, -14), (12, 0), (17, 0), (19, 24), (21, -16), (23, 0), (42, 0), (44, 14),
                   (46, -8), (47, 0))
    graba(casa["cordel"], "rotation_euler", lambda f: (0, deg(cuerda(f)), 0))
    fuera = curva((17, 0), (18, 0.02), (21, -0.25, "a"))
    vuelca = curva((19, 0), (21, 36, "a"), (22, 20), (23, 30), (24, 27))
    graba(casa["cajon"], "location", lambda f: (0, -0.17 + fuera(f), 0.43))
    graba(casa["cajon"], "rotation_euler", lambda f: (deg(vuelca(f)), 0, 0))
    visible(casa["ropa"], (19, FIN))


def anima_bolsa(escena, coge):
    """Cuelga de la mano (`coge`), cae en 44, se vuelca y suelta una naranja que rueda."""
    bolsa = hacer_bolsa(escena)
    visible(bolsa, (26, FIN))
    suelo = (-2.2, -0.36, PISO + 0.4)
    vuelco = curva((44, 0), (46, 94, "a"), (47, 90))

    def sitio(f):
        f = max(f, 26)
        if f <= 41:
            return coge(f)
        if f <= 44:
            return mezcla(coge(41), suelo, ((f - 41) / 3) ** 2)
        x, _, z = gira((-0.125, 0, 0.4), (0, deg(vuelco(f)), 0))  # gira sobre su canto inferior derecho
        return (suelo[0] + 0.125 + x, suelo[1], PISO + z)

    graba(bolsa, "location", sitio)
    graba(bolsa, "rotation_euler", lambda f: (0, deg(vuelco(f)), 0))
    naranja = group("Naranja", escena)
    ball(naranja, Z, 0.062, "#e8862a", n=20)
    ball(naranja, (0, 0, 0.058), 0.014, HOJA, n=10)
    visible(naranja, (45, FIN))
    rueda = curva((44, 0), (47, 1, "d"))
    graba(naranja, "location", lambda f: (-1.78 + 0.72 * rueda(f), -0.36 - 0.02 * rueda(f), PISO + 0.062))
    graba(naranja, "rotation_euler", lambda f: (0, 0.72 * rueda(f) / 0.062, 0))


def anima_vecina(escena):
    """La persona de la casa, sus dos hojas y la bolsa."""
    p = Persona(escena, "Persona de la casa", "#dd9a1f", "#4a2a1c", "#c98a62", MARFIL)
    ball(p.cabeza, (0, 0.2, 0.2), 0.12, "#4a2a1c")  # moño
    boca = group("Boca", p.cabeza, (0, -0.186, 0.055))
    ball(boca, Z, (0.032, 0.014, 0.042), ink, n=16)
    visible(boca, (41, 50))
    visible(p.raiz, (26, FIN))
    salida = (0.12, -1.18)
    junto_1, junto_2, aparte = (0.63, 0.4), (1.38, -0.98), (0.74, -1.45)
    p.anda(
        sitio=por_accion(
            [(26, (-1.25, 1.42)), (29, (-1.96, 1.32)), (35, (-1.93, 0.02), "l"), (39, (-1.93, 0.02)),
             (42, (-1.98, 0.14))],
            [(64, salida), (68, (0.5, -0.85), "l"), (74, junto_1, "l")],
            [(114, salida), (119, (0.7, -1.4), "l"), (124, junto_2, "l"), (138, junto_2), (144, aparte)],
        ),
        giro=por_accion(
            [(26, -80), (28, -70), (30, 0), (34, 0), (37, 62), (39, 62), (43, 18), (46, 24)],
            [(51, 12), (53, 22), (57, -4), (60, 6), (64, 6), (66, 70), (68, 120), (72, 150), (75, 112), (86, 112),
             (90, 92), (93, 92), (96, 60)],
            [(101, 12), (103, -14), (107, 16), (110, 10), (114, 10), (116, 78), (122, 84), (125, 104), (138, 104),
             (142, 70), (146, 52)],
        ),
        inclina=por_accion(
            [(29, 0), (31, 5), (35, 5), (36, -4), (37, 0), (38, 0), (40, 14), (42, -9), (44, 5), (46, 0)],
            [(51, 2), (53, 8), (57, -6), (60, 0), (62, 0), (64, -5), (66, 9), (73, 8), (74, -4), (75, 0), (76, 0),
             (78, -4), (82, 15), (85, 0), (91, 0), (93, -6), (95, 5), (97, 0)],
            [(101, 2), (103, 8), (107, -5), (110, 0), (112, 0), (114, -5), (116, 9), (123, 8), (124, -4), (125, 0),
             (126, 0), (128, -4), (132, 15), (135, 0), (138, 0), (143, -8), (146, -3)],
        ),
        mira=por_accion(
            [(30, (6, 0)), (34, (0, 10)), (37, (-8, 40)), (39, (-8, 40)), (42, (-14, 34)), (46, (2, 8))],
            [(51, (10, 0)), (53, (16, 0)), (57, (-16, 0)), (60, (6, 0)), (63, (6, 0)), (68, (0, 0)), (73, (0, 0)),
             (75, (8, 0)), (77, (8, 0)), (82, (16, -6)), (85, (8, -6)), (87, (8, -6)), (90, (-8, 6)), (92, (6, 6)),
             (94, (-16, -8)), (97, (-12, -10))],
            [(101, (10, 0)), (103, (16, 0)), (107, (-10, 22)), (110, (0, 12)), (113, (0, 12)), (118, (0, 0)),
             (123, (0, 0)), (125, (8, 0)), (127, (8, 0)), (132, (16, -6)), (135, (0, -6)), (137, (0, -6)),
             (143, (-18, 20)), (146, (-12, 22))],
        ),
        paso=por_accion(
            [(26, 16), (28, -20), (30, 20), (32, -20), (34, 18), (35, 8), (36, 0), (40, 0), (42, 14), (44, 0)],
            [(63, 0), (65, 22), (67, -24), (69, 24), (71, -24), (73, 18), (74, 0)],
            [(113, 0), (115, 22), (117, -24), (119, 24), (121, -24), (123, 18), (124, 0), (138, 0), (139, -16),
             (141, 16), (143, -10), (144, 0)],
        ),
        alto=por_accion([(29, 0), (31, 0.1), (40, 0.1), (42, 0.32, "d"), (44, 0.1, "a")], 0, 0),
    )

    # Las dos hojas: azul para la comisaría, violeta para el seguro.
    rel = por_accion(
        (0, -0.46, 0.8),
        [(51, (0, -0.44, 0.8)), (53, (0, -0.4, 0.68)), (57, (0, -0.2, 1.65)), (58, (0, -0.2, 1.65)),
         (61, (0, -0.44, 0.72)),
         (63, (0, -0.44, 0.72)), (66, (0, -0.48, 0.92)), (77, (0, -0.48, 0.92)), (79, (0, -0.42, 1.08))],
        [(101, (0.06, -0.4, 0.86)), (103, (0.0, -0.38, 0.76)), (107, (0.46, -0.2, 1.4)), (109, (0.44, -0.22, 1.34)),
         (113, (0.44, -0.22, 1.34)), (116, (0, -0.48, 0.92)), (127, (0, -0.48, 0.92)), (129, (0, -0.42, 1.08))],
    )
    rz = por_accion(
        0,
        [(51, 8), (57, 0), (64, 0), (68, 28)],
        [(101, 4), (107, 12), (114, 12), (118, 26)],
    )
    tiende = por_accion(0, [(78, 0), (82, 1)], [(128, 0), (132, 1)])
    # Dónde agarra cada mano, en la hoja (x, z): por los lados, o por el canto cercano al andar.
    agarre = (
        por_accion((0, 0), [(58, (-0.2, -0.25)), (61, (-0.2, -0.1))], [(101, (-0.2, -0.12)), (103, (-0.2, -0.2))]),
        por_accion((0, 0), [(58, (0.2, -0.25)), (61, (0.2, -0.1)), (63, (0.2, -0.1)), (66, (-0.12, -0.25)),
                            (77, (-0.12, -0.25)), (82, (0.0, -0.25))],
                   [(101, (0.1, -0.25)), (107, (-0.05, -0.25)), (113, (-0.05, -0.25)), (116, (-0.12, -0.25)),
                    (127, (-0.12, -0.25)), (132, (0.0, -0.25))]),
    )
    # Cuánto toca cada mano la hoja (1) o cuánto hace su gesto (0).
    toca = (
        por_accion(0, [(82, 1), (85, 0)], [(103, 1), (105, 0), (114, 0), (117, 1), (132, 1), (135, 0)]),
        por_accion(0, [(82, 1), (85, 0)], [(132, 1), (135, 0)]),
    )
    gesto = []
    for i, s in ((0, -1), (1, 1)):
        abajo, sien, pecho, arriba = (
            (s * 0.3, -0.08, 0.46), (s * 0.25, -0.12, 1.2), (s * 0.1, -0.27, 0.74), (s * 0.45, -0.16, 1.16),
        )
        balanceo = [(26, abajo)]
        if i:  # la otra mano lleva la bolsa
            balanceo += [(29, suma(abajo, (0, -0.16, 0.05))), (31, suma(abajo, (0, 0.16, 0.05))),
                         (33, suma(abajo, (0, -0.16, 0.05))), (35, abajo)]
        gesto.append(por_accion(
            balanceo + [(38, abajo), (40, suma(abajo, (s * 0.05, -0.1, -0.02))), (42, suma(sien, (s * 0.16, 0, 0.12))),
                        (44, sien)],
            [(91, abajo), (95, suma(pecho, (0, 0, 0.1))), (97, pecho)],
            [(101, abajo), (104, (-0.36, 0.0, 0.56)), (107, (-0.34, -0.06, 0.6)), (126, (-0.34, -0.06, 0.6)),
             (132, abajo), (138, abajo), (140, suma(abajo, (0, -0.1, -0.02))), (144, suma(arriba, (0, 0, 0.1))),
             (146, arriba)],
        ))

    poses, marcas = [], []
    for color, dibujo, desde, hasta, atril in (
        (AZUL, "escudo", 51, 100, ATRIL_1), (violet, "paraguas", 101, FIN, ATRIL_2),
    ):
        h, marca = hacer_hoja(escena, color, dibujo)

        def pose(f, desde=desde, hasta=hasta, atril=atril):
            return pose_hoja(p, min(max(f, desde), hasta), rel, rz, tiende, atril)

        visible(h, (desde, FIN))
        graba(h, "location", lambda f, pose=pose: pose(f)[0])
        graba(h, "rotation_euler", lambda f, pose=pose: pose(f)[1])
        poses.append(pose)
        marcas.append(marca)
    # Sello azul marino en la primera; visto grande en la segunda cuando la agente la acepta.
    ring(marcas[0], Z, 0.125, 0.018, CARA, rot=FRONT)
    visto(marcas[0], 0, -0.004, 0, 0.5, CARA, 0.1, 0.014)
    visible(marcas[0], (92, FIN))
    visto(marcas[1], 0, 0, 0, 0.78, OSCURO, 0.085, 0.014)
    enciende(marcas[1], 140)

    def destino(i):
        def punto(f):
            libre = p.punto(gesto[i](f), f)
            t = toca[i](f)
            if t == 0:
                return libre
            centro, rot = poses[f > 100](f)
            x, z = agarre[i](f)
            return mezcla(libre, suma(centro, gira((x, -0.01, z), rot)), t)

        return punto

    manos = [destino(0), destino(1)]
    for i in (0, 1):
        p.mano(i, manos[i])
    anima_bolsa(escena, manos[0])


def anima_agentes(escena, sello, altura):
    """Quien atiende la comisaría, con su sello, y quien atiende el seguro, con la mano en la corredera."""
    a = Persona(escena, "Agente", "#24479a", "#2b2230", "#a86a48", brass(gold))
    cyl(a.cabeza, (0, 0.01, 0.3), 0.2, 0.1, CARA, 0.02, n=40, top=0.23)  # gorra
    cyl(a.cabeza, (0, 0.01, 0.25), 0.203, 0.035, AZUL, 0.008, n=40)
    cyl(a.cabeza, (0, -0.1, 0.235), 0.17, 0.022, ink, 0.006, (deg(10), 0, 0), n=36)
    escudo(a.cabeza, (0, -0.2, 0.31), 0.13, brass(gold))
    box(escena, (1.2, 1.28, S + 0.04), (0.8, 0.4, 0.08), CARA, 0.02)
    a.anda(
        sitio=lambda f: (1.2, 1.29),
        giro=por_accion([(7, 0), (11, -34), (40, -34), (44, -48), (46, -42)],
                        [(51, -20), (64, -20), (72, -32), (86, -32), (89, -6), (92, -14), (96, 0)],
                        [(115, 0), (123, 8), (140, 8), (145, 4)]),
        inclina=por_accion(0, [(77, 0), (80, 5), (86, 5), (90, 2), (92, 18, "a"), (93, 15), (96, 0)], 0),
        mira=por_accion([(6, (6, 0)), (8, (-10, -20)), (11, (0, -26)), (41, (0, -26)), (44, (-8, -20)), (46, (0, -22))],
                        [(51, (4, -6)), (63, (4, -6)), (70, (2, -24)), (77, (2, -24)), (80, (16, 0)), (86, (16, 0)),
                         (89, (4, 0)), (92, (16, 8)), (94, (14, 4)), (96, (-4, -6))],
                        [(101, (2, 0)), (116, (2, 0)), (123, (6, 30)), (139, (6, 30)), (143, (-10, 22)),
                         (146, (0, 26))]),
        alto=lambda f: 0.08,
    )
    tampon = suma(suma(ATRIL_1, (0.42, 0, 0)), NORMAL, 0.03)
    papel = suma(suma(ATRIL_1, gira((0.02, 0, -0.1), (deg(INCL - 90), 0, 0))), NORMAL, 0.016)
    viaje = por_accion(
        tampon,
        [(86, tampon), (88, suma(tampon, (-0.06, 0.06, 0.24))), (90, suma(papel, (0.12, 0.05, 0.42))),
         (91, suma(papel, (0.09, 0.04, 0.38)), "l"), (92, papel, "a"), (93, papel),
         (95, suma(tampon, (-0.06, 0.04, 0.2))),
         (97, tampon)],
        tampon,
    )
    ladea = por_accion(INCL, [(86, INCL), (90, 6), (92, INCL, "a")], INCL)
    graba(sello, "location", viaje)
    graba(sello, "rotation_euler", lambda f: (deg(ladea(f)), 0, 0))
    a.mano(1, lambda f: suma(viaje(f), gira((0, 0, 0.22), (deg(ladea(f)), 0, 0))))
    saluda = por_accion(0, [(93, 0), (96, 1.08), (97, 1)], 0)
    a.mano(0, lambda f: a.punto(mezcla((-0.3, -0.08, 0.46), (-0.2, -0.2, 1.22), saluda(f)), f))

    b = Persona(escena, "Agente del seguro", violet, "#8a4b2a", "#e0ab86")
    for s in (-1, 1):
        ball(b.cabeza, (s * 0.17, 0.05, 0.1), (0.07, 0.11, 0.15), "#8a4b2a")  # melena corta
        ring(b.cabeza, (s * 0.078, -0.195, 0.15), 0.05, 0.009, CARA, rot=FRONT)  # gafas
    box(escena, (2.02, -0.16, S + 0.04), (0.72, 0.4, 0.08), CARA, 0.02)
    b.anda(
        sitio=lambda f: (2.0, -0.14),
        giro=por_accion([(7, 0), (11, -22)], [(94, 0), (97, -12)],
                        [(115, -12), (120, -26), (127, -26), (133, 6), (137, 6), (143, 22)]),
        inclina=por_accion(0, 0, [(127, 0), (131, 9), (134, 0), (137, 0), (139, 6), (143, -6), (146, 0)]),
        mira=por_accion([(6, (4, 0)), (8, (-8, -20)), (11, (0, -24))],
                        [(63, (4, 0)), (72, (2, -20)), (92, (2, -20)), (95, (-10, -26)), (97, (-4, -26))],
                        [(114, (4, -8)), (120, (0, -20)), (123, (4, -20)), (127, (4, -20)), (131, (20, -10)),
                         (133, (0, -10)), (135, (12, 6)), (137, (12, 6)), (143, (-22, 10)), (146, (-6, -14))]),
        alto=lambda f: 0.08,
    )
    x, y = MASTIL
    coge = por_accion(0, 0, [(128, 0), (133, 1)])
    b.mano(1, lambda f: mezcla(b.punto((0.3, -0.08, 0.46), f), (x - 0.06, y, altura(f)), coge(f)))
    hola = por_accion(0, 0, [(114, 0), (118, 1), (120, 0.86), (122, 1), (124, 0.9), (126, 0.9), (130, 0), (140, 0),
                             (144, 0.9), (146, 0.8)])
    b.mano(0, lambda f: b.punto(mezcla((-0.3, -0.08, 0.46), (-0.42, -0.2, 1.1), hola(f)), f))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    casa = hacer_casa(escena)
    aro_1, farol, sello = hacer_comisaria(escena)
    aro_2, cupula, corredera, casita, luz_casita = hacer_seguro(escena)
    camino_1 = hacer_losas(escena, ((0.3, -0.86), (0.58, -0.6), (0.66, -0.27), (0.66, 0.07)))
    camino_2 = hacer_losas(escena, ((0.3, -1.4), (0.64, -1.5), (0.98, -1.45), (1.28, -1.28)))
    planta = hacer_planta(escena, -2.42, -1.36)

    anima_casa(casa)
    hojas = temblor((8, 12), (43, 6), (142, 4))
    graba(planta, "rotation_euler", lambda f: (deg(0.6 * hojas(f)), deg(hojas(f)), 0))
    anima_vecina(escena)

    # ---- comisaría: todo encendido desde el golpe del sello ----
    enciende(farol, 93)
    enciende(aro_1, 93)
    for k, losa in enumerate(camino_1):
        enciende(losa, 65 + 2 * k)

    # ---- seguro: la corredera sube, la cúpula se abre y la casita salta ----
    abre = por_accion(0, 0, [(137, 0), (139, -0.06), (142, 1.04, "a"), (143, 1.04), (145, 0.97), (147, 1)])
    graba(cupula, "scale", lambda f: mezcla((0.17, 0.17, 2.05), (1, 1, 1), abre(f)))
    altura = por_accion(1.56, 1.56, [(137, 1.56), (139, 1.5), (142, 1.82, "a"), (145, 1.76), (147, 1.78)])
    graba(corredera, "location", lambda f: (0, 0, altura(f)))
    salta = por_accion(0, [(91, 0), (93, 0.05), (95, 0)],
                       [(141, 0), (143, 0.17, "d"), (145, 0, "a"), (146, 0.03), (147, 0)])
    graba(casita, "location", lambda f: suma(CASITA, (0, 0, salta(f))))
    enciende(luz_casita, 143)
    enciende(aro_2, 143)
    for k, losa in enumerate(camino_2):
        enciende(losa, 115 + 2 * k)
    anima_agentes(escena, sello, altura)
    return dict(ACCIONES)
