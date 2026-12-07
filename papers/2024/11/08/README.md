# Daily Research — 2024-11-08

**规范：** V3
**窗口：** 2024-11-07 ～ 2024-11-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:03:00+08:00

## 1. 结论

本窗核出三个值得保留的边界：保护传输可以流水化，但不能跳过数据及顺序验证；无训练草稿的高覆盖必须抵消真实核验费用；题目和训练语料的词面重叠，不等于重叠提高了基准分数。跨块 PTQ 的反例也说明，离线重构窗口扩大不是普遍收益。

13 个本窗唯一家族有确切公告日和证据审阅（2 深入、11 标准）；另有同核心的较早公开稿、撤回和普通替换，均未计入候选。Books 实际整合 1 项（Ch66 污染重叠诊断）、已有覆盖 4 项，8 项仅报告。外部目录与一条具名 release 日期限制见下，不能据此宣称没有未发现材料。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究索引 o1 窄切片](https://openai.com/research/index/?tags=o1) 在 10-30 和 11-21 之间无条目；日期主题补检命中 [11-07 Windows 客户端记要](https://help.openai.com/en/articles/10003026-windows-app-release-notes) | 已检查 | 定点产品条目无模型/运行时增量，不推及所有 OpenAI 历史内容 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、平台 release notes 的 2024 年 11 月段与 [Alignment Science](https://alignment.anthropic.com/) 当月两条：11-05 safety case、arXiv 2411.07494 的正式正文晚于窗口；按日入口未见本窗增量 | 已检查 | 总页当前不是历史逐日档案；只报告技术切片 |
| SRC-GOOGLE-AI | DeepMind、Google Research 日期+模型/训练/推理/多模态关键词；[11-07 数据关系识别](https://research.google/blog/relationships-are-complicated-an-analysis-of-relationships-between-datasets-on-the-web/) 不入选；Google 作者同日 arXiv 的结果并入原榜，不重复计数 | 已检查 | 用户暂停的单一材料家族不扫描、不查镜像；其余 Google 正常检查 |
| SRC-META-AI | [FAIR 论文目录 p12](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 查至 11-10→11-06 卷段；官方 Blog 日期补检找到 11-08 hackathon（窗外）；当日 Meta 共同作者的论文本报告按 arXiv 去重 | 已检查 | 不据目录列序断言所有首公开 |
| SRC-QWEN | [官方 Blog p5](https://qwenlm.github.io/blog/page/5/) 11-12 Coder→09-19 Qwen2.5，核目标日与模型/长上下文窄查询，未见本窗事件 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 API 版本时间线](https://api-docs.deepseek.com/updates/) 的 12-10→09-05 段，并核 [R1 Lite Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 官方为 11-20，未见本窗研究发布 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 的历史段及 [2024 发布账](https://platform.kimi.com/blog/posts/changelog) 12-02→11-04→09-30，配合 MoonshotAI 目录日期主题定位上下文和 Agent | 已检查 | 本窗未见正文，11-04 缓存开放不入本窗 |
| SRC-TENCENT-HUNYUAN | 固定来源按用户明确暂停；不打开全源、不可分材料或绕道获取 | 受阻 | 不作覆盖或零命中断言；仅经用户恢复才打开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 当前页无 2024 日段；按模型发布和历史 GitHub 窄补，[CogVideoX](https://github.com/zai-org/CogVideo#project-updates) 邻段到 11-08 CogVideoX1.5、[GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) 链接报告在后续 arXiv 月窗 | 已检查 | 结论限原始项目时间线和日期查询，不读现代全站 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 首查，日期主题结果与 v1 署名补到 PolyCom；同核心见更早匿名公开记录，不作为本窗新工作 | 已检查 | 现目录不提供完整 2024 日级历史，不宣称召回完备 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现为近代目录；[千帆 2024 年 11 月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)具名 11-07 训练流程与 API 公告，未恢复旧文心研究正文 | 受阻 | Role 格式、训练支持与批量作业删除接口不证明训练机制或删除行为；见原始记录及 §5 |
| SRC-XIAOMI-MIMO | [MiMo 首个官方项目](https://github.com/XiaomiMiMo/MiMo) 仓库的创建元数据为 2025-04-26；历史窗口早于 MiMo 公开来源 | 不适用 | 无；不是现站零命中推断 |
| SRC-MINIMAX | 中英文官方站、MiniMax-AI、Hailuo 生成和长上下文的目标日期查询；在当前目录与所查原始站点未恢复 2024-11-07 日段 | 受阻 | 区分旧目录不足与本窗零命中，见 §5 |
| SRC-ARXIV | [当日来源、主题切片与停止点](../_sources/daily-20241108/DISCOVERY.md)：完整原榜 `item1–663`；336 新稿、48 跨列、279 替换，仅主题候选及具名纠错进入精确版本 | 已检查 | 具名外部日期限制另列 §5，原榜不是整个互联网 |
| SRC-OPENREVIEW | 按需仅恢复已具名拟采用稿的较早公开记录，按精确 forum/根记录与主命题核对；无会议扫描 | 已检查 | Google 暂停家族未查；部分历史编辑接口限制见 [原始筛选](../_sources/daily-20241108/DISCOVERY.md) |
| 表外：[MIT Han Lab / Nunchaku](https://hanlab.mit.edu/projects/svdquant) | 作者项目和 [官方仓库历史公告](https://github.com/nunchux-ai/nunchaku#news) 定点核 SVDQuant；与下一 arXiv 批次分开 | 受阻 | 作者日期无时区，首公开是否落窗待定，见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PipeLLM](https://arxiv.org/html/2411.03357v1) | 2024-11-07 | 可预测的保护传输将加密从临界路径挪到流水线，实际写入/顺序仍须验证；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 可信设备/内存路径](../../../../books/part-06-ai-infrastructure/72-security.md)；H100 预测分支保报告 |
| [AI Metropolis](https://arxiv.org/html/2411.03519v1) | 2024-11-07 | 用空间影响界与时间读写依赖代替全局模拟屏障；2 + 2 + 3 = 7 | 深入完成 | 仅报告：有界时空模拟实例，不改变 Ch82 的依赖/副作用合同 |
| [The N-Grammys](https://arxiv.org/html/2411.03786v1) | 2024-11-07 | 无学习两路候选的覆盖、草稿宽深与 target 核验相互制约；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，有界检索/模型线索、target 验证与净成本 |
| [Evaluation data contamination in LLMs](https://arxiv.org/html/2411.03923v1) | 2024-11-07 | 以按模型/benchmark 的分数差反过来评估 overlap detector，否定单一重叠方法/阈值通用；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 污染校正](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) |
| [Interactions Across Blocks in Post-Training Quantization of Large Language Models](https://arxiv.org/html/2411.03934v1) | 2024-11-07 | 分离下游误差传播和跨块联合调参，发现重构窗口收益依模型而变；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 离线权重重建](../../../../books/part-05-inference-system/49-tensorrt-llm.md#离线权重重建是量化的一条条件分支) |
| [LASER: Attention with Exponential Transformation](https://arxiv.org/html/2411.03493v1) | 2024-11-07 | 重写 value 的混合算子而非仅缩放 QK logits，梯度效应依赖权重和 value 差别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限训练对照不能更新常规 Attention 选型 |
| [Dynamic LLM Slicing](https://arxiv.org/html/2411.03513v1) | 2024-11-07 | 相同层平均裁剪率下，用输入/输出的余弦代理重分配层配额；2 + 1 + 2 = 5 | 标准完成 | 仅报告：效果依赖校准任务与骨干，未验硬件路径 |
| [TATAA](https://arxiv.org/html/2411.03697v1) | 2024-11-07 | 同一 FPGA 运算阵列切分为 INT8 线性与 BF16 非线性模式，转换代价进入执行计划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端到端原型人口不能替代低精执行通用边界 |
| [Memoization-Aware Hyperparameter Tuning](https://arxiv.org/html/2411.03731v1) | 2024-11-07 | 有缓存的训练流水线中用剩余阶段费用选择搜索点，仍保留无缓存探索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部 HPO 实验不定义训练缓存一致性 |
| [Adaptive Consensus Gradients Aggregation](https://arxiv.org/html/2411.03742v1) | 2024-11-07 | 以同步梯度子空间权重代替均匀平均，并观察梯度差别很小时退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：尚不能重新选择通用大型训练默认策略 |
| [StepAgent](https://arxiv.org/html/2411.03817v1) | 2024-11-07 | 从专家可达状态导出动作级奖励，固定模型/环境的奖励消融给出有限正证据；2 + 1 + 2 = 5 | 标准完成 | 仅报告：专家覆盖和环境依赖不支持通用决策 |
| [MM-Detect](https://arxiv.org/html/2411.03823v1) | 2024-11-07 | 对图文污染在人工暴露条件下校准不同输入干预，区分输入响应和来源证据；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 分开测试视觉必要性和数据 lineage |
| [How Transformers Solve Propositional Logic Problems](https://arxiv.org/html/2411.04105v1) | 2024-11-07 | 从受控逻辑题局部干预分开查询路由、规则和事实读取；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限模板非通用内部推理算法 |

## 4. 证据与知识整合

### [PipeLLM](https://arxiv.org/html/2411.03357v1)

v1 [§4–5](https://arxiv.org/html/2411.03357v1#S4)：预加密过的数据要到真实传输到达时才可用，验证实际缓冲区版本及传输顺序；不能匹配时丢弃投机产物、回到保守路径，不能跳过本次保护。这里挪动的是何时付加密代价，不是撤销加密。§7.1–7.3 的同机对照为单 H100-SXM/PCIe 5.0、16 vCPU 的 KVM，分开 FlexGen 权重交换、PEFT 权重 offload 和 vLLM KV 交换；如 vLLM/OPT-30B/Alpaca、作者 `parallel size=6` 的消融，两加密线程加流水优于四线程无流水基线。它不等于更多线程永远无用，模型、迁移频率、精度和负载未在相同对照间一概披露；没有线上 SLO 或实现复现结论。Ch72 已承载可信 I/O 合同与按依赖把密文处理与计算排程分离；H100 的特定实现和数字留在本报告。

### [AI Metropolis](https://arxiv.org/html/2411.03519v1)

v1 [§3.2–3.3](https://arxiv.org/html/2411.03519v1#S3.SS2) 与 Appendix A：对于相同 tick 的近邻按最大单步运动/影响边界耦合成组；先行组若仍可能读到落后代理可影响但未提交的区域，就不能推进。worker 推进一步后事务更新坐标、tick 与阻塞边。它用**可能发生**的写入保守挡住读，而非预言实际未来写；距离/最大速度/局部感知假设不成立时不能直接用这套判边。§4.1–4.2 同一固定 GenAgent trace 重放，SGLang v0.1.17 关闭前缀缓存、固定生成长度，SmallVille 25 agents，Llama-3-8B 单 L4 比全局同步的并行基线快 1.44×，八 L4 为 1.67×；知道完整轨迹的 oracle 不是可部署对照。§6 明确保守额外边会拉长关键路径，未证交互延迟或开放 Agent 消息依赖。`AGENT-MULTI-AGENT` 的 [Ch82 副本/结构并行](../../../../books/part-07-agent/82-multi-agent.md#并行不是一个旋钮副本并行与结构并行) 已定义依赖、副作用和关键路径的责任；本论文是局部影响边界可计算时的实例，不改写通用机制。

### [The N-Grammys](https://arxiv.org/html/2411.03786v1)

v1 [§3–5](https://arxiv.org/html/2411.03786v1#S3)，先从已见上下文复制后缀，空余草稿行再从模型输入/输出嵌入得到的 bigram 估计补齐；批量验证多条序列，这不是训练独立草稿器，也不是拿估计分布代替 target。Figure 1 与 Figure 3 表明，即使 draft 很便宜，分支数、深度和上下文仍可使 target 从带宽瓶颈转向计算瓶颈。Table 1 单 A100 40GB/BF16、用 Phi-3、Mistral-7B、Vicuna-13B、MT-Bench/HumanEval/GSM8K 的作者解码测试，分开列每 target call 提交量与墙钟速度，不把最优网格点当统一线上配置。§5.2 上下文匹配在代码可给较长草稿、在其他任务更不稳定；模型 bigram 在 top-10 常补短猜测，不善于长序列。不外推到随机采样 exactness、并发 P99 或完整服务。Ch48 已覆盖无训练检索/模型线索作为候选、有限宽深与真实验证成本、target 保持提交权；静态嵌入估计作为当日实例。

### [Evaluation data contamination in LLMs](https://arxiv.org/html/2411.03923v1)

v1 [§3.1](https://arxiv.org/html/2411.03923v1#S3.SS1)、[§4.1–4.3](https://arxiv.org/html/2411.03923v1#S4)、§5–6：按 overlap 代理阈值划出暂定 clean 子集，`EPG = 全表分 − 暂定 clean 分`。即使两组分差大，若被标脏的样本很少，对全表的影响仍可能小。作者在指定模型×基准×语料组合内，用全表样本标准差和 clean 子集大小构造启发式标准化差值，取使差值最大的阈值，并用完整阈值曲线比较不同代理。最长连续匹配整体优于多个匹配的并集，但 Figure 3/Table 3 显示随模型和基准而变；更长 n-gram 或抛弃只出现一次的重叠，在作者条件可能漏掉有明显表现差异的样本。13 基准、Llama 1 与 Pythia 共 7 个模型的后验比较在同批人群上以分数选择阈值再报告，不是独立显著性检验、更不是重新训练的反事实；难度、模板和来源改变就会影响暂定 clean 分。可留作用途限定的探索诊断，不能当作真训练成员、因果增分或干净发布集的证书。

Books 在 [Ch66 的污染校正小节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#污染校正需要主动干预而不是事后猜测) 增加一段“报告全表与暂定子集分差，不能当反事实”，放在发布前 shortcut 检查和主动注入之间。书稿由 `/root` 写入；非书稿作者 `/root/day20241108` 据 v1 §4.1–4.3、§5.2 读回完整书段和前后邻段，对“暂标未污染”与“可见全表分差”两处边界复核通过。不当作独立日级验收。

### [Interactions Across Blocks in Post-Training Quantization of Large Language Models](https://arxiv.org/html/2411.03934v1)

v1 [§2–4](https://arxiv.org/html/2411.03934v1#S2)：LA 只更新待量化当前块但把误差量到若干下游块，MB 把多块一起调，分别考察目标位置和可调自由度；两者都不是直接优化真实任务。线性权重 W4、组 128、通常用 Pile-10k 取 512 条×2,048 token，Mistral-7B-v0.1/OPT-6.7B 基本不赚，Llama-2-7B 的改进在两块附近饱和，OPT-125M 趋势小且不显著。校准分布、步数、学习率和新增块计算不是免费；没有 runtime kernel 或线上吞吐验证。Ch49 的离线权重重建已把候选目标失配与离线费用从运行格式收益拆开，同格式下应检查任务质量；本报告保留 LA/MB 局部反例。

### [LASER: Attention with Exponential Transformation](https://arxiv.org/html/2411.03493v1)

v1 §3.2–3.3 的指数域混合并未移除 softmax。§4.1 的受限 C4 对照帮助确定是否值得验证这种替代，而不是证明梯度在所有输入上变大。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [Dynamic LLM Slicing](https://arxiv.org/html/2411.03513v1)

v1 §3–5 用相同平均裁剪配额隔离分配变化，但调参借用 Wikitext-2；任务结果不等于层功能贡献或实际加速。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [TATAA](https://arxiv.org/html/2411.03697v1)

v1 §4.2/4.6 的硬件重用必须包括布局转换；§6 的 U280 实机和 PyTorch 量化质量不能互证，较大语言模型并未整体在原型执行。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [Memoization-Aware Hyperparameter Tuning](https://arxiv.org/html/2411.03731v1)

v1 §3.1 的前缀缓存改变后续搜索的边际成本，§4.1–4.2 在两套 T5 流水线报告墙钟预算对照。尚未证明缓存跨配置安全复用。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [Adaptive Consensus Gradients Aggregation](https://arxiv.org/html/2411.03742v1)

v1 §3 的目标感知梯度权重不是 AllReduce 平均的等价实现；§4.5/5.4 给出 BERT 低方差时近均匀的反例。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [StepAgent](https://arxiv.org/html/2411.03817v1)

v1 §4 的奖励来自专家状态附近的比较；Table 3 的同模型奖励消融有小幅差额，不能推及任意 rollout 的决策。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [MM-Detect](https://arxiv.org/html/2411.03823v1)

v1 §3/§5 用人工注入检验探针敏感性，§6 的去图猜对和图文出处核对不是同一污染证据。Ch66 已要求保留人审图义、必要性输入干预与数据血缘。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

### [How Transformers Solve Propositional Logic Problems](https://arxiv.org/html/2411.04105v1)

v1 §3.2/§4 的合成题和配对激活替代只支持给定模板的模块角色，未证明最小充分回路或跨任务算法。见[标准审阅](../_sources/daily-20241108/EVIDENCE.md)。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅对应入口或确切原件恢复后定点重开：

- [SVDQuant](https://hanlab.mit.edu/projects/svdquant) / [官方发布账](https://github.com/nunchux-ai/nunchaku#news)：README 明示 `2024-11-07`，但未给时区。拟采用的模型/代码发布与已有 [ICLR 根稿](https://openreview.net/forum?id=vWR3KuiQur) 的 10-04 公开，以及 arXiv `2411.05007` 的后续公榜都是不同事件。当前只保 release 日期线索；收到同时证明当时真实公开与落在北京时间本窗的作者或发布平台原件后，按 [原始来源记录](../_sources/daily-20241108/DISCOVERY.md) 定点重开 release，不重跑 arXiv 榜单。
- [ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog)／[中文目录](https://www.minimaxi.com/blog)：现代入口和可查历史快照没有 2024-11-07 当日目录；官方域主题补检也无具名在窗稿。缺的是当日技术发布目录，或明确发布日期且能承载主线技术命题的官方记录，不是缺少研究内容的证据。取得任一原件，只重开该源对应日期和匹配材料。
- 腾讯混元全源及不可分共著、Google/OpenReview 单一暂停家族按用户指令隔离，不把它们计作零命中或绕道恢复。AI for Science 不在当前阶段。

窗外恢复线索（不阻塞本日）：[原始筛选](../_sources/daily-20241108/DISCOVERY.md) 逐项给出 OpenReview 同核心较早根稿、Databricks 作者系列及后续产品发布日期。只在对应日期按那个窗口检查，不迁回本日。

## 6. 复核

复核者：主任务日级独立回读（非作者 `day20241108`）；Ch66 实际新增段由 `day20241108` 独立于书稿写入者复查。

结论：通过

核 13 个家族的日期、机制、证据边界和实际 Books 处置；原榜响应按字节补全，分段 336/48/279。抽查 `2411.03350`、`2411.03356`、`2411.03397`、`2411.03540`、`2411.03686`、10-08 Databricks 与 10-04 ICLR 同核、ELASTIC 撤回和 OpenFactCheck 非实质修订。补核千帆 2024 月表四行，区分平台接口/支持声明与论文机制。ConTAM 限观察差值与校准人口，PipeLLM 只采安全传输、调度和回退，Metropolis 的固定轨迹不能推出线上吞吐。未逐项审阅宽榜范围外身份或全部版次。V3、Markdown 及差异检查通过；§5 保留外部边界。
