# 2023-07-13 Daily：发现与作者停点

作者 ownership：当前 07-13 专属对话，只写 07-13 报告及本目录；Books / Learning State / 索引不写。本日不代理 06-27 或 06-30。作者证据不是独立校准。

## 公告恢复

窗口：北京时间 2023-07-12 00:00 至 2023-07-13 00:00，左闭右开；UTC `[2023-07-11T16:00:00Z,2023-07-12T16:00:00Z)`。使用 [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230711160000&to=20230712155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json) 与普通历史 replay，未使用 Catchup。CDX HTTP 200 有 121 条记录（非表头），覆盖 20230711160230～20230712154752，有 11 个摘要组；每个摘要组重放一份。严格按公告三个标题及其 DL 下每个 DT 的第一个 `/abs/` 链接取编号；不重复计入诸如 PDF、其他格式、题内引用或同一 ID 的额外链接。

| 公告标题日期 | 取样 UTC | New / Cross / Replace | 依页面顺序的 ID，以 LF 连接且无末尾 LF 的 SHA-256 |
| --- | --- | --- | --- |
| 07-11 | 20230711160230、20230711164804、20230711165218、20230712001803、20230712001909 | 420 / 57 / 317 | `e04fc11fb513fc122b5bea516799c9b45e9eea47877b56c07493489fba222956` |
| 07-12 | 20230712003249、20230712005228、20230712011726、20230712121747、20230712122906、20230712150423 | 257 / 55 / 161 | `898fca200095536c5fca565db8520c7ee37ec3d979cd28b216d4d52b7b892875` |

[较早的新公告](https://web.archive.org/web/20230712003249id_/https://arxiv.org/list/cs/new)、[主审回放](https://web.archive.org/web/20230712122906id_/https://arxiv.org/list/cs/new)；后者抓取体 936,947 bytes，SHA-256 `db22ec98ff8f75a3098488b13a8dabc575deabf7d54c954eef7e155a61cec7c7`。截至结束边界前，CDX 最后捕获摘要与主审回放相同。用正式公告标题和成员判断已公告，抓取时刻只约束“何时已经可见”，不等每篇实际首次公开时间；arXiv abs 中的 v1 提交时间是另一个字段。所有 473 条 ID 唯一；公告数不是候选数。

## 范围与先公开核对

先以正文 Subjects 中的 12 个登记分类为范围门槛（CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA），剩 186 New、43 Cross、115 Replace，仍是宽范围而非逐条证据队列。对这批看相关标题并用正文主题词回查：语言模型／foundation/GPT/LLM、后训练／PPO/reward/instruction、上下文／ICL/prompt/retrieval/agent、生成／diffusion/3D/video/fusion、运行时／GPU/compiler/tensor/data movement/parallel/kernel/memory、评估／binding/grounding/composition/attribution，另回看可疑新命名，例如 DyCL、TIAM、EgoVLPv2。先排纯应用、传统检索/分类、非模型系统的通用计算、只换任务的数据集，以及缺少具体新机制的榜单。#1～#5 是用于以后抽检的开头排除样本：依次为疾病预测、医疗数字孪生、精神医疗设备预测、金融战略、量能器模拟，不因用到 attention 或生成网络而扩入。#225 是攻击向结果，不传播可用于规避的细节；如需复核限是否有新防御结论。

首批 10 个 New 线索依公告号：#7、#58、#66、#93、#139、#175、#203、#238、#243、#251；另纳入重要修订 #426。以 07-12 official New/Replace 成员和精确版本原文审阅；链接及证据裁定在[报告 §4](../../13/README.md#4-证据与知识整合)。#251 作者团队也有 07-12 发布条目，只计同一家族。

[首批独核回执](FIRST_BATCH_INDEPENDENT.md)只覆盖以上 11 项。续批 #112、#253（New），#385（Replace）的确版证据均经[第二批独核](FOLLOWUP_INDEPENDENT.md)通过；不重读两批已签项。

续增 New #15、#19、#213、#220、#228、#240，Replace #438、#453；确版对照及有限结论见报告 §3/4，等独核。#15 的作者组织 [06-27 仓库树](https://github.com/llnl/CREPE/tree/4421f3640f8d7b479dc4f8e3921e35ee3e5598ab) 当时只有许可和 “Coming soon” README，没有方法、代码或结果；声明题名不构成技术提前公开。现在 LLNL 项目页的 BibTeX 是另题，不取作该作品的首发证据。#213 [ACL NLRSE 会议条目](https://virtual2023.aclweb.org/paper_ACL_80.html)的作者、标题、评估协议一致，不另计，也没有可证实早于 07-12 首次公布 Table 4 的时刻。

特别核对：

- #57 [DyCL v1](https://arxiv.org/abs/2307.04963v1) 是新公告；[Zenodo 首版](https://zenodo.org/records/7978245) 创建 05-27 21:51Z、元数据更新 05-28 02:26Z。只读其 ZIP 目录和技术资产清单，确见控制图分析、宿主/张量编译、图优化与 ONNXRuntime/TVM 对照入口；结果目录没有能与论文表绑定的文件。论文 §3/§5/§6 的 9 模型/100 随机输入后处理吻合是有限测试，不是任意路径证明。作者主页的 1 月标签没有可核的发布时间；已有机制不重复入池，实验结果的首公开未决。仅找到可定日期的早期技术正文/评价，或 07-12 可独立识别的新实验记录时重开；不运行 artifact。
- #175 Emu：公告同名 v1，作者 [Emu 系列库](https://github.com/baaivision/Emu) 给 2023-07，不是日级证据。非作者视频的页面 07-11 无时区或时刻，不能把其日期当正式先公开；若找到可证明在 UTC 07-11 16:00 前已经公开的同一技术内容，定点重判，不改源窗。
- #243 AutoDecoding：官方 abs 显示 07-07 提交，但 ID 不在槽位切换之前恢复的五份 07-11 公告，存在于六份 07-12 的 New。日期按公告；晚于此的会议原件不作为首发。
- Claude 2：使用 [09:30 EDT 的同期原件](https://tollbit.forbes.com/sites/alexkonrad/2023/07/11/anthropic-ai-claude-2-release) 作为窗前已可见上界，产品机制仍以 [Anthropic 叶页](https://www.anthropic.com/news/claude-2) 为原始证据；没有拿文章更新时间或无时区日期关掉其他 Anthropic 条目。

机构扫描检查点：OpenAI RSS 用 XML 按 UTC 解析；Google Research 月页的邻行都进叶页复查；Seed 当前文章 API 使用 `x-tt-locale: US`、`article_type=1`、`publish_year=2023`、`order_desc=true`、`count=10`，token 0 有下一页 10，token 10 无下页，最接近窗口的日期前后为 06-13 与 08-28（按北京时间换算 `PublishDate`），不误读 `UpdateTime`。Z.ai / ERNIE 仓库 API 用 `since=2023-07-11T16:00:00Z&until=2023-07-12T15:59:59Z&per_page=100` 得的是限流 JSON 而非空列表。无周源活动；暂停源无请求。

续查机构：Seed [Papers](https://seed.bytedance.com/en/public_papers) SSR 显示全期 266 项，有后页；取不带年份的同 API，按位置核首 10 个 ArticleID 10/10 一致，确认 `article_type=1` 是论文目录。Research 页博客卡为 `ArticleType=2`；同 2023 过滤成功返回 total 0、空 token、has_more=false，不与 `type=1` 的 11 条交叉相加。Meta [AI Blog 捕获](https://web.archive.org/web/20230712202603id_/https://ai.meta.com/blog/) 晚于窗口终点约 4.4 小时、最新列项 06-29；[Publications 捕获](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/) 首组仅六月。Google Publications 07-09 和 07-15 的保留页为历史 Angular 搜索模板，原、新两个 DeepMind Blog 路径的同期 CDX 无条目。Z.ai 主支窗内 README 逐版比较只有教程及演示图；百度 develop 无提交，两条历史博客路径无同期捕获，但 [同年季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results) 已核 ERNIE 3.5 在窗前推出。以上只针对已见入口，不将部分恢复冒充全面召回。

### 已读修订差异

| 条目 | 精确版本对照 | 作者处置 |
| --- | --- | --- |
| #329 服务框架 | [v1](https://arxiv.org/pdf/2112.08933v1) → [v2](https://arxiv.org/pdf/2112.08933v2)；NFKC 后抽取正文的词差异极少，定点核 CV NER 路由、框架测试及实验表仍是原机制和负载 | 不重复研究较早发布；图级未做逐像素对比 |
| #366 PARC | [v3](https://arxiv.org/pdf/2212.09651v3) → [v4](https://arxiv.org/pdf/2212.09651v4)；摘要新增代码/数据链接，正文人群定义、主要对照和关键结果已见 v3；Table 7 的实例与补表的 XLM-R 结果前版已有 | 不以新增链接或表格换序当新检索设计 |
| #367 CEA | [v1](https://arxiv.org/pdf/2212.10722v1) → [v2](https://arxiv.org/pdf/2212.10722v2)；§5.5/Table 7 新增 E2E data-to-text 的错误定位后重训，BART-base 相对全量训练的 SemErr 6.08→2.76，TracIn 5.08，规则 oracle 1.43；仅五个对照，评价依赖既定规则 | 够窄的 E2E 结果确实新于 arXiv v1，但 [ACL 官方 07-09 的 XML](https://github.com/acl-org/acl-anthology/blob/991c2599e65354457b94100d3de63b2a02703191/data/xml/2023.acl.xml#L7923) 已公布 E2E 语义错误相对下降 55% 和正式论文标识；[公开导入](https://github.com/acl-org/acl-anthology/pull/2600) 07-09 12:59Z，故不再作为 07-12 首公开 |
| #385 Directed Diffusion | [v1](https://arxiv.org/pdf/2302.13153v1) → [v2](https://arxiv.org/pdf/2302.13153v2)；v1 已有位置条件和移动示例，v2 §4 新增保留原样本的采样状态后再迁移和合成 | 只纳入 §§4.1–4.2/Figs. 5、9 的新编辑分支，不重算家族分 |
| #425 GPT4Graph | [v1](https://arxiv.org/pdf/2305.15066v1) → [v2](https://arxiv.org/pdf/2305.15066v2)；v1 Table 2 已含 Cypher 对照；v2 Table 1 第三列由 Neighbor Retrieval 改为 Edge Detection，但抽取后 24/24 行数值均不变。v2 Table 4 有新增的分类小对照，格式和提示消融有混合方向 | 不把 Table 1 当新测边存在性能；需要作者勘误或同一编号任务的评价记录解释不同任务为何同数。Table 4 不单独支持通用提示/图语义设计变化 |
| #426 TOAST | [v1](https://arxiv.org/pdf/2305.15542v1) → [v2](https://arxiv.org/pdf/2305.15542v2)；v2 增 Vicuna 7B/13B 的同数据全参与反馈比较，分割任务更换 Cityscapes 为 ADE20K；v1 已有反馈和 TOAST-Lite | 纳入 §3/4，只验新增对照与其窄边界 |
| #427 RAPHAEL | [v1](https://arxiv.org/pdf/2305.18295v1) → [v2](https://arxiv.org/pdf/2305.18295v2)；摘要链接、首页脚注和 §1 第三贡献项改为 Artist v0.3.0 Beta demo；[商汤同期回顾](https://www.sensetime.com/cn/news/51167239)只证秒画产品线更早，不给此 beta 定日 | 即使 beta 当日可访问，现文未给该 checkpoint 的独立机制或受控指标；不把旧路由和质量表重新归窗 |
| #434 Single-Model Attribution | [v1](https://arxiv.org/pdf/2306.06210v1) → [v2](https://arxiv.org/pdf/2306.06210v2)；两版均 28 页，抽取文字仅差 arXiv 页标；遍历每页 Image XObject（含 Form 内嵌），两版各 165 个流，各页摘要一致 | 无正文或嵌入图像的新证据；未核所有矢量指令或元数据，不能声称两文件等价 |
| #438 NeuLR | [v1](https://arxiv.org/pdf/2306.09841v1) §6 只有未来数据集发布预告，严谨性/冗余与跳数实验已经存在；[07-09 树](https://github.com/DeepReasoning/NeuLR/tree/d7d501c61bc8d5ad28689328bffdd82a945c7628)已有三类数据，README 不列结果；[07-12 11:57 BJT 的树](https://github.com/DeepReasoning/NeuLR/tree/c8868206d407138f34656b1285bc923acb0b9976)才加评估附录，[v2](https://arxiv.org/pdf/2306.09841v2) §6/Table 4 才提供这组分项结果 | 窗内只纳入新增测量，不重新标注数据首次发布或旧能力分析 |
| #452 FLuID | [v1](https://arxiv.org/pdf/2307.02623v1) → [v2](https://arxiv.org/pdf/2307.02623v2)；抽取正文只见所属单位名称及 arXiv 标记替换，分层 dropout 和设备 profiling 仍是 v1 的机制与结果 | 不重复计入模型系统候选；不拿 9 月 v3 来解释本窗 |
| #453 RecallM | [v1](https://arxiv.org/pdf/2307.02738v1) → [v2](https://arxiv.org/pdf/2307.02738v2)；原有时变图存储、TruthfulQA 与 DuoRC；v2 新增 §V.A 与 Figs. 5–6 的状态更新、顺序和久远事实分项对照，盲评长程遗忘仍在 | 只收新增评价；原机制和实验不能一起挪日，不能代入 v3 量化结论 |
| #457 LLM 评价综述 | [v1](https://arxiv.org/pdf/2307.03109v1) → [v2](https://arxiv.org/pdf/2307.03109v2)；07-12 公告主要是 v2 的修订事件，v3 的 UTC 15:43 提交晚于 07-12 公告槽位；v2 扩增外部基准条目但 what/where/how 已见 v1 | 文献编目更新，不增加评价协议、对照或反证；不依提交字段认定挤在窗口结束前的 v3 属当批 |
| #468 DIFF-NST | [v1](https://arxiv.org/pdf/2307.04157v1) → [v2](https://arxiv.org/pdf/2307.04157v2)；抽取正文保持，v2 PDF 删除 v1 随附的补充说明（包含 prompt-to-prompt 评价及附图） | 不作正面新贡献；若另处有补件、方法或主对照被更正，重开复现范围，不要把删除附件写成追加验证 |

另外两条 New 去重：#31 [Recurrent Transformer](https://arxiv.org/abs/2307.04895v1) 的复用层、Sudoku train-32/eval-64 消融及约束损失在先前 [ICLR 2023 原文](https://openreview.net/forum?id=udNhDCr2KQe) 已有。#178 [Attribute Controlled Dialogue Prompting](https://arxiv.org/abs/2307.05228v1) 在 [07-09 ACL Findings XML](https://github.com/acl-org/acl-anthology/blob/991c2599e65354457b94100d3de63b2a02703191/data/xml/2023.findings.xml#L4095) 已公布相同论文身份与按实例 control code 生成提示的核心主张。#131 [LSR](https://arxiv.org/abs/2307.05113v1) §3–4、§6 的重写和交叉标注增加一组场景任务，但没有匹配控制去证“多余信息导致 CoT 下降”，作者亦未按场景/难度划分；不把不同模型/微调人群的排名当新的一般设计边界。

范围排查：#48 的原始贡献是特定网络配置迁移与规则验收；只保留生成内容需独立规格验证的防御观察，不扩入配置生产或自动执行，不收作通用模型系统候选。#312 [Geometric Neural Diffusion Processes](https://arxiv.org/abs/2307.05431v1) 是 stat.ML 首分类的 Cross；一般函数空间等变扩散是数学机制，但 §5 评价在合成场回归及气象轨迹，没有本项目生成基础模型、世界模型或运行系统的受控证据，按暂停的科学建模应用边界不收入。

第二轮术语和标题抽检补充：#12 是研究与政策观点，不提供独立对照；#34 重写任务型对话和显式场景表示的应用边界，未见跨任务的新上下文合同；#70 是通常多智能体 RL 中的通信观测而非 LLM Agent 执行；#82 [SICCK](https://arxiv.org/abs/2307.05034v1) §4 的任务是三种传统 NLI 系统，15 个种子对派生数据、标签压缩和少量模型的误差值得存线索，但无本项目 LLM/基础模型系统评估的定点结论；#118 是工作流/提示组织方案，没有足以独立核验的机制或评价反证。#225 与 #164 的攻击向线索不纳入机制或复现，防御性范围抽检即可。直接用同义词补查时取到 #452–#457 的确版修订，不拿“标题含 memory 或 evaluation”作为准入。

## 续审队列

以下是可执行停点，不是判为合格或受阻，也不把宽公告余项全量送审：

1. New/Cross/Replace 当前具名队列均已定点处置；新增 #15、#19、#213、#220、#228、#240、#438、#453 待独核，优先抽检 #48、#312、#57 以及 #425/#434 的范围、先公开与修订边界，不把宽榜改成全文审阅队列。
2. #425 列名与数字的冲突只在获得任务映射或作者勘误时重开；#57 与各机构外部原件恢复条件在正文 §5。独立意见到达后只恢复指出的问题或同一错误理由影响的候选集合。不跨日期重跑或覆盖共享文件。
