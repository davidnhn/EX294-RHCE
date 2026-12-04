#!/usr/bin/env python3
"""Sondes fixes copiées par l'opérateur sur les VM du laboratoire."""

import gzip
from datetime import date
import hashlib
import io
import ipaddress
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tarfile


def require(condition):
    if not condition:
        raise ValueError("État différent.")


class ToolUnavailable(Exception):
    pass


def command(*argv):
    try:
        return subprocess.run(argv, check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              text=True, timeout=8).stdout.strip()
    except (FileNotFoundError, PermissionError) as error:
        raise ToolUnavailable from error


def archive(path, content):
    # Le gzip doit être complet et n'embarquer qu'un petit fichier régulier.
    with gzip.open(path, "rb") as stream:
        data = stream.read(2 * 1024 * 1024 + 1)
    require(len(data) <= 2 * 1024 * 1024)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as artifact:
        members = artifact.getmembers()
        require(len(members) == 1 and members[0].name == "catalog.txt" and members[0].isreg())
        with artifact.extractfile(members[0]) as stream:
            require(stream.read() == (content + "\n").encode())


def device_number(path):
    info = os.stat(path)
    require(stat.S_ISBLK(info.st_mode))
    return info.st_rdev


def mount(scope, target, device, filesystem):
    args = ("--fstab", "--evaluate") if scope == "fstab" else ()
    text = command("findmnt", *args, "-rn", "-o", "SOURCE,FSTYPE,OPTIONS", "--mountpoint", target)
    source, kind, options = text.split()
    require(device_number(source) == device_number(device) and kind == filesystem)
    if scope == "fstab":
        require(not {"noauto", "ro"} & set(options.split(",")))


def swap(scope, device):
    expected = device_number(device)
    if scope == "fstab":
        text = command("findmnt", "--fstab", "--evaluate", "-rn", "-t", "swap", "-o", "SOURCE,OPTIONS")
        rows = [line.split() for line in text.splitlines()]
    else:
        text = command("swapon", "--show", "--noheadings", "--raw", "--output", "NAME")
        rows = [(line, "") for line in text.splitlines()]
    for source, options in rows:
        try:
            if device_number(source) == expected and "noauto" not in options.split(","):
                return
        except (OSError, ValueError):
            continue
    require(False)


def zone(peer):
    route = json.loads(command("ip", "-j", "route", "get", peer))
    require(len(route) == 1)
    interface = route[0]["dev"]
    try:
        interface_zone = command("firewall-cmd", f"--get-zone-of-interface={interface}")
    except subprocess.CalledProcessError:
        interface_zone = command("firewall-cmd", "--get-default-zone")
    require(interface_zone == "internal")
    address = ipaddress.IPv4Address(peer)
    for name in command("firewall-cmd", "--get-zones").split():
        if name == "internal":
            continue
        for source in command("firewall-cmd", f"--zone={name}", "--list-sources").split():
            # Les sources IP des zones peuvent prendre la priorité sur l'interface.
            if source.startswith("ipset:"):
                entries = command("firewall-cmd", f"--ipset={source[6:]}", "--get-entries").split()
            else:
                entries = [source]
            for entry in entries:
                try:
                    covers_peer = address in ipaddress.ip_network(entry, strict=False)
                except ValueError:
                    # Les sources MAC se vérifient ensuite par le test réseau.
                    continue
                require(not covers_peer)


def sysctl_file(key, expected):
    config = command("systemd-analyze", "cat-config", "sysctl.d")
    last = None
    for raw in config.splitlines():
        line = raw.split("#", 1)[0].split(";", 1)[0].strip()
        name, sep, value = line.partition("=")
        name = name.strip().lstrip("-")
        if sep and (name if "." in name else name.replace("/", ".")) == key:
            last = value.strip()
    require(last == expected)


def listener(port):
    text = command("ss", "-H", "-ltnp", "sport", "=", f":{int(port)}")
    require(re.search(r'\("httpd",pid=\d+', text))


def vhost(name, port):
    text = command("httpd", "-S")
    port = re.escape(port)
    name = re.escape(name)
    in_expected_port = False
    for line in text.splitlines():
        if match := re.match(r"\s*\S+:(\d+)\s+([^ ]+)", line):
            in_expected_port = match[1] == port
            if in_expected_port and re.fullmatch(name, match[2], re.IGNORECASE):
                return
        elif match := re.match(r"\s*port (\d+) namevhost (\S+)", line):
            in_expected_port = match[1] == port
            if in_expected_port and re.fullmatch(name, match[2], re.IGNORECASE):
                return
        elif in_expected_port and re.fullmatch(rf"\s+alias {name}\s*", line, re.IGNORECASE):
            return
    require(False)


def persistent_context(path, kind):
    context = command("matchpathcon", "-n", path)
    require(len(context.split(":")) >= 3 and context.split(":")[2] == kind)
    command("matchpathcon", "-V", path)


def timer(name):
    unit = command("systemctl", "show", "--property=Triggers", "--value", name)
    require(len(unit.split()) == 1 and unit.endswith(".service"))
    # Le résultat de sauvegarde est contrôlé indépendamment par la sonde d'archive.
    require(command("systemctl", "show", "--property=LoadState", "--value", unit) == "loaded")
    require(bool(command("systemctl", "show", "--property=ExecStart", "--value", unit)))


def hardware(path, alias, section):
    with Path(path).open(encoding="utf-8") as stream:
        report = json.load(stream)
    system = os.uname()
    if section == "kernel":
        require(report["kernel"] == system.release)
        return
    require(section == "facts" and report["node"] == alias and report["architecture"] == system.machine)
    memory = Path("/proc/meminfo").read_text(encoding="utf-8")
    total = int(re.search(r"^MemTotal:\s+(\d+)\s+kB", memory, re.M)[1]) // 1024
    require(type(report["logical_cpus"]) is int and report["logical_cpus"] == os.cpu_count())
    require(type(report["memory_mib"]) is int and report["memory_mib"] == total)


def account(name, uid, group):
    import grp
    import pwd

    entry = pwd.getpwnam(name)
    require(entry.pw_uid == int(uid) and entry.pw_gid == grp.getgrnam(group).gr_gid
            and Path(entry.pw_dir).is_dir())


def shadow_fields(name):
    columns = command("getent", "shadow", name).split(":")
    require(len(columns) == 9 and columns[0] == name)
    return columns


def shadow_digest(name):
    # La valeur de shadow ne traverse jamais le retour de la sonde.
    print(hashlib.sha256(shadow_fields(name)[1].encode()).hexdigest())


def expires(name, expected):
    require(int(shadow_fields(name)[7]) == (date.fromisoformat(expected) - date(1970, 1, 1)).days)


def authorized_fingerprint(name, expected):
    import pwd

    home = Path(pwd.getpwnam(name).pw_dir)
    keys = command("ssh-keygen", "-lf", str(home / ".ssh/authorized_keys"), "-E", "sha256")
    require(any(line.split()[1:2] == [expected] for line in keys.splitlines()))


CHECKS = {"archive": archive, "mount": mount, "swap": swap, "zone": zone, "sysctl": sysctl_file,
          "listener": listener, "vhost": vhost, "context": persistent_context, "timer": timer,
          "hardware": hardware, "account": account, "shadow-digest": shadow_digest,
          "expires": expires, "authorized-fingerprint": authorized_fingerprint}


if __name__ == "__main__":
    try:
        CHECKS[sys.argv[1]](*sys.argv[2:])
    except ToolUnavailable:
        sys.exit(125)
    except subprocess.TimeoutExpired:
        sys.exit(124)
    except (OSError, ValueError, KeyError, TypeError, IndexError, subprocess.CalledProcessError, EOFError, tarfile.TarError):
        sys.exit(1)
