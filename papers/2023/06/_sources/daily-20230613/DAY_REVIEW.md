# 2023-06-13 Daily：增量证据与来源独立回执

复核者：Dalton（非本日证据段作者）。范围只含北京 2023-06-12，UTC `[2023-06-11T16:00:00Z, 2023-06-12T16:00:00Z)`。**整日通过**，原唯一待改项 #212 已[实际读回](#最终读回-212)。[Bohr 三项与两处已有覆盖](FIRST_BATCH_REVIEW.md)、[#35 定点复核](AST_REVIEW.md)复用；[主协五项](FIVE_ITEM_READBACK.md)的 #111/#115/#117/#171/#356 已与当前 §3/§4 逐条读回一致，只复用、没重读五份原件。以下六项准入、证据、评分及「仅报告」均通过。无 Books 写入或续审其余无关附件。

## 实查六项

| 原榜与确版 | 实读结论 |
| --- | --- |
| New #36 [DetectLLM v1](https://arxiv.org/pdf/2306.05540v1#page=5) · 5 | §§3–5 比词元得分/秩与较重的多次参考评分；Table 1 总 AUROC 为 LRR 96.30、旧 log rank 95.02、NPR 97.22。Table 2 同一 SQuAD 切片确有更重方案低于 LRR；两个表的模型分母不同，不能当某条文本出处、阈值或真实流量误报证明。多份评分应分计。 |
| New #65 [SpRe v1](https://arxiv.org/pdf/2306.05612v1#page=6) · 6 | §3.3/Fig. 4 合并的是已训练的额外支路；不声称原 dense 可以无损变稀疏。Table 3 ImageNet-1K ResNet-50 的 ASP 2:4 77.4→77.7、1:16 71.5→72.3，大压缩仍低于 dense 77.2。1×1 核被排除；保留训练成本、导出格式、内核实际吞吐三个边界，不改 Ch49。 |
| New #212 [Syntactic Exceptions v1](https://arxiv.org/pdf/2306.05969v1#page=6) · 5 | §4.1 取被动句的**每 token 平均对数概率**减主动句的同口径分数，得到 graded passive drop，不是概率差或参数梯度。Table 2 的 Spearman .709/.659/.559 真实；.709 还跨五 seed 和句框平均，不能当统一训练口径的规模效应。请把 §4 首句相关处换成「§§3–4 用主动/被动最小对，以被动句和主动句的每 token 平均对数概率之差度量被动句可接受性降幅；这不要求模型重写句子，也不识别内部规则。」不变其他数字、日期、评分或 Books 决定。 |
| New #245 [Vision-Language OOD v1](https://arxiv.org/pdf/2306.06048v1#page=7) · 6 | Table 2 Caltech-101 为 ID、四个语义 OOD 组，ZOCLIP/CoCoOp 在 SMS 37.96/5.94，在 SMCM 15.28/5.02；Table 3 Food-101 的 SMCM 基座 3.03。实际是指定 95% ID TPR 的 FPR95，不等独立标定后的部署阈值，也不把两个打分键或 ID 分类收益混作一项。 |
| New #270 [Tagged Context v1](https://arxiv.org/html/2306.06085v1#S4.SS2) · 5 | §§4.1–4.3 两组各 1,715 个 prompt/response，给上下文含 245 相关与 1,470 不匹配。2,445 与 48 是提取 URL 的口径，不是新增回答或证实的事实数；HTTP 可达不等语义支持，Table 2 存在有标签但不匹配。主稿未降格为同分母幻觉率，不批准本地标签代证据，未核无关攻击。 |
| New #277 [SVG Image Understanding v1](https://arxiv.org/html/2306.06094v1#S3.T1) · 6 | §§3.2–3.4 区分手工 SVG、直接曲线追踪和 SAM 后再矢量化。Table 1 的 Mini-MNIST 100 图，GPT-4 0/10 示例 20%/28%；Vicuna 97.24% 是 60k/10k 监督路线；PNG ResNet18 97.85% 架构与训练不同。颜色迁移是有用的局部反例，不免矢量制备、输入量及适配预算；不改 Ch23。 |

## 公告、Cross 与五对排除修订

独立 [CDX 窗](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230611160000&to=20230612155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220)实得 94 条。重取[首捕获 06-11 16:11:33Z](https://web.archive.org/web/20230611161133/https://arxiv.org/list/cs/new)是 Fri 9 Jun 358/67/209；[新榜 06-12 01:04:36Z](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)与[尾捕获 15:37:30Z](https://web.archive.org/web/20230612153730id_/https://arxiv.org/list/cs/new)新请求受 429/超时后，独立重解析现存原档，两份都是 Mon 12 Jun 281/49/197，按 item 与主 Abstract 链全同序，组哈希前缀 `7b3d8f09f2a4fb15 / b2d9a8fa61fcd206 / a9da1b737b3a5bc9`。六项新稿都在 New 原组；具名修订都在 Replace。DataCite 675 只作全站 DOI 登记补检，不代公告、不作修订覆盖，无 Catchup。

对模型/训练/运行时、视觉生成和检索/评估做有界排除抽核。New #26 [FACTIFY3M](https://arxiv.org/abs/2306.05523v1)限数据构造与标注型评估，不认证真实来源；#240 [SNeL](https://arxiv.org/html/2306.06036v1#S3)有查询语法但不补足观察校验或动作权责。Cross #302 [PNC](https://arxiv.org/pdf/2306.05674v1#page=7)的置信覆盖依赖宽网络/NTK 和统计假设，所核 §4 是回归估计而非生成校准、可执行评估或模型发布门槛；#314 [语音增强](https://arxiv.org/pdf/2306.05861v1#page=3)是 VCTK+DEMAND 的专用增强网络；#315 [FL 通信](https://arxiv.org/pdf/2306.05862v1#page=13)的反例是每轮数据拆分、聚合的联邦 SVM / MNIST，不能转用为同步梯度或流水并行的通信结论；#326 [FinGPT](https://arxiv.org/abs/2306.06031v1)是现有 LoRA 和领域数据管道的金融组合，未提出更通用训练/服务机制。普通域外 #8/#75/#142 只核题录；范围外或受限仅保必要排除，不打开实现。未把宽榜或 Cross 变为逐篇队列。

- **#421 [v2](https://arxiv.org/pdf/2301.11660v2)→[v3](https://arxiv.org/pdf/2301.11660v3)**：两版 11 页。对照 CLINC、far/close OOD 图表、适配参数表及附录 batch/累积/ZeRO-2 说明；改章节位置、解释和版式，没有新增独立域测试，不用后继 v4。
- **#464 [v2](https://arxiv.org/pdf/2305.04835v2)→[v3](https://arxiv.org/pdf/2305.04835v3)**：两版 24 页。删去写成已知的 Code-cushman 12B / 其余 175B，并补微调学习率、batch 和推理 beam 条件；没有提供替代参数规模，关键表没变。保留原规模归因不可采的纠错，不重收原作者方法或泛化数值。
- **#485 [v1](https://arxiv.org/pdf/2305.17235v1)→[v2](https://arxiv.org/pdf/2305.17235v2)、#487 [v1](https://arxiv.org/pdf/2305.18170v1)→[v2](https://arxiv.org/pdf/2305.18170v2)、#503 [v1](https://arxiv.org/pdf/2306.03378v1)→[v2](https://arxiv.org/pdf/2306.03378v2)**：逐对正规化提取文本并回看工作点。#485 是题名及印刷头，#487 是参考文献题名与印刷头，#503 只有版本/日期水印。没有实质新机制、训练预算或证据；不推附件逐字相同。第六对 #356 采用的差额由[主协五项](FIVE_ITEM_READBACK.md)复用。

## 14 行来源停止与外部保留

| 来源 | 实核切片与保留边界 |
| --- | --- |
| SRC-OPENAI | 官方 RSS 重计 1,481，目标窗 0，近邻 06-01 及 06-13 07:00Z；旧 Research 带斜线精确 CDX 0，不带斜线自取 TLS 失败不记零。可见 RSS 关闭，具日旧索引或具名技术发布才补。 |
| SRC-ANTHROPIC | 研究精确 CDX 唯一 06-11 22:02:40Z；实读保存原件最新可定日 05-24。News 精确同窗键有效空，采用 Discovery 的 05-24/06-13 夹界范围，不宣称历史全站。 |
| SRC-GOOGLE-AI | [六月目录](https://research.google/blog/2023/06/)06-09/13 夹窗，[06-12 DeepMind 原文](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/)回顾既有方法。Google 及 DeepMind 新旧 Publications 精确键实得空；具日旧索引或具名原件再定点补，不拿博客代同期出版目录。 |
| SRC-META-AI | 精确 CDX 复见 08:03:05Z / 11:26:17Z Research 两记录与 11:26:27Z Blog 一记录；本轮重放反复 429/TLS，6/17 链接计数仅为作者实读，不当本轮重计。Publications 根和 Blog 第二页精确键有效空。[06-12 Wake Word 卡](https://ai.meta.com/research/publications/handling-the-alignment-forwake-word-detection-a-comparison-between-alignment-based-alignment-free-and-hybrid-approaches/)同题同作者、同三类对齐方案，[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2302.08950)原始登记 02-20 01:53:46Z（当前已 v3），已据作者早稿去重。待具日旧档或明确独立版本事件才重开；未以入口错误作空。 |
| SRC-QWEN | 旧博客键有效空，Qwen main 网页 `commitGroups=[]`；[发布年表](https://qwenlm.github.io/blog/qwen/)仅支持此线 7B 08-03。待具日当期目录/作者工件。 |
| SRC-DEEPSEEK | DeepSeek-Coder main 网页同窗空；旧根独立复取 TLS，不代作者原始有效空、更不判不适用。缺同期可裁日技术索引或具名工件。 |
| SRC-MOONSHOT | Kimi-K2 main 网页同窗空；当前博客不能逐日回到该时段，旧键复取 TLS；待具日官方资料，不能推历史机构零发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问任何入口，只有解除暂停才重开。 |
| SRC-ZAI | ChatGLM-6B main 网页同窗空，旧研究键复取 TLS；缺可定日旧研究列表或具名制品。只关闭当前分支切片。 |
| SRC-BYTEDANCE-SEED | 英文论文 10+1、博客 0、末页空 token；重解析已存旧 JSON，虽 `total=12`，仍到尾且 11 对 ID/日期顺序与现取相同，近邻 05-25/06-13。只在取得**第十二条身份及其同期具日公开材料**时定点重开；未恢复的第十二条不参与覆盖或内容判断。 |
| SRC-BAIDU-ERNIE | ERNIE main 网页同窗空；中文技术博客旧键本轮重取 TLS。待具日技术公告、旧档或作者发布。 |
| SRC-XIAOMI-MIMO | 发行人一季报的 2025-04 首代已实核，不适用限该模型线。 |
| SRC-MINIMAX | 技术博客精确键有效空；MiniMax-01 main 网页同窗空；发行人 Talkie 记录仅示 2023-06 产品月份，不能当本日技术首发。待具日原件。 |
| SRC-ARXIV | 首、后两份真实原榜及具名主题、版本对照已核；#212 的证据措辞已修正，不计入外部保留。 |

## 最终读回 212

[实际主稿的 #212 段](../../13/README.md#language-models-can-learn-exceptions-to-syntactic-rules-v1)已逐字采用拟句：主动/被动最小对以两句每 token 平均对数概率之差度量被动句可接受性降幅，不再称概率差或梯度。只读回此句及 §5/§6，不重审其它材料。15 个家族、14 行来源和原排除的既有复核仍适用；外部保留不用于候选、正面证据、Books 或无遗漏断言。没有本窗可执行待办，签日级通过。
