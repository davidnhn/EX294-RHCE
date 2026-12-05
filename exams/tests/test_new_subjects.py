"""Matrice de mutations propre aux sujets 06 à 08."""

import json
from pathlib import Path
import re
import unittest

from test_grade import Fixture, component


CASES = {
    "06": {"probe": "relay-web01", "host": "web01", "item": "relays", "blocked_review": "vscode-container",
           "missing_review": "collection-use", "dependent": "notice", "loss": 33,
           "reboot_probe": "front", "reboot_host": "web01"},
    "07": {"probe": "xfs", "host": "infra01", "item": "xfs", "blocked_review": "storage-exclusions",
           "missing_review": "role-reuse", "dependent": "backup", "loss": 30,
           "reboot_probe": "swap-fstab", "reboot_host": "infra01"},
    "08": {"probe": "nfs-kernel", "host": "web01", "item": "nfs-source", "blocked_review": "system-role-use",
           "missing_review": "installed-role", "dependent": "nfs-read", "loss": 30,
           "reboot_probe": "sysctl-live", "reboot_host": "infra01"},
}


class SubjectMutationTests(unittest.TestCase):
    def test_self_assessment_points_match_all_operator_reviews(self):
        exams = Path(__file__).resolve().parents[1]
        for exam, points in {"06": 248, "07": 75, "08": 166}.items():
            with self.subTest(exam=exam):
                directory = exams / f"exam-{exam}"
                rubric = json.loads((directory / "rubric.json").read_text(encoding="utf-8"))
                expected = {
                    item["review"]: item["points"]
                    for task in rubric["criteria"] for item in task["components"] if "review" in item
                }
                rows = re.findall(r"^\| `([^\s`]+)` \|.*\| (\d+) \|$",
                                  (directory / "self-assessment.md").read_text(encoding="utf-8"), re.MULTILINE)
                self.assertEqual(len(expected), len(rows))
                self.assertEqual(expected, {review: int(value) for review, value in rows})
                self.assertEqual(points, sum(expected.values()))

    def test_partial_score_and_failed_dependency(self):
        for exam, case in CASES.items():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                fixture.mutate(case["probe"], case["host"])
                if exam == "06":
                    fixture.review["collection-use"] = "FAIL"
                report = fixture.report()
                self.assertEqual(300 - case["loss"], report["score"])
                self.assertEqual("FAIL", component(report, case["item"])["status"])
                self.assertEqual("prerequisite_failed", component(report, case["dependent"])["reason"])

    def test_missing_probe_and_unreachable_host(self):
        for exam, case in CASES.items():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                fixture.raw["initial"][case["host"]].pop(case["probe"])
                report = fixture.report()
                self.assertIsNone(report["score"])
                self.assertEqual("missing_probe", component(report, case["item"])["checks"][0]["reason"])
                del fixture.raw["initial"][case["host"]]
                fixture.process["initial"] = "transport"
                report = fixture.report()
                self.assertIsNone(report["score"])
                self.assertEqual("transport", report["phases"]["initial"]["reason"])

    def test_phases_really_measure_loss_and_failed_rebuild(self):
        for exam, case in CASES.items():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                fixture.mutate(case["reboot_probe"], case["reboot_host"], phase="reboot")
                report = fixture.report()
                self.assertEqual("FAIL", component(report, "reboot")["status"])
                self.assertEqual(300 - component(report, "reboot")["points"], report["score"])
                fixture = Fixture(exam)
                fixture.mutate(case["probe"], case["host"], phase="rebuild")
                report = fixture.report()
                self.assertEqual("FAIL", report["replay"]["reconstruction"])
                self.assertEqual(300 - component(report, "reconstruction")["points"], report["score"])

    def test_missing_deliverable_and_unavailable_operator_proof(self):
        for exam, case in CASES.items():
            with self.subTest(exam=exam):
                fixture = Fixture(exam)
                fixture.review[case["missing_review"]] = "FAIL"
                report = fixture.report()
                self.assertEqual("COMPLETE", report["status"])
                self.assertLess(report["score"], 300)
                fixture.review[case["blocked_review"]] = "BLOCKED"
                self.assertIsNone(fixture.report()["score"])

    def test_vault_rpm_and_wrong_nfs_version_mutations(self):
        fixture = Fixture("07")
        fixture.mutate("hash-ex294parcel", "infra01", "f" * 64, 0)
        report = fixture.report()
        self.assertEqual(288, report["score"])
        self.assertEqual("PASS", component(report, "vault-use")["status"])
        fixture = Fixture("07")
        fixture.mutate("repo-url", "web01", "[ex294-parcel]\nbaseurl=file:///srv/unapproved", 0)
        self.assertEqual(290, fixture.report()["score"])
        fixture = Fixture("08")
        fixture.mutate("nfs-kernel", "web01", "192.168.56.13:/srv/sillage-feed nfs ro,vers=3", 0)
        self.assertEqual(270, fixture.report()["score"])


if __name__ == "__main__":
    unittest.main()
