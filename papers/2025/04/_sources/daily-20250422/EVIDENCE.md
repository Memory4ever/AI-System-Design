# 2025-04-22 Daily：作者证据

精确版本支持以下局部判断，未复现实验。UQ、RLVR 的分项独立意见见[回执](INDEPENDENT.md#黑盒不确定性与-rlvr-覆盖)；不转授其他批次。此文件不作复核回执，Books 意见不等已完成写入。

## DIDS v1

[§4、§5.1–5.5、Tables 1–3、Limitations](https://arxiv.org/html/2504.13227v1#S4)：用小代理梯度与随机投影重分域，依目标任务输出分布的一步 KL 局部近似（对角 Fisher）估域影响，再与各域学习曲线的边际收益一起调采样率。Fisher 估的是局部输出变化，不是该域全程训练的因果增益；代理、任务验证小样本和对角近似均限制可转移性。Llama-3.1-8B、Tulu-3、九任务中 100k 多任务平均 62.3、最佳对照 Doge 60.2；同表 full-data 配置不是等样本对照。四任务消融分别替换分域、度量或学习曲线，别把各列差相加；Table 3 另报 H800／1B token 的核算例，DGA 103.2 对 DIDS 105.2 GPU-hours（含聚类等），不可把 100k 配置直接说成相同总预算或训练省时。只作该配比实现及其局部代价的报告，待独立确认与 Ch27 既有配比/代理路径的比差。

## NNTile v1

[§2–4、Figs.1–2](https://arxiv.org/html/2504.13236v1#S2)：StarPU 按 tile DAG 依赖和数据驻留调任务，尽量让接下来还会用的 tile 留显存；CPU RAM 能承接数据，作者实跑中 CPU 核可仍空闲，不把异构可调度性误读成 CPU 同时做了大模型训练。单节点 NNTile 1.0.0，在 TF32 自定义 GPT2 的 4 层/四 A100 测 25.5B 对 FSDP 6.7B 的可运行容量，8 层/八 A100 测 49.9B 对 10.6B；8 层性能反退，且对小 GPT2 的并行 reduction 与贪心排程出现相反效果。容量不是同模型吞吐比，不把普通 FSDP 对照推广到任意 offload 配置，也不从单节点外推跨节点。仅报告原型容量和搬运/排程代价，不凭运行形状批准书稿新的通用替代。

## UQ 长度偏差反证 v1

[§2.3–2.4、§3.1–3.3、Figs.1–4、Appendix C/E/F](https://arxiv.org/html/2504.13677v1#S3)：固定四个 QA 数据集、四个生成模型及其回答和不确定性读数，只换七种 correctness function，六种不确定性方法的 AUROC 及其排序可变。人审是 Qwen2.5-7B-Instruct 贪心生成的三个 QA 数据集共 450 条、每条四人标，不含 SQuAD；Fig.4 只显示标注一致子集。ROUGE-L F1 在人判相同的组内仍偏短，负序列概率也受长度影响，共同因素会让按代理标签估出的 AUROC 抬高或压低。纯 token／字符长度基线在部分词面或嵌入评分下有竞争力，在所测模型判分下落后；不认证同模型自评、任意提示或开放任务。双侧差额独立认可，已按[逐字 PRE](INDEPENDENT.md#ch66-单段逐字-pre)落盘；[实稿独立 POST 通过](INDEPENDENT.md#ch66-单段实际写后复核)。

### UQ 作者写后回读

[Ch66 实稿 L7753](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L7753)，SHA-256 `785547f2c3753c9555e772f127581cae7b9d9615a43f0d60e1872010d5a5e69f`，Git blob `56836c34125181344ba9d483601b8cd905b4428e`。完整顺读原 judge 偏差段、按批准稿逐字写入的双侧 AUROC 段和原 Online-only 段；只增加批准的一段及唯一 `SF-2025-ARXIV-2504-13677` marker，未改两侧或上线判据。内存删去本差分含分隔空行，精确还原写前 SHA-256 `bd5b47db84f14fc52d83fe5c032dddca27ec4d90cfaef35b0c7d3c68bbe94b3b`；工作树 whitespace 检查无输出，索引未变。签收时的 [BOOKS_HANDOFF](BOOKS_HANDOFF.md) 保留原摘要。这是作者回读；另见[独立 POST 通过与写位释放](INDEPENDENT.md#ch66-单段实际写后复核)。该回执不涵盖其他候选、来源或本日终验。

## PODS v1

[§3、Theorem 1、§4/Fig.1](https://arxiv.org/html/2504.13818v1#S3)：先评完更大的 rollout pool，再把最大化奖励方差的固定数量子集用于 GRPO 更新；解在排序奖值的两端组合里，不等于保留最高 reward，也不等于省掉生成、验证或通信的全部成本。Qwen2.5-3B-Instruct LoRA/r64、GSM8K、A6000、最长序列 1024，8 seeds；对照生成/更新 16/16、本法 32/16，图横轴训练时间，结果支持该条件下效率变化，不是相同生成 token、每步 wall time 或纯 selector 因果。未给 32/16 的同池随机对照，故不能唯一归因给最大方差而排除大池；奖励同质时方差信号也不能凭采样程序捏造。Ch33 的 rollout 人口与更新预算可承接，先保该局部实现和反侧为报告，无实际 Books 改动。

## RLVR pass@k 反证 v1

[§2.2、§3.1–3.3/Figs.2–5、§4.1 与 Fig.10](https://arxiv.org/html/2504.13837v1#S3)：研究的是有限 `k` 的至少一次 verifier 命中，不是能在线择正确项或估算无限支持。主要采样协议 `T=0.6`、top-p=0.95、最大 16,384 tokens；数学/代码/视觉的模型起点、prompt 与验证各自读。§3.2 的 LiveCodeBench v5 使用该 benchmark 的默认模板，起点是 Qwen2.5-7B-Instruct-1M、后为 CodeR1-Zero-Qwen2.5-7B，而非未指令微调的基座：`pass@1` 23.8% 对 28.1%，`pass@128` 约 50% 对 42.8%。不据尝试次数等同成本或换算生产质量。少量 GSM8K、AIME24 与视觉人工过程核对不保证任意任务 verifier 和 CoT 可靠。[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-passk-到-passk能力覆盖与重复可靠性不是同一问题) 已区分有限采样覆盖与部署选择，并要求考虑同题跨预算相关性做交叉判断。原文有限采样点不等于通过同时置信程序，不证无限支持变小或普遍能力变化。独立确认已有覆盖，不改 Books。

## Anthropic Values in the Wild：同期预印

[04-21 公告](https://www.anthropic.com/research/values-wild) 与历史目录把行为测量定在当窗。[公告同 URL 最早可恢复的 PDF 原件](https://web.archive.org/web/20250421162648id_/https://assets.anthropic.com/m/18d20cca3cde3503/original/Values-in-the-Wild-Paper.pdf) 抓档为 04-21 16:26:48Z（已跨北京午夜 26m48s，抓取不是发布），实得 6,236,229 B、SHA-256 `672334dc0fafe74ac065f174a5cf3e8a7a747b845980d11467b49fe241e82edc`，首页和后页均为 `Preprint. Under review.`。当前同 URL 是 6,588,341 B、SHA-256 `fff66927cb7c241673485df9d25be5b5931ecaf7158d09cee85992398aa5e875`、COLM 版。以下读数来自早档，后版不回填。

实读早档 §§2.1–2.4、3.1–3.3、5.1、App. A.4。2025-02-18 至 02-25 的匿名聚合 Free/Pro 随机样本约 700k，其中 91.0% 属 Claude 3.5 Sonnet；模型分类后保留 308,210 条主观对话。Claude 对助手输出提取显式和隐式的规范判断，对用户只提取显式表述；嵌入聚类得到四层分类，3,307 种助手标签。二者的频率不能直接解释为人机心理差异。App. A.4 p.23 在同一批 90 条对话上分报两种标准：是否纳入的二分类（四档中第 3/4 档纳入）为 97.8% ± 3.6%，四级主观程度的精确档位为 94.4% ± 5.0%。另外抽取的 80 条对话用于复核特征提取；全项编码由六名独立标注者分摊，未做标注者间一致性检验，任务分类在本研究也未重验。稀有特征不保留，保留率与人审规模不认证隐私，无法推估罕见事件、因果、内部价值或部署安全保证。全量调用、聚类与人工复核的真实成本未量化。仅报告：这是自然部署样本上的局部工作流，[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) L2884 和 L6009 已分别要求实际部署样本／压力测试分开、抽核与尾部保证分开；不复述这套样本的专用分类树。

## Cost-of-Pass v1

[#83，精确 v1 §§2.2–2.4、3.1、3.5、Table 2 与 App. A](https://arxiv.org/html/2504.13359v1#S2)：对固定一道题、独立同分布尝试、能识别正确且成功率非零，单次期望价格除成功概率，给出首次命中的期望调用费；取每题最佳策略后再跨题平均是离线 oracle 下界，不是从题目可观察特征出发训练的路由器。人工参照按每题工时、薪酬与近乎总能做对估计，不是实际招人实测。Table 2 的 self-refine 相对原模型组合前沿在 GPQA Diamond 有 24.9% 改善，3/4 票在六数据集均无前沿收益；不等于某模型准确率不升。计入作者采用的 API token 价格，不代入今日价格、在线排队、可靠验证器、硬时限或尾部成本。仅报告：Ch66 L4059、L5379 已分开独立覆盖及成功分母，Ch70 计成本；本次只保这个历史 oracle 实例，不用它承诺可交付成本。

## ThoughtTerminator v1

[#88，精确 v1 §§2.1–2.2、4、5.1–5.2、Fig. 6–7、Tables 2–3](https://arxiv.org/html/2504.13367v1#S4)：以难度估计安排 token deadline，周期性将剩余额度提示写进生成流，到限用特定格式约束输出；不是在任意开放写作中能自动识别答案正确。作者有固定 deadline、预测预算和无中途提示的截断对照；§5.2 的 R1-1.5B 在 GPQA／ZebraLogic 的 pass@10 与无提示截断接近，受限算术任务有所改善。Table 2 中 QwQ-32B 的 aggregate accuracy 从 0.94 降到 0.80，R1-8B 从 0.92 降到 0.80，不能抹掉质量反侧。困难估计器训练/调用、提醒插入及额外解码都收费，图按 tokens 不能签墙钟加速。仅报告：[Ch56](../../../../../books/part-05-inference-system/56-inference-scheduling.md) L709–736 已分开 stop/extract、终答保留和预算控制；保提醒干预的局部对照，不加一套调度规则。

## SURE v1

[#146，精确 v1 §§2.1–2.3、3.2–3.3/Tables 1–3、4.1–4.3 与 Limitations](https://arxiv.org/html/2504.13465v1#S2)：缺模态不只需填 latent，还要把补全误差的估计送到最终预测；冻结大部分预训练融合骨干，训练重建模块与分类头，相关性目标估计误差排序，无须先指定高斯似然，但不认证概率校准、保覆盖或任意缺失机制。UTD-MHAD 的 SURE 输出不确定性与误差相关性随单一可用模态从 0.226（视频）到 0.530（加速度），完整输入为 0.568；Table 3 为原任务三次平均，不能拿强输入的准确率给弱输入的不确定性背书。补全与误差传播有额外训练/推理开销，未核线上墙钟。仅报告：证据限识别/分类小任务，尚未改变基础模型多模态主干或 serving 选择，不因相关性提升写通用概率保证。

## 具名关闭：领域持续预训练与蒸馏综述

[#217](https://arxiv.org/html/2504.13603v1#S4) 实读 §§3.1–3.4、4.1/Tables 2–3、6。Bllawa 与母模型在司法题 A/B 下降，但叠加了领域预训练与指令阶段，不能归因单一训练步骤；另一母模型上 Blawstral A/B 则上升。Llawa 的固定设置偏好后训练也退，缺配方搜索且作者明示疑似语料污染，保留为领域评测代表排除，不支持主线 DACP 通用反证。另实读 [#326](https://arxiv.org/html/2504.13825v1) 题摘和 §§XIV–XV：按 logits、特征等汇编既有蒸馏工作，未见新机制或足以翻转既有判断的共同条件对照，不另建作者候选。

## 具名重要修订：原榜 #400、#441、#545

- **ICL 指令遵循 [v2](https://arxiv.org/html/2405.19874v2) → [v3](https://arxiv.org/html/2405.19874v3#S2.SS4)，#400。** 真实新增 §2.4/Table 3 和 Appendix B/Tables 7–8，不重审老版结果。两 turn 的 demo 第二轮由 GPT-4o 合成，主实验测试 Mistral-7B-v0.2／Llama-3.1-8B；Llama 对照原单轮 Urial 的二轮 5.31，加入三条双轮 SkillMix 为 6.43，加分隔提示为 6.71。增加为六条不再单调变好，部分一轮分数会下降。App. B 的 Mistral-Instruct 则空 prompt 平均 7.55、Urial 7.21，三跑标准差见 Table 7。样例、分隔、prompt 长度与任务/评委不能拆为单因果；只报告 base 与 instruct 的适用条件，不以二轮得分宣称 ICL 能全面替代 IFT。长 prompt、样例合成/选择和前缀缓存命中变化另计。
- **ShadowKV [v1](https://arxiv.org/html/2410.21465v1) → [v2](https://arxiv.org/html/2410.21465v2#S7.SS1)，#441。** 旧版重点为 prefilling 的低秩 pre-RoPE K 与 offload V；v2 §7.1 把新生成 token 的 K 也投影到 prefill 已得到的基，长输出的驻留不再一律使用未压缩 key。RULER 128K Table 5 的 Llama-3-8B-1M Full/ShadowKV/ShadowKV+ 聚合 86.68/86.88/86.23，个别子项方向不同；§7.6 的微阶段时间不能当这个扩展的端到端独立消融。该基随输入估计，输出分布与秩失配是边界；不宣称无损或同 SLO，保重构、搬运、选择与质量开销。[Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) L903–905 已讲 pre-RoPE 低秩、提案/重建分离及失配回退。仅报告 v2 对新 K 的局部延伸，待非作者判断是否有窄差额。
- **SkyReels-V2 captioner [v1](https://arxiv.org/html/2504.13074v1) → [v2](https://arxiv.org/html/2504.13074v2#S3.SS2.SSS2)，#545。** 01:59:56Z 的 Monday 已有此 replacement；[官方版本史](https://arxiv.org/abs/2504.13074) 给 v2 提交 04-18 09:46:32Z，v3 直到 04-21 10:34:50Z 才提交、邻后 Tuesday 原榜再次出现。不能以 v3 最新 HTML 读 Monday 早档。本次 v2 把结构化 caption 注释的数据生成模型从 Qwen2.5-VL-32B 改记为 Qwen2.5-VL-72B-Instruct；实际微调成专用 captioner 的学生仍是 Qwen2.5-VL-7B-Instruct。约 2M 样本从 10M 取平衡子集，Table 3 仍是 1,000 样本人工字段对照；这个差分纠正数据来源身份，不证明做了 32B/72B 的匹配消融、重训、长视频或吞吐改善。仅报告，不重排旧家族，未改 Books。

## 具名修订关闭：Mirage 与 MCP 评价

- **Mirage #517：** [v1](https://arxiv.org/html/2504.10020v1) 与 [v2](https://arxiv.org/html/2504.10020v2) 去导航后，实际题摘、73 个正文段和 18 个表格文字逐项相同；只看到 HTML 版本链接变化，未见改动原评价判断的文字或表数据，本窗不计新家族或重要修订。没有宣称所有图像二进制逐字节相同。
- **MCP 评价 #523：** [v2 §6](https://arxiv.org/html/2504.11094v2#S6) 有新增案例及数据、输出附录，与 [v1](https://arxiv.org/html/2504.11094v1) 比对八张表文字未变。案例显示服务器摘要可能提供正确结论也可能丢失原证据，只支持按服务器/返回表示区分，不是固定相同 retriever 与输出的协议消融。未改变原量化对照或提出新的可靠性机制，记补例关闭，不从附录整理操作流程。

## 第三批新材料

- **CoT-RAG [v1 §§3.1–3.3、5.2、Fig.5、§8](https://arxiv.org/html/2504.13534v1#S3)，#176。** 先以决策树节点生成实体子问题和案例，用户长描述进入后再在该结构内抽出局部描述给各子问题，最后由同一 LLM 读伪程序，不是解释器执行。ERNIE-Speed-128K Table 1 九任务 CoT 77.3、整套 89.1；GPT-4o mini 的另一项消融去节点分解下降最大，去示例、去专家检查也下降，不能把整套差额唯一归给伪程序或向量检索。知识树准备、专家验证和阶段模型调用付费，专有模型/题域限制外推。仅报告此分解组合，不新增通用 RAG 执行契约。
- **RAG Without the Lag [v1 §§4.2.1–2、5、6.1.1/Fig.7、7](https://arxiv.org/html/2504.13587v1#S4.SS2)，#207。** 预建有限参数网格下数百索引，并保存中间状态用于交互式局部重跑。首次索引可能超过一小时，网格内作者举例从分钟/小时降到亚秒，网格外/语料变更不能继承。12 位从业者在同一 220 PDF 练习上的修改中，平均每人 71.3% 的参数改动会在传统流程触发重新索引；不是生产请求、随机对照或总成本节省。Ch76 的索引版本和结果溯源已有承载，保留开发期成本转移实例，仅报告。
- **UDP [v1 §§3.3、4.2、5/Tables 2–4](https://arxiv.org/html/2504.13643v1#S4.SS2)，#237。** 模拟策略把从历史对话估计的用户状态与预测回复分开；测试用户和裁判主要由 LLM 扮演，三人另评生成的回复，不是实际用户结果。在 ESConv 对 TRIP，表2 的 SR 0.808→0.832，但平均轮数 6.835→7.585；表3 的建议维度比较也是反侧。训练数据、模拟调用与额外轮数均收费，不能推定真实人格、临床获益或现实说服效果。仅报告状态估计对离线规划形状的影响，不采用为识别或操控真实用户的流程。

## 具名修订第二批

- **Comparative Trap [v3](https://arxiv.org/html/2406.12319v3) → [v4 §5.3/Tables 6–7](https://arxiv.org/html/2406.12319v4#S5.SS3)，#405。** v4 新增 RewardBench-Chat 358 对和自生规则对照。GPT-4o-mini 在新增 Chat 人群的 pointwise 91.90、pairwise 96.09；该 pointwise 对分数字 token 概率加权，并不是更换判定问题后还能保证同一排名。LLMBar 特设对照中，Table 6 的 pairwise 36.05、PRePair 54.23、PRePair+SGM 58.31，不能将不同人口合成一个平均或宣称 pairwise 必坏。逐份解释、规则生成和比较需额外调用；仅报告对既有 Ch66 评委协议边界的局部验证，不写 Books。
- **Judging Bias [v1](https://arxiv.org/html/2504.09946v1) → [v2 §§4.1–4.2/Tables 10–13](https://arxiv.org/html/2504.09946v2#S4)，#515。** 新增有针对性的 system prompt、自省、ICL 的干预对照。Table 10 从加扰基线算百分点变化：Truthy-DPO ICL 平均 +27 pp；化学组模型平均 +4 pp，其中 GPT-4o -13 pp。该化学组自省 +8 pp、system prompt -2 pp，不能继承为通用策略、不等于恢复到未扰真值。有限样本/注入条件、上下文与额外推理成本均在报告边界内。仅报告：Ch66 已要求换任务和评委做分层复验，不发布去偏配方。
- **A-MEM [v4](https://arxiv.org/html/2502.12110v4) → [v5](https://arxiv.org/html/2502.12110v5)，#478，关闭。** 去导航的 61 个段落、12 个二级标题、22 个三级标题、27 个图注及 30 张表的规范化文本均相同。未见新的 memory 机制或可改变结果的文本差分，不宣称附件或二进制逐字节相同。
