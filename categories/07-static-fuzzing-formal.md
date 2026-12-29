# 07. 合约静态分析、不变量模糊测试 (Invariant Fuzzing) 与形式化验证

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=static-fuzzing-formal) · [📥 待补充留空区](../BACKLOG.md)

> 聚焦智能合约白帽审计与高保障协议工程的三大确定性验证支柱：覆盖基于 AST/IR 与区间分析的静态扫描器（Slither、Wake、Pyrometer）、基于 Handler 与幽灵变量的有状态不变量模糊测试引擎（Echidna、Medusa、Foundry、Chimera），以及基于 SMT 求解器与形式化语义的符号执行及证明工具（Halmos、Kontrol、Certora Prover），并收录面向 AI 辅助审计的官方 MCP Server 与 Agent Skills。

**本专题统计**：收录 **17** 条精选资源 ｜ GitHub 累计 **28,126** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 纵深防御：现代智能合约自动化验证技术栈

随着链上协议组合性与经济模型日益复杂，单纯依赖人工审查已难以穷尽跨合约状态转换与极端精度舍入漏洞。专业审计团队普遍构建了**“静态分析 → 有状态不变量模糊测试 → 形式化验证”**的三层确定性验证体系，并通过 MCP 与 Agent Skills 与 AI 智能体深度协同。

#### 1. 静态分析与区间推导（秒级广度初筛）
静态工具通过解析 AST 或构建中间表示（如 Slither 的 `SlithIR`），无需运行代码即可秒级定位重入、未授权访问与存储碰撞，并输出继承图与调用图辅助威胁建模。工具链已覆盖通用扫描（Slither、Wake）、定制模式匹配（Semgrep、Slitherin）及数值边界区间分析（Pyrometer）。行业亦在快速迭代，如早期 Rust 静态分析器 Aderyn 已于 2026 年底官方归档，审计工程愈发聚焦可扩展分析引擎。

#### 2. 不变量模糊测试（有状态序列碰撞）
传统单元测试仅验证预设路径，而**不变量模糊测试（Invariant Fuzzing）**聚焦协议在任意随机交易序列下必须恒成立的核心定律（如账目守恒与偿付能力）。借助 **Echidna**、多核并行的 **Medusa** 与 **Foundry**，审计员通过编写 `Handler` 约束有效状态空间并引入幽灵变量（Ghost Variables）追踪跨调用累计状态；配合 **Chimera** 框架，同一套属性代码即可跨多引擎交叉碰撞。

#### 3. 符号执行与形式化验证（全空间数学证明）
随机采样难以穷尽极端算术分支，核心清算与会计模块需引入形式化验证在全输入空间做数学穷举。**Halmos** 与 **Kontrol** 直接复用 Foundry 语法连接 SMT 求解器与 KEVM 语义，显著降低了符号测试门槛；**Certora Prover** 则依托 CVL 规约语言对字节码实施机构级严格证明。结合 **Slither MCP** 等工具接口，AI 智能体正加速实现从辅助推导不变量到自动闭环形式化证明的工程跃迁。

## ⚡ 实操落地路线

1. 第一步：静态扫描与架构摸底 — 运行 Slither、Wake 与 Semgrep 完成已知高危反模式秒级初筛，配合 Pyrometer 分析复杂算术边界，或通过 Slither MCP 提取权限矩阵、存储布局与跨合约调用图。
2. 第二步：安全属性与不变量提炼 — 梳理协议状态机，从函数级局部后置条件（如滑点与权限约束）逐层提炼协议级全局经济不变量（如金库总份额与底层资产偿付恒等式），并引入 Crytic Properties 标准套件。
3. 第三步：统一 Handler 与幽灵变量建模 — 基于 Foundry 或 Chimera 跨引擎框架构建有界 Handler 合约过滤无效输入，部署 Ghost Variables 记录跨交易累计状态变化以支撑多步状态断言。
4. 第四步：多核有状态模糊测试碰撞 — 并发调度 Foundry Forge、Echidna 与 Medusa（必要时用 ItyFuzz 分叉真实链上状态）执行百万级覆盖率引导交易序列变异，利用 Shrinking 机制获取最小复现反例并修复缺陷。
5. 第五步：核心模块符号执行与形式化证明 — 对高风险定价数学库、内联汇编优化及核心清算模块，使用 Halmos 或 Kontrol 开展有界符号证明，并通过 Certora Prover (CVL) 与 HEVM 完成字节码级全输入空间数学验证与等价性背书。

## 🗺️ 领域生态图谱

```mermaid
flowchart TD
    SRC["智能合约源码与字节码 (Solidity / Vyper / EVM)"] --> SA["阶段一：静态分析与语义建模"]
    SA --> S1["Slither / Wake / Semgrep (AST 与 SlithIR 漏洞初筛)"]
    SA --> S2["Pyrometer / Slither MCP (数值区间分析与调用图提取)"]
    S1 --> SPEC["阶段二：安全规约与不变量建模"]
    S2 --> SPEC
    SPEC --> H1["Chimera / Crytic Properties (统一 Handler 与幽灵变量设计)"]
    H1 --> FUZZ["阶段三：有状态不变量模糊测试"]
    H1 --> FV["阶段四：符号执行与形式化验证"]
    FUZZ --> F1["Foundry Forge / Echidna / Medusa (覆盖率引导多序列变异)"]
    FUZZ --> F2["ItyFuzz (链上状态分叉与混合符号模糊测试)"]
    FV --> V1["Halmos / Kontrol (基于 Foundry 语法的 SMT 与 KEVM 证明)"]
    FV --> V2["Certora Prover / HEVM (CVL 规约与字节码等价性验证)"]
    F1 --> OUT["最小反例序列收缩 (Shrinking) / 数学完备性安全证明"]
    F2 --> OUT
    V1 --> OUT
    V2 --> OUT
```

## 📚 精选索引表（共 17 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Slither**](https://github.com/crytic/slither) | 静态分析与语义扫描 | `Security Tool` | 必看核心 | ⭐ 6.43k<br><sub>2026-12-24</sub> | 行业事实标准的 Solidity 与 Vyper 智能合约静态分析框架，可在秒级完成常见漏洞初筛、权限与控制流可视化及自定义代码架构审查。<br><sub>💡 内置 90+ 高精度漏洞检测器与调用图/继承图/存储布局打印器；转换源码为 SlithIR 静态单赋值中间表示，提供强大的 Python API 支持审计员编写项目专属的语义级检测脚本。</sub> | `pipx install slither-analyzer && slither .` |
| 2 | [**Echidna**](https://github.com/crytic/echidna) | 不变量与属性模糊测试 | `Security Tool` | 必看核心 | ⭐ 3.21k<br><sub>2026-12-27</sub> | 基于 Haskell 开发的殿堂级 EVM 智能合约属性模糊测试引擎（Property-Based Fuzzer），专门用于通过随机有状态交易序列碰撞用户定义的业务不变量。<br><sub>💡 支持覆盖率引导的字节码反馈变异、智能字典提取（常量与字符串自动抽取）、多交易状态序列探索，并能在破坏不变量后自动将复现路径收缩（Shrinking）为最短最简交易序列。</sub> | `echidna . --contract TestContract --config echidna.yaml` |
| 3 | [**Building Secure Contracts**](https://github.com/crytic/building-secure-contracts) | AI 智能体集成与安全指南 | `Guide` | 必看核心 | ⭐ 2.49k<br><sub>2026-12-28</sub> | 智能合约安全工程与自动化验证领域的权威开源指南集，系统讲授如何将静态分析、属性模糊测试与架构安全检查清单融入协议研发与白帽审计全流程。<br><sub>💡 涵盖安全开发生命周期路线图、Token 集成避坑核对清单、Echidna 不变量设计实战教程与 Slither 自定义检测脚本开发手册，是合约审计工程师入门与进阶的必修圣经。</sub> | `在线阅读仓库文档与 secure-contracts.com 配套手册并按章节演练实验工程` |
| 4 | [**Halmos**](https://github.com/a16z/halmos) | 符号执行与形式化验证 | `Security Tool` | 必看核心 | ⭐ 1.06k<br><sub>2025-08-06</sub> | 由 a16z crypto 开源的轻量级 EVM 符号测试与有界形式化验证工具，支持直接复用现有 Foundry Solidity 测试代码对全输入空间进行数学证明。<br><sub>💡 零新语言学习成本，直接将 Foundry 参数化测试（以 check_ 开头）转化为符号字节码路径并交由 Z3 / Bitwuzla 等 SMT 求解器穷举求解，精准给出破坏断言的具体数学…</sub> | `pipx install halmos && halmos --contract MySymTest` |
| 5 | [**Medusa**](https://github.com/crytic/medusa) | 不变量与属性模糊测试 | `Security Tool` | 必看核心 | ⭐ 506<br><sub>2026-12-28</sub> | 基于 Go 与 go-ethereum 构建的新一代多核并行覆盖率引导智能合约模糊测试器，专为大型 DeFi 协议的高吞吐量有状态不变量测试打造。<br><sub>💡 原生支持多 Worker 并发模糊测试调度、精细化覆盖率报告生成、链状态测试与可扩展 Go API，在大规模复杂多合约协议上的吞吐量与状态空间搜索速度表现卓越。</sub> | `go install github.com/crytic/medusa@latest && medusa fuzz` |
| 6 | [**Certora Prover**](https://github.com/Certora/CertoraProver) | 符号执行与形式化验证 | `Security Tool` | 必看核心 | ⭐ 351<br><sub>2026-12-15</sub> | 顶级协议标配的机构级自动化智能合约形式化验证引擎，通过 CVL 规约语言与多 SMT 求解器编排为复杂金融协议提供严密的数学完备性证明。<br><sub>💡 核心证明引擎已全面开源；基于声明式规约语言 CVL（支持参数化规则、高阶不变量、Ghosts 与 Hooks）直接对编译后的字节码建模，避免编译器优化引入的语义偏差，并已扩展支持 EVM、…</sub> | `pip install certora-cli && certoraRun.py conf/verify.conf` |
| 7 | [**Semgrep Smart Contracts**](https://github.com/Decurity/semgrep-smart-contracts) | 静态分析与语义扫描 | `GitHub Repo` | 强烈推荐 | ⭐ 715<br><sub>2026-12-23</sub> | 由安全团队 Decurity 维护的智能合约专用 Semgrep 静态分析规则库，覆盖 Solidity 及多链生态的高危漏洞模式与常见反模式匹配。<br><sub>💡 基于轻量级 YAML 语法定义结构化代码模式，无需编写复杂 AST 解析代码即可在数分钟内将最新披露的 DeFi 漏洞模式转化为全库扫描规则，适合集成进 CI/CD。</sub> | `semgrep --config "p/smart-contracts" 或克隆仓库后运行 semgrep --config ./soli…` |
| 8 | [**Crytic Properties**](https://github.com/crytic/properties) | 不变量与属性模糊测试 | `GitHub Repo` | 强烈推荐 | ⭐ 373<br><sub>2026-03-09</sub> | 开箱即用的标准化智能合约安全属性与不变量库，内置针对 ERC20、ERC721、ERC4626 金库及常用定点数学库的通用可复用测试套件。<br><sub>💡 沉淀了顶尖审计专家针对 ERC4626 首存通胀/舍入方向漏洞、ERC20 账本平衡与数学库单调性的上百条现成不变量断言，大幅缩短白帽审计中的属性建模时间。</sub> | `forge install crytic/properties 并在测试合约中继承对应标准属性基类` |
| 9 | [**Kontrol**](https://github.com/runtimeverification/kontrol) | 符号执行与形式化验证 | `Security Tool` | 强烈推荐 | ⭐ 130<br><sub>2026-10-15</sub> | 将权威的 KEVM 形式化 EVM 语义与 Foundry 开发者工作流无缝结合的形式化验证框架，让审计员无需编写独立规约语言即可完成符号执行证明。<br><sub>💡 底层依托经过严格数学公理化定义的 KEVM（K 框架 EVM 形式化语义），既支持开发者用纯 Solidity Foundry 测试运行形式化证明，又支持高精度的代码重构/优化字节码等价性…</sub> | `kup install kontrol && kontrol build && kontrol prove` |
| 10 | [**Trail of Bits Security Skills**](https://github.com/trailofbits/skills) | AI 智能体集成与安全指南 | `Agent Skill` | 前沿追踪 | ⭐ 9.21k<br><sub>2026-12-23</sub> | Trail of Bits 开源的 AI 编码与安全审计 Agent Skills 技能库，封装了经过实战检验的漏洞挖掘、属性不变量建模与自动化工具编排工作流指令。<br><sub>💡 包含针对智能合约不变量设计、基于属性的测试（Property-Based Testing）脚手架搭建、静态分析分诊与差异审查的模块化 SKILL.md 规范，指导 AI 智能体按顶尖安全研…</sub> | `克隆或安装对应插件目录至 Claude Code / AI Coding Agent 的 skills 目录中按需激活` |
| 11 | [**ItyFuzz**](https://github.com/fuzzland/ityfuzz) | 不变量与属性模糊测试 | `Security Tool` | 前沿追踪 | ⭐ 1.12k<br><sub>2025-12-10</sub> | 融合数据流引导与混合符号执行（Concolic Execution）的字节码级高性能智能合约与链上状态模糊测试引擎，兼容 Echidna 属性与断言规范。<br><sub>💡 结合快照状态调度（Snapshot-based Scheduling）与实时链上 RPC 分叉能力，无需人工编写繁琐脚手架即可直接针对复杂 DeFi 状态组合与闪电贷边界交互进行深度不变量…</sub> | `ityfuzz evm -t "build/*" --Concolic` |
| 12 | [**Pyrometer**](https://github.com/nascentxyz/pyrometer) | 静态分析与语义扫描 | `Security Tool` | 前沿追踪 | ⭐ 797<br><sub>2025-02-14</sub> | 融合抽象解释、符号区间边界分析（Bound Analysis）与数据流追踪的实验性高阶 Solidity 分析器，专攻复杂算术逻辑与参数边界审计。<br><sub>💡 不同于传统语法模式匹配，Pyrometer 在控制流图上追踪每个变量的整数上下界区间与约束传播，能直观在终端展示复杂 DeFi 数学公式的潜在溢出、除零与精度截断风险。</sub> | `cargo install --git https://github.com/nascentxyz/pyrometer pyrometer…` |
| 13 | [**Slither MCP**](https://github.com/trailofbits/slither-mcp) | AI 智能体集成与安全指南 | `MCP Server` | 前沿追踪 | ⭐ 100<br><sub>2026-12-27</sub> | Trail of Bits 官方推出的 Slither Model Context Protocol 服务端，将合约 AST 元数据、调用图、继承树与静态漏洞扫描能力以确定性工具接口暴露给 AI 审计智能体。<br><sub>💡 提供结构化的函数源码读取、修饰符与权限矩阵检索、状态变量读写追踪及静态检测器按需调用工具，避免大模型盲目全量读码导致的上下文污染与幻觉。</sub> | `uvx slither-mcp（可一键挂载至 Claude Code、Cursor 等支持 MCP 的智能体客户端）` |
| 14 | [**Aderyn**](https://github.com/Cyfrin/aderyn) | 静态分析与语义扫描 | `Security Tool` | 进阶扩展 | ⭐ 805<br><sub>2026-11-17</sub> | 由 Cyfrin 使用 Rust 编写的 AST 驱动型 Solidity 静态分析器，曾广泛用于审计初筛与自动化报告输出，现作为 Rust 合约静态分析器设计的经典参考实现。<br><sub>💡 基于 Rust 构建的极速 AST 遍历架构与 Markdown/JSON 审计报告自动生成机制；注：官方已于 2026 年 11 月宣布项目归档退役并下架安装包，现开源代码主要供基于 R…</sub> | `参考仓库源码架构（官方 CLI 与 Action 已于 2026.11 归档停更，新项目建议迁移至 Slither 或 Wake）` |
| 15 | [**Slitherin**](https://github.com/pessimistic-io/slitherin) | 静态分析与语义扫描 | `GitHub Repo` | 进阶扩展 | ⭐ 376<br><sub>2024-06-25</sub> | 由安全审计机构 Pessimistic 开源的 Slither 增强型自定义检测器扩展包，显著拓宽了原生 Slither 对业务逻辑异味与边缘安全隐患的覆盖面。<br><sub>💡 针对实战人工审计痛点补充了数十项高敏检测器（如特定 ERC 标准兼容性缺陷、危险算术顺序与跨合约状态读取异味），可直接作为插件无缝注入现有 Slither CLI。</sub> | `pip install slitherin && slither . --detect slitherin` |
| 16 | [**HEVM**](https://github.com/argotorg/hevm) | 符号执行与形式化验证 | `Security Tool` | 进阶扩展 | ⭐ 366<br><sub>2026-12-29</sub> | 现由以太坊基金会形式化方法团队维护的 Haskell EVM 实现，专为智能合约符号执行、字节码等价性数学验证与底层调试设计。<br><sub>💡 内置完备的符号执行引擎与字节码等价性检查器（hevm equivalence），能够严格证明合约升级、Yul 内联汇编优化前后在所有可能输入下的状态转移与返回值完全等价。</sub> | `通过 Nix 或官方预编译二进制安装后执行 hevm symbolic --code <hex> 或 hevm test` |
| 17 | [**Awesome Advanced Smart Contracts Testing & Verification**](https://github.com/GianfrancoBazzani/awesome-advanced-smart-contracts-testing-and-verification) | AI 智能体集成与安全指南 | `Awesome List` | 进阶扩展 | ⭐ 77<br><sub>2024-07-31</sub> | 专注于智能合约高阶测试方法论的精选开源导航库，全面汇总有状态不变量模糊测试、变异测试、符号执行与形式化验证的工具、教程与实战案例。<br><sub>💡 系统分类收录了属性测试、不变量 Handler 设计模式、变异测试（如 Vertigo/Gambit 评估测试集有效性）、符号执行与形式化验证工具对比及头部协议真实证明仓库。</sub> | `直接访问 GitHub README 按测试与验证阶段索引查阅对应工具、论文与实战模板` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] AI 智能体与确定性验证工具的闭环协同：通过 Slither MCP 与安全 Agent Skills 自动提取合约状态机、生成 Handler 不变量并调用 Halmos/Medusa 验证反例
- [ ] “测试即证明”统一工作流普及：基于 Chimera 等中间层消除 Foundry Fuzzing、Echidna/Medusa 与 Halmos/Kontrol 之间的语法壁垒，实现一套 Solidity 测试跨引擎复用
- [ ] 多虚拟机与非 EVM 形式化验证扩展：Certora Prover 等引擎加速向 Solana (SVM/SBF)、Stellar Soroban 及 Move 生态延伸字节码级数学证明能力
- [ ] 混合符号模糊测试（Concolic / Hybrid Fuzzing）：以 ItyFuzz 为代表，融合数据流引导、实时链上状态分叉与轻量 SMT 求解以突破复杂算术分支瓶颈
- [ ] ZK 零知识电路与预编译合约形式化验证：结合 Lean 4、KEVM 与专用算术电路约束求解器，解决 Rollup 核心验证合约与电路一致性难题
- [ ] 工具链代际更替与整合：随着 Cyfrin Aderyn 在 2026 年底归档退役，静态分析生态正加速向内置 LSP 语言服务、增量抽象解释与 AI 原生接口的一体化框架演进

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
