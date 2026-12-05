#!/usr/bin/env python3
"""Observer l’état Unix sans exécuter les rôles qui l’ont produit."""

from configparser import ConfigParser
import grp
import ipaddress
import json
import os
from pathlib import Path
import platform
import pwd
import re
import stat
import subprocess
import sys


def require(condition, contract):
    if not condition:
        raise ValueError(contract)


def run(*argv, expected=0):
    # Le délai inclut la lecture NFS qui déclenche autofs.
    result = subprocess.run(argv, capture_output=True, text=True, timeout=20, check=False)
    require(result.returncode == expected, f"{argv[0]} {argv[1:]} · code {result.returncode} au lieu de {expected}")
    return result.stdout.strip()


def attributes(path, mode, owner=0, group=0, file_type=stat.S_IFREG):
    entry = Path(path).lstat()
    require((stat.S_IFMT(entry.st_mode), stat.S_IMODE(entry.st_mode), entry.st_uid, entry.st_gid)
            == (file_type, mode, owner, group), f"Attributs de {path}")


def service(name):
    states = run("systemctl", "show", "--property=ActiveState,UnitFileState", "--value", name).splitlines()
    require(set(states) == {"active", "enabled"}, f"{name} doit être actif et activé")


def baseline(expected):
    require(run("getenforce") == "Enforcing", "SELinux enforcing")
    swappiness = str(expected["swappiness"])
    require(run("sysctl", "-n", "vm.swappiness") == swappiness, "vm.swappiness actif")
    require(any(re.fullmatch(rf"\s*vm\.swappiness\s*=\s*{re.escape(swappiness)}\s*", line)
                for line in Path("/etc/sysctl.d/90-ex294-enterprise.conf").read_text().splitlines()),
            "Déclaration persistante de vm.swappiness")
    filename = Path(f"/etc/yum.repos.d/{expected['repo_id']}.repo")
    repo = ConfigParser(interpolation=None)
    with filename.open() as stream:
        repo.read_file(stream)
    section = repo[expected["repo_id"]]
    require(section["baseurl"] == expected["repo_url"]
            and set(section["gpgkey"].split()) == {f"file://{key}" for key in expected["repo_keys"]},
            "URL et clé locales du dépôt")
    require(all(section.getboolean(flag) for flag in ("enabled", "gpgcheck", "repo_gpgcheck")),
            "Dépôt activé et signatures RPM et métadonnées exigées")
    require(not section.getboolean("skip_if_unavailable"), "Un dépôt indisponible doit interrompre la transaction")
    run("rpm", "-q", *sorted(set(expected["packages"])))

    group = grp.getgrnam("ex294enterprise")
    user = pwd.getpwnam("ex294service")
    require(group.gr_gid == 28401 and user.pw_uid == 28411 and user.pw_gid == group.gr_gid,
            "UID, GID et groupe primaire attendus")
    require(run("passwd", "-S", user.pw_name).split()[1] in {"LK", "L"}, "Le mot de passe doit rester verrouillé")
    attributes("/srv/ex294-enterprise-ops", 0o2770, group=group.gr_gid, file_type=stat.S_IFDIR)
    attributes("/etc/ex294-enterprise", 0o700, file_type=stat.S_IFDIR)
    attributes("/etc/sudoers.d/ex294-enterprise", 0o440)
    keys = (Path(user.pw_dir) / ".ssh/authorized_keys").read_text().splitlines()
    require(any(line.split()[:2] == ["ssh-ed25519", expected["public_key"]] for line in keys),
            "Clé publique attendue sur le compte de service")
    run("visudo", "-c", "-q")
    require(run("runuser", "-u", user.pw_name, "--", "sudo", "-n", "/usr/bin/id", "-u") == "0",
            "Délégation exacte pour la commande prévue")
    run("sudo", "-n", "-l", "-U", user.pw_name, "-u", "root", "--", "/usr/bin/true", expected=1)


def firewall(peer, name):
    route = json.loads(run("ip", "-j", "route", "get", peer))[0]
    interface_zone = run("firewall-cmd", f"--get-zone-of-interface={route['dev']}")
    require(interface_zone == "internal", "Interface du trajet privé hors de la zone internal")
    # Une source de zone a priorité sur l’interface. Les ipsets et MAC restent
    # hors du contrat de cette topologie dédiée.
    for zone in run("firewall-cmd", "--get-zones").split():
        if zone == "internal":
            continue
        for source in run("firewall-cmd", f"--zone={zone}", "--list-sources").split():
            network = ipaddress.ip_network(source, strict=False)
            require(ipaddress.ip_address(peer) not in network, f"Source {source} active dans {zone}")
    for scope in ((), ("--permanent",)):
        require(run("firewall-cmd", *scope, "--zone=internal", f"--query-service={name}") == "yes",
                f"{name} absent dans internal")
        require(run("firewall-cmd", *scope, "--zone=public", f"--query-service={name}", expected=1) == "no",
                f"{name} exposé dans public")


def catalog(path, expected):
    lines = [f"environnement={expected['environment']}"]
    lines += [f"{alias}={site}" for alias, site in sorted(expected["sites"].items())]
    require(Path(path).read_text(encoding="utf-8").splitlines() == lines, f"Contenu du catalogue {path}")


def mount(target, source, scope):
    entries = json.loads(run("findmnt", scope, "--json", "--list",
                             "--output", "SOURCE,FSTYPE,OPTIONS", "--mountpoint", target))["filesystems"]
    require(len(entries) == 1, f"Entrée de montage ambiguë pour {target}")
    entry = entries[0]
    options = set(entry["options"].split(","))
    require(entry["source"] == source and entry["fstype"] == "nfs4" and "ro" in options
            and not options & {"rw", "noauto"}, f"Source, type ou lecture seule incorrects pour {target}")


def web(expected):
    run("httpd", "-t")
    page = "/srv/ex294-enterprise-www/status.txt"
    attributes(page, 0o644)
    require(run("stat", "-c", "%C", page).split(":")[2] == "httpd_sys_content_t", "Contexte HTTP effectif")
    require(run("matchpathcon", "-n", page).split(":")[2] == "httpd_sys_content_t", "Contexte HTTP persistant")
    fixed, automatic = "/mnt/ex294-enterprise", "/srv/ex294-enterprise-auto/catalog"
    mount(fixed, expected["nfs_source"], "--fstab")
    for path in (fixed, automatic):
        # La lecture déclenche le montage de la carte indirecte.
        run("cat", f"{path}/catalog.txt")
        mount(path, expected["nfs_source"], "--kernel")
        catalog(f"{path}/catalog.txt", expected)


def infrastructure(expected):
    catalog("/srv/ex294-enterprise-feed/catalog.txt", expected)
    attributes("/var/lib/ex294-enterprise-backup", 0o700, file_type=stat.S_IFDIR)
    attributes("/var/lib/ex294-enterprise-backup/catalog.tar.gz", 0o600)
    timer = run("systemctl", "show", "--property=Unit,TimersCalendar,Persistent", "--value",
                "ex294-enterprise-backup.timer").splitlines()
    require("ex294-enterprise-backup.service" in timer and "yes" in timer
            and any(re.search(r"(?:daily|\*-\*-\* 00:00:00)", value) for value in timer), "Planification du backup")


def reports(expected, services):
    root = Path("/var/lib/ex294-enterprise-reports")
    for name in ("hardware.json", "services.json"):
        attributes(root / name, 0o644)
    hardware = json.loads((root / "hardware.json").read_text())
    memory_kib = int(Path("/proc/meminfo").read_text().splitlines()[0].split()[1])
    require(hardware == {"alias": expected["alias"], "architecture": platform.machine(),
                         "noyau": platform.release(), "vcpus": os.cpu_count(),
                         "mem_mib": memory_kib // 1024}, "Rapport matériel dynamique")
    require(all(type(hardware[key]) is int for key in ("vcpus", "mem_mib")), "Types numériques dans le rapport")
    service_catalog = json.loads((root / "services.json").read_text())
    require(service_catalog == {"environnement": expected["environment"], "site": expected["site"],
                               "services": sorted(services)}, "Catalogue de services")
    attributes(root / "notice.txt", 0o600)
    require((root / "notice.txt").read_text().strip() == f"Inventaire {expected['environment']} · {expected['alias']}",
            "Notice du rôle installé")


def verify(expected):
    baseline(expected)
    target = ["httpd", "autofs"] if expected["web"] else ["nfs-server", "ex294-enterprise-backup.timer"]
    services = ["chronyd", "firewalld", *target]
    for name in services:
        service(name)
    firewall(expected["peer"], "http" if expected["web"] else "nfs")
    (web if expected["web"] else infrastructure)(expected)
    reports(expected, services)


if __name__ == "__main__":
    try:
        verify(json.loads(sys.argv[1]))
        print("Socle, droits, services et rapports conformes.")
    except (ValueError, KeyError, IndexError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Contrôle entreprise refusé · {error}")
