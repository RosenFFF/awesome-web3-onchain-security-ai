# 01. 链上数据分析平台、Dune SQL 查询库与协议基本面指标

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=onchain-analytics-platforms) · [📥 待补充留空区](../BACKLOG.md)

> 全面覆盖 Web3 顶级链上 SQL 数据仓库（Dune、Flipside）、开源 dbt 语义抽象模型（Spellbook）、协议基本面与机构财务终端（DefiLlama 适配器体系、Token Terminal、Artemis）、Layer 2 风险与区块空间经济引擎（L2BEAT、growthepie）以及新一代 AI Agent MCP 服务与高性能链上 ETL 工具栈。

**本专题统计**：收录 **21** 条精选资源 ｜ GitHub 累计 **9,064** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 链上数据分析与协议基本面情报体系综述

链上数据分析已从早期的区块浏览器地址查询，演进为涵盖**高性能 ETL 抽取、开源 dbt 语义建模、标准化协议财务核算与 AI Agent 交互式投研**的现代数据工程栈。本专题系统梳理了 Web3 最核心的数据情报平台与开源查询资产，按架构层次可分为四大支柱：

1. **交互式 SQL 数仓与开源 dbt 语义层**
   以 **Dune Analytics** 与 **Flipside Crypto** 为双核，解决了多链异构原始日志难以直接分析的痛点。Dune 基于高性能 Trino 引擎构建 DuneSQL，并依托全球分析师协作的开源 dbt 仓库 `duneanalytics/spellbook`，将上百条公链的底层事件抽象为 `dex.trades`、`tokens.transfers` 等跨链标准视图；同时，诸如 CoW Protocol、Optimism 等头部协议纷纷开源生产级 SQL 仓库（配合 `DuneQueryRepo` 工作流），实现了指标口径的可审计与版本化复现。

2. **协议基本面核算与机构级链上财报**
   以 **DefiLlama** 与 **Token Terminal** 为代表，将智能合约交互映射为可横向对比的商业基本面指标。DefiLlama 凭借全开源适配器仓库（`DefiLlama-Adapters` 与 `dimension-adapters`）确立了 TVL、费用（Fees）、协议收入（Revenue）及 DEX/衍生品交易量的行业公认基准；Token Terminal（已整合原 **Artemis** 加密数据业务）则进一步引入传统金融损益表框架，精细核算代币激励成本、核心利润与 P/F、P/S 估值倍数。

3. **Layer 2 区块空间经济与公共物品评估**
   针对模块化扩容生态，**L2BEAT** 与 **growthepie** 开源了从跨链资产安全结构（TVS）、证明系统成熟度（Stage 评级）到 Rollup 链上毛利（L2 手续费收入扣除 L1 Blob DA 与结算成本）的全套监测引擎；**Open Source Observer** 则打通了 GitHub 研发依赖图谱与链上合约价值捕获。

4. **本地量化抽取与 AI Agent 原生集成**
   在工程消费侧，**Paradigm Cryo** 与 **Spice** 实现了 RPC 原始数据与 Dune 结果向本地 Polars/Parquet 的极速同步；而 Dune 官方 `mcp` 与 DefiLlama `defillama-skills` 的落地，正推动链上基本面研究全面迈入自然语言驱动的智能体自主查询时代。

## ⚡ 实操落地路线

1. 指标口径界定与链上财报拆解：明确目标协议商业模式，严格区分总交易额（Volume）、总锁定价值（TVL）、用户支付总费用（Fees）、协议留存净收入（Protocol Revenue）与代币激励支出（Token Incentives），剔除循环借贷双计与刷量干扰。
2. 开源适配器与 Spellbook 真值核验：检视 DefiLlama-Adapters 与 dimension-adapters 中的合约地址清单及核算脚本，并在 Dune Spellbook 中定位已解码事件表或跨链抽象视图（如 dex.trades），交叉审计底层数据真值。
3. 参数化 SQL 编写与 Git 版本化管理：基于 DuneSQL 或 Flipside Snowflake 编写协议核心 KPI 查询（针对 L2 结合 L2BEAT / growthepie 模型扣除 L1 DA 与证明结算成本），使用 DuneQueryRepo 模板纳入 Git 仓库并通过 CI 持续同步。
4. 本地高性能列式抽取与量化建模：利用 Paradigm Spice、dune-client 或 Flipside SDK 将查询结果拉取至本地，对于大规模历史回测搭配 Paradigm Cryo 直接从 RPC 导出 Parquet/Polars DataFrame 进行用户留存队列（Cohort）与归因分析。
5. 挂载 MCP Server 构建自动化投研监控：在 AI 投研环境（如 Claude Code、Cursor 或自研 Agent）中接入官方 duneanalytics/mcp 与 DefiLlama/defillama-skills，实现跨协议估值倍数对比、链上现金流异动预警与基本面周报自动化生成。

## 🗺️ 领域生态图谱

```mermaid
flowchart TD
    subgraph RawLayer["1. 原始链上数据与抽取层"]
        RPC["多链全节点与归档 RPC"]
        Cryo["Paradigm Cryo / Ethereum ETL"]
        RPC --> Cryo
    end
    subgraph SemanticLayer["2. 开源语义建模与适配器层"]
        Spellbook["Dune Spellbook (开源 dbt 抽象表)"]
        LLamaAdapters["DefiLlama Adapters (TVL 与费用收入适配器)"]
        L2Engine["L2BEAT / growthepie (扩容安全与区块空间模型)"]
    end
    subgraph PlatformLayer["3. 数仓引擎与机构基本面终端"]
        Dune["DuneSQL (Trino 数仓与社区查询库)"]
        Flipside["Flipside Crypto (Snowflake 数仓与 LiveQuery)"]
        TT["Token Terminal / Artemis (标准化链上财务报表)"]
        DefiLlama["DefiLlama (全生态基本面聚合看板)"]
    end
    subgraph ConsumeLayer["4. 量化管道与 AI Agent 消费层"]
        SDK["dune-client / Spice / Flipside SDK"]
        MCP["Dune MCP / DefiLlama Agent Skills"]
        Quant["Polars 本地回测 / 智能体自主投研监控"]
    end
    Cryo --> SemanticLayer
    RPC --> SemanticLayer
    Spellbook --> Dune
    LLamaAdapters --> DefiLlama
    L2Engine --> TT
    Dune --> SDK
    Flipside --> SDK
    Dune --> MCP
    DefiLlama --> MCP
    TT --> Quant
    SDK --> Quant
    MCP --> Quant
```

## 📚 精选索引表（共 21 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Dune Spellbook**](https://github.com/duneanalytics/spellbook) | 开源 dbt 语义层与抽象模型 | `GitHub Repo` | 必看核心 | ⭐ 1.53k<br><sub>2026-12-29</sub> | Dune 官方维护的开源 dbt 数据转换与语义抽象层仓库，由全球链上数据工程师协同将各公链晦涩的底层合约事件转化为标准化、可跨链聚合的高阶业务分析表。<br><sub>💡 采用现代数据工程标准 dbt（Data Build Tool）管理数千个 SQL 数据转换模型；构建了 dex.trades、nft.trades、tokens.transfers 等高复…</sub> | `git clone https://github.com/duneanalytics/spellbook.git 并配合 dbt-core…` |
| 2 | [**DefiLlama TVL Adapters**](https://github.com/DefiLlama/DefiLlama-Adapters) | 开源协议指标适配器仓库 | `GitHub Repo` | 必看核心 | ⭐ 1.29k<br><sub>2026-12-28</sub> | DefiLlama 核心开源 TVL（总锁定价值）适配器代码库，包含全网各公链 DeFi 协议的智能合约金库地址清单与链上余额读取核算逻辑。<br><sub>💡 收录数千个 DeFi 协议在 EVM、Solana、Move 系、Cosmos 及比特币生态的精确锁仓计算代码；严格区分原生资产锁仓、质押（Staking）、借贷（Borrowed）与双计…</sub> | `git clone https://github.com/DefiLlama/DefiLlama-Adapters.git && npm…` |
| 3 | [**L2BEAT**](https://github.com/l2beat/l2beat) | Layer 2 风险评估与基本面监测 | `GitHub Repo` | 必看核心 | ⭐ 663<br><sub>2026-12-29</sub> | 以太坊 Layer 2 扩容生态最权威的开源透明度、风险审计与基本面数据监测项目，全面追踪各类 Rollup、Validium 与跨链桥的资产安全结构、吞吐性能及治理权限。<br><sub>💡 100% 开源的前后端与链上状态扫描引擎（对应 l2beat.com）；首创 Rollup 去中心化成熟度阶段（Stage 0/1/2）评估体系；精细拆解 TVS（含原生铸造、外部桥接与规…</sub> | `访问 https://l2beat.com 查阅实时评估看板，或克隆仓库 git clone https://github.com/l2b…` |
| 4 | [**DefiLlama Dimension Adapters**](https://github.com/DefiLlama/dimension-adapters) | 开源协议指标适配器仓库 | `GitHub Repo` | 必看核心 | ⭐ 227<br><sub>2026-12-29</sub> | DefiLlama 负责追踪协议交易量、用户手续费（Fees）、协议留存净收入（Revenue）、持币者分红、期权与永续合约成交额等经营维度的开源适配器仓库。<br><sub>💡 专注流量与损益表核心指标，涵盖 dailyFees、dailyRevenue、dailyProtocolRevenue、dailyHoldersRevenue、dailyVolume 等标…</sub> | `克隆仓库并执行 npm test <dimension> <protocol-name>（例如 npm test fees aave）即可…` |
| 5 | [**DefiLlama**](https://defillama.com) | 协议基本面与多链数据聚合平台 | `Platform` | 必看核心 | —<br><sub>活跃核心 / 行业基准</sub> | 全球最大、覆盖最广的开源驱动型 DeFi 与公链基本面指标聚合平台，以公开可审计的链上合约资产与现金流口径追踪数千个 Web3 协议的核心经营指标。<br><sub>💡 无广告、社区中立且计算口径高度透明；一站式覆盖多链 TVL、协议费用与净收入、DEX/衍生品交易量、稳定币市值流向、收益率池（Yields）、代币解锁日历与黑客安全事件库；提供高可用免费与…</sub> | `访问 https://defillama.com 浏览多维排名看板与自定义对比图表，或调用 https://api.llama.fi 端点…` |
| 6 | [**Dune Analytics**](https://dune.com) | 链上 SQL 数仓与可视化平台 | `Platform` | 必看核心 | —<br><sub>活跃核心 / 行业标杆</sub> | Web3 行业事实标准的社区驱动型链上 SQL 数据仓库与可视化分析平台，支持分析师使用 SQL 直接查询上百条公链的原始账本与合约解码表并构建交互式基本面看板。<br><sub>💡 基于高性能 Trino 分支构建 DuneSQL 查询引擎；支持 100+ 区块链的原始区块、交易、事件日志与 Trace 查询；拥有全球最大的开源社区看板库、合约 ABI 自动解码机制及…</sub> | `直接访问 Web 平台使用 DuneSQL 在线编写查询与可视化看板，或申请 API Key 通过 REST API / MCP / Py…` |
| 7 | [**Token Terminal**](https://tokenterminal.com) | 机构级协议财务与基本面平台 | `Platform` | 必看核心 | —<br><sub>商业活跃 / 整合 Artemis 数…</sub> | 面向机构投资者与研究员的标准化链上财务报表与基本面估值平台，将公链与 DApp 的链上原始活动转化为遵循财务会计逻辑的收入、成本、利润及估值倍数指标。<br><sub>💡 首创将传统企业财务三表方法论系统引入加密市场，精确核算市销率（P/S）、市盈率（P/F）、代币激励支出与核心盈利（Earnings）；已战略收购并整合原 Artemis 加密数据业务，并与…</sub> | `通过 https://tokenterminal.com Web 终端查看协议财务报表与估值矩阵，机构与开发者可通过官方 REST API…` |
| 8 | [**Paradigm Cryo**](https://github.com/paradigmxyz/cryo) | 高性能链上数据抽取与 ETL | `Framework` | 强烈推荐 | ⭐ 1.60k<br><sub>2026-10-20</sub> | Paradigm 用 Rust 打造的高吞吐 EVM 链上数据抽取工具，能够从任意 JSON-RPC 节点极速并行拉取历史账本与状态数据并直接输出为适合本地 OLAP 分析的 Parquet 文件。<br><sub>💡 采用 Rust 构建的高并发异步请求与内存安全流式写入引擎；支持区块、交易、事件日志（Logs）、调用追踪（Traces）、状态差异（State Diffs）及任意合约 view 函数历史…</sub> | `使用 cargo install cryo_cli 安装 CLI（或 pip install cryo），执行 cryo logs --b…` |
| 9 | [**Paradigm Spice**](https://github.com/paradigmxyz/spice) | 链上数据 SDK 与查询接口 | `Framework` | 强烈推荐 | ⭐ 209<br><sub>2025-07-21</sub> | 顶级加密投研机构 Paradigm 开源的极速 Dune 数据提取库与 CLI 工具，专为基于 Polars 与 Parquet 的现代本地量化研究与高频数据分析工作流设计。<br><sub>💡 深度面向高性能 Polars DataFrame 与本地 Parquet 文件缓存构建；支持直接传入查询 ID、Dune URL 或原始 SQL 字符串，同时提供同步与异步 API 以及简…</sub> | `执行 pip install paradigm_spice，在 Python 中调用 spice.query(query_id_or_sq…` |
| 10 | [**Dune Python Client**](https://github.com/duneanalytics/dune-client) | 链上数据 SDK 与查询接口 | `Data/API` | 强烈推荐 | ⭐ 141<br><sub>2026-12-01</sub> | Dune Analytics 官方维护的 Python 客户端开发库，用于以编程方式调度 DuneSQL 查询、管理动态参数并将链上数仓结果集成至外部数据科学与自动化管道。<br><sub>💡 完整支持 Dune API v1 核心能力，涵盖参数化查询触发、获取最新缓存结果（免消耗重复执行算力）、CSV/JSON 下载、查询生命周期管理及一键转换为 Pandas DataFram…</sub> | `执行 pip install dune-client（或 uv add dune-client），配置 DUNE_API_KEY 环境变量…` |
| 11 | [**Flipside Crypto SDK (ShroomDK)**](https://github.com/FlipsideCrypto/sdk) | 链上数据 SDK 与查询接口 | `Data/API` | 强烈推荐 | ⭐ 33<br><sub>2025-01-26</sub> | Flipside Crypto 官方开源的多语言编程 SDK（前身为 ShroomDK），支持通过 Python、JavaScript/TypeScript 与 R 远程执行链上 SQL 查询并自动分页拉取结果。<br><sub>💡 统一封装 Python、TypeScript/JavaScript 与 R 语言客户端；自动处理大结果集分页、查询状态轮询与错误重试，便于将 Flipside SQL 查询无缝嵌入量化回测…</sub> | `Python 环境执行 pip install flipside-sdk，或 Node.js 环境执行 npm install @flip…` |
| 12 | [**Artemis Analytics**](https://www.artemisanalytics.com) | 机构级协议财务与基本面平台 | `Platform` | 强烈推荐 | —<br><sub>战略转型 / AI 投研演进</sub> | 知名的链上基本面分类学与智能投研平台，开创了区块空间行业归因与稳定币真实商业支付监测体系，并依托底层标准化链上财务数据向 AI 原生投研平台演进。<br><sub>💡 以精细的链上应用行业分类法（BAM）、全球稳定币真实支付流向图谱及跨生态活跃开发者追踪著称；其传统加密数据终端与 API 业务交接予 Token Terminal 后，重点聚焦以 AI 智…</sub> | `访问 https://www.artemisanalytics.com 查看生态基本面研究报告、稳定币专题洞察及新一代 AI 投研产品矩阵。` |
| 13 | [**Flipside Crypto**](https://flipsidecrypto.xyz) | 链上 SQL 数仓与可视化平台 | `Platform` | 强烈推荐 | —<br><sub>活跃运营 / AI 深度集成</sub> | 基于 Snowflake 架构的企业级多链 SQL 数据分析与智能投研平台，在 EVM 之外对 Solana、Cosmos、Aptos、Sui、NEAR 等非 EVM 公链拥有极佳的底层数据建模深度。<br><sub>💡 底层依托企业级 Snowflake 云数仓，提供 30+ 主流公链的高精度解码表；独创 LiveQuery 允许在 SQL 内直接调用外部链下 REST API 与 RPC 节点；内置 F…</sub> | `在 https://flipsidecrypto.xyz Studio 中免费编写 Snowflake SQL 查询与创建分析看板，或结合…` |
| 14 | [**DefiLlama Agent Skills & MCP**](https://github.com/DefiLlama/defillama-skills) | 链上分析 AI MCP 与 Agent 技能 | `Agent Skill` | 前沿追踪 | ⭐ 41<br><sub>2026-12-04</sub> | DefiLlama 官方开源的 AI Agent 技能包与 MCP 工具定义仓库，将复杂的协议财务、TVL、收益率与跨链资金流向查询标准化为智能体即插即用的高可靠工具链。<br><sub>💡 提供 28+ 个精细划分的 DeFi 基本面分析技能定义与官方远程 MCP 接入指南（https://mcp.defillama.com/mcp）；覆盖协议费用拆解、收益率池筛选、稳定币跨…</sub> | `通过 CLI 一键安装技能包：npx skills add DefiLlama/defillama-skills --yes，或使用 cl…` |
| 15 | [**Dune Official MCP Server**](https://github.com/duneanalytics/mcp) | 链上分析 AI MCP 与 Agent 技能 | `MCP Server` | 前沿追踪 | ⭐ 2<br><sub>2026-11-23</sub> | Dune 官方推出的 Model Context Protocol (MCP) 服务器项目，让大语言模型与编码智能体能够自主探索 100+ 区块链数据集、编写调优 DuneSQL 并提取链上分析结论。<br><sub>💡 由 Dune 官方提供远程 Streamable HTTP 接入端点（https://api.dune.com/mcp/v1）与 OAuth 鉴权；支持 AI 智能体自动检索表结构与 Sp…</sub> | `在支持 MCP 的客户端（如 Claude Code、Cursor）中配置远程 URL https://api.dune.com/mcp/…` |
| 16 | [**Open Source Observer (OSO)**](https://github.com/opensource-observer/oso) | 开发者生态与链上影响力评估 | `GitHub Repo` | 前沿追踪 | ⭐ 1<br><sub>2026-03-06</sub> | 开源的公共物品与 Web3 生态影响力数据平台仓库，将链下开源代码贡献、软件包依赖网络与链上用户采用度、Gas 经济贡献打通融合的跨维分析基础设施。<br><sub>💡 构建了跨 GitHub、npm/crates/PyPI 包依赖图谱、多链合约交互、Gas 消耗与资金资助记录的开放数据湖；基于 SQLMesh/dbt 与开放 API 量化开源软件与 We…</sub> | `通过 pip install pyoso 使用官方 Python 客户端查询公共开放数据集，或克隆仓库查看其全链路开源数据摄取与影响力评估…` |
| 17 | [**Ethereum ETL**](https://github.com/blockchain-etl/ethereum-etl) | 高性能链上数据抽取与 ETL | `Framework` | 进阶扩展 | ⭐ 3.13k<br><sub>2026-01-25</sub> | 经典的开源以太坊与 EVM 兼容链 ETL 数据工程套件，可将原始区块链账本持续抽取并加载至 Google BigQuery、PostgreSQL 或数据湖以构建私有链上分析数仓。<br><sub>💡 支撑 Google Cloud BigQuery 官方以太坊及多链公共数据集的底层开源引擎；提供完善的区块、内部交易、ERC-20/ERC-721 代币转账、合约字节码导出命令及 Airf…</sub> | `执行 pip install ethereum-etl，运行 ethereumetl export_blocks_and_transact…` |
| 18 | [**Optimism Superchain Analytics (op-analytics)**](https://github.com/ethereum-optimism/op-analytics) | 公链生态开源分析与参考查询 | `GitHub Repo` | 进阶扩展 | ⭐ 155<br><sub>2026-12-29</sub> | Optimism 基金会数据团队开源的 Superchain 多链生态数据分析工具箱与指标模型仓库，呈现了大型 Layer 2 联盟链生态如何系统化构建基本面与治理评估管道。<br><sub>💡 涵盖 OP Stack 多链生态的链上收入分成测算、跨链资产桥接流向、治理激励计划（Grants/Retro Funding）留存效果评估等生产级数据管道、DuckDB/Polars 处理…</sub> | `克隆 https://github.com/ethereum-optimism/op-analytics 仓库，参考其中的数据模型定义与…` |
| 19 | [**DuneQueryRepo**](https://github.com/duneanalytics/DuneQueryRepo) | Dune SQL 查询工程与版本管理 | `GitHub Repo` | 进阶扩展 | ⭐ 28<br><sub>2026-06-12</sub> | Dune 官方提供的 SQL 查询工程化管理与 Git 版本控制模板仓库，支持将线上看板背后的全部 SQL 脚本双向同步至本地代码库进行协同审查与 CI/CD 发布。<br><sub>💡 解决网页端编写 SQL 缺乏版本历史、代码评审（Code Review）与多人协作冲突的痛点；内置 pull_from_dune.py 与 push_to_dune.py 脚本及 GitH…</sub> | `在 GitHub 点击 Use this template 创建团队专属查询库，在 queries.yml 登记目标 Query ID 并…` |
| 20 | [**Awesome Blockchain Analytics**](https://github.com/ishandutta2007/Awesome-Blockchain-Analytics) | 链上分析生态全景导航与索引 | `Awesome List` | 进阶扩展 | ⭐ 6<br><sub>2026-11-06</sub> | 社区维护的区块链数据分析资源全景导航列表，汇集了主流商业链上分析 SaaS 平台、开源数据管道工程项目、公开数据集及学术图分析工具。<br><sub>💡 系统分类整理了托管式链上情报平台（Dune、Nansen、Token Terminal、DefiLlama 等）、开源链上 ETL 框架、图分析与地址聚类研究库以及公有云开放区块链数据集索…</sub> | `直接在 GitHub 在线检索各细分方向的开源仓库链接与平台选型对比目录，作为构建链上数据情报工作台的导航参考。` |
| 21 | [**CoW Protocol Dune Queries**](https://github.com/cowprotocol/dune-queries) | 协议生产级 Dune SQL 查询库 | `GitHub Repo` | 进阶扩展 | ⭐ 5<br><sub>2026-12-29</sub> | 头部意图驱动型 DEX 聚合协议 CoW Protocol 官方开源的生产级 Dune SQL 查询仓库，是学习复杂链上交易微观结构与协议财务指标建模的优质参考范本。<br><sub>💡 展示了顶级 DeFi 协议如何模块化组织生产级 DuneSQL，包含批量拍卖（Batch Auctions）清算效率、Solver 竞价盈亏、MEV 价格改善测算、协议费用收入与代币回购指…</sub> | `克隆或在线查阅仓库中的 .sql 文件，可直接作为编写复杂 DEX 微观市场结构、意图交易（Intents）与协议财务核算 SQL 的实战…` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] MCP 原生 Agentic 链上投研闭环：追踪 Dune MCP、DefiLlama Agent Skills 与 Open Source Observer 从自然语言转 SQL（Text-to-SQL）向多步自主假设验证、跨表异常归因的智能体工作流演进。
- [ ] 链上 GAAP 会计准则统一与机构财报整合：关注 Token Terminal 整合 Artemis 加密数据业务后，行业对代币回购销毁、质押分红、激励摊销及真实链上净现金流（Onchain Net Income）的标准化披露演进。
- [ ] 模块化区块链与跨 Rollup 经济账本核算：追踪 L2BEAT 与 growthepie 对 Blob 动态 DA 成本、共享排序器收益分配、应用链（Appchain）及跨链意图结算（Intents/Solvers）的净毛利率度量方法。
- [ ] 亚秒级实时流式索引与离线 OLAP 数仓融合：关注 Dune Sim APIs / Sim IDX 等新一代低延迟实时索引层与传统分析型 SQL 数仓的架构融合，填补实时风控交易与离线基本面研究之间的时延鸿沟。
- [ ] 真实经济价值（REV）与反女巫留存过滤算法：追踪各大分析平台如何利用图聚类与行为指纹剔除空投猎人、MEV 夹子与刷量机器人噪音，提炼有机用户留存率与单用户真实经济贡献。
- [ ] 链下研发投入与链上价值捕获的全域归因：关注以 Open Source Observer 为代表的跨界数据平台如何打通 GitHub 代码演进、开源依赖图谱与链上协议费用增量的定量因果评估。

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
