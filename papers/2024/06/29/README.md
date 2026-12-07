# Daily Research — 2024-06-29

**规范：** V3
**窗口：** 2024-06-28 ～ 2024-06-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:43:02+08:00

## 1. 结论

Friday 原榜三栏 365 New、56 Cross、249 Replacement，共 670 个唯一身份。入围 105 个材料家族，完成 29 个深入审阅、75 个标准审阅，关闭 1 个版本判断。其中首次 New 82、首次 Cross 3、重要替换 13、旧家族后到证据 3、工程 4。已在 Ch7 加入可复查的 Kaplan–Chinchilla 对照条件，在 Ch11 加入 T-Free 的稀疏映射与字典消费；Ch35、Ch56 已涵盖跨拓扑映射与模型阈值/成本，留下此日的受测范围。重要工程证据是 GLM-4 的 OpenVINO IR 工件、Meta 压测输入语义和百度 SDK 的服务版本字段与统计分母。均为静态审阅，未做运行或性能复现。整日报告已独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 原档](https://web.archive.org/web/20240627185105id_/https://openai.com/research/)与两个前档、[RSS](https://openai.com/news/rss.xml)、API 日历及 1.35.6→1.35.7 实际文件。 | 受阻 | 新版非 metadata 的内容仅版本常量变动。检过原档已可见条目，较晚末段完整日级 Research 未恢复。 |
| SRC-ANTHROPIC | [当窗 News](https://web.archive.org/web/20240628002042id_/https://www.anthropic.com/news)与 [07-01 后控](https://web.archive.org/web/20240701032547id_/https://www.anthropic.com/news)、Research、API changelog 和 PyPI。 | 受阻 | 目录两次可读的最近发布时间一致，无本窗 wheel；旧完整 Research 日级书目未恢复。 |
| SRC-GOOGLE-AI | [Google Research 六月](https://research.google/blog/2024/06/)到页末、DeepMind 论文 p4/博客 p8–10、Gemini/Vertex 日期记录，Random Features N109 依原榜。 | 受阻 | Gemma 2 官方 JSON-LD 落前一北京日。Hex-LLM 名义 06-28 的周边及后文已核，实际日界待有原始记录。同期完整 Research 日级书目未获。 |
| SRC-META-AI | [Meta FAIR](https://ai.meta.com/research/)、[Blog 原前档](https://web.archive.org/web/20240625060153id_/https://ai.meta.com/blog/)、[工程月档](https://engineering.fb.com/2024/06/)、Llama3/Cookbook 主线前后以及 [#577](https://github.com/meta-llama/llama-cookbook/pull/577)、[#576](https://github.com/meta-llama/llama-cookbook/pull/576) 实物与原公开时钟。 | 受阻 | 两 PR 原事件和初次可见内容已判断，FAIR 同期完整研究日切片未回。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/)与相邻 p8、Qwen main 和 Qwen-VL master 与历史日窗口，Step-DPO 的第三方项目与 Qwen 基模型分责。 | 已检查 | 限可读发布夹段与具名分支，无确定窗内独立项目公告。 |
| SRC-DEEPSEEK | [官方中英文更新](https://api-docs.deepseek.com/zh-cn/updates/)、作者主页、V2/Coder-V2/LLM 限日主线以及 V2 Chat 工件。 | 受阻 | 当日 0628 服务切换与 July 18 HF 后到对象分责。缺当时组织级目录和匹配服务/评估配置。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)与[版本总表](https://platform.kimi.com/blog/posts/changelog)、Context Caching 作者文原日期和 Moonshot Cookbook master 有限页。 | 受阻 | 具体作者页面给 06-19/26，后维护总表聚合在 06-28，不能作一次新机制；07-01 公测留其日。旧完整历史目录/第一期 API 实际日级开放记录未获。 |
| SRC-TENCENT-HUNYUAN | 按用户决定停止整来源及已识别同身份。 | 受阻 | 未访问；在用户明确恢复部分或提供获准原件后定点重开。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、发布说明和 GLM4/CogVideo/CogVLM2/ChatGLM3 等具名分支到日界。 | 受阻 | 官方公共主线 OpenVINO 39701347644 与 d8828b 可验证。研究目录的目标日完整切片仍缺。 |
| SRC-BYTEDANCE-SEED | [2024 论文](https://seed.bytedance.com/en/public_papers)、[研究](https://seed.bytedance.com/en/research)及机构原 API 论文 19/18/10 返末页，技术页 2/0。 | 受阻 | 总数 52/31，仅回 47/2；缺余 5/29 和当日完整档。公开论文按作者与原榜身份另判。 |
| SRC-BAIDU-ERNIE | [历史 API 6 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)与文心 Blog/ERNIE 具名分支，[qianfan 0.3.18](https://pypi.org/pypi/qianfan/0.3.18/json)及 erniebot。 | 受阻 | 模型服务 ID 和压测统计的 Python 工件已闭；旧整日研究切片未给。 |
| SRC-XIAOMI-MIMO | [作者站](https://mimo.xiaomi.com/)及[初代研究](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 公开研究始于 2025 年，本窗口尚无该来源。 |
| SRC-MINIMAX | [新闻英文 p9](https://www.minimax.io/api/news?page=9&locale=en)、[中文 p9](https://www.minimax.io/api/news?page=9&locale=zh)与各 p8/p10；技术博客、Agent 入口及作者仓目录。 | 受阻 | p9 各到 5 条终止，p10 空；当前最早中/英文日均晚于本窗，旧技术日夹层未恢复。 |
| SRC-ARXIV | [Friday 首份原榜](https://web.archive.org/web/20240628014604id_/https://arxiv.org/list/cs/new)及[末份](https://web.archive.org/web/20240628153237id_/https://arxiv.org/list/cs/new)，四份前临界榜，DOI 与 OAI。 | 已检查 | 365 New/56 Cross/249 Replacement 去重共 670；DataCite 862 中 420 配对，C366 的首 DOI 在早日；OAI UTC 383 条不是另一份公告。 |
| SRC-OPENREVIEW | 只为 N258 可能的较早同题 workshop 原入口作一次精准检查。 | 受阻 | 公开论坛直接到 ChallengeRequired，按原访问边界停止并终态隔离该会场的日期，单日 arXiv 原榜和正文已证。 |
| 表外：[Lumina-T2X](https://github.com/Alpha-VLLM/Lumina-T2X) | 只核 N40 首次工件作者日期、现 README 的历史链接、05-29 设置与 06-28 本文。 | 受阻 | 基于 06-10 同期 blob 原页恢复其固定 Git 对象 PDF，已核同一 2K Figure 9 和采样机制，本日同家族正文不重复。 |
| 表外：[LiveBench](https://github.com/LiveBench/LiveBench/blob/main/docs/DATASHEET.md) | 本次 N331 具名触发，作者数据 sheet、原 suite 版本时钟与正式 v1。 | 已检查 | 早 suite 角色与本期逐题模型裁判反证分开。未访问其他会场或相关任务操作。 |

[来源证据和实际停点](../_sources/daily-20240629/SOURCE_EVIDENCE.md)，[原榜位置和精确版本](../_sources/daily-20240629/PAPER_NOTES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VideoQA-SC: Adaptive Semantic Communication for Video Question Answering（视频语义链路按问答与信道预算压缩）](https://arxiv.org/html/2406.18538v1) | 2024-06-28 | 视频语义链路按问答与信道预算压缩，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TexPainter: Generative Mesh Texturing with Multi-view Consistency（跨视图颜色融合反导多视角 latent）](https://arxiv.org/html/2406.18539v1) | 2024-06-28 | 跨视图颜色融合反导多视角 latent，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pre-Trained Vision-Language Models as Partial Annotators（视觉标注保留候选标签而非一次定类）](https://arxiv.org/html/2406.18550v1) | 2024-06-28 | 视觉标注保留候选标签而非一次定类，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SelMatch: Effectively Scaling Up Dataset Distillation via Selection-Based Initialization and Partial Updates by Trajectory Matching（大蒸馏预算保留难样本覆盖）](https://arxiv.org/html/2406.18561v1) | 2024-06-28 | 大蒸馏预算保留难样本覆盖，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Views Can Be Deceiving: Improved SSL Through Feature Space Augmentation（SSL 后层表征变换与重采样反例）](https://arxiv.org/html/2406.18562v1) | 2024-06-28 | SSL 后层表征变换与重采样反例，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Memorized Images in Diffusion Models share a Subspace that can be Located and Deleted（扩散模型权重定点修改的正常回归）](https://arxiv.org/html/2406.18566v1) | 2024-06-28 | 扩散模型权重定点修改的正常回归，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Shedding Light on Large Generative Networks: Estimating Epistemic Uncertainty in Diffusion Models（共享扩散权重的有限集成不确定性）](https://arxiv.org/html/2406.18580v1) | 2024-06-28 | 共享扩散权重的有限集成不确定性，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Nomic Embed Vision: Expanding the Latent Space（冻结文本塔下视觉初始化与 DataComp 分项材料）](https://arxiv.org/html/2406.18587v1) | 2024-06-28 | 冻结文本塔下视觉初始化与 DataComp 分项材料，已有家族重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Varying Manifolds in Diffusion: From Time-varying Geometries to Visual Saliency（用局部生成速率作为扩散编辑信号）](https://arxiv.org/html/2406.18588v1) | 2024-06-28 | 用局部生成速率作为扩散编辑信号，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Improving Execution Concurrency in Partial-Order Plans via Block-Substitution（偏序计划以约束判并发并可替换动作块）](https://arxiv.org/html/2406.18615v1) | 2024-06-28 | 偏序计划以约束判并发并可替换动作块，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Large Language Model Aided Program Refinement（先规格分解再检查普通程序候选）](https://arxiv.org/html/2406.18616v1) | 2024-06-28 | 先规格分解再检查普通程序候选，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AssertionBench: A Benchmark to Evaluate Large-Language Models for Assertion Generation（硬件断言实验分离语法、覆盖与证明结果）](https://arxiv.org/html/2406.18627v1) | 2024-06-28 | 硬件断言实验分离语法、覆盖与证明结果，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs（同正确前缀下对比推理步骤）](https://arxiv.org/html/2406.18629v1) | 2024-06-28 | 同正确前缀下对比推理步骤，3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Improving Hyperparameter Optimization with Checkpointed Model Weights（把 checkpoint 权重编码为超参搜索代理的观测）](https://arxiv.org/html/2406.18630v1) | 2024-06-28 | 把 checkpoint 权重编码为超参搜索代理的观测，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Evaluating Copyright Takedown Methods for Language Models（请求删除内容后的正常能力与有效性分开评估）](https://arxiv.org/html/2406.18664v1) | 2024-06-28 | 请求删除内容后的正常能力与有效性分开评估，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RouteLLM: Learning to Route LLMs with Preference Data（用人类偏好概率设强弱路由阈值）](https://arxiv.org/html/2406.18665v1) | 2024-06-28 | 用人类偏好概率设强弱路由阈值，3 + 3 + 2 = 8 | 深入完成 | 已有覆盖 `INFER-SCHEDULING` [Ch56 模型集合的制备与选择时点](../../../../books/part-05-inference-system/56-inference-scheduling.md#模型集合的制备与选择时点) |
| [Understand What LLM Needs: Dual Preference Alignment for Retrieval-Augmented Generation（分别对齐重排器和回答模型的知识偏好）](https://arxiv.org/html/2406.18676v1) | 2024-06-28 | 分别对齐重排器和回答模型的知识偏好，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Few-shot Personalization of LLMs with Mis-aligned Responses（用不匹配回复细化个性化提示）](https://arxiv.org/html/2406.18678v1) | 2024-06-28 | 用不匹配回复细化个性化提示，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Multilingual Alignment Prism: Aligning Global and Local Preferences to Reduce Harm（多语对齐拆分共享风险与本地判分）](https://arxiv.org/html/2406.18682v1) | 2024-06-28 | 多语对齐拆分共享风险与本地判分，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning to Correct for QA Reasoning with Black-box LLMs（配对错解/正确解训练外部黑盒修正器）](https://arxiv.org/html/2406.18695v1) | 2024-06-28 | 配对错解/正确解训练外部黑盒修正器，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learn it or Leave it: Module Composition and Pruning for Continual Learning（按任务表示组合并剪弃 PEFT 模块）](https://arxiv.org/html/2406.18708v1) | 2024-06-28 | 按任务表示组合并剪弃 PEFT 模块，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Re-Ranking Step by Step: Investigating Pre-Filtering for Re-Ranking with Large Language Models（重排前阈筛减小候选并单列召回风险）](https://arxiv.org/html/2406.18740v1) | 2024-06-28 | 重排前阈筛减小候选并单列召回风险，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [3D Feature Distillation with Object-Centric Priors（先按对象融合多视图老师再蒸单视角）](https://arxiv.org/html/2406.18742v1) | 2024-06-28 | 先按对象融合多视图老师再蒸单视角，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lifelong Robot Library Learning: Bootstrapping Composable and Generalizable Skills for Embodied Control with Language Models（日积累经验抽象成可组合操控技能）](https://arxiv.org/html/2406.18746v1) | 2024-06-28 | 日积累经验抽象成可组合操控技能，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Stem-Agnostic Single-Decoder System for Music Source Separation Beyond Four Stems（音轨类别转为同一解码器的查询条件）](https://arxiv.org/html/2406.18747v1) | 2024-06-28 | 音轨类别转为同一解码器的查询条件，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Aligning Model Properties via Conformal Risk Control（把属性近似变为 conformal 区间目标）](https://arxiv.org/html/2406.18777v1) | 2024-06-28 | 把属性近似变为 conformal 区间目标，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unified Uncertainties: Combining Input, Data and Model Uncertainty into a Single Formulation（分离输入扰动和模型不确定性传播）](https://arxiv.org/html/2406.18787v1) | 2024-06-28 | 分离输入扰动和模型不确定性传播，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MUMU: Bootstrapping Multimodal Image Generation from Text-to-Image Data（将原照片条件直送 SDXL 与文本描述中介对读）](https://arxiv.org/html/2406.18790v1) | 2024-06-28 | 将原照片条件直送 SDXL 与文本描述中介对读，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Infinite Width Models That Work: Why Feature Learning Doesn't Matter as Much as You Think（受控任务中把特征学习收益与固定核容量分开）](https://arxiv.org/html/2406.18800v1) | 2024-06-28 | 受控任务中把特征学习收益与固定核容量分开，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [All Random Features Representations are Equivalent（同分布时最优重要采样的方差不随随机特征表示改变）](https://arxiv.org/html/2406.18802v1) | 2024-06-28 | 同分布时最优重要采样的方差不随随机特征表示改变，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Universal Checkpointing: Efficient and Flexible Checkpointing for Large Scale Distributed Training（跨拓扑 checkpoint 转换的参数规则与恢复前沿）](https://arxiv.org/html/2406.18820v1) | 2024-06-28 | 跨拓扑 checkpoint 转换的参数规则与恢复前沿，已有家族重要修订，不重复评分 | 深入完成 | 已有覆盖 `TRAIN-CHECKPOINT` [Ch35 Resharding](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) |
| [OutlierTune: Efficient Channel-Wise Quantization for Large Language Models（按激活通道量化时提前吸收反量化）](https://arxiv.org/html/2406.18832v1) | 2024-06-28 | 按激活通道量化时提前吸收反量化，3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Learning Retrieval Augmentation for Personalized Dialogue Generation（个性化对话先取关联历史再任务训练）](https://arxiv.org/html/2406.18847v1) | 2024-06-28 | 个性化对话先取关联历史再任务训练，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Decoding-Time Language Model Alignment with Multiple Objectives（同一解码步消耗多个目标专调模型的分数）](https://arxiv.org/html/2406.18853v1) | 2024-06-28 | 同一解码步消耗多个目标专调模型的分数，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Streaming Decoder-Only Automatic Speech Recognition with Discrete Speech Units: A Pilot Study（识别器在右侧音频分块下提前开始输出）](https://arxiv.org/html/2406.18862v1) | 2024-06-28 | 识别器在右侧音频分块下提前开始输出，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficacy of Language Model Self-Play in Non-Zero-Sum Games（非零和自博弈与人类行为验收分开）](https://arxiv.org/html/2406.18872v1) | 2024-06-28 | 非零和自博弈与人类行为验收分开，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SSP: Self-Supervised Prompting for Cross-Lingual Transfer to Low-Resource Languages using Large Language Models（以目标语自标例替换外语上下文示范）](https://arxiv.org/html/2406.18880v1) | 2024-06-28 | 以目标语自标例替换外语上下文示范，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AlignIT: Enhancing Prompt Alignment in Customization of Text-to-Image Models（替换条件分支避免主体微调吃掉新文本属性）](https://arxiv.org/html/2406.18893v1) | 2024-06-28 | 替换条件分支避免主体微调吃掉新文本属性，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Sonnet or Not, Bot? Poetry Evaluation for Large Models and Datasets（诗体识别分开形式、文化知识与预训暴露）](https://arxiv.org/html/2406.18906v1) | 2024-06-28 | 诗体识别分开形式、文化知识与预训暴露，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Factor-Conditioned Speaking-Style Captioning（把说话风格标签设为条件生成控制量）](https://arxiv.org/html/2406.18910v1) | 2024-06-28 | 把说话风格标签设为条件生成控制量，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TrustUQA: A Trustful Framework for Unified Structured Data Question Answering（统一结构检索先规范关系再执行查询）](https://arxiv.org/html/2406.18916v1) | 2024-06-28 | 统一结构检索先规范关系再执行查询，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Time Matters: Scaling Laws for Any Budget（墙钟预算的最优配置受训练吞吐模型约束）](https://arxiv.org/html/2406.18922v1) | 2024-06-28 | 墙钟预算的最优配置受训练吞吐模型约束，2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Selective Vision is the Challenge for Visual Reasoning: A Benchmark for Visual Argument Understanding（视觉论证先定位前提再解释结论）](https://arxiv.org/html/2406.18925v1) | 2024-06-28 | 视觉论证先定位前提再解释结论，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Surprisingly Simple yet Effective Multi-Query Rewriting Method for Conversational Passage Retrieval（单轮话语可重写多个检索问题再汇合）](https://arxiv.org/html/2406.18960v1) | 2024-06-28 | 单轮话语可重写多个检索问题再汇合，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UniGen: A Unified Framework for Textual Dataset Generation Using Large Language Models（合成训练集生成保独立多样性诊断）](https://arxiv.org/html/2406.18966v1) | 2024-06-28 | 合成训练集生成保独立多样性诊断，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RoboUniView: Visual-Language Model with Unified View Representation for Robotic Manipulaiton（共享三维坐标表征连接多视图与普通动作）](https://arxiv.org/html/2406.18977v1) | 2024-06-28 | 共享三维坐标表征连接多视图与普通动作，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Semi-supervised Concept Bottleneck Models（概念瓶颈兼用少标概念与未标样本）](https://arxiv.org/html/2406.18992v1) | 2024-06-28 | 概念瓶颈兼用少标概念与未标样本，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VideoMambaPro: A Leap Forward for Mamba in Video Understanding（双向扫描同时保时间特征重用与位置次序）](https://arxiv.org/html/2406.19006v1) | 2024-06-28 | 双向扫描同时保时间特征重用与位置次序，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Improving Weak-to-Strong Generalization with Reliability-Aware Alignment（弱送强训练把标签可靠性作为变量）](https://arxiv.org/html/2406.19032v1) | 2024-06-28 | 弱送强训练把标签可靠性作为变量，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Accuracy on the wrong line: On the pitfalls of noisy data for out-of-distribution generalisation（加标签噪声可重排 ID 和 OOD 准确率联系）](https://arxiv.org/html/2406.19049v1) | 2024-06-28 | 加标签噪声可重排 ID 和 OOD 准确率联系，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FedMap: Iterative Magnitude-Based Pruning for Communication-Efficient Federated Learning（联邦逐步剪枝保客户端共同掩码）](https://arxiv.org/html/2406.19050v1) | 2024-06-28 | 联邦逐步剪枝保客户端共同掩码，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AMBROSIA: A Benchmark for Parsing Ambiguous Questions into Database Queries（歧义自然语言到 SQL 要覆盖多种合法解释）](https://arxiv.org/html/2406.19073v1) | 2024-06-28 | 歧义自然语言到 SQL 要覆盖多种合法解释，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DocKylin: A Large Multimodal Model for Visual Document Understanding with Efficient Visual Slimming（文档视觉按区域去冗余再统一读出）](https://arxiv.org/html/2406.19101v1) | 2024-06-28 | 文档视觉按区域去冗余再统一读出，2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [A Teacher Is Worth A Million Instructions（把通用教师指令蒸馏与域内后续对齐分开）](https://arxiv.org/html/2406.19112v1) | 2024-06-28 | 把通用教师指令蒸馏与域内后续对齐分开，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CELLO: Causal Evaluation of Large Vision-Language Models（视觉因果基准把图结构和群体时序分开）](https://arxiv.org/html/2406.19131v1) | 2024-06-28 | 视觉因果基准把图结构和群体时序分开，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Resolving Discrepancies in Compute-Optimal Scaling of Language Models（输出头 FLOPs、warmup 与超参改变最优分配估计）](https://arxiv.org/html/2406.19146v1) | 2024-06-28 | 输出头 FLOPs、warmup 与超参改变最优分配估计，3 + 3 + 3 = 9 | 深入完成 | 整合 `WORLDVIEW-SCALING-LAW` [Ch7 Kaplan 与 Chinchilla](../../../../books/part-01-worldview/07-scaling-law.md#kaplan-与-chinchilla-的结论为什么不同) |
| [RAVEN: Multitask Retrieval Augmented Vision-Language Learning（按视觉任务把近邻图文外部记忆交给解码器）](https://arxiv.org/html/2406.19150v1) | 2024-06-28 | 按视觉任务把近邻图文外部记忆交给解码器，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Illusion of Competence: Evaluating the Effect of Explanations on Users' Mental Models of Visual Question Answering Systems（流畅解释会改变对模型能力的过度预期）](https://arxiv.org/html/2406.19170v1) | 2024-06-28 | 流畅解释会改变对模型能力的过度预期，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Contrastive Policy Gradient: Aligning LLMs on sequence-level scores in a supervised-friendly fashion（用对比形式保序列级分数及离线训练约束）](https://arxiv.org/html/2406.19185v1) | 2024-06-28 | 用对比形式保序列级分数及离线训练约束，3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Averaging log-likelihoods in direct alignment（对齐目标显式拆除 log likelihood 的长度权重）](https://arxiv.org/html/2406.19188v1) | 2024-06-28 | 对齐目标显式拆除 log likelihood 的长度权重，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SeaKR: Self-aware Knowledge Retrieval for Adaptive Retrieval Augmented Generation（用生成分支内部状态评估何时检索）](https://arxiv.org/html/2406.19215v1) | 2024-06-28 | 用生成分支内部状态评估何时检索，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [T-FREE: Tokenizer-Free Generative LLMs via Sparse Representations for Memory-Efficient Embeddings（固定文字切分后以稀疏三元组签名耦合输入与输出）](https://arxiv.org/html/2406.19223v1) | 2024-06-28 | 固定文字切分后以稀疏三元组签名耦合输入与输出，3 + 3 + 2 = 8 | 深入完成 | 整合 `MODEL-TOKENIZER` [Ch11 Vocabulary Adaptation](../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) |
| [Aligning Teacher with Student Preferences for Tailored Training Data Generation（老师样本先由学生能力约束再做指令数据）](https://arxiv.org/html/2406.19227v1) | 2024-06-28 | 老师样本先由学生能力约束再做指令数据，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Tools Fail: Detecting Silent Errors in Faulty Tools（正常输入有效也需核验工具输出是否沉默失真）](https://arxiv.org/html/2406.19228v1) | 2024-06-28 | 正常输入有效也需核验工具输出是否沉默失真，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FlowVQA: Mapping Multimodal Logic in Visual Question Answering with Flowcharts（流程图问答区分定位节点与跨分支读图）](https://arxiv.org/html/2406.19237v1) | 2024-06-28 | 流程图问答区分定位节点与跨分支读图，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AutoRAG-HP: Automatic Online Hyper-Parameter Tuning for Retrieval-Augmented Generation（RAG 同配置评估以分层 bandit 节省试验次数）](https://arxiv.org/html/2406.19251v1) | 2024-06-28 | RAG 同配置评估以分层 bandit 节省试验次数，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Read Anywhere Pointed: Layout-aware GUI Screen Reading with Tree-of-Lens Grounding（视觉屏幕读出先按点位树保层级语境）](https://arxiv.org/html/2406.19263v1) | 2024-06-28 | 视觉屏幕读出先按点位树保层级语境，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Stochastic Concept Bottleneck Models（概念瓶颈读出保条件协方差）](https://arxiv.org/html/2406.19272v1) | 2024-06-28 | 概念瓶颈读出保条件协方差，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VERISCORE: Evaluating the factuality of verifiable claims in long-form text generation（长文先筛可核主张再找对应证据）](https://arxiv.org/html/2406.19276v1) | 2024-06-28 | 长文先筛可核主张再找对应证据，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [From Artificial Needles to Real Haystacks: Improving Retrieval Capabilities in LLMs by Finetuning on Synthetic Data（训练合成检索题按长度与任务组合逐步迁移）](https://arxiv.org/html/2406.19292v1) | 2024-06-28 | 训练合成检索题按长度与任务组合逐步迁移，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Enhancing Continual Learning in Visual Question Answering with Modality-Aware Feature Distillation（持续视觉问答分别保持两模态表示）](https://arxiv.org/html/2406.19297v1) | 2024-06-28 | 持续视觉问答分别保持两模态表示，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Compositional Image Decomposition with Diffusion Models（扩散去噪能分解共享图像中的局部或全局成分）](https://arxiv.org/html/2406.19298v1) | 2024-06-28 | 扩散去噪能分解共享图像中的局部或全局成分，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MCNC: Manifold Constrained Network Compression（参数半径与低维方向分开压缩）](https://arxiv.org/html/2406.19301v1) | 2024-06-28 | 参数半径与低维方向分开压缩，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LiveBench: A Challenging, Contamination-Free LLM Benchmark（客观判题与模型裁判同输出的量化反证）](https://arxiv.org/html/2406.19314v1) | 2024-06-28 | 客观判题与模型裁判同输出的量化反证，已有家族重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Jump Starting Bandits with LLM-Generated Prior Knowledge（冷启动 bandit 只让 LLM 提供前置估计）](https://arxiv.org/html/2406.19317v1) | 2024-06-28 | 冷启动 bandit 只让 LLM 提供前置估计，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficient World Models with Context-Aware Tokenization（条件离散帧 token 只编码当前不可预测差分）](https://arxiv.org/html/2406.19320v1) | 2024-06-28 | 条件离散帧 token 只编码当前不可预测差分，2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Subtractive Training for Music Stem Insertion using Latent Diffusion Models（减法配对训练音乐 stem 增补能力）](https://arxiv.org/html/2406.19328v1) | 2024-06-28 | 减法配对训练音乐 stem 增补能力，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning Visual Conditioning Tokens to Correct Domain Shift for Fully Test-time Adaptation（测试时通过视觉条件 token 适配冻结读出）](https://arxiv.org/html/2406.19341v1) | 2024-06-28 | 测试时通过视觉条件 token 适配冻结读出，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Emergence of Hidden Capabilities: Exploring Learning Dynamics in Concept Space（用受控概念维量区分训练可见与实际学到）](https://arxiv.org/html/2406.19370v1) | 2024-06-28 | 用受控概念维量区分训练可见与实际学到，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Suri: Multi-constraint Instruction Following for Long-form Text Generation（长文多约束先从参考文本反推再人工核有无满足）](https://arxiv.org/html/2406.19371v1) | 2024-06-28 | 长文多约束先从参考文本反推再人工核有无满足，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Remarkable Robustness of LLMs: Stages of Inference?（换层和删层给语言模型计算阶段的受限诊断）](https://arxiv.org/html/2406.19384v1) | 2024-06-28 | 换层和删层给语言模型计算阶段的受限诊断，2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Taming Data and Transformers for Audio Generation（音频说明生成和训练数据筛选各是不同收益）](https://arxiv.org/html/2406.19388v1) | 2024-06-28 | 音频说明生成和训练数据筛选各是不同收益，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OMG-LLaVA: Bridging Image-level, Object-level, Pixel-level Reasoning and Understanding（语义 token 与像素掩码双消费者联合读出）](https://arxiv.org/html/2406.19389v1) | 2024-06-28 | 语义 token 与像素掩码双消费者联合读出，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fibottention: Inceptive Visual Representation Learning with Diverse Attention Across Heads（同层注意力头可以消费互异固定稀疏图）](https://arxiv.org/html/2406.19391v1) | 2024-06-28 | 同层注意力头可以消费互异固定稀疏图，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ReXTime: A Benchmark Suite for Reasoning-Across-Time in Videos（跨事件视频问答要求回答和时间区间都对）](https://arxiv.org/html/2406.19392v1) | 2024-06-28 | 跨事件视频问答要求回答和时间区间都对，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Speakers Unembedded: Embedding-free Approach to Long-form Neural Diarization（长录音说话人先局部分离再全局匹配）](https://arxiv.org/html/2406.18679v1) | 2024-06-28 | 长录音说话人先局部分离再全局匹配，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Length Optimization in Conformal Prediction（保条件覆盖时最小化平均预测集合长度）](https://arxiv.org/html/2406.18814v1) | 2024-06-28 | 保条件覆盖时最小化平均预测集合长度，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DeSTA: Enhancing Speech Language Models through Descriptive Speech-Text Alignment（语音转录与描述性声学条件保两个监督目标）](https://arxiv.org/html/2406.18871v1) | 2024-06-28 | 语音转录与描述性声学条件保两个监督目标，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Coarse-to-Fine Concept Bottleneck Models v2（两级概念瓶颈补可审概念激活和诊断）](https://arxiv.org/html/2310.02116v2) | 2024-06-28 | 两级概念瓶颈补可审概念激活和诊断，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MuTox: Universal MUltilingual Audio-based TOXicity Dataset and Zero-shot Detector v2（多语语音防御评价补 28 语言的标注口径）](https://arxiv.org/html/2401.05060v2) | 2024-06-28 | 多语语音防御评价补 28 语言的标注口径，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Deductive Closure Training of Language Models for Coherence, Accuracy, and Updatability v2（添加语言模型逻辑一致性的负控制）](https://arxiv.org/html/2401.08574v2) | 2024-06-28 | 添加语言模型逻辑一致性的负控制，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ReFT: Reasoning with Reinforced Fine-Tuning v2（数学过程后训补规模与偏好训练反例）](https://arxiv.org/html/2401.08967v2) | 2024-06-28 | 数学过程后训补规模与偏好训练反例，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Muffin or Chihuahua? Challenging Multimodal Large Language Models with Multipanel VQA v3（明确多图 VQA 输入实际分辨率）](https://arxiv.org/html/2401.15847v3) | 2024-06-28 | 明确多图 VQA 输入实际分辨率，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [NutePrune: Efficient Progressive Pruning with Numerous Teachers for Large Language Models v2（极高剪枝率带来语言任务收益和损失的可比工作点）](https://arxiv.org/html/2402.09773v2) | 2024-06-28 | 极高剪枝率带来语言任务收益和损失的可比工作点，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases v2（移动小模型训练设计延到三种较大规模）](https://arxiv.org/html/2402.14905v2) | 2024-06-28 | 移动小模型训练设计延到三种较大规模，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MAGIS: LLM-Based Multi-Agent Framework for GitHub Issue Resolution v2（普通代码修复用 Lite 测试集单独验证）](https://arxiv.org/html/2403.17927v2) | 2024-06-28 | 普通代码修复用 Lite 测试集单独验证，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InfiBench: Evaluating the Question-Answering Capabilities of Code Large Language Models v2（代码问答增可审核的去重与判分人口定义）](https://arxiv.org/html/2404.07940v2) | 2024-06-28 | 代码问答增可审核的去重与判分人口定义，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [M\'elange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity v2（异构推理成本曲线改归一参考并删未知输出长证据）](https://arxiv.org/pdf/2404.14527v2) | 2024-06-28 | 异构推理成本曲线改归一参考并删未知输出长证据，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MetaGPT: Merging Large Language Models Using Model Exclusive Task Arithmetic v2（模型合并转到相邻预训练 checkpoint 的可比表）](https://arxiv.org/html/2406.11385v2) | 2024-06-28 | 模型合并转到相邻预训练 checkpoint 的可比表，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SpatialBot: Precise Spatial Understanding with Vision Language Models v2（明确可选 depth 的 RGB/RGBD 架构接口）](https://arxiv.org/html/2406.13642v2) | 2024-06-28 | 明确可选 depth 的 RGB/RGBD 架构接口，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Kernelised Normalising Flows v4（对核流与其他流的同预算图像工作点给差额）](https://arxiv.org/html/2307.14839v4) | 2024-06-28 | 对核流与其他流的同预算图像工作点给差额，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GLM-4-9B-Chat OpenVINO 示例](https://github.com/zai-org/GLM-4/commit/d8828b19fd846774b6c055b97a652f8ebc62fa2d) | 2024-06-28 | 将权重导出和设备消费明确拆开；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [Llama Cookbook #577](https://github.com/meta-llama/llama-cookbook/pull/577) | 2024-06-28 | 测量端 tokenizer 绑定模型、请求布尔类型和默认 URL 纠正；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [Baidu 千帆 SDK 0.3.18](https://pypi.org/pypi/qianfan/0.3.18/json) | 2024-06-28 | 模型服务请求身份及压测分母改口径；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [DeepSeek-V2-0628 服务版本](https://api-docs.deepseek.com/zh-cn/updates/) | 2024-06-28 | 同名 API 后端切换使评估身份改变；1 + 2 + 1 = 4 | 已关闭 | 仅报告 |

## 4. 证据与知识整合

### [VideoQA-SC: Adaptive Semantic Communication for Video Question Answering（视频语义链路按问答与信道预算压缩）](https://arxiv.org/html/2406.18538v1)

原榜 N3。§§2–3、Figs.5–6 通过跨注意力编码问答所需视频语义，并按输入与 SNR 调整 JSCC 带宽，接收端直接回答。对照包含固定带宽内部版本与视频重建接口，各自用原 BCR 和答准率对读。无线信道、问答模型和负载固定，不能把最小信噪比的节省移给其他感知任务。

### [TexPainter: Generative Mesh Texturing with Multi-view Consistency（跨视图颜色融合反导多视角 latent）](https://arxiv.org/html/2406.18539v1)

原榜 N4。方法把视角各自去噪产生的可见颜色投回纹理图后做融合，再以一致性梯度修正 latent。以相同几何的渲染比较与跨视角一致性工作点为据，代价是每轮投影和优化，已提供网格与可见性，不能推出新几何或不可见面真值。

### [Pre-Trained Vision-Language Models as Partial Annotators（视觉标注保留候选标签而非一次定类）](https://arxiv.org/html/2406.18550v1)

原榜 N12。§§2–4、T2–4。以 CLIP 的多模板预测产生不完备候选，两个学生用互相筛选的伪标签及表示一致性训练，和 hard 单标签及消融比较。样本仍来自任务域，双训练有成本，受原候选召回与合成噪声设计限制。

### [SelMatch: Effectively Scaling Up Dataset Distillation via Selection-Based Initialization and Partial Updates by Trajectory Matching（大蒸馏预算保留难样本覆盖）](https://arxiv.org/html/2406.18561v1)

原榜 N20。§§3.2–5.3、Figs. 1–3/Tables 1–3。先按难度窗口做子集，再保持一部份初始化样本不被轨迹匹配重写，缓解高 IPC 仍漏难群的现象。CIFAR/TinyImageNet 的 5%–30% 与交叉架构各看原设置，不能省略选择和训练轨迹的生成费。

### [Views Can Be Deceiving: Improved SSL Through Feature Space Augmentation（SSL 后层表征变换与重采样反例）](https://arxiv.org/html/2406.18562v1)

原榜 N21。§§3–5、Tables 2–3/Fig.2。受控 toy 说明像素增强可保留伪连通，SSL 重采样的 worst-group 改善不一致；LateTVG 用经变换的后层表示制作正视图。范围限列出的视觉数据与 SimCLR/SimSiam，评价最差组与整体平均分开。

### [Memorized Images in Diffusion Models share a Subspace that can be Located and Deleted（扩散模型权重定点修改的正常回归）](https://arxiv.org/html/2406.18566v1)

原榜 N25。只取 §§4.1/5.1–5.3/5.5/6 中良性整体诊断。作者在指定的原模型和已标注比较组看 FFN 激活的聚集，再对选定权重做局部修改，观察记忆复现与正常生成两类指标。受标注集、选层及可用模型约束，聚集现象不能证明唯一位置或所有未见内容均已删除。

### [Shedding Light on Large Generative Networks: Estimating Epistemic Uncertainty in Diffusion Models（共享扩散权重的有限集成不确定性）](https://arxiv.org/html/2406.18580v1)

原榜 N37。§§2.2–4.2；以共享预训练部分训练多个扩散组件，再以成对距离近似输出与模型成员间信息量。分辨 ImageNet 少样类和多成员输出差异是已测条件，距离估计、冻结策略和成员多次前向都会改变成本与可靠性。

### [Nomic Embed Vision: Expanding the Latent Space（冻结文本塔下视觉初始化与 DataComp 分项材料）](https://arxiv.org/html/2406.18587v1)

原榜 N44。v1 §§3–6/Tables 1–3。06-05 官方发布已明确共用文本空间和模型交付；本次只采论文可逐表核的初始化比较，固定 vision tower 与监督来源要区分，DataComp 分类/多模态检索和正文训练费用各自约束。BLIP/CLIP 类双塔角色不重评，不宣称 June28 才引入技术或 Text MTEB 一定不变。

### [Varying Manifolds in Diffusion: From Time-varying Geometries to Visual Saliency（用局部生成速率作为扩散编辑信号）](https://arxiv.org/html/2406.18588v1)

原榜 N45。§§3–5。定义随噪声时刻变化的局部生成曲线，数值估计与可微近似允许对目标分区做曲线匹配；原文给可见性相关验证和几类定性编辑。关联不等语义因果，单步求导与多步采样预算各计。

### [Improving Execution Concurrency in Partial-Order Plans via Block-Substitution（偏序计划以约束判并发并可替换动作块）](https://arxiv.org/html/2406.18615v1)

原榜 N52。§§2.5–5、Fig.2。提取保持因果关系的子计划，显式区分无顺序边与资源动作非并发约束；只在保留外部接口条件下替换块。IPC 原轨迹分别测并发机会和覆盖比例，未验证任意计划能缩短墙钟。

### [Towards Large Language Model Aided Program Refinement（先规格分解再检查普通程序候选）](https://arxiv.org/html/2406.18616v1)

原榜 N53。§§4–6 的良性程序细化把普通前/后置条件交给形式验证，LLM 生成局部候选。原 GPT-4、Coq/CoqHammer 与 HumanEval/EvalPlus 的任务覆盖和证明超时分开。通过已表达的规格不证明自然语言原需求无遗漏。

### [AssertionBench: A Benchmark to Evaluate Large-Language Models for Assertion Generation（硬件断言实验分离语法、覆盖与证明结果）](https://arxiv.org/html/2406.18627v1)

原榜 N57。§§4–7、Figs.2/4。普通公开 RTL 断言用固定形式工具核验，分 precondition、postcondition 和实际覆盖，避免把语法合法或空通过当成设计属性。原样例长度、提示和工具资源有界，不能外推大型设计或跨验证器。

### [Step-DPO: Step-wise Preference Optimization for Long-chain Reasoning of LLMs（同正确前缀下对比推理步骤）](https://arxiv.org/html/2406.18629v1)

原榜 N59。§§3.1–4.3、Tables 3–4。在共享正确解题前缀中选择好/坏的下一步，直接改变偏好训练监督粒度。仅以同训练数据量的 DPO 对照和原模型的同分布/异分布题对照判断。末步答案、首错步定位和标注成本分开，不能把合成数学的收益外推到所有中间步骤。

### [Improving Hyperparameter Optimization with Checkpointed Model Weights（把 checkpoint 权重编码为超参搜索代理的观测）](https://arxiv.org/html/2406.18630v1)

原榜 N60。§§3–4/Alg.2/Fig.1/Table 1。以置换不敏感的图元网络给记录权重提取特征，与已有训练曲线、超参和预算一同喂给 Gaussian process surrogate，改变预测与试验选择而非把每一轮热启当作等价训练。固定 hub 和预算的 Kendall τ、regret、代理训练计算分别计。

### [Evaluating Copyright Takedown Methods for Language Models（请求删除内容后的正常能力与有效性分开评估）](https://arxiv.org/html/2406.18664v1)

原榜 N61。原 CoTaEval 方法与结果采用普通获准数据，独立比较受限制内容记忆、事实保持、一般效用和效率，论文没有一种干预同时胜过全部指标。只留整体防御评价，固定数据与文种的结果不能支持法律、外部系统或具体规避能力。

### [RouteLLM: Learning to Route LLMs with Preference Data（用人类偏好概率设强弱路由阈值）](https://arxiv.org/html/2406.18665v1)

原榜 N62。§§3–5、Fig.1/Tables 1–6。路由器对每请求估计强模型胜过弱模型的概率并用阈值决定强调用；不同数据增强与 benchmark 相似性很影响 OOD，按阈值扫描的性能与成本前沿判断，固定模型对/价格与评审规则。Table 5 是另一个已试模型对的迁移，不能推任意模型或固定比例节费。

### [Understand What LLM Needs: Dual Preference Alignment for Retrieval-Augmented Generation（分别对齐重排器和回答模型的知识偏好）](https://arxiv.org/html/2406.18676v1)

原榜 N66。原文分别训练混合排序目标和在 SFT 之前进行预对齐，比较是否改变 black-box reader 及开源 reader 的四个 QA 工作点。样本偏好由所选模型生成，不能推出独立真实知识质量或不相关检索一定被拒。

### [Few-shot Personalization of LLMs with Mis-aligned Responses（用不匹配回复细化个性化提示）](https://arxiv.org/html/2406.18678v1)

原榜 N67。模型从少量已标人群意见比对偏差，之后用与当前查询关联的偏好提示答复。原固定用户实验的训练提示、示范和测试上下文费用分别保留，不能从有限人口推个人真实偏好或部署所需的数据授权。

### [The Multilingual Alignment Prism: Aligning Global and Local Preferences to Reduce Harm（多语对齐拆分共享风险与本地判分）](https://arxiv.org/html/2406.18682v1)

原榜 N68。保正常防御统计：原六语以全球共同与本地区别标签分目标、核通用能力和安全结果，不把某类标注视作唯一文化标尺。题项选择、当地标注者人口与模型是必要条件，未使用实例或可复现风险流程。

### [Learning to Correct for QA Reasoning with Black-box LLMs（配对错解/正确解训练外部黑盒修正器）](https://arxiv.org/html/2406.18695v1)

原榜 N72。受限 API 不提供 token 概率时，用易比较的同题正误推理配对训练 seq2seq 修正器，按样本分布差异选子集。只保原 QA 对照，报告追加修正推理费用，不能据选取启发式证明纠错可靠。

### [Learn it or Leave it: Module Composition and Pruning for Continual Learning（按任务表示组合并剪弃 PEFT 模块）](https://arxiv.org/html/2406.18708v1)

原榜 N78。§§4–6/Fig.1/Tables 1–3。相似任务的模块成分可复用，同时用表示选择及自适应剪枝限制任务持续新增的参数。旧任务不总同幅增益，保 12/176 语言的任务顺序、T5 组与任务标签的识别条件。

### [Re-Ranking Step by Step: Investigating Pre-Filtering for Re-Ranking with Large Language Models（重排前阈筛减小候选并单列召回风险）](https://arxiv.org/html/2406.18740v1)

原榜 N87。§§3–5、Fig.2/Tables 1–2。以少量人工相关性校正模型的单文档打分阈值，减小昂贵的 listwise 候选集。TREC/BEIR 用 BM25 top100 和原 nDCG@10；过滤后漏掉的候选不能靠重排补回，阈值受模型与域影响。

### [3D Feature Distillation with Object-Centric Priors（先按对象融合多视图老师再蒸单视角）](https://arxiv.org/html/2406.18742v1)

原榜 N89。§§3.1–4.3、Fig.3/Table 2。训练以实例遮罩和语义相关性筛掉弱视角，与同权像素融合比较，再蒸馏给 RGB-D 单视图。以合成台面和有限迁移为实证，不能把重建的 3D 特征当完整现实测量。

### [Lifelong Robot Library Learning: Bootstrapping Composable and Generalizable Skills for Embodied Control with Language Models（日积累经验抽象成可组合操控技能）](https://arxiv.org/html/2406.18746v1)

原榜 N91。§§III–V。只取普通台面设定：历史先可检索，之后把经验固化为技能库项，对比固定技能与不记忆；仿真消融和有限真实台面迁移分开。生成的程序与动作允许范围、禁用、确认及执行正确性需要另证。

### [A Stem-Agnostic Single-Decoder System for Music Source Separation Beyond Four Stems（音轨类别转为同一解码器的查询条件）](https://arxiv.org/html/2406.18747v1)

原榜 N92。§§3–5。输入切带表征后用乐器查询嵌入调制共享解码；在 MoisesDB 同表中传统四类与吉他/钢琴分别判断。查询质量和逐 stem 推理成本仍在，不保证未知乐器或全轨联合一致。

### [Aligning Model Properties via Conformal Risk Control（把属性近似变为 conformal 区间目标）](https://arxiv.org/html/2406.18777v1)

原榜 N100。§§2.1–5、Tables 1–4。按属性测试生成损失，在校准前提下形成包含近似满足目标函数的预测区间；例子的温度/压力坐标、交换性与函数族条件具名。即便区间内存在也不等任意挑选具体模型保证满足。

### [Unified Uncertainties: Combining Input, Data and Model Uncertainty into a Single Formulation（分离输入扰动和模型不确定性传播）](https://arxiv.org/html/2406.18787v1)

原榜 N103。§§2–3、Figs.2–5。先显式指定输入变异，再比较 MC 与传播方案产生的输入、aleatoric 和 epistemic 分量。Two Moons 与 toy regression 可揭示混淆，即使三项在某实现可分解也不提供未知真实分布分量的辨识保证。

### [MUMU: Bootstrapping Multimodal Image Generation from Text-to-Image Data（将原照片条件直送 SDXL 与文本描述中介对读）](https://arxiv.org/html/2406.18790v1)

原榜 N104。§§3–6、Figs.2/4/5。冻结多模态基础部件后用可训练投影携带图文提示及非文字视觉细节。定性对照与不同视觉 token 预算分开，合成拼图与评测人口仍固定。

### [Infinite Width Models That Work: Why Feature Learning Doesn't Matter as Much as You Think（受控任务中把特征学习收益与固定核容量分开）](https://arxiv.org/html/2406.18800v1)

原榜 N107。按宽/有限网络和等定义任务对照，说明若固定特征已有合适归纳偏置，学习特征的收益依任务而非恒定。保所选数据与训练条件，不授深层 Transformer 宽度可忽略。

### [All Random Features Representations are Equivalent（同分布时最优重要采样的方差不随随机特征表示改变）](https://arxiv.org/html/2406.18802v1)

原榜 N109。§§2–5/Thm.1/Cor.2。正定核的指定数据分布下，用同支持的重要采样和对应重权最小化所定义的估计方差；两个输入分布相同才给该等式，不同只保上界。有限样本的分布估计与重采样开销仍在，不能把推导用于直接相同的 attention 精度或 runtime。

### [Universal Checkpointing: Efficient and Flexible Checkpointing for Large Scale Distributed Training（跨拓扑 checkpoint 转换的参数规则与恢复前沿）](https://arxiv.org/html/2406.18820v1)

原榜 N117。五月作者演示已给通用 checkpoint 思路；v1 §§3.1–3.3/Tables 1–2 明示按参数实体规则合并 state 再按目标模式投影，本期可核锚是 §4.2/Figs.6–10/Table 3 单源多目标和多源固定目标的 loss 曲线、不同 ZeRO 配置和拓扑的弱保证。文件独立、映射按名称/形状/切片规则成立，需要原状态、写读成本和 RNG/runtime 另外验证，继续训练的 loss 接近不等一致恢复哈希。

### [OutlierTune: Efficient Channel-Wise Quantization for Large Language Models（按激活通道量化时提前吸收反量化）](https://arxiv.org/html/2406.18832v1)

原榜 N119。§§3–5/Fig.1。激活每通道尺度在收缩的内部维，不能直接像逐 token 尺度放在输出端；先合入权重然后量化并平移激活的数值范围。校准、等效变换和随后有限精度误差分开；原 kernel、GPU、LLaMA 配置不能支撑全架构加速。

### [Learning Retrieval Augmentation for Personalized Dialogue Generation（个性化对话先取关联历史再任务训练）](https://arxiv.org/html/2406.18847v1)

原榜 N130。§3、Fig.1/Tables 1–2。两阶段学习从历史选相关信息，再用取回证据影响回答。和仅加人设、只取普通相似文本的工作点比较，个性化指标不等身份、同意或事实可见性，历史索引费用也在。

### [Decoding-Time Language Model Alignment with Multiple Objectives（同一解码步消耗多个目标专调模型的分数）](https://arxiv.org/html/2406.18853v1)

原榜 N135。§4、Fig.1/Table 1。将固定基座与针对单独目标训练的模型条件分数按声明权重合成，改善无需每套权重反复后训的灵活性。各目标支持和可能冲突、额外计算与同任务评估分开，不能当作任意目标可兼容或新采样分布具有通用最优性。

### [Streaming Decoder-Only Automatic Speech Recognition with Discrete Speech Units: A Pilot Study（识别器在右侧音频分块下提前开始输出）](https://arxiv.org/html/2406.18862v1)

原榜 N141。§§2.1–3。离散语音单元对 decoder-only 提供流式上下文，right-chunk attention 限定等待何时可向右看。WER/实际延迟试验写在给定模型、右块长度与数据上，端侧流控和其他上行丢失另验。

### [Efficacy of Language Model Self-Play in Non-Zero-Sum Games（非零和自博弈与人类行为验收分开）](https://arxiv.org/html/2406.18872v1)

原榜 N145。§§2–5/Figs.1–2。只取良性约定分配游戏，在相同机制拆双方合作与个体收益，模型自博弈提升后另请人类基准核互动。特定游戏、策略模型、人群与奖励限制，不用代理实验代表普遍可委派性。

### [SSP: Self-Supervised Prompting for Cross-Lingual Transfer to Low-Resource Languages using Large Language Models（以目标语自标例替换外语上下文示范）](https://arxiv.org/html/2406.18880v1)

原榜 N147。§3/Figs.1–2/Table 1。先借源语标注在目标语取得预测，再选目标语样例用于 ICL；注入标注噪声的反侧与全协议结果分开。语言任务与模型的基线选择影响同等示范数的比较。

### [AlignIT: Enhancing Prompt Alignment in Customization of Text-to-Image Models（替换条件分支避免主体微调吃掉新文本属性）](https://arxiv.org/html/2406.18893v1)

原榜 N150。§§3–5/Figs.2–3。在受测个性化扩散模型把保存主体和文本引入新属性的 cross-attention K/V来源区别，给固定模型一个重建—可编辑折中。只支持受控图像与已定属性，不推像素保持或对未见主体同收益。

### [Sonnet or Not, Bot? Poetry Evaluation for Large Models and Datasets（诗体识别分开形式、文化知识与预训暴露）](https://arxiv.org/html/2406.18906v1)

原榜 N157。§§3–5、Fig.1/Table 1。以带可审属性的真实诗与形式要求来拆整体识别，检查已知语料来源差异；保可计算形式、标签筛选、馆藏覆盖和作者举证之间的边界，不能归因为语言模型具备任意审美。

### [Factor-Conditioned Speaking-Style Captioning（把说话风格标签设为条件生成控制量）](https://arxiv.org/html/2406.18910v1)

原榜 N160。§§3–4、Figs.1–2/Table 1。先结构化标注因子并混合普通训练，再在生成中先 greedy 后 sampling；同风格指标与生成 caption 的分类代理并列，不以一个 GPT 评分替代真实音频属性或广泛偏好。

### [TrustUQA: A Trustful Framework for Unified Structured Data Question Answering（统一结构检索先规范关系再执行查询）](https://arxiv.org/html/2406.18916v1)

原榜 N163。§§3–4/Fig.1。把表与图问答归为可执行条件查询；动态示例检索影响生成候选，结构约束和实际 denotation 验分开。限指定数据/schema 与 allowed algebra，不能泛称可访问任意私有数据或工具权限。

### [Time Matters: Scaling Laws for Any Budget（墙钟预算的最优配置受训练吞吐模型约束）](https://arxiv.org/html/2406.18922v1)

原榜 N166。§§3–6。先在模型族估计参数和 tokens 的目标 loss，再拟合实际 tokens/s 反推固定时间的模型形状；在原硬件中显存传输代理比总 FLOPs 更贴近期望吞吐。C4、30万–3.10亿规模和配置下的条件回归，不把上机时间指数改写为任意训练的同算力定律。

### [Selective Vision is the Challenge for Visual Reasoning: A Benchmark for Visual Argument Understanding（视觉论证先定位前提再解释结论）](https://arxiv.org/html/2406.18925v1)

原榜 N168。§§3–5、Figs.1–2。对标注图形论证将 premise localization、对应语义与整体推论拆成独立任务，固定人标结构和识别器可定位失效环节。真实标注、代理样本和模型指标不同，不能当全面跨图推理测量。

### [A Surprisingly Simple yet Effective Multi-Query Rewriting Method for Conversational Passage Retrieval（单轮话语可重写多个检索问题再汇合）](https://arxiv.org/html/2406.18960v1)

原榜 N189。固定历史条件下对比多个查询重写及融合与单重写策略。原对照检索表现和追加重写/并行调用费用要一起解释；召回集合提升不表示下游读者一定整合答案。

### [UniGen: A Unified Framework for Textual Dataset Generation Using Large Language Models（合成训练集生成保独立多样性诊断）](https://arxiv.org/html/2406.18966v1)

原榜 N194。§§3–4、Tables 1–2。原流程把输入类别描述、生成引导、内部甄别与后处理串在一起，比较生成集、已有样本和下游的不同指标。异模型或计分器的分数会改变相对顺序，不能把内置判定等同真实数据覆盖。

### [RoboUniView: Visual-Language Model with Unified View Representation for Robotic Manipulaiton（共享三维坐标表征连接多视图与普通动作）](https://arxiv.org/html/2406.18977v1)

原榜 N196。§§3–4、Figs.1–2。先监督体素占用吸收多个视角，再将统一空间读出接到普通仿真操作，分别比较一致性和操控成功。依相机位姿、语义标注和受测仿真任务，输出非独立三维真值/安全承诺。

### [Semi-supervised Concept Bottleneck Models（概念瓶颈兼用少标概念与未标样本）](https://arxiv.org/html/2406.18992v1)

原榜 N201。§§4–5。先用对齐的人标概念锚住嵌入，再利用未标图片文本语义；分别测概念确认与任务准确率，防止表示对齐被当解释性。验证限训练人口、概念清单与标签机制。

### [VideoMambaPro: A Leap Forward for Mamba in Video Understanding（双向扫描同时保时间特征重用与位置次序）](https://arxiv.org/html/2406.19006v1)

原榜 N207。§§3–4/Fig.1/Table 1；针对原单扫描短长路径压缩，增加受限双向组件并在 K400 等独立配置核质量。多向状态和序列重排仍占内存与运行费，不等全局自注意力语义或任意长视频。

### [Improving Weak-to-Strong Generalization with Reliability-Aware Alignment（弱送强训练把标签可靠性作为变量）](https://arxiv.org/html/2406.19032v1)

原榜 N218。§§3–5/Figs.1–2。从同弱模型多数视图得到可比较置信并调节下游监督，标准弱标路径和有真实标签对照都是必要边界。模型多次调用、提示相关误差和有限任务，不把一致性作真值。

### [Accuracy on the wrong line: On the pitfalls of noisy data for out-of-distribution generalisation（加标签噪声可重排 ID 和 OOD 准确率联系）](https://arxiv.org/html/2406.19049v1)

原榜 N224。§§2–4。Colored MNIST 与 fMoW 更改受控的人口/标签质量，检查模型落在同条 OOD 曲线的条件；不能用单一 clean validation 分代所有 shift，限原噪声而不推亚群体实际噪声。

### [FedMap: Iterative Magnitude-Based Pruning for Communication-Efficient Federated Learning（联邦逐步剪枝保客户端共同掩码）](https://arxiv.org/html/2406.19050v1)

原榜 N225。§§II–IV。按权重大小渐进保留支撑集合并在联邦传输对齐，对照定点测字节账及非同分布客户。剪枝阶段和精度退化需验证，不能从稀疏比例推按样本通信或隐私提升。

### [AMBROSIA: A Benchmark for Parsing Ambiguous Questions into Database Queries（歧义自然语言到 SQL 要覆盖多种合法解释）](https://arxiv.org/html/2406.19073v1)

原榜 N235。§3、Figs.1–2及实验。良性示例独立给不同语义的参照 SQL，在固定数据库上核结果，对应 taxonomy 与单一参考易错。语句执行正确不等唯一意图，需人工判歧义或确认。

### [DocKylin: A Large Multimodal Model for Visual Document Understanding with Efficient Visual Slimming（文档视觉按区域去冗余再统一读出）](https://arxiv.org/html/2406.19101v1)

原榜 N244。§§3–4。动态划分局部区域并压缩图像特征，区分小字细节与大量背景 token，和尺寸支出/任务回归同时比较。文档形状、OCR 依赖和端到端延迟各自保存。

### [A Teacher Is Worth A Million Instructions（把通用教师指令蒸馏与域内后续对齐分开）](https://arxiv.org/html/2406.19112v1)

原榜 N249。原方法和受测单/多轮基准区分通用 teacher 蒸馏与追加领域专家输出，限作者 Mistral 系列的条件曲线。域专用标签覆盖、教师推理成本、选择与训练人口均要保留，不能从题名中的百万数量推任意模型的训练配比。

### [CELLO: Causal Evaluation of Large Vision-Language Models（视觉因果基准把图结构和群体时序分开）](https://arxiv.org/html/2406.19131v1)

原榜 N254。§§3–5、Fig.1/Table 1。区分因果层级、样本生成和受检视觉读取，分题型比较现有模型。参考图/生成约束和数据分布是条件，不能以结果授普遍的因果识别。

### [Resolving Discrepancies in Compute-Optimal Scaling of Language Models（输出头 FLOPs、warmup 与超参改变最优分配估计）](https://arxiv.org/html/2406.19146v1)

原榜 N258。§§3.1–3.5、Figs.1–3/Table 1。统一补输出端 logits 计算、改固定长 warmup 与匹配不同规模的 batch、LR、β2 后，即便最后一组固定步长也恢复近似 Chinchilla 的分配趋势；余弦衰减另有原受控 loss 结果。旧「只归因 decay」不足，结论限 OpenWebText2/RefinedWeb、作者模型网格与超参设置。

### [RAVEN: Multitask Retrieval Augmented Vision-Language Learning（按视觉任务把近邻图文外部记忆交给解码器）](https://arxiv.org/html/2406.19150v1)

原榜 N260。§§3–4/Fig.1。将取回图文同时纳入视觉语言条件并比较 caption 与 VQA，不混同记忆集本身对同域测试的覆盖。附加特征和索引费用、不同任务选点、可能训练语料相关削弱宽泛迁移主张。

### [The Illusion of Competence: Evaluating the Effect of Explanations on Users' Mental Models of Visual Question Answering Systems（流畅解释会改变对模型能力的过度预期）](https://arxiv.org/html/2406.19170v1)

原榜 N266。§§3–6、Figs.1–2。对读有/无解释下的人类判断与真实答准，视觉色彩/灰度和任务条件另行比较。参与者主观把握与实际模型能力是两个量，不能由受测样本推出所有解释有害。

### [Contrastive Policy Gradient: Aligning LLMs on sequence-level scores in a supervised-friendly fashion（用对比形式保序列级分数及离线训练约束）](https://arxiv.org/html/2406.19185v1)

原榜 N271。§3/原实验。推导一般形式及基于采样的简化 form，以序列级得分比较而非从末值推逐 token 真奖励。对照受采样 policy、参考模型及是否额外在线成本影响。

### [Averaging log-likelihoods in direct alignment（对齐目标显式拆除 log likelihood 的长度权重）](https://arxiv.org/html/2406.19188v1)

原榜 N272。§§2–4。从 sequence sum 转为规范化平均，改写同答案不同 token 数的梯度相对份额。局部实证不支持单一偏好目标对所有长度质量最优，比较任务、输出长度与预算仍匹配。

### [SeaKR: Self-aware Knowledge Retrieval for Adaptive Retrieval Augmented Generation（用生成分支内部状态评估何时检索）](https://arxiv.org/html/2406.19215v1)

原榜 N276。§3、Fig.2及 Table 1。以内部状态刻画当前备选回答条件的不确定性，超过阈时取外部资料，再依置信判断整合；原复杂 QA 对比不等在任意 LLM 可无 cost 测得真实未知。额外采样和 hidden 访问注明。

### [T-FREE: Tokenizer-Free Generative LLMs via Sparse Representations for Memory-Efficient Embeddings（固定文字切分后以稀疏三元组签名耦合输入与输出）](https://arxiv.org/html/2406.19223v1)

原榜 N280。§§3.1–3.3/4、Figs.1–3、App Algs.3/5。输入词片段经多个重叠三元组哈希聚合成 embedding，训练多标签 BCE，解码按候选词典稀疏签名聚合 logits；输入可编码未知词不等输出字典含所有词。原 1B 参数敏感性与 3B 语言续训分开，保碰撞、字典匹配和计算量。

### [Aligning Teacher with Student Preferences for Tailored Training Data Generation（老师样本先由学生能力约束再做指令数据）](https://arxiv.org/html/2406.19227v1)

原榜 N283。§3、Fig.1/Tables 1–2。以原目标学生和任务的失败/偏好反馈约束老师生成，匹配指令量及 base 条件比较 BBH；未将老师规模、任务覆盖与数据生成费独立成通用提升保证。

### [Tools Fail: Detecting Silent Errors in Faulty Tools（正常输入有效也需核验工具输出是否沉默失真）](https://arxiv.org/html/2406.19228v1)

原榜 N284。§§4.1–6/Figs.1/3。把错误分到输入、语境与工具本身，普通算术工具和视觉问答中的失败可在协议成功时发生。对比检错/拒用保错误识别和最终任务答准各自分母，只限有良性真值的设定。

### [FlowVQA: Mapping Multimodal Logic in Visual Question Answering with Flowcharts（流程图问答区分定位节点与跨分支读图）](https://arxiv.org/html/2406.19237v1)

原榜 N289。§2/Figs.1–2及原 ablation。用受控真实图与生成图分别测路径相关问题和模型输入表示；正确节点空间识别与真实流程可执行性分开，固定图来源、分辨率与答案规则。

### [AutoRAG-HP: Automatic Online Hyper-Parameter Tuning for Retrieval-Augmented Generation（RAG 同配置评估以分层 bandit 节省试验次数）](https://arxiv.org/html/2406.19251v1)

原榜 N297。§§3–5/Figs.1–3。把检索数、压缩率等静态组合变成分层臂，按同一目标结合 QA 得分与输入 tokens；以预算匹配的 grid/random/UCB 对比，调参请求、漂移、地面真值和最优所在域不能从玩具估计省掉。

### [Read Anywhere Pointed: Layout-aware GUI Screen Reading with Tree-of-Lens Grounding（视觉屏幕读出先按点位树保层级语境）](https://arxiv.org/html/2406.19263v1)

原榜 N305。§3/Figs.1–2；普通 UI 读取任务先按布局形成层级再按点位选子树，以原层级/孤立区域对照检验说明误归属。只描述 UI 语义，不推点击授权、状态更新或应用可自动操作。

### [Stochastic Concept Bottleneck Models（概念瓶颈读出保条件协方差）](https://arxiv.org/html/2406.19272v1)

原榜 N308。§§3–5。在训练的概念分布上显式估 cov，再按已知概念干预看其他概念的条件反侧，区别 deterministic independent heads。原数据与标注和后验假设不能推出因果干预或普遍忠实解释。

### [VERISCORE: Evaluating the factuality of verifiable claims in long-form text generation（长文先筛可核主张再找对应证据）](https://arxiv.org/html/2406.19276v1)

原榜 N310。§§2.1–2.4/3、Fig.1/Tables 1–3。按语境拆可核声明，每条取外部证据并区分支持、冲突和不充分；主张抽取的人标与篇章 fact score 不用同分母。搜索覆盖和裁判误差仍在，不能证明事实真值、引证质量或所有体裁可比。

### [From Artificial Needles to Real Haystacks: Improving Retrieval Capabilities in LLMs by Finetuning on Synthetic Data（训练合成检索题按长度与任务组合逐步迁移）](https://arxiv.org/html/2406.19292v1)

原榜 N317。§§2–3。在普通长文中构造可定位信息后再转向真实上下文任务，比较上下文长度、针型和原模型能力。定位人工标记不是长文复杂推论通行证，合成范式可能改变所需检索线索。

### [Enhancing Continual Learning in Visual Question Answering with Modality-Aware Feature Distillation（持续视觉问答分别保持两模态表示）](https://arxiv.org/html/2406.19297v1)

原榜 N319。§§3–5/Figs.1–2。当前数据和 replay 与旧视觉、语言或融合表示蒸馏并用；旧任务保持与新任务适应共同验收，原 memory buffer、任务次序和数据人口限制效果。

### [Compositional Image Decomposition with Diffusion Models（扩散去噪能分解共享图像中的局部或全局成分）](https://arxiv.org/html/2406.19298v1)

原榜 N320。§§2–4/Figs.1–2。用一组受条件控制的能量/得分项描述同图部件，组合与单独贡献实验分开。模型训练所定义的成分可编辑性不意味着真实成分具有唯一分解或已验证物理。

### [MCNC: Manifold Constrained Network Compression（参数半径与低维方向分开压缩）](https://arxiv.org/html/2406.19301v1)

原榜 N323。§3/Figs.1–2及消融。通过极坐标范式让低维 manifold 生成大向量方向，同时保可调尺度，和逐坐标压缩及普通低秩各对读。恢复网络、全尺寸物化、压缩率与执行时延分开。

### [LiveBench: A Challenging, Contamination-Free LLM Benchmark（客观判题与模型裁判同输出的量化反证）](https://arxiv.org/html/2406.19314v1)

原榜 N331。作者 datasheet 日标 06-12、第一版线上标 06-24，均是先于原榜的 suite 身份。本次 v1 §3.3/Table 2 在作者选中的 AMC/AIME/SMC 数学与 Zebra 推理模型输出对照，保原模型和裁判组合及误判率差异。原题库滚动与自动评分不重评；此证据只支持在有确定真值的题用明确版本的评分协议，不给训练污染不存在或对其他裁判的普适结论。

### [Jump Starting Bandits with LLM-Generated Prior Knowledge（冷启动 bandit 只让 LLM 提供前置估计）](https://arxiv.org/html/2406.19317v1)

原榜 N333。§§4–5、Figs.1–2。用先验样本缩短真实观测稀疏期，在线仍按实际反馈修正；所列相对 GPT-4o oracle 的 regret 不是未知真实用户最优，初始化噪声和真实重新学习费用各算。

### [Efficient World Models with Context-Aware Tokenization（条件离散帧 token 只编码当前不可预测差分）](https://arxiv.org/html/2406.19320v1)

原榜 N334。§§2.2–2.4/3、Figs.1–2。先用既有轨迹状态重建当前画面可预测成分，模型以短离散差分补剩余，持续 I-token 隐状态重编码而非把整帧词元反复带入。Crafter/Atari 的模拟与码长、重建误差/rollout质量各看，不能当任意环境充分状态。

### [Subtractive Training for Music Stem Insertion using Latent Diffusion Models（减法配对训练音乐 stem 增补能力）](https://arxiv.org/html/2406.19328v1)

原榜 N336。§3和普通音乐评价。用完整混音及删去指定 stem 的配对形成条件，区分已存在声轨的保持和新轨与提示相符。音乐数据和叠轨模型受限，不自动保证来源识别或全乐器迁移。

### [Learning Visual Conditioning Tokens to Correct Domain Shift for Fully Test-time Adaptation（测试时通过视觉条件 token 适配冻结读出）](https://arxiv.org/html/2406.19341v1)

原榜 N340。§III/IV。用无新目标标签的受限配置更改视觉条件向量，比较静态模型与其他在线适配。在线更新费、初始能力和可能混淆的目标域/重置约束均不可省略。

### [Emergence of Hidden Capabilities: Exploring Learning Dynamics in Concept Space（用受控概念维量区分训练可见与实际学到）](https://arxiv.org/html/2406.19370v1)

原榜 N351。§3和后文受控实验。对照已学与未主动暴露的组合能力，使用合成概念变量和训练阶段变化检验表达何时可读。概念测量不是内部唯一机制或现实任务泛化保证。

### [Suri: Multi-constraint Instruction Following for Long-form Text Generation（长文多约束先从参考文本反推再人工核有无满足）](https://arxiv.org/html/2406.19371v1)

原榜 N352。§2及实验、Fig.1/Table 1。保目标响应、回译指令与分约束人工检查，避免长文一个全局分数掩盖漏约束。题型和合成模型共享、权重与 token budget 需单列。

### [The Remarkable Robustness of LLMs: Stages of Inference?（换层和删层给语言模型计算阶段的受限诊断）](https://arxiv.org/html/2406.19384v1)

原榜 N356。§§3–5、Figs.1–5。观察下一 token 分布对删层与相邻交换的灵敏度，并对表示 probe、注意力和预测层消费量分别比较。四阶段只是解释假设，层级干预改变多个功能，原 GPT/Pythia 评估不能强制其他模型同界。

### [Taming Data and Transformers for Audio Generation（音频说明生成和训练数据筛选各是不同收益）](https://arxiv.org/html/2406.19388v1)

原榜 N357。§3/Fig.1/Tables 1–2。先以冻结听觉前端生成/改写描述，再据数据质量选择训练；对照音频相关和文本匹配，不把 caption 改善等同生成架构一项增量，保规模和额外标注费。

### [OMG-LLaVA: Bridging Image-level, Object-level, Pixel-level Reasoning and Understanding（语义 token 与像素掩码双消费者联合读出）](https://arxiv.org/html/2406.19389v1)

原榜 N358。§§3.1–3.3/4。图级、对象和像素任务使用统一指令入口，但可分别出文本和掩码，保对像素监督的依赖与任务对照。对象回复文字不等像素边界正确。

### [Fibottention: Inceptive Visual Representation Learning with Diverse Attention Across Heads（同层注意力头可以消费互异固定稀疏图）](https://arxiv.org/html/2406.19391v1)

原榜 N360。§3/Table 1及消融。固定头预算，给不同 head 不同 Fibonacci 式距离集合并比较共用图；指数式跨度不保证任意 token 路径或实际 kernel wall clock。限小图像模型和给定稀疏实现。

### [ReXTime: A Benchmark Suite for Reasoning-Across-Time in Videos（跨事件视频问答要求回答和时间区间都对）](https://arxiv.org/html/2406.19392v1)

原榜 N361。§3/Fig.1/Table 1及原评估。以两个分开事件构造问题，拆回答准确度和证据的位置匹配，静态图片及字幕基线分别比较。选段和标注边界一定，不推出连续视频所有跨时间推理。

### [Speakers Unembedded: Embedding-free Approach to Long-form Neural Diarization（长录音说话人先局部分离再全局匹配）](https://arxiv.org/html/2406.18679v1)

原榜 C388。§§2–3/Fig.1/Table 1。由短窗的局部分人结果构造无需另设 speaker embedding 的全局拼接，在 CALLHOME2 分清连接段错误与说话人簇数。窗口、并发发声及声域固定，不能推任意流式低延迟。

### [Length Optimization in Conformal Prediction（保条件覆盖时最小化平均预测集合长度）](https://arxiv.org/html/2406.18814v1)

原榜 C398。§§2–4 的 minimax 目标在明示的校准类/协变量群上调集合长度。要求覆盖的条件群体、可行解与数值逼近分别保存，不能从 marginal coverage 推任意细分人口条件覆盖。

### [DeSTA: Enhancing Speech Language Models through Descriptive Speech-Text Alignment（语音转录与描述性声学条件保两个监督目标）](https://arxiv.org/html/2406.18871v1)

原榜 C399。§§3–4。用描述性 speech-text 配对把非文本声音属性交给已对齐音频表示，再检验普通转写/理解工作点。标注者和自动 caption 噪声受限定，不能从语义分数推语音身份或全部韵律。

### [Coarse-to-Fine Concept Bottleneck Models v2（两级概念瓶颈补可审概念激活和诊断）](https://arxiv.org/html/2310.02116v2)

原榜 R460。与 v1 的层级核心对读。v2 App. D.1–D.4 增 CLIP 相似与模型激活对应、概念阈值/稀疏性和定性激活分析。ImageNet/SUN/CUB 标签、选择口径和分布固定，筛选能减冗余却可能滤掉有用概念。保诊断，不重新主张发现了层级架构。

### [MuTox: Universal MUltilingual Audio-based TOXicity Dataset and Zero-shot Detector v2（多语语音防御评价补 28 语言的标注口径）](https://arxiv.org/html/2401.05060v2)

原榜 R489。比较 v1 的已有语音检测与 v2 §4.2/App B，本版明确额外语言的抽样、标注协议和同一指标分母。只用正常防御统计，监督/零样本与转写来源的数据要求不同，语言覆盖不保证同等人群性能或内容语义判定。

### [Deductive Closure Training of Language Models for Coherence, Accuracy, and Updatability v2（添加语言模型逻辑一致性的负控制）](https://arxiv.org/html/2401.08574v2)

原榜 R491。旧稿已有蕴含训练、CREAK 和 MQuAKE。本次 §5.3/Table 4 新测同方向与反向事实问答，按 child→parent、person→description 等具名合成切片，并列有助与劣于普通 FT 的情况。改进未完全解决反向，旧事实一致性与可编辑性任务分别验收。旧消融不重复。

### [ReFT: Reasoning with Reinforced Fine-Tuning v2（数学过程后训补规模与偏好训练反例）](https://arxiv.org/html/2401.08967v2)

原榜 R492。v1 的 warm SFT→RL 与答案验证保持。v2 Table 5 比 125M/小 Codeparrot/350M 的普通 P-CoT，App. D 记录采自 warm 模型的有限 DPO/IPO 尝试；旧题型失败限制仍在。后训练份额和评价分开，不能按这一数据配方比较所有 SFT/偏好算法。

### [Muffin or Chihuahua? Challenging Multimodal Large Language Models with Multipanel VQA v3（明确多图 VQA 输入实际分辨率）](https://arxiv.org/html/2401.15847v3)

原榜 R496。对读 v2 主评估与 v3 App. C 和 Tables 2–4 的分辨率说明，记录视觉输入被不同模型压到何种尺寸及评估协议边界；原多面板干扰、空白替代和标号反例仍主要沿前稿。分辨率表能限制跨系统解释，不能单独证明谁因分辨率不佳失分。

### [NutePrune: Efficient Progressive Pruning with Numerous Teachers for Large Language Models v2（极高剪枝率带来语言任务收益和损失的可比工作点）](https://arxiv.org/html/2402.09773v2)

原榜 R508。旧 App. A 已做新版任务工具验证。本次 App. C/Table 15 新增 70% 设置下 LLaMA-7B 的 WikiText2 与七任务；比较相同稀疏比，仍显著低于本身稠密模型。无原 kernel、硬件与真实形状测量，不把剪枝百分比作端到端速度。

### [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases v2（移动小模型训练设计延到三种较大规模）](https://arxiv.org/html/2402.14905v2)

原榜 R515。v1 已有 125M/350M、结构/量化/KV-head 和复用层消融。v2 App. A/Tables 8–9 另给 600M/1B/1.5B 的配置和一般零样本对照，固定同档参数可读但非独立归因到 GQA、深度或学习数据，端侧延迟和功耗无匹配对照。

### [MAGIS: LLM-Based Multi-Agent Framework for GitHub Issue Resolution v2（普通代码修复用 Lite 测试集单独验证）](https://arxiv.org/html/2403.17927v2)

原榜 R536。原定位与修复骨架保持。v2 App D Table 4 首列 SWE-bench Lite 的测试子集和实际 resolved 口径，配套文件覆盖诊断不等解决率。只留普通编程基准；模型、候选预算与执行复验依作者配置，没有安全验证或对任意仓保证。

### [InfiBench: Evaluating the Question-Answering Capabilities of Code Large Language Models v2（代码问答增可审核的去重与判分人口定义）](https://arxiv.org/html/2404.07940v2)

原榜 R543。v1 已用 Stack Overflow 与多个评测模型；v2 §§2.2–2.6/Tables 2–4 把采样、由领域评审重写问题、输出判度和训练污染弱化的边界分开，保存困难问题及标签抽样依赖。仅正常编程任务，改写减少表层重叠不保证无污染，排行榜不可与旧人口直接折算。

### [M\'elange: Cost Efficient Large Language Model Serving by Exploiting GPU Heterogeneity v2（异构推理成本曲线改归一参考并删未知输出长证据）](https://arxiv.org/pdf/2404.14527v2)

原榜 R550。v1 §§3.2/6.4 和 Fig.13 已实做未知输出长度条件；v2 §6.2/Fig.11 将图的归一参考从 A100 改为 Mélange，保同工作人口、vLLM 0.2.7/Llama2-7b 的分桶和两 TPOT 阈值；同时删未知长度实验，因此本版只支持预知/已有长度档、预量测和指定价格的成本证据。不得用删后文本引申在线未知长度 SLO；旧反例仍限定 v1 协议。保第 56 章已有 placement 权衡。

### [MetaGPT: Merging Large Language Models Using Model Exclusive Task Arithmetic v2（模型合并转到相邻预训练 checkpoint 的可比表）](https://arxiv.org/html/2406.11385v2)

原榜 R584。旧评估主要是不同任务适配模型权重；v2 App F/Table 9 加 Baichuan2-7B 八个中段 checkpoint 与简单均值。均值与原单点相比会退步，所提加权仅塑造原多任务选择，并非任意训练步插值可安全恢复 optimizer。

### [SpatialBot: Precise Spatial Understanding with Vision Language Models v2（明确可选 depth 的 RGB/RGBD 架构接口）](https://arxiv.org/html/2406.13642v2)

原榜 R595。v1 已实测空间问答、深度和多基座，v2 §3.6/Fig.4 新增长图及实际有/无 depth 时的输入消费说明。T1/2 原有主要结果不再计；缺 depth 仍能读图不授空间精度，实际拍摄与普通仿真动作另分。

### [Kernelised Normalising Flows v4（对核流与其他流的同预算图像工作点给差额）](https://arxiv.org/html/2307.14839v4)

原榜 R637。v3 的 Appendix D 已有训练时间对照。v4 App. G 与新图像比较按相同步数测试进一步整合的 kernelised Glow/MixerFlow 路径，分 density BPD、可视样本和每轮时间；只保良性图像数据，不取生物段。迭代匹配不等 FLOPs，样例不构成视觉真值。

### [GLM-4-9B-Chat OpenVINO 示例](https://github.com/zai-org/GLM-4/commit/d8828b19fd846774b6c055b97a652f8ebc62fa2d)

当窗 THUDM 主线公开 Push 39701347644，UTC 08:09:55；精确核代码 `convert.py` 把模型和 tokenizer 写至同 IR 路径，导出时不编译。默认 int4 非对称 group128 与 ratio 0.8 不是所有参数均变为 4-bit。INT8 独立，标为 fp16 的分支只证没有开启 load_in_8bit。CLI 消费保存的工件并按 device 参数载入，文档的 CPU/GPU 选择与旧 GLM 聊天模板兼容是静态证据。英文首页当时错把新日标题串成 Flash Attention，采用正式补丁与中文公告。文档命令的 chat.py 与实际 openvino_cli_demo.py 文件名有差异，未运行或另交付权重。

### [Llama Cookbook #577](https://github.com/meta-llama/llama-cookbook/pull/577)

首开 UTC 06-27 20:21:45，GitHub 初次 timeline 已显示加入实际 8 个提交。精确首片 3d914de 把 Azure chat 的 stream payload 改 JSON boolean、两脚本计数 tokenizer 改为由 MODEL_PATH 加载。共享 JSON endpoint 改为 chat 路径，默认走随机路径时的输入长从 1000 改 25；预训练脚本仍用配置同一 URL，需人工按任务校正路由及负载，不能把旧新吞吐直接比较。44a7074 是同批 notebook 示例类型更正，给后窗主合入的实际公开角色分开；未请求线上。

### [Baidu 千帆 SDK 0.3.18](https://pypi.org/pypi/qianfan/0.3.18/json)

首 wheel UTC 11:14:49.577081。前后 wheel 实读 `resources/console/service.py` 的创建/更新由 modelId + modelVersionId 改 modelSetId + modelId，后者指版本并随 JSON 发送；既有 API 日志名义 06-27，06-28 wheel 是实际客户端交付。另 `dataset/stress_test/load_statistics.py` 漏斗从 logged counts 的成功率改为 success/计划 dataset count，成功 RPM 用总墙钟，QPS 按原 CSV 总率减失败率；计划分母、成功量和计时样本是不同口径，静态汇总不能证明每个失败进入相同 latency 统计，原分位列公式并未改变。只取静态软件与计价分母，不运行联网请求。

### [DeepSeek-V2-0628 服务版本](https://api-docs.deepseek.com/zh-cn/updates/)

中英文厂商更新记录均给 06-28 及 `deepseek-chat`→最新版名。保可观察的 API 模型映射、三个任务自报对照和 Arena-Hard 对手；HumanEval Pass@1、MATH ACC@1、BBH 与 Arena-Hard 对 GPT-4-0314 胜率（41.6%→68.3%）不共用人口/分母，采样、训练 recipe 与服务生效到所有请求的记录未公开。July 18 HF 工件及详情不充作当日权重或复现；只保发布兼容事实。

## 5. 缺口与下一步

- **本窗终态保留项。** §2 中历史日目录仅恢复当时出现的实物和条目，缺 OpenAI、Anthropic、Google、Meta、DeepSeek、Moonshot、智谱、百度与 MiniMax 的完整可读日切片。Seed 已知 5 论文条和 29 博客条未返回。恢复条件为当日可读官方目录、其明确范围的原页或公共同身份工件。未恢复的部分不用于正面证据、Books 或无遗漏断言。
- Vertex Hex-LLM 只有厂商日期级 06-28 与之后的正文，缺当时的北京时间归属锚点。取得同期原公开记录或明确时区后才重开该身份。N40 Lumina-Next 的早期完整正文已定点恢复，见来源旁证。N258 的早 workshop 路径触发挑战并停止，只有已许可的原证到达才重开其最早公开认定。
- 腾讯混元整个来源及已识别同身份，以及指定 OpenReview 停止身份保持停止。仅在该范围明确获准恢复或收到可用原件时定点处理。
- Meta #577/#576 的合入已跨北京日界，更晚的主线角色移交同族。DeepSeek-V2-0628 本日按服务版本记录，七月已知权重工件另算日级事件。实际软件运行证据只在后续有同一工件、依赖、设备与匹配输入记录时重开。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- `/root` 独立回读实际 Friday 原榜、首批原方法和代表排除，并独立核对具名工程的公开日期、接口变化、测量分母和旧新工件角色。
- `/root` 独立核 Ch7 和 Ch11 的 PRE 与实际 POST。Ch7 写前 `9bb7383c7b9d…`、写后 `01d1fef19566…`、原索引 `9611bce130b2…`；Ch11 写前 `fe822fceb5e3…`、写后 `f790249abda9…`、原索引 `62cc5f4f7469…`。各一段，保原前后章节及相关实验约束。
- 核 Friday 两端实盘同 SHA、四份原旧榜控制、670 个唯一记录，以及 862 个精确注册中 420 个 New/Cross 的对应。C366 早登记与后 Cross 角色分开。按全部 14 个日级来源和 3 条实际触发的具名补检复核窗口与停止位置。对两份近邻主线合入、较早 Kimi 示例及新的 OpenVINO 和 Qianfan 工件各保不同公开职责。
- 105 项正表、证据和旁证按全部精确 URL 及家族配对。核 82 个首次 New、3 Cross、13 个重要 Replacement、3 个早家族后到证据和 4 项工程，29 深入、75 标准和 1 关闭。读回 Step-DPO 的共享前缀、RouteLLM 的质量与成本口径、UCP 已有的并行重分片、N109 的分布假设、N119 内部维缩放、T-Free 的固定候选字典、普通工具失败与 VeriScore 的评价分解。13 个 Replacement 的前后差额和保留理由实查，Mélange 最终版删除未知长度对照，旧逻辑不能续给 v2。R540 官方撤回，R603 两个 exact PDF 恢复后同核，均不入选。
- 分层抽检 N2/N55 范围，N47/N76 的模块组合，已停止的 N5/N83/N127 与相关 Revision 身份，以及 R468/R539/R542/R565/R570/R589 的实际版本无增量。独立从同期 blob 固定对象恢复 Lumina-Next 的早 PDF，原技术与 Fig.9 已可核，关闭本日报的后到重复。N258 同题 workshop 的挑战仍为隔离项，未作日期证据。两项已有覆盖定位 Ch35 与 Ch56，实际整合以已回读的 Ch7 和 Ch11 为准。
- V3 结构、正表与证据的 105 项配对、Markdown／本地链接及 Git 工作树与暂存区空白检查通过。
