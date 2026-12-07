# 2024-08-16 Daily 发现记录

检查：2026-12-03T04:36:13+08:00 起；报告默认窗仅为北京时间 **2024-08-15**。只查来源表的日源与实际触发项，不用 Catchup、旧 Weekly 或邻日报的候选反推。下列跨日检查仅为精确日期/家族去重。

## 日榜边界、查询和停止点

- [官方 CS/新公告的历史正文](https://web.archive.org/web/20240815013652id_/https://arxiv.org/list/cs/new)三段均标 Thursday, 15 August 2024，明确显示 New 272/272、Cross 42/42、Replacement 230/230；[档案记录](../ARXIV_ARCHIVE_RECOVERY.md)含 Wayback digest `LMVQAXTSYSN3NGE6STFJJGKF3JO2VEKJ`。另一抓取返回重定向，未用于公告证明。恢复的三段均无下一页。
- 在官方宽榜按分类标签 `cs.CL/LG/DC/AI`、`cs.CV/RO/AR/PL/OS/PF/IR/MA` 匹配主题。实际检索词族为 `language model|language modeling|foundation model|instruction tuning|mixture.of.expert|preference optimization|reinforcement learning from human|multimodal|multi-modal|vision.language|world model|whole.body|humanoid|video generation|diffusion|flow matching|GPU|memory.bandwidth|kernel|collective|parallel training|fault.toleran|checkpoint|model serving|KV cache|agentic|RAG|retrieval.augmented|context learning`，标题＋摘要查询；同段用 arXiv ID 去重后的机器线索为 New 96、Cross 15、Replacement 94。宽词 `kernel`、`diffusion` 等只提示导航，许多是领域应用；这些读数不是逐份筛选数或有效事件数。另以 `quantiz|transformer|attention|reasoning|editing|shared representation|GPU|latency|overhead|multimodal` 与标题浏览找简写、系统、效能和修订漏项，例如 Aquila2、DDIM、LPU、BMC、TOR、SPiT。
- 只对可能改变机制、设计选择或可比性者读完整题摘。对修订优先用历史列表的精确 `html/<ID>vN` 锁版本；下文仅为必要对照补读前版。目标日后看到的 arXiv 作者提交史用于版本校对，不当作公开日期。检查拟收条目的当下 `Comments`、版本及公告标记，未用当前网页层 `last updated` 改归属。
- 交叉段例：`2407.11133` 在该段为已有编号的跨类收录，不当新正文事件；`2408.07503` 为一般异步随机优化的 delay 理论而无本窗大模型运行时/分布式执行机制，`2408.07386` 为通用 fading-memory 分析，`2408.07472` 为语音解混特定任务。医学、分子和药物类不进入 AI 主线。安全暂停的源及不可分材料不作替代查找；只记录处置，不保留可复现攻击细节。

## 日源与按需入口

| 来源 | 原始依据和实际停点 |
| --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)按北京时间保留 08-14/15/16 夹口：Met 08-14 18:00、[Indeed](https://openai.com/index/indeed) 08-15 15:00、08-16 19:00 的安全通告窗外。[SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified)在 08-13，未因本窗媒体重述再纳。Indeed 是客户应用和已有 API 接入案例，没有可识别的新架构/训练或通用质量对照。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)以日期和 caching/inspection/Claude 系统题定点，与[平台更改纪要](https://platform.claude.com/docs/en/release-notes/overview)交叉。纪要 08-14 日期级、无时区；当前重写文章显示 2025-08-14 且内含 2024-12 更新，不采用网页新日期。本窗依据是 [GitHub SDK release](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.34.0) 原始 datetime `2024-08-14T16:00:20Z`及 [PyPI](https://pypi.org/pypi/anthropic/0.34.0/json) wheel `16:00:48.985196Z`、sdist `16:00:50.397919Z`，均北京 08-15。源代码锁 v0.34.0，纪要只辅助确定 API beta 语义，不用其推测同分钟服务器上线。 |
| SRC-GOOGLE-AI | [Research August 2024](https://research.google/blog/2024/08/)可见日期 22、21、21、16、9；[DeepMind Blog](https://deepmind.google/blog/)对 08-14 到 08-16 做模型、训练和多模态定点补检。[Imagen 3 arXiv](https://arxiv.org/abs/2408.07009)在 08-14 榜；二手 08-15 的 ImageFX rollout 说法并无本窗确定的新技术正文，不用媒体时刻归属原论文或宣称同期能力变化。 |
| SRC-META-AI / SRC-OPENREVIEW | [Meta Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13&sort_by=relevance)实际页上 August 12 → 15 → 16 夹口，08-15 为 HCR 论文的期刊记录。[TMLR PDF](https://openreview.net/pdf?id=DOWSP7y2cu#page=1)的出版页和核心命题可恢复；forum/API 验证页不可用。与 [arXiv v3](https://arxiv.org/html/2404.02866v3)对照：同作者同家族，仍限制为无偏重建估计与 MNIST/CIFAR-10/ResNet-18/Swin-T 中的防御性置信边界，前版已指出 ImageNet 不充分；没有本窗明确改写机制或安全结论，不重列。仅核此 ID，无会议扫描、不查用户暂停的另一 ID 或替代来源。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)，44 条中八月可见 08-08 Qwen2-Math、08-09 Qwen2-Audio、08-29 Qwen2-VL。目标日无相关技术发布。 |
| SRC-DEEPSEEK | [更新纪要](https://api-docs.deepseek.com/updates/) August 可见 08-02 磁盘缓存，未覆盖 Prover 作为论文、代码或权重的事件。Prover 的日期原件下列单独核对，不能划为零命中或直接采用。 |
| SRC-MOONSHOT | [Kimi 平台更新记录](https://platform.kimi.com/blog/posts/changelog)的 2024 年 8 月可见 08-28，配合 [作者项目目录](https://github.com/MoonshotAI)与按域限到 08-14～17 的 `Kimi|Moonshot long context|Agent|model` 日期碰撞核验，无主线命中。 |
| SRC-TENCENT-HUNYUAN | 暂停，不查官方、人名替代、站外镜像或不可拆分材料；不作“无命中”判断。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)以 2024-08-15/GLM 事件查；[GLM-4 上游固定 commit](https://github.com/zai-org/GLM-4/commit/e812f38758a2bfd36eb57e6da07d91851e8a073b) 的 authored/committedDate 均 `2024-08-15T22:46:53+08:00`，同次 [README 发布行](https://github.com/zai-org/GLM-4/blob/e812f38758a2bfd36eb57e6da07d91851e8a073b/README_en.md#update)明确 08-15 将模型、LongWriter-6k 与 demo 公之于众；main 现版已重排，早期 fork 不作证。 [模型 card 固定提交](https://huggingface.co/zai-org/LongWriter-glm4-9b/blob/81b025e373d163efd7908a787b3fb907424c6184/README.md)、[兼容性改动](https://huggingface.co/zai-org/LongWriter-glm4-9b/commit/23fa79207fed04d57ce8f74829973df4883424d9)与[数据工件](https://huggingface.co/datasets/zai-org/LongWriter-6k/tree/0db15c0624f19d63e2efe1021595af933cc5b6cc)锁身份；上传早于发布声明，不能单独证明那时外部可读。[论文](https://arxiv.org/abs/2408.07055)已经在 08-14 榜；本日发布不再提出不同的理论/训练机制，故来源表留工件事实、不重复候选或改 Ch29。vLLM 示例作者另标 08-18。 |
| SRC-BYTEDANCE-SEED | 官方 [paper 2024 p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) → [p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true) → [p40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=40&order_desc=true)，`x-tt-locale: US` 返回 19/18/10，末页 `has_more=false`；总数元数据 52 与实际条目 47 不同，日期夹口在 p20 的 07-29/09-03。技术博客的 [英站 2024 p0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)只公开返回两条可读的 Oct/Dec，p20 响应已到结束但无条目，不拿空响应证明 08-15 无内容；[研究入口](https://seed.bytedance.com/en/research)、日期精确的站内域名称和作者 arXiv 日榜定点补充未发现必要待核项，保留历史目录可见性限制。 |
| SRC-BAIDU-ERNIE | [技术目录](https://ernie.baidu.com/zh/research/)与[旧更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)可恢复入口做历史日期夹口补检；现有 ERNIE 4.5 仓和技术页偏后年份，未将近版内容倒填。限定 ERNIE 语言/多模态机制、训练/推理/部署，没有当日具体待核原件。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)、[2505.07608](https://arxiv.org/abs/2505.07608)确认该研究系列起于窗外 2025。 |
| SRC-MINIMAX | 可恢复的 [国际站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[项目目录](https://github.com/MiniMax-AI)按日/相关主题检索，以官方 [08-31 Video-01](https://www.minimax.io/news/Video-01)和[同日公司更新](https://www.minimax.io/news/3-billion-interactions)只作日期邻证；不以 08-31 宣布回填 08-15。 |
| SRC-LLAMA-CPP | 确认[维护者讨论 #9041](https://github.com/ggml-org/llama.cpp/discussions/9041)日期与同页日志；首帖 datetime `2024-08-15T11:43:49Z`，当窗。其 A10G microbench 与端点 K6 不合并，不顺带扫普通 commits 或称通用发布。 |

定点日期检查没有触发其他按需来源的必要材料。例如 [MLPerf Inference 4.1 正式批次](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)为 08-28，[TensorRT-LLM 0.12 正式公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/2167)为 08-29；均不当本窗发布。无每周源扫描。

### DeepSeek-Prover 工件边界

1. [arXiv v1](https://arxiv.org/abs/2408.08152v1)显示提交 `2024-08-15 13:40:03 UTC`，不在 08-15 的 272 条 New 中；[08-16 官方日榜同日捕获](https://web.archive.org/web/20240816160308id_/https://arxiv.org/list/cs/new)明确列 New。精确 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.08152) 的登记人 `arxiv.content`、状态 `findable`、`registered=2024-08-16T01:34:20.000Z`作辅助，不将登记改名实际首发。
2. [GitHub 唯一正文/代码 commit](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5/commit/2c4ba9119eef74d0d611f494261b2c5bae98c69a) 的 authored/committedDate 均 `2024-08-16T11:33:21+08:00`；repository 元数据 `createdAt=2024-08-15T15:10:07Z`只表明壳建立，未发现此前同正文。论文与当前可确认的技术正文均属 08-16。
3. [Base 权重提交](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-Base/commit/a216ed32b8d3aed96cdf010a852f82bed055e2c3) `2024-08-15T15:07:00Z`在北京 08-15，model card 首个创建则 `2024-08-16T03:35:00Z`。 [RL](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL/commit/c7ea101f862cd450258ef0fe99ca93c89a0b60de)、[SFT](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-SFT/commit/f1a3a22702f87551b848c096e75512bf708437b3)权重分别 `2024-08-15T16:26:28Z`和 `16:26:39Z`，都已经是北京 08-16。没有同期可见性事件，Base 当日稿不硬纳；只认实际已可读的论文/代码为下一日报线索。恢复条件见日报 §5。

## 近门槛材料与本次处置

| 事件 / 材料 | 理由及停止点 |
| --- | --- |
| 2408.07080 DisCoM-KD、2408.07445 Modality Invariant Multimodal Learning | 读题摘：拆训练/推理缺模态的分类器是实际设计，但实验为固定分类框架；未建立模型级共享表示与条件生成的可迁移机制，不以同属多模态准入。 |
| 2408.07107 OptiDEL、2408.07246 ChemVLM、2408.07292 LiPCoT | 前者原文图 2/§实验实际由 SAM 找疑似病灶，核心 pretraining 对照为医学；其余为化学 VLM 或以 46 人的 EEG 分类专门验证。AI for Science 暂缓，不能托一般“基础模型”名称重纳。 |
| 2408.07116 Generative Photomontage、2408.07476 TAD-SR、2408.07539 早期融合、2408.07605 Panacea+ | 局部编辑、超分或任务管线：针对同条件图像堆栈做融合、专为重建的一步蒸馏、局部分割融合、驾驶数据合成。后者 §方法/限制有共享外观噪声，但增益混合 super-resolution 与任务数据，不用多视角一致性直接证明 world dynamics 或独立机制收益。 |
| 2408.07144 Language Models as Models of Language、2408.07666 Model Merging survey | 文献综合/语言学设问，未在原题摘提出能改变主线判断的新机制、实验或纠错，不依作者背景升级。 |
| 2408.07190 BERT Conceptual Cartography、2408.07377 Substrate-Free Psychometrics | 读题摘；对语料词向量做可视化、或将心理量表用于模型，这些观测本身不是模型表示机制或跨评价设置可核的反证。 |
| 2408.07238 strategy prompting、2408.07401 DataVisT5 | 客服话术以黑盒生成 strategy library、以及面向数据可视化的 T5 多任务训练。题摘未把所测行业流程效果和基础模型设计变量独立归因。 |
| 2408.07243 dataset pruning、2408.07337 KIND | 低成本压缩评分/分组选择、class-gated 参数分解是局部机制线索；仅传统视觉小分类/分割或 ImageNet class-conditioned 单任务效果，未有大模型数据选择/共享表示跨任务的直接边界。 |
| 2408.07249 GQE、2408.07453 FactKG、2408.07494 QirK、2408.07611 WeKnow-RAG | 分别为扩展视频查询、数据库图匹配/中间表示、多个现成检索模块的组合；读题摘，未提出新状态或有界质量/成本 trade-off 足以更动现行检索方案。 |
| 2408.07410 Aquila2 | 精确 v1 §3/图 2–4 核训练监控：data、LR 与清理共同变化，下降 loss 没带来即时下游改善；框架/权重公开有身份价值，但已有公开模型与报告中没有独立可归因的状态调整机制增量。 |
| 2408.07422 LLMI3D、2408.07543 MathScape | 前者相机回归和 query 头随数据方案一起变化，题摘主要证明专用 3D 指标；后者 exact v1 §3–5 主要测试拍照数学题、难度和输出长度关联，judge/图文因果对照不足，不能仅以模型难做准入。 |
| 2408.07397 cooperative MARL、2408.07531 clinical agent | 前者图通信属非 LLM 协作策略，未给本项目 Agent 运行时的新契约；后者是现成多代理的医疗工作流，疾病场景不改通用 agent 主线。 |
| 2408.07440、2408.07558、2408.04870 等攻击类事件 | 按安全边界不纳入可复现攻击、利用链或绕开防护细节，不沿项目地址恢复；此排除不宣称审完整攻击正文或否定防御价值。本日 AED 只审可拆出的防守和测量限制。 |
| 2408.04093 v2→v3 Tree Attention | 精确版本差异主要是相关工作、图注/NCCL 拓扑说明及术语，不改变归约机制、配置或结果；不把 v1 贡献重计。 |
| 2403.15377 v3→v4 InternVideo2 | 观察附录特征层与检索补充及表移位，未改对本项目应保留的多 teacher/阶段接口约束，未发现新机制或推翻旧比较。对照只限受影响位置。 |
| 2407.19832 v1→v2 ML-Mamba | 定点比较 MSC-MLP、scan、实验表和训练设置，结构与主要对照仍承接 v1；增订措辞和图次不重审核心论文。 |
| 2408.00655 v4→v5 SentenceVAE | 摘要增强“质量和显存提升”措辞但仍保留表 4 不同比较项与较弱小模型 PPL。未据新措辞采信全面胜出；Section3/4 架构和核心实验仍非一个新事件。 |
| 2408.04614 v1→v2 Instruction Back-and-Forth Translation | 新列 Evol-Instruct 对照、补 MAUVE 和 length-controlled 估计口径，原方法/本项目取舍结论不改；不将增列的受限比较当成又一个 instruction pipeline。 |
| 2408.03219 v1→v2、2408.06663 v1→v2、2408.06840 v1→v2 | 分别加引用、确认致谢、未见可判的内容变化；旧家族与版本不要重计。 |

有独立证据的修订纳入 §3：Perseus v2（增加慢副本能耗边界与实验）、V-STaR v2（加入验证器对照与 generator 反证）、Massive Activations v2（增加可迁移/不迁移切片）、Neurally Compressed Text v2（改变对比有效性与可学习性判断）。边缘题摘排除项不打分；未进标题与主题门槛者未逐项读全文。所有候选的证据、Books 决定及未决条件以 [本日正式报告](../../16/README.md) 为准。
