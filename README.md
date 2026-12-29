# Awesome Web3 On-Chain Analytics, Smart Contract AI Auditing & DeFi

> Web3 链上聪明钱分析、智能合约 AI 安全审计与 DeFi 基础设施全景库：Dune 链上数据、Smart Money 监控、Foundry/Slither 形式化验证、审计竞赛赏金与 Web3 Agent

[![Interactive Portal](https://img.shields.io/badge/🌐_在线交互式可视化门户-GitHub_Pages-1B4DFF?style=for-the-badge)](https://rosenfff.github.io/awesome-web3-onchain-security-ai/) [![Items](https://img.shields.io/badge/精选收录-227_条-0D9488?style=for-the-badge)](#完整分类索引表) [![Stars](https://img.shields.io/badge/覆盖_GitHub_Stars-337,708-D97706?style=for-the-badge)](INDEX.md) [![Auto Update](https://img.shields.io/github/actions/workflow/status/RosenFFF/awesome-web3-onchain-security-ai/scheduled-update.yml?style=for-the-badge&label=定时自动更新)](https://github.com/RosenFFF/awesome-web3-onchain-security-ai/actions/workflows/scheduled-update.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-475569?style=for-the-badge)](LICENSE)

**最后同步日期**：`2026-12-29` ｜ **GitHub 已核验开源项目**：`199` 个 ｜ **未来追踪留空槽位**：`73` 个 ｜ **自动更新频率**：每周一 10:00 (UTC+8) 自动同步

## 🌐 快速入口

- **交互式可视化门户**：👉 [https://rosenfff.github.io/awesome-web3-onchain-security-ai/](https://rosenfff.github.io/awesome-web3-onchain-security-ai/)（支持全文搜索、多维筛选、统计图表、索引表/卡片/架构视图切换与一键复制；本地 clone 后直接双击 `docs/index.html` 同样可用）
- **一页全量索引大表**：👉 [INDEX.md](INDEX.md)（全部条目扁平汇总，方便 `Ctrl+F` 极速检索）
- **未来留空扩展与定时发现池**：👉 [BACKLOG.md](BACKLOG.md)（预留更新槽位 + 定时巡检候选队列）
- **更新日志与贡献指南**：👉 [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md)

## 🗺️ 知识体系全景架构

```mermaid
flowchart LR
    D["01 链上数据与索引<br>RPC / Subgraph / Dune SQL"] --> S["02 聪明钱与异动监控<br>钱包画像 / 鲸鱼告警 Bot"] --> A["03 智能合约 AI 审计<br>Foundry / Slither / 模糊测试"] --> B["04 审计竞赛与 Web3 Agent<br>Code4rena / Immunefi / 链上Agent"]
```

## 🗂️ 12 大核心方向分类总览

| 编号 | 分类方向 | 精选数 | 累计 Stars | 核心定位 | 深度专题文档 | 留空槽位 |
| :-: | :--- | :-: | :-: | :--- | :-: | :-: |
| 01 | [**链上数据分析平台、Dune SQL 查询库与协议基本面指标**](#cat-01-onchain-analytics-platforms) | **21** | ⭐ 9.06k | 全面覆盖 Web3 顶级链上 SQL 数据仓库（Dune、Flipside）、开源 dbt 语义抽象模型（Spellbook）、协议基本面与机构财务终端（DefiLlama… | [专题指南 →](categories/01-onchain-analytics-platforms.md) | 6 项 |
| 02 | [**高性能区块链索引器、Subgraph 与链上数据 ETL 引擎**](#cat-02-blockchain-indexers-etl) | **19** | ⭐ 35.1k | 全面覆盖区块链历史与实时数据拉取、ABI/IDL 解码、区块重组（Reorg）状态回滚、Subgraph 映射以及面向 OLTP/OLAP 数仓的高吞吐链上数据 ETL 开源… | [专题指南 →](categories/02-blockchain-indexers-etl.md) | 6 项 |
| 03 | [**现代多链交互核心 SDK 与高性能节点栈 (viem/alloy/Reth)**](#cat-03-multichain-dev-sdks) | **19** | ⭐ 103.9k | 全面梳理 EVM 与 Solana 现代多链交互核心 SDK（viem、Alloy、ethers.js、web3.py、@solana/kit、Anchor、Helius S… | [专题指南 →](categories/03-multichain-dev-sdks.md) | 6 项 |
| 04 | [**聪明钱地址画像、大额异动监控与链上风险识别**](#cat-04-smart-money-whale-tracking) | **20** | ⭐ 6.48k | 涵盖 Arkham 与 Nansen 聪明钱归因画像方法论、开源多链地址标签集（etherscan-labels / GraphSense / Dune Spellbook）… | [专题指南 →](categories/04-smart-money-whale-tracking.md) | 6 项 |
| 05 | [**交易模拟执行 (EVM Simulation)、订单流与 MEV 研究基座**](#cat-05-mev-simulation-research) | **19** | ⭐ 21.5k | 涵盖以 revm 与 Foundry Anvil 为核心的 Rust 内存级 EVM 模拟引擎、Tenderly 全链路交易仿真调试生态、Flashbots Protect… | [专题指南 →](categories/05-mev-simulation-research.md) | 6 项 |
| 06 | [**智能合约现代工程框架与标准安全合约库 (Foundry/OpenZeppelin)**](#cat-06-foundry-contract-frameworks) | **20** | ⭐ 53.0k | 全面梳理以太坊及 EVM 智能合约现代工程工具链与标准安全合约库黄金栈，涵盖 Foundry (Forge/Cast/Anvil/Chisel) 与 Hardhat 3 高性… | [专题指南 →](categories/06-foundry-contract-frameworks.md) | 6 项 |
| 07 | [**合约静态分析、不变量模糊测试 (Invariant Fuzzing) 与形式化验证**](#cat-07-static-fuzzing-formal) | **17** | ⭐ 28.1k | 聚焦智能合约白帽审计与高保障协议工程的三大确定性验证支柱：覆盖基于 AST/IR 与区间分析的静态扫描器（Slither、Wake、Pyrometer）、基于 Handler… | [专题指南 →](categories/07-static-fuzzing-formal.md) | 6 项 |
| 08 | [**AI 辅助智能合约安全审计、漏洞基准 (EVMbench) 与 Skills**](#cat-08-ai-smart-contract-auditing) | **16** | ⭐ 6.63k | 聚焦大语言模型（LLM）与静态程序分析、形式化验证深度融合的智能合约安全审计前沿生态，全面涵盖 EVMbench / SmartBugs / Web3Bugs 权威漏洞评测基… | [专题指南 →](categories/08-ai-smart-contract-auditing.md) | 6 项 |
| 09 | [**Web3 公开审计竞赛平台、Immunefi 赏金与历史真实漏洞库**](#cat-09-audit-contests-reports) | **22** | ⭐ 19.1k | 系统梳理全球 Web3 公开智能合约审计竞赛平台（Code4rena、Sherlock、Cantina、CodeHawks、Hats Finance）、主流合规漏洞赏金平台（… | [专题指南 →](categories/09-audit-contests-reports.md) | 6 项 |
| 10 | [**链上 AI Agent 开发套件、钱包权限隔离与 Web3 MCP**](#cat-10-web3-ai-agent-kits) | **21** | ⭐ 27.0k | 聚焦合规安全的链上 AI Agent 核心执行套件、智能账户权限隔离（Safe 多签、ERC-7579 Session Keys 与 TEE 策略引擎）、x402 机器原生微… | [专题指南 →](categories/10-web3-ai-agent-kits.md) | 6 项 |
| 11 | [**核心 DeFi 协议参考源码 (AMM / 借贷 / 预言机 / 收益金库)**](#cat-11-defi-protocol-primitives) | **20** | ⭐ 12.0k | 汇集智能合约审计师、协议架构师与链上量化研究员必读的 22 个教科书级 DeFi 核心开源代码库与官方安全指南，全面覆盖集中流动性与单例 Hooks AMM（Uniswap… | [专题指南 →](categories/11-defi-protocol-primitives.md) | 7 项 |
| 12 | [**智能合约安全路线图、CTF 靶场 (Damn Vulnerable DeFi) 与合集**](#cat-12-web3-security-awesome) | **13** | ⭐ 15.8k | 系统梳理从零基础进阶为顶级 Web3 白帽安全研究员的实战成长路线图、经典与高阶 CTF 夺旗靶场（Damn Vulnerable DeFi、Ethernaut、Captur… | [专题指南 →](categories/12-web3-security-awesome.md) | 6 项 |

## 📑 完整分类索引表

> 💡 提示：点击每个分类标题后的 **「深度综述与图谱」** 可阅读该方向的系统方法论、选型对比、实操路线与专属 Mermaid 图。

<a id="cat-01-onchain-analytics-platforms"></a>

### 01. 链上数据分析平台、Dune SQL 查询库与协议基本面指标（21 条）

> 全面覆盖 Web3 顶级链上 SQL 数据仓库（Dune、Flipside）、开源 dbt 语义抽象模型（Spellbook）、协议基本面与机构财务终端（DefiLlama 适配器体系、Token Terminal、Artemis）、Layer 2 风险与区块空间经济引擎（L2BEAT、growthepie）以及新一代 AI Agent MCP 服务与高性能链上 ETL 工具栈。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/01-onchain-analytics-platforms.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Dune Spellbook**](https://github.com/duneanalytics/spellbook) | 开源 dbt 语义层与抽象模型 | `GitHub Repo` | 必看核心 | ⭐ 1.53k | Dune 官方维护的开源 dbt 数据转换与语义抽象层仓库，由全球链上数据工程师协同将各公链晦涩的底层合约事件转化为标准化、可跨链聚合的高阶业务分析表。 |
| [**DefiLlama TVL Adapters**](https://github.com/DefiLlama/DefiLlama-Adapters) | 开源协议指标适配器仓库 | `GitHub Repo` | 必看核心 | ⭐ 1.29k | DefiLlama 核心开源 TVL（总锁定价值）适配器代码库，包含全网各公链 DeFi 协议的智能合约金库地址清单与链上余额读取核算逻辑。 |
| [**L2BEAT**](https://github.com/l2beat/l2beat) | Layer 2 风险评估与基本面监测 | `GitHub Repo` | 必看核心 | ⭐ 663 | 以太坊 Layer 2 扩容生态最权威的开源透明度、风险审计与基本面数据监测项目，全面追踪各类 Rollup、Validium 与跨链桥的资产安全结构、吞吐性能及治理权限。 |
| [**DefiLlama Dimension Adapters**](https://github.com/DefiLlama/dimension-adapters) | 开源协议指标适配器仓库 | `GitHub Repo` | 必看核心 | ⭐ 227 | DefiLlama 负责追踪协议交易量、用户手续费（Fees）、协议留存净收入（Revenue）、持币者分红、期权与永续合约成交额等经营维度的开源适配器仓库。 |
| [**DefiLlama**](https://defillama.com) | 协议基本面与多链数据聚合平台 | `Platform` | 必看核心 | — | 全球最大、覆盖最广的开源驱动型 DeFi 与公链基本面指标聚合平台，以公开可审计的链上合约资产与现金流口径追踪数千个 Web3 协议的核心经营指标。 |
| [**Dune Analytics**](https://dune.com) | 链上 SQL 数仓与可视化平台 | `Platform` | 必看核心 | — | Web3 行业事实标准的社区驱动型链上 SQL 数据仓库与可视化分析平台，支持分析师使用 SQL 直接查询上百条公链的原始账本与合约解码表并构建交互式基本面看板。 |
| [**Token Terminal**](https://tokenterminal.com) | 机构级协议财务与基本面平台 | `Platform` | 必看核心 | — | 面向机构投资者与研究员的标准化链上财务报表与基本面估值平台，将公链与 DApp 的链上原始活动转化为遵循财务会计逻辑的收入、成本、利润及估值倍数指标。 |
| [**Paradigm Cryo**](https://github.com/paradigmxyz/cryo) | 高性能链上数据抽取与 ETL | `Framework` | 强烈推荐 | ⭐ 1.60k | Paradigm 用 Rust 打造的高吞吐 EVM 链上数据抽取工具，能够从任意 JSON-RPC 节点极速并行拉取历史账本与状态数据并直接输出为适合本地 OLAP 分析的 Parquet 文件。 |
| [**Paradigm Spice**](https://github.com/paradigmxyz/spice) | 链上数据 SDK 与查询接口 | `Framework` | 强烈推荐 | ⭐ 209 | 顶级加密投研机构 Paradigm 开源的极速 Dune 数据提取库与 CLI 工具，专为基于 Polars 与 Parquet 的现代本地量化研究与高频数据分析工作流设计。 |
| [**Dune Python Client**](https://github.com/duneanalytics/dune-client) | 链上数据 SDK 与查询接口 | `Data/API` | 强烈推荐 | ⭐ 141 | Dune Analytics 官方维护的 Python 客户端开发库，用于以编程方式调度 DuneSQL 查询、管理动态参数并将链上数仓结果集成至外部数据科学与自动化管道。 |
| [**Flipside Crypto SDK (ShroomDK)**](https://github.com/FlipsideCrypto/sdk) | 链上数据 SDK 与查询接口 | `Data/API` | 强烈推荐 | ⭐ 33 | Flipside Crypto 官方开源的多语言编程 SDK（前身为 ShroomDK），支持通过 Python、JavaScript/TypeScript 与 R 远程执行链上 SQL 查询并自动分页拉取结果。 |
| [**Artemis Analytics**](https://www.artemisanalytics.com) | 机构级协议财务与基本面平台 | `Platform` | 强烈推荐 | — | 知名的链上基本面分类学与智能投研平台，开创了区块空间行业归因与稳定币真实商业支付监测体系，并依托底层标准化链上财务数据向 AI 原生投研平台演进。 |
| [**Flipside Crypto**](https://flipsidecrypto.xyz) | 链上 SQL 数仓与可视化平台 | `Platform` | 强烈推荐 | — | 基于 Snowflake 架构的企业级多链 SQL 数据分析与智能投研平台，在 EVM 之外对 Solana、Cosmos、Aptos、Sui、NEAR 等非 EVM 公链拥有极佳的底层数据建模深度。 |
| [**DefiLlama Agent Skills & MCP**](https://github.com/DefiLlama/defillama-skills) | 链上分析 AI MCP 与 Agent 技能 | `Agent Skill` | 前沿追踪 | ⭐ 41 | DefiLlama 官方开源的 AI Agent 技能包与 MCP 工具定义仓库，将复杂的协议财务、TVL、收益率与跨链资金流向查询标准化为智能体即插即用的高可靠工具链。 |
| [**Dune Official MCP Server**](https://github.com/duneanalytics/mcp) | 链上分析 AI MCP 与 Agent 技能 | `MCP Server` | 前沿追踪 | ⭐ 2 | Dune 官方推出的 Model Context Protocol (MCP) 服务器项目，让大语言模型与编码智能体能够自主探索 100+ 区块链数据集、编写调优 DuneSQL 并提取链上分析结论。 |
| [**Open Source Observer (OSO)**](https://github.com/opensource-observer/oso) | 开发者生态与链上影响力评估 | `GitHub Repo` | 前沿追踪 | ⭐ 1 | 开源的公共物品与 Web3 生态影响力数据平台仓库，将链下开源代码贡献、软件包依赖网络与链上用户采用度、Gas 经济贡献打通融合的跨维分析基础设施。 |
| [**Ethereum ETL**](https://github.com/blockchain-etl/ethereum-etl) | 高性能链上数据抽取与 ETL | `Framework` | 进阶扩展 | ⭐ 3.13k | 经典的开源以太坊与 EVM 兼容链 ETL 数据工程套件，可将原始区块链账本持续抽取并加载至 Google BigQuery、PostgreSQL 或数据湖以构建私有链上分析数仓。 |
| [**Optimism Superchain Analytics (op-analytics)**](https://github.com/ethereum-optimism/op-analytics) | 公链生态开源分析与参考查询 | `GitHub Repo` | 进阶扩展 | ⭐ 155 | Optimism 基金会数据团队开源的 Superchain 多链生态数据分析工具箱与指标模型仓库，呈现了大型 Layer 2 联盟链生态如何系统化构建基本面与治理评估管道。 |
| [**DuneQueryRepo**](https://github.com/duneanalytics/DuneQueryRepo) | Dune SQL 查询工程与版本管理 | `GitHub Repo` | 进阶扩展 | ⭐ 28 | Dune 官方提供的 SQL 查询工程化管理与 Git 版本控制模板仓库，支持将线上看板背后的全部 SQL 脚本双向同步至本地代码库进行协同审查与 CI/CD 发布。 |
| [**Awesome Blockchain Analytics**](https://github.com/ishandutta2007/Awesome-Blockchain-Analytics) | 链上分析生态全景导航与索引 | `Awesome List` | 进阶扩展 | ⭐ 6 | 社区维护的区块链数据分析资源全景导航列表，汇集了主流商业链上分析 SaaS 平台、开源数据管道工程项目、公开数据集及学术图分析工具。 |
| [**CoW Protocol Dune Queries**](https://github.com/cowprotocol/dune-queries) | 协议生产级 Dune SQL 查询库 | `GitHub Repo` | 进阶扩展 | ⭐ 5 | 头部意图驱动型 DEX 聚合协议 CoW Protocol 官方开源的生产级 Dune SQL 查询仓库，是学习复杂链上交易微观结构与协议财务指标建模的优质参考范本。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] MCP 原生 Agentic 链上投研闭环：追踪 Dune MCP、DefiLlama Agent Skills 与 Open Source Observer 从自然语言转 SQL（Text-to-SQL）向多步自主假设验证、跨表异常归因的智能体工作流演进。
- [ ] 链上 GAAP 会计准则统一与机构财报整合：关注 Token Terminal 整合 Artemis 加密数据业务后，行业对代币回购销毁、质押分红、激励摊销及真实链上净现金流（Onchain Net Income）的标准化披露演进。
- [ ] 模块化区块链与跨 Rollup 经济账本核算：追踪 L2BEAT 与 growthepie 对 Blob 动态 DA 成本、共享排序器收益分配、应用链（Appchain）及跨链意图结算（Intents/Solvers）的净毛利率度量方法。
- [ ] 亚秒级实时流式索引与离线 OLAP 数仓融合：关注 Dune Sim APIs / Sim IDX 等新一代低延迟实时索引层与传统分析型 SQL 数仓的架构融合，填补实时风控交易与离线基本面研究之间的时延鸿沟。
- [ ] 真实经济价值（REV）与反女巫留存过滤算法：追踪各大分析平台如何利用图聚类与行为指纹剔除空投猎人、MEV 夹子与刷量机器人噪音，提炼有机用户留存率与单用户真实经济贡献。
- [ ] 链下研发投入与链上价值捕获的全域归因：关注以 Open Source Observer 为代表的跨界数据平台如何打通 GitHub 代码演进、开源依赖图谱与链上协议费用增量的定量因果评估。

</details>

<a id="cat-02-blockchain-indexers-etl"></a>

### 02. 高性能区块链索引器、Subgraph 与链上数据 ETL 引擎（19 条）

> 全面覆盖区块链历史与实时数据拉取、ABI/IDL 解码、区块重组（Reorg）状态回滚、Subgraph 映射以及面向 OLTP/OLAP 数仓的高吞吐链上数据 ETL 开源基础设施，涵盖极速列式提取引擎（Cryo、HyperSync）、现代全栈应用索引框架（Ponder、Envio HyperIndex、rindexer、Shovel）、去中心化索引与流处理协议（The Graph、Substreams、Subsquid、SubQuery）、异构高并发管道（Yellowstone gRPC、Carbon、Apibara）及 AI 原生链上查询 MCP 工具。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/02-blockchain-indexers-etl.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**The Graph Node**](https://github.com/graphprotocol/graph-node) | 去中心化 Subgraph 与数据湖索引网络 | `GitHub Repo` | 必看核心 | ⭐ 3.17k | 去中心化链上索引协议 The Graph 的官方核心 Rust 节点实现，负责摄取 EVM 及多链区块事件、在 WebAssembly 运行时中执行开发者编写的 Subgraph 映射逻辑，并将结构化实体存入 PostgreSQL 以提供标准 Gr… |
| [**Subsquid (SQD) Squid SDK**](https://github.com/subsquid/squid-sdk) | 去中心化 Subgraph 与数据湖索引网络 | `Framework` | 必看核心 | ⭐ 1.35k | 模块化 TypeScript 区块链 ETL 与高性能批量索引开发套件，结合去中心化 SQD Network 数据湖归档架构，广泛支持 EVM、Solana 与 Substrate/Polkadot 生态的海量链上数据抽取、转换与 GraphQL/… |
| [**Ponder**](https://github.com/ponder-sh/ponder) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 必看核心 | ⭐ 1.16k | 面向以太坊与 EVM 兼容链的开源全栈 TypeScript 应用级数据索引框架，允许开发者用纯 TypeScript 编写合约事件与交易调用处理逻辑，自动持久化至 PostgreSQL（或本地 PGlite）并即时生成生产级查询 API。 |
| [**Yellowstone gRPC (Dragon's Mouth)**](https://github.com/rpcpool/yellowstone-grpc) | 底层流式摄取、并行 Wasm 与多链插件管道 | `GitHub Repo` | 必看核心 | ⭐ 1.04k | Triton One 开源维护的 Solana 高性能 Geyser 插件与 gRPC 流传输组件（代号 Dragon's Mouth），直接从验证者节点运行时以超低延迟双向 gRPC / Protobuf 流实时推送账户变更、交易执行、Slot… |
| [**Envio HyperIndex**](https://github.com/enviodev/hyperindex) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 必看核心 | ⭐ 580 | Envio 打造的超高速多链智能合约索引框架（支持各类 EVM 网络与 Fuel 等），开发者通过配置文件声明合约 ABI 与 GraphQL Schema，并使用 TypeScript/JavaScript/ReScript 编写事件处理器即可构… |
| [**StreamingFast Substreams**](https://github.com/streamingfast/substreams) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 必看核心 | ⭐ 249 | StreamingFast 为 The Graph 生态打造的大规模并行化流式区块链数据处理引擎，开发者使用 Rust 编写可组合的 Map/Store 数据转换模块并编译为 WebAssembly，支持在 EVM、Solana、 Starknet… |
| [**SubQuery (subql)**](https://github.com/subquery/subql) | 去中心化 Subgraph 与数据湖索引网络 | `Framework` | 强烈推荐 | ⭐ 18.7k | 通用开源多链数据索引框架，支持 Ethereum/EVM、Polkadot/Substrate、Cosmos、Stellar 等上百条异构区块链网络，允许开发者通过 TypeScript 转换链上状态与事件并构建高性能 GraphQL API。 |
| [**Blockscout**](https://github.com/blockscout/blockscout) | 全链区块浏览器索引、AI MCP 与架构指南 | `Platform` | 强烈推荐 | ⭐ 4.80k | 业界部署最广泛的开源全功能 EVM 区块浏览器与全链级数据索引平台，是各类以太坊 L2 Rollup、OP Stack / Arbitrum Orbit 应用链以及企业联盟链自建全量链上账本索引、合约验证与开放数据 API 的基础设施标配。 |
| [**rindexer**](https://github.com/joshstevens19/rindexer) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 强烈推荐 | ⭐ 766 | 基于 Rust 构建的高速开源零代码/低代码 EVM 区块链索引工具集，旨在以最小样板代码开销实现智能合约事件与原生交易的高吞吐解码、落库与实时查询服务。 |
| [**Carbon (Solana Indexer)**](https://github.com/sevenlabs-hq/carbon) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 强烈推荐 | ⭐ 650 | Seven Labs 开源的模块化 Rust Solana 专用索引器与实时数据管道框架，帮助开发者快速构建面向 Solana 复杂智能合约指令、账户状态变更及跨程序调用（CPI）的强类型解码与存储后端。 |
| [**Shovel**](https://github.com/indexsupply/shovel) | 新一代 EVM 与多链应用级索引框架 | `GitHub Repo` | 强烈推荐 | ⭐ 254 | Index Supply 开源的轻量级 Go 语言以太坊至 PostgreSQL 同步索引器，通过简洁的声明式 JSON 配置将任意标准 JSON-RPC 节点上的区块、交易与日志原子化同步到关系型数据库中。 |
| [**Envio HyperSync Client (Rust)**](https://github.com/enviodev/hypersync-client-rust) | 极速链上数据提取与批量 ETL 引擎 | `Data/API` | 强烈推荐 | ⭐ 38 | Envio HyperSync 高性能链上数据检索层的核心开源 Rust 客户端SDK，旨在作为传统慢速 JSON-RPC 的二进制流式替代方案，支持以极高吞吐批量读取区块、交易、事件日志与执行 Traces。 |
| [**Chainbase Manuscript**](https://github.com/chainbase-labs/manuscript-core) | 全链区块浏览器索引、AI MCP 与架构指南 | `Framework` | 前沿追踪 | ⭐ 694 | Chainbase 开源的可编程链上数据流与本地化 ETL 编排框架（Rust/Go 核心），支持开发者在本地或云端利用统一 SQL 算子对海量多链数据集进行流批一体转换与定制化落库。 |
| [**Apibara DNA**](https://github.com/apibara/dna) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 前沿追踪 | ⭐ 218 | Apibara Direct Node Access (DNA) 开源跨链流式数据协议与索引器开发框架，旨在将链上实时区块与历史状态流安全规范化，并在自动感知处理链重组（Reorg-aware）的前提下无缝投递至各类 Web2 数据库与消息队列。 |
| [**Subgraph MCP Server**](https://github.com/graphops/subgraph-mcp) | 全链区块浏览器索引、AI MCP 与架构指南 | `MCP Server` | 前沿追踪 | ⭐ 8 | GraphOps 面向 The Graph 去中心化索引网络构建的开源 Model Context Protocol (MCP) 服务端，赋予 AI 编码助手与自主智能体检索公共 Subgraph、自动解析 GraphQL Schema 并以自然语… |
| [**TrueBlocks Core**](https://github.com/TrueBlocks/trueblocks-core) | 极速链上数据提取与批量 ETL 引擎 | `GitHub Repo` | 进阶扩展 | ⭐ 1.09k | 主打本地数据主权与极致轻量化设计的以太坊地址级索引引擎（含 chifra 命令行工具），直接从本地节点扫描构建全链地址出现索引（Appearance Index），实现无需云端重型数据库的亚秒级账户历史查询与精准会计对账。 |
| [**DipDup**](https://github.com/dipdup-io/dipdup) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 进阶扩展 | ⭐ 274 | 面向 Python 开发者与量化数据团队的声明式多链选择性索引框架（支持 EVM、Starknet、Tezos 等生态），无需编写底层区块同步和数据库迁移样板代码即可将合约事件接入 Python 数据处理与机器学习栈。 |
| [**StreamingFast Firehose Core**](https://github.com/streamingfast/firehose-core) | 底层流式摄取、并行 Wasm 与多链插件管道 | `GitHub Repo` | 进阶扩展 | ⭐ 35 | 区块链无关的文件驱动流式区块摄取底座（Firehose 核心栈），通过在全节点内部插桩直接导出高信息密度的扁平化区块文件（Flat Files）至对象存储，为 Substreams 及下游高性能索引集群提供高可靠顺序区块流。 |
| [**Ethereum.org Data and Analytics Guide**](https://ethereum.org/en/developers/docs/data-and-analytics/) | 全链区块浏览器索引、AI MCP 与架构指南 | `Guide` | 进阶扩展 | — | 以太坊官方开发者文档中的“链上数据与分析（Data and Analytics）”权威架构指南，系统阐释了智能合约事件日志的底层布隆过滤器检索局限、链上索引器（Indexers）核心设计模式、Subgraph 生命周期与离线数据仓库构建范式。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] 执行客户端内嵌索引扩展（如 Reth Execution Extensions / ExEx）：直接在节点执行层内存进程内运行自定义 Rust 索引与 ETL 逻辑，彻底消除 JSON-RPC 进程间通信与序列化开销。
- [ ] 高吞吐并行 EVM 与超短区块时间（Monad、MegaETH 毫秒级出块）带来的实时流式状态同步、乐观预确认（Pre-confirmations）与极高频 Reorg 回滚架构演进。
- [ ] 可验证索引与零知识协处理器（ZK Coprocessors & Verifiable Indexing）：为离线 ETL 与 Subgraph 查询结果附加零知识有效性证明或密码学承诺，实现无需信任的跨链历史状态读取。
- [ ] 列式数据湖与边缘高速传输协议普及（Apache Arrow / Parquet / Iceberg + Cap'n Proto）：替代传统文本态 JSON-RPC 成为海量链上历史回填、量化特征工程与机器学习训练的标准数据底座。
- [ ] AI Agent 原生链上语义层与 MCP 标准化（如 Subgraph MCP、自然语言转 SQL/GraphQL）：将实时解码后的多链结构化指标直接注入大模型上下文，驱动自动化链上投研与风控智能体。
- [ ] EIP-4444（历史区块数据过期修剪）落地后的去中心化历史归档网络（Portal Network、SQD 数据湖、Firehose Flat Files）与轻量本地主权索引器协同演进。

</details>

<a id="cat-03-multichain-dev-sdks"></a>

### 03. 现代多链交互核心 SDK 与高性能节点栈 (viem/alloy/Reth)（19 条）

> 全面梳理 EVM 与 Solana 现代多链交互核心 SDK（viem、Alloy、ethers.js、web3.py、@solana/kit、Anchor、Helius SDK）与高性能底层执行及流式读取节点栈（Reth、Revm、Geth、Erigon、Agave、Firedancer、Yellowstone gRPC、eRPC），覆盖从前端编译期类型安全交互到节点内存级状态流订阅的完整架构体系。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/03-multichain-dev-sdks.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Go Ethereum (Geth)**](https://github.com/ethereum/go-ethereum) | EVM 高性能执行客户端与节点栈 | `GitHub Repo` | 必看核心 | ⭐ 51.5k | 以太坊协议官方 Go 语言实现与最久经实战检验的执行层客户端基石，承载着主网核心验证与绝大多数生态 L2 衍生客户端（如 op-geth）的底层代码库。 |
| [**ethers.js**](https://github.com/ethers-io/ethers.js) | EVM TypeScript/JS 核心 SDK | `GitHub Repo` | 必看核心 | ⭐ 8.73k | 历史最悠久、生态覆盖极广的 JavaScript/TypeScript 以太坊完整钱包实现与链上交互核心库，广泛应用于前端应用、Hardhat 测试脚本与后端服务。 |
| [**Reth**](https://github.com/paradigmxyz/reth) | EVM 高性能执行客户端与节点栈 | `GitHub Repo` | 必看核心 | ⭐ 5.89k | 由 Paradigm 使用 Rust 构建的模块化、超高速以太坊执行层客户端，既可作为主网与 OP Stack L2 高性能全节点/归档节点运行，也可作为 SDK 库嵌入自定义链基础设施。 |
| [**web3.py**](https://github.com/ApeWorX/web3.py) | EVM Python 与后端 SDK | `GitHub Repo` | 必看核心 | ⭐ 5.54k | 以太坊官方生态标准 Python 交互 SDK，支持同步与异步连接本地或远程 EVM 节点、编解码 ABI、签发交易以及订阅链上事件日志。 |
| [**Anchor Framework**](https://github.com/otter-sec/anchor) | Solana 交互 SDK 与开发框架 | `Framework` | 必看核心 | ⭐ 5.18k | Solana 生态事实标准的智能合约（Program）Rust eDSL 开发框架与客户端 SDK 生成套件，大幅降低了 Solana 账户模型安全校验与跨端交互门槛。 |
| [**viem**](https://github.com/wevm/viem) | EVM TypeScript/JS 核心 SDK | `GitHub Repo` | 必看核心 | ⭐ 3.65k | 现代以太坊及 EVM 兼容链的 TypeScript 标准交互接口，提供轻量级、可组合且具备极致编译期类型安全的 JSON-RPC、智能合约读写与账户签名原语。 |
| [**Alloy**](https://github.com/alloy-rs/alloy) | EVM Rust 高性能 SDK | `GitHub Repo` | 必看核心 | ⭐ 1.36k | 新一代高性能 Rust 以太坊与 EVM 核心开发库套件（ethers-rs 的官方彻底重构继任者），作为 Rust EVM 基础设施层的统一标准构建块。 |
| [**Solana Kit (@solana/kit)**](https://github.com/anza-xyz/kit) | Solana 交互 SDK 与开发框架 | `GitHub Repo` | 必看核心 | ⭐ 707 | 由 Solana 核心工程团队 Anza 打造的新一代模块化 JavaScript/TypeScript SDK（原 @solana/web3.js 2.x 演进版），全面重构了 RPC 通信、交易编排与密钥签名体系。 |
| [**Helius TypeScript SDK**](https://github.com/helius-labs/helius-sdk) | Solana 增强 RPC 与数据流 SDK | `Data/API` | 必看核心 | ⭐ 308 | Solana 头部基础设施平台 Helius 的官方 TypeScript/JavaScript SDK，在标准 RPC 之上提供面向生产级应用的资产索引、智能交易发送与结构化事件监听接口。 |
| [**Wagmi**](https://github.com/wevm/wagmi) | EVM TypeScript/JS 核心 SDK | `Framework` | 强烈推荐 | ⭐ 6.77k | 基于 viem 构建的 EVM 响应式前端应用开发框架，为 React、Vue 等前端生态提供超过 20 个开箱即用的钱包连接、合约交互与链上状态同步 Hooks。 |
| [**Erigon**](https://github.com/erigontech/erigon) | EVM 高性能执行客户端与节点栈 | `GitHub Repo` | 强烈推荐 | ⭐ 3.63k | 面向高存储效率与深度历史状态查询优化的以太坊高性能执行客户端（Go 语言为主），是自建全量归档节点（Archive Node）与链上追踪分析的主力选择。 |
| [**Solana Web3.js (1.x Classic)**](https://github.com/solana-foundation/solana-web3.js) | Solana 交互 SDK 与开发框架 | `GitHub Repo` | 强烈推荐 | ⭐ 2.78k | 经典的 Solana JavaScript/TypeScript 单体交互 SDK（1.x 分支），目前处于稳定安全维护模式，仍是维护存量 Solana 应用与集成旧版生态插件的必备基础库。 |
| [**Revm**](https://github.com/bluealloy/revm) | EVM 高性能执行客户端与节点栈 | `GitHub Repo` | 强烈推荐 | ⭐ 2.27k | 专注于极致执行速度、简洁架构与高可嵌入性的 Rust 以太坊虚拟机（EVM）实现，广泛用于节点执行引擎、交易模拟仿真器与 zkEVM。 |
| [**Agave Validator Client**](https://github.com/anza-xyz/agave) | Solana 高性能验证器与 Geyser 数据栈 | `GitHub Repo` | 强烈推荐 | ⭐ 2.03k | 由 Anza 维护的 Solana 核心验证节点与 RPC 节点客户端实现（原 Solana Labs 验证器代码库主干演进版），支撑着 Solana 主网的共识执行与基础 RPC 服务。 |
| [**Solders**](https://github.com/kevinheavey/solders) | Solana 交互 SDK 与开发框架 | `GitHub Repo` | 强烈推荐 | ⭐ 454 | 使用 Rust 编写的高性能 Solana Python 核心工具包，作为 solana-py 与 anchorpy 的底层计算引擎，提供原生级速度的交易构建、Borsh 编解码与签名能力。 |
| [**Helius Rust SDK**](https://github.com/helius-labs/helius-rust-sdk) | Solana 增强 RPC 与数据流 SDK | `GitHub Repo` | 强烈推荐 | ⭐ 195 | Helius 官方推出的异步 Rust SDK，专为在 Solana 上构建低延迟后端服务、链上监控器与自动化资产管理系统的 Rust 工程师打造。 |
| [**Firedancer**](https://github.com/firedancer-io/firedancer) | Solana 高性能验证器与 Geyser 数据栈 | `GitHub Repo` | 前沿追踪 | ⭐ 1.59k | 由 Jump Crypto 使用 C/C++ 从零构建的独立、超高性能 Solana 验证节点客户端，旨在彻底突破网络 I/O 与硬件吞吐瓶颈并实现多客户端容错。 |
| [**eRPC**](https://github.com/erpc/erpc) | 高性能 RPC 路由与批量数据抽取 | `Platform` | 前沿追踪 | ⭐ 819 | 专为高频读取、链上索引器与高并发前端设计的开源容错 EVM/多链 RPC 反向代理、负载均衡与智能缓存网关。 |
| [**Codama**](https://github.com/codama-idl/codama) | Solana 交互 SDK 与开发框架 | `Framework` | 前沿追踪 | ⭐ 477 | 面向现代 Solana 生态的标准化 IDL（接口定义语言）转换与多语言客户端 SDK 自动生成工具链，深度适配新一代 @solana/kit 架构。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] Reth Execution Extensions (ExEx) 与 Storage V2 在专属 Rollup 排序器、进程内实时风控及零 ETL 索引器中的大规模生产落地
- [ ] Alloy 生态对 EVM 全栈 Rust 工具链的彻底统一（含 OP Stack / Arbitrum 扩展网络类型抽象与异步 Provider 中间件标准化）
- [ ] Solana 客户端生态从 @solana/web3.js 1.x 向 @solana/kit + Codama IDL 自动化多语言代码生成管线的全面迁移
- [ ] Firedancer 与 Frankendancer 在 Solana 主网验证节点中的占比提升及其对超低延迟 Geyser 数据消费吞吐上限的重塑
- [ ] EIP-7702 账户抽象与跨链意图（Intents）原语在 viem / Wagmi / Alloy 标准客户端 Action 层的原生内置支持
- [ ] 面向高吞吐链上分析的 JSON-RPC 替代传输层（如列式二进制流 HyperSync、Yellowstone gRPC 与重组感知边缘缓存网关 eRPC）的普及

</details>

<a id="cat-04-smart-money-whale-tracking"></a>

### 04. 聪明钱地址画像、大额异动监控与链上风险识别（20 条）

> 涵盖 Arkham 与 Nansen 聪明钱归因画像方法论、开源多链地址标签集（etherscan-labels / GraphSense / Dune Spellbook）、EVM 与 Solana 实时巨鲸异动 Telegram 监控引擎、以及 GoPlus 代币蜜罐/貔貅检测与 Revoke.cash 授权风险治理的全栈开源情报与防御体系。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/04-smart-money-whale-tracking.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Revoke.cash**](https://github.com/RevokeCash/revoke.cash) | 合约蜜罐/貔貅检测与授权安全防护 | `Security Tool` | 必看核心 | ⭐ 785 | 行业标准的开源多链代币授权（Token Allowances）风险检查与一键撤销工具，帮助用户定期清理高危或闲置的无限额智能合约授权以防止资产被盗。 |
| [**etherscan-labels**](https://github.com/brianleect/etherscan-labels) | 开源地址标签库与链上归因数据集 | `GitHub Repo` | 必看核心 | ⭐ 289 | 开源社区广泛采用的 EVM 多链（Ethereum、BSC、Polygon 等）区块浏览器公开地址标签数据集与自动化采集工具，适合作为自研地址画像系统的冷启动种子库。 |
| [**OpenZeppelin Monitor**](https://github.com/OpenZeppelin/openzeppelin-monitor) | 开源 EVM/Solana 钱包异动监控 Bot | `Security Tool` | 必看核心 | ⭐ 149 | OpenZeppelin 基于 Rust 构建的高性能模块化多链链上监控服务，支持实时监听 EVM 与多链特定地址大额转账、合约调用及异常状态并触发毫秒级多渠道告警。 |
| [**Arkham Intelligence (Ultra Entity Resolution)**](https://intel.arkm.com) | 聪明钱方法论与实体画像平台 | `Platform` | 必看核心 | — | 基于自研 AI 实体解析引擎 Ultra 的多链去匿名化与巨鲸资金流监控平台，将链上资金拓扑特征与链下公开情报（OSINT）深度融合映射真实机构与巨鲸实体。 |
| [**GoPlus Security API & Documentation**](https://docs.gopluslabs.io) | 合约蜜罐/貔貅检测与授权安全防护 | `Data/API` | 必看核心 | — | Web3 行业通用的多链开放安全基础设施 API（覆盖 EVM 主流链与 Solana），提供代币合约蜜罐/貔貅检测、恶意地址识别、授权风险评估与钓鱼站点核验。 |
| [**Nansen Smart Money Methodology & Technical Reference**](https://docs.nansen.ai/guides/data-methodology-technical-reference) | 聪明钱方法论与实体画像平台 | `Guide` | 必看核心 | — | 业内权威的聪明钱（Smart Money）地址筛选与链上实体归因技术规范指南，详述如何基于风险调整后收益、DEX 已实现盈亏（Realized PnL）与反女巫过滤构建高胜率地址库。 |
| [**Rotki**](https://github.com/rotki/rotki) | 聪明钱方法论与实体画像平台 | `GitHub Repo` | 强烈推荐 | ⭐ 4.12k | 隐私优先的开源自托管多链资产组合追踪、地址行为审计与历史盈亏核算终端，支持 Ethereum、L2、Bitcoin 与 Solana 等多链地址监控。 |
| [**Scam Sniffer Scam Database**](https://github.com/scamsniffer/scam-database) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 强烈推荐 | ⭐ 274 | 由 Web3 反欺诈团队 Scam Sniffer 开源维护的高频更新钓鱼域名与恶意地址威胁情报库，广泛用于钱包拦截网关与链上资金对手方风险筛查。 |
| [**Forta Detection Bot Examples**](https://github.com/forta-network/forta-bot-examples) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 126 | 链上实时运行时安全与威胁检测网络 Forta 官方维护的检测机器人示例集，演示如何解析交易调用栈（Traces）与事件日志构建自定义风控告警。 |
| [**GraphSense TagPacks**](https://github.com/graphsense/graphsense-tagpacks) | 开源地址标签库与链上归因数据集 | `GitHub Repo` | 强烈推荐 | ⭐ 41 | 开源加密资产取证与图分析平台 GraphSense 的机器可读地址归因标签库，覆盖 Bitcoin、Ethereum、Tron 等多链机构实体、交易所与合规风险标注。 |
| [**GoPlus Python SDK (goplus-sdk-python)**](https://github.com/GoPlusSecurity/goplus-sdk-python) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 强烈推荐 | ⭐ 13 | GoPlus 官方维护的 Python 语言安全检测 SDK，便于在 Python 巨鲸监控 Bot 与量化数据分析管道中无缝嵌入合约貔貅与地址黑名单核查。 |
| [**Rabby Security Engine**](https://github.com/RabbyHub/rabby-security-engine) | 合约蜜罐/貔貅检测与授权安全防护 | `Security Tool` | 强烈推荐 | ⭐ 4 | Rabby Wallet 开源的交易签名前风控评估与威胁判定引擎，通过对交易模拟结果和上下文特征执行多维安全规则匹配以拦截恶意授权与资产抽干。 |
| [**WhalegodTG**](https://github.com/SoCloseSociety/WhalegodTG) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 4 | 支持 Solana 与 Ethereum 双生态的开源实时巨鲸与聪明钱异动 Telegram 监控 Bot，具备精细化交易意图分类、动态钱包标签与抗洪峰告警能力。 |
| [**Solwatch v2**](https://github.com/0xsamyy/solwatch-v2) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 1 | 基于 Go 语言与 WebSockets 构建的轻量级自托管 Solana 聪明钱追踪 Telegram Bot，专注于低资源占用与高信噪比的签名交易解析推送。 |
| [**Whale Tracker MCP (whale-tracker-mcp)**](https://github.com/kukapay/whale-tracker-mcp) | AI 智能体链上监控与情报聚合 | `MCP Server` | 前沿追踪 | ⭐ 60 | 基于 Python 与 Whale Alert API 实现的巨鲸大额转账追踪 MCP Server，使大语言模型能够在对话工作流中实时拉取跨链巨鲸资金异动并做归因解读。 |
| [**GoPlus Security MCP Server (goplus-mcp)**](https://github.com/GoPlusSecurity/goplus-mcp) | 合约蜜罐/貔貅检测与授权安全防护 | `MCP Server` | 前沿追踪 | ⭐ 7 | GoPlus 官方推出的 Web3 安全 Model Context Protocol (MCP) Server，赋予 AI Agent 原生调用多链代币安全审计、貔貅盘识别与地址风控的能力。 |
| [**Honeypot Detector MCP (honeypot-detector-mcp)**](https://github.com/kukapay/honeypot-detector-mcp) | AI 智能体链上监控与情报聚合 | `MCP Server` | 前沿追踪 | ⭐ 3 | 面向 Ethereum、BSC 与 Base 等 EVM 网络的合约蜜罐/貔貅风险检测 MCP Server，协助 AI 投研助手自动化筛查无法卖出或暗藏极端税率的恶意代币。 |
| [**Awesome OSINT Blockchain Analysis**](https://github.com/aaarghhh/awesome_osint_blockchain_analysis) | AI 智能体链上监控与情报聚合 | `Awesome List` | 进阶扩展 | ⭐ 376 | 专注于区块链开源情报（OSINT）、链上取证溯源、内部老鼠仓簇（Insider Clusters）识别与女巫地址关联图谱调查的工具及方法论精选索引。 |
| [**Handi-Cat Solana Wallet Tracker**](https://github.com/DracoR22/handi-cat_wallet-tracker) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 进阶扩展 | ⭐ 208 | 基于 TypeScript、Prisma 与 @solana/web3.js 构建的开源 Solana 钱包跟单监控 Telegram Bot，深度覆盖 Raydium、Jupiter 与 Pump.fun 交易解析。 |
| [**Revoke.cash Approval Exploit List**](https://github.com/RevokeCash/approval-exploit-list) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 进阶扩展 | ⭐ 18 | 由 Revoke.cash 维护的开源智能合约授权漏洞与历史攻击合约地址数据库，支撑钱包授权漏洞体检器（Exploit Checker）的核心威胁情报匹配。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] AI Agent + MCP 实时链上风控协同：通过 GoPlus MCP、Whale Tracker MCP 等协议，使大模型智能体在捕获巨鲸异动瞬间自动完成合约蜜罐验毒与交易对手方背景尽调。
- [ ] 反分仓与反洗钱图神经网络（GNN）聚类：针对聪明钱高频使用临时中转钱包、隐私池与跨链意图协议拆分仓位的趋势，发展多跳时序图聚类与跨链资金流归因算法。
- [ ] EIP-7702 账户抽象下的新型授权风险审计：随着 EOA 钱包支持委托合约代码执行，传统 ERC-20 Allowance 监控正向委托字节码白名单校验与批量会话密钥回收演进。
- [ ] 基于本地轻量级 EVM/SVM 执行器的毫秒级前置交易模拟：利用 Rust revm 与 Solana 本地状态分叉，在告警推送前动态模拟“买入—区块推进—卖出”全链路以识别延时触发型动态貔貅盘。
- [ ] 链上老鼠仓簇（Insider Clusters）与捆绑交易（Bundled Launches）识别：围绕 Solana Jito Bundle 与 EVM 创世区块狙击行为，构建早期筹码集中度与同源资金分发可视化预警。
- [ ] 开放可验证标签协议（Open Attestation Labels）：利用 EAS（Ethereum Attestation Service）等链上证明标准构建去中心化、可溯源且防篡改的公共风险地址与实体标签共享网络。

</details>

<a id="cat-05-mev-simulation-research"></a>

### 05. 交易模拟执行 (EVM Simulation)、订单流与 MEV 研究基座（19 条）

> 涵盖以 revm 与 Foundry Anvil 为核心的 Rust 内存级 EVM 模拟引擎、Tenderly 全链路交易仿真调试生态、Flashbots Protect 与 MEV Blocker 抗夹子隐私订单流路由，以及 mev-boost、rbuilder、Artemis 和 Brontes 等 PBS 区块构建与合规 MEV 归因研究基座。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/05-mev-simulation-research.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Foundry (Anvil & Cast)**](https://github.com/foundry-rs/foundry) | EVM 内存模拟引擎 | `Framework` | 必看核心 | ⭐ 10.8k | 基于 Rust 与 revm 构建的以太坊开发与本地仿真工具链，其中 Anvil 内存节点与 `cast call --trace` 被广泛用于交易上链前的本地预执行与白帽防御验证。 |
| [**Artemis**](https://github.com/paradigmxyz/artemis) | MEV 架构教学与链上归因 | `Framework` | 必看核心 | ⭐ 2.98k | Paradigm 开源的模块化 Rust MEV 架构参考与教学框架，结构清晰、解耦度高，是理解链上事件流处理、内存池预模拟与原子捆绑提交机制的经典架构教材。 |
| [**mev-boost**](https://github.com/PBS-Foundation/mev-boost) | PBS 区块构建基座 | `GitHub Repo` | 必看核心 | ⭐ 1.46k | 以太坊提议者-构建者分离（PBS）官方开源中间件，允许验证者节点通过多个中继（Relays）从竞争性区块构建市场安全获取高收益区块头。 |
| [**rbuilder**](https://github.com/flashbots/rbuilder) | PBS 区块构建基座 | `GitHub Repo` | 必看核心 | ⭐ 580 | Flashbots 开源的新一代工业级 Rust 以太坊区块构建器（Block Builder），完整展示了大规模订单流聚合、并行 EVM 交易模拟冲突消解与最优区块排序的核心工程实现。 |
| [**Flashbots Protect RPC**](https://docs.flashbots.net/flashbots-protect/overview) | 抗夹子保护与订单流路由 | `Data/API` | 必看核心 | — | Flashbots 面向普通用户、钱包与 DApp 提供的抗夹子隐私交易 RPC 服务，在后台自动完成预模拟校验并将订单流安全分发至注册区块构建者。 |
| [**MEV Blocker RPC**](https://mevblocker.io) | 抗夹子保护与订单流路由 | `Data/API` | 必看核心 | — | 由 CoW DAO 生态维护的开放式抗 MEV 隐私保护 RPC 与订单流拍卖（OFA）网络，在待打包区块中预模拟交易并实时过滤回滚或恶意抢跑行为。 |
| [**Tenderly Simulation Platform & Virtual TestNets**](https://tenderly.co) | 交易仿真调试生态 | `Platform` | 必看核心 | — | 业界领先的云端 EVM 交易仿真与可观测性平台，提供毫秒级预执行干跑（Dry-run）、源码级调用栈解码与 Gas 剖析，广泛集成于主流钱包防欺诈预检与 DeFi 聚合器。 |
| [**Flashbots MEV Research**](https://github.com/flashbots/mev-research) | MEV 架构教学与链上归因 | `Guide` | 强烈推荐 | ⭐ 1.01k | Flashbots 官方开放学术与应用研究大本营，系统汇集了关于订单流市场结构、拍卖机制设计、跨域 MEV 及隐私计算在区块构建中应用的同行评审研究。 |
| [**Brontes**](https://github.com/SorellaLabs/brontes) | MEV 架构教学与链上归因 | `Security Tool` | 强烈推荐 | ⭐ 680 | 基于 Reth 构建的超高性能开源区块链分析与系统化 MEV 检测归因引擎，帮助协议设计者与安全审计团队量化链上价值流失（LVR）并评估抗夹子机制有效性。 |
| [**Tenderly CLI**](https://github.com/Tenderly/tenderly-cli) | 交易仿真调试生态 | `GitHub Repo` | 强烈推荐 | ⭐ 589 | Tenderly 官方开源命令行工具，用于在本地开发与运维环境中管理合约项目配置、触发交易仿真验证、同步虚拟测试网及追踪链上合约执行异常。 |
| [**CoW Protocol Off-Chain Services**](https://github.com/cowprotocol/services) | 抗夹子保护与订单流路由 | `GitHub Repo` | 强烈推荐 | ⭐ 320 | CoW Protocol 核心 Rust 链下服务仓库，实现了需求巧合（Coincidence of Wants）撮合与批量拍卖（Batch Auctions）求解器架构，是意图驱动型抗 MEV 交易系统的开源典范。 |
| [**revm-inspectors**](https://github.com/paradigmxyz/revm-inspectors) | EVM 内存模拟引擎 | `GitHub Repo` | 强烈推荐 | ⭐ 260 | 专为 revm 打造的 EVM 执行钩子（Hooks）与追踪检查器集合，支持在单步操作码与子调用层级提取完整执行轨迹、资产变动与报错原因。 |
| [**MEV-Share Protocol**](https://github.com/flashbots/mev-share) | 抗夹子保护与订单流路由 | `Guide` | 强烈推荐 | ⭐ 148 | 开源订单流共享与撮合协议规范，定义了钱包、用户与合规搜索者之间的可编程交易隐私匹配机制，确保用户在不暴露被夹风险的前提下捕获交易正外部性返佣。 |
| [**Tevm**](https://github.com/evmts/tevm) | EVM 内存模拟引擎 | `Framework` | 前沿追踪 | ⭐ 449 | 原生运行于 Node.js、Bun、Deno 与浏览器环境的轻量级以太坊内存客户端，将本地 EVM 状态分叉与交易预模拟能力直接引入 TypeScript 应用与智能钱包前端。 |
| [**SUAVE (suave-geth)**](https://github.com/flashbots/suave-geth) | PBS 区块构建基座 | `GitHub Repo` | 前沿追踪 | ⭐ 199 | 面向统一拍卖价值表达（SUAVE）架构定制的开源执行客户端，支持保密计算与跨域区块构建合约，探索去中心化订单流路由与抗审查出块的前沿方向。 |
| [**mev-inspect-py**](https://github.com/flashbots/mev-inspect-py) | MEV 架构教学与链上归因 | `GitHub Repo` | 进阶扩展 | ⭐ 845 | Flashbots 开源的 Python 以太坊区块扫描与历史 MEV 归因分析工具，通过对历史调用栈追踪进行结构化解码来识别和统计各类链上价值提取活动。 |
| [**Awesome MEV**](https://github.com/0xemperor/Awesome-MEV) | MEV 架构教学与链上归因 | `Awesome List` | 进阶扩展 | ⭐ 636 | 社区持续维护的以太坊及多链 MEV 精选资源导航清单，涵盖经典学术文献、微观市场博弈分析、交易模拟基础设施及协议防御最佳实践。 |
| [**mev-boost-relay**](https://github.com/flashbots/mev-boost-relay) | PBS 区块构建基座 | `GitHub Repo` | 进阶扩展 | ⭐ 501 | PBS 生态中连接区块构建者（Builders）与验证者（Proposers）的开源参考中继实现，负责在向验证者披露完整交易内容前对提交区块执行严格模拟与出价核验。 |
| [**Tenderly SDK**](https://github.com/Tenderly/tenderly-sdk) | 交易仿真调试生态 | `GitHub Repo` | 进阶扩展 | ⭐ 44 | 官方开源 TypeScript/JavaScript 开发工具包，支持以编程方式调用 Tenderly Simulation API 执行状态覆写干跑、资产变更预估与合约监控管理。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] 基于可信执行环境（TEE，如 Intel TDX/SGX）与 rbuilder/SUAVE 结合的可验证隐私区块构建与保密订单流撮合
- [ ] 基于 Reth Execution Extensions (ExEx) 节点内存直连架构的超低延迟状态同步与实时交易仿真管线
- [ ] 以太坊协议内生提议者-构建者分离（ePBS）与强制包含列表（FOCIL）对现有 mev-boost 中继供应链的重构
- [ ] 面向 AI Agent 链上自主交互的嵌入式 EVM 预执行沙盒（如 Tevm）与自动化交易前安全护栏（Pre-flight Guardrails）
- [ ] Layer-2 共享排序器（Shared Sequencers）与跨 Rollup 场景下的跨域订单流拍卖（Cross-domain OFA）及原子捆绑模拟
- [ ] 应用层内生 MEV 捕获机制（如 DEX Hooks 动态费率拍卖与应用专属排序 ASS）对传统内存池套利空间的压缩

</details>

<a id="cat-06-foundry-contract-frameworks"></a>

### 06. 智能合约现代工程框架与标准安全合约库 (Foundry/OpenZeppelin)（20 条）

> 全面梳理以太坊及 EVM 智能合约现代工程工具链与标准安全合约库黄金栈，涵盖 Foundry (Forge/Cast/Anvil/Chisel) 与 Hardhat 3 高性能开发框架、OpenZeppelin v5 标准与可升级安全合约体系、Solady/Solmate/PRBMath 极致 Gas 优化基础组件，以及主网分叉测试、BTT 分支树建模与跨引擎不变量模糊测试工程生态。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/06-foundry-contract-frameworks.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**OpenZeppelin Contracts**](https://github.com/OpenZeppelin/openzeppelin-contracts) | 标准安全与可升级合约库 | `GitHub Repo` | 必看核心 | ⭐ 27.4k | 全球区块链行业应用最广泛、历经数千次实战审计验证的 Solidity 标准安全合约库，是构建代币、DeFi 金库、链上治理与权限控制系统的行业基石。 |
| [**Hardhat**](https://github.com/NomicFoundation/hardhat) | 核心工程开发框架 | `Framework` | 必看核心 | ⭐ 8.53k | 极具扩展性的企业级以太坊全栈开发环境，在 Hardhat 3 架构重塑后兼具近乎原生的 Rust 执行性能与丰富的 TypeScript/Viem/Ethers 全栈前后端协同测试能力。 |
| [**Solady**](https://github.com/Vectorized/solady) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 必看核心 | ⭐ 3.40k | 当代 EVM 生态最具影响力的极致 Gas 优化 Solidity 代码库，通过高度精炼且经严格审计的内联汇编（Yul）为高频交互协议提供性能极限级底层组件。 |
| [**Forge Standard Library (forge-std)**](https://github.com/foundry-rs/forge-std) | 核心工程开发框架 | `GitHub Repo` | 必看核心 | ⭐ 1.07k | Foundry 官方标准测试与脚本基础库，为智能合约工程师提供 `Test.sol`、`Script.sol` 与丰富的虚拟机状态操控接口，是所有 Foundry 工程的必备底层依赖。 |
| [**Foundry Book (官方权威工程指南)**](https://getfoundry.sh) | 核心工程开发框架 | `Guide` | 必看核心 | — | Foundry 官方维护的全景式工程文档与架构指南，详尽拆解从基础项目配置到高级防御级模糊测试与多链自动化部署的完整知识体系。 |
| [**Solmate**](https://github.com/transmissions11/solmate) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 4.29k | 现代观点鲜明、轻量高效的智能合约基础构建块先驱库，奠定了简洁主义 Gas 优化合约设计美学，至今仍被大量主流蓝筹 DeFi 协议继承与引用。 |
| [**OpenZeppelin Contracts Upgradeable**](https://github.com/OpenZeppelin/openzeppelin-contracts-upgradeable) | 标准安全与可升级合约库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.18k | 与 OpenZeppelin 标准库严格同步的代理可升级变体合约库，专为 UUPS、Transparent 与 Beacon 代理架构提供初始化保护与存储布局隔离保障。 |
| [**PRBMath**](https://github.com/PaulRBerg/prb-math) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 1.01k | 专为 AMM 做市算法、利率曲线与衍生品定价设计的高精度 18 位小数定点数（有符号 `SD59x18` 与无符号 `UD60x18`）Solidity 数学运算标准库。 |
| [**Permit2**](https://github.com/Uniswap/permit2) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 960 | 由 Uniswap 开源的下一代跨协议统一代币授权与基于签名转账（SignatureTransfer / AllowanceTransfer）标准合约，大幅降低用户重复 Approve 的 Gas 成本与无限授权敞口风险。 |
| [**PaulRBerg Foundry Template**](https://github.com/PaulRBerg/foundry-template) | 分叉测试、属性模糊测试与工程脚手架 | `GitHub Repo` | 强烈推荐 | ⭐ 643 | 社区星标与采用率极高的企业级 Foundry 智能合约工程脚手架模板，凝聚了顶级 DeFi 协议团队的目录组织规范、测试分层与 CI/CD 质量门禁实践。 |
| [**OpenZeppelin Foundry Upgrades**](https://github.com/OpenZeppelin/openzeppelin-foundry-upgrades) | 标准安全与可升级合约库 | `Security Tool` | 强烈推荐 | ⭐ 260 | OpenZeppelin 官方推出的 Foundry 代理合约生命周期安全管理插件，在 Forge 测试与部署脚本中直接嵌入编译期与升级期存储布局安全审计门禁。 |
| [**OpenZeppelin Contracts Wizard**](https://wizard.openzeppelin.com/) | 标准安全与可升级合约库 | `Platform` | 强烈推荐 | — | OpenZeppelin 官方交互式智能合约代码生成工作台，帮助架构师在数秒内零差错组装符合多重继承线性化规则与安全最佳实践的标准合约骨架。 |
| [**Soldeer**](https://github.com/mario-eth/soldeer) | 分叉测试、属性模糊测试与工程脚手架 | `GitHub Repo` | 前沿追踪 | ⭐ 394 | 由 Rust 编写并原生集成至 Foundry 工具链的现代 Solidity 专用包管理器，旨在彻底取代笨重易碎的 Git Submodules 与冗余的 Node.js `node_modules` 依赖管理模式。 |
| [**Bulloak**](https://github.com/alexfertel/bulloak) | 分叉测试、属性模糊测试与工程脚手架 | `Security Tool` | 前沿追踪 | ⭐ 350 | 基于分支树技术（Branching Tree Technique, BTT）的 Foundry 测试代码自动生成与规范一致性校验器，推动智能合约从“随意补测”走向“形式化分支规范先行”。 |
| [**Chimera**](https://github.com/Recon-Fuzz/chimera) | 分叉测试、属性模糊测试与工程脚手架 | `Security Tool` | 前沿追踪 | ⭐ 165 | 解决智能合约模糊测试工具碎片化痛点的跨引擎属性测试兼容层框架，实现“编写一次有状态不变量套件，无缝调度多款顶级 Fuzzer 交叉验证”。 |
| [**OpenZeppelin Community Contracts**](https://github.com/OpenZeppelin/openzeppelin-community-contracts) | 标准安全与可升级合约库 | `GitHub Repo` | 前沿追踪 | ⭐ 96 | 由 OpenZeppelin 官方团队与核心社区共同维护的前沿实验性智能合约扩展仓库，为快速演进的新兴 EIP 标准提供高质量参考实现与孵化空间。 |
| [**Awesome Foundry**](https://github.com/crisgarner/awesome-foundry) | 分叉测试、属性模糊测试与工程脚手架 | `Awesome List` | 进阶扩展 | ⭐ 1.18k | 社区持续维护的 Foundry 生态全景精选导航清单，系统汇总了围绕 Forge、Cast、Anvil 构建的实用第三方库、调试插件、模板与实战教程。 |
| [**Ape Framework**](https://github.com/ApeWorX/ape) | 核心工程开发框架 | `Framework` | 进阶扩展 | ⭐ 1.06k | 面向 Python 开发者、数据科学家与协议运维团队的模块化 Web3 合约开发、多签自动化运维与主网分叉测试框架。 |
| [**Snekmate**](https://github.com/pcaversaccio/snekmate) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 进阶扩展 | ⭐ 607 | 面向 Vyper 智能合约语言的模块化、经深度安全打磨与 Gas 优化的标准合约库，堪称 Vyper 生态中的“OpenZeppelin + Solady”，并原生兼容 Foundry 测试工作流。 |
| [**Wake**](https://github.com/Ackee-Blockchain/wake) | 核心工程开发框架 | `Security Tool` | 进阶扩展 | ⭐ 377 | 由知名安全审计机构 Ackee Blockchain 打造的 Python 驱动型 Solidity 开发、属性测试与静态安全审计框架，深受白帽审计员与偏好 Python 状态建模团队青睐。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] Foundry 原生包管理器 Soldeer 对传统 Git Submodules 的全面替代及去中心化合约注册表标准化
- [ ] Hardhat 3 Rust 执行引擎 (EDR) 与 Foundry 之间 Solidity 测试套件双向兼容生态与多链 L2 并发状态仿真演进
- [ ] OpenZeppelin Contracts 面向 ERC-7579 模块化账户抽象、ERC-7683 跨链意图标准及 EIP-7702 账户委托机制的标准库扩展
- [ ] Solady 等内联汇编优化库对瞬态存储 (EIP-1153 Transient Storage) 与 EVM 对象格式 (EOF) 的原生底层适配
- [ ] 基于 Chimera 与 Forge Invariant 的统一属性测试层与符号执行工具 (Halmos / Kontrol) 的零配置 CI 融合
- [ ] AI 辅助分支树规范 (BTT .tree) 自动推导、差异模糊测试 (Differential Fuzzing) 与代理合约存储碰撞持续监控管线

</details>

<a id="cat-07-static-fuzzing-formal"></a>

### 07. 合约静态分析、不变量模糊测试 (Invariant Fuzzing) 与形式化验证（17 条）

> 聚焦智能合约白帽审计与高保障协议工程的三大确定性验证支柱：覆盖基于 AST/IR 与区间分析的静态扫描器（Slither、Wake、Pyrometer）、基于 Handler 与幽灵变量的有状态不变量模糊测试引擎（Echidna、Medusa、Foundry、Chimera），以及基于 SMT 求解器与形式化语义的符号执行及证明工具（Halmos、Kontrol、Certora Prover），并收录面向 AI 辅助审计的官方 MCP Server 与 Agent Skills。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/07-static-fuzzing-formal.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Slither**](https://github.com/crytic/slither) | 静态分析与语义扫描 | `Security Tool` | 必看核心 | ⭐ 6.43k | 行业事实标准的 Solidity 与 Vyper 智能合约静态分析框架，可在秒级完成常见漏洞初筛、权限与控制流可视化及自定义代码架构审查。 |
| [**Echidna**](https://github.com/crytic/echidna) | 不变量与属性模糊测试 | `Security Tool` | 必看核心 | ⭐ 3.21k | 基于 Haskell 开发的殿堂级 EVM 智能合约属性模糊测试引擎（Property-Based Fuzzer），专门用于通过随机有状态交易序列碰撞用户定义的业务不变量。 |
| [**Building Secure Contracts**](https://github.com/crytic/building-secure-contracts) | AI 智能体集成与安全指南 | `Guide` | 必看核心 | ⭐ 2.49k | 智能合约安全工程与自动化验证领域的权威开源指南集，系统讲授如何将静态分析、属性模糊测试与架构安全检查清单融入协议研发与白帽审计全流程。 |
| [**Halmos**](https://github.com/a16z/halmos) | 符号执行与形式化验证 | `Security Tool` | 必看核心 | ⭐ 1.06k | 由 a16z crypto 开源的轻量级 EVM 符号测试与有界形式化验证工具，支持直接复用现有 Foundry Solidity 测试代码对全输入空间进行数学证明。 |
| [**Medusa**](https://github.com/crytic/medusa) | 不变量与属性模糊测试 | `Security Tool` | 必看核心 | ⭐ 506 | 基于 Go 与 go-ethereum 构建的新一代多核并行覆盖率引导智能合约模糊测试器，专为大型 DeFi 协议的高吞吐量有状态不变量测试打造。 |
| [**Certora Prover**](https://github.com/Certora/CertoraProver) | 符号执行与形式化验证 | `Security Tool` | 必看核心 | ⭐ 351 | 顶级协议标配的机构级自动化智能合约形式化验证引擎，通过 CVL 规约语言与多 SMT 求解器编排为复杂金融协议提供严密的数学完备性证明。 |
| [**Semgrep Smart Contracts**](https://github.com/Decurity/semgrep-smart-contracts) | 静态分析与语义扫描 | `GitHub Repo` | 强烈推荐 | ⭐ 715 | 由安全团队 Decurity 维护的智能合约专用 Semgrep 静态分析规则库，覆盖 Solidity 及多链生态的高危漏洞模式与常见反模式匹配。 |
| [**Crytic Properties**](https://github.com/crytic/properties) | 不变量与属性模糊测试 | `GitHub Repo` | 强烈推荐 | ⭐ 373 | 开箱即用的标准化智能合约安全属性与不变量库，内置针对 ERC20、ERC721、ERC4626 金库及常用定点数学库的通用可复用测试套件。 |
| [**Kontrol**](https://github.com/runtimeverification/kontrol) | 符号执行与形式化验证 | `Security Tool` | 强烈推荐 | ⭐ 130 | 将权威的 KEVM 形式化 EVM 语义与 Foundry 开发者工作流无缝结合的形式化验证框架，让审计员无需编写独立规约语言即可完成符号执行证明。 |
| [**Trail of Bits Security Skills**](https://github.com/trailofbits/skills) | AI 智能体集成与安全指南 | `Agent Skill` | 前沿追踪 | ⭐ 9.21k | Trail of Bits 开源的 AI 编码与安全审计 Agent Skills 技能库，封装了经过实战检验的漏洞挖掘、属性不变量建模与自动化工具编排工作流指令。 |
| [**ItyFuzz**](https://github.com/fuzzland/ityfuzz) | 不变量与属性模糊测试 | `Security Tool` | 前沿追踪 | ⭐ 1.12k | 融合数据流引导与混合符号执行（Concolic Execution）的字节码级高性能智能合约与链上状态模糊测试引擎，兼容 Echidna 属性与断言规范。 |
| [**Pyrometer**](https://github.com/nascentxyz/pyrometer) | 静态分析与语义扫描 | `Security Tool` | 前沿追踪 | ⭐ 797 | 融合抽象解释、符号区间边界分析（Bound Analysis）与数据流追踪的实验性高阶 Solidity 分析器，专攻复杂算术逻辑与参数边界审计。 |
| [**Slither MCP**](https://github.com/trailofbits/slither-mcp) | AI 智能体集成与安全指南 | `MCP Server` | 前沿追踪 | ⭐ 100 | Trail of Bits 官方推出的 Slither Model Context Protocol 服务端，将合约 AST 元数据、调用图、继承树与静态漏洞扫描能力以确定性工具接口暴露给 AI 审计智能体。 |
| [**Aderyn**](https://github.com/Cyfrin/aderyn) | 静态分析与语义扫描 | `Security Tool` | 进阶扩展 | ⭐ 805 | 由 Cyfrin 使用 Rust 编写的 AST 驱动型 Solidity 静态分析器，曾广泛用于审计初筛与自动化报告输出，现作为 Rust 合约静态分析器设计的经典参考实现。 |
| [**Slitherin**](https://github.com/pessimistic-io/slitherin) | 静态分析与语义扫描 | `GitHub Repo` | 进阶扩展 | ⭐ 376 | 由安全审计机构 Pessimistic 开源的 Slither 增强型自定义检测器扩展包，显著拓宽了原生 Slither 对业务逻辑异味与边缘安全隐患的覆盖面。 |
| [**HEVM**](https://github.com/argotorg/hevm) | 符号执行与形式化验证 | `Security Tool` | 进阶扩展 | ⭐ 366 | 现由以太坊基金会形式化方法团队维护的 Haskell EVM 实现，专为智能合约符号执行、字节码等价性数学验证与底层调试设计。 |
| [**Awesome Advanced Smart Contracts Testing & Verification**](https://github.com/GianfrancoBazzani/awesome-advanced-smart-contracts-testing-and-verification) | AI 智能体集成与安全指南 | `Awesome List` | 进阶扩展 | ⭐ 77 | 专注于智能合约高阶测试方法论的精选开源导航库，全面汇总有状态不变量模糊测试、变异测试、符号执行与形式化验证的工具、教程与实战案例。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] AI 智能体与确定性验证工具的闭环协同：通过 Slither MCP 与安全 Agent Skills 自动提取合约状态机、生成 Handler 不变量并调用 Halmos/Medusa 验证反例
- [ ] “测试即证明”统一工作流普及：基于 Chimera 等中间层消除 Foundry Fuzzing、Echidna/Medusa 与 Halmos/Kontrol 之间的语法壁垒，实现一套 Solidity 测试跨引擎复用
- [ ] 多虚拟机与非 EVM 形式化验证扩展：Certora Prover 等引擎加速向 Solana (SVM/SBF)、Stellar Soroban 及 Move 生态延伸字节码级数学证明能力
- [ ] 混合符号模糊测试（Concolic / Hybrid Fuzzing）：以 ItyFuzz 为代表，融合数据流引导、实时链上状态分叉与轻量 SMT 求解以突破复杂算术分支瓶颈
- [ ] ZK 零知识电路与预编译合约形式化验证：结合 Lean 4、KEVM 与专用算术电路约束求解器，解决 Rollup 核心验证合约与电路一致性难题
- [ ] 工具链代际更替与整合：随着 Cyfrin Aderyn 在 2026 年底归档退役，静态分析生态正加速向内置 LSP 语言服务、增量抽象解释与 AI 原生接口的一体化框架演进

</details>

<a id="cat-08-ai-smart-contract-auditing"></a>

### 08. AI 辅助智能合约安全审计、漏洞基准 (EVMbench) 与 Skills（16 条）

> 聚焦大语言模型（LLM）与静态程序分析、形式化验证深度融合的智能合约安全审计前沿生态，全面涵盖 EVMbench / SmartBugs / Web3Bugs 权威漏洞评测基准、GPTScan / LLM4Vuln / PropertyGPT 等神经-符号联合审计研究、Trail of Bits / Pashov / Veridise 专家级 Agent Skills 与 Slither/Wake MCP Server，以及 WeAudit 与 Solidity Visual Developer 等白帽协同审计工具链。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/08-ai-smart-contract-auditing.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**SmartBugs**](https://github.com/smartbugs/smartbugs) | 评测基准与漏洞数据集 | `Framework` | 必看核心 | ⭐ 688 | 以太坊 Solidity 智能合约自动化漏洞分析领域的经典标准执行与基准评测框架，提供可插拔的容器化多引擎调度与统一报告解析能力，是对比传统静态分析工具与 AI 混合审计系统的核心基础设施。 |
| [**EVMbench**](https://github.com/paradigmxyz/evmbench) | 评测基准与漏洞数据集 | `Framework` | 必看核心 | ⭐ 476 | OpenAI 与 Paradigm 联合开源的智能合约安全 AI Agent 权威评测框架与基准，基于真实历史高危审计案例构建本地隔离 EVM 沙箱，以确定性状态回放定量评估前沿大模型发现逻辑漏洞与生成安全修复补丁的实战水平。 |
| [**GPTScan**](https://github.com/GPTScan/GPTScan) | 大模型+静态分析联合审计引擎 | `Security Tool` | 必看核心 | ⭐ 112 | 发表于 ICSE 2024 的代表性“大模型 + 静态程序分析”联合智能合约逻辑漏洞检测工具，不做昂贵微调即可实现高精度逻辑缺陷识别与极低误报率，开创了神经-符号协同合约审计的工程范式。 |
| [**LLM4Vuln (UniVul Framework)**](https://arxiv.org/abs/2401.16185) | 评测基准与漏洞数据集 | `Guide` | 必看核心 | — | 系统解耦并增强大语言模型漏洞推理能力的统一评测框架与奠基性研究，涵盖 Solidity 等真实未见漏洞样本，揭示了裸大模型在安全审计中的能力边界，并指明了结合 RAG 知识增强与程序上下文提取的架构演进路径。 |
| [**Web3Bugs**](https://github.com/ZhangZhuoSJTU/Web3Bugs) | 评测基准与漏洞数据集 | `Data/API` | 强烈推荐 | ⭐ 1.82k | 源自 ICSE 顶会研究的真实 Web3 协议漏洞深度剖析与基准数据集，从 Code4rena 等公开审计报告中提炼出高价值功能性与金融机制缺陷，是训练和检验大模型深层业务逻辑推理能力的优质语料库。 |
| [**Pashov Audit Group Skills**](https://github.com/pashov/skills) | AI 审计 Skills 与 MCP Server | `Agent Skill` | 强烈推荐 | ⭐ 1.37k | 知名 Web3 安全团队 Pashov Audit Group 开源的 Solidity/EVM 智能合约专家级审计 Skills 库，指导 AI 智能体执行多轮深度逻辑排查、跨合约权限与资产核算检查，并遵循严苛的证据门槛过滤低质量误报。 |
| [**Solidity Visual Developer**](https://github.com/ConsenSysDiligence/vscode-solidity-auditor) | 静态分析底座、知识库与 IDE 审计插件 | `Security Tool` | 强烈推荐 | ⭐ 599 | 智能合约白帽审计师装机必备的 VS Code 可视化安全审计扩展（原名 Solidity Visual Auditor），以直观的访问控制着色、状态突变标记与架构拓扑生成能力，大幅加速人工专家对 AI 审计线索的复核效率。 |
| [**WeAudit (VS Code Extension)**](https://github.com/trailofbits/vscode-weaudit) | 静态分析底座、知识库与 IDE 审计插件 | `Security Tool` | 强烈推荐 | ⭐ 250 | Trail of Bits 研发并开源的 VS Code 协同代码安全审计插件，专门解决人机协同审计过程中的代码审查覆盖率管理、可疑线索内联批注、多人发现去重及标准化审计报告生成痛点。 |
| [**SmartBugs Curated**](https://github.com/smartbugs/smartbugs-curated) | 评测基准与漏洞数据集 | `Data/API` | 强烈推荐 | ⭐ 166 | 经过人工精细校验并带有行级漏洞位置真值标注的 Solidity 智能合约基准数据集（与近 4.7 万份真实链上合约集 smartbugs-wild 互补），被学术界与安全团队广泛用于自动化审计工具的基线回归评测。 |
| [**ScaBench**](https://github.com/scabench-org/scabench) | 评测基准与漏洞数据集 | `Framework` | 强烈推荐 | ⭐ 119 | 面向现代 AI 智能合约审计 Agent 的实战安全评测基准套件，精选近期公开审计项目中的真实高危与中危业务逻辑漏洞，用于客观衡量大模型工具链在复杂协议仓库上的综合审计效能。 |
| [**Solodit**](https://solodit.cyfrin.io) | 静态分析底座、知识库与 IDE 审计插件 | `Platform` | 强烈推荐 | — | 由 Cyfrin 打造并免费开放的 Web3 智能合约安全审计发现与漏洞知识聚合平台，汇集全行业真实公开审计报告与高危案例清单，已成为 AI 审计智能体构建检索增强生成（RAG）知识底座与人工审计对标核查的核心数据枢纽。 |
| [**Hound**](https://github.com/scabench-org/hound) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 879 | 深度模拟人类资深白帽认知过程的开源 AI 安全审计智能体，摒弃浅层单次 Prompt 扫描，依托动态演进的代码知识图谱与“安全假设-证据追踪-置信度修正”循环挖掘多合约交互逻辑缺陷。 |
| [**PropertyGPT**](https://github.com/Pr0pertyGPT/PropertyGPT) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 71 | 亮相 NDSS 顶会的检索增强（RAG）智能合约形式化验证属性生成系统，解决了形式化验证长期依赖人工手写复杂规约的痛点，实现了大模型自然语言语义理解与形式化数学证明的有机结合。 |
| [**SmartInv**](https://github.com/columbia/SmartInv) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 49 | 哥伦比亚大学发表于 IEEE S&P 2024 的多模态智能合约不变量推理框架，通过融合代码语义与文档意图自动推断关键业务不变量，有效检出传统基于固定模式匹配无法触及的深层实现漏洞。 |
| [**Veridise AuditHub Skills**](https://github.com/Veridise/audithub-skills) | AI 审计 Skills 与 MCP Server | `Agent Skill` | 前沿追踪 | ⭐ 24 | 形式化验证安全公司 Veridise 开源的智能合约与零知识证明（ZK）审计 Skills 套件，赋予 AI 智能体系统化调用专业静态分析器、规约引导模糊测试及 ZK 电路安全验证引擎的专业工作流能力。 |
| [**Faro Fino MCP**](https://github.com/italoag/farofino-mcp) | AI 审计 Skills 与 MCP Server | `MCP Server` | 进阶扩展 | ⭐ 1 | 面向 Solidity 与 Vyper 智能合约的聚合型安全审计 MCP Server，在统一协议层整合了多种主流开源静态分析引擎与自定义启发式规则检查，便于 AI 智能体通过一次交互完成多工具交叉印证。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] 可验证沙箱自演进审计智能体：结合 EVMbench / ScaBench 确定性 EVM 执行反馈的强化学习（RLVR）审计 Agent，实现从发现隐患到本地生成 Foundry 防御性验证测试与修复补丁的自动化闭环。
- [ ] 神经-符号形式化验证普及化：类似 PropertyGPT 与 Halmos / Certora 的深度耦合，由推理大模型自动将协议文档自然语言转化为机器可证的形式化不变量规约，大幅降低形式化验证使用门槛。
- [ ] 跨链与零知识证明（ZK）多栈审计 Skills：从 EVM/Solidity 向 Solana (Rust/Anchor)、Move (Sui/Aptos)、Starknet (Cairo) 及 ZK 电路（Circom/Halo2）扩展的多生态 MCP Server 与专业审计技能包。
- [ ] 面向 EIP-7702 / ERC-4337 与意图架构的新型语义检测：针对账户抽象、跨链意图求解器（Solvers）及复杂代理升级存储冲突的 AI 状态机建模与跨合约组合风险防御。
- [ ] CI/CD 持续增量差异化安全审查（Differential AI Review）：在每次 Git PR 提交阶段自动联动静态调用切片与专家级 Agent Skill 执行增量语义审计，将逻辑缺陷拦截在合约部署之前。
- [ ] 审计 MCP 工具链自身的安全隔离与防注入加固：防范异常待审代码仓库通过注释或变量命名对 AI 审计智能体实施间接提示词注入（Prompt Injection），推动上下文安全保护机制成为审计工作台标配。

</details>

<a id="cat-09-audit-contests-reports"></a>

### 09. Web3 公开审计竞赛平台、Immunefi 赏金与历史真实漏洞库（22 条）

> 系统梳理全球 Web3 公开智能合约审计竞赛平台（Code4rena、Sherlock、Cantina、CodeHawks、Hats Finance）、主流合规漏洞赏金平台（Immunefi、HackenProof）、全网历史审计报告搜索引擎与 MCP 工具（Solodit 生态及头部审计机构开源报告库），以及基于 Foundry 的历年真实黑客攻击沙箱复现与白帽训练体系（DeFiHackLabs、Rekt News、Damn Vulnerable DeFi）。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/09-audit-contests-reports.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**DeFiHackLabs**](https://github.com/SunWeb3Sec/DeFiHackLabs) | 真实黑客攻击复现与漏洞库 | `GitHub Repo` | 必看核心 | ⭐ 6.91k | 由白帽安全社区 SunWeb3Sec 维护的全球标杆级 Web3 真实黑客事件教学复现库，使用 Foundry 完整复现历年数百起真实 DeFi 安全事故以供防御研究与教学。 |
| [**Cyfrin Security & Auditing Full Course**](https://github.com/Cyfrin/security-and-auditing-full-course-s23) | 白帽审计训练与漏洞百科 | `Guide` | 必看核心 | ⭐ 1.99k | Patrick Collins 联合多位顶级白帽打造的端到端开源 Web3 安全与智能合约审计实战课程代码库（配套 Cyfrin Updraft 平台），系统教授现代竞赛审计方法论。 |
| [**Damn Vulnerable DeFi (v4)**](https://github.com/theredguild/damn-vulnerable-defi) | 白帽审计训练与漏洞百科 | `Framework` | 必看核心 | ⭐ 1.39k | 由知名安全研究员 Tincho Abbate 打造并由 The Red Guild 维护的殿堂级 DeFi 智能合约攻防夺旗赛（CTF）训练靶场，是进入公开审计竞赛前的必修试金石。 |
| [**Solodit**](https://solodit.cyfrin.io) | 历史审计报告搜索引擎 | `Data/API` | 必看核心 | ⭐ 136 | 由 Cyfrin 维护的全球最大智能合约历史审计报告与漏洞发现搜索引擎，聚合 Code4rena、Sherlock、Spearbit、Trail of Bits 等逾 50,000 条真实漏洞条目。 |
| [**Cantina (by Spearbit)**](https://cantina.xyz) | 公开审计竞赛平台 | `Platform` | 必看核心 | — | 由顶尖 Web3 安全研究社区 Spearbit 孵化的全栈安全市场，整合公开审计竞赛、邀请制驻场专家评审、赏金计划与智能辅助安全工作流。 |
| [**Code4rena (C4)**](https://code4rena.com) | 公开审计竞赛平台 | `Platform` | 必看核心 | — | 全球最具影响力的 Web3 公开智能合约审计竞赛平台之一，连接数百个顶级 DeFi/基础设施协议与全球数千名独立白帽安全研究员（Wardens）。 |
| [**CodeHawks (by Cyfrin)**](https://codehawks.cyfrin.io) | 公开审计竞赛平台 | `Platform` | 必看核心 | — | 由 Patrick Collins 联合创立的 Web3 安全公司 Cyfrin 打造的竞争性智能合约审计平台，兼顾商业协议高强度审计与新晋审计员实战培养。 |
| [**Immunefi**](https://immunefi.com) | Web3 漏洞赏金平台 | `Platform` | 必看核心 | — | 全球规模最大的 Web3 漏洞赏金（Bug Bounty）与主网安全响应平台，承载了加密行业绝大多数百万至千万美元级的重大高危漏洞白帽合规披露。 |
| [**Rekt News**](https://rekt.news) | 真实黑客攻击复现与漏洞库 | `Guide` | 必看核心 | — | 加密与 DeFi 安全领域最具权威性的深度调查媒体与重大黑客事件事后复盘（Post-Mortem）档案库，兼具硬核技术剖析与协议博弈视角。 |
| [**Sherlock**](https://www.sherlock.xyz) | 公开审计竞赛平台 | `Platform` | 必看核心 | — | 融合众包公开安全竞赛与链上审计漏洞赔付背书的头部 Web3 安全平台，吸引大量高水平全职安全研究员（Watsons）参与深度逻辑审计。 |
| [**Immunefi Web3 Security Library**](https://github.com/immunefi-team/Web3-Security-Library) | 白帽审计训练与漏洞百科 | `Awesome List` | 强烈推荐 | ⭐ 2.21k | Immunefi 官方开源维护的 Web3 白帽安全知识库与学习资源导航，涵盖智能合约漏洞百科、历史重大赏金披露解析与审计工具索引。 |
| [**DeFiVulnLabs**](https://github.com/SunWeb3Sec/DeFiVulnLabs) | 真实黑客攻击复现与漏洞库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.99k | 与 DeFiHackLabs 配套的 Solidity 典型智能合约漏洞分类实训库，将 40 余种高频高危漏洞抽离为独立可运行的 Foundry 最小化教学实验环境。 |
| [**Trail of Bits Publications**](https://github.com/trailofbits/publications) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.96k | 国际顶级网络安全与密码学研究机构 Trail of Bits 官方公开出版物与历史区块链/智能合约安全审计报告全集。 |
| [**Pashov Audit Group Public Audits**](https://github.com/pashov/audits) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.34k | 知名独立审计专家 Pashov 及其创立的 Pashov Audit Group 开源的数百份实战智能合约安全审计报告合集，广泛覆盖借贷、DEX、稳定币与再质押协议。 |
| [**Spearbit Public Portfolio**](https://github.com/spearbit/portfolio) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 572 | 顶尖 Web3 安全专家网络 Spearbit 官方公开审计报告档案库，汇集众多头部 DeFi、L2 Rollup 与跨链底层基础设施的深度人工安全评审报告。 |
| [**Cyfrin Public Audit Reports**](https://github.com/Cyfrin/cyfrin-audit-reports) | 权威机构开源审计报告库 | `GitHub Repo` | 强烈推荐 | ⭐ 4 | Cyfrin 官方直属安全专家团队执行的商业智能合约安全审计公开报告仓库，涵盖主流 EVM 与多链生态核心协议。 |
| [**HackenProof**](https://hackenproof.com) | Web3 漏洞赏金平台 | `Platform` | 强烈推荐 | — | 老牌 Web3 众包安全测试与漏洞赏金协调平台，覆盖公链底层节点、智能合约、跨链桥、Web3 钱包及交易平台安全披露。 |
| [**SlowMist Hacked (慢雾区块链被黑事件档案库)**](https://hacked.slowmist.io) | 真实黑客攻击复现与漏洞库 | `Data/API` | 强烈推荐 | — | 由慢雾安全团队长期维护的区块链公开安全事件统计与威胁情报数据库，系统归档历年公链、DeFi、跨链桥与交易平台被黑案例及攻击向量统计。 |
| [**Claudit (Solodit MCP Server)**](https://github.com/marchev/claudit) | 历史审计报告搜索引擎 | `MCP Server` | 前沿追踪 | ⭐ 158 | 专为智能合约审计员打造的开源 Solodit Model Context Protocol (MCP) 服务端，将全网历史审计漏洞检索无缝接入 AI 辅助 IDE 工作流。 |
| [**Solodit API Skill**](https://github.com/BowTiedSwan/solodit-api-skill) | 历史审计报告搜索引擎 | `Agent Skill` | 前沿追踪 | ⭐ 3 | 封装 Solodit 官方漏洞检索接口的开源 Agent Skill 组件，支持安全研究智能体在合规代码审计过程中按需查询历史相似高危漏洞模式。 |
| [**QuillAudits Smart Contract Audit Reports**](https://github.com/Quillhash/QuillAudit_smart_contract_audit_Reports) | 权威机构开源审计报告库 | `GitHub Repo` | 进阶扩展 | ⭐ 473 | Web3 安全审计机构 QuillAudits 维护的开源历史审计报告档案库，累计公开数百份跨以太坊、Polygon、BSC、Solana 等多链应用的安全评估文档。 |
| [**Hats Finance**](https://hats.finance) | 公开审计竞赛平台 | `Platform` | 进阶扩展 | — | 去中心化、链上托管资金池的 Web3 公开审计竞赛与自动化漏洞赏金协议，通过智能合约金库保障白帽赏金结算透明性。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] OpenAI 与 Paradigm 联合提出的 EVMbench 智能合约安全评测基准（覆盖真实审计报告漏洞检测、补丁修复与本地沙箱验证三大维度）
- [ ] 基于 MCP 协议与多智能体协同的自动化审计辅助流水线（将 Solodit 历史漏洞模式检索、Slither/Aderyn 静态分析与 Foundry 不变量模糊测试闭环集成）
- [ ] Immunefi Attackathon 与 Cantina 超大规模限时联合主网攻防赛制演进（百万美元级奖池驱动的 L1/L2 核心基础设施深度压力审计）
- [ ] 非 EVM 生态公开审计竞赛版图扩张（Solana Rust/Anchor、Sui/Aptos Move、Starknet Cairo 与零知识证明 ZK 电路专项审计竞赛）
- [ ] 链上原生去中心化赏金金库与自动化争议仲裁协议（如 Hats Finance 与 Sherlock 审计保险赔付机制的链上可验证化）
- [ ] 协议运行期实时威胁阻断与白帽抢先救援合规框架（结合 SEAL 911 安全响应联盟与 Safe Harbor 白帽安全港法律保护协议）

</details>

<a id="cat-10-web3-ai-agent-kits"></a>

### 10. 链上 AI Agent 开发套件、钱包权限隔离与 Web3 MCP（21 条）

> 聚焦合规安全的链上 AI Agent 核心执行套件、智能账户权限隔离（Safe 多签、ERC-7579 Session Keys 与 TEE 策略引擎）、x402 机器原生微支付、ERC-8004 去中心化智能体信任标准以及多链 Web3 MCP Servers 基础设施。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/10-web3-ai-agent-kits.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Solana Agent Kit**](https://github.com/sendaifun/solana-agent-kit) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.80k | SendAI 专为 Solana 生态打造的开源 AI Agent 执行工具包，内置 60 余项原生链上操作，支持智能体安全对接 SPL 代币、DEX 路由、借贷协议与链上状态查询。 |
| [**Coinbase AgentKit**](https://github.com/coinbase/agentkit) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.38k | Coinbase 推出的开源链上 AI Agent 开发套件，为智能体赋予加密钱包托管、代币转账、合约部署、DeFi 交互及链上身份管理等标准化行动能力。 |
| [**GOAT SDK (Great Onchain Agent Toolkit)**](https://github.com/goat-sdk/goat) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.02k | 面向多链生态（EVM、Solana、 Starknet 等）的模块化开源链上 Agent 工具库，可将主流 DeFi 协议、稳定币支付与智能合约操作映射为大模型可调用的标准化函数。 |
| [**EVM MCP Server**](https://github.com/mcpdotdirect/evm-mcp-server) | Web3 MCP Servers 与生态索引 | `MCP Server` | 必看核心 | ⭐ 380 | 基于 viem 构建的通用多链 EVM Model Context Protocol 服务器，为大模型和 IDE 智能体提供统一、轻量级的以太坊虚拟机生态读写接口。 |
| [**Safe{Core} SDK**](https://github.com/safe-global/safe-core-sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 必看核心 | ⭐ 331 | Safe（原 Gnosis Safe）官方模块化智能账户开发套件，允许开发者以编程方式部署多签智能合约钱包、配置签名阈值与护栏模块，并构建人机协同审批工作流。 |
| [**x402 Protocol (HTTP 402 Micropayments)**](https://github.com/coinbase/x402) | 链上机器信任与微支付协议 | `GitHub Repo` | 必看核心 | ⭐ 192 | 激活标准 HTTP 402（Payment Required）状态码的开放互联网原生加密微支付协议，使 API 网关、数据服务与 MCP Server 能够直接向 AI Agent 按调用实时收取稳定币费用。 |
| [**ERC-7579 Smart Sessions**](https://github.com/erc7579/smartsessions) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 必看核心 | ⭐ 61 | 基于 ERC-7579 模块化智能账户标准构建的链上会话密钥（Session Keys）与细粒度权限策略合约实现，由 Rhinestone 与 Biconomy 联合推进。 |
| [**elizaOS**](https://github.com/elizaOS/eliza) | 链上 AI Agent 核心执行框架 | `Framework` | 强烈推荐 | ⭐ 20.0k | 高人气开源多智能体操作系统与 TypeScript 框架，广泛用于构建兼具跨平台社交互动能力与多链自主交易/治理能力的持久化 Web3 智能体。 |
| [**Base MCP Server**](https://github.com/base/base-mcp-legacy) | Web3 MCP Servers 与生态索引 | `MCP Server` | 强烈推荐 | ⭐ 352 | 专为 Base 二层网络生态构建的官方 Model Context Protocol 服务器，使 Claude Desktop、Cursor 等 AI 客户端能够直接读取 Base 链上状态并辅助执行链上操作。 |
| [**Solana MCP Server**](https://github.com/sendaifun/solana-mcp) | Web3 MCP Servers 与生态索引 | `MCP Server` | 强烈推荐 | ⭐ 168 | 由 SendAI 维护的 Solana 生态 MCP 服务器，通过标准化模型上下文协议将 Claude、Cursor 等 AI 宿主无缝连接至 Solana RPC 与主流 DeFi 协议。 |
| [**ZeroDev SDK (Kernel & Permissions)**](https://github.com/zerodevapp/sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 强烈推荐 | ⭐ 57 | 基于高 Gas 效率智能账户 Kernel 的账户抽象核心 SDK，提供成熟的权限插件系统、Gas 代付（Paymaster）及会话密钥序列化委托方案。 |
| [**Safe7579 Adapter**](https://github.com/rhinestonewtf/safe7579) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 强烈推荐 | ⭐ 55 | 由 Safe 与 Rhinestone 联合开发的官方桥接适配器，将传统 Safe 智能账户升级为完全兼容 ERC-7579 标准的模块化账户，从而直接挂载 Smart Sessions 限额策略。 |
| [**Lit Protocol Vincent**](https://github.com/LIT-Protocol/Vincent) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 强烈推荐 | ⭐ 34 | Lit Protocol 推出的新一代用户主权 Agent 钱包与委托执行框架（原 Lit Agent Wallet 演进版），利用可编程密钥对（PKPs）与 TEE 环境中的 Lit Actions 强制执行跨链签名策略。 |
| [**Rhinestone SDK**](https://github.com/rhinestonewtf/sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 强烈推荐 | ⭐ 14 | 面向模块化智能钱包与链抽象的 TypeScript 开发套件，简化了开发者为 AI Agent 签发受限 Session Keys、配置自动化守卫模块与跨链意图结算的工程复杂度。 |
| [**Safe Agent Skills**](https://github.com/safe-global/safe-agent-skills) | 智能账户、多签与钱包权限隔离护栏 | `Agent Skill` | 强烈推荐 | ⭐ 2 | Safe 官方提供的智能体技能集，使编码助手与自主 Agent 能够安全查询多签金库状态、解析队列交易并通过 Safe API 发起非托管的交易提案。 |
| [**Privy Server & Agentic Wallets**](https://docs.privy.io) | 智能账户、多签与钱包权限隔离护栏 | `Platform` | 强烈推荐 | — | 面向自主智能体与后端自动化场景的可编程钱包平台，提供低延迟的受限服务端钱包（Server Wallets）与用户委托签名机制。 |
| [**ERC-8004: Trustless Agents Contracts**](https://github.com/erc-8004/erc-8004-contracts) | 链上机器信任与微支付协议 | `GitHub Repo` | 前沿追踪 | ⭐ 247 | 以太坊“无信任智能体（Trustless Agents）”标准（ERC-8004）的核心注册表智能合约与规范仓库，为跨平台的 A2A / MCP 智能体协作提供链上发现与可验证履约信任层。 |
| [**Awesome Web3 MCP Servers (DeMCP)**](https://github.com/demcp/awesome-web3-mcp-servers) | Web3 MCP Servers 与生态索引 | `Awesome List` | 进阶扩展 | ⭐ 618 | 系统化收录 Web3 与区块链领域开源 MCP Servers 的精选目录，涵盖多链节点查询、DEX 交互、合约分析、跨链桥与市场数据服务。 |
| [**Autonolas Open Autonomy**](https://github.com/valory-xyz/open-autonomy) | 链上 AI Agent 核心执行框架 | `Framework` | 进阶扩展 | ⭐ 135 | 用于构建、验证和运行去中心化多智能体自主经济服务（Autonomous Economic Services）的开源框架，利用状态机共识与链上注册表保障服务高可用与容错。 |
| [**Turnkey TypeScript SDK & Policy Engine**](https://github.com/tkhq/sdk) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 进阶扩展 | ⭐ 105 | 依托硬件安全飞地（AWS Nitro Enclaves）的非托管密钥与签名基础设施 SDK，支持在底层密码学边界内为 AI Agent 配置不可绕过的交易白名单与限额规则。 |
| [**Rig Onchain Kit**](https://github.com/0xPlaygrounds/rig-onchain-kit) | 链上 AI Agent 核心执行框架 | `Framework` | 进阶扩展 | ⭐ 76 | 基于 Rust 语言模块化 LLM 框架 Rig 扩展的链上执行套件，为 Solana 与 EVM 网络提供低延迟、强类型校验的区块链交互原语。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] ERC-7715 与智能账户跨应用细粒度权限委托（Permission Requests）在主流钱包与 Agent 运行时的原生普及
- [ ] x402 协议与付费 MCP Server 网关深度融合，实现按 Token 或按 Tool Call 实时结算的机器对机器（M2M）API 经济
- [ ] ERC-8004 身份、声誉及验证注册表结合 zkML 与 TEE 远程证明，缓解开放智能体网络中的女巫评价与履约欺诈
- [ ] 基于 Safe + ERC-7579 Smart Sessions 的机构级 DeFi 金库自动化策略护栏与形式化权限验证工具链
- [ ] 针对链上 AI Agent 提示词注入（Prompt Injection）与恶意合约诱导签名的预执行交易仿真（Transaction Simulation）拦截网关
- [ ] 跨 EVM 与非 EVM（如 Solana、Starknet）统一意图与多链会话密钥（Chain-Abstracted Session Keys）标准演进

</details>

<a id="cat-11-defi-protocol-primitives"></a>

### 11. 核心 DeFi 协议参考源码 (AMM / 借贷 / 预言机 / 收益金库)（20 条）

> 汇集智能合约审计师、协议架构师与链上量化研究员必读的 22 个教科书级 DeFi 核心开源代码库与官方安全指南，全面覆盖集中流动性与单例 Hooks AMM（Uniswap v3/v4、Curve、Balancer v3）、共享与模块化隔离借贷（Aave v3、Morpho Blue、Compound v3、Euler v2）、ERC-4626 标准化收益金库与属性测试套件，以及 Chainlink / Pyth 预言机防操纵集成最佳实践。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/11-defi-protocol-primitives.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Uniswap v3 Core**](https://github.com/Uniswap/v3-core) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 5.08k | 集中流动性自动化做市商（Concentrated Liquidity AMM）的奠基性核心源码，引入区间流动性分段管理（Ticks）、Q64.96 定点数平方根价格数学库以及链上几何平均数时间加权平均价格（TWAP）预言机数组。 |
| [**Uniswap v4 Core**](https://github.com/Uniswap/v4-core) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 2.56k | 第四代可编程 AMM 核心实现，采用全池共享的单例架构（PoolManager Singleton），结合 EIP-1153 瞬态存储实现闪电记账（Flash Accounting），并通过生命周期钩子（Hooks）开放交易与流动性前后的可定制逻辑。 |
| [**Aave v3 Core**](https://github.com/aave/aave-v3-core) | 去中心化借贷与信贷架构 | `GitHub Repo` | 必看核心 | ⭐ 1.12k | 超额抵押共享流动性借贷协议的行业基石源码，系统性实现了同质关联资产高效借贷模式（E-Mode）、新长尾资产债务上限隔离模式（Isolation Mode）、供应与借贷硬顶（Caps）以及闪电贷模块。 |
| [**Morpho Blue**](https://github.com/morpho-org/morpho-blue) | 去中心化借贷与信贷架构 | `GitHub Repo` | 必看核心 | ⭐ 378 | 极简、不可变、无许可的隔离借贷基础原语，每个市场仅绑定单一抵押品、单一借贷资产、清算贷款价值比（LLTV）、利率模型（IRM）与预言机接口，将复杂的组合风控解耦至上层金库。 |
| [**Pyth Crosschain & Solidity SDK**](https://github.com/pyth-network/pyth-crosschain) | 预言机集成与防操纵实践 | `GitHub Repo` | 必看核心 | ⭐ 253 | 高频按需拉取式（Pull-Oracle）预言机网络的核心跨链单仓与 EVM 消费者 SDK，允许交易者或清算机器人在同一笔原子交易中通过 Hermes 附带经验证的最新价格负载上链并立即执行合约逻辑。 |
| [**a16z ERC-4626 Property Tests**](https://github.com/a16z/erc4626-tests) | ERC-4626 收益金库与利率拆分 | `Security Tool` | 必看核心 | ⭐ 229 | a16z 开源的 ERC-4626 标准合规性与数学不变量模糊测试套件，专为 Foundry 测试环境设计，可一键对任意自定义收益金库执行全规范属性断言，精准捕获舍入方向反转与份额稀释漏洞。 |
| [**Curve StableSwap-NG**](https://github.com/curvefi/stableswap-ng) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 60 | Curve 新一代稳定币与锚定资产兑换池源码（Vyper 编写），在经典 StableSwap 混合恒定和与恒定乘积不变量基础上，原生支持动态滑点费率、ERC-4626 生息代币/Rebase 资产接入及内置指数移动平均（EMA）价格预言机。 |
| [**Chainlink Data Feeds Developer & Security Guide**](https://docs.chain.link/data-feeds) | 预言机集成与防操纵实践 | `Guide` | 必看核心 | — | Chainlink 官方喂价集成与防操纵权威指南，是智能合约审计中核查推送式预言机安全性的标准清单，详尽定义了过期价格（Stale Price）拦截、零值/负值异常防护及 Arbitrum/Optimism 等 L2 排序器恢复期的防抢跑清算策略。 |
| [**Curve crvUSD & LLAMMA (curve-stablecoin)**](https://github.com/curvefi/curve-stablecoin) | AMM 与流动性原语 | `GitHub Repo` | 强烈推荐 | ⭐ 549 | Curve 原生去中心化稳定币 crvUSD 核心仓库，首创借贷清算自动化做市商算法（LLAMMA），将抵押品划分至多个流动性区间（Bands），在价格下跌时平滑转换抵押品为稳定币并在反弹时自动买回，消除传统硬清算瀑布风险。 |
| [**Compound III (Comet)**](https://github.com/compound-finance/comet) | 去中心化借贷与信贷架构 | `GitHub Repo` | 强烈推荐 | ⭐ 317 | Compound 第三代单一可借资产（Single-Borrowable Asset）借贷协议源码，规定抵押资产不可被直接借出以消除重入与长尾资产耗尽风险，并将清算与抵押品折价出售拆分为协议先吸收债务（Absorption）再出售储备的两步机制。 |
| [**MetaMorpho Vaults**](https://github.com/morpho-org/metamorpho) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 强烈推荐 | ⭐ 199 | 构建于 Morpho Blue 之上的无托管风险策展与流动性分配 ERC-4626 金库源码，将被动存款人的单一资产按预设供应/提款队列及限额自动跨多个隔离借贷市场调配，并内置守护者（Guardian）紧急否决机制。 |
| [**Yearn Vaults v3**](https://github.com/yearn/yearn-vaults-v3) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 强烈推荐 | ⭐ 184 | 收益聚合器鼻祖 Yearn 的第三代全 ERC-4626 模块化金库架构，将单一收益来源封装为独立合规的代币化策略（Tokenized Strategies），再由上层多策略分配金库（Allocator Vaults）动态调配资金权重与流动性缓冲。 |
| [**Morpho Blue Oracles**](https://github.com/morpho-org/morpho-blue-oracles) | 预言机集成与防操纵实践 | `GitHub Repo` | 强烈推荐 | ⭐ 128 | 教科书级链上组合预言机适配器参考实现，展示了如何将 Chainlink 价格源与生息金库（ERC-4626 / wstETH 等）内部兑换率安全串联，彻底消除多币种不同小数位（Decimals）拼接时的精度截断漏洞。 |
| [**Pyth Network Price Feeds Integration Best Practices**](https://docs.pyth.network/price-feeds/best-practices) | 预言机集成与防操纵实践 | `Guide` | 强烈推荐 | — | Pyth 官方拉取式预言机风控与防操纵最佳实践文档，重点剖析高频喂价场景下的新鲜度窗口设定、市场离散度置信区间（Confidence Interval）数学风控建模以及极端脱锚行情下的安全估值边界。 |
| [**Euler Vault Kit (EVK)**](https://github.com/euler-xyz/euler-vault-kit) | 去中心化借贷与信贷架构 | `Framework` | 前沿追踪 | ⭐ 233 | Euler v2 模块化信贷金库构建框架，将每一个借贷资金池建模为扩展的 ERC-4626 金库，允许协议方或 DAO 自由定制生息抵押、嵌套借贷与隔离风险拓扑。 |
| [**Balancer v3 Monorepo**](https://github.com/balancer/balancer-v3-monorepo) | AMM 与流动性原语 | `GitHub Repo` | 前沿追踪 | ⭐ 141 | Balancer 第三代多资产可编程流动性单仓，将底层资产结算、安全不变量检查彻底收敛至核心 Vault，原生支持 100% Boosted Pools（闲置流动性直通 ERC-4626 外部生息金库）与池级生命周期 Hooks。 |
| [**OpenZeppelin Uniswap v4 Hooks Library**](https://github.com/OpenZeppelin/uniswap-hooks) | AMM 与流动性原语 | `Framework` | 前沿追踪 | ⭐ 129 | OpenZeppelin 官方出品的模块化 Uniswap v4 Hooks 安全构建库，针对 Hook 权限位校验、回调重入防护、Delta 账本平衡与动态费用管理提供开箱即用的标准基类。 |
| [**Pendle Core v2**](https://github.com/pendle-finance/pendle-core-v2-public) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 进阶扩展 | ⭐ 227 | 链上固定收益与利率衍生品核心协议源码，通过标准化生息资产接口（SY）兼容各类 ERC-4626 与质押代币，将其拆分为零息本金代币（PT）与浮动收益权代币（YT），并配套无常损失随时间收敛的专用利率 AMM。 |
| [**Ethereum Vault Connector (EVC)**](https://github.com/euler-xyz/ethereum-vault-connector) | 去中心化借贷与信贷架构 | `GitHub Repo` | 进阶扩展 | ⭐ 173 | 面向多金库互操作的基础设施与账户抽象原语，充当不同 ERC-4626 信贷金库之间的协调路由层，支持延迟偿付能力校验、最多 256 个隔离虚拟子账户以及细粒度算子委托授权。 |
| [**RedStone Oracles Monorepo**](https://github.com/redstone-finance/redstone-oracles-monorepo) | 预言机集成与防操纵实践 | `GitHub Repo` | 进阶扩展 | ⭐ 26 | 模块化预言机生态核心单仓，支持按需 Calldata 注入（Pull 模式）、传统链上存储推送（Push 模式）及零延迟原子清算（ERC-7412 兼容）三种喂价架构，广泛服务于 LST/LRT 再质押资产与新兴公链借贷市场。 |

<details><summary>📥 本分类预留更新槽位（7 项待追踪，点击展开）</summary>

- [ ] Uniswap v4 Hooks 生产级生态演进：动态抗 MEV 费率、链上限价单、JIT 流动性调控与自定义曲线审计范式
- [ ] EIP-1153 瞬态存储（Transient Storage）驱动的单例账本（Singleton）与闪电记账（Flash Accounting）跨协议普及
- [ ] “极简不可变借贷内核 + 外部无许可风险策展金库（Curated Vaults）”的模块化信贷分层架构趋势
- [ ] ERC-7540 异步代币化金库与 ERC-7575 多资产金库标准在 RWA（现实世界资产）及跨链生息协议中的落地
- [ ] 预言机可提取价值（OEV, Oracle Extractable Value）原生捕获拍卖机制与清算回流协议设计
- [ ] 亚秒级按需拉取式预言机（Pull-Oracles）在链上永续合约与高杠杆隔离市场中的置信区间动态风控模型
- [ ] 基于 Foundry / Halmos / Certora 的 ERC-4626 与核心账本形式化验证（Formal Verification）及自动化不变量测试标配化

</details>

<a id="cat-12-web3-security-awesome"></a>

### 12. 智能合约安全路线图、CTF 靶场 (Damn Vulnerable DeFi) 与合集（13 条）

> 系统梳理从零基础进阶为顶级 Web3 白帽安全研究员的实战成长路线图、经典与高阶 CTF 夺旗靶场（Damn Vulnerable DeFi、Ethernaut、Capture the Ether、QuillCTF、Paradigm CTF）、权威漏洞分类与审计标准（SWC、OWASP Top 10、SCSVS）以及全景开源安全合集与前沿 AI 审计评测基准。 ｜ 📖 [阅读本分类深度综述、实操路线与 Mermaid 图谱 →](categories/12-web3-security-awesome.md)

| 名称 | 子分类 | 类型 | 推荐 | Stars | 核心简介 |
| :--- | :--- | :--- | :-: | :-: | :--- |
| [**Awesome Solidity**](https://github.com/bkrem/awesome-solidity) | 精选 Awesome 合集与路线图 | `Awesome List` | 必看核心 | ⭐ 7.08k | Solidity 智能合约开发与安全工程权威精选列表，全面覆盖标准安全合约库、开发测试框架、静态/动态分析器与进阶教程。 |
| [**The Ethernaut (OpenZeppelin)**](https://github.com/OpenZeppelin/ethernaut) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 必看核心 | ⭐ 2.35k | OpenZeppelin 官方维护的 Web3/Solidity 闯关式安全夺旗靶场，通过拆解存在典型缺陷的示范合约培养底层安全直觉。 |
| [**Awesome Ethereum Security**](https://github.com/crytic/awesome-ethereum-security) | 精选 Awesome 合集与路线图 | `Awesome List` | 必看核心 | ⭐ 1.48k | 由 Trail of Bits 团队维护的以太坊与 EVM 智能合约安全工具、审计报告、靶场及学术研究全景精选合集。 |
| [**Smart Contract Weakness Classification (SWC Registry)**](https://github.com/SmartContractSecurity/SWC-registry) | 漏洞分类标准与审计规范 | `Guide` | 必看核心 | ⭐ 901 | 对标传统网络安全 CWE 体系构建的智能合约弱点分类注册表，为 Solidity 与 EVM 常见安全缺陷提供统一的标准化命名、案例与修复规范。 |
| [**OWASP Smart Contract Top 10**](https://github.com/OWASP/www-project-smart-contract-top-10) | 漏洞分类标准与审计规范 | `Guide` | 必看核心 | ⭐ 96 | OWASP 基金会官方发布的智能合约十大核心安全风险标准文档，弥补早期 SWC 在现代 DeFi 复杂经济与逻辑风险分类上的空白。 |
| [**Capture the Ether (Foundry Port)**](https://github.com/RareSkills/capture-the-ether-foundry) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 必看核心 | ⭐ 94 | 经典以太坊安全夺旗游戏 Capture the Ether 的现代化 Foundry 本地训练移植库，聚焦链上随机性弱点、哈希碰撞与 EVM 状态机制。 |
| [**Not So Smart Contracts**](https://github.com/crytic/not-so-smart-contracts) | 漏洞分类标准与审计规范 | `GitHub Repo` | 强烈推荐 | ⭐ 2.22k | Trail of Bits 开源的真实智能合约常见漏洞代码标本库与反模式参考集，兼具审计人员学习与安全扫描工具基准测试价值。 |
| [**Smart Contract Security Verification Standard (SCSVS)**](https://github.com/ComposableSecurity/SCSVS) | 漏洞分类标准与审计规范 | `Framework` | 强烈推荐 | ⭐ 513 | 面向协议架构师与专业审计团队的智能合约全生命周期安全验证标准与结构化审计检查框架。 |
| [**QuillCTF (Quill-CTFs)**](https://github.com/Quillhash/Quill-CTFs) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 强烈推荐 | ⭐ 57 | QuillAudits 官方开源的系列智能合约安全 CTF 赛题仓库，专为锻炼白帽审计师发现隐蔽业务逻辑漏洞与编写本地验证脚本而设计。 |
| [**ConsenSys Ethereum Smart Contract Best Practices**](https://github.com/Consensys/smart-contract-best-practices) | 漏洞分类标准与审计规范 | `Guide` | 强烈推荐 | ⭐ 25 | 由 ConsenSys Diligence 维护的以太坊智能合约防御性设计模式、已知攻击向量与工程安全最佳实践指南。 |
| [**Curta CTF**](https://curta.wtf) | 实战 CTF 靶场与演练场 | `Platform` | 前沿追踪 | ⭐ 12 | 部署于以太坊与 Base 网络的链上永续高阶密码学与 EVM 夺旗竞技平台，支持安全研究员无许可发布与验证硬核合约谜题。 |
| [**EVM Puzzles**](https://github.com/fvictorio/evm-puzzles) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 进阶扩展 | ⭐ 849 | 专注于以太坊虚拟机（EVM）底层字节码与操作码执行机制的交互式解谜靶场，要求构造精确交易参数使字节码顺利执行且不发生回退。 |
| [**Paradigm CTF 2023**](https://github.com/paradigmxyz/paradigm-ctf-2023) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 进阶扩展 | ⭐ 100 | 顶级加密研究机构 Paradigm 举办的高阶区块链安全竞赛官方开源赛题与沙箱基础设施，代表行业前沿安全研究难度标杆。 |

<details><summary>📥 本分类预留更新槽位（6 项待追踪，点击展开）</summary>

- [ ] AI 安全审计智能体与评测基准演进：持续追踪 EVMbench 及 Trail of Bits Agent Skills 在复杂多合约业务逻辑漏洞发现与自动补丁验证中的能力突破。
- [ ] 账户抽象与新型底层提案安全靶场（EIP-4337 / EIP-7702）：关注围绕智能账户委托签名、Paymaster 燃气赞助及会话密钥权限边界的新一代实战挑战。
- [ ] 异构多虚拟机安全演练生态（SVM / MoveVM / CairoVM）：从 EVM 经典靶场向 Solana、Sui/Aptos 及零知识证明电路（ZK Circuits）漏洞分类学与实战靶场延伸。
- [ ] 属性驱动模糊测试（Stateful Fuzzing）与轻量级形式化验证普及：Foundry Invariant Testing、Medusa 与符号执行工具 Halmos 在日常安全演练中的标准化集成。
- [ ] 可定制流动性钩子（如 Uniswap v4 Hooks）与意图驱动（Intents）架构审计：针对高自由度外部回调、跨链清算器（Solvers）及重质押（Restaking）协议的新型经济博弈风险模型。
- [ ] 运行时链上不变量断言（On-chain Assertions）与主动防御机制：从部署前静态审计向协议级实时异常状态阻断与白帽合规应急演练体系演进。

</details>

## 🗓️ 未来更新留空区与定时自动更新机制

### 1. 预留重点扩充槽位（Reserved Slots）

| 槽位编号 | 所属分类 | 预留主题 | 状态 | 备注 |
| :--- | :--- | :--- | :-: | :--- |
| `W3-01` | `ai-smart-contract-auditing` | Solana (Rust/Anchor) 与 Move 语言智能合约 AI 安全审计专项工具 | 🟡 待补充 | 扩充非 EVM 高性能公链合约审计工具链 |
| `W3-02` | `audit-contests-reports` | Solodit 高危真实审计漏洞模式（Oracle 操纵 / 精度丢失 / 重入）速查卡 | 🟡 待补充 | 持续归纳最新 DeFi 逻辑漏洞分类 |

当前待审核自动发现候选数：**0** 条（详见 [BACKLOG.md](BACKLOG.md) 与 `data/pending_inbox.json`）。

### 2. GitHub Actions 定时自动更新流水线

本仓库内置完整的自动化巡检与文档重渲染管线，无需人工手动维护数据：

1. **定时触发**：`.github/workflows/scheduled-update.yml` 每周一 `02:00 UTC`（北京时间 `10:00`）自动运行，也可在 GitHub Actions 页面一键点击 **Run workflow** 手动触发。
2. **元数据保鲜**：`scripts/scheduled_update.py` 通过 GitHub GraphQL API 批量刷新 `data/catalog.json` 中全部开源仓库的最新 Stars、Forks、最近推送日期与归档状态。
3. **增量趋势发现**：按 `data/watch_queries.json` 中的关键词检索新晋高星项目，自动去重后写入 `data/pending_inbox.json` 留空候选池，绝不破坏已精选主表结构。
4. **文档与可视化同步**：自动调用 `scripts/render_docs.py` 重新渲染 `README.md`、`INDEX.md`、`BACKLOG.md`、`categories/*.md` 与 `docs/` 数据，并触发 GitHub Pages 自动部署。

```bash
# 本地一键重渲染全部 Markdown 文档与可视化门户数据
python scripts/render_docs.py
```

## 📄 License

本项目采用 [MIT License](LICENSE) 开源，欢迎 Star、Fork 或通过 [Issue 表单](.github/ISSUE_TEMPLATE/submit-resource.yml) 提交优质新资源。
