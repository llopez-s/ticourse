"""La medianera: una valla recta separa lo que es del Consorcio de lo que es del operador.

A la izquierda, sobre césped salvia, la caseta marfil con tejado ocre y, delante, la caja encaminador ocre, baja.
A la derecha, sobre gravilla, la garita azul tinta, alta y estrecha, y detrás dos torres de celosía. La valla cruza toda
la base en diagonal. Un solo cable la pasa por encima, con un piloto gordo apoyado justo en la linde. Sin letras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  silencio   1 sube la persiana y la persona de Informática se asoma                              reposo 9-10
            11 el piloto se enciende en menta y el cable da un latido                             reposo 18-19
            20 una bola de luz baja de las torres, pasa por la garita y se apaga en la valla      reposo 29-30
  tuyo      31 la persona llega y pone la mano en la caja                                         reposo 39-40
            41 la caja se levanta y gira                                                          reposo 49-50
            51 el suelo cian cubre la parcela hasta la valla y la caja se posa (golpe en 56)      reposo 59-60
  detras    61 la garita se enciende y crece de golpe                                             reposo 70-71
            72 las dos torres suben desde el suelo y encienden su farol                           reposo 81-82
            83 dos cables caen en arco de las torres a la garita (llegan en 87 y 88)              reposo 91-92
  charla    93 la caja y la garita se giran una hacia otra y asienten                             reposo 101-102
           103 una ficha marfil salta de la caja a la garita (llega en 109)                       reposo 112-113
           114 tres fichas vuelven en cadena y se apilan en la caja                               reposo 122-124
  revisa   125 la persona tira del cable, que se tensa; piloto coral                              reposo 133-134
           135 lo suelta; el piloto pasa a menta con un bote                                      reposo 143-144
           145 levanta la hoja de fichas de su caja y la mira                                     reposo 152-154

La escena está girada `ESC` grados, igual que la cámara: en ella, x es la derecha de la imagen, e y, el fondo.
"""

from math import acos, asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA
from props import D, Z, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, link, lit, material, mint
from props import rims, ring

CAMERA = (7.8, 1.5, -14, 21)
ACCIONES = dict(silencio=[1, 30], tuyo=[31, 60], detras=[61, 92], charla=[93, 124], revisa=[125, 154])
# La persiana pasada, la bola en marcha, la persona al llegar, la caja en alto, los brazos arriba, la garita y las
# torres pasadas de largo, las fichas en lo alto de su arco, el tirón, el bote del piloto y la hoja en alto.
EXTREMOS = [6, 22, 31, 47, 57, 67, 78, 85, 99, 106, 117, 119, 132, 138, 150]
# La bola, apagada junto a la valla; el suelo cian; los cables de las torres; la pila de fichas; la hoja en la mano.
LATE_ANCHORS = {"silencio": 26, "tuyo": 57, "detras": 88, "charla": 121, "revisa": 152}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "ce": (-1.3524, -1.4973, 0.672),  # frontal de la caja (siempre)
    "pe": (1.9864, -0.0933, 1.522),  # ventanilla de la garita (siempre)
    "p": (0.7991, 1.965, 2.722),  # cabeza de la primera torre (1-60 y 79-154)
    "cable": (0.4143, -0.6637, 1.432),  # el piloto, sobre la valla (siempre)
    "silencio": (0.896, -0.2776, 1.4054),  # la bola, apagada junto a la valla (26-30)
    "tuyo": (-0.4912, -1.8872, 0.402),  # el suelo cian, delante de la caja (57-60)
    "detras": (1.9239, 0.9993, 2.162),  # el cable de la segunda torre (88-92)
    "charla": (-1.016, -1.346, 1.122),  # la pila de fichas, en la caja (121-124)
    "revisa": (-0.4271, -1.2808, 0.9861),  # la hoja, en las manos (152-154)
    "foco": (0.0, 0.0, 1.4),  # sobre la valla, entre los dos dueños
}

S = 0.372  # suelo: césped y gravilla, sobre la tapa de la peana y su aro
FIN = ACCIONES["revisa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]
GIRO = "rotation_euler"

SALVIA, SALVIA_2, SALVIA_3 = "#a9bfa0", "#8aa681", "#5f8a63"
PERLA, PERLA_2 = "#d3d6da", "#b4bac1"
OCRE, OCRE_2, OCRE_3 = "#c98f3a", "#dfae5e", "#97662a"
TINTA, TINTA_2, TINTA_3 = "#2f4f8f", "#4f74b8", "#203765"
NOGAL, NOGAL_2 = "#93583a", "#6b3e28"
MARFIL, CREMA, MADERA, BARRO = "#f1e7d0", "#fbf3e0", "#c99b66", "#b9603f"
CIAN, GRAFITO, GRIS = "#27bfd2", "#323b49", "#7b8494"
CALIDA = "#ffdf9a"

# La linde: pasa por PIE con giro LINDE; su eje x va hacia delante y a la derecha, y su cara -y mira a lo propio.
LINDE = -50.0
PROPIO = (cos(deg(LINDE - 90)), sin(deg(LINDE - 90)))
AL_LADO = 0.23
PIE = (-PROPIO[0] * AL_LADO, -PROPIO[1] * AL_LADO)
LISTONES, PASO, ALTO = 9, 0.625, 0.8
SILLA = (PASO, -0.02, 0.96)  # el piloto, sobre el sexto listón

CASETA = (-2.0, -0.1)
CAJA, CAJA_L, CAJA_F, CAJA_H = (-0.85, -1.45), 0.9, 0.6, 0.55
GARITA, GARITA_L, PLINTO = (1.95, 0.75), 0.66, 0.1
TORRES, TORRE_H = ((0.3, 2.2), (1.3, 2.2)), 2.6
TOMA = (1.505, 0.4, S + 0.17)  # donde el cable entra en el zócalo de la garita


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if t in (0, 1):
        return b if t else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suave(t):
    return (1 - cos(pi * t)) / 2


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def bote(*golpes):
    """Escala en alto: 1, y en cada golpe (pose, fuerza) se aplasta, se estira y vuelve."""
    def valor(f):
        k = 1.0
        for g, fuerza in golpes:
            k += {g + 1: -fuerza, g + 2: 0.6 * fuerza}.get(f, 0.0)
        return k
    return valor


def temblor(*golpes):
    """Vaivén que se apaga: suma de golpes (pose, duración, amplitud)."""
    def valor(f):
        total = 0.0
        for a, dura, amplitud in golpes:
            if a < f < a + dura:
                t = (f - a) / dura
                total += amplitud * sin(3 * pi * t) * (1 - t)
        return total
    return valor


def coloca(p, pose):
    """Un punto de una pieza en la escena. `pose`: (sitio, cabeceo, giro, (ancho, ancho, alto))."""
    sitio, cabeceo, giro, talla = pose
    x, y, z = (a * b for a, b in zip(p, talla))
    y, z = gira((y, z), cabeceo)
    return suma((*gira((x, y), giro), z), sitio)


def anchos(k, talla=1.0):
    """Escala de una pieza que se aplasta o se estira conservando el volumen a ojo."""
    return talla * (1.5 - 0.5 * k), talla * (1.5 - 0.5 * k), talla * k


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    n = hypot(*d)
    return (asin(max(-1, min(1, d[1] / n))), atan2(-d[0], -d[2]), 0) if n > 1e-6 else Z


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def en_linde(x, y, z=0.0):
    """De medidas de la valla (a lo largo, a lo ancho, alto) a la escena."""
    dx, dy = gira((x, y), LINDE)
    return PIE[0] + dx, PIE[1] + dy, S + z


# La caja: se levanta y gira (tuyo), se vuelve hacia la garita y asiente (charla).
_CAE, _FORMA = valores_cae(52, 59, (0, 0, 0.35), (0, 0, 0.0))
CAJA_Z = {**dict(valores_gesto(41, 48, 0.0, 0.35, 0.0, 0.16)), 49: 0.35, 50: 0.35, 51: 0.35}
CAJA_Z.update({f: p[2] for f, p in _CAE})
CAJA_CAE = {f: k[2] for f, k in _FORMA}
CAJA_G = pista((40, 0.0), *valores_gesto(42, 48, 0.0, 42.0, 0.1, 0.12), (52, 42.0), (56, 0.0), (92, 0.0),
               *valores_gesto(93, 98, 0.0, 40.0, 0.2, 0.12), (124, 40.0), (125, 0.0))
CAJA_K = bote((12, 0.1), (36, 0.1), (65, 0.07), (103, 0.16), (119, 0.1), (138, 0.08), (148, 0.1))
ASIENTE = pista((97, 0.0), (99, 15.0), (100, -4.0), (101, 0.0))


def caja(f):
    p = ASIENTE(f)
    k = CAJA_CAE.get(f, 1.0) * CAJA_K(f)
    return (*CAJA, S + CAJA_Z.get(f, 0.0) + CAJA_F / 2 * sin(deg(abs(p)))), p, CAJA_G(f), anchos(k)


# La garita: crece (detras), se vuelve hacia la caja y asiente (charla).
GARITA_T = {61: 0.6, **dict(valores_gesto(62, 69, 0.6, 1.0, 0.12, 0.13))}
GARITA_G = pista((92, 0.0), *valores_gesto(93, 98, 0.0, -42.0, 0.2, 0.12), (124, -42.0), (125, 0.0))
GARITA_K = bote((22, 0.08), (56, 0.05), (78, 0.05), (87, 0.09), (109, 0.09), (113, 0.07), (139, 0.05))
ASIENTE_2 = pista((97, 0.0), (99, 8.0), (100, -2.0), (101, 0.0))


def garita(f):
    p = ASIENTE_2(f)
    alza = (GARITA_L / 2 + 0.03) * sin(deg(abs(p)))
    return (*GARITA, S + PLINTO + alza), p, GARITA_G(f), anchos(GARITA_K(f), GARITA_T.get(f, 1.0))


# La valla se cimbrea entera: + hacia lo propio. El piloto va con ella y, además, salta.
VALLA = pista((12, 0.0), (13, 4.0), (15, -3.0), (17, 0.0), (26, 0.0), (27, 9.0), (28, -3.0), (29, 0.0), (55, 0.0),
              (57, -7.0), (58, 3.0), (59, 0.0), (106, 0.0), (107, -4.0), (109, 2.0), (111, 0.0), (128, 0.0),
              (132, 11.0), (133, 10.0), (135, 10.0), (137, -8.0), (139, 4.0), (141, 0.0))
SALTO = pista((11, 0.0), (13, 0.2), (15, 0.0), (16, 0.05), (17, 0.0), (117, 0.0), (119, 0.26), (121, 0.0), (135, 0.0),
              (138, 0.34), (141, 0.0), (142, 0.05), (143, 0.0))


def piloto(f):
    x, y, z = coloca(SILLA, ((*PIE, S), VALLA(f), LINDE, (1, 1, 1)))
    return x, y, z + SALTO(f)


# El cable propio cuelga y roza la hierba; en `revisa`, la mano hace de vértice y queda recto.
TIRA = pista((128, 0.0), (132, 1.05), (133, 1.0), (135, 1.0), (137, -0.3), (139, 0.14), (141, 0.0))
VERTICE, AGARRE = (-0.02, -0.62, S + 0.66), 0.66
BRINCO = pista((12, 0.0), (14, 0.16), (16, -0.03), (17, 0.0), (55, 0.0), (57, 0.12), (59, 0.0), (118, 0.0), (120, 0.14),
               (122, 0.0))
HACIA_CAJA, HACIA_GARITA = (-0.66, -0.75), (0.79, 0.61)


def en_propio(t, f):
    """El cable, de la caja (0) al piloto (1)."""
    p0, p3 = coloca((CAJA_L / 2 + 0.07, 0, 0.24), caja(f)), piloto(f)
    fuera = gira((1, 0), CAJA_G(f))
    p3 = suma(p3, (*HACIA_CAJA, 0), 0.2)
    c1 = suma(p0, (0.33 * fuera[0], 0.33 * fuera[1], -0.34 - CAJA_Z.get(f, 0.0) * 0.4))
    x, y, z = cubica(p0, c1, suma(p3, (0.28 * HACIA_CAJA[0], 0.16 * HACIA_CAJA[1], -0.76)), p3, t)
    z += BRINCO(f) * 4 * t * (1 - t)
    k = TIRA(f)
    if k:
        recto = mezcla(p0, VERTICE, t / AGARRE) if t < AGARRE else mezcla(VERTICE, p3, (t - AGARRE) / (1 - AGARRE))
        x, y, z = mezcla((x, y, z), recto, k)
    return x, y, max(z, S + 0.07)


def en_ajeno(t, f):
    """El cable, del piloto (0) al zócalo de la garita (1)."""
    p0 = suma(piloto(f), (*HACIA_GARITA, 0), 0.2)
    x, y, z = cubica(p0, suma(p0, (0.4 * HACIA_GARITA[0], 0.4 * HACIA_GARITA[1], 0.02)),
                     suma(TOMA, (-0.36 * HACIA_GARITA[0], -0.36 * HACIA_GARITA[1], 0.06)), TOMA, t)
    return x, y, z + BRINCO(f) * 2.4 * t * (1 - t)


def latido(d, f):
    """Lo que engorda el cable a la distancia `d` (0 a 1) del piloto: un bulto que sale de él a los dos lados."""
    return max(0.0, *(1 - abs(d - (f - a) / 4) / 0.3 if a < f < a + 6 else 0.0 for a in (12, 118, 137))) * 0.75


# Las torres suben del suelo y sus cables caen en arco hasta la garita.
SUBE = [dict(valores_gesto(a, a + 7, 0.0, 1.0, 0.0, 0.05)) for a in (72, 73)]
CAEN = [pista((83, 0.0), (87 + i, 1.0)) for i in (0, 1)]
COMBA = [pista((83, 0.5), (87 + i, 0.72), (89 + i, 0.32), (91, 0.42)) for i in (0, 1)]


def torre(i, f):
    return 0.0 if 61 <= f <= 72 + i else SUBE[i].get(f, 1.0)


def en_bajada(i, t, f):
    """El cable de la torre `i`, de su cabeza (0) a la cima de la garita (1)."""
    a = (TORRES[i][0], TORRES[i][1] - 0.08, S + TORRE_H - 0.14)
    b = coloca((0, 0, 1.86), garita(f))
    cayendo = 61 <= f <= 92
    p = CAEN[i](f) if cayendo else 1.0
    punta = suma(mezcla(a, b, p), (0, 0, -0.75 * sin(pi * p)))
    x, y, z = mezcla(a, punta, t)
    return x, y, z - (COMBA[i](f) if cayendo else 0.42) * 4 * t * (1 - t) * p


# La bola: baja por el cable de la primera torre, se mete en la garita, sale por el otro cable y muere en la valla.
PARADA = 0.25


def bola(f):
    f = max(20, min(26, f))
    if f <= 23:
        x, y, z = en_bajada(0, (f - 20) / 3, 20)
        return x, y - 0.06, z + 0.14
    x, y, z = en_ajeno(1 - (f - 23) / 3 * (1 - PARADA), 20)
    return x, y, z + 0.18


# Las fichas. Medidas en la caja: centro de su base.
ENCIMA, FICHA_H, PILA = (0.08, -0.06, CAJA_H + 0.003), 0.08, 0.077
VUELTA = (114, 115, 116)
VENTANA = (0, -0.5, 1.12)


def ficha_ida(f):
    """(sitio, vuelco, giro, talla): de la caja a la ventanilla."""
    if f <= 104:
        return coloca(ENCIMA, caja(f)), 0.0, CAJA_G(f), 1.0
    f = min(f, 109)
    t = (f - 104) / 5
    sitio = dict(valores_lanza(104, 109, coloca(ENCIMA, caja(102)), coloca(VENTANA, garita(103)), 1.05))[f]
    return sitio, 82 * min(1, 2 * t), 40 * (1 - t), 1 + 0.45 * sin(pi * t) - 0.45 * t ** 3


def ficha_vuelta(i, f):
    """De la ventanilla a su sitio en la pila."""
    a, giro = VUELTA[i], 40.0 + 7 * (i - 1)
    hasta = suma(ENCIMA, (0.012 * (i - 1), 0.01 * (i % 2), i * PILA))
    if f >= a + 5:
        return coloca(hasta, caja(f)), 0.0, giro, 0.85
    f = max(a, f)
    t = (f - a) / 5
    sitio = dict(valores_lanza(a, a + 5, coloca(VENTANA, garita(103)), coloca(hasta, caja(118)), 0.9 + 0.14 * i))[f]
    return sitio, 80 * min(1, 2 * (1 - t)), giro * t, 0.5 + 0.35 * min(1, 2 * t) + 0.3 * sin(pi * t)


# La hoja de fichas: tumbada en la caja, y después en las manos de la persona.
HOJA_L, HOJA_F = 0.6, 0.46
LEE = ((-0.1, -1.32, S + 0.6), 62.0, -10.0)
HOJA_Z = pista((147, 0.0), (150, 0.36), (152, 0.0))


def hoja(f):
    a = coloca((0.13, -0.05, CAJA_H + 0.008), caja(f)), 0.0, CAJA_G(f)
    if f <= 147:
        return a
    t = suave(min(1.0, (f - 147) / 5))
    sitio = mezcla(a[0], LEE[0], t)
    return (*sitio[:2], sitio[2] + HOJA_Z(f)), LEE[1] * min(1, 1.6 * t), LEE[2] * t


def en_hoja(p, f):
    return coloca(p, (*hoja(f), (1, 1, 1)))


# La persona de Informática -----------------------------------------------------------------------------

ESCALA = 0.8
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}
DENTRO, FUERA = (CASETA[0], 0.02), (CASETA[0], -0.15)
LLEGA, JUNTO = (-2.2, -1.68), (-1.66, -1.34)
TIRANDO, TIRA_2, ATRAS, LEYENDO = (-0.05, -0.55), (-0.12, -0.46), (-0.32, -0.42), (-0.2, -0.95)

CUERPO = pista((1, DENTRO), (4, DENTRO), (8, FUERA), (30, FUERA), (31, LLEGA), (36, JUNTO), (124, JUNTO),
               (125, TIRANDO), (128, TIRANDO), (132, TIRA_2), (135, TIRA_2), (139, ATRAS), (145, ATRAS), (148, LEYENDO))
RUMBO = pista((30, 0), (31, 60), (36, 60), (41, 60), (44, 45), (61, 45), (66, 70), (72, 70), (76, 92), (83, 92),
              (88, 62), (92, 62), (93, 45), (124, 45), (125, 34), (135, 34), (139, 20), (145, 20), (148, -14))
CABECEO = pista((4, 0.0), (7, 22.0), (8, 19.0), (19, 19.0), (23, 11.0), (26, 11.0), (28, 19.0), (30, 19.0), (31, 0.0),
                (35, 0.0), (37, 8.0), (41, 8.0), (44, -7.0), (47, 0.0), (125, 0.0), (127, 20.0), (128, 20.0),
                (132, -17.0), (133, -14.0), (135, -14.0), (137, 12.0), (140, 0.0))
SUBE_P = pista((43, 0.0), (45, 0.1), (47, 0.0), (55, 0.0), (57, 0.12), (59, 0.0), (64, 0.0), (66, 0.09), (68, 0.0),
               (86, 0.0), (88, 0.08), (90, 0.0), (117, 0.0), (119, 0.13), (121, 0.0), (135, 0.0),
               (137, 0.08), (139, 0.0))
# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda, que de frente es la derecha de la imagen).
CABEZA = pista((4, (0, 0, 0)), (8, (-8, 0, -22)), (11, (-8, 0, -22)), (14, (-6, 0, 48)), (19, (-6, 0, 48)),
               (22, (-20, 0, 52)), (26, (-4, 0, 50)), (28, (6, 16, 30)), (30, (6, 16, 30)), (31, (4, 0, 0)),
               (37, (16, 0, 12)), (41, (16, 0, 12)), (46, (-6, 0, 10)), (50, (-6, 0, 10)), (54, (14, 0, 0)),
               (58, (-6, 0, -12)), (61, (-6, 0, -12)), (65, (-14, 0, 34)), (71, (-14, 0, 34)), (77, (-26, 0, 30)),
               (82, (-26, 0, 30)), (85, (-20, 0, 30)), (89, (-4, 14, -10)), (92, (-4, 14, -10)), (93, (0, 0, 10)),
               (97, (6, 0, 20)), (103, (6, 0, 20)), (106, (-20, 0, 30)), (109, (-8, 0, 44)), (114, (-8, 0, 44)),
               (117, (-18, 0, 26)), (121, (10, 0, 10)), (124, (10, 0, 10)), (125, (14, 0, 0)), (128, (20, 0, 0)),
               (132, (-12, 0, -20)), (135, (-12, 0, -20)), (137, (12, 0, 20)), (140, (-8, 0, 38)), (144, (-8, 0, 38)),
               (147, (14, 0, -10)), (150, (-14, 0, 6)), (152, (12, 0, 4)))
ANDA = ((31, 36), (128, 132), (135, 139), (145, 148))


def marcha(f):
    """(apertura de piernas en grados, alto del paso). Empieza y acaba con los pies juntos."""
    for a, b in ANDA:
        if a < f < b:
            t, junta = pi * (f - a) / 2.5, min(1, (f - a) / 2, (b - f) / 2)
            return 24 * sin(t) * junta, 0.035 * abs(cos(t)) * junta
    return 0.0, 0.0


def suelo(f):
    p = CABECEO(f) if f > 30 else 0  # al inclinarse gira sobre la puntera o el talón; en la caseta no se ven
    return S + SUBE_P(f) + marcha(f)[1] + (0.133 if p > 0 else 0.068) * sin(deg(abs(p)))


def al_cuerpo(p, f):
    x, y = CUERPO(f)
    dx, dy = gira((p[0] - x, p[1] - y), -RUMBO(f))
    dy, dz = gira((dy, p[2] - suelo(f)), -CABECEO(f))
    return dx / ESCALA, dy / ESCALA, dz / ESCALA


def a_la_escena(p, f):
    return coloca(p, ((*CUERPO(f), suelo(f)), CABECEO(f), RUMBO(f), (ESCALA,) * 3))


# Lo que tocan las manos, en la escena.
def _alfeizar(f):
    return CASETA[0] - 0.24, CASETA[1] - 0.47, S + 0.56


def _palma(f):
    return coloca((-0.33, 0.04, CAJA_H + 0.05), caja(f))


def _cable_a(f):
    return suma(en_propio(AGARRE, f), (0, 0, 0.03))


def _cable_b(f):
    return suma(en_propio(AGARRE - 0.12, f), (0, 0, 0.03))


def _canto(f):
    return en_hoja((-0.02, 0.21, 0.04), f)


def _borde_a(f):
    return en_hoja((-0.3, 0.02, 0.01), f)


def _borde_b(f):
    return en_hoja((0.3, 0.02, 0.01), f)


def _libre(lado, *filas):
    """Gestos al aire iguales para los dos brazos: [(pose, (hacia fuera, hacia delante, alto))]."""
    return tuple((f, "c", (lado * x, y, z)) for f, (x, y, z) in filas)


def _brazos(lado):
    baja = (0.31, -0.08, 0.45)
    abre = (45, (0.55, -0.3, 1.0)), (47, (0.5, -0.3, 0.9)), (52, (0.5, -0.3, 0.9)), (57, (0.42, -0.2, 1.27)), \
        (59, (0.44, -0.22, 1.2)), (60, (0.44, -0.22, 1.2)), (61, baja)
    encoge = (87, (0.6, -0.24, 0.82)), (92, (0.6, -0.24, 0.82)), (93, baja)
    aplaude = (119, (0.4, -0.2, 1.28)), (121, (0.44, -0.2, 1.2)), (124, (0.44, -0.2, 1.2)), (125, baja)
    suelta = (137, (0.55, -0.24, 1.15)), (141, baja), (145, baja)
    return [_libre(lado, *g) for g in (abre, encoge, aplaude, suelta)]


def _manos():
    abre, encoge, aplaude, suelta = _brazos(-1)
    una = (*_libre(-1, (1, (0.31, -0.08, 0.45)), (4, (0.31, -0.08, 0.45))), (7, "e", _alfeizar), (30, "e", _alfeizar),
           *_libre(-1, (31, (0.31, -0.08, 0.45)), (41, (0.31, -0.08, 0.45))), *abre,
           *_libre(-1, (72, (0.31, -0.08, 0.45)), (76, (0.24, -0.3, 0.98)), (83, (0.24, -0.3, 0.98))), *encoge,
           *_libre(-1, (116, (0.31, -0.08, 0.45))), *aplaude, *_libre(-1, (128, (0.2, -0.36, 0.6))),
           (131, "e", _cable_b), (135, "e", _cable_b), *suelta, (147, "e", _canto), (148, "e", _canto),
           (150, "e", _borde_a), (154, "e", _borde_a))
    abre, encoge, aplaude, suelta = _brazos(1)
    saluda = (1, (0.31, -0.08, 0.45)), (5, (0.31, -0.08, 0.45)), (8, (0.4, -0.3, 1.12)), (11, (0.4, -0.3, 1.12)), \
        (14, (0.44, -0.42, 0.86)), (19, (0.44, -0.42, 0.86)), (22, (0.36, -0.4, 1.12)), (26, (0.36, -0.4, 1.12)), \
        (28, (0.4, -0.38, 0.62)), (30, (0.4, -0.38, 0.62)), (31, (0.31, -0.08, 0.45)), (33, (0.31, -0.08, 0.45)), \
        (35, (0.3, -0.36, 1.05))
    otra = (*_libre(1, *saluda), (37, "e", _palma), (42, "e", _palma), *abre,
            *_libre(1, (63, (0.3, -0.2, 0.5)), (67, (0.64, -0.3, 1.02)), (83, (0.64, -0.3, 1.02))), *encoge,
            *_libre(1, (103, (0.31, -0.08, 0.45)), (106, (0.5, -0.34, 1.08)), (109, (0.5, -0.34, 1.0)),
                    (114, (0.5, -0.34, 1.0))), *aplaude,
            (127, "e", _cable_a), (135, "e", _cable_a), *suelta, *_libre(1, (148, (0.31, -0.08, 0.45))),
            (150, "e", _borde_b), (154, "e", _borde_b))
    return {-1: una, 1: otra}


MANOS = _manos()


def tramo_mano(lado, f):
    filas = MANOS[lado]
    for a, b in zip(filas, filas[1:]):
        if a[0] <= f <= b[0]:
            return a, b
    return filas[-1], filas[-1]


def mano(lado, f):
    """Dónde está la mano, medido en el cuerpo."""
    def sitio(punto):
        return al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
    a, b = tramo_mano(lado, f)
    p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
    if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
        p = (p[0], p[1] + lado * 0.2 * sin(deg(marcha(f)[0]) * 1.6), p[2])
    hombro = (lado * HOMBRO[0], *HOMBRO[1:])
    d = suma(p, hombro, -1)
    falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))  # el brazo no se encoge a medio gesto
    return suma(hombro, d, falta)


def brazo(lado, f):
    """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
    d = suma(mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]), -1)
    return apunta(d), (1, 1, hypot(*d) / BRAZO)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que toca."""
    salida = []
    for lado in (-1, 1):
        for f in range(1, FIN + 1):
            a, b = tramo_mano(lado, f)
            if a[1:] == b[1:] and a[1] == "e":
                falta = hypot(*suma(a_la_escena(mano(lado, f), f), a[2](f), -1))
                estira = brazo(lado, f)[1][2]
                if falta > 0.02 or estira > 1.45:
                    salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        ce=coloca((-0.1, -CAJA_F / 2 - 0.03, 0.3), caja(1)),
        pe=(GARITA[0], GARITA[1] - 0.36, S + PLINTO + 1.05),
        p=(TORRES[0][0], TORRES[0][1] - 0.1, S + 2.35),
        cable=suma(piloto(1), (0, -0.2, 0.1)),
        silencio=bola(26),
        tuyo=(-0.02, -1.95, S + 0.03),
        detras=en_bajada(1, 0.5, 92),
        charla=coloca((0.08, -0.2, CAJA_H + 0.2), caja(124)),
        revisa=en_hoja((0, 0, 0.03), 154),
        foco=(0.0, 0.0, 1.4),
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


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` no lleva otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def sigue(ob, pose):
    """Lleva la pieza por `pose(f)`: (sitio, cabeceo, giro) y, si la trae, su escala."""
    graba(ob, "location", lambda f: pose(f)[0])
    graba(ob, GIRO, lambda f: (deg(pose(f)[1]), 0, deg(pose(f)[2])))
    if len(pose(1)) > 3:
        graba(ob, "scale", lambda f: pose(f)[3])


# Piezas ----------------------------------------------------------------------------------------------


def prisma(par, contorno, alto, color, pos=Z, rot=Z, canto=0.012, nombre="Prisma"):
    """Pieza de un solo contorno convexo (en sentido antihorario), de z = 0 a `alto`, con el canto achaflanado."""
    n = len(contorno)
    dentro = []
    for i, p in enumerate(contorno):
        a, b = contorno[i - 1], contorno[(i + 1) % n]
        n1, n2 = ((y / hypot(x, y), -x / hypot(x, y)) for x, y in (suma(p, a, -1), suma(b, p, -1)))
        k = canto / (1 + n1[0] * n2[0] + n1[1] * n2[1])
        dentro.append((p[0] - k * (n1[0] + n2[0]), p[1] - k * (n1[1] + n2[1])))
    capas = (dentro, 0), (contorno, canto), (contorno, alto - canto), (dentro, alto)
    vertices = [(x, y, z) for capa, z in capas for x, y in capa]
    caras = [tuple(reversed(range(n))), tuple(range(3 * n, 4 * n))]
    for j in (0, n, 2 * n):
        caras += [(j + i, j + (i + 1) % n, j + n + (i + 1) % n, j + n + i) for i in range(n)]
    malla = D.meshes.new(nombre)
    malla.from_pydata(vertices, [], caras)
    malla.update()
    malla.materials.append(material(color))
    return link(nombre, malla, par, pos, rot)


def parcela(lado, radio, margen, centro=(0, 0), n=72):
    """Contorno de media base: `lado` 1, lo propio; -1, lo del operador. `margen` es la distancia a la linde."""
    medio = atan2(lado * PROPIO[1], lado * PROPIO[0])
    abre = acos((margen - lado * AL_LADO) / radio)
    angulos = [medio - abre + 2 * abre * i / n for i in range(n + 1)]
    return [(radio * cos(a) - centro[0], radio * sin(a) - centro[1]) for a in angulos]


def hacer_suelo(e):
    """Césped con losas y matas a un lado; gravilla con guijarros y una bobina al otro. Devuelve la bobina."""
    prisma(e, parcela(1, 2.86, 0.004), 0.03, SALVIA, (0, 0, S - 0.03), canto=0.006, nombre="Césped")
    prisma(e, parcela(-1, 2.86, 0.004), 0.03, PERLA, (0, 0, S - 0.032), canto=0.006, nombre="Gravilla")
    for x, y, g in ((-1.95, -0.88, 8), (-1.66, -1.24, -20), (-1.52, -1.7, 25), (-1.2, -2.08, -8)):
        box(e, (x, y, S + 0.006), (0.34, 0.24, 0.02), CREMA, 0.007, (0, 0, deg(g)), "Losa")
    for x, y, k in ((-2.45, -1.2, 1.0), (-0.98, 0.72, 1.1), (0.2, -2.45, 1.0),
                    (-1.75, -2.05, 1.0), (-0.62, 0.3, 0.9), (0.98, -1.6, 1.0)):
        for a, incl, alto in ((20, 0, 0.19), (140, 22, 0.15), (260, 24, 0.14)):
            cyl(e, (x + 0.045 * cos(deg(a)), y + 0.045 * sin(deg(a)), S + alto * k * 0.46), 0.032, alto * k, SALVIA_3,
                0.002, (0, deg(incl), deg(a)), "Brizna", 10, 0.004)
    for i in range(18):  # guijarros, lejos de la garita, las torres y la bobina
        x, y, _ = en_linde(-2.1 + 4.2 * (i * 0.618 % 1), 0.42 + 2.0 * (i * 0.37 % 1))
        lejos = all(hypot(x - a, y - b) > r for a, b, r in ((*GARITA, 0.68), (2.32, -0.78, 0.42), (*TORRES[0], 0.42),
                                                          (*TORRES[1], 0.42)))
        if lejos and hypot(x, y) < 2.74:
            ball(e, (x, y, S + 0.008), (0.05 + 0.02 * (i % 3), 0.05, 0.034), PERLA_2 if i % 2 else GRIS, "Guijarro", 14)
    b = group("Bobina", e, (2.32, -0.78, S + 0.285))
    for y in (-0.15, 0.15):
        cyl(b, (0, y, 0), 0.285, 0.05, TINTA_2, 0.012, FRONT, n=40)
    cyl(b, Z, 0.2, 0.27, GRAFITO, 0.01, FRONT, n=36)
    cyl(b, (0, -0.18, 0), 0.075, 0.03, brass(), 0.008, FRONT, n=24)
    for a in range(4):
        x, z = gira((0.18, 0), 28 + 90 * a)
        cyl(b, (x, -0.177, z), 0.03, 0.016, brass(), 0.004, FRONT, n=14)
    return b


def hacer_valla(e):
    """Nueve listones gruesos de nogal con la punta marfil, dos travesaños y un bordillo de cada dueño."""
    for y, color in ((-0.165, OCRE), (0.185, TINTA)):
        box(e, en_linde(0, y, 0.025), (5.36, 0.12, 0.11), color, 0.022, (0, 0, deg(LINDE)), "Bordillo")
    v = group("Valla", e, (*PIE, S))
    w, h, k = 0.2, ALTO - 0.17, 0.012
    formas = (
        ("Listón", [(-w, 0.03), (w, 0.03), (w, h), (0, ALTO), (-w, h)], 0.1, NOGAL, 0.03, 0.016),
        ("Punta", [(-w - k, h - 0.09), (w + k, h - 0.09), (w + k, h + 0.005), (0, ALTO + 0.016), (-w - k, h + 0.005)],
         0.116, CREMA, 0.038, 0.014),
    )
    for nombre, contorno, grueso, color, y, canto in formas:
        molde = None
        for i in range(LISTONES):
            sitio = ((i - LISTONES // 2) * PASO, y, 0)
            if molde is None:
                molde = prisma(v, contorno, grueso, color, sitio, FRONT, canto, nombre).data
            else:
                link(nombre, molde, v, sitio, FRONT)
    for z in (0.24, 0.45):
        box(v, (0, 0.066, z), (5.38, 0.08, 0.12), NOGAL_2, 0.018, name="Travesaño")
    for i in range(LISTONES):
        cyl(v, ((i - LISTONES // 2) * PASO, -0.074, 0.42), 0.036, 0.022, brass(), 0.006, FRONT, "Clavo", 16)
    x, y, z = SILLA
    cyl(v, (x, y, z - 0.13), 0.07, 0.12, brass(), 0.012, name="Soporte", n=28, top=0.13)
    graba(v, GIRO, lambda f: (deg(VALLA(f)), 0, deg(LINDE)))


def hacer_piloto(e, de_frente):
    """Piloto gordo con collar de latón: apagado, menta o coral. Con halo cuando cambia."""
    g = group("Piloto", e)
    cyl(g, (0, 0, -0.01), 0.21, 0.13, brass(), 0.028, n=44)
    ring(g, (0, 0, -0.01), 0.212, 0.016, brass(rims))
    ball(g, (0, 0, 0.06), (0.17, 0.17, 0.185), GRAFITO, n=32)
    for nombre, color, tramos in (("menta", mint, ((12, 129), (137, FIN))), ("coral", coral, ((130, 136),))):
        luz = group("Piloto " + nombre, g, (0, 0, 0.06))
        ball(luz, Z, (0.18, 0.18, 0.195), lit(color, 1.7), n=32)
        visible(luz, *tramos)
    for r, color, poses in ((0.31, mint, (13, 119, 138)), (0.42, mint, (14, 120, 139)), (0.34, coral, (131,))):
        halo = group("Halo", g, (0, 0, 0.07), (0, 0, -deg(LINDE)))
        ring(halo, Z, r, 0.024, lit(color, 1.4), rot=de_frente)
        visible(halo, *((p, p) for p in poses))
    graba(g, "location", piloto)
    graba(g, GIRO, lambda f: (deg(VALLA(f)), 0, deg(LINDE)))


def hacer_cable(e, n, punto, r, color, bulto=None, se_ve=None):
    """Cable flexible de `n` eslabones; `punto(t, f)` da la curva en cada pose y `bulto(t, f)`, lo que engorda."""
    engorda = bulto or (lambda t, f: 0.0)
    for i in range(n):
        def tramo(f, i=i):
            return punto(i / n, f), punto((i + 1) / n, f)

        def talla(f, i=i, tramo=tramo):
            largo = hypot(*suma(*tramo(f), -1))
            if largo < 0.002 or (se_ve and not se_ve(f)):
                return (HIDE,) * 3
            k = 1 + engorda((i + 0.5) / n, f)
            return k, k, largo * (1.0 if bulto else 1.07)
        c = cyl(e, Z, r, 1.0, color, 0.001, name="Eslabón", n=16)
        graba(c, "location", lambda f, tramo=tramo: mezcla(*tramo(f), 0.5))
        graba(c, GIRO, lambda f, tramo=tramo: apunta(suma(*reversed(tramo(f)), -1)))
        graba(c, "scale", talla)
        if bulto and i:
            b = ball(e, Z, r, color, "Nudo", 16)
            graba(b, "location", lambda f, i=i: punto(i / n, f))
            graba(b, "scale", lambda f, i=i: (r * (1 + bulto(i / n, f)),) * 3)


def hacer_caseta(e):
    """Caseta marfil abierta por delante, con tejado ocre a dos aguas, alféizar, persiana enrollable y maceta."""
    c = group("Caseta", e, (*CASETA, S))
    box(c, (0, 0, 0.03), (1.42, 1.02, 0.08), OCRE_3, 0.02)
    lado = [(-0.45, 0.05), (0.45, 0.05), (0.45, 1.2), (0, 1.585), (-0.45, 1.2)]
    for x in (-0.65, 0.58):
        prisma(c, lado, 0.07, MARFIL, (x, 0, 0), (pi / 2, 0, pi / 2), 0.012, "Hastial")
    box(c, (0, 0.405, 0.62), (1.155, 0.07, 1.13), "#e9cf9d", 0.008)
    box(c, (0, -0.4, 0.26), (1.155, 0.08, 0.42), MARFIL, 0.01)
    for s in (-1, 1):
        box(c, (s * 0.527, -0.4, 0.825), (0.1, 0.076, 0.72), MARFIL, 0.01)
        box(c, (s * 0.4, -0.475, 0.425), (0.05, 0.1, 0.08), brass(), 0.012)
    box(c, (0, -0.4, 1.23), (1.155, 0.08, 0.1), MARFIL, 0.01)
    for x in (-0.3, 0.0, 0.3):  # tablero de la fachada
        box(c, (x, -0.443, 0.24), (0.26, 0.016, 0.26), CREMA, 0.007)
    box(c, (0, -0.47, 0.485), (1.1, 0.17, 0.045), OCRE, 0.014)
    box(c, (0.34, 0.29, 0.94), (0.34, 0.15, 0.03), MADERA, 0.008)
    for x, color in ((0.24, OCRE), (0.335, NIEBLA), (0.43, SALVIA_3)):  # carpetas del estante
        box(c, (x, 0.29, 1.05), (0.075, 0.12, 0.19), color, 0.01)
    # Tejado: dos faldones con nervios, alero y cumbrera.
    for s in (-1, 1):
        t = group("Faldón", c, (0, 0, 1.68), (s * deg(40.5), 0, 0))
        box(t, (0, -s * 0.36, -0.045), (1.56, 0.72, 0.07), OCRE, 0.02)
        for k in range(7 if s > 0 else 0):  # los de atrás no se ven
            box(t, (-0.69 + k * 0.23, -s * 0.365, -0.004), (0.05, 0.68, 0.034), OCRE_3, 0.012)
        box(t, (0, -s * 0.715, -0.05), (1.6, 0.05, 0.1), OCRE_2, 0.016)
    cyl(c, (0, 0, 1.68), 0.062, 1.6, OCRE_2, 0.016, (0, pi / 2, 0), n=28)
    # Persiana: el paño se recoge hacia el tambor; el listón de abajo lo acompaña.
    cyl(c, (0, -0.335, 1.225), 0.065, 0.94, brass(), 0.012, (0, pi / 2, 0), n=28)
    k = pista((1, 1.0), (2, 1.03), (6, 0.02), (8, 0.06), (30, 0.06), (31, 0.06))
    p = group("Persiana", c, (0, -0.346, 1.19))
    for i in range(8):
        box(p, (0, 0, -0.045 - i * 0.084), (0.94, 0.028, 0.078), OCRE_2 if i % 2 else CREMA, 0.01, name="Lama")
    graba(p, "scale", lambda f: (1, 1, k(f)))
    b = group("Tirador", c)
    box(b, Z, (0.95, 0.044, 0.05), OCRE_3, 0.014)
    ring(b, (0, -0.03, -0.005), 0.045, 0.012, brass(), rot=FRONT)
    graba(b, "location", lambda f: (0, -0.343, 1.177 - 0.655 * k(f)))
    m = group("Maceta", e, (-2.6, -0.8, S))
    cyl(m, (0, 0, 0.12), 0.1, 0.24, BARRO, 0.02, n=32, top=0.145)
    ring(m, (0, 0, 0.23), 0.145, 0.02, BARRO)
    mata = group("Mata", m, (0, 0, 0.22))
    for i in range(6):
        r = group("Rama", mata, Z, (0, deg(20 if i else 0), i * 1.257))
        ball(r, (0, 0, 0.24), (0.055, 0.075, 0.24), SALVIA_3 if i % 2 else SALVIA_2, n=16)
    vaiven = temblor((3, 6, 12), (13, 6, 9), (27, 3, 5), (56, 4, 14), (66, 5, 9), (77, 5, 9), (106, 6, 8), (119, 5, 12),
                     (137, 6, 12))
    graba(mata, GIRO, lambda f: (0, deg(vaiven(f)), 0))


def hacer_caja(e):
    """La caja encaminador: ocre, ancha y baja, con frontal de pilotos, dos antenas y la toma del cable."""
    c, y0 = group("Caja", e), -CAJA_F / 2
    for x in (-0.36, 0.36):
        for y in (-0.21, 0.21):
            cyl(c, (x, y, 0.035), 0.055, 0.07, ink, 0.012, n=20)
    box(c, (0, 0, 0.285), (CAJA_L, CAJA_F, 0.45), OCRE, 0.05)
    box(c, (0, 0, CAJA_H - 0.03), (CAJA_L - 0.06, CAJA_F - 0.06, 0.06), OCRE_2, 0.022)
    box(c, (0, y0 - 0.004, 0.29), (0.76, 0.03, 0.31), CREMA, 0.012)
    box(c, (0, y0 - 0.014, 0.355), (0.68, 0.026, 0.13), CARA, 0.01)
    for i, color in enumerate((mint, mint, co, CALIDA)):
        cyl(c, (-0.255 + i * 0.17, y0 - 0.03, 0.355), 0.042, 0.03, lit(color, 1.4), 0.009, FRONT, "Luz", 24)
    for i in range(5):
        box(c, (-0.27 + i * 0.135, y0 - 0.02, 0.21), (0.1, 0.014, 0.075), CARA, 0.005, name="Toma")
    for s in (-1, 1):
        for z in (0.13, 0.44):
            cyl(c, (s * 0.408, y0 - 0.002, z), 0.02, 0.018, brass(), 0.005, FRONT, "Tornillo", 14)
    for y in (-0.12, 0.0, 0.12):  # rejilla del costado
        box(c, (-CAJA_L / 2 - 0.002, y, 0.3), (0.016, 0.05, 0.22), OCRE_3, 0.006)
    cyl(c, (CAJA_L / 2 + 0.03, 0, 0.24), 0.105, 0.1, brass(), 0.02, (0, pi / 2, 0), "Prensa", 32)
    vaiven = temblor((12, 5, 9), (36, 4, 16), (43, 6, 20), (56, 3, 18), (98, 4, 14), (103, 6, 14), (119, 4, 16),
                     (138, 5, 12), (148, 5, 12))
    for x, incl in ((-0.36, -10), (-0.02, 8)):
        cyl(c, (x, 0.2, CAJA_H + 0.018), 0.055, 0.05, OCRE_3, 0.012, n=24)
        a = group("Antena", c, (x, 0.2, CAJA_H + 0.035))
        cyl(a, (0, 0, 0.2), 0.03, 0.4, CARA, 0.01, n=18, top=0.02)
        ball(a, (0, 0, 0.41), 0.042, brass(), n=18)
        graba(a, GIRO, lambda f, incl=incl: (0, deg(incl + vaiven(f)), 0))
    sigue(c, caja)


def hacer_garita(e):
    """La garita del operador: torre azul tinta sobre zócalo redondo, con ventanilla, tejadillo y herrajes de latón."""
    x, y = GARITA
    cyl(e, (x, y, S + PLINTO / 2), 0.54, PLINTO, TINTA_3, 0.022, name="Zócalo", n=72)
    ring(e, (x, y, S + 0.05), 0.54, 0.014, brass())
    giro = atan2(TOMA[1] - y, TOMA[0] - x)
    box(e, suma(TOMA, (0.06 * cos(giro), 0.06 * sin(giro), 0.03), -1), (0.16, 0.24, 0.28), TINTA, 0.03, (0, 0, giro))
    cyl(e, TOMA, 0.1, 0.09, brass(), 0.018, (0, pi / 2, giro), "Prensa", 32)
    g, m = group("Garita", e), GARITA_L / 2
    box(g, (0, 0, 0.76), (GARITA_L, GARITA_L, 1.5), TINTA, 0.035)
    box(g, (0, 0, 0.068), (GARITA_L + 0.06, GARITA_L + 0.06, 0.13), TINTA_3, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(g, (sx * (m - 0.012), sy * (m - 0.012), 0.8), (0.055, 0.055, 1.3), brass(), 0.012, name="Cantonera")
    for k in range(4):  # rejilla del costado que se ve al girar
        box(g, (m + 0.002, 0, 0.5 + 0.1 * k), (0.02, 0.4, 0.045), TINTA_3, 0.008)
    box(g, (0, -m - 0.006, 0.42), (0.44, 0.026, 0.44), TINTA_2, 0.01)
    box(g, (0, -m - 0.016, 0.42), (0.34, 0.022, 0.34), TINTA, 0.008)
    cyl(g, (0.13, -m - 0.034, 0.42), 0.026, 0.035, brass(), 0.008, FRONT, n=18)
    # Ventanilla: marco, hoja apagada, hoja encendida que asoma por delante, cruceta y repisa.
    box(g, (0, -m - 0.008, 1.08), (0.5, 0.04, 0.52), brass(), 0.014)
    box(g, (0, -m - 0.022, 1.08), (0.41, 0.022, 0.43), CARA, 0.006)
    luz = group("Ventana encendida", g, (0, -m - 0.028, 1.08))
    box(luz, Z, (0.402, 0.02, 0.422), lit(CALIDA, 1.3), 0.006)
    visible(luz, (22, 24), (62, FIN))
    box(g, (0, -m - 0.04, 1.08), (0.028, 0.02, 0.43), brass(), 0.006)
    box(g, (0, -m - 0.045, 1.13), (0.41, 0.02, 0.026), brass(), 0.006)
    box(g, (0, -m - 0.085, 0.8), (0.56, 0.17, 0.045), TINTA_2, 0.014)
    # Tejadillo a cuatro aguas con bola de latón.
    box(g, (0, 0, 1.53), (GARITA_L + 0.2, GARITA_L + 0.2, 0.08), TINTA_2, 0.022)
    cyl(g, (0, 0, 1.68), 0.545, 0.23, TINTA_3, 0.012, (0, 0, pi / 4), "Tejadillo", 4, 0.09)
    cyl(g, (0, 0, 1.81), 0.055, 0.06, brass(), 0.012, n=24)
    ball(g, (0, 0, 1.87), 0.062, brass(), n=24)
    sigue(g, garita)


def hacer_celosia(t):
    """Cuatro montantes, tirantes en zigzag y aros. Devuelve las curvas, para compartirlas."""
    alto, pisos = TORRE_H - 0.05, 6

    def esquina(a, z):
        r = 0.17 - 0.085 * z / TORRE_H
        sx, sy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[a % 4]
        return sx * r, sy * r, z
    curvas = []
    for a in range(4):
        curvas.append(line(t, [esquina(a, 0), esquina(a, alto)], 0.03, TINTA_2, "Montante"))
        zigzag = [esquina(a + k % 2, alto * k / pisos) for k in range(pisos + 1)]
        curvas.append(line(t, zigzag, 0.017, brass(), "Tirante"))
    for k in range(1, pisos + 1):
        curvas.append(line(t, [esquina(a, alto * k / pisos) for a in range(4)], 0.019, TINTA, "Aro", True))
    return [c.data for c in curvas]


def hacer_torres(e):
    """Dos torres delgadas de celosía. El cuerpo se estira desde el suelo y el farol sube con él."""
    moldes = None
    for i, (x, y) in enumerate(TORRES):
        box(e, (x, y, S + 0.04), (0.5, 0.5, 0.1), TINTA_3, 0.025, name="Zapata")
        t = group("Torre", e, (x, y, S + 0.05))
        if moldes is None:
            moldes = hacer_celosia(t)
        else:
            for curva in moldes:
                link("Celosía", curva, t)
        graba(t, "scale", lambda f, i=i: (1, 1, torre(i, f)) if torre(i, f) > 0.02 else (HIDE,) * 3)
        c = group("Cabeza de torre", e)
        box(c, (0, 0, 0.02), (0.3, 0.3, 0.05), TINTA_3, 0.014)
        cyl(c, (0, 0, 0.065), 0.1, 0.05, brass(), 0.012, n=28)
        ball(c, (0, 0, 0.18), (0.115, 0.115, 0.125), NIEBLA, "Farol", 24)
        cyl(c, (0, 0, 0.315), 0.1, 0.05, brass(), 0.012, n=28, top=0.03)
        cyl(c, (0, 0, 0.4), 0.014, 0.14, brass(), 0.004, n=12)
        luz = group("Farol encendido", c, (0, 0, 0.18))
        ball(luz, Z, (0.125, 0.125, 0.128), lit(CALIDA, 2.0), n=24)
        visible(luz, *([(19, 21)] if i == 0 else []), (80 + i, FIN))
        graba(c, "location", lambda f, i=i, x=x, y=y: (x, y, S + 0.05 + (TORRE_H - 0.05) * torre(i, f)))
        graba(c, "scale", lambda f, i=i: (1, 1, 1) if torre(i, f) > 0.02 else (HIDE,) * 3)


def hacer_bola(e, de_frente):
    """La bola de luz con su estela; al llegar a la valla se vuelve coral y se apaga."""
    for nombre, color, r, retraso, tramo in (
        ("viva", lit("#fff0c0", 2.2), 0.15, 0, (20, 25)),
        ("estela", lit(CALIDA, 1.4), 0.1, 1, (21, 26)),
        ("cola", lit(CALIDA, 1.2), 0.065, 2, (22, 27)),
        ("coral", lit(coral, 1.8), 0.19, 0, (26, 27)),
        ("apagada", "#c4636a", 0.15, 0, (28, 30)),
    ):
        ve = group("Bola " + nombre, e)
        ball(ve, Z, r, color, n=28)
        graba(ve, "location", lambda f, retraso=retraso: bola(f - retraso))
        visible(ve, tramo)
    for f, r in ((26, 0.3), (27, 0.42)):
        aro = group("Aro coral", e, bola(26))
        ring(aro, Z, r, 0.026, lit(coral, 1.4), rot=de_frente)
        visible(aro, (f, f))


def hacer_ficha(par, nombre):
    """Ficha marfil gruesa, tumbada, con un punto ocre y tres renglones."""
    g = group(nombre, par)
    box(g, (0, 0, FICHA_H / 2), (0.56, 0.38, FICHA_H), MARFIL, 0.02)
    cyl(g, (-0.195, 0, FICHA_H + 0.001), 0.055, 0.014, OCRE, 0.004, n=28)
    for y, w in ((0.1, 0.32), (0.0, 0.32), (-0.1, 0.2)):
        box(g, (-0.09 + w / 2, y, FICHA_H + 0.001), (w, 0.045, 0.012), TINTA_3, 0.004)
    return g


def hacer_fichas(e):
    """La ficha de ida, las tres de vuelta y la hoja que las reúne."""
    def lleva(ficha, pose, a, b):
        sigue(ficha, lambda f: (*pose(f)[:3], (pose(f)[3] if a <= f <= b else HIDE,) * 3))
    lleva(hacer_ficha(e, "Ficha de ida"), ficha_ida, 93, 109)
    for i, a in enumerate(VUELTA):
        lleva(hacer_ficha(e, "Ficha de vuelta"), lambda f, i=i: ficha_vuelta(i, f), a, 124)
    h = group("Hoja", e)
    box(h, (0, 0, 0.016), (HOJA_L, HOJA_F, 0.03), MARFIL, 0.012)
    for s in (-1, 1):
        box(h, (0, s * (HOJA_F / 2 - 0.012), 0.016), (HOJA_L + 0.012, 0.036, 0.042), brass(), 0.01)
    for y, color in ((0.125, TINTA_3), (0.0, OCRE), (-0.125, TINTA_3)):  # tres fichas
        box(h, (0.05, y, 0.034), (0.4, 0.075, 0.016), color, 0.006)
        cyl(h, (-0.215, y, 0.034), 0.036, 0.016, CIAN, 0.004, n=20)
    sigue(h, hoja)
    visible(h, ACCIONES["revisa"])


def hacer_persona(e):
    """La persona de Informática: chaleco ocre, camisa clara y moño castaño."""
    piel, pelo = "#e0a67c", "#5a3425"
    raiz = group("Informática", e)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.225), 0.085, 0.446 + 0.004 * s, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.08, CREMA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CREMA, 0.02, top=0.074)
        cyl(b, (0, 0, -0.34), 0.067, 0.045, OCRE_2, 0.01)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, GIRO, lambda f, s=s: brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: brazo(s, f)[1])
        box(c, (s * 0.115, -0.193, 0.585), (0.1, 0.03, 0.085), OCRE_3, 0.012, (0, 0, deg(28 * s)))
    cyl(c, (0, 0, 0.68), 0.22, 0.46, OCRE, 0.08, top=0.18)
    cyl(c, (0, 0, 0.465), 0.226, 0.05, CARA, 0.012)
    box(c, (0, -0.196, 0.72), (0.07, 0.036, 0.36), CREMA, 0.012, (deg(-5), 0, 0))
    ring(c, (0, 0, 0.905), 0.1, 0.028, CREMA)
    cyl(c, (0, 0, 0.94), 0.08, 0.12, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    ball(n, (0, 0.17, 0.345), (0.095, 0.095, 0.09), pelo, n=20)
    ring(n, (0, 0.145, 0.315), 0.07, 0.018, OCRE_2, rot=(deg(-40), 0, 0))
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(raiz, "location", lambda f: (*CUERPO(f), suelo(f)))
    graba(c, GIRO, lambda f: (deg(CABECEO(f)), 0, deg(RUMBO(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in CABEZA(f)))


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    e = group("Escena", parent, Z, (0, 0, deg(ESC)))
    de_frente = (deg(90 - CAMERA[3]), 0, deg(cfg.get("angle", CAMERA[2]) - ESC))
    bobina = hacer_suelo(e)
    rueda = pista((83, 0.0), (88, 215.0), (90, 200.0), (92, 200.0), (93, 0.0))
    graba(bobina, GIRO, lambda f: (0, deg(rueda(f)), 0))
    cian = prisma(e, parcela(1, 2.8, 0.235, CAJA), 0.015, lit(CIAN, 0.55), (*CAJA, S + 0.005),
                  canto=0.004, nombre="Suelo cian")
    crece = pista((51, 0.0), (57, 1.0), (60, 1.0), (61, 0.0))
    graba(cian, "scale", lambda f: (crece(f), crece(f), 1.0) if crece(f) > 0.01 else (HIDE,) * 3)
    hacer_valla(e)
    hacer_piloto(e, de_frente)
    hacer_cable(e, 14, en_propio, 0.055, GRAFITO, lambda t, f: latido(1 - t, f))
    hacer_cable(e, 9, en_ajeno, 0.055, GRAFITO, latido)
    hacer_caseta(e)
    hacer_caja(e)
    hacer_garita(e)
    hacer_torres(e)
    for i in (0, 1):
        hacer_cable(e, 7, lambda t, f, i=i: en_bajada(i, t, f), 0.034, TINTA_3, se_ve=lambda f: not 61 <= f <= 83)
    hacer_bola(e, de_frente)
    hacer_fichas(e)
    hacer_persona(e)
    return dict(ACCIONES)
