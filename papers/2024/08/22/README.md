# Daily Research — 2024-08-22

**规范：** V3
**窗口：** 2024-08-21 ～ 2024-08-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:12:33+08:00

## 1. 结论

最重要的结果是：**大 batch 不一定让投机解码更慢**。短前缀容易撞上验证计算瓶颈；长前缀反复读取 target KV 的成本足够大时，一次验证多个位置可以摊薄这部分读取。MagicDec 把上限设在 draft 的 KV 上，没裁掉 target 验证使用的历史。这个反转依赖长度、模型和硬件；不是线上开关阈值。

同窗出现几条不能混为一谈的稀疏路径：HMoE 训练不等宽 experts，AdapMoE 改变推理时选择的 expert 数及缓存摆放；LLM-Barber 重选掩码而不更新存活权重，SDS 则增加校准优化来重新分配权重，Minitron 交付的是宽度真正改变的 dense checkpoint。它们改变的是不同环节，参数或掩码稀疏不能直接当作净延迟。

报告保留 21 个独立材料家族，其中 3 项为直接公告的旧稿实质修订，均已完成相应层级的证据审阅。Books 写入 Ch48 一项，Ch21 已覆盖一项；其余不据局部证据改变书稿。原榜恢复仍有边界，不宣称完整覆盖；独立复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 入口与[官方 RSS](https://openai.com/news/rss.xml)目标日相邻记录；8/20 GPT-4o fine-tuning，下一条相关记录到 8/26 | 已检查 | 未见窗内合格材料 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[解释性研究目录](https://www.anthropic.com/research/team/interpretability)及 8/19–23 的官方域定点检索；名称含 August 的 Circuits Updates 公告不在 8/21 | 已检查 | 未见窗内合格材料；目录不是完整历史快照 |
| SRC-GOOGLE-AI | [Google Research 8 月博客](https://research.google/blog/2024/08/)当日两项，逐项对作者稿／项目页；[DeepMind Research](https://deepmind.google/research/)目录及 8/19–23 官方域定点检查 | 已检查 | 仅收当天的 VT 技术说明；Speculative RAG 为早稿解读，不作当窗候选；DeepMind 未恢复为完整历史快照 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)8 月相邻区段、[Research](https://ai.meta.com/research/)及官方 AI 新闻日期切片定点检查 | 已检查 | 未见窗内合格材料；不是全部 FAIR 论文列表回放 |
| SRC-QWEN | [官方博客 feed](https://qwenlm.github.io/blog/index.xml)的日期相邻项，换算 BJT 为 Qwen2-Audio 8/09、Qwen2-VL 8/29 | 已检查 | 未见窗内发布 |
| SRC-DEEPSEEK | [官方技术更新](https://api-docs.deepseek.com/updates/)8/02 到 9/05 的相邻记录与[官方 GitHub](https://github.com/deepseek-ai)具名核验 | 已检查 | 可回溯入口未见该日合格机制事件 |
| SRC-MOONSHOT | [Kimi 平台更新](https://platform.kimi.com/blog/posts/changelog)7/31 至 8/28 的相邻项，与[官方 GitHub](https://github.com/MoonshotAI)日期线索交叉 | 已检查 | 公开可见切片未见窗内合格事件 |
| SRC-TENCENT-HUNYUAN | 用户暂缓源；不访问、不采用且不经替代来源补查 | 受阻 | 授权范围主动隔离，不作零命中 |
| SRC-ZAI | [官方目录](https://www.zhipuai.cn/zh/research)的 GLM/视觉模型切片、[官方组织](https://github.com/zai-org)及定点核对 GLM-4-Plus/CogVideoX | 已检查 | 可定位官方材料未证实目标日新增技术机制；现站不能充作历史完整快照 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)及 2024 年官方 `get_article_list_v2` 英文论文分页 `0→20→40→末页`，博客 `0→20→末页`，按 BJT 本日过滤；中文回包可见性见原始记录 | 受阻 | 英文论文仅可见 47/52，博客及中文页也不完整；未见可证的本日条目，不按空回包判零 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[文心 2024 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年8月)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)日期线索 | 已检查 | 现站/版本史可见切片未见窗内合格事件 |
| SRC-XIAOMI-MIMO | [官方研究项目](https://github.com/XiaomiMiMo/MiMo)为 2025 年后出现的独立项目 | 不适用 | 不反推小米其他部门 2024 年活动 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog)技术博客、[Agent 技术索引](https://agent.minimax.io/docs/techblog)与 2024-08-21 附近官方域检索 | 受阻 | 未取得当期技术目录正文，现站未证实具名的本日机制发布 |
| SRC-ARXIV | [官方 cs.LG 三段原榜](https://web.archive.org/web/20240821072401id_/https://www.arxiv.org/list/cs.LG/new)72/48/84 与 [CS recent](https://web.archive.org/web/20240821072542id_/https://www.arxiv.org/list/cs/recent)首屏 25/455；两组 [DataCite](https://api.datacite.org/dois) 12 分类有界主题请求 23/15 原始命中、各一页至末、合并 35 个 DOI，按精确 v1 与公告日程重建必要日期。见[发现与筛选记录](../_sources/daily-20240822/DISCOVERY.md) | 受阻 | 非 LG 分类的完整原榜及实质修订无法由 v1 登记替代；详见 §5 |
| 表外：[Microsoft Phi-3.5](https://github.com/microsoft/Phi-3CookBook) | 具名公开工件触发：逐一核 model repo 8/16–21 的提交、社区记录与官方公告；初始权重上传与公开发布不可互换 | 受阻 | 可确认窗内曾可见及定点修订，不能限定首次公开时段，见 §5 |
| 表外：[NVIDIA Research 与 Minitron 工件](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach) | 具名技术稿与工件触发；核 8/21 厂商稿、同期链接、首个权重/config 版本与社区 PR 创建；不借 10 月更新回填测试 | 已检查 | 只取本窗的报告与 base 工件；后续 arXiv 与 Blog 非新家族 |

未见窗口内相关会议新批次、评测轮次或必需的 runtime/协议版本触发；未扫描周源。表外补检只处理具名机制线索。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MagicDec](https://arxiv.org/html/2408.11049v1) | 2024-08-21 | 长前缀 KV 读取使高 batch 的 spec-decode 回本趋势反转；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 成本段](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [AdapMoE](https://arxiv.org/html/2408.10284v1) | 2024-08-21 | 从固定 top-k、均分缓存，转为敏感度 gating 与逐层驻留共同减少 offload miss；2 + 2 + 2 = 6 | 标准完成 | 仅报告：校准与案例局限于原 MoE 配置；不改写现有 offload 边界 |
| [HMoE](https://arxiv.org/html/2408.10681v1) | 2024-08-21 | 专家宽度不等后，平衡命中数仍未约束计算；训练目标需计入被选宽度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md)，异宽与动态负载、active 与 total 分账 |
| [LLM-Barber](https://arxiv.org/html/2408.10631v1) | 2024-08-21 | 选完成初剪后的 block 误差重新评价 mask，而不是用原 dense importance 一剪到底；2 + 1 + 2 = 5 | 标准完成 | 仅报告：是同稀疏度后的质量证据，不是低比特执行结论 |
| [Sparse-Dense-Sparse](https://arxiv.org/html/2408.10473v1) | 2024-08-21 | 初剪后让被剪连接参与带稀疏约束的重构再剪，测试额外优化预算能否换质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部校准收益，不作执行或普适权重恢复保证 |
| [Pluto and Charon](https://arxiv.org/html/2408.10746v1) | 2024-08-21 | 把 adapter 移出 backbone 的反传路径，用不变 activation 跨 epoch 复用并改变并行方式；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立可缓存在特定端侧小任务可行，现有 PEFT 主线不换配方 |
| [Otter](https://arxiv.org/html/2408.10764v1) | 2024-08-21 | 以只读原状态的增广分路产生额外任务信号，降低第二模型的额外开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留 base path 不等于介入后同分布或更安全 |
| [Task-level DRO for Dense Retrieval](https://arxiv.org/html/2408.10613v1) | 2024-08-21 | 以 proxy 学习数据域权重，再把它转换成取样或数据集选择，宽窄域可能反向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 retriever 训练证据，未证明 RAG 输出、索引或服务收益 |
| [Strategist](https://arxiv.org/html/2408.10635v1) | 2024-08-21 | 在有廉价可回放模拟器的纸牌游戏中，复用可评分策略而非每步重新问模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：自对弈样本、对手与预算有界，不外推真实 Agent |
| [IDEA / RULEARN](https://arxiv.org/html/2408.10455v1) | 2024-08-21 | 把给定规则推导与从交互发现规则分开，并按有限试验观察重复探测；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成题干、模型与预算限定的评价差异 |
| [SSL-TTS](https://arxiv.org/html/2408.10771v1) | 2024-08-21 | 转录监督只放在源讲话者的 text-to-SSL 路，目标声线由单独录音表示提供；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测英语、可用参考、时长和可懂度之间的取舍 |
| [SEAL](https://arxiv.org/html/2408.10270v1) | 2024-08-21 | 偏好分数增益、标签分歧和扰动后迁移是三种不同的 reward 审计量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：未隔离因果，不把 LM-labeler 升格为人类偏好 |
| [Federated Learning of Large ASR Models](https://arxiv.org/html/2408.10443v1) | 2024-08-21 | 低位下载、冻结变量与纠正数据轮内加权作用于不同预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小批真实手机的特定 Conformer 证据，不证明 FL 隐私或 LLM 等价 |
| [Learning Randomized Algorithms with Transformers](https://arxiv.org/html/2408.10818v1) | 2024-08-21 | 随机输入不等于学会随机算法；受限容量与尾部训练目标共同改变随机性价值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定理论假设和几项合成任务 |
| [RP1M](https://arxiv.org/html/2408.11048v1) | 2024-08-21 | 用身体约束及动作目标生成稠密反馈，替代逐轨迹人工指法标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单任务族模拟器；不作真实硬件或通用 VLA 依据 |
| [FLAME](https://arxiv.org/html/2408.11051v1) | 2024-08-21 | 在语言决策条件中调控导航历史的可见性，位置比盲读所有观察更重要；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限图路径和定向消融，不授物理导航能力 |
| [Google Voice Transfer](https://research.google/blog/restoring-speaker-voices-with-zero-shot-cross-lingual-voice-transfer-for-tts/) | 2024-08-21 | 把声线参考与文字/语言条件分开注入，使跨语参考可复用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：当日博文本身仅支持架构和示例，不提前使用 9 月论文数据 |
| [LLM Pruning and Distillation in Practice: The Minitron Approach](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach) | 2024-08-21 | Mistral 12B→8B 的报告和 base 工件；在不能复用原数据时，把 teacher 的蒸馏域适配与剪枝起点分开；2 + 2 + 2 = 6，工件交付例外 | 深入完成 | 仅报告：可辨认的工件与有限迭代对照，不授任意 pruning/KD 配方、兼容或性能 |
| [Adaptive Coreset Selection v3](https://arxiv.org/html/2306.07215v3) | 2024-08-21 | 重要修订：新增受控标签噪声、去 KD 与训练计时拆分，不重复评分 | 深入完成 | 仅报告：小视觉模型上的选择与量化训练边界，不外推 LLM |
| [Elephants Never Forget v2](https://arxiv.org/html/2404.06209v2) | 2024-08-21 | 重要修订：开放权重模型对照重新检验表格熟悉度/格式是否混淆 few-shot，不重复评分 | 深入完成 | 仅报告：审计边界，不替代污染证明或普遍能力结论 |
| [InstructRAG v2](https://arxiv.org/html/2406.13629v2) | 2024-08-21 | 重要修订：增加跨任务、噪声与评定方式对照，而非首提 rationale 机制；不重复评分 | 深入完成 | 仅报告：有限迁移和 evaluator 反差，不授泛化可靠性 |

## 4. 证据与知识整合

### [MagicDec](https://arxiv.org/html/2408.11049v1)

§3、Fig. 2–4 分开每步 target 时间、draft 的相对开销、并行验证相对开销和预期推进量。短前缀且 batch 增大时，验证更容易转为 compute-limited；长前缀时，普通 target 每个串行步都要读增长的 KV，GQA 下仍可能读带宽占优。§4 让 draft 仅保存初始 attention sinks 与近期滑窗，可同模型或另用 GQA draft；verify 不被裁成同一窗口。§5.1–5.3、Fig. 5、T1–3 用 PG-19、每次 50 样本、greedy 输出 64 token，主对照为 8×A100（TP8），另列 L40/H100；窗口更紧可能削弱接受长度，同时要区分 GQA kernel 与算法的批次收益。长前缀有受限加速切片，短前缀高 batch 可零收益或退化；该实验没有生产队列、动态混合 batch 或随机采样复现。已在 Ch48 成本段写入这条反侧，不采用绝对阈值；未运行内核或 checkpoint。

### [AdapMoE](https://arxiv.org/html/2408.10284v1)

§4.2–4.4 把是否由 top-2 降为 top-1 交给 router 权重和逐层敏感度（离线代理），再用后层门估计下一批要搬的 expert，以期望 on-demand 代价分配层驻留预算；实际路由仍可 miss，不能事先把低置信 expert 当成不存在。§6.2–6.5/Fig. 8–9/T2 与作者调整过的 Mixtral-Offloading/Pre-gated MoE 比；在 Mixtral-8×7B 4-bit、RTX 4090、128 个缓存 experts 的消融里，若干策略降低 per-token 延迟，非相对未改开源基线或大规模服务。调门限改变模型路径，任务精度/缓存分布需重测；未核源码或设备实测。Ch54 现有专家驻留小节已说明跨层相关性与误预取，本文特定 gate 阈值不升级为全局策略。

### [HMoE](https://arxiv.org/html/2408.10681v1)

Methodology 的参数惩罚以专家宽度区别 routing cost，另以 entropy loss 控制 top-p 的过度激活；同一次命中大/小 expert 在成本上并不相等。Experiments 比对 0.4B/3B 稀疏组与有限 FLOPs 的 dense/homogeneous 组，Fig. 4–6 看 loss、训练 FLOPs、激活宽度，低预算也有不优；附录 A/B 提醒不等形状不能直接继承等宽 batched GEMM。证据限已训练的宽度组和任务，不等同均衡运行、显存或吞吐。Ch21 的同宽/异宽分组及 active/total 区分已经承载这条设计判断，本文不是对其中未来配置的复现。

### [LLM-Barber](https://arxiv.org/html/2408.10631v1)

Block-Aware Rebuilder 与实验 T1–6 比较由 Magnitude/Wanda/SparseGPT 初始化再重建的方案：在现有稀疏模型的 Attention/MLP block 对校准误差做一阶梯度评分，交换应恢复与移除的连接；结构 N:M 比较中保持原组非零数。单 A100 80 GB、128×2048 个 C4 校准 token、LLaMA/OPT 的 PPL 与六项 zero-shot 表支持择 mask 可回收部分精度，且最佳重建粒度随初始化改变。梯度和校准计算不是免费；论文没有为任意后端证明稀疏速度，也不能将压缩时间算作 token 延迟。

### [Sparse-Dense-Sparse](https://arxiv.org/html/2408.10473v1)

§2–3/T3–5：保留相同最终 sparsity，比先用 Wanda 或 SparseGPT 剪枝与加入重构后的二次剪枝；中段允许重新激活并优化权重而非只换 mask。128×2048 C4 校准，OPT 小模型至 7B 级；部分 2:4 的 WikiText-2 PPL 修复明显，但多任务/模型收益不等同，§5 的 7B 档压缩优化在八 GPU 上要两小时以上。这里只记为额外校准预算的可选项，不与 Barber 跨配置比较、也不将结构 2:4 转译成服务时延。

### [Pluto and Charon](https://arxiv.org/html/2408.10746v1)

§4–6/T2–4/Fig. 8–11：独立 side adapters 不让梯度穿过 backbone；对不变 backbone、相同样本的 activation，首轮用 hybrid data/pipeline 计算，之后缓存到存储并以 DP 训练 adapters。这里计的是 `sequence × hidden × layers` 的额外存储和读回，非完成通用 PEFT 后零前向。Jetson Nano 4GB、FP32、0.25–0.74B 的三类模型和四个任务上，MRPC/STS-B 三轮可摊缓存，SST-2/QNLI 一轮不能；部分 baseline OOM，不能将倍数外推到同质量任意 LoRA 或大模型，也没有“已证明隐私”的对照。

### [Otter](https://arxiv.org/html/2408.10764v1)

§3/Fig. 2 的参数扩张让新路径可读旧 hidden，但旧路径不依赖新增 hidden；不能令联合 LayerNorm 改到旧态统计。§4.1/T1 在 Llama-7B、HH-RLHF、作者 ARGS 与 reward/GPT-4 评价中支持较小额外费及接近对照分数，`Top-k` 平均 reward 4.694 低于独立 ARGS 的 4.787；空间和时间降幅的分母是额外 overhead，不是总服务成本。§4.3 的 Vicuna/MT-Bench 是另一任务，不能与奖励成效合并。解释仅为关闭 steering 时旧输出路径仍定义；不声称位级同值，不用作者偏好评测保证安全。

### [Task-level DRO for Dense Retrieval](https://arxiv.org/html/2408.10613v1)

算法用固定的 Qwen1.5-0.5B 参考损失校准任务组难度、训练 proxy 以调整域权重，然后分别测试数据集筛选、改变采样与改变损失尺度；实验使用 Qwen1.5 多尺寸及 Mistral/Llama 训练出的 dense retriever。结果和 transfer 对照显示，去掉约 30% 指数据集个数，不是总 tokens、时间或显存；偏多语采样对 MKQA 有帮助，较大 backbone 的 BeIR 可能无改善，loss reweighting 也不是等价的代替。它没测答案正确性或索引成本；proxy 两阶段训练仍需计费。

### [Strategist](https://arxiv.org/html/2408.10635v1)

只采用 §2.2–2.3、§3.1–3.3 和附录 J 的良性 GOPS 纸牌比较。外层生成/保留可复用 heuristic，内层用可回放规则做树搜索，模拟器反馈重新筛选 heuristic。T1 对比同 seed、同自对弈反馈、同 40 个候选的不同搜索；Fig. 4 另按生成 token 预算比较 6-card GOPS，20 次运行；T2 的 RL 对照固定自行模拟预算但未等同 LLM 预训练成本。对手/运行方差、规则可获得性和 rollout 代价都限制迁移，不以玩具胜率宣称一般 Agent 能力。

### [IDEA / RULEARN](https://arxiv.org/html/2408.10455v1)

§3.1、§4–5 比较显式记录/修订假设的模型、无此动作的 baseline 与直接提供规则的 deduction-only 条件；同样长度受限时，规则推导能力与从观察学出规则的能力不是同一个结果。Function Operator 数学沙盒有确定反馈，五类模型、每题五试、温度 1、最大 15 步；T2 的重复动作下降不是探索正确性保证，小模型亦未稳定赶上，批量汇总只作合成评价证据。不采用任何跨领域自主执行或现实环境策略。

### [SSL-TTS](https://arxiv.org/html/2408.10771v1)

§II–V/T I/Fig. 3：GlowTTS/GradTTS 的文本到 WavLM features 只用单说话者转录监督，再消费目标说话者未转录参考，声码器仍依赖已有多说话者训练，不能说整系统只看了一名说话者。LibriSpeech 英语的相似度分数较好，客观可懂度由 XTTS 领先，HierSpeech++ 的听评自然度/相似度最高；参考时长、检索成本和无法随目标声线改变发音时长是反侧。不把英语结论外推跨语、所有音色或实时能力。

### [SEAL](https://arxiv.org/html/2408.10270v1)

§2.1–2.3/Fig. 4/T1 用 Anthropic/hh-rlhf、OpenAssistant reward models 比前后打分、单独的 GPT 标签与按规则改写的样本。对观察特征做回归的 imprint、偏好排序不一致、局部输入扰动的变化不是同一量；作者从分歧里发现部分数据表述含混，但 LM label 也可能有偏且由口径决定，人类标签没有被证明错。改写只抽 1%，覆盖健壮性不足；诊断不是对齐因果解释或部署后安全收益。

### [Federated Learning of Large ASR Models](https://arxiv.org/html/2408.10443v1)

§2–4/T1–3 使用真实手机上 batch 2 的 Conformer 路径，将下载量（矩阵使用 FP16）、上传量（可训练梯度）、端侧峰值和目标/全体 WER 分开。130M 总参数不等于全部可训练，主质量结果只训顶层 causal encoder 与 decoder；关闭底层反传帮助端侧模型，反面是被训练变量保留 FP32 可能抬高下载字节。用户修正客户端筛选单独不提升，后续数据过滤与按组聚合才作用于目标分布。没有跨端 LLM、全模型训练、DP 预算或通用隐私保证。

### [Learning Randomized Algorithms with Transformers](https://arxiv.org/html/2408.10818v1)

§2 与 §3.1–3.3 对比固定/变动 seed 和期望/近似尾部损失。在给定数据分布的平均损失上，逐 seed 混合并不保证优于最佳固定 seed；容量足以记住或解决全部输入时也未必需要随机性。在 seed 对输入选择者不可见、容量受限的合成 associative recall 及小环图着色中，训练目标改变是否使用额外随机输入；普通 ERM 加随机输入未获得同样收益。边界是这些算例与损失设定，不说明一般 LLM 的 temperature、随机采样质量、外部安全或 SLO。

### [RP1M](https://arxiv.org/html/2408.11048v1)

§4.1–4.2/Fig. 2 以可达键和手指位置做约束分配，合成密集的目标位置信号，代替写死每个演奏者的人工指法；用同 DroQ 与超参比较有人类指法、无指法、以及分配反馈的专家策略。§5/T2 的下游 imitation 结果也受策略容量影响，大一点的 BC 改善，不能只归数据；快节奏、姿态与机械约束仍会失败。证据是基于模拟器的双手控制，不推得任意动作都可用贪心几何生成监督，也不证明物理落键或部署安全。

### [FLAME](https://arxiv.org/html/2408.11051v1)

§3.1 的 Perceiver Resampler 先固定每张观察的视觉 token 数，跨注意力对稀疏采样的较老观察和较近观察采用不同可见性；§4.4 分别比较访问跨度与不同训练阶段，受限 Touchdown/Map2seq 图导航支持历史形状和观察监督可以单独调，不能把主表的增益都归因于 stride。反侧是漏掉少见较早路标，以及仍付多观察编码和训练费。没有真实车辆或跨环境控制的证据。

### [Google Voice Transfer](https://research.google/blog/restoring-speaker-voices-with-zero-shot-cross-lingual-voice-transfer-for-tts/)

当日博客的架构与样例本身是本窗事件：已训练 TTS 的文本/语言链与编码参考声音的分支分开，后者经 simplex bottleneck 加 residual adapters 进入解码；拔掉新模块保留原 TTS 路径是架构主张。官方[项目页](https://google.github.io/tacotron/publications/zero_shot_voice_transfer/)与 [9 月后续 v1](https://arxiv.org/abs/2409.13910v1)确立同族关系，但 9 月数字不回填到 8 月。典型与 atypical 参考只支持作者展示；没有当地窗口内严控的跨语通用、身份、临床或滥用防护评估。与 SSL-TTS 的共同思想是拆分内容与身份条件，不是同一表示方法或两篇可合并的结果。

### [LLM Pruning and Distillation in Practice: The Minitron Approach](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach)

**技术稿事件。** NVIDIA Research 日期栏和所附 [9 页 PDF](https://d1qx31qr3h6wln.cloudfront.net/publications/minitron_tech_report_3_0.pdf)都标 8/21；原模型卡当日 `15:29:38Z` 的[同期引用](https://huggingface.co/nvidia/Mistral-NeMo-Minitron-8B-Base/blob/43079b0e5dbfd612ef82f0774acca085ccfff507/README.md)支持同一官方稿的当窗归属，不用后到的 arXiv v1 改写。PDF Fig. 4/7 与 T1：在原训练数据不可用时，以约 127B tokens 先让 12B 教师接触蒸馏域、再传 logits；对比先剪未适配教师的 checkpoint，但仍用继续适配的教师蒸馏，主要收益来自蒸馏信号，不证明剪枝结果不依赖教师本身。教师与学生的下游有退步项，需分别计教师继续训练、校准与 380B 学生蒸馏；不外推固定收益、其他 backbone 或泛化。

**同家族的工件事件。** 首个权重/config 的[精确 Git 事件](https://huggingface.co/nvidia/Mistral-NeMo-Minitron-8B-Base/commit/4c0b6383227ab826d252b157910f1196a736a648)与[外部贡献者 PR 创建](https://huggingface.co/nvidia/Mistral-NeMo-Minitron-8B-Base/discussions/1)分别为 `2024-08-20T23:53:14Z` 和 `2024-08-21T15:51:54Z`，皆为北京 8/21；不以 Repo 初始化或 PR merge 精确宣告首发。卡片给 4096 embedding、11520 MLP 中间宽度；保留 32 头与 40 层，交付的是改变 dense 矩阵形状的 checkpoint，而非换掩码、新发明剪枝蒸馏或直接保证 runtime 加速。原卡只给当时从源代码安装 Transformers 的路径；没有运行版本、权重和推理。当前 [厂商 Blog](https://developer.nvidia.com/blog/mistral-nemo-minitron-8b-foundation-model-delivers-unparalleled-accuracy/)正文提到 10 月更新，[同名论坛原公告 UTC 记录](https://forums.developer.nvidia.com/t/304116.json)在 8/21 16:00Z 之后，即北京 8/22；不把它们并入本日原证据。

### [Adaptive Coreset Selection v3](https://arxiv.org/html/2306.07215v3)

与 [v2](https://arxiv.org/html/2306.07215v2) 定点差异：v3 §5.2/T6–7 加 10% 随机错误标签的 CIFAR-10、2/32-bit ResNet-18 对照；较大 coresets 可在该协议超过含噪全量训练，所以比较 QAT 采样策略应把标签噪声作为独立轴，不能假定全量必优或把全部收益归 QAT 压缩。标记噪声的 recall 不是误删率，也非真实采集噪声。§5/T3 与附录 C/E 单列两 RTX 3090 环境中的评分和 KD 成本，不套为 LLM QAT 或固定训练节省。

### [Elephants Never Forget v2](https://arxiv.org/html/2404.06209v2)

相对 [v1](https://arxiv.org/html/2404.06209v1) 核对 §3–4/Table 2–4 与 Supplement F/T7–8：v2 新增用相同 ordered prompts 在 Llama 3.1 70B、Gemma 2 27B 重验原/扰动/隐藏来源/统计编码四种格式，和 logistic regression 对照。新旧数据集在其它特征上也不同，局部格式变化影响有效语义，开源权重不等于可查训练全集。其跨模型意义是开放模型亦必须按任务与数据条件验污染，不能由精确表格续接证明一般能力，也不能把全部非公开样本都归为确定未见。

### [InstructRAG v2](https://arxiv.org/html/2406.13629v2)

相对 [v1](https://arxiv.org/html/2406.13629v1) 仍是用已知训练答案与检索文档合成去噪 rationale，v2 新增 §3.4/T5 和 case/prompt：PopQA 训练的 Llama-3-8B 配 CodeRAG-Bench 检索转 HumanEval，pass@k 与 off-the-shelf 有/无检索两条比较；Natural Questions 改由 GPT-4o 作评委后名次/差距不能与 exact match 当同一量。仅是有限迁移和指标依赖，基础模型/训练预算不同于“只改 rationale”的因果对照。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- arXiv 未恢复 CS recent 的后 430 条及非 LG 分类完整 New/Cross/Replacement 公告范围；只隔离在本日的 12 类主题内，不能把缺失部分当零。若找到对应该日的原始官方分页/分类榜或可核实的官方版本公告，只重开受影响的主题与日窗。DataCite 的 `Updated` 不替代 replacement，v1 包络也不证明无更早全球公开。
- MiniMax：现存博客与 Agent 索引未覆盖原日，缺 2024-08-21 技术目录或同日具名的作者正文/发布存档；若恢复，仅重开该源窗内机制，不把现站零结果当历史零发布。
- Phi-3.5：模型权重的 8/17–19 Git 提交可能早于真正暴露；8/21 BJT 社区可见 PR 给出上界，不能单靠它限定首次公开下界。历史资料/抓取如能证明实际公开切换时段，仅重开该确切工件；当前 processor 注册补丁不支持首发归属或架构结论。
- Anthropic、Google/DeepMind、智谱及文心只核到可见官方切片；Seed 论文目录 47/52 及博客缺窗。取得带目标日日期的作者原件或能补齐目录缺口的官方分页，再定点重开，不以相邻标题代替。
- 混元及不可分割材料、用户指定 OpenReview 与替代暂停；仅授权变化时重开。AI for Science 不在本次范围。

窗外线索（不进本窗候选）：[Speculative RAG](https://arxiv.org/abs/2407.08223v1) 是 7 月早稿，8 月 Google 博客重述模型、数据与对照；[MagicDec v2](https://arxiv.org/abs/2408.11049v2) 不将提交时刻误记本窗公告。Google 8/22 的 MediaPipe 浏览器推理、9 月 VT 论文、NVIDIA 8/22 的 Minitron 博客公告与 Microsoft 8/22 Azure 组合服务公告各自按正式日期处理。

## 6. 复核

复核者：Codex 主审（独立于本日报作者）
结论：通过

核对 14 个日源和两个具名触发；用 LG 原榜核 New/Cross/Replacement 及精确版本，并对仅由登记发现的六个 arXiv v1 联合包络重算日期。逐项检查 21 个家族的贡献、核心证据、适用边界和处置；另核 NVIDIA 作者 PDF、同期模型卡与公开工件边界，区分 08-21 技术稿与后到博客。检查重要修订、撤回、日期歧义与安全排除；另抽核日源、蒸馏、端侧执行、测量和范围外各层的代表项，未重扫整类或暂停源。复读 Ch48 的 MagicDec v1 及实际写入与前后论证，确认只复用有限 draft，target 历史未被裁短；Ch21 的异宽与调度分责已覆盖。已区分资料缺口和零命中；V3、链接及空白检查通过。
