"""The synthetic voice of this job. scripts/lib/studio-voice.mjs chooses it and passes its folder in `tools`."""

from pathlib import Path

from cache import HERE, load, require

VOICES = load(HERE / "voces.json")["voices"]
NORTE = VOICES["norte"]["id"]


def voice_id(job):
    return Path(job.tools["profile"]).name


def voice_name(job):
    found = [v["name"] for v in VOICES.values() if v["id"] == voice_id(job)]
    require(found, "Voz sin registrar en voces.json · " + voice_id(job))
    return found[0]
