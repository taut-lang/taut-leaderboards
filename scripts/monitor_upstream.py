#!/usr/bin/env python3
"""Monitors live upstream GitHub repos, open submission PRs, and taut-lang release drift."""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / "registry" / "boards.json"


def resolve_token() -> str | None:
    for env_key in ("GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val
    try:
        out = subprocess.check_output(["gh", "auth", "token"], stderr=subprocess.DEVNULL, text=True).strip()
        return out or None
    except Exception:
        return None


def gh_get(path: str, token: str | None) -> tuple[int, dict | list | None]:
    url = f"https://api.github.com/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "taut-leaderboards-monitor",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except Exception:
        return 0, None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fail-on-action-needed", action="store_true")
    parser.add_argument("--json-out", type=str, default="")
    args = parser.parse_args()

    token = resolve_token()
    data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    boards = data["boards"]

    report: dict = {
        "updated_at": data["updated_at"],
        "upstream_repos": [],
        "submitted_prs": [],
        "release_drift": [],
        "action_needed": [],
    }

    # 1. Check all GitHub upstream target repos are still active (not archived)
    seen_repos: set[str] = set()
    for b in boards:
        if b["upstream_host"] != "github":
            continue
        repo = b["upstream_repo"]
        if repo in seen_repos:
            continue
        seen_repos.add(repo)
        code, payload = gh_get(f"repos/{repo}", token)
        if code == 200 and isinstance(payload, dict):
            archived = bool(payload.get("archived"))
            entry = {
                "repo": repo,
                "stars": payload.get("stargazers_count"),
                "archived": archived,
                "pushed_at": (payload.get("pushed_at") or "")[:10],
            }
            report["upstream_repos"].append(entry)
            print(f"  [REPO] {repo}: ★{entry['stars']} pushed={entry['pushed_at']} archived={archived}")
            if archived:
                report["action_needed"].append(f"Upstream target {repo} has been ARCHIVED")
        else:
            print(f"  [WARN] {repo}: GitHub API HTTP {code}")

    # 2. Check all submitted/merged PRs
    for b in boards:
        if b["status"] not in {"submitted", "merged"} or not b.get("pr_repo") or not b.get("pr_number"):
            continue
        pr_repo = b["pr_repo"]
        pr_num = b["pr_number"]
        code, pr = gh_get(f"repos/{pr_repo}/pulls/{pr_num}", token)
        if code != 200 or not isinstance(pr, dict):
            print(f"  [WARN] {pr_repo}#{pr_num}: GitHub API HTTP {code}")
            continue
        state = pr.get("state")
        merged = bool(pr.get("merged"))
        mergeable = pr.get("mergeable")
        head_sha = (pr.get("head") or {}).get("sha", "")

        _, reviews = gh_get(f"repos/{pr_repo}/pulls/{pr_num}/reviews", token)
        _, comments = gh_get(f"repos/{pr_repo}/issues/{pr_num}/comments", token)
        _, checks = gh_get(f"repos/{pr_repo}/commits/{head_sha}/check-runs", token) if head_sha else (0, None)

        review_list = reviews if isinstance(reviews, list) else []
        comment_list = comments if isinstance(comments, list) else []
        check_runs = checks.get("check_runs", []) if isinstance(checks, dict) else []

        failed_checks = [
            c["name"]
            for c in check_runs
            if c.get("conclusion") in {"failure", "timed_out", "cancelled"}
        ]
        last_review_user = (review_list[-1].get("user") or {}).get("login") if review_list else None
        last_comment_user = (comment_list[-1].get("user") or {}).get("login") if comment_list else None

        pr_info = {
            "board": b["id"],
            "pr": f"{pr_repo}#{pr_num}",
            "state": "MERGED" if merged else state,
            "mergeable": mergeable,
            "reviews": len(review_list),
            "last_review_user": last_review_user,
            "comments": len(comment_list),
            "last_comment_user": last_comment_user,
            "failed_checks": failed_checks,
        }
        report["submitted_prs"].append(pr_info)
        print(
            f"  [PR]   {b['id']} ({pr_repo}#{pr_num}): state={pr_info['state']} "
            f"mergeable={mergeable} reviews={len(review_list)}(last={last_review_user}) "
            f"comments={len(comment_list)}(last={last_comment_user}) failed_checks={failed_checks}"
        )
        if merged and b["status"] != "merged":
            report["action_needed"].append(f"{pr_repo}#{pr_num} was MERGED — update registry/boards.json status to 'merged'")
        if state == "closed" and not merged:
            report["action_needed"].append(f"{pr_repo}#{pr_num} was CLOSED without merge")
        if mergeable is False:
            report["action_needed"].append(f"{pr_repo}#{pr_num} has merge conflicts")
        if failed_checks:
            report["action_needed"].append(f"{pr_repo}#{pr_num} has failed checks: {failed_checks}")
        if last_review_user and last_review_user not in {"cpunion", "github-actions[bot]"}:
            report["action_needed"].append(f"{pr_repo}#{pr_num} latest review is from @{last_review_user} — verify reply")

    # 3. Check taut-lang latest release tags vs pinned versions in submitted boards
    release_repos = {
        "taut": "taut-lang/taut",
        "kova": "taut-lang/kova",
        "taut-lean": "taut-lang/taut-lean",
        "wasmvm": "taut-lang/wasmvm",
    }
    latest_tags: dict[str, str] = {}
    for key, repo in release_repos.items():
        code, rel = gh_get(f"repos/{repo}/releases/latest", token)
        if code == 200 and isinstance(rel, dict) and rel.get("tag_name"):
            latest_tags[key] = rel["tag_name"]
            print(f"  [REL]  {repo} latest={rel['tag_name']}")

    for b in boards:
        if b["status"] not in {"submitted", "merged"}:
            continue
        for tool, pinned_ver in b["pinned_versions"].items():
            latest = latest_tags.get(tool)
            if latest and pinned_ver.startswith("v") and pinned_ver != latest:
                msg = f"board '{b['id']}' pins {tool}={pinned_ver}, but latest release is {latest}"
                report["release_drift"].append(msg)
                print(f"  [DRIFT] {msg}")

    if args.json_out:
        out_path = pathlib.Path(args.json_out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    if report["action_needed"]:
        print("\nACTION NEEDED:")
        for item in report["action_needed"]:
            print(f"  * {item}")
        if args.fail_on_action_needed:
            return 1
    else:
        print("\nMONITOR SUMMARY: all active upstreams unarchived and all submitted PRs healthy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
