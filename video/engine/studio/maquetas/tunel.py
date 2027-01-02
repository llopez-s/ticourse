"""El túnel: qué puede leer el proxy de lo que pasa por su mostrador.

Una oficina de correos verde agua. A la izquierda, un portátil grande en su pupitre de nogal. En el centro, el mostrador
turquesa del proxy, hueco por dentro, con su empleado de visera, una lupa y una barrera de latón. A la derecha, el
servidor de banda violeta, con toldo, ranura, repisa y tres bandejas. No hay letras ni cifras.

ETAPAS (pose en que empieza cada una; todas acaban quietas)
  llama      1 el portátil bota (5) y se abre (8)                                                 reposo 10-11
            12 el empleado levanta la cabeza, se inclina y se lleva la mano a la oreja; bocadillo reposo 22-24
  postal    25 del portátil sale una postal abierta, que queda de pie sobre el teclado (30)       reposo 34-35
            36 cae en el mostrador (40) y los renglones crecen al pasar la lupa (41-45)           reposo 46
            47 el empleado asiente, la lanza en arco (50-54) y la ranura se la traga (56)         reposo 57-58
  candado   59 sale una caja de acero con candado (63) y salta al mostrador (67)                  reposo 69
            70 un hilo cian crece por encima del empleado (70-76), con un candado en cada extremo reposo 79-80
            81 acerca la lupa (84), gira la caja (87) y niega con la cabeza (87-91)               reposo 91-92
  pide      93 sale una ficha violeta (96) y salta al mostrador (100)                             reposo 102
           103 el empleado la lee (105), mira al servidor y levanta la barrera (110)              reposo 112
           113 seis tablas se despliegan hasta el servidor; se enciende el piloto menta (119)     reposo 121-122
  cruza    123 el empleado baja el sello (126) y salta un disco menta (130)                       reposo 132-133
           134 un tubo cian crece por anillos y atraviesa el mostrador (134-143)                  reposo 144-145
           146 tres bultos recorren el tubo mientras el empleado se da la vuelta (152)            reposo 155-156
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_lanza
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import D, Z, ball, base, box, brass, cyl, gold, group, ink, key, line, link, lit, material, mint, rims, ring

CAMERA = (7.6, 1.4, 14, 16)
ACCIONES = dict(llama=[1, 24], postal=[25, 58], candado=[59, 92], pide=[93, 122], cruza=[123, 156])
# El portátil en el aire, el bocadillo pasado de talla, los saltos de postal, caja y ficha en lo alto, la lupa en alto,
# la caja girada, la barrera pasada, las tablas a medio vuelo, el sello en alto, el disco en el aire y los bultos.
EXTREMOS = [5, 17, 28, 38, 43, 52, 62, 65, 77, 86, 95, 98, 105, 110, 116, 124, 129, 139, 149, 151]
# La pantalla, abierta; el bocadillo; la postal, la caja, la barrera en alto y el tubo.
LATE_ANCHORS = {"portatil": 10, "llama": 20, "postal": 40, "candado": 67, "pide": 111, "cruza": 143}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "mostrador": (0.2685, -1.077, 0.61),  # el cajón del centro, bajo el hueco (siempre)
    "portatil": (-2.4204, -0.9662, 1.5869),  # la pantalla abierta (10-156)
    "servidor": (2.3435, -0.3959, 0.66),  # la banda violeta, abajo (siempre)
    "llama": (-1.514, -0.9546, 2.44),  # el centro del bocadillo (20-24)
    "postal": (-0.4324, -0.8285, 1.9864),  # los renglones de la postal, en el mostrador (40-48)
    "candado": (-0.1632, -1.0816, 1.784),  # la caja de acero, en el mostrador (67-83)
    "pide": (1.1515, -0.8156, 2.36),  # la barrera levantada (111-156)
    "cruza": (-0.776, -1.187, 1.194),  # el tubo, entre el portátil y el mostrador (143-156)
    "foco": (0.2179, -0.6671, 1.95),  # el empleado, tras el mostrador
}

S = 0.36  # suelo de baldosa, sobre la tapa de la peana
FIN = ACCIONES["cruza"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = CAMERA[2]  # la escena mira a la cámara: x es la derecha de la imagen
GIRO = "rotation_euler"
EJE_X = (0, pi / 2, 0)

AGUA, AGUA_2, AGUA_3, CREMA, MARFIL = "#8ecdbf", "#6bb2a4", "#4a8c81", "#f4ead4", "#f1e7d0"
TURQUESA, TURQUESA_2, TURQUESA_3 = "#1f9a94", "#187c78", "#115c5b"
NOGAL, NOGAL_2, KRAFT, KRAFT_2 = "#7d5337", "#5c3b27", "#c9a272", "#a67f52"
VIOLETA, VIOLETA_2, CIAN, CIAN_2, TINTA = "#7a5cc0", "#5b41a0", "#16c3dc", "#12a9c4", "#2f4f8f"
ACERO, ACERO_2, HOJA, HOJA_2 = "#9aaabb", "#6f8194", "#4f9070", "#74b08c"
PELO, PIEL, PIEL_2, COBRE, LILA, LILA_2 = "#231f26", "#8f5b3e", "#e8b894", "#a4552f", "#b3a6cf", "#8d7fb0"

MESA, GIRO_P, ALTO_MESA = (-2.1, -0.62), 28.0, 0.56
ABIERTA, ALTO_TAPA = -18.0, 0.76
TAPA_Z = S + 1.2  # encimera del mostrador
FRENTE, FONDO_M, EJE_TUBO = -1.08, -0.38, (-0.71, S + 0.75)
SERVIDOR, GIRO_S = (2.12, -0.5), -26.0
RANURA, BOCA_S, REPISA = 1.62, 0.75, 1.235  # alturas en el servidor
TARIMA = 0.78
PIVOTE = (0.82, -1.03, TAPA_Z + 0.3)
PX = -0.42  # donde se posa lo que llega al mostrador
K, HOMBRO, BRAZO, CADERA = 0.8, (0.3, -0.02, 0.86), 0.58, 0.48


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    if t <= 0 or t >= 1:
        return b if t >= 1 else a
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def medio(a, b):
    return tuple((p + q) / 2 for p, q in zip(a, b))


def alza(p, x=0.0, y=0.0, z=0.0):
    return p[0] + x, p[1] + y, p[2] + z


def pista(*claves):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a), (f1, b) in zip(claves, claves[1:]):
            if f == f1:
                return b
            if f < f1:
                return mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return claves[-1][1]
    return valor


def ruta(*tramos):
    """Función de la pose a partir de tramos (pose, punto, pose, punto[, altura]). Con altura, el tramo es un arco."""
    listos = [(a, p, b, q, dict(valores_lanza(a, b, p, q, h[0])) if h else None) for a, p, b, q, *h in tramos]

    def valor(f):
        for a, p, b, q, arco in listos:
            if f <= b:
                return p if f <= a else arco[f] if arco else mezcla(p, q, suave((f - a) / (b - a)))
        return listos[-1][3]
    return valor


def temblor(*tramos):
    """Vaivén que se apaga: 1 como mucho, y cero fuera de los tramos [(primera, última)]."""
    def valor(f):
        for a, b in tramos:
            if a < f < b:
                t = (f - a) / (b - a)
                return sin(3 * pi * t) * (1 - t)
        return 0.0
    return valor


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def eje(d):
    """Giro que lleva el eje z a la dirección `d`."""
    return -asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(d[0], d[2]), 0


def cubica(a, b, c, d, n=24):
    """Puntos de una curva de Bézier, sin el último."""
    def punto(t):
        u = 1 - t
        return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))
    return [punto(i / n) for i in range(n)]


def reparte(linea, n):
    """`n` + 1 nudos a la misma distancia unos de otros sobre la línea de puntos."""
    largos = [0.0]
    for a, b in zip(linea, linea[1:]):
        largos.append(largos[-1] + hypot(*resta(b, a)))
    salida, j = [], 0
    for i in range(n + 1):
        meta = largos[-1] * i / n
        while j < len(linea) - 2 and largos[j + 1] < meta:
            j += 1
        salida.append(mezcla(linea[j], linea[j + 1], (meta - largos[j]) / (largos[j + 1] - largos[j])))
    return salida


def en_portatil(p):
    """Del portátil (origen bajo su base, pantalla al fondo) a la escena."""
    x, y = gira(p[:2], GIRO_P)
    return MESA[0] + x, MESA[1] + y, S + ALTO_MESA + 0.004 + p[2]


def en_tapa(x, z, delante=0.0):
    """Un punto de la pantalla abierta: `z` desde la bisagra y `delante` del cristal."""
    a = deg(ABIERTA)
    return en_portatil((x, 0.3 - z * sin(a) - delante * cos(a), 0.064 + z * cos(a) - delante * sin(a)))


def en_servidor(p):
    x, y = gira(p[:2], GIRO_S)
    return SERVIDOR[0] + x, SERVIDOR[1] + y, S + p[2]


def en_lamina(p, sitio, vuelco, rumbo):
    """De una lámina de pie (mira a -y), con su vuelco y su rumbo, a la escena."""
    y, z = gira(p[1:], vuelco)
    return suma(sitio, (*gira((p[0], y), rumbo), z))


def de_pie(alto, vuelco, x=PX, y=-0.95):
    """Centro de una lámina apoyada por su canto en la encimera."""
    return x, y - alto / 2 * sin(deg(vuelco)), TAPA_Z + 0.016 + alto / 2 * cos(deg(vuelco))


def en_teclado(alto):
    """Centro de una lámina de pie sobre el teclado, paralela a la pantalla."""
    a = deg(ABIERTA)
    return en_portatil((0, -0.08 - alto / 2 * sin(a), 0.085 + alto / 2 * cos(a)))


# Lo que viaja del portátil al mostrador --------------------------------------------------------------

PANTALLA_P = en_tapa(0, 0.36, 0.06)
P0, P1, TUMBA = en_teclado(0.6), de_pie(0.6, -35), -35.0
P_IMPULSO = alza(P1, -0.03, 0.06, 0.22)
ANTE_RANURA, EN_RANURA = en_servidor((0, -1.0, RANURA)), en_servidor((0, 0.0, RANURA))
POSTAL = ruta((26, PANTALLA_P, 30, P0, 0.3), (30, P0, 36, P0), (36, P0, 37, alza(P0, -0.04, 0, 0.05)),
              (37, alza(P0, -0.04, 0, 0.05), 40, P1, 0.62), (40, P1, 48, P1), (48, P1, 50, P_IMPULSO),
              (50, P_IMPULSO, 54, ANTE_RANURA, 0.72), (54, ANTE_RANURA, 56, EN_RANURA))
POSTAL_K = pista((25, HIDE), (26, 0.12), (29, 1.08), (31, 0.97), (32, 1.0), (50, 1.0), (54, 0.72), (55, 0.72),
                 (56, HIDE))
POSTAL_V = pista((30, ABIERTA), (31, ABIERTA - 7), (33, ABIERTA), (37, ABIERTA), (40, TUMBA), (41, TUMBA - 7),
                 (42, TUMBA), (48, TUMBA), (50, -18.0), (54, -90.0))
POSTAL_R = pista((36, GIRO_P), (40, 0.0), (48, 0.0), (50, -14.0), (54, 90.0 + GIRO_S))
POSTAL_L = pista((26, 14.0), (30, 0.0), (37, 0.0), (38, 16.0), (40, 0.0))  # ladeo en el aire


def renglon(i, f):
    """Largo del renglón `i`: crece cuando la lupa pasa por él."""
    a = 41 + i * 0.85
    return pista((a, 0.22), (a + 1.3, 1.0))(f) if f >= 36 else 0.22


C0, C1 = en_portatil((0, -0.06, 0.088)), (PX, -0.73, TAPA_Z + 0.004)
CAJA = ruta((59, PANTALLA_P, 60, PANTALLA_P), (60, PANTALLA_P, 63, C0, 0.25), (63, C0, 64, alza(C0, -0.05)),
            (64, alza(C0, -0.05), 67, C1, 0.66))
CAJA_K = pista((59, HIDE), (60, 0.12), (62, 1.05), (63, 1.0))
CAJA_H = pista((62, 1.0), (63, 0.9), (64, 0.86), (65, 1.08), (66, 1.04), (67, 0.84), (68, 1.05), (69, 1.0))
CAJA_R = pista((63, GIRO_P), (67, 0.0), (83, 0.0), (84, 5.0), (86, -47.0), (87, -42.0))

F_ALTO = 0.46
F0, F1, TUMBA_F = en_teclado(F_ALTO), de_pie(F_ALTO, -30, PX + 0.04), -30.0
F_LEE = alza(F1, 0.06, 0.02, 0.24)
FICHA = ruta((93, PANTALLA_P, 96, F0, 0.3), (96, F0, 97, alza(F0, -0.05, 0, 0.03)),
             (97, alza(F0, -0.05, 0, 0.03), 100, F1, 0.66), (100, F1, 103, F1), (103, F1, 105, F_LEE),
             (105, F_LEE, 106, F_LEE), (106, F_LEE, 109, F1))
FICHA_K = pista((93, 0.12), (95, 1.08), (97, 1.0))
FICHA_V = pista((97, ABIERTA), (100, TUMBA_F), (101, TUMBA_F - 7), (102, TUMBA_F), (103, TUMBA_F), (105, -8.0),
                (106, -8.0), (109, TUMBA_F))
FICHA_R = pista((97, GIRO_P), (100, 0.0), (103, 0.0), (105, 12.0), (106, 12.0), (109, 0.0))


def en_postal(p, f):
    return en_lamina(p, POSTAL(f), POSTAL_V(f), POSTAL_R(f))


def en_ficha(p, f):
    return en_lamina(p, FICHA(f), FICHA_V(f), FICHA_R(f))


def en_caja(p, f):
    return suma(CAJA(f), (*gira(p[:2], CAJA_R(f)), p[2]))


# La lupa: el mango gira en el plano de la lente. Tumbada en la encimera o de cara a la cámara.
R_LUPA, AGARRE = 0.25, 0.58
EN_MESA, EN_MANO = (0.33, -0.8, TAPA_Z + 0.036), (0.84, -0.62, 2.14)
LENTE = pista((24, EN_MESA), (25, EN_MANO), (36, EN_MANO), (38, alza(EN_MANO, 0.06, 0, 0.1)), (41, (-0.5, -0.99, 1.97)),
              (43, (-0.22, -1.0, 1.91)), (45, (-0.46, -1.02, 1.84)), (47, (-0.46, -1.02, 1.84)), (50, EN_MANO),
              (81, EN_MANO), (82, alza(EN_MANO, 0.03, 0.05, 0.03)), (84, (-0.4, -1.06, 1.9)), (87, EN_MANO),
              (92, EN_MANO),
              (93, EN_MESA))
MANGO_G = pista((24, 212.0), (25, 250.0), (37, 250.0), (41, 343.0), (47, 343.0), (50, 250.0), (81, 250.0), (84, 343.0),
                (87, 250.0), (92, 250.0), (93, 212.0))
VUELCO = pista((24, 0.0), (25, 90.0 - CAMERA[3]), (92, 90.0 - CAMERA[3]), (93, 0.0))


def en_mango(f, h=AGARRE):
    a, v = deg(MANGO_G(f)), deg(VUELCO(f))
    return suma(LENTE(f), (h * cos(a), h * sin(a) * cos(v), h * sin(a) * sin(v)))


# La barrera: brazo hacia la derecha y contrapeso a la izquierda, que el empleado baja con la mano.
_MENEO_B = temblor((40, 46), (67, 69), (84, 91), (100, 102), (126, 132))
_ALZA_B = pista((106, 0.0), (107, -5.0), (110, 88.0), (111, 76.0), (112, 79.0))


def barrera(f):
    return _ALZA_B(f) + 7 * _MENEO_B(f)


def contrapeso(f):
    a = deg(barrera(f))
    return suma(PIVOTE, (-0.2 * cos(a), 0.06, -0.2 * sin(a) + 0.1))


# El sello y el disco menta.
SELLO_0, SELLO_1 = (-0.1, -0.6, 1.9), (-0.16, -0.72, TAPA_Z + 0.004)
SELLO = pista((123, SELLO_0), (124, alza(SELLO_0, 0.04, 0.05, 0.12)), (126, SELLO_1))
R_DISCO = 0.3
DISCO_1 = (-0.65, -0.72, TAPA_Z + R_DISCO + 0.005)
DISCO = ruta((126, alza(SELLO_1, -0.1, 0, 0.1), 130, DISCO_1, 0.5))
DISCO_K = pista((126, HIDE), (127, 0.35), (129, 1.12), (131, 1.0))

# El tubo: del cristal del portátil a la boca del servidor, por dentro del mostrador.
_y, _z = EJE_TUBO
ANILLOS = 16
LINEA_T = (cubica(en_tapa(0, 0.36, 0.0), en_tapa(0, 0.36, 0.55), (-1.4, _y - 0.02, _z + 0.13), (-0.92, _y, _z))
           + [(-0.92 + 0.1 * i, _y, _z) for i in range(19)]
           + cubica((0.95, _y, _z), (1.3, _y, _z), en_servidor((0, -0.85, BOCA_S)), en_servidor((0, -0.3, BOCA_S)))
           + [en_servidor((0, -0.3, BOCA_S))])
NUDOS, FINOS = reparte(LINEA_T, ANILLOS), reparte(LINEA_T, 100)
BULTOS, TARDA = (146, 147.5, 149), 5


def bulto(sale, f):
    """(punto, giro, talla) de un bulto dentro del tubo. En el mostrador se estrecha para no rozar."""
    t = max(0.0, min(1.0, (f - sale) / TARDA)) * 96 + 1
    i = min(98, int(t))
    p = mezcla(FINOS[i], FINOS[i + 1], t - i)
    fuera = pista((1.0, 0.98), (1.3, 1.32))(abs(p[0]))
    return p, eje(resta(FINOS[i + 1], FINOS[i])), fuera


# El hilo: del canto de la pantalla al mástil del servidor, por encima del empleado.
HILOS = 16
MASTIL = (-0.2, -0.06, 2.44)
A_HILO, B_HILO = en_tapa(0, ALTO_TAPA + 0.03, 0.02), en_servidor(MASTIL)
NUDOS_H = reparte(cubica(A_HILO, (-1.6, -0.3, 3.2), (0.7, -0.5, 3.2), B_HILO) + [B_HILO], HILOS)

# Las tablas: de la encimera a la repisa del servidor, en curva y con un poco de joroba.
TABLAS = 6
_PLANTA = cubica((0.64, -0.6, 0), (1.05, -0.6, 0), en_servidor((-0.1, -0.88, -S)), en_servidor((0, -0.45, -S)))
NUDOS_T = [(x, y, TAPA_Z + 0.085 + 0.13 * sin(pi * i / TABLAS))
           for i, (x, y, _) in enumerate(reparte(_PLANTA + [en_servidor((0, -0.45, -S))], TABLAS))]


def tabla(i, f):
    """Vuelta de la tabla `i` sobre la anterior: -165 plegada y 0 tendida."""
    a = 113 + i
    return pista((a, -165.0), (a + 2, 9.0), (a + 3, 0.0))(f)


def brota(a, pasa=1.25):
    """Talla de una pieza que aparece de golpe en la pose `a`, se pasa y se asienta."""
    return pista((a, 0.0), (a + 1.7, pasa), (a + 3, 1.0))


def recibe(f0, hondo=0.1):
    """Claves del bote de una pieza que recibe un golpe en la pose `f0`."""
    return (f0, 1.0), (f0 + 1, 1 - hondo), (f0 + 2, 1 + hondo * 0.6), (f0 + 3, 1.0)


# El empleado -----------------------------------------------------------------------------------------


class Guion:
    """Papel del empleado: sitio, rumbo, salto, tronco (adelante, de lado, baja), cabeza y manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, cuerpo, rumbo, sube, tronco, cabeza, manos):
        self.manos = manos
        self.cuerpo, self.rumbo, self.sube = pista(*cuerpo), pista(*rumbo), pista(*sube)
        self.tronco, self.cabeza = pista(*tronco), pista(*cabeza)

    def suelo(self, f):
        return S + TARIMA + self.sube(f)

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        a, b, baja = self.tronco(f)
        x, y = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        x, y, z = x / K, y / K, (p[2] - self.suelo(f)) / K - CADERA + baja
        z, x = gira((z, x), -b)
        y, z = gira((y, z), -a)
        return x, y, z + CADERA

    def a_la_escena(self, p, f):
        x, y, z = p[0], p[1], p[2] - CADERA
        a, b, baja = self.tronco(f)
        y, z = gira((y, z), a)
        z, x = gira((z, x), b)
        dx, dy = gira((x * K, y * K), self.rumbo(f))
        cx, cy = self.cuerpo(f)
        return cx + dx, cy + dy, self.suelo(f) + (z + CADERA - baja) * K

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el tronco."""
        def sitio(punto):
            return self.al_cuerpo(punto[2](f), f) if punto[1] == "e" else punto[2]
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = resta(p, hombro)
        largo = max(hypot(*d), 0.5 * BRAZO)  # entre dos gestos, el brazo no se encoge: la mano da un rodeo
        if a[1:] != b[1:]:  # y tampoco persigue a lo que ya ha soltado
            largo = min(largo, 1.35 * BRAZO)
        return suma(hombro, tuple(q * largo / hypot(*d) for q in d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = resta(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:]))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


def _apoyo_i(f):
    return 0.03, -0.5, TAPA_Z + 0.07


def _apoyo_d(f):
    return 0.6, -0.5, TAPA_Z + 0.07


def _esquina_postal(f):
    return en_postal((0.4, 0.05, 0.27), f)


def _esquina_ficha(f):
    return en_ficha((0.3, 0.05, 0.19), f)


def _sobre_caja(f):
    return en_caja((0.1, 0.12, 0.57), f)


def _en_sello(f):
    return alza(SELLO(f), 0, 0.02, 0.36)


OREJA, RECIBE = (-0.21, -0.07, 1.12), (-0.5, -0.45, 1.05)
SIGUE_I, SENALA, PALMA = (-0.12, -0.56, 0.95), (0.62, -0.42, 1.02), (-0.62, -0.38, 0.95)
CAE_I, CAE_D = (-0.42, -0.1, 0.36), (0.42, -0.1, 0.36)
SITIO = (0.3, -0.13)

EMPLEADO = Guion(
    cuerpo=((1, SITIO), (12, SITIO), (18, (0.14, -0.13)), (24, (0.14, -0.13)), (25, SITIO), (37, SITIO),
            (41, (0.12, -0.13)), (49, (0.12, -0.13)), (53, SITIO), (81, SITIO), (84, (0.14, -0.13)), (88, SITIO),
            (103, SITIO), (107, (0.38, -0.13)), (113, (0.38, -0.13)), (117, SITIO)),
    rumbo=((1, 0), (12, 0), (14, 8), (18, -10), (24, -10), (25, -14), (30, -26), (36, -26), (38, -12), (41, -36),
           (47, -36), (50, -22), (54, 8), (58, 8), (59, -14), (63, -26), (70, -26), (73, -34), (77, 6), (80, 6),
           (81, 4), (84, -36), (87, -18), (92, -18), (93, -14), (96, -26), (102, -26), (105, -12), (111, -6), (113, -6),
           (117, 28), (122, 28), (123, -12), (134, -12), (137, -28), (143, 20), (145, 20), (147, 12), (151, 186),
           (153, 180)),
    sube=((1, 0.0), (12, 0.0), (14, 0.07), (16, 0.0), (51, 0.0), (53, 0.07), (55, 0.0), (66, 0.0), (68, 0.06),
          (69, 0.0), (109, 0.0), (110, 0.05), (112, 0.0), (123, 0.0), (124, 0.07), (126, 0.0), (147, 0.0), (149, 0.07),
          (151, 0.0)),
    # Tronco: adelante, de lado (+ a la derecha de la imagen, de frente) y lo que baja.
    tronco=((1, (10, 0, 0.03)), (4, (10, 0, 0.03)), (6, (6, 0, 0)), (11, (10, 0, 0.03)), (12, (10, 0, 0.03)),
            (14, (-5, 5, 0)), (18, (25, -24, 0)), (20, (21, -19, 0)), (24, (21, -19, 0)), (25, (0, 0, 0)),
            (30, (7, -5, 0)), (36, (5, -4, 0)), (38, (-6, 5, 0)), (41, (28, -8, 0)), (47, (28, -8, 0)),
            (50, (-4, -10, 0.02)), (53, (14, 10, 0)), (56, (4, 4, 0)), (59, (0, 0, 0)), (63, (6, -5, 0)),
            (66, (6, -5, 0)), (68, (-7, 3, 0)), (70, (0, 0, 0)), (73, (-7, -6, 0)), (77, (-7, 7, 0)), (79, (-4, 4, 0)),
            (81, (-4, 4, 0)), (84, (29, -8, 0)), (87, (6, 3, 0)), (89, (-3, 5, -0.05)), (91, (0, 2, 0)),
            (93, (0, 0, 0)),
            (96, (6, -6, 0)), (98, (-3, 3, 0)), (100, (16, -4, 0)), (102, (14, -4, 0)), (103, (14, -4, 0)),
            (105, (2, -4, 0)), (107, (22, 6, 0)), (110, (26, 6, 0.04)), (112, (22, 6, 0)), (113, (22, 6, 0)),
            (116, (-4, 0, 0)), (119, (6, 7, 0)), (121, (2, 4, 0)), (123, (-6, 3, 0)), (124, (-9, 4, 0)),
            (126, (22, -6, 0.05)), (128, (13, -4, 0)), (130, (15, -4, 0)), (134, (15, -4, 0)), (137, (0, -6, 0)),
            (143, (4, 7, 0)), (145, (4, 7, 0)), (148, (-5, -6, 0)), (152, (0, 5, 0)), (154, (0, 0, 0))),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la imagen, de frente).
    cabeza=((1, (30, 0, 10)), (5, (30, 0, -8)), (9, (28, 0, 6)), (12, (28, 0, 6)), (14, (-16, 0, -8)),
            (18, (-22, 14, 4)), (20, (-19, 10, 4)), (24, (-19, 10, 4)), (25, (2, 0, -16)), (29, (-8, 0, -24)),
            (33, (2, 0, -22)), (36, (2, 0, -22)), (38, (-12, 0, -24)), (41, (8, 0, -8)), (43, (4, 0, 12)),
            (45, (10, 0, -6)), (46, (10, 0, -6)), (48, (36, 0, 0)), (49, (-12, 0, 0)), (51, (8, 0, 6)),
            (54, (-8, 0, 44)), (57, (2, 0, 42)), (58, (2, 0, 42)), (59, (2, 0, -16)), (63, (-6, 0, -20)),
            (67, (18, 0, -12)), (69, (8, 0, -14)), (70, (8, 0, -14)), (73, (-28, 0, -22)), (77, (-28, 0, 40)),
            (79, (-20, 0, 40)), (80, (-20, 0, 40)), (81, (0, 0, 10)), (84, (6, 0, -6)), (86, (12, 0, 4)),
            (87, (4, 0, -36)), (88, (4, 0, 40)), (89, (4, 0, -38)), (90, (4, 0, 32)), (91, (6, 8, 4)),
            (93, (2, 0, -16)),
            (96, (-8, 0, -22)), (100, (16, 0, -10)), (103, (12, 0, -8)), (105, (24, 0, -10)), (106, (20, 0, -6)),
            (108, (-6, 0, 46)), (112, (-4, 0, 44)), (113, (-4, 0, 44)), (116, (6, 0, 10)), (119, (-8, 0, 30)),
            (121, (0, 0, 26)), (122, (0, 0, 26)), (123, (6, 0, -6)), (126, (26, 0, -6)), (130, (0, 0, -26)),
            (133, (4, 0, -22)), (134, (4, 0, -22)), (137, (14, 0, -28)), (143, (12, 0, 30)), (145, (12, 0, 30)),
            (148, (0, 0, 24)), (151, (-4, 0, -20)), (154, (-6, 0, 0))),
    manos={
        -1: ((1, "e", _apoyo_i), (12, "e", _apoyo_i), (17, "c", OREJA), (24, "c", OREJA), (25, "e", _apoyo_i),
             (36, "e", _apoyo_i), (38, "c", RECIBE), (40, "e", _esquina_postal), (49, "e", _esquina_postal),
             (53, "c", SIGUE_I), (58, "c", SIGUE_I), (59, "e", _apoyo_i), (81, "e", _apoyo_i), (83, "e", _sobre_caja),
             (87, "e", _sobre_caja), (90, "c", PALMA), (92, "c", PALMA), (93, "e", _apoyo_i), (96, "e", _apoyo_i),
             (98, "c", RECIBE), (100, "e", _esquina_ficha), (122, "e", _esquina_ficha), (123, "e", _en_sello),
             (134, "e", _en_sello), (137, "e", _apoyo_i), (146, "e", _apoyo_i), (149, "c", CAE_I), (156, "c", CAE_I)),
        1: ((1, "e", _apoyo_d), (24, "e", _apoyo_d), (25, "e", en_mango), (92, "e", en_mango), (93, "e", _apoyo_d),
            (103, "e", _apoyo_d), (106, "e", contrapeso), (113, "e", contrapeso), (116, "c", SENALA),
            (122, "c", SENALA), (123, "e", _apoyo_d), (146, "e", _apoyo_d), (149, "c", CAE_D), (156, "c", CAE_D)),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for lado in (-1, 1):
        for f in range(1, FIN + 1):
            a, b = EMPLEADO.tramo_mano(lado, f)
            if a[1:] == b[1:] and a[1] == "e":
                falta = hypot(*resta(EMPLEADO.a_la_escena(EMPLEADO.mano(lado, f), f), a[2](f)))
                estira = EMPLEADO.brazo(lado, f)[1][2]
                if falta > 0.02 or estira > 1.7:
                    salida.append(f"pose {f}, lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


GLOBO = (-2.18, -0.5, 1.84)  # punta del rabillo del bocadillo


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        mostrador=(0.0, FRENTE - 0.03, S + 0.25),
        portatil=en_tapa(-0.3, 0.62, 0.03),
        servidor=en_servidor((0.25, -0.38, 0.3)),
        llama=alza(GLOBO, 0.48, -0.06, 0.6),
        postal=en_postal((-0.2, -0.03, 0.18), 46),
        candado=en_caja((0.0, -0.28, 0.22), 69),
        pide=(PIVOTE[0] + 0.1, PIVOTE[1] - 0.04, PIVOTE[2] + 0.5),
        cruza=alza(next(p for p in NUDOS if p[0] > -1.3), 0, -0.25, 0.05),
        foco=(0.05, -0.7, 1.95),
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


def talla(ob, valor, accion):
    """Escala igual en los tres ejes, y oculto fuera de su acción."""
    a, b = ACCIONES[accion]
    graba(ob, "scale", lambda f: (max(HIDE, valor(f)) if a <= f <= b else HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def chapa(par, contornos, fondo, color, pos=Z, rot=FRONT, nombre="Chapa", canto=0.012):
    """Pieza plana de un contorno, de pie si no se dice otra cosa; los demás son huecos. El canto crece hacia fuera."""
    datos = D.curves.new(nombre, "CURVE")
    datos.dimensions = "2D"
    datos.fill_mode = "BOTH"
    datos.extrude = fondo / 2 - canto
    datos.bevel_depth = canto
    datos.bevel_resolution = 2
    for contorno in contornos:
        sp = datos.splines.new("POLY")
        sp.points.add(len(contorno) - 1)
        for p, (x, y) in zip(sp.points, contorno):
            p.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    datos.materials.append(material(color))
    return link(nombre, datos, par, pos, rot)


def marco(x, z, ancho, alto):
    return [(x - ancho / 2, z - alto / 2), (x + ancho / 2, z - alto / 2), (x + ancho / 2, z + alto / 2),
            (x - ancho / 2, z + alto / 2)]


def redondo(x, z, ancho, alto, r):
    """Contorno de un rectángulo de esquinas redondas, en sentido contrario al reloj desde abajo a la izquierda."""
    salida = []
    for sx, sz, a0 in ((-1, -1, 180), (1, -1, 270), (1, 1, 0), (-1, 1, 90)):
        cx, cz = x + sx * (ancho / 2 - r), z + sz * (alto / 2 - r)
        salida += [(cx + r * cos(deg(a0 + 15 * i)), cz + r * sin(deg(a0 + 15 * i))) for i in range(7)]
    return salida


def hacer_sala(escena):
    """Suelo de baldosa, pared verde agua con arco, zócalo, dos casilleros con cartas y reloj de péndulo."""
    cyl(escena, (0, 0, S - 0.006), 2.84, 0.012, CREMA, 0.004, n=112)
    ring(escena, (0, 0, S + 0.002), 2.5, 0.012, AGUA_3)
    for i in range(-2, 3):  # cenefa de rombos delante del mostrador
        box(escena, (i * 0.5, -1.62 + 0.012 * i * i, S + 0.004), (0.22, 0.22, 0.014), AGUA if i % 2 else AGUA_2, 0.004,
            (0, 0, deg(45)))
    y = 1.86
    arco = [(0.74 * cos(pi * i / 24), 2.6 + 0.74 * sin(pi * i / 24)) for i in range(25)]
    chapa(escena, [[(-1.95, 0.0), (1.95, 0.0), (1.95, 2.55), (0.74, 2.55)] + arco + [(-0.74, 2.55), (-1.95, 2.55)]],
          0.16, AGUA, (0, y, S), nombre="Pared", canto=0.02)
    box(escena, (0, y - 0.1, S + 0.42), (3.8, 0.06, 0.82), NOGAL, 0.015)
    box(escena, (0, y - 0.125, S + 0.85), (3.86, 0.1, 0.05), NOGAL_2, 0.014)
    for s in (-1, 1):
        box(escena, (s * 1.38, y - 0.02, S + 2.6), (1.26, 0.26, 0.09), CREMA, 0.025)
        cyl(escena, (s * 1.84, y, S + 2.69), 0.06, 0.1, brass(), 0.012, n=24)
        ball(escena, (s * 1.84, y, S + 2.79), 0.085, brass(), n=24)
    ring(escena, (0, y - 0.03, S + 2.6), 0.77, 0.052, CREMA, a0=0, a1=pi, rot=FRONT)
    cyl(escena, (0, y, S + 3.42), 0.07, 0.1, brass(), 0.012, n=24)
    ball(escena, (0, y, S + 3.52), 0.09, brass(), n=24)
    for s in (-1, 1):  # casilleros: una plancha con huecos, su fondo oscuro y las cartas
        g = group("Casillero", escena, (s * 1.24, y - 0.15, S + 1.72))
        box(g, (0, 0.055, 0), (1.16, 0.03, 1.16), AGUA_3, 0.006)
        huecos = [marco(-0.405 + 0.27 * i, -0.38 + 0.38 * j, 0.22, 0.31) for i in range(4) for j in range(3)]
        chapa(g, [marco(0, 0, 1.2, 1.22)] + huecos, 0.11, CREMA, nombre="Rejilla", canto=0.01)
        for i, j, alto, color in ((0, 0, 0.2, MARFIL), (1, 0, 0.14, KRAFT), (3, 0, 0.22, MARFIL), (0, 1, 0.15, AGUA_2),
                                  (2, 1, 0.21, MARFIL), (1, 2, 0.2, MARFIL)):
            i = i if s > 0 else 3 - i
            box(g, (-0.405 + 0.27 * i, 0.015, -0.525 + 0.38 * j + alto / 2), (0.16, 0.035, alto), color, 0.005,
                (0, deg(5 * (-1) ** (i + j)), 0))
    r = (0, y - 0.13, S + 2.62)
    cyl(escena, r, 0.44, 0.1, NOGAL, 0.025, FRONT, n=64)
    cyl(escena, alza(r, 0, -0.04), 0.37, 0.05, PORCELANA, 0.012, FRONT, n=64)
    ring(escena, alza(r, 0, -0.065), 0.37, 0.024, brass(), rot=FRONT)
    for x, z in ((0.3, 0), (-0.3, 0), (0, 0.3), (0, -0.3)):
        ball(escena, alza(r, x, -0.066, z), 0.026, CARA, n=12)
    for largo, a, d in ((0.2, 52.0, 0.072), (0.27, -62.0, 0.086)):
        box(escena, alza(r, largo / 2 * sin(deg(a)), -d, largo / 2 * cos(deg(a))), (0.034, 0.012, largo), CARA, 0.005,
            (0, deg(a), 0))
    cyl(escena, alza(r, 0, -0.085), 0.034, 0.04, brass(), 0.008, FRONT, n=20)
    p = group("Péndulo", escena, (0, y - 0.15, S + 2.2))
    cyl(p, (0, 0, -0.17), 0.014, 0.36, brass(), 0.004, n=12)
    cyl(p, (0, 0, -0.4), 0.11, 0.04, brass(), 0.012, FRONT, n=40)
    ronda = temblor((1, 10), (12, 22), (25, 34), (36, 46), (47, 57), (59, 69), (70, 79), (81, 91), (93, 102),
                    (103, 112), (113, 121), (123, 132), (134, 144), (146, 155))
    graba(p, GIRO, lambda f: (0, deg(30 * ronda(f)), 0))


def hacer_mostrador(escena):
    """Mostrador turquesa con tapa de nogal y un hueco corrido por el que cabe el tubo; detrás, la tarima."""
    m = group("Mostrador", escena, (0, (FRENTE + FONDO_M) / 2, S))
    fondo = FONDO_M - FRENTE
    box(m, (0, 0.01, 0.05), (1.7, fondo - 0.08, 0.1), CARA, 0.015)
    box(m, (0, 0, 0.255), (1.8, fondo, 0.35), TURQUESA, 0.025)
    for i in (-1, 0, 1):
        box(m, (i * 0.57, -fondo / 2 - 0.004, 0.255), (0.49, 0.03, 0.22), TURQUESA_2, 0.01)
        cyl(m, (i * 0.57, -fondo / 2 - 0.035, 0.255), 0.035, 0.04, brass(), 0.01, FRONT, n=24)
    box(m, (0, -fondo / 2 + 0.005, 0.434), (1.78, 0.035, 0.02), brass(), 0.006)
    box(m, (0, fondo / 2 - 0.02, 0.75), (1.74, 0.03, 0.66), TURQUESA_3, 0.006)
    for s in (-1, 1):  # las dos columnas del frente
        box(m, (s * 0.86, -fondo / 2 + 0.036, 0.75), (0.07, 0.066, 0.66), TURQUESA, 0.014)
        for z in (0.475, 1.03):
            box(m, (s * 0.86, -fondo / 2 + 0.036, z), (0.084, 0.08, 0.035), brass(), 0.008)
    box(m, (0, 0, 1.105), (1.8, fondo, 0.08), TURQUESA, 0.02)
    box(m, (0, -fondo / 2 - 0.006, 1.105), (1.7, 0.02, 0.03), brass(), 0.006)
    box(m, (0, 0, 1.17), (1.92, fondo + 0.05, 0.06), NOGAL, 0.018)
    box(escena, (0.3, 0.09, S + TARIMA / 2), (1.3, 0.8, TARIMA - 0.004), KRAFT, 0.02)
    box(escena, (0.3, 0.09, S + TARIMA - 0.06), (1.34, 0.84, 0.05), NOGAL_2, 0.014)
    for i in (0, 1):  # escalones
        box(escena, (1.06 + 0.2 * i, 0.14, S + 0.26 - 0.13 * i), (0.22, 0.56 - 0.01 * i, 0.52 - 0.26 * i), KRAFT_2,
            0.018)


def hacer_portatil(escena):
    """Pupitre de nogal y portátil grande. Devuelve el conjunto que bota y la tapa."""
    m = group("Pupitre", escena, (*MESA, S), (0, 0, deg(GIRO_P)))
    box(m, (0, 0, ALTO_MESA - 0.03), (1.24, 0.76, 0.06), NOGAL, 0.018)
    box(m, (0, 0.02, ALTO_MESA - 0.13), (1.1, 0.62, 0.15), NOGAL_2, 0.014)
    cyl(m, (0, -0.305, ALTO_MESA - 0.13), 0.028, 0.04, brass(), 0.008, FRONT, n=20)
    for x in (-0.52, 0.52):
        for y in (-0.28, 0.3):
            cyl(m, (x, y, 0.19), 0.032, 0.38, NOGAL, 0.008, n=24, top=0.048)
            cyl(m, (x, y, 0.025), 0.04, 0.045, brass(), 0.01, n=24)
    p = group("Portátil", m, (0, 0, ALTO_MESA + 0.004))
    box(p, (0, 0, 0.032), (1.1, 0.64, 0.056), ACERO, 0.02)
    box(p, (0, 0.07, 0.064), (0.94, 0.27, 0.014), NIEBLA, 0.003)
    teclas = [marco(-0.42 + k * 0.105, 0.07 + (j - 1) * 0.09, 0.08, 0.062) for j in range(3) for k in range(9)]
    chapa(p, [marco(0, 0.07, 0.95, 0.28)] + teclas, 0.016, CARA, (0, 0, 0.072), Z, "Teclado", 0.004)
    box(p, (0, -0.2, 0.062), (0.3, 0.14, 0.008), ACERO_2, 0.003)
    cyl(p, (0, 0.3, 0.064), 0.026, 0.9, ACERO_2, 0.008, EJE_X, n=20)
    t = group("Tapa", p, (0, 0.3, 0.064))
    box(t, (0, 0.016, ALTO_TAPA / 2), (1.1, 0.036, ALTO_TAPA - 0.02), ACERO, 0.016)
    box(t, (0, -0.006, ALTO_TAPA / 2 + 0.005), (1.0, 0.014, ALTO_TAPA - 0.12), lit(TINTA, 0.5), 0.005)
    box(t, (0, -0.016, 0.63), (0.92, 0.01, 0.06), lit(CIAN, 0.6), 0.003)  # una ventana con dos bloques
    box(t, (-0.24, -0.016, 0.4), (0.42, 0.01, 0.3), NIEBLA, 0.003)
    for i, largo in enumerate((0.4, 0.3, 0.36)):
        box(t, (0.05 + largo / 2, -0.016, 0.52 - i * 0.1), (largo, 0.01, 0.05), NIEBLA, 0.003)
    box(t, (0, -0.016, 0.16), (0.9, 0.01, 0.06), AGUA, 0.003)
    return p, t


def hacer_candado(par, pos, k=1.0, rot=Z):
    """Candado cian que cuelga de su arco: el origen está en lo alto del arco."""
    g = group("Candado", par, pos, rot)
    ring(g, (0, 0, -0.13 * k), 0.1 * k, 0.03 * k, brass(rims), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        cyl(g, (s * 0.1 * k, 0, -0.16 * k), 0.03 * k, 0.09 * k, brass(rims), 0.006, n=20)
    box(g, (0, 0, -0.33 * k), (0.36 * k, 0.13 * k, 0.28 * k), lit(CIAN, 0.55), 0.035)
    cyl(g, (0, -0.066 * k, -0.3 * k), 0.042 * k, 0.02, CARA, 0.005, FRONT, n=24)
    box(g, (0, -0.064 * k, -0.365 * k), (0.034 * k, 0.02, 0.1 * k), CARA, 0.005)
    return g


def hacer_servidor(escena):
    """Servidor alto con banda violeta: toldo, ranura, repisa, boca redonda, mástil y piloto."""
    g = group("Servidor", escena, (*SERVIDOR, S), (0, 0, deg(GIRO_S)))
    box(g, (0, 0.01, 0.035), (0.84, 0.6, 0.07), CARA, 0.016)
    box(g, (0, 0, 0.95), (0.95, 0.7, 1.78), PORCELANA, 0.05)
    box(g, (0, 0, 0.27), (0.97, 0.72, 0.26), VIOLETA, 0.03)
    for i in range(5):
        box(g, (-0.3 + i * 0.11, -0.362, 0.27), (0.06, 0.016, 0.15), VIOLETA_2, 0.005)
    box(g, (0, 0, 1.865), (1.0, 0.75, 0.07), VIOLETA, 0.025)
    for i in (-1, 0, 1):  # tres bandejas de equipo; el tubo se enchufa en la del medio
        box(g, (0, -0.352, BOCA_S + 0.2 * i), (0.78, 0.03, 0.17), CARA, 0.012)
        for x, color in ((0.24, lit(CIAN, 1.2)), (0.32, lit(VIOLETA, 1.2))):
            cyl(g, (x, -0.366, BOCA_S + 0.2 * i), 0.026, 0.02, color, 0.005, FRONT, n=18)
    box(g, (0, -0.42, REPISA - 0.025), (0.62, 0.16, 0.05), brass(), 0.014)
    for s in (-1, 1):
        box(g, (s * 0.24, -0.39, REPISA - 0.1), (0.04, 0.1, 0.11), brass(), 0.01)
    box(g, (0, -0.352, RANURA), (0.74, 0.03, 0.17), brass(), 0.014)
    box(g, (0, -0.362, RANURA), (0.62, 0.03, 0.08), ink, 0.008)
    for i in range(6):  # toldo de listas
        box(g, (-0.325 + 0.13 * i, -0.475, RANURA + 0.187), (0.126, 0.27, 0.03), VIOLETA if i % 2 == 0 else CREMA, 0.01,
            (deg(20), 0, 0))
        cyl(g, (-0.325 + 0.13 * i, -0.6, RANURA + 0.135), 0.062, 0.022, VIOLETA if i % 2 == 0 else CREMA, 0.006, FRONT,
            n=24)
    x, y, z = MASTIL
    cyl(g, (x, y, 1.92), 0.075, 0.05, brass(rims), 0.012, n=28)
    cyl(g, (x, y, (1.9 + z) / 2), 0.026, z - 1.9, brass(), 0.006, n=20)
    ball(g, (x, y, z), 0.06, brass(), n=20)
    cyl(g, (0.24, 0.04, 1.93), 0.17, 0.07, brass(), 0.018, n=36)
    for nombre, color, r in (("Piloto apagado", "#6e8f8a", 0.13), ("Piloto menta", lit(mint, 1.7), 0.15)):
        luz = group(nombre, g, (0.24, 0.04, 1.965))
        cyl(luz, (0, 0, 0.055), r, 0.11, color, 0.01, n=36)
        ball(luz, (0, 0, 0.1), (r, r, 0.13), color, n=28)
        visible(luz, (1, 118) if nombre == "Piloto apagado" else (119, FIN))
    return g


def hacer_lupa(escena):
    """Lupa de latón sin cristal opaco, para que se vea lo que lee."""
    g = group("Lupa", escena)
    ring(g, Z, R_LUPA, 0.032, brass())
    ring(g, (0, 0, 0.012), R_LUPA - 0.04, 0.012, PORCELANA)
    ring(g, Z, R_LUPA - 0.08, 0.01, PORCELANA, a0=0.6 * pi, a1=0.95 * pi)
    m = group("Mango", g)
    cyl(m, (R_LUPA + 0.055, 0, 0), 0.028, 0.09, brass(), 0.008, EJE_X, n=20)
    cyl(m, (R_LUPA + 0.235, 0, 0), 0.034, 0.29, NOGAL_2, 0.014, EJE_X, n=24)
    graba(g, "location", LENTE)
    graba(g, GIRO, lambda f: (deg(VUELCO(f)), 0, 0))
    graba(m, GIRO, lambda f: (0, 0, deg(MANGO_G(f))))


def hacer_barrera(escena):
    """Barrera de latón sobre la encimera: pie, eje, brazo con franjas y contrapeso."""
    x, y, z = PIVOTE
    cyl(escena, (x, y, TAPA_Z + 0.012), 0.062, 0.024, brass(rims), 0.008, n=32)
    cyl(escena, (x, y, (TAPA_Z + z) / 2), 0.032, z - TAPA_Z, brass(), 0.006, n=24)
    g = group("Barrera", escena, PIVOTE)
    cyl(g, Z, 0.066, 0.1, TURQUESA, 0.014, FRONT, n=32)
    cyl(g, (0, -0.055, 0), 0.03, 0.03, brass(), 0.008, FRONT, n=20)
    box(g, (0.29, 0, 0), (0.94, 0.05, 0.085), brass(), 0.016)
    for i in range(3):
        box(g, (0.24 + 0.17 * i, 0, 0), (0.07, 0.058, 0.093), CREMA, 0.01)
    ball(g, (0.77, 0, 0), 0.062, TURQUESA, n=24)
    cyl(g, (-0.19, 0, 0), 0.088, 0.085, TURQUESA_2, 0.02, FRONT, n=36)
    graba(g, GIRO, lambda f: (0, -deg(barrera(f)), 0))


def hacer_empleado(escena):
    """El empleado del proxy: chaleco turquesa, camisa crema, visera y brazos largos."""
    g = EMPLEADO
    raiz = group("Empleado", escena)
    c = group("Cuerpo", raiz, Z, Z, K)
    for s in (-1, 1):
        cyl(c, (s * 0.12, 0, 0.26), 0.095, 0.46, CARA, 0.04, top=0.115)
        box(c, (s * 0.12, -0.04, 0.045), (0.18, 0.28, 0.09), ink, 0.035)
    t = group("Tronco", c)
    cyl(t, (0, 0, 0.21), 0.235, 0.5, TURQUESA, 0.08, top=0.225)
    cyl(t, (0, 0, 0.0), 0.243, 0.06, TURQUESA_3, 0.014)
    box(t, (0, -0.222, 0.33), (0.13, 0.04, 0.2), CREMA, 0.015)
    for z in (0.08, 0.17):
        ball(t, (0, -0.238, z), 0.021, brass(), n=14)
    for s in (-1, 1):
        box(t, (s * 0.12, -0.21, 0.1), (0.11, 0.03, 0.08), TURQUESA_2, 0.012, (0, 0, deg(28 * s)))
    box(t, (0, 0.232, 0.17), (0.2, 0.025, 0.04), brass(), 0.008)  # trabilla de la espalda
    cyl(t, (0, 0, 0.445), 0.13, 0.07, CREMA, 0.02)
    cyl(t, (0, 0, 0.49), 0.085, 0.09, PIEL)
    for s in (-1, 1):
        b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2] - CADERA))
        ball(b, Z, 0.108, CREMA)
        cyl(b, (0, 0, -0.24), 0.072, 0.48, CREMA, 0.02, top=0.1)
        cyl(b, (0, 0, -0.2), 0.095, 0.035, TURQUESA, 0.008)
        cyl(b, (0, 0, -0.47), 0.08, 0.05, TURQUESA_2, 0.012)
        ball(b, (0, 0, -BRAZO), 0.082, PIEL)
        graba(b, GIRO, lambda f, s=s: g.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: g.brazo(s, f)[1])
    n = group("Cabeza", t, (0, 0, 0.5))
    ball(n, (0, 0, 0.16), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.2), (0.213, 0.18, 0.205), PELO)
    cyl(n, (0, 0.022, 0.235), 0.218, 0.05, TURQUESA_2, 0.012)
    box(n, (0, -0.235, 0.235), (0.3, 0.17, 0.022), TURQUESA, 0.01, (deg(12), 0, 0))
    ball(n, (0, -0.192, 0.12), (0.03, 0.028, 0.034), PIEL, n=14)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.178, 0.165), (0.021, 0.013, 0.029), ink, n=14)
        ball(n, (s * 0.2, 0.0, 0.14), (0.03, 0.045, 0.055), PIEL, n=14)
    graba(raiz, "location", lambda f: (*g.cuerpo(f), g.suelo(f)))
    graba(c, GIRO, lambda f: (0, 0, deg(g.rumbo(f))))
    graba(t, "location", lambda f: (0, 0, CADERA - g.tronco(f)[2]))
    graba(t, GIRO, lambda f: (deg(g.tronco(f)[0]), deg(g.tronco(f)[1]), 0))
    graba(n, GIRO, lambda f: tuple(deg(v) for v in g.cabeza(f)))


def hacer_clienta(escena):
    """Una clienta de lila que espera detrás, entre el portátil y el mostrador: mira y da saltitos."""
    sitio = (-1.3, 0.62)
    g = group("Clienta", escena, (*sitio, S), (0, 0, deg(-8)))
    c = group("Cuerpo de la clienta", g, Z, Z, 0.76)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.24), 0.08, 0.44, NIEBLA, 0.035, top=0.09)
        box(c, (s * 0.1, -0.04, 0.045), (0.15, 0.25, 0.09), NOGAL_2, 0.035)
        cyl(c, (s * 0.235, -0.05, 0.69), 0.062, 0.36, LILA, 0.025, (deg(-16), deg(-9 * s), 0))
        ball(c, (s * 0.262, -0.105, 0.5), 0.066, PIEL_2, n=16)
    cyl(c, (0, 0, 0.66), 0.24, 0.5, LILA, 0.07, top=0.175)
    box(c, (0, -0.2, 0.68), (0.03, 0.035, 0.32), LILA_2, 0.008, (deg(-7), 0, 0))
    cyl(c, (0, 0, 0.94), 0.075, 0.1, PIEL_2)
    n = group("Cabeza de la clienta", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.16), (0.195, 0.185, 0.205), PIEL_2)
    ball(n, (0, 0.05, 0.2), (0.21, 0.18, 0.2), COBRE)
    ball(n, (0, 0.17, 0.3), 0.095, COBRE, n=18)
    for s in (-1, 1):
        ball(n, (s * 0.072, -0.174, 0.15), (0.02, 0.013, 0.028), ink, n=14)
    salto = pista((1, 0.0), (4, 0.0), (6, 0.1), (8, 0.0), (28, 0.0), (30, 0.09), (32, 0.0), (53, 0.0), (55, 0.1),
                  (57, 0.0),
                  (61, 0.0), (63, 0.09), (65, 0.0), (94, 0.0), (96, 0.09), (98, 0.0), (117, 0.0), (119, 0.1),
                  (121, 0.0),
                  (127, 0.0), (129, 0.1), (131, 0.0))
    mira = pista((1, 0.0), (5, -42.0), (11, -42.0), (17, -24.0), (21, 12.0), (24, 12.0), (25, -10.0), (29, -40.0),
                 (36, -40.0), (40, 34.0), (50, 34.0), (54, 52.0), (58, 52.0), (59, -10.0), (62, -40.0), (67, 34.0),
                 (71, -34.0), (77, 48.0), (80, 48.0), (84, 30.0), (92, 30.0), (93, -12.0), (96, -40.0), (100, 34.0),
                 (113, 34.0), (119, 52.0), (122, 52.0), (123, 32.0), (133, 32.0), (135, -36.0), (143, 44.0),
                 (146, 44.0),
                 (148, -30.0), (153, 40.0))
    alto = pista((1, 4.0), (70, 4.0), (73, -18.0), (79, -18.0), (81, 4.0))
    graba(g, "location", lambda f: (*sitio, S + salto(f)))
    graba(n, GIRO, lambda f: (deg(alto(f)), 0, deg(mira(f))))


def hacer_contexto(escena):
    """Una planta alta a la derecha; delante, los paquetes y el cordón de la cola."""
    viento = temblor((4, 11), (16, 22), (28, 34), (40, 46), (54, 57), (62, 69), (76, 79), (86, 91), (98, 102),
                     (109, 112),
                     (118, 121), (126, 132), (138, 144), (150, 155))
    m = group("Maceta", escena, (1.38, 0.98, S))
    cyl(m, (0, 0, 0.17), 0.17, 0.34, TURQUESA_2, 0.025, n=40, top=0.22)
    ring(m, (0, 0, 0.335), 0.215, 0.02, brass())
    cyl(m, (0, 0, 0.335), 0.2, 0.02, NOGAL_2, 0.005, n=32)
    h = group("Hojas", m, (0, 0, 0.33))
    for i in range(7):
        a = i * 2.4
        alto = 0.42 + 0.075 * i
        b = ball(h, (0.1 * cos(a), 0.1 * sin(a), alto * 0.55), (0.11, 0.045, alto * 0.62), HOJA if i % 2 else HOJA_2,
                 "Hoja")
        b.rotation_euler = (deg(-13 * sin(a)), deg(13 * cos(a)), a)
    graba(h, GIRO, lambda f: (0, deg(9 * viento(f)), 0))
    p = group("Paquetes", escena, (-0.86, -2.24, S), (0, 0, deg(-14)))
    for x, z, a, b, c, giro in ((0, 0.12, 0.62, 0.42, 0.24, 0), (0.05, 0.329, 0.38, 0.3, 0.16, 20)):
        q = group("Paquete", p, (x, 0, z + 0.004), (0, 0, deg(giro)))
        box(q, Z, (a, b, c), KRAFT, 0.018)
        box(q, Z, (0.045, b + 0.012, c + 0.01), TURQUESA, 0.006)
        box(q, Z, (a + 0.012, 0.045, c + 0.004), TURQUESA, 0.006)
    graba(p, GIRO, lambda f: (0, 0, deg(-14 + 6 * viento(f))))
    postes = ((0.62, -2.3), (1.3, -2.06), (1.92, -1.66))
    for x, y in postes:
        cyl(escena, (x, y, S + 0.018), 0.1, 0.034, brass(rims), 0.01, n=32)
        cyl(escena, (x, y, S + 0.2), 0.022, 0.36, brass(), 0.005, n=18)
        ball(escena, (x, y, S + 0.4), 0.044, brass(), n=18)
    for (x0, y0), (x1, y1) in zip(postes, postes[1:]):
        d, rumbo = hypot(x1 - x0, y1 - y0), atan2(y1 - y0, x1 - x0)
        q = group("Cordón", escena, (x0, y0, S + 0.35), (0, 0, rumbo))
        line(q, [(d * i / 8, 0, -0.56 * (i / 8) * (1 - i / 8)) for i in range(9)], 0.022, TURQUESA, soft=True)
        graba(q, GIRO, lambda f, r=rumbo: (deg(20 * viento(f)), 0, r))


# Lo que viaja ----------------------------------------------------------------------------------------


def hacer_bocadillo(escena, giro):
    """Bocadillo vacío que sale del portátil."""
    g = group("Bocadillo", escena, GLOBO)
    d = group("De cara", g, Z, (0, 0, deg(giro)))
    r = redondo(0.48, 0.6, 1.0, 0.6, 0.16)
    fuera = r[:7] + [(0.2, 0.3), (0.0, 0.0), (0.42, 0.3)] + r[7:]  # el rabillo sale del canto de abajo
    chapa(d, [fuera], 0.09, MARFIL, nombre="Bocadillo", canto=0.02)
    line(d, [(x, 0.0, z) for x, z in fuera], 0.032, CIAN, "Filo del bocadillo", closed=True)
    talla(g, pista((12, 0.0), (13, 0.1), (17, 1.14), (19, 0.95), (21, 1.0)), "llama")
    meneo = temblor((17, 22))
    graba(g, GIRO, lambda f: (0, deg(7 * meneo(f)), 0))


def lamina(escena, nombre, ancho, alto, color, canto):
    """Lámina de pie que mira a -y, con un canto de color que asoma alrededor."""
    g = group(nombre, escena)
    box(g, (0, 0.006, 0), (ancho, 0.022, alto), canto, 0.008)
    box(g, (0, 0, 0), (ancho - 0.035, 0.04, alto - 0.035), color, 0.012)
    return g


def hacer_postal(escena):
    """La postal abierta: cuatro renglones gruesos que cualquiera lee, y un sello."""
    g = lamina(escena, "Postal", 0.9, 0.6, MARFIL, CIAN)
    box(g, (0.33, -0.022, 0.18), (0.14, 0.016, 0.16), VIOLETA, 0.005)
    for i, largo in enumerate((0.56, 0.76, 0.76, 0.5)):
        r = group("Renglón", g, (-0.38, -0.021, 0.19 - 0.125 * i))
        box(r, (largo / 2, 0, 0), (largo, 0.018, 0.06), TINTA, 0.006)
        graba(r, "scale", lambda f, i=i: (renglon(i, f), 1, 1))
    graba(g, "location", POSTAL)
    graba(g, GIRO, lambda f: (deg(POSTAL_V(f)), deg(POSTAL_L(f)), deg(POSTAL_R(f))))
    talla(g, POSTAL_K, "postal")


def hacer_caja(escena):
    """La caja de acero: aristas, remaches y un candado cian en el frente."""
    g = group("Caja de acero", escena)
    box(g, (0, 0, 0.215), (0.68, 0.4, 0.42), ACERO, 0.02)
    box(g, (0, 0, 0.455), (0.71, 0.43, 0.085), ACERO_2, 0.02)
    box(g, (0, 0, 0.03), (0.712, 0.432, 0.06), ACERO_2, 0.016)
    for s in (-1, 1):
        box(g, (s * 0.24, 0, 0.25), (0.06, 0.42, 0.38), ACERO_2, 0.01)
        for z in (0.12, 0.35):
            ball(g, (s * 0.24, -0.212, z), 0.02, brass(rims), n=12)
            ball(g, (s * 0.341, -0.1, z), 0.02, brass(rims), n=12)
    box(g, (0, -0.222, 0.4), (0.1, 0.02, 0.13), brass(), 0.006)
    hacer_candado(g, (0, -0.262, 0.41), 0.8)
    graba(g, "location", CAJA)
    graba(g, GIRO, lambda f: (0, 0, deg(CAJA_R(f))))
    a, b = ACCIONES["candado"]
    graba(g, "scale", lambda f: (CAJA_K(f), CAJA_K(f), CAJA_K(f) * CAJA_H(f)) if a <= f <= b else (HIDE,) * 3)


def hacer_hilo(escena, tapa):
    """Hilo cian por encima del empleado, a trozos que aparecen en orden, con un candado en cada extremo."""
    for i, (p, q) in enumerate(zip(NUDOS_H, NUDOS_H[1:])):
        d = resta(q, p)
        g = cyl(escena, medio(p, q), 0.046, round(hypot(*d) + 0.03, 2), lit(CIAN, 0.8), 0.014, eje(d), "Trozo de hilo",
                20)
        talla(g, brota(69.6 + 0.3 * i, 1.7), "candado")
    for par, pos, rumbo, a, meneo in ((tapa, (0, -0.1, ALTO_TAPA + 0.03), 0.0, 71, temblor((72, 79))),
                                      (escena, alza(B_HILO, -0.03, -0.11, 0.03), deg(-12), 75, temblor((76, 79)))):
        g = hacer_candado(par, pos, 1.05, (0, 0, rumbo))
        talla(g, brota(a, 1.3), "candado")
        graba(g, GIRO, lambda f, m=meneo, r=rumbo: (0, deg(26 * m(f)), r))


def hacer_ficha(escena):
    """La ficha de encargo: violeta, con dos cuentas gruesas, el servidor y el puerto."""
    g = lamina(escena, "Ficha de encargo", 0.7, F_ALTO, VIOLETA, CIAN)
    box(g, (0, -0.022, -0.02), (0.58, 0.014, 0.26), VIOLETA_2, 0.005)
    ball(g, (-0.13, -0.04, -0.02), 0.11, MARFIL, n=28)
    ball(g, (0.15, -0.04, -0.02), 0.085, brass(), n=28)
    box(g, (0, -0.024, 0.165), (0.5, 0.012, 0.036), MARFIL, 0.004)
    graba(g, "location", FICHA)
    graba(g, GIRO, lambda f: (deg(FICHA_V(f)), 0, deg(FICHA_R(f))))
    talla(g, FICHA_K, "pide")


def hacer_tablas(escena):
    """Seis tablas con sus largueros, que se abren una sobre otra."""
    for i, (p, q) in enumerate(zip(NUDOS_T, NUDOS_T[1:])):
        d = resta(q, p)
        largo = hypot(*d)
        pend, rumbo = -asin(d[2] / largo), atan2(d[1], d[0])
        g = group("Tabla", escena, p)
        box(g, (largo / 2, 0, 0), (round(largo - 0.05, 3), 0.35, 0.045), KRAFT if i % 2 else NOGAL, 0.012)
        box(g, (largo / 2, 0, -0.034), (round(largo - 0.03, 3), 0.2, 0.036), brass(), 0.008)
        graba(g, GIRO, lambda f, i=i, v=pend, r=rumbo: (0, v + deg(tabla(i, f)), r))
        visible(g, (113 + i, FIN))


def hacer_sello(escena, giro):
    """El sello de mano y el disco menta que salta al golpearlo."""
    g = group("Sello", escena)
    cyl(g, (0, 0, 0.03), 0.16, 0.06, brass(), 0.014, n=40)
    cyl(g, (0, 0, 0.1), 0.12, 0.09, TURQUESA_2, 0.016, n=36)
    cyl(g, (0, 0, 0.21), 0.04, 0.16, NOGAL, 0.01, n=24)
    ball(g, (0, 0, 0.31), 0.065, NOGAL_2, n=24)
    graba(g, "location", SELLO)
    visible(g, ACCIONES["cruza"])
    d = group("Disco menta", escena)
    c = group("De cara", d, Z, (0, 0, deg(giro)))
    cyl(c, Z, R_DISCO, 0.1, lit(mint, 0.8), 0.024, FRONT, n=64)
    ring(c, (0, -0.046, 0), R_DISCO - 0.05, 0.014, PORCELANA, rot=FRONT)
    line(c, [(-0.12, -0.062, 0.0), (-0.03, -0.062, -0.1), (0.14, -0.062, 0.11)], 0.03, PORCELANA)
    graba(d, "location", DISCO)
    vuelta = pista((126, -80.0), (130, 8.0), (132, 0.0))
    graba(d, GIRO, lambda f: (0, deg(vuelta(f)), 0))
    talla(d, DISCO_K, "cruza")


def hacer_tubo(escena):
    """El tubo cian, anillo a anillo, con sus collarines, y los tres bultos que lo recorren."""
    for i, (p, q) in enumerate(zip(NUDOS, NUDOS[1:])):
        d = resta(q, p)
        g = group("Anillo del tubo", escena, medio(p, q), eje(d))
        cyl(g, Z, 0.24, round(hypot(*d) + 0.05, 2), CIAN_2, 0.02, n=40)
        if abs(p[0]) > 1:  # en las curvas, una bola cierra el codo entre dos anillos
            ball(g, (0, 0, -hypot(*d) / 2), 0.238, CIAN_2, n=32)
        cyl(g, (0, 0, -hypot(*d) / 2 + 0.03), 0.262, 0.05, brass() if i % 2 == 0 else PORCELANA, 0.014, n=40)
        talla(g, brota(133.7 + 0.45 * i, 1.08 if abs(medio(p, q)[0]) < 1.05 else 1.25), "cruza")
    for sale in BULTOS:
        g = group("Bulto", escena)
        ball(g, Z, (0.292, 0.292, 0.36), lit("#63dcea", 0.35), n=36)
        graba(g, "location", lambda f, s=sale: bulto(s, f)[0])
        graba(g, GIRO, lambda f, s=sale: bulto(s, f)[1])
        talla(g, lambda f, s=sale: bulto(s, f)[2] if s <= f < s + TARDA else 0.0, "cruza")


# Montaje ---------------------------------------------------------------------------------------------


def anima_portatil(escena):
    """El portátil bota y se abre en `llama`; después se encoge cada vez que suelta algo."""
    p, t = hacer_portatil(escena)
    alto = pista((1, 0.0), (2, 0.0), (5, 0.34), (7, 0.0))
    graba(p, "location", lambda f: (0, 0, ALTO_MESA + 0.004 + alto(f)))
    ladeo = pista((2, 0.0), (4, -11.0), (6, 5.0), (7, 0.0))
    graba(p, GIRO, lambda f: (0, deg(ladeo(f)), 0))
    k = pista((1, 1.0), (2, 0.72), (4, 1.12), (6, 1.0), (7, 0.8), (8, 1.08), (9, 1.0), (12, 1.0), (13, 0.84),
              (15, 1.06),
              (16, 1.0), *recibe(25, 0.2), (36, 1.0), (37, 0.9), (38, 1.05), (39, 1.0), *recibe(59, 0.2), (63, 1.0),
              (64, 0.88), (65, 1.06), (66, 1.0), *recibe(93, 0.2), (96, 1.0), (97, 0.9), (98, 1.05), (99, 1.0))
    graba(p, "scale", lambda f: (1, 1, k(f)))
    abre = pista((1, 89.0), (3, 89.0), (7, -32.0), (9, ABIERTA + 5), (10, ABIERTA))
    graba(t, GIRO, lambda f: (deg(abre(f)), 0, 0))
    return t


def anima_servidor(escena):
    """El servidor se aplasta y se recompone, sin despegarse del suelo, cada vez que le llega algo."""
    k = pista((55, 1.0), (56, 0.9), (57, 1.0), *recibe(75, 0.09), *recibe(118, 0.09), *recibe(141, 0.09),
              *recibe(151, 0.09))
    graba(hacer_servidor(escena), "scale", lambda f: (1.5 - 0.5 * k(f), 1.5 - 0.5 * k(f), k(f)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_sala(escena)
    hacer_mostrador(escena)
    tapa = anima_portatil(escena)
    anima_servidor(escena)
    hacer_clienta(escena)
    hacer_contexto(escena)
    hacer_barrera(escena)
    hacer_empleado(escena)
    hacer_lupa(escena)
    hacer_bocadillo(escena, giro)
    hacer_postal(escena)
    hacer_caja(escena)
    hacer_hilo(escena, tapa)
    hacer_ficha(escena)
    hacer_tablas(escena)
    hacer_sello(escena, giro)
    hacer_tubo(escena)
    return dict(ACCIONES)
