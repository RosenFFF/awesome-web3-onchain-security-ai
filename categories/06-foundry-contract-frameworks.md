# 06. 智能合约现代工程框架与标准安全合约库 (Foundry/OpenZeppelin)

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=foundry-contract-frameworks) · [📥 待补充留空区](../BACKLOG.md)

> 全面梳理以太坊及 EVM 智能合约现代工程工具链与标准安全合约库黄金栈，涵盖 Foundry (Forge/Cast/Anvil/Chisel) 与 Hardhat 3 高性能开发框架、OpenZeppelin v5 标准与可升级安全合约体系、Solady/Solmate/PRBMath 极致 Gas 优化基础组件，以及主网分叉测试、BTT 分支树建模与跨引擎不变量模糊测试工程生态。

**本专题统计**：收录 **20** 条精选资源 ｜ GitHub 累计 **52,966** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 一、 工程工具链的 Rust 化演进与双雄格局
智能合约工程体系已完成从早期 JavaScript 脚本驱动向 **Rust 高性能底层 + Solidity 原生测试** 的代际跨越。**Foundry**（`Forge` / `Cast` / `Anvil` / `Chisel`）凭借极速增量编译、零上下文切换的 Solidity 测试体验、强大的 EVM 作弊码（Cheatcodes）以及内置有状态模糊测试（Stateful Fuzzing），确立了协议研发与白帽安全审计的黄金基准，并在 v1.0 里程碑中实现了编译与追踪性能的全面跃升。与此同时，**Hardhat 3** 通过底层重构引入 Rust 驱动的执行引擎（EDR），将 Solidity 测试提升为一等公民并原生支持多链并发模拟，与 TypeScript 全栈测试生态无缝衔接；配合 Python 阵营的 **Wake** 与 **Ape**，形成了覆盖多语言背景的现代工程矩阵。

### 二、 标准安全合约库与极致 Gas 优化的双轨选型
在基础组件层，协议架构呈现出清晰的“可审计性优先”与“极限性能优先”双轨协同范式：
1. **标准安全与合规治理基石**：**OpenZeppelin Contracts v5.x** 全面采用 ERC-7201 命名空间存储布局消除代理升级存储碰撞风险，内置现代访问控制、跨链代币与账户抽象（ERC-4337 / ERC-7579）模块，并通过 `openzeppelin-foundry-upgrades` 在 Forge 脚本中实现部署前静态存储兼容性校验。
2. **极致内联汇编与数学原语**：从奠定极简风格的 **Solmate** 演进至当代主力库 **Solady**，开发者利用精细验证的 Yul 内联汇编在高频热路径（如签名验证、Merkle 证明、最小代理克隆与紧凑存储）上压榨每一单位 Gas；结合 **PRBMath** 高精度定点数运算与 **Permit2** 统一授权合约，构成了现代 DeFi 核心算力底座。

### 三、 主网分叉仿真与不变量防御工程闭环
现代合约质量保障已告别孤立的单元测试。标准研发管线以 **Soldeer** 管理纯净依赖，利用 **Bulloak** 基于分支树技术（BTT）从状态规范自动生成测试骨架；随后借助 `Anvil` 与 `vm.createSelectFork` 在真实主网状态快照上演练外部协议交互与治理升级；最终通过 **Chimera** 将状态机属性断言统一桥接至 Foundry、Echidna、Medusa 与符号执行引擎，构建可量化、可复现的纵深安全防线。

## ⚡ 实操落地路线

1. 步骤 1：工程脚手架与确定性依赖锁定 —— 基于 PaulRBerg/foundry-template 初始化仓库，使用 Forge 原生集成的 Soldeer 锁定固定版本的 forge-std、OpenZeppelin Contracts v5 与 Solady 依赖。
2. 步骤 2：交互式原型与双轨组件选型 —— 借助 OpenZeppelin Wizard 生成具备权限治理与 ERC-7201 命名空间隔离的可升级骨架，并在高频结算、签名校验与定点数运算热路径按需引入 Solady、PRBMath 与 Permit2。
3. 步骤 3：分支树规范先行（BTT） —— 在编写具体测试前编写 .tree 状态分支规范文件，运行 Bulloak 自动生成覆盖所有前置条件与回滚路径的 Solidity 单元测试套件并在 CI 中校验规范同步。
4. 步骤 4：主网分叉集成仿真（Mainnet Forking） —— 利用 Anvil 或 forge-std 的 vm.createSelectFork 锁定真实主网区块高度，在生产流动性、预言机报价与多签权限上下文中演练跨协议组合调用。
5. 步骤 5：有状态不变量测试与 Gas 快照剖析 —— 依托 Chimera 编写 Handler 驱动的协议核心会计恒等式断言，并发调用 Forge Invariant 与外部 Fuzzer 持续施压，同时通过 forge snapshot 监控每次提交的 Gas 回归。
6. 步骤 6：存储兼容性校验与可复现部署 —— 使用 forge script 搭配 OpenZeppelin Foundry Upgrades 自动拦截存储布局冲突或未初始化漏洞，通过 CREATE2 确定性部署并自动完成多链区块浏览器源码验证。

## 🗺️ 领域生态图谱

```mermaid
flowchart TD
    A["架构设计与规范建模 (Wizard / BTT .tree)"] --> B["工程初始化与依赖治理 (Foundry / Soldeer)"]
    B --> C["核心合约研发与双轨选型"]
    C --> C1["标准安全与代理升级层 (OpenZeppelin v5)"]
    C --> C2["热路径 Gas 优化与数学层 (Solady / PRBMath / Permit2)"]
    C1 --> D["多维防御验证闭环 (forge-std / Hardhat 3)"]
    C2 --> D
    D --> D1["单元测试与分支覆盖 (Bulloak / Forge Coverage)"]
    D --> D2["主网状态分叉仿真 (Anvil / createSelectFork)"]
    D --> D3["跨引擎不变量模糊测试 (Forge Invariant / Chimera)"]
    D1 --> E["确定性部署与升级安全门禁 (Foundry Upgrades / Cast)"]
    D2 --> E
    D3 --> E
```

## 📚 精选索引表（共 20 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**OpenZeppelin Contracts**](https://github.com/OpenZeppelin/openzeppelin-contracts) | 标准安全与可升级合约库 | `GitHub Repo` | 必看核心 | ⭐ 27.4k<br><sub>2026-12-25</sub> | 全球区块链行业应用最广泛、历经数千次实战审计验证的 Solidity 标准安全合约库，是构建代币、DeFi 金库、链上治理与权限控制系统的行业基石。<br><sub>💡 v5.x 架构移除历史冗余组件，引入自定义错误大幅降低部署与运行开销，全面覆盖 ERC20/ERC721/ERC1155/ERC4626 金库、AccessManager 细粒度权限、Go…</sub> | `forge install OpenZeppelin/openzeppelin-contracts` |
| 2 | [**Hardhat**](https://github.com/NomicFoundation/hardhat) | 核心工程开发框架 | `Framework` | 必看核心 | ⭐ 8.53k<br><sub>2026-12-29</sub> | 极具扩展性的企业级以太坊全栈开发环境，在 Hardhat 3 架构重塑后兼具近乎原生的 Rust 执行性能与丰富的 TypeScript/Viem/Ethers 全栈前后端协同测试能力。<br><sub>💡 Hardhat 3 采用 Rust 驱动的高性能执行层（EDR），将原生 Solidity 测试提升为一等公民，同时支持 OP Stack 等多链并发仿真、Hardhat Ignition…</sub> | `npm install --save-dev hardhat && npx hardhat init` |
| 3 | [**Solady**](https://github.com/Vectorized/solady) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 必看核心 | ⭐ 3.40k<br><sub>2026-12-25</sub> | 当代 EVM 生态最具影响力的极致 Gas 优化 Solidity 代码库，通过高度精炼且经严格审计的内联汇编（Yul）为高频交互协议提供性能极限级底层组件。<br><sub>💡 涵盖极致优化的 ERC20/ERC721/ERC4626、`SafeTransferLib`、`LibClone`（最小代理确定性部署）、`MerkleProofLib`、`Signatu…</sub> | `forge install vectorized/solady` |
| 4 | [**Forge Standard Library (forge-std)**](https://github.com/foundry-rs/forge-std) | 核心工程开发框架 | `GitHub Repo` | 必看核心 | ⭐ 1.07k<br><sub>2026-12-21</sub> | Foundry 官方标准测试与脚本基础库，为智能合约工程师提供 `Test.sol`、`Script.sol` 与丰富的虚拟机状态操控接口，是所有 Foundry 工程的必备底层依赖。<br><sub>💡 封装完整的 EVM 作弊码（`vm.prank`、`vm.deal`、`vm.expectRevert`、`vm.createSelectFork` 等）、结构化断言工具、`console…</sub> | `forge install foundry-rs/forge-std` |
| 5 | [**Foundry Book (官方权威工程指南)**](https://getfoundry.sh) | 核心工程开发框架 | `Guide` | 必看核心 | —<br><sub>持续同步更新 (2026)</sub> | Foundry 官方维护的全景式工程文档与架构指南，详尽拆解从基础项目配置到高级防御级模糊测试与多链自动化部署的完整知识体系。<br><sub>💡 系统涵盖 `foundry.toml` 多配置档案、主网状态分叉缓存策略、Handler 驱动的不变量测试模式、差异测试（FFI）、火焰图 Gas 优化剖析以及多链验证部署最佳实践。</sub> | `访问 https://getfoundry.sh 查阅各子工具 CLI 手册与架构指南` |
| 6 | [**Solmate**](https://github.com/transmissions11/solmate) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 4.29k<br><sub>2025-07-21</sub> | 现代观点鲜明、轻量高效的智能合约基础构建块先驱库，奠定了简洁主义 Gas 优化合约设计美学，至今仍被大量主流蓝筹 DeFi 协议继承与引用。<br><sub>💡 以极简可读的源码开创了 EIP-2612 内置 ERC20、`Auth` 权限模型、`Owned`、`ReentrancyGuard` 与 `FixedPointMathLib` 工程范式…</sub> | `forge install transmissions11/solmate` |
| 7 | [**OpenZeppelin Contracts Upgradeable**](https://github.com/OpenZeppelin/openzeppelin-contracts-upgradeable) | 标准安全与可升级合约库 | `GitHub Repo` | 强烈推荐 | ⭐ 1.18k<br><sub>2026-12-25</sub> | 与 OpenZeppelin 标准库严格同步的代理可升级变体合约库，专为 UUPS、Transparent 与 Beacon 代理架构提供初始化保护与存储布局隔离保障。<br><sub>💡 以 `initializer` / `reinitializer` 修饰符替代构造函数，并在 v5 中全面落地 ERC-7201 命名空间存储布局（Namespaced Storage L…</sub> | `forge install OpenZeppelin/openzeppelin-contracts-upgradeable` |
| 8 | [**PRBMath**](https://github.com/PaulRBerg/prb-math) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 1.01k<br><sub>2026-12-23</sub> | 专为 AMM 做市算法、利率曲线与衍生品定价设计的高精度 18 位小数定点数（有符号 `SD59x18` 与无符号 `UD60x18`）Solidity 数学运算标准库。<br><sub>💡 基于 Solidity 用户自定义值类型（User-Defined Value Types）构建编译期类型安全算术，原生支持全精度 `mulDiv`、对数、指数、幂运算与平方根，兼顾防溢出…</sub> | `forge install PaulRBerg/prb-math` |
| 9 | [**Permit2**](https://github.com/Uniswap/permit2) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 强烈推荐 | ⭐ 960<br><sub>2026-12-07</sub> | 由 Uniswap 开源的下一代跨协议统一代币授权与基于签名转账（SignatureTransfer / AllowanceTransfer）标准合约，大幅降低用户重复 Approve 的 Gas 成本与无限授权敞口风险。<br><sub>💡 支持任意传统 ERC20 代币获得免交易签名授权、带过期时间的细粒度额度分配、批量代币划转以及防重放的无序 Nonce 管理机制。</sub> | `forge install Uniswap/permit2` |
| 10 | [**PaulRBerg Foundry Template**](https://github.com/PaulRBerg/foundry-template) | 分叉测试、属性模糊测试与工程脚手架 | `GitHub Repo` | 强烈推荐 | ⭐ 643<br><sub>2026-12-24</sub> | 社区星标与采用率极高的企业级 Foundry 智能合约工程脚手架模板，凝聚了顶级 DeFi 协议团队的目录组织规范、测试分层与 CI/CD 质量门禁实践。<br><sub>💡 开箱即用集成 Soldeer 依赖管理、`forge-std`、Solhint 静态检查、Forge 格式化规范、多链确定性部署脚本架构以及自动化 GitHub Actions CI 测试…</sub> | `forge init --template PaulRBerg/foundry-template my-protocol` |
| 11 | [**OpenZeppelin Foundry Upgrades**](https://github.com/OpenZeppelin/openzeppelin-foundry-upgrades) | 标准安全与可升级合约库 | `Security Tool` | 强烈推荐 | ⭐ 260<br><sub>2026-11-04</sub> | OpenZeppelin 官方推出的 Foundry 代理合约生命周期安全管理插件，在 Forge 测试与部署脚本中直接嵌入编译期与升级期存储布局安全审计门禁。<br><sub>💡 提供 `Upgrades.deployUUPSProxy`、`Upgrades.upgradeProxy` 与 `Upgrades.validateUpgrade` 等原生 Solidit…</sub> | `forge install OpenZeppelin/openzeppelin-foundry-upgrades` |
| 12 | [**OpenZeppelin Contracts Wizard**](https://wizard.openzeppelin.com/) | 标准安全与可升级合约库 | `Platform` | 强烈推荐 | —<br><sub>在线服务持续更新 (2026)</sub> | OpenZeppelin 官方交互式智能合约代码生成工作台，帮助架构师在数秒内零差错组装符合多重继承线性化规则与安全最佳实践的标准合约骨架。<br><sub>💡 支持 Solidity 与多生态合约可视化勾选功能（铸造、销毁、暂停、角色权限、投票快照、UUPS/Transparent 升级），实时渲染符合最新安全规范的源码并支持一键导出预置 Fou…</sub> | `浏览器访问 https://wizard.openzeppelin.com/ 交互式配置并导出 Foundry 工程包` |
| 13 | [**Soldeer**](https://github.com/mario-eth/soldeer) | 分叉测试、属性模糊测试与工程脚手架 | `GitHub Repo` | 前沿追踪 | ⭐ 394<br><sub>2026-12-23</sub> | 由 Rust 编写并原生集成至 Foundry 工具链的现代 Solidity 专用包管理器，旨在彻底取代笨重易碎的 Git Submodules 与冗余的 Node.js `node_modules` 依赖管理模式。<br><sub>💡 通过 `foundry.toml` 中的 `[dependencies]` 声明精确语义化版本与校验哈希，支持从官方中央仓库或任意 Git 源拉取代码并自动维护 `remappings`，…</sub> | `forge soldeer install @openzeppelin-contracts~5.2.0` |
| 14 | [**Bulloak**](https://github.com/alexfertel/bulloak) | 分叉测试、属性模糊测试与工程脚手架 | `Security Tool` | 前沿追踪 | ⭐ 350<br><sub>2026-03-14</sub> | 基于分支树技术（Branching Tree Technique, BTT）的 Foundry 测试代码自动生成与规范一致性校验器，推动智能合约从“随意补测”走向“形式化分支规范先行”。<br><sub>💡 解析人类可读的 ASCII `.tree` 状态分支文件，一键脚手架生成带有对应修饰符（Modifiers）与测试桩函数的 `.t.sol` 文件，并支持 `bulloak check`…</sub> | `cargo install bulloak && bulloak scaffold test/*.tree -w` |
| 15 | [**Chimera**](https://github.com/Recon-Fuzz/chimera) | 分叉测试、属性模糊测试与工程脚手架 | `Security Tool` | 前沿追踪 | ⭐ 165<br><sub>2026-04-24</sub> | 解决智能合约模糊测试工具碎片化痛点的跨引擎属性测试兼容层框架，实现“编写一次有状态不变量套件，无缝调度多款顶级 Fuzzer 交叉验证”。<br><sub>💡 统一抽象 VM 作弊码与断言接口，使同一套 Handler 状态机与属性不变量测试代码无需改写即可并发运行于 Foundry Invariant、Echidna、Medusa 及符号执行器…</sub> | `forge install Recon-Fuzz/chimera` |
| 16 | [**OpenZeppelin Community Contracts**](https://github.com/OpenZeppelin/openzeppelin-community-contracts) | 标准安全与可升级合约库 | `GitHub Repo` | 前沿追踪 | ⭐ 96<br><sub>2026-12-17</sub> | 由 OpenZeppelin 官方团队与核心社区共同维护的前沿实验性智能合约扩展仓库，为快速演进的新兴 EIP 标准提供高质量参考实现与孵化空间。<br><sub>💡 收录尚未完全冻结 EIP 规范的前沿标准实现，如新型模块化智能账户执行器、跨链桥接适配器、高级会话密钥控制与社区共创协议原语。</sub> | `forge install OpenZeppelin/openzeppelin-community-contracts` |
| 17 | [**Awesome Foundry**](https://github.com/crisgarner/awesome-foundry) | 分叉测试、属性模糊测试与工程脚手架 | `Awesome List` | 进阶扩展 | ⭐ 1.18k<br><sub>2024-10-17</sub> | 社区持续维护的 Foundry 生态全景精选导航清单，系统汇总了围绕 Forge、Cast、Anvil 构建的实用第三方库、调试插件、模板与实战教程。<br><sub>💡 结构化索引 Foundry 生态下的测试辅助库、部署编排工具、静态分析集成、编辑器插件、主网安全复盘靶场以及顶级开源协议仓库范例。</sub> | `访问 GitHub 仓库检索细分领域 Foundry 插件与实战工程范例` |
| 18 | [**Ape Framework**](https://github.com/ApeWorX/ape) | 核心工程开发框架 | `Framework` | 进阶扩展 | ⭐ 1.06k<br><sub>2026-12-26</sub> | 面向 Python 开发者、数据科学家与协议运维团队的模块化 Web3 合约开发、多签自动化运维与主网分叉测试框架。<br><sub>💡 高度模块化插件架构，支持通过 `ape-foundry`（无缝调用 Anvil）、`ape-vyper`、`ape-safe` 等插件联动多签治理、链上量化回测与 Python 数据科学生…</sub> | `pip install eth-ape && ape plugins install foundry vyper` |
| 19 | [**Snekmate**](https://github.com/pcaversaccio/snekmate) | 极致 Gas 优化与 DeFi 基础组件 | `GitHub Repo` | 进阶扩展 | ⭐ 607<br><sub>2026-12-28</sub> | 面向 Vyper 智能合约语言的模块化、经深度安全打磨与 Gas 优化的标准合约库，堪称 Vyper 生态中的“OpenZeppelin + Solady”，并原生兼容 Foundry 测试工作流。<br><sub>💡 全面适配现代 Vyper 编译器模块系统，提供高性能 ERC 标准实现、EIP-712 签名校验与数学工具，并完整配备基于 Foundry 的 `VyperDeployer` 混合测试管线。</sub> | `pip install snekmate 或 forge install pcaversaccio/snekmate` |
| 20 | [**Wake**](https://github.com/Ackee-Blockchain/wake) | 核心工程开发框架 | `Security Tool` | 进阶扩展 | ⭐ 377<br><sub>2026-11-05</sub> | 由知名安全审计机构 Ackee Blockchain 打造的 Python 驱动型 Solidity 开发、属性测试与静态安全审计框架，深受白帽审计员与偏好 Python 状态建模团队青睐。<br><sub>💡 提供基于 `pytest` 的高吞吐差异模糊测试能力、内置静态安全漏洞检测器、调用图/继承图可视化生成器以及配套的 VS Code 语言服务器（Tools for Solidity）。</sub> | `pip install eth-wake && wake init pytypes` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] Foundry 原生包管理器 Soldeer 对传统 Git Submodules 的全面替代及去中心化合约注册表标准化
- [ ] Hardhat 3 Rust 执行引擎 (EDR) 与 Foundry 之间 Solidity 测试套件双向兼容生态与多链 L2 并发状态仿真演进
- [ ] OpenZeppelin Contracts 面向 ERC-7579 模块化账户抽象、ERC-7683 跨链意图标准及 EIP-7702 账户委托机制的标准库扩展
- [ ] Solady 等内联汇编优化库对瞬态存储 (EIP-1153 Transient Storage) 与 EVM 对象格式 (EOF) 的原生底层适配
- [ ] 基于 Chimera 与 Forge Invariant 的统一属性测试层与符号执行工具 (Halmos / Kontrol) 的零配置 CI 融合
- [ ] AI 辅助分支树规范 (BTT .tree) 自动推导、差异模糊测试 (Differential Fuzzing) 与代理合约存储碰撞持续监控管线

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
