# 12. 智能合约安全路线图、CTF 靶场 (Damn Vulnerable DeFi) 与合集

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=web3-security-awesome) · [📥 待补充留空区](../BACKLOG.md)

> 系统梳理从零基础进阶为顶级 Web3 白帽安全研究员的实战成长路线图、经典与高阶 CTF 夺旗靶场（Damn Vulnerable DeFi、Ethernaut、Capture the Ether、QuillCTF、Paradigm CTF）、权威漏洞分类与审计标准（SWC、OWASP Top 10、SCSVS）以及全景开源安全合集与前沿 AI 审计评测基准。

**本专题统计**：收录 **13** 条精选资源 ｜ GitHub 累计 **15,785** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 一、Web3 智能合约安全研究演进脉络
智能合约一旦部署上链即具备不可篡改与直接托管高价值加密资产的双重属性，使得微小代码缺陷往往演变为系统性金融风险。当代顶级 Web3 白帽安全研究员的能力模型，已从早期单一的 Solidity 语法缺陷排查（如算术溢出、基础重入），全面演进为涵盖 **EVM 底层字节码分析、复杂 DeFi 经济模型博弈、跨协议可组合性风险验证以及 AI 辅助形式化审计** 的复合型防御工程体系。

### 二、三大核心能力支柱与资源版图
1. **阶梯式实战 CTF 靶场与历史复现沙箱**：以 **The Ethernaut** 和 **Capture the Ether** 为代表的经典入门靶场奠定了合约存储槽布局、上下文委派调用（`delegatecall`）与链上伪随机性弱点的底层直觉；**Damn Vulnerable DeFi** 与 **QuillCTF** 进一步引入闪电贷放大、AMM 价格预言机操纵、治理投票劫持与 ERC4626 首存通胀等多合约耦合金融场景；而 **DeFiHackLabs** 与 **Paradigm CTF** 则依托 Foundry 主网分叉（Mainnet Forking）将真实链上历史事件与极限密码学挑战转化为本地隔离的白帽防御演练场。
2. **标准化弱点分类学与合规审计基线**：**SWC Registry（EIP-1470）** 构建了对齐传统 CWE 的基础弱点词典，**ConsenSys 最佳实践** 确立了防御性设计模式，而 **OWASP Smart Contract Top 10** 与 **SCSVS** 则顺应现代协议复杂度，将业务逻辑不变量破坏、权限治理失控与跨链通信验证纳入企业级合规审计清单。
3. **全景知识图谱与智能化审计前沿**：**awesome-ethereum-security**、**awesome-solidity** 与 **Immunefi Web3 Security Library** 串联起静态分析、模糊测试（Fuzzing）与白帽成长路线；**Solodit** 聚合数万份公开审计报告提供交叉检索支撑；同时，**Trail of Bits Agent Skills** 与 **EVMbench** 标志着智能合约安全正加速迈入“人机协同智能体审查 + 属性不变性自动验证”的新纪元。

## ⚡ 实操落地路线

1. 筑牢 EVM 与 Solidity 底层根基：依托 Awesome Solidity 与 EVM Puzzles 掌握存储槽分配、调用栈上下文、ABI 编码规范及编译器安全特性。
2. 攻克原子级合约漏洞靶场：在本地 Foundry 环境通关 The Ethernaut、Capture the Ether 与 DeFiVulnLabs，建立对 SWC 标准弱点的代码级识别直觉。
3. 进阶复杂 DeFi 组合协议攻防：系统演练 Damn Vulnerable DeFi 与 QuillCTF，深入推演闪电贷放大、预言机价格操纵、治理劫持及跨合约状态不一致风险。
4. 复盘历史真实案例与对标审计标准：结合 DeFiHackLabs 本地分叉复现脚本与 Solodit 历史高危报告，按照 OWASP Top 10 与 SCSVS 核查矩阵建立规范审计流程。
5. 迈向高阶不变性验证与授权白帽实战：通过 Paradigm CTF 与 Curta CTF 锤炼极限边界推导能力，结合模糊测试与 AI 审计技能包参与公开竞争性审计及合法白帽赏金计划。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    A["阶段一：语言与 EVM 底层根基"] --> B["阶段二：原子级合约漏洞靶场"]
    B --> C["阶段三：复杂 DeFi 组合协议演练"]
    C --> D["阶段四：真实事件复盘与标准审计"]
    D --> E["阶段五：顶级夺旗与 AI 协同防御"]
    A --- A1["Awesome Solidity / EVM Puzzles"]
    B --- B1["The Ethernaut / Capture the Ether"]
    B --- B2["DeFiVulnLabs / Not So Smart Contracts"]
    C --- C1["Damn Vulnerable DeFi / QuillCTF"]
    D --- D1["SWC Registry / OWASP Top 10 / SCSVS"]
    D --- D2["DeFiHackLabs / Solodit / Cyfrin Course"]
    E --- E1["Paradigm CTF / Curta CTF"]
    E --- E2["Trail of Bits Skills / EVMbench"]
```

## 📚 精选索引表（共 13 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**Awesome Solidity**](https://github.com/bkrem/awesome-solidity) | 精选 Awesome 合集与路线图 | `Awesome List` | 必看核心 | ⭐ 7.08k<br><sub>2026-12-06</sub> | Solidity 智能合约开发与安全工程权威精选列表，全面覆盖标准安全合约库、开发测试框架、静态/动态分析器与进阶教程。<br><sub>💡 高星经典的 Solidity 全生态资源目录，不仅涵盖 OpenZeppelin、Solady 等经过严苛审计的基础库，还专门开辟了安全审计工具、形式化验证器、语言规范与开发测试框架的完整…</sub> | `通过 GitHub 仓库分类目录检索经社区验证的标准合约库、编译器工具与安全插件。` |
| 2 | [**The Ethernaut (OpenZeppelin)**](https://github.com/OpenZeppelin/ethernaut) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 必看核心 | ⭐ 2.35k<br><sub>2026-12-24</sub> | OpenZeppelin 官方维护的 Web3/Solidity 闯关式安全夺旗靶场，通过拆解存在典型缺陷的示范合约培养底层安全直觉。<br><sub>💡 Web3 安全研究员入门必刷的经典交互式靶场，30 余道渐进式关卡系统覆盖重入攻击、访问控制缺失、delegatecall 存储槽冲突、tx.origin 钓鱼、EVM 原始字节码构造与代…</sub> | `访问 https://ethernaut.openzeppelin.com 连接测试网交互，或克隆仓库通过 yarn install &&…` |
| 3 | [**Awesome Ethereum Security**](https://github.com/crytic/awesome-ethereum-security) | 精选 Awesome 合集与路线图 | `Awesome List` | 必看核心 | ⭐ 1.48k<br><sub>2024-08-20</sub> | 由 Trail of Bits 团队维护的以太坊与 EVM 智能合约安全工具、审计报告、靶场及学术研究全景精选合集。<br><sub>💡 以太坊安全领域最权威的精选索引合集，系统整理了静态分析、模糊测试（Fuzzing）、符号执行、形式化验证、字节码反编译工具、CTF 靶场、主流审计机构公开报告库及前沿学术文献。</sub> | `直接在线浏览 README 分类导航，按学习阶段检索对应的开源审计工具链与权威文献。` |
| 4 | [**Smart Contract Weakness Classification (SWC Registry)**](https://github.com/SmartContractSecurity/SWC-registry) | 漏洞分类标准与审计规范 | `Guide` | 必看核心 | ⭐ 901<br><sub>2024-08-06</sub> | 对标传统网络安全 CWE 体系构建的智能合约弱点分类注册表，为 Solidity 与 EVM 常见安全缺陷提供统一的标准化命名、案例与修复规范。<br><sub>💡 对应 EIP-1470 规范建立了 SWC-100 至 SWC-136 共 37 项基础智能合约弱点分类，每项条目均包含 CWE 映射关系、漏洞成因描述、安全修复指南与标准测试合约样本，是…</sub> | `直接查阅仓库 Markdown 文档库（entries/ 目录）或作为自动化合约扫描规则集的分类参考基准。` |
| 5 | [**OWASP Smart Contract Top 10**](https://github.com/OWASP/www-project-smart-contract-top-10) | 漏洞分类标准与审计规范 | `Guide` | 必看核心 | ⭐ 96<br><sub>2026-06-22</sub> | OWASP 基金会官方发布的智能合约十大核心安全风险标准文档，弥补早期 SWC 在现代 DeFi 复杂经济与逻辑风险分类上的空白。<br><sub>💡 基于真实链上被盗事件与公开审计统计数据动态更新，系统定义访问控制不当、价格预言机操纵、业务逻辑缺陷、输入校验缺失、重入攻击与闪电贷风险等十大首要威胁、攻击场景及防御设计清单。</sub> | `访问官方 GitHub 仓库或 OWASP 项目主页查阅最新年度 Top 10 风险定义与企业审计对照指南。` |
| 6 | [**Capture the Ether (Foundry Port)**](https://github.com/RareSkills/capture-the-ether-foundry) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 必看核心 | ⭐ 94<br><sub>2024-08-24</sub> | 经典以太坊安全夺旗游戏 Capture the Ether 的现代化 Foundry 本地训练移植库，聚焦链上随机性弱点、哈希碰撞与 EVM 状态机制。<br><sub>💡 将以太坊早期最经典的密码学与智能合约安全闯关游戏 Capture the Ether 完整迁移至现代 Foundry 框架，分为热身、彩票随机数、算术边界与账户机制四大专题，无需依赖旧版测…</sub> | `git clone https://github.com/RareSkills/capture-the-ether-foundry.git…` |
| 7 | [**Not So Smart Contracts**](https://github.com/crytic/not-so-smart-contracts) | 漏洞分类标准与审计规范 | `GitHub Repo` | 强烈推荐 | ⭐ 2.22k<br><sub>2023-02-24</sub> | Trail of Bits 开源的真实智能合约常见漏洞代码标本库与反模式参考集，兼具审计人员学习与安全扫描工具基准测试价值。<br><sub>💡 由顶级安全公司 Trail of Bits 基于真实审计发现整理，按错误接口实现、强制以太币注入、重入、抢跑交易（Front-running）、拒绝服务（DoS）等分类提供缺陷合约、真实案…</sub> | `克隆仓库后结合 Slither 或 Echidna 对各漏洞子目录下的示范合约运行自动化安全扫描与修复验证。` |
| 8 | [**Smart Contract Security Verification Standard (SCSVS)**](https://github.com/ComposableSecurity/SCSVS) | 漏洞分类标准与审计规范 | `Framework` | 强烈推荐 | ⭐ 513<br><sub>2026-05-20</sub> | 面向协议架构师与专业审计团队的智能合约全生命周期安全验证标准与结构化审计检查框架。<br><sub>💡 借鉴 OWASP ASVS 体系打造的模块化合约安全核查矩阵，涵盖架构治理、升级代理、访问权限、代币标准兼容性、外部预言机集成、跨链桥通信与密钥管理等十余个领域的精细化核验条目。</sub> | `克隆仓库并导入 Markdown/清单模板，用于规范项目内部上线前自查与第三方白帽安全审计流程。` |
| 9 | [**QuillCTF (Quill-CTFs)**](https://github.com/Quillhash/Quill-CTFs) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 强烈推荐 | ⭐ 57<br><sub>2023-08-23</sub> | QuillAudits 官方开源的系列智能合约安全 CTF 赛题仓库，专为锻炼白帽审计师发现隐蔽业务逻辑漏洞与编写本地验证脚本而设计。<br><sub>💡 由知名安全审计团队 QuillAudits 基于真实审计案例提炼的系列 CTF 挑战合集，涵盖精细化权限绕过、只读重入、签名重放、自定义存储指针覆盖等中高级合约逻辑漏洞。</sub> | `克隆仓库后按各挑战子目录中的 Foundry/Hardhat 测试配置在本地沙箱编写验证脚本（forge test）。` |
| 10 | [**ConsenSys Ethereum Smart Contract Best Practices**](https://github.com/Consensys/smart-contract-best-practices) | 漏洞分类标准与审计规范 | `Guide` | 强烈推荐 | ⭐ 25<br><sub>2025-03-28</sub> | 由 ConsenSys Diligence 维护的以太坊智能合约防御性设计模式、已知攻击向量与工程安全最佳实践指南。<br><sub>💡 以太坊生态历史最悠久、引用最广的防御性编程圣经，详细阐释 Checks-Effects-Interactions（检查-生效-交互）、Pull over Push（拉取式支付）、速率限制、…</sub> | `在线阅读文档站点或克隆仓库查阅 docs/ 目录下的攻击向量与防御设计模式章节。` |
| 11 | [**Curta CTF**](https://curta.wtf) ([GitHub](https://github.com/waterfall-mkt/curta.wtf)) | 实战 CTF 靶场与演练场 | `Platform` | 前沿追踪 | ⭐ 12<br><sub>2025-09-23</sub> | 部署于以太坊与 Base 网络的链上永续高阶密码学与 EVM 夺旗竞技平台，支持安全研究员无许可发布与验证硬核合约谜题。<br><sub>💡 创新的全链上无许可 CTF 协议，社区顶尖研究员可持续发布关于位运算优化、零知识验证、MEV 机制与极端 EVM 边缘特性的链上谜题合约，所有解题验证均由链上状态机自动裁决。</sub> | `访问 https://curta.wtf 浏览链上谜题字节码/源码，在本地 Foundry 验证解法后提交解答证明。` |
| 12 | [**EVM Puzzles**](https://github.com/fvictorio/evm-puzzles) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 进阶扩展 | ⭐ 849<br><sub>2023-08-04</sub> | 专注于以太坊虚拟机（EVM）底层字节码与操作码执行机制的交互式解谜靶场，要求构造精确交易参数使字节码顺利执行且不发生回退。<br><sub>💡 不提供 Solidity 高级源码，直接给出原始 EVM 操作码（Opcodes）序列，训练安全研究员掌握栈操作、内存偏移、JUMPDEST 跳转约束与交易上下文指令的逆向推导能力。</sub> | `git clone https://github.com/fvictorio/evm-puzzles.git && cd evm-puzz…` |
| 13 | [**Paradigm CTF 2023**](https://github.com/paradigmxyz/paradigm-ctf-2023) | 实战 CTF 靶场与演练场 | `GitHub Repo` | 进阶扩展 | ⭐ 100<br><sub>2026-10-20</sub> | 顶级加密研究机构 Paradigm 举办的高阶区块链安全竞赛官方开源赛题与沙箱基础设施，代表行业前沿安全研究难度标杆。<br><sub>💡 汇聚全球顶尖白帽极客的高难度夺旗赛官方开源题库与评测容器架构，题目深度融合复杂 DeFi 数学不变量、EVM 底层边界行为与椭圆曲线密码学挑战。</sub> | `克隆仓库后使用内置 Docker 环境启动本地隔离链与验证基础设施进行离线解题研究。` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] AI 安全审计智能体与评测基准演进：持续追踪 EVMbench 及 Trail of Bits Agent Skills 在复杂多合约业务逻辑漏洞发现与自动补丁验证中的能力突破。
- [ ] 账户抽象与新型底层提案安全靶场（EIP-4337 / EIP-7702）：关注围绕智能账户委托签名、Paymaster 燃气赞助及会话密钥权限边界的新一代实战挑战。
- [ ] 异构多虚拟机安全演练生态（SVM / MoveVM / CairoVM）：从 EVM 经典靶场向 Solana、Sui/Aptos 及零知识证明电路（ZK Circuits）漏洞分类学与实战靶场延伸。
- [ ] 属性驱动模糊测试（Stateful Fuzzing）与轻量级形式化验证普及：Foundry Invariant Testing、Medusa 与符号执行工具 Halmos 在日常安全演练中的标准化集成。
- [ ] 可定制流动性钩子（如 Uniswap v4 Hooks）与意图驱动（Intents）架构审计：针对高自由度外部回调、跨链清算器（Solvers）及重质押（Restaking）协议的新型经济博弈风险模型。
- [ ] 运行时链上不变量断言（On-chain Assertions）与主动防御机制：从部署前静态审计向协议级实时异常状态阻断与白帽合规应急演练体系演进。

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
