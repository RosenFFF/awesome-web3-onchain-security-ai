# 04. 聪明钱地址画像、大额异动监控与链上风险识别

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=smart-money-whale-tracking) · [📥 待补充留空区](../BACKLOG.md)

> 涵盖 Arkham 与 Nansen 聪明钱归因画像方法论、开源多链地址标签集（etherscan-labels / GraphSense / Dune Spellbook）、EVM 与 Solana 实时巨鲸异动 Telegram 监控引擎、以及 GoPlus 代币蜜罐/貔貅检测与 Revoke.cash 授权风险治理的全栈开源情报与防御体系。

**本专题统计**：收录 **20** 条精选资源 ｜ GitHub 累计 **6,479** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 一、地址去匿名化与“聪明钱”画像架构
链上情报分析的核心在于将伪匿名地址映射为具备经济意义的实体画像。以 **Arkham Ultra** 与 **Nansen** 为代表的行业方法论确立了双轨归因范式：一是**实体聚类（Entity Resolution）**，融合资金归集拓扑、Gas 来源关联、跨链桥时序匹配与链下公开情报（OSINT），并按置信度划分确权标签与算法预测标签；二是**行为绩效画像**，基于 `Dune Spellbook` 或 `Ethereum ETL` 计算历史 DEX 已实现盈亏（Realized PnL）、胜率、最大回撤与早期建仓捕获率，剔除高频 MEV 夹子机器人与内幕女巫簇。在开源落地中，开发者常以 `etherscan-labels` 与 `GraphSense TagPacks` 作为冷启动种子标签集，再叠加动态盈利指标构建分层地址池。

### 二、EVM 与 Solana 实时大额异动监控工程
高信噪比的异动捕获需适配底层状态机差异：EVM 链依赖区块事件日志（Event Logs）与内部调用追踪，适合采用 Rust 编写的 `OpenZeppelin Monitor` 或 `Forta` 检测节点实现企业级低延迟规则过滤；而高吞吐的 Solana 生态由于账户状态分离与指令嵌套（CPI），普遍采用 Helius WebSockets 配合 `Solwatch v2`、`WhalegodTG` 等自托管 Telegram Bot，针对 Raydium、Jupiter、Pump.fun 及 CEX 热钱包充提进行意图解码，并通过法币阈值与粉尘过滤机制抑制空投噪音。

### 三、防御性风控闭环：蜜罐识别与授权治理
单纯依赖巨鲸信号极易陷入“伪造交互诱捕”（攻击者向知名地址空投或伪造授权触发跟单监控，诱导外部资金买入无法卖出的貔貅盘）。因此，现代链上情报系统必须在信号消费端前置安全引擎：首先通过 `GoPlus Security API`（或 `goplus-mcp`）与本地 EVM 分叉模拟校验合约开源状态、隐藏增发权、黑名单逻辑与动态买卖税（Honeypot 检测）；其次在交互签名前引入 `Rabby Security Engine` 与 `Scam Sniffer` 威胁库阻断 Wallet Drainer 钓鱼签名；最后定期结合 `Revoke.cash` 及其历史漏洞合约清单清理闲置无限授权（Unlimited Approvals 与 Permit2），形成“画像筛选—异动感知—合约验毒—授权收敛”的完整安全闭环。

## ⚡ 实操落地路线

1. 冷启动种子标签构建：导入 etherscan-labels、GraphSense TagPacks 与 Scam Sniffer 黑名单，完成交易所热冷钱包、已知机构、MEV 机器人与恶意黑产地址的基础标记剔除。
2. 聪明钱绩效画像与分层：基于 Dune Spellbook 或 Ethereum ETL 聚合近 30/90 天 DEX 交易记录，按风险调整收益率、胜率与独立交易标的数筛选高信噪比 Smart Money 观察池，并参考 Arkham 方法论关联同源归集地址。
3. 多链实时异动订阅与降噪：通过 OpenZeppelin Monitor（EVM 多链）与 Solwatch v2 / WhalegodTG（Solana WebSockets/Webhooks）监听目标地址池，过滤粉尘空投并解码真实换手、LP 变动与大额 CEX 充提意图推送至 Telegram/Webhook。
4. 前置合约蜜罐与貔貅验毒：在消费任何新代币异动信号前，自动调用 GoPlus Security SDK / MCP 或 Honeypot Detector 校验合约开源状态、隐藏增发/黑名单权限、LP 锁仓比例及模拟买卖税率，拦截假信号诱捕陷阱。
5. 交互预模拟与事后授权收敛：签名前通过 Rabby Security Engine 进行交易模拟与钓鱼域名/Permit 签名阻断；交互完成后定期利用 Revoke.cash 与 approval-exploit-list 审计并撤销闲置或高危无限额代币授权。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    subgraph DataLayer["1. 多链数据源与种子标签"]
        RPC["EVM / Solana 节点与 Webhooks"]
        Seeds["开源标签集 (etherscan-labels / TagPacks)"]
        ETL["历史数仓 (Ethereum ETL / Dune Spellbook)"]
    end
    subgraph ProfileLayer["2. 实体聚类与聪明钱画像"]
        Cluster["图谱归因与 OSINT 融合 (Arkham 方法论)"]
        Scoring["PnL 绩效与反女巫筛选 (Nansen 方法论)"]
    end
    subgraph AlertLayer["3. 实时大额异动捕获"]
        Monitor["多链规则监控 (OpenZeppelin Monitor / Forta)"]
        TGBot["异动解析与推送 (WhalegodTG / Solwatch v2)"]
    end
    subgraph SecurityLayer["4. 合约验毒与授权防御闭环"]
        Honeypot["貔貅与权限扫描 (GoPlus API / MCP)"]
        PreSign["签名前模拟与反钓鱼 (Rabby Engine / Scam Sniffer)"]
        Revoke["授权审计与收敛 (Revoke.cash)"]
    end
    RPC --> Monitor
    Seeds --> Cluster
    ETL --> Scoring
    Cluster --> Monitor
    Scoring --> TGBot
    Monitor --> TGBot
    TGBot --> Honeypot
    Honeypot --> PreSign
    PreSign --> Revoke
```

## 📚 精选索引表（共 20 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Revoke.cash**](https://github.com/RevokeCash/revoke.cash) | 合约蜜罐/貔貅检测与授权安全防护 | `Security Tool` | 必看核心 | ⭐ 785<br><sub>2026-12-28</sub> | 行业标准的开源多链代币授权（Token Allowances）风险检查与一键撤销工具，帮助用户定期清理高危或闲置的无限额智能合约授权以防止资产被盗。<br><sub>💡 支持 70+ EVM 兼容链的 ERC-20、ERC-721、ERC-1155 标准授权与 Permit2 授权解析，代码完全开源支持本地私有化运行以验证前端无篡改。</sub> | `可直接访问 https://revoke.cash 在线体检，或克隆仓库执行 yarn && yarn dev 在本地私有环境连接硬件钱包…` |
| 2 | [**etherscan-labels**](https://github.com/brianleect/etherscan-labels) | 开源地址标签库与链上归因数据集 | `GitHub Repo` | 必看核心 | ⭐ 289<br><sub>2023-10-01</sub> | 开源社区广泛采用的 EVM 多链（Ethereum、BSC、Polygon 等）区块浏览器公开地址标签数据集与自动化采集工具，适合作为自研地址画像系统的冷启动种子库。<br><sub>💡 按实体类别（交易所、MEV Bot、机构基金、钓鱼黑客、跨链桥等）拆分输出结构化 JSON/CSV，并提供合并后的 combinedAllLabels.json 主文件。</sub> | `git clone https://github.com/brianleect/etherscan-labels 后直接读取 data/…` |
| 3 | [**OpenZeppelin Monitor**](https://github.com/OpenZeppelin/openzeppelin-monitor) | 开源 EVM/Solana 钱包异动监控 Bot | `Security Tool` | 必看核心 | ⭐ 149<br><sub>2026-12-28</sub> | OpenZeppelin 基于 Rust 构建的高性能模块化多链链上监控服务，支持实时监听 EVM 与多链特定地址大额转账、合约调用及异常状态并触发毫秒级多渠道告警。<br><sub>💡 纯配置驱动的 JSON 监控规则表达式，支持按金额阈值、合约函数签名、事件参数过滤巨鲸异动，原生集成 Telegram、Discord、Slack 与 Webhook 推送。</sub> | `通过 Cargo 编译或使用 Docker 容器运行，在 config/ 目录配置 RPC 节点、目标地址过滤规则与 Telegram B…` |
| 4 | [**Arkham Intelligence (Ultra Entity Resolution)**](https://intel.arkm.com) | 聪明钱方法论与实体画像平台 | `Platform` | 必看核心 | —<br><sub>活跃运营 / 主流情报平台</sub> | 基于自研 AI 实体解析引擎 Ultra 的多链去匿名化与巨鲸资金流监控平台，将链上资金拓扑特征与链下公开情报（OSINT）深度融合映射真实机构与巨鲸实体。<br><sub>💡 区分置信度 >=98% 的人工复核 Verified 标签与 >=80% 的算法 Prediction 标签，支持多链交易对手方拓扑图谱与自定义巨鲸大额异动推送。</sub> | `通过 Web 终端配置特定实体或资金阈值的 Telegram/Webhook 告警，或申请 Arkham API 获取实体画像。` |
| 5 | [**GoPlus Security API & Documentation**](https://docs.gopluslabs.io) | 合约蜜罐/貔貅检测与授权安全防护 | `Data/API` | 必看核心 | —<br><sub>活跃运营 / 安全风控标杆 API</sub> | Web3 行业通用的多链开放安全基础设施 API（覆盖 EVM 主流链与 Solana），提供代币合约蜜罐/貔貅检测、恶意地址识别、授权风险评估与钓鱼站点核验。<br><sub>💡 单次请求即可返回代币是否开源、是否存在隐藏 Owner、能否全部卖出（Honeypot 检测）、动态买卖税率、黑名单/白名单控制、LP 锁仓比例及前十大持仓集中度。</sub> | `通过 RESTful 接口（如 GET https://api.gopluslabs.io/api/v1/token_security/{…` |
| 6 | [**Nansen Smart Money Methodology & Technical Reference**](https://docs.nansen.ai/guides/data-methodology-technical-reference) | 聪明钱方法论与实体画像平台 | `Guide` | 必看核心 | —<br><sub>持续维护 / 行业标准指南</sub> | 业内权威的聪明钱（Smart Money）地址筛选与链上实体归因技术规范指南，详述如何基于风险调整后收益、DEX 已实现盈亏（Realized PnL）与反女巫过滤构建高胜率地址库。<br><sub>💡 系统定义 Smart Money 细分标签（Fund、Smart DEX Trader、First Mover LP 等）的准入阈值、盈亏核算口径与周期滚动淘汰机制。</sub> | `直接访问官方文档研读地址聚类与绩效筛选口径，或结合 Nansen API 对接内部投研看板。` |
| 7 | [**Rotki**](https://github.com/rotki/rotki) | 聪明钱方法论与实体画像平台 | `GitHub Repo` | 强烈推荐 | ⭐ 4.12k<br><sub>2026-12-29</sub> | 隐私优先的开源自托管多链资产组合追踪、地址行为审计与历史盈亏核算终端，支持 Ethereum、L2、Bitcoin 与 Solana 等多链地址监控。<br><sub>💡 所有地址列表、API 密钥与财务分析数据均加密存储在本地 SQLite 数据库中，绝不上云泄露跟踪目标隐私，支持复杂 DeFi 协议仓位解码。</sub> | `可通过官方桌面发行版安装，或使用 Docker 部署：docker run -p 8080:80 rotki/rotki。` |
| 8 | [**Scam Sniffer Scam Database**](https://github.com/scamsniffer/scam-database) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 强烈推荐 | ⭐ 274<br><sub>2026-12-29</sub> | 由 Web3 反欺诈团队 Scam Sniffer 开源维护的高频更新钓鱼域名与恶意地址威胁情报库，广泛用于钱包拦截网关与链上资金对手方风险筛查。<br><sub>💡 实时汇总针对 Web3 用户的活跃 Wallet Drainer 基础设施关联域名与恶意收款/攻击者地址黑名单，支持在地址画像中快速剔除钓鱼黑产交互噪音。</sub> | `定期拉取仓库中的 blacklist/domains.json 与 blacklist/address.json，集成至地址标签数据库或前…` |
| 9 | [**Forta Detection Bot Examples**](https://github.com/forta-network/forta-bot-examples) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 126<br><sub>2023-10-19</sub> | 链上实时运行时安全与威胁检测网络 Forta 官方维护的检测机器人示例集，演示如何解析交易调用栈（Traces）与事件日志构建自定义风控告警。<br><sub>💡 提供大额异动检测、异常 Gas 飙升、黑客洗钱资金追踪以及结合本地 EVM 分叉进行交易预模拟的完整 TypeScript/Python 检测代理模板。</sub> | `结合 npx forta-agent init 初始化工程，复用仓库中的 trace 与 event 检测模式进行本地测试或部署为实时监控…` |
| 10 | [**GraphSense TagPacks**](https://github.com/graphsense/graphsense-tagpacks) | 开源地址标签库与链上归因数据集 | `GitHub Repo` | 强烈推荐 | ⭐ 41<br><sub>2026-12-23</sub> | 开源加密资产取证与图分析平台 GraphSense 的机器可读地址归因标签库，覆盖 Bitcoin、Ethereum、Tron 等多链机构实体、交易所与合规风险标注。<br><sub>💡 严格遵循标准化 YAML TagPack Schema 与分类学规范，每条实体地址标签均附带公开溯源出处、置信度等级与校验工具链。</sub> | `安装 graphsense-tagpack-tool CLI（pip install tagpack-tool）即可校验并将 YAML 标…` |
| 11 | [**GoPlus Python SDK (goplus-sdk-python)**](https://github.com/GoPlusSecurity/goplus-sdk-python) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 强烈推荐 | ⭐ 13<br><sub>2026-08-21</sub> | GoPlus 官方维护的 Python 语言安全检测 SDK，便于在 Python 巨鲸监控 Bot 与量化数据分析管道中无缝嵌入合约貔貅与地址黑名单核查。<br><sub>💡 内置自动令牌刷新与标准类型封装，覆盖 Token Security、Malicious Address、Approval Security 与 Rug-Pull 检测全套端点（官方同步维护…</sub> | `pip install goplus 后导入 goplus.token 模块，传入 chain_id 与合约地址数组即可批量获取安全检测报…` |
| 12 | [**Rabby Security Engine**](https://github.com/RabbyHub/rabby-security-engine) | 合约蜜罐/貔貅检测与授权安全防护 | `Security Tool` | 强烈推荐 | ⭐ 4<br><sub>2026-12-03</sub> | Rabby Wallet 开源的交易签名前风控评估与威胁判定引擎，通过对交易模拟结果和上下文特征执行多维安全规则匹配以拦截恶意授权与资产抽干。<br><sub>💡 采用声明式规则引擎架构（Rule + Context -> Level: Forbidden / Danger / Warning），覆盖离线 Permit 钓鱼签名、假币欺诈、蜜罐交互与…</sub> | `通过 npm install @rabby-wallet/rabby-security-engine 引入前端钱包、跟单终端或自动化交易审…` |
| 13 | [**WhalegodTG**](https://github.com/SoCloseSociety/WhalegodTG) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 4<br><sub>2026-06-15</sub> | 支持 Solana 与 Ethereum 双生态的开源实时巨鲸与聪明钱异动 Telegram 监控 Bot，具备精细化交易意图分类、动态钱包标签与抗洪峰告警能力。<br><sub>💡 可将复杂链上交互自动归类为 DEX 换手、CEX 充提、LP 增减、Pump.fun 发币、MEV 等 14 类行为，内置防刷屏聚合摘要模式与动态地址备注，兼容 Helius 免费层 AP…</sub> | `克隆仓库后配置 .env（填入 Helius Webhook 密钥与 Telegram Bot 凭据），通过 docker compose…` |
| 14 | [**Solwatch v2**](https://github.com/0xsamyy/solwatch-v2) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 强烈推荐 | ⭐ 1<br><sub>2026-02-06</sub> | 基于 Go 语言与 WebSockets 构建的轻量级自托管 Solana 聪明钱追踪 Telegram Bot，专注于低资源占用与高信噪比的签名交易解析推送。<br><sub>💡 采用嵌入式 BoltDB 零外部数据库依赖，自动抓取链上代币元数据与 CoinGecko 实时 USD 估值，内置粉尘交易与垃圾空投过滤逻辑。</sub> | `使用 go build 编译二进制文件，配置 Solana WebSocket RPC（如 Helius）与 Telegram Chat…` |
| 15 | [**Whale Tracker MCP (whale-tracker-mcp)**](https://github.com/kukapay/whale-tracker-mcp) | AI 智能体链上监控与情报聚合 | `MCP Server` | 前沿追踪 | ⭐ 60<br><sub>2025-05-07</sub> | 基于 Python 与 Whale Alert API 实现的巨鲸大额转账追踪 MCP Server，使大语言模型能够在对话工作流中实时拉取跨链巨鲸资金异动并做归因解读。<br><sub>💡 暴露 get_recent_transactions 与 get_transaction_details 等标准 MCP 工具及预设分析提示词，支持按币种、最小美元金额阈值查询大额交易所充…</sub> | `配置 WHALE_ALERT_API_KEY 环境变量后，通过 uv 或 npx @smithery/cli install @kukap…` |
| 16 | [**GoPlus Security MCP Server (goplus-mcp)**](https://github.com/GoPlusSecurity/goplus-mcp) | 合约蜜罐/貔貅检测与授权安全防护 | `MCP Server` | 前沿追踪 | ⭐ 7<br><sub>2025-05-29</sub> | GoPlus 官方推出的 Web3 安全 Model Context Protocol (MCP) Server，赋予 AI Agent 原生调用多链代币安全审计、貔貅盘识别与地址风控的能力。<br><sub>💡 将复杂的代币貔貅检测、地址黑产关联核查、NFT 欺诈评估与钓鱼网站识别封装为标准 MCP 工具，使智能体在分析聪明钱买入信号时自动执行前置验毒。</sub> | `执行 npm install -g goplus-mcp，并在 Claude Desktop、Cursor 或自定义 Agent 的 mc…` |
| 17 | [**Honeypot Detector MCP (honeypot-detector-mcp)**](https://github.com/kukapay/honeypot-detector-mcp) | AI 智能体链上监控与情报聚合 | `MCP Server` | 前沿追踪 | ⭐ 3<br><sub>2025-06-14</sub> | 面向 Ethereum、BSC 与 Base 等 EVM 网络的合约蜜罐/貔貅风险检测 MCP Server，协助 AI 投研助手自动化筛查无法卖出或暗藏极端税率的恶意代币。<br><sub>💡 自动向 AI 输出代币是否为蜜罐（布尔判定）、综合风险等级、买入/卖出/转账税率及代理合约开源验证状态的结构化 Markdown 报告。</sub> | `克隆仓库后使用 uv run 启动 stdio MCP 服务，挂载至 Claude Desktop 或自定义链上投研 Agent 作为交易…` |
| 18 | [**Awesome OSINT Blockchain Analysis**](https://github.com/aaarghhh/awesome_osint_blockchain_analysis) | AI 智能体链上监控与情报聚合 | `Awesome List` | 进阶扩展 | ⭐ 376<br><sub>2026-11-02</sub> | 专注于区块链开源情报（OSINT）、链上取证溯源、内部老鼠仓簇（Insider Clusters）识别与女巫地址关联图谱调查的工具及方法论精选索引。<br><sub>💡 系统梳理跨链区块浏览器、实体聚类图谱可视化（如 Bubblemaps）、黑客资金追踪取证、反洗钱 OSINT 检索技巧与开源分析框架。</sub> | `直接在线查阅 README 分类索引，按调查链路（地址溯源 -> 筹码气泡图 -> 跨链桥追踪 -> 社交媒体交叉核验）选用配套工具。` |
| 19 | [**Handi-Cat Solana Wallet Tracker**](https://github.com/DracoR22/handi-cat_wallet-tracker) | 开源 EVM/Solana 钱包异动监控 Bot | `GitHub Repo` | 进阶扩展 | ⭐ 208<br><sub>2026-02-17</sub> | 基于 TypeScript、Prisma 与 @solana/web3.js 构建的开源 Solana 钱包跟单监控 Telegram Bot，深度覆盖 Raydium、Jupiter 与 Pump.fun 交易解析。<br><sub>💡 针对 Solana 高频 Meme 与 DEX 交易场景深度解析 CPI 嵌套指令，告警卡片自动附带成交市值计算以及 DexScreener、GMGN 等看盘链接。</sub> | `克隆仓库后执行 npm install，配置 PostgreSQL 数据库连接（Prisma migrate）与 Solana RPC 及…` |
| 20 | [**Revoke.cash Approval Exploit List**](https://github.com/RevokeCash/approval-exploit-list) | 合约蜜罐/貔貅检测与授权安全防护 | `GitHub Repo` | 进阶扩展 | ⭐ 18<br><sub>2026-12-25</sub> | 由 Revoke.cash 维护的开源智能合约授权漏洞与历史攻击合约地址数据库，支撑钱包授权漏洞体检器（Exploit Checker）的核心威胁情报匹配。<br><sub>💡 按事件维度结构化记录跨链历史被黑合约地址、攻击时间、损失规模与参考报告，可直接用于对监控地址池进行潜在历史授权敞口扫描。</sub> | `克隆或通过 GitHub Raw API 拉取 exploits/ 目录下的 JSON/Markdown 清单，与目标钱包活跃 Allow…` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] AI Agent + MCP 实时链上风控协同：通过 GoPlus MCP、Whale Tracker MCP 等协议，使大模型智能体在捕获巨鲸异动瞬间自动完成合约蜜罐验毒与交易对手方背景尽调。
- [ ] 反分仓与反洗钱图神经网络（GNN）聚类：针对聪明钱高频使用临时中转钱包、隐私池与跨链意图协议拆分仓位的趋势，发展多跳时序图聚类与跨链资金流归因算法。
- [ ] EIP-7702 账户抽象下的新型授权风险审计：随着 EOA 钱包支持委托合约代码执行，传统 ERC-20 Allowance 监控正向委托字节码白名单校验与批量会话密钥回收演进。
- [ ] 基于本地轻量级 EVM/SVM 执行器的毫秒级前置交易模拟：利用 Rust revm 与 Solana 本地状态分叉，在告警推送前动态模拟“买入—区块推进—卖出”全链路以识别延时触发型动态貔貅盘。
- [ ] 链上老鼠仓簇（Insider Clusters）与捆绑交易（Bundled Launches）识别：围绕 Solana Jito Bundle 与 EVM 创世区块狙击行为，构建早期筹码集中度与同源资金分发可视化预警。
- [ ] 开放可验证标签协议（Open Attestation Labels）：利用 EAS（Ethereum Attestation Service）等链上证明标准构建去中心化、可溯源且防篡改的公共风险地址与实体标签共享网络。

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
