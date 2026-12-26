"""La sala de reuniones: la misma toma de la pared rechaza un portátil ajeno y acepta el de la casa.

Una placa de pared enorme, con su boca de red, dos tornillos de latón y un piloto, en un trozo de pared berenjena. A la
izquierda, un teléfono sobre una cajonera y una planta; a la derecha, una mesa de madera clara con dos sillas, una taza
y el cable de la sala. No hay letras ni cifras.

- `llama`: suena el teléfono dos veces y el auricular salta. La visita entra con su portátil (grafito y ámbar) bajo el
  brazo, lo deja en la mesa y lo abre. El piloto de la placa sigue apagado.
- `enchufa`: la visita coge el cable y lo mete en la boca, que tiembla con el clic. La pantalla pasa a coral y ella abre
  los brazos.
- `prueba`: el técnico hace lo mismo con el portátil del Consorcio (porcelana y cian, con escudo). Una ficha cian vuela
  del portátil a la boca, el piloto se enciende en menta, la pantalla también y él levanta el pulgar.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  llama    1 primer timbrazo; la visita entra por delante y se para a mirar el teléfono          reposo 9-10
          11 segundo timbrazo; ella sigue hasta la mesa y se vuelve hacia el tablero             reposo 19-20
          21 deja el portátil (golpea en 25), lo abre y se vuelve hacia la cámara                reposo 29-32
  enchufa 33 coge la clavija y la lleva delante de la boca                                       reposo 42-43
          44 toma impulso y la mete (clic en 49); la placa y la planta tiemblan                  reposo 53-54
          55 la pantalla pasa a coral (56); ella se aparta y abre los brazos                     reposo 61-64
  prueba  65 el técnico coge la misma clavija, la mete (clic en 73) y se aparta                  reposo 77-78
          79 la ficha cian vuela del portátil a la boca (84) y el piloto se enciende en menta    reposo 88-89
          89 la pantalla pasa a menta (90), él da un saltito y levanta el pulgar                 reposo 93-96

La escena está girada `ESC` grados: la cámara ve la pared casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import sacude, valores_lanza
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (6.8, 1.35, -18, 16)
ACCIONES = dict(llama=[1, 32], enchufa=[33, 64], prueba=[65, 96])
# La visita al entrar, el auricular en lo alto, ella andando y con el portátil en el aire, la clavija a medio camino,
# los brazos abiertos de más, la ficha en lo alto del arco y el saltito.
EXTREMOS = [2, 5, 14, 23, 39, 59, 81, 91]
# La persona, junto a la mesa; el portátil, posado y abierto; el piloto, encendido.
LATE_ANCHORS = {"persona": 19, "portatil": 29, "prueba": 84}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "placa": (-0.7567, 1.1793, 2.08),  # esquina lisa de la placa, arriba a la izquierda (siempre)
    "telefono": (-1.9915, -0.583, 1.06),  # frente del teléfono (siempre)
    "portatil": (1.9776, -0.2706, 1.48),  # la pantalla, sobre la mesa (29-96)
    "persona": (0.8342, -0.1065, 1.704),  # la cara, junto a la mesa (19-32, 59-64 y 77-96)
    "llama": (-1.8409, -0.305, 1.38),  # el auricular, que salta (3-6 y 12-16)
    "enchufa": (-0.3274, 1.0224, 1.68),  # la boca de red (siempre); con la clavija metida, 49-64 y 73-96
    "prueba": (-0.3222, 1.0519, 2.36),  # el piloto, en menta (84-96)
    "foco": (0.1534, 0.5822, 1.55),  # entre la placa y la persona
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["prueba"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
REPOSOS = (10, 20, 32, 43, 54, 64, 78, 89, 96)
ESC = -10  # giro de la escena en el mundo; la cámara queda 8 grados a su izquierda

BERENJENA, BERENJENA_2, BERENJENA_3 = "#5d2f59", "#744070", "#43203f"
MADERA, MADERA_2, MADERA_3 = "#e2c08e", "#c99f68", "#a87a47"
CREMA, MARFIL = "#efe3cb", "#f7efdc"
GRAFITO, GRAFITO_2 = "#4a505b", "#343943"
AMBAR = "#f0a73c"
CIAN = "#27bfd2"
GRIS = "#6d7f8d"
SALVIA, SALVIA_2 = "#5c9b85", "#3f8069"
HOJA, HOJA_2 = "#3f8f6c", "#63b184"
BARRO = "#c9775a"

# Pared, placa y boca. `CARA_PLACA` es el plano de delante de la placa y `LABIO`, el del marco de la boca.
MURO = 1.15
PX, PZ, LADO = -0.5, 1.88, 1.5
CARA_PLACA, LABIO = MURO - 0.12, MURO - 0.2
BOCA_Z, PILOTO_Z = 1.68, 2.36
# Mesa y portátiles.
MESA, MESA_L, MESA_F, TABLERO = (1.98, -0.13), 1.55, 1.2, S + 0.76
PA, PF = 0.88, 0.56  # ancho y fondo del portátil
SITIO = (1.95, -0.24, TABLERO)
ABIERTA = -108.0
# Clavija: origen en el centro del mango; el morro mira a su +y.
SUELTA = (1.4, 0.3, TABLERO + 0.14)
ANTE = (PX, 0.5, BOCA_Z)
METIDA = (PX, LABIO - 0.17, BOCA_Z)
PUERTO = (1.66, 0.1, TABLERO + 0.05)
TELEFONO = (-1.86, -0.72)
CAJONERA = 0.56
ESCALA = 1.2
HOMBRO, BRAZO = (0.24, -0.02, 0.86), 0.43
R, R1 = (0.84, 0.04), (0.93, 0.04)  # junto a la mesa; medio paso hacia ella
E, E1 = (0.28, 0.32), (0.22, 0.4)  # ante la boca
GIRO = CAMERA[2] - ESC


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


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


class Guion:
    """El papel de una persona: dónde está, hacia dónde mira y a dónde van sus manos en cada pose.

    Las manos van a un punto del cuerpo («c», sin escalar) o de la escena («e», función de la pose); el brazo apunta
    hacia él y se estira lo justo para tocarlo."""

    def __init__(self, tramo, cuerpo, rumbo, sube, cabeza, anda, manos):
        self.tramo, self.anda, self.manos = tramo, anda, manos
        self.cuerpo, self.rumbo, self.sube, self.cabeza = pista(*cuerpo), pista(*rumbo), pista(*sube), pista(*cabeza)

    def marcha(self, f):
        """(apertura de piernas en grados, bote). Pasos de tres poses; empieza y acaba con los pies juntos."""
        for a, b in self.anda:
            if a < f < b:
                t, junta = pi * (f - a) / 3, min(1, (f - a) / 2, (b - f) / 2)
                return 27 * sin(t) * junta, 0.05 * abs(cos(t)) * junta
        return 0.0, 0.0

    def suelo(self, f):
        return S + self.sube(f) + self.marcha(f)[1]

    def al_cuerpo(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] - x, p[1] - y), -self.rumbo(f))
        return dx / ESCALA, dy / ESCALA, (p[2] - self.suelo(f)) / ESCALA

    def a_la_escena(self, p, f):
        x, y = self.cuerpo(f)
        dx, dy = gira((p[0] * ESCALA, p[1] * ESCALA), self.rumbo(f))
        return x + dx, y + dy, self.suelo(f) + p[2] * ESCALA

    def tramo_mano(self, lado, f):
        filas = self.manos[lado]
        for a, b in zip(filas, filas[1:]):
            if a[0] <= f <= b[0]:
                return a, b
        return (filas[0],) * 2 if f < filas[0][0] else (filas[-1],) * 2

    def mano(self, lado, f):
        """Dónde está la mano, medido en el cuerpo."""
        def sitio(punto):
            _, tipo, p = punto
            return self.al_cuerpo(p(f), f) if tipo == "e" else p
        a, b = self.tramo_mano(lado, f)
        p = sitio(a) if a[1:] == b[1:] else mezcla(sitio(a), sitio(b), suave((f - a[0]) / (b[0] - a[0])))
        if a[1] == b[1] == "c":  # el brazo libre se balancea al andar
            p = (p[0], p[1] + lado * 0.2 * sin(deg(self.marcha(f)[0]) * 1.6), p[2])
        # Entre dos gestos, el brazo no se encoge: la mano da un rodeo.
        hombro = (lado * HOMBRO[0], *HOMBRO[1:])
        d = tuple(q - h for q, h in zip(p, hombro))
        falta = max(1, (0.8 if "c" in a[1] + b[1] else 0.55) * BRAZO / hypot(*d))
        return tuple(h + q * falta for h, q in zip(hombro, d))

    def brazo(self, lado, f):
        """(giro, escala) del brazo, que cuelga hacia -z desde el hombro, para que la mano llegue a su punto."""
        d = tuple(q - h for q, h in zip(self.mano(lado, f), (lado * HOMBRO[0], *HOMBRO[1:])))
        return apunta(d), (1, 1, hypot(*d) / BRAZO)


# La clavija y el portátil de la visita, que van de mano en mano.
# Pasa por detrás de la persona, apuntando de lado, y se endereza al llegar a la boca.
CLAVIJA = pista((1, SUELTA), (37, SUELTA), (38, (1.06, 0.8, 1.46)), (39, (0.6, 0.84, 1.6)), (40, (0.18, 0.84, 1.64)),
                (41, (-0.26, 0.58, 1.67)), (42, ANTE), (44, ANTE), (46, suma(ANTE, (0, -0.12, 0.02))), (49, METIDA),
                (64, METIDA), (65, SUELTA), (67, SUELTA), (68, (0.98, 0.82, 1.48)), (69, (0.42, 0.84, 1.62)),
                (70, (-0.22, 0.58, 1.67)), (71, suma(ANTE, (0, -0.06, 0))), (73, METIDA), (96, METIDA))
CLAVIJA_G = pista((1, 90.0), (40, 90.0), (42, 0.0), (64, 0.0), (65, 90.0), (69, 90.0), (71, 0.0), (96, 0.0))
AGARRE = (0.05, -0.04, 0.17)


def en_clavija(p, f):
    return suma((*gira(p[:2], CLAVIJA_G(f)), p[2]), CLAVIJA(f))


def _clavija(f):
    return en_clavija(AGARRE, f)


def _sobre_clavija(f):
    return suma(en_clavija(AGARRE, f), (0, 0, 0.12))


def coloca(p, donde, vuelco, rumbo):
    """Un punto de una pieza volcada en x y girada en z, en la escena."""
    y, z = gira(p[1:], vuelco)
    return suma((*gira((p[0], y), rumbo), z), donde)


BAJO_BRAZO = (-0.275, 0.03, 0.6)
POSA = (21, 25)


def maleta(f):
    """(sitio, vuelco, rumbo) del portátil de la visita: de canto bajo el brazo hasta 21, y después a la mesa."""
    lleva = VISITA.a_la_escena(BAJO_BRAZO, f), 78.0, VISITA.rumbo(f) - 90
    a, b = POSA
    if f <= a:
        return lleva
    if f >= b:
        return SITIO, 0.0, GIRO
    t = (f - a) / (b - a)
    x, y, z = mezcla(lleva[0], SITIO, suave(t))
    return (x, y - 0.8 * t * (1 - t), z + 0.9 * t * (1 - t)), 78.0 * (1 - suave(t)), GIRO * suave(t)


_COGE = pista((1, (0.0, -PF / 2 - 0.02, 0.05)), (21, (0.0, -PF / 2 - 0.02, 0.05)), (24, (-PA / 2 - 0.02, -0.04, 0.05)))


def _maleta(f):
    return coloca(_COGE(f), *maleta(f))


CAIDA = {s: (s * 0.31, -0.08, 0.45) for s in (-1, 1)}  # la mano, junto al cuerpo

VISITA = Guion(
    (1, 64),
    cuerpo=((1, (-0.55, -2.35)), (2, (-0.57, -2.38)), (8, (0.0, -1.4)), (12, (0.0, -1.4)), (18, R), (20, R), (23, R1),
            (26, R1), (28, R), (32, R), (37, R), (41, E), (45, E), (49, E1), (54, E1), (59, R), (64, R)),
    rumbo=((1, 151), (6, 151), (9, 215), (11, 215), (13, 151), (16, 151), (19, 90), (25, 90), (29, -12), (32, -12),
           (33, 70), (37, 75), (41, 200), (55, 200), (59, 348), (64, 348)),
    sube=((1, 0.0), (21, 0.0), (22, -0.03), (24, 0.0), (55, 0.0), (56, -0.05), (58, 0.07), (60, 0.0)),
    # Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia su izquierda).
    cabeza=((1, (0, 0, 0)), (4, (-8, 0, 20)), (9, (4, 0, 38)), (11, (4, 0, 38)), (15, (0, 0, 0)), (19, (10, 0, 0)),
            (20, (10, 0, 0)), (24, (18, 0, 0)), (29, (-4, 0, -14)), (32, (-4, 0, -14)), (33, (12, 0, 10)),
            (37, (16, 0, 10)), (42, (-6, 0, 12)), (44, (-6, 0, 12)), (46, (-12, 0, 12)), (50, (6, 0, 12)),
            (53, (0, 0, 12)), (55, (0, 0, 12)), (58, (10, -14, 30)), (61, (-6, 14, 0)), (64, (-6, 14, 0))),
    anda=((2, 8), (12, 18), (37, 41), (55, 59)),
    manos={
        -1: ((1, "e", _maleta), (25, "e", _maleta), (28, "c", CAIDA[-1]), (56, "c", CAIDA[-1]),
             (59, "c", (-0.62, -0.26, 1.0)), (61, "c", (-0.58, -0.28, 0.9)), (64, "c", (-0.58, -0.28, 0.9))),
        1: ((1, "c", CAIDA[1]), (21, "c", CAIDA[1]), (24, "c", (0.36, -0.36, 0.72)), (28, "c", CAIDA[1]),
            (33, "c", CAIDA[1]), (35, "e", _sobre_clavija), (36, "e", _clavija), (50, "e", _clavija),
            (53, "c", CAIDA[1]), (56, "c", CAIDA[1]), (59, "c", (0.62, -0.26, 1.0)), (61, "c", (0.58, -0.28, 0.9)),
            (64, "c", (0.58, -0.28, 0.9))),
    },
)

TECNICO = Guion(
    (65, 96),
    cuerpo=((65, R), (67, R), (71, E1), (74, E1), (77, R), (96, R)),
    rumbo=((65, 70), (67, 78), (70, 200), (74, 200), (77, 340), (96, 340)),
    sube=((65, 0.0), (89, 0.0), (90, -0.06), (91, 0.13), (93, 0.0), (96, 0.0)),
    cabeza=((65, (12, 0, 10)), (67, (16, 0, 10)), (71, (-8, 0, 12)), (74, (4, 0, 12)), (77, (-8, 0, 36)),
            (78, (-8, 0, 36)), (84, (-10, 0, -40)), (89, (-10, 0, -40)), (92, (-6, 10, 4)), (96, (-6, 10, 4))),
    anda=((67, 71), (74, 77)),
    manos={
        -1: ((65, "c", CAIDA[-1]), (89, "c", CAIDA[-1]), (92, "c", (-0.36, -0.12, 0.5)),
             (96, "c", (-0.36, -0.12, 0.5))),
        1: ((65, "e", _sobre_clavija), (66, "e", _clavija), (74, "e", _clavija), (77, "c", CAIDA[1]),
            (89, "c", CAIDA[1]), (91, "c", (0.4, -0.38, 1.2)), (93, "c", (0.4, -0.38, 1.1)),
            (96, "c", (0.4, -0.38, 1.1))),
    },
)


def contactos():
    """Avisos de las poses en que una mano no llega a lo que lleva."""
    salida = []
    for guion in (VISITA, TECNICO):
        for lado in (-1, 1):
            for f in range(guion.tramo[0], guion.tramo[1] + 1):
                a, b = guion.tramo_mano(lado, f)
                if a[1:] == b[1:] and a[1] == "e":
                    falta = hypot(*(p - q for p, q in zip(guion.a_la_escena(guion.mano(lado, f), f), a[2](f))))
                    estira = guion.brazo(lado, f)[1][2]
                    if falta > 0.02 or estira > 1.45:
                        salida.append(f"pose {f} lado {lado}: falta {falta:.2f}, brazo x{estira:.2f}")
    return salida


# El cable de la clavija al portátil: una curva cúbica. Con la clavija suelta, descansa en la mesa; con ella en la boca,
# cuelga por detrás de la persona.
_SALE = pista((1, (0.35, 0.02, -0.1)), (37, (0.35, 0.02, -0.1)), (42, (0.3, 0.25, -0.5)), (64, (0.3, 0.25, -0.5)),
              (65, (0.35, 0.02, -0.1)), (67, (0.35, 0.02, -0.1)), (71, (0.3, 0.25, -0.5)))
_ENTRA = pista((1, (2.1, 0.42, TABLERO + 0.05)), (37, (2.1, 0.42, TABLERO + 0.05)), (42, (1.2, 1.4, 1.2)),
               (64, (1.2, 1.4, 1.2)), (65, (2.1, 0.42, TABLERO + 0.05)), (67, (2.1, 0.42, TABLERO + 0.05)),
               (71, (1.2, 1.4, 1.2)))


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def en_cable(t, f):
    cola = en_clavija((0, -0.32, 0), f)
    return cubica(cola, suma(cola, _SALE(f)), _ENTRA(f), PUERTO, t)


# Los timbrazos y el auricular.
TIMBRES = ((2, 7), (11, 17))
CUELGA = (0.0, 0.13, 0.3)


def salto(f):
    """Altura del auricular (0 a 1) y su vuelco."""
    for i, (a, b) in enumerate(TIMBRES):
        if a < f < b:
            t = (f - a) / (b - a)
            return 4 * t * (1 - t) * (0.85 + 0.15 * i), (1 - 2 * i) * 16 * sin(2 * pi * t)
    return 0.0, 0.0


def auricular(f):
    return suma(CUELGA, (0, 0, 0.42 * salto(f)[0]))


def temblor(f):
    for a, b in TIMBRES:
        if a < f < b + 2:
            return 4.5 * sin(pi * (f - a) * 0.85) * (1 - (f - a) / (b + 2 - a))
    return 0.0


VUELO = (79, 84)
FICHA = ((1.9, -0.1, TABLERO + 0.62), (PX, LABIO - 0.42, BOCA_Z + 0.24), 0.75)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        placa=(PX - 0.45, CARA_PLACA, PZ + 0.2),
        telefono=(TELEFONO[0], TELEFONO[1] - 0.2, S + CAJONERA + 0.14),
        portatil=coloca((0, 0.32, 0.36), SITIO, 0, GIRO),
        persona=(*R, S + 1.12 * ESCALA),
        llama=(TELEFONO[0] + 0.1, TELEFONO[1] + 0.1, S + CAJONERA + 0.46),
        enchufa=(PX, LABIO, BOCA_Z),
        prueba=(PX, CARA_PLACA - 0.05, PILOTO_Z),
        foco=(0.05, 0.6, 1.55),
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


# Piezas ----------------------------------------------------------------------------------------------


def hacer_pared(escena):
    """Trozo de pared berenjena con cuarterones, rodapié y remate de madera, y la canaleta que baja a la placa."""
    box(escena, (0, MURO + 0.12, 1.74), (4.7, 0.24, 2.76), BERENJENA, 0.03)
    for x, w in ((-1.88, 0.72), (PX, 1.78), (1.38, 1.62)):
        for dx in (-w / 2, w / 2):
            box(escena, (x + dx, MURO - 0.008, 1.84), (0.035, 0.03, 2.32), BERENJENA_2, 0.01)
        for z in (0.68, 3.0):
            box(escena, (x, MURO - 0.008, z), (w + 0.035, 0.03, 0.035), BERENJENA_2, 0.01)
    box(escena, (0, MURO - 0.02, S + 0.09), (4.74, 0.08, 0.18), MADERA_2, 0.02)
    box(escena, (0, MURO + 0.1, 3.15), (4.8, 0.34, 0.09), MADERA, 0.025)
    box(escena, (PX, MURO - 0.045, 2.87), (0.15, 0.09, 0.5), CREMA, 0.015)
    box(escena, (PX, MURO - 0.05, 2.84), (0.19, 0.11, 0.045), brass(), 0.01)
    # Pizarra con trazos abstractos.
    box(escena, (1.6, MURO - 0.02, 2.42), (1.06, 0.05, 0.7), MADERA_2, 0.02)
    box(escena, (1.6, MURO - 0.045, 2.42), (0.96, 0.02, 0.6), CREMA, 0.008)
    for x, z, w, color in ((1.42, 2.58, 0.44, SALVIA), (1.36, 2.46, 0.32, BERENJENA_2), (1.4, 2.34, 0.4, BERENJENA_2)):
        box(escena, (x, MURO - 0.058, z), (w, 0.01, 0.035), color, 0.004)
    ring(escena, (1.86, MURO - 0.058, 2.44), 0.12, 0.013, AMBAR, rot=FRONT)
    box(escena, (1.6, MURO - 0.07, 2.08), (0.6, 0.1, 0.035), MADERA_3, 0.01)


def hacer_placa(escena):
    """La placa: marco de latón, cuerpo de porcelana, boca con sus contactos, dos tornillos y el piloto.
    Devuelve el grupo que tiembla y el piloto encendido."""
    g = group("Placa", escena, (PX, MURO, PZ))
    box(g, (0, -0.025, 0), (LADO + 0.12, 0.05, LADO + 0.12), brass(), 0.02)
    box(g, (0, -0.07, 0), (LADO, 0.1, LADO), PORCELANA, 0.045)
    box(g, (0, -0.122, 0), (LADO - 0.16, 0.012, LADO - 0.16), MARFIL, 0.005)
    for s in (-1, 1):  # tornillos
        t = group("Tornillo", g, (s * 0.57, -0.13, 0), (0, deg(24 * s), 0))
        cyl(t, Z, 0.075, 0.035, brass(), 0.01, FRONT, n=28)
        box(t, (0, -0.02, 0), (0.11, 0.012, 0.024), MADERA_3, 0.004)
    b = group("Boca", g, (0, 0, BOCA_Z - PZ))
    box(b, (0, -0.128, 0.0), (0.56, 0.02, 0.46), ink, 0.008)
    box(b, (0, -0.128, -0.27), (0.24, 0.02, 0.12), ink, 0.008)
    for x, z, w, h in ((0, 0.265, 0.74, 0.09), (-0.325, 0, 0.09, 0.6), (0.325, 0, 0.09, 0.6),
                       (-0.23, -0.265, 0.26, 0.09), (0.23, -0.265, 0.26, 0.09), (0, -0.355, 0.36, 0.06),
                       (-0.15, -0.32, 0.06, 0.1), (0.15, -0.32, 0.06, 0.1)):
        box(b, (x, -0.16, z), (w, 0.08, h), CELESTE, 0.018)
    for i in range(6):  # contactos
        box(b, (-0.19 + i * 0.076, -0.142, 0.13), (0.036, 0.016, 0.16), brass(), 0.004)
    p = group("Piloto", g, (0, -0.125, PILOTO_Z - PZ))
    cyl(p, Z, 0.135, 0.04, brass(rims), 0.012, FRONT, n=40)
    ball(p, (0, -0.02, 0), (0.095, 0.045, 0.095), GRAFITO, n=28)
    luz = group("Piloto encendido", p, (0, -0.025, 0))
    ball(luz, Z, (0.108, 0.06, 0.108), lit(mint, 1.8), n=28)
    ring(luz, Z, 0.19, 0.018, lit(mint, 1.4), rot=FRONT)
    return g, luz


def hacer_telefono(escena):
    """Cajonera de madera con el teléfono: base, teclado sin cifras, horquilla, piloto y auricular con su cordón."""
    x, y = TELEFONO
    c = group("Cajonera", escena, (x, y, S), (0, 0, deg(GIRO + 6)))
    box(c, (0, 0, CAJONERA / 2 + 0.02), (1.06, 0.78, CAJONERA - 0.08), MADERA, 0.03)
    box(c, (0, 0, CAJONERA - 0.02), (1.14, 0.86, 0.05), MADERA_2, 0.018)
    for z in (0.18, 0.4):
        box(c, (0, -0.398, z), (0.94, 0.025, 0.18), CREMA, 0.012)
        cyl(c, (0, -0.43, z), 0.035, 0.05, brass(), 0.01, FRONT, n=20)
    for s in (-1, 1):
        for d in (-0.28, 0.28):
            cyl(c, (s * 0.4, d, 0.03), 0.035, 0.07, MADERA_3, 0.008, n=16)
    t = group("Teléfono", c, (0, 0.0, CAJONERA + 0.005), Z, 1.22)
    box(t, (0, 0, 0.06), (0.76, 0.62, 0.11), PORCELANA, 0.035)
    cuna = group("Frente", t, (0, -0.03, 0.13), (deg(14), 0, 0))
    box(cuna, Z, (0.7, 0.52, 0.1), PORCELANA, 0.03)
    box(cuna, (0.09, -0.07, 0.053), (0.42, 0.3, 0.012), NIEBLA, 0.005)
    for i in range(9):  # teclas lisas
        box(cuna, (-0.03 + (i % 3) * 0.12, 0.03 - (i // 3) * 0.095, 0.068), (0.085, 0.065, 0.03), BERENJENA_2, 0.012)
    cyl(cuna, (-0.23, 0.0, 0.055), 0.05, 0.02, GRAFITO, 0.006, n=24)
    aviso = group("Aviso", cuna, (-0.23, 0.0, 0.068))
    ball(aviso, Z, (0.06, 0.06, 0.035), lit(amber, 1.8), n=20)
    for s in (-1, 1):
        box(t, (s * 0.24, 0.13, 0.21), (0.09, 0.16, 0.12), PORCELANA, 0.025)
    a = group("Auricular", t, CUELGA)
    box(a, (0, 0, 0.05), (0.6, 0.12, 0.07), BERENJENA_3, 0.03)
    for s in (-1, 1):
        cyl(a, (s * 0.31, 0, 0.005), 0.115, 0.11, BERENJENA_3, 0.03, n=32)
        cyl(a, (s * 0.31, 0, 0.066), 0.075, 0.02, brass(), 0.006, n=28)
    # Ondas a los lados, en dos tamaños que se alternan.
    ondas = []
    for r in (0.0, 0.1):
        o = group("Ondas", t, (0, -0.02, 0.5))
        for s in (-1, 1):
            for q in (0.52, 0.66):
                medio = 0 if s > 0 else pi
                ring(o, Z, q + r, 0.018, lit(amber, 1.2), a0=medio - 0.42, a1=medio + 0.42, rot=FRONT)
        ondas.append(o)
    return t, a, aviso, ondas


def hacer_cordon(t):
    """Cordón del auricular a la base, en eslabones que lo siguen."""
    def punto(u, f):
        x, y, z = suma(auricular(f), (-0.34, -0.02, -0.02))
        return cubica((x, y, z), (x - 0.16, y - 0.05, z - 0.3), (-0.56, -0.2, 0.0), (-0.38, -0.2, 0.05), u)
    hacer_cable(t, 8, punto, 0.02, BERENJENA_2)


def hacer_cable(par, n, punto, r, color):
    """Cable flexible de `n` eslabones; `punto(t, f)` da la curva en cada pose."""
    for i in range(n):
        g = group("Eslabón", par)
        cyl(g, (0, 0, -0.5), r, 1.0, color, 0.001, n=14)
        ball(group("Junta", g), Z, r, color, n=12) if i == 0 else None

        def tramo(f, i=i):
            return punto(i / n, f), punto((i + 1) / n, f)

        def largo(f, tramo=tramo):
            a, b = tramo(f)
            return 1, 1, hypot(*(q - p for p, q in zip(a, b))) * 1.05
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(tuple(q - p for p, q in zip(*tramo(f)))))
        graba(g, "scale", largo)


def hacer_clavija(escena):
    """Clavija grande: mango cian con estrías, morro claro con contactos de latón y pestaña."""
    g = group("Clavija", escena)
    box(g, Z, (0.34, 0.34, 0.28), CIAN, 0.05)
    for y in (-0.09, 0.0, 0.09):
        box(g, (0, y, 0.0), (0.36, 0.035, 0.3), CARA, 0.012)
    box(g, (0, 0.25, 0.0), (0.3, 0.18, 0.24), PORCELANA, 0.02)
    for i in range(4):
        box(g, (-0.09 + i * 0.06, 0.26, 0.122), (0.032, 0.15, 0.014), brass(), 0.004)
    cyl(g, (0, -0.24, 0), 0.055, 0.16, CARA, 0.015, FRONT, n=24, top=0.085)
    graba(g, "location", CLAVIJA)
    graba(g, "rotation_euler", lambda f: (0, 0, deg(CLAVIJA_G(f))))
    return g


def escudo(par, sitio, color, alto=0.2, giro=Z):
    """Escudo en relieve, tumbado en el plano x-y (la punta, hacia -y)."""
    g = group("Escudo", par, sitio, giro, alto / 0.2)
    box(g, (0, 0.035, 0), (0.16, 0.1, 0.03), color, 0.012)
    box(g, (0, -0.02, 0), (0.113, 0.113, 0.03), color, 0.01, (0, 0, deg(45)))
    box(g, (0, 0.02, 0.016), (0.022, 0.11, 0.012), PORCELANA, 0.004)
    box(g, (0, 0.03, 0.016), (0.085, 0.022, 0.012), PORCELANA, 0.004)
    return g


def hacer_portatil(par, casa):
    """Portátil con el origen en el centro de su base; la tapa gira atrás. Devuelve la tapa y las pantallas."""
    cuerpo, tapa_, teclas = (PORCELANA, CIAN, CARA) if casa else (GRAFITO, AMBAR, GRAFITO_2)
    box(par, (0, 0, 0.028), (PA, PF, 0.055), cuerpo, 0.02)
    for i in range(3):
        box(par, (0, 0.15 - i * 0.085, 0.057), (PA - 0.16, 0.062, 0.012), teclas, 0.005)
    box(par, (0, -0.19, 0.057), (0.26, 0.12, 0.01), NIEBLA if casa else GRIS, 0.004)
    if casa:
        escudo(par, (-0.31, -0.19, 0.06), CIAN, 0.17)
    for s in (-1, 1):
        cyl(par, (s * 0.3, PF / 2 - 0.005, 0.06), 0.025, 0.14, brass(rims), 0.006, (0, pi / 2, 0), n=16)
    t = group("Tapa", par, (0, PF / 2, 0.065))
    box(t, (0, -PF / 2, 0.02), (PA, PF, 0.04), tapa_, 0.018)
    box(t, (0, -PF / 2, -0.002), (PA - 0.04, PF - 0.04, 0.012), cuerpo, 0.005)
    if casa:
        escudo(t, (0, -PF / 2, 0.05), PORCELANA, 0.3, (0, 0, pi))
        escudo(t, (0, -PF / 2, 0.062), CIAN, 0.2, (0, 0, pi))
    else:
        cyl(t, (0, -PF / 2, 0.045), 0.07, 0.016, GRAFITO, 0.005, n=28)
    # Pantallas: en el dorso de la tapa, así que miran a la cámara cuando se abre (arriba es -y).
    m = -PF / 2
    pantallas = {}
    for nombre, color in (("gris", GRIS), ("coral", lit(coral, 1.0)), ("menta", lit(mint, 1.0))):
        if nombre == ("coral" if casa else "menta"):
            continue
        p = group("Pantalla " + nombre, t, (0, m, -0.012))
        box(p, Z, (PA - 0.1, PF - 0.1, 0.012), color, 0.005)
        if nombre == "gris":
            box(p, (0, 0, -0.008), (0.2, 0.03, 0.008), NIEBLA, 0.003)
        elif nombre == "coral":
            for a in (45, -45):
                box(p, (0, 0, -0.01), (0.34, 0.06, 0.012), PORCELANA, 0.005, (0, 0, deg(a)))
        else:
            line(p, [(-0.15, 0.0, -0.012), (-0.04, 0.1, -0.012), (0.17, -0.12, -0.012)], 0.032, PORCELANA)
        pantallas[nombre] = p
    return t, pantallas


def hacer_persona(escena, guion, nombre, torso, manga, pelo, piel, extra):
    """Persona articulada que sigue su guion. Devuelve el soporte."""
    ve = group(nombre, escena)
    raiz = group("Sitio", ve)
    c = group("Cuerpo", raiz, Z, Z, ESCALA)
    for s in (-1, 1):
        p = group("Pierna", c, (s * 0.1, 0, 0.48))
        cyl(p, (0, 0, -0.22), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(p, (0, -0.04, -0.44), (0.15, 0.25, 0.08), ink, 0.035)
        graba(p, "rotation_euler", lambda f, s=s: (deg(s * guion.marcha(f)[0]), 0, 0))
        b = group("Brazo", c, (s * HOMBRO[0], *HOMBRO[1:]))
        ball(b, Z, 0.078, manga)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, manga, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, brass(rims), 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, piel)
        graba(b, "rotation_euler", lambda f, s=s: guion.brazo(s, f)[0])
        graba(b, "scale", lambda f, s=s: guion.brazo(s, f)[1])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, torso, 0.08, top=0.18)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, piel)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), piel)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), pelo)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    extra(c, n)
    graba(raiz, "location", lambda f: (*guion.cuerpo(f), guion.suelo(f)))
    graba(c, "rotation_euler", lambda f: (0, 0, deg(guion.rumbo(f))))
    graba(n, "rotation_euler", lambda f: tuple(deg(v) for v in guion.cabeza(f)))
    visible(ve, guion.tramo)
    return ve


def aire_visita(c, n):
    """Solapas, coleta y la acreditación blanca colgada."""
    ball(n, (0, 0.24, 0.2), (0.08, 0.08, 0.08), "#4b4d55", n=18)
    ball(n, (0, 0.29, 0.06), (0.06, 0.055, 0.15), "#4b4d55", n=18)
    ring(n, (0, 0.21, 0.2), 0.05, 0.016, AMBAR, rot=FRONT)
    line(c, [(-0.1, -0.16, 0.9), (0, -0.215, 0.7), (0.1, -0.16, 0.9)], 0.011, PORCELANA)
    box(c, (0, -0.232, 0.64), (0.13, 0.02, 0.16), PORCELANA, 0.012)
    box(c, (0, -0.245, 0.66), (0.06, 0.01, 0.06), GRIS, 0.004)
    box(c, (0, -0.245, 0.6), (0.09, 0.01, 0.018), GRIS, 0.004)


def aire_tecnico(c, n):
    """Cuello de la camisa, cremallera del chaleco, bolsillos y cinturón."""
    ring(c, (0, 0, 0.905), 0.1, 0.026, MARFIL)
    box(c, (0, -0.205, 0.7), (0.022, 0.03, 0.34), PORCELANA, 0.006, (deg(5), 0, 0))
    for s in (-1, 1):
        box(c, (s * 0.1, -0.198, 0.58), (0.1, 0.03, 0.1), "#1e9fb0", 0.012, (0, 0, deg(24 * s)))
    cyl(c, (0, 0, 0.465), 0.225, 0.05, ink, 0.012)
    box(c, (0, -0.222, 0.465), (0.07, 0.02, 0.05), brass(), 0.008)


def hacer_silla(escena, x, y, giro):
    g = group("Silla", escena, (x, y, S), (0, 0, deg(giro)))
    box(g, (0, 0, 0.44), (0.52, 0.5, 0.06), MADERA, 0.022)
    box(g, (0, -0.01, 0.485), (0.46, 0.43, 0.06), SALVIA, 0.026)
    for s in (-1, 1):
        for d in (-0.2, 0.2):
            cyl(g, (s * 0.21, d, 0.21), 0.026, 0.42, MADERA_3, 0.006, n=14)
        cyl(g, (s * 0.21, 0.23, 0.7), 0.026, 0.5, MADERA_3, 0.006, n=14)
    box(g, (0, 0.23, 0.86), (0.52, 0.055, 0.26), SALVIA_2, 0.024)


def hacer_mesa(escena):
    """Mesa de reuniones con dos sillas, la taza y un cuaderno."""
    x, y = MESA
    box(escena, (x, y, TABLERO - 0.035), (MESA_L, MESA_F, 0.07), MADERA, 0.028)
    box(escena, (x, y, TABLERO - 0.1), (MESA_L - 0.16, MESA_F - 0.16, 0.07), MADERA_2, 0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(escena, (x + sx * (MESA_L / 2 - 0.13), y + sy * (MESA_F / 2 - 0.13), S + 0.33), 0.045, 0.66, MADERA_3,
                0.012, n=20, top=0.06)
    hacer_silla(escena, 2.02, 0.68, 0)
    hacer_silla(escena, 2.18, -1.16, 152)
    t = group("Taza", escena, (2.56, -0.5, TABLERO))
    cyl(t, (0, 0, 0.012), 0.13, 0.024, MARFIL, 0.008, n=32)
    cyl(t, (0, 0, 0.11), 0.07, 0.17, BERENJENA_2, 0.02, n=32, top=0.085)
    cyl(t, (0, 0, 0.19), 0.07, 0.014, "#5a3524", 0.004, n=28)
    ring(t, (0.1, 0, 0.11), 0.05, 0.016, BERENJENA_2, rot=FRONT)


def hacer_planta(escena):
    """Planta alta en la esquina. Devuelve la mata, que se mece."""
    m = group("Planta", escena, (-1.92, 0.72, S))
    cyl(m, (0, 0, 0.19), 0.17, 0.38, BARRO, 0.03, top=0.23)
    ring(m, (0, 0, 0.36), 0.225, 0.024, BARRO)
    cyl(m, (0, 0, 0.365), 0.2, 0.02, MADERA_3, 0.004)
    mata = group("Mata", m, (0, 0, 0.37))
    for i, (giro, incl, alto) in enumerate(((10, 6, 1.35), (75, 17, 1.05), (150, 14, 1.15), (225, 15, 0.9),
                                            (290, 19, 1.0), (30, 26, 0.62), (190, 28, 0.6))):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.014, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.12, 0.24), HOJA if i % 2 else HOJA_2, n=16)
    return mata


# Montaje ---------------------------------------------------------------------------------------------


def anima_telefono(escena):
    t, a, aviso, ondas = hacer_telefono(escena)
    hacer_cordon(t)
    graba(t, "rotation_euler", lambda f: (0, deg(temblor(f)), 0))
    graba(a, "location", auricular)
    graba(a, "rotation_euler", lambda f: (0, deg(salto(f)[1]), 0))
    visible(aviso, *TIMBRES)
    visible(ondas[0], (3, 3), (5, 5), (12, 12), (14, 14), (16, 16))
    visible(ondas[1], (4, 4), (6, 6), (13, 13), (15, 15))


def anima_portatiles(escena):
    """El de la visita llega bajo su brazo; el del Consorcio está en la mesa desde el corte."""
    ve = group("Portátil de la visita", escena)
    g = group("Llevado", ve)
    respingo = group("Respingo", g)
    tapa, pantallas = hacer_portatil(respingo, False)
    graba(g, "location", lambda f: maleta(f)[0])
    graba(g, "rotation_euler", lambda f: (deg(maleta(f)[1]), 0, deg(maleta(f)[2])))
    abre = pista((1, 0.0), (25, 0.0), (28, ABIERTA - 7), (29, ABIERTA), (64, ABIERTA))
    graba(tapa, "rotation_euler", lambda f: (deg(abre(f)), 0, 0))
    sacude(respingo, 55, 61, (0, 5, 0))
    limites(respingo, "rotation_euler", Z)
    visible(pantallas["gris"], (1, 55))
    visible(pantallas["coral"], (56, 64))
    visible(ve, (1, 64))

    ve = group("Portátil del Consorcio", escena)
    g = group("En la mesa", ve, SITIO, (0, 0, deg(GIRO)))
    tapa, pantallas = hacer_portatil(g, True)
    tapa.rotation_euler = (deg(ABIERTA), 0, 0)
    sacude(tapa, 89, 93, (5, 0, 0))
    limites(tapa, "rotation_euler", (deg(ABIERTA), 0, 0))
    visible(pantallas["gris"], (65, 89))
    visible(pantallas["menta"], (90, 96))
    visible(ve, (65, 96))


def marcas_de_clic(escena, *tramos):
    """Rayitas claras alrededor de la boca en cada clic."""
    g = group("Clic", escena, (PX, LABIO - 0.03, BOCA_Z))
    for a in (20, 50, 130, 160, 205, 335):
        c, d = cos(deg(a)), sin(deg(a))
        box(g, (0.56 * c, 0, 0.5 * d), (0.17, 0.03, 0.04), lit(amber, 0.9), 0.012, (0, -deg(a), 0))
    visible(g, *tramos)


def anima_ficha(escena, giro):
    """La ficha de identificación vuela en arco a la boca, con dos estelas."""
    inicio, fin = VUELO
    for i, talla in enumerate((1.0, 0.5, 0.32)):
        camino = dict(valores_lanza(inicio, fin, *FICHA))
        ve = group("Ficha a la vista", escena)
        g = group("Ficha", ve, Z, (0, 0, deg(giro)), talla)
        if i:
            ball(g, Z, 0.13, lit(co, 1.3), n=20)
        else:
            cyl(g, Z, 0.19, 0.07, lit(CIAN, 0.7), 0.02, FRONT, n=48)
            ring(g, (0, -0.035, 0), 0.165, 0.016, PORCELANA, rot=FRONT)
            escudo(g, (0, -0.045, 0), PORCELANA, 0.21, FRONT)
        graba(g, "location", lambda f, i=i: camino[min(fin, max(inicio, f - i))])
        visible(ve, (inicio + i, fin - 1 + (i > 0)))


def anima_pulgar(escena):
    """El pulgar del técnico, sobre su mano."""
    ve = group("Pulgar", escena)
    g = group("En la mano", ve)
    cyl(g, (0, 0, 0.1), 0.05, 0.13, "#be7556", 0.024, n=20)
    graba(g, "location", lambda f: TECNICO.a_la_escena(TECNICO.mano(1, max(f, 65)), max(f, 65)))
    visible(ve, (91, 96))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), 2.62, 0.012, MADERA_2, 0.004, n=112)
    for i in range(7):  # juntas de la tarima
        y = -2.1 + i * 0.7
        largo = 2 * (2.58 ** 2 - y ** 2) ** 0.5
        box(escena, (0, y, S + 0.001), (largo, 0.016, 0.004), MADERA_3, 0.001)
    giro = cfg.get("angle", CAMERA[2]) - ESC
    hacer_pared(escena)
    placa, piloto = hacer_placa(escena)
    hacer_mesa(escena)
    mata = hacer_planta(escena)
    hacer_clavija(escena)
    hacer_cable(escena, 16, en_cable, 0.036, CARA)
    anima_telefono(escena)
    anima_portatiles(escena)
    hacer_persona(escena, VISITA, "Visita", "#c78a45", "#c78a45", "#4b4d55", "#e0a67c", aire_visita)
    hacer_persona(escena, TECNICO, "Técnico", CIAN, MARFIL, "#332435", "#be7556", aire_tecnico)
    anima_pulgar(escena)
    anima_ficha(escena, giro)
    marcas_de_clic(escena, (49, 50), (73, 74))
    # Reacciones: la placa con cada clic y con la ficha; la planta, además, con el timbre.
    for tramo, grados in (((49, 53), 2.4), ((73, 77), 2.4), ((84, 88), 1.6)):
        sacude(placa, *tramo, grados)
    limites(placa, "rotation_euler", Z)
    for tramo in ((11, 19), (49, 53), (73, 77), (84, 88)):
        sacude(mata, *tramo, (3, 5, 0))
    limites(mata, "rotation_euler", Z)
    visible(piloto, (84, 96))
    return dict(ACCIONES)
