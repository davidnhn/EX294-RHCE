import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solution" / "files"))
import inspect_disk as storage

ALIAS = "/dev/disk/by-id/ata-EX294"
PART = "/dev/sdb1"


class InspectionTests(unittest.TestCase):
    def setUp(self):
        self.root = {"path": "/dev/sdb", "type": "disk", "size": 8 * 1024**3, "ro": False,
                     "mountpoints": [None], "fstype": None, "pttype": None,
                     "wwn": None, "serial": "VBOX-fixture"}
        self.pvs = []
        self.lvs = []
        self.vgs = []
        self.signatures = []
        self.link_map = {ALIAS: "/dev/sdb", ALIAS + "-part1": PART}
        self.marker = Mock()
        self.marker.exists.return_value = False
        self.marker.is_symlink.return_value = False
        self.enterContext(patch.multiple(storage, TOKEN=self.marker,
                                         require_lab=Mock(), disk_path=Mock(return_value="/dev/sdb"),
                                         protected_text=Mock(return_value=ALIAS)))
        self.native = self.enterContext(patch.object(storage, "output", side_effect=self.native_output))
        self.enterContext(patch.object(storage, "resolved", side_effect=lambda path: self.link_map.get(path, path)))
        self.enterContext(patch.object(storage.os.path, "exists", side_effect=lambda path: path == ALIAS + "-part1"))

    def native_output(self, program, *args):
        name = program.rstrip("s")
        reports = {"pv": self.pvs, "lv": self.lvs, "vg": self.vgs}
        if name in reports:
            return json.dumps({"report": [{name: reports[name]}]})
        if program == "lsblk":
            return json.dumps({"blockdevices": [self.root]})
        if program == "wipefs":
            self.assertIn("--no-act", args)
            return json.dumps({"signatures": self.signatures})
        self.fail(f"Appel inattendu non simulé : {program} {args}")

    def existing_vg(self, free=1024):
        self.marker.exists.return_value = True
        self.root.update(pttype="gpt", children=[{"path": PART, "type": "part", "fstype": "LVM2_member",
                                                "mountpoints": [None]}])
        self.pvs = [{"pv_name": PART, "vg_name": storage.VG}]
        self.vgs = [{"vg_name": storage.VG, "vg_extent_size": "4194304", "vg_free_count": str(free)}]

    def test_fresh_disk_reserved_with_exclusive_create(self):
        with patch.object(storage.os, "open", return_value=20) as create, \
             patch.object(storage.os, "fdopen") as stream, patch.object(storage.os, "fsync"):
            self.assertEqual(storage.reserve(ALIAS), "RESERVED")
            create.assert_called_once_with(self.marker, storage.os.O_CREAT | storage.os.O_EXCL | storage.os.O_WRONLY, 0o600)
            payload = stream.return_value.__enter__.return_value.write.call_args.args[0]
            self.assertEqual(json.loads(payload),
                             {"alias": ALIAS, "size": 8 * 1024**3, "wwn": None, "serial": "VBOX-fixture"})

    def test_unstable_alias_rejected_before_native_calls(self):
        with self.assertRaisesRegex(ValueError, "by-id"):
            storage.reserve("/dev/sdb")
        self.native.assert_not_called()

    def test_marker_requires_regular_file_root_ownership_and_exact_permissions(self):
        original = self.enterContext(patch.object(storage, "protected_text", protected_text_impl))
        for mode, uid, gid in [(0o120777, 0, 0), (0o100600, 1000, 0), (0o100600, 0, 1000), (0o100644, 0, 0)]:
            path = Mock()
            path.lstat.return_value = SimpleNamespace(st_mode=mode, st_uid=uid, st_gid=gid)
            with self.subTest(mode=mode, uid=uid, gid=gid), self.assertRaisesRegex(ValueError, "attributs inattendus"):
                original(path, 0o600)
            path.read_text.assert_not_called()

    def test_alias_or_disk_identity_mismatch_rejected_before_write(self):
        self.marker.exists.return_value = True
        record = {"alias": ALIAS, "size": 8 * 1024**3, "wwn": "0xfixture", "serial": "VBOX-fixture"}
        self.root["wwn"] = "0xfixture"
        with patch.object(storage.os, "open") as create:
            for field, value in [("alias", ALIAS + "-other"), ("serial", "VBOX-old"),
                                 ("wwn", "0xold"), ("size", 7 * 1024**3)]:
                with self.subTest(field=field), self.assertRaisesRegex(ValueError, "différente"):
                    storage.protected_text.return_value = json.dumps(dict(record, **{field: value}))
                    storage.reserve(ALIAS)
            storage.protected_text.return_value = json.dumps(record)
            self.assertEqual(storage.reserve(ALIAS), "RESERVATION_OK")
            create.assert_not_called()

    def test_missing_or_unexpected_native_data_are_rejected_before_write(self):
        valid = dict(self.root)
        without_mounts = dict(valid)
        del without_mounts["mountpoints"]
        probes = [
            ({}, "un seul disque"),
            ([], "un seul disque"),
            ({"blockdevices": []}, "un seul disque"),
            ({"blockdevices": [without_mounts]}, "métadonnées natives"),
            ({"blockdevices": [dict(valid, size="8589934592")]}, "métadonnées natives"),
            ({"blockdevices": [dict(valid, path="/dev/sdc")]}, "métadonnées natives"),
        ]
        with patch.object(storage.os, "open") as create:
            for response, message in probes:
                with self.subTest(response=response), self.assertRaisesRegex(ValueError, message):
                    self.native.side_effect = [json.dumps(response)]
                    storage.reserve(ALIAS)
            self.native.side_effect = self.native_output
            self.signatures = None
            with self.assertRaisesRegex(ValueError, "signatures wipefs"):
                storage.reserve(ALIAS)
            self.native.side_effect = [json.dumps({"blockdevices": [self.root]}), '{"report":[{}]}']
            with self.assertRaisesRegex(ValueError, "lignes du rapport pvs"):
                storage.reserve(ALIAS)
            create.assert_not_called()

    def test_corrupt_initial_state_rejected_without_writing(self):
        cases = [
            ({"ro": True}, [], "non disponible"),
            ({"mountpoints": ["/"]}, [], "non disponible"),
            ({"size": 32 * 1024**3}, [], "taille"),
            ({}, [{"type": "xfs"}], "signature"),
            ({"children": [{"type": "part"}]}, [], "signature"),
        ]
        clean = dict(self.root)
        with patch.object(storage.os, "open") as create:
            for values, signatures, message in cases:
                with self.subTest(values=values, signatures=signatures), self.assertRaisesRegex(ValueError, message):
                    self.root = dict(clean, **values)
                    self.signatures = signatures
                    storage.reserve(ALIAS)
            create.assert_not_called()

    def test_foreign_pv_or_mount_rejected_on_replay(self):
        self.existing_vg()
        with patch.object(storage.os, "open") as create:
            self.pvs.append({"pv_name": "/dev/sdc1", "vg_name": storage.VG})
            with self.assertRaisesRegex(ValueError, "autre disque"):
                storage.reserve(ALIAS)
            self.pvs.pop()
            self.root["children"][0]["mountpoints"] = ["/boot"]
            with self.assertRaisesRegex(ValueError, "montée"):
                storage.reserve(ALIAS)
            create.assert_not_called()

    def test_existing_lvm_replay_is_read_only(self):
        self.existing_vg()
        with patch.object(storage.os, "open") as create:
            self.assertEqual(storage.reserve(ALIAS, create=False), "RESERVATION_OK")
            create.assert_not_called()

    def test_missing_vg_and_insufficient_extents_are_explicit(self):
        with self.assertRaisesRegex(ValueError, "VG absent"):
            storage.plan(ALIAS, "2g")
        self.existing_vg(free=895)
        with self.assertRaisesRegex(ValueError, "896 extents nécessaires, 895 libres"):
            storage.plan(ALIAS, "2g")
        self.vgs[0]["vg_free_count"] = "896"
        self.assertIn("896 extents nécessaires", storage.plan(ALIAS, "2g"))

    def test_existing_allocations_count_only_growth(self):
        self.existing_vg(free=256)
        self.lvs = [{"lv_name": name, "vg_name": storage.VG, "lv_size": str(size),
                     "lv_path": f"/dev/{storage.VG}/{name}"}
                    for name, size in storage.desired_sizes("2g").items()]
        self.assertIn("256 extents nécessaires", storage.plan(ALIAS, "3g"))
        self.lvs[0]["lv_size"] = str(3 * 1024**3)
        with self.assertRaisesRegex(ValueError, "réduction"):
            storage.plan(ALIAS, "2g")

    def test_filesystem_geometry_is_read_from_native_superblocks(self):
        self.native.side_effect = [
            "data     =                       bsize=4096   blocks=524288, imaxpct=25\n",
            "Block count:              262144\nBlock size:               4096\n",
        ]
        self.assertEqual(storage.filesystem_bytes("xfs", "/srv/ex294-data", "/dev/example"), 2 * 1024**3)
        self.assertEqual(storage.filesystem_bytes("ext4", "/srv/ex294-ext4", "/dev/example"), 1024**3)

    def test_baseline_excludes_the_reserved_disk_and_detects_a_foreign_layout_change(self):
        elsewhere = {"path": "/dev/sda", "type": "disk",
                     "children": [{"path": "/dev/sda1", "type": "part", "partuuid": "untouched"}]}
        self.pvs = [{"pv_name": "/dev/sda1", "pv_uuid": "system-pv", "vg_name": "system", "vg_uuid": "system-vg"}]
        with patch.object(storage, "command", side_effect=lambda *args: (
            {"blockdevices": [self.root, elsewhere]} if args[0] == "lsblk"
            else json.loads(self.native_output(*args))
        )):
            before = storage.other_disks(ALIAS)
            self.root["pttype"] = "gpt"
            self.assertEqual(before, storage.other_disks(ALIAS))
            elsewhere["children"][0]["partuuid"] = "changed"
            self.assertNotEqual(before, storage.other_disks(ALIAS))
            self.assertEqual(json.loads(before)["pvs"][0]["pv_uuid"], "system-pv")


protected_text_impl = storage.protected_text


class StorageStateTests(unittest.TestCase):
    def setUp(self):
        self.sizes = storage.desired_sizes("2g")
        self.fstab = [
            {"target": "/srv/ex294-data", "source": "/dev/vg_ex294/lv_data", "fstype": "xfs", "options": "defaults"},
            {"target": "/srv/ex294-ext4", "source": "/dev/vg_ex294/lv_small", "fstype": "ext4", "options": "defaults"},
            {"target": "none", "source": "/dev/vg_ex294/lv_swap", "fstype": "swap", "options": "defaults"},
        ]
        self.mounts = {row["target"]: dict(row, options="rw") for row in self.fstab if row["target"] != "none"}
        self.active_swap = "/dev/vg_ex294/lv_swap"
        self.fs_sizes = {"xfs": self.sizes["lv_data"], "ext4": self.sizes["lv_small"]}
        self.enterContext(patch.multiple(storage, reserve=Mock(), require_pv=Mock(),
                                         vg_volumes=Mock(return_value=self.sizes.copy()),
                                         resolved=Mock(side_effect=lambda path: path)))
        self.enterContext(patch.object(storage, "output", return_value=self.active_swap))
        self.enterContext(patch.object(storage, "command", side_effect=self.findmnt))
        self.enterContext(patch.object(storage, "filesystem_bytes",
                                       side_effect=lambda fs, *_: self.fs_sizes[fs]))

    def findmnt(self, program, *args):
        self.assertEqual(program, "findmnt")
        if "--fstab" in args:
            return {"filesystems": self.fstab}
        target = args[args.index("--mountpoint") + 1]
        return {"filesystems": [self.mounts[target]]}

    def test_exact_storage_state_succeeds(self):
        self.assertIn("swap vérifiés", storage.verify(ALIAS, "2g"))
        storage.require_pv.assert_called_once_with(ALIAS)

    def test_different_runtime_device_fails(self):
        self.mounts["/srv/ex294-data"]["source"] = "/dev/other/xfs"
        with self.assertRaisesRegex(ValueError, "montage actif"):
            storage.verify(ALIAS, "2g")

    def test_wrong_lv_size_is_rejected(self):
        storage.vg_volumes.return_value["lv_data"] -= 4096
        with self.assertRaisesRegex(ValueError, "tailles LV attendues"):
            storage.verify(ALIAS, "2g")

    def test_wrong_runtime_filesystem_type_is_rejected(self):
        self.mounts["/srv/ex294-data"]["fstype"] = "ext4"
        with self.assertRaisesRegex(ValueError, "type ou options du montage"):
            storage.verify(ALIAS, "2g")

    def test_duplicate_fstab_or_short_xfs_fails(self):
        self.fstab.append(dict(self.fstab[0]))
        with self.assertRaisesRegex(ValueError, "fstab"):
            storage.verify(ALIAS, "2g")
        self.fstab.pop()
        self.fs_sizes["xfs"] -= 4096
        with self.assertRaisesRegex(ValueError, "taille du FS"):
            storage.verify(ALIAS, "2g")

    def test_fstab_swap_and_runtime_swap_are_both_required(self):
        self.fstab[-1]["options"] = "noauto"
        with self.assertRaisesRegex(ValueError, "persistante"):
            storage.verify(ALIAS, "2g")
        self.fstab[-1]["options"] = "defaults"
        storage.output.return_value = "/dev/other/swap"
        with self.assertRaisesRegex(ValueError, "inactif"):
            storage.verify(ALIAS, "2g")
