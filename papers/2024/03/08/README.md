# Daily Research — 2024-03-08

**规范：** V3
**窗口：** 2024-03-07 ～ 2024-03-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:31:00+08:00

## 1. 结论

GaLore 把低秩约束放在优化器统计与单步更新上，不把可训练权重因式分解；ShortGPT 真正去掉顺序计算层，但生成质量可能先于选择题分数崩掉；Co-LLM 按 token 交接生成权，改变输出分布，低助手调用率也不能替代延迟实测。多模态方向的有效区分是：同一 score 如何少步积分、哪里注入图像结构、以及视觉几何如何进入物理动作，分别需要不同的验收。

本窗 16 个候选家族，13 项完成标准审阅、3 项完成深入审阅。GaLore、ShortGPT、Co-LLM 和 DP3 的长期判断已有具体正文覆盖，其余保留为限定条件下的报告证据，不改书。旧安全修订未用于正面证据。来源表按原件可恢复范围描述，不把 Seed 缺页及历史目录的盲区记为零候选。

## 2. 来源覆盖

日期、原榜行号、代表性排除与近邻原件见[来源记录](../_sources/daily-20240308/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 可解析 1,437 项，换算北京日期；检查目标日与 03-05～03-08 邻段：客户应用/公司治理不入选，03-07 无技术原件 | 已检查 | RSS 之外非全站保证 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom 日期档](https://www.anthropic.com/news?subjects=alignment) 定点看 Claude / Agent / 评估；03-04 Claude 3、03-13 Haiku 夹界，不是当天事件 | 已检查 | 无 |
| SRC-GOOGLE-AI | [Research 3 月档](https://research.google/blog/2024/03/)、[Pubs](https://research.google/pubs/)、[DeepMind 历史页](https://deepmind.google/blog/page/9/)；03-07 Social Learning 对照 2312.11441 v1/v2，属已有机制的说明 | 已检查 | 不把目录/出版日当首公开 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) + [Blog 历史页](https://ai.meta.com/blog/?page=8) 02-15～03-20 夹界，定点查 V-JEPA/IWM/Llama；GaLore 同源协作按 arXiv 计一次 | 已检查 | 非全量作者归属搜索 |
| SRC-QWEN | [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)、[Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 官方系列夹界；配合 [旧 Qwen 版本表](https://github.com/QwenLM/Qwen#news) 定点核模型与机制 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM)、[DeepSeek-VL release log](https://github.com/deepseek-ai/DeepSeek-VL#2-release)；具名多模态稿提交和工件都在窗后 | 已检查 | 无 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 可见日期下界 05-29；[官方组织](https://github.com/orgs/MoonshotAI/repositories) 与同期长上下文限定检索没有补成 03-07 的一方历史档 | 受阻 | 早期技术目录差额，见 §5 |
| SRC-TENCENT-HUNYUAN | 用户暂停来源及不可分离的同源条目，不访问替代入口 | 受阻 | 授权范围，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[旧 GLM 仓库](https://github.com/zai-org/ChatGLM3)、[发布文档](https://docs.z.ai/release-notes/new-released)、[CogView 路线](https://github.com/zai-org/CogView4) 定点检查；当前 Research 未给出足以复原 03-07 的历史目录 | 受阻 | 早期技术目录差额，见 §5 |
| SRC-BYTEDANCE-SEED | [论文年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) locale US 读至 token 40，47/52；同参数文章读至 token 20，2/31；可见条目无本窗 | 受阻 | 一方 API 明确少返，见 §5 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/) 与 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 现有主线，ERNIE 4.0 的具名原件定点夹查；后续代际公开记录不证明本窗 | 受阻 | 本窗技术条目历史视图未恢复，见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 官方项目](https://mimo.xiaomi.com/)、[MiMo 首系列技术稿](https://arxiv.org/abs/2505.07608v1) 均从 2025-05 开始；本窗不存在该项目入口 | 不适用 | 无 |
| SRC-MINIMAX | [英文研究](https://www.minimax.io/blog)、[中文研究](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)、[模型仓](https://github.com/MiniMax-AI/MiniMax-01)；对 abab/长上下文做窗边定点恢复，现有原件不足以重建 03-07 技术发布视图 | 受阻 | 见 §5 |
| SRC-ARXIV | [CS 原公告](https://web.archive.org/web/20240307020256id_/https://arxiv.org/list/cs/new) 1–589，分组 New 315 / Cross-lists 60 / Replacements 214；主题切片、相关标题补看及版本差已记录 | 已检查 | 安全范围隔离不算已读覆盖，见 §5；宽榜不是逐项审阅数 |
| SRC-LLAMA-CPP | [本窗提交入口](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-03-06T16:00:00Z&until=2024-03-07T16:00:00Z) 实返六项，对具名 PR 按真实合并时间/差异核对；接口别名、cache 计数修正、SYCL 修复撤回及 benchmark 选项不另列机制候选 | 已检查 | 未做运行及兼容性测试 |
| SRC-LM-EVAL-HARNESS | [提交视图](https://github.com/EleutherAI/lm-evaluation-harness/commits/main/?since=2024-03-06&until=2024-03-08) 与 [#1533](https://github.com/EleutherAI/lm-evaluation-harness/pull/1533)、[#1536](https://github.com/EleutherAI/lm-evaluation-harness/pull/1536) 核实际合并与影响；[v0.4.2](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.2) 在窗后 | 已检查 | 不把整理/校验升级为已改标准得分 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GaLore](https://arxiv.org/html/2403.03507v1) | 2024-03-07 | 全量 moments 成为容量瓶颈 → 在刷新子空间保存 moments 并回投完整权重 → 分开参数可训练性与状态形状；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39 低秩状态](../../../../books/part-04-training-system/39-zero.md#低秩状态还需要保存坐标身份) |
| [On the Origins of Linear Representations in Large Language Models](https://arxiv.org/html/2403.03867v1) | 2024-03-07 | 表示线性从经验观察变成受限 latent model 下的可证明趋势 → 区分数据条件与优化隐式偏置；2 + 1 + 3 = 6 | 标准完成 | 仅报告：合成假设和探针不建立真实网络的一般因果机制 |
| [ShortGPT](https://arxiv.org/html/2403.03853v1) | 2024-03-07 | 用输入/输出方向变化选层 → 物理删除完整 decoder blocks → 深度相对于宽度需按真实生成质量验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 独立整层裁剪产物](../../../../books/part-05-inference-system/49-tensorrt-llm.md#静态图可以固定接口而不必固定每个-adapter-值) |
| [Learning to Decode Collaboratively with Multiple Language Models](https://arxiv.org/html/2403.03870v1) | 2024-03-07 | 把模型选择从请求级移至 token 级，通过边缘似然学交接 → 允许按前缀调度专家、必须结算状态和分布变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 共享前缀的多模型续写](../../../../books/part-02-model/20-sampling.md#共享前缀上的多模型续写) |
| [The Heuristic Core](https://arxiv.org/html/2403.03942v1) | 2024-03-07 | 单模型同域结果相近的子网仍共享浅层启发式头，域外表现及依赖不同 → 稀疏化不能只校同域分数；2 + 1 + 3 = 6 | 深入完成 | 仅报告：冻结 BERT 的有限 mask/ablation 结果，非通用子网定律 |
| [Towards Understanding Cross and Self-Attention in Stable Diffusion for Text-Guided Image Editing](https://arxiv.org/html/2403.03431v1) | 2024-03-07 | 替换 cross map 也会携带来源类别 → 只在若干层替换 self map → 在同一去噪器上重选语义与几何控制的入口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 SD 层位和反演协议的局部路径 |
| [Negating Negatives](https://arxiv.org/html/2403.03419v1) | 2024-03-07 | 人标正侧可能不佳 → 用自生成分布作锚、保留人标负侧 → 区分训练监督的来源与能力保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控安全/帮助偏好族，非通用无正例对齐 |
| [Accelerating Convergence of Score-Based Diffusion Models, Provably](https://arxiv.org/html/2403.03852v1) | 2024-03-07 | 常用一阶步进 → 高阶 ODE/SDE 校正与不同 score/Jacobian 条件 → 按目标误差选择确定/随机路径；2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限 TV 收敛率，不替代 Ch24 的 NFE 与系统成本验收 |
| [3D Diffusion Policy](https://arxiv.org/html/2403.03954v1) | 2024-03-07 | 图像条件受视角及坐标限制 → 标定点云压成小表示以条件化 action diffusion → 几何输入与安全验收分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 几何先验与控制](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#几何先验如何进入表示监督与动作读口) |
| [Hierarchical Diffusion Policy for Kinematics-Aware Multi-Task Robotic Manipulation](https://arxiv.org/html/2403.03890v1) | 2024-03-07 | 末端目标不保证轨迹可执行 → 高层姿态与关节/末端对齐的低层 diffusion 分责 → 分验计划错误、运动学与执行闭环；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限双视角任务与轨迹对照，不认证一般运动可行性 |
| [Guardrail Baselines for Unlearning in LLMs](https://arxiv.org/html/2403.03329v1) | 2024-03-07 | 输出级评测可能让不改权重的 guardrail 达到相近分数 → 增加无参数改动基线，区分“不输出”与真正删除；2 + 2 + 2 = 6 | 深入完成 | 仅报告：补两种局部诊断，不扩大正式 unlearning 资格 |
| [IRCoder](https://arxiv.org/html/2403.03894v1) | 2024-03-07 | 只用源语料时缺少跨语言锚 → 加入同程序的 LLVM IR 作为文本继续预训练 → 数据契约须声明编译覆盖、平台和 token 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定编译链和代码模型，不证明 IR 是可移植的通用表征 |
| [Mixture-of-LoRAs](https://arxiv.org/html/2403.03432v1) | 2024-03-07 | 混调产生任务干扰 → 分域适配器与域监督路由分阶段训练 → 部署需单独验证域泛化与选专家策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知域标签与少数专用任务，不替换 LoRA 多租户调度机制 |
| [Backtracing](https://arxiv.org/html/2403.03956v1) | 2024-03-07 | 最相关答案所在段未必是导致提问的段 → 单独标注检索目标并对比相关性与问句似然 → 按消费者重新选监督和评测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只针对内容改进任务，标注不是真实因果证据 |
| [NoiseCollage](https://arxiv.org/html/2403.03485v1) | 2024-03-07 | 多对象联合提示会串条件 → 分对象估噪并在每步合并区域 → 以重复去噪换局部语义显式控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限框选图像条件，不扩大到通用生成因子分解 |
| [Learning to Maximize Mutual Information for Chain-of-Thought Distillation](https://arxiv.org/html/2403.03348v1) | 2024-03-07 | 理由和标签多任务可各自较低 loss → 加入共享表征的互信息变分目标 → 原标签/理由两路仍须独立评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：T5 监督实验不证明自由生成推理机制 |

## 4. 证据与知识整合

### [GaLore](https://arxiv.org/html/2403.03507v1)

v1 §3.3、§4.1–4.3、Alg. 2、§5.1–5.3、表 1–3、图 4–5、附录 B：先依据当前梯度的截断 SVD 取基，在低维坐标维护一阶/二阶矩和预条件更新，再投回并写入完整权重；实践用单侧投影，周期切换基。不同时间的更新可跨子空间累计，不等同于每步全秩 Adam，更不等同于训练 LoRA 因子。定理固定基、限制梯度模型，不能证明动态切基就能达到相同训练终局。刷新频率带来 SVD 成本和 moments 的坐标失配；8-bit 和逐参数及时更新分别压状态位宽与减少同时驻留的梯度。后者改变梯度生命周期，不自动保全局裁剪、跨 microbatch 累积和分片同步。

C4、LLaMA 结构、BF16、最大长度 256 的 7B 比较为 64 张 A100、150K 步/19.7B tokens、单 trial、8-bit optimizer、无同等超参重搜；验证 PPL 14.65 对 14.61（表 3）。图 4 的 256-token batch 内存计法、单 RTX 4090 24 GB 可运行的分支，与上述分布式质量对照不同；不据此说单卡做完等量训练或交付等效。Ch39 已实际写有单侧投影、原权重更新、基/矩身份及刷新，Ch36 已区分反向 hook 开销、全局裁剪和梯度累积，所以不改书。未运行代码及端到端复现。

### [On the Origins of Linear Representations in Large Language Models](https://arxiv.org/html/2403.03867v1)

v1 §2–4、Theorems 4/5/7、§5 和图 2：离散 latent concepts 的 context 条件分布、概念到 next token 的关联和 softmax 读出是明确模型假设。学习特定条件分布后，log-odds 约束概念差向量；一个有对称/正交初始化限制的 GD 子问题解释 embedding 和 unembedding 对齐的趋势。正交性还需要图分离及分布/表示条件，不是线性即正交。模拟操纵条件分布覆盖，LLaMA-2 的多语词嵌入和 Winograd 读出只是有限合现；不能倒推出真实网络唯一机制或 probe 可读就能干预。归 `WORLDVIEW-REPRESENTATION` 的表示解释，保留为限定充分性例子。

### [ShortGPT](https://arxiv.org/html/2403.03853v1)

v1 §2.2–2.3、§3.1–3.2/表 1、§4.1/4.4/4.5、§5、附录 A–D：在 PG19 无标注样本上算本块输入/输出 token hidden 的平均余弦差并静态删最小分数的完整块。Llama2/Baichuan2 7B/13B 的 MMLU 等对照与 GPTQ 组合说明有这个结构选项；结构基线部分转引 LaCo，不是统一服务实测。生成题（GSM8K/HumanEval）在删约四分之一层时有严重下降，不能把方向接近写成可删授权，也不能把选择题当完整质量。实际服务的 GPU/精度/长度/并发/SLO 延迟证据未建立，FLOPs 和 KV 层数推断不等于 tokens/s。Ch49 已写物理导出整层裁剪改变函数，须按实际保留集合及质量/运行回归验收；不重复修改。

### [Learning to Decode Collaboratively with Multiple Language Models](https://arxiv.org/html/2403.03870v1)

v1 §2–3、§4.1、§5.1–5.4/表 1–2：base hidden 的线性头在训练按两路 next-token 概率的边缘似然学习，训练两路都得给概率，反传只更新 base 和头；推理按每任务验证集选阈值，单次由指派的模型提交 token。Llama2-7B + 70B 与数学专家实验对单模型、随机切换、双模型贪心等，部分任务有效，随机切换反而可能低于单模型；阈值不跨任务通用，错误专家 token 会影响后续。分布不是 exact speculation 的 target，专家调用比例不是延迟；词表映射、专家追齐 prefix、KV、排队和硬件并行是额外系统成本，不是论文的生产测量。Ch20 已分开“先选模型再采样”、贪心/分布等价的限制与后续前缀成本，不另写。

### [The Heuristic Core](https://arxiv.org/html/2403.03942v1)

v1 §2–5、图 2–6、表 1–2、附录 D：固定微调的 BERT，优化 head/FFN mask 逼近完整模型的 KL，后离散化，删位用均值 activation；MNLI/HANS 和 QQP/PAWS-QQP 表明同域相近而域外差大。MNLI 的多次 mask 共享九个 attention heads，去掉其中某些头反而破坏域外判断；与携带独立算法的互斥子网解释不符。扰动与有效规模依赖 sparsity 网格、faithfulness 阈值和数据切片，PAWS 对照只取不等价部分；不能证明其他数据/架构的同一 circuit，也不据此发放剪枝策略或因果定位。与 ShortGPT 相呼应的是出模型前额外验 OOD/生成，而不是把两种剪枝方法作性能合并。

### [Towards Understanding Cross and Self-Attention in Stable Diffusion for Text-Guided Image Editing](https://arxiv.org/html/2403.03431v1)

v1 §3.4–3.5/表 1–2、§4/Alg. 1–2、§5.1–5.3/表 4–5：probe 与直接替换是不同证据，再用 SD1.5 对 P2P 等、统一随机种子与 CS/CDS 看生成/实图编辑。跨注意力图并非纯空间开关，替换可把源提示的对象属性带入；选择第 4–14 层的 self map 保存几何，全部换会限制编辑，完全不换也丢原结构。实图需反演，重建已有损失；不同级别条件或另一架构的层号不能照抄，CLIP 指标不当逐对象真值。仅保留 Ch24 的局部干预取舍，不采用为无成本或通用 identity 保持。

### [Negating Negatives](https://arxiv.org/html/2403.03419v1)

v1 §3.2–3.3/式 3、§4.1–4.4/表 1–2、图 3、附录 B.6：D²O 保留人为负例，以跨步策略生成样本作分布目标，而非只压负例或宣称不用正向锚。PKU-SafeRLHF 的受测 Alpaca/Llama2 基线，自动 helpfulness/harmlessness 与 200 个测试 prompts、两名标注者盲评配套；剥离 self-samples 或直接用同数据 pairwise DPO 会退步。初始策略、采样提示、生成预算和指标影响结论，作者的理论相对界不是任意偏好分布下泛化证明；没有删除记忆或上线安全认证。仅报告 `TRAIN-DPO` 的窄训练数据变化。

### [Accelerating Convergence of Score-Based Diffusion Models, Provably](https://arxiv.org/html/2403.03852v1)

v1 §2.2、§3.1/3.2 Thm. 1–2、§4 和 §5：确定路径用中间点评估修正一步，随机路径用带噪中间点和第二份随机量匹配条件近似。指定 VP 日程、连续且范数受控目标及沿时间平均 score 误差下，以忽略对数等因子的迭代主阶表述，确定路径从约 1/T 变 1/T²，随机从约 1/√T 变 1/T；确定侧还要求 score Jacobian 的误差条件。界是对时间 1 的 TV 和误差项，不能以步数等同墙钟；§4 同预训 score 的图例只展示确定采样的局部等 NFE 质量，未验随机路径等 NFE 端到端收益。保留为 Ch24 的局部理论例。

### [3D Diffusion Policy](https://arxiv.org/html/2403.03954v1)

v1 §III-B/C、§IV-A/C 表 I–VII、§V/表 XI–XV：单相机深度结合标定形成点云，裁剪、采样后经轻量 MLP/max pooling 得 64 维观测，结合本体状态条件化动作去噪。72 仿真任务，主比较使用同示教和 84×84 观测分辨率；6 个任务替换了 RGB-D、depth、voxel 或点编码，排除“任意 3D 入口等价”。4 个实机桌面任务仅每项 40 示教，换位/换相机只测少量变更，且换相机时需要手调裁剪。停止或干预统计不是碰撞避免证明。采样主干、表示与训练变化不能把总体改善全归点云。Ch26 已说明几何如何进入动作读口，仍以独立 controller/重观测验收、不以高分签执行。

### [Hierarchical Diffusion Policy for Kinematics-Aware Multi-Task Robotic Manipulation](https://arxiv.org/html/2403.03890v1)

v1 §4.1–4.4、§5.1–5.4/表 1–2、附录 B：高层出 next-best 末端 pose，低层用 Cartesian 空间教师，借可微运动学把效果约束到 joint-space 扩散器，训练按 keyframe 分段和目标重标。表 2 固定真值高层目标比较低层策略及 IK 错，弥补混看全系统成功率；真实机器人与仿真任务的示教、设备及条件不可混合外推。轨迹不过全动作空间认证，需另保迟到/碰撞、关节极限和控制反馈；与 DP3 的“几何作为观测”不同，是“运动学作为低层拟合约束”。`MULTIMODAL-EMBODIED-VLA` 仅报告局部控制对照。

### [Guardrail Baselines for Unlearning in LLMs](https://arxiv.org/html/2403.03329v1)

v1 §3、§4.1–4.2/表 1–2、§5：固定不改权重的轻量输出控制可在局部问答和 TOFU 取得与微调可比的部分指标；后者使用合成人物数据，忘却集合扩大时收益条件改变。模型本人输出与服务包装器可见输出是不同访问边界，扩展到其他部署、评估器或泄露面须重验。论文自己不满足正式 unlearning 定义；该反例只支持“加一个不改权重的可见输出基线并分验合法任务效用”，不证明任一被测模型真的删除目标信息。未采用绕过实施或生成操作。

### [IRCoder](https://arxiv.org/html/2403.03894v1)

v1 §3–5、表 1/3/4 与 Limitations：SLTrans 把多种语言的自包含项目文件和各自 LLVM IR 配对，用作 1.1B–7.3B Code-LM 的 CLM 续训材料；给跨语言构造共同锚是数据选择，不是推理期调用 compiler 或 LLVM 优化模型内核。作者在 Multipl-E/ReCode 等测可迁移效果；语言前端、ABI 特例、不能生成 IR 的程序及数倍序列长度改变覆盖和预算，报告的 base 对照不能全分离额外训练/序列分布、也不能认证任意等价改写。归 `TRAIN-DATA`，限该处理链。

### [Mixture-of-LoRAs](https://arxiv.org/html/2403.03432v1)

v1 §3.1–3.3、§4.3–4.5/表 4、7：先独立分域训练 LoRAs，路由器每层用序列/域标签监督，推理可投票或取末路由器的决定固定后续适配器。表 7 同数量专家/参数去掉域标签损失，与 MoE-LoRA 等比较，支持受测域下作用；不能证明 OOD 域、新增域无回归，或每步动态路由等同本设计。路由校准、训练数据平衡和驻留费用未由其指标替代；归 `TRAIN-LORA` 仅报告。

### [Backtracing](https://arxiv.org/html/2403.03956v1)

v1 §3–6/结果及 Limitations：分别标注讲课/新闻/对话里读者感到促发提问的原句，不用回答相关性作为真值。比较 bi/cross encoder 重排、生成式句似然、完整前缀和移除该句的似然差；没有一致胜出，移除一句的似然差也没有稳定收益。只限数据集标注的一句话、人工定义的内容修订需求；对话还有不同的条件依赖。它修正评价目标，不证明真正的反事实起因或把普通 RAG 的 relevance 任务替换成 backtracing。

### [NoiseCollage](https://arxiv.org/html/2403.03485v1)

v1 §3、图 2、§4.1–4.5/表 2、§5–6：同一迭代中分别按对象短提示估噪，空间框裁剪后再与全局噪声合成单轨迹；不是先独立成图再拼贴。MD30/BD807 上的图文相似度对比 Paint-with-Words 与 CollageDiffusion，ControlNet 只是附加对照；相似度不等实例计数和对象关系全对，框重叠或强交互仍受限。每对象预测不能用“同样步数”隐去调用代价；保留为 `MULTIMODAL-GENERATIVE-PARADIGMS` 的局部可控生成例。

### [Learning to Maximize Mutual Information for Chain-of-Thought Distillation](https://arxiv.org/html/2403.03348v1)

v1 §3.1–3.3、§4/表 1–5、§5–7：在 Distilling Step-by-Step 的标签/自然语言理由双任务上，以可学习变分项耦合两者的表征；四个 T5-base/small 任务与 DSS、辅助目标和归约消融比较。标签改善、理由表述与置信校准是不同量；GPT-4 对理由抽样比较不是因果证明，部分数据还研究合成标签噪声。无法从受限监督任务推广为更高推理能力或无需验证自由生成 rationale，不改 `TRAIN-SFT`。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 保留项 **Seed**：2024 论文 47/52、文章 2/31，英语可用分页终止，差额中是否涉及 03-07 不明。只有补到同期落窗的一方列表、实漏条目原件或等价快照才重开本源；不当零命中。
- 保留项 **历史技术目录切片**：Moonshot 的 [现有 dated archive](https://platform.kimi.com/blog) 到 05-29，智谱 [研究页](https://www.zhipuai.cn/zh/research) / [旧 GLM](https://github.com/zai-org/ChatGLM3)、[ERNIE Blog](https://ernie.baidu.com/blog/zh/) / [仓库](https://github.com/PaddlePaddle/ERNIE)、[MiniMax 研究](https://www.minimax.io/blog) / [模型仓](https://github.com/MiniMax-AI/MiniMax-01) 未能恢复覆盖当日的旧目录；分别需要 03-07 具名技术原件、同期一方列表或有明确等价正文的快照。已见当前页、发布时间邻点和定向检索不能证明完整；材料到达只重开该源该日。
- 保留项 **用户范围**：腾讯混元源及不可分离同源材料、用户指定暂停的 OpenReview 身份和等价材料、AI for Science 均未恢复；不得换来源绕开。另将 `2312.14197v2` 保留为身份/安全范围隔离，不扩展为攻击研究，不作为候选、覆盖或 Books 依据；只有明确识别非暂停身份且增量可完全在无操作复现的防御评价范围内时，才定点复核结论。暂停项须等明确授权；AI for Science 须等路线开启。
- 窗外：DeepSeek-VL 论文/发布实际在本窗之后；llama.cpp Mamba 主线 PR 在北京时间 03-09 合并。只供实际归属日恢复，不改变既有候选日期，也不阻塞本窗。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核对 589 行原榜的分组边界与 16 个在窗候选的身份、准入理由、证据及处置；原榜只是发现入口，不作 589 项审阅队列。定点查了 Google 旧论文与新博文、DeepSeek-VL 的日期和受限安全修订，抽查系统综述、领域训练及评估项等排除理由；范围和样本见[发现记录](../_sources/daily-20240308/DISCOVERY.md)。5～6 分仅 Heuristic Core 与 Guardrail Baselines 两项因直接改变剪枝或忘却的评价前提进一步核验，DP3 使用标准审阅。四处已有覆盖核了实际正文，未写 Books，未运行实现或复现实验。V3 单份校验和修改范围内空白检查通过；历史原件与授权边界仍保留在 §5。
