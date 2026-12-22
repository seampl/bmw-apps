import hashlib
import io
import json
import tarfile
import tempfile
import unittest
from pathlib import Path

from audit_ridetube import verify_files


def meta(path):
    return {"name": path.name, "size": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


class RideTubeAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.origin = "https://github.com/example/media/releases/download/catalog"
        package = self.root / "jap_ridetube@1.0.tgz"
        with tarfile.open(package, "w:gz") as t:
            payload = b"{}"
            info = tarfile.TarInfo("package/package.json")
            info.size = len(payload)
            t.addfile(info, io.BytesIO(payload))
        icon = self.root / "app.png"
        icon.write_bytes(b"test")
        self.entry = {"id": "jap_ridetube", "version": "1.0",
                      "artifact": dict(meta(package), url=self.origin + "/" + package.name),
                      "icon": icon.name, "iconSha256": meta(icon)["sha256"]}
        self.catalog = self.root / "catalog.json"
        self.catalog.write_text(json.dumps({"schema": 2, "components": [self.entry]}))
        self.spec = {"repo": "example/media", "asset_release": "catalog",
                     "assets": [meta(p) for p in (package, icon, self.catalog)],
                     "required_components": {"jap_ridetube": "1.0"}}
        self.package = package

    def test_inventory(self):
        self.assertEqual(verify_files(self.spec, self.root), {"jap_ridetube": "1.0"})

    def test_tampering(self):
        self.package.write_bytes(b"not the package")
        with self.assertRaises(ValueError):
            verify_files(self.spec, self.root)

    def test_wrong_version(self):
        self.spec["required_components"]["jap_ridetube"] = "2.0"
        with self.assertRaises(ValueError):
            verify_files(self.spec, self.root)


if __name__ == "__main__":
    unittest.main()
