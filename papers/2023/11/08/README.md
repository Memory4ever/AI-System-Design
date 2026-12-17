# Daily Research — 2023-11-08

**规范：** V3
**窗口：** 2023-11-07 ～ 2023-11-07
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:13:57+08:00

## 1. 结论

S-LoRA 把异构 adapter 和 KV 缓存放进同一显存池，不等于多用户共享 KV 内容；LSS Transformer 保持 attention 输出按序列分片，而把参数更新在相应并行组聚合。DevDay 的新发布证据是模型工具提议与服务端会话状态的接口变化，不是底层调度或授权保证。RA-DIT 的新增检索开关对照显示平均略升和个别任务退步可以同时出现。机构逐源历史、候选早公开、Books 与部分准入尚未闭合。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [DevDay 技术公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)、[GPTs](https://openai.com/index/introducing-gpts/)、[社区公开时钟](https://community.openai.com/t/475322.json)及 [Whisper 发布](https://github.com/openai/whisper/releases/tag/v20231106)和[相邻 tag 的精确差分](https://github.com/openai/whisper/compare/v20231105...v20231106)。 | 未完成 | 已闭合两项具名事件的归属并核 Whisper 制品差量；需同期官方研究索引，不以 DevDay 涵盖全研究源。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 同窗 exact CDX 200 空。按源使用语言模型、Agent、可靠性主题，11-05 官站政策回顾不作为本窗新研究。 | 受阻 | 需同窗可访问目录/时间戳具名发布；CDX 空并非零。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/11/)及 [AltUp](https://research.google/blog/alternating-updates-for-efficient-transformers/)；与 [旧核心](https://arxiv.org/abs/2301.13310v1)初步去重，DeepMind Blog exact CDX 200 空。 | 受阻 | Research Publications 和 DeepMind 同期可检索视图未恢复；官方博客名义日期不作 BJT 时钟。 |
| SRC-META-AI | [FAIR Framework Tax](https://ai.meta.com/research/publications/the-framework-tax-disparities-between-inference-efficiency-in-nlp-research-and-deployment/)日标 11-07，作者/机制已见 [2 月原件](https://arxiv.org/abs/2302.06117v1)；Publications exact CDX 200 空。 | 受阻 | 不记具名旧核心；历史目录及官页链接稿的新增实证仍待核。 |
| SRC-QWEN | [Qwen 当窗默认分支](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)、[Qwen-VL 当窗默认分支](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)，各返回空数组。 | 已检查 | 结论只及默认分支；不证明官方站其它历史发布为空。 |
| SRC-DEEPSEEK | [同期官网原件](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)实见 Coder 发布入口，[同窗 Coder patch](https://github.com/deepseek-ai/DeepSeek-Coder/compare/21aacd3e4b35%5E...d31ad8e67fdf.patch)只有 README 文案与资源链接；LLM 同参数默认分支为空。 | 已检查 | 仅关闭这三个查见范围；入口为已发布 Coder，不记新权重或训练机制。 |
| SRC-MOONSHOT | [Cookbook 当窗分支](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)返回空，Kimi Blog exact CDX 200 空。 | 受阻 | 尚缺当时官方网页和具名制品，不能由当前 repo 无提交断言该日零。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持暂停，本次不访问。 | 受阻 | 用户授权边界；明确解除暂停才恢复。 |
| SRC-ZAI | [CogVLM 当窗 patch](https://github.com/zai-org/CogVLM/compare/b902c704ae32%5E...cd26aa729b16.patch)只加稿件链接/引文，[ChatGLM3 当窗 patch](https://github.com/zai-org/ChatGLM3/compare/b4cc778cae02%5E...4ff9ea4e8ff8.patch)所见为工具 demo 兼容与文档。 | 未完成 | #444 仍须比较 10-05 具证原发布与 [同题 ICLR 版本](https://openreview.net/pdf?id=c72vop46KY#page=1)相对论文 v1 的证据增量。 |
| SRC-BYTEDANCE-SEED | [2023 官方论文端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US 返回宣称 12 项、实得 11、无续页。 | 受阻 | 缺项及同期博客/正文历史视图未补齐。 |
| SRC-BAIDU-ERNIE | [ERNIE 默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-11-06T16:00:00Z&until=2023-11-07T15:59:59Z)返回空；ernie.baidu.com exact CDX 200 空。 | 受阻 | 未恢复同期官方博客、文心发布页或同源技术稿。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推至小米其它模型。 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog) exact CDX 200 空；同窗 ABAB、通用模型与长上下文主题尚无具名可信原材料。 | 受阻 | 待历史原件，不以当下目录断言同期零。 |
| SRC-ARXIV | [同期原榜与主题筛选](../_sources/daily-20231108/DISCOVERY.md)：558 New、80 Cross、430 Replace。 | 未完成 | 初批校准待回；其它 New 题摘、Cross 与 Replace 的贡献、去重和版差未全。 |
| SRC-OPENREVIEW | [PASTA 早稿线索](https://openreview.net/forum?id=YA56eOURrG)具名 forum 触发挑战。 | 受阻 | 需同期公开正文/权限变更时钟，或有可信时间的同版本公开捕获；不绕过。 |

## 3. 候选与判断

以下为已能定点复查的条目，不是最终候选数；[首批校准](../_sources/daily-20231108/CALIBRATION.md)不代替整日复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [S-LoRA v1](https://arxiv.org/html/2311.03285v1) | 2023-11-07 | adapter 权重与 KV 用同池按页竞争但保留对象身份，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract) 已分共池容量与各自回收门。 |
| [LSS Transformer v1](https://arxiv.org/pdf/2311.02382v1) | 2023-11-07 | 本地 query 和 loss 留序列分片、聚合共享梯度，3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 补位置表与普通权重的归约域反例，独立写后通过。 |
| [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/) | 2023-11-07 | 将工具提议批量化及线程状态改为可托管资源，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Whisper large-v3](https://github.com/openai/whisper/releases/tag/v20231106) | 2023-11-07 | 更换同系列权重时须匹配输入特征维度及 tokenizer 语言表，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ChEF v1](https://arxiv.org/html/2311.02692v1) | 2023-11-07 | 用可重组 recipe 分离推断策略与测试题/eval，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GLEN v1](https://arxiv.org/html/2311.03057v1) | 2023-11-07 | 学习词法文档 ID 并在相同 ID 下另排文档，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DARE v1](https://arxiv.org/html/2311.03099v1) | 2023-11-07 | 同源差分稀疏前处理与权重裁剪的反例，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoVLM v1](https://arxiv.org/html/2311.03354v1) | 2023-11-07 | 文本解码过程触发视觉证据回读，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GLaMM v1](https://arxiv.org/html/2311.03356v1) | 2023-11-07 | 把文本中的视觉提及与输出像素掩码对齐，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EAR/EARnest v1](https://arxiv.org/html/2311.02616v1) | 2023-11-07 | 用不同相关信号选小池，联合评价互补证据组合，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Attention or Convolution v1](https://arxiv.org/pdf/2311.02772v1) | 2023-11-07 | 用 W1A1 下的质量和计算对照修正音频 encoder 组合选择，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Self-Correction and Trust v1](https://arxiv.org/html/2311.02801v1) | 2023-11-07 | 分列事实自纠的错转对与对转错，不靠平均分判断是否重试，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RA-DIT v3](https://arxiv.org/html/2310.01352v3#S4) | 2023-11-07 | 重要修订：给同一 65B 增加检索开关实测，保留分任务反例；不重复评分 | 深入完成 | 仅报告：该对照不决定其他检索器或工作负载开关。 |

## 4. 证据与知识整合

### [S-LoRA v1](https://arxiv.org/html/2311.03285v1)

[v1 §§3–6](https://arxiv.org/html/2311.03285v1#S5.SS1)：不同 adapter rank 和不同序列长度都在生成迭代中引入动态分配，且单个片段都可用 hidden size 为共同页维度。保基座和 activation 之外的一块池，给二类对象同时分配页，而不让对象身份互通；CPU 保完整 adapter 集，活跃 adapter 传至 GPU，预取付 H2D/驻留成本，异构矩阵运算需容纳 rank 变化和非连续页；TP 另需通信，不从统一分页自动得到。§7 表 3 的 A100 80 GB S1、5 adapters 为 8.05 vs 2.04 req/s（比较 naive vLLM-packed），2000 adapters 时该基线 OOM，不能在虚构分母上给倍数。Fig 9 在单 adapter 下预合并反而胜出，提示稳定 workload 不必支付逐 token adapter 运算。§8 认可已有 Punica 的分解思想和 kernel 来源，不把统一分页外的所有子机制称首创。未运行 kernel 或生产 trace。

§7.2 的 `no-unify-mem` 对照更接近单独考察池策略；`bmm` 同时取消共池与定制 kernel，不能用此配置拆出独立的 paging 收益。Books 判为已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract) 已说明共池对象各自依赖与回收；`INFER-PAGED-ATTENTION` Ch47 的模型/adapter 身份只约束 KV 内容共享，不是物理容量的 owner。[独立决定](../_sources/daily-20231108/BOOKS-REVIEW.md#527-s-lora已有覆盖不新增书段)不另改书。

### [LSS Transformer v1](https://arxiv.org/pdf/2311.02382v1)

[v1 §§3–5 Figs 2–4](https://arxiv.org/pdf/2311.02382v1)：融合路径先 gather attention 输入片段，再投影得到所需 K/V；Q、输出和 token loss 留在本地，输入 gather 的反向为 reduce-scatter。Fig 3 同序列不同位置的参数切片不按复制参数同步，跨不同数据、相同全局位置行的分组仍归并。Tables 3–4 的小模型 enwik8/Summit V100 是弱扩展，24→3456 GPU 时 348→50,112 token，161% 随矩阵大小和利用率变化，不能与固定形状强扩展互换。Fig 4(a) 864 GPU 的 151/147/118% 分别是两项均开、只剩梯度平均、两项均关，没有只开融合的一格。通信占比随规模也会上升；不外推其它网络或模型。

Books 写前核对发现 `TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界) 已有序列和计算的布局，但没有同层异构的参数复制范围例子。已补按全局位置行分组和局部 loss 归约约定的反例，[实际写后核对通过](../_sources/daily-20231108/BOOKS-REVIEW.md#139-lss独立-post-通过)；不改变现代 Context Parallel 或 Ch40 的默认组拓扑。

### [OpenAI DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)

[官方原公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)比原需多轮提议的接口多了同一消息返回多个函数提议，未证明工具可安全并行、已执行、已授权或部分失败自动补偿。JSON mode 约束 JSON 语法，不是业务 schema；preview 标 128K，未提供长文任务能力对照；seed 是尽力复现。Assistants beta 让 Thread 持久状态和托管知识/工具由服务持有，但可保留的会话历史不等于模型每次可访问的上下文，更不等于托管方公开了调度算法。只作 Ch78/84 已有接口分责的历史例，不从厂商公告推因果数值。

### [Whisper large-v3](https://github.com/openai/whisper/releases/tag/v20231106)

[精确相邻 tag](https://api.github.com/repos/openai/whisper/compare/v20231105...v20231106)显示 `audio.py` 由只接受 80 个 Mel 频带改为可接受 80 或 128；`transcribe.py` 把权重配置的 `model.dims.n_mels` 传给特征提取，语言 token 的边界也随模型词表规模确定，新加粤语 `yue`。`large` 别名从 `large-v2` 切到 `large-v3`；固定旧版仍可选，固定 80 的外部消费者则不能仅换权重。作者的 [Common Voice 15 / Fleurs 对照](https://github.com/openai/whisper/discussions/1762)同时变了训练数据、特征、语言 token，且图只列新版错误率低于 60% 的语言，并混有按语言区分的 WER/CER；不从图归因于频带数，也不证明实时、同吞吐或全语言改善。仅报告 Ch23 的制品兼容例，不改书、不声称复现。

### [ChEF v1](https://arxiv.org/html/2311.02692v1)

[§2/3.4 Fig 6](https://arxiv.org/html/2311.02692v1#S3.SS4) 固定 CIFAR10 或 ScienceQA 与一组模型，改 recipe 及问法；PPL 形式在所示任务较直接生成方差小，加入 CoT 单独并未改善稳定性。PPL 需候选概率等接口；两个协议分数不同不等于模型自身能力变了。只报告 evaluation protocol。

### [GLEN v1](https://arxiv.org/html/2311.03057v1)

[§§3.3–3.4/5.2 Tables 4–5](https://arxiv.org/html/2311.03057v1#S5.SS2) 用词法 ID refinement，推理路径仅在同 ID 内打破平局。NQ320k collision 子集 R@1 41.5 vs 随机 31.9，全体只有 69.1 vs 68.6；零样本两个 BEIR 子集平均 nDCG@10 16.8，不及 BM25 32.0。保映射维护与自回归成本，不称消灭索引或一般优于 lexical retrieval。

### [DARE v1](https://arxiv.org/html/2311.03099v1)

[§§3.2、4.3–4.7](https://arxiv.org/html/2311.03099v1#S4.SS4) 在匹配的父权重上作用于 SFT 差分，drop 后重缩放区别于直接删权重；Fig 6–7 的 DropOnly 比较支持残值 rescale，不推出所有稀疏比例及任务均稳定。Fig 5 在 encoder 上对 RegMean 略负，且合并通常未超单任务模型；持续预训练差分不能继承同一条件。原摘要/引言数学分数口径不一致，本稿不采未经消解的分数。

### [CoVLM v1](https://arxiv.org/html/2311.03354v1)

[§§3.3/4.1](https://arxiv.org/html/2311.03354v1#S3.SS3) 解码发出实体/关系边界标记后回读相关候选视觉区域；HICO-DET Table 3 的零样本与训练过任务的 baseline 不能混为一组。未找到同数据/骨干只关闭视觉回读的能量化单点归因的对照，额外检测与往返成本未复现。

### [GLaMM v1](https://arxiv.org/html/2311.03356v1)

[§§3.1、4/5.1 Table 3](https://arxiv.org/html/2311.03356v1#S5.SS1) 在区域输入之上联动提及 token 和像素 mask decoder；与改用 GCG 的 LISA* 比，测试 mIoU 26.0 vs 25.1，CIDEr 34.8 vs 33.0，但某些验证指标差别小或反向。GranD 的 810M 是作者计量的区域数，不是人工审核数；基准和标注流程共同变化，不能分离模型增益。与 CoVLM 分别留 Ch23 报告实例，不合并成同一贡献。

### [EAR/EARnest v1](https://arxiv.org/html/2311.02616v1)

§3.3 让词法/语义与 QNLI 分别给小候选池，对两池笛卡尔积做 cross-encoder 联合评分；EARnest 另加共有实体线索。§4 的 5,918 个 HotpotQA dev 桥接题是 distractor 而非开放检索；Table 2 的 MAP：单 MSMARCO 0.64、线性融合 0.68、EAR 0.71、EARnest 0.74，而 EAR 的 R@10 与线性融合同为 0.86。配对带来额外评分，排好支持句不等生成答案正确、查全或形式蕴含，仅 report Ch76 分开召回与组合的例子。

### [Attention or Convolution v1](https://arxiv.org/pdf/2311.02772v1)

§§3–4 在 HuBERT 训练设置比较卷积融合型 Conformer 和稀疏注意力型 Sparseformer。Tables 1–2 的 W1A1 下，Sparseformer-DN-S 与 Conformer-S 的 ASR WER 为 19.33 vs 20.52，BOP 为 10.70 vs 15.94，但语音识别仍不及同表 FP32 vanilla 6.89，也没有匹配模型宽度。A100 的时间列是理论估算，作者关于量化模块误差传播是解释假设，不能写成异构模块一定有害或同端到端延迟；未复现，只报告特定位宽条件下的取舍。

### [Self-Correction and Trust v1](https://arxiv.org/html/2311.02801v1)

§4/[§5.2 Figure 5](https://arxiv.org/html/2311.02801v1#S5.SS2) 在 `gpt-3.5-turbo-0613`、TruthfulQA 选项题、两种温度与最多七次自纠的设置，首轮有更多对转错而非错转对，比较随机改答参照和实际准确率；回答停止翻动并不保证已对。额外生成和上下文都是代价，证据只来自这一个模型和任务协议，不代表带独立检索反馈的自修。只报告 Ch80 的复核条件，不采用有害示例或提示。

### [RA-DIT v3](https://arxiv.org/html/2310.01352v3#S4)

[v2](https://arxiv.org/html/2310.01352v2#S4) Table 3 只有 RA-DIT 65B 关闭检索的零样本常识对照。v3 保留该行并新增启用检索的一行：平均 74.5→74.9，BoolQ 86.7→85.6，OpenBookQA 58.8 不变。旧 caption 仍写无检索，以新行标签和正文区分两设定。冻结 context encoder 的设计在 v2 已有，v3 新注释也不是重建索引的成本实测。只保留在同一模型下检索效果可能分化的历史对照，不给其它任务推荐统一开关，不改 Ch76。

## 5. 缺口与下一步

- [首批独立校准](../_sources/daily-20231108/CALIBRATION.md)已覆盖其中九个首发或具名制品、#241 与两项版本对照；Whisper 的材料家族只计一次，历史发布时钟使用先前留证。PASTA 复取有证日期的确版公开材料；Graph Sampling v1 的 §8.1.1/Fig. 4 已对到逐项配置，保留作者页的 5 月早稿与 10-31 同核心代码线索，待证明当时的公开内容。
- 原榜第二阶段：[第二批 12 项](../_sources/daily-20231108/DISCOVERY.md#第二批-new-题摘与交接)仍有代表性排除及候选未独立复核，§3–4 已列 #241/#310/#327；继续 Cross 和其余 Replace。#957 新增 Table 3 检索开关进入 §3–4；#862 的主文参数已见 v1 Appendix B.3，不计为新贡献。
- 机构缺档重开条件逐行见 §2。对 CogVLM 与 Framework Tax 先定位旧固定制品及本窗具体新证据，不重记旧首发。S-LoRA 不重复写书；Ch37 的 LSS 段已写并通过独立写后核对。

## 6. 复核

已有[分批独立回执](../_sources/daily-20231108/CALIBRATION.md)。其余候选、排除、来源覆盖和 Books 的独立核验未完，不签整日验收。
