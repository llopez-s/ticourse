"""La cajonera del directorio: buscar una ficha en dos cajones enormes, el de la sede y el de las oficinas.

Un mueble ancho de nogal con dos cajones uno al lado del otro: a la izquierda, de frente celeste, la sede; a la derecha,
de frente calabaza, las oficinas. Encima, cuatro cajoncitos y un gancho de latón; en lo alto, una lupa gigante que
recorre un carril. Los cajones salen y se vuelcan hacia delante, para que se vea lo que hay dentro. Alrededor, un
taburete, una planta y una caja con fichas. No hay letras ni cifras.

- `busca`: la placa violeta salta del taburete al gancho; la lupa va hasta el celeste; el cajón se abre y sube la ficha
  rosa con su cadena de cuatro eslabones.
- `atajo`: una cadena remendada con cuerda cae sobre el celeste, que se abre vacío, con un aspa coral. En el calabaza,
  entreabierto, asoma una ficha crema que se balancea.
- `muda`: la ficha crema salta del celeste al calabaza y los dos se cierran. La lupa mira en el celeste, duda, sigue
  hasta el calabaza y la encuentra; piloto menta.
- `inventado`: llega una ficha gris sin cara; ningún cajón la tiene. Se dibuja un contorno coral de trazos y la lupa se
  descuelga, desorientada.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  busca       1 la placa salta al gancho (8) y se mece                                          reposo 12
             13 la lupa recorre el carril y se inclina sobre el celeste                         reposo 23-24
             25 se abre el celeste y sube la ficha rosa con su cadena                           reposo 35-36
  atajo      37 la lupa mira arriba; cae la cadena remendada (golpea en 43)                     reposo 47
             48 el celeste se abre, vacío; salta el aspa coral                                  reposo 58-59
             60 el calabaza se entreabre y asoma la ficha crema, que se balancea                reposo 68-70
  muda       71 la ficha crema salta al calabaza (77) y se guarda                               reposo 81-82
             83 se cierran los dos (87); la lupa mira en el celeste y duda                      reposo 93-94
             95 la lupa sigue; el calabaza se abre, enseña la ficha y luce el piloto (103)      reposo 104-106
  inventado 107 la ficha gris salta al taburete (115)                                           reposo 117
            118 la lupa pasa por los dos cajones, que se abren un poco                          reposo 127
            128 se dibuja el contorno (128-133); la lupa se descuelga                           reposo 136-138

La escena está girada `ESC` grados: la cámara ve el mueble desde su izquierda, casi de frente.
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import golpe, suave, valores_cae, valores_lanza, valores_sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.6, -26, 16)
ACCIONES = dict(busca=[1, 36], atajo=[37, 70], muda=[71, 106], inventado=[107, 138])
# La placa en lo alto, la lupa pasada, el cajón y la ficha pasados, la cadena arriba, el celeste volcado, la ficha crema
# en el aire, la duda, el calabaza volcado, la ficha gris en el aire y la lupa descolgada.
EXTREMOS = [6, 20, 31, 33, 39, 53, 75, 89, 101, 112, 131]
# La lupa, sobre el celeste; la placa, colgada; la ficha rosa, arriba; el aspa, la crema y el contorno, a la vista.
LATE_ANCHORS = {"lupa": 23, "placa": 12, "ficha": 35, "busca": 35, "atajo": 58, "muda": 104, "inventado": 134}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "cajon1": (-1.2624, 0.7303, 1.45),  # frente celeste, arriba a la izquierda, cerrado (1-25, 37-48, 87-119)
    "cajon2": (1.436, 0.2545, 1.45),  # frente calabaza, arriba a la derecha, cerrado (1-60, 87-97, 107-123)
    "lupa": (-0.8351, 0.274, 2.9668),  # la lente, inclinada sobre el celeste (23-36, 55-70, 92-95)
    "placa": (0.066, 0.3742, 1.98),  # la placa violeta, colgada (12-138)
    "ficha": (-1.2663, 0.1319, 1.96),  # la ficha rosa, arriba (35-36)
    "busca": (-0.4785, -0.007, 1.9),  # el final de su cadena (35-36)
    "atajo": (-0.8776, 0.0329, 1.86),  # el aspa, sobre el celeste vacío (58-70)
    "muda": (0.8412, -0.2397, 1.96),  # la ficha crema, en el calabaza (104-106)
    "inventado": (-0.8568, 0.1511, 2.23),  # el contorno coral, sobre el celeste (134-138)
    "foco": (0.0955, 0.5416, 1.55),  # centro del mueble
}

S = 0.365  # suelo: la alfombra oliva, sobre la tapa de la peana
FIN = ACCIONES["inventado"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -10  # giro de la escena en el mundo; la cámara queda 16 grados a su izquierda

OLIVA, OLIVA_2 = "#75793a", "#8d9150"
NOGAL, NOGAL_2, NOGAL_3 = "#7a4a2c", "#94603b", "#4f2e1a"
CALABAZA, CALABAZA_2 = "#d9803a", "#e79a5a"
CELESTE_2 = "#8cc0ee"
FIELTRO = "#2c2119"
VIOLETA, VIOLETA_2 = "#7a62c9", "#9a86dc"
ROSA, CREMA, GRIS = "#e79ab0", "#e6d3a6", "#8f979e"
MARFIL = "#f6ecd2"
CASTANA, PIEL = "#5a3425", "#e0a67c"
CUERDA, CUERDA_2 = "#cfa66a", "#a87f49"
MENTA = "#18c79c"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"

# Mueble: plano del frente, fondo, centro de cada cajón y altura de su bisagra, en el canto de abajo.
FRENTE, FONDO = 0.55, 1.7
X1, X2 = -0.87, 0.87
PIV = 0.58
CW, CH, CD, CB = 1.62, 1.06, 0.85, 0.72  # cajón: ancho y alto del frente, fondo y alto de la cuba
TIRA, VUELCA = 0.8, 28.0
FICHA_Y = 0.16  # las fichas, medido desde el frente del cajón
TALLA = 1.15
ALTO, BAJO = 0.9, 0.06  # bandeja elevadora, arriba y guardada
HOLGURA = 0.12  # lo que sube la bandeja guardada cuando la cuba está volcada
# Lupa: el eje del carril y el centro de la lente medido desde el carro.
CARRIL = (0.4, 2.62)
LENTE, RADIO = (-0.79, -0.14, 0.42), 0.5
SOBRE_1, SOBRE_2, CENTRO = X1 - LENTE[0], X2 - LENTE[0], -LENTE[0]  # posición del carro con la lente en cada sitio
GANCHO = (0.0, 0.42, 2.3)
TABURETE = (-2.25, -0.75, 0.5)
CLAVO = (0.64, 0.92)  # los dos clavos del frente de cada cajón, donde se engancha la cadena remendada
CONTORNO = (X1, 0.0, 2.1)  # donde tendría que asomar la ficha
CAJONCITOS = (-1.395, -0.685, 0.685, 1.395)


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def mezcla(a, b, t):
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


def temblores(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)] como función de la pose."""
    valores = {}
    for a, b, g in tramos:
        for f, v in valores_sacude(a, b, g):
            valores[f] = valores.get(f, 0.0) + v
    return lambda f: valores.get(f, 0.0)


# Apertura de cada cajón: 0, cerrado; 0,5, fuera; 1, fuera y volcado.
ABRE_1 = pista((1, 0.0), (25, 0.0), (31, 1.06), (33, 1.0), (36, 1.0),
               (37, 0.0), (43, 0.0), (44, 0.08), (46, 0.0), (48, 0.0), (53, 1.06), (55, 1.0), (70, 1.0),
               (71, 1.0), (72, 1.0), (74, 0.95), (76, 1.0), (83, 1.0), (87, 0.0), (88, 0.07), (90, 0.0), (106, 0.0),
               (107, 0.0), (119, 0.0), (122, 0.66), (124, 0.6), (138, 0.6))
ABRE_2 = pista((1, 0.0), (60, 0.0), (63, 0.56), (65, 0.5), (70, 0.5),
               (71, 1.0), (77, 1.0), (78, 1.08), (80, 1.0), (83, 1.0), (87, 0.0), (88, 0.07), (90, 0.0), (97, 0.0),
               (101, 1.06), (103, 1.0), (106, 1.0),
               (107, 0.0), (123, 0.0), (126, 0.66), (127, 0.6), (138, 0.6))
# Altura de la bandeja elevadora de cada cajón.
SUBE_1 = pista((1, BAJO), (28, BAJO), (33, 0.97), (35, ALTO), (36, ALTO), (37, BAJO), (70, BAJO),
               (71, ALTO), (72, 0.8), (73, 0.97), (77, BAJO), (138, BAJO))
SUBE_2 = pista((1, BAJO), (61, BAJO), (65, 0.86), (67, 0.8), (70, 0.8), (71, ALTO), (77, ALTO), (78, 0.78),
               (81, BAJO), (98, BAJO), (102, 0.97), (104, ALTO), (106, ALTO), (107, BAJO), (138, BAJO))
# El carro de la lupa, su reverencia (hacia la cámara) y cuánto se descuelga la lente.
CARRO = pista((1, SOBRE_2), (13, SOBRE_2), (14, SOBRE_2 + 0.05), (20, SOBRE_1 - 0.07), (22, SOBRE_1), (36, SOBRE_1),
              (37, CENTRO), (48, CENTRO), (49, CENTRO + 0.06), (53, SOBRE_1 - 0.05), (55, SOBRE_1), (70, SOBRE_1),
              (71, CENTRO), (83, CENTRO), (84, CENTRO + 0.05), (87, SOBRE_1 - 0.05), (88, SOBRE_1),
              (90, SOBRE_1 + 0.16), (92, SOBRE_1), (95, SOBRE_1), (96, SOBRE_1 - 0.06), (100, SOBRE_2 + 0.05),
              (102, SOBRE_2), (106, SOBRE_2),
              (107, CENTRO), (118, CENTRO), (121, SOBRE_1), (122, SOBRE_1), (126, SOBRE_2), (128, SOBRE_2),
              (132, CENTRO + 0.2), (134, CENTRO + 0.26), (138, CENTRO + 0.26))
MIRA = pista((1, 0.0), (13, 0.0), (17, -6.0), (20, -4.0), (23, 20.0), (25, 20.0), (29, 8.0), (34, 24.0), (36, 24.0),
             (37, 0.0), (40, -8.0), (43, 16.0), (46, 6.0), (48, 6.0), (55, 24.0), (60, 24.0), (62, 4.0), (66, 20.0),
             (70, 20.0),
             (71, 0.0), (74, -8.0), (78, 14.0), (81, 0.0), (83, 0.0), (88, 22.0), (95, 22.0), (98, 0.0), (102, 24.0),
             (106, 24.0),
             (107, 0.0), (112, -7.0), (116, 10.0), (118, 10.0), (121, 20.0), (122, 20.0), (124, 2.0), (127, 20.0),
             (128, 20.0), (131, 4.0), (138, 4.0))
CUELGA = pista((1, 0.0), (88, 0.0), (89, -15.0), (90, -3.0), (91, -12.0), (93, 0.0), (106, 0.0), (107, 0.0),
               (128, 0.0), (131, -34.0), (133, -18.0), (135, -29.0), (136, -27.0), (138, -27.0))
# Los saltos: la placa al gancho, la ficha crema de cajón a cajón y la gris al taburete.
SALTA_PLACA, SALTA_CREMA, SALTA_GRIS = (3, 8), (73, 77), (110, 115)
CAE_CADENA = (39, 45)
TOCA = golpe(*CAE_CADENA)


def tira(a):
    """Cuánto sale el cajón."""
    return TIRA * min(1.0, a / 0.7)


def vuelca(a):
    """Cuánto se vuelca su cuba, en grados."""
    return VUELCA * max(0.0, 2 * a - 1)


def bandeja(cual, f):
    """Altura de la bandeja elevadora, medida desde la bisagra; con la cuba volcada, el fondo la levanta un poco."""
    abre, sube = ((ABRE_1, SUBE_1), (ABRE_2, SUBE_2))[cual]
    return max(sube(f), BAJO + HOLGURA * vuelca(abre(f)) / VUELCA)


def en_cajon(cual, f, dx=0.0, dz=0.0):
    """Un punto sobre la bandeja de un cajón, en la escena."""
    abre = (ABRE_1, ABRE_2)[cual]
    return (X1, X2)[cual] + dx, FRENTE - tira(abre(f)) + FICHA_Y, PIV + bandeja(cual, f) + dz


def en_lente(p, f):
    """Un punto de la cabeza de la lupa (medido desde el carro), en la escena."""
    y, z = gira(p[1:], MIRA(f))
    a = deg(CUELGA(f))
    return CARRO(f) + p[0] * cos(a) + z * sin(a), CARRIL[0] + y, CARRIL[1] - p[0] * sin(a) + z * cos(a)


ASIENTO = (TABURETE[0], TABURETE[1], S + TABURETE[2])
PLACA_0 = suma(ASIENTO, (0.0, 0.0, 0.68))  # apoyada en el taburete; el origen es el agujero de arriba
GRIS_0 = (-1.45, -2.2, S)
_placa = dict(valores_lanza(*SALTA_PLACA, PLACA_0, GANCHO, 0.45))
_crema = dict(valores_lanza(*SALTA_CREMA, en_cajon(0, 73), en_cajon(1, 77), 0.5))
_gris = dict(valores_lanza(*SALTA_GRIS, GRIS_0, ASIENTO, 0.6))


def placa(f):
    return PLACA_0 if f < SALTA_PLACA[0] else _placa.get(f, GANCHO)


def crema(f):
    if ACCIONES["muda"][0] <= f < SALTA_CREMA[0]:
        return en_cajon(0, f)
    return _crema[f] if f in _crema and f < SALTA_CREMA[1] else en_cajon(1, f)


def gris(f):
    return GRIS_0 if f < SALTA_GRIS[0] else _gris.get(f, ASIENTO)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        cajon1=(X1 - 0.5, FRENTE - 0.05, 1.45),
        cajon2=(X2 + 0.5, FRENTE - 0.05, 1.45),
        lupa=en_lente(LENTE, 23),
        placa=(0.0, GANCHO[1] - 0.04, 1.98),
        ficha=en_cajon(0, 35, -0.4, 0.48),
        busca=en_cajon(0, 35, 0.4, 0.42),
        atajo=(X1, -0.12, 1.86),
        muda=en_cajon(1, 104, 0.0, 0.48),
        inventado=(CONTORNO[0], CONTORNO[1], CONTORNO[2] + 0.13),
        foco=(0.0, FRENTE, 1.55),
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


# Piezas ----------------------------------------------------------------------------------------------


def eslabon(par, sitio, largo, ancho, r, color, giro=Z):
    """Eslabón ovalado, alargado en x y de cara a -y."""
    recto, radio = (largo - ancho) / 2, ancho / 2 - r
    coords = []
    for s, desde in ((1, -90), (-1, 90)):
        for i in range(9):
            a = deg(desde + i * 22.5)
            coords.append((s * recto + radio * cos(a), 0, radio * sin(a)))
    e = line(par, coords, r, color, "Eslabón", True)
    e.location, e.rotation_euler = sitio, giro
    return e


def hacer_ficha(par, color, busto, ropa, pelo=None):
    """Ficha de pie con el origen en el centro de su base y una silueta de persona en relieve. Sin `pelo`, sin cara."""
    par = group("Cartón", par, Z, Z, TALLA)
    box(par, (0, 0, 0.35), (0.58, 0.06, 0.7), color, 0.028)
    box(par, (0, -0.03, 0.35), (0.5, 0.012, 0.62), MARFIL, 0.005)
    box(par, (0, -0.036, 0.35), (0.46, 0.012, 0.58), color, 0.005)
    box(par, (0.15, 0, 0.71), (0.18, 0.07, 0.06), brass(), 0.014)
    ball(par, (0, -0.045, 0.17), (0.18, 0.05, 0.13), ropa, n=24)
    ball(par, (0, -0.06, 0.42), (0.115, 0.05, 0.135), busto, n=24)
    if pelo:
        ball(par, (0, -0.05, 0.465), (0.14, 0.045, 0.125), pelo, n=24)
        for s in (-1, 1):
            ball(par, (s * 0.045, -0.105, 0.41), (0.015, 0.01, 0.021), ink, n=10)


def hacer_mueble(escena):
    """El armazón: hueco por dentro, con zócalo, friso, tapa y cantos de latón. Devuelve el piloto encendido."""
    medio, hondo = (FRENTE + FONDO) / 2 + 0.01, FONDO - FRENTE - 0.02
    box(escena, (0, medio + 0.03, S + 0.09), (3.44, hondo - 0.08, 0.18), NOGAL_3, 0.02)
    for x in (-1.6, 0, 1.6):
        box(escena, (x, FRENTE + 0.06, S + 0.06), (0.2, 0.14, 0.12), brass(), 0.02)
    for x in (-1.76, 0, 1.76):
        box(escena, (x, medio, 1.46), (0.08, hondo, 1.86), NOGAL, 0.02)
    box(escena, (0, FONDO - 0.03, 1.46), (3.5, 0.05, 1.86), NOGAL_3, 0.01)
    box(escena, (0, medio, 0.55), (3.6, hondo, 0.05), NOGAL, 0.015)
    box(escena, (0, medio, 1.75), (3.6, hondo, 0.19), NOGAL, 0.02)
    box(escena, (0, medio + 0.2, 2.11), (3.5, hondo - 0.4, 0.52), NOGAL_3, 0.01)
    box(escena, (0, medio - 0.02, 2.44), (3.76, hondo + 0.12, 0.12), NOGAL_2, 0.035)
    box(escena, (0, FRENTE - 0.055, 2.44), (3.7, 0.02, 0.035), brass(), 0.006)
    box(escena, (0, FRENTE + 0.012, 1.67), (3.5, 0.03, 0.018), brass(), 0.005)
    for x in (X1 - 0.64, X2 + 0.64):
        p = group("Piloto", escena, (x, FRENTE + 0.01, 1.755))
        cyl(p, Z, 0.09, 0.05, brass(rims), 0.012, FRONT, n=32)
        ball(p, (0, -0.02, 0), (0.066, 0.035, 0.066), NOGAL_3, n=20)
    luz = group("Piloto encendido", p, (0, -0.03, 0))
    ball(luz, Z, (0.1, 0.06, 0.1), lit(MENTA, 1.7), n=28)
    ring(luz, Z, 0.15, 0.018, lit(mint, 1.3), rot=FRONT)
    return luz


def hacer_cajon(escena, x, claro, color):
    """Cajón grande: guías que salen del mueble, cuba que se vuelca y frente con tarjetero y asa. Devuelve el cajón,
    la cuba y la bandeja elevadora con sus dos varillas."""
    c = group("Cajón", escena, (x, FRENTE, PIV))
    for s in (-1, 1):
        box(c, (s * 0.785, 0.55, 0.05), (0.03, 0.98, 0.07), brass(rims), 0.008)
    cuba = group("Cuba", c)
    box(cuba, (0, -0.01, CH / 2), (CW, 0.07, CH), color, 0.026)
    box(cuba, (0, -0.045, CH / 2), (CW - 0.2, 0.02, CH - 0.2), claro, 0.009)
    box(cuba, (0, -0.052, CH / 2), (CW - 0.28, 0.02, CH - 0.28), color, 0.009)
    box(cuba, (0, 0.44, 0.02), (1.5, CD, 0.035), NOGAL_2, 0.01)
    box(cuba, (0, 0.44, 0.042), (1.44, CD - 0.06, 0.012), FIELTRO, 0.004)
    for s in (-1, 1):
        box(cuba, (s * 0.745, 0.44, CB / 2), (0.035, CD, CB), NOGAL_2, 0.012)
        box(cuba, (s * 0.745, 0.44, CB), (0.05, CD, 0.02), brass(), 0.006)
    box(cuba, (0, CD, CB / 2), (1.5, 0.035, CB), NOGAL_2, 0.012)
    box(cuba, (0, CD - 0.022, CB / 2), (1.42, 0.012, CB - 0.08), FIELTRO, 0.004)
    # Tarjetero con renglones, asa ancha y tornillos.
    box(cuba, (0, -0.07, 0.8), (0.62, 0.03, 0.24), brass(), 0.012)
    box(cuba, (0, -0.083, 0.8), (0.53, 0.02, 0.16), MARFIL, 0.006)
    for z, w in ((0.83, 0.38), (0.77, 0.26)):
        box(cuba, ((w - 0.38) / 2, -0.095, z), (w, 0.01, 0.026), color, 0.004)
    for s in (-1, 1):
        cyl(cuba, (s * 0.5, -0.1, 0.45), 0.04, 0.12, brass(), 0.01, FRONT, n=24)
        cyl(cuba, (s * 0.5, -0.066, 0.45), 0.075, 0.02, brass(rims), 0.006, FRONT, n=28)
        cyl(cuba, (s * CLAVO[0], -0.1, CLAVO[1]), 0.032, 0.14, brass(), 0.008, FRONT, n=18)
    cyl(cuba, (0, -0.16, 0.45), 0.042, 1.16, brass(), 0.014, (0, pi / 2, 0), n=28)
    sube = group("Bandeja", c, (0, FICHA_Y, BAJO))
    box(sube, (0, 0, -0.015), (1.3, 0.15, 0.03), brass(), 0.01)
    varillas = []
    for s in (-1, 1):
        v = group("Varilla", c, (s * 0.46, FICHA_Y, 0.03))
        cyl(v, (0, 0, 0.5), 0.022, 1.0, brass(rims), 0.002, n=14)
        varillas.append(v)
    return c, cuba, sube, varillas


def hacer_cajoncitos(escena):
    """Cuatro cajoncitos con pomo y tarjetero, y el panel con el gancho en el centro."""
    salida = []
    for x in CAJONCITOS:
        g = group("Cajoncito", escena, (x, FRENTE, 2.11))
        box(g, (0, 0.15, 0), (0.58, 0.3, 0.38), NOGAL_3, 0.012)
        box(g, (0, -0.005, 0), (0.67, 0.06, 0.47), NOGAL_2, 0.022)
        box(g, (0, -0.036, 0), (0.55, 0.014, 0.35), NOGAL, 0.006)
        box(g, (0, -0.046, 0.08), (0.3, 0.02, 0.11), brass(), 0.008)
        box(g, (0, -0.056, 0.08), (0.24, 0.014, 0.06), MARFIL, 0.004)
        ball(g, (0, -0.075, -0.08), 0.042, brass(), n=18)
        salida.append(g)
    box(escena, (0, FRENTE + 0.005, 2.11), (0.66, 0.06, 0.5), NOGAL_2, 0.02)
    x, y, z = GANCHO
    cyl(escena, (x, FRENTE - 0.04, z - 0.02), 0.07, 0.03, brass(rims), 0.008, FRONT, n=28)
    line(escena, [(x, FRENTE - 0.03, z - 0.02), (x, y - 0.03, z - 0.03), (x, y - 0.075, z), (x, y - 0.075, z + 0.05)],
         0.018, brass(), soft=True)
    return salida


def hacer_lupa(escena):
    """Carril con sus soportes y la lupa sobre su carro. Devuelve el carro y la cabeza, que gira en su eje."""
    y, z = CARRIL
    cyl(escena, (0, y, z), 0.036, 3.7, brass(), 0.01, (0, pi / 2, 0), n=28)
    for s in (-1, 1):
        box(escena, (s * 1.84, y + 0.1, z - 0.04), (0.07, 0.36, 0.17), brass(rims), 0.02)
        ball(escena, (s * 1.9, y, z), 0.062, brass(), n=20)
    carro = group("Carro", escena, (SOBRE_2, y, z))
    box(carro, Z, (0.2, 0.17, 0.17), NOGAL_2, 0.035)
    for s in (-1, 1):
        cyl(carro, (s * 0.055, 0.0, 0.09), 0.04, 0.19, brass(), 0.008, FRONT, n=20)
    cabeza = group("Cabeza", carro)
    lx, ly, lz = LENTE
    largo = (lx * lx + lz * lz) ** 0.5
    cyl(cabeza, (0, ly / 2, 0), 0.045, 0.2, brass(), 0.01, FRONT, n=24)
    mango = group("Mango", cabeza, (0, ly, 0), (0, deg(-62), 0))
    cyl(mango, (0, 0, 0.14), 0.066, 0.42, NOGAL, 0.025, n=28)
    for q in (-0.05, 0.31):
        cyl(mango, (0, 0, q), 0.075, 0.05, brass(), 0.012, n=28)
    cyl(mango, (0, 0, largo - RADIO - 0.02), 0.045, 0.14, brass(), 0.01, n=20)
    aro = group("Lente", cabeza, LENTE)
    cyl(aro, (0, 0.012, 0), RADIO - 0.01, 0.022, "#a9d9ee", 0.006, FRONT, n=64)
    ring(aro, Z, RADIO, 0.048, brass(), rot=FRONT)
    ring(aro, (0, -0.02, 0), RADIO - 0.06, 0.012, brass(rims), rot=FRONT)
    for a, b in ((105, 165), (178, 192)):  # brillos
        ring(aro, (0, -0.012, 0), RADIO - 0.14, 0.018, PORCELANA, a0=deg(a), a1=deg(b), rot=FRONT)
    return carro, cabeza


def hacer_placa(escena):
    """La cuenta de consulta: placa violeta con una lupa de latón. El origen es el agujero por el que cuelga."""
    g = group("Placa", escena)
    ring(g, Z, 0.05, 0.016, brass(), rot=FRONT)
    box(g, (0, 0, -0.36), (0.56, 0.05, 0.62), VIOLETA, 0.024)
    box(g, (0, -0.024, -0.36), (0.48, 0.014, 0.54), VIOLETA_2, 0.006)
    box(g, (0, -0.03, -0.36), (0.44, 0.014, 0.5), VIOLETA, 0.006)
    ring(g, (-0.04, -0.05, -0.31), 0.12, 0.026, brass(), rot=FRONT)
    m = group("Manguito", g, (0.048, -0.05, -0.398), (0, deg(135), 0))
    cyl(m, (0, 0, 0.1), 0.03, 0.17, brass(), 0.01, n=18)
    return g


def hacer_camino(par):
    """El camino: cuatro eslabones de acero celeste que salen de la ficha hacia la derecha."""
    for i in range(4):
        eslabon(par, (i * 0.175, 0, 0.05 * (i - 1.5) ** 2 - 0.1), 0.3, 0.24, 0.034, brass((CELESTE_2, NIEBLA)[i % 2]),
                (deg(34 if i % 2 else -34), deg(10 * (1.5 - i)), 0))


def hacer_remendada(par):
    """La cadena hecha a mano: cuatro eslabones dispares, en guirnalda, atados con vueltas de cuerda."""
    eslabones = ((CUERDA_2, 0.38, 0.22, -26), (GRIS, 0.42, 0.26, 30), (MARFIL, 0.36, 0.24, -22),
                 (NOGAL_2, 0.4, 0.2, 28))
    for i, (color, largo, ancho, ladeo) in enumerate(eslabones):
        eslabon(par, ((i - 1.5) * 0.29, 0, 0.06 * (i - 1.5) ** 2 - 0.2), largo, ancho, 0.04, color,
                (deg(ladeo), deg(14 * (1.5 - i)), 0))
    for i in range(3):  # remiendos
        r = group("Remiendo", par, ((i - 1) * 0.29, -0.01, 0.06 * (i - 1) ** 2 - 0.185), (0, deg(8 * (1 - i)), 0))
        for q in (-0.045, 0.0, 0.045):
            ring(r, (q, 0, 0), 0.074, 0.026, CUERDA, rot=(0, pi / 2, 0))
        line(r, [(0.0, -0.07, -0.05), (0.03, -0.09, -0.13), (-0.01, -0.09, -0.2)], 0.018, CUERDA, soft=True)
    for s in (-1, 1):  # lazos de cuerda en los clavos
        ring(par, (s * 0.52, 0.01, 0.0), 0.075, 0.022, CUERDA, rot=(0, deg(90 - 20 * s), 0))
        ring(par, (s * 0.56, 0.01, 0.0), 0.075, 0.022, CUERDA_2, rot=(0, deg(90 - 20 * s), 0))


def hacer_aspa(par, talla):
    """La respuesta «no»: disco claro con un aspa coral de brazos gruesos, de cara a -y."""
    cyl(par, (0, 0.06, 0), talla * 0.6, 0.05, PORCELANA, 0.016, FRONT, n=48)
    ring(par, (0, 0.04, 0), talla * 0.59, 0.022, lit(coral, 1.0), rot=FRONT)
    for a in (45, -45):
        box(par, (0, 0.012 if a > 0 else 0, 0), (talla, 0.09, talla * 0.24), lit(coral, 1.0), 0.03, (0, deg(a), 0))


def trazos(par):
    """Contorno de una ficha que no existe: marco y silueta de trazos coral, en el orden en que se dibujan."""
    color, salida = lit(coral, 1.25), []
    ancho, alto = 0.78, 1.0
    for lado in range(4):
        n, largo = (4, ancho) if lado % 2 == 0 else (5, alto)
        paso = largo / n
        for i in range(n):
            t = (i + 0.5) * paso
            x, z, giro = ((t - ancho / 2, alto / 2, 0), (ancho / 2, alto / 2 - t, 90), (ancho / 2 - t, -alto / 2, 0),
                          (-ancho / 2, t - alto / 2, 90))[lado]
            salida.append(box(par, (x, 0, z), (paso * 0.62, 0.05, 0.055), color, 0.014, (0, deg(giro), 0), "Trazo"))
    for i in range(7):  # cabeza
        a = 90 - i * 360 / 7
        p = (0.15 * cos(deg(a)), 0, 0.13 + 0.16 * sin(deg(a)))
        salida.append(box(par, p, (0.085, 0.045, 0.045), color, 0.012, (0, deg(90 - a), 0), "Trazo"))
    for a in (160, 125, 90, 55, 20):  # hombros
        p = (0.25 * cos(deg(a)), 0, -0.36 + 0.22 * sin(deg(a)))
        salida.append(box(par, p, (0.09, 0.045, 0.045), color, 0.012, (0, deg(90 - a), 0), "Trazo"))
    return salida


def hacer_contexto(escena):
    """Taburete, planta y caja de fichas. Devuelve lo que se mueve: el taburete, la mata y las fichas de la caja."""
    x, y, alto = TABURETE
    t = group("Taburete", escena, (x, y, S))
    cyl(t, (0, 0, alto - 0.035), 0.36, 0.07, NOGAL_2, 0.024, n=48)
    ring(t, (0, 0, alto - 0.035), 0.362, 0.012, brass())
    for a in (45, 135, 225, 315):
        c, s = cos(deg(a)), sin(deg(a))
        cyl(t, (0.24 * c, 0.24 * s, (alto - 0.07) / 2), 0.03, alto - 0.07, NOGAL_3, 0.008, n=16, top=0.038)
    ring(t, (0, 0, 0.17), 0.235, 0.016, brass(rims))
    m = group("Planta", escena, (2.3, 0.35, S))
    cyl(m, (0, 0, 0.19), 0.18, 0.38, PORCELANA, 0.03, top=0.24)
    ring(m, (0, 0, 0.3), 0.226, 0.014, brass())
    cyl(m, (0, 0, 0.375), 0.2, 0.02, NOGAL_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.38))
    for i, (giro, incl, tallo) in enumerate(((10, 8, 1.2), (75, 20, 0.95), (150, 16, 1.0), (225, 18, 0.75),
                                             (290, 20, 0.85), (30, 34, 0.55))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, tallo * 0.45), 0.014, tallo * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, tallo), (0.035, 0.11, 0.22), HOJA if i % 2 else HOJA_2, n=16)
    b = group("Caja", escena, (2.12, -0.95, S), (0, 0, deg(-24)))
    box(b, (0, 0, 0.13), (0.62, 0.42, 0.26), NOGAL_2, 0.03)
    box(b, (0, 0, 0.262), (0.54, 0.34, 0.012), FIELTRO, 0.004)
    for s in (-1, 1):
        box(b, (0, s * 0.2, 0.25), (0.64, 0.03, 0.03), brass(), 0.008)
    fichas = group("Fichas", b, (0, 0, 0.2))
    for i, color in enumerate((OLIVA_2, NIEBLA, MARFIL, CELESTE, CREMA)):
        box(fichas, (-0.02 + 0.02 * (i % 2), 0.12 - i * 0.06, 0.12), (0.46, 0.022, 0.24), color, 0.008,
            (deg(-8), 0, 0))
        box(fichas, (-0.14 + i * 0.07, 0.10 - i * 0.06, 0.255), (0.1, 0.022, 0.05), color, 0.006, (deg(-8), 0, 0))
    return t, mata, fichas


# Montaje ---------------------------------------------------------------------------------------------


def anima_cajones(escena):
    """Los dos cajones y sus bandejas. Devuelve la cuba y la bandeja del celeste."""
    salida = []
    lados = (X1, CELESTE_2, CELESTE, ABRE_1), (X2, CALABAZA_2, CALABAZA, ABRE_2)
    for i, (x, claro, color, abre) in enumerate(lados):
        c, cuba, sube, varillas = hacer_cajon(escena, x, claro, color)
        graba(c, "location", lambda f, x=x, abre=abre: (x, FRENTE - tira(abre(f)), PIV))
        graba(cuba, "rotation_euler", lambda f, abre=abre: (deg(vuelca(abre(f))), 0, 0))
        graba(sube, "location", lambda f, i=i: (0, FICHA_Y, bandeja(i, f)))
        for v in varillas:
            graba(v, "scale", lambda f, i=i: (1, 1, bandeja(i, f) - 0.03))
        salida.append((cuba, sube))
    return salida[0]


def anima_fichas(escena, giro, sube):
    # La rosa, con su cadena, va sobre la bandeja del celeste.
    rosa = group("Ficha rosa", sube, (-0.4, 0, 0))
    hacer_ficha(rosa, ROSA, PIEL, MARFIL, CASTANA)
    camino = group("Camino", rosa, (0.44, 0.03, 0.5))
    hacer_camino(camino)
    mece = temblores((30, 35, 7))
    graba(camino, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    visible(rosa, (25, 36))
    # La crema cambia de cajón: se mueve en la escena.
    va = group("Ficha crema a la vista", escena)
    c = group("Ficha crema", va)
    hacer_ficha(c, CREMA, "#d9a27a", "#7f9d86", "#6b5338")
    balanceo = temblores((63, 68, 14), (77, 81, 9), (100, 104, 6))
    vuelo = pista((72, 0.0), (74, -16.0), (76, 10.0), (77, 0.0))
    graba(c, "location", crema)
    graba(c, "rotation_euler", lambda f: (0, deg(balanceo(f) + vuelo(f)), 0))
    visible(va, (60, 106))
    # La gris, sin cara: salta al taburete y al final niega.
    vg = group("Ficha gris a la vista", escena)
    g = group("Ficha gris", vg)
    hacer_ficha(g, GRIS, "#6d757c", "#6d757c")
    talla = pista((107, (1, 1, 1)), (109, (1.08, 1.08, 0.84)), (111, (0.96, 0.96, 1.08)), (114, (1, 1, 1)),
                  (115, (1.1, 1.1, 0.82)), (117, (1, 1, 1)))
    niega = temblores((130, 136, 12))
    graba(g, "location", gris)
    graba(g, "scale", talla)
    graba(g, "rotation_euler", lambda f: (0, deg(niega(f)), deg(giro)))
    visible(vg, (107, 138))


def anima_atajo(escena, giro, cuba):
    # La cadena remendada cae sobre el frente del celeste y se queda enganchada en sus clavos.
    ve = group("Cadena a la vista", cuba)
    c = group("Cadena remendada", ve)
    hacer_remendada(group("Remiendos", c, Z, Z, CLAVO[0] / 0.54))
    queda = (0.0, -0.13, CLAVO[1])
    alto = (0.0, -0.05 - FRENTE, 3.2 - PIV)
    sitios, formas = (dict(v) for v in valores_cae(*CAE_CADENA, alto, queda))
    graba(c, "location", lambda f: alto if f < CAE_CADENA[0] else sitios.get(f, queda))
    graba(c, "scale", lambda f: formas.get(f, (1, 1, 1)))
    columpia = temblores((53, 58, 8))
    graba(c, "rotation_euler", lambda f: (0, deg(columpia(f)), 0))
    visible(ve, (CAE_CADENA[0], 70))
    aspa = group("Aspa", escena, Z, (0, 0, deg(giro)))
    hacer_aspa(aspa, 0.78)
    crece = pista((52, HIDE), (55, 1.18), (57, 0.95), (58, 1.0), (70, 1.0))
    sale = pista((52, 1.3), (55, 1.92), (58, 1.86))
    graba(aspa, "scale", lambda f: (crece(f),) * 3 if 53 <= f <= 70 else (HIDE,) * 3)
    graba(aspa, "location", lambda f: (X1, -0.12, sale(f)))


def anima_contorno(escena, giro):
    g = group("Contorno", escena, CONTORNO, (0, 0, deg(giro)))
    marcas = trazos(g)
    for i, t in enumerate(marcas):
        visible(t, (128 + i * 6 // len(marcas), FIN))
    tiembla = temblores((132, 136, 5))
    graba(g, "rotation_euler", lambda f: (0, deg(tiembla(f)), deg(giro)))


def anima_lupa(escena):
    carro, cabeza = hacer_lupa(escena)
    graba(carro, "location", lambda f: (CARRO(f), *CARRIL))
    graba(cabeza, "rotation_euler", lambda f: (deg(MIRA(f)), deg(CUELGA(f)), 0))


def anima_placa(escena, giro):
    p = hacer_placa(escena)
    # Se mece al engancharse, cuando la lupa frena y con cada golpe.
    mece = temblores((8, 12, 15), (19, 23, 6), (TOCA, 47, 8), (87, 91, 9), (123, 127, 5))
    encara = pista((1, giro), (3, giro), (8, 0.0))
    apoya = pista((1, -9.0), (2, -9.0), (3, -14.0), (6, 10.0), (8, 0.0))
    graba(p, "location", placa)
    graba(p, "rotation_euler", lambda f: (deg(apoya(f)), deg(mece(f)), deg(encara(f))))


def anima_contexto(escena):
    # Los cajoncitos responden: a la placa, al portazo y, en `inventado`, se asoman uno tras otro.
    for i, (x, g) in enumerate(zip(CAJONCITOS, hacer_cajoncitos(escena))):
        salta = pista((8, 0.0), (9, 0.1 if i in (1, 2) else 0.04), (11, 0.0), (87, 0.0), (88, 0.2), (91, 0.0),
                      (128 + i, 0.0), (130 + i, 0.24), (133 + i, 0.0))
        graba(g, "location", lambda f, x=x, salta=salta: (x, FRENTE - salta(f), 2.11))
    taburete, mata, fichas = hacer_contexto(escena)
    golpea = temblores((3, 7, 4), (113, 117, 4))
    graba(taburete, "rotation_euler", lambda f: (0, deg(golpea(f)), 0))
    aire = temblores((31, 35, 4), (TOCA, 47, 3), (53, 58, 4), (87, 92, 6), (100, 104, 4), (123, 127, 4))
    graba(mata, "rotation_euler", lambda f: (deg(aire(f)), deg(1.5 * aire(f)), 0))
    graba(fichas, "rotation_euler", lambda f: (deg(1.6 * aire(f)), 0, 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    cyl(parent, (0, 0, 0.35), 2.63, 0.03, OLIVA, 0.01, n=96)
    ring(parent, (0, 0, 0.363), 2.5, 0.012, OLIVA_2)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    giro = cfg.get("angle", CAMERA[2]) - ESC
    visible(hacer_mueble(escena), (103, 106))
    cuba, sube = anima_cajones(escena)
    anima_lupa(escena)
    anima_placa(escena, giro)
    anima_fichas(escena, giro, sube)
    anima_atajo(escena, giro, cuba)
    anima_contorno(escena, giro)
    anima_contexto(escena)
    return dict(ACCIONES)
