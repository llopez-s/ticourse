"""El portero: la aplicación que solo mira la luz, la que mira la tarjeta y el directorio que no admite huecos.

Un portero grande, de porcelana con gorra y hombreras verde petróleo (es la aplicación, con su calendario en el pecho),
junto a un cordón de terciopelo y bajo un farol enorme. Al fondo, la ventanilla de nogal del directorio, con persiana.
A la izquierda, una papelera; delante, la alfombra granate. No hay letras ni cifras.

- `mira`: el farol se enciende en menta y el portero abre el cordón sin bajar la vista. Por delante pasa una silueta
  gris lisa de cartón y él ni se entera.
- `criba`: llega una tarjeta con la ficha de Ana y cinco huecos. El portero baja la cabeza, pasa el dedo por los huecos,
  niega y la tira a la papelera, que enciende un aspa coral. La persiana del directorio ni se abre.
- `rehusa`: la misma tarjeta llega a la ventanilla. El brazo del directorio la toca, la persiana baja de golpe,
  tiembla, se enciende el piloto coral y la tarjeta vuelve atrás resbalando.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  mira     1 el farol se balancea y se enciende en menta (4); el portero levanta la cabeza         reposo 8-9
          10 sin mirar, suelta el gancho (14) y el cordón cae junto al otro poste                  reposo 17-18
          19 la silueta gris pasa por delante de él y cruza el cordón                              reposo 30-34
  criba   35 la tarjeta salta de la alfombra a sus manos (43) y él baja la cabeza                  reposo 44-45
          46 pasa el dedo por los cinco huecos (48-52)                                             reposo 54-55
          56 niega con la cabeza y la tira a la papelera (62), que enciende el aspa coral          reposo 63-66
  rehusa  67 empuja la tarjeta por el mostrador hasta la ventanilla                                reposo 75-76
          77 el brazo del directorio sale y la toca dos veces (81 y 83)                            reposo 85-86
          87 la persiana baja de golpe (90) y tiembla; piloto coral y la tarjeta resbala atrás     reposo 94-98

La escena está girada `ESC` grados: la cámara la ve casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from maquetas.silueta import persona
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.5, -22, 16)
ACCIONES = dict(mira=[1, 34], criba=[35, 66], rehusa=[67, 98])
# El farol y el cordón en el aire, la silueta delante del portero, la tarjeta en lo alto, el dedo en el último hueco, la
# tarjeta camino de la papelera, el empujón pasado y el brazo del directorio fuera.
EXTREMOS = [3, 15, 24, 40, 52, 60, 73, 81]
LATE_ANCHORS = {"mira": 30, "tarjeta": 43, "criba": 62, "rehusa": 90}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portero": (-0.376, 0.1453, 2.8368),  # la gorra (siempre)
    "lampara": (-1.7415, 0.2075, 2.79),  # el globo del farol (siempre); en menta, 4-34
    "cordon": (1.7421, -1.0733, 1.38),  # el poste de la derecha, donde sigue enganchado (siempre)
    "tarjeta": (-0.8508, -0.3849, 1.6119),  # la ficha rosa, con la tarjeta en las manos del portero (43-58)
    "ventanilla": (0.9117, 0.3498, 2.8),  # la esquina del cajón de la persiana (siempre)
    "mira": (1.1281, -0.4359, 1.322),  # la silueta gris, ya al otro lado del cordón (30-34)
    "criba": (-2.0372, -0.1929, 0.76),  # el aspa coral de la papelera (62-66)
    "rehusa": (1.9014, 0.1855, 2.3),  # la persiana bajada (90-98)
    "foco": (0.2668, 0.0365, 1.75),  # entre el portero y la ventanilla
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["rehusa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (9, 18, 34, 45, 55, 66, 76, 86, 98)
ESC = -14  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda
GIRO = CAMERA[2] - ESC

BERENJENA, BERENJENA_2, BERENJENA_3 = "#5a2d57", "#764374", "#3d1d3b"
GRANATE, GRANATE_2, TERCIOPELO = "#6f1d33", "#8a2c44", "#a8385a"
PETROLEO, PETROLEO_2 = "#0f6b6b", "#0a4d4e"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#93603c", "#57331d"
ROBLE, ROBLE_2 = "#c49a68", "#a67c4c"
MARFIL, CREMA = "#f7efdc", "#e6d8bb"
ROSA, PIEL, BIGOTE = "#e79ab0", "#d79a70", "#4a3027"
GRIS, GRIS_2 = "#7c828d", "#9aa0ab"
HUECO = "#2a2f3c"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

MURO = 1.42
PORTERO, ESCALA = (-0.4, 0.05), 1.72
HOMBRO, BRAZO, DEDO = (0.25, -0.02, 0.88), 0.47, 0.15
FAROL = (-1.62, 0.2, 2.74)
POSTES, GANCHO = ((0.42, -0.62), (1.95, -0.62)), 1.2
PAPELERA = (-1.93, -0.42)
VENTANA, FRENTE = 1.5, 0.62  # centro de la ventanilla y plano de su frente
MOSTRADOR, TOPE, ABAJO, LAMA = 1.33, 2.6, 1.42, 0.145
TALLA = 0.74  # la silueta de cartón


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def coloca(p, donde, vuelco, rumbo):
    """Un punto de una pieza volcada en x y girada en z, en la escena."""
    y, z = gira(p[1:], vuelco)
    return suma((*gira((p[0], y), rumbo), z), donde)


def ir(inicio, fin, desde, hasta):
    """[(pose, valor)]: sale y llega parada, sin preparación ni sobrepaso."""
    return valores_gesto(inicio, fin, desde, hasta, 0, 0)


def camino(*trozos):
    """Función de la pose a partir de listas [(pose, valor)]. Entre dos trozos, el último valor se mantiene."""
    valores = dict(p for trozo in trozos for p in trozo)
    return lambda f: valores[max(p for p in valores if p <= f)]


def pista(*puntos_):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    return camino([puntos_[0]], *(ir(a[0], b[0], a[1], b[1]) if b[0] > a[0] + 1 else [b]
                                  for a, b in zip(puntos_, puntos_[1:])))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


# La tarjeta: en la alfombra, en las manos del portero, en la papelera y en el mostrador.
EN_MANO, EN_PAPELERA = (-0.4, -0.66, 1.4), (PAPELERA[0], PAPELERA[1], S + 0.72)
EN_ALFOMBRA = (-1.45, -1.72, S + 0.47)
AQUI, ALLI = (0.8, 0.38, MOSTRADOR + 0.41), (VENTANA, 0.38, MOSTRADOR + 0.41)
TARJETA = camino([(1, EN_ALFOMBRA)], valores_lanza(37, 43, EN_ALFOMBRA, EN_MANO, 0.75),
                 valores_lanza(58, 62, EN_MANO, EN_PAPELERA, 0.85), [(67, AQUI)],
                 valores_gesto(68, 75, AQUI, ALLI, 0.05, 0.07), [(90, ALLI)], ir(90, 94, ALLI, AQUI))
TARJETA_G = camino([(1, (84.0, 0.0, GIRO))], ir(35, 37, (84.0, 0.0, GIRO), (64.0, 0.0, GIRO)),
                   ir(37, 43, (64.0, 0.0, GIRO), (50.0, 0.0, GIRO)),
                   ir(58, 62, (50.0, 0.0, GIRO), (86.0, -104.0, GIRO)), [(67, (82.0, 0.0, GIRO))],
                   [(f, (82.0, v, GIRO)) for f, v in ((91, 9.0), (92, -7.0), (93, 4.0), (94, 0.0))])
T_MANO, T_MESA = 0.92, 0.72


def en_tarjeta(p):
    """Función de la pose: un punto de la tarjeta mientras el portero la tiene en las manos."""
    return lambda f: coloca(tuple(T_MANO * v for v in p), EN_MANO, 50.0, GIRO)


def _dedo(f):
    """La yema del dedo, de hueco en hueco."""
    t = min(1, max(0, (f - 48) / 4))
    return en_tarjeta((-0.44 + 0.88 * t, -0.26, 0.06))(f)


def _empuja(f):
    return suma(TARJETA(f), (-0.5, 0.0, 0.05))


# El cordón: el extremo suelto y los dos tiradores de la curva.
_ALTO, _SUELO = (*POSTES[0], GANCHO), (1.66, -0.76, 0.43)
CABO = camino([(1, _ALTO)], ir(12, 14, _ALTO, (0.36, -0.66, 1.42)),
              [(15, (0.86, -0.78, 1.12)), (16, (1.38, -0.86, 0.6)), (17, _SUELO)], [(35, _ALTO)])
CUELGA = pista((1, (-0.45, -0.02, -0.56)), (13, (-0.45, -0.02, -0.56)), (17, (-0.06, -0.06, -0.62)),
               (34, (-0.06, -0.06, -0.62)), (35, (-0.45, -0.02, -0.56)))
TIRA = pista((1, (0.45, -0.02, -0.56)), (13, (0.45, -0.02, -0.56)), (17, (-0.16, -0.1, 0.02)),
             (34, (-0.16, -0.1, 0.02)), (35, (0.45, -0.02, -0.56)))


def en_cordon(t, f):
    a, d = (*POSTES[1], GANCHO), CABO(f)
    b, c, u = suma(a, CUELGA(f)), suma(d, TIRA(f)), 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


# El farol, la persiana, el brazo del directorio y la papelera.
MECE = camino([(1, 0.0)], valores_sacude(1, 8, 13.0), [(35, 0.0)])
PERSIANA = camino([(1, TOPE)], [(35, ABAJO)], [(67, TOPE), (88, TOPE - 0.12), (89, TOPE - 0.55), (90, ABAJO),
                                             (91, ABAJO + 0.07), (92, ABAJO)])
TIEMBLA = camino([(1, 0.0)], valores_sacude(90, 94, 3.0))
DENTRO, FUERA = (VENTANA + 0.05, 1.12, 2.3), (VENTANA + 0.05, 0.4, 2.3)
_TOCA = suma(FUERA, (0, 0, -0.085))
MANO = camino([(1, DENTRO)], valores_gesto(77, 80, DENTRO, FUERA, 0.08, 0),
              [(81, _TOCA), (82, suma(FUERA, (0, 0, 0.04))), (83, _TOCA)], ir(83, 85, _TOCA, DENTRO))
GOLPE = camino([(1, 0.0)], [(62, 7.0), (63, 0.0)])


# La silueta de cartón: por delante del portero y a través del cordón.
_RUTA = ((-1.6, -1.72), (-0.3, -1.66), (0.9, -1.5), (1.18, -1.1), (1.2, -0.1))
_LARGOS = [hypot(*resta(b, a)) for a, b in zip(_RUTA, _RUTA[1:])]
PASA = (19, 30)


def silueta_en(f):
    """(sitio, balanceo en grados)."""
    t = min(1, max(0, (f - PASA[0]) / (PASA[1] - PASA[0])))
    falta, bote = sum(_LARGOS) * suave(t), sin(pi * t * 5)
    for (a, b), largo in zip(zip(_RUTA, _RUTA[1:]), _LARGOS):
        if falta <= largo or b == _RUTA[-1]:
            return (*mezcla(a, b, min(1, falta / largo)), S + 0.07 * abs(bote)), 6.0 * bote
        falta -= largo


class Guion:
    """El papel del portero: hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose; «d», con la yema del
    dedo); el brazo apunta hacia él y se estira lo justo para tocarlo."""

    def __init__(self, rumbo, sube, cabeza, manos):
        self.rumbo, self.sube, self.cabeza, self.manos = pista(*rumbo), pista(*sube), pista(*cabeza), manos

    def al_cuerpo(self, p, f):
        dx, dy = gira((p[0] - PORTERO[0], p[1] - PORTERO[1]), -self.rumbo(f))
        return dx / ESCALA, dy / ESCALA, (p[2] - S - self.sube(f)) / ESCALA

    def a_la_escena(self, p, f):
        dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f))
        return PORTERO[0] + dx, PORTERO[1] + dy, S + self.sube(f) + p[2] * ESCALA

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])

        def sitio(punto):
            _, tipo, p = punto
            if tipo == "c":
                return p
            p = self.al_cuerpo(p(f), f)
            d = resta(p, hombro)
            return mezcla(p, hombro, DEDO / hypot(*d)) if tipo == "d" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        d = resta(p, hombro)  # entre dos gestos el brazo no se encoge: la mano da un rodeo
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.5) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


CAIDA = {s: (s * 0.36, -0.07, 0.43) for s in (-1, 1)}
_IZQ, _DER = en_tarjeta((-0.69, 0.12, 0.0)), en_tarjeta((0.69, 0.12, 0.0))
PAPEL = Guion(
    rumbo=((1, -34.0), (34, -34.0), (35, -20.0), (37, -20.0), (43, 0.0), (47, 0.0), (52, 22.0), (54, 0.0), (55, 0.0),
           (58, 6.0), (62, -42.0), (66, -42.0), (67, 62.0), (69, 58.0), (73, 72.0), (75, 62.0),
           (90, 62.0), (94, 34.0), (98, 34.0)),
    sube=((1, 0.0), (3, 0.0), (5, 0.07), (7, 0.0), (38, 0.0), (40, 0.06), (42, 0.0), (58, 0.0), (60, 0.06), (62, 0.0),
          (89, 0.0), (91, 0.08), (93, 0.0), (98, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (-4, 0, -44)), (3, (2, 0, -44)), (7, (-24, 0, -54)), (34, (-24, 0, -54)), (35, (-24, 0, -60)),
            (38, (-24, 0, -60)), (44, (26, 0, -4)), (45, (26, 0, -4)), (48, (28, 0, -14)), (52, (28, 0, 0)),
            (54, (22, 0, 0)), (55, (22, 0, 0)), (56, (8, 0, 0)), (57, (8, 0, 34)), (58, (8, 0, -34)),
            (59, (8, 0, 34)), (60, (8, 0, -20)), (62, (20, 0, -18)), (66, (20, 0, -18)), (67, (6, 0, 0)),
            (69, (12, 0, -8)), (74, (0, 0, 10)), (77, (0, 0, 10)), (80, (-6, 0, 6)), (89, (-6, 0, 6)),
            (91, (-20, 10, 12)), (94, (-12, 8, 24)), (98, (-12, 8, 24))),
    manos={
        -1: ((1, "c", CAIDA[-1]), (39, "c", CAIDA[-1]), (42, "e", _IZQ), (46, "e", _IZQ), (48, "d", _dedo),
             (52, "d", _dedo), (54, "e", _IZQ), (58, "e", _IZQ), (60, "c", (-0.46, -0.02, 0.56)), (63, "c", CAIDA[-1]),
             (89, "c", CAIDA[-1]), (92, "c", (-0.5, -0.32, 0.8)), (94, "c", (-0.46, -0.32, 0.72)),
             (98, "c", (-0.46, -0.32, 0.72))),
        1: ((1, "c", CAIDA[1]), (10, "c", CAIDA[1]), (12, "e", CABO), (14, "e", CABO), (17, "c", CAIDA[1]),
            (39, "c", CAIDA[1]), (42, "e", _DER), (58, "e", _DER), (60, "c", (0.05, -0.46, 0.8)), (63, "c", CAIDA[1]),
            (66, "c", CAIDA[1]), (67, "e", _empuja), (72, "e", _empuja), (75, "c", CAIDA[1]), (89, "c", CAIDA[1]),
            (92, "c", (0.4, -0.36, 0.78)), (94, "c", (0.28, -0.38, 0.66)), (98, "c", (0.28, -0.38, 0.66))),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que toca."""
    salida = []
    for lado in (-1, 1):
        for f in range(1, FIN + 1):
            a, b = PAPEL.tramo_mano(lado, f)
            if a[1:] == b[1:] and a[1] != "c":
                hombro, mano = (lado * HOMBRO[0], *HOMBRO[1:]), PAPEL.mano(lado, f)
                d = resta(mano, hombro)
                punta = suma(mano, tuple(DEDO * v / hypot(*d) for v in d)) if a[1] == "d" else mano
                falta = hypot(*resta(PAPEL.a_la_escena(punta, f), a[2](f)))
                if falta > 0.02 or hypot(*d) > 1.45 * BRAZO:
                    salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{hypot(*d) / BRAZO:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        portero=(PORTERO[0], PORTERO[1], S + 1.44 * ESCALA),
        lampara=(FAROL[0] - 0.12, FAROL[1] - 0.42, FAROL[2] + 0.05),
        cordon=(*POSTES[1], GANCHO + 0.18),
        tarjeta=en_tarjeta((-0.37, 0.2, 0.12))(43),
        ventanilla=(VENTANA - 0.7, FRENTE - 0.06, 2.8),
        mira=(_RUTA[-1][0], _RUTA[-1][1] - 0.05, S + 1.3 * TALLA),
        criba=(PAPELERA[0], PAPELERA[1] - 0.26, S + 0.4),
        rehusa=(VENTANA + 0.3, FRENTE + 0.02, 2.3),
        foco=(0.25, 0.1, 1.75),
    )
    return {k: tuple(round(v, 4) for v in (*gira(p, ESC), p[2])) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en las poses que cambian y siempre en la primera y la última de cada acción."""
    v = {f: valor(f) for f in range(1, FIN + 1)}
    for f in v:
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, v[f])


def inclina(ob, valor):
    """`valor(f)` son los tres giros, en grados."""
    graba(ob, "rotation_euler", lambda f: tuple(deg(g) for g in valor(f)))


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Vocabulario común del vídeo -------------------------------------------------------------------------


def ficha(par, sitio, color, r):
    """Ficha redonda con una silueta de persona, tumbada en x-y (la cabeza, hacia +y)."""
    g = group("Ficha", par, sitio, Z, r / 0.2)
    cyl(g, Z, 0.2, 0.05, color, 0.014, n=40)
    ring(g, (0, 0, 0.026), 0.17, 0.011, MARFIL)
    cyl(g, (0, 0.05, 0.03), 0.056, 0.016, MARFIL, 0.004, n=24)
    ball(g, (0, -0.07, 0.026), (0.1, 0.062, 0.014), MARFIL, n=20)


def tarjeta(g):
    """Tarjeta de presentación tumbada en x-y: arriba la ficha rosa con su cadena y abajo cinco huecos."""
    box(g, Z, (1.34, 1.0, 0.045), brass(), 0.018)
    box(g, (0, 0, 0.008), (1.27, 0.93, 0.05), MARFIL, 0.016)
    for y, alto in ((0.2, 0.42), (-0.26, 0.3)):  # las dos casillas
        box(g, (0, y, 0.034), (1.16, alto, 0.014), brass(), 0.005)
        box(g, (0, y, 0.039), (1.12, alto - 0.04, 0.014), CREMA, 0.005)
    ficha(g, (-0.37, 0.2, 0.07), ROSA, 0.17)
    for i in range(4):  # la cadena: el camino en el árbol
        e = ring(g, (-0.07 + i * 0.158, 0.2, 0.06 + i % 2 * 0.022), 0.08, 0.02, brass())
        e.scale = (1.3, 0.85, 1)
    for i in range(5):  # la contraseña vacía
        cyl(g, (-0.44 + i * 0.22, -0.26, 0.046), 0.082, 0.012, HUECO, 0.003, n=28)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_sala(escena):
    """Pared berenjena con cuarterones y zócalo, suelo de roble y alfombra granate con orillo de latón."""
    box(escena, (0, MURO + 0.1, 1.74), (4.7, 0.2, 2.78), BERENJENA, 0.03)
    for x, w in ((-1.62, 1.1), (-0.3, 1.1)):
        for dx in (-w / 2, w / 2):
            box(escena, (x + dx, MURO - 0.008, 2.0), (0.035, 0.03, 1.9), BERENJENA_2, 0.01)
        for z in (1.05, 2.95):
            box(escena, (x, MURO - 0.008, z), (w + 0.035, 0.03, 0.035), BERENJENA_2, 0.01)
    box(escena, (0, MURO - 0.02, S + 0.24), (4.72, 0.06, 0.48), BERENJENA_3, 0.015)
    box(escena, (0, MURO - 0.045, S + 0.5), (4.74, 0.05, 0.05), brass(), 0.012)
    box(escena, (0, MURO + 0.08, 3.15), (4.8, 0.3, 0.09), brass(), 0.025)
    for y, x, w, h in ((-1.55, -0.1, 3.9, 0.94), (-0.52, 1.2, 1.3, 1.16)):
        box(escena, (x, y, S + 0.004), (w + 0.07, h + 0.07, 0.014), brass(), 0.004)
        box(escena, (x, y, S + 0.01), (w, h, 0.02), GRANATE, 0.006)
    box(escena, (1.2, -1.02, S + 0.01), (1.3, 0.2, 0.0202), GRANATE, 0.006)
    box(escena, (-0.1, -1.55, S + 0.021), (3.66, 0.7, 0.004), GRANATE_2, 0.001)


def hacer_farol(escena):
    """Farol enorme colgado de un brazo de pared. Apagado y encendido son dos globos."""
    x, y, z = FAROL
    cyl(escena, (x, MURO - 0.03, z + 0.22), 0.15, 0.07, brass(), 0.018, FRONT, n=36)
    line(escena, [(x, MURO - 0.04, z + 0.22), (x, 0.95, z + 0.52), (x, y, z + 0.62)], 0.04, brass(), soft=True)
    line(escena, [(x, MURO - 0.04, z + 0.1), (x, 1.05, z + 0.14), (x, 0.8, z + 0.5)], 0.026, brass(), soft=True)
    g = group("Farol", escena, (x, y, z + 0.6))
    cyl(g, (0, 0, -0.07), 0.03, 0.12, brass(), 0.006, n=16)
    cyl(g, (0, 0, -0.19), 0.36, 0.15, brass(), 0.02, n=48, top=0.12)
    ball(g, (0, 0, -0.6), 0.39, NIEBLA, n=40)
    for a in range(6):
        r = group("Varilla", g, (0, 0, -0.6), (0, 0, a * pi / 3))
        ring(r, Z, 0.415, 0.016, brass(), a0=-pi / 2.1, a1=pi / 2.1, rot=FRONT)
    ring(g, (0, 0, -0.6), 0.415, 0.018, brass())
    cyl(g, (0, 0, -1.02), 0.17, 0.08, brass(), 0.02, n=36, top=0.24)
    ball(g, (0, 0, -1.09), 0.055, brass(), n=20)
    luz = group("Luz menta", g, (0, 0, -0.6))
    ball(luz, Z, 0.4, lit(mint, 1.5), n=40)
    ring(luz, Z, 0.52, 0.02, lit(mint, 1.3), rot=(pi / 2, 0, deg(GIRO)))
    inclina(g, lambda f: (0.5 * MECE(f), MECE(f), 0))
    visible(luz, (4, 34))


def calendario(par, sitio, lado):
    """Emblema de la aplicación: hoja de calendario con cuadrícula de latón, de cara a -y."""
    g = group("Calendario", par, sitio, Z, lado / 0.2)
    box(g, Z, (0.22, 0.02, 0.22), brass(), 0.008)
    box(g, (0, -0.008, -0.015), (0.19, 0.02, 0.15), PORCELANA, 0.006)
    box(g, (0, -0.012, 0.08), (0.19, 0.02, 0.035), PETROLEO, 0.006)
    for i in range(2):
        box(g, (-0.032 + i * 0.064, -0.019, -0.015), (0.01, 0.008, 0.15), brass(), 0.002)
        box(g, (0, -0.019, -0.04 + i * 0.05), (0.19, 0.008, 0.01), brass(), 0.002)


def hacer_portero(escena):
    """El portero: abrigo de porcelana, gorra de plato y hombreras verde petróleo, guantes y botones de latón."""
    raiz = group("Portero", escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.23), 0.085, 0.42, PETROLEO_2, 0.03, top=0.095)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.09), ink, 0.035)
        ball(c, (s * 0.235, -0.02, 0.925), (0.125, 0.115, 0.06), PETROLEO, n=28)  # hombreras
        ring(c, (s * 0.235, -0.02, 0.905), 0.118, 0.018, brass())
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, PORCELANA)
        cyl(b, (0, 0, -0.2), 0.062, 0.4, PORCELANA, 0.02, top=0.075)
        cyl(b, (0, 0, -0.36), 0.074, 0.08, PETROLEO, 0.012)
        cyl(b, (0, 0, -0.405), 0.07, 0.02, brass(), 0.005)
        ball(b, (0, 0, -BRAZO), 0.072, MARFIL)
        cyl(b, (0, 0, -BRAZO - 0.08), 0.024, 0.14, MARFIL, 0.01, n=16)  # índice
        graba(b, "rotation_euler", lambda f, s=s: PAPEL.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: PAPEL.brazo(s, f)[1])
    cyl(c, (0, 0, 0.71), 0.21, 0.46, PORCELANA, 0.07, top=0.19)
    cyl(c, (0, 0, 0.44), 0.255, 0.26, PORCELANA, 0.03, top=0.215)  # faldón
    cyl(c, (0, 0, 0.325), 0.258, 0.03, PETROLEO, 0.008)
    cyl(c, (0, 0, 0.565), 0.224, 0.05, PETROLEO, 0.012)
    box(c, (0, -0.225, 0.565), (0.08, 0.02, 0.06), brass(), 0.008)
    for s in (-1, 1):
        for z in (0.66, 0.77):
            ball(c, (s * 0.055 - 0.02, -0.212, z), 0.018, brass(), n=14)
    calendario(c, (0.115, -0.2, 0.8), 0.12)
    cyl(c, (0, 0, 0.95), 0.1, 0.07, PETROLEO, 0.015)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.17), (0.207, 0.17, 0.18), BIGOTE)
    ball(n, (0, -0.2, 0.125), (0.032, 0.035, 0.03), "#c98860", n=16)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.165), (0.021, 0.013, 0.029), ink)
        ball(n, (s * 0.052, -0.19, 0.078), (0.062, 0.028, 0.024), BIGOTE, n=18)
        ball(n, (s * 0.198, 0, 0.13), (0.028, 0.045, 0.05), PIEL, n=16)
    cyl(n, (0, 0, 0.265), 0.205, 0.09, PETROLEO_2, 0.012)
    cyl(n, (0, 0, 0.3), 0.212, 0.02, brass(), 0.006)
    cyl(n, (0, -0.01, 0.36), 0.21, 0.11, PETROLEO, 0.03, top=0.265)
    ball(n, (0, -0.17, 0.235), (0.17, 0.13, 0.02), ink, n=24)  # visera
    ball(n, (0, -0.225, 0.345), (0.04, 0.02, 0.04), brass(), n=18)
    graba(raiz, "location", lambda f: (*PORTERO, S + PAPEL.sube(f)))
    inclina(c, lambda f: (0, 0, PAPEL.rumbo(f)))
    inclina(n, PAPEL.cabeza)


def hacer_cordon(escena):
    """Dos postes de latón y el cordón de terciopelo, en eslabones que siguen la curva."""
    for x, y in POSTES:
        cyl(escena, (x, y, S + 0.04), 0.2, 0.06, brass(), 0.02, n=40, top=0.17)
        cyl(escena, (x, y, S + 0.46), 0.036, 0.82, brass(), 0.01, n=24)
        cyl(escena, (x, y, GANCHO), 0.062, 0.07, NOGAL_3, 0.012, n=28)
        ball(escena, (x, y, GANCHO + 0.12), 0.085, brass(), n=28)
    n = 13
    for i in range(n):
        g = group("Eslabón", escena)
        cyl(g, (0, 0, -0.5), 0.05, 1.0, TERCIOPELO, 0.004, n=16)

        def tramo(f, i=i):
            return resta(en_cordon((i + 1) / n, f), en_cordon(i / n, f))
        graba(g, "location", lambda f, i=i: en_cordon(i / n, f))
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(tramo(f)))
        graba(g, "scale", lambda f, tramo=tramo: (1, 1, 1.12 * hypot(*tramo(f))))
    m = group("Mosquetón", escena)
    ball(m, Z, 0.068, brass(), n=24)
    graba(m, "location", CABO)


def hacer_silueta(escena, giro):
    """La silueta gris lisa, en su peana, que pasa por delante."""
    ve = group("Silueta a la vista", escena)
    g = group("Silueta", ve)
    box(g, (0, 0, 0.035), (0.62, 0.22, 0.07), NOGAL_2, 0.02)
    persona(group("Cartón", g, (0, 0, 0.05), Z, TALLA), 0.07, GRIS)
    graba(g, "location", lambda f: silueta_en(f)[0])
    inclina(g, lambda f: (0, silueta_en(f)[1], giro))
    visible(ve, (1, 34))


def hacer_papelera(escena):
    """Papelera ancha de chapa, con un disco delante: el aspa está gris hasta que cae la tarjeta."""
    g = group("Papelera", escena, (*PAPELERA, S), (0, 0, deg(GIRO)))
    box(g, (0, 0, 0.03), (0.98, 0.36, 0.05), ink, 0.012)
    for s in (-1, 1):
        box(g, (0, s * 0.2, 0.36), (1.08, 0.04, 0.7), PETROLEO, 0.015)
        box(g, (s * 0.52, 0, 0.36), (0.04, 0.4, 0.7), PETROLEO_2, 0.015)
        box(g, (0, s * 0.2, 0.71), (1.12, 0.06, 0.05), brass(), 0.015)
        box(g, (s * 0.53, 0, 0.71), (0.06, 0.44, 0.05), brass(), 0.015)
    cyl(g, (0, -0.225, 0.37), 0.27, 0.04, PORCELANA, 0.012, FRONT, n=48)
    ring(g, (0, -0.245, 0.37), 0.25, 0.014, brass(), rot=FRONT)
    for nombre, tono, tramos in (("gris", GRIS_2, ((1, 61), (67, 98))), ("coral", lit(coral, 1.3), ((62, 66),))):
        a = group("Aspa " + nombre, g, (0, -0.255, 0.37))
        for grados in (45, -45):
            box(a, Z, (0.36, 0.035, 0.085), tono, 0.012, (0, deg(grados), 0))
        visible(a, *tramos)
    inclina(g, lambda f: (0, -GOLPE(f), GIRO))
    graba(g, "location", lambda f: (*PAPELERA, S + 0.55 * sin(deg(GOLPE(f)))))


def hacer_tarjeta(escena):
    ve = group("Tarjeta a la vista", escena)
    g = group("Tarjeta", ve)
    tarjeta(g)
    pie = group("Corredera", g, (0, -0.52, 0))
    box(pie, Z, (0.7, 0.07, 0.2), brass(), 0.02)

    def sitio(f):  # al resbalar se ladea sobre una esquina, sin hundirse en el mostrador
        ladeo = abs(sin(deg(TARJETA_G(f)[1]))) if f > 66 else 0
        return suma(TARJETA(f), (0, 0, 0.35 * ladeo))
    graba(g, "location", sitio)
    inclina(g, TARJETA_G)
    graba(g, "scale", lambda f: (T_MESA if f > 66 else T_MANO,) * 3)
    visible(pie, (67, 98))
    visible(ve, (35, 98))


def hacer_ventanilla(escena):
    """La ventanilla del directorio: cuerpo de nogal con cajones, mostrador, casillero, persiana de lamas y piloto."""
    x, y = VENTANA, FRENTE
    box(escena, (x, (y + MURO) / 2, (S + MOSTRADOR) / 2), (1.7, MURO - y, MOSTRADOR - S), NOGAL, 0.03)
    for i in range(6):
        cx, cz = x + (i % 3 - 1) * 0.54, 0.66 + i // 3 * 0.34
        box(escena, (cx, y - 0.015, cz), (0.49, 0.05, 0.29), NOGAL_2, 0.016)
        ball(escena, (cx, y - 0.055, cz), (0.04, 0.035, 0.03), brass(), n=18)
    for s in (-1, 1):
        box(escena, (x + s * 0.755, (y + MURO) / 2, 2.0), (0.19, MURO - y, 1.36), NOGAL, 0.025)
        box(escena, (x + s * 0.755, y - 0.01, 1.98), (0.1, 0.03, 1.1), NOGAL_2, 0.012)
        box(escena, (x + s * 0.65, y + 0.05, 1.94), (0.03, 0.08, 1.2), brass(), 0.008)  # guías
    box(escena, (x, MURO - 0.03, 1.95), (1.34, 0.04, 1.24), NOGAL_3, 0.01)
    for i in range(6):  # casillero del fondo
        box(escena, (x + (i % 3 - 1) * 0.42, MURO - 0.06, 1.68 + i // 3 * 0.46), (0.36, 0.04, 0.38), ink, 0.01)
        box(escena, (x + (i % 3 - 1) * 0.42, MURO - 0.09, 1.58 + i // 3 * 0.46), (0.28, 0.04, 0.12), CREMA, 0.008)
    box(escena, (x, (y + MURO) / 2 - 0.03, 2.71), (1.76, MURO - y + 0.08, 0.32), NOGAL_2, 0.03)
    box(escena, (x, (y + MURO) / 2 - 0.05, 2.89), (1.88, MURO - y + 0.16, 0.06), brass(), 0.02)
    box(escena, (x - 0.05, 0.4, MOSTRADOR - 0.03), (2.06, 0.58, 0.06), ROBLE, 0.022)
    box(escena, (x - 0.05, 0.12, MOSTRADOR - 0.03), (2.08, 0.03, 0.075), brass(), 0.01)
    for px in (0.62, 2.3):
        cyl(escena, (px, 0.2, (S + MOSTRADOR) / 2 - 0.03), 0.045, MOSTRADOR - S - 0.06, NOGAL_3, 0.01, n=20, top=0.055)
    p = group("Persiana", escena, (x, y + 0.05, 2.0))
    for i in range(8):
        lama = group("Lama", p)
        box(lama, (0, 0, LAMA / 2), (1.3, 0.045, LAMA - 0.012), CREMA if i else brass(), 0.016)
        box(lama, (0, -0.012, 0.012), (1.28, 0.04, 0.02), ROBLE_2, 0.005)
        graba(lama, "location", lambda f, i=i: (0, 0, min(PERSIANA(f) + i * LAMA, TOPE + i * 0.012) - 2.0))
    inclina(p, lambda f: (0, TIEMBLA(f), 0))
    piloto = group("Piloto", escena, (x, y + 0.1, 3.02))
    cyl(piloto, (0, 0, -0.07), 0.17, 0.07, brass(), 0.018, n=36)
    ball(piloto, (0, 0, 0.01), 0.13, GRIS, n=28)
    luz = group("Piloto coral", piloto, (0, 0, 0.01))
    ball(luz, Z, 0.142, lit(coral, 1.8), n=28)
    ring(luz, Z, 0.21, 0.02, lit(coral, 1.4), rot=(pi / 2, 0, deg(GIRO)))
    visible(luz, (90, 98))


def hacer_brazo(escena):
    """El brazo del directorio: manga de nogal, puño de latón y guante con dos dedos hacia abajo."""
    ve = group("Brazo a la vista", escena)
    g = group("Brazo del directorio", ve)
    cyl(g, (0, 0.24, 0.03), 0.095, 0.34, NOGAL_2, 0.02, FRONT, n=28)
    cyl(g, (0, 0.07, 0.03), 0.112, 0.06, brass(), 0.014, FRONT, n=32)
    ball(g, (0, -0.02, 0.02), (0.1, 0.12, 0.085), MARFIL, n=24)
    for s in (-1, 1):
        cyl(g, (s * 0.04, -0.03, -0.065), 0.028, 0.11, MARFIL, 0.012, n=16)
    graba(g, "location", MANO)
    visible(ve, (67, 90))


def hacer_planta(escena):
    """Planta baja en maceta de latón, a la derecha. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (2.24, -1.2, S))
    cyl(m, (0, 0, 0.14), 0.13, 0.28, brass(), 0.025, top=0.18)
    cyl(m, (0, 0, 0.275), 0.16, 0.02, NOGAL_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.27))
    ramas = (10, 6, 0.62), (80, 20, 0.5), (155, 18, 0.55), (230, 20, 0.44), (300, 22, 0.5)
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.09, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    mece = camino([(1, 0.0)], valores_sacude(23, 30, 8.0), valores_sacude(37, 43, 5.0), valores_sacude(90, 94, 6.0))
    inclina(mata, lambda f: (0.5 * mece(f), mece(f), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, ROBLE, 0.004, n=112)
    for i in range(7):  # juntas de la tarima
        y = -2.1 + i * 0.6
        box(escena, (0, y, S + 0.001), (2 * (2.58 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), ROBLE_2, 0.001)
    hacer_sala(escena)
    hacer_farol(escena)
    hacer_ventanilla(escena)
    hacer_brazo(escena)
    hacer_portero(escena)
    hacer_cordon(escena)
    hacer_papelera(escena)
    hacer_silueta(escena, cfg.get("angle", CAMERA[2]) - ESC)
    hacer_tarjeta(escena)
    hacer_planta(escena)
    return dict(ACCIONES)
