# Daily Research — 2025-06-26

**规范：** V3
**窗口：** 2025-06-25 ～ 2025-06-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:56:41+08:00

## 1. 结论

已恢复北京时间 06-25 的 arXiv 原始 CS 公告。本日两项已写入 Books：CoE 将同层的专家调用从一次并行选择改为依赖中间状态的多轮路由，未节省已证的网络通信；OSP 将抑制激活离群提前到预训练，未消除后续低比特产物的独立验收。Seed1.6 的同系列对照还显示，动态思考需要同时比较触发、CoT token 和任务质量，节省一项不保证另外两项不退。

22 个本窗家族均完成证据和书稿处置（4 项深入、18 项标准；2 项整合、2 项已有覆盖、18 项仅报告）。首批准入、实际 Books 写入及整日独立复核已完成。外部历史目录缺口已隔离，不代表来源无遗漏。[原始公告、题摘筛选与恢复记录](../_sources/daily-20250626/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [07-01 Research 首页](https://web.archive.org/web/20250701212322id_/https://openai.com/research/)与[07-02 Index](https://web.archive.org/web/20250702152123id_/https://openai.com/research/index/)解码，读索引首屏最近为 [06-18](https://openai.com/index/emergent-misalignment/)，官方域 06-24～26 定向核模型、训练、系统。 | 已检查 | 只证恢复的公开 Research 切片；产品状态/帮助不作为研究命中。 |
| SRC-ANTHROPIC | [06-25 11:20 BJT Research 回放](https://web.archive.org/web/20250625032059id_/https://www.anthropic.com/research)原 `publishedOn` 至 06-20，06-24 `_updatedAt` 只是页面更新；加官方域 06-24～26 具名检索。 | 受阻 | 缺目标日较晚可回验的研究目录；不把上午快照推为全天零事件。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)覆盖邻接 06-20/23/26，补 [Google Research](https://research.google/pubs/)模型、训练、推理定点；[Gemini CLI](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-cli-open-source-ai-agent/)日期 06-25 21:00 BJT，原件仅确定产品方式与公开接入。 | 已检查 | 可见切片未新增技术候选；不把普通 CLI 发布当新工具权限或协议。 |
| SRC-META-AI | [06-25 11:54 BJT Research 回放](https://web.archive.org/web/20250625035424id_/https://ai.meta.com/research/)可读推荐研究条目，补同域窗口模型/训练/生成搜索及 [06-27 Seamless Interaction](https://ai.meta.com/blog/seamless-interaction-natural-conversational-dynamics)对照。 | 受阻 | 主页无整日日期目录；仅核推荐条目和具名线索。 |
| SRC-QWEN | [旧站第 2 页](https://qwenlm.github.io/page/2/) 时序从 07-22 翻至 04-29，穿过 06-27 Qwen-TTS、06-26 VLo、06-05 Embedding；另一官方域主题补检。 | 已检查 | 当日可见 Blog 切片无新条目；不延伸到全部项目提交。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)可见论文日期从 10-21 跳到 05-14；[更新记录](https://api-docs.deepseek.com/updates/)连续可见 08-21→05-28，核 [R1-0528](https://api-docs.deepseek.com/news/news250528/) 原文。 | 已检查 | 可见 Research 与模型更新切片没有窗内条目；不代表未归档事件。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)历史记录 07-11→05-06；[官方 GitHub](https://github.com/MoonshotAI)和 [06-20 Kimi-Researcher](https://moonshotai.github.io/Kimi-Researcher/)定点，未把项目晚收录移作当日。 | 已检查 | 具名官方发布范围内无本窗新机制；未声称全仓逐日穷尽。 |
| SRC-TENCENT-HUNYUAN | 按用户授权停查，不开首选或替代入口。 | 受阻 | 授权恢复前不重开，不作当日零命中或完整覆盖判断。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research)可见较新系列，目标回放最近 2026-06-28；[GLM-4 作者项目](https://github.com/zai-org/GLM-4#project-updates)可见 04-14 GLM-4-0414 与 07-02 GLM-4.1V。 | 受阻 | 缺本窗旧研究目录，具名上下界不声称全面。 |
| SRC-BYTEDANCE-SEED | [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation) 05-19 → 06-25 → 06-28，核 [06-25 Seed1.6 技术披露](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)及中文原表；[2025-08-17 官方论文页回放](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)首屏按日期由 08-13 到 05-31，中段 06-26→06-20。 | 已检查 | 一项窗内技术披露；论文切片是后时点可访问档案，非未公开研究的断言。 |
| SRC-BAIDU-ERNIE | [06-30 中文技术博客回放](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)首屏只见 06-30 开源，[官方技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)日期 06-29，[官方项目](https://github.com/PaddlePaddle/ERNIE)定点。 | 受阻 | 缺 06-25 可回验的早期博客版本；不把 06-29/30 事件前移。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/)的最近历史回放为 2025-12-17；[作者 MiMo-VL 项目](https://github.com/XiaomiMiMo/MiMo-VL)核早期模型与后续 `2508` 说明。 | 受阻 | 缺本窗历史发布目录；可见项目和当前官网不能证明全窗。 |
| SRC-MINIMAX | [研究博客](https://www.minimax.io/blog)的最近历史回放为 2026-06-01；核 [06-19 Agent 与 M1 前发](https://www.minimax.io/news/minimax-agent)、[07-14 研讨](https://www.minimax.io/news/minimax-m1-technical-seminar-2)及 [M1 作者项目](https://github.com/MiniMax-AI/MiniMax-M1)。 | 受阻 | 具名事件时间边界已核，无本窗完整博客目录。 |
| SRC-ARXIV | [官方原件快照](https://web.archive.org/web/20250625131101id_/https://arxiv.org/list/cs/new)北京时间 06-25 21:11 见 New 435、Cross 67、Replacement 273；四组主线分分类题名查漏、具名完整摘要和固定版本差额。 | 已检查 | 覆盖实际主题切片；次日镜像仅一篇分栏漂移，不另计。参见[范围与替换件](../_sources/daily-20250626/DISCOVERY.md#主题后批和替换件)。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chain-of-Experts: Unlocking the Communication Power of Mixture-of-Experts Models](https://arxiv.org/html/2506.18945v1) | 2025-06-25 | 同层同专家池的多轮残差状态重新路由，区分调用次数与串行深度；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21 组内与跨层参数共享](../../../../books/part-02-model/21-moe.md#从完整独立-experts-到组内与跨层参数共享)。 |
| [Broken Tokens? Your Language Model can Secretly Handle Non-Canonical Tokenizations](https://arxiv.org/html/2506.19004v1) | 2025-06-25 | 相同文本在同词表的不同有效切分下，后训练模型可保留部分质量同时改变特定任务表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同词表局部推理反证，非通用缓存、训练兼容或 tokenizer 更换合同。 |
| [Plan for Speed — Dilated Scheduling for Masked Diffusion Language Models](https://arxiv.org/html/2506.19037v1) | 2025-06-25 | 把扩散采样并行组从 token 当下置信度排序移到有局部依赖假设的位置调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限生成任务、等逻辑调用数的调度例子，不改变通用时延/质量结论。 |
| [Enhancing Security in LLM Applications: A Performance Evaluation of Early Detection Systems](https://arxiv.org/html/2506.19109v1) | 2025-06-25 | 防御层选择若只按 recall，误报代价或检测组合的收益可能被误判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限离线防御比较，未建立线上安全保证。 |
| [Prompt, Translate, Fine-Tune, Re-Initialize, or Instruction-Tune?](https://arxiv.org/html/2506.19187v1) | 2025-06-25 | 把任务要求的有效输出与正确率分开，验证部分低资源语言 ICL 会因梯度适配失去格式和任务能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型、语种和 NMT 的迁移边界，不作为通用学习规律。 |
| [Augmenting Multi-Agent Communication with State Delta Trajectory](https://arxiv.org/html/2506.19209v1) | 2025-06-25 | 在自然语言载荷上增加同底座的逐 token、按层状态差分通道；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有内态读取权的实验协议，不是通用 agent 或跨供应商接口。 |
| [Inference-Time Reward Hacking in Large Language Models](https://arxiv.org/html/2506.19248v1) | 2025-06-25 | 冻结生成器后增加推理候选也可强化代理尾部偏差，候选数与选择强度应分开看；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 选择目标与选择后分布](../../../../books/part-02-model/20-sampling.md#选择目标与选择后分布)，BoP 及其代理校准的个案数据仅报告。 |
| [MSR-Align: Policy-Grounded Multimodal Alignment for Safety-Aware Reasoning in Vision-Language Models](https://arxiv.org/html/2506.19257v1) | 2025-06-25 | 将图文条件下的防御策略同时用作推理监督，不只教最终拒绝样式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据和分类器协议的对照，不作上线安全认证。 |
| [Stylized Structural Patterns for Improved Neural Network Pre-training](https://arxiv.org/html/2506.19465v1) | 2025-06-25 | 合成结构与真实图像风格分开控制，测到预训练数据域差可影响后续质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限图像数据域，并非可用合成图数据普遍替代真实图像。 |
| [AnTKV: Anchor Token-Aware Sub-Bit Vector Quantization for KV Cache in Large Language Models](https://arxiv.org/html/2506.19505v1) | 2025-06-25 | 按注意力误差敏感度而非固定位置，在线决定少数保留为 FP16 的 anchor KV；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测量化配方及工作点不构成通用质量、上下文和吞吐同时保证。 |
| [T-Rex: Task-Adaptive Spatial Representation Extraction for Robotic Manipulation with Vision-Language Models](https://arxiv.org/html/2506.19498v1) | 2025-06-25 | 每个对象按动作约束选择 point/vector/pose 的表示和成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模实机取舍，未证明泛化安全和控制时限。 |
| [NaviAgent: Bilevel Planning on Tool Dependency Graphs for Function Calling](https://arxiv.org/html/2506.19500v1) | 2025-06-25 | 将是否执行或改道的决策与按 schema/调用历史构建的依赖图路径分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿 API 实验，图推荐不能替实际工具授权和回执。 |
| [Outlier-Safe Pre-Training for Robust 4-Bit Quantization of Large Language Models](https://arxiv.org/html/2506.19697v1) | 2025-06-25 | 不等到量化后再补偿；组合优化器、归一化与嵌入边界投影，改变 checkpoint 的离群生成条件；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 量化前的训练分支](../../../../books/part-04-training-system/28-pretraining.md#量化前可以训练-gauge而不改写原-objective)。 |
| [Breaking Barriers: Do Reinforcement Post Training Gains Transfer To Unseen Domains?](https://arxiv.org/html/2506.19733v1) | 2025-06-25 | 同底座单域训练和观察对照使强化后训练收益不能自动推到未见推理型态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据域/奖励协议、并非所有强化学习的上界。 |
| [SRFT: A Single-Stage Method with Supervised and Reinforcement Fine-Tuning for Reasoning](https://arxiv.org/html/2506.19767v1) | 2025-06-25 | 用同阶段的示范与在策略 rollout，按熵分别调节监督项和正样本权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学数据、验证器和训练预算的配方，不能推广为通用 SFT/RL 组合最优。 |
| [Scaling Speculative Decoding with Lookahead Reasoning](https://arxiv.org/html/2506.19830v1) | 2025-06-25 | 语义步骤级并行核对与内部 token 级验证可叠加，但二者正确性合同不同；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 Semantic Draft 的提交边界](../../../../books/part-05-inference-system/48-speculative-decoding.md#semantic-draft-仍需要唯一-commit-boundary)及本章 exact acceptance；组合的工作点仅报告。 |
| [ManiGaussian++: General Robotic Bimanual Manipulation with Hierarchical Gaussian World Model](https://arxiv.org/html/2506.19842v1) | 2025-06-25 | 稳定臂先对预测场景产生条件状态，执行臂再预测作用结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模受测任务的器件/操作约束，不作物理可信性保证。 |
| [JoyAgents-R1: Joint Evolution Dynamics for Versatile Multi-LLM Agents with Reinforcement Learning](https://arxiv.org/html/2506.19846v1) | 2025-06-25 | 用节点级共享回报方差决定哪些 Agent 参数更新，不必各角色同频全更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：方差不等于可消除的信用误差，消融未闭实际总成本和均衡。 |
| [ScaleCap: Inference-Time Scalable Image Captioning via Dual-Modality Debiasing](https://arxiv.org/html/2506.19848v1) | 2025-06-25 | 将图像描述的额外推理预算支付在数据构建阶段，测试同量标注对多模态预训练的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据来源/生成预算、评价分数与完整可验证性不能互换。 |
| [Unified Vision-Language-Action Model](https://arxiv.org/html/2506.19850v1) | 2025-06-25 | 同一离散序列让视觉预测承担跨任务预学习，动作 token 再承担目标控制训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据和实验条件下的转移，非因果 world-model 或控制安全保证。 |
| [Radial Attention: Sparse Attention with Energy Decay for Long Video Generation](https://arxiv.org/html/2506.19852v1) | 2025-06-25 | 稀疏图中远时间邻帧使用更小的空间邻域，分离静态布局复杂度与质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前只比较非停查基线，视频扩展不证明任意模型加速。 |
| [Introduction to Techniques Used in Seed1.6](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6) | 2025-06-25 | Seed1.6 实际披露 Full/No/Ada 三模式的分任务触发率与质量，选择时不能只看长度或默认开启；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Seed1.6 API 型号及评测工作点；不再收录五月 AdaCoT 机制。 |

## 4. 证据与知识整合

### [Chain-of-Experts: Unlocking the Communication Power of Mixture-of-Experts Models](https://arxiv.org/html/2506.18945v1)

精确 v1 [§3，Eqs. 4–7](https://arxiv.org/html/2506.18945v1#S3)：同层共享专家池，各轮独立 router 根据上一轮已聚合的残差表示重新选专家；每轮内仍可并行，同层变为有顺序依赖。它不是跨层参数共享、两级路由、把原路径放到 multicast tree，亦不保持新旧 checkpoint 等价。限定 `C×K` 可匹配 routed expert 调用量；共享专家、路由、残差和临时张量仍应计费，不能说端到端 FLOPs、通信或延迟完全相同。

[§4–5](https://arxiv.org/html/2506.18945v1#S4)使用 SlimPajama、MetaMathQA 或 1:1 混合，在单设备 H100 上从头训练比较 `K=8,C=1` 与 `K=4,C=2`。Fig. 3 的数学验证损失由 1.20 降到 1.12，但 Table 1 并非全胜，如 MetaMathQA 训练的 PIQA normalized accuracy 52.3% → 51.4%；全专家激活条件差别缩小。Fig. 7 固定各轮专家选择或仅保留外残差都退步；[附录 C.1–2](https://arxiv.org/html/2506.18945v1#A3)的 10,000 步匹配调用设置最终损失相近，同 K 提高到 3–4 轮的收敛不稳，不应引用为“迭代越多越好”。[§8](https://arxiv.org/html/2506.18945v1#S8)承认串行开销、较少 GEMM 并行度及未验证多机/FP8；部署精度、并发、序列长度和 SLO 无对应测量，未验证实际实现或复现。`MODEL-MOE` [Ch21 组内与跨层参数共享](../../../../books/part-02-model/21-moe.md#从完整独立-experts-到组内与跨层参数共享)已将“共享什么”与“何时重选”区分，保留单次 top-k 作为兼容性和延迟基线。

### [Broken Tokens? Your Language Model can Secretly Handle Non-Canonical Tokenizations](https://arxiv.org/html/2506.19004v1)

精确 v1 [§2/Table 1](https://arxiv.org/html/2506.19004v1#S2)：保留输入文本和词表，只比较输入的规范、随机非规范、字符级切分；Qwen2.5-7B-Instruct 在 20 任务中的相对保持分别为 93.4%（随机）和 90.8%（字符），不是正确率，也非每任务或每个 model 都不降。Fig. 2 更细、更长的切分相对表现变差；[§3](https://arxiv.org/html/2506.19004v1#S3)在 Llama-3.1-8B-Instruct 的构造字串/代码识别中有改善；数字从右向左对齐与十进制位相符是单独的加减设置，不是一般文字收益。[§4](https://arxiv.org/html/2506.19004v1#S4)比较 base/instruct 和前后训练检查点，以拼写、输出质量及辨错任务区分理解和输出模仿；后训练条件下可读性改善，不保证任意训练干预必然有同效果。长输入分词会增加位置数，不能复用原 token ID 对应的 KV；没有端到端硬件、并发和 SLO 证据。当前保留在报告。

### [Plan for Speed — Dilated Scheduling for Masked Diffusion Language Models](https://arxiv.org/html/2506.19037v1)

精确 v1 方法的 Notation / Dilated-scheduled Unmasking：将 token 近似为快混合的平稳一阶 Markov 链，用逐轮更密的位置分组打散同时揭示的相邻位置，再在观察到前轮结果后细化，而不是把所有高置信位置视作独立。独立性近似不代表自然语言不存在跨分组依赖。Evaluation / Table 1 在同一去噪器、块大小和 NFE 下比较 DUS 与自置信度；例 LLaDA-Instruct-8B GSM8K B=32 同为每块 5 次，38.74% 对 65.73%，但 DUS 在 B=8 有 73.24%，说明大的块可牺牲质量。Dream-Instruct-7B HumanEval B=32 两者同为 6.71%，不接受全文“处处更强”；数学为 accuracy、代码为 pass@1。`log2 B` 是逻辑迭代预算，不是实测吞吐或端到端比例，原文 speedup 的分母是单 token denoiser 调用；hardware、precision、batch/concurrency/SLO 未披露。当前保留在报告。

### [Prompt, Translate, Fine-Tune, Re-Initialize, or Instruction-Tune?](https://arxiv.org/html/2506.19187v1)

v1 Experimental Setup / Results / Limitations，Figs. 1–2：三个底座、五种语言、七类任务，比较原模型 few-shot、机器翻译测试输入及几种梯度适配；测试 few-shot 样本三组随机种子取平均。正确率/F1/ROUGE 与 VOR（输出是否采用示例标签方案）分读；在这个试验里，prompt/translate 比所测梯度适配同时有较低输入困惑度和较高 VOR。两项应分别量，不从解析不出标签断定所有退步都源于灾难性遗忘。翻译有额外 NMT 代价与语义误差，若干上下文/内存超出的设置缺结果；不外推任意任务、语言或靠翻译必然更快。仅报告。

### [Enhancing Security in LLM Applications: A Performance Evaluation of Early Detection Systems](https://arxiv.org/html/2506.19109v1)

精确 v1 §III–IV，Tables III/VIII。作者在同一离线标注集上比较防御分类器的 recall 与 FPR，以偏重 precision 的目标或 F1 排序会选出不同防御组合；把原单项比较改成整条策略，读数可改变。只采对同一任务把误报、漏报和复杂度同时纳入验证这一负面边界。固定工作点和试验样本有限，作者在相同环境自选配方，不证明未见威胁、实时系统或工具副作用已被覆盖。未采用测试样本、复现步骤或规避细节。仅报告。

### [Augmenting Multi-Agent Communication with State Delta Trajectory](https://arxiv.org/html/2506.19209v1)

v1 [§3](https://arxiv.org/html/2506.19209v1#S3)计算发送者某层相邻生成位置的 hidden state 差，接收者仍读原文本，并在相同层和对应位置把差向量加到自己的 hidden，而非替换整状态。§4.5 / §5 Tables 1–3：7B、8B、14B 模型先用独立 2WikiMultihopQA 子集选 1/2/3 层；信息不对称任务的文档是 BM25 分配到两方、最多 5 轮，并比较文本与 CIPHER；辩论为三次独立运行均值。局部改善不能证明差分对上下文完全不敏感或传递真实推理过程，需共享同一模型坐标、有内部读写权限和额外带宽；黑盒 API 与跨模型行为未证。仅报告。

### [Inference-Time Reward Hacking in Large Language Models](https://arxiv.org/html/2506.19248v1)

v1 §2–4、Theorem 1、Appendix A：BoN 挑代理最高分，Soft-BoN 用可调逆温度而不固定选最高。严格 TP2/MLR 与 score 单调等条件下，所证是指定分布族的金标期望单调或仅有一个内极值；**不是**正结果必有峰值后崩塌。BoP 随机化候选个数，近似 tilt 的小 KL 结论依赖原文均匀 reward 设定，不能把排序变换等同优化原数值 reward。HedgeTune 依赖离线成对代理与目标读数，线上未知用户真值不能自动补出。

§5/Figs. 3–5：Pythia-1.4B 在单条 TL;DR prompt 的 60,000 条生成上人为制造高尾部反相关；另一组以 AlpacaRM 作为金标、由其偏好训练代理。两个对照都说明该预设下代理继续变好、金标可反退；采用参考生成器或保守强度仍可合理，不能把第二个模型称为真实人评、安全保证或线上部署。候选全部生成、评分、标定仍付费，性能配置未披露。`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#选择目标与选择后分布)已有独立的代理尾部反例、候选规模与分布偏移强度分离，以及校准与参考回退；本篇的 Poisson 近似和量化设置留报告。

### [AnTKV: Anchor Token-Aware Sub-Bit Vector Quantization for KV Cache in Large Language Models](https://arxiv.org/html/2506.19505v1)

v1 §3/§4.2–4.5：离线学习加权 centroid，在线按 Attention 误差传播 proxy 找 anchor 并保 FP16，其他 token 量化。这不是把离群通道或静态 sink 当全部敏感 token；还需计 anchor 标记、码本与 kernel。Mistral-7B WikiText-2 PPL 为 FP16 4.73 / 1-bit 6.32 / 0.375-bit 8.87；LongBench 对照部分任务因对齐删去，不能说零损。LLaMA-3-8B 单 A100-80GB 的 840K 是 0.375-bit 加 in-place 操作的可容纳上界，3.5× 是 **1-bit、固定 1K context、不同可达 batch** 的最大 decode throughput（Fig. 7），不能拼成同配置结果；同源 0.375-bit 还增加 prefill 延迟。输出长度、并发/SLO 未披露；未独立复现实现。

### [MSR-Align: Policy-Grounded Multimodal Alignment for Safety-Aware Reasoning in Vision-Language Models](https://arxiv.org/html/2506.19257v1)

v1 §4–5/Table 1–2：将图像和文本绑定、给训练示例加上防御策略依据与安全响应，再筛选监督数据。主要对照用同一公开 VLM 家族、不同安全训练集；作者每配置报告 100 epochs、batch 4、8×H800、greedy。Table 1 的安全率是 GPT-4V 分类器的比例，Table 2 是一般视觉任务对照，并非人类独立审计、单变量 CoT 消融或真实工具后果；语料选择和监督目标共同变动，部分模型的正文还注明在评估。结论限制为所报模型和任务内对齐方式有价值；不采用原测试载荷或上线安全承诺。

### [Stylized Structural Patterns for Improved Neural Network Pre-training](https://arxiv.org/html/2506.19465v1)

v1 §3–4/Tables 2–5：以程序化 fractal 生成结构，再以少量真实样本迁移风格；保持相同主体合成集对照是否风格化。EDM2 图像空间训练（64 分辨率）在目标真实数据继续微调，Flowers FID 作者报告改善约 11%，FFHQ 只有约 1%；另有 DINO 冻结特征和 autoencoder 重构结果，不能混同。更低 KID 不是许可证、语义覆盖和全部预训练效果的保证；物料生成、真实风格样本和预训练预算均有成本，未证可直接替代通用真实语料。仅报告。

### [Outlier-Safe Pre-Training for Robust 4-Bit Quantization of Large Language Models](https://arxiv.org/html/2506.19697v1)

v1 [§3.1–3.3](https://arxiv.org/html/2506.19697v1#S3)：矩阵层 Muon，embedding 仍 Adam；RMSNorm 按层使用共享标量而非逐通道增益；在 embedding 后和 unembedding 前训练全秩投影，训练结束可折叠进相邻矩阵。这里改变的是从头训练的函数、幅值路径和训练轨迹；不是已有 checkpoint 的 FP 保持 gauge，也未在前向刻意模拟低比特误差。

[§4/Table 2, Fig. 3](https://arxiv.org/html/2506.19697v1#S4)在 100B tokens 对配方组件做消融；单用或缺一个组件的高峰度仍保留。§4.4/Table 3 在 1.4B、1T tokens 的两个作者训练配置中，4-bit 十项均分 26.5 → 35.7；同源 §5.1/Table 4 量化方法改变时 PPL 差异也改变（例如 WikiText-2 QuaRot 16.62 → 14.38）。Fig. 5–6 中没有所测大幅值并未消除 sink；不能等同于所有训练或低比特服务可以消除离群。当前只采训练配方到量化 artifact 的接口，真实低比特吞吐、用户并发、后端支持未证。`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#量化前可以训练-gauge而不改写原-objective)新增与原 PTQ/等价坐标变换并列的训练路径，保留旧 checkpoint 不重训时的原方案。

### [T-Rex: Task-Adaptive Spatial Representation Extraction for Robotic Manipulation with Vision-Language Models](https://arxiv.org/html/2506.19498v1)

v1 §3、§4/Table 2：从语言约束确定每个实体用位置点、方向向量或 6D pose，专用 extractor 生成表示供动作规划。固定简单点更快但漏掉方位或姿态所需信息：作者消融的成功率/平均时间为完整版 60.7%/45.5s，固定简单点 30.7%/33.6s，固定视觉语言点/向量 55.0%/47.9s，三个种子。混合任务 Table 1 仍仅 2/10；成功允许范围、执行条件和硬件不扩展到真实环境安全保证。仅报告。

### [NaviAgent: Bilevel Planning on Tool Dependency Graphs for Function Calling](https://arxiv.org/html/2506.19500v1)

v1 §3–4/Table 2：schema/历史调用和统计共同定义图边及表示；Navigator 推荐路径，Decider 保留观测后执行、重找或结束的决定。API-Bank 和 ToolBench 的执行环境是模拟，TSR 用 LLM judge 对照目标，Steps 只统计完成任务的 LLM 调用。ToolBench Qwen2.5-14B 的 Decider 31.2 → 加 heuristic 36.4 TSR（4.36→4.34 steps），并非所有分组指标同向：Qwen2.5-32B hard TCR 90.5→80.0。未测真实服务尾延迟或权限副作用；图边推荐不替代权限和真实回执。仅报告。

### [Breaking Barriers: Do Reinforcement Post Training Gains Transfer To Unseen Domains?](https://arxiv.org/html/2506.19733v1)

v1 [§3–4/Figs. 2–4](https://arxiv.org/html/2506.19733v1#S3)：先比较公开 RPT/基座，再用同一个 DeepSeek-R1-Distill-Qwen-1.5B 及相同 GRPO 设置，分别在数学、代码、一般推理的单域数据介入；每域 1 epoch、batch 64、context 8,192、8×80GB H100。领域不是独立解释变量，数据、答案判定与 reward 可验证性也变化。数学→代码的受测迁移强于反向，但一般域任务出现下降，且 General-RPT 在其域内也可能退步；不是“绝不跨域”，更不能把模型没见过领域归因于训练全程无数据。只收验收需分域这一证据，不外推其他模型、预算或上线指标。

### [SRFT: A Single-Stage Method with Supervised and Reinforcement Fine-Tuning for Reasoning](https://arxiv.org/html/2506.19767v1)

v1 §3 Eqs. 8, 12–13 / §4 的主结果与权重消融：将示范监督/示范奖励和在策略 rollout 奖励放入同一训练阶段；针对示范与正例 rollout 计算不同的 stop-gradient 熵权重，不是所有样本共同增减权重。过滤后的 OpenR1-Math-46k-8192 同时提供示范、题目和验算目标。Qwen2.5-Math 表中完整方法五项均分 59.1，分别拿掉两个动态权重是 55.1/56.2；AIME24 和 AMC 是 avg@32，其余 pass@1，不将异质均分称为统一 pass@1。不能从熵未过快衰减推出能力边界必然扩张或同计算成本下优于所有 SFT→RL；只报告。

### [Scaling Speculative Decoding with Lookahead Reasoning](https://arxiv.org/html/2506.19830v1)

v1 [§3](https://arxiv.org/html/2506.19830v1#S3)中小模型前视多个步骤，target 对各预设 prefix 并行扩写，judge 对应比较语义而非接受 token ID；验证失败采用 target 替代步骤，依赖被否决 prefix 的后续候选不自动提交。常规 token speculation 可以置于这些生成分支内部；它的 exact 性不会传到外层步骤语义选择。分析假定两个层级的效率/接受率及并行容量等条件，不是简单将独立峰值速度相乘。

[§4/Tables 1–2](https://arxiv.org/html/2506.19830v1#S4)：vLLM 0.8.3，同系列 32B target 两卡 H100 TP、小 draft（1.5B 或 1.7B）与默认 Qwen2.5-7B judge 各一 H100。Table 1 的 DeepSeek GSM8K hybrid 2.11×、token-only 1.39×、step-only 1.71× 均相对 respective target AR；差异不是等 GPU 总预算，表内没独报 hybrid 准确率。Qwen3 GPQA 单 step 1.04×；Table 2 较宽松 embedding 阈值提升接受但导致质量降，judge 不是正确性 oracle。精度、和公开服务可比的并发/SLO 未核验。`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#semantic-draft-仍需要唯一-commit-boundary)已把多候选语义仲裁和唯一提交明确分开；严格分布路径另由同章 exact acceptance 定义。这里增加的是作者的组合实证，不改既有稳定合同。

### [Unified Vision-Language-Action Model](https://arxiv.org/html/2506.19850v1)

Wang 等，精确 v1 §3/§4 Tables 4–6；不是同名的 latent-action UniVLA。由 Emu3 视觉语言 checkpoint 初始化，把图像、指令和动作表示为离散序列；先用 622K 机器人视频根据指令/观察预测后续视觉 token，再在交织历史上仅优化动作 token。Table 4 单比动作后训练反退（LIBERO 48.5→43.9），视觉时序加指令组上升到 94.2；Table 6 单独增加视觉预测、无需先做 world post-train 也达 88.7，更长历史不单调。A100/B192、8k steps 的报告是对应实验，不是实机实时保证。把指令当宽粒度动作条件不证明因果识别、物理可达或任意本体稳健；仅报告。

### [ManiGaussian++: General Robotic Bimanual Manipulation with Hierarchical Gaussian World Model](https://arxiv.org/html/2506.19842v1)

v1 §3–4/Tables 1–2：角色和任务对象有独立的 Gaussian 实例身份，先预测稳定臂变化，再用这份场景条件预测执行臂影响。视觉预测用采取双臂动作后的多视角图像监督，并非在线直接观察到正确物理状态；动作头仍行为克隆。Table 1 仿真 100 demonstrations/task、25 episodes；实机两台 UR5e、训练多视角、推理单视角，少量示教和测试，非与仿真同人口。层级场景作用机制和错角色的风险有局部意义，不推出稳定控制、闭环因果或通用安全。仅报告。

### [JoyAgents-R1: Joint Evolution Dynamics for Versatile Multi-LLM Agents with Reinforcement Learning](https://arxiv.org/html/2506.19846v1)

使用当天精确 v1，后来重命名的同 ID 稿不参与首发。§3–4/Table 2 以节点下的轨迹组采样估计共享回报方差，优先更新 top-K agent，并把轨迹效率读数用于记忆筛选。作者对比了全部更新、无效率 reward 和无 memory；被选节点方差是更新优先代理，不验证实际边际因果贡献、收敛或均衡。轮数下降也未计所有采样和各个模型的驻留/反向计算；局部自建任务与同提示单 Agent 基线不是同资源对照。仅报告。

### [ScaleCap: Inference-Time Scalable Image Captioning via Dual-Modality Debiasing](https://arxiv.org/html/2506.19848v1)

v1 §2–3/Table 1、Fig. 5：针对同一图像用额外问答补充内容，再以对照打分处理句子偏差；花费发生在标注生成阶段。固定下游训练架构和最后 instruction 数据，交换到 450K 的不同中间训练集；Qwen2.5-7B 等局部收益不控制各训练集的原图分布、teacher 及生成成本。图文任务成功与自动评分不是逐事实忠实保证，标注前的更多生成也不证明线上更快。仅报告。

### [Radial Attention: Sparse Attention with Energy Decay for Long Video Generation](https://arxiv.org/html/2506.19852v1)

v1 §3 和 §4，非停查项目作者的静态 attention mask：时间距离越远，允许注意的空间邻域越窄，理论计算依赖层级掩码而非质量本身的单调性。只采用 Mochi 1 的 Table 2：331 frames 稠密基线 302s，Radial 185s（表中 1.63×），Vision Reward 0.095→0.110 但并非所有竞争基线都更慢（同表 SANA 166s）；4× 和模型默认长度是另组。LoRA、掩码实现与数据/clip 选择都进入成本；训练稀疏与生成墙钟不同，未核相同模型配置下的多租户并发/SLO 和生产兼容。仅报告。

### [Introduction to Techniques Used in Seed1.6](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)

2025-06-25 官译/中文技术博客同一系列披露，读“动态思考能力”及[作者原表图](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymcbm2sp1.png)。Full 每次触发，No 不触发显式 CoT，Ada 由输入决定；仅支持该模型/模式的局部结果。MMLU Ada 为 37% 触发、417 CoT tokens、91.0 分，Full 为 100%、719、92.2；MMLU-Pro 为 70% / 1,535 / 86.4 对 100% / 2,518 / 86.1。BeyondAIME Ada 仍为 100% 触发，61.3/12,530；NoCoT 37.0/0。表反例不应改写成所有任务不掉分，跨题触发率也不是校准的逐题难度估计。

这里采用的是与 05-20 已审的通用 [AdaCoT 方法](https://arxiv.org/html/2505.11896v1)不同的 **Seed1.6 实际披露事件**，不重复申报 selective loss masking 等论文机制，不从版本名 `250615` 倒填公开日。服务硬件、精度、batch/concurrency、提示细节与端到端 SLO 未披露；没有把 token 减少换算成墙钟或把外部模型的不同比较协议混成统一排名。仅报告。

## 5. 缺口与下一步

无尚可执行的本窗实例。本窗终态保留项：[Anthropic Research](https://www.anthropic.com/research)、[Meta Research](https://ai.meta.com/research/)缺可界定目标日后段的研究目录；[智谱](https://www.zhipuai.cn/zh/research)、[百度](https://ernie.baidu.com/blog/zh/)、[小米](https://mimo.xiaomi.com/)、[MiniMax](https://www.minimax.io/blog)缺可回验的本窗全段旧目录；历史快照和具名先后界的实际可见范围见[来源记录](../_sources/daily-20250626/DISCOVERY.md#每日机构与定点补检实际范围)。取得官方当日目录、可定日 RSS/作者发布或具名新原文时，只对相关机构定点重开。上述缺口不用于正面证据，不进入 Books，不支撑无遗漏或性能/安全保证。

按用户要求停止的固定来源和指定 OpenReview 原件不在续跑范围，只有用户明确解除才重开；不查询替代入口或用其他来源绕过。日期界外发现不移入本窗。

## 6. 复核

复核者：`/root`（非日报作者；Books 写后另由非书稿写入者 `/root/day_20250626` 完成）
结论：通过

整日复核对回当日原榜 SHA-256 `894c0f7e…` 与前后镜像、全部 21 个 arXiv 精确 v1 和 1 个 Seed 首方披露的关键机制、评价、适用边界和处置。纠正了低资源 ICL 的困惑度方向及 SRFT 表格定位；对转译、GPU 预算、时延、上线安全和相似概念不作升级。复核 DaMO v2 的正式撤回与 v1 页面「较新版本撤回」差别，未采用 v2 且 Books 无依赖；检查 Meta-Reasoner 行政修订、TrainVerify、MCP-Zero 及稀疏注意力替换件的原始判据，只采防御评价不采用测试载荷。普通排除按范围、同名机制与评价信号抽样：MemeMind、DiffRIS、Agentic Deep Research、KunLunBaizeRAG、SimBelief、Bind-Your-Avatar；另看机构发布 Gemini CLI 与浏览范围。未遍历其余宽榜或重跑别日。

书稿写后者实际检查 Ch21/Ch28 段落与相邻论证，精确 v1 的机制、反例和限制，两项通过；写后时记录 Ch21 SHA-256 `976f51712a4704a24aa21348ab5a74f1db1e56a2741fd456423fd1f40c1ed0b4`、Ch28 `7807a82474a1749765234ac79338e818d5abb16b642f4cb9390bb5cd33b8d396`。整日同时读回实际两段。V3 校验只覆盖结构与一致性。
