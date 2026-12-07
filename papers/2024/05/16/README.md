# Daily Research — 2024-05-16

**规范：** V3
**窗口：** 2024-05-15 ～ 2024-05-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:08:25+08:00

## 1. 结论

DCMHA 在每个可见位置对上重组已有 heads。按 Q/K 共享条件项与按组并行能管住额外开销，但不消除 token 对或缓存责任。PaliGemma 公开实现把 SigLIP 软 token、文字 prefix 和后缀读出作为明确接口。Gemini I/O 将 Flash 蒸馏、1M 公共预览及 2M Pro 私邀分别披露，早期 Flash Preview 在另一时间。VSP-LLM 勘误把误报的 LRS3-T 翻译结果换成实际 MuAViC。重算表、读者来源和任务边界须一起切换。

同期三个栏目共 599 个去重身份，是宽发现面。合计 52 个家族，其中 28 深入、24 标准、15 个重要修订。Books 已在 Ch15 整合该有条件机制，其他覆盖位置及来源保留见 §4–5，整日报已通过独立验收。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 对照 GPT-4o、5 月 14 日组织公告与后到 5 月 16 日产品。核 [PyPI](https://pypi.org/pypi/openai/json) 四个邻接发行和 [1.30.1 标签](https://github.com/openai/openai-python/releases/tag/v1.30.1)。 | 受阻 | 1.30.1 首工件本窗且只变 CI。组织公告不计技术。近邻旧 Research 回放未闭历史日级全表。 |
| SRC-ANTHROPIC | [05-14 18:21:16Z 同窗 Research](https://web.archive.org/web/20240514182116id_/https://www.anthropic.com/research) 实读精选与研究段，旧长期可见 05-01 和 April Circuits。 [SDK PyPI](https://pypi.org/pypi/anthropic/json) 及标签前后精确比较。 | 已检查 | 0.25.9 列本窗。0.26.0 首文件已在次日之后。门户只支持实际可见的正文段。 |
| SRC-GOOGLE-AI | [May 2024 Research](https://research.google/blog/2024/05/)、[DeepMind p4](https://deepmind.google/research/publications/page/4/)、[p5](https://deepmind.google/research/publications/page/5/) 与 [News p9](https://deepmind.google/blog/page/9/)，两篇 I/O 同期回放、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 和 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)、PaliGemma 原工程及官方 TPU 文章。 | 受阻 | 已证 I/O 窄事件。Med-Gemini 为临床范围。Research/DeepMind 旧研究目录仍不能充分确认历史日粒度。SynthID 有同时期原方演示及原文回放。 |
| SRC-META-AI | [同窗 FAIR Research 原件](https://web.archive.org/web/20240515023555id_/https://ai.meta.com/research/)、[工程 May](https://engineering.fb.com/2024/05/)、Llama3/Cookbook 主仓有限日查询、#134/191/207/499/500/512/514 原 PR 或 patch 和 public archive。 | 受阻 | 确认 #514 独立改变测量，其他同核/文档/样例见旁证。完整 FAIR 历史日期发布清单尚缺。 |
| SRC-QWEN | [官方 p7](https://qwenlm.github.io/page/7/) 从 05-11 Qwen-Max-0428 查到 04-25 Qwen1.5-110B，[迁移后的 Qwen1.5 历史](https://github.com/QwenLM/Qwen3/commits/?since=2024-05-14T16%3A00%3A00Z&until=2024-05-15T15%3A59%3A59Z)返回一条旧日文档。 | 已检查 | 能定位的代码是 LLaMA-Factory 链接说明，原时钟早于本窗且无新机制。 |
| SRC-DEEPSEEK | [官方](https://www.deepseek.com/)及 [API 更新日志](https://api-docs.deepseek.com/updates/) 至 05-17。[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 和 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)具名时间限窗查询，返回均为空。 | 已检查 | 当前发布日志不含更早 API 目录，未把空仓库切片当历史全量。 |
| SRC-MOONSHOT | [平台更新记录](https://platform.kimi.com/blog/posts/changelog) 在 04-30 和 05-29 之间无已知日条，[官方组织](https://github.com/orgs/MoonshotAI/repositories) 内限定长上下文和工具材料，旧 Blog 域窗内 CDX 空。 | 受阻 | 旧目标日研究目录与版本正文未恢复。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源以及已确认同身份。原榜 #267 仅记录身份。 | 受阻 | 仅在用户明示解除相应停源后恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布](https://docs.z.ai/release-notes/new-released)、[新闻 p3](https://www.zhipuai.cn/zh/news?page=3)，ChatGLM3/CogVLM 主仓日切片，火山方舟 05-15 GLM3-130B 行。 | 受阻 | ChatGLM3 #1212 的 Git clock 对到前一日 BJT。火山入驻只证渠道角色。本窗原厂 Research 历史目录未恢复。 |
| SRC-BYTEDANCE-SEED | [论文/博客](https://seed.bytedance.com/en/public_papers)及年度 API 四页，论文 19/18/10/0、Blog 2/0/0/0。核对[主论坛](https://www.volcengine.com/event/force-2405)和[产品历时](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 豆包/方舟当窗事件已分清。年度 API 可见 47/52、2/31，尚缺余页。 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)、[千帆时序 5 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[仓库](https://github.com/PaddlePaddle/ERNIE)及 SDK 目标时段。 | 受阻 | 05-16 长上下文条目留次日报告，本窗主仓/SDK 无命中。历史 Blog 2024-05-15 日段未恢复。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和[原项目](https://github.com/XiaomiMiMo/MiMo)的 2025 首代公开记录。 | 不适用 | 早于该项目存在。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术](https://agent.minimax.io/docs/techblog)与双语 News 数据入口 p8/9/10 各 6/5/0，GitHub 组织。 | 受阻 | p9 实际终止，英文末条 2025-02，中文 2024-10，2024-05-15 旧目录不全。 |
| SRC-ARXIV | [原榜 A](https://web.archive.org/web/20240515050554id_/https://arxiv.org/list/cs/new)与[原榜 B](https://web.archive.org/web/20240515121422id_/https://arxiv.org/list/cs/new)，完整三栏 293/60/246 去重 599。目标 registered DataCite 825、OAI 383 作辅助，两者不计入候选。[筛面记录](../_sources/daily-20240516/SOURCE_DISCOVERY.md)。 | 已检查 | New、Cross 和 Replacement 按主题、实际时间与精确版本，N267 仅身份，原件受限项见 §5。 |
| SRC-MLCOMMONS | 原榜 R501 触发，查看 [原始官方 0.5 说明](https://mlcommons.org/2024/04/mlc-aisafety-v0-5-poc/)及 [arXiv v1](https://arxiv.org/html/2404.12241v1)→[v2](https://arxiv.org/html/2404.12241v2) 的防御评测范围差额。 | 已检查 | 本日改作者及说明，未核得独立新 suite、当前规则合同或新评分实验。仅限研究评测边界，不读取操作性材料。 |
| 表外：[JetBrains](https://blog.jetbrains.com/blog/2024/04/04/full-line-code-completion-in-jetbrains-ides-all-you-need-to-know/) | 只核 N250 同族较早产品语义、2023.3 说明与本日论文的成本对照。 | 已检查 | 产品先前可用，本窗原稿提供本文作者检验的端侧实现对照。 |

[来源、原榜与筛选证据](../_sources/daily-20240516/SOURCE_DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Gemini 1.5 I/O 技术披露与 API 差额](https://web.archive.org/web/20240514195557id_/https://blog.google/technology/ai/google-gemini-update-flash-ai-assistant-io-2024/) | 2024-05-15 | 将 Flash 的 Pro 蒸馏、两类上下文预览与客户端并行工具提议分开。不同事件不反推出架构细节。 2+2+2=6 | 深入完成 | 仅报告 · 原厂披露与预览渠道限制 |
| [PaliGemma 初代公开实现](https://github.com/google-research/big_vision/pull/103) | 2024-05-15 | 用 SigLIP 软 token 和输入文字作可双向读取的块，把通用语言模型解码和分割/定位输出消费规则接上。 2+2+2=6 | 深入完成 | 已有覆盖 · MULTIMODAL-REPRESENTATION · [多模态表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [Trillium 公开硬件配置](https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus) | 2024-05-15 | 把单芯片峰值、HBM 容量/带宽、片间链路和 pod 规模拆开看。 1+2+2=5 | 标准完成 | 仅报告 · 厂商峰值规格与未来可用性 |
| [豆包与方舟 2.0 对外交付](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) | 2024-05-15 | 将面向企业的 Pro 4/32/128K 和专门 functioncall 版本作为显式路由约束。 1+2+1=4 | 深入完成 | 仅报告 · 可选接口和版本事实 |
| [Anthropic Python 0.25.9](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.25.9) | 2024-05-15 | 响应联合类型用事件 type 辨别，有类型的输入和一般映射归为同一个兼容通道。 1+2+1=4 | 深入完成 | 已有覆盖 · AGENT-TOOL-CALLING · [工具调用](../../../../books/part-07-agent/78-tool-calling.md) |
| [Llama Recipes #514 计量 tokenizer](https://github.com/meta-llama/llama-cookbook/pull/514) | 2024-05-15 | 两条 vLLM benchmark 脚本将本地计量 tokenizer 路径绑定请求配置中的模型路径。 1+2+2=5 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [评估对象绑定](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [SynthID 文字与视频扩展](https://web.archive.org/web/20240514202650id_/https://blog.google/technology/ai/google-responsible-ai-commitment-update/) | 2024-05-15 | 在两种生成流写入可检测标记，按实际产品覆盖、内容长度和独立读取角色分开验。 2+2+2=6 | 深入完成 | 已有覆盖 · PLATFORM-SECURITY · [安全与来源](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [People cannot distinguish GPT-4 from a human in a Turing test（2405.08007v1）](https://arxiv.org/html/2405.08007v1) | 2024-05-15 | 在人机各自对话、同一五分钟到期规则下比较人类判定与置信，衡量身份误辨而非推理能力。 2+2+2=6 | 标准完成 | 仅报告 · 固定互动时长、提示人口与二元误判目标 |
| [PHUDGE（2405.08029v1）](https://arxiv.org/html/2405.08029v1) | 2024-05-15 | 本地小裁判的可扩展性须和标签来源、泄漏与人类不同维度的一致性分开。 2+2+2=6 | 标准完成 | 仅报告 · 训练评分源与人评对照有限 |
| [CLIP-filtering 与数据覆盖效应（2405.08209v1）](https://arxiv.org/html/2405.08209v1) | 2024-05-15 | 按过滤门槛对比保留比例和类别代理，揭示改善平均相似度也会改变样本可见范围。 2+2+2=6 | 深入完成 | 仅报告 · 源数据审计与代理偏差 |
| [Data Valuation with Gradient Similarity（2405.08217v1）](https://arxiv.org/html/2405.08217v1) | 2024-05-15 | 用固定目标梯度近似样本对目标训练的贡献，区分排序估计与实际删数据实验。 2+2+2=6 | 标准完成 | 仅报告 · 有限目标损失、数据配置及估计口径 |
| [Dense Blob Representations（2405.08246v1）](https://arxiv.org/html/2405.08246v1) | 2024-05-15 | 将对象位置与文字绑定为条件，分别检查对象存在、数目、空间关系与编辑失败。 2+2+2=6 | 标准完成 | 仅报告 · 受限组合布局与空间评价 |
| [SpeechVerse（2405.08295v1）](https://arxiv.org/html/2405.08295v1) | 2024-05-15 | 冻结两端主干后分开比较多任务训练、课程和 prompt 对各语音输出的有效性。 2+2+2=6 | 标准完成 | 仅报告 · 单 FlanT5 和受测任务分布 |
| [SqueezeTime（2405.08344v1）](https://arxiv.org/html/2405.08344v1) | 2024-05-15 | 把时间轴移到通道以复用 2D 路径，再按独立时序读出补回顺序区分。 2+2+2=6 | 标准完成 | 仅报告 · 移动视频分类的固定资源对照 |
| [Seal-Tools（2405.08355v1）](https://arxiv.org/html/2405.08355v1) | 2024-05-15 | 把工具 schema 和实例独立构造，用严格单/多工具、嵌套关系分别评分。 2+2+2=6 | 标准完成 | 仅报告 · 可控模拟任务与严格序列评分 |
| [Principled SAE Evaluations（2405.08366v1）](https://arxiv.org/html/2405.08366v1) | 2024-05-15 | 以监督词典作为任务内参照，分开重建、必要性、可操控性与特征遮蔽。 2+2+3=7 | 深入完成 | 已有覆盖 · WORLDVIEW-REPRESENTATION · [从内部读数到机制证据](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从内部读数到机制证据) |
| [HuBERT 预训练的中间层目标（2405.08402v1）](https://arxiv.org/html/2405.08402v1) | 2024-05-15 | 改变监督特征来自哪一层，再分别分析不同层与声学/语义表征的关系。 2+2+2=6 | 标准完成 | 仅报告 · 一个语音骨干及两类分析数据 |
| [Online Experiment Metric Computation（2405.08411v1）](https://arxiv.org/html/2405.08411v1) | 2024-05-15 | 将指标位切片、用户分桶和实验人群筛选分开，减少传统逐条聚合的访问代价。 2+2+2=6 | 标准完成 | 仅报告 · 固定指标分布、位宽和生产系统布局 |
| [Online/Offline Alignment Gap（2405.08448v1）](https://arxiv.org/html/2405.08448v1) | 2024-05-15 | 同 KL 比较在线/离线策略并用固定流重放，检验覆盖、离线质量、配对准确和生成之间的分离。 2+2+3=7 | 深入完成 | 已有覆盖 · TRAIN-RLHF · [后训练证据与代理](../../../../books/part-04-training-system/31-rlhf.md) |
| [Temporal Generalization Evaluation（2405.08460v1）](https://arxiv.org/html/2405.08460v1) | 2024-05-15 | 把偏向较新文本的似然与真正已知时点后的预测能力设为两个测量目标。 2+2+2=6 | 标准完成 | 仅报告 · 采样日期与访问能力有限 |
| [Sparse MTTKRP（2405.08470v1）](https://arxiv.org/html/2405.08470v1) | 2024-05-15 | 通过输出归属和张量重映射减少跨块中间写入，并记录偏斜分组的并行代价。 2+2+2=6 | 标准完成 | 仅报告 · 稀疏张量分解工作负载 |
| [DCFormer / DCMHA（2405.08553v1）](https://arxiv.org/html/2405.08553v1) | 2024-05-15 | 在保留每条 query–key 边时条件化混合 head 分数或权重，改变输出投影前的可组合关系。 3+2+2=7 | 深入完成 | 整合 · MODEL-MULTI-HEAD-ATTENTION · [Ch15 固定输出混合与扩大匹配空间](../../../../books/part-02-model/15-multi-head-attention.md#固定输出混合与扩大匹配空间是相反的预算选择) |
| [Thinking Tokens in LSTM（2405.08644v1）](https://arxiv.org/html/2405.08644v1) | 2024-05-15 | 把不发出自然文本的计算步显式放进有循环状态的模型，把效果与步数开销同时计价。 2+2+2=6 | 标准完成 | 仅报告 · 单层 LSTM、训练文本与预算限定 |
| [Threshold Selection for NN Monitoring（2405.08654v1）](https://arxiv.org/html/2405.08654v1) | 2024-05-15 | 按阈值拟合人群和错拒/漏放代价分开验证，AUC 不能代替本运行点。 2+2+2=6 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [排序、概率校准与放行阈值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Audio JEPA Design Choices（2405.08679v1）](https://arxiv.org/html/2405.08679v1) | 2024-05-15 | 分别测上下文时长、目标遮蔽位置与遮蔽结构，检验视觉 JEPA 的默认是否适合声音。 2+2+2=6 | 标准完成 | 仅报告 · 声学特征及受测线性评价 |
| [JetBrains Full Line Code Completion（2405.08704v1）](https://arxiv.org/html/2405.08704v1) | 2024-05-15 | 本地 cache 可节省候选生成时间，语法与非空候选验收应由 IDE 按同一前缀保留。 2+2+2=6 | 标准完成 | 仅报告 · 既有产品后到技术报告及设备人口 |
| [Associative-memory Scaling Model（2405.08707v1）](https://arxiv.org/html/2405.08707v1) | 2024-05-15 | 用明确结构假设分离样本记忆与输出泛化，记录近邻距离机制需要什么证据。 2+2+2=6 | 标准完成 | 仅报告 · 关联记忆模型假设及激活代理 |
| [Reinformer（2405.08740v1）](https://arxiv.org/html/2405.08740v1) | 2024-05-15 | 先从离线支持内估最大可达回报，再用估值条件化动作，把目标任意抬高与可拼接轨迹区分。 2+2+2=6 | 标准完成 | 仅报告 · D4RL 模拟与离线数据覆盖 |
| [Hierarchical GPU Resource Partitioning（2405.08754v1）](https://arxiv.org/html/2405.08754v1) | 2024-05-15 | 将芯片级切分与子实例内配额分开比较，照实测轮次估计共置收益和公平反侧。 2+2+3=7 | 深入完成 | 仅报告 · 同机 GPU 并发及工作负载限定 |
| [Generative Intent Resolution Evaluation（2405.08760v1）](https://arxiv.org/html/2405.08760v1) | 2024-05-15 | 给自然生成回答增加同 literal 和 intended answer 的独立评价，避免只据多选题推意图成功。 2+2+2=6 | 标准完成 | 仅报告 · 人口、judge 和文本反事实限定 |
| [EfficientTrain++（2405.08768v1）](https://arxiv.org/html/2405.08768v1) | 2024-05-15 | 将低频裁剪、数据增强和训练预算的联动改到可选择的曲线，承接早期同族。 2+2+2=6 | 深入完成 | 仅报告 · 视觉骨干训练成本与数据输入更新 |
| [CinePile（2405.08813v1）](https://arxiv.org/html/2405.08813v1) | 2024-05-15 | 对跨时理解、视觉描述和选择题干扰项作独立诊断，保不同题目需要的证据。 2+2+2=6 | 标准完成 | 仅报告 · 人工/自动模板与短片选样限定 |
| [Cluster Masking for Vision-Language Pretraining（2405.08815v1）](https://arxiv.org/html/2405.08815v1) | 2024-05-15 | 遮蔽时保持空间语义结构，与同一输入预算下独立随机删 patch 比对。 2+2+2=6 | 标准完成 | 仅报告 · CLIP 数据、保留比例与训练协议 |
| [AdaKD（2405.08019v1）](https://arxiv.org/html/2405.08019v1) | 2024-05-15 | 按各样本在相应教师下的损失分配蒸馏权重，训练进度调节软硬目标配比。 2+2+2=6 | 标准完成 | 仅报告 · 两组教师学生配置与训练调度 |
| [Feature Expansion and enhanced Compression（2405.08038v1）](https://arxiv.org/html/2405.08038v1) | 2024-05-15 | 扩展表征再压回目标形状，以跨新旧组的混合样本隔离类增量的保留约束。 2+2+2=6 | 标准完成 | 仅报告 · 跨组配对、固定回放容量 |
| [Federated contribution allocation instability（2405.08044v1）](https://arxiv.org/html/2405.08044v1) | 2024-05-15 | 在任务保持不变而聚合器变化时，分开预测收敛与各客户端的归因稳定性。 2+2+2=6 | 标准完成 | 仅报告 · 参照数据访问与联邦归因 |
| [DeVOS（2405.08715v1）](https://arxiv.org/html/2405.08715v1) | 2024-05-15 | 从首帧 mask 初始化，短时跟踪以光流和可学习语义偏移共同选择跨帧采样位置。 2+2+2=6 | 标准完成 | 仅报告 · 良性视频和估计器条件 |
| [Distributed DP-Helmet（2211.02003v2）](https://arxiv.org/html/2211.02003v2) | 2024-05-15 | 支持一种另外受约束的本地分类头，再按诚实噪声和共用表示分别核隐私约束。 重要修订，不重复评分 | 深入完成 | 仅报告 · 单层分类与形式邻接条件 |
| [AxoNN 节点拓扑与通信模型（2305.13525v3）](https://arxiv.org/html/2305.13525v3) | 2024-05-15 | 将各 collective 的组布局和有效带宽分开估计，对比分组配置预测偏差。 重要修订，不重复评分 | 深入完成 | 仅报告 · 拓扑模型的有限验证增量 |
| [Pipit 并行 trace（2306.11177v2）](https://arxiv.org/html/2306.11177v2) | 2024-05-15 | 新增按 GPU 和并行工作负载分开的轨迹比较，计入统计查询范围。 重要修订，不重复评分 | 深入完成 | 仅报告 · trace 数据可用性与静态指标角色 |
| [RealFill（2309.16668v2）](https://arxiv.org/html/2309.16668v2) | 2024-05-15 | 用多见证图像补全与新增经典几何/生成基线区分不同类型的编辑质量。 重要修订，不重复评分 | 深入完成 | 仅报告 · 稀少所收场景、候选筛选和再评估边界 |
| [Hierarchical Side-Tuning（2310.05393v3）](https://arxiv.org/html/2310.05393v3) | 2024-05-15 | 新增侧支配置、尺度适配与 Meta-Register 同条件对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 容量与结构变更的受限对照 |
| [I2V-Adapter（2312.16693v3）](https://arxiv.org/html/2312.16693v3) | 2024-05-15 | 为既有首帧条件方法增加独立小型多人比较，分开自动分与人对外观、运动的判断。 重要修订，不重复评分 | 深入完成 | 仅报告 · 特定冻结视频底座与受测采样 |
| [ParEval（2401.12554v3）](https://arxiv.org/html/2401.12554v3) | 2024-05-15 | 拆开代码可编译、答案正确、并行计算和性能算分，记录目标环境不同所带来的变化。 重要修订，不重复评分 | 深入完成 | 仅报告 · 受限并行编程题库及台架 |
| [MOMENT（2402.03885v2）](https://arxiv.org/html/2402.03885v2) | 2024-05-15 | 增加多模型尺寸量化的长预测与异常检测，把尺寸取舍从定性变成可比较结果。 重要修订，不重复评分 | 深入完成 | 仅报告 · 数据切分与受测时序分布 |
| [VSP-LLM（2402.15151v2）](https://arxiv.org/html/2402.15151v2) | 2024-05-15 | 撤换误标的翻译测试人群，以实际 MuAViC 重做，并保留识别任务与翻译任务的不同。 重要修订，不重复评分 | 深入完成 | 仅报告 · 勘误与测试人口变化 |
| [Tell, Don't Show!（2403.05535v2）](https://arxiv.org/html/2403.05535v2) | 2024-05-15 | 改跨域对照和实际使用的数据，收窄先前对图像源端作用的解释。 重要修订，不重复评分 | 深入完成 | 仅报告 · 重算表格与删减消融的有限反面 |
| [LLM Age Bias Evaluation（2404.08760v2）](https://arxiv.org/html/2404.08760v2) | 2024-05-15 | 扩充模型人口并声明跨国的聚合与话语提示人群差别。 重要修订，不重复评分 | 深入完成 | 仅报告 · World Values Survey 分类与受测模型 |
| [ReproHum #0087-01（2404.17481v2）](https://arxiv.org/html/2404.17481v2) | 2024-05-15 | 修正覆盖偏好的人评排序，保 40 条交集复算的意义。 重要修订，不重复评分 | 深入完成 | 仅报告 · 三评审和有限重现实验 |
| [MAmmoTH2（2405.03548v2）](https://arxiv.org/html/2405.03548v2) | 2024-05-15 | 更正基准的数据来源标签和参照组，避免同表推纯数据配方收益。 重要修订，不重复评分 | 深入完成 | 仅报告 · 数据来源和旧比较的修正 |
| [Hierarchical Memory Transformer（2405.06067v2）](https://arxiv.org/html/2405.06067v2) | 2024-05-15 | 同骨干补 LongMem 比较，分开传递小状态与保存每层 K/V 的容量/质量差。 重要修订，不重复评分 | 深入完成 | 仅报告 · ArXiv 子集和不等训练计算 |
| [Direct Alignment of Draft Models（2403.00858v4）](https://arxiv.org/html/2403.00858v4) | 2024-05-15 | 新增实际 token-rate 与旧理论 MBSU 同列，限制从接受率到服务速度的换算。 重要修订，不重复评分 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [投机解码](../../../../books/part-05-inference-system/48-speculative-decoding.md) |

## 4. 证据与知识整合

### [Gemini 1.5 I/O 技术披露与 API 差额](https://web.archive.org/web/20240514195557id_/https://blog.google/technology/ai/google-gemini-update-flash-ai-assistant-io-2024/)

作者时期回放 §“The new 1.5 Flash”、§“Significantly improving 1.5 Pro”及同份 [Developers 原公告](https://web.archive.org/web/20240514195619id_/https://blog.google/technology/developers/gemini-gemma-developer-updates-may-2024/)。Flash 在原稿确认由 Pro 蒸馏。1M Pro/Flash 为公共预览，2M 当时只给 Pro 私邀。[API 日志](https://ai.google.dev/gemini-api/docs/changelog) 已把 Flash latest 预览列在 05-10，05-14 美区新增文件 video/plain text 与一次返回多个工具调用建议，客户端仍负责实际执行。缓存、后续付费和 QA/动态长输入成本另验。本窗不做 Flash 首预览归因，也不采用可变技术 PDF 后来披露的蒸馏方法或分数。

### [PaliGemma 初代公开实现](https://github.com/google-research/big_vision/pull/103)

精确 [#103 patch](https://github.com/google-research/big_vision/pull/103.patch) 包含总体接口、tokenizer、checkpoint 配置和 train/eval，主支 70b22bb60c46023e50fd0f5d42e0f48f8dfe2fdb 可复查。图像与文字 prefix 内允许 full block attention，后缀自回归。坐标/分割 code 需要各自解码。224/448/896 三种训练阶段同时改变分辨率、文本范围与数据重权，质量变化不能只归像素。Ch23 已区分 prefix/预测路由和几何离散输出的评估。HF 历史 401 后未继续该材料，权重访问信息只沿原工件说明保留。

### [Trillium 公开硬件配置](https://cloud.google.com/blog/products/compute/introducing-trillium-6th-gen-tpus)

原文 published_time=2024-05-14T18:05:01-0700。厂商对 v5e 给单芯片峰值计算 4.7×、HBM 容量及带宽各 2×，ICI 带宽 2×，单 pod 最多 256 芯片。文中尚称稍后开放。采用资源约束界，不把各因子相乘成训练或推理速度，不将规格自动换成同型号可用区、网络拓扑或者实际业务成本。

### [豆包与方舟 2.0 对外交付](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)

官方发布历史 20240515 按日列 Pro 240515 的三个长度/精调入口，另外 4K functioncall-240515 和 embedding，Lite 记录里保 240328/240428 型号时间，并不提前推断平台公开。发布会原日程与后到厂家复盘可互证对外发生。先前同名 APP/内部服务不算新底层训练。32K 输入标价不能衡量推理端真实开销，对参数、机制、硬件或题榜不引用宣传。

### [Anthropic Python 0.25.9](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.25.9)

[精确差分](https://github.com/anthropics/anthropic-sdk-python/compare/v0.25.8...v0.25.9.diff) 有 beta tools InputSchema 加 Dict[str,object] 以及 response content/stream 的 PropertyInfo discriminator=type，另有 Pydantic2 串行化参数。PyPI 首文件 05-14T22:38:00.493421Z。用类型识别/构造事件不授执行工具的信任和权限，老 endpoint 或未知事件、Pydantic v1 条件要分开。未实测客户机。Ch78 已有协议声明、应用验证和执行分工。

### [Llama Recipes #514 计量 tokenizer](https://github.com/meta-llama/llama-cookbook/pull/514)

[精确 patch](https://github.com/meta-llama/llama-cookbook/pull/514.patch) 将 chat/pretrained 脚本的 TOKENIZER_PATH 换为 MODEL_PATH，影响静态原 prompt token 计数、生成随机输入候选词表等计量，避免 Llama 3 按旧默认本地 tokenizer。公共事件 05-14T23:32:43Z 开、23:36:41Z main head c96ac507…（相同内容只计一次）。不能据客户端指向宣称远端实际 revision 或 tokenizer 字节匹配，原结果亦未重跑。Ch66 已将具体量尺与被测对象分开登记。

### [SynthID 文字与视频扩展](https://web.archive.org/web/20240514202650id_/https://blog.google/technology/ai/google-responsible-ai-commitment-update/)

同期 I/O 原文 SynthID for text and video 直接连向 [DeepMind 技术说明](https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid/)，[本日官方演示](https://www.youtube.com/watch?v=9btDaOcfIMY)公开时刻 05-14T10:58:00−07:00。采用生成侧写标和检测侧的证据区别。文档指出短事实文字的可检测范围有限，视频在指定 Veo/VideoFX 通道标记，并未开放全量检测或认证。Ch72 既有水印、来源凭证及验证链边界。未采用规避、可复现对抗设置或后续部署评估。

### [People cannot distinguish GPT-4 from a human in a Turing test（2405.08007v1）](https://arxiv.org/html/2405.08007v1)

同期原榜 New #1。§§2–3/Figs. 2–4、Appendix A。随机给人类评判者一个人类或模型对话端，限制五分钟，另记录判断依据。约半数 GPT-4 被判断为人，真人也被错分。单对象二元鉴别、人物提示与受招募人群限定，不能外推三方同场博弈、真实身份验证或能力等价。

### [PHUDGE（2405.08029v1）](https://arxiv.org/html/2405.08029v1)

同期原榜 New #16。§§3.1–4.3、Table 2。小生成模型按不同 rubric 拟合教评分，再用可见 benchmark 人评分和作者泄漏检查比较。输入、训练来源和 rubric 可能共同改变相关性，规模或平均协议分数不能批准逐条真值。

### [CLIP-filtering 与数据覆盖效应（2405.08209v1）](https://arxiv.org/html/2405.08209v1)

同期原榜 New #66。§§4.1–4.4、5–8/Figs. 7–9、18–19。以 CommonPool 候选和同分匹配/阈值切片读人口、内容及话语构成，归因限定为过滤后的样本选择。人口标签与语言筛选有测量误差，内容审计有漏检。不据原样本或代理标签判断个体。提高单一 embedding 相似分并不能证明投入训练的目标人群覆盖或信息更真实。

### [Data Valuation with Gradient Similarity（2405.08217v1）](https://arxiv.org/html/2405.08217v1)

同期原榜 New #70。§§2.1–2.3 和 §3。用目标样本梯度给潜在训练样本局部对齐分，比较估值时间、样本选择与模型重训练效果。代理依赖目标用户人群、参数点和梯度预估，未证明移除个体后一致的反事实价值，也不采用领域任务作为跨场景正证。

### [Dense Blob Representations（2405.08246v1）](https://arxiv.org/html/2405.08246v1)

同期原榜 New #82。§2、§4/Tables 1–3、App. Figs. 16–17。先构造带几何位置和语义描述的 blob 条件，生成器通过对应控制读条件。数目/相对关系对照与编辑局部背景变化另验。对象检测器可能漏选形状，有限 NSR-1K 或 COCO 不证明任意组合约束可满足。

### [SpeechVerse（2405.08295v1）](https://arxiv.org/html/2405.08295v1)

同期原榜 New #100。§§2.1–2.3、§4/Tables 2–4、Limitations。语音编码器和 FlanT5 文本主体冻结，训练对齐接口及有限适配参数。课程、多任务和提示说明影响各任务，换指令或人群可不一致。转录、语音语义与副语言质量不由一个均分替代。

### [SqueezeTime（2405.08344v1）](https://arxiv.org/html/2405.08344v1)

同期原榜 New #124。§§3.1–3.2、4.2–4.4/Tables 1–4。对比通道时序模块各支和帧数。按固定帧排列重新组织输入才形成计算形状。分类质量、CPU 与 GPU 时序分别核验，不能由少一维推端到端所有设备快或开放视频理解。

### [Seal-Tools（2405.08355v1）](https://arxiv.org/html/2405.08355v1)

同期原榜 New #131。§§3.1–3.2、4.2/Table 2 及附录 D。生成受控 API 目录并构造请求与组合详情。聚合得分会掩盖单工具和多工具的逆序变化。检索覆盖、参数结构、实际工具返回、写入许可仍是不同责任。只采用良性基准的测量边界，不把模拟 schema 或高分转成运行权限。

### [Principled SAE Evaluations（2405.08366v1）](https://arxiv.org/html/2405.08366v1)

同期原榜 New #136。§§3.2–3.4、4–5 及附录 H。GPT-2 small 的 IOI 任务内，比较替换激活与移除重建部分的两侧因果干预、属性隔离和受控行为。广分布 SAE 即使重建仍可把有用属性遮蔽，监督词典本身依赖已知的有限任务，不是通用真实机制。Ch5 已分内部读数、行为和干预，保具体阴性证据。

### [HuBERT 预训练的中间层目标（2405.08402v1）](https://arxiv.org/html/2405.08402v1)

同期原榜 New #146。§§3–4/Figs. 2–3、Table 1 和 Limitations。对比 HuBERT base 迭代中监督层选择，并用 CCA 指标和语音微调读层间效应。相关性不能说明功能因果。同时改迭代规模和监督高度的训练快不全归一项，也不外推其他架构。

### [Online Experiment Metric Computation（2405.08411v1）](https://arxiv.org/html/2405.08411v1)

同期原榜 New #149。§§3.2–3.4、4、5/Fig. 4。把用户/指标位置编码成基于 bitmap 的可组合表示，参考 5,890 种既有指标的值域，分开计基数、更新和统计聚合。表示付预处理和位宽，既有分桶任务的吞吐不解释另一个事件群或实时 SLA。

### [Online/Offline Alignment Gap（2405.08448v1）](https://arxiv.org/html/2405.08448v1)

同期原榜 New #159。§§3–5/Figs. 2–9 与附录固定数据流对照。作者尽量在 token 层匹配采样人口。复用高表现策略产样也未在其设置里消除差距，配对分类更强可同时生成较差。采样策略、目标/代理 judge、计算和 KL 分开账。受控模型不证在线永远优于离线。Ch31 既有风险代理、策略分布和独立验证。

### [Temporal Generalization Evaluation（2405.08460v1）](https://arxiv.org/html/2405.08460v1)

同期原榜 New #162。§§2.2–2.3、3.2–3.4/Tables 1–4。按日期构造不同材料，区分时间偏好、时间预测及各项基准相关。封闭模型的 logits 不可见，发布日期也不提供最后训练数据真实分界。TBI 或时间曲线不能当训练数据无污染证明。

### [Sparse MTTKRP（2405.08470v1）](https://arxiv.org/html/2405.08470v1)

同期原榜 New #168。§§3–5 的分块重映射、多张量质量和吞吐对照。可避免选定路径上的全局 atomics，较高分组参数实际可因横列同步反降，负载布局和 GPU 架构共同影响结果。纯张量分解局部不承诺 LLM 混合精度、内存带宽或运行时实效。

### [DCFormer / DCMHA（2405.08553v1）](https://arxiv.org/html/2405.08553v1)

同期原榜 New #199。§§3.1–3.3、4.4/Table 6、§5/Table 9。将每个位置对上的现有 head 向量做两次条件化重组，静态投影外叠加 Q/K 分别生成的低秩和逐 head 项，避免实化四维变换。TP 可只在分配组内混合，K-side 的 Compose 计算伴随 K/V 驻留。把固定合成、仅 pre/post 和本任务 score/quality 的差别留住。权重前后都可改关系，后一变换不获得额外归一保证。未训练计时、训练后的 PPL 和推理吞吐是不同对照，旧 MHA checkpoint 的有限迁移没有稳定收益。

### [Thinking Tokens in LSTM（2405.08644v1）](https://arxiv.org/html/2405.08644v1)

同期原榜 New #233。§§3–4/Tables 3–5。单隐藏层 LSTM 加自回归语言模型条件下的额外计算位置，与标准 LSTM 比较不同数量，存在任务差异。此前同类暂停 token 处理已存在，本次支持局部 recurrent 测试及步数依赖，困惑度不能换成算题正确率或给 Transformer 部署时间认证。

### [Threshold Selection for NN Monitoring（2405.08654v1）](https://arxiv.org/html/2405.08654v1)

同期原榜 New #238。§§4.1–4.3、5/Figs. 2–3、§6。加已知目标威胁代理的调阈总体较好，把不相干异常带入可因 OS+F1 与 g-mean 的不同目标反转。不同 OOD/决策定义、场景与有限网络受测。只采防御阈值验收，未读取或采用攻击构造，不以一项阈值签发实际安全。

### [Audio JEPA Design Choices（2405.08679v1）](https://arxiv.org/html/2405.08679v1)

同期原榜 New #244。§§3.1–3.2、4.2–4.3/Table 3。mel 频谱进入分开的 context 与 EMA target 路径，比较音频域遮蔽和 latent 选择以及块拓扑。无结构选择可超图像常用多块，短音语义与长时间环境类别偏好不同。具体冻结特征的线性评估及若干检索工作点，不能证通用音频理解。

### [JetBrains Full Line Code Completion（2405.08704v1）](https://arxiv.org/html/2405.08704v1)

同期原榜 New #250。§§3–5 的 ONNX CPU 路径、token-prefix cache 和 IDE syntax check。2023.3 产品已上线，05-15 采用当窗原技术稿新增的准备/前缀相交/读出量和 A/B 对照，本地 100M INT8 GPT-2 与较大远端系统不作同规模比较。接受率是行为，不证明生成代码能运行或端到端隐私边界。

### [Associative-memory Scaling Model（2405.08707v1）](https://arxiv.org/html/2405.08707v1)

同期原榜 New #252。§§3–5/Figs. 1–3 和 Appendix A。按特定 Hopfield 结构近似模型块，比较 GPT-2 激活近邻距离和理论参数组合（非证明替代）。将假设的能量递减、参数增加的模型选择与公开多基准统计分开，不能推出任意 Transformer 的统一非单调缩放定律。

### [Reinformer（2405.08740v1）](https://arxiv.org/html/2405.08740v1)

同期原榜 New #265。§§3.1–3.4、5/Tables 1–2、Fig. 7。统计式估计条件化 Transformer，希望减轻不可达到的回报提示。过高 expectile 也可能失配所见 returns。各 D4RL 任务的覆盖、奖励稀疏和脚本不同，不能把模拟拼接分当真实安全或在支持外允许动作。

### [Hierarchical GPU Resource Partitioning（2405.08754v1）](https://arxiv.org/html/2405.08754v1)

同期原榜 New #269。§§II–V/Figs. 3–4、8、12 和 Tables II–VII。同一正式引入的 MIG/MPS 两层可控制资源粒度，在线选择依赖硬件计数器与稳定工作集。吞吐与公平观察有限共置任务，不能把 profiling 的低开销替代抢占、冷切换前提或 LLM 实际 SLA。

### [Generative Intent Resolution Evaluation（2405.08760v1）](https://arxiv.org/html/2405.08760v1)

同期原榜 New #272。§§2–4/Figs. 2–4 及 Limitations。按固定语用和字面干扰评定开放输出，对同模型、同建议提示温度及 GPT-4 judge 配置分账。释义一致可能错判社会语境，输出评分和工具实际提交隔离，不把有限题型当真实偏好或行为授权。

### [EfficientTrain++（2405.08768v1）](https://arxiv.org/html/2405.08768v1)

同期原榜 New #277。§§IV–VI/Tables VI、XIX、XXIV。早期 2211.09703 已有频谱裁剪及弱增强，当前原文把算力限制、离线频域处理和更一般搜索调度分开。消融显示低频裁剪可降费、质量也可能退，增强之后再换性能。没有统一取消 I/O 或任意骨干上的保证。本次只读 ++ 的对照差额。

### [CinePile（2405.08813v1）](https://arxiv.org/html/2405.08813v1)

同期原榜 New #291。§§2.1–2.4、4–5/Tables 2–4、Fig. 8。由带时点说明的剧情片段构建模板经自动和人工过滤，硬子集与平均分并走。模型在部分题中仅凭先验可答或不能按格式，不等全片理解、实时视频排序或任意系统视觉使用。采用 v1 同窗任务。后出的数据 2.0 有不同筛选。

### [Cluster Masking for Vision-Language Pretraining（2405.08815v1）](https://arxiv.org/html/2405.08815v1)

同期原榜 New #292。§§3.1–3.2、4.2–4.4/Fig. 3、Tables 1–5。同一图像按像素相似与锚点形成 cluster，再选要掩盖的 patch，模型以剩余图像和文字对比。随机比率、语义保留和实际总 wall-time 各自计。在部分任务上小随机遮蔽更强，聚类步骤、数据/模型及类内内容都会改变净收益。

### [AdaKD（2405.08019v1）](https://arxiv.org/html/2405.08019v1)

同期原榜 New #9。§§3–4、Fig. 1、Table 1。在每组教师与学生的独立配置里，用样本对应的教师损失确定蒸馏权重，随训练下降的系数参与调节蒸馏和监督项。误差分位阈值改变工作点，Table 1 分别测试 Whisper 与 Wav2Vec 2.0 XLS-R 两组模型。换教师或缺标注时，权重和结果仍需核验。

### [Feature Expansion and enhanced Compression（2405.08038v1）](https://arxiv.org/html/2405.08038v1)

同期原榜 New #24。§§3.1–3.4、Figs. 1–2、Tables 1–3。扩展特征后压缩，新阶段样本与已有 exemplar 被强制跨组配对进入 Rehearsal-CutMix。受控比较限定缓存、类顺序和 FOSTER/DER 等基线；没有证明任意类别顺序、等总体训练计算或无回放时的稳定性。

### [Federated contribution allocation instability（2405.08044v1）](https://arxiv.org/html/2405.08044v1)

同期原榜 New #29。§§3.2、4.1–4.4、Figs. 1–3、Tables 1–2。即使收敛曲线接近，替换聚合器仍改变若干贡献分配；FedRandom 为诊断，用集中可访问数据的 Data Shapley 作参照。结论有任务与可见数据边界，未测得通用公平性、隐私性或任意客户端的真实价值。

### [DeVOS（2405.08715v1）](https://arxiv.org/html/2405.08715v1)

同期原榜 New #256。§§3.1–3.3、4、Figs. 1–3、Tables 1–3。首帧 mask 初始化记忆；短时分支按邻帧光流与语义偏移共同选择采样位置，长时记忆另行匹配。多尺度与模块消融采用对应骨干。速度与 mask 质量仍由流估计器、遮挡和视频人口约束。

### [Distributed DP-Helmet（2211.02003v2）](https://arxiv.org/html/2211.02003v2)

同期原榜 Replacement #371。对读 [v1](https://arxiv.org/html/2211.02003v1) → [v2](https://arxiv.org/html/2211.02003v2)。与 v1 的 SVM 本地训练/盲平均对比。§§5–7、Figs. 5–6 添加 softmax 单层 SGD 证据分支、预训练表征和相同模型人口下的隐私—质量对照。文中某些运行假定只有 50% 客户端如约贡献噪声并调整预算，运行机制、数据、邻接定义与私有聚合信任边界均未跨装置认证。只取形式保证和防御评估边界。

### [AxoNN 节点拓扑与通信模型（2305.13525v3）](https://arxiv.org/html/2305.13525v3)

同期原榜 Replacement #389。对读 [v2](https://arxiv.org/html/2305.13525v2) → [v3](https://arxiv.org/html/2305.13525v3)。旧 v2 已有四维训练和通信模型。v3 §V-A–C/Eqs. 4–9、Figures 5–6 给 placement 无关与分组拓扑有关的模型，按组越过节点及并行组竞争估有效带宽，再用对应实测核估计排序。假定分层布局、已知 intra/inter bandwidth 与异步依赖，不把单组建模当任意网络端到端总时间。

### [Pipit 并行 trace（2306.11177v2）](https://arxiv.org/html/2306.11177v2)

同期原榜 Replacement #394。对读 [v1](https://arxiv.org/html/2306.11177v1) → [v2](https://arxiv.org/html/2306.11177v2)。与 v1 的脚本化事件、时间戳/CPU rank 数据模型对比。v2 §§II、IV-B–D、VII-C/D 把 GPU 进程自有轨迹与 CPU 帧在相同数据框里并列，增加范围选择、通信与计算 overlap 分析、PyTorch GPU 轨迹场景。事件拿得到、同步标定完整才有意义。可编程 trace 的观测不代 GPU 真排程或故障根因。

### [RealFill（2309.16668v2）](https://arxiv.org/html/2309.16668v2)

同期原榜 Replacement #406。对读 [v1](https://arxiv.org/html/2309.16668v1) → [v2](https://arxiv.org/html/2309.16668v2)。v1 已从目标与少量参考训练 LoRA 并用置信选择。v2 §4/Table 1 另引入同表 Generative Fill、TransFill 等参照及新的任务结果口径。真实场景的旧位置可信度、从参考复现与生成匹配的合规性分开。不同参照输入/模型能力不能直接归成 LoRA 因果提升。

### [Hierarchical Side-Tuning（2310.05393v3）](https://arxiv.org/html/2310.05393v3)

同期原榜 Replacement #410。对读 [v2](https://arxiv.org/html/2310.05393v2) → [v3](https://arxiv.org/html/2310.05393v3)。v2 已有冻结 ViT 的 side branch 和层级融合。v3 §4.1/Table 1 列 ViT-B/L 与各宽度 HSN 配置，§§4.3–4.4/Tables 4–5 分开多尺度输入与输出合约，§4.7/Table 7 报带与去掉 Meta-Register。v2 Table 7 已计 100 次 GPU img/s，v3 Table 9 的计量沿用，作为条件限制。可复用的是侧支配置与主干共享层必须随任务比较。不同模型、输入或硬件不保同质量和节省。

### [I2V-Adapter（2312.16693v3）](https://arxiv.org/html/2312.16693v3)

同期原榜 Replacement #442。对读 [v2](https://arxiv.org/html/2312.16693v2) → [v3](https://arxiv.org/html/2312.16693v3)。v2 §3.2 已有首帧注入与关键自动对照。v3 §§4.1–4.3/Table 1 新增十名评审、20 例的排序，另有参考图相似性、视觉质量和运动自动指标。小人群/开放参照有不同协议，结果不能外推到任意生成器、完整视频时空一致或真实行为。

### [ParEval（2401.12554v3）](https://arxiv.org/html/2401.12554v3)

同期原榜 Replacement #446。对读 [v2](https://arxiv.org/html/2401.12554v2) → [v3](https://arxiv.org/html/2401.12554v3)。旧 v2 已有 420 道题和可运行 harness、按给定资源数的曲线。v3 §9.1.3/Fig. 10 新报各资源数上可见的期望最大 speedup/efficiency。不能当固定资源上的代码表现。不同并行模型跑在不同受控设置，生成代码输出不能被当真实系统功能验证。只采用良性程序测量，未执行论文的测试工作流。

### [MOMENT（2402.03885v2）](https://arxiv.org/html/2402.03885v2)

同期原榜 Replacement #456。对读 [v1](https://arxiv.org/html/2402.03885v1) → [v2](https://arxiv.org/html/2402.03885v2)。v1 §§4.2–4.3/Tables 2–3 已有长预测及 M3/M4、Theta/ETS 对照，App. D.6 的模型尺寸证据仅定性。v2 App. E.6/Tables 30–31 追加 small/base/large 长预测 horizon 与异常分数的量化比较，长端监督适配与 probe 仍应分开。不同采样、horizon 和数据切分不能把统一任务外观转成统一性能。

### [VSP-LLM（2402.15151v2）](https://arxiv.org/html/2402.15151v2)

同期原榜 Replacement #463。对读 [v1](https://arxiv.org/html/2402.15151v1) → [v2](https://arxiv.org/html/2402.15151v2)。Appendix F 原作者明确 v1 §4 将 LRS3-T 试验误报作 MuAViC。v2 Tables 1–2 有真正 MuAViC 处理和多配置标记。保 WER 识别、翻译、训练小时和是否 FT 等配置边界。旧表不能作为当前 MuAViC 证据，新表也不直接等价比较两个语料。

### [Tell, Don't Show!（2403.05535v2）](https://arxiv.org/html/2403.05535v2)

同期原榜 Replacement #469。对读 [v1](https://arxiv.org/html/2403.05535v1) → [v2](https://arxiv.org/html/2403.05535v2)。v1→v2 §4 Tables 1、4 等 GeoPlaces/GeoImnet 与跨视角基线/值重算，v1 的 source-domain image 数量消融在 v2 缺失。改去训练源图所带来的作用只能按当前仍在的对照解释，不能让旧消融继续担保新表或只对某种传统迁移同排名。

### [LLM Age Bias Evaluation（2404.08760v2）](https://arxiv.org/html/2404.08760v2)

同期原榜 Replacement #495。对读 [v1](https://arxiv.org/html/2404.08760v1) → [v2](https://arxiv.org/html/2404.08760v2)。v1 四模型→v2 六模型（§3.1–3.2/T1 与 §4），以明确年龄段/国家来源的 WVS 人类回答为参照。部分模型/类别方向不同，提示、答题尺度和调查数据的地域构成不是价值真值。不能将群体聚合分贴给个体或因果断言训练动机。

### [ReproHum #0087-01（2404.17481v2）](https://arxiv.org/html/2404.17481v2)

同期原榜 Replacement #511。对读 [v1](https://arxiv.org/html/2404.17481v1) → [v2](https://arxiv.org/html/2404.17481v2)。v1→v2 §3/Table 1 修正 Coverage 评分的 MAR、置换次序及对应叙述。原研究各评审样本数不同，recreation 只取与当次复现共有的 40 条。3 名评审中有 2 名对 gold 的预期第一一致，修订后原文仍区分整体方向和个人差异。不能由一表认证 fact-check 内容为真。

### [MAmmoTH2（2405.03548v2）](https://arxiv.org/html/2405.03548v2)

同期原榜 Replacement #526。对读 [v1](https://arxiv.org/html/2405.03548v1) → [v2](https://arxiv.org/html/2405.03548v2)。v2 Table 1 核几种合成数据分别用 GPT-3.5/GPT-4/Mixtral，§3 Table 2 删除旧 OpenMath-Mistral 一行并更新个别差表数字。网页数据提取主流程保持原版本，不把覆盖变化当新的模型机制，也不复用删行支撑旧比较。

### [Hierarchical Memory Transformer（2405.06067v2）](https://arxiv.org/html/2405.06067v2)

同期原榜 Replacement #540。对读 [v1](https://arxiv.org/html/2405.06067v1) → [v2](https://arxiv.org/html/2405.06067v2)。旧 v1 已有循环摘要与记忆查找。v2 Appendix B/Table 6 增以 Qwen1.5-0.5B 配置的 LongMem 对照，给 segment 长度、in-memory length 和 ArXiv 子集 PPL。后者所述步数、参数与记忆单位不同，300 segment memory 与 65k K/V 截面不能作同单位节省，保估算和实际吞吐边界。

### [Direct Alignment of Draft Models（2403.00858v4）](https://arxiv.org/html/2403.00858v4)

同期原榜 Replacement #466。对读 [v3](https://arxiv.org/html/2403.00858v3) → [v4](https://arxiv.org/html/2403.00858v4)。v3 只有块效率和用参数倍率近似延迟的 MBSU。v4 §3/Fig. 1 与 SVG 增实际相对 autoregressive tokens/s，保 Dolly/CNN-DailyMail/XSum、草稿长 3/5 的对照。它不等多请求 SLO，未披露足够部署条件不抄绝对速度。Ch48 已要求分写草稿、验证和服务代价。

## 5. 缺口与下一步

以下是本窗终态保留项，不支持正面证据、Books 或无遗漏断言。对应证据或授权到达后仅定点重开。

- OpenAI、Google Research、FAIR、Kimi、Z.ai、百度文心与 MiniMax 的 05-15 历史目录目前只见近邻、发行、精选或不足历史日粒度，不能当全天覆盖。取得对应原厂的当日索引或可确定 BJT 日的完整技术材料后，在 §2/来源记录定点更新。Seed 年度 API 的论文和博客各缺末段，保会议已公开的接口事实。历史年清单只有原 API 完整数据可关闭覆盖缺口。
- PaliGemma gated checkpoint 的历史请求为 401，已就地停止。若得到该材料明确授权及可核对版本，只重开候选的工件部分。当前采用原公开代码和说明，未确认下载后的权重 bytes。
- 用户暂停腾讯混元以及已识别同身份。N267 只保身份。恢复需用户明确授权相应来源或提供允许处理的原件。
- 早于或离开本窗的事项分开。Google API 历史日志 05-10 Flash preview 日期型不自证另一 BJT 窗。千帆 05-16 128K 模型与量化标记属于 05-17 日报检索线索，已保给真实日期，不排名。

## 6. 复核

/root 完成首批准入校准与 Ch15 写前、写后独立复核。已核 §§3.1–3.3 的行列低秩与对角分解，并验收 Ch15 L256 实际单段、原两侧论证及 index 4b205b77c749581898c0e3cae3f529486f64b45c。原工作区 SHA-256 4bc7baea… → 5d6a525a…，Git 空白检查通过。Ch15 原前提、交换互限与附加缓存均在实际写入中。

复核者：`/root/weekly_projects`

结论：通过

- 对读两份同期原榜，核 293 New、60 Cross、246 Replacement 共 599 个身份，区分主题发现、精确版本与支持实际论点的正文。查全部 52 个候选的公开日期、证据范围及 Books 处置，其中 45 个 arXiv 角色含 15 个重要修订，另有 7 个机构或工程家族。核对 R410/R456 的旧证与新版增量，并读回原作者补写的 N9/N24/N29/N256。N9 的两个教师模型分别构成独立试验，N256 的首帧初始化与后续邻帧读取分开。已据原件修正两处表述。
- 抽检 N23、N31、N32、N160、N208、C321 的应用、先前公开、规模与主题边界，并核 R465、R491、R501、R535、R559 的旧侧与版本差额，复核 N267 和已停止的工件保持隔离。覆盖写到本窗实际查询与其证据断点，未读取已停材料，也未把宽榜当作全量全文审阅。§5 所列外部保留不支撑采用、Books 或完整召回。
- 确认 Ch15 磁盘快照只增一段及空行，索引 `4b205b77c749581898c0e3cae3f529486f64b45c` 保持。其余处置保留原式、服务约束及复核边界。V3 验证器、两个 Markdown 文件的 12 个本地链接和锚点、工作树与索引空白检查通过。
