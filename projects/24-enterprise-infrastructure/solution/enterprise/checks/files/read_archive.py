#!/usr/bin/env python3
"""Relever l’empreinte d’un membre unique et vérifier le flux gzip complet."""

import gzip
import hashlib
import sys
import tarfile
import zlib


def archive_checksum(path):
    with gzip.open(path, "rb") as compressed:
        with tarfile.open(fileobj=compressed, mode="r:") as archive:
            members = archive.getmembers()
            if len(members) != 1 or members[0].name != "catalog.txt" or not members[0].isreg():
                return ""
            with archive.extractfile(members[0]) as member:
                checksum = hashlib.file_digest(member, "sha256").hexdigest()

        # La fin logique du tar peut précéder le CRC et la taille finale de gzip.
        while compressed.read(1024 * 1024):
            pass
        return checksum


if __name__ == "__main__":
    try:
        print(archive_checksum(sys.argv[1]))
    except (FileNotFoundError, tarfile.TarError, gzip.BadGzipFile, EOFError, zlib.error):
        # Une archive absente ou corrompue est reconstruite depuis sa source.
        print("")
