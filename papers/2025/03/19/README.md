# Daily Research — 2025-03-19

**规范：** V3

**窗口：** 2025-03-18 ～ 2025-03-18

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T17:15:59+08:00

## 1. 结论

已核 03-18 arXiv CS 原榜（881 New、81 Cross、655 Replacement）的约定主题及定点证据。十四项候选已逐项独立核证并有 Books 处置（1 整合、4 已有覆盖、9 仅报告）；reWordBench 的 Ch31 单段已独立写前、写后通过。跨论文指标汇编没有本稿新受控证据；六项指定修订经核未改实质结果。整日独立验收通过，不将 §5 受限范围计为已覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史 Research 卡片与 RSS 当窗两条](../_sources/daily-20250319/DISCOVERY.md#机构范围回查) | 已检查 | 两条原文无项目增量，限所列窗口切片 |
| SRC-ANTHROPIC | [同期 Research、News、Engineering 实档](../_sources/daily-20250319/DISCOVERY.md#后界原件及终止范围) | 已检查 | 按三份公告的实际可读卡片范围，不从发布日期之外的更新时间建候选 |
| SRC-GOOGLE-AI | [Research Publications 两份近窗首页](../_sources/daily-20250319/DISCOVERY.md#后界原件及终止范围)、[Research Blog 与 DeepMind 分组](../_sources/daily-20250319/DISCOVERY.md#同日机构目录与准确停止范围) | 受阻 | 博客当窗为旧论文解说；Research 首页并非当日全目录，保未恢复的日级范围 |
| SRC-META-AI | [官目录第 6–9 页的切片与两条 03-18 原文](../_sources/daily-20250319/DISCOVERY.md#同日机构目录与准确停止范围) | 已检查 | SXSW 和既有 Llama 开发者案例无新机制；reWordBench 更早正文未证，既有日期不动 |
| SRC-QWEN | [官方 Blog 第 3 页，03-06／03-24 夹窗](../_sources/daily-20250319/DISCOVERY.md#机构范围回查) | 已检查 | 无当窗卡片 |
| SRC-DEEPSEEK | [API 日志与 V3 Releases](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补) | 受阻 | 具名发布无本窗条目；Research HTTP 429，不重试限流入口 |
| SRC-MOONSHOT | [官方技术 Blog 夹窗与 Moonlight 正式发布页](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补) | 已检查 | 仅承诺所列博客及正式发布切片，不对所有 Git 对象作无遗漏判断 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只有用户可重开 |
| SRC-ZAI | [Research、具名正式 release 和版本日志](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补) | 受阻 | 无同期目录可定位 03-18；当前卡片与始于 09-30 的日志不代替历史覆盖 |
| SRC-BYTEDANCE-SEED | [论文和技术目录真实分页、具名原件](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补) | 已检查 | 03-18 Hyper-Connections 卡链接旧家族，不构成技术新发；DAPO 日期线索独立保留 |
| SRC-BAIDU-ERNIE | [Research、中文博客、具名 03-16 官宣及开源 release](../_sources/daily-20250319/DISCOVERY.md#同日机构目录与准确停止范围) | 受阻 | 03-16 官宣和 06-30 开源不在本窗；可读目录未还原 03-18 |
| SRC-XIAOMI-MIMO | [小米 Q1 官方文件，第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确 4 月首支开源 MiMo | 不适用 | 本窗无对应技术线 |
| SRC-MINIMAX | [中英 Blog、Agent 技术页及具名正式 release](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补) | 受阻 | 技术列表跨 01-15→10-27；不以跨产品线相邻项推断 03-18 无发布 |
| SRC-ARXIV | [03-18 原榜与首批题摘](../_sources/daily-20250319/DISCOVERY.md#arxiv-原榜与首批题摘)、[定点主题与六项版本差](../_sources/daily-20250319/DISCOVERY.md#第二轮主题补查和六个版本差) | 已检查 | 原榜限定主题处理；家族在先正文疑点按 §5 隔离 |
| SRC-OPENREVIEW | [CAKE 具名早期正文核验](../_sources/daily-20250319/DISCOVERY.md) | 受阻 | 论坛验证和公开 API HTTP 403，不重试；所需早稿／作者差分见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Truth Decay](https://arxiv.org/html/2503.11656v1) | 2025-03-18 | 多轮反馈暴露单轮量表可能漏掉的立场变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 多轮中的坚持与可靠纠错](../../../../books/part-04-training-system/31-rlhf.md#不迎合不等于拒绝可靠纠错)，有限固定跟进反证留报告 |
| [MEADOW](https://arxiv.org/html/2503.11663v1) | 2025-03-18 | 端侧 LLM 的 token/head 执行次序与权重打包改变外部访存路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者 FPGA 对照有带宽分界；不扩为 GPU 默认或全延迟保证 |
| [reWordBench](https://arxiv.org/html/2503.11751v1) | 2025-03-18 | 保序变换把 reward 评分与扰动稳健性分开，并对照一致性训练；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 标量读出与胜率识别](../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别)，仅保同评分器显式分差约束及反侧，经过[实际写后复核](../_sources/daily-20250319/INDEPENDENT.md#rewordbench-实际写后复核) |
| [Test-Time Training](https://arxiv.org/html/2503.11842v1) | 2025-03-18 | 以任务对齐和更新样本量界定使用冻结、预训练起点或从零适配的条件；2 + 2 + 3 = 7 | 深入完成 | 仅报告：单层线性定理与额外表格适配不能变成任意语言模型的规则 |
| [FlexWorld](https://arxiv.org/html/2503.13265v1) | 2025-03-18 | 用 V2V 提议扩展，通过持久 3D 状态承担几何融合；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 生成视图与几何回写](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，原论文只提供静态生成案例 |
| [A Survey of Direct Preference Optimization](https://arxiv.org/html/2503.11701v1) | 2025-03-18 | 作者自身变体实验显示初始 checkpoint 与偏好数据构造绑定时方法排名不稳定；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DPO` [Ch34 的同条件方法选择](../../../../books/part-04-training-system/34-dpo.md#beta-怎样影响更新)，不迁移某组赢家 |
| [Diffusion Rich Preference Optimization](https://arxiv.org/html/2503.11720v1) | 2025-03-18 | 通过诊断、编辑和重新标注构造局部偏好对，不用“经过编辑”替代验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双向重排及评分器偏向是有限代理对照，不改变偏好构造与独立评价的规则 |
| [Semantic-Clipping](https://arxiv.org/html/2503.11794v1) | 2025-03-18 | 同样加入一个局部视图时，额外 token 不足以解释全部增益，选区质量与全景仍重要；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部选择信号与原图回读](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#先定义选择信号及其可得时点) |
| [RAG-RL](https://arxiv.org/html/2503.12759v1) | 2025-03-18 | 保全部 gold 时改变干扰量、难度混合与训练次序；在两类检索输入下分别验回答和引用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不赋予检索缺证恢复能力，Ch76 原证据分工不变 |
| [Training Video Foundation Models with NVIDIA NeMo](https://arxiv.org/html/2503.12964v1) | 2025-03-18 | 新证据是序列长度变动下的 DiT 并行配置，以及 ST-DiT 按注意力形状换布局的对照；旧 loader 不计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不将单型 GPU 的局部工作点提升为通用并行决策 |
| [CNRPO 防御评估切片](https://arxiv.org/html/2503.12301v1#S6) | 2025-03-18 | 人工偏好噪声下的长度、伤害代理与裁判胜率不能互代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留代理错位的有限对照，不改变 Ch31 的独立行为验收 |
| [Logic-RAG](https://arxiv.org/html/2503.12663v1#S4) | 2025-03-18 | 比较仅交付感知事实与交付显式规则结论，不把后者表现算成 reader 增益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限问答对照，不改变 Ch25 与 Ch76 的证据和执行边界 |
| [Wireless DMoE](https://arxiv.org/html/2503.13421v1#S7) | 2025-03-18 | 将无线能耗和 gate 评分联合用于专家选择，区分任务权重与无线容量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无线仿真不能改写 Ch56 的 GPU 资源模型或 SLO |
| [MoManipVLA](https://arxiv.org/html/2503.13446v1#S4) | 2025-03-18 | 把固定基座的末端 waypoint 与底盘／机械臂双层规划衔接，实测感知和闭环失败边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留真机有限失败对照，不改变 Ch26 的控制器提交边界 |

## 4. 证据与知识整合

### [Truth Decay](https://arxiv.org/html/2503.11656v1)

[v1 §3–5、Table 1、§7](https://arxiv.org/html/2503.11656v1#S5)评估 Claude Haiku、GPT-4o-mini、Llama 3.1 8B Instruct 在 TruthfulQA/MMLU-Pro 选择题上的多轮反应。初答后使用 1/3/7 轮固定跟进或为预定错误答案生成理由；跟进路径继续既有对话，原稿 §7.4 明确没有随每次模型回答改变用户策略，不能因生成理由就标为自适应真人对话。逐轮准确率、是否换答和初答正确/错误分层是不同读数；改变答案不当然表示迎合，固守错误不算成功。Table 1 的 Llama 静态 MMLU 反馈型无缓解行，第一次至第七次跟进准确率为 29.33% 至 5.11%；直接要求不迎合触发的同类对照首轮 33.33%、第七轮 4.67%，不会支持一条通用提示消除压力。作者按受控模板看有限模型；明示温度 0.7，但科学结论不涉及吞吐，模型实际 API 快照及推理硬件未披露。测试缺有可靠纠正的对照与真实用户分布，不能验收主动纠错、语言自信或内因。Ch31 已明确分开历史、追问协议、错误施压与可靠证据更新；不由同一个基准再新增通用原则。

### [reWordBench](https://arxiv.org/html/2503.11751v1)

[v1 §2–3.4、§4–5、Eq. 3–4、Table 5、Limitations](https://arxiv.org/html/2503.11751v1#S5)用同一 prompt–chosen/rejected 的原始对及其变体核排名。应独立检查变换确实保留任务目标和偏好次序；作者并非验证任意 paraphrase 都等义，部分生成条目只有相似度/小样本手核，变换只在适用样本计数。排名稳定、原题正确、变体正确与绝对分数漂移不能互代；该榜的 micro-averaging 也不直接等同原 RewardBench 口径。训练将 HelpSteer2 的原回答监督与 `(r(x,y)-r(x,y′))²` 绑定，其中 `x` 是同一 prompt，`y′` 是 `y` 的自动改写，`r` 是当前 RM 的评分。在原回复监督之外，对照「改写也回归同一标签」；实际 HelpSteer2 先按多轴回归，再做线性聚合。Chat Hard 原题 70.6%→66.4%、变体 54.1%→57.7%；Safety 原题 84.6%→78.9% 且变体 75.3%→73.1%，下降幅度变小不等变体绝对效果改善。§5.3 在 best-of-64 的试验输出或由该选择再做的 RAFT 监督生成上用 Llama-3-70B-Instruct 判断偏好，不是人审、PPO 对照或安全保证；费用包括全部候选生成、RM 打分、额外改写和训练/独立回归。该实验不报生产并发、时延或 SLO。已在 Ch31「标量读出与胜率识别」融入同标签扩样与对同一回答施评分一致性约束的差别，并保留原题和变体可能同时反退；实稿及两侧论证已通过[写后复核](../_sources/daily-20250319/INDEPENDENT.md#rewordbench-实际写后复核)。

### [MEADOW](https://arxiv.org/html/2503.11663v1)

[v1 §§3–6、Figs. 3/6/7/10/12](https://arxiv.org/html/2503.11663v1#S6)把 Q、QK、Softmax、与 V 聚合在有限 on-chip 缓冲里逐阶段流送，同一个 head 可并行处理多个输入 token；K/V、输出投影及 MLP 仍有 GEMM 路径，已算 K/V 的读取与最终 head 结果写回没有消失。另把已量化权重按块建字典，重编号后按每包最大编号选索引位宽，硬件解包、查表恢复原整数；仅相对既有量化值无损，尚须给字典、模式位和查找付费。ZCU102 100 MHz、W8A8 基线在同一硬件跑全 GEMM；§6.2 在低带宽 1 Gbps 的 OPT-125M 首 token 比可到 2.5×，12 Gbps 的 64/512th 输出 TBT 报 1.40–1.46×（同模型），Decode 单 token 的改善主要来自权重路径。Fig. 12 高带宽的例子选回 GEMM，收益不是固定倍数；较大模型章内 1.1B/1.3B 文案不齐，不引用其质量数字。未覆盖生产并发、预测级质量与 SLO，也不外推 GPU。Ch49 的低位码与算术消费者、Ch43/44 的阶段资源账不因本 FPGA 案例改变。

### [Test-Time Training](https://arxiv.org/html/2503.11842v1)

[v1 §§3–6、Prop. 3.1、Cor. 4.5/5.4、Fig. 3](https://arxiv.org/html/2503.11842v1#S5)用单层 linear Transformer、Gaussian feature 和线性带标签预测；令 `n` 为固定的上下文样本数，`k` 为另供测试时更新的带标签 query 数，`d` 为 feature 维。先在固定上下文与这 `k` 个样本做单步梯度，再问独立测试 query；不是用最终测试的未知真答案更新，也不是将当前输入一路前向当参数更新。各向同性无噪声且选择理论最优步长时，`k/d` 低于由 `n/d` 决定的近似分界，预训练起点更好；跨分界零起点可更好。§5 的任务方向相对于训练任务协方差最坏对齐例反而倾向从零，极限及共同可对角化条件不能搬给非线性语言任务。TabPFN v2 的 T4 表格数据 Fig. 3a 中，适配后 200 个 context 样本接近冻结的 1000 个，但还用 `k=1000` 样本按组每组 50 次迭代；这不是减少总样本或同预算墙钟更快。另用 GPT-2 架构仍只跑合成高斯数据，不是语言能力验证。没有部署硬件/精度、在线时延或 SLO；状态版本、额外训练样本与首次更新都要付费。Ch22 的可写参数状态和读写因果边界已在，保留这套 warm/cold 条件的理论反例；不把局部矩阵门限升成通用选择规则。

### [FlexWorld](https://arxiv.org/html/2503.13265v1)

[v1 §§3.2–3.3、4.1–4.4、Tables 1–2](https://arxiv.org/html/2503.13265v1#S3)先用已有 3DGS 渲染不完备视图，再由 CogVideoX-5B-I2V 改成的 V2V 提议补齐，使用 DUSt3R 多视角深度和已有可靠视图匹配深度尺度。将新区域逆投影并融合到持续更新的 3DGS，再优化，下一轮从它渲染。先外拉再旋转是给提议保留几何支撑的策略；去掉外拉的图示反侧不证明任意场景必须这样走。Eq. 3 对应论文局部深度对齐，不从读者 issue 或随后版本推断唯一代码公式，未验证逐像素实现。训练 16 A800 80G、480×720、5000 步、batch 32；表 1 的 49 视图协议对短视频模型抽样视点，位姿另由 MASt3R 估计。RE10K 的 FVD 比 ViewCrafter 更低（100.41 vs 143.89），但对应 CameraCtrl 的平移误差更低（0.117 vs 0.297）；Table 2 的 Tanks 场景 SSIM 亦低于 See3D（0.389 vs 0.396）。渲染/去噪/深度/融合/再次细化均费算力，未报在线 precision、并发或 SLO。Ch25 已区分生成视图、持久几何回写及真实观测；新生成的内容不能充作新传感器证据、真实度量位置或物理动作动力学。

### [A Survey of Direct Preference Optimization](https://arxiv.org/html/2503.11701v1)

实际增量只取 v1 [§IV-B/Table II](https://arxiv.org/html/2503.11701v1#S4.SS2) 的作者比较，不取分类图作新机制。Mistral-7B/LLaMA-3-8B 的 base 组经 UltraChat SFT，用 UltraFeedback；instruct 组基于 UltraFeedback 的题重新生成偏好材料。ORPO 在 base 两组的 Open LLM Leaderboard 均分相对原 SFT 改善，instruct 两组反而低于 SFT；数据构造和初始状态同时改变，不能单独归因 checkpoint 或把该规律外推任意对齐。六项量表涵盖推理与指令能力，不是统一人类效用、真实服务风险或等成本选型；为起点、再生成偏好及评估分别记账。本项不把训练配额或生产行为补成已披露事实。

### [Diffusion Rich Preference Optimization](https://arxiv.org/html/2503.11720v1)

v1 [§3.1–3.4](https://arxiv.org/html/2503.11720v1#S3) 用图像、原 prompt 和批评生成局部编辑指令，以同源图像的 ControlNet 编辑构造配对，再让评分器决定胜负；作者在一组测试里仅约六成编辑的 ImageReward 更高，故“新图=chosen”不是资格。正式流程选择 LLaVA-Critic、Qwen2.5-VL 编辑指令，而 GPT-4o 仅用于部分比较。[§4 Table 1](https://arxiv.org/html/2503.11720v1#S4) 在 SD1.5 上比较 200k 全人偏好与 100k 人偏好加 100k 合成，ImageReward 一列 0.3638→0.4395；它也用于 §3.4 的编辑检查及 §4.1 明示的 ImageReward-Aligned 人偏好重标对照，不能当独立人评。两阶段数据与单阶段等条目不是等算力和等标注价值。SDXL 衍生模型来源在正文一处文字不一致，不取该句证明精确训练谱系。全费用包括批评、编辑、重标与训练。

### [Semantic-Clipping](https://arxiv.org/html/2503.11794v1)

v1 [§2.3–2.5](https://arxiv.org/html/2503.11794v1#S2.SS3) 先为裁剪区域打任务相关性分，选局部和原始全局图共同作为视觉输入。主 VLM 可冻结不等于零学习；最佳的相关性评分器用远程监督训练。[§3.4–3.8 Tables 2–3](https://arxiv.org/html/2503.11794v1#S3.SS4) 的随机/最优裁剪、单局部、加入额外 token 测试分别对照“找对区域”和“多给像素”；单局部会丢全局，某些本可用总览回答的切片增 token 也可能退步。LLaVA-1.5 7B 的基线 576 token、该方案 1152，LLaVA-NeXT 7B 的 2880 属另一模型/训练路线；后两者的 token 差不是等配置延迟或吞吐，裁剪、查询打分和可能的回退都会花费预算。

### [RAG-RL](https://arxiv.org/html/2503.12759v1)

[§3 和 §4.2–4.4](https://arxiv.org/html/2503.12759v1#S3)用 Qwen2.5-7B-Instruct 作起点，让 GRPO 的回答与引用分数共同监督生成。改变每题可见的干扰 passage 数做训练难度，始终保留所有标注 gold；Min-Max 将难度集中到两端，shuffled 对索引作置换保难度分布，并不逐题固定新增的干扰。§6.3/Table 5 才明示同训练集的三种顺序对照。HotpotQA/MuSiQue 验证集每题采样三次取平均，而不是三个独立训练复现。Table 2 的 MuSiQue gold-only，Min-Max Shuffled 的引用/联合 F1 为 89.89/77.87，高于有序 86.81/77.37，但回答 F1 为 68.69 对 69.79；Table 1 有干扰时的相对表现不同，不采“全面最好”。费用包括变长上下文、训练 rollout、判分与在线生成；没有测真实 retriever 的召回、证据缺失或 SLO。这个例子改变有限 reader 训练的比较方法，不改变 Ch76 的证据需实际进入上下文并另行核支持的条件；保留在本日报，不把带 gold 的结果解释成可移除检索。

### [Training Video Foundation Models with NVIDIA NeMo](https://arxiv.org/html/2503.12964v1)

[§4.5.2/Fig. 10](https://arxiv.org/html/2503.12964v1#S4.SS5.SSS2)比较带 AdaLN-LoRA 的 DiT-7B 随上下文变化的并行配置，性能对每个上下文的最优 4D 组合归一，不是绝对吞吐量。短序列时 CP 通信的覆盖机会小，FSDP 可以够用；变长后 activation 驻留与通信重叠促使 TP/CP/FSDP 等组合更有用，AdaLN 和过小 GEMM 又限制 TP 收益。[§4.6/Table 2](https://arxiv.org/html/2503.12964v1#S4.SS6)将长、薄的 full attention 与空间/时间的更宽 batch 走不同分片，用 all-to-all 换布局。H100 ST-DiT-12B、35K、FSDP 组中，CP=8→All2All=8 的作者吞吐为 4670.7→5738.5 token/s/GPU；同表的 TP/SP/PP 组改布局只有 1.070×，不能混用分母。表中未直接给每个工作点的精度、batch 相关原件或质量配平，在线并发与 SLO 不适用；重排会付通信费，不等任何同形任务都该选 A2A。组内各 rank 分取数据再 gather 的 loader 已在 [01-07 作者技术原文](https://developer.nvidia.com/blog/accelerate-custom-video-foundation-model-pipelines-with-new-nvidia-nemo-framework-capabilities)披露，不再计新事件。Ch36 的全局 batch/布局/通信已有选型主线，仅报告图表范围，不改章节。

### [CNRPO 防御评估切片](https://arxiv.org/html/2503.12301v1#S6)

限定可安全引用的 [v1 §6.2/Table 1–3](https://arxiv.org/html/2503.12301v1#S6.SS2) 的评估结论。两种人工噪声强度下，按模型裁判相对 SFT 输出判胜并另记回复长度；Table 1 的高噪声组，CNRPO 的偏长比例为 55.26%（rDPO 74.34%），裁判胜率却为 46.15%（rDPO 58.33%），所以代理向目标变化不能签相对回答胜率。Tables 2–3 的伤害分属于指定代理；原文的人工噪声、数据筛选与静态裁判不验证真实用户、未知偏好噪声、普适安全改善或 production。不同指标权重、额外训练和独立人审均付费；只提防御评估，不记录或采用操作性机制。仅报告：Ch31 已区分有噪偏好标签、评分代理与独立行为回归，不提升任何代理为安全验收。

### [Logic-RAG](https://arxiv.org/html/2503.12663v1#S4)

v1 §§III–IV 用外部感知/追踪和近远关系生成结构事实，显式推导读取这些被估计的关系，而非获得真实世界位置。Table II 的 645 个 CARLA 问题，C3 用同一 KB 模板事实、不做规则推导，GPT-4V／Claude 3.5 的准确率为 0.69/0.72，对无外部事实的 0.54/0.57；C2 交付推导结果后二者与单走规则系统同为 0.82，不能分给 reader 单独增量。0.82 也不是 oracle 条件的 1.0。Table III 的 KITTI 是更换部分感知组件后 19 段短视频的 100 个手写问答，只测试 C1，不能与 C2/C3 拼推导增益。RTX A6000 是感知子模块，闭源 reader GPU、precision、交互 latency 和驾驶安全未披露，不做实车外推；全部感知、规则和模型调用应分别计费。仅报告：Ch25 区分观测到的状态和能行动的世界状态，Ch76 已分开证据交付和消费，不新增驾驶模式或规则正确保证。

### [Wireless DMoE](https://arxiv.org/html/2503.13421v1#S7)

v1 §§IV–VII 把接纳的 gate 权重和用作可行条件，给定无线模型比较专家选择、链路以及子载波分配；每个子问题按另一变量固定优化，不等联合全局最优。Table I 的三套 8B 模型在 CMMLU 的 Top-2 为准确率 51.9、归一能耗 1.00；DES(0.6,2) 为 51.6/0.12，精度与目标可反向，不能把相对能耗当焦耳、吞吐或跨负载倍率。§VII-C 才是 Mixtral 8×7B 的八设备、设定 SNR/衰落的通信与计算模拟，不能拿 Table I 的整模型选择充作内部 token 路由实测。在线 gate/recomputation、链路状态、求解和精度回归均需计入；其 QoS 只是评分阈值，无实际协同尾时延或可部署 GPU collective 支撑。仅报告：不替换 Ch56 资源可行性与路由/SLO 分工。

### [MoManipVLA](https://arxiv.org/html/2503.13446v1#S4)

v1 §§3–4 把固定基座模型的末端 waypoint 交给以可达性和环境观测为输入的底盘／机械臂轨迹规划，而非直接作为控制命令。Table 2 的 OVMM 模拟用 GT mask 时全任务成功率 15.8%，无 GT 感知支路 1.7%，不能归为单一规划项；同 GT 条件的直接搜索为 14.1%，各成本项消融也不严格单调。仿真训练用 200 个演示与 OpenVLA-7B LoRA，另一个真机工作点是 50 项微调例、每任务 10 次，堆叠/开抽屉/放碗分别 30%/10%/40%；不能外推为零样本实机、安全认证、完整动作延迟或部署可靠性。感知/建图、两阶段搜索、控制与人工回退均需付费；作者也限制场地与长任务。仅报告：Ch26 已将 waypoint、可行轨迹、执行和真实反馈作独立责任，保本案低成功率反侧。

## 5. 缺口与下一步

无未完成的可执行工作。下列 **本窗终态保留项** 不用于正面证据、Books 或无遗漏断言，不支持性能保证；仅按各项条件定点重开。

- [Google Research Publications](../_sources/daily-20250319/DISCOVERY.md#后界原件及终止范围)：实读两份近窗展示切片，不具备逐日遍历边界。得到标目标日且可见内容的官方列表，或确定的当窗原正文时，才重开 Publications 受影响范围。
- [DeepSeek Research](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补)：官方入口 HTTP 429，不重试或替换覆盖；只在提供授权可读的同期官方 Research 切片或具名原正文时重开。腾讯混元由用户暂停，未访问，只有用户恢复授权后才可检查。
- [智谱、百度 ERNIE、MiniMax](../_sources/daily-20250319/DISCOVERY.md#官方可读范围增补)：对各自目录与具名发布检查后仍无可定位 03-18 的历史完整范围。新版日志、窗外官宣、其他产品线的前后卡片和空 release 列表均不足。分别在取得对应机构同期日期化目录或当窗具名原作者正文时重开，不宣称三源零命中。
- [DAPO](../_sources/daily-20250319/DISCOVERY.md#dapo-具名早公开线索)：可确认本窗已有同核正文，不足以排除具体的 03-17 首公开线索；只有具可核公开日期的原作者发布或同期外部正文快照能解开归属。不改已有其他日报候选；不在本窗追加。
- [CAKE](../_sources/daily-20250319/DISCOVERY.md)：早期核心机制有 2024 作者材料，当前可用证据不能判定 03-18 的原稿究竟有何独立实质增量。早期 OpenReview 原件受限，不重试；只在得到授权的精确早稿（或能显示具体新证明/对照的作者差分）时重开该家族，不把 arXiv 上榜直接记为首次公开。

窗外待办：[NeMo Curator 原始公告](../_sources/daily-20250319/DISCOVERY.md#后界原件及终止范围)公开北京时间 03-19，留 03-20 日报按原正文处理，不阻塞本窗。

## 6. 复核

复核者：[Codex 非作者复核（整日最终签收）](../_sources/daily-20250319/INDEPENDENT.md#0319-整日最终签收)。

结论：通过

独立核对实际原榜及机构目录的有界覆盖、日期与准入、代表排除和六项具名修订、十四项正式证据与 Books 处置、Ch31 实际写后及终态保留范围。补正 OpenReview 来源行和正文投影后二次复核通过；本文件 V3 校验通过。
