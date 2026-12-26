#!/usr/bin/env python3
"""Generates and drift-checks README.md tables directly from registry/boards.json."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "registry" / "boards.json"
README_PATH = ROOT / "README.md"

STATUS_BADGE = {
    "merged": "✅ Merged",
    "submitted": "🟡 Submitted (PR Open)",
    "in_progress": "🚧 In Progress",
    "queued": "🔜 Queued (Next)",
    "planned": "📋 Planned",
}

DIRECTION_LABEL = {
    "systems-web": "Systems & Web",
    "formal": "Formal Verification",
    "viral-pl": "Multi-Language / Community Reach",
    "subcompilers": "Sub-Compilers & Runtimes",
}


def fmt_board_link(b: dict) -> str:
    return f"[{b['name']}]({b['leaderboard_url']})"


def fmt_pr_or_repo(b: dict) -> str:
    if b.get("pr_url"):
        return f"[PR #{b['pr_number']}]({b['pr_url']})"
    host = b["upstream_host"]
    repo = b["upstream_repo"]
    if host == "github":
        return f"[{repo}](https://github.com/{repo})"
    if host == "gitlab":
        return f"[{repo}](https://gitlab.com/{repo})"
    return f"`{repo}`"


def fmt_pins(pins: dict) -> str:
    return ", ".join(f"`{k}={v[:10] if len(v) == 40 else v}`" for k, v in pins.items())


def render_table(rows: list[dict], include_direction: bool = True) -> str:
    if include_direction:
        header = "| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |\n|---|---|---|---|---|---|---|"
    else:
        header = "| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |\n|---|---|---|---|---|---|---|"
    lines = [header]
    for b in rows:
        col2 = DIRECTION_LABEL[b["direction"]] if include_direction else f"`{b['tier']}`"
        lines.append(
            f"| {fmt_board_link(b)} | {col2} | `{b['taut_project']}` | "
            f"{STATUS_BADGE[b['status']]} | {fmt_pr_or_repo(b)} | "
            f"{fmt_pins(b['pinned_versions'])} | {b['headline_metric']} |"
        )
    return "\n".join(lines)


def render_readme(data: dict) -> str:
    boards = data["boards"]
    exclusions = data.get("archived_exclusions", [])

    by_status = {}
    for b in boards:
        by_status[b["status"]] = by_status.get(b["status"], 0) + 1
    by_dir = {}
    for b in boards:
        by_dir[b["direction"]] = by_dir.get(b["direction"], 0) + 1

    submitted = [b for b in boards if b["status"] in {"submitted", "merged"}]
    t1_queue = [b for b in boards if b["tier"] == "T1"]
    formal = [b for b in boards if b["direction"] == "formal"]
    viral = [b for b in boards if b["direction"] == "viral-pl"]
    subcomp = [b for b in boards if b["direction"] == "subcompilers"]

    excl_lines = [
        "| Upstream Repository | Archived Date | Reason Excluded |",
        "|---|---|---|",
    ]
    for ex in exclusions:
        excl_lines.append(
            f"| [`{ex['upstream_repo']}`](https://github.com/{ex['upstream_repo']}) | "
            f"`{ex['archived_date']}` | {ex['reason']} |"
        )

    return f"""# `taut-leaderboards` — External Public Leaderboard Operations & CI Tracker

> Auto-generated from [`registry/boards.json`](registry/boards.json) via `scripts/sync_readme.py`. Do not edit tables manually.

Central public operations hub managing **Taut** ecosystem submissions across external public benchmarks, formal-verification competitions, high-reach multi-language arenas, and sub-compiler suites under strict **`D-84` Zero-Benchmark-Hack** rules.

- **Companion R&D Repository**: [`taut-lang/taut-arena`](https://github.com/taut-lang/taut-arena) (internal frontier radar, peer baselines, and local benchmark harnesses).
- **Automated CI Governance** (`ubuntu-latest` only):
  - [`ci.yml`](.github/workflows/ci.yml): validates [`registry/boards.json`](registry/boards.json) schema, mirrored entry syntax & version pins, public/private firewall, and `README.md` sync on every push/PR.
  - [`monitor.yml`](.github/workflows/monitor.yml): daily GitHub API audit verifying upstream PR review status, upstream CI checks, repo archival status, and new `taut-lang/*` release drift.

## Live Portfolio Summary ({data['updated_at']})

- **Total Tracked Boards**: **{len(boards)}** (`submitted/merged`: **{by_status.get('submitted', 0) + by_status.get('merged', 0)}**, `queued (T1 next)`: **{by_status.get('queued', 0)}**, `planned`: **{by_status.get('planned', 0)}**)
- **Balanced Coverage Across All 4 Strategic Directions**:
  - **Systems & Web**: `{by_dir.get('systems-web', 0)}` boards
  - **Formal Verification**: `{by_dir.get('formal', 0)}` boards
  - **Multi-Language / Community Reach**: `{by_dir.get('viral-pl', 0)}` boards
  - **Sub-Compilers & Runtimes**: `{by_dir.get('subcompilers', 0)}` boards

---

## 1. Live Submitted Leaderboards

{render_table(submitted, include_direction=True)}

---

## 2. Immediate T1 Submission Queue (Next 3 PRs)

{render_table(t1_queue, include_direction=True)}

---

## 3. Formal Verification Arenas (Core Differentiation)

{render_table(formal, include_direction=False)}

---

## 4. High-Reach Multi-Language Arenas (Community Visibility)

{render_table(viral, include_direction=False)}

---

## 5. Sub-Compiler & Runtime Suites (`wasmvm`, `pivot`, `gantry`, `carve`, `kova`)

{render_table(subcomp, include_direction=False)}

---

## 6. Archived / Closed Leaderboards (Excluded)

{chr(10).join(excl_lines)}

---

## Local Verification & Upstream Monitoring

```bash
# Validate registry schema, entry mirrors, pinned versions, and firewall
python3 scripts/validate_registry.py

# Verify README.md is synced with registry/boards.json
python3 scripts/sync_readme.py --check

# Audit live upstream PRs, repo archival status, and taut-lang release drift
python3 scripts/monitor_upstream.py
```
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of sync")
    args = parser.parse_args()

    data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    rendered = render_readme(data)

    if args.check:
        if not README_PATH.is_file() or README_PATH.read_text(encoding="utf-8") != rendered:
            print("FAIL: README.md is out of sync with registry/boards.json; run `python3 scripts/sync_readme.py`", file=sys.stderr)
            return 1
        print("README SYNC CHECK PASS")
        return 0

    README_PATH.write_text(rendered, encoding="utf-8")
    print(f"Wrote {README_PATH.relative_to(ROOT)} ({len(data['boards'])} boards)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
