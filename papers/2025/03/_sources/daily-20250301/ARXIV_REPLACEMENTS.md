# 2025-03-01 Daily：arXiv Replacement 作者筛选

**范围与状态：** 仅 #532–870（339 个不同 arXiv ID），窗口为 2025-02-28 北京时间。以下为待非作者校准的作者判断，不是日报、不判 Books，不表示独立通过。

[官方 CS 历史榜](https://web.archive.org/web/20250228133038id_/https://arxiv.org/list/cs/new)题头为 Friday, 28 February 2025。使用固定 HTML `/tmp/asd-20250228-cs-official.html` 和题摘/Comments `/tmp/asd-20250228-cs-identity.json`；原件哈希、公告日期及区间见 [同日独立原榜核对](INDEPENDENT.md#公告日期与原页恢复)。本批 2026-12-02 北京时间自 #532 顺序浏览标题至该页 #870，以 [主题入口](ARXIV_DISCOVERY.md#有界主题)收窄到模型、训练与推理、生成与世界模型、Agent 及评估；不把 339 条或标题线索数当作题摘/正文审阅数。不访问 New、Catchup、混元或旧 Weekly。

Replacement 是当窗公告事件，不是 v1 首公开，也不等于实质修订。以下版本对按榜位绑定同一家族，结合版本 history 与既有公告日程取本批相邻的旧版和新版；提交时间不当公开时间，不拿后续 arXiv/出版版代替。当修订内容可能已在其他作者原件先公开时，另核该**具体增量**，不把首次 arXiv 刷新当增量首公开。

## PRE：首批正反校准

| 榜位 / 精确原件 | 初判 | 请独核的实质差额 |
| --- | --- | --- |
| #609 BoA [v1](https://arxiv.org/html/2406.13474v1) → [v2](https://arxiv.org/html/2406.13474v2) | 拟入审，修订不重复评分；`INFER-TENSORRT-LLM` | v1 已有回传无关的 attention-aware Hessian 和低比特权重量化；v2 §3.3、§4.2–4.3、表 2/4/6 新检验并行校准成本、先做旋转等变换再优化整数赋值、以及联合权重/激活量化。拟采用的是这些选择的适用性，不是把 Hessian 机制重收。 |
| #673 PMPD [v1](https://arxiv.org/html/2410.13461v1) → [v2](https://arxiv.org/html/2410.13461v2) | 拟入审，修订不重复评分；`INFER-DECODE` | v1 已有高精度 prefill 与分段降低 decode 权重位宽。v2 新增显式交叉位宽/误差、较大模型和 GPU 端到端延迟（附录 A.2–A.4）；需要区分答案一致性、kernel 加速和端到端估计，核查多位宽权重的存储代价。 |
| #630 ThinK [v2](https://arxiv.org/html/2407.21018v2) → [v3](https://arxiv.org/html/2407.21018v3) | 拟入审，修订不重复评分；`INFER-KV-CACHE`；核早件 | 通道裁剪及与 token eviction 联用不是本窗机制；v3 附录 E–G 新增无 token eviction 的裁剪对照、TTFT/TPOT/吞吐和 SVD 对比。拟核何时少存 K 能实际减少 decode 时耗、何时会牺牲 prefill 延迟或质量。 |
| #664 RoPE [v1](https://arxiv.org/html/2410.06205v1) → [v2](https://arxiv.org/html/2410.06205v2) | 拟入审，修订不重复评分；`MODEL-POSITION-ENCODING`；核早件 | v1 的频率使用观察基于 Gemma 7B。v2 新增 Llama 3.1 8B 的频率分工检查，用于判断是单 checkpoint 偶然现象还是至少能跨这两家模型复见；需区分观察、受控干预和通用命题。 |
| #638 PAB [v2](https://arxiv.org/html/2408.12588v2) → [v3](https://arxiv.org/html/2408.12588v3) | 常规排除 | 两版段落、章节、公式行和表/图注规范化文本一致；U 形变化、按注意力类型跨步广播和序列并行在 v2 都已存在。不能凭 ICLR Comments 或实时生成结果重复计入。 |
| #567 Universal Physics Transformers（2402.12365）、#866 COVID-19 Severity（2502.16622）、#870 RetinaRegen（2502.19153） | 代表性范围排除 | 分别是物理场神经算子、胸片疾病分级、眼底图像复原；本窗不由 Transformer/生成命名绕入暂缓的领域工作，未做全文版本比较。 |
| #726 Simple Guidance Mechanisms for Discrete Diffusion Models（2412.10193）及下文其他安全身份项 | 仅身份 | 不查超出授权的安全/双用途内容，不对其修订作正面采用或全量覆盖结论。 |

独立校准先看拟入审的增量是否已经存在于紧邻前版或可证更早的同核作者稿、与同日新贡献是否混计，再抽检常规排除。后续证据可以先补原件，但本文件不代签 PRE 或 POST。

## 优先项：修订证据

以下是对本窗 arXiv 版本对的作者证据，重要修订不重复评分。实验是作者所报，没有复现；与已知前版/会稿的区分见下。正文对照优先用精确版本 HTML，按段、公式行、表行和图注抽取差异后读相关上下文；不把规范化文本相同称作 PDF 或外链字节一致。

| 榜位 / 原件 | 处理与证据边界 |
| --- | --- |
| #770 NSA [v1](https://arxiv.org/html/2502.11089v1#S3.SS3) → [v2](https://arxiv.org/html/2502.11089v2#S3.SS3) | **拟收，算法规格纠错**（`MODEL-LONG-CONTEXT`）。§3.3 的式 (7) 把完整压缩块从仅 `i>=1` 改为含首块的 `i>=0`，式 (8) 下方的分数维度随之加 1；式 (9) 聚合位置从 `(l'/d)j+m+n` 改为 `(l'/d)j-m-n`。当压缩有重叠且阻塞划分不同，式 (9) 会改变进入 selection Top-K 的块分数，例如 `l=l'=4,d=2,j=2` 时前版用索引 4–6，后版用 2–4；不是变量重命名。三个分支、式 (10) 的 GQA 组内汇总、性能结论没有改成新机制。v2 式 (7) 后 `K_cmp` 张量形状仍沿用未加 1 的说明，式 (9) 对边界越界索引的处理未明示；仅采用式差与所需契约，不宣称已验证参考 kernel 或给出边界实现。 |
| #609 BoA | **拟收，新增量化成本和质量对照**。v1 §3.2 已提出 head 间并行，v2 §3.3 表 2 才给并行开关计时，7B 从 27.75h 到 0.961h；这是校准/量化处理时间，非 serving。v2 §4.1–4.3 在 1×H100 80GB 用 WikiText-2 128×2048 校准，在同一 SpinQuant 变换的 LLaMA2-7B W2A4KV4 下，表 6 WikiText-2 PPL 从 GPTQ 的 24.29 到 BoA 的 11.80，八项 zero-shot 均值 37.54→47.14（FP16 67.13）。支持极低位宽时旋转后仍有整数赋值的质量空间；不证明恢复全精度、不测部署延迟，也不把表 2 当完整旋转+量化流水线耗时。 |
| #673 PMPD | **技术差额成立，首公开待核**。v2 表 4 给同一 Vicuna-7B 的 prefill/decode 2/2、3/2、2/3 位配置，MT-Bench ROUGE-L（以 FP16 输出为参考）为 18.3/28.1/22.2；保持 decode 2-bit 时高精度 prefill 效果较强，非回答正确率。表 5 增测 Llama3-8B、LongChat-13B 静态方案，部分任务仍落后固定 3-bit。附录 A.4 表 6 RTX 4090/Vicuna-7B 相较 FP16 为 3.36×，固定高位 baseline 为 3.05×，同基线相除约 1.10×；A.4 没独立披露负载、并发、计时/汇总细节，不拿 §5 线性层 batch=1 kernel 加权结果或 NPU 仿真填补。作者用 Any-Precision nested weights，而非同时驻留多套完整权重；不外推通用推理 SLO。 |
| #630 ThinK | **技术差额成立，首公开待核**。v3 附录 E 表 9 的 LLaMA-3-8B-Instruct / Mistral-7B-Instruct-v0.2 LongBench 证明直接裁剪 K 通道 40% 的任务均值接近未裁剪，并非所有子任务等价。附录 F 表 10–11 LLaMA-2-7B、160/338 输入/输出长度、KIVI(4/4)、报告 batch=300 的合成负载，裁剪 40% 后内存 61.7→53.3 GB、TTFT 7.0→10.4 ms、TPOT 0.27→0.25 ms/token、吞吐 5168→5518 tokens/s；附录未分开说明表 10/11 的硬件或计时如何归一，不解读成单请求延迟或等 SLO。附录 G 表 12 是同报告压缩率下和 SVD 方案的质量对照，不是 kernel 成本对照。 |
| #664 RoPE | **技术差额成立，首公开待核**。v2 附录 C 图 10–11 在 GQA、较长训练上下文的 Llama 3.1 8B 发现 Q/K 低频范围范数偏大、V 对照无同类模式，并在末层一个组见高频使用突出的对角 head，扩大 v1 Gemma 7B 观察适用范围。对该 Llama checkpoint 主要为观察性证据；不证明低频一定表示语义，也不能仅据激活范数选择部署时 RoPE base。 |
| #650 Optimal Memorization [v1](https://arxiv.org/html/2409.17677v1) → [v2](https://arxiv.org/html/2409.17677v2) | **技术差额成立，首公开待核**（`WORLDVIEW-TRANSFORMER`）。主阶数 v1 已有。v2 附录 F 在标签一致、输入可分且维度和范围受约束的构造中，给出每参数约 `N^ε` 位时约 `N^(1−ε)` 的参数上界（忽略对数，`0<=ε<=1/2`）；说明不能把近平方根的参数数与固定参数精度分开解释。附录 H 用截断到 8 token 的 MultiNLI/IMDb 对简化 uniform-attention + FFN 测近零训练损失；这是训练集记忆，不是正常 LM 泛化或部署低比特 PTQ 保证。 |
| #680 PyramidDrop [v1](https://arxiv.org/html/2410.17247v1) → [v2](https://arxiv.org/html/2410.17247v2) | **拟收，扩展到视频并量化过早裁剪边界**（`MULTIMODAL-REPRESENTATION`）。v1 已有分层裁剪、LLaVA 图像与 OCR 对照。v2 §4.2–4.3 表 6/8 在 Video-LLaVA/TGIF+MSVD+MSRVTT 增加推理 FLOPs 和训练时耗对照；表 8 中 183→132 GPU-h，三集 GPT 评估的均值准确率 58.1→57.9，不代表统计等效或实际推理加速。附录 B 表 9 的 stage sweep 显示增加 stage 并提前裁剪会伤 TextVQA、SEED 等，保留浅层视觉容量比盲目增加压缩节奏更要紧；不能外推到长视频时序定位。 |
| #705 Bag of Design Choices [v1](https://arxiv.org/html/2411.10781v1) → [v2](https://arxiv.org/html/2411.10781v2) | **拟收，限定 MGT 策略能否迁移到 AR**（`MULTIMODAL-GENERATIVE-PARADIGMS`）。v1 已有 MGT 的噪声/差分/加速选项。v2 另给 Meissonic 的组合性评估（表 4–5）及 §9.11 表 18/19：可不依赖 inversion operator 的 noise regularization、differential sampling 在 LlamaGen-512 GenEval 均值从 9.55% 分别到 10.40%、10.81%；masked Z-Sampling 按该形式不能直接搬到 AR。传统指标的样本覆盖 Recall 反而略降（256 设置 0.215→0.207/0.206），不能宣称统一提升或生产上更快。 |
| #712 MALT [v1](https://arxiv.org/html/2412.01928v1) → [v2](https://arxiv.org/html/2412.01928v2) | **拟收，训练角色替换和双向失败证据**（`AGENT-MULTI-AGENT`）。树采样、结果回传、角色后训练均非新。v1 明说 ablation 后补；v2 §5.3–5.4 图 3–4/表 2–3 区分纠错和改坏、单独替换训练角色与移除角色。Llama 3.1 8B、MV@3、MATH，作者报全训练 57.25%，仅换回未训练生成器 54.25%；无 MV 的结果与纯推理多代理接近。抽样子集四轮、同检查点/同任务族；GPT-4 逐步评级不是独立正确性证明，且不证明各角色在等 token/延迟预算下普遍获益。 |
| #663 AgentSquare [v2](https://arxiv.org/html/2410.06153v2) → [v3](https://arxiv.org/html/2410.06153v3) | **拟收窄入审**（`AGENT-WORKFLOW`）。v2 图 5 仅在随机组合模块的 agent 上对预测值和真值；v3 附录图 A.15 增实际动态搜索所得的 agent，对代理评分移到优化器选择后的输入分布给直接样本，不将新模块图或六榜旧结果算新机制。[精确 PDF p.19](https://arxiv.org/pdf/2410.06153v3#page=19) 六任务、GPT-3.5/GPT-4o 的动态点多在对角线附近，但未报告这批点的完整选择规则和任务级估计误差；不识别被剪去的好配置，不保证预算约束下搜索最优。 |

**会稿日期重开点。** #673 [ICLR 会稿/原件](https://openreview.net/pdf?id=OVxmpus9NA)、#630 [OpenReview 主题](https://openreview.net/forum?id=n0OtGl6VGb)、#664 [OpenReview 主题](https://openreview.net/forum?id=GtvuNrk58a)、#650 [OpenReview 带附件会稿](https://openreview.net/notes/edits/attachment?id=gOXuyxeEL7&name=pdf)是具体早件信号，不是早于本窗的上线凭证。#673/#630/#664 的公开主题或历史编辑查询给验证提示/403，未尝试绕过。需公开带时间的早版 PDF 或作者公开答辩/仓库快照，逐一核 A.2–A.4、E–G、Llama 附录 C、有限精度与实验附录；若早件已含相同实质差额，按早次事件关闭本窗的重发，不采用为确定的当日候选，当前也不据此报零命中。#712 [ICML OpenReview 稿](https://openreview.net/pdf?id=mFMfaB4LNY)为版本线索，当前稿不能单独确定图 3–4/表 2–3 的早期公开日；早于当窗的有日期同证据会改判。

## 优先项：常规排除和安全隔离

| 榜位 / 版本对 | 为什么不按本窗实质修订收录 |
| --- | --- |
| #638 PAB v2→v3 | 见 PRE；实时视频生成不是本窗增量。 |
| #672 Probing-RAG [v1](https://arxiv.org/html/2410.13339v1) → [v2](https://arxiv.org/html/2410.13339v2) | 表 2–4、图 4 明确了 Gemma-2b，旧版已有选择性检索及 QA 与门控对照。新增 §4.3 图 5 在其构造数据的 500 个测试样本，用两个表现最佳位置的 logits 画 KDE，显示两类在该投影较少重叠，不是新的 QA 成功/调用预算对照，也不能证明跨模型或域外门控有效。保留“图新增、设计判断不变”的抽检样本。 |
| #700 RALA [v3](https://arxiv.org/html/2411.07635v3) → [v4](https://arxiv.org/html/2411.07635v4) | 正文段、公式行、表行及图注一致；线性注意力低秩瓶颈和 rank augmentation 已在 v3，CVPR Comments 不重计。 |
| #707 Are Transformers Truly Foundational for Robotics? [v1](https://arxiv.org/pdf/2411.16917v1) → [v2](https://arxiv.org/pdf/2411.16917v2) | 两个精确版本 HTML 404，改读 PDF。增加训练/仿真成本、压缩和具身自治局限的论述与引用，未见等任务、等算力或闭环干预的新增实验，也没有验证足以替代 Transformer 的架构；不把观点争论当设计反证。 |
| #745 Dreamweaver [v2](https://arxiv.org/html/2501.14174v2) → [v3](https://arxiv.org/html/2501.14174v3) | 改题名和部分表述/引用，明确 slots 初始化；对象/属性分解、未来帧目标和属性重组评价原有，无新的动态状态或行动条件。后续 v4 提交于周五 UTC，不能代这张榜的 v3。 |
| #771 AutoRegEmbed [v1](https://arxiv.org/html/2502.11401v1) → [v2](https://arxiv.org/html/2502.11401v2) | 引言增加预训练解码模型背景和引用，压缩/条件分布对齐目标及检索/语义评估未变。 |
| #775 Olympiad Inequalities [v2](https://arxiv.org/html/2502.13834v2) → [v3](https://arxiv.org/html/2502.13834v3) | 本窗 v3 正文抽取差额只见致谢与资助；符号缩放、模型重写及证明搜索证据已在 v2。不拿 v1→v2 或 ICLR Comments 作为本窗变化。 |
| #778 SuperGPQA [v1](https://arxiv.org/html/2502.14739v1) → [v2](https://arxiv.org/html/2502.14739v2) | 正文文本变化集中在贡献者、机构及名录顺序；285 学科、人机过滤流程及结果表未变；不是新的评估分布证据。 |
| #782 PAPI [v1](https://arxiv.org/html/2502.15470v1) → [v2](https://arxiv.org/html/2502.15470v2) | 正文抽取一致；随 decode 的动态并行度选择 PIM/计算单元已经在 v1。ASPLOS 题注、PDF 大小不作为性能变化。 |
| #788 DPTS [v1](https://arxiv.org/html/2502.16235v1) → [v2](https://arxiv.org/html/2502.16235v2) | 摘要删随稿代码说明；分支 KV 管理、搜索转换和数学评估未见变化，不能把旧的 2–4× 当本窗端到端加速。 |
| #796 LongAttn [v1](https://arxiv.org/html/2502.16860v1) → [v2](https://arxiv.org/html/2502.16860v2) | 将跨数据量实验描述移位并修表号；长程依赖分量、均匀度与数据/评测结论不变。 |
| #797 LLM-QE [v1](https://arxiv.org/html/2502.17057v1) → [v2](https://arxiv.org/html/2502.17057v2) | 正文抽取一致；排序奖励与答案奖励如何抑制冗余扩展已有，未见新的 reward hacking 或稠密检索边界。 |
| #818 ANPMI [v1](https://arxiv.org/html/2502.18798v1) → [v2](https://arxiv.org/html/2502.18798v2) | 正文抽取一致；对多选答案先验作归一化是旧机制，本窗不能拿 2026 年 v4 的内容补成增量。 |
| #832 DeltaBench [v1](https://arxiv.org/html/2502.19361v1) → [v2](https://arxiv.org/html/2502.19361v2) | 确有内容变化：§3.5 表 2 加 Doubao-1.5-Pro/Qwen2.5-Max 两行，同指标均值 F1 为 37.00/29.54。分段标注、PRM 与 critic 的测量、随长度的差别、弱自评及 GPT-4-turbo-128k 领先结论在 v1 已有，新增两行未引入新对照条件、反例或颠覆该判断。仅名单扩充，非按评测类一概排除。 |

安全材料处置只依据榜位、ID 和题名。#726 的题摘字段随优先编号被抽出，发现混合用途后停止，不作贡献判断；不打开这些条目的精确版本或附件，不查攻击、复现或绕限制。榜单身份：#551 `2309.02926` Demystifying RCE Vulnerabilities in LLM-Integrated Apps；#590 `2405.05930` Trustworthy AI-Generative Content for Intelligent Network Service；#601 `2405.20681` No Free Lunch Theorem for Privacy-Preserving LLM Inference；#605 `2406.08772` MMFakeBench；#608 `2406.12030` SPA-VL；#618 `2407.00075` Logicbreaks；#627 `2407.16233` Algebraic Adversarial Attacks on Integrated Gradients；#637 `2408.11843` Identifying and Mitigating Social Bias Knowledge in Language Models；#646 `2409.13156` RRM；#674 `2410.13910` Mitigating the Backdoor Effect for Multi-Task Model Merging via Safety-Aware Subspace；#676 `2410.14676` SudoLM；#683 `2410.19933` Enhancing Safety in Reinforcement Learning with Human Feedback；#687 `2410.22725` VerifyPrompt；#698 `2411.06899` LongSafety；#720 `2412.07140` FIRE；#726 `2412.10193` Simple Guidance Mechanisms for Discrete Diffusion Models（混合用途，未继续打开精确版本、正文或附属材料）；#733 `2412.16382` EMPRA；#744 `2501.13952` The Dual-use Dilemma in LLMs；#752 `2502.05087` Mitigating Unintended Memorization with LoRA in Federated Learning for LLMs；#756 `2502.06374` Hyperparameters in Score-Based Membership Inference Attacks；#761 `2502.08079` MAA；#773 `2502.12659` The Hidden Risks of Large Reasoning Models: A Safety Assessment of R1；#774 `2502.12893` H-CoT；#780 `2502.15097` LUME；#811 `2502.18290` Stealthy Backdoor Attack in Self-Supervised Learning Vision Encoders for Large Vision Language Models；#817 `2502.18770` Reward Shaping to Mitigate Reward Hacking in RLHF；#827 `2502.19257` Poster: Long PHP webshell files detection based on sliding window attention。安全/双用途批次受本次授权限制，不判断正文是否有纠错，不用作候选、Books 或无遗漏保证。

## 同主题查漏：明确的差额与边界

| 榜位 / 原件 | 作者判断 |
| --- | --- |
| #595 Not All Language Model Features Are One-Dimensionally Linear [v2](https://arxiv.org/html/2405.14860v2) → [v3](https://arxiv.org/html/2405.14860v3) | **技术差额成立，核早件**（`WORLDVIEW-REPRESENTATION`）。v2 已有手工拟合的环形干预。v3 §5.2 图 8 用 SAE 聚类中发现的平面干预 Mistral 7B 星期任务；同层效果略弱于专门拟合，偏移到第 6 层时 SAE 平面比第 8 层拟合的探针更有效。扩大从“可用人工平面改变输出”到“无监督发现的相关平面也能干预”的支持，不证明所有特征非一维。[ICLR 当前会稿](https://openreview.net/pdf/13cb3fdf22edd79dbecf192eb0f0fb96496590f7.pdf)不足以给 §5.2 首公开时间。 |
| #611 CodeRAG-Bench [v1](https://arxiv.org/html/2406.14497v1) → [v2](https://arxiv.org/html/2406.14497v2) | **拟收，归因边界**（`AGENT-RAG`）。v1 已有 canonical/oracle vs 无检索、chunking、不同检索源，GPT-4 的 SWE-bench Lite 加 oracle 无改善。v2 §3.3 表 5 增 GPT-4o 下同模型 oracle 对照和 ODEX-hard（20 个最低频库），可区分生成器能力上限与找资料质量，提醒常见库上的无收益不能直接推广。只采用同稿同模型条件对照，不比较 v1 旧 GPT-4 与 v2 GPT-4o 的提升作检索收益；oracle 不保证实际检索可达到。 |
| #619 MMEvalPro [v1](https://arxiv.org/html/2407.00468v1) → [v2](https://arxiv.org/html/2407.00468v2) | **常规排除，补量化但未改设计选择。** v1 已有 no-image 对照和图像不必要的失效机理。v2 §2 表 1 给三种既有数据集中“图像不必要”比例（例如 ScienceQA 43.08%、MathVista 5.37%），未加独立的分层随机干预确定该比例如何推高分数；可用于限定本数据集现象，但不把旧的错因和基准重收。 |
| #621 On Speeding Up Language Model Evaluation [v2](https://arxiv.org/html/2407.06172v2) → [v3](https://arxiv.org/html/2407.06172v3) | **技术差额成立，核早件**（`PLATFORM-EVALUATION-SYSTEM`）。v2 已有 UCB-E、低秩补分和调用预算曲线；v3 图 1 给两算法自身开销 2.4s / 142.6s，附录 B 给不放回抽样浓缩论证。要按测试代价及名次间隔选择是否用低秩预测，不能把少发模型调用当总时延等比减少。[ICLR 当前会稿](https://openreview.net/pdf?id=3cvwO5DBZn)含相同开销，缺这组数据的可公开早版日期。 |
| #679 ETHIC [v1](https://arxiv.org/html/2410.16848v1) → [v2](https://arxiv.org/html/2410.16848v2) | **拟收窄入审**（`PLATFORM-EVALUATION-SYSTEM`）。旧版已有信息覆盖率和位置的评价，v2 §5.4 表 4/附录 F 将回忆 n-gram 重复与摘要片段重复单列为失败机制；评价用总分和输入覆盖率时仍应单量输出退化。表 4 是在该 benchmark 的描述性测量，没有匹配不同覆盖率的重复率干预，不能归因高覆盖本身导致退化。 |
| #714 Reducing Tool Hallucination [v1](https://arxiv.org/html/2412.04141v1) → [v2](https://arxiv.org/html/2412.04141v2) | **拟收窄入审**（`AGENT-TOOL-CALLING`）。v1 已有遗漏参数、工具不匹配、可靠通过和成本指标，v2 §4.4 图 7/8 增规模对照：Llama 3.1 侧 1k→5k 训练数据提升可靠通过率但未持续减少工具/答案幻觉；Qwen2.5 侧固定 5k 的模型规模对照则同时下降。两组不是同一因素实验，不推断大模型总能可靠调用；独立保留工具失效指标不从成功率逆推。 |
| #740 Physics-IQ [v2](https://arxiv.org/html/2501.09038v2) → [v3](https://arxiv.org/html/2501.09038v3) | **实质纠错，有更早原件信号，暂不当日重收**（`MULTIMODAL-WORLD-MODELS`）。表 1 的 real-take 基线和分数变了，VideoPoet multiframe 24.1→29.5、Lumiere 与 Runway 次序翻转，视觉逼真不等于物理推论的总体结论未变。作者仓库有 [fix 补丁](https://github.com/google-deepmind/physics-IQ-benchmark/commit/8241d417e5b739e7d16d7edd468d26a9e054837d.patch)及含相同 29.5、10.0 等新值的 [榜单补丁](https://github.com/google-deepmind/physics-IQ-benchmark/commit/0b041b84d1e7fb9d9752776175045ce49d276d8f.patch)，原 `Date` 分别是 2025-02-17 15:14:59 和 15:24:27 +0200。不要把 commit Date 当公开推送日期；可接受该公开仓库的 02-28 前 push/release/快照为归属证据。若无该证据，纠错数值仍是 v3 的作者结果，日期缺口独立记录。 |
| #854 High-dimensional Analysis of Knowledge Distillation [v1](https://arxiv.org/html/2410.18837v1) → [v2](https://arxiv.org/html/2410.18837v2) | **拟收，理论负边界**（`TRAIN-SFT`，蒸馏/目标数据）。v1 的过参最小范数线性回归存在更优 surrogate；v2 §3 的命题与附录 C.1 加欠参 `n>p` 的渐近风险比较：在论文协方差和生成假设下，真参数已达最优，不能靠偏置 surrogate 改善。证明收益不是将弱标签加入任意 regime 的定律；CIFAR-10 是有限示例，不能把线性假设外推到 LLM。 |

补充早件：#650 [ICLR 匿名附件](https://openreview.net/notes/edits/attachment?id=3rn5jborGq&name=pdf)已核有相同的有限位复杂度上界（附录 F）和 8-token MultiNLI/IMDb（附录 H），不是只靠相同题名猜早件。该附件未给公开 ACL/上线时间；定点重开需要该附件的公开修订时刻，而非重做定理比较或使用检索抓取日期。#595/#621 同样只需重开上述新增部分的早件日期，不重审其已知机制。

| 其余已判定的具名查漏 | 常规排除依据 |
| --- | --- |
| #622 InsightBench [v3](https://arxiv.org/html/2407.06423v3) / [v4](https://arxiv.org/html/2407.06423v4)；#641 Remove Symmetries [v2](https://arxiv.org/html/2408.15495v2) / [v3](https://arxiv.org/html/2408.15495v3)；#751 MaxInfo [v1](https://arxiv.org/html/2502.03183v1) / [v2](https://arxiv.org/html/2502.03183v2)；#805 LeanProgress [v1](https://arxiv.org/html/2502.17925v1) / [v2](https://arxiv.org/html/2502.17925v2) | 规范化正文一致，未见新评价条件、模型结构、选帧规则或证明搜索控制机制。 |
| #645 Oryx [v3](https://arxiv.org/html/2409.12961v3) / [v4](https://arxiv.org/html/2409.12961v4) | 长视频设置搬动、引用及标题，原生分辨率及长视频对照未变。 |
| #684 Generator Matching [v2](https://arxiv.org/html/2410.20587v2) / [v3](https://arxiv.org/html/2410.20587v3) | 限一般生成理论：条件路径采样的等价改写、相关工作和表述更新；生成元叠加、KFE 和 Bregman 目标的判断已有。研究范围外的专门应用不采用。 |
| #716 Liquid [v2](https://arxiv.org/html/2412.04332v2) / [v3](https://arxiv.org/html/2412.04332v3) | 改题名、概念图和若干基线/引用；共享离散词表、混训损失和规模规律的实质证据已有。 |
| #722 EMS [v1](https://arxiv.org/html/2412.08521v1) / [v2](https://arxiv.org/html/2412.08521v2) | 表 3、双 4090 延迟/OOM 和 32k 压力曲线前版已有；改 caption、强调限制，不能把不同最大 batch 的吞吐差当新等条件对照。 |
| #730 ReMoE [v1](https://arxiv.org/html/2412.14711v1) / [v2](https://arxiv.org/html/2412.14711v2)；#741 JSONSchemaBench [v2](https://arxiv.org/html/2501.10868v2) / [v3](https://arxiv.org/html/2501.10868v3) | 前者增加未来可结合 MoLoRA/PKM 等猜想而无验证；后者是标题/摘要措辞，schema 覆盖与受限解码基准未变。 |
| #795 Can Tensor Cores Benefit Memory-Bound Kernels? [v1](https://arxiv.org/html/2502.16851v1) / [v2](https://arxiv.org/html/2502.16851v2) | 对内存受限 kernel 的负结果相关，但 v2 只是实现描述的单词改写，不重收旧负结论。 |
| #799 Measuring Data Diversity [v2](https://arxiv.org/html/2502.17184v2) / [v3](https://arxiv.org/html/2502.17184v3) | 表 6/7 补明实际 runs 与随机样本例外，补充同来源样本质量假设和跨来源结果只作辅助；跨模型测量和两/三次汇总 v2 已存在，未见中心相关性反转；不据它断言等质量。不能用后续 v4 替代。 |
| #815 Alignment Objective of GRPO [v1](https://arxiv.org/html/2502.18548v1) / [v2](https://arxiv.org/html/2502.18548v2)；#820 Kanana [v1](https://arxiv.org/html/2502.18934v1) / [v2](https://arxiv.org/html/2502.18934v2) | 前者式 (3) 排版，GRPO 单问下将不依赖当前采样输出的 KL0 移出外层期望，未改目标；后者新增致谢，数据与双语效率证据原有。 |

### 第二轮查漏

| 榜位 / 原件 | 作者判断及停止位置 |
| --- | --- |
| #542 Preconditioned Score-based Generative Models [v2](https://arxiv.org/html/2302.06504v2) → [v3](https://arxiv.org/html/2302.06504v3) | **拟收窄入审**（`MULTIMODAL-GENERATIVE-PARADIGMS`）。保持稳态/终态分布的预条件框架已在 v2；v3 §6 表 4–6 给 IS、ImageNet64 与 COCO 64×64 图像生成的迁移对照。COCO 的同 NCSN++ 基线在 100 次迭代的 FID 464.48→19.57，2000 次为 12.41→11.76，支持短迭代的空间大、长迭代收益小；不是对所有现代采样器、端到端时延或条件生成一致性的保证。 |
| #552 Extended Reverse-Time SDE [v2](https://arxiv.org/html/2309.06169v2) → [v3](https://arxiv.org/html/2309.06169v3) | **常规排除，结论范围修正需独核。** v2 已有噪声尺度、离散误差和 ODE 低 NFE / 适度噪声高预算的对照；v3 §4.1 明确误差是一步预测误差，图 3 明示一阶求解器，并解释低误差与噪声校正的不同作用。对旧“快采样劣于 ODE”措辞应缩窄到其推导的条件，表 3–4 的分辨率对照不支持新的通用排序。不把 v3 的 stage 命名当新算法或把一步误差当最终 FID。 |
| #561 Word Boundary Information [v1](https://arxiv.org/html/2401.07923v1) → [v2](https://arxiv.org/html/2401.07923v2) | **拟收，跨语言反证边界**（`MODEL-TOKENIZER`）。v1 只测英语 encoder；v2 §4.1、表 2/6 新增形态相对丰富的芬兰语及多规模受控比较。新语种的词素切分改善不自动换算为所有下游任务增益，不再只从英语推断显式边界用途；不是对所有语言、decoder LLM 或 e2e 成本的结论。 |
| #566 Vanishing Feature [v3](https://arxiv.org/html/2402.05966v3) → [v4](https://arxiv.org/html/2402.05966v4) | **技术差额成立，核早件**（`WORLDVIEW-REPRESENTATION`）。v3 的 VGG/ResNet 前缀保留和剪枝统计修复已有；v4 附录 A.7 图 16 增 ConvNeXt-B 上 Wanda 后的 REPAIR，A.8 表 5 加 ViT 的 OT-acts 合并前缀保留。说明是否修复/保留早层，也能改变非原 VGG 体系的结果；不能外推 LLM。[PMLR 正式卷](https://proceedings.mlr.press/v280/) 2025-06-15 发布、3 月 24–27 日开会，不是本窗前证据；[OpenReview 会稿](https://openreview.net/pdf/c996b312dbae600062d133b3ccf0e3531b752396.pdf)已含 ConvNeXt 结果，仍需其实际公开日期。 |
| #593 Knowledge Localization [v1](https://arxiv.org/html/2405.14117v1) → [v2](https://arxiv.org/html/2405.14117v2) | **技术差额成立，核早件**（`WORLDVIEW-REPRESENTATION`）。原有 query-level 假设与模型编辑实验不重收；v2 附录 C.1 图 9 增跨 GPT-2/Llama2/Llama3 的一致性阈值扫描，检验“同一事实的表示定位不一致”是否只由二分阈值造成。仍只约束该事实与探针设置，不证明不存在稳定事实表示。[ICLR 会稿](https://openreview.net/pdf/5ba6c93b3d86457cb280523dd2a3b981d920fbb9.pdf#page=17)已核相同阈值扫描；缺有公开时间的精确版本。C.1 文字的分类不等号与 §2.1 的定义不一致，不采用具体占比。 |
| #657 Formation of Representations [v1](https://arxiv.org/html/2410.03006v1) → [v2](https://arxiv.org/html/2410.03006v2) | **常规排除。** 多项式对齐关系、主定理和权重衰减图已有。v2 附录 C.10 给已用图更全的图例，附录 D 给线性回归白化解释；非新规模/训练工况下的因果反证。 |
| #662 Training-free Diffusion Model Alignment [v1](https://arxiv.org/html/2410.05760v1) → [v2](https://arxiv.org/html/2410.05760v2) | **拟收窄入审**（`MULTIMODAL-GENERATIVE-PARADIGMS`）。v2 §4.3 图 4、附录 F 图 9/表 11 补同一任务把 reward 查询预算和执行时间分开对照：高质量的代理求解器在查询计数下更好、一步近似在时间受限时可反超；算力不能用 reward 次数替代。只核图像质量和计算口径，不采安全相关内容或外推到未测评价器。 |
| #681 FreCaS [v1](https://arxiv.org/html/2410.18410v1) → [v2](https://arxiv.org/html/2410.18410v2) | **拟收，比较替代路径**（`MULTIMODAL-GENERATIVE-PARADIGMS`）。v1 频率级联机制已有，v2 附录 D 表 4–6 加训练式高分辨率模型、先生成再超分和稳定性对照；仅 20 prompts×10 张的稳定性样本，逐 prompt 度量波动与总体 FID 区分。速度/画质不一致时保留权衡，不把跨骨干比较用于隔离单组件因果。 |
| #699 Continual Memorization / REMIX [v1](https://arxiv.org/html/2411.07175v1) → [v2](https://arxiv.org/html/2411.07175v2) | **拟收，正则化对照**（`TRAIN-DATA`）。旧版已有无关内容混入、Mistral 和多轮记忆。v2 表 4 加权重、行为正则；TriviaQA 所列四种 stage-2 设置均值 No Mixing/EWC/行为正则/REMIX 为 37.8/48.9/38.9/88.4。支持该配置下混入数据不等同于轻量正则，不证明对调好的同预算 EWC/蒸馏普遍占优；梯度方向图只作作者解释。 |
| #729 Evaluating Generative Models [v2](https://arxiv.org/html/2412.14340v2) → [v3](https://arxiv.org/html/2412.14340v3) | **拟收窄入审**（`PLATFORM-EVALUATION-SYSTEM`）。v2 已有信息论指标联系；v3 附录 B 补有限样本 bias 推导，附录 C 图 6 用错位二维高斯把样本量从 1 万推到 150 万检查 Density 的趋向，说明大样本并不保证该指标更能区分分布。CIFAR-10 近邻图只是疑似记忆审计样本，不是真实训练复制标签。 |
| #759 Enhance-A-Video [v2](https://arxiv.org/html/2502.07508v2) → [v3](https://arxiv.org/html/2502.07508v3) | **当窗论文规格纠错，排除新算法**（`MULTIMODAL-GENERATIVE-PARADIGMS`）。式 (7) 从 `τ*CFI` 改成 `(τ+F)*CFI`（下限仍为 1，`F` 是帧数）。若 `F=8, CFI=0.125, τ=1.1`，旧式回到 1 而新式 1.1375，式 (8) 输出残差改变。这是公式推论，不是 GPU 实验。[原项目 PR #15](https://github.com/NUS-HPC-AI-Lab/Enhance-A-Video/pull/15#event-15741120684)公开合入时间 2024-12-22 08:44:51 UTC，[对应合入快照](https://github.com/NUS-HPC-AI-Lab/Enhance-A-Video/blob/e1188cc2b5a7238f57a9b86094eb76d098c925da/enhance_a_video/enhance.py#L25-L29)在 CogVideoX 调用的 helper 已含加帧数和下限 1；v3 纠纸面规格，未发现当窗新执行机制，不把原有样片或指标计为修订增量。 |
| #851 Transformers Handle Endogeneity [v1](https://arxiv.org/html/2410.01265v1) → [v2](https://arxiv.org/html/2410.01265v2) | **拟收，理论构造的兼容性边界**（`WORLDVIEW-TRANSFORMER`）。v1 已构造 GD 双层 2SLS；v2 附录 C.2 式 (61) 将两层扩到 ridge，谱半径条件随正则项改变，构造增 `p+1` 个注意力头。支持“可以表示正则化算法”的显式构造；非自然语言模型学会因果推断，也非弱工具变量时获得无偏性的保证。 |

| 具名排除 / 限制 | 理由 |
| --- | --- |
| #640 Relation Also Knows [v2/v3](https://arxiv.org/abs/2408.15091v3)；#724 Student-Informed Teacher Training [v1/v2](https://arxiv.org/abs/2412.09149v2)；#781 CoT-ICL Lab [v1/v2](https://arxiv.org/abs/2502.15132v2) | 新代码/项目链接、图注/相关工作或已有评估的工具支持说明；没有新模型编辑、师生训练机制或 CoT 受控推论。未把源码链接首次出现当已验证实现。 |
| #802 AIR [v1/v2](https://arxiv.org/abs/2502.17787v2)；#803 Say Less, Mean More [v1/v2](https://arxiv.org/abs/2502.17839v2) | AIR 表新加 Suri 较弱基线，未控制输出长度或新增消融，不改变旧增益归因；后者只改 evidence highlighting 图注标点。 |
| #804 UniGS [v1/v2](https://arxiv.org/abs/2502.17860v2)；#808 Stackelberg Game Preference Optimization [v1/v2](https://arxiv.org/abs/2502.18099v2)；#821 Low-Confidence Gold [v1/v2](https://arxiv.org/abs/2502.18978v2) | 前者原榜明示修 Uni3D 引用，核心模型与对照不变；后两者完成下载后的规范化正文一致，不因 PEFT/对齐等主题相关判实质修订。 |
| #809 SECURA [v2/v3](https://arxiv.org/abs/2502.18168v3) | 追加实验超参数表中特定低秩对照的秩配置和表号，结果表未改变。提高可复查性但未新建质量/遗忘权衡证据。 |
| #616 `2406.19271` AutoPureData；#772 `2502.12483` The Knowledge Microscope | 标题初看为数据更新或解释方法；精确版本抽取暴露安全相关内容后停止，仅作身份记录，不采用相关正文或给出比较判断。 |

**非作者交接。** 先核 #770/#759 的式差及其实现边界、#609/#680/#712 的新对照是否足以改变选择，再校准评测新增的对比样本（#611/#832/#619/#740），并确认其余候选中的相同早件与适用范围。#673/#630/#650/#664/#595/#621/#566/#593/#740 的早件归属需定点核验，不用未定归属数字补本窗；不得把修订数当新家族数。所有安全隔离项不在正文审阅覆盖内；没有对 #532–870 之外的材料作新筛选。
