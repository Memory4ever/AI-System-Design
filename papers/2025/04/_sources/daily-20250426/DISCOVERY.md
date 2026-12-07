# 2025-04-26：北京时间 4 月 25 日发现记录

窗口为北京时间 2025-04-25，UTC `[2025-04-24T16:00:00Z, 2025-04-25T16:00:00Z)`。不改其他日报的既有日期，不访问混元、不用 Catchup。

## arXiv 原始公告

[2025 当时公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)中的 Thursday 20:00 EDT 对应北京时间 04-25 08:00；[当天原榜](https://web.archive.org/web/20250425050241id_/https://arxiv.org/list/cs/new)在 04-25 05:02:41Z 捕获，页题 Friday, 25 April 2025，三组 377 New / 42 Cross / 244 Replacement，HTML SHA-256 `22a1fb6dbd0f8bf55dad255f4f543fcccf43b178d61e75d2f27a94ec0ee98298`。逐组分别看新稿、交叉列出和旧稿更新，不按月份 ID、投稿日或推荐流定归属。

### 首批建议，待独立准入

已读首批完整题摘；在以下近窗 ID 上定点对读精确 v1 和已知更早同核/撤回标识。Mencius 的[首批准入](INDEPENDENT.md)已完成，作者证据见 [EVIDENCE](EVIDENCE.md)，不等于独立正式证据或 Books 签收。

| 精确材料 | 所属问题与拟核差额 | 初拟分 |
| --- | --- | --- |
| [Backslash](https://arxiv.org/abs/2504.16968v1) | 把速率（可压缩信息表示）放进训练目标，与固定位宽的训练后压缩区分；核结果所称内存是什么及无损条件。 | 2+2+2=6 |
| [Automated Hallucination Detection](https://arxiv.org/abs/2504.17004v1) | 形式化语言识别的论证区分正例与有标签反例；验证未知目标语言、序列极限和已知可数集合的条件，不外推生产检测。 | 2+2+2=6 |
| [Sailor](https://arxiv.org/abs/2504.17096v1) | 动态跨区异构训练把内存与 runtime 模拟、布局搜索和执行连接起来；核搜索误差、同步和带宽前提。 | 2+3+2=7 |
| [MCAF](https://arxiv.org/abs/2504.17213v1) | 长视频先由粗粒度证据选择帧段，再做时间扩张和置信度触发重新选择；对照实际复杂度和有错仍停止。 | 2+2+1=5 |
| [HMI](https://arxiv.org/abs/2504.17449v1) | 共享通用参数、领域树、任务参数切换，分解租户异质性；核适用 BERT/GPT 构造与 prompt/LoRA 多租户区别，不泛化租户规模。 | 2+2+2=6 |
| [L3 DIMM-PIM](https://arxiv.org/abs/2504.17584v1) | 将长上下文逐 token attention 搬到可扩容量的 DIMM-PIM，GPU 保持其他路径；校验 MHA 条件、跨层对齐和模拟范围。 | 2+2+2=6 |
| [Energy Considerations](https://arxiv.org/abs/2504.17674v1) | 用输入/输出 token 分桶与 batch 分布连接 serving 优化和实测能耗；核覆盖边界、分桶偏差及不同 SLA 不能直接比。 | 2+3+2=7 |
| [Sparse Frontier](https://arxiv.org/abs/2504.17768v1) | 同算量比较不同模型，分别改变 prefill/decode 稀疏并检查上下文任务中的准确性退化；核何处只是经验拟合。 | 2+3+2=7 |

其他首轮已有摘要：`16977` 单独就低资源 Indic NER 的分词比较，SentencePiece 并非与 BPE 互斥算法，未立刻作为机制增量；`17376` 是 Qwen2.5-0.5B 与特定 KV260 的 AWQ/FPGA 合成对照，先限硬件报告，待核能否区分机制；`17263` 学习尺度和非均匀码表，但摘要提供的代表收益是 ResNet34/ImageNet，不直接投影 LLM；`17490` 的深度 RL 可塑性基准和 `17665` 的数学程序接地评估先存窄候选发现，尚未定贡献。旧稿 `2406.17276`（OPT-Tree）、`2504.15364`（KeyDiff）待核当日精确版本及实质差分，不重记首次公开。其余同义主题和相关修订还需按源合同继续筛，不把 663 个条目变正文队列。

## 机构窗口的实际发现

- **ERNIE：** [Create 2025 官方日期与正文](https://cloud.baidu.com/news/news_01bea4b7-a6b4-432d-a8cb-647c288c7fda)原页面写 `2025-04-25 18:02:01` 并对应当日大会，披露 4.5 Turbo / X1 Turbo、相对报价及 X1 基于 4.5 Turbo；未给可拆分训练/解码实现差异或把公开报价还原为 compute 的证据。仅保留这一可定时的发布记录，不把摘要性能/价格等同机制。技术目录仍待定点。
- **Qwen：** [Qwen3 官文](https://qwenlm.github.io/blog/qwen3/)列 04-29，未把之后版本外推到本窗；[04-29 原目录](https://web.archive.org/web/20250429124527id_/https://qwenlm.github.io/)与 03-28 QVQ-Max 是相关 Blog 的相邻切片。
- **Moonshot：** [固定 README 的官方条目](https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/8d79a4e48c6053651ff5933f2a12e72e07745319/README.md)把 Instruct 和报告标为 04-25，另一作者记录标 04-26，须按同期实际公开原件和时间区间定位，不强行定日。不合并两天，不将后到的 Base 权重作为本日事件。
- **OpenAI：** [实际官 RSS](https://openai.com/news/rss.xml) 1,436 项按原时钟夹窗，04-24 00:00Z 的 Business 与 04-29 18:00Z 的 GPT-4o 复盘相邻，无窗内 RSS 项。[04-26 Research 实档](https://web.archive.org/web/20250426115836id_/https://openai.com/research/index/)为下一自然日快照，所见前端技术卡仍是 o3/o4-mini；只核这两个官方入口，不从抓取日定新事件。
- **Anthropic：** [04-26 04:33:44Z 历史 News](https://web.archive.org/web/20250426043344id_/https://www.anthropic.com/news)上端实际为 04-23/04-21，旧风险与治理条目不给新增系统证据。[Alignment SDF 具名原文](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/)标 April 24；只定点考虑非敏感合成语料的普通知识行为，不于本日重评或凭无时区日期移入本窗。Research 和 Engineering 需同日归档后界。
- **Google：** [Research 月档](https://research.google/blog/2025/04/)实见 04-24/04-23 两卡，无 04-25 技术卡；未读暂缓的 AI for Science 原件。[DeepMind Publications p2](https://deepmind.google/research/publications/page/2/)的 04-26 Relaxed Recursive Transformers、ICL 与 Generative Ghosts 卡后邻为 04-24 MELODI，不以“日期夹窗”外推 Google Research Pubs 独立底层目录或 Blog。后两实际切片仍待补。
- **Meta：** [官方 p8 同筛选器](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8)返回的已保存完整 282,453 B 原 HTML 中，可复查 04-25 [ReasonIR 具名卡](https://ai.meta.com/research/publications/reasonir-training-retrievers-for-reasoning-tasks/)。它有合成 query/hard-negative 训练及 BRIGHT 对照的实质摘要；[arXiv v1](https://arxiv.org/abs/2504.20595v1)提交是 04-29 09:49:28Z。04-25 请求的 [Wayback 可读结果](https://web.archive.org/web/20250518033419id_/https://ai.meta.com/research/publications/reasonir-training-retrievers-for-reasoning-tasks/)实际重定向到 05-18 03:34:19Z，只证明后界。同族 [官方模型元数据](https://huggingface.co/api/models/reasonir/ReasonIR-8B)创建 04-03 08:28:38Z，[早期文件提交](https://huggingface.co/api/models/reasonir/ReasonIR-8B/commits/main)有 04-03 上传、04-08 代码，不能证明当时对外可见；GitHub Releases 未见本窗正式发行。只把 04-25 作卡片日期，具名正文/制品公开证据不足，继续定点核，不移入任何既有报告。
- **Seed：** [论文 token40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=40)新请求仅返回分页元数据，实际原始缓存的完整 19 项含 04-24 ID93、04-25 ID270、05-02 ID267。[官卡 ShadowKV](https://seed.bytedance.com/en/public_papers/shadowkv-kv-cache-in-shadows-for-high-throughput-long-context-llm-inference) 04-25 指向旧 [arXiv v1](https://arxiv.org/abs/2410.21465v1) 家族，页面无具名新机制、定版 diff 或新制品，不把卡片重列另作首发。[Blog token0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=20&page_token=0)原数组 17 项，04-23 ICLR/05-12 邻接。本结论只盖实际取得的 2025 分页。
- **MiniMax：** [官方 MCP PyPI 原发布账](https://pypi.org/pypi/minimax-mcp/json)的 .13、.14 上传分属北京 04-21 和 04-30，不能从文档提交推可执行本窗 release，也不代表 MiniMax Research 目录已覆盖。
- 其余机构缺口按日报各行继续；未用当前目录空结果代历史零命中。

## 原榜具名续筛与三项修订差额

复用当日原始 HTML，实际复算 SHA-256 为 `22a1fb6dbd0f8bf55dad255f4f543fcccf43b178d61e75d2f27a94ec0ee98298`，同一页头及 New #1–377、Cross #378–419、Replacement #420–663。就相关标题做有界定位：speculative / draft、KV cache / long-context、attention kernel / parallelism、MoE、serving、agent evaluation / tool use、continual pretraining、reasoning RL、VLA / world model。其他同义词和交叉类的临界项未据此宣称已穷尽。下列具名项读完整题摘；只定点打开决定准入或修订的段、表，未作新正式证据。

- **Replacement #605 KeyDiff：不重复。** [原 v1](https://arxiv.org/html/2504.15364v1#S3) 与 [本窗 v2](https://arxiv.org/html/2504.15364v2#S3) 的有序文本投影逐项同：134 段、56 个 caption、29 张 HTML 表、65 个公式，23 个 image 节点的文本/alt 亦同（未作图像像素审计）。取 §3.2–3.3 和 §4 作为机制/评价判据，未见新增项，不由后来的 v3/v4 回填。原 [04-24 日报](../../24/README.md#keydiff) 归属不改。
- **Replacement #582 SWE-PolyBench：本次 v2→v3 不重复。** [v2](https://arxiv.org/html/2504.08703v2#S5.SS2) 与 [v3](https://arxiv.org/html/2504.08703v3#S5.SS2) 的 63 段、18 个 caption、13 张 HTML 表、6 个公式有序文本同，唯一 image 节点文本/alt 同（不声称图像二进制相同）。定点证实通过率与 CST 取证指标没有新口径；不跑 harness，不复现漏洞或给攻击流程。首发 [04-15](../../15/README.md#swe-polybench-v1) 不搬日。
- **Replacement #462 OPT-Tree：报告留版本边界，不重复建算法候选。** [v3 §4.4–4.6](https://arxiv.org/html/2406.17276v3#S4.SS4) 对 [v4 §4.4–4.5](https://arxiv.org/html/2406.17276v4#S4.SS4)：两版主 Tables 1/2 对照数相同，阈值依 draft/target 成本的结论未变；v4 去掉单独时耗拆分、改在 Limitations 提醒硬件与 EAGLE 框架限制。随机采样 Table 3 保留 OPT-Tree 各行，删掉 v3 的四行 `†EAGLE` 固定树对照。v3 §3 的总体例图计根（3.07），优化子树段已另说不计根；v4 例图不计根（2.07），不是真实 accept 变化。不能把两个数字或被删对照拼成 v4 性能新证。现见是同一 draft-tree/verify 机制与旧可比实验的删节，不把会议/期刊身份另作首发；此删节作为版本使用限制交独立抽检。
- **New #196 Qwen2.5/KV260：作者建议贡献排除，供抽检。** [v1 §III-B](https://arxiv.org/html/2504.17376v1#S3.SS2) 确有量化权重流式解包、FP32 MAC 与 CPU 非线性分置；但 [§IV/Table III](https://arxiv.org/html/2504.17376v1#S4) 的 5.10 token/s 是协同模拟，2.80 是 baseline；WNLI 64.79→61.97，988→443.81 MB 是模型文件口径。没有把 AWQ/分置/执行流水单独控制的结果，不能认作板上净收益或可迁移阈值。#23 Indic NER 与 #141 ASQ 沿用首批独立抽样；#239 Plasticine 的完整题摘主要新增 RL 可塑性评测/实现汇总，未给会改变当前训练机制选型的对照边界，作者不拟入选。

### 第二批拟入选，待独立准入

| 榜位、精确原件 | 拟核设计差额 | 初拟分 |
| --- | --- | --- |
| #193 [LiveLongBench v1](https://arxiv.org/html/2504.17366v1) | 不是把现有 benchmark 换到直播：冗余输入下，[§4.2](https://arxiv.org/html/2504.17366v1#S4.SS2) 对照给出保位置低位 KV 与删冗余文本的不同检索/推理取舍，能改变按任务选压缩路径；只限转写和该任务分层，不从“保持 token”推出低精度无损。 | 2+2+2=6 |
| #319 [Evaluating Grounded Reasoning v1](https://arxiv.org/html/2504.17665v1) | 可执行且答对的程序不一定体现相应数学规则；[§5.1–5.2](https://arxiv.org/html/2504.17665v1#S5.SS1) 区分结构分类、人工语义标签、执行得分及难度转移，能改变 code-assisted 评测的指标组合；不把类别相关当过程因果或记忆证据。 | 2+1+2=5 |

补查 distill / quantization、retrieval / rerank、GPU bandwidth / load balance、feedback / alignment / safety 同义词；下表同样只读完整题摘及准入相关局部，不是新的正式证据。

| 榜位、精确原件 | 拟核设计差额 | 初拟分 |
| --- | --- | --- |
| #57 [Ordered AR v1](https://arxiv.org/html/2504.17069v1#S4.SS7) | 先学任意 patch 采样顺序，再将模型实际提取的顺序用于后段训练。[§5.3](https://arxiv.org/html/2504.17069v1#S5.SS3.SSS0.Px3) 有同 epoch 的随机顺序对照；待分清顺序提取的额外成本、空间位置和图像生成质量，不以“语义因果”解释所有差距。 | 2+2+2=6 |
| #85 [MIRAGE v1](https://arxiv.org/html/2504.17137v1#S4.SS1) | 同问改用无上下文、oracle 片段或混合上下文，区分检索没找到与生成没用好；不能把混合上下文失败认成对抗攻击或识别唯一因果。 [NAACL 官宣](https://2025.naacl.org/)的 proceedings 发布是 04-29，[同名 Findings](https://aclanthology.org/2025.findings-naacl.157/)的 April 月字段不改本窗 arXiv 公告。 | 2+2+2=6 |
| #163 [UCCL v1](https://arxiv.org/html/2504.17307v1#S3.SS1) | CPU 可演进 transport control、NIC/GPU 仍负责数据快路径；跨 NIC 不能默认用同一 transport。[§6.1](https://arxiv.org/html/2504.17307v1#S6.SS1) 的 EFA all-to-all 正侧与 CX 大消息 all-reduce 反侧分开，不用后续 USENIX 版。 | 3+2+2=7 |
| #250 [Generative Retrieval over Dynamic Corpora v1](https://arxiv.org/html/2504.17519v1#S4) | 新增文档时，文字 ID 与固定数字 ID 的可达性不同；多 ID 方案在推理端还要计约束搜索与候选合并。待核何谓无额外重训、是否真的检索未见文档、旧集合反侧和交叉分母。 | 2+2+2=6 |
| #101 [NeuS-E v1](https://arxiv.org/html/2504.17180v1#S4.SS4) | 用时间逻辑检测最弱命题并定位具体视频段供编辑，不是全视频统一重生成；[T2–3](https://arxiv.org/html/2504.17180v1#S6.T2) 有命题对齐改善、VBench 反退及不同输出时长。待核编辑预算/外部服务收费和评测与 verifier 同源风险。 | 2+2+2=6 |
| #255 [Text-to-Image Alignment through Step Selection v1](https://arxiv.org/html/2504.17525v1#S4.SS4) | 同一梯度修正放在不同去噪步骤的效果不单调，颜色与实体的合适区间可分开。[§4.1](https://arxiv.org/html/2504.17525v1#S4.SS1.SSS0.Px4) 是验证集上选固定步、不是逐请求学习在线策略；需计反传成本，限制到受测模型和采样器。 | 2+1+2=5 |

**重要修订拟入选，不重复评分。** #583 Transferable Text Data Distillation：[v1 §5](https://arxiv.org/html/2504.09818v1#S5) 对 [v2 §5.1–5.2/T3/T5/T6](https://arxiv.org/html/2504.09818v2#S5.SS1)，随机选择对照由单列值改三次汇总（52.7 ± 0.2 与 NACD 53.6 ± 0.4）；新增 10%/0.02% 与 Dolly 下 prompt 长度和正则敏感度。变化关系到有限数据预算的解释，不能由重复、误差棒或标题声称有正式显著性检验；需独立确认精确修订增量。#523 Model Alignment Search：[v3](https://arxiv.org/html/2501.06164v3#S2) 对 [v4 App. A.4/Fig. 7](https://arxiv.org/html/2501.06164v4#A1.SS4)，新增 CKA 基线采样协议和与干预指标的对照；受限 GRU/LSTM/小模型的相似分与干预准确率并非同量纲，不把 UniMAS 等已存在机制重算首发。#447 AIME-NoB：[v1 §4](https://arxiv.org/html/2404.18896v1#S4) 对 [v2 App. H–J](https://arxiv.org/html/2404.18896v2#A8)，既有机制不是本窗新作，新增逐任务/对照结果、替代真实 reward 的分支和两类障碍的条件上界；只值得核这三处对原机制边界的改动，不把模拟环境、可表达性或 KL 前提变成现实模拟器保证。

**仍不入选。** #42 用单线程 MS MARCO 研究独立检索执行，题摘没有与 LLM 消费端连动的对照；#175 的交互式事实树证据是案例/访谈，未给独立事实可靠性对照。#599 的 [v2 A.2](https://arxiv.org/html/2504.14732v2#A1.SS2) 将辅助表达式分母上界的 `k-1` 改为 `K-1`，与相邻类别归一写法一致；所比算法/结果未新增对照，不另起新机制。#237 的水印攻击与 #500 的 jailbreak 表征修订只标防御性范围排除，未读取或传播攻击细节、复现或规避流程，不把旧稿的技术化攻击解释当作防护评估完成。

**#273 DeepDistill 暂不主张可移植结论。** [§3.2](https://arxiv.org/html/2504.17565v1#S3.SS2) 是按同问多次回答的评分变异和类别阈值共同筛选，不能把变异单独认作题难。[Tables 1–2](https://arxiv.org/html/2504.17565v1#S4.T2) 是配方/阶段对照；32B 第二阶段 AIME2024 75.8→77.9 而 LiveCodeBench 64.2→61.7。该定点未见同数据量、同学习率的 CV 难度选择对照，暂作作者贡献排除交抽检，不把单项 AIME 当筛选规则效果。

**独立抽检后改判两项。** [#42 与 #273 定点回执](INDEPENDENT_STAGE2.md#代表抽检两项排除改判待作者投影)证实各自有独立的可采部分：#42 的保序 sparse top-k 父块上界不必在整条 LLM 链路重测才进入检索主线；#273 的具体 72B 学习率对照不能被 CV 筛选证据不足一并排除。回读其固定 v1 的方法、结果和反侧，均 6 分标准、仅报告，已进 [§3–4](../../26/README.md#3-候选与判断)。保留原排除中的适用性限制，不沿用其准入结论。

**Cross 与世界模型停止点。** 按原榜 #378–419 浏览 42 个 Cross 标题，额外读 #378、#409、#417 完整题摘；#378 的 primate 视觉归因与 #417 的深 GP 在 CASP/ESR 评测无当窗可转述模型系统增量。仅 #409 [EnVAE v1](https://arxiv.org/html/2504.17622v1#S3.SS2) 拟准入（2+2+2=6）：以样本 energy score 代显式 likelihood，并在局部线性、较窄后验条件下用近似降低采样次数；[§4.3](https://arxiv.org/html/2504.17622v1#S4.SS3) 的训练成本与失配边界有原件，未核实正式结论。其余明确是垂直任务、通用数学算法、物理和量子条件等，按标题止步。#430 MUVO [v3](https://arxiv.org/html/2311.11762v3#S3.F6) 与 [v4](https://arxiv.org/html/2311.11762v4#S4.F5) 的 50k 预训/冻结/可训 occupancy 对照已有，2D latent/多模态融合亦已有，只收改写事实；新增官仓文字不是当日权重发布，[官仓 Releases](https://github.com/fzi-forschungszentrum-informatik/muvo/releases)实见 06-11 两组，不将它倒填。#525 Robotic World Model [v2→v3](https://arxiv.org/html/2501.10100v3) 对读显示删除 NeurIPS checklist；25 个 caption 和 11 表可读投影相同，未见新增正文块，不从 v4/v5 回填。以上按原榜顺序命中边界结束；相关会议具名首公开项按来源记录，不由 Cross 42 个标题或单一检索式声称零遗漏。

第二批合计九个首发（八个 New、一个 Cross）和三个重要修订，均只请求独立准入，不作正式证据。已关闭的具名修订不新增候选，不把原榜 663 条转成待审阅队列。

## 来源补核与可交接的停止点

- **Google：** [DeepMind Blog p7](https://deepmind.google/blog/page/7/) 实读近窗 Music AI Sandbox 卡（上邻五月、下邻 Gemini 2.5 Flash）并核推文以外的[官方原文](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)：页头 04-24，Lyria 2、工具变化、美国扩大资格，无足够训练机制或可比模型实验给本报告入候选；不按搜索时刻或月标签挪日。[Publications p2](https://deepmind.google/research/publications/page/2/) 与 Research 月 Blog 沿用实际切片。独立的 [Google Research Publications](https://research.google/pubs/) 当前入口只可见年度筛选；本次尝试 2025 条件页未取得可读结果，不重试该访问，既不能用年粒度当日级结果，也不能以 DeepMind Publications 代它。重开需可定日的 Google Research Pubs 结果或具名一手正文。
- **Anthropic：** 沿用实际 04-26 04:33:44Z 的 News 上界。[Engineering 分类索引](https://www.anthropic.com/engineering?type=research) 的早期已索引列表见 [04-18 Claude Code](https://www.anthropic.com/research/claude-code-best-practices) 与 [06-13 多 Agent Research](https://www.anthropic.com/research/multi-agent-research-system)，两篇官方正文页头已分别核；当前回包到 06-18 后为 See more，不能把当前第一页称为有完整 4 月历史。独立 Research 当前只是新版专题，Engineering 页号尝试及归档定位未返回可读历史页，不重试失败入口。SDF 仅沿前记、不再重开，不把 04-24 无时区日期搬入。重开需当期 Research/Engineering 的可读历史页或新具名定时事件。
- **Meta：** 实读既有 p8 的 24 个发表卡链接，日期邻接并非严格排序，但 ReasonIR 卡确显示 04-25，上邻 LlamaFirewall 卡为 04-28；只采用 [ReasonIR 官卡](https://ai.meta.com/research/publications/reasonir-training-retrievers-for-reasoning-tasks/)的当前日期标签和载明机制，不把官卡现在的 PDF 链接、04-03 HF 创建/上传、05-18 实档或 arXiv 04-29 提交作 04-25 正文公开证据。单列一次精确缺口：能把同一本正文/制品锚定在本窗的实档或作者具名正式声明；不因该项欠日期再扩大 p8 结果页。
- **Moonshot：** 仅为 [Kimi-Audio 同核归属](../daily-20250427/INDEPENDENT.md) 定点复用相邻日已经过作者与独立实际核查的原件：官方 Research 卡 04-26、固定仓 README 04-25 无时区；[同期 PDF 实档](https://web.archive.org/web/20250425164501id_/https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/master/assets/kimia_report.pdf) 为 UTC 04-25 16:45:01，即北京 04-26 00:45:01 前可读，只给后界。同核后续 arXiv 改头标/单位字形，不算另一个技术事件；当窗不收，不移日期。相邻原始平台 Blog 的 04-07→05-06 切片可复用，只限该入口。只在可还原第一可见日的同期发帖、时标、公开实档到手时重开。
- **DeepSeek：** [Research 首页](https://www.deepseek.com/)只列当前产品；实际 [API 更新史](https://api-docs.deepseek.com/updates/#date-2025-03-24) 相邻 03-24 V3-0324 和 05-28 R1-0528，不是 04-25 新 API；[V3 Releases](https://github.com/deepseek-ai/DeepSeek-V3/releases) 唯一可见 v1.0.0 为 06-27 的存档/DOI 项，不把它倒作模型首发。覆盖限官方更新史与具名主模型仓，没有把当前 Research 首屏当历史全目录。
- **Z.ai：** [Research](https://www.zhipuai.cn/zh/research) 本次未取得可读返回，不重试该入口；[GLM-4 官仓历史声明](https://github.com/zai-org/GLM-4/blob/main/README_zh.md)列 04-14 GLM-4-32B-0414、后邻 07-02 GLM-4.1V；[现有 API 发布列表](https://docs.z.ai/release-notes/new-released)无 2025-04 历史可用。重开需旧 Research 实际日级回放或新具名正式材料；两个分支不作全机构零发。
- **ERNIE：** 保留当日 Create 2025 具名发布；[旧 Blog 路径](https://ernie.baidu.com/blog/zh/)当前呈新版主页与 2026 最新动态，归档定位未取得可读目标，不改用当前卡片证明历史零。[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)是不同制品入口，不能把该仓后来的 release 当 4 月闭源 Turbo 的架构证据。只在取到同期技术目录或披露足以复查的 Turbo 设计对照时重开，不因营销价格反推成本。
- **MiMo：** [小米官方开源时间线](https://tech.mi.com/opensource)对 MiMo 首版只给 2025-04；其[固定最早技术说明](https://raw.githubusercontent.com/XiaomiMiMo/MiMo/13f6091d654e35e86c306d95a543751a1dce6218/README.md)的 04-30 主线及 [HF 最早提交](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base/commits/main)所见 04-29/30 均在窗后，04-26 仅 GitHub 仓创建字段。时间线中另一个 04 月 MiDashengLM 信号与[官方仓](https://github.com/xiaomi-research/dasheng-lm)明称 08-04 初版、[小米年报](https://ir.mi.com/system/files-encrypted/nasdaq_kms/assets/2026/04/28/5-29-08/Xiaomi%202025%20AR_EN.pdf#page=119)亦为 8 月相冲突；具名 7B 正式权重不据粗月卡入窗。限这两个实际型号，不从提交倒推出全球首发。
- **MiniMax：** [英文 Research](https://www.minimax.io/blog)和[中文 Research](https://www.minimax.cn/blog)当前卡不是 2025 年 4 月档；旧 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)实际转到 [Code Research](https://code.minimax.io/docs/techblog)，所见下界为 2026-09-19，不能填旧档。具名 [Speech 02 公开原件](https://www.minimax.io/news/minimax-speech-02)为 05-16，MCP 用本日已见 PyPI 相邻上传。剩余精确缺口是 04-25 当期中英文 Research/技术原始目录或独具新技术差额的具名原件，不把现页重定向和 MCP 空窗外推为机构零。
- **ICLR / OpenReview 触发：** [ICLR 会期](https://iclr.cc/Conferences/2025/Dates)核主会 04-24 至 04-26；[Google 04-25 日程](https://research.google/conferences-and-events/google-at-iclr-2025/)具名 VLM In-Context Value Learners 对应 [2024-11 的 arXiv v1](https://arxiv.org/abs/2411.04549v1)，不把海报日作首发。[Hidden State Matching 官方 poster](https://iclr.cc/virtual/2025/poster/30163)有 CKA 匹配不同维度、改变可用学生尺寸的相关增量，实际点入唯一 [OpenReview forum IcVSKhVpKu](https://openreview.net/forum?id=IcVSKhVpKu) 到验证页，停止、不重试。公开会议摘要及不同附件搜索命中未确认精确公开日期，不作本窗候选。重开只要该 forum 的带发布日期公开原件或能定日的同版原始公开记录。未扫会议论文集。OPT-Tree 的 [TACL DOI](https://doi.org/10.1162/tacl_a_00735) 只确认出版身份。
- **暂停：** 混元未访问、不替代。没用 Catchup，未绕验证、限流或走镜像。
