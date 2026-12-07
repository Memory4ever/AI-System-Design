# 2024-03-06 Daily：来源与筛选依据

检查开始 2026-12-03 07:02 +08:00。本窗为北京时间 2024-03-05，UTC 2024-03-04 16:00:00 至 2024-03-05 16:00:00（右开）。只查每日来源和实质变更触发；不使用 Catchup，不做 Weekly 或 AI for Science，不恢复暂停混元来源及其不可分割等价件或指定 OpenReview 记录。

## 机构来源

以 03-03～03-07 前后官方历史段定位，不用当前首页未命中说明历史无漏。机构域模型、训练、对齐、推理、长上下文、多模态与 Agent 检索只辅助定位；下列候选之外没有可回指到本窗的具名原件。

| ID | 有界实际入口、停点与排除 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Milestone](https://openai.com/research/index/milestone/)与 `site:openai.com/index` + 模型/系统/训练 + 03-04～03-06 定点定位；[Sora 技术正文](https://openai.com/index/video-generation-models-as-world-simulators/) 02-15，[Sora 产品更新](https://openai.com/index/sora-first-impressions/) 03-25；限能回指的技术正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news)历史模型段的官网限域查询；[Claude 3](https://www.anthropic.com/news/claude-3-family)官方日期 03-04，不拿次日转述改变归属。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 03 月归档](https://research.google/blog/2024/03/)及[2024 Publications](https://research.google/pubs/?category=2024)按模型与系统题意过滤；[Social Learning](https://research.google/blog/social-learning-collaborative-learning-with-large-language-models/) 03-07，[SIMA](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/) 03-13。不同渠道是否先发应以对应原件判定。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及[Meta AI Blog p8](https://ai.meta.com/blog/?page=8)的 02～03 月边界与官方域定点；[SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 03-20；[Llama 3](https://ai.meta.com/blog/meta-llama-3/) 04-18。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)和[p9](https://qwenlm.github.io/blog/page/9/)；相邻作者日期 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04、[Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 03-28；后续页面修改不划为新的本窗模型事件。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)、News 429；替代用 [API 历史](https://api-docs.deepseek.com/updates/)和 [LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[MoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[Math](https://github.com/deepseek-ai/DeepSeek-Math) 官方项目原归属和近窗变更；当前 API 历史起段在 05 月，对早期发布不成立否定证明。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[平台 changelog](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI](https://github.com/orgs/MoonshotAI/repositories)，以及两官方域 03-03～03-07 长上下文/模型原件补检。后来的可见平台记录或仓库创建不回填本窗。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。不请求 Research、T1、官方仓库或等价线索；未审核。 |
| SRC-ZAI | 首查 [Zhipu Research](https://www.zhipuai.cn/zh/research)；以[官方里程碑](https://www.zhipuai.cn/zh/about)、[发布说明](https://docs.z.ai/release-notes/new-released)及[GLM-4](https://github.com/zai-org/GLM-4) 原项目定位；初代 GLM-4 在 2024 年 1 月，开放 GLM-4-9B/技术报告为 6 月；非本窗。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[组织项目](https://github.com/orgs/ByteDance-Seed/repositories)与下节年度筛选 API；可见目录没有本窗日期，未返回的目录条目不能用作无命中证据。 |
| SRC-BAIDU-ERNIE | [ERNIE 中文技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 官方程序库](https://github.com/PaddlePaddle/ERNIE)和百度发稿的[ERNIE 4.0](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)，原发稿为 2023-10；后期 4.5/ERNIEKit 路线不能替代历史本日。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代项目](https://github.com/XiaomiMiMo/MiMo)及[首代技术报告 v1](https://arxiv.org/abs/2505.07608v1)。首代是 2025 年，窗口历史不适用。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)、[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)，作者[abab6.5 公告](https://www.minimax.io/news/abab65-series)明记 04-17。早期目录检索为有界，未把当前栏目当历史全量。 |

### Seed 年筛恢复

[论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)和[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)，返回 `sub_article_list` 需请求头 `x-tt-locale: US`。论文 token 0/20/40 可见 19/18/10 条，`total=52`，40 页声明 `has_more=false`；60 复测 0 条。博客 token 0/20 为 2/0 条，`total=31`，20 页声明结束，40 复测仍空。以 `ArticleMeta.ArticleID` 去重、`PublishDate` 毫秒转北京时间；临界可见论文 ID 26 为 03-02、ID 220 为 03-10、ID 75 为 03-20（前者回链 [SDXL-Lightning](https://arxiv.org/abs/2402.13929)，ID 220 回链 [2503.07906](https://arxiv.org/abs/2503.07906)，直接说明目录日不等于 arXiv 首发）。保留差额 5/29 条；未来若拿到带遗漏条目和正文的官方目录，仅复开本窗本来源。

## arXiv 原始公告与边界

[arXiv Computer Science 历史原榜](https://web.archive.org/web/20240305140344id_/https://arxiv.org/list/cs/new)归档时间 2024-03-05 14:03:44 UTC，摘录原件 SHA256 `d5a7138c144ae628f3c62a9781ee9ab4442d210fd572dfdad0c70552c4337a3c`。正文是 “announced Tue, 5 Mar 24”，接收期 Fri 1 ～ Mon 4 Mar；实数为 New 756（#1–756）、Cross-lists 90（#757–846）、Replacements 496（#847–1342）。快照单页已到 #1342，配置上限 2000；较早的当日快照可能仍显示 03-04，不能按存档文件名当公告日。按 [arXiv 公告日程](https://info.arxiv.org/help/availability.html)，纽约当时 EST，前夜 20:00 是北京时间当日 09:00；采用榜单公告日期，不声称某论文实际公告时分，不使用提交或 DOI created 代替。

实际按分类和主题的交集遍历公告相关标题，另用稳定术语检索漏题摘要并定点读摘要。分类为 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`，先据归入任一分类的 arXiv ID 去重。主题包括：language/foundation model、Transformer、SSM/Mamba、tokenization；alignment、rehearsal、instruction tuning、LoRA/PEFT、distillation；speculation、Jacobi、KV、quantization/compressibility、GPU/CPU/parallel、runtime/batching/serving、compiler/kernel；Agent/tool/grounding/retrieval/RAG、reasoning、scoring/calibration；视觉语言、world model、embodied、图像/视频生成、diffusion/VLA。关键词只导航标题及定点题摘，不拿普通 accelerator/GPU/规划等泛命中当逐篇学术队列。无标题关键词的相关抽查包括 document-VQA 检索、与 language-model 相关的架构同义词；宽榜的全部 1,342 行是原始边界，不是待审论文数。对 replacement 只读具体修订/纠错信号、证据冲突或已知相关的新实验线索；版本数不等于新的机制数。

首批由主会话校准：以 2403.01081、2403.01244、2403.01384 和同窗 llama.cpp 为正侧；以 2403.01407 点云分割、2403.00822 应用组合、2403.01234 AI for Science、2403.01038 进攻性自动化、2402.05044 机构拼写为分层反侧。第二批增加 serving/CPU offload/quantization、speculative 两条不同机制和重要补充修订，避免将“只能离线/小模型/一类任务”一律判无贡献；最终处置见日报。

### 可供抽检的排除与边界

| 分层、原件 | 最小判断 |
| --- | --- |
| 多模态范围：[Region-Transformer](https://arxiv.org/abs/2403.01407v1)、[InteraRec](https://arxiv.org/abs/2403.00822v1) | 分别以单一 indoor point-cloud 分割任务的 region growth、推荐 UI 的截图摘要为主要增量，并不改变视觉语言共享编码、生成或真实环境闭环。相比之下，入选的 xT 改变全局上下文的传递位置，CRG 显式对比同一模型的两种条件，不仅是在图上加标记。 |
| 系统范围：[FedRDMA](https://arxiv.org/html/2403.00881v1)、[fair/firm DNN scheduler](https://arxiv.org/abs/2403.00766v1) | FedRDMA 的按 chunk 背压与接收 MR 预分配针对通用跨域大参数上传，§3–4 与 FedLLM 的网络对照不改训练状态、集体通信、同步/收敛或 LLM 特有决策；不把负载名称和 WAN 吞吐直接当 LLM 系统新机制。Fair/firm DNN 统一按 deadline hit rate 满足租户目标，不见 foundation-model 阶段、动态序列状态或请求级独有证据。 |
| 基础模型应用：[LocalRQA](https://arxiv.org/abs/2403.00982v1)、[Birbal](https://arxiv.org/abs/2403.02247v1) | 分别组合现有检索、训练、测试和部署工具及在固定竞赛预算下准备指令数据；不是新的检索生命周期、执行机制或可归因训练一般结论。 |
| 多模态可迁移性：[RegionGPT](https://arxiv.org/html/2403.02330v1)、[ResAdapter](https://arxiv.org/html/2403.02084v1)、[UniCtrl](https://arxiv.org/html/2403.02332v1) | 读取相关方法/观察：区域描述的特征补齐和数据重制绑 ROI 任务；分辨率 adapter 在所测模型家族、风格基座中的实验不证明独立的一般“分辨率先验”契约；首帧 K/V 与运动注入的互接绑定当篇视频 backbone 和离线样例，没有发现改变跨视角几何/动态或采样保证的反例。分别保留 ROI 任务设计、插件适配和视频后处理线索；不当作被审计的架构替代。 |
| RAG/Eval：[FT vs RAG for Less Popular Knowledge](https://arxiv.org/abs/2403.01432v1)、[FENICE](https://arxiv.org/html/2403.02270v1)、[LMORT](https://arxiv.org/html/2403.01999v1) | 第一项在不同热度的 QA 比较现有 RAG/合成微调，检索与增强同时影响得分，未给出能区分记忆与检索决策的新约束；FENICE 将既有 claim 提取和 NLI 匹配组合扩到长摘要，当前可采用的原子断言证据路径不变；LMORT 选层代理和轻量 tuner 只在 BEIR/NDCG 比较，仍落后同尺度端到端微调，未证明会改变外部索引选型或生成—检索双生命周期合同。另将受控 refusal failure 的 2403.01461 按反证准入，避免把“应用数据集”当统一排除。 |
| AI for Science 与 offensive 边界：[2403.01234](https://arxiv.org/abs/2403.01234v1)、2403.01038、2403.00871 | 首项只用于识别分子活性领域范围，后两项按标题识别主任务是进攻性自动流程，不展开技术细节或将其作为入选证据。 |
| 本窗 replacement/offensive 及撤稿：[2402.05044v3](https://arxiv.org/abs/2402.05044v3)、[2402.15727v2](https://arxiv.org/abs/2402.15727v2)、[2402.13809](https://arxiv.org/abs/2402.13809) | SALAD-Bench v3 的榜与版本注均仅机构拼写；后者 v2 明记修参考文献，未见改变安全设计的证据；NeuralDiffuser 作者明记实验实现错误，版本史标撤回，且用途是领域 fMRI 重建，只留纠错信号。未采用其结果或 Books。 |
| 本窗重要 replacement：[2402.09963v3](https://arxiv.org/abs/2402.09963v3)、[2402.12151v2](https://arxiv.org/abs/2402.12151v2) | 09963 v3 在 03-03 08:42:07Z 提交、榜 #1246；前版是 02-25 的 v2，不误认修订号。12151 v2 03-03 20:06:24Z 提交、榜 #1257；两项精确版本证据及有限处置见日报 §4，第一次上传的日期不重写。 |
| 同家族／跨日：[旧 Sarathi](https://arxiv.org/abs/2308.16369)、[Claude 3](https://www.anthropic.com/news/claude-3-family) | 不以 Sarathi-Serve v1 再认 chunked-prefill 概念首创；只取与旧设计明确不同的 policy/评价。Claude 3 03-04 官方材料是前窗；只作去重，不用媒体日期改变归属。 |

## 表外 Stability AI：SD3 技术披露

[官方博客](https://stability.ai/news-updates/stable-diffusion-3-research-paper)原 HTML `datePublished=2024-03-05T05:54:26+0000`，[作者同题研究页](https://stability.ai/research/scaling-rectified-flow-transformers-for-high-resolution-image-synthesis)则为 08:33:00 UTC，两者均在本日窗。前一 preview 已出现产品名，但本窗为结构、目标、有限人评与推理侧取舍的技术披露新增。博客同时写 arXiv 即将可访问；当前指向后到的论文不证明 Mar 5 取得整篇版本。只采用两个原页中可核的技术说明，不用后来论文 ablation 或权重回填；定点同族信息已传下一报告负责人与主会话，不回写其他日期。

沿官方页的相邻条目定点查 [TripoSR 联合发布](https://stability.ai/news-updates/triposr-3d-generation)：HTML `datePublished=2024-03-05T03:16:00+0000`，与[榜 #681 原报告](https://arxiv.org/html/2403.02151v1)同族。仅本窗两篇有具体发布触发，不随后扩查该厂商全部栏目。

## 按需来源：llama.cpp

[精确 UTC 日期参数的主分支页面](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-04T16%3A00%3A00Z&until=2024-03-05T15%3A59%3A59Z)的 REST 替代接口 403；在 Github HTML 的 `commitsRefRoute.commitGroups` 页面拿到 22 个相邻项。网页筛选仍包括窗外时间，手动以 `committedDate` 先筛 UTC，再以 PR 合并记录和实际合并 commit 对齐。后端边界最晚 UTC 03-05 21:27 的 #5892；早侧到 UTC 03-04 07:57 的 #5847；本窗切片夹在 UTC 03-04 18:24 与 03-05 13:56:24 之间。查相关语义改动和纠错，而非逐批历史 PR 或整月 release。制度上把项目当唯一家族，具体实现事件各自保留时间和版本。

| 事件 | UTC 原时间、精确 patch 与处置 |
| --- | --- |
| [#5625](https://github.com/ggml-org/llama.cpp/pull/5625) stochastic speculative sampling | merged 03-04 18:24:00，[`6d341ab`](https://github.com/ggml-org/llama.cpp/commit/6d341ab6c53cd51f2921d986d0090cc8b049b39a.patch)。作为机制实现、非首次理论；见正文。 |
| [#5796](https://github.com/ggml-org/llama.cpp/pull/5796) embeddings | merged 03-04 20:31:20，[`29ae62d`](https://github.com/ggml-org/llama.cpp/commit/29ae62d2ae163e2b68aa0ad3bf2ab4636de0c957.patch)；模型非因果路径、pooling/输出 API 是真实语义变化，非单纯改名；见正文。 |
| [ggml/750 合并主树](https://github.com/ggml-org/llama.cpp/commit/9fa262734733573fa629ffc97dfcb971fe3f4832)、[原 PR patch](https://github.com/ggml-org/ggml/pull/750.patch)及 [unknown status](https://github.com/ggml-org/llama.cpp/commit/a1c6d96ed8f906aa1cda439f7386b1171a22bf9f.patch) | llama.cpp 主树 committed 03-04 18:54:23，与 ggml 上游 PR 日分开；传播图运行返回状态、状态字符串带 unknown 回退，不等于任一 backend 完整的取消、回收或重试合同。 |
| [#5862](https://github.com/ggml-org/llama.cpp/pull/5862) | [`21b0867`](https://github.com/ggml-org/llama.cpp/commit/21b08674331e1ea1b599f17c5ca91f0ed173be31.patch) committed 03-05 08:08:35；SYCL 矩乘 CI/unit-test fault 线索，范围限相应 backend；不能将同步进来的其它修改当同一 bug 根因或全平台改进。 |
| [#5835](https://github.com/ggml-org/llama.cpp/pull/5835) | [`61d1c88`](https://github.com/ggml-org/llama.cpp/commit/61d1c88e155515dd03940913a5707ea84a8b119b.patch) committed 03-05 12:33:42；只取公开 Vulkan backend 变更受影响条件，二进制 shader 和非相关重构不做全面审计。 |
| [#5885](https://github.com/ggml-org/llama.cpp/pull/5885) 及 [revert](https://github.com/ggml-org/llama.cpp/commit/82cb31eb93fd19b74115e0f0133225d1dfdbfdbc.patch) | committed 03-05 13:44:29 与 13:56:24；JSON/JSON array grammar 对未转义换行的改动同窗被逆转，不当作窗末已上线约束。03-05 16:33:08 的后续控制字符改动属次窗。 |

普通对照：#5874 仅 speculative Windows 编译修复；默认 Nix/CI/CMake 变更不扩成新推理机制。会议与其他按需来源只测对应日期或具名触发。已知 [FAST’24](https://www.usenix.org/conference/fast24)是 02 月底，[MLPerf v4](https://mlcommons.org/2024/03/mlperf-inference-v4/)结果为 03-27，未见本窗发布批；不全站翻会议、周源或暂停 OpenReview 家族。

## 恢复点

作者已完成本日 [候选—证据](../../06/README.md#3-候选与判断)对应及来源记录；不修改共享 Books、索引、Learning State 或其它日期。终态隔离、恢复入口以日报 §5 为准。独立验收由非作者实际检查后落 §6。
