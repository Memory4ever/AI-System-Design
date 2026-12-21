# 2023-10-31 来源账

本日来源窗为北京时间 2023-10-30，UTC `[2023-10-29T16:00:00Z, 2023-10-30T16:00:00Z)`。作者：主对话。不用 Catchup、不访问暂停来源、不移动其他日期候选。

## 直接公告与停止范围

[同期 arXiv 日程](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的美国东部星期日 20:00 EDT 对应北京星期一 08:00。[10-30 11:15:25 UTC 原始回放](https://web.archive.org/web/20231030111525id_/https://arxiv.org/list/cs/new)的三个标题均标 Mon, 30 Oct 23；解析 HTML 的 `dt`，New 257、Cross 42、Replacement 247。SHA-256 `f86ab632b183ab165e4cd3c4d02094bae4bb233d21d9a7856316fcea881adb9d`。原榜是宽入口，按清单检查相关题摘；546 条不等于候选、已审阅数或唯一材料家族数。

| 原榜 / 事件 | 实际筛选证据与尚需核对 |
| --- | --- |
| New #257 [FP8-LM v1](https://arxiv.org/html/2310.18313v1) | 拟入。§2/3、Table 2、5–8：从只量化 GEMM 操作数延伸到 collective 和持续状态；一阶 moment FP8、二阶 moment 与 master 权重保留更高精度，梯度聚合要另处理尺度。Table 6/Fig 8 的第二 moment 也进 FP8 的 GPT-125M 组发散。Table 5 GPT-175B Azure NDv5 H100，TP8/PP4/DP4 同 microbatch=1 与 BF16、旧版 TE 的吞吐对照尚非摘要的 64%：后者来自 FP8 microbatch=4 吞吐 36.8 和 BF16 microbatch=1 的 22.5，混合容量和速度效果；同 microbatch=1 时 FP8 24.3，旧 TE 31.4。7B/13B zero-shot 分别 58.0/60.4 对 58.4/61.0（Table 2），不等所有下游质量持平。不能串用 v2 摘要结果。Ch28 已定义算子、gradient、master 和 moments 可拆精度；待复核是否只把角色拆分早期反证放入既有论证，避免增加同义段。 |
| New #23 [ZeroQuant-HERO v1](https://arxiv.org/html/2310.17723v1) | 拟入。§2.1–2.3 和 Table 1–2 将已有 ZeroQuant 的 dynamic scaling 和 memory-bound 算子加入一套 W8A8 设计，允许单模块回退 FP16/BF16。BERT-base GLUE 验证，校准 100 batch、batch 16、长度 128，CoLA Matthews 从 FP16 61.05 到 M1 60.39、M3 41.65；INT8 覆盖模块增加的代价按任务变化。§3 明言未实现相应 kernel、未测端到端；没有 GPT serving、并发、TPOT 或硬件收益可采用。Ch49 的算子/任务配对敏感性待按实际正文比较。 |
| New #33 [PockEngine v1](https://arxiv.org/html/2310.17752v1) | 实质候选线索：先算训练图，再按选定层和通道剪反向，区分“冻结权重”与删除反传和优化器工作；§3 与 Table 2–4 含静态分析及准确率/内存反侧；不是 LoRA、端侧隐私证明或原模型免费全参更新。[MIT 控存的 ACM 正刊](https://dspace.mit.edu/entities/publication/4f6dbc88-7757-4c38-a97d-bd3bd738c44a)列 10-28；[Crossref](https://api.crossref.org/works/10.1145/3613424.3614307)明确 print 10-28、online 12-08。实验室称 11-01 进行了会议报告（[原演讲上传](https://www.youtube.com/watch?v=-7r-TJ5I1NA)为 11-14）；10-28 print 日期与正文在 10-30 arXiv 前可公开取得仍需区分，核 MICRO 程序/稿件或当时作者公开。 |
| New #55 [ControlLLM v1](https://arxiv.org/html/2310.17796v1) | 拟入。§3.2 显式 tool/resource 类型和依赖边，先在图中筛可执行依赖，再以模型对可行方案排序，不直接把 LLM 逐步选择当执行。§4.4.2/Table 5 自建多模态任务评价中 Greedy/Adaptive/Exhaustive 的全体解评分 0.49/0.94/0.97，困难组 0.19/0.81/0.91；不是对任意工具或权限的证明，扩大搜索付额外工具评分成本。待核作者早稿与 Ch79 的相同论点。 |
| New #205 [Personas v1](https://arxiv.org/html/2310.18168v1) | 拟入。§2 的观察与 §3 合成对照分开；改变共同生成规律是否形成可泛化 persona，改变 unseen operators 的 probe 和 truthfulness transfer。Figure 4 左取 test 上 across-layer 的最大 probe F1、有选择偏差；不是 causal truth circuit，不把用主题标签泛化写成跨真实世界分布。待核源家族及 Ch5 精确位置。 |
| New #256 [Gen2Sim v1](https://arxiv.org/html/2310.18308v1) | 拟入。§III、IV：生成资产、场景、分阶段奖励是 training data/环境构造，policy 仍在模拟器里经过 RL；生成物理参数合理不等校准真实接触，有限 twin transfer 不等开放场景安全。待核 §IV 的同任务 reward 对照和 Ch25/26 的具体增量；不引入控制操作指南。 |
| New #140 [NLP Data Contamination v1](https://arxiv.org/abs/2310.18018v1) | 完整摘要：定义不同污染程度、呼吁检测及标注结果，不是新检测器，明确不知频度。与 Ch27/66 的时间切分、题目与参考答案污染须区分；核 §2 的 taxonomy 是否真提出可改变采纳判断的边界，不能因是 position paper 直接关。 |
| New #11 [CodeFusion v3](https://arxiv.org/abs/2310.17680v3) | 当前官方家族页撤回；原文的对照部分存在作者自认未核验的外部规模推断，不能作为正面权重或定量比较证据。从原始线索保留身份，不在项目中采用撤回项；复核是否有独立有效且属于本窗的确版。 |
| New #223 附近生物安全信号 | 标题已可区分：涉及生物风险评估，不开启或提炼可操作内容，不作为模型系统正面证据或 Books 来源。本日筛选不把受限主题算作覆盖通过的证据。 |

## 发布与机构具体线索

- **Qwen main**：[07Z 公开 PushEvent](https://data.gharchive.org/2023-10-30-7.json.gz) `32939723723` 07:50:38Z 固定 [83368388](https://github.com/QwenLM/Qwen/commit/83368388aa51f2b29272f49538b1a7cf9505cc2c)，仅从完整响应的 `model.chat` 调用移除显式 `append_history=False`。不能静态断言请求会话隔离或历史持久化行为；确版模型实现/默认协议与部署仍要核。另 [11Z 公开 PushEvent](https://data.gharchive.org/2023-10-30-11.json.gz) `32945369227` 11:13:19Z 绑定 [c00209f9](https://github.com/QwenLM/Qwen/commit/c00209f932c38c45ac885a4db7c2429885d93f5c)，父版为前述 SHA。三份 MMLU/C-Eval/CMMLU 脚本新增左 padding、pad mask、仍读末位 logits、逐行 gather 4 个答案 token 并按行判；CLI 默认 batch 1，MMLU 含长度裁剪及带前导空格的答案 token，不能由代码变化推出任意 batch 分数持平或实际硬件提速。对称比较需固定可见实际 prompt、tokenizer/位置、答案顺序与逐样本输出。两个不同事件同家族保存，待首批准入与 Books 精确 owner 判断；非 10-29 窗。
- **ChatGLM3**：[官方 #67](https://github.com/zai-org/ChatGLM3/pull/67)创建 07:25:00Z、合入 08:50:11Z，四个窗口 main commit 系列为 README 编辑、翻译及合并；先判英译，不重复采为算子、工具接口、训练或模型事件。待复核完整文件范围。
- **Google DeepMind**：[官方第 9 页](https://deepmind.google/research/publications/page/9/)近邻 11-01／10-30／10-26。本窗条目为多人 RL 的重复石头剪刀布 benchmark，[arXiv 2303.03196](https://arxiv.org/abs/2303.03196)已早有同题正文，当前正式出版件见 [TMLR](https://openreview.net/pdf?id=gQnJ7ODIAx)。只按具体评价机制、指标或结果差额判是否本窗实质修订；OpenReview 展示页实返 challenge，[稿件 API](https://api2.openreview.net/notes?id=gQnJ7ODIAx)待核；不拿 formal 日期作首次公开。[Google Research 10 月博客](https://research.google/blog/2023/10/)最新 10-27，不能代 Google Pubs。

## 确切停点

首批 4 入及英译排除已有 Carver 独立校准（见 [日报 §6](../../31/README.md#6-复核)）；接受 v1 CodeFusion 的限域正证，不推全家族撤稿或采后版，PockEngine 已核节目安排。Qwen 公开事件已复得，需独核实际稿；其余可能相关 New/Cross 摘要、Replacement 具名版本差、其余每日机构正刊/同期目录仍有可执行工作。完成首批证据的项可独立推进，但未具备整日 §6 条件。作者不得自行签通过。

## 七组相邻修订差分

同一上榜 ID 读取提交历史，将当期父子证据绑定为下列版本；例如 BST 的 v4 是 10-30 15:44:04Z 提交，晚于本窗对应的原榜（11:15:25Z 已捕获），不能错拿 v4 作榜上修订。对读重点是研究设计或量尺，并以确版正文、表和关键图为准。

| 原榜 | 父版→当窗版 | 最小判断 |
| --- | --- | --- |
| #405 TIES-Merging | [v1](https://arxiv.org/html/2306.01708v1)→[v2](https://arxiv.org/html/2306.01708v2) | §6 新增同任务十个 BERT checkpoint 的 Model Soups 对照、跨七个任务 merge 后再微调。Figure 7 同任务 WNLI Task Arithmetic 59.2 对 TIES 58.8，Figure 8 WNLI 初始化后 PTM/平均 56.3 对 TIES 54.9；不重收 trim/符号初版机制，也不把新初始化等同免训练 merge。建议仅报告，Ch35/Ch30 实际 owner 待比较。 |
| #420 Block-State Transformers | [v2](https://arxiv.org/html/2306.09539v2)→[v3](https://arxiv.org/html/2306.09539v3) | 后续精确版本对读认定新项只有 LRA Table 2；状态/层位消融及局部块结构旧版已有。分块 BST 86.96、Mega-chunk 85.66，未分块 Mega 88.21；LRA 分类并非 AR PPL、长文本工作负载或实际 serving latency。state 影响训练步时不是 v3 新结果。 |
| #467 4-bit States | [v2](https://arxiv.org/html/2309.01507v2)→[v3](https://arxiv.org/html/2309.01507v3) | App.D.2 两版已有的条件是 LLaMA-7B 两张 80GB A100 使用 FSDP 时扁平化造成因子布局无法直接复用，故只比较 4-bit AdamW 和 full-precision；父子实际条件和表值均已确认不变，不把 App.D.3 的设备条件移作所有任务。 |
| #470 Vocabulary adaptation | [v1](https://arxiv.org/html/2309.04679v1)→[v2](https://arxiv.org/html/2309.04679v2) | POS 图与低资源边界，XLM-R 带原词表的 Erzya 85.1 对 script+pos+ident 79.0；先核该数字父版已有还是新增，不能把单一 32K 词表操作推广至因果模型或所有语系。 |
| #503 Jorge | [v1](https://arxiv.org/html/2310.12298v1)→[v2](https://arxiv.org/html/2310.12298v2) | 新增 Shampoo EMA 符号解释，正常化主要结果引用，主要表/图的计时协议无新增；不能把同一视觉 SGD 对照 reword 当新的 LLM 训练证据。 |
| #538 Exo micro-kernel | [v1](https://arxiv.org/html/2310.17408v1)→[v2](https://arxiv.org/html/2310.17408v2) | 对照改了实验设置段及结论文字，主表、图和执行机制不变，无实质新增。CPU 编译本身在工程主题内，不因新的渲染/强调自动成为候选。 |
| #498 RAD | [v2](https://arxiv.org/html/2310.09520v2)→[v3](https://arxiv.org/html/2310.09520v3) | 补了限制与成本说明，跨 tokenizer 分词改变 evaluator 所见 token 序列是作者归因假设，不拿作已控制 tokenizer 的因果结论。核 §5／App.C 的假设和新增证据，不采用无关或受限操作。 |

### 相邻版落稿与排除

- **入表 #405/#420。** #405 [v2 §6](https://arxiv.org/html/2306.01708v2#S6) 的两个消费协议均有 WNLI 反例；不捆绑 checkpoint 合并与微调。#420 的 v2/v3 均成功取得 `main.tex`（各自源包 2,946,681 与 2,975,460 B），v3 新表 `tab:LRA` 的分块/不分块范围见日报；3.5% 每新增层训练 step 时间、层位置与状态维度不是 v3 新测，v2 活动正文已有。
- **不入表 #467。** 4-bit States [v2 D.2](https://arxiv.org/html/2309.01507v2#A4.SS2) 与 [v3 D.2](https://arxiv.org/html/2309.01507v3#A4.SS2) 已对读：双 80 GB A100、LLaMA-7B、FSDP 单维扁平化及只比较 4-bit AdamW / full precision 的段逐字实质相同；Table 4 的 3.35/3.07/3.11 小时和 75.40/31.87/31.88 GB 两版都有。源包下载在 12 秒内未完成，已由确版 HTML 直接覆盖必要差额；不因此要求下载完整附件，不将已有通信说法重收。
- **不入表 #470。** 两版 `main.tex` 的 Erzya 85.1±1.8/79.0±0.7 都在已有 `mono_pos_table`；v2 正文明确解释旧表，并补“一个 32k 新词表配置、基座仅 XLM-R”的有限性。另 Uralic NER 个别格 64.93→64.9 是小数舍入，未出现新模型、配置或实测分母。不把新增解释当本窗独立的 Vocabulary Adaptation 证据。

## Carver 独立语义复核：New/Cross 与日源停止边界

2026-12-19，北京时间。非日报作者；本回执不签 §6。复算 `/private/tmp/asd-root-1031-cs` SHA-256 与上文一致，Mon 30 三段按原顺序为 257/42/247，共 546 个唯一 arXiv ID。原榜定当次公告归属，并不取消更早正文正证。复用首批和 #405/#420/#467/#470 的原回执；当前日报已把 Qwen 批评测写成改变协议、BST 限双向且注明未分块 Mega 的来源。下面只记会改变判断的余项。

### New/Cross：交作者的窄判断

- **New #12 [Sliceformer v1](https://arxiv.org/pdf/2310.17683v1#page=5)，建议 2+2+2=6。** §3 按通道重排行序替换 Q/K 成对加权，属于判别模型的不同信息路由，不是保留 token 配对的稀疏或线性注意力。§4/Table 2 LRA Retrieval ascend 62.23、Cosformer 61.36，但两者 Path-X 均 FAIL，均分不含失败。Table 4 Tiny-ImageNet 同深宽、从头训练，ascend 51.77 vs ViT 52.74；不同参数量而非同等资源。Table 3 段落先称计时 interleave 而表行是 ascend，暂不采用该行具体速度。Ch15「多头注意力」管配对读出；[Ch22 线性读写桥梁](../../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁)管因果历史、状态与回读，不能消费全串判别排序作为 KV/decode 例证。仅报告这个替代设计及反侧，不写性能入书。
- **New #55 [ControlLLM v1](https://arxiv.org/html/2310.17796v1#S4.SS4.SSS2)，建议 2+2+2=6。** [10-26 作者仓旧树](https://github.com/OpenGVLab/ControlLLM/tree/a2ef3727afa0c77ce597b0d7bebcc493bc83cf39)的 README 已有三阶段/资源图概述，无论文链接和 Table 5；旧树时间不当实际首次公开时刻。[10-30 04Z 公开推送](https://data.gharchive.org/2023-10-30-4.json.gz) `32936166677` 04:19:31Z 绑定 `5ccbe76fc1b8e2653c4198ec595d33c18a863613`。可采当窗 v1 的具体搜索对照，不以仓库骨架认定全方法首发。§4.1–4.2 为百余题媒体任务、工具集交集、三名标注专家；Table 5 Greedy/Adaptive/Exhaustive 全体 0.49/0.94/0.97，困难 0.19/0.81/0.91，方案评分不含工具本身达成最终效果的能力。增加候选评分有成本，未见该表端到端时延。依赖/类型过滤与实际状态、权限和最终效果分开；[Ch79 状态图](../../../../../books/part-07-agent/79-planning.md#从目标到状态图)和 Ch78 现行外部许可门已有覆盖，具体预算反例仅报告。勿套入稍后的 v2 表。
- **New #87 [TarGEN v1](https://arxiv.org/pdf/2310.17876v1)，建议 2+1+2=5。** PDF v1 实读 §2.3/Fig.2、§3.1/Table 4、§4/Table 6：先生成任务语义要素再组合、由同族 LLM 复核标签；所谓 seedless 不等于不知任务或不使用验证样例。Fig.2 是改标流向，不是独立人标准确率。Table 4 同为 T5-3B 多任务管线，WiC 原数据 68.42、合成 74.78，ReCoRD 另用 Rouge-L；Table 6 47.48/43.34 是不同上游数据包再在目标训练集微调，不能当标签自纠的单因果、零样本增益或沿用后版 Llama2 数字。生成、复核、学生训练皆有成本。[Ch27](../../../../../books/part-04-training-system/27-data.md)现有按规格合成、lineage 与独立验证主线；仅报告历史组合对照。
- **New #107 [SelfDetection v1](https://arxiv.org/html/2310.17918v1#S5)，建议 2+1+2=5。** §4/§5.1–5.2/Table 5 对比不同保义措辞上的贪心输出和同题高温多次抽样的 ConsistAnswers；还改变了答案归簇/聚合，不能孤立归因为改写本身。GPT-4 ARC PR-AUC 36.45 vs 27.44，SVAMP 24.78 vs 25.99；对照的未知标签是模型输出相对标准答案的 exact-match 失败，不是模型内部不知或事实真值。不可跨模型比较 PR-AUC；同源 judge、改写、全部生成和配对判别均计费，表未定可部署拒答阈值。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信)已有稳定性信号与独立正确性、实际覆盖率分治；窄反例仅报告。
- **New #229 [Formal Methods Feedback v1](https://arxiv.org/html/2310.18239v1#S5.SS2)，建议 2+1+2=5，仅防御性验收。** §4.2/§5.2 Figs. 8–9 以外部给定的规格符合计数构造 DPO 偏好对，约 3000 个训练样本；要分训练偏好分、在抽象模型上检查的 15 项规格、真实环境结果。Fig.8 五 seed 只变化数据顺序，Fig.9 validation 是任务未入训练，不保证独立规格或域外组合，更不接受 §5.3 利用视觉性能相似外推现实安全。[Ch34](../../../../../books/part-04-training-system/34-dpo.md#preference-pair-需要先验证事实关系)已有偏好对资格和 proxy 边界；仅报告规格消费者和限制，不采运行、控制策略、复现或部署保证。
- **Cross #280 [TorchAudio 2.1 v1](https://arxiv.org/html/2310.17864v1#S5)。** 排除 10-04 [发布](https://github.com/pytorch/audio/releases/tag/v2.1.0)已链接的 CTC API 与 [2.1.0 官方教程的同一 Table 3](https://docs.pytorch.org/audio/2.1.0/tutorials/asr_inference_with_cuda_ctc_decoder_tutorial.html#benchmark-with-flashlight-cpu-decoder)：6.24→2.57s、WER 同为 5.81 且 oracle WER 4.09→4.11，均不是 10-30 新证据。§5.4 Table 7 的同一 LRS3/0.80s 行亦见 [10-10 官方原文](https://pytorch.org/blog/real-time-speech-rec/)。仍有足以改变采用判断的窄差额：建议仅将 §5.5–5.6/Tables 9–10 的 L3DAS22 下游与无参考代理对照作为重要修订、不重复评分；[4 月独立家族 SQUIM 原文](https://arxiv.org/abs/2304.01448v1)和 10-04 已公开模型/接口，不重收。Noisy Mixture 的 SQUIM PESQ 2.62 高于 MIMO-UNet 2.25，真实 PESQ 1.74 反而低于 1.83，Conformer WER 11.5 也差于 9.4。机制是现有代理的下游选型反证，非新增解码器、非相关系数/显著性论断。Ch66 已区分 proxy 与任务判据；不重计音频组件。

### 具名关闭与可恢复差额

- **New #140 [NLP Data Contamination v1](https://arxiv.org/html/2310.18018v1#S3)**：§§3–4 读实质，不因是立场文关闭。指南、未标注原文、标签，及同任务 train/dev、计分 test 要分；可改写零/少样本声明，但匹配 train/dev 暴露的比较不是自动失效。作为 Ch27 数据血缘／Ch66 匹配人口的附注，不新计方法：现有匹配审计和使用边界与本文相合，文中无经验证的检测灵敏度、来源暴露频率或量化反事实；不采用受限提取内容。**New #84 [移动边缘训练 v1](https://arxiv.org/pdf/2310.17872v1#page=6)** 实读 §II/IV：分侧更新 adapter、优化关联/无线与算力配额，但数值实验只验证假定通信模型和目标函数，未形成独立的 LLM 训练质量、传参正确性、推理 serving 或实测负载取舍。**New #112 [Graph-to-Graph Transformers](https://arxiv.org/html/2310.17936v1#S4)** 是已公开的 G2GT、迭代 refinement 与语言实例的回顾，Tables 1–4 按原作者的 2020/2021/2022/2023 实验承接，不重新记机制。**Cross #269** 对财报行业风险代理，**#295** 对医疗场景，**#299** 为社会网络意见动力学；无新通用模型/系统机制。**#262** 为图像相位恢复主题，不展开。受限条目继续停在安全边界，不纳入广扫或实验。
- **#22 [u6imHU4Ebu](https://openreview.net/forum?id=u6imHU4Ebu) / #205 [rKMQhP6iAv](https://openreview.net/forum?id=rKMQhP6iAv) / #211 [R7OizRVhEu](https://openreview.net/forum?id=R7OizRVhEu)**：官方题名精确匹配的前两条 OpenReview `odate=2023-10-13T16:17:52Z`，VeLO 独立复评为 `2023-10-05T13:29:00Z`。排除 10-30 首发；未将早公开记录等同全量逐字。早稿固定 PDF 现未取回；只在原附件可读后重开 #22 v1 Table 1 未见环境中的释义/新行为分测、#205 v1 §§2–3/Fig.4 探针与合成外推，以及 #211 v1 §§4–5/Appendix E 的步数和墙钟/超时分测是否有本窗实质新增。相同证据不重计，不将较晚正式日期作为首发。
- **#256 Gen2Sim**：[10-21 CoRL Workshop 记录](https://openreview.net/forum?id=vE4B7yKbk1)及[早稿可检文本 p.3–5](https://openreview.net/pdf/5fd08af6bcc61f5ef754932dab8187558c1e4772.pdf#page=3)已含生成资产、分任务/奖励、模拟训练及有限 twin 路径。[v1](https://arxiv.org/html/2310.18308v1#S4) §IV-A Fig.3 换了一个具名图像对比基线（早稿 p.5 述 Fantasia3D；v1 为 Make-It-3D），但为定性多视图示例，不新证可比预算下整体几何或控制收益；§IV-B 无初账所求同任务消融，§IV-D 明载转移的是开环轨迹。排除整篇首发，不采控制实施。只在早版实图/确版原件能就新对照提供可量化的设计改变时重开，不把没取回图当测过。
- **Replacement #498 [RAD v2](https://arxiv.org/html/2310.09520v2#Sx1)→[v3](https://arxiv.org/html/2310.09520v3#Sx1)**：对读 Limitations 与 Appendix C；19 个 HTML 表归一化相同，成本附录所述比较未给新实验。新版强调新增计算/显存随候选数增长及 evaluator 的 tokenizer 局限，保留为已有结果的解释限制，不把 tokenizer 猜测当控制消融或评分；本窗不另增。此回执不更改旧行，`#420/#467/#470` 若日结摘要还有旧标签，使用上面的已落稿排除节作为最后结论。

### 日源：实得切片与精确重开

- **Qwen。** [07Z 公开补丁](https://github.com/QwenLM/Qwen/commit/83368388aa51f2b29272f49538b1a7cf9505cc2c)不只是风格：两端 `requirements.txt` 均锁 transformers 4.32.0。[7B-Chat 10-26 确版](https://huggingface.co/Qwen/Qwen-7B-Chat/blob/013d71a2b7be6824faf45c30534fbea570970468/modeling_qwen.py#L1175)与 [14B-Chat 确版](https://huggingface.co/Qwen/Qwen-14B-Chat/blob/98a5dbc202bc9c5f6aabe001ac237b838009702b/modeling_qwen.py#L1175)都先复制输入 history，`chat` 无 `append_history` 显式形参，残留 kwargs 经模型 `generate` 进入 [4.32.0 校验](https://github.com/huggingface/transformers/blob/v4.32.0/src/transformers/generation/utils.py#L1110)，该非空未知参数不在配置/forward 签名中且会被拒。非流式常规响应未消费返回的历史；在这个具体模型＋依赖组合中是调用方和模型代码错版的修复，建议独立入标准项 2+2+1=5，仅报告（历史 adapter/推理入口，非 Ch78 工具调用语义）。未运行、未证线上出错、其他模型的行为、历史持久化或会话安全。11Z 批评测为另一事件。复读 7B/14B Chat、两 Int8 和 VL-Chat 五个官方制品历史，窗内提交各 0；近邻四个文本版 10-26→11-05，VL 10-23→10-31 UTC（后者窗外）。两仓和五模型切片可关闭，Qwen 官站 CDX 限窗重试超时，不把制品/代码当官站零；重开需当窗官站旧首页/清单或具名首发叶页。
- **Z.ai。** 实读 [#67 两个提交的原补丁](https://patch-diff.githubusercontent.com/raw/THUDM/ChatGLM3/pull/67.patch)，五个文件均为英译 Markdown（部署、Prompt、根 README、两个示例目录 README），合并 `80e877e2`；独立 [ce64272](https://github.com/zai-org/ChatGLM3/commit/ce64272aa4a818e2d6d9042b9d36c02319e48484.patch)只从中文 README 链到英文。限这个四条主支记录可关闭为无实质增量，官方 Research 当窗目录仍缺，不扩张为全站零。
- **OpenAI / Anthropic / Meta。** OpenAI 已核 RSS 区间和 10-25 Research 锚，Anthropic 已核 10-23 历史 Research 片末尾的当期具名结果（10-17 CCAI）；同窗 CDX 对相应入口未给 200 快照，不作日级零。Meta 实读 [03:41:02Z](https://web.archive.org/web/20231030034102id_/research.facebook.com/) 和 [08:35:55Z](https://web.archive.org/web/20231030083555if_/https://research.facebook.com/) 同窗旧主页，六条精选 research/三条旧博客的 ID/顺序相同，无可见当日新增；另有链接的 All Publications 和当前注册 Research 路径未取到同窗全目录。三者已得切片可收口；缺口分别只在当窗官方目录、上下界能锁定的独立目录，或同窗有确版的具名机构原文到达时重开。
- **Google / 对应 OpenReview。** Google Research 10 月博客上限 10-27，不能代 Publications；[DeepMind 具名页](https://deepmind.google/research/publications/22497/)写 October 30，但 [TMLR 稿](https://openreview.net/forum?id=gQnJ7ODIAx)的 `odate` 为 6-18 16:13:01Z，`pdate` 为 10-30 16:15:51Z（北京 10-31 00:15:51）；两字段分别约束不同公开事件，不能凭站页日粒度抹平。平均回报和 43 人口等已有 [3 月 v1](https://arxiv.org/abs/2303.03196v1)。站点指向的确版下载返回 challenge，固定附件返回 403；10-31 提交的 arXiv v2 不是在窗 TMLR 正文原件。可把 TMLR 归作具名外部终态：只在恢复当期 PDF 及公开证据能验证实际新评价差额时重开。Google Pubs 本窗同期目录仍缺，不能由同题去重关闭全目录。
- **Seed / DeepSeek / Moonshot / ERNIE / MiniMax / MiMo。** 重解析 [Seed 英文 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true) `total=11, has_more=false`，UTC 原字段相邻 10-19 SALMONN 与 11-17 Make Pixels Dance；同窗 Blog URL CDX 无 200 快照，论文回填与原目录分开。DeepSeek-Coder、Moonshot 早站、ERNIE release/v1.5、MiniMax-01 的原限窗响应均为 `[]`，只关命名仓/分支；对应当时研究、技术 Blog 或 abab 目录未取得，Moonshot/Kimi Blog 当窗 CDX 同样无 200。重开需同窗口的官方路径回放、分支外的具名公开 release/推送或可定日原稿；不因现站、协议换代或条数变零而扩张。MiMo 维持本注册制度不适用；暂停来源未请求，不补零。

**验收意见：尚不可签整日。** 原榜和已实得日源切片可以按上述范围收口；真正外部缺口不要求无止境重试，也不能为结论背书。作者还需消费 #12/#55/#87/#107/#229、Cross #280 的新旧证据差和 Qwen API 兼容性，分别在 §2–5 对齐判断、条件、唯一 Books owner 与剩余缺口；本回执不替该稿落款。之后只独立复核这些实质变化及全日状态是否一致，不重扫原榜、不重校已通过的证据。本次未运行仓库代码或模型，未改正文、Books、学习状态及索引。

## 实际落稿的局部独立复核

主对话不是新增七项实稿的写入者。复算原榜 SHA-256 与上文一致，六项 arXiv 对应 New #12/#55/#87/#107/#229 和 Cross #280；GH Archive 07Z 的公开事件 32939723723 绑定 07:50:38Z、主分支及所述父子，不用 commit 自报时间代替发布，不改日期。
- #12 v1 Tables 2–4 分清 Retrieval、Path-X 失败和 Tiny-ImageNet 不等参，不用 Table 3 不一致的变体计时。#55 v1 Table 5 对上三策略的总分和困难组，不以方案评分认定工具真实效果。#87 v1 Tables 4/6 保留 WiC 与数据包后再微调的不同条件，不能从组合收益推出标签自纠。
- #107 v1 Table 5 核 GPT-4 ARC 提高、SVAMP 反退及模型特定错误分母。#229 v1 Figs. 8–9 证约 3,000 样本、种子只变数据顺序、抽象规格与训练偏好分工；仅采用防御验收，不移植控制流程、仿真保证或实车外推。五项实际落稿通过。
- Qwen 父子只有非流式调用移除关键字；7B/14B 确版先复制输入历史，未知参数随生成进入 transformers 4.32.0 校验，调用者不消费返回历史；只证实绑定版本的兼容性，不是线上运行证明。
- #280 原做反向排序不成立。[PDF p.6](https://arxiv.org/pdf/2310.17864v1#page=6)及 [HTML Table 10](https://arxiv.org/html/2310.17864v1#S5.T10) 均为无参考 PESQ 1.22/1.83/2.25、参考 1.21/1.93/2.46（Noisy/MIMO/MVDR）。前一节相关数字与推断作废；实际 §§3–4 已修正，单独保留 Conformer 对真值与 Wav2Vec-2.0 对干净信号转录的不同口径。不由同排序推出通用代理校准，纠正稿另由非写入者回读。

## Carver 写后回执：#280 纠偏及 #405/#420 重要修订

2026-12-19，北京时间。范围仅为 [日报 §§3–4 的实际三条](../../31/README.md#3-候选与判断)。Carver 写过 #280 初稿，未写主对话的纠偏，也未写 #405/#420 原稿；本回执不替其他六项验收，不签整日。#405/#420 旧账有父子对读、入表记录和前批复核引用，本段补逐项的实稿通过凭据。

- **Cross #280，主对话纠偏通过。** 对读 [v1 HTML §§5.5–5.6](https://arxiv.org/html/2310.17864v1#S5.SS5) 与 [v1 PDF p.6](https://arxiv.org/pdf/2310.17864v1#page=6) Tables 9–10 的列头和实值。按 Noisy Mixture／MIMO-UNet／mask-based MVDR 排列，SQUIM PESQ 为 1.22／1.83／2.25，参考 PESQ 为 1.21／1.93／2.46，三行同序，撤回原回执中我写的反向排序及派生判断。MIMO-UNet→MVDR 的 9.4%→3.5% 是 Conformer 转写对真值；25.0%→5.6% 是 Wav2Vec-2.0 对增强、干净音频分别转写后互比的 WER*。实稿已把比较对象与两列分开，不从局部同序主张通用校准。仅保留同期新下游用例，不重收早发 CTC、AV-ASR 或 SQUIM，也不改 Ch66。
- **Replacement #405 TIES-Merging，实稿通过。** 正文匹配 [v1 §4](https://arxiv.org/html/2306.01708v1#S4) 的已有三步与 [v2 §6](https://arxiv.org/html/2306.01708v2#S6) 新增的两个消费协议。Fig. 7 是同任务十个 BERT checkpoint 直接合并，WNLI Task Arithmetic／TIES 为 59.2／58.8；Fig. 8 是合并其余七个 GLUE 任务后再微调目标，WNLI 预训练初始化／平均初始化／TIES 为 56.3／56.3／54.9。反侧、初始制品和额外微调都保留，不由 Fig. 8 推免微调或跨结构兼容；Ch35 制品身份、Ch30 适配器边界不变。原日期、仅报告及“不重复评分”通过。
- **Replacement #420 Block-State Transformers，实稿通过。** [v2](https://arxiv.org/html/2306.09539v2) 尚把 LRA 列作后续验证，已载层位、状态大小及每增层 3.5% 训练 step 时间；[v3 Appendix D/Table 2](https://arxiv.org/pdf/2306.09539v3#page=15) 才有双向分类，六任务 Avg BST／Mega-chunk／未分块 Mega 为 86.96／85.66／88.21。BRecT 为作者复跑，其余基线取出版结果；调层数/宽度令 BST、BRecT 参数量接近 S4 与 Mega-chunk，不是与未分块 Mega 匹配预算。v4 提交晚于同期 11:15Z 原榜快照，不倒填。现稿明确并列分块/未分块、不外推因果 PPL 或 serving 延迟；Ch22 不改，原日期、仅报告及“不重复评分”通过。
