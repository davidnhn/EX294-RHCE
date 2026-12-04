#!/usr/bin/env python3
"""Vérifier la sélection et les trois récapitulatifs d’une convergence."""
import json
import os
import re
import subprocess
import sys


HOST_COUNT = re.compile(r"^\s*hosts \((\d+)\):\s*$")
RECAP = re.compile(
    r"^\s*(\S+)\s*:\s+ok=(\d+)\s+changed=(\d+)\s+unreachable=(\d+)"
    r"\s+failed=(\d+)\s+skipped=(\d+)\s+rescued=(\d+)\s+ignored=(\d+)\s*$"
)


def listed_hosts(stdout):
    hosts = set()
    lines = iter(stdout.splitlines())
    for line in lines:
        match = HOST_COUNT.fullmatch(line)
        if match:
            for _ in range(int(match[1])):
                host = next(lines, "").strip()
                if not host or any(char.isspace() for char in host):
                    raise ValueError("Liste d’hôtes Ansible tronquée ou invalide.")
                hosts.add(host)
    if not hosts:
        raise ValueError("Aucun hôte sélectionné par le playbook.")
    return hosts


def same_hosts(expected, actual, phase):
    if expected != actual:
        missing = ", ".join(sorted(expected - actual)) or "aucun"
        extra = ", ".join(sorted(actual - expected)) or "aucun"
        raise ValueError(f"{phase} — hôtes manquants : {missing}. Hôtes inattendus : {extra}.")


def recap_rows(stdout, phase):
    _, separator, recap = stdout.rpartition("PLAY RECAP")
    if not separator:
        raise ValueError(f"{phase} — récapitulatif Ansible absent.")
    rows = {}
    for line in recap.splitlines()[1:]:
        if not line.strip():
            continue
        match = RECAP.fullmatch(line)
        if not match or match[1] in rows:
            raise ValueError(f"{phase} — ligne de récapitulatif invalide ou dupliquée : {line}")
        rows[match[1]] = tuple(map(int, match.groups()[1:]))
    return rows


def check_recap(stdout, expected, phase, allow_changes=False):
    rows = recap_rows(stdout, phase)
    same_hosts(expected, rows.keys(), phase)
    for host, (ok, changed, unreachable, failed, _, rescued, ignored) in rows.items():
        if unreachable or failed or rescued or ignored or not ok or (changed and not allow_changes):
            raise ValueError(
                f"{phase} — {host}: ok={ok} changed={changed} unreachable={unreachable} "
                f"failed={failed} rescued={rescued} ignored={ignored}"
            )


def run(playbook, args, env, listing=False):
    command = ["ansible-playbook", playbook, *args]
    if listing:
        return subprocess.check_output([*command, "--list-hosts"], text=True, env=env)
    # On laisse stderr visible et stdout en direct, y compris les invites SSH/Vault.
    with subprocess.Popen(command, stdout=subprocess.PIPE, text=True, env=env) as process:
        log = []
        for line in process.stdout:
            print(line, end="", flush=True)
            log.append(line)
        return "".join(log), process.wait()


def reject_ambient_tags(env):
    settings = json.loads(subprocess.check_output(
        ["ansible-config", "dump", "--only-changed", "--format", "json"], text=True, env=env,
    ))
    for setting in settings:
        name = setting["name"]
        if name in {"TAGS_RUN", "TAGS_SKIP"}:
            neutral = {"", "all"} if name == "TAGS_RUN" else {""}
            if set(setting["value"]) - neutral:
                raise ValueError(f"Sélection partielle par tags : {name} ({setting['origin']}).")


def converge(deployment, verification, args, declared=None):
    incompatible = {
        "--check", "--syntax-check", "--list-hosts", "--list-tasks", "--list-tags",
        "--step", "--start-at-task", "--tags", "--skip-tags",
    }
    if any(arg.split("=")[0] in incompatible or (not arg.startswith("--") and
           (arg.startswith("-t") or re.fullmatch(r"-[bCDkKv]*C[bCDkKv]*", arg))) for arg in args):
        raise ValueError("Utilisez des exécutions intégrales. --limit reste disponible pour un sous-parc explicite.")
    env = dict(os.environ, LC_ALL="C.UTF-8", ANSIBLE_NOCOLOR="1",
               ANSIBLE_FORCE_COLOR="0", ANSIBLE_STDOUT_CALLBACK="default")
    reject_ambient_tags(env)
    expected = listed_hosts(run(verification, args, env, listing=True))
    if declared is not None:
        same_hosts(declared, expected, "Sélection de la vérification")
    same_hosts(expected, listed_hosts(run(deployment, args, env, listing=True)), "Sélection du déploiement")
    phases = [
        (deployment, "Premier passage", True),
        (deployment, "Second passage", False),
        (verification, "Vérification indépendante", False),
    ]
    for playbook, label, allow_changes in phases:
        stdout, status = run(playbook, args, env)
        check_recap(stdout, expected, label, allow_changes=allow_changes)
        if status:
            raise ValueError(f"{label} — ansible-playbook a renvoyé le code {status}.")
    print("Convergence vérifiée :", ", ".join(sorted(expected)))


def main(args):
    try:
        declared = None
        if args[:1] == ["--expect-hosts"] and len(args) >= 2:
            aliases = args[1].split(",")
            if any(not alias or any(char.isspace() for char in alias) for alias in aliases):
                raise ValueError("--expect-hosts attend une liste d’alias séparés par des virgules.")
            declared, args = set(aliases), args[2:]
        if len(args) < 2:
            raise ValueError("Usage : check-convergence.sh [--expect-hosts ALIAS,...] DÉPLOIEMENT VÉRIFICATION [OPTIONS]")
        converge(args[0], args[1], args[2:], declared)
    except subprocess.CalledProcessError as error:
        # La ligne de commande peut contenir des variables fournies par l’opérateur.
        print(f"Convergence refusée : la sélection Ansible a échoué (code {error.returncode}).", file=sys.stderr)
        return 1
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print(f"Convergence refusée : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
