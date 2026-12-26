"""La boca del conmutador por dentro: cerrada, solo deja pasar la conversación de identificarse.

Un marco enorme azul noche con filos de latón, de cara a la cámara. Dentro, ocho contactos de latón; delante, entre dos
guías, una compuerta de acero con contrapeso y un candado grande. Debajo queda una trampilla pequeña. Por la izquierda
llega un cable grueso desde un portátil hasta un muelle; por la derecha salen tres cables celestes hacia la red. Hasta
la pose 120 el portátil es el de la visita (grafito y ámbar); en `abre`, el del Consorcio (porcelana, cian y escudo).

- `cierra`: la compuerta cae de golpe, el candado salta a su argolla y se cierra; la red sigue encendida.
- `identifica`: dos fichas cian entran por la trampilla y dos vuelven; la compuerta no se mueve.
- `rebota`: un sobre con una interrogación choca con la compuerta y acaba apoyado en el muelle.
- `amano`: del portátil se cuelga una etiqueta con cuentas; otro sobre choca y rebota igual.
- `abre`: de la red llega un visto menta, el candado cae, la compuerta sube y un pulso cruza hasta la red.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cierra       1 la compuerta sube un poco y cae (golpea en 9); tiembla el marco                 reposo 13-14
              14 el candado salta en arco (llega en 20) y el arco se cierra (23)                 reposo 24-25
              25 se enciende el piloto ámbar y la pantalla pasa a coral                          reposo 27-30
  identifica  31 una ficha entra por la trampilla (dentro en 37) y otra vuelve (41)              reposo 42-43
              43 segunda ficha de ida (47) y segunda de vuelta (52)                              reposo 53-54
              54 la trampilla se queda cerrada y la última ficha se asienta en el portátil       reposo 57-60
  rebota      61 el portátil se encoge y asoma el sobre, que queda sobre el teclado              reposo 69-70
              70 sale volando, choca (76), se enciende el coral, rebota y cae apoyado (83)       reposo 84-85
              85 el piloto coral parpadea y la visita niega con la cabeza                        reposo 87-90
  amano       91 cae la etiqueta (golpea en 97) y se balancea                                    reposo 102-103
             103 asoma otro sobre, choca (109), coral, y cae junto al primero (115)              reposo 116
             116 la etiqueta termina de balancearse                                              reposo 117-120
  abre       121 de la red sale una ficha con un visto y llega al candado (128), que se mece     reposo 132
             132 el arco se abre, el candado cae (138) y la compuerta sube de par en par          reposo 142-143
             143 un pulso cruza de portátil a red (147): piloto, pantalla y red en menta          reposo 147-150
"""

from math import cos, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CELESTE, FRONT, HIDE, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.6, 1.3, 14, 14)
ACCIONES = dict(cierra=[1, 30], identifica=[31, 60], rebota=[61, 90], amano=[91, 120], abre=[121, 150])
# Compuerta en lo alto, candado en el aire, trampilla batida, sobres en vuelo, etiqueta alta, ficha y compuerta pasada.
EXTREMOS = [4, 17, 36, 49, 79, 92, 111, 126, 139]
# La compuerta, echada; el candado, en su argolla; la etiqueta, colgada; los sobres, caídos; la boca, abierta.
LATE_ANCHORS = {"compuerta": 13, "cierra": 13, "candado": 20, "identifica": 34, "rebota": 83, "etiqueta": 97,
                "amano": 115, "abre": 142}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "compuerta": (-0.03, -0.16, 1.71),  # cerrada (13-133)
    "candado": (1.37, -0.42, 1.22),  # en su argolla (20-132)
    "trampilla": (0.42, -0.03, 0.62),  # la portezuela (siempre)
    "etiqueta": (-1.36, -0.07, 0.86),  # colgada (102-120)
    "portatil": (-2.1394, -0.0252, 0.77),  # la pantalla (siempre)
    "red": (2.6, 0.2, 1.35),  # el equipo del medio, donde acaba el pulso
    "cierra": (0.42, -0.16, 0.94),  # canto de abajo de la compuerta, ya apoyada (13-30)
    "identifica": (0.07, -0.62, 0.72),  # por donde pasan las fichas (34-52)
    "rebota": (-0.1, -1.17, 0.595),  # primer sobre, caído (84-120)
    "amano": (0.82, -1.17, 0.595),  # segundo sobre, caído (116-120)
    "abre": (0.42, 0.3, 1.45),  # dentro de la boca, ya abierta (142-150)
    "foco": (0.42, -0.1, 1.98),  # arriba, en el centro de la boca
}

S = 0.35  # suelo: la tapa de la peana
FIN = 150
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
A2, A4, A5 = (ACCIONES[k] for k in ("identifica", "amano", "abre"))

NOCHE, NOCHE_2, NOCHE_3 = "#1d2f63", "#2c4688", "#0f1a3c"
FONDO = "#2a5f8f"
ACERO, ACERO_2, ACERO_3 = "#d3dee6", "#b4c4d0", "#8b9eae"
GRAFITO, GRAFITO_2 = "#3d434e", "#2a2f39"
CREMA, TINTA = "#f6e8c6", "#5b4636"
AMBAR = "#ee9d2e"
GRIS = "#5d7186"
PIEL_T, PELO_T, PIEL_V, PELO_V, TOSTADO = "#be7556", "#332435", "#e0a67c", "#4a4c55", "#c98230"

BX = 0.42  # centro de la boca
SOLERA = 0.86  # donde apoya la compuerta
SUBE = 1.15  # lo que sube al abrirse
GX, GY = 0.98, -0.1  # guías: media separación y plano de la compuerta
MUELLE = 0.45  # alto del muelle de delante
RAIL_Y = -0.98
ARGOLLA = (BX + 0.95, -0.3, 1.72)  # de donde cuelga el candado
BAJO_C = 0.775  # del arco del candado a su base
SUELTO = (BX + 1.36, -0.82, S + BAJO_C)  # el candado, de pie en el suelo
PORT = (-2.0, -0.2)  # portátil
GIRO_P = 12.0
CABLE = [(-1.4, -0.12, 0.45), (-1.08, -0.34, 0.44), (-1.24, -0.88, 0.44), (-0.92, -1.08, 0.44), (-0.72, -0.7, 0.5),
         (-0.5, -0.55, 0.54)]
POSTES = ((2.46, -0.62, 0.42), (2.6, 0.2, 0.9), (2.24, 0.95, 1.36))  # x, y y alto de los tres equipos de la red
SALIDAS = (0.8, 1.25, 1.7)
TRAMPA = 0.62  # alto al que pasan las fichas
SOBRE_H, SOBRE_W = 0.44, 0.64
PINZA = (-1.36, -0.02, 1.28)  # de donde cuelga la etiqueta


# Movimiento, sin Blender -----------------------------------------------------------------------------


def suave(t):
    return (1 - cos(pi * t)) / 2


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t


def pista(*hitos):
    """Función de la pose: pasa por [(pose, valor)], y sale y llega parada en cada punto."""
    def valor(f):
        if f <= hitos[0][0]:
            return hitos[0][1]
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f == f1:
                return b
            if f < f1:
                return a if a == b else mezcla(a, b, suave((f - f0) / (f1 - f0)))
        return hitos[-1][1]
    return valor


def curva(*valores):
    """Une listas [(pose, valor)] de `gestos` en una función de la pose; entre dos, se queda en el último valor."""
    tabla = {f: v for lista in valores for f, v in lista}
    poses = sorted(tabla)
    return lambda f: tabla[max((p for p in poses if p <= f), default=poses[0])]


def sobre_ruta(puntos_, t):
    """Punto de una quebrada suavizada (Catmull-Rom), con t entre 0 y 1."""
    p = [puntos_[0], *puntos_, puntos_[-1]]
    n = len(puntos_) - 1
    i = min(n - 1, int(t * n))
    u = t * n - i
    a, b, c, d = p[i:i + 4]
    return tuple(0.5 * (2 * q + (r - o) * u + (2 * o - 5 * q + 4 * r - s) * u * u + (3 * q - o - 3 * r + s) * u ** 3)
                 for o, q, r, s in zip(a, b, c, d))


def gira(x, y, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return x * c - y * s, x * s + y * c


def en_portatil(x, y, z):
    dx, dy = gira(x, y, GIRO_P)
    return PORT[0] + dx, PORT[1] + dy, S + z


CERRADA, ABIERTA = SOLERA, SOLERA + SUBE
_alza = curva([(1, ABIERTA)], [(2, ABIERTA + 0.03), (3, ABIERTA + 0.07), (4, ABIERTA + 0.08)],
              [(f, CERRADA + (ABIERTA + 0.08 - CERRADA) * (1 - ((f - 4) / 5) ** 2)) for f in range(5, 10)],
              [(10, CERRADA + 0.07), (11, CERRADA + 0.05), (12, CERRADA + 0.01), (13, CERRADA)],
              valores_gesto(134, 142, CERRADA, ABIERTA, previo=0.03, pasa=0.05))
TEMBLOR = curva([(1, 0.0)], valores_sacude(76, 84, 2.6), valores_sacude(109, 116, 2.6))  # grados, hacia dentro


def alza(f):
    """Altura del canto de abajo de la compuerta."""
    return _alza(f)


# El candado: posición de su arco, ladeo y apertura del arco.
CANDADO = curva([(1, SUELTO)], valores_lanza(15, 20, SUELTO, ARGOLLA, 0.42), [(121, ARGOLLA)],
                [(f, mezcla(ARGOLLA, SUELTO, (f - 133) / 5)[:2]
                  + (ARGOLLA[2] + (SUELTO[2] - ARGOLLA[2]) * ((f - 133) / 5) ** 2,)) for f in range(133, 139)])
LADEO = curva([(1, 0.0)], [(15, 0.0), (16, -14.0), (17, -22.0), (18, -16.0), (19, -6.0), (20, 0.0)],
              valores_sacude(20, 25, 9), valores_sacude(76, 84, 7), valores_sacude(109, 116, 7),
              valores_sacude(128, 132, 8), valores_sacude(138, 142, 3))
ARCO = pista((1, 1.0), (20, 1.0), (23, 0.0), (132, 0.0), (134, 1.0), (150, 1.0))  # 1, abierto
APLASTA = curva([(1, (1, 1, 1))], [(15, (1.06, 1.06, 0.88)), (16, (1, 1, 1))],
                [(138, (1.05, 1.05, 0.92)), (139, (0.99, 0.99, 1.02)), (140, (1, 1, 1))])

# Trampilla: grados hacia dentro (+) o hacia fuera (-).
BATE = pista((1, 0), (31, 0), (33, -8), (34, 0), (36, 62), (38, -56), (40, -20), (41, 8), (42, 0), (45, 0), (47, 62),
             (49, -56), (51, 14), (52, -6), (53, 0), (54, 0), (55, 5), (56, -3), (57, 0))

# Fichas de identificación: ida y vuelta por el mismo camino.
IDA = [en_portatil(0.1, -0.42, 0.62), (-1.1, -0.62, 1.02), (-0.35, -0.72, 0.82), (BX, -0.5, TRAMPA),
       (BX, 0.22, TRAMPA)]


def viaje(inicio, fin, ruta=IDA):
    return lambda f: sobre_ruta(ruta, suave(min(1, max(0, (f - inicio) / (fin - inicio)))) ** 0.9)


# Sobres: asoman del portátil, chocan con la compuerta y caen apoyados en la barandilla del muelle.
SALE = en_portatil(0.02, -0.34, 0.09)
CHOCA = (BX - 0.18, GY - 0.14, 1.22)
POSA_1 = (BX - 0.52, -1.27, S + 0.045)
POSA_2 = (BX + 0.4, -1.27, S + 0.045)


def vuelo(asoma, vuela, toca, cae_, posa):
    """(posición del canto de abajo, inclinación hacia atrás, ladeo, tamaño) de un sobre, por poses."""
    sitio = curva([(asoma, SALE)], valores_gesto(asoma, vuela - 2, (*SALE[:2], SALE[2] + 0.1), SALE, 0, 0.0),
                  valores_lanza(vuela, toca, SALE, CHOCA, 0.45), valores_lanza(toca, cae_, CHOCA, posa, 0.4))
    atras = pista((vuela, 0), (toca - 1, -16), (toca, 0), (toca + 3, 40), (cae_, -26), (cae_ + 1, -34))
    lado = pista((vuela - 2, 0), (vuela, 12), (toca - 2, -14), (toca, 0), (toca + 3, 24), (cae_, 6))
    talla = pista((asoma, 0.25), (asoma + 4, 1.08), (asoma + 6, 1.0))
    return sitio, atras, lado, talla


SOBRE_1 = vuelo(64, 71, 76, 83, POSA_1)
SOBRE_2 = vuelo(100, 105, 109, 115, POSA_2)

# Etiqueta puesta a mano: cae a plomo sobre la pinza y se balancea.
CUELGA = curva([(91, (PINZA[0], PINZA[1], 2.95))], [(92, (*PINZA[:2], 3.0)), (93, (*PINZA[:2], 2.97))],
               [(f, (*PINZA[:2], PINZA[2] + 1.69 * (1 - ((f - 93) / 4) ** 2))) for f in range(94, 98)])
MECE = curva([(91, 0.0)], valores_sacude(97, 102, 20), [(103, 0.0)], valores_sacude(105, 117, 24))

# Portátil: cabeceo de todo el equipo y tapa.
CABECEO = pista((1, 0), (25, 0), (26, -5), (27, 0), (31, 0), (32, 5), (34, -5), (36, 0), (41, 0), (42, 4), (43, 0),
                (44, -5), (46, 0), (52, 0), (53, 3), (54, 0), (61, 0), (63, 6), (66, -5), (68, 0), (70, 0), (72, -6),
                (74, 0), (96, 0), (97, 6), (99, -3), (101, 0), (103, 0), (105, -6), (107, 0), (142, 0), (144, -6),
                (146, 0))

# Ficha con el visto, desde el poste del medio hasta el candado, y pulso de lado a lado.
VISTO_A = (POSTES[1][0], POSTES[1][1] - 0.1, S + POSTES[1][2] + 0.45)
VISTO_B = (ARGOLLA[0], ARGOLLA[1] - 0.24, ARGOLLA[2] - 0.52)
VISTO = curva([(121, VISTO_A)], valores_gesto(121, 123, (*VISTO_A[:2], VISTO_A[2] - 0.3), VISTO_A, 0, 0),
              valores_lanza(123, 128, VISTO_A, VISTO_B, 0.4))
CRUZA = [en_portatil(0.3, -0.42, 0.45), (-0.75, -0.7, 0.8), (BX, -0.45, 1.2), (BX + 0.3, 0.3, 1.35),
         (BX + 1.25, 0.45, 1.3), (POSTES[1][0], POSTES[1][1], S + POSTES[1][2] + 0.2)]


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    sitios = dict(
        compuerta=(BX - 0.45, GY - 0.06, CERRADA + 0.85),  # cerrada (13-133)
        candado=(ARGOLLA[0], ARGOLLA[1] - 0.12, ARGOLLA[2] - 0.5),  # en su argolla (20-132)
        trampilla=(BX, -0.03, TRAMPA),  # la portezuela (siempre)
        etiqueta=(PINZA[0], PINZA[1] - 0.05, PINZA[2] - 0.42),  # colgada (102-120)
        portatil=en_portatil(-0.1, 0.2, 0.42),  # la pantalla (siempre)
        red=(POSTES[1][0], POSTES[1][1], S + POSTES[1][2] + 0.1),  # el equipo del medio, donde acaba el pulso
        cierra=(BX, GY - 0.06, CERRADA + 0.08),  # canto de abajo de la compuerta, ya apoyada (13-30)
        identifica=(BX - 0.35, -0.62, TRAMPA + 0.1),  # por donde pasan las fichas (34-52)
        rebota=(POSA_1[0], POSA_1[1] + 0.1, POSA_1[2] + 0.2),  # primer sobre, caído (84-120)
        amano=(POSA_2[0], POSA_2[1] + 0.1, POSA_2[2] + 0.2),  # segundo sobre, caído (116-120)
        abre=(BX, 0.3, 1.45),  # dentro de la boca, ya abierta (142-150)
        foco=(BX, GY, 1.98),  # arriba, en el centro de la boca
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in sitios.items()}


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
    """Solo se ve en los intervalos [(primera, última)]. `ob` no tiene otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


# Piezas ----------------------------------------------------------------------------------------------


def tornillo(par, x, y, z, r=0.045):
    cyl(par, (x, y, z), r, 0.03, brass(), 0.008, FRONT, n=20)
    box(par, (x, y - 0.017, z), (1.3 * r, 0.008, 0.3 * r), ink, 0.002, (0, 0.7, 0))


def hacer_boca(esc):
    """Marco en corte: cara más clara con filo de latón, solera con el hueco de la trampilla y contactos dentro.
    Devuelve el grupo que tiembla con el golpe."""
    g = group("Boca", esc, (BX, 0, S))
    for s in (-1, 1):
        box(g, (s * 1.05, 0.47, 1.025), (0.3, 0.9, 2.05), NOCHE, 0.05)
        box(g, (s * 1.05, 0.012, 1.025), (0.24, 0.04, 1.95), NOCHE_2, 0.015)
        box(g, (s * 0.885, 0.0, 1.1), (0.03, 0.05, 1.1), brass(), 0.01)
    box(g, (0, 0.47, 1.85), (1.84, 0.88, 0.4), NOCHE, 0.05)
    box(g, (0, 0.012, 1.85), (1.8, 0.04, 0.34), NOCHE_2, 0.015)
    box(g, (0, 0.0, 1.655), (1.8, 0.05, 0.03), brass(), 0.01)
    box(g, (0, 0.47, 2.07), (2.44, 0.94, 0.05), brass(), 0.018)
    for x in (-0.7, 0, 0.7):
        box(g, (x, 0.5, 2.1), (0.16, 0.6, 0.02), NOCHE_3, 0.006)
    # Solera, con el hueco de la trampilla en el centro.
    for s in (-1, 1):
        box(g, (s * 0.6, 0.45, 0.255), (0.62, 0.86, 0.51), NOCHE, 0.03)
        box(g, (s * 0.6, 0.01, 0.255), (0.56, 0.04, 0.42), NOCHE_2, 0.015)
        tornillo(g, s * 1.05, -0.012, 0.18)
        tornillo(g, s * 1.05, -0.012, 1.88)
    box(g, (0, 0.45, 0.48), (0.62, 0.86, 0.06), NOCHE, 0.015)
    box(g, (0, 0.45, 0.05), (0.62, 0.86, 0.1), NOCHE, 0.015)
    box(g, (0, 0.5, 0.27), (0.6, 0.04, 0.4), NOCHE_3, 0.01)
    for s in (-1, 1):
        box(g, (s * 0.3, -0.02, 0.27), (0.035, 0.05, 0.4), brass(), 0.01)
    box(g, (0, -0.02, 0.475), (0.63, 0.05, 0.03), brass(), 0.01)
    # Interior iluminado y ocho contactos que bajan del techo.
    box(g, (0, 0.88, 1.08), (1.8, 0.04, 1.16), FONDO, 0.01)
    box(g, (0, 0.84, 0.72), (0.9, 0.05, 0.36), NOCHE_3, 0.02)
    for i in range(8):
        x = -0.63 + i * 0.18
        line(g, [(x, 0.2, 1.66), (x, 0.24, 1.42), (x, 0.5, 1.12), (x, 0.8, 1.0)], 0.034, brass(), soft=True)
        box(g, (x, -0.02, 1.86), (0.085, 0.04, 0.24), brass(), 0.012)
    # Tres salidas en el costado, hacia la red.
    for z in SALIDAS:
        cyl(g, (1.21, 0.45, z), 0.13, 0.05, brass(), 0.012, (0, pi / 2, 0), n=28)
        cyl(g, (1.24, 0.45, z), 0.09, 0.07, CELESTE, 0.015, (0, pi / 2, 0), n=24)
    # Peana de la boca y escuadras: se nota que pesa.
    box(g, (0, 0.44, 0.02), (2.56, 1.02, 0.04), NOCHE_3, 0.012)
    return g


def hacer_guias(esc):
    """Dos guías con cremallera, travesaño con poleas y la argolla del candado."""
    for s in (-1, 1):
        box(esc, (BX + s * GX, GY + 0.01, 1.87), (0.13, 0.16, 3.04), ACERO_3, 0.03)
        box(esc, (BX + s * GX, GY - 0.075, 1.95), (0.05, 0.02, 2.7), NOCHE_3, 0.006)
        for i in range(3):
            box(esc, (BX + s * GX, GY - 0.088, 1.0 + i * 0.95), (0.09, 0.02, 0.06), brass(), 0.008)
        box(esc, (BX + s * GX, GY - 0.02, S + 0.04), (0.24, 0.3, 0.08), brass(), 0.02)
    box(esc, (BX - 0.13, GY + 0.01, 3.41), (2.5, 0.2, 0.09), ACERO_3, 0.03)
    for x in (BX, BX - 1.28):
        cyl(esc, (x, GY - 0.12, 3.42), 0.09, 0.05, brass(), 0.012, FRONT, n=28)
    box(esc, (BX, GY - 0.005, SOLERA - 0.03), (1.82, 0.12, 0.055), brass(), 0.014)
    x, y, z = ARGOLLA
    box(esc, (x, GY - 0.1, z), (0.2, 0.05, 0.26), brass(), 0.02)
    ring(esc, (x, y + 0.08, z - 0.02), 0.075, 0.026, brass(), rot=(0, pi / 2, 0))


def hacer_compuerta(esc):
    """Hoja de acero con marco, nervios, remaches y pestillo. Origen en el canto de abajo."""
    sube = group("Compuerta", esc, (BX, GY, CERRADA))
    g = group("Hoja", sube)
    box(g, (0, 0, 0.6), (1.8, 0.07, 1.2), ACERO, 0.02)
    for z in (0.07, 1.13):
        box(g, (0, -0.045, z), (1.8, 0.04, 0.13), ACERO_2, 0.014)
    for x in (-0.84, 0.84):
        box(g, (x, -0.045, 0.6), (0.12, 0.04, 1.2), ACERO_2, 0.014)
    for z in (0.33, 0.6, 0.87):
        box(g, (0, -0.045, z), (1.5, 0.035, 0.07), ACERO_2, 0.014)
    for x in (-0.62, 0, 0.62):
        for z in (0.07, 1.13):
            ball(g, (x, -0.068, z), 0.028, brass(), n=12)
    box(g, (0, 0, 0.012), (1.76, 0.08, 0.03), ink, 0.008)
    for x in (-0.09, 0.09):
        box(g, (x, 0, 1.2), (0.05, 0.05, 0.06), brass(), 0.012)
    box(g, (0.78, -0.09, ARGOLLA[2] - CERRADA - 0.1), (0.24, 0.03, 0.06), brass(), 0.01)
    return sube, g


def hacer_contrapeso(esc):
    """Dos tramos de cable que se estiran y una pesa de latón que baja cuando la compuerta sube."""
    x = BX - 1.28
    a = group("Cable de la compuerta", esc, (BX, GY - 0.12, 3.34))
    cyl(a, (0, 0, -0.5), 0.016, 1.0, ink, 0.002, n=10)
    b = group("Cable de la pesa", esc, (x, GY - 0.12, 3.34))
    cyl(b, (0, 0, -0.5), 0.016, 1.0, ink, 0.002, n=10)
    line(esc, [(BX, GY - 0.12, 3.5), (x, GY - 0.12, 3.5)], 0.016, ink)
    p = group("Pesa", esc)
    cyl(p, (0, 0, -0.27), 0.15, 0.4, brass(), 0.03, n=36)
    cyl(p, (0, 0, -0.27), 0.156, 0.05, NOCHE_2, 0.01, n=36)
    ring(p, (0, 0, -0.03), 0.05, 0.016, brass(rims), rot=FRONT)
    return a, b, p


def hacer_candado(esc):
    """Candado grande con el origen en lo alto del arco. Devuelve quien lo mueve, quien lo ladea y el arco."""
    va = group("Candado", esc, ARGOLLA)
    g = group("Candado que se mece", va)
    box(g, (0, 0, -0.5), (0.62, 0.24, 0.5), brass("#e0a03c"), 0.07)
    box(g, (0, -0.125, -0.5), (0.5, 0.02, 0.38), brass(), 0.02)
    for z in (-0.3, -0.7):
        box(g, (0, 0, z), (0.64, 0.25, 0.03), NOCHE_2, 0.01)
    cyl(g, (0, -0.14, -0.47), 0.075, 0.02, ink, 0.005, FRONT, n=24)
    box(g, (0, -0.14, -0.56), (0.05, 0.02, 0.15), ink, 0.006)
    arco = group("Arco del candado", g, (-0.18, 0, -0.26))
    ring(arco, (0.18, 0, 0.08), 0.18, 0.05, brass(rims), a0=0, a1=pi, rot=FRONT)
    for x in (0, 0.36):
        cyl(arco, (x, 0, 0.02), 0.05, 0.14, brass(rims), 0.01, n=20)
    return va, g, arco


def hacer_trampilla(esc):
    """Portezuela que bate, colgada de su canto de arriba."""
    g = group("Trampilla", esc, (BX, -0.02, S + 0.455))
    box(g, (0, 0, -0.17), (0.53, 0.035, 0.33), ACERO, 0.012)
    box(g, (0, -0.02, -0.17), (0.41, 0.015, 0.21), ACERO_2, 0.01)
    box(g, (0, -0.035, -0.28), (0.2, 0.03, 0.03), brass(), 0.01)
    for x in (-0.17, 0.17):
        cyl(g, (x, -0.01, 0), 0.022, 0.12, brass(), 0.006, (0, pi / 2, 0), n=14)
    return g


def hacer_muelle(esc):
    """Muelle de entrada, barandilla baja y clavija del cable."""
    box(esc, (BX, -0.55, S + 0.05), (1.86, 0.84, 0.1), NOCHE_2, 0.025)
    box(esc, (BX, -0.55, MUELLE + 0.004), (0.56, 0.8, 0.012), FONDO, 0.004)
    for s in (-1, 1):
        box(esc, (BX + s * 0.3, -0.55, MUELLE + 0.012), (0.03, 0.8, 0.026), brass(), 0.008)
    line(esc, [(BX - 0.9, RAIL_Y, S + 0.29), (BX + 0.9, RAIL_Y, S + 0.29)], 0.022, brass())
    for x in (-0.9, -0.3, 0.3, 0.9):
        cyl(esc, (BX + x, RAIL_Y, S + 0.145), 0.024, 0.29, brass(), 0.006, n=14)
    # Cable grueso y su clavija, con anillos y pestaña.
    line(esc, CABLE, 0.075, "#35518f", soft=True)
    p = group("Clavija", esc, (-0.5, -0.52, S + 0.2), (0, 0, deg(8)))
    box(p, (0.06, 0, 0), (0.34, 0.25, 0.2), PORCELANA, 0.03)
    box(p, (0.1, 0, 0.12), (0.22, 0.09, 0.035), CELESTE, 0.01, (0, deg(-8), 0))
    for k in range(2):
        cyl(p, (-0.14 - k * 0.07, 0, 0), 0.1 - k * 0.006, 0.03, NOCHE_2, 0.008, (0, pi / 2, 0), n=22)
    box(p, (0.21, 0, 0.09), (0.06, 0.2, 0.03), brass(), 0.006)


def hacer_piloto(esc):
    """Piloto de la boca y tira de luz del umbral. Devuelve un grupo por estado."""
    x, y, z = BX - 0.72, -0.05, S + 0.27
    cyl(esc, (x, y + 0.01, z), 0.15, 0.05, brass(), 0.014, FRONT, n=36)
    tira = (BX, GY - 0.085, SOLERA - 0.03)
    estados = {}
    for nombre, color in (("gris", GRIS), ("ambar", lit(amber, 1.7)), ("coral", lit(coral, 1.9)),
                          ("menta", lit(mint, 1.7))):
        g = group("Piloto " + nombre, esc)
        ball(g, (x, y - 0.02, z), (0.112, 0.06, 0.112), color, n=28)
        box(g, tira, (1.72, 0.03, 0.045), color, 0.01)
        estados[nombre] = g
    return estados


def hacer_red(esc):
    """Tres equipos de la red, en escalera, con su cable celeste y su piloto menta. Devuelve los grupos."""
    grupos = []
    for (x, y, h), z in zip(POSTES, SALIDAS):
        g = group("Equipo de la red", esc, (x, y, S))
        box(g, (0, 0, h / 2), (0.44, 0.4, h), PORCELANA, 0.05)
        box(g, (0, 0, h + 0.02), (0.48, 0.44, 0.05), CELESTE, 0.018)
        box(g, (0, -0.205, h - 0.14), (0.32, 0.02, 0.15), NOCHE_3, 0.012)
        box(g, (0, -0.22, h - 0.15), (0.2, 0.015, 0.05), brass(), 0.006)
        cyl(g, (0, 0, h + 0.06), 0.13, 0.05, brass(), 0.014, n=30)
        ball(g, (0, 0, h + 0.1), (0.105, 0.105, 0.1), lit(mint, 1.6), n=24)
        grupos.append(g)
        x0 = BX + 1.27
        line(esc, [(x0, 0.45, S + z), (x0 + 0.24, 0.42, S + z - 0.02), (x - 0.34, y + 0.06, S + h - 0.12),
                   (x - 0.2, y, S + h - 0.14)], 0.045, CELESTE, soft=True)
    return grupos


def hacer_portatil(par, consorcio):
    """Portátil abierto, de cara a -y, con el origen en el suelo. Devuelve un grupo por estado de la pantalla."""
    cuerpo, canto = (PORCELANA, co) if consorcio else (GRAFITO, AMBAR)
    tecla = NOCHE_2 if consorcio else GRAFITO_2
    box(par, (0, 0, 0.05), (1.12, 0.74, 0.08), cuerpo, 0.03)
    box(par, (0, 0, 0.02), (1.14, 0.76, 0.03), canto, 0.012)
    for f in range(3):
        box(par, (0, 0.2 - f * 0.12, 0.096), (0.94 - 0.08 * (f == 2), 0.09, 0.014), tecla, 0.004)
    box(par, (0, -0.24, 0.093), (0.3, 0.16, 0.01), rims if consorcio else GRIS, 0.004)
    for x in (-0.36, 0.36):
        cyl(par, (x, 0.35, 0.1), 0.032, 0.2, brass(rims), 0.008, (0, pi / 2, 0), n=16)
    t = group("Tapa", par, (0, 0.36, 0.1), (deg(-14), 0, 0))
    box(t, (0, 0.012, 0.4), (1.14, 0.05, 0.8), canto, 0.03)
    box(t, (0, -0.018, 0.4), (1.08, 0.03, 0.74), cuerpo, 0.02)
    if consorcio:  # el escudo asoma por el canto de arriba y se repite junto al teclado
        for sitio, giro, k in (((0, 0.055, 0.45), Z, 1.0), ((0.42, -0.24, 0.1), (deg(-90), 0, 0), 0.42)):
            e = group("Escudo", t if k == 1.0 else par, sitio, giro, k)
            box(e, (0, 0, 0.07), (0.3, 0.05, 0.2), co, 0.03)
            box(e, (0, 0, -0.03), (0.212, 0.05, 0.212), co, 0.02, (0, pi / 4, 0))
    estados = {}
    for nombre, color in (("gris", GRIS), ("coral", lit(coral, 0.9)), ("menta", lit(mint, 0.9))):
        g = group("Pantalla " + nombre, t)
        box(g, (0, -0.036, 0.41), (0.96, 0.015, 0.6), color, 0.02)
        if nombre == "coral":  # un aspa: sin red
            for s in (-1, 1):
                box(g, (0, -0.048, 0.41), (0.34, 0.014, 0.075), PORCELANA, 0.02, (0, s * pi / 4, 0))
        elif nombre == "menta":
            marca_visto(g, (0, -0.048, 0.41), 1.25, PORCELANA)
        else:
            box(g, (0, -0.046, 0.41), (0.3, 0.012, 0.05), rims, 0.012)
        estados[nombre] = g
    return estados


def marca_visto(par, pos, k, color):
    """Marca de visto hecha con dos barras, de cara a -y."""
    g = group("Visto", par, pos, Z, k)
    box(g, (-0.075, 0, -0.025), (0.13, 0.02, 0.05), color, 0.012, (0, deg(45), 0))
    box(g, (0.045, 0, 0.012), (0.23, 0.02, 0.05), color, 0.012, (0, deg(-48), 0))


def hacer_ficha(par, visto=False):
    """Trama de identificación: ficha cian de cara a -y, con aro claro y dos ondas; con `visto`, la marca menta."""
    cyl(par, Z, 0.155, 0.06, lit(co, 0.6), 0.016, FRONT, n=36)
    ring(par, (0, -0.032, 0), 0.128, 0.013, PORCELANA, rot=FRONT)
    if visto:
        cyl(par, (0, -0.034, 0), 0.112, 0.012, lit(mint, 1.0), 0.004, FRONT, n=30)
        marca_visto(par, (0, -0.05, 0), 0.8, PORCELANA)
    else:
        ball(par, (0, -0.034, 0.038), (0.036, 0.018, 0.036), PORCELANA, n=14)
        box(par, (0, -0.036, -0.045), (0.115, 0.018, 0.05), PORCELANA, 0.02)


def hacer_sobre(par):
    """Petición de dirección: sobre crema de pie, de cara a -y, con una interrogación hecha de aro, barra y punto."""
    box(par, (0, 0, SOBRE_H / 2), (SOBRE_W, 0.045, SOBRE_H), CREMA, 0.014)
    for s in (-1, 1):
        line(par, [(s * (SOBRE_W / 2 - 0.02), -0.024, SOBRE_H - 0.02), (s * 0.14, -0.026, SOBRE_H * 0.55)], 0.009,
             TINTA)
    cyl(par, (0, -0.026, 0.23), 0.165, 0.02, "#fff8e6", 0.006, FRONT, n=36)
    ring(par, (0, -0.042, 0.275), 0.06, 0.02, TINTA, a0=deg(-60), a1=deg(200), rot=FRONT)
    line(par, [(0.03, -0.042, 0.223), (0, -0.042, 0.195), (0, -0.042, 0.17)], 0.02, TINTA)
    ball(par, (0, -0.042, 0.115), 0.025, TINTA, n=14)


def hacer_etiqueta(par):
    """Dirección puesta a mano: etiqueta ámbar con ojal de latón y ocho cuentas. Origen en el ojal."""
    box(par, (0, 0, -0.42), (0.5, 0.055, 0.58), AMBAR, 0.03)
    box(par, (0, 0, -0.13), (0.353, 0.053, 0.353), AMBAR, 0.03, (0, pi / 4, 0))
    ring(par, (0, 0, 0), 0.055, 0.022, brass(), rot=FRONT)
    for i in range(8):
        ball(par, (-0.1 + 0.2 * (i % 2), -0.035, -0.2 - 0.135 * (i // 2)), (0.052, 0.036, 0.052), PORCELANA, n=16)
    for k in range(3):
        box(par, (0, -0.03, -0.268 - 0.135 * k), (0.36, 0.012, 0.012), brass(), 0.004)


def hacer_persona(par, tecnico):
    """Persona de pie; devuelve cabeza y brazos. El técnico lleva chaleco; la visita, coleta y acreditación."""
    piel, pelo = (PIEL_T, PELO_T) if tecnico else (PIEL_V, PELO_V)
    ropa, manga = (co, PORCELANA) if tecnico else (TOSTADO, TOSTADO)
    for s in (-1, 1):
        cyl(par, (s * 0.1, 0, 0.24), 0.085, 0.48, NOCHE_3, 0.03, top=0.09, n=24)
    cyl(par, (0, 0, 0.68), 0.22, 0.46, ropa, 0.07, top=0.18, n=32)
    box(par, (0, -0.2, 0.72), (0.05 if tecnico else 0.12, 0.03, 0.36 if tecnico else 0.15), PORCELANA, 0.012,
        (deg(-5), 0, 0))
    if tecnico:
        cyl(par, (0, 0, 0.6), 0.219, 0.04, PORCELANA, 0.008, n=32)
    cyl(par, (0, 0, 0.94), 0.08, 0.1, piel, n=20)
    n = group("Cabeza", par, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
    if not tecnico:
        ball(n, (0, 0.24, 0.2), (0.08, 0.1, 0.15), pelo, n=16)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink, n=12)
    brazos = {}
    for s in (-1, 1):
        b = group("Brazo", par, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.075, manga, n=16)
        cyl(b, (0, 0, -0.19), 0.06, 0.38, manga, 0.02, top=0.07, n=20)
        ball(b, (0, 0, -0.42), 0.07, piel, n=16)
        brazos[s] = b
    return n, brazos


def hacer_contexto(esc):
    """Taza de herramientas y cinta de carrete en el suelo: alguien está trabajando aquí."""
    t = group("Taza", esc, (-0.95, -2.15, S))
    cyl(t, (0, 0, 0.15), 0.12, 0.3, PORCELANA, 0.02, top=0.14, n=30)
    cyl(t, (0, 0, 0.08), 0.13, 0.05, co, 0.01, n=30)
    ring(t, (-0.16, 0, 0.16), 0.075, 0.02, PORCELANA, rot=FRONT)
    for x, a, c in ((-0.04, -10, coral), (0.05, 12, AMBAR)):
        d = group("Destornillador", t, (x, 0, 0.12), (0, deg(a), 0))
        cyl(d, (0, 0, 0.2), 0.012, 0.3, brass(rims), 0.003, n=10)
        cyl(d, (0, 0, 0.4), 0.036, 0.18, NOCHE_2 if c == coral else c, 0.012, n=16)
    r = group("Carrete", esc, (0.75, -2.3, S))
    for z in (0.02, 0.22):
        cyl(r, (0, 0, z), 0.24, 0.04, PORCELANA, 0.012, n=40)
    cyl(r, (0, 0, 0.12), 0.18, 0.17, CELESTE, 0.03, n=36)
    cyl(r, (0, 0, 0.245), 0.06, 0.02, NOCHE_3, 0.004, n=20)
    line(r, [(-0.17, -0.06, 0.1), (-0.4, -0.12, 0.04), (-0.62, 0.02, 0.04)], 0.026, CELESTE, soft=True)


# Montaje ---------------------------------------------------------------------------------------------


def anima_compuerta(esc):
    boca = hacer_boca(esc)
    graba(boca, "location", lambda f: (BX, 0, S + {9: 0.0, 10: 0.03, 11: 0.012}.get(f, 0.0)))
    hacer_guias(esc)
    sube, hoja = hacer_compuerta(esc)
    graba(sube, "location", lambda f: (BX, GY, alza(f)))
    # El golpe del sobre la hace temblar entre sus guías.
    graba(hoja, "rotation_euler", lambda f: (deg(TEMBLOR(f)), 0, 0))
    a, b, pesa = hacer_contrapeso(esc)
    alto = 3.34
    baja = lambda f: 1.95 + (CERRADA - alza(f)) * 0.95 + 0.88
    graba(a, "scale", lambda f: (1, 1, max(0.02, alto - alza(f) - 1.2)))
    graba(b, "scale", lambda f: (1, 1, max(0.02, alto - baja(f))))
    graba(pesa, "location", lambda f: (BX - 1.28, GY - 0.12, baja(f)))


def anima_candado(esc):
    va, mece, arco = hacer_candado(esc)
    graba(va, "location", CANDADO)
    graba(va, "scale", APLASTA)
    graba(mece, "rotation_euler", lambda f: (0, deg(LADEO(f)), 0))
    graba(arco, "location", lambda f: (-0.18, 0, -0.26 + 0.09 * ARCO(f)))
    graba(arco, "rotation_euler", lambda f: (0, 0, deg(-38 * ARCO(f))))
    # El visto llega volando y se queda pegado al candado.
    ve = group("Visto en vuelo", esc)
    v = group("Ficha del visto", ve)
    hacer_ficha(v, True)
    graba(v, "location", VISTO)
    graba(v, "rotation_euler", lambda f: (0, deg(pista((121, 0), (124, -14), (128, 0))(f)), 0))
    visible(ve, (122, 128))
    pega = group("Visto en el candado", mece, (0, -0.24, -0.52))
    hacer_ficha(pega, True)
    visible(pega, (129, A5[1]))


def anima_fichas(esc):
    trampa = hacer_trampilla(esc)
    graba(trampa, "rotation_euler", lambda f: (deg(BATE(f)), 0, 0))
    vuelta = IDA[::-1]
    for i, (a, b, ruta) in enumerate(((32, 37, IDA), (37, 41, vuelta), (43, 47, IDA), (47, 52, vuelta))):
        ve = group("Ficha a la vista", esc)
        g = group("Ficha", ve)
        hacer_ficha(g)
        camino = viaje(a, b, ruta)
        if i == 3:  # la última se queda de pie en el portátil, con un bote
            x, y, z = ruta[-1]
            bote = pista((52, 0.0), (54, 0.0), (55, 0.13), (57, -0.36))
            graba(g, "location", lambda f, c=camino: c(f) if f < 53 else (x, y, z + bote(f)))
            visible(ve, (48, A2[1]))
        else:
            graba(g, "location", camino)
            visible(ve, (a, b) if i != 1 else (38, 42))
        graba(g, "rotation_euler", lambda f, a=a, b=b: (0, deg(pista((a, 0), ((a + b) // 2, 24), (b, 0))(f)), 0))


def anima_sobres(esc, mira):
    for (sitio, atras, lado, talla), tramos in ((SOBRE_1, ((64, A4[1]),)), (SOBRE_2, ((100, A4[1]),))):
        ve = group("Sobre a la vista", esc)
        va = group("Sobre", ve)
        g = group("Sobre que gira", va)
        hacer_sobre(g)
        graba(va, "location", sitio)
        graba(va, "scale", lambda f, t=talla: (t(f),) * 3)
        graba(g, "rotation_euler", lambda f, a=atras, l=lado: (deg(a(f)), deg(l(f)), mira * 0.6))
        visible(ve, *tramos)


def anima_portatiles(esc):
    """El de la visita hasta 120 y el del Consorcio en `abre`, en el mismo sitio."""
    for consorcio, (a, b) in ((False, (1, A4[1])), (True, A5)):
        ve = group("Portátil a la vista", esc)
        g = group("Portátil", ve, (*PORT, S), (0, 0, deg(GIRO_P)))
        pantallas = hacer_portatil(g, consorcio)
        graba(g, "rotation_euler", lambda f: (deg(CABECEO(f)) * 0.5, deg(CABECEO(f)) * 0.5, deg(GIRO_P)))
        graba(g, "location", lambda f: (*PORT, S + abs(CABECEO(f)) * 0.012))
        visible(ve, (a, b))
        visible(pantallas["gris"], (1, 24))
        visible(pantallas["coral"], (25, 142))
        visible(pantallas["menta"], (143, FIN))
    ve = group("Etiqueta a la vista", esc)
    x, y, z = PINZA
    pinza = group("Pinza", ve, (x, y, z))
    box(pinza, (-0.06, 0.04, 0.0), (0.16, 0.1, 0.05), brass(), 0.016)
    cyl(pinza, (0, -0.03, 0), 0.03, 0.16, brass(), 0.008, FRONT, n=16)
    va = group("Etiqueta", ve)
    t = group("Etiqueta que se mece", va)
    hacer_etiqueta(t)
    graba(va, "location", lambda f: (CUELGA(f)[0], CUELGA(f)[1] - 0.07, CUELGA(f)[2]))
    graba(t, "rotation_euler", lambda f: (0, deg(MECE(f)), 0))
    visible(ve, tuple(A4))


def anima_personas(esc):
    """La visita mira, niega y se anima a colgar la etiqueta; en `abre`, el técnico levanta el brazo."""
    sitio = (-2.05, 0.78, S)
    # Lo que cada brazo se aparta del cuerpo, en grados: 1 es el del lado de la boca.
    abre_brazo = {
        1: pista((1, 6), (25, 6), (27, 50), (30, 50), (31, 6), (61, 6), (76, 6), (79, 70), (83, 60), (90, 60), (91, 6),
                 (92, 6), (95, 125), (97, 70), (102, 6), (109, 6), (112, 70), (115, 60), (120, 60), (121, 6), (143, 6),
                 (146, 158), (147, 150), (150, 150)),
        -1: pista((1, 6), (25, 6), (27, 50), (30, 50), (31, 6), (109, 6), (112, 70), (115, 60), (120, 60), (121, 6),
                  (143, 6), (146, 158), (147, 150), (150, 150)),
    }
    gira_cabeza = pista((1, 40), (24, 40), (27, 0), (30, 0), (31, 40), (70, 40), (84, 40), (85, 22), (86, 48),
                        (87, 30), (90, 30), (91, 20), (103, 20), (106, 40), (120, 40), (121, 50), (143, 40),
                        (146, 10), (150, 10))
    cabeceo = pista((1, 0), (4, -10), (9, 10), (13, 0), (30, 0), (31, 6), (60, 6), (61, 0), (90, 0), (91, -14),
                    (97, 12), (102, 0), (121, 0), (135, 0), (141, -14), (146, 0), (150, 0))
    salta = pista((1, 0.0), (143, 0.0), (145, 0.12), (147, 0.0), (150, 0.0))
    for tecnico, (a, b) in ((False, (1, A4[1])), (True, A5)):
        ve = group("Persona a la vista", esc)
        g = group("Persona", ve, sitio, (0, 0, deg(16)))
        cabeza, brazos = hacer_persona(g, tecnico)
        graba(g, "location", lambda f: (*sitio[:2], S + salta(f)))
        graba(cabeza, "rotation_euler", lambda f: (deg(cabeceo(f)), 0, deg(gira_cabeza(f))))
        for s, br in brazos.items():
            graba(br, "rotation_euler", lambda f, s=s: (deg(-6), deg(-s * abre_brazo[s](f)), 0))
        visible(ve, (a, b))


def anima_red(esc):
    grupos = hacer_red(esc)
    salto = (pista((1, 0.0), (143, 0.0), (145, 0.0), (146, 0.05), (147, 0.0)),
             pista((1, 0.0), (121, 0.0), (122, -0.04), (124, 0.1), (126, 0.0), (143, 0.0), (145, 0.0), (146, 0.12),
                   (147, 0.0)),
             pista((1, 0.0), (143, 0.0), (145, 0.0), (146, 0.05), (147, 0.0)))
    for g, (x, y, _), s in zip(grupos, POSTES, salto):
        graba(g, "scale", lambda f, s=s: (1 - s(f) / 2, 1 - s(f) / 2, 1 + s(f)))
        graba(g, "location", lambda f, x=x, y=y: (x, y, S))
    # Pulso que cruza la boca, ya abierta, con dos cuentas de estela.
    for i, r in enumerate((0.17, 0.12, 0.08)):
        ve = group("Pulso a la vista", esc)
        p = group("Pulso", ve)
        ball(p, Z, r, lit(mint, 2.2), n=20)
        if not i:
            ring(p, Z, 0.23, 0.02, PORCELANA, rot=FRONT)
        graba(p, "location", lambda f, i=i: sobre_ruta(CRUZA, min(1, max(0, (f - 142 - i * 0.45) / 4))))
        visible(ve, (143, 146))


def build(parent, cfg):
    mira = deg(cfg.get("angle", CAMERA[2]))
    base(parent, 3.1)
    esc = group("Toma", parent)
    anima_compuerta(esc)
    hacer_muelle(esc)
    piloto = hacer_piloto(esc)
    visible(piloto["gris"], (1, 24))
    visible(piloto["ambar"], (25, 75), (91, 108), (121, 142))
    visible(piloto["coral"], (76, 84), (86, 90), (109, 120))
    visible(piloto["menta"], (143, FIN))
    anima_candado(esc)
    anima_fichas(esc)
    anima_sobres(esc, mira)
    anima_portatiles(esc)
    anima_personas(esc)
    anima_red(esc)
    hacer_contexto(esc)
    return dict(ACCIONES)
