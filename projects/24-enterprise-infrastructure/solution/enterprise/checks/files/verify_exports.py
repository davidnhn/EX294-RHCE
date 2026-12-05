#!/usr/bin/env python3
"""Vérifier la politique chargée sur le serveur à partir d’exportfs -s."""
from ipaddress import IPv4Address, IPv4Network
from pathlib import PurePosixPath
import posixpath
import re
import subprocess
import sys


def verify_exports(output, share, expected_clients):
    share = PurePosixPath(share)
    if not expected_clients or len(set(expected_clients)) != len(expected_clients):
        raise ValueError("Il faut une adresse distincte par client attendu.")
    expected = {str(IPv4Address(address)) for address in expected_clients}

    clients = set()
    for line in output.splitlines():
        fields = line.split()
        if not fields:
            continue
        native_path = re.sub(r"\\([0-7]{3})", lambda match: chr(int(match[1], 8)), fields[0])
        path = PurePosixPath(posixpath.normpath(native_path))
        if path != share:
            if path in share.parents or share in path.parents:
                raise ValueError(f"Export chevauchant le partage de l’exercice : {path}.")
            continue
        if len(fields) == 1:
            raise ValueError(f"Aucun client indiqué pour {share}.")
        for field in fields[1:]:
            entry = re.fullmatch(r"([^()]+)\(([^()]*)\)", field)
            if not entry:
                raise ValueError(f"Entrée exportfs inattendue pour {share} : {field}.")
            client, options = entry.groups()
            try:
                network = IPv4Network(client)
            except ValueError:
                raise ValueError(f"Client inattendu pour {share} : {client}.") from None
            address = str(network.network_address)
            if network.prefixlen != 32 or address not in expected or address in clients:
                raise ValueError(f"Client inattendu ou dupliqué pour {share} : {client}.")
            flags = set(options.split(","))
            if "ro" not in flags or "rw" in flags:
                raise ValueError(f"{share} doit être exporté en ro par le serveur pour {client}.")
            if "root_squash" not in flags or "no_root_squash" in flags:
                raise ValueError(f"{share} doit appliquer root_squash pour {client}.")
            clients.add(address)
    if clients != expected:
        raise ValueError(f"Clients manquants pour {share} : {', '.join(sorted(expected - clients))}.")


if __name__ == "__main__":
    try:
        _, share, *clients = sys.argv
        exports = subprocess.check_output(["exportfs", "-s"], text=True, timeout=15)
        verify_exports(exports, share, clients)
        print("Export actif limité aux clients attendus, en ro et avec root_squash.")
    except ValueError as error:
        print(f"Contrôle NFS refusé : {error}", file=sys.stderr)
        sys.exit(3)
    except (OSError, subprocess.SubprocessError) as error:
        print(f"Impossible de lire les exports actifs : {error}", file=sys.stderr)
        sys.exit(2)
