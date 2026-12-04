"""Schéma du barème, contrôle des preuves et calcul de la note."""

import hashlib
import hmac
import json
from pathlib import Path
import re
import secrets
import uuid

from native import HEX, MATCHERS, observation_result


EXAMS = Path(__file__).resolve().parent
HOSTS = {"web01", "web02", "infra01"}
PHASES = ("initial", "reboot", "rebuild")
STATES = {"PASS", "FAIL", "BLOCKED", "NOT_ASSESSED"}
ID = r"[a-z][a-z0-9-]{0,47}"
EXAM_ID = r"\d{2,4}"
BOOT_ID = "boot-id"
PROCESS_REASONS = {"ok", "inventory", "timeout", "transport", "collection"}
RESULT_REASONS = {"confirmed", "unexpected_state", "command_return", "missing_probe",
                  "unavailable_probe", "unavailable_tool", "missing_operator_proof", "missing_host",
                  "operator_prerequisite"}
REVIEWS = {"convergence", "reconstruction", "inventory", "group-catalog", "navigator", "rpm-source",
           "backup-trigger", "role-reuse", "collection-use", "vault-use", "vault-traces", "sudo-group",
           "diagnosis", "http-origin", "git-clone", "git-branch", "core-config", "navigator-config",
           "ssh-trust", "ssh-key", "ansible-access", "navigator-doc", "configuration-diagnosis", "navigator-run",
           "vscode-nav", "vscode-container", "git-index", "vscode-push", "second-clone", "registered-result",
           "templated-render", "handlers-replay", "storage-exclusions", "profile-map", "control-types",
           "publication-condition", "task-reuse", "reader-status", "dynamic-recovery", "system-role-use",
           "installed-role", "bash-receipt", "membership-preserved"}
PROOF_FORMATS = {"vault_sha256": HEX, "lvm_disk": r"/dev/disk/by-id/[A-Za-z0-9._:+-]+",
                 "ex294parcel_sha256": HEX, "ex294review_sha256": HEX,
                 "parcel_key_fingerprint": r"SHA256:[A-Za-z0-9+/]{43}",
                 "parcel_repo_url": r"file:///[^ \t\r\n]+"}
TOOLS = {"cat", "stat", "test", "id", "getent", "rpm", "systemctl", "curl", "firewall-cmd",
         "getenforce", "hostnamectl", "sysctl", "findmnt", "sha256sum", "sudo", "runuser",
         "httpd", "semanage", "lvs", "visudo"}
SCRIPTS = {
    "native": EXAMS / "native_probe.py",
    "lvm": EXAMS.parent / "projects/15-storage-lvm/solution/files/inspect_disk.py",
    "exports": EXAMS.parent / "projects/16-nfs-network/tests/files/verify_exports.py",
}


def fail(message):
    raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            fail("Clé JSON dupliquée.")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def text_is(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def fields(data, required, optional=()):
    return isinstance(data, dict) and set(required) <= data.keys() <= set(required) | set(optional)


def strings(values, pattern=None):
    return (isinstance(values, list) and bool(values)
            and all(isinstance(item, str) and item and (pattern is None or text_is(item, pattern)) for item in values)
            and len(set(values)) == len(values))


def valid_expect(expect):
    if not isinstance(expect, dict) or set(expect) - (MATCHERS | {"rc"}):
        return False
    for key, value in expect.items():
        if key in {"rc", "selinux-port"}:
            limit = (0, 255) if key == "rc" else (1, 65535)
            if type(value) is not int or not limit[0] <= value <= limit[1]:
                return False
        elif key == "json":
            if not isinstance(value, dict) or not value or any(type(v) not in (str, int, bool) for v in value.values()):
                return False
        elif key in {"tokens", "nfs", "nfs4", "addresses", "cron", "ini"}:
            if not isinstance(value, list) or not value or not all(isinstance(item, str) and item for item in value):
                return False
            if key == "ini" and len(value) != 3:
                return False
        elif not isinstance(value, str) or (key == "sha256" and PROOF_FORMATS.get(value) != HEX):
            return False
        elif key == "regex":
            try:
                re.compile(value)
            except re.error:
                return False
    return True


def validate_proof(proof):
    if not isinstance(proof, dict) or any(
        name not in PROOF_FORMATS or not text_is(value, PROOF_FORMATS[name]) for name, value in proof.items()
    ):
        fail("Preuve opérateur invalide.")


def validate(rubric, exam):
    if (not fields(rubric, ("schema", "exam", "title", "minutes", "hosts", "probes", "criteria"))
            or type(rubric["schema"]) is not int or rubric["schema"] != 2 or rubric["exam"] != exam
            or not text_is(exam, EXAM_ID) or not isinstance(rubric["title"], str) or not rubric["title"]
            or type(rubric["minutes"]) is not int or rubric["minutes"] <= 0
            or not strings(rubric["hosts"]) or set(rubric["hosts"]) != HOSTS
            or not isinstance(rubric["probes"], dict) or not rubric["probes"]
            or not isinstance(rubric["criteria"], list) or not rubric["criteria"]):
        fail("Schéma de rubrique invalide.")
    probes = rubric["probes"]
    for probe_id, probe in probes.items():
        if (probe_id == BOOT_ID or not text_is(probe_id, ID)
                or not fields(probe, ("label", "hosts", "argv", "expect"),
                              ("script", "privileged", "operator", "requires", "candidate_tool"))
                or not isinstance(probe["label"], str) or not probe["label"]
                or not strings(probe["hosts"]) or set(probe["hosts"]) - HOSTS
                or not isinstance(probe["argv"], list) or not probe["argv"]
                or not all(isinstance(arg, str) and arg and not re.search(r"[\0\r\n]", arg) for arg in probe["argv"])
                or not valid_expect(probe["expect"])
                or any(type(probe.get(key, False)) is not bool for key in ("privileged", "operator", "candidate_tool"))
                or ("script" in probe and probe["script"] not in SCRIPTS)
                or (probe.get("script") == "lvm" and probe["argv"][0] not in {"verify-layout", "verify-filesystem", "verify-reservation"})
                or ("script" not in probe and probe["argv"][0] not in TOOLS)):
            fail("Sonde de rubrique invalide.")
    prerequisites = set()
    for probe in probes.values():
        if "requires" in probe:
            required = probe["requires"]
            if (not text_is(required, ID) or required not in probes or not probes[required].get("operator")
                    or probe.get("operator") or set(probe["hosts"]) - set(probes[required]["hosts"])):
                fail("Prérequis opérateur incohérent.")
            prerequisites.add(required)

    criteria = set()
    components = {}
    used = set()
    objective_index = (EXAMS.parent / "EXAM-OBJECTIVES.md").read_text(encoding="utf-8")
    objectives = set(re.findall(r"^\| (EX(?:294|200)-[^ |]+) \|", objective_index, re.M))
    for criterion in rubric["criteria"]:
        if (not fields(criterion, ("id", "title", "objectives", "projects", "components"))
                or not text_is(criterion["id"], exam + r"-[A-Z]")
                or not isinstance(criterion["title"], str) or not criterion["title"]
                or not strings(criterion["objectives"]) or set(criterion["objectives"]) - objectives
                or not strings(criterion["projects"], r"\d{2}-[a-z0-9-]+")
                or any(not (EXAMS.parent / "projects" / name).is_dir() for name in criterion["projects"])
                or not isinstance(criterion["components"], list) or not criterion["components"]):
            fail("Critère de rubrique invalide.")
        if criterion["id"] in criteria:
            fail("Identifiant de critère en double.")
        criteria.add(criterion["id"])
        for component in criterion["components"]:
            if (not fields(component, ("id", "title", "points"), ("checks", "review", "phase", "after"))
                    or not text_is(component["id"], ID)
                    or not isinstance(component["title"], str) or not component["title"]
                    or type(component["points"]) is not int or not 1 <= component["points"] <= 300
                    or ("checks" in component) == ("review" in component)
                    or ("checks" in component and (not strings(component["checks"]) or set(component["checks"]) - probes.keys()))
                    or ("review" in component and (not text_is(component["review"], ID)
                                                    or component["review"] not in REVIEWS or "phase" in component))
                    or component.get("phase", "initial") not in ("initial", "reboot")
                    or ("after" in component and not strings(component["after"], ID))):
                fail("Sous-critère invalide ou sonde/preuve inconnue.")
            if component["id"] in components:
                fail("Identifiant de sous-critère en double.")
            components[component["id"]] = component
            used.update(component.get("checks", []))
    if set(probes) != used | prerequisites:
        fail("Sonde de rubrique inutilisée.")
    if sum(component["points"] for component in components.values()) != 300:
        fail("Le barème doit totaliser 300 points.")
    resolved = set()

    def visit(name, pending):
        if name in pending:
            fail("Dépendance cyclique.")
        if name not in components:
            fail("Dépendance de notation inconnue.")
        if name not in resolved:
            for other in components[name].get("after", []):
                visit(other, pending | {name})
            resolved.add(name)

    for name in components:
        visit(name, set())
    return components


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def proof_binding(key, proof):
    return hmac.new(bytes.fromhex(key), digest(proof).encode(), hashlib.sha256).hexdigest()


def new_session(exam, submission, proof):
    key = secrets.token_hex(32)
    return {"schema": 1, "exam": exam, "submission_sha256": submission, "session_id": str(uuid.uuid4()),
            "key": key, "reference": proof_binding(key, proof)}


def validate_session(session, exam, submission, proof=None):
    if (not fields(session, ("schema", "exam", "submission_sha256", "session_id", "key", "reference"))
            or type(session["schema"]) is not int or session["schema"] != 1
            or session["exam"] != exam or session["submission_sha256"] != submission
            or not valid_boot_id(session["session_id"])
            or not text_is(session["key"], HEX) or not text_is(session["reference"], HEX)):
        fail("Séance opérateur invalide.")
    if proof is not None and not hmac.compare_digest(session["reference"], proof_binding(session["key"], proof)):
        fail("Références opérateur modifiées depuis l’ouverture de la séance.")


def substitute(value, topology, proof):
    if isinstance(value, str):
        def replace(match):
            name = match.group(1)
            if name in topology:
                return topology[name]["ansible_host"]
            if name.startswith("proof."):
                return proof[name[6:]]
            fail("Paramètre de sonde inconnu.")

        return re.sub(r"@([a-z0-9_.-]+)@", replace, value)
    if isinstance(value, list):
        return [substitute(item, topology, proof) for item in value]
    if isinstance(value, dict):
        return {key: substitute(item, topology, proof) for key, item in value.items()}
    return value


def native_probes(rubric):
    return {**rubric["probes"], BOOT_ID: {"label": "Identifiant du démarrage", "hosts": rubric["hosts"],
                                         "argv": ["cat", "/proc/sys/kernel/random/boot_id"], "expect": {}}}


def valid_boot_id(value):
    try:
        return isinstance(value, str) and uuid.UUID(value).version == 4 and str(uuid.UUID(value)) == value
    except ValueError:
        return False


def snapshot(rubric, phase, submission, topology, raw, proof, process, session=None):
    probes = native_probes(rubric)
    if not isinstance(raw, dict) or raw.keys() - HOSTS:
        fail("Collecte contenant un hôte inconnu.")
    results = {}
    for host in rubric["hosts"]:
        expected = {key for key, probe in probes.items() if host in probe["hosts"]}
        actual = raw.get(host, {})
        if not isinstance(actual, dict) or actual.keys() - expected:
            fail("Collecte contenant une sonde inconnue ou mal ciblée.")
        host_results = {}
        for key in expected:
            if host not in raw:
                status, reason = "BLOCKED", "missing_host"
            else:
                try:
                    substitute(probes[key]["argv"], topology, proof)
                    condition = substitute(probes[key]["expect"], topology, proof)
                except KeyError:
                    status, reason = "BLOCKED", "missing_operator_proof"
                else:
                    status, reason = observation_result(actual.get(key), condition, proof, probes[key].get("candidate_tool", False))
                    if probes[key].get("operator") and status != "PASS":
                        status, reason = "BLOCKED", "operator_prerequisite"
            host_results[key] = {"status": status, "reason": reason}
        for key in expected:
            if (required := probes[key].get("requires")) and host_results[required]["status"] != "PASS":
                host_results[key] = {"status": "BLOCKED", "reason": "operator_prerequisite"}
        results[host] = host_results
    boots = {}
    for host, actual in raw.items():
        value = actual.get(BOOT_ID, {}).get("stdout", "").strip()
        if results[host][BOOT_ID]["status"] == "PASS":
            if valid_boot_id(value):
                boots[host] = value
            else:
                results[host][BOOT_ID] = {"status": "BLOCKED", "reason": "unavailable_probe"}
    return {"schema": 2, "exam": rubric["exam"], "rubric": digest(rubric), "phase": phase,
            "submission_sha256": submission, "topology": digest(topology), "process": process,
            "session_id": session and session["session_id"], "reference": session and session["reference"],
            "boots": boots, "results": results}


def validate_snapshot(data, rubric, phase, submission, session=None):
    if (not fields(data, ("schema", "exam", "rubric", "phase", "submission_sha256", "topology", "process", "boots",
                          "results", "session_id", "reference"))
            or type(data["schema"]) is not int or data["schema"] != 2
            or data["exam"] != rubric["exam"] or data["rubric"] != digest(rubric) or data["phase"] != phase
            or data["submission_sha256"] != submission or not text_is(data["topology"], HEX)
            or data["session_id"] != (session and session["session_id"])
            or data["reference"] != (session and session["reference"])
            or data["process"] not in PROCESS_REASONS or not isinstance(data["boots"], dict)
            or data["boots"].keys() - HOSTS or not all(valid_boot_id(value) for value in data["boots"].values())
            or not isinstance(data["results"], dict) or set(data["results"]) != HOSTS):
        fail("Enveloppe de collecte incohérente.")
    probes = native_probes(rubric)
    for host, row in data["results"].items():
        expected = {key for key, probe in probes.items() if host in probe["hosts"]}
        if not isinstance(row, dict) or set(row) != expected:
            fail("Sondes manquantes ou inconnues dans une preuve enregistrée.")
        for item in row.values():
            if (not fields(item, ("status", "reason")) or item["reason"] not in RESULT_REASONS
                    or item["status"] != ("PASS" if item["reason"] == "confirmed" else
                                          "FAIL" if item["reason"] in {"unexpected_state", "command_return"} else "BLOCKED")):
                fail("Verdict de sonde incohérent.")
        if (row[BOOT_ID]["status"] == "PASS") != (host in data["boots"]):
            fail("Preuve de démarrage incohérente.")


def review_checks(data, rubric, components, submission, session=None):
    keys = {"convergence", "reconstruction"} | {c["review"] for c in components.values() if "review" in c}
    required = ("schema", "exam", "submission_sha256", "checks", "session_id") if session else (
        "schema", "exam", "submission_sha256", "checks")
    if (not fields(data, required)
            or type(data["schema"]) is not int or data["schema"] != (2 if session else 1) or data["exam"] != rubric["exam"]
            or data["submission_sha256"] != submission or not isinstance(data["checks"], dict)
            or (session and data["session_id"] != session["session_id"])
            or data["checks"].keys() - keys or any(value not in STATES for value in data["checks"].values())):
        fail("Relevé de revue incohérent ou preuve opérateur inconnue.")
    return data["checks"]


def certified_phase(phase, evidence):
    if phase not in evidence:
        return "NOT_ASSESSED", "missing_phase"
    saved = evidence[phase]
    if saved["process"] != "ok":
        return "BLOCKED", saved["process"]
    if saved["boots"].keys() != HOSTS:
        return "BLOCKED", "missing_boot_id"
    if phase != "initial":
        first = evidence.get("initial")
        if first is None or first["topology"] != saved["topology"]:
            return "BLOCKED", "inconsistent_topology"
        if any(first[key] != saved[key] for key in ("session_id", "reference", "submission_sha256")):
            return "BLOCKED", "inconsistent_session"
        if phase == "reboot" and any(first["boots"].get(host) in (None, saved["boots"][host]) for host in HOSTS):
            return "BLOCKED", "unchanged_boot_id"
    if any(item["status"] == "BLOCKED" for row in saved["results"].values() for item in row.values()):
        return "BLOCKED", "incomplete_probes"
    return "PASS", "collected"


def evaluate(rubric, components, evidence, review):
    phase_results = {phase: certified_phase(phase, evidence) for phase in PHASES}
    review_state = {key: review.get(key, "NOT_ASSESSED") for key in ("convergence", "reconstruction")}
    if review_state["reconstruction"] == "PASS":
        if any(phase_results[phase][0] != "PASS" for phase in ("initial", "rebuild")):
            review_state["reconstruction"] = "BLOCKED"
        else:
            replayed = [evidence["rebuild"]["results"][host][key]
                        for host, row in evidence["initial"]["results"].items()
                        for key, item in row.items() if key != BOOT_ID and item["status"] == "PASS"]
            if not replayed or any(item["status"] != "PASS" for item in replayed):
                review_state["reconstruction"] = "FAIL"

    resolved = {}

    def grade_component(name):
        if name in resolved:
            return resolved[name]
        component = components[name]
        prerequisites = [grade_component(ref) for ref in component.get("after", [])]
        checks = []
        counted = False
        if any(item["status"] == "FAIL" or item["reason"] == "prerequisite_failed" for item in prerequisites):
            status, reason = "NOT_ASSESSED", "prerequisite_failed"
            counted = True
        elif any(item["status"] != "PASS" for item in prerequisites):
            status, reason = "BLOCKED", "prerequisite_unavailable"
        elif "review" in component:
            key = component["review"]
            status = review_state.get(key, review.get(key, "NOT_ASSESSED"))
            reason = "operator_review"
        else:
            phase = component.get("phase", "initial")
            phase_status, phase_reason = phase_results[phase]
            if phase_status == "NOT_ASSESSED" or phase_reason in {
                "unchanged_boot_id", "inconsistent_topology", "inconsistent_session", "missing_boot_id"
            }:
                status, reason = phase_status, phase_reason
            else:
                for key in component["checks"]:
                    probe = rubric["probes"][key]
                    for host in probe["hosts"]:
                        check = evidence[phase]["results"][host][key]
                        checks.append({"id": key, "host": host, "title": probe["label"], **check})
                outcomes = {check["status"] for check in checks}
                status = "BLOCKED" if "BLOCKED" in outcomes else "FAIL" if "FAIL" in outcomes else "PASS"
                reason = "native_checks"
        counted = counted or status in ("PASS", "FAIL")
        result = {"id": name, "title": component["title"], "status": status, "reason": reason,
                  "points": component["points"], "earned": component["points"] if status == "PASS" else 0,
                  "resolved": counted, "checks": checks}
        resolved[name] = result
        return result

    criteria = []
    for criterion in rubric["criteria"]:
        results = [grade_component(c["id"]) for c in criterion["components"]]
        statuses = {result["status"] for result in results}
        earned = sum(result["earned"] for result in results)
        points = sum(result["points"] for result in results)
        status = ("PASS" if statuses == {"PASS"} else "BLOCKED" if "BLOCKED" in statuses
                  else "NOT_ASSESSED" if any(not result["resolved"] for result in results) else "FAIL")
        criteria.append({**criterion, "components": results, "status": status, "earned": earned, "points": points,
                         "partial": 0 < earned < points})
    complete = (all(status == "PASS" for status, _ in phase_results.values())
                and all(status in {"PASS", "FAIL"} for status in review_state.values())
                and all(item["resolved"] for item in resolved.values()))
    earned = sum(item["earned"] for item in criteria)
    return {"schema": 2, "exam": rubric["exam"], "title": rubric["title"], "total": 300,
            "status": "COMPLETE" if complete else "INCOMPLETE", "score": earned if complete else None,
            "confirmed_points": earned, "assessed_points": sum(item["points"] for item in resolved.values() if item["resolved"]),
            "phases": {phase: {"status": status, "reason": reason} for phase, (status, reason) in phase_results.items()},
            "replay": review_state, "criteria": criteria}
