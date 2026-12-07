# 2024-08-30 Daily｜发现与筛选

- 报告日：2024-08-30；窗口 2024-08-29 ～ 2024-08-29（Asia/Shanghai）；按 [日报](../../30/README.md) 的检查时间补跑。
- 只查每日目录和当窗实际触发的按需入口。暂停的来源不发请求、不使用副本；科学领域应用范围不打开。
- [arXiv CS 原始公告](https://web.archive.org/web/20240829014811id_/https://arxiv.org/list/cs/new)的标题三段均标 **Thursday, 29 August 2024**，逐段 `showing 325 of 325`、`47 of 47`、`214 of 214`，本地回放各段 `<dt>` 也为 325 / 47 / 214。Wayback CDX digest `FXW45EBTUQIPW7MH5EN6Y67RUV6PUIHP`；抓取时间是可回放身份，不冒充公告时刻。覆盖停止于每段末尾；不是 586 篇当日新论文或逐项关闭队列。

## arXiv 主题边界

先从三段中取含相关分类的标题＋摘要，用下列同义主题索引定位阅读，再以有关 title 的语义补浏览；复核可能相关的摘要，不按固定正则决定入选。跨类显示按 arXiv ID 去重；Cross 只补发现，Replacement 不作为首发。当前摘要的撤回、纠错及版本信号只作有界现行检查；拟入选证据落在当窗精确版本。另检查 8 月 28 日纽约时段与 8 月 29 日北京窗口的日期边界，不用任意提交时间替原榜。

| 入口 | 同义主题和补检 |
| --- | --- |
| cs.CL / cs.LG / cs.AI | 基础模型/Transformer/SSM/MoE，NTP/隐式几何、探针，偏好与蒸馏、tokenizer/continued pretraining，语言模型推理与评价；补看标题中不含 LLM 字样的表示、训练和排序工作。 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | LLM serving、SJF/rank、负载/并行、kernel/GPU、量化/容量、KV/上下文、设备能耗；补看一般编译和运行时标题是否实际支持模型路径。 |
| cs.CV / cs.RO | vision-language、视觉 token/位置、图像与长视频、diffusion distillation、ID 可分的视觉/控制接口；把领域检测、渲染、感知或纯任务数据与基础机制区分。 |
| cs.IR / cs.MA | RAG/retrieval、reranking、Agent 协作与执行，检索/预测分工、工具和运行时支撑；不扫一般推荐或通用博弈。 |

## 日期证据与当窗目录

| 入口 | 打开的原件、范围及停止点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml) 中北京 08-28～30 邻界；[API changelog](https://developers.openai.com/api/docs/changelog#august-2024) August 小节的 08-29 只见 Assistants File Search。区分 06-03 的旧配置入口和 08-29 的结果可见性/排序选项。Python SDK [1.43.0](https://github.com/openai/openai-python/releases/tag/v1.43.0) 原 release time `2024-08-29T18:00:39Z` 即次日 BJT，只补证字段而不作 API 首发时间；SDK 自身不另计。 |
| SRC-ANTHROPIC | [研究目录](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 与站内域名限定 `August 29, 2024`/邻日主题结果；仅有窗外相关稿，现站不是 2024 完整目录。 |
| SRC-GOOGLE-AI | [Google Research 2024-08 月档](https://research.google/blog/2024/08/)到底；[DeepMind News 第9页](https://deepmind.google/blog/page/9/)在 7—9 月交界与同窗主题定点检索；[Gemini rollout](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-august-2024/)可核 `published_time=2024-08-28T16:00:00+00:00`，即北京时间 08-29；内容是将既有 Gems / Imagen 3 推到产品，无新技术机制或对照证据，不列候选。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)入口及[历史 Blog 第10页](https://ai.meta.com/blog/?page=10)定点到 08-28～09-18；[Llama 采用披露](https://ai.meta.com/blog/llama-usage-doubled-may-through-july-2024/) 08-29 只给下载/合作方使用量，不是 Llama 3.1 再发布、亦不支持运行成本或机制。 |
| SRC-QWEN | [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 08-25～09-02 北京边界内命中一项，[作者 Qwen2-VL](https://qwenlm.github.io/blog/qwen2-vl/#model-architecture) 公开页为 08-29，Feed 原字段 `Thu, 29 Aug 2024 00:24:00 +0800`；只核首发原帖及明示发布范围，不从后来的技术报告倒填。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)和[作者 GitHub](https://github.com/deepseek-ai)定点早期 2024-08 时段；日期邻界与 arXiv 作者题名交叉，未发现同窗技术说明；项目组织页不是 2024 逐日目录。 |
| SRC-MOONSHOT | [Kimi 更新日志](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI GitHub](https://github.com/MoonshotAI) 与 `2024-08-29` 日期/长上下文/Agent 定点核；能查较新的版本及历史项目，不以现页证明历史零结果。 |
| SRC-TENCENT-HUNYUAN | 用户暂停。 |
| SRC-ZAI | 先查[官方研究全部](https://www.zhipuai.cn/zh/research)首屏到 `查看更多`；[官方发布说明](https://docs.z.ai/release-notes/new-released)只覆盖较新产品，定点回到[智谱原发布](https://www.zhipuai.cn/zh/news/69)与[作者版本库](https://github.com/zai-org/GLM-4/blob/main/README_20240605.md)。GLM-4-Plus 的合成数据、PPO、长短混配为高层做法，无配比、同条件消融或可归因新机制；收费/可用性和未上线演示不是研究贡献。后日官方整理不能替换 KDD 现场时刻；不冒充技术候选或零查得。 |
| SRC-BYTEDANCE-SEED | [官方论文页](https://seed.bytedance.com/en/public_papers)2024 年过滤所用 [data API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)：`page_token=0/20/40` 的英文 `sub_article_list` 计数 19/18/10，最后 `has_more=false`，合计 47 仍低于各页的 `total=52`；中文同位 0/0/0 未消差。官方 Blog 同过滤（article_type=2）`0/20` 计数 2/0，达到结束标记。可见的材料未列同窗独立机制稿，不拿后来的编目日当首发、不以服务端结束标记掩盖差额。 |
| SRC-BAIDU-ERNIE | [技术入口](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)及[千帆官方历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)只定点 2024-08 邻界及文心训练/部署；若现页不保留完整技术目录，不把缺档用作无遗漏断言。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[作者首代项目](https://github.com/XiaomiMiMo/MiMo)从 2025 年开始；指定 MiMo 源 2024-08 不适用，而非泛指小米无历史研究。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文技术 Blog](https://www.minimaxi.com/blog)、[作者项目](https://github.com/MiniMax-AI)和[Agent Tech Blog](https://agent.minimax.io/docs/techblog)作 2024-08 邻界/模型或长上下文关键词定点；后来的 Agent 入口不补造历史目录，临近 Video-01 按自身日期处理。 |
| SRC-TENSORRT-LLM | 实际触发。[v0.12.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.12.0)与[官方讨论](https://github.com/NVIDIA/TensorRT-LLM/discussions/2167)的 `relative-time datetime=2024-08-29T15:01:08Z`；+08:00 为 08-29 23:01:08。只展开作用于执行/模型兼容的变更。 |
| SRC-MLCOMMONS | 定点核榜期：[Inference v4.1 发布](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)的 `article:published_time=2024-08-28T14:56:00+00:00`、[Mixtral 8x7B 场景说明](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/) 08-28 14:54 UTC，均 08-28 BJT、非本窗；不抄其结果。 |
| 其余按需 | 核 [JAX changelog](https://docs.jax.dev/en/latest/changelog.html)相邻 0.4.31 / 0.4.32 为 07-29 / 09-11；[llama.cpp 发布目录](https://github.com/ggml-org/llama.cpp/releases)定点日期＋语义，常规 build 不独立触发，历史 API 查询 403 不写成“没有版本”；MLSys/USENIX 以正式批次日期控制，不重扫历史。用户暂停的 OpenReview 范围不经替代来源恢复。 |

## 代表性筛选边界

- `2408.15305` 是半导体显微场景适配，目标是领域指标，不证明量化 MoE 或多模态微调的一般有效性；`2408.15836` 科学文献浏览应用同样不进当前范围；不展开底层领域材料。
- `2408.15769` 对多模态评估作组织和分类，摘要没有同协议的新测量能改变对比较口径的判断；`2408.15650` 将既有预训练分布供给特定分类任务，未给能改变通用 LLM 训练或推理的机制；`2408.15710` 的负例采样/数据配方作用未从其数据组合中独立支持足强命题。
- `2408.15247` §3–5 的声明式编排、回放视图和可复用组件支持原型工具，但没有新的执行语义、可靠性条件或可比失效对照。实验性界面不等于生产 Agent 控制平面。
- `2408.15919` §3–4 是视觉检索子目标＋目标条件控制的特定可变形物体任务，场景成功率不隔离一个可迁移的新反馈状态或策略机制；`2408.15907` 将边端供能纳入仿真调度，未建立大模型服务的一般运行证据。
- `2408.15542` Kangaroo §III–V 的课程、数据和视频编码共同变化，原表主要跨型号对比，未把渐进帧数/分辨率隔离为新成立条件；`2408.15491` 在现有 query-conditioned 压缩上组合排序和生成，实验主要说明所用文档/判分的局部操作点，没有足以改写已有“相关性过滤需权衡压缩与证据损失”的边界；`2408.15533` 使用既有 LRP 特征完成特定的幻觉分类，未表明输入输出相关性提供足以独立替换原文支持诊断的证据。
- `2408.15778` 构造规则推理任务及验证和解题评分，未从新集合的层级分数识别可迁移的评价混杂；`2408.15950` 在所测游戏上把 VLM 用于低层动作并报分，未把观察编码、环境频率、提示/示范与策略失败解耦，不把少数游戏切片提升为世界模型/VLA 控制机制。
- 恶意规避、可能有实际滥用路径的条目只作范围/安全隔离，不提取策略、载荷、参数或可复现步骤。通用纠错 `2408.15302` 是 DDR4 现场失效调查的纠正，未找到针对现有 LLM 系统论点的依赖或本窗设计修正，不因“corrigendum”字样将普通硬件材料纳入。

## Replacement 的定点核验

Replacement 公告日为 08-29；下列版本由该 ID 的 [arXiv Submission history](https://arxiv.org/abs/2407.17678) 取与本榜匹配的提交记录和前版。原始 UTC 日期是提交时间，不能替换公告日。仅比较有具体修订/归因问题的目标部分，未把 214 项当作可执行清单。

| 精确版本 | 实际差额与处置 |
| --- | --- |
| [2407.17678v2](https://arxiv.org/pdf/2407.17678v2)（08-27 22:06:20 UTC） | 对 v1 新增 §5.1.1/5.1.2 / Fig.7 的局部窗口与共享 group 功能边界，纳入日报，实际整合 Ch22。 |
| [2404.07839v2](https://arxiv.org/pdf/2404.07839v2)（08-28 15:05:42 UTC） | 对 v1 加 9B 特性及独立 TPU 比较，不能把 2B 数字沿用；本次只计技术报告新增评价，不声称同日发出 9B 权重。 |
| [2402.02053v2](https://arxiv.org/pdf/2402.02053v2)（08-28 04:04:45 UTC） | 对 v1 加 Table 2 的模型与输入/输出成本分解、Fig.4 时间轨迹，保留较大人口非线性反侧；不是策略重新首发。 |
| [2302.11552v5](https://arxiv.org/pdf/2302.11552v5)、[2408.13893v2](https://arxiv.org/pdf/2408.13893v2) | 对前版定点看机制与结果。前者变更采样段落的指代与句式，不见新操作或实验；后者主要增加 TTS 相关工作和定位，未改变时长及音频生成核心。 |
| [2402.16696v3](https://arxiv.org/pdf/2402.16696v3)、[2408.08454v2](https://arxiv.org/pdf/2408.08454v2) | 正文比对为补代码入口，未显示改变实际机制、基准人口或兼容性；不把代码链接等同机制变更。 |
| [2407.02392v4](https://arxiv.org/pdf/2407.02392v4)、[2408.08872v2](https://arxiv.org/pdf/2408.08872v2)、[2408.14398v2](https://arxiv.org/pdf/2408.14398v2) | TokenPacker 补文字层面的数据阶段说明，BLIP-3 微调段重述公开数据组和一轮预算，pruning 精确前后版文本除版本标识一致；未产生独立机制或纠错。 |
| [2311.05348v4](https://arxiv.org/pdf/2311.05348v4)、[2406.10260v2](https://arxiv.org/pdf/2406.10260v2)、[2408.15045v2](https://arxiv.org/pdf/2408.15045v2) | u-LLaVA 增加泛 benchmark 表而未隔离新视觉融合或图/区域/像素消费条件；Flextron 的附录补充配置/参数细节，DocLayLLM 补布局输入显式写法及表述；没有原采用命题的实质反证或新设计。 |
| [2404.10155v2](https://arxiv.org/pdf/2404.10155v2)、[2408.14511v2](https://arxiv.org/pdf/2408.14511v2) | 前者比较 Tables IV–VI，已有 prompt 修订及 clone 诊断并非本版首个改变：克隆信号本身不能确证闭源训练集污染。后者相对 v1 的主要差异在附录证明索引和表述，未见改变主样本复杂度假设或结论。 |

21 件新稿用原榜 New 段核 ID/日期、打开当时 v1 正文，并轻查当前 abstract/comment 的撤回、纠错标记；未用后续修订数据充当 08-29 方法证据。其余按实际理由关闭或作为检索范围，不倒推出未读过的全部标题都是排除项。

## 独立复核路由

首批题摘及代表性排除已提交给独立复核者校准；最终候选、版本证据、限制及 Books 处置以日报 §3～4 为准，整日签收另记 §6。
