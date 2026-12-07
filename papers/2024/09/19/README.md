# Daily Research — 2024-09-19

**规范：** V3
**窗口：** 2024-09-18 ～ 2024-09-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:37:36+08:00

## 1. 结论

官方 arXiv Wednesday 原榜的两份回放相同，含 407 New、58 Cross、234 Replacement，共 699 个身份。日期注册补检的 889 个唯一 DOI 中，项目查阅分类有 347 个，全部在原榜，登记时间只作辅助核对。

本窗审阅 46 个候选家族，其中 38 个首次按原研究稿评审、8 个重要修订；28 深入、18 标准。Books 处置为 2 实际整合、25 已有覆盖、19 仅报告。

KAT 把逐边可学函数折成输入组共享，再保留独立的稠密权重。Marigold 同权重、同单步预算的反例说明出错的可以是初始噪声与时间编码的配对。两条长期增量已分别写入 Ch16、Ch24。原 45 家族与两处实际写书已经独立验收。按新恢复的当期正文补入 Moshi 一项，明确时序主干、同帧残差码与波形渲染的不同代价；本次补入待定点独立复核。机构历史目录与个别工件的确切日期界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 News 回放](https://web.archive.org/web/20240917184913id_/https://openai.com/news/)、[Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)及 [API 日志](https://developers.openai.com/api/docs/changelog)，逐核 o1 的限额更新与 Python v1.46.0。 | 已检查 | SDK 增请求 ID 的本地可观测性，限实际对象和头字段，未给服务追踪契约变化。o1 同核无新的训练或推理证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[09-16 News 邻档](https://web.archive.org/web/20240916144551id_/https://www.anthropic.com/news)、[09-19 邻档](https://web.archive.org/web/20240919181905id_/https://www.anthropic.com/news)与[开发日志](https://platform.claude.com/docs/en/release-notes/overview)、[Python 版本](https://pypi.org/project/anthropic/#history)。 | 已检查 | 可见同期产品/SDK 邻接未给新技术事件；页面只支撑该截面。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[实验室博客第 9 页](https://deepmind.google/blog/page/9/)、[Research 2024 年筛](https://research.google/pubs/?category=2024)、[Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog)，另看具名 Veo 和 Ads 当期公告。 | 受阻 | 年筛 730 条，日级未复原。Veo 是未即时给出的后继产品能力；Ads 已部署使用未披露可采用技术差。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[当窗附近精选归档](https://web.archive.org/web/20240917181045id_/https://ai.meta.com/research/)和 [AI Blog 第 10 页](https://ai.meta.com/blog/?page=10)，加[工程月份归档](https://engineering.fb.com/2024/09/)。 | 受阻 | 完整 FAIR 历史论文目录缺失。具名 LlamaCoder 原文确认此前已发布逾月，是采用案例。 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/page/6/)、[Qwen2-VL 主仓切片](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-17&until=2024-09-19)、[2.5-Coder GGUF 历史](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/commits/main)、[2-VL 72B 历史](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct/commits/main)。 | 已检查 | 2.5 系列原告在下一窗，模型仓写入和公告分开。72B 前日权重与本日说明更新分开。 |
| SRC-DEEPSEEK | [V2.5 官告](https://www.deepseek.com/en/news/deepseek-v2-5/)、[模型历史](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)、[API 日志](https://api-docs.deepseek.com/updates/)、[V2 主干](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-17&until=2024-09-19)。 | 已检查 | 可见权重与 API 变更在邻窗之外，分支结论限所列查询。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[API 窗口邻档](https://platform.kimi.com/blog/posts/changelog)、[官方组织](https://github.com/MoonshotAI)及 [Mooncake](https://github.com/kvcache-ai/Mooncake/commits/main/?since=2024-09-17&until=2024-09-19)。 | 已检查 | 平台可见相邻条目在 08-28、09-30，Mooncake 主干仅代表该切片。 |
| SRC-TENCENT-HUNYUAN | 延续整源停止，本次未访问该源及已知同身份材料。 | 受阻 | 用户明确恢复授权且原件可以正常访问后才恢复。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[现行发布说明](https://docs.z.ai/release-notes/new-released)、[GLM4 主干](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-17&until=2024-09-19)和 [CogVideo #295](https://github.com/zai-org/CogVideo/pull/295)的创建、开发分支工件及合并。 | 受阻 | 旧机构目录未恢复。#295 早期工件和已公开差分按各自证据，主干合并在下一窗。 |
| SRC-BYTEDANCE-SEED | [原论文目录](https://seed.bytedance.com/en/public_papers)、[Blog](https://seed.bytedance.com/en/research)、[组织](https://github.com/ByteDance-Seed)与 [Seed-Music](https://seed.bytedance.com/en/seed-music)具名回查。 | 受阻 | 2024 可见论文 47/52、博客 2/31，不能据目前目录还原当时全部。单独复核已知 Seed-Music 本日后到 demo 和原 arXiv。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆模型历史](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)、[ERNIE 主干日期切片](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-17&until=2024-09-19)。 | 受阻 | 技术索引当期缺失。主干可见记录与产品更新不能当研究目录。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)和[首篇技术稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 有证据的公开记录从 2025 年起。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[技术站](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)与新闻双语第 9/10 页。 | 受阻 | 旧目录止于 2025-02/2024-10，早期海外 Video-01 接入需要同期版本原件。 |
| SRC-ARXIV | [当时公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[本窗早回放](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new)、[晚回放](https://web.archive.org/web/20240918132200id_/https://arxiv.org/list/cs/new)和 DataCite 日期切片。按 [实际主题](../_sources/daily-20240919/SOURCE_EVIDENCE.md#公告和主题停止点)、身份及重要事件筛选。 | 已检查 | 相关正式候选与版本核 exact 原件；公开时间证据不足者仍见 §5。 |
| 表外：[具名机构及工程](https://research.nvidia.com/labs/adlr/NVLM-1/) | [NVIDIA NVLM](https://research.nvidia.com/labs/adlr/NVLM-1/)、[TensorRT 10.4.0](https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/getting-started/release-notes-10/10.4.0.html)、[Microsoft Eureka](https://www.microsoft.com/en-us/research/blog/eureka-evaluating-and-understanding-progress-in-ai/)与 [Mistral Pixtral](https://mistral.ai/news/pixtral-12b/)、[Salesforce SFR-RAG](https://www.salesforce.com/blog/sfr-rag/)和 [HF SQL Console](https://huggingface.co/blog/sql-console)仅核具名工件与时间角色。 | 已检查 | Pixtral 两稿明确在前窗，SFR-RAG 后到文章复用前窗实证。HF SQL Console 官方文章的公开仓合入是本窗事件，静态功能确认与实际应用首次开放分开。 |
| 表外：[Kyutai](https://kyutai.org/blog/2024-09-18-moshi-release/) | 定点核 7 月公开演示、9 月 18 日同期作者仓/原 PDF、较晚正式 arXiv v1。实际 [正文归属记录](../_sources/daily-20240919/SOURCE_EVIDENCE.md#moshi-技术正文归属)。 | 已检查 | 本窗技术正文独立入选，同族早演示和后到 arXiv 收录分开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [归纳头如何分工实现 n-gram 上下文学习](https://arxiv.org/html/2409.10559v1) | 2024-09-18 | 复制候选父位置、选出信息子集与据此匹配分布来自不同组件。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md) |
| [Eureka 将模型升级后的逐样本退步与重复执行分开](https://arxiv.org/html/2409.10566v1) | 2024-09-18 | 跨模型平均分可以掩盖已通过的样本退步，同时同一版本还有重复执行的非确定性。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ASFT 把首选概率和拒绝概率分开约束](https://arxiv.org/html/2409.10571v1) | 2024-09-18 | 偏好比值提高仍可能降低首选序列的绝对似然，目标分别对两边绝对概率施力。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md) |
| [CSKV 按通道压缩并保留原表示近期窗](https://arxiv.org/html/2409.10593v1) | 2024-09-18 | 完整近期 KV 提供精确本地读出，历史按通道低秩重建，不删除旧 token。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [KAT 把独立边函数压成分组输入非线性](https://arxiv.org/html/2409.10594v1) | 2024-09-18 | 各输入组共享可学曲线，再按每条边独立的标量读出，保留稠密权重。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#非线性放在哪里与采用什么参数化) |
| [多候选投机以目标首抽和早停调整草稿树](https://arxiv.org/html/2409.10644v1) | 2024-09-18 | 目标模型掌管已得 root proposal，枝内复用大 mask 切片，全部分支预测低时提早结束草稿。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [贝叶斯 LoRA 分配时分开比较评分与优化器](https://arxiv.org/html/2409.10673v1) | 2024-09-18 | 在稀疏更新预算与后验近似之间，分别换重要度及优化器以定位差额。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MotIF 用全轨迹视觉表征核验机器人任务成功](https://arxiv.org/html/2409.10683v1) | 2024-09-18 | 终态一致的动作也可能失败，轨迹需作为单独评价输入并配保反例。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Playground v3 技术报告解释文字主干与图像扩散的深融合](https://arxiv.org/html/2409.10695v1) | 2024-09-18 | 与消费固定文字 embedding 不同，图像扩散各层读取对齐的 LLM 中间状态并另做视觉 KV 下采样。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [MILO 分开模型协助标注、人审与模型判级](https://arxiv.org/pdf/2409.10702v1) | 2024-09-18 | 模型可先提案、在标注时协助或判级，三个环节要分开计时及对照。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖 `TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md) |
| [N-back 合成反例区分工作记忆任务与通用容量](https://arxiv.org/html/2409.10715v1) | 2024-09-18 | 分别改变有效目标 lag 和干扰，观测受训 attention 选择何处，而不以容量类比作证。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AutoPASTA 把证据选段和注意分数干预分开](https://arxiv.org/html/2409.10790v1) | 2024-09-18 | 提示可找出可能支持段，但仅给模型看摘录与修改内部读出权重是两种干预。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [BAD 把运动时间位置和生成顺序解耦](https://arxiv.org/html/2409.10847v1) | 2024-09-18 | 置换控制预测顺序，同时保留原时间位置用双向可见上下文建模。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [AMEGO 以结构化对象交互和位置片段组织视频历程](https://arxiv.org/html/2409.10917v1) | 2024-09-18 | 把在线生成的对象轨迹和稳定位置段缓存为可按时间查询的两类信号。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Propulsion 只在已有特征坐标加可训练缩放](https://arxiv.org/html/2409.10927v1) | 2024-09-18 | 等适配预算下可比较逐坐标缩放、额外低秩矩阵和保持其他路径冻结。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [上下文听从度随内部答案一致性及证据写法变化](https://arxiv.org/html/2409.10955v1) | 2024-09-18 | 文本风格与模型无证据时的答复稳定性会交互，检索正确不能替代冲突解决。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [TRIM 用问题相关性选视觉 token 并校准接入](https://arxiv.org/html/2409.10994v1) | 2024-09-18 | 选 token 的身份取决于文字与图像的相关度，不能用相同压缩率混同简单池化。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [CAST 分开生成相似描述和跨模态自评](https://arxiv.org/html/2409.11007v1) | 2024-09-18 | 配对同场景图像和文字，校验同一模型对跨模态陈述的一致性。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [量化比较分开模型尺寸、任务与评审器](https://arxiv.org/html/2409.11055v1) | 2024-09-18 | 同内存附近的大低比特模型并非在指令和反幻觉指标上必优。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [KVPruner 用结构裁剪和小量恢复训练交换容量](https://arxiv.org/html/2409.11057v1) | 2024-09-18 | 按块估计可裁特征而不删 token，减少 KV 形状需要恢复训练并重验读出。 2 + 2 + 1 = 5 | 标准完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Promptriever 把逐个查询的相关标准纳入检索训练](https://arxiv.org/html/2409.11136v1) | 2024-09-18 | 同一相关主题的不同指令可使候选文档翻转标签，检索器需要见这种对照。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Semformer 用未来答案监督提前产生训练用计划表示](https://arxiv.org/html/2409.11143v1) | 2024-09-18 | 空占位符与由训练侧未来语义对齐的占位表征不应混作同一变量。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Blind-VaLM 从文本取视觉特征并比较同算力](https://arxiv.org/html/2409.11148v1) | 2024-09-18 | 以文本查像产生的视觉知识不必在每次语言模型训练里重过视觉编码器。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [ISO 在单个 Prefill 的序列内重叠计算与通信](https://arxiv.org/html/2409.11155v1) | 2024-09-18 | 先处理可见前缀，前段通信与后段合法计算重叠，避免只等另一个请求。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md) |
| [UPO 只用不确定度门允许部分自生成偏好进入训练](https://arxiv.org/html/2409.11212v1) | 2024-09-18 | 从同一策略采样的多回答产生偏好时，用奖励置信分开样本使用与策略更新。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [SD-Codec 在可解耦音源和原音重建之间分配码本](https://arxiv.org/html/2409.11228v1) | 2024-09-18 | 混合音源用统一 codec 仍需区分重建质量、按源分离与可控编码。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Kudge 实证韩语评分器的局部弱点](https://arxiv.org/html/2409.11239v1) | 2024-09-18 | 自动裁判的语言熟悉度和通用评分可靠性须分开，坏例不一定从单一平均分中出现。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [RAG 的可答性和归因支持分别验收](https://arxiv.org/html/2409.11242v1) | 2024-09-18 | 同一回答可有引用却不支持，也可在检回不足时因错误拒答或自信补全失分。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [LOLA 的语言路由观察与专家机制分别验收](https://arxiv.org/html/2409.11272v1) | 2024-09-18 | 全局共享稀疏支路有语言相关访问模式，也需要逐语种独立看任务和预算。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [OmniGen 用同一生成主干消费交错文本和图像](https://arxiv.org/html/2409.11340v1) | 2024-09-18 | 一套 attention 可接不同条件，输入角色及不同图像之间的可见性由明确 mask 控制。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Marigold 修正 DDIM 起点再判断是否需要多步](https://arxiv.org/html/2409.11355v1) | 2024-09-18 | 病态少步可能来自 scheduler 与训练入噪不匹配，先固定推理条件再比较蒸馏。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展) |
| [RenderWorld 从多帧图像监督学面向占用的世界状态](https://arxiv.org/html/2409.11356v1) | 2024-09-18 | 在当前观测拟合与未来占用之间分离空间编码、空域损失和时序训练。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [CORE-Bench 把程序复现的答案和执行失败分开](https://arxiv.org/html/2409.11363v1) | 2024-09-18 | 对于授权隔离的复现任务，把安装、超时、文件读取与最终结果错误分别计测。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-WORKFLOW` [Ch81](../../../../books/part-07-agent/81-workflow.md) |
| [OSV 将一致性蒸馏与潜变量判别分开](https://arxiv.org/html/2409.11367v1) | 2024-09-18 | 扩散少步与后段质量恢复不是同一训练目标，判别器可直接消费 latent。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [多样性采样的迭代纠偏受模型和预算约束](https://arxiv.org/html/2409.11378v1) | 2024-09-18 | 给定训练数量，将跨簇覆盖和簇内质量抽样分开，再用前一轮误差重加权。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [NVLM 正稿给出三种视觉接入和 tile 标记控制](https://arxiv.org/html/2409.11402v1) | 2024-09-18 | 视觉 patch 进入 decoder 或通过跨注意力消费，tile 身份和训练成本以受控比较划开。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Phidias 为三维生成显式路由参考视图](https://arxiv.org/html/2409.11406v1) | 2024-09-18 | 保检索参考、跨视图条件交付和重建三个阶段，避免把外部参考相似当生成正确。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [私有训练 checkpoint 聚合增加真实业务形态对照](https://arxiv.org/html/2210.01864v2) | 2024-09-18 | v2 新添 pCVR，给同 DP-SGD 隐私条件下 AUC-loss 与光看均值不同的方差信号。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Murre 新增多跳表检索困难切片和补充对照](https://arxiv.org/html/2402.10666v4) | 2024-09-18 | v4 让单跳漏掉的不同类型有明确统计准则，可分第一跳错与后续 beam 恢复。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [继续学习修订把补充文本是否含可用证据单独检查](https://arxiv.org/html/2404.08707v5) | 2024-09-18 | v5 先评补充语料是否可帮助回答，再与继续训练/指令训练的效果拆开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [布局引导扩充同随机种子下的图质消融](https://arxiv.org/html/2405.14101v2) | 2024-09-18 | v2 涉及注入、目标损失与视觉质量权衡，新增具名基线限定原结论。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [多示例裁判新增位置与选择符号分别交换](https://arxiv.org/html/2406.11629v4) | 2024-09-18 | 把回答次序和选项 ID 当两个处理，隔离投票改善来自哪个变量。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SynDARin 补查生成问答无答案及退化捷径](https://arxiv.org/html/2406.14425v3) | 2024-09-18 | 生成样本的文段、问题、翻译正确性需不同的最小实验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [专家剪枝修订把路由差异扩到 DeepSeek 与 Qwen](https://arxiv.org/html/2407.09590v2) | 2024-09-18 | 相似输出能引出候选剪枝，但共享专家、激活策略和架构选择会改变有效边界。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) |
| [贝叶斯 PEFT 的曲率正则新增真实 cost 对照](https://arxiv.org/html/2402.12220v2) | 2024-09-18 | v2 明确在相同冻结或 LoRA 角色下记录曲率预估开销和后续训练资源。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) |
| [Moshi 的全双工时钟与帧内残差码](https://web.archive.org/web/20240918153828id_/https://kyutai.org/Moshi.pdf) | 2024-09-18 | 时间主干每帧一位置与局部逐码本自回归分责，延迟配置的反例说明可改变哪些码层必须及时交付。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 三种时钟](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#主干位置帧内码层与波形首包是三种时钟) |

## 4. 证据与知识整合

### [归纳头如何分工实现 n-gram 上下文学习](https://arxiv.org/html/2409.10559v1)

§§2.1–3.3、定理 3.6、Table 1。两层带 RPE 的 attention 与带归一化的 FFN 分别学习复制、选取和比较。梯度流保证绑定 n-gram 假设、初始化、足够上下文和分阶段优化。§5.2 Fig.7 联合训练只在一个固定合成设置占优，真实父集系数约 0.6，未像受证阶段极限那样到 1。Ch14 已经把匹配/复制结构和不同任务的归因分开，本稿的形式化命题限合成族。 [N31 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item31)

### [Eureka 将模型升级后的逐样本退步与重复执行分开](https://arxiv.org/html/2409.10566v1)

§§6–7 用同版本重复推理检重复性，并用升级前后逐题标签统计共同成功、进步、回退和不变率，不混成同一个百分比。Kitab、IFEval、MMMU 的条件和分类不同。Microsoft 同日原站发布及 arXiv 正文是一个家族，跨模型构造的理想组合评分不证明存在可部署的单一模型。Ch66 已有评测身份与回归分面。 [N35 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item35)

### [ASFT 把首选概率和拒绝概率分开约束](https://arxiv.org/html/2409.10571v1)

§3.3 Eqs.10–14 将 SFT NLL 与无 reference 的绝对概率对齐合并，§4 的概率平面只说明两个坐标的局部导数，真实共享参数更新未保持坐标独立。§5 Table 2 用同一 Llama3-8B-Instruct 起点对照 DPO、IPO、ORPO，分别使用不同 λ/β 设定，结果依赖各自搜参。GPT-4 裁判的 Arena-Hard 与 MT-Bench 区分度不同，不能把一个分数推出任意初始化不敏感。Ch34 已有 margin 与绝对似然的区别。 [N38 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item38)

### [CSKV 按通道压缩并保留原表示近期窗](https://arxiv.org/html/2409.10593v1)

§2.1 Fig.1 同向写完整近期支路和历史低维支路，prefill 原投影用于 attention，decode 近窗取原 K/V、完整旧窗展开近似 K/V。§2.2 SVD 初始化后以逐层 K/V 重建目标训练。§3 Table 1、附录 Tables 2–5 在 LongChat、Mistral 7B 的三个长上下文任务和不同压缩下区分质量、窗口和 K/V 分配。压缩比不是模型或峰值 HBM 比，重复写入与历史展开需算，不能推出等价或加速。Ch45 压缩状态的生产、读出和精确回退边界已覆盖。 [N48 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item48)

### [KAT 把独立边函数压成分组输入非线性](https://arxiv.org/html/2409.10594v1)

§§4.2–4.4 Figs.2–4 将逐边函数变为输入通道分组的 Safe Padé，再做 dense linear。实验共用分母系数并按组保留分子。初始化用选定输入统计下函数输出二阶矩校准权重。§5.5 Tables 8–10 与 Figs.5–6 分开图像任务、固定 A5000 激活代价和 CUDA/两种 PyTorch 的同函数实现比较。受测 CUDA 虽优于两种 PyTorch，仍慢于常规固定激活。Ch16 已在逐边函数段后写入分组折中，无全 FFN 或语言模型速度外推。 [N49 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item49)

### [多候选投机以目标首抽和早停调整草稿树](https://arxiv.org/html/2409.10644v1)

§§3.1–3.3 两种 MLP 用内部状态或 entropy/top-k 概率预测接受，实测阈值 0.4。fork 内不再扩枝。§4 Tables 1–2 和 Figs.4–6 限单 RTX4090、BF16 target 与 double-precision draft、相同 tokenizer 和有限问答，区分归一接受率、tokens/s 及与 vanilla/MCSD 不同基准。测出的 width 平台点不泛化，目标 verifier 仍负责输出。Ch48 已覆盖草稿预算与验收。 [N57 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item57)

### [贝叶斯 LoRA 分配时分开比较评分与优化器](https://arxiv.org/html/2409.10673v1)

§§III–V 以 IVON 的参数后验统计构造 SNR，也分解敏感度中幅值与方差的影响，Fig.1 和后表按相同来源模型评估 rank 与 GLUE。幅值分量在所测任务强，不能推出真实参数因果重要度或适用于任意适配；比较新评分时需保 IVON 与 Adam 成本的身份。 [N67 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item67)

### [MotIF 用全轨迹视觉表征核验机器人任务成功](https://arxiv.org/html/2409.10683v1)

§§III–V Fig.2、App. Table VI 在单关键点、流和 storyboard 等方式间比较，自动合成配合少量真实轨迹数据；端点任务与动作要求任务的人评、模型比较各自归一。受测良性操作的成功率不能代替物理安全、连续控制或真实长时动作认证。 [N72 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item72)

### [Playground v3 技术报告解释文字主干与图像扩散的深融合](https://arxiv.org/html/2409.10695v1)

技术稿 §§2.1–3 Fig.2 给 Llama3-8B 文字主干及中间层交互，图像部分 Key/Value 的长度在部分层降采样，层位置与有效分辨率要绑定。§§4、6 区分分层 caption、图文自动评价和文本渲染。技术稿晚于早产品 beta，指标与服务基线绑定，没有同条件分离全部设计贡献或证明持久质量。 [N77 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item77)

### [MILO 分开模型协助标注、人审与模型判级](https://arxiv.org/pdf/2409.10702v1)

原 PDF §§3–5 Tables 2–3 比较分类队列与开放回答，八类二元任务准确率仅由 0.963 到 0.965，平均处理耗时另有显著性计算。质检员 rubric 与模型提议具有不同证据角色。更长回答可冗余，人工审计及上下游总费用不由单种 UI 的单位耗时推断。 [N80 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item80)

### [N-back 合成反例区分工作记忆任务与通用容量](https://arxiv.org/html/2409.10715v1)

§§2–4 及 Table 1 对照层/头和 N-back 设置，训练中的注意权重向目标位置集中，且更难条件出现差异。它与任务构造和小型 decoder 配置绑定，选择注意位置与人类认知预算或开放 LLM 的可用上下文长度分开。 [N86 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item86)

### [AutoPASTA 把证据选段和注意分数干预分开](https://arxiv.org/html/2409.10790v1)

§§3–5 对照直接提示、多步提示和选证后注意干预。多次前向、能访问目标 score 和选择错段有独立成本。受测 open-book QA 的答案和证据归属有变化，不能由可操纵的 attention 判定理由是实际生成因果，更不证明错误证据安全。 [N119 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item119)

### [BAD 把运动时间位置和生成顺序解耦](https://arxiv.org/html/2409.10847v1)

方法中的 permutation mask 两种方向条件及辅助随机替换，不把时间标签重排。§4 对比人类运动 token 的 AR、mask 与编辑设置；改变串行依赖、生成预算及数据表征各有费用。只支持 HumanML3D/KIT 的运动与编辑对照，不给视频 diffusion 统一 factorization 或真实物理保证。 [N144 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item144)

### [AMEGO 以结构化对象交互和位置片段组织视频历程](https://arxiv.org/html/2409.10917v1)

§§3.1–3.3 Figs.2–3 用手物交互与实例匹配建轨迹、以自运动和位置信号分段，检索单记忆与时间关系另算。§§4–5 的基准对象、时间检索和检测器误差在固定 egocentric 采集。仅报告过程证据，不能由轨迹重识别推出身份确定、连续视频感知真值或实际执行。 [N179 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item179)

### [Propulsion 只在已有特征坐标加可训练缩放](https://arxiv.org/html/2409.10927v1)

§§2–3、Fig.2 在若干现存线性输出位置作用逐坐标可训参数，冻结原模型并核 NTK 对照的线性化条件。§4 Tables 1–5、Fig.4 区分小模型任务、配置位置和权重/优化器状态。较少可训练数与精度略退的阈值不等任意训练/推理内存省同倍，也不证明净训练速度普适。 [N186 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item186)

### [上下文听从度随内部答案一致性及证据写法变化](https://arxiv.org/html/2409.10955v1)

§§3–4 以多次释义问法并聚类估计内部答案一致性，构造相合与冲突证据，再变叙述风格，匹配多个开放模型及 PopQA/NQ。一致性是操作化代理，成簇误判和合成证据分布都可能改变分组；不能据此断言真实记忆强度、因果或事实判断。 [N199 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item199)

### [TRIM 用问题相关性选视觉 token 并校准接入](https://arxiv.org/html/2409.10994v1)

§3.2 使用 CLIP 图文相似分数，§§4–5 Tables 1–3 比较池化、选 token 和适配，边界是 LLaVA 测试与 V100 batch=1。保留被漏掉的细节、压缩率、对齐训练与 prefill 代价，现证不支持所有问法或少 token 等于高保真。 [N213 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item213)

### [CAST 分开生成相似描述和跨模态自评](https://arxiv.org/html/2409.11007v1)

§§3–4 Table 1/Fig.3 先造相似陈述，再在视觉或文本条件下逐句自评，与输入模态一致性及不同输出次序绑定。自评和外部真实证据并不等价；对照只允许标当前表示失配，不能用高一致性代替人工事实审计。 [N220 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item220)

### [量化比较分开模型尺寸、任务与评审器](https://arxiv.org/html/2409.11055v1)

§§2–4 Tables 1–4 将 GPTQ/AWQ、SmoothQuant 与 FP8 分开，与 7B–405B 受测模型、六类任务和 MT-Bench 读出绑定。较大模型通常有优势，但指令跟随、幻觉分面反向；旧单分与高分饱和评审不判定部署质量。Ch49 已分量化误差与真实运行，证据不授权另一个 workload 的迁移。 [N238 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item238)

### [KVPruner 用结构裁剪和小量恢复训练交换容量](https://arxiv.org/html/2409.11057v1)

§II 方法决定层块配额与非必要通道；§III 的 Wikitext/PTB 及 LoRA 恢复和 A100、3090 同设对照分开。Fig.1 一部分时延/吞吐测试特意禁 cache，不能当实际 KV 复用的端到端速度或把 2 小时恢复当通用成本。 [N240 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item240)

### [Promptriever 把逐个查询的相关标准纳入检索训练](https://arxiv.org/html/2409.11136v1)

§§2.1–2.2 用检索指令和违反该指令的困难负例修改 MS MARCO 配对。§§3–5 Tables 2–5 将 FollowIR、InstructIR 的遵指令变化、无提示 BEIR、受调提示区别。选提示需要额外验证，普通效果接近，不把相关排序或指令的可控性当生成引用有根据。 [N271 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item271)

### [Semformer 用未来答案监督提前产生训练用计划表示](https://arxiv.org/html/2409.11143v1)

方法的前向目标把未来输出压成训练监督的标记表示，推理不读未来标签。受测 GPT2 和固定拓扑图寻路的同分布正控中优于只添 pause，难度与训练成本绑定。没有验证真实规划执行、开放泛化或标记的可解释性。 [N276 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item276)

### [Blind-VaLM 从文本取视觉特征并比较同算力](https://arxiv.org/html/2409.11148v1)

§§3–5 Tables 1–2 把预取/复用特征与 VaLM 对照，8 台 A100 的小模型原平台工时与更大模型或更长训练的同预算对照分开。评估是语言与视觉知识读出的变化，预处理和离线存取有代价，不能推出任意 VLM 或动态画面查询收益。 [N281 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item281)

### [ISO 在单个 Prefill 的序列内重叠计算与通信](https://arxiv.org/html/2409.11155v1)

§3 Figs.1–2 分两段并依赖早块 KV，通信与下一块不同算子可重叠，瓶颈不平用非对称切分或相应配置应对。§4 Table 1 是 4090/A800、30B MHA/70B GQA、batch 1、部分 INT8 的早期比值，绝对时间未披露。§6 NCCL 争用 SM 和小块效率改变净效果，不能当队列 TTFT、服务 P99 或跨硬件保证。Ch37 已有合法依赖和重叠成本。 [N284 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item284)

### [UPO 只用不确定度门允许部分自生成偏好进入训练](https://arxiv.org/html/2409.11212v1)

§§3.1–3.4 Fig.2 使用先训策略、reward 和估计器，按不确定性和差异选择再迭代。§4 Tables 1–4 区分一轮组件消融与跨轮数据，自动评审和奖励数据有共同人口。局部训练曲线不证独立偏好校准、无循环偏差或上线反馈授权。 [N306 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item306)

### [SD-Codec 在可解耦音源和原音重建之间分配码本](https://arxiv.org/html/2409.11228v1)

§III 按音源分配量化表示并联合 resynthesis 与 separation。§IV Tables I–III 在受测语音、音乐、环境声音和合成配合下对照源标签与不同组件。指标和数据组成约束效果，不能推任意真实混合声或据行为输出认证身份。 [N316 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item316)

### [Kudge 实证韩语评分器的局部弱点](https://arxiv.org/html/2409.11239v1)

§§3–6 以韩语人注 pointwise/pairwise，评 20 个裁判，区分英文评分能力的统计关联、本地事实/文化/混用语言失败。回归不是能力因果；20 模型与 5,012 人注样本限定结论。Ch66 已有评审器人群、证据类型及拒绝边界。 [N324 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item324)

### [RAG 的可答性和归因支持分别验收](https://arxiv.org/html/2409.11242v1)

§§2–4 分离给定文档不含必需证据、生成语义和引用归因，用可答/不可答的构造样本训练 Trust-Align。§6 Tables 2–5 分别核 ASQA/QAMPARI/ELI5、参考拒答比例与 ExpertQA 迁移。受测分数依赖检索器、问题和合成标签，不能签全量事实性或开放世界拒答校准。 [N327 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item327)

### [LOLA 的语言路由观察与专家机制分别验收](https://arxiv.org/html/2409.11272v1)

§§3–5 基于交替稀疏层、训练语料和受测语言分布计算专家选择，评估 active 参数、tokens 与多语任务。专家访问和系谱分组的关联受数据/脚本相关影响，不是专家具独占语言能力的因果证明，也不把训练语种数当评价覆盖。 [N343 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item343)

### [OmniGen 用同一生成主干消费交错文本和图像](https://arxiv.org/html/2409.11340v1)

§§2.1–2.2 以统一 Transformer 处理 token、时间和多幅 VAE latent，在条件/生成区域配不同 attention mask；§3 的 X2I 任务构造和 §4 GenEval、混合提示是不同证据。早作者仓只有简介与样图，架构/训练/eval 原件来自本窗 v1；不认早建库具备未开的模型或无限制组合能力。 [N376 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item376)

### [Marigold 修正 DDIM 起点再判断是否需要多步](https://arxiv.org/html/2409.11355v1)

§§3.2、4–6 与 Fig.5/Tables 1–4 分开旧 timestep 列表、同权重从 T 启动的修补、确定性无噪声任务微调。同一 4090 对 576×768 单图与原多步、多集成配置的倍率属于该比较；正常估计、随机性与多任务开放生成不是同一评价。Ch24 已在时间网格段接入首 time embedding 与实际初态的配对检查。 [N378 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item378)

### [RenderWorld 从多帧图像监督学面向占用的世界状态](https://arxiv.org/html/2409.11356v1)

§III Figs.1–2 用图像监督构造占用表征并让 air mask VAE 聚焦非空，再预测未来状态。§IV 的数据、预测/规划评价和空域消融限 NuScenes 的既定轨迹。不能把 proxy occupancy 或规划指标用作真实三维身份、通用交互或闭环驾驶安全证据。 [N379 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item379)

### [CORE-Bench 把程序复现的答案和执行失败分开](https://arxiv.org/html/2409.11363v1)

§§2–4 Tables 2–5 从 90 个公开 capsule 建三档 270 任务，通过文本/视觉回答、依赖安装与限制环境比较基线。分档并不覆盖供应链安全或开放执行，限定到非生物或医学操作的通用容器可复现证据和权限门；现有 Ch81 的执行/结果语义可容纳。 [N384 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item384)

### [OSV 将一致性蒸馏与潜变量判别分开](https://arxiv.org/html/2409.11367v1)

Figs.1、3–4 的初段采用潜空间对抗与回归损失，判别不先解码 latent；第二阶段再引一致性蒸馏，仍使用对抗支路。Tables 1–2 在 OpenWebVid-1M 同协议看 1 步、进一步细化与不同分支消融；1 步 FVD 好过所比 8 步方法仍落后所比 25 步 SVD。训练代价、失败及真实视频体验不由 FVD 或少步推出。 [N387 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item387)

### [多样性采样的迭代纠偏受模型和预算约束](https://arxiv.org/html/2409.11378v1)

§2 给出静态选择与迭代，§§3–4 Tables 2–3 在相同 10K 样本预算比较簇采样及打分策略，跨 Llama/Mistral 的迁移源范围有限。额外训练、质量打标与重复采样计费，不能把所选子集当独立通用最优。 [N394 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item394)

### [NVLM 正稿给出三种视觉接入和 tile 标记控制](https://arxiv.org/html/2409.11402v1)

§§4.1–4.5 Tables 1–3 在共同视觉 encoder 上比较 decoder-only、跨注意力与混合路线；单维 tile 编号对 OCR 的收益与批吞吐、文本任务和数据混合分开。NVIDIA 项目页仅有日期级发布口径与概述，主稿给逐项对照；首权重/训练仓为之后事件。模型方能力判断、专用硬件和确切辨别条件不外推。 [N403 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item403)

### [Phidias 为三维生成显式路由参考视图](https://arxiv.org/html/2409.11406v1)

§§3.1–3.5 Figs.2–3 先以参考增强多视图 diffusion 及动态路由，再重建稀疏视图。§4 Tables 1–3 的受测参照、用户判断和消融限样本；参考错误或未知视角仍需检测，没有可靠真实几何或对象身份的保证。 [N407 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item407)

### [私有训练 checkpoint 聚合增加真实业务形态对照](https://arxiv.org/html/2210.01864v2)

对比 v1 已有 checkpoint 聚合和单轨 DP 不确定度。v2 §§4.1、4.5 Table 6 在专有 pCVR 数据以样本级 ε=6、δ=1/n、控制的 DP-SGD 比较不同训练/推理聚合，只给相对 AUC-loss 均值、标准差。未披露数据，复现、推断权限、其他目标和隐私组合均不能由该增量推出。 [R476 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item476)

### [Murre 新增多跳表检索困难切片和补充对照](https://arxiv.org/html/2402.10666v4)

对比 v3 同源 removal/beam、Table 4 组件对照和 v4 §§4.4–4.5 Fig.3 与 Appendix K–N。新诊断直接区分不同漏检原因，并补首跳整理问题的对照。SpiderUnion/BirdUnion complete recall 与 SQL 执行各有分母，合成诊断与实际运行仍分开，不改原机制分数；v5 是后报修订。 [R528 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item528)

### [继续学习修订把补充文本是否含可用证据单独检查](https://arxiv.org/html/2404.08707v5)

对照 v4 的多轮自改和现有消融，v5 App.B Table 2 新增补充语料有无实际助益的验证，App.F Table 6 分开继续预训练与指令数据。开放词题和训练泄漏仍取决于给定取样与凑证条件，不能把该诊断、评审或同源生成作为模型学到新知识的绝对证明。 [R556 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item556)

### [布局引导扩充同随机种子下的图质消融](https://arxiv.org/html/2405.14101v2)

相对 v1 已有 BoxDiff、MultiDiffusion 与 Stable Diffusion 的比较和同一注入框架。v2 §§5.2–5.3 Tables 1–2/Fig.5 加入 Chen et al. 避免只与少量同型比，并扩不同 seed 的原条件复核。固定 200 图代理 contrast/saturation 与图文符合、人工意图分开，有限增加对照不授权任意盒布局质量。 [R570 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item570)

### [多示例裁判新增位置与选择符号分别交换](https://arxiv.org/html/2406.11629v4)

v3 已有多示例与位置交换。v4 §§2.3、3.4/Figs.7–9 额外测仅选符号和交换答案—符号绑定，对 GPT-4o 合并两种交换，仍依赖该任务和多示例选择。更多 shots 增 token 且非单调，不能给自动评审的全局去偏或建立真值。 [R579 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item579)

### [SynDARin 补查生成问答无答案及退化捷径](https://arxiv.org/html/2406.14425v3)

相对于 v2 问答生成流程，v3 Table 2 新增人工核定的筛前、筛后无答案成因。Table 3 的 XLM-R 单问题/单文段检查与主要 few-shot 设定在 v2 已有，保作背景对照。有限英文/亚美尼亚语与抽样人评仅给管道质量，不推出别的语料或训练方数据权利。 [R587 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item587)

### [专家剪枝修订把路由差异扩到 DeepSeek 与 Qwen](https://arxiv.org/html/2407.09590v2)

对比 v1 Mixtral 两种规模及既有图/相似度。v2 §§4.3–4.6、Figs.4–6 补 DeepSeek-MoE-16B、Qwen2-57B-14A 和专家访问分析；用于候选配比的 C4 样本与被测任务按原条件。专家相似或访问频率不是统一路由因果，有限模型不足以批准任意压缩。 [R604 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item604)

### [贝叶斯 PEFT 的曲率正则新增真实 cost 对照](https://arxiv.org/html/2402.12220v2)

v1 已有 EWC、KFAC/EKFAC 和语言及语音，不重复整套方法。v2 §V-D Table IV 补不同曲率近似的显存/计算成本，对照估计样本多少，预测状态另由同规格读出。局部曲率和更小预训练损失不证明通用少遗忘或足以替代 rollback。 [R681 原榜](https://web.archive.org/web/20240918041328id_/https://arxiv.org/list/cs/new#item681)

### [Moshi 的全双工时钟与帧内残差码](https://web.archive.org/web/20240918153828id_/https://kyutai.org/Moshi.pdf)

[7 月 3 日作者演示](https://kyutai.org/blog/2024-07-03-meet-moshi/)已有持续听说与集成转录的产品行为，技术细节与代码当时明确留待公开。9 月 18 日的 [发布记录](https://kyutai.org/blog/2024-09-18-moshi-release/)、同期作者仓和精确原 PDF 给出新的可核实现和实验边界。原文 §§3.4.1–3.4.3 把一帧内的多个语音码层折到时序主干的单个位置，再由较小的 Depth Transformer 依次产生该帧码层；训练时共同建模用户和助手音频；正常推理使用实际用户流，只采样助手的文字和音频，无需先等待整句转录经独立 TTS。帧内残差自回归与波形解码仍占预算。

§5.3 Tables 5–6 显示，逐码层采用更长错位时，局部深度 Transformer 的困惑度优势较小；把多层压在较短时间窗里时，对受测配置才更重要。不同延迟建模不同条件分布，不能直接以困惑度排序，因而另用 Whisper 转录给评测文本模型和看输出长度。最终 12.5 Hz 下的理论 160 ms 与摘要作者报告约 200 ms 实际体验都没有给任意网络、并发或用户打断的 SLO。现有 Ch24 的三时钟论点能承载上述分责，维持原书。较晚 [arXiv exact v1](https://arxiv.org/pdf/2410.00037v1) 为同核心正文，时间和实际文件对读见 [原始记录](../_sources/daily-20240919/SOURCE_EVIDENCE.md#moshi-技术正文归属)。

## 5. 缺口与下一步

**本窗终态保留项。** 下列保留不用于正面证据、Books 或无遗漏断言，材料到达后仅定点重开受影响范围。

- Google Research、FAIR、Z.ai 与 ERNIE 的当期日级论文及技术发布目录不全。具名材料均按独立日期或证据范围处理。取得来源的同期原目录，或具名且公开日期已锁定的正文后，仅重开受影响来源区间。
- Seed 的历史论文 47/52、博客 2/31。MiniMax 现有双语目录早界晚于本窗，海外视频产品与接入工件并不共享当前页面日期。恢复须拿到同日目录或能确认公开日期的具名原稿或接口。
- 如能取到早仓项目技术正文、当时可公开读到的正文快照或精确平台事件，分别恢复 [特定同核与工件争议](../_sources/daily-20240919/SOURCE_EVIDENCE.md#具体机构和工程工件) 中未判同早技术首发的范围。现有 arXiv 榜的版本、可见差分及已有接受证据不由当前页面状态代换。
- 腾讯混元整源及已明确停止的 OpenReview 身份保留停止。等用户授权恢复或责任方给出授权同期原件且正常可访问时再定点恢复。

## 6. 复核

复核者：/root（非作者）

结论：通过

独立核对目标日两份原榜与外部日期角色，37 个新家族逐项核方法及主要评价，所有重要修订对读相邻精确版本。核实窗内 NVLM 原论文、Eureka 的跨渠道去重，抽查 Pixtral 和 SFR-RAG 的前日角色、Qwen 物体与 PR、CogVideo 创建及合并的日界，保代码、页面、权重和服务的不同公开范围。复核了关键撤回、重合标记、纠错及修订信号，以及题域、时期和重复的代表排除。纠正实体遗忘 v3 的替换/覆盖证据已在 v2，关闭重复修订。纠正 OSV 两阶段及 SynDARin 的旧对照归属。普通排除未重复逐项重读，保留项不采为完整覆盖。

Ch16 独立检查 exact v1 共享函数与稠密读出、A5000 固定形状，实际仅新增一段，index `376623077cf4868ebd510145bc9b2df463be577b` 相同。Ch24 对照原文 §3.2、Fig.8 和附录 Table 7，保同权重同一步数与另一路确定性训练，实际仅新增一段，原相邻段含前日报告改动保留，index `253632229bdf4856c88ab1f7a4a1d5e14f3795c6` 相同。V3、相对链接与 Git 空白检查通过。

后续定点复核 Moshi，保原 45 项验收。核作者公开记录和实收 09-18T15:38:28Z 的 2,911,771 B PDF，SHA-256 `73e9b6ad60b238028669a1422e15568e8506ad32a02c70c62e556405ade13100`。对读 §§3.4.1–3.4.3、5.3/Tables 5–6 与后来 arXiv 版核心相同。按第一份实质技术原稿归 09-18，排除产品早演示与晚榜重复，核真实用户流、帧内 AR、12.5 Hz、160 ms 理论值及作者 200 ms 体验的边界。Ch24 三时钟段实际已有覆盖；此次无书稿写入。复核后全日 46 项。
