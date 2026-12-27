# 2023-06-09 Daily 独立复核：当前六项与两条公开时间线

复核者：当前独立复核会话（非 [日报正文](../../09/README.md) 与 [发现记录](DISCOVERY.md) 作者）

范围：北京 2023-06-08，UTC `[2023-06-07T16:00:00Z, 2023-06-08T16:00:00Z)`。只核当前六项实质证据、既有 Books 段落及不写书决定，以及 AlphaDev、MusicGen 的具名首公开线索。未运行制品或复现实验，不签全日来源覆盖、全量候选筛选或整日验收。

结论：六项均保留当前审阅级别与 Books 分流，正文证据有下列口径需收紧。两项已有覆盖、四项仅报告；未发现需要发起 Books 写前批准的差额，无写后待签。

## 同期公告

独立重放 [06-08 01:03:42Z](https://web.archive.org/web/20230608010342id_/https://arxiv.org/list/cs/new) 和 [06-08 15:25:13Z](https://web.archive.org/web/20230608152513id_/https://arxiv.org/list/cs/new) 的 arXiv 公告。两份都是美东 Thu 8 Jun edition，New 333、Cross 39、Replace 226，合计 598 个唯一 ID；六项均在 New 且编号如下。该证据确认窗内 arXiv 公告及所读 v1 的归属，不把 edition 当作 UTC 时戳、摘要位置当作最终候选数，或代替其他渠道首发检查。

## 逐项证据和 Books

### New #333 — ModuleFormer v1（7，深入完成）

- 对读 [§§4.1–4.3](https://arxiv.org/html/2306.04640v1#S4)：预训练鼓励边际利用分散，不等于每个 token 平均走所有专家；微调任务集中化最小化边际熵。另一个分支是扩专家池：joint 训练混入旧数据，路由可全训；lifelong 分支冻结旧 gate 矩阵，只开放新 gate 行，原专家仍冻结，但新 logits 可进入原来的 Top-k。
- [§5.2 Tables 4–5](https://arxiv.org/html/2306.04640v1#S5.SS2) 区分混入英语与只续训越南语。在 Table 5 的 MoLM-4B-K4 151M 可训参数对照，路由正则从无变为 1.00，英语 74.5→78.7（仍低于原模型 80.9），越南语 68.0→63.0。它是稳定性与可塑性的取舍，不是旧函数不变。另读 [§5.3 Figure 2](https://arxiv.org/html/2306.04640v1#S5.SS3)：Python 微调集的留出片，逐层按该层最大频次归一化并剪枝，以 HumanEval pass@k 回归，并未证明跨域低频专家无用或线上净加速。
- **已有覆盖：** `MODEL-MOE` [Ch21：适配、编辑与扩容](../../../../../books/part-02-model/21-moe.md#适配编辑与扩容都可能改变后续-router-的输入) 已区分旧参数冻结、候选集合变化和后层输入变化；[长尾频次段](../../../../../books/part-02-model/21-moe.md#长尾-expert-低频不等于无知识) 已有条件集中、边际分散和剪枝回归边界。日报保留历史对照，不重复落书。

### New #332 — Transformers as Statisticians v1（6，标准完成）

- 对读 [§4.1 Theorems 16–17](https://arxiv.org/pdf/2306.04637v1#page=12) 与 [Appendix I.1](https://arxiv.org/pdf/2306.04637v1#page=80)。定理 16 的上下文已有训练/验证拆分，全部预设 ridge 候选都满足 Eq. (5) 良条件；存在构造输出距低验证误差候选参数的凸包至多 ε，候选门槛是最小验证误差加 γ′，不是找到唯一最优 λ。定理 17 的超额预测风险针对有限 Gaussian 噪声混合、足够样本和维数等指定口径；不等于任意小样本精确 Bayes 或自然语言结论。留出验证耗用上下文样本，也要维护多个候选状态。
- [Figures 2、4–5 与 Appendix K.1](https://arxiv.org/pdf/2306.04637v1#page=17) 的行为对照支持合成域内自适应：噪声 σ=0.1/0.5 时接近各自 ridge 基线；线性回归/分类混合模型接近各自 least squares/logistic regression 基线，单任务训练跨任务退步。损失和行为没有识别训练模型实际执行的内在程序。
- **仅报告：** `WORLDVIEW-LLM-INTELLIGENCE` [Ch8：可表达的估计程序，还要能被训练选中](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#可表达的估计程序还要能被训练选中) 已区分 comparator、训练选择与有限上下文的可验行为。无须为该合成构造另建知识分支。

### New #48 — Certified Reasoning with Language Models v1（6，标准完成）

- [§§3.1–3.3 和 Figure 2](https://arxiv.org/html/2306.04031v1#S3)：模型决定何处调用并产生形式化前提与目标；LogicGuide 通过 Peano 由接受的前提与既有推导状态确定工具片段的许可续写。形式步骤合法不认证输入事实、形式化等价、自然语言解释或动作权限；另付形式化、求解与解码成本，[Appendix D](https://arxiv.org/html/2306.04031v1#A4) 也有因反复违例中止的预算边界。
- [§4.1 / Figure 3](https://arxiv.org/html/2306.04031v1#S4.SS1) 的 1–5 跳来自 PrOntoQA/ProofWriter；ProofWriter 仅取可证明子集。一般对照 vanilla 四示例、guided 两示例，不能当完全同提示的孤立消融；LLaMA 13B 在部分设定反而退步。DeontiQA 是另建的 60 道日历推理题，GPT-3/GPT-3.5 Turbo 的提示因题长只能放一例；77.5%→81.3% 是作者报告的 GPT-3.5 Turbo 准确率。建议正文分开写题集规模和作者百分比，原文没有给出足以从这两个比例换算 60 题一次计数的分母口径，不反推题数或显著性。
- **仅报告：** `MODEL-SAMPLING` [Ch20：Prefix Feasibility 与 Token Budget](../../../../../books/part-02-model/20-sampling.md#prefix-feasibility-不等于能在-token-budget-内完成) 已区分局部许可、预算内完成和结果正确。Peano 的动态状态是具体提供合法候选的实现，不把 [有限状态 exact conditioning](../../../../../books/part-02-model/20-sampling.md#stateful-exact-conditioning-是有限状态约束的条件分支) 自动授给证明环境。

### New #52 — Revisiting Neural Retrieval on Accelerators v1（6，标准完成）

- 对读 [§§3–4](https://arxiv.org/html/2306.04039v1#S3)：分层设计先用点积 h-indexer 粗筛，抽样估计阈值后仍扫分数并读取候选向量，在保留下来的集合上才计算重型 MoL 相似度。近似 Top-k 会漏候选；不能把粗排或数据搬运删出成本。
- [§5.2.1 Figure 3](https://arxiv.org/html/2306.04039v1#S5.SS2.SSS1) 左图是 10M 项上相对完整 MoL 的 recall，保留约 100k 时作者报告接近而非完全相同；右图区分库规模下的吞吐，扩到 100M 单 GPU 不等于部署 SLO。[§5.1 Tables 4、6](https://arxiv.org/html/2306.04039v1#S5.SS1.SSS2) 建议正文明确稀疏例子来自 Table 6 的 Beauty/Games，不是 Table 4 的 MovieLens 或 Table 6 的 Books。Beauty 示例：点积+SS 的 HR@10 为 0.1379，MoL+SS 为 0.1288；Books 同指标则为 0.0814 对 0.0934。另一个人口的 Table 8 是工业推荐离线 HR，不能与 Figure 3 的相对召回混用。
- **仅报告：** `AGENT-RAG` [Ch76：Reranking 与 Context Packing](../../../../../books/part-07-agent/76-rag.md#reranking-与-context-packing) 明确拆分召回、精排和上下文准备。推荐命中率与作者的内核测量不证明文档充分性或问答端到端成本。

### New #96 — Increasing Diversity While Maintaining Accuracy v1（5，标准完成）

- [§§3–4](https://arxiv.org/html/2306.04140v1#S3) 以升温及近几轮生成频词的 logit suppression 扩文本多样性。[§§6.1–6.2 Figures 3–4](https://arxiv.org/html/2306.04140v1#S6) 单独比较纠标签和域外过滤。14.4 个百分点是同为温度 1.3 + 抑制、跨试验任务汇总的下游分类准确率：全量重标对不重标，不是多样化相对无多样化的提升。全量重标用各任务最高准确率模型（SST-2 用 GPT-3 few-shot），不能写成训练出来的部分重标 proxy、人工全量验标或人力成本实验。
- 过滤与重标的监督来源不同：过滤先由一位作者标注抽样实例是否超出任务域或无适用标签，再训代理过滤其余；只继续分析抽样中至少五条域外样本的任务。配平靠下采样而非恢复删除实例；未观察到统一下游收益。建议正文把全量 oracle、部分重标 proxy 和过滤的人工种子分开。
- **已有覆盖：** `TRAIN-DATA` [Ch27：从删除坏监督到尝试纠正监督](../../../../../books/part-04-training-system/27-data.md#从删除坏监督到尝试纠正监督) 已区分保留输入支持、删除、配平、修订谱系及独立回归。该早期实验证实为什么要做分开对照，不足以另立配方。

### New #218 — M3IT v1（5，标准完成）

- [§§3.2–3.3 / Table 3](https://arxiv.org/html/2306.04387v1#S3.SS2) 统一图像/视频任务为视觉输入、指令与文本目标。80 语种翻译行的 train/validation/test 为 0/240,000/184,000；中文任务另有 192,076 条训练实例。翻译用 NLLB-1.3B，并按 FLORES-101 从英语翻译的 BLEU > 20 选语种，不表示目标切片逐条经人工检验，也不是 80 语种训练。
- [§4.3](https://arxiv.org/html/2306.04387v1#S4.SS3) 在 5k 步、batch 64、单任务最多 5k 样本条件下试 0/4/8/16/27 个任务；另一对照使用每任务 1/2/4/8 个指令，不把两条轴混成一个效果。[§§4.1–4.2](https://arxiv.org/html/2306.04387v1#S4.SS1) 的 ROUGE-L 与抽样 GPT-4 评判不证明所有翻译和部署任务泛化。相邻公告见其 replacement #630，当前只复核本窗的 v1，不给后版套用这些数字。
- **仅报告：** `TRAIN-SFT` [Ch29：SFT 的数学仍是条件最大似然](../../../../../books/part-04-training-system/29-sft.md#sft-的数学仍是条件最大似然) 已说明输入/目标和有监督位置；此处是基准转写、数据人口与对照，不改变训练接口或引入已验证的新目标。

## 具名公开时间

### Google AlphaDev：已证实窗前公开

- [DeepMind 旧域回放](https://web.archive.org/web/20230607151140id_/https://www.deepmind.com/blog/alphadev-discovers-faster-sorting-algorithms) 的归档为 `20230607151140`（06-07 15:11:40Z＝北京 06-07 23:11:40）。实际回放为原站文章正文，不是跳转或索引：可核文章标题、June 7, 2023、Daniel J. Mankowitz 与 Andrea Michi 署名、以及指向 [Nature 原论文](https://www.nature.com/articles/s41586-023-06004-9) 的正文链接。
- [现行官方稿](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) 的 `datePublished` / `article:published_time` 为 `2023-06-07T00:00:00+00:00`，只用作日期元数据，不能把午夜当成精确首发时刻。[Crossref](https://api.crossref.org/works/10.1038/s41586-023-06004-9) 的 `created=2023-06-07T16:01:58Z` 是登记创建，不能覆盖归档正文已公开的证据。
- **处置：** 至迟在北京 06-07 23:11:40 已有作者实质公开，早于本窗；不把 AlphaDev 纳入 06-09。没有给出精确最早一秒，也不据此关闭 Google Research Pubs 目录缺口。

### Meta MusicGen：已定位窗外论文公告和作者发布

- [arXiv v1](https://arxiv.org/abs/2306.05284v1) 的投稿为 `2023-06-08T15:31:05Z`（北京 06-08 23:31:05），不是公告。[06-09 00:23:51Z 回放](https://web.archive.org/web/20230609002351id_/https://arxiv.org/list/cs/new) 仍呈 Thu 8 Jun edition、无该 ID；[06-09 00:33:46Z 回放](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new) 实际读到 Fri 9 Jun edition 的 New #290、作者、摘要及 `2306.05284`，北京已是 06-09 08:33:46。相邻回放显示各自保存的版面，不把后一抓取秒当精确上线时刻。 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.05284) 的 `registered=2023-06-09T01:09:39Z` 是登记且晚于此公告回放。
- [AudioCraft 官方仓库 API](https://api.github.com/repos/facebookresearch/audiocraft) 的 `created_at=2023-06-08T06:41:36Z`（北京 06-08 14:41:36）不是历史 `public` 字段；当前可见性不能回推。现存 `main` 的[窗内提交查询](https://api.github.com/repos/facebookresearch/audiocraft/commits?sha=main&since=2023-06-07T16%3A00%3A00Z&until=2023-06-08T15%3A59%3A59Z) 为 0；[原仓最早保留的提交](https://github.com/facebookresearch/audiocraft/commit/5238467a52ad) 时戳为 06-09 05:35:16Z。提交时间不证明私有转公开的时刻。
- [作者模型仓提交历史](https://huggingface.co/facebook/musicgen-small/commits/main) 的初始记录为 06-08 17:28:01Z（北京 06-09 01:28:01），[模型卡提交](https://huggingface.co/facebook/musicgen-small/commit/2e25d17a3dcc0c10faf5cc62f78b00d3eecb01f5) 17:28:56Z，模型文件 18:24:29Z 与 18:36:43Z，均在窗后；是制品历史而非公开可见日志。[论文作者 Felix Kreuk 的发布原帖](https://x.com/FelixKreuk/status/1667086356927901696) 由 [发布平台 oEmbed](https://publish.x.com/oembed?omit_script=true&url=https%3A%2F%2Ftwitter.com%2FFelixKreuk%2Fstatus%2F1667086356927901696) 返回作者、发布文本及原帖日期；状态 ID 的时间戳为 06-09 08:28:55.115Z（北京 16:28:55.115）。帖子明确宣布代码和模型开放，时间也在窗后。
- **处置：** 论文和可证的作者发布不属于本窗；不将投稿或建仓纳入 06-09，也不宣称绝无更早公开。若能取得本窗内带可核时区的作者发布原件、回放正文或公开事件日志，且可读内容可绑定 MusicGen v1 或同版制品，再重开 GitHub/制品早发疑点；仅有仓库创建字段或无内容的事件不足。此核查不替代 Meta 全来源覆盖。

## 交回作者

可据此同步当前六项的实质复核、两项具名时间判断以及上述三处证据口径；本回执不更改日报正文、其他 sidecar、Books、索引或 Learning State。整日仍有 New/Cross 主题筛选、Replace 版本差额、机构入口及正文复核未结；勿将本回执抄成 §6 的整日「通过」。
