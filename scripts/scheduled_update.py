#!/usr/bin/env python3
"""GitHub Actions 定时自动更新引擎：
1. 批量通过 GitHub GraphQL API 刷新 data/catalog.json 中全部已收录仓库的实时 Stars/Forks/pushedAt/archived 状态；
2. 按 data/watch_queries.json 巡检 GitHub 新晋高星开源项目，自动写入 data/pending_inbox.json 待审核留空池；
3. 调用 scripts/render_docs.py 重建全部 Markdown 文档与 docs/ 可视化门户数据；
4. 自动在 CHANGELOG.md 记录本次同步摘要。
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW_ISO = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def api_request(url: str, payload: dict | None = None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-knowledge-hub-updater",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def refresh_github_metadata(repos: list[str]) -> dict[str, dict]:
    if not TOKEN or not repos:
        return {}
    found: dict[str, dict] = {}
    batch_size = 35
    for i in range(0, len(repos), batch_size):
        batch = repos[i : i + batch_size]
        fields = []
        alias_map = {}
        for idx, full in enumerate(batch):
            if "/" not in full:
                continue
            owner, name = full.split("/", 1)
            alias = f"r{idx}"
            alias_map[alias] = full
            fields.append(
                f'{alias}: repository(owner: "{owner}", name: "{name}") {{ '
                "nameWithOwner url stargazerCount forkCount isArchived pushedAt "
                "primaryLanguage { name } licenseInfo { spdxId } }"
            )
        if not fields:
            continue
        query = "query { " + " ".join(fields) + " }"
        try:
            res = api_request("https://api.github.com/graphql", {"query": query})
        except Exception as exc:
            print(f"[WARN] GraphQL batch failed: {exc}", file=sys.stderr)
            continue
        data = res.get("data") or {}
        for alias, orig in alias_map.items():
            node = data.get(alias)
            if node and node.get("nameWithOwner"):
                found[orig.lower()] = {
                    "nameWithOwner": node["nameWithOwner"],
                    "stars": node.get("stargazerCount", 0),
                    "forks": node.get("forkCount", 0),
                    "language": (node.get("primaryLanguage") or {}).get("name") or "",
                    "license": (node.get("licenseInfo") or {}).get("spdxId") or "",
                    "pushed_at": (node.get("pushedAt") or "")[:10],
                    "archived": bool(node.get("isArchived", False)),
                }
    return found


def discover_new_candidates(existing_repos: set[str], queries: list[dict], existing_inbox: list[dict]) -> list[dict]:
    known = set(existing_repos) | {x.get("github_repo", "").lower() for x in existing_inbox}
    discovered: list[dict] = []
    for q in queries:
        qs = urllib.parse.urlencode({"q": q["query"], "sort": "stars", "order": "desc", "per_page": 8})
        url = f"https://api.github.com/search/repositories?{qs}"
        try:
            res = api_request(url)
        except Exception as exc:
            print(f"[WARN] Search query failed ({q['label']}): {exc}", file=sys.stderr)
            continue
        for item in res.get("items", []):
            full = (item.get("full_name") or "").strip()
            if not full or full.lower() in known:
                continue
            known.add(full.lower())
            discovered.append({
                "name": item.get("name") or full,
                "github_repo": full,
                "url": item.get("html_url") or f"https://github.com/{full}",
                "stars": item.get("stargazers_count", 0),
                "language": item.get("language") or "",
                "summary": (item.get("description") or "暂无简介").strip(),
                "target_category": q.get("target_category", ""),
                "source_query": q.get("label", ""),
                "discovered_at": TODAY,
                "status": "pending_review",
            })
            if len(discovered) >= 12:
                return discovered
    return discovered


def append_changelog(old_stars: int, new_stars: int, total_items: int, new_candidates: int) -> None:
    cl_path = ROOT / "CHANGELOG.md"
    existing = cl_path.read_text(encoding="utf-8") if cl_path.exists() else "# 更新日志 (Changelog)\n\n"
    delta = new_stars - old_stars
    sign = "+" if delta >= 0 else ""
    entry = (
        f"## [{TODAY}] 定时自动同步\n\n"
        f"- 刷新全量开源仓库元数据：当前收录 **{total_items}** 条，覆盖总 Stars **{new_stars:,}**（{sign}{delta:,}）。\n"
        f"- 增量巡检新发现候选项目：**{new_candidates}** 条（已归档至 `data/pending_inbox.json` 与 `BACKLOG.md` 待审核区）。\n\n"
    )
    marker = "<!-- AUTO_LOG_ANCHOR -->"
    if marker in existing:
        updated = existing.replace(marker, f"{marker}\n\n{entry}", 1)
    else:
        updated = existing.rstrip() + "\n\n" + entry
    cl_path.write_text(updated, encoding="utf-8")


def main() -> None:
    catalog_path = DATA_DIR / "catalog.json"
    inbox_path = DATA_DIR / "pending_inbox.json"
    watch_path = DATA_DIR / "watch_queries.json"

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    inbox = json.loads(inbox_path.read_text(encoding="utf-8"))
    watch_queries = json.loads(watch_path.read_text(encoding="utf-8"))

    old_stars = catalog.get("stats", {}).get("total_stars", 0)
    all_repos = sorted({
        item["github_repo"]
        for cat in catalog["categories"]
        for item in cat.get("items", [])
        if item.get("github_repo")
    })

    meta = refresh_github_metadata(all_repos)
    refreshed = 0
    for cat in catalog["categories"]:
        for item in cat.get("items", []):
            gh = (item.get("github_repo") or "").lower()
            if gh and gh in meta:
                m = meta[gh]
                item["github_repo"] = m["nameWithOwner"]
                item["stars"] = m["stars"]
                item["forks"] = m["forks"]
                if m["language"]:
                    item["language"] = m["language"]
                if m["license"]:
                    item["license"] = m["license"]
                if m["pushed_at"]:
                    item["pushed_at"] = m["pushed_at"]
                item["archived"] = m["archived"]
                item["github_verified"] = True
                refreshed += 1

    new_cands = discover_new_candidates(
        {r.lower() for r in all_repos},
        watch_queries,
        inbox.get("auto_discovered", []),
    )
    if new_cands:
        inbox["auto_discovered"] = (new_cands + inbox.get("auto_discovered", []))[:60]
        inbox["last_scan_at"] = NOW_ISO
        inbox_path.write_text(json.dumps(inbox, ensure_ascii=False, indent=2), encoding="utf-8")

    catalog["updated_at"] = TODAY
    catalog["updated_at_iso"] = NOW_ISO
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

    # Re-render all Markdown docs and frontend visualization bundle
    subprocess.run([sys.executable, str(ROOT / "scripts" / "render_docs.py")], check=True)

    reloaded = json.loads(catalog_path.read_text(encoding="utf-8"))
    new_stars = reloaded["stats"]["total_stars"]
    total_items = reloaded["stats"]["total_items"]
    if refreshed > 0 or new_cands:
        append_changelog(old_stars, new_stars, total_items, len(new_cands))
    print(f"[scheduled_update] Refreshed {refreshed} repos, discovered {len(new_cands)} new candidates, total_stars={new_stars:,}.")


if __name__ == "__main__":
    main()
