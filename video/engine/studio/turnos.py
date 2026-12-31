"""Share the machine between the voice and the 3D poses of one episode until both are done.

    python -X utf8 video/engine/studio/turnos.py <slug> [--voz-desde HH:MM] [--horas N]

They do not fit in memory together. Order: the key poses of every action first (they show a broken model
while it is cheap to fix), then the voice as soon as it fits, and the remaining poses whenever it does
not. It closes nothing that belongs to others. Each start and end is one line. Exit: 0, both finished;
75, out of time; any other, the phase that failed.
"""

import argparse
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAUSED = 75
VOICE = 3820  # MiB that a batch of four takes asks for, with its margin
FREED = 900  # MiB that the poses give back when they pause (measured: 900-1100)
MORE = 400  # extra MiB asked after each pause of the voice for lack of memory
BUSY = 75  # % of CPU used by other programs above which the voice crawls
STEP, STEADY = 15, 4  # seconds between looks, and how many in a row must agree: not a dip


class Turns:
    """What to run next. It keeps no process, so the tests can drive it."""

    def __init__(self, voice_from=None):
        self.voice_from, self.left, self.falls = voice_from, ["hitos", "voz", "pases"], 0
        self.retry = {}

    def fits(self, free, others, posing):
        """Room to spare for the voice, counting what our poses would give back."""
        return free + FREED * posing >= VOICE + MORE * min(self.falls, 3) and others <= BUSY

    def rested(self, phase, now):
        return phase in self.left and now >= self.retry.get(phase, now)

    def voice_allowed(self, now):
        late = self.voice_from is None or now >= self.voice_from
        return "hitos" not in self.left and late and self.rested("voz", now)

    def next(self, now, free, others, posing=False):
        """`others`: % of the CPU that programs outside this order are using."""
        if self.voice_allowed(now) and self.fits(free, others, posing):
            return "voz"
        phase = "hitos" if "hitos" in self.left else "pases"
        return phase if self.rested(phase, now) else None

    def ended(self, phase, code, now):
        if code == 0:
            self.left.remove(phase)
        elif phase == "voz":
            # Each fall throws away the batch in progress: wait longer before the next try.
            self.falls += 1
            self.retry[phase] = now + timedelta(minutes=min(60, 10 * 2 ** (self.falls - 1)))
        else:
            self.retry[phase] = now + timedelta(minutes=1)


def say(*words):
    print(time.strftime("%H:%M:%S"), *words, flush=True)


def clock(text, now):
    """Next time the clock shows HH:MM. Up to six hours ago counts as already reached."""
    hour, minute = map(int, text.split(":"))
    at = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    return at + timedelta(days=1) if now - at > timedelta(hours=6) else at


class Phase:
    COMMAND = {"hitos": ["pases", "--hitos"], "pases": ["pases"], "voz": ["subtitulos"]}

    def __init__(self, slug, name):
        self.slug, self.name = slug, name
        # `reanudar <fase>` also starts a phase, and lifts the pause that the other one left.
        self.log = open(HERE.parents[1] / slug / "out" / f"turnos-{name}.log", "ab")
        self.run = self.order("reanudar", *self.COMMAND[name], wait=False)

    def order(self, *words, wait=True):
        cmd = ["node", "video/engine/scripts/blender.mjs", "--video", self.slug, *words, "--episodio"]
        run = subprocess.Popen(cmd, cwd=ROOT, stdout=self.log, stderr=subprocess.STDOUT)
        return run.wait() if wait else run

    def pause(self):
        """Ask until it stops: while an order is still getting ready there is nothing to pause."""
        while self.run.poll() is None:
            self.order("pausa")
            try:
                self.run.wait(60)
            except subprocess.TimeoutExpired:
                pass
        return self.run.returncode

    def seconds(self):
        """CPU time of this phase and everything it started."""
        import psutil

        total = 0
        try:
            tree = [psutil.Process(self.run.pid)]
            tree += tree[0].children(recursive=True)
        except psutil.Error:
            return 0
        for process in tree:
            try:
                total += sum(process.cpu_times()[:2])
            except psutil.Error:
                pass
        return total


def main():
    sys.path.append(str(HERE.parent / ".cache/studio"))
    import psutil

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slug")
    parser.add_argument("--voz-desde", metavar="HH:MM")
    parser.add_argument("--horas", type=float, default=16)
    opt = parser.parse_args()
    now = datetime.now()
    turns = Turns(clock(opt.voz_desde, now) if opt.voz_desde else None)
    end, current, steady = now + timedelta(hours=opt.horas), None, 0
    while turns.left and datetime.now() < end:
        before = current.seconds() if current else 0
        cpu = psutil.cpu_percent(interval=STEP)
        own = max(0, current.seconds() - before) * 100 / STEP / psutil.cpu_count() if current else 0
        free, now = psutil.virtual_memory().available / 2**20, datetime.now()
        code = current.run.poll() if current else None
        if code is None and current and current.name == "voz":
            continue
        if code is None:
            wanted = turns.next(now, free, cpu - own, posing=bool(current))
            steady = steady + 1 if wanted == "voz" else 0
            if wanted == "voz" and steady < STEADY or current and wanted != "voz":
                continue
            if current:
                say("cabe la voz: pauso", current.name)
                code = current.pause()
        if current:
            say(current.name, {0: "terminado", PAUSED: "en pausa"}.get(code, f"error {code}"))
            if current.name == "voz" and code == 0:
                say("tomas por escuchar ·", HERE.parents[1] / opt.slug / "out/estudio/episodio/dudas/index.html")
            turns.ended(current.name, code, now)
            current = None
            if code not in (0, PAUSED):
                return code
        elif wanted:
            current, steady = Phase(opt.slug, wanted), 0
            say(wanted, "en marcha ·", int(free), "MiB libres")
    if current:
        current.pause()
    return PAUSED if turns.left else 0


if __name__ == "__main__":
    sys.exit(main())
