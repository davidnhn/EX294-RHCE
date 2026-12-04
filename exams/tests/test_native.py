"""Tester les interprétations natives avec des fichiers et sorties de laboratoire."""

import io
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import native
import native_probe


class NativeTests(unittest.TestCase):
    def test_archive_round_trip_and_extra_member(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "sample.tar.gz"
            for names in (["catalog.txt"], ["catalog.txt", "autre.txt"]):
                with tarfile.open(path, "w:gz") as artifact:
                    for name in names:
                        content = "Témoin\n".encode()
                        member = tarfile.TarInfo(name)
                        member.size = len(content)
                        artifact.addfile(member, io.BytesIO(content))
                if len(names) == 1:
                    native_probe.archive(path, "Témoin")
                else:
                    with self.assertRaises(ValueError):
                        native_probe.archive(path, "Témoin")

    def test_archive_corruption(self):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "truncated.tar.gz"
            with tarfile.open(path, "w:gz") as artifact:
                member = tarfile.TarInfo("catalog.txt")
                member.size = 4
                artifact.addfile(member, io.BytesIO(b"abc\n"))
            path.write_bytes(path.read_bytes()[:-7])
            with self.assertRaises(EOFError):
                native_probe.archive(path, "abc")

    def test_mount_identity_uses_device_number_and_refuses_wrong_source(self):
        with patch.object(native_probe, "device_number", side_effect=[123, 123, 123, 456]):
            with patch.object(native_probe, "command", return_value="/dev/mapper/example xfs defaults"):
                native_probe.mount("fstab", "/example", "/dev/vg/sample", "xfs")
                with self.assertRaises(ValueError):
                    native_probe.mount("fstab", "/example", "/dev/vg/sample", "xfs")

    def test_swap_alias_active_with_missing_persistence(self):
        with patch.object(native_probe, "device_number", return_value=123):
            with patch.object(native_probe, "command", side_effect=["/dev/dm-1", ""]):
                native_probe.swap("active", "/dev/vg/swap")
                with self.assertRaises(ValueError):
                    native_probe.swap("fstab", "/dev/vg/swap")

    def test_zone_checks_interface_and_overlapping_source(self):
        examples = [
            (['[{"dev":"eno2"}]', "internal", "internal public", ""], True),
            (['[{"dev":"eno2"}]', "public"], False),
            (['[{"dev":"eno2"}]', "internal", "internal public", "192.168.56.0/24"], False),
        ]
        for replies, expected in examples:
            with self.subTest(replies=replies):
                with patch.object(native_probe, "command", side_effect=replies):
                    if expected:
                        native_probe.zone("192.168.56.13")
                    else:
                        with self.assertRaises(ValueError):
                            native_probe.zone("192.168.56.13")

    def test_zone_accepts_default_when_interface_has_no_explicit_zone(self):
        replies = ['[{"dev":"eno2"}]', subprocess.CalledProcessError(2, "firewall-cmd"),
                   "internal", "internal public", ""]
        with patch.object(native_probe, "command", side_effect=replies):
            native_probe.zone("192.168.56.13")

    def test_sysctl_uses_last_active_declaration(self):
        with patch.object(native_probe, "command", return_value="# vm.swappiness=88\nvm/swappiness=20\n"):
            native_probe.sysctl_file("vm.swappiness", "20")
        with patch.object(native_probe, "command", return_value="vm.swappiness=20\nvm.swappiness=40\n"):
            with self.assertRaises(ValueError):
                native_probe.sysctl_file("vm.swappiness", "20")

    def test_nfs_source_type_and_ro_are_exact(self):
        expected = ["nfs.ex294.test:/srv/ex294-share16"]
        self.assertTrue(native.nfs_mount("nfs.ex294.test:/srv/ex294-share16 nfs4 ro,relatime", expected))
        for value in ("nfs.ex294.test:/srv/ex294-share16-else nfs4 ro",
                      "nfs.ex294.test:/srv/ex294-share16 xfs ro",
                      "nfs.ex294.test:/srv/ex294-share16 nfs4 rw,root_squash",
                      "nfs.ex294.test:/srv/ex294-share16 nfs4 ro,noauto"):
            with self.subTest(value=value):
                self.assertFalse(native.nfs_mount(value, expected))

    def test_cron_excludes_comments_and_accepts_equivalent_minutes(self):
        expected = ["root", "/usr/local/backup", "/private/data", "/private/archive"]
        self.assertTrue(native.cron_matches("0-59/5 * * * * " + " ".join(expected), expected))
        self.assertFalse(native.cron_matches("# */5 * * * * " + " ".join(expected), expected))
        self.assertFalse(native.cron_matches("*/5 * * * * user " + " ".join(expected[1:]), expected))

    def test_ini_section_and_selinux_port_ranges(self):
        self.assertFalse(native.matches("ini", "[other]\nsource=collection", ["runtime", "source", "collection"], {}))
        self.assertTrue(native.port_type("http_port_t tcp 80, 18090-18100\nother tcp 90", 18094))
        self.assertFalse(native.port_type("http_port_t tcp 80, 180940\nother tcp 18094", 18094))

    def test_vhost_name_or_alias_on_the_expected_port(self):
        config = ("*:80 is a NameVirtualHost\n"
                  "    port 80 namevhost portail.ex294.test (/etc/httpd/site.conf:1)\n"
                  "        alias aide.ex294.test\n"
                  "    port 443 namevhost aide-securisee.ex294.test (/etc/httpd/site.conf:9)")
        with patch.object(native_probe, "command", return_value=config):
            native_probe.vhost("aide.ex294.test", "80")
            with self.assertRaises(ValueError):
                native_probe.vhost("aide.ex294.test", "443")


if __name__ == "__main__":
    unittest.main()
