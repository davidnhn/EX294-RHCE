#!/usr/bin/env python3
"""Préparer et installer les ressources transférables du laboratoire."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import shutil
import subprocess
import sys
import sysconfig
import tarfile
import tempfile


ROOT = Path(__file__).resolve().parents[1]
P20 = "projects/20-collections-system-roles/solution/content"
ROLES = {
    "ex294_local_notice": f"{P20}/external",
    "ex294_catalog_base": "projects/19-custom-roles/solution/roles",
    "ex294_service_catalog": "projects/19-custom-roles/solution/roles",
}
COLLECTIONS = {
    "ansible.posix": "1.6.2",
    "community.general": "10.7.0",
    "labops.training": "1.0.0",
}
FINAL = "localhost/ex294-ee:2.16.15"
PIP_VERSION = "25.3"
MANIFEST = "manifest.json"
HEX = r"[0-9a-f]{64}"
VERSION = r"[a-zA-Z0-9][a-zA-Z0-9_.!+-]*"
METADATA = {"wheels.lock", "requirements.yml"}
EE_RECEIPTS = {"ee-inputs.lock", "ee-image.txt", "runtime-versions.txt"}
EE_FILES = {f"ee/{name}" for name in EE_RECEIPTS | {"images.tar"}}


def fail(message):
    raise ValueError(message)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            fail(f"Clé JSON dupliquée : {key}")
        result[key] = value
    return result


def local_platform():
    if sys.platform != "linux" or sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 12):
        fail("Le bundle Python exige Linux et CPython 3.12.")
    release = platform.freedesktop_os_release()
    libc, libc_version = platform.libc_ver()
    if libc != "glibc" or not libc_version:
        fail("Le bundle Python exige une version identifiable de glibc.")
    return {
        "distribution": release["ID"], "release": release["VERSION_ID"],
        "machine": platform.machine(), "python": "cp312", "abi": sysconfig.get_config_var("SOABI"),
        "libc": f"{libc}-{libc_version}",
    }


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def tool_env():
    # Les réglages du poste ne doivent ajouter ni index, ni chemins de plugins,
    # ni interpréteur Python hérité d'un autre environnement.
    prefixes = ("PIP_", "ANSIBLE_", "ANSIBLE_NAVIGATOR_", "PYTHON")
    env = {key: value for key, value in os.environ.items() if not key.startswith(prefixes)}
    env.update(PIP_CONFIG_FILE=os.devnull, PIP_DISABLE_PIP_VERSION_CHECK="1",
               ANSIBLE_COLLECTIONS_SCAN_SYS_PATH="false")
    return env


def set_ansible_home(env, root):
    config = root / "ansible.cfg"
    config.write_text("[defaults]\n", encoding="utf-8")
    env.update(ANSIBLE_HOME=str(root / "ansible-home"), ANSIBLE_CONFIG=str(config))


def new_directory(path):
    if path.exists() or path.is_symlink():
        fail(f"Destination déjà présente : {path}. Choisissez un nouveau chemin.")
    path.mkdir(mode=0o700)


def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def pins():
    result = {"ansible-runner": "2.4.3", "pip": PIP_VERSION}
    for filename in ("requirements.txt", "requirements-dev.txt", "requirements-navigator.txt"):
        for line in (ROOT / filename).read_text(encoding="utf-8").splitlines():
            match = re.fullmatch(rf"([a-z0-9-]+)==({VERSION})", line)
            if match:
                result[match[1]] = match[2]
            elif line and not line.startswith(("#", "-r requirements.txt")):
                fail(f"Format d’épingle non pris en charge dans {filename} : {line}")
    return result


def wheel_fields(filename):
    match = re.fullmatch(
        r"([a-zA-Z0-9_.]+)-([a-zA-Z0-9_.!+]+)-(?:[0-9][a-zA-Z0-9_.]*-)?"
        r"([a-zA-Z0-9_.]+-[a-zA-Z0-9_.]+-[a-zA-Z0-9_.]+)\.whl", filename,
    )
    if not match:
        fail(f"Nom de wheel invalide : {filename}")
    return normalize(match[1]), match[2], match[3]


def record(bundle, path, kind, name, version, architecture, source, redistribution):
    file = bundle / path
    return dict(type=kind, name=name, version=version, architecture=architecture, source=source,
                redistribution=redistribution, size=file.stat().st_size, sha256=sha256(file), path=path)


def wheel_lock(entries):
    return "".join(f"{e['name']}=={e['version']} --hash=sha256:{e['sha256']}\n"
                   for e in sorted(entries, key=lambda e: e["name"]))


def galaxy_requirements(entries):
    return {
        "collections": [{"name": f"./{e['path']}", "type": "file"}
                        for e in entries if e["type"] == "collection"],
        "roles": [{"name": e["name"], "src": f"./{e['path']}"}
                  for e in entries if e["type"] == "role"],
    }


def image_info(engine, reference):
    output = run(engine, "image", "inspect", "--format", "{{.Id}} {{.Architecture}}", reference,
                 stdout=subprocess.PIPE, text=True).stdout.split()
    if len(output) != 2 or not re.fullmatch(rf"(sha256:)?{HEX}", output[0]):
        fail(f"Identifiant OCI inattendu pour {reference}.")
    return output[0].removeprefix("sha256:"), output[1]


def image_receipts(directory):
    inputs = (directory / "ee-inputs.lock").read_text(encoding="utf-8").splitlines()
    final = (directory / "ee-image.txt").read_text(encoding="utf-8").strip().removeprefix("sha256:")
    if (len(inputs) != 2 or not re.fullmatch(rf"registry\.access\.redhat\.com/ubi9/ubi@sha256:{HEX}", inputs[0])
            or not re.fullmatch(HEX, inputs[1]) or not re.fullmatch(HEX, final)):
        fail("Reçus d’identifiants OCI invalides.")
    return {f"localhost/ex294-ee-inputs:{inputs[1]}": inputs[1], FINAL: final}


def export_images(bundle, engine, state):
    references = image_receipts(state)
    expected_arch = oci_arch()
    for reference, expected_id in references.items():
        if image_info(engine, reference) != (expected_id, expected_arch):
            fail(f"Image ou architecture différente du reçu : {reference}")
    destination = bundle / "ee"
    destination.mkdir()
    for name in EE_RECEIPTS:
        shutil.copyfile(state / name, destination / name)
    # docker-archive permet de transférer les deux tags et de dédupliquer leurs couches.
    options = ["--format", "docker-archive", "--multi-image-archive"] if engine == "podman" else []
    run(engine, "save", *options, "-o", destination / "images.tar", *references)
    return [
        record(bundle, path, "oci" if path.endswith(".tar") else "receipt", Path(path).name, references[FINAL],
               expected_arch, "Moteur OCI local, images identifiées par les reçus", "Vérifier les licences UBI et des composants")
        for path in sorted(EE_FILES)
    ]


def oci_arch():
    machine = platform.machine()
    return {"x86_64": "amd64", "aarch64": "arm64", "ppc64le": "ppc64le", "s390x": "s390x"}.get(machine, machine)


def collection_info(archive):
    with tarfile.open(archive, "r:gz") as artifact:
        with artifact.extractfile("MANIFEST.json") as descriptor:
            info = json.load(descriptor)["collection_info"]
    return f"{info['namespace']}.{info['name']}", info["version"], info["dependencies"]


def source_revision():
    def git(*args):
        return run("git", "-C", ROOT, *args, stdout=subprocess.PIPE, text=True).stdout.strip()

    return {"commit": git("rev-parse", "HEAD"), "worktree": "dirty" if git("status", "--porcelain") else "clean"}


def prepare(args):
    revision = source_revision()
    target_platform = local_platform()
    bundle = args.bundle
    new_directory(bundle)
    wheels, collections, roles = (bundle / name for name in ("wheels", "collections", "roles"))
    for directory in (wheels, collections, roles):
        directory.mkdir()

    env = tool_env()
    expected = pins()
    run(sys.executable, "-m", "pip", "download", "--no-cache-dir", "--only-binary=:all:",
        "--index-url", "https://pypi.org/simple", "--dest", wheels,
        *(f"{name}=={version}" for name, version in expected.items()), env=env)
    entries = []
    for file in sorted(wheels.iterdir()):
        name, version, tags = wheel_fields(file.name)
        entries.append(record(bundle, f"wheels/{file.name}", "wheel", name, version, tags,
                              f"https://pypi.org/project/{name}/{version}/", "Voir la licence du wheel"))
    (bundle / "wheels.lock").write_text(wheel_lock(entries), encoding="utf-8")

    # Galaxy est exécuté avec le Core issu de la fermeture qui vient d'être verrouillée.
    with tempfile.TemporaryDirectory(prefix="ex294-prepare-") as work:
        python = install_python(bundle, Path(work) / "venv", env)
        galaxy = python.parent / "ansible-galaxy"
        set_ansible_home(env, Path(work))
        run(galaxy, "collection", "download", "-r", ROOT / "requirements.yml", "-p", collections, env=env)
        # Le fichier émis par download est remplacé par le requirements commun,
        # avec les chemins locaux des rôles et de la collection du parcours.
        (collections / "requirements.yml").unlink()
        run(galaxy, "collection", "build", ROOT / P20 / "collection", "--output-path", collections, env=env)

    for archive in sorted(collections.glob("*.tar.gz")):
        name, version, _ = collection_info(archive)
        source = f"{P20}/collection" if name == "labops.training" else f"https://galaxy.ansible.com/ui/repo/published/{name.replace('.', '/')}/"
        entries.append(record(bundle, f"collections/{archive.name}", "collection", name, version, "any",
                              source, "Voir les licences dans l’archive"))
    for name, parent in ROLES.items():
        archive = roles / f"{name}.tar.gz"
        with tarfile.open(archive, "w:gz") as artifact:
            artifact.add(ROOT / parent / name, arcname=name)
        entries.append(record(bundle, f"roles/{archive.name}", "role", name, "source", "any",
                              f"{parent}/{name}", "Voir la licence du dépôt"))

    # Ce JSON est aussi un document YAML valide pour Galaxy.
    write_json(bundle / "requirements.yml", galaxy_requirements(entries))
    for path in sorted(METADATA):
        entries.append(record(bundle, path, "lock", path, "1", "any", "Généré par scripts/offline.py", "Voir la licence du dépôt"))
    if args.engine:
        entries.extend(export_images(bundle, args.engine, args.ee_state))
    if source_revision() != revision:
        fail("La révision ou l’état de la copie Git a changé pendant la préparation.")
    write_json(bundle / MANIFEST, {"schema": 2, "prepared_at": datetime.now(timezone.utc).isoformat(),
                                   "platform": target_platform, "resources": entries, "git": revision})
    reference = sha256(bundle / MANIFEST)
    verify_bundle(bundle, reference)
    print(f"SHA256 de référence de {bundle / MANIFEST} : {reference}")


def check_resource(bundle, item):
    fields = {"path", "type", "name", "version", "architecture", "source", "redistribution", "size", "sha256"}
    if (not isinstance(item, dict) or item.keys() != fields or type(item["size"]) is not int or item["size"] < 1
            or any(not isinstance(item[field], str) or not item[field] for field in fields - {"size"})):
        fail("Entrée de manifeste incomplète ou de type incorrect.")
    path = item["path"]
    parts = PurePosixPath(path).parts
    if (not re.fullmatch(r"[a-zA-Z0-9_.!+-]+(?:/[a-zA-Z0-9_.!+-]+)?", path)
            or any(part in (".", "..") for part in path.split("/"))):
        fail(f"Chemin de ressource invalide : {path}")
    directory = parts[0]
    kind, name, version, arch = (item[key] for key in ("type", "name", "version", "architecture"))
    valid = path in METADATA and kind == "lock" and arch == "any" and name == path and version == "1"
    if directory == "wheels" and len(parts) == 2:
        valid = kind == "wheel" and (name, version, arch) == wheel_fields(parts[1])
    elif directory == "collections" and len(parts) == 2:
        valid = (kind == "collection" and arch == "any" and re.fullmatch(r"\w+\.\w+", name)
                 and re.fullmatch(VERSION, version) and parts[1] == f"{name.replace('.', '-')}-{version}.tar.gz")
    elif directory == "roles" and len(parts) == 2:
        valid = kind == "role" and arch == "any" and name in ROLES and version == "source" and parts[1] == f"{name}.tar.gz"
    elif path in EE_FILES:
        valid = (kind == ("oci" if path.endswith(".tar") else "receipt") and name == parts[1]
                 and re.fullmatch(HEX, version) and arch == oci_arch())
    if not valid or not re.fullmatch(HEX, item["sha256"]):
        fail(f"Métadonnées de ressource incompatibles : {path}")
    file = bundle / path
    if (bundle / directory).is_symlink() or file.is_symlink() or not file.is_file():
        fail(f"Ressource absente ou lien refusé : {path}")
    if file.stat().st_size != item["size"] or sha256(file) != item["sha256"]:
        fail(f"Taille ou empreinte incorrecte : {path}")


def verify_bundle(bundle, reference):
    manifest = bundle / MANIFEST
    if bundle.is_symlink() or manifest.is_symlink() or not manifest.is_file():
        fail(f"Manifeste absent ou lien refusé : {manifest}")
    if not re.fullmatch(HEX, reference) or sha256(manifest) != reference:
        fail("SHA256 du manifeste différent de la référence approuvée.")
    data = json.loads(manifest.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)
    fields = {"schema", "prepared_at", "platform", "resources"}
    if (not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] not in (1, 2)
            or data.keys() != (fields | {"git"} if data["schema"] == 2 else fields)
            or not isinstance(data["prepared_at"], str) or not isinstance(data["resources"], list)):
        fail("Structure ou version du manifeste invalide.")
    if data["schema"] == 2:
        source = data["git"]
        if (not isinstance(source, dict) or source.keys() != {"commit", "worktree"}
                or not isinstance(source["commit"], str) or not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", source["commit"])
                or source["worktree"] not in ("clean", "dirty")):
            fail("Provenance Git du manifeste invalide.")
    datetime.fromisoformat(data["prepared_at"])
    actual_platform = local_platform()
    if data["platform"] != actual_platform:
        fail(f"Plateforme ou architecture incompatibles : bundle {data['platform']}, poste {actual_platform}.")

    entries = data["resources"]
    paths = set()
    for entry in entries:
        check_resource(bundle, entry)
        if entry["path"] in paths:
            fail(f"Ressource en double : {entry['path']}")
        paths.add(entry["path"])
    if not METADATA <= paths or (paths & EE_FILES and not EE_FILES <= paths):
        fail("Verrous ou ressources OCI incomplets.")
    directories = {str(PurePosixPath(path).parent) for path in paths} - {"."}
    if {child.name for child in bundle.iterdir()} != directories | {MANIFEST} | METADATA:
        fail("Le bundle contient un fichier ou un répertoire non inventorié.")
    for directory in directories:
        if {f"{directory}/{file.name}" for file in (bundle / directory).iterdir()} != {
            path for path in paths if path.startswith(f"{directory}/")
        }:
            fail(f"Ressources non inventoriées dans {directory}.")
    entries_by_type = {kind: [entry for entry in entries if entry["type"] == kind]
                       for kind in ("wheel", "collection", "role")}
    for kind, group in entries_by_type.items():
        if len({entry["name"] for entry in group}) != len(group):
            fail(f"Plusieurs versions d’une même ressource de type {kind}.")
    for kind, expected in (("wheel", pins()), ("collection", COLLECTIONS), ("role", dict.fromkeys(ROLES, "source"))):
        versions = {entry["name"]: entry["version"] for entry in entries_by_type[kind]}
        if any(versions.get(name) != version for name, version in expected.items()):
            fail(f"Versions épinglées absentes ou différentes : {kind}")
    if (bundle / "wheels.lock").read_text(encoding="utf-8") != wheel_lock(entries_by_type["wheel"]):
        fail("Verrou Python différent des wheels locales. Les sources réseau sont interdites.")
    requirements = json.loads((bundle / "requirements.yml").read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)
    if requirements != galaxy_requirements(entries):
        fail("Requirements Galaxy différents des archives locales. Les sources réseau sont interdites.")
    check_wheel_tags(bundle, entries_by_type["wheel"])
    check_collection_dependencies(bundle, entries_by_type["collection"], entries_by_type["wheel"])
    if paths & EE_FILES:
        final_id = image_receipts(bundle / "ee")[FINAL]
        if any(e["version"] != final_id for e in entries if e["path"] in EE_FILES):
            fail("Identifiants OCI incohérents entre manifeste et reçus.")
    print(f"OK · {len(paths)} ressources, {sum(e['size'] for e in entries)} octets, plateforme compatible", flush=True)
    return entries


def check_wheel_tags(bundle, wheels):
    # Ce code ne charge que le wheel pip, déjà comparé à la référence approuvée.
    bootstrap = bundle / "wheels" / f"pip-{PIP_VERSION}-py3-none-any.whl"
    run(sys.executable, "-I", "-B", "-c", """
import sys
sys.path.insert(0, sys.argv[1])
from pip._vendor.packaging.tags import sys_tags
from pip._vendor.packaging.utils import parse_wheel_filename

supported = set(sys_tags())
for filename in sys.argv[2:]:
    if supported.isdisjoint(parse_wheel_filename(filename)[3]):
        sys.exit(f"Wheel incompatible avec cet interpréteur : {filename}")
""", bootstrap, *(Path(e["path"]).name for e in wheels), env=tool_env())


def check_collection_dependencies(bundle, collections, wheels):
    versions = {entry["name"]: entry["version"] for entry in collections}
    constraints = []
    for entry in collections:
        name, version, dependencies = collection_info(bundle / entry["path"])
        if (name, version) != (entry["name"], entry["version"]) or not isinstance(dependencies, dict):
            fail(f"Identité ou dépendances de collection incohérentes : {name}")
        for dependency, specifier in dependencies.items():
            if dependency not in versions or not isinstance(specifier, str) or not specifier.strip():
                fail(f"Dépendance Galaxy absente ou invalide : {name} → {dependency}")
            constraints.append((name, dependency, versions[dependency], specifier))
    if constraints:
        core = next(e for e in wheels if e["name"] == "ansible-core")
        # Appliquer exactement la comparaison SemVer du Core épinglé, déjà vérifié.
        run(sys.executable, "-I", "-B", "-c", """
import json
import sys
from zipfile import ZipFile
sys.path.insert(0, sys.argv[1])

# Le paquet Galaxy complet suppose que ses fichiers YAML ont été installés.
# Le comparateur pur et ses imports utilitaires fonctionnent depuis le wheel.
with ZipFile(sys.argv[1]) as core:
    source = core.read("ansible/galaxy/dependency_resolution/versioning.py")
namespace = {}
exec(compile(source, "ansible/galaxy/dependency_resolution/versioning.py", "exec"), namespace)

for owner, dependency, version, specifier in json.loads(sys.argv[2]):
    if not namespace["meets_requirements"](version, specifier):
        sys.exit(f"Contrainte Galaxy insatisfaite : {owner} → {dependency} {specifier} (bundle {version})")
""", bundle / core["path"], json.dumps(constraints), env=tool_env())


def install_python(bundle, venv, env):
    run(sys.executable, "-m", "venv", "--without-pip", venv, env=env)
    python = venv / "bin/python"
    # Amorcer pip depuis son wheel contrôlé, même si ensurepip est absent du poste.
    bootstrap = bundle / "wheels" / f"pip-{PIP_VERSION}-py3-none-any.whl"
    run(python, "-I", "-c", "import runpy, sys; sys.path.insert(0, sys.argv.pop(1)); "
        "runpy.run_module('pip', run_name='__main__')", bootstrap,
        "install", "--ignore-installed", "--no-index", "--only-binary=:all:", "--no-deps",
        "--no-cache-dir", "--require-hashes", "--find-links", bundle / "wheels", "-r", bundle / "wheels.lock", env=env)
    run(python, "-m", "pip", "check", env=env)
    return python


def preflight_images(engine, references):
    # Sur un moteur inaccessible, « images » échoue avant toute installation.
    run(engine, "image", "ls", "--format", "{{.ID}}", stdout=subprocess.DEVNULL)
    for reference, expected_id in references.items():
        result = subprocess.run([engine, "image", "inspect", reference], capture_output=True, text=True)
        if result.returncode == 0:
            actual = json.loads(result.stdout)[0]
            if (actual["Id"].removeprefix("sha256:"), actual["Architecture"]) != (expected_id, oci_arch()):
                fail(f"Un tag OCI local désigne une autre image : {reference}. Utilisez un moteur isolé.")


def install(args):
    bundle, target = args.bundle, args.target
    entries = verify_bundle(bundle, args.sha256)
    references = {}
    if args.engine:
        if not any(item["type"] == "oci" for item in entries):
            fail("Archive OCI absente de ce bundle.")
        references = image_receipts(bundle / "ee")
        preflight_images(args.engine, references)

    new_directory(target)
    env = tool_env()
    set_ansible_home(env, target)
    env.update(ANSIBLE_COLLECTIONS_PATH=str(target / "collections"), ANSIBLE_ROLES_PATH=str(target / "roles"))
    python = install_python(bundle, target / "venv", env)
    expected = {e["name"]: e["version"] for e in entries if e["type"] == "wheel"}
    run(python, "-I", "-c", """
import importlib.metadata as metadata
import json
import re
import sys

expected = sorted(json.loads(sys.argv[1]).items())
actual = sorted((re.sub(r"[-_.]+", "-", d.metadata["Name"]).lower(), d.version)
                for d in metadata.distributions())
if actual != expected:
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    sys.exit(f"Distributions différentes du verrou : manquantes {missing}, surnuméraires {extra}, "
             f"nombre observé {len(actual)}, nombre attendu {len(expected)}")
""", json.dumps(expected), env=env)

    galaxy = python.parent / "ansible-galaxy"
    # Le cwd est la racine du bundle transféré, où résident les archives.
    run(galaxy, "collection", "install", "--offline", "--no-deps", "-r", "requirements.yml",
        "-p", target / "collections", cwd=bundle, env=env)
    run(galaxy, "role", "install", "--no-deps", "-r", "requirements.yml",
        "-p", target / "roles", cwd=bundle, env=env)
    for entry in entries:
        if entry["type"] == "collection":
            namespace, name = entry["name"].split(".")
            descriptor = target / "collections/ansible_collections" / namespace / name / "MANIFEST.json"
            if json.loads(descriptor.read_text(encoding="utf-8"))["collection_info"]["version"] != entry["version"]:
                fail(f"Version de collection installée incorrecte : {entry['name']}")
        elif entry["type"] == "role" and not (target / "roles" / entry["name"] / "tasks/main.yml").is_file():
            fail(f"Rôle non installé : {entry['name']}")
    if args.engine:
        run(args.engine, "load", "-i", bundle / "ee/images.tar")
        for reference, expected_id in references.items():
            if image_info(args.engine, reference) != (expected_id, oci_arch()):
                fail(f"Image importée différente du reçu : {reference}")
        (target / "ee").mkdir()
        for name in EE_RECEIPTS:
            shutil.copyfile(bundle / "ee" / name, target / "ee" / name)
    print(f"OK · installation locale dans {target}")


def absolute_path(value):
    return Path(os.path.abspath(value))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, callback in (("prepare", prepare), ("verify", None), ("install", install)):
        command = commands.add_parser(name)
        command.set_defaults(callback=callback)
        command.add_argument("bundle", type=absolute_path, help="racine du lot transférable")
        if name != "prepare":
            command.add_argument("--sha256", required=True, help="empreinte du manifeste obtenue par un canal fiable")
        if name != "verify":
            command.add_argument("--engine", choices=("docker", "podman"), help="inclure les deux images EE")
        if name == "prepare":
            command.description = "Télécharge depuis PyPI et Galaxy. La destination doit être absente."
            command.add_argument("--ee-state", type=absolute_path, default=ROOT / ".lab/22", help="répertoire des reçus EE")
        if name == "install":
            command.description = "Installe depuis un bundle vérifié. La destination doit être absente."
            command.add_argument("target", type=absolute_path, help="destination du venv et des contenus Galaxy")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        if args.callback is None:
            verify_bundle(args.bundle, args.sha256)
        else:
            args.callback(args)
    except (ValueError, KeyError, TypeError, OSError, tarfile.TarError, subprocess.CalledProcessError) as error:
        print(f"Refus · {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
