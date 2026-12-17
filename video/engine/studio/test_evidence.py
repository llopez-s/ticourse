"""A signed QA result must still have the evidence used by the private review."""

import tempfile
import unittest
from types import SimpleNamespace
from pathlib import Path
from unittest.mock import patch

from accept import complete_evidence, restore_viewer
from cache import Cache, atomic, sha


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.uid = "20261214-112233-4422"
        self.log = self.home / "logs" / self.uid
        self.job = SimpleNamespace(home=self.home, run_id=self.uid, logs=self.log)
        atomic(self.log / "diccion.json", {"uno": 1})
        atomic(self.log / "tomas.json", {"dos": 2})
        self.data = dict(
            run=self.uid,
            study=dict(run=self.uid, sha256="visor"),
            evidence=dict(takes=sha(self.log / "tomas.json"), diction=sha(self.log / "diccion.json")),
        )
        self.files = {"programa.txt": sha(self.log / "tomas.json")}

    def test_only_complete_and_unchanged_qa_logs_are_reused(self):
        store = Cache(self.home / "cache")

        def result():
            return store.artifact(
                "revision", ".json", "prueba", ready=lambda p: complete_evidence(self.home, p)
            )

        item = result()
        atomic(item.temp, self.data)
        item.commit()
        self.assertFalse(result().valid)
        atomic(self.log / "control.json", self.data)

        def finish(state):
            atomic(self.log / "resumen.json", dict(run=self.uid, state=state))

        finish("paused")
        self.assertFalse(result().valid)
        finish("complete")
        self.assertTrue(result().valid)
        for name in ("tomas", "diccion", "control", "resumen"):
            dest = self.log / (name + ".json")
            old = dest.read_bytes()
            dest.write_text("{}")
            self.assertFalse(result().valid, name)
            self.assertEqual(store.hits, 1)
            dest.write_bytes(old)
        self.assertTrue(result().valid)
        self.assertEqual(store.hits, 2)
        self.assertEqual(store.misses, 7)

    def test_recover_just_the_viewer_once_from_a_trusted_zip(self):
        old = "20261211-113344-123"
        self.data["study"]["run"] = old
        path = self.home / "logs" / old / "visor" / "programa.txt"
        atomic(path, {"damaged": True})

        def install(archive, target, files):
            atomic(target / "programa.txt", {"dos": 2})

        with patch("accept.unpack", side_effect=install) as unpack:
            restore_viewer(self.job, self.data, None, self.files)
            self.assertEqual(self.data["study"]["run"], self.uid)
            atomic(self.home / "control.json", self.data)
            self.data["study"]["run"] = old
            restore_viewer(self.job, self.data, None, self.files)
            self.assertEqual(self.data["study"]["run"], self.uid)
            self.assertEqual(unpack.call_count, 1)
            self.assertNotEqual(sha(path), self.files["programa.txt"])

    def test_wrong_hash_cannot_redirect_a_review_to_another_extraction(self):
        atomic(self.home / "control.json", dict(study=dict(run="../otra", sha256="visor")))
        with patch("accept.unpack") as unpack:
            restore_viewer(self.job, self.data, None, self.files)
            unpack.assert_called_once()
