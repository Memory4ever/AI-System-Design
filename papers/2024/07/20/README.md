# Daily Research — 2024-07-20

**规范：** V3
**窗口：** 2024-07-19 ～ 2024-07-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:24:36+08:00

## 1. 结论

从当窗公告和具名原始来源筛出 34 个唯一家族，全部完成证据审阅：28 个首发正文（25 项标准、3 项深入）和 6 个深入审阅的实质修订。PQCache 把近似检索与实际 K/V 读集分开，少读不等于无损；MassiveDS 在预训练加建库的预算下把部分参数记忆转到推理语料，但没有证明线上更省；χPO 把受数据覆盖约束的保守性放进偏好目标，不能依其有限理论保证省略真实任务验收。MIGRator 又表明共置推理时，把资源全给当前请求可能耽误新模型上线；只看时延达标率会漏掉后续答案质量。书稿整合 3 项，9 项已有覆盖，其余 22 项仅报告；三处正文及上下文已由非写入者对照原件。未运行或复现论文实现。

## 2. 来源覆盖

主题、停止点、排除和版本对照见[当日原始记录](../_sources/daily-20240720/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)转北京自然日，07-18 的 GPT-4o mini → 07-24 的 RBR；Prover-Verifier 已在 07-17 有同正文。 | 已检查 | 仅公开订阅及具名正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news?subjects=alignment)及官方日期/主题点查；附近 07-17 与 07-31 内容不在窗。 | 受阻 | 单日历史 Research 目录未恢复。 |
| SRC-GOOGLE-AI | [Research 七月目录](https://research.google/blog/2024/07/)和 [DeepMind ICML 预告](https://deepmind.google/blog/google-deepmind-at-icml-2024/)；不按 07-19 预告日期重列论文。 | 已检查 | 是公开可见主题切片，不覆盖内部或不可见目录。 |
| SRC-META-AI | [官方索引第 12 页](https://ai.meta.com/global_search/?page=12)及当日 FAIR/训练/推理主题点查，06-18/20 → 07-23。 | 受阻 | 未恢复 07-19 全 Research 目录。 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml) 06-07 到 08-08；Qwen2 只核当窗 v2→v3，不重列首发。 | 已检查 | 仅公开订阅和具名技术稿。 |
| SRC-DEEPSEEK | [变更记录](https://api-docs.deepseek.com/updates/)和 [官方 GitHub](https://github.com/deepseek-ai)当日定点，V2-Chat-0628 及 07-24/25 为近邻。 | 已检查 | 仅可见发布和具名原件。 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31 与 [MoonshotAI](https://github.com/MoonshotAI)当日主题点查。 | 已检查 | 现代入口不复原所有历史项目。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分路线，未调用。 | 受阻 | 仅在用户明确恢复后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布](https://docs.z.ai/release-notes/new-released)和 07-19 GLM/系统点查。 | 受阻 | 缺目标日研究历史归档。 |
| SRC-BYTEDANCE-SEED | [2024 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)及 Blog US/CN 页；US 论文最近 07-10/29，止于 page 40。 | 受阻 | CN 论文页空；US 露出数与 total 不同，Blog 只见 10 月后。 |
| SRC-BAIDU-ERNIE | [千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)及当日官方域点查。 | 受阻 | 只得到平台可见近邻，缺目标日研究档。 |
| SRC-XIAOMI-MIMO | [小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代 2025-04。 | 不适用 | 当时尚未有该注册项目。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)及 [Agent Tech](https://agent.minimax.io/docs/techblog)，范围限当日模型、训练与系统。 | 受阻 | 缺当日可复查技术历史档。 |
| SRC-ARXIV | [07-19 原始公告](https://web.archive.org/web/20240719020613id_/https://arxiv.org/list/cs/new)三段 500 New、47 Cross、305 Replacement（宽榜原始行，非候选量）；主线主题切到 12 分类，原始筛选与修订见记录。 | 已检查 | 不宣称评过每个宽榜行；用户暂停与双用边界按规定隔离。 |
| SRC-OPENREVIEW | 只为具名 PHAZE 核历史公开纸稿；同题同作者原始 PDF 至迟在 07-07 已可见。ICML 议程不是本窗整批公布。 | 已检查 | 不查暂停单条；PHAZE 不按 arXiv 日期重列。 |
| SRC-STANFORD-CRFM | 只核具名 [FMTI 5 月发布](https://crfm.stanford.edu/2024/05/21/fmti-may-2024.html)与其 07-19 arXiv 同族。 | 已检查 | 非本窗新评估轮次。 |
| 表外：[IBM Research](https://research.ibm.com/publications/scaling-granite-code-models-to-128k-context) | Granite 128K 厂商条目、card 和 arXiv v1 只合并研读一次；论文以本窗公告核公开。 | 已检查 | 厂商页日期无时区，不以权重仓记录回推完整正文首公开。 |
| 表外：[Apple DCLM](https://machinelearning.apple.com/research/datacomp-lm-search) | 对齐作者原文、6 月 arXiv 首稿及 7 月作者权重公开线索，未发现一份不同的目标日发表稿。 | 已检查 | 原论文、权重发布和仓库内部提交是不同事件。 |
| 表外：[Nexusflow Athene-70B](https://huggingface.co/Nexusflow/Athene-70B) | 具名作者 card、commit API、作者发布入口；权重及文档版次可见，提交跨北京时间午夜。 | 受阻 | 无法确认 artifact 何时公开可下载；不以提交或转述代替。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PQCache](https://arxiv.org/html/2407.12820v1) | 2024-07-19 | 近似定位历史位置后回取原始 K/V，改变丢弃历史或全扫之间的路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#将-query-检索成本提前支付到-prefill) 的索引和原状态分离、全成本与回退。 |
| [AutoFlow](https://arxiv.org/html/2407.12821v1) | 2024-07-19 | 将自然语言工作流的生成与固定解释器的效果反馈分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：组合任务得分未验证执行恢复或权限边界。 |
| [WTU-EVAL](https://arxiv.org/html/2407.12823v1) | 2024-07-19 | 比较有/无工具池及需/不需工具的分切，暴露不当调用的代价；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)。 |
| [Why Does New Knowledge Create Messy Ripple Effects in LLMs?](https://arxiv.org/html/2407.12828v1) | 2024-07-19 | 事实编辑的泛化与参数梯度方向有关，不是知识图上相邻即更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测编辑与事实表示的相关性，不是编辑权限或模型内部因果机制定论。 |
| [Regurgitative Training](https://arxiv.org/html/2407.12835v1) | 2024-07-19 | 合成语料可同时损失正确率与多样性，独立保留真实数据对照；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#recursive-data-的控制量不只有比例还包括真实样本绝对注入量) 的真实样本与合成器控制；本项非多轮崩塌证据。 |
| [metabench](https://arxiv.org/html/2407.12844v1) | 2024-07-19 | 用 item response 信息选题，在历史模型留出集检验全卷重构，不把短卷等同全量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练人口限定的廉价代理，不改发布门。 |
| [MassiveDS](https://arxiv.org/html/2407.12854v1) | 2024-07-19 | 推理语料跨度独立于训练 token 和参数，部分取代事实记忆；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择)。 |
| [Token-Supervised Value Models](https://arxiv.org/html/2407.12863v1) | 2024-07-19 | 按生成前缀的最终成功率估计密集 value，而不是逐步给同一个标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖采样策略与数学生成协议，不能作逻辑真值。 |
| [Beyond KV Caching: Shared Attention](https://arxiv.org/html/2407.12866v1) | 2024-07-19 | 跨层复用已计算的 attention distribution、各层仍保 V；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限网络和层跨度，缺线上墙钟对照，不作为默认模型结构。 |
| [BRIGHT](https://arxiv.org/html/2407.12883v1) | 2024-07-19 | 需要先推断检索关系时，语义相似和证据相关不再等价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#同一语义附近也可能存在不同检索关系)。 |
| [Whitening Not Recommended for Classification Tasks in LLMs](https://arxiv.org/html/2407.12886v1) | 2024-07-19 | 同一表示变换可在相似度与分类上反向变化，否定单一各向同性代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：SentEval 固定层/读出，不能替换通常的下游对照。 |
| [R+X](https://arxiv.org/html/2407.12957v1) | 2024-07-19 | 自然视频检索成运动轨迹上下文，控制器不必为每条新示范现场更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务与手部—机器人映射人口有限。 |
| [Leveraging Environment Interaction for Automated PDDL Generation and Planning](https://arxiv.org/html/2407.12979v1) | 2024-07-19 | 用同动作轨迹的环境反馈修正规划域，而非仅要求模型自行补文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在可访问 PDDL 模拟环境，不能推导开放执行权限。 |
| [Agent-E](https://arxiv.org/html/2407.13032v1) | 2024-07-19 | 通过层级分工和操作后 DOM 变化减轻状态描述混淆；2 + 1 + 2 = 5 | 标准完成 | 仅报告：良性网页任务的组合实现，未隔离长期可靠性和权限机制。 |
| [SJF-BSBF](https://arxiv.org/html/2407.13088v1) | 2024-07-19 | 预估任务干扰再配对，靠梯度累积保有效 batch、评估 MPS 类共享值不值得；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) 的共置资格与干扰；局部排程示例不另起机制。 |
| [MIGRator](https://arxiv.org/html/2407.13126v1) | 2024-07-19 | 用重训完成时点耦合当前推理延迟、后续质量和重分区成本；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从固定-job-shape-到-elastic-configuration-portfolio)。 |
| [Compressed models are NOT miniature versions of large models](https://arxiv.org/html/2407.13174v1) | 2024-07-19 | 接近 aggregate 分数并不保持逐样本错误及表示分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BERT 系比较，不泛化到所有 LLM 量化内核。 |
| [Linear-Complexity Self-Supervised Learning for Speech Processing](https://arxiv.org/html/2407.13377v1) | 2024-07-19 | 保同类语音 SSL 目标，替换 context mixer 检验真实训练代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线 wav2vec 2.0 不证明因果流式语音或 LLM。 |
| [χ-Preference Optimization](https://arxiv.org/html/2407.13399v1) | 2024-07-19 | 以混合 χ²/KL 的密度比 link 控制离线外推；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#支持不足时保守聚合也有代价)。 |
| [BEAF](https://arxiv.org/html/2407.13442v1) | 2024-07-19 | 前后配对区分真正响应视觉变化、忽视变化和回答先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成移除能否只改目标属性须核。 |
| [LIMT](https://arxiv.org/html/2407.13466v1) | 2024-07-19 | 训练任务条件的视觉动态和策略，共享再用与推理任务切换分别验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟操作的有限闭集，不证明真实世界长期闭环。 |
| [Scaling Laws with Vocabulary](https://arxiv.org/html/2407.13623v1) | 2024-07-19 | 显式联合优化词表参数、非词表参数和字符预算，而非固定词表后拟合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受训练语料及 tokenizer 的 33M–3B 对照与远端外推限制。 |
| [Weak-to-Strong Reasoning](https://arxiv.org/html/2407.13647v1) | 2024-07-19 | 弱标签初筛和强模型自身的对照优化分两阶段，减少照搬弱答案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自一致和数学 benchmark 不等自然任务标签可信。 |
| [DART-Math](https://arxiv.org/html/2407.13690v1) | 2024-07-19 | 生成前给难题更多拒绝采样试次，而非事后单调按难度排 SFT 数据；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从样本数量到-coverage-contractcurriculum-必须同时管理内容能力与环境) 的覆盖、生成预算与可验证入口。 |
| [Benchmark Agreement Testing Done Right](https://arxiv.org/html/2407.13696v1) | 2024-07-19 | 以模型强度分层和参考集合揭示相关性对人口选择敏感；2 + 1 + 2 = 5 | 标准完成 | 仅报告：聚合参考仍非真值，保留原 release 回归。 |
| [Understanding Reference Policies in DPO](https://arxiv.org/html/2407.13709v1) | 2024-07-19 | 单独改变 reference 与 β，显示更强 reference 也可能不匹配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#reference-policy-仍然存在) 的 reference/β 身份及独立评估。 |
| [Scaling Granite Code Models to 128K Context](https://arxiv.org/html/2407.13739v1) | 2024-07-19 | 联合长样本配比、仓库级 packing 和分段 RoPE 继续预训，再用长短任务回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告：128K 容量不等 128K 真实任务等质量，无解耦配方的普效。 |
| [Visual Haystacks](https://arxiv.org/html/2407.13766v1) | 2024-07-19 | 单/多目标和干扰图数量分离，暴露视觉检索与回答非同一能力；2 + 2 + 2 = 6 | 标准完成 | 仅报告：构造物体人群与视觉系统预算有限，不推广到长视频。 |
| [QuRating v3](https://arxiv.org/html/2402.09739v3) | 2024-07-19 | Table 1 的 PPL selection 对应 ICL 分项更正；重要修订，不重复评分 | 深入完成 | 仅报告：确切更正旧引用，不用单实验宣布通用选数政策。 |
| [Beyond Chinchilla-Optimal v2](https://arxiv.org/html/2401.00448v2) | 2024-07-19 | 长训练预算拟合与训练/部署价格模型扩充；重要修订，不重复评分 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择)，保留具体规模/需求作为论文条件。 |
| [Making Reasoning Matter v3](https://arxiv.org/html/2402.13950v3) | 2024-07-19 | 同一问题/推理干预扩充到更多模型，补反事实监督的边界；重要修订，不重复评分 | 深入完成 | 仅报告：中介只相对可验证文本干预，不推导真正思考过程。 |
| [Transformers Get Stable v2](https://arxiv.org/html/2403.09635v2) | 2024-07-19 | 增训练中方差及视觉域验证，扩大理论静态初始化的证据范围；重要修订，不重复评分 | 深入完成 | 仅报告：仍受矩相关假设和训练形态约束。 |
| [The Linear Representation Hypothesis v2](https://arxiv.org/html/2311.03658v2) | 2024-07-19 | 明确 probe 的线性分离与 intervention/内积识别的条件及自由度；重要修订，不重复评分 | 深入完成 | 仅报告：简化概念和反事实设定，不扩到通用治理或任意隐藏因果。 |
| [QJL v2](https://arxiv.org/html/2406.03482v2) | 2024-07-19 | 增加单层 kernel 对照与 GQA/BF16 能跑的条件；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩索引与共享必须提交同一个-kv-identity) 的压缩收益需经物理路径验收；仅保留原件对照范围。 |

## 4. 证据与知识整合

### [PQCache](https://arxiv.org/html/2407.12820v1)

v1 §3.2–3.4/Fig.4–7：Prefill 每层/head 聚类 Key 子向量并存 PQ codes，完整 Key/Value 下沉 CPU；Decode 用当前 query 对各子码本的内积查表近似排序，提议历史 token 索引，取回相应原 K/V 后才在所选集合与常驻项上算 attention。重算选中项不证明未选项不重要。§4.1–4.3/Tables 2–3、Fig.10：A800 40GB，Mistral-7B-instruct-v0.2（32K GQA）及 LLaMA2-7B-Chat（4K MHA）；相近额外传输预算下 LongBench 大多优于所列稀疏对照，但 Full 平均仍强，H2O(C) 在 GSM8K 一成配置有反侧。TPOT 对照是五分之一读集与 4096 token 的驻留缓存，不能输出生产 batch/concurrency 或尾延迟结论；缺项为 Not Disclosed。PQ 仍扫描历史 codes，每步还有聚类/索引成本摊销和 miss 搬运。Ch45 的近似 selector—原 K/V 交接已覆盖，不把本方法写作无损验证。

### [AutoFlow](https://arxiv.org/html/2407.12821v1)

v1 Fig.1–2、Tables 1–2 将自然语言程序的生成/优化和实际解释器分开；同一个 Mixtral 或 GPT-4 解释器下分别报告 OpenAGI 组合任务收益，便于区分只是换大执行模型与真的改工作流。评估仍依赖任务工具箱、提示方案和结果评分，优化样本与反复模型调用也有成本；不能推出跨环境可恢复、权限可控或部署净省。

### [WTU-EVAL](https://arxiv.org/html/2407.12823v1)

v1 §3/Fig.2 与 §5/Tables 1–5 分一般题、工具题以及有无工具池；一般题本不靠工具时，开放工具且换 ReAct 提示可令若干小模型退步，错误类型又含格式失败与误选，不能把全差异归因于工具实现。有限 Llama2 训练是该人口适配，不证明任何模型都能自行正确判断权限。Ch78 的 tool necessity 与 execution admission 分责已覆盖。

### [Why Does New Knowledge Create Messy Ripple Effects in LLMs?](https://arxiv.org/html/2407.12828v1)

v1 §3–5/Fig.2–4 用 GPT-2 XL 和 LLaMA2-7B 等在 ROME/MEMIT 与受测评价中的 fact→related fact 对读出梯度做余弦关联；包括 negation、over-ripple、跨语种无效样本。可以把“语义相关”换成独立验证的梯度/更新诊断，但相关性不证明高 GradSim 就足以修正事实，也不为任意编辑器签因果。

### [Regurgitative Training](https://arxiv.org/html/2407.12835v1)

v1 Fig.1–4、Tables 1–2 对照人工和不同生成器翻译，同样看 GPT-3.5 微调与从头训练的小 Transformer；合成占比变化时结果退步，错误与词汇覆盖是受支持的解释线索；质量排序、混多个生成器和按拟合“人类相似”混入只能部分弥补。BLEU 等任务指标与拟合归因为作者证据，没分离任意语料、递归闭环或生成器全部因素。Ch27 真实语料边界已覆盖，不添普遍合成崩塌率。

### [metabench](https://arxiv.org/html/2407.12844v1)

v1 Fig.1–2、§2.4/Tables 1–2、§3.1：6 个 leaderboard 卷将 28,632 题缩到 739 项，以模型人口的 item-response 参数与信息量选择、再用 GAM 从潜能力重构全卷。总体均分报告约 0.8 RMSE；逐卷和联合重构口径不同，随机子集对照有并列/不胜，训练样本含相似模型，不能核定未来模型族稀有失效。用途限便宜测量代理，留住完整评估与近界判定。

### [MassiveDS](https://arxiv.org/html/2407.12854v1)

v1 §3.2/Fig.2 在同一大语料索引上模拟 corpus 子比例，按 §4.2–4.3/Fig.3–4 比较追加检索文段后的小模型与 LM-only；前沿含 checkpoint 预训练估计与 177M retriever 的 datastore embedding，flat index 无额外建索引步，不含线上请求的 search、store/refresh 与更长上下文。NQ/TriviaQA 有较清楚的事实回忆收益，较弱 Pythia 在高推理需求任务边际弱；额外检索不代替 reader 的使用能力。§5.2/Fig.6 的 lexical oracle 要用答案，只是上界；检索质量和污染控制会改曲线。Ch7 既有 N/D/推理计算分支，新增独立的可检索语料轴，不能改写成生产成本最优。

### [Token-Supervised Value Models](https://arxiv.org/html/2407.12863v1)

v1 Eq.10/Fig.3 用同生成 token prefix 后的终局正确比例制备密集训练信号，和“每一步所有 token 同标签”不是同一监督对象。Tables 1–3 的 GSM8K/MATH 比较包括 Best-of-256 和 step beam；可支持采样人口上的排序改进，代价是多次 rollout、最终验分与验证器执行，未见一般过程事实核验。附录 Table 5 的 8×A100-80GB 时间是特定 Mistral/搜索路径，不作为模型质量或其他 concurrency 的承诺。

### [Beyond KV Caching: Shared Attention](https://arxiv.org/html/2407.12866v1)

v1 Fig.1–4、实验表：相邻层共享的是当前输入/生成步计算出的归一化 attention weights；被共享的层少算各自 Q/K 并不消除其独立 V，更不是跨请求 KV identity 或重用旧 query。后段小范围重用相对损失较小，范围放大/不适配时有退步；Llama2-7B/Llama3-8B 部分结果还用 Alpaca BF16 适配，和无重训不能混算。论文依据是模型任务结果与理论操作/状态减少，不作 GPU decode 吞吐、长上下文等价或任意层可跳结论。

### [BRIGHT](https://arxiv.org/html/2407.12883v1)

v1 §3–4/Table 2/Fig.3 固定有明确证据关联的查询，考察需用目标、前提或类似解法来找材料的检索。13 种基线中直接检索最好平均 nDCG@10 为 22.1；基于 GPT-4 的查询推理能使 BM25 明显改善，其他 retriever/重排不统一，查询改写也付模型和延迟成本。跨 MTEB 的数字不是相同人口、同任务的增益；无显著文档继续训练提升仅限定作者训练干预，不证明普遍免污染。Ch76 已区分语义邻近、相关关系与证据适用。

### [Whitening Not Recommended for Classification Tasks in LLMs](https://arxiv.org/html/2407.12886v1)

v1 Fig.1–3/Table 1 用 PCA/ZCA 等 whitening 对照固定文本表示，SentEval 分类整体退步、STS 有的模型反而改善；各向同性变好本身不证明下游可分。不是生成模型微调或检索线上反证。回退为在目标模型/层、下游读出和评价人口上保留未变换基线。

### [R+X](https://arxiv.org/html/2407.12957v1)

v1 Fig.3–4/Table 1：VLM 找候选第一视角未标注视频片段，将人手关节和场景压为 3D keypoints 与运动轨迹，已训练的 in-context imitation 消费这些数据并从实时视觉生成机器人动作。12 项有限家庭操作和替代方法对照说明新示范不必触发现场梯度更新，不证明感知提取、手到机器人映射、控制安全或任何陌生环境的鲁棒性。

### [Leveraging Environment Interaction for Automated PDDL Generation and Planning](https://arxiv.org/html/2407.12979v1)

v1 方法与 Table 2 用候选 PDDL domain/problem 执行探索步并对照环境反馈，让 symbolic planner 处理验证后状态，不仅让语言模型自评同一段文本。Best@4 对照包含多候选选择，原 CoT 比较未享有等价搜索机制或反馈；开销取决于可重放环境与真实动作约束。仅研究有限模拟规划，不输出工具授权、开放环境自动执行或安全承诺。

### [Agent-E](https://arxiv.org/html/2407.13032v1)

v1 Fig.2–3 和 Tables 2–3：任务分解与浏览控制分层；对良性页面以变更观察、压缩 DOM 及回传结果辅助状态更新。WebVoyager 的网页成功率对照含整个架构变化，没有把各项贡献、长期停滞恢复和权限检查隔离。保留观察界面经验，不采用自动对外动作、网站规避、攻击或未经授权的执行。

### [SJF-BSBF](https://arxiv.org/html/2407.13088v1)

v1 §IV–V/Fig.2–5/Table II：先 profile job pair、物理分配和 sub-batch 的相互干扰，再在预计共享划算时搭配将开始/运行中的 job；累积梯度维持原有效 batch，不证明任意 batch-norm/数值或 all-reduce 次序等价。4×4 RTX 2080 Ti 实验（30 合成规模的训练 jobs）与另行 trace 240-job 模拟不能合并成一条生产 JCT。贪心共享排队短却可能延长 JCT，支持把并置资格而非仅 GPU 利用率放入调度；已有 Ch63 的共置干扰回退。

### [MIGRator](https://arxiv.org/html/2407.13126v1)

v1 §4.1.3/Eq.6–10 把有效请求定义为按时且正确，ILP 用每秒按时产量乘重训完成前/后的准确率估计；在可行 MIG 实例布局和有限窗口内同时定重训份额和推理份额。Fig.5 有大于 6s 的重配观察，Fig.6 只用空闲实例预热，并保持重训不中断；§5/Figs.7–10 是 A100 40GB、CUDA 12.1 及有限分类模型/到达 traces，不是 LLM generation 的 TTFT/TPOT 证据。Ch63 保留已有静态 profile fit/并置原则，新增什么时候上线更准确模型会反过来改变分片选择。

### [Compressed models are NOT miniature versions of large models](https://arxiv.org/html/2407.13174v1)

v1 受测 BERT-large 和 5 个压缩版本的逐项预测、表示和数据分布比对：同平均分类分数附近也可能错不同样本，各压缩模型也不相同。工程上压缩变体应单做误差切片、校准和成功迁移回归，不用大模型分数替代。安全部分不作为方法采用；不将这一 BERT 实验当 LLM 量化或部署成本定律。

### [Linear-Complexity Self-Supervised Learning for Speech Processing](https://arxiv.org/html/2407.13377v1)

v1 用 SummaryMixing 汇总全局并保留位置特有分支，替换 wav2vec 2.0 context encoder 中的 MHSA；作者 155M、4×A100 对照的预训时间和峰显存下降，MP3S 并非逐任务一致。复杂度与有限训练作业不是实时流式性能；非因果整段汇总、音频长度、训练配置或下游不一样时重验，不外推成通用 attention 替代。本文不引用无法绑定到完整训练设定的降幅。

### [χ-Preference Optimization](https://arxiv.org/html/2407.13399v1)

v1 §3/Eq.8、11、Thm.3.1 用混合 χ²+KL；对 `z=π/π_ref`，`z+log z` 取代纯 KL 的 `log z`，线性项限制高比例外推，log 屏障帮助重参数化。reference 制样与 Bradley–Terry、policy realizability、有界隐式 reward 差下，comparator 覆盖用其自身 `Eπ[z]`，不是分布外支持凭空得到。§4/Figs.1–3 显示过保守亦增加偏差，有限动作例不是大模型 A/B；一般偏好的 §6 明示单策略覆盖的不可行性和另一种迭代设定。不把后续版本经验结果写回 v1，书稿只引入与 ensemble 保守聚合不同的单策略目标机制。

### [BEAF](https://arxiv.org/html/2407.13442v1)

v1 Table 2–3 固定问题对前后场景变化作成对验收，拆出应变/保持的回答、忽视和不一致，传统平均正确率可能掩盖偏好。编辑器可能引入视觉伪影，评估仅及构造物体/关系，不替真实多模态输入检查或普遍 grounding 判令。

### [LIMT](https://arxiv.org/html/2407.13466v1)

v1 Fig.1–4：冻结语言语义向量作为任务条件，联合用于视觉 world model 与 actor–critic，多任务共享不是只给动作分类头；同训练预算比较 Model-Free、其他任务表示及推理切换，支持有限模拟场景中可复用任务条件。闭集任务、相同环境和共享训练轨迹限制结论，未证陌生控制环境、安全闭环或长期视觉预测。

### [Scaling Laws with Vocabulary](https://arxiv.org/html/2407.13623v1)

v1 §3–4/Table 1–3，用字符数对齐不同 tokenizer 的数据，区分非词表参数与 embedding/输出端预算，通过等 FLOPs sweep、导数和参数拟合三路估计。2.87B 非词表模型在固定所测预算下换 32K→约 43K 的有限检查有增益；70B/216K 是外推，既不承诺实测，也未并入低频碎片、跨语言或 serving vocab 执行成本，保留现有 tokenizer 做真实数据对照。

### [Weak-to-Strong Reasoning](https://arxiv.org/html/2407.13647v1)

v1 Table 1–4 及 Stage I/II：弱模型帮提出初始部分训练对，强模型的多答案一致性用于筛选和相对优化，再报告与传统弱监督在 GSM8K/MATH 的差异。强模型可在弱模型错误时恢复一部分表现，但无 verifier 的一致性不必是真值，两阶段数据生成/校验也不是零成本。实验有限，不能证明任意无人工标签的超人类监督。

### [DART-Math](https://arxiv.org/html/2407.13690v1)

v1 §3/Table 1–3 用更多 attempts 给推定难题，正确结果作为训练入口；与 vanilla rejection 对照把靠正确生成率自然得到的易题偏置显式纳入比较。受测开放 7B 生成器、数学终局检查及多模型测试支持覆盖改变，难题预算并非独立充分因果、仍可生成不出正样本，训练集变小也不代表生成预算相同。Ch27 区分可验证入口、候选覆盖与训练份额，已覆盖。

### [Benchmark Agreement Testing Done Right](https://arxiv.org/html/2407.13696v1)

v1 §3–4/Fig.1、4/Table 1：同一对 benchmark 的 Kendall τ 随纳入模型量/强度跨度变化，近邻型号的 agreement 低而全量可高。多参考和分层次报告降低部分方差，仍受共享任务/模型人口，不能把一致性当两者测量同一能力或当真值。发布门保留与部署题型对应的独立 slice。

### [Understanding Reference Policies in DPO](https://arxiv.org/html/2407.13709v1)

v1 §3–5/Tables 1、3、4：Mistral-7B 与 Tulu-2-7B 适配分别扫 β，还换更强/相似程度不同的 reference；不是外部大模型越强越好。同数据/模型家族的 AlpacaEval2 与 preference ranking 受自动 judge 和训练人口限制，保留基准 reference、β、初始 checkpoint 三者身份及独立评测。Ch34 的 reference 机制和非单旋钮边界已覆盖。

### [Scaling Granite Code Models to 128K Context](https://arxiv.org/html/2407.13739v1)

v1 §2–4/Tables 1–4：仓库文件顺序 packing 与长度再配比，加逐段调 RoPE base 的继续预训；另用长短混合指令数据作 instruct 适配。LCC/RepoBench-P 4K–32K、RepoQA 的 retrieval check 和 HumanEval 的常规回归是不同职责，合在一起不证明在 128K 的自然用途等质量。训练配方同时变化，不孤立归因 RoPE 或 packing；保留长/短回归和实际负载测量。

### [Visual Haystacks](https://arxiv.org/html/2407.13766v1)

v1 §3–5/Tables 1–2 生成单/多 needle、配无关图像及对象共现反例；增加图片既可超容量又可能在未超容量时掉准确。MIRAGE 先选视觉证据再回答，有限基准胜模型或文本中介的数字取决于候选数、检索/reader 和评测人口；阶段化节省不代表能够在自由长视频里找齐所有线索。

### [QuRating v3](https://arxiv.org/html/2402.09739v3)

当窗是 v3 修订，[v2 Table 1](https://arxiv.org/html/2402.09739v2#S5.T1) 与 [v3 Table 1](https://arxiv.org/html/2402.09739v3#S5.T1) 对照显示两条 perplexity 选择基线的 ICL 列在 v3 对回 Appendix D：最高 PPL 组 43.5、最低 41.7，二者均低于 uniform 44.9。原公告另称 top-k 纠正，四类质量 top-k 行在两个恢复版本未见数值差异，不代拟业务解释。固定 260B 中选 30B、1.3B 预训规模下，温度采样支持质量—覆盖权衡而非所有标签、规模或配比的普遍结论。

### [Beyond Chinchilla-Optimal v2](https://arxiv.org/html/2401.00448v2)

仅审 07-19 v2 增量：§4–6/Figs.4–7 把极端训练 token:参数比例的拟合敏感性、预期推理需求与训练/推理成本的美元代价放在一起；“训练更小但更久”的方向不是此修订新发明。47 个 MPT 150M–6B 样本和代理 FLOPs/价格不授真实延迟、流量或硬件合同。Ch7 保留训练与部署总预算分账、负载变动复算的主结论。

### [Making Reasoning Matter v3](https://arxiv.org/html/2402.13950v3)

仅审 07-19 v3、对 [v2](https://arxiv.org/html/2402.13950v2) 变化：§2–4/Tables 2–5 扩大模型与任务组的因果中介对照，区分问题改写改变答案和写出的 reasoning 改变答案；Frodo 的反事实监督增加经验支持，但干预文本有效性依赖人工筛选、任务问题及模型反馈。不能由可见文本分解推断所有内部推理路径或模型一般可解释性。

### [Transformers Get Stable v2](https://arxiv.org/html/2403.09635v2)

仅审 07-19 v2 的实质补充：[v1](https://arxiv.org/html/2403.09635v1) 已有初始化矩递推和 DeepScaleLM。v2 Figs.4–6 与 ImageNet appendix 把 forward/residual 及 backward 方差趋势与训练阶段、视觉输入做实证对照；统计均场与相关条件的有限外推不能解释单层实际梯度、loss 泛化或所有优化器。已有框架不作为新机制重新评分。

### [The Linear Representation Hypothesis v2](https://arxiv.org/html/2311.03658v2)

[v1](https://arxiv.org/html/2311.03658v1) 已有表示/解嵌几何论点；v2 §2–4/Theorem 2.2、3.4 把线性 probe 的识别、可干预向量和对 causally separable 概念的内积族条件讲清，给出 nonunique 自由度，不把概念差分等同机制发现。有限概念与受控 intervention 检验不证随意概念在任意上下文可独立操控。

### [QJL v2](https://arxiv.org/html/2406.03482v2)

本窗相对 [v1](https://arxiv.org/html/2406.03482v1) 的 §4/Fig.3 修改是单 attention layer 的 prompt encode/KV 压缩/解码对照及 kernel 覆盖解释。有关 KVQuant/KIVI 与 QJL 的数据按 Llama2 FP16 或 Llama3 BF16/GQA、生成长度 128/64 等分别理解；缺同 BF16/GQA 支持不能当 baseline 慢证据。随机映射的误差界不进入全模型生成等价承诺；Ch45 已覆盖量化/读出/物理开销分责。

## 5. 缺口与下一步

本窗终态保留项：Anthropic Research、Meta FAIR、Z.ai Research、Seed 论文/博客、Baidu ERNIE Research、MiniMax 中英文/Agent 的目标日历史目录缺；需要 2024-07-19 可归日的官方存档、分页原响应或具名公开发布，分别只重开相应 §2 行和相关候选。不用于正面证据、Books 或无遗漏判断。暂停的 Hunyuan 与指定 OpenReview 只在用户授权后恢复；AI for Science 不在本阶段。

Athene-70B 跨 07-19/20 北京日的首公开未定。作者卡和 commit 只能界定仓库内容；[保存的作者技术文章](https://web.archive.org/web/20240809120610/https://nexusflow.ai/blogs/athene)的 07-19 站点日期没有时区，不能仅据此纳入本窗。具体证据边界与唯一恢复位置见[邻窗发现记录](../_sources/daily-20240721/DISCOVERY.md)，不另立请求，不用于本日报或 Books 的正面证据。早于本窗的 FMTI、PHAZE、Prover-Verifier 与 DCLM 不作为本窗缺候选；归属见来源记录。

## 6. 复核

复核者：主协调智能体（非日报作者）；Ch7/Ch34/Ch63 写后检查由独立于书稿写入者的日报作者完成。

结论：通过

核对全部 34 家族的归属、证据与处置，28 项吻合当日 New、6 项吻合 Replacement。分层核对 PHAZE 先公开、原 OpenAI 同稿、CEBench 的估算、QuRating 纠错与 AWQ 获奖重发，以及报告隔离的安全/范围边界；不把未检查的宽榜无关条目或缺档来源写成无遗漏。核三处实际书稿段落、前后条件和回退，对照 MassiveDS §4.3/Fig.4、χPO §3/Thm.3.1/Fig.2–3、MIGRator §4.1.3/Eq.6–10 与 §4.2，保留试验边界；下调证据不足的百分比表达。V3、引用和工作树范围检查。
