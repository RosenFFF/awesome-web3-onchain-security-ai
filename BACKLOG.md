# 📥 未来更新留空区与定时发现池 — Awesome Web3 On-Chain Analytics, Smart Contract AI Auditing & DeFi

[← 返回 README](README.md) · [📋 全量索引表](INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/)

> 最后同步时间：`2026-12-29`。本文件用于集中管理后续新增条目、各方向追踪清单以及每周 GitHub Actions 自动发现的新项目候选。

## 1. 顶层预留主题槽位（Reserved Slots）

| 槽位 ID | 目标分类 | 预留扩展方向 | 当前状态 | 说明 |
| :--- | :--- | :--- | :-: | :--- |
| `W3-01` | `ai-smart-contract-auditing` | Solana (Rust/Anchor) 与 Move 语言智能合约 AI 安全审计专项工具 | 🟡 待补充 | 扩充非 EVM 高性能公链合约审计工具链 |
| `W3-02` | `audit-contests-reports` | Solodit 高危真实审计漏洞模式（Oracle 操纵 / 精度丢失 / 重入）速查卡 | 🟡 待补充 | 持续归纳最新 DeFi 逻辑漏洞分类 |

## 2. 定时巡检自动发现候选池（Auto-Discovered Inbox）

> 🟢 当前候选池为空。每周一定时工作流（或手动运行 `scheduled-update.yml`）会自动将新发现的高星项目填充到此处与 `data/pending_inbox.json`。

## 3. 手动快速录入模板（复制到 `data/catalog.json` 对应分类后运行 `python scripts/render_docs.py`）

```json
{
  "id": "custom-01",
  "name": "待补充项目或文章名称",
  "url": "https://github.com/owner/repo",
  "github_repo": "owner/repo",
  "category_id": "onchain-analytics-platforms",
  "category_title": "链上数据分析平台、Dune SQL 查询库与协议基本面指标",
  "subcategory": "子分类名",
  "resource_type": "GitHub Repo",
  "summary": "一句话清晰说明核心价值与适用场景",
  "highlights": "关键亮点或实测指标",
  "tags": [
    "Tag1",
    "Tag2"
  ],
  "author_or_org": "作者或机构",
  "year_or_status": "2026",
  "install_or_usage": "可选安装命令或入口",
  "recommended_level": "强烈推荐"
}
```

## 4. 12 大分类细分追踪清单（Watchlist）

### 01. 链上数据分析平台、Dune SQL 查询库与协议基本面指标

- [ ] MCP 原生 Agentic 链上投研闭环：追踪 Dune MCP、DefiLlama Agent Skills 与 Open Source Observer 从自然语言转 SQL（Text-to-SQL）向多步自主假设验证、跨表异常归因的智能体工作流演进。
- [ ] 链上 GAAP 会计准则统一与机构财报整合：关注 Token Terminal 整合 Artemis 加密数据业务后，行业对代币回购销毁、质押分红、激励摊销及真实链上净现金流（Onchain Net Income）的标准化披露演进。
- [ ] 模块化区块链与跨 Rollup 经济账本核算：追踪 L2BEAT 与 growthepie 对 Blob 动态 DA 成本、共享排序器收益分配、应用链（Appchain）及跨链意图结算（Intents/Solvers）的净毛利率度量方法。
- [ ] 亚秒级实时流式索引与离线 OLAP 数仓融合：关注 Dune Sim APIs / Sim IDX 等新一代低延迟实时索引层与传统分析型 SQL 数仓的架构融合，填补实时风控交易与离线基本面研究之间的时延鸿沟。
- [ ] 真实经济价值（REV）与反女巫留存过滤算法：追踪各大分析平台如何利用图聚类与行为指纹剔除空投猎人、MEV 夹子与刷量机器人噪音，提炼有机用户留存率与单用户真实经济贡献。
- [ ] 链下研发投入与链上价值捕获的全域归因：关注以 Open Source Observer 为代表的跨界数据平台如何打通 GitHub 代码演进、开源依赖图谱与链上协议费用增量的定量因果评估。

### 02. 高性能区块链索引器、Subgraph 与链上数据 ETL 引擎

- [ ] 执行客户端内嵌索引扩展（如 Reth Execution Extensions / ExEx）：直接在节点执行层内存进程内运行自定义 Rust 索引与 ETL 逻辑，彻底消除 JSON-RPC 进程间通信与序列化开销。
- [ ] 高吞吐并行 EVM 与超短区块时间（Monad、MegaETH 毫秒级出块）带来的实时流式状态同步、乐观预确认（Pre-confirmations）与极高频 Reorg 回滚架构演进。
- [ ] 可验证索引与零知识协处理器（ZK Coprocessors & Verifiable Indexing）：为离线 ETL 与 Subgraph 查询结果附加零知识有效性证明或密码学承诺，实现无需信任的跨链历史状态读取。
- [ ] 列式数据湖与边缘高速传输协议普及（Apache Arrow / Parquet / Iceberg + Cap'n Proto）：替代传统文本态 JSON-RPC 成为海量链上历史回填、量化特征工程与机器学习训练的标准数据底座。
- [ ] AI Agent 原生链上语义层与 MCP 标准化（如 Subgraph MCP、自然语言转 SQL/GraphQL）：将实时解码后的多链结构化指标直接注入大模型上下文，驱动自动化链上投研与风控智能体。
- [ ] EIP-4444（历史区块数据过期修剪）落地后的去中心化历史归档网络（Portal Network、SQD 数据湖、Firehose Flat Files）与轻量本地主权索引器协同演进。

### 03. 现代多链交互核心 SDK 与高性能节点栈 (viem/alloy/Reth)

- [ ] Reth Execution Extensions (ExEx) 与 Storage V2 在专属 Rollup 排序器、进程内实时风控及零 ETL 索引器中的大规模生产落地
- [ ] Alloy 生态对 EVM 全栈 Rust 工具链的彻底统一（含 OP Stack / Arbitrum 扩展网络类型抽象与异步 Provider 中间件标准化）
- [ ] Solana 客户端生态从 @solana/web3.js 1.x 向 @solana/kit + Codama IDL 自动化多语言代码生成管线的全面迁移
- [ ] Firedancer 与 Frankendancer 在 Solana 主网验证节点中的占比提升及其对超低延迟 Geyser 数据消费吞吐上限的重塑
- [ ] EIP-7702 账户抽象与跨链意图（Intents）原语在 viem / Wagmi / Alloy 标准客户端 Action 层的原生内置支持
- [ ] 面向高吞吐链上分析的 JSON-RPC 替代传输层（如列式二进制流 HyperSync、Yellowstone gRPC 与重组感知边缘缓存网关 eRPC）的普及

### 04. 聪明钱地址画像、大额异动监控与链上风险识别

- [ ] AI Agent + MCP 实时链上风控协同：通过 GoPlus MCP、Whale Tracker MCP 等协议，使大模型智能体在捕获巨鲸异动瞬间自动完成合约蜜罐验毒与交易对手方背景尽调。
- [ ] 反分仓与反洗钱图神经网络（GNN）聚类：针对聪明钱高频使用临时中转钱包、隐私池与跨链意图协议拆分仓位的趋势，发展多跳时序图聚类与跨链资金流归因算法。
- [ ] EIP-7702 账户抽象下的新型授权风险审计：随着 EOA 钱包支持委托合约代码执行，传统 ERC-20 Allowance 监控正向委托字节码白名单校验与批量会话密钥回收演进。
- [ ] 基于本地轻量级 EVM/SVM 执行器的毫秒级前置交易模拟：利用 Rust revm 与 Solana 本地状态分叉，在告警推送前动态模拟“买入—区块推进—卖出”全链路以识别延时触发型动态貔貅盘。
- [ ] 链上老鼠仓簇（Insider Clusters）与捆绑交易（Bundled Launches）识别：围绕 Solana Jito Bundle 与 EVM 创世区块狙击行为，构建早期筹码集中度与同源资金分发可视化预警。
- [ ] 开放可验证标签协议（Open Attestation Labels）：利用 EAS（Ethereum Attestation Service）等链上证明标准构建去中心化、可溯源且防篡改的公共风险地址与实体标签共享网络。

### 05. 交易模拟执行 (EVM Simulation)、订单流与 MEV 研究基座

- [ ] 基于可信执行环境（TEE，如 Intel TDX/SGX）与 rbuilder/SUAVE 结合的可验证隐私区块构建与保密订单流撮合
- [ ] 基于 Reth Execution Extensions (ExEx) 节点内存直连架构的超低延迟状态同步与实时交易仿真管线
- [ ] 以太坊协议内生提议者-构建者分离（ePBS）与强制包含列表（FOCIL）对现有 mev-boost 中继供应链的重构
- [ ] 面向 AI Agent 链上自主交互的嵌入式 EVM 预执行沙盒（如 Tevm）与自动化交易前安全护栏（Pre-flight Guardrails）
- [ ] Layer-2 共享排序器（Shared Sequencers）与跨 Rollup 场景下的跨域订单流拍卖（Cross-domain OFA）及原子捆绑模拟
- [ ] 应用层内生 MEV 捕获机制（如 DEX Hooks 动态费率拍卖与应用专属排序 ASS）对传统内存池套利空间的压缩

### 06. 智能合约现代工程框架与标准安全合约库 (Foundry/OpenZeppelin)

- [ ] Foundry 原生包管理器 Soldeer 对传统 Git Submodules 的全面替代及去中心化合约注册表标准化
- [ ] Hardhat 3 Rust 执行引擎 (EDR) 与 Foundry 之间 Solidity 测试套件双向兼容生态与多链 L2 并发状态仿真演进
- [ ] OpenZeppelin Contracts 面向 ERC-7579 模块化账户抽象、ERC-7683 跨链意图标准及 EIP-7702 账户委托机制的标准库扩展
- [ ] Solady 等内联汇编优化库对瞬态存储 (EIP-1153 Transient Storage) 与 EVM 对象格式 (EOF) 的原生底层适配
- [ ] 基于 Chimera 与 Forge Invariant 的统一属性测试层与符号执行工具 (Halmos / Kontrol) 的零配置 CI 融合
- [ ] AI 辅助分支树规范 (BTT .tree) 自动推导、差异模糊测试 (Differential Fuzzing) 与代理合约存储碰撞持续监控管线

### 07. 合约静态分析、不变量模糊测试 (Invariant Fuzzing) 与形式化验证

- [ ] AI 智能体与确定性验证工具的闭环协同：通过 Slither MCP 与安全 Agent Skills 自动提取合约状态机、生成 Handler 不变量并调用 Halmos/Medusa 验证反例
- [ ] “测试即证明”统一工作流普及：基于 Chimera 等中间层消除 Foundry Fuzzing、Echidna/Medusa 与 Halmos/Kontrol 之间的语法壁垒，实现一套 Solidity 测试跨引擎复用
- [ ] 多虚拟机与非 EVM 形式化验证扩展：Certora Prover 等引擎加速向 Solana (SVM/SBF)、Stellar Soroban 及 Move 生态延伸字节码级数学证明能力
- [ ] 混合符号模糊测试（Concolic / Hybrid Fuzzing）：以 ItyFuzz 为代表，融合数据流引导、实时链上状态分叉与轻量 SMT 求解以突破复杂算术分支瓶颈
- [ ] ZK 零知识电路与预编译合约形式化验证：结合 Lean 4、KEVM 与专用算术电路约束求解器，解决 Rollup 核心验证合约与电路一致性难题
- [ ] 工具链代际更替与整合：随着 Cyfrin Aderyn 在 2026 年底归档退役，静态分析生态正加速向内置 LSP 语言服务、增量抽象解释与 AI 原生接口的一体化框架演进

### 08. AI 辅助智能合约安全审计、漏洞基准 (EVMbench) 与 Skills

- [ ] 可验证沙箱自演进审计智能体：结合 EVMbench / ScaBench 确定性 EVM 执行反馈的强化学习（RLVR）审计 Agent，实现从发现隐患到本地生成 Foundry 防御性验证测试与修复补丁的自动化闭环。
- [ ] 神经-符号形式化验证普及化：类似 PropertyGPT 与 Halmos / Certora 的深度耦合，由推理大模型自动将协议文档自然语言转化为机器可证的形式化不变量规约，大幅降低形式化验证使用门槛。
- [ ] 跨链与零知识证明（ZK）多栈审计 Skills：从 EVM/Solidity 向 Solana (Rust/Anchor)、Move (Sui/Aptos)、Starknet (Cairo) 及 ZK 电路（Circom/Halo2）扩展的多生态 MCP Server 与专业审计技能包。
- [ ] 面向 EIP-7702 / ERC-4337 与意图架构的新型语义检测：针对账户抽象、跨链意图求解器（Solvers）及复杂代理升级存储冲突的 AI 状态机建模与跨合约组合风险防御。
- [ ] CI/CD 持续增量差异化安全审查（Differential AI Review）：在每次 Git PR 提交阶段自动联动静态调用切片与专家级 Agent Skill 执行增量语义审计，将逻辑缺陷拦截在合约部署之前。
- [ ] 审计 MCP 工具链自身的安全隔离与防注入加固：防范异常待审代码仓库通过注释或变量命名对 AI 审计智能体实施间接提示词注入（Prompt Injection），推动上下文安全保护机制成为审计工作台标配。

### 09. Web3 公开审计竞赛平台、Immunefi 赏金与历史真实漏洞库

- [ ] OpenAI 与 Paradigm 联合提出的 EVMbench 智能合约安全评测基准（覆盖真实审计报告漏洞检测、补丁修复与本地沙箱验证三大维度）
- [ ] 基于 MCP 协议与多智能体协同的自动化审计辅助流水线（将 Solodit 历史漏洞模式检索、Slither/Aderyn 静态分析与 Foundry 不变量模糊测试闭环集成）
- [ ] Immunefi Attackathon 与 Cantina 超大规模限时联合主网攻防赛制演进（百万美元级奖池驱动的 L1/L2 核心基础设施深度压力审计）
- [ ] 非 EVM 生态公开审计竞赛版图扩张（Solana Rust/Anchor、Sui/Aptos Move、Starknet Cairo 与零知识证明 ZK 电路专项审计竞赛）
- [ ] 链上原生去中心化赏金金库与自动化争议仲裁协议（如 Hats Finance 与 Sherlock 审计保险赔付机制的链上可验证化）
- [ ] 协议运行期实时威胁阻断与白帽抢先救援合规框架（结合 SEAL 911 安全响应联盟与 Safe Harbor 白帽安全港法律保护协议）

### 10. 链上 AI Agent 开发套件、钱包权限隔离与 Web3 MCP

- [ ] ERC-7715 与智能账户跨应用细粒度权限委托（Permission Requests）在主流钱包与 Agent 运行时的原生普及
- [ ] x402 协议与付费 MCP Server 网关深度融合，实现按 Token 或按 Tool Call 实时结算的机器对机器（M2M）API 经济
- [ ] ERC-8004 身份、声誉及验证注册表结合 zkML 与 TEE 远程证明，缓解开放智能体网络中的女巫评价与履约欺诈
- [ ] 基于 Safe + ERC-7579 Smart Sessions 的机构级 DeFi 金库自动化策略护栏与形式化权限验证工具链
- [ ] 针对链上 AI Agent 提示词注入（Prompt Injection）与恶意合约诱导签名的预执行交易仿真（Transaction Simulation）拦截网关
- [ ] 跨 EVM 与非 EVM（如 Solana、Starknet）统一意图与多链会话密钥（Chain-Abstracted Session Keys）标准演进

### 11. 核心 DeFi 协议参考源码 (AMM / 借贷 / 预言机 / 收益金库)

- [ ] Uniswap v4 Hooks 生产级生态演进：动态抗 MEV 费率、链上限价单、JIT 流动性调控与自定义曲线审计范式
- [ ] EIP-1153 瞬态存储（Transient Storage）驱动的单例账本（Singleton）与闪电记账（Flash Accounting）跨协议普及
- [ ] “极简不可变借贷内核 + 外部无许可风险策展金库（Curated Vaults）”的模块化信贷分层架构趋势
- [ ] ERC-7540 异步代币化金库与 ERC-7575 多资产金库标准在 RWA（现实世界资产）及跨链生息协议中的落地
- [ ] 预言机可提取价值（OEV, Oracle Extractable Value）原生捕获拍卖机制与清算回流协议设计
- [ ] 亚秒级按需拉取式预言机（Pull-Oracles）在链上永续合约与高杠杆隔离市场中的置信区间动态风控模型
- [ ] 基于 Foundry / Halmos / Certora 的 ERC-4626 与核心账本形式化验证（Formal Verification）及自动化不变量测试标配化

### 12. 智能合约安全路线图、CTF 靶场 (Damn Vulnerable DeFi) 与合集

- [ ] AI 安全审计智能体与评测基准演进：持续追踪 EVMbench 及 Trail of Bits Agent Skills 在复杂多合约业务逻辑漏洞发现与自动补丁验证中的能力突破。
- [ ] 账户抽象与新型底层提案安全靶场（EIP-4337 / EIP-7702）：关注围绕智能账户委托签名、Paymaster 燃气赞助及会话密钥权限边界的新一代实战挑战。
- [ ] 异构多虚拟机安全演练生态（SVM / MoveVM / CairoVM）：从 EVM 经典靶场向 Solana、Sui/Aptos 及零知识证明电路（ZK Circuits）漏洞分类学与实战靶场延伸。
- [ ] 属性驱动模糊测试（Stateful Fuzzing）与轻量级形式化验证普及：Foundry Invariant Testing、Medusa 与符号执行工具 Halmos 在日常安全演练中的标准化集成。
- [ ] 可定制流动性钩子（如 Uniswap v4 Hooks）与意图驱动（Intents）架构审计：针对高自由度外部回调、跨链清算器（Solvers）及重质押（Restaking）协议的新型经济博弈风险模型。
- [ ] 运行时链上不变量断言（On-chain Assertions）与主动防御机制：从部署前静态审计向协议级实时异常状态阻断与白帽合规应急演练体系演进。
