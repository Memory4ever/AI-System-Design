# 2023-06-10 来源与恢复点

目标为北京时间 2023-06-09 的公开事件。参考边界为 `2023-06-08T16:00:00Z` 至 `2023-06-09T16:00:00Z`（右开），用于查询有可信时刻的原件，不给日期级字段补造时刻。

## arXiv 同期公告

在 Internet Archive CDX 仅查 `arxiv.org/list/cs/new` 的本窗 200 快照，实际下载 [00:33:46 UTC](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new)、[01:02:09 UTC](https://web.archive.org/web/20230609010209id_/https://arxiv.org/list/cs/new) 和 [15:18:16 UTC](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new)。三份 `1–634 of 634`，可抽出 634 个唯一 ID，New #1–358、Cross #359–425、Replace #426–634。编号、Tab、ID、LF 的有序文本 SHA-256 均为 `dd2ec942e8cc6dce92934a7a275d0347239f3d4190f2a0654cce1216d7dfe2e3`。不使用 Catchup。

首批确版并读证据：#15 `2306.04675v1` 生成评价的代理失配；#19 `2306.04707v1` 稀疏反馈与训练信号；#290 `2306.05284v1` 码本串行长度与依赖；#296 `2306.05301v1` 工具模拟轨迹。它们不是全日筛选结果。续按 ROADMAP 与注册表检查语言模型训练/评价、上下文生成、多模态基础机制、Agent 工具/检索、模型计算/系统等主题，记录题摘和实际停止范围。Cross 回查首公开；Replace 只处理影响原结论的实质变化。

## MusicGen 的具体归属

当窗三份原榜均列 New #290、`2306.05284`；[精确首版](https://arxiv.org/abs/2306.05284v1)的提交字段不作公告日。上一个日报未获得早于本公告的同正文原件；[Meta 作者仓](https://github.com/facebookresearch/audiocraft)的仓建立时间、首次提交时间和 [模型卡](https://huggingface.co/facebook/musicgen-small)的创建记录均不单独证明可见性。后续如发现具体同期发布或可见快照，只判断其事件，不迁移已经核实的论文公告。

## 主题补查与确版回证

- 同序 `cs/new` New #1–358、Cross #359–425、Replace #426–634，第二次主题发现用 language/foundation model、transformer、few-shot/ICL、并行与量化、视觉语言/VLA、video/world model、kernel、生成/蒸馏/检索、工具和调度等同义簇。New #22/#98/#104/#340/#353/#354 已在[正文](../../10/README.md#4-证据与知识整合)按 v1 完成作者审阅，不凭印刷投稿字段断言首公开。#32 地球与环境活动、#64 医学图分割、#196 地学模型不在本期主线；不扩大受限对象或相关技术。
- Replace #574 [PTQD v2](https://arxiv.org/pdf/2305.10657v2#page=13)→[v3](https://arxiv.org/pdf/2305.10657v3#page=13)，两版 18 页，主要差为版本印记、引用排版和 normality 文句；DDIM 确版附录、ImageNet 主表与校正观测未新增，保前窗的 v2 采用，不重算。Replace #583 [ParaDiGMS v1](https://arxiv.org/pdf/2305.16317v1#page=9)→[v2](https://arxiv.org/pdf/2305.16317v2#page=9)，两版均 14 页；新增的是与自回归并行推理的相关工作比较，Picard 滑窗、停止条件及 A100/Stable Diffusion Table 4 无新实验，不套并行生成数字到语言模型。原近似、作者较早同批配置和本窗阈值不当同新事件重复评分。
- #42/#202/#250/#355 已完成落盘修正的[非作者回读](FOUR_ITEM_REVIEW.md#修正后签署)，只限这四项。其余具名的 7 New、12 Replace 均在[作者决定](TAIL_DECISIONS.md)逐条记实；五条 New 与四条修订差额已收回 §3/4、仍待独立复核，另外十条不纳入或不重收。继续范围只见下列补检，不从 634 项另起逐条证据队列。

## Cross 归属与主题决定

按[同一期综合榜](https://web.archive.org/web/20230609151816id_/https://arxiv.org/list/cs/new)逐标题识别 Cross #359–425 的注册主题，不读无关论文正文；对 #372/#378/#386/#390/#394/#398/#399/#400/#408 实取并读精确 v1 摘要。#362 等受限或不相关题材停在范围排除，不作技术审阅。查到的第 5 个正文样本 #390 为有反侧的排除，不是把窄题材本身作为排除理由。

| 项目 | 当窗身份或具体排除 |
| --- | --- |
| #372 [DSL v1](https://arxiv.org/abs/2306.04746v1) | stat.ME 首类，Cross 中列出。相同 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.04746) `findable` 登记 06-09 00:56:47Z；公告与登记绑定 v1，标题按 v1，不采用 Atom 的 v3。人工金标抽样和总体区间的机制有增量，入 §3/4。 |
| #386 [Neural Implicit Sampler v1](https://arxiv.org/abs/2306.04952v1) | stat.ML 首类，Cross 与 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.04952) `findable` 06-09 01:01:47Z 相符。采用已训 EBM 与一步生成的对照、保 Fisher 失败，入 §3/4。 |
| #390 [VIFS v1](https://arxiv.org/html/2306.05004v1#S4.T2) | v1 当窗 Cross，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.05004) 登记 06-09 01:03:00Z。§§2.3/3.4 与 Table 2 表明移植 VITS 时同时更改 prior、增强和模型选择；仅采用普通音效验证片。按类别选 checkpoint/噪声，甚至这种组合的全类 FAD 11.344 仍差于基准 9.702。不能把局部有利和全域退步归为 prior 改动，非可判别迁移机制，不入选。 |
| #394 [Linear CVAE/HVAE v1](https://arxiv.org/abs/2306.05023v1) | stat.ML 首类，Cross 与 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.05023) `findable` 06-09 01:03:28Z 相符。线性条件与层级结构的塌缩差额，入 §3/4。 |
| #408 [Audio–Text KWS v1](https://arxiv.org/abs/2306.05245v1) | eess.AS 首类，Cross 与 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.05245) `findable` 06-09 01:08:44Z 相符。单调分段对词与帧交接，入 §3/4。 |
| #378/#398/#399/#400 | [#378](https://arxiv.org/abs/2306.04836v1) 的连续控制离线近邻依赖动作/状态度量和整集轨迹，不直接改变语言后训练的 ratio 或序列估值；[#398](https://arxiv.org/abs/2306.05071v1) 为一般因果分解，不外取领域应用；[#399](https://arxiv.org/abs/2306.05100v1) 的分布式局部更新针对结构化非单调 VI 及联邦 minimax，不等大模型并行通信开销；[#400](https://arxiv.org/abs/2306.05131v1) 解决联邦预测集合的客户端标签偏移，不是服务或生成模型的评价机制。读完对应 v1 摘要后不进入评分。 |

以上登记来自 `arxiv.content`，不把秒值改写为公告时刻；也不由 Cross 字样假定全球首公开。本窗采用的是同期公开的精确论文事件。四条主稿证据为作者判断，待不同作者回读。Cross 停在 #425，不扩大到整份跨日全学科目录。

## 分类查询交叉核对

继 [12 分类同窗精确 CDX 空记录](TAIL_DECISIONS.md#分类补检和交接边界)，用近邻 06-07～06-11 和可带查询串的路径分别探查 `arxiv.org/list/cs.CL/new`、`cs.CV/new`、`cs.DC/new`、`export.arxiv.org/list/cs.CL/new`、`www.arxiv.org/list/cs.CL/new`。五次 HTTP 200，只有 cs.CV 返回 `20230607213236`，是窗外；该回放复取 TLS 失败，不用它证明本窗结果。

[官方 Atom](https://export.arxiv.org/api/query) 对注册 12 类作两组限定标题查询。两组都用 `submittedDate:[202306071800 TO 202306081759]`（UTC、对应名义公告的投稿截点区间，只供找回）；`start=0&max_results=100`。第一组 title 词为 language model、diffusion、distributed training、accelerator、vision-language、retrieval，第二组为 transformer、mixture of experts、quantization、kernel、compiler、scheduling、multimodal、world model、inference、prompt、agent。HTTP 200，`totalResults` 与实际条目分别 35/35、30/30，家族去重 60；55 出现在原榜、5 个差项。用 v1 原件而非 API 返回的最新标题及摘要做判断。查询是有界补检，不证明本窗没有迟审公告、没有独立分类条目，也不覆盖未被这些 title 捕获的事件。

5 个差项精确 v1 均实取。仅就贡献，`2306.05442` 是专用光流估计器的 cost-volume 自编码，不是本窗面向生成/基础模型的接口；`2306.05443` 是垂直领域指令集与评价，未见新训练机制；`2306.06125` 是无线信道估计/压缩，`2306.06129` 是可穿戴场景（范围外），`2306.10034` 是商业轨迹领域应用。它们不作当窗候选；同 family DOI 的 `arxiv.content` 登记 `05442/05443` 为 06-12、`06125/06129` 为 06-13、`10034` 为 06-21，都是**窗外最晚界**，不单独证精确首日。尤其不以早投稿补入当窗，不挪其他日报候选。

对原榜交集回看未有处置、又可能改变训练/推断/评估设计的条目。#16/#82/#85/#163/#173/#183/#198/#203/#249 取确版必要方法与对照，进入[正文作者侧判断](../../10/README.md#4-证据与知识整合)。另四条较近的排除样本：

- #29 [soft-prompt bias v1](https://arxiv.org/html/2306.04735v1#S3) 的软提示同样经由模板数据、训练与模型选择；§3–4 测各组 FPR 差，未构造同数据、同模型的软/硬提示偏差归因对照，不采“去除人注入偏差”论断。
- #43 [SKG v1](https://arxiv.org/abs/2306.04758v1) 与 #55 [Absformer v1](https://arxiv.org/abs/2306.04787v1) 实读完整摘要。前者为论文图谱抽取/归一及交互用例，无新 LLM 检索接口/对照；后者将 MLM 聚类与簇摘要流水化，摘要中的跨库成绩没有指向可判别的模型或系统约束。
- #271 [Semantic Underspecification v1](https://arxiv.org/abs/2306.05240v1) 明示为 position paper；承认多模态模型失败信号，但没有独立的新机制或可控制的验收协议，保作线索不评分。

停止在两组查询的实际末页、上述具名方法和 §4 对照；目录性的非匹配与明确范围外条目不逐篇拉正文。不将受限条目用作技术样本。此小节及 Cross 为作者侧本轮补检，不能写成非作者通过。

## Google 自有入口

[官方技术博文](https://research.google/blog/imagen-editor-and-editbench-advancing-and-evaluating-text-guided-image-inpainting/)标 2023-06-09，核心对象遮罩、编辑模型与人评设计所引用的 [论文家族](https://arxiv.org/abs/2212.06909v1)首版已在 2022 年。未观察到博文里有足以单列的机制变化；若同期存在独立新制品，只按该制品实际新证据处理，不重复收录论文。其他同期 Research/DeepMind 条目待查，不以本条代替源覆盖。
