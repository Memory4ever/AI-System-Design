# Daily Research — 2024-11-09

**规范：** V3
**窗口：** 2024-11-08 ～ 2024-11-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:14:03+08:00

## 1. 结论

最有用的增量不是某项倍率，而是三个可验证的设计边界：文档去重若只保留概率 membership，就不再能解释命中的是哪份原件；具身任务可复用 scaling 分析方法，不能照搬语言模型的参数/数据配比；跨请求的词面复用能代替部分 draft 计算，但其回报随续写的重复结构与分布而变。修订里，DISCO 补了验证集最优配置在测试集反退的例子；LightAvatar 修正了原先声称所有分辨率均更快的比较，不能把单一画幅的速度当普遍性质。

16 个窗内家族完成相应证据审阅（13 个新发布/技术材料家族，3 个重要修订家族）；OpenCoder 的论文与模型发布不是两个家族。Ch27 补入概率 membership 不返回候选身份的取舍，写后独立复查通过；Ch7、Ch48 的相关结论已有覆盖。所有记录仅支持各自受限命题，不主张复现、线上压测或物理安全验证。

## 2. 来源覆盖

具体入口、初筛理由、日期原始口径与可复核停止点见 [发现记录](../_sources/daily-20241109/DISCOVERY.md)。只检查每日来源与真实触发项，不扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 主线日期检索至 11-08 选举 [官方更新](https://openai.com/index/how-openai-is-approaching-2024-worldwide-elections/)；读当日原文三段。 | 已检查 | 运营与政策材料不入选；非生产安全效果证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news?subjects=alignment) 2024-10-31、11-14 相邻项之间，定点检索 Claude、安全、Agent；[computer use/Haiku 原公告](https://www.anthropic.com/news/3-5-models-and-computer-use)为 10-22。 | 已检查 | 日切片未取得入选研究；不覆盖未列资料。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/) 和 [Google Research](https://research.google/pubs/) 的 11-08 前后模型、训练、推理与多模态索引检索；暂停家族不打开或替代追查。 | 受阻 | 当前可检索的相关日期切片不等 2024 全页；指定家族按用户范围排除。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 该日开放模型、训练与架构定点；读 [11-08 Llama hackathon](https://ai.meta.com/blog/llama-hackathon-india/) 端侧/压缩代表描述。 | 已检查 | 应用活动无机制与对照，不入选。 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/blog/) 的代码、语言、多模态版本，9-19 Qwen2.5 与 [11-12 Coder 全系列](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 为边界。 | 已检查 | 11-08 日期切片无足以保留的发布。 |
| SRC-DEEPSEEK | [Research/News](https://www.deepseek.com/) 与 [API 更新记录](https://api-docs.deepseek.com/updates/) 的 2024 模型、训练与推理变更切片；检查 11 月条目及相邻 V2.5/V3。 | 已检查 | 可恢复的发布目录无 11-08 入选项。 |
| SRC-MOONSHOT | [Kimi 平台 changelog](https://platform.kimi.com/blog/posts/changelog) 与 [官方 Kimi 仓库](https://github.com/MoonshotAI) 的 2024 长上下文、Agent、后训练；Context Caching 放量为 11-04，检查至下一条 12-02。 | 已检查 | 两条不是窗内更新；未把 k1.5 当 2024 发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停腾讯混元及不可分材料，不访问其原件或补扫。 | 受阻 | 用户排除（不是访问故障），不作无遗漏断言。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查、[发布记录](https://docs.z.ai/release-notes/new-released) 与 [GLM-4-Voice 官方历史说明](https://github.com/zai-org/GLM-4-Voice) 定点核 2024 声音/生成/GLM；Voice 10-25。 | 受阻 | 现 Research 首屏与 docs 不是连续 2024 档案；可检索日期切片无窗内录取。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 搜 2024 对应的语言/图像/视频生成、架构与训练；结合该日榜页作者核 VQ-KD 归属。 | 已检查 | 同一 VQ-KD 根稿在 OpenReview 11-06 已公开；不包括 AI for Science。 |
| SRC-BAIDU-ERNIE | [ERNIE](https://ernie.baidu.com/blog/zh/) 与 [公开仓库](https://github.com/PaddlePaddle/ERNIE) 2024 模型系统日期检索，定位 [百度世界 2024 iRAG 说明](https://developer.baidu.com/article/detail.html?id=3417865)指向 11-12。 | 受阻 | 现博客不展示连续 2024 归档，近窗发布不当作当窗。 |
| SRC-XIAOMI-MIMO | [MiMo 官方模型仓](https://github.com/XiaomiMiMo/MiMo) 与 [MiMo 目录](https://mimo.xiaomi.com/)；MiMo 初代公开在 2025 期。 | 不适用 | 不用其他小米业务反代该来源。 |
| SRC-MINIMAX | [MiniMax 博客](https://www.minimax.io/blog)及官方新闻的 2024 文本、多模态、长上下文切片：Video-01 08-31、[abab7-preview](https://www.minimax.io/news/abab7-preview-release) 11-06。 | 已检查 | 日期切片未得入选窗内发布。 |
| SRC-ARXIV | [2024-11-08 官方 CS 日榜快照](https://web.archive.org/web/20241108024618id_/https://arxiv.org/list/cs/new)，实收 362/64/244，末项 `2411.03217`；仅按约定的主线主题及语义补看。 | 已检查 | 不是全学科逐项复核；暂停和安全范围不作覆盖断言。 |
| 表外：[Epoch AI](https://epoch.ai/frontiermath/tiers-1-4/the-benchmark) | arXiv 线索实际触发，核 11-08 作者同名首发、[后续权限澄清](https://epoch.ai/latest/openai-and-frontiermath)的时间边界。 | 已检查 | 后续评测结果、合同与题目集不回填到 v1。 |
| 表外：[OpenCoder](https://github.com/OpenCoder-llm/OpenCoder-llm) | arXiv 线索实际触发，核作者模型发布及其他资产的时序。 | 已检查 | 不把后来的清洗代码、数据或训练中间点算作 11-08。 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/) | 只核同日 arXiv Magentic-One 是否已有同核心首发。 | 已检查 | 原作者报告与实现于 11-04 已公开；本窗不计。 |
| SRC-OPENREVIEW | 由 v1 目录和会议线索定点去重 SVDQuant、VQ-KD 和 DiMSUM；不遍历 NeurIPS/ICLR 投稿。 | 已检查 | 指定 Google 家族仍暂停。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Crystal](https://arxiv.org/html/2411.04156v1) | 2024-11-08 | 已发布模型的新训练分析显示代码加权 adaptation 可反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LSHBloom](https://arxiv.org/html/2411.04257v1) | 2024-11-08 | 把近重复 pair 索引改为逐 band membership，以可调假阳性换空间；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#duplicate-detection-与-retention-policy-必须分离) |
| [CodeTree](https://arxiv.org/html/2411.04329v1) | 2024-11-08 | 将测试反馈与策略评分/终止分责，给显式树搜索保留预算控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Raising Body Ownership via Robot-Centric Pooling](https://arxiv.org/html/2411.04331v1) | 2024-11-08 | 本体感觉作为图像池化查询，检验视觉相似分身的干扰边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Bayesian Calibration of Win Rate Estimation with LLM Evaluators](https://arxiv.org/html/2411.04424v1) | 2024-11-08 | 把 judge 的胜率偏差转写为类别条件准确率与先验，不把投票比例当人口真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Scaling Laws for Pre-training Agents and World Models](https://arxiv.org/html/2411.04434v1) | 2024-11-08 | 观察编码/损失/模型接口改变有效拟合前沿，阻止直接搬用 LLM 配比；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#从单轴经验律到联合可检验外推) |
| [Gradient Localization Improves Lifelong Pretraining](https://arxiv.org/html/2411.04448v1) | 2024-11-08 | 用显著片段与普通训练样本的梯度比选择参数更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TECTON](https://arxiv.org/html/2411.04535v1) | 2024-11-08 | 让可训练头提出候选、冻结基座重选工具，拆开分布内专长和外域再判断；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FrontierMath](https://arxiv.org/html/2411.04872v1) | 2024-11-08 | 饱和且可能污染的题集改为新编难题、答案核验、隔离与复查，显出评测人口与证据权限的代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Boosting Latent Diffusion with Perceptual Objectives](https://arxiv.org/html/2411.04873v1) | 2024-11-08 | 将冻结 decoder 的中间特征用于约束 latent 去噪的视觉误差，训练额外成本与采样路径分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OpenCoder](https://arxiv.org/html/2411.04905v1) | 2024-11-08 | 把清洗、可重建训练语料、anneal 和分阶段 SFT 分成可审切片；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [M3DocRAG](https://arxiv.org/html/2411.04952v1) | 2024-11-08 | 对照同一系统中多图页检索索引、候选页预算与回答质量，辨认图证据通过 OCR 遗失的失效域；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SuffixDecoding](https://arxiv.org/html/2411.04975v1) | 2024-11-08 | 将本请求与历史请求的 suffix 树作为无模型 drafter，验证重复分布对接受/收益的影响；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-lexical-reuse-到-verifier-state-semantic-retrieval) |
| [DISCO v5](https://arxiv.org/html/2405.04304v5) | 2024-11-08 | 重要修订：补 classifier F1 与实际延迟分离、非零温及验证到测试反例；不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-结构必须同时优化-coverage-与-verification-waste) |
| [LightAvatar v2](https://arxiv.org/html/2409.18057v2) | 2024-11-08 | 重要修订：纠正对 GaussianAvatar 的速度结论，明确分辨率变化使排名反转；不重复评分 | 深入完成 | 仅报告 |
| [FactTest v3](https://arxiv.org/html/2411.02603v3) | 2024-11-08 | 重要修订：将 shift 校准保证及其接受索引条件化证明明确化；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Crystal](https://arxiv.org/html/2411.04156v1)

模型及三段数据方案已见 [作者 2023 年原始报告 §4.2](https://www.llm360.ai/reports/LLM360-Towards-Fully-Transparent-Open-Source-LLMs.pdf)，非 11-08 权重首发。采用本日技术材料新增的 v1 §3、§5.1–5.2、Fig. 5/Table 4：改变纯文本/代码配比时不少指标在切换点先下滑，再在阶段内恢复；较后的 code-centric adaptation 不总提高基座或相应 SFT 下游效果，故不能把纯加代码最后阶段当免费改善。7B/相同家族的阶段差有一定辨识力，但阶段 token 数、样本、配比与学习率不是独立开关；与 Llama/Code Llama 的跨报告 token 预算也不能归因。仅保留这条数据配方反例，不采用一组可外推的比例。

### [LSHBloom](https://arxiv.org/html/2411.04257v1)

v1 §2.3、§4.1–4.4 和 §5：MinHash LSH 模型本就是近似 Jaccard，桶中的原始 pair 能留给二阶段复验；作者改成每 band 一个 Bloom filter，只返回“至少有一 band 命中”，失去原件身份或直接聚类/审计能力，且在原 LSH 判定误差之上增加 Bloom 假阳性。在每个 filter 误判独立且填充服从设计条件时，合计额外误报为 `1-(1-p)^b`；这不是系统总误删率。§5 实测 peS2o 从小切片到 39M 文档，以 wall time 和磁盘文件大小比较；语料上的资源收益与构造密集近重复校验集的 F1 属不同人口。§5.3.2 的 54× 是 RedPajama 级外推，不是实跑，不推断最终模型训练或防污染更好。Ch27 在已有 retention、provenance 与撤回讨论之间补入概率布尔不提供原件身份的分支，只取原理，不取性能倍率。写后独立复查实际新增行、两个相邻论点和 exact v1 §4，确认无无损、准确撤回或净收益越权。

### [CodeTree](https://arxiv.org/html/2411.04329v1)

v1 §3.1–3.2、§4.2、Tables 2/4、§6：把策略、生成、修补放在一棵候选树上，同时让运行反馈与 Critic 的排序、终止和额外验证分责；不是一次 generate 后反复修补同一条路径。以 GPT-4o-mini 的 HumanEval/Plus 消融，移除可见测试通过后的二次判断或节点提前终止，功能通过率比完整配置下降；不可把可见测试或 Critic 评分当隐藏测试正确。不同模型或预算的成绩不能归因于控制策略，论文承认较小模型跟不稳角色与反馈，且额外上下文/调用增加成本；不将代码测试成功外推到任意工具、权限或生产环境。作为单任务控制证据仅报告。

### [Raising Body Ownership via Robot-Centric Pooling](https://arxiv.org/html/2411.04331v1)

v1 §III、§IV 表 I、Fig. 5：本体状态嵌入给图像 feature map 的空间池化加条件，以同步图像/本体对和负样本做对比监督，并在同批示教上联合训练 reaching policy。在 CoppeliaSim/PyRep 仿真 UR5 的分身干扰中，跨位置平均成功率为 RcP 76.2%、Spatial-Softmax 27.7%、R3M 1.8%；真机 Franka Panda 在 50 个目标位置配对比较有无分身，RcP 96%/92%，对照 90%/14%、40%/2%。不同干扰位置仍有下滑、重叠时会错取分身特征；像素移位是受控扰动，非自然相机/跨本体保证。评估是固定 reaching 任务，不采“身体所有权”作心理或普遍安全结论。保留为 Ch26 感知与本体接口的历史案例，不因单任务池化设为通用 VLA 架构。

### [Bayesian Calibration of Win Rate Estimation with LLM Evaluators](https://arxiv.org/html/2411.04424v1)

v1 §3–4、Tables 1–3 和 Limitations：把观测的评委胜负拆成未知人口真胜率和两类真实人类标签条件下评委的正确率；BWRS 需要可用的正确率先验，Bayesian Dawid–Skene 依赖多个评委推断潜在人类偏好。对 HANNA、OpenMEVA-MANS、SummEval 的 OOD 先验是有限标注迁移对照，指令遵循三集无对应 OOD 先验，不声称无需人评得知真值；同源评委和错先验都可相关偏移，少量评委与协议也限制推断。作为 Ch66 judge 校准例证，现有测量职责不因局部协议改变。

### [Scaling Laws for Pre-training Agents and World Models](https://arxiv.org/html/2411.04434v1)

v1 §3–5、图 2/3/4/8、附录 B–C：同一个 Bleeding Edge 人类离线游戏数据源，比较以冻结 VQGAN 输出预测视觉 token 的 WM，和只在动作位预测的 BC；同为 GPT-2 式核心，也有 CNN 将图像压成一个输入/独立读动作的分支。作者在可观测训练曲线上使用 frontier-fit；当训练没有跨越最优点则拟合参数化 loss，二者证据强度不同。替换 256→540 视觉 token 的 WM 配置时，模型规模指数约 0.49→0.62；同时改变了 VQGAN 规格，不能把差异归于 token 数量的唯一因果。BC-Token 的监督更稀疏、损失的粒度不同；不是将同样 loss、数据 token 单位或计算包直接比较。论文报告若干留出规模点的离线 loss 检查，没接 online reward、实机闭环或多游戏通用性。Ch7 已将数据/tokenizer、目标、模型族与参照、留出外推检查绑定；可迁移方法已覆盖，不重复设 World Model 的固定指数。

### [Gradient Localization Improves Lifelong Pretraining](https://arxiv.org/html/2411.04448v1)

v1 §3.1–3.3、§4 式 (1)、§5 Tables 2/3。对 TempLAMA 新旧实体的显著 span 与普通自回归片段取每层梯度范数比；用此比分配学习率或冻结低响应层。跨年份 Wikipedia 域适配基础之上做一轮编辑语料的继续预训练；比较 vanilla、MixReview、LoRA、RecAdam。GPT2-Large 2020 的 TempLAMA PPL，vanilla 56.72→冻结低相关层 55.19；同人口 ECBD NP 却从 43.97→44.20，不能推断无退化。§5 的评估是填空困惑度，不是准确生成时效事实、跨实体因果定位或完备的旧能力保留试验；GPT-Neo 出现在梯度分析，不应把 GPT2 的更新结论转借全部模型。作为局部训练对照保留，不替代 Ch28 的更新/保留验收规范。

### [FrontierMath](https://arxiv.org/html/2411.04872v1)

v1 §2.1–2.5、§4 和 §7：让数学家新编题，以可自动核对的终答案约束题型，隔离未公开题，使用同行复核以及防低成本猜测的题目设计；作者在二审 25 题中发现 1 道首审未检出的答案错误及未声明条件等问题。实验允许执行辅助数学实验，并绑定具体工具/生成预算；只测这批可判分题的答案，不是形式证明正确性、通用推理或所有数学题总体成绩。没有把未公开等同可证明无污染；[2025 年作者澄清](https://epoch.ai/latest/openai-and-frontiermath)关于资助与开发样本访问的后续信息不计 v1 结果。该版作为评估维度与抽检案例留档，当前不扩到 AI for Science 的数学研究或新增评估标准。

### [TECTON](https://arxiv.org/html/2411.04535v1)

v1 §2–3、Tables 1–2：仅训练工具头作为候选提出者，第二次推理禁用该头，让冻结基座基于候选与此前理由进行生成/打分。对照 ToolkenGPT、CoT 及可用数据上的 Trice；动态示例移除时部分 OOD 集退步，GSM8K-XL 的生成版还略输 ToolkenGPT。结果是有限数学工具集的 exact-answer，工具选择被局限于候选及其上下文；没有验证外部工具权限、调用副作用或一次额外模型推理能净降成本，故不改变 Ch78 的工具调用契约。

### [Boosting Latent Diffusion with Perceptual Objectives](https://arxiv.org/html/2411.04873v1)

v1 §3–4、Tables 1–3：从噪声状态和模型输出还原 clean-latent estimate，将其与真实 latent 送同一冻结 decoder 取中间 activation 的差，作为第二训练阶段的附加目标，不改推理的 ODE/离散采样器。作者在 ImageNet-1k、CC12M、S320M，256/512 分辨率有对照；比较通常是 50-step DDIM、原训练 phase 对上 LPL phase（基线同样二阶段），不同训练范式的图像品质多数改善但 DDPM 的 density 有轻微反退。额外 decoder 正反计算和数据图像先验仍在，不能把同采样步解释为训练计算等成本或所有内容/指标稳定；未核部署时延。仅报告该特定 latent 目标/decoder 耦合分支。

### [OpenCoder](https://arxiv.org/html/2411.04905v1)

v1 §2 清洗/RefineCode、§3 训练与 §4–5 的分阶段 SFT/消融：以代码语言规则和近重复处理形成预训池，补召回代码相关网页，把较有结构的合成数据用于退火与代码专用 SFT；只接受各实验设置下的数据配方对照，不从跨模型 HumanEval 表分离数据、模型规模和总预算。作者仓库把论文的 arXiv 上线记 `11/07`（与北美出版标记不构成不同正文；北京时间公告用原榜），模型 `11/08`，4.5M 后训数据 `11/09`、RefineCode metadata `11/15`、中间 checkpoint `11/19`、清洗代码 `12/08`。故能力、可再生成的训练输入、确实当日发布的 artifact 分开，不把 v1 资源表的完整性宣称为模型发布当日已齐。配方只报告作复现范围实例，未运行数据管线或训练。

### [SuffixDecoding](https://arxiv.org/html/2411.04975v1)

v1 §3–4、Table 1 与 §4.3：在当前 prompt/已生成内容和历史请求分别建 suffix 树，按匹配跨度和续写计数扩 candidate tree，目标模型独立验证 accepted prefix。对 AgenticSQL Enrich 的 8×H100 80G、Llama-3-70B-Instruct TP8、对照 SpecInfer 用 Llama-3-8B-Instruct，Table 1 树配置 354 tok/s、18.4ms TPOT，增量对照 134 tok/s、55.9ms，SpecInfer 139 tok/s、51.3ms；同表 Classify 的线性配置吞吐略胜树配置，收益依赖负载。§4.3 分布切换的模拟 greedy verifier 是接受/步数证据，不是并发真实 SLO；不能借后续改题版的 SWE-Bench/EAGLE 结果，未披露服务尾部 SLO 与生产租户负载。跨请求索引维护、重复覆盖、冷启动与隔离均计费，低相似度退回短候选或 target。Ch48 已把词面复用、跨请求 scope、target commit 与分布漂移成本分开，不加第二 owner。

### [M3DocRAG](https://arxiv.org/html/2411.04952v1)

v1 §3–5、Tables 1/4/6：先把候选 PDF 栅格化按页建多向量索引，召回少量页图交给现有 VLM；用 3,368 PDF、41,005 页的 M3DocVQA 把供给到正确文档的旧任务改成开放检索，能按图、表、文本和 hop 逐项看遗漏。视觉与 OCR 文本主系统同时换 retriever/reader，Table 1 不能唯一归因；Table 4 固定 ColPali+Qwen2-VL 比索引速度与准确，Table 6 固定读端换检索器，给局部取舍证据。多页重排序、索引占用与视觉 prompt 均计成本；没有多租户并发 SLO 或生产扩展保证。已有组件的新测试与局部用法，仅报告。

### [DISCO v5](https://arxiv.org/html/2405.04304v5)

对照 [v4](https://arxiv.org/html/2405.04304v4) 限定增量：v5 Appendix D.2 解释候选“续/停”分类 F1 不等延迟（两类错判费用不同）；Appendix G/Table 6 新增 CNN-DM 非零温度对照，并指出验证集选出的静态长度到测试上不如固定 5。v5 §4/Appendix C,E 用单 A100 80GB、该稿指定配对；新证据是所测设置的平均延迟，并非 P95、吞吐保证、非零温逐串相同或任意流量都应重新调控制器。Ch48 已覆盖计入该负载实际 draft/verify 费用、校准与回退的取舍。

### [LightAvatar v2](https://arxiv.org/html/2409.18057v2)

作者 comments 明示本版纠正 GaussianAvatar speed benchmark。关联 [v1](https://arxiv.org/html/2409.18057v1) 与 v2 Appendix §8.4/Table 5：原口径声称 LightAvatar 在各分辨率均较快，修正后的正文仅在低分辨率快；逐像素神经计算在高分辨率下上升，而受测 GaussianAvatar 的 rasterization 对分辨率变化相对平缓，高分辨率排序反转。不能泛化为任意硬件的 crossover，不混入同文其他端到端比较或对某种通用生成架构做建议。作为防用错误性能断言的局部纠正留档。

### [FactTest v3](https://arxiv.org/html/2411.02603v3)

定点对照 [v2](https://arxiv.org/html/2411.02603v2)：同样的 rejection-sampling 校准思路在 v3 §3.2 写成 Theorem 3 并于附录补接受索引条件化的证明。目标不是保证某条回答真实，而是在独立的目标负例条件分布、正确有界的密度比支持与校准抽样条件下，以校准数据的高概率约束错放负例率；标签、密度比未知以及 conditional shift 都不由此自动解决，过少接受样本可以退成全拒答。与未实现的上线阈值保证和覆盖率分开，仅记录本次证明补全，不把首次提出算到本日。

## 5. 缺口与下一步

- 以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得指定原件或权限时重开对应项。
- 暂停范围：腾讯混元及不可分材料、指定 Google/OpenReview 家族 `FDruZlKWUb`，仅在用户撤销暂停后定点重开；AI for Science 维持 ROADMAP 阶段边界。
- 外部范围边界：Z.ai、Google、百度的索引未给出完备、连续的该年该日清单；已见日期切片不授全量覆盖，出现有日期的当日原始公告或精确论文再单项重开。
- 本窗外部保留：[Nunchaku 发布史](https://github.com/nunchux-ai/nunchaku/blob/main/README.md#news)把 SVDQuant 的公开发布写成 11-07（无时区，未指向可断定实际开放日的首个 engine 工件）；论文同核心 10-04 已公开。只有能确认工程 artifact 公开日及其精确身份的正式 tag/release 或发布公告才重开该事件，不计入本次候选、Books 或覆盖断言。

## 6. 复核

复核者：主任务日级独立终审（非作者 `day20241109`）；Ch27 写后由 `day20241109` 对 exact-v1 §4.1–4.4 和实际邻接正文独立回读。

结论：通过

核完整原榜 362/64/244 与目标公告、16 个家族的证据/Books、DISCO 及 FactTest 的精确比较和 LightAvatar 勘误。抽查 SQL 路由、官方运营提示、应用 showcase、AdaCache 同核替换与更早的 Magentic-One、VQ-KD、SVDQuant、DiMSUM 原件，不以题名命中、日标签或会议提交日计首发。修正 LightAvatar 是速度结论更正而非论文撤回；区分 LSHBloom 命中、假阳性与可追溯候选，验实际 Ch27 位置及旧路径。未逐项审阅非相关条目或全部版本。V3、Markdown 和差异检查通过，剩余外部限制见 §5。
