#!/usr/bin/env python3
"""Collect native state observations and apply an original training rubric."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

EXAMS = Path(__file__).resolve().parent
HOSTS = {"web01", "web02", "infra01"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(rubric, proof):
    criteria = rubric["criteria"]
    if sum(criterion["points"] for criterion in criteria) != 300:
        raise ValueError("Le barème doit totaliser 300 points.")
    if len({criterion["id"] for criterion in criteria}) != len(criteria):
        raise ValueError("Identifiant de critère en double.")
    for criterion in criteria:
        if criterion["points"] <= 0 or not criterion["probes"]:
            raise ValueError(f"Critère sans points ou sans sonde : {criterion['id']}.")
        for probe in criterion["probes"]:
            hosts, argv, expected = probe["hosts"], probe["argv"], probe["expect"]
            if not hosts or len(hosts) != len(set(hosts)) or set(hosts) - HOSTS:
                raise ValueError(f"Cibles invalides : {criterion['id']}.")
            if not argv or not all(isinstance(arg, str) and "\0" not in arg for arg in argv):
                raise ValueError(f"Commande invalide : {criterion['id']}.")
            if "regex" in expected:
                re.compile(expected["regex"])
            if "proof" in expected:
                key = expected["proof"]
                if not re.fullmatch(r"[a-f0-9]{64}", proof.get(key, "")):
                    raise ValueError(f"Fournissez l’empreinte de preuve {key} avec --proof.")


def probes_for(rubric):
    for criterion in rubric["criteria"]:
        for index, probe in enumerate(criterion["probes"], start=1):
            yield dict(probe, probe_id=f"{criterion['id']}.{index}")


def verdict(observation, expected, proof):
    if observation is None:
        return "preuve absente"
    if observation["rc"] != expected.get("rc", 0):
        return f"code retour {observation['rc']}, attendu {expected.get('rc', 0)}"
    output = observation["stdout"].strip()
    if "stdout" in expected and output != expected["stdout"]:
        return "valeur observée différente"
    if "contains" in expected and any(value not in output for value in expected["contains"]):
        return "élément attendu absent"
    if "regex" in expected and not re.search(expected["regex"], output):
        return "sortie hors du format attendu"
    if "proof" in expected and output.split()[:1] != [proof[expected["proof"]]]:
        return "empreinte différente de la preuve opérateur"
    return "OK"


def score(rubric, observations, proof):
    report = {"exam": rubric["title"], "total": 300, "score": 0, "criteria": []}
    by_id = {probe["probe_id"]: probe for probe in probes_for(rubric)}
    for criterion in rubric["criteria"]:
        checks = []
        for index in range(1, len(criterion["probes"]) + 1):
            probe_id = f"{criterion['id']}.{index}"
            probe = by_id[probe_id]
            for host in probe["hosts"]:
                actual = observations.get(host, {}).get(probe_id)
                checks.append({"host": host, "check": probe["label"], "result": verdict(actual, probe["expect"], proof)})
        earned = criterion["points"] if all(check["result"] == "OK" for check in checks) else 0
        report["score"] += earned
        report["criteria"].append({
            "id": criterion["id"],
            "title": criterion["title"],
            "objectives": criterion["objectives"],
            "earned": earned,
            "points": criterion["points"],
            "checks": checks,
        })
    return report


def collect(rubric, inventory):
    with tempfile.TemporaryDirectory(prefix="ex294-grade-") as directory:
        root = Path(directory)
        variables = root / "probes.json"
        variables.write_text(json.dumps({
            "grader_directory": str(root),
            "grader_probes": list(probes_for(rubric)),
        }), encoding="utf-8")
        env = os.environ.copy()
        env.setdefault("ANSIBLE_CONFIG", str(EXAMS.parent / "ansible.cfg"))
        process = subprocess.run(
            ["ansible-playbook", str(EXAMS / "probe.yml"), "-i", str(inventory),
             "--extra-vars", "@" + str(variables), "--timeout", "8"],
            cwd=EXAMS.parent, env=env, text=True, capture_output=True, timeout=300, check=False,
        )
        observations = {
            host: read_json(root / f"{host}.json")
            for host in sorted(HOSTS) if (root / f"{host}.json").is_file()
        }
        if not observations and process.stderr:
            print(process.stderr.strip(), file=sys.stderr)
        expected_hosts = {host for probe in probes_for(rubric) for host in probe["hosts"]}
        return observations, process.returncode or (2 if expected_hosts - observations.keys() else 0)


def display(report):
    print(f"{report['exam']} — {report['score']}/{report['total']}")
    for criterion in report["criteria"]:
        objectives = ", ".join(criterion["objectives"])
        print(f"{criterion['id']}  {criterion['earned']:>3}/{criterion['points']}  {criterion['title']} ({objectives})")
        for check in criterion["checks"]:
            print(f"  {check['host']:<8} {check['check']} · {check['result']}")


def main():
    parser = argparse.ArgumentParser(description="Évaluer l’état réel du laboratoire EX294.")
    parser.add_argument("exam", choices=("01", "02", "03", "04", "05"))
    parser.add_argument("--inventory", type=Path, default=EXAMS.parent / "inventories/lab/hosts.yml")
    parser.add_argument("--proof", type=Path, help="Fichier privé d’empreintes opérateur, si demandé.")
    parser.add_argument("--report", type=Path, help="Chemin facultatif de sortie JSON.")
    args = parser.parse_args()
    try:
        rubric = read_json(EXAMS / f"exam-{args.exam}" / "rubric.json")
        proof = read_json(args.proof) if args.proof else {}
        validate(rubric, proof)
        observations, transport_status = collect(rubric, args.inventory.resolve(strict=True))
        report = score(rubric, observations, proof)
        report["collection_ok"] = transport_status == 0
        display(report)
        if args.report:
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if transport_status:
            print("Collecte incomplète. Vérifiez SSH, sudo et l’identité des VM avant de regrader.", file=sys.stderr)
            return 2
        return 0 if report["score"] == report["total"] else 1
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"Correction interrompue : {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
