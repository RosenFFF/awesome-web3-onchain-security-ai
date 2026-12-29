#!/usr/bin/env python3
"""从 data/catalog.json、data/pending_inbox.json 与 data/repo_config.json 确定性生成全套文档与可视化数据。"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CAT_DIR = ROOT / "categories"
DOCS_DIR = ROOT / "docs"

ALLOWED_MERMAID_PREFIXES = (
    "flowchart", "graph", "sequenceDiagram", "stateDiagram", "classDiagram",
    "erDiagram", "mindmap", "timeline", "xychart-beta", "pie"
)


def md_cell(text: str, max_len: int = 0) -> str:
    if text is None:
        return ""
    s = str(text).replace("\r\n", " ").replace("\n", " ").replace("|", "\\|").strip()
    s = re.sub(r"\s{2,}", " ", s)
    if max_len and len(s) > max_len:
        s = s[: max_len - 1].rstrip() + "…"
    return s


def fmt_stars(stars) -> str:
    if stars is None:
        return "—"
    if stars >= 10000:
        return f"⭐ {stars / 1000:.1f}k"
    if stars >= 1000:
        return f"⭐ {stars / 1000:.2f}k"
    return f"⭐ {stars:,}"


def sanitize_mermaid(raw: str) -> str:
    if not raw:
        return ""
    text = raw.strip()
    text = re.sub(r"^```(?:mermaid)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return ""
    first = lines[0].strip()
    if not any(first.startswith(p) for p in ALLOWED_MERMAID_PREFIXES):
        return ""
    return "\n".join(lines)


def render_category_page(idx: int, cat: dict, repo_cfg: dict, pending_for_cat: list[dict]) -> str:
    num = f"{idx:02d}"
    lines: list[str] = []
    lines.append(f"# {num}. {cat['category_title']}")
    lines.append("")
    lines.append(
        f"[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · "
        f"[🌐 在线可视化门户]({repo_cfg['pages_url']}#cat={cat['category_id']}) · "
        f"[📥 待补充留空区](../BACKLOG.md)"
    )
    lines.append("")
    lines.append(f"> {cat['category_summary']}")
    lines.append("")
    lines.append(
        f"**本专题统计**：收录 **{cat['item_count']}** 条精选资源 ｜ "
        f"GitHub 累计 **{cat['total_stars']:,}** Stars ｜ "
        f"预留追踪槽位 **{len(cat.get('future_watchlist', []))}** 个"
    )
    lines.append("")

    # 深度综述
    if cat.get("overview_markdown"):
        lines.append("## 🧭 专题深度综述与选型指南")
        lines.append("")
        lines.append(cat["overview_markdown"].strip())
        lines.append("")

    # 实操步骤
    steps = cat.get("workflow_steps") or []
    if steps:
        lines.append("## ⚡ 实操落地路线")
        lines.append("")
        for s_i, step in enumerate(steps, 1):
            lines.append(f"{s_i}. {step}")
        lines.append("")

    # 专属 Mermaid 架构图
    mermaid = sanitize_mermaid(cat.get("mermaid_diagram", ""))
    if mermaid:
        lines.append("## 🗺️ 领域生态图谱")
        lines.append("")
        lines.append("```mermaid")
        lines.append(mermaid)
        lines.append("```")
        lines.append("")

    # 分类全量索引表
    lines.append(f"## 📚 精选索引表（共 {cat['item_count']} 条）")
    lines.append("")
    lines.append("| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |")
    lines.append("| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |")
    for item_i, item in enumerate(cat.get("items", []), 1):
        name_md = f"[**{md_cell(item['name'])}**]({item['url']})"
        if item.get("github_repo") and f"github.com/{item['github_repo'].lower()}" not in item["url"].lower():
            name_md += f" ([GitHub](https://github.com/{item['github_repo']}))"
        star_str = fmt_stars(item.get("stars"))
        if item.get("pushed_at"):
            star_str += f"<br><sub>{item['pushed_at']}</sub>"
        elif item.get("year_or_status"):
            star_str += f"<br><sub>{md_cell(item['year_or_status'], 20)}</sub>"
        desc = md_cell(item.get("summary", ""), 140)
        if item.get("highlights"):
            desc += f"<br><sub>💡 {md_cell(item['highlights'], 95)}</sub>"
        usage = f"`{md_cell(item['install_or_usage'], 70)}`" if item.get("install_or_usage") else "—"
        lines.append(
            f"| {item_i} | {name_md} | {md_cell(item.get('subcategory', ''))} | "
            f"`{md_cell(item.get('resource_type', ''))}` | {md_cell(item.get('recommended_level', ''))} | "
            f"{star_str} | {desc} | {usage} |"
        )
    lines.append("")

    # 留空扩展区
    lines.append("## 📥 未来更新留空区 & 重点追踪方向")
    lines.append("")
    lines.append("以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：")
    lines.append("")
    for slot in cat.get("future_watchlist", []):
        lines.append(f"- [ ] {slot}")
    lines.append("")

    if pending_for_cat:
        lines.append("### 🤖 定时任务自动发现的待审核候选")
        lines.append("")
        lines.append("| 仓库 | Stars | 语言 | 发现日期 | 简介 |")
        lines.append("| :--- | :-: | :--- | :-: | :--- |")
        for cand in pending_for_cat[:15]:
            lines.append(
                f"| [{md_cell(cand['name'])}]({cand['url']}) | {fmt_stars(cand.get('stars'))} | "
                f"{md_cell(cand.get('language') or '—')} | {md_cell(cand.get('discovered_at', ''))} | "
                f"{md_cell(cand.get('summary', ''), 120)} |"
            )
        lines.append("")

    lines.append("### ✍️ 手动留空占位槽（可直接复制扩充）")
    lines.append("")
    lines.append("| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |")
    lines.append("| :--- | :--- | :--- | :--- | :--- | :-: |")
    lines.append("| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |")
    lines.append("| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |")
    lines.append("")
    return "\n".join(lines)


def render_readme(catalog: dict, repo_cfg: dict, inbox: dict) -> str:
    stats = catalog["stats"]
    repo_full = f"{repo_cfg['owner']}/{repo_cfg['repo_name']}"
    pages_url = repo_cfg["pages_url"]
    pending_auto = inbox.get("auto_discovered", [])
    reserved_slots = inbox.get("reserved_slots", [])

    lines: list[str] = []
    lines.append(f"# {repo_cfg['title']}")
    lines.append("")
    lines.append(f"> {repo_cfg['subtitle']}")
    lines.append("")
    lines.append(
        f"[![Interactive Portal](https://img.shields.io/badge/🌐_在线交互式可视化门户-GitHub_Pages-1B4DFF?style=for-the-badge)]({pages_url}) "
        f"[![Items](https://img.shields.io/badge/精选收录-{stats['total_items']}_条-0D9488?style=for-the-badge)](#完整分类索引表) "
        f"[![Stars](https://img.shields.io/badge/覆盖_GitHub_Stars-{stats['total_stars']:,}-D97706?style=for-the-badge)](INDEX.md) "
        f"[![Auto Update](https://img.shields.io/github/actions/workflow/status/{repo_full}/scheduled-update.yml?style=for-the-badge&label=定时自动更新)](https://github.com/{repo_full}/actions/workflows/scheduled-update.yml) "
        f"[![License: MIT](https://img.shields.io/badge/License-MIT-475569?style=for-the-badge)](LICENSE)"
    )
    lines.append("")
    lines.append(f"**最后同步日期**：`{catalog['updated_at']}` ｜ **GitHub 已核验开源项目**：`{stats['verified_github_items']}` 个 ｜ **未来追踪留空槽位**：`{stats['future_watchlist_slots']}` 个 ｜ **自动更新频率**：每周一 10:00 (UTC+8) 自动同步")
    lines.append("")
    lines.append("## 🌐 快速入口")
    lines.append("")
    lines.append(f"- **交互式可视化门户**：👉 [{pages_url}]({pages_url})（支持全文搜索、多维筛选、统计图表、索引表/卡片/架构视图切换与一键复制；本地 clone 后直接双击 `docs/index.html` 同样可用）")
    lines.append("- **一页全量索引大表**：👉 [INDEX.md](INDEX.md)（全部条目扁平汇总，方便 `Ctrl+F` 极速检索）")
    lines.append("- **未来留空扩展与定时发现池**：👉 [BACKLOG.md](BACKLOG.md)（预留更新槽位 + 定时巡检候选队列）")
    lines.append("- **更新日志与贡献指南**：👉 [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md)")
    lines.append("")

    # 全景 Mermaid 图
    lines.append("## 🗺️ 知识体系全景架构")
    lines.append("")
    lines.append("```mermaid")
    lines.append(repo_cfg["overview_mermaid"].strip())
    lines.append("```")
    lines.append("")

    # 12 大分类总览导航表
    lines.append("## 🗂️ 12 大核心方向分类总览")
    lines.append("")
    lines.append("| 编号 | 分类方向 | 精选数 | 累计 Stars | 核心定位 | 深度专题文档 | 留空槽位 |")
    lines.append("| :-: | :--- | :-: | :-: | :--- | :-: | :-: |")
    for idx, cat in enumerate(catalog["categories"], 1):
        num = f"{idx:02d}"
        cat_file = f"categories/{num}-{cat['category_id']}.md"
        anchor = f"#cat-{num}-{cat['category_id']}"
        lines.append(
            f"| {num} | [**{md_cell(cat['category_title'])}**]({anchor}) | **{cat['item_count']}** | "
            f"{fmt_stars(cat['total_stars'])} | {md_cell(cat['category_summary'], 88)} | "
            f"[专题指南 →]({cat_file}) | {len(cat.get('future_watchlist', []))} 项 |"
        )
    lines.append("")

    # 完整分类索引表（每个分类展示完整精选表格 + 留空区链接）
    lines.append("## 📑 完整分类索引表")
    lines.append("")
    lines.append("> 💡 提示：点击每个分类标题后的 **「深度综述与图谱」** 可阅读该方向的系统方法论、选型对比、实操路线与专属 Mermaid 图。")
    lines.append("")

    for idx, cat in enumerate(catalog["categories"], 1):
        num = f"{idx:02d}"
        cat_file = f"categories/{num}-{cat['category_id']}.md"
        lines.append(f"<a id=\"cat-{num}-{cat['category_id']}\"></a>")
        lines.append("")
        lines.append(f"### {num}. {cat['category_title']}（{cat['item_count']} 条）")
        lines.append("")
        lines.append(f"> {cat['category_summary']} ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →]({cat_file})")
        lines.append("")
        lines.append("| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |")
        lines.append("| :--- | :--- | :--- | :-: | :-: | :--- |")
        for item in cat.get("items", []):
            name_md = f"[**{md_cell(item['name'])}**]({item['url']})"
            lines.append(
                f"| {name_md} | {md_cell(item.get('subcategory', ''))} | "
                f"`{md_cell(item.get('resource_type', ''))}` | {md_cell(item.get('recommended_level', ''))} | "
                f"{fmt_stars(item.get('stars'))} | {md_cell(item.get('summary', ''), 125)} |"
            )
        lines.append("")
        lines.append(
            f"<details><summary>📥 本分类预留更新槽位（{len(cat.get('future_watchlist', []))} 项待追踪，点击展开）</summary>\n"
        )
        for slot in cat.get("future_watchlist", []):
            lines.append(f"- [ ] {slot}")
        lines.append("\n</details>")
        lines.append("")

    # 未来留空与定时更新说明
    lines.append("## 🗓️ 未来更新留空区与定时自动更新机制")
    lines.append("")
    lines.append("### 1. 预留重点扩充槽位（Reserved Slots）")
    lines.append("")
    lines.append("| 槽位编号 | 所属分类 | 预留主题 | 状态 | 备注 |")
    lines.append("| :--- | :--- | :--- | :-: | :--- |")
    for s in reserved_slots:
        lines.append(
            f"| `{s['slot_id']}` | `{s['category']}` | {md_cell(s['topic'])} | "
            f"🟡 {md_cell(s['status'])} | {md_cell(s['notes'])} |"
        )
    lines.append("")
    lines.append(f"当前待审核自动发现候选数：**{len(pending_auto)}** 条（详见 [BACKLOG.md](BACKLOG.md) 与 `data/pending_inbox.json`）。")
    lines.append("")
    lines.append("### 2. GitHub Actions 定时自动更新流水线")
    lines.append("")
    lines.append("本仓库内置完整的自动化巡检与文档重渲染管线，无需人工手动维护数据：")
    lines.append("")
    lines.append("1. **定时触发**：`.github/workflows/scheduled-update.yml` 每周一 `02:00 UTC`（北京时间 `10:00`）自动运行，也可在 GitHub Actions 页面一键点击 **Run workflow** 手动触发。")
    lines.append("2. **元数据保鲜**：`scripts/scheduled_update.py` 通过 GitHub GraphQL API 批量刷新 `data/catalog.json` 中全部开源仓库的最新 Stars、Forks、最近推送日期与归档状态。")
    lines.append("3. **增量趋势发现**：按 `data/watch_queries.json` 中的关键词检索新晋高星项目，自动去重后写入 `data/pending_inbox.json` 留空候选池，绝不破坏已精选主表结构。")
    lines.append("4. **文档与可视化同步**：自动调用 `scripts/render_docs.py` 重新渲染 `README.md`、`INDEX.md`、`BACKLOG.md`、`categories/*.md` 与 `docs/` 数据，并触发 GitHub Pages 自动部署。")
    lines.append("")
    lines.append("```bash")
    lines.append("# 本地一键重渲染全部 Markdown 文档与可视化门户数据")
    lines.append("python scripts/render_docs.py")
    lines.append("```")
    lines.append("")
    lines.append("## 📄 License")
    lines.append("")
    lines.append("本项目采用 [MIT License](LICENSE) 开源，欢迎 Star、Fork 或通过 [Issue 表单](.github/ISSUE_TEMPLATE/submit-resource.yml) 提交优质新资源。")
    lines.append("")
    return "\n".join(lines)


def render_index(catalog: dict, repo_cfg: dict) -> str:
    stats = catalog["stats"]
    lines: list[str] = []
    lines.append(f"# 📋 全量索引总表 — {repo_cfg['title']}")
    lines.append("")
    lines.append(
        f"[← 返回 README](README.md) · [🌐 在线可视化门户]({repo_cfg['pages_url']}) · "
        f"[📥 留空与待研清单](BACKLOG.md)"
    )
    lines.append("")
    lines.append(
        f"> 更新于 `{catalog['updated_at']}` ｜ 共 **{stats['total_items']}** 条精选记录 ｜ "
        f"按 `Ctrl+F` 可快速全局检索任意关键词、作者、标签或仓库名。"
    )
    lines.append("")
    lines.append("| # | 所属方向 | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars | 最近更新 | 核心简介 |")
    lines.append("| :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :--- |")
    seq = 1
    for idx, cat in enumerate(catalog["categories"], 1):
        cat_short = f"{idx:02d}. {md_cell(cat['category_title'])}"
        for item in cat.get("items", []):
            name_md = f"[**{md_cell(item['name'])}**]({item['url']})"
            updated = item.get("pushed_at") or item.get("year_or_status") or "—"
            lines.append(
                f"| {seq} | {cat_short} | {name_md} | {md_cell(item.get('subcategory', ''))} | "
                f"`{md_cell(item.get('resource_type', ''))}` | {md_cell(item.get('recommended_level', ''))} | "
                f"{fmt_stars(item.get('stars'))} | {md_cell(updated, 16)} | {md_cell(item.get('summary', ''), 110)} |"
            )
            seq += 1
    lines.append("| `TBD` | `<!-- 留空扩展行 -->` | `<!-- 待补充资源名称 -->` | — | — | — | — | — | 预留未来追加条目槽位 |")
    lines.append("")
    return "\n".join(lines)


def render_backlog(catalog: dict, repo_cfg: dict, inbox: dict) -> str:
    lines: list[str] = []
    lines.append(f"# 📥 未来更新留空区与定时发现池 — {repo_cfg['title']}")
    lines.append("")
    lines.append(f"[← 返回 README](README.md) · [📋 全量索引表](INDEX.md) · [🌐 在线可视化门户]({repo_cfg['pages_url']})")
    lines.append("")
    lines.append(f"> 最后同步时间：`{catalog['updated_at']}`。本文件用于集中管理后续新增条目、各方向追踪清单以及每周 GitHub Actions 自动发现的新项目候选。")
    lines.append("")

    lines.append("## 1. 顶层预留主题槽位（Reserved Slots）")
    lines.append("")
    lines.append("| 槽位 ID | 目标分类 | 预留扩展方向 | 当前状态 | 说明 |")
    lines.append("| :--- | :--- | :--- | :-: | :--- |")
    for s in inbox.get("reserved_slots", []):
        lines.append(
            f"| `{s['slot_id']}` | `{s['category']}` | {md_cell(s['topic'])} | "
            f"🟡 {md_cell(s['status'])} | {md_cell(s['notes'])} |"
        )
    lines.append("")

    lines.append("## 2. 定时巡检自动发现候选池（Auto-Discovered Inbox）")
    lines.append("")
    auto_items = inbox.get("auto_discovered", [])
    if auto_items:
        lines.append("| 仓库 | 推荐归类 | Stars | 语言 | 发现日期 | 简介 | 审核状态 |")
        lines.append("| :--- | :--- | :-: | :--- | :-: | :--- | :-: |")
        for cand in auto_items:
            lines.append(
                f"| [**{md_cell(cand['name'])}**]({cand['url']}) | `{md_cell(cand.get('target_category', ''))}` | "
                f"{fmt_stars(cand.get('stars'))} | {md_cell(cand.get('language') or '—')} | "
                f"{md_cell(cand.get('discovered_at', ''))} | {md_cell(cand.get('summary', ''), 110)} | "
                f"`{md_cell(cand.get('status', 'pending_review'))}` |"
            )
    else:
        lines.append("> 🟢 当前候选池为空。每周一定时工作流（或手动运行 `scheduled-update.yml`）会自动将新发现的高星项目填充到此处与 `data/pending_inbox.json`。")
    lines.append("")

    lines.append("## 3. 手动快速录入模板（复制到 `data/catalog.json` 对应分类后运行 `python scripts/render_docs.py`）")
    lines.append("")
    lines.append("```json")
    lines.append(json.dumps({
        "id": "custom-01",
        "name": "待补充项目或文章名称",
        "url": "https://github.com/owner/repo",
        "github_repo": "owner/repo",
        "category_id": catalog["categories"][0]["category_id"],
        "category_title": catalog["categories"][0]["category_title"],
        "subcategory": "子分类名",
        "resource_type": "GitHub Repo",
        "summary": "一句话清晰说明核心价值与适用场景",
        "highlights": "关键亮点或实测指标",
        "tags": ["Tag1", "Tag2"],
        "author_or_org": "作者或机构",
        "year_or_status": "2026",
        "install_or_usage": "可选安装命令或入口",
        "recommended_level": "强烈推荐"
    }, ensure_ascii=False, indent=2))
    lines.append("```")
    lines.append("")

    lines.append("## 4. 12 大分类细分追踪清单（Watchlist）")
    lines.append("")
    for idx, cat in enumerate(catalog["categories"], 1):
        lines.append(f"### {idx:02d}. {cat['category_title']}")
        lines.append("")
        for slot in cat.get("future_watchlist", []):
            lines.append(f"- [ ] {slot}")
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    catalog = json.loads((DATA_DIR / "catalog.json").read_text(encoding="utf-8"))
    repo_cfg = json.loads((DATA_DIR / "repo_config.json").read_text(encoding="utf-8"))
    inbox_path = DATA_DIR / "pending_inbox.json"
    inbox = json.loads(inbox_path.read_text(encoding="utf-8")) if inbox_path.exists() else {"reserved_slots": [], "auto_discovered": []}

    # Recompute stats accurately
    total_items = 0
    verified_gh = 0
    total_stars = 0
    watch_slots = 0
    for cat in catalog["categories"]:
        items = cat.get("items", [])
        cat["item_count"] = len(items)
        cat["total_stars"] = sum(i.get("stars") or 0 for i in items)
        total_items += len(items)
        verified_gh += sum(1 for i in items if i.get("github_verified"))
        total_stars += cat["total_stars"]
        watch_slots += len(cat.get("future_watchlist", []))

    catalog["stats"] = {
        "total_categories": len(catalog["categories"]),
        "total_items": total_items,
        "verified_github_items": verified_gh,
        "total_stars": total_stars,
        "future_watchlist_slots": watch_slots,
        "pending_candidates": len(inbox.get("auto_discovered", [])),
    }
    (DATA_DIR / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

    CAT_DIR.mkdir(parents=True, exist_ok=True)
    auto_by_cat: dict[str, list[dict]] = {}
    for cand in inbox.get("auto_discovered", []):
        auto_by_cat.setdefault(cand.get("target_category", ""), []).append(cand)

    for idx, cat in enumerate(catalog["categories"], 1):
        num = f"{idx:02d}"
        out_path = CAT_DIR / f"{num}-{cat['category_id']}.md"
        out_path.write_text(
            render_category_page(idx, cat, repo_cfg, auto_by_cat.get(cat["category_id"], [])),
            encoding="utf-8",
        )

    (ROOT / "README.md").write_text(render_readme(catalog, repo_cfg, inbox), encoding="utf-8")
    (ROOT / "INDEX.md").write_text(render_index(catalog, repo_cfg), encoding="utf-8")
    (ROOT / "BACKLOG.md").write_text(render_backlog(catalog, repo_cfg, inbox), encoding="utf-8")

    # Sync frontend visualization data bundle
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    bundle = {
        "repo": repo_cfg,
        "catalog": catalog,
        "inbox": inbox,
    }
    (DOCS_DIR / "catalog.json").write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    js_payload = "window.__PORTAL_DATA__ = " + json.dumps(bundle, ensure_ascii=False) + ";\n"
    (DOCS_DIR / "data.js").write_text(js_payload, encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[render_docs] Rendered {repo_cfg['repo_name']}: {total_items} items across {len(catalog['categories'])} categories.")


if __name__ == "__main__":
    main()
