"""Ediciones: dos manuales gigantes que tienen que ir por el mismo número (analogía, «imagen · no es el Consorcio»).

A la izquierda, el original, de tapa cobalto; a la derecha, la copia, de tapa celeste. Cada uno descansa en su atril,
en su escritorio, con su empleado. En la portada llevan un contador de tambor: la edición se cuenta por barras
doradas, dos o tres. No hay cifras ni letras. El catalejo de la derecha apunta a la portada del original.

- `mira`: el empleado de la derecha mira por el catalejo. Los dos contadores tienen dos barras: niega y se aparta sin
  copiar nada. Después el original salta a tres; vuelve a mirar y da un respingo.
- `avisa`: el empleado de la izquierda golpea la campana. Un sobre vuela hasta el de la derecha, que corre a
  comprobarlo en el catalejo. Su manual sigue cerrado y con dos barras.
- `copia`: tres hojas salen del cajón de cambios y entran en el manual derecho, abierto. Se cierra, salta a tres barras
  y se enciende el piloto menta.
- `entero`: el cajón de cambios está vacío. Un duplicado entero sale del atril izquierdo, cruza por lo alto y cae en el
  derecho, de donde ya se ha ido el manual viejo. El original no se mueve de su sitio en toda la maqueta.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  mira        1 va al catalejo y mira: dos barras y dos barras                                  reposo 12
             13 se endereza, niega y se aparta                                                  reposo 24
             25 el tambor del original salta a tres barras                                      reposo 32-33
             34 vuelve a mirar (41) y da un respingo                                            reposo 46-48
  avisa      49 golpe de campana (55)                                                           reposo 60
             61 el sobre vuela y el de la derecha lo coge (70)                                  reposo 73
             74 corre al catalejo y mira; su manual, sin tocar                                  reposo 84-86
  copia      87 se abren el cajón, con tres hojas, y el manual derecho                          reposo 99
            100 las hojas cruzan en cadena (llegan en 110, 113 y 116)                           reposo 117
            118 el manual se cierra, el tambor salta a tres barras y luce el piloto             reposo 127-130
  entero    131 se abre el cajón: vacío                                                         reposo 142
            143 el empleado se encoge de hombros                                                reposo 150
            151 sale el duplicado y cruza; el manual viejo se va detrás del escritorio          reposo 162-163
            164 el duplicado cae a plomo (golpea en 169); vuelan hojas y luce el piloto          reposo 177-180

El mundo ya está de frente a la cámara (giro 0): x es la derecha de la pantalla y -y viene hacia quien mira.
"""

from math import asin, atan2, cos, pi, sin, sqrt, radians as deg

from maquetas.gestos import cadena, golpe, suave, valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, cyl, gold, group, ice, ink, line, lit, move, rims, ring, spin, zoom

CAMERA = (7.2, 1.3, 0, 20)
ACCIONES = dict(mira=[1, 48], avisa=[49, 86], copia=[87, 130], entero=[131, 180])
# El respingo; el sobre en lo alto; la tapa abriéndose; las hojas en lo alto; el manual viejo y el duplicado, arriba; el
# brinco tras el golpe.
EXTREMOS = [44, 65, 94, 105, 108, 111, 156, 159, 161, 173]
# El sobre ya en la mano; el cajón y el manual derecho, abiertos; el duplicado, en el atril derecho.
LATE_ANCHORS = {"avisa": 70, "cajon": 98, "copia": 98, "entero": 172}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "original": (-1.5, 0.4953, 2.7957),  # la cabeza de la tapa del original (siempre)
    "copiado": (1.5, 0.4953, 2.7957),  # la del manual derecho, cerrado (no de 90 a 121)
    "portada": (-1.2, 0.1373, 2.2175),  # el contador del original (siempre)
    "portada2": (1.2, 0.1373, 2.2175),  # el contador de la derecha, con el manual cerrado
    "catalejo": (1.183, -1.2253, 1.5391),  # el tubo (siempre)
    "campana": (-1.84, -0.06, 1.2),  # el botón (siempre)
    "cajon": (-1.2, -0.5629, 0.5963),  # el hueco del cajón, abierto (98-118 y desde 142)
    "mira": (1.72, -1.55, 1.39),  # el ocular, donde mira el empleado (12 y 41)
    "avisa": (0.02, -2.5, 1.36),  # el sobre, recién cogido (70-73)
    "copia": (1.3, 0.2583, 1.6807),  # las páginas por donde entran las hojas (98-117)
    "entero": (1.65, 0.1556, 1.2936),  # el pie del duplicado, ya en el atril (desde 172)
    "foco": (0.0, -0.1, 1.55),  # el centro
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["entero"][1]

COBALTO, COBALTO_2, COBALTO_3 = "#2450b8", "#193a8c", "#4a78dd"
CELESTE_2, CELESTE_3 = "#4585c6", "#a5cff5"
PAPEL, PAPEL_2, PAPEL_3 = "#f6eedb", "#e6dabd", "#cdbf9e"
BARRA = "#ffc030"  # dorado con algo de luz propia: se cuenta sobre el tambor negro
NEGRO = "#050b14"
MENTA = "#18c79c"  # la menta de la marca, encendida, sale casi blanca
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"

# Los dos puestos: centro en x del original y de la copia, fondo del atril, tapa de la mesa y pie del manual.
IZQ, DER = -1.2, 1.2
FONDO, MESA, PIE = 0.35, 1.0, 1.15
TILT = -12.0  # los manuales se recuestan en el atril

# El manual: medidas y alto del contador en la portada. El tambor es un cilindro achatado: cabe en el grueso del libro.
ANCHO, ALTO, GRUESO = 1.3, 1.7, 0.4
VENTANA, RADIO, ACHATA = 1.0, 0.54, 0.3
TRES, DOS = (-30, 0, 30), (-16, 16)  # giro de cada barra en el tambor
CON_DOS, CON_TRES = (0, 0, 0), (pi, 0, 0)
CERRADA, ABIERTA = (0, 0, 0), (0, 0, deg(-140))

# El cajón de cambios: pie de atrás, largo, cuánto sale y cuánto se vuelca hacia la cámara.
CAJON = (IZQ, 0.46, 0.58)
LARGO, SALE, VUELCA = 0.7, 0.62, 15
TALLA = 0.72  # las hojas, dentro del cajón

# El catalejo: ocular y sentido, hacia el contador del original.
OCULAR = (1.72, -1.55, 1.39)
TUBO = 0.86
CAMPANA = (-1.84, -0.06, MESA)

# Sitios de los empleados (x, y) y giros en grados (0 mira a la cámara; -90, a la izquierda; 90, a la derecha).
PUESTO_I = (-2.2, -0.45)
PUESTO_I2 = (PUESTO_I[0], PUESTO_I[1] - SALE)
OJO, G_OJO = (2.07, -1.75), -120
APARTE, G_APARTE = (2.29, -0.87), -25
SUSTO = (2.08, -1.42)
CASA, G_CASA = (0.45, -2.3), -50
SOBRE = (0.02, -2.5, 1.36)  # donde coge el sobre

# Persona: cadera, hombro (desde la cadera), cuello y largo del brazo hasta la mano.
CADERA, HOMBRO, CUELLO, BRAZO = 0.46, (0.25, -0.02, 0.4), 0.52, 0.48


# Geometría pura --------------------------------------------------------------------------------------


def _x(p, a):
    """Gira un punto `a` grados alrededor de x."""
    x, y, z = p
    c, s = cos(deg(a)), sin(deg(a))
    return x, y * c - z * s, y * s + z * c


def _z(p, a):
    x, y, z = p
    c, s = cos(deg(a)), sin(deg(a))
    return x * c - y * s, x * s + y * c, z


def _mas(a, b):
    return tuple(p + q for p, q in zip(a, b))


def del_manual(x, p):
    """Un punto del manual apoyado en el atril de `x`, en el mundo."""
    return _mas((x, FONDO, PIE), _x(p, TILT))


def del_cajon(p):
    """Un punto del cajón de cambios, abierto y volcado, en el mundo."""
    return _mas((CAJON[0], CAJON[1] - SALE, CAJON[2]), _x(p, VUELCA))


def sentido():
    """Del ocular al contador del original, con largo uno."""
    v = [b - a for a, b in zip(OCULAR, del_manual(IZQ, (0, -0.35, VENTANA)))]
    n = sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def del_tubo(d):
    return tuple(a + d * b for a, b in zip(OCULAR, sentido()))


def brazo(sitio, giro, dobla, lado, objetivo):
    """Giro del brazo para que la mano apunte a `objetivo`, y a qué distancia del hombro queda."""
    x, y, z = _x(_mas(_z((objetivo[0] - sitio[0], objetivo[1] - sitio[1], objetivo[2] - S), -giro),
                      (0, 0, -CADERA)), -dobla)
    v = (x - lado * HOMBRO[0], y - HOMBRO[1], z - HOMBRO[2])
    n = sqrt(sum(c * c for c in v))
    return (asin(v[1] / n), atan2(-v[0], -v[2]), 0), n


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    sitios = dict(
        original=del_manual(IZQ, (-0.3, -0.2, 1.64)),  # la cabeza de la tapa del original (siempre)
        copiado=del_manual(DER, (0.3, -0.2, 1.64)),  # la del manual derecho, cerrado
        portada=del_manual(IZQ, (0, -0.43, VENTANA)),  # el contador del original (siempre)
        portada2=del_manual(DER, (0, -0.43, VENTANA)),  # el contador de la derecha, con el manual cerrado
        catalejo=del_tubo(TUBO * 0.75),
        campana=_mas(CAMPANA, (0, 0, 0.2)),
        cajon=del_cajon((0, -LARGO * 0.55, 0.12)),  # el hueco del cajón, abierto (98-118 y desde 142)
        mira=OCULAR,  # el ocular, donde mira el empleado (10-13 y 40-42)
        avisa=SOBRE,  # el sobre, recién cogido (70-73)
        copia=del_manual(DER, (0.1, -0.2, 0.5)),  # las páginas por donde entran las hojas (98-118)
        entero=del_manual(DER, (0.45, -0.22, 0.1)),  # el pie del duplicado, ya en el atril (desde 172)
        foco=(0.0, -0.1, 1.55),
    )
    return {k: tuple(round(c, 4) for c in p) for k, p in sitios.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


class Guion:
    """Claves por objeto y canal, una por pose mientras algo se mueve. `aplica` añade las esperas en los bordes de cada
    acción, así cada una arranca limpia aunque se vea suelta."""

    def __init__(self):
        self.d = {}

    def pon(self, ob, campo, f, v):
        self.d.setdefault((id(ob), campo), (ob, {}))[1][f] = v

    def valor(self, ob, campo, f):
        claves = self.d[(id(ob), campo)][1]
        antes = [p for p in claves if p <= f]
        return claves[max(antes) if antes else min(claves)]

    def gesto(self, ob, campo, a, b, desde, hasta, previo=0.08, pasa=0.06):
        for f, v in valores_gesto(a, b, desde, hasta, previo, pasa):
            self.pon(ob, campo, f, v)

    def va(self, ob, campo, a, b, desde, hasta):
        self.gesto(ob, campo, a, b, desde, hasta, 0, 0)

    def arco(self, ob, a, b, desde, hasta, sube=0.0, sale=0.0):
        """De un punto a otro, con una comba hacia arriba y otra hacia la cámara. Sale y llega parado."""
        for f in range(a, b + 1):
            t = suave((f - a) / (b - a))
            x, y, z = (p + (q - p) * t for p, q in zip(desde, hasta))
            k = 4 * t * (1 - t)
            self.pon(ob, "location", f, (x, y - sale * k, z + sube * k))

    def cae(self, ob, a, b, desde, hasta):
        sitios, formas = valores_cae(a, b, desde, hasta, 0.12)
        for (f, p), (_, k) in zip(sitios, formas):
            self.pon(ob, "location", f, p)
            self.pon(ob, "scale", f, k)

    def sacude(self, ob, a, b, grados, reposo=Z):
        for f, v in valores_sacude(a, b, grados):
            self.pon(ob, "rotation_euler", f, tuple(r + deg(g) for r, g in zip(reposo, v)))

    def ve(self, ob, *tramos):
        """Solo se ve en los intervalos [(primera, última)]. `ob` es un grupo sin otra animación de escala."""
        antes = None
        for f in range(1, FIN + 1):
            v = 1 if any(a <= f <= b for a, b in tramos) else HIDE
            if v != antes:
                if antes is not None:
                    self.pon(ob, "scale", f - 1, antes)
                self.pon(ob, "scale", f, v)
            antes = v

    def aplica(self):
        hacer = dict(location=move, rotation_euler=spin, scale=zoom)
        for (_, campo), (ob, claves) in self.d.items():
            bordes = {f: self.valor(ob, campo, f) for par in ACCIONES.values() for f in par}
            hacer[campo](ob, *sorted({**bordes, **claves}.items()))


# Personas --------------------------------------------------------------------------------------------


class Empleado:
    """Persona articulada: se dobla por la cadera y tiene piernas, brazos y cabeza con su propio giro."""

    def __init__(self, parent, guion, nombre, chaleco, pelo, piel, monyo=False):
        self.g = guion
        self.raiz = group(nombre, parent, (0, 0, S))
        self.cuerpo = group("Cuerpo", self.raiz)
        self.piernas, self.brazos = [], []
        for s in (-1, 1):
            p = group("Pierna", self.cuerpo, (s * 0.1, 0, CADERA))
            cyl(p, (0, 0, -0.22), 0.082, 0.46, CARA, 0.035, top=0.095)
            box(p, (0, -0.045, -CADERA + 0.045), (0.15, 0.26, 0.09), ink, 0.035)
            self.piernas.append(p)
        t = self.tronco = group("Tronco", self.cuerpo, (0, 0, CADERA))
        cyl(t, (0, 0, 0.23), 0.225, 0.46, chaleco, 0.08, top=0.185)
        cyl(t, (0, 0, 0.02), 0.232, 0.05, CARA, 0.015)
        box(t, (0, -0.185, 0.35), (0.13, 0.05, 0.2), PAPEL, 0.02, (deg(-9), 0, 0))
        for z in (0.12, 0.21):
            ball(t, (0, -0.215, z), 0.018, brass(), n=12)
        for s in (-1, 1):
            b = group("Brazo", t, (s * HOMBRO[0], HOMBRO[1], HOMBRO[2]))
            ball(b, Z, 0.082, PAPEL)
            cyl(b, (0, 0, -0.195), 0.058, 0.39, PAPEL, 0.02, top=0.075)
            cyl(b, (0, 0, -0.39), 0.066, 0.05, chaleco, 0.015)
            ball(b, (0, 0, -BRAZO + 0.015), 0.074, piel)
            self.brazos.append(b)
        cyl(t, (0, 0, 0.49), 0.075, 0.1, piel)
        c = self.cabeza = group("Cabeza", t, (0, 0, CUELLO))
        ball(c, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
        ball(c, (0, 0.055, 0.21), (0.212, 0.175, 0.2), pelo)
        ball(c, (0, -0.195, 0.125), (0.03, 0.035, 0.028), piel, n=16)
        for s in (-1, 1):
            ball(c, (s * 0.2, 0, 0.14), (0.03, 0.04, 0.05), piel, n=16)
            ball(c, (s * 0.075, -0.18, 0.165), (0.021, 0.014, 0.029), ink, n=16)
            if monyo:
                box(c, (s * 0.075, -0.175, 0.225), (0.07, 0.02, 0.016), pelo, 0.006)
            else:
                ball(c, (s * 0.05, -0.19, 0.078), (0.062, 0.028, 0.026), pelo, n=16)
        if monyo:
            ball(c, (0, 0.08, 0.42), 0.1, pelo)
            cyl(c, (0, 0.08, 0.35), 0.06, 0.03, brass(), 0.008, n=20)

    def quieto(self, f, sitio, giro, dobla=0, brazos=(Z, Z), mira=(0, 0), salto=0.0):
        """La postura completa en una pose."""
        self.g.pon(self.raiz, "location", f, (sitio[0], sitio[1], S + salto))
        self.g.pon(self.cuerpo, "rotation_euler", f, (0, 0, deg(giro)))
        self.dobla(f, f, dobla, dobla)
        for b, v in zip(self.brazos, brazos):
            self.g.pon(b, "rotation_euler", f, v)
        self.g.pon(self.cabeza, "rotation_euler", f, (deg(mira[0]), 0, deg(mira[1])))

    def dobla(self, a, b, desde, hasta, **fases):
        if a == b:
            self.g.pon(self.tronco, "rotation_euler", a, (deg(hasta), 0, 0))
        else:
            self.g.gesto(self.tronco, "rotation_euler", a, b, (deg(desde), 0, 0), (deg(hasta), 0, 0), **fases)

    def mueve_brazo(self, i, a, b, hasta, **fases):
        ob = self.brazos[i]
        self.g.gesto(ob, "rotation_euler", a, b, self.g.valor(ob, "rotation_euler", a), hasta, **fases)

    def mira(self, a, b, cabeceo, lado):
        ob = self.cabeza
        self.g.va(ob, "rotation_euler", a, b, self.g.valor(ob, "rotation_euler", a), (deg(cabeceo), 0, deg(lado)))

    def gira(self, a, b, hasta):
        ob = self.cuerpo
        self.g.va(ob, "rotation_euler", a, b, self.g.valor(ob, "rotation_euler", a), (0, 0, deg(hasta)))

    def camina(self, a, b, hasta, giro, pasos=2, rumbo=None):
        """Hasta otro sitio en `pasos` zancadas. Con `rumbo`, primero se vuelve hacia allí."""
        x0, y0, _ = self.g.valor(self.raiz, "location", a)
        g0 = self.g.valor(self.cuerpo, "rotation_euler", a)[2] * 180 / pi
        for f in range(a, b + 1):
            t = (f - a) / (b - a)
            k = suave(t)
            onda = sin(pi * pasos * k) if 0 < t < 1 else 0
            self.g.pon(self.raiz, "location", f, (x0 + (hasta[0] - x0) * k, y0 + (hasta[1] - y0) * k,
                                                 S + 0.06 * abs(onda)))
            if rumbo is None:
                g = g0 + (giro - g0) * k
            elif t < 0.3:
                g = g0 + (rumbo - g0) * suave(t / 0.3)
            else:
                g = rumbo + (giro - rumbo) * suave(max(0, (t - 0.7) / 0.3))
            self.g.pon(self.cuerpo, "rotation_euler", f, (0, 0, deg(g)))
            for s, p in zip((-1, 1), self.piernas):
                self.g.pon(p, "rotation_euler", f, (deg(30 * s * onda), 0, 0))

    def salta(self, a, b, alto, hasta=None):
        x0, y0, _ = self.g.valor(self.raiz, "location", a)
        self.g.arco(self.raiz, a, b, (x0, y0, S), (*(hasta or (x0, y0)), S), alto)

    def mano(self, i, f):
        """Dónde está la mano en una pose, en el mundo."""
        a, b, _ = self.g.valor(self.brazos[i], "rotation_euler", f)
        largo = (-cos(a) * sin(b), sin(a), -cos(a) * cos(b))
        p = _mas((HOMBRO[0] * (2 * i - 1), HOMBRO[1], HOMBRO[2]), tuple(BRAZO * c for c in largo))
        p = _mas(_x(p, self.g.valor(self.tronco, "rotation_euler", f)[0] * 180 / pi), (0, 0, CADERA))
        p = _z(p, self.g.valor(self.cuerpo, "rotation_euler", f)[2] * 180 / pi)
        return _mas(p, self.g.valor(self.raiz, "location", f))


# Piezas ----------------------------------------------------------------------------------------------


def hoja(par, w, h, renglones=3):
    """Hoja de cambios de pie, con el centro en el origen: cabecera dorada y renglones celestes."""
    box(par, Z, (w, 0.014, h), PAPEL, 0.005)
    box(par, (-w * 0.17, -0.009, h * 0.36), (w * 0.46, 0.006, h * 0.09), gold, 0.002)
    for i in range(renglones):
        corto = 0.22 if i == renglones - 1 else 0
        box(par, (-w * corto / 2, -0.009, h * (0.17 - i * 0.2)), (w * (0.8 - corto), 0.006, h * 0.07), CELESTE, 0.002)
    return par


def hacer_manual(par, nombre, tapa_c, oscuro, claro, se_abre=False):
    """Manual con el origen en el centro de su pie. La tapa gira por la izquierda y lleva el contador; las barras
    doradas van en dos caras opuestas del tambor: dos en una y tres en la otra. `se_abre` añade lo de dentro."""
    raiz = group(nombre, par, (0, FONDO, PIE), (deg(TILT), 0, 0))
    h = ALTO / 2
    box(raiz, (0, 0.18, h), (ANCHO, 0.04, ALTO), tapa_c, 0.015)
    box(raiz, (-ANCHO / 2 + 0.02, 0.0, h), (0.05, GRUESO - 0.02, ALTO), tapa_c, 0.018)
    box(raiz, (0.01, 0.0, h), (ANCHO - 0.1, 0.32, ALTO - 0.1), PAPEL, 0.012)
    for y in (-0.09, 0.0, 0.09):  # cantos de las páginas
        box(raiz, (0.01, y, ALTO - 0.05), (ANCHO - 0.14, 0.012, 0.008), PAPEL_3, 0.002)
    for i, c in enumerate((claro, gold, PAPEL_2)):  # pestañas
        box(raiz, (ANCHO / 2, 0.03 - i * 0.05, 1.42 - i * 0.24), (0.1, 0.02, 0.17), c, 0.008)
    if se_abre:  # la primera página
        box(raiz, (-0.12, -0.164, 1.44), (0.62, 0.008, 0.09), gold, 0.003)
        for i in range(5):
            corto = 0.24 if i == 4 else 0
            box(raiz, (0.03 - corto / 2, -0.164, 1.2 - i * 0.2), (0.72 - corto, 0.008, 0.06), CELESTE_3, 0.003)

    t = group("Tapa", raiz, (-ANCHO / 2, -0.185, 0))
    m = ANCHO / 2
    box(t, (m, 0, h + 0.01), (ANCHO, 0.04, ALTO - 0.02), tapa_c, 0.016)
    box(t, (m + 0.03, -0.019, h + 0.01), (ANCHO - 0.14, 0.012, ALTO - 0.1), oscuro, 0.005)
    box(t, (m + 0.03, -0.022, h + 0.01), (ANCHO - 0.18, 0.012, ALTO - 0.14), tapa_c, 0.005)
    for x in (0.09, ANCHO - 0.08):
        for z in (0.1, ALTO - 0.08):
            box(t, (x, -0.003, z), (0.17, 0.056, 0.17), brass(), 0.014)
    for w, z in ((0.62, 0.3), (0.4, 0.2)):  # el título, abstracto
        box(t, (m, -0.031, z), (w, 0.012, 0.055), claro, 0.004)
    # Caja del contador: cuatro largueros de latón, un hueco negro y, por dentro de la tapa, su tapadera.
    box(t, (m, -0.032, VENTANA), (1.0, 0.012, 1.0), NEGRO, 0.004)
    if se_abre:
        box(t, (m, 0.065, VENTANA), (1.04, 0.1, 1.12), oscuro, 0.02)
        for z in (-0.48, 0.48):
            ball(t, (m, 0.116, VENTANA + z), (0.03, 0.012, 0.03), brass(rims), n=12)
    for s in (-1, 1):
        box(t, (m, -0.13, VENTANA + s * 0.49), (1.08, 0.23, 0.18), brass(), 0.03)
        box(t, (m + s * 0.485, -0.13, VENTANA), (0.11, 0.23, 0.82), brass(), 0.03)
        for x in (-0.47, 0.47):
            ball(t, (m + x, -0.245, VENTANA + s * 0.49), (0.028, 0.014, 0.028), brass(rims), n=12)
    ovalo = group("Óvalo", t, (m, -0.06, VENTANA), Z, (1, ACHATA, 1))
    tambor = group("Tambor", ovalo)
    cyl(tambor, Z, RADIO, 0.85, NEGRO, 0.01, (0, pi / 2, 0), n=64)
    for vuelta, caras in ((0, DOS), (180, TRES)):
        for a in caras:
            r = deg(a + vuelta)
            box(tambor, (0, -RADIO * cos(r), RADIO * sin(r)), (0.76, 0.06, 0.15), lit(BARRA, 0.7), 0.02, (-r, 0, 0))
    mando = group("Mando", t, (m + 0.57, -0.13, VENTANA))  # gira con el tambor
    cyl(mando, Z, 0.085, 0.045, brass(rims), 0.012, (0, pi / 2, 0), n=28)
    box(mando, (0.02, -0.05, 0), (0.03, 0.09, 0.04), brass(), 0.01)
    return dict(raiz=raiz, tapa=t, tambor=tambor, mando=mando)


def hacer_atril(par, x):
    """Atril bajo: taco, bandeja de latón y respaldo corto, para que el manual pueda salir por arriba."""
    box(par, (x, FONDO + 0.02, MESA + 0.05), (0.84, 0.42, 0.1), COBALTO_2, 0.025)
    g = group("Atril", par, (x, FONDO, PIE), (deg(TILT), 0, 0))
    box(g, (0, -0.02, -0.025), (1.16, 0.56, 0.045), PORCELANA, 0.015)
    box(g, (0, -0.3, -0.022), (1.18, 0.03, 0.06), brass(), 0.012)
    box(g, (0, 0.235, 0.26), (0.86, 0.045, 0.55), PORCELANA, 0.018)
    for s in (-1, 1):
        ball(g, (s * 0.5, -0.316, -0.022), 0.02, brass(rims), n=12)


def hacer_mesa(par, x, cajon=False):
    """Escritorio claro con cantos cobalto. Con `cajon`, el hueco del cajón de cambios queda libre."""
    g = group("Escritorio", par, (x, 0.36, 0))
    for s in (-1, 1):
        box(g, (s * 0.76, 0, 0.66), (0.08, 1.12, 0.6), PORCELANA, 0.02)
        box(g, (s * 0.76, -0.565, 0.66), (0.05, 0.02, 0.5), COBALTO_3, 0.008)
        box(g, (s * 0.74, -0.48, S + 0.025), (0.14, 0.14, 0.05), brass(), 0.015)
    box(g, (0, 0.52, 0.66), (1.5, 0.05, 0.6), PORCELANA, 0.015)
    box(g, (0, 0, 0.965), (1.66, 1.2, 0.07), PORCELANA, 0.022)
    box(g, (0, -0.602, 0.965), (1.62, 0.014, 0.034), brass(), 0.005)
    # Cajones de adorno: uno bajo en los dos y, en el de la derecha, otro en el sitio del de cambios.
    for z, alto in ((0.465, 0.15),) if cajon else ((0.465, 0.15), (0.745, 0.33)):
        box(g, (0, -0.53, z), (1.4, 0.05, alto), NIEBLA, 0.018)
        for s in (-1, 1) if alto > 0.2 else (0,):
            box(g, (s * 0.36, -0.57, z), (0.24, 0.035, 0.045), brass(), 0.014)
    if cajon:
        for s in (-1, 1):
            box(g, (s * 0.6, -0.53, 0.745), (0.22, 0.05, 0.34), PORCELANA, 0.015)
        box(g, (0, -0.3, 0.745), (1.0, 0.02, 0.33), NEGRO, 0.005)


def hacer_cajon(par):
    """El cajón de cambios, con el origen en su pie de atrás. Por dentro es claro: vacío se ve vacío."""
    g = group("Cajón de cambios", par, CAJON)
    w, largo = 0.94, LARGO
    box(g, (0, -largo / 2, 0.02), (w, largo, 0.03), PAPEL_2, 0.008)
    for s in (-1, 1):
        box(g, (s * (w / 2 - 0.015), -largo / 2, 0.16), (0.035, largo, 0.28), PAPEL_3, 0.01)
    box(g, (0, -0.015, 0.16), (w, 0.03, 0.28), PAPEL_3, 0.008)
    box(g, (0, -largo, 0.165), (w + 0.03, 0.05, 0.32), COBALTO, 0.018)
    box(g, (0, -largo - 0.028, 0.165), (w - 0.1, 0.012, 0.21), COBALTO_3, 0.005)
    box(g, (0, -largo - 0.07, 0.165), (0.42, 0.03, 0.05), brass(), 0.014)
    for s in (-1, 1):
        box(g, (s * 0.17, -largo - 0.045, 0.165), (0.04, 0.05, 0.04), brass(), 0.01)
    return g


def hacer_campana(par):
    """Campana de mostrador: peana, cúpula de latón y botón que se hunde. Devuelve la cúpula, el botón y la onda."""
    g = group("Campana", par, CAMPANA)
    cyl(g, (0, 0, 0.02), 0.17, 0.04, COBALTO_2, 0.012, n=40)
    cupula = group("Cúpula", g, (0, 0, 0.05))
    cyl(cupula, (0, 0, 0.012), 0.155, 0.024, brass(), 0.008, n=48)
    cyl(cupula, (0, 0, 0.06), 0.145, 0.08, brass(), 0.02, n=48, top=0.11)
    ball(cupula, (0, 0, 0.09), (0.11, 0.11, 0.05), brass(), n=32)
    boton = group("Botón", g, (0, 0, 0.18))
    cyl(boton, Z, 0.022, 0.08, brass(rims), 0.006, n=16)
    ball(boton, (0, 0, 0.035), (0.045, 0.045, 0.025), brass(rims), n=20)
    ondas = []
    for r in (0.26, 0.4):
        o = group("Onda", g, (0, 0, 0.13))
        ring(o, Z, r, 0.018, lit(BARRA, 0.9))
        ondas.append(o)
    return cupula, boton, ondas


def hacer_catalejo(par):
    """Trípode fijo y tubo de tres tramos sobre su rótula. El tubo apunta al contador del original."""
    eje = del_tubo(TUBO * 0.42)
    x, y, z = eje
    for a in (100, 220, 340):
        px, py = x + 0.29 * cos(deg(a)), y + 0.29 * sin(deg(a))
        line(par, [(x + 0.03 * cos(deg(a)), y + 0.03 * sin(deg(a)), z - 0.16), (px, py, S + 0.02)], 0.024, PORCELANA)
        ball(par, (px, py, S + 0.025), 0.035, brass(), n=16)
    ring(par, (x, y, S + 0.42), 0.165, 0.009, brass())
    cyl(par, (x, y, z - 0.15), 0.06, 0.09, COBALTO_2, 0.015, n=28)
    dx, dy, dz = sentido()
    giro = (0, -asin(dz), atan2(dy, dx))
    g = group("Tubo", par, eje, giro)
    d0 = -TUBO * 0.42
    tumbado = (0, pi / 2, 0)
    ball(g, (0, 0, -0.07), 0.055, brass(rims), n=20)
    for a, b, r, c in ((0.0, 0.05, 0.075, brass(rims)), (0.04, 0.3, 0.05, brass()), (0.26, 0.56, 0.07, COBALTO),
                       (0.52, 0.82, 0.09, COBALTO), (0.8, TUBO, 0.108, brass())):
        cyl(g, (d0 + (a + b) / 2, 0, 0), r, b - a, c, 0.01, tumbado, n=36)
    for a, r in ((0.27, 0.076), (0.54, 0.098)):
        cyl(g, (d0 + a, 0, 0), r, 0.035, brass(), 0.008, tumbado, n=36)
    cyl(g, (d0 + TUBO + 0.002, 0, 0), 0.085, 0.01, lit(CELESTE_3, 0.5), 0.002, tumbado, n=32)
    return g, giro


def hacer_sobre(par):
    """Sobre de aviso, de pie y con el centro en el origen."""
    box(par, Z, (0.5, 0.035, 0.33), PAPEL, 0.012)
    line(par, [(-0.23, -0.02, 0.145), (0, -0.024, -0.02), (0.23, -0.02, 0.145)], 0.008, PAPEL_3)
    cyl(par, (0, -0.025, -0.02), 0.05, 0.016, brass(), 0.005, FRONT, n=24)
    return par


def hacer_detalles(par):
    """Alfombra, taza, manuales apilados y planta. Devuelve la taza y la mata, que reaccionan."""
    cyl(par, (0, 0, S - 0.005), 2.52, 0.024, "#1c3f7c", 0.008, n=112, name="Alfombra")
    ring(par, (0, 0, S + 0.007), 2.4, 0.012, COBALTO_3)
    taza = group("Taza", par, (0.52, -0.1, MESA))
    cyl(taza, (0, 0, 0.08), 0.07, 0.16, ice, 0.015, n=32, top=0.08)
    cyl(taza, (0, 0, 0.155), 0.066, 0.012, "#5b3420", 0.002, n=28)
    ring(taza, (0.09, 0, 0.08), 0.042, 0.013, ice, rot=FRONT)
    for i, (c, w, giro) in enumerate(((COBALTO_2, 0.56, 4), (CELESTE_2, 0.5, -7), (PAPEL_2, 0.42, 10))):
        b = group("Manual apilado", par, (0, 0.5, S + 0.075 + i * 0.14), (0, 0, deg(giro)))
        box(b, Z, (w - 0.03, 0.4, 0.09), PAPEL, 0.008)
        for s in (-1, 1):
            box(b, (0, 0, s * 0.055), (w, 0.44, 0.022), c, 0.008)
        box(b, (0, -0.215, 0), (w, 0.022, 0.13), c, 0.01)
    p = group("Planta", par, (0, 1.75, S))
    cyl(p, (0, 0, 0.2), 0.2, 0.4, PORCELANA, 0.03, n=40, top=0.27)
    cyl(p, (0, 0, 0.3), 0.255, 0.05, COBALTO, 0.012, n=40)
    mata = group("Mata", p, (0, 0, 0.4))
    for i, (giro, abre, alto) in enumerate(((10, 8, 1.3), (70, 26, 1.1), (140, 30, 1.15), (200, 24, 1.05),
                                            (265, 30, 1.2), (320, 34, 1.0))):
        r = group("Rama", mata, Z, (0, deg(abre), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.04, 0.13, 0.26), HOJA if i % 2 else HOJA_2)
    return taza, mata


def hacer_piloto(par):
    """Piloto de la mesa derecha: cúpula apagada y, encima, la encendida con el canto de la mesa."""
    g = group("Piloto", par, (DER + 0.68, -0.1, MESA))
    cyl(g, (0, 0, 0.025), 0.12, 0.05, brass(rims), 0.012, n=36)
    ball(g, (0, 0, 0.06), (0.09, 0.09, 0.11), "#6f8795", n=28)
    luz = group("Piloto encendido", par)
    ball(luz, (DER + 0.68, -0.1, MESA + 0.06), (0.098, 0.098, 0.12), lit(MENTA, 0.9), n=28)
    ring(luz, (DER + 0.68, -0.1, MESA + 0.06), 0.15, 0.014, lit(MENTA, 0.9))
    box(luz, (DER, -0.256, 0.965), (1.64, 0.02, 0.05), lit(MENTA, 0.8), 0.006)
    return luz


# Acciones --------------------------------------------------------------------------------------------


def cuenta(g, manual, a, b):
    """El tambor salta de dos barras a tres y el mando gira con él."""
    for ob in (manual["tambor"], manual["mando"]):
        g.gesto(ob, "rotation_euler", a, b, CON_DOS, CON_TRES)


def fija(g, manual, f, tres):
    for ob in (manual["tambor"], manual["mando"]):
        g.pon(ob, "rotation_euler", f, CON_TRES if tres else CON_DOS)


def tira_del_cajon(g, emp, cajon, a):
    """Se agacha, agarra el borde (a+3) y tira andando hacia atrás (a+9); al soltar, el cajón se vuelca (a+11)."""
    agarra, _ = brazo(PUESTO_I, 63, 10, 1, ASA)
    emp.gira(a, a + 3, 63)
    emp.dobla(a, a + 3, 0, 10, previo=0, pasa=0)
    emp.mueve_brazo(1, a, a + 3, agarra, previo=0, pasa=0)
    emp.mira(a, a + 3, 14, 18)
    cerrado, abierto = CAJON, (CAJON[0], CAJON[1] - SALE, CAJON[2])
    g.gesto(cajon, "location", a + 3, a + 9, cerrado, abierto, previo=0, pasa=0.05)
    for f in range(a + 3, a + 10):  # va cogido: el mismo recorrido
        k = g.valor(cajon, "location", f)[1] - CAJON[1]
        g.pon(emp.raiz, "location", f, (PUESTO_I[0], PUESTO_I[1] + k, S))
        paso = sin(2 * pi * (f - a - 3) / 6)
        for s, p in zip((-1, 1), emp.piernas):
            g.pon(p, "rotation_euler", f, (deg(16 * s * paso), 0, 0))
    g.gesto(cajon, "rotation_euler", a + 8, a + 11, Z, (deg(VUELCA), 0, 0), previo=0, pasa=0.2)
    emp.mueve_brazo(1, a + 9, a + 11, Z, previo=0, pasa=0)


ASA = (IZQ - 0.44, CAJON[1] - LARGO - 0.02, CAJON[2] + 0.31)  # la esquina del frente que agarra


def hacer_mira(g, izq, der, original, tubo, giro_tubo):
    al_tubo = [brazo(OJO, G_OJO, 25, s, del_tubo(d))[0] for s, d in ((-1, 0.12), (1, 0.08))]
    izq.quieto(1, PUESTO_I, 25)
    der.quieto(1, APARTE, G_APARTE)
    fija(g, original, 1, False)
    # 1-12: va al catalejo y mira.
    der.mira(1, 3, 0, -30)
    der.camina(2, 8, OJO, G_OJO)
    der.mira(4, 9, 0, 0)
    der.dobla(7, 12, 0, 25)
    for i in (0, 1):
        der.mueve_brazo(i, 6, 11, al_tubo[i], previo=0)
    g.sacude(tubo, 9, 14, (0, 2.5, 0), giro_tubo)
    izq.mira(3, 9, 0, 50)
    # 13-24: son iguales; niega y se aparta.
    der.dobla(13, 16, 25, 0, previo=0, pasa=0.15)
    for i in (0, 1):
        der.mueve_brazo(i, 13, 17, Z, previo=0, pasa=0)
    der.gira(14, 17, -20)
    g.sacude(der.cabeza, 16, 23, (0, 0, 34))
    der.camina(18, 24, APARTE, G_APARTE)
    izq.mira(17, 22, 0, 0)
    # 25-33: el original salta a tres barras; el de la izquierda lo celebra.
    izq.gira(24, 27, 60)
    izq.mira(24, 27, -14, 30)
    cuenta(g, original, 25, 32)
    izq.mueve_brazo(0, 26, 31, (deg(-10), deg(160), 0), pasa=0.05)
    # 34-48: vuelve a mirar y da un respingo.
    der.mira(33, 35, 0, -30)
    der.camina(34, 38, OJO, G_OJO)
    der.mira(36, 38, 0, 0)
    der.dobla(37, 41, 0, 25, previo=0)
    for i in (0, 1):
        der.mueve_brazo(i, 37, 40, al_tubo[i], previo=0, pasa=0)
    der.dobla(42, 46, 25, -14, previo=0, pasa=0.2)
    der.salta(42, 46, 0.22, SUSTO)
    der.gira(42, 46, -60)
    for i, s in ((0, -1), (1, 1)):
        der.mueve_brazo(i, 42, 46, (deg(-25), deg(-s * 140), 0), previo=0, pasa=0.1)
    g.sacude(tubo, 42, 47, (0, 7, 5), giro_tubo)
    izq.gira(40, 45, 25)
    izq.mueve_brazo(0, 40, 45, Z, previo=0, pasa=0)
    izq.mira(40, 45, 0, 35)


def hacer_avisa(g, izq, der, campana, sobre, sobre_ve, tubo, giro_tubo):
    cupula, boton, ondas = campana
    izq.quieto(49, PUESTO_I, 25)
    der.quieto(49, CASA, G_CASA)
    # 49-60: levanta el brazo y golpea el botón.
    toca = (CAMPANA[0], CAMPANA[1], CAMPANA[2] + 0.29)
    pega, _ = brazo(PUESTO_I, 126, 6, 1, toca)
    izq.gira(49, 52, 126)
    izq.mueve_brazo(1, 49, 53, (pega[0] - deg(75), pega[1], 0), previo=0, pasa=0.1)
    izq.dobla(49, 53, 0, -8, previo=0)
    g.va(izq.brazos[1], "rotation_euler", 53, 55, g.valor(izq.brazos[1], "rotation_euler", 53), pega)
    izq.dobla(53, 55, -8, 6, previo=0, pasa=0)
    g.va(boton, "location", 54, 55, (0, 0, 0.18), (0, 0, 0.15))
    g.va(boton, "location", 56, 58, (0, 0, 0.15), (0, 0, 0.18))
    g.sacude(cupula, 55, 65, (0, 12, 0))
    for o, a in zip(ondas, (55, 57)):
        for f in range(a, a + 5):
            k = 0.6 + 0.16 * (f - a)
            g.pon(o, "scale", f, (k, k, k))
        for f in (1, a - 1, a + 5):
            g.pon(o, "scale", f, (HIDE,) * 3)
    izq.mueve_brazo(1, 57, 60, (pega[0] - deg(40), pega[1], 0), previo=0, pasa=0)
    izq.dobla(57, 60, 6, 0, previo=0, pasa=0)
    der.mira(55, 59, -8, -20)
    # 61-73: el sobre sube de la mesa, cruza y él lo coge.
    alcanza, _ = brazo(CASA, G_CASA, 0, -1, SOBRE)
    g.arco(sobre, 61, 70, (-0.66, -0.08, MESA + 0.025), SOBRE, 0.75, 0.25)
    for f in range(61, 71):
        t = suave((f - 61) / 9)
        g.pon(sobre, "rotation_euler", f, (deg(-82 + 74 * min(1, 1.6 * t)), 2 * pi * t, 0))
        k = 1 + 0.15 * t
        g.pon(sobre, "scale", f, (k, k, k))
    izq.mueve_brazo(1, 61, 66, (deg(-82), deg(14), 0), previo=0)
    izq.mira(60, 65, 0, -25)
    der.dobla(61, 65, 0, -6, previo=0, pasa=0)
    der.mueve_brazo(0, 63, 69, alcanza, previo=0, pasa=0.08)
    der.salta(66, 70, 0.1)
    der.dobla(69, 73, -6, 4, previo=0, pasa=0.4)
    # 74-86: corre al catalejo. Su manual, sin tocar.
    al_tubo = brazo(OJO, G_OJO, 25, 1, del_tubo(0.08))[0]
    der.dobla(74, 77, 4, 12, previo=0, pasa=0)
    der.mira(74, 77, 0, 0)
    der.camina(74, 82, OJO, 360 + G_OJO, 4, 108)
    der.mueve_brazo(0, 74, 78, (deg(-62), deg(-25), 0), previo=0, pasa=0)
    der.mueve_brazo(1, 79, 83, al_tubo, previo=0, pasa=0)
    der.dobla(80, 84, 12, 25, previo=0, pasa=0.1)
    g.sacude(tubo, 81, 86, (0, 3, 0), giro_tubo)
    izq.mueve_brazo(1, 74, 79, Z, previo=0, pasa=0)
    izq.gira(74, 79, 25)
    izq.mira(74, 80, 0, 40)
    for f in range(71, 87):  # el sobre va en la mano
        g.pon(sobre, "location", f, der.mano(0, f))
    g.va(sobre, "rotation_euler", 71, 78, (deg(-8), 0, 0), (deg(-8), 0, deg(-25)))
    g.va(sobre, "scale", 71, 77, (1.15,) * 3, (0.72,) * 3)
    g.ve(sobre_ve, (49, 86))


def hacer_copia(g, izq, der, copia, cajon, dentro, vuelan, luz, taza):
    alza = [(deg(-162), deg(s * 24), 0) for s in (-1, 1)]
    izq.quieto(87, PUESTO_I, 25, mira=(0, 40))
    der.quieto(87, OJO, G_OJO, 25, [Z, brazo(OJO, G_OJO, 25, 1, del_tubo(0.08))[0]])
    fija(g, copia, 87, False)
    # 87-99: se abren el cajón y el manual derecho.
    tira_del_cajon(g, izq, cajon, 87)
    izq.dobla(96, 99, 10, 0, previo=0, pasa=0)
    izq.gira(97, 99, 60)
    der.dobla(87, 91, 25, 0, previo=0)
    der.mueve_brazo(1, 87, 91, Z, previo=0, pasa=0)
    der.camina(89, 96, APARTE, G_APARTE)
    der.mira(92, 98, -6, -45)
    g.gesto(copia["tapa"], "rotation_euler", 89, 98, CERRADA, ABIERTA, previo=0.03, pasa=0.05)
    # 100-117: tres hojas, en cadena, del cajón a las páginas.
    for i, (sale, en_cajon, (hojita, vuelo)) in enumerate(zip(cadena(3, 100, 3), dentro, vuelan)):
        llega = sale + 10
        a, b = del_cajon((0, -LARGO * 0.5, 0.05 + 0.05 * (2 - i))), del_manual(DER, (0.02, -0.18 - 0.012 * i, 0.86))
        g.arco(vuelo, sale, llega, a, b, 0.95, 0.9)
        for f in range(sale, llega + 1):
            t = suave((f - sale) / 10)
            tumba = VUELCA - 90 + (TILT + 90 - VUELCA) * min(1, 1.5 * t)
            g.pon(vuelo, "rotation_euler", f, (deg(tumba), deg(16 * sin(2 * pi * t)), 0))
            k = TALLA + (1 - TALLA) * t
            g.pon(vuelo, "scale", f, (k, k, k))
        g.ve(hojita, (sale, 121))
        g.ve(en_cajon, (87, sale - 1))
    izq.mueve_brazo(1, 100, 106, (deg(-88), deg(10), 0), previo=0)
    izq.mira(100, 108, -8, 40)
    der.mira(103, 109, -4, -20)
    g.sacude(der.cabeza, 110, 117, (9, 0, 0), (deg(-4), 0, deg(-20)))
    izq.mueve_brazo(1, 110, 116, Z, previo=0, pasa=0)
    # 118-130: se cierra, salta a tres y luce el piloto. El cajón vuelve a su sitio.
    g.gesto(copia["tapa"], "rotation_euler", 117, 122, ABIERTA, CERRADA, previo=0.05, pasa=0)
    cuenta(g, copia, 122, 127)
    g.ve(luz, (126, 130), (174, FIN))
    g.sacude(taza, 122, 127, (0, 9, 0))
    g.va(cajon, "rotation_euler", 118, 120, (deg(VUELCA), 0, 0), Z)
    g.gesto(cajon, "location", 120, 125, (CAJON[0], CAJON[1] - SALE, CAJON[2]), CAJON, previo=0.04, pasa=0)
    izq.camina(119, 125, PUESTO_I, 25)
    der.salta(122, 127, 0.14)
    for i in (0, 1):
        der.mueve_brazo(i, 121, 126, alza[i], pasa=0.08)


def hacer_entero(g, izq, der, copia, viejo_ve, duplicado, dup_ve, cajon, sueltas, polvo, tubo, giro_tubo, taza, mata):
    izq.quieto(131, PUESTO_I, 25)
    der.quieto(131, APARTE, G_APARTE)
    fija(g, copia, 131, False)
    g.pon(copia["tapa"], "rotation_euler", 131, CERRADA)
    # 131-142: abre el cajón y se asoma. Vacío.
    tira_del_cajon(g, izq, cajon, 131)
    izq.dobla(140, 142, 10, 20, previo=0, pasa=0)
    der.mira(132, 140, 0, -45)
    # 143-150: se encoge de hombros, mirando a la cámara.
    izq.gira(142, 145, 15)
    izq.dobla(142, 146, 20, -4, previo=0)
    izq.mira(142, 145, 4, 0)
    for i, s in ((0, -1), (1, 1)):
        izq.mueve_brazo(i, 142, 147, (deg(-30), deg(-s * 50), 0), pasa=0.14)
    g.sacude(izq.cabeza, 145, 150, (0, 12, 14), (deg(4), 0, 0))
    izq.salta(143, 148, 0.07)
    der.mira(143, 149, 6, -10)
    # 151-163: el duplicado sale del atril izquierdo y cruza. El viejo se va por arriba, detrás del escritorio.
    raiz = duplicado["raiz"]
    reposo = (deg(TILT), 0, 0)
    fija(g, duplicado, 131, True)
    delante, encima, sitio = (IZQ, -0.42, 1.34), (DER, FONDO, 1.8), (DER, FONDO, PIE)
    g.arco(raiz, 151, 155, (IZQ, FONDO - 0.12, PIE + 0.01), delante, 0.03)
    g.arco(raiz, 155, 162, delante, encima, 0.17, 0.1)
    for f in range(151, 163):
        g.pon(raiz, "rotation_euler", f, (deg(TILT), deg(7 * sin(2 * pi * max(0, f - 155) / 7)), 0))
    viejo = copia["raiz"]
    g.pon(viejo, "location", 131, sitio)
    g.va(viejo, "location", 153, 156, sitio, (DER, FONDO, 1.8))
    g.va(viejo, "location", 156, 159, (DER, FONDO, 1.8), (DER, 1.5, 1.8))
    for f in range(159, 163):
        g.pon(viejo, "location", f, (DER, 1.5, 1.8 + (S + 0.04 - 1.8) * ((f - 159) / 3) ** 2))
    g.ve(viejo_ve, (1, 161))  # ya en el suelo, detrás del escritorio
    for ob, lado in ((izq, 55), (der, -30)):
        ob.mira(151, 156, -16, lado)
    for i in (0, 1):
        izq.mueve_brazo(i, 150, 156, Z, previo=0, pasa=0)
    der.mira(157, 162, -22, -50)
    # 164-180: cae a plomo; tiembla todo y vuelan hojas.
    g.cae(raiz, 164, 172, encima, sitio)
    toca = golpe(164, 172)
    g.sacude(raiz, toca, toca + 7, (0, 2.5, 0), reposo)
    g.ve(dup_ve, (151, FIN))
    g.sacude(tubo, toca, toca + 8, (0, 6, 5), giro_tubo)
    g.sacude(taza, toca, toca + 7, (0, 16, 0))
    g.sacude(mata, toca, toca + 8, (4, 6, 0))
    der.salta(toca, toca + 5, 0.15)
    for i, s in ((0, -1), (1, 1)):
        der.mueve_brazo(i, toca, toca + 5, (deg(-160), deg(s * 24), 0), previo=0, pasa=0.1)
    izq.salta(toca + 1, toca + 5, 0.1)
    for i, (ve, h) in enumerate(sueltas):
        (x, y, z), giro = CAIDAS[i]
        a, b = toca + i % 2, toca + 7 + i % 2
        g.arco(h, a, b, (DER + (x - DER) * 0.25, -0.22, 1.12 + 0.06 * (i % 3)), (x, y, z), 0.16)
        for f in range(a, b + 1):
            t = min(1, 1.5 * (f - a) / (b - a))
            g.pon(h, "rotation_euler", f, (deg(-90 * t), deg(360 * (1 - t) * (-1) ** i), deg(giro * t)))
        g.ve(ve, (a, FIN))
    for i, p in enumerate(polvo):
        for f in range(toca, toca + 6):
            k = 0.02 + 0.07 * sin(pi * (f - toca + 1) / 7)
            g.pon(p, "scale", f, (k, k, k))
            g.pon(p, "location", f, (DER + (i - 2) * (0.26 + 0.05 * (f - toca)), -0.3, MESA + 0.05 + 0.02 * (f - toca)))
        for f in (1, toca - 1, toca + 6):
            g.pon(p, "scale", f, (HIDE,) * 3)


# Dónde se posan las hojas sueltas (centro y giro): en el suelo, alrededor del escritorio derecho.
CAIDAS = (
    ((0.12, -0.62, S + 0.02), 24),
    ((0.72, -0.72, S + 0.02), -18),
    ((1.72, -0.62, S + 0.02), 32),
    ((0.28, -1.5, S + 0.02), -40),
    ((-0.32, -1.1, S + 0.02), 12),
)


def build(parent, cfg):
    g = Guion()
    base(parent, 3.1)
    taza, mata = hacer_detalles(parent)
    hacer_mesa(parent, IZQ, cajon=True)
    hacer_mesa(parent, DER)
    for x in (IZQ, DER):
        hacer_atril(parent, x)
    cajon = hacer_cajon(parent)
    campana = hacer_campana(parent)
    tubo, giro_tubo = hacer_catalejo(parent)
    luz = hacer_piloto(parent)

    original = hacer_manual(parent, "Original", COBALTO, COBALTO_2, COBALTO_3)
    original["raiz"].location = (IZQ, FONDO, PIE)  # y ahí se queda: solo gira su tambor
    viejo_ve = group("Copia a la vista", parent)
    copia = hacer_manual(viejo_ve, "Copia", CELESTE, CELESTE_2, CELESTE_3, se_abre=True)
    dup_ve = group("Duplicado a la vista", parent)
    duplicado = hacer_manual(dup_ve, "Duplicado", COBALTO, COBALTO_2, COBALTO_3)

    dentro, vuelan = [], []
    for i in range(3):
        d = group("Hoja en el cajón", cajon)
        hoja(group("Hoja", d, (0, -LARGO * 0.5, 0.05 + 0.05 * (2 - i)), (-pi / 2, 0, 0), TALLA), 0.8, 0.84, 2)
        dentro.append(d)
        ve = group("Hoja a la vista", parent)
        vuelan.append((ve, hoja(group("Hoja en vuelo", ve), 0.8, 0.84)))
    sobre_ve = group("Sobre a la vista", parent)
    sobre = hacer_sobre(group("Sobre", sobre_ve))
    g.pon(sobre, "location", 49, (-0.66, -0.08, MESA + 0.025))
    g.pon(sobre, "scale", 49, (1, 1, 1))
    g.pon(sobre, "rotation_euler", 49, (deg(-82), 0, 0))
    sueltas = []
    for _ in CAIDAS:
        ve = group("Hoja suelta", parent)
        sueltas.append((ve, hoja(group("Hoja", ve), 0.34, 0.42, 1)))
    polvo = []
    for _ in range(5):
        p = group("Polvo", parent)
        ball(p, Z, 1, PAPEL, n=20)
        polvo.append(p)

    izq = Empleado(parent, g, "Empleado del original", COBALTO_3, "#a9b1bd", "#d99a70")
    der = Empleado(parent, g, "Empleado de la copia", CELESTE, "#6b3524", "#a9683f", monyo=True)
    hacer_mira(g, izq, der, original, tubo, giro_tubo)
    hacer_avisa(g, izq, der, campana, sobre, sobre_ve, tubo, giro_tubo)
    hacer_copia(g, izq, der, copia, cajon, dentro, vuelan, luz, taza)
    hacer_entero(g, izq, der, copia, viejo_ve, duplicado, dup_ve, cajon, sueltas, polvo, tubo, giro_tubo, taza, mata)
    g.aplica()
    return dict(ACCIONES)
