# 2024-04-10 Daily：原始发现与筛选

目标源日为北京时间 `2024-04-09`，历史批量补跑中的独立单日。不扫描每周来源，不用 arXiv Catchup，不恢复腾讯混元或指定暂停的 OpenReview 路径及等价入口。未更改旧候选日期。原始取证于 2026-12-03（+08:00）执行，执行时间不是材料公开时间。[报告](../../10/README.md)。

## arXiv 原始公告

使用带三个分组、题摘、分类和公告日期的 [arXiv CS 官方日公布页历史捕获](https://web.archive.org/web/20240409041802id_/https://arxiv.org/list/cs/new)。原标头 `Tue, 9 Apr 2024`；存档捕获 `2024-04-09T04:18:02Z`，是存档时间而非实际发布钟点。SHA-256 `cb46ab1fcae251945753ab5fbb0759b4894ae1b6a73fbcf37e5f589cb22ded86`。New 704、Cross 67、Replacement 508 个公告行，是该页分组计数，不作相关题摘数、首次公开总数或候选数。按 ID 合并重合入口。`2404.04633` 在 New，原 [v1 提交记录](https://arxiv.org/abs/2404.04633v1)的 04-06 不用作公开日；本次不继承旧周报或移动旧候选。

按研究合同切入相关标题和完整题摘：`cs.CL/LG/DC/AI` 查语言/基础模型、序列与状态、低比特、MoE、训练/推理/并行、对齐/数据与推理评估；`cs.CV/RO` 查图像/语音/视频生成、原生表示、世界模型、VLA 与闭环行动；`cs.AR/PL/OS/PF` 查 accelerator、硬件内存/并行、kernel、解码与执行计划；`cs.IR/MA` 查上下文检索、校准、Agent 工具、协作/反馈。用 `LLM / (large) language model / foundation model`、`Transformer / sparse / KV / compression / quantization / MoE / routing`、`training / inference / calibration / retrieval`、`multimodal / video / diffusion / speech / robotics / context / agents / reasoning` 等词和相关标题邻接浏览辅助发现；不是用词表代替题摘，也不把宽榜全量转为逐篇队列。对题义不明的主线命中读完整题摘；以整份单日公告的三分组结束为停止点。核修订时先用 Replacement 分组和版史锁定可对应的提交，再核新旧精确版本受影响正文；不以全局最新、当前摘要差异或统计编辑量代替差分。

## 每日机构入口与停点

复核可见官方历史段和具名原件，另按 `2024-04-09`、`April 9, 2024`、`2024年4月9日`、邻接日与 `LLM / foundation model / multimodal / training / inference / architecture / Agent` 作限定技术补检；搜索只取回具名线索，再用原件判断。发布时钟和时区只有原字段披露才换算，日期级字段不补时刻。

| 入口 | 本窗切片或限制 |
| --- | --- |
| OpenAI | [官方 RSS](https://openai.com/news/rss.xml)将 XML `item/pubDate` 转 +08:00，04-05 Klarna 与 04-14 OpenAI Japan 之间无该 feed 条目；[Research](https://openai.com/research/)限所定技术主题。RSS 不保证整个站点历史。 |
| Anthropic | [Research](https://www.anthropic.com/research)与[新闻旧段](https://www.anthropic.com/news?subjects=alignment)作范围锚，04-02 原始可靠性文章仅核日期，不提取攻击信息；以 04-09 目标日定向补检，未得当天技术原件（不称机构历史穷尽）。 |
| Google AI | [DeepMind 历史博客 p9](https://deepmind.google/blog/page/9/)，从 3 月 SIMA 至 04-19 AI 助手伦理帖；[Google Research 04 月列表](https://research.google/blog/2024/04/)的 04-09 量子态文章为暂缓研究范围，04-17 才出现邻接语音研究；[Pubs](https://research.google/pubs/)只作本窗具名技术补检。Google Labs/API 与 Cloud 另核官方发布，见下。 |
| Meta/FAIR | [FAIR](https://ai.meta.com/research/)和 [Blog p8](https://ai.meta.com/blog/?page=8)的 03-20 SceneScript 至 04-11 OpenEQA 段，[MTIA 正文](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/)官方明示 04-10，未入 04-09。 |
| Qwen | [历史 Blog p8](https://qwenlm.github.io/blog/page/8/)至 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/) `2024-04-02 13:33:00 +0800`，核 [base](https://huggingface.co/api/models/Qwen/Qwen1.5-32B/commits/main)和 [chat](https://huggingface.co/api/models/Qwen/Qwen1.5-32B-Chat/commits/main) 具名工件的 04-03/04-04 更新；技术正文与权重不要互换，未见该工件族 04-09 更新。 |
| DeepSeek | [官网](https://www.deepseek.com/)、[API 日志](https://api-docs.deepseek.com/updates/)与 [VL](https://github.com/deepseek-ai/DeepSeek-VL)、[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)具名前后边界，不能复原当日档。 |
| Moonshot | [平台博客](https://platform.kimi.com/blog)旧端不达 04-09，[官方组织](https://github.com/MoonshotAI)定点补查长上下文、API/Agent 线索，没有用第三方用户量新闻当技术发布或日期档。 |
| 腾讯混元 | 暂停，未查原源或替代入口。 |
| Z.ai | [研究目录](https://www.zhipuai.cn/zh/research)现行“全部”、[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4)与 [CogView3](https://arxiv.org/abs/2403.05121)仅为具名边界；缺当日技术目录。 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)，官方 API 2024 切片详见下。 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和 [官方仓](https://github.com/PaddlePaddle/ERNIE)未到当日日目；[季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)不替代逐日技术档。 |
| MiMo | [首代仓](https://github.com/XiaomiMiMo/MiMo)初始日期 2025-04-26 与 [技术报告](https://arxiv.org/abs/2505.07608)共同限定，本窗尚无此来源世代。 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 工程博客](https://agent.minimax.io/docs/techblog)及[官方组织](https://github.com/MiniMax-AI)未达当日日目；[abab6.5](https://www.minimax.io/news/abab65-series)发布为 04-17，不能倒推 04-09。 |

Seed 复用带 `x-tt-locale: US` 的 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)及[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 2024 原包。论文 `page_token` 0/20/40 子项 19/18/10（`total=52`），博客 0/20 子项 2/0（`total=31`），两路停于 `has_more=false` 与空 `next_page_token`。49 条实返 `ArticleMeta.PublishDate` 毫秒转 +08:00，仅论文 `ArticleID=74` Magic-Boost 的 `1712592000000` 落本窗，不补造缺失 5/29 条。 [作者 Repo](https://github.com/magic-research/magic-boost) News 明报 04-09 论文和项目页，05-26 另发代码；[当日精确树](https://github.com/magic-research/magic-boost/tree/6c88852b13d10616b15fea469db243c3bc91deb3) commit `2024-04-09T10:38:30Z`（北京 18:38:30）README 已链接技术项目页，当时只有 README 和样例图；其提交时刻不写成作者稿的精确发布时钟。以作者发布为首次公开依据，Seed 目录作旁证，[arXiv 04-10 New](https://web.archive.org/web/20240410053401id_/https://arxiv.org/list/cs/new)是翌日收录事件。[v1](https://arxiv.org/abs/2404.06429v1)只作同初版机制原件，后续版本或代码不回填首发事实。

## Google Cloud Next / Gemini 具名切片

由当窗发布线索追发布正文、release notes、前序发布或仓快照，而不是用 Next 总索引或美国当地会程充作兑现日期。Cloud Blog 有精确到日的 `datePublished: 2024-04-09`，Developer Blog 当日日期也只精确到日；原源若给带时区时间则按北京时间（如 JetStream commit），不从日期字段倒推时钟。

| 原件 | 此窗筛选、日期和事件差分 |
| --- | --- |
| [Google Labs Gemini API](https://developers.googleblog.com/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/) | 04-09 官方，Gemini API public preview 扩地区、新 speech/audio 输入和 File API；同视频图像+语音处理为 AI Studio 当时边界，非该 API 已支持。System instructions、JSON mode、限制函数输出方式是接口发布，不宣称约束机制、执行权限或输出业务正确性。 |
| [Vertex AI release notes](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024) | 04-09 区分 `gemini-1.5-pro-preview-0409` 的渠道预览、Gemini 1.0 Pro Search grounding preview、001/002 版本和在线 evaluation，并单列 Imagen 2 `imagegeneration@006` 默认水印下既有 seed 语义变化；新默认不能用旧 seed-alone 客户端契约。 |
| [Agent Builder 技术说明](https://cloud.google.com/blog/products/ai-machine-learning/build-generative-ai-experiences-with-vertex-ai-agent-builder)、[Agent Search 日志](https://cloud.google.com/generative-ai-app-builder/docs/release-notes#April_09_2024) | 04-09 组合 Search/Conversation 的平台宣布不是新 planner，04-24 才是 console/docs 改名；04-09 独立触发的接口含公共 Preview stateless Ranking API 和 Check Grounding，通过证据集给支持分/引文，后者实验状态还包含冲突引文。不能当真实世界验真。 |
| [Ground with Google Search](https://cloud.google.com/blog/products/ai-machine-learning/grounding-gen-ai-in-enterprise-truth) | 04-09 公开 Gemini 1.0 Pro 的 Vertex AI 预览；不误拼入 1.5 预览。后来的 [GA/动态检索说明](https://cloud.google.com/blog/products/ai-machine-learning/rag-and-grounding-on-vertex-ai)为窗外事件。 |
| [AI Hypercomputer 技术原帖](https://cloud.google.com/blog/products/compute/whats-new-with-google-clouds-ai-hypercomputer-architecture) | 04-09 报 TPU v5p、GKE 对 v5p 及 TPU multi-host serving 的 GA；这些是支持/部署事件，v5p 首次公开非本日。JetStream [v0.2 发布差分](https://github.com/google/JetStream/commit/ae2ca8cd091c628d48f3817544124250953ea905) commit `04-05T20:20:05Z`＝北京 04-06，4/9 UTC 接续 docs/debugger 提交已是北京 04-10。DWS 两种模式已见 [2023-12-07 原帖](https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler)，本窗扩大可用接口、不重收调度机制。PyTorch/XLA 2.3 将跟随旬后 upstream release，不能写成本日。 |
| [JAX changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-4-26-april-3-2024)（SRC-JAX 按需） | AI Hypercomputer 技术文提及 JAX/OpenXLA，定点查 0.4.26（04-03）和 0.4.27（05-07）的原始 release 日期，未见 04-09 版增量，不扩扫历史 PR、普通修补或每周工程源。Hyperdisk ML Preview、FUSE cache GA、Parallelstore cache Preview 仅采本日时间与可用状态作为发现边界；[更详细 Storage 文](https://cloud.google.com/blog/products/storage-data-transfer/storage-announcements-at-next24)明示 04-10，不回填其更详细规模、更不将厂商缓存吞吐倍率作为当日机制实测。 |
| [Gemma family 原发布](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/) | 04-09 分 CodeGemma、RecurrentGemma 2B 与 Gemma 1.1。前两者各为可用对象，早期 Griffin 架构并非本日；Gemma 1.1 核为改良模型发布，原帖未给足以识别独立新训练机制的细节。HF exact commit API 对这几个模型提示 gated，无权重上传时钟，官方技术发布为日期依据。 |
| [Gaudi 3 Intel IR](https://www.intc.com/news-events/press-releases/detail/1689/intel-unleashes-enterprise-ai-with-gaudi-3-ai-open-systems) | `Apr 9, 2024 11:35 AM EDT`＝北京时间 04-09 23:35，采用架构宣布而非首供货时间；市场对比标作题材线索，其大模型性能数是厂商预测，不当独立实测。 |

## 初筛、差分与恢复

首批独立准入校准已通过，拟入选 `2404.04633`、`2404.04793`、`2404.05019`、`2404.04298` 的命题仅在原始实验及接口内成立。代表排除：`2404.04442` Agent 综述整理既有 prompting/tool/evaluation，没有新增机制或有对照的失败边界；`2404.04925` 多语综述提出资源和分类法，没有新增观测对照；`2404.04441` A100/GH200 stencil HPC 对照不直接解释基础模型执行路径；`2404.04326` 的作者问题是科学假说生成，按暂缓范围排除，不抽取操作细节。

分层初筛与实际审阅改判（已读拟相关项的完整题摘；边界不清时读对应正文）如下。保留候选与具体证据集中于日报 §3–4，不重复造账本。

| 筛选层 | 代表性记录 |
| --- | --- |
| 推理与内存 | [Radial Networks v1](https://arxiv.org/html/2404.04900v1) 初拟入选、复核转排除：§4 只验证 OPT 的 residual 大小变化，§5 路由/统一 cache 是设计提议，原文没有受控的整路由模型、输出回归或 KV 兼容性证据。残差小不证明删层可行，不能作为新设计可用性的证据。 [SoftPromptComp v1](https://arxiv.org/html/2404.04997v1) 摘要拟有损压缩，§3–4 实读只说明摘要+soft prompt 的路线和评价目标，不足以分离 weighting、参数训练及任务对照，未识别可采增量。 [2404.04265](https://arxiv.org/abs/2404.04265v1) 是推荐矩阵分解；[2404.05368](https://arxiv.org/abs/2404.05368v1) 的实测锚是 MobileNet/Eyeriss/Simba，非本项目模型路径的量化映射。 |
| 训练与能力 | [AfriBERTa 压缩](https://arxiv.org/html/2404.04759v1) 通过一类小样本 NER 优化，总体延续既有稀疏/蒸馏/量化取舍，当前不见可与多语底座选择分离的额外失效机制；保留更直接改变校准建议的 Multilingual Brain Surgeon。`2404.04293` 是加入逻辑谬误监督的新题集与下游分，没有隔开模型既有先验和题型换写的最小设计证据；与同时改变干预支路、排查记忆捷径的 `2404.05545` 区分。 |
| 多模态生成与控制 | [DTC123](https://arxiv.org/html/2404.04562v1) §4–5 是单图向 3D 的 teacher/student 重建优化，现有结果仅支持此配方的局部 course schedule，不能转给通用生成模型条件或分解取舍。 [RoboMP2](https://arxiv.org/html/2404.04929v1) §3–4 的感知后加示例召回只验证受限 VIMA/实机任务中现有组合，未给跨执行接口的基础模型增量；[CAMP](https://arxiv.org/html/2404.04920v1) D4RL／Meta-World 的 scripted label 与 classic offline policy，不作为 VLA 或基础模型训练机制。 [Humanoid-Gym](https://arxiv.org/html/2404.05695v1) 是实机 locomotion 及仿真迁移工具链，未给语言/视觉模型参与的系统条件；[LLM-BT](https://arxiv.org/html/2404.05134v1) 将既有 LLM/识别/BERT 解析接入 BT，当前结果不足以从整套工作流剥离新的可迁移控制机制。 |
| 多模态与可靠性评估 | [MM-MATH](https://arxiv.org/html/2404.05091v1) 结合具体教材几何题与不同模型，图文误差归因和题目构成耦合，暂不将单域题集误差占比转为通用过程评价结论；另保有 controlled perturbation/步骤标签的对照。 [Deepfake 检测](https://arxiv.org/html/2404.05583v1) 只说明当前 CLIP 侧路在选定人脸数据跨集合的 AUROC，未发生可迁移基础模型机制变化。 [360°REA](https://arxiv.org/html/2404.05569v1) 两类任务支持角色评价与经验池组合可用，但没有相同审查预算和独立反馈的设置来归因角色变化，不能把组织隐喻换成独立机制。 |
| 安全信号 | `2404.04392`、`2404.05188`及两份 watermark 材料只保防御与验证边界，表述不含任何攻击样例、利用、隐私提取或逃避操作。`2404.04849`、`2404.04886`、`2310.00322`、`2311.08268`、`2403.07865` 的操作性部分不纳入；`2403.07865v3` 首版已有架构、此修订附安全自评/缓解讨论，仅保留「生成器的自评不等独立验收」这条既有防御结论，不采用修订中操作性实证。`2404.05264` 是多模态安全目录与议程，不转载案例，不作漏洞发现或重现。 |
| 超范围 | 临床推断 `2404.04510`、细胞领域 `2404.05022`、临床 agent `2404.04667`、脑成像 `2404.05468`、天线/MIMO `2404.05536` 不用通用术语搬回七部分；Google 04-09 量子态档同样排除。跨学科潜在风险不通过题摘衍化操作。 |

### Replacement 精确对读停点

由同日 R 分组定位相关主线及有反证/安全/配置变化线索的项目，再查[版史](https://arxiv.org/abs/2304.06875)例证：本常规批的提交期上界为 `2024-04-08T18:00:00Z`，提交只是定位版，公告页判归属。用相邻精确 HTML 核方法段、关键表图及局限，不把新版页面最新版本或编辑量当实质贡献；比对 33 个具名家族的受影响切片。9 项确认本窗有足以改变证据范围的差分，详见日报。其余排项按原因分层：

| 差分层 | 未重复入选及理由 |
| --- | --- |
| 核心方法/主指标无变 | `2305.02869v2→v3` Masked Structural Growth、`2310.12942v3→v4` RNN 形式表达定理、`2403.03894v1→v2` IRCoder、`2403.18742v2→v3` alignment dynamics、`2404.02241v1→v2` checkpoint 线性组合、`2404.03204v1→v2` RALL-E、`2404.03543v1→v2` CodeEditorBench 与 `2404.03592v1→v2` ReFT 保持算法、核心命题、实质表图或主要音频/任务评价；调整文稿/例子不另作事件。 |
| 原对照重新布局或局部描述校准 | `2305.17328v2→v3` Zero-TPrune 保留注意力图修剪和核心 ablation；`2308.12032v4→v5` IFD 的 pre-experience distribution 实验在 v4 Appendix A.2、LLaMA2 表在 v4 §4.3，新稿移位并解释 PMI 联系。`2309.17453v3→v4` 已有四首 token、新行替代和四百万 tokens 流式文本结果；v4 摘要周边更明确窗内可读范围，不是增加可回忆历史或新实证。`2310.06770v1→v2` SWE-bench 的训练集、oracle 4.8% 和 oracle-collapsed 消融已在 v1。`2310.08041v2→v3` QLLM 的 W6A6 硬件约束、channel reassembly 及 weight correction 仍在，新增澄清不建立新运行支持或部署收益。`2311.09702v2→v3` EureQA 已有语义替换和 oracle 检索失败，图示/节题不扩证据。`2312.11882v1→v2` ConsistentEE 的按实例难度与 RL early exit、相同任务质量/速度比较主线未变。 |
| 闭环与安全边界复核 | `2403.03954v2→v3` DP3：人类安全停止、判定口径及表 XIII 已在 v2，v3 §V-D 重述不新增安全协议或通用界；`2403.13801v1→v2` 坐标级语言计划仍依赖场景和动作接口，理论/引用扩充非增控制机制；`2401.13034v2→v3` LoSSE 同受限线性在线模型与相同任务对照，未添新遗忘保证。 |
| 范围或实际重写不足 | `2305.18240v1→v2` XGrad 扩一般网络实验但没有基础模型训练的独立执行对照；`2403.13808v1→v2` SSL 数据多样性保留现有同域关系和表 5，不另计分；`2403.18349v1→v2` RLKF 域内真值、域外 self-consistency 标签和两种数学评估已在旧文；`2404.04167v1→v2` CT-LLM 在 §6.2 重排 CHC-Bench，保留原 2B 训练配方和已存在的主对照。另有 `2403.07865v2→v3` 的安全信号按上表的防御边界关闭。 |

停止位置：本日三组主题切片、具名发布和必要差分已处理，外部无法恢复切片只按[日报 §5](../../10/README.md#5-缺口与下一步)的入口与条件重开。独立日终终审见[日报 §6](../../10/README.md#6-复核)。
