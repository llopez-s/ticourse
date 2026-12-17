"""Standard-library tests; no PyTorch, audio models or network needed."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import chatterbox_worker as worker


class CheckpointTrustTest(unittest.TestCase):
    def test_accepts_exact_bytes_only(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "conds.pt"
            fixture = b"benign checksum fixture"
            checkpoint.write_bytes(fixture)
            with patch.object(worker, "CONDITIONALS_SHA256", hashlib.sha256(fixture).hexdigest()):
                worker.verify_conditionals_checkpoint(checkpoint)
                checkpoint.write_bytes(fixture + b" altered")
                with self.assertRaisesRegex(ValueError, "refusing to load"):
                    worker.build_multilingual({"conds": checkpoint})

    def test_packs_use_only_pinned_repositories(self) -> None:
        for pack in worker.PACKS.values():
            self.assertEqual(pack["conds"], (worker.BASE_REPO, "conds.pt"))
            for repo, _ in pack.values():
                self.assertRegex(worker.MODEL_REVISIONS[repo], r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
