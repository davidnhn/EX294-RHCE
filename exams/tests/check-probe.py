"""Exécuter les tâches d'observation sur un dossier synthétique local."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import yaml


exams = Path(__file__).resolve().parents[1]
original = yaml.safe_load((exams / "probe.yml").read_text(encoding="utf-8"))[0]
secret = "JETON_SYNTHETIQUE_A_NE_JAMAIS_REPRODUIRE_aa88"
with tempfile.TemporaryDirectory(prefix="ex294-probe-fixture-") as work:
    directory = Path(work)
    sample = directory / "fixture.txt"
    sample.write_text(secret + "\n", encoding="utf-8")
    # La fixture ne charge que les vraies tâches de collecte, avec une cible
    # locale et des fichiers temporaires. Le garde SSH reste dans le play VM.
    tasks = original["tasks"]
    tasks[-1]["ansible.builtin.template"]["src"] = str(exams / "templates/observations.json.j2")
    common = {"hosts": ["localhost"], "privileged": False}
    probes = [
        {**common, "probe_id": "read", "argv": ["cat", str(sample)]},
        {**common, "probe_id": "absent", "argv": ["test", "-e", str(directory / "absent")]},
        {**common, "probe_id": "timeout", "argv": ["/usr/bin/timeout", "0.1s", "sleep", "3"]},
        {**common, "probe_id": "reject-archive", "script": str(exams / "native_probe.py"),
         "argv": ["archive", str(sample), "contenu synthétique"]},
    ]
    play = directory / "play.yml"
    play.write_text(yaml.safe_dump([{"hosts": "localhost", "connection": "local", "gather_facts": False,
                                    "vars": {"grader_directory": work, "grader_probes": probes}, "tasks": tasks}]),
                    encoding="utf-8")
    result = subprocess.run(["ansible-playbook", "-i", "localhost,", str(play)], stdin=subprocess.DEVNULL,
                            capture_output=True, text=True, timeout=45, check=False,
                            env={**os.environ, "ANSIBLE_NOCOLOR": "1", "ANSIBLE_LOG_PATH": os.devnull})
    if result.returncode or secret in result.stdout or secret in result.stderr:
        sys.exit("La fixture Ansible du correcteur a échoué ou une sortie sensible a été affichée.")
    received = json.loads((directory / "localhost.observation.json").read_text(encoding="utf-8"))
    assert received == {"read": {"rc": 0, "stdout": secret}, "absent": {"rc": 1, "stdout": ""},
                        "timeout": {"status": "BLOCKED"},
                        "reject-archive": {"rc": 1, "stdout": ""}}
    print("OK · commandes et script natifs exécutés, retours distincts et traces masquées")
