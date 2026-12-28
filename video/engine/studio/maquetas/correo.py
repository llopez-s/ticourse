"""El correo con anzuelo: cuánta gente de la oficina da el aviso.

Un sobre blanco gigante, con la solapa ámbar, cae en mitad de la oficina y de él asoma un anzuelo de acero. Alrededor,
cinco puestos pequeños, cada uno con su persona, su portátil y una campana de latón. Detrás, un ábaco alto con una
varilla de cinco cuentas: marfil mientras esperan y menta cuando cruzan.

- `llega`: el sobre cae y bota, se abre la solapa y sale el anzuelo balanceándose; las cinco personas se echan atrás.
- `avisan`: tres personas tocan su campana, una detrás de otra, y con cada toque cruza una cuenta. Las otras dos siguen
  tecleando.
- `crece`: las otras dos también tocan y pasan sus cuentas; el ábaco entero da un bote y el anzuelo cae al suelo.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  llega   1 el sobre cae, golpea (7) y bota; los papeles de las mesas saltan                    reposo 14
         15 la solapa se abre de golpe (20) y se asienta                                        reposo 22
         23 sale el anzuelo (27) y se balancea; los cinco se echan atrás (25-29)                reposo 31-32
  avisan 33 toca la técnica (39); cruza la primera cuenta (44)                                  reposo 46
         47 toca la persona de burdeos (52); cruza la segunda (57)                              reposo 59
         60 toca el compañero de verde (65); cruza la tercera (70)                              reposo 72
  crece  73 toca la persona de azul gris (77); cruza la cuarta (81)                             reposo 82
         83 toca la de crema (86); cruza la quinta (90)                                         reposo 90
         91 el ábaco da un bote (91-96); el anzuelo salta y cae al suelo (97)                   reposo 99-100

La escena está girada `ESC` grados: la cámara ve el sobre casi de frente, un poco desde la derecha.
"""

from bisect import bisect_right
from functools import partial
from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import suave, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, PORCELANA
from props import Z, ball, base, box, brass, cyl, group, ink, key, line, lit, mint, ring

CAMERA = (6.6, 1.5, 34, 17)
ACCIONES = dict(llega=[1, 32], avisan=[33, 72], crece=[73, 100])
# El sobre en lo alto y en su bote, la solapa de canto y pasada, el anzuelo a un lado y a otro, cada campana en lo alto,
# y el ábaco y el anzuelo en el aire.
EXTREMOS = [1, 9, 18, 20, 27, 29, 41, 54, 67, 79, 88, 93, 95]
# El sobre, posado; la solapa, abierta; el anzuelo, fuera; la primera cuenta, al otro lado; el anzuelo, en el suelo.
LATE_ANCHORS = {"sobre": 13, "llega": 22, "anzuelo": 31, "avisan": 44, "crece": 99}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "sobre": (0.1068, -0.2419, 0.9121),  # el frente del sobre, ya posado (13-100)
    "anzuelo": (0.011, -0.0048, 2.2929),  # la curva del anzuelo, fuera del sobre (31-90)
    "abaco": (-1.2045, 1.2149, 3.13),  # el travesaño de arriba del ábaco (siempre)
    "campana": (1.8863, -0.3865, 1.24),  # la campana de la técnica, la primera que suena (siempre)
    "llega": (-0.5008, -0.1262, 1.8019),  # la solapa ámbar, abierta (22-100)
    "avisan": (0.7044, 2.0459, 2.79),  # la primera cuenta, ya al otro lado (44-100)
    "crece": (0.7891, -1.6178, 0.48),  # el anzuelo, caído en la moqueta (99-100)
    "foco": (0.3905, -0.0099, 1.5643),  # el borde de arriba del sobre
}

S = 0.36  # suelo: la moqueta, sobre la tapa de la peana
FIN = ACCIONES["crece"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 26
CADERA, HOMBRO, BRAZO = 0.48, (0.24, -0.02, 0.38), 0.43

BLANCO, SOMBRA, PLIEGUE = "#fbfaf5", "#dfe6ea", "#b4c2cc"
AMBAR, AMBAR_2 = "#ffb03c", "#ffd083"
ACERO = "#a9bac6"
MOQUETA, MOQUETA_2 = "#8093a8", "#6c7f95"
MADERA, MADERA_2 = "#d9b283", "#a97d4f"
MARFIL = "#f3ead6"
OCRE, OCRE_2, CASTANO = "#c98a2e", "#a86f1f", "#5a3425"

# Sobre: sitio, giros en reposo, ancho, alto y medio hueco.
SOBRE, RECLINA, SOBRE_G = (0.0, -0.12), -6.0, -4.0
SA, SH, HUECO = 2.0, 1.3, 0.13
SOLAPA_H, CERRADA, ABIERTA = 0.82, 178.0, -8.0
# Anzuelo: radio de la curva, largo de la caña y grueso. El origen está en el ojal, al pie de la caña.
CURVA_R, CANA, GRUESO = 0.34, 0.7, 0.064
DENTRO, FUERA = 0.12, 0.88
CAIDO = (0.42, -1.5, S + GRUESO)
# Ábaco: fondo, medio ancho, alturas (absolutas) y radio de una cuenta.
ABACO_Y, ABACO_X, VARILLA, TRAVESANO = 1.72, 1.78, 2.79, 3.13
CUENTA, HOLGURA = 0.19, 0.36
# Puestos: sitio, giro y lado de la campana. En orden: crema, azul gris, burdeos, compañero y técnica.
PUESTOS = (
    ((-2.0, 0.98), 16.0, 1), ((-2.26, -0.2), 20.0, 1), ((-1.72, -1.4), 24.0, 1),
    ((2.12, 0.5), -14.0, -1), ((1.86, -1.02), -18.0, -1),
)
TOQUES = (86, 77, 52, 65, 39)  # pose en que suena la campana de cada puesto
ORDEN = tuple(sorted(TOQUES))
MESA_H = 0.42
DE_PIE, CAMPANA_X, CAMPANA_Y, CAMPANA_Z = (0.25, 0.35), 0.27, -0.05, MESA_H + 0.72
TIRADOR = 0.53
MEDIDA = 0.85


# Movimiento, sin Blender: cada valor es una función de la pose ----------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def curva(*trozos):
    """Función de la pose. Cada trozo es (pose, valor) o una lista; entre trozos se mantiene el último valor."""
    tabla = {}
    for t in trozos:
        tabla.update(t if isinstance(t, list) else [t])
    poses = sorted(tabla)
    return lambda f: tabla[poses[max(0, bisect_right(poses, f) - 1)]]


def pasos(*hitos):
    """Trozo suave que pasa por cada (pose, valor), parándose en él."""
    salida = [hitos[0]]
    for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
        salida += [(f, mezcla(a, b, suave((f - f0) / (f1 - f0)))) for f in range(f0 + 1, f1 + 1)]
    return salida


def coloca(p, donde, rot=Z, medida=1):
    """Un punto de una pieza (giros en grados, en el orden de Blender) visto desde su padre."""
    x, y, z = (v * medida for v in p)
    y, z = gira((y, z), rot[0])
    z, x = gira((z, x), rot[1])
    x, y = gira((x, y), rot[2])
    return x + donde[0], y + donde[1], z + donde[2]


def apunta(d):
    """Giro, en grados, que lleva el eje -z a la dirección `d`."""
    return degrees(asin(max(-1, min(1, d[1] / hypot(*d))))), degrees(atan2(-d[0], -d[2])), 0


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def orienta(ob, valor):
    """Como `graba`, con el giro en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(v) for v in valor(f)))


def talla(ob, valor):
    graba(ob, "scale", lambda f: valor(f) if isinstance(valor(f), tuple) else (max(HIDE, valor(f)),) * 3)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    talla(ob, lambda f: 1.0 if any(a <= f <= b for a, b in tramos) else HIDE)


class Persona:
    """Dónde está, hacia dónde mira, cuánto se inclina y a dónde van sus manos en cada pose.

    Una mano va a un punto del tronco («c», desde la cadera) o de la escena («e», función de la pose). El brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, sitio, rumbo, inclina, cabeza, manos, medida=1.1):
        self.sitio, self.rumbo, self.inclina, self.cabeza = sitio, rumbo, inclina, cabeza
        self.manos, self.medida = manos, medida

    def al_tronco(self, p, f):
        x, y, z = (q - o for q, o in zip(p, self.sitio(f)))
        x, y = gira((x, y), -self.rumbo(f))
        y, z = gira((y / self.medida, z / self.medida - CADERA), -self.inclina(f))
        return x / self.medida, y, z

    def mano(self, lado, f):
        def sitio(hito):
            return self.al_tronco(hito[2](f), f) if hito[1] == "e" else hito[2]
        filas = self.manos[lado]
        a = max((h for h in filas if h[0] <= f), key=lambda h: h[0], default=filas[0])
        b = min((h for h in filas if h[0] >= f), key=lambda h: h[0], default=filas[-1])
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        # Entre dos gestos el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.72 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def hacer_persona(par, per, nombre, torso, manga, pelo, piel, extra=None):
    """Persona de cabeza grande con tronco, cabeza y brazos articulados. Devuelve el cuerpo."""
    c = group(nombre, par, Z, Z, per.medida)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.25), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    t = group("Tronco", c, (0, 0, CADERA))
    cyl(t, (0, 0, 0.2), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(t, (0, 0, 0.46), 0.08, 0.1, piel)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        orienta(b, lambda f, s=s: per.brazo(s, f)[0])
        talla(b, lambda f, s=s: per.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    if extra:
        extra(t, n)
    graba(c, "location", per.sitio)
    orienta(c, lambda f: (0, 0, per.rumbo(f)))
    orienta(t, lambda f: (per.inclina(f), 0, 0))
    orienta(n, per.cabeza)
    return c

def salto(a, b, alto):
    """Trozo de altura: un bote de `alto` entre dos poses."""
    return [(f, p[2]) for f, p in valores_lanza(a, b, Z, Z, alto)]


def mece(t, grados, periodo, dura):
    """Balanceo que se apaga: empieza y acaba en cero."""
    return grados * sin(2 * pi * t / periodo) * (1 - t / dura) ** 1.3 if 0 < t < dura else 0.0


# Trayectorias ----------------------------------------------------------------------------------------

ALTO = 3.26 - SH - S  # de donde cae el sobre
CAIDA = curva([(f, ALTO * (1 - ((f - 1) / 6) ** 2)) for f in range(1, 8)], salto(7, 11, 0.3), salto(11, 13, 0.08))
LADEO = curva(pasos((1, 9.0), (4, 5.0), (7, -3.0), (9, 4.0), (11, -2.0), (13, 0.0)), (14, 0.0))
SOLAPA = curva((1, CERRADA), pasos((15, CERRADA), (17, 158.0), (20, -26.0), (21, 2.0), (22, ABIERTA)))
ASOMA = curva((1, DENTRO), valores_gesto(23, 28, DENTRO, FUERA, 0.0, 0.16), pasos((90, FUERA), (92, FUERA + 0.5)))


def temblor(f):
    """El sobre se estremece al abrirse y con cada campanada."""
    return mece(f - 19, 2.5, 3, 4) + sum(mece(f - t, 1.6, 3, 5) for t in ORDEN)


def vaiven(f):
    """Balanceo del anzuelo en el borde del sobre: amplio al salir y corto con cada campanada."""
    return mece(f - 25, 24, 4, 6) + sum(mece(f - t, 13, 4, 6) for t in ORDEN[:4]) + mece(f - 86, 13, 4, 4)


def apoyo(medio, grados):
    """Cuánto sube una pieza de medio ancho `medio` al ladearse, para apoyarse en su canto y no hundirse."""
    return medio * abs(sin(deg(grados)))


def sitio(f):
    return *SOBRE, S + 0.014 + CAIDA(f) + apoyo(SA / 2, LADEO(f) + temblor(f))


def sobre(p, f=FIN):
    """Un punto del sobre en la escena."""
    return coloca(p, sitio(f), (RECLINA, LADEO(f) + temblor(f), SOBRE_G))


def al_sobre(p):
    """Un punto de la escena, visto desde el sobre en reposo."""
    x, y, z = (q - o for q, o in zip(p, sitio(FIN)))
    x, y = gira((x, y), -SOBRE_G)
    return (x, *gira((y, z), -RECLINA))


# El anzuelo cae de lado: gira en su plano mientras se tumba hacia la cámara.
SALTA = (92, 97)
_VUELO = dict(valores_lanza(*SALTA, (0.0, -0.03, FUERA + 0.5), al_sobre(CAIDO), 0.25))
VUELCO = curva((1, 0.0), pasos((92, 0.0), (97, 90.0 - RECLINA)))
TUMBA = curva((1, 0.0), pasos((92, 0.0), (97, -62.0), (98, -56.0), (99, -58.0)))


def anzuelo(f):
    bote = 0.09 if f == 98 else 0.0
    return (0.0, -0.03, ASOMA(f)) if f <= SALTA[0] else suma(_VUELO.get(f, _VUELO[SALTA[1]]), (0, 0, bote))


def tanido(i):
    """Giro de la campana `i`: la llevan hacia fuera, la sueltan en su toque y se balancea hasta parar."""
    t, lado = TOQUES[i], PUESTOS[i][2]
    dura = 6 if t > 80 else 8
    tira = curva((1, 0.0), pasos((t - 2, 0.0), (t - 1, -10.0), (t, 14.0)), (t + 1, 0.0))
    return lambda f: lado * (tira(f) + (46 * sin(2 * pi * (f - t + 0.4) / 4.4) * (1 - (f - t) / dura) ** 1.1
                                        if t < f < t + dura - 1 else 0.0))


TANIDOS = [tanido(i) for i in range(5)]


def cuenta(k):
    """Recorrido de la cuenta `k`: cruza la varilla con su campanada."""
    izquierda = -ABACO_X + 0.25 + HOLGURA * (4 - k)
    derecha = ABACO_X - 0.25 - HOLGURA * k
    t = ORDEN[k]
    return curva((1, izquierda), valores_gesto(t, t + (4 if t > 70 else 5), izquierda, derecha, 0.0, 0.03))


CUENTAS = [cuenta(k) for k in range(5)]


def en_puesto(i, p):
    (x, y), giro, _ = PUESTOS[i]
    return coloca(p, (x, y, S), (0, 0, giro))


def tirador(i, f):
    """El extremo del cordón de la campana, en la escena."""
    p = coloca((0, 0, -TIRADOR), (PUESTOS[i][2] * CAMPANA_X, CAMPANA_Y, CAMPANA_Z), (0, TANIDOS[i](f), 0))
    return en_puesto(i, p)


# Las cinco personas ----------------------------------------------------------------------------------

TECLA = {s: (s * 0.13, -0.38, 0.12) for s in (-1, 1)}
SUELTA = {s: (s * 0.31, -0.1, -0.02) for s in (-1, 1)}
SUSTO = {s: (s * 0.4, -0.26, 0.68) for s in (-1, 1)}


def papel(i):
    """Teclea; se asusta en `llega`; toca su campana en su pose y después mira el ábaco."""
    t, (_, giro, lado) = TOQUES[i], PUESTOS[i]
    retraso = (0, 1, 0, 1, 0)[i]
    a = 24 + retraso
    x, y = -lado * DE_PIE[0], DE_PIE[1]
    atras = curva((1, 0.0), pasos((a, 0.0), (a + 4, 0.12), (30, 0.09)), (33, 0.0))
    sube = curva((1, 0.0), salto(7 + retraso, 11 + retraso, 0.1), salto(a, a + 3, 0.1), salto(t, t + 3, 0.12))
    # Los que no tocan todavía siguen tecleando mientras suenan las demás.
    otros = [q for q in ORDEN if q < t]

    def teclea(f, s):
        for q in otros:
            if q - 5 <= f <= q + 5:
                return 0.07 * abs(sin(pi * (f - q + 5) / 2.5 + (s > 0) * pi / 2)) if q - 5 < f < q + 5 else 0.0
        return 0.0

    mira = lado * 26.0  # hacia el sobre y el ábaco
    abajo = (14.0, 0, -lado * 4.0)
    cabeza_ = curva(
        (1, abajo), pasos((3, abajo), (7, (-14.0, 0, mira)), (13, (-4.0, 0, mira))),
        pasos((a, (-4.0, 0, mira)), (a + 3, (-22.0, lado * 8.0, mira)), (30, (-12.0, 0, mira))),
        (33, abajo), (73, abajo if t > 72 else (-16.0, 0, mira)),
        pasos((t - 4, abajo), (t - 1, (4.0, 0, lado * 34.0)), (t + 1, (-6.0, 0, lado * 34.0)),
              (t + 4, (-16.0, 0, mira))),
        pasos((91, (-16.0, 0, mira)), (94, (-24.0, 0, mira)), (98, (10.0, 0, mira))),
    )
    cabecea = [curva((1, 0.0), pasos((q - 4, 0.0), (q - 1, 10.0), (q + 2, -4.0), (q + 4, 0.0))) for q in otros]

    def cabeza(f):
        c = cabeza_(f)
        return c[0] + sum(g(f) for g in cabecea), c[1], c[2]

    inclina = curva(
        (1, 6.0), pasos((4, 6.0), (7, -4.0), (12, 0.0)), pasos((a, 0.0), (a + 3, -17.0), (30, -13.0)), (33, 6.0),
        pasos((t - 4, 6.0), (t - 2, 10.0), (t, 14.0), (t + 2, -7.0), (t + 4, 0.0)),
        pasos((91, 0.0), (95, -9.0), (98, 0.0)),
    )
    manos = {}
    for s in (-1, 1):
        filas = [(1, "c", TECLA[s]), (4, "c", TECLA[s]), (8, "c", (s * 0.4, -0.3, 0.44)), (13, "c", SUELTA[s]),
                 (a, "c", SUELTA[s]), (a + 3, "c", SUSTO[s]), (30, "c", (s * 0.38, -0.3, 0.56)),
                 (32, "c", (s * 0.38, -0.3, 0.56)), (33, "c", TECLA[s])]
        if s == lado:  # la mano del lado de la campana
            cordon = partial(tirador, i)
            filas += [(t - 4, "c", TECLA[s]), (t - 2, "e", cordon), (t, "e", cordon),
                      (t + 2, "c", (s * 0.44, -0.3, 0.6)), (t + 4, "c", SUELTA[s])]
        else:
            filas += [(t - 3, "c", TECLA[s]), (t + 2, "c", SUELTA[s])]
        manos[s] = tuple(filas)
    persona = Persona(lambda f: suma(en_puesto(i, (x, y + atras(f), 0)), (0, 0, sube(f))),
                      lambda f: giro, inclina, cabeza, manos, MEDIDA)
    mano = persona.mano

    def con_teclas(s, f):
        p = mano(s, f)
        return p[0], p[1], p[2] + teclea(f, s)
    persona.mano = con_teclas
    return persona


PAPELES = [papel(i) for i in range(5)]


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        sobre=sobre((0.0, -0.2, 0.52)),
        anzuelo=sobre((0.0, -0.09, FUERA + CANA + CURVA_R)),
        abaco=(-0.55, ABACO_Y - 0.1, TRAVESANO),
        campana=en_puesto(4, (-CAMPANA_X, CAMPANA_Y - 0.2, CAMPANA_Z - 0.26)),
        llega=sobre((-0.52, 0.04, SH + 0.14)),
        avisan=(CUENTAS[0](FIN), ABACO_Y - CUENTA, VARILLA),
        crece=(CAIDO[0] - 0.42, CAIDO[1] - 0.3, S + 0.12),
        foco=sobre((0.35, -0.16, SH - 0.12)),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Piezas ----------------------------------------------------------------------------------------------


def hacer_moqueta(escena):
    """Moqueta en losetas, con un ruedo más oscuro donde cae el sobre."""
    cyl(escena, (0, 0, S - 0.006), 2.64, 0.012, MOQUETA, 0.004, n=112)
    for i in range(5):
        q = -1.8 + i * 0.9
        largo = 2 * (2.6 ** 2 - q ** 2) ** 0.5
        box(escena, (0, q, S + 0.001), (largo, 0.018, 0.004), MOQUETA_2, 0.001)
        box(escena, (q, 0, S + 0.001), (0.018, largo, 0.004), MOQUETA_2, 0.001)


def hacer_sobre(escena):
    """El sobre, hueco de verdad: frente con sus pliegues, trasera, costados, solapa con lacre y el anzuelo dentro."""
    g = group("Sobre", escena)
    graba(g, "location", sitio)
    orienta(g, lambda f: (RECLINA, LADEO(f) + temblor(f), SOBRE_G))
    for s in (-1, 1):
        box(g, (0, s * HUECO, SH / 2), (SA, 0.05, SH), BLANCO, 0.022)
        box(g, (s * (SA / 2 - 0.03), 0, SH / 2 - 0.01), (0.055, 2 * HUECO, SH - 0.03), SOMBRA, 0.02)
    box(g, (0, 0, 0.03), (SA - 0.02, 2 * HUECO, 0.055), SOMBRA, 0.02)
    frente = -HUECO - 0.027
    for s in (-1, 1):  # pliegues del reverso
        line(g, [(s * 0.96, frente, 0.05), (s * 0.12, frente, 0.62), (0, frente, 0.66)], 0.013, PLIEGUE)
        line(g, [(s * 0.97, frente, 1.24), (s * 0.12, frente, 0.62)], 0.011, PLIEGUE)
    # La solapa es una pirámide aplastada. La bisagra pasa del borde de delante al de atrás mientras se abre.
    p = group("Solapa", g)
    orienta(p, lambda f: (SOLAPA(f), 0, 0))
    graba(p, "location",
          lambda f: (0, mezcla(HUECO - 0.02, -HUECO - 0.08, max(0, min(1, SOLAPA(f) / CERRADA))), SH - 0.01))
    plana = group("Plana", p, (0, 0, SOLAPA_H / 2), Z, (1, 0.045, 1))
    cyl(plana, Z, SA / 2 ** 0.5 * 0.985, SOLAPA_H, AMBAR, 0.012, (0, 0, pi / 4), n=4, top=0.07)
    for k in range(3):  # forro, a la vista cuando está abierta
        z = 0.12 + k * 0.16
        queda = 1 - z / SOLAPA_H
        box(p, (0, -0.045 * queda - 0.004, z), (1.5 * queda + 0.06, 0.014, 0.05), AMBAR_2, 0.005)
    cyl(p, (0, 0.022, SOLAPA_H - 0.17), 0.11, 0.04, brass(), 0.014, FRONT, n=36)
    ring(p, (0, 0.045, SOLAPA_H - 0.17), 0.065, 0.012, AMBAR_2, rot=FRONT)
    # El anzuelo: ojal, caña, curva y punta con su muerte.
    a = group("Anzuelo", g)
    graba(a, "location", anzuelo)
    orienta(a, lambda f: (VUELCO(f), 0, 0))
    eje = group("Vaivén", a, (0, 0, 0.36))
    orienta(eje, lambda f: (0, vaiven(f) + TUMBA(f), 0))
    c = group("Acero", eje, (0, 0, -0.36))
    acero = brass(ACERO)
    arco = [(-CURVA_R * cos(pi * k / 12), 0, CANA + CURVA_R * sin(pi * k / 12)) for k in range(13)]
    line(c, [(-CURVA_R, 0, 0.1), *arco, (CURVA_R, 0, CANA - 0.16)], GRUESO, acero)
    ring(c, (-CURVA_R, 0, 0.04), 0.075, 0.028, acero, rot=FRONT)
    cyl(c, (CURVA_R, 0, CANA - 0.27), 0.004, 0.24, acero, 0.001, n=24, top=GRUESO)
    cyl(c, (CURVA_R - 0.085, 0, CANA - 0.17), 0.045, 0.2, acero, 0.001, (0, deg(38), 0), n=20, top=0.004)


def hacer_abaco(escena):
    """Ábaco alto: dos postes con sus pies, dos travesaños y una varilla con cinco cuentas gordas."""
    g = group("Ábaco", escena)
    bote = curva((1, 0.0), salto(91, 96, 0.16), salto(96, 98, 0.05))
    ladeo = curva((1, 0.0), *[valores_sacude(t + 4, t + 8, 1.2) for t in ORDEN[:4]], valores_sacude(91, 98, 2.4))
    graba(g, "location", lambda f: (0, ABACO_Y, S + bote(f) + apoyo(ABACO_X, ladeo(f))))
    orienta(g, lambda f: (0, ladeo(f), 0))
    alto = TRAVESANO - S
    for s in (-1, 1):
        x = s * ABACO_X
        box(g, (x, 0, 0.05), (0.26, 0.6, 0.1), MADERA_2, 0.03)
        box(g, (x, 0, alto / 2 + 0.05), (0.13, 0.15, alto), MADERA, 0.035)
        ball(g, (x, 0, alto + 0.09), 0.075, brass(), n=22)
        for z in (VARILLA - S, 2.04):
            cyl(g, (x, -0.075, z), 0.045, 0.025, brass(), 0.008, FRONT, n=20)
    box(g, (0, 0, alto), (2 * ABACO_X + 0.1, 0.17, 0.12), MADERA, 0.035)
    box(g, (0, 0, 2.04), (2 * ABACO_X, 0.11, 0.1), MADERA, 0.03)
    box(g, (0, -0.09, alto), (2 * ABACO_X - 0.3, 0.012, 0.03), brass(), 0.004)
    cyl(g, (0, 0, VARILLA - S), 0.024, 2 * ABACO_X, brass(), 0.006, (0, pi / 2, 0), n=20)
    for k in range(5):
        c = group("Cuenta", g)
        graba(c, "location", lambda f, k=k: (CUENTAS[k](f), 0, VARILLA - S))
        for color, tramo in ((MARFIL, (1, ORDEN[k] - 1)), (lit(mint, 0.45), (ORDEN[k], FIN))):
            v = group("Color", c)
            ball(v, Z, (CUENTA * 0.88, CUENTA, CUENTA), color, n=32)
            visible(v, tramo)
        ring(c, Z, CUENTA + 0.002, 0.012, brass(), rot=(0, pi / 2, 0))


def hacer_puesto(escena, i):
    """Mesa pequeña con portátil, papel y una campana colgada de su horca, con cordón."""
    (x, y), giro, lado = PUESTOS[i]
    g = group("Puesto", escena, (x, y, S), (0, 0, deg(giro)))
    box(g, (0, -0.07, MESA_H - 0.025), (1.0, 0.44, 0.05), MADERA, 0.018)
    box(g, (0, -0.24, MESA_H / 2), (0.88, 0.03, MESA_H - 0.12), PORCELANA, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.45, -0.07, MESA_H / 2 - 0.02), (0.05, 0.38, MESA_H - 0.05), MADERA_2, 0.015)
    px = -lado * DE_PIE[0]
    box(g, (px, -0.04, MESA_H + 0.012), (0.34, 0.2, 0.022), ink, 0.008)
    box(g, (px, -0.17, MESA_H + 0.115), (0.34, 0.02, 0.21), CELESTE, 0.009, (deg(14), 0, 0))
    hoja = group("Papel", g)
    bote = curva((1, 0.0), salto(7, 12, 0.24), salto(91, 96, 0.12) if i % 2 else (91, 0.0))
    tuerce = curva((1, 0.0), valores_sacude(7, 13, 16))
    graba(hoja, "location", lambda f: (lado * 0.02, -0.2, MESA_H + 0.008 + bote(f)))
    orienta(hoja, lambda f: (tuerce(f), 0, 12 * lado))
    box(hoja, Z, (0.15, 0.12, 0.012), BLANCO, 0.004)
    # Horca y campana. El eje va hacia la cámara, así que el balanceo se ve de lado.
    cx, atras = lado * CAMPANA_X, CAMPANA_Y + 0.17
    cyl(g, (cx, atras, MESA_H + 0.02), 0.09, 0.04, brass(), 0.012, n=28)
    cyl(g, (cx, atras, (MESA_H + CAMPANA_Z) / 2 + 0.03), 0.026, CAMPANA_Z - MESA_H + 0.06, MADERA_2, 0.008, n=18)
    cyl(g, (cx, CAMPANA_Y + 0.05, CAMPANA_Z + 0.03), 0.028, 0.34, MADERA_2, 0.008, FRONT, n=18)
    ball(g, (cx, CAMPANA_Y - 0.13, CAMPANA_Z + 0.03), 0.042, brass(), n=16)
    c = group("Campana", g, (cx, CAMPANA_Y, CAMPANA_Z))
    orienta(c, lambda f: (0, TANIDOS[i](f), 0))
    ring(c, (0, 0, -0.03), 0.045, 0.014, brass(), rot=FRONT)
    ball(c, (0, 0, -0.15), (0.125, 0.125, 0.095), brass(), n=28)
    cyl(c, (0, 0, -0.26), 0.185, 0.22, brass(), 0.012, n=40, top=0.12)
    ring(c, (0, 0, -0.365), 0.182, 0.022, brass())
    ball(c, (0, 0, -0.4), 0.05, ink, n=16)
    line(c, [(0, 0, -0.4), (0, 0, -TIRADOR)], 0.012, MARFIL)
    ball(c, (0, 0, -TIRADOR), 0.032, AMBAR, n=14)


def aire_tecnica(t, n):
    """Moño, cuello de la camisa y bolsillos del chaleco."""
    ball(n, (0, 0.13, 0.39), 0.1, CASTANO, n=20)
    ring(t, (0, 0, 0.42), 0.1, 0.026, MARFIL)
    for s in (-1, 1):
        box(t, (s * 0.1, -0.198, 0.09), (0.11, 0.03, 0.1), OCRE_2, 0.012, (0, 0, deg(24 * s)))


def aire_melena(t, n):
    """Pelo recogido en una coleta baja y pendientes."""
    ball(n, (0, 0.2, 0.06), (0.13, 0.09, 0.2), "#7a4a2a", n=20)
    for s in (-1, 1):
        ball(n, (s * 0.2, -0.02, 0.08), 0.022, brass(), n=12)


def aire_corbata(t, n):
    """Cuello claro y corbata."""
    ring(t, (0, 0, 0.42), 0.1, 0.026, BLANCO)
    box(t, (0, -0.208, 0.24), (0.06, 0.02, 0.28), "#3c566b", 0.008, (deg(5), 0, 0))


# Torso, manga, pelo, piel y aire de cada persona, en el orden de `PUESTOS`.
VESTIR = (
    ("#e9dcc0", "#e9dcc0", "#c9ccd2", "#e8b48e", None),
    ("#7e95a8", "#7e95a8", "#2f2622", "#c98f66", aire_corbata),
    ("#8a2f45", "#8a2f45", "#7a4a2a", "#f0c3a0", aire_melena),
    ("#1f5a43", "#1f5a43", "#332435", "#8f573c", None),
    (OCRE, MARFIL, CASTANO, "#e0a67c", aire_tecnica),
)


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.02)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_moqueta(escena)
    hacer_abaco(escena)
    hacer_sobre(escena)
    for i, (torso, manga, pelo, piel, aire) in enumerate(VESTIR):
        hacer_puesto(escena, i)
        hacer_persona(escena, PAPELES[i], "Persona", torso, manga, pelo, piel, aire)
    return dict(ACCIONES)
