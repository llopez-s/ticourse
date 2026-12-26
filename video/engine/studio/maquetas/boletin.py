"""El boletín: el artículo que vale, el informe con la cita vieja y el plan de direcciones.

Un libro oficial enorme, de tapas azul real con cantos dorados, en un atril de roble y ante una cortina granate. A la
derecha, un pupitre con un informe de hojas amarillentas y un sello de caucho gigante; detrás, una lámpara de lectura.
Delante, una papelera y una planta. Los papeles llevan renglones: no hay letras, cifras ni escudos.

- `articulo`: el libro se abre de golpe y pasan tres hojas. Una cinta cian cae, subraya un párrafo y este se adelanta de
  la página como un bloque; la lámpara se agacha a mirarlo.
- `derogada`: con el informe delante y grande, el sello cae y deja un aspa coral. La hoja se arruga y salta a la
  papelera; una hoja limpia ocupa su sitio y la cinta cian la une al libro.
- `plan`: el libro se abre y de él sube un plano de tres hojas con seis parcelas. En cuatro cae una ficha de color
  distinto; dos fichas iguales van a la misma y una rebota a la parcela libre.

ETAPAS (pose en que empieza cada una y qué ocurre; todas acaban quietas)
  articulo  1 se abre la tapa (7) y pasan tres hojas en cadena (12)                             reposo 12-13
           14 la cinta cae (18) y su cola se dobla y subraya el párrafo                         reposo 22
           23 el párrafo se adelanta (28) y la lámpara se agacha                                reposo 29-32
  derogada 33 el sello sube, cae sobre el informe (40) y vuelve a su sitio: queda el aspa coral reposo 45
           46 la hoja se arruga (48), salta y cae en la papelera (52), que se tambalea          reposo 53
           54 cae una hoja limpia (57) y la cinta la une al libro (59)                          reposo 60-62
  plan     63 se abre el libro (67); el plano sube y se despliega                               reposo 73
           74 cuatro fichas de color distinto caen en cadena en su parcela                      reposo 80
           81 dos fichas iguales van a la misma parcela (84 y 85) y una rebota a la libre (88)  reposo 89-92

La escena está girada `ESC` grados: la cámara ve el libro casi de frente, un poco desde la izquierda.
"""

from math import asin, atan2, cos, hypot, pi, radians as deg, sin

from maquetas.gestos import valores_gesto, valores_lanza, valores_sacude
from maquetas.piezas import CARA, FRONT, HIDE, NIEBLA, PORCELANA
from props import Z, ball, base, box, brass, co, coral, cyl, gold, group, key, lit, ring

CAMERA = (6.0, 1.6, -14, 15)
ACCIONES = dict(articulo=[1, 32], derogada=[33, 62], plan=[63, 92])
# La tapa de canto, la cinta colgando, el párrafo pasado, el sello en lo alto y golpeando, la bola de papel en lo alto,
# la hoja limpia en el aire, el plano pasado, las fichas en el aire y el rebote.
EXTREMOS = [4, 18, 26, 38, 40, 50, 55, 65, 72, 75, 82, 86]
LATE_ANCHORS = {"libro": 13, "parrafo": 28, "informe": 33, "sello": 33, "articulo": 22, "derogada": 42, "plan": 73}

# Coordenadas del mundo, maqueta en el origen y escala 1. Salen de `puntos()`; si cambia la geometría, recalcúlalas.
ANCHORS = {
    "libro": (-1.2087, 0.577, 2.4236),  # la página de la izquierda (13-32)
    "parrafo": (0.0964, -0.3059, 2.2686),  # el párrafo, adelantado (28-32)
    "informe": (-0.1422, -0.2978, 1.8115),  # la cabecera del informe, delante (33-45); de la hoja limpia, 57-62
    "sello": (1.3979, -1.619, 1.9883),  # el mango del sello, en su sitio (33 y 45-62)
    "articulo": (0.2917, 0.058, 1.7123),  # la cinta que subraya (22-32)
    "derogada": (0.2321, -0.821, 1.4195),  # el aspa coral (42-46); el centro de la hoja limpia, 57-62
    "plan": (-0.6301, -0.3722, 2.3645),  # la parcela que piden dos fichas (73-92)
    "foco": (-0.074, -0.1924, 1.3),  # entre el atril y el pupitre
}

S = 0.36  # suelo: la tarima, sobre la tapa de la peana
FIN = ACCIONES["plan"][1]
BORDES = sorted(f for tramo in ACCIONES.values() for f in tramo)
ESC = -7  # giro de la escena en el mundo; la cámara queda 7 grados a su izquierda
RADIO = 2.72  # la peana: con 6.0 de ancho de cuadro, una de 3.1 se saldría

ROBLE, ROBLE_2, ROBLE_3 = "#b98a55", "#a07242", "#7d5630"
AZUL, AZUL_2 = "#2b4fb8", "#1f3a8c"
GRANATE, GRANATE_2 = "#8a2438", "#6d1a2b"
PAGINA, PAGINA_2, RENGLON = "#fbf6e8", "#eee4cb", "#8b93a5"
VIEJA, VIEJA_2, VIEJA_3 = "#e2c883", "#cfb068", "#9a7c40"
CIAN, CAUCHO, TARIMA, TARIMA_2 = "#27bfd2", "#34303a", "#d8bd93", "#b8965f"
PLANO, PLANO_2 = "#dce8f5", "#5f86c4"
FICHAS = ("#d9a648", "#5f9a78", "#a83a55", "#5b7fa6")  # ocre, salvia, granate y azul gris
VIOLETA = "#7a62c9"
HOJA, HOJA_2, BARRO = "#3f8f6c", "#63b184", "#c9775a"

# El libro, en su atril: el origen está al pie del lomo y la página mira a -y.
ANCHO, ALTO = 1.2, 1.5
APOYO, VUELCO = (0.0, -0.1, 0.8), -20.0  # en el atril
BISAGRA = -0.13
PARRAFO = (0.62, -0.1, 0.66)
CINTA_X, CINTA_Z, CINTA_Y = 0.06, 1.52, -0.2
# El pupitre: el tablero gira `PENDIENTE` en x; en él, x a la derecha, y cuesta arriba y z hacia fuera.
TABLERO, PENDIENTE = (0.0, 0.0, 0.74), 42.0
PAPEL = (-0.32, 0.02, 0.05)
SELLO = (0.66, -0.06, 0.05)
PAPELERA, BOCA = (-1.52, -1.38), 0.66
LAMPARA, CODO, BRAZO = (1.52, 0.36), 1.76, 1.0
# El plano, en coordenadas del atril.
PLANO_EN, PLANO_G = (0.0, -0.62, 1.4), -18.0
PANEL, PANEL_H = 0.78, 1.2


# Geometría y movimiento, sin Blender -----------------------------------------------------------------


def gira(p, grados):
    c, s = cos(deg(grados)), sin(deg(grados))
    return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def suma(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mezcla(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def camino(*trozos):
    """Función de la pose a partir de listas [(pose, valor)]. Entre dos trozos, el último valor se mantiene."""
    valores = dict(p for trozo in trozos for p in trozo)
    return lambda f: valores[max(p for p in valores if p <= f)]


def ir(inicio, fin, desde, hasta):
    return valores_gesto(inicio, fin, desde, hasta, 0, 0)


def coloca(p, donde, vuelco, talla=1):
    """Un punto de una pieza volcada en x, fuera de ella."""
    y, z = gira(p[1:], vuelco)
    return suma((p[0] * talla, y * talla, z * talla), donde)


def apunta(d):
    """Giro que lleva el eje -z a la dirección `d`."""
    return asin(max(-1, min(1, d[1] / hypot(*d)))), atan2(-d[0], -d[2]), 0


def cubica(a, b, c, d, t):
    u = 1 - t
    return tuple(u ** 3 * p + 3 * u * u * t * q + 3 * u * t * t * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def en_derogada(f):
    return 33 <= f <= 62


def atril_en(f):
    """(sitio, talla) del atril: al fondo mientras el informe está delante."""
    return ((-1.06, 0.95, S), 0.82) if en_derogada(f) else ((-0.58, 0.32, S), 1.15)


def mesa_en(f):
    return ((0.74, -0.72, S), 1.28) if en_derogada(f) else ((1.72, -0.62, S), 0.62)


def del_atril(p, f):
    sitio, talla = atril_en(f)
    return suma(tuple(talla * v for v in p), sitio)


def del_libro(p, f):
    return del_atril(coloca(p, APOYO, VUELCO), f)


def del_pupitre(p, f):
    sitio, talla = mesa_en(f)
    return suma(tuple(talla * v for v in coloca(p, TABLERO, PENDIENTE)), sitio)


# El libro: 180 es cerrado y 0, abierto. La tapa rebota un poco al llegar.
TAPA = camino([(1, 180.0)], ir(1, 7, 180.0, 0.0), [(8, 7.0), (9, 0.0), (33, 0.0), (63, 180.0)],
              ir(63, 67, 180.0, 0.0), [(68, 6.0), (69, 0.0)])
LOMO = camino([(1, -0.6)], ir(1, 7, -0.6, 0.0), [(33, 0.0), (63, -0.6)], ir(63, 67, -0.6, 0.0))
PASA = [camino([(1, 180.0)], ir(5 + i, 10 + i, 180.0, 0.0), [(33, 0.0), (63, 180.0)], ir(64 + i, 67 + i, 180.0, 0.0))
        for i in range(3)]
SALTA = camino([(1, 0.0), (7, 0.0), (8, 0.07), (9, 0.0), (18, 0.0), (19, 0.06), (20, 0.0), (56, 0.0), (57, 0.12),
                (58, 0.05), (59, 0.0), (67, 0.0), (68, 0.07), (69, 0.0)])


def dobla(i, f):
    """Retraso de la mitad de fuera de la hoja: se arquea mientras pasa."""
    return 38 * sin(deg(PASA[i](f)))


# La cinta: eslabones en el plano de la página. Primero cuelga recta; después, los últimos giran y subrayan.
ESLABONES, CODO_CINTA, PASO = 11, 6, 0.2
SUELTA = camino([(1, 0.0)], [(14, 1.6), (15, 3.4), (16, 5.6), (17, 8.2), (18, 11.0)])
BARRE = camino([(1, -90.0)], valores_gesto(18, 22, -90.0, 0.0, 0.0, 0.14))


def eslabon(i, f):
    """(centro, giro, largo) de un eslabón de la cinta, en el libro."""
    x, z = CINTA_X, CINTA_Z
    for k in range(i + 1):
        largo = PASO * min(1.0, max(0.01, SUELTA(f) - k))
        a = -90.0 if k < CODO_CINTA else BARRE(f)
        dx, dz = largo * cos(deg(a)), largo * sin(deg(a))
        if k == i:
            return (x + dx / 2, CINTA_Y - 0.002 * i, z + dz / 2), a, largo
        x, z = x + dx, z + dz


SALE_PARRAFO = camino([(1, 0.0)], valores_gesto(23, 28, 0.0, 1.0, 0.06, 0.16), [(33, 0.0)])
# La lámpara: ángulo del brazo (90, vertical; 180, hacia la izquierda) y cabeceo de la pantalla.
AGACHA = camino([(1, 104.0)], ir(3, 8, 104.0, 94.0), ir(9, 12, 94.0, 104.0),
                valores_gesto(23, 29, 104.0, 134.0, 0.2, 0.12),
                [(33, 118.0)], ir(35, 38, 118.0, 104.0), [(40, 104.0), (41, 98.0)], ir(42, 45, 98.0, 132.0),
                ir(48, 52, 132.0, 146.0), ir(54, 58, 146.0, 124.0), [(63, 118.0)], ir(65, 70, 118.0, 98.0),
                ir(74, 79, 98.0, 112.0), ir(84, 86, 112.0, 98.0), ir(86, 89, 98.0, 110.0))
MIRA = camino([(1, 30.0)], valores_gesto(23, 29, 30.0, 34.0), [(33, 30.0)], ir(42, 45, 30.0, 12.0),
              ir(48, 52, 12.0, 58.0), ir(54, 58, 58.0, 10.0), [(63, 30.0)], ir(65, 70, 30.0, 62.0))

# El sello, en el tablero.
_ALTO = (PAPEL[0], PAPEL[1], 1.02)
_GOLPE = (PAPEL[0], PAPEL[1], 0.075)
GOLPEA = camino([(1, SELLO)], ir(33, 37, SELLO, _ALTO), [(38, suma(_ALTO, (0, 0, 0.07))), (39, (*_ALTO[:2], 0.6)),
                (40, _GOLPE), (41, _GOLPE)], dict(valores_lanza(41, 45, _GOLPE, SELLO, 0.75)).items(), [(63, SELLO)])
APLASTA = camino([(1, (1, 1, 1)), (33, (1, 1, 1)), (34, (1.06, 1.06, 0.88)), (35, (0.96, 0.96, 1.08)), (37, (1, 1, 1)),
                  (39, (0.95, 0.95, 1.1)), (40, (1.12, 1.12, 0.76)), (41, (1.04, 1.04, 0.92)), (42, (0.97, 0.97, 1.06)),
                  (43, (1, 1, 1)), (45, (1.05, 1.05, 0.9)), (46, (1, 1, 1))])
INCLINA = camino([(1, 0.0)], ir(33, 35, 0.0, 14.0), ir(35, 38, 14.0, -8.0), [(39, 0.0)])
HUNDE = camino([(1, 0.0), (40, -0.04), (41, -0.02), (42, 0.02), (43, 0.0), (57, -0.03), (58, 0.0)])

# La hoja vieja: se arruga, salta y cae en la papelera.
ARRUGA = camino([(1, (1, 1, 1)), (46, (0.86, 0.94, 3.0)), (47, (0.62, 0.7, 7.0)), (48, (0.42, 0.42, 10.0)),
                 (63, (1, 1, 1))])
_BOLA = del_pupitre(suma(PAPEL, (0, 0, 0.22)), 48)
_CESTO = (*PAPELERA, S + BOCA + 0.12)
BOLA = dict(valores_lanza(48, 52, _BOLA, _CESTO, 0.95))
TAMBALEA = camino([(1, 0.0)], valores_sacude(52, 57, 13.0))
LIMPIA = camino([(1, 1.45)], [(54, 1.45), (55, 1.2), (56, 0.7), (57, 0.0), (63, 0.0)])
LADEA = camino([(1, 0.0)], [(54, 16.0), (55, 11.0), (56, 4.0), (57, 0.0)])
UNE = camino([(1, 0.02), (55, 0.02), (56, 0.3), (57, 0.62), (58, 0.94), (59, 1.0)])


def en_union(t, f):
    """La cinta que va de la página a la hoja limpia, hasta donde ha llegado."""
    a, d = del_libro((0.6, -0.12, 0.95), f), del_pupitre((PAPEL[0] - 0.1, 0.42, 0.075), f)
    return cubica(a, suma(a, (0.35, -0.5, 0.75)), suma(d, (0.0, 0.1, 0.85)), d, t * UNE(f))


# El plano: sube del libro plegado y abre sus dos hojas. Después, las fichas, en coordenadas del plano.
CRECE = camino([(1, 0.0)], valores_gesto(68, 73, 0.0, 1.0, 0, 0.07))
ABRE = camino([(1, 172.0)], valores_gesto(69, 73, 172.0, 0.0, 0, 0.05))
VIBRA = camino([(1, 0.0)], valores_sacude(85, 89, 5.0))
_PLEGADO = coloca((0, -0.3, 0.45), APOYO, VUELCO)


def parcela(columna, fila):
    return (columna - 1) * PANEL, -0.09, PANEL_H * (0.74 if fila else 0.26)


def baja(inicio, toca, sitio, dx=0.0):
    """La ficha llega de delante y de lo alto, y acelera hasta la parcela."""
    lejos = suma(sitio, (dx, -0.75, 0.08))
    n = toca - inicio
    return [(inicio + i, mezcla(lejos, sitio, (i / n) ** 1.7)) for i in range(n + 1)]


DESTINOS = ((0, 1), (1, 1), (2, 1), (0, 0))
VUELOS = [(FICHAS[i], 74 + i, camino([(1, parcela(*d))], baja(74 + i, 77 + i, parcela(*d))))
          for i, d in enumerate(DESTINOS)]
_MISMA, _LIBRE = parcela(1, 0), parcela(2, 0)
_CHOCA = suma(_MISMA, (0.06, -0.12, 0.08))
VUELOS.append((VIOLETA, 81, camino([(1, _MISMA)], baja(81, 84, _MISMA, -0.35))))
VUELOS.append((VIOLETA, 82, camino(
    [(1, _LIBRE)], baja(82, 85, _CHOCA, 0.45), [(86, mezcla(_CHOCA, _LIBRE, 0.3)[:1] + (-0.62, 0.62)),
    (87, mezcla(_CHOCA, _LIBRE, 0.75)[:1] + (-0.55, 0.6)), (88, _LIBRE)])))
BLANDA = {f: k for f, k in ((0, (1.12, 0.7, 1.12)), (1, (0.95, 1.15, 0.95)), (2, (1, 1, 1)))}


def del_plano(p, f):
    return del_atril(coloca(p, PLANO_EN, PLANO_G), f)


def puntos():
    """Las anclas calculadas desde la geometría; ANCHORS es su copia literal."""
    escena = dict(
        libro=del_libro((-0.6, -0.16, 1.0), 13),
        parrafo=del_libro((PARRAFO[0], PARRAFO[1] - 0.6, PARRAFO[2]), 32),
        informe=del_pupitre((PAPEL[0] - 0.34, 0.5, 0.08), 33),
        sello=del_pupitre(suma(SELLO, (0, 0, 0.72)), 33),
        articulo=del_libro((0.75, CINTA_Y - 0.02, CINTA_Z - CODO_CINTA * PASO), 22),
        derogada=del_pupitre(suma(PAPEL, (0, 0, 0.05)), 45),
        plan=del_plano(suma(_MISMA, (0, -0.06, 0)), 80),
        foco=(-0.05, -0.2, 1.3),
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


def renglones(par, x, y, zs, largos, color=RENGLON, alto=0.035, fondo=0.012):
    """Renglones de una página que mira a -y, alineados por la izquierda en `x`."""
    for z, w in zip(zs, largos):
        box(par, (x + w / 2, y, z), (w, fondo, alto), color, 0.004)


# El libro y su atril ---------------------------------------------------------------------------------


def hacer_atril(a):
    """Pie de roble con cuatro garras, columna torneada, tabla inclinada y repisa con canto de latón."""
    for i in range(4):
        q = i * pi / 2 + pi / 4
        box(a, (0.24 * cos(q), 0.12 + 0.24 * sin(q), 0.06), (0.56, 0.13, 0.12), ROBLE_2, 0.03, (0, 0, q))
    cyl(a, (0, 0.12, 0.42), 0.1, 0.74, ROBLE, 0.02, n=32, top=0.075)
    for z, r in ((0.15, 0.15), (0.45, 0.115), (0.72, 0.12)):
        cyl(a, (0, 0.12, z), r, 0.05, brass() if z == 0.45 else ROBLE_3, 0.015, n=32)
    t = group("Tabla", a, APOYO, (deg(VUELCO), 0, 0))
    box(t, (0, 0.12, 0.72), (2.06, 0.08, 1.36), ROBLE, 0.025)
    box(t, (0, 0.165, 0.72), (0.2, 0.05, 1.2), ROBLE_3, 0.012)
    box(t, (0, -0.04, -0.045), (2.16, 0.3, 0.07), ROBLE_2, 0.02)
    box(t, (0, -0.195, -0.02), (2.16, 0.03, 0.09), brass(), 0.01)
    for s in (-1, 1):
        ball(t, (s * 1.08, -0.195, -0.02), 0.055, brass(), n=20)
    return t


def cantoneras(par, x0, x1, y):
    """Cantos dorados en las cuatro esquinas de una tapa y un filete por dentro."""
    for x in (x0, x1):
        for z in (0.07, ALTO - 0.07):
            box(par, (x, y, z), (0.17, 0.075, 0.17), brass(), 0.012)


def hacer_libro(tabla):
    """El libro: contratapa y bloque a la derecha, tapa y bloque a la izquierda, y tres hojas que pasan.
    Devuelve el grupo del libro."""
    g = group("Libro", tabla)
    graba(g, "location", lambda f: (LOMO(f), 0, SALTA(f)))
    box(g, (ANCHO / 2, 0.025, ALTO / 2), (ANCHO, 0.05, ALTO), AZUL, 0.015)
    cantoneras(g, 0.06, ANCHO - 0.07, 0.025)
    box(g, (0.575, -0.048, ALTO / 2), (1.13, 0.094, ALTO - 0.08), PAGINA_2, 0.012)
    box(g, (0.57, -0.093, ALTO / 2), (1.12, 0.008, ALTO - 0.09), PAGINA, 0.003)
    cyl(g, (0, 0.0, ALTO / 2), 0.06, ALTO - 0.01, AZUL_2, 0.01, n=24)
    box(g, (0.44, -0.099, 1.3), (0.56, 0.012, 0.07), brass(), 0.004)
    renglones(g, 0.19, -0.099, (1.17, 1.09, 1.01), (0.86, 0.8, 0.86))
    renglones(g, 0.19, -0.099, (0.2, 0.12), (0.86, 0.5))
    box(g, (PARRAFO[0], -0.098, PARRAFO[2]), (0.92, 0.008, 0.5), VIEJA_2, 0.003)  # el hueco que deja el párrafo
    # La tapa delantera, con su medallón liso, y el bloque de la izquierda.
    t = group("Tapa", g, (0, BISAGRA, 0))
    graba(t, "rotation_euler", lambda f: (0, 0, deg(TAPA(f))))
    box(t, (-ANCHO / 2, 0.155, ALTO / 2), (ANCHO, 0.05, ALTO), AZUL, 0.015)
    cantoneras(t, -0.06, -ANCHO + 0.07, 0.155)
    for z in (0.2, ALTO - 0.2):
        box(t, (-ANCHO / 2, 0.183, z), (0.72, 0.014, 0.03), brass(), 0.004)
    cyl(t, (-ANCHO / 2, 0.185, ALTO / 2), 0.25, 0.022, brass(), 0.006, FRONT, n=48)
    cyl(t, (-ANCHO / 2, 0.195, ALTO / 2), 0.19, 0.022, AZUL_2, 0.006, FRONT, n=48)
    for q in (0, 45, 90, 135):
        box(t, (-ANCHO / 2, 0.206, ALTO / 2), (0.28, 0.014, 0.045), brass(), 0.004, (0, deg(q), 0))
    box(t, (-0.575, 0.082, ALTO / 2), (1.13, 0.09, ALTO - 0.08), PAGINA_2, 0.012)
    for i in range(3):
        h = group("Hoja", g, (0, BISAGRA, 0))
        graba(h, "rotation_euler", lambda f, i=i: (0, 0, deg(PASA[i](f))))
        y = 0.022 - 0.02 * i
        fuera = group("Media hoja", h, (-0.56, y, 0))
        graba(fuera, "rotation_euler", lambda f, i=i: (0, 0, deg(dobla(i, f))))
        for par, x, yy in ((h, -0.285, y), (fuera, -0.28, 0)):
            box(par, (x, yy, ALTO / 2), (0.57, 0.009, ALTO - 0.1), PAGINA, 0.003)
            renglones(par, x - 0.21, yy, (1.2, 0.98, 0.76, 0.54, 0.32), (0.44, 0.44, 0.38, 0.44, 0.4), fondo=0.017)
    return g


def hacer_cinta(libro):
    """La cinta cian que subraya: eslabones planos y una punta en pico."""
    ve = group("Cinta a la vista", libro)
    for i in range(ESLABONES):
        e = group("Eslabón", ve)
        box(e, Z, (1.0, 0.016, 0.17), lit(CIAN, 0.35), 0.003)
        graba(e, "location", lambda f, i=i: eslabon(i, f)[0])
        graba(e, "rotation_euler", lambda f, i=i: (0, deg(-eslabon(i, f)[1]), 0))
        graba(e, "scale", lambda f, i=i: (eslabon(i, f)[2] + 0.03, 1, 1))
    p = group("Punta", ve)
    cyl(p, Z, 0.1, 0.022, brass(), 0.004, FRONT, n=3)
    n = ESLABONES - 1

    def punta(f):
        c, a, largo = eslabon(n, f)
        return c[0] + cos(deg(a)) * (largo / 2 + 0.05), c[1], c[2] + sin(deg(a)) * (largo / 2 + 0.05)
    graba(p, "location", punta)
    graba(p, "rotation_euler", lambda f: (0, deg(-eslabon(n, f)[1]), 0))
    visible(ve, (14, 32))


def hacer_parrafo(libro):
    """El párrafo en relieve: en `articulo` se adelanta de la página como un bloque."""
    g = group("Párrafo", libro)
    graba(g, "location", lambda f: suma(PARRAFO, (0, -0.55 * SALE_PARRAFO(f), 0.02 * SALE_PARRAFO(f))))

    def talla(f):
        k = SALE_PARRAFO(f)
        return 1 + 0.2 * k, 1 + 8 * max(0, k), 1 + 0.2 * k
    graba(g, "scale", talla)
    box(g, (0, 0, 0), (0.9, 0.016, 0.48), PORCELANA, 0.006)
    box(g, (0, 0.001, 0), (0.94, 0.012, 0.52), lit(CIAN, 0.4), 0.005)
    renglones(g, -0.38, -0.008, (0.15, 0.05, -0.05, -0.15), (0.76, 0.7, 0.76, 0.46), CARA, 0.045, 0.005)


# El pupitre, el informe y el sello -------------------------------------------------------------------


def hacer_pupitre(m):
    """Mesita de roble con tablero inclinado y cajón. Devuelve el tablero, que se hunde con el golpe."""
    for sx in (-1, 1):
        box(m, (sx * 0.82, 0.0, 0.05), (0.12, 0.9, 0.1), ROBLE_3, 0.02)
        box(m, (sx * 0.82, 0.06, 0.33), (0.1, 0.16, 0.6), ROBLE_2, 0.02)
    box(m, (0, 0.05, 0.4), (1.6, 0.4, 0.26), ROBLE, 0.02)
    box(m, (0, -0.155, 0.4), (0.8, 0.03, 0.18), ROBLE_2, 0.012)
    ball(m, (0, -0.19, 0.4), 0.04, brass(), n=16)
    t = group("Tablero", m, TABLERO, (deg(PENDIENTE), 0, 0))
    graba(t, "location", lambda f: suma(TABLERO, (0, 0, HUNDE(f))))
    box(t, (0, 0, 0), (2.0, 1.34, 0.08), ROBLE, 0.025)
    box(t, (0, 0, 0.032), (1.9, 1.24, 0.03), "#2f5d50", 0.01)
    box(t, (0, -0.66, 0.05), (2.0, 0.05, 0.1), ROBLE_2, 0.014)
    box(t, (0, 0.66, 0.03), (2.0, 0.05, 0.07), brass(), 0.012)
    return t


def papel(par, color, linea, x0=-0.38):
    """Hoja tumbada con su cabecera y sus renglones."""
    box(par, Z, (0.96, 1.16, 0.014), color, 0.004)
    box(par, (x0 + 0.2, 0.44, 0.009), (0.4, 0.07, 0.012), linea, 0.003)
    for i, w in enumerate((0.76, 0.7, 0.76, 0.62, 0.76, 0.5)):
        box(par, (x0 + w / 2, 0.28 - i * 0.13, 0.009), (w, 0.036, 0.012), linea, 0.003)


def hacer_informe(t):
    """El informe viejo, tres hojas amarillentas con una grapa, su aspa coral y la hoja limpia."""
    ve = group("Informe a la vista", t, PAPEL)
    g = group("Informe", ve)
    graba(g, "scale", ARRUGA)
    for i, giro in enumerate((-6, 4)):
        box(g, (0.02 - 0.03 * i, -0.01, -0.02 + 0.007 * i), (0.96, 1.16, 0.008), (VIEJA_3, VIEJA_2)[i], 0.003,
            (0, 0, deg(giro)))
    papel(g, VIEJA, VIEJA_3)
    box(g, (-0.4, 0.52, 0.012), (0.12, 0.025, 0.014), PORCELANA, 0.004, (0, 0, deg(40)))
    aspa = group("Aspa", g, (0, 0, 0.022))
    for q in (45, -45):
        box(aspa, Z, (1.0, 0.17, 0.016), lit(coral, 0.6), 0.005, (0, 0, deg(q)))
    visible(aspa, (40, 62))
    visible(ve, (1, 48))
    ve = group("Hoja limpia a la vista", t)
    g = group("Hoja limpia", ve)
    graba(g, "location", lambda f: suma(PAPEL, (0, 0, LIMPIA(f))))
    graba(g, "rotation_euler", lambda f: (0, deg(LADEA(f)), 0))
    papel(g, "#ffffff", CIAN)
    visible(ve, (54, FIN))


def hacer_sello(t):
    """Sello de caucho gigante: suela negra, caja de roble con canto de latón y mango torneado."""
    g = group("Sello", t)
    graba(g, "location", GOLPEA)
    graba(g, "rotation_euler", lambda f: (0, deg(INCLINA(f)), 0))
    graba(g, "scale", APLASTA)
    box(g, (0, 0, 0.03), (0.56, 0.5, 0.06), CAUCHO, 0.012)
    box(g, (0, 0, 0.13), (0.6, 0.54, 0.15), ROBLE_3, 0.03)
    box(g, (0, 0, 0.075), (0.615, 0.555, 0.03), brass(), 0.008)
    cyl(g, (0, 0, 0.23), 0.17, 0.06, brass(), 0.014, n=36)
    cyl(g, (0, 0, 0.42), 0.09, 0.36, GRANATE, 0.02, n=32, top=0.11)
    ball(g, (0, 0, 0.64), (0.19, 0.19, 0.16), GRANATE, n=32)
    cyl(g, (0, 0, 0.57), 0.125, 0.035, brass(), 0.01, n=32)


def anima_bola(escena):
    """La hoja arrugada, que salta a la papelera."""
    ve = group("Bola a la vista", escena)
    g = group("Bola de papel", ve)
    graba(g, "location", lambda f: BOLA[min(52, max(48, f))])
    giro = camino([(1, 0.0)], [(48 + i, 90.0 * i) for i in range(5)])
    graba(g, "rotation_euler", lambda f: (deg(giro(f) * 0.6), deg(-giro(f)), 0))
    ball(g, Z, 0.27, VIEJA_2, n=10)
    for i, (rx, ry) in enumerate(((20, 30), (70, 10), (120, 50))):
        box(g, Z, (0.44, 0.4, 0.42), VIEJA if i % 2 else VIEJA_2, 0.03, (deg(rx), deg(ry), deg(35 * i)))
    for q in (30, 100):
        box(g, Z, (0.52, 0.12, 0.38), lit(coral, 0.6), 0.02, (deg(q), deg(20), deg(q)))
    visible(ve, (49, 62))


def hacer_cable(par, n, punto, dims, color):
    """Cinta flexible de `n` eslabones; `punto(t, f)` da la curva en cada pose."""
    for i in range(n):
        g = group("Eslabón", par)
        box(g, (0, 0, -0.5), (*dims, 1.0), color, 0.003)

        def tramo(f, i=i):
            return punto(i / n, f), punto((i + 1) / n, f)

        def vector(f, tramo=tramo):
            return tuple(q - p for p, q in zip(*tramo(f)))
        graba(g, "location", lambda f, tramo=tramo: tramo(f)[0])
        graba(g, "rotation_euler", lambda f, vector=vector: apunta(vector(f)))
        graba(g, "scale", lambda f, vector=vector: (1, 1, hypot(*vector(f)) * 1.1))


# El plano y sus fichas -------------------------------------------------------------------------------


def hacer_plano(atril):
    """Tres hojas con dos parcelas cada una; las de los lados se abren sobre sus bisagras."""
    ve = group("Plano a la vista", atril)
    g = group("Plano", ve)
    graba(g, "location", lambda f: mezcla(_PLEGADO, PLANO_EN, CRECE(f)))
    graba(g, "rotation_euler", lambda f: (deg(PLANO_G), deg(VIBRA(f)), 0))
    graba(g, "scale", lambda f: (0.12 + 0.88 * CRECE(f),) * 3)
    for c in range(3):
        if c == 1:
            p, x = g, 0.0
        else:
            s = c - 1
            p, x = group("Bisagra", g, (s * PANEL / 2, 0, 0)), s * PANEL / 2
            graba(p, "rotation_euler", lambda f, s=s: (0, 0, deg(-s * ABRE(f))))
        box(p, (x, 0, PANEL_H / 2), (PANEL - 0.012, 0.045, PANEL_H), PLANO_2, 0.012)
        for fila in (0, 1):
            z = PANEL_H * (0.74 if fila else 0.26)
            box(p, (x, -0.02, z), (PANEL - 0.09, 0.02, PANEL_H / 2 - 0.09), PLANO, 0.006)
            ring(p, (x, -0.032, z), 0.21, 0.012, PLANO_2, rot=FRONT)
        for z in (0.0, PANEL_H):
            box(p, (x, 0, z), (PANEL, 0.07, 0.04), brass(), 0.01)
    # La varilla de latón que lo sostiene desde el lomo.
    cyl(g, (0, 0.06, -0.26), 0.028, 0.62, brass(), 0.006, n=16)
    visible(ve, (69, FIN))
    for color, inicio, vuelo in VUELOS:
        toca = [f for f in range(inicio, FIN) if vuelo(f) == vuelo(FIN) and vuelo(f - 1) != vuelo(FIN)][0]
        v = group("Ficha a la vista", g)
        k = group("Ficha", v)
        graba(k, "location", vuelo)
        graba(k, "scale", lambda f, toca=toca: BLANDA.get(f - toca, (1, 1, 1)))
        cyl(k, Z, 0.25, 0.1, color, 0.025, FRONT, n=40)
        ring(k, (0, -0.05, 0), 0.2, 0.014, PORCELANA, rot=FRONT)
        # Una casita lisa: cada ficha es una administración.
        box(k, (0, -0.06, -0.04), (0.17, 0.05, 0.13), PORCELANA, 0.012)
        cyl(k, (0, -0.06, 0.055), 0.12, 0.05, PORCELANA, 0.008, FRONT, n=3)
        visible(v, (inicio, FIN))


# Lámpara, cortina y vida -----------------------------------------------------------------------------


def hacer_lampara(escena):
    """Lámpara de lectura de pie, con el brazo articulado y pantalla de latón."""
    l = group("Lámpara", escena, (*LAMPARA, S))
    cyl(l, (0, 0, 0.04), 0.25, 0.08, CARA, 0.025, n=40)
    cyl(l, (0, 0, CODO / 2), 0.035, CODO, brass(), 0.008, n=20)
    ball(l, (0, 0, CODO), 0.075, CARA, n=24)
    b = group("Brazo", l, (0, -0.02, CODO))
    graba(b, "rotation_euler", lambda f: (0, deg(-AGACHA(f)), 0))
    cyl(b, (BRAZO / 2, 0, 0), 0.03, BRAZO, brass(), 0.006, (0, pi / 2, 0), n=20)
    c = group("Pantalla", b, (BRAZO, 0, 0))
    # Endereza la pantalla y la vuelca hacia lo que mira.
    graba(c, "rotation_euler", lambda f: (deg(-14), deg(AGACHA(f) + MIRA(f)), 0))
    ball(c, Z, 0.07, CARA, n=20)
    cyl(c, (0, 0, -0.14), 0.29, 0.28, AZUL, 0.02, n=48, top=0.1)
    cyl(c, (0, 0, -0.275), 0.3, 0.035, brass(), 0.01, n=48)
    ball(c, (0, 0, -0.27), (0.17, 0.17, 0.1), lit("#ffe6a8", 1.6), n=28)


def hacer_cortina(escena):
    """Cortina granate en pliegues, con barra de latón y dos alzapaños."""
    n = 17
    for i in range(n):
        x = -1.84 + i * 3.68 / (n - 1)
        r = 0.135 if i % 2 else 0.115
        cyl(escena, (x, 1.72 - (0.06 if i % 2 else 0), S + 1.42), r, 2.84, GRANATE if i % 2 else GRANATE_2, 0.02, n=24)
    cyl(escena, (0, 1.68, S + 2.87), 0.04, 3.96, brass(), 0.01, (0, pi / 2, 0), n=24)
    for s in (-1, 1):
        ball(escena, (s * 1.99, 1.68, S + 2.87), 0.085, brass(), n=24)
    box(escena, (0, 1.6, S + 0.03), (3.9, 0.4, 0.06), GRANATE_2, 0.02)


def hacer_papelera(escena):
    g = group("Papelera", escena, (*PAPELERA, S))
    graba(g, "rotation_euler", lambda f: (0, deg(TAMBALEA(f)), 0))
    cyl(g, (0, 0, BOCA / 2), 0.27, BOCA, NIEBLA, 0.02, n=40, top=0.35)
    for z, r in ((0.08, 0.287), (BOCA - 0.01, 0.35)):
        ring(g, (0, 0, z), r, 0.022, brass())
    cyl(g, (0, 0, BOCA + 0.002), 0.32, 0.01, CARA, 0.002, n=40)


def hacer_vida(escena):
    """Planta, taburete con libros y una taza."""
    m = group("Planta", escena, (-2.2, -0.42, S))
    cyl(m, (0, 0, 0.15), 0.14, 0.3, BARRO, 0.025, n=32, top=0.19)
    ring(m, (0, 0, 0.29), 0.19, 0.02, BARRO)
    mata = group("Mata", m, (0, 0, 0.3))
    mece = camino([(1, 0.0)], valores_sacude(7, 13, 7.0), valores_sacude(40, 45, 7.0), valores_sacude(68, 74, 7.0))
    graba(mata, "rotation_euler", lambda f: (0, deg(mece(f)), 0))
    ramas = (10, 6, 0.66), (90, 22, 0.5), (165, 20, 0.56), (240, 24, 0.44), (310, 22, 0.52)
    for i, (giro, incl, alto) in enumerate(ramas):
        r = group("Rama", mata, Z, (0, deg(incl), deg(giro)))
        cyl(r, (0, 0, alto * 0.45), 0.012, alto * 0.9, HOJA, 0.003, n=10)
        ball(r, (0, 0, alto), (0.035, 0.1, 0.17), HOJA if i % 2 else HOJA_2, n=16)
    b = group("Taburete", escena, (2.08, 0.5, S))
    cyl(b, (0, 0, 0.6), 0.27, 0.06, ROBLE, 0.018, n=36)
    for q in (0.5, 2.6, 4.7):
        cyl(b, (0.17 * cos(q), 0.17 * sin(q), 0.29), 0.028, 0.58, ROBLE_3, 0.006, n=14)
    for i, (color, giro) in enumerate(((AZUL_2, 8), (GRANATE, -10), ("#5f8069", 4))):
        box(b, (0, 0, 0.68 + i * 0.095), (0.4, 0.3, 0.085), color, 0.012, (0, 0, deg(giro)))
    cyl(b, (-0.02, -0.02, 0.98), 0.075, 0.15, PORCELANA, 0.018, n=28, top=0.09)
    ring(b, (0.1, -0.02, 0.98), 0.045, 0.014, PORCELANA, rot=FRONT)


def build(parent, cfg):
    base(parent, RADIO, accent=gold)
    escena = group("Escena", parent, Z, (0, 0, deg(ESC)))
    cyl(escena, (0, 0, S - 0.006), RADIO - 0.12, 0.014, TARIMA, 0.004, n=112)
    for i in range(6):  # juntas de la tarima
        y = -2.0 + i * 0.7
        box(escena, (0, y, S + 0.002), (2 * ((RADIO - 0.16) ** 2 - y ** 2) ** 0.5, 0.016, 0.004), TARIMA_2, 0.001)
    hacer_cortina(escena)
    atril = group("Atril", escena)
    graba(atril, "location", lambda f: atril_en(f)[0])
    graba(atril, "scale", lambda f: (atril_en(f)[1],) * 3)
    libro = hacer_libro(hacer_atril(atril))
    hacer_cinta(libro)
    hacer_parrafo(libro)
    hacer_plano(atril)
    pupitre = group("Pupitre", escena)
    graba(pupitre, "location", lambda f: mesa_en(f)[0])
    graba(pupitre, "scale", lambda f: (mesa_en(f)[1],) * 3)
    tablero = hacer_pupitre(pupitre)
    hacer_informe(tablero)
    hacer_sello(tablero)
    hacer_papelera(escena)
    anima_bola(escena)
    ve = group("Unión a la vista", escena)
    hacer_cable(ve, 12, en_union, (0.13, 0.022), lit(co, 0.5))
    visible(ve, (56, 62))
    hacer_lampara(escena)
    hacer_vida(escena)
    return dict(ACCIONES)
