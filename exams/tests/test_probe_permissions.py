"""Exécuter les argv de trois contrats Unix sur un répertoire jetable."""

import json
import os
from pathlib import Path
import pwd
import shutil
import subprocess
import tempfile
import unittest


EXAMS = Path(__file__).resolve().parents[1]
CASES = (
    ("06", "relay-web01", "relais=web01", 0o755, 0o640),
    ("06", "relay-web02", "relais=web02", 0o755, 0o640),
    ("07", "witness", "Inventaire des lots Méridien", 0o700, 0o644),
    ("07", "witness-mode", "Inventaire des lots Méridien", 0o700, 0o644),
)


class ProbePermissions(unittest.TestCase):
    def probes(self):
        for exam, name, content, parent_mode, mode in CASES:
            rubric = json.loads((EXAMS / f"exam-{exam}/rubric.json").read_text(encoding="utf-8"))
            yield name, rubric["probes"][name], content, parent_mode, mode

    def test_corrector_requests_elevation(self):
        for name, probe, *_ in self.probes():
            with self.subTest(probe=name):
                self.assertIs(probe.get("privileged"), True)

    def test_real_access_as_nobody_and_root(self):
        nobody = pwd.getpwnam("nobody")
        as_root = []
        if os.geteuid():
            if not shutil.which("sudo") or subprocess.run(
                ["sudo", "-n", "true"], capture_output=True, check=False
            ).returncode:
                self.skipTest("Test Unix réel disponible avec root ou sudo non interactif.")
            as_root = ["sudo", "-n"]

        for name, probe, content, parent_mode, mode in self.probes():
            with self.subTest(probe=name), tempfile.TemporaryDirectory() as work:
                Path(work).chmod(0o755)
                parent = Path(work) / "parent"
                parent.mkdir()
                target = parent / "cible"
                target.write_text(content + "\n", encoding="utf-8")
                # Le nettoyage reste limité à la fixture, même quand son propriétaire est root.
                try:
                    subprocess.run([*as_root, "chown", "root:root", parent, target], check=True)
                    subprocess.run([*as_root, "chmod", f"{parent_mode:o}", parent], check=True)
                    subprocess.run([*as_root, "chmod", f"{mode:o}", target], check=True)
                    argv = [*probe["argv"][:-1], target]
                    denied = subprocess.run(
                        [*as_root, "runuser", "-u", nobody.pw_name, "--", *argv],
                        capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"}, check=False,
                    )
                    self.assertNotEqual(denied.returncode, 0)
                    self.assertIn("Permission denied", denied.stderr)
                    allowed = subprocess.run(
                        [*as_root, *argv], capture_output=True, text=True,
                        env={**os.environ, "LC_ALL": "C"}, check=True,
                    )
                    if argv[0] == "stat":
                        self.assertRegex(allowed.stdout.strip(), probe["expect"]["regex"])
                    else:
                        self.assertEqual(allowed.stdout.strip(), probe["expect"]["stdout"])
                finally:
                    subprocess.run([*as_root, "chown", f"{os.getuid()}:{os.getgid()}", parent], check=True)
