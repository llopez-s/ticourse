"""Cuatro VPN y dos carriles: un peaje con un carril ámbar (UDP), otro celeste (TCP) y cuatro vehículos distintos.

La calzada cruza la isla en diagonal, de la esquina de delante a la izquierda a la del fondo a la derecha. Encima, la
marquesina mostaza con un cartel por carril; debajo, dos cabinas con cobrador y barrera. Pasan una berlina celeste con
candado (TLS), otra igual con franja ámbar (DTLS), un biplaza lila sin adornos (WireGuard) y un furgón acorazado
(IPsec). No hay letras ni cifras: el cartel ámbar lleva tres puntas sueltas y el celeste, dos eslabones enlazados.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  tls        1 la berlina celeste, al principio de su carril, coge impulso y frena ante la barrera     reposo 11-12
            13 sube la barrera celeste                                                                 reposo 21-22
            23 la berlina cruza, el cobrador se asoma y saluda, y la barrera baja                      reposo 32-34
  dtls      35 la berlina de franja llega por el carril celeste y frena                                reposo 43-44
            45 volantazo al carril ámbar, cuya barrera sube                                            reposo 56-57
            58 cruza por el ámbar y la barrera baja detrás                                             reposo 65-66
  wg        67 llega el biplaza; al otro lado ya está aparcado el furgón                               reposo 76-77
            78 sube la barrera ámbar y el biplaza se agacha                                            reposo 85-86
            87 acelera, da un brinco y frena junto al furgón, que bota                                 reposo 96-98
  solo      99 tres vehículos en el ámbar y la celeste en el suyo: cae la barrera ámbar y un cono      reposo 108-109
           110 los tres frenan y botan en cadena                                                       reposo 120-121
           122 sube la barrera celeste y solo pasa la berlina celeste                                  reposo 133-136
  choca    137 la berlina de franja se encara con el carril cerrado y amaga                            reposo 145-146
           147 se lanza, choca con la barrera y sale rebotada, con el parachoques torcido              reposo 157-158
           159 se le cae el parachoques y sale un disco coral                                          reposo 166-168
  mira     169 la persona de Informática llega con la lupa por la calzada vacía                        reposo 178-179
           180 mira la cabina ámbar: su flecha cae y se clava en el carril                             reposo 188-189
           190 pasa a la cabina celeste: su flecha menta crece hacia arriba                            reposo 198-200
  ipsec    201 el furgón llega con peso y se para ante la cabina ámbar                                 reposo 211-212
           213 sube la barrera ámbar, el furgón cruza despacio y la barrera baja                       reposo 224-225
           226 saltan el cartel ámbar y el celeste, y cada cobrador señala el suyo                     reposo 235-236
"""

from math import atan, cos, pi, radians as deg, sin, sqrt

from maquetas.gestos import golpe, sacude, valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, ring, rims

CAMERA = (7.8, 1.5, 16, 25)
ACCIONES = dict(tls=[1, 34], dtls=[35, 66], wg=[67, 98], solo=[99, 136], choca=[137, 168], mira=[169, 200],
                ipsec=[201, 236])
# Frenazos, barreras pasadas de alto, brinco del biplaza, choque, parachoques en el aire, flechas y carteles en alto.
EXTREMOS = [9, 19, 27, 50, 55, 91, 94, 104, 113, 128, 153, 155, 162, 184, 196, 209, 229, 232]
LATE_ANCHORS = {"franja": 57, "furgon": 224, "biplaza": 96, "dtls": 57, "wg": 96, "solo": 108, "choca": 164,
                "mira": 188}

ANCHORS = {
    "udp": (0.8673, 0.4902, 1.676),
    "tcp": (-0.2297, 1.5132, 1.676),
    "berlina": (-0.6971, 0.3082, 1.236),
    "franja": (0.4, -0.7148, 1.236),
    "furgon": (2.0709, 1.077, 1.376),
    "biplaza": (1.3889, 0.3457, 0.876),
    "tls": (-0.5297, 0.9862, 1.156),
    "dtls": (0.816, -0.2687, 1.096),
    "wg": (1.6852, 0.3702, 0.696),
    "solo": (1.0615, -0.0054, 1.156),
    "choca": (1.5935, 0.5651, 0.76),
    "mira": (0.0441, -0.4513, 1.626),
    "ipsec": (1.1141, 0.1097, 2.96),
    "foco": (0.35, 0.3, 2.0),
}

G, S = 0.36, 0.376  # césped y calzada
FIN = ACCIONES["ipsec"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC, DIAGONAL = CAMERA[2], 31.0
GIRO = "rotation_euler"

ASFALTO, MOSTAZA, MOSTAZA_2, CESPED = "#59657a", "#e0a83a", "#b98423", "#8fb8a2"
AMBAR, AMBAR_2, CELESTE_2, CELESTE_3 = "#f0a73c", "#a96a12", "#3f7fc0", "#2f6aa8"
LILA, LILA_2, ACERO, ACERO_2, ACERO_3 = "#9a86d6", "#7863b8", "#8d98a6", "#5f6a79", "#a9b3bf"
CREMA, HOJA, HOJA_2, TRONCO, GOMA, GRANATE = "#f6ecd6", "#5f9c80", "#79b394", "#8a6242", "#1d2129", "#7a2f3a"
OCRE, OCRE_2, CAMISA, CASTANO, PIEL = "#c98f3a", "#a87428", "#f0ead9", "#5a3425", "#e0a67c"

# Planta del peaje en (avance, través): se circula hacia +avance; el carril ámbar es el más cercano a la cámara.
UDP, TCP = -0.78, 0.72
ISLA_U, ISLA_T = -0.03, 1.47
CABINA, BARRERA = 0.95, 0.36  # avance de las cabinas y de los brazos
LARGO = dict(berlina=0.94, franja=0.94, furgon=1.0, biplaza=0.9)
ESPERA = 0.22 - LARGO["berlina"] / 2  # el morro, a un palmo de la barrera
ESPERA_F = 0.22 - LARGO["furgon"] / 2
LEJOS = 2.2
LEJOS_T = 2.3  # la celeste, algo más allá para que la marquesina no la tape
TECHO, LOSA = 2.34, 0.22  # cara de abajo y grueso de la marquesina
ALTO_CARTEL = TECHO + LOSA + 0.4
CARTELES = {"udp": (0.84, -0.74), "tcp": (0.84, 1.2)}
RADIO = 2.9


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f < f1:
                return mezcla(a, b, (1 - cos(pi * (f - f0) / (f1 - f0))) / 2)
            if f == f1:
                return b
        return claves[-1][1]
    return valor


def pulsos(*golpes):
    """Suma de medias ondas [(inicio, fin, altura)]: un cabeceo, un bote, un temblor."""
    return lambda f: sum(h * sin(pi * (f - a) / (b - a)) for a, b, h in golpes if a < f < b)


def frenazo(a, grados):
    """El morro se hunde al frenar, rebota y se asienta."""
    return (a, a + 3, grados), (a + 3, a + 5, -grados * 0.45)


def bote(a, alto, dura=4):
    return a, a + dura, alto


def tramo_de(f):
    return next(n for n, (a, b) in ACCIONES.items() if a <= f <= b)


def por_accion(otra, **pistas):
    """Une una pista por acción; en las demás, la pieza espera en `otra`."""
    return lambda f: pistas[tramo_de(f)](f) if tramo_de(f) in pistas else otra


# Avance de cada vehículo.
AVANCE = dict(
    berlina=por_accion(
        ESPERA,
        tls=pista((1, -2.05), (4, -2.15), (9, ESPERA + 0.05), (11, ESPERA), (23, ESPERA), (25, ESPERA - 0.08),
                  (30, LEJOS_T + 0.05), (32, LEJOS_T)),
        solo=pista((124, ESPERA), (127, ESPERA - 0.1), (131, LEJOS_T + 0.05), (133, LEJOS_T))),
    franja=por_accion(
        -1.29,
        dtls=pista((35, -2.2), (37, -2.26), (41, -1.66), (43, -1.7), (45, -1.7), (46, -1.76), (54, ESPERA + 0.04),
                   (56, ESPERA), (58, ESPERA), (59, ESPERA - 0.05), (63, LEJOS + 0.05), (65, LEJOS)),
        solo=pista((99, -1.41), (110, -1.41), (114, -1.27), (116, -1.29)),
        choca=pista((137, -1.95), (140, -2.05), (143, -1.62), (145, -1.66), (147, -1.66), (149, -1.86),
                    (153, BARRERA - 0.55), (157, -1.05))),
    furgon=por_accion(
        ESPERA_F,
        wg=lambda f: LEJOS + 0.05,
        solo=pista((99, -0.36), (107, -0.36), (111, -0.25), (113, ESPERA_F)),
        ipsec=pista((201, -1.95), (203, -2.0), (209, ESPERA_F + 0.05), (211, ESPERA_F), (215, ESPERA_F),
                    (216, ESPERA_F - 0.05), (222, LEJOS + 0.04), (224, LEJOS))),
    biplaza=por_accion(
        -2.26,
        wg=pista((67, -2.1), (68, -2.16), (73, ESPERA + 0.08), (75, ESPERA + 0.02), (87, ESPERA + 0.02),
                 (88, ESPERA - 0.1), (94, 1.25), (96, 1.2)),
        solo=pista((99, -2.38), (113, -2.38), (117, -2.24), (119, -2.26))),
)
CAMBIA = (-1.76, ESPERA)  # avance entre el que la berlina de franja cambia de carril


def cambio(avance):
    """(través, rumbo) de la berlina de franja en el volantazo: una ese entre los dos carriles."""
    a, b = CAMBIA
    t = max(0.0, min(1.0, (avance - a) / (b - a)))
    return TCP + (UDP - TCP) * (1 - cos(pi * t)) / 2, atan((UDP - TCP) * pi / 2 * sin(pi * t) / (b - a))


def traves(n, f):
    """(través, rumbo en radianes)."""
    if n == "berlina":
        return TCP, 0.0
    return cambio(AVANCE[n](f)) if n == "franja" and tramo_de(f) == "dtls" else (UDP, 0.0)


# Grados de la carrocería: positivo, morro abajo.
CABECEO = dict(
    berlina=pulsos((1, 6, -5), *frenazo(8, 8), (15, 19, 3), (23, 28, -7), *frenazo(29, 8), (110, 114, 3),
                   (124, 129, -7), *frenazo(130, 8)),
    franja=pulsos((35, 39, -5), *frenazo(40, 8), (45, 50, -6), *frenazo(53, 7), (58, 62, -7), *frenazo(62, 8),
                  *frenazo(111, 11), (137, 141, -7), *frenazo(142, 9), (147, 152, -8), (153, 156, 13), (156, 158, -4),
                  (159, 163, 5), (163, 166, -4)),
    furgon=pulsos((93, 96, 5), (96, 98, -2), *frenazo(108, 10), (201, 206, -4), (207, 210, 8), (210, 212, -3),
                  (215, 220, -5), (221, 224, 6)),
    biplaza=pulsos((67, 71, -5), *frenazo(72, 9), (78, 83, -5), (87, 90, -8), *frenazo(93, 10), *frenazo(114, 11),
                   (124, 128, 4)),
)
TUMBA = pulsos((46, 50, 9), (50, 55, -11))  # la berlina de franja se tumba en el volantazo
BRINCO = pulsos((87, 91, -13), (91, 94, 9))  # el biplaza entero, en el aire
ALTURA = dict(
    berlina=pulsos(bote(17, 0.05), bote(29, 0.05, 3), bote(131, 0.05, 2)),
    franja=pulsos(bote(41, 0.05, 2), bote(54, 0.04, 2), bote(63, 0.05, 2), bote(112, 0.17), bote(153, 0.16),
                  bote(159, 0.06)),
    furgon=pulsos(bote(93, 0.15), bote(109, 0.14), bote(209, 0.04, 2)),
    biplaza=pulsos(bote(80, 0.04), bote(88, 0.36, 6), bote(115, 0.18), bote(126, 0.06)),
)
SALE_VEHICULO = dict(berlina=("tls", "solo"), franja=("dtls", "solo", "choca"), furgon=("wg", "solo", "ipsec"),
                     biplaza=("wg", "solo"))

# Grados de cada barrera: 0 cerrada, 84 abierta.
ABRE = 84.0


def sube(a, b):
    return valores_gesto(a, b, 0.0, ABRE, 0.09, 0.07)


def baja(a, b):
    """Cae con rebote."""
    toca = a + round((b - a) * 0.55)
    return (a, ABRE), (toca, 0.0), ((toca + b) // 2, 9.0), (b, 0.0)


BARRERA_U = pista((1, 0.0), *sube(51, 57), *baja(61, 65), *sube(78, 85), *baja(91, 96), (98, 0.0), (99, ABRE),
                  *baja(100, 107), *sube(213, 217), *baja(220, 224))
BARRERA_T = pista(*sube(13, 21), *baja(27, 32), *sube(122, 127), *baja(130, 134))
VIBRA = pulsos((152, 155, 14), (155, 157, -8), (157, 159, 4))  # la que recibe el choque

CONO = (0.72, UDP)
CONO_Z, CONO_K = valores_cae(102, 109, (*CONO, S + 1.0), (*CONO, S))
CONO_BOTE = pulsos(bote(153, 0.22), bote(157, 0.05, 2))
CONO_VUELCO = pulsos((153, 156, 20), (156, 159, -8))

# El parachoques: puesto, torcido tras el choque y en el suelo.
PUESTO, CAIDO = (LARGO["franja"] / 2 + 0.005, 0.0, 0.17), (0.7, 0.05, 0.062)
SUELTO = dict(valores_lanza(159, 163, PUESTO, CAIDO, 0.36) + valores_lanza(163, 165, CAIDO, CAIDO, 0.09))
PARA_X = pista((153, 0.0), (155, 26.0), (156, 16.0), (158, 20.0), (159, 20.0), (163, -8.0), (165, 0.0))
PARA_Z = pista((159, 0.0), (163, 38.0), (165, 32.0))
NO, NO_K = (1.5, UDP, 0.86), pista((160, HIDE), (163, 1.2), (165, 0.95), (166, 1.0))

# La persona de Informática y su lupa.
ENTRA, VE_U, VE_T = (-2.5, -0.5), (-0.6, -0.34), (-0.42, 1.22)
SITIO = pista((169, ENTRA), (177, VE_U), (190, VE_U), (195, VE_T))
RUMBO = pista((169, 97.0), (176, 97.0), (178, 104.0), (190, 104.0), (191, 160.0), (194, 160.0), (196, 92.0))
BRAZO_G = pista((169, -30.0), (180, -30.0), (181, -14.0), (185, -112.0), (187, -104.0), (190, -104.0),
                (192, -48.0), (194, -48.0), (197, -112.0), (198, -104.0))
LUPA_G = pista((169, 48.0), (173, 36.0), (177, 48.0), (180, 48.0), (181, 78.0), (185, -12.0),
               (187, 0.0), (190, 0.0), (192, 62.0), (194, 62.0), (197, -10.0), (198, 0.0))
MIRADA = pista((169, (0, -20)), (174, (0, -20)), (178, (0, -64)), (180, (0, -64)), (184, (-8, -10)), (190, (-8, -10)),
               (192, (0, 0)), (196, (-8, -8)), (198, (-4, -50)))
PASEO = ((169, 177), (190, 196))
FLECHA_U, FLECHA_T = (-0.1, UDP), (-0.06, 0.52)
FU_Z, FU_K = valores_cae(181, 188, (*FLECHA_U, 2.5), (*FLECHA_U, S + 0.008))
FU_VE = pista((180, HIDE), (182, 1.0))
FT_K = pista((192, HIDE), (193, 0.12), (196, 1.16), (197, 0.95), (198, 1.0))

# Cobradores: cuánto se asoman (0 a 1), ángulo del brazo y giro de la cabeza.
BRAZO_T = pista((22, 20.0), (24, 128.0), (26, 100.0), (28, 142.0), (30, 104.0), (32, 128.0), (34, 128.0), (35, 20.0),
                (122, 20.0), (125, 128.0), (127, 100.0), (129, 142.0), (131, 104.0), (133, 128.0), (136, 128.0),
                (137, 20.0), (228, 20.0), (229, 8.0), (232, 160.0), (234, 150.0))
ASOMA_T = pista((22, 0.0), (24, 1.0), (34, 1.0), (35, 0.0), (122, 0.0), (125, 1.0), (136, 1.0), (137, 0.0), (228, 0.0),
                (231, 1.0))
BRAZO_U = pista((50, 20.0), (53, 120.0), (57, 105.0), (61, 128.0), (65, 118.0), (66, 118.0), (67, 20.0), (100, 20.0),
                (103, 100.0), (105, 88.0), (136, 88.0), (137, 20.0), (152, 20.0), (154, 158.0), (157, 148.0),
                (168, 148.0), (169, 20.0), (225, 20.0), (226, 8.0), (229, 160.0), (231, 150.0))
ASOMA_U = pista((50, 0.0), (53, 0.8), (66, 0.8), (67, 0.0), (100, 0.0), (103, 1.0), (136, 1.0), (137, 0.0), (152, 0.0),
                (154, 0.55), (168, 0.55), (169, 0.0), (225, 0.0), (228, 1.0))
CARA_U = pista((35, 0.0), (45, -40.0), (56, -28.0), (62, 34.0), (66, 34.0), (67, -30.0), (86, -30.0), (93, 30.0),
               (98, 30.0), (99, -26.0), (136, -26.0), (137, -34.0), (168, -34.0), (169, 0.0), (180, 0.0), (184, -30.0),
               (189, -30.0), (193, 0.0), (200, 0.0), (201, -32.0), (212, -32.0), (221, 32.0), (226, 0.0))
CARA_T = pista((1, -34.0), (22, -30.0), (30, 32.0), (34, 32.0), (35, -30.0), (46, -30.0), (55, 20.0), (98, 20.0),
               (99, -30.0), (124, -30.0), (131, 32.0), (136, 32.0), (137, 0.0), (152, 0.0), (155, 26.0), (168, 26.0),
               (169, 0.0), (190, 0.0), (194, -30.0), (200, -30.0), (201, 10.0), (228, 10.0), (231, 0.0))

# Cada cartel se agacha, salta de su mástil y cae con rebote.
CARTEL_Z = dict(udp=pista((226, 0.0), (227, -0.04), (229, 0.3), (231, 0.0), (232, 0.07), (233, 0.0)),
                tcp=pista((229, 0.0), (230, -0.04), (232, 0.3), (234, 0.0), (235, 0.03), (236, 0.0)))
CARTEL_G = dict(udp=pulsos((227, 231, 13), (231, 234, -6)), tcp=pulsos((230, 234, -13), (234, 236, 4)))


def zancada(f):
    """(apertura de piernas en grados, bote). Acaba con los pies juntos."""
    for a, b in PASEO:
        if a < f < b:
            t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
            return 28 * sin(t) * junta, 0.04 * abs(cos(t)) * junta
    return 0.0, 0.0


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    borde = -0.27  # la cara de la cabina que da a su carril
    planta = dict(
        udp=(CABINA, ISLA_U + borde, S + 1.3),
        tcp=(CABINA, ISLA_T + borde, S + 1.3),
        berlina=(ESPERA, TCP, S + 0.86),
        franja=(ESPERA, UDP, S + 0.86),
        furgon=(LEJOS, UDP, S + 1.0),
        biplaza=(1.2, UDP, S + 0.5),
        tls=(BARRERA, TCP + 0.34, S + 0.78),
        dtls=(BARRERA, UDP, S + 0.72),
        wg=(1.42, UDP - 0.2, S + 0.32),
        solo=(CONO[0], CONO[1], S + 0.78),
        choca=(NO[0], NO[1], NO[2] - 0.1),
        mira=(VE_U[0] + 0.3, VE_U[1], S + 1.25),
        ipsec=(CARTELES["udp"][0], CARTELES["udp"][1], ALTO_CARTEL),
    )
    fuera = {k: tuple(round(v, 4) for v in (*gira(p, ESC + DIAGONAL), p[2])) for k, p in planta.items()}
    return {**fuera, "foco": (0.35, 0.3, 2.0)}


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


def visible(ob, *tramos):
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    reposo = tuple(ob.rotation_euler)
    for f in BORDES:
        key(ob, f, GIRO, reposo)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)


# Vehículos: el morro mira a +x y el origen está en el suelo ------------------------------------------


def tronco(par, pos, ancho, fondo, alto, color, encoge=0.76, bisel=0.02):
    """Tronco de pirámide de base rectangular: lunas y parabrisas inclinados."""
    g = group("Tronco", par, pos, Z, (ancho, fondo, 1))
    return cyl(g, Z, 1 / sqrt(2), alto, color, bisel, (0, 0, pi / 4), n=4, top=encoge / sqrt(2))


def hacer_eje(par, x, radio, ancho, grueso, llanta):
    """Dos ruedas; la llanta y los radios, solo en el lado que ve la cámara. Gira entero."""
    g, y = group("Eje", par, (x, 0, radio)), -ancho - grueso / 2
    for s in (-1, 1):
        cyl(g, (0, s * ancho, 0), radio, grueso, GOMA, 0.022, FRONT, n=32)
    cyl(g, (0, y, 0), radio * 0.64, 0.014, llanta, 0.004, FRONT, n=28)
    for k in range(2):
        box(g, (0, y - 0.008 - 0.003 * k, 0), (radio * 1.06, 0.012, 0.026), PORCELANA, 0.004, (0, k * pi / 2, 0))
    return g


def hacer_candado(par, pos):
    c = group("Candado", par, pos)
    box(c, (0, 0, 0.085), (0.24, 0.13, 0.17), brass(), 0.03)
    ring(c, (0, 0, 0.17), 0.075, 0.021, brass(rims), a0=0, a1=pi, rot=FRONT)
    cyl(c, (0, -0.066, 0.1), 0.03, 0.014, CARA, 0.004, FRONT, n=18)
    box(c, (0, -0.069, 0.065), (0.024, 0.014, 0.07), CARA, 0.003)


def hacer_berlina(raiz, c, franja):
    """Berlina celeste con candado en el techo. Devuelve los ejes y el parachoques delantero."""
    box(c, (0, 0, 0.22), (0.9, 0.52, 0.24), CELESTE, 0.075)
    box(c, (0, 0, 0.115), (0.8, 0.48, 0.05), CARA, 0.015)
    tronco(c, (-0.05, 0, 0.42), 0.58, 0.47, 0.2, CARA)
    box(c, (-0.05, 0, 0.53), (0.45, 0.375, 0.05), CELESTE, 0.022)
    for s in (-1, 1):
        box(c, (-0.05, s * 0.212, 0.425), (0.05, 0.03, 0.2), CELESTE, 0.01, (s * deg(16), 0, 0))
        cyl(c, (0.447, s * 0.17, 0.245), 0.052, 0.03, lit(CREMA, 1.2), 0.008, (0, pi / 2, 0), n=24)
        box(c, (-0.45, s * 0.18, 0.255), (0.024, 0.1, 0.07), lit(GRANATE, 0.8), 0.008)
    box(c, (-0.13, -0.263, 0.285), (0.07, 0.016, 0.02), brass(), 0.005)
    for x in (-0.28, 0.28):
        ring(c, (x, -0.262, 0.12), 0.15, 0.018, CELESTE_2, a0=0, a1=pi, rot=FRONT)
    box(c, (-0.458, 0, 0.165), (0.05, 0.54, 0.075), PORCELANA, 0.022)
    box(c, (-0.452, 0, 0.255), (0.02, 0.17, 0.06), PORCELANA, 0.006)
    if franja:
        box(c, (0, 0, 0.215), (0.914, 0.534, 0.085), AMBAR, 0.035)
        box(c, (0.335, 0, 0.336), (0.18, 0.25, 0.022), AMBAR, 0.007)
        box(c, (-0.375, 0, 0.336), (0.1, 0.25, 0.022), AMBAR, 0.007)
        box(c, (-0.05, 0, 0.55), (0.4, 0.25, 0.022), AMBAR, 0.007)
    hacer_candado(c, (-0.05, 0, 0.558 if franja else 0.55))
    p = group("Parachoques", c, PUESTO)
    box(p, Z, (0.055, 0.56, 0.085), PORCELANA, 0.024)
    for s in (-1, 1):
        box(p, (0.01, s * 0.12, 0.0), (0.055, 0.04, 0.12), brass(rims), 0.012)
    return [hacer_eje(raiz, x, 0.137, 0.262, 0.11, brass(rims)) for x in (-0.28, 0.28)], p


def hacer_furgon(raiz, c):
    """Furgón acorazado: caja blindada con remaches, mirillas, portón con volante y defensa delantera."""
    box(c, (0.004, 0, 0.21), (0.944, 0.54, 0.16), ACERO_2, 0.03)
    box(c, (-0.13, 0, 0.6), (0.7, 0.58, 0.68), ACERO, 0.05)
    box(c, (-0.13, 0, 0.955), (0.6, 0.48, 0.05), ACERO_2, 0.018)
    cyl(c, (-0.2, 0, 0.99), 0.13, 0.04, ACERO, 0.012, n=32)
    ring(c, (-0.2, 0, 1.012), 0.06, 0.014, brass())
    box(c, (0.345, 0, 0.42), (0.29, 0.53, 0.32), ACERO, 0.045)
    tronco(c, (0.325, 0, 0.67), 0.3, 0.5, 0.2, CARA, 0.78)
    box(c, (0.315, 0, 0.785), (0.25, 0.42, 0.045), ACERO, 0.016)
    box(c, (-0.13, -0.293, 0.6), (0.56, 0.025, 0.5), ACERO_3, 0.01)
    box(c, (-0.13, -0.308, 0.7), (0.34, 0.02, 0.1), CARA, 0.006)
    box(c, (-0.13, -0.308, 0.49), (0.44, 0.02, 0.05), ACERO_2, 0.006)
    for x in (-0.37, 0.11):
        for z in (0.39, 0.81):
            ball(c, (x, -0.306, z), 0.022, brass(), n=12)
    for s in (-1, 1):
        cyl(c, (0.488, s * 0.18, 0.36), 0.05, 0.03, lit(CREMA, 1.2), 0.008, (0, pi / 2, 0), n=24)
        box(c, (-0.483, s * 0.142, 0.6), (0.025, 0.255, 0.54), ACERO_3, 0.01)
        box(c, (-0.498, s * 0.2, 0.75), (0.02, 0.1, 0.08), CARA, 0.005)
        box(c, (-0.485, s * 0.21, 0.23), (0.03, 0.1, 0.06), lit(GRANATE, 0.8), 0.008)
    ring(c, (-0.51, 0, 0.55), 0.105, 0.017, brass(), rot=(0, pi / 2, 0))
    for k in range(2):
        box(c, (-0.508 - 0.004 * k, 0, 0.55), (0.018, 0.2, 0.022), brass(), 0.005, (k * pi / 2, 0, 0))
    box(c, (0.5, 0, 0.2), (0.06, 0.56, 0.12), CARA, 0.02)
    return [hacer_eje(raiz, x, 0.165, 0.27, 0.13, ACERO) for x in (-0.29, 0.31)]


def hacer_biplaza(raiz, c):
    """Biplaza lila, bajo y liso: dos asientos, parabrisas y nada más."""
    box(c, (0, 0, 0.18), (0.88, 0.48, 0.17), LILA, 0.075)
    box(c, (-0.29, 0, 0.27), (0.26, 0.44, 0.09), LILA, 0.04)
    box(c, (0.02, 0, 0.262), (0.34, 0.38, 0.016), CARA, 0.005)
    for s in (-1, 1):
        box(c, (-0.03, s * 0.095, 0.285), (0.17, 0.15, 0.05), CREMA, 0.02)
        box(c, (-0.13, s * 0.095, 0.36), (0.055, 0.142, 0.2), CREMA, 0.024, (0, deg(-12), 0))
        box(c, (0.02, s * 0.208, 0.27), (0.34, 0.05, 0.06), LILA, 0.02)
        cyl(c, (0.431, s * 0.165, 0.2), 0.042, 0.03, lit(CREMA, 1.2), 0.008, (0, pi / 2, 0), n=24)
        box(c, (-0.435, s * 0.15, 0.2), (0.024, 0.11, 0.04), lit(GRANATE, 0.8), 0.008)
    box(c, (0.2, 0, 0.34), (0.022, 0.4, 0.17), lit("#bfe3f2", 0.25), 0.008, (0, deg(-28), 0))
    ring(c, (0.12, 0.095, 0.345), 0.055, 0.012, CARA, rot=(0, deg(-65), 0))
    return [hacer_eje(raiz, x, 0.143, 0.236, 0.11, LILA_2) for x in (-0.27, 0.28)]


def anima_vehiculo(p, nombre):
    ve = group("Vehículo " + nombre, p)
    raiz = group("Sitio", ve)
    c = group("Carrocería", raiz, Z, Z, (1, 1.12, 1.14))
    parachoques = None
    if nombre in ("berlina", "franja"):
        ejes, parachoques = hacer_berlina(raiz, c, nombre == "franja")
    else:
        ejes = (hacer_furgon if nombre == "furgon" else hacer_biplaza)(raiz, c)
    avance, cabeceo, alto = AVANCE[nombre], CABECEO[nombre], ALTURA[nombre]
    brinca = BRINCO if nombre == "biplaza" else pulsos()
    tumba = TUMBA if nombre == "franja" else pulsos()
    radio = {"furgon": 0.165, "biplaza": 0.143}.get(nombre, 0.137)
    graba(raiz, "location", lambda f: (avance(f), traves(nombre, f)[0], S + alto(f)))
    graba(raiz, GIRO, lambda f: (0, deg(brinca(f)), traves(nombre, f)[1]))
    graba(c, GIRO, lambda f: (deg(tumba(f)), deg(cabeceo(f)), 0))
    # Al cabecear, la carrocería sube lo justo para no tocar el suelo.
    graba(c, "location", lambda f: (0, 0, 0.2 * abs(sin(deg(cabeceo(f))))))
    for eje in ejes:
        graba(eje, GIRO, lambda f: (0, avance(f) / radio, 0))
    if nombre == "franja":
        choque = ACCIONES["choca"]
        graba(parachoques, "location", lambda f: SUELTO.get(f, CAIDO if 165 < f <= choque[1] else PUESTO))
        graba(parachoques, GIRO, lambda f: (deg(PARA_X(f)), 0, deg(PARA_Z(f))) if f <= choque[1] else (0, 0, 0))
    visible(ve, *(ACCIONES[a] for a in SALE_VEHICULO[nombre]))


# Peaje -----------------------------------------------------------------------------------------------


def media_cuerda(n):
    return sqrt(RADIO * RADIO - n * n)


def hacer_calzada(p):
    """Césped, asfalto en tiras que siguen el borde redondo, bandas de carril, puntas pintadas y bordillos."""
    cyl(p, (0, 0, G - 0.006), RADIO + 0.02, 0.012, CESPED, 0.004, n=112)
    cortes, tope = [0.0], 1.3
    while cortes[-1] < tope:  # cada tira acorta la cuerda unas 7 centésimas; un aro remata el borde
        largo = media_cuerda(cortes[-1]) - 0.075
        cortes.append(min(tope, sqrt(RADIO * RADIO - largo * largo)))
    for a, b in zip(cortes, cortes[1:]):
        for s in ((-1, 1) if a else (0,)):
            box(p, (0, s * (a + b) / 2, S - 0.02), (2 * media_cuerda(b), b - a if a else 2 * b, 0.04), ASFALTO, 0.001)
    ring(p, (0, 0, S - 0.022), RADIO - 0.012, 0.042, "#4a5569")
    for n, color in ((UDP, AMBAR), (TCP, CELESTE)):
        box(p, (0, n, S), (2 * media_cuerda(abs(n) + 0.24) - 0.06, 0.46, 0.012), color, 0.005)
        for x in (-2.0, -1.15):  # en el sentido de la marcha
            for s in (-1, 1):
                box(p, (x, n + s * 0.072, S + 0.006 + s * 0.002), (0.24, 0.07, 0.011), CREMA, 0.004,
                    (0, 0, s * deg(-42)))
    for k in range(5):
        box(p, (-2.45 + k * 0.52, -0.03, S), (0.3, 0.055, 0.01), CREMA, 0.004)
    paso = media_cuerda(1.44) / 2
    for s in (-1, 1):
        for k in range(4):
            box(p, (paso * (k - 1.5), s * 1.35, S + 0.004), (paso - 0.02, 0.1, 0.075), NIEBLA if k % 2 else PORCELANA,
                0.018)


def hacer_isla(p, n, color):
    """Isleta con proa redonda, pivote de latón y banda de su color."""
    box(p, (1.02, n, S + 0.04), (1.62, 0.5, 0.1), PORCELANA, 0.035)
    cyl(p, (0.24, n, S + 0.036), 0.246, 0.1, PORCELANA, 0.03, n=40)
    box(p, (1.02, n, S + 0.03), (1.634, 0.514, 0.04), color, 0.012)
    cyl(p, (0.14, n, S + 0.2), 0.05, 0.26, brass(), 0.02, n=24)
    ball(p, (0.14, n, S + 0.34), 0.062, color, n=20)


def hacer_cabina(p, n, color, oscuro):
    """Cabina abierta por los cuatro lados, con mostrador, tejadillo y la columna que sostiene la marquesina."""
    g = group("Cabina", p, (CABINA, n, S + 0.09))
    box(g, (0, 0, 0.27), (0.64, 0.46, 0.54), color, 0.045)
    box(g, (0, 0, 0.05), (0.67, 0.485, 0.08), oscuro, 0.02)
    for x, y, ancho, fondo in ((0, -0.235, 0.46, 0.02), (-0.325, 0, 0.02, 0.3)):
        box(g, (x, y, 0.29), (ancho, fondo, 0.26), PORCELANA, 0.008)
    box(g, (0, -0.02, 0.56), (0.72, 0.56, 0.05), PORCELANA, 0.02)
    for x in (-0.29, 0.29):
        for y in (-0.2, 0.2):
            box(g, (x, y, 0.88), (0.055, 0.055, 0.62), PORCELANA, 0.014)
    box(g, (0, 0, 1.22), (0.78, 0.6, 0.09), color, 0.03)
    box(g, (0, 0, 1.275), (0.62, 0.44, 0.05), oscuro, 0.016)
    alto = TECHO - (S + 0.09 + 1.29)
    cyl(g, (0, 0, 1.29 + alto / 2), 0.13, alto + 0.03, PORCELANA, 0.012, n=36)
    for z in (1.33, 1.27 + alto):
        cyl(g, (0, 0, z), 0.17, 0.05, brass(), 0.014, n=36)


def hacer_cobrador(p, n, torso, gorra, asoma, brazo, cara):
    """Cobrador de medio cuerpo que se asoma por el lado de su carril."""
    g = group("Cobrador", p, (CABINA, n, S + 0.09))
    m = group("Medio cuerpo", g, (0, 0, 0.46), Z, 0.74)
    cyl(m, (0, 0, 0.27), 0.2, 0.44, torso, 0.07, top=0.165)
    box(m, (0, -0.185, 0.3), (0.06, 0.025, 0.24), CREMA, 0.008, (deg(5), 0, 0))
    cyl(m, (0, 0, 0.51), 0.075, 0.1, PIEL, 0.02)
    c = group("Cabeza", m, (0, 0, 0.55))
    ball(c, (0, 0, 0.13), (0.18, 0.175, 0.19), PIEL)
    ball(c, (0, 0.05, 0.16), (0.186, 0.15, 0.17), CASTANO)
    cyl(c, (0, 0.0, 0.28), 0.185, 0.14, gorra, 0.03, n=36, top=0.165)
    box(c, (0, -0.17, 0.27), (0.24, 0.16, 0.028), CARA, 0.012)
    for s in (-1, 1):
        ball(c, (s * 0.066, -0.166, 0.13), (0.02, 0.013, 0.028), ink, n=14)
    cyl(m, (-0.215, -0.05, 0.27), 0.058, 0.32, torso, 0.025, (deg(-14), deg(8), 0))
    b = group("Brazo", m, (0.2, -0.04, 0.43))
    ball(b, Z, 0.075, torso, n=18)
    cyl(b, (0, 0, -0.23), 0.055, 0.46, torso, 0.02, top=0.068)
    cyl(b, (0, 0, -0.43), 0.068, 0.045, CREMA, 0.012, n=24)
    ball(b, (0, 0, -0.5), 0.09, CREMA, n=18)
    graba(m, "location", lambda f: (0, -0.17 * asoma(f), 0.46 + 0.03 * asoma(f)))
    graba(m, GIRO, lambda f: (deg(9 * asoma(f)), 0, 0))
    graba(b, GIRO, lambda f: (deg(-brazo(f)), deg(24 * asoma(f)), 0))
    graba(c, GIRO, lambda f: (0, 0, deg(cara(f))))


def hacer_barrera(p, n, color, oscuro, giro):
    """Poste con motor, contrapeso y brazo a rayas que cierra el carril; al otro lado, su horquilla."""
    box(p, (BARRERA + 0.14, n, S + 0.36), (0.17, 0.2, 0.62), oscuro, 0.03)
    box(p, (BARRERA + 0.14, n, S + 0.68), (0.2, 0.23, 0.05), PORCELANA, 0.018)
    b = group("Brazo de barrera", p, (BARRERA, n, S + 0.55))
    cyl(b, (0.025, 0, 0), 0.085, 0.07, brass(), 0.014, (0, pi / 2, 0), n=28)
    box(b, (-0.01, -0.53, 0), (0.07, 1.14, 0.1), PORCELANA, 0.02)
    for k in range(4):
        box(b, (-0.01, -0.2 - 0.25 * k, 0), (0.077, 0.13, 0.107), color, 0.02)
    box(b, (-0.01, 0.14, 0), (0.12, 0.17, 0.16), oscuro, 0.03)
    cyl(b, (-0.055, -0.575, 0), 0.105, 0.03, oscuro, 0.008, (0, pi / 2, 0), n=32)
    box(b, (-0.076, -0.575, 0), (0.016, 0.13, 0.035), CREMA, 0.004)
    graba(b, GIRO, giro)
    fin = n - 1.12
    box(p, (BARRERA, fin, S + 0.24), (0.07, 0.07, 0.42), oscuro, 0.014)
    box(p, (BARRERA, fin, S + 0.465), (0.13, 0.09, 0.05), brass(), 0.012)


def hacer_marquesina(p):
    """Losa mostaza de canto redondo, friso crema, nervios en el tejado y bombillas."""
    largo, centro = 2.98, 0.35
    g = group("Marquesina", p, (0.88, centro, TECHO))
    box(g, (0, 0, LOSA / 2), (1.24, largo, LOSA), MOSTAZA, 0.09)
    box(g, (0, 0, 0.085), (1.256, largo + 0.016, 0.055), CREMA, 0.02)
    box(g, (0, 0, LOSA + 0.012), (1.02, largo - 0.24, 0.05), MOSTAZA_2, 0.018)
    for k in range(7):
        box(g, (0, -1.26 + k * 0.42, LOSA + 0.045), (0.94, 0.07, 0.04), MOSTAZA, 0.014)
    for k in range(7):  # por el lado de los que llegan
        ball(g, (-0.625, -1.26 + k * 0.42, 0.165), 0.036, lit(CREMA, 1.1), n=14)


def hacer_carteles(p, giro):
    """Los dos carteles del tejado: tres puntas sueltas en el ámbar, dos eslabones en el celeste."""
    for nombre, color in (("udp", AMBAR), ("tcp", CELESTE)):
        x, y = CARTELES[nombre]
        g = group("Mástil", p, (x, y, TECHO + LOSA), (0, 0, giro))
        for s in (-1, 1):
            cyl(g, (s * 0.26, 0.07, 0.2), 0.028, 0.4, brass(), 0.008, n=16)
            cyl(g, (s * 0.26, 0.07, 0.045), 0.055, 0.05, brass(), 0.012, n=20)
        c = group("Cartel " + nombre, p, (x, y, ALTO_CARTEL), (0, 0, giro))
        box(c, Z, (1.12, 0.08, 0.66), PORCELANA, 0.05)
        box(c, (0, -0.036, 0), (1.02, 0.03, 0.56), color, 0.03)
        if nombre == "udp":
            for k in range(3):
                for s in (-1, 1):
                    box(c, (-0.27 + k * 0.29, -0.06 - s * 0.002, s * 0.08), (0.25, 0.034, 0.08), CREMA, 0.012,
                        (0, s * deg(45), 0))
        else:
            for s in (-1, 1):  # cada eslabón, de un solo contorno
                vuelta = [(k * pi / 12, 0.115 if k <= 6 or k > 18 else -0.115) for k in range(1, 25)]
                line(c, [(s * 0.155 + dx + 0.125 * cos(a), -0.068 - s * 0.012, 0.125 * sin(a)) for a, dx in vuelta],
                     0.034, CREMA, closed=True)
        graba(c, "location", lambda f, a=CARTEL_Z[nombre], x=x, y=y: (x, y, ALTO_CARTEL + a(f)))
        graba(c, GIRO, lambda f, v=CARTEL_G[nombre]: (0, deg(v(f)), giro))


def hacer_cono(p):
    g = group("Cono", p)
    box(g, (0, 0, 0.03), (0.52, 0.52, 0.06), CARA, 0.02)
    cyl(g, (0, 0, 0.39), 0.21, 0.68, coral, 0.012, n=48, top=0.045)
    for z, r in ((0.27, 0.176), (0.48, 0.126)):
        cyl(g, (0, 0, z), r, 0.1, CREMA, 0.004, n=48, top=r - 0.024)
    sitio, forma = dict(CONO_Z), dict(CONO_K)
    primera, toca = CONO_Z[0][0], golpe(102, 109)

    def tamano(f):
        if not primera <= f <= ACCIONES["choca"][1]:
            return (HIDE,) * 3
        k = min(1.0, (f - primera + 1) / (toca - primera - 1))
        return tuple(k * v for v in forma.get(f, (1, 1, 1)))
    graba(g, "location", lambda f: (*CONO, sitio.get(f, (*CONO, S))[2] + CONO_BOTE(f)))
    graba(g, "scale", tamano)
    graba(g, GIRO, lambda f: (0, deg(CONO_VUELCO(f)), 0))


def hacer_no(p, giro):
    """Disco coral con un aspa sobre el carril ámbar, detrás del cono: lo cortado es ese carril."""
    g = group("No", p, NO, (0, 0, giro))
    cyl(g, Z, 0.4, 0.1, lit(coral, 0.7), 0.03, FRONT, n=56)
    ring(g, (0, -0.045, 0), 0.355, 0.018, CREMA, rot=FRONT)
    for s in (-1, 1):
        box(g, (0, -0.062 - s * 0.002, 0), (0.44, 0.05, 0.1), CREMA, 0.018, (0, s * pi / 4, 0))
    graba(g, "scale", lambda f: (NO_K(f),) * 3 if f <= ACCIONES["choca"][1] else (HIDE,) * 3)


def hacer_flecha(par, color, canto, arriba):
    """Flecha gorda de pie, con el origen en el suelo. La que mira hacia abajo se apoya en la punta."""
    alto = 1.16 if arriba else 0.98
    g = group("Flecha", par, (0, 0, alto if arriba else 0), (0, 0 if arriba else pi, 0))
    cuerpo = alto - 0.13
    box(g, (0, 0, -0.13 - cuerpo / 2), (0.19, 0.15, cuerpo), color, 0.035)
    for s in (-1, 1):
        box(g, (s * 0.15, 0, -0.245), (0.5, 0.17 + s * 0.005, 0.18), color, 0.04, (0, s * pi / 4, 0))
    box(g, (0, 0, -cuerpo + 0.02), (0.21, 0.17, 0.07), canto, 0.02)


def anima_flechas(p, giro):
    f_u, f_t = group("Flecha ámbar", p, Z, (0, 0, giro)), group("Flecha menta", p, (*FLECHA_T, S), (0, 0, giro))
    hacer_flecha(f_u, lit(AMBAR, 0.35), AMBAR_2, False)
    hacer_flecha(f_t, lit(mint, 0.5), "#239a86", True)
    sitio, forma = dict(FU_Z), dict(FU_K)
    dentro = range(ACCIONES["mira"][0], ACCIONES["mira"][1] + 1)
    graba(f_u, "location", lambda f: sitio.get(f, FU_Z[0][1] if f < 181 else FU_Z[-1][1]))
    graba(f_u, "scale", lambda f: tuple(FU_VE(f) * v for v in forma.get(f, (1, 1, 1))) if f in dentro else (HIDE,) * 3)
    graba(f_t, "scale", lambda f: (min(1.0, 3 * FT_K(f)),) * 2 + (FT_K(f),) if f in dentro else (HIDE,) * 3)


# Personas y jardín -----------------------------------------------------------------------------------


def hacer_informatica(p):
    """La persona de Informática: chaleco ocre, moño y una lupa enorme en la mano derecha."""
    ve = group("Informática", p)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, 0.8)
    for s in (-1, 1):
        q = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(q, (0, 0, -0.22), 0.085, 0.46, "#3f5672", 0.04, top=0.095)
        box(q, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(q, GIRO, lambda f, s=s: (deg(s * zancada(f)[0]), 0, 0))
    cyl(c, (0, 0, 0.68), 0.215, 0.46, OCRE, 0.08, top=0.175)
    ring(c, (0, 0, 0.9), 0.1, 0.028, CAMISA)
    box(c, (0, -0.2, 0.7), (0.05, 0.035, 0.36), CAMISA, 0.01, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.105, -0.195, 0.6), (0.1, 0.03, 0.09), OCRE_2, 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.472), 0.22, 0.05, CASTANO, 0.012)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), CASTANO)
    ball(n, (0, 0.1, 0.41), (0.1, 0.1, 0.09), CASTANO, n=20)
    ring(n, (0, 0.09, 0.345), 0.06, 0.018, MOSTAZA)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=14)
    izq = group("Brazo libre", c, (0.235, -0.01, 0.84))
    der = group("Brazo de la lupa", c, (-0.235, -0.01, 0.84))
    for b in (izq, der):
        ball(b, Z, 0.078, CAMISA, n=18)
        cyl(b, (0, 0, -0.19), 0.06, 0.38, CAMISA, 0.02, top=0.072)
        ball(b, (0, 0, -0.41), 0.075, PIEL, n=18)
    ll = group("Lupa", der, (0, 0, -0.41))
    cyl(ll, (0, 0, 0.06), 0.045, 0.36, TRONCO, 0.018, n=20)
    cyl(ll, (0, 0, 0.26), 0.055, 0.07, brass(), 0.012, n=20)
    ring(ll, (0, 0, 0.62), 0.345, 0.045, brass(), rot=FRONT)
    graba(raiz, "location", lambda f: (*SITIO(f), S + zancada(f)[1]))
    graba(c, GIRO, lambda f: (0, 0, deg(RUMBO(f))))
    graba(n, GIRO, lambda f: (deg(MIRADA(f)[0]), 0, deg(MIRADA(f)[1])))
    graba(der, GIRO, lambda f: (deg(BRAZO_G(f)), 0, 0))
    graba(ll, GIRO, lambda f: (deg(LUPA_G(f) - BRAZO_G(f)), 0, 0))
    graba(izq, GIRO, lambda f: (deg(-6 - 0.9 * zancada(f)[0]), deg(-7), 0))
    visible(ve, ACCIONES["mira"])


def hacer_arbol(p, x, y, alto, r, *golpes):
    g = group("Árbol", p, (x, y, G))
    cyl(g, (0, 0, 0.03), r * 0.62, 0.06, TRONCO, 0.02, n=32)
    cyl(g, (0, 0, alto / 2 + 0.01), 0.05, alto, TRONCO, 0.012, n=18, top=0.038)
    copa = group("Copa", g, (0, 0, alto - 0.06))
    ball(copa, (0, 0, r * 0.85), (r, r, r * 1.05), HOJA, n=32)
    ball(copa, (r * 0.42, -r * 0.3, r * 1.45), r * 0.62, HOJA_2, n=24)
    ball(copa, (-r * 0.5, -r * 0.35, r * 0.7), r * 0.6, HOJA_2, n=24)
    tiembla(copa, *golpes)


def hacer_jardin(p):
    """Árboles que se cimbrean con cada paso, setos y una valla."""
    brisa = ((8, 14, (5, 6, 0)), (25, 32, (5, 7, 0)), (47, 54, (5, 7, 0)), (59, 65, (5, 6, 0)), (72, 78, (5, 6, 0)),
             (90, 96, (6, 7, 0)), (104, 110, (6, 7, 0)), (112, 119, (5, 6, 0)), (128, 134, (5, 7, 0)),
             (141, 146, (4, 5, 0)), (153, 160, (7, 8, 0)), (161, 166, (4, 5, 0)), (171, 177, (3, 4, 0)),
             (184, 189, (5, 6, 0)), (194, 199, (4, 5, 0)), (207, 212, (5, 6, 0)), (217, 224, (5, 6, 0)),
             (228, 235, (5, 6, 0)))
    hacer_arbol(p, -1.05, 2.2, 0.62, 0.36, *brisa)
    hacer_arbol(p, -0.35, 2.42, 0.5, 0.27, *brisa)
    hacer_arbol(p, 1.35, 2.2, 0.7, 0.34, *brisa)
    for x, y, r in ((0.55, 2.3, 0.2), (0.25, -2.05, 0.22), (1.4, -1.95, 0.22)):
        ball(p, (x, y, G + r * 0.62), (r * 1.25, r, r * 0.85), HOJA, n=24)
        ball(p, (x + r * 0.7, y - r * 0.35, G + r * 0.4), (r * 0.75, r * 0.7, r * 0.6), HOJA_2, n=20)
    v = group("Valla", p, (-0.85, -1.72, G))
    for k in range(5):
        box(v, (-0.6 + k * 0.3, 0, 0.17), (0.07, 0.05, 0.34), PORCELANA, 0.016)
    for z in (0.14, 0.26):
        box(v, (0, -0.035, z), (1.4, 0.03, 0.05), CREMA, 0.01)


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=co)
    p = group("Peaje", parent, Z, (0, 0, deg(ESC + DIAGONAL)))
    giro = deg(cfg.get("angle", ESC) - ESC - DIAGONAL)
    hacer_calzada(p)
    hacer_jardin(p)
    for n, color, oscuro in ((ISLA_U, AMBAR, AMBAR_2), (ISLA_T, CELESTE, CELESTE_3)):
        hacer_isla(p, n, color)
        hacer_cabina(p, n, color, oscuro)
    hacer_cobrador(p, ISLA_U, "#6b7f96", AMBAR_2, ASOMA_U, BRAZO_U, CARA_U)
    hacer_cobrador(p, ISLA_T, "#e8dcc0", CELESTE_3, ASOMA_T, BRAZO_T, CARA_T)
    hacer_barrera(p, ISLA_U - 0.1, AMBAR, AMBAR_2, lambda f: (deg(-BARRERA_U(f)), 0, deg(VIBRA(f))))
    hacer_barrera(p, ISLA_T - 0.1, CELESTE, CELESTE_3, lambda f: (deg(-BARRERA_T(f)), 0, 0))
    hacer_marquesina(p)
    hacer_carteles(p, giro)
    for nombre in LARGO:
        anima_vehiculo(p, nombre)
    hacer_cono(p)
    hacer_no(p, giro)
    hacer_informatica(p)
    anima_flechas(p, giro)
    return dict(ACCIONES)
