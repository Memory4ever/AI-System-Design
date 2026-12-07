# Daily Research — 2024-03-28

**规范：** V3
**窗口：** 2024-03-27 ～ 2024-03-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:57:35+08:00

## 1. 结论

ALISA 把同一请求的 KV 放置和恢复随长度切换；PAG 不需要删去外部条件，也能从同一去噪器构造结构较弱的参照分支。两点分别已写入 Ch45、Ch24 并完成写后核验。MLPerf Inference v4.0 新增两种有明确质量与工作负载协议的生成任务；DBRX 的同日发布与后续技术长文分别支持公开事件和架构描述，厂商成绩不能孤立出专家粒度的因果效应。

原始 CS 公告有 431 个 New、54 个 Cross、307 个 Replacement 分组条目；这是宽榜的未按主题筛选计数，不是日新增有效论文数。完成并独立复核 38 项：28 条 New 中的首次正文或同家族新实证、7 项重要修订和 3 个具名发布/协议事件。[发现记录](../_sources/daily-20240328/DISCOVERY.md) 给出停点、日期与排除依据；历史目录缺损和未验证工件继续在 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 三月末切片（03-25 至 03-29）；核本日 [NTIA 官方意见](https://openai.com/global-affairs/openai-s-comment-to-the-ntia-on-open-model-weights/) 材料性质 | 已检查 | 政策立场不提供新模型、发布实现或评价对照 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／Alignment 目录，Claude 3 03-04 至 04-02 作者发布和 03-27 域内定点补检 | 已检查 | 现代动态目录不是完整历史镜像；可见边界未识别本日新的合格技术正文 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 5 页](https://deepmind.google/research/publications/page/5/) 三月末，Blog 第 9 页 March 以及 [Google Research 三月归档](https://research.google/blog/2024/03/)；锁定两个 03-27 书目卡 | 已检查 | 书目卡只链 arXiv，两个确证正文见下一北京时间公告（§5） |
| SRC-META-AI | [Research](https://ai.meta.com/research/)／[Blog 第 8 页](https://ai.meta.com/blog/?page=8) 03-20 SceneScript 至 04-18 Llama 3，03-27 作者域定点，核与 MLCommons 的 Llama 2 合作 | 已检查 | Llama 2 测试协议归 MLPerf 同一轮，不列新的 Meta 模型发布 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)，核 Qwen1.5 与 03-28 正文 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 两端 | 已检查 | 03-28 中文与英文发布同家族，非本窗 |
| SRC-DEEPSEEK | [官方模型目录](https://deepseek.com/en/transparency/)、[DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL) 与 DeepSeekMath、DeepSeek-V2，按本日限主题/日期补检 | 已检查 | 当前站不提供完整三月流水；相邻版本不移入本窗 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 到可见下界 05-29，定点核 [Kimi Latest](https://platform.kimi.com/blog/posts/kimi-latest) 的回顾及 [MoonshotAI](https://github.com/MoonshotAI) 日期检索 | 受阻 | 无可重放本日技术目录或带日期正文；不把回顾当当天全文（§5） |
| SRC-TENCENT-HUNYUAN | 依本次授权暂停；未访问此源及不可分等价来源 | 受阻 | 未恢复授权，不计覆盖（§5） |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research) 的旧年份切片、[站点 release notes](https://docs.z.ai/release-notes/new-released) 和 THUDM／GLM 本日定点补检 | 已检查 | 可见目录并非历史发布流水；未识别可归属本日的正文 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 和 [论文目录](https://seed.bytedance.com/en/public_papers)；2024 API 论文页 0／20／40、博客 0／20 走至末页 | 受阻 | 实际可见 47／52 论文、2／31 博客；可见记录无本窗命中，未返条目的日期未知（§5） |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 当前可见记录与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 具名/日期补检 | 受阻 | 现目录和 4.5 代公开仓未恢复 2024-03-27 原始技术发布列表（§5） |
| SRC-XIAOMI-MIMO | [小米公司回顾](https://www.mi.com/global/about/) 与 [财报原文](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) | 不适用 | MiMo 项目首个开源推理模型在 2025-04，晚于本窗 |
| SRC-MINIMAX | [官方英文](https://www.minimax.io/blog)／[中文博客](https://www.minimaxi.com/blog) 可见切片、[MiniMax-AI](https://github.com/MiniMax-AI)／[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 和本日具名补检 | 受阻 | 可见原件未恢复本日作者技术发布记录；不以今天的目录证明当时没有发布（§5） |
| SRC-ARXIV | [原 CS 公告捕获](https://web.archive.org/web/20240327130858id_/https://arxiv.org/list/cs/new) 全公告分组读至尾；仅对合同主题同义表达、相关分类题名补检和具名修订筛选，非全榜逐条审阅 | 已检查 | 暂停材料与单列计量/修订限制见 §5；不证明无全域遗漏 |
| SRC-MLCOMMONS | [Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/)、[70B 特定协议](https://mlcommons.org/2024/03/mlperf-llama2-70b/)、[v4.0 结果工件](https://github.com/mlcommons/inference_results_v4.0) 及影响项 [结果更正](https://mlcommons.org/results-change-log/) | 已检查 | 只核此轮可比性，不扫全站，不采失效条目 |
| SRC-OPENREVIEW | 既有暂停对象及不可分等价材料不访问；仅按 paper 的原件链接检查本窗出现的既有身份/时间线索 | 受阻 | 暂停对象不计覆盖；不启动其他会议历史整池 |
| SRC-TENSORRT-LLM | MLPerf 提交触发具名实现核对；读 [厂商当日说明](https://developer.nvidia.com/blog/nvidia-h200-tensor-core-gpus-and-nvidia-tensorrt-llm-set-mlperf-llm-inference-records/) 和 v4.0 工件而非全量 release | 已检查 | 这里是已有候选的证据补足，未将提交组合或基础 TensorRT EA 按 TensorRT-LLM 新版计入 |
| 表外：[Databricks DBRX](https://www.prnewswire.com/news-releases/databricks-launches-dbrx-a-new-standard-for-efficient-open-source-models-302100601.html) | Databricks 署名同日发布稿、公司月报、Model Card 入口与次日技术长文定点补证 | 已检查 | 本日发布声明可验，原始权重当前不可匿名下载；工件复现隔离（§5） |
| 表外：[NVIDIA TensorRT](https://github.com/NVIDIA/TensorRT/blob/main/CHANGELOG.md#1000-ea---2024-03-27) | 近轮次资料触发底层编译器 10.0.0 EA 的具名日期和接口排查 | 已检查 | 官方 Changelog 的早期版本日不同于稍后 OSS tag；不代表当日 GA 或 TensorRT-LLM release |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MLPerf Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) | 2024-03-27 | 旧 GPT-J 负载不足以代替较大解码或扩散工作负载；增 70B 与 SDXL 的场景、质量和提交规格，选择测试和比较资格需重绑；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-contract-还必须管理配置样本身份与工作负载状态) |
| [Databricks DBRX](https://www.prnewswire.com/news-releases/databricks-launches-dbrx-a-new-standard-for-efficient-open-source-models-302100601.html) | 2024-03-27 | 大规模 MegaBlocks MoE 的发布实例；同家族后续细节表明活跃比例不固定专家粒度，模型质量、常驻和执行成本需分开验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE`，[Ch21](../../../../books/part-02-model/21-moe.md#total--active-parameters-只是约束坐标不是架构答案) |
| [TensorRT 10.0.0 EA / weight stripping](https://github.com/NVIDIA/TensorRT/blob/main/CHANGELOG.md#1000-ea---2024-03-27) | 2024-03-27 | 已有 weightless 标记后，EA 增 ONNX 权重 refit 入口，计划与权重可分开交付但须共同验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限 EA 行为变更，非引擎替换通用机制 |
| [The N+ Implementation Details of RLHF with PPO](https://arxiv.org/html/2403.17031v1) | 2024-03-27 | 模型规模趋势难复现；以开放 TL;DR PPO 管线复现并暴露终止、归一与长度混杂，选评估及实现对照不能只写 PPO；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限复现与版本实现诊断 |
| [MetaAligner](https://arxiv.org/pdf/2403.17141v1) | 2024-03-27 | 不对每个上游策略重新训练；把指定偏好改写放在独立条件模型，以额外生成换策略复用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据限原度量和数据人口 |
| [RepairAgent](https://arxiv.org/html/2403.17134v1) | 2024-03-27 | 固定修补循环难吸收反馈；以状态图限定可用工具并交替定位、修复和验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：版本化基准上的防御性通用程序修复案例 |
| [Output Format in Code Translation](https://arxiv.org/html/2403.17214v1) | 2024-03-27 | 执行基准误把输出解析失配当翻译错；用同配置改变解析并保反向模型例，要求拆分成功分母；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CodeNet 有限 harness 的协议反例 |
| [Vulnerability Detection: LLM Capability Study](https://arxiv.org/html/2403.17218v1) | 2024-03-27 | 正常代码生成榜分不能替代侦测能力；同根配对的受测模型常判不出差异，拒绝审计门以通用评分替代；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只采用防御性评估反证，不转载样本或攻击流程 |
| [TwoStep](https://arxiv.org/html/2403.17246v1) | 2024-03-27 | 联合状态搜索难扩；LLM 只提副任务，符号规划器和共同环境执行负责成败，重分 proposal 与可执行证明；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个 actor 与显式符号域的有限实例 |
| [ALISA](https://arxiv.org/html/2403.17312v1) | 2024-03-27 | 固定 offload 不能适配序列增长；按容量与搬运/重算临界点切换 KV 恢复；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE`，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#完整可寻址历史与-hbm-residency-可以分离) |
| [Perturbed-Attention Guidance](https://arxiv.org/html/2403.17377v1) | 2024-03-27 | 无外部条件时无法构造 CFG 对照；同权重替换局部 attention 得退化分支，结构引导不必依赖去条件；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)（`SF-2024-ARXIV-2403-17377` 段） |
| [Generalization Error Analysis for Sparse MoE](https://arxiv.org/html/2403.17404v1) | 2024-03-27 | 稀疏计算量下降并不自动代表泛化更好；有限假设下风险界分专家、路由和激活稀疏，需另核统计条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限理论界，不提供现代模型经验外推 |
| [EREN](https://arxiv.org/html/2403.17431v1) | 2024-03-27 | 直接拼接所有编辑会污染无关请求；独立粗检索、读证据的 scope 核验和无关回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：覆盖不足与释义匹配的有限模型编辑实证 |
| [Naive Bayes-based Context Extension](https://arxiv.org/html/2403.17552v1) | 2024-03-27 | 在 2023 作者公开机制之上新增多示例 ICL／PCW 与采样退化对照；2 + 1 + 2 = 5（只评新增实证） | 标准完成 | 仅报告：不把实证版本当发明日 |
| [Dual Memory Networks](https://arxiv.org/html/2403.17589v1) | 2024-03-27 | 只有静态少样本 cache 不消费在线分布信号；按伪标签写入隔离动态 bank，需把历史测试输入定义为实验条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉分类任务的在线适配对照 |
| [Fully-fused MLPs on Intel Data Center GPUs](https://arxiv.org/html/2403.17607v1) | 2024-03-27 | 小 MLP 多层往返全局内存；把中间激活留寄存器/共享本地内存，改变带宽受限边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄层型 kernel 的数据驻留示例，不采用科学应用或大模型倍率 |
| [Fake or JPEG?](https://arxiv.org/html/2403.17608v1) | 2024-03-27 | 跨生成器检测可学到图像来源的 JPEG/尺寸捷径；约束后测试矩阵改变，需记录预处理人口和标签共变；2 + 2 + 2 = 6 | 深入完成 | 仅报告：GenImage 对比反证，不采用检测器或背书溯源 |
| [Language Models for Text Classification: Is In-Context Learning Enough?](https://arxiv.org/html/2403.17661v1) | 2024-03-27 | 少样本 prompting 并非替代监督小模型；任务分层和标签资源能反转选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：历史骨干、预算与任务测量切片 |
| [PlainMamba](https://arxiv.org/html/2403.17695v1) | 2024-03-27 | 帧行列线性化令 2D 邻接和方向隐没；扫描路径保持相邻并显式进入 recurrent state update；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉 SSM 的受限骨干设计 |
| [MEP](https://arxiv.org/html/2403.17698v1) | 2024-03-27 | 单距离核产生固定衰减轮廓；多核合并出不同尾部及短长段权衡，须核 logits／归一边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有反例的困惑度外推，不采未经核实的实现语义 |
| [TinySaver](https://arxiv.org/html/2403.17726v1) | 2024-03-27 | early exit 不必共享大模型骨干；独立小模型先筛，保留失败双路径与阈值匹配的成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像分类，不类推精确 LLM 解码 |
| [Mixture of Low-Rank Experts](https://arxiv.org/html/2403.17749v1) | 2024-03-27 | 多个密集预测专家不必全保大型卷积；线性低秩分支推理时可重参数化，训练态 BN 仍需分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限此任务级 router 与卷积模型 |
| [TWOLAR](https://arxiv.org/html/2403.17759v1) | 2024-03-27 | 在线大模型 listwise 排序调用贵；四种初召回造训练组，再蒸馏为双 logit 差的 pairwise 排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定候选范围与教师成本的重排实例 |
| [CropMAE](https://arxiv.org/html/2403.17823v1) | 2024-03-27 | 对象对应表示不总需相邻视频帧；同帧裁剪配对和高 mask 仍能迁移，不能把传播成绩当运动建模证明；2 + 2 + 2 = 6 | 深入完成 | 仅报告：传播任务上的训练数据反证 |
| [Ch3Ef](https://arxiv.org/html/2403.17830v1) | 2024-03-27 | 沿已有 ChEF recipe 框架补出 A3 指令对齐下 helpful/honest/harmless 对照，不把旧模块化接口重算为新增；2 + 1 + 2 = 5（只评 A3） | 标准完成 | 仅报告：限 A3 对照，非通用价值对齐 |
| [MASF](https://arxiv.org/html/2403.17870v1) | 2024-03-27 | 直接跨噪声时刻平均有分布漂移；投到估计净样本空间后以频带时钟聚合，修改采样而不重训；2 + 1 + 2 = 5 | 标准完成 | 仅报告：匹配 NFE 的生成质量实证 |
| [AgentStudio](https://arxiv.org/html/2403.17918v1) | 2024-03-27 | 固定轨迹难比较多种正确路径；统一观测/行动并显式绑定 reset、结果验证与 critic 自评；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#起始状态可重演数据与真实副作用共同限定环境) |
| [LISA](https://arxiv.org/html/2403.17919v1) | 2024-03-27 | PEFT 不必限制每次更新的秩；阶段轮换允许原模型层全维更新，内存预算转向同时活动层；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA`，[Ch30](../../../../books/part-04-training-system/30-lora.md)（原参数层的轮换） |
| [Attention Interpolation of Text-to-Image Diffusion](https://arxiv.org/html/2403.17924v1) | 2024-03-27 | token/latent 插值并非同一语义路径；分别插 K/V 与插 attention 结果会改变端点相互作用和测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像插值 Pareto 取舍 |
| [SLEDGE](https://arxiv.org/html/2403.17933v1) | 2024-03-27 | 重放有限录制场景难控覆盖；生成 lane/agent 初始资产再交模拟器，需区分场景分布与转移模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：驾驶仿真场景，不作控制上线或安全结论 |
| [OmniVid](https://arxiv.org/html/2403.17935v1) | 2024-03-27 | 不同视频任务难共享输出头；用词项、时间 bin 与空间框联合成序列，任务差别移到词表语义、条件和损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统一输出接口的受限多任务实证 |
| [RLCF v2](https://arxiv.org/html/2309.17078v2) | 2024-03-27 | 增加稀疏文档扩展与更多骨干/语言的证据，细辨奖励是否只服务密集检索；重要修订，不重复评分 | 深入完成 | 仅报告：修订限已知检索评价 |
| [PolyGRAD v3](https://arxiv.org/html/2312.08533v3) | 2024-03-27 | 扩充 noisy state 和 classifier guidance 的差异、policy action 尺度校准；重要修订，不重复评分 | 深入完成 | 仅报告：不升格为无偏 on-policy 转移 |
| [Pitfalls of Knowledge Editing v4](https://arxiv.org/html/2310.02129v4) | 2024-03-27 | Distortion 指标从计数修成归一比例，影响失败门资格；重要修订，不重复评分 | 深入完成 | 仅报告：不采未获评分运行配置支持的旧失真数字 |
| [Blinded by Generated Contexts v4](https://arxiv.org/html/2401.11911v4) | 2024-03-27 | 新增 BM25/人工 gold 上下文作对照，检验偏好是否只由单一检索器造成；重要修订，不重复评分 | 深入完成 | 仅报告：受限检索反证 |
| [Tandem Transformers v3](https://arxiv.org/html/2402.08644v3) | 2024-03-27 | 修正主干输入的索引表达和表中单元归属，限定 draft 使用的状态版本；重要修订，不重复评分 | 深入完成 | 仅报告：不从公式和聚合分改签运行速度 |
| [GRACE / Pretraining Data Unlearning v2](https://arxiv.org/html/2402.11537v2) | 2024-03-27 | 更新数据影响对照、再训练条件及跨语料解释；重要修订，不重复评分 | 深入完成 | 仅报告：从干预后表现作筛查，不做训练数据归因定律 |
| [ESREAL v2](https://arxiv.org/html/2403.16167v2) | 2024-03-27 | 新增 COCO 评价和详细训练/重建记录，核幻觉下降与通用 caption 质量；重要修订，不重复评分 | 深入完成 | 仅报告：重建代理与评价人口受限 |

## 4. 证据与知识整合

### [MLPerf Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/)

官方消息 `article:published_time` 为 `2024-03-27T14:56:00+00:00`。v4.0 新增 Llama 2 70B Chat/OpenOrca 与 SDXL/COCO2014；前者 [v4.0 协议](https://mlcommons.org/2024/03/mlperf-llama2-70b/) 把 ROUGE 对参考模型的门槛、负载场景和 token 级时延分开，实际 70B 提交均满足 99.9% 相对质量档。Server 的 TTFT ≤2 s、TPOT ≤200 ms 不是 Offline 的裸吞吐约束，也不是生产任意请求长度的 SLA。核过 [8×H200 141 GB 系统说明](https://github.com/mlcommons/inference_results_v4.0/blob/main/closed/NVIDIA/systems/H200-SXM-141GBx8_TRT.json) 与 [Closed 99.9 Server performance 日志](https://github.com/mlcommons/inference_results_v4.0/blob/main/closed/NVIDIA/results/H200-SXM-141GBx8_TRT/llama2-70b-99.9/Server/performance/run_1/mlperf_log_summary.txt)：preview、TensorRT 9.3/CUDA 12.2，该文件是 PerformanceOnly，另有准确率运行，非每个请求联合测质；不采倍率，也不把 preview 当 available。SDXL 的质量与工作量分母不可用 LLM 的 ROUGE/token 指标替代。[后续 Changelog](https://mlcommons.org/results-change-log/) 的 Dell 4.0-0038 preview 失效明确不作为证据。Ch66 的配置/样本/场景、质量与测量路径已承担比较合同。

### [Databricks DBRX](https://www.prnewswire.com/news-releases/databricks-launches-dbrx-a-new-standard-for-efficient-open-source-models-302100601.html)

Databricks 署名发布稿标明 `2024-03-27 08:00 ET`（当日 EDT，对应北京时间 `2024-03-27 20:00`），正文已披露 DBRX 基于 MegaBlocks MoE 并指向分发入口。[技术长文](https://www.databricks.com/blog/introducing-dbrx-new-state-art-open-llm) 的 `datePublished=2024-03-27T18:34:00+0000` 对应北京时间 `2024-03-28 02:34`，用于补证同一发布细节，不作当日首发时间。该文的「What is DBRX?」、表 5、图 2描述 decoder-only MoE 的 132B 总参数、36B 活跃参数和 16 选 4；相比 8 选 2 组合更多，不代表所有组合都有数据支撑、负载均衡或执行收益。Base／Instruct 身份有官方长文及 [vLLM 下游支持请求](https://github.com/vllm-project/vllm/issues/3658) 相佐；[Transformers 模型文档](https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/dbrx.md) 说明原 Instruct 后来已关闭，再上传不是本次检验的原 checkpoint。

表 5 的代理小模型在数据、参数与 FLOP 归一口径上并非只变专家粒度的消融。图 2 才是在 TensorRT-LLM、16 位优化执行、整节点 TP、约 2,000 输入／256 输出、每秒新增 1 用户的对比；不同模型最优旗标不固定，GPU 具体型号/并发分布/同质量 SLO 在该图口径未披露，不复述宣传倍率。产品 8-bit API 峰值是另一个工作负载/精度与产品入口，不能归到图 2 或 MLPerf。Ch21 已有 expert 粒度和 total/active、路由、驻留/通信的分账；本日只多一个模型坐标。

### [TensorRT 10.0.0 EA / weight stripping](https://github.com/NVIDIA/TensorRT/blob/main/CHANGELOG.md#1000-ea---2024-03-27)

官方变更日志把 03-27 视为基础 TensorRT EA 日；其 [GitHub tag 发布](https://github.com/NVIDIA/TensorRT/releases/tag/v10.0.0) 晚于窗口，并非据之反推本日。9.2 已有 weightless 标记，10.0 EA 的具体新接口是新增 weight-stripped 示例和从 ONNX 填回权重的 IParserRefitter；[后来的 10.0 技术说明](https://developer.nvidia.com/blog/?p=82402) 用 identical-weight refit 和 plan stripping 解释约束，而不替代当日源码证据。系统收益是避免重复交付同份权重，代价是原始权重可访问性、拓扑/权重身份、冷启动填回与兼容验证；不能推出模型权重变小、任意权重同 plan 可互换或线上吞吐提升。不与同日 MLPerf 中的 TensorRT-LLM 实现包合并。

### [The N+ Implementation Details of RLHF with PPO](https://arxiv.org/html/2403.17031v1)

v1 §§3–7、图 1/11/12、附录 A：[作者仓](https://github.com/vwxyzjn/summarize_from_feedback_details) 可核 SFT→RM→PPO 脚本、四随机种子与评估脚本；未运行。1B／2.8B／6.9B Pythia、同学习率条件下区分 SFT ROUGE、RM 验证正确率和 GPT-3.5 比较参考摘要的 PPO 胜率；实现把 EOS 受限采样／未结束替代奖励与逐 token reference log-ratio KL 分开，advantage whitening 不等于先改 reward 分布。图 11 总胜率差带有长度混杂；图 12 按长度比后 whitening 两臂相近，PPO 对 SFT 的优势仍在所示切片；选择进入长度组不是反事实因果配对。对旧 OpenAI 1.3B checkpoint 的横向比较不等同同骨干同 evaluator；不推全域、硬件收益或独立人类偏好。

### [MetaAligner](https://arxiv.org/pdf/2403.17141v1)

v1 §§3.1–3.4、4.1–4.3、表 2：冻结原 policy，将弱回答与目标标记给独立 SFT 改写器；保留 equal-preference 训练而非一概拒收。IMHI 训练集 7.2K 人工配对，1.1B／7B／13B 改写器复用多种原 policy，主要比较 GPT-4 对指定目标的偏好；表 2 有部分切片负值。训练资源与原 policy 解耦不等同完整生成更便宜：首次回答、二次生成与别的目标回归均付费。未见详细同线上时延/流量 SLO；不从目标标记与有限零样本评价推出跨域、任意目标或临床结论。

### [RepairAgent](https://arxiv.org/html/2403.17134v1)

v1 §§III-C/E、V 的表 III、图 5、§VI：状态机限制阶段可用工具、修补/验证与原验证反馈相扣；不复述可操作利用流程。Defects4J 的 835 Java 缺陷中有 186 个通过既有测试、164 个另经作者与开发者改动语义比对；ChatRepair 162 是不同系统/搜索预算，不把相近总数或 39 个独有成功当机制因果。§V-C 把约 270K token 报为中位数（摘要表述不一致，故只按正文）；失败样本更昂贵，未给同等预算的所有 tool-flow 消融、生产环境状态和安全保证。保留现有测试、代码审查和权限边界。

### [Output Format in Code Translation](https://arxiv.org/html/2403.17214v1)

v1 §§3.2–3.5、§§5–6 表 2 与 §8：11 模型、3,820 CodeNet 配对、五语言、greedy/vLLM（4×RTX 6000 上运行样本按模型不同 TP）。Vanilla 输出直接执行与同输出加提取，区分解析/编译/已知用例通过；受控提示和提取一起改，后者不隔离 prompt 因果。Mixtral 在受控提示+该 regex 下编译为零而 vanilla+regex 非零，是模型/解析耦合反侧；百分比叙述与表 2 某些列不一致，采用表内该方向差，不转贴错列整体率。库/语义兼容与每样本一个测试用例仍限制正确性证明。

### [Vulnerability Detection: LLM Capability Study](https://arxiv.org/html/2403.17218v1)

只审防御性评估：v1 §§II-B/D、III-B 图 3/表 III。11 个受测模型在 50 对修补前后样本、模型内使用所选评估条件并跨三次随机种子比较，paired balanced accuracy 约 0.50–0.56，另 50 个非配对例为 0.50–0.63；配对平均 76% 未能区分，且代码生成基准强不对应侦测稳定。表 III 区分两边都判错与根本无法区分。标注样本不是现实漏洞人口、最优提示选择与解释评分也不是独立安全认证。论文不能替代静态检查、人工审计和复核；不保漏洞样例、复现场景或利用细节。

### [TwoStep](https://arxiv.org/html/2403.17246v1)

v1 §§III–V 表 I/III：由 LLM 提 helper 子目标，翻译到 PDDL 后符号求解，helper 的实际状态转移补进主计划的起点，并在共享状态中测试并行依赖。5 个符号域、各 20 个规划问题同 SA/MA PDDL 比，既要计子目标两次调用，也看解出时长、并行步数和成功，不由单个规划快推出执行最短；TYREWORLD 的较大子目标也可拖长搜索，完整 MA 搜索在部分域找到更短执行。具名模拟环境不等开放或物理场景；子目标错、依赖不独立时应保原规划和验证。

### [ALISA](https://arxiv.org/html/2403.17312v1)

v1 §§IV-B、V-A/B、Alg.1–2、§VI 图 8–12：用 local recent window 保住短邻域并产生届时的历史 token 选择；选择决定读什么，三阶段调度决定从 GPU、主机或重算获得被选 KV，INT8 是另一数值改动。真实转折取决于主机容量/链路、搬运和重算比、temporaries 与质量门；选 token 不是 PagedAttention 的识别页替代。

端到端 Alpaca 128→512 token、batch 4–64，较小模型用 16/32 GB V100，大模型用 80 GB H100、Xeon 128 GB 和约 20 GB/s 主机链路。图 12 固定 OPT-30B/H100/B64 拆不同阶段的 compute、I/O 和内存；图 9 是 80% sparsity 的作者配置，Alpaca 质量报告仍有退化，vLLM/FlexGen 的缓存/卸载能力不等价；§VI-A 对 throughput 的文字分母疑倒写，故不采用其 headline 倍率。没有可直接转用的在线尾延迟、输入长分布和等质量结论。已写入 [Ch45 真实段落](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#完整可寻址历史与-hbm-residency-可以分离)（`SF-2024-ARXIV-2403-17312`），写后核过相邻 host backing 与恢复起点两段。

### [Perturbed-Attention Guidance](https://arxiv.org/html/2403.17377v1)

v1 §4.1–4.2、§5.3/表 2、§5.5 与附录 A.6/F：同输入与条件，对照分支在选定的 self-attention 层用 identity 去掉跨位置混合，用正常预测与退化预测的差作为采样引导；不需要 classifier、重训或取消文本条件。ADM/SD 的常规、无条件和与 CFG 并用对照支持有限结构改进；强调所需两个前向、选层及过强 scale 过饱和。单 RTX3090、batch 1 的去噪迭代约 19.16 iter/s 无引导、12.68 PAG、12.67 CFG，不是完整 pipeline 或服务 SLO，精度等未披露。已写入 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) `SF-2024-ARXIV-2403-17377`，与前一共享初态和后续 capacity guidance 的近邻写后对读：差值不是图像真实性梯度。

### [Generalization Error Analysis for Sparse MoE](https://arxiv.org/html/2403.17404v1)

v1 §2.1–2.2、§3 定理 1／推论 4：有界 Lipschitz 损失与定义的独立采样假设下，经验到总体风险项拆成专家类 Rademacher 复杂度、路由类 Natarajan 维和选择集组合，固定专家总数时减少 top-k 可收紧界的一项。神经网络实例还要输入与权重范数条件；上界变化不等实际最优风险改善，更不含现代 soft router、负载或通信的完整训练行为。没有运行实验，硬件/精度/SLO 不适用。

### [EREN](https://arxiv.org/html/2403.17431v1)

v1 §3.2、§4.3、§5.2–5.5：冻结 FLAN-T5，先 Contriever top-5 缩候选，再判断笔记是否回答任务；无关时走无上下文原模型，改动保存在自然语言笔记库，不是权重更新。CounterFact/FC 的 edit success 与保留原行为分开，多条编辑/更难邻近干扰与检索消融支持 relevance gate 的设计；检索 miss 无法靠 reader 修好，原模型回退也不保证正确。另付检索、判读与生成，测试最大输出 20/10 token，部署 batch/并发/硬件和完整费用未披露。

### [Naive Bayes-based Context Extension](https://arxiv.org/html/2403.17552v1)

[苏剑林 2023-05-23 正文](https://kexue.fm/archives/9617)及 [05-31 更新](https://kexue.fm/archives/9632) 已公开空上下文校正、窗口池化及有序上下文失配。新论文只采用 §§3–4 的 ICL 多示例与 PCW 等对照及 §Limitations，不重认机制首发。匹配单窗口条件下更多可访问示例支持部分分类和多选任务；greedy 和 random sampling 的差异、completion/依赖次序任务的反侧提醒窗口间并无联合 attention。一个窗口的长度上限不再等于可汇聚的总 token 量，也不能说单次算力/内存不变。

### [Dual Memory Networks](https://arxiv.org/html/2403.17589v1)

v1 §§3.1–3.3、4.1–4.2：对 CLIP 的文本预测用伪标签、增强/置信挑选，把历史测试图特征 bounded 地写到动态 bank；少量真实标签支持的静态 bank 分开。11 个分类数据集和 ImageNet 四分布移位对照，冻结 ResNet-50／ViT-B/16，零样本的类别原型仍具备测试时输入历史，不可和严格 IID 单样本无状态方式当成同访问预算。错误伪标签、顺序、跨用户状态和增加比对费另核，不从视觉分类收益推出 Agent 长期记忆或稳态迁移。

### [Fully-fused MLPs on Intel Data Center GPUs](https://arxiv.org/html/2403.17607v1)

v1 §§III-A/C、IV-A：低宽 MLP 让子组的矩阵 tile 在 register/SLM 之间交接，避免各层结果回写全局；roofline 与同类 tiny CUDA kernel 的比较，是宽度、batch 和所用 Intel Max 1550/H100 实现的受限工作点，跨设备与框架不是独立变量。更宽/形态变化会增加 register/SLM、同步与 occupancy 压力；运行在小 MLP 不认证 LLM Transformer 端到端吞吐。只收 kernel 适用边界，不开展文中科学应用。

### [Fake or JPEG?](https://arxiv.org/html/2403.17608v1)

v1 §3、§4.1–4.3 表 3–4：对 real/fake 缩小 JPEG 来源差或匹配 512 尺寸切片，重新训练同 ResNet50/Swin-T 并评估受测生成器矩阵。JPEG 匹配对轻压缩等级的改善大于重压缩；尺寸过滤改变样本数和可比较人口，不能把联合后增益独归一个因素，更不等所有来源生成图片可检测。可采用结论是同时验分组和去混杂是否改变测量，不用单数据成绩批准部署。

### [Language Models for Text Classification: Is In-Context Learning Enough?](https://arxiv.org/html/2403.17661v1)

v1 §§3–4.3 图 2–3：16 个二类/多类/多标签数据，Flan-T5/LLaMA 的零/一示例 prompting 对 RoBERTa、T5 等有监督；micro/macro F1 与无效标签分开。标签少时部分二类/多类任务 prompting 占优；全标注对照及复杂任务可反转。全标注预算显然不同，所以不能指称纯架构因果；历史模型和 prompt、标签映射限制外推，未做同线上成本与延迟比较。

### [PlainMamba](https://arxiv.org/html/2403.17695v1)

v1 §§3.2–3.4、4.1/4.4 表 6–7：不分层的同宽 SSM 骨干用四条相邻位置扫描路径，以方向／起点 embedding 加到离散化输入映射，而不是把 1D 位置当成唯一 2D 关系。固定主要训练设定下，ImageNet ViM/VMamba block 对照与深宽消融约束了贡献：36 层比 24 层更贵且该点 top-1 持平，不能把算量、耗时与方向注入单独等同。COCO/ADE20K 可用于检查视觉迁移，不据此说语言 SSM 或任意分辨率比 attention 快。

### [MEP](https://arxiv.org/html/2403.17698v1)

v1 Methods Eq.14–15、25–28：混合不同距离核可写成加 log-kernel 的 logit 或对普通 softmax 权重乘 kernel 后重新归一；论文“post-softmax 加 bias”的文字与该式不一致，不能照字面实现，原 [ALiBi](https://arxiv.org/abs/2108.12409) 也是给 query-key logits 加距离偏置。Experiments 表 2–4 的 GPT-NeoX 训练于单 A100 40 GB，比较 OpenWebText2／GitHub／arXiv 在训练长度 512 及更长序列上的困惑度。部分短长度 T5 较好，参数化分支在 arXiv 不胜 Kerple，未提供下游检索、独立 attention 实现或实际成本证据；只取多核衰减的有条件实证，不进入 Books。

### [TinySaver](https://arxiv.org/html/2403.17726v1)

v1 §3.1–3.4、§4/Table 1：与把退出头挂在同一骨干不同，独立小模型先给答案和置信度，低置信还要完整运行大模型；用训练集门槛及小／大模型匹配筛选，再看 ImageNet-1k 的准确率—FLOPs 曲线，44 模型池有强弱配对，阈值由验证人口决定。失败请求的双前向与显存、batch launch 等成本没有被 FLOPs 比例自动覆盖；它不是逐 token 验证/拒绝采样的 exact speculation，也未验证 LLM 推理。

### [TWOLAR](https://arxiv.org/html/2403.17759v1)

v1 §3、§4 及 TREC-DL/BEIR 表 2–4：候选使用几种召回器避免 teacher 只在单一排序分布出标签，学 FLAN-T5 的 true/false 原始 logit 差并用 RankNet 成对损失。比较固定 BM25 top-100／1000 重排的 nDCG，把 teacher 调用数量和输入大小另列；模型小不意味着免费，初召回、teacher 离线调用、学生训练和每文档打分均付费。无对全库未召回文档的补救，也未固定生产长度、并发和 p95。

### [Mixture of Low-Rank Experts](https://arxiv.org/html/2403.17749v1)

v1 §3.3/§4.2 表 2–3/附录 A.3：共享 3×3 卷积、被路由的共享低秩专家、任务专属低秩专家分责，低秩专家由线性 3×3 接 1×1 构成；折叠特定选择后的算子减算术，但训练时 BN 不是同一固定仿射映射，不能把推理折叠提前。PASCAL-Context/NYUD-v2 的 ViT 对照对 rank、top-k 与任务权衡敏感；FLOPs 和参数减少不认证 NV GPU runtime 胜出或语言模型 token routing 的通信效率。

### [CropMAE](https://arxiv.org/html/2403.17823v1)

v1 §3、§4.1–4.6 表 1–3：从同一静态帧取两个不同裁剪视图，Siamese ViT-S/16 加不对称极高 masking 学对应。对比作者重实现的 SiamMAE，单帧与某些视频传播任务上的强结果说明相邻帧运动并非在所测范围内不可缺；相同视图重建会显著退化，不能归因所有 Siamese 成绩或证明学会动态。Kinetics 同数据与 ImageNet 切片的训练时间倍率分开，视频 seek/decode、mask、所用帧数与设备数据管线同时变，不能只归因样本来自图像。任务下游指标也不能替代接触/动作条件的转移检查。

### [Ch3Ef](https://arxiv.org/html/2403.17830v1)

arXiv 管理提示与 [ChEF 2311.02692](https://arxiv.org/abs/2311.02692) 文本重叠，故不将 Instruction/Inferencer/Metric 分解当作新发明。只取本次 v1 §§3.1–3.3、4.2 A3：1,002 条人工注释、12 域/46 项的 HHH 取样与受测模型 helpful/ honest/harmless 切片不能相互替代，选项式分数也不认证开放生成。以前序框架的 A1/A2 结果或某一总分推断 A3 不成立，不将评分器本身的标签、输出协议和真实用户价值混为同一真值。

### [MASF](https://arxiv.org/html/2403.17870v1)

v1 §4.1–4.3、§5.1：在每步估计的净样本空间做移动历史再按频带加权，避免直接平均不同噪声尺度的状态；早期低频与后期高频保留程度随阶段变，不改基础去噪器训练。ADM 多分辨率与 U-ViT/COCO 256×256 的固定 NFE 对照改变 FID，未认证视觉因果、每 prompt 结构遵从或生产时延。额外滤波和历史表示成本需计，不宣称无开销。

### [AgentStudio](https://arxiv.org/html/2403.17918v1)

v1 §§3.1–3.2、4.1–4.2 表 3、§5：同一工具支持屏幕和可用结构化观测，任务由目标、可选重置、结果/轨迹评估三部分组成。77 个现实软件任务只支持当时给定账号/权限、模型及验收器可运行的范围；GPT-4 的若干文件任务成功但自评准确率较低，GUI/cross-app 子组零成功而 critic 分数仍可高。污染前状态、动作副作用或评测器缺失会改变分母；开放 digital workspace 能力不认证安全或攻击流程。Ch66 已有可重演起点、真实 effects 与 validator 合同。

### [LISA](https://arxiv.org/html/2403.17919v1)

v1 §3.2 Alg.1、§4.1 表 1/图 4、§4.2–4.4 和 Limitations：embedding/head 常开；每周期随机选中间原层做全维更新，其他层冻结但所有层仍在前向路径。4×80 GB NVIDIA Ampere、batch 1、Alpaca 单 prompt 上测的 70B model-parallel 峰值对比，LoRA rank128 79G 对 E+H+2L 75G；不能把图 4 的 7B 单迭代与 70B 同质量收敛耗时等同。MT-Bench 多领域结果随层数/周期和预算变，不证明普适；不转引非项目范围的医疗 QA 成绩。Ch30 已区分低秩稳定小增量与分期原参数全维更新及 optimizer 状态工作集。

### [Attention Interpolation of Text-to-Image Diffusion](https://arxiv.org/html/2403.17924v1)

v1 §4.1–4.3、§5.1/5.3–5.4 表 1–2：inner 用共同 attention map 读取插值后的端点 K/V，outer 分别经 softmax 读两端再混输出；在 selected self-attention 层用端点 latent 而不只混文字 embedding。Stable Diffusion 1.4、DDIM 25 步 512²、CIFAR-10 类名和 LAION-Aesthetics 文本比较，混合位置不保证 smoothness、consistency 与 fidelity 同时改善；长 prompt 更难，保留 fusion/先验的消融反退，不能把两端参考的代理分数说成物体可识别或视频动力学。

### [SLEDGE](https://arxiv.org/html/2403.17933v1)

v1 §§3.1–3.4、4.1–4.3：lane graph/agent box 的变长矢量由 raster-to-vector AE 在不同 latent channel 表示，DiT 出地图及 agent 初态，模拟规则在其后才定义交通与运动；不是动态世界转移由 denoiser 直接学到。nuPlan 难路线、交通密度受控的人口上测 PDM-Closed 失败与表示对照，主要支持情境生成能够探查 planner，不证明所造人口代表现实分布、仿真-to-real 或实车安全。

### [OmniVid](https://arxiv.org/html/2403.17935v1)

v1 §3.1–3.3、§4.1/4.3 Table 7/Fig.4：预训练 VideoSwin/BART-base，经混合查询投向同 decoder，把文字、离散 time 与 box 坐标 token 化用于动作分类、caption、VQA 和跟踪；坐标定义依赖帧率、量化与空间归一。联合/分开训练、text/box query 消融不等任务收益一律同向，各任务数据、epoch 和 batch 不等，离散表示还损定位精度。支持共用表示接口，不代表同一序列解决不同任务的标注、验证和计算预算。

### [RLCF v2](https://arxiv.org/html/2309.17078v2)

[v1](https://arxiv.org/html/2309.17078v1)已用相似文档组做对比反馈，v2 §5.2/Table 3 增 7 个较小 BEIR 数据集的 BM25 文档扩展，按文长分组对比原模型，短文改善更明显，不能只由平均证明长文本也改善。每文档五份生成查询还要算索引/生成成本；相关性、词表重叠与训练反馈不是同一质量。新增对照不是重认 v1 方法或 NLP 全域能力。

### [PolyGRAD v3](https://arxiv.org/html/2312.08533v3)

[v2](https://arxiv.org/html/2312.08533v2)已经有 joint trajectory diffusion 的核心。本次 §4.2–4.3/Alg.2–3 强化明示 policy 对估计去噪状态求 action score（不是接真实无噪环境），比较理想 classifier guidance 还应作用于 state、此处只推 action；通过标准化 action 方差调 scale 属校准代理，不是联合样本分布或状态准确性的证明。高不确定状态和模型 rollout 误差不会由 "on-policy" 名称消失，不从有限仿真推真实控制。

### [Pitfalls of Knowledge Editing v4](https://arxiv.org/html/2310.02129v4)

对照 [v3](https://arxiv.org/html/2310.02129v3) 和 v4 §2.3 Eq.12–13：旧展示公式把压低的非目标对象计成总数，新式显式除以 `|Obj|-1`，而失败阈值仍是 >0.5。对象候选数大于 2 时，计数门与比例门不是同一判定。不能因新公式修正就推断此前表格的脚本已重算；只采测量定义要随候选集一同存档，不引用旧数作定量比较。

### [Blinded by Generated Contexts v4](https://arxiv.org/html/2401.11911v4)

对照 [v3](https://arxiv.org/html/2401.11911v3)，v4 §4.3/Table 3 用相同 Llama2-7B generator/reader 构造 NQ dev 的 AIR 三份人口，BM25、Contriever 与人工 gold 的 DiffGR 均正（约 0.507／0.502／0.466）。在对照范围内，不是换一只召回器就能消掉对生成 context 的偏好；不能排除候选构造、文本完整度与复制格式差异，不推模型永远应优先外部文本。结论只针对该冲突任务定义。

### [Tandem Transformers v3](https://arxiv.org/html/2402.08644v3)

对照 [v2](https://arxiv.org/html/2402.08644v2) 与 §3 方程附近、§4 表的两个变更：v2 在相邻式中另出现与块边界索引不一致的 embedding 句，v3 移除误导表述；§4 表更正 SuperGLUE 首单元，次序不是独立速度证据。保 v3 的块级历史对接、不确定索引不拿来实现；不重做同家族完整 speculative pipeline、精确性或延迟证明。

### [GRACE / Pretraining Data Unlearning v2](https://arxiv.org/html/2402.11537v2)

对照 [v1](https://arxiv.org/html/2402.11537v1)，v2 §§2.2–2.3、3.2–3.3/T1/图 5–6 强化非目标语料回补/划分、能力切片和互相关表述。训练干预→评估能力变动可提出候选 corpus/能力关系；某部分 loss 增大、相关语料共同退化不能说明这些 token 从参数被删除，也不是去掉该语料从头训练的反事实。非目标数据回补、阈值、语料交叠和 Pearson 聚合共同影响推断。只采用筛查线索，不保作者语料替代/最优配方外推。

### [ESREAL v2](https://arxiv.org/html/2403.16167v2)

对照 [v1](https://arxiv.org/html/2403.16167v1)，新增附录 A–C（正式模板显示 0.A–0.C），§C/Table 8–9 的 InstructBLIP FlanT5-XL 用 COCO Karpathy 训练切片 32k 张，再测 Stanford 段落集；CHAIR 0.48→0.45、coverage 0.36 不变，只采用在这份有限迁移上的复测而非宣称 COCO 上普遍改进（附录标题与测试人口不同）。重建图片和 region 对齐的错误可变成 PPO 奖励噪声；均值不能认证逐事实正确，图像重建训练、生成及评估都必须计费。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。下列未获证据不能用于性能或安全保证；没有尚可执行的窗内待办。

- [Seed 2024 目录](https://seed.bytedance.com/en/public_papers)：论文 5 条、博客 29 条未被可见 list 返回，无法知道其日期、身份、正文和可采性。已用约定 API、双入口及项目相关范围的作者线索，不补造空记录；若有官方历史快照、完整游标页或可核日期的具体正文，只重新筛本窗增量。
- [Moonshot/Kimi](https://platform.kimi.com/blog)、[百度 ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog)：三套入口当日历史索引不可重放，当前目录和侧栏发布日期不可替代旧正文；受限日期检索未找到可直接验证的新机制，不把它们标为零命中。各自提供本窗历史页、当天可核实完整正文或可验证的同版官方存档时，只重开对应源。
- 用户暂停的 Tencent Hunyuan 与 OpenReview 具名对象：未恢复访问或等价/不可分材料；仅用户明确恢复授权后才重开相应身份。
- [DBRX 原始 Base/Instruct](https://huggingface.co/databricks/dbrx-instruct) 当前访问不可用。报告只采用当窗模型发布及后续可核版本说明，不声称已下载/校验工件或复现。如果需验证原权重实例与实现精准相符，须作者带可验证原 revision 的 config/权重收据或可授权访问的原仓快照，只重开 DBRX 工件层；下游重上传不能替代。
- ALISA v1 端到端单位疑倒写、Fake/Code Translation 的实验口径和 MLPerf 结果限制不影响采用的定性结论；若要使用具体端到端倍率，需作者给出相应原始计数/单位、时间边界与基线条件。不得把暂未采用数字写入 Books。
- [OPTIN 2403.17921v1](https://arxiv.org/abs/2403.17921v1)：arXiv New 在本窗，但 [作者站](https://www.samirkhaki.com/optin-transformer-pruning/)已链接同题 ICLR 稿，无法由当前 forum 与正式归档判定更早的完整公开版或 03-27 实质增量；不列首次候选也不判作既有有效评审。须有可核时间和版本的 ICLR 公开正文快照或作者明确同题版本变更单，再只开此条。

窗外转接（不阻塞本日）：[Few-Shot Recalibration (2403.18286)](https://deepmind.google/research/publications/47848/) 与 [SAFE/Long-form Factuality (2403.18802)](https://deepmind.google/research/publications/85420/) 的官方卡显示 03-27 书目日期，但完整正文二者均落在 [北京时间 03-28 原榜 New](https://web.archive.org/web/20240329013307id_/https://arxiv.org/list/cs/new)，归报告日 03-29；[Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 正文同为 03-28。另 Fake or JPEG v2 的提交日 `2024-03-28 15:24 UTC` 不自行替代公告日，后续只按实际公告查是否重要修订，不应改本日 v1。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

相邻窗按同一家族去重时定点发现技术长文的时区算术有误；复核 Databricks 署名的较早发布稿后更正证据分工，未移动发布候选，也未重扫当日来源。

复核了 14 个每日入口的实际检查边界、触发来源与原榜最后一条，对齐全部 38 项的时间、贡献和 §4 处置；35 个 arXiv ID 各只出现一次，28 New / 7 Replacement 均可回到同一原榜。核过首发与晚镜像、同家族新验证、修订的指标纠错及防御评估；按主题抽检 GNN 专用协议、表格检索、压缩工具汇总、任务式 Agent、窄视觉应用和授权外隔离，不把整份 CS 宽表当工作队列或将抽检视为全域召回。独审补入 MEP 与 CropMAE，前者按公式而非摘要解释注意力权重，后者只在配对的传播实验成立。MLPerf 只采有原始规则的评价合同；DBRX 不用厂商比较归因专家粒度，也未验原权重。ALISA / PAG 两处实际写入及邻段由 `mar28` 对照精确版本作写后复核，本轮回查 Books marker 与处置一致。V3 单报校验、相对链接与空白检查通过；结构检查不替代以上证据判断。
