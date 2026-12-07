# Daily Research — 2024-05-01

**规范：** V3
**窗口：** 2024-04-30 ～ 2024-04-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:40:00+08:00

## 1. 结论

Scaffold-BPE 让合并规则使用的中间片段和模型实际可发出的 token ID 拥有不同权限。训练时的脚手架与部署时的词表裁剪分开说明，已补入 Ch11。KCache 将保留的 Value 放到主机内存后按查询取行，有容量、传输和质量三方面的约束。Kangaroo 则保留目标提交权，只减少低置信的草稿计算。

同期 arXiv 原榜的 1174 条是去重后的宽发现面。正文保留 38 个家族，22 项深入、16 项标准，其中 10 项为重要修订或公开分支增量。Ch11 已整合一项。GitHub 限窗补检及整日报独立验收已完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 和 [PyPI 源文件时间](https://pypi.org/pypi/openai/json)，`1.24.0` 首工件为 04-29T22:36:26Z（北京时间 04-30），`1.24.1` 首工件为 04-30T18:07:44Z（北京时间 05-01）。 | 已检查 | 历史 Research 目录的最近恢复快照在 05-06；工件时间支持 SDK 归属。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[发布记录](https://platform.claude.com/docs/en/release-notes/overview)、[SDK 工件](https://pypi.org/pypi/anthropic/json) 夹点 04-29T14:08Z 和 05-08T00:06Z，最近 [News 快照](https://web.archive.org/web/20240501095149id_/https://www.anthropic.com/news) 在窗后。 | 已检查 | SDK 无本窗发布；旧快照只支持目录可见范围。 |
| SRC-GOOGLE-AI | [DeepMind 研究目录 p4–5](https://deepmind.google/research/publications/page/5/)、[News p9](https://deepmind.google/blog/page/9/)、[Google Research 2024 年 4 月](https://research.google/blog/2024/04/) 与 Gemini/Vertex 发布入口。 | 受阻 | Google Research 4 月技术博客最后日条 04-23，DeepMind 新闻及可见论文未确定另有本日正证，研究目录的历史日粒度不闭合。 |
| SRC-META-AI | [FAIR 目录](https://ai.meta.com/global_search/?page=17) 有 April 30 MADRID，原稿 [2401.13460](https://arxiv.org/abs/2401.13460) 早在 1 月，[正式会议](https://doi.org/10.65109/OPQC5611) 05-06。[工程 4 月归档](https://engineering.fb.com/2024/04/)及 05-02 Research 精选可读。Llama 3 限窗空，Cookbook 16 条对象，关键 profiler 变更有同期公开事件。 | 受阻 | 当前旧 Research 精选不足以复原当日完整发布，工程版本见候选。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/) 夹 04-25 110B 与 05-11 Qwen-Max-0428，p8 向前至 01 月。Qwen1.5 历史主支限窗恢复后为 HTTP 200 空数组。 | 已检查 | 结果限可见日期段及具名分支。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)现可见最早 05-17，[组织](https://github.com/deepseek-ai)和原榜 R964 按日期查，DeepSeekMath v2→v3 技术正文同核，Coder、MoE 恢复限窗为空。 | 已检查 | 公开更新最早日条之前的历史机制仅凭具名原件确认。 |
| SRC-MOONSHOT | [官方 2024 历史 Changelog](https://platform.kimi.com/blog/posts/changelog) 明列 04-30 Tool Calling，另核[现行工具调用说明](https://platform.kimi.com/docs/guide/use-kimi-api-to-complete-tool-calls)与[最早可见旧站说明](https://web.archive.org/web/20240810065648id_/https://platform.moonshot.cn/docs/guide/use-kimi-api-to-complete-tool-calls)。 | 已检查 | 4 月条目仅能证明上线，不把现行工具字段的完整语义倒填。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及已识别同身份材料，本窗未访问。 | 受阻 | 依赖用户解除本源暂停。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[当前版本目录](https://docs.z.ai/release-notes/new-released)，ChatGLM3/CogVLM 限窗 HTTP 200 空数组。 | 受阻 | 当前 Research 未覆盖 2024-04，具名仓库查询只支持该分支。 |
| SRC-BYTEDANCE-SEED | [2024 年论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) 页 0/20/40/60 实回 19/18/10/0，Blog 2/0，最邻近的日条是 04-29 与 05-01。 | 受阻 | 可见论文 47/52、Blog 2/31，尾部差额不能按零命中。 |
| SRC-BAIDU-ERNIE | [千帆 2024 年 4 月变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 与 [仓库 Releases](https://github.com/PaddlePaddle/ERNIE/releases)。04-30 变更新增 ERNIE-3.5/4.0-8K-0329 两个 API ID。 | 已检查 | 已确认集成可见性，未披露此日新算法或训练配置。 |
| SRC-XIAOMI-MIMO | [MiMo 项目目录](https://mimo.xiaomi.com/) 和 [MiMo 初版技术报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 项目为 2025 年首次公开，2024-04 窗口不适用。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、双语 News p8–10 查到底，英文最早可见 2025-02，中文 2024-10，另看[组织入口](https://github.com/MiniMax-AI)。 | 受阻 | 公网目录未追溯到本窗，所需材料见 §5。 |
| SRC-ARXIV | [同期规则](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)、[04-30 完整原榜](https://web.archive.org/web/20240430050710id_/https://arxiv.org/list/cs/new) 1–1174 及同日第二快照。 | 已检查 | 主题筛面与重要修订见来源记录，不用宽榜数代替候选。 |
| 表外：[AWS Titan Embeddings V2](https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-titan-text-embeddings-v2-amazon-bedrock/) | 首发公告原对象 `postDateTime=2024-04-30T07:00:00Z`。同站技术解释在 20:06:51Z，已过本窗。 | 已检查 | 当日可用的维度及归一化接口有公告支持，训练、完整基准规格与原服务条件未公开。 |

[来源与筛选停点](../_sources/daily-20240501/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaffold-BPE v1](https://arxiv.org/html/2404.17808v1#S3) | 2024-04-30 | 在同一合并图中区分中间合并片段与模型最终发出的 ID。 3+2+2=7 | 深入完成 | 整合 · MODEL-TOKENIZER · [Ch11](../../../../books/part-02-model/11-tokenizer.md#bpe从最小单元逐步合并) |
| [KCache v1](https://arxiv.org/html/2404.18057v1#S3) | 2024-04-30 | 将选行与原始 Value 驻留分开，避免用同一个压缩率概括容量和传输。 2+2+3=7 | 深入完成 | 已有覆盖 · INFER-KV-CACHE · [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Tenspiler v1](https://arxiv.org/html/2404.18249v1#S4) | 2024-04-30 | 对受支持的循环先合成 tensor DSL，再检查指定输入和算术语义。 2+2+2=6 | 标准完成 | 仅报告 · 源程序子集及后端证据不足以改动运行时设计 |
| [BlockLLM v1](https://arxiv.org/html/2404.18322v1#S4) | 2024-04-30 | 设置从离线构件资格到在线分配的两道约束，放置与 KV 状态会改变共享收益。 2+3+2=7 | 深入完成 | 仅报告 · 现有证据只校准近似代理下的实验设计 |
| [PoLL v1](https://arxiv.org/html/2404.18796v1#S2) | 2024-04-30 | 用多模型族和具体聚合规则对照单裁判的人类一致性、自偏及成本。 2+2+3=7 | 深入完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Seismic v1](https://arxiv.org/html/2404.18812v1#S5) | 2024-04-30 | 把稀疏倒排的候选选择、块过滤与候选精算拆开记预算。 2+2+2=6 | 标准完成 | 仅报告 · 具体索引是现有近似召回与精排的一个工作点 |
| [Benchmarking Benchmark Leakage v1](https://arxiv.org/html/2404.18824v1#S3) | 2024-04-30 | 用难度参考与受控污染对比，校准 PPL 和 N-gram 的不同泄漏风险信号。 2+2+2=6 | 标准完成 | 仅报告 · 有限数学题协议不能确证无公开语料的训练历史 |
| [Kangaroo v1](https://arxiv.org/html/2404.18911v1#S3) | 2024-04-30 | 共享冻结浅层与输出头，同时让草稿置信只控制停止时机，目标保留逐位置提交。 2+2+3=7 | 深入完成 | 已有覆盖 · INFER-SPECULATIVE-DECODING · [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) |
| [Temporal Scaling Law v1](https://arxiv.org/html/2404.17785v1) | 2024-04-30 | 把按 token 位置的损失剖面和随训练时间的拟合分开，检验位置重加权是否有额外收益。 2+2+2=6 | 标准完成 | 仅报告 · 受测模型和固定验证集的拟合 |
| [Swallow 日语续训 v1](https://arxiv.org/html/2404.17790v1) | 2024-04-30 | 同源基座中分拆词表扩张、日语语料和并行语料的影响。 2+2+2=6 | 标准完成 | 仅报告 · 源语言、数据配比及基座限定 |
| [PDoctor v1](https://arxiv.org/html/2404.17833v1) | 2024-04-30 | 用用户约束及可执行计划轨迹建立独立的规划错误判据。 2+2+3=7 | 深入完成 | 已有覆盖 · AGENT-PLANNING · [Ch79](../../../../books/part-07-agent/79-planning.md) |
| [Ranked List Truncation v1](https://arxiv.org/html/2404.18185v1) | 2024-04-30 | 用相同查询比较 first-stage 检索器、截断与 re-ranker 的交互。 2+2+2=6 | 标准完成 | 仅报告 · 两个 TREC 数据集的候选截断配置 |
| [Noisy ICL v1](https://arxiv.org/html/2404.18191v1) | 2024-04-30 | 把演示标签破坏与训练时含噪的分布移位做分离实验。 2+1+2=5 | 标准完成 | 仅报告 · 合成函数族和演示噪声分布限定 |
| [Paint by Inpaint v1](https://arxiv.org/html/2404.18212v1) | 2024-04-30 | 以物体移除反向生成添加训练对，显式检查对应关系与质量。 2+2+2=6 | 标准完成 | 仅报告 · 图像编辑数据构建和语义限定 |
| [SOUL v1](https://arxiv.org/html/2404.18239v1) | 2024-04-30 | 分开优化器预条件与遗忘代理，比较保留人口与待删人口的行为。 2+2+2=6 | 深入完成 | 仅报告 · 实验性遗忘和保留指标 |
| [LEGENT v1](https://arxiv.org/html/2404.18243v1) | 2024-04-30 | 把模拟场景、Agent 接口、监督轨迹拆成可复用实验对象。 2+2+2=6 | 标准完成 | 仅报告 · 模拟任务生成和闭环覆盖有限 |
| [U-Nets as Belief Propagation v1](https://arxiv.org/html/2404.18444v1) | 2024-04-30 | 在树结构生成模型中构造 CNN/U-Net 近似后验消息传递及去噪。 2+2+3=7 | 深入完成 | 仅报告 · 特定生成模型假设和证明对象 |
| [HFT v1](https://arxiv.org/html/2404.18466v1) | 2024-04-30 | 在多轮更新中按参数组重选冻结部分，试验遗忘和适配之间的约束。 2+2+2=6 | 标准完成 | 仅报告 · 同规模受测轮次和受限选层规则 |
| [Parametric Knowledge Attribution v1](https://arxiv.org/html/2404.18655v1) | 2024-04-30 | 在共同事实口径下比较从实例和从神经元提取的归因支持。 2+2+2=6 | 标准完成 | 仅报告 · 可观测事实和受限干预方式 |
| [FeDeRA v1](https://arxiv.org/html/2404.18848v1) | 2024-04-30 | 在固定初始函数下从预训权重的主奇异子空间启动联邦低秩适配。 2+2+2=6 | 标准完成 | 仅报告 · 受测非 IID 分布及模型资源比较 |
| [Belief Directions v1](https://arxiv.org/html/2404.18865v1) | 2024-04-30 | 用支持、反驳、无关前文和单点干预区分 probe 预测与认知语义。 2+2+3=7 | 深入完成 | 仅报告 · 有限模型、问题和线性干预 |
| [More RLHF, More Trust? v1](https://arxiv.org/html/2404.18870v1) | 2024-04-30 | 在同偏好数据的试验中比较不同后训练流程的多轴变化和反例。 2+2+3=7 | 深入完成 | 已有覆盖 · TRAIN-RLHF · [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [AIME-v2 v1](https://arxiv.org/html/2404.18896v1) | 2024-04-30 | 把从已有观测推动作的覆盖缺失和从少量示范学策略的分布缺失分别处理。 2+2+2=6 | 标准完成 | 仅报告 · 控制仿真和探索工作点 |
| [Stylus v1](https://arxiv.org/html/2404.18928v1) | 2024-04-30 | 将 adapter 描述、检索与可多模块装配的实验责任拆开。 2+2+2=6 | 标准完成 | 仅报告 · Stable Diffusion 适配器人口和偏好测量 |
| [OpenAI Python SDK 1.24.0](https://github.com/openai/openai-python/releases/tag/v1.24.0) | 2024-04-30 | 新增要求至少提议一次工具调用的公开类型分支。 2+2+1=5 | 深入完成 | 已有覆盖 · AGENT-TOOL-CALLING · [Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Titan Text Embeddings V2 公开接口](https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-titan-text-embeddings-v2-amazon-bedrock/) | 2024-04-30 | 可选输出维度，官方另声明单位向量归一化能力；索引须和向量维度共同管理。 2+2+1=5 | 深入完成 | 仅报告 · 原厂接口与非完整评价 |
| [Lina v2](https://arxiv.org/html/2210.17223v2) | 2024-04-30 | 新增推理负载偏斜调度，历史 expert 热度替代逐层同步计数。 重要修订，不重复评分 | 深入完成 | 仅报告 · 上述精确版本新增对照 |
| [MLLM-Bench per-sample criteria v2](https://arxiv.org/html/2311.13951v2) | 2024-04-30 | 按样本显式给判分标准并补人评与裁判协议的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 上述精确版本新增对照 |
| [Intention Analysis Defender v3](https://arxiv.org/html/2401.06561v3) | 2024-04-30 | 补充防御组件运行成本和对照，争议主要在实验代理权限。 重要修订，不重复评分 | 深入完成 | 仅报告 · 上述精确版本新增对照 |
| [Pruning for Protection v2](https://arxiv.org/html/2401.10862v2) | 2024-04-30 | 分离注意力与其余权重的稀疏化防御对照，检验拒答变化来源。 重要修订，不重复评分 | 深入完成 | 仅报告 · 上述精确版本新增对照 |
| [Rethinking Proxy Rewards v2](https://arxiv.org/html/2402.03469v2) | 2024-04-30 | 加入可解释代理与更强参考奖励的同跑轨迹，检查旧分支在延长训练时的适用性。 重要修订，不重复评分 | 深入完成 | 仅报告 · 上述精确版本新增对照 |
| [Balancing Speciality and Versatility v2](https://arxiv.org/html/2404.10306v2) | 2024-04-30 | 修正 Vers 第一个句子汇总分量的负对数似然符号。重要修订，不重复评分 | 深入完成 | 仅报告 · 公式勘正与现有表的证据角色 |
| [Automatic BLAS Offloading v2](https://arxiv.org/html/2404.13195v2) | 2024-04-30 | 更新 MuST 不同内存放置策略的对照，改变局部配置排序。重要修订，不重复评分 | 深入完成 | 仅报告 · 单个科学计算负载与 UMA 配置 |
| [T-CLAP v1](https://arxiv.org/html/2404.17806v1) | 2024-04-30 | 同事件顺序反转对照把时序读出与跨模态检索分开。 2+2+2=6 | 标准完成 | 仅报告 · 多模型有限测试与合成音频 |
| [PromptReps v1](https://arxiv.org/html/2404.18424v1) | 2024-04-30 | 一个生成器前向提供稠密隐表示和稀疏词表表示，分开索引后混合。 2+2+2=6 | 标准完成 | 仅报告 · 特定底座与 BEIR 检索指标 |
| [PriSampler v2 防御评价](https://arxiv.org/html/2306.05208v2) | 2024-04-30 | 补充合成表格数据的防护和下游效用对照。重要修订，不重复评分 | 深入完成 | 仅报告 · 限授权数据与代理评价 |
| [DaCapo v2](https://arxiv.org/html/2403.14353v2) | 2024-04-30 | 澄清硬件估计的验证方法，并收窄主动子采样的证据范围。重要修订，不重复评分 | 深入完成 | 仅报告 · 特定视频持续学习、硬件估计与采样消融 |
| [Llama Recipes profiler 分支 26e877fd](https://github.com/meta-llama/llama-cookbook/commit/26e877fd4278ee38be8d60a2d8daff8c6af73433) | 2024-04-30 | 同一公开主题分支新增计时分母与 warmup 后的 FLOP/s 读口。重要修订，不重复评分 | 深入完成 | 仅报告 · 公开开发工件和主分支采用分开 |

## 4. 证据与知识整合

### [Scaffold-BPE v1](https://arxiv.org/html/2404.17808v1#S3)

原榜 #111。§3 Algorithms 1–2 与 Fig. 4 显示训练允许把频次降低的原 token 暂标为脚手架，仍在扩展图按 rank 合并，最终把残留脚手架换成最短普通子序列。它允许脚手架在新一轮合并后重回普通词表。§§4–5 的 Pile、固定预分词、词表及模型预算下，序列压缩和下游效果分别比较，等词表与等训练支出不同。Ch11 一段仅采用“参与合并”和“可作 embedding ID”两份权限。独立前审、写后实际单段差异及索引由 `/root/week_acceptance` 核验。

### [KCache v1](https://arxiv.org/html/2404.18057v1#S3)

原榜 #238。§3.1/Fig. 1 保留 K 及前置层完整 V 在 HBM，将其它真实 V 放主机，用本步 QK 分数选 TopN 后搬回实际行。§3.2 的重叠条件以 prefill 计算覆盖上一层 offload，可节省的 HBM 读与 H2D 比较只在所给切片及带宽假设下成立。§3.3 的小 N、无完整 V 层配置出现任务回退，不能把完整 K 当作完整 attention 输出。§4 的吞吐依赖 LLaMA2 规模、长度、批量与设备。Ch45 §分层读取有 host 真实 V、GPU 选择和总搬运成本的对照，已有覆盖。

### [Tenspiler v1](https://arxiv.org/html/2404.18249v1#S4)

原榜 #329。§§3–5 将受支持的顺序循环转为 TensIR 候选，用不变量与验证条件检查，再映射到后端。循环/算术和后端生成受模型限制，候选失败需要调回搜索或原路径。§6 单 kernel 与含 I/O 和语言转换在内的端到端比较为不同分母，不能用 kernel 数替代完整工作负载或任意 Python/C++ 的等价承诺。

### [BlockLLM v1](https://arxiv.org/html/2404.18322v1#S4)

原榜 #366。§§4.1–4.3 比较同形参数代理、异形输出分布相似及需训练的 stitching 接口，分块发生在明确可消费的边界。§5 先看 KV owner 容量，随后才考虑等价候选、状态搬移及为瓶颈块做 surrogate；高余弦只是局部相似条件，不能签同 token 或跨用户语义兼容。§7 的 12 张 A100 80 GB、100 Gbps、作者请求人口和阈值下，PM/PS baseline、P95、SM 利用率和通信差额各自成立。移除近似投机或 locality 的对照说明资源收益依赖系统组合，本版的代理证据留日报。

### [PoLL v1](https://arxiv.org/html/2404.18796v1#S2)

原榜 #577。§§2–3 的 Command R、Haiku、GPT-3.5 逐一按同协议评审，QA 用 max 二值票，Arena 用平均评分及顺序控制；这些聚合规则代表不同误差偏好。§4/T1–4 同人类标注比较一致性、排序、自族偏差、调用价格和延迟，优劣随数据、评审提示与对照而变。Ch66 关于同题错误相关、共同错答与独立人评的约束已能解释此结果，模型族不同不保证误差独立。

### [Seismic v1](https://arxiv.org/html/2404.18812v1#S5)

原榜 #583。§§4–5/Fig. 3 探索保留倒排项的高权重部分，按几何相近分块，用裁剪的坐标最大值摘要粗筛，最后正排完成选中候选的点积。裁剪或量化可破坏原摘要上界，近似候选也会在精排之前损失召回。§7 的单线程 MS MARCO 结果需按同召回比较访问量、索引内存和查询延迟，不能据此宣称 exact top-k。

### [Benchmarking Benchmark Leakage v1](https://arxiv.org/html/2404.18824v1#S3)

原榜 #589。§3 建构同类参考题，分别看回答概率与续写重合，§4/Fig. 3 在有暴露标签的小范围模拟中对比增量预训和 SFT 的灵敏度；§5 要求把时间、样本难度和模型可观察性一起比较。同一风格、训练和测试集共同暴露以及黑盒不可见 logprobs 均会影响解释，异常只支持定点排查。

### [Kangaroo v1](https://arxiv.org/html/2404.18911v1#S3)

原榜 #626。§3/Fig. 2 用固定浅层加训练 adapter 和共享 LM head 提案，Eq. 4 只改变草稿停止；目标完整路径检查真实前缀，仍由对应接受算法决定是否提交。§4/T1–3 对 Vicuna 7B/13B、Spec-Bench、单序列的 head/depth 与阈值比较区别平均提交量和整段延迟。置信未给跨工作点校准，低精度或随机运行的分布条件必须单独核实。Ch48 已覆盖前缀生存、目标验证与在线控制。

### [Temporal Scaling Law v1](https://arxiv.org/html/2404.17785v1)

原榜 #97。§3.2–3.4/Figs.2–4 以有限 NTP 模型和 IID/OOD 验证集拟合位置倒数曲线，再预测后续训练点。§4 对照位置等权和位置加权，先期不均衡与较后期近似同速是两种读数。改变长度、数据混合或模型族后要重估外推误差。

### [Swallow 日语续训 v1](https://arxiv.org/html/2404.17790v1)

原榜 #100。§3.1–3.4 和 §5 对原 Llama 2 比较词表扩展、固定训练人口和翻译平行料。序列缩短与不同任务质量分开，摘要有退步；轮次和实际 token 开销不能用字符比替代。同日 [2404.17733v1](https://arxiv.org/html/2404.17733v1) 是同团队同语料体系的构造和质量观测，合并到此家族，只把独立采样流程作语料作用。[作者模型旧发布](https://swallow-llm.github.io/swallow-llama.en.html) 已有 2023-12 与 2024-02 权重和词表，本窗只采用原技术稿的差别对照。

### [PDoctor v1](https://arxiv.org/html/2404.17833v1)

原榜 #123。§§3–4 检查真实执行计划是否满足已知时序和依赖，§§5–6 区分约束违反和仍能生成最终自然语言答复。只采用良性合成任务的离线 oracle 权限，未讨论第三方系统或具有现实风险的示例。Ch79 由可验证状态和工具观测分开判计划/执行，覆盖该结论。

### [Ranked List Truncation v1](https://arxiv.org/html/2404.18185v1)

原榜 #298。原 §§3–6 比较词法/神经 first-stage、8 种截断规则和两类 re-ranker。在先取回池已漏选时，重排无法恢复，对直接检索较优的截断策略也可能在 re-ranker 的不同读入方式下改变排序。TREC DL 2019/2020 范围内分别看质量与截断长度，未给 RAG 回答正确或长上下文推理保证。

### [Noisy ICL v1](https://arxiv.org/html/2404.18191v1)

原榜 #302。§3 与 T1 检验学习目标简单函数族中，随机及受控噪声下的误差阈值；§4 额外改变训练中标签噪声，在受测条件里提高某些测试噪声的耐受性。不能由概率阈值推自然文本 ICL 抗污染，也不能据此建议为生产标签随机加噪。

### [Paint by Inpaint v1](https://arxiv.org/html/2404.18212v1)

原榜 #315。§3 构造同背景有无物体的成对样本，将已知编辑位置与语言描述绑定。§5 的人评及同任务对照看保持背景和添加物体，§6 展到更广编辑但依赖筛选。因编辑失误会进入训练目标，应保净化成本和覆盖变化，不能以生成编辑对的数量换取所有对象身份可靠。

### [SOUL v1](https://arxiv.org/html/2404.18239v1)

原榜 #325。§4 以对角曲率近似改变局部参数更新，§5.1–5.2 的 TOFU 用同基座对照优化器、忘记目标和剩余任务。生成不出指定序列可以来自拒绝或行为转移，不能当训练数据已经从参数、模型族或下游资产彻底删除。数据删除承诺要求可独立验证的程序。

### [LEGENT v1](https://arxiv.org/html/2404.18243v1)

原榜 #326。§§3–4 分别给场景生成、行动接口、路径和轨迹采样，§4.4 的原型对照由模拟器检查可完成性。大量场景不等新的视觉-动作泛化，固定动作集、渲染和仿真规划器偏差限制迁移，不能当现实机器人操作安全论据。

### [U-Nets as Belief Propagation v1](https://arxiv.org/html/2404.18444v1)

原榜 #429。§§2–4 明确有限状态层级树、转移机制及观测噪声，分别把 upward 计算和双向消息映射到 classifier 或 denoiser。传播近似误差与训练全网找出该构造是两个问题。对非树形、未知依赖的实图或任意 diffusion 过程不能用这项证明替代估计验证。

### [HFT v1](https://arxiv.org/html/2404.18466v1)

原榜 #440。§§2–3 区分先全训再 reset 的试验与训练时冻结半数的路径。§§4.1–4.3 比较 SFT/DPO、顺序任务和选择策略。保旧任务只由实测正确率支持。保持模型结构并不使计算、optimizer state 或可训练维度自动与全量、LoRA 对齐。

### [Parametric Knowledge Attribution v1](https://arxiv.org/html/2404.18655v1)

原榜 #518。§§3.2–3.4 构造从神经元找训练实例与从实例找影响神经元的比较路口。§§5–6 分开充分性、完备性、删除/重调效果与同一套问题词表。结果支持两类归因的覆盖不同，不能认证唯一知识位置或训练样本因果列表。

### [FeDeRA v1](https://arxiv.org/html/2404.18848v1)

原榜 #598。§4.1 按 SVD 设定适配器，基底减去对应低秩初项保持初始合成权重。§§5.1–5.4 分开 RoBERTa/DeBERTa、训练轮次和固定目标质量下的 Jetson 结果。联邦客户端异质性和本地/通信预算须同步核对，协议不自动提供差分隐私。

### [Belief Directions v1](https://arxiv.org/html/2404.18865v1)

原榜 #606。§§3.1–3.2/T1 明确分开真值、条件和探针误差，§4.1–4.2 比较无关前文造成的漂移与受控表示干预。后者只能支持部分路径的功能关系，不能由探针分数证明模型拥有稳定的信念坐标或所有任务的可解释因果链。

### [More RLHF, More Trust? v1](https://arxiv.org/html/2404.18870v1)

原榜 #609。§3.1–3.7 分开 SFT、PPO、DPO 与不同信任评价人口。局部毒性、刻板偏差、事实准确等轴有不一致变化。保留实际基座、偏好数据和独立测试，不能由算法名、训练奖励或总体平均推出认证。Ch31 的偏好代理、质量与安全解耦已有对应论证。

### [AIME-v2 v1](https://arxiv.org/html/2404.18896v1)

原榜 #621。§§3.1–3.2 用在线数据补对应 action 经验，再引入具有独立误差的替代奖励。§4/Tables 及消融在 Control Suite/Meta-World 核学习曲线和长期质量；无法将没见过的状态或示范质量缺口等同于相同 rollout 收益，未给真实执行安全证明。

### [Stylus v1](https://arxiv.org/html/2404.18928v1)

原榜 #632。§§3.1–3.4/Fig.2 建作者描述增强、向量查找与多 adapter 选择，§4 分开来源数据、不同覆盖预算、专家与多模态评估。检索到的说明限制候选召回，混合模块还可能冲突；分数不能替代版本兼容或角色安全验收。

### [OpenAI Python SDK 1.24.0](https://github.com/openai/openai-python/releases/tag/v1.24.0)

[PyPI 第一份工件](https://pypi.org/pypi/openai/json)的 04-29 22:36:26.983380Z 已落 04-30 BJT，GitHub 标签显示美国 04-29。读 [c558f651 精确补丁](https://github.com/openai/openai-python/commit/c558f651df39f61425cd4109318f78ed94cbf163) 的 Chat 和 Assistants 类型更新。现有 `auto`、`none`、具名选择以外可用 `required` 要求模型返回一个或多个调用提议。类型和文档支持的是客户端对外声明。服务端是否遵守、可选工具的合法权限、实际执行、幂等和回传仍各有条件。Ch78 由可信执行器管理这几层责任，机制已有覆盖。

### [Titan Text Embeddings V2 公开接口](https://aws.amazon.com/about-aws/whats-new/2024/04/amazon-titan-text-embeddings-v2-amazon-bedrock/)

首发公告对象给出 256、512、1024 三种维度，并提到单位向量归一化。归一化的具体参数语义见后到的版本资料，本窗采用范围只限公告所述能力。较小向量会改变索引形状、存储容量与相似度的同配置比较。公告未给检索准确率保持百分比的完整数据、度量与比较协议，因此只留公开接口，不采用运行指标或训练推断。

### [Lina v2](https://arxiv.org/html/2210.17223v2)

原榜 Replacement #738。v1 Lita 已有训练通信 micro-op。v2 §§5、6.2、7.3 新增热度估计和放置，以及低频校正。A100 40 GB/100 Gbps 四节点上，Table 5–6 比较预测长度和工作负载，统计不足或重分流成本高时会回退。历史热度不是当步路由状态，所测 P95 不能泛化到任意 MoE/collective。

### [MLLM-Bench per-sample criteria v2](https://arxiv.org/html/2311.13951v2)

原榜 Replacement #893。v1 已有开放视觉题、相对偏好和顺序处理，v2 T1–2 把每题标准与被评模型的输入权限分开，T7 与附录 T14 才给同一子集和重复人评口径。judge 拒答、标准自身信息和标注维度的共变留下误差，不能从模型判断与人评相关推出准确金标。

### [Intention Analysis Defender v3](https://arxiv.org/html/2401.06561v3)

原榜 Replacement #934。对读 exact v2→v3，只取后者 Appendix T9 与主结果的运行和防护双读数；v2 已有分析式前置及普通帮助度对照。作者设置下低拒绝或高判断分均不足以认证实际安全，准确率、延迟及漏拒需分开看，不采用攻击提示、规避步骤或工具。

### [Pruning for Protection v2](https://arxiv.org/html/2401.10862v2)

原榜 Replacement #938。v1 已有 7B 跨底座和部分集总质量对照。v2 Fig.9 追加在同 Llama 2 7B 基座比较 attention-only、MLP-only 和全网络路径，Figs.7–8 仍显示别的基座响应边界。拒答比例只支持该测例和正常任务协议，不能用某稀疏度作安全保证。只采用防御测量。

### [Rethinking Proxy Rewards v2](https://arxiv.org/html/2402.03469v2)

原榜 Replacement #966。v1 §3 已用开放与闭合问题分支，已有 relevance、长度混合和 alignment tax。v2 §§4.1、5/Figs.2–3/5 新增与 Starling-RM-34B 的同跑轨迹。Vicuna 7B/13B 训练由 5K 延至 10K 后收益饱和且波动，单独长度代理的后期增分也可失配。类型标签和所谓 gold scorer 都有误差，较高偏好分不保证事实或所有任务保留。

### [Balancing Speciality and Versatility v2](https://arxiv.org/html/2404.10306v2)

原榜 Replacement #1091。[v1](https://arxiv.org/html/2404.10306v1) 与 v2 Appendix A.10.1 对读。两种等价的句子均值写法加入负号，随文仍以 LL 指正值及越小越优。需按实际负对数似然方向再读归一及 Vers 混合。主对照表未随文字差异变化，无法凭公式改字判断表格重算、实现代码或受测排序也变了。

### [Automatic BLAS Offloading v2](https://arxiv.org/html/2404.13195v2)

原榜 Replacement #1104。[v1](https://arxiv.org/html/2404.13195v1) 与 v2 §4/Table 5 对读。MuST 的 Strategy 1 在相同 28×2 配置的wall time 和 zgemm+data 两列由 58.9/16.4 变为 80.8/34.0 秒。Strategy 3 的配置同时变为 28×2，故该组自身前后数不能认作纯内存策略差异。预置的 Strategy 2 和原生 GPU 列保原值。同窗采用窄的表内排序及先触达策略适用边界，HPC BLAS 结果不能代 LLM 调度或任意 UMA 工作点。

### [T-CLAP v1](https://arxiv.org/html/2404.17806v1)

原榜 #109。§2.3/Figs.1–2 对同一事件内容构造不同时序，单独加入时序对比目标。§§3–4/T3–4 的文本→音频与反向检索用不同测试人口。固定 500K 步的 AudioLDM 更换条件编码器后，主观时序分提高，KL 并未同时改善。合成音频限制、语音和音乐未验证，不能从局部时序一致性推普适音质。

### [PromptReps v1](https://arxiv.org/html/2404.18424v1)

原榜 #419。§3/Fig.1 用末输入位置的 hidden state 作稠密读出，以同位置下一 token logits 的受限词表视图作稀疏读出。§§4–5/T1 的 BEIR 对照中，Mistral 7B 的稀疏相对稠密优势与 Llama 3 8B 的相反关系都存在。两套索引、混合权重、生成器前向与迁移成本尚需按各任务核实。

### [PriSampler v2 防御评价](https://arxiv.org/html/2306.05208v2)

原榜 Replacement #782。[v1](https://arxiv.org/html/2306.05208v1) 重点是图像合成。v2 §§4.4–4.5、Figs.7–9 与 Table 3 新增三个表格人口在 TabDDPM 条件下的防护评价和下游 F1，指标分别核算。仅采用有限防御检验，不使用或记录攻击流程、敏感属性估计与复现配置。所测风险变化不保证差分隐私或通用数据合规。

### [DaCapo v2](https://arxiv.org/html/2403.14353v2)

原榜 Replacement #1036。对读 [v1](https://arxiv.org/html/2403.14353v1) 的 §VII-F/Table V 与本版，v2 删除主动选样对照；旧 DC-ST 三模型结果含小幅正负变化，不能作为此版统一增益的依据。主调度及 ViT 对低精度敏感的证据原来已有，v2 补硬件综合、周期模拟和验证口径。本次只采用可复查的配置差与证据缩窄。

### [Llama Recipes profiler 分支 26e877fd](https://github.com/meta-llama/llama-cookbook/commit/26e877fd4278ee38be8d60a2d8daff8c6af73433)

公开事件 `37935293628` 为 04-29T23:36:31Z，属 04-30 BJT。原 [#433](https://github.com/meta-llama/llama-cookbook/pull/433) 04-15 即已开放。读取 [精确补丁](https://github.com/meta-llama/llama-cookbook/commit/26e877fd4278ee38be8d60a2d8daff8c6af73433.patch) 中 `FlopMeasure` 启停、累积 FLOP 数与墙钟差、过短任务的 guard 及训练循环中的可选读口。该分支提供的是经过 warmup 的特定区间读数，精确范围不同于完整训练步调度、GPU 指令吞吐或其它运行时。最终合入 05-01T21:02:56Z 属 BJT 05-02，保晚一日的主支版本角色。

## 5. 缺口与下一步

**本窗终态保留项。** 以下外部范围不用于正面证据、Books 或无遗漏断言：

- OpenAI、Anthropic、Google Research、Meta FAIR 与 Z.ai 的目标日旧 Research 历史全文，仅有可见日期段、目录或定点原件。取得一方目标日存档、具名技术发布及同一原件版本日期后，只重开对应来源及材料。
- Seed 论文缺 5 项，博客缺 29 项。MiniMax 英文与中文历史分别只到 2025-02、2024-10，未恢复 2024 年 4 月日目录。需要原发布记录和可确定日期的正文。
- Kimi 04-30 Tool Calling 只核到作者发布日志。最早取得的旧使用说明是 2024-08-10，当日实现、字段与语义变更不能由后来的页面倒推。若取得当日版本技术说明，可重开该条，不把后来的接口说明当作早期证据。
- 腾讯混元继续整源暂停，无访问。只在用户解除相应停止后定点恢复。

## 6. 复核

复核者：/root/week_acceptance（非本报告作者）

结论：通过

独立核对 14 个每日来源与 AWS 当期入口的窗口及保留项、两份同批次 arXiv 原榜，以及 §3、§4 的 38 个候选配对和实际可采用证据。22 项深入、16 项标准，其中 10 项重要修订或公开分支增量。对初稿的去重和证据定位问题逐项回读，并复查新增的 T-CLAP、PromptReps、PriSampler、DaCapo 与 Llama Recipes。后者核对同期公开分支 head、精确计数器补丁与次日主支合入。GitHub 正常额度恢复后 8 条指定分支都实得 HTTP 200，七空一含 16 条，并按工件用途筛选。

对撤回、重大修订、反向结论和防御性证据核必要前后版本。代表抽验还包括综述、单语任务、领域应用、早同核项目和普通重排，覆盖 N220、N247、N323、N463、C659、R766、R819、R878、R887、R964、R997、R999、R1027、R1032、R1078、R1081、R1087、R1099、R1101。1174 个榜位用于发现，其余明显未采用项未逐篇重读。Ch11 的 Scaffold-BPE 实际单段在部署后词表裁剪之前，写前及写后均过，复核了相邻范围和未改变的暂存对象 `62cc5f4f746…`。同章随后已有另一天的独立段落，两处按各自源标记核验。

V3、9 个本地链接及锚点、Markdown 空白和两侧 Git 差分检查均通过。§5 保留当期可读资料的外部缺口，当前无普通可执行余项。
