"""La salida de un rali en porcelana y ámbar (analogía, «imagen · no es el Consorcio»).

Delante, un coche de rali grande y en corte, sin techo: se ven los dos asientos, el volante y la barra antivuelco. Está
ante la barrera de salida. Detrás, el tramo en relieve: una ladera con tres curvas y un testigo pequeño que la
recorre; a la derecha, la torre de control con su farol.

- `reconoce`: el coche avanza despacio hasta la salida mientras el testigo recorre el tramo; caen unas rocas en la
  segunda curva, se paran y lo anotan en la libreta. Se estudia antes de correr.
- `sube`: (corte, sin copiloto y luces en coral) llega el copiloto, sube y se abrocha; luces en menta y motor.
- `canta`: (corte) el copiloto canta la curva y la piloto gira; alguien le tiende otra nota y él sube el cristal.
- `consulta`: (corte, motor apagado) ponen vallas, pero las rocas siguen; la piloto llama a la torre y se enciende el
  farol ámbar. Acaba esperando. La barrera no se levanta en ninguna acción.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas, en la pose anterior a la siguiente)
  reconoce   1 el coche avanza y el testigo pasa la primera curva (frenan en 13)            reposo 15
            16 ruedan tres rocas y se paran en la curva (19, 21 y 23); coral                reposo 28-30
            31 el copiloto lo apunta: marca coral en la libreta (38); ella asiente          reposo 41-44
  sube      45 la piloto prueba el contacto y no arranca (49); llega el copiloto (54)       reposo 56
            57 se abre la puerta (60), sube (64), se cierra (66) y se abrocha (67)          reposo 68
            69 luces en menta (70), motor, humo y faros; pulgar arriba                      reposo 77-80
  canta     81 el copiloto toca la curva en sus notas (85, 88) y la señala (92)             reposo 95
            96 la piloto gira el volante; el coche se inclina y el testigo toma la curva    reposo 108-109
           110 un hombre le tiende otra nota (114); él sube el cristal (118) y niega        reposo 121-124
  consulta 125 caen dos vallas ante las rocas (129, 131), que siguen en coral               reposo 135-136
           137 la piloto coge la radio y llama (141); la señal llega a la torre (146)       reposo 148
           149 se enciende el farol ámbar (151); la barrera no se mueve y esperan           reposo 156-160

Todo cuelga de «Escena», girada como la cámara: x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import acos, atan2, cos, degrees, hypot, pi, radians as deg, sin, sqrt
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ice, ink, line, lit, mint, move, ring
from props import rims, shade, spin, violet, zoom
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA

CAMERA = (7.3, 0.95, 20, 24)
ACCIONES = dict(reconoce=[1, 44], sube=[45, 80], canta=[81, 124], consulta=[125, 160])
# Las rocas ya en la curva; el copiloto, sentado; el cristal, arriba; el farol, encendido.
LATE_ANCHORS = {"curva": 23, "reconoce": 38, "sube": 70, "canta": 118, "consulta": 151}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "copiloto": (-0.4536, -1.4419, 1.6639),
    "piloto": (-0.2769, -0.6699, 1.7189),
    "curva": (0.0733, 1.7576, 1.8853),
    "barrera": (1.876, -1.522, 0.97),
    "torre": (1.621, 1.8032, 2.34),
    "reconoce": (0.004, -1.6153, 1.362),
    "sube": (-0.728, -0.9721, 2.275),
    "canta": (-0.306, -1.8824, 1.428),
    "consulta": (1.621, 1.8032, 3.28),
    "foco": (0.1282, -0.0598, 1.2),
}

S = 0.35  # suelo: la tapa de la peana
GIRO = CAMERA[2]
FIN = ACCIONES["consulta"][1]
BORDES = {f for par in ACCIONES.values() for f in par}

ARENA, ARENA_2, ARENA_3 = "#f3e3bd", "#e8cf98", "#d8b676"
CROMO, CROMO_2 = "#f2a33a", "#d9852a"  # ámbar de la carrocería, en dos tonos
ASFALTO = "#22364f"
ROCA, ROCA_2 = "#e0525a", "#c23f49"
HOJA, HOJA_2 = "#3f8f78", "#2b7561"
PIEL, PIEL_2 = "#be7556", "#e0ab86"

# El coche mira a +x en sus coordenadas, con el origen en el suelo, y está girado RUMBO grados en la escena.
COCHE, RUMBO, K = (-0.5, -1.0), -33, 1.1  # centro, giro y tamaño
PIVOTE = 0.4  # altura del eje de balanceo de la carrocería
RUEDA = 0.34
EJES = (-0.98, 0.98)
CADERA, SITIO = 0.56, 0.36  # altura de la cadera sentada y distancia al eje del coche
VOLANTE, VOL_R, VOL_A = (0.15, SITIO, 0.92), 0.17, -58
PUERTA = (0.5, -0.7, 0)  # bisagra delantera
E, LIBRETA = 1.04, 0.85  # escalas de las personas y de la libreta

# El tramo en relieve: borde bajo, inclinación y medidas. La torre y la barrera.
TRAMO, INCL, TRAMO_W, TRAMO_L = (-0.35, 0.97, 0.85), 52, 2.96, 2.28
TORRE, PISO_T, CABINA = (2.14, 1.14), 1.72, 1.24  # suelo de la cabina y su altura


# Geometría pura (sin Blender) ------------------------------------------------------------------------


def suma(a, b, k=1.0):
    return tuple(p + k * q for p, q in zip(a, b))


def mezcla(a, b, t):
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def largo(v):
    return sqrt(sum(c * c for c in v))


def unidad(v):
    n = max(largo(v), 1e-9)
    return tuple(c / n for c in v)


def gira(v, r):
    """Gira un vector como un objeto de Blender con rotación XYZ `r` (radianes)."""
    x, y, z = v
    c, s = cos(r[0]), sin(r[0])
    y, z = y * c - z * s, y * s + z * c
    c, s = cos(r[1]), sin(r[1])
    x, z = x * c + z * s, -x * s + z * c
    c, s = cos(r[2]), sin(r[2])
    return (x * c - y * s, x * s + y * c, z)


def rumbo_a(v):
    """Rotación que lleva el eje z de una pieza a la dirección `v`."""
    x, y, z = unidad(v)
    return (acos(max(-1, min(1, z))), 0.0, atan2(x, -y) if x * x + y * y > 1e-9 else 0.0)


def curva(*claves):
    """Valor por pose a partir de [(pose, valor, llegada)]. Llegada: "s" suave, "a" acelera, "d" frena, "l" recta."""
    formas = dict(s=lambda t: t * t * (3 - 2 * t), a=lambda t: t * t, d=lambda t: t * (2 - t), l=lambda t: t)

    def valor(f):
        if f <= claves[0][0]:
            return claves[0][1]
        for (f0, a, *_), (f1, b, *forma) in zip(claves, claves[1:]):
            if f <= f1:
                return mezcla(a, b, formas[forma[0] if forma else "s"]((f - f0) / (f1 - f0)))
        return claves[-1][1]

    return valor


def por_accion(*partes):
    """Una función de la pose por acción, en su orden: en cada corte se salta de una a otra. Cada parte es una lista
    de claves, un valor fijo o una función."""
    def funcion(p):
        if isinstance(p, list):
            return curva(*p)
        return p if callable(p) else lambda f: p

    partes = [funcion(p) for p in partes]
    finales = [b for _, b in ACCIONES.values()]
    return lambda f: partes[next(i for i, b in enumerate(finales) if f <= b)](f)


def viaje(*claves):
    """Como `curva`, con puntos que pueden moverse: cada valor es un punto o una función de la pose."""
    return lambda f: curva(*[(a, b(f) if callable(b) else b, *r) for a, b, *r in claves])(f)


def temblor(*golpes):
    """Suma de sacudidas amortiguadas: [(pose del golpe, amplitud)]. Cada una muere en 4 poses."""
    forma = (0.6, 1, -0.6, 0.25, 0)
    return lambda f: sum(a * forma[f - f0] for f0, a in golpes if 0 <= f - f0 <= 4)


def redondea(puntos_, radio):
    """Línea quebrada con los codos en curva: muchos puntos seguidos."""
    sale = [puntos_[0]]
    for a, b, c in zip(puntos_, puntos_[1:], puntos_[2:]):
        u, v = suma(a, b, -1), suma(c, b, -1)
        r = min(radio, largo(u) * 0.49, largo(v) * 0.49)
        p, q = suma(b, unidad(u), r), suma(b, unidad(v), r)
        sale += [mezcla(mezcla(p, b, t / 8), mezcla(b, q, t / 8), t / 8) for t in range(9)]
    return sale + [puntos_[-1]]


def por_la_ruta(ruta, t):
    """Punto y dirección a una fracción `t` del largo de la ruta."""
    tramos = [largo(suma(b, a, -1)) for a, b in zip(ruta, ruta[1:])]
    falta = max(0.0, min(1.0, t)) * sum(tramos)
    for a, b, n in zip(ruta, ruta[1:], tramos):
        if falta <= n and n > 1e-9:
            return mezcla(a, b, falta / n), unidad(suma(b, a, -1))
        falta -= n
    return ruta[-1], unidad(suma(ruta[-1], ruta[-2], -1))


# La carretera del relieve, en coordenadas de la ladera (u a la derecha, v cuesta arriba): tres horquillas.
RUTA = redondea([(1.28, 0.1, 0), (-1.18, 0.16, 0), (-1.18, 0.84, 0), (1.12, 0.9, 0), (1.12, 1.52, 0), (-1.1, 1.5, 0),
                 (-1.1, 2.06, 0), (0.75, 2.06, 0)], 0.34)
ROCAS = ((1.0, 1.06, 0.2), (0.86, 1.36, 0.17), (1.22, 1.33, 0.15))  # (u, v, radio), ya paradas en la segunda curva
CURVA = (1.02, 1.22)


def en_tramo(u, v, w=0.0):
    """De la ladera a la escena."""
    return suma(TRAMO, gira((u, v, w), (deg(INCL), 0, 0)))


def mundo(p):
    """De la escena (girada como la cámara) al mundo."""
    return gira(p, (0, 0, deg(GIRO)))


# El coche: avance por su rumbo, cabeceo (+ hunde el morro), balanceo (+ hacia el lado cercano) y altura --------

avance = por_accion([(1, -0.42), (2, -0.42), (12, 0.0, "l"), (13, 0.0)], 0, 0, 0)
_caida = temblor((19, 1.0), (21, 1.0), (23, 1.0))
_sube_al_coche = temblor((63, 1.0))


def _motor(f):
    """Vibración del motor al arrancar: 71-76, cada vez menor."""
    return {71: 1.0, 72: -0.9, 73: 0.8, 74: -0.6, 75: 0.4, 76: -0.2}.get(f, 0)


_cabeceo = por_accion(
    [(1, 0), (3, -2.6), (6, -0.6), (9, 0.5), (11, 0), (13, 3.6, "d"), (14, -1.2), (15, 0)],
    [(47, 0), (48, 1.0), (49, -0.8), (50, 0), (62, 0), (64, -1.6), (66, 0.5), (67, 0), (69, 0), (71, -3.0), (74, 0)],
    [(96, 0), (98, 1.4), (103, 0), (106, 0)],
    0,
)
_balanceo = por_accion(
    [(1, 0), (5, 1.4), (8, -1.4), (11, 0.6), (13, 0)],
    [(60, 0), (63, 2.6), (65, -1.0), (67, 0)],
    [(96, 0), (97, -1.5), (101, 6.0), (105, -1.2), (107, 0)],
    0,
)


def cabeceo(f):
    return _cabeceo(f) + 0.5 * _caida(f) + 0.8 * _motor(f)


def altura_coche(f):
    return 0.02 * _caida(f) - 0.035 * _sube_al_coche(f) + 0.012 * _motor(f)


def del_coche(p, f):
    """De las coordenadas del coche (origen en el suelo) a la escena, con su suspensión."""
    v = gira((p[0], p[1], p[2] - PIVOTE), (deg(_balanceo(f)), deg(cabeceo(f)), 0))
    v = (v[0] + avance(f), v[1], v[2] + PIVOTE + altura_coche(f))
    return suma((*COCHE, S), gira(v, (0, 0, deg(RUMBO))), K)


giro_volante = por_accion([(1, 0), (4, 14), (8, -12), (12, 0)], 0,
                          [(96, 0), (98, -14), (102, 78), (104, 70), (106, 6), (107, 0)], 0)


def aro_volante(f, angulo):
    """Punto del aro del volante, en el coche. 0 es arriba; + hacia el lado lejano."""
    a = deg(angulo + giro_volante(f))
    return suma(VOLANTE, gira((VOL_R * cos(a), VOL_R * sin(a), 0), (0, deg(VOL_A), 0)))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal, redondeada.
    copiloto y piloto: sus cabezas, sentados (copiloto: falta en 45-63). curva: las rocas (desde 23). barrera: el centro
    de la pluma. torre: la cabina. reconoce: la marca de la libreta (39-44). sube: las luces de la jaula (70-80). canta:
    el cristal subido (118-124). consulta: el farol (151-160)."""
    escena = dict(
        copiloto=del_coche((-0.2, -SITIO, 1.2), 70),
        piloto=del_coche((-0.2, SITIO, 1.25), 70),
        curva=en_tramo(*CURVA, 0.12),
        barrera=BARRERA_CENTRO,
        torre=(*TORRE, PISO_T + 0.62),
        reconoce=del_coche((0.22, -0.42, 0.92), 40),
        sube=del_coche((-0.56, 0, 1.75), 80),
        canta=del_coche((0, -0.72, 0.98), 120),
        consulta=(*TORRE, PISO_T + CABINA + 0.32),
        foco=(0.1, -0.1, 1.2),
    )
    return {k: tuple(round(c, 4) for c in mundo(p)) for k, p in escena.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Animación -------------------------------------------------------------------------------------------


def graba(ob, campo, valor):
    """Escribe `valor(f)` en todas las poses, sin repetir las esperas y siempre en los bordes de cada acción."""

    def limpio(v):
        return round(v, 5) if isinstance(v, (int, float)) else tuple(round(c, 5) for c in v)

    v = [valor(f) for f in range(1, FIN + 1)]
    if campo == "rotation_euler":  # siempre por el camino corto: sin vueltas enteras entre dos poses
        for k in range(1, FIN):
            v[k] = tuple(b - 2 * pi * round((b - a) / (2 * pi)) for a, b in zip(v[k - 1], v[k]))
    v = [limpio(x) for x in v]
    claves = [
        (f, v[f - 1]) for f in range(1, FIN + 1) if f in BORDES or v[f - 1] != v[f - 2] or v[f - 1] != v[f]
    ]
    dict(location=move, rotation_euler=spin, scale=zoom)[campo](ob, *claves)


def visible(ob, *tramos):
    """Solo se ve en los intervalos [(primera, última)]."""
    graba(ob, "scale", lambda f: 1 if any(a <= f <= b for a, b in tramos) else HIDE)


def enciende(ob, *tramos, salto=(0.5, 1.15, 0.96, 1)):
    """Solo se ve en los tramos [(primera pose, última, con salto)]. Con salto, al encenderse crece y se asienta."""

    def tam(f):
        for a, b, con_salto in tramos:
            if a <= f <= b:
                return salto[f - a] if con_salto and f - a < len(salto) else 1
        return HIDE

    graba(ob, "scale", tam)


class Persona:
    """Persona con las proporciones de `piezas.persona` y cadera, rodillas, codos y cuello articulados. La raíz está en
    la cadera: de pie, su altura sale del pie más bajo; sentada, la da el asiento. Cada mano va a un punto de la escena,
    así toca lo que lleva."""

    HUESO = 0.23

    def __init__(self, parent, nombre, chaqueta, pelo, piel=PIEL, escala=E, detalle=ice):
        self.e = escala
        self.raiz = group(nombre, parent)
        c = self.cuerpo = group("Cuerpo", self.raiz, (0, 0, -0.48 * escala), Z, escala)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Muslo", c, (s * 0.1, 0, 0.48))
            ball(p, Z, 0.09, CARA)
            cyl(p, (0, 0, -0.12), 0.08, 0.24, CARA, 0.02, top=0.09)
            r = group("Pantorrilla", p, (0, 0, -0.24))
            ball(r, Z, 0.08, CARA)
            cyl(r, (0, 0, -0.1), 0.074, 0.2, CARA, 0.02, top=0.08)
            box(r, (0, -0.04, -0.2), (0.15, 0.24, 0.08), ink, 0.035)
            self.piernas.append((p, r))
        cyl(c, (0, 0, 0.68), 0.22, 0.46, chaqueta, 0.08, top=0.18)
        cyl(c, (0, 0, 0.5), 0.222, 0.05, CARA, 0.015)
        box(c, (0, -0.192, 0.79), (0.1, 0.03, 0.2), detalle, 0.012)
        for s in (-1, 1):
            b, a = group("Brazo", c, (s * 0.24, -0.02, 0.86)), group("Antebrazo", c)
            ball(b, Z, 0.078, chaqueta)
            cyl(b, (0, 0, self.HUESO / 2), 0.064, self.HUESO, chaqueta, 0.02)
            ball(a, Z, 0.066, chaqueta)
            cyl(a, (0, 0, self.HUESO * 0.45), 0.06, self.HUESO * 0.9, chaqueta, 0.02)
            ball(a, (0, 0, self.HUESO), 0.074, piel)
            self.brazos.append((b, a))
        cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
        h = self.cabeza = group("Cabeza", c, (0, 0, 0.98))
        ball(h, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(h, (0, 0.06, 0.21), (0.21, 0.17, 0.2), pelo)
        for s in (-1, 1):
            ball(h, (s * 0.075, -0.18, 0.15), (0.022, 0.014, 0.03), ink)

    def anda(self, sitio, giro, inclina, mira, paso=lambda f: 0, suelo=lambda f: S, asiento=None, piernas=None):
        """sitio (x, y) de pie, giro, inclinación, punto de la escena al que mira, apertura de piernas y altura del
        suelo. `asiento(f)`: (cuánto está sentada, punto de la cadera). `piernas(f)`: muslo y rodilla, sentada."""
        self.giro, self.inclina = giro, inclina

        def angulos(f, s):
            m = s * paso(f)
            k = abs(m) * (0.9 if m < 0 else 0.25)
            t = asiento(f)[0] if asiento else 0
            return mezcla((m, k), piernas(f), t) if piernas and t else (m, k)

        def hondo(f, s):
            m, k = angulos(f, s)
            a = deg(m - k)
            return 0.24 * cos(deg(m)) + 0.24 * cos(a) + max(-0.16 * sin(a), 0.08 * sin(a))

        def cadera(f):
            t, p = asiento(f) if asiento else (0, None)
            if t >= 1:
                return p
            de_pie = (*sitio(f), suelo(f) + self.e * max(hondo(f, -1), hondo(f, 1)))
            return mezcla(de_pie, p, t) if t else de_pie

        self.cadera = cadera
        graba(self.raiz, "location", cadera)
        graba(self.raiz, "rotation_euler", self.vuelta)

        def cuello(f):
            x, y, z = self.dentro(mira(f), f)
            lado = max(-68, min(68, degrees(atan2(x, -y))))
            return (deg(max(-28, min(28, degrees(atan2(1.13 - z, hypot(x, y)))))), 0.0, deg(lado))

        graba(self.cabeza, "rotation_euler", cuello)
        for s, (p, r) in zip((-1, 1), self.piernas):
            graba(p, "rotation_euler", lambda f, s=s: (deg(-angulos(f, s)[0] - inclina(f)), 0, 0))
            graba(r, "rotation_euler", lambda f, s=s: (deg(angulos(f, s)[1]), 0, 0))

    def vuelta(self, f):
        return (deg(self.inclina(f)), 0, deg(self.giro(f)))

    def punto(self, p, f):
        """Punto del cuerpo (sin escalar, con el origen entre los pies) en la escena."""
        return suma(self.cadera(f), gira((self.e * p[0], self.e * p[1], self.e * (p[2] - 0.48)), self.vuelta(f)))

    def dentro(self, p, f):
        """Punto de la escena en el cuerpo: la inversa de `punto`."""
        r = self.vuelta(f)
        x, y, z = gira(gira(suma(p, self.cadera(f), -1), (0, 0, -r[2])), (-r[0], 0, 0))
        return (x / self.e, y / self.e, z / self.e + 0.48)

    def mano(self, i, destino, codo=(0.8, 0.25, -0.55)):
        """`destino(f)`: punto de la escena que toca la mano `i` (0, la derecha; 1, la izquierda). `codo`: hacia dónde
        dobla, con x hacia fuera."""
        s = (-1, 1)[i]
        hombro = (s * 0.24, -0.02, 0.86)

        def huesos(f):
            d = suma(self.dentro(destino(f), f), hombro, -1)
            n = max(largo(d), 0.12)
            u = unidad(d)
            k = max(1.0, n / (2 * self.HUESO))  # si no llega, se estira lo justo
            h = self.HUESO * k
            fuera = (s * codo[0], codo[1], codo[2])
            fuera = unidad(suma(fuera, u, -sum(a * b for a, b in zip(fuera, u))))
            c = suma(suma(hombro, u, n / 2), fuera, sqrt(max(h * h - n * n / 4, 0)))
            return c, rumbo_a(suma(c, hombro, -1)), rumbo_a(suma(suma(hombro, u, n), c, -1)), k

        brazo, ante = self.brazos[i]
        graba(brazo, "rotation_euler", lambda f: huesos(f)[1])
        graba(brazo, "scale", lambda f: (1, 1, huesos(f)[3]))
        graba(ante, "location", lambda f: huesos(f)[0])
        graba(ante, "rotation_euler", lambda f: huesos(f)[2])
        graba(ante, "scale", lambda f: (1, 1, huesos(f)[3]))


# Piezas ----------------------------------------------------------------------------------------------


def cinta(par, pts, ancho, alto, color, z=0.0):
    """Franja plana que sigue una línea: un tubo aplastado."""
    g = group("Cinta", par, (0, 0, z), Z, (1, 1, alto / ancho))
    return line(g, pts, ancho / 2, color)


def casco(p, color, franja):
    """Casco abierto con visera, franja y micrófono."""
    h = p.cabeza
    ball(h, (0, 0.055, 0.2), (0.24, 0.2, 0.225), color)
    ball(h, (0, 0.055, 0.2), (0.06, 0.205, 0.232), franja)
    box(h, (0, -0.15, 0.315), (0.3, 0.12, 0.03), CARA, 0.012, (deg(14), 0, 0))
    for s in (-1, 1):
        cyl(h, (s * 0.215, 0.0, 0.14), 0.07, 0.05, CARA, 0.012, (0, pi / 2, 0), n=24)
    line(h, [(-0.21, -0.02, 0.1), (-0.17, -0.15, 0.04), (-0.07, -0.2, 0.05)], 0.012, CARA, soft=True)
    ball(h, (-0.07, -0.2, 0.05), 0.022, ink, n=12)


def arnes(p, color):
    """Cinturón de cuatro puntos, sobre el pecho."""
    g = group("Arnés", p.cuerpo)
    for s in (-1, 1):
        box(g, (s * 0.1, -0.19, 0.78), (0.055, 0.035, 0.3), color, 0.01, (deg(-5), deg(s * -6), 0))
        box(g, (s * 0.1, -0.205, 0.575), (0.16, 0.03, 0.05), color, 0.01, (0, deg(s * 14), deg(s * 22)))
    cyl(g, (0, -0.225, 0.61), 0.055, 0.035, brass(gold), 0.01, FRONT, n=24)
    return g


def hacer_rueda(par, x, lado):
    """Rueda con neumático, llanta de cinco radios y tuerca. Devuelve el eje que la orienta y el que la hace rodar."""
    eje = group("Mangueta", par, (x, lado * 0.71, RUEDA))
    r = group("Rueda", eje)
    cyl(r, Z, RUEDA, 0.25, "#16202f", 0.05, FRONT, n=56)
    for k in range(16):  # tacos
        a = 2 * pi * k / 16
        box(r, (0.325 * cos(a), 0, 0.325 * sin(a)), (0.03, 0.24, 0.05), ink, 0.008, (0, -a, 0))
    for s in (-1, 1):
        cyl(r, (0, s * 0.118, 0), 0.225, 0.03, rims, 0.008, FRONT, n=48)
        cyl(r, (0, s * 0.13, 0), 0.19, 0.02, CARA, 0.006, FRONT, n=40)
        for k in range(5):
            a = 2 * pi * k / 5 + 0.3
            box(r, (0.1 * cos(a), s * 0.142, 0.1 * sin(a)), (0.2, 0.03, 0.06), PORCELANA, 0.01, (0, -a, 0))
        cyl(r, (0, s * 0.15, 0), 0.055, 0.04, brass(gold), 0.01, FRONT, n=20)
    return eje, r


def hacer_asiento(par, y):
    """Baquet azul marino con costados, cabecero y ribete."""
    g = group("Asiento", par, (-0.2, y, 0))
    box(g, (0.02, 0, 0.4), (0.46, 0.46, 0.14), CELESTE, 0.05)
    box(g, (-0.3, 0, 0.78), (0.13, 0.46, 0.74), CELESTE, 0.055, (0, deg(-6), 0))
    box(g, (-0.335, 0, 1.2), (0.11, 0.26, 0.2), CARA, 0.045, (0, deg(-6), 0))
    for s in (-1, 1):
        box(g, (-0.24, s * 0.225, 0.74), (0.16, 0.05, 0.5), CARA, 0.022, (0, deg(-6), 0))
        box(g, (0.05, s * 0.225, 0.44), (0.4, 0.05, 0.12), CARA, 0.022)
        box(g, (-0.24, s * 0.09, 1.0), (0.05, 0.06, 0.16), amber, 0.012, (0, deg(-6), 0))
    for k in range(3):
        box(g, (-0.232, 0, 0.6 + k * 0.12), (0.02, 0.3, 0.02), NIEBLA, 0.006, (0, deg(-6), 0))


def hacer_coche(escena):
    """El coche de rali. Devuelve sus partes animables."""
    g = group("Coche", escena, (*COCHE, S), (0, 0, deg(RUMBO)), K)
    ruedas = [(x > 0, *hacer_rueda(g, x, lado)) for x in EJES for lado in (-1, 1)]
    for x in EJES:
        cyl(g, (x, 0, RUEDA), 0.04, 1.2, rims, 0.01, FRONT, n=20)
    suspension = group("Carrocería", g)
    c = group("Caja", suspension, (0, 0, -PIVOTE))

    # Bajos, morro y zaga.
    box(c, (0, 0, 0.21), (2.7, 1.16, 0.1), CARA, 0.03)
    box(c, (1.0, 0, 0.5), (0.92, 1.26, 0.5), CROMO, 0.12)
    box(c, (0.98, 0, 0.73), (0.86, 1.14, 0.1), CROMO, 0.045, (0, deg(5), 0))
    box(c, (-1.03, 0, 0.53), (0.84, 1.26, 0.56), CROMO, 0.12)
    for x, w in ((1.0, 0.94), (-1.03, 0.86)):  # franja de porcelana de morro a cola
        box(c, (x, 0, 0.5 if x > 0 else 0.53), (w, 0.3, 0.515 if x > 0 else 0.575), PORCELANA, 0.12)
    box(c, (0.98, 0, 0.735), (0.87, 0.3, 0.104), PORCELANA, 0.045, (0, deg(5), 0))
    for s in (-1, 1):  # rejillas del capó
        for k in range(3):
            box(c, (0.82 + k * 0.1, s * 0.36, 0.795 - k * 0.008), (0.045, 0.26, 0.02), CARA, 0.008, (0, deg(5), 0))
    # Frente: rejilla, faros, parachoques y gancho.
    box(c, (1.455, 0, 0.56), (0.03, 0.62, 0.2), CARA, 0.012)
    for k in range(4):
        box(c, (1.472, 0, 0.5 + k * 0.04), (0.012, 0.56, 0.014), rims, 0.004)
    for s in (-1, 1):
        cyl(c, (1.45, s * 0.46, 0.58), 0.125, 0.07, CARA, 0.015, (0, pi / 2, 0), n=36)
        cyl(c, (1.487, s * 0.46, 0.58), 0.1, 0.02, NIEBLA, 0.006, (0, pi / 2, 0), n=32)
        ring(c, (1.49, s * 0.46, 0.58), 0.11, 0.014, brass(gold), rot=(0, pi / 2, 0))
    box(c, (1.48, 0, 0.3), (0.12, 1.3, 0.15), PORCELANA, 0.05)
    ring(c, (1.56, 0.3, 0.3), 0.045, 0.014, brass(gold), rot=(pi / 2, 0, 0))
    faros = group("Faros encendidos", c, (1.5, 0, 0.58))
    for s in (-1, 1):
        cyl(faros, (0, s * 0.46, 0), 0.105, 0.025, lit("#fff1c4", 2.6), 0.008, (0, pi / 2, 0), n=32)
    # Trasera: parachoques, pilotos, faldillas, escape y rueda de repuesto.
    box(c, (-1.46, 0, 0.32), (0.11, 1.24, 0.14), PORCELANA, 0.045)
    for s in (-1, 1):
        box(c, (-1.455, s * 0.48, 0.6), (0.03, 0.18, 0.12), "#ffcf7d", 0.012)
        box(c, (-1.34, s * 0.71, 0.2), (0.03, 0.24, 0.26), CARA, 0.01)
    cyl(c, (-1.5, -0.34, 0.2), 0.05, 0.24, rims, 0.012, (0, pi / 2, 0), n=24)
    cyl(c, (-1.0, 0, 0.87), 0.29, 0.15, "#16202f", 0.045, (0, deg(8), 0), n=48)
    cyl(c, (-1.0, 0, 0.945), 0.16, 0.03, PORCELANA, 0.008, (0, deg(8), 0), n=36)
    cyl(c, (-1.0, 0, 0.965), 0.05, 0.04, brass(gold), 0.01, (0, deg(8), 0), n=20)
    for s in (-1, 1):
        box(c, (-1.0, s * 0.16, 0.95), (0.62, 0.05, 0.03), amber, 0.01, (0, deg(8), 0))
    # Aletas y pasos de rueda.
    for x in EJES:
        for s in (-1, 1):
            cyl(c, (x, s * 0.625, 0.42), 0.36, 0.03, ink, 0.006, FRONT, n=48)
            g_a = group("Aleta", c, (x, s * 0.7, 0.37), Z, (1, 2.6, 1))
            ring(g_a, Z, 0.4, 0.045, CROMO_2, a0=deg(4), a1=deg(176), rot=FRONT)
    # Lado lejano entero y lado cercano en corte: estribo y montantes con el canto claro.
    box(c, (-0.03, 0.655, 0.54), (1.1, 0.07, 0.56), CROMO, 0.025)
    box(c, (-0.03, 0.655, 0.83), (1.1, 0.09, 0.035), PORCELANA, 0.012)
    box(c, (-0.03, -0.64, 0.24), (1.1, 0.12, 0.09), CROMO_2, 0.025)
    box(c, (-0.03, -0.64, 0.29), (1.08, 0.1, 0.014), brass(gold), 0.005)
    for x in (-0.6, 0.555):
        box(c, (x, -0.645, 0.54), (0.07, 0.07, 0.56), PORCELANA, 0.02)
    # Redondel de la puerta trasera, vacío: sin dorsal.
    for s in (-1, 1):
        cyl(c, (-1.02, s * 0.635, 0.63), 0.1, 0.02, PORCELANA, 0.005, FRONT, n=36)
    # Jaula, parabrisas sin cristal y barra de luces.
    line(c, redondea([(-0.62, -0.6, 0.78), (-0.62, -0.56, 1.56), (-0.62, 0.56, 1.56), (-0.62, 0.6, 0.78)], 0.16), 0.036,
         PORCELANA)
    line(c, redondea([(0.58, -0.58, 0.8), (0.48, -0.54, 1.1), (0.48, 0.54, 1.1), (0.58, 0.58, 0.8)], 0.08), 0.024,
         PORCELANA)
    for s in (-1, 1):
        line(c, [(-0.62, s * 0.54, 1.42), (-1.24, s * 0.5, 0.8)], 0.028, PORCELANA)
        ball(c, (-0.62, s * 0.545, 1.42), 0.044, brass(gold), n=14)
    luces = {"coral": group("Luces coral", c), "menta": group("Luces menta", c)}
    for k in range(3):
        y = -0.3 + 0.3 * k
        cyl(c, (-0.62, y, 1.62), 0.028, 0.08, CARA, 0.006, n=16)
        cyl(c, (-0.62, y, 1.75), 0.125, 0.11, CARA, 0.02, (0, pi / 2, 0), n=36)
        cyl(c, (-0.56, y, 1.75), 0.102, 0.02, NIEBLA, 0.006, (0, pi / 2, 0), n=32)
        for nombre, color in (("coral", coral), ("menta", mint)):
            cyl(luces[nombre], (-0.545, y, 1.75), 0.108, 0.03, lit(color, 2.4), 0.008, (0, pi / 2, 0), n=32)
            cyl(luces[nombre], (-0.62, y, 1.75), 0.13, 0.05, lit(color, 2.0), 0.012, (0, pi / 2, 0), n=32)
    # Salpicadero, volante, palanca y radio.
    box(c, (0.44, 0.28, 0.82), (0.3, 0.64, 0.2), CARA, 0.04)
    box(c, (0.5, -0.32, 0.66), (0.18, 0.56, 0.1), CARA, 0.03)  # el lado del copiloto, bajo: deja sitio a las notas
    box(c, (0.57, 0, 0.6), (0.04, 1.2, 0.4), CARA, 0.012)
    for y in (0.27, 0.45):
        cyl(c, (0.288, y, 0.86), 0.065, 0.02, NIEBLA, 0.006, (0, pi / 2, 0), n=28)
    contacto = group("Contacto", c, (0.28, 0.1, 0.84))
    cyl(contacto, (-0.01, 0, 0), 0.04, 0.03, brass(gold), 0.008, (0, pi / 2, 0), n=20)
    box(contacto, (-0.045, 0, 0), (0.05, 0.02, 0.07), ice, 0.006)
    box(c, (0.28, 0.02, 0.76), (0.05, 0.1, 0.07), shade, 0.014)
    cyl(c, (0.08, 0, 0.4), 0.02, 0.3, rims, 0.006, (0, deg(12), 0), n=16)
    ball(c, (0.11, 0, 0.57), 0.045, amber, n=16)
    columna = group("Columna", c, VOLANTE, (0, deg(VOL_A), 0))
    cyl(columna, (0, 0, -0.1), 0.03, 0.2, rims, 0.008, n=16)
    volante = group("Volante", columna)
    ring(volante, Z, VOL_R, 0.026, ink)
    for a in (0, 120, 240):
        box(volante, (0.08 * cos(deg(a)), 0.08 * sin(deg(a)), 0), (0.16, 0.04, 0.025), rims, 0.008, (0, 0, deg(a)))
    box(volante, (VOL_R, 0, 0), (0.06, 0.07, 0.06), amber, 0.015)
    cyl(volante, (0, 0, 0.01), 0.045, 0.05, brass(gold), 0.012, n=24)
    for y in (-SITIO, SITIO):
        hacer_asiento(c, y)
    # Antena de la radio.
    cyl(c, (-1.3, 0.5, 1.3), 0.012, 0.98, CARA, 0.003, n=12)
    ball(c, (-1.3, 0.5, 1.8), 0.035, co, n=14)

    # La puerta del copiloto: bisagra en el origen; el cristal sube desde dentro de la hoja.
    p = group("Puerta", c, PUERTA)
    box(p, (-0.53, 0, 0.54), (1.04, 0.085, 0.5), CROMO, 0.03)
    box(p, (-0.53, -0.044, 0.5), (0.8, 0.014, 0.16), PORCELANA, 0.006)
    box(p, (-0.53, 0.044, 0.52), (0.84, 0.014, 0.32), CARA, 0.006)
    box(p, (-0.86, -0.055, 0.69), (0.18, 0.04, 0.045), brass(gold), 0.014)
    for z in (0.38, 0.7):
        cyl(p, (0, -0.02, z), 0.03, 0.1, brass(gold), 0.008, n=16)
    for s in (-1, 1):
        box(p, (-0.53, s * 0.033, 0.8), (1.0, 0.02, 0.025), PORCELANA, 0.006)
    cristal = group("Cristal", p)
    box(cristal, Z, (0.92, 0.03, 0.38), lit("#a9dcec", 0.35), 0.012)
    box(cristal, (0, 0, 0.185), (0.92, 0.034, 0.02), ice, 0.006)
    for dx, w in ((-0.16, 0.07), (-0.02, 0.03)):
        box(cristal, (dx, -0.016, 0), (w, 0.006, 0.36), ice, 0.002, (0, deg(24), 0))
    return dict(grupo=g, ruedas=ruedas, suspension=suspension, caja=c, faros=faros, luces=luces, contacto=contacto,
                volante=volante, puerta=p, cristal=cristal)


# La barrera: poste en el lado lejano y pluma que cruza por delante del morro.
_MORRO = gira((2.045, 0, 0), (0, 0, deg(RUMBO)))
_CRUZA = gira((0, 1, 0), (0, 0, deg(RUMBO)))
BARRERA_POSTE = (COCHE[0] + _MORRO[0] + 0.95 * _CRUZA[0], COCHE[1] + _MORRO[1] + 0.95 * _CRUZA[1])
BARRERA_Z = S + 0.62
BARRERA_CENTRO = (COCHE[0] + _MORRO[0] + 0.05 * _CRUZA[0], COCHE[1] + _MORRO[1] + 0.05 * _CRUZA[1], BARRERA_Z)


def hacer_barrera(escena):
    """Barrera de salida bajada: armario, contrapeso y pluma a franjas que descansa en una horquilla."""
    x, y = BARRERA_POSTE
    g = group("Barrera", escena, (x, y, 0), (0, 0, deg(RUMBO - 90)))  # +x local: hacia quien mira
    box(g, (0, 0, S + 0.03), (0.36, 0.34, 0.06), CARA, 0.015)
    box(g, (0, 0.02, S + 0.34), (0.26, 0.24, 0.58), PORCELANA, 0.04)
    box(g, (0, 0.02, S + 0.66), (0.3, 0.28, 0.06), CELESTE, 0.02)
    ball(g, (0, 0.02, S + 0.72), (0.07, 0.07, 0.075), amber, n=20)
    cyl(g, (0, -0.12, BARRERA_Z - 0.06), 0.07, 0.08, brass(gold), 0.014, FRONT, n=28)
    pluma = group("Pluma", g, (0, -0.18, BARRERA_Z - 0.06))
    box(pluma, (-0.2, 0, 0), (0.26, 0.1, 0.18), CARA, 0.025)
    for k in range(8):
        box(pluma, (0.12 + k * 0.2, 0, 0), (0.205, 0.075, 0.125), (CROMO, PORCELANA)[k % 2], 0.012)
    cyl(pluma, (0.98, -0.045, 0), 0.1, 0.02, PORCELANA, 0.005, FRONT, n=32)  # señal de alto, sin texto
    box(pluma, (0.98, -0.06, 0), (0.14, 0.016, 0.045), CARA, 0.006)
    box(g, (1.62, -0.18, S + 0.02), (0.2, 0.2, 0.04), CARA, 0.012)
    cyl(g, (1.62, -0.18, S + 0.23), 0.03, 0.42, rims, 0.008, n=20)
    box(g, (1.62, -0.18, BARRERA_Z - 0.135), (0.06, 0.16, 0.03), brass(gold), 0.008)
    return pluma


def arbol(par, u, v, k, color):
    g = group("Árbol", par, (u, v, 0), (deg(-INCL * 0.75), 0, 0), k)
    cyl(g, (0, 0, 0.05), 0.03, 0.12, "#7a4e2c", 0.006, n=14)
    for z, r in ((0.17, 0.13), (0.27, 0.1), (0.36, 0.065)):
        cyl(g, (0, 0, z), r, 0.15, color, 0.01, n=24, top=0.012)


def hacer_tramo(escena):
    """La ladera con su carretera de tres curvas, meta, rocas y vallas. Devuelve sus partes animables."""
    x, y, z = TRAMO
    for k in range(7):  # cuerpo del monte: capas como las de un mapa de alturas
        z1 = 0.55 + k * 0.3
        frente = y + max(0.0, (z1 + 0.12 - z) / sin(deg(INCL)) * cos(deg(INCL))) + 0.1
        fondo = min(2.38, sqrt(3.04 ** 2 - (abs(x) + TRAMO_W / 2 - 0.1) ** 2))
        if fondo - frente > 0.08:
            box(escena, (x, (frente + fondo) / 2, z1), (TRAMO_W - 0.14, fondo - frente, 0.29),
                (ARENA_3, ARENA_2)[k % 2], 0.04)
    g = group("Tramo", escena, TRAMO, (deg(INCL), 0, 0))
    box(g, (0, TRAMO_L / 2, -0.08), (TRAMO_W, TRAMO_L, 0.14), ARENA, 0.05)
    box(g, (0, -0.015, -0.1), (TRAMO_W - 0.06, 0.05, 0.16), brass(gold), 0.015)
    for u, v, w, h, n in ((-0.1, 0.5, 1.5, 0.26, 2), (0.1, 1.2, 1.35, 0.24, 2), (-0.15, 1.78, 1.2, 0.2, 1),
                          (1.3, 1.86, 0.34, 0.4, 2)):  # lomas entre curvas
        for k in range(n):
            box(g, (u, v, 0.02 + k * 0.05), (w - k * 0.3, h - k * 0.09, 0.06), (ARENA_2, ARENA_3)[k % 2], 0.028)
    cinta(g, RUTA, 0.4, 0.05, PORCELANA, 0.0)
    cinta(g, RUTA, 0.33, 0.07, ASFALTO, 0.006)
    for k in range(34):
        p, d = por_la_ruta(RUTA, (k + 0.5) / 34)
        box(g, (p[0], p[1], 0.042), (0.12, 0.026, 0.012), ice, 0.004, (0, 0, atan2(d[1], d[0])))
    for cu, cv, lado in ((-0.97, 0.5, -1), (0.91, 1.21, 1), (-0.9, 1.78, -1)):  # bordillos a franjas en las curvas
        for k in range(7):
            a = deg(-63 + k * 21)
            px, py = cu + lado * 0.43 * cos(a), cv + (0.56 if cv < 1.7 else 0.5) * sin(a)
            box(g, (px, py, 0.045), (0.07, 0.165, 0.07), (CROMO, PORCELANA)[k % 2], 0.016, (0, 0, lado * a))
    for u, v, k, c in ((-0.62, 0.52, 1.0, HOJA), (-0.3, 0.5, 0.8, HOJA_2), (0.35, 0.52, 0.9, HOJA),
                       (-0.3, 1.2, 1.0, HOJA_2),
                       (0.02, 1.2, 0.8, HOJA), (-0.55, 1.78, 0.85, HOJA), (1.3, 1.88, 1.0, HOJA_2), (1.36, 0.55, 0.75,
                           HOJA),
                       (-1.4, 1.2, 0.8, HOJA_2)):
        arbol(g, u, v, k, c)
    # Meta: dos postes y un damero.
    m = group("Meta", g, (0.82, 2.06, 0), (deg(-INCL), 0, 0))
    for s in (-1, 1):
        cyl(m, (s * 0.24, 0, 0.2), 0.02, 0.42, rims, 0.005, n=14)
    for i in range(6):
        for j in range(2):
            box(m, (-0.2 + i * 0.08, 0, 0.34 + j * 0.08), (0.08, 0.03, 0.08), (CARA, ice)[(i + j) % 2], 0.004)
    # Flechas de aviso de la primera curva: se encienden cuando el copiloto la canta.
    avisos = []
    for k in range(3):
        a = group("Flecha de curva", g, (-1.36, 0.28 + k * 0.22, 0.12), (deg(-INCL), 0, 0))
        box(a, (0, 0.012, 0), (0.2, 0.03, 0.2), CARA, 0.014)
        for s in (-1, 1):
            box(a, (0.0, -0.008, s * 0.036), (0.12, 0.02, 0.035), rims, 0.008, (0, deg(s * 42), 0))
        luz = group("Flecha encendida", a)
        for s in (-1, 1):
            box(luz, (0.0, -0.012, s * 0.036), (0.13, 0.03, 0.045), lit(amber, 2.4), 0.008, (0, deg(s * 42), 0))
        box(luz, (0, 0.012, 0), (0.22, 0.026, 0.22), lit(amber, 1.0), 0.014)
        avisos.append(luz)
    # Zona de la curva cortada, rocas y vallas.
    halo = group("Curva en coral", g, (*CURVA, 0.0))
    ring(group("Aro", halo, (0, 0, 0.05), Z, (1, 1, 0.5)), Z, 0.44, 0.04, lit(coral, 2.2))
    rocas = []
    for i, (_, _, r) in enumerate(ROCAS):
        b = group("Roca", g)
        for j, (rot, k, c) in enumerate((((20, 35, 10), 1.25, ROCA), ((55, 10, 40), 1.18, ROCA_2),
                                         ((5, 60, 70), 1.2, ROCA))):
            box(b, Z, (r * k, r * k * 1.08, r * k), lit(c, 0.35) if j != 1 else c, r * 0.22,
                tuple(deg(q + 25 * i) for q in rot))
        rocas.append(b)
    vallas = []
    for k in range(2):
        b = group("Valla", g)
        v = group("De pie", b, Z, (deg(-INCL), 0, 0))
        for s in (-1, 1):
            box(v, (s * 0.2, 0, 0.14), (0.035, 0.05, 0.3), rims, 0.01)
            box(v, (s * 0.2, 0, 0.01), (0.05, 0.16, 0.03), CARA, 0.01)
        for j in range(5):
            box(v, (-0.2 + j * 0.1, -0.03, 0.23), (0.1, 0.03, 0.12), (CROMO, PORCELANA)[j % 2], 0.008)
        ball(v, (0.2, 0, 0.33), 0.035, amber, n=14)
        vallas.append(b)
    # Testigo: un coche diminuto del mismo color.
    t = group("Testigo", g)
    box(t, (0, 0, 0.085), (0.36, 0.19, 0.085), CROMO, 0.03)
    box(t, (-0.03, 0, 0.145), (0.17, 0.16, 0.07), PORCELANA, 0.025)
    box(t, (0.12, 0, 0.132), (0.1, 0.07, 0.012), PORCELANA, 0.004)
    for sx in (-0.11, 0.11):
        for sy in (-0.095, 0.095):
            cyl(t, (sx, sy, 0.055), 0.052, 0.045, ink, 0.01, FRONT, n=20)
    return dict(avisos=avisos, halo=halo, rocas=rocas, vallas=vallas, testigo=t)


def hacer_torre(escena):
    """Torre de control: fuste de porcelana, escalera, balcón, cabina abierta y farol. Devuelve sus partes animables."""
    g = group("Torre", escena, (*TORRE, 0))
    cyl(g, (0, 0, S + 0.05), 0.5, 0.1, CARA, 0.025, n=56)
    cyl(g, (0, 0, (S + PISO_T) / 2), 0.34, PISO_T - S - 0.1, PORCELANA, 0.03, n=56, top=0.27)
    for z in (0.85, 1.35):
        cyl(g, (0, 0, z), 0.335 - (z - 0.85) * 0.05, 0.05, CELESTE, 0.012, n=56)
    box(g, (0, -0.315, 0.66), (0.24, 0.05, 0.42), CARA, 0.02)
    ball(g, (0.07, -0.35, 0.64), 0.02, brass(gold), n=12)
    for z in (1.05, 1.42):
        box(g, (0, -0.3, z), (0.13, 0.05, 0.2), lit("#ffd27a", 0.9), 0.014)
        box(g, (0, -0.33, z), (0.016, 0.014, 0.2), CARA, 0.004)
    cyl(g, (0, 0, PISO_T - 0.1), 0.34, 0.1, CELESTE, 0.02, n=56, top=0.52)
    cyl(g, (0, 0, PISO_T - 0.025), 0.56, 0.05, PORCELANA, 0.015, n=64)
    ring(g, (0, 0, PISO_T + 0.34), 0.5, 0.02, brass(gold))
    ring(g, (0, 0, PISO_T + 0.18), 0.5, 0.01, rims)
    for k in range(12):
        a = 2 * pi * k / 12
        cyl(g, (0.5 * cos(a), 0.5 * sin(a), PISO_T + 0.17), 0.012, 0.34, rims, 0.003, n=10)
    for a in (40, 140, 220, 320):
        cyl(g, (0.42 * cos(deg(a)), 0.42 * sin(deg(a)), PISO_T + CABINA / 2), 0.03, CABINA, CARA, 0.006, n=16)
    techo = PISO_T + CABINA + 0.02
    cyl(g, (0, 0, techo), 0.58, 0.07, CELESTE, 0.02, n=64)
    cyl(g, (0, 0, techo + 0.07), 0.5, 0.09, PORCELANA, 0.02, n=56, top=0.22)
    # Farol: zócalo, jaula y luz.
    f = group("Farol", g, (0, 0, techo + 0.11), Z, 1.35)
    cyl(f, (0, 0, 0.02), 0.15, 0.05, CARA, 0.012, n=36)
    cyl(f, (0, 0, 0.14), 0.105, 0.2, "#8a6a3a", 0.03, n=32)
    for k in range(4):
        a = pi / 4 + k * pi / 2
        cyl(f, (0.125 * cos(a), 0.125 * sin(a), 0.14), 0.012, 0.22, CARA, 0.003, n=10)
    cyl(f, (0, 0, 0.275), 0.16, 0.07, CARA, 0.014, n=36, top=0.05)
    luz = group("Farol encendido", f, (0, 0, 0.14))
    cyl(luz, Z, 0.118, 0.2, lit(amber, 4.0), 0.03, n=36)
    rayos = group("Destellos", luz, (0, -0.05, 0))
    for a in (-26, 0, 26, 154, 180, 206):
        a = deg(a)
        box(rayos, (0.31 * cos(a), 0, 0.26 * sin(a)), (0.2, 0.03, 0.045), lit(amber, 3.0), 0.01, (0, -a, 0))
    aro = group("Cornisa encendida", g, (0, 0, techo))
    ring(aro, Z, 0.585, 0.03, lit(amber, 2.2))
    return luz, rayos, aro


def hacer_libreta(escena):
    """Libreta de notas abierta: dos páginas, espiral y el trazado de la curva. Devuelve la marca que se apunta."""
    g = group("Libreta", escena, Z, Z, LIBRETA)
    box(g, (0, 0, -0.02), (0.64, 0.44, 0.03), CARA, 0.012)
    for s in (-1, 1):
        box(g, (s * 0.155, 0, 0.004), (0.29, 0.4, 0.03), PORCELANA, 0.01, (0, deg(s * 3), 0))
    for k in range(6):
        ring(g, (0, -0.15 + k * 0.06, 0.022), 0.022, 0.006, brass(gold), rot=FRONT)
    traza = redondea([(-0.2, -0.17, 0.024), (-0.06, -0.17, 0.024), (-0.06, -0.06, 0.024), (-0.26, -0.06, 0.024),
                      (-0.26, 0.05, 0.024), (-0.06, 0.05, 0.024), (-0.06, 0.16, 0.024), (-0.24, 0.16, 0.024)], 0.055)
    line(g, traza, 0.022, CARA)
    line(g, [(x, y, z + 0.019) for x, y, z in traza], 0.005, PORCELANA)  # el eje: es una carretera, no una letra
    for x, y, z in (traza[0], traza[-1]):
        cyl(g, (x, y, z), 0.032, 0.05, amber, 0.006, n=20)
    for k, w in enumerate((0.2, 0.15)):
        box(g, (0.06 + w / 2, 0.14 - k * 0.07, 0.022), (w, 0.026, 0.008), rims, 0.003)
    marca = group("Marca coral", g, (0.16, -0.08, 0.026))
    ring(marca, Z, 0.085, 0.014, lit(coral, 1.4))
    cyl(marca, (0, 0, 0.002), 0.05, 0.014, lit(coral, 1.4), 0.004, n=28)
    return g, marca


# Gestos ----------------------------------------------------------------------------------------------


def anima_coche(c):
    graba(c["grupo"], "location", lambda f: suma((*COCHE, S), gira((avance(f), 0, 0), (0, 0, deg(RUMBO))), K))
    graba(c["suspension"], "location", lambda f: (0, 0, PIVOTE + altura_coche(f)))
    graba(c["suspension"], "rotation_euler", lambda f: (deg(_balanceo(f)), deg(cabeceo(f)), 0))
    for delantera, eje, rueda in c["ruedas"]:
        graba(rueda, "rotation_euler", lambda f: (0, avance(f) / RUEDA, 0))
        if delantera:
            graba(eje, "rotation_euler", lambda f: (0, 0, deg(0.38 * giro_volante(f))))
    graba(c["volante"], "rotation_euler", lambda f: (0, 0, deg(giro_volante(f))))
    enciende(c["luces"]["coral"], (45, 69, False))
    enciende(c["luces"]["menta"], (70, 80, True), (81, 124, False))
    enciende(c["faros"], (71, 80, True), (81, 124, False))
    llave = por_accion(0, [(47, 0), (49, 55), (50, 48), (52, 0), (69, 0), (71, 60), (73, 45)], 45, 0)
    graba(c["contacto"], "rotation_euler", lambda f: (deg(llave(f)), 0, 0))
    abre = por_accion(0, [(57, 0), (60, 84, "d"), (61, 80), (64, 80), (66, 0, "a"), (67, 0)], 0, 0)
    graba(c["puerta"], "rotation_euler", lambda f: (0, 0, deg(abre(f))))
    graba(c["cristal"], "location", lambda f: (-0.53, 0, cristal(f)))


# Altura del centro del cristal: escondido en la puerta o arriba.
cristal = por_accion(0.57, 0.57, [(114, 0.57), (115, 0.56), (118, 0.995, "a"), (119, 0.96), (120, 0.975)], 0.57)


def anima_tramo(t):
    largo_ruta = sum(largo(suma(b, a, -1)) for a, b in zip(RUTA, RUTA[1:]))
    tope = 0.44  # se para antes de la segunda curva
    recorre = por_accion(
        [(1, 0.05), (2, 0.05), (12, tope, "l"), (13, tope), (19, tope), (21, tope - 0.03, "d"), (23, tope - 0.022)],
        0.05,
        [(81, 0.05), (97, 0.05), (106, 0.42), (108, 0.41)],
        tope - 0.022,
    )

    def sitio(f):
        return por_la_ruta(RUTA, recorre(f))

    def rumbo(f):  # la tangente, promediada en el largo del testigo
        a, b = (por_la_ruta(RUTA, recorre(f) + k * 0.15 / largo_ruta)[0] for k in (-1, 1))
        return atan2(b[1] - a[1], b[0] - a[0]) % (2 * pi)

    bota = temblor((19, 0.05))
    graba(t["testigo"], "location", lambda f: (*sitio(f)[0][:2], 0.035 + max(0, bota(f))))
    graba(t["testigo"], "rotation_euler", lambda f: (0, 0, rumbo(f)))
    for i, (b, (u, v, r)) in enumerate(zip(t["rocas"], ROCAS)):
        toca = 19 + 2 * i
        cae = curva((16, (u - 0.1 + 0.12 * i, 2.1, 0.35)), (toca - 1, (u, v + 0.16, 0.34), "a"),
                    (toca, (u, v, r * 0.72), "a"),
                    (toca + 1, (u - 0.02, v - 0.02, r * 0.72 + 0.1), "d"), (toca + 3, (u, v, r * 0.72), "a"))
        graba(b, "location", lambda f, c=cae: c(f))
        vueltas = curva((16, 300), (toca, 40, "l"), (toca + 3, 0, "d"))
        graba(b, "rotation_euler", lambda f, v=vueltas: (deg(v(f)), deg(0.3 * v(f)), 0))
        crece = curva((16, HIDE), (17 + i, 0.5, "l"), (18 + i, 1, "l"))
        graba(b, "scale", lambda f, c=crece: c(f))
    late = (0.5, 1.15, 0.96, 1)
    enciende(t["halo"], (20, 44, True), (45, 131, False), (132, 160, True), salto=late)
    for k, b in enumerate(t["vallas"]):
        u, v = ((0.6, 0.93), (0.62, 1.5))[k]
        llega = 129 + 2 * k
        baja = curva((llega - 3, 0.75), (llega, 0.04, "a"), (llega + 1, 0.16, "d"), (llega + 3, 0.04, "a"))
        graba(b, "location", lambda f, u=u, v=v, b=baja: (u, v, b(f)))
        graba(b, "scale", lambda f, a=llega: HIDE if f < a - 3 else (0.6 if f == a - 3 else 1))
        ladea = temblor((llega, 14))
        graba(b, "rotation_euler", lambda f, l=ladea, k=k: (0, 0, deg(90 + l(f) * (1, -1)[k])))
    for k, luz in enumerate(t["avisos"]):
        enciende(luz, (92 + k, 109, True), (110, 124, False))


def en_mano(libreta, p, f):
    """Punto de la libreta en la escena."""
    centro, rot = libreta(f)
    return suma(centro, gira(p, rot), LIBRETA)


def anima_copiloto(escena, coche):
    """El copiloto, su libreta y su lápiz. Devuelve la persona y la pose de la libreta."""
    p = Persona(escena, "Copiloto", violet, "#2b2230", PIEL_2)
    casco(p, PORCELANA, violet)
    cinturon = arnes(p, "#cfc2fb")
    enciende(cinturon, (1, 44, False), (66, 80, True), (81, FIN, False), salto=(0.85, 1.08, 1))
    recta = 90 + RUMBO  # mirando al frente del coche

    def asiento(f):
        t = sentado(f)
        x, y, z = mezcla((-0.2, -1.0, 0.95), (-0.2, -SITIO, CADERA), curva((61, 0), (64, 1))(f) if 45 <= f <= 80 else 1)
        return t, del_coche((x, y, z), f)

    sentado = por_accion(1, [(59, 0), (62, 1, "l")], 1, 1)
    lejos, junto = (-2.5, -1.35), tuple(del_coche((-0.42, -1.12, 0), 60)[:2])
    curva_1, curva_2 = en_tramo(-1.2, 0.5), en_tramo(*CURVA)
    cabeza_piloto = del_coche((-0.2, SITIO, 1.15), 70)
    delante, camara = del_coche((4, -0.6, 0.6), 50), (-1.6, -6, 1.4)
    notas = lambda f: libreta(f)[0]
    ventanilla = del_coche((-0.35, -1.2, 1.1), 120)

    # La libreta cuelga del cuerpo: se acerca al pecho al andar y se apoya en el regazo al sentarse.
    rel = por_accion(
        [(1, (-0.02, -0.42, 0.8)), (31, (-0.02, -0.42, 0.8)), (33, (-0.02, -0.42, 0.84))],
        [(45, (0.02, -0.4, 0.74)), (59, (0.02, -0.4, 0.74)), (61, (0.0, -0.4, 0.95)), (64, (-0.02, -0.42, 0.8))],
        [(81, (-0.02, -0.42, 0.8)), (84, (-0.03, -0.42, 0.88)), (112, (-0.03, -0.42, 0.88)),
         (116, (0.0, -0.42, 0.8))],
        (-0.02, -0.42, 0.8),
    )
    alza = por_accion([(31, 42), (33, 50)], [(60, 62), (64, 42)], [(81, 42), (84, 56), (112, 56), (116, 42)], 42)

    def libreta(f):
        return p.punto(rel(f), f), (deg(alza(f)), 0, deg(p.giro(f) - 112))

    p.anda(
        sitio=por_accion(lejos, [(46, lejos), (54, junto, "l"), (57, junto)], lejos, lejos),
        giro=por_accion(
            [(1, recta), (18, recta), (21, recta + 26, "d"), (31, recta + 26), (33, recta - 8), (44, recta - 8)],
            [(45, 92), (53, 92), (55, 80), (58, 80), (61, 84), (64, recta), (69, recta), (72, recta + 8),
             (76, recta)],
            [(81, recta), (89, recta), (92, recta + 24), (96, recta + 24), (99, recta), (110, recta), (113, recta - 24),
             (118, recta - 20), (121, recta)],
            [(125, recta), (128, recta + 24), (137, recta + 24), (139, recta + 14), (149, recta + 14),
             (152, recta + 22)],
        ),
        inclina=por_accion(
            [(1, 0), (3, -5), (6, 0), (12, 2), (13, 12, "d"), (15, 0), (18, 0), (19, 5), (21, -10, "d"), (25, -2),
             (31, -2), (33, 9), (39, 9), (41, 3)],
            [(45, 0), (47, 8), (53, 8), (54, -4), (57, 0), (57, 0), (59, -5), (61, 16), (64, -5), (66, 0), (69, 0),
             (71, -8, "d"), (74, 0)],
            [(81, 0), (84, 8), (89, 6), (92, -5), (96, -2), (97, -2), (101, 5), (105, 0), (112, 0), (114, -7, "d"),
             (117, 4), (120, 0)],
            [(125, 0), (128, 4), (131, -6, "d"), (135, 0), (138, 0), (141, 3), (149, 3), (151, -7, "d"), (155, 0)],
        ),
        mira=por_accion(
            viaje((1, notas), (4, notas), (8, curva_1), (12, curva_1), (15, curva_2), (31, curva_2), (33, notas)),
            viaje((45, delante), (51, delante), (55, cabeza_piloto), (59, cabeza_piloto),
                  (61, del_coche((-0.1, -0.3, 0.5), 60)),
                   (64, notas), (69, notas), (71, camara), (75, camara)),
            viaje((81, notas), (88, notas), (91, curva_1), (96, curva_1), (99, notas), (110, notas), (113, ventanilla),
                   (117, ventanilla), (118, notas), (119, (-2.6, -2.2, 1.2)), (120, (1.0, -4.0, 1.0)),
                   (121, notas)),
            viaje((125, notas), (128, curva_2), (137, curva_2), (141, cabeza_piloto), (149, cabeza_piloto),
                   (152, (*TORRE, 3.1))),
        ),
        paso=por_accion(0, [(45, 0), (46, 8), (48, -24), (50, 24), (52, -24), (54, 0), (59, 0), (61, 34), (63, 0)], 0,
                        0),
        asiento=asiento,
        piernas=lambda f: (76, 48),
    )

    g, marca = hacer_libreta(escena)
    graba(g, "location", lambda f: libreta(f)[0])
    graba(g, "rotation_euler", lambda f: libreta(f)[1])
    enciende(marca, (38, 44, True), (81, FIN, False))

    # Mano izquierda: sujeta la libreta. Derecha: sigue la línea, señala, apunta, agarra la puerta o sube el cristal.
    p.mano(1, lambda f: en_mano(libreta, (-0.02, 0.235, 0.0), f), (0.5, 0.5, -0.7))
    hoja = lambda u, v, w=0.05: lambda f: en_mano(libreta, (u, v, w), f)
    cuerpo = lambda x, y, z: lambda f: p.punto((x, y, z), f)
    lapiz_en = lambda u, v: lambda f: en_mano(libreta, (u + 0.02, v - 0.05, 0.16), f)
    hacia = lambda f: p.punto((-0.06, -0.37, 1.06), f)
    tirador = lambda f: del_coche(suma(PUERTA, gira((-0.86, -0.1, 0.72), (0, 0, _puerta(f)))), f)
    manivela = lambda f: del_coche((-0.06, -0.56, 0.84), f)

    cuelga = cuerpo(-0.28, -0.12, 0.47)
    p.mano(0, por_accion(
        viaje((1, hoja(-0.24, -0.14)), (3, hoja(-0.24, -0.14)), (7, hoja(-0.08, -0.06)), (12, hoja(-0.22, 0.04)),
              (18, hoja(-0.22, 0.04)), (21, hacia, "d"), (31, hacia), (33, lapiz_en(0.1, -0.02)),
              (35, lapiz_en(0.22, -0.02)), (36, lapiz_en(0.1, -0.12)), (38, lapiz_en(0.22, -0.12)),
              (41, lapiz_en(0.04, 0.02))),
        viaje((45, cuelga), (47, cuerpo(-0.28, -0.28, 0.5)), (50, cuerpo(-0.3, 0.12, 0.47)),
              (52, cuerpo(-0.28, -0.2, 0.5)),
              (55, tirador), (58, tirador), (60, cuerpo(-0.4, -0.3, 0.8)), (64, hoja(0.1, -0.22, 0.0)), (69,
                  hoja(0.1, -0.22, 0.0)),
              (72, cuerpo(-0.5, -0.02, 1.2), "d"), (74, cuerpo(-0.49, -0.04, 1.13))),
        viaje((81, hoja(0.1, -0.22, 0.0)), (83, hoja(-0.1, -0.06, 0.16)), (85, hoja(-0.1, -0.06)),
              (86, hoja(-0.1, -0.06, 0.15)),
              (88, hoja(-0.1, -0.06)), (92, hacia, "d"), (96, hacia), (99, hoja(-0.2, 0.06)), (110, hoja(-0.2, 0.06)),
              (113, manivela), (114, manivela), (118, lambda f: suma(manivela(f), (0, 0, 0.06))), (121,
                  hoja(0.1, -0.22, 0.0))),
        viaje((125, hoja(0.1, -0.22, 0.0)), (128, hacia), (131, cuerpo(-0.36, -0.28, 1.06), "d"),
              (135, hoja(0.1, -0.22, 0.0))),
    ), (0.3, 0.5, -0.7))
    lapiz = group("Lápiz", escena)
    cyl(lapiz, (0, 0, 0.1), 0.02, 0.24, amber, 0.004, n=12)
    cyl(lapiz, (0, 0, -0.045), 0.004, 0.05, CARA, 0.001, n=12, top=0.02)
    cyl(lapiz, (0, 0, 0.235), 0.021, 0.04, coral, 0.006, n=12)
    visible(lapiz, (33, 44))
    trazo = viaje((33, hoja(0.1, -0.02, 0.09)), (35, hoja(0.22, -0.02, 0.09)), (36, hoja(0.1, -0.12, 0.09)),
                  (38, hoja(0.22, -0.12, 0.09)), (41, hoja(0.04, 0.02, 0.09)))
    graba(lapiz, "location", lambda f: trazo(min(max(f, 33), 44)))
    graba(lapiz, "rotation_euler", lambda f: (deg(-16), deg(20), 0))
    return p


def _puerta(f):
    return deg(curva((57, 0), (60, 84, "d"), (61, 80), (64, 80), (66, 0, "a"))(f)) if 45 <= f <= 80 else 0.0


def anima_piloto(escena, copiloto):
    """La piloto, siempre sentada: conduce, prueba el contacto, saluda y habla por la radio."""
    p = Persona(escena, "Piloto", "#2f86c9", "#5a2f1c", PIEL)
    casco(p, CROMO, ice)
    arnes(p, ice)
    recta = 90 + RUMBO
    curva_1, curva_2 = en_tramo(-1.2, 0.5), en_tramo(*CURVA)
    delante, camara = del_coche((5, 0.3, 0.8), 50), (0.5, -6, 1.6)
    notas, hueco = del_coche((0.1, -0.4, 0.85), 40), del_coche((-0.2, -SITIO, 0.8), 50)
    el_otro = del_coche((-0.2, -SITIO, 1.2), 70)
    torre = (*TORRE, 2.7)
    fuera = del_coche((-0.6, -1.5, 1.2), 50)
    p.anda(
        sitio=lambda f: COCHE,
        giro=por_accion(
            [(1, recta), (18, recta), (21, recta + 26, "d"), (31, recta + 26), (34, recta - 22), (44, recta - 22)],
            [(45, recta), (52, recta), (55, recta - 22), (62, recta - 22), (66, recta - 10), (69, recta - 10),
             (71, recta)],
            [(81, recta - 14), (94, recta - 14), (96, recta - 14), (98, recta + 6), (102, recta - 12), (106, recta),
             (111, recta), (114, recta - 14)],
            [(125, recta), (128, recta + 26), (137, recta + 26), (139, recta + 14), (149, recta + 14),
             (152, recta + 26)],
        ),
        inclina=por_accion(
            [(1, 0), (3, -5), (6, 0), (12, 2), (13, 12, "d"), (15, 0), (18, 0), (21, -9, "d"), (25, 0), (31, 0),
             (34, 10),
             (37, 10), (39, 14), (40, 8), (41, 10)],
            [(45, 0), (47, 9), (50, 9), (52, -5), (55, 2), (69, 2), (71, 9), (74, -4), (77, 0)],
            [(81, 2), (86, 2), (88, 7), (90, 2), (96, 2), (98, -4), (102, 9), (106, 0)],
            [(125, 0), (128, 4), (133, 4), (135, 0), (137, 0), (139, 8), (142, 2), (149, 2), (151, -6, "d"), (155, 0)],
        ),
        mira=por_accion(
            [(1, delante), (12, delante), (15, curva_2), (31, curva_2), (34, notas)],
            [(45, delante), (47, del_coche((0.45, 0.1, 0.8), 50)), (50, del_coche((0.45, 0.1, 0.8), 50)), (52, hueco),
             (55, fuera), (59, fuera), (63, el_otro), (69, el_otro), (71, delante), (74, camara)],
            [(81, notas), (90, notas), (93, curva_1), (96, curva_1), (98, delante), (110, delante), (113, fuera),
             (119, fuera),
             (121, el_otro)],
            [(125, delante), (128, curva_2), (137, curva_2), (139, del_coche((0.5, -0.1, 0.85), 130)), (142, torre)],
        ),
        asiento=lambda f: (1, del_coche((-0.2, SITIO, CADERA), f)),
        piernas=lambda f: (76, 48),
    )

    rueda = lambda a: lambda f: del_coche(aro_volante(f, a), f)
    llave = lambda f: del_coche((0.22, 0.1, 0.88), f)
    cuerpo = lambda x, y, z: lambda f: p.punto((x, y, z), f)
    senala = cuerpo(-0.5, -0.24, 0.78)
    soporte = lambda f: del_coche((0.2, 0.0, 0.9), f)
    boca = cuerpo(-0.13, -0.29, 1.0)
    p.mano(1, por_accion(
        viaje((1, rueda(62))),
        viaje((45, rueda(62)), (69, rueda(62)), (73, cuerpo(0.42, -0.2, 1.2), "d"), (75, cuerpo(0.4, -0.22, 1.12))),
        viaje((81, rueda(62))),
        viaje((125, rueda(62)), (141, rueda(62)), (145, cuerpo(0.44, -0.24, 1.1)), (150, cuerpo(0.44, -0.24, 1.1)),
              (154, rueda(62))),
    ))
    derecha = por_accion(
        viaje((1, rueda(-62))),
        viaje((45, rueda(-62)), (47, llave), (50, llave), (53, senala), (57, senala), (60, rueda(-62)),
              (69, rueda(-62)),
              (70, llave), (72, llave), (75, rueda(-62))),
        viaje((81, rueda(-62))),
        viaje((125, rueda(-62)), (137, rueda(-62)), (139, soporte), (142, boca)),
    )
    p.mano(0, derecha)
    # La radio: en su soporte hasta que la coge (139), luego en la mano.
    micro = group("Micrófono de la radio", escena)
    box(micro, Z, (0.1, 0.07, 0.17), CARA, 0.025)
    box(micro, (0, -0.038, 0.03), (0.07, 0.012, 0.07), rims, 0.005)
    box(micro, (0.055, 0, -0.02), (0.02, 0.05, 0.07), amber, 0.006)
    graba(micro, "location", lambda f: suma(derecha(f), (-0.02, -0.06, 0.04)) if f >= 139 else
          del_coche((0.22, 0.0, 0.86), f))
    graba(micro, "rotation_euler", lambda f: (0, 0, deg(RUMBO + 90)))
    for k in range(7):  # cordón rizado, eslabón a eslabón, del salpicadero a la radio
        e = group("Cordón", escena)
        ball(e, Z, 0.021, ink, n=12)

        def eslabon(f, t=(k + 0.5) / 7):
            a = del_coche((0.27, 0.02, 0.76), f)
            b = suma(derecha(f), (-0.02, -0.06, -0.04)) if f >= 139 else del_coche((0.22, 0.0, 0.8), f)
            return suma(mezcla(a, b, t), (0, 0, -0.35 * largo(suma(a, b, -1)) * 4 * t * (1 - t) * 0.5))

        graba(e, "location", eslabon)
    return p


def anima_intruso(escena):
    """Quien intenta dar instrucciones: espera atrás durante `canta`, se acerca con una nota y se queda con ella."""
    p = Persona(escena, "Alguien con otra nota", "#7d8ea6", "#8d8f98", "#d29a76", detalle=CARA)
    visible(p.raiz, (81, 124))
    espera, cerca, atras = (-2.48, -0.95), del_coche((-0.74, -1.2, 0), 100)[:2], del_coche((-0.88, -1.24, 0), 100)[:2]
    ventanilla = del_coche((-0.42, -0.86, 1.08), 120)
    p.anda(
        sitio=por_accion(espera, espera, [(110, espera), (113, cerca), (117, cerca), (120, atras, "d")], espera),
        giro=por_accion(84, 84, [(81, 70), (110, 70), (112, 92), (124, 92)], 84),
        inclina=por_accion(0, 0, [(81, 0), (84, 3), (88, 0), (96, 0), (101, -3), (105, 0), (108, -3), (110, -3),
                                  (112, 8), (115, 14),
                                  (117, 14), (119, -12, "d"), (121, 0)], 0),
        mira=por_accion(ventanilla, ventanilla, [(81, en_tramo(-1.2, 0.5)), (110, en_tramo(-1.2, 0.5)),
                                                 (113, ventanilla)],
                        ventanilla),
        paso=por_accion(0, 0, [(110, 0), (111, 22), (112, -22), (113, 8), (117, 8), (118, -18), (120, 0)], 0),
    )
    cuelga = lambda s: p_punto(p, (s * 0.29, -0.1, 0.46))
    ofrece = lambda f: ventanilla
    pecho = p_punto(p, (-0.1, -0.36, 0.78))

    tiende = viaje((81, p_punto(p, (0.16, -0.34, 0.66))), (110, p_punto(p, (0.16, -0.34, 0.66))),
                   (111, p_punto(p, (0.12, -0.3, 0.6))), (114, ofrece, "d"), (116, ofrece), (118,
                       p_punto(p, (0.2, -0.4, 0.92))),
                   (121, p_punto(p, (0.16, -0.34, 0.7))))
    fijo = por_accion(tiende, tiende, tiende, tiende)
    p.mano(1, lambda f: fijo(min(max(f, 81), 124)))
    p.mano(0, lambda f: viaje((81, cuelga(-1)), (116, cuelga(-1)), (119, p_punto(p, (-0.46, -0.2, 0.86)), "d"),
                              (121, pecho))(min(max(f, 81), 124)))
    nota = group("Otra nota", escena)
    box(nota, (0, 0, 0.15), (0.3, 0.014, 0.36), PORCELANA, 0.006)
    box(nota, (0, -0.01, 0.285), (0.28, 0.008, 0.06), "#7d8ea6", 0.003)
    box(nota, (0, -0.01, 0.17), (0.05, 0.008, 0.12), CARA, 0.003)  # flecha que manda torcer
    for s in (-1, 1):
        box(nota, (s * 0.035, -0.01, 0.09), (0.11, 0.008, 0.045), CARA, 0.003, (0, deg(s * -42), 0))
    visible(nota, (81, 124))
    graba(nota, "location", lambda f: suma(fijo(min(max(f, 81), 124)), (0.02, -0.07, 0.0)))
    dobla = por_accion(0, 0, [(116, 0), (117, 24, "d"), (119, -10), (121, 0)], 0)
    graba(nota, "rotation_euler", lambda f: (deg(-8), deg(dobla(f)), deg(8)))


def p_punto(p, q):
    """Destino fijo en el cuerpo de la persona `p`."""
    return lambda f: p.punto(q, f)


def anima_torre(escena, luz, rayos, aro):
    """Quien atiende la torre: oye la llamada, contesta y acciona el farol. No da la salida."""
    enciende(luz, (151, 160, True), salto=(0.6, 1.2, 0.95, 1))
    enciende(aro, (152, 160, True), salto=(0.96, 1.03, 1))
    graba(rayos, "scale", curva((151, 0.5), (153, 1.3, "d"), (155, 0.9), (156, 1)))
    p = Persona(escena, "Torre", "#1f8a8c", "#3a2419", "#a86a48", 0.68, brass(gold))
    for s in (-1, 1):
        cyl(p.cabeza, (s * 0.205, 0.02, 0.14), 0.07, 0.05, CARA, 0.012, (0, pi / 2, 0), n=24)
    ring(p.cabeza, (0, 0.02, 0.16), 0.225, 0.02, CARA, a0=0, a1=pi, rot=FRONT)
    line(p.cabeza, [(0.2, 0, 0.12), (0.17, -0.15, 0.05), (0.06, -0.2, 0.05)], 0.012, CARA, soft=True)
    coche, curva_2 = del_coche((-0.2, SITIO, 1.2), 150), en_tramo(*CURVA)
    p.anda(
        sitio=lambda f: (TORRE[0] - 0.04, TORRE[1] - 0.2),
        giro=por_accion([(1, -20), (18, -20), (22, -50), (31, -50), (36, -30)], -20, [(81, -20), (88, -20), (93, -36)],
                        [(125, -36), (140, -36), (146, -24), (149, -24), (152, -10)]),
        inclina=por_accion([(18, 0), (21, 10, "d"), (25, 4)], [(69, 0), (72, 6), (76, 0)],
                           [(96, 0), (101, 7), (106, 0)],
                           [(125, 0), (143, 0), (146, 9, "d"), (149, 6), (151, -6, "d"), (155, 0)]),
        mira=por_accion([(1, coche), (18, coche), (21, curva_2)], coche,
                        [(81, coche), (94, coche), (98, en_tramo(-1.1, 0.5))],
                        [(125, curva_2), (141, curva_2), (145, coche)]),
        suelo=lambda f: PISO_T,
    )
    barandilla = lambda s: lambda f: (TORRE[0] + s * 0.15 - 0.05, TORRE[1] - 0.45, PISO_T + 0.37)

    p.mano(1, por_accion(barandilla(1), barandilla(1), barandilla(1), barandilla(1)))
    p.mano(0, por_accion(
        viaje((1, barandilla(-1)), (19, barandilla(-1)), (22, p_punto(p, (-0.2, -0.22, 1.22)), "d")),
        barandilla(-1), barandilla(-1),
        viaje((125, barandilla(-1)), (143, barandilla(-1)), (146, p_punto(p, (-0.27, -0.06, 1.12)), "d"),
              (149, p_punto(p, (-0.27, -0.06, 1.12))), (151, p_punto(p, (-0.34, -0.12, 1.28)), "d"),
              (155, p_punto(p, (-0.27, -0.06, 1.12)))),
    ))


def hacer_contexto(escena):
    """Carretera hasta la ladera, pila de neumáticos, conos, caja de herramientas y bidón."""
    adelante = [del_coche((x, 0, 0), 60)[:2] for x in (-1.25, 1.85)]
    suelo = redondea([(*adelante[0], 0), (*adelante[1], 0), (1.55, -2.27, 0), (2.3, -0.85, 0), (2.05, 0.25, 0),
                      (1.08, 0.95, 0)], 0.75)
    cinta(escena, suelo, 0.78, 0.03, NIEBLA, S)
    cinta(escena, suelo, 0.7, 0.045, ASFALTO, S)
    for k in range(17):
        p, d = por_la_ruta(suelo, (k + 0.5) / 17)
        box(escena, (p[0], p[1], S + 0.026), (0.18, 0.045, 0.012), ice, 0.004, (0, 0, atan2(d[1], d[0])))
    for k, (dx, dy) in enumerate(((0, 0), (0.02, 0.01), (-0.02, 0.02))):
        x, y = -2.42 + dx, 0.72 + dy
        cyl(escena, (x, y, S + 0.08 + k * 0.155), 0.25, 0.15, "#16202f", 0.045, n=48)
        cyl(escena, (x, y, S + 0.157 + k * 0.155), 0.14, 0.012, (CROMO, PORCELANA)[k % 2], 0.004, n=32)
    conos = []
    for x, y in ((0.12, -2.72), (2.62, -0.1), (-1.35, -2.35)):
        g = group("Cono", escena, (x, y, S))
        box(g, (0, 0, 0.015), (0.22, 0.22, 0.03), CROMO_2, 0.01)
        cyl(g, (0, 0, 0.17), 0.085, 0.28, CROMO, 0.01, n=32, top=0.02)
        cyl(g, (0, 0, 0.17), 0.064, 0.07, PORCELANA, 0.006, n=32, top=0.048)
        conos.append(g)
    c = group("Caja de herramientas", escena, (-0.72, -2.5, S), (0, 0, deg(-14)))
    box(c, (0, 0, 0.13), (0.46, 0.24, 0.22), CELESTE, 0.03)
    box(c, (0, 0, 0.25), (0.48, 0.26, 0.04), PORCELANA, 0.014)
    ring(c, (0, 0, 0.27), 0.09, 0.016, brass(gold), a0=0, a1=pi, rot=FRONT)
    for s in (-1, 1):
        box(c, (s * 0.14, -0.126, 0.21), (0.05, 0.02, 0.08), brass(gold), 0.008)
    return conos


def hacer_humo(coche):
    """Cuatro bocanadas del escape al arrancar (70-77)."""
    for k in range(4):
        g = group("Humo", coche, (-1.64, -0.34, 0.2))
        ball(g, Z, 0.1, NIEBLA, n=20)
        ball(g, (-0.06, 0.05, 0.05), 0.075, PORCELANA, n=16)
        a = 70 + k
        sube = curva((a, (-1.64, -0.34, 0.2)), (a + 4, (-1.98 - 0.05 * k, -0.4 + 0.1 * k, 0.5 + 0.05 * k), "d"))
        graba(g, "location", sube)
        graba(g, "scale", curva((a, HIDE), (a + 2, 1.0, "l"), (a + 3, 1.15, "l"), (a + 4, HIDE, "l")))


def hacer_llamada(escena):
    """La llamada por radio: señales que van de la antena a la torre (141-146) y se apagan al encenderse el farol."""
    a, b = del_coche((-1.3, 0.5, 1.8), 130), (TORRE[0] - 0.5, TORRE[1] - 0.3, PISO_T + 0.75)
    for k in range(6):
        t = (k + 0.7) / 6.4
        p = suma(mezcla(a, b, t), (0, 0, 0.5 * 4 * t * (1 - t)))
        g = group("Señal de radio", escena, p)
        ball(g, Z, 0.075, lit(co, 2.4), n=18)
        ring(g, Z, 0.12, 0.014, lit(co, 1.6), rot=FRONT)
        enciende(g, (141 + k, 150, True))


def build(parent, cfg):
    base(parent, 3.1)
    escena = group("Escena", parent, Z, (0, 0, deg(GIRO)))
    conos = hacer_contexto(escena)
    coche = hacer_coche(escena)
    anima_coche(coche)
    hacer_humo(coche["grupo"])
    anima_tramo(hacer_tramo(escena))
    pluma = hacer_barrera(escena)
    # La pluma solo vibra con el motor; en `consulta` no se mueve nada.
    vibra = temblor((11, 0.8), (71, 1.6), (73, 0.8))
    graba(pluma, "rotation_euler", lambda f: (0, deg(-abs(vibra(f))), 0))
    tiembla = temblor((20, 5), (72, 5), (101, 4))
    for k, c in enumerate(conos):
        graba(c, "rotation_euler", lambda f, k=k: (0, deg(tiembla(f) * (1, -1, 0.7)[k]), 0))
    copiloto = anima_copiloto(escena, coche)
    anima_piloto(escena, copiloto)
    anima_intruso(escena)
    anima_torre(escena, *hacer_torre(escena))
    hacer_llamada(escena)
    return dict(ACCIONES)
