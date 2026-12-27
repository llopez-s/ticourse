"""El telégrafo: los dos aparatos del operador se cuentan lo que tienen antes de que llegue tráfico.

Dos aparatos gemelos con cara de robot amable y casco amarillo, en los extremos de una mesa de caoba con tapete verde.
Entre los dos, un hilo sin fin con dos poleas de latón, y detrás, el tablero de cada uno: arriba sus chapas en rombo
(cobalto las del izquierdo, rosa las del derecho) y abajo tres ganchos libres para las del otro.

- `cuenta`: el izquierdo desenrolla su lista con tres chapas; la lista cruza por el hilo y el derecho cuelga tres
  copias. Después, lo mismo en sentido contrario, y los dos asienten. No se mueve ningún paquete.
- `doble`: delante hay un centro blanco en miniatura con un cable a cada aparato. Las tramas salen por los dos a la vez;
  el derecho se inclina, echa humo y se apaga, y sus tramas vuelven atrás y siguen por el cable izquierdo.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  cuenta  1 el izquierdo desenrolla su lista, que cruza por las poleas hasta el derecho          reposo 10-11
         12 el derecho la lee y cuelga las tres copias, una a una                                reposo 20-22
         22 baja la lista del derecho, cruza y el izquierdo cuelga las suyas; los dos asienten   reposo 32-34
  doble  35 las tramas salen del centro por los dos cables a la vez y los aparatos botan         reposo 45-46
         47 el derecho se tambalea, se inclina y se apaga con una nube de humo gris              reposo 56-57
         58 sus tramas retroceden, pasan al cable izquierdo y siguen llegando                    reposo 65-68

La escena está girada `ESC` grados: la cámara la ve un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import cadena
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PANTALLA, PORCELANA
from props import Z, ball, base, box, brass, co, cyl, gold, group, ink, key, line, lit, rims, ring

CAMERA = (6.8, 1.45, -24, 16)
ACCIONES = dict(cuenta=[1, 34], doble=[35, 68])
# Los botes al enviar, la lista pasada, las copias en el aire, los brazos abiertos, los botes con las tramas, el aparato
# derecho que se tambalea y se inclina de más, y el humo en lo alto.
EXTREMOS = [3, 5, 9, 14, 24, 29, 36, 41, 50, 51, 61, 62]
# La lista, ya junto al aparato derecho; el centro en miniatura y sus cables, que solo salen en `doble`.
LATE_ANCHORS = {"lista": 10, "centro": 35, "doble": 35}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "aparato1": (-1.7208, 0.1322, 2.3),  # la cara del aparato izquierdo (siempre)
    "aparato2": (1.5985, -0.5687, 2.3),  # la cara del aparato derecho (1-47; después se inclina)
    "lista": (0.6517, 0.3726, 2.42),  # la lista del izquierdo, ya junto al derecho (10-68; en 24-27 la tapa la otra)
    "centro": (-0.185, -0.8706, 1.42),  # el centro blanco en miniatura (35-68)
    "cuenta": (0.6971, 0.3937, 1.45),  # las tres copias en el tablero del derecho (siempre; llenas desde 19)
    "doble": (-1.2908, -0.4467, 1.81),  # el cable izquierdo, por donde sigue todo (35-68)
    "foco": (0.0, 0.0, 1.9),  # entre los dos aparatos
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["doble"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -12  # giro de la escena en el mundo; la cámara queda 12 grados a su izquierda

CAOBA, CAOBA_2, CAOBA_3 = "#7a3323", "#94432f", "#54211a"
TAPETE, TAPETE_2 = "#2e8157", "#246a47"
TARIMA, TARIMA_2 = "#dcbf93", "#b99665"
CASCO, CASCO_2 = "#f6c21c", "#d79f0c"
MONO, MONO_2 = "#24406f", "#1a2f54"
MARFIL, CREMA = "#fbf1d8", "#ecdcb8"
COBALTO, ROSA = "#2f5fc4", "#dc6f9c"
CIAN = "#27bfd2"
HUMO, HUMO_2 = "#8d949b", "#a9afb5"

MESA = 1.12  # el tapete
MESA_X, MESA_Y = 4.5, 1.75
LADO = (-1, 1)
XA, YA, GIROS = 1.74, 0.05, (6, -12)  # los aparatos: a cada lado, y vueltos un poco hacia dentro
TOMA = (0.0, -0.34, 0.2)  # la toma del cable, en la barriga del aparato
# Hilo sin fin: las listas cuelgan de sus dos tramos, la de delante hacia la izquierda y la de detrás hacia la derecha.
HILO, POLEA_X, POLEA_Y, RP = 2.92, 1.02, 0.3, 0.2
XL, LISTA_A, LISTA_L = 0.56, 1.0, 0.66
TX, TY, TZ, TA, TH = 0.6, 0.58, MESA + 0.52, 1.1, 0.9  # tableros
PASO = 0.33
FILAS = (0.38, -0.02)  # ganchos: fila propia y fila de copias, desde el centro del tablero
CENTRO = (0.0, -0.62, MESA)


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


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


# Vuelco de cada aparato sobre el canto de fuera de su base (grados, hacia fuera) y bote (alto).
VUELCO = (pista((1, 0.0), (3, 5.0), (6, -5.0), (9, 0.0), (35, 0.0), (58, 0.0), (60, 4.0), (62, -3.0), (64, 0.0)),
          pista((22, 0.0), (23, 5.0), (26, -5.0), (28, 0.0), (47, 0.0), (49, -5.0), (51, 17.0), (53, 10.0), (55, 14.0),
                (FIN, 14.0)))
BOTE = (pista((1, 0.0), (3, 0.0), (5, 0.12), (7, 0.0), (39, 0.0), (41, 0.25), (43, 0.0), (59, 0.0), (61, 0.25),
              (63, 0.0)),
        pista((22, 0.0), (23, 0.0), (25, 0.12), (27, 0.0), (39, 0.0), (41, 0.25), (43, 0.0)))


def en_aparato(i, p, f):
    """Un punto del aparato `i` (0, izquierdo; 1, derecho), en la escena."""
    s = LADO[i]
    x, z = p[0] - s * 0.5, p[2]
    a = deg(s * VUELCO[i](f))
    x, z = x * cos(a) + z * sin(a) + s * 0.5, -x * sin(a) + z * cos(a)
    return suma((*gira((x, p[1]), GIROS[i]), z), (s * XA, YA, MESA + BOTE[i](f)))


def en_cable(i, u, f):
    """El cable del centro al aparato `i`: `u` va de 0 (centro) a 1 (aparato)."""
    s = LADO[i]
    toma = en_aparato(i, TOMA, f)
    return cubica(suma(CENTRO, (s * 0.44, 0.0, 0.28)), suma(CENTRO, (s * 0.82, -0.12, 0.98)),
                  suma(toma, (-s * 0.12, -0.55, 0.5)), toma, u)


def sitio_chapa(i, fila, k):
    """Gancho `k` de una fila del tablero `i`, en la escena."""
    return LADO[i] * TX + (k - 1) * PASO, TY - 0.05, TZ + FILAS[fila]


# Las listas: cuánto están desenrolladas (0 a 1) y dónde van por el hilo. La 0 es la del aparato izquierdo.
SUELTA = (pista((1, 0.06), (2, 0.06), (5, 1.08), (6, 1.0)), pista((1, 0.06), (22, 0.06), (24, 1.08), (25, 1.0)))
CRUZA = (pista((1, -XL), (4, -XL), (5, -XL - 0.05), (9, XL + 0.07), (10, XL)),
         pista((1, XL), (23, XL), (24, XL + 0.05), (27, -XL - 0.07), (28, -XL)))
HEBRA = (POLEA_Y + RP, POLEA_Y - RP)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        aparato1=en_aparato(0, (0.0, -0.28, 1.18), 1),
        aparato2=en_aparato(1, (0.0, -0.28, 1.18), 1),
        lista=(XL, HEBRA[0], HILO - 0.5),
        centro=suma(CENTRO, (0.0, -0.27, 0.3)),
        cuenta=suma(sitio_chapa(1, 1, 1), (0.0, 0.0, -0.17)),
        doble=en_cable(0, 0.5, FIN),
        foco=(0.0, 0.0, 1.9),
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


def rombo(par, pos, color, medio=0.15, remache=True):
    """Chapa en rombo que cuelga de su punta de arriba: canto de latón, cara de color y remache."""
    g = group("Chapa", par, pos)
    lado = medio * 2 ** 0.5
    box(g, (0, 0, -medio), (lado, 0.035, lado), brass(), 0.012, (0, pi / 4, 0))
    box(g, (0, -0.022, -medio), (lado * 0.8, 0.03, lado * 0.8), color, 0.012, (0, pi / 4, 0))
    if remache:
        cyl(g, (0, -0.042, -medio), medio * 0.26, 0.02, PORCELANA, 0.006, FRONT, n=20)
    return g


def hacer_mesa(escena):
    """Mesa larga de caoba: patas torneadas, faldón con cajones y tiradores, cerco y tapete verde."""
    box(escena, (0, 0, MESA - 0.05), (MESA_X + 0.2, MESA_Y + 0.2, 0.09), CAOBA_2, 0.035)
    box(escena, (0, 0, MESA - 0.01), (MESA_X - 0.06, MESA_Y - 0.06, 0.03), TAPETE, 0.008)
    box(escena, (0, 0, MESA - 0.19), (MESA_X - 0.1, MESA_Y - 0.1, 0.22), CAOBA, 0.02)
    for x in (-1.42, 0, 1.42):
        box(escena, (x, -MESA_Y / 2 + 0.04, MESA - 0.19), (1.2, 0.03, 0.15), CAOBA_2, 0.014)
        cyl(escena, (x, -MESA_Y / 2 + 0.005, MESA - 0.19), 0.036, 0.05, brass(), 0.01, FRONT, n=20)
    for sx in LADO:
        for sy in LADO:
            p = (sx * (MESA_X / 2 - 0.2), sy * (MESA_Y / 2 - 0.2))
            cyl(escena, (*p, S + 0.25), 0.055, 0.5, CAOBA, 0.012, n=24, top=0.09)
            ball(escena, (*p, S + 0.36), 0.105, CAOBA_2, n=20)
            cyl(escena, (*p, S + 0.03), 0.075, 0.06, brass(), 0.014, n=24)


def hacer_aparato(escena, i):
    """Aparato del operador: cuerpo de porcelana con mono azul, manómetro, toma de cable, cara con dos estados, casco
    amarillo y brazos. Devuelve sus partes animables."""
    s = LADO[i]
    raiz = group("Aparato", escena, (s * XA, YA, MESA), (0, 0, deg(GIROS[i])))
    canto = group("Vuelco", raiz, (s * 0.5, 0, 0))
    a = group("Cuerpo", canto, (-s * 0.5, 0, 0))
    for q in LADO:
        box(a, (q * 0.27, -0.02, 0.04), (0.34, 0.56, 0.08), ink, 0.03)
    box(a, (0, 0, 0.46), (1.0, 0.6, 0.76), PORCELANA, 0.09)
    box(a, (0, 0, 0.24), (1.03, 0.63, 0.34), MONO, 0.08)
    for q in LADO:  # tirantes
        box(a, (q * 0.36, -0.3, 0.56), (0.1, 0.03, 0.42), MONO, 0.012)
    # Manómetro, chapa propia y piloto.
    cyl(a, (-0.13, -0.3, 0.6), 0.145, 0.06, brass(), 0.016, FRONT, n=40)
    cyl(a, (-0.13, -0.335, 0.6), 0.115, 0.012, MARFIL, 0.004, FRONT, n=36)
    aguja = group("Aguja", a, (-0.13, -0.346, 0.6))
    box(aguja, (0, 0, 0.045), (0.02, 0.01, 0.12), ink, 0.004)
    rombo(a, (0.17, -0.31, 0.75), (COBALTO, ROSA)[i], 0.13)
    cyl(a, (0, -0.32, TOMA[2]), 0.11, 0.05, brass(), 0.014, FRONT, n=36)
    cyl(a, (0, -0.345, TOMA[2]), 0.07, 0.02, ink, 0.005, FRONT, n=28)
    cyl(a, (0, 0, 0.87), 0.17, 0.08, brass(rims), 0.016, n=36)
    # Cabeza: pantalla, antenas de latón y casco.
    c = group("Cabeza", a, (0, 0, 0.9))
    box(c, (0, 0, 0.27), (0.84, 0.52, 0.48), PORCELANA, 0.09)
    box(c, (0, -0.255, 0.26), (0.68, 0.03, 0.34), brass(), 0.014)
    box(c, (0, -0.268, 0.26), (0.63, 0.02, 0.29), PANTALLA, 0.008)
    viva, apagada = group("Cara", c, (0, -0.285, 0.26)), group("Cara apagada", c, (0, -0.285, 0.26))
    for q in LADO:
        ball(viva, (q * 0.15, 0, 0.045), (0.055, 0.02, 0.07), lit(co, 1.8), n=20)
        box(apagada, (q * 0.15, 0, 0.03), (0.13, 0.014, 0.028), HUMO, 0.006, (0, deg(14 * q), 0))
        cyl(c, (q * 0.44, 0, 0.27), 0.09, 0.07, brass(), 0.016, (0, pi / 2, 0), n=28)
    line(viva, [(0.12 * cos(deg(t)), 0, -0.02 + 0.09 * sin(deg(t))) for t in range(200, 341, 20)], 0.016, lit(co, 1.8))
    box(apagada, (0, 0, -0.075), (0.16, 0.014, 0.024), HUMO, 0.006)
    casco = group("Casco", c, (0, 0, 0.47), Z, (1, 0.78, 1))
    ball(casco, (0, 0, 0.0), (0.42, 0.4, 0.27), CASCO, n=36)
    cyl(casco, (0, -0.03, 0.02), 0.49, 0.045, CASCO_2, 0.016, n=48)
    for x in (-0.13, 0, 0.13):
        ball(casco, (x, 0, 0.02), (0.04, 0.38, 0.275), CASCO_2, n=20)
    brazos = []
    for q in LADO:
        b = group("Brazo", a, (q * 0.55, -0.03, 0.68))
        ball(b, Z, 0.09, brass(), n=20)
        cyl(b, (0, 0, -0.2), 0.055, 0.36, MONO, 0.016, n=24, top=0.065)
        cyl(b, (0, 0, -0.36), 0.068, 0.05, brass(rims), 0.012, n=24)
        ball(b, (0, 0, -0.44), 0.085, PORCELANA, n=20)
        brazos.append(b)
    return dict(raiz=raiz, canto=canto, cabeza=c, viva=viva, apagada=apagada, brazos=brazos, aguja=aguja)


def hacer_tablero(escena, i):
    """Tablero de chapas: marco de caoba, fondo crema, ganchos de latón, las tres propias y el hueco de las otras."""
    x = LADO[i] * TX
    g = group("Tablero", escena, (x, TY, TZ))
    box(g, (0, 0.03, 0), (TA, 0.06, TH), CAOBA_2, 0.022)
    box(g, (0, -0.005, 0), (TA - 0.1, 0.02, TH - 0.1), CREMA, 0.006)
    for fila in (0, 1):
        for k in range(3):
            q = (k - 1) * PASO
            if fila:
                box(g, (q, -0.014, FILAS[1] - 0.15), (0.15, 0.012, 0.15), CAOBA_3, 0.004, (0, pi / 4, 0))
                cyl(g, (q, -0.03, FILAS[1] + 0.005), 0.022, 0.07, brass(), 0.005, FRONT, n=14)
            else:
                rombo(g, (q, -0.05, FILAS[0]), (COBALTO, ROSA)[i])


def hacer_hilo(escena):
    """Dos postes de latón con sus poleas tumbadas y el hilo sin fin que las une. Devuelve las poleas."""
    poleas = []
    for s in LADO:
        x = s * POLEA_X
        cyl(escena, (x, TY + 0.16, (MESA + HILO + 0.1) / 2), 0.035, HILO + 0.1 - MESA, brass(), 0.008, n=20)
        cyl(escena, (x, TY + 0.16, MESA + 0.03), 0.1, 0.06, CAOBA_3, 0.016, n=28)
        box(escena, (x, (TY + 0.16 + POLEA_Y) / 2, HILO + 0.12), (0.07, 0.56, 0.05), brass(), 0.014)
        p = group("Polea", escena, (x, POLEA_Y, HILO))
        cyl(p, Z, RP - 0.02, 0.05, brass(rims), 0.008, n=40)
        for z in (-0.035, 0.035):
            cyl(p, (0, 0, z), RP + 0.05, 0.022, brass(), 0.008, n=48)
        for t in (0, 120, 240):
            cyl(p, (0.15 * cos(deg(t)), 0.15 * sin(deg(t)), 0.048), 0.038, 0.012, CAOBA_3, 0.003, n=18)
        ball(p, (0, 0, 0.06), 0.05, brass(), n=16)
        poleas.append(p)
    curva = [(POLEA_X + RP * sin(deg(t)), POLEA_Y - RP * cos(deg(t)), HILO) for t in range(0, 181, 15)]
    curva += [(-POLEA_X - RP * sin(deg(t)), POLEA_Y + RP * cos(deg(t)), HILO) for t in range(0, 181, 15)]
    line(escena, curva, 0.016, MARFIL, "Hilo", True)
    return poleas


def hacer_lista(escena, i):
    """Lista enrollable: dos pinzas, hoja marfil con tres chapas y renglones, y el rodillo de abajo."""
    g = group("Lista", escena)
    graba(g, "location", lambda f: (CRUZA[i](f), HEBRA[i], HILO))
    for q in LADO:
        box(g, (q * 0.36, 0, -0.02), (0.06, 0.06, 0.12), brass(), 0.014)
    cyl(g, (0, 0, -0.08), 0.03, LISTA_A + 0.04, CAOBA_2, 0.008, (0, pi / 2, 0), n=20)
    hoja = group("Hoja", g, (0, 0, -0.08))
    box(hoja, (0, 0, -LISTA_L / 2), (LISTA_A, 0.018, LISTA_L), MARFIL, 0.006)
    for z in (0.045, LISTA_L - 0.045):
        box(hoja, (0, -0.011, -z), (LISTA_A - 0.06, 0.008, 0.022), (COBALTO, ROSA)[i], 0.003)
    for k in range(3):
        rombo(hoja, ((k - 1) * PASO, -0.03, -0.31), (COBALTO, ROSA)[i], remache=False)
    for z, w in ((0.13, 0.8), (0.21, 0.56)):  # renglones
        box(hoja, ((w - 0.8) / 2, -0.012, -z), (w, 0.008, 0.032), TARIMA_2, 0.003)
    rodillo = group("Rodillo", g)
    cyl(rodillo, Z, 0.055, LISTA_A + 0.02, MARFIL, 0.012, (0, pi / 2, 0), n=28)
    for q in LADO:
        ball(rodillo, (q * (LISTA_A / 2 + 0.03), 0, 0), 0.05, CAOBA_2, n=16)
    graba(hoja, "scale", lambda f: (1, 1, SUELTA[i](f)))
    graba(rodillo, "location", lambda f: (0, 0, -0.1 - LISTA_L * SUELTA[i](f)))
    # De lado al frenar, como ropa tendida.
    vaiven = pista((1, 0.0), *(((5, 0.0), (7, 12.0), (9, -9.0), (10, 0.0)) if i == 0 else
                               ((24, 0.0), (26, -12.0), (27, 9.0), (29, 0.0))))
    graba(g, "rotation_euler", lambda f: (0, deg(vaiven(f)), 0))


def hacer_copias(escena, i, salidas, vuelo):
    """Tres copias que saltan de la lista `i` al tablero del otro y se quedan meciéndose en su gancho."""
    for k, a in enumerate(salidas):
        ve = group("Copia a la vista", escena)
        g = rombo(ve, Z, (COBALTO, ROSA)[i], remache=False)
        b = a + vuelo
        sale = CRUZA[i](a) + (k - 1) * PASO, HEBRA[i] - 0.06, HILO - 0.39
        llega = sitio_chapa(1 - i, 1, k)

        def donde(f, a=a, b=b, sale=sale, llega=llega):
            t = max(0.0, min(1.0, (f - a) / (b - a)))
            x, y, z = mezcla(sale, llega, suave(t))
            return x, y - 1.5 * t * (1 - t), z + 0.4 * t * (1 - t)
        mece = pista((a, 0.0), (b - 1, -26.0), (b, 15.0), (b + 1, 0.0))
        graba(g, "location", donde)
        graba(g, "rotation_euler", lambda f, m=mece: (0, deg(m(f)), 0))
        visible(ve, (a, FIN))


def hacer_manipulador(escena, i, pulsa):
    """Manipulador de telégrafo sobre el tapete: peana, palanca de latón y pomo, que da golpes al enviar."""
    s = LADO[i]
    g = group("Manipulador", escena, (s * (XA + 0.16), -0.6, MESA + 0.005), (0, 0, deg(GIROS[i])))
    box(g, (0, 0, 0.03), (0.24, 0.42, 0.05), CAOBA_2, 0.016)
    for q in LADO:
        box(g, (q * 0.05, 0.04, 0.09), (0.025, 0.06, 0.1), brass(rims), 0.008)
    p = group("Palanca", g, (0, 0.04, 0.12))
    box(p, (0, -0.04, 0), (0.05, 0.36, 0.03), brass(), 0.01)
    cyl(p, (0, -0.19, 0.035), 0.055, 0.04, ink, 0.012, n=24)
    graba(p, "rotation_euler", lambda f: (deg(13 if f in pulsa else -5), 0, 0))


def hacer_centro(escena):
    """Centro de datos nuevo en miniatura: bloque blanco, cristal celeste, cubierta inclinada con placas solares y una
    toma a cada lado. Solo sale en `doble`."""
    ve = group("Centro a la vista", escena, CENTRO)
    g = group("Centro", ve)
    box(g, (0, 0, 0.03), (0.92, 0.6, 0.06), NIEBLA, 0.018)
    box(g, (0, 0, 0.3), (0.8, 0.5, 0.52), PORCELANA, 0.03)
    for z in (0.2, 0.42):
        box(g, (0, -0.252, z), (0.66, 0.02, 0.15), "#7cc4ee", 0.008)
    for x in (-0.165, 0, 0.165):
        box(g, (x, -0.262, 0.31), (0.02, 0.012, 0.4), PORCELANA, 0.004)
    tejado = group("Cubierta", g, (0, 0, 0.64), (deg(16), 0, 0))
    box(tejado, Z, (0.92, 0.62, 0.05), PORCELANA, 0.016)
    for x in (-0.28, 0, 0.28):
        box(tejado, (x, -0.02, 0.034), (0.25, 0.48, 0.025), "#1d3a78", 0.006)
        box(tejado, (x, -0.02, 0.048), (0.25, 0.014, 0.006), NIEBLA, 0.002)
    for s in LADO:
        cyl(g, (s * 0.42, 0, 0.28), 0.11, 0.07, brass(), 0.016, (0, pi / 2, 0), n=32)
    talla = pista((35, 1.0), (36, 0.84), (38, 1.2), (40, 0.92), (42, 1.05), (44, 1.0), (58, 1.0), (60, 0.84), (62, 1.2),
                  (64, 1.0))
    graba(g, "scale", lambda f: (2 - talla(f), 2 - talla(f), talla(f)))
    visible(ve, (35, FIN))


def hacer_cable(escena, i):
    """Cable gordo del centro al aparato `i`, en eslabones que siguen al aparato si se inclina."""
    ve = group("Cable a la vista", escena)
    n = 11
    for k in range(n):
        g = group("Eslabón", ve)
        cyl(g, (0, 0, -0.5), 0.062, 1.0, CARA, 0.001, n=18)

        def tramo(f, k=k):
            return en_cable(i, k / n, f), en_cable(i, (k + 1) / n, f)
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, tramo=tramo: apunta(tuple(q - p for p, q in zip(*tramo(f)))))
        graba(g, "scale", lambda f, tramo=tramo: (1, 1, 1.1 * hypot(*(q - p for p, q in zip(*tramo(f))))))
    visible(ve, (35, FIN))


def hacer_trama(escena, camino):
    """Trama que va por los cables. `camino(f)`: negativo en el izquierdo, positivo en el derecho y 0 en el centro."""
    ve = group("Trama a la vista", escena)
    g = group("Trama", ve)
    box(g, Z, (0.32, 0.32, 0.36), lit(CIAN, 0.6), 0.04)
    box(g, Z, (0.342, 0.342, 0.07), PORCELANA, 0.016)

    def sitio(f):
        v = max(-0.95, min(0.95, camino(f)))
        return int(v > 0), abs(v)
    graba(g, "location", lambda f: en_cable(*sitio(f), f))

    def rumbo(f):
        i, u = sitio(f)
        a, b = en_cable(i, max(0, u - 0.03), f), en_cable(i, min(1, u + 0.03), f)
        return apunta(tuple(q - p for p, q in zip(a, b)))
    graba(g, "rotation_euler", rumbo)
    graba(ve, "scale", lambda f: (1, 1, 1) if f >= 35 and 0.12 < abs(camino(f)) < 0.86 else (HIDE,) * 3)


def hacer_humo(escena):
    """Nube de humo gris que sale del casco del aparato derecho y se queda encima, subiendo un poco."""
    for k, (dx, dy, dz, r, color) in enumerate((
            (0.02, -0.05, 0.12, 0.2, HUMO), (-0.24, 0.0, 0.26, 0.23, HUMO_2), (0.14, 0.05, 0.34, 0.25, HUMO),
            (-0.08, -0.05, 0.45, 0.25, HUMO_2), (-0.34, 0.05, 0.47, 0.17, HUMO), (0.2, 0.0, 0.52, 0.16, HUMO_2))):
        a = 50 + k // 3
        ve = group("Humo a la vista", escena)
        g = group("Humo", ve)
        ball(g, Z, r, color, n=24)
        sube = pista((a, 0.0), (55, 1.0), (57, 1.0), (62, 1.1), (FIN, 1.1))
        infla = pista((a, 0.25), (54, 1.1), (56, 1.0))
        graba(g, "location", lambda f, d=(dx, dy, dz), s=sube: suma(en_aparato(1, (0.0, 0.0, 1.6), min(f, 55)),
                                                                              tuple(c * s(f) for c in d)))
        graba(g, "scale", lambda f, t=infla: (t(f),) * 3)
        visible(ve, (a, FIN))


def hacer_suelo(escena):
    """Tarima clara, alfombra, taburete, caja de herramientas y un rollo de cable."""
    cyl(escena, (0, 0, S - 0.006), 2.66, 0.012, TARIMA, 0.004, n=112)
    for i in range(6):
        y = -2.2 + i * 0.88
        box(escena, (0, y, S + 0.001), (2 * (2.62 ** 2 - y ** 2) ** 0.5, 0.016, 0.004), TARIMA_2, 0.001)
    box(escena, (0, -0.1, S + 0.008), (3.7, 2.5, 0.016), TAPETE_2, 0.006)
    box(escena, (0, -0.1, S + 0.012), (3.5, 2.3, 0.016), CREMA, 0.006)
    t = group("Taburete", escena, (-1.62, -1.68, S))
    cyl(t, (0, 0, 0.42), 0.24, 0.08, CAOBA_2, 0.03, n=40)
    cyl(t, (0, 0, 0.465), 0.2, 0.03, TAPETE, 0.012, n=36)
    for a in (45, 135, 225, 315):
        cyl(t, (0.13 * cos(deg(a)), 0.13 * sin(deg(a)), 0.2), 0.024, 0.4, CAOBA, 0.006, n=14)
    ring(t, (0, 0, 0.16), 0.14, 0.014, brass())
    h = group("Herramientas", escena, (1.5, -1.72, S), (0, 0, deg(16)))
    box(h, (0, 0, 0.14), (0.58, 0.3, 0.26), MONO, 0.03)
    box(h, (0, 0, 0.29), (0.6, 0.32, 0.06), CASCO, 0.02)
    ring(h, (0, 0, 0.31), 0.13, 0.02, brass(rims), a0=0, a1=pi, rot=FRONT)
    box(h, (0, -0.158, 0.24), (0.1, 0.03, 0.09), brass(), 0.01)
    r = group("Rollo de cable", escena, (0.0, -1.95, S))
    for k in range(4):
        ring(r, (0.012 * k, 0, 0.05 + k * 0.065), 0.24 - 0.012 * (k % 2), 0.045, CARA)
    c = group("Taza", escena, (-0.98, -0.62, MESA + 0.005))
    cyl(c, (0, 0, 0.012), 0.115, 0.024, PORCELANA, 0.008, n=32)
    cyl(c, (0, 0, 0.1), 0.06, 0.15, ROSA, 0.016, n=28, top=0.075)
    ring(c, (-0.09, 0, 0.1), 0.045, 0.014, ROSA, rot=FRONT)
    visible(c, (1, 34))  # en `doble`, su sitio lo ocupa el cable


# Montaje ---------------------------------------------------------------------------------------------


# Cabeza: cabeceo (+ abajo), ladeo y giro (+ hacia la derecha de la escena).
CABEZAS = (
    pista((1, (0, 0, 0)), (3, (-12, 0, 0)), (6, (-6, 0, 24)), (10, (-6, 0, 30)), (22, (-6, 0, 30)), (26, (-10, 0, 26)),
          (27, (-10, 0, 8)), (29, (24, 0, 4)), (31, (-4, 0, 0)), (32, (0, 0, 0)), (39, (0, 0, 0)), (41, (-10, 0, 0)),
          (43, (6, 0, 0)), (45, (0, 0, 0)), (49, (0, 0, 0)), (53, (0, 0, 34)), (57, (0, 0, 34)), (60, (12, 0, 10)),
          (62, (-12, 0, 0)), (64, (0, 0, 0))),
    pista((1, (0, 0, 0)), (4, (0, 0, 0)), (8, (-10, 0, -26)), (12, (-10, 0, -26)), (14, (-6, 0, 4)), (16, (6, 0, -14)),
          (18, (12, 0, 4)), (20, (0, 0, -10)), (22, (0, 0, -10)), (24, (-12, 0, -4)), (27, (-6, 0, -28)),
          (29, (24, 0, -10)), (31, (-4, 0, 0)), (32, (0, 0, 0)), (39, (0, 0, 0)), (41, (-10, 0, 0)), (43, (6, 0, 0)),
          (45, (0, 0, 0)), (47, (0, 0, 0)), (49, (-14, -10, 0)), (52, (34, 16, 0)), (54, (24, 10, 0)),
          (56, (28, 12, 0)), (FIN, (28, 12, 0))),
)
# Brazos: grados que se levanta cada uno, (izquierdo, derecho) según se ven en la escena.
BRAZOS = (
    pista((1, (8, 8)), (2, (4, 0)), (4, (30, 128)), (6, (20, 108)), (8, (8, 118)), (10, (8, 8)), (27, (8, 8)),
          (30, (142, 142)), (32, (128, 128)), (34, (128, 128))),
    pista((1, (8, 8)), (12, (8, 8)), (13, (96, 8)), (15, (64, 8)), (16, (92, 8)), (17, (64, 8)), (18, (90, 8)),
          (20, (8, 8)), (22, (8, 8)), (24, (128, 30)), (26, (108, 20)), (27, (8, 8)), (30, (142, 142)),
          (32, (128, 128)), (34, (128, 128))),
)
BRAZOS_DOBLE = (
    pista((35, (8, 8)), (39, (8, 8)), (41, (60, 60)), (44, (8, 8)), (50, (8, 8)), (53, (8, 80)), (57, (8, 80)),
          (59, (4, 4)), (62, (146, 146)), (64, (130, 130)), (FIN, (130, 130))),
    pista((35, (8, 8)), (39, (8, 8)), (41, (60, 60)), (44, (8, 8)), (47, (8, 8)), (49, (100, 110)), (52, (2, 34)),
          (54, (6, 20)), (FIN, (6, 20))),
)


def anima_aparato(escena, i):
    p = hacer_aparato(escena, i)
    s = LADO[i]
    graba(p["raiz"], "location", lambda f: (s * XA, YA, MESA + BOTE[i](f)))
    graba(p["canto"], "rotation_euler", lambda f: (0, deg(s * VUELCO[i](f)), 0))
    graba(p["cabeza"], "rotation_euler", lambda f: tuple(deg(v) for v in CABEZAS[i](f)))
    for q, b in enumerate(p["brazos"]):
        def alza(f, q=q):
            v = (BRAZOS if f < 35 else BRAZOS_DOBLE)[i](f)[q]
            return deg(-0.22 * v), deg(-LADO[q] * v), 0
        graba(b, "rotation_euler", alza)
    aguja = pista((1, -50.0), (4, 40.0), (9, 20.0), (22, 20.0), (25, 60.0), (32, 30.0), (34, 30.0), (35, -20.0),
                  (42, 50.0), (46, 40.0), *(((60, 95.0), (64, 80.0)) if i == 0 else ((49, 110.0), (54, -110.0))))
    graba(p["aguja"], "rotation_euler", lambda f: (0, deg(aguja(f)), 0))
    visible(p["viva"], (1, FIN) if i == 0 else (1, 50))
    visible(p["apagada"], *(() if i == 0 else ((51, FIN),)))


def anima_tramas(escena):
    """Cuatro tramas por cable; las dos que quedan en el derecho retroceden y entran, intercaladas, en el izquierdo."""
    for k in range(4):
        fin = 1.55 - 0.4 * k
        salida = ((35, fin - 1.55), (45, fin))
        # Entran en el centro, esperan una pose y salen por el otro lado.
        vuelve = (((58, fin), (61, 0.0), (63, 0.0), (65, -0.18)) if k == 2 else
                  ((58, fin), (60, 0.0), (61, 0.0), (65, -0.8)))
        derecha = pista(*salida, *(vuelve if k > 1 else ()))
        hacer_trama(escena, lambda f, v=derecha: v(f) if f > 58 else max(0.0, v(f)))
        izquierda = pista(*salida, (48, fin), (55, fin + 0.4), (58, fin + 0.4), (65, fin + 1.05))
        hacer_trama(escena, lambda f, v=izquierda: -max(0.0, v(f)))
    for tramo in (((48, -0.05), (55, 0.35), (58, 0.35), (65, 1.0)), ((62, 0.0), (65, 0.49))):
        resto = pista(*tramo)
        hacer_trama(escena, lambda f, v=resto: -max(0.0, v(f)))


def build(parent, cfg):
    base(parent, 3.1, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    hacer_suelo(escena)
    hacer_mesa(escena)
    poleas = hacer_hilo(escena)
    for i in (0, 1):
        hacer_tablero(escena, i)
        hacer_lista(escena, i)
        anima_aparato(escena, i)
        hacer_cable(escena, i)
    hacer_copias(escena, 0, cadena(3, 12, 2), 3)
    hacer_copias(escena, 1, cadena(3, 26, 1), 3)
    hacer_manipulador(escena, 0, (3, 4, 6, 7, 9))
    hacer_manipulador(escena, 1, (23, 24, 26, 27, 29))
    # Las poleas giran lo que avanza el hilo: con la primera lista en un sentido y con la segunda en el mismo.
    for p in poleas:
        graba(p, "rotation_euler", lambda f: (0, 0, (CRUZA[1](f) - CRUZA[0](f)) / RP))
    hacer_centro(escena)
    anima_tramas(escena)
    hacer_humo(escena)
    return dict(ACCIONES)
