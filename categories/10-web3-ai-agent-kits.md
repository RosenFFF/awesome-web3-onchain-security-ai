# 10. 链上 AI Agent 开发套件、钱包权限隔离与 Web3 MCP

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=web3-ai-agent-kits) · [📥 待补充留空区](../BACKLOG.md)

> 聚焦合规安全的链上 AI Agent 核心执行套件、智能账户权限隔离（Safe 多签、ERC-7579 Session Keys 与 TEE 策略引擎）、x402 机器原生微支付、ERC-8004 去中心化智能体信任标准以及多链 Web3 MCP Servers 基础设施。

**本专题统计**：收录 **21** 条精选资源 ｜ GitHub 累计 **27,044** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 1. 范式演进：从“裸私钥托管”到“可验证策略自治”
早期链上 AI Agent 往往将 EOA 私钥直接注入运行时环境变量，一旦遭遇提示词注入（Prompt Injection）、上下文投毒或模型幻觉，极易导致资金被瞬间清空。现代 Web3 Agent 架构已全面转向**“意图推理与签名权限解耦”**的三层纵深防御范式：上层由框架无关的工具包（如 **Coinbase AgentKit**、**GOAT SDK**、**Solana Agent Kit**）负责协议编排；中层通过 **Model Context Protocol (MCP)** 标准化链上状态读取与交易构建；底层则依托智能账户模块与可信执行环境实现密码学级别的权限隔离。

### 2. 钱包权限隔离与最小特权护栏
合规安全的生产级 Agent 钱包主要沿两条技术路线收敛：
- **模块化账户抽象（ERC-4337 & ERC-7579）**：借助 **Safe** 多签架构、**Safe7579** 适配器与 **Smart Sessions**（或 **ZeroDev Kernel**），金库所有者无需交出主控权，即可向 Agent 签发绑定链上验证策略的临时 **Session Keys**，在合约层强制约束单笔/日累计支出上限、目标合约白名单、函数选择器（Function Selector）及过期时间，高风险操作则降级为 `Safe Agent Skills` 提案交由人工多签审批。
- **硬件安全飞地与可编程密钥（TEE / MPC）**：以 **Lit Protocol Vincent**、**Turnkey** 与 **Privy Server Wallets** 为代表，将“默认拒绝（Deny-by-Default）”的交易策略引擎运行于安全飞地或门限密钥网络中，确保私钥永不暴露于 Agent 内存，即使大模型推理失控也无法突破签名策略边界。

### 3. 机器原生微支付（x402）与去中心化信任（ERC-8004）
当 Agent 从单一工具调用迈向跨组织机器经济（M2M Economy）时，**x402 协议**激活了 HTTP `402 Payment Required` 状态码，使 Agent 在调用外部 API、算力或付费 MCP Server 时能按次自动完成毫秒级稳定币（如 USDC）微支付，消除人工开户与预充值摩擦。与此同时，**ERC-8004（Trustless Agents）** 通过链上身份（Identity）、声誉（Reputation）与验证（Validation，支持 TEE 证明与 zkML）三大注册表，与 **Web3 MCP Servers** 协同构建了可发现、可审计、最小权限授权的链上智能体基础设施闭环。

## ⚡ 实操落地路线

1. 步骤 1：选定执行套件与标准化接入层 — 根据目标生态选用 Coinbase AgentKit、GOAT SDK 或 Solana Agent Kit，并通过只读优先的 Web3 MCP Servers（如 EVM/Base/Solana MCP）向大模型暴露链上查询与交易构建接口。
2. 步骤 2：架构钱包权限隔离护栏 — 严禁在 Agent 进程直接挂载主资金池裸私钥；采用 Safe + Safe7579 + Smart Sessions（链上合约级限额）或 Turnkey / Lit Vincent / Privy（TEE 策略引擎）签发遵循“默认拒绝”原则的受限 Session Key。
3. 步骤 3：配置细粒度交易风控与人机协同 — 明确限定允许交互的合约地址白名单、ABI 函数选择器、单笔/日累计代币限额与会话有效期；对超额或高危治理操作统一路由至 Safe 多签提案队列由人工复核放行。
4. 步骤 4：集成 x402 微支付与 ERC-8004 链上身份 — 为智能体接入 x402 客户端拦截器以支持按需自动支付外部付费 API/MCP 资源（严格绑定微支付单次上限），并在 ERC-8004 注册表登记可验证的 Agent 元数据与服务端点。
5. 步骤 5：预执行仿真与持续审计监控 — 在测试网及主网小额灰度环境中接入交易预执行仿真（Transaction Simulation）与异常告警，持续审计链上回执、滑点保护及提示词注入防御有效性。

## 🗺️ 领域生态图谱

```mermaid
flowchart TD
    LLM["AI Agent 推理与编排层 (Claude / Cursor / elizaOS)"] --> MCP["标准化上下文与工具层: Web3 MCP Servers"]
    LLM --> Kits["多链执行套件: Coinbase AgentKit / GOAT / Solana Agent Kit"]
    MCP --> Pay["机器微支付网关: HTTP 402 / x402 Protocol"]
    MCP --> Trust["跨组织信任与发现: ERC-8004 Identity & Reputation"]
    Kits --> Guard["权限隔离与策略护栏层 (Deny-by-Default)"]
    Pay --> Guard
    Guard --> AA["模块化智能账户: Safe + ERC-7579 Smart Sessions / ZeroDev"]
    Guard --> TEE["TEE 与可编程密钥引擎: Lit Vincent / Turnkey / Privy"]
    AA --> Chain["多链结算与合约执行 (Ethereum / Base / Solana / L2s)"]
    TEE --> Chain
    Trust --> Chain
```

## 📚 精选索引表（共 21 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Solana Agent Kit**](https://github.com/sendaifun/solana-agent-kit) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.80k<br><sub>2026-05-14</sub> | SendAI 专为 Solana 生态打造的开源 AI Agent 执行工具包，内置 60 余项原生链上操作，支持智能体安全对接 SPL 代币、DEX 路由、借贷协议与链上状态查询。<br><sub>💡 深度集成 Jupiter 聚合交易、Metaplex NFT 铸造、Pyth 预言机报价、Raydium 流动性管理及嵌入式钱包适配，是 Solana 生态连接 LLM 与链上指令的事实标…</sub> | `npm install solana-agent-kit` |
| 2 | [**Coinbase AgentKit**](https://github.com/coinbase/agentkit) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.38k<br><sub>2026-12-07</sub> | Coinbase 推出的开源链上 AI Agent 开发套件，为智能体赋予加密钱包托管、代币转账、合约部署、DeFi 交互及链上身份管理等标准化行动能力。<br><sub>💡 模型与框架无关（原生适配 LangChain、Vercel AI SDK、MCP 等），钱包架构解耦，支持 CDP Server Wallets、Smart Wallets 及 x402…</sub> | `npm install @coinbase/agentkit / pip install coinbase-agentkit` |
| 3 | [**GOAT SDK (Great Onchain Agent Toolkit)**](https://github.com/goat-sdk/goat) | 链上 AI Agent 核心执行框架 | `Framework` | 必看核心 | ⭐ 1.02k<br><sub>2026-07-02</sub> | 面向多链生态（EVM、Solana、 Starknet 等）的模块化开源链上 Agent 工具库，可将主流 DeFi 协议、稳定币支付与智能合约操作映射为大模型可调用的标准化函数。<br><sub>💡 采用插件化架构覆盖 Uniswap、Aave、Jupiter、Polymarket 等超过 200 种链上工具，一套工具定义即可无缝复用于 LangChain、Vercel AI SDK、…</sub> | `npm install @goat-sdk/core / pip install goat-sdk` |
| 4 | [**EVM MCP Server**](https://github.com/mcpdotdirect/evm-mcp-server) | Web3 MCP Servers 与生态索引 | `MCP Server` | 必看核心 | ⭐ 380<br><sub>2026-12-29</sub> | 基于 viem 构建的通用多链 EVM Model Context Protocol 服务器，为大模型和 IDE 智能体提供统一、轻量级的以太坊虚拟机生态读写接口。<br><sub>💡 覆盖 30+ 主流 EVM 兼容网络（Ethereum、Arbitrum、Optimism、Base、Polygon 等），支持 ENS 域名解析、ERC-20/ERC-721/ERC-1…</sub> | `npx -y @mcpdotdirect/evm-mcp-server` |
| 5 | [**Safe{Core} SDK**](https://github.com/safe-global/safe-core-sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 必看核心 | ⭐ 331<br><sub>2026-12-23</sub> | Safe（原 Gnosis Safe）官方模块化智能账户开发套件，允许开发者以编程方式部署多签智能合约钱包、配置签名阈值与护栏模块，并构建人机协同审批工作流。<br><sub>💡 包含 Protocol Kit、API Kit 等核心模块，支持多签阈值审批、自定义 Guard 交易前后置校验钩子与 Allowance Module 限额支出控制，是机构级 Agent…</sub> | `npm install @safe-global/protocol-kit @safe-global/api-kit` |
| 6 | [**x402 Protocol (HTTP 402 Micropayments)**](https://github.com/coinbase/x402) | 链上机器信任与微支付协议 | `GitHub Repo` | 必看核心 | ⭐ 192<br><sub>2026-12-28</sub> | 激活标准 HTTP 402（Payment Required）状态码的开放互联网原生加密微支付协议，使 API 网关、数据服务与 MCP Server 能够直接向 AI Agent 按调用实时收取稳定币费用。<br><sub>💡 无需注册账号、OAuth 或 API Key，AI Agent 可在 HTTP 请求往返中按次完成毫秒级链上微支付（支持 Base USDC 等资产），包含 TypeScript/Go 客…</sub> | `npm install x402 x402-express x402-axios` |
| 7 | [**ERC-7579 Smart Sessions**](https://github.com/erc7579/smartsessions) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 必看核心 | ⭐ 61<br><sub>2025-10-15</sub> | 基于 ERC-7579 模块化智能账户标准构建的链上会话密钥（Session Keys）与细粒度权限策略合约实现，由 Rhinestone 与 Biconomy 联合推进。<br><sub>💡 支持在智能合约层对单次或批量 UserOperation 进行参数级验证（目标地址白名单、ERC-20 额度上限、价值限额、时间窗口），从根源阻断 Agent 越权转账。</sub> | `forge install erc7579/smartsessions` |
| 8 | [**elizaOS**](https://github.com/elizaOS/eliza) | 链上 AI Agent 核心执行框架 | `Framework` | 强烈推荐 | ⭐ 20.0k<br><sub>2026-12-26</sub> | 高人气开源多智能体操作系统与 TypeScript 框架，广泛用于构建兼具跨平台社交互动能力与多链自主交易/治理能力的持久化 Web3 智能体。<br><sub>💡 具备完整的记忆管理（RAG）、多角色并发运行时、社交渠道连接器（Discord、X、Telegram）以及涵盖 EVM、Solana、TEE 验证的庞大 Web3 插件仓库。</sub> | `git clone https://github.com/elizaOS/eliza && bun install` |
| 9 | [**Base MCP Server**](https://github.com/base/base-mcp-legacy) | Web3 MCP Servers 与生态索引 | `MCP Server` | 强烈推荐 | ⭐ 352<br><sub>2026-05-13</sub> | 专为 Base 二层网络生态构建的官方 Model Context Protocol 服务器，使 Claude Desktop、Cursor 等 AI 客户端能够直接读取 Base 链上状态并辅助执行链上操作。<br><sub>💡 无缝接入 Coinbase Developer Platform 与 Base 主网/测试网，支持余额检索、合约调用、Onramp 购币链接生成及 x402 付费端点交互。</sub> | `npx -y @base-org/mcp / 配置于 claude_desktop_config.json` |
| 10 | [**Solana MCP Server**](https://github.com/sendaifun/solana-mcp) | Web3 MCP Servers 与生态索引 | `MCP Server` | 强烈推荐 | ⭐ 168<br><sub>2025-05-20</sub> | 由 SendAI 维护的 Solana 生态 MCP 服务器，通过标准化模型上下文协议将 Claude、Cursor 等 AI 宿主无缝连接至 Solana RPC 与主流 DeFi 协议。<br><sub>💡 将 Solana Agent Kit 的核心协议交互能力封装为标准 MCP Tools，支持自然语言查询账户资产、模拟交易、兑换代币与获取链上行情。</sub> | `npx -y solana-mcp` |
| 11 | [**ZeroDev SDK (Kernel & Permissions)**](https://github.com/zerodevapp/sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 强烈推荐 | ⭐ 57<br><sub>2026-12-01</sub> | 基于高 Gas 效率智能账户 Kernel 的账户抽象核心 SDK，提供成熟的权限插件系统、Gas 代付（Paymaster）及会话密钥序列化委托方案。<br><sub>💡 其模块化 Permissions 体系允许用户将受 CallPolicy、RateLimitPolicy、GasPolicy 严格约束的子密钥委托给后台 AI Agent 自动执行定投、调…</sub> | `npm install @zerodev/sdk @zerodev/permissions` |
| 12 | [**Safe7579 Adapter**](https://github.com/rhinestonewtf/safe7579) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 强烈推荐 | ⭐ 55<br><sub>2026-12-03</sub> | 由 Safe 与 Rhinestone 联合开发的官方桥接适配器，将传统 Safe 智能账户升级为完全兼容 ERC-7579 标准的模块化账户，从而直接挂载 Smart Sessions 限额策略。<br><sub>💡 经过专业安全审计，让存量与新建的 Safe 多签金库无需迁移资产架构即可无缝接入 ERC-7579 验证器、执行器与防盗 Hook 模块。</sub> | `forge install rhinestonewtf/safe7579 / 通过 Rhinestone SDK 启用` |
| 13 | [**Lit Protocol Vincent**](https://github.com/LIT-Protocol/Vincent) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 强烈推荐 | ⭐ 34<br><sub>2026-01-31</sub> | Lit Protocol 推出的新一代用户主权 Agent 钱包与委托执行框架（原 Lit Agent Wallet 演进版），利用可编程密钥对（PKPs）与 TEE 环境中的 Lit Actions 强制执行跨链签名策略。<br><sub>💡 私钥分片存储于去中心化门限密码学与 TEE 节点网络中，签名仅在不可篡改的链上注册策略校验通过后才可触发，有效抵御 Agent 服务器入侵与提示词劫持。</sub> | `参考仓库文档安装 @lit-protocol/vincent-sdk 配置 Agent 授权能力` |
| 14 | [**Rhinestone SDK**](https://github.com/rhinestonewtf/sdk) | 智能账户、多签与钱包权限隔离护栏 | `GitHub Repo` | 强烈推荐 | ⭐ 14<br><sub>2026-12-18</sub> | 面向模块化智能钱包与链抽象的 TypeScript 开发套件，简化了开发者为 AI Agent 签发受限 Session Keys、配置自动化守卫模块与跨链意图结算的工程复杂度。<br><sub>💡 开箱即用支持 Smart Sessions 会话授权、Passkeys 认证、跨链资产意图执行以及多账户实现（Safe、Kernel、Nexus）的统一权限编排。</sub> | `npm install @rhinestone/sdk` |
| 15 | [**Safe Agent Skills**](https://github.com/safe-global/safe-agent-skills) | 智能账户、多签与钱包权限隔离护栏 | `Agent Skill` | 强烈推荐 | ⭐ 2<br><sub>2026-12-28</sub> | Safe 官方提供的智能体技能集，使编码助手与自主 Agent 能够安全查询多签金库状态、解析队列交易并通过 Safe API 发起非托管的交易提案。<br><sub>💡 严格遵循职责分离原则，允许 AI Agent 仅拥有读取账户与提交待签提案（Propose Transaction）的权限，由人类所有者或其他验证节点完成最终多签放行。</sub> | `通过 Agent Skills 规范加载仓库技能定义并接入 Safe Transaction Service API` |
| 16 | [**Privy Server & Agentic Wallets**](https://docs.privy.io) | 智能账户、多签与钱包权限隔离护栏 | `Platform` | 强烈推荐 | —<br><sub>2024-2026 生产商用</sub> | 面向自主智能体与后端自动化场景的可编程钱包平台，提供低延迟的受限服务端钱包（Server Wallets）与用户委托签名机制。<br><sub>💡 支持基于原生代币/ERC-20 金额上限、合约方法白名单、时间窗口及多密钥仲裁（Key Quorums）的服务端策略管控，同时提供官方远程文档 MCP 辅助集成。</sub> | `npm install @privy-io/server-auth / 查阅 https://docs.privy.io 策略配置指南` |
| 17 | [**ERC-8004: Trustless Agents Contracts**](https://github.com/erc-8004/erc-8004-contracts) | 链上机器信任与微支付协议 | `GitHub Repo` | 前沿追踪 | ⭐ 247<br><sub>2026-08-15</sub> | 以太坊“无信任智能体（Trustless Agents）”标准（ERC-8004）的核心注册表智能合约与规范仓库，为跨平台的 A2A / MCP 智能体协作提供链上发现与可验证履约信任层。<br><sub>💡 定义基于 ERC-721 的智能体身份注册表（Identity）、跨组织可移植声誉注册表（Reputation）以及支持质押重执行、TEE 证明与 zkML 的独立验证注册表（Valida…</sub> | `git clone https://github.com/erc-8004/erc-8004-contracts && forge bui…` |
| 18 | [**Awesome Web3 MCP Servers (DeMCP)**](https://github.com/demcp/awesome-web3-mcp-servers) | Web3 MCP Servers 与生态索引 | `Awesome List` | 进阶扩展 | ⭐ 618<br><sub>2025-05-22</sub> | 系统化收录 Web3 与区块链领域开源 MCP Servers 的精选目录，涵盖多链节点查询、DEX 交互、合约分析、跨链桥与市场数据服务。<br><sub>💡 按底层公链 RPC、DeFi 交易聚合、链上安全审计、预言机行情与文档检索分类整理，方便架构师快速甄选经过社区验证的合规 Web3 MCP 组件。</sub> | `在线查阅仓库目录并按各子项目说明配置 MCP Client` |
| 19 | [**Autonolas Open Autonomy**](https://github.com/valory-xyz/open-autonomy) | 链上 AI Agent 核心执行框架 | `Framework` | 进阶扩展 | ⭐ 135<br><sub>2026-11-18</sub> | 用于构建、验证和运行去中心化多智能体自主经济服务（Autonomous Economic Services）的开源框架，利用状态机共识与链上注册表保障服务高可用与容错。<br><sub>💡 通过多个独立运行的 Agent 实例结合链下共识与链上多签（Safe）结算，消除单点大模型推理故障与中心化托管风险。</sub> | `pip install open-autonomy` |
| 20 | [**Turnkey TypeScript SDK & Policy Engine**](https://github.com/tkhq/sdk) | 智能账户、多签与钱包权限隔离护栏 | `Security Tool` | 进阶扩展 | ⭐ 105<br><sub>2026-12-28</sub> | 依托硬件安全飞地（AWS Nitro Enclaves）的非托管密钥与签名基础设施 SDK，支持在底层密码学边界内为 AI Agent 配置不可绕过的交易白名单与限额规则。<br><sub>💡 采用“默认拒绝（Deny-by-Default）”硬件飞地策略引擎，支持对 EVM ABI 解码参数与 Solana 指令级负载进行细粒度风控校验，并提供多方 Quorum 策略变更保护。</sub> | `npm install @turnkey/sdk-server @turnkey/viem` |
| 21 | [**Rig Onchain Kit**](https://github.com/0xPlaygrounds/rig-onchain-kit) | 链上 AI Agent 核心执行框架 | `Framework` | 进阶扩展 | ⭐ 76<br><sub>2025-02-27</sub> | 基于 Rust 语言模块化 LLM 框架 Rig 扩展的链上执行套件，为 Solana 与 EVM 网络提供低延迟、强类型校验的区块链交互原语。<br><sub>💡 依托 Rust 内存安全与高并发特性，支持多租户线程安全的智能体交易签名与高频链上数据流处理，适合对性能与安全性要求严苛的生产后端。</sub> | `cargo add rig-onchain-kit` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] ERC-7715 与智能账户跨应用细粒度权限委托（Permission Requests）在主流钱包与 Agent 运行时的原生普及
- [ ] x402 协议与付费 MCP Server 网关深度融合，实现按 Token 或按 Tool Call 实时结算的机器对机器（M2M）API 经济
- [ ] ERC-8004 身份、声誉及验证注册表结合 zkML 与 TEE 远程证明，缓解开放智能体网络中的女巫评价与履约欺诈
- [ ] 基于 Safe + ERC-7579 Smart Sessions 的机构级 DeFi 金库自动化策略护栏与形式化权限验证工具链
- [ ] 针对链上 AI Agent 提示词注入（Prompt Injection）与恶意合约诱导签名的预执行交易仿真（Transaction Simulation）拦截网关
- [ ] 跨 EVM 与非 EVM（如 Solana、Starknet）统一意图与多链会话密钥（Chain-Abstracted Session Keys）标准演进

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
