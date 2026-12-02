"""Exercise scoring rules without assuming that a training VM is reachable."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grade


PROOF = {"vault_sha256": "a" * 64}


class GradingTests(unittest.TestCase):
    def expected_value(self, expect):
        if "stdout" in expect:
            return expect["stdout"]
        return ""

    def test_validate_all_rubrics(self):
        for file in sorted(grade.EXAMS.glob("exam-*/rubric.json")):
            with self.subTest(file=file):
                rubric = grade.read_json(file)
                grade.validate(rubric, PROOF)
                self.assertEqual(0, grade.score(rubric, {}, PROOF)["score"])

    def test_complete_and_partial_probe_sets(self):
        rubric = grade.read_json(grade.EXAMS / "exam-01/rubric.json")
        criterion = rubric["criteria"][0]
        self.assertTrue(all("stdout" in probe["expect"] for probe in criterion["probes"]))
        observations = {}
        for probe in grade.probes_for(rubric):
            if probe["probe_id"].startswith(f"{criterion['id']}."):
                for host in probe["hosts"]:
                    observations.setdefault(host, {})[probe["probe_id"]] = {
                        "rc": 0,
                        "stdout": self.expected_value(probe["expect"]),
                    }
        self.assertEqual(criterion["points"], grade.score(rubric, observations, PROOF)["score"])
        first = next(grade.probes_for(rubric))
        observations[first["hosts"][0]][first["probe_id"]]["stdout"] = "valeur incorrecte"
        self.assertEqual(0, grade.score(rubric, observations, PROOF)["score"])

    def test_complete_exam_has_full_score(self):
        rubric = grade.read_json(grade.EXAMS / "exam-01/rubric.json")
        observations = {}
        for probe in grade.probes_for(rubric):
            output = probe["expect"].get("stdout", "tree-2.1.0" if "regex" in probe["expect"] else "")
            for host in probe["hosts"]:
                observations.setdefault(host, {})[probe["probe_id"]] = {"rc": 0, "stdout": output}
        report = grade.score(rubric, observations, PROOF)
        self.assertEqual(300, report["score"])
        self.assertTrue(all(criterion["objectives"] and criterion["checks"] for criterion in report["criteria"]))

    def test_return_value_and_proof(self):
        self.assertEqual("OK", grade.verdict({"rc": 1, "stdout": ""}, {"rc": 1}, PROOF))
        self.assertEqual("OK", grade.verdict({"rc": 0, "stdout": PROOF["vault_sha256"] + "  secret"},
                                             {"proof": "vault_sha256"}, PROOF))
        self.assertNotEqual("OK", grade.verdict({"rc": 0, "stdout": "bad"}, {"proof": "vault_sha256"}, PROOF))

    def test_missing_proof_is_explicit(self):
        rubric = grade.read_json(grade.EXAMS / "exam-04/rubric.json")
        with self.assertRaisesRegex(ValueError, "vault_sha256"):
            grade.validate(rubric, {})


if __name__ == "__main__":
    unittest.main()
