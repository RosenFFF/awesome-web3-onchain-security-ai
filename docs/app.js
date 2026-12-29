(function () {
  const LAYERS = [{"code": "01 ONCHAIN", "name": "链上数据查询、索引与解码", "desc": "Dune/DefiLlama 分析平台 / 开源区块链索引器 (The Graph/Ponder/Cryo) / 多链 SDK (viem/alloy)", "cats": ["onchain-analytics-platforms", "blockchain-indexers-etl", "multichain-dev-sdks"]}, {"code": "02 SIGNALS", "name": "聪明钱追踪与链上风险预警", "desc": "钱包标签与鲸鱼异动监控 / MEV 与交易模拟执行研究", "cats": ["smart-money-whale-tracking", "mev-simulation-research"]}, {"code": "03 SECURITY", "name": "智能合约静态分析、Fuzzing 与 AI 审计", "desc": "Foundry/Hardhat 测试栈 / Slither/Aderyn/Echidna 漏洞扫描 / AI 辅助合约审计工具与数据集", "cats": ["foundry-contract-frameworks", "static-fuzzing-formal", "ai-smart-contract-auditing"]}, {"code": "04 BOUNTY", "name": "审计竞赛赏金、Web3 Agent 与合集", "desc": "Code4rena/Sherlock/Immunefi 审计竞赛与历史报告库 / Web3 AI Agent 框架 / 经典安全合集", "cats": ["audit-contests-reports", "web3-ai-agent-kits", "defi-protocol-primitives", "web3-security-awesome"]}];
  const MONEY = [{"stage": "硬核美金审计竞赛 · $1k–$100k+", "title": "Code4rena / Sherlock / Cantina 公开智能合约审计竞赛", "points": ["无需牌照与人脉，凭技术提交真实漏洞即可瓜分几十万美金奖池", "利用 Slither/Aderyn + Foundry Invariant Fuzzing + LLM 语义梳理大幅提升审阅速度"], "cat": "audit-contests-reports"}, {"stage": "链上数据看板与监控订阅", "title": "垂直赛道链上资金流向、大户异动 Telegram 告警频道", "points": ["基于 Cryo/Ponder/viem 实时解码链上事件，服务交易员与研究机构"], "cat": "smart-money-whale-tracking"}, {"stage": "Dune 分析师赏金与项目方顾问", "title": "为协议方定制 Dune 官方数据看板与代币经济监控 ($1k–$5k/单)", "points": ["高质量公开 Dune 看板天然是最强履历，海外项目方常年付费定制"], "cat": "onchain-analytics-platforms"}];
  const state = { data: null, cat: "all", q: "", type: "all", level: "all", sort: "default", view: "table" };
  const $ = (s) => document.querySelector(s);
  const esc = (v) => String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const fmtStars = (n) => n == null ? "—" : (n >= 10000 ? `${(n/1000).toFixed(1)}k` : n >= 1000 ? `${(n/1000).toFixed(2)}k` : String(n));

  function toast(msg) {
    const t = $("#toast"); t.textContent = msg; t.classList.add("show");
    clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("show"), 1800);
  }
  function copyText(txt) {
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(() => toast("已复制到剪贴板"));
    else { const ta = document.createElement("textarea"); ta.value = txt; document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove(); toast("已复制到剪贴板"); }
  }
  async function loadData() { return window.__PORTAL_DATA__ || (await fetch("catalog.json")).json(); }
  function allItems() {
    const out = []; state.data.catalog.categories.forEach((c, i) => c.items.forEach((it) => out.push({ ...it, _idx: i + 1 })));
    return out;
  }
  function filtered() {
    const q = state.q.trim().toLowerCase();
    let arr = allItems();
    if (state.cat !== "all") arr = arr.filter((x) => x.category_id === state.cat);
    if (state.type !== "all") arr = arr.filter((x) => x.resource_type === state.type);
    if (state.level !== "all") arr = arr.filter((x) => x.recommended_level === state.level);
    if (q) arr = arr.filter((x) => [x.name, x.summary, x.highlights, x.subcategory, x.category_title, x.github_repo, x.install_or_usage, ...(x.tags || [])].join(" ").toLowerCase().includes(q));
    if (state.sort === "stars") arr.sort((a, b) => (b.stars || -1) - (a.stars || -1));
    else if (state.sort === "recent") arr.sort((a, b) => (b.pushed_at || b.year_or_status || "").localeCompare(a.pushed_at || a.year_or_status || ""));
    else if (state.sort === "name") arr.sort((a, b) => a.name.localeCompare(b.name));
    return arr;
  }

  function renderTop() {
    const s = state.data.catalog.stats;
    $("#syncTxt").textContent = `同步 ${state.data.catalog.updated_at}`;
    $("#kpiGrid").innerHTML = [
      { v: s.total_items, l: "精选收录数" },
      { v: s.total_categories, l: "细分方向" },
      { v: `${(s.total_stars / 1000000).toFixed(2)}M`, l: "覆盖 Stars" },
      { v: s.future_watchlist_slots, l: "留空追踪槽" }
    ].map((k) => `<div class="kpi"><div class="kpi-v">${esc(k.v)}</div><div class="kpi-l">${esc(k.l)}</div></div>`).join("");
  }

  function renderLayers() {
    const map = Object.fromEntries(state.data.catalog.categories.map((c) => [c.category_id, c]));
    $("#clearCatBtn").hidden = state.cat === "all";
    $("#layersWrap").innerHTML = LAYERS.map((ly) => `
      <div class="layer-row">
        <div class="layer-meta"><span class="layer-code">${esc(ly.code)}</span><span class="layer-name">${esc(ly.name)}</span><span class="layer-desc">${esc(ly.desc)}</span></div>
        <div class="layer-mods">${ly.cats.map((cid) => map[cid]).filter(Boolean).map((c) => `
          <button class="mod-btn ${state.cat === c.category_id ? "active" : ""}" data-cat="${esc(c.category_id)}" type="button">
            <span class="mod-title">${esc(c.category_title)}</span>
            <span class="mod-stat">${c.item_count} 项 · ★ ${fmtStars(c.total_stars)}</span>
          </button>`).join("")}</div>
      </div>`).join("");
    $("#layersWrap").querySelectorAll(".mod-btn").forEach((b) => b.addEventListener("click", () => { state.cat = state.cat === b.dataset.cat ? "all" : b.dataset.cat; renderAll(); }));
  }

  function renderBrief() {
    const box = $("#briefBox");
    if (state.cat === "all") { box.hidden = true; return; }
    const idx = state.data.catalog.categories.findIndex((c) => c.category_id === state.cat);
    if (idx < 0) { box.hidden = true; return; }
    const c = state.data.catalog.categories[idx]; const num = String(idx + 1).padStart(2, "0");
    box.hidden = false;
    $("#briefTitle").textContent = `${num}. ${c.category_title}`;
    $("#briefSummary").textContent = c.category_summary;
    $("#briefMdLink").href = `${state.data.repo.repo_url}/blob/main/categories/${num}-${c.category_id}.md`;
    $("#briefSteps").innerHTML = (c.workflow_steps || []).map((s) => `<li>${esc(s)}</li>`).join("");
    $("#briefWatch").innerHTML = (c.future_watchlist || []).map((w) => `<li>${esc(w)}</li>`).join("");
  }

  function openModal(it) {
    $("#mType").textContent = `${it.resource_type} · ${it.category_title}`;
    $("#mTitle").textContent = it.name;
    $("#mBody").innerHTML = `
      <div class="mono">推荐度：${esc(it.recommended_level)} ｜ Stars：${it.stars != null ? it.stars.toLocaleString() : "—"} ｜ 更新：${esc(it.pushed_at || it.year_or_status || "Active")}</div>
      <p style="margin:0">${esc(it.summary)}</p>
      ${it.highlights ? `<p style="margin:0;color:var(--ink-2)"><strong>亮点与变现价值：</strong>${esc(it.highlights)}</p>` : ""}
      ${it.install_or_usage ? `<div style="background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:9px 12px;font-family:var(--font-mono);font-size:12px;display:flex;justify-content:space-between;gap:8px;align-items:center"><code>${esc(it.install_or_usage)}</code><button class="sm-btn" id="cpModal">复制</button></div>` : ""}
      <div style="display:flex;flex-wrap:wrap;gap:6px">${(it.tags || []).map((t) => `<span class="pill">${esc(t)}</span>`).join("")}</div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;padding-top:4px">
        <a class="btn-acc" href="${esc(it.url)}" target="_blank" rel="noopener">访问官方链接</a>
        ${it.github_repo ? `<a class="btn-ghost" href="https://github.com/${esc(it.github_repo)}" target="_blank" rel="noopener">GitHub (${esc(it.github_repo)})</a>` : ""}
      </div>`;
    const cb = $("#cpModal"); if (cb) cb.addEventListener("click", () => copyText(it.install_or_usage));
    $("#detailModal").hidden = false;
  }

  function renderMain(items) {
    const host = $("#mainHost");
    const hasF = state.cat !== "all" || state.q || state.type !== "all" || state.level !== "all";
    $("#resetAllBtn").hidden = !hasF;
    $("#resCount").textContent = `当前匹配 ${items.length} 条记录（总库 ${state.data.catalog.stats.total_items} 条）`;

    if (state.view === "monetize") {
      host.innerHTML = `<div class="money-grid">${MONEY.map((m) => `
        <article class="money-card">
          <div class="money-stage">${esc(m.stage)}</div>
          <h3>${esc(m.title)}</h3>
          <ul>${m.points.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
          <div><button class="btn-ghost" data-jump="${esc(m.cat)}" type="button">查看对应实操资源 →</button></div>
        </article>`).join("")}</div>`;
      host.querySelectorAll("[data-jump]").forEach((b) => b.addEventListener("click", () => { state.cat = b.dataset.jump; state.view = "table"; syncTabs(); renderAll(); }));
      return;
    }
    if (!items.length) { host.innerHTML = `<div class="money-card" style="text-align:center;color:var(--ink-3)">暂无匹配记录，请更换关键词或清除筛选。</div>`; return; }
    if (state.view === "cards") {
      host.innerHTML = `<div class="cards">${items.map((it, i) => `
        <article class="card">
          <div style="display:flex;justify-content:space-between;gap:6px"><span class="pill">${esc(it.resource_type)}</span><span class="pill ${it.recommended_level === "必看核心" ? "pill-core" : ""}">${esc(it.recommended_level)}</span></div>
          <h3><a href="${esc(it.url)}" target="_blank" rel="noopener">${esc(it.name)}</a></h3>
          <div class="mono">${esc(it.category_title)} · ${esc(it.subcategory)}</div>
          <p>${esc(it.summary)}</p>
          ${it.install_or_usage ? `<button class="copy-btn" data-cp="${esc(it.install_or_usage)}">⎘ ${esc(it.install_or_usage)}</button>` : ""}
          <div class="card-foot"><span class="mono">${it.stars != null ? `★ ${fmtStars(it.stars)}` : esc(it.author_or_org || "资源")}</span><button class="sm-btn" data-dt="${i}">详情</button></div>
        </article>`).join("")}</div>`;
    } else {
      host.innerHTML = `<div class="tbl-wrap"><table class="idx"><thead><tr><th>名称与子分类</th><th>所属方向</th><th>类型 / 推荐</th><th>Stars / 更新</th><th>核心简介与上手</th><th>详情</th></tr></thead><tbody>
        ${items.map((it, i) => `<tr>
          <td><a class="it-link" href="${esc(it.url)}" target="_blank" rel="noopener">${esc(it.name)}</a><div class="mono">${esc(it.subcategory)}${it.author_or_org ? ` · ${esc(it.author_or_org)}` : ""}</div></td>
          <td class="mono">${String(it._idx).padStart(2, "0")}. ${esc(it.category_title)}</td>
          <td><div style="display:flex;flex-direction:column;gap:4px;align-items:flex-start"><span class="pill">${esc(it.resource_type)}</span><span class="pill ${it.recommended_level === "必看核心" ? "pill-core" : ""}">${esc(it.recommended_level)}</span></div></td>
          <td class="mono"><div>${it.stars != null ? `★ ${fmtStars(it.stars)}` : "—"}</div><div>${esc(it.pushed_at || it.year_or_status || "")}</div></td>
          <td><div>${esc(it.summary)}</div>${it.install_or_usage ? `<button class="copy-btn" data-cp="${esc(it.install_or_usage)}">⎘ ${esc(it.install_or_usage)}</button>` : ""}</td>
          <td><button class="sm-btn" data-dt="${i}">详情</button></td>
        </tr>`).join("")}</tbody></table></div>`;
    }
    host.querySelectorAll("[data-cp]").forEach((b) => b.addEventListener("click", () => copyText(b.dataset.cp)));
    host.querySelectorAll("[data-dt]").forEach((b) => b.addEventListener("click", () => openModal(items[Number(b.dataset.dt)])));
  }

  function renderSlots() {
    $("#slotGrid").innerHTML = (state.data.inbox.reserved_slots || []).map((s) => `<div class="slot"><span class="mono">${esc(s.slot_id)} · ${esc(s.status)}</span><strong>${esc(s.topic)}</strong><p>${esc(s.notes)}</p></div>`).join("");
  }
  function syncTabs() { document.querySelectorAll(".vtab").forEach((b) => { const on = b.dataset.view === state.view; b.classList.toggle("active", on); b.setAttribute("aria-selected", on ? "true" : "false"); }); }
  function renderAll() { renderLayers(); renderBrief(); renderMain(filtered()); }

  async function init() {
    state.data = await loadData();
    const types = Array.from(new Set(allItems().map((x) => x.resource_type))).sort();
    $("#typeSelect").innerHTML = `<option value="all">全部类型 (${types.length})</option>` + types.map((t) => `<option value="${esc(t)}">${esc(t)}</option>`).join("");
    const m = location.hash.match(/cat=([a-z0-9-]+)/i);
    if (m && state.data.catalog.categories.some((c) => c.category_id === m[1])) state.cat = m[1];
    renderTop(); renderSlots(); renderAll();
    $("#searchInput").addEventListener("input", (e) => { state.q = e.target.value; renderMain(filtered()); });
    $("#typeSelect").addEventListener("change", (e) => { state.type = e.target.value; renderMain(filtered()); });
    $("#levelSelect").addEventListener("change", (e) => { state.level = e.target.value; renderMain(filtered()); });
    $("#sortSelect").addEventListener("change", (e) => { state.sort = e.target.value; renderMain(filtered()); });
    document.querySelectorAll(".vtab").forEach((b) => b.addEventListener("click", () => { state.view = b.dataset.view; syncTabs(); renderMain(filtered()); }));
    $("#clearCatBtn").addEventListener("click", () => { state.cat = "all"; renderAll(); });
    $("#briefCloseBtn").addEventListener("click", () => { state.cat = "all"; renderAll(); });
    $("#resetHome").addEventListener("click", (e) => { e.preventDefault(); state.cat = "all"; renderAll(); });
    $("#resetAllBtn").addEventListener("click", () => { state.cat = "all"; state.q = ""; state.type = "all"; state.level = "all"; $("#searchInput").value = ""; $("#typeSelect").value = "all"; $("#levelSelect").value = "all"; renderAll(); });
    $("#mClose").addEventListener("click", () => { $("#detailModal").hidden = true; });
    $("#detailModal").addEventListener("click", (e) => { if (e.target === $("#detailModal")) $("#detailModal").hidden = true; });
    document.addEventListener("keydown", (e) => { if (e.key === "/" && document.activeElement !== $("#searchInput")) { e.preventDefault(); $("#searchInput").focus(); } else if (e.key === "Escape") $("#detailModal").hidden = true; });
  }
  init();
})();
