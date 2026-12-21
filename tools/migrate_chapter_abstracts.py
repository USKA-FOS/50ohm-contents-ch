"""Migrate chapter publication paths without changing canonical IDs or translations."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

try:
    from .import_incremental_german_source import ensure_clean_canonical, read_json, write_json
except ImportError:
    from import_incremental_german_source import ensure_clean_canonical, read_json, write_json


def plan_migration(canonical_root: Path, edition: str) -> tuple[dict, dict[Path, dict]]:
    directory = canonical_root / "structure" / "editions" / edition
    localized = {path: read_json(path) for path in sorted(directory.glob("edition.*.json")) if path.name != "edition.meta.json"}
    de_path = directory / "edition.de.json"
    source = localized[de_path]
    mapping = {}
    chapters = []
    for chapter in source["chapters"]:
        ident = next(item["id_value"] for item in chapter["identifiers"] if item["id_system"] == "toc_ident")
        if not ident.startswith("nea_"):
            raise RuntimeError(f"Expected an unmigrated chapter identifier, got {ident!r}")
        target = ident.removeprefix("nea_")
        if target in mapping.values():
            raise RuntimeError(f"Duplicate target chapter identifier: {target}")
        mapping[ident] = target
        chapters.append({"canonical_id": chapter["id"], "previous_ident": ident, "ident": target, "text_sha256": {}})
    writes = {}
    for path, payload in localized.items():
        language = path.stem.split(".")[-1]
        if [c["id"] for c in payload["chapters"]] != [c["id"] for c in source["chapters"]]:
            raise RuntimeError(f"Chapter identities differ in {path.name}")
        for chapter, row in zip(payload["chapters"], chapters, strict=True):
            text = chapter.get("abstract")
            if not isinstance(text, str) or not text:
                raise RuntimeError(f"Missing canonical introduction: {chapter['id']}.{language}")
            row["text_sha256"][language] = hashlib.sha256(text.encode()).hexdigest()
            identifier = next(i for i in chapter["identifiers"] if i["id_system"] == "toc_ident")
            identifier["id_value"] = mapping[identifier["id_value"]]
        writes[path] = payload
    support = []
    for meta_path in (canonical_root / "support_assets").glob("*/object.meta.json"):
        meta = read_json(meta_path)
        if meta.get("source", {}).get("path") != f"toc/{edition}.json":
            continue
        for slot in meta["text_slots"]:
            filename = slot.get("storage", {}).get("files", {}).get("de")
            if filename:
                support.append(meta_path.parent / filename)
    if len(support) != 1:
        raise RuntimeError("Expected exactly one canonical German ToC support payload")
    raw = read_json(support[0])
    if [c["ident"] for c in raw["chapters"]] != list(mapping):
        raise RuntimeError("Support ToC and canonical chapter identifiers differ")
    for chapter, canonical in zip(raw["chapters"], source["chapters"], strict=True):
        if chapter.get("abstract") != canonical["abstract"]:
            raise RuntimeError(f"Support and canonical introduction differ: {chapter['ident']}")
        chapter.pop("abstract")
        chapter["ident"] = mapping[chapter["ident"]]
    writes[support[0]] = raw
    report = {"schema_version": 1, "operation": "canonical_chapter_markdown_migration", "edition": edition,
              "chapter_count": len(chapters), "languages": sorted(p.stem.split(".")[-1] for p in localized),
              "chapters": chapters, "canonical_ids_preserved": True, "texts_preserved": True,
              "files": sorted(str(p.relative_to(canonical_root)) for p in writes), "applied": False}
    return report, writes


def render_payload(path: Path, payload: dict, chapters: list[dict]) -> str:
    if path.suffix == ".json":
        return json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    # Preserve the imported ToC's existing layout; change only chapter fields.
    original = path.read_text(encoding="utf-8")
    previous = {row["previous_ident"]: row["ident"] for row in chapters}
    lines = original.splitlines(keepends=True)
    indent = None
    for line in lines:
        for ident in previous:
            if line.strip() == f'"ident": "{ident}",':
                indent = len(line) - len(line.lstrip())
                break
        if indent is not None:
            break
    if indent is None:
        raise RuntimeError("Cannot locate chapter identifiers in the source ToC")
    output = []
    for line in lines:
        if len(line) - len(line.lstrip()) == indent and line.lstrip().startswith('"abstract":'):
            continue
        for old, new in previous.items():
            line = line.replace(f'"ident": "{old}"', f'"ident": "{new}"')
        output.append(line)
    rendered = "".join(output)
    if json.loads(rendered) != payload:
        raise RuntimeError("Minimal ToC transformation did not match the planned payload")
    return rendered


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--canonical-root", type=Path, default=Path(__file__).resolve().parents[1] / "canonical")
    parser.add_argument("--edition", default="HB")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if args.apply:
        ensure_clean_canonical(args.canonical_root)
    report, writes = plan_migration(args.canonical_root, args.edition)
    if args.apply:
        rendered = {path: render_payload(path, payload, report["chapters"]) for path, payload in writes.items()}
        for path, text in rendered.items():
            path.write_text(text, encoding="utf-8")
        report["applied"] = True
    write_json(args.report, report)
    print(json.dumps({key: report[key] for key in ("chapter_count", "languages", "texts_preserved", "applied")}))


if __name__ == "__main__":
    main()
