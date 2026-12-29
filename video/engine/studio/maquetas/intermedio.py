"""El intermedio: manejar el servidor desde fuera, y por dónde pasa la conexión.

A la izquierda, un rincón de oficina de pared mostaza: la técnica de la empresa (chaqueta mostaza, coleta negra), de
perfil ante una mesa con un portátil grande. A la derecha, la sala de pared azul tinta: el servidor de banda menta y,
detrás, una consola alta con un monitor grande. En medio queda un tramo libre, donde aparece la torre-garita turquesa
del vocabulario común. No hay letras ni cifras: las pantallas enseñan una ventana celeste con barra de latón.

- `maneja`: del portátil sale un cable claro que cruza y se enchufa en el servidor; la técnica mueve el ratón y la
  ventana se mueve igual en el portátil y en el monitor: sube en los dos y luego se desliza a un lado en los dos.
- `puente`: la torre está en el centro. El cable claro se enchufa en ella; la linterna se inclina hacia la técnica,
  que enseña su acreditación, y se pone menta; por el otro lado sale un cable azul hasta el servidor y el monitor se
  enciende.
- `pasarela`: con los dos cables puestos, entre la torre y el servidor crece un muro de ladrillo con un único paso para
  el cable. El globo de Internet asoma por encima de la pared y lanza dos llaves coral: una choca con las almenas y
  otra con el muro; rebotan y caen al suelo. El servidor ni se mueve.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  maneja    1 la clavija da un salto (2), vuela (3-8) y se enchufa en el servidor, que tiembla; el cable se
              comba y el monitor se enciende con su ventana (9-11)                                   reposo 12-13
           14 la técnica empuja el ratón (14-19) y la ventana sube en las dos pantallas (15-21), que cabecean  22-24
           25 lleva el ratón a un lado (25-29) y la ventana se desliza en las dos (25-30); la planta se mece   31-34
  puente   35 la clavija clara salta (36), vuela a la torre (37-42) y se enchufa; la linterna se vuelve (42-46) 46-47
           48 la linterna se inclina hacia la técnica (48-53), que levanta la acreditación (49-54); el cristal
              pasa a menta (55) y la linterna asiente                                                reposo 59-60
           61 la linterna mira al servidor; sale el cable azul (61), vuela (62-65) y se enchufa: el servidor
              tiembla, el monitor se enciende (66) y la técnica baja el brazo                        reposo 69-72
  pasarela 73 la linterna mira a la derecha; crecen los dos machones del muro (74-79) y el dintel cae en el hueco,
              sobre el cable (77-82; golpea en 80): saltan la caja de herramientas y la planta       reposo 83-84
           85 el globo asoma tras la pared mostaza (85-90) girando; la linterna y la técnica lo miran (86-92)  93-94
           95 primera llave (95-98) contra las almenas, rebota y cae (102); segunda (96-100) contra el muro,
              rebota y cae (103); la linterna se sacude y la técnica se cubre                        reposo 103-106
"""

from math import asin, atan2, cos, degrees, pi, radians as deg, sin

from maquetas.gestos import valores_cae, valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, lit, mint, rims, ring

CAMERA = (6.8, 1.4, -4, 16)
ACCIONES = dict(maneja=[1, 34], puente=[35, 72], pasarela=[73, 106])
# La clavija en su salto y en lo alto de cada vuelo, la acreditación en alto, el dintel arriba, el muro y el globo
# pasados de altura, y las llaves en lo alto de cada arco.
EXTREMOS = [2, 6, 36, 40, 53, 64, 77, 78, 89, 96, 97, 99, 101]
# El cable, tendido; la torre, desde el corte; la linterna, en menta; el muro, crecido, y su paso, con el dintel puesto;
# el globo, asomado.
LATE_ANCHORS = {"maneja": 8, "torre": 35, "puente": 55, "muro": 79, "pasarela": 82, "globo": 90}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "portatil1": (-1.5846, 0.4751, 1.2983),  # el centro de la pantalla del portátil (siempre)
    "servidor": (1.86, -0.74, 1.47),  # el piloto del servidor de banda menta (siempre)
    "monitor": (2.3, 0.31, 2.1),  # el centro del monitor (siempre; encendido en 9-34 y desde 66)
    "torre": (0.04, -0.95, 2.37),  # el frente de la torre, sobre el cerco de latón (35-106)
    "muro": (1.452, -0.194, 1.87),  # lo alto de la cara del muro que se ve (79-106)
    "globo": (-1.55, 2.1, 2.98),  # el globo, asomado tras la pared mostaza (90-106)
    "maneja": (0.2106, -0.2168, 0.6675),  # el centro del cable claro, tendido del portátil al servidor (8-34)
    "puente": (0.04, -0.35, 3.03),  # el cristal de la linterna (35-106; menta en 55-72)
    "pasarela": (1.2492, -0.4644, 0.942),  # el paso del cable por el muro (82-106; el cable, desde 65)
    "foco": (0.0, 0.0, 1.5),  # sobre el centro de la peana
}

S = 0.37  # suelo: un disco sobre la tapa de la peana
T = S + 0.46  # tablero de la mesa
FIN = ACCIONES["pasarela"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
GIRO = "rotation_euler"
OCULTO, UNO = (HIDE,) * 3, (1.0, 1.0, 1.0)
LADO = (0, pi / 2, 0)  # un cilindro tumbado a lo largo de x

MOSTAZA, PARED, TINTA, TURQUESA, TURQUESA_2 = "#d9a441", "#dcae45", "#2f4f8f", "#1f7a78", "#175f5e"
GRAFITO, GRAFITO_2, PIZARRA, PIEL, PELO = "#4a4f5c", "#33373f", "#56607a", "#c98d6b", "#2b2330"
TEJA, TEJA_2, MORTERO, PIEDRA, MARFIL = "#b4573a", "#9c4a31", "#e6d3bd", "#d8cdbb", "#f7efdc"
SUELO, ALFOMBRA, LOSA, MADERA, MADERA_2 = "#d9d2c4", "#ecdcae", "#c5d3e6", "#c9a678", "#a98558"
CLARO, AZUL, AZUL_GRIS, LILA, HOJA_1, HOJA_2 = "#f2ead8", "#2f6fa8", "#8fa3bf", "#b9b3d1", "#3f8f6c", "#63b184"

FONDO = 1.55  # las dos paredes
MESA = (-1.75, 0.1)
PORTATIL, VUELTO = (-1.7, 0.12, T), -18.0  # girado hacia la técnica
TECNICA, RUMBO, K = (-2.62, -0.15, S + 0.012), 102.0, 0.8  # mira hacia +x, un poco vuelta a la cámara
HOMBRO, BRAZO = (0.235, 0.0, 0.84), 0.42
TORRE, SERVIDOR, CONSOLA = (0.04, -0.35, S), (1.86, -0.45, S), (2.3, 0.35, S)
MURO, MURO_G, LARGO, GRUESO, ALTO = (1.26, -0.3, S), 53.13, 1.4, 0.18, 1.8  # enseña la cara del lado del servidor
GLOBO, BAJO, ASOMA = (-1.55, 2.1), 1.98, 2.98
PLANTA, CAJA = (-1.7, -1.55, S), (2.15, -1.25, S)
TRAMOS = 10
EJE = (1.0, 0.0, 0.0)  # las tomas de la torre y del servidor se enchufan a lo largo de x
W0, W1, W2 = (-0.22, 0.0, -0.12), (-0.22, 0.0, 0.12), (0.22, 0.0, 0.12)  # la ventana, en su pantalla
M0, M1, M2 = (-2.3, -0.24, T + 0.04), (-2.18, -0.24, T + 0.04), (-2.18, -0.35, T + 0.04)  # el ratón
ASIDA = (0.0, 0.0, 0.1)  # la mano, sobre el ratón
LIBROS = ((-1.28, 0.08, 0.26, AZUL_GRIS), (-1.18, 0.07, 0.22, LILA), (-1.09, 0.09, 0.28, MARFIL))  # x, ancho, alto


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def resta(a, b):
    return tuple(p - q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def coloca(p, sitio, giro):
    """Un punto de una pieza girada `giro` grados y puesta en `sitio`, en la maqueta."""
    return suma((*gira(p, giro), p[2]), sitio)


def en_tapa(p):
    """Un punto de la tapa del portátil (12 grados echada atrás), en la maqueta."""
    y, z = gira(p[1:], -12)
    return coloca((p[0], y + 0.3, z + 0.075), PORTATIL, VUELTO)


SALE_EJE = (*gira((1.0, 0.0), VUELTO), 0.0)
SALE_1, RECOGIDO_1 = (coloca((x, 0.3, 0.075), PORTATIL, VUELTO) for x in (0.54, 0.66))  # toma del portátil
EN_TORRE, SALE_2, RECOGIDO_2 = (suma(TORRE, (x, 0, 0.62)) for x in (-0.635, 0.635, 0.755))
EN_SERVIDOR = suma(SERVIDOR, (-0.31, 0, 0.7))
COMBA_1, COMBA_T, COMBA_2 = 0.32, 0.05, 0.1  # lo que cuelga cada cable: al servidor, a la torre y el azul
HOMBRO_D = coloca(tuple(K * v for v in (-HOMBRO[0], 0, HOMBRO[2])), TECNICA, RUMBO)
AL_LADO, EN_ALTO, ESCUDO = (suma(HOMBRO_D, d) for d in ((0.02, -0.03, -0.335), (0.2, -0.08, 0.31), (0.1, -0.1, 0.33)))
BOCA = (-1.45, 1.75, 3.15)  # por donde el globo suelta las llaves
TOCA_1, SUELO_1 = suma(TORRE, (-0.93, 0.15, 2.41)), (-0.9, -1.4, S + 0.032)  # la punta, en las almenas
TOCA_2, SUELO_2 = (1.48, 0.02, S + ALTO + 0.19), (1.3, -1.5, S + 0.032)  # sobre la albardilla del muro


def curva(a, b, sale, entra, comba):
    """Un cable que sale de `a` y entra en `b` por sus tomas y cuelga `comba` en el centro: función del punto en t."""
    d = 0.35 * sum(v * v for v in resta(b, a)) ** 0.5
    p1 = suma(a, (sale[0] * d, sale[1] * d, sale[2] * d - 4 * comba / 3))
    p2 = suma(b, (-entra[0] * d, -entra[1] * d, -entra[2] * d - 4 * comba / 3))

    def punto(t):
        u = 1 - t
        pesos = (u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3)
        return tuple(sum(k * c for k, c in zip(pesos, eje)) for eje in zip(a, p1, p2, b))

    return punto


def orienta(d):
    """(giro en grados, largo) para tumbar el eje z de una pieza sobre el vector `d`."""
    largo = sum(v * v for v in d) ** 0.5
    return (-degrees(asin(d[1] / largo)), degrees(atan2(d[0], d[2])), 0.0), largo


def paso():
    """Por dónde cruza el cable azul la línea del muro: (sitio a lo largo del muro, altura sobre el suelo)."""
    punto = curva(SALE_2, EN_SERVIDOR, EJE, EJE, COMBA_2)
    for i in range(401):
        p = punto(i / 400)
        a_lo_largo, fuera = gira((p[0] - MURO[0], p[1] - MURO[1]), -MURO_G)
        if fuera <= 0:
            return round(a_lo_largo, 3), round(p[2] - S, 3)


PASO = paso()
UMBRAL, DINTEL = PASO[1] - 0.14, PASO[1] + 0.14  # el paso del cable, entre el umbral y el dintel


class Canal:
    """Valor de un campo en cada pose (los giros, en grados). Lo que escribe un tramo dura hasta que otro lo cambia."""

    def __init__(self, valor):
        self.v = [valor] * (FIN + 2)

    def pon(self, f, valor):
        self.v[f:] = [valor] * (FIN + 2 - f)
        return self

    def serie(self, valores):
        for f, valor in valores:
            self.v[f] = valor
        return self.pon(*valores[-1])

    def gesto(self, a, b, hasta, previo=0.08, pasa=0.06):
        """Retrocede, va, se pasa y se asienta."""
        return self.serie(valores_gesto(a, b, self.v[a], hasta, previo, pasa))

    def va(self, a, b, hasta):
        return self.gesto(a, b, hasta, 0, 0)

    def sacude(self, a, b, cuanto):
        """Temblor que se apaga alrededor del valor que tiene."""
        quieto = self.v[a]
        return self.serie([(f, quieto if f in (a, b) else suma(quieto, g)) for f, g in valores_sacude(a, b, cuanto)])

    def lanza(self, a, b, hasta, altura):
        return self.serie(valores_lanza(a, b, self.v[a], hasta, altura))

    def bote(self, f, alto):
        """Saltito de tres poses desde donde está."""
        p = self.v[f]
        return self.serie([(f, p), (f + 1, suma(p, (0, 0, alto))), (f + 2, p)])


def visto(*tramos):
    """Escala por pose de algo que solo se ve en los intervalos [(primera, última)]."""
    return [UNO if any(a <= f <= b for a, b in tramos) else OCULTO for f in range(FIN + 2)]


def cable(origen, sale, cabeza, entra, comba):
    """Por pose, (sitio, giro, escala) de los tramos de un cable y, al final, de su clavija."""

    def pose(f):
        punto = curva(origen, cabeza.v[f], sale, entra.v[f], comba.v[f][0])
        nudos = [punto(i / TRAMOS) for i in range(TRAMOS + 1)]
        piezas = []
        for a, b in zip(nudos, nudos[1:]):
            giro, largo = orienta(resta(b, a))
            piezas.append((mezcla(a, b, 0.5), giro, (1.0, 1.0, largo + 0.012)))
        return piezas + [(nudos[-1], giro, UNO)]

    return [pose(f) for f in range(FIN + 2)]


def brazo(mano):
    """Por pose, (giro, escala) del brazo derecho de la técnica para que su mano esté en `mano`."""

    def pose(f):
        d = resta(mano.v[f], HOMBRO_D)
        x, y = gira(d, -RUMBO)
        largo = (x * x + y * y + d[2] ** 2) ** 0.5
        return (degrees(asin(y / largo)), degrees(atan2(-x, -d[2])), 0.0), (1.0, 1.0, largo / K / BRAZO)

    return [pose(f) for f in range(FIN + 2)]


def pistas():
    """Todo el movimiento de la maqueta: {nombre: Canal o lista por pose}."""
    # Los cables: la punta, el eje con que entra y lo que cuelga.
    punta1, eje1, comba1 = Canal(RECOGIDO_1), Canal(SALE_EJE), Canal((0.0,))
    punta1.bote(1, 0.07).lanza(3, 8, EN_SERVIDOR, 0.75)
    eje1.va(3, 8, EJE)
    comba1.gesto(8, 11, (COMBA_1,), 0, 0.35)
    for canal, valor in ((punta1, RECOGIDO_1), (eje1, SALE_EJE), (comba1, (0.0,))):
        canal.pon(35, valor)
    punta1.bote(35, 0.07).lanza(37, 42, EN_TORRE, 0.3)
    eje1.va(37, 42, EJE)
    comba1.gesto(42, 45, (COMBA_T,), 0, 0.6)
    punta2 = Canal(RECOGIDO_2).bote(60, 0.06).lanza(62, 65, EN_SERVIDOR, 0.4)
    comba2 = Canal((0.0,)).gesto(65, 68, (COMBA_2,), 0, 0.6)
    # La técnica: el ratón, la mano derecha, la acreditación que lleva en ella y la cabeza.
    raton, mano = Canal(M0), Canal(suma(M0, ASIDA))
    for canal, mas in ((raton, Z), (mano, ASIDA)):
        canal.gesto(14, 19, suma(M1, mas), 0.25, 0.1).gesto(25, 29, suma(M2, mas), 0.2, 0.1).pon(35, suma(M0, mas))
    mano.pon(35, AL_LADO).gesto(49, 54, EN_ALTO).gesto(62, 66, AL_LADO, 0, 0.06).pon(73, suma(M0, ASIDA))
    mano.gesto(96, 100, ESCUDO, 0.1, 0.1)
    baja, sube = suma(AL_LADO, (0.02, -0.06, -0.02)), suma(EN_ALTO, (0.03, -0.05, 0.16))
    tarjeta = Canal(baja).gesto(49, 54, sube).gesto(62, 66, baja, 0, 0.06)
    for a, b in ((49, 54), (62, 66)):  # al subir y al bajar, la mano rodea el hombro por delante
        for f in range(a + 1, b):
            for canal in (mano, tarjeta):
                canal.v[f] = suma(canal.v[f], (0.12 * sin(pi * (f - a) / (b - a)), 0, 0))
    cabeza = Canal((0.0, 0.0, 25.0)).gesto(3, 8, (-8.0, 0, -5.0)).gesto(14, 18, (2.0, 0, 25.0))
    cabeza.gesto(25, 29, (-10.0, 0, -8.0)).pon(35, (0.0, 0.0, 25.0)).gesto(37, 41, (-6.0, 0, -2.0))
    cabeza.gesto(49, 53, (-24.0, 0, -2.0)).gesto(62, 66, (-10.0, 0, -6.0)).pon(73, (-6.0, 0.0, -2.0))
    cabeza.gesto(74, 78, (-8.0, 0, -10.0)).gesto(86, 90, (-30.0, 0, 70.0)).gesto(96, 99, (18.0, 0, 40.0), 0, 0.1)
    # Las pantallas: la misma ventana en las dos, y las dos cabecean a la vez.
    ventana = Canal(W0).gesto(15, 21, W1, 0.1, 0.08).gesto(25, 30, W2).pon(35, W0)
    tapa = Canal((-12.0, 0.0, 0.0)).sacude(18, 22, (5.0, 0, 0)).sacude(27, 31, (5.0, 0, 0))
    monitor = Canal((-3.0, 0.0, 0.0)).sacude(8, 12, (4.0, 0, 0)).sacude(18, 22, (5.0, 0, 0)).sacude(27, 31, (5.0, 0, 0))
    monitor.sacude(65, 69, (5.0, 0, 0))
    brota = lambda f: [(f, (0.4,) * 3), (f + 1, (1.15,) * 3), (f + 2, UNO)]
    en_monitor = Canal(OCULTO).serie(brota(9)).pon(35, OCULTO).serie(brota(66))
    servidor = Canal((0.0, 0.0, 0.0)).sacude(8, 12, (0, 2.5, 0)).sacude(65, 69, (0, 2.5, 0))
    # La linterna de la torre: (cabeceo, 0, giro); su ojo mira a la cámara con el giro a cero.
    ojo = Canal((0.0, 0.0, 0.0)).gesto(42, 46, (0.0, 0, -30.0), 0, 0.25).gesto(48, 53, (14.0, 0, -86.0))
    ojo.sacude(55, 59, (6.0, 0, 0)).gesto(61, 65, (0.0, 0, 70.0)).pon(73, (0.0, 0.0, 0.0)).gesto(73, 77, (0.0, 0, 62.0))
    ojo.gesto(87, 92, (-12.0, 0, -118.0)).sacude(98, 103, (0, 0, 12.0))
    # El muro crece desde el suelo y el dintel cae en su hueco.
    muro = Canal(OCULTO).serie(valores_gesto(74, 79, (1.0, 1.0, 0.02), UNO, 0, 0.08))
    sitios, formas = valores_cae(77, 82, (PASO[0], 0.0, 1.95), (PASO[0], 0.0, DINTEL))
    dintel, dintel_e = Canal(sitios[0][1]).serie(sitios), Canal(OCULTO).serie(formas)
    # El globo y sus dos llaves.
    arriba = (*GLOBO, ASOMA)
    atras = suma(arriba, (-0.03, 0.06, -0.03))
    globo = Canal((*GLOBO, BAJO)).gesto(85, 90, arriba, 0, 0.08)
    globo.serie([(95, atras), (96, arriba), (97, atras), (98, arriba)])  # retrocede al soltar cada llave
    globo_g = Canal((0.0, 0.0, 0.0)).va(85, 92, (0, 0, 140.0))
    llave1 = Canal(BOCA).lanza(95, 98, TOCA_1, 0.25).lanza(98, 102, SUELO_1, 0.8)
    llave1_g = Canal((0.0, -150.0, 0.0)).va(95, 98, (0.0, 0, 0)).va(98, 102, (90.0, 180.0, 25.0))
    llave2 = Canal(BOCA).lanza(96, 100, TOCA_2, 0.3).lanza(100, 103, SUELO_2, 1.3)
    llave2_g = Canal((0.0, -200.0, 0.0)).va(96, 100, (0.0, 0, 0)).va(100, 103, (90.0, 180.0, -35.0))
    # Reacciones: la planta se mece y la caja de herramientas salta con el dintel.
    mata = Canal((0.0, 0.0, 0.0))
    for tramo in ((8, 12), (26, 30), (42, 46), (65, 69), (79, 83), (98, 103)):
        mata.sacude(*tramo, (3.0, 5.0, 0))
    caja = Canal(CAJA).bote(80, 0.1)
    return dict(
        cable1=cable(SALE_1, SALE_EJE, punta1, eje1, comba1), cable2=cable(SALE_2, EJE, punta2, Canal(EJE), comba2),
        punta1=punta1, punta2=punta2, raton=raton, mano=mano, brazo=brazo(mano), tarjeta=tarjeta, cabeza=cabeza,
        ventana=ventana, tapa=tapa, monitor=monitor, en_monitor=en_monitor, servidor=servidor, ojo=ojo, muro=muro,
        dintel=dintel, dintel_e=dintel_e, globo=globo, globo_g=globo_g, llave1=llave1, llave1_g=llave1_g,
        llave2=llave2, llave2_g=llave2_g, mata=mata, caja=caja,
    )


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    salida = dict(
        portatil1=en_tapa((0, -0.01, 0.4)),  # el centro de la pantalla
        servidor=suma(SERVIDOR, (0, -0.29, 1.1)),
        monitor=suma(CONSOLA, (0, -0.04, 1.73)),
        torre=suma(TORRE, (0, -0.6, 2.0)),
        muro=coloca((0.2, -GRUESO / 2, ALTO - 0.3), MURO, MURO_G),
        globo=(*GLOBO, ASOMA),
        maneja=curva(SALE_1, EN_SERVIDOR, SALE_EJE, EJE, COMBA_1)(0.5),
        puente=suma(TORRE, (0, 0, 2.66)),
        pasarela=coloca((PASO[0], -GRUESO / 2, PASO[1]), MURO, MURO_G),
        foco=(0.0, 0.0, 1.5),
    )
    return {k: tuple(round(v, 4) for v in p) for k, p in salida.items()}


def anclas(cfg):
    """Las anclas a la escala de la maqueta."""
    s = cfg.get("scale", 1)
    return {k: tuple(round(c * s, 4) for c in p) for k, p in ANCHORS.items()}


# Claves ----------------------------------------------------------------------------------------------


def graba(ob, campo, v):
    """Clave en las poses que cambian y siempre en la primera y la última de cada acción. Los giros, en grados."""
    v = getattr(v, "v", v)
    for f in range(1, FIN + 1):
        if f in BORDES or v[f] != v[f - 1] or v[f] != v[f + 1]:
            key(ob, f, campo, tuple(deg(g) for g in v[f]) if campo == GIRO else v[f])
    return ob


# Piezas ----------------------------------------------------------------------------------------------


def hacer_sala(escena):
    """El suelo y las dos paredes: oficina mostaza a la izquierda y sala azul tinta, más alta, a la derecha."""
    cyl(escena, (0, 0, S - 0.008), 2.92, 0.016, SUELO, 0.005, n=112)
    box(escena, (-1.85, 0, S + 0.006), (1.8, 1.7, 0.012), ALFOMBRA, 0.005)
    box(escena, (1.85, 0, S + 0.006), (1.5, 1.7, 0.012), LOSA, 0.005)
    for y in (-0.28, 0.28):
        box(escena, (1.85, y, S + 0.012), (1.5, 0.014, 0.008), AZUL_GRIS, 0.002)
    for x0, x1, alto, color, zocalo in ((-2.4, -0.35, 2.38, PARED, MARFIL), (-0.35, 2.4, 2.98, TINTA, NIEBLA)):
        x, ancho = (x0 + x1) / 2, x1 - x0
        box(escena, (x, FONDO, S + alto / 2), (ancho, 0.14, alto), color, 0.02)
        box(escena, (x, FONDO - 0.075, S + 0.52), (ancho - 0.02, 0.03, 1.04), zocalo, 0.01)
        box(escena, (x, FONDO - 0.085, S + 1.06), (ancho - 0.02, 0.06, 0.05), PORCELANA, 0.015)
    box(escena, (-0.35, FONDO - 0.03, S + 1.51), (0.2, 0.22, 3.02), PORCELANA, 0.03)  # pilastra entre las dos
    # En la oficina, una balda con libros y un cuadro de renglones.
    box(escena, (-1.0, FONDO - 0.16, 2.0), (0.8, 0.18, 0.04), MADERA, 0.012)
    for x, ancho, alto, color in LIBROS:
        box(escena, (x, FONDO - 0.16, 2.02 + alto / 2), (ancho, 0.14, alto), color, 0.012)
    box(escena, (-0.78, FONDO - 0.16, 2.06), (0.2, 0.13, 0.08), LILA, 0.012, (0, 0, 0.2))
    box(escena, (-1.95, FONDO - 0.085, 2.1), (0.5, 0.03, 0.42), PORCELANA, 0.012)
    box(escena, (-1.95, FONDO - 0.088, 2.1), (0.4, 0.036, 0.32), NIEBLA, 0.006)
    for i in range(3):
        box(escena, (-1.99 + 0.03 * (i % 2), FONDO - 0.106, 2.19 - 0.09 * i), (0.24, 0.006, 0.03), AZUL_GRIS, 0.002)
    # En la sala, una bandeja de cables con sus escuadras y una rejilla redonda.
    box(escena, (1.2, FONDO - 0.13, 3.02), (2.1, 0.1, 0.06), CELESTE, 0.015)
    for x in (0.35, 1.2, 2.05):
        box(escena, (x, FONDO - 0.1, 2.96), (0.05, 0.06, 0.1), PORCELANA, 0.012)
    cyl(escena, (0.98, FONDO - 0.08, 2.5), 0.2, 0.03, PORCELANA, 0.008, FRONT)
    cyl(escena, (0.98, FONDO - 0.084, 2.5), 0.15, 0.03, CARA, 0.006, FRONT)
    for z in (-0.06, 0.0, 0.06):
        box(escena, (0.98, FONDO - 0.102, 2.5 + z), (0.24, 0.008, 0.022), PORCELANA, 0.003)


def hacer_mesa(escena, p):
    """La mesa de la oficina con su taza y el ratón, que sigue a la mano."""
    x, y = MESA
    box(escena, (x, y, T - 0.025), (1.3, 1.05, 0.05), MADERA, 0.02)
    box(escena, (x, y, T - 0.09), (1.2, 0.95, 0.08), MADERA_2, 0.015)
    for sx, sy in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        cyl(escena, (x + sx * 0.57, y + sy * 0.44, (S + T - 0.05) / 2), 0.035, T - 0.05 - S, MADERA_2, 0.01, n=20)
    cyl(escena, (-2.22, 0.45, T + 0.065), 0.065, 0.13, PORCELANA, 0.015, n=32)
    cyl(escena, (-2.22, 0.45, T + 0.126), 0.05, 0.012, MADERA_2, 0.003, n=24)
    ring(escena, (-2.14, 0.45, T + 0.07), 0.04, 0.012, PORCELANA, rot=FRONT)
    raton = group("Ratón", escena)
    ball(raton, Z, (0.1, 0.07, 0.04), PORCELANA)
    box(raton, (0.045, 0, 0.034), (0.05, 0.02, 0.016), CELESTE, 0.006)
    graba(raton, "location", p["raton"])


def hacer_ventana(par, sitio, p):
    """La ventana que se maneja: pieza celeste con barra de latón y dos renglones. Devuelve su grupo."""
    v = group("Ventana", par)
    box(v, (0, 0, -0.03), (0.44, 0.014, 0.28), CELESTE, 0.006)
    box(v, (0, -0.002, 0.14), (0.44, 0.02, 0.06), brass(), 0.006)
    for i in range(2):
        box(v, (-0.05, -0.008, -0.01 - 0.1 * i), (0.26, 0.006, 0.035), PORCELANA, 0.002)
    return graba(v, "location", [suma(sitio, w) for w in p["ventana"].v])


def hacer_portatil(escena, p):
    """El portátil gris grafito de la empresa, con pantalla celeste clara y la toma del cable en la bisagra."""
    g = group("Portátil", escena, PORTATIL, (0, 0, deg(VUELTO)))
    box(g, (0, 0, 0.03), (1.04, 0.6, 0.06), GRAFITO, 0.02)
    box(g, (0, 0.05, 0.064), (0.9, 0.3, 0.012), GRAFITO_2, 0.004)
    box(g, (0, -0.19, 0.064), (0.28, 0.13, 0.012), AZUL_GRIS, 0.004)
    cyl(g, (0, 0.3, 0.075), 0.035, 0.96, GRAFITO_2, 0.01, LADO, n=20)
    cyl(g, (0.525, 0.3, 0.075), 0.05, 0.03, brass(), 0.006, LADO, n=24)
    tapa = group("Portátil · tapa", g, (0, 0.3, 0.075))
    box(tapa, (0, 0.02, 0.4), (1.04, 0.04, 0.74), GRAFITO, 0.02)
    box(tapa, (0, -0.004, 0.4), (0.94, 0.012, 0.64), lit(NIEBLA, 0.25), 0.004)
    hacer_ventana(tapa, (0, -0.016, 0.4), p)
    graba(tapa, GIRO, p["tapa"])


def hacer_tecnica(escena, p, cara):
    """La técnica de la empresa (1,07 de alto), de perfil ante la mesa, y la acreditación que enseña en `puente`."""
    c = group("Técnica", escena, TECNICA, (0, 0, deg(RUMBO)), K)
    for s in (-1, 1):
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), CARA, 0.035)
        cyl(c, (s * 0.1, 0, 0.27), 0.085, 0.46, GRAFITO_2, 0.04, top=0.095)
        b = group("Brazo", c, (s * HOMBRO[0], 0, HOMBRO[2]), (deg(-8), 0, 0))
        ball(b, Z, 0.078, MOSTAZA)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, MOSTAZA, 0.02, top=0.072)
        cyl(b, (0, 0, -0.35), 0.066, 0.035, PORCELANA, 0.008)
        ball(b, (0, 0, -BRAZO), 0.07, PIEL)
        if s < 0:  # el derecho, del lado de la cámara
            graba(b, GIRO, [g for g, _ in p["brazo"]])
            graba(b, "scale", [e for _, e in p["brazo"]])
    cyl(c, (0, 0, 0.68), 0.22, 0.46, MOSTAZA, 0.08, top=0.18)
    cyl(c, (0, 0, 0.915), 0.125, 0.03, PORCELANA, 0.01)
    cyl(c, (0, 0, 0.95), 0.08, 0.1, PIEL)
    for z, y in ((0.6, -0.207), (0.74, -0.195)):
        ball(c, (0, y, z), 0.022, brass())
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.055, 0.2), (0.212, 0.175, 0.2), PELO)
    ball(n, (0, 0.27, 0.1), (0.065, 0.08, 0.16), PELO)  # la coleta y su goma
    ball(n, (0, 0.22, 0.25), 0.04, brass())
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.15), (0.021, 0.013, 0.029), ink)
    graba(n, GIRO, p["cabeza"])
    t = group("Acreditación", escena, Z, (0, 0, deg(cara)))
    box(t, Z, (0.26, 0.02, 0.34), MARFIL, 0.01)
    box(t, (0, 0, 0.12), (0.27, 0.03, 0.08), MOSTAZA, 0.008)
    ball(t, (-0.05, -0.012, 0.0), (0.045, 0.008, 0.045), CARA)
    ball(t, (-0.05, -0.012, -0.085), (0.07, 0.008, 0.04), CARA)
    for z in (-0.01, -0.07):
        box(t, (0.07, -0.011, z), (0.08, 0.006, 0.022), AZUL_GRIS, 0.002)
    graba(t, "location", p["tarjeta"])
    graba(t, "scale", visto((35, 72)))


def hacer_servidor(escena, p):
    """El servidor que le toca a la empresa: porcelana, frente azul tinta, tres ranuras, piloto y banda menta."""
    g = group("Servidor", escena, SERVIDOR)
    box(g, (0, 0, 0.03), (0.47, 0.42, 0.06), CARA, 0.015)
    box(g, (0, 0, 0.775), (0.55, 0.5, 1.45), PORCELANA, 0.05)
    box(g, (0, -0.253, 0.72), (0.43, 0.03, 1.02), TINTA, 0.012)
    for i in range(3):
        box(g, (0, -0.27, 0.42 + i * 0.2), (0.31, 0.014, 0.07), CARA, 0.005)
    box(g, (0, 0, 1.36), (0.57, 0.52, 0.17), mint, 0.03)
    box(g, (0, 0.02, 1.503), (0.34, 0.28, 0.024), NIEBLA, 0.006)
    cyl(g, (0, -0.272, 1.1), 0.1, 0.03, brass(rims), 0.01, FRONT, n=32)
    ball(g, (0, -0.287, 1.1), (0.075, 0.04, 0.075), lit(co, 1.5))
    cyl(g, (-0.285, 0, 0.7), 0.085, 0.04, brass(), 0.008, LADO, n=32)  # la toma, en el costado
    cyl(g, (-0.287, 0, 0.7), 0.048, 0.046, CARA, 0.006, LADO, n=24)
    graba(g, GIRO, p["servidor"])


def hacer_consola(escena, p, cara):
    """La consola alta de la sala y, encima, el monitor grande: apagado u encendido, con la misma ventana."""
    c = group("Consola", escena, CONSOLA)
    box(c, (0, 0, 0.04), (0.8, 0.46, 0.08), GRAFITO_2, 0.02)
    box(c, (0, 0, 0.59), (0.86, 0.52, 1.02), PORCELANA, 0.04)
    box(c, (0, -0.262, 0.99), (0.78, 0.012, 0.1), CELESTE, 0.004)
    for i in range(2):
        box(c, (0.15, -0.262, 0.42 + 0.3 * i), (0.46, 0.012, 0.22), NIEBLA, 0.004)
        cyl(c, (0.15, -0.275, 0.42 + 0.3 * i), 0.03, 0.02, brass(), 0.005, FRONT, n=20)
    m = group("Monitor", c, (0, 0, 1.1), (0, 0, deg(cara)))
    cyl(m, (0, 0, 0.015), 0.2, 0.03, GRAFITO_2, 0.008)
    cyl(m, (0, 0, 0.14), 0.045, 0.24, GRAFITO_2, 0.01, n=20)
    cabeza = group("Monitor · pantalla", m, (0, 0, 0.26))
    box(cabeza, (0, 0, 0.37), (1.04, 0.06, 0.74), PORCELANA, 0.025)
    apagada = box(cabeza, (0, -0.034, 0.37), (0.94, 0.012, 0.64), CARA, 0.004)
    encendida = box(cabeza, (0, -0.034, 0.37), (0.94, 0.012, 0.64), lit(NIEBLA, 0.25), 0.004)
    graba(apagada, "scale", visto((1, 8), (35, 65)))
    graba(encendida, "scale", visto((9, 34), (66, FIN)))
    graba(hacer_ventana(cabeza, (0, -0.046, 0.37), p), "scale", p["en_monitor"])
    graba(cabeza, GIRO, p["monitor"])


def hacer_cable(par, nombre, color, poses):
    """Un cable de tramos rectos que siguen su curva pose a pose, con la clavija en la punta."""
    for i in range(TRAMOS + 1):
        if i < TRAMOS:
            ob = cyl(par, Z, 0.032, 1.0, color, 0.008, name=nombre, n=12)
        else:
            ob = group(nombre + " · clavija", par)
            cyl(ob, (0, 0, -0.1), 0.05, 0.1, color, 0.015, n=20)
            cyl(ob, (0, 0, -0.025), 0.024, 0.05, brass(), 0.006, n=16)
        for j, campo in enumerate(("location", GIRO, "scale")):
            graba(ob, campo, [pose[i][j] for pose in poses])


def hacer_torre(par, p, cara):
    """La torre-garita del vocabulario común: cuerpo turquesa de 1.2 × 1.2 × 2.2 con zócalo, cuatro almenas claras
    por lado, puerta de arco delante y linterna de latón con cristal ámbar (o menta). Aquí, una toma por costado."""
    g = group("Torre", par, TORRE)
    box(g, (0, 0, 0.07), (1.32, 1.32, 0.14), TURQUESA_2, 0.03)
    box(g, (0, 0, 1.1), (1.2, 1.2, 2.2), TURQUESA, 0.05)
    box(g, (0, 0, 1.95), (1.226, 1.226, 0.07), brass(), 0.02)
    box(g, (0, 0, 2.23), (1.3, 1.3, 0.12), PORCELANA, 0.03)
    borde = (-0.55, -0.183, 0.183, 0.55)
    for x, y in sorted((a, b) for a in borde for b in borde if 0.55 in (abs(a), abs(b))):
        box(g, (x, y, 2.4), (0.2, 0.2, 0.26), PORCELANA, 0.03)
    # La puerta: hoja oscura con su medio punto, jambas y arco claros, pomo y escalón.
    box(g, (0, -0.598, 0.36), (0.44, 0.03, 0.72), CARA, 0.008)
    cyl(g, (0, -0.594, 0.72), 0.22, 0.03, CARA, 0.006, FRONT, n=40)
    for s in (-1, 1):
        box(g, (s * 0.265, -0.62, 0.36), (0.09, 0.07, 0.72), PORCELANA, 0.02)
        box(g, (s * 0.3, -0.598, 1.48), (0.07, 0.03, 0.3), CARA, 0.01)
        cyl(g, (s * 0.61, 0, 0.62), 0.09, 0.04, brass(), 0.008, LADO, n=32)  # las tomas de los cables
        cyl(g, (s * 0.612, 0, 0.62), 0.05, 0.046, CARA, 0.006, LADO, n=24)
    ring(g, (0, -0.62, 0.72), 0.265, 0.045, PORCELANA, a0=0, a1=pi, rot=FRONT)
    ball(g, (0.12, -0.625, 0.38), 0.035, brass(), n=16)
    box(g, (0, -0.73, 0.03), (0.7, 0.2, 0.06), PIEDRA, 0.02)
    cyl(g, (0, 0, 2.35), 0.24, 0.14, brass(), 0.03, n=32)
    ojo = group("Linterna", group("Linterna · frente", g, (0, 0, 2.42), (0, 0, deg(cara - CAMERA[2]))))
    cyl(ojo, (0, 0, 0.03), 0.19, 0.06, brass(), 0.015, n=32)
    for color, tramos in ((amber, ((1, 54), (73, FIN))), (mint, ((55, 72),))):  # dos cristales que se alternan
        graba(cyl(ojo, (0, 0, 0.24), 0.16, 0.37, lit(color, 1.3), 0.02, n=32), "scale", visto(*tramos))
    for x, y in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        cyl(ojo, (x * 0.115, y * 0.115, 0.24), 0.018, 0.37, brass(), 0.005, n=10)
    cyl(ojo, (0, 0, 0.52), 0.25, 0.2, brass(), 0.02, n=32, top=0.05)
    ball(ojo, (0, 0, 0.66), 0.05, brass(), n=16)
    cyl(ojo, (0, -0.2, 0.24), 0.12, 0.14, brass(), 0.02, FRONT, n=28)
    ball(ojo, (0, -0.268, 0.24), (0.09, 0.025, 0.09), lit(PORCELANA, 0.9), n=20)
    ball(ojo, (0, -0.29, 0.24), (0.045, 0.014, 0.045), ink, n=16)
    graba(ojo, GIRO, p["ojo"])


def hacer_muro(escena, p):
    """El muro de ladrillo teja: dos machones que crecen con el umbral y el dintel que cae en el hueco del cable."""
    m = group("Muro", escena, MURO, (0, 0, deg(MURO_G)))
    crece = group("Muro · machones", m)
    hiladas = [0.1 + 0.2 * i for i in range(9)]
    for a, b in ((-LARGO / 2, PASO[0] - 0.13), (PASO[0] + 0.13, LARGO / 2)):
        x, largo = (a + b) / 2, b - a
        box(crece, (x, 0, ALTO / 2), (largo - 0.012, GRUESO - 0.012, ALTO), MORTERO, 0.004)
        box(crece, (x, 0, ALTO + 0.03), (largo, GRUESO + 0.05, 0.06), PIEDRA, 0.015)
        for i, z in enumerate(hiladas):
            box(crece, (x, 0, z), (largo, GRUESO, 0.17), (TEJA, TEJA_2)[i % 2], 0.012)
            llaga = a + (0.44, 0.22)[i % 2]  # una llaga por hilada, al tresbolillo
            if llaga < b - 0.08:
                box(crece, (llaga, 0, z), (0.022, GRUESO + 0.008, 0.17), MORTERO, 0.003)
    box(crece, (PASO[0], 0, UMBRAL / 2), (0.25, GRUESO + 0.02, UMBRAL), PIEDRA, 0.02)
    graba(crece, "scale", p["muro"])
    d = group("Muro · dintel", m)
    filas = [z - DINTEL for z in hiladas if z - 0.1 - DINTEL > 0.08]
    piedra, alto = filas[0] - 0.1, ALTO - DINTEL
    box(d, (0, 0, piedra / 2), (0.25, GRUESO + 0.02, piedra), PIEDRA, 0.02)
    box(d, (0, 0, (piedra + alto) / 2), (0.238, GRUESO - 0.012, alto - piedra), MORTERO, 0.004)
    for i, z in enumerate(filas):
        box(d, (0, 0, z), (0.25, GRUESO, 0.17), (TEJA_2, TEJA)[i % 2], 0.012)
    box(d, (0, 0, alto + 0.03), (0.25, GRUESO + 0.05, 0.06), PIEDRA, 0.015)
    graba(d, "location", p["dintel"])
    graba(d, "scale", p["dintel_e"])


def hacer_globo(escena, p):
    """Internet: el globo pizarra con dos meridianos de latón, en un pie telescópico detrás de la pared mostaza, y
    las dos llaves coral que lanza."""
    cyl(escena, (*GLOBO, S + 0.03), 0.2, 0.06, GRAFITO_2, 0.015)
    cyl(escena, (*GLOBO, S + 0.78), 0.06, 1.5, GRAFITO_2, 0.01, n=20)
    g = group("Globo", escena)
    ball(g, Z, 0.44, PIZARRA, n=32)
    for giro in (0, pi / 2):
        ring(g, Z, 0.447, 0.014, brass(), rot=(pi / 2, 0, giro))
    cyl(g, (0, 0, -0.5), 0.075, 0.14, brass(), 0.01, n=24)
    cyl(g, (0, 0, -1.05), 0.04, 1.0, brass(rims), 0.008, n=16)
    for campo, pista in (("location", p["globo"]), (GIRO, p["globo_g"]), ("scale", visto((73, FIN)))):
        graba(g, campo, pista)
    rojo = lit(coral, 0.35)
    for n, sale in (("1", 95), ("2", 96)):  # paletón hacia +x; de canto a la cámara hasta que cae y queda tumbada
        k = group("Llave coral " + n, escena)
        ring(k, (-0.2, 0, 0), 0.1, 0.03, rojo, rot=FRONT)
        cyl(k, (0.1, 0, 0), 0.03, 0.36, rojo, 0.008, LADO, n=16)
        for x, alto in ((0.16, 0.1), (0.24, 0.08)):
            box(k, (x, 0, -alto / 2 - 0.01), (0.05, 0.04, alto), rojo, 0.008)
        for campo, pista in (("location", p["llave" + n]), (GIRO, p[f"llave{n}_g"]), ("scale", visto((sale, FIN)))):
            graba(k, campo, pista)


def hacer_contexto(escena, p):
    """Una planta que se mece y una caja de herramientas que salta."""
    m = group("Planta", escena, PLANTA)
    cyl(m, (0, 0, 0.13), 0.15, 0.26, PORCELANA, 0.02, top=0.19)
    cyl(m, (0, 0, 0.2), 0.192, 0.035, CELESTE, 0.008)
    cyl(m, (0, 0, 0.252), 0.165, 0.02, GRAFITO_2, 0.004)
    mata = group("Planta · mata", m, (0, 0, 0.26))
    for i in range(5):
        a = deg(72 * i + 20)
        ball(mata, (0.09 * cos(a), 0.09 * sin(a), 0.17 + 0.03 * (i % 2)), (0.065, 0.065, 0.17), (HOJA_1, HOJA_2)[i % 2])
    ball(mata, (0, 0, 0.27), (0.07, 0.07, 0.23), HOJA_2)
    graba(mata, GIRO, p["mata"])
    c = group("Caja de herramientas", escena)
    box(c, (0, 0, 0.09), (0.5, 0.24, 0.18), AZUL, 0.02)
    box(c, (0, 0, 0.2), (0.52, 0.26, 0.05), GRAFITO_2, 0.015)
    box(c, (0, -0.132, 0.16), (0.07, 0.012, 0.06), brass(), 0.004)
    ring(c, (0, 0, 0.222), 0.09, 0.014, brass(), a0=0, a1=pi, rot=FRONT)
    graba(c, "location", p["caja"])


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent)
    cara = cfg.get("angle", CAMERA[2])
    p = pistas()
    hacer_sala(escena)
    hacer_mesa(escena, p)
    hacer_portatil(escena, p)
    hacer_tecnica(escena, p, cara)
    hacer_servidor(escena, p)
    hacer_consola(escena, p, cara)
    hacer_cable(escena, "Cable claro", CLARO, p["cable1"])
    tarde = group("Desde el puente", escena)  # la torre y su cable azul no existen en `maneja`
    graba(tarde, "scale", visto((35, FIN)))
    hacer_torre(tarde, p, cara)
    hacer_cable(tarde, "Cable azul", AZUL, p["cable2"])
    hacer_muro(escena, p)
    hacer_globo(escena, p)
    hacer_contexto(escena, p)
    return dict(ACCIONES)
