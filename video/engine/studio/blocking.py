"""Bind artwork entrances and 3D key poses to the spoken words of a take."""

from cache import require

ENTRIES = {"top", "bottom", "line", "detail", "conversion", "step1", "step2"}


def bind(beat, resolve):
    data = dict(beat)
    starts = beat.get("sync", {})
    require(set(starts).issubset(ENTRIES), "Tipo de entrada de rótulo desconocido")
    if starts:
        data["starts"] = {name: resolve(word) for name, word in starts.items()}
    if "actionCues" in beat:
        require(beat.get("motion"), "Una marca de movimiento necesita su acción")
        data["poses"] = {int(pose): resolve(word) for pose, word in beat["actionCues"].items()}
    return data


def perform(data, first, last, start, cue):
    """Hold only complete poses. Never drop movement to make an action fit."""
    pose = data.get("firstPose", first)
    require(first <= pose <= last, "La pose inicial no pertenece a la acción")
    route = data.get("poses", {})
    require(all(pose <= k <= last for k in route), "Pose fuera de la acción")
    frames = [pose] * (cue - start)
    for i in range(pose, last + 1):
        if i in route:
            hold = route[i] - (start + len(frames))
            require(hold >= 0, "Falta tiempo entre dos acciones. Revisa las palabras de entrada.")
            frames.extend([frames[-1] if frames else pose] * hold)
        frames.append(i)
    return frames
