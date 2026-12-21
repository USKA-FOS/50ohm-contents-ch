from copy import deepcopy
import json
import sqlite3

import pytest

from tools.import_incremental_german_source import plan_structures
from tools.migrate_chapter_abstracts import plan_migration, render_payload
from tools.run_multilingual_canonical_build import overlay_toc_texts


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


def fixture_tree(root):
    canonical = root / "canonical"
    directory = canonical / "structure/editions/HB"
    chapter = {"id": "ch_123456789abc", "node_type": "curriculum_chapter", "sort_order": 1,
               "title": "Kapitel", "abstract": "Einleitung *genau*.",
               "identifiers": [{"id_system": "toc_ident", "id_value": "nea_topic", "preferred": True}],
               "metadata": {"video_url": None}, "placements": [], "sections": []}
    payload = {"id": "ed_123456789abc", "node_type": "curriculum_root", "sort_order": 0,
               "title": None, "abstract": None,
               "identifiers": [{"id_system": "edition", "id_value": "HB", "preferred": True}],
               "metadata": {}, "placements": [], "chapters": [chapter]}
    write_json(directory / "edition.meta.json", {"id": payload["id"], "edition": "HB", "source_path": "toc/HB.json"})
    for language, intro in [("de", chapter["abstract"]), ("fr", "Introduction *exacte*."), ("it", "Introduzione *esatta*.")]:
        localized = deepcopy(payload)
        localized["chapters"][0]["abstract"] = intro
        write_json(directory / f"edition.{language}.json", localized)
    raw = {"chapters": [{"title": "Kapitel", "abstract": chapter["abstract"], "ident": "nea_topic", "video_url": None, "sections": []}]}
    support = canonical / "support_assets/sa_123456789abc"
    write_json(support / "object.meta.json", {"source": {"path": "toc/HB.json"}, "text_slots": [{"storage": {"files": {"de": "body.de.txt"}}}]})
    write_json(support / "body.de.txt", raw)
    return canonical, raw, payload


def test_migration_preserves_ids_translations_and_does_not_write_during_plan(tmp_path):
    canonical, raw, before = fixture_tree(tmp_path)
    originals = {p: p.read_bytes() for p in canonical.rglob("*") if p.is_file()}
    report, writes = plan_migration(canonical, "HB")
    assert all(p.read_bytes() == data for p, data in originals.items())
    assert report["chapter_count"] == 1
    assert len(writes) == 4
    for path, payload in writes.items():
        chapter = payload["chapters"][0]
        if path.name == "body.de.txt":
            assert "abstract" not in chapter
            assert chapter["ident"] == "topic"
        else:
            old = json.loads(originals[path])
            assert chapter["id"] == old["chapters"][0]["id"]
            assert chapter["abstract"] == old["chapters"][0]["abstract"]
            assert chapter["identifiers"][0]["id_value"] == "topic"


def test_source_import_recognizes_migration_without_retranslation(tmp_path):
    canonical, raw, before = fixture_tree(tmp_path)
    source = tmp_path / "source"
    raw["chapters"][0].pop("abstract")
    raw["chapters"][0]["ident"] = "topic"
    write_json(source / "toc/HB.json", raw)
    (source / "contents/chapters").mkdir(parents=True)
    (source / "contents/chapters/topic.md").write_text("Einleitung *genau*.\n")
    entries, payloads, pending, errors = plan_structures(source, canonical, {})
    assert pending == []
    assert errors == []
    assert payloads["HB"]["de"]["chapters"][0]["id"] == before["chapters"][0]["id"]
    assert payloads["HB"]["targets"]["fr"]["chapters"][0]["abstract"] == "Introduction *exacte*."
    assert entries[0]["action"] == "changed"
    (source / "contents/chapters/topic.md").write_text("Geänderte Einleitung.\n")
    _, payloads, pending, _ = plan_structures(source, canonical, {})
    assert pending == [before["chapters"][0]["id"]]
    assert payloads["HB"]["targets"]["fr"]["chapters"][0]["abstract"] == "Geänderte Einleitung."
    (source / "contents/chapters/topic.md").unlink()
    with pytest.raises(RuntimeError, match="Missing chapter Markdown"):
        plan_structures(source, canonical, {})
    (source / "contents/chapters").rmdir()
    with pytest.raises(RuntimeError, match="Missing chapter Markdown"):
        plan_structures(source, canonical, {})


@pytest.mark.parametrize("language,introduction", [("de", "Einleitung."), ("fr", "Introduction."), ("it", "Introduzione.")])
@pytest.mark.parametrize("markdown", [True, False])
def test_export_emits_matching_language_and_retains_legacy_json(tmp_path, monkeypatch, language, introduction, markdown):
    from tools import run_multilingual_canonical_build as builder
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript('''
        CREATE TABLE curriculum_node(id TEXT, node_type TEXT, parent_node_id TEXT, sort_order INTEGER, source_path TEXT);
        CREATE TABLE node_text(node_id TEXT, language TEXT, title TEXT, abstract TEXT);
        INSERT INTO curriculum_node VALUES ('ed', 'curriculum_root', NULL, 0, 'toc/HB.json');
        INSERT INTO curriculum_node VALUES ('ch', 'curriculum_chapter', 'ed', 1, 'toc/HB.json');
    ''')
    conn.execute("INSERT INTO node_text VALUES (?, ?, ?, ?)", ("ch", language, "Title", introduction))
    raw = {"chapters": [{"ident": "topic", "title": "Title"}]}
    if not markdown:
        raw["chapters"][0]["abstract"] = "Old"
    write_json(tmp_path / "toc/HB.json", raw)
    monkeypatch.setattr(builder, "stage_toc_files", lambda *_: {"written_files": 1, "usage": []})
    report = overlay_toc_texts(conn, tmp_path, language)
    if markdown:
        assert (tmp_path / "contents/chapters/topic.md").read_text() == introduction + "\n"
        assert "abstract" not in json.loads((tmp_path / "toc/HB.json").read_text())["chapters"][0]
        assert any(row["path"] == "contents/chapters/topic.md" for row in report["usage"])
    else:
        assert not (tmp_path / "contents/chapters").exists()
        assert json.loads((tmp_path / "toc/HB.json").read_text())["chapters"][0]["abstract"] == introduction
    conn.close()


def test_migration_keeps_toc_layout_and_only_removes_chapter_abstracts(tmp_path):
    canonical, raw, before = fixture_tree(tmp_path)
    support = canonical / "support_assets/sa_123456789abc/body.de.txt"
    support.write_text(json.dumps(raw, indent=4, ensure_ascii=False) + "\n")
    original = support.read_text()
    report, writes = plan_migration(canonical, "HB")
    rendered = render_payload(support, writes[support], report["chapters"])
    expected = "".join(line for line in original.splitlines(keepends=True) if not line.startswith('            "abstract":'))
    expected = expected.replace('"ident": "nea_topic"', '"ident": "topic"')
    assert rendered == expected
