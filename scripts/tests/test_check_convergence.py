import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_convergence as convergence


def selection(*hosts):
    return f"    hosts ({len(hosts)}):\n" + "\n".join(f"      {host}" for host in hosts)


def recap(*hosts, changed=0, rescued=0, ignored=0, ok=1):
    return "PLAY RECAP ****\n" + "\n".join(
        f"{host} : ok={ok} changed={changed} unreachable=0 failed=0 skipped=0 rescued={rescued} ignored={ignored}"
        for host in hosts
    )


class ConvergenceTests(unittest.TestCase):
    def test_union_of_multiple_plays(self):
        self.assertEqual(convergence.listed_hosts(selection("a") + "\n" + selection("a", "b")), {"a", "b"})

    def test_empty_or_truncated_selection(self):
        for stdout in (selection(), "    hosts (2):\n      web01\n"):
            with self.subTest(stdout=stdout), self.assertRaises(ValueError):
                convergence.listed_hosts(stdout)

    def test_missing_host_and_unexpected_host(self):
        for hosts in (("web01",), ("web01", "web02", "infra01")):
            with self.subTest(hosts=hosts), self.assertRaisesRegex(ValueError, "hôtes manquants"):
                convergence.check_recap(recap(*hosts), {"web01", "web02"}, "test")

    def test_rescued_ignored_or_empty_work_fail_even_on_first_pass(self):
        for kwargs in ({"rescued": 1}, {"ignored": 1}, {"ok": 0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                convergence.check_recap(recap("web01", **kwargs), {"web01"}, "test", allow_changes=True)

    def test_first_pass_can_change_second_cannot(self):
        convergence.check_recap(recap("web01", changed=1), {"web01"}, "premier", allow_changes=True)
        with self.assertRaisesRegex(ValueError, "changed=1"):
            convergence.check_recap(recap("web01", changed=1), {"web01"}, "second")

    def test_declared_fleet_prevents_silent_inventory_loss(self):
        with patch.object(convergence, "reject_ambient_tags"), \
             patch.object(convergence, "run", return_value=selection("web01")) as runner:
            with self.assertRaisesRegex(ValueError, "web02"):
                convergence.converge("site.yml", "verify.yml", [], {"web01", "web02"})
            self.assertEqual(runner.call_count, 1)

    def test_verifier_selection_and_recap_must_be_complete(self):
        expected = selection("web01", "web02")
        for results in (
            [expected, selection("web01")],
            [expected, expected, (recap("web01", "web02"), 0), (recap("web01", "web02"), 0),
             (recap("web01"), 0)],
        ):
            with patch.object(convergence, "reject_ambient_tags"), patch.object(convergence, "run", side_effect=results):
                with self.assertRaisesRegex(ValueError, "web02"):
                    convergence.converge("site.yml", "verify.yml", [])

    def test_dry_runs_are_not_convergence(self):
        for arg in ("--check", "-vC", "-bC", "--tags=preflight", "--start-at-task", "-tpreflight"):
            with self.subTest(arg=arg), self.assertRaisesRegex(ValueError, "exécutions intégrales"):
                convergence.converge("site.yml", "verify.yml", [arg])

    @unittest.skipUnless(shutil.which("ansible-config"), "Ansible Core requis pour les essais de configuration")
    def test_partial_tags_from_environment_and_config_are_rejected_before_play(self):
        cases = [
            ("", {"ANSIBLE_RUN_TAGS": "preflight"}, "TAGS_RUN"),
            ("", {"ANSIBLE_SKIP_TAGS": "validation"}, "TAGS_SKIP"),
            ("run = preflight\n", {}, "TAGS_RUN"),
            ("skip = validation\n", {}, "TAGS_SKIP"),
        ]
        clean_env = {name: value for name, value in os.environ.items()
                     if name not in {"ANSIBLE_RUN_TAGS", "ANSIBLE_SKIP_TAGS"}}
        with tempfile.TemporaryDirectory() as work:
            cfg = Path(work) / "ansible.cfg"
            for content, extra_env, key in cases:
                cfg.write_text("[tags]\n" + content, encoding="utf-8")
                with self.subTest(key=key, source=extra_env or content), \
                     patch.dict(os.environ, dict(clean_env, ANSIBLE_CONFIG=str(cfg), **extra_env), clear=True), \
                     patch.object(convergence, "run") as runner:
                    with self.assertRaisesRegex(ValueError, key):
                        convergence.converge("site.yml", "verify.yml", [])
                    runner.assert_not_called()
            cfg.write_text("[tags]\nrun = all\n", encoding="utf-8")
            convergence.reject_ambient_tags(dict(clean_env, ANSIBLE_CONFIG=str(cfg), ANSIBLE_SKIP_TAGS=""))
