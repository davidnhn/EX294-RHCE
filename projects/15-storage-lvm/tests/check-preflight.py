#!/usr/bin/env python3
"""Exécuter le vrai garde YAML sur localhost, sans copier les tâches de stockage."""
import json
from pathlib import Path
import subprocess
import tempfile

import yaml


solution = Path(__file__).resolve().parents[1] / "solution" / "site.yml"
tasks = yaml.safe_load(solution.read_text(encoding="utf-8"))[0]["tasks"]
preflight = tasks[0]["ansible.builtin.assert"]
size_assertion = "p15_data_size is match('^[2-8]g$')"
if size_assertion not in preflight["that"]:
    raise SystemExit("Expression de validation LVM incorrecte dans site.yml.")

dnf_tasks = [task["ansible.builtin.dnf"] for task in tasks if "ansible.builtin.dnf" in task]
dnf_doc = json.loads(subprocess.check_output(["ansible-doc", "-j", "ansible.builtin.dnf"], text=True))
choices = dnf_doc["ansible.builtin.dnf"]["doc"]["options"]["state"]["choices"]
if len(dnf_tasks) != 1 or dnf_tasks[0].get("state") != "present" or "present" not in choices:
    raise SystemExit("Une unique tâche DNF de production doit employer state: present, accepté par le module.")

valid = ["2g", "3g", "6g", "8g"]
invalid = ["1g", "9g", "2gb", "2gabc", ""]
play = {
    "name": "Évaluer le garde LVM sans stockage",
    "hosts": "localhost",
    "connection": "local",
    "gather_facts": False,
    "vars": {"p15_confirm": True, "p15_disk": "/dev/disk/by-id/fixture"},
    "tasks": [
        {
            "name": "Accepter chaque taille valide",
            "ansible.builtin.assert": preflight,
            "loop": valid,
            "loop_control": {"loop_var": "p15_data_size"},
        },
        {
            "name": "Évaluer les tailles invalides en conservant la preuve du refus",
            "ansible.builtin.assert": preflight,
            "loop": invalid,
            "loop_control": {"loop_var": "p15_data_size"},
            "ignore_errors": True,
            "register": "size_rejections",
        },
        {
            "name": "Exiger un refus sur la condition de taille pour tous les cas",
            "ansible.builtin.assert": {
                "that": [
                    "item is failed",
                    "item.assertion == expected_size_assertion",
                    "item.evaluated_to == false",
                ],
            },
            "vars": {"expected_size_assertion": size_assertion},
            "loop": "{{ size_rejections.results }}",
            "loop_control": {"label": "{{ item.p15_data_size | to_json }}"},
        },
    ],
}
with tempfile.TemporaryDirectory() as work:
    fixture = Path(work) / "preflight.json"
    fixture.write_text(json.dumps([play]), encoding="utf-8")
    subprocess.run(["ansible-playbook", "-i", "localhost,", str(fixture)], check=True)
print("OK · quatre tailles acceptées, cinq tailles refusées et état DNF contrôlé")
