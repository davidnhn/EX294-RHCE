import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("offline", Path(__file__).parents[1] / "offline.py")
offline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(offline)


class OfflineManifestTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.bundle = Path(work.name)

    def test_wheel_tags_kept_separate_from_version(self):
        self.assertEqual(
            offline.wheel_fields("MarkupSafe-3.0.4-cp312-cp312-manylinux_2_28_x86_64.whl"),
            ("markupsafe", "3.0.4", "cp312-cp312-manylinux_2_28_x86_64"),
        )
        self.assertEqual(
            offline.wheel_fields("project-2.0+local-1-py3-none-any.whl"),
            ("project", "2.0+local", "py3-none-any"),
        )

    def test_invalid_reference_precedes_manifest_parsing(self):
        (self.bundle / "manifest.json").write_text("non JSON", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "référence approuvée"):
            offline.verify_bundle(self.bundle, "0" * 64)

    def test_duplicate_json_keys_refused(self):
        manifest = self.bundle / "manifest.json"
        manifest.write_text('{"schema": 1, "schema": 2}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "dupliquée"):
            offline.verify_bundle(self.bundle, offline.sha256(manifest))

    def test_platform_mismatch_precedes_resource_read(self):
        manifest = self.bundle / "manifest.json"
        manifest.write_text(json.dumps({
            "schema": 1, "prepared_at": "2026-12-03T00:00:00+00:00",
            "platform": {"machine": "unsupported"}, "resources": [],
        }), encoding="utf-8")
        with patch.object(offline, "local_platform", return_value={"machine": "x86_64"}):
            with self.assertRaisesRegex(ValueError, "architecture incompatibles"):
                offline.verify_bundle(self.bundle, offline.sha256(manifest))

    def test_symlink_resource_refused_even_when_bytes_match(self):
        original = self.bundle / "original"
        original.write_text("test", encoding="utf-8")
        link = self.bundle / "wheels.lock"
        link.symlink_to(original)
        resource = offline.record(self.bundle, "wheels.lock", "lock", "wheels.lock", "1", "any", "test", "test")
        with self.assertRaisesRegex(ValueError, "lien refusé"):
            offline.check_resource(self.bundle, resource)

    def test_traversal_resource_refused(self):
        resource = {
            "path": "../wheels.lock", "type": "lock", "name": "wheels.lock", "version": "1",
            "architecture": "any", "source": "test", "redistribution": "test", "size": 1, "sha256": "0" * 64,
        }
        with self.assertRaisesRegex(ValueError, "Chemin de ressource invalide"):
            offline.check_resource(self.bundle, resource)


if __name__ == "__main__":
    unittest.main()
