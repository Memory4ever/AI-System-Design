# Daily Research — 2025-01-08

**规范：** V3
**窗口：** 2025-01-07 ～ 2025-01-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:13:51+08:00

## 1. 结论

35 个落窗候选家族已按相称深度独立验收，其中前 18 项复用分批复核，末批新增 17 项。TAPAS 把「哪些负载可调」带入机房放置，已整合 Ch63 并通过独立写后复核。证据区分结构剪枝的激活量和在线合批成本、形式化模型的可表示和可训练，以及评价题目的唯一正确性和难度。视频侧进模型前的选帧、去噪中的跨段通信、运动约束的表示也是不同设计选择。独立抽检补回了多轮视觉评价和跨层置信读出的对照。日报完成；具名日期、修订和授权边界仍隔离保留，不作为生产验收或无遗漏证明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)及[官方 RSS](https://openai.com/news/rss.xml)；1,434 条按 `pubDate` 转北京时间，跨窗相邻为 12-27 和 01-14，窗内未见 RSS 条目。 | 已检查 | 仅限所挂索引与 RSS，不推断其外没有文档。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)页面附带的 `publishedOn`；Research 12-19/02-10，News 10-22/02-14 跨窗。 | 已检查 | 仅限当前目录携带的日期记录。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)跨 12-31 至 01-08；[Google Research 1 月博客](https://research.google/blog/2025/01/)可见的三条最早 01-16；[Google Research Pubs](https://research.google/pubs/?year=2025)为年度切片。 | 受阻 | Google Research 逐日论文目录不完整；停查的 Google/OpenReview 家族及替代原件不检索、不推定。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及官方博客第 [11](https://ai.meta.com/blog/?page=11)、[12](https://ai.meta.com/blog/?page=12) 页所列条目，一侧末项 12-20，另一侧最早 01-08；窗内未见相关博客卡片。 | 已检查 | 不是研究论文的日级发行流水。 |
| SRC-QWEN | 官方博客第 [4](https://qwenlm.github.io/page/4/)、[5](https://qwenlm.github.io/page/5/) 页的 01-14/12-25 相邻条目跨窗；窗内无相关记录。 | 已检查 | 限这两页显示的官方技术博客。 |
| SRC-DEEPSEEK | [官方 Research & News](https://www.deepseek.com/en/news/)及[官方变更序列](https://api-docs.deepseek.com/updates/)核对 12-26 DeepSeek-V3、01-20 DeepSeek-R1 边界；未见窗内披露。 | 已检查 | 不用仓库创建代替技术报告发布。 |
| SRC-MOONSHOT | [Kimi 官方变更记录](https://platform.kimi.com/blog/posts/changelog)相邻 12-02/01-13；[MoonshotAI 定窗公开仓库创建查询](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2025-01-06..2025-01-08)返回零条。 | 已检查 | 仅指 changelog 与新增公开仓库发现；不等于作者稿或既有仓库发布无命中。 |
| SRC-TENCENT-HUNYUAN | 用户要求停查，不访问机构入口、镜像或替代入口；arXiv 通用发现的一条记录识别为该范围后停止处理。 | 受阻 | 不采用该记录内容或作覆盖结论。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)当前索引无法完整恢复该日；按日期过滤的 zai-org 新建公开仓库查询为零，另由 arXiv 定点确认 Zhipu/清华同一 [MotionBench 家族](https://arxiv.org/abs/2501.02955v1)。 | 受阻 | 单篇已审的 MotionBench 不能替代官方历史 Research 列表。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)官方年筛：论文 12-19/01-14；博客 01-06 征稿、下一条 01-20；两类 2024/2025 首个排序页 [停点](../_sources/daily-20250108/DISCOVERY.md#seed-年筛记录)。 | 已检查 | 当日目录无条不排除作者合作论文；arXiv 发现的 ToolHop 与目录边界分记。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)，以及[千帆 2025 年 1 月变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)中 01-07 的 Chat 用户记忆请求参数与私有资源池 SDK。 | 已检查 | 已确认接口可见性变化；没有记忆抽取、持久化、检索、故障或效果证明，不作新系统机制入选。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[小米官方报告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将首个公开 MiMo 推理模型定位在 2025 年 4 月。 | 不适用 | 仅指 MiMo 具名来源，不推断更早没有小米机构研究。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及具名 [S2V-01](https://www.minimax.io/news/s2v-01-release) 01-10。 | 受阻 | 已见相邻原件不覆盖 01-07；当日官方研究日切片未恢复。 |
| SRC-ARXIV | [历史公告规则、四主题 12 分类 DataCite 分页、官方月目与 OAI 边界](../_sources/daily-20250108/DISCOVERY.md#arxiv公告与主题入口)：四主题 273 条索引行跨分类合并为 219 个身份，月目在跨过 `2501.01958–03229` 编号带后停止；没有将宽列表作待审队列。35 个具名题摘已分流。 | 受阻 | 非常规或跨日公告、具名修订和停查范围未恢复，见[明确缺口](../_sources/daily-20250108/DISCOVERY.md#续跑停点)。不据此作「无遗漏」断言。 |
| SRC-OPENREVIEW | 指定 Google/OpenReview 家族停查，未进入该原件、审稿、镜像和替代入口；Seed 01-06 研讨会征稿并非本日论文发布。 | 受阻 | 不对停查家族日期、内容或已完成复核作推定，不扫描会议全站。 |

其余按需规则按当前清单逐项对照；在已处理的发现中没有具名窗内会议公开批次、影响项目主线的版本或协议变更、或需要该源补证的候选，未启动全站扫描。若后续发现实际触发，定点补查并增列，不读 Weekly 反向找候选。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TAPAS: Thermal- and Power-Aware Scheduling for LLM Inference in Cloud Platforms](https://arxiv.org/html/2501.02600v1) | 2025-01-07 | 将冷通道风量、供电行预算、单机 GPU 热约束和租户调节权联结，使 VM 放置为之后的托管流量调节预留柔性；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#power-budget-是分层资源契约) |
| [Quantization Meets Reasoning: Exploring LLM Low-Bit Quantization Degradation for Mathematical Reasoning](https://arxiv.org/html/2501.03035v1) | 2025-01-07 | 在 MATH 终答之外用分步骤标记与错误类别暴露低比特候选的特定质量回退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留工作负载受限的评价证据 |
| [PRMBench: A Fine-grained and Challenging Benchmark for Process-Level Reward Models](https://arxiv.org/html/2501.03124v1) | 2025-01-07 | 对参考解答做多类别扰动，使过程奖励的错误检出与只会给正确步骤打高分可区分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对特定过程评价协议的边界证据 |
| [AdaSkip: Adaptive Sublayer Skipping for Accelerating Long-Context LLM Inference](https://arxiv.org/html/2501.02336v1) | 2025-01-07 | 将固定整层跳过变为入出相似度驱动的 attention/FFN 子层选择，并区分 prefill 选定集合与 decode 追加集合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限模型与负载下的近似执行分支 |
| [ToolHop: A Query-Driven Benchmark for Evaluating Large Language Models in Multi-Hop Tool Use](https://arxiv.org/html/2501.02506v1) | 2025-01-07 | 将多跳问题的链路正确性、函数接口调用错误和反馈粒度拆开测，暴露合法调用仍可能得到错误答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局限于合成工具和指定协议的诊断 |
| [Randomly Sampled Language Reasoning Problems Reveal Limits of LLMs](https://arxiv.org/html/2501.02825v1) | 2025-01-07 | 使用可采样 DFA 隔开具体训练文本与实例，显示文本流畅度／已有语言任务成绩不能替代特定新语法上的 ICL 检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只保留该受限反例 |
| [MotionBench: Benchmarking and Improving Fine-grained Video Motion Understanding for Vision Language Models](https://arxiv.org/html/2501.02955v1) | 2025-01-07 | 在固定解码器 token 或固定输入帧数两种条件下对比视觉编码前、中、后融合，暴露时间分辨率与压缩量并非同一变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限同骨干比较及指定视频任务 |
| [LeetDecoding: A PyTorch Library for Exponentially Decaying Causal Linear Attention with CUDA Implementations](https://arxiv.org/html/2501.02573v1) | 2025-01-07 | 对同一指数衰减因果线性算子比较递归、块算与融合路径，给出短输入、长输入、不同 batch 的实现翻转点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限该线性算子与测试栈的实现选择 |
| [HALO: Hadamard-Assisted Lower-Precision Optimization for LLMs](https://arxiv.org/html/2501.02625v1) | 2025-01-07 | 按数值范围选择前反向旋转位置，并以分片 scale 协调低精度权重 all-gather，连结局部算术稳定性和通信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定精度路由与单平台 fine-tune |
| [Segmenting Text and Learning Their Rewards for Improved RLHF in Language Model](https://arxiv.org/html/2501.02790v1) | 2025-01-07 | 在整答／单 token 两种 credit 粒度之间引入动态语义片段、按相对位置归一及片段内插值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限已测试 PPO 后训练方案 |
| [CAT: Content-Adaptive Image Tokenization](https://arxiv.org/html/2501.03120v1) | 2025-01-07 | 以描述复杂度选一图多少 latent token，并用同 token 训练预算验证可变表示并不必然损害生成质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 token 分配、非通用吞吐承诺 |
| [Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction](https://arxiv.org/html/2501.03218v1) | 2025-01-07 | 让小型模型持续观察并决定何时触发，独立回答器消费定位片段并可否决触发，有别于串行观看／回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限所测流式视频互动与任务协议 |
| [The interplay between domain specialization and model size: a case study in the legal domain](https://arxiv.org/html/2501.02068v1) | 2025-01-07 | 同一模型家族在相同曝光 token 预算下对比领域过滤和通用数据，指出更大模型不必然削弱专域数据的计算效率优势；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限语种、领域和数据重复方案 |
| [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://arxiv.org/html/2501.02135v1) | 2025-01-07 | 分开检查音、视频证据依赖及组合推理，识别模型能用单模态捷径拿分但不能正确绑定两流的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限题型及静态扰动回归 |
| [What Kind of Visual Tokens Do We Need? Training-free Visual Token Pruning for Multi-modal Large Language Models from the Perspective of Graph](https://arxiv.org/html/2501.02268v1) | 2025-01-07 | 以图传播和连边度修正纯 token 强度评分，保留可回答问题的前景或背景代表，不等价于一律只留前景；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉骨干、输入及压缩条件 |
| [FOLDER: Accelerating Multi-modal Large Language Models with Enhanced Performance](https://arxiv.org/html/2501.02430v1) | 2025-01-07 | 在视觉骨干后段而非语言模型内反复合并，利用位置和失真观察在入 LLM 前压缩大部分视觉 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限训练与首 token 的实际实验配置 |
| [Efficient Architectures for High Resolution Vision-Language Models](https://arxiv.org/html/2501.02584v1) | 2025-01-07 | 将全局图与高分辨率局部图用不同适配器编码，再把感知信息交给插入式 cross-attention，给出局部细节收益的对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限分辨率、任务与训练预算对照 |
| [TransPixar: Advancing Text-to-Video Generation with Transparency](https://arxiv.org/html/2501.03006v1) | 2025-01-07 | 用有选择的 RGB–alpha 联合注意力挑战先生成 RGB 再单独估计透明度，显示通道间允许哪条反馈会改变对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：狭窄生成任务和额外序列成本 |
| [Instruction-Following Pruning for Large Language Models](https://arxiv.org/html/2501.02086v1) | 2025-01-07 | 用请求或任务提示一次选 FFN 子网，区分固定掩码、按请求和按任务的剪枝契约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定激活容量的质量证据，不证明在线合批执行 |
| [Table as Thought: Exploring Structured Thoughts in LLM Reasoning](https://arxiv.org/html/2501.02152v1) | 2025-01-07 | 把状态槽、校验与 schema 生成分开，暴露复杂规划中让模型兼任 schema 设计者可能比给定 schema 更差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限特定提示、任务及校验协议 |
| [A completely uniform transformer for parity](https://arxiv.org/html/2501.02535v1) | 2025-01-07 | 以第三层换掉依赖输入总长的位置编码，给出固定宽深 Transformer 表示 parity 的构造边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非常规位置编码与解析实值假设下的存在性 |
| [Transformers Simulate MLE for Sequence Generation in Bayesian Networks](https://arxiv.org/html/2501.02547v1) | 2025-01-07 | 在已给定图结构与有标识的上下文观察下构造以父节点匹配来近似 MLE 的 Transformer，实验区分可表示与可训练的上下文估计；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有离散图结构与上下文观测的受限反例，不泛化到自然语言 |
| [Examining the Robustness of Homogeneity Bias to Hyperparameter Adjustments in GPT-4](https://arxiv.org/html/2501.02211v1) | 2025-01-07 | 分别改变 temperature 与 top-p，检验总体重复性和群体间同质度差异是否同向，显示统一调参不是通用减偏方案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：GPT-4o mini 的受限故事生成证据 |
| [Explicit vs. Implicit: Investigating Social Bias in Large Language Models through Self-Reflection](https://arxiv.org/html/2501.02295v1) | 2025-01-07 | 并列测量模型的陈述认同与受控关联选择，发现小模型偏好调优可能只改前一项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定模板代理及 LoRA-DPO 设置 |
| [Layer-Level Self-Exposure and Patch: Affirmative Token Mitigation for Jailbreak Attack Defense](https://arxiv.org/html/2501.02629v1) | 2025-01-07 | 比较局部防护微调、全模型编辑与请求侧防护，显示良性输出表现和防护任务指标需要独立验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与评价协议限定，不传播攻防复现细节 |
| [GS-DiT: Advancing Video Generation with Pseudo 4D Gaussian Fields through Efficient Dense 3D Point Tracking](https://arxiv.org/html/2501.02690v1) | 2025-01-07 | 以显式可渲染的伪 4D 轨迹作为去噪条件，区分可控相机输入与最终画面；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限相机代理和非物理动态模型 |
| [EAGLE: Enhanced Visual Grounding Minimizes Hallucinations in Instructional Multimodal Models](https://arxiv.org/html/2501.02699v1) | 2025-01-07 | 比较仅替换细粒度校准的视觉编码器与重新对齐整体 VLM，定位部分物体幻觉来自视觉表征；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有视觉接口与子任务条件 |
| [Brick-Diffusion: Generating Long Videos with Brick-to-Wall Denoising](https://arxiv.org/html/2501.02741v1) | 2025-01-07 | 用逐步错位的局部去噪窗口实现跨段信息交换，区分短片拼接与长视频一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：128 帧、同骨干比较，不证明任意长度一致性 |
| [InfiFusion: A Unified Framework for Enhanced Cross-Model Reasoning via LLM Fusion](https://arxiv.org/html/2501.02795v1) | 2025-01-07 | 对比逐教师蒸馏后合并与多教师分布一起融合，最优策略随教师同质性与数量改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定教师池、枢轴模型与训练设置 |
| [mDP3: A Training-free Approach for List-wise Frame Selection in Video-LLMs](https://arxiv.org/html/2501.02885v1) | 2025-01-07 | 在固定输入帧数下同时选择与查询相关、彼此互补、时间相邻合理的帧集，区别于逐帧 top-k；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线选帧协议与额外检索开销 |
| [Analyzing Fine-tuning Representation Shift for Multimodal LLMs Steering](https://arxiv.org/html/2501.03012v1) | 2025-01-07 | 同样本比较训练前后表示，用配对位移检验能否恢复微调后部分概念的文本落地；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同骨干、指定任务和概念读出范围 |
| [Through-The-Mask: Mask-based Motion Trajectories for Image-to-Video Generation](https://arxiv.org/html/2501.03059v1) | 2025-01-07 | 以实例运动掩码承接图像到视频两阶段，并分别约束物体文本归属与跨帧同一物体的信息路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标分割与视频生成指标约束 |
| [Automated Generation of Challenging Multiple-Choice Questions for Vision Language Model Evaluation](https://arxiv.org/html/2501.03225v1) | 2025-01-07 | 将选择题转换的唯一正确性和干扰项难度分开控制，显示开放题换格式形成新评价协议而非原分数重排；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定题库、转换模型及抽查协议 |
| [Socratic Questioning: Learn to Self-guide Multimodal Reasoning in the Wild](https://arxiv.org/html/2501.02964v1) | 2025-01-07 | 在同一视觉底座把提问监督和在线看图问答的轮数分开比较，不把成绩改善全归更多推理步骤；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注量、推理 token 与评价代理并非完整配平，不证明线上反幻觉或净收益 |
| [CHAIR-Classifier of Hallucination As Improver](https://arxiv.org/html/2501.02518v1) | 2025-01-07 | 将跨层 logits 轨迹作为监督置信读出，和已有跨层 DoLa、原底座分开比；跨任务迁移不恒成立；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限选择题对照，不授因果判真、置信校准或线上风险保证 |

## 4. 证据与知识整合

### [TAPAS: Thermal- and Power-Aware Scheduling for LLM Inference in Cloud Platforms](https://arxiv.org/html/2501.02600v1)

精确 v1 §§2.1–2.2、§3.1、§§4.1–4.5、§§5.1–5.4。现有部署若在同一机房做统一 cap 和传统负载均衡，平均功率相同也不能保证冷通道、供电行与单机同时可行。TAPAS 放置时分别过滤通道风量和行功率不合格位置，用预计 GPU 温度在可行位置中给不可细控的 IaaS 留更凉的位置，同时限制同域中过分集中单一租户类型；历史不足时按高负载处理。请求路由只控制可见的多实例 SaaS 端点，评估新增请求后的通道／行／单机上限；必要时按画像调整配置，重载期间不继续向该实例发新请求，量化和换模型放在后面。IaaS 不因此获得在线路由和非中断迁移能力；故障后重算真实可用边界，不能用预测取代最终硬 cap。

对照是无热／电感知的传统 VM 放置、路由且无重配。§5.2 图 18 的作者实机为两行 80 服务器、1 小时、50/50 IaaS/SaaS、Llama2 托管负载，其中 IaaS 部分采用历史功耗读数：行峰值功耗相对对照下降约 20%。图 19–21 的一周大规模对比、租户比例和增加最多 40% 服务器属于 trace 驱动仿真；该条件下限功率/热限时长仍非零，不能签发机房安全保证。§5.4 表 2 为 5 分钟峰值故障窗口，模型降级可有最高约 12% 的表内质量影响；其性能列以频率封顶及受影响比例为代理，不是实际 IaaS 延迟。§3.3 图 16 的画像把 TTFT/TBT 目标设为空载执行时间的 5 倍；§5 未披露各端点完整的输入输出长度、并发、逐端点阈值与详细履约情况。不外推为本项目容量或 SLO，未重跑原实验。

整合到 [`PLATFORM-GPU-SCHEDULER` Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#power-budget-是分层资源契约)，标记 `SF-2025-ARXIV-2501-02600`，由共享 owner 执行。Ch63 原有层级 cap、可行性优先及站点容量与路由；[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#thermal-headroom-是带时间常数的-capacity)负责热状态和快慢控制时序，[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#installed-power-不是可部署-ai-capacity)负责规划侧容量。增量只写同机房物理域内的**可调与不可调负载组合作为放置变量**，候选服务器既过不同共享域和本机热边界，又为故障时保留可控负载；不把名义 headroom、路由权限和设施硬保护合并。未改 Ch56/70，已由非写入者实际核验该段落和衔接并通过。

### [Quantization Meets Reasoning: Exploring LLM Low-Bit Quantization Degradation for Mathematical Reasoning](https://arxiv.org/html/2501.03035v1)

精确 v1 §§2–3、表 1、图 3–4、§5。作者对 Llama-3.2-3B、Llama-3.1-8B 的 BF16、AWQ/GPTQ W4A16 和 SmoothQuant W8A8 作 MATH 局部比较；以 PRM800K 子集训练带步骤/答案边界的 LoRA/QLoRA 及 embedding／LM head，之后按推理错误类型检查。表 1 的同阶段 BF16 与低比特条件有不同程度终答损失，例如 8B Base 的 BF16 7.70、AWQ 5.30（同表分数口径）；图 4 将部分退化拆成计算错误、步骤遗漏等，使用 GPT-4o 分类。Base few-shot 与 SFT zero-shot、不同适配方案不能当严格同设置比较；SFT 列并未给出所有方案，少量样例和代理评判也不归因到溢出或通用位宽规律。论文主要是质量诊断，不是同 SLO 的部署速度/显存比较。仅在报告保留该评价实例，不为分项评价这一共通原则单开机制或据此指定部署精度。

### [PRMBench: A Fine-grained and Challenging Benchmark for Process-Level Reward Models](https://arxiv.org/html/2501.03124v1)

精确 v1 §§3.1–3.3、表 2–4、§§4.1–4.3 与 §5.1。以 PRM800K 的正确解答为起点，修改问题/步骤以测试简洁性、健全性或敏感性，再分别评估正确和错误步骤；有生成样本的结构过滤，并人工抽验 10%，不是全量人工金标。表 4 的 ReasonEval-7B 正/负样本准确率为 95.5/21.2，另一些模型偏向判错；把类别压成单数会隐藏方向。PRMScore 是负类 F1 和总 F1 的加权分，不是准确率；闭源 critic 采用两示例，o1 系列只在 394 样本子集评估，不能把比较写成同协议全面排行。未测迁移到实际搜索、RL 训练或非数学链路的收益，故保留为具体诊断证据，不据此采用评判器或改 Books。

### [AdaSkip: Adaptive Sublayer Skipping for Accelerating Long-Context LLM Inference](https://arxiv.org/html/2501.02336v1)

精确 v1 的 “Offline Historical Learning”“Online Importance Learning”、表 1–4。作者用历史输入输出余弦相似度选择 prefill 的 attention/FFN，保留对残差尺度的补偿；decode 开头先经过不额外跳过的子层取得当前上下文信号，再在原集合上追加 FFN 跳过，不要把它误作恢复任意已跳过 attention 后的 KV。表 3 在一块 L20（CUDA 12.1）、Llama-3.1-8B-128k／InternLM-7B-8k／Vicuna-7B-16k，对照整层早跳／间隔跳／早退；输入平均约 6.5k–9.2k，输出上限按任务 32 或 512。Llama 的部分 prefill 速度比固定基线差，表 4 的端到端任务质量也并非各配置等同 full model；相似度窗口、模型/长上下文负载和误差传播是前提。没有目标产线并发或 TTFT/TPOT SLO 证据（Not Disclosed）；不把近似跳过认成等价执行、也不把单 GPU 选择纳为通用推理默认。

### [ToolHop: A Query-Driven Benchmark for Evaluating Large Language Models in Multi-Hop Tool Use](https://arxiv.org/html/2501.02506v1)

精确 v1 §§2.2、3.2、4.1–4.2、§5、表 4–5。根据多跳问题构造有数据依赖的合成工具，分直接作答、强制工具、自由选择三种条件；在强制条件下分别记每题和每次调用的工具／参数错误以及终答正确。表 4 的 GPT-4o 强制工具条件终答正确率 49.04%，并不由少量接口调用错误自动得到高准确率。表 5 还在 GPT 子集和**已出现调用错误的问题**内对比详细错误反馈与简略报错，不能以该子集中收益估算平台级改善。开源走 greedy 与各自 chat template，闭源走 API 温度 0；工具由问题生成，不覆盖真实权限、外部副作用或网络故障。仅作为链路评价证据，不选跨协议的最优模型或证明生产工具可靠性。

### [Randomly Sampled Language Reasoning Problems Reveal Limits of LLMs](https://arxiv.org/html/2501.02825v1)

精确 v1 §§3.1–3.4、§4 与表 1–2。用随机采样的三状态 DFA 产生语言，在 sequence completion 和 transducer 两任务对比小型 n-gram、可枚举基线和多种 LLM 提示。随机实例降低对某份固定训练题的复述机会，但抽样和过滤条件、可见上下文及局部转移重合仍会影响任务。作者报告 n-gram 在所测任务中的优势，但开源测试 1,000 个 DFA，个别付费模型只有 30 个，其它闭源 100 个，置信区间与比较粒度不得抹平。反例足以要求单独验证新语法上的 prompt 内归纳；不排除其它语法、更丰富示例或任务表达能改变排序，不推断所有模型都没有推理能力或有无训练污染。

### [MotionBench: Benchmarking and Improving Fine-grained Video Motion Understanding for Vision Language Models](https://arxiv.org/html/2501.02955v1)

精确 v1 §§3.1–3.2、§4、§5.1–5.2、表 3–4 与图 6。六种运动能力包含重复次数、运动顺序和相机运动；在本数据中，大多数基础模型的重复计数接近随机，文本单模态也可能高过四选一随机，不能把总体正确率当作视频时间理解。TE Fusion 在视觉编码过程中融合时序特征。作者用同一 GLM-4V-9B、224×224、10,000 迭代与 batch 768 重做若干融合基线，分别冻结解码 token 长度（表 4）与输入 16 帧（图 6），这两种比较控制的量不同。固定解码 token 可以增加时序输入，但不等视觉侧成本、端到端延迟、显存或同 SLO；大部分视频不足 10 秒、标注和数据偏见仍影响泛化。只保留压缩位置与评价控制量之间的局部证据，不据此选择生产架构。

### [LeetDecoding: A PyTorch Library for Exponentially Decaying Causal Linear Attention with CUDA Implementations](https://arxiv.org/html/2501.02573v1)

精确 v1 §§3、5.1–5.2、附录 A.1、表 1、3–8。先固定**不是 softmax attention**而是可分解的因果线性算子，再选择计算路径；衰减权重是否存在、块参数和递归底例的实现会改变结果。48 GB A6000 单层、128–100k 输入、batch 1/16：很短序列的直算仍有优势，较长序列在两个 batch 下表现好的 kernel 不同；带指数掩码的递归在长输入会退化甚至 OOM，且底例 CUDA/PyTorch 不同，不能只归因于复杂度。LongBench 子实验只保留 TransNormerLLM-7B 和 toy-retnet-1.3B 的前两层，100 条 6k–8k 输入、batch 1/2，附录说明用 FP32；数据集 wall time 不是完整模型或同质输出的生产吞吐，两个默认算子也不同。保留作为 kernel/shape 的选型反例，未比较常用 softmax LLM 的替换质量或服务并发。

### [HALO: Hadamard-Assisted Lower-Precision Optimization for LLMs](https://arxiv.org/html/2501.02625v1)

精确 v1 §§3–4、图 3、表 2–5、运行时间端到端段。用不同位置的旋转减少窄格式中的异常值；HQ-FSDP 先求分片 absmax 的全局 scale 再低比特 all-gather 权重，反向复用 scale，**不等梯度 reduce-scatter 和其余模型状态全部低比特**。RTX 4090 锁频，Llama-3-8B 的四卡、激活检查点、序长 512、micro-batch 4 条件下，INT8 HALO-2／FP8 HALO-0 相对 BF16 的作者端到端为约 1.29×／1.31×。后者未使用 Hadamard，因此不能把 FP8 提速归给旋转。单 epoch 的 finetune 对比中，INT8 不旋转的精度明显下降，FP6 也不等原生运行速度；embedding、LM head 与其它非大矩阵路径仍有 BF16。仅保留低精度算术与通信相容的条件，未验证大规模集群或预训练。

### [Segmenting Text and Learning Their Rewards for Improved RLHF in Language Model](https://arxiv.org/html/2501.02790v1)

精确 v1 §§2.2–2.3、4、5、表 1–5。以 entropy 决定动态分段，把标准整答 preference 监督转用于片段奖励；按片段在回答中的相对位置估计 reward 均值和方差，段内均分而非将同一个段分奖励重复发给每个 token，以免把长片段长度混进激励。作者用 Phi/Llama 与 PPO，在对话式指令的 AlpacaEval 2.0、Arena-Hard、MT-Bench 比较整答／token 级基线，也比较全局归一和不同插值。消融只支持所测轨迹分布及评价模型下的粒度选择，不能说明 entropy 总对应语义边界，也没有代码、数学任务、其它 RL 算法或线上收益的验证；不推广为通用奖励构造。

### [CAT: Content-Adaptive Image Tokenization](https://arxiv.org/html/2501.03120v1)

精确 v1 §§3.1–3.3、§4、表 1–4。图像 caption 与文字/人脸线索给出复杂度评分，经分档选择 nested VAE 的压缩档；在 COCO 验证中与按给定重建误差判出的最大可接受档仅 62.39% 完全一致，不是 oracle。512×512 ImageNet、16 H100、相同全局 token batch 和 400k steps 的 DiT-XL/2 条件下，表 4 的固定 16× 与 adaptive 版本 FID 为 4.78 和 4.56；作者按类别文本分配 token 的生成吞吐改善 18.5%，不是包含每张输入图 caption 生成的通用端到端吞吐。固定 token 预算下，较省 token 会使看到的图像数不同，不能把改进单因归于复杂度评分。不从类别分布推断文本密集或陌生视觉域的生成质量。

### [Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction](https://arxiv.org/html/2501.03218v1)

精确 v1 §§3–4、表 1/3/5。图像经 CLIP-L/14 进入 Qwen2-1.5B 处理器持续监测，必要时触发 Qwen2-7B 对定位片段和全局历史作答；回答者还可拒绝误触发，因此持续处理不要求等自回归答案完成。StreamingBench 的触发任务与 ETBench 子集区分从视频开始给任务和结束后再给任务；表 5 消融表明丢失已返回标记会诱发重复回答，二级静默过滤仍非绝对正确。表 1 中对照的模型和帧率不同，时间戳准确性不等实测系统尾延迟；没有在同 GPU/队列并发/音视频传输负载下验证生产 SLO（Not Disclosed），只报告观察回路与回答回路可以解耦的实现实例。

### [The interplay between domain specialization and model size: a case study in the legal domain](https://arxiv.org/html/2501.02068v1)

精确 v1 §§3–5、图 1–2。四种 Qwen2.5 体量对比巴西法律过滤数据与未过滤网页数据的继续预训练，每种体量两组曝光量为 58.7B token；过滤组更小并经历更多数据循环，不是独立新 token 数匹配。作者以两组达到各自最低 holdout perplexity 的 checkpoint 所耗近似 FLOPs 比定义 SGER，在 1.5B/14B 分别报告 1.6×/4.3×；不是同达标质量的 FLOP 省比，也不是跨体量训练 FLOPs 固定不变。配合律师考试选择题只说明该域内方向，不能证明忘却受控、他域可推广或替代通用模型。仅留为需重新验证的规模与数据选择交互。

### [AVTrustBench: Assessing and Enhancing Reliability and Robustness in Audio-Visual LLMs](https://arxiv.org/html/2501.02135v1)

精确 v1 的任务划分、主要实验、附表 13–14 及图 19。题集将扰动下的判别、组合推理、对音频或视觉证据的依赖分开，允许发现同一模型可识别单流但在关联不一致时仍接受错误答案。作者用模态条件 preference 调整，比较原始模型、SFT 与普通 DPO，并报告在测试题集和附加视频题集的变化；附录仍有音色相近但来源不一致时判断失败的例子。生成和重组后的题型不是现实安全认证，模型输入接口和基线训练可能不等；不传播攻击操作细节，也不宣称可以自动识别所有冲突或跨域迁移。仅报告多模态评价需明确证据依赖的实例。

### [What Kind of Visual Tokens Do We Need? Training-free Visual Token Pruning for Multi-modal Large Language Models from the Perspective of Graph](https://arxiv.org/html/2501.02268v1)

精确 v1 的算法 1、表 1–3、图 3–4。用视觉特征余弦相似连边，从 token 模长播种分数，传播后按度修正再选 top-k；这给背景代表进入保留集的机会，不保证每类对象有钉死一个 token。LLaVA-NeXT-8B 的 LMMs-Eval 测试以常规 QA、OCR 型 QA、POPE 等比较 ToMe、FastV 和随机选取；图中当 FLOPs 进一步压低会明显退化，不能把一般 QA 的曲线外推给文字密集输入。相似图构造和消息传播本身也花时间；FLOPs、任务质量和端到端延迟要分别看，作者所给设置不是在线服务协定。

### [FOLDER: Accelerating Multi-modal Large Language Models with Enhanced Performance](https://arxiv.org/html/2501.02430v1)

精确 v1 §§3.1–3.4、图 2–5、表 6–8、附录 C。作者用潜表示能量和输出分布 EMD 检查压缩位置与聚合方式，在视觉骨干末段迭代平均合并近似 token；不把 EMD 小等同语义完好。LLaVA1.5-13B 的 66% 压缩组在 8 张 A100-80GB 的训练工时约 1.5×、H20-96GB 的首 token 约 1.6×（相对各自表内不压缩组），不是解码吞吐；表 6 显存使用另绑定 batch 40。任务分数部分依赖 exact match，层位置、训练是否使用压缩和质量目标都要单独核验。仅报告位置与聚合的设计证据，不将压缩比登记成通用加速保证。

### [Efficient Architectures for High Resolution Vision-Language Models](https://arxiv.org/html/2501.02584v1)

精确 v1 的方法、表 1/4/5、附录 B.2/C。以一个低分辨率全局图补多个局部视野，主架构分别适配 CLIP-ViT-H/14，给 Phi-1.5 的冻结层之间插入可训练 dense cross-attention。表 5 是另一组 CLIP-ViT-L/14＋GPT-2 Large（SmallCap）预实验；在 LLaVAR 预训练、TextCaps 微调/验证下，224→448 的 captioning 指标改善，Perceiver/Monkey 两种 resampler 在该协议差异有限。这组结果不是主架构的同条件验证。附录 C 的注意力权重按细节/字号组变化，不当作因果消融；增加局部高分辨率图也不免费，论文没有同等资源和生成 SLO 的线上验证。保留为全局/局部感知取舍的例子。

### [TransPixar: Advancing Text-to-Video Generation with Transparency](https://arxiv.org/html/2501.03006v1)

精确 v1 §§3.2–3.3、4.2–4.3、6，图 5/10/11、表 1。为预训练 DiT 加独立 alpha token，保留同位置对应的 RGB 与 alpha，并阻止文本查询关注 alpha、允许 RGB 查询关注 alpha；切断后一条路径会限制相互对齐，完全开放又会干扰原有生成。VideoMatte240K 原件以人像为主，用户比较为 30 个提示、87 位参与者；流场差和相对原 RGB 模型的 FVD 只是两种代理，不能判生产级抠图。序列增大会提高全注意力成本；不将效果迁移到任意骨干、通道、素材或生成预算。

### [Instruction-Following Pruning for Large Language Models](https://arxiv.org/html/2501.02086v1)

精确 v1 §§3.2–3.3、§§4.1–4.3、表 1–2、§6。302M 预测器从完整请求产生一次 FFN 结构掩码，同一子网处理序列，而非每个 token 路由专家；先在连续文本学习子网预测，再用指令微调。6B/9B/12B 骨干均激活 3B，与静态 Pruning+Distill 及 3B/9B dense 组比较；Dense-3B 预训练暴露 9T，其余报告为 5T，不能当作等总训练成本。表 2 指定工作域的共享 mask 在若干任务接近逐输入，个别指标下滑，不能自动分组。活跃参数较少不等全部底座不驻留，预测器、取权重和异构请求合批均未给端到端 SLO/显存数字（Not Disclosed）。

### [Table as Thought: Exploring Structured Thoughts in LLM Reasoning](https://arxiv.org/html/2501.02152v1)

精确 v1 §3、§§4.2–4.3、§§5.1–5.3、§6.2 与表 1–3。槽字段允许将内部反思与程序约束检查分开，但工具只能验证已写入 schema 的约束。相比 Direct/CoT/Text as Thought，TravelPlanner 的给定 schema 组多数指标改善；自动生成并附 Auto-Check 的更复杂版本却可退化，手工模板也仍缺部分字段。Calendar、TravelPlanner 与数学对该结构的响应不同。未隔离相同推理 token/调用预算与人工先验带来的影响；保留「schema 自身是独立失效面」的例子，不认为表格能证明规划正确。

### [A completely uniform transformer for parity](https://arxiv.org/html/2501.02535v1)

精确 v1 §§1–3、定义 1、引理 1、定理 1 及式 (1)。旧两层构造需要预先用总长归一的位置编码 `i/n`；新构造允许预先定义任意位置函数，用均匀 softmax 聚合得到随输入长度所需的标量，再利用具有唯一最大值的 softmax 加权求和使输出符号对应 parity。固定宽度、矩阵和位置函数不随总长更换，不等中间值有界、标准 RoPE 或有限精度可稳定计算；作者不采用位置 mask 或 layer norm，不能作为自回归线上长度外推或训练可得的证明。

### [Transformers Simulate MLE for Sequence Generation in Bayesian Networks](https://arxiv.org/html/2501.02547v1)

精确 v1 §§3.1–3.2、定理 4.1、§§5.1–5.2、图 2/4、§7。输入列是独立样本组及标记的待生成列，已知变量顺序；理论对所给图结构构造两层 Transformer，在离散父条件匹配的上下文上逼近经验计数 MLE，参数界仍随样本量和误差要求变化。训练实验用带归一化的六层八头二元模型，对链、树和一般图比较已知图结构 MLE 与全连接假设的朴素计数；小训练上下文可在复杂后继变量上失效，即使测试给更多示例也不自动恢复。理论构造与实训模型不是同一实现，不证明预训练 LLM 能发现任意图或通用地做严格概率推断。

### [Examining the Robustness of Homogeneity Bias to Hyperparameter Adjustments in GPT-4](https://arxiv.org/html/2501.02211v1)

精确 v1 §§2.2–2.6、§§3.1–3.6、§5。实测 GPT-4o mini（题名只写 GPT-4）；在同一故事提示协议中分别改变 temperature 和 top-p，以固定句嵌入余弦相似度及配对混合效应模型测整体同质度和群体差异。多数温度设置下种族同质度差仍在，温度极高时种族差异方向反转，且性别与种族并不同向。输出多样性与群体差距是两个验收量；仅是单模型、故事提示及嵌入代理，不能外推为真实使用中安全或公平性，也不是所有解码策略的反证。

### [Explicit vs. Implicit: Investigating Social Bias in Large Language Models through Self-Reflection](https://arxiv.org/html/2501.02295v1)

精确 v1 §§3.1–3.2、§§4.1–4.2、§5.1、§5.2.2、表 3、图 4–5。对同类主题分别用配对关联选择和直接陈述认同测两种代理；Llama-3.2 1B/3B 在相同组内看 LoRA-DPO 步数，陈述认同偏差下降不等关联代理同幅下降。两种模板与计分本不同，不能把差值解释为发现了模型内部状态。跨模型训练量和参数关系也不等因果，不能推广到所有 RLHF；只保留显性自检通过不足以替代互补测试的反例。

### [Layer-Level Self-Exposure and Patch: Affirmative Token Mitigation for Jailbreak Attack Defense](https://arxiv.org/html/2501.02629v1)

精确 v1 §§4.1–4.3、表 1–2、§7；仅核防护结果。Llama2-7B-chat 与 Mistral-7B 的局部微调相对若干参数改动基线改善部分有害输出评价，并单测良性任务的 helpfulness/clarity；部分请求侧方法的防护指标仍更好，良性表现保持也不是各模型、各设置无损。比较限作者的测试集、指标与模型，不证明生产安全、不讨论触发样例或攻击方法，也未实测在线服务尾延迟和防护泛化。

### [GS-DiT: Advancing Video Generation with Pseudo 4D Gaussian Fields through Efficient Dense 3D Point Tracking](https://arxiv.org/html/2501.02690v1)

精确 v1 §§3.2–3.3、§4.2、图 2–5、表 3。由单目跟踪构建未逐场景优化的伪 4D Gaussian 表示，按可指定轨迹渲染粗糙引导，再接入微调的 CogVideoX。训练挑选约 400k 条 WebVid 片段、49 帧；DAVIS/Sora/Pixabay 的定量对比用偏转后返回同一视角的轨迹，以末帧与原视频的 SSIM/PSNR/LPIPS 比较 GCD 和 MonST3R。末帧对齐不能验证中间每帧相机姿态或真实同步多相机一致，变焦和物体编辑主要是示例，跟踪器速度也不等生成端到端成本。不将中间条件当作可交互的物理状态。

### [EAGLE: Enhanced Visual Grounding Minimizes Hallucinations in Instructional Multimodal Models](https://arxiv.org/html/2501.02699v1)

精确 v1 §3.1、§§4.2–4.3、表 4–6、§5。对视觉编码器，用分割实例的 patch 特征和类文本做实例/多实例对齐。多个原有 IT-VLM 只更换对应视觉编码器而不再训练 LLM/融合层，比较 POPE/MMVP/MERLIM；表 4 的 LLaVA-v1.5* 是额外对齐组，不能混进直接替换结论。对遮去物体的图片和改写提示仍要独立测；局限于有实例标签的视觉概念与当前评分方式，不证明所有幻觉都能由视觉侧修复，也未验证任意接口直接交换。

### [Brick-Diffusion: Generating Long Videos with Brick-to-Wall Denoising](https://arxiv.org/html/2501.02741v1)

精确 v1 §II-B、§III-C–D、表 I–II。每个扩散步按指定步幅平移分段边界，让相邻短窗口在下一步看到彼此部分状态；stride=0 退化为独立短段拼接。以默认 16 帧的 VideoCrafter2，在同 128 帧任务比较 Concatenate、FreeNoise、FIFO-Diffusion 等；作者得更高动态性与文本一致指标，但 FreeNoise 的主体一致性更高。只说明错位交换缓解指定负载的接缝，不能把可切任意长度等同任意时长的身份持久性或实时流式 SLO。

### [InfiFusion: A Unified Framework for Enhanced Cross-Model Reasoning via LLM Fusion](https://arxiv.org/html/2501.02795v1)

精确 v1 §§2.3–2.5、§§3.1–3.2、§5。比较先分别蒸馏后合并权重，或对齐教师 token 分布后一起融合；UDF 用教师熵和真实标签交叉熵加权，不能直接解释为线上不需标签的路由。Llama-3.1-8B 枢轴及数学/代码教师池中，同族教师的 UDF 有收益，异构时增益收窄，四教师混合组的朴素统一融合反而有优势。训练迭代和数据量不能假定全组一致；只保留「教师池成分会改变融合选择」，不认为启发式可稳定替代其它方案或已经得到等成本结论。

### [mDP3: A Training-free Approach for List-wise Frame Selection in Video-LLMs](https://arxiv.org/html/2501.02885v1)

精确 v1 §§3.1–3.3、§§4.1–4.2、表 1/3、附录 B.5/C。查询条件相似度加 DPP 让相似帧的边际价值降低，再据前段状态分配各段帧数；不是改 Video-LLM attention 或压缩同一帧 token。主比较从均匀采出的 128 候选选 8 输入帧，测 Video-MME、MLVU、LongVideoBench 的若干 7B 骨干；与均匀和 SigLIP 逐帧检索比较，附录报告 MiniCPM-V2.6 在无字幕 Video-MME 的选帧阶段延迟。仍可能漏掉没进入 128 候选的事件，计算成本受候选帧和选择数影响；近似保证针对所定义子集目标，不等回答保证或在线服务 SLO。

### [Analyzing Fine-tuning Representation Shift for Multimodal LLMs Steering](https://arxiv.org/html/2501.03012v1)

精确 v1 §§3、4.1–4.2、图 7、§6、附录 A.4。对同一批图文样本配对前后 checkpoint 的表示，将同簇差值的聚合作为概念位移；相比直接以原模型概念匹配，部分微调后概念的文本落地重合度提高。概念的分解、匹配及最活跃样本都是评价的一部分，不能把回收的文本词重合变成普遍因果解释；LLaVA/VQA 和 caption 的变化也不是完整恢复微调模型、视觉保真或任意任务迁移的证明。

### [Through-The-Mask: Mask-based Motion Trajectories for Image-to-Video Generation](https://arxiv.org/html/2501.03059v1)

精确 v1 §§3.2–3.3.1、§§4.1–4.3、表 1–3。先生成实例运动掩码序列，再把对象专属文本和跨帧同对象联系注入视频模型前若干块，仍保留一般全局处理。SA-V-128 与 Image-Animation-Bench 比较一个阶段的 TI2V、无 mask attention 及两个注意力分支；部分指标同向改善，而平均位移是运动量非质量，组件对不同骨干、指标贡献也不等。结果受初帧分割/掩码轨迹质量与两阶段额外计算约束，不是任意遮挡恢复或动作条件世界模型证据。

### [Automated Generation of Challenging Multiple-Choice Questions for Vision Language Model Evaluation](https://arxiv.org/html/2501.03225v1)

精确 v1 §§3–4.4、§5.1、图 4、表 3、Limitations。固定题干和正确答案，另行生成干扰项，再以正确性检查和难度约束筛选；MMMU、MathVista、AI2D 的同题人工干扰项对照与消融分别检查两者。20 个题库转成 VMCBench；作者在 9,450 次转换中分层人工审查 2,400 题（覆盖较低自动分全部题目，抽样最高分组），最高自动正确性组仍约有 5% 错题，其中部分原题就存在问题。分数不能无条件与开放题对齐，更低正确率也可能来自歧义而非更难，不把转换当无偏替代。

### [Socratic Questioning: Learn to Self-guide Multimodal Reasoning in the Wild](https://arxiv.org/html/2501.02964v1)

v1 §4.5、§5.1/Table 2 与附录 Table 10：1 轮直接输出与 3 轮先问、再根据图回答、最后压缩，是两个可分别验收的推理接口。LLaVA-1.5/Vicuna 7B 在 CapQA 的 GPT-4 相对评分下，先增加问答监督时的变化明显大于同一训练模型再加三轮的变化。附录另在同 LLaVA-v1.5-7B 上比较仅描述、去掉首轮提问训练和完整训练，各任务收益有差异；没有严格相同的推理 token、总监督量或人工生产核查。保留为训练与在线推理的消融分账，不把模型生成的问题或代理评分当真实视觉证据。

### [CHAIR-Classifier of Hallucination As Improver](https://arxiv.org/html/2501.02518v1)

v1 §§2.3–2.5、§3.1–3.3/Table 1–3：把中间层和末层的 token logits 汇总成特征，另训轻量分类读出，并同 Llama-3-8B-Instruct／Mistral-7B-Instruct v0.3 原底座及 DoLa 比较。Llama 的 TruthfulQA MC1 有增量，但 MC2 的 DoLa 更好、MMLU one-shot 未改善；跨数据集训练到测试的迁移也依模型与方向而异。未与同容量、同标注的仅最后层分类器配平，不从读出表现证明中间层因果作用，也不把分类得分当成事实保证、任意场景的已校准置信度或无成本替代。

## 5. 缺口与下一步

本次可执行待办已闭合。[35 个具名题摘的分流和精确证据](../_sources/daily-20250108/DISCOVERY.md#续跑停点)已复核。以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；只在对应材料到达时定点重开，不重查月目或 OAI 宽列表。

- **日期需补证**：[FrameFusion v1](https://arxiv.org/abs/2501.01986v1) 的联合包络横跨 12-31 至 01-07，不拿登记日入住候选；作者项目页和当前代码入口不能证明当日公开。只需带 ID/精确版本的当期公告原件，或保留足够日期精度的作者当日公开的同核心正文。其他跨日线索先过贡献筛选，避免无关日期请求。
- **题摘日期保留**：[跨日题摘原字段与重开条件](../_sources/daily-20250108/DISCOVERY.md#具名题摘跨日日期保留)；有增量信号但公告包络跨日期，不计入候选或 Books，不以登记时点代作公开日期。
- **实际修订但日归属未定**：[Look Before You Leap v4](https://arxiv.org/html/2307.10236v4)、[BiGR v3](https://arxiv.org/html/2410.14672v3)、[Selective SSM Foundations v4](https://arxiv.org/html/2402.19047v4)、[MLP Fusion v3](https://arxiv.org/html/2307.08941v3)、[HSA-DPO v2](https://arxiv.org/html/2404.14233v2)、[Safe LoRA v2](https://arxiv.org/html/2405.16833v2)、[Infinity-MM v2](https://arxiv.org/html/2410.18558v2) 经精确版本对照发现评价、配置或机制差额。DataCite `Updated` 和 OAI `datestamp` 均不是内容公开日；参见[逐版差额/恢复条件](../_sources/daily-20250108/DISCOVERY.md#相关修订精确原件的局部差额)。未计入候选或 Books。
- **目录历史保留**：Google Research、Z.ai、MiniMax 缺当日报告/论文编年原件；恢复对应的日级官方快照或具名作者原件再定点重开。arXiv 对无法还原的非常规公告或已被后续元数据覆盖的历史替换，只接受具名 ID/版本及公告或公开原件，不承诺完备。
- **停查**：不重开腾讯混元源与 Google/OpenReview 指定家族或其替代材料，除非用户明确改变范围；它们均不用于正面证据、Books 或无遗漏断言。
- **身份保留**：`2501.02669v1` 仅到普通题录和题摘；可见身份不足以排除停查范围。未打开后续正文或替代入口，不用其结果；具体重开条件见[初筛短记](../_sources/daily-20250108/DISCOVERY.md#具名题摘续跑初筛短记)。

## 6. 复核

复核者：`/root`（首批 PRE；非日报作者）、`/root/jan08_independent`（Ch63 写后、非书稿作者）。

结论：通过

首批确认三项预选与代表性排除；其后逐项独立核对 18 ＋ 17 项精确 v1、DOI 日期与相称证据。抽核余下排除、跨日与重要修订处置，识别 Socratic Questioning 和 CHAIR 两项误排并读回复核。TAPAS、Pheye、LeetDecoding 的事实边界已收窄；`2501.00823v2` 仅明文化已有机制。Ch63 写后与 Ch56／Ch70 的衔接已经实际检查，区分租户权限、硬条件、实机和仿真。未重跑宽列表，未访问停查材料；未恢复原件均按 §5 保留，不等于全部来源完备。
