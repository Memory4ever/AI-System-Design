# 04-08 Daily：本窗发现与首批准入交接

## 原榜和窗口

- 北京 2025-04-07 = `2025-04-06T16:00Z` 到 `2025-04-07T16:00Z`（右开）。[arXiv 官方日程](https://info.arxiv.org/help/availability.html)的星期日 20:00 `America/New_York` 是 `2025-04-07T00:00Z`／北京 04-07 08:00；不把提交时钟或快照抓取时刻写成论文公告时钟。
- [CS 官方原榜 20250407040405](https://web.archive.org/web/20250407040405id_/https://arxiv.org/list/cs/new)已取原 HTML（HTTP 200，解压 1,885,906 bytes，SHA-256 `1f908f47c552b3c06d7c08f70e50e84f2b403a7b98e1542f2e5f6d8904e0f606`）；页头 `Monday, 7 April 2025`，New 370、Cross 54、Replacement 220，合计 644，同页完整展示。[09:24:09Z 重放](https://web.archive.org/web/20250407092409id_/https://arxiv.org/list/cs/new)解压内容同哈希。[00:10:34Z 重放](https://web.archive.org/web/20250407001034id_/https://arxiv.org/list/cs/new)实际仍为 04-04 榜（未用）；证明抓取日期本身不足。CDX 仅用于定位快照，实际榜头和条目定身份。
- [cs.CL 官方原榜 20250407153735](https://web.archive.org/web/20250407153735id_/http://arxiv.org/list/cs.CL/new)也已取原 HTML（HTTP 200，374,147 bytes），同日榜 New 68、Cross 13、Replacement 35。先按架构/训练、推理/复用、Agent/评测的相关标题定位首批，读下列四项完整历史摘要与各精确 v1 的官方当前身份页。CS 和 cs.CL 重合条目不重复计数；644 是原榜规模，不是初筛数量。未用 Catchup。

## 首批

| 拟入选家族 | 本窗身份 | 给非作者校准的具体增量与边界 |
| --- | --- | --- |
| [SGLang v0.4.5](https://github.com/sgl-project/sglang/releases/tag/v0.4.5) | PyPI 首包 04-07 `07:35:19.964435Z`，GitHub 正式 release `08:33:25Z`，均北京 04-07；见[源字段](SOURCES.md) | 原来的 Llama 4 兼容线索本身不足。正式包将 DeepEP 接入并列出低延迟、异步分阶段与 DP/TP 配置边界；PD 明确是 prototype，改变“已有可验证分离路径”和“生产支持”的判断。限正式包机制与具名差额，不能把 EAGLE3 论文另报首发、不能由厂商亮点推组合可用。拟核 `INFER-SGLANG`/`INFER-PD-DISAGGREGATION` 实际路径。 |
| [Funnel Transformers v1](https://arxiv.org/abs/2504.02877v1) | CS New #23、cs.CL New #11，04-07 榜；精确 v1 | 降低中间序列计算的老方案在 Gemma2 上未必保持质量。比较普通/感知压缩预训练、感知微调、压缩深度与序列恢复；摘要报告深层传播瓶颈，且较大模型并不自动免疫。拟核训练条件和延迟计量，判断何时先改压缩位置或恢复而不是加大模型 (`MODEL-LONG-CONTEXT`)；摘要速度不作结论。 |
| [HyperRAG v1](https://arxiv.org/abs/2504.02921v1) | CS New #56、cs.CL New #27，04-07 榜；精确 v1 | decoder-only reranker 成本不能只靠削减候选数解决；将可复用状态放在文档侧，可能在多 query 下保留 rerank 质量同时让计算转为 KV 读取。拟核文档顺序、分数语义、驻留/回退与是否端到端比较 (`AGENT-RAG`/`INFER-KV-CACHE`)；不把 cache 命中说成向量检索或生成器加速。 |

代表排除（各核题摘及原榜所列的新事件；非质量排名）：

1. [Optimizing Humor Generation v1](https://arxiv.org/abs/2504.02858v1)，CS New #6 / cs.CL New #1。同一采样机制上改变 temperature、prompt 和模型，在开发者技术幽默打分上选工作点；虽与生成配置相关，摘要未给可搬到普通解码的机制或反证，温度偏好不外推。属贡献不足，而非主题名称直接排除。
2. [Automated Survey Collection v1](https://arxiv.org/abs/2504.02891v1)，CS New #36 / cs.CL New #19。电话对话、转录分析、数据库组合用于医疗问卷；摘要的小样本用来评估问卷收集，不增加通用 Agent 状态、权限、反馈或恢复合同。域应用排除，不进入暂缓的科学应用路线。

交独立校准时只核以上 3+2 和榜日/正式包的原件，不代日级验收。下一受影响集合先按主题分层：局部/层级压缩、KV/调度、训练困难度/后训练、工具及多模态；已具名 [Online Difficulty Filtering](https://arxiv.org/abs/2504.03380v1)（CS New #269 / cs.CL New #52）只是后续线索，尚未决定候选。Replacement 仅核有纠错、反证、重要修订等具体信号者，不因在榜逐条关闭。

## 已校准与下一小批

[非作者回执](INDEPENDENT.md)已签首批，三项均 `2+2+2=6`，SGLang 只对本次交付与具名兼容/正确性差额深入；[作者证据](EVIDENCE.md)已就绪，不代正式独立证据。以上两条排除不重读。

同一 CS 原榜补检按训练稳健性、能力测量、工具轨迹和 RL/多模态评价定位；已实读下列 New 的榜载完整摘要与精确 v1 页。该表保留发现理由；四篇 New 与 RMB v2 的[作者证据](EVIDENCE_BATCH2.md)现已完成，可分批供独立核验，MAYE v2 保作者排除。未把榜单总量变成待审队列。

| 具名定位 | 为什么还值得定点处理 |
| --- | --- |
| New #269 [Online Difficulty Filtering v1](https://arxiv.org/abs/2504.03380v1) | 区分全对/全错没有组内信号与“最优难度”论断；下一步核 bound 假设、同预算 GRPO 对照、过滤丢弃的 rollout 费用。 |
| New #44 [How Post-Training Reshapes LLMs v1](https://arxiv.org/abs/2504.02904v1) | 对比 truthfulness 与 refusal 方向的跨 checkpoint 迁移差异是否为有限正反证，不能将可探测性当因果或普遍可控。实际投稿页与 04-07 官方公告日分记。 |
| New #347 [APIGen-MT v1](https://arxiv.org/abs/2504.03601v1) | 先固定可验证工具动作蓝图再模拟多轮对话，核 verifier 是否改变训练数据质量；[作者项目](https://github.com/SalesforceAIResearch/xLAM/blob/main/README.md)标 04-15 代码开放，不当本窗 artifact 或与 arXiv 论文拆作本日两个候选。 |
| New #366 / cs.CL Cross #81 [Do Larger Language Models Imply Better Reasoning? v1](https://arxiv.org/abs/2504.03635v1) | 从三元组预训练的合成图上发现容量过大反例；只待核同预算和图分布、记忆/补边区分，不能泛化成生产 LLM scaling law。 |
| Replacement #488 [RMB v2](https://arxiv.org/abs/2410.09893v2) | 榜标 `Accepted by ICLR2025`，官方版本链定位 v2；[v1](https://arxiv.org/html/2410.09893v1)已有 BoN 与 pairwise、弱监督置信加权负结果，不能重计；[v2 D.3/Table 8](https://arxiv.org/html/2410.09893v2#A4.T8)实增实测区分度：helpful 模型分数标准差 BoN/pairwise 0.121/0.076，harmless 0.132/0.069。不等下游 PPO 有效性；拟只审这类新增论证及相关聚合，重要修订不重新评分，待定点校准。 |
| cs.CL Replacement #116 [Rethinking RL Scaling for Vision Language Models v2](https://arxiv.org/abs/2504.02587v2) | **具名代表排除已独立复核。** [回执](INDEPENDENT.md#maye-v2-代表修订排除)确认两版 Step III 的 token 拼接、重算 mask/位置及轨迹回放依赖相同，四个 HTML 表归一后的组合 SHA-256 相同。图 2 回读亦保原流程；未见实质修订，不重报 v1。这不是其它 Replacement 的终验。 |

## 系统与多模态有界补检

只用 [04-07 CS 原榜](https://web.archive.org/web/20250407040405id_/https://arxiv.org/list/cs/new) 同一页（New/Cross/Replacement，644 条标题字段）。系统组按 `KV cache / prefix caching / speculative / LLM serving or inference / GPU or attention kernel / parallel prefill or decode / paged attention / expert or pipeline parallel / inference latency / quantized LLM` 得 3 条；多模态组按 `vision-language model or action / visual or multimodal reasoning / language-guided robot or manipulation / world model / robotic foundation model / VLA / video generation or diffusion / diffusion language model` 得 15 条，无两组重合。沿标题作初筛，重点读下述相关摘要、精确版本和必要差分；到同一页 Replacement 末尾停止，未扩到邻日/未把其余原榜变成审阅队列。此轮是补检，不代其它主题或全日签收。

| 定点条目 | 实际判断与停止边界 |
| --- | --- |
| New #155 [ProfilingDiT v1](https://arxiv.org/abs/2504.03140v1) | **独立准入 6。** 作者证据已落：去噪时钟与前景/背景复用，在 §4.4/Table 3 具名表文冲突处定点加查；不把摘要加速作通用结论。 |
| New #260 [Sustainable LLM Inference for Edge AI v1](https://arxiv.org/abs/2504.03360v1) | **独立准入 5。** 作者证据已落：28 个 Ollama 变体、RPi 4 功耗实验区分每 token 与每响应能耗，并保留输出长度与质量约束。 |
| New #289 [Verbalized Uncertainty on Corrupted Images v1](https://arxiv.org/abs/2504.03440v1) | **独立准入 5。** 作者证据已落：三个 VLM 的分级图像损坏反例，分开已答校准和区间覆盖，不当线上风险保证。 |
| New #256 [Decentralized Collective World Model v1](https://arxiv.org/abs/2504.03353v1) | **独立准入 6。** 作者证据已落：部分观测下有无通信、集中式与去中心化对照；结论限双 agent 模拟绘轨，不当真实机器人收益。 |
| New #169 [NuScenes-SpatialQA v1](https://arxiv.org/abs/2504.03164v1) | **独立纠正过宽排除，准入 1 + 2 + 2 = 5。** 作者已标准审阅 §§4.1.2/4.2、Table 2；只收定性命中、数值容差命中和 MAE 三口径反例，不扩到驾驶应用。 |
| New #9 [Knowledge Evolves in LVLMs v1](https://arxiv.org/abs/2504.02862v1) | **代表排除已独立复核。** v1 早退概率、层间 JS 和特征可视化是层间阶段观察，未建立可采用的层干预、实际早退调度或可迁移阈值。不从 04-07 的 v2 提交推 v2 也入窗。 |
| New #190 [场景分割 Mamba 适配](https://arxiv.org/abs/2504.03193)、Replacement #469 [户外导航轨迹重排](https://arxiv.org/abs/2408.02454) | **代表排除已独立复核。** 前者是分割适配与分割指标，未验证通用生成架构；后者是领域 CVAE 候选与 VLM 评分，未见改变通用决策接口的修订。不以关键词扩候选。 |
| Replacement #457 [CacheBlend v3](https://arxiv.org/html/2405.16444v3#S9) | **具名局部差分已独立复核。** 对 [v2](https://arxiv.org/html/2405.16444v2) 定点核 Fig. 17、§9。慢存储差距由读取主导是旧图的解释；新增未测量化与跨节点共享是限制，不是新实验或改方法。保限制，不另立正面候选。 |
| Replacement #521 [InterDyn v3](https://arxiv.org/html/2412.11785v3) | **具名局部差分已独立复核。** 对 [v2](https://arxiv.org/html/2412.11785v2) 检查 DexYCB 与失败边界：遮挡泄露物体轮廓、假动作类及深度/非平移退化已有。v3 改放附录并加定性例，HTML 表归一对照未见新增表格值；不重报旧机制/限制。 |

HyperRAG 是已签同一 #56，MAYE 是已签同一 #604/cs.CL #116，均不重加。其余标题只作限定主题定位，主要是综述、特定领域或旧生成应用，未声称逐项审或为每个 Replacement 恢复所有版本。[独立回执](INDEPENDENT.md#末轮系统与多模态准入版本及排除)签具名准入、排除或局部差分；五条 [v1 正式证据与 Books 初判](EVIDENCE_BATCH3.md)也已[独立回读通过](INDEPENDENT.md#末轮五项正式证据回读)，不代日级签收。

## 日级抽查补检与停止点

[独立抽查](INDEPENDENT.md#日级来源抽查发现的仍可执行项)在同一 [04-07 CS 原榜](https://web.archive.org/web/20250407040405id_/https://arxiv.org/list/cs/new)的 New/Cross，用 `autoregress / cache / long context / prefill / kernel / distributed training / shard / MoE / on- and off-policy / GPU / pretraining / retrieval augmented / token pruning / agent` 定位并读具名题摘，止于 Cross #424。作者回查七条原榜身份；只补三条已准入正式审阅和两条决策节，范围排除继承回执，不重开原十三项或遍历 Replacement。

| 原榜条目 | 实际处置与停止理由 |
| --- | --- |
| New #186 [自然语言约束学习 v1](https://arxiv.org/abs/2504.03185v1)、#324 [RANa v1](https://arxiv.org/abs/2504.03524v1)、#355 [Crosslingual RAG v1](https://arxiv.org/abs/2504.03616v1) | 精确 v1 均在 04-07 公告，独立准入 6/6/5；[作者证据与仅报告处置](EVIDENCE_BATCH4.md)已落，待独立正式回读。 |
| New #60 [VARGPT-v1.1](https://arxiv.org/html/2504.02949v1#S3) | **贡献澄清后不入选。** §3.1 保留理解 next-token 与生成 next-scale 两路径，但 backbone、视觉训练损失等有变；§3.2.3 的全参数编辑 SFT 用 11,325 个 StyleBooth 样本，§5.1/Fig. 9 只有定性编辑例，§6 明限风格迁移、细指令可能漏。原体系能承载这种适配，不是整版结构未变；组合换 backbone、数据、分辨率和训练后，§5 的整版对比没有隔离哪个改动可替代新增架构，亦未验证通用编辑边界。止于上述正文，无逐版/实现扩查。 |
| New #170 [EDC²-RAG](https://arxiv.org/html/2504.03165v1#S4) | **贡献澄清后不入选。** §§4.2–4.4 是先以与 query 最近者作簇根，再按与根相似度组簇；对每簇整体做 query-aware LLM 摘要，不是选择一个代表文档/证据句。原文保留摘要不成则回原文或跳过。§6.1.3/Table 3 的重复率对原始检索与直接压缩，平均 F1 有小增益但不是每档都赢；§6.3.1/Table 5 在相当簇数/压缩比的 WebQ 分组对照有实际差异（动态/随机/均分 Avg `87.25/86.69/86.78`），亦有反向档。对照只说明这一摘要流水线里分组会影响质量；未比直接检出、去重后保原证据或等端到端费用。§8 仅承认额外 API 开销，无可据此替代原证据选择的质量/成本边界。止于上述，不作正式评分或全实验扫描。 |
| New #227 [ABM 综述](https://arxiv.org/abs/2504.03274v1)、#265 [GPU 声源定位](https://arxiv.org/abs/2504.03373v1) | **独立代表范围排除。** 前者针对社会科学仿真有效性，后者是非模型的专用方向定位内核；没有新的 Agent 系统机制或模型运行机制。不继续看全文。 |
