# Daily Research — 2025-01-21

**规范：** V3
**窗口：** 2025-01-20 ～ 2025-01-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:25:13+08:00

## 1. 结论

DeepSeek-R1 和 Kimi k1.5 的作者报告都在本窗公开。R1-Zero 表明，在可验证任务上无需先做推理 SFT 也能改进基础模型的答题表现；完整 R1 仍需要多阶段后训练来兼顾可读性和通用能力。Kimi k1.5 则处理了长推理训练的资源问题：按预算暂停长轨迹、在后续轮次续写能减少等待，但不让旧前缀变成当前策略采样的证据。

层级字节模型提供了第三条设计路线：主干按完整文本块推进，小解码器在块内逐字节输出。它既不同于固定子词表，也不是每个字节都走完整主干；这个区别已补入 Ch11。

官方日榜补证确认原四个跨日条目都在 1 月 20 日首次公告；原 16 个候选和归属不变。四项补充证据中，LeMo 表明长上下文微调时减少注意力连边与减少需保留的激活不是一回事：在子层实际跳过一部分 token 块才改变后一项，且仍须测质量；该区别补入 Ch30。VideoWorld 的受限对照支持把未来视觉变化与画面分开建模，但下游动作模型仍用标签。MCQ 和 GeoManip 分别留下答题协议改变置信度、感知或约束错误不能由轨迹求解补救的局部证据。

全窗 20 个独立候选均完成证据审阅（10 深入、10 标准），2 个整合、6 个已有覆盖。证据主要是作者实验或模拟，不是本项目复现；四项增量的日报独立复核仍待完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与本窗附近官方模型、Agent、系统日期查询；[Operator](https://openai.com/index/introducing-operator/)为 1/23，非本窗 | 受阻 | 当前入口非可枚举的旧日期档案；查询未见本窗入选 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及官方新闻按本窗近邻日期、能力／可靠性检索；[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)为 2/3 | 受阻 | 未找到可枚举 1/20 的历史目录；无核实到窗内候选 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/)和 [Google Research](https://research.google/pubs/)按模型／训练／推理／多模态定向查；Mind Evolution 目录仅链接同一 arXiv，日期冲突见发现记录 | 已检查 | 按用户要求不访问指定家族；不主张该家族覆盖 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)及 FAIR／AI Blog 的题域和日期线索，核已返回的本月官方候选标题 | 受阻 | 当前列表非历史日档，未核出当窗贡献 |
| SRC-QWEN | [旧博客第 4 页](https://qwenlm.github.io/page/4/)至[第 5 页](https://qwenlm.github.io/page/5/)，读 Jan 27 发布组与 Dec 25 下一旧页界；未见本窗发布 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方日期发布](https://api-docs.deepseek.com/zh-cn/news/news250120/)、当日 PDF 核对 | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/en/blog/)回看 1/20 卡片，核 [原始 Git 提交](https://github.com/MoonshotAI/Kimi-k1.5/commit/b6c2b5220d64521ef59292b0d56fb0ddb8078bb9) | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户要求整个来源不查 | 受阻 | 用户范围排除；不查询、重试或换入口，也不记为零命中 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)首屏、[官方发布档](https://docs.z.ai/release-notes/new-released)及具名历史恢复；[CogAgent 9B](https://github.com/zai-org/CogAgent)明确为 2024/12 发布 | 受阻 | 当前目录与发布档未恢复完整 2025/01 带日期旧页；无确认本窗项 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)日期限定搜索与 VideoWorld、PaSa、UI-TARS 具名原件；PaSa、VideoWorld 入选，UI-TARS 官方目录 1/21 | 已检查 | VideoWorld v1 以 arXiv 原榜归属，目录日期与 2 月开源稿不作为本窗工件证据 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)与官域本窗附近模型机制查询；[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)后期发布不是本日 | 受阻 | 博客可见入口未提供 2025/01 逐日档，未核出本窗事件 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)与[官方公司公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)；首个 MiMo 开放推理模型于 2025/04 发布 | 不适用 | 不外推到当时所有小米 AI 研究 |
| SRC-MINIMAX | 官方中英文站在窗附近定向核 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 的版本说明，1/15 发布；未见当窗技术更改 | 已检查 | 历史域的站内结果非全站目录 |
| SRC-ARXIV | [五组主题查询与 DOI 归属](../_sources/daily-20250121/DISCOVERY.md)原有 85 个去重代理标题、14 项入选；[官方日榜](../_sources/daily-20250121/DISCOVERY.md#官方日榜补证四项)只补证原已发现的四项，合计 18 个 arXiv 候选 | 已检查 | 历史分类接口和代理发现的限制仍保留；未逐条筛总榜 269 项，不主张全覆盖 |
| SRC-OPENREVIEW | 定点核 [ICLR 2025 官方 Call for Papers](https://iclr.cc/Conferences/2025/CallForPapers) 的 Jan 22 决定日期 | 未触发 | 无当窗批次信号；不打开论坛或用户排除家族 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-R1/23807ced51627276434655dd9f27725354818974/DeepSeek_R1.pdf) | 2025-01-20 | 区分纯 outcome RL 可激发的探索与完整后训练对可读性及泛域的约束；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#从-deepseekmath-到-r1pure-rl-与-multi-stage-training-为什么同时成立) |
| [Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://raw.githubusercontent.com/MoonshotAI/Kimi-k1.5/b6c2b5220d64521ef59292b0d56fb0ddb8078bb9/Kimi_k1.5.pdf) | 2025-01-20 | 固定段预算、续写与旧段复用把长推理 rollout 从一次性采样变为有多轮生命周期的训练状态；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#partial-rollout减少-straggler也把-trajectory-变成持久状态) |
| [Hierarchical Autoregressive Transformers](https://arxiv.org/html/2501.10322v1) | 2025-01-20 | 大主干每步读连续文本块向量，小模型负责块内逐字节生成，改变固定词表与逐字节全局建模的取舍；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度) |
| [One-D-Piece: Image Tokenizer Meets Quality-Controllable Compression](https://arxiv.org/html/2501.10064v1) | 2025-01-20 | 训练时随机丢弃后缀，让同一有序码序列可按前缀调整重建预算；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#可截断前缀必须成为受训输入) |
| [Evolving Deeper LLM Thinking](https://arxiv.org/html/2501.09891v1) | 2025-01-20 | evaluator 提供约束反馈后，跨谱系重组及局部修订是独立于候选数的搜索算子；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#候选算子状态身份与选择器) |
| [Robotic World Model](https://arxiv.org/html/2501.10100v1) | 2025-01-20 | 区分历史递推与采样预测回灌，以自由多步损失和经过实际环境核验的策略比较检验 imagined rollout；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#planning怎样消费-imagined-rollout) |
| [HiMix: Reducing Computational Complexity in Large Vision-Language Models](https://arxiv.org/html/2501.10318v1) | 2025-01-20 | 不让全部视觉 token 再走语言 decoder 所有子层，按层配置视觉键值的读取范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限视觉且 OCR 等有反退，不改融合原则 |
| [OMoE: Diversifying Mixture of Low-Rank Adaptation by Orthogonal Finetuning](https://arxiv.org/html/2501.10062v1) | 2025-01-20 | 低秩专家分工不能用个数替代；显式约束子空间后，收益仍由路由与秩共同决定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测 PEFT 任务局部证据 |
| [Attention-guided Self-reflection for Zero-shot Hallucination Detection in Large Language Models](https://arxiv.org/html/2501.09997v1) | 2025-01-20 | 对高低注意力片段分别重答，区分保留证据和低相关上下文的同源一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型内部的筛查代理，不代替事实核验 |
| [EraseBench: Understanding The Ripple Effects of Concept Erasure Techniques](https://arxiv.org/html/2501.09833v1) | 2025-01-20 | 对目标抑制之外的近邻、组合概念和图像质量作独立验收，有实测反例；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体图像编辑版本的防御评价边界 |
| [PaSa: An LLM Agent for Comprehensive Academic Paper Search](https://arxiv.org/html/2501.10120v1) | 2025-01-20 | 把候选覆盖与最终相关性拆为两个模块，并测出取消引用图扩展的召回代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定索引、评审人口与搜索预算 |
| [Steering Large Language Models with Feature Guided Activation Additions](https://arxiv.org/html/2501.09929v1) | 2025-01-20 | 用稀疏特征合成干预方向并测强度、行为目标和通用能力的反向变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把受限内部控制当通用或安全控制 |
| [AIrchitect v2: Learning the Hardware Accelerator Design Space through Unified Representations](https://arxiv.org/html/2501.09954v1) | 2025-01-20 | 用分桶内有序距离和预测值建议硬件配置，模型级设计仍由共同成本函数复选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限设计空间和模拟器，不是硬件运行 |
| [Good things come in small packages: Should we adopt Lite-GPUs in AI infrastructure?](https://arxiv.org/html/2501.10187v1) | 2025-01-20 | 将轻量 GPU 的包装设想落到受 SLO 和网络约束的容量模拟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：设备、带宽、吞吐与制造成本均有模拟或估算假设 |
| [MultiPruner: Balanced Structure Removal in Foundation Models](https://arxiv.org/html/2501.09949v1) | 2025-01-20 | 同剪枝比下联合分配块深度和两类宽度，而不是只删除整层或子层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部非结构等价、评估不可外推 |
| [托管微调服务的安全边界（arXiv:2501.09798v1）](https://arxiv.org/abs/2501.09798v1) | 2025-01-20 | 闭权重不等于微调遥测不泄露敏感信号，平台需单独验收训练输出边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：防御侧事实和治理启示；不主张通用缓解有效 |
| [LeMo: Enabling LEss Token Involvement for MOre Context Fine-tuning](https://arxiv.org/html/2501.09767v1) | 2025-01-20 | 按层跳过 token 块的子层计算，减少参与反传的中间态，不只降低可训练状态或注意力连边数；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#为什么会节省训练显存) |
| [Multiple Choice Questions: Reasoning Makes Large Language Models (LLMs) More Self-Confident Even When They Are Wrong](https://arxiv.org/html/2501.09775v1) | 2025-01-20 | 在选择题上，改答题协议后正确率和错答的已选选项概率可以同时上升，不能直接沿用原置信阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：MMLU 协议反例，不提供通用校准器 |
| [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/html/2501.09781v1) | 2025-01-20 | 用多步视觉变化码补充逐帧目标；同规模对照检验紧凑变化目标是否比仅重建下一帧更适合受测闭合任务；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视频监督应优先保存-control-relevant-transition而不是平均重建外观) |
| [GeoManip: Geometric Constraints as General Interfaces for Robot Manipulation](https://arxiv.org/html/2501.09783v1) | 2025-01-20 | 把部件几何与阶段约束交给轨迹求解器，区分感知、约束生成和求解三处失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限感知和任务对照，不能替代 controller 的实测验收 |

## 4. 证据与知识整合

### [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-R1/23807ced51627276434655dd9f27725354818974/DeepSeek_R1.pdf)

§2.2.1–2.2.4、表 2 和图 2 对照同一 DeepSeek-V3-Base 系列的训练过程：R1-Zero 不以推理 SFT 开头，用答案正确性与格式规则给 GRPO rollout 打分。在 AIME 2024 上，作者报告训练期间单样本准确率由 15.6% 升至 71.0%（图 2 是每题采样 16 次计算平均正确率，用以估计 pass@1）；86.7% 是多数投票，不是同预算单回答。长度增长和自我修正实例是所测输出行为，不能证明推理的忠实性、独立复现、跨任务收益或端到端降本。

初版 §2.3.1–2.3.4 列出冷启动数据、推理 RL、拒绝采样与通用 SFT、再做兼顾有用和安全的 RL：训练配方不是从一个逐步消融推得，R1-Zero 的阅读困难及混语是不省略 SFT 的实际理由，不表示每项额外阶段的增量被单独辨识。§2.4、§4.1 对 Qwen2.5-32B-Base 直接 RL 与从更强 teacher 蒸馏的受限对照也不等于同总预算的普适替代关系。训练总成本未充分披露，开模型不等可复现训练系统。Ch33「从 DeepSeekMath 到 R1」已实际承载纯 RL / 多阶段并存、蒸馏的上限和对应反侧，本次不重复写入。

### [Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://raw.githubusercontent.com/MoonshotAI/Kimi-k1.5/b6c2b5220d64521ef59292b0d56fb0ddb8078bb9/Kimi_k1.5.pdf)

§2.6.1–2.6.2 和图 3b：同步迭代中，每轮对单条长轨迹给固定 token 预算，未完成的历史段存入 replay buffer，再从已保存的 prefix 续写；当前段由本轮策略生成，旧段可以省去重跑，且文中允许特定段不参与 loss。可复用的是已有 response tokens，不能把它换算成所有段都由当前策略生成。§2.3.2 的策略优化目标和 §2.6.2 的运行合同分开看；论文没有给出任意目标下的新旧段无偏、可无条件恢复或完整成本结论。

§3.3 的较小数学实验模型见到训练过程中准确率和响应长度同步变化、作者最终运行扩至 128k；这不是隔离 partial rollout 的等预算消融，也不能证明长度本身具有独立因果作用。部署关键条件包括原始 policy 身份、截断／终止语义、loss mask 和 staleness；成本没有同预算端到端测量。Ch33「Partial Rollout」已有 segment lifecycle、失效时回退整条同步轨迹、严格 on-policy 边界，不需重复写。

### [Hierarchical Autoregressive Transformers](https://arxiv.org/html/2501.10322v1)

§2.1–2.3、图 1、式 2–5：按 Unicode 空白切 UTF-8 字节块，用块内双向编码器取一个连续向量给因果主干。主干给出下一块的条件，局部因果解码器逐字节输出到 `[W]`；结束后才重新编码并推进主干。监督仍是局部下一字节及边界，不是固定词表中的下一整词分类。§4.3 的 BPE 对照使用同英文原始字节、估算计算量接近的 1B／3B／7B 档位，多数普通任务相近；§4.4 的人工输入扰动性能退化较小，§4.5 图 5 则是 3B 档 English DCLM→German Occiglot，原英文 BPE 的德文分碎使单位文档估算成本变化。不能外推出其他分块人口、服务吞吐或 KV 的同比例节省，大主干少走位置也会增加局部串行解码。Ch11 已在「输出粒度改变的是预测问题，不只是长度」补入块级连续计算与局部字节提交的分工，保留固定子词基线，不复写动态 patch 路线。

### [One-D-Piece: Image Tokenizer Meets Quality-Controllable Compression](https://arxiv.org/html/2501.10064v1)

§3、§4.1、表 1–2 和图 4–5：在两阶段 codec 训练中，每 batch 采样保留长度并裁掉后缀，使同一个 1D 离散码序列的早位能独立供 decoder 使用。ImageNet-1K 的 rFID 随前缀加长而下降；小于完整码长时同 token 数的 TiTok 可能更好，较低 rFID 也不代表 PSNR 更高。附录 B.4 的做法仍先编码至最大长度才截断，不能为 encoder 本身少算；只能再测试 decoder 或下游是否省费。有限重建、语义消费者和 MaskGIT 结果不证明最佳预算已能自动选出，未把估算码长直接换成端到端码流或线上延迟。Ch23「可截断前缀必须成为受训输入」已覆盖末端遮蔽、是否可解码和预算选择的区分。

### [Evolving Deeper LLM Thinking](https://arxiv.org/html/2501.09891v1)

§3、图 2、§4 表 2 和 §5 的预算曲线：外部规则 evaluator 给完整计划的约束反馈，LLM 以多个父候选重组，再做 critique/refine；独立 Best-of-N 缺跨候选反馈，Sequential-Revision+ 则各自修订而不重组。Gemini 1.5 Flash 受限规则规划对照支持这组算子在作者设定下的优势，但表 2 的调用数、输入／输出 tokens、按历史费率估算的 API 成本并不全相同。标记 `+pro` 是只在 Flash 未解子集升档，不能当成全量同预算的 Pro 对照。可计算约束、能解析候选且能负担搜索是前提；没有证明开放世界规划、最优性或实时成本。Ch79 已分开候选改写算子、搜索状态与最终选择，另有父候选互补和完整 evaluator 校验的边界；本次不为跨岛实现名追加正文。

### [Robotic World Model](https://arxiv.org/html/2501.10100v1)

§III-B、图 1–2：内层 GRU 沿近期观测与动作更新状态，外层把采出的下一观测回灌继续预测；训练时用真实未来作目标，以对比只喂真值前缀的 teacher forcing。§IV 的架构、噪声与多步误差对照以及 §IV-E 图 9 分别验模型预测和策略效果，模拟器用作实测参照，不把模型估计 reward 当真值。ANYmal D 只是所测速度追踪与硬件迁移实例；作者使用仿真数据预训，较成熟高保真仿真上的 model-free RL 仍更强，物理安全或零真实校验未被证明。Ch25 已覆盖自由生成回灌、历史/梯度路径与 imagined/真实反馈分账，不复制特定 GRU 参数化。

### [HiMix: Reducing Computational Complexity in Large Vision-Language Models](https://arxiv.org/html/2501.10318v1)

§3、§4.1–4.3 表 2–5：视觉 features 不再跟着文字跑完各 decoder 子层，而在指定层以额外键值让文本查询读取；层间预算不必均匀。SigLIP、728 视觉 token／64 文本 token 的作者条件下，Llama3-1B uniform 与分层分别为 201、354 decoder GFLOPs，原 concat 为 2030；分层可恢复部分任务质量但不是更省的那支，TextVQA/MME 仍可退，增强配方带来额外数据。训练附录报告 A100；未以 decoder FLOPs 替代同质量、同 batch／并发的实测服务成本。

### [OMoE: Diversifying Mixture of Low-Rank Adaptation by Orthogonal Finetuning](https://arxiv.org/html/2501.10062v1)

§3 的 Gram-Schmidt 约束直接作用在低秩 expert 子空间，不等于路由负载均衡或改换训练目标。§4 表 1–2、图 3–4 的 LLaMA2-7B commonsense 单／多任务与可训练参数预算表明，两 expert 的受限配置足以产生差异；增加 expert 或把秩升至 32 在部分配置反退。实验没有证明每个 expert 学到了可识别的任务，也没有把约束、训练收敛与显存开销分离到足以指导生产。

### [Attention-guided Self-reflection for Zero-shot Hallucination Detection in Large Language Models](https://arxiv.org/html/2501.09997v1)

§5 的得分以原回答和不同注意力分段重答之间的一致性差作代理，§6 表 3–5 对照四模型及 Books/Movies/GCI。高注意力段贡献较多，删除低注意力侧的平均降幅较小，故不是两侧同等必要；四模型的提升也不是每一切片都出现。真实任务无法取得内部注意力、长文本分段破坏证据或原模型的偏差被反复复述时，不宜将其当作事实来源。该方法增加两次模型推理、注意力读取与相似性评估。

### [EraseBench: Understanding The Ripple Effects of Concept Erasure Techniques](https://arxiv.org/html/2501.09833v1)

§3–5、表 1–3、图 6 仅取防御评价：在同源扩散模型及作者所测技术上，目标抑制与未删除概念的生成质量不是同一指标。视觉近邻、组合／语义相关组在部分模型上损失明显；局部人评也见质量和伪影的退化。人评仅抽有限技术与子集，自动评价器各有擅长域，作者也不把某些质量评分用于艺术风格。此反侧要求独立检查“应保留的能力”，并不证明擦除在所有模型无效，也不提供规避或复现做法。

### [PaSa: An LLM Agent for Comprehensive Academic Paper Search](https://arxiv.org/html/2501.10120v1)

§3–4 区分扩展候选树的 Crawler 与做逐篇相关性判断的 Selector，后者也作训练奖励的一部分。§5 表 6 的 RealScholarQuery 中，同三层搜索限制下，PaSa-GPT-4o→PaSa-7B 的整体 recall 由 0.3075 到 0.6111、precision 由 0.4721 到 0.5146；摘要所列百分比不能替代表中绝对量，模型与训练不同也不能归因于 RL 一项。表 8 在同一框架去掉引用 Expand 后 precision 上升而 recall 降低，表 9 显示多做检索动作要付费。论文集覆盖、未标相关性、引用图深度和模型阅读开销都限制可迁移性；没有声称在开放检索生产系统达成同质量时延。

### [Steering Large Language Models with Feature Guided Activation Additions](https://arxiv.org/html/2501.09929v1)

§2–3、表 1 以 SAE 特征筛选合成 steering vector，并与 contrastive 方向、单特征和直接 SAE 路径对照；不同模型尺寸、任务的排名会交换。§4 图 2–3 的 Gemma-2-2B 显示强干预同时降低 OpenWebText 下的语言建模表现与 MMLU 子集能力；阈值由模型、层、方向尺度和评价器决定，不外推固定通用阈值，也不把 SAE 可命名特征当唯一因果电路或可靠防护接口。

### [AIrchitect v2: Learning the Hardware Accelerator Design Space through Unified Representations](https://arxiv.org/html/2501.09954v1)

§III 将每层可选资源配置写为同时表达有序 bucket 与区间内值的表示，并用同一预测器提名候选；同 layer 局部最优不能直接拼成全模型配置，仍须用 MAESTRO 对全层复算。§IV 以固定训练／测试分割的约 100K DNN workload、相同来源基线及对比学习与表示的消融支持局部找点收益；单 H100 是学习求解器的实验平台，不是作者设计的 accelerator 实物，LLM latency 是所选模型/仿真配置的估计。候选离散化、估计器和全模型选择的额外成本未推出实际服务收益。

### [Good things come in small packages: Should we adopt Lite-GPUs in AI infrastructure?](https://arxiv.org/html/2501.10187v1)

§3 表 1、图 3：在 Splitwise 模拟中搜索设备数与 batch，设备上限 H100 为 8、四分之一能力的 Lite 为 32。固定 1,500 输入 tokens、TTFT≤1s／TBT≤50ms，在三个 LLM 下比较满足约束的最高 tokens/s/SM，实际胜出配置不要求同总 SM。基础 Lite 和提高带宽／持续算力的反事实不等价，网络和设备参数决定可行性。没有实际 Lite 集群，没有真实并发流量、网络设备价格或总拥有成本证据，不把模拟称为生产采购基线。

### [MultiPruner: Balanced Structure Removal in Foundation Models](https://arxiv.org/html/2501.09949v1)

§2、§3 表 1–3、图 3–4：以少量 Alpaca 校准 PPL 依次选择最小残差子层、MLP channel 组和 attention head 组。在所测几个剪枝比和模型上，比只剪块的方案更能保持 WikiText2 PPL 与下游质量；进化搜索另有算费且 PPL 与下游准确率的排名可不一致。校准人口、预设剪枝比例和可能的恢复训练都纳入比较；不能从移除参数比或 PPL 推任意硬件加速、量化兼容或同质量。

### [托管微调服务的安全边界（arXiv:2501.09798v1）](https://arxiv.org/abs/2501.09798v1)

只核作者摘要、讨论的防御意义和限制：封闭权重并不是训练 API 输出的保密证明，微调诊断信息应独立于模型权重和数据权限作最小披露、访问审计与回归。作者也指出防护选项有合法使用成本；本次不采攻击流程、复现、绕过、成功率或厂商当前实现状态，不把建议当成经过端到端验证的缓解措施。

### [LeMo: Enabling LEss Token Involvement for MOre Context Fine-tuning](https://arxiv.org/html/2501.09767v1)

v1 §4.1–4.4、图 5／9／10：长上下文微调时，稀疏注意力即使少算连边，也可能让每个 token 都留下该层的中间态。LeMo 按层和输入对 token 块打分，用训练过的预测器避免在线生成完整注意力评分，再让选中块进入注意力计算；§4.2 将选择扩展到 MLP。注意力 kernel 不另复制完整重排张量，只选取参与计算的位置，在原序列位置加回分支输出。未选块在该分支不参与对应注意力计算，仍有残差传递、可参与后续层并保留逐位置监督接口；不是全局删除 token、无损保留原梯度或淘汰服务 KV。最后 loss 按段算梯度是另一个瞬时峰值优化，不是删除目标 token。

§6.1–6.3 图 12–15、表 6–7：OPT／Llama 的显存对照在单 A800 上，主要比较 forward 后显存；常规试验不开重算或 offload。4K 的 A800／A40 BF16/FP32 混合精度每步时长与更长序列开启重算时的最高加速不是同条件。LongLoRA 只作有不同稀疏轴的参照；PPL 小幅上升、LongBench 若干任务反退，预测器、选择、非连续访存及额外准备也要付费。未核代码、未复现，不由选中比例外推任意负载的训练墙钟、显存或服务吞吐。Ch30「为什么会节省训练显存」新增的仅是参数冻结、注意力连边稀疏与子层 token 参与稀疏的区分，以及保持原序列监督和误删时回退完整分支的边界。

### [Multiple Choice Questions: Reasoning Makes Large Language Models (LLMs) More Self-Confident Even When They Are Wrong](https://arxiv.org/html/2501.09775v1)

v1 §2.1–2.3、§3 图 1–6／8：用 7 个模型在 MMLU 57 类题上比较直接给选项与先解释再给选项，解析最终选项及模型给该选项的概率，不是口头自报。作者的正确率与选项概率分开报告；按正确／错误分组，后一协议的平均选项概率都更高，且错答增幅更明显。图 8 另看两协议均答错的题等子集，不把现象只解释成正答比例上升。两种提示及示例答案、生成前缀和 token 开销不同；不能证实是内部推理造成漂移，也不能从分组均值读出校准误差或具体运营阈值。工程上应按协议和人口在独立正确标签上校准，而不是沿用旧阈值。Ch66 已区分排序、概率校准和放行，本项只提供受限 MCQ 协议证据。

### [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/html/2501.09781v1)

v1 §3.1–3.2、图 3：训练期用后续真实帧和当前帧构造多个时间跨度的离散变化码；解码器以当前视觉特征与变化码重建未来。AR 主干则从可见历史预测变化码和下一帧，将帧外观与未来变化作为不同的目标。执行侧另有逆动力学模型，把预测映射为动作；它独立使用少量动作标签，机器人视频还带任务指令条件。不能把 video-only 的生成器训练信号改写成无动作标签的闭环控制。

§5.1–5.6 表 2–5：50M 档的表 5 中，Video-GoBench 的 best-action accuracy 从仅帧的 44.3% 到仅变化码的 78.6% 再到二者合用的 80.9%；CALVIN 的受测切片方向相近，但仅变化码分支另训了只读变化码的动作映射，不是固定消费者的单变量消融。表 2 有标签参照仍较强，额外轨迹版本并非同数据预算；RLBench 是与 CALVIN 联合训练，不是零样本跨环境。更大码本反退，过长 Go horizon 不收敛；这些只支持作者的游戏和仿真任务，不认证一般推理、因果动作、现实控制或服务成本。Ch25 对照的是正文已解释的两点：把视觉监督从平均重建外观移向控制相关变化，同时保留外观/真实观测消费者；后续 VideoWorld2 的章节论证也已分开 future code、外观支路和带标签的动作头，因此不为 v1 重写这条机制。

### [GeoManip: Geometric Constraints as General Interfaces for Robot Manipulation](https://arxiv.org/html/2501.09783v1)

v1 §3.1–3.4、图 2、§4.1–4.3 表 1–3、§6：用部件识别和阶段几何关系把高层语言接到轨迹求解，区分终点与全路径约束；比只用关键点关系能表示更多几何信息，不需要新增动作模型训练，但仍依赖已预训练的 VLM、感知质量、约束构造及求解开销。Meta-World 只评平移，部分小物体用了真值 mask，且取三视角中最好结果；OmniGibson 对 ReKep 每任务仅 5 次，不能将系统差异全归某个约束表示。实机每任务 10 次，OpenVLA 对照每任务 30 个示教样本，不是任意训练预算或实机安全对照。作者明确列出遮挡、点云质量、遗漏必要约束等失败：求解器只能检查或优化收到的条件，不能证明感知正确、任务意图已表达或执行安全。Ch26 已区分几何输入和真实控制验收；不新增实现步骤或实机复现说明。

## 5. 缺口与下一步

原日期保留项 `2501.09767/09775/09781/09783` 已由 [1/20 官方日榜](../_sources/daily-20250121/DISCOVERY.md#官方日榜补证四项)逐项解除；原 DOI 跨日区间仍作为恢复前记录，不改写为直接日榜证据。四项增量已独立验收，原 16 项不重跑。

本窗终态保留项：OpenAI、Anthropic、Meta、Z.ai、百度的精确历史目录未恢复，不用于正面证据、Books 或无遗漏断言。只有取得同一机构、本窗、主线相关的历史索引或具名原件时定点重开。用户排除的腾讯混元整源与指定家族不查询、不补入口、不计入覆盖或候选。

窗外线索：[UI-TARS](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 的 Seed 目录标 2025-01-21，arXiv v1 同日才提交；不能提前归入本窗，也不由本日报宣告它的最终首发日期。仅真实归属日定点核作者公开版本。

## 6. 复核

原范围验收（2026-12-02，仅原 16 项）：`/root` 独立复核通过（日报作者：`/root/jan21_author`；Ch11 写后复核：`/root/jan21_author`，非书稿写入者）。

独立核对 16 个入选家族的日期、精确原件、准入、采用范围和 Books 决定；抽检预筛中的机构窗外项（Operator、UI-TARS）、重复或日期误线索（Mind Evolution 目录、VideoWorld）及当时的四个日期终态保留项，未重读所有排除项。纠正了 R1 的分母、Kimi 续写前缀的策略归属、One-D-Piece 截短不节约编码计算及 Lite-GPU 的模拟边界。Ch11 写后由非写入者核对了 v1 式 2–5、实验边界和两侧衔接；未重跑论文实验。原轮机械校验、本日相对引用和空白检查通过；原范围通过不等于历史归档无遗漏。

复核者：`/root`（增量作者：`/root/jan21_date_recovery`）

结论：通过

增量复核只恢复四个具名材料：复查原日榜 New 项与确切 v1 日期，核对 LeMo 的 token 分支和保留监督、MCQ 的分协议错答置信、VideoWorld 的动作头标签区别、GeoManip 的受控感知/求解边界。Ch30 由未写书者按 v1 §4.2／§4.4、图 9、§6.1–6.3 核实真实改动、原意及衔接；未复现实验。未重扫整日榜，既有日期及 Ch11 写回原样保留。

增量机械校验：`python3 -B scripts/validate_research.py --report papers/2025/01/21/README.md` 及本日 Markdown 空白检查通过；不代替独立语义验收。
