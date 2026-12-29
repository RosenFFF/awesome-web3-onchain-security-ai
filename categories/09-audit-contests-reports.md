# 09. Web3 公开审计竞赛平台、Immunefi 赏金与历史真实漏洞库

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=audit-contests-reports) · [📥 待补充留空区](../BACKLOG.md)

> 系统梳理全球 Web3 公开智能合约审计竞赛平台（Code4rena、Sherlock、Cantina、CodeHawks、Hats Finance）、主流合规漏洞赏金平台（Immunefi、HackenProof）、全网历史审计报告搜索引擎与 MCP 工具（Solodit 生态及头部审计机构开源报告库），以及基于 Foundry 的历年真实黑客攻击沙箱复现与白帽训练体系（DeFiHackLabs、Rekt News、Damn Vulnerable DeFi）。

**本专题统计**：收录 **22** 条精选资源 ｜ GitHub 累计 **19,131** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 一、全球 Web3 安全审计竞赛与漏洞赏金生态格局
随着多链流动性聚合与模块化 DeFi 可组合性的持续加深，单一封闭式的传统安全审计已难以覆盖动态演化的复杂攻击面。当前主流 Web3 协议普遍建立起**“研发期靶场与内测 → 上线前公开众包审计竞赛 → 主网运行期持续漏洞赏金”**的三层纵深防御闭环：
1. **公开众包审计竞赛（Competitive Audits）**：以 **Code4rena**、**Sherlock**、**Cantina (Spearbit)** 与 **CodeHawks (Cyfrin)** 为核心阵地，通过确定性奖金池与基于严重度/唯一性的博弈分配算法，在上线前集中调动全球数百名白帽研究员开展高强度并行代码审查。其中 Sherlock 深度融合链上黑客赔付保险机制，Cantina 打通顶尖驻场专家（Spearbit）与公开赛制的分级联动，CodeHawks 则通过 First Flights 构建了平滑的新人实战晋升阶梯。
2. **主网合规漏洞赏金与限时联合演练（Bug Bounty & Attackathons）**：以 **Immunefi**、**HackenProof** 与去中心化金库 **Hats Finance** 为代表，为已部署主网协议提供最高达千万美元级的合规白帽披露通道（遵循风险资金上限 10% 定价惯例），并通过 **Attackathon** 模式推动核心基础设施的大规模限时压力审计。

### 二、历史高危报告搜索引擎与 Foundry 沙箱复现体系
历史漏洞特征库是白帽审计员与协议架构师最核心的知识护城河：
- **全网历史报告结构化检索**：**Solodit** 聚合各大公开竞赛平台以及 **Spearbit**、**Trail of Bits**、**Pashov Audit Group**、**Cyfrin**、**QuillAudits** 等机构的逾 5 万条真实高/中危漏洞报告，支持按协议赛道与根因标签秒级定位同构历史缺陷。
- **真实安全事件工程化复现**：**DeFiHackLabs** 与 **DeFiVulnLabs** 依托 Foundry 主网状态分叉（Mainnet Forking）技术，将 **Rekt News** 与 **SlowMist Hacked** 归档的历年真实黑客事件转化为本地隔离沙箱内一键可重放的测试脚本，使研发与防御团队能够逐帧剖析 EVM 调用栈并验证补丁有效性。

### 三、MCP 协议与人机协同审计新工作流
现代智能合约审计正快速迈向人机协同：研究员通过 **Claudit (`marchev/claudit`)** 等 Solodit MCP Server 及 **Solodit API Skill**，将海量历史审计报告无缝接入本地 IDE，在严格遵守项目授权范围的前提下，大幅提升业务逻辑交叉比对、不变量设计与边界条件推演的覆盖效率。

## ⚡ 实操落地路线

1. 阶段一（底层内功与靶场通关）：系统完成 Cyfrin 安全审计全栈课程，在本地 Foundry 环境中独立通关 Damn Vulnerable DeFi v4 与 DeFiVulnLabs 40+ 典型漏洞实训关卡。
2. 阶段二（真实事故复盘与模式积累）：结合 Rekt News 深度复盘与 SlowMist Hacked 攻击分类，在本地隔离分叉沙箱中逐行调试运行 DeFiHackLabs 历年真实攻击复现脚本，建立协议威胁直觉。
3. 阶段三（审计前同构漏洞情报检索）：参与新项目审计前，使用 Solodit（或 IDE 内置的 Claudit MCP Server）及 Spearbit/Pashov 开源报告库，按目标协议赛道（如 ERC4626、借贷、跨链桥、预言机）拉取历史高危案例建立专属排查清单。
4. 阶段四（授权公开审计竞赛实战）：从 CodeHawks First Flights 入门，逐步进阶至 Code4rena、Sherlock 与 Cantina 正式公开竞赛，结合手工逐行审查与 Foundry 不变量模糊测试（Stateful Fuzzing）挖掘深层业务逻辑缺陷。
5. 阶段五（主网赏金合规披露与修复验证）：针对 Immunefi 或 HackenProof 授权范围内的主网资产，严禁在生产主网执行任何破坏性测试，仅在本地主网分叉沙箱编写可验证 PoC 并附带完整修复补丁建议，通过官方加密通道执行负责任披露（Responsible Disclosure）。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    A["1. 基础课程与靶场实训 (Cyfrin Course / Damn Vulnerable DeFi)"] --> B["2. 历史漏洞检索与本地沙箱复现 (Solodit / DeFiHackLabs / Rekt News)"]
    B --> C["3. 上线前公开审计竞赛 (Code4rena / Sherlock / Cantina / CodeHawks)"]
    C --> D["4. 权威评审与开源报告沉淀 (Spearbit / Trail of Bits / Pashov)"]
    D --> B
    C --> E["5. 主网持续漏洞赏金与联合演练 (Immunefi / HackenProof / Hats)"]
    F["AI 辅助历史案例检索 (Solodit MCP / Agent Skill)"] -.-> B
    F -.-> C
```

## 📚 精选索引表（共 22 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**DeFiHackLabs**](https://github.com/SunWeb3Sec/DeFiHackLabs) | 真实黑客攻击复现与漏洞库 | `GitHub Repo` | 必看核心 | ⭐ 6.91k<br><sub>2026-12-29</sub> | 由白帽安全社区 SunWeb3Sec 维护的全球标杆级 Web3 真实黑客事件教学复现库，使用 Foundry 完整复现历年数百起真实 DeFi 安全事故以供防御研究与教学。<br><sub>💡 利用 Foundry 主网区块高度分叉（vm.createSelectFork）将数百起真实链上黑客事件还原为本地确定性可重放的 Solidity 测试用例，附带详尽的攻击链路溯源、损失统…</sub> | `安装 Foundry 工具链并配置归档节点 RPC 后，在本地隔离沙箱运行 `forge test --contracts ./src/t…` |
| 2 | [**Cyfrin Security & Auditing Full Course**](https://github.com/Cyfrin/security-and-auditing-full-course-s23) | 白帽审计训练与漏洞百科 | `Guide` | 必看核心 | ⭐ 1.99k<br><sub>2026-07-08</sub> | Patrick Collins 联合多位顶级白帽打造的端到端开源 Web3 安全与智能合约审计实战课程代码库（配套 Cyfrin Updraft 平台），系统教授现代竞赛审计方法论。<br><sub>💡 包含 7 个由浅入深的完整模拟待审代码库（Puppy Raffle、PasswordStore、TSwap、Thunder Loan、Boss Bridge 等），完整示范从协议文档梳理、…</sub> | `配合该开源仓库的代码练习与 Cyfrin Updraft 免费在线视频课程同步实操，独立完成每个模拟项目的代码走查后再对照官方标准审计报告…` |
| 3 | [**Damn Vulnerable DeFi (v4)**](https://github.com/theredguild/damn-vulnerable-defi) | 白帽审计训练与漏洞百科 | `Framework` | 必看核心 | ⭐ 1.39k<br><sub>2025-03-21</sub> | 由知名安全研究员 Tincho Abbate 打造并由 The Red Guild 维护的殿堂级 DeFi 智能合约攻防夺旗赛（CTF）训练靶场，是进入公开审计竞赛前的必修试金石。<br><sub>💡 v4 版本全面重构迁移至 Foundry 框架，设计了近 20 个贴近真实主网生态的高复杂度关卡（涵盖闪电贷、治理提案、DEX 预言机、ERC4626 金库、跨层签名与 ABI 编码陷阱）。</sub> | `克隆仓库后在本地隔离测试环境中安装 Foundry 依赖，阅读各关卡合约源码与通关断言条件，在指定测试文件内编写合规验证逻辑并运行 `fo…` |
| 4 | [**Solodit**](https://solodit.cyfrin.io) ([GitHub](https://github.com/solodit/solodit_content)) | 历史审计报告搜索引擎 | `Data/API` | 必看核心 | ⭐ 136<br><sub>2026-10-21</sub> | 由 Cyfrin 维护的全球最大智能合约历史审计报告与漏洞发现搜索引擎，聚合 Code4rena、Sherlock、Spearbit、Trail of Bits 等逾 50,000 条真实漏洞条目。<br><sub>💡 打通全网碎片化 PDF 与 GitHub Issue 审计报告，提供多维布尔过滤（协议分类、漏洞根因标签、严重等级、审计机构、报告质量分）及学习进度书签追踪功能。</sub> | `访问 solodit.cyfrin.io 免费检索阅读全网历史高/中危漏洞详情；在开始任何新协议审计前，按同类协议标签（如 Lending…` |
| 5 | [**Cantina (by Spearbit)**](https://cantina.xyz) | 公开审计竞赛平台 | `Platform` | 必看核心 | —<br><sub>2023-至今 / 活跃运营</sub> | 由顶尖 Web3 安全研究社区 Spearbit 孵化的全栈安全市场，整合公开审计竞赛、邀请制驻场专家评审、赏金计划与智能辅助安全工作流。<br><sub>💡 背靠顶尖安全专家网络 Spearbit，支持高达百万美元级奖池的旗舰协议公开赛（曾举办 Uniswap v4、EigenLayer、Optimism 等标杆赛事），并提供在线协同代码评审工…</sub> | `在 Cantina 平台申请研究员档案，通过过往竞赛战绩获取分级准入资格，可同时参与公开竞赛（Public Competitions）、受…` |
| 6 | [**Code4rena (C4)**](https://code4rena.com) | 公开审计竞赛平台 | `Platform` | 必看核心 | —<br><sub>2021-至今 / 活跃运营</sub> | 全球最具影响力的 Web3 公开智能合约审计竞赛平台之一，连接数百个顶级 DeFi/基础设施协议与全球数千名独立白帽安全研究员（Wardens）。<br><sub>💡 开创 Web3 众包竞争性审计（Competitive Audit）先河，采用按漏洞严重度（High/Medium）与发现唯一性指数衰减分配固定奖金池的博弈算法，拥有独立的资深 Judge…</sub> | `访问官网注册 Warden 白帽账号，在 Active Audits 页面查看授权竞赛仓库（GitHub code-423n4 组织下对应…` |
| 7 | [**CodeHawks (by Cyfrin)**](https://codehawks.cyfrin.io) | 公开审计竞赛平台 | `Platform` | 必看核心 | —<br><sub>2023-至今 / 活跃运营</sub> | 由 Patrick Collins 联合创立的 Web3 安全公司 Cyfrin 打造的竞争性智能合约审计平台，兼顾商业协议高强度审计与新晋审计员实战培养。<br><sub>💡 首创面向新手白帽零门槛练手的 First Flights（小型模拟实战竞赛），无缝衔接 Cyfrin Updraft 教学体系与正式商业大奖池竞赛，并引入 Eagles 精英研究员通道。</sub> | `注册 Cyfrin 统一通行证后访问 CodeHawks，初学者可先报名每周 First Flights 熟悉审计提交流程与评审标准，进阶…` |
| 8 | [**Immunefi**](https://immunefi.com) | Web3 漏洞赏金平台 | `Platform` | 必看核心 | —<br><sub>2020-至今 / 行业龙头</sub> | 全球规模最大的 Web3 漏洞赏金（Bug Bounty）与主网安全响应平台，承载了加密行业绝大多数百万至千万美元级的重大高危漏洞白帽合规披露。<br><sub>💡 累计托管超千亿美元链上资产保护与超亿美元白帽奖金发放，确立“可提取风险资金 10% 上限封顶”行业赏金定价基准，并推出高奖金限时集中攻防赛事 Attackathons。</sub> | `严格阅读目标项目 Bounty Page 中的 Assets in Scope（授权资产范围）与禁止主网破坏规则，仅在本地主网分叉（Loc…` |
| 9 | [**Rekt News**](https://rekt.news) | 真实黑客攻击复现与漏洞库 | `Guide` | 必看核心 | —<br><sub>2020-至今 / 深度事故复盘金标准</sub> | 加密与 DeFi 安全领域最具权威性的深度调查媒体与重大黑客事件事后复盘（Post-Mortem）档案库，兼具硬核技术剖析与协议博弈视角。<br><sub>💡 拥有行业公认的损失金额排行榜（Rekt Leaderboard），深度还原跨链桥私钥泄露、治理闪电贷劫持、预言机操纵及审计漏报背后的技术根因与项目方应急响应得失。</sub> | `访问 rekt.news 查阅 Leaderboard 榜单及最新事件深度复盘长文，结合文中披露的攻击交易哈希（Tx Hash）与 DeF…` |
| 10 | [**Sherlock**](https://www.sherlock.xyz) | 公开审计竞赛平台 | `Platform` | 必看核心 | —<br><sub>2021-至今 / 活跃运营</sub> | 融合众包公开安全竞赛与链上审计漏洞赔付背书的头部 Web3 安全平台，吸引大量高水平全职安全研究员（Watsons）参与深度逻辑审计。<br><sub>💡 独创“公开审计竞赛 + 协议智能合约黑客险承保”双轮驱动机制，引入 Lead Senior Watson 领衔保底与精细化积分晋升制度，严控低质垃圾报告并显著提高有效高危漏洞单笔收益。</sub> | `前往官网 Audits 板块注册成为 Watson，克隆当期授权竞赛代码库并在本地完成 Foundry 验证后，按平台规范提交含完整可运行…` |
| 11 | [**Immunefi Web3 Security Library**](https://github.com/immunefi-team/Web3-Security-Library) | 白帽审计训练与漏洞百科 | `Awesome List` | 强烈推荐 | ⭐ 2.21k<br><sub>2025-03-25</sub> | Immunefi 官方开源维护的 Web3 白帽安全知识库与学习资源导航，涵盖智能合约漏洞百科、历史重大赏金披露解析与审计工具索引。<br><sub>💡 由一线高额赏金分诊团队精选编排，系统汇总漏洞分类学、真实高危赏金复盘案例（Bug Fix Reviews）、主流链安全审计工具链以及合规 PoC 编写准则。</sub> | `按仓库内 Tutorials、Vulnerabilities、Hack Analyses 与 Tools 分类目录循序渐进阅读，重点研读…` |
| 12 | [**DeFiVulnLabs**](https://github.com/SunWeb3Sec/DeFiVulnLabs) | 真实黑客攻击复现与漏洞库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.99k<br><sub>2025-04-24</sub> | 与 DeFiHackLabs 配套的 Solidity 典型智能合约漏洞分类实训库，将 40 余种高频高危漏洞抽离为独立可运行的 Foundry 最小化教学实验环境。<br><sub>💡 针对重入变体、精度截断、存储碰撞、签名重放、只读重入（Read-only Reentrancy）、闪电贷预言机操纵等 40 余类核心漏洞提供脆弱实现与安全修复代码的并排对比测试。</sub> | `克隆仓库后直接本地执行 `forge test --contracts ./src/test/ReadOnlyReentrancy.sol…` |
| 13 | [**Trail of Bits Publications**](https://github.com/trailofbits/publications) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.96k<br><sub>2026-12-27</sub> | 国际顶级网络安全与密码学研究机构 Trail of Bits 官方公开出版物与历史区块链/智能合约安全审计报告全集。<br><sub>💡 不仅包含数百份涵盖智能合约、密码学库与零知识电路的公开客户审计报告，还收录团队发表的模糊测试（Echidna/Medusa）、静态分析（Slither）学术论文与安全工程指南。</sub> | `克隆仓库并在 reviews 目录下按年份与技术栈查阅完整 PDF 审计报告，学习工业级安全工程团队如何结合形式化不变量测试与源码审计发现…` |
| 14 | [**Pashov Audit Group Public Audits**](https://github.com/pashov/audits) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.34k<br><sub>2026-12-29</sub> | 知名独立审计专家 Pashov 及其创立的 Pashov Audit Group 开源的数百份实战智能合约安全审计报告合集，广泛覆盖借贷、DEX、稳定币与再质押协议。<br><sub>💡 报告排版极度精炼实用，聚焦高价值业务逻辑漏洞、精度舍入误差、闪电贷价格操纵与权限边界缺陷，非常适合竞赛型白帽对照真实代码库进行实战复盘。</sub> | `在仓库 team/pdf 或 solo/pdf 目录下按协议检索 Markdown/PDF 审计报告，对照报告中关联的 GitHub Co…` |
| 15 | [**Spearbit Public Portfolio**](https://github.com/spearbit/portfolio) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 572<br><sub>2026-10-07</sub> | 顶尖 Web3 安全专家网络 Spearbit 官方公开审计报告档案库，汇集众多头部 DeFi、L2 Rollup 与跨链底层基础设施的深度人工安全评审报告。<br><sub>💡 收录针对 OpenSea Seaport、Polygon zkEVM、Morpho、LI.FI 等复杂协议的超深度架构审计报告，每份报告在协议不变量推导与跨合约边缘路径拆解上均堪称教科书级…</sub> | `直接通过 GitHub 浏览 pdfs 目录按协议名称研读完整报告，重点学习顶级安全专家如何构建复杂经济模型与跨链状态机的威胁建模。` |
| 16 | [**Cyfrin Public Audit Reports**](https://github.com/Cyfrin/cyfrin-audit-reports) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 4<br><sub>2026-12-16</sub> | Cyfrin 官方直属安全专家团队执行的商业智能合约安全审计公开报告仓库，涵盖主流 EVM 与多链生态核心协议。<br><sub>💡 报告结构清晰规范，配有详细的漏洞成因拆解、Foundry 最小化复现测试代码及经过验证的补丁修复确认（Mitigation Review），适合作为标准商业审计报告写作范本。</sub> | `浏览 reports 目录按项目与时间线查阅 PDF 报告，参考其漏洞分级判定准则、PoC 代码组织结构与修复验证说明来提升竞赛报告撰写质…` |
| 17 | [**HackenProof**](https://hackenproof.com) | Web3 漏洞赏金平台 | `Platform` | 强烈推荐 | —<br><sub>2017-至今 / 活跃运营</sub> | 老牌 Web3 众包安全测试与漏洞赏金协调平台，覆盖公链底层节点、智能合约、跨链桥、Web3 钱包及交易平台安全披露。<br><sub>💡 提供专业内部安全团队 7x24 小时前置漏洞分诊（Triage）服务，除 EVM/非 EVM 智能合约外，广泛覆盖中心化交易所、跨链基础设施、钱包客户端与零知识证明节点。</sub> | `注册白帽研究员账号，筛选公开或受邀赏金计划，严格遵循各项目测试边界条款提交复现步骤与修复建议，通过官方分诊确认后获取加密资产奖励。` |
| 18 | [**SlowMist Hacked (慢雾区块链被黑事件档案库)**](https://hacked.slowmist.io) | 真实黑客攻击复现与漏洞库 | `Data/API` | 强烈推荐 | —<br><sub>持续更新 / 全网安全事件统计台账</sub> | 由慢雾安全团队长期维护的区块链公开安全事件统计与威胁情报数据库，系统归档历年公链、DeFi、跨链桥与交易平台被黑案例及攻击向量统计。<br><sub>💡 提供结构化的事件时间轴、受损生态分布图表、攻击手法分类过滤（如合约漏洞、私钥泄露、前端劫持、Rug Pull、闪电贷）及全网累计损失金额实时仪表盘。</sub> | `通过网页端按攻击手法或目标公链筛选历史安全案例，用于编写协议威胁建模文档、评估特定赛道历史风险敞口与制定安全应急预案。` |
| 19 | [**Claudit (Solodit MCP Server)**](https://github.com/marchev/claudit) | 历史审计报告搜索引擎 | `MCP Server` | 前沿追踪 | ⭐ 158<br><sub>2026-04-23</sub> | 专为智能合约审计员打造的开源 Solodit Model Context Protocol (MCP) 服务端，将全网历史审计漏洞检索无缝接入 AI 辅助 IDE 工作流。<br><sub>💡 支持在本地代码编辑器内通过自然语言与结构化过滤条件（严重度、审计公司、漏洞分类、质量评分）直接调取 Solodit 真实历史漏洞报告，避免频繁切换浏览器上下文。</sub> | `在 Cyfrin/Solodit 账户生成个人 API Key，按仓库 README 将 MCP 配置写入 Claude Code、Cur…` |
| 20 | [**Solodit API Skill**](https://github.com/BowTiedSwan/solodit-api-skill) | 历史审计报告搜索引擎 | `Agent Skill` | 前沿追踪 | ⭐ 3<br><sub>2026-01-27</sub> | 封装 Solodit 官方漏洞检索接口的开源 Agent Skill 组件，支持安全研究智能体在合规代码审计过程中按需查询历史相似高危漏洞模式。<br><sub>💡 内置智能本地缓存与 API 速率限制（Rate-limit）追踪管理，专为 Agent 自动化安全评审工作流优化查询负载与 Markdown 结果结构化解析。</sub> | `克隆或安装该 Skill 至本地智能体技能目录，配置合法授权的 Solodit API 密钥后，在合规代码防御审查中调用其工具检索 50,…` |
| 21 | [**QuillAudits Smart Contract Audit Reports**](https://github.com/Quillhash/QuillAudit_smart_contract_audit_Reports) | 权威机构开源审计报告库 | `GitHub Repo` | 进阶扩展 | ⭐ 473<br><sub>2026-12-17</sub> | Web3 安全审计机构 QuillAudits 维护的开源历史审计报告档案库，累计公开数百份跨以太坊、Polygon、BSC、Solana 等多链应用的安全评估文档。<br><sub>💡 时间跨度长、样本基数庞大，覆盖早期 ERC20/NFT 合约到现代多链桥、RWA 与模块化 DeFi 协议的常见工程实现缺陷与配置失误案例。</sub> | `按项目首字母或发布年份检索仓库内 PDF 报告，作为中小型商业 Web3 项目常见安全隐患排查清单（Checklist）的补充参考资料。` |
| 22 | [**Hats Finance**](https://hats.finance) | 公开审计竞赛平台 | `Platform` | 进阶扩展 | —<br><sub>2021-至今 / 活跃运营</sub> | 去中心化、链上托管资金池的 Web3 公开审计竞赛与自动化漏洞赏金协议，通过智能合约金库保障白帽赏金结算透明性。<br><sub>💡 赏金池锁定于链上无需许可的智能合约金库中，采用“先到先得（First-come, First-served）”结合链上加密哈希提交的时间戳确权机制，消除中心化延迟与奖金拖欠风险。</sub> | `连接 Web3 钱包访问 Hats DApp，查看各协议质押金库与授权范围内合约地址，通过客户端公钥加密通道提交带链上时间戳的合规漏洞报告。` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] OpenAI 与 Paradigm 联合提出的 EVMbench 智能合约安全评测基准（覆盖真实审计报告漏洞检测、补丁修复与本地沙箱验证三大维度）
- [ ] 基于 MCP 协议与多智能体协同的自动化审计辅助流水线（将 Solodit 历史漏洞模式检索、Slither/Aderyn 静态分析与 Foundry 不变量模糊测试闭环集成）
- [ ] Immunefi Attackathon 与 Cantina 超大规模限时联合主网攻防赛制演进（百万美元级奖池驱动的 L1/L2 核心基础设施深度压力审计）
- [ ] 非 EVM 生态公开审计竞赛版图扩张（Solana Rust/Anchor、Sui/Aptos Move、Starknet Cairo 与零知识证明 ZK 电路专项审计竞赛）
- [ ] 链上原生去中心化赏金金库与自动化争议仲裁协议（如 Hats Finance 与 Sherlock 审计保险赔付机制的链上可验证化）
- [ ] 协议运行期实时威胁阻断与白帽抢先救援合规框架（结合 SEAL 911 安全响应联盟与 Safe Harbor 白帽安全港法律保护协议）

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
