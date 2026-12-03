#!/usr/bin/env python3
"""Check PDC repository consistency; this is not an access-control boundary."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


DIRECTORIES = (
    "ssots", "literature/papers", "literature/evidence", "literature/research_gaps",
    "hypotheses/proposed", "hypotheses/rejected", "hypotheses/validated",
    "formal/lean", "formal/tla", "simulator", "baselines", "algorithms",
    "evaluation/correctness", "evaluation/performance", "evaluation/statistics",
    "evaluation/holdout", "experiments", "research_memory", "findings", "papers",
    "harness/agents", "harness/policies", "harness/orchestration",
)
REQUIRED_FILES = (
    "README.md", "AGENTS.md", "LICENSE",
    "ssots/research_vision.md", "ssots/research_questions.md",
    "ssots/research_strategy.md", "ssots/acceptance_criteria.yaml",
    "ssots/research_constitution.md", "ssots/milestones.md",
    "literature/papers/index.json", "harness/agents/roles.md",
    "harness/policies/access_policy.json", "harness/policies/promotion.md",
    "harness/policies/protected_files.json", "harness/orchestration/research_loop.md",
    "research_memory/2026-12-03-repository-alignment.md",
)
ORIGINAL_CONTROL_FILES = {
    "ssots/acceptance_criteria.yaml", "ssots/research_constitution.md", "ssots/milestones.md"
}
IGNORED_DIRS = {".git", ".venv", ".work", "__pycache__"}


def check(root):
    errors = []
    stats = {"required_directories": len(DIRECTORIES), "screened_papers": 0,
             "preserved_evidence_records": 0, "protected_files": 0,
             "local_markdown_links": 0}

    def error(message):
        errors.append(message)

    def safe_path(value):
        if not isinstance(value, str) or not value:
            raise ValueError("Expected a nonempty repository-relative path")
        relative = Path(value)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Unsafe relative path: " + value)
        path = root / relative
        for part in [path] + list(path.parents):
            if part == root:
                break
            if part.is_symlink():
                raise ValueError("Symlink is not allowed in a checked path: " + value)
        return path

    def read_json(relative):
        try:
            return json.loads(safe_path(relative).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            error(relative + ": " + str(exc))
            return None

    for relative in DIRECTORIES:
        path = safe_path(relative)
        if not path.is_dir():
            error("Missing directory: " + relative)
        if relative != "ssots" and not (path / "README.md").is_file():
            error("Missing directory guide: " + relative + "/README.md")
    for relative in REQUIRED_FILES:
        try:
            if not safe_path(relative).is_file():
                error("Missing required file: " + relative)
        except ValueError as exc:
            error(str(exc))

    # Inspect names only: never open potential holdout content.
    holdout = root / "evaluation/holdout"
    if holdout.is_dir():
        for item in holdout.iterdir():
            if item.name != "README.md" or not item.is_file() or item.is_symlink():
                error("Unexpected public holdout entry: " + str(item.relative_to(root)))

    index = read_json("literature/papers/index.json")
    if index is not None:
        if not isinstance(index, dict) or index.get("schema_version") != 1:
            error("Unsupported literature index schema")
        elif index.get("count_semantics") != "screened_distinct_works":
            error("Literature counts must denote screened distinct works")
        else:
            papers = index.get("papers")
            if not isinstance(papers, list):
                error("Literature papers must be a list")
                papers = []
            stats["screened_papers"] = len(papers)
            identities = {"id": set(), "title": set(), "doi": set(), "note_path": set()}
            indexed_notes = set()
            for paper in papers:
                if not isinstance(paper, dict):
                    error("Invalid literature entry")
                    continue
                label = str(paper.get("id", "unknown"))
                for key in identities:
                    value = paper.get(key)
                    if key == "doi" and value is None:
                        continue
                    if not isinstance(value, str) or not value.strip():
                        error(label + ": missing " + key)
                        continue
                    normalized = value.strip().casefold()
                    if key == "doi":
                        normalized = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", normalized)
                    if key == "title":
                        normalized = re.sub(r"[^a-z0-9]", "", normalized)
                    if normalized in identities[key]:
                        error("Duplicate literature " + key + ": " + value)
                    identities[key].add(normalized)
                if not isinstance(paper.get("year"), int) or not paper.get("evidence_depth"):
                    error(label + ": year and evidence depth are required")
                if not isinstance(paper.get("independently_reproduced"), bool):
                    error(label + ": explicit independent-reproduction status required")
                if paper.get("independently_reproduced") and not paper.get("reproduction_record_path"):
                    error(label + ": reproduction assertion lacks an evidence record")
                for key, prefix in (("note_path", "literature/papers/"),
                                    ("evidence_path", "literature/evidence/")):
                    value = paper.get(key)
                    try:
                        path = safe_path(value)
                        if not value.startswith(prefix) or not path.is_file():
                            error(label + ": invalid " + key + ": " + str(value))
                        if key == "note_path":
                            indexed_notes.add(value)
                    except (ValueError, TypeError) as exc:
                        error(label + ": " + str(exc))
            actual_notes = {str(p.relative_to(root)) for p in (root / "literature/papers").glob("*.md")
                            if p.name != "README.md"}
            if actual_notes != indexed_notes:
                error("Literature note files and index differ")

    manifest = read_json("harness/policies/protected_files.json")
    if manifest is not None:
        if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
            error("Unsupported integrity manifest schema")
        else:
            records = manifest.get("files", [])
            covered = set()
            for record in records:
                try:
                    value = record["path"]
                    covered.add(value)
                    checked_path = safe_path(value)
                    if checked_path.relative_to(root).parts[:2] == ("evaluation", "holdout"):
                        raise ValueError("Holdout contents must not be read by this checker")
                    actual = hashlib.sha256(checked_path.read_bytes()).hexdigest()
                    if actual != record["sha256"]:
                        error("Protected file hash mismatch: " + value)
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    error("Invalid protected-file entry: " + str(exc))
            stats["protected_files"] = len(records)
            if not ORIGINAL_CONTROL_FILES.issubset(covered):
                error("Original constitution, criteria, and milestones must be covered")
            preserved = manifest.get("preserved_evidence", [])
            for record in preserved:
                try:
                    path = safe_path(record["canonical_path"])
                    if path.relative_to(root).parts[:2] != ("literature", "evidence"):
                        raise ValueError("Preserved evidence must be inside literature/evidence")
                    if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
                        error("Preserved evidence changed: " + record["canonical_path"])
                    legacy = safe_path(record["original_path"])
                    if not legacy.is_file():
                        error("Missing compatibility link: " + record["original_path"])
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    error("Invalid preserved-evidence entry: " + str(exc))
            stats["preserved_evidence_records"] = len(preserved)

    # Validate relative navigation without opening any holdout content, including its guide.
    for md in root.rglob("*.md"):
        relative = md.relative_to(root)
        if any(part in IGNORED_DIRS for part in relative.parts):
            continue
        if str(relative).startswith("evaluation/holdout/"):
            continue
        if md.is_symlink():
            error("Markdown symlink: " + str(relative))
            continue
        try:
            content = md.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            error(str(relative) + ": " + str(exc))
            continue
        for raw in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            target = raw.split(' "', 1)[0].strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (md.parent / unquote(parsed.path)).resolve()
            stats["local_markdown_links"] += 1
            try:
                destination.relative_to(root)
            except ValueError:
                error("Link leaves repository: " + str(relative) + " -> " + target)
                continue
            if not destination.exists():
                error("Broken link: " + str(relative) + " -> " + target)

    return {"ok": not errors, "checks": stats, "errors": errors,
            "scope": "repository consistency only",
            "permission_isolation_enforced": False,
            "scientific_validation_performed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.root.resolve()
    result = check(root)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
