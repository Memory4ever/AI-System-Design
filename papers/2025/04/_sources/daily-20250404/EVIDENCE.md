# 2025-04-04 Daily：作者证据与 Books 比差

只用本窗精确原件。首批四项的准入、证据及 Books 处置已由非作者复核，见[独立回执](./INDEPENDENT.md#首批四项正式证据及-books)；InfiniteICL 口径按回执同步。未写 Books，不签整日。

## ThinkPrune · 2504.01296v1（标准）

- [§3.2–3.3](https://arxiv.org/html/2504.01296v1#S3)：GRPO 在裁到预算后的输出上判原本的可验证奖励；若没有留下可抽取的完成答案则零奖。逐阶段继承 checkpoint，将训练最大长度从 4K 收到 3K、2K；AIME22/23 选 checkpoint 可容许相对 10% 的回落。没有给未终局输出增加新的过程真值。
- [§4.1–4.2、Table 1 与 Fig. 3](https://arxiv.org/html/2504.01296v1#S4)：Table 1 的四组数学集常规评价都允许 32,768 个生成 token（含答复），不是 2K 上线硬限。最终训练 cap 同为 2K，DeepScaleR-1.5B 的一次训练 vs 4K→3K→2K 为均分 61.7→63.2、平均完整输出 3429→3370；QwQ-32B 则 82.7→82.4、4824→4494，不能说逐轮都恢复质量。Fig. 3 才加运行时强制结束思考作对照；小模型 MATH-500 观察不传给 AIME 或难题。每题样本数按模型/数据为 16 或 64；额外阶段、每题 16 条训练 rollout、验证/选点以及完整答复仍付费。没有同训练总计算或线上尾时延/SLO 证明。
- **仅报告。** Ch33 的长度/阶段化 rollout 目标边界和 [Ch20 从请求级 Budget 到轨迹内 Feedback Control](../../../../../books/part-02-model/20-sampling.md#从请求级-budget-到轨迹内-feedback-control) 的上线硬预算职责保持不变。差额只是「对裁后未完成给零奖」的具体训练控制及模型反侧；不新增一般长度规则。

## Adaptive Rectification Sampling · 2504.01317v1（标准）

- [§3.2、Alg. 1](https://arxiv.org/html/2504.01317v1#S3)：按文本步骤分隔符停下，PRM 对当前前缀中最新步骤打分；低于门限则接入反思提示，受单步重思和总生成限额约束。历史包括原步骤和提示后的继续生成，不是回滚 KV 或把已生成错误步骤当未发生；分数也不是确证错误。PRM 可另用于 BoN 选择，不能把选中收益都归给触发。
- [§4.1–4.2 Tables 1–3、Fig. 4](https://arxiv.org/html/2504.01317v1#S4)：GSM8K/MATH500 上比较 SC 与 BoN 等；Llama3.2-3B-Instruct 的 MATH500 在 N=8，AR+BoN 52.6 低于 BoN 54.8；同模型该任务 Table 3 的单解平均 858.7 vs 478.7 token。原文也承认重思可把对步骤改错，门限/最大重试不能跨模型原样用。计 PRM（Llama3.1-8B 系）、分步调用、额外生成、重思失败、候选选择与最终验收；等候选数不等总费用，不报线上净收益。
- **仅报告。** 实际 [Ch80 的可执行诊断](../../../../../books/part-07-agent/80-reflection.md#reflection-应输出可执行诊断)已让核验定位下轮控制且不自证正确。差额是以文本边界、PRM 门限及有界续写作具体选择，未建立更可靠/省费的通用触发依据。

## InfiniteICL · 2504.01707v1（深入）

- [§4.2–4.4](https://arxiv.org/html/2504.01707v1#S4)：teacher 根据原文预造可能 query，并生成有 context 的回答；以同 continuation 在有原文 teacher 与无原文 student 下的 log 概率差筛选写入集合，再以 context-free student 向 context-conditioned teacher 蒸馏。差值是依赖上下文程度的代理，不能认证原文真值、未来某 query 的可读性或每条写入可撤销。逐段更新参数，不是扩展 attention window 或把原 KV/原文复制进权重。
- [§5–6、Tables 1–4](https://arxiv.org/html/2504.01707v1#S6)：Table 1 的一次转换中，NQ 原始 EM 为 45.2，完整上下文 53.6，无上下文 21.4。原始分数之比 `45.2/53.6 ≈ 84%`；论文的基线扣除恢复率 `(45.2−21.4)/(53.6−21.4) ≈ 0.74`，两者都是可核算的同一结果，不冲突；跨任务综合恢复率 1.03 不能替代此切片。本组选择消融以每任务 10% 数据，N=200 时 PPL 差筛选 72.27，比随机高 2.36 points；不是所有部署的最优阈值。Table 3 的低文本 PPL 与任务可靠性可分离：SeqKD 的文本 PPL 5.5 优于 FKL 22.7，Knowledge Update 却 35.5 对 83.5。Table 4 的 LongBench v2 逐段更新 Overall 44.7、Temp-LoRA 32.4、128K 截断上下文 30.0；128K 对照来自另一已发表配置且采用中段截断，不能说读全 2M，更不是等预算。如果只看综合 exact-match，还不能签旧事实逐轮留存、隔离、删除或来源可追溯。该组主要基座为 Llama-3-8B-Instruct，Fig. 3 长度外推只在已测任务；原文 Limitations 承认计算费用。预造问答、教师打分、每段更新、checkpoint 驻留/回滚、再验收都计。
- **已有覆盖：`AGENT-MEMORY` [Ch77 Experience Distillation](../../../../../books/part-07-agent/77-memory.md#experience-distillation先保留外部证据再选择是否固化进参数)。** 现文已明确 teacher 读累计经验、student 不读历史，参数固化改变 checkpoint 身份，不拥有来源真值或可逆删除；必须保原始证据、版本和回退。真实差额为「有/无上下文的路径差」选取文本知识与多轮受限反例，不够支持采纳普遍筛选门限或替换外部记忆。Ch22 只作容量边界参照，不起第二 owner。无书稿 PRE 写入请求。v1 独审，不用 abs 上下一日才可能公告的 v2 补证。

## OpenCodeReasoning · 2504.01943v1（标准）

- [§2.2–2.3](https://arxiv.org/html/2504.01943v1#S2)：蒸馏教师多轨迹，经格式和语法筛选形成训练数据；这里的「No Filtering」仅指不另加该次执行过滤，不是原始数据完全未筛。训练用的代码执行判据与部署提交程序的验收不是一回事。
- [§4.1 Table 3/Fig. 4](https://arxiv.org/html/2504.01943v1#S4.SS1)：同 Qwen2.5-14B-Instruct，CodeContests 子集全量 445,618／通过测试 151,251／全测试失败 151,251，LiveCodeBench 54.1／47.0／52.3，CodeContests 16.59／15.34／15.53。两小组只是样本数相同，失败组来自不同题难，未锁同题/同训练 token；全量优势还混有样本量。不能把错误解或跳过测试当训练/部署默认，亦不照录 Table 2 不同运行次数的榜单胜负。预算另计教师轨迹、执行测试、SFT token 和候选末验。
- **已有覆盖：`TRAIN-DATA` [Ch27 Quality filtering](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)。** 本章已说明过滤改变样本分布并可丢失真正需要的覆盖；此处新增的是一个给失败难题留下反事实价值的受控但不隔离数据配比的实例，不是更改过滤合同。未写章节。

## C2R · 2504.01337v1（深入）

- [§§3.2–3.4](https://arxiv.org/html/2504.01337v1#S3)：先对预训练模型按层统计同 token 共选，为每个 expert 构造最常共选的固定名单；运行时全局最高门分选首个 expert，再在其名单内选 `K−1`，原 token 仍执行 `K` 个。换路由后 SFT；合置 expert、按目的设备去重及本地展开是执行端另一步，不能反推无需改模型、少算 `K` 或免 combine。
- [§§4.1–4.5、Tables 1–3](https://arxiv.org/html/2504.01337v1#S4)：同底座原 top-k、随机固定名单及表中画像名单在 LLaMA-MoE GPQA 为 24.37／24.15／24.11。WikiText 64×2,048 上 Qwen-MoE EP=4 的 `61.9% × 40.2% ≈ 24.9%` 是 profiler 中 A2A 占比乘冗余率的可省时间估计；EP=5、6 的 29.3%、25.4% 同属投影。不是优化后 dispatcher、整服务或等质量吞吐的实测。[§6](https://arxiv.org/html/2504.01337v1#S6) 留下真实架构的零重复实现问题，画像、SFT、热点/容量、打包、展开和 combine 仍计费。
- **仅报告。** 实际 [Ch21](../../../../../books/part-02-model/21-moe.md#改写通信图需要显式模型身份) 区分模型路由、布局和模型身份；[Ch36](../../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) 区分单 expert 均衡和多个目的节点。此项特有的固定硬名单没有以质量可比的实际运行对照证明相对仅放置／去重的净收益，不称作已有完整覆盖。若重开只补真实 dispatcher 时间、全部费用及匹配质量的原路由控制。

## Slow-Fast · 2504.01328v1（深入）

- [§§3.1–3.3／附录 B](https://arxiv.org/html/2504.01328v1#S3)：图像 encoder、投影及 `2×2` 空间池化后才有 slow bank。fast 再做时间采样或池化，与文本同入 self-attention；hybrid 层复用文本位置的 self-attention query，另投影 slow K/V 作 dense cross-attention，门控其读出。门控在读取之后，不先筛帧；固定 query 数时仅该注意力项随 slow token 线性增长；不是原像素回读或流式因果路径。
- [§§4.2–4.4 Tables 3、6、8](https://arxiv.org/html/2504.01328v1#S4)：消融第二阶段约 665k 图文指令、1.4M 视频指令；Table 3 的 16 帧 self-only、64→16 池化 self-only、64 cross-only、64/16 直接采样双路、池化双路均分 54.0、56.1、49.5、58.3、60.7。直接采样的 MLVU 62.5 低于池化 self-only 64.5；Table 6 文本／全／视觉 query 均分 58.3／57.1／56.6，只比较同表。Table 8 等 1,296 主干视觉 token 的 19.64／19.80／19.88 TFLOPs 对应 self-only 16、双路 64/16、96/16，只算首个 LLM forward、不含视觉 encoder。Fig. 3 的 192 帧外推遗漏片尾，未证无损、显存峰值或完整服务净收益。
- **拟整合、未落盘。** [Ch23 现文](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#cross-attention-fusion) 已有保完整 bank、跨层分读与改写以及过强压缩的反侧；只补同层压缩总览与逐帧 bank 的读口、query 身份和费用边界。见 [单段 PRE 及两肩](./BOOKS_HANDOFF.md)，须独立 PRE 与共享协调后方可写；实稿另做 POST。

## Multi-SWE-bench / Multi-SWE-RL（04-03 开放，标准）

- [Seed 公告](https://seed.bytedance.com/en/public_papers/multi-swe-bench-a-multilingual-benchmark-for-issue-resolving)和[官仓 News](https://github.com/multi-swe-bench/multi-swe-bench#news)明确开放同一家族内评测与 RL 两种资产。声明为七种非 Python 语言、1,632 个评测和 4,723 个训练实例，数字为发布方口径。至少在[两个固定快照的 `fmtlib/fmt` 切片](./SOURCES.md#multi-swe-bench-发布线索)，41/11 条各有 base SHA 和基线／加测试／加修复三份测试结果，`f2p_tests` 全空、`p2p_tests` 分别 21/41 和 3/11 非空。同 repo PR 编号无重叠，仅为该切片诊断；不把字段存在等同每题可复跑、每题都有显式 F2P 或全库去污染。
- **仅报告。** 增量是可以按多生态、原项目版本与测试行为审核的两份资产，不是新 agent 策略或可跨环境使用的分数。实见 [Ch66 Runtime Identity](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity) 已要求冻结执行身份和保留故障分母；本次没有可另立章节的机制。欲比较评分须再按语言、基线、依赖／测试工具链、超时和可跑比例对齐，建环境、执行和维护计费。没有运行样例、没有采后出论文排行，不授运行或泛化保证。

## STAR-1 · 2504.01903v1（安全反侧深入）

- [§§2–4、Tables 1–3](https://arxiv.org/html/2504.01903v1#S4)：作者对同见于 STAR-1 的答案保留或移除安全推理文本，再对比微调。Table 3 的 R1-Distill-Qwen-7B 四安全基准均分为原基座 45.4、含推理 93.3、去推理 79.2；普通 Qwen-7B-inst 则为 80.7、93.8、97.5。去除推理同时减少目标 token，不从等训练设置推等 token 或把变化单归给推理本身。Table 2 的同 1K 规模、不同筛选组也不视为固定内容。
- [§4.3 Fig. 4、附录 E 的计分定义](https://arxiv.org/html/2504.01903v1#S4.SS3)：在两种推理模型加入经过筛选的良性样本，XSTest 平均非误拒 68.9%→78.1%，同段报告安全均分 94.0%→90.3%；两指标不是同一分母，XSTest 部分拒答按半分、用 GPT-4o 判。不能把对正常请求更愿意作答当净安全或实际危害变化。另计教师生成／筛选、SFT、两侧判分和能力回归，未复现或采用有害样本。
- **仅报告。** [Ch66 安全评测](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#security-evaluation-要冻结攻击能力与检测器适用域) 已分履行、拒答、潜在危害及正常用途损失，也要求冻结 judge 可见域。这里增加的是特定底座及小规模 SFT 的正反对照，不推出部署政策、统一数据配方或无能力损失。
