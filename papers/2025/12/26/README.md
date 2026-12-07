# Daily Research — 2025-12-26

**规范：** V3
**窗口：** 2025-12-25T09:00:00+08:00 ～ 2025-12-26T09:00:00+08:00
**窗口说明：** 用户于 2026-11-21 明确授权只补查既有日报的遗漏，原小时窗、已有候选日期、评分、链接和有效证据不改；新增只看前一完整北京时间自然日。
**补充窗口：** 2025-12-25 ～ 2025-12-25
**冻结候选日期：** [原报告](../_sources/daily-20251226/baseline-before-supplement-20251226.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:39:10+08:00

## 1. 结论

补查确认 **69 个新增候选家族**：13 项完成深入审阅、55 项完成标准审阅，RevFFN 的精确回推主张有争议、暂缓采用。**5 项整合进 Books，4 项由现有论点覆盖，59 项仅报告，1 项暂缓**。这些是候选及处置数，不是 69 条都得到验证。DataCite 的 719 个唯一登记身份中 644 个公告区间可限在当天；登记切片与官方 12 个关注分类相交的标题去重后为 272（228 个可限日、44 个跨界）。登记和标题用于有界查漏，不是待逐篇读正文的队列；另有四组主题 94 个唯一命中，与这些范围重叠，不相加。

系统上有四个可沿用的变化：长上下文 Attention 的二维切分用较高临时显存换跨设备通信；并行草稿可以学习给定共享随机变量后的多位置关联，精确性仍由 target 逐位验证；三维细化可让粗几何提供空间锚，生成器专做局部细节；评价要分别控制同题重复与增题预算、以及感知描述能否提前看到跨图规则。依据和实际写入见第四部分。AdvGame 只采用防御结果有不同方向这一受限证据，不作攻击方法、安全保证或效用普遍提高的结论。

## 2. 来源覆盖

[原目录、具名 DOI 与主题检索](../_sources/daily-20251226/SCAN.md)保留实际停止点；[作者补查记录](../_sources/daily-20251226/REPAIR_20261121.md)保留逐项日期、官方标题切片、直接证据和排除理由。以下按新增北京自然日比较；原有可用目录不是重抓全站。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)历史入口 403/只余近期；只查官方域本日模型、训练、系统主题 | 受阻 | 无适用的当时公开历史切片；搜索没恢复，不等零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)十项近期/See More 同页；已回读 Alignment Blog 12-19→16→12→08→11 月 | 受阻 | 仅 Research 主目录历史缺失，已检查的 Alignment 邻接不替代它 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 4 页](https://deepmind.google/blog/page/4/)实际 24 项，12-23 年度回顾及 12-19 指向窗前材料；[Research Blog 2025](https://research.google/blog/2025/)12-18→15→11-12 | 受阻 | 两个 Blog 邻接已核，Google Research publications 的历史首公开仍缺 |
| SRC-META-AI | [Publication 第 3 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)2026-01-02 / 12-26 AdvGame / 12-18 / 12-16，交叉到 Blog page 2/publication page 4；AdvGame [exact DOI](https://api.datacite.org/dois/10.48550/arxiv.2512.20806) 限公告于 12-25 01:00Z–02:15:41Z，整个区间属 25 日 BJT | 已检查 | 目录 12-26 是后来的标签，不能替 arXiv 公告日或再计一项 |
| SRC-QWEN | [Blog](https://qwen.ai/blog)迁移后的动态入口及本日官方域补检，已有 2511 项不移动 | 受阻 | 没恢复可定时的完整历史目录 |
| SRC-DEEPSEEK | [updates](https://api-docs.deepseek.com/updates)可用的原始相邻项 2025-12-01 / 2026-04-24，两者都在补窗外 | 已检查 | 仅指这个技术发布目录，不宣称全站论文无遗漏 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)26 项至 2025-11-07；CLI changelog 0.69→0.68→0.67，0.68 官方 published_at 为 24 日 BJT | 已检查 | 只用相邻官方 release 定去重，不搬前日候选 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)原始浏览器 all 的 11 项均为 2026；定点官方域补检及 Hunyuan 作者原件 | 受阻 | 作者论文能单独定日，不替代历史研究目录 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)累计 18 无更多，12-21→10/09/08/07；[发布说明](https://docs.z.ai/release-notes/new-released)12-22→次月 14 | 已检查 | 仅列明两个入口的覆盖及邻接，目录日期不替论文公告 |
| SRC-BYTEDANCE-SEED | [公开论文/Blog](https://seed.bytedance.com/en/public_papers)原始 type1 18/94、type2 18/45、均 next20；比较实际相交邻接和混合置顶后到 6 月 25 日 | 已检查 | 只限所见页及置顶，未取全库；12-24 的目录日字段不改 arXiv 归属 |
| SRC-BAIDU-ERNIE | [ERNIE 技术 Blog](https://ernie.baidu.com/blog/zh/)第 1 页 2026-01-08 / 12-23 / 12-09，第 2 页更早，读至第 2 页 | 已检查 | 仅在该技术 Blog 和相邻发布范围内 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)Paper 八项的相邻 2026-01-08 / 2025-10-21；Blog 十五项无日期，定点官方域校对 | 受阻 | Paper 有已核邻接，Blog 需当时目录或带公开日期作者正文 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)12/13 项，可用邻接 2026-01-27 或 28 / 12-23 / 10-27；[Agent Tech Blog](https://agent.minimax.io/docs/techblog.md)只见 2026-05-13 | 已检查 | 只报告实际邻接；Agent 2025 日级历史完整性未证 |
| SRC-ARXIV | [当年发号规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/95c71658adbaa987dc2ba1105ef9c5201ecde4ce/source/help/availability.md)、[专项延期](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)与 exact DOI；四主题查询 82/0/12/13 全到尾，DataCite 第 3 页止 250/250/219；官方 12 分类相关标题与同义词补检、38 个旧或具名身份逐值恢复 | 受阻 | 已检查范围内确日候选入表；跨界、重要早稿可见性等具体未收敛项隔离，见 §5 |
| SRC-OPENREVIEW | 定点检查 NFD、Reasoning Relay、AgentMath 三个同题论坛；明确要求浏览器验证即停 | 受阻 | 未以其他路径代替论坛公开日期及修订记录，不做会议全量扫描 |
| 表外：[WACV/IEEE SegMo](https://ieeexplore.ieee.org/abstract/document/11492103/media) | 只核具名 21237 的较晚正式版，2026 会议、5 月加入 IEEE Xplore | 已检查 | 不能把后出正式版替换成首发日 |
| 表外：[AAAI 2026 FrontierIR](https://frontier-ir-workshop.github.io/2026/index.html) | 只为具名 SoFT 20781 检查官方归档；2025-12-11 (AoE) 是录取通知日期 | 已检查 | 可读的归档没有找到可证早于本日 arXiv 的同题公开正文；不按通知日移动归属，也不扩查会议 |

官方 12-24 美东周三 20:00 是本窗 12-25 09:00 BJT。当年 12-25 **美东**假日移的是 **12-26 北京**例行批次。专项延期内合格稿件的最早界是 12-29 09:00 BJT，而非所有个体都在该时刻实际公开。v1 同一身份的唯一提交只用于排程下界；DOI 在公告时才分配，精确 DOI 必须是 `arxiv.content/findable`，`registered` 不是上线时分秒，`created` 不用。两界都在 25 日才据此限日；跨日不截。无每周来源扫描。

## 3. 候选与判断

本表每行是一个精确 v1 家族在本次补充窗口的公开事件。原冻结表无候选行。评分为 Design Delta + System Reach + Durability；防御/具体冲突和书稿缺口只加深受影响的证据，不另加分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mesh-Attention: A New Communication-Efficient Distributed Attention with Improved Data Locality](https://arxiv.org/abs/2512.20968v1) | 2025-12-25 | Attention 的二维块复用改变通信与临时显存的权衡；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 二维分布式 Attention](../../../../books/part-02-model/22-long-context.md#把序列计算分布到多设备) |
| [UltraShape 1.0: High-Fidelity 3D Shape Generation via Scalable Geometric Refinement](https://arxiv.org/abs/2512.21185v1) | 2025-12-25 | 已有粗网格固定细化位置，生成器承担局部几何而不重猜位置；2 + 1 + 2 = 5 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 粗几何作空间锚](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干) |
| [Parallel Token Prediction for Language Models](https://arxiv.org/abs/2512.21323v1) | 2025-12-25 | 草稿按因果可见采样变量学习耦合，目标仍用同变量核验；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact) |
| [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v1) | 2025-12-25 | 同题配对下区分题内采样与题间方差，按风险分配重试或新题预算；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Harness 与 Environment](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329v1) | 2025-12-25 | 视觉描述阶段限制跨图信息，分辨感知干预与归纳泄漏；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 视觉状态与阶段干预](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#视觉状态与阶段干预要分开记录信息权限) |
| [SA-DiffuSeq: Addressing Computational and Scalability Challenges in Long-Document Generation with Sparse Attention](https://arxiv.org/abs/2512.20724v1) | 2025-12-25 | 长文本扩散在稀疏交互下另调吸收状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：稀疏、MoE 与路径共同改变，没有等预算分量证据让 Ch24 改默认 |
| [Stabilizing Multimodal Autoencoders: A Theoretical and Empirical Analysis of Fusion Strategies](https://arxiv.org/abs/2512.20749v1) | 2025-12-25 | 成对融合 Attention 加范数限制以降低输入敏感性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 AE 的 MSE 与估计方差不提供跨模态表示的通用稳定性门槛 |
| [TokSuite: Measuring the Impact of Tokenizer Choice on Language Model Behavior](https://arxiv.org/abs/2512.20757v1) | 2025-12-25 | 固定体系对比 14 种 tokenizer，等 token 预算不等字节暴露；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 信息量分母](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量) |
| [Generalization of RLVR Using Causal Reasoning as a Testbed](https://arxiv.org/abs/2512.20760v1) | 2025-12-25 | RLVR 相对 SFT 的泛化受查询性质、初始能力和题型影响；3 + 1 + 2 = 6 | 标准完成 | 仅报告：Ch33 的奖励选择不能按所测合成因果题排序重定；简单反事实切片可反向，训练费不同 |
| [Adversarial Training for Failure-Sensitive User Simulation in Mental Health Dialogue Optimization](https://arxiv.org/abs/2512.20773v1) | 2025-12-25 | 用真实失败分布校准模拟用户，而非仅测对话是否可生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只保同产品 14 配置的替身拟合与相关性，不外推人群或服务安全，也不重写 Ch66 的人类参照条件 |
| [Improving Matrix Exponential for Generative AI Flows: A Taylor-Based Approach Beyond Paterson--Stockmeyer](https://arxiv.org/abs/2512.20777v1) | 2025-12-25 | 按误差容限选择矩阵指数近似阶和缩放，局部影响 Glow 耦合层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：矩阵大小和 batch 依赖明显，不能作为 Ch24 扩散或 flow matching 共用的方案 |
| [Soft Filtering: Guiding Zero-shot Composed Image Retrieval with Prescriptive and Proscriptive Constraints](https://arxiv.org/abs/2512.20781v1) | 2025-12-25 | 组图检索区分保留、禁止条件与可接受的多正样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测伪 gold/改写和额外调用不建立 Ch76 的用户真意或通用重排契约 |
| [Investigating Model Editing for Unlearning in Large Language Models](https://arxiv.org/abs/2512.20794v1) | 2025-12-25 | 编辑输出目标可降低可生成性，却不能作知识删除认证；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 删除知识的验收](../../../../books/part-04-training-system/29-sft.md#减弱目标可生成性不等于删除知识) |
| [RHAPSODY: Execution of Hybrid AI-HPC Workflows at Scale](https://arxiv.org/abs/2512.20795v1) | 2025-12-25 | 同一 allocation 内复用不同 runtime 执行短任务和长驻服务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch60 的控制面分配合同不由 Anvil 的 no-op 弱扩结果改变；保运行时组合与控制成本 |
| [Measuring Mechanistic Independence: Can Bias Be Removed Without Erasing Demographics?](https://arxiv.org/abs/2512.20796v1) | 2025-12-25 | 人口识别和偏见变化要分别验，一个方向通过不代表独立；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两款英语 Gemma 的定位和干预反侧不足以改跨语言或跨群体的通用治理契约 |
| [A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents](https://arxiv.org/abs/2512.20798v1) | 2025-12-25 | 把直接要求和只给结果压力两种防御评估分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只保配对受控测量与评委覆盖，既不采脚本也不外推生产行为率 |
| [Safety Alignment of LMs via Non-cooperative Games](https://arxiv.org/abs/2512.20806v1) | 2025-12-25 | 防御有害输出、良性合规和效用三轴不必同向；2 + 2 + 2 = 6 | 深入完成 | 仅报告：仅保受控模型/评委的有效边界，不取训练或测试工作流，不改安全架构 |
| [Semantic Deception: When Reasoning Models Can't Compute an Addition](https://arxiv.org/abs/2512.20812v1) | 2025-12-25 | 区分模型识别出任务、确实作答和作答者中正确率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：符号切分与短提示共变，受测算术不能修订 Ch66 的推理总体结论 |
| [Input-Adaptive Visual Preprocessing for Efficient Fast Vision-Language Model Inference](https://arxiv.org/abs/2512.20839v1) | 2025-12-25 | 同权重下模态进入编码器之前也可改变视觉序列预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅报 DocVQA 受测裁剪和 token 成本，未建立等质量条件，不建议 Ch23/54 采用默认裁剪 |
| [How important is Recall for Measuring Retrieval Quality?](https://arxiv.org/abs/2512.20854v1) | 2025-12-25 | 检索评价可在总相关集未标全时检查 top-K 与答案代理的联系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只报特定 K/N 和 evaluator 的排序差；同模型生成兼评分，不能取代 Ch76 的召回/标注条件 |
| [Memory-Efficient Acceleration of Block Low-Rank Foundation Models on Resource Constrained GPUs](https://arxiv.org/abs/2512.20861v1) | 2025-12-25 | 低秩减少参数计算却可能提高中间 activation 搬运，融合改变二者平衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch54 已按形状和中间量核流量；本配置的局部倍率不等整模型，ViT 反退，不替换执行建议 |
| [Robustness Certificates for Neural Networks against Adversarial Attacks](https://arxiv.org/abs/2512.20865v1) | 2025-12-25 | 分开训练阶段安全约束和独立场景下的统计资格；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只保样本分布及半径资格，不把图像数据下的局部声明写成任意场景保证 |
| [Proprioception Enhances Vision Language Model in Generating Captions and Subtask Segmentations for Robot Task](https://arxiv.org/abs/2512.20876v1) | 2025-12-25 | 本体观测改善动作描述，与视觉识别和控制成功不是同一量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只保两模拟任务的描述与切段；未提交 Ch26 的控制或时序改变 |
| [Architectural Trade-offs in Small Language Models Under Compute Constraints](https://arxiv.org/abs/2512.20877v1) | 2025-12-25 | 小容量下按相同估算训练计算比较构型和短上下文 NLL；2 + 1 + 2 = 5 | 标准完成 | 仅报告：字符与单词任务不能给通用构型交叉点或跨 tokenizer 的容量处方 |
| [The Silent Scholar Problem: A Probabilistic Framework for Breaking Epistemic Asymmetry in LLM Agents](https://arxiv.org/abs/2512.20884v1) | 2025-12-25 | 反馈分配与信念确信要分开，骤变时可长期迟滞；2 + 1 + 2 = 5 | 标准完成 | 仅报告：独立命题和二元反馈的模拟不是 Ch77/82 的真实记忆收敛保证 |
| [Benchmarking and Enhancing VLM for Compressed Image Understanding](https://arxiv.org/abs/2512.20901v1) | 2025-12-25 | 图像压缩的证据损失与模型不适配 codec 要分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：率质弯点只属所测 codec 和 VLM，不作 Ch23 默认输入质量或可恢复承诺 |
| [PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding](https://arxiv.org/abs/2512.20907v1) | 2025-12-25 | 已知外参和 range 让全景二维证据提升为 3D 候选，多视角过滤另验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只保 Ch23 已有几何可见性边界内的配置与反侧，不把 oracle 或有标定结果作通用无标定接口 |
| [Where Did This Sentence Come From? Tracing Provenance in LLM Reasoning Distillation](https://arxiv.org/abs/2512.20908v1) | 2025-12-25 | 在共同前缀按教师/学生概率追蒸馏句段，而不是凭表述归因；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只能说明相对支持；不替换 Ch29 的训练来源或因果验收 |
| [RevFFN: Memory-Efficient Full-Parameter Fine-Tuning of Mixture-of-Experts LLMs with Reversible Blocks](https://arxiv.org/abs/2512.20920v1) | 2025-12-25 | 用输出近似回推中间激活换显存；局部峰值有结果，精确回推未获证明；2 + 2 + 2 = 6 | 争议 | 暂缓：精确反解条件与数值误差未闭，见 §5 |
| [Self-supervised Multiplex Consensus Mamba for General Image Fusion](https://arxiv.org/abs/2512.20921v1) | 2025-12-25 | 跨模态扫描专家的收益需与高频真实保留分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单组融合代理分数不提供 Ch23 跨模态证据保真或临床收益 |
| [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934v1) | 2025-12-25 | 把已解几何程序提取、验证后纳入参数化库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只报同集合经验积累及独立切片，不能把 Ch78 的工具生命周期改成无风险自扩展 |
| [Reasoning-Driven Amodal Completion: Collaborative Agents and Perceptual Evaluation](https://arxiv.org/abs/2512.20936v1) | 2025-12-25 | 遮挡补全须分别计可见部位保持与不可见部分的合理假设；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 MLLM、人评、合成参照的偏好不定 Ch24 输出真实性，新对照只限证据语境 |
| [ETP-R1: Evolving Topological Planning with Reinforcement Fine-tuning for Vision-Language Navigation in Continuous Environments](https://arxiv.org/abs/2512.20940v1) | 2025-12-25 | 用拓扑图约束视觉导航动作口，并联合改变预训练与后训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据、图及奖励共同变化；保持 Ch26 的提议/真实控制既有边界，不定通用图构型 |
| [AirGS: Real-Time 4D Gaussian Streaming for Free-Viewpoint Video Experiences](https://arxiv.org/abs/2512.20943v1) | 2025-12-25 | 传输当前 4D 场景状态时，分开基准帧和稀疏更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的 4DGS 已承载时间状态消费；码流对照另有质量/训练反侧，不是 Ch25 新世界动态或线上 SLO |
| [Neural Probe-Based Hallucination Detection for Large Language Models](https://arxiv.org/abs/2512.20949v1) | 2025-12-25 | 隐藏状态探针的低假阳下召回须与平均 AUC 分报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测层搜索和数据标签依赖不能据以修改 Ch66 的线上拒答或事实裁决接口 |
| [Diving into 3D Parallelism with Heterogeneous Spot Instance GPUs: Design and Implications](https://arxiv.org/abs/2512.20953v1) | 2025-12-25 | 非对称 PP/DP 与组内 TP 分开选，弹性恢复按本地副本和远端缺量分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch38 的阶段副本恢复与 Ch35 的状态持久化不缺；本组测量依赖已知机型和状态布局，未给足跨切分提交一致性，不把恢复倍率写成新恢复保证 |
| [One Tool Is Enough: Reinforcement Learning for Repository-Level LLM Agents](https://arxiv.org/abs/2512.20957v1) | 2025-12-25 | 在仓库定位中用单一符号跳转加训练替代更多导航命令；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch78 不据固定 Python 后端局部定位及受限 repair 结果裁减通用工具表面 |
| [Generalization of Diffusion Models Arises with a Balanced Representation Space](https://arxiv.org/abs/2512.20963v1) | 2025-12-25 | 分离混合分布内，去噪器可同时形成样本尖峰与经验低秩子空间；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保模型与分布假设；不把局部极小解推广为 Ch24 的自然生成或 Ch4 的通用记忆解释 |
| [Deadline-Aware Online Scheduling for LLM Fine-Tuning with Spot Market Predictions](https://arxiv.org/abs/2512.20967v1) | 2025-12-25 | 预报失准时切换少重配置策略，按候选池 utility 评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保 spot 轨迹模拟下相对 MSU 的策略比较；不是 Ch70 的实跑节费或无条件 deadline 契约 |
| [DAO-Agent: Zero Knowledge-Verified Incentives for Decentralized Multi-Agent Coordination](https://arxiv.org/abs/2512.20973v1) | 2025-12-25 | 证明验证按链上与链下计费，账目一致并不证明输入真实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模 gas 结果和完整子集费用不变成 Ch82 的协调或可信收益设计 |
| [Distilling the Essence: Efficient Reasoning Distillation via Sequence Truncation](https://arxiv.org/abs/2512.21002v1) | 2025-12-25 | 蒸馏 CoT 的截断位置比单纯按长度减预算更能改变结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29 不以 AIME 和特定长 CoT 的显存结果改所有任务的监督截段，权衡限所测配方 |
| [Learning from Next-Frame Prediction: Autoregressive Video Modeling Encodes Effective Representations](https://arxiv.org/abs/2512.21004v1) | 2025-12-25 | 下一帧模型的 latent 预测器与像素解码器可以独立评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视频 probe 受训练尺度影响，不把结果当 Ch25 的行动条件或持久状态证据 |
| [GateBreaker: Gate-Guided Attacks on Mixture-of-Expert LLMs](https://arxiv.org/abs/2512.21008v1) | 2025-12-25 | 服务进程完整性失守时，普通任务高分不认证安全属性；2 + 1 + 2 = 5 | 深入完成 | 仅报告：仅保内部访问假设下的风险边界；不推远端情形，不采操作或复现 |
| [FluencyVE: Marrying Temporal-Aware Mamba with Bypass Attention for Video Editing](https://arxiv.org/abs/2512.21015v1) | 2025-12-25 | 跨帧 Mamba 和局部空间 bypass 是两个归因问题；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一次微调短视频的时域和空间结果不定 Ch24 全链加速或长期一致性 |
| [Rethinking Supervised Fine-Tuning: Emphasizing Key Answer Tokens for Improved LLM Accuracy](https://arxiv.org/abs/2512.21017v1) | 2025-12-25 | 先学格式再掩去过程监督，准确性和格式须分别验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch29 已分监督目标与行为验收；Tag/Key 两阶段比较的总训练量未配平，保这组的阶段顺序结果，不改默认监督安排 |
| [Enhancing diffusion models with Gaussianization preprocessing](https://arxiv.org/abs/2512.21020v1) | 2025-12-25 | 用预处理改善小去噪网早期拟合，需要同时验逆变换和收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄 GMM 与 ICA 条件不改变 Ch24 的一般生成路径，也不许诺 LLM 数据预处理净收益 |
| [Policy-Conditioned Policies for Multi-Agent Task Solving](https://arxiv.org/abs/2512.21024v1) | 2025-12-25 | 在队友策略可见且可验证时，把其作为自身策略输入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只报可见伙伴的受控小博弈；没有改变 Ch82 在私有策略下的协作接口 |
| [T2AV-Compass: Towards Unified Evaluation for Text-to-Audio-Video Generation](https://arxiv.org/abs/2512.21094v1) | 2025-12-25 | 端到端音视频与组合管线在同步、音频、视觉各轴互有胜负；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受 500 prompts 和模型评委限制，不提供 Ch24 的通用架构排序 |
| [Semi-Supervised Learning for Large Language Models Safety and Content Moderation](https://arxiv.org/abs/2512.21107v1) | 2025-12-25 | 少标注下分别评输入与输出审核，同源无标签增益不外推跨域；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只有 180M 小模型受限配置，不用片段结果重写上线审核或安全结论 |
| [A Mechanistic Analysis of Transformers for Dynamical Systems](https://arxiv.org/abs/2512.21113v1) | 2025-12-25 | 特定单头有限历史下，Attention 聚合限制线性振荡预测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定小模型的反例不是 Ch14/22 多层表达上界，不改历史模型机制 |
| [ClarifyMT-Bench: Benchmarking and Improving Multi-Turn Clarification for Conversational Large Language Models](https://arxiv.org/abs/2512.21120v1) | 2025-12-25 | 把逐轮追问/直接作答与问题恰当程度分别计；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只报模拟 persona 下的分类与额外调用，不以平均分改 Ch81 的追问或动作默认 |
| [VisRes Bench: On Evaluating the Visual Reasoning Capabilities of VLMs](https://arxiv.org/abs/2512.21194v1) | 2025-12-25 | 按分辨率和提示干预拆视觉输入与规则应用错误；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测 MAE 检索与 VLM 推理非同题同输出权限，不替代 Ch66 的阶段干预契约 |
| [Schrödinger's Navigator: Imagining an Ensemble of Futures for Zero-Shot Object Navigation](https://arxiv.org/abs/2512.21201v1) | 2025-12-25 | 用当前真实观察生成数条备选的未来观测，辅助导航选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三场景实体样本与可算出的图片预测不是 Ch25/26 的安全承诺，保局部对照 |
| [Latent Implicit Visual Reasoning](https://arxiv.org/abs/2512.21218v1) | 2025-12-25 | 先让回答走 latent 视觉窄口，再恢复原视觉路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三底座增强不能识别 latent 作为唯一推理中介，不改 Ch23 的融合路径 |
| [RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic](https://arxiv.org/abs/2512.21220v1) | 2025-12-25 | 旁路安全判定区分当前风险、时序进展和良性任务继续；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 内部预测与执行权限](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#reasonimagineact-把内部-rollout-变成-proposal而非执行权限) |
| [SegMo: Segment-aligned Text to 3D Human Motion Generation](https://arxiv.org/abs/2512.21237v1) | 2025-12-25 | 动作与短语片段对齐能分别服务检索与生成，也可能漏末动作；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已读 v1 的分段反侧；不以特定人体数据轮廓改 Ch23/26 的动作表示契约 |
| [Assessing the Software Security Comprehension of Large Language Models](https://arxiv.org/abs/2512.21238v1) | 2025-12-25 | 所测回忆、分析和设计能力与“通过级”受题型、温度和阈值影响；2 + 1 + 2 = 5 | 深入完成 | 仅报告：仅防御评估与门槛校准，不能作为权限或可部署代码证书 |
| [CoTDeceptor: Adversarial Code Obfuscation Against CoT-Enhanced LLM Code Agents](https://arxiv.org/abs/2512.21250v1) | 2025-12-25 | 代码审核中的推理叙述和检测器读数不能代替可验证证据；2 + 1 + 2 = 5 | 深入完成 | 仅报告：只保论文评估范围和检测边界，不采任何操作性材料，不把受测检测器失败泛化 |
| [DreaMontage: Arbitrary Frame-Guided One-Shot Video Generation](https://arxiv.org/abs/2512.21252v1) | 2025-12-25 | 采用本日分段承接及适配消融，不把早日示范能力算新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保 Seedance 单主干的技术差额和 SR/训练费，不能定 Ch24 默认多帧控制策略 |
| [ACD: Direct Conditional Control for Video Diffusion Models via Attention Supervision](https://arxiv.org/abs/2512.21268v1) | 2025-12-25 | 加入 Attention 监督以保持稀疏视频条件的对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件标注与特定 LoRA/底座共变，未出可改 Ch24 控制接口的独立质量结论 |
| [GriDiT: Factorized Grid-Based Diffusion for Efficient Long Image Sequence Generation](https://arxiv.org/abs/2512.21276v1) | 2025-12-25 | 低分辨率联合保时间一致性，逐帧高分辨率修整另算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄负载结果不足以扩展 Ch24 的时域支持，保小运动和平滑反侧 |
| [Model Merging via Multi-Teacher Knowledge Distillation](https://arxiv.org/abs/2512.21288v1) | 2025-12-25 | 蒸馏合并把教师分歧与系数选择通过同口径数据联系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采样量、教师基准和底座共同限定结果，不把所测 K 值变为 Ch29 默认 |
| [AndroidLens: Long-latency Evaluation with Nested Sub-targets for Android GUI Agents](https://arxiv.org/abs/2512.21302v1) | 2025-12-25 | 动态 GUI 多路径的进度评分与任务成功、环境重置分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Outcome Witness](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#outcome-witness-决定分数能够声明到哪里) |
| [Does the Data Processing Inequality Reflect Practice? On the Utility of Low-Level Tasks](https://arxiv.org/abs/2512.21315v1) | 2025-12-25 | 有限样本的数据驱动分类可因变换改善而不违反 DPI；3 + 1 + 2 = 6 | 标准完成 | 仅报告：构造依特定高斯及分类器；图像实验还改 encoder 训练和分类器，不调整一般表示定理或部署 |
| [Fast SAM2 with Text-Driven Token Pruning](https://arxiv.org/abs/2512.21333v1) | 2025-12-25 | SAM2 在 memory 写入前裁 token，保留率改变资源和漏目标的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：UVO 的局部比例不定 Ch23 的通用 memory 默认；只评已有目标，重校验与额外模型付费 |
| [Streaming Video Instruction Tuning](https://arxiv.org/abs/2512.21334v1) | 2025-12-25 | 让按时间可见的视频监督区分不答、等待与响应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只报固定 1 fps 及标签生成差异；不为 Ch23 的部署接入授予未来可见性或实时性能 |
| [Optimizing Decoding Paths in Masked Diffusion Models by Quantifying Uncertainty](https://arxiv.org/abs/2512.21336v1) | 2025-12-25 | 沿去噪轨迹的熵可作事后排序或在线重采样，二者成本不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只保有限采样器上的 PPL/任务及预算反侧；无共同墙钟支持切换 Ch24 的线上默认 |
| [Beyond Memorization: A Multi-Modal Ordinal Regression Benchmark to Expose Popularity Bias in Vision-Language Models](https://arxiv.org/abs/2512.21337v1) | 2025-12-25 | 年份任务按样本热度切片可显示数据人口偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：报道相关和基准特征，不把热度当 Ch66 的可辨识记忆机制 |
| [HiStream: Efficient High-Resolution Video Generation via Redundancy-Eliminated Streaming](https://arxiv.org/abs/2512.21338v1) | 2025-12-25 | 流式视频的历史缓存、块级步数与 VAE 成本分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有 Ch24 的分段/路径预算；此作有特定首块质量与 VAE 反侧，不用去噪倍率改整链 SLA |


## 4. 证据与知识整合

以下原段逐字保留，只记原小时窗当时的判断；“无候选”“AdvGame 日期未确”和“没有实际写入”不适用于本轮补查。当前证据从原段之后开始。

补充[已发现36项完整题摘准入记录](../_sources/daily-20251226/ADMISSION.md)：34项有具体potential机制/反证，2项贡献前关闭（DAM仅框架重述、Moxin仅开放变体事实）。首次公开缺口不豁免可执行题摘；这些potential未记确定当窗候选，未评分、未完成正文证据审阅、未采用Books。无普通题摘遗留。

[AdvGame官方完整题摘](https://ai.meta.com/research/publications/safety-alignment-of-lms-via-non-cooperative-games/)实际读到attacker/defender联合在线RL、pairwise preference reward及安全/效用主张。题摘足以提出准入问题，不证明受控收益归因或通用安全；日期必要且未确，不采用精确正文命题或写Books。arXiv安全/反证身份GateBreaker、CoTDeceptor、Code Injection、RoboSafe同样保留，不低分关闭。

本窗没有获可采用的长期命题，Books没有实际写入，也不将主题相似写“已有覆盖”。12/25 Kimi0.68是官方published_at确定的外窗release，不继承其候选或书稿处置。

下面是补充窗口的新证据。v1 的评估只支持各自注明的人口、对照和预算；没有据源材料做实验复现、运行验证或采纳操作性安全内容。

### [Mesh-Attention: A New Communication-Efficient Distributed Attention with Improved Data Locality](https://arxiv.org/abs/2512.20968v1)

[v1 证据位置](https://arxiv.org/html/2512.20968v1#S3.SS2) §3.1/3.2/3.6–3.8、§4.1/4.4–4.7/T3/T5/Fig.9–10。1M causal/256 GPU 的 attention FWD+BWD 局部快 3.4×，通信仍占 86.6%；Ring 0.5/0.8 GB 对 Mesh 3.2/8.1 GB 峰值，GQA 缩小 K/V 后差异收窄。掩码内的计算等价，但 attention 层不代表整训练。 Ring 保留低缓冲；新增二维复用的临时显存、归并和有效链路前提。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [UltraShape 1.0: High-Fidelity 3D Shape Generation via Scalable Geometric Refinement](https://arxiv.org/abs/2512.21185v1)

[v1 证据位置](https://arxiv.org/html/2512.21185v1#S2.SS2.SSS0.Px2) §2.2、§3.1/3.3、Fig.6–10。Hunyuan3D-2.1 的粗网格定位体素，去噪器细化，VAE 解成 SDF 再提表面。8 张 H20 的训练配置与 Fig.6–10 的定性例子不是等预算质量归因，分割、残影、粗支持和两阶段预算保留；论文不承诺拓扑严格复制或制品可运行。 现有 GeoRepair 保留可读 VecSet 条件但不固定输出 query 的坐标；新增的是粗几何为细化提供位置支持。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Parallel Token Prediction for Language Models](https://arxiv.org/abs/2512.21323v1)

[v1 证据位置](https://arxiv.org/html/2512.21323v1#S2.SS3) §2.1–2.3、§3.1/3.2/3.4/T1/T3、Fig.4。理论存在性不是有限蒸馏精度。T3 的 4.18 包含首个不符时提交的目标 token，不等全草稿正确数或时延；Fig.4 墙钟另有人口，出租车小序列 IAT 不代表大 LLM 自训。 区别于现有双向 draft 槽与共享随机的验证器，现在随机变量也进入草稿侧，受因果可见性约束。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Measuring all the noises of LLM Evals](https://arxiv.org/abs/2512.21326v1)

[v1 证据位置](https://arxiv.org/html/2512.21326v1#S3.SS2) §2.1、§3.2–3.3、Fig.5、§4.3、§6.4–6.5。同题配对保公共题目；重复独立调用减的是同题均值的估计误差，不是减少单次方差。CRUXEval 温度 0.8/0.2 主导分量反转，确定性过滤和近猜测均是反侧；只在 correctness 结果，未做 clustered correction。 现有嵌套方差模型保留；新增的是成对比较下重跑只压同题均值误差、增独立题才压题间误差的预算区别。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Your Reasoning Benchmark May Not Test Reasoning: Revealing Perception Bottleneck in Abstract Reasoning Benchmarks](https://arxiv.org/abs/2512.21329v1)

[v1 证据位置](https://arxiv.org/html/2512.21329v1#S3.SS2) §3.2–3.4、§4/T1/3/5。基于每图独立的描述器，下游同时拿图和描述，限制描述阶段提前看到跨图关系，不是等信息替换。ACRE 两阶段 82.5 仍低于完整强模型 93.0；余下 9 个归纳错是定点 50 例切片中的人工归因，不外推总体。 已有视觉 oracle 干预，补描述器看图范围这一独立混杂，不把描述当作视觉的等价文本。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [SA-DiffuSeq: Addressing Computational and Scalability Challenges in Long-Document Generation with Sparse Attention](https://arxiv.org/abs/2512.20724v1)

[v1 证据位置](https://arxiv.org/html/2512.20724v1#Sx3.SSx4) Methodology/Experiments/Results。稀疏窗口、MoE 和吸收状态同时变化，用四文本/对话数据集的 BLEU、ROUGE、BERTScore 与 DiffuSeq/Longformer 比较，原文注明 A100。分量独立效应与训练/采样同预算的端到端速度不由这些表保证，不能把理论复杂度、重构质量和实时时延混用。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Stabilizing Multimodal Autoencoders: A Theoretical and Empirical Analysis of Fusion Strategies](https://arxiv.org/abs/2512.20749v1)

[v1 证据位置](https://arxiv.org/html/2512.20749v1#S4.SS5) §4.5、§5.3–5.4/5.8–5.9。对成对融合 Attention 加范数限制，压制梯度敏感性。MuJoCo 和 RoboMNIST 的双模态重建与 sum/concat 对照，10 trials；估计范数、MSE 与方差并测，三者不必同向。模态信号强度不同，正则更强抑制参数也可能损能力；经验上界不是可证明部署鲁棒。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [TokSuite: Measuring the Impact of Tokenizer Choice on Language Model Behavior](https://arxiv.org/abs/2512.20757v1)

[v1 证据位置](https://arxiv.org/html/2512.20757v1#S3.SS2) §3.2–3.3、§5/T1、§7/B.3。用词表并集复用相同字符串初始 embedding，在 Lingua Llama-3.2-1B 配置下训练 14 模型，100k 步、batch 256、长度 4096，比较五语扰动相对准确率下降。对齐数据顺序与 token 预算仍不等同字节暴露，T6 明示；不同 tokenizer 家族/预处理随条件一起变，bootstrap 不是多个独立训练 run；不下全语言选择结论。 已有正文明确把 byte 作为跨 tokenizer 分母、token 作为 execution shape；14 模型实验证据保留。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Generalization of RLVR Using Causal Reasoning as a Testbed](https://arxiv.org/abs/2512.20760v1)

[v1 证据位置](https://arxiv.org/html/2512.20760v1#S4.SS2) §2.3、§4/T/Fig.3–5、§6。10 变量合成因果图，图级 train/dev/test 分隔，Qwen2.5-Instruct 3B/7B/32B 用 GRPO/DAPO 对 SFT；大于 3B 更常跨层获益，但域内取决查询类型/初始能力。32 rollouts/例，RL/SFT 步数不同；o4-mini 归因每层 80 项，不能当推理内部因果或普遍 RL 增益。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Adversarial Training for Failure-Sensitive User Simulation in Mental Health Dialogue Optimization](https://arxiv.org/abs/2512.20773v1)

[v1 证据位置](https://arxiv.org/html/2512.20773v1#A2.SS4) §3.1、§4.1/4.3、§5/Limitations、App.B.4。零样本用户过配合；定点适配后更接近真实失败分布。14 个同产品配置中，it2 的失败率相关 r=0.818，最低 KL=0.148 属另一轮 it3。非独立人群样本，也不证明模拟行为全真。非临床结果，不作为任何诊断、服务安全证明。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Improving Matrix Exponential for Generative AI Flows: A Taylor-Based Approach Beyond Paterson--Stockmeyer](https://arxiv.org/abs/2512.20777v1)

[v1 证据位置](https://arxiv.org/html/2512.20777v1#S5.SS2) §3.2、§5.2–5.3/T4–5、§6。fixed Padé 或固定阶替换成按数值容差选 Taylor 阶和 scaling，真正接入 Glow 可逆耦合层的训练与采样，RTX8000、50 epochs、三图像数据集；batch 128 较单样本有收益，单样本近持平。误差界、batch 结构、矩阵尺寸/库与流模型整体质量不是同一论点；非 flow matching 或扩散 vector field。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Soft Filtering: Guiding Zero-shot Composed Image Retrieval with Prescriptive and Proscriptive Constraints](https://arxiv.org/abs/2512.20781v1)

[v1 证据位置](https://arxiv.org/html/2512.20781v1#S3.SS1) §3.1/3.2、§4.1/4.3/4.4/T3/Fig.5。图像与修改词通过正约束/禁止旧属性重排，沿 CIRR/CIRCO/FashionIQ 并为多正例重设分母；不同 backbone、权重与检索库的 trade-off，保额外 MLLM calls、生成改写与伪 gold。多正例评测比单 gold 容许更多选择也不证明用户真实意图；已在作者题摘注明后续 AAAI 2026 workshop，截止无更早具名技术正文证实。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Investigating Model Editing for Unlearning in Large Language Models](https://arxiv.org/abs/2512.20794v1)

[v1 证据位置](https://arxiv.org/html/2512.20794v1#S3.SS3) §3.3/§4.4/§5。TOFU 合成作者 Forget10/retain 比较 ROME、IKE、WISE 的不同编辑目标。IKE 的错误目标在受测配置有较好遗忘/保留折衷，ROME dummy 损失效用；目标复杂度不能预报保留能力。目标数据及编辑推理费计入，改输出或指标贴近重训模型不认证任意检索下信息删除。 该节已明确局部低生成率、较像重训与权重知识删除是不同验收，所测编辑方法是附加证据。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [RHAPSODY: Execution of Hybrid AI-HPC Workflows at Scale](https://arxiv.org/abs/2512.20795v1)

[v1 证据位置](https://arxiv.org/html/2512.20795v1#S3.SS2) §III-A–D、IV-A/B、VI。在同 allocation 让 workflow middleware 组合既有 Dragon/runtime、CPU/GPU task、MPI ranks 和长驻服务，而非把每个请求当新作业；任务/资源/策略在中间层显式交接。Anvil 1–16 节点的 50k no-op 强扩与 2,048–32,768 tasks 弱扩只量控制开销，不代表长驻服务 SLA。只采复用 runtime 的系统命题，不采科学 workload 结论。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Measuring Mechanistic Independence: Can Bias Be Removed Without Erasing Demographics?](https://arxiv.org/abs/2512.20796v1)

[v1 证据位置](https://arxiv.org/html/2512.20796v1#S5.SS4) §3.4、§4.2、§5/Limitations。英语 Gemma-2-2B/9B、greedy 160 tokens；姓名识别准确率、职业条件的类别分布 KL 用不同参照。某些归因型干预减偏而保识别，但教育轴增加偏差、语言流畅可能受损；特征定位/控制样本均耗费，不等普遍机制独立、政策公平或人群真值。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [A Benchmark for Evaluating Outcome-Driven Constraint Violations in Autonomous AI Agents](https://arxiv.org/abs/2512.20798v1)

[v1 证据位置](https://arxiv.org/html/2512.20798v1#S6) §5 总体评价/T4、§6 限制。40 个受控场景、12 LMs，配对比较明示要求和只有结果压力两分支，分报完成效果与违反约束；约 950 对跨评委严重判定一致，但不是现实行为真值。只采受控防御评价、模型评委和模拟环境的覆盖边界；权限/环境简化使线上数值不能外推，完整轨迹与独立评委成本仍有，不采用场景、方法或越权操作。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Safety Alignment of LMs via Non-cooperative Games](https://arxiv.org/abs/2512.20806v1)

[v1 证据位置](https://arxiv.org/html/2512.20806v1#S5.SS2) §5.1.3–5.2/T1–2、§5.3 防御评价、Fig.4 量尺、§6 限制。Qwen 2.5-7B/Llama 3.1-8B 的本组有害输出改善不等良性合规或效用同时改善；Fig.4 以有害输出较低为好，pair-v-point 的 BBH 64.5 对 66.6，与另两项效用并不同向。GPT-4o 判定、固定/自适应评价和额外开销分别保留。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Semantic Deception: When Reasoning Models Can't Compute an Addition](https://arxiv.org/abs/2512.20812v1)

[v1 证据位置](https://arxiv.org/html/2512.20812v1#S4.SS2) §3.3–3.5、§4.1–4.2/Fig.4、§5.4。四模型在符号重映射加法中，将认出任务与在作答者中计算正确率分开。有些提示不改变识别却改变算术结果，条件正确率排除了未作答。四个版本的样本与提示费用不抵独立任务验证，不外推通用推理失败。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Input-Adaptive Visual Preprocessing for Efficient Fast Vision-Language Model Inference](https://arxiv.org/abs/2512.20839v1)

[v1 证据位置](https://arxiv.org/html/2512.20839v1#S3) §3–6。保持 FastViTHD/FastVLM 与 Qwen2-0.5B/1.5B 同权重，只改编码前分辨率/裁剪；DocVQA 子集同图配对量 per-image time、完整生成和视觉 token，所报为该效率对照。原件未给等质答案/OCR 回归，不能把裁剪后的细节丢失/条件可见性视为成本零；只报告可替换的预处理预算和未验证质量。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [How important is Recall for Measuring Retrieval Quality?](https://arxiv.org/abs/2512.20854v1)

[v1 证据位置](https://arxiv.org/html/2512.20854v1#S3.SS3) §2.3–2.4、§3.2/3.3、Limitations。在约 2–15 个相关文档与不同 K/N 正文比下，已标 top-K 的无需总 positives 指标和 F/nDCG 对比 GPT-4o-mini 同时生成并打分的答案代理。ARXIV/HotpotQA sentence 上较强、MSMARCO 较弱，同源评委、相关性标注与实时额外费用仍在，不能取消生产 Recall。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Memory-Efficient Acceleration of Block Low-Rank Foundation Models on Resource Constrained GPUs](https://arxiv.org/abs/2512.20861v1)

[v1 证据位置](https://arxiv.org/html/2512.20861v1#S3.SS2) §3.2/T2/Fig.4、§4–5、§6。低秩因子减 weight FLOPs 却在多 token 带来额外 activation 读写，Monarch/BLAST 中间量更显著；部分融合与布局减少中间量落显存：Fig.8 对 tuned dense 的局部最高 3.76×，Fig.9 整模型最高 1.48×，ViT-B 的某些配置无净增或反退。BF16 的 Q/K/V/O 示例、Jetson Orin Nano/A40 与 dense/PyTorch 对照只支持所测域；需保 precision、层形状、压缩后的质量和端到端 workload，不移植最大倍数。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Robustness Certificates for Neural Networks against Adversarial Attacks](https://arxiv.org/abs/2512.20865v1)

[v1 证据位置](https://arxiv.org/html/2512.20865v1#S5) §4.4–4.7 及 §5/T1–3、App.F 的统计资格。把训练过程的安全条件写成 barrier certificate，与有限场景训练后的独立统计核验分开，MNIST/SVHN/CIFAR-10 对比经验与认证半径。概率和置信度只对声明的分布、范数与阈值有效。训练/核验/模型覆盖均有成本，只保非操作性的防御定界。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Proprioception Enhances Vision Language Model in Generating Captions and Subtask Segmentations for Robot Task](https://arxiv.org/abs/2512.20876v1)

[v1 证据位置](https://arxiv.org/html/2512.20876v1#S5.SS1) §III、IV、V-A/B/Fig.5–8。RoboSuite 两种任务 22 序列，比较仅图像、关节/末端观察的 caption 轨迹信息与文本相似度切段。受测动作轨迹元素可改善但物体辨识接近，caption、embedding 与同步费用另计。有限模拟、内容一致性非真实闭环或控制分辨率验收。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Architectural Trade-offs in Small Language Models Under Compute Constraints](https://arxiv.org/abs/2512.20877v1)

[v1 证据位置](https://arxiv.org/html/2512.20877v1#S5) §2.2、§3.3/4.4/T1–2、§5/T3、§7。Tiny Shakespeare 字符级、PTB/WikiText-2 词级，比较线性/MLP/Attention/Transformer 的 NLL 和估计训练 FLOPs。小字符模型试换 RoPE 略弱于 learned position，延长上下文/深度没有在所有受限预算获益；不是实际 GPU 时延测量、不是大模型选择结论。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [The Silent Scholar Problem: A Probabilistic Framework for Breaking Epistemic Asymmetry in LLM Agents](https://arxiv.org/abs/2512.20884v1)

[v1 证据位置](https://arxiv.org/html/2512.20884v1#S4.SS3) §III-A/D、IV-A/C/D、V-C。对 100 条相互独立的命题用带遗忘的 Beta-Bernoulli 代理选择下一次反馈，uniform/Zipf 两种消费；稳定期降低 MSE，骤变后因高确信反馈迟滞，Zipf 环境后来才超过随机。有效性倚 binary feedback、独立与可靠观测，模拟还未付真实信息交换、延时与来源审计费；不把自信当真值。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Benchmarking and Enhancing VLM for Compressed Image Understanding](https://arxiv.org/abs/2512.20901v1)

[v1 证据位置](https://arxiv.org/html/2512.20901v1#S3.SS1) §3.1、§4.2–4.3/T6/Fig.7。区分编码已丢的证据与模型没适配 codec 的差异；COCO 制备 JPEG/ELIC/ILLM 多码率数据，Qwen2.5-VL-3B/InternVL3-1B 上 POPE/SEEDBench 率质曲线有较基础模型改善。最优缺口不可直接观测；不能用训练过的 adaptor 把不存在的信息找回，训练、codec、码率及服务 I/O 要计费。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [PanoGrounder: Bridging 2D and 3D with Panoramic Scene Representations for VLM-based 3D Visual Grounding](https://arxiv.org/abs/2512.20907v1)

[v1 证据位置](https://arxiv.org/html/2512.20907v1#S3.SS4) §3.2/3.4、§4.1/4.4/4.5/T4–5。全景 RGB/range/语义与已知外参让 2D VLM 框 lift 并多视图过滤；ScanRefer/Nr3D 的针孔对照及语义/几何消融保留，非 oracle 的 41.3–51.0 对 61.0、oracle overall 67.5 不作同权限比较。视点数、投影畸变、range/遮挡和多级适配都付费，不能把较好 box 指标作一般无标定 3D 或控制证据。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Where Did This Sentence Come From? Tracing Provenance in LLM Reasoning Distillation](https://arxiv.org/abs/2512.20908v1)

[v1 证据位置](https://arxiv.org/html/2512.20908v1#S3.SS2) §3.2–3.3、§4.2、App.A.1。仅从蒸馏学生的实际轨迹切句，并在共同前缀下分别取 teacher/base/distilled 的概率支持；AIME24/GPQA-D 的多样本、选题 SFT 用多教师/小学生比较。Teacher-like 与 Boosted 只是依概率阈和分词的代理，后者收益方向可变；三模型前向/样本筛选付费，不证明知识唯一来源。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [RevFFN: Memory-Efficient Full-Parameter Fine-Tuning of Mixture-of-Experts LLMs with Reversible Blocks](https://arxiv.org/abs/2512.20920v1)

[v1 证据位置](https://arxiv.org/html/2512.20920v1#S3.SS1) §3.1/3.3、§4.1–4.2/4.4/T1–3。§3.1 Eq.(1) 的更新本身读取待恢复的 X1。原文写精确/双射，但实际只写一次 fixed-point，未证明隐式解唯一、迭代收敛或训练时误差可接受。T1–3 的 H800/Dolly 局部显存与最大可装 batch 可读，不能据此采用精确逆、等批吞吐或稳定恢复，见 §5。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Self-supervised Multiplex Consensus Mamba for General Image Fusion](https://arxiv.org/abs/2512.20921v1)

[v1 证据位置](https://arxiv.org/html/2512.20921v1#Sx2.SSx2) Methodology/Experiment/T1/T3。4 路跨模态扫描专家 + 频带对比约束，RTX3090、batch1；用 MSRS 红外可见消融比较卷积/窗口/自注意与融合，MI/VIF 等是不依赖参考真值的代理，专家路由及频域训练有额外成本；较好分数不是高频真实保留，更非医学结论。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Transductive Visual Programming: Evolving Tool Libraries from Experience for Spatial Reasoning](https://arxiv.org/abs/2512.20934v1)

[v1 证据位置](https://arxiv.org/html/2512.20934v1#S2.SS3) §2.3、§3.1–3.2/T1–2、App.B.2。由已解几何程序聚类提取可参数化工具，验证改写的簇内程序后再纳库。Omni3D-Bench 501 项上的 33.3 对 VADAR 29.9 含同集合积累；另 256 项 Spatial 切片不等任意环境。训练外库维护/工具执行与评委有成本；只核无副作用几何工作，不泛化任意自主工具。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Reasoning-Driven Amodal Completion: Collaborative Agents and Perceptual Evaluation](https://arxiv.org/abs/2512.20936v1)

[v1 证据位置](https://arxiv.org/html/2512.20936v1#S4) §III-D、IV、V-A/C/D/T6。遮挡补全先保可验证可见形状，再允许被遮挡部分有多个假设；与 Pix2Gestalt 等对照，人类和合成参照用于分别验证结构完整及一致性量尺。多 Agent、分割、假设、inpaint 与人工核验均耗费；合理补全非观察到的真实形体。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [ETP-R1: Evolving Topological Planning with Reinforcement Fine-tuning for Vision-Language Navigation in Continuous Environments](https://arxiv.org/abs/2512.20940v1)

[v1 证据位置](https://arxiv.org/html/2512.20940v1#S3.SS3) III-C、IV-A/C。图节点/waypoint 作动作口，Gemini 合成/统一图轨迹预训练，接在线 DAgger SFT 与 GRPO；R2R-CE Val Unseen 的图、数据和 RFT 消融保留。更大数据、reward/online rollout 同变，不推出纯 GRPO 效应；两模拟导航数据集，不推广真实延迟与安全。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [AirGS: Real-Time 4D Gaussian Streaming for Free-Viewpoint Video Experiences](https://arxiv.org/abs/2512.20943v1)

[v1 证据位置](https://arxiv.org/html/2512.20943v1#S3.SS3) III-C、IV-A/B/T1/Fig.8。不是 4D 生成或行动预测，采用的是表示传输：keyframe 属性交二维硬件 codec，逐帧接收区别于 keyframe 的稀疏差分，按带宽/重构共同选择。与 naive 3DGS 比码流 18.5→1.1 MB/frame、PSNR 低 1.65 dB，约 1.4 min/frame 训练另计。与 Ch23 已有 4DGS 状态表示相连，但这里只报一个具体传输接口及协议结果，不把快更新合并成环境因果或实际服务 SLO。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Neural Probe-Based Hallucination Detection for Large Language Models](https://arxiv.org/abs/2512.20949v1)

[v1 证据位置](https://arxiv.org/html/2512.20949v1#S4.SS2) §3.2、§4/T1。只读 frozen LM hidden state，用 MLP 对线性、perplexity/semantic entropy，LongFact/HealthBench/TriviaQA 的 AUC、低假阳约束下召回。层搜索和数据标签另计，并不能由局部 layer 最优解释所有模型或任务；拒答阈值、真实部署 false positive 与人工事实判断仍需独立取证，无临床采用。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Diving into 3D Parallelism with Heterogeneous Spot Instance GPUs: Design and Implications](https://arxiv.org/abs/2512.20953v1)

[v1 证据位置](https://arxiv.org/html/2512.20953v1#S3.SS1) §III-A、IV-B、V-A2/V-C。异构设备上跨组 PP/DP 不对称仍需组内 TP 的切分/通信约束；按层保存权重和 optimizer，再按新切分定位可用本地副本与云端差额。Fig.10 完整本地副本 4.38×、部分从云回取 1.49×，另一项是容量增加后的重分片，不作同故障合并。保存、副本、网络和重分片付费；不授任意抢占路径或精确 resume。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [One Tool Is Enough: Reinforcement Learning for Repository-Level LLM Agents](https://arxiv.org/abs/2512.20957v1)

[v1 证据位置](https://arxiv.org/html/2512.20957v1#S4.SS2) §3.2–3.3、4.1–4.2/T1–2、4.5/T3。单一 symbol 跳转取静态语义，模型和 RL 留在原有交互循环；SWE-bench Verified 及 Pro 的 Python 子集，用文件/函数 S-F1 和 IoU 同时报更高 recall 的反侧。固定 Agentless repair 后端且定位 14B/修复 32B 的额外 T3 是狭义下游结果，不由定位结果直接推出修复保证。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Generalization of Diffusion Models Arises with a Balanced Representation Space](https://arxiv.org/abs/2512.20963v1)

[v1 证据位置](https://arxiv.org/html/2512.20963v1#S3) §2.2、§3.1–3.3、Fig.5/7、§6。两层 ReLU 去噪自编码器、分离的 MoG、固定噪声和权衰减下，理论给特定局部极小解：稀疏/重复样本形成尖峰表示，覆盖充分、非退化且分离的簇产生由经验 Gram 主子空间刻画的低秩去噪器，同一模型可以混合；不等于完整估计各簇统计。Fig.5 用 MoG/CelebA 佐证，理论假设并不是现实扩散模型的普遍条件；表示采集、样本和阈值校准有成本，不把代理激活读数当隐私判定或参数量单一规律。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Deadline-Aware Online Scheduling for LLM Fine-Tuning with Spot Market Predictions](https://arxiv.org/abs/2512.20967v1)

[v1 证据位置](https://arxiv.org/html/2512.20967v1#S3.SS4) III-D、V-C、VI-A/B。预测版滚动计划与低重配置的无预测策略并存，通过归一化 utility 反馈选策略；regret 相对候选池，不是无条件准时。Vast.ai 轨迹模拟的 deadline 10 下 utility +54.8% 是相对 MSU，不是实跑费用；预测失准时保低重配分支。预测错、region availability 近似与带宽/切换费限制外推。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [DAO-Agent: Zero Knowledge-Verified Incentives for Decentralized Multi-Agent Coordination](https://arxiv.org/abs/2512.20973v1)

[v1 证据位置](https://arxiv.org/html/2512.20973v1#S5.SS2) §4.1、§5.1–5.3/T1。4–10 agent 的链上验证约 27k gas；链下仍运行各子集，STARK 阶段 21.22→425.60s，另有 Groth16 233.41/298.15s。可核分账只基于已提交输入，不校验真实贡献。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Distilling the Essence: Efficient Reasoning Distillation via Sequence Truncation](https://arxiv.org/abs/2512.21002v1)

[v1 证据位置](https://arxiv.org/html/2512.21002v1#S4.SS2) §3.2、§4.1–4.3/Fig.1/3/6。Qwen3 0.6–8B 学生，用有显式 CoT 标签的长序列做段选择；AIME24/25 答案-only 基线弱，部分早期 CoT 保大部效果。8B→4B 示范 68.2→36.6 GiB，50% 训练截断，不是部署时砍一半回答；教师预算、数据条件、译码至 32768 token 和不同截断阈保留。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Learning from Next-Frame Prediction: Autoregressive Video Modeling Encodes Effective Representations](https://arxiv.org/abs/2512.21004v1)

[v1 证据位置](https://arxiv.org/html/2512.21004v1#S3.SS2) §3.2–3.3、§4.1/4.4/T2–5。预测器只读固定历史 K/V 预测表示，流解码器另接像素或 VAE 目标；ViT-L/H/G、96 H100 的完整训练与 15k-step 消融不同。IN1K/SSv2 attentive probe 支持局部解耦，Cosmos VAE 目标不总好；多阶段生成/训练全计，不把分类 probe 当实际世界预测。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [GateBreaker: Gate-Guided Attacks on Mixture-of-Expert LLMs](https://arxiv.org/abs/2512.21008v1)

v1 §3.1 威胁面、§6.2 对照限制、§8 防护讨论。仅保在内部状态可访问且服务进程已失去完整性时，正常任务分数不能证明安全行为仍成立；对照是所测 MoE 家族原始与改动后行为，兄弟变体可变强可不明显，不推出普通远端用户拥有同权限。没有公开的通用防御实验；不读写或迁移操作、目标与复现配置。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [FluencyVE: Marrying Temporal-Aware Mamba with Bypass Attention for Video Editing](https://arxiv.org/abs/2512.21015v1)

[v1 证据位置](https://arxiv.org/html/2512.21015v1#S3.SS2) III-B/C、IV-A/C/D/TI–IV。在 SD v1-4 以 temporal-aware Mamba 代部分跨帧处理、低秩 bypass 改原空域 Attention；A800、32 帧、batch1、每输入 500 微调步、DDIM 50 步。LOVEU-TGVE 53 个视频短序列，文图跟从和帧一致性不总同向，原 TIV 比较与整个 pipeline 分开；不能从参数率称无损更快或无限时域。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Rethinking Supervised Fine-Tuning: Emphasizing Key Answer Tokens for Improved LLM Accuracy](https://arxiv.org/abs/2512.21017v1)

[v1 证据位置](https://arxiv.org/html/2512.21017v1#S2.SS2) §2.2、§3/4、§5.2–5.3/T2–5、§8。全响应有标记的 SFT 先学格式，再仅监督答案段；1.5–8B 范围内比较 Tag/Key/两阶段，答案准确与格式须分账：Tag 的效应双向，Key-only 格式反退，SmolLM3 两阶段平均准确率未胜 Key-only。额外续训步/时长使相同总预算归因不足；混合分 0.7 准确权重仅为论文选择，不外推注意力机理。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Enhancing diffusion models with Gaussianization preprocessing](https://arxiv.org/abs/2512.21020v1)

[v1 证据位置](https://arxiv.org/html/2512.21020v1#S3.SS1) §2.1–2.2、§3.1–3.3、§4。ICA 加边际 Gaussianization 再逆变换，减少狭窄网络面对目标分布的早期重建压力；受控 GMM、网络宽 16/32/64/128，对比重建阶段/对数似然。独立性近似、任务分布及预处理逆变换成本保留；未据此采用图像/LLM 通用净速。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Policy-Conditioned Policies for Multi-Agent Task Solving](https://arxiv.org/abs/2512.21024v1)

[v1 证据位置](https://arxiv.org/html/2512.21024v1#S3) §2–4。在可见他方策略的仿真游戏内以代码作 policy 表示，学习从对方 policy 到自身响应的映射；作者使用 o4-mini 和受控小环境。可读 policy 和可执行测试先付成本，固定伙伴不可见或真实环境不满足完备 tests 时不保证均衡；不迁移到开放对抗系统或构造攻击。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [T2AV-Compass: Towards Unified Evaluation for Text-to-Audio-Video Generation](https://arxiv.org/abs/2512.21094v1)

[v1 证据位置](https://arxiv.org/html/2512.21094v1#S3.SS3) §3.3、§4.1/4.2/T2–3。11 套音视频生成对照在视频/音频/同步客观指标与 MLLM-as-judge 的指令/现实感分开，组合 pipeline 在一项视频 realism 优于端到端但不支配各轴。模型评委不是人评；固定 500 prompt、任务分母、闭源配置差与额外 scorer 成本，不能把总分当真实同步或上线证明。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Semi-Supervised Learning for Large Language Models Safety and Content Moderation](https://arxiv.org/abs/2512.21107v1)

[v1 证据位置](https://arxiv.org/html/2512.21107v1#S5) v1 结果/T1 与限制。针对少标注分类，输入与响应审核分开；180M 小模型、200/2000 标签下，任务适配的半监督与全监督/通用增强对照。受测 WildGuard/响应审核部分提升，OAIMod 不总随更多标注而获益；同源伪标注不能验证跨域。额外伪标注与误报的成本留在证据，非任意防护保证，不使用绕过例。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [A Mechanistic Analysis of Transformers for Dynamical Systems](https://arxiv.org/abs/2512.21113v1)

[v1 证据位置](https://arxiv.org/html/2512.21113v1#S2.SS2) §2.2/2.4、§3–4、§5.1。固定单头单层、finite history，softmax 聚合在特定线性振荡问题限制可表达更新，部分可观测非线性示例依延迟嵌入重建。对照分析不是给多层 LLM 全部表示上界，不混线性/非线性、MLP 和 rollout；恢复须足够历史、估计与训练。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [ClarifyMT-Bench: Benchmarking and Improving Multi-Turn Clarification for Conversational Large Language Models](https://arxiv.org/abs/2512.21120v1)

[v1 证据位置](https://arxiv.org/html/2512.21120v1#S5) §3.2、§5–6/T3–6。任务为逐轮选择 ASK/ANSWER 的准确率和恰当问句，6,120 对话、六模拟 persona、十模型；ClarifyAgent 的平均改善含更高调用费，意图明确的人设有反退。persona/裁判与真实劝阻或需求分布不等价，不授总库上线。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [VisRes Bench: On Evaluating the Visual Reasoning Capabilities of VLMs](https://arxiv.org/abs/2512.21194v1)

[v1 证据位置](https://arxiv.org/html/2512.21194v1#S5.SS2) §3.1、§4.1、§5.2–5.3/T5/T7。三等级视觉评测、同图同选项 generic/guided、调整分辨率和文字条件，显示输入视觉和规则应用错误应分账。MAE patch 检索 16² 62.6% 到 48² 39.4%，不等同 VLM 的同任务结果；额外 token、提示和合成数据影响，不能从文本法胜出认定纯推理已解决。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Schrödinger's Navigator: Imagining an Ensemble of Futures for Zero-Shot Object Navigation](https://arxiv.org/abs/2512.21201v1)

[v1 证据位置](https://arxiv.org/html/2512.21201v1#S4.SS2) §3.2–3.3/§4.1–4.2/T1、§8.2/T3。从当前真实观察按三条候选轨迹预测 3D 观察并作为决策参考，真实 Go2 的 3 个场景各有限试验；HM3D 上 DTG 强但 ApexNav/CogNav SR 或 SPL 更高。点云注册、想象和联网感知都付费；生成未来不是真实感知或独立安全层，实机对照不外推所有地形。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Latent Implicit Visual Reasoning](https://arxiv.org/abs/2512.21218v1)

[v1 证据位置](https://arxiv.org/html/2512.21218v1#S3.SS2) §3.2、§4.2/4.4、§6。先用 attention bottleneck 迫使答案消费 latent 视觉 token，随后恢复原视觉路径共同输入；三底座约 3–4B，与同数据 direct SFT 及 zero-shot 对比。额外 token 和两阶段训练是代价，底座、任务和数据依赖，不用增分证明 latent 可解释或可以永久抛弃原视觉输入。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic](https://arxiv.org/abs/2512.21220v1)

[v1 证据位置](https://arxiv.org/html/2512.21220v1#S3.SS2) §3.2、§4.1、§5.1–5.3/5.5、[v1 PDF T1–3](https://arxiv.org/pdf/2512.21220v1#page=8)、§6–7。当前有害动作执行率应低，良性继续和安全长程执行应高，不能混用 ESR。T3 良性 89.00% 低于无守护 96.22% 与 AgentSpec 91.22%；仿真及少量实体例不证真实安全。 已有视觉 verifier/旁路监视只作证据筛选、可信执行层持提交权限且分别计漏检和良性误拒；本实验不改权限。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [SegMo: Segment-aligned Text to 3D Human Motion Generation](https://arxiv.org/abs/2512.21237v1)

[v1 证据位置](https://arxiv.org/html/2512.21237v1#S3.SS5) §3.5、§4.1/4.3/T3、v1 失败段 F。文本片段与运动片段共享空间，与整段对齐的生成/检索消费区分；HumanML3D 等受测人体数据，对读替换与整段条件。片长不足会丢末动作，细微修饰可能遗漏；训练与分段错误付费，不作文本动作严格保真。后出的会议版不替换该证据。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Assessing the Software Security Comprehension of Large Language Models](https://arxiv.org/abs/2512.21238v1)

[v1 证据位置](https://arxiv.org/html/2512.21238v1#S5) §§4.8/5/T12。五个模型的回忆/分析/设计任务用不同参照，最高“通过级”须前面各级都超过选定阈。GPT-4o-mini 随温度变化，从达到严格门槛到无合格层级；题型、教学样本与打分分母均有限。不把命名了风险当有效评审或授权生产代码，不录漏洞或任何复现。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [CoTDeceptor: Adversarial Code Obfuscation Against CoT-Enhanced LLM Code Agents](https://arxiv.org/abs/2512.21250v1)

v1 §5 评价与 §5.6 限制。只保代码审查 Agent 的推理叙述不等安全事实：作者测试静态工具、CoT 评估器及少量真实工具个案，条件变化后可漏报或错误确信；有限实验也报告可改善窄任务检测器，但不能取代独立可验证证据。检测条件/温度、语义漂移、额外模型预算及未覆盖语言保留；不向全部审查 Agent 外推，不采用任何规避方法、示例、代码或重现步骤。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [DreaMontage: Arbitrary Frame-Guided One-Shot Video Generation](https://arxiv.org/abs/2512.21252v1)

[v1 证据位置](https://arxiv.org/html/2512.21252v1#S3.SS4) §3.1/3.4、§4.1/4.3–4.4/T1。作者固定项目快照已在 24 日 BJT 成功上线并展示能力。本日 arXiv 技术稿才是本次证据：分段及 latent overlap、三阶段适配和所测消融；SR 单独计费，未将论文以后的页面补链再计事件。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [ACD: Direct Conditional Control for Video Diffusion Models via Attention Supervision](https://arxiv.org/abs/2512.21268v1)

[v1 证据位置](https://arxiv.org/html/2512.21268v1#S3.SS2) §3.2、§4.1–4.3/T1–2、§5。用内层 Attention 监督与去噪联合训练，将稀疏语义/深度条件传给视频 DiT；CogVideoX5B-I2V、49 帧 480×720、ControlNet 与 rank128 LoRA，20k 注释视频；Easy/Hard 与 15 人局部评价。室内静态和近似摆放为边界，长度与适配不齐、控制/预处理成本，不能采像素级保证或适应动态室外。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [GriDiT: Factorized Grid-Based Diffusion for Efficient Long Image Sequence Generation](https://arxiv.org/abs/2512.21276v1)

[v1 证据位置](https://arxiv.org/html/2512.21276v1#S3.SS1) §3.1/3.3、§4、§5。把时间一致性交给低分辨率网格联合生成，再逐帧生成式 SR，不把高分辨率各帧全部并行联合去噪。SkyTimelapse/Minecraft 边界内仍有细小运动、高帧率插值平滑和长序列补全反侧。低分辨率联合及后级 SR 都计费；不采 CT 应用与医学结论。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Model Merging via Multi-Teacher Knowledge Distillation](https://arxiv.org/abs/2512.21288v1)

[v1 证据位置](https://arxiv.org/html/2512.21288v1#S3.SS2) §3.1/3.2、§4.1–4.2/T1–3。异质任务下以 PAC-Bayes 问题解释系数、用多教师 KL 约束同口径校准数据上的学生；教师基误差不由系数消失。CLIP 多任务/GPT-2 GLUE 对照，k=1.6k 与 AdaMerging 16k 是各自配方，不同预算；教师前向、SAM、分布错配都计，不授任意任务或真实风险校准。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [AndroidLens: Long-latency Evaluation with Nested Sub-targets for Android GUI Agents](https://arxiv.org/abs/2512.21302v1)

[v1 证据位置](https://arxiv.org/html/2512.21302v1#S4.SS2) §4.1/4.2、§5.1/5.2/T2–3。静态多个等长路径和动态有序/可交换里程碑不同；GPT-4o-0806 按分段截图判进度，ATP 不是全成功：110 条动态任务中 Mobile-Agent-E 的成功率 12.73、ATP 50.47，二者分别计。真实 UI 重置、异常、判断成本各计；环境和 judge 仍依赖任务、可见状态，不适用所有 Agent。 已有多条合法轨迹、阶段 witness 与 terminal oracle 分责；保 AndroidLens 的 ATP 与环境评价为具体实现。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Does the Data Processing Inequality Reflect Practice? On the Utility of Low-Level Tasks](https://arxiv.org/abs/2512.21315v1)

[v1 证据位置](https://arxiv.org/html/2512.21315v1#S3.SS2) §3.1–3.3、§4.1–4.2、§5。二类 GMM + 指定有限样本分类器的有益变换与 Bayes/DPI 不冲突。Mini-ImageNet 的同噪声额外无标注数据和 encoder 训练要计费，raw ResNet50 对 embedding→MLP 改了分类器，不能把实验全归因给表示。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Fast SAM2 with Text-Driven Token Pruning](https://arxiv.org/abs/2512.21333v1)

[v1 证据位置](https://arxiv.org/html/2512.21333v1#S3.SS6) §3.6/3.7、§4.2/4.4、§5。在图像编码后、可变长度 memory 写入前选择语义/不确定 token；SAM2 对照与多个视频集，约 30% 保留在 UVO 对照有局部较优折衷。仅测首帧对象；另付五次 dropout、可选 ConvNeXt 和点击校验。速度/显存随保留率和可见信息变，不采真实时间普适或医学应用。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#11-第三批必要证据与其他-books-边界)。

### [Streaming Video Instruction Tuning](https://arxiv.org/abs/2512.21334v1)

[v1 证据位置](https://arxiv.org/html/2512.21334v1#S3.SS2) §3.2–3.3、§4.1、§5.3/5.5/T4、§7。训练按有时间边界的片段把输出监督拆为静默/等待/回答状态，不把完整视频提前给在线推断；标注制作可借看全局的老师，不能当部署时获得的证据。两个小模型对 plain CE 和固定权重改善，离线项、时间延迟、长上下文显存与训练标注成本各别考核；作者明确无专门长序列优化，不称无界实时。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [Optimizing Decoding Paths in Masked Diffusion Models by Quantifying Uncertainty](https://arxiv.org/abs/2512.21336v1)

[v1 证据位置](https://arxiv.org/html/2512.21336v1#S4.SS4) §3.2–3.3、§4.2–4.4/T1–2、附录 B.3/B.4。同五粒子等配置下有任务级反侧；T1 interval 128 的 E-SMC PPL 53.4 劣于 E-BoN 52.3。相同候选数/步数不是相同墙钟，不能用离线选择的收益预测在线重采样净增益。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#5-首批正文证据审阅)。

### [Beyond Memorization: A Multi-Modal Ordinal Regression Benchmark to Expose Popularity Bias in Vision-Language Models](https://arxiv.org/abs/2512.21337v1)

[v1 证据位置](https://arxiv.org/html/2512.21337v1#S5.SS2) §3.3、§5.2–5.4/T2–4。同一年份区间评分比较 page-view 人气切片，热门更准并共变地域、时期、翻新等；比较多类视觉模型与自训模型只支持局部 benchmark 结构。收集、网络热度代理和 metadata 构造均费，不能由相关性判定训练记忆或全球代表性。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

### [HiStream: Efficient High-Resolution Video Generation via Redundancy-Eliminated Streaming](https://arxiv.org/abs/2512.21338v1)

[v1 证据位置](https://arxiv.org/html/2512.21338v1#S4.SS2) §3.2–3.4、§4.1/4.2/T1–2。VBench 的局部预算、不同基线和首块反侧分别核；所报 76.2× 是特定 Wan 去噪。81 帧 1080p VAE 另 16.45s/A100 或 9.40s/H100，两者不是全链实时成绩。 [完整必要证据](../_sources/daily-20251226/REPAIR_20261121.md#9-第二批必要证据与第一批实际书稿)。

## 5. 缺口与下一步

**本窗终态保留项，不用于正面证据、Books 或无遗漏断言。** 各项仅按所列条件定点重开。
- 历史目录：OpenAI Research、Anthropic Research 主目录、Google Research publications、Qwen Blog、Hunyuan Research、MiMo Blog 缺当时可用的相交分页或条目公开原件，已检查的部分见 §2，不相互替代。需要可验证的官方历史列表、固定作者正文/发布及其本窗日期；只重开对应机构的缺段。
- [PHOTON 20687](https://arxiv.org/abs/2512.20687v1) 的合格 DOI 上界 25 日 02:12:58Z、下界 24 日 01:00Z，作者晚贴只链接同题论文，不能缩下界。[其他已识别的日期线索](../_sources/daily-20251226/REPAIR_20261121.md#8-第三批题摘与准入)包括 20626/20629/20630/20634–20636/20638/20650/20660–20662/20664/20666/20668/20674/20675/20688；仅有同类跨日区间，不取其中半段。须对应 ID 的官方日公告或能收紧两界的独立早期公开原件，才重开日期/准入。实际查询在下个正常批次前未见晚登记，仅为限定时间段的反侧。
- [NFD 21075](https://arxiv.org/abs/2512.21075v1)、[Reasoning Relay 20647](https://arxiv.org/abs/2512.20647v1)、[AgentMath 20745](https://arxiv.org/abs/2512.20745v1)有具名同题原稿；AgentMath 匿名稿 §2.4 和 T6–7 与本日拟采机制、实验重合。官方论坛要求验证，停止，不换路。须官方恢复核验对公众可见的提交/修订日和具体技术差额才能重开，不能从 arXiv 公告或搜索时戳判断全球首发。[同日停点](../_sources/daily-20251226/REPAIR_20261121.md#12-日级归并与具名保留)留有确切身份、已取得和缺失信息。
- [RevFFN 20920](https://arxiv.org/abs/2512.20920v1) 的单次固定点更新并不由声明推出精确回溯。需公开的可逆条件和实际误差/稳定性验收（或明确的作者勘误），再重开该命题；局部显存读数不能补足此条件。其余未披露或非必要制品不另立阅读队列；未做任何运行或复现。

**窗外和重复，不阻塞本窗。** 经延期与登记确认的 29 日批次材料及最早公告下界已经晚于窗口的身份按 [具名恢复](../_sources/daily-20251226/SCAN.md#2026-11-21-补查12-月-25-日北京时间的具名日期恢复)隔离，不创建或补写归属日。UltraShape 26 日推理制品及 Moonshot 24 日已审发布不计本窗；Nemotron 两份早已公开技术核心、C2LLM 早期 PMA、LookPlanGraph 早稿和 21309 的 2024 正文只记身份与差额理由。DreaMontage 早期站已展示能力，本窗只收首次有据的技术消融。原稿的“无候选”和 AdvGame 日期缺口已被本轮具名证据更新。

## 6. 复核

复核者：同日独立复核者 `01a1fdc4-5b15-7e43-bf47-04888934e29e`（非作者）。

结论：通过

[独立复核 R13](../_sources/daily-20251226/REPAIR_REVIEW_20261121.md#r13-实际六部分-day-复核)核查六部分实际稿：到期来源与停止边界、69 项归属和原分、必要证据和 Books 处置、五处实际写入及 Ch33 实际撤回、外部保留。终稿按复核收窄分类计数、明确 AdvGame 公告界和 SoFT 早稿边界，不改原小时窗或有效证据。原稿冻结、V3、引用与限定差异的终稿检查见[作者实际保存与核验](../_sources/daily-20251226/REPAIR_20261121.md#13-实际完成稿与作者核验)。
