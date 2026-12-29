"""Un solo equipo de salto, muy vigilado: la torre-garita turquesa y, detrás, tres servidores unidos a ella.

En primer término, a la izquierda, la torre turquesa oscuro con sus almenas claras, su puerta de arco y la linterna
de latón que hace de ojo. De su salida lateral nace un rellano redondo de madera y, en abanico, tres pasarelas hasta
tres servidores (banda menta, ámbar y marfil). Por la izquierda llega un cable grueso. Césped verde lima, dos chopos
y unas macetas. No hay letras ni cifras.

- `entra`: la persona de Informática llega, la puerta se abre, entra y se cierra; sale al rellano y una alfombra menta
  se desenrolla por cada pasarela, en cadena; cada servidor da un bote al llegar la suya.
- `vigila`: la linterna abre su párpado y gira a la izquierda, hacia el cable, que late; luego a la derecha, hacia las
  pasarelas, que laten en cadena; vuelve al centro.
- `cae`: el intruso trepa por la torre y planta arriba una bandera coral; la linterna se cierra y tres alfombras coral
  avanzan a la vez por las pasarelas hasta la mitad.
- `cuida`: una llave inglesa enorme baja y aprieta el tornillo de la torre (dos giros); un escudo cian cae y encaja
  sobre la puerta; un vigilante de crema sube a las almenas y mira con prismáticos.
- `temporal`: la puerta tiene un cerrojo grande. Llega la técnica, cae una ficha ámbar en la ranura, el cerrojo se
  descorre y entra; vuelve a salir, el cerrojo cae de golpe y el reloj de arena da media vuelta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  entra      1 llega andando hasta la puerta, que se abre (8); entra (11) y la puerta se cierra       reposo 13-14
            15 sale al rellano (18); la alfombra menta de la primera pasarela se desenrolla (21) y
               su servidor da un bote; ella lo señala                                                 reposo 24-25
            26 la segunda (30) y la tercera (32) se desenrollan en cadena, con sus botes; alza el brazo reposo 35-36
  vigila    37 la linterna abre el párpado (40), enciende el haz y gira a la izquierda (44); el cable
               late de fuera adentro (42-46)                                                          reposo 47-48
            49 gira a la derecha (53); las tres pasarelas laten en cadena (52, 54, 56)                reposo 59-60
            61 vuelve al centro (65), apaga el haz y entorna el párpado                               reposo 66-68
  cae       69 el intruso corre a la torre (72), trepa con la bandera plegada y salta las almenas (78) reposo 78-79
            80 mira alrededor, alza la bandera (83) y la planta (85): el paño se despliega; la linterna
               cierra el párpado (87)                                                                 reposo 88-89
            90 tres alfombras coral avanzan a la vez hasta la mitad (96); los servidores tiemblan y
               él levanta el puño                                                                     reposo 98-100
  cuida    101 la llave inglesa baja al tornillo (104) y lo aprieta dos veces (106 y 109); la torre
               se estremece                                                                           reposo 111-112
           113 la llave se retira; el escudo cian cae sobre la puerta (116) y se asienta; bote de la
               linterna                                                                               reposo 120-121
           122 el vigilante asoma entre las almenas (125), se lleva los prismáticos a los ojos (127) y
               barre con la cabeza                                                                    reposo 130-132
  temporal 133 la técnica llega junto a la puerta (137); la ficha ámbar cae en la ranura (140)         reposo 143-144
           145 el cerrojo se descorre (148), la puerta se abre (150) y ella entra (153)               reposo 153-154
           155 vuelve a salir (158); la puerta se cierra, el cerrojo cae de golpe (159) y el reloj
               de arena da media vuelta (162); ella saluda                                            reposo 162-164

La escena está girada `ESC` grados, los de la cámara: su x es la derecha de la imagen y su y, el fondo.
"""

from math import asin, atan2, cos, degrees, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_cae, valores_gesto
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, key, lit, mint, ring

CAMERA = (7.4, 1.6, 26, 19)
ACCIONES = dict(entra=[1, 36], vigila=[37, 68], cae=[69, 100], cuida=[101, 132], temporal=[133, 164])
# La puerta pasada de más, las alfombras a medio desenrollar, la linterna en sus dos extremos, el intruso en lo alto
# de las almenas, la bandera alzada y el paño pasado de largo, las alfombras coral pasadas, la llave inglesa arriba y
# en lo alto de su giro, el escudo en lo alto, el vigilante pasado de alto, la ficha arriba, el cerrojo pasado y el
# reloj de arena a medio giro.
EXTREMOS = [8, 19, 29, 43, 52, 77, 83, 87, 95, 102, 106, 113, 124, 137, 148, 160]
# La bandera queda plantada en 85; el cerrojo, la ranura y el reloj de arena solo existen en `temporal`.
LATE_ANCHORS = {"bandera": 85, "temporal": 133}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "torre": (-0.2077, -1.613, 1.98),  # la esquina de delante de la torre, bajo la cornisa (siempre)
    "puerta": (-0.6592, -1.6472, 0.96),  # la hoja (siempre); abierta en 8-11 y 150-156
    "linterna": (-0.6358, -0.9776, 2.85),  # el cristal de la linterna (siempre); gira en 40-65
    "servidores": (1.2956, 1.2216, 1.64),  # la banda ámbar del servidor del medio (siempre)
    "pasarela": (0.7984, 0.2345, 0.56),  # el centro de la pasarela del medio (siempre); su alfombra, en 26-36
    "bandera": (-1.4009, -1.3864, 3.15),  # el paño, ya plantada (85-100); antes va plegada en la mano del intruso
    "entra": (0.4136, -1.0143, 1.31),  # sobre el rellano, donde ella sale y de donde parten las alfombras (15-36)
    "vigila": (-1.3507, -1.3929, 0.56),  # la toma por la que el cable entra en la torre (siempre); late en 42-46
    "cae": (-0.953, -1.4669, 2.66),  # las almenas por las que el intruso salta al techo (77-78)
    "cuida": (-0.6602, -1.6772, 2.08),  # el tornillo grande (siempre); la llave lo aprieta en 104-109
    "temporal": (-0.2212, -1.7126, 1.58),  # la ranura, sobre el cerrojo (133-164); la ficha cae en 140
    "foco": (0.0899, 0.0438, 1.55),  # entre la torre y los servidores, a media altura
}

S = 0.36  # suelo: el césped, sobre la tapa de la peana
FIN = ACCIONES["temporal"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 26  # giro de la escena en el mundo: el de la cámara
GIRO = "rotation_euler"

TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f7a78", "#2c938f", "#175f5e"
CESPED, CESPED_2, MADERA, MADERA_2, NOGAL = "#c9dc9a", "#b4cb7f", "#dcc096", "#b08a5c", "#6b4a32"
TINTA, MARFIL, AMBAR, SOMBRA, GRAFITO = "#2f4f8f", "#f1e7d0", "#f0a73c", "#1c1f26", "#4a4f5c"
CARBON, CARBON_2, GRIS, CREMA, CREMA_2 = "#3a3f4a", "#2a2e37", "#6b7280", "#efe3c4", "#d9c9a1"
OCRE, MOSTAZA, VERDE, VERDE_2, BARRO = "#c98f3a", "#d9a441", "#3f8f6c", "#63b184", "#b5694f"

# La torre: `TORRE` es su centro en el suelo. En su marco, x va a lo ancho y el frente mira a -y.
TORRE, TORRE_G, LADO, ALTO = (-1.0, -0.6), -28.0, 1.2, 2.2
TECHO = ALTO + 0.01  # la tapa de la cornisa, donde se pisa
TORNILLO, RANURA, CIERRE = (0.0, 1.72), (0.44, 1.16), 0.8  # en el frente: (x, z); el cerrojo, solo su altura
SERVIDORES = ((0.7, 1.95), (1.7, 0.8), (2.25, -0.55))
RELLANO, TARIMA = 0.48, 0.13  # radio y alto del rellano
CHOPOS = ((-1.6, 1.95, 1.0), (1.45, 2.2, 0.8))
ESCALA = 0.68  # las personas miden 0,91; el intruso, con la capucha, 0,97
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
MASTIL = 0.78  # largo del asta de la bandera


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    """Los extremos se devuelven tal cual, para que un reposo sea exacto."""
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def hacia(a, b):
    """Rumbo de quien va de `a` a `b` (el cuerpo mira a su -y)."""
    return degrees(atan2(b[0] - a[0], a[1] - b[1])) % 360


def en_torre(p):
    """Un punto de la torre (x a lo ancho, y hacia dentro y, si la hay, z desde el suelo), en la escena."""
    x, y = gira(p[:2], TORRE_G)
    return (TORRE[0] + x, TORRE[1] + y, *(S + z for z in p[2:]))


def caida(inicio, fin, desde, hasta):
    """(altura, forma) de algo que cae con peso entre dos alturas: acelera, golpea y se recompone."""
    sitios, formas = valores_cae(inicio, fin, desde, hasta)
    return pista(*sitios), pista(*formas)


def bote(golpe):
    """Alto de un servidor al que le llega su alfombra en la pose `golpe`."""
    return pista((golpe, 1.0), (golpe + 1, 0.86), (golpe + 2, 1.07), (golpe + 3, 1.0))


def rollo(sale, llega):
    """Parte desenrollada de una alfombra menta de `entra`: de 0 a 1."""
    return pista((sale, 0.0), (llega, 1.0), (36, 1.0), (37, 0.0))


def latido(a):
    return pista((a, 0.0), (a + 1, 1.0), (a + 3, 0.0))


class Guion:
    """El papel de una persona: dónde está, a qué altura, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a puntos del cuerpo, sin escalar; el brazo apunta hacia ellos y se estira lo justo."""

    def __init__(self, tramos, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.tramos, self.anda, self.manos = tramos, anda, {s: pista(*filas) for s, filas in manos.items()}
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.045 * abs(cos(t)) * junta
        return 0.0, 0.0

    def sitio(self, f):
        return (*self.cuerpo(f), S + self.sube(f) + self.marcha(f)[1])

    def a_la_escena(self, p, f):
        return suma((*gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f)), p[2] * ESCALA), self.sitio(f))

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo. El brazo libre se balancea al andar y nunca se encoge."""
        p = self.manos[lado](f)
        p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, 0.8 * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


# Sitios en el suelo. `Q`: de la persona de Informática; `G`: de la técnica; `I`: del intruso.
LLEGA, DENTRO, UMBRAL = (en_torre(p) for p in ((0.9, -1.5), (0.0, -0.3), (0.0, -1.0)))
Q1, X0, X1 = (en_torre(p) for p in ((-0.05, -1.2), (0.32, 0.0), (1.02, -0.1)))
G1, G2 = en_torre((-0.5, -1.2)), en_torre((-0.45, -1.3))
# Trepa por el hueco entre dos almenas (`I1`, `I2`) y queda arriba, a la izquierda de la linterna.
I1, I2, ARRIBA, VIGIA = (en_torre(p) for p in ((-0.42, -0.84), (-0.37, -0.52), (-0.24, -0.34), (-0.26, -0.34)))
# Rumbos: hacia la torre, de espaldas a ella, hacia el rellano y, desde `G1`, hacia la ranura.
ADENTRO, AFUERA, AL_LADO, A_LA_RANURA = TORRE_G + 180, TORRE_G, TORRE_G + 90, hacia(G1, en_torre((0.3, -0.6)))

CAE, ALZA, SENALA, OJOS, PECHO = ({s: (s * x, y, z) for s in (-1, 1)} for x, y, z in (
    (0.31, -0.08, 0.45), (0.36, -0.22, 1.26), (0.3, -0.44, 1.0), (0.13, -0.3, 1.13), (0.14, -0.24, 0.8)))
CADERA, TREPA, PUNO = (0.34, -0.12, 0.5), (0.26, -0.3, 0.8), (0.34, -0.3, 0.72)
PORTA, LEVANTA, AGARRA = (-0.3, -0.1, 0.56), (-0.28, -0.14, 0.74), (-0.28, -0.14, 0.5)  # la mano de la bandera

INFORMATICA = Guion(
    tramos=((1, 11), (15, 36)),
    cuerpo=((1, LLEGA), (6, Q1), (8, Q1), (11, DENTRO), (14, DENTRO), (15, X0), (18, X1)),
    rumbo=((1, hacia(LLEGA, Q1)), (5, hacia(LLEGA, Q1)), (7, ADENTRO), (14, ADENTRO), (15, AL_LADO), (26, AL_LADO),
           (28, 40.0), (33, 40.0), (35, 15.0)),
    sube=((8, 0.0), (10, 0.1), (14, 0.1), (15, TARIMA)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (6, (0, 0, 0)), (7, (-14, 0, 0)), (8, (0, 0, 0)), (17, (0, 0, 0)), (19, (-6, 0, 50)),
            (22, (-6, 0, 50)), (24, (4, 0, 20)), (26, (4, 0, 20)), (28, (-6, 0, 30)), (30, (-6, 0, 30)),
            (32, (-6, 0, -25)), (33, (-6, 0, -25)), (35, (0, 0, 0))),
    anda=((1, 6), (8, 11), (15, 18)),
    manos={-1: ((1, CAE[-1]), (5, CAE[-1]), (7, SENALA[-1]), (8, CAE[-1]), (26, CAE[-1]), (29, ALZA[-1]),
                (33, ALZA[-1]), (35, CAE[-1])),
           1: ((1, CAE[1]), (18, CAE[1]), (20, SENALA[1]), (23, SENALA[1]), (24, CADERA), (36, CADERA))},
)
INTRUSO = Guion(
    tramos=((69, 100),),
    cuerpo=((69, LLEGA), (72, I1), (76, I1), (77, I2), (78, ARRIBA)),
    rumbo=((69, hacia(LLEGA, I1)), (71, hacia(LLEGA, I1)), (72, ADENTRO), (76, ADENTRO), (77, ADENTRO + 90),
           (78, AFUERA + 360)),
    sube=((72, 0.0), (76, 2.05), (77, 2.25), (78, TECHO)),
    cabeza=((69, (0, 0, 0)), (70, (8, 0, 35)), (72, (-20, 0, 0)), (77, (-20, 0, 0)), (78, (10, 0, 0)),
            (79, (10, 0, 0)), (81, (0, 0, 0)), (83, (-18, 0, -20)), (85, (12, 0, -20)), (88, (0, 0, 0)),
            (90, (0, 0, 0)), (92, (6, 0, -55)), (95, (6, 0, -55)), (97, (-12, 0, 0))),
    anda=((69, 72), (72, 78)),
    manos={1: ((69, CAE[1]), (72, ALZA[1]), (73, TREPA), (74, ALZA[1]), (75, TREPA), (76, ALZA[1]), (78, PECHO[1]),
               (91, PECHO[1]), (93, PUNO), (95, ALZA[1]), (100, ALZA[1])),
           -1: ((69, PORTA), (81, PORTA), (83, LEVANTA), (85, AGARRA), (100, AGARRA))},
)
VIGILANTE = Guion(
    tramos=((122, 132),),
    cuerpo=((122, VIGIA),),
    # Con los prismáticos en las manos barre con todo el cuerpo, no con la cabeza.
    rumbo=((127, -12.0), (128, 20.0), (130, -40.0)),
    sube=((121, 1.2), *valores_gesto(122, 125, 1.2, TECHO, 0.04, 0.06)),
    cabeza=((122, (0, 0, 0)), (124, (-10, 0, 0)), (126, (6, 0, 0)), (127, (-4, 0, 0))),
    anda=(),
    manos={s: ((124, PECHO[s]), (125, PECHO[s]), (127, OJOS[s])) for s in (-1, 1)},
)
TECNICA = Guion(
    tramos=((133, 152), (155, 164)),
    cuerpo=((133, LLEGA), (137, G1), (149, G1), (151, UMBRAL), (153, DENTRO), (155, DENTRO), (156, UMBRAL),
            (158, G2)),
    rumbo=((133, hacia(LLEGA, G1)), (136, hacia(LLEGA, G1)), (138, A_LA_RANURA), (148, A_LA_RANURA),
           (149, hacia(G1, UMBRAL)), (150, hacia(G1, UMBRAL)), (151, ADENTRO), (154, ADENTRO), (155, AFUERA),
           (156, AFUERA), (158, 10.0)),
    sube=((151, 0.0), (152, 0.1), (155, 0.1), (157, 0.0)),
    cabeza=((133, (0, 0, 0)), (137, (0, 0, 0)), (138, (-22, 0, 0)), (140, (-22, 0, 0)), (141, (6, 0, 0)),
            (142, (-4, 0, 0)), (145, (-4, 0, 0)), (147, (4, 0, 12)), (149, (0, 0, 0)), (158, (0, 0, 0)),
            (160, (-6, 0, -45)), (162, (-6, 0, -45))),
    anda=((133, 137), (149, 153), (155, 158)),
    manos={-1: ((133, CAE[-1]), (164, CAE[-1])),
           1: ((133, CAE[1]), (140, CAE[1]), (142, CADERA), (148, CADERA), (149, CAE[1]), (158, CAE[1]),
               (160, ALZA[1]), (164, ALZA[1]))},
)

# La bandera va en la mano derecha del intruso, agarrada a la altura `ASTA`; plantada, apoya en el techo.
ASTA = INTRUSO.a_la_escena(INTRUSO.mano(-1, 100), 100)[2] - (S + TECHO)
PANO = pista((84, 0.14), *valores_gesto(85, 88, 0.14, 1.0, 0, 0.14))


def bandera(f):
    """El pie del asta."""
    return suma(INTRUSO.a_la_escena(INTRUSO.mano(-1, f), f), (0, 0, -ASTA))


# La torre. La hoja se abre hacia dentro (grados); el cerrojo corre a su derecha.
HOJA = pista((5, 0.0), (6, -6.0), (8, 100.0), (9, 95.0), (11, 95.0), (12, 10.0), (13, 0.0), (148, 0.0), (150, 100.0),
             (151, 95.0), (156, 95.0), (158, 0.0))
CERROJO = pista((145, 0.0), (146, -0.04), (148, 0.54), (149, 0.5), (158, 0.5), (159, -0.03), (160, 0.0))
FICHA, FICHA_F = caida(137, 142, 2.25, RANURA[1] - 0.01)  # queda metida hasta la mitad
CAJA = pista((140, 1.0), (141, 0.84), (142, 1.08), (143, 1.0))
ARENA = pista(*valores_gesto(158, 162, 0.0, 180.0, 0.08, 0.06))
ESCUDO, ESCUDO_F = caida(113, 118, (0.0, -1.25, 1.5), (0.0, -LADO / 2 - 0.075, 0.3))  # llega en diagonal, por delante
LLAVE = pista((101, (-0.15, 0.0, 0.95)), (102, (-0.15, 0.0, 1.02)), (104, (0.0, 0.0, 0.0)), (113, (0.0, 0.0, 0.0)),
              (116, (-0.35, -0.12, 1.0)))
LLAVE_G = pista((104, -20.0), (106, 42.0), (107, -20.0), (109, 42.0), (110, 40.0), (113, 40.0), (116, 0.0))
APRIETA = pista((104, 0.0), (106, 60.0), (107, 60.0), (109, 120.0))
# La linterna: párpado (0 cerrado, -55 entornado, -110 abierto), giro sobre su reposo y bote.
PARPADO = pista((37, -55.0), (38, -45.0), (40, -118.0), (41, -110.0), (62, -110.0), (65, -55.0), (83, -55.0),
                (84, -64.0), (87, 0.0), (100, 0.0), (101, -55.0))
MIRA = pista(*valores_gesto(40, 44, 0.0, -72.0, 0.1, 0.08), (49, -72.0),
             *valores_gesto(49, 53, -72.0, 78.0, 0.06, 0.06), (61, 78.0), *valores_gesto(61, 65, 78.0, 0.0, 0.06, 0.08))
SALTA = pista((8, 0.0), (9, 0.05), (10, 0.0), (84, 0.0), (85, 0.07), (87, 0.0), (116, 0.0), (117, 0.07), (119, 0.0),
              (159, 0.0), (160, 0.06), (161, 0.0))
HAZ = (40, 64)
MENTA = (rollo(16, 21), rollo(26, 30), rollo(28, 32))
ROJA = pista((90, 0.0), (95, 0.56), (96, 0.5), (100, 0.5), (101, 0.0))
BOTES, LATIDOS = (bote(21), bote(30), bote(32)), (latido(52), latido(54), latido(56))
ESLABONES = 7


def cable(i, f):
    """Lo que engorda el eslabón `i` del cable (0, el de fuera): una onda que entra en la torre en `vigila`."""
    return max(0.0, 1 - abs(f - 42 - 0.5 * i) / 1.5) if 41 < f < 47 else 0.0


def pasarela(i):
    """(arranque, largo, giro en grados) de la pasarela `i`: del borde del rellano al pie de su servidor."""
    hub, fin = X_RELLANO, SERVIDORES[i]
    largo = hypot(fin[0] - hub[0], fin[1] - hub[1])
    d = ((fin[0] - hub[0]) / largo, (fin[1] - hub[1]) / largo)
    return (hub[0] + 0.44 * d[0], hub[1] + 0.44 * d[1]), largo - 0.86, degrees(atan2(d[1], d[0]))


X_RELLANO = en_torre((LADO / 2 + 0.45, 0.0))
# El cable llega por la izquierda y entra por el costado, junto a la esquina de delante.
CABLE_0, CABLE_1, CABLE_2 = (en_torre(p) for p in ((-1.98, 0.25), (-1.55, -0.75), (-0.7, -0.44)))


def en_cable(t):
    return tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(CABLE_0, CABLE_1, CABLE_2))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    a, largo, g = pasarela(1)
    escena = dict(
        torre=en_torre((0.45, -0.62, 1.62)),
        puerta=en_torre((0.0, -0.67, 0.6)),
        linterna=en_torre((0.0, 0.0, TECHO + 0.28)),
        servidores=(SERVIDORES[1][0], SERVIDORES[1][1] - 0.27, S + 1.28),
        pasarela=(*suma(a, gira((largo / 2, 0), g)), S + 0.2),
        bandera=suma(bandera(100), (*gira((-0.32, 0), TORRE_G), MASTIL - 0.2)),
        entra=(*X_RELLANO, S + 0.95),
        vigila=(*CABLE_2, S + 0.2),
        cae=en_torre((-0.3, -0.5, ALTO + 0.1)),
        cuida=en_torre((TORNILLO[0], -0.7, TORNILLO[1])),
        temporal=en_torre((RANURA[0], -0.72, RANURA[1] + 0.06)),
        foco=(0.1, 0.0, 1.55),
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
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def tiembla(ob, *golpes):
    """Sacudidas [(primera, última, grados)] alrededor del giro de reposo de `ob`, que se fija en los extremos
    de cada acción."""
    reposo = tuple(ob.rotation_euler)
    for a, b, grados in golpes:
        sacude(ob, a, b, grados)
    for f in BORDES:
        key(ob, f, GIRO, reposo)


# Piezas ----------------------------------------------------------------------------------------------


def hacer_torre(escena):
    """Torre-garita turquesa: zócalo, cuerpo, imposta, cornisa clara con cuatro almenas por lado, puerta de arco
    delante, salida de arco al rellano, saeteras y el tornillo grande. Devuelve la torre, la hoja y el tornillo."""
    t, m = group("Torre", escena, (*TORRE, S), (0, 0, deg(TORRE_G))), LADO / 2
    box(t, (0, 0, 0.055), (LADO + 0.1, LADO + 0.1, 0.11), TURQUESA_3, 0.025)
    box(t, (0, 0, ALTO / 2), (LADO, LADO, ALTO), TURQUESA, 0.04)
    box(t, (0, 0, 1.32), (LADO + 0.03, LADO + 0.03, 0.05), TURQUESA_2, 0.012)
    box(t, (0, 0, ALTO - 0.05), (LADO + 0.07, LADO + 0.07, 0.12), NIEBLA, 0.025)
    for i, v in enumerate((-0.555, -0.185, 0.185, 0.555)):  # las de las esquinas se comparten
        for x, y in ((v, -0.555), (v, 0.555)) + (((-0.555, v), (0.555, v)) if 0 < i < 3 else ()):
            box(t, (x, y, ALTO + 0.1), (0.14, 0.14, 0.22), PORCELANA, 0.025)
    # Puerta: vano oscuro, jambas y arco claros, clave de latón y peldaño de madera.
    box(t, (0, -m - 0.002, 0.52), (0.56, 0.012, 0.84), CARA, 0.004)
    cyl(t, (0, -m - 0.002, 0.94), 0.28, 0.004, CARA, 0.001, FRONT, n=48)
    ring(t, (0, -m - 0.02, 0.94), 0.315, 0.035, PORCELANA, a0=0, a1=pi, rot=FRONT)
    box(t, (0, -m - 0.03, 1.255), (0.12, 0.07, 0.13), brass(), 0.02)
    box(t, (0, -m - 0.13, 0.05), (0.6, 0.16, 0.1), MADERA, 0.02)
    for s in (-1, 1):
        box(t, (s * 0.315, -m - 0.02, 0.52), (0.07, 0.06, 0.84), PORCELANA, 0.015)
        box(t, (s * 0.4, -m - 0.002, 1.56), (0.08, 0.012, 0.3), CARA, 0.004)  # saeteras
        box(t, (s * 0.4, -m - 0.02, 1.385), (0.14, 0.04, 0.03), brass(), 0.008)
    h = group("Hoja", t, (-0.27, -m - 0.012, 0.1))
    box(h, (0.27, -0.022, 0.42), (0.54, 0.035, 0.84), TURQUESA_2, 0.012)
    cyl(h, (0.27, -0.022, 0.84), 0.27, 0.029, TURQUESA_2, 0.008, FRONT, n=48)
    for dx in (0.15, 0.39):  # juntas de los tablones
        box(h, (dx, -0.042, 0.5), (0.016, 0.01, 0.98), TURQUESA_3, 0.003)
    for z in (0.2, 0.62):  # herrajes
        box(h, (0.21, -0.045, z), (0.42, 0.014, 0.07), brass(), 0.006)
    ring(h, (0.44, -0.06, 0.42), 0.05, 0.014, brass(), rot=FRONT)
    # Salida al rellano, en el costado que ve la cámara.
    box(t, (m + 0.002, 0, 0.56), (0.012, 0.5, 0.86), CARA, 0.004)
    cyl(t, (m + 0.002, 0, 0.99), 0.25, 0.004, CARA, 0.001, (0, pi / 2, 0), n=48)
    ring(t, (m + 0.02, 0, 0.99), 0.285, 0.035, PORCELANA, a0=0, a1=pi, rot=(pi / 2, 0, pi / 2))
    for s in (-1, 1):
        box(t, (m + 0.02, s * 0.285, 0.56), (0.06, 0.07, 0.86), PORCELANA, 0.015)
    box(t, (m + 0.002, 0, 1.62), (0.012, 0.08, 0.3), CARA, 0.004)
    box(t, (m + 0.02, 0, 1.445), (0.04, 0.14, 0.03), brass(), 0.008)
    box(t, (-m - 0.05, -0.44, 0.2), (0.1, 0.24, 0.24), brass(), 0.02)  # toma del cable
    cyl(t, (TORNILLO[0], -m - 0.01, TORNILLO[1]), 0.17, 0.02, brass(MADERA_2), 0.006, FRONT, n=32)
    tor = group("Tornillo", t, (TORNILLO[0], -m - 0.02, TORNILLO[1]))
    cyl(tor, (0, -0.035, 0), 0.125, 0.07, brass(), 0.012, FRONT, n=6)
    cyl(tor, (0, -0.075, 0), 0.045, 0.014, brass(MADERA_2), 0.004, FRONT, n=16)
    return t, h, tor


def hacer_linterna(t):
    """Linterna de latón con cristal ámbar, que hace de ojo: pie, cabeza que gira con su pupila, párpado de latón
    y haz. Devuelve el soporte que bota, la cabeza, el párpado y el haz."""
    cyl(t, (0, 0, TECHO + 0.05), 0.23, 0.1, brass(), 0.02, n=40)
    sube = group("Linterna", t, (0, 0, TECHO + 0.1))
    c = group("Cabeza de la linterna", sube)
    cyl(c, (0, 0, 0.02), 0.19, 0.04, brass(), 0.01, n=40)
    cyl(c, (0, 0, 0.18), 0.16, 0.3, lit(AMBAR, 1.1), 0.02, n=40)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        cyl(c, (0.165 * cos(a), 0.165 * sin(a), 0.18), 0.018, 0.3, brass(), 0.004, n=10)
    cyl(c, (0, 0, 0.345), 0.2, 0.035, brass(), 0.01, n=40)
    cyl(c, (0, 0, 0.44), 0.24, 0.16, brass(), 0.012, n=40, top=0.05)
    ball(c, (0, 0, 0.545), 0.05, brass(), n=16)
    cyl(c, (0, -0.158, 0.18), 0.075, 0.02, CARA, 0.004, FRONT, n=24)
    ring(c, (0, -0.17, 0.18), 0.075, 0.012, brass(), rot=FRONT)
    p = group("Párpado", c, (0, -0.2, 0.345))
    box(p, (0, 0, -0.16), (0.32, 0.022, 0.32), brass(), 0.01)
    box(p, (0, -0.008, -0.305), (0.34, 0.03, 0.035), brass(MADERA_2), 0.008)
    haz = group("Haz", c, (0, -0.2, 0.18))
    cyl(haz, (0, -0.45, 0), 0.07, 0.9, lit("#ffd98a", 1.6), 0.004, FRONT, n=40, top=0.25)
    return sube, c, p, haz


def hacer_cierre(t):
    """Lo que solo existe en `temporal`: cerrojo grande con sus guías, ranura con su ficha ámbar y reloj de arena.
    Devuelve el conjunto a la vista, el cerrojo, la caja de la ranura, la ficha con su soporte y el reloj que gira."""
    ve, m = group("Cierre a la vista", t), LADO / 2
    for x in (0.37, 0.55):  # guías, a la derecha de la puerta; el cerradero, a la izquierda
        box(ve, (x, -m - 0.05, CIERRE), (0.06, 0.1, 0.22), brass(MADERA_2), 0.012)
    box(ve, (-0.39, -m - 0.05, CIERRE), (0.07, 0.1, 0.2), brass(MADERA_2), 0.012)
    c = group("Cerrojo", ve, (0.02, -m - 0.09, CIERRE))
    box(c, Z, (0.74, 0.07, 0.12), brass(), 0.02)
    cyl(c, (0.16, -0.06, 0), 0.05, 0.07, brass(MADERA_2), 0.012, FRONT, n=20)
    caja = group("Ranura", ve, (RANURA[0], -m - 0.06, RANURA[1] - 0.1))
    box(caja, (0, 0, 0.1), (0.26, 0.12, 0.2), brass(), 0.02)
    box(caja, (0, 0, 0.201), (0.235, 0.045, 0.008), SOMBRA, 0.002)
    box(caja, (0, -0.062, 0.09), (0.14, 0.008, 0.1), CARA, 0.003)
    ve_f = group("Ficha a la vista", ve)
    ficha = group("Ficha", ve_f, (RANURA[0], -m - 0.06, 2.25))
    cyl(ficha, (0, 0, 0.11), 0.11, 0.03, lit(AMBAR, 0.9), 0.008, FRONT, n=40)
    box(ficha, (0, 0, 0.2), (0.035, 0.034, 0.045), SOMBRA, 0.004)
    r = group("Reloj de arena", ve, (0.58, -m - 0.26, 0))
    box(r, (0, 0, 0.02), (0.3, 0.4, 0.04), MADERA_2, 0.012)
    for y in (-0.15, 0.15):
        box(r, (0, y, 0.24), (0.05, 0.035, 0.42), brass(), 0.01)
    cyl(r, (0, 0, 0.43), 0.02, 0.34, brass(), 0.005, FRONT, n=12)
    ampollas = group("Ampollas", r, (0, 0, 0.43))
    for s, r0, r1, color in ((1, 0.02, 0.1, NIEBLA), (-1, 0.1, 0.02, lit(AMBAR, 0.5))):
        cyl(ampollas, (0, 0, s * 0.275), 0.12, 0.03, brass(), 0.008, n=32)
        cyl(ampollas, (0, 0, s * 0.13), r0, 0.26, color, 0.004, n=28, top=r1)
    return ve, c, caja, ficha, ve_f, ampollas


def hacer_cuidados(t):
    """Lo que llega en `cuida`: la llave inglesa de latón (origen en su boca) y el escudo cian (origen en su punta).
    Devuelve los dos, cada uno con su soporte a la vista."""
    ve_l, ve_e = group("Llave a la vista", t), group("Escudo a la vista", t)
    ll = group("Llave inglesa", ve_l)
    ring(ll, Z, 0.16, 0.045, brass(), a0=deg(40), a1=deg(320), rot=FRONT)
    box(ll, (-0.62, 0, 0), (0.9, 0.05, 0.12), brass(), 0.02)
    ring(ll, (-1.04, 0, 0), 0.05, 0.022, brass(), rot=FRONT)
    e = group("Escudo", ve_e)
    box(e, (0, 0, 0.39), (0.44, 0.04, 0.34), lit(co, 0.6), 0.03)
    box(e, (0, 0.002, 0.22), (0.311, 0.032, 0.311), lit(co, 0.6), 0.02, (0, deg(45), 0))
    box(e, (0, -0.024, 0.4), (0.3, 0.012, 0.2), PORCELANA, 0.02)
    cyl(e, (0, -0.036, 0.4), 0.06, 0.016, brass(), 0.005, FRONT, n=20)
    return ll, ve_l, e, ve_e


def hacer_servidor(escena, sitio, banda, giro):
    """Torre de porcelana con frente azul tinta, tres ranuras, piloto y banda de color. El origen, en su base."""
    g = group("Servidor", escena, (*sitio, S), (0, 0, deg(giro)))
    box(g, (0, 0, 0.03), (0.5, 0.45, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.775), (0.55, 0.5, 1.45), PORCELANA, 0.045)
    box(g, (0, -0.25, 0.6), (0.45, 0.03, 0.9), TINTA, 0.012)
    for i in range(3):
        box(g, (0, -0.268, 0.34 + 0.17 * i), (0.34, 0.012, 0.07), SOMBRA, 0.005)
    cyl(g, (0, -0.27, 0.92), 0.065, 0.02, lit(co, 1.6), 0.006, FRONT, n=24)
    box(g, (0, 0, 1.28), (0.57, 0.52, 0.2), banda, 0.02)
    box(g, (0, 0, 1.5), (0.47, 0.42, 0.04), NIEBLA, 0.012)
    return g


def hacer_pasarela(escena, i):
    """Pasarela de tablas sobre dos travesaños, con dos postes al llegar. Devuelve el grupo que late, las dos
    alfombras (menta y coral) con sus rollos, y el largo."""
    a, largo, g = pasarela(i)
    p = group("Pasarela", escena, (*a, S), (0, 0, deg(g)))
    box(p, (largo / 2, 0, 0.085), (largo, 0.4, 0.05), MADERA, 0.012)
    for x in (0.3, largo - 0.3):
        box(p, (x, 0, 0.03), (0.09, 0.48, 0.06), MADERA_2, 0.012)
    for k in range(1, int(largo / 0.45)):  # juntas de las tablas
        box(p, (k * 0.45, 0, 0.11), (0.012, 0.37, 0.008), MADERA_2, 0.002)
    for s in (-1, 1):
        cyl(p, (largo - 0.05, s * 0.235, 0.15), 0.035, 0.3, MADERA_2, 0.012, n=12)
    alfombras = []
    for color in (lit(mint, 0.5), lit(coral, 0.6)):
        tira = group("Alfombra", p, (0.05, 0, 0.112))
        box(tira, (largo / 2 - 0.05, 0, 0.008), (largo - 0.1, 0.28, 0.016), color, 0.004)
        r = group("Rollo", p)
        cyl(r, Z, 0.085, 0.3, color, 0.012, FRONT, n=24)
        alfombras.append((tira, r))
    return p, alfombras, largo


def hacer_cable(escena):
    """Cable grueso celeste, de eslabones con collarines de latón. Devuelve los eslabones, de fuera adentro."""
    eslabones, nudos = [], [en_cable(i / ESLABONES) for i in range(ESLABONES + 1)]
    for a, b in zip(nudos, nudos[1:]):
        largo, rumbo = hypot(b[0] - a[0], b[1] - a[1]), atan2(b[1] - a[1], b[0] - a[0]) - pi / 2
        e = group("Eslabón", escena, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, S + 0.07), (pi / 2, 0, rumbo))
        cyl(e, Z, 0.07, round(largo + 0.03, 2), CELESTE, 0.02, n=20)
        cyl(e, (0, 0, largo / 2), 0.085, 0.05, brass(), 0.01, n=20)
        eslabones.append(e)
    cyl(escena, (*nudos[0], S + 0.07), 0.16, 0.14, GRAFITO, 0.03, n=28)  # arqueta por la que sale del suelo
    return eslabones


def hacer_bandera(escena):
    """Bandera coral lisa: asta de latón (origen en su pie) y paño, que crece desde el asta hacia fuera de la
    torre. Devuelve el asta, el grupo que ondea y el paño."""
    g = group("Bandera", escena, Z, (0, 0, deg(TORRE_G + 180)))
    cyl(g, (0, 0, MASTIL / 2), 0.02, MASTIL, brass(), 0.006, n=12)
    ball(g, (0, 0, MASTIL + 0.02), 0.04, brass(), n=12)
    ondea = group("Paño que ondea", g, (0.02, 0, MASTIL - 0.2))
    p = group("Paño", ondea)
    box(p, (0.3, 0, 0), (0.6, 0.02, 0.36), lit(coral, 0.6), 0.008)
    return g, ondea, p


def hacer_persona(escena, guion, nombre, torso, manga, piel, extra, pernera=CARA, mano=None):
    """Persona articulada que sigue su guion: piernas, brazos que apuntan, cuello y cabeza, que se devuelve.
    `extra` le pone la cara y la viste."""
    raiz = group(nombre, escena)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, pernera, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), SOMBRA, 0.035)
        graba(p, GIRO, lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        ball(b, (0, 0, -BRAZO), 0.07, mano or piel)
        graba(b, GIRO, lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.085, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    extra(c, n, piel)
    graba(raiz, "location", guion.sitio)
    visible(raiz, *guion.tramos)
    graba(c, GIRO, lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    return n


def cara(n, piel, pelo):
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), SOMBRA, n=12)


def aire_informatica(c, n, piel):
    """Chaleco ocre sobre camisa clara, moño castaño y acreditación celeste."""
    cara(n, piel, "#5a3425")
    ball(n, (0, 0.14, 0.37), 0.085, "#5a3425", n=16)
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.05, 0.03, 0.34), MARFIL, 0.006, (deg(5), 0, 0))
    box(c, (0.1, -0.2, 0.66), (0.09, 0.02, 0.11), CELESTE, 0.01)


def aire_tecnica(c, n, piel):
    """Chaqueta mostaza con cremallera y coleta negra."""
    cara(n, piel, "#2b2330")
    ball(n, (0, 0.26, 0.1), (0.06, 0.07, 0.17), "#2b2330", n=16)
    ring(n, (0, 0.2, 0.22), 0.05, 0.016, AMBAR, rot=FRONT)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), GRAFITO, 0.006, (deg(5), 0, 0))


def aire_vigilante(c, n, piel):
    """Uniforme crema con gorra de plato y botones de latón."""
    cara(n, piel, "#4a3a2c")
    cyl(n, (0, 0.0, 0.335), 0.21, 0.06, CREMA_2, 0.02, n=32)
    cyl(n, (0, -0.16, 0.3), 0.13, 0.016, GRAFITO, 0.005, n=24)
    for z in (0.6, 0.72, 0.84):
        ball(c, (0, -0.215, z), 0.022, brass(), n=10)


def aire_intruso(c, n, piel):
    """Capucha gris carbón, sin cara."""
    ball(n, (0, 0.02, 0.16), (0.225, 0.225, 0.235), CARBON)
    ball(n, (0, -0.1, 0.14), (0.15, 0.13, 0.165), SOMBRA)
    ring(n, (0, -0.17, 0.14), 0.165, 0.022, GRIS, rot=FRONT)
    cyl(n, (0, 0.13, 0.36), 0.1, 0.16, CARBON, 0.02, (deg(-35), 0, 0), n=20, top=0.025)


def hacer_jardin(escena):
    """Césped con una franja de siega, dos chopos (devuelve sus copas, que se mecen) y macetas con flores."""
    cyl(escena, (0, 0, S - 0.006), 2.82, 0.012, CESPED, 0.004, n=112)
    ring(escena, (0, 0, S + 0.001), 2.15, 0.007, CESPED_2)
    copas = []
    for x, y, k in CHOPOS:
        g = group("Chopo", escena, (x, y, S), Z, k)
        cyl(g, (0, 0, 0.45), 0.07, 0.9, NOGAL, 0.02, n=14, top=0.05)
        copa = group("Copa", g, (0, 0, 0.8))
        for z, r, alto, color in ((0.55, 0.36, 0.62, VERDE), (1.25, 0.31, 0.6, VERDE_2), (1.85, 0.2, 0.46, VERDE)):
            ball(copa, (0, 0, z), (r, r, alto), color, n=20)
        copas.append(copa)
    for x, y, color in ((1.0, -2.15, AMBAR), (-2.3, 1.2, MARFIL)):
        m = group("Maceta", escena, (x, y, S))
        cyl(m, (0, 0, 0.1), 0.1, 0.2, BARRO, 0.02, n=20, top=0.14)
        ball(m, (0, 0, 0.26), (0.17, 0.17, 0.11), VERDE, n=14)
        for a in (0.6, 3.7):
            ball(m, (0.09 * cos(a), 0.09 * sin(a), 0.34), 0.05, color, n=10)
    return copas


# Montaje ---------------------------------------------------------------------------------------------


def anima_torre(escena, reposo):
    """La torre con todo lo que lleva encima. `reposo` es el giro de la escena con el que la linterna mira a cámara."""
    torre, hoja, tornillo = hacer_torre(escena)
    m = LADO / 2
    graba(hoja, GIRO, lambda f: (0, 0, deg(HOJA(f))))
    graba(tornillo, GIRO, lambda f: (0, deg(APRIETA(f)), 0))
    tiembla(torre, (104, 108, (0, 1.2, 0)), (107, 111, (0, 1.2, 0)))
    sube, cabeza, parpado, haz = hacer_linterna(torre)
    graba(sube, "location", lambda f: (0, 0, TECHO + 0.1 + SALTA(f)))
    graba(cabeza, GIRO, lambda f: (0, 0, deg(reposo - TORRE_G + MIRA(f))))
    graba(parpado, GIRO, lambda f: (deg(PARPADO(f)), 0, 0))
    visible(haz, HAZ)
    ve, cerrojo, caja, ficha, ve_f, arena = hacer_cierre(torre)
    graba(cerrojo, "location", lambda f: (0.02 + CERROJO(f), -m - 0.09, CIERRE))
    graba(caja, "scale", lambda f: (1, 1, CAJA(f)))
    graba(ficha, "location", lambda f: (RANURA[0], -m - 0.06, FICHA(f)))
    graba(ficha, "scale", FICHA_F)
    graba(arena, GIRO, lambda f: (0, deg(ARENA(f)), 0))
    visible(ve_f, (137, 164))
    visible(ve, (133, 164))
    llave, ve_l, escudo, ve_e = hacer_cuidados(torre)
    graba(llave, "location", lambda f: suma((TORNILLO[0], -m - 0.065, TORNILLO[1]), LLAVE(f)))
    graba(llave, GIRO, lambda f: (0, deg(LLAVE_G(f)), 0))
    graba(escudo, "location", ESCUDO)
    graba(escudo, "scale", ESCUDO_F)
    visible(ve_l, (101, 116))
    visible(ve_e, (113, 132))


def anima_pasarelas(escena, giro):
    """El rellano, las tres pasarelas con sus alfombras y los tres servidores."""
    cyl(escena, (*X_RELLANO, S + TARIMA / 2), RELLANO, TARIMA, MADERA, 0.02, n=48)
    ring(escena, (*X_RELLANO, S + TARIMA - 0.02), RELLANO, 0.018, brass())
    for d in (-0.16, 0.16):
        box(escena, (*suma(X_RELLANO, gira((0, d), TORRE_G)), S + TARIMA), (0.82, 0.012, 0.008), MADERA_2, 0.002,
            (0, 0, deg(TORRE_G)))
    for i, (sitio, banda) in enumerate(zip(SERVIDORES, (lit(mint, 0.5), AMBAR, MARFIL))):
        s = hacer_servidor(escena, sitio, banda, giro - 8)
        graba(s, "scale", lambda f, k=BOTES[i]: (1.5 - 0.5 * k(f), 1.5 - 0.5 * k(f), k(f)))
        tiembla(s, (93, 98, (0, 3 + i, 0)))
        p, alfombras, largo = hacer_pasarela(escena, i)
        a = pasarela(i)[0]
        graba(p, "scale", lambda f, k=LATIDOS[i]: (1, 1 + 0.3 * k(f), 1 + 1.6 * k(f)))
        graba(p, "location", lambda f, k=LATIDOS[i], a=a: (*a, S + 0.07 * k(f)))
        for (tira, r), t in zip(alfombras, (MENTA[i], ROJA)):
            graba(tira, "scale", lambda f, t=t: (t(f), 1, 1) if t(f) > 0 else (HIDE,) * 3)
            graba(r, "location", lambda f, t=t, n=largo: (0.05 + (n - 0.1) * t(f), 0, 0.112 + 0.085 * (1 - 0.6 * t(f))))
            graba(r, "scale", lambda f, t=t: (1 - 0.6 * t(f),) * 3 if t(f) > 0 else (HIDE,) * 3)


def anima_personas(escena):
    hacer_persona(escena, INFORMATICA, "Informática", OCRE, MARFIL, "#e0a67c", aire_informatica)
    hacer_persona(escena, TECNICA, "Técnica", MOSTAZA, MOSTAZA, "#c98d6b", aire_tecnica)
    hacer_persona(escena, INTRUSO, "Intruso", CARBON, CARBON, CARBON_2, aire_intruso, CARBON_2, CARBON_2)
    cabeza = hacer_persona(escena, VIGILANTE, "Vigilante", CREMA, CREMA, "#be7556", aire_vigilante, CREMA_2)
    pr = group("Prismáticos", cabeza, (0, -0.27, 0.15))
    for s in (-1, 1):
        cyl(pr, (s * 0.075, 0, 0), 0.05, 0.16, GRAFITO, 0.012, FRONT, n=16, top=0.062)
        ring(pr, (s * 0.075, -0.08, 0), 0.058, 0.01, brass(), rot=FRONT)
    box(pr, (0, 0.02, 0), (0.07, 0.05, 0.03), brass(), 0.008)
    visible(pr, (127, 132))
    asta, ondea, pano = hacer_bandera(escena)
    graba(asta, "location", bandera)
    graba(pano, "scale", lambda f: (PANO(f), 1, 1))
    tiembla(ondea, (84, 88, (0, 0, 10)))
    visible(asta, *INTRUSO.tramos)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    copas = hacer_jardin(escena)
    for i, copa in enumerate(copas):
        tiembla(copa, (8, 13, (2, 3, 0)), (20, 24, (2, 4 - i, 0)), (30, 35, (3, 4, 0)), (42, 47, (2, 3 + i, 0)),
                (53, 59, (3, 4, 0)), (61, 66, (2, 3, 0)), (72, 78, (2, 3, 0)), (84, 88, (3, 5, 0)),
                (93, 98, (2, 4, 0)), (105, 111, (3, 4, 0)), (115, 120, (2, 4, 0)), (124, 130, (2, 3, 0)),
                (139, 143, (2, 3, 0)), (148, 153, (2, 3, 0)), (157, 162, (3, 4, 0)))
    anima_torre(escena, giro)
    anima_pasarelas(escena, giro)
    for i, eslabon in enumerate(hacer_cable(escena)):
        graba(eslabon, "scale", lambda f, i=i: (1 + 0.7 * cable(i, f), 1 + 0.7 * cable(i, f), 1))
    anima_personas(escena)
    return dict(ACCIONES)
