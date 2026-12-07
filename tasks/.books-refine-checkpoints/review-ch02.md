# Ch2 独立语义复核收据

日期：2026-11-17。Owner：`WORLDVIEW-AI-HISTORY`。实际正文路径以 ROADMAP 核对为 `books/part-01-worldview/02-ai-history.md`，不是委派消息中的候选文件名 `02-ai-evolution.md`。

## 实读范围与独立性

- 完整读取 AGENTS.md、ROADMAP.md、docs/PROJECT_CONTEXT.md、docs/LEARNING_PHILOSOPHY.md、docs/WRITING_GUIDE.md；读取 LEARNING_STATE 顶部 Books 本轮路由与研究暂停边界。
- 首次逐段实读正文 1～424 行，覆盖问题定义、规则→机器学习→表示学习→序列模型→Transformer→LLM→后训练→Agent、瓶颈迁移表、误读、实践判断、章节交接、自检、小结与全部 Review notes。没有以标题扫描、格式检查代替机制实读。
- 相邻交接读取 Ch1 末尾85行（实践含义、知识树位置、自检、小结）与 Ch3 开头130行（问题、四类责任入口）。只判断与本章交接，没有越界修改相邻章。
- 未读取首轮作者收据或 todo 通过结论。判断来自当前实际正文；保留现有有效结构，不为“第二轮必须有修改”重排全章。
- 修改后全章 1～431 行再次读回：分段 1～129、130～285、286～431；包含每个修改点及前后论证。

## 具体发现与修改依据

1. 原第76行把模型与“编译产物”绝对对立，易把“能力由数据/训练产生”误解成模型不能编译。收紧为“不只是代码编译得到的产物”，保留数据资产与训练血缘论点。
2. 原 Attention 伪式写 `all token representations`，与紧邻正文的 mask/可见域限定不一致；改为 `visible token representations`。原并行训练段直接出现 Query/Key/Value 而未给其分工，补充 Q/K 形成内容相关权重、V 被加权汇聚。保留“同一层输入并行”“生成顺序未消失”“T² 关系与实现物化不同”的全部边界。
3. 开篇提出走向 RAG 的问题，LLM 节却只列 `retrieval result`，没有解释外部知识如何参与运行。紧接“运行时上下文变重要”补两段：新文档→检索外部信息→条件生成→召回及使用证据失败的压力，并明确 RAG 与参数后训练是可组合的不同修改对象。具体索引/检索机制仍由 Ch76 owner 解释。
4. 后训练节原先直接并列 SFT/RLHF/DPO/GRPO，随后只说塑造行为。补最小可解释机制：示范 token 模仿与回答偏好比较分别提供什么反馈，以 InstructGPT 的先示范再排序反馈为具体承接；没有展开算法全集，也没有声称各产品必须顺次使用全部方法。

## 定点一手来源核验

- [Attention Is All You Need](https://arxiv.org/html/1706.03762v7)，实读与本次修改相关的 §§3.1、3.2、3.2.1、3.2.3：decoder mask、Q/K compatibility 与 V weighted sum、同层上一层输入。只为新增最小解释核对，不声称重新技术审阅全部论文。
- [RAG 原始论文](https://arxiv.org/abs/2005.11401)，核对摘要中的 parametric/non-parametric memory、文档索引与条件生成。正文“更新内部文档”的例子是工程解释，不宣称这是原论文实验；召回失败/误用证据是该分责下的 failure-mode 推理，不引用未核 benchmark。
- [InstructGPT](https://arxiv.org/abs/2203.02155)，核对摘要中的 demonstration supervised fine-tuning 与 output rankings 后的 RLHF。未引入性能数字、历史首创或生产保证。
- 保留原有七条来源入口，新增一条 RAG 来源；未以新增材料覆盖旧论证。未扩大研究队列、重审全部旧论文或检索近期候选。

## 未改的具体逻辑链及理由

- 规则在稳定显式约束下合理→开放输入覆盖/维护成本上升→数据归纳；随后训练泛化与线上分布风险，已经把旧方案合理性和代价连在一起，不需要推倒重写。
- 手工特征→学习多层表示→数据、优化、算力及可解释性压力，已解释能力来源迁移；表示内部数学的完整 owner 在后续章节，不在历史章重复推导。
- RNN 的时间递归→长程传递与固定向量瓶颈→内容相关聚合→训练并行与长序列成本，现有机制链清楚，局部只修可见域/未释术语。
- 预训练条件生成→prompt/context 运行时定义任务→自回归 token 交付→评估/后训练/运行时边界，保留原有四项系统后果。新增 RAG 是补缺桥，不改变这条主线。
- 后训练仅改变倾向、不等于硬权限→Agent 工具行动闭环→状态/权限/恢复/审计压力，原文已经说明为何不能把 Agent 视作更聪明的 prompt，保留全部问题与动作边界。
- Ch1 的 endpoint≠可交付能力由本章开头承接；Ch2 的瓶颈迁移交给 Ch3 的职责地图；Ch9 的工程组织演化与 Ch2 能力范式迁移已有明确边界，未扩大本章 owner。

## 内容保全依据与限制

- 本轮基线：`/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-01-worldview/02-ai-history.md`，SHA256 `5ffc48ac6102213abfbf6fd6c92ab5471b52712b1842200791c99bfc0676d5ba`。
- 修改后正文：431行，SHA256 `caac5a7120b08c34cf9ac650fdc530a8898b87af1f8f91ec1332fe4305a0788c`。
- 本轮基线 diff 为 `10 insertions / 3 deletions`：3个原行的明示替换，另加两段 RAG、一段后训练、来源一行及间隔空行，净增7行。完整人工读过该 diff；没有删节、整节替换、移位或来源撤除。
- Perl 顺序比对把原第76、158、166行映射为上述明确修订后，验证基线全部424行仍在新正文中按原顺序出现，输出 `Baseline lines preserved in order: 424; explicitly audited substitutions: 3`。这是具体差额保全证据，不是仅以字数增加证明无损。
- Git index 本就存在修改，仅用于辅助 diff/check；它不被当作首轮完整原稿。上一轮完整快照缺失，因此本收据只证明相对此轮快照未删失，不证明此前历史修改绝对无损。

## 校验结果

- `git diff --check -- books/part-01-worldview/02-ai-history.md` 通过。
- 本地 Markdown 目标检查：3个本地链接、缺失0；24个 fenced-code 边界成对。新增外链已用一手页面实际读取确认。
- `git diff --no-index --numstat` 相对此轮快照得到10/3；该命令返回1表示存在预期差额，不是校验失败。
- 逐段读回确认补充位于相应机制附近，Review notes 后没有机制正文；没有将新增来源变成章末论文摘要。
- 修改范围仅本章与本收据；未 stage、commit、push，未修改共享状态、相邻章或研究报告。

结论：本轮发现的局部解释/一致性缺口已修，现有历史主线与相邻交接可连贯顺读。本结论限于本章世界观 owner 的解释深度，不替代后续机制章验收或完整 AI 史学审阅。
