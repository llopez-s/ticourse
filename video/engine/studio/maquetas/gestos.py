"""Gestos con peso para las maquetas nuevas: preparación, gesto y asiento.

Se importan con `from maquetas.gestos import cae, gesto` (la forma que sigue `plates.model_sources`), así que un cambio
aquí solo rehace las maquetas que lo usan.

Cada gesto escribe una clave por pose entre `inicio` y `fin`: la interpolación de Blender no puede cambiarlo. Empieza
exactamente en `desde`, acaba exactamente en `hasta` y desde `fin` la pieza queda quieta. Con dos gestos seguidos sobre
el mismo campo, el segundo empieza en el valor y, como pronto, en la pose donde acabó el primero.

La matemática está en funciones puras (`valores_*`, `picos`, `golpe` y `cadena`), que se prueban sin Blender. Las que
escriben claves importan `props` al llamarlas.
"""

from math import cos, pi, sin

GIRO = "rotation_euler"
CAMPOS = ("location", GIRO, "scale")
# Parte del intervalo en la que acaban la preparación y el gesto, y en la que golpea una caída.
PREPARA, LLEGA, GOLPE = 0.24, 0.72, 0.6


def _tramo(nombre, inicio, fin, minimo):
    if type(inicio) is not int or type(fin) is not int:
        raise ValueError(f"Las poses de un gesto son números enteros · {nombre} · {inicio}-{fin}")
    if fin - inicio + 1 < minimo:
        raise ValueError(f"Gesto demasiado corto · {nombre} · {inicio}-{fin} · necesita {minimo} poses")
    return fin - inicio


def _iguales(nombre, desde, hasta):
    a, b = (len(v) if isinstance(v, (tuple, list)) else 0 for v in (desde, hasta))
    if a != b:
        raise ValueError(f"El gesto empieza y acaba con valores de distinta forma · {nombre}")


def _mezcla(a, b, t):
    """Los extremos se devuelven tal cual, sin pasar por la cuenta."""
    if t in (0, 1):
        return b if t else a
    if isinstance(a, (tuple, list)):
        return tuple(p + (q - p) * t for p, q in zip(a, b))
    return a + (b - a) * t


def suave(t):
    """Sale y llega parada."""
    return (1 - cos(pi * t)) / 2


# Matemática pura -------------------------------------------------------------------------------------


def cadena(n, inicio, cada):
    """Pose de arranque de `n` piezas, una detrás de otra cada `cada` poses."""
    if any(type(v) is not int for v in (n, inicio, cada)) or n < 1 or cada < 1:
        raise ValueError(f"Cadena inválida · {n} piezas cada {cada} poses desde la {inicio}")
    return [inicio + i * cada for i in range(n)]


def picos(inicio, fin, previo=0.08, pasa=0.06):
    """Poses en las que `gesto` más retrocede y más se pasa. Sirven para `EXTREMOS`."""
    n = _tramo("gesto", inicio, fin, 2 + bool(previo) + bool(pasa))
    atras = max(1, round(n * PREPARA)) if previo else 0
    pasado = min(n - 1, max(atras + 1, round(n * LLEGA))) if pasa else n
    return inicio + atras, inicio + pasado


def valores_gesto(inicio, fin, desde, hasta, previo=0.08, pasa=0.06):
    """[(pose, valor)]. `previo` y `pasa` son partes del recorrido; con 0, esa fase no existe."""
    if previo < 0 or pasa < 0:
        raise ValueError(f"`previo` y `pasa` no pueden ser negativos · {previo} · {pasa}")
    _iguales("gesto", desde, hasta)
    atras, pasado = picos(inicio, fin, previo, pasa)
    hitos = [(inicio, 0), (atras, -previo), (pasado, 1 + pasa), (fin, 1)]
    salida = []
    for f in range(inicio, fin + 1):
        for (f0, a), (f1, b) in zip(hitos, hitos[1:]):
            if f0 <= f <= f1 and f1 > f0:
                t = a + (b - a) * suave((f - f0) / (f1 - f0))
                break
        salida.append((f, _mezcla(desde, hasta, 0 if f == inicio else 1 if f == fin else t)))
    return salida


def golpe(inicio, fin):
    """Pose en la que `cae` toca el suelo: ahí reacciona lo que recibe el golpe."""
    return inicio + round(_tramo("cae", inicio, fin, 6) * GOLPE)


def valores_cae(inicio, fin, desde, hasta, aplasta=0.16):
    """([(pose, posición)], [(pose, (ancho, ancho, alto))]). Acelera hasta el golpe; después solo cambia la forma."""
    _iguales("cae", desde, hasta)
    toca = golpe(inicio, fin)
    sitios, formas = [], []
    for f in range(inicio, fin + 1):
        sitios.append((f, _mezcla(desde, hasta, min(1, (f - inicio) / (toca - inicio)) ** 2)))
        k = 0
        if toca <= f < fin:
            t = (f - toca) / (fin - toca)
            k = aplasta * cos(1.5 * pi * t) * (1 - t)
        formas.append((f, (1 + k / 2, 1 + k / 2, 1 - k)))
    return sitios, formas


def valores_lanza(inicio, fin, desde, hasta, altura):
    """[(pose, posición)]: avance constante y parábola, `altura` por encima de la recta a mitad de camino."""
    n = _tramo("lanza", inicio, fin, 3)
    if any(not isinstance(p, (tuple, list)) or len(p) != 3 for p in (desde, hasta)):
        raise ValueError("`lanza` va de un punto (x, y, z) a otro")
    salida = []
    for i in range(n + 1):
        x, y, z = _mezcla(desde, hasta, i / n)
        salida.append((inicio + i, (x, y, z if i in (0, n) else z + 4 * altura * (i / n) * (1 - i / n))))
    return salida


def valores_sacude(inicio, fin, grados):
    """[(pose, grados)] alrededor de cero. La sacudida mayor mide `grados` y la última pose es cero."""
    n = _tramo("sacude", inicio, fin, 5)
    vueltas = max(1, round(n / 5))
    onda = [0 if i in (0, n) else sin(2 * pi * vueltas * i / n) * (1 - i / n) ** 1.5 for i in range(n + 1)]
    mayor = max(abs(v) for v in onda)
    if isinstance(grados, (tuple, list)):
        return [(inicio + i, tuple(g * v / mayor for g in grados)) for i, v in enumerate(onda)]
    return [(inicio + i, grados * v / mayor) for i, v in enumerate(onda)]


# Claves de Blender -----------------------------------------------------------------------------------


def gesto(ob, campo, inicio, fin, desde, hasta, previo=0.08, pasa=0.06):
    """Retrocede un poco, va, se pasa y se asienta. `campo`: location, rotation_euler (radianes) o scale."""
    from props import key

    if campo not in CAMPOS:
        raise ValueError("Campo sin gesto · " + str(campo))
    if campo == "scale" and not any(isinstance(v, (tuple, list)) for v in (desde, hasta)):
        desde, hasta = (desde,) * 3, (hasta,) * 3
    if any(not isinstance(v, (tuple, list)) or len(v) != 3 for v in (desde, hasta)):
        raise ValueError(f"`{campo}` necesita tres valores")
    for f, v in valores_gesto(inicio, fin, desde, hasta, previo, pasa):
        key(ob, f, campo, v)
    return ob


def cae(ob, inicio, fin, desde, hasta):
    """Acelera, golpea, se aplasta un poco y se recompone. El origen de `ob` tiene que estar en su base.

    Con dos números, son alturas y la pieza baja en vertical. La pose del golpe es `golpe(inicio, fin)`."""
    from props import key

    if not any(isinstance(v, (tuple, list)) for v in (desde, hasta)):
        x, y, _ = ob.location
        desde, hasta = (x, y, desde), (x, y, hasta)
    talla = tuple(ob.scale)
    sitios, formas = valores_cae(inicio, fin, desde, hasta)
    for (f, p), (_, k) in zip(sitios, formas):
        key(ob, f, "location", p)
        key(ob, f, "scale", tuple(a * b for a, b in zip(talla, k)))
    return ob


def lanza(ob, inicio, fin, desde, hasta, altura):
    """Va de un punto a otro en arco. Llega con velocidad: que algo reaccione en `fin`."""
    from props import key

    for f, p in valores_lanza(inicio, fin, desde, hasta, altura):
        key(ob, f, "location", p)
    return ob


def sacude(ob, inicio, fin, grados):
    """Temblor que se apaga alrededor del giro que tiene `ob`. Un número gira en y (de lado); tres, en cada eje."""
    from props import key

    if not isinstance(grados, (tuple, list)):
        grados = (0, grados, 0)
    reposo = tuple(ob.rotation_euler)
    for f, v in valores_sacude(inicio, fin, grados):
        key(ob, f, GIRO, reposo if f in (inicio, fin) else tuple(r + g * pi / 180 for r, g in zip(reposo, v)))
    return ob
