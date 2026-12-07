# Daily Research — 2024-10-15

**规范：** V3
**窗口：** 2024-10-14 ～ 2024-10-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:07:04+08:00

## 1. 结论

普通预填会让目标模型为提示中各 token 生成整段历史 KV。Apple KV Prediction 改由小模型先形成并映射目标的近似历史，目标模型从提示末 token 接手。历史误差会留给后续 token，与 SwiftKV 的目标模型内分界、ZipVL 在预填和 KV 位宽上复用选择是三种不同取舍。已将独立辅助图的分工与限制写入 Ch43。

ElasticTok 将局部重建阈值变成视觉 token 的可选预算；离散扩散蒸馏则说明少步生成需要保留单步中不同位置之间的统计依赖。两者都要求把表示性质与实际循环、解码和物化费用一起比较。CogVideo #417 的 I2V 预处理和 CogView3Plus 的 Diffusers 上游注册，只在其具名工件上采纳。

现有官方登记 839 条，覆盖指定分类 381 个去重身份，其中 352 个公告区间同属本窗。官方 OAI 另有 468 条元数据，原 New／Cross／Replacement 日榜仍缺。最终 49 个家族事件，含 16 个本轮恢复并单独审阅的论文修订。37 项深入、12 项标准。Books 1 项整合、23 项已有覆盖、25 项仅报告。整日报告独立验收通过。[来源收据](../_sources/daily-20241015/SOURCE_EVIDENCE.md)、[精确版本数据与筛选](../_sources/daily-20241015/PAPER_NOTES.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research、RSS、API、SDK 工件及 10-17 Research 近档。 | 受阻 | 未恢复当日 Research 完整切片。 |
| SRC-ANTHROPIC | Research、API 与 PyPI 当期窗口，News 10-08 回放。 | 受阻 | 旧 Research 逐日源缺失。0.36.1 属 10-16 BJT。 |
| SRC-GOOGLE-AI | DeepMind p4/p9、Google Research 2024、Gemini 与 Vertex 发布段。 | 受阻 | 目录日期与 arXiv 正文分开。Vertex blended answer 只见带 allowlist 的日级字段。当前缺同期 Research 日目录。 |
| SRC-META-AI | FAIR、News p9–10、工程 10 月目录、Llama 主干与两包工件。 | 受阻 | FAIR 日目录未恢复，0.0.42 两包属 10-15 BJT。 |
| SRC-QWEN | Blog p6、Qwen2.5／原 Qwen2-VL 主干、72B 权重与 AWQ。 | 已检查 | 目标日期主干为空。未见该配置的新事件。 |
| SRC-DEEPSEEK | 官网、API 历史、V2 主干和 V2.5 版本史。 | 受阻 | 所查主干空，未见 V2.5 工件差分；整段旧 Research 日目录未恢复。 |
| SRC-MOONSHOT | Kimi Blog、changelog 和 GitHub 2024 仓切片。 | 已检查 | 已定位的 09-30 平台变更在窗外。 |
| SRC-TENCENT-HUNYUAN | 全源及已识别同身份按用户要求停止。 | 受阻 | 用户解除停止且有可读原件后才按身份定点重开。 |
| SRC-ZAI | 研究 p1–2、发布说明、GLM-4/CogVideo 日期主干及具名 PR。 | 受阻 | 本日 #417 原件可核，旧研究目录未恢复。 |
| SRC-BYTEDANCE-SEED | Research、论文和博客官方 2024 接口到 60。 | 受阻 | 实返 47/2，少于接口声明的 52/31。 |
| SRC-BAIDU-ERNIE | 技术博客、Release、主干日期切片、千帆历史。 | 受阻 | 主干空，旧博客近档跨年至 2025。 |
| SRC-XIAOMI-MIMO | 官网、仓与初期原件。 | 不适用 | 系列始于 2025 年。 |
| SRC-MINIMAX | 中英文及第8–10页、Agent 技术博客、组织。 | 受阻 | 两语分页都止于 6/5/0 条，目标时期历史目录缺失。 |
| SRC-ARXIV | 当日 findable DOI 1–9页＋p10 空，OAI 468 条，另用 [DataCite 版本字段](https://api.datacite.org/dois?client-id=arxiv.content&query=dates.date%3A%222024-10-14T00%22&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=doi)查询，五组均读至空页。 | 受阻 | 352 条相关分类登记可用联合规则定位本日，16 个具名重要修订用版本字段与精确正文判定。原三类公告和部分版本事件仍缺。 |
| 表外：[Diffusers](https://github.com/huggingface/diffusers/pull/9570) | 只核 CogView3Plus 上游合入及精确 patch。 | 已检查 | 0.31.0 wheel 与作者此前的 fork 分开。 |
| 表外：[Meissonic](https://huggingface.co/papers/2410.08261) | 只核未编辑作者公告和公开所指模型的固定树。 | 已检查 | 可确认本日工件发布角色。arXiv 正文首次公开窗仍跨日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [循环线性 Transformer 学到的多步梯度](https://arxiv.org/html/2410.08292v1) | 2024-10-14 | §3/Table1 分开两条论证。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 人口损失与线性 ICL 的理论边界 |
| [固定一侧后串联的随机低秩更新](https://arxiv.org/html/2410.08305v1) | 2024-10-14 | §§3–5/Alg1、Table1 比较双因子 LoRA 与每步冻结随机因子、只从剩余低秩方向更新并合并。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#从因子梯度回到有效权重更新)，低秩因子和有效权重空间的优化分开 |
| [概念学习的早期记忆与后期迁移](https://arxiv.org/html/2410.08309v1) | 2024-10-14 | §§2–4/Figs1–3 的 structured identity mapping 把先学何概念、信号和取值多样性分开。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 封闭任务暴露训练过程中不同阶段的泛化判据 |
| [只在部分去噪窗口对齐扩散奖励](https://arxiv.org/html/2410.08315v1) | 2024-10-14 | §3.3、§4.1–4.3 与 §5 对同族显示固定奖励增益可与分布收缩同时出现。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，去噪阶段与奖励选择的权衡 |
| [按辅助目标配比条件化后训练](https://arxiv.org/html/2410.08316v1) | 2024-10-14 | 原 v1 名 HyperDPO，§§3.2–3.4/Fig1 用权重条件化 hypernetwork、把多目标偏好接到排序，§4.1/Fig2、Table1 只读普通 web ranking。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 固定排序指标与参考下的 Pareto 证据 |
| [单请求资料覆盖与请求人口漂移分开](https://arxiv.org/html/2410.08320v1) | 2024-10-14 | §3.2 给单请求相对于 in-knowledge 校准集的分数和检验，§3.3 估请求人口是否已偏离原知识库服务范围。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#参数化知识的边界)，证据是否覆盖问题区别于找到了相似片段 |
| [对话与后台状态更新的等待边界](https://arxiv.org/html/2410.08328v1) | 2024-10-14 | §3.2/Fig3 的 Talker 读已物化 belief，Reasoner 独立维护它。2 + 2 + 1 = 5 | 标准完成 | 仅报告 · 非授权的定性原型，现有 Agent 分工框架已覆盖一般结论 |
| [按重建要求分配视觉 token](https://arxiv.org/html/2410.08368v1) | 2024-10-14 | §2.1–2.2/Fig2、Alg1–2 在训练随机遮短每个块的末尾 latent，因果多块用之前帧作条件，让同一解码器支持不同长度前缀。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)，瓶颈与重建消费者的目标分开 |
| [区分公开训练数据与重叠估计的可查性](https://arxiv.org/html/2410.08385v1) | 2024-10-14 | §4.1–4.3/Table1 审 30 个开发者的旗舰模型发布，只将可自行核算的公开训练数据或具名方法与统计计入达标，9 个在这个口径下足够。1 + 2 + 2 = 5 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，训练与评价人口及近重复须有来源身份 |
| [让小模型形成供目标模型使用的近似历史 KV](https://arxiv.org/html/2410.08391v1) | 2024-10-14 | §4.1 Fig2 让辅助模型读整提示，再由 §4.2 的每目标层线性映射读取对应辅助层 K/V。3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#phase-aware-layer-executionprefill-与-decode-不必共享同一计算图)，补独立辅助图形成缓存的分支 |
| [有先验知识时补充上下文可能压低原判断](https://arxiv.org/html/2410.08414v1) | 2024-10-14 | §§3–4/Fig1、Table1 先筛原问能答的样本，后分别提供支持、补充、冲突、无关上下文，测试本来能读出的事实是否仍被用到。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#参数化知识的边界)，分别测先验、检索和生成 |
| [把训练预算到任务分数拆成两级拟合](https://arxiv.org/html/2410.08527v1) | 2024-10-14 | §3.1–3.2、§4/Figs2–3、Tables1–2 用小模型分别拟合 FLOPs 到验证损失、损失到任务结果，再留目标 7B/13B 估误差。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，训练损失与下游能力代理分开 |
| [先生成压缩视觉先验再条件化像素去噪](https://arxiv.org/html/2410.08531v1) | 2024-10-14 | §3.2 的 DoD 先从较紧的 latent 产生先验，再用它作为下一扩散阶段的条件。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，级联先验与最终生成职责分开 |
| [同一视觉 token 选择带入预填和缓存精度](https://arxiv.org/html/2410.08584v1) | 2024-10-14 | §4.1–4.2/Alg1 按输入和层累积 attention mass 决定重要 token 份额，在预填减少计算，同时给对应 K/V 更高位宽。3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 限定 LVLM 的选择和量化联合工作点 |
| [不重训合并 MoE 专家时先决定谁可对齐](https://arxiv.org/html/2410.08589v1) | 2024-10-14 | §3/Figs2–3 按输出相似度跨专家聚类，选 dominant expert 后用特征相关重对齐再合并，并把路由频率带入权重。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，专家功能、参数共享与路由统计是不同量 |
| [高敏感列更新与部署量化格式兼容](https://arxiv.org/html/2410.08661v1) | 2024-10-14 | 原 §3–5/Figs1–2 的 QEFT 用小部分高敏感列承担更新，OGR 将这些列重排成便于实际执行的连续集并保量化共存。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，适配秩与实际存储格式分开 |
| [把多个适配后模型拆为共享基座与各自压缩增量](https://arxiv.org/html/2410.08666v1) | 2024-10-14 | §§3–4/Figs2–3、Tables1–4 观察基座与增量相乘的量纲差，按组丢弃部分增量权重，再对不同保留值分别量化。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#低秩以外的结构约束与参数共享)，共用底座与独立部署增量各自计量 |
| [用受控的图文变体诊断静态评测](https://arxiv.org/html/2410.08695v1) | 2024-10-14 | §4.2–4.5/Figs2–3 以图像和问题共同变化生成题目，并由 judge 判变体是否仍对应原语义。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，复做题目要维持同标签及来源分母 |
| [RoPE 高维度低频分量与长距离贡献](https://arxiv.org/html/2410.08703v1) | 2024-10-14 | §3 的维度贡献与 §4.1–4.3/Figs1–9 的分头统计、遮盖部分频段与头的比较，解释为何取样允许看特定低频旋转分量与长距行为相联。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)，RoPE 位置域与实际长程能力分验 |
| [离散扩散少步蒸馏还需容纳位置依赖](https://arxiv.org/html/2410.08709v1) | 2024-10-14 | §§2.2–4 的 Di4C 理论先区别单步边际和联合，迭代 teacher 可形成依赖，少步 student 以混合共享隐变量表示位置间相关，再用 consistency 匹配复合转移。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，采样步数和单步条件独立性要分开 |
| [扩散记忆可以逐方向出现](https://arxiv.org/html/2410.08727v1) | 2024-10-14 | §§4–5 将局部 score 场的谱作为维数代理，区分理想与经验 score，并在固定供样和数据几何下比较局部方向的退化。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，训练样本记忆与局部重建不能互相替代 |
| [把 MCU 硬件成本放入可移植编译器](https://arxiv.org/html/2410.08855v1) | 2024-10-14 | §IV–V 对 TVM 图变换和可管理 accelerator 的分割，按 layer template 指定布局、tile 并以 SoC API 连接代码产生。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 两套 MCU 硬件模型与 MLPerf Tiny 正常网络实测 |
| [相邻 SAE 字典特征未必有一一对应](https://arxiv.org/html/2410.08869v1) | 2024-10-14 | §§2–4/Fig1 给 features 相邻层相关图，对已选短文本比较保留、新生、看似组合的 feature。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，线性探针、相关观察和因果影响分别验 |
| [长度外推可当作低维到高维的表示迁移](https://arxiv.org/html/2410.08898v1) | 2024-10-14 | §§3–5 把少位训练而在多位预测的问题放到 low-to-high dimensional 形式，用随机特征和具 advice 的 position-only linear attention 分析。2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 受限结构模型给出的负面条件 |
| [把合成样本质量和混合比例同时定量](https://arxiv.org/html/2410.08942v1) | 2024-10-14 | §3–4 使用有限高维高斯模型与随机矩阵近似，分真实／合成比、合成标签错误率及对协方差的拟合质量。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，数据量、质量和构成须各记 |
| [零阶微调的随机子空间与梯度方差](https://arxiv.org/html/2410.08989v1) | 2024-10-14 | §4.1/Fig1 随机低秩扰动提议局部子空间来降低估计方差，比较与全维 MeZO 的梯度近似、内存和训练曲线。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限训练分布上的方差与实际费用对照 |
| [由语言模型写的 NLI 样例保留标签捷径](https://arxiv.org/html/2410.08996v1) | 2024-10-14 | §3/Tables1–3 从 SNLI 取原 premise、按模型构建新的假设，抽查生成标签是否有效。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，证据与任务人口必须分离 |
| [序列状态模型的 PEFT 要区分外部映射和内部维度](https://arxiv.org/html/2410.09016v1) | 2024-10-14 | §4/Tables1–3 分前缀及外部投影 LoRA，检查对 SSM 内部状态的直接低秩改动。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#rank-与-target-modules-决定更新空间)，目标模块比 rank 单值更决定可改空间 |
| [强 teacher 与小 student 之间的任务 mentor](https://arxiv.org/html/2410.09037v1) | 2024-10-14 | §3/Figs1–2 用中等模型拟合筛过的 teacher 来源，mentor 再提供学生可学的 soft targets。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)，teacher 数据与 student 学习目标要分开 |
| [生成覆盖用分层抽样而非只调温度](https://arxiv.org/html/2410.09038v1) | 2024-10-14 | §3/Fig2 让模型提出维度，再从已有样本估组比、按组条件重写提示，§§4–5 比人工可判 CoverageQA 的分布效果。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受控任务分层提案和实际覆盖分工 |
| [CogVideo I2V 保长宽比例后裁切进入主干](https://github.com/zai-org/CogVideo/pull/417) | 2024-10-14 | 官方 #417 03:45:33Z 公开，03:45:56Z 进入 main 的 c3806964。重要修订，不重复评分 | 深入完成 | 仅报告 · I2V 训练预处理兼容边界 |
| [CogView3Plus 的组件注册进入 Diffusers 上游](https://github.com/huggingface/diffusers/pull/9570) | 2024-10-14 | 合入精确 diff 14:00:36Z 所见 public main 新增注册 `cogview3 → CogView3PlusPipeline`，同时接入依赖检查与自动 pipeline 路由。重要修订，不重复评分 | 深入完成 | 仅报告 · 上游分发和自动加载注册的版本证据 |
| [Meissonic 掩码式图像生成的公开模块工件](https://huggingface.co/papers/2410.08261) | 2024-10-14 | 作者 HF 发布评论在 10-14T02:49:46Z 明示代码与模型链接且未编辑。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，生成表示与每步采样选择分开 |

| [Beyond Prompts：区分同对话调度、长期记忆和评分失败](https://arxiv.org/html/2409.20222v2) | 2024-10-14 | 增加可回放的任务调度、两种对照记忆组件和按场景热图。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，长程记忆与场景判据分别核验 |
| [R³：知识图 QA 分开测实体识别和子图截断](https://arxiv.org/html/2403.01390v2) | 2024-10-14 | 增逐级消融，量化实体漏损和相关选边对后续 KGQA 的作用。 重要修订，不重复评分 | 深入完成 | 仅报告 · 受限知识库原件与组件对照 |
| [Vireo：视觉问答分解的收益能否迁移](https://arxiv.org/html/2406.19934v2) | 2024-10-14 | 新增 Qwen-VL 上分别微调底座与插入 reasoner 的对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 作者分解模块和各输入条件是本次实证范围 |
| [SEED-Story：交错文本与图片生成中的历史比较](https://arxiv.org/html/2407.08683v2) | 2024-10-14 | 为旧 multimodal attention sink 增同故事 sliding window 对照和人工判断。 重要修订，不重复评分 | 深入完成 | 仅报告 · 作者的有限条件与观测，未改变已有历史压缩的取舍 |
| [Trust-Align：拒答样本与引用充分性分账](https://arxiv.org/html/2409.11242v2) | 2024-10-14 | 把拒答、答对及引用的分项比较扩到 Qwen2.5、Phi3.5。 重要修订，不重复评分 | 深入完成 | 仅报告 · 受测 RAG 的人口与标签限定作者结果 |
| [DeLLMa：区分预测分布质量与决策结果](https://arxiv.org/html/2402.02392v3) | 2024-10-14 | 给旧采样效用框架补状态概率校准和替换先验的消融。 重要修订，不重复评分 | 深入完成 | 仅报告 · 预期效用和状态评测限作者历史数据切片 |
| [Activation Beacon：把压缩与生成计入同一多轮测量](https://arxiv.org/html/2401.03462v3) | 2024-10-14 | 恢复与撤回家族的同核关系，并新增 Qwen2-7B 的质量及延迟对照。 重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token)，分开保原 KV、可重建历史和有损重启 |
| [GenRM：对投票聚合的生成预算与评分预算分开](https://arxiv.org/html/2408.15240v2) | 2024-10-14 | 为原生成 verifier 新增同一生成器的数学加权投票比较。 重要修订，不重复评分 | 深入完成 | 仅报告 · 实证是固定生成器、验证器与任务人口下的净效果 |
| [TR-DPO：动态参考的旧机制扩到新评分人口](https://arxiv.org/html/2404.09656v3) | 2024-10-14 | 在相同的 SFT 基线比较参考更新，再分开输出质量、长度控制与 KL。 重要修订，不重复评分 | 深入完成 | 仅报告 · 旧目标和更新策略保留，本次主要是条件对照 |
| [错误选项：在同一题集变换作答提示](https://arxiv.org/html/2409.00113v2) | 2024-10-14 | 补六种同义输出提示和无附加提示对照，说明单 prompt 的反思估计可偏向不同方向。 重要修订，不重复评分 | 深入完成 | 仅报告 · 仅在良性数学测量场景保留 prompt 差额 |
| [纯 FP16：Adam 的 ε 影响在限定 CNN 上显化](https://arxiv.org/html/2305.10947v3) | 2024-10-14 | 把已知数值风险从旧版叙述变成实际参数 sweep。 重要修订，不重复评分 | 深入完成 | 仅报告 · 小规模视觉训练的 optimizer 数值证据 |
| [重构式剪枝：把模型块和峰值驻留加入验收](https://arxiv.org/html/2406.15524v2) | 2024-10-14 | 在旧校准误差反例之外，加真实显存剖析和注意力／FFN 分剪对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 小模型和两个受测配置的取舍 |
| [Agent Forest：投票收益按真实 token 预算核算](https://arxiv.org/html/2402.05120v2) | 2024-10-14 | 给旧并行抽样投票补单样本用量与相同横轴的 token—精度曲线。 重要修订，不重复评分 | 深入完成 | 仅报告 · 同一作者的闭答推理人群与有限费用账 |
| [图规划：固定候选工具目录时的规模对照](https://arxiv.org/html/2405.19119v2) | 2024-10-14 | 为既有图约束增加更大工具图上的规划指标和 token 对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 只采预构造目录上的计划与成本 |
| [ShortGPT：残差相似度与实际删分支单独测](https://arxiv.org/html/2403.03853v3) | 2024-10-14 | 给旧 block importance 增训练过程、注意力与 FFN 的受控局部读数。 重要修订，不重复评分 | 深入完成 | 仅报告 · 保训练观察、定点干预和实际删层的分界 |
| [SPO：多维偏好保持在实际标注样本上的对照](https://arxiv.org/html/2405.12739v2) | 2024-10-14 | 将旧合成标记验证扩为标注的 helpfulness、correctness、coherence、complexity。 重要修订，不重复评分 | 深入完成 | 仅报告 · 只保独立偏好量尺，不产生安全保证 |

## 4. 证据与知识整合

### [循环线性 Transformer 学到的多步梯度](https://arxiv.org/html/2410.08292v1)

§3/Table1 分开两条论证。固定 preconditioner 的目标最优性只在文中人口分布、循环线性 attention 和线性回归设定下给出。梯度流的收敛再要求作者的适当初始化及数据约束；§4 的连续时间轨迹不能保证一般离散优化器、softmax 多层模型或任意语言任务能学到同一更新。

### [固定一侧后串联的随机低秩更新](https://arxiv.org/html/2410.08305v1)

§§3–5/Alg1、Table1 比较双因子 LoRA 与每步冻结随机因子、只从剩余低秩方向更新并合并。以光滑、压缩方向期望和子问题求解约束读理论，并以 §6 的普通模型对照独立看，不能将非凸平均驻点解释成语言任务最优或减显存无代价。

### [概念学习的早期记忆与后期迁移](https://arxiv.org/html/2410.08309v1)

§§2–4/Figs1–3 的 structured identity mapping 把先学何概念、信号和取值多样性分开。短期记忆提升后仍可能发生长停滞。对称线性化模型只解释受控动力学和可分解轨迹，不能把有限人造概念顺序推广到大模型特征训练。

### [只在部分去噪窗口对齐扩散奖励](https://arxiv.org/html/2410.08315v1)

§3.3、§4.1–4.3 与 §5 对同族显示固定奖励增益可与分布收缩同时出现。以作者定义的滑动去噪窗口改变参与奖励调整的阶段，对 DDPO 留原奖励比较和 CLIP/DINO 表征分布。保同抽样数及任务限制；投影内多样性不能证明没有 mode collapse，也不能代替人工质量。

### [按辅助目标配比条件化后训练](https://arxiv.org/html/2410.08316v1)

原 v1 名 HyperDPO，§§3.2–3.4/Fig1 用权重条件化 hypernetwork、把多目标偏好接到排序，§4.1/Fig2、Table1 只读普通 web ranking。目标归一、偏好人口、hypervolume 参考点和训练时长都决定排序曲线；未从这个良性对照推安全可控。

### [单请求资料覆盖与请求人口漂移分开](https://arxiv.org/html/2410.08320v1)

§3.2 给单请求相对于 in-knowledge 校准集的分数和检验，§3.3 估请求人口是否已偏离原知识库服务范围。§4.2/Tables1–4 与 §4.3/Fig5 分别比较真实与合成校准请求、阈值与拒绝率。重复依赖样本、词嵌入版本、语料缺失和新意图会改变基线。这里只支持覆盖诊断，不能把未拒绝解释成事实充分或答案正确。

### [对话与后台状态更新的等待边界](https://arxiv.org/html/2410.08328v1)

§3.2/Fig3 的 Talker 读已物化 belief，Reasoner 独立维护它。§4.2–4.4 的阶段门限让本次请求是否需要规划决定是否等待新的状态；不等待的反例是状态迟到时 Talker 自行给更复杂答案。原文只有具名案例，无成对时延、真实任务效应或医疗有效性测量。

### [按重建要求分配视觉 token](https://arxiv.org/html/2410.08368v1)

§2.1–2.2/Fig2、Alg1–2 在训练随机遮短每个块的末尾 latent，因果多块用之前帧作条件，让同一解码器支持不同长度前缀。§3/Tables1–2、Figs4–6 比固定 token 的过阈值率和固定最差 MSE 时的 token 用量。二分搜索隐含误差随加 token 大致下降，而且重复解码要算。有限视频重建和一项下游取舍不能证明任何预算都保任务语义。

### [区分公开训练数据与重叠估计的可查性](https://arxiv.org/html/2410.08385v1)

§4.1–4.3/Table1 审 30 个开发者的旗舰模型发布，只将可自行核算的公开训练数据或具名方法与统计计入达标，9 个在这个口径下足够。Table2 的 The Pile n-gram 例子给出重复未必是整题亦未必被模型记住的原因。口径不覆盖机构所有模型，不从未公开数据推该模型有或没有污染。

### [让小模型形成供目标模型使用的近似历史 KV](https://arxiv.org/html/2410.08391v1)

§4.1 Fig2 让辅助模型读整提示，再由 §4.2 的每目标层线性映射读取对应辅助层 K/V。冻结目标模型以原图只处理提示末 token，之后为每个新 token 追加目标自己的状态；原提示历史的近似仍存在。§4.3/Table2 的一致性损失实证绑定特定 OpenELM；§6.1–6.3/Figs3–5 分开任务准确率、FLOPs 和 M2 Pro CPU 的受测 TTFT，批大小和输入长度不同的路径分别读。真实驻留还包括辅助模型和缓存物化等成本，偏离门限回退完整目标 Prefill。报告书稿改动仅在 Ch43，独立核验实际相邻差分。

### [有先验知识时补充上下文可能压低原判断](https://arxiv.org/html/2410.08414v1)

§§3–4/Fig1、Table1 先筛原问能答的样本，后分别提供支持、补充、冲突、无关上下文，测试本来能读出的事实是否仍被用到。依固定模型的回答筛样且证据为构造，发现的抑制限该协议。与 FaithEval 的固定证据题型有重合，新增是先验资格与互补资料的配对。

### [把训练预算到任务分数拆成两级拟合](https://arxiv.org/html/2410.08527v1)

§3.1–3.2、§4/Figs2–3、Tables1–2 用小模型分别拟合 FLOPs 到验证损失、损失到任务结果，再留目标 7B/13B 估误差。任务阈值以下的随机信号、新训练配比和指标饱和影响第二段，§5 的域损失对照只有原人群。可改变验收归因，不是普适 scaling 公式。

### [先生成压缩视觉先验再条件化像素去噪](https://arxiv.org/html/2410.08531v1)

§3.2 的 DoD 先从较紧的 latent 产生先验，再用它作为下一扩散阶段的条件。§4.2/Tables2–4 分 latent token 预算、联合训练与 FiTv2 的相同步数对照。两段 FID 或重建性质不同，总计算应计两阶段；只在给定数据和架构下成立。

### [同一视觉 token 选择带入预填和缓存精度](https://arxiv.org/html/2410.08584v1)

§4.1–4.2/Alg1 按输入和层累积 attention mass 决定重要 token 份额，在预填减少计算，同时给对应 K/V 更高位宽。解码仍做标准 attention，未被选中的历史也以低位保留。§5.2–5.4 的图像、长视频及部署对照需核动态打分、转换和质量；不要把 cache 位宽差当历史删减，也不由稀疏算子速度推出服务时延。

### [不重训合并 MoE 专家时先决定谁可对齐](https://arxiv.org/html/2410.08589v1)

§3/Figs2–3 按输出相似度跨专家聚类，选 dominant expert 后用特征相关重对齐再合并，并把路由频率带入权重。§4/Tables2–7 分 Qwen/Mixtral 的保留数、平均与其他 linkage 以及 seed。样本与原 router 同源，频率、输出几何和高负载外部分布须单验，压缩参数不是性能等比分配。

### [高敏感列更新与部署量化格式兼容](https://arxiv.org/html/2410.08661v1)

原 §3–5/Figs1–2 的 QEFT 用小部分高敏感列承担更新，OGR 将这些列重排成便于实际执行的连续集并保量化共存。§6.1–6.4/Table2、Fig.7 分开作者训练、量化结果和低位 kernel 的测量，数据格式与内核共同决定收益。不能把某个 Llama-2/CUDA 路径的机制扩成所有量化 backend。

### [把多个适配后模型拆为共享基座与各自压缩增量](https://arxiv.org/html/2410.08666v1)

§§3–4/Figs2–3、Tables1–4 观察基座与增量相乘的量纲差，按组丢弃部分增量权重，再对不同保留值分别量化。展示压缩比与 WizardMath／WizardCoder 在给定基座及解码条件下的质量；解码两次乘加、索引/同步/数据型态仍需独立测。极高名义压缩不等整个模型同倍节省。

### [用受控的图文变体诊断静态评测](https://arxiv.org/html/2410.08695v1)

§4.2–4.5/Figs2–3 以图像和问题共同变化生成题目，并由 judge 判变体是否仍对应原语义。分简单和多步重组只支持选定题库与实际判分者；参考到训练集的图像撞见与具体模型污染、同源 judge 与真值都要分别核。

### [RoPE 高维度低频分量与长距离贡献](https://arxiv.org/html/2410.08703v1)

§3 的维度贡献与 §4.1–4.3/Figs1–9 的分头统计、遮盖部分频段与头的比较，解释为何取样允许看特定低频旋转分量与长距行为相联。分布和可见上下文受所测外推模型约束，头相关性及消融不识别全部语义信息来源。

### [离散扩散少步蒸馏还需容纳位置依赖](https://arxiv.org/html/2410.08709v1)

§§2.2–4 的 Di4C 理论先区别单步边际和联合，迭代 teacher 可形成依赖，少步 student 以混合共享隐变量表示位置间相关，再用 consistency 匹配复合转移。§5 对采样次数、质量和混合成分成本的比较限指定离散任务；有表达能力不保证任意数据或训练配置都找到正解。

### [扩散记忆可以逐方向出现](https://arxiv.org/html/2410.08727v1)

§§4–5 将局部 score 场的谱作为维数代理，区分理想与经验 score，并在固定供样和数据几何下比较局部方向的退化。经验观察显示可先丢一些自由度再逼近逐点复制。维数对模型及噪声尺度敏感，不据此确认任何特定训练样本已泄露。

### [把 MCU 硬件成本放入可移植编译器](https://arxiv.org/html/2410.08855v1)

§IV–V 对 TVM 图变换和可管理 accelerator 的分割，按 layer template 指定布局、tile 并以 SoC API 连接代码产生。§VI/TablesIII–IV 分平坦 TVM、专用编译器和加速器、CPU 协作；最大倍数主要涉及是否真正使用 accelerator，须连同具体算子和目标对照读。不能泛化到数据中心 GPU 运行时。

### [相邻 SAE 字典特征未必有一一对应](https://arxiv.org/html/2410.08869v1)

§§2–4/Fig1 给 features 相邻层相关图，对已选短文本比较保留、新生、看似组合的 feature。字典训练、标注和浏览器图阈值共同决定群归属；反事实干预只覆盖作者受限样例，不能把观察到的相关边直接称为跨层布尔计算。

### [长度外推可当作低维到高维的表示迁移](https://arxiv.org/html/2410.08898v1)

§§3–5 把少位训练而在多位预测的问题放到 low-to-high dimensional 形式，用随机特征和具 advice 的 position-only linear attention 分析。Fig1 比 URF 加法上 RPE 与平方偏置，证据局限这份合成任务、位置接口和训练分布，不由定理批量断言真实语言模型会外推。

### [把合成样本质量和混合比例同时定量](https://arxiv.org/html/2410.08942v1)

§3–4 使用有限高维高斯模型与随机矩阵近似，分真实／合成比、合成标签错误率及对协方差的拟合质量。Figs2–4 与 §5 展示受控设定下从有效到有害的变化，等数据量并不能固定有效样本。此噪声临界值不搬到任意大模型或非对称标签错误。

### [零阶微调的随机子空间与梯度方差](https://arxiv.org/html/2410.08989v1)

§4.1/Fig1 随机低秩扰动提议局部子空间来降低估计方差，比较与全维 MeZO 的梯度近似、内存和训练曲线。有效秩、有限差分步长、种子、实际前向次数要分开；在已测配置损失下降不证明任意参数适配都更快。

### [由语言模型写的 NLI 样例保留标签捷径](https://arxiv.org/html/2410.08996v1)

§3/Tables1–3 从 SNLI 取原 premise、按模型构建新的假设，抽查生成标签是否有效。§4/Table4 只给分类器假设句也能远高于机会水平，再以换数据来源检验捷径。该结果限受测生成器和提示，且词面重合与预测线索在人写数据也有，不能从高分推证据推理发生。

### [序列状态模型的 PEFT 要区分外部映射和内部维度](https://arxiv.org/html/2410.09016v1)

§4/Tables1–3 分前缀及外部投影 LoRA，检查对 SSM 内部状态的直接低秩改动。§5.1–5.3 用固定 S4 单通道的条件解释维度选择，再对深 S4 与后续 Mamba 适配读取具体目标。只给所测动态、维度和参数预算下的选择，不用线性证明宣布所有 recurrent 架构都对 prefix 无效。

### [强 teacher 与小 student 之间的任务 mentor](https://arxiv.org/html/2410.09037v1)

§3/Figs1–2 用中等模型拟合筛过的 teacher 来源，mentor 再提供学生可学的 soft targets；§4/Table1 按四种种子看普通数学与常识任务，后续对少数据单独核。额外训练和来源合同须保留，单平均成绩不足以证明跨任务都中转更优。

### [生成覆盖用分层抽样而非只调温度](https://arxiv.org/html/2410.09038v1)

§3/Fig2 让模型提出维度，再从已有样本估组比、按组条件重写提示，§§4–5 比人工可判 CoverageQA 的分布效果。分层语义、估计人口和重复去除共同影响覆盖，不能把组频率接近均匀当作所有回答更有用或准确。

### [CogVideo I2V 保长宽比例后裁切进入主干](https://github.com/zai-org/CogVideo/pull/417)

[官方 #417](https://github.com/zai-org/CogVideo/pull/417) 03:45:33Z 公开，03:45:56Z 进入 main 的 c3806964。第一个 [精确补丁](https://github.com/zai-org/CogVideo/pull/417.patch) 把非方视频由 Decord 直接按目标高宽读入，改为读取原尺寸，再在目标长宽比例约束下沿一个轴等比放大、另一轴裁切。实现里 random 和 none 都取随机裁切，center 有独立分支；只评这条预处理变化。10-06 作者时间及 [10-07 报告的旧线索](../07/README.md#5-缺口与下一步)未证当时公开，不能倒填。已有 resize/crop 几何和数据口径知识无需扩写。没有运行测试、重采样质量或训练收益证据。

### [CogView3Plus 的组件注册进入 Diffusers 上游](https://github.com/huggingface/diffusers/pull/9570)

[合入精确 diff](https://github.com/huggingface/diffusers/commit/8d81564b27956dbabeeac833139aab27e60e379d.patch) 14:00:36Z 所见 public main 新增注册 `cogview3 → CogView3PlusPipeline`，接入上游导入和 torch/transformers 依赖入口，新增权重转换、模型与 pipeline 测试文件。作者已公开 fork 及转换工件见 [10-14 报告](../14/README.md)，本窗只记录原上游选择路径实际出现；算法、权重与 SAT 此前已核的兼容边界不重计。没运行这些测试或生成，不能宣称旧安装都识别模型。

### [Meissonic 掩码式图像生成的公开模块工件](https://huggingface.co/papers/2410.08261)

作者 HF 发布评论在 10-14T02:49:46Z 明示代码与模型链接且未编辑。[固定工件树](https://huggingface.co/MeissonFlow/Meissonic/tree/046f47167c534737f36a755357ea0f7a1cd5402d) 显示 tokenizer/text encoder、VQ-VAE、transformer 与 scheduler 独立；提交时刻 10-13T17:54:07Z 也在北京 10-14。首版 arXiv [技术原件](https://arxiv.org/html/2410.08261v1) §§2.2–2.3/Fig2 以离散 VQ code 迭代重填 mask，每轮重复估计被遮片段；结合多模态与视觉单模态块、分辨率和裁切条件。手选数据、训练分辨率及参数各异，GenEval/HPS 与显存表不隔离改动贡献，也不证明任意扩散对照都落后。只认本日权重发布角色，arXiv 论文精确首日仍跨日。

### [Beyond Prompts：区分同对话调度、长期记忆和评分失败](https://arxiv.org/html/2409.20222v2)

[前版 2409.20222v1](https://arxiv.org/html/2409.20222v1) → 2409.20222v2，同 DOI `Updated` 版本字段 2024-10-14T00:41:30Z。v1 §4/Table 1 已含 2K 至 500K 与隔离对照。v2 §§3.3–3.4 和 App.C 明确先生成试验定义再执行并按待测条件交错，Table 1 补 MemoryBank、MemGPT 路径，App.D Figs.25–30 分不同跨度与隔离场景读；热图只算首次运行，其中 2K 不能容纳 ChapterBreak。App.B 对笑话指涉的误评分留下例证。场景和生成器／评委均有限，记忆跨度、单次输入长度及真实长期效果分开。

### [R³：知识图 QA 分开测实体识别和子图截断](https://arxiv.org/html/2403.01390v2)

[前版 2403.01390v1](https://arxiv.org/html/2403.01390v1) → 2403.01390v2，同 DOI `Updated` 版本字段 2024-10-14T00:18:32Z。v1 已有实体提取、邻接子图、自然语言推理和解释。v2 App.A Tables 5–8 将实体识别形式、语义子图剪枝与按序截断、检索和推理不同环节分开。App.B 对作者评价分项做统计分析。语义选边优于截断只在给定图谱、输出预算和题集上支持，不能把图谱缺边、链接错误或解释真值当自动恢复的结果。

### [Vireo：视觉问答分解的收益能否迁移](https://arxiv.org/html/2406.19934v2)

[前版 2406.19934v1](https://arxiv.org/html/2406.19934v1) → 2406.19934v2，同 DOI `Updated` 版本字段 2024-10-14T00:54:52Z。v1 已用 questioner、answer tool 与 combiner 从简单子问构造 Vireo，且已在 MMMU 报基本无变化。v2 §§5.3–5.4 / Tables 4–5 保留这一反例，新增在 Qwen-VL 比端到端微调与在原模型加 reasoner。图文布局、子问覆盖及额外调用数均影响收益，不能由 VQA 增量保证所有多模态推理。

### [SEED-Story：交错文本与图片生成中的历史比较](https://arxiv.org/html/2407.08683v2)

[前版 2407.08683v1](https://arxiv.org/html/2407.08683v1) → 2407.08683v2，同 DOI `Updated` 版本字段 2024-10-14T00:33:53Z。v1 §3.2 已有固定多模态锚槽与 sliding window 承接。v2 §5.3/Fig.8 给受测故事同条件的原长窗口、直接滑窗、保锚三路线；App.A/T3 将图像对齐、连贯和文字指标拆开。保留作者观察到的滑窗图文退步。故事设置、锚内容、窗口位置、重复生成和人评样本限制结论，不能保长程连续性或随意重放缓存。

### [Trust-Align：拒答样本与引用充分性分账](https://arxiv.org/html/2409.11242v2)

[前版 2409.11242v1](https://arxiv.org/html/2409.11242v1) → 2409.11242v2，同 DOI `Updated` 版本字段 2024-10-14T00:34:52Z。v1 已有 Trust-Score、LLaMA 和拒答样本消融。v2 Table 3 加 Qwen2.5 与 Phi3.5，§6.1 的数据构成与拒答实验保留为共同边界，不按本日新增重计。增加拒答不能只看少答一项，仍须读应答比例、可答样本与引用质量。题集、标签生成和检索包固定，结果不证明一般真值、引用认定或安全保证。

### [DeLLMa：区分预测分布质量与决策结果](https://arxiv.org/html/2402.02392v3)

[前版 2402.02392v2](https://arxiv.org/html/2402.02392v2) → 2402.02392v3，同 DOI `Updated` 版本字段 2024-10-14T01:01:41Z。v2 已有采样、排序、人审效用和交叠。v3 §4.1/T1 加作者人工标注状态上的 ECE 与 NLL，§4.3/T2 从统一分布、少变量、多变量三种条件分别扰动状态预测，表现随底座不同且不按概率质量单调变化。作者 human ranking 共识也不是独立偏好事实。材料是对照评测，不迁移到真实决策或金融指导。

### [Activation Beacon：把压缩与生成计入同一多轮测量](https://arxiv.org/html/2401.03462v3)

[前版 2401.03462v2](https://arxiv.org/html/2401.03462v2) → 2401.03462v3，同 DOI `Updated` 版本字段 2024-10-14T00:16:54Z。[v2](https://arxiv.org/html/2401.03462v2) 已有 beacon 与 Llama2。v3 §§4.1–4.3/Tables 1–2 对 Qwen2-7B 增 128K、多轮 Multi-Needle-in-a-Haystack 实测，定点比较 full 与不同压缩基线，20 次不同针位置，端到端量到压缩加生成。作者 Qwen2 x8 在受测负载约 2×，KV 留存比例另计，未证明无损通用知识回忆。UltraGist v2 的官方撤回页指向本版，两者只采同族改版。

### [GenRM：对投票聚合的生成预算与评分预算分开](https://arxiv.org/html/2408.15240v2)

[前版 2408.15240v1](https://arxiv.org/html/2408.15240v1) → 2408.15240v2，同 DOI `Updated` 版本字段 2024-10-14T01:02:31Z。v1 已有 next-token 验证、联合生成和固定候选 Best-of-N。v2 §4.1/Fig.5 加 MATH 加权 self-consistency，把验证分数汇总到同终答的轨迹而非仅选一条评分最高轨迹。作者在固定生成条件用生成解数量比较有监督 verifier；额外生成评分 token、重复答案与错误共现仍要分账。曲线不直接给端到端 GPU 延迟或外部 oracle。

### [TR-DPO：动态参考的旧机制扩到新评分人口](https://arxiv.org/html/2404.09656v3)

[前版 2404.09656v2](https://arxiv.org/html/2404.09656v2) → 2404.09656v3，同 DOI `Updated` 版本字段 2024-10-14T00:46:59Z。v2 已有定期复制／软更新参考的 TR 类方法与任务内 HC。v3 §4.3/T2 以同一 SFT 基线在 AlpacaEval 2 与 Arena-Hard 比较原方法和对应 TR，分 raw win rate、length control；§4.4 和 App.A 的 β、软硬更新、toy MDP 各自计。参考改动可能受学习率、更新周期、评委和任务人口影响，新结果不能替代部署质量和安全协议。

### [错误选项：在同一题集变换作答提示](https://arxiv.org/html/2409.00113v2)

[前版 2409.00113v1](https://arxiv.org/html/2409.00113v1) → 2409.00113v2，同 DOI `Updated` 版本字段 2024-10-14T00:08:37Z。v1 已有无正确选项与模型大小、对齐比较。v2 §4.4 Tables 4–5 在 BAD Level 2 固定题集换六种输出格式限制，并另报无附加提示条件。Qwen2-Math-7B 单提示反思得分 98.00%、六提示均值 82.25%，同期 Llama 3.1 405B 从 42.50% 变为 80.16%。测的是固定构造和响应计分，不能用分差证明普遍反思能力、训练因果或拒答安全。

### [纯 FP16：Adam 的 ε 影响在限定 CNN 上显化](https://arxiv.org/html/2305.10947v3)

[前版 2305.10947v2](https://arxiv.org/html/2305.10947v2) → 2305.10947v3，同 DOI `Updated` 版本字段 2024-10-14T00:14:43Z。v2 已讨论 Adam/RMSProp 的 ε 和低精度分母。v3 §5.3/T4 在 CIFAR-10 的纯 FP16 Adam 比较不同 ε；ResNet-18 在 ε=1e-3 与 1e-5 的准确率 78.2 与 22.5，ResNet-34 也有明显落差。主表 SGD、纯 FP16 与混合精度另算，不能据此给大模型统一 ε、吞吐或恢复保证。

### [重构式剪枝：把模型块和峰值驻留加入验收](https://arxiv.org/html/2406.15524v2)

[前版 2406.15524v1](https://arxiv.org/html/2406.15524v1) → 2406.15524v2，同 DOI `Updated` 版本字段 2024-10-14T00:16:09Z。v1 已有训练式重构过拟合与自生成校准。v2 App.B/T6 对 Llama-7B＋SparseGPT、batch 8 加梯度累积的峰值 GPU 显存分不同重构方式；T7 用 OPT-125M 的 50% 块内稀疏度比较 attention 或 FFN 的 WikiText2 困惑度。两表模型和计量不同，不能合成一份吞吐或把层披露推成全系统剪枝选型。

### [Agent Forest：投票收益按真实 token 预算核算](https://arxiv.org/html/2402.05120v2)

[前版 2402.05120v1](https://arxiv.org/html/2402.05120v1) → 2402.05120v2，同 DOI `Updated` 版本字段 2024-10-14T00:37:00Z。v1 已有重复独立生成和多数票。v2 §5.5/T5 与 App.B.3/Fig.14 给 GPT-3.5 运行的单 agent token 费用及扩大 ensemble 时合计预算，允许把更好 prompt 与更多样本放到同轴比。token 总量不等 GPU 并发、墙钟或费用；共享错误或错误多数仍会失败，结论限受测算术和闭答。

### [图规划：固定候选工具目录时的规模对照](https://arxiv.org/html/2405.19119v2)

[前版 2405.19119v1](https://arxiv.org/html/2405.19119v1) → 2405.19119v2，同 DOI `Updated` 版本字段 2024-10-14T00:31:45Z。v1 已有 SGC／GraphSAGE 和节点编号置换造成的反例。v2 §5.4/T3 新纳约 260 个节点的 UltraTool，分别计 Node-F1、Link-F1 与 token，比较固定模型在更大目录时的变化。受论文目录标签、模型对工具的提前了解及任务集合约束；计划标签不能证明真实执行、安全或获授权。

### [ShortGPT：残差相似度与实际删分支单独测](https://arxiv.org/html/2403.03853v3)

[前版 2403.03853v2](https://arxiv.org/html/2403.03853v2) → 2403.03853v3，同 DOI `Updated` 版本字段 2024-10-14T00:37:26Z。v2 已有 BI、比较多种度量、实际删层及 RWKV/Mamba 测试。v3 §2 Fig.2 补以训练 token 为横轴的层输入输出余弦轨迹，§2.2/T1 对 Llama2-7B-Base 的 PG19 100 项将 FFN 与 attention 置空读困惑度。余弦高只表明该读出接近，不能将样本相似、独立块影响及部署可删性视作同一结论。

### [SPO：多维偏好保持在实际标注样本上的对照](https://arxiv.org/html/2405.12739v2)

[前版 2405.12739v1](https://arxiv.org/html/2405.12739v1) → 2405.12739v2，同 DOI `Updated` 版本字段 2024-10-14T00:26:34Z。v1 已有顺序加入目标和合成的四种标记。v2 §4/T5 在 HelpSteer2 的标注配对上独立报告四维，区分已训维的保留与新维收益，并留旧合成证据作为另一口径。评价器、训练偏好及样本分布限制比较，多维总体改善不证明每维通用 Pareto 进步，也不能认证内容安全。

## 5. 缺口与下一步

- **本窗终态保留项。** 原 cs 当日 New/Cross/Replacement 回放缺失，839 条 DOI 与 468 条 OAI 只能支撑各自范围。[来源记录](../_sources/daily-20241015/SOURCE_EVIDENCE.md)列近档实证。Koala-36M 与 Meissonic 的原题摘相关日期证据尚不能唯一确定 arXiv 论文首公开日。已用 arXiv 登记者提供的精确版本字段恢复 Beyond Prompts 等具名修订，OAI 时间戳或只有提交日期的剩余对象不能独立证明公开日。若取得同期官方原榜、明确公开精确版本的作者记录或版本公开元数据，只重开具体身份。Meissonic 的模型发布候选仅用本日已证工件。
- OpenAI、Anthropic、Google、Meta、DeepSeek、智谱、Seed、百度、MiniMax 缺失的原目录和 Seed 未返分页，分别接受同期可覆盖日窗的官方历史页面、可读归档或确切作者技术原件并定点重开。腾讯混元整源和已停止身份依用户停点，明确解除停止且所需原件可读才恢复。外部保留项不用于正面证据、Books 或无遗漏断言。

窗外线索。DeepMind 的 Predicting from Strings 10-14 项目目录只是摘要及链接，正文公告联合条件落 BJT 10-15。Meta llama-models／llama-stack 0.0.42 和 CogView Replicate PR 公开于 BJT 10-15。Anthropic SDK 0.36.1 落 BJT 10-16。各交实际日报独立检查。

## 6. 复核

复核者：/root/weekly_projects（非作者）；/root 已独立完成首批准入及 Ch43 写前、实际写后复核。

结论：通过

独立重解析 10 页原始 DOI 响应（839 个 findable 独立身份，第十页空）与 arXivRaw 468 记录（无续翻）。逐条核 30 个首次原件的精确提交、公告日下界与同 DOI 上界，16 个旧版本日期取同一身份内有 vN 标注的日期数组，并与普通排程、相邻两精确版本核对。日期阵列是发布方声明的资源更新，与聚合记录更新时间、OAI 日期、提交和当前页面读取相分。外部元数据仍有遗漏的可能，不用恢复结果授三类原榜完整性。

独立对读 49 个家族在 §4 的机制、证据、边界及 Books 归属。重核 #417 主干、Diffusers #9570 的打开／合入与新增文件、Meissonic 作者首发工件，修正 ZipVL、图文变体和 RoPE 证据定位。Vireo 的 MMMU 反例、Trust-Align 原拒答消融在前版已经有，分别只领本版新增 Qwen-VL 和两模型族比较。重点排除复核包括 08851 同核早材料、UltraGist 撤回关系、旧版本文字限制与停止类身份。其余普通排除按来源与主题抽样，未逐篇重读。

Ch43 的新增段位于 SwiftKV 与 ridge 预测之间。/root 对比写前文件只见一段和空行，保暂存对象 9ebd6fc1、前后工作区指纹 987a2963/23a936bd。本文复读 §4/Fig.2 与 §6.3/Fig.5 并核实际段落，M2 Pro 上的受限 CPU 计时和原缓存的近似责任明确。V3、173 项研究测试、当地链接与 Git 空白检查通过。
