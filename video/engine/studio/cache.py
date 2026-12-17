"""Content-addressed files. The receipt is always the last atomic write."""

import hashlib
import shutil
import json
import os
import re
import time
import uuid
from pathlib import Path

FORMAT = 1
HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    with open(path, "rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def key(data):
    raw = json.dumps(data, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text("utf-8-sig"))


def replace(src, dest):
    for delay in (0.05, 0.2, 0.5, 1):
        try:
            os.replace(src, dest)
            return
        except PermissionError:
            time.sleep(delay)
    os.replace(src, dest)


def atomic(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name("." + path.name + "." + uuid.uuid4().hex[:8])
    with tmp.open("x", encoding="utf-8", newline="\n") as f:
        f.write(
            data
            if isinstance(data, str)
            else json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        )
        f.flush()
        os.fsync(f.fileno())
    replace(tmp, path)


def verify(path, receipt):
    try:
        return (
            isinstance(receipt, dict)
            and not path.is_symlink()
            and path.is_file()
            and path.stat().st_size == receipt["size"] > 0
            and sha(path) == receipt["sha256"]
        )
    except (OSError, KeyError, TypeError):
        return False


class Cache:
    """One writer under heavy-lock. No success record for unfinished or failed jobs."""

    def __init__(self, base, event=None, *, reuse=None):
        self.base = Path(base)
        self.root = self.base.resolve()
        self.reuse = Path(reuse) if reuse else None
        self.event = event or (lambda **_: None)
        self.hits = self.misses = 0
        self.bytes = 0
        self.digests = {}

    @staticmethod
    def stamp(path):
        p = Path(path)
        st = p.stat()
        return (p, st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)

    def digest(self, path):
        ident = self.stamp(path)
        if ident not in self.digests:
            self.digests[ident] = sha(path)
        return self.digests[ident]

    def install(self, source, dest):
        """Reuse only a digest read in this locked job. Always recheck the delivery."""
        digest = self.digest(source)
        publish(source, dest, expected=digest)
        self.digests[self.stamp(dest)] = digest

    def absorb(self, other):
        self.hits += other.hits
        self.misses += other.misses
        self.bytes += other.bytes

    def version(self, *files):
        return key([(name, self.digest(HERE / name)) for name in files])

    def artifact(self, name, suffix, inputs, *, ready=None):
        require(re.fullmatch(r"[a-zA-Z0-9._-]{1,100}", name) and not name.startswith("."), "Nombre inválido")
        require(re.fullmatch(r"\.[a-z0-9]+", suffix), "Extensión inválida")
        signature = key([FORMAT, name, inputs])
        path = self.base / name / (signature[:32] + suffix)
        item = Artifact(self, name, path, signature, ready)
        if not item.valid and self.reuse:
            # Import only content produced with the same code, inputs and renderer.
            # Existing local caches remain intact when moving to the shared artwork store.
            source = self.reuse / name / path.name
            if source.is_file():
                old = Artifact(Cache(self.reuse), name, source, signature, ready)
                if old.valid:
                    publish(source, item.file)
                    atomic(item.meta, old.receipt)
                    self.misses -= 1
                    self.bytes += old.receipt["size"]
                    item = Artifact(self, name, path, signature, ready)
        return item


class Artifact:
    def __init__(self, store, name, path, signature, ready=None):
        self.cache, self.name, self.file, self.key = store, name, path, signature
        self.meta = path.with_suffix(path.suffix + ".ok")
        self.temp = path.with_name(path.stem + "." + uuid.uuid4().hex[:8] + ".part" + path.suffix)
        self.valid = False
        self.begin = time.monotonic()
        require(path.parent.resolve().is_relative_to(store.root), "Directorio de caché externo")
        try:
            receipt = load(self.meta)
            self.valid = (
                receipt.get("format") == FORMAT
                and receipt.get("key") == signature
                and receipt["detailsHash"] == key({k: v for k, v in receipt.items() if k != "detailsHash"})
                and verify(path, receipt)
                and (ready is None or ready(path))
            )
        except (ValueError, OSError, AttributeError, TypeError, KeyError):
            pass
        if self.valid:
            # verify() has just hashed the file, including on a second lookup in the same job.
            self.cache.digests[self.cache.stamp(path)] = receipt["sha256"]
            self.receipt = receipt
            self.cache.hits += 1
            self.cache.event(task=name, cached=True, bytes=receipt["size"])
        else:
            self.file.parent.mkdir(parents=True, exist_ok=True)
            self.cache.misses += 1

    def commit(self, validate=None, **details):
        require(
            not self.valid and self.temp.is_file() and self.temp.stat().st_size > 0,
            "Resultado incompleto · " + self.name,
        )
        if validate:
            validate(self.temp)
        size = self.temp.stat().st_size
        self.receipt = dict(format=FORMAT, key=self.key, size=size, sha256=sha(self.temp), **details)
        self.receipt["detailsHash"] = key(self.receipt)
        replace(self.temp, self.file)
        self.cache.digests[self.cache.stamp(self.file)] = self.receipt["sha256"]
        atomic(self.meta, self.receipt)
        self.cache.bytes += size
        self.valid = True
        self.cache.event(
            task=self.name, cached=False, bytes=size, seconds=round(time.monotonic() - self.begin, 3)
        )
        return self.file

    def build(self, produce, validate=None):
        if not self.valid:
            produce(self.temp)
            self.commit(validate)
        return self.file


def publish(source, dest, *, expected=None):
    """Atomic install, including repair of a locally damaged delivery copy."""
    dest = Path(dest)
    require(not dest.is_symlink(), "Enlace en la entrega · " + dest.name)
    expected = expected or sha(source)
    if dest.is_file() and dest.stat().st_size == source.stat().st_size and sha(dest) == expected:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_name("." + dest.name + "." + uuid.uuid4().hex[:8] + ".part")
    shutil.copyfile(source, part)
    require(sha(part) == expected, "Copia incompleta · " + dest.name)
    replace(part, dest)
