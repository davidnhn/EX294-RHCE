import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "files"))
from verify_exports import verify_exports


SHARE = "/srv/ex294-share16"
CLIENTS = ["192.168.56.11", "192.168.56.12"]
VALID = "".join(f"{SHARE} {client}(sync,wdelay,sec=sys,ro,secure,root_squash,no_all_squash)\n"
                for client in CLIENTS)


class ActiveExportTests(unittest.TestCase):
    def test_exact_clients_and_options_are_accepted(self):
        verify_exports(VALID + f"{SHARE}-autre *(rw,no_root_squash)\n", SHARE, CLIENTS)

    def test_mounting_ro_on_the_client_does_not_prove_a_read_only_export(self):
        mounts = [f"nfs.ex294.test:{SHARE} nfs4 ro,relatime,vers=4.2" for _ in CLIENTS]
        self.assertTrue(all("ro" in line.split()[2].split(",") for line in mounts))
        server = VALID.replace(",ro,", ",rw,", 1)
        with self.assertRaisesRegex(ValueError, "exporté en ro"):
            verify_exports(server, SHARE, CLIENTS)

    def test_repeated_security_flavor_cannot_grant_write_or_bypass_root_squash(self):
        for weaker in ("rw", "no_root_squash"):
            with self.subTest(weaker=weaker), self.assertRaises(ValueError):
                verify_exports(VALID.replace(",no_all_squash)", f",sec=krb5,{weaker})", 1), SHARE, CLIENTS)

    def test_extra_clients_and_networks_are_rejected(self):
        for client in ("*", "192.168.56.0/24", "192.168.56.13", "@all", CLIENTS[0]):
            with self.subTest(client=client), self.assertRaisesRegex(ValueError, "Client inattendu"):
                verify_exports(VALID + f"{SHARE} {client}(ro,root_squash)\n", SHARE, CLIENTS)

    def test_root_squash_and_each_client_are_required(self):
        with self.assertRaisesRegex(ValueError, "root_squash"):
            verify_exports(VALID.replace("root_squash", "no_root_squash", 1), SHARE, CLIENTS)
        with self.assertRaisesRegex(ValueError, "Clients manquants"):
            verify_exports(VALID.splitlines()[0], SHARE, CLIENTS)

    def test_parent_and_subdirectory_exports_are_rejected(self):
        for path in ("/", "/srv", f"{SHARE}/subdirectory"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "chevauchant"):
                verify_exports(VALID + f"{path} *(rw,crossmnt,no_root_squash)\n", SHARE, CLIENTS)
