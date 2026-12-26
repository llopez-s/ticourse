"""Dos salas vistas desde arriba, con moquetas de colores distintos: qué redes se unen y cuáles se comunican.

El protagonista es el suelo. A la izquierda, la sala de moqueta turquesa con muretes teja; a la derecha, la de moqueta
violeta con muretes blancos; entre las dos, un canal. En medio, un encaminador redondo de latón y porcelana con dos
pasarelas levadizas. Puestos con pantalla, una persona, una planta y un cesto con muestras. No hay letras ni cifras.

- `une`: un paquete cian baja de un puesto, sube por la pasarela, el encaminador da media vuelta con él encima y lo
  suelta en la sala violeta, donde un puesto salta al recibirlo. Las moquetas no cambian.
- `extiende`: un rollo enorme de moqueta turquesa cruza el canal y cubre la sala violeta; los puestos saltan a su paso.
- `puerta`: en la sala derecha cae el servidor con su placa ámbar; en la izquierda se alza el arco de la puerta de
  enlace. Una flecha de latón busca otra puerta en la derecha y acaba en la de la izquierda.
- `separa`: unas tijeras gigantes cortan la moqueta sobre el canal; la mitad derecha se enrolla, reaparece la violeta y
  el encaminador vuelve al centro.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  une       1 baja la pasarela izquierda; el paquete salta del puesto y sube al encaminador        reposo 9-10
           11 el encaminador da media vuelta con el paquete en la bandeja                          reposo 17-18
           19 baja la otra pasarela, el paquete salta a un puesto (27) y el puesto bota            reposo 31-32
  extiende 33 el rollo toma impulso y cruza el canal                                               reposo 42-43
           44 rueda por la sala violeta; los dos puestos saltan por encima                         reposo 54-55
           56 llega al murete (60), se acaba el rollo y todo da un bote                            reposo 64-66
  puerta   67 cae el servidor (golpea en 72) y botan los puestos de su sala                        reposo 75-76
           77 se alza el arco con su garita y cae la veleta (84)                                   reposo 86
           87 la flecha barre la sala derecha, da la vuelta y señala el arco; sube la barrera      reposo 96-98
  separa   99 aparecen las tijeras (100), bajan y se abren                                         reposo 106-107
          108 toman impulso y cortan (112); las dos mitades se sueltan                             reposo 115-116
          117 la mitad derecha se enrolla; el encaminador vuelve y baja las pasarelas              reposo 129-130
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import cae
from maquetas.piezas import CARA, CELESTE, HIDE, NIEBLA, PANTALLA, PORCELANA, flecha, persona
from props import Z, ball, base, box, brass, co, cyl, gold, group, key, line, lit, mint, rims, ring

CAMERA = (7.6, 0.95, -32, 27)
ACCIONES = dict(une=[1, 32], extiende=[33, 66], puerta=[67, 98], separa=[99, 130])
# El paquete en el aire (dos veces), el puesto en alto, los puestos sobre el rollo, el servidor al caer, el arco
# estirado, las tijeras arriba y abiertas del todo, y los puestos sobre el rollo de vuelta.
EXTREMOS = [4, 26, 29, 49, 51, 68, 82, 102, 110, 121]
# El arco y la barrera, en pie; el servidor, en el suelo.
LATE_ANCHORS = {"arco": 86, "servidor": 75, "puerta": 86}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "sala1": (-0.95, -1.0, 0.52),  # moqueta de la izquierda, parte de delante (siempre)
    "sala2": (2.2, -1.0, 0.55),  # moqueta de la derecha, parte de delante (siempre)
    "encaminador": (0.0, 0.0, 1.0),  # centro del disco (1-32 y 127-130; en las demás está al fondo)
    "arco": (-1.12, -0.8, 2.238),  # la clave del arco (86-98)
    "servidor": (2.0734, 0.0219, 1.625),  # su placa de dirección (75-98)
    "une": (0.62, 0.0, 1.15),  # la salida del encaminador, por donde pasa el paquete (22)
    "extiende": (1.3, 0.0, 0.6),  # centro de la sala derecha (siempre)
    "puerta": (-1.12, -0.92, 1.105),  # la barrera del arco (86-98)
    "separa": (0.0, -0.3, 0.6),  # el corte, sobre el canal (108-130)
    "foco": (0.65, 0.2, 0.6),  # entre las dos salas
}

FIN = ACCIONES["separa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

TURQUESA, TURQUESA_2, TURQUESA_3 = "#2fa7a0", "#6fcac2", "#1f7f7a"
VIOLETA, VIOLETA_2 = "#7a62c9", "#a593e0"
TEJA, TEJA_2, TEJA_3 = "#b5533c", "#d07a5e", "#8f3d2b"
BLANCO, BLANCO_2 = "#f4f6f5", "#cfdde3"
CIAN = "#27bfd2"
MARFIL = "#f7efdc"
AMBAR = "#f0a73c"
MADERA, MADERA_2 = "#e2c08e", "#a87a47"
CANAL, CANAL_2 = "#1c3a52", "#2c5672"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# Salas: de `BORDE` a `LEJOS` en x, a los dos lados, y `FONDO` de media profundidad.
BORDE, LEJOS, FONDO = 0.45, 2.65, 1.3
TARIMA = 0.35
F = 0.5  # suelo de moqueta
GRUESO = 0.035  # moqueta añadida
# Encaminador.
DISCO, RADIO = 0.95, 0.6
APARTE = (0.0, 2.06, TARIMA)
CENTRO = (0.0, 0.0, TARIMA)
BISAGRA, LARGO = 0.58, 0.85
BAJA, ENTREABIERTA, ALZADA = 32.0, -42.0, -84.0
PIE = BISAGRA + LARGO * cos(deg(BAJA))
# Puestos (x, y, giro) y altura de su tablero.
IZQ = ((-2.14, 0.86, -14), (-2.14, 0.02, -14))
DER = ((1.17, 0.8, -14), (1.3, -0.72, -14))
TABLERO = 0.445
HUECO = (0.26, -0.03)  # donde cabe el paquete, a la derecha de la pantalla
CAJA = 0.42
# Rollo de moqueta: empieza en `X0` y la tira llega hasta `X1`.
X0, X1, ANCHO = -1.0, 2.61, 2.44
R_MAX, R_MIN = 0.4, 0.09
SERVIDOR = (2.18, 0.35)
ARCO, ARCO_T = (-1.12, -0.8), 1.1  # sitio y talla
GARITA = (-2.27, -0.95)
VELETA = (0.08, -0.1)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*puntos_):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= puntos_[0][0]:
            return puntos_[0][1]
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return puntos_[-1][1]
    return valor


def seguida(*puntos_):
    """Como `pista`, pero sin pararse: velocidad constante entre puntos."""
    def valor(f):
        if f <= puntos_[0][0]:
            return puntos_[0][1]
        for (f0, a), (f1, b) in zip(puntos_, puntos_[1:]):
            if f == f1:
                return b
            if f < f1:
                return mezcla(a, b, (f - f0) / (f1 - f0))
        return puntos_[-1][1]
    return valor


def en_puesto(p, sitio):
    """Un punto del puesto, en la escena (x, y)."""
    dx, dy = gira(p, sitio[2])
    return sitio[0] + dx, sitio[1] + dy


# Bandeja giratoria: el paquete entra por la izquierda, da la vuelta por delante y sale por la derecha.
VUELTA = pista((1, 0.0), (11, 0.0), (13, -16.0), (16, 190.0), (17, 180.0), (32, 180.0), (33, 0.0))
BANDEJA = 0.32
MEDIO = CAJA / 2
SALE = (*en_puesto(HUECO, IZQ[1]), F + TABLERO + MEDIO)
LLEGA = (*en_puesto(HUECO, DER[1]), F + TABLERO + MEDIO)
_N = (MEDIO * sin(deg(BAJA)), MEDIO * cos(deg(BAJA)))
IDA = seguida((1, SALE), (2, (SALE[0] - 0.06, SALE[1], SALE[2])), (4, (-1.54, 0.0, F + 0.8)),
              (5, (-PIE - 0.02, 0.0, F + MEDIO + 0.03)),
              (8, (-BISAGRA - 0.04 - _N[0], 0.0, DISCO + _N[1])), (9, (-BANDEJA, 0.0, DISCO + MEDIO)))
VUELTA_P = seguida((19, (BANDEJA, 0.0, DISCO + MEDIO)), (21, (BANDEJA - 0.08, 0.0, DISCO + MEDIO)),
                   (22, (BISAGRA + 0.06 + _N[0], 0.0, DISCO + _N[1])),
                   (24, (PIE - 0.05, 0.0, F + MEDIO + 0.05)), (26, (1.55, -0.45, F + 1.1)), (27, LLEGA))
CABECEO = seguida((1, 0.0), (2, 8.0), (4, 14.0), (5, -BAJA), (7, -BAJA), (9, 0.0), (21, 0.0), (22, BAJA), (24, BAJA),
                  (26, -14.0), (27, 0.0))


def paquete(f):
    if f <= 10:
        return IDA(f)
    if f <= 18:
        x, y = gira((-BANDEJA, 0), VUELTA(f))
        return x, y, DISCO + MEDIO
    x, y, z = VUELTA_P(f)
    return x, y, z + (BOTE_DER[1](f) if f >= 27 else 0)


# Altura de cada puesto sobre su suelo. En `extiende` y `separa` saltan por encima del rollo.
BOTE_IZQ = (
    pista((58, 0.0), (60, 0.0), (62, 0.2), (64, 0.0), (77, 0.0), (80, 0.0), (82, 0.22), (84, 0.0)),
    pista((1, 0.0), (2, -0.03), (4, 0.16), (7, 0.0), (59, 0.0), (61, 0.2), (63, 0.0), (81, 0.0), (83, 0.2), (85, 0.0)),
)
BOTE_DER = (
    pista((44, 0.0), (45, 0.0), (47, 0.86), (50, 0.9), (53, 0.0), (60, 0.0), (62, 0.4), (64, 0.0), (72, 0.0),
          (73, 0.34), (75, 0.0), (112, 0.0), (113, 0.3), (115, 0.0), (117, 0.0), (119, 0.72), (122, 0.8), (125, 0.0)),
    pista((27, 0.0), (29, 0.42), (31, 0.0), (45, 0.0), (47, 0.7), (51, 0.86), (54, 0.0), (60, 0.0), (61, 0.36),
          (63, 0.0), (72, 0.0), (73, 0.24), (74, 0.3), (76, 0.0), (112, 0.0), (114, 0.32), (116, 0.0), (117, 0.0),
          (119, 0.66), (123, 0.8), (126, 0.0)),
)


def suelo_der(f):
    """Los puestos de la derecha pisan la moqueta añadida mientras está."""
    return F + (GRUESO if 50 <= f <= 121 else 0.0)


def vuelco_der(i, f):
    """Balanceo mientras están en el aire."""
    return 9 * sin(f * 1.3 + i) * min(1, BOTE_DER[i](f) / 0.5)


# Rollo de ida: posición del eje. El radio mengua con la moqueta que va soltando.
IDA_X = pista((33, -0.72), (36, -0.9), (42, 0.17), (44, 0.17), (46, 0.09), (53, 2.12), (54, 2.12), (56, 2.12),
              (57, 2.06), (60, X1 - R_MIN), (66, X1 - R_MIN))
# Rollo de vuelta: va recogiendo la mitad derecha y acaba junto al murete.
VUELTA_X = pista((112, 0.1), (115, 0.2), (117, 0.2), (118, 0.14), (124, 2.33), (125, 2.28), (130, 2.28))
RETIRA = pista((112, 1.0), (117, 1.0), (118, 1.03), (121, 0.52), (122, 0.55), (130, 0.55))


def radio_ida(f):
    u = (IDA_X(f) - X0) / (X1 - X0)
    return (R_MIN ** 2 + (R_MAX ** 2 - R_MIN ** 2) * max(0, 1 - u)) ** 0.5


def radio_vuelta(f):
    u = max(0, (VUELTA_X(f) - 0.1) / (2.28 - 0.1))
    return (0.12 ** 2 + (0.3 ** 2 - 0.12 ** 2) * min(1, u)) ** 0.5


def rodadura(eje, radio, inicio, f):
    """Giro acumulado de un rollo que no patina, en radianes."""
    return sum((eje(k) - eje(k - 1)) / radio(k) for k in range(inicio + 1, f + 1))


def choques():
    """Poses en que un puesto de la derecha toca el rollo. Debe salir vacío."""
    salida = []
    for tramo, eje, radio in ((range(33, 62), IDA_X, radio_ida), (range(112, 131), VUELTA_X, radio_vuelta)):
        for f in tramo:
            for i, (x, _, _) in enumerate(DER):
                cerca, r = abs(eje(f) - x) - 0.52, radio(f)
                alto = r if cerca <= 0 else (r * r - cerca * cerca) ** 0.5 if cerca < r else -1
                if alto > 0 and suelo_der(f) + BOTE_DER[i](f) < F + GRUESO + r + alto - 0.03:
                    salida.append((f, i, round(suelo_der(f) + BOTE_DER[i](f) - F - GRUESO - r - alto, 2)))
    return salida


# Encaminador: dónde está y cuánto baja cada pasarela.
SITIO = pista((1, CENTRO), (32, CENTRO), (33, APARTE), (120, APARTE), (121, (0, 2.12, TARIMA)),
              (125, (0, -0.1, TARIMA)), (126, CENTRO), (130, CENTRO))
RESPINGO = pista((59, 0.0), (61, 0.16), (63, 0.0), (82, 0.0), (84, 0.12), (86, 0.0))
RAMPA = {
    -1: pista((1, ENTREABIERTA), (2, ENTREABIERTA - 8), (4, BAJA), (5, BAJA - 7), (6, BAJA), (32, BAJA), (33, ALZADA),
              (124, ALZADA), (127, BAJA), (128, BAJA - 8), (129, BAJA)),
    1: pista((1, ENTREABIERTA), (19, ENTREABIERTA), (20, ENTREABIERTA - 8), (22, BAJA), (23, BAJA - 6), (24, BAJA),
             (32, BAJA), (33, ALZADA), (124, ALZADA), (126, BAJA), (127, BAJA - 8), (128, BAJA)),
}

# Arco, garita, barrera y flecha de la veleta (0 grados mira a la derecha).
ALZA = pista((77, 0.02), (78, 0.02), (82, 1.12), (84, 0.95), (86, 1.0), (93, 1.0), (94, 1.1), (95, 0.96), (96, 1.0))
ALZA_G = pista((79, 0.02), (80, 0.02), (83, 1.14), (85, 0.97), (86, 1.0))
BARRERA = pista((77, 0.0), (92, 0.0), (93, 5.0), (95, -80.0), (96, -74.0), (98, -74.0))
FLECHA = pista((67, -78.0), (87, -78.0), (89, 12.0), (91, -34.0), (95, 218.0), (96, 208.0), (98, 208.0))

# Tijeras: altura del eje, media abertura y talla.
CORTE_Z = pista((99, 2.35), (102, 2.5), (105, 1.86), (106, 1.92), (108, 1.92), (110, 2.12), (112, 1.52), (113, 1.7),
                (115, 1.62), (117, 1.62), (121, 2.5))
ABRE = pista((99, 8.0), (102, 10.0), (105, 34.0), (106, 30.0), (108, 30.0), (110, 40.0), (112, 2.0), (113, 9.0),
             (115, 4.0), (121, 4.0))
TALLA = pista((99, 0.3), (100, 0.45), (103, 1.0), (117, 1.0), (118, 1.04), (121, 0.3))


SERVIDOR_GIRO = -18


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    sx, sy = gira((0, -0.345), SERVIDOR_GIRO)
    return dict(
        sala1=(-0.95, -1.0, F + 0.02),
        sala2=(2.2, -1.0, F + 0.05),
        encaminador=(0.0, 0.0, DISCO + 0.05),
        arco=(*ARCO, F + 1.58 * ARCO_T),
        servidor=(SERVIDOR[0] + sx, SERVIDOR[1] + sy, F + GRUESO + 1.09),
        une=(BISAGRA + 0.04, 0.0, DISCO + 0.2),
        extiende=(1.3, 0.0, 0.6),
        puerta=(ARCO[0], ARCO[1] - 0.12, F + 0.55 * ARCO_T),
        separa=(0.0, -0.3, 0.6),
        foco=(0.65, 0.2, 0.6),
    )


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


def limites(ob, campo, reposo):
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_canal(parent):
    """El hueco entre las salas: solera oscura con bordillo claro y dos carriles."""
    box(parent, (0, 0.2, TARIMA + 0.008), (2 * BORDE + 0.02, 5.3, 0.016), CANAL, 0.004)
    for s in (-1, 1):
        box(parent, (s * 0.2, 0.2, TARIMA + 0.02), (0.05, 5.2, 0.016), brass(rims), 0.005)
    for i in range(6):  # traviesas
        box(parent, (0, -2.1 + i * 0.86, TARIMA + 0.016), (0.62, 0.09, 0.012), CANAL_2, 0.004)


def moqueta(par, largo, fondo, z, color, claro):
    """Moqueta con cenefa clara, centrada en el origen de `par`."""
    box(par, (0, 0, z - 0.015), (largo, fondo, 0.03), color, 0.008)
    for s in (-1, 1):
        box(par, (0, s * (fondo / 2 - 0.12), z), (largo - 0.2, 0.045, 0.008), claro, 0.003)
        box(par, (s * (largo / 2 - 0.12), 0, z), (0.045, fondo - 0.2, 0.008), claro, 0.003)


def hacer_sala(parent, lado):
    """Tarima, moqueta y muretes bajos por tres lados; el del canal queda abierto."""
    teja = lado < 0
    muro, remate, junta = (TEJA, TEJA_2, TEJA_3) if teja else (BLANCO, CELESTE, BLANCO_2)
    medio, largo = lado * (BORDE + LEJOS) / 2, LEJOS - BORDE
    g = group("Sala turquesa" if teja else "Sala violeta", parent, (medio, 0, 0))
    box(g, (0, 0, TARIMA + 0.06), (largo + 0.06, 2 * FONDO + 0.06, 0.12), junta, 0.02)
    moqueta(g, largo, 2 * FONDO, F, TURQUESA if teja else VIOLETA, TURQUESA_2 if teja else VIOLETA_2)
    for y, alto in ((FONDO + 0.01, 0.25), (-FONDO - 0.01, 0.15)):
        box(g, (0, y, F + alto / 2 - 0.02), (largo + 0.08, 0.1, alto), muro, 0.018)
        box(g, (0, y, F + alto - 0.005), (largo + 0.12, 0.14, 0.04), remate, 0.014)
    x, alto = lado * (largo / 2 + 0.02), 0.17 if teja else 0.25
    box(g, (x, 0, F + alto / 2 - 0.02), (0.1, 2 * FONDO + 0.1, alto), muro, 0.018)
    box(g, (x, 0, F + alto - 0.005), (0.14, 2 * FONDO + 0.16, 0.04), remate, 0.014)
    for i in range(4):  # juntas del ladrillo o vidrios
        px = -largo / 2 + 0.28 + i * (largo - 0.56) / 3
        for y in (FONDO - 0.045, -FONDO - 0.065):
            box(g, (px, y, F + 0.06), (0.03 if teja else 0.36, 0.012, 0.09), junta if teja else CELESTE, 0.004)
    box(g, (-lado * (largo / 2 - 0.02), 0, F + 0.002), (0.07, 2 * FONDO - 0.1, 0.02), brass(), 0.006)  # umbral


def hacer_puesto(parent, nombre, taza):
    """Puesto con pantalla: mesa clara, cajonera, pantalla encendida, teclado y taza. El origen, en el suelo."""
    g = group(nombre, parent)
    box(g, (0, 0, 0.42), (0.95, 0.52, 0.05), PORCELANA, 0.018)
    box(g, (0, -0.255, 0.42), (0.93, 0.02, 0.03), CELESTE, 0.006)
    box(g, (-0.43, 0, 0.2), (0.05, 0.44, 0.4), NIEBLA, 0.014)
    box(g, (0.32, 0.02, 0.2), (0.26, 0.42, 0.4), NIEBLA, 0.018)
    for z in (0.12, 0.28):
        box(g, (0.32, -0.198, z), (0.21, 0.02, 0.12), PORCELANA, 0.008)
        box(g, (0.32, -0.215, z), (0.08, 0.02, 0.02), brass(), 0.005)
    box(g, (-0.17, 0.13, 0.46), (0.2, 0.14, 0.025), CARA, 0.008)
    box(g, (-0.17, 0.15, 0.55), (0.05, 0.04, 0.18), CARA, 0.01)
    box(g, (-0.17, 0.12, 0.72), (0.58, 0.06, 0.4), PORCELANA, 0.025)
    box(g, (-0.17, 0.085, 0.725), (0.5, 0.02, 0.32), PANTALLA, 0.008)
    for dx, z, w in ((-0.06, 0.81, 0.3), (-0.02, 0.73, 0.38), (-0.09, 0.65, 0.24)):
        box(g, (-0.17 + dx, 0.072, z), (w, 0.01, 0.035), lit(co, 1.0) if z > 0.8 else NIEBLA, 0.004)
    box(g, (-0.17, -0.12, 0.455), (0.4, 0.14, 0.022), CARA, 0.008)
    if taza:
        cyl(g, (0.32, 0.06, 0.5), 0.05, 0.11, AMBAR, 0.012, n=24)
        ring(g, (0.38, 0.06, 0.5), 0.032, 0.01, AMBAR, rot=(pi / 2, 0, 0))
    return g


def hacer_encaminador(parent):
    """Pie de porcelana, disco giratorio con bandeja y flechas, y dos pasarelas con barandilla."""
    g = group("Encaminador", parent)
    cyl(g, (0, 0, 0.05), 0.4, 0.1, CARA, 0.03, n=64)
    cyl(g, (0, 0, 0.24), 0.2, 0.32, brass(), 0.03, n=48, top=0.32)
    cyl(g, (0, 0, 0.45), RADIO + 0.02, 0.14, PORCELANA, 0.05, n=80)
    ring(g, (0, 0, 0.45), RADIO + 0.02, 0.022, brass())
    for a in (-150, -120, -90, -60, -30):  # pilotos del frente
        x, y = gira((RADIO + 0.02, 0), a)
        ball(g, (x, y, 0.4), 0.026, lit(mint if a in (-90, -30) else co, 1.3), n=12)
    alto = DISCO - TARIMA
    d = group("Plato giratorio", g, (0, 0, alto))
    cyl(d, (0, 0, -0.045), RADIO - 0.02, 0.09, brass(), 0.02, n=80)
    cyl(d, (0, 0, -0.012), RADIO - 0.09, 0.03, PORCELANA, 0.008, n=80)
    for a in (45, 135, 225, 315):
        x, y = gira((0.1, 0), a)
        flecha(d, (x, y, 0.012), 0.44, a, CELESTE, 0.075, 0.02)
    # Bandeja: dos brazos de latón que abrazan el paquete.
    for s in (-1, 1):
        box(d, (-0.3, s * (MEDIO + 0.05), 0.08), (0.44, 0.05, 0.16), brass(), 0.018)
        ball(d, (-0.5, s * (MEDIO + 0.05), 0.17), 0.05, CIAN, n=16)
    box(d, (-0.06, 0, 0.08), (0.05, 2 * MEDIO + 0.15, 0.16), brass(), 0.018)
    graba(d, "rotation_euler", lambda f: (0, 0, deg(VUELTA(f))))
    for s in (-1, 1):
        r = group("Pasarela", g, (s * BISAGRA, 0, alto - 0.035))
        medio = s * LARGO / 2
        box(r, (medio, 0, 0), (LARGO, 0.5, 0.05), PORCELANA, 0.016)
        for i in range(5):  # travesaños
            box(r, (s * (0.12 + i * 0.155), 0, 0.028), (0.03, 0.42, 0.014), CELESTE, 0.004)
        for lado in (-1, 1):
            box(r, (medio, lado * 0.255, 0.05), (LARGO, 0.035, 0.1), brass(), 0.012)
        cyl(r, Z, 0.045, 0.54, brass(rims), 0.01, (pi / 2, 0, 0), n=20)
        graba(r, "rotation_euler", lambda f, s=s: (0, s * deg(RAMPA[s](f)), 0))
    graba(g, "location", lambda f: (*SITIO(f)[:2], SITIO(f)[2] + RESPINGO(f)))
    return g


def hacer_paquete(parent):
    """Caja cian con cantos claros y precinto."""
    ve = group("Paquete a la vista", parent)
    g = group("Paquete", ve)
    c = CAJA
    box(g, Z, (c, c, c), CIAN, 0.045)
    for s in (-1, 1):
        box(g, (0, 0, s * (c / 2 - 0.03)), (c + 0.025, c + 0.025, 0.045), PORCELANA, 0.014)
    box(g, Z, (0.09, c + 0.02, c + 0.03), MARFIL, 0.01)
    box(g, (0, 0, c / 2 + 0.008), (0.2, 0.14, 0.014), brass(), 0.005)
    graba(g, "location", paquete)
    graba(g, "rotation_euler", lambda f: (0, deg(CABECEO(f)), deg(VUELTA(f) if 11 <= f <= 17 else 0)))
    visible(ve, (1, 32))


def hacer_rollo(parent, nombre):
    """Rollo de moqueta tumbado en y, de radio 1: la escala le da el tamaño. Una franja clara deja ver que rueda."""
    g = group(nombre, parent)
    cyl(g, Z, 1.0, ANCHO, TURQUESA, 0.02, (pi / 2, 0, 0), n=64)
    for i in range(4):
        x, z = gira((1.0, 0), 90 * i + 20)
        box(g, (x, 0, z), (0.1, ANCHO - 0.02, 0.16), TURQUESA_2 if i % 2 else TURQUESA_3, 0.03,
            (0, -deg(90 * i + 20), 0))
    for s in (-1, 1):  # espiral de los cantos y alma de cartón
        vueltas = [(*gira((0.3 + 0.62 * k / 40, 0), k * 27), 0) for k in range(41)]
        line(g, [(x, s * (ANCHO / 2 + 0.004), y) for x, y, _ in vueltas], 0.028, MARFIL)
        cyl(g, (0, s * (ANCHO / 2 + 0.004), 0), 0.24, 0.02, MADERA_2, 0.005, (pi / 2, 0, 0), n=32)
    return g


def hacer_tira(parent, nombre, x, lado):
    """Moqueta añadida, de largo 1 desde `x` hacia `lado`: la escala en x le da el largo."""
    g = group(nombre, parent, (x, 0, F))
    box(g, (lado * 0.5, 0, GRUESO / 2 + 0.003), (1, ANCHO + 0.06, GRUESO), TURQUESA, 0.008)
    for s in (-1, 1):
        box(g, (lado * 0.5, s * (ANCHO / 2 - 0.09), GRUESO + 0.005), (0.995, 0.045, 0.008), TURQUESA_2, 0.003)
    return g


def anima_moqueta(parent):
    """La tira que se extiende, sus dos mitades tras el corte y los dos rollos."""
    tira = hacer_tira(parent, "Tira entera", X0, 1)

    def largo(f):
        if not 33 <= f <= 111:
            return (HIDE,) * 3
        return (X1 if f >= 60 else IDA_X(f)) - X0, 1, 1
    graba(tira, "scale", largo)
    izq = hacer_tira(parent, "Mitad izquierda", X0, 1)
    graba(izq, "scale", lambda f: ((-0.03 - X0) * RETIRA(f), 1, 1) if f >= 112 else (HIDE,) * 3)
    der = hacer_tira(parent, "Mitad derecha", X1, -1)
    graba(der, "scale", lambda f: (X1 - VUELTA_X(f), 1, 1) if 112 <= f <= 124 else (HIDE,) * 3)
    for nombre, eje, radio, a, b in (("Rollo de ida", IDA_X, radio_ida, 33, 60),
                                     ("Rollo de vuelta", VUELTA_X, radio_vuelta, 112, FIN)):
        g = hacer_rollo(parent, nombre)

        def dentro(f, a=a, b=b):
            return min(b, max(a, f))
        graba(g, "location", lambda f, e=eje, r=radio, d=dentro: (e(d(f)), 0, F + GRUESO + r(d(f))))
        graba(g, "rotation_euler", lambda f, e=eje, r=radio, a=a, d=dentro: (0, rodadura(e, r, a, d(f)), 0))
        graba(g, "scale", lambda f, r=radio, a=a, b=b: (r(f), 1, r(f)) if a <= f <= b else (HIDE,) * 3)


def hacer_servidor(parent):
    """Torre de porcelana con cuatro bandejas de canto cian y, delante, la placa con cinco cuentas ámbar."""
    g = group("Servidor", parent, (*SERVIDOR, F + GRUESO), (0, 0, deg(SERVIDOR_GIRO)))
    box(g, (0, 0, 0.04), (0.58, 0.52, 0.08), CARA, 0.02)
    box(g, (0, 0, 0.67), (0.64, 0.56, 1.22), PORCELANA, 0.05)
    box(g, (0, 0, 1.29), (0.68, 0.6, 0.05), CELESTE, 0.02)
    for i in range(4):
        z = 0.2 + i * 0.185
        box(g, (0, -0.285, z), (0.56, 0.04, 0.15), NIEBLA, 0.014)
        box(g, (0, -0.3, z - 0.062), (0.56, 0.03, 0.028), lit(CIAN, 0.8), 0.008)
        box(g, (-0.12, -0.308, z + 0.015), (0.22, 0.012, 0.04), CARA, 0.006)
        ball(g, (0.2, -0.306, z + 0.015), 0.025, lit(mint, 1.5), n=12)
    p = group("Placa", g, (0, -0.32, 1.09))
    box(p, Z, (0.86, 0.05, 0.27), brass(), 0.02)
    box(p, (0, -0.02, 0), (0.81, 0.04, 0.22), MARFIL, 0.014)
    for i in range(5):
        ball(p, (-0.29 + i * 0.145, -0.05, 0), 0.057, lit(AMBAR, 0.6), n=20)
    return g


def hacer_arco(parent, giro):
    """Puerta de enlace: arco de latón con zócalos, clave de porcelana y barrera a rayas."""
    ve = group("Puerta de enlace", parent, (*ARCO, F), (0, 0, deg(giro)))
    g = group("Arco", ve, Z, Z, ARCO_T)
    for s in (-1, 1):
        box(g, (s * 0.58, 0, 0.06), (0.34, 0.36, 0.12), PORCELANA, 0.03)
        box(g, (s * 0.58, 0, 0.53), (0.19, 0.22, 0.86), brass(), 0.03)
        box(g, (s * 0.58, -0.115, 0.53), (0.08, 0.02, 0.66), MARFIL, 0.008)
        box(g, (s * 0.58, 0, 0.97), (0.28, 0.3, 0.07), PORCELANA, 0.02)
    for r, y in ((0.58, -0.05), (0.58, 0.05)):
        ring(g, (0, y, 1.0), r, 0.1, brass(), a0=0, a1=pi, rot=(pi / 2, 0, 0))
    ring(g, (0, -0.12, 1.0), 0.58, 0.028, MARFIL, a0=0, a1=pi, rot=(pi / 2, 0, 0))
    box(g, (0, -0.01, 1.58), (0.22, 0.34, 0.26), PORCELANA, 0.035)
    ball(g, (0, -0.19, 1.58), 0.07, lit(co, 1.2), n=20)
    b = group("Barrera", g, (-0.58, -0.16, 0.55))
    cyl(b, Z, 0.1, 0.09, CARA, 0.02, (pi / 2, 0, 0), n=28)
    box(b, (0.6, -0.02, 0), (1.2, 0.07, 0.11), MARFIL, 0.018)
    for i in range(4):
        box(b, (0.22 + i * 0.28, -0.02, 0), (0.13, 0.08, 0.118), AMBAR, 0.012)
    graba(b, "rotation_euler", lambda f: (0, deg(BARRERA(f)), 0))
    graba(g, "scale", lambda f: (ARCO_T, ARCO_T, ARCO_T * ALZA(f)))
    visible(ve, (77, 98))
    ve = group("Garita a la vista", parent, (*GARITA, F), (0, 0, deg(giro)))
    g = group("Garita", ve)
    box(g, (0, 0, 0.32), (0.44, 0.42, 0.64), PORCELANA, 0.03)
    box(g, (0, -0.215, 0.42), (0.3, 0.02, 0.24), PANTALLA, 0.01)
    box(g, (0, -0.23, 0.28), (0.36, 0.06, 0.03), brass(), 0.008)
    cyl(g, (0, 0, 0.76), 0.4, 0.26, TURQUESA, 0.02, (0, 0, pi / 4), n=4, top=0.06)
    ball(g, (0, 0, 0.91), 0.045, brass(), n=16)
    graba(g, "scale", lambda f: (1, 1, ALZA_G(f)))
    visible(ve, (80, 98))


def hacer_veleta(parent):
    """Mástil de latón con una flecha gruesa que gira."""
    ve = group("Veleta a la vista", parent)
    g = group("Veleta", ve, (*VELETA, F + GRUESO))
    cyl(g, (0, 0, 0.04), 0.24, 0.08, PORCELANA, 0.025, n=48)
    ring(g, (0, 0, 0.08), 0.18, 0.018, brass())
    cyl(g, (0, 0, 0.86), 0.05, 1.62, brass(rims), 0.01, n=24)
    ball(g, (0, 0, 1.7), 0.1, PORCELANA, n=24)
    a = group("Flecha", g, (0, 0, 1.92), Z, 1.32)
    box(a, (-0.02, 0, 0), (1.02, 0.12, 0.12), brass(), 0.03)
    cyl(a, (0.6, 0, 0), 0.24, 0.36, brass(), 0.02, (0, pi / 2, 0), n=4, top=0.01)
    for s in (-1, 1):
        box(a, (-0.52, s * 0.07, 0), (0.26, 0.04, 0.26), MARFIL, 0.012, (0, 0, deg(-24 * s)))
    cyl(a, Z, 0.1, 0.2, PORCELANA, 0.03, n=32)
    graba(a, "rotation_euler", lambda f: (0, 0, deg(FLECHA(f))))
    arriba, abajo = (*VELETA, F + GRUESO + 0.95), (*VELETA, F + GRUESO)
    limites(g, "location", abajo)
    limites(g, "scale", (1, 1, 1))
    g.location, g.scale = abajo, (1, 1, 1)
    cae(g, 80, 86, arriba, abajo)
    visible(ve, (80, 98))


def hacer_tijeras(parent, giro):
    """Tijeras gigantes de latón, con las hojas hacia abajo y de cara a la cámara."""
    g = group("Tijeras", parent, Z, (0, 0, deg(giro)))
    for s in (-1, 1):
        h = group("Hoja", g, (0, -0.045 * s, 0))
        # Hoja afilada: tramo recto y punta.
        box(h, (-s * 0.035, 0, -0.42), (0.21, 0.06, 0.84), brass("#e9c27a"), 0.016)
        cyl(h, (-s * 0.035, 0, -0.98), 0.01, 0.3, brass("#e9c27a"), 0.002, (0, 0, pi / 4), n=4, top=0.12)
        box(h, (s * 0.055, -0.02, -0.46), (0.03, 0.05, 0.86), MARFIL, 0.008)
        box(h, (s * 0.09, 0, 0.2), (0.17, 0.075, 0.46), brass(), 0.03, (0, deg(20 * s), 0))
        aro = group("Aro", h, (s * 0.26, 0, 0.56), Z, (1, 1, 1.22))
        ring(aro, Z, 0.2, 0.062, TEJA, rot=(pi / 2, 0, 0))
        graba(h, "rotation_euler", lambda f, s=s: (0, deg(s * ABRE(f)), 0))
    cyl(g, (0, -0.1, 0), 0.105, 0.07, PORCELANA, 0.02, (pi / 2, 0, 0), n=36)
    box(g, (0, -0.14, 0), (0.13, 0.02, 0.026), CARA, 0.006, (0, deg(35), 0))
    graba(g, "location", lambda f: (0, -0.3, CORTE_Z(f)))
    graba(g, "scale", lambda f: (TALLA(f),) * 3 if 100 <= f <= 120 else (HIDE,) * 3)


def hacer_contexto(parent):
    """La persona de la sala izquierda, una planta y un cesto con rollos de muestra, fuera de los muretes."""
    p = group("Vecina de mesa", parent, (-1.47, 0.78, F))
    persona(p, Z, 0, 0.82, AMBAR, "#5a3425", "#e0a67c")
    alto = pista((1, 0.0), (26, 0.0), (28, 0.2), (30, 0.0), (47, 0.0), (49, 0.22), (51, 0.0), (60, 0.0), (62, 0.2),
                 (64, 0.0), (71, 0.0), (73, 0.18), (75, 0.0), (94, 0.0), (95, 0.22), (97, 0.0), (112, 0.0), (113, 0.2),
                 (115, 0.0), (125, 0.0), (127, 0.2), (129, 0.0))
    mira = pista((1, -25.0), (3, -25.0), (7, 35.0), (32, 35.0), (33, 30.0), (66, 30.0), (67, 40.0), (76, 40.0),
                 (81, -5.0), (98, -5.0), (99, 40.0), (130, 40.0))
    graba(p, "location", lambda f: (-1.47, 0.78, F + alto(f)))
    graba(p, "rotation_euler", lambda f: (0, 0, deg(mira(f))))
    m = group("Planta", parent, (1.62, -1.92, TARIMA))
    cyl(m, (0, 0, 0.14), 0.13, 0.28, BARRO, 0.025, top=0.18)
    ring(m, (0, 0, 0.27), 0.175, 0.02, BARRO)
    for i, (giro, incl, alto_) in enumerate(((0, 8, 0.48), (72, 30, 0.42), (144, 26, 0.46), (216, 30, 0.38),
                                             (288, 28, 0.44))):
        r = group("Rama", m, (0, 0, 0.26), (0, deg(incl), deg(giro)))
        ball(r, (0, 0, alto_ * 0.6), (0.04, 0.09, alto_ * 0.52), HOJA if i % 2 else HOJA_2, n=16)
    c = group("Cesto", parent, (-0.95, -2.02, TARIMA), (0, 0, deg(-20)))
    box(c, (0, 0, 0.13), (0.62, 0.34, 0.26), MADERA, 0.03)
    for z in (0.07, 0.19):
        box(c, (0, -0.175, z), (0.6, 0.015, 0.03), MADERA_2, 0.005)
    for x, color, alto_ in ((-0.19, TURQUESA, 0.52), (0.0, VIOLETA, 0.62), (0.19, MARFIL, 0.46)):
        cyl(c, (x, 0, alto_ / 2 + 0.04), 0.085, alto_, color, 0.012, n=28)
        ring(c, (x, 0, alto_ + 0.042), 0.045, 0.012, MADERA_2)


# Montaje ---------------------------------------------------------------------------------------------


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    giro = cfg.get("angle", CAMERA[2])
    hacer_canal(parent)
    for lado in (-1, 1):
        hacer_sala(parent, lado)
    for i, (x, y, g) in enumerate(IZQ):
        p = hacer_puesto(parent, "Puesto izquierdo", i == 0)
        p.rotation_euler = (0, 0, deg(g))
        graba(p, "location", lambda f, i=i, x=x, y=y: (x, y, F + BOTE_IZQ[i](f)))
    for i, (x, y, g) in enumerate(DER):
        p = hacer_puesto(parent, "Puesto derecho", i == 0)
        graba(p, "location", lambda f, i=i, x=x, y=y: (x, y, suelo_der(f) + BOTE_DER[i](f)))
        graba(p, "rotation_euler", lambda f, i=i, g=g: (0, deg(vuelco_der(i, f)), deg(g)))
    hacer_encaminador(parent)
    hacer_paquete(parent)
    anima_moqueta(parent)
    ve = group("Servidor a la vista", parent)
    s = hacer_servidor(ve)
    abajo = (*SERVIDOR, F + GRUESO)
    limites(s, "location", abajo)
    limites(s, "scale", (1, 1, 1))
    s.location, s.scale = abajo, (1, 1, 1)
    cae(s, 68, 75, (*SERVIDOR, F + 1.72), abajo)
    visible(ve, (68, 98))
    hacer_arco(parent, giro + 14)
    hacer_veleta(parent)
    hacer_tijeras(parent, giro)
    hacer_contexto(parent)
    return dict(ACCIONES)
