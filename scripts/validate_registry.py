#!/usr/bin/env python3
"""Strict CI validator for taut-leaderboards registry, entry mirrors, and public/private hygiene."""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "registry" / "boards.json"

VALID_DIRECTIONS = {"systems-web", "formal", "viral-pl", "subcompilers"}
VALID_TIERS = {
    "submitted",
    "T1",
    "T1-formal",
    "T2-formal",
    "T2-viral",
    "T2-subcompiler",
}
VALID_STATUSES = {"submitted", "merged", "in_progress", "queued", "planned"}
VALID_HOSTS = {"github", "gitlab", "external"}

REQUIRED_BOARD_KEYS = {
    "id",
    "name",
    "direction",
    "tier",
    "status",
    "taut_project",
    "upstream_host",
    "upstream_repo",
    "leaderboard_url",
    "pr_url",
    "pr_repo",
    "pr_number",
    "entry_dir",
    "pinned_versions",
    "headline_metric",
    "submission_method",
    "verification_gate",
    "zero_hack_d84",
    "notes",
}

FORBIDDEN_PUBLIC_PATTERNS = [
    (re.compile(r"taut-comms", re.IGNORECASE), "private taut-comms reference"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "local macOS home path"),
    (re.compile(r"/home/[A-Za-z0-9._-]+/"), "local Linux home path"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub personal access token"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub fine-grained token"),
]


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_public_firewall(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if ".git" in rel.parts:
            continue
        if rel.as_posix() == "scripts/validate_registry.py":
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat, label in FORBIDDEN_PUBLIC_PATTERNS:
            if pat.search(text):
                fail(errors, f"FIREWALL violation in {rel}: found {label}")


def validate_entry_mirror(board: dict, errors: list[str]) -> None:
    entry_dir = board.get("entry_dir")
    if entry_dir is None:
        if board["status"] in {"submitted", "merged"}:
            fail(errors, f"board '{board['id']}' has status={board['status']} but missing entry_dir")
        return
    p = ROOT / entry_dir
    if not p.is_dir():
        fail(errors, f"board '{board['id']}' entry_dir does not exist: {entry_dir}")
        return
    files = [f for f in p.rglob("*") if f.is_file()]
    if not files:
        fail(errors, f"board '{board['id']}' entry_dir is empty: {entry_dir}")
        return

    # Validate JSON files inside entry_dir
    for jf in p.rglob("*.json"):
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(errors, f"invalid JSON in {jf.relative_to(ROOT)}: {exc}")

    # Validate YAML files if PyYAML is installed, plus key presence for checker YAML
    for yf in list(p.rglob("*.yaml")) + list(p.rglob("*.yml")):
        raw = yf.read_text(encoding="utf-8")
        try:
            import yaml  # type: ignore

            parsed = yaml.safe_load(raw)
            if not isinstance(parsed, dict):
                fail(errors, f"YAML root must be mapping in {yf.relative_to(ROOT)}")
        except ImportError:
            if not raw.strip():
                fail(errors, f"empty YAML file {yf.relative_to(ROOT)}")
        except Exception as exc:
            fail(errors, f"invalid YAML in {yf.relative_to(ROOT)}: {exc}")

    # Cross-check pinned versions appear in mirrored Dockerfile / YAML when applicable
    pinned = board.get("pinned_versions", {})
    combined_text = "\n".join(
        f.read_text(encoding="utf-8", errors="ignore")
        for f in files
        if f.name == "Dockerfile" or f.suffix in {".yaml", ".yml", ".json"}
    )
    for tool, ver in pinned.items():
        if ver in {"main", "pending-release"}:
            continue
        # Only enforce direct pin presence for files that actually pin that component
        if tool == "taut" and (p / "Dockerfile").is_file():
            df = (p / "Dockerfile").read_text(encoding="utf-8")
            if ver not in df:
                fail(
                    errors,
                    f"board '{board['id']}': Dockerfile does not reference pinned taut version {ver}",
                )
        if tool == "taut-lean" and any(f.suffix in {".yaml", ".yml"} for f in files):
            if ver not in combined_text:
                fail(
                    errors,
                    f"board '{board['id']}': YAML mirror does not reference pinned taut-lean rev {ver}",
                )


def main() -> int:
    errors: list[str] = []
    if not REGISTRY_PATH.is_file():
        print(f"FAIL: missing {REGISTRY_PATH}", file=sys.stderr)
        return 1

    try:
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: invalid JSON in {REGISTRY_PATH}: {exc}", file=sys.stderr)
        return 1

    if data.get("schema_version") != 1:
        fail(errors, f"unsupported schema_version: {data.get('schema_version')!r}")

    boards = data.get("boards")
    if not isinstance(boards, list) or not boards:
        fail(errors, "'boards' must be a non-empty list")
        boards = []

    seen_ids: set[str] = set()
    seen_upstreams: set[str] = set()
    directions_present: set[str] = set()

    for idx, b in enumerate(boards):
        if not isinstance(b, dict):
            fail(errors, f"boards[{idx}] must be an object")
            continue
        missing = REQUIRED_BOARD_KEYS - set(b.keys())
        if missing:
            fail(errors, f"boards[{idx}] ({b.get('id', '?')}) missing keys: {sorted(missing)}")
            continue

        bid = b["id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,48}", bid):
            fail(errors, f"invalid board id: {bid!r}")
        if bid in seen_ids:
            fail(errors, f"duplicate board id: {bid!r}")
        seen_ids.add(bid)

        if b["direction"] not in VALID_DIRECTIONS:
            fail(errors, f"board '{bid}' invalid direction: {b['direction']!r}")
        else:
            directions_present.add(b["direction"])

        if b["tier"] not in VALID_TIERS:
            fail(errors, f"board '{bid}' invalid tier: {b['tier']!r}")
        if b["status"] not in VALID_STATUSES:
            fail(errors, f"board '{bid}' invalid status: {b['status']!r}")
        if b["upstream_host"] not in VALID_HOSTS:
            fail(errors, f"board '{bid}' invalid upstream_host: {b['upstream_host']!r}")
        if b["zero_hack_d84"] is not True:
            fail(errors, f"board '{bid}' must set zero_hack_d84=true (D-84 compliance)")
        if not isinstance(b["pinned_versions"], dict) or not b["pinned_versions"]:
            fail(errors, f"board '{bid}' pinned_versions must be a non-empty object")
        if not str(b["leaderboard_url"]).startswith("https://"):
            fail(errors, f"board '{bid}' leaderboard_url must start with https://")

        if b["status"] in {"submitted", "merged"}:
            if not b["pr_url"] or not b["pr_repo"] or not isinstance(b["pr_number"], int):
                fail(errors, f"board '{bid}' status={b['status']} requires pr_url, pr_repo, and integer pr_number")

        seen_upstreams.add(b["upstream_repo"].lower())
        validate_entry_mirror(b, errors)

    # Ensure balanced coverage across all 4 required strategic directions
    missing_dirs = VALID_DIRECTIONS - directions_present
    if missing_dirs:
        fail(errors, f"registry missing coverage for directions: {sorted(missing_dirs)}")

    exclusions = data.get("archived_exclusions", [])
    if not isinstance(exclusions, list):
        fail(errors, "'archived_exclusions' must be a list")
    else:
        for ex in exclusions:
            repo = str(ex.get("upstream_repo", "")).lower()
            if not repo or not ex.get("reason"):
                fail(errors, f"malformed archived_exclusion entry: {ex!r}")
            if repo in seen_upstreams:
                fail(errors, f"archived repo '{repo}' must not also appear in active boards")

    check_public_firewall(errors)

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    counts = {d: sum(1 for b in boards if b["direction"] == d) for d in sorted(VALID_DIRECTIONS)}
    submitted = sum(1 for b in boards if b["status"] in {"submitted", "merged"})
    print(
        f"REGISTRY VALIDATION PASS: {len(boards)} boards "
        f"(submitted/merged={submitted}, directions={counts}), "
        f"{len(exclusions)} archived exclusions, 0 firewall violations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
