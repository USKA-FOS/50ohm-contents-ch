#!/usr/bin/env python3
"""Freeze a staged canonical export for human review, or plan a three-way update."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


ALLOWED_STAGES = {"1F", "2W", "2A", "2F"}
PAYLOAD_DIRS = ("contents", "toc", "generator_extra_content", "latex")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path):
    path = Path(path)
    if not path.is_file():
        return None
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def git_head(repo):
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()


def payload_files(root):
    return {p.relative_to(root).as_posix(): sha(p)
            for name in PAYLOAD_DIRS for p in (root / name).rglob("*") if p.is_file()}


def section_gate(toc, snapshot):
    source = {}
    for item in snapshot["items"]:
        if item["id"] in source:
            raise ValueError(f"Duplicate German workflow item: {item['id']}")
        source[item["id"]] = item
    result = []
    seen = set()
    for chapter_num, chapter in enumerate(toc["chapters"], 1):
        for order_num, section in enumerate(chapter["sections"], 1):
            ident = section["ident"]
            if ident in seen:
                raise ValueError(f"Duplicate section: {ident}")
            seen.add(ident)
            german = source.get(ident, {})
            stage = (german.get("stage") or "").strip()
            allowed = stage in ALLOWED_STAGES
            result.append({
                "id": ident, "group_id": str(chapter_num), "order_num": order_num,
                "title": section["title"], "german_stage": stage,
                "german_updated_at": german.get("updated_at"),
                "status": "Freigegeben" if allowed else "Gesperrt",
                "reason": "german_first_review_completed" if allowed else "german_first_review_pending_or_unknown",
            })
    return result


def canonical_mapping(repo, language):
    result = {}
    for path in sorted((repo / "canonical").glob("*/*/object.meta.json")):
        meta = read_json(path)
        if not meta.get("active", True):
            continue
        source_path = meta.get("source", {}).get("path")
        if not source_path:
            continue
        for slot in meta.get("text_slots", []):
            files = slot.get("storage", {}).get("files", {})
            if slot.get("slot_key") not in {"body_markdown", "body_html", "body_text"}:
                continue
            selected = language if language in files else "de"
            if selected not in files:
                continue
            target = path.parent / files[selected]
            result[source_path] = {
                "object_id": meta["id"], "slot_key": slot["slot_key"],
                "canonical_file": target.relative_to(repo).as_posix(),
                "export_language": selected, "canonical_sha256": sha(target),
                "german_sha256": sha(path.parent / files["de"]) if "de" in files else None,
            }
    return result


def prepare(input_root, output, canonical_repo, language, german_snapshot, question_repo, generator_repo):
    if output.exists() and any(p.name != ".git" for p in output.iterdir()):
        raise ValueError("Output must be empty (a Git worktree .git entry is permitted)")
    snapshot = read_json(german_snapshot)
    gate = section_gate(read_json(input_root / "toc/HB.json"), snapshot)
    mappings = canonical_mapping(canonical_repo, language)
    for item in gate:
        source_path = f"contents/sections/{item['id']}.md"
        if source_path not in mappings or not (input_root / source_path).is_file():
            raise ValueError(f"Section has no canonical mapping or exported file: {source_path}")
    output.mkdir(parents=True, exist_ok=True)
    for name in PAYLOAD_DIRS:
        if (input_root / name).exists():
            shutil.copytree(input_root / name, output / name)
    shutil.copy2(input_root / "LICENSE", output / "LICENSE")
    files = {name: {"sha256": digest, **mappings.get(name, {})}
             for name, digest in payload_files(output).items()}
    provenance = {
        "contents_commit": git_head(canonical_repo), "questions_commit": git_head(question_repo),
        "generator_commit": git_head(generator_repo),
        "exporter_sha256": sha(Path(__file__)),
    }
    manifest = {
        "schema_version": 1, "language": language, "branch": f"review/{language}/main",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "initial_source": provenance, "last_sync_source": provenance,
        "german_gate_snapshot_at": snapshot["captured_at"],
        "allowed_german_stages": sorted(ALLOWED_STAGES), "sections": gate, "files": files,
        "baseline_policy": "initial-export.json is immutable; manifest.json records the last accepted synchronization",
    }
    write_json(output / "review/initial-export.json", manifest)
    write_json(output / "review/manifest.json", manifest)
    shutil.copy2(german_snapshot, output / "review/german-workflow.json")
    config = {
        "input": ".", "output": "./build", "language": language,
        "languages": ["de", "fr", "it"], "default_language": "de",
        "questions": "fragenkatalog_4.json", "questions_upstream": "fragenkatalog_4pre.json",
        "repo_base_url": "https://github.com/USKA-FOS/50ohm-contents-ch",
        "review_workflow": True, "generator_status": True, "shuffle_answers": False,
    }
    write_json(output / "review/build-config.json", config)
    (output / ".gitignore").write_text("/build/\n/.venv/\n__pycache__/\n/review.db\n/config.yaml\n", encoding="utf-8")
    counts = Counter(i["status"] for i in gate)
    (output / "README.md").write_text(f"""# {language.upper()} learning-material review

This branch contains the {language.upper()} generator inputs exported from the Swiss
canonical content. Edit `contents/sections/<section-ident>.md` through the review
site. Questions and generated media are supporting inputs, not question-review
targets. The canonical repository remains authoritative outside this review.

## Review eligibility

Only sections whose German review has reached `1F`, `2W`, `2A` or `2F` are
eligible. Blank, `1W`, `1A`, missing and unknown German states are blocked.
The gate applies per section, never to an entire chapter. This snapshot contains
{counts['Freigegeben']} eligible and {counts['Gesperrt']} blocked sections.
FR/IT review stages start blank; German approvals are not copied as approvals.
`review/manifest.json` lists each section and the reason for its status.

The German workflow snapshot is dated {snapshot['captured_at']}. It records a
workflow state, not proof that the current German canonical bytes were reviewed.
It is refreshed explicitly when preparing a later synchronization. It is not a
live connection to German progress.

## Builds and workflow

Use the normal `50ohm-generator` at the commit recorded in the manifest.
`review/build-config.json` contains the language-specific configuration; resolve
input and output paths before building from a separate generator checkout.
The review widgets expect `/review_workflow/{language}/`, the diff expects
`/50ohm-diff-worktrees/{language}/original/` and `/review/`, and edit links target
`review/{language}/main`. No automatic deployment workflow is enabled in this
test branch. Publishing the branch does not activate an ISQ service.

Initialize a separate workflow database using the manifest-aware
`initialize_content_review.py` in `50ohm-review-workflow-tool`. Its normal
reservation API rejects blocked sections; chapter reservations only include
eligible sections. Do not use the unrestricted `load_items.py` for this export.
Administrators and direct GitHub write access can bypass application controls.
Static previews alone do not provide authentication or a working review service.

## Updates and provenance

`review/initial-export.json` is the immutable initial baseline. The identical
initial `review/manifest.json` is the last accepted synchronization baseline.
Both record source commits, per-file SHA-256 values and canonical mappings.
Never regenerate this branch in place or reset it from the canonical.

The update planner compares baseline, reviewer branch and a fresh canonical
export. Reviewer-only changes are preserved. Concurrent changes are reported as
conflicts; a changed German source with unchanged target translation is reported
as requiring translation. Removals and structure changes require examination.
Do not advance the synchronization baseline until the proposed update has been
accepted. No FR/IT canonical importer is part of this test.
""", encoding="utf-8")
    return {"language": language, "sections": len(gate), "statuses": dict(counts), "files": len(files)}


def classify(base, reviewed, current):
    if reviewed == current:
        return "unchanged" if reviewed == base else "already_aligned"
    if reviewed == base:
        return "canonical_change" if current is not None else "canonical_removal"
    if current == base:
        return "reviewer_change"
    return "conflict"


def plan_update(review_root, candidate_root):
    base = read_json(review_root / "review/manifest.json")
    candidate = read_json(candidate_root / "review/manifest.json")
    if base["language"] != candidate["language"]:
        raise ValueError("Cannot compare different languages")
    actual = payload_files(review_root)
    incoming = payload_files(candidate_root)
    result = []
    for name in sorted(base["files"].keys() | actual.keys() | incoming.keys()):
        before = base["files"].get(name, {})
        after = candidate["files"].get(name, {})
        status = classify(before.get("sha256"), actual.get(name), incoming.get(name))
        german_changed = before.get("german_sha256") != after.get("german_sha256")
        if german_changed and before and after and before.get("canonical_sha256") == after.get("canonical_sha256"):
            status = "translation_required" if status != "conflict" else status
        result.append({"path": name, "status": status, "german_source_changed": german_changed,
                       "baseline_sha256": before.get("sha256"), "reviewer_sha256": actual.get(name),
                       "candidate_sha256": incoming.get(name)})
    previous_gate = {i["id"]: i for i in base["sections"]}
    gate_changes = [i for i in candidate["sections"]
                    if i != previous_gate.get(i["id"])]
    return {"schema_version": 1, "language": base["language"], "mode": "read-only",
            "counts": dict(Counter(i["status"] for i in result)), "files": result,
            "gate_changes": gate_changes,
            "removed_sections": sorted(previous_gate.keys() - {i["id"] for i in candidate["sections"]}),
            "source": candidate["last_sync_source"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    prepare_parser = sub.add_parser("prepare", help="Export into a new empty directory; never modify canonical")
    for name in ("input", "output", "canonical-repo", "german-snapshot", "question-repo", "generator-repo"):
        prepare_parser.add_argument(f"--{name}", type=Path, required=True)
    prepare_parser.add_argument("--language", choices=("fr", "it"), required=True)
    plan_parser = sub.add_parser("plan-update", help="Three-way report only; never overwrite reviewer files")
    plan_parser.add_argument("--review-root", type=Path, required=True)
    plan_parser.add_argument("--candidate-root", type=Path, required=True)
    plan_parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "prepare":
        print(json.dumps(prepare(args.input, args.output, args.canonical_repo, args.language,
                                 args.german_snapshot, args.question_repo, args.generator_repo)))
    else:
        report = plan_update(args.review_root, args.candidate_root)
        write_json(args.report, report)
        print(json.dumps(report["counts"]))


if __name__ == "__main__":
    main()
