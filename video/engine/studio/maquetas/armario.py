"""El portátil olvidado: su credencial aún vale, así que entra; que esté al día es otra pregunta.

Un armario de oficina enorme, verde oliva por fuera y calabaza por dentro, con el portátil del Consorcio en una balda
entre polvo y telarañas. A la derecha, la toma de red con su compuerta de acero y, delante, un mueble con ruedas donde
se conecta el portátil. Alrededor, cajas, una papelera y una banqueta con un plumero. No hay letras ni cifras.

- `entra`: se abren las puertas, el portátil sale en arco soltando polvo, se posa delante de la toma y enseña su
  credencial. La compuerta sube y la pantalla pasa a menta.
- `pendiente`: del portátil se desenrolla una lista larguísima de casillas vacías. Una linterna ilumina la credencial y
  pasa de largo por la lista.
- `revisa`: delante de la toma se monta de golpe un arco con una lupa, que baja a mirar la lista. El arco se pone ámbar.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  entra     1 las puertas ceden un poco y se abren de par en par (topes en 6 y 8)               reposo 10-11
           12 el portátil toma impulso, vuela con su polvo, se posa (19) y se abre              reposo 22-23
           24 sale la credencial, sube la compuerta y la pantalla pasa a menta (27)               reposo 29-32
  pendiente 33 el portátil tiembla y el rollo baja hasta el suelo; quedan once casillas vacías  reposo 45-46
           47 llega la linterna y se enciende (51): solo brilla la credencial                   reposo 55-56
           57 se apaga, pasa por delante de la lista sin pararse y se posa en el suelo          reposo 61-64
  revisa   66 caen los dos pilares (golpean en 70 y 72) y el dintel (74), y la lupa colgando  reposo 77-78
           79 la lupa baja, recorre la lista y se queda en una casilla vacía                    reposo 88-89
           89 el arco se enciende en ámbar (90); la lupa y el portátil dan un respingo          reposo 93-96

La escena está girada `ESC` grados. El mueble, el portátil, la lista y el arco van juntos en el marco `PUESTO`, de cara
a la cámara.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import golpe, sacude, valores_cae
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.4, 1.5, -30, 14)
ACCIONES = dict(entra=[1, 32], pendiente=[33, 64], revisa=[65, 96])
# Las puertas pasadas de largo, el portátil en lo alto, la compuerta arriba, el rollo y la linterna a medio camino, los
# pilares y el dintel en el aire.
EXTREMOS = [6, 8, 15, 17, 27, 40, 47, 59, 66, 68, 70]
# El portátil, posado y abierto; la credencial, fuera; la lista, entera; el arco, montado; la lupa, en su casilla.
LATE_ANCHORS = {"portatil": 22, "credencial": 28, "lista": 45, "pendiente": 45, "arco": 77, "revisa": 88}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "armario": (-1.2606, 0.6172, 2.62),  # frente del armario, arriba (siempre)
    "portatil": (1.5274, -0.6503, 1.515),  # la pantalla, delante de la toma (22-96)
    "credencial": (0.6839, -0.6713, 1.525),  # la tarjeta, junto al portátil (28-96)
    "lista": (0.9427, -1.1831, 0.7788),  # casillas de la parte que cuelga (45-96)
    "compuerta": (1.8108, 0.0773, 2.15),  # la compuerta cerrada (1-24); abierta, su hueco (29-96)
    "arco": (0.7445, -0.7063, 2.845),  # dintel, a la izquierda (77-96)
    "entra": (-0.7032, 0.7155, 1.8),  # la balda de donde sale el portátil (siempre)
    "pendiente": (0.6399, -2.1875, 0.445),  # final de la lista, en el suelo (45-96)
    "revisa": (1.0313, -1.7495, 0.78),  # la lupa, parada en una casilla vacía (88-96)
    "foco": (0.2318, -0.0937, 1.5),  # entre el armario y la toma
}

S = 0.355  # suelo: la tapa de la peana
FIN = ACCIONES["revisa"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (11, 23, 32, 46, 56, 64, 78, 89, 96)
ESC = -22  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda
GIRO = CAMERA[2] - ESC

OLIVA, OLIVA_2, OLIVA_3 = "#75803f", "#8c9852", "#535c2b"
CALABAZA, CALABAZA_2 = "#e8893a", "#c96d27"
CREMA, MARFIL = "#efe3cb", "#f8efd9"
ACERO, ACERO_2 = "#a9b8c2", "#7f909c"
CIAN = "#27bfd2"
GRIS = "#6d7f8d"
GRAFITO = "#3a414c"
PETROLEO, PETROLEO_2 = "#2f6f7a", "#49909a"
CUERO, CUERO_2 = "#b98552", "#8d5f36"
POLVO, HILO = "#c3bba9", "#e9eee9"
LUZ = "#ffe49a"

# Armario: centro, frente, medidas y baldas.
AX, FRENTE, AW, AF, AH = -1.2, 0.1, 1.8, 0.8, 2.6
TECHO = S + AH
BALDAS = (0.95, 1.45, 2.32)
HOJA = 0.89
ENTREABIERTA, DERECHA, IZQUIERDA = 68.0, 174.0, -112.0
# Toma: pared, hueco y recorrido de la compuerta.
TX, TY, TH = 1.45, 0.8, 2.42
HUECO, HUECO_Z, SUBE = (0.86, 0.78), 2.1, 0.74
# Puesto: el marco del mueble, el portátil, la lista y el arco.
PUESTO = (1.42, -0.3)
MUEBLE = S + 0.8
PA, PF = 0.88, 0.56
ABIERTA = -108.0
PORTATIL = (0.2, 0.02, MUEBLE + 0.02)
CREDENCIAL = (-0.52, -0.1, MUEBLE + 0.31)
PILAR, DINTEL = 0.92, S + 2.36
LUPA_Y = -0.86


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


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_puesto(p):
    """Del marco del mueble a la escena."""
    x, y = gira(p[:2], GIRO)
    return PUESTO[0] + x, PUESTO[1] + y, p[2]


# El portátil: de canto en la balda, en vuelo y posado.
GUARDADO = (-0.8, 0.52, BALDAS[1] + 0.03 + PF / 2)
VUELA = (13, 19)
POSADO = en_puesto(PORTATIL)
RUTA = (GUARDADO, (-0.85, -1.05, 2.25), (0.6, -1.25, 2.75), POSADO)


def viaje(f):
    """(sitio, vuelco, rumbo) del portátil. Antes de salir se hunde un poco y toma impulso."""
    a, b = VUELA
    if f <= a:
        k = pista((1, 0.0), (11, 0.0), (13, 1.0))(f)
        return suma(GUARDADO, (0, 0.03 * k, -0.03 * k)), 78.0 + 8 * k, 0.0
    t = min(1, (f - a) / (b - a))
    avance = t ** 0.85
    return cubica(suma(GUARDADO, (0, 0.03, -0.03)), *RUTA[1:], avance), 86.0 * (1 - suave(t)), GIRO * suave(t)


# La lista: puntos (y, z) del recorrido en el marco del portátil, desde su canto delantero hasta el suelo.
def recorrido():
    y, z = -PF / 2 - 0.05, MUEBLE + 0.05
    puntos_ = [(y, z)]
    for _ in range(5):  # cuelga por delante del mueble
        y, z = y - 0.045, z - 0.155
        puntos_.append((y, z))
    y, z = y - 0.05, S + 0.02
    puntos_[-1] = (y, z)
    for i in range(6):  # y sigue por el suelo, ondulada
        y, z = y - 0.2, S + (0.085 if i % 2 == 0 else 0.02)
        puntos_.append((y, z))
    return puntos_


CAMINO = recorrido()
FILAS = len(CAMINO) - 1
DESENROLLA = pista((1, 0.0), (32, 0.0), (33, 0.0), (36, 0.0), (43, 1.0), (64, 1.0))


def en_lista(u):
    """Punto (y, z) y giro en x del recorrido, con u de 0 a 1."""
    i = min(FILAS - 1, int(u * FILAS))
    (y0, z0), (y1, z1) = CAMINO[i], CAMINO[i + 1]
    t = u * FILAS - i
    return y0 + (y1 - y0) * t, z0 + (z1 - z0) * t, atan2(z0 - z1, y0 - y1)


# La linterna: sitio y punto al que mira, en la escena.
LINTERNA = pista((46, (-0.15, -2.1, 1.2)), (47, (-0.15, -2.1, 1.2)), (51, (0.3, -1.25, 1.86)),
                 (53, (0.26, -1.28, 1.82)), (57, (0.26, -1.28, 1.82)), (59, (1.3, -1.75, 1.35)),
                 (61, (2.2, -1.42, S + 0.12)))
MIRA = pista((47, (0.6, 0.4, -0.2)), (51, (0.72, 0.62, -0.36)), (57, (0.72, 0.62, -0.36)), (59, (0.8, -0.1, -0.5)),
             (61, (1.0, 0.25, -0.03)))
# La lupa: altura del centro del aro; cuelga del brazo del dintel.
LUPA_Z = pista((1, 2.2), (79, 2.2), (80, 2.26), (84, 1.0), (85, 1.06), (88, 0.78), (89, 0.78), (90, 0.85), (92, 0.78),
               (96, 0.78))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    y, z, _ = en_lista(0.25)
    y2, _, _ = en_lista(0.85)
    escena = dict(
        armario=(AX - 0.2, FRENTE, 2.62),
        portatil=en_puesto((PORTATIL[0], 0.3, MUEBLE + 0.36)),
        credencial=en_puesto((CREDENCIAL[0], CREDENCIAL[1] - 0.04, CREDENCIAL[2] + 0.06)),
        lista=en_puesto((PORTATIL[0] - 0.24, y, z)),
        compuerta=(TX + 0.2, TY - 0.05, HUECO_Z + 0.05),
        arco=en_puesto((-0.45, -0.14, DINTEL + 0.13)),
        entra=(-0.92, 0.4, 1.8),
        pendiente=en_puesto((PORTATIL[0], y2, S + 0.09)),
        revisa=en_puesto((PORTATIL[0] + 0.12, LUPA_Y - 0.04, 0.78)),
        foco=(0.25, 0.0, 1.5),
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


def limites(ob, campo, reposo):
    """El valor de reposo en los extremos de cada acción."""
    for f in BORDES:
        key(ob, f, campo, reposo)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]. `ob` tiene escala 1 y ninguna otra animación de escala."""
    graba(ob, "scale", lambda f: (1, 1, 1) if any(a <= f <= b for a, b in tramos) else (HIDE,) * 3)


def desploma(ob, inicio, fin, desde, hasta):
    """Una caída de `gestos` escrita con `graba`: antes espera arriba y después se queda en su sitio."""
    sitios, formas = (dict(v) for v in valores_cae(inicio, fin, desde, hasta, 0.1))
    graba(ob, "location", lambda f: sitios[min(fin, max(inicio, f))])
    graba(ob, "scale", lambda f: formas[min(fin, max(inicio, f))])


# Piezas ----------------------------------------------------------------------------------------------


def hacer_hoja(par, lado):
    """Puerta del armario desde su bisagra: rejilla, tirador, cerradura y tarjetero. `lado`: hacia dónde se extiende."""
    h = group("Puerta", par, (AX - lado * AW / 2, FRENTE, S + 0.08))
    m, alto = lado * HOJA / 2, AH - 0.14
    box(h, (m, 0, alto / 2), (HOJA, 0.05, alto), OLIVA, 0.018)
    box(h, (m, -0.028, alto / 2 - 0.12), (HOJA - 0.2, 0.014, alto - 0.75), OLIVA_2, 0.006)
    for i in range(4):  # rejilla
        box(h, (m, -0.03, alto - 0.13 - i * 0.075), (HOJA - 0.32, 0.016, 0.03), OLIVA_3, 0.007)
    box(h, (m, 0.03, alto / 2), (HOJA - 0.1, 0.014, alto - 0.12), CALABAZA, 0.006)
    box(h, (m, 0.044, alto / 2), (HOJA - 0.26, 0.018, 0.07), CALABAZA_2, 0.008)
    borde = lado * (HOJA - 0.1)
    box(h, (borde, -0.065, 1.2), (0.05, 0.06, 0.34), brass(), 0.018)
    cyl(h, (borde, -0.035, 0.92), 0.036, 0.03, brass(rims), 0.008, FRONT, n=20)
    box(h, (m, -0.045, 1.72), (0.32, 0.02, 0.17), brass(), 0.008)
    box(h, (m, -0.058, 1.72), (0.26, 0.012, 0.11), MARFIL, 0.004)
    for z in (0.3, alto - 0.3):
        cyl(h, (0, -0.02, z), 0.028, 0.2, brass(rims), 0.008, n=16)
    return h


def hacer_archivadores(par, x, z, colores, alto=0.36):
    for i, color in enumerate(colores):
        a = group("Archivador", par, (x + i * 0.125, 0.5, z), (0, deg(7 if i == len(colores) - 1 else 0), 0))
        box(a, (0, 0, alto / 2), (0.115, 0.5, alto), color, 0.016)
        box(a, (0, -0.254, alto * 0.62), (0.07, 0.012, alto * 0.32), MARFIL, 0.004)


def hacer_armario(escena):
    """Armario hueco con tres baldas y sus trastos. Devuelve las dos puertas y las cajas de encima."""
    y = FRENTE + 0.03 + AF / 2
    z, alto = S + 0.06 + (AH - 0.06) / 2, AH - 0.06
    for s in (-1, 1):
        box(escena, (AX + s * (AW / 2 - 0.02), y, z), (0.04, AF, alto), OLIVA, 0.012)
        box(escena, (AX + s * (AW / 2 - 0.046), y, z), (0.012, AF - 0.04, alto - 0.1), CALABAZA_2, 0.004)
        for d in (-0.3, 0.3):
            cyl(escena, (AX + s * (AW / 2 - 0.12), y + d, S + 0.035), 0.05, 0.07, ink, 0.01, n=18)
    box(escena, (AX, y + AF / 2 - 0.02, z), (AW, 0.04, alto), OLIVA_3, 0.012)
    box(escena, (AX, y + AF / 2 - 0.046, z), (AW - 0.08, 0.012, alto - 0.08), CALABAZA, 0.004)
    for zz in (S + 0.09, TECHO - 0.03):
        box(escena, (AX, y, zz), (AW, AF, 0.06), OLIVA, 0.014)
    box(escena, (AX, y - 0.02, TECHO + 0.02), (AW + 0.08, AF + 0.1, 0.05), OLIVA_2, 0.018)
    for zz in BALDAS:
        box(escena, (AX, y + 0.02, zz - 0.02), (AW - 0.08, AF - 0.1, 0.035), CALABAZA_2, 0.01)
        box(escena, (AX, FRENTE + 0.1, zz - 0.02), (AW - 0.08, 0.02, 0.05), brass(), 0.007)
    hacer_archivadores(escena, -1.95, BALDAS[0], (CREMA, PETROLEO, CREMA, PETROLEO_2, CREMA))
    hacer_archivadores(escena, -1.95, BALDAS[1], (PETROLEO, CREMA, PETROLEO_2, PETROLEO), 0.5)
    hacer_archivadores(escena, -1.0, BALDAS[2], (CREMA, CREMA, PETROLEO), 0.42)
    for x, zz, w, h, color in ((-1.62, S + 0.12, 0.62, 0.32, CUERO), (-0.78, S + 0.12, 0.7, 0.36, CREMA),
                               (-0.75, BALDAS[0], 0.66, 0.26, CUERO), (-1.62, BALDAS[2], 0.6, 0.3, CUERO)):
        box(escena, (x, 0.5, zz + h / 2), (w, 0.5, h), color, 0.02)
        box(escena, (x, 0.5, zz + h - 0.035), (w + 0.03, 0.53, 0.07), CUERO_2 if color == CUERO else NIEBLA, 0.014)
    cajas = group("Cajas de encima", escena, (AX + 0.25, 0.5, TECHO + 0.045))
    box(cajas, (0, 0, 0.16), (0.72, 0.5, 0.32), CUERO, 0.02)
    box(cajas, (0, 0, 0.31), (0.76, 0.54, 0.08), CUERO_2, 0.016)
    box(cajas, (0, -0.256, 0.14), (0.26, 0.014, 0.12), MARFIL, 0.004)
    for i, color in enumerate((CREMA, PETROLEO_2)):
        cyl(cajas, (-0.62, -0.06 + i * 0.15, 0.075), 0.07, 0.42, color, 0.012, (0, pi / 2, deg(8 - 14 * i)), n=24)
    return hacer_hoja(escena, 1), hacer_hoja(escena, -1), cajas


def hacer_telarana(escena):
    """Telaraña entre la balda de arriba y el portátil. Devuelve la entera y el jirón que queda."""
    a, y = (-1.24, 0.24, BALDAS[2] - 0.05), 0.24
    b = [(-0.62, y, BALDAS[2] - 0.05), (-0.72, y + 0.06, 2.08), (-0.94, y + 0.08, 1.92), (-1.14, y + 0.08, 1.74)]
    entera, resto = group("Telaraña", escena), group("Jirón", escena, a)
    for p in b:
        line(entera, [a, p], 0.008, HILO)
    for t in (0.36, 0.62, 0.88):
        nudos = [mezcla(a, p, t) for p in b]
        medios = [suma(mezcla(p, q, 0.5), (-0.03 * t, 0, 0.045 * t)) for p, q in zip(nudos, nudos[1:])]
        hilo = [nudos[0]]
        for m, q in zip(medios, nudos[1:]):
            hilo += [m, q]
        line(entera, hilo, 0.007, HILO)
    for x, z in ((0.06, -0.3), (0.16, -0.2), (0.27, -0.09)):
        line(resto, [Z, (x * 0.4, 0, z * 0.6), (x, 0, z)], 0.008, HILO)
    return entera, resto


def hacer_toma(escena):
    """Pared de la toma: hueco con contactos y luz, raíles, compuerta de acero y piloto.
    Devuelve la compuerta y las luces que se ven al abrirse."""
    w, h = HUECO
    abajo, arriba, top = HUECO_Z - h / 2, HUECO_Z + h / 2, S + TH
    lado = (1.3 - w) / 2
    for s in (-1, 1):
        box(escena, (TX + s * (w + lado) / 2, TY + 0.12, (S + top) / 2), (lado, 0.24, TH), PORCELANA, 0.03)
    box(escena, (TX, TY + 0.12, (S + abajo) / 2), (w + 0.06, 0.236, abajo - S), PORCELANA, 0.02)
    box(escena, (TX, TY + 0.15, (arriba + top) / 2), (w + 0.06, 0.18, top - arriba), PORCELANA, 0.02)
    box(escena, (TX, TY + 0.12, S + 0.06), (1.36, 0.32, 0.12), PETROLEO, 0.02)
    box(escena, (TX, TY + 0.2, HUECO_Z), (w, 0.05, h), CARA, 0.01)
    for i in range(6):
        box(escena, (TX - 0.26 + i * 0.104, TY + 0.16, HUECO_Z + 0.2), (0.05, 0.04, 0.26), brass(), 0.008)
    for s in (-1, 1):  # raíles
        box(escena, (TX + s * (w / 2 + 0.05), TY - 0.045, 2.44), (0.075, 0.09, 1.62), ACERO_2, 0.018)
        ball(escena, (TX + s * (w / 2 + 0.05), TY - 0.045, 3.26), 0.05, brass(), n=18)
    box(escena, (TX, TY - 0.05, abajo - 0.04), (w + 0.26, 0.12, 0.07), brass(), 0.018)
    luces = group("Red abierta", escena)
    box(luces, (TX, TY + 0.15, HUECO_Z - 0.16), (w - 0.1, 0.05, 0.3), lit(mint, 1.0), 0.02)
    p = (TX + 0.55, TY - 0.012, abajo - 0.22)
    cyl(escena, p, 0.085, 0.03, brass(rims), 0.008, FRONT, n=28)
    ball(escena, suma(p, (0, -0.015, 0)), (0.06, 0.03, 0.06), GRAFITO, n=20)
    ball(luces, suma(p, (0, -0.02, 0)), (0.07, 0.04, 0.07), lit(mint, 1.8), n=20)
    c = group("Compuerta", escena, (TX, TY - 0.05, abajo))
    box(c, (0, 0, h / 2 + 0.05), (w + 0.06, 0.05, h + 0.1), ACERO, 0.016)
    for i in range(3):
        box(c, (0, -0.03, 0.16 + i * 0.23), (w - 0.1, 0.022, 0.1), ACERO_2, 0.01)
    box(c, (0, -0.06, 0.05), (0.36, 0.07, 0.05), brass(), 0.018)
    for x in (-0.4, 0.4):
        for z in (0.06, h + 0.04):
            ball(c, (x, -0.028, z), 0.024, brass(rims), n=12)
    # Regleta y cable fijo hasta el mueble: al posarse, el portátil queda conectado.
    box(escena, (TX + 0.52, TY - 0.02, 1.06), (0.2, 0.05, 0.26), NIEBLA, 0.016)
    a, b = (TX + 0.52, TY - 0.05, 1.03), en_puesto((0.55, 0.3, MUEBLE - 0.12))
    line(escena, [a, suma(a, (0.02, -0.25, -0.24)), suma(b, (0.12, 0.25, -0.22)), b], 0.036, CARA, soft=True)
    return c, luces


def escudo(par, sitio, color, alto=0.2, giro=Z):
    """Escudo en relieve, tumbado en el plano x-y (la punta, hacia -y)."""
    g = group("Escudo", par, sitio, giro, alto / 0.2)
    box(g, (0, 0.035, 0), (0.16, 0.1, 0.03), color, 0.012)
    box(g, (0, -0.02, 0), (0.113, 0.113, 0.03), color, 0.01, (0, 0, deg(45)))
    box(g, (0, 0.02, 0.016), (0.022, 0.11, 0.012), PORCELANA, 0.004)
    box(g, (0, 0.03, 0.016), (0.085, 0.022, 0.012), PORCELANA, 0.004)
    return g


def hacer_mueble(puesto):
    """Mueble con ruedas, cajones y la base de conexión de latón."""
    box(puesto, (0, 0, (S + 0.12 + MUEBLE) / 2), (1.46, 0.6, MUEBLE - S - 0.12), PORCELANA, 0.035)
    box(puesto, (0, 0, MUEBLE - 0.02), (1.54, 0.68, 0.05), PETROLEO, 0.018)
    for x, w in ((-0.47, 0.42), (0.26, 0.92)):
        for z in (S + 0.27, S + 0.54):
            box(puesto, (x, -0.306, z), (w, 0.02, 0.22), NIEBLA, 0.01)
            box(puesto, (x, -0.33, z + 0.05), (0.16, 0.03, 0.03), brass(), 0.01)
    for x in (-0.62, 0.62):
        for y in (-0.2, 0.2):
            cyl(puesto, (x, y, S + 0.06), 0.06, 0.06, ink, 0.012, (0, pi / 2, 0), n=24)
            box(puesto, (x, y, S + 0.12), (0.08, 0.06, 0.05), brass(rims), 0.01)
    box(puesto, (PORTATIL[0], 0.02, MUEBLE + 0.01), (PA + 0.06, PF + 0.02, 0.02), brass(), 0.008)
    box(puesto, (CREDENCIAL[0], CREDENCIAL[1], MUEBLE + 0.015), (0.54, 0.12, 0.05), GRAFITO, 0.016)


def hacer_portatil(par):
    """Portátil del Consorcio con el origen en el centro de su base. Devuelve la tapa, las pantallas y el polvo."""
    box(par, (0, 0, 0.028), (PA, PF, 0.055), PORCELANA, 0.02)
    for i in range(3):
        box(par, (0, 0.15 - i * 0.085, 0.057), (PA - 0.16, 0.062, 0.012), CARA, 0.005)
    box(par, (0, -0.19, 0.057), (0.26, 0.12, 0.01), NIEBLA, 0.004)
    escudo(par, (-0.31, -0.19, 0.06), CIAN, 0.17)
    for s in (-1, 1):
        cyl(par, (s * 0.3, PF / 2 - 0.005, 0.06), 0.025, 0.14, brass(rims), 0.006, (0, pi / 2, 0), n=16)
    t = group("Tapa", par, (0, PF / 2, 0.065))
    m = -PF / 2
    box(t, (0, m, 0.02), (PA, PF, 0.04), CIAN, 0.018)
    box(t, (0, m, -0.002), (PA - 0.04, PF - 0.04, 0.012), PORCELANA, 0.005)
    escudo(t, (0, m, 0.05), PORCELANA, 0.4)
    escudo(t, (0, m, 0.066), CIAN, 0.28)
    gris, menta = group("Pantalla gris", t, (0, m, -0.012)), group("Pantalla menta", t, (0, m, -0.012))
    box(gris, Z, (PA - 0.1, PF - 0.1, 0.012), GRIS, 0.005)
    box(gris, (0, 0, -0.008), (0.2, 0.03, 0.008), NIEBLA, 0.003)
    box(menta, Z, (PA - 0.1, PF - 0.1, 0.012), lit(mint, 1.0), 0.005)
    line(menta, [(-0.15, 0.0, -0.012), (-0.04, 0.1, -0.012), (0.17, -0.12, -0.012)], 0.032, PORCELANA)
    polvo = group("Polvo", t, (0, m, 0.042))
    for x, y, w, d, a in ((-0.3, 0.2, 0.24, 0.1, 6), (0.22, 0.21, 0.34, 0.08, -4), (0.33, -0.1, 0.14, 0.2, 10),
                          (-0.32, -0.14, 0.16, 0.12, -12)):
        box(polvo, (x, y, 0.004), (w, d, 0.012), POLVO, 0.005, (0, 0, deg(a)))
    return t, gris, menta, polvo


def hacer_credencial(par):
    """Tarjeta marfil de pie: escudo, retrato abstracto y dos renglones. Devuelve el halo y el sello menta."""
    box(par, Z, (0.46, 0.03, 0.62), MARFIL, 0.014)
    box(par, (0, -0.018, 0.275), (0.46, 0.012, 0.07), CIAN, 0.005)
    escudo(par, (-0.1, -0.022, 0.08), CIAN, 0.24, FRONT)
    box(par, (0.11, -0.02, 0.09), (0.16, 0.012, 0.22), NIEBLA, 0.005)
    ball(par, (0.11, -0.03, 0.125), (0.042, 0.014, 0.048), PETROLEO, n=18)
    ball(par, (0.11, -0.03, 0.025), (0.066, 0.014, 0.045), PETROLEO, n=18)
    for z, w in ((-0.09, 0.34), (-0.17, 0.22)):
        box(par, ((w - 0.34) / 2, -0.02, z), (w, 0.012, 0.035), GRIS, 0.004)
    halo = group("Halo", par, (0, 0.02, 0))
    box(halo, Z, (0.6, 0.02, 0.76), lit(LUZ, 1.5), 0.009)
    sello = group("Sello", par, (0.15, -0.035, -0.2))
    cyl(sello, Z, 0.085, 0.03, lit(mint, 1.0), 0.008, FRONT, n=32)
    line(sello, [(-0.04, -0.02, 0.0), (-0.01, -0.02, -0.032), (0.045, -0.02, 0.036)], 0.012, PORCELANA)
    return halo, sello


def hacer_fila(par, i):
    """Un tramo de la lista: papel, casilla vacía y renglón. El origen, en el centro del tramo."""
    (y0, z0), (y1, z1) = CAMINO[i], CAMINO[i + 1]
    g = group("Fila", par, (0, (y0 + y1) / 2, (z0 + z1) / 2), (atan2(z0 - z1, y0 - y1), 0, 0))
    box(g, Z, (0.66, hypot(y1 - y0, z1 - z0) + 0.012, 0.012), MARFIL, 0.003)
    box(g, (-0.21, 0, 0.01), (0.115, 0.115, 0.012), GRAFITO, 0.004)
    box(g, (-0.21, 0, 0.015), (0.075, 0.075, 0.012), MARFIL, 0.003)
    w = (0.34, 0.26, 0.31)[i % 3]
    box(g, (-0.09 + w / 2, 0, 0.01), (w, 0.034, 0.01), ACERO_2, 0.004)
    return g


def hacer_linterna(par):
    """Linterna que alumbra hacia -z. Devuelve el cono de luz."""
    cyl(par, (0, 0, 0.2), 0.075, 0.42, GRAFITO, 0.015, n=32)
    for z in (0.08, 0.2, 0.32):
        cyl(par, (0, 0, z), 0.081, 0.035, ACERO_2, 0.008, n=32)
    cyl(par, (0, 0, -0.06), 0.125, 0.13, "#d8a53c", 0.018, n=36, top=0.08)
    ring(par, (0, 0, -0.125), 0.115, 0.018, brass())
    box(par, (0, -0.082, 0.14), (0.045, 0.025, 0.08), "#d8a53c", 0.01)
    cono = group("Cono", par)
    cyl(cono, (0, 0, -0.27), 0.2, 0.27, lit(LUZ, 1.6), 0.004, n=40, top=0.105)
    return cono


def hacer_arco(puesto):
    """Arco de revisión: dos pilares, dintel con dos barras de pausa y un brazo del que cuelga la lupa.
    Devuelve sus piezas móviles y las luces ámbar."""
    alto, luces, pilares = DINTEL - S, [], []
    for s in (-1, 1):
        p = group("Pilar", puesto, (s * PILAR, 0, S))
        box(p, (0, 0, alto / 2), (0.2, 0.2, alto), PORCELANA, 0.03)
        box(p, (0, 0, 0.05), (0.3, 0.34, 0.1), PETROLEO, 0.025)
        box(p, (0, -0.104, alto / 2 + 0.06), (0.09, 0.016, alto - 0.4), GRIS, 0.006)
        cyl(p, (0, -0.105, alto - 0.08), 0.026, 0.02, brass(), 0.006, FRONT, n=16)
        luz = group("Tira encendida", p, (0, -0.112, alto / 2 + 0.06))
        box(luz, Z, (0.105, 0.02, alto - 0.38), lit(amber, 1.5), 0.008)
        luces.append(luz)
        pilares.append(p)
    d = group("Dintel", puesto, (0, 0, DINTEL))
    box(d, (0, 0, 0.13), (2.14, 0.3, 0.26), PORCELANA, 0.035)
    box(d, (0, 0, 0.27), (2.2, 0.34, 0.04), PETROLEO, 0.014)
    for x in (-0.62, 0.62):
        box(d, (x, -0.154, 0.13), (0.74, 0.016, 0.08), GRIS, 0.006)
    box(d, (0, -0.156, 0.13), (0.34, 0.02, 0.22), GRAFITO, 0.01)
    luz = group("Dintel encendido", d)
    for x in (-0.62, 0.62):
        box(luz, (x, -0.162, 0.13), (0.76, 0.02, 0.095), lit(amber, 1.5), 0.008)
    for x in (-0.06, 0.06):
        box(d, (x, -0.168, 0.13), (0.06, 0.014, 0.15), GRIS, 0.006)
        box(luz, (x, -0.174, 0.13), (0.07, 0.02, 0.16), lit(amber, 1.8), 0.008)
    luces.append(luz)
    x = PORTATIL[0] + 0.12
    box(d, (x, (LUPA_Y - 0.1) / 2, -0.02), (0.08, abs(LUPA_Y) + 0.1, 0.06), brass(rims), 0.018)
    cyl(d, (x, LUPA_Y, -0.03), 0.07, 0.1, brass(), 0.015, n=28)
    return pilares, d, luces, x


def hacer_lupa(par):
    """Lupa colgada por el mango: aro, lente clara y una casilla vacía aumentada. El origen, en el centro del aro."""
    ring(par, Z, 0.3, 0.042, brass(), rot=FRONT)
    cyl(par, (0, 0.012, 0), 0.29, 0.02, NIEBLA, 0.004, FRONT, n=56)
    box(par, (-0.05, -0.006, 0.0), (0.25, 0.022, 0.25), GRAFITO, 0.012)
    box(par, (-0.05, -0.014, 0.0), (0.17, 0.022, 0.17), MARFIL, 0.008)
    box(par, (0.17, -0.006, 0.0), (0.11, 0.018, 0.05), ACERO_2, 0.006)
    cyl(par, (0, 0, 0.42), 0.05, 0.2, PETROLEO, 0.016, n=28)
    cyl(par, (0, 0, 0.335), 0.056, 0.03, brass(), 0.008, n=28)
    ball(par, (0, 0, 0.53), 0.05, brass(), n=18)


def hacer_contexto(escena):
    """Papelera con bolas de papel y banqueta con un plumero. Devuelve lo que tiembla con los golpes."""
    p = group("Papelera", escena, (-1.72, -1.32, S))
    cyl(p, (0, 0, 0.21), 0.17, 0.42, PETROLEO_2, 0.015, n=40, top=0.22)
    for z in (0.05, 0.41):
        ring(p, (0, 0, z), 0.18 if z < 0.1 else 0.222, 0.016, brass(rims))
    for x, y, z in ((-0.07, 0.02, 0.42), (0.08, -0.04, 0.43), (0.01, 0.09, 0.46)):
        ball(p, (x, y, z), 0.09, MARFIL, n=9)
    b = group("Banqueta", escena, (-0.62, -1.52, S))
    cyl(b, (0, 0, 0.42), 0.27, 0.07, CUERO, 0.022, n=44)
    ring(b, (0, 0, 0.2), 0.19, 0.016, brass(rims))
    for a in (45, 135, 225, 315):
        c, d = cos(deg(a)), sin(deg(a))
        line(b, [(0.17 * c, 0.17 * d, 0.4), (0.24 * c, 0.24 * d, 0.02)], 0.026, CUERO_2)
    m = group("Plumero", b, (-0.12, 0, 0.5), (0, deg(82), deg(16)))
    cyl(m, (0, 0, -0.02), 0.022, 0.36, CUERO_2, 0.006, n=14)
    for i, (r, z) in enumerate(((0.07, 0.17), (0.1, 0.25), (0.085, 0.34))):
        ball(m, (0, 0, z), (r, r, 0.08), CALABAZA if i % 2 else CREMA, n=14)
    return p, b


# Montaje ---------------------------------------------------------------------------------------------


def anima_armario(escena):
    izquierda, derecha, cajas = hacer_armario(escena)
    # La derecha ya está entreabierta; las dos ceden un poco hacia dentro antes de abrirse.
    giro_d = pista((1, ENTREABIERTA), (3, ENTREABIERTA - 9), (6, DERECHA + 3), (8, DERECHA - 3), (10, DERECHA))
    giro_i = pista((1, 0.0), (3, 0.0), (4, 2.0), (8, IZQUIERDA - 8), (10, IZQUIERDA))
    graba(derecha, "rotation_euler", lambda f: (0, 0, deg(giro_d(f))))
    graba(izquierda, "rotation_euler", lambda f: (0, 0, deg(giro_i(f))))
    entera, resto = hacer_telarana(escena)
    visible(entera, (1, 13))
    visible(resto, (14, FIN))
    for tramo in ((6, 10), (13, 21)):
        sacude(cajas, *tramo, 2.5)
        sacude(resto, *tramo, (0, 14, 0))
    limites(cajas, "rotation_euler", Z)
    limites(resto, "rotation_euler", Z)


def anima_portatil(escena):
    g = group("Portátil", escena)
    graba(g, "location", lambda f: viaje(f)[0])
    graba(g, "rotation_euler", lambda f: (deg(viaje(f)[1]), 0, deg(viaje(f)[2])))
    respingo = group("Respingo", g)
    tapa, gris, menta, polvo = hacer_portatil(respingo)
    abre = pista((1, 0.0), (18, 0.0), (21, ABIERTA - 7), (22, ABIERTA))
    graba(tapa, "rotation_euler", lambda f: (deg(abre(f)), 0, 0))
    planta = pista((1, 1.0), (19, 1.0), (20, 0.84), (21, 1.05), (22, 1.0))
    graba(respingo, "scale", lambda f: (1, 1, planta(f)))
    for tramo in ((33, 38), (70, 75), (89, 93)):
        sacude(respingo, *tramo, (0, 3, 0))
    limites(respingo, "rotation_euler", Z)
    visible(gris, (1, 26))
    visible(menta, (27, FIN))
    visible(polvo, (1, 13))
    # Motas: cada una se suelta en un punto del vuelo, cae y desaparece al llegar al suelo.
    for i in range(10):
        sale = 13 + i // 3
        x, y, z = viaje(sale)[0]
        x, y, z = x + 0.36 * cos(i * 2.4), y - 0.12, z + 0.2 * sin(i * 2.4)
        ve = group("Mota a la vista", escena)
        mota = ball(ve, (x, y, z), 0.035 + 0.012 * (i % 3), POLVO, n=10)
        cae_ = pista((1, (x, y, z)), (sale, (x, y, z)),
                     (sale + 6, (x + 0.22 * cos(i * 1.7), y - 0.12, max(S + 0.05, z - 1.0 - 0.12 * (i % 4)))))
        graba(mota, "location", cae_)
        visible(ve, (sale, sale + 5))


def anima_toma(escena):
    compuerta, luces = hacer_toma(escena)
    abajo = HUECO_Z - HUECO[1] / 2
    sube = pista((1, 0.0), (24, 0.0), (25, -0.02), (27, SUBE + 0.06), (29, SUBE))
    graba(compuerta, "location", lambda f: (TX, TY - 0.05, abajo + sube(f)))
    visible(luces, (26, FIN))


def anima_credencial(puesto, gira_):
    x, y, z = CREDENCIAL
    ve = group("Credencial a la vista", puesto)
    g = group("Credencial", ve, CREDENCIAL, (deg(-6), 0, gira_))
    halo, sello = hacer_credencial(g)
    asoma = pista((1, -0.5), (24, -0.5), (26, 0.07), (28, 0.0), (47, 0.0), (51, 0.0), (53, 0.08), (55, 0.0))
    graba(g, "location", lambda f: (x, y, z + asoma(f)))
    visible(ve, (25, FIN))
    visible(halo, (51, 57))
    visible(sello, (27, FIN))


def anima_lista(puesto):
    x = PORTATIL[0]
    ve = group("Lista a la vista", puesto, (x, -PF / 2 - 0.05, MUEBLE + 0.05))
    visible(ve, (33, FIN))
    ondea = group("Ondea", ve)
    papel = group("Papel", ondea, (0, PF / 2 + 0.05, -MUEBLE - 0.05))
    for i in range(FILAS):
        llega = next(f for f in range(33, 44) if DESENROLLA(f) >= (i + 0.6) / FILAS)
        visible(hacer_fila(papel, i), (llega, FIN))
    rollo = group("Rollo", papel)
    cyl(rollo, Z, 0.1, 0.68, MARFIL, 0.012, (0, pi / 2, 0), n=36)
    for s in (-1, 1):
        cyl(rollo, (s * 0.345, 0, 0), 0.05, 0.02, GRAFITO, 0.005, (0, pi / 2, 0), n=24)

    def radio(f):
        return 1.25 - 0.75 * DESENROLLA(f)

    def sitio(f):
        y, z, giro = en_lista(DESENROLLA(f))
        r = 0.1 * radio(f)
        return 0, y - r * sin(giro), z + r * cos(giro) + 0.006
    graba(rollo, "location", sitio)
    graba(rollo, "scale", lambda f: (1, radio(f), radio(f)))
    for tramo in ((40, 45), (68, 76)):
        sacude(ondea, *tramo, (1.6, 0, 0))
    limites(ondea, "rotation_euler", Z)


def anima_linterna(escena):
    ve = group("Linterna a la vista", escena)
    g = group("Linterna", ve)
    cono = hacer_linterna(g)
    graba(g, "location", LINTERNA)
    graba(g, "rotation_euler", lambda f: apunta(MIRA(f)))
    visible(ve, (47, 64))
    visible(cono, (51, 57))


def anima_arco(puesto, gira_):
    """Pilares y dintel caen en cadena. Devuelve las poses de los golpes."""
    pilares, dintel, luces, x = hacer_arco(puesto)
    golpes = []
    for s, p, a in zip((-1, 1), pilares, (66, 68)):
        ve = p.parent = group("Pilar a la vista", puesto)
        visible(ve, (a, FIN))
        sitio = (s * PILAR, 0, S)
        desploma(p, a, a + 6, suma(sitio, (0, 0, 0.8)), sitio)
        golpes.append(golpe(a, a + 6))
    ve = dintel.parent = group("Dintel a la vista", puesto)
    visible(ve, (70, FIN))
    desploma(dintel, 70, 77, (0, 0, DINTEL + 0.55), (0, 0, DINTEL))
    golpes.append(golpe(70, 77))
    lupa = group("Lupa", dintel, (x, LUPA_Y, 0), (0, 0, gira_))
    graba(lupa, "location", lambda f: (x, LUPA_Y, LUPA_Z(f) - DINTEL))
    hacer_lupa(lupa)
    cordon = group("Cordón", dintel, (x, LUPA_Y, -0.06))
    cyl(cordon, (0, 0, -0.5), 0.016, 1.0, CARA, 0.002, n=14)
    graba(cordon, "scale", lambda f: (1, 1, max(0.01, DINTEL - 0.06 - LUPA_Z(f) - 0.53)))
    for luz in luces:
        visible(luz, (90, 90), (92, FIN))
    return golpes


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    # La credencial y la lupa miran a la cámara aunque el episodio cambie su ángulo.
    gira_ = deg(cfg.get("angle", CAMERA[2]) - CAMERA[2])
    puesto = group("Puesto", escena, (*PUESTO, 0), (0, 0, deg(GIRO)))
    anima_armario(escena)
    anima_toma(escena)
    hacer_mueble(puesto)
    anima_portatil(escena)
    anima_credencial(puesto, gira_)
    anima_lista(puesto)
    anima_linterna(escena)
    golpes = anima_arco(puesto, gira_)
    # La papelera y la banqueta tiemblan cuando se posa el portátil y cuando caen los pilares y el dintel.
    for ob in hacer_contexto(escena):
        for tramo in ((18, 22), (golpes[0], 77)):
            sacude(ob, *tramo, (2, 4, 0))
        limites(ob, "rotation_euler", Z)
    return dict(ACCIONES)
