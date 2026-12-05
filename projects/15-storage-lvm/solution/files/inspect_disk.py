#!/usr/bin/env python3
"""Lire les métadonnées et réserver un disque dédié au laboratoire."""
import json
import os
from decimal import Decimal
from pathlib import Path
import re
import stat
import subprocess
import sys

TOKEN = Path("/etc/ex294-storage-id")
IDENTITY = Path("/etc/ex294-lab-id")
VG = "vg_ex294"
VOLUMES = {"lv_data": ("/srv/ex294-data", "xfs"),
           "lv_small": ("/srv/ex294-ext4", "ext4"), "lv_swap": ("[SWAP]", "swap")}


def need(condition, message):
    if not condition:
        raise ValueError(message)


class ToolUnavailable(Exception):
    pass


def output(*args):
    try:
        return subprocess.check_output(args, text=True, timeout=30, env=dict(os.environ, LC_ALL="C"))
    except (FileNotFoundError, PermissionError) as error:
        raise ToolUnavailable from error


def command(*args):
    return json.loads(output(*args))


def resolved(path):
    return str(Path(path).resolve())


def mounted(node):
    points = node.get("mountpoints")
    need("mountpoints" in node and (points is None or isinstance(points, list)),
         "points de montage manquants ou inattendus dans lsblk")
    return {path for path in (points or []) if path}


def report(name, columns):
    result = command(name, "--reportformat", "json", "--units", "b", "--nosuffix", "-o", columns)
    reports = result.get("report") if isinstance(result, dict) else None
    need(isinstance(reports, list) and len(reports) == 1 and isinstance(reports[0], dict),
         f"structure du rapport {name} inattendue")
    rows = reports[0].get(name[:-1])
    need(isinstance(rows, list) and all(isinstance(row, dict) for row in rows),
         f"lignes du rapport {name} manquantes ou inattendues")
    return rows


def match_alias(alias):
    need(re.fullmatch(r"/dev/disk/by-id/[A-Za-z0-9._:+-]+", alias), "lien by-id requis")


def protected_text(path, mode):
    info = path.lstat()
    need(stat.S_ISREG(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
         and stat.S_IMODE(info.st_mode) == mode, f"attributs inattendus : {path}")
    return path.read_text().strip()


def require_lab():
    need(protected_text(IDENTITY, 0o644) == "ex294-lab:infra01",
         "exécuter le contrôle sur la VM infra01 identifiée")


def disk_path(alias):
    need(Path(alias).is_symlink() and stat.S_ISBLK(os.stat(alias).st_mode), "lien bloc invalide")
    return resolved(alias)


def check_reservation(marker, identity):
    # Les réservations du lot 1 contiennent uniquement l’alias. Leur rejeu reste
    # possible sans inscrire rétroactivement l’identité d’un disque non revérifié.
    if marker.startswith("/dev/disk/by-id/"):
        need(marker == identity["alias"], "réservation différente ou invalide")
        return
    recorded = json.loads(marker)
    need(isinstance(recorded, dict) and recorded.keys() == identity.keys()
         and recorded["alias"] == identity["alias"], "réservation différente ou invalide")
    need(recorded["size"] == identity["size"], "identité du disque réservé différente (size)")
    for field in ("wwn", "serial"):
        need(recorded[field] is None or recorded[field] == identity[field],
             f"identité du disque réservé différente ({field})")


def disk_identity(alias):
    match_alias(alias)
    require_lab()
    disk = disk_path(alias)
    listing = command("lsblk", "--json", "--tree", "--paths", "--bytes", "--output",
                      "PATH,TYPE,SIZE,RO,FSTYPE,PTTYPE,MOUNTPOINTS,WWN,SERIAL", disk)
    devices = listing.get("blockdevices") if isinstance(listing, dict) else None
    need(isinstance(devices, list) and len(devices) == 1 and isinstance(devices[0], dict),
         "lsblk doit décrire un seul disque explicite")
    root = devices[0]
    need(root.get("path") == disk and type(root.get("size")) is int and isinstance(root.get("ro"), bool)
         and {"mountpoints", "fstype", "pttype", "wwn", "serial"} <= root.keys()
         and (root["mountpoints"] is None or isinstance(root["mountpoints"], list)),
         "métadonnées natives du disque manquantes ou incohérentes")
    need(root.get("type") == "disk" and not root["ro"] and not mounted(root), "disque non disponible")
    need(7 * 1024**3 <= root["size"] <= 9 * 1024**3, "taille attendue entre 7 et 9 Gio")
    identity = {"alias": alias, "size": root["size"], "wwn": root["wwn"] or None, "serial": root["serial"] or None}
    need(all(identity[field] is None or isinstance(identity[field], str) for field in ("wwn", "serial")),
         "identifiants matériels du disque inattendus")
    return root, identity


def verify_reservation(alias):
    _, identity = disk_identity(alias)
    check_reservation(protected_text(TOKEN, 0o600), identity)


def reserve(alias, create=True):
    root, identity = disk_identity(alias)
    disk = root["path"]
    reserved = TOKEN.exists() or TOKEN.is_symlink()
    if reserved:
        check_reservation(protected_text(TOKEN, 0o600), identity)

    parts = root.get("children", [])
    need(isinstance(parts, list), "liste de partitions inattendue")
    pvs = report("pvs", "pv_name,vg_name")
    lvs = report("lvs", "lv_name,vg_name,lv_path")
    partition = alias + "-part1"
    part_paths = {resolved(partition)} if os.path.exists(partition) else set()
    members = [row for row in pvs if row["vg_name"] == VG]
    need(all(resolved(row["pv_name"]) in part_paths for row in members), "VG présent sur un autre disque")

    if reserved:
        need(root.get("pttype") in (None, "", "gpt") and len(parts) <= 1, "table ou partitions inattendues")
        need(not root.get("fstype"), "signature de système de fichiers sur le disque entier")
        if parts:
            part = parts[0]
            need(part["type"] == "part" and part["path"] in part_paths
                 and not mounted(part), "partition inattendue ou montée")
            need(part.get("fstype") in (None, "", "LVM2_member"), "signature existante non LVM")
            part_pvs = [row for row in pvs if resolved(row["pv_name"]) == part["path"]]
            need(part.get("fstype") != "LVM2_member" or part_pvs, "PV invisible dans le rapport LVM")
            need(all(row["vg_name"] in ("", VG) for row in part_pvs), "PV utilisé par un autre groupe")
            volumes = {resolved(row["lv_path"]): row["lv_name"] for row in lvs if row["vg_name"] == VG}
            need(set(volumes.values()) <= set(VOLUMES), "volume inattendu dans le VG")
            for child in part.get("children", []):
                name = volumes.get(resolved(child["path"]))
                need(name in VOLUMES and child["type"] == "lvm" and not child.get("children"),
                     "volume étranger au scénario")
                target, filesystem = VOLUMES[name]
                need(child.get("fstype") in (None, "", filesystem), "format d'un volume inattendu")
                need(mounted(child) <= {target}, "volume utilisé à un emplacement inattendu")
        return "RESERVATION_OK"

    need(create, "réservation absente")
    signatures_report = command("wipefs", "--no-act", "--json", disk)
    signatures = signatures_report.get("signatures") if isinstance(signatures_report, dict) else None
    need(isinstance(signatures, list), "relevé de signatures wipefs manquant ou inattendu")
    need(not parts and not signatures and not root.get("fstype") and not root.get("pttype") and not members,
         "disque déjà utilisé ou signature détectée")
    # O_EXCL empêche deux choix concurrents de remplacer la réservation initiale.
    fd = os.open(TOKEN, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w") as stream:
        stream.write(json.dumps(identity) + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    return "RESERVED"


def desired_sizes(data_size):
    need(re.fullmatch(r"[2-8]g", data_size), "taille des données attendue entre 2g et 8g")
    return {"lv_data": int(data_size[0]) * 1024**3, "lv_small": 1024**3, "lv_swap": 512 * 1024**2}


def vg_volumes():
    return {row["lv_name"]: int(Decimal(row["lv_size"]))
            for row in report("lvs", "lv_name,vg_name,lv_size") if row["vg_name"] == VG}


def require_pv(alias):
    members = [resolved(row["pv_name"]) for row in report("pvs", "pv_name,vg_name") if row["vg_name"] == VG]
    need(members == [resolved(alias + "-part1")], f"{VG} doit contenir exactement le PV {alias}-part1")


def plan(alias, data_size):
    match_alias(alias)
    require_lab()
    expected = desired_sizes(data_size)
    groups = [row for row in report("vgs", "vg_name,vg_extent_size,vg_free_count") if row["vg_name"] == VG]
    need(len(groups) == 1, f"VG absent ou ambigu : {VG}. Lancez la préparation du PV et du VG.")
    reserve(alias, create=False)
    require_pv(alias)
    extent = int(Decimal(groups[0]["vg_extent_size"]))
    free = int(groups[0]["vg_free_count"])
    need(extent > 0 and free >= 0, "géométrie LVM invalide")
    current = vg_volumes()
    need(all(name in expected and size <= expected[name] for name, size in current.items()),
         "la taille demandée impliquerait une réduction ou le VG contient un LV inconnu")
    need(all(size % extent == 0 for size in expected.values()), "taille demandée non alignée sur les extents")
    needed = sum((size - current.get(name, 0)) // extent for name, size in expected.items())
    need(needed <= free, f"Espace insuffisant : {needed} extents nécessaires, {free} libres dans {VG}.")
    return f"Allocation possible : {needed} extents nécessaires, {free} libres dans {VG}."


def filesystem_bytes(filesystem, target, device):
    if filesystem == "xfs":
        geometry = output("xfs_info", target)
        match = re.search(r"^data\s*=\s*bsize=(\d+)\s+blocks=(\d+)", geometry, re.MULTILINE)
        need(match, "géométrie XFS introuvable")
        return int(match[1]) * int(match[2])
    geometry = output("tune2fs", "-l", device)
    count = re.search(r"^Block count:\s+(\d+)$", geometry, re.MULTILINE)
    size = re.search(r"^Block size:\s+(\d+)$", geometry, re.MULTILINE)
    need(count and size, "géométrie ext4 introuvable")
    return int(count[1]) * int(size[1])


def verify_layout(alias, data_size):
    expected = desired_sizes(data_size)
    reserve(alias, create=False)
    require_pv(alias)
    actual = vg_volumes()
    need(actual == expected, f"tailles LV attendues {expected}, relevées {actual}")
    return expected


def verify_filesystem(name, data_size):
    target, filesystem = VOLUMES[name]
    need(filesystem in {"xfs", "ext4"}, "système de fichiers de données inconnu")
    device = f"/dev/{VG}/{name}"
    mounts = command("findmnt", "--kernel", "--json", "--list", "--mountpoint", target,
                     "--output", "SOURCE,FSTYPE,OPTIONS")["filesystems"]
    need(len(mounts) == 1 and resolved(mounts[0]["source"]) == resolved(device)
         and mounts[0]["fstype"] == filesystem and "rw" in mounts[0]["options"].split(","),
         f"source, type ou options du montage actif incorrects pour {target}")
    expected = desired_sizes(data_size)[name]
    measured = filesystem_bytes(filesystem, target, device)
    need(measured == expected, f"taille du FS {target} : {measured} octets au lieu de {expected}")


def verify(alias, data_size):
    verify_layout(alias, data_size)
    fstab = command("findmnt", "--fstab", "--evaluate", "--json", "--list",
                    "--output", "SOURCE,TARGET,FSTYPE,OPTIONS")["filesystems"]
    for name, (target, filesystem) in VOLUMES.items():
        device = f"/dev/{VG}/{name}"
        same_source = [row for row in fstab if row["source"] and resolved(row["source"]) == resolved(device)]
        if filesystem == "swap":
            need(len(same_source) == 1 and same_source[0]["fstype"] == "swap"
                 and same_source[0]["target"] == "none"
                 and "noauto" not in (same_source[0]["options"] or "").split(","),
                 "entrée swap persistante manquante ou incorrecte")
            active = output("swapon", "--show", "--noheadings", "--raw", "--output", "NAME").splitlines()
            need(any(resolved(path) == resolved(device) for path in active), "swap du laboratoire inactif")
            continue
        entries = [row for row in fstab if row["target"] == target]
        need(len(entries) == 1 and entries[0] in same_source and entries[0]["fstype"] == filesystem
             and not {"noauto", "ro"}.intersection((entries[0]["options"] or "").split(",")),
             f"entrée fstab incorrecte pour {target}")
        verify_filesystem(name, data_size)
    return "PV, VG, tailles LV et FS, origines des montages, fstab et swap vérifiés."


def other_disks(alias):
    match_alias(alias)
    require_lab()
    target = disk_path(alias)
    rows = command("lsblk", "--json", "--tree", "--paths", "--bytes",
                   "--output", "PATH,TYPE,SIZE,FSTYPE,PTTYPE,UUID,PTUUID,PARTUUID,START")["blockdevices"]
    need(any(row["path"] == target for row in rows), "disque dédié absent du relevé global")

    def normalize(row):
        return dict(row, children=[normalize(child) for child in sorted(
            row.get("children", []), key=lambda entry: entry["path"])])

    elsewhere = [normalize(row) for row in rows if row["type"] == "disk" and row["path"] != target]

    def paths(row):
        yield resolved(row["path"])
        for child in row["children"]:
            yield from paths(child)

    foreign_paths = {path for row in elsewhere for path in paths(row)}
    pvs = [row for row in report("pvs", "pv_name,pv_uuid,vg_name,vg_uuid")
           if resolved(row["pv_name"]) in foreign_paths]
    return json.dumps({"disks": sorted(elsewhere, key=lambda row: row["path"]),
                       "pvs": sorted(pvs, key=lambda row: row["pv_name"])}, sort_keys=True)


if __name__ == "__main__":
    try:
        args = sys.argv[1:]
        if len(args) == 1:
            print(reserve(args[0]))
        elif len(args) == 2 and args[0] == "other-disks":
            print(other_disks(args[1]))
        elif len(args) == 2 and args[0] == "verify-reservation":
            verify_reservation(args[1])
        elif len(args) == 2 and args[0] == "guard-reserved":
            # Le déploiement entreprise ne crée jamais la réservation opérateur.
            print(reserve(args[1], create=False))
        elif len(args) == 3 and args[0] in {"plan", "verify", "verify-layout", "verify-filesystem"}:
            action, alias, data_size = args
            check = {"plan": plan, "verify": verify, "verify-layout": verify_layout, "verify-filesystem": verify_filesystem}[action]
            result = check(alias, data_size)
            if result is not None:
                print(result)
        else:
            raise ValueError("usage : LIEN, other-disks LIEN, plan LIEN TAILLE ou verify LIEN TAILLE")
    except ToolUnavailable:
        sys.exit(125)
    except (ValueError, ArithmeticError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Disque refusé : {error}")
