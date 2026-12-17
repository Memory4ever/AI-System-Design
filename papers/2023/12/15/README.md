# Daily Research — 2023-12-15

**规范：** V3
**窗口：** 2023-12-14 ～ 2023-12-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T00:08:00+08:00

## 1. 结论

正文已列二十八项证据。两项 OpenAI 技术披露的实际回放落在右界之后，已隔离；Qwen 与 Imagen 2 各只收一项当期服务契约。终筛补入强 guidance、离线工具组合、特征图压缩和错误前提下的分割；各项保留有界对照，不新增 Books。SwitchHead 与 FunSearch 已分别窄整合到 Ch15 与 Ch79，实际写后均通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗 Research 真目录](../_sources/daily-20231215/SOURCE_FOLLOWUP.md#其他实取及恢复边界)恢复一帧；[两项精确日期复查](../_sources/daily-20231215/OPENAI_TIME_CHECK.md)两技术项非本窗正式候选 | 受阻 | 真目录只有一帧；须两项右界前原文/正式公开记录才重开归属，不以首捕定全域首发 |
| SRC-ANTHROPIC | Research/News exact CDX 200，无本窗载荷 | 受阻 | 缺可枚举同期目录或具名技术原件 |
| SRC-GOOGLE-AI | [Imagen 2 Cloud / @005 已核](../_sources/daily-20231215/EVIDENCE_SERVICE_CONTRACTS.md)；[FunSearch 作者事件](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)另收。[Research Blog 月档与 DeepMind Pubs p7](../_sources/daily-20231215/SOURCE_FOLLOWUP.md#日期与目录定点终止条件)已定点检查；Meta-in-context learning 在五月已有同核心正文 | 受阻 | 缺同期可枚举 Pubs 批次；仅以同期列表或具名原件恢复，不把当代选集当历史全覆盖 |
| SRC-META-AI | Research/Blog exact CDX 200，最近实际 Research 捕获为 BJT 12-16 | 受阻 | 缺当窗枚举目录或具名历史原文，不按会期回填 |
| SRC-QWEN | [官方 #804 的公开合入与三语补丁](../_sources/daily-20231215/EVIDENCE_SERVICE_CONTRACTS.md)已独立实查；[当窗 Qwen-VL 主支日期页](../_sources/daily-20231215/SOURCE_FOLLOWUP.md)无提交 | 已检查 | 限所查两个主支及 #804 部署文档，不证机构全部工件、fork 首发或实际运行 |
| SRC-DEEPSEEK | 两仓日期页 200 至末页无窗内提交 | 受阻 | 需同期 Research 目录或具名原件，不当全站覆盖 |
| SRC-MOONSHOT | 平台 Blog exact CDX 200、无本窗快照；[三个官方仓精确日切](../_sources/daily-20231215/SOURCE_FOLLOWUP.md#其他实取及恢复边界)均 200 空数组 | 受阻 | 仓切不替历史技术 Blog；只以具名原件或同期目录重开 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅经用户授权恢复 |
| SRC-ZAI | 两仓日切与[CogVLM #185 公开开启态的独立确版](../_sources/daily-20231215/CALIBRATION_COGVLM_SVIT.md)实得；#192 的创建/合入及 #185 合入均出窗 | 受阻 | #185 开启态只属 demo，已作代表排除；Research 档仍需同期可枚举目录或具名技术原件 |
| SRC-BYTEDANCE-SEED | [2023 US/CN 论文和博客 API 实查](../_sources/daily-20231215/DISCOVERY.md#机构日期定点补核)，US 论文实返 11/12，CN 未返实体 | 受阻 | 缺一条 US 论文实体、CN 实体与可定日的技术原件；不把缺口写零 |
| SRC-BAIDU-ERNIE | [千帆月表与 ERNIE 两个 ref](../_sources/daily-20231215/SOURCE_FOLLOWUP.md#日期与目录定点终止条件)已定点实查：两 ref 无窗内记录，月表只界定产品更新 | 受阻 | 需同期研究目录或具名技术原件；有限 refs 不代历史档案 |
| SRC-XIAOMI-MIMO | [发行人披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首个 MiMo 开源推理模型为 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | 两域博客 exact CDX 实取 200、无本窗记录 | 受阻 | 缺可定日原件或同期枚举目录 |
| SRC-ARXIV | [原榜与初筛](../_sources/daily-20231215/DISCOVERY.md)：当窗早/晚原榜 339/60/208；前批新稿和父子版已核，独立终筛的[四个原榜近邻](../_sources/daily-20231215/CALIBRATION_FINAL_FOUR_HANDOFF.md)已核确版并回填 | 已检查 | 只限所列主题、具名修订和代表排除，不宣称逐篇审过或跨站无遗漏 |
| SRC-OPENREVIEW | [NeurIPS CST 场次及具名同族](../_sources/daily-20231215/NEURIPS_FOLLOWUP.md)已核；Petals 不二计、Elastic Reset 窗前同正文、H3T 的求解器和实验工件已有 10 月绑定公开推送 | 已检查 | 只限列明的主题场次；H3T 新评估归属只凭同期正文或技术披露，不用会期替发布日 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FunSearch](https://doi.org/10.1038/s41586-023-06924-6) | 2023-12-14 | 分开独立 evaluator 的候选入库判断与下一轮 prompt 选材；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权)，只收通用搜索机制，实际写后见 §5 |
| [Modality Plug-and-Play v1](https://arxiv.org/pdf/2312.07886v1) | 2023-12-14 | 后部块连接与适配反传长度联动，有实际模态变化和费用对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的重新适配证据，不是免费切换或真实控制 |
| [CBQ v1](https://arxiv.org/pdf/2312.07950v1) | 2023-12-14 | 有重叠的块级重构边界与低秩舍入优化的局部对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 当时的校准工作点，不签真实 W4A4 kernel |
| [SwitchHead v1](https://arxiv.org/pdf/2312.07987v1) | 2023-12-14 | Value/output 投影的稀疏专家容量不需要同数量独立 attention matrix；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子)，仅投影容量与位置读边分责，实际写后见 §5 |
| [Tell, don't show v1](https://arxiv.org/pdf/2312.07779v1) | 2023-12-14 | 用冲突样本区分模型放大已有行为与训练陈述带来的弱迁移；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch4 的受控分布变化信号，不采复现配方或推广到真实行为 |
| [Chat-3D v2（论文 v1）](https://arxiv.org/pdf/2312.08168v1) | 2023-12-14 | 场景内显式对象 ID 与属性/关系 token 分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 的有界指代对照，未验证时序身份 |
| [Distributed Inference and Fine-tuning of Large Language Models Over The Internet v1](https://arxiv.org/html/2312.08361v1) | 2023-12-14 | 仅收新增的受控发送失败率、Llama 2/T4 与具名部署基线；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch52 的工作点，既有机制及带回的旧实机行不重计 |
| [Qwen #804：INT4 GPTQ 部署文档](https://github.com/QwenLM/Qwen/pull/804#event-11245509957) | 2023-12-14 | 将当期上游安装与支持该模型 INT4 的 fork 安装分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch50 已有模型与引擎兼容分责，不据文档签运行 |
| [Imagen 2 @005：Vertex AI 服务发布](https://cloud.google.com/blog/products/ai-machine-learning/imagen-2-on-vertex-ai-is-now-generally-available) | 2023-12-14 | 版本化生成端点与 allowlist、实验水印共同构成当期服务边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不重计 SynthID 技术，不写 Ch24 或平台安全章 |
| [Clockwork Diffusion v1](https://arxiv.org/html/2312.08128v1) | 2023-12-14 | 训练近似器预测当前低分辨率路径与周期完整重算分工；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch24 已有模型内按去噪时间预测中间值；此稿保固定工作点和蒸馏成本的历史对照 |
| [DPO v2 的跨分布对照](https://arxiv.org/pdf/2305.18290v2) | 2023-12-14 | 重要修订：新增新闻分布上的对比，而不是换优化目标；不重复评分 | 深入完成 | 仅报告：Ch34，固定两个温度的 GPT-4 对照不证明人评泛化 |
| [Norm Tweaking v2 的分任务对照](https://arxiv.org/pdf/2309.02784v2) | 2023-12-14 | 重要修订：扩大 Harness 的模型、任务及精度对照，得到可复查反侧；不重复评分 | 深入完成 | 仅报告：Ch49，非统一改善或 kernel 证据，不重收旧 affine 校准 |
| [IDKM v1](https://arxiv.org/pdf/2312.07759v1) | 2023-12-14 | 迭代聚类的内存与隐式反传分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，比量化优化而非推理 kernel |
| [Noise in the reverse process v1](https://arxiv.org/pdf/2312.07851v1) | 2023-12-14 | 反过程密度轨迹近似可在不同正则条件及度量下成立；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24，不由连续时间理论签离散采样质量或成本 |
| [Learn or Recall? v1](https://arxiv.org/pdf/2312.07887v1) | 2023-12-14 | 将预训练表示是否保留和单次分类读出是否忘记拆测；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch4，固定任务/探针的反证，不推普遍抗遗忘 |
| [LMD v1](https://arxiv.org/pdf/2312.07971v1) | 2023-12-14 | 潜空间的训练空间掩码日程不同于图像加噪反过程；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，有限训练/重建比较，不算等模型推理加速 |
| [Compositional Inversion v1](https://arxiv.org/pdf/2312.08048v1) | 2023-12-14 | 按概念约束词表示与生成注意，不把两项保真合并；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，概念出现率与原图相似度可相背 |
| [Kimad v1](https://arxiv.org/pdf/2312.08053v1) | 2023-12-14 | 先从时限及带宽估通信预算，再按层分配梯度压缩；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch36，受测异构条件不等现场 NCCL 或大模型吞吐 |
| [Concept-centric Personalization v1](https://arxiv.org/pdf/2312.08195v1) | 2023-12-14 | 分开目标概念、一般控制和无条件去噪分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，分项相似度不证明可控性或授权 |
| [EZ-CLIP v1](https://arxiv.org/html/2312.08010v1) | 2023-12-14 | 冻结图文主干，区分跨帧 prompt 路径和运动目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，训练参数不等推理成本 |
| [LAMM v1](https://arxiv.org/html/2312.08212v1) | 2023-12-14 | 让类别标签参数与三层对齐约束参与优化，而非只学输入提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，保跨域反例与旧类评估条件 |
| [BD-LLM v1](https://arxiv.org/html/2312.08303v1) | 2023-12-14 | 检测教师的上下文补充与训练学生的解释监督分开评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch72，只采防御性检测评价，未测上线阈值 |
| [VLAP v1](https://arxiv.org/html/2312.08367v1) | 2023-12-14 | 用问题条件筛帧，再用教师对齐窄帧学生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，不以帧数或表内时钟替完整部署测量 |
| [SViT v3 的保留率扫描](https://arxiv.org/html/2306.07050v3#S4.SS3) | 2023-12-14 | 重要修订：同架构补保留率扫描，揭示激进剪枝的 AP 回落；不重复评分 | 深入完成 | 仅报告：Ch23，旧重激活机制与旧时钟对照不重计 |
| [Characteristic Guidance v1](https://arxiv.org/html/2312.07586v1) | 2023-12-14 | 在现有去噪步内迭代非线性校正，以额外求值换强 guidance 工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，不从外步数推出求值或保真等价 |
| [Human-guided Tool Manipulation v1](https://arxiv.org/html/2312.07763v1) | 2023-12-14 | 人工参与定义组合子工具和注释，分开比较离线组合与直接 ICL；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79，不授外部执行或减人力保证 |
| [ASC v1](https://arxiv.org/html/2312.08176v1) | 2023-12-14 | 局部块内的通道索引和插值可改变在线特征图的压缩误差与缓冲；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，ASIC 设计估计非实板或服务收益 |
| [SESAME v1](https://arxiv.org/html/2312.08366v1) | 2023-12-14 | 把错误前提识别、反馈和正常分割分别验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，保全正样本反侧，不推安全保证 |

[首批具体材料及排除理由](../_sources/daily-20231215/DISCOVERY.md)记录在过程稿；未在此将首批视为完整候选表或零命中。

## 4. 证据与知识整合

### [FunSearch](https://doi.org/10.1038/s41586-023-06924-6)

[同日作者原件、图 1 与附录 F](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf)把问题拆成用户提供的固定程序骨架、可改的函数和能够执行打分的 evaluator；冻结生成器从库中择优参考，实际运行及评分后才回库。多个独立种群保留有差异的程序，既有高分也只是 evaluator 的受测输入与目标内的记录，不等程序一般正确性。作者所报样本数量级为百万；评分代价、不终止/报错、搜索预算、验证集过拟合与目标错设不能用冻结模型文案掩盖。受控的自动评估、足够信息的分数与可隔离的可变函数是此做法的前提；无独立评价时保人工审查、静态候选或传统搜索。Ch79 实际仅整合入库资格与提示选材的区别；分组间迁移只指周期性以强组候选重置低分组，不是连续交换。本稿不采数学/科学结果、生产执行授权或 2024 年追加文章。

### [Modality Plug-and-Play v1](https://arxiv.org/pdf/2312.07886v1)

§§2–3、Eqs. 3–4/Algorithm 1 把模态 token 连接到后部若干块，减少适配反传路径长度；不是冻结前部权重后所有梯度都消失。切模态仍要载入 encoder/aligner 和更新所接块的 K/V LoRA，前向、切换和适配按不同成本计。§4/Fig. 6 的 3.7× 是 OPT-2.7B 在同最终 QA 准确率下相对 eP-ALM 的适配训练 FLOPs，不是在线时延；同一新条件给夜间 RGB 加上 LiDAR 可能不如切换成 LiDAR。Table 2 N=13 消融中没有 K/V LoRA 的 33.8 低于完整的 42.2；留有实际感知输入、数据和算力条件，不由 nuScenes-QA 推自动驾驶闭环，未运行代码或真机。

### [CBQ v1](https://arxiv.org/pdf/2312.07950v1)

§§3–4 的相邻滑窗、重叠块与离线的 LoRA-Rounding 是三种不同费用；不用量化权重表示证明执行。在 128 段 × 2048 token C4 校准条件下，Table 4 的 BLOOM-1.7B W8A8 WikiText2 PPL 16.47（单块）、16.32（双块不重叠）、16.23（双块重叠）；四块重叠 16.20，净收益须计更多校准。Table 6 对 BLOOM-7.1B 的 W8A8，普通 Rounding 12.19 vs LoRA-Rounding 12.21，但 1000/300 iteration、30/21 GB 是不同预算的优化态，不是部署显存比较。Table 7 的离群预处理另计；更激进格式仍可能掉质量，成熟高位路径继续适用，不把标称 W4A4 当端到端支持。

### [SwitchHead v1](https://arxiv.org/pdf/2312.07987v1)

§§2–3、Fig. 1：源 token 路由 V 专家，目标 token 路由 O 专家；每个保留 head 仍用固定 Q/K 投影形成自己的 dense QK/softmax matrix，照常付序列长度平方的成本。Table 3 在 C4 的 262M、四头 SwitchHead 是 PPL 16.38 / 2.4G MACs，对 16 头同参数 Transformer XL 16.58 / 5.4G；同头数基线另立，peS2o 同大小 9.86 不及密集 16 头的 9.78。App. A.4/Table 7 的 RTX 3090 单卡 473→342 ms/iter、V100 八卡 670→442 ms/iter 是两组各自同硬件的整训练步骤，含 MLP、optimizer 和多卡同步；不是推理时延，后续 kernel 不倒灌。Ch15 原 GTA/CHAI 已涵盖评分复用；实际仅整合逐 token V/O 投影容量与保留每头 dense 图的区别，不加倍率。容量、布局或净费用不合时保原 dense/高效 attention。未运行代码。

### [Tell, don't show v1](https://arxiv.org/pdf/2312.07779v1)

只采防御性结论。§2 的受控冲突比较用于评价持出组合是否因训练陈述而改变输出，首词 logit 差移动不等行为级成功、可靠逻辑执行或未来安全证明。作者一个切片以 0.58 nats 的变化说明弱效应：原文将其解释为低基础概率上的小转移，并非实测生产失败率；规模讨论不是对任意模型外推。App. B 的合成时序例中，训练拟合并不保证持出月份能恢复交替规律。对评估只保角色/任务冲突、持出数据与实际输出分别检查，不能让单项指标代替真实行为门禁；不采用让真实限制失效的实验流程。

### [Chat-3D v2（论文 v1）](https://arxiv.org/pdf/2312.08168v1)

§§3–5/Fig. 2 明示先有实例分割和场景内唯一 ID，再将对象属性与空间关系分别映射为 token；ID 是索引，不由读出恢复跨时刻身份。相对于[八月原 Chat-3D](https://arxiv.org/abs/2308.08769)的三阶段通用场景对话，只采可重新指代多对象的增量；[作者仓档](https://github.com/Chat-3D/Chat-3D#news)称 12-15 代码新版本，不等本窗原榜论文事件。新稿 Table 7 的 ScanQA EM，删除关系/取均值/学习关系模块分别 15.7/18.2/21.1；Table 5 的场景描述对照训练数据有无 ID 不同，不能凭总体提高归因于 ID，也不能用于真实持久场景状态。未运行实例分割或模型。

### [Distributed Inference and Fine-tuning of Large Language Models Over The Internet v1](https://arxiv.org/html/2312.08361v1)

[旧 Petals v2 §2.1、§3.2–3.3/Table 3](https://arxiv.org/html/2209.01188v2#S3.T3)已有双缓存、掉线换节点、负载平衡和 offload 比较。真实 14 设备的 0.83/0.79 step/s 与 32.6/179.4 parallel forward token/s，三 A100 的三个单客户端网络格、12 台虚拟设备的主要工作点，都有旧稿先证，只作旧参照。新稿 §4.1/Table 1、App. F 新量的是一次 stage 间 activation 发送失败的概率 `p`，不是整机掉线率。BLOOM-7.1B 四张 1080 Ti 同机虚拟网络，128 tokens、无故障时缓存重启版 17.1 > 11.4 步/s；`p=.01` 时本文 3.38 高于缓存重启的 .18，却低于无缓存的 3.44。1024 tokens 同 `p` 下，缓存重启一小时内未完成，不计零，本文 2.17 对无缓存 .89。§4.2 另保 Table 2 的 Llama 2-70B/三 T4 及 Table 3 的 10×3090 多客户端与 NVLink 局域 PP 对照，不混自回归步与 parallel forward、不替尾延迟或线上训练好坏。受控网络与真实链路分验，不外推相关故障或其他互连、可信域；保已有局域 PP、RAM offload 的适用点，不改 Books。增量归属按[独立复核](../_sources/daily-20231215/EVIDENCE_LAST_THREE.md)修正，独立定点回核已通过。

### [Qwen #804：INT4 GPTQ 部署文档](https://github.com/QwenLM/Qwen/pull/804#event-11245509957)

官方 PR 实际合入是 UTC 09:15:46（BJT 17:15:46）。[精确补丁](https://github.com/QwenLM/Qwen/commit/b7eb73d6ec4dca4dd1433033ef731b1eb88bd053.patch)只改英、中、日三份 README；[独立 GitHub API 核查](../_sources/daily-20231215/CALIBRATION_QWEN_GPTQ.md)确认父版已有 7B-Chat-Int4、AutoGPTQ 和 vLLM/FastChat；新增的是此模型 INT4 走 `vllm-gptq` fork 的安装选择、`float16` 计算以及 TP 1/4 的例子，INT8 尚只是未来安排。这是当期安装文档，不证明上游普遍不支持 GPTQ、fork 首次发布或运行时有效；不采吞吐、输出一致性或兼容所有模型。

### [Imagen 2 @005：Vertex AI 服务发布](https://cloud.google.com/blog/products/ai-machine-learning/imagen-2-on-vertex-ai-is-now-generally-available)

原公告时钟折合 BJT 07:00:02；[厂商版本日志](https://docs.cloud.google.com/vertex-ai/docs/core-release-notes#December_13_2023)列 `imagegeneration@005` 为生成任务的默认版本，取得该服务能力仍需 allowlist。仅确认公告集成实验水印，可面向 Imagen 生成输出做相应识别；[2023-08 的 SynthID](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/)已有早期开放事件，[2024-04-09 的 v006 记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)才明确默认水印及 `seed` 条件。不能将后版默认、精度、跨模型产地判断或防护效果倒填到 12 月。未实调服务。

### [Clockwork Diffusion v1](https://arxiv.org/html/2312.08128v1)

§§4.2–4.4/Fig. 3：高分辨率的输入、输出路径每步仍算；在两个完整 U-Net 步之间，训练过的 adaptor 根据上一低分辨率特征、当步高分辨率路径输入、时刻和文本，预测本步的低分辨率内部输出。不是少跑 solver 步、低分辨率出图或直接照搬历史。以教师从噪声展开的轨迹蒸馏，作者报单 V100 不到一天，且明确学习好的工作点不支持任意更换步数或调度器。§5/T1 和附录 B：同 8 步 DPM++、512² COCO 2017-5K、SD v1.5 CFG batch 2，RTX 3080 454→341 ms、A100 235→183 ms（各取 10 次平均），FID 24.64→24.11 但 CLIP .300→.295；不要拼接蒸馏基座的 batch 1。T5 在蒸馏 Efficient U-Net 下仅历史+时刻的 FID 24.76，对同时纳入本步输入的 24.45；仅本步+时刻为 40.73。PnP 多步编辑的 identity adaptor 是另一个 DDIM 配方，不能拿来抵消文本生成的训练费用。[Ch24 中间值预测](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#不改生成目标时预测计算值仍是一层新的近似)已有训练预测器、历史误差与完整刷新；此处仅报告低分辨率路径对照，不采尾延迟、零开销或跨架构保证。

### [DPO v2 的跨分布对照](https://arxiv.org/pdf/2305.18290v2)

原榜 R88。对 [v1](https://arxiv.org/pdf/2305.18290v1) 与 v2，新增 §6.3/Table 1 把 Reddit TL;DR 训练好的两套摘要策略搬至 CNN/DailyMail 测试文章，GPT-4 对真值摘要成对给胜率。温度 0/.25 下 DPO .36/.31、PPO .26/.23，四格均低于 .5；PPO 训练还消费额外未标注 Reddit prompt。这不是 CNN/DailyMail 人评、等训练数据、重新训练，或证明跨分布一律优于 PPO；§6.4 的人评来自 Reddit 组。与 [NeurIPS 会稿](https://papers.nips.cc/paper_files/paper/2023/file/a85b405ed65c6477a4fe8302b5e06ce7-Paper-Conference.pdf#page=9)同表，只确认本窗精确 arXiv Replace，不认证站外实验首发。Ch34 只报告这项受限反证，不重写既有目标。

### [Norm Tweaking v2 的分任务对照](https://arxiv.org/pdf/2309.02784v2)

原榜 #516。对 [v1](https://arxiv.org/pdf/2309.02784v1) 和 v2：LayerNorm affine 校准与损失对照不是本窗新增。v2 Table 7/App. A.1 扩 Harness 模型、任务和精度；同一个 BLOOM-176B、同为 2-bit 时，GPTQ→Norm-Tweak 的 HellaSwag 从 50.04 到 54.64、RTE 从 57.40 到 58.84，MRPC 却从 54.66 到 35.29（FP16 同项 34.80，尚非总体劣于 FP16）。这几列不是同一量尺的总体平均；没有把 affine、层数、校准随机性或运行时 kernel 单独控制，不用扩大样本面推全面质量或时延。Ch49 仅报告逐任务反侧；成熟格式仍需按目标人群回归。

### [IDKM v1](https://arxiv.org/pdf/2312.07759v1)

§4 将 soft k-means 的收敛表示写成固定点，以求解后的状态隐式微分，不保存所有 t 轮中间量；单聚类层的空间阶从 `O(t m 2^b)` 变为 `O(m 2^b)`，不等全模型峰值。JFB 又近似了隐式梯度，不是相同梯度的免费实现。§5/T1 的两层 MNIST CNN 在 `k=8,d=1` 是 .9615/.9717/.9702（DKM/IDKM/JFB），`k=2,d=1` 则 .7976/.7701/.751。CIFAR10 ResNet18 上旧 DKM 的可用迭代因显存受限而未胜过随机，Table 3 不填旧基线为零；仍付固定点求解、前向聚类、显存和质量回归，不推在线低比特执行。

### [Noise in the reverse process v1](https://arxiv.org/pdf/2312.07851v1)

§§3–4 比可选漂移场在连续时间逼近密度轨迹的条件，不是用同一个标量给采样器排名。限宽 SDE 的 Theorem 3 要求 Assumption 1 的激活正则和逼近性、`H¹` 初密度及连续参考漂移，在有界域内以分段常量控制逼近随时间的 `L²` 密度；Theorem 5 的终点表达另要求两端密度光滑且有正下界。ODE 的对照是 Wasserstein 口径，不能拿不同度量的界数字相减；构造存在也不证明有限神经网络学习、数值步数、实际耗时或 FID。只采理论适用边界。

### [Learn or Recall? v1](https://arxiv.org/pdf/2312.07887v1)

§§3–4 将最后层表示的重新拟合探针与模型持续训练后的实际预测分开；类增量测试不提供任务身份，不能借用任务增量的读出。T3 Pythia-410M 的 Clinic150，SEQ(Lin) 前/后 probe 为 91.05/91.08，L2KD 为 90.88/76.57；SEQ(Lin) 在 FewRel 则由 52.18 到 77.39，与旧任务的保持是不同观察。探针重拟合、标签可见性与实际在线读出分别计；§4 对句级判别式基线允许使用旧样本，不能与无旧样本的组混报。不从有限分类推开放知识写入或普遍抗遗忘。

### [LMD v1](https://arxiv.org/pdf/2312.07971v1)

§3 从预训练 VAE latent 的可见 patch 重建遮蔽 patch，损失只算掩码处；不同训练阶段的比率变化不是在同一反向扩散链少走步。§4 T1 ImageNet-1K 下，同 ViT-B 12/8、224²、同 patch 的 MAE 固定 .75 对 LMD cosine 的 MIT/MLT/MLI 为 2.62/17.11/6.53 对 2.61/6.92/2.65，三个时间归一量尺不能替真实墙钟；T3 LSUN 的 LDM 与 LMD 又用了不同 backbone 和步定义，不把 1,000 对 29 算因果倍率。VAE 制备、训练日程和实际重建/下游回归另计，不推文生图服务净速。

### [Compositional Inversion v1](https://arxiv.org/pdf/2312.08048v1)

§3 先限制新概念嵌入偏离有效字词空间，再约束生成中各概念的空间注意份额；前者过滤不相关语义，后者避免单概念在组合中占满读出。T1 组合预训练概念时，Textual Inversion 的基线/仅语义/仅空间/联合之 CoI likelihood 为 .032/.121/.116/.284，但 Image-Align 为 .784/.762/.749/.732；DreamBooth 的仅空间 .534 仍高于联合 .529（同列）。不把效果报为所有分母都好，独立留新概念适配、采样与输入外观的费用和回归。

### [Kimad v1](https://arxiv.org/pdf/2312.08053v1)

§3 的 Kimad 用当前链路估计与时限给本轮压缩预算、保误差反馈；按各层非均匀分配是扩展 Kimad+。§4 CIFAR10/ResNet18 的比较是同总通信量的固定比例 EF21，100 epochs、batch 128、seed 21；T2 两 worker 的 Top5 为 79.70% 对 Kimad 79.34%，16 worker 均 77.97%，非准确率单调提升；Fig.6 的高带宽小波动时不获益。§5 明说实验为仿真，未实现完整系统，Kimad+ 的额外计算不可忽略；不把 T1 单步时间当实际 collective 测量。带宽反馈、编码、压缩误差和尾延迟须在真实环境另验。不改 Ch36。

### [Concept-centric Personalization v1](https://arxiv.org/pdf/2312.08195v1)

§§3–4 保留原模型无条件分支，与专门概念训练出的 guidance、文本或 ControlNet 读出的控制 guidance 分开加权；不是用新 token 直接插值，额外分支前向及专门训练并未消除。§5/Table 2 文字对齐本文 .89 低于 Textual Inversion .97，但该表各方法的总体人评偏好份额，两行分别为 84.6% 和 .2%；空间对齐 .20/.22 对应的偏好份额分别为 77.5% 和 1.5%。这些份额不是二选一胜率，也不替代对齐指标。空间测量只在该合成人口和给定边缘条件，不推身份权限、任意基座组合或安全结果，不变更 Ch24。

### [EZ-CLIP v1](https://arxiv.org/html/2312.08010v1)

§§3.2–3.3 冻结原 CLIP，训练跨帧视觉 prompt、空间和文字 adapter；motion loss 另让不同时刻的表示更易区分。T1 从 Kinetics-400 训练后看未共享类的 Kinetics-600，8 帧/16 帧 ViT-16 分别 70.1/71.1%，32 帧 ViFi CLIP 71.2%；帧数和配置不等，不能把数字说成同预算优于后者。T4 的 SSv2 novel 是另一 base-to-novel 评价：空间/文字 adapter、再加时间 prompt、再加 motion loss 为 15.4/18.5/20.6。训练参数量不等实测在线 FLOPs；保视频动作分类边界，不推真实动力学或任意多模态推理。仅报告，Ch23 不改。

### [LAMM v1](https://arxiv.org/html/2312.08212v1)

式 5–9/Fig.3 在冻结 CLIP 上优化模板内类别标签表示，同时约束初始化参数、编码特征与图文相似度 logits；不同于学文本前缀，也可叠加。T1 中 LAMM/MaPLe 在 ImageNetV2 是 65.13/64.07，Sketch 却是 48.11/49.15。T2 的第二阶段保留分别学习的旧类参数，协议内未观察到的退化不保证新旧类一起竞争时的质量，更不是开放集零样本。每类监督和参数随类别增加而付费，保固定标签提示与单独跨域回归。不改 Ch23。

### [BD-LLM v1](https://arxiv.org/html/2312.08303v1)

§§3–6 仅取防御性评价，分开教师增加上下文做检测与学生用标签和解释一起训练。T2 在同 3B FC-T5、SBIC 下，人工标签单独监督与再加教师解释为 F1 84.91/85.82；换成教师标签加解释仅 74.42。教师 API 行未给 AUC，不和有 logits 的学生混比。T3 在 Toxigen 训后转 DHate，人工标签加解释 AUC 77.54，低于仅人工标签 77.75；不能描述成解释总增益。离线教师调用、训练和线上延迟分账，不拿此处验证线上误报、部署阈值或跨域安全，不保留有害样例或规避实现。不改 Ch72。

### [VLAP v1](https://arxiv.org/html/2312.08367v1)

§§3.2–3.3 在已抽取视觉特征后用问题选帧，再用 MSE 让经解码的窄帧学生拟合较宽视野的 teacher QFormer 表示。T1 共用 ViT-G/Flan-T5 XL 的 NExT-QA 对照中，8→4 和 32→4 分别为 74.3/74.4%、99/208 ms/video；四帧 SeViLA 为 73.4%、301 ms/video。T4 是按顺序追加组件，不是完备的独立因子消融。仍需付前段特征、选帧和离线蒸馏费用；§4.1 的 8×A100 是训练设备，不能补推出推理硬件、计时范围或生产倍数。保窄视野丢失关键信息的风险及原宽帧退路，不改 Ch23。

### [SViT v3 的保留率扫描](https://arxiv.org/html/2306.07050v3#S4.SS3)

Replace R492。[v2](https://arxiv.org/html/2306.07050v2)已含逐层保留/重新选中机制和 Fig.5(b) 的重激活示例；其 Fig.7 是注意力图。v3 §4.3/Fig.7 才把 SViT-S/ViT-Adapter 默认保留率目标 0.7 扫到 0.5/0.6/0.8/0.9；低参数删得更多。基准 0.6/0.5 时末三层对应保留率目标 0.216/0.125，AP 明显回落；它们不是系统实测平均保留率。两版 T5 都已给 COCO 检测/实例分割下单 A100、batch 1 的 backbone/整网 FPS 口径，不把旧固定工作点当新数据，更不混入较大 batch 的分类。选择、gather/scatter 与状态保留仍付费；预算或 AP 失配时保 dense 或较高保留率。只记当窗修订，不用后来的 WACV 定日，不动 Ch23。

### [Characteristic Guidance v1](https://arxiv.org/html/2312.07586v1)

N20。§4.1–4.2 在 harmonic 假设和投影近似下给外层扩散步内增加非线性校正；小扩散时间的假设较差，不加正则时收敛慢且不稳。§5.5–5.6/Figs.6–7 在 ImageNet 256、50 外步的 DDIM 或 DPM++2M 对照中见 IS 改善、FID 变差；不是保真全胜。CIFAR-10 的 50 外步/强度 6 另作停点实验，每个内迭代重复访问 denoiser，作者上限为 10，固定外层步数不等同 NFE 或墙钟。只保图像与 latent 证据，不采用物理应用、以后网页展示或跨配置加速。不改 Ch24。

### [Human-guided Tool Manipulation v1](https://arxiv.org/html/2312.07763v1)

N85。§§3–4 分开 GPT-4 做工具规划/生成和 code-davinci-002 做受测推理；人工参与设计及注释，演示也有预算。T1–2 的 ReaSCAN C2 中 HTM exact-match 95.8、GroCoT 27.3、直接 ICL 最高 20.6、PoT 4.8，去工具注释是 83.0。人工校验的工具集 5/5 与全自动的 0/5 只是五次有限检查，不是大规模随机试验；不把摘要相对说法推广到其它任务或人力。仅取正常离线符号任务上的组合证据；保原直接方法和人工验证，不推外部系统执行、权限或安全。不改 Ch79。

### [ASC v1](https://arxiv.org/html/2312.08176v1)

N280。§§II–IV 针对在线 feature map，而非权重。用局部块内的各通道索引、端点和自适应插值处理分布，定长/变长码流要分别验缓冲和吞吐。T XI 包含 ViT-small；在同为一个端点、块大小 32、压缩比 2.461 的配置下，线性/自适应插值的准确率下降为 6.00%/1.42%。T XV–XVI 的 Verilog 是 TSMC 28nm、1.6 GHz 的综合与布局布线，功耗为估计，不是流片或实板，更不从名义 DDR 带宽签持续时钟或 LLM KV。确版所引 [IEEE DOI](https://doi.org/10.1109/TCSI.2023.3337283)是同家族，[登记](https://api.crossref.org/works/10.1109/TCSI.2023.3337283)不证明期刊线上首发，不另计。仅报告，不改 Ch49。

### [SESAME v1](https://arxiv.org/html/2312.08366v1)

N336。§§3–5 相对 LISA 已有的开放掩码，只取三路验收：先判存在，纠正/拒绝独立评，存在时另评掩码。T3 在 50% 错误前提时 SESAME/LISA 的 cIoU 为 53.79/39.64；全正样本却是 66.02/67.99，正常分割并非无损。错误前提 recall 67.89% 不是总正确率，还需正样本 recall；T2 的 Say 使用 CLAIR 相似度，与人工有用性不是同一量尺。仅限构造评价与门控，不推真实时序身份、授权或安全，不改 Ch23。

## 5. 缺口与下一步

- 本窗终态保留项：Seed 缺失实体仅凭同期可枚举目录或具名原件定点重开；§2 其它机构的枚举边界按各行可定时历史原件重开；H3T 只待可定时的新评价正文、同期海报或同等技术披露，不重开旧机制；混元仅经授权恢复。这些缺口不用于正面证据、Books 或无遗漏断言。
- 终筛补入 N20/N85/N280/N336，已按[独立确版回执](../_sources/daily-20231215/CALIBRATION_FINAL_FOUR_HANDOFF.md)回核实际落稿，均仅报告。N280 明确含 ViT-small，不沿用“仅 CNN”判断。原 24 项的有效证据及 Books 写后不重做。
- [此前四项 New 的确版独立证据](../_sources/daily-20231215/CALIBRATION_FOUR_TERMINAL.md)已消费，均仅报告。[CogVLM #185 与 SViT 实际核验](../_sources/daily-20231215/CALIBRATION_COGVLM_SVIT.md)已消费：前者代表排除，后者只收 v3 §4.3 新扫点。[另四对父子版](../_sources/daily-20231215/TERMINAL_ADMISSION.md#父子版的最后具名补筛)不重计。会议批次已定点处理，[H3T 早工件](../_sources/daily-20231215/EVIDENCE_REVIEW_SVIT_COGVLM_H3T.md)和 [Petals 的旧表返修](../_sources/daily-20231215/EVIDENCE_LAST_THREE.md#petals-返修回核)均已独立核。
- [原榜与确版补筛](../_sources/daily-20231215/ADMISSION_FOLLOWUP.md)及[增量独立校准](../_sources/daily-20231215/CALIBRATION_FOLLOWUP.md)：§4 已收 Clockwork、两项确版修订及七项新稿；[七项独立证据](../_sources/daily-20231215/CALIBRATION_SEVEN_STANDARD.md)已消费，Kimad 与 Concept-centric 两处限定已回填，不重做其他五项。Elastic Reset 早有同正文；ReST-EM 无新增方法/实验；Fast 2-bit LLM 只改一旧硬件成本格并缩稿；PromptBench 部件已有旧工件，均不重计。DPO 仅在取得本窗左界前已公开的同表正文时定点重开去重。
- Books 已落实：[Ch15 SwitchHead 写后](../_sources/daily-20231215/BOOKS_POST_SWITCHHEAD.md)与[Ch79 FunSearch 写后](../_sources/daily-20231215/BOOKS_POST_FUNSEARCH.md)均通过，实际章内各一个来源标记；不扩展为推理提速、程序等价或生产权限。作者未改共享正文。
- 日期恢复：Weak-to-Strong 与 Agentic Governance 的[同期重放时间、原证据与恢复点](../_sources/daily-20231215/OPENAI_TIME_CHECK.md)已落盘，两项都先不算正式候选，不继续 Ch31 PRE。原始载荷若能证于右界前公开再对同族定点重开，不随 RSS 或 arXiv 提交钟移动。
- [服务契约独立回执](../_sources/daily-20231215/EVIDENCE_SERVICE_CONTRACTS.md)已消费：Qwen #804 只取安装兼容文档，Imagen 2 @005 只取当期 allowlist 及可证实验水印；两项均不写 Books。除非找到更早的同版同契约原件，只定点重开归属，不借此推迟其它来源。

## 6. 复核

复核者：Goodall（非本日报作者，未写本日 Books 整合段）

结论：通过

核对 BJT 2023-12-14 窗、两份实际 arXiv 榜的 339 New / 60 Cross / 208 Replace、14 个每日源及独立触发的 NeurIPS 场次；只验列明的主题与实际可取范围。核对 28 个家族的 §3/4 对应、来源时钟、版本差额、证据及 Books 处置，复用 §5 分批证据；[终筛](../_sources/daily-20231215/REVIEW_SCOPE_LATE.md)发现的四项已补并定点回核，保留非线性引导费用、人工工具设计、综合而非流片，以及全正样本反退。代表抽检包括六个新榜排除、四对末批版本、CogVLM 和 H3T；未逐篇深审 607 个榜位，未将外部保留当作全覆盖。两项 OpenAI 不用当前 RSS 倒定首公开；Ch15/Ch79 两个实际写后均已通过，不改书。V3 结构及一致性校验通过，机器结果不代语义复核。
