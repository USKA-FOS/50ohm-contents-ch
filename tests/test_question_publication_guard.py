from pathlib import Path
import json

import pytest

from tools import run_multilingual_canonical_build as build


def setup(monkeypatch, tmp_path):
    (tmp_path / "work").mkdir()
    question_root = tmp_path / "questions"
    (question_root / "pool").mkdir(parents=True)
    (question_root / "pool/catalog.meta.json").write_text('{"schema_version":1,"pruned":{}}')
    monkeypatch.setattr(build, "CONTENT_REPO", tmp_path)
    monkeypatch.setattr(build, "QUESTION_POOL_REPO", question_root)
    return question_root


def test_site_build_requires_publication_sync_before_consuming_catalogs(tmp_path, monkeypatch):
    question_root = setup(monkeypatch, tmp_path)
    calls = []
    def verify(root, arguments):
        calls.append((root, arguments))
    monkeypatch.setattr(build, "run_question_pool_tool", verify)
    with build.question_pool_catalogs(None) as catalogs:
        assert catalogs["de"] == question_root / "question_pool_ch-de.json"
        assert catalogs["fr"] == question_root / "builds/fr/question_pool_rev1_ch-fr.json"
    assert len(calls) == 1 and calls[0][0] == question_root
    assert "--check" in calls[0][1]


def test_stale_publications_abort_site_build(tmp_path, monkeypatch):
    setup(monkeypatch, tmp_path)
    def reject(*_args):
        raise RuntimeError("publication mismatch: HB.rationale")
    monkeypatch.setattr(build, "run_question_pool_tool", reject)
    with pytest.raises(RuntimeError, match="HB.rationale"):
        with build.question_pool_catalogs(None):
            pytest.fail("Catalogs must not be consumed after a failed check")


@pytest.mark.parametrize("language", ["de", "fr", "it"])
def test_staged_current_catalogs_preserve_exact_publication_bytes(tmp_path, language):
    source = tmp_path / "publication.json"
    payload = {"sections": [{"sections": [{"questions": [
        {"number": "AA103", "question": "Grössen", "HB.rationale": ["Geändert"]}
    ]}]}], "pruned": {"AA999": ["Gelöscht"]}}
    content = json.dumps(payload, ensure_ascii=True, indent=4).encode() + b"\n"
    source.write_bytes(content)
    target = tmp_path / "staged"
    report = build.stage_questions(target, language, {language: source})
    assert report["questions"] == 1
    for name in ("fragenkatalog_4.json", "fragenkatalog_4pre.json"):
        assert (target / "contents/questions" / name).read_bytes() == content
    assert source.read_bytes() == content


def test_staging_retains_legacy_rationale_normalization(tmp_path):
    source = tmp_path / "legacy.json"
    payload = {"sections": [{"sections": [{"questions": [
        {"number": "AA103", "HB.rationale": "First; Second"}
    ]}]}]}
    source.write_text(json.dumps(payload))
    target = tmp_path / "staged"
    build.stage_questions(target, "de", {"de": source})
    for name in ("fragenkatalog_4.json", "fragenkatalog_4pre.json"):
        staged = json.loads((target / "contents/questions" / name).read_text())
        assert staged["sections"][0]["sections"][0]["questions"][0]["HB.rationale"] == ["First", "Second"]
    assert json.loads(source.read_text()) == payload


def test_presentation_outputs_follow_the_same_question_snapshot(tmp_path):
    from tools import run_multilingual_canonical_build as build

    catalog = tmp_path / "catalog.json"
    catalog.write_text('{"sections": []}')
    metadata = tmp_path / "metadata-ch.json"
    metadata.write_text('{"AI307": {"picture_question": 57}}')
    layout = tmp_path / "question_layout-ch.json"
    layout.write_text('{}')
    target = tmp_path / "input"
    report = build.stage_questions(target, "de", {"de": catalog, "question_metadata": metadata, "question_layout": layout})
    assert (target / "contents/questions/metadata-ch.json").read_bytes() == metadata.read_bytes()
    assert (target / "contents/metadata/question_layout-ch.json").read_bytes() == layout.read_bytes()
    assert len(report["presentation_files"]) == 2
    config = build.build_config(target, tmp_path / "output", generator_seed=1)
    assert config["question_metadata_file"] == "metadata-ch.json"


def test_old_snapshot_removes_stale_presentation_files(tmp_path):
    catalog = tmp_path / "catalog.json"
    catalog.write_text('{"sections": []}')
    target = tmp_path / "input"
    for relative in ["contents/questions/metadata-ch.json", "contents/metadata/question_layout-ch.json"]:
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('{}')
    build.stage_questions(target, "de", {"de": catalog})
    assert not (target / "contents/questions/metadata-ch.json").exists()
    assert not (target / "contents/metadata/question_layout-ch.json").exists()
    assert build.build_config(target, tmp_path / "output", generator_seed=1)["question_metadata_file"] == "metadata3b.json"
