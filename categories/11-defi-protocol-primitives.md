# 11. 核心 DeFi 协议参考源码 (AMM / 借贷 / 预言机 / 收益金库)

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=defi-protocol-primitives) · [📥 待补充留空区](../BACKLOG.md)

> 汇集智能合约审计师、协议架构师与链上量化研究员必读的 22 个教科书级 DeFi 核心开源代码库与官方安全指南，全面覆盖集中流动性与单例 Hooks AMM（Uniswap v3/v4、Curve、Balancer v3）、共享与模块化隔离借贷（Aave v3、Morpho Blue、Compound v3、Euler v2）、ERC-4626 标准化收益金库与属性测试套件，以及 Chainlink / Pyth 预言机防操纵集成最佳实践。

**本专题统计**：收录 **20** 条精选资源 ｜ GitHub 累计 **11,988** Stars ｜ 预留追踪槽位 **7** 个

## 🧭 专题深度综述与选型指南

### 一、架构演进：极简不可变内核与模块化外围
现代 DeFi 协议已完成从单体巨石合约向**单例账本（Singleton）与模块化原语**的代际演进。交易层中，**Uniswap v3/v4**、**Curve StableSwap-NG** 与 **Balancer v3** 利用 EIP-1153 瞬态存储实现闪电记账（Flash Accounting），将底层资产托管与自定义定价曲线、Hooks 逻辑彻底解耦；信贷层中，**Aave v3** 确立了共享池风险隔离与高效模式（E-Mode）标杆，而 **Morpho Blue**、**Compound v3** 与 **Euler v2** 则将借贷内核收敛为极简不可变原语，把风险策展、利率曲线与预言机配置外置。

### 二、四大原语的核心工程机制
- **AMM 与流动性数学**：聚焦高精度定点数库（如 Q64.96 `SqrtPriceMath`）、跨 Tick 流动性净值翻转，以及 Curve 牛顿迭代不变量与 LLAMMA 连续软清算机制。
- **信贷账本与清算引擎**：依托复利缩放余额（Scaled Balance）实现零循环计息，结合健康因子校验、动态清算激励或协议吸收（Absorption）处置不良债务。
- **ERC-4626 收益金库标准**：统一生息资产存取与预览接口，支撑 **Yearn v3**、**MetaMorpho** 等多策略风险策展金库及 **Pendle v2** 本息拆分市场。
- **预言机双模架构**：以 **Chainlink** 推送式（Push）基准喂价与 **Pyth** / **RedStone** 按需拉取式（Pull）高频喂价构成互补体系。

### 三、审计与量化必守的安全红线
研读源码与构建策略时须严控三大高危向量：一是**舍入方向一致性**（存取与铸造赎回必须向协议有利侧取整）；二是**ERC-4626 首存通胀与捐赠攻击**（须引入虚拟份额偏移 `_decimalsOffset` 或死份额锁定）；三是**预言机操纵防御**（严禁依赖现货价格，须强制校验 Chainlink 心跳超时、L2 排序器状态及 Pyth 价格时效与置信区间 `conf` 阈值）。

## ⚡ 实操落地路线

1. 第 1 步：白皮书不变量与高精度定点数对齐 —— 对照协议数学黄皮书研读底层数学库（如 Uniswap Q64.96 SqrtPriceMath、Curve 牛顿迭代 get_D 与 OpenZeppelin mulDiv），明确每一处整数除法的向上/向下舍入方向是否向协议安全侧倾斜。
2. 第 2 步：核心状态机与单例账本追踪 —— 剥离外围路由（Periphery），直接精读核心账本合约（如 PoolManager.sol、Morpho.sol、Pool.sol），梳理资产流入流出、闪电记账净额清零（CurrencyDelta）与重入边界。
3. 第 3 步：ERC-4626 份额通胀与组合嵌套校验 —— 检查所有生息金库或借贷份额代币在零总供应量或极小流动性下的表现，接入 a16z/erc4626-tests 运行属性模糊测试，确认虚拟份额偏移（_decimalsOffset）或初始死份额锁定生效。
4. 第 4 步：预言机集成与极端行情防操纵审计 —— 逐项核查外部价格源的心跳新鲜度（updatedAt / publishTime）、L2 Sequencer 宕机宽限期、Pyth 置信区间（conf / price）上限以及多级代币小数位缩放（如 MorphoChainlinkOracleV2 的 1e36 精度对齐）。
5. 第 5 步：清算经济学与主网分叉量化仿真 —— 基于 Foundry 主网分叉（Mainnet Fork）模拟抵押品闪崩、流动性枯竭与燃气费飙升场景，验证硬清算激励、Compound 坏账吸收或 Curve LLAMMA 软清算机制是否存在坏账累积（Insolvency）死锁。

## 🗺️ 领域生态图谱

```mermaid
flowchart TD
    User["交易者 / LP / 量化清算人"] --> Router["外围路由与可编程钩子层 (Periphery / v4 Hooks / EVC)"]
    subgraph VaultLayer["标准化收益与风险策展层 (ERC-4626)"]
        Standard4626["ERC-4626 安全基类 (虚拟份额偏移 / 防首存通胀)"]
        CuratedVaults["多市场风险策展金库 (MetaMorpho / Yearn v3)"]
        YieldSplit["生息包装与本息拆分 (Pendle SY / PT / YT)"]
        Standard4626 --> CuratedVaults
        Standard4626 --> YieldSplit
    end
    subgraph CorePrimitives["不可变核心金融原语层"]
        AMM["集中与混合流动性 AMM (Uniswap v3/v4 / Curve NG / Balancer v3)"]
        Lending["共享与隔离借贷内核 (Aave v3 / Morpho Blue / Comet / EVK)"]
    end
    subgraph OracleGuard["双模预言机与防操纵风控层"]
        PushOracle["推送式基准喂价 (Chainlink + 心跳超时与 L2 排序器校验)"]
        PullOracle["拉取式高频喂价 (Pyth / RedStone + 时效窗口与置信区间 conf 校验)"]
        OnchainTWAP["链上抗闪电贷均价 (Uniswap 几何 TWAP / Curve EMA)"]
    end
    Router --> VaultLayer
    Router --> AMM
    CuratedVaults --> Lending
    CuratedVaults --> AMM
    YieldSplit --> AMM
    PushOracle --> Lending
    PullOracle --> Lending
    OnchainTWAP --> Lending
    PullOracle --> AMM
```

## 📚 精选索引表（共 20 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Uniswap v3 Core**](https://github.com/Uniswap/v3-core) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 5.08k<br><sub>2026-10-23</sub> | 集中流动性自动化做市商（Concentrated Liquidity AMM）的奠基性核心源码，引入区间流动性分段管理（Ticks）、Q64.96 定点数平方根价格数学库以及链上几何平均数时间加权平均价格（TWAP）预言机数组。<br><sub>💡 必读合约包括 UniswapV3Pool.sol、libraries/SqrtPriceMath.sol、TickMath.sol 与 Oracle.sol，堪称 Solidity 定点数…</sub> | `git clone https://github.com/Uniswap/v3-core.git（注：v3-core 锁定 Solidit…` |
| 2 | [**Uniswap v4 Core**](https://github.com/Uniswap/v4-core) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 2.56k<br><sub>2026-10-23</sub> | 第四代可编程 AMM 核心实现，采用全池共享的单例架构（PoolManager Singleton），结合 EIP-1153 瞬态存储实现闪电记账（Flash Accounting），并通过生命周期钩子（Hooks）开放交易与流动性前后的可定制逻辑。<br><sub>💡 重点研读 PoolManager.sol、libraries/Hooks.sol 与 CurrencyDelta.sol，深入理解基于瞬态存储的净额结算（Netting）与自定义记账（Cu…</sub> | `forge install Uniswap/v4-core` |
| 3 | [**Aave v3 Core**](https://github.com/aave/aave-v3-core) | 去中心化借贷与信贷架构 | `GitHub Repo` | 必看核心 | ⭐ 1.12k<br><sub>2024-09-03</sub> | 超额抵押共享流动性借贷协议的行业基石源码，系统性实现了同质关联资产高效借贷模式（E-Mode）、新长尾资产债务上限隔离模式（Isolation Mode）、供应与借贷硬顶（Caps）以及闪电贷模块。<br><sub>💡 必读 Pool.sol、libraries/logic/ValidationLogic.sol、LiquidationLogic.sol 以及 AToken.sol 中的 rayMul/r…</sub> | `npm install @aave/core-v3 或 forge install aave/aave-v3-core` |
| 4 | [**Morpho Blue**](https://github.com/morpho-org/morpho-blue) | 去中心化借贷与信贷架构 | `GitHub Repo` | 必看核心 | ⭐ 378<br><sub>2026-12-21</sub> | 极简、不可变、无许可的隔离借贷基础原语，每个市场仅绑定单一抵押品、单一借贷资产、清算贷款价值比（LLTV）、利率模型（IRM）与预言机接口，将复杂的组合风控解耦至上层金库。<br><sub>💡 核心文件 src/Morpho.sol 仅约 650 行代码，全面采用虚拟份额防操纵、无治理参数变更与免费闪电贷设计，是极简智能合约工程与形式化验证的典范。</sub> | `forge install morpho-org/morpho-blue` |
| 5 | [**Pyth Crosschain & Solidity SDK**](https://github.com/pyth-network/pyth-crosschain) | 预言机集成与防操纵实践 | `GitHub Repo` | 必看核心 | ⭐ 253<br><sub>2026-12-28</sub> | 高频按需拉取式（Pull-Oracle）预言机网络的核心跨链单仓与 EVM 消费者 SDK，允许交易者或清算机器人在同一笔原子交易中通过 Hermes 附带经验证的最新价格负载上链并立即执行合约逻辑。<br><sub>💡 核心关注 target_chains/ethereum/sdk/solidity 中的 IPyth.sol 与 PythStructs.sol，学习 getPriceNoOlderThan…</sub> | `npm install @pythnetwork/pyth-sdk-solidity 或 forge install pyth-netwo…` |
| 6 | [**a16z ERC-4626 Property Tests**](https://github.com/a16z/erc4626-tests) | ERC-4626 收益金库与利率拆分 | `Security Tool` | 必看核心 | ⭐ 229<br><sub>2025-07-29</sub> | a16z 开源的 ERC-4626 标准合规性与数学不变量模糊测试套件，专为 Foundry 测试环境设计，可一键对任意自定义收益金库执行全规范属性断言，精准捕获舍入方向反转与份额稀释漏洞。<br><sub>💡 覆盖 preview* 与实际执行结果偏差、存取往返零套利不变量（deposit -> redeem 不得凭空增发资产）、极端大数溢出及空白金库捐赠膨胀边界。</sub> | `forge install a16z/erc4626-tests 并在 Foundry 测试合约中继承 ERC4626Test 基类执行模…` |
| 7 | [**Curve StableSwap-NG**](https://github.com/curvefi/stableswap-ng) | AMM 与流动性原语 | `GitHub Repo` | 必看核心 | ⭐ 60<br><sub>2026-11-13</sub> | Curve 新一代稳定币与锚定资产兑换池源码（Vyper 编写），在经典 StableSwap 混合恒定和与恒定乘积不变量基础上，原生支持动态滑点费率、ERC-4626 生息代币/Rebase 资产接入及内置指数移动平均（EMA）价格预言机。<br><sub>💡 必读 Vyper 源码中的 get_D / get_y 牛顿-拉夫逊迭代收敛逻辑、链上 EMA 预言机状态更新以及针对可操纵余额代币的防重入锁设计。</sub> | `git clone https://github.com/curvefi/stableswap-ng.git（使用 Vyper 编译器与…` |
| 8 | [**Chainlink Data Feeds Developer & Security Guide**](https://docs.chain.link/data-feeds) | 预言机集成与防操纵实践 | `Guide` | 必看核心 | —<br><sub>官方持续更新</sub> | Chainlink 官方喂价集成与防操纵权威指南，是智能合约审计中核查推送式预言机安全性的标准清单，详尽定义了过期价格（Stale Price）拦截、零值/负值异常防护及 Arbitrum/Optimism 等 L2 排序器恢复期的防抢跑清算策略。<br><sub>💡 系统涵盖 latestRoundData() 返回参数完整性校验、不同交易对心跳超时（Heartbeat）与偏差阈值（Deviation Threshold）设定、L2 Sequencer…</sub> | `参考文档集成 @chainlink/contracts 中的 AggregatorV3Interface 与 SequencerUptim…` |
| 9 | [**Curve crvUSD & LLAMMA (curve-stablecoin)**](https://github.com/curvefi/curve-stablecoin) | AMM 与流动性原语 | `GitHub Repo` | 强烈推荐 | ⭐ 549<br><sub>2026-12-28</sub> | Curve 原生去中心化稳定币 crvUSD 核心仓库，首创借贷清算自动化做市商算法（LLAMMA），将抵押品划分至多个流动性区间（Bands），在价格下跌时平滑转换抵押品为稳定币并在反弹时自动买回，消除传统硬清算瀑布风险。<br><sub>💡 重点剖析 AMM.vy 与 Controller.vy 中的价格区间（Bands）动态折算、绝热去杠杆曲线以及外部价格预言机与内部市场价偏离时的套利稳定机制。</sub> | `git clone https://github.com/curvefi/curve-stablecoin.git` |
| 10 | [**Compound III (Comet)**](https://github.com/compound-finance/comet) | 去中心化借贷与信贷架构 | `GitHub Repo` | 强烈推荐 | ⭐ 317<br><sub>2026-06-23</sub> | Compound 第三代单一可借资产（Single-Borrowable Asset）借贷协议源码，规定抵押资产不可被直接借出以消除重入与长尾资产耗尽风险，并将清算与抵押品折价出售拆分为协议先吸收债务（Absorption）再出售储备的两步机制。<br><sub>💡 重点关注 Comet.sol 中的 absorb() 坏账吸收函数与 buyCollateral() 折价拍卖逻辑，理解其如何杜绝早期 cToken 多资产交叉借贷引发的连环挤兑漏洞。</sub> | `git clone https://github.com/compound-finance/comet.git` |
| 11 | [**MetaMorpho Vaults**](https://github.com/morpho-org/metamorpho) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 强烈推荐 | ⭐ 199<br><sub>2026-12-16</sub> | 构建于 Morpho Blue 之上的无托管风险策展与流动性分配 ERC-4626 金库源码，将被动存款人的单一资产按预设供应/提款队列及限额自动跨多个隔离借贷市场调配，并内置守护者（Guardian）紧急否决机制。<br><sub>💡 必读 MetaMorpho.sol 中的角色权限分离（Owner / Curator / Allocator / Guardian）、风控参数变更时间锁（Timelock）以及 suppl…</sub> | `forge install morpho-org/metamorpho` |
| 12 | [**Yearn Vaults v3**](https://github.com/yearn/yearn-vaults-v3) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 强烈推荐 | ⭐ 184<br><sub>2026-12-12</sub> | 收益聚合器鼻祖 Yearn 的第三代全 ERC-4626 模块化金库架构，将单一收益来源封装为独立合规的代币化策略（Tokenized Strategies），再由上层多策略分配金库（Allocator Vaults）动态调配资金权重与流动性缓冲。<br><sub>💡 深入解析 VaultV3.vy（多策略债务分配、利润线性解锁防抢跑套利）与 TokenizedStrategy 委托调用代理架构，掌握收益实现平滑释放的工程技巧。</sub> | `git clone https://github.com/yearn/yearn-vaults-v3.git` |
| 13 | [**Morpho Blue Oracles**](https://github.com/morpho-org/morpho-blue-oracles) | 预言机集成与防操纵实践 | `GitHub Repo` | 强烈推荐 | ⭐ 128<br><sub>2026-12-21</sub> | 教科书级链上组合预言机适配器参考实现，展示了如何将 Chainlink 价格源与生息金库（ERC-4626 / wstETH 等）内部兑换率安全串联，彻底消除多币种不同小数位（Decimals）拼接时的精度截断漏洞。<br><sub>💡 必读 MorphoChainlinkOracleV2.sol，清晰示范了如何同时结合基础资产/报价资产双端 Chainlink 喂价与双端 ERC-4626 convertToAssets…</sub> | `forge install morpho-org/morpho-blue-oracles` |
| 14 | [**Pyth Network Price Feeds Integration Best Practices**](https://docs.pyth.network/price-feeds/best-practices) | 预言机集成与防操纵实践 | `Guide` | 强烈推荐 | —<br><sub>官方持续更新</sub> | Pyth 官方拉取式预言机风控与防操纵最佳实践文档，重点剖析高频喂价场景下的新鲜度窗口设定、市场离散度置信区间（Confidence Interval）数学风控建模以及极端脱锚行情下的安全估值边界。<br><sub>💡 深入阐释如何利用 conf / price 置信比率动态收紧高波动期借贷 LTV 或暂停异常清算、带符号指数（int32 expo）安全转换防止整数截断，以及在多步交易中防范陈旧价格重放。</sub> | `在协议风控引擎中按照指南规范同时校验 publishTime 时效阈值与 conf 置信上限` |
| 15 | [**Euler Vault Kit (EVK)**](https://github.com/euler-xyz/euler-vault-kit) | 去中心化借贷与信贷架构 | `Framework` | 前沿追踪 | ⭐ 233<br><sub>2026-12-14</sub> | Euler v2 模块化信贷金库构建框架，将每一个借贷资金池建模为扩展的 ERC-4626 金库，允许协议方或 DAO 自由定制生息抵押、嵌套借贷与隔离风险拓扑。<br><sub>💡 展示了如何将借贷能力无缝叠加在标准 ERC-4626 存款金库之上，并支持自定义预言机路由、动态利率与无担保/受控信贷市场构建。</sub> | `forge install euler-xyz/euler-vault-kit` |
| 16 | [**Balancer v3 Monorepo**](https://github.com/balancer/balancer-v3-monorepo) | AMM 与流动性原语 | `GitHub Repo` | 前沿追踪 | ⭐ 141<br><sub>2026-10-24</sub> | Balancer 第三代多资产可编程流动性单仓，将底层资产结算、安全不变量检查彻底收敛至核心 Vault，原生支持 100% Boosted Pools（闲置流动性直通 ERC-4626 外部生息金库）与池级生命周期 Hooks。<br><sub>💡 清晰展示 Vault 单例如何统一接管代币精度缩放、生息率缓冲池（ERC-4626 Buffer）与瞬态账本校验，使第三方开发者仅需编写轻量数学公式即可部署安全 AMM。</sub> | `git clone https://github.com/balancer/balancer-v3-monorepo.git` |
| 17 | [**OpenZeppelin Uniswap v4 Hooks Library**](https://github.com/OpenZeppelin/uniswap-hooks) | AMM 与流动性原语 | `Framework` | 前沿追踪 | ⭐ 129<br><sub>2026-12-24</sub> | OpenZeppelin 官方出品的模块化 Uniswap v4 Hooks 安全构建库，针对 Hook 权限位校验、回调重入防护、Delta 账本平衡与动态费用管理提供开箱即用的标准基类。<br><sub>💡 提供经过严格安全审计的 BaseHook 基类、异步交换（Async Swap）、自定义曲线记账以及抗三明治攻击费率调节等标准化组件。</sub> | `forge install OpenZeppelin/uniswap-hooks` |
| 18 | [**Pendle Core v2**](https://github.com/pendle-finance/pendle-core-v2-public) | ERC-4626 收益金库与利率拆分 | `GitHub Repo` | 进阶扩展 | ⭐ 227<br><sub>2026-12-25</sub> | 链上固定收益与利率衍生品核心协议源码，通过标准化生息资产接口（SY）兼容各类 ERC-4626 与质押代币，将其拆分为零息本金代币（PT）与浮动收益权代币（YT），并配套无常损失随时间收敛的专用利率 AMM。<br><sub>💡 重点研读 StandardizedYield (EIP-5115) 包装层、PYIndex 收益结算索引以及随到期日临近自动收窄价格区间的类 Notional/Logit 时间衰减 AMM…</sub> | `git clone https://github.com/pendle-finance/pendle-core-v2-public.git` |
| 19 | [**Ethereum Vault Connector (EVC)**](https://github.com/euler-xyz/ethereum-vault-connector) | 去中心化借贷与信贷架构 | `GitHub Repo` | 进阶扩展 | ⭐ 173<br><sub>2026-11-13</sub> | 面向多金库互操作的基础设施与账户抽象原语，充当不同 ERC-4626 信贷金库之间的协调路由层，支持延迟偿付能力校验、最多 256 个隔离虚拟子账户以及细粒度算子委托授权。<br><sub>💡 必读 EthereumVaultConnector.sol 中的延迟流动性检查（Deferred Liquidity Checks）与 transient 状态锁机制，理解多金库原子批处理…</sub> | `forge install euler-xyz/ethereum-vault-connector` |
| 20 | [**RedStone Oracles Monorepo**](https://github.com/redstone-finance/redstone-oracles-monorepo) | 预言机集成与防操纵实践 | `GitHub Repo` | 进阶扩展 | ⭐ 26<br><sub>2026-12-29</sub> | 模块化预言机生态核心单仓，支持按需 Calldata 注入（Pull 模式）、传统链上存储推送（Push 模式）及零延迟原子清算（ERC-7412 兼容）三种喂价架构，广泛服务于 LST/LRT 再质押资产与新兴公链借贷市场。<br><sub>💡 重点研读 @redstone-finance/evm-connector 如何在 Solidity 底层从 msg.data 尾部解析多节点 ECDSA 签名数据包并在内存中完成中位数聚合…</sub> | `npm install @redstone-finance/evm-connector` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] Uniswap v4 Hooks 生产级生态演进：动态抗 MEV 费率、链上限价单、JIT 流动性调控与自定义曲线审计范式
- [ ] EIP-1153 瞬态存储（Transient Storage）驱动的单例账本（Singleton）与闪电记账（Flash Accounting）跨协议普及
- [ ] “极简不可变借贷内核 + 外部无许可风险策展金库（Curated Vaults）”的模块化信贷分层架构趋势
- [ ] ERC-7540 异步代币化金库与 ERC-7575 多资产金库标准在 RWA（现实世界资产）及跨链生息协议中的落地
- [ ] 预言机可提取价值（OEV, Oracle Extractable Value）原生捕获拍卖机制与清算回流协议设计
- [ ] 亚秒级按需拉取式预言机（Pull-Oracles）在链上永续合约与高杠杆隔离市场中的置信区间动态风控模型
- [ ] 基于 Foundry / Halmos / Certora 的 ERC-4626 与核心账本形式化验证（Formal Verification）及自动化不变量测试标配化

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
