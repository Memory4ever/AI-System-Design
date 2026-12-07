# Daily Research — 2024-11-22

**规范：** V3
**窗口：** 2024-11-21 ～ 2024-11-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:13:36+08:00

## 1. 结论

本窗最有长期价值的两项证据已进入对应章节：RoPE 的实数相对位置性质不能替代 BF16 执行的共同平移回归；换预训练语料时，在同参数量和 token 数上校准 loss 映射，有条件地省下重新拟合完整网格的成本。二者都需用独立留出验证，不等于去掉原方法。

本窗有 13 个唯一候选家族，其中 1 项是既有家族的重要修订，均已完成证据审阅与 Books 判断，两项已整合。历史 API 公告只支持当时的调用契约，不证明当前运行行为。另有多篇当日 arXiv v1 已在 OpenReview 公开同核正文，不能计作当日首公开。未将宽榜行数当命中数；来源与学术归因保留项见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [官方 RSS](https://openai.com/news/rss.xml)，按 pubDate 转北京时间目标日并读两条官方正文。外部红队治理白皮书入选；自动化实验未采用可操作方法；Grab 是既有视觉精调的地图应用。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 以 2024-11-21 模型/Agent/可靠性范围查漏；以[官方历史 release notes](https://platform.claude.com/docs/en/release-notes/overview#november-21-2024)核对前后条目。11-21 Admin API 入选；11-20 I/O rate-limit 变更不归本窗。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 跨 10-18 至 11-22、[历史博客切片](https://deepmind.google/blog/page/8/)、[Google Research Publications](https://research.google/pubs/)、[2024 Blog](https://research.google/blog/2024/) 和 [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog#11-21-24)。只采用可独立划开的 alias/采样参数变更。 | 受阻 | 用户暂停的指定单项，不查标题、正文、镜像；一条 11-21 Research 索引线索未能在现有限制下独立划清。其余明示的分支已核。 |
| SRC-META-AI | [Meta FAIR Research](https://ai.meta.com/research/)、[历史索引局部页](https://ai.meta.com/global_search/?page=11) 和官方域本窗主题补检。索引所示 FlashAttention-3 与 Llama Guard 3 Vision 均标 11-20；Open Catalyst 标 11-19 且科学应用暂缓；可见本窗切片未得候选。 | 受阻 | 可见索引为精选，不用查漏搜索代替完整历史目录。 |
| SRC-QWEN | [官方站](https://qwenlm.github.io/) 与 [Blog RSS](https://qwenlm.github.io/blog/index.xml) 的最新到历史切片，解析 pubDate +08:00；11-15 一百万上下文条目后接 11-28 QwQ，窗内无命中。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 与 [官方 R1-Lite-Preview 原公告](https://www.deepseek.com/en/news/r1-lite-preview/)定点核验。公告原标 11-20，未冒作 11-21 的技术报告；目标日期无其它已核机制条目。 | 受阻 | 官方新闻老条目未构成连续的研究目录。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog) 的[历史平台变更](https://platform.kimi.com/blog/posts/changelog)中 11-04 下一条为 12-02，[官方组织](https://github.com/MoonshotAI) 用模型与长上下文/Agent 主题补检；没有窗内技术发布命中。 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源（含无法分离的共同发布），不访问、不用转载补齐。 | 受阻 | 只有重新授权后按本窗恢复；不声称当日无发布。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research) 首屏只达 2025-12；[GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo) 原项目历史和[官方发布说明](https://docs.z.ai/release-notes/new-released)定点核，本窗无已核新机制。 | 受阻 | 历史研究目录未恢复完整 2024 对应段。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 后端 `get_article_list_v2`：`publish_year=2024&order_desc=true&count=20`、US locale；论文 `article_type=1` 第 0 页 19 条，11-19 与 11-25 发布日期夹住本日，第 20 游标已在 10 月；博客 `article_type=2` 第 0 页 2 条夹住本日、第 20 游标空且结束。无本窗命中。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 与[千帆 2024 年 11 月记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)完整该标题段。11-21 的细粒度权限为候选；同日两个 8K Agent 预置服务、第三方开源 SFT 闲时支持、配额/样本数/SDK 调整有上线事实，但未给新架构、调度算法或受控效用。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [官方首个 MiMo 仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z`，首个 MiMo 报告为 [2025 年](https://arxiv.org/abs/2505.07608)。本历史窗尚无此来源。 | 不适用 | 无 |
| SRC-MINIMAX | [官方英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)技术目录和 [MiniMax-01 原仓库](https://github.com/MiniMax-AI/MiniMax-01)前后日期补检；首个该家族正文为 [2025 年 1 月](https://arxiv.org/abs/2501.08313)。未得窗内主线候选。 | 受阻 | 现技术博客未给覆盖到 2024-11-21 的连续原始目录；不能以现站首条否定旧产品事件。 |
| SRC-ARXIV | [11-21 新榜原快照](https://web.archive.org/web/20241121024639id_/https://arxiv.org/list/cs/new)，单页到末尾 334 new / 46 cross / 201 replacements；按主题检索和标题补检，按 ID／家族与 exact-v 比较并核早稿。详见[发现记录](../_sources/daily-20241122/SOURCES.md)。 | 已检查 | 文本重叠警示项不采用；安全与科学暂缓项不推入审阅。 |
| SRC-OPENREVIEW | 原榜带 NeurIPS/ICLR/TMLR/ICML 同核线索，定点用官方题名搜索的根稿 `odate`、`readers` 与对应正文/摘要复核；未扫整会。见[根稿记录](../_sources/daily-20241122/SOURCES.md#同核早稿并行发布时间)。 | 已检查 | 指定暂停 ID 不查、不与其它结果合并；无当窗全文推广结论。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [When Precision Meets Position: BFloat16 Breaks Down RoPE in Long-Context Training](https://arxiv.org/html/2411.13476v1) | 2024-11-21 | BF16 破坏实数平移对称，分离 position ID、packing mask 和首 key 的长上下文诊断；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#数学对称与数值位置泄漏) |
| [Loss-to-Loss Prediction: Scaling Laws for All Datasets](https://arxiv.org/html/2411.12925v1) | 2024-11-21 | 配对训练点用超额 loss 映射换域，能改变目标域 sweep 投入；2 + 2 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) |
| [Decoupling Training-Free Guided Diffusion by ADMM](https://arxiv.org/html/2411.12773v1) | 2024-11-21 | 从单轨叠加 guidance 改为 prior/condition 两轨协商一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可微条件下的近似 solver 对照，原文实现/理论参数口径不宜变成通用配方 |
| [Reward Modeling with Ordinal Feedback: Wisdom of the Crowd](https://arxiv.org/html/2411.12843v1) | 2024-11-21 | 在标注期望已校准的前提下保留平局和强度，改变二元标签的方差和可用样本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 偏好强度与反馈类型](../../../../books/part-04-training-system/31-rlhf.md) |
| [On the Consistency of Video Large Language Models in Temporal Comprehension](https://arxiv.org/html/2411.12951v1) | 2024-11-21 | 单次找对片段与时移后跟踪、内容核验分属不同验收义务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定视频数据的实例反证，当前不依赖该受限训练方案 |
| [LLMSteer: Improving Long-Context LLM Inference by Steering Attention on Reused Contexts](https://arxiv.org/html/2411.13009v1) | 2024-11-21 | 将 token steering 状态从每请求转为固定 context 的可复用产物；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量短于目标长窗口的自建对照不决定冷暖缓存端到端边界 |
| [Faster Multi-GPU Training with PPLL](https://arxiv.org/html/2411.12780v1) | 2024-11-21 | 按局部目标删除跨 stage 反向依赖，以目标不等价换 pipeline 并行；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 替代分支](../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支) |
| [CROW: Eliminating Backdoors from Large Language Models via Internal Consistency Regularization](https://arxiv.org/html/2411.12768v1) | 2024-11-21 | 在可改写模型且持干净样本时，将层间异常作为防御训练信号并同测正常效用；2 + 1 + 2 = 5 | 深入完成 | 仅报告：实验内缓解而非完整去除，不扩展为可部署或可攻防复现方案 |
| [Q-DiT 重要修订 v2](https://arxiv.org/html/2406.17343v2) | 2024-11-21 | 重要修订：[v1](https://arxiv.org/html/2406.17343v1) 已有运行时动态激活；v2 补样本差异证据和 STDiT3 视频受测边界；不重复评分 | 深入完成 | 仅报告：质量表扩大至视频，不裁定低比特 kernel 或端到端收益 |
| [OpenAI：Advancing red teaming with people and AI（仅外部人类治理分支）](https://openai.com/index/advancing-red-teaming-with-people-and-ai/#external-human-red-teaming) | 2024-11-21 | 将取证范围、外部参与者、系统暴露层与报告权限纳入发布前评价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：厂商治理做法，非独立普适验证或新生产评估协议 |
| [Gemini API：11 月 21 日 alias 与 top_k](https://ai.google.dev/gemini-api/docs/changelog#11-21-24) | 2024-11-21 | 模型原名可不变，实际版与采样接受域同时变化，改变兼容性验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史 API 契约实例 |
| [Anthropic：Admin API 发布](https://platform.claude.com/docs/en/release-notes/overview#november-21-2024) | 2024-11-21 | 管理操作进入 API 流程，需要区别可信管理与推理流量；2 + 2 + 2 = 6 | 深入完成 | 仅报告：控制面接口发布，非治理效果证据 |
| [千帆：平台只读与模块权限策略](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) | 2024-11-21 | 从主账户对子用户的一般授权细化到平台只读和按模块操作；2 + 2 + 1 = 5 | 深入完成 | 仅报告：权限接受面改变，未验证策略执行与隔离 |

## 4. 证据与知识整合

### [When Precision Meets Position: BFloat16 Breaks Down RoPE in Long-Context Training](https://arxiv.org/html/2411.13476v1)

exact-v1 §2.1–2.2 Eq. 3–5/Fig. 1、§3.2–3.3/Fig. 2–3、§4/Table 1、§5/Table 5–8 及限制。旋转先在 FlashAttention2 外以 FP32 完成，进入 attention 时的 BF16 Q/K 仍能使同相对位差出现不同 logits；pretrained Llama-2-7B 中固定位置共同平移 0/16，首 token 作 key 的差异在 50 序列、64–8192 长度试验中更突出，并非全层所有 pair 一定失去相对性。同文档内 mask 下，连续编号与 reset 先隔离 ID 影响；reset 缩小长角度覆盖，固定共享 anchor + 其他 token 保持连续编号可缓解，但同时改变可见图。

8×A100、batch 8、约 2000 steps 的 64K/128K 继续预训中，RULER 的长端有帮助；Table 5 的 interleaved chunks 在文档 mask 下反退，Table 7 的短任务相对原始模型并不无损；Fig. 6 是训练工作量估计，不是 serving latency。本次实际整合在 [Ch13 数学对称与数值位置泄漏](../../../../books/part-02-model/13-position-encoding.md#数学对称与数值位置泄漏)，落为固定 mask 的平移回归、首 key 和编号/可见性分验；先保原位置/隔离基线。未复现。

### [Loss-to-Loss Prediction: Scaling Laws for All Datasets](https://arxiv.org/html/2411.12925v1)

exact-v1 §3.2、§4.1 Eq. 3 与 §4.2–4.3、§5.1 Table 1、§6。拟合目标是两域同 `N,D` 配对训练的 token loss，在扣除分别估计的 `E` 后用 shifted power law 转译，不能拿任意等 FLOPs 两模型拼对。六个 OLMo 训练数据分布（含代码与无代码），每域 88 个 grid 点，另有 3.3B、约 1e21 FLOPs 的单一外推预算点。8 个目标域试跑加完整参考数据，作者报告平均 `R²` 距 88 个目标域点的 skyline 约 0.001；另有仅 8 点独立拟合的对照。参考域训练、不可约项/起始值估计和留出规模仍付成本。固定训练 recipe 及拟合域外未验证；下游 cloze loss 也不能替代准确率。

本次实际整合于 [Ch7 联合可检验外推](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推)，只写匹配 `N,D`、校准与留出失败回退，不把 compute-optimal 配比跨域不变写成事实。未复现。

### [Decoupling Training-Free Guided Diffusion by ADMM](https://arxiv.org/html/2411.12773v1)

exact-v1 §3–5、Table 1–2、Appendix A。prior `x` 与可微条件 `z` 分离，通过共识残差协调；前者以冻结的反向扩散步近似 proximal，后者以低噪声样本估计上的条件梯度近似，并非精确求解或无额外网络求值。CelebA-HQ 非线性条件按 FID 与条件距离和 DPS/MPGD 等比较，例如 segmentation FID 30.18，表中最佳对照 43.97；text FID 对最接近对照只 43.84 对 43.98。线性逆任务、动作条件是另一协议，不能混报。步内迭代、可微指导、预训练先验与选参仍付成本；性能运行配置与端到端公平成本未验证。

有限证据只支持 [Ch24 冻结先验后的条件推断](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#冻结先验以后条件推断仍是一项实际计算) 中已有的成本划分，而非把双轨版本立为默认。算法 1 与前置近似式中的对偶缩放不齐，理论条件依赖光滑、代理误差与有界条件，不照录更新式或承诺任意 neural loss 的全局收敛。未检查实现、未复现。

### [Reward Modeling with Ordinal Feedback: Wisdom of the Crowd](https://arxiv.org/html/2411.12843v1)

exact-v1 §2–4、§5 Table 1–2、Appendix C。若有序概率标签的期望等于真实比较概率，交叉熵的标签线性性让同一 target 可用较低噪声的多档观测估计；这比直接把“稍好”和“更好”当同一标签保留更多信息，但不证明随手给文字等级赋等间距数值就校准了。作者用构造 oracle 对同数据的 Llama/Gemma 比较 3/5 档和二元，Llama OOD accuracy 从 76.67% 到 81.00%（5 档），Gemma ID 三档反略高于五档；全 ties 明显失效。别视其为真实人评独立检验或 DPO 下游收益。

[Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已区分方向与比较强度、标注来源分层、真实概率/utility 以及 ties 的有效人口；本结果只给该分支的校准假设和合成反侧，无需新增独立管线。

### [On the Consistency of Video Large Language Models in Temporal Comprehension](https://arxiv.org/html/2411.12951v1)

exact-v1 §3.2–3.3、§4/Table 1 与 §5/Table 2–4。只在原问题 IoU ≥ 0.5 的正确定位上计算相对一致性，同时报告全数据绝对值；四个探针区分问题改述、视频片段移位、整体以及组成元素核验。测试 8 个开放模型和 2 个闭源接口，帧采样不一致，非模型尺寸控制实验。TimeChat 普通 IT 提升定位，整体核验仅小增；特定 VTune 给移位条件更大改善，但 Table 4 中 Video-LLaMA 加时间核验样本后，原始 locating 提升、移位相对分数反降（20.8 到 20.0）。部分非 yes/no 用 GPT-4o-mini 判读。此结果支持“定位正确不等于仍能跟踪或核验”的分项设计；不支持真实视频时序理解、校验可靠性或普遍收益。训练数据构造与推理费用未对齐，不落为新通用视频系统方案。

### [LLMSteer: Improving Long-Context LLM Inference by Steering Attention on Reused Contexts](https://arxiv.org/html/2411.13009v1)

exact-v1 §2–5、Fig. 2、Appendix A。两种与 query 无关的前缀重读同一 context，交集筛选稳定高注意 token，之后按层重权；这是一份可复用的派生读出策略，不是 KV 状态天然正确，也不是提取时已知道任意新问题的证据。在两块 A40、Transformers、Llama-8B 与 8-bit Llama-70B 对照下，SQuAD/TriviaQA/GSM8K 各 100 例，前缀 KV 已在显存才测 delay；相对自实现 AutoPASTA 1.4–4.8×，前两组仍不及 70B。冷启动、二次重读、profiling、额外状态显存、不同 query 的抢占、长于 10K 的评价、batch/并发/SLO 均不由此证明。未辨清重读和重权独立增益，不把它加作通用缓存规则。

### [Faster Multi-GPU Training with PPLL](https://arxiv.org/html/2411.12780v1)

exact-v1 §3.2–3.3、§4/Table 1 与 accuracy/memory 部分。向前仍通过队列把激活交接给后级，每个局部块则以自己的辅助 head 计算训练信号，免等下游端到端梯度。4 GPU 的 ResNet-32/CIFAR-10（8 块）比单设备的同局部学习快 33.1%，却仅达传统 PP 速度约 84%；ViT 另有配置可越过 PP，不是两种图都更快。训练入口为图像分类，小模型/有限 GPU 与最优辅助网络选择不等价于 LLM 同目标训练；设备型号/精度与服务并发无可比结果。[Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md) 已显式区分精确 micro-batch 调度与解除 update locking 的局部目标及 drift，保留端到端 BP 基线。

### [CROW: Eliminating Backdoors from Large Language Models via Internal Consistency Regularization](https://arxiv.org/html/2411.12768v1)

exact-v1 §III-A/C、§IV-C、§V-A/B 及 §VII。作者在能够修改权重且有干净小样本时，以相邻层表示一致性作防御性正则，与普通 clean-data fine-tuning 等比较，分开报告残余异常行为和正常生成/任务效用；Llama-2、CodeLlama 和 Mistral 的若干受控测试只支持局部缓解，各组并非普遍清零。层间平滑是代理，不证明自然模型必平滑或未知情况已清除；白盒改权重/harness、验证成本与一般线上安全无可比性。不复述攻击输入、构造、自动化或复现步骤；不把标题中的 eliminating 当 Books 结论。

### [Q-DiT 重要修订 v2](https://arxiv.org/html/2406.17343v2)

重要修订，对照 [v1 §3.3、§4](https://arxiv.org/html/2406.17343v1) 与 v2 §5.2、§6.1–6.3/Table 3–5。原稿已在推理中按当前激活组 min/max 动态定标；v2 明确跨样本变化而未证明另一种定标算法首次出现，并加 STDiT3/Open-Sora VBench（每 prompt 五段 2 秒、30-step rectified flow、CFG 7.0）。W4A8 下 16 个维度有 15 个高于 G4W+P4A，但不能说所有指标无损。权重 GPTQ、逐层组尺度进化搜索，与假定静态范围并非只差一个 dtype，不能把视频质量增量只归给动态量化。图像 W6A8 headline 和 v1 W8A8 不是同位宽前后比较；视频评估不是市场上其它 sampler 的可比实验。每步定标、组尺寸搜索、转换与 kernel 成本仍需独立实测；无硬件、固定负载/精度/SLO 下的端到端加速证据。未复现，不挪用 v2 数据回填 v1。

### [OpenAI：Advancing red teaming with people and AI（仅外部人类治理分支）](https://openai.com/index/advancing-red-teaming-with-people-and-ai/#external-human-red-teaming)

只采可分开的外部人类治理正文及[白皮书 §2](https://cdn.openai.com/papers/openais-approach-to-external-red-teaming.pdf#page=4) 中的适用范围、参与者选择、被测系统层和反馈限制。发布日期由 RSS `Thu, 21 Nov 2024 10:30:00 GMT` 定窗；厂商报告说明测试应先定义是底层模型还是用户可达系统，外部参与证据需进入范围清晰的发布/缓解流程，且一次活动只是阶段性切片。没有独立随机对照、统一分母或“零发现即安全”的支持；不采用自动化攻击生成流程、风险操作、领域复现手段。Books 不增加与已有证据治理重合的厂商过程说明。

### [Gemini API：11 月 21 日 alias 与 top_k](https://ai.google.dev/gemini-api/docs/changelog#11-21-24)

历史 changelog 日期级。11-21 同时列 `gemini-1.5-flash-latest` 和 `gemini-1.5-flash` 指向 `-002`，而 [9 月 24 日条目](https://ai.google.dev/gemini-api/docs/changelog#09-24-24) 已把 `-latest` 指到 `-002`；不能把这次两者都列出的公告当成两项首次切换。官方新增/重申 `-002` 的 `top_k` 接受范围上界 40、超限文档行为为截到 40。明确 model id、alias resolution、采样语义应共同进回归；实际历史 rollout、所有 SDK 或当前访问没有实测。另一个实验型号公告没有可分机制，不入选。

### [Anthropic：Admin API 发布](https://platform.claude.com/docs/en/release-notes/overview#november-21-2024)

历史 release notes 明示组织资源可编程管理，仅支持当日增加控制面接口，不可从[当前参考文档](https://platform.claude.com/docs/en/build-with-claude/administration-api)倒填所有当日端点。邻日 Messages 限流与此非同一变更。管理操作应区别于模型推理授权；没有当时端点级权限矩阵、使用或独立审计数据，不推断已通过最小权限验证，也不与千帆角色模型合并。

### [千帆：平台只读与模块权限策略](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)

日期级历史 11-21 “权限管理”行说明主账户可对子用户设平台级只读，以及数据管理、模型调优等模块的细粒度策略；这使诸如看数据与改训练任务的权限能够分开配置。公告未披露策略冲突、项目/条件级作用域、默认拒绝、失败回退和实施验证；不能推出租户隔离已经验收。当天独立的 `sampleCount` 说明是由数据量改为样本数的合同澄清，不据此推断底层已经新切量。现有书稿的主体和资源边界不需因厂商策略上线重写。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在相关授权、身份或原件实际变化时定点重开。
- 终态隔离：`SRC-TENCENT-HUNYUAN` 整源及不可分共发、Google/OpenReview 指定对象仍暂停；只在用户明确恢复后查相应入口。Google Research 索引单条可分性未证时也不纳入正文、候选与覆盖结论。无需通过补检反向识别暂停对象。
- 终态隔离：[2411.12982](https://arxiv.org/abs/2411.12982v1) 当前有 arXiv 文本重叠警示，需作者或出版方提供可验证的正式勘误、归因核定或版本说明；仅复开该家族 §2 与证据链，不以原作者性能宣称作正面依据。
- 来源限制：Meta、DeepSeek、Z.ai、MiniMax 可见官方索引和补检不等完整历史目录。仅在获得官方 2024 日期切片或有具名目标窗条目的可验证原件时重开对应行；未将无命中当零发布。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch7、Ch13 写后由独立于书稿写入者的日级作者核验。

结论：通过

核查日榜日期与范围、13 个候选的证据/处置，抽查综述、早公开同核稿和归因警示。原件回读确认首 token 作 key 的数值反例不等于数学对称失效，loss-to-loss 的比较在同 `N,D` 下进行；按非写入者复核将两处限定落到 Ch13、Ch7 实际正文。检查 ADMMDiff 不采冲突方程，Q-DiT v2 不重复计既有方法，Gemini/Anthropic/千帆限制在历史接口契约，外部红队只采可分的人工治理范围。V3 与空白检查分别运行，未用结构通过代替语义确认。
