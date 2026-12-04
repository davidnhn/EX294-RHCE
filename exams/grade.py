#!/usr/bin/env python3
"""Collecter et noter les examens blancs depuis la copie du correcteur."""

import argparse
import ipaddress
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

from grading import (EXAM_ID, EXAMS, HEX, HOSTS, PHASES, SCRIPTS, evaluate, fail, fields, native_probes,
                     new_session, read_json, review_checks, snapshot, substitute, text_is, validate,
                     validate_proof, validate_session, validate_snapshot)


ROOT = EXAMS.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check_convergence import recap_rows


REASONS = {
    "native_checks": "contrôles natifs", "operator_review": "revue opérateur",
    "confirmed": "état confirmé", "unexpected_state": "état différent de l’attendu",
    "command_return": "résultat natif inattendu", "missing_probe": "sonde absente",
    "missing_host": "hôte sans observation", "unavailable_probe": "sonde indisponible ou délai dépassé",
    "unavailable_tool": "outil du correcteur indisponible",
    "operator_prerequisite": "prérequis du laboratoire non attesté",
    "missing_operator_proof": "preuve opérateur manquante",
    "prerequisite_failed": "prérequis vérifié en échec",
    "prerequisite_unavailable": "prérequis sans verdict",
    "missing_phase": "phase à effectuer", "unchanged_boot_id": "démarrage non attesté sur tous les hôtes",
    "missing_boot_id": "identifiant de démarrage manquant", "inconsistent_topology": "topologie différente ou état initial absent",
    "inconsistent_session": "séance ou références opérateur différentes",
    "incomplete_probes": "observations incomplètes", "inventory": "inventaire refusé",
    "transport": "SSH, sudo ou garde indisponible", "timeout": "délai de collecte dépassé",
    "collection": "collecte interrompue", "collected": "preuve collectée",
}


def discover():
    return sorted(path.parent.name[5:] for path in EXAMS.glob("exam-*/rubric.json")
                  if text_is(path.parent.name[5:], EXAM_ID))


def write_private(path, data):
    with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def ansible_env():
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("ANSIBLE_", "PYTHON", "BASH_ENV"))}
    env.update(ANSIBLE_CONFIG=str(ROOT / "ansible.cfg"), ANSIBLE_HOST_KEY_CHECKING="True",
               ANSIBLE_INVENTORY_ENABLED="yaml,ini", ANSIBLE_INVENTORY_UNPARSED_FAILED="True",
               ANSIBLE_ANY_UNPARSED_IS_FAILED="True", ANSIBLE_STDOUT_CALLBACK="default",
               ANSIBLE_DISPLAY_ARGS_TO_STDOUT="False", ANSIBLE_LOG_PATH=os.devnull, ANSIBLE_NOCOLOR="1",
               ANSIBLE_SSH_ARGS="-F /dev/null -o StrictHostKeyChecking=yes -o BatchMode=yes -o ConnectTimeout=8")
    return env


def invoke(argv, timeout, capture=False, cwd=ROOT, env=None):
    # En cas de délai, arrêter aussi les workers plutôt que laisser une sonde
    # écrire dans un répertoire temporaire après la fin du processus principal.
    with subprocess.Popen(argv, cwd=cwd, env=env or ansible_env(), text=True, start_new_session=True,
                          stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL) as child:
        try:
            stdout, _ = child.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == "posix":
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            else:
                child.kill()
            child.communicate()
            raise
        return child.returncode, stdout


def inventory_topology(data):
    def members(group, pending):
        if group in pending:
            fail("Groupes d’inventaire cycliques.")
        row = data.get(group, {})
        result = set(row.get("hosts", []))
        for child in row.get("children", []):
            result.update(members(child, pending | {group}))
        return result

    hostvars = data.get("_meta", {}).get("hostvars", {})
    if (set(hostvars) != HOSTS or members("all", set()) != HOSTS or members("managed", set()) != HOSTS
            or members("webservers", set()) != {"web01", "web02"}
            or members("infrastructure", set()) != {"infra01"}):
        fail("L’inventaire opérateur doit désigner exactement les trois VM et leurs groupes.")
    topology = {}
    allowed = tuple(ipaddress.IPv4Network(prefix) for prefix in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"))
    for host in sorted(HOSTS):
        values = hostvars[host]
        address = values.get("ansible_host")
        user = values.get("ansible_user", "automation")
        port = values.get("ansible_port", 22)
        if (not isinstance(address, str) or not any(ipaddress.IPv4Address(address) in net for net in allowed)
                or not text_is(user, r"[a-z_][a-z0-9_-]{0,30}") or type(port) is not int or not 1 <= port <= 65535):
            fail("Paramètres SSH privés invalides.")
        topology[host] = {"ansible_host": address, "ansible_user": user, "ansible_port": port}
    if len({item["ansible_host"] for item in topology.values()}) != len(HOSTS):
        fail("Plusieurs alias désignent la même adresse.")
    return topology


def collect(rubric, inventory, proof, timeout):
    topology, raw = {}, {}
    deadline = time.monotonic() + timeout
    try:
        status, stdout = invoke(["ansible-inventory", "-i", str(inventory), "--list"], min(timeout, 30), capture=True)
        if status:
            return topology, raw, "inventory"
        topology = inventory_topology(json.loads(stdout))
    except subprocess.TimeoutExpired:
        return topology, raw, "timeout"
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return topology, raw, "inventory"

    with tempfile.TemporaryDirectory(prefix="ex294-grade-") as directory:
        root = Path(directory)
        # Seuls adresse, compte et port traversent l'inventaire d'origine.
        # Les paramètres de connexion, chemins Python et flags du candidat
        # n'entrent jamais dans l'inventaire utilisé pour sonder.
        clean_inventory = root / "inventory.yml"
        web = {host: topology[host] for host in ("web01", "web02")}
        infra = {"infra01": topology["infra01"]}
        managed = {"vars": {"ansible_connection": "ssh", "ansible_python_interpreter": "/usr/bin/python3"},
                   "children": {"webservers": {"hosts": web}, "infrastructure": {"hosts": infra}}}
        write_private(clean_inventory, {"all": {"children": {"managed": managed}}})
        probes = []
        for key, probe in native_probes(rubric).items():
            try:
                argv = substitute(probe["argv"], topology, proof)
            except KeyError:
                continue
            tests = {"probe_id": key, "hosts": probe["hosts"], "argv": argv, "privileged": probe.get("privileged", False)}
            if "script" in probe:
                tests["script"] = str(SCRIPTS[probe["script"]])
            probes.append(tests)
        variables = root / "probes.json"
        write_private(variables, {"grader_directory": str(root), "grader_probes": probes})
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return topology, raw, "timeout"
        try:
            status, _ = invoke(["ansible-playbook", str(EXAMS / "probe.yml"), "-i", str(clean_inventory),
                                "--extra-vars", "@" + str(variables), "--timeout", "8"], remaining)
            process = "ok" if status == 0 else "transport" if status in {2, 4, 6} else "collection"
        except subprocess.TimeoutExpired:
            process = "timeout"
        except OSError:
            process = "collection"
        for path in root.glob("*.observation.json"):
            host = path.name.split(".", 1)[0]
            if host not in HOSTS or path.is_symlink() or path.stat().st_size > 16 * 1024 * 1024:
                fail("Fichier de collecte inattendu.")
            raw[host] = read_json(path)
    if process == "ok" and set(raw) != HOSTS:
        process = "transport"
    return topology, raw, process


def display(report, mode):
    if report["status"] == "COMPLETE":
        print(f"{report['title']} · {report['score']}/{report['total']}")
    else:
        print(f"{report['title']} · évaluation incomplète")
        if mode == "correction":
            print(f"  Points confirmés {report['confirmed_points']} · barème évalué {report['assessed_points']}/{report['total']}")
    if mode == "examen":
        return
    for phase, info in report["phases"].items():
        print(f"  {phase:<8} {info['status']} · {REASONS[info['reason']]}")
    for name, result in report["replay"].items():
        print(f"  {name:<14} {result}")
    for criterion in report["criteria"]:
        objectives = ", ".join(criterion["objectives"])
        print(f"{criterion['id']}  {criterion['earned']:>3}/{criterion['points']}  {criterion['title']} · {criterion['status']}")
        if criterion["status"] != "PASS":
            print(f"  À retravailler · {objectives} · {', '.join(criterion['projects'])}")
        for item in criterion["components"]:
            print(f"  {item['earned']:>3}/{item['points']}  {item['status']} · {item['title']} · {REASONS[item['reason']]}")
            for check in item["checks"]:
                if check["status"] != "PASS":
                    print(f"    {check['host']:<8} {check['title']} · {REASONS[check['reason']]}")


def convergence_rows(path):
    try:
        if path.is_symlink() or not path.is_file() or path.stat().st_size > 16 * 1024 * 1024:
            return {}
        text = path.read_text(encoding="utf-8")
        return recap_rows(text, "Rejeu")
    except (OSError, ValueError):
        return {}


def convergence_state(rows, rc, exact):
    if not exact or set(rows) != HOSTS or rc in {4, 6, 124, 137, 255} or any(row[2] for row in rows.values()):
        return "BLOCKED"
    if rc or any(not ok or changed or failed or rescued or ignored
                 for ok, changed, _, failed, _, rescued, ignored in rows.values()):
        return "FAIL"
    return "PASS"


def convergence_verdict(path):
    return convergence_state(convergence_rows(path), 0, True)


def convergence_receipt(log, session, rc):
    rows = convergence_rows(log)
    return {"schema": 1, "exam": session["exam"], "submission_sha256": session["submission_sha256"],
            "session_id": session["session_id"], "execution_rc": rc, "exact_targets": set(rows) == HOSTS,
            "targets": {host: list(rows[host]) for host in sorted(rows.keys() & HOSTS)}}


def receipt_verdict(receipt, session):
    if (not fields(receipt, ("schema", "exam", "submission_sha256", "session_id", "execution_rc", "exact_targets", "targets"))
            or type(receipt["schema"]) is not int or receipt["schema"] != 1
            or any(receipt[k] != session[k] for k in ("exam", "submission_sha256", "session_id"))
            or type(receipt["execution_rc"]) is not int or not 0 <= receipt["execution_rc"] <= 255
            or type(receipt["exact_targets"]) is not bool
            or not isinstance(receipt["targets"], dict) or receipt["targets"].keys() - HOSTS
            or any(not isinstance(row, list) or len(row) != 7 or any(type(n) is not int or n < 0 for n in row)
                   for row in receipt["targets"].values())):
        fail("Reçu de convergence incohérent.")
    return convergence_state(receipt["targets"], receipt["execution_rc"], receipt["exact_targets"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exam", choices=discover())
    parser.add_argument("--inventory", type=Path, default=ROOT / "inventories/lab/hosts.yml",
                        help="inventaire statique de confiance préparé par l’opérateur")
    parser.add_argument("--proof", type=Path, help="preuve privée opérateur pour Vault ou LVM")
    parser.add_argument("--report", type=Path, help="nouveau fichier JSON de rapport")
    parser.add_argument("--mode", choices=("examen", "correction"), default="examen")
    parser.add_argument("--submission", help="SHA-256 de la copie scellée des livrables")
    parser.add_argument("--open-session", type=Path, help="nouveau fichier privé liant soumission et preuves opérateur")
    parser.add_argument("--session", type=Path, help="fichier de la séance opérateur ouverte")
    parser.add_argument("--phase", choices=PHASES, default="initial")
    parser.add_argument("--record", type=Path, help="enregistrer la preuve de cette phase dans un nouveau fichier privé")
    parser.add_argument("--evaluate", type=Path, help="évaluer les fichiers initial.json, reboot.json et rebuild.json de ce dossier privé")
    parser.add_argument("--review", type=Path, help="relevé opérateur privé lié à la soumission")
    parser.add_argument("--convergence-log", type=Path, help="journal privé du second passage complet sur les VM")
    parser.add_argument("--execution-rc", type=int, help="code retour effectivement relevé pendant le second passage")
    parser.add_argument("--record-convergence", type=Path, help="nouveau fichier privé de reçu du second passage")
    parser.add_argument("--convergence-receipt", type=Path, help="reçu structuré déjà enregistré")
    parser.add_argument("--timeout", type=int, default=300, help="délai global de collecte, en secondes")
    args = parser.parse_args(argv)
    try:
        if not 1 <= args.timeout <= 1800:
            fail("Le délai doit être compris entre 1 et 1800 secondes.")
        if args.submission is not None and not text_is(args.submission, HEX):
            fail("Identifiant de soumission invalide.")
        bound = args.record or args.evaluate or args.review or args.convergence_log or args.convergence_receipt or args.phase != "initial"
        if (bound or args.open_session or args.session) and not args.submission:
            fail("Indiquez le SHA-256 de la soumission scellée.")
        if args.open_session:
            if bound or args.session or args.report or args.record_convergence or args.execution_rc is not None:
                fail("Ouvrez la séance séparément de la collecte et de l’évaluation.")
            proof = read_json(args.proof) if args.proof else {}
            validate_proof(proof)
            write_private(args.open_session, new_session(args.exam, args.submission, proof))
            return 0
        if bound and not args.session:
            fail("Indiquez le fichier de séance opérateur avec --session.")
        if args.evaluate and (args.record or args.proof or args.phase != "initial"):
            fail("L’évaluation des phases conservées est distincte de la collecte.")
        if (args.convergence_log and (args.convergence_receipt or args.execution_rc is None or not 0 <= args.execution_rc <= 255)
                or not args.convergence_log and (args.execution_rc is not None or args.record_convergence)):
            fail("Associez un journal de rejeu à son code retour, ou fournissez un reçu de convergence.")
        session = read_json(args.session) if args.session else None
        if args.session:
            validate_session(session, args.exam, args.submission)
        rubric = read_json(EXAMS / f"exam-{args.exam}/rubric.json")
        components = validate(rubric, args.exam)
        review = review_checks(read_json(args.review), rubric, components, args.submission, session) if args.review else {}
        if args.convergence_log or args.convergence_receipt:
            if "convergence" in review:
                fail("Fournissez une seule preuve de convergence.")
            receipt = (read_json(args.convergence_receipt) if args.convergence_receipt
                       else convergence_receipt(args.convergence_log, session, args.execution_rc))
            review["convergence"] = receipt_verdict(receipt, session)
            if args.record_convergence:
                write_private(args.record_convergence, receipt)
        evidence = {}
        if args.evaluate:
            if not args.evaluate.is_dir():
                fail("Dossier de preuves introuvable.")
            for phase in PHASES:
                path = args.evaluate / f"{phase}.json"
                if path.is_file():
                    if path.is_symlink():
                        fail("Lien refusé pour une preuve enregistrée.")
                    saved = read_json(path)
                    validate_snapshot(saved, rubric, phase, args.submission, session)
                    evidence[phase] = saved
        else:
            proof = read_json(args.proof) if args.proof else {}
            validate_proof(proof)
            if session:
                validate_session(session, args.exam, args.submission, proof)
            inventory = args.inventory.resolve()
            topology, raw, process = collect(rubric, inventory, proof, args.timeout)
            evidence[args.phase] = snapshot(rubric, args.phase, args.submission, topology, raw, proof, process, session)
            if args.record:
                write_private(args.record, evidence[args.phase])
        report = evaluate(rubric, components, evidence, review)
        display(report, args.mode)
        if args.report:
            public = {key: report[key] for key in ("schema", "exam", "title", "status", "score", "total")}
            write_private(args.report, report if args.mode == "correction" else public)
        return 2 if report["score"] is None else 0 if report["score"] == report["total"] else 1
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as error:
        # Les messages natifs bruts, les chemins privés et les contenus JSON
        # invalides restent hors de stdout/stderr. Les erreurs internes de
        # schéma ont déjà des messages fixes, sans interpolation d'observation.
        message = str(error) if type(error) is ValueError else "entrée, rapport ou outil indisponible."
        print(f"Correction interrompue · {message}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
