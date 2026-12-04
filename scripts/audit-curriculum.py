#!/usr/bin/env python3
"""Vérifier les ressources, les références aux objectifs et les barèmes."""

from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "exams"))
from grading import read_json, validate


PROJECT_PAGES = {
    "README.md", "01-theory.md", "02-guided-lab.md",
    "03-independent-exercises.md", "04-troubleshooting.md",
    "05-exam-challenges.md", "06-cheatsheet.md", "reset/README.md",
}


def audit():
    errors = []
    projects = sorted((ROOT / "projects").glob("[0-9][0-9]-*"))
    if [project.name[:2] for project in projects] != [f"{i:02}" for i in range(25)]:
        errors.append("La série des projets 00 à 24 est incomplète ou contient un doublon.")
    for project in projects:
        for page in sorted(PROJECT_PAGES):
            if not (project / page).is_file():
                errors.append(f"{project.relative_to(ROOT)}/{page} absent")
        for area in ("solution", "tests"):
            if not any((project / area).glob("*")):
                errors.append(f"{project.relative_to(ROOT)}/{area} vide")

    objectives_text = (ROOT / "EXAM-OBJECTIVES.md").read_text(encoding="utf-8")
    objectives = re.findall(r"^\| (EX(?:200|294)-[^ ]+) \| .* \| Fourni \|$", objectives_text, re.M)
    counts = Counter(objective.split("-", 1)[0] for objective in objectives)
    if counts != {"EX294": 58, "EX200": 62} or len(objectives) != len(set(objectives)):
        errors.append(f"Matrice incomplète ou objectifs dupliqués : {dict(counts)}")

    expected = {"01": 90, "02": 150, **dict.fromkeys(("03", "04", "05", "06", "07", "08"), 240)}
    exams = {path.name[5:]: path for path in (ROOT / "exams").glob("exam-*") if path.is_dir()}
    if expected.keys() - exams.keys():
        errors.append("Il manque au moins un examen de la série initiale.")
    covered = set()
    for number, path in sorted(exams.items()):
        for page in ("README.md", "rubric.json", "solution/README.md", "solution/site.yml", "reset/README.md"):
            if not (path / page).is_file():
                errors.append(f"{path.relative_to(ROOT)}/{page} absent")
        rubric_path = path / "rubric.json"
        if not rubric_path.is_file():
            continue
        try:
            rubric = read_json(rubric_path)
            validate(rubric, number)
        except (ValueError, KeyError, TypeError) as error:
            errors.append(f"Barème de l’examen {number} : {error}")
            continue
        if number in expected and rubric["minutes"] != expected[number]:
            errors.append(f"Durée incorrecte pour l’examen {number}.")
        used = {objective for row in rubric["criteria"] for objective in row["objectives"]}
        covered.update(used)
        if used - set(objectives):
            errors.append(f"Références inconnues dans l’examen {number} : {sorted(used - set(objectives))}.")
        if number in {"06", "07", "08"}:
            subject = (path / "README.md").read_text(encoding="utf-8")
            tasks = re.findall(rf"^\| ({number}-[A-Z]) \| [^\n]+ \| (\d+) \|$", subject, re.M)
            rubric_points = [(row["id"], str(sum(part["points"] for part in row["components"])))
                             for row in rubric["criteria"]]
            if len(tasks) != 19 or tasks != rubric_points or not (path / "starter").is_dir() or not (path / "setup").is_dir():
                errors.append(f"Les 19 tâches, points ou ressources sont incohérents dans l’examen {number}.")

    ex294 = {objective for objective in objectives if objective.startswith("EX294-")}
    coverage = (ROOT / "EXAM-COVERAGE.md").read_text(encoding="utf-8")
    coverage_ids = re.findall(r"^\| (EX294-[^ |]+) · ", coverage, re.M)
    if Counter(coverage_ids) != Counter(ex294) or f"**{len(ex294 & covered)}/{len(ex294)}**" not in coverage:
        errors.append("La matrice EXAM-COVERAGE.md ne correspond pas aux rubriques.")

    pages = [*ROOT.glob("*.md")]
    for folder in ("docs", "projects", "exams"):
        pages.extend((ROOT / folder).rglob("*.md"))
    checked_links = 0
    for page in pages:
        content = page.read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", content)
        links.extend(re.findall(r"^\[[^\]]+\]:\s+(\S+)", content, re.M))
        for link in links:
            if "://" in link or link.startswith("#"):
                continue
            checked_links += 1
            if not (page.parent / link.split("#", 1)[0]).exists():
                errors.append(f"Lien relatif invalide dans {page.relative_to(ROOT)} : {link}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK · {len(projects)} projets, {len(objectives)} objectifs, {len(exams)} examens, "
          f"{checked_links} liens relatifs")
    return 0


if __name__ == "__main__":
    sys.exit(audit())
