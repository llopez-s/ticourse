"""La hora corregida: antes de buscar en el historial, los dos relojes tienen que decir lo mismo.

Un reloj de pared enorme, de esfera marfil sin números y caja granate, va cuarenta minutos adelantado. Delante, el
tiempo es una vía de latón: la barra cian es el equipo A, la lila es el equipo B, y un marcador ámbar señala la hora del
apunte. Un reloj de sobremesa menta tiene la hora buena. Un técnico lo sigue desde la izquierda. No hay cifras.

- `corrige`: el marcador cae sobre la barra lila; las agujas retroceden cuarenta minutos y él vuelve atrás
  con ellas hasta la barra cian, que se levanta y se enciende.
- `iguala`: un engranaje sale de la caja y une los dos relojes; el grande retrocede hasta marcar lo mismo que el de
  sobremesa, se encienden dos pilotos y el marcador pasa a la cian.
- `hoy`: llega rodando un tercer portátil con la etiqueta ámbar; el marcador se inclina hacia él, pero no se mueve de su
  sitio, y un tope de latón aparta el portátil.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  corrige  1 quieto en las 16:10, sin marcador; de la 4 a la 10 el marcador cae sobre la lila     reposo 10-11
          11 las agujas y el marcador retroceden a la vez; el reloj bueno se vuelve de cara       reposo 23-24
          24 la barra cian se levanta y se enciende                                               reposo 28-32
  iguala  33 el engranaje sale de la caja y llega al reloj de sobremesa                           reposo 42-44
          44 gira y lleva las agujas a las 15:30                                                  reposo 54-55
          55 pilotos menta; el marcador pasa a la cian, que se levanta                            reposo 60-64
  hoy     65 el portátil gris rueda desde el borde y frena junto a la lila                        reposo 74-76
          76 el marcador se inclina hacia él sin moverse de su sitio                              reposo 83-86
          86 el tope sale y aparta el portátil; el marcador se endereza                           reposo 93-96

Geometría de las agujas. La cámara mira hacia +y y la derecha de la pantalla es +x: un giro positivo en Y lleva la aguja
de las doce hacia las tres, o sea, en el sentido del reloj. Las dos salen del mismo número, los minutos desde las doce:
seis grados por minuto la minutera y medio grado la horaria. De 250 a 210, la minutera gira -240 y la horaria -20.
La vía usa la misma escala: cuarenta minutos son `RECORRIDO`, la barra A acaba a las 15:40 y la B empieza a las 15:52.
"""

from math import cos, pi, radians as deg, sin, tau

from maquetas.gestos import golpe, suave, valores_cae, valores_gesto, valores_sacude
from maquetas.piezas import CARA, CELESTE, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, amber, ball, base, box, brass, co, coral, cyl, gold, group, ink, key, line, lit, mint, rims, ring

CAMERA = (7.4, 1.25, 8, 14)
ACCIONES = dict(corrige=[1, 32], iguala=[33, 64], hoy=[65, 96])
# El marcador en lo alto y con las agujas pasadas; el engranaje; la barra en alto; el marcador inclinado; el tope.
EXTREMOS = [4, 14, 20, 27, 40, 59, 81, 90]
# El reloj bueno, ya de cara; el marcador, en la cian; el engranaje, encajado; el portátil, parado y después apartado.
LATE_ANCHORS = {"bueno": 23, "marcador": 28, "corrige": 28, "iguala": 42, "tercero": 74, "hoy": 93}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "reloj": (-0.65, 0.55, 2.62),  # parte alta de la esfera (siempre)
    "bueno": (1.98, 0.32, 1.64),  # su esfera, ya de cara (23-96)
    "barra1": (-1.95, -1.49, 0.78),  # frente de la barra cian, en su mitad izquierda (siempre)
    "barra2": (0.2, -1.49, 0.78),  # frente de la barra lila (siempre)
    "marcador": (-1.035, -1.74, 1.67),  # punta del marcador en la cian (23-32 y 60-82)
    "tercero": (1.65, -1.3, 0.8),  # el portátil gris, parado junto a la lila (74-87)
    "corrige": (-1.035, -1.49, 1.0),  # la barra cian en alto, tras el marcador (28-32)
    "iguala": (1.0, 0.88, 1.95),  # cubo del engranaje, encajado (42-96)
    "hoy": (2.2988, -1.3, 0.8),  # el portátil gris, apartado (93-96)
    "foco": (-0.65, 0.55, 2.12),  # eje de las agujas (siempre)
}

S = 0.35  # suelo: la tapa de la peana
FIN = ACCIONES["hoy"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)

GRANATE, GRANATE_2, GRANATE_3 = "#8a2439", "#a93a50", "#5a1525"
MARFIL, CREMA = "#f8efd8", "#e6d9b8"
TINTA = "#2b1620"
CIAN, LILA, LILA_LUZ = "#3f9fae", "#7f69b8", "#b79cff"
MENTA, MENTA_2 = "#8fdcc6", "#5dbba2"
NOGAL = "#6e4430"
GRIS, GRIS_2, APAGADO = "#8b949c", "#5f6971", "#56616b"
HOJA, HOJA_2 = "#3f8f78", "#57ab8b"
PIEL, PELO, CAMISA, CHALECO = "#be7556", "#332435", "#eef3f2", "#2fb7c4"

# El reloj grande y el de sobremesa.
CAJA = (-0.65, 0.95)
ESFERA_Z, RADIO = 2.12, 0.95
BUENO = (1.98, 0.5)
MESA_Z, BUENO_Z = 1.05, 1.64
ENGRANE = (0.95, 1.95)  # (y, z)
ENGRANE_DENTRO, ENGRANE_FUERA = -0.2, 1.0
# La vía del tiempo.
ADELANTADO, BUENA = 250, 210  # minutos desde las doce: 16:10 y 15:30
RECORRIDO, X_BUENA = 1.7, -1.035
VIA_Y, BARRA_Y, BARRA_Z = -1.74, -1.32, 0.78
BARRA_A, BARRA_B = (-2.4, -0.61), (-0.1, 1.1)
SUBE = 0.22
# El tercer portátil (medio ancho) y la cara del tope.
MEDIO = 0.35
LLEGA_DE, PARA_EN = (2.5, -0.35), (1.65, -1.3)
TOPE = (1.2, 1.92)


# Movimiento, sin Blender -----------------------------------------------------------------------------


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


def curva(inicio, fin, desde, hasta, **fases):
    """Los valores de un `gesto` como función de la pose."""
    valores = dict(valores_gesto(inicio, fin, desde, hasta, **fases))
    return lambda f: desde if f < inicio else hasta if f > fin else valores[f]


def caida(inicio, fin, desde, hasta):
    """(altura, forma) de un `cae` como funciones de la pose."""
    sitios, formas = (dict(v) for v in valores_cae(inicio, fin, desde, hasta))
    return (lambda f: desde if f < inicio else sitios.get(f, hasta)), (lambda f: formas.get(f, (1, 1, 1)))


def tiembla(*tramos):
    """Suma de sacudidas [(inicio, fin, grados)], en grados."""
    valores = {}
    for a, b, g in tramos:
        valores.update(valores_sacude(a, b, g))
    return lambda f: valores.get(f, 0)


def segun(corrige, iguala, hoy):
    """Una función (o un valor fijo) por acción: cada una arranca de su propia situación."""
    partes = ((ACCIONES["corrige"][1], corrige), (ACCIONES["iguala"][1], iguala), (FIN, hoy))

    def valor(f):
        parte = next(p for fin, p in partes if f <= fin)
        return parte(f) if callable(parte) else parte
    return valor


# Las agujas y el marcador comparten escala. En `corrige` van a la vez; en `iguala`, primero el reloj.
FASES = dict(previo=0.04, pasa=0.03)
atrasa = curva(11, 23, ADELANTADO, BUENA, **FASES)
minutos = segun(atrasa, curva(44, 54, ADELANTADO, BUENA, **FASES), BUENA)
apunte = segun(atrasa, curva(55, 60, ADELANTADO, BUENA, **FASES), BUENA)
sube = segun(curva(24, 28, 0.0, SUBE, previo=0.12, pasa=0.2), curva(56, 60, 0.0, SUBE, previo=0.12, pasa=0.2), SUBE)
engrana = segun(ENGRANE_DENTRO, curva(34, 42, ENGRANE_DENTRO, ENGRANE_FUERA, previo=0.05, pasa=0.05), ENGRANE_FUERA)
tope = segun(TOPE[0], TOPE[0], curva(86, 92, *TOPE, previo=0.05, pasa=0.04))
TOCA = golpe(4, 10)


def horaria(f):
    return minutos(f) * 0.5


def minutera(f):
    """Grados desde las doce, sin las cuatro vueltas completas: 60 a las 16:10 y -180 a las 15:30."""
    return (minutos(f) - 240) * 6


def x_marcador(f):
    return X_BUENA + (apunte(f) - BUENA) / (ADELANTADO - BUENA) * RECORRIDO


def x_portatil(f):
    """Rueda hasta parar; luego, el tope lo empuja y se queda donde lo dejó."""
    empuje = max(tope(g) + MEDIO for g in range(86, max(86, f) + 1))
    return max(rueda(f)[0], empuje) if f >= 86 else rueda(f)[0]


rueda = pista((66, LLEGA_DE), (72, (PARA_EN[0] - 0.05, PARA_EN[1])), (74, PARA_EN))


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    frente = CAJA[1] - 0.4
    sitios = dict(
        reloj=(CAJA[0], frente, ESFERA_Z + 0.5),
        bueno=(BUENO[0], BUENO[1] - 0.18, BUENO_Z),
        barra1=(-1.95, BARRA_Y - 0.17, BARRA_Z),
        barra2=(0.2, BARRA_Y - 0.17, BARRA_Z),
        marcador=(X_BUENA, VIA_Y, S + 1.32),
        tercero=(PARA_EN[0], PARA_EN[1], S + 0.45),
        corrige=(X_BUENA, BARRA_Y - 0.17, BARRA_Z + SUBE),
        iguala=(ENGRANE_FUERA, ENGRANE[0] - 0.07, ENGRANE[1]),
        hoy=(x_portatil(93), PARA_EN[1], S + 0.45),
        foco=(CAJA[0], frente, ESFERA_Z),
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
    return ob


def visible(ob, cuando):
    """Solo se ve cuando `cuando(f)`. `ob` tiene escala 1 y ninguna otra animación de escala."""
    return graba(ob, "scale", lambda f: (1, 1, 1) if cuando(f) else (HIDE,) * 3)


def en(*tramos):
    return lambda f: any(a <= f <= b for a, b in tramos)


# Relojes ---------------------------------------------------------------------------------------------


def hacer_esfera(par, z, radio, y):
    """Esfera marfil con doce muescas: gruesas en los cuartos y una doble, con rombo de latón, en las doce."""
    e = group("Esfera", par, (0, y, z), Z, radio / RADIO)
    cyl(e, (0, 0.05, 0), RADIO, 0.1, MARFIL, 0.02, FRONT, n=96)
    ring(e, (0, -0.012, 0), 0.62, 0.006, CREMA, rot=FRONT)
    for i in range(12):
        t = i * tau / 12
        ancho, largo = (0.075, 0.17) if i % 3 == 0 else (0.042, 0.11)
        r = 0.87 - largo / 2
        if i:
            box(e, (r * sin(t), -0.01, r * cos(t)), (ancho, 0.024, largo), TINTA, 0.008, (0, t, 0), "Muesca")
        else:
            for s in (-1, 1):
                box(e, (s * 0.055, -0.01, r), (0.055, 0.024, largo), GRANATE, 0.008, name="Muesca de las doce")
            box(e, (0, -0.012, 0.63), (0.075, 0.024, 0.075), brass(), 0.008, (0, pi / 4, 0), "Rombo")
    return e


def hacer_agujas(e, nombres):
    """Las dos agujas apuntan a las doce con giro cero; cuelgan de la esfera, que mira a -y."""
    corta = group(nombres[0], e, (0, -0.045, 0))
    box(corta, (0, 0, 0.18), (0.125, 0.028, 0.56), TINTA, 0.012)
    box(corta, (0, 0, 0.46), (0.15, 0.028, 0.15), TINTA, 0.012, (0, pi / 4, 0))
    larga = group(nombres[1], e, (0, -0.085, 0))
    box(larga, (0, 0, 0.29), (0.08, 0.026, 0.92), TINTA, 0.012)
    box(larga, (0, 0, 0.745), (0.058, 0.026, 0.058), TINTA, 0.008, (0, pi / 4, 0))
    cyl(e, (0, -0.1, 0), 0.085, 0.05, brass(), 0.014, FRONT, n=32)
    ball(e, (0, -0.125, 0), (0.045, 0.02, 0.045), GRANATE_3, n=16)
    return corta, larga


def hacer_piloto(par, pos, r):
    """Piloto apagado y, encima, su gemelo menta con aro. Devuelve el encendido."""
    cyl(par, pos, r * 1.35, 0.05, brass(), 0.012, FRONT, n=28)
    ball(par, (pos[0], pos[1] - 0.03, pos[2]), (r, r * 0.6, r), APAGADO, n=20)
    luz = group("Piloto encendido", par, (pos[0], pos[1] - 0.035, pos[2]))
    ball(luz, Z, (r * 1.15, r * 0.8, r * 1.15), lit(mint, 1.7), n=20)
    ring(luz, Z, r * 1.8, 0.014, lit(mint, 1.2), rot=FRONT)
    return luz


def hacer_reloj(parent, giro):
    """El reloj de pared: caja granate con zócalo, ventana del péndulo, cabeza, cornisa y remate."""
    g = group("Reloj de pared", parent, (*CAJA, 0), (0, 0, deg(giro)))
    box(g, (0, 0, S + 0.1), (2.3, 0.74, 0.2), GRANATE_3, 0.03)
    box(g, (0, 0, S + 0.215), (2.2, 0.68, 0.035), brass(), 0.012)
    box(g, (0, 0.03, 0.86), (1.96, 0.56, 0.62), GRANATE, 0.03)
    box(g, (0, -0.255, 0.84), (1.24, 0.02, 0.44), TINTA, 0.008)
    for x, w in ((-0.65, 0.05), (0.65, 0.05)):
        box(g, (x, -0.265, 0.84), (w, 0.04, 0.5), brass(), 0.012)
    box(g, (0, -0.265, 0.6), (1.35, 0.04, 0.045), brass(), 0.012)
    for x in (-0.84, 0.84):  # plafones del cuerpo
        box(g, (x, -0.26, 0.84), (0.2, 0.03, 0.42), GRANATE_2, 0.012)
    box(g, (0, -0.02, 1.13), (2.24, 0.72, 0.1), GRANATE_3, 0.03)
    # Cabeza: un cuadrado de cantos redondos que abraza la esfera, con rosetas en las esquinas.
    box(g, (0, 0, ESFERA_Z), (2.16, 0.6, 1.98), GRANATE, 0.1)
    box(g, (0, -0.295, ESFERA_Z), (2.0, 0.03, 1.84), GRANATE_2, 0.014)
    for sx in (-1, 1):
        for sz in (-1, 1):
            if (sx, sz) != (1, 1):  # en la de arriba a la derecha va el piloto
                cyl(g, (sx * 0.87, -0.32, ESFERA_Z + sz * 0.79), 0.075, 0.03, brass(), 0.01, FRONT, n=28)
        cyl(g, (sx * 1.1, -0.27, ESFERA_Z), 0.045, 1.84, brass(), 0.012, n=24)
    luz = hacer_piloto(g, (0.87, -0.32, ESFERA_Z + 0.79), 0.075)
    box(g, (0, -0.02, 3.14), (2.36, 0.74, 0.08), GRANATE_3, 0.03)
    box(g, (0, -0.02, 3.195), (2.26, 0.68, 0.035), brass(), 0.012)
    box(g, (0, 0, 3.27), (1.3, 0.4, 0.13), GRANATE, 0.05)
    box(g, (0, 0, 3.36), (0.66, 0.34, 0.09), GRANATE_2, 0.04)
    ball(g, (0, 0, 3.46), 0.075, brass(), n=24)
    for x in (-1.02, 1.02):
        ball(g, (x, 0, 3.27), 0.07, brass(), n=20)
    # Ranura del costado por la que sale el engranaje.
    box(g, (1.082, 0, ENGRANE[1]), (0.02, 0.24, 1.24), TINTA, 0.008)
    # Esfera, bisel y agujas.
    e = hacer_esfera(g, ESFERA_Z, RADIO, -0.37)
    ring(g, (0, -0.35, ESFERA_Z), RADIO + 0.015, 0.055, GRANATE_3, rot=FRONT)
    ring(g, (0, -0.385, ESFERA_Z), RADIO - 0.025, 0.024, brass(), rot=FRONT)
    corta, larga = hacer_agujas(e, ("Aguja horaria", "Aguja minutera"))
    # Péndulo: cuelga por detrás de la esfera y se ve en la ventana.
    p = group("Péndulo", g, (0, -0.29, 1.75))
    box(p, (0, 0, -0.45), (0.035, 0.018, 0.9), brass(), 0.006)
    cyl(p, (0, -0.012, -0.9), 0.14, 0.04, brass(), 0.014, FRONT, n=40)
    cyl(p, (0, -0.036, -0.9), 0.085, 0.014, MARFIL, 0.005, FRONT, n=32)
    return corta, larga, p, luz


def hacer_bueno(parent, giro):
    """Reloj de sobremesa menta en su mesita. Devuelve el que gira sobre sí mismo y su piloto."""
    m = group("Mesita", parent, (*BUENO, 0))
    cyl(m, (0, 0, S + 0.03), 0.32, 0.06, NOGAL, 0.02, n=48)
    cyl(m, (0, 0, (S + MESA_Z) / 2), 0.07, MESA_Z - S, NOGAL, 0.02, n=28, top=0.055)
    ring(m, (0, 0, 0.72), 0.075, 0.018, brass())
    cyl(m, (0, 0, MESA_Z - 0.03), 0.56, 0.06, NOGAL, 0.02, n=64)
    ring(m, (0, 0, MESA_Z - 0.03), 0.56, 0.014, brass())
    fijo = group("Orientación", m, Z, (0, 0, deg(giro)))
    b = group("Reloj de sobremesa", fijo, (0, 0, MESA_Z))
    alto = BUENO_Z - MESA_Z
    for s in (-1, 1):
        cyl(b, (s * 0.27, 0, 0.09), 0.035, 0.2, brass(), 0.01, (0, deg(-24 * s), 0), n=18)
        ball(b, (s * 0.31, 0, 0.04), 0.045, brass(), n=16)
    cyl(b, (0, 0, alto), 0.5, 0.28, MENTA, 0.06, FRONT, n=72)
    ring(b, (0, -0.14, alto), 0.455, 0.03, MENTA_2, rot=FRONT)
    e = hacer_esfera(b, alto, 0.44, -0.15)
    corta, larga = hacer_agujas(e, ("Horaria del bueno", "Minutera del bueno"))
    corta.rotation_euler = (0, deg(BUENA * 0.5), 0)
    larga.rotation_euler = (0, deg((BUENA - 240) * 6), 0)
    # Por detrás: tapa de latón, llave de cuerda y tres tornillos.
    cyl(b, (0, 0.15, alto), 0.34, 0.03, brass(), 0.01, FRONT, n=56)
    cyl(b, (0, 0.2, alto), 0.035, 0.12, brass(rims), 0.008, FRONT, n=18)
    for s in (-1, 1):
        ring(b, (s * 0.085, 0.25, alto), 0.06, 0.02, brass(rims), rot=FRONT)
    for a in (90, 210, 330):
        cyl(b, (0.27 * cos(deg(a)), 0.17, alto + 0.27 * sin(deg(a))), 0.025, 0.02, TINTA, 0.004, FRONT, n=14)
    cyl(b, (0, 0, alto + 0.53), 0.05, 0.08, brass(), 0.012, n=20)
    luz = hacer_piloto(b, (0, -0.02, alto + 0.64), 0.075)
    return b, luz


def hacer_engranaje(parent):
    """Rueda dentada de latón con su brazo. Parte de dentro de la caja. Devuelve el carro y la rueda."""
    c = group("Carro del engranaje", parent, (ENGRANE_DENTRO, *ENGRANE))
    box(c, (-0.4, 0.09, 0), (0.86, 0.06, 0.12), brass(rims), 0.016)
    r = group("Engranaje", c)
    cyl(r, Z, 0.47, 0.1, brass(), 0.02, FRONT, n=64)
    for i in range(12):
        t = i * tau / 12
        box(r, (0.49 * sin(t), 0, 0.49 * cos(t)), (0.12, 0.098, 0.12), brass(), 0.02, (0, t, 0), "Diente")
    ring(r, (0, -0.052, 0), 0.37, 0.014, GRANATE_3, rot=FRONT)
    for i in range(5):
        t = i * tau / 5
        cyl(r, (0.235 * sin(t), -0.047, 0.235 * cos(t)), 0.075, 0.016, TINTA, 0.004, FRONT, n=24)
    cyl(r, (0, -0.06, 0), 0.1, 0.06, GRANATE, 0.014, FRONT, n=32)
    return c, r


# La vía del tiempo -----------------------------------------------------------------------------------


def hacer_barra(parent, tramo, apagada, encendida):
    """Barra con cantos de latón y dos vástagos que entran en sus fundas. Devuelve la barra y su versión encendida."""
    largo, medio = tramo[1] - tramo[0], (tramo[0] + tramo[1]) / 2
    for s in (-1, 1):
        cyl(parent, (medio + s * largo * 0.34, BARRA_Y, S + 0.135), 0.075, 0.27, GRANATE_3, 0.016, n=28)
    b = group("Barra", parent, (medio, BARRA_Y, BARRA_Z))
    box(b, Z, (largo - 0.04, 0.32, 0.3), apagada, 0.05)
    for s in (-1, 1):
        box(b, (s * (largo / 2 - 0.03), 0, 0), (0.06, 0.36, 0.34), brass(), 0.02)
        cyl(b, (s * largo * 0.34, 0, -0.265), 0.04, 0.24, brass(), 0.008, n=20)
    luz = group("Barra encendida", b)
    box(luz, (0, -0.004, 0.004), (largo - 0.11, 0.335, 0.315), lit(encendida, 0.85), 0.05)
    return b, luz


def hacer_via(parent):
    """Vía de latón con una traviesa cada diez minutos; las de cada hora buena no se distinguen: no hay pistas."""
    for dy in (-0.07, 0.07):
        cyl(parent, (-0.6, VIA_Y + dy, S + 0.075), 0.022, 3.5, brass(), 0.006, (0, pi / 2, 0), n=16)
    paso = RECORRIDO / 4
    for i in range(-3, 5):
        box(parent, (X_BUENA + i * paso, VIA_Y, S + 0.025), (0.07, 0.3, 0.05), GRANATE_3, 0.012, name="Traviesa")
    for x in (-2.35, 1.15):
        box(parent, (x, VIA_Y, S + 0.09), (0.06, 0.28, 0.18), brass(), 0.02)


def hacer_marcador(parent):
    """Marcador ámbar: carrito, asta y punta. Devuelve sitio, visibilidad, caída, asta y aro coral."""
    sitio = group("Marcador", parent, (X_BUENA + RECORRIDO, VIA_Y, S))
    ve = group("Marcador a la vista", sitio)
    cuerpo = group("Caída del marcador", ve)
    box(cuerpo, (0, 0, 0.15), (0.3, 0.26, 0.11), PORCELANA, 0.03)
    for sx in (-1, 1):
        cyl(cuerpo, (sx * 0.09, -0.1, 0.11), 0.045, 0.04, GRANATE_3, 0.008, FRONT, n=20)
    asta = group("Asta", cuerpo, (0, 0, 0.2))
    box(asta, (0, 0, 0.52), (0.085, 0.06, 1.0), lit(amber, 0.55), 0.016)
    cyl(asta, (0, 0, 0.03), 0.09, 0.06, brass(), 0.012, n=28)
    box(asta, (0, 0, 1.12), (0.2, 0.09, 0.2), lit(amber, 0.8), 0.03, (0, pi / 4, 0))
    cyl(asta, (0, -0.05, 1.12), 0.045, 0.03, MARFIL, 0.006, FRONT, n=20)
    aro = group("Aro coral", asta, (0, -0.03, 1.12))
    ring(aro, Z, 0.235, 0.032, lit(coral, 1.5), rot=FRONT)
    return sitio, ve, cuerpo, asta, aro


def hacer_tope(parent):
    """Tope de latón: placa con tope de goma y vástago que corre bajo la barra lila. Origen: su cara de empuje."""
    box(parent, (1.02, BARRA_Y, S + 0.13), (0.14, 0.26, 0.26), GRANATE_3, 0.025)
    t = group("Tope", parent, (TOPE[0], BARRA_Y, S + 0.17))
    cyl(t, (-0.5, 0, 0), 0.04, 0.86, brass(), 0.008, (0, pi / 2, 0), n=20)
    box(t, (-0.055, 0, 0.04), (0.05, 0.34, 0.3), brass(), 0.016)
    box(t, (-0.015, 0, 0.04), (0.03, 0.26, 0.22), TINTA, 0.01)
    return t


def hacer_tercero(parent):
    """Portátil gris en un carrito, con la etiqueta ámbar de ocho cuentas colgada de la pantalla."""
    ve = group("Tercero a la vista", parent)
    g = group("Tercer portátil", ve, (*LLEGA_DE, S))
    for sx in (-1, 1):
        for sy in (-1, 1):
            ball(g, (sx * 0.25, sy * 0.14, 0.055), 0.055, ink, n=16)
    box(g, (0, 0, 0.135), (2 * MEDIO, 0.44, 0.05), PORCELANA, 0.018)
    p = group("Portátil gris", g, (0, 0, 0.16))
    box(p, (0, -0.02, 0.025), (0.62, 0.38, 0.05), GRIS, 0.016)
    box(p, (0, -0.03, 0.053), (0.5, 0.2, 0.012), GRIS_2, 0.004)
    tapa = group("Tapa", p, (0, 0.16, 0.05), (deg(-12), 0, 0))
    box(tapa, (0, 0, 0.29), (0.66, 0.035, 0.56), GRIS, 0.016)
    box(tapa, (0, -0.02, 0.29), (0.57, 0.012, 0.46), TINTA, 0.005)
    t = group("Etiqueta", tapa, (-0.1, -0.05, 0.56))
    line(t, [(0, 0.05, 0.0), (0, 0, 0.02), (0, 0, -0.05)], 0.012, CREMA)
    box(t, (0, 0, -0.24), (0.32, 0.03, 0.4), amber, 0.035)
    ring(t, (0, -0.018, -0.1), 0.032, 0.012, brass(), rot=FRONT)
    for i in range(8):
        ball(t, (-0.09 + (i % 4) * 0.06, -0.02, -0.23 - (i // 4) * 0.1), 0.024, TINTA, n=10)
    return ve, g, t


# El técnico y el resto del cuarto --------------------------------------------------------------------


def hacer_tecnico(parent):
    """Chaleco cian y camisa clara. Devuelve el cuerpo, la cabeza y los dos brazos."""
    c = group("Técnico", parent, (-2.3, 0.45, S), Z, 1.22)
    for s in (-1, 1):
        cyl(c, (s * 0.1, 0, 0.26), 0.085, 0.46, CARA, 0.04, top=0.095)
        box(c, (s * 0.1, -0.04, 0.04), (0.15, 0.25, 0.08), ink, 0.035)
    cyl(c, (0, 0, 0.68), 0.22, 0.46, CHALECO, 0.08, top=0.18)
    box(c, (0, -0.2, 0.72), (0.09, 0.05, 0.36), CAMISA, 0.02, (deg(-5), 0, 0))
    cyl(c, (0, 0, 0.5), 0.226, 0.04, CARA, 0.01)
    brazos = []
    for s in (-1, 1):
        b = group("Brazo", c, (s * 0.24, -0.02, 0.86))
        ball(b, Z, 0.078, CAMISA, n=20)
        cyl(b, (0, 0, -0.185), 0.06, 0.37, CAMISA, 0.02, top=0.072)
        ball(b, (0, 0, -0.42), 0.07, PIEL, n=20)
        brazos.append(b)
    cyl(c, (0, 0, 0.94), 0.08, 0.1, PIEL)
    n = group("Cabeza", c, (0, 0, 0.98))
    ball(n, (0, 0, 0.15), (0.2, 0.19, 0.21), PIEL)
    ball(n, (0, 0.05, 0.2), (0.21, 0.175, 0.19), PELO)
    for s in (-1, 1):
        ball(n, (s * 0.075, -0.18, 0.14), (0.021, 0.013, 0.029), ink, n=12)
    return c, n, brazos


def anima_tecnico(parent):
    cuerpo, cabeza, (libre, activo) = hacer_tecnico(parent)
    rumbo = segun(pista((3, 34), (8, 50), (24, 50), (28, 24)), pista((34, 44), (39, 58), (55, 58), (60, 26)),
                  pista((66, 40), (71, 62), (86, 62), (92, 44)))
    graba(cuerpo, "rotation_euler", lambda f: (0, 0, deg(rumbo(f))))
    # Cabeza: cabeceo (- mira arriba) y ladeo.
    mira = segun(pista((3, (0, 0)), (5, (-12, 0)), (9, (14, 0)), (12, (-16, 0)), (23, (-10, 0)), (27, (14, 0))),
                 pista((34, (-8, 0)), (40, (-10, 8)), (43, (-10, 0)), (50, (-18, 0)), (55, (-6, 0)), (59, (12, 0))),
                 pista((66, (0, 0)), (72, (12, 0)), (77, (12, 0)), (82, (6, 14)), (86, (6, 14)), (91, (10, 0))))
    graba(cabeza, "rotation_euler", lambda f: (deg(mira(f)[0]), deg(mira(f)[1]), 0))
    # Brazos: -90 es al frente y -150, en alto. El activo señala; el libre acompaña.
    alza = segun(pista((10, -14), (12, -4), (18, -112), (23, -104), (24, -104), (28, -62)),
                 pista((33, -14), (35, -4), (41, -88), (44, -88), (54, -120), (55, -120), (60, -48)),
                 pista((76, -14), (77, -6), (82, -56), (86, -56), (88, -40), (92, -86)))
    graba(activo, "rotation_euler", lambda f: (deg(alza(f)), deg(-6), 0))
    ayuda = segun(pista((23, -14), (28, -58)), pista((55, -14), (60, -44)), pista((66, -14), (72, -30), (74, -14)))
    graba(libre, "rotation_euler", lambda f: (deg(ayuda(f)), deg(6), 0))


def hacer_contexto(parent):
    """Planta al fondo a la derecha y caja de herramientas junto al técnico. Devuelve la mata y el asa."""
    m = group("Planta", parent, (2.42, 1.3, S))
    cyl(m, (0, 0, 0.19), 0.16, 0.38, PORCELANA, 0.03, top=0.22)
    ring(m, (0, 0, 0.29), 0.206, 0.014, brass())
    cyl(m, (0, 0, 0.375), 0.185, 0.02, NOGAL, 0.004)
    mata = group("Mata", m, (0, 0, 0.38))
    ramas = ((100, 6, 1.35), (200, 16, 1.1), (20, 10, 0.95), (250, 24, 0.75), (140, 20, 0.9), (300, 14, 1.2))
    for i, (g, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(g)))
        cyl(r, (0, 0, alto * 0.45), 0.013, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.03, 0.1, 0.2), HOJA if i % 2 else HOJA_2, n=16)
    h = group("Herramientas", parent, (-2.62, -0.5, S), (0, 0, deg(24)))
    box(h, (0, 0, 0.12), (0.46, 0.26, 0.24), CELESTE, 0.03)
    box(h, (0, 0, 0.25), (0.48, 0.28, 0.04), CARA, 0.012)
    box(h, (0, -0.135, 0.2), (0.07, 0.02, 0.07), brass(), 0.008)
    asa = group("Asa", h, (0, 0, 0.26))
    ring(asa, Z, 0.12, 0.018, brass(rims), a0=0, a1=pi, rot=FRONT)
    return mata, asa


# Montaje ---------------------------------------------------------------------------------------------


def anima_relojes(parent, giro):
    corta, larga, pendulo, piloto = hacer_reloj(parent, giro)
    graba(corta, "rotation_euler", lambda f: (0, deg(horaria(f)), 0))
    graba(larga, "rotation_euler", lambda f: (0, deg(minutera(f)), 0))
    oscila = tiembla((11, 25, 9), (44, 57, 9), (87, 93, 5))
    graba(pendulo, "rotation_euler", lambda f: (0, deg(oscila(f)), 0))
    bueno, piloto_2 = hacer_bueno(parent, giro)
    # En la primera pose está de espaldas, para no adelantar la hora buena; se vuelve mientras el grande retrocede.
    vuelta = segun(curva(12, 22, 180.0, 0.0, previo=0.05, pasa=0.05), 0.0, 0.0)
    ladeo = tiembla((39, 44, 5), (48, 54, 3), (89, 93, 2))
    graba(bueno, "rotation_euler", lambda f: (0, deg(ladeo(f)), deg(vuelta(f))))
    for luz in (piloto, piloto_2):
        visible(luz, en((55, FIN)))
    carro, rueda_dentada = hacer_engranaje(parent)
    graba(carro, "location", lambda f: (engrana(f), *ENGRANE))
    # Rueda sobre el canto al salir y gira al revés que las agujas al arrastrarlas.
    gira = segun(0.0, lambda f: (engrana(f) - ENGRANE_FUERA) * 100 - (minutera(f) - 60) / 2, 120.0)
    graba(rueda_dentada, "rotation_euler", lambda f: (0, deg(gira(f)), 0))


def anima_tiempo(parent):
    hacer_via(parent)
    cian, cian_luz = hacer_barra(parent, BARRA_A, CIAN, co)
    lila, lila_luz = hacer_barra(parent, BARRA_B, LILA, LILA_LUZ)
    cede = segun(pista((TOCA - 1, 0.0), (TOCA, -0.05), (TOCA + 2, 0.0)), 0.0, 0.0)
    graba(cian, "location", lambda f: ((BARRA_A[0] + BARRA_A[1]) / 2, BARRA_Y, BARRA_Z + sube(f)))
    graba(lila, "location", lambda f: ((BARRA_B[0] + BARRA_B[1]) / 2, BARRA_Y, BARRA_Z + cede(f)))
    # Cada barra se enciende mientras el marcador está en ella; la cian, cuando ya se ha parado.
    visible(cian_luz, en((24, 32), (57, FIN)))
    visible(lila_luz, lambda f: TOCA <= f and x_marcador(f) > BARRA_B[0])

    sitio, ve, cuerpo, asta, aro = hacer_marcador(parent)
    graba(sitio, "location", lambda f: (x_marcador(f), VIA_Y, S))
    visible(ve, en((4, FIN)))
    alto, forma = caida(4, 10, 1.0, 0.0)
    graba(cuerpo, "location", lambda f: (0, 0, alto(f)))
    graba(cuerpo, "scale", forma)
    # El asta se queda atrás al correr, vibra al llegar y en `hoy` se inclina hacia el portátil.
    inclina = segun(pista((11, 0), (14, -7), (18, 12), (21, -5), (23, 0)), pista((55, 0), (57, 12), (59, -5), (60, 0)),
                    lambda f: tienta(f) if f < 88 else endereza(f))
    tienta, endereza = curva(76, 83, 0.0, 24.0, previo=0.18, pasa=0.12), curva(88, 93, 24.0, 0.0, previo=0, pasa=0.12)
    graba(asta, "rotation_euler", lambda f: (0, deg(inclina(f)), 0))
    visible(aro, en((33, 55)))

    empuja = hacer_tope(parent)
    graba(empuja, "location", lambda f: (tope(f), BARRA_Y, S + 0.17))
    ve, tercero, etiqueta = hacer_tercero(parent)
    visible(ve, en((65, FIN)))
    graba(tercero, "location", lambda f: (x_portatil(f), rueda(f)[1], S))
    cabecea, ondea = tiembla((71, 76, 4), (88, 93, 5)), tiembla((66, 76, 20), (87, 93, 24))
    graba(tercero, "rotation_euler", lambda f: (0, 0, deg(cabecea(f))))
    graba(etiqueta, "rotation_euler", lambda f: (0, deg(ondea(f)), 0))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    giro = cfg.get("angle", CAMERA[2]) - CAMERA[2]
    anima_relojes(parent, giro)
    anima_tiempo(parent)
    anima_tecnico(parent)
    mata, asa = hacer_contexto(parent)
    # La planta y el asa: las mueven el marcador al caer, el engranaje, el portátil que pasa y el golpe del tope.
    brisa = tiembla((TOCA, 14, 3), (40, 46, 4), (66, 73, 4), (88, 93, 3))
    for ob, parte in ((mata, 1), (asa, 2)):
        graba(ob, "rotation_euler", lambda f, k=parte: (deg(k * brisa(f)), deg(brisa(f)), 0))
    return dict(ACCIONES)
