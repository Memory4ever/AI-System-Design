# Daily Research — 2025-12-25

**规范：** V3
**窗口：** 2025-12-24T09:00:00+08:00 ～ 2025-12-25T09:00:00+08:00
**补充窗口：** 2025-12-24 ～ 2025-12-24
**窗口说明：** 2026-11-21 用户授权固定 132 份既有 Daily 增量补查；保留原小时窗、原候选日期/评分/链接与原 §4，仅按前一完整北京时间自然日增加材料。
**冻结候选日期：** [运行前原报告](../_sources/daily-20251225/baseline-before-supplement-20251225.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:52:45+08:00

## 1. 结论

原 Kimi CLI 0.68 家族与 Ch83 的协议分责、静态证据和写后复核不变。本轮新增 38 个确定在补充窗的家族：37 个 arXiv 事件及 1 个精确 release，共 39 个候选。新增中 37 个落到有边界的标准或深入审阅，1 个中心机制争议，保留原分、不采用。题摘、联合日期和正文证据分别计，不将宽目录计为候选。

本轮写入六处：局部通信完成、Agent 多数准入、VLA 帧间流水、动态草稿预算、流水并行光路反馈、检索编码器任务化裁剪；Kimi 原整合另计。5 项已由现有正文承载具体论点；其余正面候选只采用本文给出的局部证据。薄弱归因、外部日期保留和未披露的兼容/执行条件不为系统收益或安全保证；新增内容不能由原有整日通过代签。

## 2. 来源覆盖

原始固定目录邻接、查询与停止点见[DISCOVERY.md](../_sources/daily-20251225/DISCOVERY.md)，准入过程见[ADMISSION.md](../_sources/daily-20251225/ADMISSION.md)。隔离不是Coverage通过。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)当前2026，直接403；官方限定12/24及December2025补检 | 受阻 | 原始历史日切片不可得，已隔离；搜索不证明零 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)前十项2026/See More同列表；另[Alignment Blog](https://alignment.anthropic.com/)December六项到November，原文12/19→12/08邻接 | 受阻 | Alignment切片已恢复；主Research历史分页仍隔离，不互相替代 |
| SRC-GOOGLE-AI | [DeepMind历史Blog page4](https://deepmind.google/blog/page/4/)24项Feb26至Nov25，最新December原文12/23年度回顾；[Google Research](https://research.google/pubs/)2025筛选676项仅年粒度 | 受阻 | Blog本窗邻接已恢复，不当无命中搜索；publications日粒度仍隔离 |
| SRC-META-AI | [Publications page3](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=3)12/26→12/18→12/16，page4较早段；Blog page2 12/18/12/16 | 已检查 | 到达本窗邻接；12/26记录时区未给，留真实归属恢复；不作全站零保证 |
| SRC-QWEN | 迁移提示、[Blog](https://qwen.ai/blog)动态空、公开component有限恢复、官方搜索及[2511官方卡](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)核心段 | 受阻 | 2511贡献前关闭；其余本窗历史目录缺失已隔离 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)及[updates](https://api-docs.deepseek.com/updates)，相邻2026-04-24 V4 / 2025-12-01 V3.2 | 已检查 | 仅可见更新目录范围，不保证全部研究 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26条自2025-11-07至2024；官方org与CLI changelog0.69/0.68/0.67邻接及0.68完整release | 已检查 | 0.68静态证据与Books已核；不外推运行验证 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)公开列表page1/size1000/renderType0返回11/11，最早2026-02-03；浏览器有限失败、官方历史补检与issues线索 | 受阻 | 2025历史未保存，已隔离；用户问题不当新机制 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)2026-01-13 / 12-10 GLM-TTS / 12-09 ASR-Nano；[release](https://docs.z.ai/release-notes/new-released)12-22 GLM-4.7 | 已检查 | 两目录分别核查，不互相替代或保证全站零 |
| SRC-BYTEDANCE-SEED | [目录](https://seed.bytedance.com/en/public_papers)原 2025/type1 18 项至 next20；type2 Blog 18 项至 next20，12/24 Prover→12/18→12/16→12/02→11/27；补读 12/24 博客、12/19 作者讨论及早期报告 | 已检查 | Prover 博客日期与报告首次公开分开；未证 P2 口径不采用，不把 Blog 邻接声明成论文目录穷尽 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)第一页2026-01-08 / 12-23 / 12-09，第二页更早，共2页 | 已检查 | 排名负侧已关闭，不将其当机制或全站零证明 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) Paper邻接2026-01-08/2025-10-21；Blog15项、V2Flash定点与组件/官方搜索 | 受阻 | Paper段已核；Blog历史日期有限替代仍缺，已隔离 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimax.cn/blog)12/13项，2026-01-27或28 / 12-23 / 10-27；[Agent Markdown](https://agent.minimax.io/docs/techblog.md)仅2026-05-13 | 已检查 | 当前Agent目录不保证2025完整；M2.1外窗不冒称已审 |
| SRC-ARXIV | 原主题查询与 79 个精确日期线索：23 当日、48 窗外、8 跨日；补查 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的相关标题、术语同义组及 2512.19750–20690 邻接，CV 实际续第二页停于邻接切片；[原始字段与停止点](../_sources/daily-20251225/REPAIR_20261121.md#1-时间证据与有界来源) | 受阻 | 部分跨日或旧版本缺原公告；已证日期和正面候选不受影响，日界判断不代表全球首公开；§5 按身份隔离 |
| 表外：[ZDI MimicMotion](https://www.zerodayinitiative.com/advisories/ZDI-25-1032/) | 实际安全触发，GHSA全文→ZDI原披露→Tencent commit定点 | 已检查 | 原始12/01披露；12/24只是GHSA收录，不扩安全库 |
| SRC-OPENREVIEW | TMLR 同题 digest、早期 SpidR 文稿；ICLR 同身份 19879 的已取得字段、早期快照及后续访问验证 | 受阻 | 后续验证停止，不绕行；SpidR 另有期刊、发布双重反证，19879 旧正文公开日保留 |
| SRC-LLAMA-CPP | 定点读 b7525、b7531 release 及官方时间原字段 | 已检查 | b7525 为环境变量别名，b7531 已归 12/25 北京时间 |
| SRC-TENSORRT-LLM | 核具名 v1.2.0rc8 官方 tag，日期 2026-01-15 | 已检查 | 不拿单 PR 当本窗版本，不扩整库 |
| 表外：[vLLM-Kunlun](https://github.com/baidu/vLLM-Kunlun/releases/tag/v0.10.1.1) | 当期 release 核心与采样、平台、注册三个精确 tag 文件 | 已检查 | 静态路径与已披露限制；未实机验证、不采用营销倍数 |
| 表外：[StepFun](https://github.com/stepfun-ai/StepDeepResearch/blob/main/README.md) | 12/24 Step-DeepResearch 技术报 News 与精确 v1；NextStep-1.1 两正式权重卡及当日 News | 已检查 | 技术报告按 v1；制品日期不替 NextStep 数值稳定性和 RL 贡献的受控披露 |

未扫描周级来源。HF卡仅用于已发现事件必要证据，不扫描HF全站。宽列表只是身份线索，不变成全量关闭队列。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi CLI 0.68](https://github.com/MoonshotAI/kimi-cli/releases/tag/0.68) | 2025-12-24T20:40:22+08:00 | 配置来源与MCP连接执行者可分离，Shell仅能力条件下改在客户端执行；需核不同生命周期与授权owner；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MCP [Ch83协议比较的五类契约](../../../../books/part-07-agent/83-mcp.md#协议比较必须拆开五类契约) |
| [UCCL-EP: Portable Expert-Parallel Communication](https://arxiv.org/abs/2512.19849v1) | 2025-12-24 | 按消费域补局部顺序，核 AMD 跨节点训练边界；2 + 3 + 2 = 7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Demystifying LLM-as-a-Judge: Analytically Tractable Model for Inference-Time Scaling](https://arxiv.org/abs/2512.19905v1) | 2025-12-24 | judge 与正确性失配时，增加候选数可放大选择偏差；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：MODEL-SAMPLING [Ch20](../../../../books/part-02-model/20-sampling.md#选择目标与选择后分布) |
| [Reaching Agreement Among Reasoning LLM Agents](https://arxiv.org/abs/2512.20184v1) | 2025-12-24 | quorum 稳定后可终止部分成员；抢占须保可达多数；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MULTI-AGENT [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Asynchronous Fast-Slow Vision-Language-Action Policies for Whole-Body Robotic Manipulation](https://arxiv.org/abs/2512.20188v1) | 2025-12-24 | 快慢 VLA 将滞后帧采样纳入联合训练并消费新近 latent；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [ActionFlow: A Pipelined Action Acceleration for Vision Language Models on Edge](https://arxiv.org/abs/2512.20276v1) | 2025-12-24 | 同行为模型跨帧交叠 prefill/decode，输出节奏与动作年龄独立；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Fail Fast, Win Big: Rethinking the Drafting Strategy in Speculative Decoding via Diffusion LLMs](https://arxiv.org/abs/2512.20573v1) | 2025-12-24 | 用本轮草稿内部置信决定扩展还是交 target；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [vLLM-Kunlun v0.10.1.1](https://github.com/baidu/vLLM-Kunlun/releases/tag/v0.10.1.1) | 2025-12-24 | XPU 上模型、采样、graph 与 xgrammar 兼容性随路径变化；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：INFER-VLLM [Ch50](../../../../books/part-05-inference-system/50-vllm.md#从机制演进到系统设计) |
| [Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning](https://arxiv.org/abs/2512.19920v1) | 2025-12-24 | 训练显式拒答/置信与测试时风险选择分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务覆盖/奖励边界 |
| [Block-Recurrent Dynamics in Vision Transformers](https://arxiv.org/abs/2512.19941v1) | 2025-12-24 | 连续层按阶段改为少数可重复块并做 rollout 恢复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针与恢复训练条件有限 |
| [Scaling Reinforcement Learning for Content Moderation with Large Language Models](https://arxiv.org/abs/2512.20061v1) | 2025-12-24 | 拆训练标签量、SFT 底座、rollout 与选答影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：三项工作负载的对照 |
| [CBA: Communication-Bound-Aware Cross-Domain Resource Assignment for Pipeline-Parallel Distributed LLM Training in Dynamic Multi-DC Optical Networks](https://arxiv.org/abs/2512.20080v1) | 2025-12-24 | 用上一迭代实际暴露的通信空泡反馈调整光路频隙；2 + 2 + 1 = 5 | 深入完成 | 整合：TRAIN-PIPELINE-PARALLEL [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#跨地域-pipeline-需要同时调度路径优先级与成本) |
| [Detecting Non-Optimal Decisions of Embodied Agents via Diversity-Guided Metamorphic Testing](https://arxiv.org/abs/2512.20083v1) | 2025-12-24 | 用保持任务的不变量找仿真规划的次优反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟器规则与代价边界 |
| [Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents](https://arxiv.org/abs/2512.20092v1) | 2025-12-24 | 分开会话日期与话语证据的时间一致性奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据和时间偏好反例 |
| [ABBEL: LLM Agents Acting through Belief Bottlenecks Expressed in Language](https://arxiv.org/abs/2512.20111v1) | 2025-12-24 | 行动只消费显式 belief，新观测更新它，测瓶颈残差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：六环境的容量/能力对照 |
| [AXIOM: Benchmarking LLM-as-a-Judge for Code via Rule-Based Perturbation and Multisource Quality Calibration](https://arxiv.org/abs/2512.20159v1) | 2025-12-24 | 以分层改动与人审/工具信号校准代码 judge；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限评价协议，不授代码验真 |
| [Learning to Reason in LLMs by Expectation Maximization](https://arxiv.org/abs/2512.20169v1) | 2025-12-24 | 用已知训练答案回采潜在解释以区别正答后筛选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练方案的局部反证 |
| [Predictive-LoRA: A Proactive and Fragmentation-Aware Serverless Inference System for LLMs](https://arxiv.org/abs/2512.20210v1) | 2025-12-24 | 用短期预测做 LoRA 预取，异秩驻留另由页表处理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：负载模型和基线限制 |
| [MemR³: Memory Retrieval via Reflective Reasoning for LLM Agents](https://arxiv.org/abs/2512.20237v1) | 2025-12-24 | 证据需求状态控制取证、反思和停止；独立纠正评测标签映射；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：AGENT-MEMORY [Ch77](../../../../books/part-07-agent/77-memory.md) |
| [CRAFT: Continuous Reasoning and Agentic Feedback Tuning for Multimodal Text-to-Image Generation](https://arxiv.org/abs/2512.20362v1) | 2025-12-24 | 沿依赖检查局部改写失败视觉条件，不盲目重写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖图、critic 与重采成本 |
| [Laser: Governing Long-Horizon Agentic Search via Structured Protocol and Context Register](https://arxiv.org/abs/2512.20458v1) | 2025-12-24 | 解析化搜索协议、压缩 register 与回访分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多跳 QA 沙盒对照 |
| [Making Large Language Models Efficient Dense Retrievers](https://arxiv.org/abs/2512.20612v1) | 2025-12-24 | 按检索任务区别 Attention/MLP 裁剪和适配时机；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-RAG [Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) |
| [Widget2Code: From Visual Widgets to UI Code via Multimodal LLMs](https://arxiv.org/abs/2512.19918v1) | 2025-12-24 | 用约束 WidgetDSL 将视觉对应、资产和多后端编译串联；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定组件语言与渲染比较 |
| [Schoenfeld's Anatomy of Mathematical Reasoning by Language Models](https://arxiv.org/abs/2512.19995v1) | 2025-12-24 | 用解题 episode 检查压缩训练优先丢失的推理功能；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注诊断，不作因果归因 |
| [Bring My Cup! Personalizing Vision-Language-Action Models with Visual Attentive Prompting](https://arxiv.org/abs/2512.20014v1) | 2025-12-24 | 冻结执行策略上接入当前指明的目标实例身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：像素标识与抓取执行分验 |
| [HEART-VIT: Hessian-Guided Efficient Dynamic Attention and Token Pruning in Vision Transformer](https://arxiv.org/abs/2512.20120v1) | 2025-12-24 | 共享曲率测度排序 token/head 两种裁剪粒度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分类配置与校准预算 |
| [M³KG-RAG: Multi-hop Multimodal Knowledge Graph-enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2512.20136v1) | 2025-12-24 | 按模态召回，再按可答性筛选多跳图证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者构建语料与有限消融 |
| [Mixture-of-Experts with Gradient Conflict-Driven Subspace Topology Pruning for Emergent Modularity](https://arxiv.org/abs/2512.20291v1) | 2025-12-24 | 在共享子空间 MoE 上检查去任务 ID 后的路由退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型图像路由对照 |
| [TAVID: Text-Driven Audio-Visual Interactive Dialogue Generation](https://arxiv.org/abs/2512.20296v1) | 2025-12-24 | 用共享韵律时轴和两类 mapper 给双方音画生成提供不同条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定离线生成任务 |
| [Step-DeepResearch Technical Report](https://arxiv.org/abs/2512.20491v1) | 2025-12-24 | 把异质长程研究反馈拆成原子能力训练和可分项报告判定；2 + 2 + 3 = 7 | 深入完成 | 仅报告：研究域训练配方与分组验收 |
| [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557v1) | 2025-12-24 | 用问题条件筛选三维表示而非全量注入视频 VLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：动态空间/一般视频预算反侧 |
| [FlashVLM: Text-Guided Visual Token Selection for Large Multimodal Models](https://arxiv.org/abs/2512.20561v1) | 2025-12-24 | 视觉 token 用文本相关性与多样性分开保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定视觉负载的选择方式 |
| [Can LLMs Predict Their Own Failures? Self-Awareness via Internal Circuits](https://arxiv.org/abs/2512.20578v1) | 2025-12-24 | 用带终局监督的内部信号探查中途正确性预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理分数不直接许可早停 |
| [MoE-DiffuSeq: Enhancing Long-Document Diffusion Models with Sparse Attention and Mixture of Experts](https://arxiv.org/abs/2512.20604v1) | 2025-12-24 | 拟改变文本扩散的不确定状态；中心式与消融未支持；2 + 2 + 2 = 6 | 争议 | 暂缓：软吸收状态定义与匹配对照缺失 |
| [Repurposing Video Diffusion Transformers for Robust Point Tracking](https://arxiv.org/abs/2512.20606v1) | 2025-12-24 | 分别测预训 DiT、LoRA、ResNet 在点追踪的误差贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：点追踪表示证据 |
| [Active Intelligence in Video Avatars via Closed-loop World Modeling](https://arxiv.org/abs/2512.20615v1) | 2025-12-24 | 以生成后真实可见输出纠正虚拟环境内部状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成环境闭环与费用边界 |
| [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617v1) | 2025-12-24 | 拆低阶感知与多步空间任务，测推理长度反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：空间评价分组证据 |
| [LongVideoAgent: Multi-Agent Reasoning with Long Videos](https://arxiv.org/abs/2512.20618v1) | 2025-12-24 | 把时间定位、内容感知和有步数限的证据决策分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：字幕可用下的角色与预算效应 |
| [SemanticGen: Video Generation in Semantic Space](https://arxiv.org/abs/2512.20619v1) | 2025-12-24 | 全局先建低速语义状态，再用局部 VAE 流补细节；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从单尺度预测到-abstraction--timescale-hierarchy) |

公开时间来自官方API published_at=2025-12-24T12:40:22Z，不采用created_at。首批局部校准不是本日整体验收。

上句仅指冻结候选 Kimi CLI。新增 arXiv 记录按适用的 2025 时段公告下界与同 DOI 的 arxiv.content/findable 登记上界组合；字段原精度复核于[补查 §2、§6–7](../_sources/daily-20251225/REPAIR_20261121.md#2-本轮实际核对的原始时间字段)。Kunlun 是官方精确 release 时间，不计作 arXiv 家族。

## 4. 证据与知识整合

### [Kimi CLI 0.68](https://github.com/MoonshotAI/kimi-cli/releases/tag/0.68)

精确证据、必要测试与局部Books草案见[KIMI_068.md](../_sources/daily-20251225/KIMI_068.md)。Tag为d5ae5b809d19086db2d823ca6f1997bd68c3db2d。acp/mcp.py转换http/sse/stdio配置，soul/toolset.py由CLI创建FastMCP client/list_tools；并非全部MCP连接/调用移到ACP客户端。真正client执行的是Terminal：local_kaos且terminal capability为真才替换Shell，保留name/schema；create_terminal前仍请求runtime.approval，关联session_id，wait/timeout kill/current_output/finally release。普通cancel后release不证明进程停止。OAuth无token为unauthorized，不进入pending队列；reset只清本地FileTokenStorage，不等于server撤权。

已重新实际对读唯一owner Ch83 Host/Client/Server、五类契约、共享adapter与授权段，及Ch78 effect接口和Ch82/84交接。现有正文具体覆盖协议/凭据/授权分离；局部差额是配置来源、MCP连接执行者、Terminal动作执行者三个维度不能混为client delegation。主线程已在Ch83五类契约的adapter分责之后融入两段：先说明单进程合并职责为何合理，再推导外部客户端改变责任边界，接回能力协商、授权和生命周期。没有新增产品功能清单或第二owner。独立复核者Mill重新请求固定commit源码、对读前后章节并完成写后检查，记录见[实际检查](../_sources/daily-20251225/ROOT_ADMISSION_REVIEW.md#非写入者-postkimi-cli-068--ch83)。公开静态代码不证明生产安全、通用终止或性能；未本地运行ACP/OAuth测试，相关tag测试只验证diff display转换。

Qwen官方卡Showcase第147～151行仅支持选定LoRA内置及产品演示；无新增合入算法、受控收益或新适用边界，贡献前关闭，root独立重读通过。ERNIE排名负侧同样通过局部校准，不给Books“已有覆盖”充数。

已实际读[2025原始官方假日公告](https://blog.arxiv.org/2025/11/21/temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays-2025/)并定点复用[日期恢复原始记录](../_sources/ARXIV_DATE_RECOVERY.md)：指定接收且接受段延期12/28 20EST=12/29 09BJT，归Daily12/30起点；12/31 20EST归January2。它不证明任何具体ID进入批次，不以Submitted补时刻。

以上为冻结原 §4，仅叙述原小时窗和原判断；归档例保留原文，不用于覆盖新增。以下新增材料只按补充自然日处置。[逐项证据与反侧](../_sources/daily-20251225/REPAIR_20261121.md#6-同一独核校准后首批作者证据)列版本、评价条件、费用与不适用边界。

### [UCCL-EP: Portable Expert-Parallel Communication](https://arxiv.org/abs/2512.19849v1)

§3.3、§5.3.2/5.4、Fig.7/14/17；10 月 preview 已有 GPU 控制请求与 CPU 代理，v1 的窄差额为可靠不保序传输上按专家计写/按通道有序推进；16 台 MI300X+Broadcom 训练的是 32 层 379B 变体，系统栈与基线不同。Ch36 只纳入局部完成条件与代理费，不采用普遍倍率。

### [Demystifying LLM-as-a-Judge: Analytically Tractable Model for Inference-Time Scaling](https://arxiv.org/abs/2512.19905v1)

§3.4/§4，Fig.4/7/8；理论依线性贝叶斯模型和高温近似，GSM8K 的 Llama-3-8B 与 Mistral judge 仅复现定性反转。Ch20 已分开候选覆盖与代理误差尾，要求用独立真值验选后分布。

### [Reaching Agreement Among Reasoning LLM Agents](https://arxiv.org/abs/2512.20184v1)

§4.2/6.2/7.2；跨轮 quorum 与资源准入共同约束抢占。协议条件下的收敛不签答案正确；8×H100 的尾延迟对照有轮限差，部分任务准确率反退。Ch82 只采同组调度与准入。

### [Asynchronous Fast-Slow Vision-Language-Action Policies for Whole-Body Robotic Manipulation](https://arxiv.org/abs/2512.20188v1)

§3.3–3.4/Table1–5；慢 latent 配当前视觉/状态和原指令，训练采 0–25 帧差。4090 上实现不同、单 kiosk 反例保留。Ch26 Fast-Slow VLA 已要求训练覆盖部署陈旧分布、episode/指令身份和快状态责任。

### [ActionFlow: A Pipelined Action Acceleration for Vision Language Models on Edge](https://arxiv.org/abs/2512.20276v1)

§3–4/Alg.1–2；每帧仍串行，最早入流水者走完才输出，KV 环有搬运。Orin/5090 稳态 FPS 不等端到端观测年龄；时延栏单位矛盾不采用，LIBERO 同 5090 object 项下降。

### [Fail Fast, Win Big: Rethinking the Drafting Strategy in Speculative Decoding via Diffusion LLMs](https://arxiv.org/abs/2512.20573v1)

§4.1–4.2/Alg.1/Appendix E；低置信停止扩展不丢当前段，也不提前知道 target 接受率；旧轮反馈反例、有限双 A6000 greedy 与基线开销需保留。Ch48 只纳入前视代理与净成本分工。

### [vLLM-Kunlun v0.10.1.1](https://github.com/baidu/vLLM-Kunlun/releases/tag/v0.10.1.1)

release 和精确 tag 三入口实读；无 k/p 直走 random_sample，有 k/p 且 per-request generators 非空才走 forward_native；DP+DeepEP HT+graph 特定分支走 eager，xgrammar 算子缺失。Ch50 已要求分层验证与明确 fallback；未实机运行。

### [Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning](https://arxiv.org/abs/2512.19920v1)

§3.1–3.3、§4.1/4.2.1/4.4；同风险覆盖比较，不把低事实性变成高准确；AIME 与 SimpleQA、PPO 与 GRPO 变体、AUC 与 gain 分口径。

### [Block-Recurrent Dynamics in Vision Transformers](https://arxiv.org/abs/2512.19941v1)

§2–3、§5；同 FLOP 下少权重保持多数 DINOv2 探针分；一步 teacher forcing 不足，稠密下游另判，不称原 ViT 被精确改写。

### [Scaling Reinforcement Learning for Content Moderation with Large Language Models](https://arxiv.org/abs/2512.20061v1)

§2.2、§4.1/4.3/4.4；少量高质量 RL 标注的局部收益不是总计算优势；Task2 pass@N 与 maj@N 相异，规则质量与生成长度是共同因素。

### [CBA: Communication-Bound-Aware Cross-Domain Resource Assignment for Pipeline-Parallel Distributed LLM Training in Dynamic Multi-DC Optical Networks](https://arxiv.org/abs/2512.20080v1)

PDF §2.1–2.2/§3；按上一轮依赖下真正推迟计算的传输加频隙，已阻塞时退配。NSFNET 与 GPipe/1F1B 模拟，原文空泡比例不一致不采用。Ch38 新增对反馈信号及可控光路的选型边界。

### [Detecting Non-Optimal Decisions of Embodied Agents via Diversity-Guided Metamorphic Testing](https://arxiv.org/abs/2512.20083v1)

III-B、IV-A、V-A/V-B1；跑成功和代价不退化分开；AI2-THOR 步数、人造扰动条件与 ground-truth detector 约束评价，未找反例不能证明最优。

### [Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents](https://arxiv.org/abs/2512.20092v1)

§3.2/3.3/4.4 Table2；移除 session 接近奖励对难易两组方向相反；合成时间标签和粗筛漏召不可被末端生成修复。

### [ABBEL: LLM Agents Acting through Belief Bottlenecks Expressed in Language](https://arxiv.org/abs/2512.20111v1)

§2、§4.3、§5；强模型若干任务近全历史、较弱模型多域反退；峰值输入序列不是总成本或真 belief。

### [AXIOM: Benchmarking LLM-as-a-Judge for Code via Rule-Based Perturbation and Multisource Quality Calibration](https://arxiv.org/abs/2512.20159v1)

§3.1/3.3.2、§5.1/5.3/6.2；同一 Gemini 反复在同输入上 Eq% 不是准确率；不同 rubrics 的 80.6/38.3 不能当单因果。

### [Learning to Reason in LLMs by Expectation Maximization](https://arxiv.org/abs/2512.20169v1)

§2–3、§4.1/4.2；PPS 比 STaR/拒绝采样更优但并非真实后验，无推理时见答案；选择题正确不验过程。

### [Predictive-LoRA: A Proactive and Fragmentation-Aware Serverless Inference System for LLMs](https://arxiv.org/abs/2512.20210v1)

§III-B/C、§V-A/F/G；A100 server 多数单卡，映射 Azure 热度/ShareGPT 长度，非真实 LoRA 热度；错误预取消耗带宽和容量，不能把既有分页当本版发明。

### [MemR³: Memory Retrieval via Reflective Reasoning for LLM Agents](https://arxiv.org/abs/2512.20237v1)

§3.3/3.5/4.4、B.4/C.3；空缺控制补检，已见去重，额外反思/检索付费；固定 retriever 下的消融非输入配额全匹配。Ch77 已写共享 visited/evidence、按未满足子目标排序及 claim–evidence 独立验证；LoCoMo 映射只用于本报告。

### [CRAFT: Continuous Reasoning and Agentic Feedback Tuning for Multimodal Text-to-Image Generation](https://arxiv.org/abs/2512.20362v1)

§3、§6.4、§8.3/8.5、Eq.10/Table4；同 FLUX 底座第二次生成不免费，$0.0024 不是全费用；模糊提示或 OCR 不能靠同一 critic 保真。

### [Laser: Governing Long-Horizon Agentic Search via Structured Protocol and Context Register](https://arxiv.org/abs/2512.20458v1)

§3–4、Fig.3/5；规划、执行、revisit 状态可分，压缩仍可能丢证据；prefix tokens 不能替生产缓存实测或外部 effect 验收。

### [Making Large Language Models Efficient Dense Retrievers](https://arxiv.org/abs/2512.20612v1)

§4.2/4.3、§5.1/6.2；直接删 Attention 反退；同先剪后训设置的 BEIR 平均 nDCG@10 是 55.3（MLP）、53.7（Attention）、原 56.1。Ch76 采用按任务分部位与时机的重验，query 1.97× 不等建库链提速。

### [Widget2Code: From Visual Widgets to UI Code via Multimodal LLMs](https://arxiv.org/abs/2512.19918v1)

§4.1–4.3/§5；可编译和可渲染只说明接口可消费，不保证所有 UI 行为、可访问性或组件库之外泛化。

### [Schoenfeld's Anatomy of Mathematical Reasoning by Language Models](https://arxiv.org/abs/2512.19995v1)

§2.3/2.4/4.2；100 条 Omni-MATH，Verify/Analyze 被部分方法更明显缩减；可观察轨迹不同于完整内部计算，也不是缩短的因果效果。

### [Bring My Cup! Personalizing Vision-Language-Action Models with Visual Attentive Prompting](https://arxiv.org/abs/2512.20014v1)

§3.2–3.3/§5；逐视角检测、reference embedding 投票、分割和跟踪形成罩染并同步改写指令，不是三维投影。特定 π0.5 适配的指点和抓放试验中，正确选择仍会抓取失败；冻结策略不消除前处理成本。

### [HEART-VIT: Hessian-Guided Efficient Dynamic Attention and Token Pruning in Vision Transformer](https://arxiv.org/abs/2512.20120v1)

§3.3/3.4、§4.4；Orin 分类有收益，曲率估计与微调付费；不能跨模型或精度外推。

### [M³KG-RAG: Multi-hop Multimodal Knowledge Graph-enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2512.20136v1)

§3.2、§4 Table4；图构建与门控各有作用；模型 judge 与偏好比较不作独立真值，也不把门控变成补召回。

### [Mixture-of-Experts with Gradient Conflict-Driven Subspace Topology Pruning for Emergent Modularity](https://arxiv.org/abs/2512.20291v1)

§3.6、§4.1/4.3；约32k等参容量、训练中有 ID/dropout/无 ID 不同，说明标签捷径风险，不能授 LLM 硬件或规模收益。

### [TAVID: Text-Driven Audio-Visual Interactive Dialogue Generation](https://arxiv.org/abs/2512.20296v1)

§3.1–3.3/§5.4；关韵律、换接线、删视觉条件分别测；joint 不在每个指标最优，预测声线不代表个人身份、在场对话或流延迟。

### [Step-DeepResearch Technical Report](https://arxiv.org/abs/2512.20491v1)

v1 §3–4、§6、§7.5；通用七域各 10 条（70 条）配对盲评，法务、财务各 20 个专家题是不同协议。该配方提供研究域局部证据；原子数据到阶段训练同时改可见输入与监督，不能据此选定固定阶段边界。Checklist 可奖事实堆叠而非综合深度；不改变 Ch31 的终局与单步信用、Ch66 的训练信号与独立验收分责，详见[owner 对读](../_sources/daily-20251225/REPAIR_20261121.md#10-第二批-books-与剩余处置)。

### [Learning to Reason in 4D: Dynamic Spatial Understanding for Vision Language Models](https://arxiv.org/abs/2512.20557v1)

§4、§5.3 Tables5–6；固定 20K 对照，增加 query 有空间任务收益也可损失一般视频项；几何 token 并非可验证世界模型。

### [FlashVLM: Text-Guided Visual Token Selection for Large Multimodal Models](https://arxiv.org/abs/2512.20561v1)

§3.1–3.2、§4.4–4.5；A100 b1 FP16 LLaVA-NeXT-7B 对照；高压缩比不等所有输入可丢细节，排序付费。

### [Can LLMs Predict Their Own Failures? Self-Awareness via Internal Circuits](https://arxiv.org/abs/2512.20578v1)

§3.5/4.1/4.4、Fig.2；数理和 TriviaQA 在事后约 40% 轨迹切片已接近峰值且 BSS 为正；这是事后诊断，不是可用的停止阈值或实测 token 省额，训练和取激活仍付费。

### [MoE-DiffuSeq: Enhancing Long-Document Diffusion Models with Sparse Attention and Mixture of Experts](https://arxiv.org/abs/2512.20604v1)

v1 Method/Table5 仅给普通高斯式，未闭明示状态转移，表中未单独消融软状态。拒绝将稀疏/MoE/步数捆绑效果归因该机制。

### [Repurposing Video Diffusion Transformers for Robust Point Tracking](https://arxiv.org/abs/2512.20606v1)

§4.1/4.3、§6.2/6.4；遮挡与细定位各有优劣，融合另外训练；能追踪不等自主动力学。

### [Active Intelligence in Video Avatars via Closed-loop World Modeling](https://arxiv.org/abs/2512.20615v1)

§3.2/§4–5；虚拟生成、按观察核验和重试分别计费，起始有部分真图不使 rollout 成为实物，也不证明环境动力学。

### [SpatialTree: How Spatial Abilities Branch Out in MLLMs](https://arxiv.org/abs/2512.20617v1)

§4.2/5.1/6；41 任务、约七成选择题；短/无推理有局部收益，不能拼统计口径或从榜单断整体空间能力。

### [LongVideoAgent: Multi-Agent Reasoning with Long Videos](https://arxiv.org/abs/2512.20618v1)

§3.1/4.3/4.5；扩大邻接片段提高作者对照时的定位与回答，GRPO、步数、窗口不互替；不能归因角色拆分一项。

### [SemanticGen: Video Generation in Semantic Space](https://arxiv.org/abs/2512.20619v1)

§3.2–3.4/4.3；同架构各 10K 的 Fig.9 与 Table3 压缩消融不同。Ch25 已保留低速抽象轨迹和条件下高速细节，以及慢层错误传递；v1 的受限生成结果不证物理一致性，两阶段费用分账。

## 5. 缺口与下一步

无未处理的普通可执行工作。以下终态保留项不用于正面证据、Books 或无遗漏断言。

- **仍缺当期原始目录**：OpenAI、Anthropic 主 Research、Google Research 日粒度、Qwen、Hunyuan、MiMo Blog，具体已取得的邻接与未恢复路径见 §2、[原记录](../_sources/daily-20251225/DISCOVERY.md)。只以当时期可验证的历史切片、原始 feed 或具名发布补回受影响行；按独立 Blog 已读覆盖的日期不重复查。
- **跨日与早稿**：[逐身份题摘、定点检查和所缺原件](../_sources/daily-20251225/REPAIR_20261121.md#仍跨日身份实际题摘与定点停处)：MPK 核心早有 6 月作者披露，HyDRA 同题机制已在旧会议正文，均不重复；MASS、PayPal 声明式工作流、PHOTON 等无当期原件收紧公告，VideoScaffold 原 release 未恢复、DiRL 当月更新缺当日证据。跨窗候选只随同身份官方公告、当期原作者正文或收紧的联合界重开。RetroPrompt 需当期出版/作者材料才能判断跨模态增量；IEEE 受验证限制，DOI created 不等公开。19879 旧同题正文的公开日仍缺当期可核对读记录，现有 odate 可预设且平台验证停止。
- **中心主张争议**：MoE-DiffuSeq v1 只在补充窗候选保留。需明确软吸收状态/反向转移和保持其他架构可比的对照才能重开，不用捆绑收益填补。
- **已缩小或关闭的实际反侧**：Seed Prover 1.5 博客为 12/24，公开报告中的核心机制与结果早于它。博客 P2 口径与 v1 Table3 不一致；无可验 Lean 制品及核验账据不采用。SpidR 早期报告已含代理分析，且正式软件先于本窗发布；NextStep 两份权重确实释出，但当日未给稳定性机制与匹配对照；2026-02-16 技术文不倒灌。Odysseus 核心评价边界已于 12/08 公开；v1 另有有限防守评价，不证明生产防护、正常效用或端到端安全，不复述可操作细节。其他排除及重开条目见[定点原件](../_sources/daily-20251225/REPAIR_20261121.md#3-早稿官方公告与实际触发)。

窗外不阻本窗：MixKVQ 19206、L4/CascadeInfer 19179 及三条原安全反侧的 arXiv 公告在 12/23 或更早；llama.cpp b7531、Nemotron 3 20856、RevFFN 20920 经实际字段归 12/25 BJT；Qwen 2511、MiniMax M2.1、GLM4.7 只交真实归属日定点。MimicMotion 原始披露在 12/01。Meta Safety Alignment 目录 12/26 且时区未给，保原归属线索，不迁入。

## 6. 复核

复核者：本日唯一独立复核者 `01a1fdbf-b4a4-7a41-86d4-aa239122367c`。
结论：通过

[本轮实际复核](../_sources/daily-20251225/REPAIR_REVIEW_20261121.md)核验本日六部分：有界来源和停止点，精确日期/早稿、全部候选的分批证据与处置、六处 Books 写后及现有五处论点。普通排除按原型、评价、领域应用和合集分层抽样，纠错、安全、版本与日期反控另定点核查，不声称逐项重读宽目录或附件。VAP、Step-DeepResearch 与 Gnosis 表述已据原件收窄；MoE-DiffuSeq 中心争议不采用。原 Kimi CLI 及其余有效旧层按[原实核记录](../_sources/daily-20251225/ROOT_ADMISSION_REVIEW.md)复用。当前 V3、本地引用及限定 diff/空白检查是机械结果，不代替语义复核。
