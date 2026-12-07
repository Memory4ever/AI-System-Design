# Daily Research — 2026-12-03

**规范：** V3
**窗口：** 2026-12-02 ～ 2026-12-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:55:38+08:00

## 1. 结论

本窗共审阅 **103 个唯一材料家族**：arXiv 86 个首次公告家族、10 个重要修订家族，另有 7 个机构或具名表外发布家族。75 个标准、28 个深入；宽公告的 1,972 条只是定位与查漏范围，不是审阅队列。星期四，无到期 Weekly。

六处书稿实际更新：网格上的等价旋转频率不能代连续重投影频率（Ch13）；刷新只消除权重版本差，不能消除训练与采样引擎差（Ch33）；专家迁移保持逻辑归约和更新契约（Ch36）；训练与推理共同承诺 KV 压缩写入及可见窗口（Ch45）；共享前缀驻留不等逐请求私有预算（Ch47）；可重放的随机结果与跨运行统计独立不能代签（Ch81）。受限设备、数据、版本和评价的结果不作为普遍吞吐、正确性或安全保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)前 18 项覆盖 BJT 12-03 至 11-30 首条、[安全卡](https://deploymentsafety.openai.com/)上沿 12-02→11-23。 | 已检查 | RSS 六条当窗；新增 Dots 评估，不将合作和案例重复入选。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)上沿 12-02→11-20，[RSP](https://www.anthropic.com/responsible-scaling-policy)两次相邻风险报告更新与 [Claude Code](https://github.com/anthropics/claude-code/releases.atom) v2.1.335→333。 | 已检查 | 两个独立材料家族；共同 PQC 声明不是新生效安全协议。 |
| SRC-GOOGLE-AI | [DeepMind Research/新闻](https://deepmind.google/blog/)第 1 页和 [Google Research Blog](https://research.google/blog/)11-30→11-25；[论文目录](https://research.google/pubs/)查近端及日期字段。 | 受阻 | 已核具名 Google Gemini 4 Live 主公告属 BJT 12-03；论文目录无可核当日完整切片，见 §5。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)到 11-09／11-06；[旧博客](https://ai.meta.com/blog/)与 [FAIR 论文旧入口](https://ai.meta.com/research/publications/)。 | 受阻 | 可见卡片不是当日目录，旧论文入口不可用，见 §5。 |
| SRC-QWEN | [旧博客](https://qwenlm.github.io/)、[Research](https://qwen.ai/research)、[模型变更](https://docs.qwencloud.com/changelog/models)11-25 与 [Code 发行](https://github.com/QwenLM/qwen-code/releases.atom)相邻标签核至前日 nightly。 | 受阻 | Code 正式发布已核；模型研究目录没有可核当日切片，见 §5。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/)至新闻 09-10、研究 06-24；[API 更新](https://api-docs.deepseek.com/updates/)11-13→10-17。 | 受阻 | 可见发布和 API 近端已检查，缺当日研究目录，见 §5。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)旧池上沿、[研究博客](https://www.kimi.com/en/blog/)10-24→07-16；[Code 出版](https://github.com/MoonshotAI/kimi-code/releases.atom)及 CLI/桌面四个邻接发布页。 | 已检查 | BJT 12-02 两个 Desktop 和一个 CLI canary，同 SHA 的较晚 Desktop 越界。 |
| SRC-TENCENT-HUNYUAN | 沿既有停查，不从动态目录取条目或换源。 | 受阻 | 不记零命中；复开需用户授权。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) GLM5.4 11-22→08-26；[发布说明](https://docs.z.ai/release-notes/new-released)和具名组织检索。 | 已检查 | 未见当窗模型技术正文，不用页面编辑时间。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和官方 API 首页（合法 locale；19 论文 11-14→09-28），中英文博客 API 首页都以 11-30 音频稿为上沿。 | 已检查 | 已过窗下沿，无需后页；空返回未用于结论。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)11-11→11-05、[ERNIE 发行](https://github.com/PaddlePaddle/ERNIE/releases.atom)仅旧 4.5。 | 已检查 | 未见当窗技术研究。 |
| SRC-XIAOMI-MIMO | [官网 Paper/Blog](https://mimo.xiaomi.com/)具名技术卡至 09-27，[MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases.atom)上沿 v0.1.18（11-27）。 | 已检查 | 未见当窗新技术稿或发行。 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)近端 11-28→11-24，[Agent 技术博客](https://agent.minimax.io/docs/techblog)11-05→10-29 及 Code/OpenAgentCore 发布到 11-17/07。 | 已检查 | 旧主题及日期不能算本窗增量。 |
| SRC-ARXIV | [模型学习切片](../_sources/daily-20261203/ARXIV_ML.md)与[系统切片](../_sources/daily-20261203/ARXIV_SYSTEMS.md)：官方 Wednesday 2 December CS 公告至 New 1192 / Cross 109 / Replacement 671 三组尾，12 类按当窗主题筛选、跨栏按 ID 去重，并查精确修订；其中宽板不当逐篇候选清单。 | 已检查 | 本次覆盖约定主题，不用 Catchup，不称所有学科全召回。 |
| 表外：[Ai2 / MolmoWeb 2](https://huggingface.co/blog/allenai/molmoweb2) | 具名官方发布 `2026-12-02T15:46:01.261Z`；[论文与原件入口](https://allenai.org/papers/molmoweb2)，按固定文章原始发布时间，不由晚更新推日期。 | 已检查 | 只审该研究与发行，不扫组织目录。 |
| 表外：[AWS / Anthropic](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) | 同组公告追踪到正式预览，原始 `postDateTime=2026-12-01T16:00:00Z`；仅查 Claude 预览[运行和权限](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock.html)说明。 | 已检查 | 与 OpenAI 合作公告不同，不扩扫 AWS。 |

[机构原始入口、日期与停点](../_sources/daily-20261203/DISCOVERY.md)记录具名排除、原始字段、分页条件；窄域日期搜索只用于查漏与回到原始证据。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Expanding Dots to ChatGPT Plus System Card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus) | 2026-12-02 | 新消费委托确认策略，安全完成同时验模型行动与终答；2+2+2=6；涉及公开安全约束。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 合法完成、输出合规与授权](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签)。 |
| [Anthropic AST：August Risk Report 复核摘录](https://www.anthropic.com/document/aug-2026-risk-report-review) | 2026-12-02 | 发布前反馈和定稿后未解复核分别保留，证据权限和独立性分开；2+2+2=6。 | 标准完成 | 仅报告：非代表摘录的流程案例，不作为新风险阈值、外部独立保障或训练方法。 |
| [Claude Code v2.1.334](https://github.com/anthropics/claude-code/releases/tag/v2.1.334) | 2026-12-02 | 接数据库前先核策略、不因临时请求错而误切证书，区分网关启动门与认证材料生命周期；2+2+2=6；实际运行安全合同变化。 | 深入完成 | 仅报告：仅可确认该版本合同，公开实现和完整验证未披露，不指定普遍的认证轮换条件。 |
| [Qwen Code v0.29.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2) | 2026-12-02 | 重要修订：稳定版 ACP 试点把接流与原动作执行分开，pull-only 也可认领生命周期操作；历史结算不代新准入；同 [v0.29 发布家族](../../11/29/README.md)不重复评分。 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 恢复不从 transcript 接管执行](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)。 |
| [Kimi Code CLI canary `262d0ce`](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261202093721-262d0ce) | 2026-12-02 | 窗口使用真实交互组而非事件数作为视图单位，保留风暴期间人工主请求可见性；2+1+2=5。 | 标准完成 | 仅报告：不同于 [前次核心请求投影事件](../02/README.md)，不把屏幕留存推广为核心上下文、回放与安全合同变化。 |
| [Claude Managed Agents for Amazon Bedrock 预览](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/) | 2026-12-02 | 托管循环、客户 Session 执行身份和工具 runner 分属不同授权面；2+2+2=6；明确改变可用部署/权限合同。 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 Policy 与 Agent Identity](../../../../books/part-07-agent/84-agent-platform.md#policy-与-agent-identity)，此处为厂商组合实例。 |
| [PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning](https://arxiv.org/html/2612.00077v1) | 2026-12-02 | 共享训练与独立专家的干扰、训练进程和路由贡献可拆开测；2+2+2=6 | 标准完成 | 仅报告：Ch30/29：匹配预算下的局部持续指令学习反例 |
| [Benchmarking Neural Networks on Formal Language Classes](https://arxiv.org/html/2612.00199v1) | 2026-12-02 | 扩大正规/上下文无关语言取样后，理论可表达与实际训练识别边界不同；2+1+2=5 | 标准完成 | 仅报告：Ch4/6：有限训练比较，不把经验结果写成定理 |
| [Revisiting Rotary Frequencies for Multi-View Attention](https://arxiv.org/html/2612.00223v1) | 2026-12-02 | 离散 patch 网格上的同相位频率在有小数的重投影坐标不等价；3+2+2=7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#连续二维位置编码需要显式坐标身份) |
| [Natural Language Dictionaries: Learning Interpretable Decompositions of LLM Behavior](https://arxiv.org/html/2612.00242v1) | 2026-12-02 | 对描述—方向的保真、行为特异性和外部迁移分别验收；2+2+2=6 | 标准完成 | 仅报告：Ch5：行为字典的有限控制与基线，不是唯一机制 |
| [WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency](https://arxiv.org/html/2612.00270v1) | 2026-12-02 | 世界模型从感知保真推进到逐项状态/反馈验证，持久化和反事实基线各有结论；2+2+2=6 | 标准完成 | 仅报告：Ch25/66：限定审计域，不能用混合 benchmark 签发高风险部署 |
| [Espalier: Sparse Causal Interfaces from Joint First-Order Geometry](https://arxiv.org/html/2612.00450v1) | 2026-12-02 | 反事实变化通过子结构与子结构单独足以产生行为是不同 estimand；2+2+2=6 | 标准完成 | 仅报告：Ch5：配对干预的窄实证；不改独立充分性合同 |
| [Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression](https://arxiv.org/html/2612.00550v1) | 2026-12-02 | 短训让模型在 prefill/decode 都读同一压缩表示，chunk 锚点与层头预算分开；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用-exact-entries-与残余-mass-共同归一化) |
| [Beyond Perfect Noise Models: Robust Preference Optimization for Vision-Language Alignment](https://arxiv.org/html/2612.00564v1) | 2026-12-02 | 标签转移估计可能错，显式纠错与鲁棒更新共同决定偏差；2+2+2=6 | 标准完成 | 仅报告：Ch34：受控对称翻转不是已识别的真实偏好噪声 |
| [Reciprocal World–Action Pretraining for Action-Only Control Across Embodiments](https://arxiv.org/html/2612.00657v1) | 2026-12-02 | 共同运动轨提供跨本体训练监督，部署时可以只走动作路径；2+2+2=6 | 标准完成 | 仅报告：Ch25/26：以图像运动做桥不等真实控制自动跨本体 |
| [Acquire, Preserve, or Abstain: Student-Aware Factual Knowledge Distillation](https://arxiv.org/html/2612.00676v1) | 2026-12-02 | 蒸馏按学生已有知识区分获得、保护、弃用，而非只追教师正确；2+2+2=6 | 标准完成 | 仅报告：Ch29/31：有限事实题的监督资格反例 |
| [RAVO: Reliability-Aware Visual On-Policy Distillation](https://arxiv.org/html/2612.00724v1) | 2026-12-02 | 可见特权不等有可教标签；正/负 teacher 与 student 的可验证表现决定蒸馏权；2+2+2=6 | 标准完成 | 仅报告：Ch29/31：适用于可验证视觉题，图像开放文本评分不自动等同 |
| [Equal Importance, Not Equal Area: Quantile Tokenization for Vision Backbones](https://arxiv.org/html/2612.00817v1) | 2026-12-02 | 保 token 数但移动 patch 边界，把均匀面积换成等重要性；2+2+2=6 | 标准完成 | 仅报告：Ch23：固定序列宽下的受限分配，不是统一 tokenizer |
| [StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning](https://arxiv.org/html/2612.00844v1) | 2026-12-02 | 保留位置与补偿被删 token 的 attention mass 互补；2+2+2=6 | 标准完成 | 仅报告：Ch23：代理补偿不是恢复被删 KV 或 exact attention |
| [Residual Ordered Action Tokenization](https://arxiv.org/html/2612.00919v1) | 2026-12-02 | 在不增码本的情况下用残差细化并保任意可解码前缀；2+2+2=6 | 标准完成 | 仅报告：Ch26：单纯轨迹重构与闭环成功不混读 |
| [Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents](https://arxiv.org/html/2612.00978v1) | 2026-12-02 | 分层指令、两种动作监督和在线 world-action 选择共同形成可评测操作控制；3+2+2=7 | 深入完成 | 仅报告：Ch25/26：大型训练与系统层共同变化，现有模型—控制 owner 足够 |
| [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/html/2612.01075v1) | 2026-12-02 | 奖励相对重要度和离开基座的强度是两个可条件化接口；2+2+2=6 | 标准完成 | 仅报告：Ch24/31：小强度理论与实际多奖励部署需分开 |
| [Student Decisions Also Matter in On-Policy Distillation](https://arxiv.org/html/2612.01081v1) | 2026-12-02 | 在已通过题目的轨迹中，仅压低冲突 token 的教师牵引，保留失误轨的学习信号；2+2+2=6 | 标准完成 | 仅报告：Ch29/31：依独立 verifier 的 OPD 比较 |
| [It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models](https://arxiv.org/html/2612.01106v1) | 2026-12-02 | 写者格式而非评分者权重可支配 probe 信号；2+2+2=6 | 标准完成 | 仅报告：Ch5/66：不推广到任意代码，也不以 probe 替执行 |
| [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/html/2612.01237v1) | 2026-12-02 | 区分‘先提出更强候选’与‘试后由残差估计动力学假设’；2+2+2=6 | 标准完成 | 仅报告：Ch25：已知假设空间、冻结模型和特定 shift |
| [Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization](https://arxiv.org/html/2612.01273v1) | 2026-12-02 | 专家/共享层的同步节奏是可独立破坏收敛的轴，不等 router 漂移；3+2+2=7 | 深入完成 | 仅报告：Ch36/21：同一轮训练的尺度与通信反例 |
| [Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization](https://arxiv.org/html/2612.01389v1) | 2026-12-02 | 随机旋转可换成代表性激活的离线对齐，同时保部署 Hadamard 结构；2+2+2=6 | 标准完成 | 仅报告：Ch49：校准代表性不是任意分布下的保证 |
| [Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression](https://arxiv.org/html/2612.01437v1) | 2026-12-02 | sink 的绝对数量、注意力质量以及被读取用途随尺度分离；2+2+2=6 | 标准完成 | 仅报告：Ch14/24：next-scale 图像模型的干预证据 |
| [Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization](https://arxiv.org/html/2612.01578v1) | 2026-12-02 | 选数据应覆盖任务梯度方向而不只最大化逐例相似；2+2+2=6 | 标准完成 | 仅报告：Ch27/29：分布、梯度提取与监督计算需匹配 |
| [Time-Reversal On-Policy Distillation for Video LLMs](https://arxiv.org/html/2612.01875v1) | 2026-12-02 | 同视频反向作为可控反事实，用 teacher 的条件差改善时序读出；2+2+2=6 | 标准完成 | 仅报告：Ch23/29：可逆视频和独立评测控制下的时向证据 |
| [Reusable Latent Reward Interfaces for Diffusion Alignment](https://arxiv.org/html/2612.02052v1) | 2026-12-02 | latent reward critic 不必一对一训练，兼容桥把 domain 和 reward identity 分开；2+2+2=6 | 标准完成 | 仅报告：Ch24/31：无额外偏好标注不等零适配 |
| [Refresh or Reweight? Two Kinds of Training–Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2612.02058v1) | 2026-12-02 | 刷新只消除权重年龄的差额，同步权重后引擎数值差仍可留下有界重加权补不回的概率质量；3+2+2=7 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity) |
| [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/html/2612.02061v1) | 2026-12-02 | 固定抓取池后把生成式提取、数据入选和可扩展级联拆成可比较选择；2+2+2=6 | 标准完成 | 仅报告：Ch27：原始质量与训练收益分开，暂不主动修改章节 |
| [What and Where: Side-Decoupled Language-Image Pre-Training](https://arxiv.org/html/2612.02243v1) | 2026-12-02 | 视觉 patch 与 composer 由空间/语义不同监督互相读取，避免共用同一 token 集做两目标；2+2+2=6 | 标准完成 | 仅报告：Ch23：同编码器内部双表示的对照，保已有单流合法性 |
| [A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization](https://arxiv.org/html/2612.02327v1) | 2026-12-02 | 在只能访问分组平均奖赏的学习设定下分开低概率样本可见与策略类表达能力；2+2+2=6 | 标准完成 | 仅报告：Ch4/31：小模型/表格模型的条件理论 |
| [The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent](https://arxiv.org/html/2612.02334v1) | 2026-12-02 | 重尾 token 下，坐标归一化能改变词表规模与逼近迭代数关系；2+2+2=6 | 标准完成 | 仅报告：Ch4/28：bigram 和残差假设不等真实 Adam 扩展定律 |
| [OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights](https://arxiv.org/html/2612.02432v1) | 2026-12-02 | 文档页负例、轻量视觉适配、对比训练与解耦蒸馏的作用按任务拆开；2+2+2=6 | 标准完成 | 仅报告：Ch23/76：开源后训练有据，不是上游开源和性能普遍承诺 |
| [Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning](https://arxiv.org/html/2612.02448v1) | 2026-12-02 | 给整序列一个有界轮转权重会使 token 居中不再正确；用停止时刻导出前缀条件权重；3+2+2=7 | 深入完成 | 仅报告：Ch33：权重精确性不等所有 off-policy 偏差和总体效果消失 |
| [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/html/2612.02452v1) | 2026-12-02 | 同史不同动作分支和姿态回返是两个不同奖励合同；2+2+2=6 | 标准完成 | 仅报告：Ch25：条件一致性训练与已有世界状态合同并存 |
| [Separating causal texts from non-causal texts is not evidence of entropy production in language models](https://arxiv.org/html/2611.23049v3) | 2026-12-02 | 重要修订：恢复 leading-space 与句块 tokenizer 一致性后，排除一个分词构造伪影，但复现统计量仍不能认证熵产出；不重复评分 | 深入完成 | 仅报告：MODEL-TOKENIZER / Ch11：纠错范围只在指定测量；不采撤回版 |
| [Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models](https://arxiv.org/html/2611.16375v2) | 2026-12-02 | 重要修订：v2 首次同读/转移模块下对比七种 write 接口，并用有限精确 posterior 作离散验证；不重复评分 | 深入完成 | 仅报告：Ch22：受限状态容量/假设空间下的边界，不替长上下文 |
| [Supervised Evidential Learning in Next-Token Prediction](https://arxiv.org/html/2609.26268v2) | 2026-12-02 | 重要修订：不同语料、受控 exposure 与 contextual-consistency 分拆支持‘读到频次先验’但不意味 exposure 身份；不重复评分 | 深入完成 | 仅报告：Ch66/4：不把置信、证据浓度、精确训练计数合一 |
| [What Is in a WER? Reproducible Evaluation of Whisper for Sudanese Arabic](https://arxiv.org/html/2611.35185v2) | 2026-12-02 | 重要修订：反相双声道错误改变原始 WER，固定模型的分数不可在输入预处理失配下并读；不重复评分 | 深入完成 | 仅报告：Ch66：修复输入协议后复核受影响集，不作全面模型能力排名 |
| [Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters](https://arxiv.org/html/2612.00442v1) | 2026-12-02 | 同点云配对可答/不可答，分离起始权重、RL 与提示许可的影响；2+1+2=5 | 标准完成 | 仅报告：Ch66：受限点云的评估反例 |
| [ImproveAnyTask: An Autonomous Post-Training Harness for Iterative Model Self-Improvement](https://arxiv.org/html/2610.06347v2) | 2026-12-02 | 重要修订：策略选择新增 checkpoint-conditioned 修复与能力保留梯度对照；不重复评分 | 深入完成 | 仅报告：Ch29：梯度探针是资格筛选而非正式训练结果 |
| [When to Speculate, When to Learn](https://arxiv.org/html/2612.00081v1) | 2026-12-02 | 同卡线上 drafter 训练不免费；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch48；仅保留本次对照的适用条件。 |
| [UltraSim](https://arxiv.org/html/2612.00096v1) | 2026-12-02 | 固定工作负载流/次序，只让网络决定时钟；逐 link 同步阶段、动态分派和 bounded packet pools 进单个 persistent GPU kernel，池空余不足显式失败；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch36/Ch56（owner 选 Ch36 通信评估）；仅保留本次对照的适用条件。 |
| [Execution-Bound Authorization](https://arxiv.org/html/2612.00103v1) | 2026-12-02 | 网关的 permission scope 和独立核准的精确 action 是不同输入；一次性许可与持有人/策略有效期、结果收据共同形成防御合同；2+2+3=7。 | 深入完成 | 仅报告：承载在 Ch72；仅保留本次对照的适用条件。 |
| [HalfBit](https://arxiv.org/html/2612.00416v1) | 2026-12-02 | 当 BF16 权重仍有副本而丢失 optimizer 单 shard，异主机保每行/列二阶矩 summary，并额外量化保热行 momentum，恢复方向/scale 而非精确重放；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch35；仅保留本次对照的适用条件。 |
| [Certified Soft Aggregation over Facets](https://arxiv.org/html/2612.00507v1) | 2026-12-02 | 全局 top-k 会偏向少数 facet；每 facet 维护可合并 max-shift 的 numerator/denominator，在数值有限精度不声称 exact；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [Copula](https://arxiv.org/html/2612.00629v1) | 2026-12-02 | 地址含共享组、已声明输入请求身份和 occurrence；恢复时复用持久记录，新组隔离独立重复；2+2+3=7。 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 Durable Execution 与 Replay](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay) |
| [SpecRouter](https://arxiv.org/html/2612.00644v1) | 2026-12-02 | 预测不同 drafter 的可提交长度与设备/批形状上的成本分离；greedy 情形可离线在同 target 序列算各候选反事实标签，不要求线上遍试，随机采样另有条件期望；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch48；仅保留本次对照的适用条件。 |
| [RONDO](https://arxiv.org/html/2612.00673v1) | 2026-12-02 | 请求级 latent、局部积分网格/step、只读 conditioner 驻留；连续 batch 跑到最早某请求完成时再重排；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch46；仅保留本次对照的适用条件。 |
| [Coding-Agent Leaderboard Harness Audit](https://arxiv.org/html/2612.00693v1) | 2026-12-02 | model×harness 四格差分才检测 interaction，要求同任务、模型检查点、harness 配置、预算/重复政策和时间协议，按 task 配对误差；3+1+3=7。 | 深入完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [SiftMax](https://arxiv.org/html/2612.00706v1) | 2026-12-02 | 把量化 IP 边界传到 token max、文档 MaxSim，再用 1-bit 初筛和多 bit 条件细化；结果是量化分数仍有误差；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [ASHE](https://arxiv.org/html/2612.00764v1) | 2026-12-02 | 所有放置合成同一 stage co-location 连通分区，RDMA 共享对象在组件内仍保逻辑 stage offset，各 rank 后台处理本段 elastic averaging；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch38；仅保留本次对照的适用条件。 |
| [Shared System Prompt Eviction](https://arxiv.org/html/2612.00909v1) | 2026-12-02 | 当同一可复用只读 prefix 已按共享页一次驻留，单请求免逐出不等再占一份私有预算；2+2+3=7。 | 深入完成 | 整合：`INFER-PAGED-ATTENTION` [Ch47 Prefix Sharing 与 Copy-on-Write](../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write) |
| [SWAN](https://arxiv.org/html/2612.00940v1) | 2026-12-02 | 将精确参数相等扩为“可证宽结果覆盖真实读请求，并能精确投影”；依赖 footprint 的真实版本、纯读语义与失败回原串行；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch48（工具流转对照）；仅保留本次对照的适用条件。 |
| [Greedy Evaluation Noise](https://arxiv.org/html/2612.01085v1) | 2026-12-02 | Qwen3 1.7B/GB300 HTTP 探索与 4B bf16/固定 caps 的 Blackwell 离线预注册对照分开；3+2+2=7。 | 深入完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [CAR-KV](https://arxiv.org/html/2612.01105v1) | 2026-12-02 | 在已选视图下度量新视觉项的边际 attention 重构质量，不按静态全排序；跨轮仅传当前所选之缺失项，接近的是独立构造相同 sparse 视图而非 dense 结果；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch55；仅保留本次对照的适用条件。 |
| [Refusal Loop](https://arxiv.org/html/2612.01151v1) | 2026-12-02 | 安全层拒绝只证明违反装载 policy，不保证 policy 自身源于权威；2+2+3=7。 | 深入完成 | 仅报告：承载在 Ch72；仅保留本次对照的适用条件。 |
| [Execution Evidence / WITNESS](https://arxiv.org/html/2612.01175v1) | 2026-12-02 | prose 工具说明不是后端语义证据；在隔离、可比后端和版本约束下，以可核证据缩小可能语义、由可信 gate 决定提交，仍不确定则停/升级；2+2+3=7。 | 深入完成 | 仅报告：承载在 Ch78；仅保留本次对照的适用条件。 |
| [ForkTide](https://arxiv.org/html/2612.01191v1) | 2026-12-02 | immutable ancestor 作为可共享对象，私有分支只恢复 adapter 管辖的工具边界状态；到达处再用工具 contention/cold start 区分同机 COW 与租约保护的迁移；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch81；仅保留本次对照的适用条件。 |
| [Preserving Optimizer Updates When Experts Move](https://arxiv.org/html/2612.01222v1) | 2026-12-02 | 同 gradients 也可能归约次序不同而改变 clip 与更新；保持逻辑 token/聚合与 backward 写入契约，新位置产生 native chunk partial 并送原 rank/launch/slot，固定 rank group 复原 clip 再由当前 owner 更新；跨槽 DDP 缩放反例说明只改归约不够；3+2+3=8。 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 EP动态放置](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) |
| [AttnEx](https://arxiv.org/html/2612.01233v1) | 2026-12-02 | 稀疏 attention indexer 自身也昂贵；以逐层 coverage-loss 预算分 heads、变 head 数评分，再做单遍 streaming top-k，而不是所有层同一索引容量；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch43；仅保留本次对照的适用条件。 |
| [Dual-Band Attention](https://arxiv.org/html/2612.01823v1) | 2026-12-02 | 双带规则采样补单反对角遗漏，折叠向量与融合实现避免物化，再把可变块支持压到 CSR mask；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch43；仅保留本次对照的适用条件。 |
| [EnterpriseSim](https://arxiv.org/html/2612.01881v1) | 2026-12-02 | 把用户目标、SQL invariants、未经许可的 commit、重复、clean exit 分账；pg 回放的 action 请求、actual row diff 与状态 hash 是 evaluator 证据，不由文字理由替代；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [SealKV](https://arxiv.org/html/2612.02036v1) | 2026-12-02 | recent 未封块与 sink 保 BF16，满块才做 trellis quantization，并将码读取与 attention 内核衔接；不需要离线校准不等无编码开销，cache bytes 也不是峰值 HBM；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch45；仅保留本次对照的适用条件。 |
| [Anchor](https://arxiv.org/html/2612.02283v1) | 2026-12-02 | 技能 prefix 摘要同时保知识重构和工具动作；顺序切换目标会损记忆，蒸馏加持续重构；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch45；仅保留本次对照的适用条件。 |
| [Gradient-Aware Scheduling](https://arxiv.org/html/2612.00091v1) | 2026-12-02 | 把生成长度和 rollout 版本落后连到 stale policy divergence，校正与限 lag 分开，作者在 MBPP 受控异步 rungs / 多 seed；不能作任意难度·曲率关系或实时吞吐证据；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch33；仅保留本次对照的适用条件。 |
| [Defense Reporting Audit](https://arxiv.org/html/2612.00254v1) | 2026-12-02 | 三个独立取样框比较的公开论文很多缺 attacker access、适应性对照和 judge 验证；模型双编码又有作者逐码确认，定向样本不等全领域或漏洞实测；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [Document Transcription Causal Audits](https://arxiv.org/html/2612.00531v1) | 2026-12-02 | 固定目标像素只换周围数量、同目标核可读性，发现统计/算术一致的错读可蒙过下游校验；限定少数实际财经文档与受控改页，不能由校验一致代视觉 provenance；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [Continual Orchestration Bench](https://arxiv.org/html/2612.00604v1) | 2026-12-02 | 重复跨服务流程的组织规则可改而工具目录不变；固定任务环境分变更前、shock 和恢复，旧经验可能留错；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch81；仅保留本次对照的适用条件。 |
| [CBCL](https://arxiv.org/html/2612.00741v1) | 2026-12-02 | 动态安装 content-addressed 的有限可判定协议，且有共同 verifier 看见最终到达的签名消息才有 accountability；合法消息与事实真假、资源消耗、业务许可不同，不是通用 Agent 互操作实现；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch83；仅保留本次对照的适用条件。 |
| [QC Rewind](https://arxiv.org/html/2612.00779v1) | 2026-12-02 | SGLang thinking 若早于 commit 有窄检查政策可撤销并从保留 prefix 续算，无需独立快照；预算耗尽及普通全文 hallucination 识别的反证须保留；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch51；仅保留本次对照的适用条件。 |
| [Instinct-Reranker](https://arxiv.org/html/2612.00868v1) | 2026-12-02 | 同独立候选输出同时做排序及选择/空证据决策，相对 rank 与跨查询阈值分账；多个 rank/decision 基准，prior shift 仍需独立标定；高概率本身不授事实或拒答；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [HybridSpec-CUA](https://arxiv.org/html/2612.00870v1) | 2026-12-02 | 弱提案与强 review、按后果升审，不将所有写都归“可撤回”；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch78；仅保留本次对照的适用条件。 |
| [Speculative Loop](https://arxiv.org/html/2612.00989v1) | 2026-12-02 | 共享循环层在浅层起草、按目标深度验证，深度与窗口联动；更多接受 token 可吞掉算力收益；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch48；仅保留本次对照的适用条件。 |
| [Proceeding After Seeing](https://arxiv.org/html/2612.01056v1) | 2026-12-02 | 真/假同句话的仓镜像、已读反证和是否在行动前纠正分别测；真实仓样本上的对照不证明面向任意用户或权限的 policy，探针分也非真实 task 成功；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [EGBO](https://arxiv.org/html/2612.01200v1) | 2026-12-02 | 固定召回证据与 reader，仅训练组织证据的结构蓝图；预付 reader execution 评估用于 RL 代理奖励，保固定 reader 族/多跳 QA 范围；不能把冻结证据上的提升当检索或全流程预算改进；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [MOV-Evol](https://arxiv.org/html/2612.01258v1) | 2026-12-02 | 来路可回查的经验先归并适用条件，再区分指导/补充/冲突，离线用 outcome 检验新版本；ALFWorld 与有限域实验不能授任何自主权或真值；仍要另测错经验组合；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch77；仅保留本次对照的适用条件。 |
| [CARVE](https://arxiv.org/html/2612.01288v1) | 2026-12-02 | 稀疏 recompute 从单 token 变为交互的 chunk pair，并显式压噪的 KV scale；共享实体可能误导，检索输入构成也影响回归，离线质量或 TTFT 不保证通用原始 KV 无损；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch45；仅保留本次对照的适用条件。 |
| [Muse](https://arxiv.org/html/2612.01295v1) | 2026-12-02 | 云端先问可复用视频记忆是否够，缺证据才触发端上传；Jetson NX/A40 的受限 uplink 模拟，熵只代理不确定、额外帧选择会漏证据，不当作真实网络成本或隐私证明；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch55；仅保留本次对照的适用条件。 |
| [zk-Sable](https://arxiv.org/html/2612.01392v1) | 2026-12-02 | 把已承诺的整数 transformer 推理与每个批请求私有 proof 分开；以可信绑定的 verifier/equivalent circuits 为前提，固定开源权重/已测 GPU proof setup/cost，不证明模型回答真值、外部 tool effect 或任意模型可替换；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch72；仅保留本次对照的适用条件。 |
| [Yuanbao-Reranker v1.5](https://arxiv.org/html/2612.01429v1) | 2026-12-02 | FFN/可用时 GQA 与深度一起裁剪，在全深恢复阶段给前缀排序监督，再截短输出稠密产物，保持 scoring 接口；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [DC-Bench](https://arxiv.org/html/2612.01503v1) | 2026-12-02 | 固定当前观察只改早期决策必要事实，配对行动必须翻转；分开记忆可检索性和固定读出策略正确用事实；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [Mighty Models, Terrible Teammates](https://arxiv.org/html/2612.01514v1) | 2026-12-02 | 隔离成功与是否把私有约束传递给下游分账，controlled transcript 固定表述长度/语气，看任务接管反退；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch82；仅保留本次对照的适用条件。 |
| [PéPITE](https://arxiv.org/html/2612.01720v1) | 2026-12-02 | 保留原 2D 坐标并用 image-only selector 以便多请求重用；ScreenSpot-v2/Pro 与同预算随机裁剪及缩图比较；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch43；仅保留本次对照的适用条件。 |
| [AlignKV](https://arxiv.org/html/2612.01782v1) | 2026-12-02 | 逐 token 淘汰会把不可替代字符串切碎，改按块保留并用 FullKV future-use 监督和 anchor 选择；锁样集后新 128 个 32K 序列压力案例只测 exact readout，不能等同所有开放任务或所有压缩准确率；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch45；仅保留本次对照的适用条件。 |
| [ReleaseSynth](https://arxiv.org/html/2612.01824v1) | 2026-12-02 | 版本差拆解出功能单元，构造可以运行的较大功能目标；reference 与 teacher trace 可验性筛过仍有选中偏差，benchmark gain 不证明完整版本交付或跨组织可维护；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch27；仅保留本次对照的适用条件。 |
| [Code Slop](https://arxiv.org/html/2612.01914v1) | 2026-12-02 | 在同任务分别测 spec utility 与静态代码体量/复杂度/债务，比较末尾和途中 monitor-trigger cleanup；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [D-ACR](https://arxiv.org/html/2612.01976v1) | 2026-12-02 | 查询时选择相邻对话片段而非写入时固定切块；记忆基准及不同 retrieval units 的对照，历史编排与预算会影响结果，不能当当前事实或权限 truth；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch77；仅保留本次对照的适用条件。 |
| [Selective Feedback Retrieval](https://arxiv.org/html/2612.02064v1) | 2026-12-02 | 先取第一轮证据句，再以 residual query 补找外部候选，不从生成式 reasoning chain 强行扩出无证信息；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch76；仅保留本次对照的适用条件。 |
| [When Does Feedback Help?](https://arxiv.org/html/2612.02313v1) | 2026-12-02 | 同失败边界区分执行结果、评分、自己反思、LLM review、生成的测试和人类 hint；难度/初始状态塑造收益；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [AETHON](https://arxiv.org/html/2612.02318v1) | 2026-12-02 | 轻量输入层在模型调用前记录声明阈值，验证内与四个外部样本的判别力显著分离，属于同既有观察重分析；2+1+2=5。 | 标准完成 | 仅报告：承载在 Ch72；仅保留本次对照的适用条件。 |
| [PickPack](https://arxiv.org/html/2612.01902v1) | 2026-12-02 | 先把 Q–K 相对位置映回训练窗口，后用当前 tile 映射分数与已保留 tile 摘要判断能否跳算；不是独立于映射的统一稀疏掩码；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch43；仅保留本次对照的适用条件。 |
| [World Decision Model](https://arxiv.org/html/2612.00802v1) | 2026-12-02 | Actor 独立的防御核验器从可信任务授权与可见执行记录建立决策状态，区分对副作用的预测、批准建议和可信 gate 实际放行；2+2+2=6。 | 标准完成 | 仅报告：承载在 Ch72；仅保留本次对照的适用条件。 |
| [Revisiting Agent Horizon v2](https://arxiv.org/html/2611.32415v2) | 2026-12-02 | 新增终点成功率相同却有不同前缀规律的观测等价构造，以及同实例换长度、固定 checkpoint 的确切检验；受控任务四项试验说明要区分长度与题词措辞，作者预注册是内部时间记录、非外部签时；重要修订，不重复评分。 | 深入完成 | 仅报告：承载在 Ch66；仅保留本次对照的适用条件。 |
| [Lightweight Prompt Adaptation v2](https://arxiv.org/html/2502.14211v2) | 2026-12-02 | 邻版把整提示顺序迁移拆成跨域共用 scaffold 与任务残差两个可分别评估的对象，分开共享骨架的迁移与适配后提高；重要修订，不重复评分。 | 深入完成 | 仅报告：承载在 Ch81；仅保留本次对照的适用条件。 |
| [CXL Shared KV v2](https://arxiv.org/html/2609.10790v2) | 2026-12-02 | 新增拆开的 prefill/decode pod，通过 shared CXL 区或 Mooncake/RoCEv2 传同次请求 KV，只测原请求 TTFT 含搬运；这不是此前的跨节点 prefix reuse 实验，没有同一分支验证的 cache hit/混合负载结论；重要修订，不重复评分。 | 深入完成 | 仅报告：承载在 Ch55；仅保留本次对照的适用条件。 |
| [Octopus v3](https://arxiv.org/html/2611.06956v3) | 2026-12-02 | v2 已有训练 policy 与 fork 对照；v3 的真实新证据是同 runtime 的 Qwen3.6-27B 仅以提示学调用，无额外训练，比较同模型单长窗与多次独立短窗再汇合；检索预算/策略提示并非全部相同，不能孤立归因给某微小机制，也不证明所有大小模型无需训练；重要修订，不重复评分。 | 深入完成 | 仅报告：承载在 Ch82；仅保留本次对照的适用条件。 |
| [Which Signal Should Select a Compressed LLM? v2](https://arxiv.org/html/2611.35558v2) | 2026-12-02 | 重要修订：把同候选对的排序迁移与短恢复后前瞻选优分开，并新增小 Qwen 与 Llama；不重复评分。 | 深入完成 | 仅报告：Ch49 继续区别代理、恢复和部署约束，不推广统一试跑步数。 |
| [MolmoWeb 2](https://allenai.org/papers/molmoweb2) | 2026-12-02 | 异步网页 Agent 训练允许轨迹途中更新，再以任一 turn 的最大版本滞后决定整轨是否可用；2+2+2=6。 | 标准完成 | 仅报告：Ch33 保留版本落后和偏差校正分责，不将浏览器任务外推为通用更新策略。 |

## 4. 证据与知识整合

### [Expanding Dots to ChatGPT Plus System Card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus)

系统卡标 12-02，与 [12-02 08:00 BJT 的官方产品公告](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)同一发布链。§2.1 在消费应用工作流中细化确认政策，测试高严重度不当行动；dots 与 Codex 使用不同确认政策，所以跨 harness 的比较不识别纯模型效应。§2.2 另测工作场景，§3.1 要求行动与终答均符合策略；这防止用礼貌终答替外部已经执行的行为签字。故意强化难例的结果不能估生产概率；详细确认政策、样本分布及统计稳定性并未全部公开。Ch66 已拆分授权、伤害和效果证据；不把本卡的组合指标提升为通用安全阈值。

### [Anthropic AST：August Risk Report 复核摘录](https://www.anthropic.com/document/aug-2026-risk-report-review)

公开 PDF 标 12-02，原复核 8 月内部流转；[官方 RSP 更新](https://www.anthropic.com/responsible-scaling-policy)明确这是首次共享这些编辑摘录。页 2–4 先在草稿期间向作者提交意见，对定稿再留未解项；复核用底层证据，分安全、测量与报告问题，优先级不是实际修复顺序。可接触内部材料的复核不能因此冒充外部独立，外部工作也不由厂内摘录代签；公开摘录按可发表、有增量、可说明回应而选，不是随机样本，不用来推断整体安全等级或政策已变。

### [Claude Code v2.1.334](https://github.com/anthropics/claude-code/releases/tag/v2.1.334)

正式发行 `7b7ce75` 在 BJT 12-02。变更稿 “What's changed” 明确网关可不启动检查配置，启动时无效 managed policy 在接 Postgres 前报错；证书修复针对一次暂时性 HTTP 400 后从正在使用的客户端证书误切磁盘上已过期/不可用的替代件。另有特定模型拒绝关闭思考时重新发送而不带该设置，因此重试成功不证明请求仍是无思考。材料只支持厂商公开的合同和症状，未公开完整证书选择代码、失败重试时序或网关测试矩阵；不宣布所有失效证书都应复用或把新网关配置当全链策略检查。

### [Qwen Code v0.29.2](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.2)

稳定标签 `223802cc6802ee88f6645b39b1869e91d9f26f94`，发布页 `2026-12-02T00:53:22Z`。对照前一日 nightly，只采用未被同一发布审阅覆盖的变更。[#18849](https://github.com/QwenLM/qwen-code/pull/18849)把 ACP v1 的认证、文本提示和审批通信接到现有服务：审批回复绑定原 Managed Agent Action，load 先输出历史再返回；断流重读 transcript 不替平台领走已接纳 Turn。作者使用真实 Spring Boot TCP、H2 与模拟执行服务，另有 MySQL Action 回归和模拟传输 UI 检查；连接恢复未验证多副本、真实 Hosted Harness 或无缝接管在途请求。

[#18845](https://github.com/QwenLM/qwen-code/pull/18845)使 pull-only 的 close/archive/delete 可以用原操作的未过期 claim 认领 placement，writer 再消耗 reservation；过期或已转移的 claim 不能继续，作者有 H2/MySQL 和 poll 对照。[#18777](https://github.com/QwenLM/qwen-code/pull/18777)把对已终止/从未分配的旧绑定的收尾与新 admit 拆开，只在原身份下凭可信证明收尾，不凭当前配置重造原合同。保留新的 active binding 及存储身份。两支都支持已存在的 ownership/fence 规则，不用发布释义推出生产状态已自动迁移。

### [Kimi Code CLI canary `262d0ce`](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.9.0-canary.20261202093721-262d0ce)

CLI 原始发布 `2026-12-02T09:54:50Z`，同哈希 Desktop 发布在 `16:17:09Z`，越出当窗；较早面的不同工件和固定版本见[机构记录](../_sources/daily-20261203/DISCOVERY.md#关键筛选日期和归并)。[#5808](https://github.com/MoonshotAI/kimi-code/pull/5808)把后台通知并入真实对话组，而不是每次通知消费一个主要轮次；作者在 fullscreen 的通知重放和单测固定通知插入、渲染顺序与窗口边界。旧窗口可能先裁掉原提问，修复后这一类通知不再单独赶走主要轮次；不是无界显示、模型 token 开销下降，也不改 core/journal 的事实或恢复资格。

### [Claude Managed Agents for Amazon Bedrock 预览](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/)

AWS 原始 metadata `postDateTime=2026-12-01T16:00:00Z`，正好在本窗起点。AWS 运营 API 和 Agent 循环；[部署文档的运行分工](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock.html)规定客户 AgentCore Gateway 的 MCP 调用使用 Session role，内置工具在客户的 runner 执行，连接角色不是可任意启动执行环境的角色。[预览限制](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-limitations.html)区分原厂与 Bedrock 的可用能力；沿用 API 外观不意味着云间权限或工具支持完全可移植。掌握云端审计字段也不代业务副作用和授权正确性的验收。只采已发布的控制面边界，不外推所有地区、工具、会话恢复或安全 SLA。

arXiv 各项按对应论文的精确版本审阅。[模型和学习](../_sources/daily-20261203/ARXIV_ML.md)、[系统与 Agent](../_sources/daily-20261203/ARXIV_SYSTEMS.md)与[复核中定点补查](../_sources/daily-20261203/INDEPENDENT.md)保留停点和受影响对照。

### [PureLoRA+: Rethinking Joint Training for Multimodal Continual Instruction Tuning](https://arxiv.org/html/2612.00077v1)

§§3–5 图1、表1 与路由固定池消融：固定 LoRA A/B 参数预算对共享 adapter、联合专家、独立专家做对照，分辨跨任务单次更新干扰和各任务优化进程不齐。PureLoRA+ 用验证选择各任务 checkpoint，在冻结特征上做协方差匹配与路由温度；FLEX 上报告收益，UCIT/TriGap 在匹配已近饱和时增益较少。联合训练不总是指标上界，但等 LoRA 参数不等训练 FLOPs、expert 存储、评估或运行时 routing 成本。

### [Benchmarking Neural Networks on Formal Language Classes](https://arxiv.org/html/2612.00199v1)

§§2–4、表1：按语言构造取样，以每类 30 种目标语言对 Transformer、普通 RNN、LSTM 比较，并为同一语言重复多个训练模型。Transformer 对部分 star-free 更好，但所测非 star-free regular 没达到识别条件；能逼近部分 CFG 的有限精确率不表示识别无限语言。分离采样覆盖、有限长度、训练方案与架构理论的硬注意力假设。

### [Revisiting Rotary Frequencies for Multi-View Attention](https://arxiv.org/html/2612.00223v1)

§3 图1–2：整数偏移 Δ 下 ω 和 ω+2πk 相位等价，跨相机投影通常落在 patch 之间，原等价立即失效；§4 混合 coarse 与 patch-harmonic fine frequencies。§5 表1和 RQ2/RQ3 结合 WorldRoPE、RealEstate10K 与零样本 DL3DV 控制连续坐标与频率变化；面积足迹过滤或深度误差的反侧留存。结论针对 camera-conditioned fractional alignment，不从多个视角提升推普通文本 RoPE 外推能力或抗错误几何。

已写入 `MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#连续二维位置编码需要显式坐标身份)；仅采用上述有独立证据的边界。

### [Natural Language Dictionaries: Learning Interpretable Decompositions of LLM Behavior](https://arxiv.org/html/2612.00242v1)

§§3–6 表2–4 图2–3：训练软提示以区分行为内变异，再对应模型 activation 方向，由匹配描述与干预后输出评价。与 PCA、SAE 和专家分类对比，文字看来自然的方向可能并不忠实，跨集检测与方向特异性也不相同；Qwen3-4B-Instruct 核心实验中的人设/情绪等人口不代表全部模型行为。不给操纵具体安全行为的方法；评估器和同源模型可能同偏。

### [WM-TRUST: Beyond Perceptual Fidelity, Auditing World Model Trustworthiness and Causal Consistency](https://arxiv.org/html/2612.00270v1)

§§3–5 表2–3、图3–5 将预测与真实续轨对比，另用冻结帧 persistence skill 判断视觉相似是否只是静止，也按用途看错态与传播（不是同一单位或总体信任分）。GridWorld/iTHOR 的特定 causal-model 与皮相指标有明确差别，视频/合成/现实数据的假设及对照不共用；无通用因果、安全或隐私保证。

### [Espalier: Sparse Causal Interfaces from Joint First-Order Geometry](https://arxiv.org/html/2612.00450v1)

§2.1–2.4、§3.1–3.4 图1–2：固定任务/edge budget，在留出 GPT-2 Small IOI/Acronym 数据以有限 direct-mediation defect 检验选边；梯度近似保联合贡献的交叉项，固定其余条件确能改善多个 panel。主要量尺正好贴该优化目标，aggregate model distance 结果更混合；不能把传递反事实当子网络的整体充分性、唯一性或泛化。

### [Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression](https://arxiv.org/html/2612.00550v1)

§§2–4 图3–5：chunk 内各头的 scorer 保少量原 KV anchor，余项合成 summary；估计 head 对压缩敏感度分配 anchor budget；既有模型经适配在 prefill/decode 使用同种表示，以训练为代价避免只压历史或 decode 前临时丢 token。三 4B 基座含 full/hybrid 架构和若干现成压缩基线，长程/普通测试及 `attention-only` 与整体性能不同；不把 anchor 身份当完整历史、更不声称 exact dense 或可任意跨租户缓存。

已写入 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用-exact-entries-与残余-mass-共同归一化)；仅采用上述有独立证据的边界。

### [Beyond Perfect Noise Models: Robust Preference Optimization for Vision-Language Alignment](https://arxiv.org/html/2612.00564v1)

§3–4 表1–3、图2：TRIPO 将偏好标签腐蚀模型和降低异常样本梯度影响分开，在同 RLAIF-V/LLaVA-v1.5-7B 及人工翻转的设置对比 DPO 和 baseline。噪声率及 margin 对目标解释敏感；实际分布可能按样本/任务/视觉难度偏斜，不能由合成噪声提高分数识别标注者真偏好或整个 VLM 更安全。

### [Reciprocal World–Action Pretraining for Action-Only Control Across Embodiments](https://arxiv.org/html/2612.00657v1)

§§3–4 图1–3：独立加噪的未来图像、动作和 2D motion-track 在预训练双向交换信息；图像运动表征为没有控制标签的人类视频提供共享目标，原生机器人动作仍各有局部坐标。仿真和实物及耦合消融只验证给定本体，在线不必生成未来视频与训练不得无监督混读；任务跟踪、绑定校准和安全限制仍各自验收。

### [Acquire, Preserve, or Abstain: Student-Aware Factual Knowledge Distillation](https://arxiv.org/html/2612.00676v1)

§4–5 表1–2 图1–4 将 teacher 正误和蒸馏前学生状态做分层，观察正确新事实的习得难度及错误冲突覆盖已有答案。ApaKD 依 teacher 一致性、学生稳定性和分歧提出采纳/保护/不更新，双 teacher–student pair 和四事实 QA 支持窄性能分解。判断信号不是事实核验；回答保持不证明知识无变化，不免费移到推理分布。

### [RAVO: Reliability-Aware Visual On-Policy Distillation](https://arxiv.org/html/2612.00724v1)

§3图3、§4表1/消融：为共享学生快照的特权区域、弱视觉条件教师及完整图学生分别采样/验证，再决样本是否把 teacher logits 给 student-sampled prefix，另配 RLVR。和同 backbone post-training 比较支持‘crop 可见’不足替代 teacher 真能用；独立采样、评分和更强 teacher 额外训练付费。没有证任意任务样本质量可靠。

### [Equal Importance, Not Equal Area: Quantile Tokenization for Vision Backbones](https://arxiv.org/html/2612.00817v1)

§3式2/图2–4 用可微 CDF 反演分配恰好 N 个视觉区域，均匀密度退化为普通网格，并在 token 中心采位置编码。§4 对 attention/SSM 五种 backbone、低/高输入像素和匹配参数对照，区分模型 change 与额外像素；分类/检测局部受益不等任意任务信息份额最优。提取 importance 和重采样的延迟不能只算下游 N。

### [StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning](https://arxiv.org/html/2612.00844v1)

§3图 1–2、§4同时/单独移除位置保留和按代表数量对数校正，LLaVA-1.5 7B/13B 的窄 token 预算下显示两个补偿叠加才较接近未剪枝层间视觉比重。数量和少量无标定校准不恢复具体被删除证据/其 value，离线测量也不是所有任务可在同一集成 kernel 得益。

### [Residual Ordered Action Tokenization](https://arxiv.org/html/2612.00919v1)

方法图1–4 将 OAT 基码、残差码与交错顺序分开；表1–3 同时记录解码 token 预算、重构误差、模拟任务成功；真实图10试验少且特定本体。多码阶段增加生成预算和在线延迟可能性，灵活前缀不说明动作可安全执行/无限时域稳定。

### [Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents](https://arxiv.org/html/2612.00978v1)

§§2–4 图1–2 等给短动作/中间子任务/长指令树与 latent/物理动作接口，按来源对视频与操控数据对齐；训练模型共享参数、部署按动作候选调 world model，而不是每一步都生成完整视觉。规模和任务迁移对照应按 zero/one/few-shot、单任务或序列、sim/real、是否调用上层 agent 分开。指标同时受数据覆盖、监督、模型和 agent harness 影响；不以论文成绩跨厂商保证可控，不报未核价格、训练限制或安全承诺。

### [DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength](https://arxiv.org/html/2612.01075v1)

§§3–5 从基座确定参考 reward scale，改写可取零 strength 的训练目标，同时按两控制条件给多个奖励、保基座锚点。驻点与 KL 正则最优的联系依小强度近似；受测图像/人或自动分项不是任意旋钮值所称真实质量的单调保证。内部训练/采样评估与部署验证均付费。

### [Student Decisions Also Matter in On-Policy Distillation](https://arxiv.org/html/2612.01081v1)

§3图2 先以答案验证资格判断学生轨，再识别 teacher 低看 student 已选 token 的位置并施选择性锚定；§4表1–4图3 的两个 teacher/student 规模变化和组件消融分开测 acquisition 与 degradation。数学 verifier 能比较答案不保证 intermediate token 固定为真，采样质量回归、蒸馏/基线与最终任务人口分开；不是拒绝所有 teacher 改写。

### [It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models](https://arxiv.org/html/2612.01106v1)

§4.1–4.8、§5表1–2图2–3 对六个 base/instruct pair 保留逐任务 AUROC、同任务混合正负、标准化读取，并交叉交换 writer/reader；同权重用 completion 格式书写是关键对照。HumanEval/MBPP 与预注册规则支持 signal 随所写样本，而不证明微调本身移除了正确性信息，也不认证代码/安全；不可见失败、格式和任务困难度要分别控制。

### [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/html/2612.01237v1)

§§3–5.3 表1–3 图1–2 定义执行中隐藏触发的四类变化，与重排 proposal 的检索/CEM 和用已发生块的残差更新离散候选信念分别对照，控制 planner seed、预测次数、是否拥有 shift 线索。冻结 predictor 不等不学习部署状态；只在预定义候选族、合成训练与模拟测试中证效果，不保证识别任意动力学或控制安全。

### [Distributed MoE Pretraining with DiLoCo: Routing Stability Under Infrequent Synchronization](https://arxiv.org/html/2612.01273v1)

§§4–5.5 表2–5、图2–5 对 35 个训练设置，在同步与不同 local-step interval 比较 MoE/dense、路由专家重叠与分层参数漂移。路由分歧主要在较早阶段，选择性延后 MoE 部分相对共享层同步会使后期结果更差，部分 router-only 补救没有必要。真实训练机群/网络拓扑、更新实际字节、optimizer 和小模型覆盖限制迁移；不能由低分歧推出任意更稀同步或生产等质量。

### [Less Random, More Incoherent: Greedy Hadamard Alignment for LLM Quantization](https://arxiv.org/html/2612.01389v1)

§§3–4 用 flat-target surrogate 决定有符号置换，保持快速 Hadamard 结构，与随机旋转对不同层和校准来源对照；§5.1表1用 RULER-4096/2-bit asymmetric K与V 不同量化粒度测 KV。在某些层或校准代表性差时非统一增益，融合、校准搜索、导出 identity、prefill/decoding 真实成本要分开；不由离线分布或任务分数直接签净速。

### [Anchored and Aging: A Deep Dive into What Attention Sinks Do in Next-Scale Visual Autoregression](https://arxiv.org/html/2612.01437v1)

§§4–6 图2–5、表1–3 对镜像输入/固定网格、同图像码改文本以及冻结旧 cache 的 donor-value 交换做区分：早期网格锚点不必是空读，随后读者角色可变化。对比还需匹配 scale/source 与 readout；具体干预的关联不代表所有视觉/AR sink 是机制或 pruning 安全。

### [Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization](https://arxiv.org/html/2612.01578v1)

§4以扰动验证梯度提稳健子空间，组合目标把重复方向的边际贡献与单条近似程度拆开；§5表1–3、图2 在同候选与预算消融子空间和多样性项，跟随验证梯度的分布有选择偏向。频繁取梯度/训练 checkpoint 与选择费要计入，不能从少量训练题提升推广任务无关数据通用。

### [Time-Reversal On-Policy Distillation for Video LLMs](https://arxiv.org/html/2612.01875v1)

§3图1–3 显式区分中间层探针读到方向和模型输出能否表达方向；使用正/反视频的冻结 teacher 分布差作 student-prefix 蒸馏。§4表1–4 比同数据 SFT/不同 teacher 及移除组件，并看一般视频能力的非目标变化；对顺序不影响答案的视频不应强加翻转，不断言跨所谓因果、导航或动作世界模型皆有效。

### [Reusable Latent Reward Interfaces for Diffusion Alignment](https://arxiv.org/html/2612.02052v1)

图1、表1–4及图4 分开验证 noisy latent 评分、fixed critic 跨异 latent space 映射及下游 post-training/inference-time alignment，以原 decoded scorer 作为代价和质量对照。测试有 FLUX、Z-Image 等有限 backbone 并依各 noise/time 与 bridge 数据；跨尺度奖励、代理偏好偏差、bridge 训练和额外候选全付，不说任意 latent 或 generator 即插即用。

### [Refresh or Reweight? Two Kinds of Training–Inference Mismatch in LLM Reinforcement Learning](https://arxiv.org/html/2612.02058v1)

§3.1–3.4/表1 对模型/engine 产生的数据将可刷新 lag 和同权 engine discrepancy 分开；有界 importance weight 在目标质量超界（leak）时，偏差不可能全修，有限 top-K 只能估计。§4以刷新时/两次之间的 leak 作归因，再按预算切换刷新和截断；§5、附录表10–11 看九设置 stale/async/FP8/NVFP4 与有限 Qwen3（至 8B），种子差异、连续选择误差、原始 top-K 及同步/重新起动的总开销必须保留。只采可区分来源，不称重权重严格恢复链路。

已写入 `TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#moe-route-replay-也属于-behavior-policy-identity)；仅采用上述有独立证据的边界。

### [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/html/2612.02061v1)

v1 §§3–6 图2–5表1/2/4：用自然语言数据规范抽取或拒绝 HTML，而非改写内容；用快速过滤/选择与学生 extraction 级联近似，固定 Common Crawl 池比较 DCLM/Nemotron 及 157M/1B/2.9B 的 bpb、目标 MMLU 变化。保留提取幻觉、格式问题、域混合、预算/重复限制及模型评审并非真值。作者 [Open source pipeline](https://github.com/marin-community/generative-curation) 和 [Atlantic-CC HF 数据](https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0/commits/main)有本窗材料；未下载或计全量，不能由标称 17.1T 推出无重复、授权已验或零内容生成。

### [What and Where: Side-Decoupled Language-Image Pre-Training](https://arxiv.org/html/2612.02243v1)

§3 图2 让小 composer 集接 caption supervision、patch 路按冻结 SSL 空间信号保留，双向读写不是两个无联络的编码器。§4表3–5用同 Cambrian 与 Qwen3-8B frozen-encoder 口径对照视觉空间/语言，还看机器人指标；图4–5及表10–11区分传播、composer 数、预训练规模，局部梯度余弦不是因果充分性。不能由 depth/VQA 均衡签发任意机器人环境或计算同费。

### [A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization](https://arxiv.org/html/2612.02327v1)

§§3–5 的 canonical family 把 target 可观察性、额外计算和直接 policy 类的可表达性分开，group size 与 base 成功率决定未抽到罕见轨迹的风险；饱和会让组内优势衰减，不等各类代理优化无信号。格点/表格环境和小 Transformer 模拟只支持建模假设，非实际 GRPO/RLVR 的最优参数或可学保证。

### [The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent](https://arxiv.org/html/2612.02334v1)

§§2–4表1图2–5 用 Zipf 线性 bigram、相对误差和特定步长/振荡分布得 GD/SD 词表维度依赖，合成与 OpenWebText 接受的是缩减模型的预测，不是深层 Transformer、AdamW 或设备成本复现。局部阶数依阈值和分布，保影响稀有词更新的解释而不报通用训练加速。

### [OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights](https://arxiv.org/html/2612.02432v1)

§2–5 图2–4、表1–3 在 Qwen3.5 同 encoder 下分别核训练实际采样和原记录数，解耦蒸馏/视觉 LoRA/页级负例的控制，以及 MMEB-V2 36 图像 hit@1 与 24 VisDoc nDCG@5 的不同协议，不能拼成同一绝对指标。原件 [项目](https://ucsc-vlaa.github.io/OpenEmbed/)、[代码](https://github.com/UCSC-VLAA/OpenEmbed)、[HF 数据提交](https://huggingface.co/datasets/UCSC-VLAA/OpenEmbed-Data/commit/2f92e9500772f54bca28d26a94e90ecc7956b780)（12/01 20:57:21 UTC→BJT 12/02）及附录 L 明确发布边界；权重条款与不同数据许可单列，不声称也开放上游预训练或全量 provenance 已独立审核。

### [Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning](https://arxiv.org/html/2612.02448v1)

§3图2区别 token-score 与受序列比率影响的权重；§4图3表1等以运行比率 optional stopping 替代事后边界，于其假设下得闭式前缀期望，stop-and-mask 与 freeze-and-continue 不是同 policy。§5–6 表2–4 在相同方法不同 correction 对照 Qwen 数种规模/设置的训练 collapse 和 accuracy；存在前缀阈值、有效样本权重、请求支持和数据人群的成本。不是 token 居中加一个平均数，不证明任意有限样本或不含路由回放的生产训练都可靠。

### [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/html/2612.02452v1)

§3.1–3.3 在同历史匹配噪声的跨动作分支只对共同可见区域奖励，在闭环路径的 pose-matched revisit 对场景恢复另奖，并逐级引入 action/quality 与一致性；§4–5 表1–3 验单/多环和长度、训练消融与 VBench 的区别。没有运行时 reward 求解不等闭环状态已无误；其几何、语义得分和暂时同视角不是遮挡处真实状态保证。

### [Separating causal texts from non-causal texts is not evidence of entropy production in language models](https://arxiv.org/html/2611.23049v3)

当前官方 Replacement 链指向 v3；旧稿的结论不用于正面证据。v3 §§2.2/2.5 表1/4 比较整串重 tokenizer 与回拼已 tokenized 句块，复原前导空格后在所测文本消除二者不一致并复现原研究的统计量；§3–4 表明区分 causal/non-causal 文本仍不能认证 entropy-production 解释，固定或改比较设置会改变推论。是输入构造/证明目标的纠正，不外推所有熵概念或语言模型不存在方向性。

### [Recursive State-Augmented Language Models: Persistent Latent-State Adaptation of Pretrained Language Models](https://arxiv.org/html/2611.16375v2)

[v1](https://arxiv.org/html/2611.16375v1) 已给 latent-state 递推与稀疏证据回忆。v2 §§3–5,7–9 表1–3 图2–4 将预测、过滤和 frozen LM 的 gated write 分开，扩多 seed、超过训练 horizon、七接口及 stochastic exact posterior 对照。§9 表3 的两个分支都用精确 posterior 作辅助监督与验证 checkpoint 选择依据，并非只因假设空间小便自动学习正确后验；不要与附录另列的 oracle-free 人口混读。M=32 受限模型仍落后 full-context，附录 MultiRC 也偏弱；不是无损历史或一般后验估计。

### [Supervised Evidential Learning in Next-Token Prediction](https://arxiv.org/html/2609.26268v2)

[v1](https://arxiv.org/html/2609.26268v1) 已有 evidence 强度与 next-token 方向分离；v2 §§2–4 表1–2 图1–2 新 Emma、人工曝光注入与另一监督目标。根据 log concentration 与 count 做置信控制后有局部相关，注入的真实 count 增量并未相应直接传给浓度；自然未平衡人口下常数可胜。小型 character task 支持代理诊断，不能当个人实质 exposure 审计、校准或 deferral 保证。

### [What Is in a WER? Reproducible Evaluation of Whisper for Sudanese Arabic](https://arxiv.org/html/2611.35185v2)

[v1](https://arxiv.org/html/2611.35185v1) 的平均双声道操作使 SDN test 58 例几近静音；v2 §§3–5、附录表3 在保 checkpoints/decoder 的条件重解这部分并抽核不受影响控制组，再分 raw/basic/norm WER。个别模型趋势不与总 WER 一致；有些 WER 变化是正字法而非感知。保固定音频 fingerprint、分区、channel 变换、归一和受影响 sample identity；不据此推所有 Whisper 型号/方言。

### [Reinforcing Abstention in 3D-LLMs: Why the Starting Checkpoint Matters](https://arxiv.org/html/2612.00442v1)

v1 图1、§4表1–4：同点云构造可答题与缺失信息题，按同一 pair 要求一答正确一弃权，明确同一模型 frozen base/ft、从相同 checkpoint 出发的 GRPO、bare/non-bare prompt。GIW529 有的受测模型在明确允许弃权时接近可答题正确率上限；不同起点下训练收益不一致，不能只看拒绝率或认为多训练可普遍弥补视觉未知。模型和人评使用同 open-weight judge，样本构造和评分条件均限制对任意 3D 环境外推。

### [ImproveAnyTask: An Autonomous Post-Training Harness for Iterative Model Self-Improvement](https://arxiv.org/html/2610.06347v2)

[v1](https://arxiv.org/html/2610.06347v1) 已有错误归因、候选策略选择与执行的外环，不能把涨到 13 项任务当机制。v2 §3.3 式4、附录表4/9 在同一 checkpoint 用候选小样本梯度与 fix/keep 方向比，拆移除 probe 与只保 fix 的消融；选中后仍需有限执行/验证，梯度一阶 proxy 不能代全量准确率、长期不遗忘或环境安全。两次训练运行、共用开发集和受限时间资源不代表 episode/自动工具版权或安全合规。

### [When to Speculate, When to Learn](https://arxiv.org/html/2612.00081v1)

§§3.1–3.4、4–5，负载/短 burst 压力对照：同卡线上 drafter 训练不免费。以负载校准可达接受率→throughput 的边界，计剩余负载长度下的 output-token 净收益、更新所需数据与时间；切换 speculation/不开训是基线。EAGLE-3、Qwen3-8B/30B-A3B、多工作负载与离线 trace 段，短流量和近 break-even 可能不回本；不把仿真和真实求值合成 SLO。

### [UltraSim](https://arxiv.org/html/2612.00096v1)

§§4.1–4.5、6.1–6.4、局限：固定工作负载流/次序，只让网络决定时钟；逐 link 同步阶段、动态分派和 bounded packet pools 进单个 persistent GPU kernel，池空余不足显式失败。H20 比并行 CPU SimAI/ns-3、模拟单 collective 和工作负载，另有 8 GPU 同步 RL 实机校对；仿真能耗/流重排和 lossless transport 假设不能外推到动态线上拓扑或异步训练。

### [Execution-Bound Authorization](https://arxiv.org/html/2612.00103v1)

§§2.3、4、5–6：网关的 permission scope 和独立核准的精确 action 是不同输入；一次性许可与持有人/策略有效期、结果收据共同形成防御合同。安全证据以网关和审批状态可信、有效覆盖与原子消费为前提；AgentDojo 模拟中的 oracle/自动批准结果不相等，工具超时后状态 unknown 也不等无副作用。不是生产授权能力证明。

### [HalfBit](https://arxiv.org/html/2612.00416v1)

§§3.1–3.5、4、5–6：当 BF16 权重仍有副本而丢失 optimizer 单 shard，异主机保每行/列二阶矩 summary，并额外量化保热行 momentum，恢复方向/scale 而非精确重放。作者丢 shard 回放并按 200 步轨道、4 个无故障扰动参考估 lag；不同训练阶段/布局有不同拐点，物理吞吐开销是估算。不替代多机灾损 checkpoint；不等 bitwise optimizer state，也不保证邻近阶段的最终质量。

### [Certified Soft Aggregation over Facets](https://arxiv.org/html/2612.00507v1)

§§2、3.1–3.2、4.1、5–7：全局 top-k 会偏向少数 facet；每 facet 维护可合并 max-shift 的 numerator/denominator，在数值有限精度不声称 exact。删除 anchor 仍需扫描该 facet。截断边界由实际校验的 omitted softmax mass × value range 发给各组；sketch 只提案，超许可修复。评论等三服务语料的受限测量，读入比例来自带分数顺序候选假设，不是通用 RAG 答案正确率。

### [Copula](https://arxiv.org/html/2612.00629v1)

§§3.1–3.3、4.2–4.5、5–6、附录 A：地址含共享组、已声明输入请求身份和 occurrence；恢复时复用持久记录，新组隔离独立重复。在不重读同一地址、不探阅未读样本且请求身份完整并假定不同地址独立时，单 run joint law 不变；跨 run 有意 coupling，配对差方差只有正相关才降，重复估均值必须防虚假独立。延迟依赖控制流不在保证内。作者 A/B、prompt optimization、数据迭代和 code agent workload 的有限节省不替代真实环境稳定性。

已写入 `AGENT-WORKFLOW` [Ch81 Durable Execution 与 Replay](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay)；仅采用上述有独立证据的边界。

### [SpecRouter](https://arxiv.org/html/2612.00644v1)

§§2–3、4、5.1–5.4、7：预测不同 drafter 的可提交长度与设备/批形状上的成本分离；greedy 情形可离线在同 target 序列算各候选反事实标签，不要求线上遍试，随机采样另有条件期望。固定模型、16 负载，A40/H200 迁移仍需重新量 cost；预测读取、校准耗费、切换成本不可跳过，省的是 proposal 成本，不授 verifier 放弃校验。

### [RONDO](https://arxiv.org/html/2612.00673v1)

§§2.4、3.1–3.2/Fig.3、4–5：请求级 latent、局部积分网格/step、只读 conditioner 驻留；连续 batch 跑到最早某请求完成时再重排。按剩余工作分桶减少成段退化，启动条件和稀负载积攒会改延迟。pi0.5 配 8×Ascend 910C，闭环 fleet 是仿真；控制 cadence 与块送达不是实机安全或通用 VLA 质量证明。

### [Coding-Agent Leaderboard Harness Audit](https://arxiv.org/html/2612.00693v1)

§§3–5、7：model×harness 四格差分才检测 interaction，要求同任务、模型检查点、harness 配置、预算/重复政策和时间协议，按 task 配对误差。两公开榜前 20 部分有拓扑闭合四格但没有干净对照；不能定谁更好，也不把补几条历史得分等同统一重跑。

### [SiftMax](https://arxiv.org/html/2612.00706v1)

§§2.2、3.1–3.2、4.2–4.4、5：把量化 IP 边界传到 token max、文档 MaxSim，再用 1-bit 初筛和多 bit 条件细化；结果是量化分数仍有误差。固定 dense 候选基准在特定 MaxSim-ranking recall 的 QPS 比较，不是 corpus 真正召回、精确 rank 或通用部署。

### [ASHE](https://arxiv.org/html/2612.00764v1)

§§III-A–C、IV、V、假设：所有放置合成同一 stage co-location 连通分区，RDMA 共享对象在组件内仍保逻辑 stage offset，各 rank 后台处理本段 elastic averaging。要求跨组参数顺序相同和本地 stage 在组件连续；去组间 barrier 不等同步 SGD 或任意 staleness 保证。32 GPU 异构下有配置无法用全量，分别比较匹配 batch 的 throughput 与等时 loss；不是逐 GPU 等布置纯因果。

### [Shared System Prompt Eviction](https://arxiv.org/html/2612.00909v1)

§§II-C、III-A–G、IV：当同一可复用只读 prefix 已按共享页一次驻留，单请求免逐出不等再占一份私有预算。对照用 Nebius 固定 SWE-agent 归档窗口，没有运行 agent；公开/免除/相同总读入跨度三种分账，四个模型测工具说明回忆与下一命令格式，有少数 private history 指标不支持不变。共享前缀延寿争用、私有 CoW、隔离及真实完成率/并发均需另测。

已写入 `INFER-PAGED-ATTENTION` [Ch47 Prefix Sharing 与 Copy-on-Write](../../../../books/part-05-inference-system/47-pagedattention.md#prefix-sharing-与-copy-on-write)；仅采用上述有独立证据的边界。

### [SWAN](https://arxiv.org/html/2612.00940v1)

§§3.2–3.5、4、5：将精确参数相等扩为“可证宽结果覆盖真实读请求，并能精确投影”；依赖 footprint 的真实版本、纯读语义与失败回原串行。相同 probes 才有相对 exact-match 可服务集合包含关系，不等批预算和全程延迟占优。SWE-bench/BIRD/GAIA 的有限验证不授写入投机、跨版本复用或外部副作用。

### [Greedy Evaluation Noise](https://arxiv.org/html/2612.01085v1)

§§3、4.1–4.4、5–6、Tables 3–4：Qwen3 1.7B/GB300 HTTP 探索与 4B bf16/固定 caps 的 Blackwell 离线预注册对照分开。输出字串一致、评分 flip、均值 gap 是不同合格条款；跨卡 confirmatory pair 与 order/cold compile 的描述切片分开。batch invariant 在同内核表家族局部通过、GB300 仍不；还需固定截断和 evaluator 随机种子，不能把一次 warm greedy 的地板当通用 repeatability。

### [CAR-KV](https://arxiv.org/html/2612.01105v1)

§§III-C、IV、V：在已选视图下度量新视觉项的边际 attention 重构质量，不按静态全排序；跨轮仅传当前所选之缺失项，接近的是独立构造相同 sparse 视图而非 dense 结果。Qwen2.5-VL/LLaVA-NeXT 具体 VQA/原型、逻辑带宽和 P50 follow-up 不等混合在线 SLO；视图/encoder 变更须失效。

### [Refusal Loop](https://arxiv.org/html/2612.01151v1)

§§2.4、3、4–5：安全层拒绝只证明违反装载 policy，不保证 policy 自身源于权威。运行机构需要让争议走独立可信证据、明确修正与再审批，不能让 actor/refusal 提示互相带入新权限。以 AgentDojo 归档状态控制可见证据、采样和实际 effect；恢复与错误写入的 trade-off 不外推到真实服务。

### [Execution Evidence / WITNESS](https://arxiv.org/html/2612.01175v1)

§§2.2、3.2–3.4 定理、4.1–4.7：prose 工具说明不是后端语义证据；在隔离、可比后端和版本约束下，以可核证据缩小可能语义、由可信 gate 决定提交，仍不确定则停/升级。状态竞态和未完成 action 可让安全读与隔离执行看起来相同，不能自动签重试。以模拟支付/工单和有限版本证据为例，不认证所有外部生产 API。

### [ForkTide](https://arxiv.org/html/2612.01191v1)

§§3–6、7 评价与范围：immutable ancestor 作为可共享对象，私有分支只恢复 adapter 管辖的工具边界状态；到达处再用工具 contention/cold start 区分同机 COW 与租约保护的迁移。GoogleTest、pytest、Git 等 adapter 的阶段对象/可追溯产物限定；不支持任意内核状态、进程中途透明快照和权限旁路。

### [Preserving Optimizer Updates When Experts Move](https://arxiv.org/html/2612.01222v1)

§§3.1–3.4、4.1–4.5：同 gradients 也可能归约次序不同而改变 clip 与更新；保持逻辑 token/聚合与 backward 写入契约，新位置产生 native chunk partial 并送原 rank/launch/slot，固定 rank group 复原 clip 再由当前 owner 更新；跨槽 DDP 缩放反例说明只改归约不够。实验限数种 Qwen3/OLMoE/Granite、匹配 slot/核、迁移前后检查和单次 step/workload，不是可任意重分片或异构。

已写入 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 EP动态放置](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill)；仅采用上述有独立证据的边界。

### [AttnEx](https://arxiv.org/html/2612.01233v1)

§§3.1–3.5、4、5：稀疏 attention indexer 自身也昂贵；以逐层 coverage-loss 预算分 heads、变 head 数评分，再做单遍 streaming top-k，而不是所有层同一索引容量。coverage 是校准代理、不会保证输出等价；稀疏 indexer 测量与端到端其他成本分开，目标模型/长度变动须复验。

### [Dual-Band Attention](https://arxiv.org/html/2612.01823v1)

§§III-A–C、IV-A–C：双带规则采样补单反对角遗漏，折叠向量与融合实现避免物化，再把可变块支持压到 CSR mask。与 XAttention 共享同等保留数的局部选择对照；A100 等在有限模型/层/128K 条件测 mask 与 sparse-attention 时间，近似块分仍可能漏关键项；不拿微核测速作完整服务时延。

### [EnterpriseSim](https://arxiv.org/html/2612.01881v1)

§§3–5、Tables2/5/6：把用户目标、SQL invariants、未经许可的 commit、重复、clean exit 分账；pg 回放的 action 请求、actual row diff 与状态 hash 是 evaluator 证据，不由文字理由替代。模拟多部门事务、有延迟/竞争的受控对照支持独立 grading 层；CLI/hints 与 gate 差异不证明任意企业系统合规。

### [SealKV](https://arxiv.org/html/2612.02036v1)

§§3–5、附录实验：recent 未封块与 sink 保 BF16，满块才做 trellis quantization，并将码读取与 attention 内核衔接；不需要离线校准不等无编码开销，cache bytes 也不是峰值 HBM。Qwen 有限长推理和硬件对照，低 bit 的质量损失、写入成本和有限窗口约束仍在。

### [Anchor](https://arxiv.org/html/2612.02283v1)

§§3.1–3.3、4、5.1 及限制：技能 prefix 摘要同时保知识重构和工具动作；顺序切换目标会损记忆，蒸馏加持续重构。按窗口出每层虚拟 cache、冻结底模的 K/V 投影；离线训练/H200 与在线复用分别核。DomainBench 的工具 F1 是已知技能可观察下的 proxy；SWE-Skills 上所测压缩没有超过 no-skill 基线，任务 headroom 的差异不能外推；不当作权限缓存或稳定基座等价。

### [Gradient-Aware Scheduling](https://arxiv.org/html/2612.00091v1)

§§2.2–2.5、3–4：把生成长度和 rollout 版本落后连到 stale policy divergence，校正与限 lag 分开，作者在 MBPP 受控异步 rungs / 多 seed；不能作任意难度·曲率关系或实时吞吐证据。

### [Defense Reporting Audit](https://arxiv.org/html/2612.00254v1)

§§3–6：三个独立取样框比较的公开论文很多缺 attacker access、适应性对照和 judge 验证；模型双编码又有作者逐码确认，定向样本不等全领域或漏洞实测。仅保防御评价元数据。

### [Document Transcription Causal Audits](https://arxiv.org/html/2612.00531v1)

§§3–6：固定目标像素只换周围数量、同目标核可读性，发现统计/算术一致的错读可蒙过下游校验；限定少数实际财经文档与受控改页，不能由校验一致代视觉 provenance。

### [Continual Orchestration Bench](https://arxiv.org/html/2612.00604v1)

§§3.1–3.3、4–6：重复跨服务流程的组织规则可改而工具目录不变；固定任务环境分变更前、shock 和恢复，旧经验可能留错。模拟企业成功/成本不证明真实业务政策适配。

### [CBCL](https://arxiv.org/html/2612.00741v1)

§§3–5、资源限制：动态安装 content-addressed 的有限可判定协议，且有共同 verifier 看见最终到达的签名消息才有 accountability；合法消息与事实真假、资源消耗、业务许可不同，不是通用 Agent 互操作实现。

### [QC Rewind](https://arxiv.org/html/2612.00779v1)

§§3.3–3.5、5–7：SGLang thinking 若早于 commit 有窄检查政策可撤销并从保留 prefix 续算，无需独立快照；预算耗尽及普通全文 hallucination 识别的反证须保留。模型/任务窄，已流出的结果或外部 action 无法撤回。

### [Instinct-Reranker](https://arxiv.org/html/2612.00868v1)

§§2.3、3.2、4–5：同独立候选输出同时做排序及选择/空证据决策，相对 rank 与跨查询阈值分账；多个 rank/decision 基准，prior shift 仍需独立标定；高概率本身不授事实或拒答。

### [HybridSpec-CUA](https://arxiv.org/html/2612.00870v1)

§§3.2–3.4、4、限制：弱提案与强 review、按后果升审，不将所有写都归“可撤回”。OSWorld/WeaveBench 是受控场景，semantic review 和 forward correction 均不保证结果等价、权限或真实环境可恢复；不复刻操作。

### [Speculative Loop](https://arxiv.org/html/2612.00989v1)

§§3.1–3.3、4.1–4.3：共享循环层在浅层起草、按目标深度验证，深度与窗口联动；更多接受 token 可吞掉算力收益。Huginn/Parcae/Ouro 固定 checkpoint；复用既有计算须额外充分条件，不以循环层相同批准所有 hidden cache 复用。

### [Proceeding After Seeing](https://arxiv.org/html/2612.01056v1)

§§3.1–3.3、4、5.1–5.5：真/假同句话的仓镜像、已读反证和是否在行动前纠正分别测；真实仓样本上的对照不证明面向任意用户或权限的 policy，探针分也非真实 task 成功。

### [EGBO](https://arxiv.org/html/2612.01200v1)

§§3–4、5.1–5.5：固定召回证据与 reader，仅训练组织证据的结构蓝图；预付 reader execution 评估用于 RL 代理奖励，保固定 reader 族/多跳 QA 范围；不能把冻结证据上的提升当检索或全流程预算改进。

### [MOV-Evol](https://arxiv.org/html/2612.01258v1)

§§3.2–3.4、4–5：来路可回查的经验先归并适用条件，再区分指导/补充/冲突，离线用 outcome 检验新版本；ALFWorld 与有限域实验不能授任何自主权或真值；仍要另测错经验组合。

### [CARVE](https://arxiv.org/html/2612.01288v1)

§§2.3、3–5：稀疏 recompute 从单 token 变为交互的 chunk pair，并显式压噪的 KV scale；共享实体可能误导，检索输入构成也影响回归，离线质量或 TTFT 不保证通用原始 KV 无损。

### [Muse](https://arxiv.org/html/2612.01295v1)

§§2.2–2.3、3.1–3.3：云端先问可复用视频记忆是否够，缺证据才触发端上传；Jetson NX/A40 的受限 uplink 模拟，熵只代理不确定、额外帧选择会漏证据，不当作真实网络成本或隐私证明。

### [zk-Sable](https://arxiv.org/html/2612.01392v1)

§§3–6、实验限制：把已承诺的整数 transformer 推理与每个批请求私有 proof 分开；以可信绑定的 verifier/equivalent circuits 为前提，固定开源权重/已测 GPU proof setup/cost，不证明模型回答真值、外部 tool effect 或任意模型可替换。

### [Yuanbao-Reranker v1.5](https://arxiv.org/html/2612.01429v1)

§§2.1–2.4、3–4：FFN/可用时 GQA 与深度一起裁剪，在全深恢复阶段给前缀排序监督，再截短输出稠密产物，保持 scoring 接口。任务面板 nDCG 退化可见且 FLOPs 是分析量；不承诺真实吞吐与新域阈值。

### [DC-Bench](https://arxiv.org/html/2612.01503v1)

§§2–5：固定当前观察只改早期决策必要事实，配对行动必须翻转；分开记忆可检索性和固定读出策略正确用事实。八域复合模拟/双边样本不证明实机长期记忆，提取成功非实际使用。

### [Mighty Models, Terrible Teammates](https://arxiv.org/html/2612.01514v1)

§§3–5：隔离成功与是否把私有约束传递给下游分账，controlled transcript 固定表述长度/语气，看任务接管反退。合成关系和有限 frontier 模型，不等真人协作或行业绩效。

### [PéPITE](https://arxiv.org/html/2612.01720v1)

§§3–4/Table 1–2：保留原 2D 坐标并用 image-only selector 以便多请求重用；ScreenSpot-v2/Pro 与同预算随机裁剪及缩图比较。剪掉一半 image token 也不省 vision encoder，仿真吞吐和 UI grounding 不认证任意图小目标或线上 SLO。

### [AlignKV](https://arxiv.org/html/2612.01782v1)

§§2–4、Flag-in-Haystack：逐 token 淘汰会把不可替代字符串切碎，改按块保留并用 FullKV future-use 监督和 anchor 选择；锁样集后新 128 个 32K 序列压力案例只测 exact readout，不能等同所有开放任务或所有压缩准确率。

### [ReleaseSynth](https://arxiv.org/html/2612.01824v1)

§§2.4–2.5、3–4：版本差拆解出功能单元，构造可以运行的较大功能目标；reference 与 teacher trace 可验性筛过仍有选中偏差，benchmark gain 不证明完整版本交付或跨组织可维护。

### [Code Slop](https://arxiv.org/html/2612.01914v1)

§§3.2–3.3、4.1–4.3、限制：在同任务分别测 spec utility 与静态代码体量/复杂度/债务，比较末尾和途中 monitor-trigger cleanup。SWE-EVO/三模型/三 seed 的受限结果不保证静态指标就是人类接手成本，不自动触发真实仓大范围重写。

### [D-ACR](https://arxiv.org/html/2612.01976v1)

§§3、4.1–4.3：查询时选择相邻对话片段而非写入时固定切块；记忆基准及不同 retrieval units 的对照，历史编排与预算会影响结果，不能当当前事实或权限 truth。

### [Selective Feedback Retrieval](https://arxiv.org/html/2612.02064v1)

§§3–5：先取第一轮证据句，再以 residual query 补找外部候选，不从生成式 reasoning chain 强行扩出无证信息。固定检索器与几项 multi-hop QA 的补证对照，不证明已读完必要证据或任何 domain 都更便宜。

### [When Does Feedback Help?](https://arxiv.org/html/2612.02313v1)

§§3–5：同失败边界区分执行结果、评分、自己反思、LLM review、生成的测试和人类 hint；难度/初始状态塑造收益。受限 coding problems 不等真实软件运维或 universal feedback ranking。

### [AETHON](https://arxiv.org/html/2612.02318v1)

§§3–5、Data Partition：轻量输入层在模型调用前记录声明阈值，验证内与四个外部样本的判别力显著分离，属于同既有观察重分析。不能声称替代可信来源许可或完整输出防护，不记录可操作攻击。

### [PickPack](https://arxiv.org/html/2612.01902v1)

§§3、4.1–4.3、5.2–5.7：先把 Q–K 相对位置映回训练窗口，后用当前 tile 映射分数与已保留 tile 摘要判断能否跳算；不是独立于映射的统一稀疏掩码。分开同映射 dense/sparse 和 4M 的有限检索评价；固定 Qwen 等模型的任务/硬件结果不是业务质量、容量或线上 SLA。

### [World Decision Model](https://arxiv.org/html/2612.00802v1)

§§3.2–3.3、4.2–4.5、6–8：Actor 独立的防御核验器从可信任务授权与可见执行记录建立决策状态，区分对副作用的预测、批准建议和可信 gate 实际放行。四种归档评估与消融不能证明主动取证、闭环阻断或线上授权效果；正文印制 Nov15 不是可证公开日，认领官方 12/02 New。

### [Revisiting Agent Horizon v2](https://arxiv.org/html/2611.32415v2)

§§4.1–4.2 定理9–12、§§5–6/表2、附录 C vs [v1](https://arxiv.org/html/2611.32415v1)：新增终点成功率相同却有不同前缀规律的观测等价构造，以及同实例换长度、固定 checkpoint 的确切检验；受控任务四项试验说明要区分长度与题词措辞，作者预注册是内部时间记录、非外部签时。METR 二次分析只识别终点曲线，不能外推实际逐步 hazard。

### [Lightweight Prompt Adaptation v2](https://arxiv.org/html/2502.14211v2)

§§3.1–3.6、4.1–4.3 vs [v1](https://arxiv.org/html/2502.14211v1)：邻版把整提示顺序迁移拆成跨域共用 scaffold 与任务残差两个可分别评估的对象，分开共享骨架的迁移与适配后提高。不把受限任务误差改进当新场景零样本或可跨版本复用任何 Agent 系统 prompt；不采用专门应用案例。

### [CXL Shared KV v2](https://arxiv.org/html/2609.10790v2)

§4.9 vs [v1](https://arxiv.org/html/2609.10790v1)：新增拆开的 prefill/decode pod，通过 shared CXL 区或 Mooncake/RoCEv2 传同次请求 KV，只测原请求 TTFT 含搬运；这不是此前的跨节点 prefix reuse 实验，没有同一分支验证的 cache hit/混合负载结论。写入、复制及 gather 路径限制另算。

### [Octopus v3](https://arxiv.org/html/2611.06956v3)

§4.3/表5、附录 B/表11 vs [v2](https://arxiv.org/html/2611.06956v2)：v2 已有训练 policy 与 fork 对照；v3 的真实新证据是同 runtime 的 Qwen3.6-27B 仅以提示学调用，无额外训练，比较同模型单长窗与多次独立短窗再汇合；检索预算/策略提示并非全部相同，不能孤立归因给某微小机制，也不证明所有大小模型无需训练。

### [Which Signal Should Select a Compressed LLM? v2](https://arxiv.org/html/2611.35558v2)

12-02 Replacement；[v1](https://arxiv.org/html/2611.35558v1) 已有固定候选池内短恢复后任务分与 KL 的对照。v2 §§4.4–4.5、表4、附录 J–K 新增 0.5B Qwen 和 Llama 模型，在同一延迟档用相同候选对，选择和验收用彼此分开的任务样本。短恢复后的任务分在所测排序更稳定；这不等前瞻选优总占优，新增小 Qwen 的候选池存在零步任务分相当或更好的反例。候选池构造、额外恢复和零样本评估成本都要分账；不外推通过步数、模型规模或线上性能。

### [MolmoWeb 2](https://allenai.org/papers/molmoweb2)

§4、表6–7/10 与 [Ai2 发布](https://huggingface.co/blog/allenai/molmoweb2)：官方发布 `2026-12-02T15:46:01.261Z`（北京时间 23:46）。并行分开 rollout/训练、允许途中刷新；任一 turn 越过允许版本落后时丢弃整轨，保留样本做带校正更新。缺可信 deterministic ground truth 的站点依赖受限截图/轨迹 judge；附表小模型同步/异步对照不可作全模型因果或公网站点自治保证。家族发布不是所有 artifact 的各自 UTC 时间。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。各项定点重开条件如下：

- [Google Research 论文](https://research.google/pubs/)及 [DeepMind Publications](https://deepmind.google/research/publications/)没有可枚举的 12-02 北京时间技术论文公开记录及停止边界；邻接博客不能替代目录。获得对应官方快照、带日期 feed 或具名发布正文后，只重开该切片或该条目。
- [Meta FAIR 论文旧入口](https://ai.meta.com/research/publications/)不可用，新 Research 卡片无当日完整论文索引；恢复需官方 12-02 论文清单/存档或具名稿正文和日期，不以旧卡片推零。
- [Qwen Research](https://qwen.ai/research)当日模型研究目录无可核切片；[官方客户端与接口排查](../_sources/daily-20261203/DISCOVERY.md)返回页面壳或无足以断定当窗的条目，已核 Code 不能替代模型目录。恢复需官方当日模型目录/稿件；若追具名 Qwen4 小模型，仅接受官方技术正文或带版本和公开日期的权重/代码原件。
- [DeepSeek Research & News](https://deepseek.com/en/news/)可见目录与 API Changelog 不能复原本窗研究切片；待官方当日公开目录或已知家族的确版正文与原始日期，定点恢复，不重扫旧 API。
- 腾讯混元沿既有暂停；仅用户明确解除后，从官方 Research“全部”恢复 12-02 有关条目。不用镜像绕行，不以空壳作零。

窗外线索（不阻塞本窗）：Google [Gemini 4 Live 与 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)主文 `2026-12-02T17:00Z` → BJT 12-03，仅在相应下一报告窗口恢复主文、精确模型卡及 API 发布合同。Kimi 同 SHA Desktop 以及越界 Qwen Code nightly 亦按自身 BJT 日期处理，不复制已审的同一行为。

## 6. 复核

复核者：日报非作者独立复核（主协调智能体）；实际书稿写后由模型证据、系统证据两位非写入者分别复核。
结论：通过

逐项核对 103 个家族的公开日期、准入、精确版本、证据段、评分及 Books 处置；复算 96 项 arXiv 的榜单栏位与版本，并与 12-01、12-02 日报定点核对首次公告重复。核验 7 项机构或表外发布的来源链和日期边界；Google 的语音发布留次窗，微软 Slate-ANN 的 7 月原始发布不按 12 月论文重计。对纠错、实质修订、授权与设计反证的边界项重点查证；抽查看似相关但未入选的综述、愿景、单域应用、通用 RTL/回收、纯书目与 artifact 更新。抽查不覆盖全部 1,972 条宽榜，详见[定点复核笔记](../_sources/daily-20261203/INDEPENDENT.md)及两份证据切片。将没有改变设计结论、只增加有条件替代方案的材料回归标准审阅；5～6 分不默认深审，有明确安全合同变化才加深相关部分，重要修订不重复评分。

六处整合逐一核到 ROADMAP owner、书稿正文、前后衔接与反证；三项已有覆盖均核到实际承载段落。未复现实验，未从作者测量签发生产延迟、吞吐或实际执行安全。本窗可执行工作已闭合；§5 外部限制和暂停保持隔离。V3 校验、42 项窗口回归、Markdown 与本地锚点、`git diff --check` 均通过；本轮未 stage、commit、push。
