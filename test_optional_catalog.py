import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class OptionalCatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name)
        self.origin = "https://github.com/example/media/releases/download/v1"
        self.payload = b"test artifact"
        self.digest = hashlib.sha256(self.payload).hexdigest()
        self.entry = {
            "id": "media_test", "version": "1.0", "kind": "app",
            "artifact": {"name": "media.tgz", "url": self.origin + "/media.tgz",
                         "sha256": self.digest, "size": len(self.payload)}
        }
        self.catalog = json.dumps({"schema": 2, "components": [self.entry]}).encode()
        self.pin = {
            "id": "media_test", "status": "approved", "repo": "example/media", "tag": "v1",
            "catalog_sha256": hashlib.sha256(self.catalog).hexdigest(),
            "components": {"media_test": "1.0"},
            "parked_video_verified": True, "redistribution_reviewed": True
        }

    def download(self, url, target, expected=None, size=None):
        data = self.catalog if url.endswith("/catalog.json") else self.payload
        if expected != hashlib.sha256(data).hexdigest() or (size is not None and size != len(data)):
            raise ValueError("Mock hash/size mismatch")
        target.write_bytes(data)

    def test_import_verified_catalog(self):
        with patch.object(build, "download", self.download):
            entries = build.fetch_optional_catalog(self.pin, self.out, "https://example.test/release", set())
        self.assertEqual(entries[0]["artifact"]["url"], "https://example.test/release/media.tgz")
        self.assertEqual((self.out / "media.tgz").read_bytes(), self.payload)

    def test_unreviewed_rejected(self):
        self.pin["parked_video_verified"] = False
        with self.assertRaises(ValueError):
            build.fetch_optional_catalog(self.pin, self.out, "base", set())

    def test_duplicate_id_rejected(self):
        with patch.object(build, "download", self.download), self.assertRaises(ValueError):
            build.fetch_optional_catalog(self.pin, self.out, "base", {"media_test"})
        self.assertFalse((self.out / "media.tgz").exists())

    def test_tampered_catalog_rejected(self):
        self.pin["catalog_sha256"] = "0" * 64
        with patch.object(build, "download", self.download), self.assertRaises(ValueError):
            build.fetch_optional_catalog(self.pin, self.out, "base", set())

    def test_version_mismatch_rejected(self):
        self.pin["components"]["media_test"] = "2.0"
        with patch.object(build, "download", self.download), self.assertRaises(ValueError):
            build.fetch_optional_catalog(self.pin, self.out, "base", set())

    def test_existing_asset_not_overwritten(self):
        (self.out / "media.tgz").write_bytes(b"existing")
        with patch.object(build, "download", self.download), self.assertRaises(ValueError):
            build.fetch_optional_catalog(self.pin, self.out, "base", set())
        self.assertEqual((self.out / "media.tgz").read_bytes(), b"existing")


if __name__ == "__main__":
    unittest.main()
