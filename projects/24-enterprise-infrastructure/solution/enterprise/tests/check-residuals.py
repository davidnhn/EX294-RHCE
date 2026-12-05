"""Exercer les gardes du projet entreprise sur une fixture locale sans VM."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import yaml


PROJECT = Path(__file__).resolve().parents[1]
PLAY = "fixture.yml"


def execute(root, play, expected=0, extra=None, environment=None):
    (root / PLAY).write_text(yaml.safe_dump([play], allow_unicode=True), encoding="utf-8")
    argv = ["ansible-playbook", "-i", str(root / "inventory.yml"), str(root / PLAY)]
    if extra is not None:
        argv.extend(["-e", extra])
    result = subprocess.run(
        argv, cwd=root, env={**os.environ, "ANSIBLE_CONFIG": str(PROJECT / "ansible.cfg"),
                             "ANSIBLE_NOCOLOR": "1", **(environment or {})},
        capture_output=True, text=True, timeout=60, check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == expected, output
    return output


def check_storage(root):
    verify = yaml.safe_load((PROJECT / "verify.yml").read_text(encoding="utf-8"))[0]
    storage = next(task for task in verify["tasks"] if task["name"] == "Contrôler le stockage facultatif sur infra01")
    assert len(storage["block"]) == 3
    # Substituer des tâches d’observation aux trois lectures. Ansible évalue le
    # vrai when du bloc, y compris si l’extra-var s’applique à tous les hôtes.
    storage["block"] = [
        {"name": task["name"], "ansible.builtin.debug": {"msg": "sonde LVM"}}
        for task in storage["block"]
    ]
    play = {"name": "Sélectionner les hôtes du contrôle LVM", "hosts": "all",
            "gather_facts": False, "tasks": [storage]}
    for extra, expected in ((None, 0), ('{"enterprise_storage_enabled":false}', 0),
                            ('{"enterprise_storage_enabled":true}', 3)):
        output = execute(root, play, extra=extra)
        assert output.count("ok: [infra01]") == expected, output
        assert "ok: [web01]" not in output and "ok: [web02]" not in output, output


def check_role(root):
    checks = root / "checks"
    checks.mkdir()
    shutil.copyfile(PROJECT / "checks/rhel-role.yml", checks / "rhel-role.yml")
    play = {"name": "Résoudre un rôle sans l’exécuter", "hosts": "infra01", "gather_facts": False,
            "tasks": [{"ansible.builtin.import_tasks": str(PROJECT / "tasks/require-rhel-role.yml")}]}
    collections = root / "collections"
    collections.mkdir()
    env = {"ANSIBLE_COLLECTIONS_PATH": str(collections), "ANSIBLE_COLLECTIONS_SCAN_SYS_PATH": "false"}
    missing = execute(root, play, expected=2, environment=env)
    assert "redhat.rhel_system_roles.selinux" in missing and "not found" in missing, missing

    tasks = collections / "ansible_collections/redhat/rhel_system_roles/roles/selinux/tasks"
    tasks.mkdir(parents=True)
    (tasks / "main.yml").write_text(
        "---\n- ansible.builtin.fail:\n    msg: Le test ne doit jamais exécuter ce rôle fictif.\n", encoding="utf-8",
    )
    resolved = execute(root, play, environment=env)
    assert "ok: [infra01 -> localhost]" in resolved, resolved


def check_nfs(root):
    scripts = root / "checks/files"
    scripts.mkdir()
    shutil.copyfile(PROJECT / "checks/files/verify_exports.py", scripts / "verify_exports.py")
    fake = root / "exportfs"
    fake.write_text(
        """#!/usr/bin/env python3
from pathlib import Path
import sys
import os

root = Path(os.environ["EX294_NFS_FIXTURE"])
if sys.argv[1:] == ["-s"]:
    active = (root / "active").read_text()
    if active == "unreadable":
        sys.exit(1)
    print(active)
elif sys.argv[1:] == ["-ra"]:
    (root / "reload").touch()
    (root / "active").write_text((root / "desired").read_text())
else:
    sys.exit(2)
""",
        encoding="utf-8",
    )
    fake.chmod(0o700)
    env = {"PATH": f"{root}{os.pathsep}{os.environ['PATH']}", "EX294_NFS_FIXTURE": str(root)}
    procedure = PROJECT / "roles/enterprise_nfs_server/tasks/runtime.yml"
    play = {"name": "Vérifier puis restaurer le runtime NFS", "hosts": "infra01", "gather_facts": False,
            "tasks": [{"ansible.builtin.import_tasks": str(procedure)}]}
    valid = "/srv/ex294-enterprise-feed 192.168.56.11(ro,root_squash) 192.168.56.12(ro,root_squash)"
    drift = valid.replace("(ro,", "(rw,", 1)
    cases = (
        (valid, valid, 0, False),
        (drift, valid, 0, True),
        ("", valid, 0, True),
        (drift, drift, 2, True),
        ("unreadable", valid, 2, False),
    )
    for active, desired, status, reload_expected in cases:
        (root / "active").write_text(active, encoding="utf-8")
        (root / "desired").write_text(desired, encoding="utf-8")
        (root / "reload").unlink(missing_ok=True)
        output = execute(root, play, expected=status, environment=env)
        assert (root / "reload").exists() == reload_expected, output
        if status == 0:
            assert (root / "active").read_text(encoding="utf-8") == valid, output


with tempfile.TemporaryDirectory(prefix="ex294 contrôles ") as directory:
    fixture = Path(directory)
    (fixture / "inventory.yml").write_text(
        "all:\n  hosts:\n"
        "    infra01: {ansible_connection: local}\n"
        "    web01: {ansible_host: 192.168.56.11, ansible_connection: local}\n"
        "    web02: {ansible_host: 192.168.56.12, ansible_connection: local}\n",
        encoding="utf-8",
    )
    check_storage(fixture)
    check_role(fixture)
    check_nfs(fixture)
    print("OK · sélection infra01, résolution SELinux et rétablissement du runtime NFS")
