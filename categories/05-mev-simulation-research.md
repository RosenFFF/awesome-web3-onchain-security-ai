# 05. 交易模拟执行 (EVM Simulation)、订单流与 MEV 研究基座

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=mev-simulation-research) · [📥 待补充留空区](../BACKLOG.md)

> 涵盖以 revm 与 Foundry Anvil 为核心的 Rust 内存级 EVM 模拟引擎、Tenderly 全链路交易仿真调试生态、Flashbots Protect 与 MEV Blocker 抗夹子隐私订单流路由，以及 mev-boost、rbuilder、Artemis 和 Brontes 等 PBS 区块构建与合规 MEV 归因研究基座。

**本专题统计**：收录 **19** 条精选资源 ｜ GitHub 累计 **21,536** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 一、先模拟后上链（Simulate-Before-Send）底层引擎
在现代 EVM 执行与安全架构中，“先模拟、后广播”已成为钱包风控、DeFi 路由与区块构建的核心前置网关。以 `bluealloy/revm` 为底座的 Rust 内存级虚拟机重塑了执行性能边界，配合 `revm-inspectors`、`Foundry Anvil`、`Reth` 与 `Tevm`，支持在内存中完成毫秒级主网状态分叉、存储槽状态覆写（State Overrides）与调用栈追踪，零成本预判滑点偏差与回滚风险。

### 二、云端交易仿真与捆绑调试生态
针对复杂多合约交互与多签治理提案，**Tenderly**（Simulation API、Virtual TestNets、CLI 及 SDK）提供了 REST 与 `tenderly_simulateBundle` RPC 双通道能力。通过历史区块状态锚定、多笔连续交易捆绑推演及精确资产余额差分（State Diff）解码，开发团队与金库多签可在交易签名上链前完成深度安全审计与异常根因定位。

### 三、抗夹子保护与订单流拍卖（OFA）路由
为抵御公开内存池中的抢跑与三明治攻击，**Flashbots Protect RPC**、**MEV Blocker**、**MEV-Share** 与 **CoW Protocol** 构建了隐私订单流保护网络：既通过私有通道直连构建者并提供失败零上链保护（Revert Protection），又借助可编程隐私与批量拍卖引导无害尾随套利（Backrunning），将捕获的正向价值返还给用户。

### 四、PBS 区块构建与模块化 MEV 研究架构
在提议者-构建者分离（PBS）体系下，`mev-boost`、Rust 构建器 `rbuilder` 与 `SUAVE` 构成了现代出块骨干。配合 Paradigm **Artemis**（采集器-策略-执行器模块化教学框架）及 **Brontes**、`mev-inspect-py` 链上归因工具，研究者可系统量化微观市场结构并设计抗 MEV 协议。

## ⚡ 实操落地路线

1. 本地内存分叉与环境构建：基于 revm、Anvil 或 Tevm 锚定目标区块高度，在本地内存中初始化零外部副作用的状态上下文。
2. 状态覆写与单步追踪审计：利用 revm-inspectors 或 Tenderly Simulation API 注入自定义账户余额与存储槽覆写，完整解码调用栈、事件日志与资产余额差分（State Diff）。
3. 多笔交易捆绑推演（Bundle Dry-run）：针对复杂原子操作或多签提案执行连续模拟，验证跨交易状态依赖、滑点保护边界并剔除存在 Revert 风险的指令。
4. 抗夹子隐私路由与 OFA 提交：通过 Flashbots Protect RPC、MEV Blocker 或 CoW 批量拍卖通道私密提交交易，阻断公开内存池三明治夹击并获取无害尾随套利返佣。
5. 落块验证与链上归因复盘：交易上链后利用 Brontes 或 mev-inspect-py 对区块实际执行轨迹进行事后归因审计，持续优化路由滑点参数与抗 MEV 机制设计。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    A["用户 / 智能钱包 / DeFi 协议"] --> B["本地内存模拟引擎 (revm / Anvil / Tevm)"]
    A --> C["云端捆绑仿真网关 (Tenderly Simulation API)"]
    B --> D{"状态覆写与安全预检通过?"}
    C --> D
    D -- "Revert / 滑点或授权异常" --> E["拦截广播并输出操作码级调用栈诊断"]
    D -- "预检通过" --> F["抗夹子隐私路由 (Flashbots Protect / MEV Blocker / CoW)"]
    F --> G["订单流拍卖 OFA (MEV-Share 可编程隐私 / Backrun 返佣)"]
    G --> H["PBS 区块构建与并发重模拟 (rbuilder / mev-boost)"]
    H --> I["以太坊主网安全落块"]
    I --> J["链上归因与防御审计 (Brontes / Artemis / mev-inspect-py)"]
```

## 📚 精选索引表（共 19 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Foundry (Anvil & Cast)**](https://github.com/foundry-rs/foundry) | EVM 内存模拟引擎 | `Framework` | 必看核心 | ⭐ 10.8k<br><sub>2026-12-29</sub> | 基于 Rust 与 revm 构建的以太坊开发与本地仿真工具链，其中 Anvil 内存节点与 `cast call --trace` 被广泛用于交易上链前的本地预执行与白帽防御验证。<br><sub>💡 内置 Anvil 本地内存节点与 Cast CLI，支持任意历史区块一键主网 Fork、账户伪装（Impersonation）及毫秒级多笔交易本地沙盒预演。</sub> | `anvil --fork-url <RPC_URL> --fork-block-number <BLOCK>` |
| 2 | [**Artemis**](https://github.com/paradigmxyz/artemis) | MEV 架构教学与链上归因 | `Framework` | 必看核心 | ⭐ 2.98k<br><sub>2024-03-05</sub> | Paradigm 开源的模块化 Rust MEV 架构参考与教学框架，结构清晰、解耦度高，是理解链上事件流处理、内存池预模拟与原子捆绑提交机制的经典架构教材。<br><sub>💡 将复杂的链上事件监控与模拟执行高度抽象为 Collector（事件采集）、Strategy（状态计算）与 Executor（交易捆绑路由）三段式清晰流水线。</sub> | `git clone https://github.com/paradigmxyz/artemis && cargo build` |
| 3 | [**mev-boost**](https://github.com/PBS-Foundation/mev-boost) | PBS 区块构建基座 | `GitHub Repo` | 必看核心 | ⭐ 1.46k<br><sub>2026-12-18</sub> | 以太坊提议者-构建者分离（PBS）官方开源中间件，允许验证者节点通过多个中继（Relays）从竞争性区块构建市场安全获取高收益区块头。<br><sub>💡 连接共识层验证者与开放区块构建市场的中立侧车（Sidecar），奠定了合并后以太坊 PoS 区块构建供应链的行业架构标准。</sub> | `mev-boost -mainnet -relay-check -relays <RELAY_URLS>` |
| 4 | [**rbuilder**](https://github.com/flashbots/rbuilder) | PBS 区块构建基座 | `GitHub Repo` | 必看核心 | ⭐ 580<br><sub>2026-09-09</sub> | Flashbots 开源的新一代工业级 Rust 以太坊区块构建器（Block Builder），完整展示了大规模订单流聚合、并行 EVM 交易模拟冲突消解与最优区块排序的核心工程实现。<br><sub>💡 正式取代旧版 Go builder，深度基于 revm 与 Reth 构建并发 Bundle 模拟、状态缓存与区块装箱优化算法。</sub> | `cargo run --release -- run <config.toml>` |
| 5 | [**Flashbots Protect RPC**](https://docs.flashbots.net/flashbots-protect/overview) | 抗夹子保护与订单流路由 | `Data/API` | 必看核心 | —<br><sub>Active / 主网基础设施</sub> | Flashbots 面向普通用户、钱包与 DApp 提供的抗夹子隐私交易 RPC 服务，在后台自动完成预模拟校验并将订单流安全分发至注册区块构建者。<br><sub>💡 完全绕过公开内存池抵御抢跑与三明治攻击，内置失败交易不上链保护（Revert Protection），并通过 Fast 模式与 MEV-Share 提供高达 90% 的 MEV 返佣。</sub> | `将钱包或应用 RPC 切换至 https://rpc.flashbots.net/fast` |
| 6 | [**MEV Blocker RPC**](https://mevblocker.io) | 抗夹子保护与订单流路由 | `Data/API` | 必看核心 | —<br><sub>Active / 主网基础设施</sub> | 由 CoW DAO 生态维护的开放式抗 MEV 隐私保护 RPC 与订单流拍卖（OFA）网络，在待打包区块中预模拟交易并实时过滤回滚或恶意抢跑行为。<br><sub>💡 细分 `/fast`、`/noreverts`、`/fullprivacy`、`/maxbackruns` 等多策略端点，保护用户免受夹子攻击的同时将无害尾随套利收益返还给交易发起方。</sub> | `配置自定义 RPC 端点 https://rpc.mevblocker.io/fast` |
| 7 | [**Tenderly Simulation Platform & Virtual TestNets**](https://tenderly.co) | 交易仿真调试生态 | `Platform` | 必看核心 | —<br><sub>Active / 商业与免费层并存</sub> | 业界领先的云端 EVM 交易仿真与可观测性平台，提供毫秒级预执行干跑（Dry-run）、源码级调用栈解码与 Gas 剖析，广泛集成于主流钱包防欺诈预检与 DeFi 聚合器。<br><sub>💡 支持 60+ EVM 网络的单笔及 Bundle 连续仿真、任意存储槽与余额覆写（State Overrides）、精确资产差分预览以及 Virtual TestNets 协同测试。</sub> | `调用 RPC 方法 tenderly_simulateTransaction 或 REST Simulation API` |
| 8 | [**Flashbots MEV Research**](https://github.com/flashbots/mev-research) | MEV 架构教学与链上归因 | `Guide` | 强烈推荐 | ⭐ 1.01k<br><sub>2026-12-16</sub> | Flashbots 官方开放学术与应用研究大本营，系统汇集了关于订单流市场结构、拍卖机制设计、跨域 MEV 及隐私计算在区块构建中应用的同行评审研究。<br><sub>💡 收录数十项 Flashbots Research Proposals (FRPs)、订单流拍卖博弈论建模、L2 排序器经济学以及协议级抗审查机制研究报告。</sub> | `在线阅读 FRPs 提案目录与开源学术报告归档` |
| 9 | [**Brontes**](https://github.com/SorellaLabs/brontes) | MEV 架构教学与链上归因 | `Security Tool` | 强烈推荐 | ⭐ 680<br><sub>2026-09-08</sub> | 基于 Reth 构建的超高性能开源区块链分析与系统化 MEV 检测归因引擎，帮助协议设计者与安全审计团队量化链上价值流失（LVR）并评估抗夹子机制有效性。<br><sub>💡 直接构建于 Reth 之上，通过全量执行轨迹树解析精准识别原子套利、三明治夹击、JIT 流动性与 CEX-DEX 套利等微观行为。</sub> | `cargo install --path crates/bin --locked` |
| 10 | [**Tenderly CLI**](https://github.com/Tenderly/tenderly-cli) | 交易仿真调试生态 | `GitHub Repo` | 强烈推荐 | ⭐ 589<br><sub>2026-12-22</sub> | Tenderly 官方开源命令行工具，用于在本地开发与运维环境中管理合约项目配置、触发交易仿真验证、同步虚拟测试网及追踪链上合约执行异常。<br><sub>💡 支持本地合约源码映射上传、交易故障复现导出及自动化 CI/CD 仿真流水线集成。</sub> | `brew tap tenderly/tenderly && brew install tenderly` |
| 11 | [**CoW Protocol Off-Chain Services**](https://github.com/cowprotocol/services) | 抗夹子保护与订单流路由 | `GitHub Repo` | 强烈推荐 | ⭐ 320<br><sub>2026-12-29</sub> | CoW Protocol 核心 Rust 链下服务仓库，实现了需求巧合（Coincidence of Wants）撮合与批量拍卖（Batch Auctions）求解器架构，是意图驱动型抗 MEV 交易系统的开源典范。<br><sub>💡 包含基于意图（Intent）的订单簿、Autopilot 与 Solver 竞价结算管线，通过统一清算价格从机制根源上消除组内价格排序操纵。</sub> | `cargo build (基于 Rust 与 Alloy 构建的链下撮合服务集群)` |
| 12 | [**revm-inspectors**](https://github.com/paradigmxyz/revm-inspectors) | EVM 内存模拟引擎 | `GitHub Repo` | 强烈推荐 | ⭐ 260<br><sub>2026-12-16</sub> | 专为 revm 打造的 EVM 执行钩子（Hooks）与追踪检查器集合，支持在单步操作码与子调用层级提取完整执行轨迹、资产变动与报错原因。<br><sub>💡 提供 Geth 风格 JS/四字节 Tracer、调用栈帧自省、Gas 剖析与边际状态变更捕获，是构建自定义 EVM 仿真审计器的标准组件。</sub> | `cargo add revm-inspectors` |
| 13 | [**MEV-Share Protocol**](https://github.com/flashbots/mev-share) | 抗夹子保护与订单流路由 | `Guide` | 强烈推荐 | ⭐ 148<br><sub>2023-07-14</sub> | 开源订单流共享与撮合协议规范，定义了钱包、用户与合规搜索者之间的可编程交易隐私匹配机制，确保用户在不暴露被夹风险的前提下捕获交易正外部性返佣。<br><sub>💡 引入可编程隐私提示（Hints，按需选择性披露哈希、日志或 Calldata），实现用户订单流价值内化与精细化隐私控制。</sub> | `参阅规范接入 mev_sendBundle 与 mev_simBundle JSON-RPC 接口` |
| 14 | [**Tevm**](https://github.com/evmts/tevm) | EVM 内存模拟引擎 | `Framework` | 前沿追踪 | ⭐ 449<br><sub>2026-12-29</sub> | 原生运行于 Node.js、Bun、Deno 与浏览器环境的轻量级以太坊内存客户端，将本地 EVM 状态分叉与交易预模拟能力直接引入 TypeScript 应用与智能钱包前端。<br><sub>💡 无需外部后端节点即可在前端浏览器、Edge Worker 或 AI Agent 运行时内完成主网 Fork、状态覆写与交易安全预检。</sub> | `npm install tevm` |
| 15 | [**SUAVE (suave-geth)**](https://github.com/flashbots/suave-geth) | PBS 区块构建基座 | `GitHub Repo` | 前沿追踪 | ⭐ 199<br><sub>2024-12-04</sub> | 面向统一拍卖价值表达（SUAVE）架构定制的开源执行客户端，支持保密计算与跨域区块构建合约，探索去中心化订单流路由与抗审查出块的前沿方向。<br><sub>💡 扩展保密执行存储（Confidential Compute Requests）与链下 EVM 模拟预编译指令，致力于将中心化构建者与订单流拍卖改造为去中心化可编程智能合约。</sub> | `suave-geth --suave.dev (启动本地 SUAVE 保密开发节点)` |
| 16 | [**mev-inspect-py**](https://github.com/flashbots/mev-inspect-py) | MEV 架构教学与链上归因 | `GitHub Repo` | 进阶扩展 | ⭐ 845<br><sub>2024-11-27</sub> | Flashbots 开源的 Python 以太坊区块扫描与历史 MEV 归因分析工具，通过对历史调用栈追踪进行结构化解码来识别和统计各类链上价值提取活动。<br><sub>💡 支持基于历史区块 Trace 回放自动分类清算、DEX 跨池套利与三明治受损交易，奠定了公开 MEV 数据透明度仪表盘的方法论基础。</sub> | `poetry install && poetry run alembic upgrade head` |
| 17 | [**Awesome MEV**](https://github.com/0xemperor/Awesome-MEV) | MEV 架构教学与链上归因 | `Awesome List` | 进阶扩展 | ⭐ 636<br><sub>2023-09-02</sub> | 社区持续维护的以太坊及多链 MEV 精选资源导航清单，涵盖经典学术文献、微观市场博弈分析、交易模拟基础设施及协议防御最佳实践。<br><sub>💡 系统梳理从《Flash Boys 2.0》奠基论文、暗黑森林案例复盘到主流仿真器、PBS 中继与抗 MEV 协议的知识图谱。</sub> | `按专题章节检索论文、技术演讲与开源工具链接` |
| 18 | [**mev-boost-relay**](https://github.com/flashbots/mev-boost-relay) | PBS 区块构建基座 | `GitHub Repo` | 进阶扩展 | ⭐ 501<br><sub>2026-11-24</sub> | PBS 生态中连接区块构建者（Builders）与验证者（Proposers）的开源参考中继实现，负责在向验证者披露完整交易内容前对提交区块执行严格模拟与出价核验。<br><sub>💡 涵盖区块有效负载模拟验证（Block Simulation）、出价托管与数据可用性核验完整流程，是研究 PBS 信任假设与中继验证机制的标准源码。</sub> | `make build && ./mev-boost-relay api` |
| 19 | [**Tenderly SDK**](https://github.com/Tenderly/tenderly-sdk) | 交易仿真调试生态 | `GitHub Repo` | 进阶扩展 | ⭐ 44<br><sub>2026-11-23</sub> | 官方开源 TypeScript/JavaScript 开发工具包，支持以编程方式调用 Tenderly Simulation API 执行状态覆写干跑、资产变更预估与合约监控管理。<br><sub>💡 内置强类型单笔交易与多笔 Bundle 模拟封装接口，便于在前端 DApp、多签治理脚本与交易路由服务中嵌入上链前校验。</sub> | `npm install @tenderly/sdk` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] 基于可信执行环境（TEE，如 Intel TDX/SGX）与 rbuilder/SUAVE 结合的可验证隐私区块构建与保密订单流撮合
- [ ] 基于 Reth Execution Extensions (ExEx) 节点内存直连架构的超低延迟状态同步与实时交易仿真管线
- [ ] 以太坊协议内生提议者-构建者分离（ePBS）与强制包含列表（FOCIL）对现有 mev-boost 中继供应链的重构
- [ ] 面向 AI Agent 链上自主交互的嵌入式 EVM 预执行沙盒（如 Tevm）与自动化交易前安全护栏（Pre-flight Guardrails）
- [ ] Layer-2 共享排序器（Shared Sequencers）与跨 Rollup 场景下的跨域订单流拍卖（Cross-domain OFA）及原子捆绑模拟
- [ ] 应用层内生 MEV 捕获机制（如 DEX Hooks 动态费率拍卖与应用专属排序 ASS）对传统内存池套利空间的压缩

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
