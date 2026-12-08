from copy import deepcopy
import json
from pathlib import Path

import pytest

from tools.prepare_content_review_branch import classify, plan_update, section_gate, sha


def test_gate_is_per_section_and_fails_closed():
    stages = ["1F", "2W", "2A", "2F", "", "1W", "1A", "unexpected"]
    toc = {"chapters": [{"sections": [{"ident": str(i), "title": str(i)} for i in range(9)]}]}
    snapshot = {"items": [{"id": str(i), "stage": stage} for i, stage in enumerate(stages)]}
    result = section_gate(toc, snapshot)
    assert [i["status"] for i in result] == ["Freigegeben"] * 4 + ["Gesperrt"] * 5
    assert {i["group_id"] for i in result} == {"1"}
    assert result[-1]["reason"] == "german_first_review_pending_or_unknown"


def test_duplicate_german_state_is_not_silently_accepted():
    with pytest.raises(ValueError, match="Duplicate German"):
        section_gate({"chapters": []}, {"items": [{"id": "x"}, {"id": "x"}]})


@pytest.mark.parametrize("base,reviewed,current,expected", [
    ("a", "a", "a", "unchanged"),
    ("a", "a", "b", "canonical_change"),
    ("a", "b", "a", "reviewer_change"),
    ("a", "b", "c", "conflict"),
    ("a", "b", "b", "already_aligned"),
    ("a", "b", None, "conflict"),
    ("a", "a", None, "canonical_removal"),
    (None, None, "a", "canonical_change"),
    ("a", None, "a", "reviewer_change"),
])
def test_three_way_preserves_human_changes(base, reviewed, current, expected):
    assert classify(base, reviewed, current) == expected


def test_german_change_without_translation_is_reported_even_with_reviewer_edits(tmp_path):
    roots = [tmp_path / name for name in ("review", "candidate")]
    for root in roots:
        (root / "contents").mkdir(parents=True)
        (root / "review").mkdir()
        (root / "contents/x.md").write_text("translation")
    base = {"language": "fr", "last_sync_source": {}, "sections": [], "files": {
        "contents/x.md": {"sha256": sha(roots[0] / "contents/x.md"),
                          "canonical_sha256": "translation", "german_sha256": "old"}}}
    current = deepcopy(base)
    current["files"]["contents/x.md"]["german_sha256"] = "new"
    for root, manifest in zip(roots, (base, current)):
        (root / "review/manifest.json").write_text(json.dumps(manifest))
    (roots[0] / "contents/x.md").write_text("reviewer correction")
    before = (roots[0] / "contents/x.md").read_bytes()
    report = plan_update(*roots)
    assert report["files"][0]["status"] == "translation_required"
    assert (roots[0] / "contents/x.md").read_bytes() == before


def test_language_mismatch_refused(tmp_path):
    for name, language in (("a", "fr"), ("b", "it")):
        (tmp_path / name / "review").mkdir(parents=True)
        (tmp_path / name / "review/manifest.json").write_text(json.dumps({"language": language}))
    with pytest.raises(ValueError, match="different languages"):
        plan_update(tmp_path / "a", tmp_path / "b")
