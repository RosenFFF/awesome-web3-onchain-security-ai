# 02. 高性能区块链索引器、Subgraph 与链上数据 ETL 引擎

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=blockchain-indexers-etl) · [📥 待补充留空区](../BACKLOG.md)

> 全面覆盖区块链历史与实时数据拉取、ABI/IDL 解码、区块重组（Reorg）状态回滚、Subgraph 映射以及面向 OLTP/OLAP 数仓的高吞吐链上数据 ETL 开源基础设施，涵盖极速列式提取引擎（Cryo、HyperSync）、现代全栈应用索引框架（Ponder、Envio HyperIndex、rindexer、Shovel）、去中心化索引与流处理协议（The Graph、Substreams、Subsquid、SubQuery）、异构高并发管道（Yellowstone gRPC、Carbon、Apibara）及 AI 原生链上查询 MCP 工具。

**本专题统计**：收录 **19** 条精选资源 ｜ GitHub 累计 **35,059** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 演进脉络：从 JSON-RPC 顺序轮询到并行流式数据湖

区块链底层存储（如 Merkle Patricia Trie 与状态数据库）专为共识验证与状态转换设计，天然缺乏面向多维历史聚合、跨合约事件关联及实时分析的查询索引能力。在 Web3 数据基建演进过程中，链上索引器与 ETL 引擎经历了三代架构跃迁：

1. **第一代：单线程 RPC 轮询与经典批处理 Subgraph / ETL**
   以早期 `ethereum-etl` 与初代 `graph-node` 为代表，通过标准 JSON-RPC 接口（`eth_getLogs`、`trace_block`）逐块拉取并解码数据。该模式奠定了离线数仓（BigQuery + Dune `spellbook`）与声明式 GraphQL API 的行业范式，但在面对高吞吐 L2 Rollup 与数千万历史区块回填时，极易受制于归档节点 I/O 瓶颈与网络往返开销。

2. **第二代：二进制加速层、去中心化数据湖与全栈 TypeScript/Rust 框架**
   为突破 RPC 吞吐墙，底层摄取层转向直接插桩节点或列式归档网络：StreamingFast `Firehose` 与 `Substreams` 通过扁平文件流与 Rust Wasm 模块实现跨区块分片并发处理；Envio `HyperSync` 与 Subsquid `SQD Network` 构建二进制高速检索层与去中心化数据湖，将历史回填提速百倍至千倍。应用开发侧，`Ponder`、`Envio HyperIndex`、`rindexer` 与 `Shovel` 大幅简化了 ABI 类型推导、区块重组（Reorg）原子回滚及 SQL/GraphQL 双栈服务能力。

3. **第三代：客户端内嵌执行、异构高并发管道与 AI 原生查询**
   在 Solana 等超高吞吐链上，`Yellowstone gRPC`（Geyser 插件）结合 `Carbon` 直接从验证者内存流式捕获状态变更；EVM 生态则向节点内嵌执行扩展（如 Reth ExEx）演进以消除跨进程序列化损耗。同时，`Subgraph MCP` 与 `Chainbase Manuscript` 正将链上实时索引流无缝接入 LLM 智能体上下文。

### 架构选型矩阵
- **离线科研、量化回测与数仓构建**：首选 `Cryo`（极速导出 Parquet）+ `ethereum-etl` + `Dune Spellbook`（dbt 语义建模）。
- **DApp 实时业务后端**：全栈 TypeScript 优先选 `Ponder` 或 `Envio HyperIndex`；纯 SQL 极简管道选 `Shovel`；Rust 高性能自定义选 `rindexer`。
- **多链大规模历史流处理与去中心化交付**：选 `Substreams`、`Subsquid`、`The Graph` 或 `SubQuery`；Solana 实时管道标配 `Yellowstone gRPC` + `Carbon`。

## ⚡ 实操落地路线

1. 明确消费场景与延迟 SLA 边界：区分实时 DApp 业务后端（亚秒至秒级延迟、需自动 Reorg 原子回滚，选 Ponder / HyperIndex / Shovel）与离线量化分析数仓（高吞吐列式回填，选 Cryo / Substreams / Ethereum-ETL）。
2. 选定高吞吐链上数据摄取源：小规模合约可直接对接归档节点 JSON-RPC；全链或跨年历史回填优先接入二进制加速层与数据湖（HyperSync、SQD Network、Firehose Flat Files），Solana 场景挂载 Yellowstone gRPC Geyser 流。
3. 构建强类型 ABI / IDL 解码与状态转换层：导入智能合约 ABI 或 Anchor IDL 自动生成强类型实体与处理器，处理动态工厂子合约（Factory Contracts）派生追踪及内部调用（Traces）关联。
4. 设计确定性区块重组（Reorg）容错与幂等写入机制：利用区块父子哈希链校验与终局性高度（Finalized Block）水位线，通过 PostgreSQL 原子事务回滚或 ClickHouse 版本折叠表（ReplacingMergeTree）确保账本最终一致性。
5. 分层持久化与标准化服务暴露：实时状态写入 PostgreSQL 并暴露 GraphQL / REST API 供前端消费；海量时序明细落盘 Parquet 或 ClickHouse 并通过 dbt（如 Dune Spellbook 范式）构建语义宽表，同时可选配 Subgraph MCP 赋能 AI Agent 自然语言查询。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    subgraph Source["1. 链上数据源层"]
        A1["EVM 归档节点 / Rollup Sequencer"]
        A2["Solana Validator 内存运行时"]
        A3["去中心化数据湖与加速层 (SQD / HyperSync)"]
    end
    subgraph Ingest["2. 高吞吐摄取与流传输层"]
        B1["JSON-RPC 批量提取 (Cryo / Ethereum-ETL)"]
        B2["节点插桩扁平流 (Firehose / Yellowstone gRPC)"]
        B3["二进制列式拉取 (Cap'n Proto / Arrow)"]
    end
    subgraph Decode["3. ABI/IDL 解码、Reorg 状态机与转换层"]
        C1["应用级索引框架 (Ponder / HyperIndex / rindexer / Shovel)"]
        C2["并行 Wasm 与流式管道 (Substreams / Squid SDK / Carbon)"]
        C3["数仓语义层建模 (Dune Spellbook / dbt)"]
    end
    subgraph Sink["4. 存储引擎与消费终端"]
        D1["OLTP 业务库与 API (PostgreSQL / GraphQL)"]
        D2["OLAP 分析数仓与列存 (ClickHouse / Parquet / BigQuery)"]
        D3["DApp 前端 / 量化风控 / AI Agent (Subgraph MCP)"]
    end
    A1 --> B1
    A1 --> B2
    A2 --> B2
    A3 --> B3
    B1 --> C1
    B1 --> C3
    B2 --> C2
    B3 --> C1
    B3 --> C2
    C1 --> D1
    C2 --> D1
    C2 --> D2
    C3 --> D2
    D1 --> D3
    D2 --> D3
```

## 📚 精选索引表（共 19 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**The Graph Node**](https://github.com/graphprotocol/graph-node) | 去中心化 Subgraph 与数据湖索引网络 | `GitHub Repo` | 必看核心 | ⭐ 3.17k<br><sub>2026-12-24</sub> | 去中心化链上索引协议 The Graph 的官方核心 Rust 节点实现，负责摄取 EVM 及多链区块事件、在 WebAssembly 运行时中执行开发者编写的 Subgraph 映射逻辑，并将结构化实体存入 PostgreSQL 以提供标准 GraphQL 查询。<br><sub>💡 Web3 索引领域最具影响力的去中心化协议核心节点；支持标准 RPC 轮询以及 StreamingFast Firehose / Substreams 高速流式数据源接入；内置完备的区块哈…</sub> | `支持通过 Docker Compose（graph-node + IPFS + PostgreSQL）启动本地自托管节点，配合 npx @…` |
| 2 | [**Subsquid (SQD) Squid SDK**](https://github.com/subsquid/squid-sdk) | 去中心化 Subgraph 与数据湖索引网络 | `Framework` | 必看核心 | ⭐ 1.35k<br><sub>2026-12-28</sub> | 模块化 TypeScript 区块链 ETL 与高性能批量索引开发套件，结合去中心化 SQD Network 数据湖归档架构，广泛支持 EVM、Solana 与 Substrate/Polkadot 生态的海量链上数据抽取、转换与 GraphQL/数据库持久化。<br><sub>💡 突破逐块单条事件处理的传统瓶颈，采用高度优化的批处理向量化上下文（Batch Context）一次批量解码与落库数千条记录；天然对接 SQD 去中心化网络实现每秒数万区块的历史追赶，并在追…</sub> | `npm i -g @subsquid/cli；初始化项目：sqd init my-squid -t evm` |
| 3 | [**Ponder**](https://github.com/ponder-sh/ponder) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 必看核心 | ⭐ 1.16k<br><sub>2026-12-21</sub> | 面向以太坊与 EVM 兼容链的开源全栈 TypeScript 应用级数据索引框架，允许开发者用纯 TypeScript 编写合约事件与交易调用处理逻辑，自动持久化至 PostgreSQL（或本地 PGlite）并即时生成生产级查询 API。<br><sub>💡 提供媲美现代前端框架的本地热重载（Hot Reloading）体验；基于 Viem 与 ABIType 实现从合约 ABI 到数据库表的全链路端到端 TypeScript 类型推导；自动处…</sub> | `npm create ponder@latest my-indexer；启动本地热重载开发服务：npm run dev` |
| 4 | [**Yellowstone gRPC (Dragon's Mouth)**](https://github.com/rpcpool/yellowstone-grpc) | 底层流式摄取、并行 Wasm 与多链插件管道 | `GitHub Repo` | 必看核心 | ⭐ 1.04k<br><sub>2026-12-23</sub> | Triton One 开源维护的 Solana 高性能 Geyser 插件与 gRPC 流传输组件（代号 Dragon's Mouth），直接从验证者节点运行时以超低延迟双向 gRPC / Protobuf 流实时推送账户变更、交易执行、Slot 状态与完整区块。<br><sub>💡 直接钩入 Solana 验证者（Agave / Firedancer 生态）底层 Geyser 接口内存管道，彻底绕开 JSON-RPC 轮询与 WebSocket 订阅在高负载下的延迟与…</sub> | `在 Solana 验证者配置加载 libyellowstone_grpc_geyser 插件，客户端使用 cargo add yellow…` |
| 5 | [**Envio HyperIndex**](https://github.com/enviodev/hyperindex) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 必看核心 | ⭐ 580<br><sub>2026-12-29</sub> | Envio 打造的超高速多链智能合约索引框架（支持各类 EVM 网络与 Fuel 等），开发者通过配置文件声明合约 ABI 与 GraphQL Schema，并使用 TypeScript/JavaScript/ReScript 编写事件处理器即可构建极速实时后端。<br><sub>💡 原生集成 HyperSync 二进制加速网络作为默认数据源（亦可降级使用标准 RPC），历史区块回填速度较传统 JSON-RPC 提升数百至上千倍；内置多线程异步事件流水线、动态工厂合约（…</sub> | `npx envio init；启动本地索引与 Hasura/GraphQL 面板：npx envio dev` |
| 6 | [**StreamingFast Substreams**](https://github.com/streamingfast/substreams) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 必看核心 | ⭐ 249<br><sub>2026-12-24</sub> | StreamingFast 为 The Graph 生态打造的大规模并行化流式区块链数据处理引擎，开发者使用 Rust 编写可组合的 Map/Store 数据转换模块并编译为 WebAssembly，支持在 EVM、Solana、 Starknet 等多链上实现百倍级吞吐加速。<br><sub>💡 采用有向无环图（DAG）模块化设计与不可变历史区间分片并发机制，允许跨数百个工作线程同时回填多年历史区块；具备高度可组合性（Composability），开发者可直接复用社区已发布的 DE…</sub> | `brew install streamingfast/tap/substreams；流式运行包：substreams run -e mai…` |
| 7 | [**SubQuery (subql)**](https://github.com/subquery/subql) | 去中心化 Subgraph 与数据湖索引网络 | `Framework` | 强烈推荐 | ⭐ 18.7k<br><sub>2026-11-12</sub> | 通用开源多链数据索引框架，支持 Ethereum/EVM、Polkadot/Substrate、Cosmos、Stellar 等上百条异构区块链网络，允许开发者通过 TypeScript 转换链上状态与事件并构建高性能 GraphQL API。<br><sub>💡 在非 EVM 异构公链（尤其是 Polkadot 平行链、Cosmos Appchains、Algorand、NEAR 等）拥有极深厚的适配器积累，同时全面兼容 EVM 生态；提供统一的…</sub> | `npm install -g @subql/cli；初始化多链索引工程：subql init my-project` |
| 8 | [**Blockscout**](https://github.com/blockscout/blockscout) | 全链区块浏览器索引、AI MCP 与架构指南 | `Platform` | 强烈推荐 | ⭐ 4.80k<br><sub>2026-12-28</sub> | 业界部署最广泛的开源全功能 EVM 区块浏览器与全链级数据索引平台，是各类以太坊 L2 Rollup、OP Stack / Arbitrum Orbit 应用链以及企业联盟链自建全量链上账本索引、合约验证与开放数据 API 的基础设施标配。<br><sub>💡 基于 Erlang/Elixir BEAM 虚拟机卓越的容错与高并发 Actor 模型实现实时热块索引与历史缺失区块并发回填（Catchup Indexer）双引擎协同；内置 Solidi…</sub> | `git clone https://github.com/blockscout/blockscout.git；进入 docker-comp…` |
| 9 | [**rindexer**](https://github.com/joshstevens19/rindexer) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 强烈推荐 | ⭐ 766<br><sub>2026-12-28</sub> | 基于 Rust 构建的高速开源零代码/低代码 EVM 区块链索引工具集，旨在以最小样板代码开销实现智能合约事件与原生交易的高吞吐解码、落库与实时查询服务。<br><sub>💡 兼具“零代码 YAML 即配即用”与“完整 Rust 代码生成自定义逻辑”两种工作模式；只需要填入合约地址、网络 RPC 和 ABI 即可自动建表、并发追块、处理链重组并拉起内置 Grap…</sub> | `curl -L https://rindexer.xyz/install.sh \| bash；创建项目：rindexer new；启动索…` |
| 10 | [**Carbon (Solana Indexer)**](https://github.com/sevenlabs-hq/carbon) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 强烈推荐 | ⭐ 650<br><sub>2026-12-02</sub> | Seven Labs 开源的模块化 Rust Solana 专用索引器与实时数据管道框架，帮助开发者快速构建面向 Solana 复杂智能合约指令、账户状态变更及跨程序调用（CPI）的强类型解码与存储后端。<br><sub>💡 针对 Solana 账户模型与嵌套内部指令（CPI）解析痛点打造，提供高度解耦的 Datasources（无缝支持 Yellowstone gRPC、Helius WebSocket、RP…</sub> | `cargo install carbon-cli；从 Anchor IDL 脚手架生成 Solana 索引工程：carbon-cli pa…` |
| 11 | [**Shovel**](https://github.com/indexsupply/shovel) | 新一代 EVM 与多链应用级索引框架 | `GitHub Repo` | 强烈推荐 | ⭐ 254<br><sub>2026-01-11</sub> | Index Supply 开源的轻量级 Go 语言以太坊至 PostgreSQL 同步索引器，通过简洁的声明式 JSON 配置将任意标准 JSON-RPC 节点上的区块、交易与日志原子化同步到关系型数据库中。<br><sub>💡 单二进制零外部运行时依赖，极致轻量；首创基于严格 PostgreSQL 事务边界的“Crash-only”容错架构与确定性 Reorg 自动清理回退；不强制引入专有 ORM 或 Graph…</sub> | `go install github.com/indexsupply/shovel/cmd/shovel@latest；运行同步：shove…` |
| 12 | [**Envio HyperSync Client (Rust)**](https://github.com/enviodev/hypersync-client-rust) | 极速链上数据提取与批量 ETL 引擎 | `Data/API` | 强烈推荐 | ⭐ 38<br><sub>2026-12-24</sub> | Envio HyperSync 高性能链上数据检索层的核心开源 Rust 客户端SDK，旨在作为传统慢速 JSON-RPC 的二进制流式替代方案，支持以极高吞吐批量读取区块、交易、事件日志与执行 Traces。<br><sub>💡 采用 Cap'n Proto 二进制序列化传输协议，支持单次请求内完成复杂的 Topic、合约地址、区块区间与交易字段组合过滤；原生支持直接落盘为 Apache Arrow 内存表或 Pa…</sub> | `cargo add hypersync-client 或 pip install hypersync / npm i @envio-dev…` |
| 13 | [**Chainbase Manuscript**](https://github.com/chainbase-labs/manuscript-core) | 全链区块浏览器索引、AI MCP 与架构指南 | `Framework` | 前沿追踪 | ⭐ 694<br><sub>2026-08-09</sub> | Chainbase 开源的可编程链上数据流与本地化 ETL 编排框架（Rust/Go 核心），支持开发者在本地或云端利用统一 SQL 算子对海量多链数据集进行流批一体转换与定制化落库。<br><sub>💡 以声明式 Manuscript 工作流配置整合多链异构数据源，内置高性能流式 SQL 执行引擎实现链上与链下数据的实时关联（Stream-Table Join）和清洗聚合，并可一键下沉到本…</sub> | `curl -fsSL https://install.chainbase.com \| bash 安装 manuscript-cli；通过…` |
| 14 | [**Apibara DNA**](https://github.com/apibara/dna) | 底层流式摄取、并行 Wasm 与多链插件管道 | `Framework` | 前沿追踪 | ⭐ 218<br><sub>2026-05-18</sub> | Apibara Direct Node Access (DNA) 开源跨链流式数据协议与索引器开发框架，旨在将链上实时区块与历史状态流安全规范化，并在自动感知处理链重组（Reorg-aware）的前提下无缝投递至各类 Web2 数据库与消息队列。<br><sub>💡 Starknet 生态核心索引基建并扩展至 EVM 等多链；在传输协议层内置基于区块游标的数据终局性分级（Pending / Accepted / Finalized）与自动状态失效回滚通…</sub> | `npx @apibara/create-app@latest；本地运行流式索引器：npm run dev` |
| 15 | [**Subgraph MCP Server**](https://github.com/graphops/subgraph-mcp) | 全链区块浏览器索引、AI MCP 与架构指南 | `MCP Server` | 前沿追踪 | ⭐ 8<br><sub>2025-06-24</sub> | GraphOps 面向 The Graph 去中心化索引网络构建的开源 Model Context Protocol (MCP) 服务端，赋予 AI 编码助手与自主智能体检索公共 Subgraph、自动解析 GraphQL Schema 并以自然语言实时查询链上结构化数据的能力。<br><sub>💡 打通去中心化链上索引器与大语言模型智能体（Claude、Cursor 及各类 MCP 客户端）的标准化桥梁；支持按关键词或合约地址检索已发布的 Subgraph、内省（Introspect…</sub> | `cargo install --git https://github.com/graphops/subgraph-mcp 或通过 npx…` |
| 16 | [**TrueBlocks Core**](https://github.com/TrueBlocks/trueblocks-core) | 极速链上数据提取与批量 ETL 引擎 | `GitHub Repo` | 进阶扩展 | ⭐ 1.09k<br><sub>2026-12-29</sub> | 主打本地数据主权与极致轻量化设计的以太坊地址级索引引擎（含 chifra 命令行工具），直接从本地节点扫描构建全链地址出现索引（Appearance Index），实现无需云端重型数据库的亚秒级账户历史查询与精准会计对账。<br><sub>💡 独创稀疏地址出现位置索引（Unchained Index，可通过 IPFS 分发共享），索引体积比传统全量关系库小一个数量级以上；完全运行于用户本地硬件与自建节点之上，零第三方隐私泄露，特…</sub> | `构建或安装二进制后使用 chifra CLI：chifra list <address> 或 chifra export --accoun…` |
| 17 | [**DipDup**](https://github.com/dipdup-io/dipdup) | 新一代 EVM 与多链应用级索引框架 | `Framework` | 进阶扩展 | ⭐ 274<br><sub>2026-11-21</sub> | 面向 Python 开发者与量化数据团队的声明式多链选择性索引框架（支持 EVM、Starknet、Tezos 等生态），无需编写底层区块同步和数据库迁移样板代码即可将合约事件接入 Python 数据处理与机器学习栈。<br><sub>💡 填补了高性能应用级索引器在 Python 生态中的空白；采用声明式 YAML 路由配置触发异步 Python 回调函数，原生整合 Tortoise ORM、PostgreSQL 分区管理、…</sub> | `pip install dipdup；初始化项目：dipdup new；启动索引管道：dipdup run` |
| 18 | [**StreamingFast Firehose Core**](https://github.com/streamingfast/firehose-core) | 底层流式摄取、并行 Wasm 与多链插件管道 | `GitHub Repo` | 进阶扩展 | ⭐ 35<br><sub>2026-12-25</sub> | 区块链无关的文件驱动流式区块摄取底座（Firehose 核心栈），通过在全节点内部插桩直接导出高信息密度的扁平化区块文件（Flat Files）至对象存储，为 Substreams 及下游高性能索引集群提供高可靠顺序区块流。<br><sub>💡 彻底摒弃低效脆弱的 RPC 轮询范式，通过插桩后的区块链执行客户端（Instrumented Nodes）在共识与虚拟机执行期直接吐出含完整状态变更与内部调用树的 Protobuf 区块流…</sub> | `基于链专属二进制（如 fireeth / firehose-solana）与 firehose-core 组件部署流式读取器、Merger…` |
| 19 | [**Ethereum.org Data and Analytics Guide**](https://ethereum.org/en/developers/docs/data-and-analytics/) | 全链区块浏览器索引、AI MCP 与架构指南 | `Guide` | 进阶扩展 | —<br><sub>持续更新 (官方文档)</sub> | 以太坊官方开发者文档中的“链上数据与分析（Data and Analytics）”权威架构指南，系统阐释了智能合约事件日志的底层布隆过滤器检索局限、链上索引器（Indexers）核心设计模式、Subgraph 生命周期与离线数据仓库构建范式。<br><sub>💡 由以太坊官方社区持续审校更新，客观中立地梳理了直接 RPC 查询痛点、ABI 日志主题（Topics）编码原理、The Graph 去中心化索引机制、主流链上 ETL 工具对比及区块浏览器…</sub> | `直接通过浏览器访问官方文档页面阅读，结合各章节代码示例规划 DApp 索引层或离线 ETL 数仓架构` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] 执行客户端内嵌索引扩展（如 Reth Execution Extensions / ExEx）：直接在节点执行层内存进程内运行自定义 Rust 索引与 ETL 逻辑，彻底消除 JSON-RPC 进程间通信与序列化开销。
- [ ] 高吞吐并行 EVM 与超短区块时间（Monad、MegaETH 毫秒级出块）带来的实时流式状态同步、乐观预确认（Pre-confirmations）与极高频 Reorg 回滚架构演进。
- [ ] 可验证索引与零知识协处理器（ZK Coprocessors & Verifiable Indexing）：为离线 ETL 与 Subgraph 查询结果附加零知识有效性证明或密码学承诺，实现无需信任的跨链历史状态读取。
- [ ] 列式数据湖与边缘高速传输协议普及（Apache Arrow / Parquet / Iceberg + Cap'n Proto）：替代传统文本态 JSON-RPC 成为海量链上历史回填、量化特征工程与机器学习训练的标准数据底座。
- [ ] AI Agent 原生链上语义层与 MCP 标准化（如 Subgraph MCP、自然语言转 SQL/GraphQL）：将实时解码后的多链结构化指标直接注入大模型上下文，驱动自动化链上投研与风控智能体。
- [ ] EIP-4444（历史区块数据过期修剪）落地后的去中心化历史归档网络（Portal Network、SQD 数据湖、Firehose Flat Files）与轻量本地主权索引器协同演进。

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
