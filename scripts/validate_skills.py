#!/usr/bin/env python3
"""Validate portable skill structure, coverage, and linked local resources."""
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit

from catalog import load_catalog, render_catalog

try:
    import yaml
except ImportError:
    raise SystemExit("Install development requirements: python3 -m pip install -r requirements-dev.txt")

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SCAFFOLD = re.compile(
    r"\b(?:TODO|TBD)\b|lorem ipsum|replace me|placeholder text|"
    r"example description|write (?:your )?instructions here|[<\[]insert\b",
    re.IGNORECASE,
)


def local_markdown_links(document, text):
    """Return resolved local Markdown targets named in a document."""
    targets = set()
    for raw_target in LINK.findall(text):
        target = raw_target.strip().strip("<>")
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        targets.add((document.parent / unquote(parsed.path)).resolve())
    return targets


def validate(skill):
    errors = []
    if skill.is_symlink():
        return [f"{skill.name}: skill directory must not be a symlink"]
    for path in skill.rglob("*"):
        if path.is_symlink():
            errors.append(f"{path.relative_to(ROOT)}: symlinks are not allowed in portable skills")

    entry = skill / "SKILL.md"
    if not entry.is_file() or entry.is_symlink():
        return errors + [f"{skill.name}: missing regular SKILL.md"]
    text = entry.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        return errors + [f"{skill.name}: missing YAML frontmatter"]
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        return errors + [f"{skill.name}: invalid YAML: {exc}"]
    if not isinstance(meta, dict):
        return errors + [f"{skill.name}: frontmatter must be a mapping"]
    name = meta.get("name")
    if not isinstance(name, str) or not NAME.fullmatch(name) or len(name) > 64 or name != skill.name:
        errors.append(f"{skill.name}: name must match directory and Agent Skills naming rules")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        errors.append(f"{skill.name}: description must be a nonempty string of at most 1024 characters")
    if meta.get("license") != "MIT":
        errors.append(f"{skill.name}: declare the repository's MIT license")
    if not parts[2].strip():
        errors.append(f"{skill.name}: missing instruction body")
    if len(text.splitlines()) >= 500:
        errors.append(f"{skill.name}: move detailed material to references; entry point must be under 500 lines")

    assets_dir = skill / "assets"
    assets = (
        sorted(path for path in assets_dir.rglob("*.md") if path.is_file() and not path.is_symlink())
        if assets_dir.is_dir()
        else []
    )
    if len(assets) != 1:
        errors.append(f"{skill.name}: expected exactly one Markdown template in assets/, found {len(assets)}")
    elif not assets[0].read_text(encoding="utf-8").strip():
        errors.append(f"{assets[0].relative_to(ROOT)}: template must not be empty")

    worked_example = skill / "references" / "worked-example.md"
    if not worked_example.is_file() or worked_example.is_symlink():
        errors.append(f"{skill.name}: missing regular references/worked-example.md")
    elif not worked_example.read_text(encoding="utf-8").strip():
        errors.append(f"{worked_example.relative_to(ROOT)}: worked example must not be empty")

    support_markdown = {
        path.resolve()
        for folder in (skill / "assets", skill / "references")
        if folder.is_dir()
        for path in folder.rglob("*.md")
        if path.is_file() and not path.is_symlink()
    }
    entry_links = local_markdown_links(entry, text)
    for resource in sorted(support_markdown):
        if resource not in entry_links:
            errors.append(
                f"{resource.relative_to(ROOT)}: every asset/reference Markdown file must be linked from SKILL.md"
            )

    for document in skill.rglob("*.md"):
        if document.is_symlink():
            continue
        document_text = document.read_text(encoding="utf-8")
        if SCAFFOLD.search(document_text):
            errors.append(f"{document.relative_to(ROOT)}: contains an unfinished scaffold marker")
        for resolved in local_markdown_links(document, document_text):
            if not resolved.is_relative_to(skill.resolve()):
                errors.append(
                    f"{document.relative_to(ROOT)}: resource escapes the self-contained skill: {resolved}"
                )
            elif not resolved.exists():
                errors.append(f"{document.relative_to(ROOT)}: missing local resource: {resolved}")
    if (skill / "agents").exists():
        errors.append(f"{skill.name}: keep host-specific agents/ configuration outside the portable skill directory")
    return errors


def load_coverage(errors):
    """Load catalog, demo, and evaluation registries and validate exact coverage."""
    try:
        catalog = load_catalog()
    except (AssertionError, KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        errors.append(f"Phase catalog: {exc}")
        return None

    try:
        demos = json.loads((ROOT / "site" / "demos.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"Demo registry: {exc}")
        demos = []
    try:
        eval_registry = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"Evaluation registry: {exc}")
        eval_registry = {}

    draft_slugs = {entry["slug"] for entry in catalog["skills"] if entry["status"] == "draft"}
    skill_slugs = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}

    demo_slugs = []
    if not isinstance(demos, list):
        errors.append("Demo registry: top level must be a list")
    else:
        for index, demo in enumerate(demos):
            if not isinstance(demo, dict) or not isinstance(demo.get("slug"), str):
                errors.append(f"Demo registry: entry {index} needs a string slug")
                continue
            demo_slugs.append(demo["slug"])
    if len(demo_slugs) != len(set(demo_slugs)):
        errors.append("Demo registry: duplicate skill slug")

    registry_version = eval_registry.get("version") if isinstance(eval_registry, dict) else None
    if registry_version != 1:
        errors.append("Evaluation registry: version must be 1")
    cases = eval_registry.get("cases") if isinstance(eval_registry, dict) else None
    if not isinstance(cases, dict):
        errors.append("Evaluation registry: cases must be an object keyed by skill slug")
        cases = {}
    for slug, case in cases.items():
        if not isinstance(slug, str) or not NAME.fullmatch(slug) or not isinstance(case, dict):
            errors.append(f"Evaluation registry: invalid case entry {slug!r}")
            continue
        prompt = case.get("prompt")
        checks = case.get("checks")
        if not isinstance(prompt, str) or not prompt.strip():
            errors.append(f"Evaluation registry: {slug} needs a nonempty prompt")
        if not isinstance(checks, list) or not checks or any(
            not isinstance(item, str) or not item.strip() for item in checks
        ):
            errors.append(f"Evaluation registry: {slug} needs a nonempty list of checks")
        if SCAFFOLD.search(json.dumps(case)):
            errors.append(f"Evaluation registry: {slug} contains an unfinished scaffold marker")

    coverage = {
        "catalog drafts": draft_slugs,
        "skill directories": skill_slugs,
        "demo entries": set(demo_slugs),
        "evaluation cases": set(cases),
    }
    for label, slugs in coverage.items():
        missing = sorted(draft_slugs - slugs)
        extra = sorted(slugs - draft_slugs)
        if missing or extra:
            details = []
            if missing:
                details.append("missing " + ", ".join(missing))
            if extra:
                details.append("extra " + ", ".join(extra))
            errors.append(f"Coverage parity ({label}): {'; '.join(details)}")
    return catalog


def main():
    skills = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
    if not skills:
        print("No skills found", file=sys.stderr)
        return 1
    errors = [error for skill in skills for error in validate(skill)]
    catalog = load_coverage(errors)
    if catalog is not None:
        for entry in catalog["skills"]:
            if entry["status"] != "draft":
                continue
            text = (ROOT / "skills" / entry["slug"] / "SKILL.md").read_text(encoding="utf-8")
            frontmatter = yaml.safe_load(text.split("---", 2)[1])
            metadata = frontmatter.get("metadata", {}) if isinstance(frontmatter, dict) else {}
            expected = ",".join(map(str, entry["phases"]))
            if (
                not isinstance(metadata, dict)
                or metadata.get("phases") != expected
                or metadata.get("phase-framework") != catalog["framework"]["id"]
            ):
                errors.append(f"{entry['slug']}: phase metadata differs from catalog.json")
        try:
            current_docs = (ROOT / "docs" / "skill-catalog.md").read_text(encoding="utf-8")
            if current_docs != render_catalog(catalog):
                errors.append("Phase catalog docs are stale; run python3 scripts/catalog.py")
        except OSError as exc:
            errors.append(f"Phase catalog docs: {exc}")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print(
        f"Validated {len(skills)} skills: frontmatter, complete linked resources, portable structure, "
        "phase metadata, and exact demo/evaluation coverage."
    )
    print("This check does not evaluate agent behavior or engineering validity.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
