#!/usr/bin/env python3
"""Lire les métadonnées et réserver un disque dédié au laboratoire."""
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

TOKEN = Path("/etc/ex294-storage-id")
VG = "vg_ex294"
VOLUMES = {"lv_data": ("/srv/ex294-data", "xfs"),
           "lv_small": ("/srv/ex294-ext4", "ext4"), "lv_swap": ("[SWAP]", "swap")}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def command(*args):
    return json.loads(subprocess.check_output(args, text=True, timeout=30))


def resolved(path):
    return str(Path(path).resolve())


def mounted(node):
    return {path for path in (node.get("mountpoints") or []) if path}


def report(name, columns):
    return command(name, "--reportformat", "json", "-o", columns)["report"][0][name[:-1]]


def reserve(alias):
    # Le chemin stable est exigé même en cas d'appel direct sur la console.
    need(re.fullmatch(r"/dev/disk/by-id/[A-Za-z0-9._:+-]+", alias), "lien by-id requis")
    identity = Path("/etc/ex294-lab-id")
    info = identity.lstat()
    need(stat.S_ISREG(info.st_mode) and info.st_uid == 0 and info.st_gid == 0
         and stat.S_IMODE(info.st_mode) == 0o644 and identity.read_text().strip() == "ex294-lab:infra01",
         "exécuter le contrôle sur la VM infra01 identifiée")
    need(Path(alias).is_symlink() and stat.S_ISBLK(os.stat(alias).st_mode), "lien bloc invalide")
    disk = resolved(alias)
    listing = command("lsblk", "--json", "--tree", "--paths", "--bytes", "--output",
                      "PATH,TYPE,SIZE,RO,FSTYPE,PTTYPE,MOUNTPOINTS", disk)
    root, = listing["blockdevices"]
    need(root["type"] == "disk" and not root["ro"] and not mounted(root), "disque non disponible")
    need(7 * 1024**3 <= root["size"] <= 9 * 1024**3, "taille attendue entre 7 et 9 Gio")
    parts = root.get("children", [])
    pvs = report("pvs", "pv_name,vg_name")
    lvs = report("lvs", "lv_name,vg_name,lv_path")
    partition = alias + "-part1"
    part_paths = {resolved(partition)} if os.path.exists(partition) else set()
    members = [row for row in pvs if row["vg_name"] == VG]
    need(all(resolved(row["pv_name"]) in part_paths for row in members), "VG présent sur un autre disque")

    if TOKEN.exists() or TOKEN.is_symlink():
        marker = TOKEN.lstat()
        need(stat.S_ISREG(marker.st_mode) and marker.st_uid == 0 and marker.st_gid == 0
             and stat.S_IMODE(marker.st_mode) == 0o600 and TOKEN.read_text().strip() == alias,
             "réservation différente ou invalide")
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
        print("RESERVATION_OK")
        return

    signatures = command("wipefs", "--no-act", "--json", disk)["signatures"]
    need(not parts and not signatures and not root.get("fstype") and not root.get("pttype") and not members,
         "disque déjà utilisé ou signature détectée")
    # O_EXCL empêche deux choix concurrents de remplacer la réservation initiale.
    fd = os.open(TOKEN, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w") as stream:
        stream.write(alias + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    print("RESERVED")


if __name__ == "__main__":
    try:
        need(len(sys.argv) == 2, "fournir un seul lien by-id")
        reserve(sys.argv[1])
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Disque refusé : {error}")
