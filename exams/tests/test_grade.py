"""Vérifier le calcul et les refus sur des observations synthétiques."""

import contextlib
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grade
from grading import BOOT_ID, PHASES, evaluate, native_probes, read_json, review_checks, snapshot, substitute, validate
from native import observation_result


PROOF = {"vault_sha256": "a" * 64, "lvm_disk": "/dev/disk/by-id/lab-example",
         "ex294parcel_sha256": "1" * 64, "ex294review_sha256": "2" * 64,
         "parcel_key_fingerprint": "SHA256:" + "A" * 43, "parcel_repo_url": "file:///srv/lab-rpm"}
SUBMISSION = "b" * 64
TOPOLOGY = {host: {"ansible_host": f"192.168.56.{number}", "ansible_user": "automation", "ansible_port": 22}
            for number, host in enumerate(("web01", "web02", "infra01"), 11)}
SENSITIVE = "JETON_SYNTHETIQUE_A_NE_JAMAIS_REPRODUIRE_aa88"


def example(expect, key):
    if "stdout" in expect:
        return expect["stdout"]
    if "regex" in expect:
        if "(?: empty)?" in expect["regex"]:
            return expect["regex"].replace("(?: empty)?", "")
        if expect["regex"].startswith("root:") and expect["regex"].endswith(" directory"):
            return expect["regex"]
        examples = {"tree-rpm": "tree 2.1.0-1.el10 x86_64", "httpd-rpm": "httpd 2.4.63-1.el10 x86_64",
                    "group-entry": "ex294svc02:x:30002:ex294exam02",
                    "parcel-ingest": "parcel_ingest:x:28701:", "parcel-audit": "parcel_audit:x:28702:",
                    "parcel-drop": "parcel_drop:x:28703:"}
        return examples.get(key, f"<!doctype html>\n<h1>Projet 13 {key.split('-')[-1]}</h1>\n")
    if "sha256" in expect:
        return PROOF[expect["sha256"]] + "  /etc/ex294-vault-proof"
    if "json" in expect:
        return json.dumps(expect["json"])
    if "ini" in expect:
        section, option, value = expect["ini"]
        return f"[{section}]\n{option} = {value}"
    if "nfs" in expect or "nfs4" in expect:
        return f"{expect.get('nfs', expect.get('nfs4'))[0]} nfs4 ro,relatime"
    if "addresses" in expect:
        return "\n".join(f"{address} {kind} nfs.ex294.test"
                         for address in expect["addresses"] for kind in ("STREAM", "DGRAM", "RAW"))
    if "cron" in expect:
        return "# tâche EX294\n*/5 * * * * " + " ".join(expect["cron"])
    if "selinux-port" in expect:
        return "http_port_t  tcp  80, 443, 18094"
    if "sudo" in expect:
        return "Sudoers entry:\n    RunAsUsers: root\n    Options: !authenticate\n    Commands:\n\t" + expect["sudo"]
    return " ".join(expect.get("tokens", []))


class Fixture:
    def __init__(self, exam):
        self.rubric = read_json(grade.EXAMS / f"exam-{exam}/rubric.json")
        self.components = validate(self.rubric, exam)
        self.review = {meta["review"]: "PASS" for meta in self.components.values() if "review" in meta}
        self.raw = {}
        self.removed = set()
        self.process = {}
        for phase in PHASES:
            self.raw[phase] = {host: {} for host in self.rubric["hosts"]}
            for key, probe in native_probes(self.rubric).items():
                expect = substitute(probe["expect"], TOPOLOGY, PROOF)
                for host in probe["hosts"]:
                    output = str(uuid.uuid4()) if key == BOOT_ID else example(expect, key)
                    self.raw[phase][host][key] = {"rc": expect.get("rc", 0), "stdout": output}

    def evidence(self, session=None):
        return {phase: snapshot(self.rubric, phase, SUBMISSION, TOPOLOGY, self.raw[phase], PROOF,
                                self.process.get(phase, "ok"), session)
                for phase in PHASES if phase not in self.removed}

    def report(self):
        return evaluate(self.rubric, self.components, self.evidence(), self.review)

    def mutate(self, key, host, stdout="", rc=1, phase="initial"):
        self.raw[phase][host][key] = {"rc": rc, "stdout": stdout}


def component(report, name):
    return next(item for criterion in report["criteria"] for item in criterion["components"] if item["id"] == name)


class GradingTests(unittest.TestCase):
    def test_validate_all_rubrics(self):
        self.assertTrue({"01", "02", "03", "04", "05"} <= set(grade.discover()))
        for exam in grade.discover():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                report = evaluate(fixture.rubric, fixture.components, {}, {})
                self.assertIsNone(report["score"])
                self.assertEqual(0, report["confirmed_points"])

    def test_complete_and_partial_probe_sets(self):
        fixture = Fixture("01")
        fixture.mutate("id-web01", "web01", "alias-inattendu", 0)
        report = fixture.report()
        self.assertEqual(290, report["score"])
        self.assertTrue(report["criteria"][0]["partial"])
        self.assertEqual("FAIL", component(report, "id-web01")["status"])
        self.assertEqual("PASS", component(report, "id-web02")["status"])

    def test_empty_file_removes_content_points_without_losing_valid_attributes(self):
        fixture = Fixture("02")
        fixture.mutate("conf", "web01", "", 0)
        fixture.mutate("conf-attr", "web01", "root:root 644 regular empty file", 0)
        report = fixture.report()
        self.assertEqual(285, report["score"])
        self.assertEqual("PASS", component(report, "config-attributes")["status"])

    def test_complete_exam_has_full_score(self):
        for exam in grade.discover():
            with self.subTest(exam=exam):
                report = Fixture(exam).report()
                self.assertEqual(300, report["score"])
                self.assertTrue(all(criterion["objectives"] and criterion["projects"] for criterion in report["criteria"]))

    def test_return_value_and_proof(self):
        self.assertEqual("PASS", observation_result({"rc": 1, "stdout": ""}, {"rc": 1}, PROOF)[0])
        self.assertEqual("PASS", observation_result({"rc": 0, "stdout": PROOF["vault_sha256"] + "  privé"},
                                                    {"sha256": "vault_sha256"}, PROOF)[0])
        self.assertEqual("FAIL", observation_result({"rc": 0, "stdout": "bad"}, {"sha256": "vault_sha256"}, PROOF)[0])

    def test_missing_proof_is_explicit(self):
        result = observation_result({"rc": 0, "stdout": ""}, {"sha256": "vault_sha256"}, {})
        self.assertEqual(("BLOCKED", "missing_operator_proof"), result)
        fixture = Fixture("03")
        first = snapshot(fixture.rubric, "initial", SUBMISSION, TOPOLOGY, fixture.raw["initial"], {}, "ok")
        self.assertEqual("operator_prerequisite", first["results"]["infra01"]["lvm-layout"]["reason"])

    def test_no_candidate_criterion_passes_is_a_real_zero(self):
        for exam in grade.discover():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                for observations in fixture.raw.values():
                    for row in observations.values():
                        for key in row.keys() - {BOOT_ID}:
                            if not fixture.rubric["probes"][key].get("operator"):
                                row[key] = {"rc": 99, "stdout": ""}
                fixture.review = dict.fromkeys(fixture.review, "FAIL")
                report = fixture.report()
                self.assertEqual(("COMPLETE", 0), (report["status"], report["score"]))

    def test_missing_host_is_blocked(self):
        fixture = Fixture("01")
        del fixture.raw["initial"]["web01"]
        fixture.process["initial"] = "transport"
        report = fixture.report()
        self.assertIsNone(report["score"])
        result = component(report, "id-web01")
        self.assertEqual("BLOCKED", result["status"])
        self.assertEqual("missing_host", result["checks"][0]["reason"])

    def test_collection_rebuilds_trusted_inventory_from_addresses_only(self):
        fixture = Fixture("01")
        unsafe = {host: {**values, "ansible_connection": "local", "ansible_ssh_common_args": SENSITIVE}
                  for host, values in TOPOLOGY.items()}
        inventory = {"_meta": {"hostvars": unsafe}, "all": {"children": ["managed"]},
                     "managed": {"children": ["webservers", "infrastructure"]},
                     "webservers": {"hosts": ["web01", "web02"]}, "infrastructure": {"hosts": ["infra01"]}}

        def fake_invoke(argv, timeout, capture=False):
            if argv[0] == "ansible-inventory":
                return 0, json.dumps(inventory)
            path = Path(argv[argv.index("-i") + 1])
            self.assertNotIn(SENSITIVE, path.read_text(encoding="utf-8"))
            managed = read_json(path)["all"]["children"]["managed"]
            self.assertEqual("ssh", managed["vars"]["ansible_connection"])
            self.assertEqual(TOPOLOGY["infra01"], managed["children"]["infrastructure"]["hosts"]["infra01"])
            return 4, None

        with patch.object(grade, "invoke", side_effect=fake_invoke):
            topology, raw, process = grade.collect(fixture.rubric, Path("trusted.yml"), {}, 30)
        self.assertEqual((TOPOLOGY, {}, "transport"), (topology, raw, process))

    def test_missing_probe_is_blocked(self):
        fixture = Fixture("02")
        del fixture.raw["initial"]["web01"]["uid"]
        report = fixture.report()
        self.assertIsNone(report["score"])
        self.assertEqual("BLOCKED", component(report, "uid")["status"])

    def test_timed_out_probe_is_blocked(self):
        fixture = Fixture("02")
        fixture.raw["initial"]["web01"]["uid"] = {"status": "BLOCKED"}
        report = fixture.report()
        self.assertIsNone(report["score"])
        self.assertEqual("unavailable_probe", component(report, "uid")["checks"][0]["reason"])

    def test_wrong_lvm_source_denies_witness_even_when_text_is_correct(self):
        fixture = Fixture("03")
        fixture.mutate("xfs-mounted", "infra01")
        report = fixture.report()
        self.assertEqual(276, report["score"])  # Montage 10, témoin 8, son rejeu 6.
        self.assertEqual("prerequisite_failed", component(report, "witness")["reason"])
        self.assertEqual("PASS", component(report, "ext4")["status"])

    def test_active_swap_without_fstab_only_loses_persistence(self):
        fixture = Fixture("03")
        fixture.mutate("swap-fstab", "infra01")
        report = fixture.report()
        self.assertEqual(292, report["score"])
        self.assertEqual("PASS", component(report, "swap-effective")["status"])

    def test_service_active_but_disabled(self):
        fixture = Fixture("01")
        fixture.mutate("httpd-enabled", "web01", "disabled", 1)
        report = fixture.report()
        self.assertEqual(290, report["score"])
        self.assertEqual("PASS", component(report, "http-active")["status"])

    def test_service_enabled_but_stopped(self):
        fixture = Fixture("02")
        fixture.mutate("httpd-active", "web02", "inactive", 3)
        report = fixture.report()
        self.assertEqual(285, report["score"])
        self.assertEqual("PASS", component(report, "http-enabled")["status"])

    def test_firewall_runtime_only(self):
        fixture = Fixture("04")
        fixture.mutate("firewall-permanent", "web01", "no", 1)
        report = fixture.report()
        self.assertEqual(292, report["score"])
        self.assertEqual("PASS", component(report, "firewall-live")["status"])

    def test_wrong_zone_despite_correct_rules(self):
        fixture = Fixture("02")
        fixture.mutate("zone-interface", "web01")
        report = fixture.report()
        self.assertEqual(280, report["score"])
        self.assertEqual("PASS", component(report, "firewall-live")["status"])
        self.assertEqual("NOT_ASSESSED", component(report, "http-network")["status"])

    def test_rw_export_with_ro_client(self):
        fixture = Fixture("03")
        fixture.mutate("nfs-exports", "infra01")
        report = fixture.report()
        self.assertEqual(288, report["score"])
        self.assertEqual("PASS", component(report, "nfs-fixed")["status"])

    def test_wrong_nfs_address(self):
        fixture = Fixture("05")
        fixture.mutate("nfs-dns", "web02", "192.168.56.99 STREAM nfs.ex294.test", 0)
        self.assertEqual(292, fixture.report()["score"])

    def test_permissive_sudo_while_positive_operation_succeeds(self):
        fixture = Fixture("05")
        fixture.mutate("sudo-policy", "infra01", "Sudoers entry:\nRunAsUsers: root\nCommands:\nALL", 0)
        report = fixture.report()
        self.assertEqual(287, report["score"])
        self.assertEqual("PASS", component(report, "sudo-success")["status"])

    def test_vault_wrong_hash_does_not_disclose_values(self):
        fixture = Fixture("04")
        fixture.mutate("vault-hash", "infra01", SENSITIVE, 0)
        report = fixture.report()
        self.assertEqual(280, report["score"])
        self.assertEqual("PASS", component(report, "vault-mode")["status"])
        self.assertNotIn(SENSITIVE, json.dumps(fixture.evidence()))
        self.assertNotIn(PROOF["vault_sha256"], json.dumps(report))

    def test_archive_bad_member_only_removes_archive_points(self):
        fixture = Fixture("02")
        fixture.mutate("archive", "infra01")
        report = fixture.report()
        self.assertEqual(275, report["score"])
        self.assertEqual("PASS", component(report, "timer")["status"])

    def test_sysctl_only_active(self):
        fixture = Fixture("05")
        fixture.mutate("swappiness-persistent", "infra01")
        report = fixture.report()
        self.assertEqual(294, report["score"])
        self.assertEqual("PASS", component(report, "sysctl-live")["status"])

    def test_boot_proof_absent(self):
        fixture = Fixture("03")
        fixture.removed.add("reboot")
        report = fixture.report()
        self.assertIsNone(report["score"])
        self.assertEqual("NOT_ASSESSED", report["phases"]["reboot"]["status"])

    def test_identical_boot_id_is_not_a_valid_reboot(self):
        fixture = Fixture("03")
        fixture.raw["reboot"]["web01"][BOOT_ID] = fixture.raw["initial"]["web01"][BOOT_ID]
        report = fixture.report()
        self.assertIsNone(report["score"])
        self.assertEqual("unchanged_boot_id", report["phases"]["reboot"]["reason"])

    def test_real_boot_but_state_disappears(self):
        fixture = Fixture("05")
        fixture.mutate("nfs-fixed", "web01", phase="reboot")
        report = fixture.report()
        self.assertEqual(292, report["score"])
        self.assertEqual("FAIL", component(report, "nfs-reboot")["status"])

    def test_missing_requested_deliverable_after_confirmed_review(self):
        fixture = Fixture("04")
        fixture.review["collection-use"] = "FAIL"
        self.assertEqual(284, fixture.report()["score"])
        fixture.review.pop("collection-use")
        self.assertIsNone(fixture.report()["score"])

    def test_failed_reconstruction_independent_of_initial_state(self):
        fixture = Fixture("01")
        fixture.mutate("front", "web02", phase="rebuild")
        report = fixture.report()
        self.assertEqual(285, report["score"])
        self.assertEqual("FAIL", report["replay"]["reconstruction"])
        self.assertEqual("PASS", component(report, "front")["status"])

    def test_trusted_convergence_log_separates_changes_from_transport(self):
        complete = "PLAY RECAP ********\n" + "\n".join(
            f"{host} : ok=2 changed=0 unreachable=0 failed=0 skipped=0 rescued=0 ignored=0" for host in TOPOLOGY)
        with tempfile.TemporaryDirectory() as work:
            log = Path(work) / "replay.log"
            for text, expected in ((complete, "PASS"), (complete.replace("changed=0", "changed=1", 1), "FAIL"),
                                   (complete.replace("unreachable=0", "unreachable=1", 1), "BLOCKED"),
                                   (complete.rsplit("\n", 1)[0], "BLOCKED")):
                with self.subTest(expected=expected):
                    log.write_text(text, encoding="utf-8")
                    self.assertEqual(expected, grade.convergence_verdict(log))

    def test_live_cli_exam_mode_keeps_details_private(self):
        fixture = Fixture("04")
        fixture.mutate("vault-hash", "infra01", SENSITIVE, 0)
        out, err = StringIO(), StringIO()
        with tempfile.TemporaryDirectory() as work:
            report, saved, proof = [Path(work) / name for name in ("report.json", "phase.json", "proof.json")]
            proof.write_text(json.dumps(PROOF), encoding="utf-8")
            session = Path(work) / "session.json"
            self.assertEqual(0, grade.main(["04", "--open-session", str(session), "--submission", SUBMISSION,
                                             "--proof", str(proof)]))
            with patch.object(grade, "collect", return_value=(TOPOLOGY, fixture.raw["initial"], "ok")):
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    code = grade.main(["04", "--record", str(saved), "--submission", SUBMISSION,
                                       "--report", str(report), "--proof", str(proof), "--session", str(session)])
            self.assertEqual(2, code)
            self.assertIsNone(read_json(report)["score"])
            self.assertNotIn("criteria", read_json(report))
            for text in (saved.read_text(encoding="utf-8"), report.read_text(encoding="utf-8"), out.getvalue(), err.getvalue()):
                self.assertNotIn(SENSITIVE, text)
                self.assertNotIn(PROOF["vault_sha256"], text)

    def test_cli_combines_three_private_phases_and_writes_final_report(self):
        fixture = Fixture("05")
        with tempfile.TemporaryDirectory() as work:
            directory = Path(work)
            session = grade.new_session("05", SUBMISSION, PROOF)
            grade.write_private(directory / "session.json", session)
            for phase, result in fixture.evidence(session).items():
                grade.write_private(directory / f"{phase}.json", result)
            grade.write_private(directory / "review.json", {
                "schema": 2, "exam": "05", "submission_sha256": SUBMISSION, "checks": fixture.review,
                "session_id": session["session_id"],
            })
            report = directory / "report.json"
            with contextlib.redirect_stdout(StringIO()) as output:
                status = grade.main(["05", "--submission", SUBMISSION, "--evaluate", work, "--mode", "correction",
                                     "--session", str(directory / "session.json"),
                                     "--review", str(directory / "review.json"), "--report", str(report)])
            self.assertEqual(0, status)
            self.assertIn("300/300", output.getvalue())
            self.assertEqual(("COMPLETE", 300), (read_json(report)["status"], read_json(report)["score"]))
            self.assertNotIn(session["reference"], report.read_text(encoding="utf-8"))

    def test_session_and_operator_inputs_cannot_be_mixed(self):
        fixture = Fixture("04")
        session = grade.new_session("04", SUBMISSION, PROOF)
        other = grade.new_session("04", SUBMISSION, PROOF)
        saved = fixture.evidence(session)["reboot"]
        with self.assertRaisesRegex(ValueError, "incohérente"):
            grade.validate_snapshot(saved, fixture.rubric, "reboot", SUBMISSION, other)
        with self.assertRaisesRegex(ValueError, "modifiées"):
            grade.validate_session(session, "04", SUBMISSION, {**PROOF, "vault_sha256": "c" * 64})

    def test_receipt_requires_same_session_and_actual_return_code(self):
        session = grade.new_session("05", SUBMISSION, PROOF)
        with tempfile.TemporaryDirectory() as directory:
            log = Path(directory) / "replay.log"
            log.write_text("PLAY RECAP\n" + "\n".join(
                f"{host} : ok=2 changed=0 unreachable=0 failed=0 skipped=0 rescued=0 ignored=0"
                for host in TOPOLOGY), encoding="utf-8")
            for rc, expected in ((0, "PASS"), (2, "FAIL"), (4, "BLOCKED")):
                receipt = grade.convergence_receipt(log, session, rc)
                self.assertEqual(set(TOPOLOGY), set(receipt["targets"]))
                self.assertEqual(expected, grade.receipt_verdict(receipt, session))
        with self.assertRaisesRegex(ValueError, "incohérent"):
            grade.receipt_verdict(receipt, grade.new_session("05", SUBMISSION, PROOF))

    def test_probe_tool_missing_differs_from_candidate_package_missing(self):
        fixture = Fixture("01")
        fixture.mutate("tree-rpm", "infra01", rc=127)
        self.assertIsNone(fixture.report()["score"])
        self.assertEqual("unavailable_tool", component(fixture.report(), "tree")["checks"][0]["reason"])
        fixture = Fixture("01")
        fixture.mutate("http-config", "web01", rc=127)
        self.assertEqual("FAIL", component(fixture.report(), "http-active")["status"])

    def test_lost_enablement_after_reboot(self):
        cases = (("01", "httpd-enabled", "web01", "http-reboot"), ("02", "crond-enabled", "infra01", "scheduler-reboot"),
                 ("03", "autofs-enabled", "web02", "mounted-reboot"), ("04", "http-check-enabled", "web01", "vhost-reboot"),
                 ("05", "chronyd-enabled", "web02", "baseline-reboot"))
        for exam, probe, host, name in cases:
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                fixture.mutate(probe, host, "disabled", 1, "reboot")
                report = fixture.report()
                item = component(report, name)
                self.assertEqual("FAIL", item["status"])
                self.assertEqual(300 - item["points"], report["score"])

    def test_reservation_is_an_operator_prerequisite(self):
        fixture = Fixture("03")
        fixture.mutate("lvm-reservation", "infra01")
        report = fixture.report()
        self.assertIsNone(report["score"])
        self.assertEqual("BLOCKED", component(report, "layout")["status"])

    def test_invalid_rubric_types_and_unknown_references(self):
        fixture = Fixture("01")
        mutations = {"points": True, "checks": ["absente"], "phase": "inventee", "after": ["inconnue"]}
        for key, value in mutations.items():
            with self.subTest(key=key):
                rubric = deepcopy(fixture.rubric)
                rubric["criteria"][0]["components"][0][key] = value
                with self.assertRaises(ValueError):
                    validate(rubric, "01")
        with self.assertRaisesRegex(ValueError, "inconnue"):
            review_checks({"schema": 1, "exam": "01", "submission_sha256": SUBMISSION,
                           "checks": {"inconnue": "PASS"}}, fixture.rubric, fixture.components, SUBMISSION)

    def test_duplicate_and_cyclic_components(self):
        fixture = Fixture("03")
        rubric = deepcopy(fixture.rubric)
        rubric["criteria"][0]["components"][1]["id"] = rubric["criteria"][0]["components"][0]["id"]
        with self.assertRaisesRegex(ValueError, "double"):
            validate(rubric, "03")
        components = fixture.rubric["criteria"][0]["components"]
        components[0]["after"] = [components[1]["id"]]
        components[1]["after"] = [components[0]["id"]]
        with self.assertRaisesRegex(ValueError, "cyclique"):
            validate(fixture.rubric, "03")

    def test_json_duplicate_keys_refused(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "rubric.json"
            path.write_text('{"schema": 1, "schema": 2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "dupliquée"):
                read_json(path)

    def test_grader_rejects_lvm_reservation_action(self):
        fixture = Fixture("03")
        fixture.rubric["probes"]["lvm-layout"]["argv"] = ["/dev/disk/by-id/lab-example"]
        with self.assertRaisesRegex(ValueError, "Sonde"):
            validate(fixture.rubric, "03")

    def test_unknown_hosts_and_probe_ids_refused(self):
        fixture = Fixture("05")
        fixture.raw["initial"]["web01"]["foreign"] = {"rc": 0, "stdout": ""}
        with self.assertRaisesRegex(ValueError, "inconnue"):
            fixture.report()
        del fixture.raw["initial"]["web01"]["foreign"]
        fixture.raw["initial"]["unknown"] = {}
        with self.assertRaisesRegex(ValueError, "inconnu"):
            fixture.report()

    def test_saved_evidence_wrong_phase_submission_or_reason_refused(self):
        fixture = Fixture("04")
        saved = fixture.evidence()["initial"]
        for phase, submission in (("reboot", SUBMISSION), ("initial", "3" * 64)):
            with self.assertRaisesRegex(ValueError, "incohérente"):
                grade.validate_snapshot(saved, fixture.rubric, phase, submission)
        saved["results"]["infra01"]["vault-hash"]["status"] = "FAIL"
        with self.assertRaisesRegex(ValueError, "incohérent"):
            grade.validate_snapshot(saved, fixture.rubric, "initial", SUBMISSION)

    @unittest.skipUnless(sys.platform.startswith("linux"), "collecte Ansible Linux")
    def test_global_timeout_and_no_process_stderr(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            grade.invoke([sys.executable, "-c", "import time; time.sleep(20)"], timeout=0.1)
        status, stdout = grade.invoke([sys.executable, "-c", f"import sys; sys.stderr.write({SENSITIVE!r}); sys.exit(4)"],
                                      timeout=4)
        self.assertEqual((4, None), (status, stdout))


if __name__ == "__main__":
    unittest.main()
