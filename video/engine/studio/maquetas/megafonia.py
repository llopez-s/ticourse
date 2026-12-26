"""La megafonía: dos bocinas enormes en dos edificios, unidas por un cable. Lo que se dice en uno suena en el otro.

Una bocina carmín sobre un edificio salmón y otra sobre uno celeste, con un telón de cielo crema detrás. En cada una,
dos ventanas con una persona. En medio, a pie de calle, el armario de cables por el que pasa el cable común.

- `suena`: una persona del edificio salmón habla al micrófono; su bocina se hincha y suelta tres aros marfil, un pulso
  corre por el cable y la otra bocina suelta los mismos aros. Las personas del edificio celeste se asoman.
- `bucle`: el armario se abre y un cable suelto se enchufa en el propio armario. Por el aro que forma giran tres bolas,
  cada vez más deprisa; las bocinas sueltan rayos coral, los edificios se sacuden y las personas se esconden.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  suena   1 ella sube a la ventana, saca medio cuerpo y el micrófono se le acerca                reposo 10-11
         12 la bocina salmón se hincha y suelta tres aros; el pulso cruza el cable               reposo 21-22
         23 la bocina celeste se hincha y suelta los suyos; las tres personas que oyen se asoman reposo 29-32
  bucle  33 se abren las dos hojas; el cable suelto se levanta y se enchufa (clic en 43)         reposo 46-47
         48 tres bolas dan vueltas por el aro, cada vez más deprisa; las bocinas tiemblan        reposo 57-58
         59 seis rayos coral; los edificios se sacuden y las personas se esconden                reposo 65-68

La escena está girada `ESC` grados: la cámara la ve un poco desde la derecha.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.0, 1.6, 30, 12)
ACCIONES = dict(suena=[1, 32], bucle=[33, 68])
# Ella fuera de más, la bocina izquierda hinchada y sus aros, la derecha hinchada, las personas asomadas de más, las
# hojas y el cable en el aire, el temblor mayor, los rayos pasados y la sacudida.
EXTREMOS = [8, 15, 20, 26, 27, 36, 39, 57, 62, 63]
# El micrófono, ya junto a ella; los tres aros, sueltos; el cable, enchufado y formando el aro.
LATE_ANCHORS = {"microfono": 10, "suena": 21, "bucle": 43}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "bocina1": (-1.1893, -0.3788, 2.5152),  # centro de la boca izquierda (siempre)
    "bocina2": (1.4471, 0.2129, 2.6352),  # centro de la boca derecha (siempre)
    "armario": (0.1378, -0.4806, 0.96),  # el frente del armario (siempre)
    "microfono": (-0.7121, -0.8908, 1.38),  # la cabeza del micrófono, junto a ella (10-68)
    "suena": (-0.5533, -0.662, 2.442),  # el aro central de la bocina izquierda (21-32)
    "bucle": (0.2894, -1.0093, 1.73),  # lo alto del aro de cable (43-68)
    "foco": (0.0, 0.0, 2.0),  # entre las dos bocinas
}

S = 0.36  # suelo: la acera, sobre la tapa de la peana
FIN = ACCIONES["bucle"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = 16  # giro de la escena en el mundo; la cámara queda 14 grados a su derecha

CARMIN, CARMIN_2, CARMIN_3 = "#b8324a", "#7d1f33", "#d2506a"
SALMON, SALMON_2 = "#eba488", "#c97c62"
AZUL, AZUL_2 = "#8fc3e8", "#5b97c6"
CREMA, CREMA_2, CREMA_3 = "#f5e8cb", "#ecdab4", "#dcc597"
MARFIL = "#fff4d8"
ACERA, ACERA_2 = "#d5c8ae", "#b7a78a"
CABLE, LATIGUILLO = "#2c3a4d", "#1f5f9e"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"
BARRO = "#a8674b"

# Edificios: centro en x, alto, y el ángulo de su bocina (0 mira hacia delante; positivo, hacia la derecha).
FONDO_E, ANCHO_E, HONDO_E = 0.36, 1.4, 1.0
CASAS = ((-1.72, 1.5, 50), (1.72, 1.62, -26))
ALFEIZAR, DINTEL, VENTANA = 0.58, 1.3, 0.34
PIVOTE = 0.72  # altura de la bocina sobre la azotea
BOCA, INCLINA = 0.62, 6.0  # del pivote a la boca, y lo que mira hacia abajo
# Armario, puertos y aro del cable suelto.
ARMARIO, AA, AF, AH = (0.0, -0.25), 0.9, 0.5, 1.12
ARO, RA = (0.0, -1.05, 1.15), 0.58
CLIC = 43
MICRO, MICRO_Z = (-0.93, -0.66), 1.38


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suave(t):
    return (1 - cos(pi * t)) / 2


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def en_camino(puntos_, u):
    """Punto a la fracción `u` (0 a 1) de la longitud de una quebrada."""
    largos = [hypot(*(q - p for p, q in zip(a, b))) for a, b in zip(puntos_, puntos_[1:])]
    resto = max(0.0, min(1.0, u)) * sum(largos)
    for a, b, largo in zip(puntos_, puntos_[1:], largos):
        if resto <= largo:
            return mezcla(a, b, resto / largo)
        resto -= largo
    return puntos_[-1]


def comba(a, b, cae, n=14):
    """Cable colgado entre dos puntos, `cae` unidades por debajo de la recta a mitad de camino."""
    return [suma(mezcla(a, b, i / n), (0, 0, -4 * cae * (i / n) * (1 - i / n))) for i in range(n + 1)]


def de_bocina(i, y):
    """Un punto del eje de la bocina `i`, a `y` del pivote (negativo, hacia fuera de la boca), en la escena."""
    x, alto, ang = CASAS[i]
    dy, dz = gira((y, 0.0), INCLINA)
    return suma((*gira((0.0, dy), ang), dz), (x, FONDO_E, S + alto + PIVOTE))


# El cable común: de una azotea al armario y del armario a la otra.
SALE = (CASAS[0][0] + 0.52, 0.12, S + CASAS[0][1] + 0.12)
LLEGA = (CASAS[1][0] - 0.52, 0.12, S + CASAS[1][1] + 0.12)
CIMA = (*ARMARIO, S + AH + 0.17)
COMUN = ([(CASAS[0][0], FONDO_E, SALE[2])] + comba(SALE, CIMA, 0.1) + comba(CIMA, LLEGA, 0.1)
         + [(CASAS[1][0], FONDO_E, LLEGA[2])])

# El cable suelto: tirado en la acera, y enchufado formando un aro.
PUERTO_I, PUERTO_D = (-0.11, -0.47, 0.64), (0.11, -0.47, 0.64)
TIRADO = [PUERTO_I, (-0.11, -0.47, S + 0.16), (-0.13, -0.66, S + 0.15), (-0.36, -1.1, S + 0.07), (-0.2, -1.5, S + 0.07),
          (0.15, -1.36, S + 0.07), (0.45, -1.14, S + 0.07), (0.78, -1.3, S + 0.07), (0.95, -1.56, S + 0.07),
          (1.3, -1.6, S + 0.09)]
AROS = [(ARO[0] + RA * cos(deg(258 - i * 14)), ARO[1], ARO[2] + RA * sin(deg(258 - i * 14))) for i in range(25)]
ENCHUFADO = [PUERTO_I, (-0.11, -0.76, 0.58)] + AROS + [(0.11, -0.76, 0.58), PUERTO_D]
CIERRA = pista((33, 0.0), (35, 0.0), (36, -0.03), (CLIC - 2, 0.94), (CLIC, 1.0), (FIN, 1.0))


def en_suelto(u, f):
    """El cable suelto a la fracción `u` de su longitud. A mitad del gesto, la punta libre va por lo alto."""
    t = CIERRA(f)
    alza = 4 * max(0.0, t) * max(0.0, 1 - t)
    return suma(mezcla(en_camino(TIRADO, u), en_camino(ENCHUFADO, u), t), (0.2 * alza * u, -0.25 * alza * u,
                                                                          0.45 * alza * u * u))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        bocina1=de_bocina(0, -BOCA),
        bocina2=de_bocina(1, -BOCA),
        armario=(0.0, ARMARIO[1] - AF / 2, S + 0.6),
        microfono=(*MICRO, MICRO_Z),
        suena=de_bocina(0, -BOCA - 0.7),
        bucle=(0.0, ARO[1], ARO[2] + RA),
        foco=(0.0, 0.0, 2.0),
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


def temblor(a, b, grados, cada=2):
    """Vibración que crece de `a` a `b`, en grados; fuera, cero."""
    def valor(f):
        if not a < f < b:
            return 0.0
        return grados * (f - a) / (b - a) * (1 if (f - a) // max(1, cada // 2) % 2 else -1)
    return valor


# Piezas ----------------------------------------------------------------------------------------------


def hacer_telon(escena):
    """Telón curvo de cielo crema, con nubes y un perfil de tejados al fondo."""
    r, n, a0, a1 = 2.86, 10, 21, 159
    paso = (a1 - a0) / n
    for i in range(n):
        a = a0 + (i + 0.5) * paso
        x, y = r * cos(deg(a)), r * sin(deg(a))
        giro = (0, 0, deg(a - 90))
        ancho = 2 * r * sin(deg(paso / 2)) + 0.03
        box(escena, (x, y, S + 1.52), (ancho, 0.06, 3.02), CREMA if i % 2 else CREMA_2, 0.012, giro)
    ring(escena, (0, 0, S + 3.05), r, 0.045, brass(), a0=deg(a0), a1=deg(a1))
    ring(escena, (0, 0, S + 0.05), r - 0.05, 0.05, CREMA_3, a0=deg(a0), a1=deg(a1))
    for a, alto, ancho in ((70, 1.5, 0.42), (81, 0.95, 0.55), (93, 1.35, 0.46), (104, 1.0, 0.5), (114, 1.62, 0.4)):
        t = group("Tejados", escena, (2.72 * cos(deg(a)), 2.72 * sin(deg(a)), S), (0, 0, deg(a - 90)))
        box(t, (0, 0, alto / 2), (ancho, 0.06, alto), CREMA_3, 0.012)
        for j in range(2):
            box(t, ((j - 0.5) * ancho * 0.44, -0.035, alto - 0.26), (0.09, 0.02, 0.14), CREMA, 0.006)
    for a, z, s in ((100, 3.02, 0.9), (70, 2.72, 0.75), (128, 2.5, 0.65)):
        nube = group("Nube", escena, (2.76 * cos(deg(a)), 2.76 * sin(deg(a)), z), (0, 0, deg(a - 90)), s)
        for dx, dz, q in ((-0.26, 0, 0.16), (0, 0.06, 0.23), (0.27, 0, 0.17)):
            ball(nube, (dx, 0, dz), (q * 1.25, 0.05, q), PORCELANA, n=20)


def hacer_edificio(escena, i):
    """Bloque de oficinas hueco por delante: portal, dos ventanas con alféizar, cornisa y barandilla. El salmón lleva
    molduras y toldo de rayas; el celeste, lamas y marquesina redonda. Devuelve el grupo que se sacude."""
    x, alto, _ = CASAS[i]
    cuerpo, canto = ((SALMON, SALMON_2), (AZUL, AZUL_2))[i]
    g = group("Edificio", escena, (x, FONDO_E, S))
    f = -HONDO_E / 2
    box(g, (0, 0.3, alto / 2), (ANCHO_E, 0.4, alto), cuerpo, 0.02)
    box(g, (0, 0.09, 0.9), (ANCHO_E - 0.16, 0.03, 1.0), CARA, 0.006)
    for s in (-1, 1):
        box(g, (s * (ANCHO_E / 2 - 0.045), -0.2, alto / 2), (0.09, 0.62, alto), cuerpo, 0.012)
        box(g, (s * (ANCHO_E / 2 - 0.05), f - 0.01, alto / 2), (0.12, 0.04, alto), canto, 0.01)
    box(g, (0, f + 0.04, ALFEIZAR / 2), (ANCHO_E, 0.08, ALFEIZAR), cuerpo, 0.012)
    box(g, (0, f + 0.04, (DINTEL + alto) / 2), (ANCHO_E, 0.08, alto - DINTEL), cuerpo, 0.012)
    box(g, (0, f + 0.04, (ALFEIZAR + DINTEL) / 2), (0.17, 0.08, DINTEL - ALFEIZAR + 0.04), cuerpo, 0.012)
    for s in (-1, 1):
        box(g, (s * VENTANA, f - 0.03, ALFEIZAR - 0.02), (0.56, 0.14, 0.05), PORCELANA, 0.016)
        box(g, (s * VENTANA, f - 0.01, DINTEL + 0.02), (0.56, 0.06, 0.05), PORCELANA, 0.014)
    # Azotea y barandilla.
    box(g, (0, 0, alto + 0.03), (ANCHO_E + 0.12, HONDO_E + 0.1, 0.08), canto, 0.025)
    box(g, (0, 0, alto + 0.075), (ANCHO_E - 0.06, HONDO_E - 0.06, 0.02), PORCELANA, 0.006)
    # Portal con su escalón, y un detalle propio de cada edificio.
    lado = -0.3 if i else 0.3
    box(g, (lado, f - 0.012, 0.2), (0.3, 0.03, 0.4), CARA, 0.012)
    box(g, (lado, f - 0.03, 0.21), (0.022, 0.02, 0.34), brass(), 0.005)
    box(g, (lado, f - 0.09, 0.025), (0.42, 0.18, 0.05), PORCELANA, 0.014)
    if i:
        cyl(g, (lado, f - 0.03, 0.46), 0.25, 0.05, PORCELANA, 0.016, n=40)
        for k in range(4):
            box(g, (0.14 + k * 0.13, f - 0.012, 0.26), (0.05, 0.03, 0.34), AZUL_2, 0.01)
    else:
        for k in range(5):
            box(g, (lado - 0.18 + k * 0.09, f - 0.09, 0.45), (0.09, 0.2, 0.03), PORCELANA if k % 2 else CARMIN, 0.006,
                (deg(24), 0, 0))
        for k in range(2):
            box(g, (-0.18 - k * 0.24, f - 0.012, 0.27), (0.17, 0.03, 0.22), lit(amber, 0.7), 0.01)
    return g


def hacer_bocina(edificio, i):
    """Bocina abierta de verdad, hecha con aros que crecen: motor, garganta, campana y labio de latón, en una horquilla.
    Devuelve el grupo que tiembla y el que se hincha."""
    _, alto, ang = CASAS[i]
    pie = group("Pie", edificio, (0, 0, alto + 0.08), (0, 0, deg(ang)))
    cyl(pie, (0, 0, 0.03), 0.24, 0.06, CARA, 0.018, n=40)
    cyl(pie, (0, 0, 0.2), 0.06, 0.34, brass(rims), 0.012, n=24)
    ring(pie, (0, 0, PIVOTE - 0.08), 0.27, 0.036, brass(rims), a0=pi, a1=2 * pi, rot=FRONT)
    tiembla = group("Bocina", pie, (0, 0, PIVOTE - 0.08), (deg(INCLINA), 0, 0))
    b = group("Campana", tiembla)
    for s in (-1, 1):
        cyl(tiembla, (s * 0.24, 0, 0), 0.07, 0.09, brass(), 0.014, (0, pi / 2, 0), n=24)
    cyl(b, (0, 0.34, 0), 0.2, 0.26, CARA, 0.035, FRONT, n=40)
    cyl(b, (0, 0.485, 0), 0.13, 0.05, brass(), 0.014, FRONT, n=32)
    cyl(b, (0, 0.17, 0), 0.15, 0.1, CARMIN, 0.02, FRONT, n=36)
    n = 14
    for k in range(n):
        t = k / (n - 1)
        color = CARMIN_2 if t < 0.35 else CARMIN if t < 0.86 else CARMIN_3
        ring(b, (0, 0.12 - (BOCA + 0.12) * t, 0), 0.1 + 0.44 * t ** 2.1, 0.05, color, "Campana", rot=FRONT)
    ring(b, (0, -BOCA - 0.01, 0), 0.575, 0.045, brass(), "Labio", rot=FRONT)
    cyl(b, (0, -0.12, 0), 0.03, 0.34, brass(), 0.008, FRONT, n=28, top=0.1)
    ball(b, (0, -0.3, 0), 0.055, brass(), n=20)
    return tiembla, b


def hacer_aros(bocina, i, salidas):
    """Tres aros marfil que salen de la boca y se quedan escalonados. `salidas`: [(pose de salida, de llegada)]."""
    for k, (a, b) in enumerate(salidas):
        ve = group("Aro a la vista", bocina)
        g = group("Aro", ve)
        ring(g, Z, 0.5, 0.045, lit(MARFIL, 0.8), "Aro", rot=FRONT)
        lejos = 1.05 - 0.36 * k
        va = pista((a, 0.0), (b - 1, 1.06), (b, 1.0))
        graba(g, "location", lambda f, va=va, lejos=lejos: (0, -BOCA - 0.05 - lejos * va(f), 0))
        graba(g, "scale", lambda f, va=va, lejos=lejos: (0.8 + 0.5 * lejos * va(f),) * 3)
        visible(ve, (a, ACCIONES["suena"][1]))


def hacer_rayos(edificio, i, giro):
    """Tres rayos coral gruesos en abanico, de cara a la cámara, que salen de la boca a la vez y se quedan."""
    ve = group("Rayos a la vista", edificio)
    x, y, z = de_bocina(i, -BOCA - 0.12)
    g = group("Rayos", ve, (x - CASAS[i][0], y - FONDO_E, z - S), (0, 0, deg(giro)))
    for a in (38, 4, -32):
        r = group("Rayo", g, Z, (0, -deg(a if i == 0 else 180 - a), 0))
        k = 1 if abs(a) > 9 else 0.76  # los dos centrales no llegan a tocarse
        ptos = [(0.2, 0.05), (0.72 * k, 0.12), (0.62 * k, -0.12), (1.22 * k, -0.03)]
        for (x0, z0), (x1, z1) in zip(ptos, ptos[1:]):
            box(r, ((x0 + x1) / 2, 0, (z0 + z1) / 2), (hypot(x1 - x0, z1 - z0) + 0.1, 0.09, 0.13), lit(coral, 1.5),
                0.03, (0, -atan2(z1 - z0, x1 - x0), 0))
    talla = pista((59, 0.12), (60, 0.12), (62, 1.12), (63, 0.86), (64, 1.05), (65, 1.0), (FIN, 1.0))
    graba(g, "scale", lambda f: (talla(f),) * 3)
    visible(ve, (60, FIN))


def hacer_persona(edificio, x, jersey, pelo, piel, sitio, brazos, mono):
    """Medio cuerpo que se asoma a la ventana. `sitio(f)`: (fondo, alto) de su base; `brazos(f)`: grados que abre."""
    g = group("Persona", edificio, (x, 0, 0), Z)
    cyl(g, (0, 0, 0.14), 0.17, 0.28, jersey, 0.05, n=32, top=0.135)
    cyl(g, (0, 0, 0.3), 0.06, 0.07, piel, 0.012, n=20)
    ball(g, (0, 0, 0.45), (0.155, 0.15, 0.165), piel)
    ball(g, (0, 0.045, 0.49), (0.165, 0.135, 0.155), pelo)
    if mono:
        ball(g, (0, 0.08, 0.63), 0.07, pelo, n=16)
    for s in (-1, 1):
        ball(g, (s * 0.058, -0.142, 0.45), (0.017, 0.012, 0.024), ink, n=12)
        b = group("Brazo", g, (s * 0.17, -0.02, 0.23))
        cyl(b, (0, 0, -0.1), 0.045, 0.22, jersey, 0.016, n=18)
        ball(b, (0, 0, -0.23), 0.055, piel, n=16)
        graba(b, "rotation_euler", lambda f, s=s: (deg(-0.35 * brazos(f)), deg(-s * brazos(f)), 0))
    graba(g, "location", lambda f: (x, *sitio(f)))
    return g


def hacer_micro(escena):
    """Micrófono grande de pie: base, vara, cuello y cabeza con jaula de latón. La vara se inclina hacia quien habla."""
    x, y = MICRO
    cyl(escena, (x, y, S + 0.03), 0.2, 0.06, CARA, 0.02, n=40)
    g = group("Micrófono", escena, (x, y, S))
    cyl(g, (0, 0, 0.42), 0.028, 0.78, brass(rims), 0.006, n=16)
    cyl(g, (0, 0, 0.44), 0.045, 0.09, brass(), 0.012, n=18)
    alto = MICRO_Z - S
    cyl(g, (0, 0, alto - 0.2), 0.075, 0.12, CARA, 0.02, n=24, top=0.12)
    ball(g, (0, 0, alto), (0.17, 0.17, 0.2), NIEBLA, n=28)
    ring(g, (0, 0, alto), 0.172, 0.022, brass())
    for a in (0, 90):
        ring(g, (0, 0, alto), 0.18, 0.014, brass(rims), rot=(pi / 2, 0, deg(a)))
    giro = pista((1, 24.0), (3, 27.0), (8, -5.0), (10, 0.0), (12, 0.0), (14, 5.0), (16, -3.0), (18, 0.0), (32, 0.0))
    graba(g, "rotation_euler", lambda f: (0, deg(giro(f)), 0))


def hacer_armario(escena):
    """Armario de cables: caja, tejadillo, regleta de puertos dentro y dos hojas con rejilla y tirador."""
    g = group("Armario", escena, (*ARMARIO, S))
    fr = -AF / 2
    box(g, (0, 0, 0.05), (AA + 0.08, AF + 0.08, 0.1), CARA, 0.02)
    box(g, (0, AF / 2 - 0.03, AH / 2 + 0.04), (AA, 0.06, AH - 0.08), PORCELANA, 0.015)
    for s in (-1, 1):
        box(g, (s * (AA / 2 - 0.025), 0, AH / 2 + 0.04), (0.05, AF, AH - 0.08), PORCELANA, 0.015)
    box(g, (0, 0.12, AH / 2 + 0.04), (AA - 0.1, 0.04, AH - 0.12), CARA, 0.01)
    box(g, (0, 0, AH + 0.02), (AA + 0.14, AF + 0.14, 0.08), CELESTE, 0.028)
    cyl(g, (0, 0, AH + 0.1), 0.11, 0.12, brass(), 0.02, n=32)
    for z in (0.62, 0.86):  # bandejas con puertos y pilotos
        box(g, (0, 0.03, z), (AA - 0.14, 0.18, 0.15), NIEBLA, 0.015)
        for k in range(5):
            box(g, (-0.28 + k * 0.11, -0.065, z), (0.075, 0.02, 0.075), ink, 0.008)
        box(g, (0.3, -0.065, z), (0.05, 0.02, 0.05), lit(mint, 1.2), 0.008)
    box(g, (0, -0.04, PUERTO_I[2] - S), (0.46, 0.24, 0.2), CELESTE, 0.02)
    for p in (PUERTO_I, PUERTO_D):
        box(g, (p[0], -0.165, p[2] - S), (0.15, 0.02, 0.14), ink, 0.01)
    abre = pista((33, 0.0), (34, 0.0), (35, 5.0), (39, 144.0), (41, 135.0), (FIN, 135.0))
    for s in (-1, 1):
        h = group("Hoja", g, (s * AA / 2, fr - 0.02, 0))
        medio = AA / 4
        box(h, (-s * medio, 0, AH / 2 + 0.1), (AA / 2 - 0.012, 0.04, AH - 0.24), PORCELANA, 0.014)
        box(h, (-s * medio, -0.022, AH / 2 + 0.1), (AA / 2 - 0.1, 0.012, AH - 0.36), NIEBLA, 0.005)
        for k in range(4):
            box(h, (-s * medio, -0.032, AH - 0.24 - k * 0.07), (AA / 2 - 0.18, 0.012, 0.028), CARA, 0.004)
        box(h, (-s * (AA / 2 - 0.07), -0.045, AH / 2), (0.035, 0.04, 0.2), brass(), 0.01)
        graba(h, "rotation_euler", lambda f, s=s: (0, 0, deg(s * abre(f))))
    sacude(g, CLIC, 47, (3, 4, 0))
    sacude(g, 59, 65, (0, 5, 0))
    limites(g, "rotation_euler", Z)


def hacer_suelto(escena):
    """El cable suelto en eslabones, con su clavija en la punta libre. Antes de `bucle` está tirado en la acera."""
    n = 18

    def eslabon(i, f):
        return en_suelto(i / n, f), en_suelto((i + 1) / n, f)
    for i in range(n):
        g = group("Eslabón", escena)
        cyl(g, (0, 0, -0.5), 0.052, 1.0, LATIGUILLO, 0.001, n=16)
        graba(g, "location", lambda f, i=i: eslabon(i, f)[0])
        graba(g, "rotation_euler", lambda f, i=i: apunta(tuple(q - p for p, q in zip(*eslabon(i, f)))))
        graba(g, "scale", lambda f, i=i: (1, 1, 1.12 * hypot(*(q - p for p, q in zip(*eslabon(i, f))))))
    c = group("Clavija", escena)
    box(c, (0, 0, 0.03), (0.18, 0.18, 0.22), brass(), 0.03)
    box(c, (0, 0, -0.1), (0.13, 0.13, 0.1), PORCELANA, 0.012)
    graba(c, "location", lambda f: en_suelto(0.985, f))
    graba(c, "rotation_euler", lambda f: apunta(tuple(q - p for p, q in zip(en_suelto(0.95, f), en_suelto(1.0, f)))))


def hacer_bolas(escena):
    """Tres bolas ámbar que dan vueltas por el aro, cada vez más deprisa."""
    ve = group("Bolas a la vista", escena, ARO)
    g = group("Bolas", ve)
    for a in (90, 210, 330):
        p = (RA * cos(deg(a)), 0, RA * sin(deg(a)))
        ball(g, p, 0.175, lit(amber, 1.4), n=24)
        ring(g, p, 0.19, 0.026, MARFIL, rot=(pi / 2, 0, 0))
    angulo, giro = 0.0, {}
    for f in range(1, FIN + 1):
        if 48 < f < 58:
            angulo += 6 + 5.4 * (f - 48)
        elif 58 < f < 65:
            angulo += 48
        giro[f] = angulo
    graba(g, "rotation_euler", lambda f: (0, deg(giro[f]), 0))
    visible(ve, (48, FIN))


def hacer_pulso(escena):
    """El pulso que cruza el cable común, de una bocina a la otra."""
    ve = group("Pulso a la vista", escena)
    g = group("Pulso", ve)
    ball(g, Z, 0.15, lit(amber, 1.6), n=24)
    ring(g, Z, 0.25, 0.04, lit(MARFIL, 0.9), rot=FRONT)
    avanza = pista((15, 0.04), (21, 0.96))
    graba(g, "location", lambda f: en_camino(COMUN, avanza(f)))
    visible(ve, (15, 23))


def hacer_calle(escena):
    """Losas, banco, árbol en maceta y dos palomas. Devuelve la copa y las palomas."""
    cyl(escena, (0, 0, S - 0.006), 2.66, 0.012, ACERA, 0.004, n=112)
    for r in (1.45, 2.05):
        ring(escena, (0, 0, S - 0.004), r, 0.012, ACERA_2)
    for a in range(200, 350, 20):
        box(escena, (2.05 * cos(deg(a)), 2.05 * sin(deg(a)), S), (1.18, 0.016, 0.006), ACERA_2, 0.002, (0, 0, deg(a)))
    b = group("Banco", escena, (-1.62, -1.55, S), (0, 0, deg(-34)))
    for k in range(2):
        box(b, (0, -0.07 + k * 0.15, 0.22), (0.78, 0.13, 0.035), "#b98652", 0.01)
        box(b, (0, 0.19, 0.33 + k * 0.1), (0.78, 0.03, 0.075), "#b98652", 0.01)
    for s in (-1, 1):
        box(b, (s * 0.3, 0.03, 0.11), (0.05, 0.3, 0.22), CARA, 0.012)
        box(b, (s * 0.3, 0.21, 0.32), (0.05, 0.03, 0.26), CARA, 0.01)
    m = group("Árbol", escena, (2.0, -1.35, S))
    cyl(m, (0, 0, 0.12), 0.15, 0.24, BARRO, 0.025, n=36, top=0.2)
    ring(m, (0, 0, 0.23), 0.195, 0.022, BARRO)
    copa = group("Copa", m, (0, 0, 0.24))
    cyl(copa, (0, 0, 0.1), 0.03, 0.22, "#7a5234", 0.006, n=14)
    for x, y, z, r, c in ((0, 0, 0.36, 0.22, HOJA), (-0.14, -0.04, 0.27, 0.15, HOJA_2),
                          (0.14, 0.02, 0.28, 0.15, HOJA_2)):
        ball(copa, (x, y, z), r, c, n=20)
    palomas = []
    for x, y, a in ((-0.62, -1.9, 60), (0.3, -2.12, -50)):
        p = group("Paloma", escena, (x, y, S), (0, 0, deg(a)), 1.25)
        ball(p, (0, 0, 0.1), (0.075, 0.13, 0.08), NIEBLA, n=16)
        ball(p, (0, -0.11, 0.2), 0.055, "#8fa3b0", n=14)
        cyl(p, (0, -0.175, 0.195), 0.018, 0.05, amber, 0.003, FRONT, n=10, top=0.004)
        for s in (-1, 1):
            ball(p, (s * 0.065, 0.02, 0.11), (0.025, 0.11, 0.06), "#8fa3b0", n=12)
        palomas.append(p)
    return copa, palomas


# Montaje ---------------------------------------------------------------------------------------------


DENTRO, FUERA, BAJO = (-0.14, 0.5), (-0.6, 0.63), (-0.14, -0.17)
HUYE = ((59, DENTRO), (60, (-0.14, 0.56)), (63, BAJO), (FIN, BAJO))


def sale(a):
    """Se agacha, sube y saca medio cuerpo por la ventana en siete poses."""
    return ((a, DENTRO), (a + 1, (-0.14, 0.42)), (a + 3, (-0.16, 0.65)), (a + 4, (-0.66, 0.66)), (a + 6, FUERA),
            (32, FUERA), (33, DENTRO))


def abre(a, grados):
    return pista((a, 6.0), (a + 3, 6.0), (a + 5, grados + 14.0), (a + 6, grados), (32, grados), (33, 6.0))


def anima_personas(casas):
    """La que habla y las tres que oyen."""
    habla = pista((1, (-0.14, 0.05)), (3, (-0.14, -0.02)), (6, (-0.16, 0.65)), (8, (-0.66, 0.66)), (10, FUERA),
                  (12, FUERA), (13, (-0.66, 0.62)), (15, (-0.58, 0.68)), (17, FUERA), (32, FUERA), (33, DENTRO), *HUYE)
    gesto_ = pista((1, 6.0), (6, 6.0), (8, 78.0), (10, 62.0), (12, 62.0), (14, 88.0), (17, 62.0), (32, 62.0), (33, 6.0))
    hacer_persona(casas[0], VENTANA, "#efe3cb", "#5a3425", "#e0a67c", habla, gesto_, True)
    for i, x, jersey, pelo, piel, a, grados in (
            (0, -VENTANA, "#5f7f96", "#332435", "#be7556", 23, 60.0),
            (1, -VENTANA, "#7d2f3f", "#c99a55", "#eec09a", 23, 118.0),
            (1, VENTANA, "#efe3cb", "#2c2430", "#a9684a", 24, 128.0)):
        hacer_persona(casas[i], x, jersey, pelo, piel, pista(*sale(a - 1), *HUYE), abre(a - 1, grados), False)


def anima_bocinas(casas, giro):
    """Se hinchan al sonar, vibran con el bucle y sueltan los rayos."""
    hincha = (((12, 1.0), (13, 0.88), (15, 1.2), (18, 1.08), (32, 1.08), (33, 1.0)),
              ((23, 1.0), (24, 0.88), (26, 1.2), (29, 1.08), (32, 1.08), (33, 1.0)))
    salidas = (((14, 18), (15, 19), (17, 21)), ((24, 27), (25, 28), (26, 29)))
    for i in (0, 1):
        tiembla, campana = hacer_bocina(casas[i], i)
        talla = pista((1, 1.0), *hincha[i], (59, 1.0), (60, 0.86), (62, 1.2), (65, 1.08), (FIN, 1.08))
        graba(campana, "scale", lambda f, t=talla: (t(f), 2 - t(f) if t(f) < 1 else 1 + (t(f) - 1) * 0.3, t(f)))
        # Cabecea de lado y de arriba abajo; girar sobre su propio eje no se vería.
        vibra, golpea = temblor(48, 58, 15.0), pista((59, 0.0), (60, -11.0), (62, 9.0), (63, -5.0), (65, 0.0))
        graba(tiembla, "rotation_euler", lambda f, i=i, v=vibra, g=golpea: (
            deg(INCLINA + g(f) - 0.45 * abs(v(f))), 0, deg(v(f) * (1 - 2 * i))))
        hacer_aros(tiembla, i, salidas[i])
        hacer_rayos(casas[i], i, giro)
        sacude(casas[i], 59, 65, (0, 4.2 * (1 - 2 * i), 0))
        limites(casas[i], "rotation_euler", Z)


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_telon(escena)
    copa, palomas = hacer_calle(escena)
    casas = [hacer_edificio(escena, i) for i in (0, 1)]
    anima_bocinas(casas, cfg.get("angle", CAMERA[2]) - ESC)
    anima_personas(casas)
    hacer_micro(escena)
    line(escena, COMUN, 0.05, CABLE, "Cable común")
    hacer_pulso(escena)
    hacer_armario(escena)
    hacer_suelto(escena)
    hacer_bolas(escena)
    sacude(copa, 59, 65, (6, 12, 0))
    limites(copa, "rotation_euler", Z)
    for i, p in enumerate(palomas):
        x, y, z = p.location
        brinco = pista((1, 0.0), (12 + i, 0.0), (14 + i, 0.2), (16 + i, 0.0), (59, 0.0),
                       (61, 0.42 - 0.1 * i), (64, 0.0))
        graba(p, "location", lambda f, x=x, y=y, z=z, b=brinco: (x, y, z + b(f)))
    return dict(ACCIONES)
