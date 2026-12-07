# 2024-03-22 Daily — 发现、公开归属与筛选原件

报告窗为北京时间 2024-03-21 完整自然日。核查于 2026-12-03 上午（UTC+08:00），只处理该窗与必要的同身份核验。

## 可重放的日公告与查询

- [官方 arXiv CS 当日公告存档原件](https://web.archive.org/web/20240321050236id_/https://arxiv.org/list/cs/new)，捕获号 `20240321050236`；原件 SHA-256 `c970b2e1aee1545d4a6038178a692ad548e0a24b27e051ca8c7f2be1aa1bc59b`。New 402、Cross 45、Replacement 275，共 722 个宽列表行（以公告中的 arXiv ID 去重后同为 722，不是 722 个范围内候选或 722 篇新论文）。原件中三段均到页尾；捕获时刻不是公告时刻。不用 Catchup。
- 在该官方公告按题名、归类和元数据做本地有界搜索。四个主入口 `cs.CL/LG/AI/DC` 切片：语言模型架构与 tokenization、Transformer/SSM 与长序列、LoRA/PEFT 与表示/优化、基座剪枝与量化、检测/拒答/偏好/RM、encoder-decoder 共计算、推理输入路径、状态/通信/调度、模型控制的 agent 与工具。补检 `cs.CV/RO` 的视语融合、视频/生成模型、可执行世界状态与学习控制；`cs.AR/PL/OS/PF` 的模型 kernel、编译、硬件及 serving/runtime；`cs.IR/MA` 的向量/晚交互检索与协作状态。关键词例：`foundation|language model|LLM|token|Transformer|Mamba|diffusion|autoregress|LoRA|parallel|throughput|kernel|GPU|retriev|spars|instruct|prompt|robot|world model|pretrain|distill|benchmark`，再按任务标签和同义描述查读标题，不能以关键词自动准入。
- 核对疑似同身份作者发布、项目页与公开实验；逐个读入选/边缘样本完整官方题摘，全文只对已准入或决定性事实不明者读相关章节。Replacement 只查影响结论的版本/安全/纠错信号；旧稿复用/不重复计分。其他官方搜索按机构域名、03-20 至 03-22 原始标签或 2024-03 与项目名定点恢复；搜索线索不代替正文或日目录。每周全站未扫，腾讯混元暂停未触碰，OpenReview FDruZlKWUb 未打开。

## 每日来源实际入口与停止位置

| ID | 实际查读与可复查的边界 |
| --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)及 [RSS](https://openai.com/news/rss.xml) 到现有页/档底；`?page=6` 仍为较近索引，RSS 日期写到 2025 后半。站内公开域名定点检索 2024-03-20～22，恢复 [03-29 Voice Engine](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/) 等窗外官方见证，不能据此宣布完整 03-21 目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News/alignment](https://www.anthropic.com/news?subjects=alignment)当前可见列表停在较近时期。依窗界定点查看 [Claude 3 发布](https://www.anthropic.com/news/claude-3-family)（03-04）和 [system cards](https://www.anthropic.com/system-cards)；现有索引不足以重建窗日。 |
| SRC-GOOGLE-AI | [DeepMind Blog p8](https://deepmind.google/blog/?page=8)/[p9](https://deepmind.google/blog/?page=9) p9 到 2024-01，Google Research [03 月归档](https://research.google/blog/2024/03/)页内 03-20 与 03-28 跨窗；按官方域名补检到 [78150](https://deepmind.google/research/publications/78150/)，与公告 New 2403.13793v1 合并，仅治理证据。 |
| SRC-META-AI | [Blog p8](https://ai.meta.com/blog/?page=8) 含 SceneScript 与 03 月邻近条目，定点读 [Meta 技术博客](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/) 和 [Research 条目](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/)；原标签 03-20，官方途径已发表同机制和主要结果。 |
| SRC-QWEN | [第 8 页](https://qwenlm.github.io/blog/page/8/)显示 2024-02-04、03-28 穿过窗口，正文目录到当页结束；未见窗内模型/架构发布。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)与 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL) README 的 release 段；技术模型和 demo 条目 03-11/13/14，窗口外。组织 API 返回速率限制，不能倒推目录为空。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 可见历史页尾 2024-05-29，相关长上下文发布按日定点补检；[组织](https://github.com/MoonshotAI) REST 限流。没有可判 03-21 的完整原始时序。 |
| SRC-TENCENT-HUNYUAN | 委托范围明确暂停，未访问、未恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前动态目录和 [历史发行说明入口](https://docs.z.ai/release-notes/new-released)；在窗口下按日期/GLM 机制定点搜索，当前可见页不能回溯到约定切片。 |
| SRC-BYTEDANCE-SEED | [Paper](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research)及项目主页；复算官方分类历史 API 残余：type 1 offsets 0/20/40 返回 19/18/10，合计 47，显示 total 52，最后 has_more=false；type 2 offsets 0/20/40 返回 2/0/0，显示 total 31，offset 20 已关闭。type 1 返回项跨 2024-01-18～12-19，最近窗邻 `Magic-Me` 与 `Magic-Boost`；缺失行日期未知。type 2 仅返回 2024-10 与 12 月。使用真实原始返回项的日期与关联 arXiv，不赋予全口径日覆盖。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[官方 ERNIE 代码库](https://github.com/PaddlePaddle/ERNIE) 技术归属/定日期补检，博客当前可见版 2026，代码库现版是 ERNIE 4.5/ERNIEKit，REST 限流。 |
| SRC-XIAOMI-MIMO | [MiMo 官站](https://mimo.xiaomi.com/)和 [首代官方 repo](https://github.com/XiaomiMiMo/MiMo)；首代技术公开在 2025 年，目标窗不适用。 |
| SRC-MINIMAX | [EN](https://www.minimax.io/blog)、[ZH](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与 [组织](https://github.com/MiniMax-AI)。公开的中英文当前首页分别见早至 2025-10/2025-01 条目，技术博客、组织当前页均未提供 2024-03-21 可用日历史序列。 |
| SRC-ARXIV | CS 官方三段清单见上一节，读完约定主题切片及有界题名查漏，非按整个 CS/所有相邻类别逐项读摘要。窗外与受限项不支持零命中。 |

## 原件身份与代表性排除

- **RewardBench 2403.13787**：arXiv New 是 03-21；[Ai2 技术发布](https://allenai.org/blog/rewardbench-the-first-benchmark-leaderboard-for-reward-models-used-in-rlhf-1d4d7d04a90b)写作 March 20（未见带时区时钟）。[作者发布视频](https://www.youtube.com/watch?v=CAaHAfCqrBA) HTML `datePublished=2024-03-20T09:28:17-07:00` 是北京时间 03-21 00:28:17；[作者正式公告文章](https://www.interconnects.ai/p/evaluations-trust-performance-and-price) HTML `datePublished=2024-03-20T18:39:56+00:00` 是北京时间 03-21 02:39:56。HF 仓库创建日期只说明容器已创建，不用来证明内容首次开放。论文和已证作者同时窗的评估发布为一个家族。
- **SceneScript 2403.13064**：[Meta 03-20 官方正文](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/)与 Research 同家族已在前日归属处理。晚一公告的 v1 细化语法/量化和无置信分数时的 F1 指标边界，但没有证据这是独立机制更新或新版本；官方原文已说明端到端视觉解码、结构命令、模拟训练和真机验证。记同份研究的公告，不再列候选、不搬日。
- **MergeKit 2403.13257**：定点核 v1 §3.2/3.4/4，resource-aware tensor 依赖计划有实际系统含义，但旧版 [PyPI 0.0.2.1 元数据](https://pypi.org/pypi/mergekit/0.0.2.1/json)显示 2023-10-06 上传，[精确源码包](https://files.pythonhosted.org/packages/7a/1f/71caf9c4f1e5efb21b09304b66d5f4dbfb3a35f2a9a86c6baf0d9648f25c/mergekit-0.0.2.1.tar.gz)中 `mergekit/graph.py` L17–26 和 L101 起已是计算 DAG 的 lazy tensor-loading/执行；[2024-03-17 原仓库 README](https://raw.githubusercontent.com/arcee-ai/mergekit/9c691527f7192b5a2fc388555bfd3105e0898480/README.md)亦披露 out-of-core/lazy-unpickle。论文任务分数对照并未独立核新 memory 层、归因/性能或改变可采用条件；不把旧已披露设计据本次论文出版当新增。
- **没有足够新机制/边界**：2403.13372 LlamaFactory 读 v1 §3–4 后明确主要贡献是 adapter 注册表、对齐数据 schema、训练方法与操作界面集成，已有工作流规格，未发现本次改写训练执行或模型兼容边界的证据；2403.13358 GeRM 读 §IV–V，标准 VLA+MoE+offline RL 组合，作者说明 active parameters 不测硬件利用、路由/驻留或同条件实时控制，局部任务分数不足以归当窗新增设计选择；2403.13805 RAR 为 CLIP 检索后 MLLM rerank 的受限视觉识别组合，题摘要无独立索引机制或漏检边界增量；2403.13491 ANN 距离比较器虽是同底索引基准，但未定位到本项目的 RAG/晚交互设计问题；2403.13438 渲染 plausible future 不是可干预状态，题摘要无可验证转移边界；2403.13259 在 HumanEval 上更换采样/提示度量，未见新的正确性–多样性约束或机制；2403.13771 自由解释标签定性评分，不据拟人标签替换可干预或因果证据。
- **主线外**：2403.13089 医疗摘要应用 prompt-tuning；2403.13002 既有 LLM 进入 TRIZ 领域流程；2403.13597 用 LLM 做数据库优化器的独立领域应用；2403.13244 AI for Science 暂缓，未摘录方法或生物双用信息。
- **安全分隔与防御类排除**：2403.13355、2403.13507、2403.13502 以攻击/可操作攻击路径为核心，不作为候选，不转述实现、复现或规避方法。2403.13309 完整题摘为对通用 OWASP 矩阵按参与者/场景重分类，未见独有且可证的设计选择。2403.13193 标准 patch 能力评估未显示可分隔的新防御机制；不纳入真实漏洞细节。2403.13031 将不同训练、保护和判别做法合为 guardrail，原题摘未分离出能独立支撑长期选择的防御证据；不引用攻击部分。2403.13793 只采可分隔的评估/治理限制，2403.13027 只采水印质量—可检测性边界，不采攻击/规避材料。

## 定点修订信号

- [BooookScore v3](https://arxiv.org/abs/2310.00785v3)、[Transformer CoT v4](https://arxiv.org/abs/2310.07923v4)、[AutoMix v3](https://arxiv.org/abs/2310.12963v3)：同日 Replacement。分别只对照 v2/v3/v2 的相关证据位，找到真正改变适用边界的新增对照、构造假设或比较基线，进入报告 §3–4。不以 camera-ready 或后续会议名称直接准入。
- [EDM2 v2](https://arxiv.org/abs/2312.02696v2)：同日 Replacement 本身的版本页未披露设计变更，不重新审论文；[作者 NVIDIA 公告](https://developer.nvidia.com/blog/?p=79917) 的页面元数据 `datePublished=2024-03-21T13:00:00+00:00` 为北京时间 03-21 21:00，发布正文链接实现。仓库 [初始提交](https://github.com/NVlabs/edm2/commit/d8299d3c6a037da7e97a3feb013c679d4cde07ba) 显示 03-18 09:20:56 UTC+02，commit 时间不证明该时已公开；本窗采用首次核实到的官方实现/权重公告与该版保存协议，不宣称在此之前从未开放或重记旧论文结论。
- [Prodigy v4](https://arxiv.org/abs/2306.06101v4)、[Mamba-ND v4](https://arxiv.org/abs/2402.05892v4) 精确事件页与当窗摘要无机制纠错、撤回或边界重写信号；[Calibrated Language Models Must Hallucinate v3](https://arxiv.org/abs/2311.14648v3)、[Weight-Inherited Distillation v2](https://arxiv.org/abs/2305.09098v2)、[PaD v2](https://arxiv.org/abs/2305.13888v2) 只见正式论文/会议信号，不能把出版当本窗新机制。[MELT v2](https://arxiv.org/abs/2403.12844v2) 为当日 Replacement 的等尺寸更新，精确页只标 Under review，无足以重开同家族工作负载、测量、限制或正确性的具体变化。此处不是逐版本 diff 或所有 Replacement 全审。
