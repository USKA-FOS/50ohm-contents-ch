from __future__ import annotations

import argparse
import fcntl
import io
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
from collections import defaultdict
from contextlib import ExitStack, contextmanager
from copy import deepcopy
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

try:
    from .build_db_from_canonical_model import build_database as build_canonical_database
except ImportError:
    from build_db_from_canonical_model import build_database as build_canonical_database


CONTENT_REPO = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = CONTENT_REPO.parent
QUESTION_POOL_REPO = CONTENT_REPO.parent / "50ohm-question-pool"
QUESTION_POOL_TOOLS = QUESTION_POOL_REPO / "tools"
if str(QUESTION_POOL_TOOLS) not in sys.path:
    sys.path.insert(0, str(QUESTION_POOL_TOOLS))

from canonical_pool_common import normalize_rationale  # type: ignore  # noqa: E402

GENERATOR_ROOT = WORKSPACE_ROOT / "50ohm-generator"
DB_PATH = CONTENT_REPO / "work" / "canonical_model" / "content_model.sqlite"
DB_STATE_PATH = CONTENT_REPO / "work" / "canonical_model" / "content_model.state.json"
INPUT_ROOT = CONTENT_REPO / "work" / "generator-input"
BUILD_ROOT = CONTENT_REPO / "work" / "build"
REVIEW_BUILD_ROOT = WORKSPACE_ROOT / "sites" / "app" / "build"
VALIDATION_ROOT = CONTENT_REPO / "work" / "validation" / "multilingual"
LOCK_ROOT = CONTENT_REPO / "work" / "locks"
GENERATOR_EXTRA_CONTENT_ROOT = CONTENT_REPO / "generator_extra_content"
EDITION_ROOT = CONTENT_REPO / "canonical" / "structure" / "editions"
LANGUAGES = ("de", "fr", "it")
DEFAULT_GENERATOR_SEED = 50
PRESENTATION_CONFIG_KEYS = {"shuffle_answers", "show_rationale", "review_workflow", "build_profile",
                            "hide_missing_questions", "buttons"}
PRESENTATION_BUTTON_NAMES = {"video", "slides", "download_tools", "edit", "review_feedback", "diff", "quiz_mode"}
DEFAULT_FEEDBACK_URL = "https://50ohm.jp2s.ch/feedback"
RELEASE_MANIFEST_NAME = "release-manifest.json"
RELEASE_REPOSITORY = "isqsoft/50ohm-site-releases"
RELEASE_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
OBJECT_FAMILY_DIRECTORIES = {
    "section_article": "sections",
    "slide_article": "slides",
    "solution_article": "solutions",
    "snippet": "snippets",
    "static_page": "static_pages",
    "html_include": "html_includes",
    "photo": "photos",
    "drawing": "drawings",
    "table_object": "tables",
    "legal_document": "legal_documents",
    "support_asset": "support_assets",
}
QUESTION_OBJECT_TYPES = {
    "question",
    "question_catalog_file",
    "question_layout_file",
    "question_metadata_file",
    "questions_readme",
}


def reset_runtime_state() -> None:
    """Ensure runtime directories exist before deriving anything from canonical Git."""
    for path in (VALIDATION_ROOT, LOCK_ROOT, DB_PATH.parent):
        path.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def tree_manifest(root: Path) -> dict[str, str]:
    if not root.exists():
        return {}
    return {
        str(path.relative_to(root)): sha256_file(path)
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def path_manifest(root: Path) -> list[str]:
    if not root.exists():
        return []
    return [str(path.relative_to(root)) for path in sorted(root.rglob("*")) if path.is_file()]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def decode_value(value_json: str) -> Any:
    return json.loads(value_json)


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def make_run_id(languages: tuple[str, ...]) -> str:
    timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    return f"{timestamp}-{os.getpid()}-{'-'.join(languages)}"


def validation_run_root(run_id: str) -> Path:
    return VALIDATION_ROOT / "runs" / run_id


@contextmanager
def file_lock(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


@contextmanager
def language_lock(language: str):
    with file_lock(LOCK_ROOT / f"multilingual-build-{language}.lock"):
        yield


@contextmanager
def language_locks(languages: tuple[str, ...]):
    with ExitStack() as stack:
        for language in sorted(languages):
            stack.enter_context(language_lock(language))
        yield


def command_output(*args: str) -> str:
    completed = subprocess.run(
        list(args),
        cwd=CONTENT_REPO,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def git_output(repository: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(repository), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def git_repository_is_clean(repository: Path) -> bool:
    return git_output(repository, "status", "--porcelain") == ""


def git_exact_tags(repository: Path, commit: str = "HEAD") -> list[str]:
    output = git_output(repository, "tag", "--points-at", commit)
    return sorted(line for line in output.splitlines() if line)


def source_worktree_hash(repository: Path) -> str:
    digest = sha256()
    digest.update(git_output(repository, "rev-parse", "HEAD").encode("ascii") + b"\0")
    # The commit identifies unchanged files; hash only local deltas, not all SVGs.
    paths = []
    for arguments in (
        ("diff", "--name-only", "--no-renames", "-z", "HEAD", "--"),
        ("ls-files", "--others", "--exclude-standard", "-z"),
    ):
        paths.extend(subprocess.check_output(
            ["git", "-C", str(repository), *arguments],
        ).decode("utf-8").split("\0"))
    for name in sorted(set(paths) - {""}):
        path = repository / name
        digest.update(name.encode("utf-8") + b"\0")
        if path.is_symlink():
            digest.update(b"symlink\0" + os.readlink(path).encode("utf-8"))
        elif path.is_file():
            digest.update(b"file\0" + str(path.stat().st_mode & 0o777).encode("ascii") + b"\0")
            digest.update(sha256(path.read_bytes()).digest())
        elif not path.exists():
            digest.update(b"deleted\0")
        else:
            raise RuntimeError(f"Unsupported source entry: {path}")
    return digest.hexdigest()


def source_repository_state(repository: Path, repository_name: str) -> dict[str, Any]:
    if not repository.is_dir():
        raise RuntimeError(f"Release source repository does not exist: {repository}")
    commit = git_output(repository, "rev-parse", "HEAD")
    return {
        "repository": repository_name,
        "commit": commit,
        "tags": git_exact_tags(repository, commit),
        "dirty": not git_repository_is_clean(repository),
        "worktree_sha256": source_worktree_hash(repository),
    }


def release_source_states(question_pool_tag: str | None = None) -> dict[str, dict[str, Any]]:
    questions = source_repository_state(QUESTION_POOL_REPO, "USKA-FOS/50ohm-question-pool")
    if question_pool_tag is not None:
        commit = git_output(QUESTION_POOL_REPO, "rev-parse", f"{question_pool_tag}^{{commit}}")
        questions.update({"commit": commit, "tags": [question_pool_tag], "dirty": False})
        questions["worktree_sha256"] = sha256(f"tag:{question_pool_tag}:{commit}".encode("utf-8")).hexdigest()
    return {
        "contents": source_repository_state(CONTENT_REPO, "USKA-FOS/50ohm-contents-ch"),
        "questions": questions,
        "generator": source_repository_state(GENERATOR_ROOT, "USKA-FOS/50ohm-generator"),
    }


def verify_release_source_states(expected: dict[str, dict[str, Any]], question_pool_tag: str | None = None) -> None:
    current = release_source_states() if question_pool_tag is None else release_source_states(question_pool_tag)
    if current != expected:
        raise RuntimeError("Release source repositories changed during the build.")


def validate_release_id(release_id: str) -> None:
    if not RELEASE_ID_PATTERN.fullmatch(release_id):
        raise ValueError(
            "release_id must contain 1-128 letters, digits, dots, underscores, or hyphens "
            "and must start with a letter or digit."
        )
    if ".." in release_id or release_id.endswith(".") or release_id.endswith(".lock"):
        raise ValueError("release_id is not safe as a Git tag.")


def validate_feedback_url(feedback_url: str) -> None:
    parsed = urlsplit(feedback_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("feedback_url must be an absolute HTTP or HTTPS URL.")
    if parsed.query or parsed.fragment:
        raise ValueError("feedback_url must not contain a query string or fragment.")


def validate_release_request(
    *,
    release_id: str | None,
    release_output: Path | None,
    beta: bool,
    feedback_url: str,
    skip_build: bool,
    languages: tuple[str, ...],
) -> None:
    if release_output is not None and release_id is None:
        raise ValueError("--release-output requires --release-id.")
    if beta and release_id is None:
        raise ValueError("--beta requires --release-id.")
    if release_id is None:
        return
    validate_release_id(release_id)
    validate_feedback_url(feedback_url)
    if skip_build:
        raise ValueError("A release cannot be created with --skip-build.")
    if tuple(languages) != LANGUAGES:
        raise ValueError("A release requires the complete de/fr/it build.")


def clean_complete_build_root(build_root: Path | None = None) -> None:
    build_root = BUILD_ROOT if build_root is None else build_root
    if build_root.is_symlink() or build_root.is_file():
        build_root.unlink()
    elif build_root.exists():
        shutil.rmtree(build_root)
    build_root.mkdir(parents=True, exist_ok=True)


def tree_digest(root: Path) -> str:
    digest = sha256()
    for relative_path, file_digest in tree_manifest(root).items():
        digest.update(relative_path.encode("utf-8"))
        digest.update(b"\0")
        digest.update(file_digest.encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()


def build_release_manifest(
    *,
    release_id: str,
    beta: bool,
    feedback_url: str,
    generator_seed: int,
    review_workflow: bool = False,
    shuffle_answers: bool = False,
    show_rationale: bool = True,
    hide_missing_questions: bool = False,
    buttons: dict[str, bool] | None = None,
    build_profile: str = "publication",
    sources: dict[str, dict[str, Any]],
    build_root: Path | None = None,
) -> dict[str, Any]:
    build_root = BUILD_ROOT if build_root is None else build_root
    artifacts = {}
    for language in LANGUAGES:
        language_root = build_root / language
        files = path_manifest(language_root)
        if not files:
            raise RuntimeError(f"Release build is empty for language={language}.")
        artifacts[language] = {
            "path": language,
            "file_count": len(files),
            "sha256": tree_digest(language_root),
        }
    return {
        "schema_version": 1,
        "release_id": release_id,
        "release_repository": RELEASE_REPOSITORY,
        "release_tag": release_id,
        "beta": beta,
        "feedback_url": feedback_url,
        "created_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "sources": sources,
        "generator_seed": generator_seed,
        "review_workflow": review_workflow,
        "shuffle_answers": shuffle_answers,
        "show_rationale": show_rationale,
        "hide_missing_questions": hide_missing_questions,
        "buttons": deepcopy(buttons or {}),
        "build_profile": build_profile,
        "languages": list(LANGUAGES),
        "artifacts": artifacts,
    }


def release_tag_exists(repository: Path, release_id: str) -> bool:
    completed = subprocess.run(
        ["git", "-C", str(repository), "show-ref", "--verify", "--quiet", f"refs/tags/{release_id}"],
        check=False,
    )
    return completed.returncode == 0


def validate_release_repository(repository: Path, release_id: str) -> None:
    repository = repository.resolve()
    try:
        top_level = Path(git_output(repository, "rev-parse", "--show-toplevel")).resolve()
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        raise RuntimeError(f"Release output is not a Git repository: {repository}") from exc
    if top_level != repository:
        raise RuntimeError(f"Release output must be the Git repository root: {repository}")
    if release_tag_exists(repository, release_id):
        raise RuntimeError(f"Release tag already exists: {release_id}")


def promote_release(build_root: Path, release_output: Path, release_id: str, *,
                    review_root: Path | None = None) -> dict[str, Any]:
    release_output = release_output.resolve()
    validate_release_repository(release_output, release_id)
    promoted_names = (*LANGUAGES, RELEASE_MANIFEST_NAME)
    for name in promoted_names:
        if not (build_root / name).exists():
            raise RuntimeError(f"Release artifact is missing before promotion: {build_root / name}")

    backup_root = release_output / f".release-promotion-backup-{os.getpid()}"
    if backup_root.exists():
        raise RuntimeError(f"Release promotion backup already exists: {backup_root}")
    backup_root.mkdir()
    moved_new: list[str] = []
    moved_old: list[str] = []
    try:
        for name in promoted_names:
            target = release_output / name
            if target.exists() or target.is_symlink():
                shutil.move(str(target), str(backup_root / name))
                moved_old.append(name)
        for name in promoted_names:
            shutil.move(str(build_root / name), str(release_output / name))
            moved_new.append(name)
    except Exception:
        for name in reversed(moved_new):
            target = release_output / name
            if target.exists() or target.is_symlink():
                shutil.move(str(target), str(build_root / name))
        for name in reversed(moved_old):
            shutil.move(str(backup_root / name), str(release_output / name))
        raise
    finally:
        if backup_root.exists():
            shutil.rmtree(backup_root)

    for language in LANGUAGES:
        sync_review_build(language, release_output / language, review_root=review_root)
    return {
        "repository": str(release_output),
        "branch": git_output(release_output, "branch", "--show-current"),
        "release_id": release_id,
        "manifest": str(release_output / RELEASE_MANIFEST_NAME),
        "languages": {language: str(release_output / language) for language in LANGUAGES},
    }


def canonical_git_is_clean() -> bool:
    return command_output("git", "-C", str(CONTENT_REPO), "status", "--porcelain", "--", "canonical") == ""


def canonical_tree_hash() -> str:
    return command_output("git", "-C", str(CONTENT_REPO), "rev-parse", "HEAD:canonical")


def importer_signature() -> str:
    tool_files = (
        CONTENT_REPO / "tools" / "build_content_model_db.py",
        CONTENT_REPO / "tools" / "build_db_from_canonical_model.py",
    )
    digest = sha256()
    digest.update(sys.version.encode("utf-8"))
    for path in tool_files:
        digest.update(str(path.relative_to(CONTENT_REPO)).encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def current_db_state() -> dict[str, Any]:
    return {
        "canonical_tree_hash": canonical_tree_hash(),
        "importer_signature": importer_signature(),
    }


def should_rebuild_database() -> tuple[bool, str, dict[str, Any]]:
    state = current_db_state()
    if not DB_PATH.exists():
        return True, "database_missing", state
    if not DB_STATE_PATH.exists():
        return True, "state_missing", state
    if not canonical_git_is_clean():
        return True, "canonical_dirty", state
    previous_state = load_json(DB_STATE_PATH)
    if previous_state.get("canonical_tree_hash") != state["canonical_tree_hash"]:
        return True, "canonical_changed", state
    if previous_state.get("importer_signature") != state["importer_signature"]:
        return True, "importer_changed", state
    try:
        connection = sqlite3.connect(DB_PATH)
        required_tables = (
            "content_object",
            "object_identifier",
            "text_slot",
            "localized_text",
            "object_metadata",
            "review_state",
            "curriculum_node",
            "node_identifier",
            "node_text",
            "node_metadata",
            "content_placement",
            "object_reference",
            "text_annotation",
            "source_artifact",
        )
        present = {
            row[0]
            for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }
        missing = [table for table in required_tables if table not in present]
        connection.close()
        if missing:
            return True, "schema_incomplete", state
    except sqlite3.DatabaseError:
        return True, "schema_invalid", state
    return False, "reused", state


def prepare_canonical_database() -> dict[str, Any]:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    rebuild, reason, state = should_rebuild_database()
    if rebuild:
        with file_lock(LOCK_ROOT / "canonical-db-rebuild.lock"):
            rebuild, reason, state = should_rebuild_database()
            if rebuild:
                if DB_PATH.exists():
                    DB_PATH.unlink(missing_ok=True)
                db_counts = build_canonical_database()
                write_json(DB_STATE_PATH, state)
                return {
                    "database": str(DB_PATH),
                    "state_file": str(DB_STATE_PATH),
                    "reused": False,
                    "reason": reason,
                    "counts": db_counts,
                    "state": state,
                }
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    counts = {
        table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        for table in (
            "content_object",
            "object_identifier",
            "text_slot",
            "localized_text",
            "object_metadata",
            "review_state",
            "curriculum_node",
            "node_identifier",
            "node_text",
            "node_metadata",
            "content_placement",
            "object_reference",
            "text_annotation",
            "source_artifact",
        )
    }
    connection.close()
    return {
        "database": str(DB_PATH),
        "state_file": str(DB_STATE_PATH),
        "reused": True,
        "reason": reason,
        "counts": counts,
        "state": state,
    }


def rows(connection: sqlite3.Connection, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    return [dict(row) for row in connection.execute(sql, params)]


def choose_language(values: dict[str, str], language: str) -> str | None:
    return values.get(language) or values.get("de") or next(iter(values.values()), None)


def export_artifacts(connection: sqlite3.Connection, target_root: Path) -> int:
    if target_root.exists():
        shutil.rmtree(target_root)
    target_root.mkdir(parents=True)
    table_exists = connection.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='source_artifact'"
    ).fetchone()
    if not table_exists:
        return 0
    count = 0
    for row in connection.execute("SELECT source_path, payload FROM source_artifact ORDER BY source_path"):
        target = target_root / row["source_path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(row["payload"])
        count += 1
    return count


def append_usage(
    usage: list[dict[str, Any]],
    *,
    path: str,
    action: str,
    origin: str,
    object_id: str | None = None,
    object_type: str | None = None,
    slot_keys: list[str] | None = None,
) -> None:
    usage.append(
        {
            "path": path,
            "action": action,
            "origin": origin,
            "object_id": object_id,
            "object_type": object_type,
            "slot_keys": slot_keys or [],
        }
    )


def overlay_object_texts(connection: sqlite3.Connection, target_root: Path, language: str) -> dict[str, Any]:
    query = """
        SELECT o.id AS object_id, o.object_type, o.source_path, o.source_key,
               s.slot_key, lt.language, lt.text_value
        FROM content_object o
        JOIN text_slot s ON s.object_id = o.id
        JOIN localized_text lt ON lt.text_slot_id = s.id
        WHERE o.active=1 AND o.object_type NOT IN ({})
        ORDER BY o.id, s.sort_order, lt.language
    """.format(",".join("?" for _ in QUESTION_OBJECT_TYPES))
    grouped: dict[tuple[str, str], dict[str, Any]] = defaultdict(lambda: {"texts": {}})
    for row in rows(connection, query, tuple(sorted(QUESTION_OBJECT_TYPES))):
        key = (row["object_id"], row["slot_key"])
        grouped[key].update(
            {
                "object_type": row["object_type"],
                "source_path": row["source_path"],
                "source_key": row["source_key"],
            }
        )
        grouped[key]["texts"][row["language"]] = row["text_value"]

    reconstruction_metadata: dict[str, dict[str, Any]] = defaultdict(dict)
    for row in rows(
        connection,
        """
        SELECT object_id, metadata_key, value_json
        FROM object_metadata
        WHERE metadata_scope='reconstruction'
        ORDER BY object_id, metadata_key
        """,
    ):
        reconstruction_metadata[str(row["object_id"])][str(row["metadata_key"])] = decode_value(str(row["value_json"]))

    by_object: dict[str, dict[str, Any]] = defaultdict(dict)
    written = 0
    usage: list[dict[str, Any]] = []
    for (object_id, slot_key), payload in grouped.items():
        by_object[object_id]["object_type"] = payload["object_type"]
        by_object[object_id]["source_path"] = payload["source_path"]
        by_object[object_id]["source_key"] = payload["source_key"]
        by_object[object_id]["object_id"] = object_id
        by_object[object_id].setdefault("slot_keys", []).append(slot_key)
        by_object[object_id][slot_key] = choose_language(payload["texts"], language)

    for payload in by_object.values():
        object_type = payload["object_type"]
        source_path = payload["source_path"]
        text = None
        for slot_key in ("body_markdown", "body_html", "body_text"):
            if slot_key in payload and payload[slot_key] is not None:
                text = payload[slot_key]
                break
        if source_path and text is not None:
            target_path = target_root / source_path
            target_path.parent.mkdir(parents=True, exist_ok=True)
            append_usage(
                usage,
                path=str(source_path),
                action="overwritten_from_canonical",
                origin="content_object",
                object_id=str(payload["object_id"]),
                object_type=str(object_type),
                slot_keys=sorted(payload.get("slot_keys", [])),
            )
            target_path.write_text(text, encoding="utf-8")
            written += 1
            continue
        if object_type in {"photo", "drawing"} and payload.get("source_key"):
            family = "photos" if object_type == "photo" else "drawings"
            relative_target = Path("contents") / family / f"{payload['source_key']}.txt"
            object_dir = canonical_object_dir(str(object_type), str(payload["object_id"]))
            canonical_candidate = None
            if object_dir is not None:
                preferred = object_dir / f"{payload['source_key']}.{language}.txt"
                fallback = object_dir / f"{payload['source_key']}.de.txt"
                if preferred.exists():
                    canonical_candidate = preferred
                elif fallback.exists():
                    canonical_candidate = fallback
            if canonical_candidate is not None:
                rendered_text = canonical_candidate.read_text(encoding="utf-8")
                origin = "content_object_description_file"
                action = "overwritten_from_canonical"
            else:
                short_text = payload.get("short_description") or ""
                long_text = payload.get("long_description") or short_text
                description_format = reconstruction_metadata.get(str(payload["object_id"]), {}).get(
                    "description_source_format",
                    "split_descriptions",
                )
                description_preamble = reconstruction_metadata.get(str(payload["object_id"]), {}).get(
                    "description_preamble"
                )
                if description_format == "single_description":
                    rendered_text = long_text
                else:
                    rendered_text = (
                        (f"{description_preamble}\n\n" if description_preamble else "")
                        +
                        f"1) Kurzbeschreibung: {short_text}\n\n"
                        f"2) Ausführliche Beschreibung: {long_text}"
                    )
                origin = "content_object"
                action = "rendered_from_canonical"
            append_usage(
                usage,
                path=str(relative_target),
                action=action,
                origin=origin,
                object_id=str(payload["object_id"]),
                object_type=str(object_type),
                slot_keys=sorted(payload.get("slot_keys", [])),
            )
            target = target_root / relative_target
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(rendered_text, encoding="utf-8")
            written += 1
    return {"written_files": written, "usage": usage}


def canonical_object_dir(object_type: str, object_id: str) -> Path | None:
    family = OBJECT_FAMILY_DIRECTORIES.get(object_type)
    if not family:
        return None
    return CONTENT_REPO / "canonical" / family / object_id


def overlay_object_assets(connection: sqlite3.Connection, target_root: Path, language: str) -> dict[str, Any]:
    asset_rows = rows(
        connection,
        """
        SELECT o.id AS object_id, o.object_type, m.metadata_scope, m.metadata_key, m.value_json
        FROM content_object o
        JOIN object_metadata m ON m.object_id = o.id
        WHERE o.active=1 AND m.metadata_scope IN ('asset', 'language_asset')
        ORDER BY o.id, m.metadata_scope, m.metadata_key
        """
    )
    usage: list[dict[str, Any]] = []
    written = 0
    object_types = {str(row["object_id"]): str(row["object_type"]) for row in asset_rows}
    grouped_language_assets: dict[tuple[str, str], dict[str, dict[str, Any]]] = defaultdict(dict)
    fallback_assets: list[dict[str, Any]] = []
    for row in asset_rows:
        if str(row["metadata_scope"]) == "language_asset":
            metadata_key = str(row["metadata_key"])
            lang_key, _, asset_kind = metadata_key.partition(".")
            if asset_kind:
                grouped_language_assets[(str(row["object_id"]), asset_kind)][lang_key] = decode_value(str(row["value_json"]))
        else:
            fallback_assets.append(row)

    handled_fallback_keys: set[tuple[str, str]] = set()
    for (object_id, asset_kind), variants in grouped_language_assets.items():
        selected = variants.get(language) or variants.get("de")
        if not isinstance(selected, dict):
            continue
        source_path = selected.get("source_path") or (variants.get("de") or {}).get("source_path")
        canonical_file = selected.get("canonical_file")
        if not source_path:
            raise RuntimeError(
                f"Canonical {language} asset {object_id}/{asset_kind} has no source_path "
                "and no German source_path fallback."
            )
        if not canonical_file:
            raise RuntimeError(
                f"Canonical {language} asset {object_id}/{asset_kind} has no canonical_file."
            )
        object_type = object_types.get(object_id)
        object_dir = canonical_object_dir(str(object_type), object_id) if object_type else None
        if object_dir is None:
            continue
        canonical_asset = object_dir / str(canonical_file)
        if not canonical_asset.exists():
            continue
        target = target_root / str(source_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(canonical_asset, target)
        append_usage(
            usage,
            path=str(source_path),
            action="overwritten_from_canonical",
            origin="content_object_asset",
            object_id=object_id,
            object_type=str(object_type),
            slot_keys=[asset_kind],
        )
        written += 1
        handled_fallback_keys.add((object_id, asset_kind))

    fallback_key_map = {
        "image_path": "image",
        "svg_path": "svg",
        "tex_path": "tex",
    }
    for row in fallback_assets:
        object_id = str(row["object_id"])
        object_type = str(row["object_type"])
        metadata_key = str(row["metadata_key"])
        if metadata_key == "description_source_path":
            continue
        if (object_id, fallback_key_map.get(metadata_key, metadata_key)) in handled_fallback_keys:
            continue
        source_path = str(decode_value(str(row["value_json"])))
        object_dir = canonical_object_dir(object_type, object_id)
        if object_dir is None:
            continue
        source_name = Path(source_path).name
        canonical_asset = object_dir / source_name
        if not canonical_asset.exists():
            continue
        target = target_root / source_path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(canonical_asset, target)
        append_usage(
            usage,
            path=source_path,
            action="overwritten_from_canonical",
            origin="content_object_asset",
            object_id=object_id,
            object_type=object_type,
            slot_keys=[metadata_key],
        )
        written += 1
    return {"written_files": written, "usage": usage}


def children_by_parent(connection: sqlite3.Connection, source_path: str) -> dict[str | None, list[dict[str, Any]]]:
    children: dict[str | None, list[dict[str, Any]]] = defaultdict(list)
    for node in rows(
        connection,
        """
        SELECT id, node_type, parent_node_id, sort_order
        FROM curriculum_node
        WHERE source_path=?
        ORDER BY parent_node_id, sort_order
        """,
        (source_path,),
    ):
        children[node["parent_node_id"]].append(node)
    return children


def localized_node_texts(connection: sqlite3.Connection, language: str) -> dict[str, dict[str, str | None]]:
    values: dict[str, dict[str, dict[str, str | None]]] = defaultdict(dict)
    for text in rows(connection, "SELECT node_id, language, title, abstract FROM node_text ORDER BY node_id, language"):
        values[text["node_id"]][text["language"]] = {"title": text["title"], "abstract": text["abstract"]}
    return {node_id: choose_node_language(localized, language) for node_id, localized in values.items()}


def choose_node_language(localized: dict[str, dict[str, str | None]], language: str) -> dict[str, str | None]:
    return localized.get(language) or localized.get("de") or next(iter(localized.values()))


def apply_node_text(payload: dict[str, Any], text: dict[str, str | None] | None) -> None:
    if not text:
        return
    if text.get("title") is not None:
        payload["title"] = text["title"]
    if "abstract" in payload and text.get("abstract") is not None:
        payload["abstract"] = text["abstract"]


def stage_toc_files(connection: sqlite3.Connection, target_root: Path, language: str) -> dict[str, Any]:
    toc_root = target_root / "toc"
    toc_root.mkdir(parents=True, exist_ok=True)
    written = 0
    usage: list[dict[str, Any]] = []
    toc_rows = rows(
        connection,
        """
        SELECT o.id AS object_id, o.object_type, o.source_path, lt.language, lt.text_value
        FROM content_object o
        JOIN text_slot s ON s.object_id = o.id
        JOIN localized_text lt ON lt.text_slot_id = s.id
        WHERE o.active=1 AND o.object_type='support_asset' AND o.source_path LIKE 'toc/%.json'
        ORDER BY o.source_path, lt.language
        """,
    )
    grouped: dict[str, dict[str, Any]] = defaultdict(lambda: {"texts": {}})
    for row in toc_rows:
        grouped[str(row["source_path"])]["object_id"] = str(row["object_id"])
        grouped[str(row["source_path"])]["object_type"] = str(row["object_type"])
        grouped[str(row["source_path"])]["texts"][str(row["language"])] = str(row["text_value"])

    for source_path, payload in sorted(grouped.items()):
        rendered = choose_language(payload["texts"], language)
        if not rendered:
            continue
        target_path = target_root / source_path
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(rendered, encoding="utf-8")
        append_usage(
            usage,
            path=source_path,
            action="overwritten_from_canonical",
            origin="support_asset",
            object_id=str(payload["object_id"]),
            object_type=str(payload["object_type"]),
            slot_keys=["body_text"],
        )
        written += 1
    return {"written_files": written, "usage": usage}


def overlay_toc_texts(connection: sqlite3.Connection, target_root: Path, language: str) -> dict[str, Any]:
    staged = stage_toc_files(connection, target_root, language)
    node_texts = localized_node_texts(connection, language)
    written = staged["written_files"]
    usage: list[dict[str, Any]] = list(staged["usage"])
    for toc_path in sorted((target_root / "toc").glob("*.json")):
        source_path = str(toc_path.relative_to(target_root))
        children = children_by_parent(connection, source_path)
        roots = children.get(None, [])
        if not roots:
            continue
        root = roots[0]
        payload = load_json(toc_path)
        original_payload = deepcopy(payload)
        apply_node_text(payload, node_texts.get(root["id"]))

        def walk(container: dict[str, Any], parent_id: str) -> None:
            node_children = children.get(parent_id, [])
            json_children = container.get("chapters", container.get("sections", []))
            for node, child_payload in zip(node_children, json_children):
                text = node_texts.get(node["id"])
                apply_node_text(child_payload, text)
                if node["node_type"] == "curriculum_chapter" and "abstract" not in child_payload:
                    # Keep one canonical abstract; materialize the generator's Markdown interface.
                    if not text or text.get("abstract") is None:
                        raise RuntimeError(f"Missing canonical chapter introduction: {node['id']}.{language}")
                    ident = str(child_payload["ident"])
                    if Path(ident).name != ident or ident in {".", ".."}:
                        raise RuntimeError(f"Unsafe chapter identifier: {ident!r}")
                    relative = f"contents/chapters/{ident}.md"
                    chapter_path = target_root / relative
                    chapter_path.parent.mkdir(parents=True, exist_ok=True)
                    chapter_path.write_text(text["abstract"] + "\n", encoding="utf-8")
                    append_usage(
                        usage, path=relative, action="overwritten_from_canonical",
                        origin="curriculum_node", object_id=str(node["id"]),
                        object_type="curriculum_chapter", slot_keys=["abstract"],
                    )
                walk(child_payload, node["id"])

        walk(payload, root["id"])
        append_usage(
            usage,
            path=source_path,
            action="overwritten_from_canonical",
            origin="curriculum_node",
            object_id=str(root["id"]),
            object_type=str(root["node_type"]),
            slot_keys=["title", "abstract"],
        )
        if language != "de" or payload != original_payload:
            write_json(toc_path, payload)
        written += 1
    return {"written_files": written, "usage": usage}


def iter_questions(payload: dict[str, Any]):
    for exam_part in payload.get("sections", []):
        for chapter in exam_part.get("sections", []):
            for question in chapter.get("questions", []):
                yield question
            for section in chapter.get("sections", []):
                for question in section.get("questions", []):
                    yield question


def canonical_support_asset_text(source_path: str, language: str = "de") -> str | None:
    support_root = CONTENT_REPO / "canonical" / "support_assets"
    for meta_path in sorted(support_root.glob("*/object.meta.json")):
        meta = load_json(meta_path)
        if meta.get("source", {}).get("path") != source_path:
            continue
        for slot in meta.get("text_slots", []):
            storage = slot.get("storage", {})
            if storage.get("kind") != "text_file":
                continue
            relative_name = storage.get("files", {}).get(language) or storage.get("files", {}).get("de")
            if not relative_name:
                continue
            payload_path = meta_path.parent / relative_name
            if payload_path.exists():
                return payload_path.read_text(encoding="utf-8")
    return None


def run_question_pool_tool(source_root: Path, arguments: list[str]) -> None:
    tool = source_root / "tools" / arguments[0]
    completed = subprocess.run(
        [sys.executable, str(tool), *arguments[1:]],
        cwd=source_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"Question-pool catalog rebuild failed ({tool.name}): {completed.stdout.strip()}"
        )


@contextmanager
def question_pool_catalogs(question_pool_tag: str | None):
    """Materialize fresh catalogs from pool/, optionally from an immutable Git tag."""
    with tempfile.TemporaryDirectory(prefix="question-pool-build-", dir=CONTENT_REPO / "work") as name:
        staging = Path(name)
        if question_pool_tag is None:
            source_root = QUESTION_POOL_REPO
        else:
            git_output(QUESTION_POOL_REPO, "rev-parse", f"{question_pool_tag}^{{commit}}")
            archive = subprocess.run(
                ["git", "-C", str(QUESTION_POOL_REPO), "archive", question_pool_tag],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True,
            ).stdout
            with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tar:
                tar.extractall(staging)
            source_root = staging

        if (source_root / "pool/catalog.meta.json").is_file():
            # The checked-in publications must agree with the canonical snapshot.
            # Use the tool from that same snapshot, including when --tag is used.
            run_question_pool_tool(
                source_root,
                ["rebuild_canonical_outputs.py", "--repo-root", str(source_root),
                 "--check", "--work-dir", str(staging / "publication-check")],
            )
            catalogs = {
                "de": source_root / "question_pool_ch-de.json",
                "fr": source_root / "builds/fr/question_pool_rev1_ch-fr.json",
                "it": source_root / "builds/it/question_pool_rev1_ch-it.json",
            }
            if "presentation_sources" in load_json(source_root / "pool/catalog.meta.json"):
                catalogs["question_metadata"] = source_root / "metadata-ch.json"
                catalogs["question_layout"] = source_root / "question_layout-ch.json"
            yield catalogs
            return
        if question_pool_tag is None:
            raise RuntimeError("Missing pool/catalog.meta.json; prepare synchronized question publications before building.")

        # Explicit historical tag before the metadata migration. Rebuild its
        # canonical text; only pruned may come from that tag's legacy JSON.
        generated = staging / "generated-catalogs"
        catalogs: dict[str, Path] = {}
        for language in LANGUAGES:
            output = generated / language / f"question_pool_current_ch-{language}.json"
            run_question_pool_tool(
                source_root,
                [
                    "rebuild_canonical_question_pool.py",
                    "--pool-root",
                    str(source_root / "pool"),
                    "--language",
                    language,
                    "--output",
                    str(output),
                ],
            )
            catalogs[language] = output

        # The current compatibility exporter never overwrites canonical rationale.
        source_catalog = source_root / "question_pool_ch-de.json"
        if source_catalog.exists():
            full_output = generated / "de_full" / "question_pool_current_ch-de.json"
            run_question_pool_tool(
                QUESTION_POOL_REPO,
                [
                    "export_generator_review_catalog.py",
                    "--source-review-catalog",
                    str(source_catalog),
                    "--input-build-catalog",
                    str(catalogs["de"]),
                    "--output",
                    str(full_output),
                ],
            )
            catalogs["de"] = full_output
        yield catalogs


def stage_questions(target_root: Path, language: str, question_catalogs: dict[str, Path]) -> dict[str, Any]:
    questions_dir = target_root / "contents" / "questions"
    questions_dir.mkdir(parents=True, exist_ok=True)
    source_build = question_catalogs[language]
    source_bytes = source_build.read_bytes()
    payload = json.loads(source_bytes)
    normalized = False
    for question in iter_questions(payload):
        rationale = normalize_rationale(question.get("HB.rationale"))
        if "HB.rationale" not in question or rationale != question["HB.rationale"]:
            normalized = True
        question["HB.rationale"] = rationale
    question_count = sum(1 for _ in iter_questions(payload))
    for filename in ("fragenkatalog_4.json", "fragenkatalog_4pre.json"):
        if normalized:
            write_json(questions_dir / filename, payload)
        else:
            (questions_dir / filename).write_bytes(source_bytes)
    # The question revision owns both generated presentation files.
    present = [key in question_catalogs for key in ("question_metadata", "question_layout")]
    if any(present) and not all(present):
        raise ValueError("Both canonical presentation exports are required")
    presentation_usage = []
    if not any(present):
        # An older snapshot must not reuse generated files left by a newer one.
        (target_root / "contents/questions/metadata-ch.json").unlink(missing_ok=True)
        (target_root / "contents/metadata/question_layout-ch.json").unlink(missing_ok=True)
    if all(present):
        for key, relative in (
            ("question_metadata", "contents/questions/metadata-ch.json"),
            ("question_layout", "contents/metadata/question_layout-ch.json"),
        ):
            destination = target_root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(question_catalogs[key], destination)
            presentation_usage.append({"path": relative, "action": "generated_from_question_pool",
                                       "origin": "question_pool", "object_id": None,
                                       "object_type": "question_presentation", "slot_keys": []})
    return {
        "presentation_files": presentation_usage,
        "question_catalog": str(source_build),
        "questions": question_count,
        "usage": presentation_usage + [
            {
                "path": "contents/questions/fragenkatalog_4.json",
                "action": "overwritten_from_question_pool",
                "origin": "question_pool",
                "object_id": None,
                "object_type": "question_catalog_file",
                "slot_keys": [],
            },
            {
                "path": "contents/questions/fragenkatalog_4pre.json",
                "action": "overwritten_from_question_pool",
                "origin": "question_pool",
                "object_id": None,
                "object_type": "question_catalog_file",
                "slot_keys": [],
            },
        ],
    }


def retained_support_artifacts(target_root: Path, usage_entries: list[dict[str, Any]]) -> list[str]:
    replaced = {entry["path"] for entry in usage_entries}
    retained: list[str] = []
    for path in sorted(target_root.rglob("*")):
        if not path.is_file():
            continue
        relative = str(path.relative_to(target_root))
        if relative not in replaced:
            retained.append(relative)
    return retained


def usage_action_counts(usage_entries: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for entry in usage_entries:
        action = str(entry["action"])
        counts[action] = counts.get(action, 0) + 1
    return counts


def stage_language(
    connection: sqlite3.Connection,
    language: str,
    *,
    validation_root: Path,
    question_catalogs: dict[str, Path],
) -> dict[str, Any]:
    target_root = INPUT_ROOT / language
    artifact_count = export_artifacts(connection, target_root)
    text_report = overlay_object_texts(connection, target_root, language)
    asset_report = overlay_object_assets(connection, target_root, language)
    toc_report = overlay_toc_texts(connection, target_root, language)
    if GENERATOR_EXTRA_CONTENT_ROOT.exists():
        staged_extra_root = target_root / "generator_extra_content"
        if staged_extra_root.exists():
            shutil.rmtree(staged_extra_root)
        shutil.copytree(GENERATOR_EXTRA_CONTENT_ROOT, staged_extra_root)
    question_info = stage_questions(target_root, language, question_catalogs)
    usage_entries = text_report["usage"] + asset_report["usage"] + toc_report["usage"] + question_info["usage"]
    retained = retained_support_artifacts(target_root, usage_entries)
    usage_report = {
        "language": language,
        "replaced_or_rendered": usage_entries,
        "retained_paths": retained,
        "retained_count": len(retained),
        "action_counts": usage_action_counts(usage_entries),
    }
    usage_report_path = validation_root / f"support-artifact-usage-{language}.json"
    write_json(usage_report_path, usage_report)
    return {
        "input_root": str(target_root),
        "source_artifacts": artifact_count,
        "localized_text_files": text_report["written_files"],
        "canonical_asset_files": asset_report["written_files"],
        "localized_toc_files": toc_report["written_files"],
        "question_catalog": question_info["question_catalog"],
        "questions": question_info["questions"],
        "support_artifact_usage": {
            "report_path": str(usage_report_path),
            "replaced_or_rendered_count": len(usage_entries),
            "action_counts": usage_report["action_counts"],
            "retained_paths": retained[:500],
            "retained_count": len(retained),
        },
    }


def validate_staged_generator_input(target_root: Path) -> None:
    required_dirs = [
        target_root / "toc",
        target_root / "contents" / "questions",
        target_root / "contents" / "html",
        target_root / "contents" / "drawings",
        target_root / "contents" / "photos",
        target_root / "contents" / "sections",
        target_root / "contents" / "slides",
        target_root / "contents" / "snippets",
        target_root / "contents" / "static",
        target_root / "contents" / "solutions",
        target_root / "generator_extra_content",
    ]
    required_files = [
        target_root / "contents" / "questions" / "fragenkatalog_4.json",
        target_root / "contents" / "questions" / "fragenkatalog_4pre.json",
        target_root / "contents" / "questions" / (
            "metadata-ch.json" if (target_root / "contents/questions/metadata-ch.json").exists() else "metadata3b.json"
        ),
    ]
    if EDITION_ROOT.is_dir():
        for edition_dir in sorted(EDITION_ROOT.iterdir()):
            if edition_dir.is_dir():
                edition = load_json(edition_dir / "edition.meta.json")["edition"]
                required_files.append(target_root / "toc" / f"{edition}.json")
    else:
        required_files.extend([
            target_root / "toc" / "A.json",
            target_root / "toc" / "E.json",
            target_root / "toc" / "EA.json",
            target_root / "toc" / "HB.json",
            target_root / "toc" / "N.json",
            target_root / "toc" / "NE.json",
            target_root / "toc" / "NEA.json",
        ])

    missing_dirs = [str(path.relative_to(target_root)) for path in required_dirs if not path.is_dir()]
    missing_files = [str(path.relative_to(target_root)) for path in required_files if not path.is_file()]
    empty_dirs = []
    for path in required_dirs:
        if path.is_dir() and not any(path.iterdir()):
            empty_dirs.append(str(path.relative_to(target_root)))
    if missing_dirs or missing_files or empty_dirs:
        problems = []
        if missing_dirs:
            problems.append(f"missing_dirs={missing_dirs}")
        if missing_files:
            problems.append(f"missing_files={missing_files}")
        if empty_dirs:
            problems.append(f"empty_dirs={empty_dirs}")
        raise RuntimeError(
            "Staged generator input is incomplete: " + "; ".join(problems)
        )


def build_config(
    input_root: Path,
    output_root: Path,
    *,
    generator_seed: int,
    review_workflow: bool = False,
    shuffle_answers: bool = False,
    show_rationale: bool = True,
    hide_missing_questions: bool = False,
    buttons: dict[str, bool] | None = None,
    release_id: str | None = None,
    beta: bool = False,
    feedback_url: str = DEFAULT_FEEDBACK_URL,
) -> dict[str, Any]:
    config = {
        "input": str(input_root),
        "questions": "fragenkatalog_4.json",
        "questions_upstream": "fragenkatalog_4pre.json",
        "question_metadata_file": (
            "metadata-ch.json" if (input_root / "contents/questions/metadata-ch.json").exists() else "metadata3b.json"
        ),
        "repo_base_url": "https://github.com/USKA-FOS/50ohm-contents-ch",
        "output": str(output_root),
        "random_seed": generator_seed,
        "generator_status": False,
        "review_workflow": review_workflow,
        "shuffle_answers": shuffle_answers,
        "show_rationale": show_rationale,
        "hide_missing_questions": hide_missing_questions,
        "buttons": deepcopy(buttons or {}),
    }
    if release_id is not None:
        config.update(
            {
                "release_id": release_id,
                "beta": beta,
                "feedback_url": feedback_url,
            }
        )
    return config


def sync_review_build(language: str, output_root: Path, *, review_root: Path | None = None) -> Path:
    target_root = (REVIEW_BUILD_ROOT if review_root is None else review_root) / language
    target_root.parent.mkdir(parents=True, exist_ok=True)
    if target_root.is_symlink() or target_root.exists():
        if target_root.is_symlink() or target_root.is_file():
            target_root.unlink()
        else:
            shutil.rmtree(target_root)
    target_root.symlink_to(output_root.resolve(), target_is_directory=True)
    return target_root


def run_generator(
    language: str,
    *,
    validation_root: Path,
    build_root: Path | None = None,
    review_root: Path | None = None,
    generator_seed: int,
    review_workflow: bool = False,
    shuffle_answers: bool = False,
    show_rationale: bool = True,
    hide_missing_questions: bool = False,
    buttons: dict[str, bool] | None = None,
    release_id: str | None = None,
    beta: bool = False,
    feedback_url: str = DEFAULT_FEEDBACK_URL,
) -> dict[str, Any]:
    build_root = BUILD_ROOT if build_root is None else build_root
    validation_root.mkdir(parents=True, exist_ok=True)
    runner_root = validation_root / f"generator-{language}"
    output_root = build_root / language
    validate_staged_generator_input(INPUT_ROOT / language)
    build_root.mkdir(parents=True, exist_ok=True)
    if runner_root.exists():
        shutil.rmtree(runner_root)
    if output_root.exists():
        shutil.rmtree(output_root)
    shutil.copytree(GENERATOR_ROOT, runner_root, ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv"))
    write_json(
        runner_root / "config" / "config.json",
        build_config(
            INPUT_ROOT / language,
            output_root,
            generator_seed=generator_seed,
            review_workflow=review_workflow,
            shuffle_answers=shuffle_answers,
            show_rationale=show_rationale,
            hide_missing_questions=hide_missing_questions,
            buttons=buttons,
            release_id=release_id,
            beta=beta,
            feedback_url=feedback_url,
        ),
    )
    generator_environment = os.environ.copy()
    # The wrapper owns the generated input/output configuration.
    generator_environment.pop("OHM_CONFIG", None)
    generator_environment.setdefault("UV_CACHE_DIR", str(CONTENT_REPO / "work" / "uv-cache"))
    completed = subprocess.run(
        ["uv", "run", "python", "build.py"],
        cwd=runner_root,
        env=generator_environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    log_path = validation_root / f"{language}.log"
    log_path.write_text(completed.stdout, encoding="utf-8")
    if completed.returncode != 0:
        raise RuntimeError(
            f"Generator build failed for {language}; see log {log_path}"
        )
    omitted_info = None
    if hide_missing_questions:
        omitted_path = output_root / "omitted-questions.json"
        if not omitted_path.is_file():
            raise RuntimeError("Generator did not produce the omitted-question report; update the generator before enabling filtering.")
        omitted = load_json(omitted_path)
        report_path = validation_root / f"{language}-omitted-questions.json"
        shutil.move(str(omitted_path), report_path)
        omitted_info = {"report": str(report_path), "sha256": sha256_file(report_path),
                        "hidden_question_count": omitted["hidden_question_count"]}
    review_output_root = sync_review_build(language, output_root, review_root=review_root)
    return {
        "exit_code": completed.returncode,
        "log": str(log_path),
        "output_root": str(output_root),
        "output_files": len(path_manifest(output_root)),
        "review_output_root": str(review_output_root),
        "generator_seed": generator_seed,
        "ui_patch": None,
        "omitted_questions": omitted_info,
    }


def compare_outputs(builds: dict[str, dict[str, Any]], languages: tuple[str, ...], *,
                    build_root: Path | None = None) -> dict[str, Any]:
    build_root = BUILD_ROOT if build_root is None else build_root
    manifests = {language: path_manifest(build_root / language) for language in languages}
    result: dict[str, Any] = {}
    for language in languages:
        manifest = manifests[language]
        result[language] = {
            "file_count": len(manifest),
            "html_count": sum(1 for path in manifest if path.endswith(".html")),
            "asset_count": sum(1 for path in manifest if path.startswith("assets/")),
        }
    if "de" in manifests:
        de_paths = set(manifests["de"])
        for language in ("fr", "it"):
            if language not in manifests:
                continue
            paths = set(manifests[language])
            result[f"de_vs_{language}"] = {
                "only_in_de": sorted(de_paths - paths)[:200],
                "only_in_language": sorted(paths - de_paths)[:200],
                "only_in_de_count": len(de_paths - paths),
                "only_in_language_count": len(paths - de_paths),
            }
    result["all_builds_succeeded"] = all(builds[language]["exit_code"] == 0 for language in languages)
    return result


def run(
    *,
    skip_build: bool = False,
    languages: tuple[str, ...] = LANGUAGES,
    generator_seed: int = DEFAULT_GENERATOR_SEED,
    review_workflow: bool = False,
    shuffle_answers: bool = False,
    show_rationale: bool = True,
    hide_missing_questions: bool = False,
    buttons: dict[str, bool] | None = None,
    build_profile: str | None = None,
    release_id: str | None = None,
    release_output: Path | None = None,
    beta: bool = False,
    feedback_url: str = DEFAULT_FEEDBACK_URL,
    question_pool_tag: str | None = None,
) -> dict[str, Any]:
    profile = build_profile or ("training" if shuffle_answers else "publication")
    if profile not in {"training", "publication"}:
        raise ValueError("build_profile must be publication or training")
    # An explicit publication profile may shuffle; legacy shuffle-only calls stay isolated.
    training = profile == "training"
    build_root = BUILD_ROOT.with_name("build-training") if training else BUILD_ROOT
    review_root = REVIEW_BUILD_ROOT.with_name("build-training") if training else REVIEW_BUILD_ROOT
    if (training and release_output is not None
            and release_output.resolve() == (WORKSPACE_ROOT / "50ohm-site-releases").resolve()):
        raise ValueError("Training builds cannot replace the Beta release checkout; use a separate repository.")
    validate_release_request(
        release_id=release_id,
        release_output=release_output,
        beta=beta,
        feedback_url=feedback_url,
        skip_build=skip_build,
        languages=languages,
    )
    if release_output is not None:
        assert release_id is not None
        validate_release_repository(release_output, release_id)
    reset_runtime_state()
    run_id = make_run_id(languages)
    run_validation_root = validation_run_root(run_id)
    run_validation_root.mkdir(parents=True, exist_ok=True)
    release_sources = release_source_states(question_pool_tag) if release_id is not None else None
    db_info = prepare_canonical_database()
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    staged: dict[str, dict[str, Any]] = {}
    builds: dict[str, dict[str, Any]] = {}
    with question_pool_catalogs(question_pool_tag) as question_catalogs:
        with language_locks(languages):
            if not skip_build and tuple(languages) == LANGUAGES:
                clean_complete_build_root(build_root)
            for language in languages:
                staged[language] = stage_language(
                    connection,
                    language,
                    validation_root=run_validation_root,
                    question_catalogs=question_catalogs,
                )
                if not skip_build:
                    builds[language] = run_generator(
                        language,
                        validation_root=run_validation_root,
                        build_root=build_root,
                        review_root=review_root,
                        generator_seed=generator_seed,
                        review_workflow=review_workflow,
                        shuffle_answers=shuffle_answers,
                        show_rationale=show_rationale,
                        hide_missing_questions=hide_missing_questions,
                        buttons=buttons,
                        release_id=release_id,
                        beta=beta,
                        feedback_url=feedback_url,
                    )
    connection.close()
    comparison = compare_outputs(builds, languages, build_root=build_root) if builds else {}
    release: dict[str, Any] | None = None
    if release_id is not None:
        assert release_sources is not None
        verify_release_source_states(release_sources, question_pool_tag)
        manifest = build_release_manifest(
            release_id=release_id,
            beta=beta,
            feedback_url=feedback_url,
            generator_seed=generator_seed,
            review_workflow=review_workflow,
            shuffle_answers=shuffle_answers,
            show_rationale=show_rationale,
            hide_missing_questions=hide_missing_questions,
            buttons=buttons,
            build_profile=profile,
            sources=release_sources,
            build_root=build_root,
        )
        manifest_path = build_root / RELEASE_MANIFEST_NAME
        write_json(manifest_path, manifest)
        release = {
            "manifest": str(manifest_path),
            "promoted": False,
            "metadata": manifest,
        }
        if release_output is not None:
            promotion = promote_release(build_root, release_output, release_id, review_root=review_root)
            for language in LANGUAGES:
                builds[language]["output_root"] = promotion["languages"][language]
                builds[language]["review_output_root"] = str(review_root / language)
            release = {
                "manifest": promotion["manifest"],
                "promoted": True,
                "metadata": manifest,
                "promotion": promotion,
            }
    report = {
        "run_id": run_id,
        "build_root": str(build_root),
        "validation_root": str(run_validation_root),
        "report_path": str(run_validation_root / "summary.json"),
        "database": str(DB_PATH),
        "database_counts": db_info["counts"],
        "database_reused": db_info["reused"],
        "database_reason": db_info["reason"],
        "database_state": db_info["state"],
        "generator_seed": generator_seed,
        "review_workflow": review_workflow,
        "shuffle_answers": shuffle_answers,
        "show_rationale": show_rationale,
        "hide_missing_questions": hide_missing_questions,
        "buttons": deepcopy(buttons or {}),
        "build_profile": profile,
        "staged": staged,
        "builds": builds,
        "comparison": comparison,
        "release": release,
    }
    write_json(run_validation_root / "summary.json", report)
    return report


def load_presentation_config(path: Path | None) -> dict[str, Any]:
    if path is None:
        return {}
    payload = load_json(path)
    if not isinstance(payload, dict):
        raise ValueError("Presentation config must be a JSON object")
    unknown = set(payload) - PRESENTATION_CONFIG_KEYS
    if unknown:
        raise ValueError(f"Unknown presentation config keys: {sorted(unknown)}")
    for key in PRESENTATION_CONFIG_KEYS - {"build_profile", "buttons"}:
        if key in payload and not isinstance(payload[key], bool):
            raise ValueError(f"Presentation config {key} must be a JSON boolean")
    if "buttons" in payload:
        controls = payload["buttons"]
        if (not isinstance(controls, dict) or set(controls) - PRESENTATION_BUTTON_NAMES
                or any(not isinstance(value, bool) for value in controls.values())):
            raise ValueError("buttons requires known keys and JSON boolean values")
    if "build_profile" in payload and (
        not isinstance(payload["build_profile"], str) or payload["build_profile"] not in {"publication", "training"}
    ):
        raise ValueError("build_profile must be publication or training")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-build", action="store_true")
    parser.add_argument("--config", type=Path, help="Presentation JSON; explicit CLI settings override its values.")
    parser.add_argument("--build-profile", choices=("publication", "training"),
                        help="Choose output isolation explicitly, independently of answer shuffling.")
    parser.add_argument("--show-rationale", action=argparse.BooleanOptionalAction, default=None,
                        help="Include editorial rationale in rendered questions (default: shown).")
    parser.add_argument("--hide-missing-questions", action=argparse.BooleanOptionalAction, default=None,
                        help="Omit missing/retired/empty questions, their search entries and orphan solutions (default: false).")
    parser.add_argument(
        "--shuffle-answers", action=argparse.BooleanOptionalAction, default=None,
        help="Shuffle answers on page load. Defaults to isolated training output unless publication profile is explicit.",
    )
    parser.add_argument(
        "--enable-review-workflow",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="Include chapter and section review controls (disabled by default).",
    )
    parser.add_argument(
        "--generator-seed",
        type=int,
        default=DEFAULT_GENERATOR_SEED,
        help=(
            "Deterministic seed passed to the site generator for answer shuffling. "
            f"Defaults to {DEFAULT_GENERATOR_SEED} for reproducible validation builds."
        ),
    )
    parser.add_argument(
        "--language",
        choices=LANGUAGES,
        help="Limit staging and build to a single language.",
    )
    parser.add_argument(
        "--release-id",
        help="Create a complete release manifest with this public id and intended Git tag.",
    )
    parser.add_argument(
        "--release-output",
        type=Path,
        help=(
            "Replace generated de/fr/it trees and manifest in this Git repository after success, "
            "even if those artifacts are uncommitted. Other paths are preserved. "
            "Requires --release-id."
        ),
    )
    parser.add_argument(
        "--beta",
        action="store_true",
        help="Mark the release as beta. Requires --release-id.",
    )
    parser.add_argument(
        "--feedback-url",
        default=DEFAULT_FEEDBACK_URL,
        help=f"Public feedback form URL. Defaults to {DEFAULT_FEEDBACK_URL}.",
    )
    parser.add_argument(
        "--tag",
        dest="question_pool_tag",
        help=(
            "Build from this question-pool Git tag. By default the current "
            "question-pool working tree is rebuilt directly from pool/."
        ),
    )
    args = parser.parse_args()
    if args.release_id is None and args.feedback_url != DEFAULT_FEEDBACK_URL:
        parser.error("--feedback-url requires --release-id")
    languages = (args.language,) if args.language else LANGUAGES
    try:
        presentation = load_presentation_config(args.config)
        def setting(argument, key, default):
            return argument if argument is not None else presentation.get(key, default)
        report = run(
            skip_build=args.skip_build,
            languages=languages,
            generator_seed=args.generator_seed,
            review_workflow=setting(args.enable_review_workflow, "review_workflow", False),
            shuffle_answers=setting(args.shuffle_answers, "shuffle_answers", False),
            show_rationale=setting(args.show_rationale, "show_rationale", True),
            hide_missing_questions=setting(args.hide_missing_questions, "hide_missing_questions", False),
            buttons=presentation.get("buttons", {}),
            build_profile=setting(args.build_profile, "build_profile", None),
            release_id=args.release_id,
            release_output=args.release_output.expanduser().resolve() if args.release_output else None,
            beta=args.beta,
            feedback_url=args.feedback_url,
            question_pool_tag=args.question_pool_tag,
        )
    except (RuntimeError, ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        raise SystemExit(1) from None
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
