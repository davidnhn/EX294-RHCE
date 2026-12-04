"""Comparaisons des observations natives. Les valeurs observées restent privées."""

import configparser
import ipaddress
import json
import re
import shlex


HEX = r"[a-f0-9]{64}"
MATCHERS = {"stdout", "regex", "sha256", "tokens", "json", "ini", "addresses",
            "nfs", "nfs4", "cron", "sudo", "selinux-port"}


def cron_rows(text):
    rows = []
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#") or re.match(r"\s*\w+\s*=", line):
            continue
        rows.append(shlex.split(line, comments=False))
    return rows


def cron_matches(text, expected):
    minute_sets = {"*/5", "0-59/5", ",".join(str(minute) for minute in range(0, 60, 5))}
    return any(len(row) >= 7 and row[0] in minute_sets and row[1:5] == ["*"] * 4
               and row[5:] == expected for row in cron_rows(text))


def port_type(text, expected):
    for line in text.splitlines():
        fields = line.split(maxsplit=2)
        if len(fields) != 3 or fields[:2] != ["http_port_t", "tcp"]:
            continue
        for token in fields[2].split(","):
            bounds = [int(value) for value in token.strip().split("-")]
            if bounds[0] <= expected <= bounds[-1]:
                return True
    return False


def nfs_mount(text, expected, version4=False):
    rows = text.splitlines()
    if len(rows) != 1 or len(rows[0].split()) != 3:
        return False
    source, kind, options = rows[0].split()
    options = set(options.split(","))
    if version4:
        explicit = {v.split("=", 1)[1] for v in options if v.startswith(("vers=", "nfsvers="))}
        if any(not re.fullmatch(r"4(?:\.\d+)?", v) for v in explicit) or (kind != "nfs4" and not explicit):
            return False
    return source in expected and kind in {"nfs", "nfs4"} and "ro" in options and not options & {"rw", "noauto"}


def sudo_policy(text, permitted):
    # -ll encode les blocs avec l'identité RunAs et les commandes résolues.
    # Plusieurs droits, groupes RunAs alternatifs et jokers doivent être visibles.
    entries = text.split("Sudoers entry:")[1:]
    if not entries:
        return False
    for entry in entries:
        lines = [line.strip() for line in entry.splitlines() if line.strip()]
        if not lines or "Commands:" not in lines or "RunAsUsers: root" not in lines:
            return False
        if any(line.startswith("RunAsGroups:") and line != "RunAsGroups: root" for line in lines):
            return False
        if lines[lines.index("Commands:") + 1:] not in [[permitted], [f"{permitted} -u"]]:
            return False
    return True


def matches(kind, output, expected, proof):
    if kind == "stdout":
        return output == expected
    if kind == "regex":
        return re.fullmatch(expected, output) is not None
    if kind == "sha256":
        return output.split()[:1] == [proof[expected]]
    if kind == "tokens":
        return set(expected) <= set(output.split())
    if kind == "json":
        data = json.loads(output)
        return isinstance(data, dict) and all(type(data.get(k)) is type(v) and data[k] == v for k, v in expected.items())
    if kind == "ini":
        config = configparser.ConfigParser(interpolation=None)
        config.read_string(output)
        section, key, value = expected
        return section in config and key in config[section] and config[section][key] == value
    if kind == "addresses":
        addresses = {str(ipaddress.IPv4Address(line.split()[0])) for line in output.splitlines() if line.split()}
        return addresses == set(expected)
    if kind in {"nfs", "nfs4"}:
        return nfs_mount(output, expected, version4=(kind == "nfs4"))
    if kind == "cron":
        return cron_matches(output, expected)
    if kind == "sudo":
        return sudo_policy(output, expected)
    if kind == "selinux-port":
        return port_type(output, expected)
    raise ValueError("Comparateur inconnu.")


def observation_result(observation, expected, proof, candidate_tool=False):
    if observation is None:
        return "BLOCKED", "missing_probe"
    if observation == {"status": "BLOCKED"}:
        return "BLOCKED", "unavailable_probe"
    if (not isinstance(observation, dict) or set(observation) != {"rc", "stdout"}
            or type(observation["rc"]) is not int or not isinstance(observation["stdout"], str)
            or not 0 <= observation["rc"] <= 255 or len(observation["stdout"]) > 262144):
        raise ValueError("Observation native incohérente.")
    if observation["rc"] in (125, 126, 127) and not candidate_tool:
        return "BLOCKED", "unavailable_tool"
    if "sha256" in expected and expected["sha256"] not in proof:
        return "BLOCKED", "missing_operator_proof"
    if observation["rc"] != expected.get("rc", 0):
        return "FAIL", "command_return"
    output = observation["stdout"].rstrip("\n")
    try:
        passed = all(matches(kind, output, value, proof) for kind, value in expected.items() if kind != "rc")
    except (ValueError, KeyError, TypeError, configparser.Error):
        passed = False
    return ("PASS", "confirmed") if passed else ("FAIL", "unexpected_state")
