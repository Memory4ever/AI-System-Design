# Daily Research — 2023-07-14

**规范：** V3
**窗口：** 2023-07-13 ～ 2023-07-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:35:00+08:00

## 1. 结论

共 17 个家族，包含两项重要修订和一次独立数据制品发布。解码投机可以缩短单请求关键路径，但不能交出提交权；图像像素可混合尺寸打包，仍要保护单样本的注意力、pooling 与对比监督身份。两处 Books 已通过实际独立写后。场景图与真机验收、检测参考条件、Fair-Speech 数据人口与语音标注的跨库反例均保在报告中，未冒充生产验证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 日切无当窗记录，[旧 Research 07-14 回放](https://web.archive.org/web/20230714043541id_/https://openai.com/research)可见最后研究条目为 07-06。 | 已检查 | 限实际 RSS 和邻窗索引，不称站点无遗漏。 |
| SRC-ANTHROPIC | [旧 Research 07-11 回放](https://web.archive.org/web/20230711191335id_/https://www.anthropic.com/research)最新具日研究为 06-29；旧 News 的 Claude 2 与 frontier 安全夹界，Alignment 专站邻项 07-18。 | 受阻 | 缺目标日可裁窗原始研究目录或具体作者原件；不以晚文回填。 |
| SRC-GOOGLE-AI | [07 月 Blog](https://research.google/blog/2023/07/)的 Symbol tuning 是旧论文再介绍；Bard 更新仅开放范围。实读同期周边的论文入口，两处均无按 07-13 日裁的清单。 | 受阻 | [Google 和 DeepMind 回放](../_sources/daily-20230714/DISCOVERY.md#机构历史入口停止点)缺同期可枚举论文序列。 |
| SRC-META-AI | [Fair-Speech 数据卡](https://ai.meta.com/datasets/speech-fairness-dataset)及博客核为当窗制品；Newsroom UTC 切片 0，[当日 FAIR 回放](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/)近刊可见至 06-29。 | 受阻 | 回放首屏不代当日全量，缺可裁窗的 FAIR 分页或具名技术稿。 |
| SRC-QWEN | [官方公开制品表](https://qwenlm.github.io/zh/blog/qwen/)首批 Qwen-7B 为 08-03；另核 PolyLM 作者资产，不混为 Qwen。 | 已检查 | 只裁具名模型线。 |
| SRC-DEEPSEEK | [作者制品表](https://github.com/deepseek-ai/DeepSeek-LLM)有年末具名发布，同窗官方主页历史 CDX 无 200。 | 受阻 | 缺同期技术目录或具日作者稿；不裁公司成立日。 |
| SRC-MOONSHOT | [开发者变更史](https://platform.kimi.com/blog/posts/changelog)起于 2024，注册博客无当窗 200 回放。 | 受阻 | 缺可裁日期的旧平台发布或作者原件，不以现行索引断无。 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 仅在用户解除暂停后重开 |
| SRC-ZAI | [ChatGLM2 主分支提交切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-11&until=2023-07-15)的可见实际提交在 07-12 和 07-14；Research 同窗无 200 回放。 | 受阻 | 缺可裁窗研究目录或具日的一手技术变化。 |
| SRC-BYTEDANCE-SEED | [实际 2023 年限定 API](../_sources/daily-20230714/DISCOVERY.md#机构历史入口停止点)论文 11 项、英语博客 0，均到末页；最近日期 06-13 与 08-28。 | 已检查 | 只认当前回填目录结果，不拿登记日当首公开。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-12&until=2023-07-14)无可见提交；[官方沿革](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)归 ERNIE 3.5 到 05 月，技术博客同期无 200 回放。 | 受阻 | 缺具日的旧技术目录或作者发布。 |
| SRC-XIAOMI-MIMO | [公司发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首次公开 MiMo 推理模型在 2025 年 4 月 | 不适用 | 只指注册的 MiMo 模型线 |
| SRC-MINIMAX | [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只定 Talkie App 6 月、Web 12 月；同期没有可见技术主页回放。 | 受阻 | 缺 07-13 一手技术稿或具日版本，月级产品发布不能代。 |
| SRC-ARXIV | [CS 当日公告](../_sources/daily-20230714/DISCOVERY.md#arxiv-同期公告)326 New、50 Cross、226 Replace；[声学及统计主题补检](../_sources/daily-20230714/DISCOVERY.md#本窗有界主题补检)均到实际末端。 | 已检查 | 范围限合同主题和具名重要版本，声学两条跨榜去重后各计一次。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Predictive Pipelined Decoding](https://arxiv.org/html/2307.05908v1) | 2023-07-13 | 同一 target 前段提出猜测，用独立单元预跑下一位置部分层，最终 argmax 才提交；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#为什么验证可以并行)，已独立写后 |
| [SayPlan](https://arxiv.org/html/2307.06135v1) | 2023-07-13 | 按需展开环境分层图、独立路径求解与图模拟器反驳，控制计划上下文与预执行校验边界；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器)的状态抽象、判定与执行职责 |
| [Patch n' Pack: NaViT](https://arxiv.org/html/2307.06304v1) | 2023-07-13 | 将不同长宽比样本按 token 预算打包，用 attention/pooling 挡住跨样本读取，保独立读出；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#一个思想实验同样是-256-个-token)，已独立写后 |
| [Meta Fair-Speech 数据发布](https://ai.meta.com/datasets/speech-fairness-dataset) | 2023-07-13 | 按助手任务与自报人口提供可核转录评估语料，把语音模型的总误差拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是语料制品与评估人口，不是确证算法提高公平性 |
| [MoP-CLIP v1](https://arxiv.org/html/2307.05707v1) | 2023-07-13 | 先分域内和未见域再决定是否混用已有 prompts；2 + 1 + 2 = 5 | 标准完成 | 仅报告：已知域分类与未见域代理，不证明校准拒答 |
| [ViT fine-tuning invariances v1](https://arxiv.org/html/2307.06006v1) | 2023-07-13 | 互换探针的参考模型，分开得到与丢失的不变性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限探针的层匹配，非真实计算搬移 |
| [SeDID v1](https://arxiv.org/html/2307.06272v1) | 2023-07-13 | 检测证据明确依赖可访问的参考模型和已验证的数据人口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御评价限参考条件，不提供规避方法或有效性保证 |
| [Instruction Mining v1](https://arxiv.org/html/2307.06290v1) | 2023-07-13 | 用真实微调验证损失来比较训练数据代理，不给单样本抽象质量定真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部训练与跨池反例，未证明普适训练数据规则 |
| [Contrastive Decoding v2](https://arxiv.org/html/2210.15097v2) | 2023-07-13 | 重要修订：新增共享 tokenizer 但不同模型家族的 expert/amateur 存在例，不重复评分 | 深入完成 | 仅报告：没有跨 tokenizer 或模型预算受控对比的证据 |
| [DataComp v3](https://arxiv.org/html/2304.14108v3) | 2023-07-13 | 重要修订：新增同一筛选器在改 batch 与骨干后排序稳定程度的检查，不重复评分 | 深入完成 | 仅报告：固定规模与交换预算下的敏感性，不发通用数据排序证书 |
| [DistMT-LSVI v1](https://arxiv.org/html/2307.05834v1) | 2023-07-13 | 先识别任务再选择共享经验；并行采样量与归因于共享本身的收益必须分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：共享样本条件和 Atari 对照不证明异步 LLM rollout |
| [Self-Distilled Quantization v1](https://arxiv.org/html/2307.05972v1) | 2023-07-13 | 同架构浮点教师为整数部署分支提供 attention 与输出双蒸馏目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 encoder 与量化路径的质量对照，不是低比特实现或 SLO |
| [Safe Self-Distillation v1](https://arxiv.org/html/2307.05977v1) | 2023-07-13 | 将指定输出类别的防护效果与保留普通图像质量放在两套独立评价；不以代理标签当事实；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定非操作性过滤评价，不采用数据或安全保证 |
| [PolyLM v1](https://arxiv.org/html/2307.06018v1) | 2023-07-13 | 后期重配低资源语言、平行文与语料质量，公开记录这种复合切换而非把比例当单因果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语言、质量和后期 token 预算共变，不把单个比例写成训练规则 |
| [VELMA v1](https://arxiv.org/html/2307.06082v1) | 2023-07-13 | 将视觉前端的路标和历史动作转成文本状态接口，用替代输入的弱反例验路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态 Street View 仿真，不是实景定位或自主车辆安全 |
| [LR-MoE v1](https://arxiv.org/html/2307.05956v1) | 2023-07-13 | 语种有监督的帧级选择跨专家层共享，将路由粒度和容量取舍带进混说识别对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定声学任务的有界对照，不改变通用 LLM MoE 机制 |
| [Can Large Language Models Aid in Annotating Speech Emotional Data? v1](https://arxiv.org/html/2307.06090v1) | 2023-07-13 | 对同一语音标注目的分开纯文本、加入声学线索、以及增广人工标签三种处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：演员对话的有限反例，不据此确认情绪真值或上线可用 |

## 4. 证据与知识整合

### [Predictive Pipelined Decoding](https://arxiv.org/html/2307.05908v1)

New #161。§3/Algorithm 1 中完整 target 贪心决定当前 token；额外分支读取的是假定当前 token 成立时的下一位置前段状态。命中可直接接后段，未命中只弃分支、不回滚当前正确输出。§4.3 Table 1 的 Vicuna-13B 测的是 SQuAD/WMT/CNN-DM 上中层 top-k 中是否含最终 top-1；正文说首层 15、表头为 10，只按证据一致的 20 等层读。Fig. 2 以层耗时和独立命中近似估计，不证真实部署、完整费用或随机分布；Alg.1 的打印停止条件也不复制为服务实现。[Ch48 的实际写后](../_sources/daily-20230714/BOOKS_PRE_REVIEW.md#两章实际写后通过)只采用跨位置的前段预计算和正确前缀回退。

### [SayPlan](https://arxiv.org/html/2307.06135v1)

New #264。§3 靠分层场景图逐步展开任务相关节点，路径给独立求解器，带动作前置条件的图模拟器负责指出不可行步骤。§5.1 Table 3 的 office 图表示 4,962→888 token 不包含整个 prompt、后续展开或反复尝试；否定、计数和距离会错。§5.2 的 30 个规划题与 5 轮上限下仍有 6.67% 图节点幻觉；Table 4 的正确/可执行分母不能换成真实机器人完成率，Appendix G 只是有限实机示例。Ch79 已覆盖形式状态、路径/动作可行性与真实执行回证，不另写。

### [Patch n' Pack: NaViT](https://arxiv.org/html/2307.06304v1)

New #315。§§2.1–2.3 每张图的二维位置、样本 attention 和独立 pooling 不能省略；序列的尾部 token padding 与对比表里要排除的占位样本是两种不同补齐。§3.2 Fig. 5 是同 FLOPs 的 NaViT-B/16 混合/固定分辨率对照，见到更多小图和多分辨率有关，不能归成 attention mask 优化；Fig. 4 是假定每图 256 token 的额外 attention 计算开销估算，不是实测 kernel 时间。Ch23 写的是分辨率、样本标识、两种 mask/占位同时验收，[实际写后](../_sources/daily-20230714/BOOKS_PRE_REVIEW.md#两章实际写后通过)通过。

### [Meta Fair-Speech 数据发布](https://ai.meta.com/datasets/speech-fairness-dataset)

[官方当日博客](https://ai.meta.com/blog/improving-fairness-and-robustness-in-speech-recognition/)确认数据事件；卡的 26,471 条、593 位受试者、七类 US 数字助手任务以及自报人口和转录，允许在所收范围内比较各切片，不等全地区、公平或隐私保证。博文另一个 867 人实验不是同一人口，不能借其结果认证数据制品。本窗不重计六月会议机制或 2024 数据论文。

### [MoP-CLIP v1](https://arxiv.org/html/2307.05707v1)

New #90。§3 先决定是否属于训练已见域，再在单 prompt 或多个 prompt 混合间选择。DomainNet Table 2 的 88.54 对 88.65 是 seen AA，82.02 对 76.79 是 unseen CA；Table 4 校准对照有纯合并更益未见域却降低已见域的反侧。不能从改进一侧宣布路由概率是可靠偏移或拒绝信号；还要支付保留多份提示和分支推理。

### [ViT fine-tuning invariances v1](https://arxiv.org/html/2307.06006v1)

New #210。§3 的 STIR 是针对一份参考网络查功能上的不变性，换参考方向后所得/所失不变性不同；图 1–4 有早层 CKA 较高而不变性仍差、不同任务层匹配变化的情形。证据是针对所测 ViT、探针目标、训练和数据的统计对应，不是已观测计算在层间物理迁移或某一位置可替代因果回路。

### [SeDID v1](https://arxiv.org/html/2307.06272v1)

New #303。仅采 §§4.4–4.5 的检测比较和参考依赖：Table 2 的 DDPM/数据集对照区分 ROC 指标与特定阈值准确率；Table 1 是已有方法，Table 3 只是模型和数据清单，不能当泛化结果。没有证明陌生生成分布、其它参考模型或真实混合流量可保持指标；不采用阈值、绕过或攻击细节。

### [Instruction Mining v1](https://arxiv.org/html/2307.06290v1)

New #310。§4/Fig. 2 的单变量相关与 Table 3 的 OLS/逐步回归系数不同；相关性来自用不同监督子集实际更新并比较固定验证集。Table 4 把评分器用到另一候选池做 LLaMA-7B 微调，但复用同一评价集，部分细档子集低于随机；没有将评估人口全部迁移。模型版本、筛选预算、微调和独立验证均计费。

### [Contrastive Decoding v2](https://arxiv.org/html/2210.15097v2)

Replace #435。对比 [v1](https://arxiv.org/html/2210.15097v1)，v2 Appendix H 增 GPT-J expert、GPT-2 small amateur，在两者共享 tokenizer 下为跨家族兼容提供一例。该条件决定可比的离散支持；不据此跨 tokenizer 混用概率，或以模型数据/预算不同的指标作同配置优势。旧采样和搜索比较已在父版，新稿的风险声明也不是新性能或规避证据。

### [DataComp v3](https://arxiv.org/html/2304.14108v3)

Replace #510。与 [v2](https://arxiv.org/html/2304.14108v2) 的固定训练流程分开，v3 Appendix L Tables 10–11 核中档 batch 4096→8192，以及等 MAC 用 ConvNeXt 代 ViT-B/32。报告 ImageNet/38 项均值的排名相关分别为 0.96/0.98 与 1.00/0.87，样本同为作者流的筛选器，不推出任意小／大规模、预算或架构的排名不变。去重、延长训练和 1B 主结果不是此版的新证据。

### [DistMT-LSVI v1](https://arxiv.org/html/2307.05834v1)

New #134。§§3–4 把任务上下文关联到转移和奖励，识别后才能把同类信息交给协调者，理论以线性上下文 MDP 与任务可区分等条件为前提。§5/Fig. 2 的 Atari 比孤立训练按达到该孤立 agent 的若干奖励百分比所需帧数；增加 agent 数改变采样资源，不是固定总帧或包括通信在内的 wall-clock，对任意难以区分或非平稳任务没有保证。

### [Self-Distilled Quantization v1](https://arxiv.org/html/2307.05972v1)

New #195。§§3–4 的 fake QAT 路径训练加 attention 对齐与 soft logits KL，最后测实际 INT8 dynamic PTQ；XNLI InfoXLM-Base 的 73.8 对原 FP32 74.6 是受测质量，非吞吐。Table 2 XGLUE 的类别损失并不平均，Figure 4 的 4/2-bit 是 fake quantization；不把模型字节、benchmark 分数和实际 int4 kernel 盈亏混用。训练教师路径和分层误差诊断也付费。

### [Safe Self-Distillation v1](https://arxiv.org/html/2307.05977v1)

New #198。§4.2–4.4/Tables 1–2 的两套测量分别用既有分类器代理量和 MS-COCO 的 FID/CLIP 等；单一目标与多类别请求的分母不能拼接。与所列严格推理基线有代理命中变化，但同一基线也可能在质量列更好，不支持任意输入或任意场景的防护，不读或记录绕过步骤。

### [PolyLM v1](https://arxiv.org/html/2307.06018v1)

New #214。§3/Figs. 4–5 在预训练后阶段改变低资源语言占比，也更换质量层与平行语料；§6.3/Fig. 12 的 13B 无课程与约 97–100B token 的高质混合后段比较，无法隔离质量、额外训练、翻译对与比例贡献。[精确资产回执](../_sources/daily-20230714/INDEPENDENT_DRAFT_REVIEW.md#先回修的具名差异)显示 HF 的 13B 与 MultiAlpaca-13B 权重在本窗，1.7B 当日仅初始提交，权重在 07-14；指令数据文件 07-21、Chat-13B 权重 07-28，均不改论文日，也不令同清单资产共用一个首发。

### [VELMA v1](https://arxiv.org/html/2307.06082v1)

New #238。§4/6 先语言化候选路标与历史，语言模型提出环境中预定义的下一动作；Table 2 两套开发集的 2-shot GPT-4 TC 10.0/23.1 仍低于同一改进环境下重训的 ORAR* 的 22.6/29.9，不是等监督配置。Table 3 的不同图像前端各自微调 LLaMA-7B，不是冻结同一 checkpoint 后只换前端；入口漏识别有代价，但这是开发集对照，不认证真实路径可达性或控制正确。

### [LR-MoE v1](https://arxiv.org/html/2307.05956v1)

CS New #189／eess Cross #14，同家族。§3.2–3.4 对照整句路由，用受语种监督的 CTC 对齐产生帧路由，在语言专用专家层共享选择。§4.3 Table 4 的四语种 CTC，同一 30 秒输入估算 55.4 GFLOPs，共享帧路由 38.6M 参数、MER 21.8，对 sMoE 的 57.4M、25.1；无共享帧路由为 22.4，逐句为 23.5。监督和共享路径同时改变，不能将全部差额归于帧粒度；计算量不是实测吞吐。作为声学例子保留，不改写 Ch21 的通用稀疏路由。

### [Can Large Language Models Aid in Annotating Speech Emotional Data? v1](https://arxiv.org/html/2307.06090v1)

CS New #242／eess Cross #17，同家族。§V-A Fig. 2 的纯文本伪标签削弱下游分类，而不是逐条标签准确率测量。§V-B Table I 将文本加声学等上下文仍只有 42.7±0.9 UAR，对人标 45.4±0.83；目标 MSP-IMPROV 的 30% 调参、70% 测试，不是纯零接触迁移。§V-C Table II 的跨库 48.1±0.9 改成保留 IEMOCAP 人标、加 MELD 的伪标签，不能用来证明伪标签可直接替换人标，数据量与域也共变。只保留模态缺失与标签用法的区别，不认证情绪真值或采集/服务决策。

## 5. 缺口与下一步

本窗无待执行项。下列外部资料缺口与暂停来源均为终态保留项，不用于正面证据、Books、模型保证或无遗漏断言。仅在各自条件满足时定点重开具名来源：

- **历史研究目录：** Anthropic、Google Research/DeepMind 和 Meta/FAIR 缺可按北京 2023-07-13 裁定且可枚举的历史研究索引；旧首页、策展卡片、新闻夹界和首屏回放不代日目录。取得同期可裁窗目录、分页或具日期的一手研究原件，只重开 [§2 对应来源](../_sources/daily-20230714/DISCOVERY.md#机构历史入口停止点)。Fair-Speech 制品仍按独立证据保留。
- **历史技术发布：** DeepSeek、Moonshot、智谱、百度、MiniMax 缺可裁到本窗的同期技术发布正文、具日版本或可枚举研究索引。现行目录、窗外提交和产品月级日期不替历史覆盖。取得[对应具日技术原件或同期索引](../_sources/daily-20230714/DISCOVERY.md#机构历史入口停止点)才重开该来源，不由其它机构或回填列表补零。
- **暂停来源：** 腾讯混元未访问，只在收到用户明确解除暂停后重开，不走替代入口。

## 6. 复核

复核者：Codex `01a29bc9-7c6c-7493-a400-9378388a720c`（非报告作者、非 Books 写入者）
结论：通过

- **来源与停止范围：** 复算本窗 CS New/Cross/Replace `326/50/226`、eess `32/28/34`、stat `30/18/38` 及[来源账](../_sources/daily-20230714/DISCOVERY.md#本窗有界主题补检)对应三页指纹；仅核登记主题、具名证据/版本和分层排除，不宣称逐读 602 个 CS 事件槽。实际抽验 OpenAI RSS 和邻窗研究、Anthropic/Google/DeepMind/FAIR 留存正文、可见代码切片、Seed 年限定 API 末页及具名发行材料。OpenAI RSS 仅确认窗内切片空，Seed 论文 `11`／博客 `0` 仅确认现行 API；其它旧目录和暂停源按 §5 隔离。
- **身份、准入与证据：** §3/§4 同序同一组 17 家族（14 个 New、2 个重要修订、1 个数据制品）；#189/#242 在 eess Cross 与 CS New 各映射同一原 ID，不加计。复用[首批、后批和具信号排除](../_sources/daily-20230714/INDEPENDENT_CALIBRATION.md)、[15 项实际稿抽核](../_sources/daily-20230714/INDEPENDENT_DRAFT_REVIEW.md)及[声学两项回执](../_sources/daily-20230714/INDEPENDENT_EESS_CHECK.md)。重交实文的两条声学证据、NaViT Fig. 4 估算、PolyLM 分资产日期、VELMA 分支各自微调以及来源账版差均已回读；#198/#303 只核防御评价边界与普通质量，不取攻击或规避细节。
- **Books 与校验：** [Ch48 PPD、Ch23 NaViT 实际独立写后](../_sources/daily-20230714/BOOKS_PRE_REVIEW.md#两章实际写后通过)通过，只落实批准的两段；Ch79 SayPlan 已有具体覆盖，不写。定点核实际落盘、报告回链、重交差异及候选同序计数；`scripts/validate_research.py --report papers/2023/07/14/README.md` 通过结构与一致性校验，不代以上语义验收。
