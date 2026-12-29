# 08. AI 辅助智能合约安全审计、漏洞基准 (EVMbench) 与 Skills

[← 返回主索引](../README.md) · [📋 全量扁平索引](../INDEX.md) · [🌐 在线可视化门户](https://rosenfff.github.io/awesome-web3-onchain-security-ai/#cat=ai-smart-contract-auditing) · [📥 待补充留空区](../BACKLOG.md)

> 聚焦大语言模型（LLM）与静态程序分析、形式化验证深度融合的智能合约安全审计前沿生态，全面涵盖 EVMbench / SmartBugs / Web3Bugs 权威漏洞评测基准、GPTScan / LLM4Vuln / PropertyGPT 等神经-符号联合审计研究、Trail of Bits / Pashov / Veridise 专家级 Agent Skills 与 Slither/Wake MCP Server，以及 WeAudit 与 Solidity Visual Developer 等白帽协同审计工具链。

**本专题统计**：收录 **16** 条精选资源 ｜ GitHub 累计 **6,626** Stars ｜ 预留追踪槽位 **6** 个

## 🧭 专题深度综述与选型指南

### 范式跃迁：从规则静态扫描到“神经-符号”协同智能体审计

智能合约一旦部署上链即直接承载高价值加密资产，传统安全审计长期面临“静态工具误报高、难以理解跨合约金融逻辑”与“纯人工专家审计周期长、成本高昂”的双重瓶颈。近年来，以大语言模型（LLM）、静态程序分析（AST/CFG/DFG）、形式化验证及智能体技能协议（Agent Skills & MCP）深度融合为特征的 **AI 辅助智能合约安全审计** 实现了跨越式演进：

1. **神经-符号联合分析（Neuro-Symbolic Auditing）破除大模型幻觉**
   单纯依赖 Prompt 扫描合约往往产生极高误报。以 **GPTScan**（ICSE'24）、**PropertyGPT**（NDSS'25）与 **SmartInv**（S&P'24）为代表的学术与工程突破，确立了“LLM 负责高层业务语义、不变量合成与场景推断 + 静态数据流/形式化证明器负责确定性可达性验真”的黄金架构；而 **Hound** 等认知型审计 Agent 则引入自适应代码知识图谱与假设迭代机制，逼近资深白帽的多轮推演能力。

2. **MCP Server 与专家级 Agent Skills 重塑审计工作台**
   借助 **Slither MCP** 与 **Wake MCP**，Claude Code、Cursor 等智能体不再依赖脆弱的文本匹配，而是直接调用编译器中间表示（IR）追踪跨合约调用链与存储槽布局。同时，**Trail of Bits**、**Pashov Audit Group** 与 **Veridise** 等一线安全机构纷纷开源实战 **Agent Skills**，将状态变更入口梳理、差异化审查、模糊测试构建与误报过滤 SOP 注入智能体，配合 **Solodit** 历史漏洞库 RAG 检索，大幅提升预审计覆盖率。

3. **从单文件数据集迈向容器化沙箱基准（EVMbench & ScaBench）**
   评测体系已从早期的语法级漏洞集（**SmartBugs**），升级至源自 Code4rena 等真实协议的复杂逻辑缺陷库（**Web3Bugs**、**LLM4Vuln**），并演进为 **OpenAI 与 Paradigm 联合推出的 EVMbench** 及 **ScaBench**——在受控本地 EVM 容器沙箱中自动化考核智能体“漏洞检测、补丁修复与安全验证”的端到端实战水平，搭配 **WeAudit** 与 **Solidity Visual Developer** 等 IDE 插件，构建起“AI 前置排雷 + 确定性工具验真 + 人类专家终审”的现代纵深防御体系。

## ⚡ 实操落地路线

1. 攻击面测绘与入口盘点：利用 Solidity Visual Developer 与 Trail of Bits entry-point-analyzer Skill 自动梳理合约继承拓扑、权限修饰角色、资产流转路径及外部状态变更入口。
2. 静态基线扫描与程序结构注入：通过 Slither MCP 或 Wake MCP 提取 AST/SlithIR 调用图与存储槽布局，先行排查已知反模式并为大模型提供编译器级精确上下文。
3. 专家 Skills 引导与 RAG 语义审计：挂载 Trail of Bits / Pashov / Veridise 审计 Skills，结合 Solodit 历史相似协议漏洞库检索，驱动认知型 Agent（如 Hound）针对跨合约业务逻辑发起多轮假设推演。
4. 神经-符号交叉验证与不变量测试：借助 GPTScan 静态可达性过滤或 PropertyGPT / SmartInv 自动生成形式化不变量，联动 Foundry / Echidna 模糊测试在本地隔离沙箱中严格剔除大模型幻觉误报。
5. 白帽专家复核与沙箱基准回归：审计师在 VS Code WeAudit 中逐行核验高危逻辑隐患、编写修复补丁，并依托 EVMbench / ScaBench 容器化评测框架持续度量审计管线的检出率与补丁安全性。

## 🗺️ 领域生态图谱

```mermaid
flowchart LR
    A["待审合约源码与白皮书文档"] --> B["IDE 可视化测绘 (WeAudit / Solidity Visual Developer)"]
    A --> C["静态分析与 MCP 层 (Slither MCP / Wake)"]
    C --> D["AI 审计智能体与专家 Skills (Trail of Bits / Pashov / Veridise)"]
    E["历史审计报告 RAG 知识库 (Solodit / Web3Bugs)"] --> D
    D --> F["神经-符号推理与不变量合成 (GPTScan / PropertyGPT / Hound)"]
    F --> G["本地沙箱验证与基准评测 (Foundry / Echidna / EVMbench)"]
    B --> H["白帽专家终审复核与合规补丁交付"]
    G --> H
```

## 📚 精选索引表（共 16 条）

| # | 名称与链接 | 子分类 | 类型 | 推荐度 | Stars / 更新 | 核心简介与亮点 | 快速上手 / 安装 |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | [**SmartBugs**](https://github.com/smartbugs/smartbugs) | 评测基准与漏洞数据集 | `Framework` | 必看核心 | ⭐ 688<br><sub>2026-12-11</sub> | 以太坊 Solidity 智能合约自动化漏洞分析领域的经典标准执行与基准评测框架，提供可插拔的容器化多引擎调度与统一报告解析能力，是对比传统静态分析工具与 AI 混合审计系统的核心基础设施。<br><sub>💡 统一封装 Slither、Mythril、Securify 等数十种分析工具的 Docker 化调度管线，支持标准化输出解析与大规模并行评测对比。</sub> | `安装 Python 与 Docker 后克隆仓库，通过 ./smartbugs -t slither -f samples/*.sol 一…` |
| 2 | [**EVMbench**](https://github.com/paradigmxyz/evmbench) | 评测基准与漏洞数据集 | `Framework` | 必看核心 | ⭐ 476<br><sub>2026-10-22</sub> | OpenAI 与 Paradigm 联合开源的智能合约安全 AI Agent 权威评测框架与基准，基于真实历史高危审计案例构建本地隔离 EVM 沙箱，以确定性状态回放定量评估前沿大模型发现逻辑漏洞与生成安全修复补丁的实战水平。<br><sub>💡 源自 Code4rena 等真实公开审计的百余个高危漏洞样本；提供容器化本地确定性 EVM 评测沙箱，覆盖漏洞检测（Detect）、补丁修复（Patch）与沙箱验证三大核心维度。</sub> | `克隆仓库并配置 Docker 与本地 EVM 运行环境：git clone https://github.com/paradigmxyz/…` |
| 3 | [**GPTScan**](https://github.com/GPTScan/GPTScan) | 大模型+静态分析联合审计引擎 | `Security Tool` | 必看核心 | ⭐ 112<br><sub>2024-12-11</sub> | 发表于 ICSE 2024 的代表性“大模型 + 静态程序分析”联合智能合约逻辑漏洞检测工具，不做昂贵微调即可实现高精度逻辑缺陷识别与极低误报率，开创了神经-符号协同合约审计的工程范式。<br><sub>💡 将复杂逻辑漏洞创新拆解为代码层面的“场景（Scenario）”与“属性（Property）”交由 GPT 语义识别，再通过静态数据流与调用可达性分析严格剔除幻觉误报。</sub> | `克隆仓库后安装 Python 依赖与静态分析前端，配置 LLM API Key 即可对 Solidity 项目执行场景-属性双阶段扫描。` |
| 4 | [**LLM4Vuln (UniVul Framework)**](https://arxiv.org/abs/2401.16185) | 评测基准与漏洞数据集 | `Guide` | 必看核心 | —<br><sub>2024-2025 / Paper &…</sub> | 系统解耦并增强大语言模型漏洞推理能力的统一评测框架与奠基性研究，涵盖 Solidity 等真实未见漏洞样本，揭示了裸大模型在安全审计中的能力边界，并指明了结合 RAG 知识增强与程序上下文提取的架构演进路径。<br><sub>💡 提出 UniVul 跨语言/Solidity 评测集，首次通过控制变量法定量解耦“知识检索（RAG）、上下文感知、提示词范式与模型推理”四大维度对漏洞挖掘的实际贡献。</sub> | `阅读 arXiv:2401.16185 论文获取完整解耦评估架构、Prompt 工程范式与 RAG 漏洞知识库构建指南。` |
| 5 | [**Web3Bugs**](https://github.com/ZhangZhuoSJTU/Web3Bugs) | 评测基准与漏洞数据集 | `Data/API` | 强烈推荐 | ⭐ 1.82k<br><sub>2025-06-19</sub> | 源自 ICSE 顶会研究的真实 Web3 协议漏洞深度剖析与基准数据集，从 Code4rena 等公开审计报告中提炼出高价值功能性与金融机制缺陷，是训练和检验大模型深层业务逻辑推理能力的优质语料库。<br><sub>💡 系统梳理了传统静态规则难以捕获的复杂业务逻辑、价格预言机操纵与经济模型缺陷，附带详尽的漏洞成因分类学与真实项目上下文。</sub> | `访问仓库查阅按协议与漏洞机理分类的真实案例库及配套论文《Demystifying Exploitable Bugs in Smart Co…` |
| 6 | [**Pashov Audit Group Skills**](https://github.com/pashov/skills) | AI 审计 Skills 与 MCP Server | `Agent Skill` | 强烈推荐 | ⭐ 1.37k<br><sub>2026-12-28</sub> | 知名 Web3 安全团队 Pashov Audit Group 开源的 Solidity/EVM 智能合约专家级审计 Skills 库，指导 AI 智能体执行多轮深度逻辑排查、跨合约权限与资产核算检查，并遵循严苛的证据门槛过滤低质量误报。<br><sub>💡 沉淀自数百次真实 DeFi 协议审计经验的多通道扫描方法论，内置结构化威胁建模、假阳性自我质疑剔除以及 Echidna/Medusa 属性模糊测试生成技能。</sub> | `将仓库中的技能文件导入 Claude Code、Cursor 或 Codex 智能体配置目录，按多阶段指令对 EVM 合约仓库执行系统化预…` |
| 7 | [**Solidity Visual Developer**](https://github.com/ConsenSysDiligence/vscode-solidity-auditor) | 静态分析底座、知识库与 IDE 审计插件 | `Security Tool` | 强烈推荐 | ⭐ 599<br><sub>2024-06-24</sub> | 智能合约白帽审计师装机必备的 VS Code 可视化安全审计扩展（原名 Solidity Visual Auditor），以直观的访问控制着色、状态突变标记与架构拓扑生成能力，大幅加速人工专家对 AI 审计线索的复核效率。<br><sub>💡 为状态变量修改、外部合约调用与权限修饰器提供醒目安全语义着色；深度集成 Surya 可一键渲染交互式调用图、继承 UML 图及函数可变性攻击面概览。</sub> | `在 VS Code 扩展市场搜索安装 Solidity Visual Developer（tintinweb.solidity-visua…` |
| 8 | [**WeAudit (VS Code Extension)**](https://github.com/trailofbits/vscode-weaudit) | 静态分析底座、知识库与 IDE 审计插件 | `Security Tool` | 强烈推荐 | ⭐ 250<br><sub>2026-12-27</sub> | Trail of Bits 研发并开源的 VS Code 协同代码安全审计插件，专门解决人机协同审计过程中的代码审查覆盖率管理、可疑线索内联批注、多人发现去重及标准化审计报告生成痛点。<br><sub>💡 支持文件/代码片段已审状态标记、多人审计笔记合并、每日已审代码行数（LOC）进度追踪，以及一键将确认的漏洞条目预填充生成规范化 GitHub/GitLab Issues。</sub> | `在 VS Code 扩展市场搜索安装 WeAudit（trailofbits.weaudit），在审计工作区侧边栏开启审计书签与覆盖率追踪…` |
| 9 | [**SmartBugs Curated**](https://github.com/smartbugs/smartbugs-curated) | 评测基准与漏洞数据集 | `Data/API` | 强烈推荐 | ⭐ 166<br><sub>2024-06-16</sub> | 经过人工精细校验并带有行级漏洞位置真值标注的 Solidity 智能合约基准数据集（与近 4.7 万份真实链上合约集 smartbugs-wild 互补），被学术界与安全团队广泛用于自动化审计工具的基线回归评测。<br><sub>💡 遵循 DASP 10 漏洞分类标准，对重入、访问控制、算术溢出、时间戳依赖等典型漏洞提供精确到行号（@vulnerable_at_lines）的人工真值标注。</sub> | `可直接作为 Git 子模块引入审计评测工程，用于计算静态扫描器与 LLM 审计模型的行级精确率（Precision）与召回率（Recall…` |
| 10 | [**ScaBench**](https://github.com/scabench-org/scabench) | 评测基准与漏洞数据集 | `Framework` | 强烈推荐 | ⭐ 119<br><sub>2025-10-04</sub> | 面向现代 AI 智能合约审计 Agent 的实战安全评测基准套件，精选近期公开审计项目中的真实高危与中危业务逻辑漏洞，用于客观衡量大模型工具链在复杂协议仓库上的综合审计效能。<br><sub>💡 聚焦近期真实审计竞赛中的多合约复杂交互漏洞，配套标准化评分流水线，专为评估新一代自主 AI 审计智能体的真实检出率与误报控制而设计。</sub> | `通过 git clone https://github.com/scabench-org/scabench 获取基准任务集与自动化评分脚本。` |
| 11 | [**Solodit**](https://solodit.cyfrin.io) | 静态分析底座、知识库与 IDE 审计插件 | `Platform` | 强烈推荐 | —<br><sub>Active</sub> | 由 Cyfrin 打造并免费开放的 Web3 智能合约安全审计发现与漏洞知识聚合平台，汇集全行业真实公开审计报告与高危案例清单，已成为 AI 审计智能体构建检索增强生成（RAG）知识底座与人工审计对标核查的核心数据枢纽。<br><sub>💡 聚合 Code4rena、Sherlock、Spearbit、Trail of Bits、Cyfrin 等数十家顶尖平台与机构的数万份结构化历史漏洞报告，支持按协议类型、严重等级与漏洞标签…</sub> | `直接通过 Web 端检索历史协议相似漏洞，或配合社区开源的 solodit-mcp 将实时漏洞案例检索能力注入 Claude Code /…` |
| 12 | [**Hound**](https://github.com/scabench-org/hound) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 879<br><sub>2026-09-17</sub> | 深度模拟人类资深白帽认知过程的开源 AI 安全审计智能体，摒弃浅层单次 Prompt 扫描，依托动态演进的代码知识图谱与“安全假设-证据追踪-置信度修正”循环挖掘多合约交互逻辑缺陷。<br><sub>💡 自主构建自适应系统架构与资金流知识图谱；采用“轻量斥候模型广度测绘 + 深度推理模型假设验证”的双层置信度迭代工作流。</sub> | `克隆仓库并配置多模型 API 后，通过命令行针对目标合约目录初始化知识图谱构建与多轮自主假设审计任务。` |
| 13 | [**PropertyGPT**](https://github.com/Pr0pertyGPT/PropertyGPT) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 71<br><sub>2024-07-11</sub> | 亮相 NDSS 顶会的检索增强（RAG）智能合约形式化验证属性生成系统，解决了形式化验证长期依赖人工手写复杂规约的痛点，实现了大模型自然语言语义理解与形式化数学证明的有机结合。<br><sub>💡 利用向量检索从已有专家审计规范中提取相似属性模式，自动为待审合约生成可编译、可验证的形式化不变量、前置与后置条件，并接入证明器闭环验证。</sub> | `参照仓库说明配置向量知识库、Solidity 编译环境与形式化验证后端，自动化生成合约安全属性规约。` |
| 14 | [**SmartInv**](https://github.com/columbia/SmartInv) | 大模型+静态分析联合审计引擎 | `Security Tool` | 前沿追踪 | ⭐ 49<br><sub>2024-11-14</sub> | 哥伦比亚大学发表于 IEEE S&P 2024 的多模态智能合约不变量推理框架，通过融合代码语义与文档意图自动推断关键业务不变量，有效检出传统基于固定模式匹配无法触及的深层实现漏洞。<br><sub>💡 采用 Tier of Thought (ToT) 分层思维链联合推理合约源代码与自然语言注释/文档，能够识别跨函数与跨合约的关键金融安全不变量违背。</sub> | `克隆仓库并配置 Python/PyTorch 环境，运行多模态不变量推断管线检测合约预期行为与代码实现之间的偏差。` |
| 15 | [**Veridise AuditHub Skills**](https://github.com/Veridise/audithub-skills) | AI 审计 Skills 与 MCP Server | `Agent Skill` | 前沿追踪 | ⭐ 24<br><sub>2026-08-18</sub> | 形式化验证安全公司 Veridise 开源的智能合约与零知识证明（ZK）审计 Skills 套件，赋予 AI 智能体系统化调用专业静态分析器、规约引导模糊测试及 ZK 电路安全验证引擎的专业工作流能力。<br><sub>💡 支持驱动 Vanguard（DeFi 静态分析）、OrCa（规约引导模糊测试）及 Picus（零知识证明电路欠约束形式化验证）等高阶安全工具栈。</sub> | `克隆仓库后配合 Veridise AuditHub 工具链加载至 Claude Code 等智能体环境，执行智能合约与 ZK 电路联合安全…` |
| 16 | [**Faro Fino MCP**](https://github.com/italoag/farofino-mcp) | AI 审计 Skills 与 MCP Server | `MCP Server` | 进阶扩展 | ⭐ 1<br><sub>2026-06-15</sub> | 面向 Solidity 与 Vyper 智能合约的聚合型安全审计 MCP Server，在统一协议层整合了多种主流开源静态分析引擎与自定义启发式规则检查，便于 AI 智能体通过一次交互完成多工具交叉印证。<br><sub>💡 单一 MCP 端点同时桥接 Slither、Aderyn 及自定义 Solidity/Vyper 安全模式匹配规则，提供免配环境的完整 Docker 镜像。</sub> | `支持 pip install farofino-mcp 或在 MCP 客户端配置 docker run -i --rm italoag/f…` |

## 📥 未来更新留空区 & 重点追踪方向

以下槽位专门预留给后续迭代与每周定时巡检任务，欢迎通过 Issue 或 PR 补充归档：

- [ ] 可验证沙箱自演进审计智能体：结合 EVMbench / ScaBench 确定性 EVM 执行反馈的强化学习（RLVR）审计 Agent，实现从发现隐患到本地生成 Foundry 防御性验证测试与修复补丁的自动化闭环。
- [ ] 神经-符号形式化验证普及化：类似 PropertyGPT 与 Halmos / Certora 的深度耦合，由推理大模型自动将协议文档自然语言转化为机器可证的形式化不变量规约，大幅降低形式化验证使用门槛。
- [ ] 跨链与零知识证明（ZK）多栈审计 Skills：从 EVM/Solidity 向 Solana (Rust/Anchor)、Move (Sui/Aptos)、Starknet (Cairo) 及 ZK 电路（Circom/Halo2）扩展的多生态 MCP Server 与专业审计技能包。
- [ ] 面向 EIP-7702 / ERC-4337 与意图架构的新型语义检测：针对账户抽象、跨链意图求解器（Solvers）及复杂代理升级存储冲突的 AI 状态机建模与跨合约组合风险防御。
- [ ] CI/CD 持续增量差异化安全审查（Differential AI Review）：在每次 Git PR 提交阶段自动联动静态调用切片与专家级 Agent Skill 执行增量语义审计，将逻辑缺陷拦截在合约部署之前。
- [ ] 审计 MCP 工具链自身的安全隔离与防注入加固：防范异常待审代码仓库通过注释或变量命名对 AI 审计智能体实施间接提示词注入（Prompt Injection），推动上下文安全保护机制成为审计工作台标配。

### ✍️ 手动留空占位槽（可直接复制扩充）

| 名称 | 链接 | 子分类 | 类型 | 一句话亮点 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :-: |
| `<!-- 待补充条目 1 -->` | `https://...` | — | — | — | 🟡 待录入 |
| `<!-- 待补充条目 2 -->` | `https://...` | — | — | — | 🟡 待录入 |
