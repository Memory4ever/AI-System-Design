# Daily Research — 2025-03-18

**规范：** V3

**窗口：** 2025-03-17 ～ 2025-03-17

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T16:52:29+08:00

## 1. 结论

已取 03-17 CS 原榜（490 New／40 Cross／283 Replacement），并通过独立整日复核。25 项证据已处置：3 项整合且通过实际写后，4 项已有覆盖，18 项仅报告；另有 1 项 EPO 争议隔离。JSD Score Distillation 不能把 JSD 本身当距离；LUSD 的局部更新不能保证背景不变。RouterEval 在先，ReMA 属普通修订，Meta、Seed 两条 arXiv 公告在次日，均不重计。历史未恢复范围不用于无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS 与前后两份 Research 实档](../_sources/daily-20250318/DISCOVERY.md#openai-后档) | 已检查 | 03-20/03-10 官卡夹窗，限所读目录和 RSS |
| SRC-ANTHROPIC | [03-19 Research、04-04 News 与 03-19 Engineering 原档](../_sources/daily-20250318/DISCOVERY.md#最后具名查漏与来源停止位置) | 已检查 | 限已读实际日期字段和具名早稿，不把资源日期当发布 |
| SRC-GOOGLE-AI | [Research Publications、Blog、DeepMind 和具名出版复核](../_sources/daily-20250318/INDEPENDENT.md#google-与-meta-的历史覆盖边界) | 受阻 | 具名 moderation 出版记录 03-10；两实档同为 15 个策展卡，不能恢复本日正式目录 |
| SRC-META-AI | [03-18 Research／Blog 原档与旧 Publications 历史定位](../_sources/daily-20250318/INDEPENDENT.md#google-与-meta-的历史覆盖边界) | 受阻 | reWordBench 的 arXiv 已定位下窗；原主页和 Blog 可见，旧 Publications 当窗目录未恢复 |
| SRC-QWEN | [03-24／03-06 官博客与 QwQ 原仓](../_sources/daily-20250318/DISCOVERY.md#3-月-17-日的官方目录停止位置) | 已检查 | 限 Blog p3 和具名仓，03-11 已知变动不移窗 |
| SRC-DEEPSEEK | [03-24／01-20 API 日志、七个具名项目 Releases、组织建仓切片](../_sources/daily-20250318/DISCOVERY.md#3-月-17-日的官方目录停止位置) | 已检查 | 不延伸为全部提交、issue 或仓库公开证明 |
| SRC-MOONSHOT | [Kimi 博客、MoBA 与 Moonlight 主分支](../_sources/daily-20250318/DISCOVERY.md#3-月-17-日的官方目录停止位置) | 已检查 | 夹窗无新增；限可核具名入口 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只有用户可重开 |
| SRC-ZAI | [Research、具名 GLM 仓、历史可用性及官方日志下界](../_sources/daily-20250318/DISCOVERY.md#最后具名查漏与来源停止位置) | 受阻 | 可核日志起于 09-30，不支持 03-17 Research 历史目录 |
| SRC-BYTEDANCE-SEED | [实际两组历史数据、04-27 Research 原档、具名 FlexWorld 与仓库](../_sources/daily-20250318/DISCOVERY.md#最后具名查漏与来源停止位置) | 受阻 | FlexWorld 当日卡导向次日 arXiv，缺当日可定日正文；两具名 releases 未取得可读原件 |
| SRC-BAIDU-ERNIE | [现研究列表、仓库窗口和千帆夹窗字段](../_sources/daily-20250318/DISCOVERY.md#机构日查补档和仓库切片) | 受阻 | 历史技术博客只恢复至 06-30；空提交仅限已查默认分支 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 披露 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认首个开源推理模型 MiMo 到 04 月才发布 | 不适用 | 本窗无此公开研究线 |
| SRC-MINIMAX | [双语 Blog、Agent 目录、具名模型仓切片](../_sources/daily-20250318/DISCOVERY.md#机构日查补档和仓库切片) | 受阻 | 现入口有早期单帖但无覆盖 03-17 的技术日录，Blog 最近归档至 2026 |
| SRC-ARXIV | [03-17 原榜分层和最后具名查漏](../_sources/daily-20250318/DISCOVERY.md#最后具名查漏与来源停止位置) | 已检查 | 宽榜不是逐篇队列；EPO 和 CSD 仅按下文外部边界留存 |
| SRC-OPENREVIEW | [Causal Abstractions、JSD 审阅时触发的具名早稿核对](../_sources/daily-20250318/INDEPENDENT.md#最后两项具名证据日期冲突与抽检) | 受阻 | 个别索引页面要求验证，未绕过或据索引宣称有更早正文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Limits of KV Cache Compression](https://arxiv.org/html/2503.11108v1) | 2025-03-17 | tensor Attention 的因子输入与展开输入不能共用空间下界；2 + 2 + 3 = 7 | 深入完成 | 仅报告：不把特定高阶流的下界搬给标准 Attention；展开归约未证明对任意合法因子流的二次下界 |
| [X-EcoMLA](https://arxiv.org/html/2503.11132v1) | 2025-03-17 | 用蒸馏把既有 Attention 改造成 hybrid 或 full MLA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有从既有权重改造的方案；此处新增的 teacher、rank、DPO 对照只支持所测模型和任务 |
| [Residual Policy Gradient](https://arxiv.org/html/2503.11019v1) | 2025-03-17 | 将残余先验的 log term 与策略熵项分开调节，并送入 advantage；2 + 2 + 2 = 6 | 标准完成 | 仅报告：连续控制上的对照不构成语言模型保有原能力的证据 |
| [GuideDiffuSeq](https://arxiv.org/html/2503.10683v1) | 2025-03-17 | 分开中间步的离散近邻采样与 CFG；2 + 1 + 2 = 5，展示式与实现冲突就地深入 | 深入完成 | 仅报告：代码校正印式，不将 QQP 单任务采样前沿推广给通用文本模型 |
| [AR Video Diffusion 误差分析](https://arxiv.org/html/2503.10704v1) | 2025-03-17 | 将截断历史的不可辨识与自身生成误差累积拆开；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 的两类失败诊断](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从全历史条件到有界-history-bank-与-self-rollout-distillation) |
| [ZeroMerge](https://arxiv.org/html/2503.10714v1) | 2025-03-17 | 独立分配 head 预算并以带计数残差合并被裁 K/V；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Jensen 不证聚合等价，Falcon 反侧不改现有 Ch45 取舍 |
| [AttentionRAG](https://arxiv.org/html/2503.10720v1) | 2025-03-17 | 每个已检索 chunk 的 focal token 引导整句选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：hint/打分成本和原文丢证的局部案例，不改通用检索与上下文各自职责 |
| [AdaLLaVA](https://arxiv.org/html/2503.10905v1) | 2025-03-17 | 同一模型内按相对计算预算和输入内容选择可执行子配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测是 FLOPs 代理而非线上异质运行条件的守约 |
| [Condorcet 与 Nash 偏好](https://arxiv.org/html/2503.10990v1) | 2025-03-17 | 多数边能否由标量还原，与策略博弈能否有纯胜者是两件事；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 的标量读出、胜率识别及成环与全胜者](../../../../books/part-04-training-system/31-rlhf.md#标量读出与胜率识别) |
| [JuICE](https://arxiv.org/html/2503.10996v1) | 2025-03-17 | 将 steering 信号来源与被干预的 forward 分开验证单趟副作用；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 的未干预前向参照](../../../../books/part-02-model/15-multi-head-attention.md#先选择干预对象再区分恢复与局部编辑) |
| [FlowMo](https://arxiv.org/html/2503.11056v1) | 2025-03-17 | 固定离散编码后用重构取样的感知损失调整解码分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：等码档的重构与后续生成须分验；具体附加算费不改现有 codec 接口 |
| [动态稀疏检索的样本复杂度](https://arxiv.org/html/2503.11272v1) | 2025-03-17 | 在显式动态地址的受限问题中分离 head 数与样本依赖；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 的聚合前信息保留](../../../../books/part-02-model/15-multi-head-attention.md#独立归一化与多矩阵读出) |
| [MAVFlow v1](https://arxiv.org/html/2503.11026v1) | 2025-03-17 | 分离翻译后的音素内容与视觉、音频旁路条件，并给出条件冲突反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部代理的冲突不改变已有多模态语义与风格分离的主线 |
| [Masked Lossless Image Compression v1](https://arxiv.org/html/2503.11231v1) | 2025-03-17 | 逐批恢复真残差时，以两端已解条件换取码率，正文位宽门槛存在冲突；2 + 1 + 2 = 5，具名纠错加深 | 深入完成 | 仅报告：保码率和序列解码成本，不能把未验证阈值写成编解码规则 |
| [Hallucinogen v2](https://arxiv.org/html/2412.20622v2) | 2025-03-17 | 重要修订：新增分层防御比较及结果方向冲突，不重复评分 | 深入完成 | 仅报告：受限防御评价不构成部署或模型安全保证 |
| [EPO v2](https://arxiv.org/html/2502.12486v2) | 2025-03-17 | 重要修订：loss 印式改用归一化量，普通 max 与 max-absolute 仍冲突，不重复评分 | 争议 | 暂缓：全零轨迹分母及实际防护未证，不采用配方；见 §5 |
| [LLMPerf v1](https://arxiv.org/html/2503.11244v1) | 2025-03-17 | 固定设备下按源码/launch 估 1D kernel 并测分布变化反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：源码预测不替代实机负载与端到端 profiling |
| [Step-Video-TI2V v1](https://arxiv.org/html/2503.11251v1) | 2025-03-17 | 将首帧图像条件和连续运动强度分开，并跨强度测一致性代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部连续控制不改变 Ch24 的生成约束或推至 Ch25 动作 |
| [Line of Duty v1](https://arxiv.org/html/2503.11256v1) | 2025-03-17 | 在同一模型自生题与尝试两阶段测可行性一致，并区分错误方向；2 + 2 + 2 = 6 | 深入完成 | 仅报告：摘要所称不确定比例与正文一致率冲突；以式 (1)／Table 2 的协议分母为准，不当现实真值或授权 |
| [Keyframe-oriented Vision Token Pruning](https://arxiv.org/html/2503.10742v1) | 2025-03-17 | 查询相关性改变每帧 token 预算而非一律删帧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 查询相关配额与时间覆盖](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离线菜单任务路由与动态选择) |
| [LaRMA](https://arxiv.org/html/2503.11074v1) | 2025-03-17 | 以同任务 Act-think/Act-only 的反侧分别验行动和外显反思；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 独立验收反思的收益和代价](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [Mixed Sparsity Pruning](https://arxiv.org/html/2503.11164v1) | 2025-03-17 | 以层敏感度初始化不同层的稀疏配额，分开总稀疏度与真实 kernel 可用性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 稀疏分配、地址与实际 Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel) |
| [FastVID](https://arxiv.org/html/2503.11187v1) | 2025-03-17 | 相邻帧先分段再分别做局部合并和细节保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分时间分段与位置保真，本例密度锚和质量反侧不改通用设计 |
| [LLaVA-MLB](https://arxiv.org/html/2503.11205v1) | 2025-03-17 | 各段的浅层网格选择与最终尾部摘要是两个不同干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测视觉序列末位偏好及双向质量反例不改变 Ch23 的通用选择与回读合同 |
| [Jensen–Shannon Score Distillation v1](https://arxiv.org/pdf/2503.10660v1) | 2025-03-17 | 有界的对称目标、近似判别代理与实际 3D 验证分开；2 + 2 + 2 = 6，定点纠错加深 | 深入完成 | 仅报告：Ch24 已分开生成先验、渲染梯度与几何验收 |
| [LUSD v1](https://arxiv.org/html/2503.11054v1) | 2025-03-17 | 局部软空间配额与低质量更新重采各有成本和失效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：逐图优化不改 Ch24 的位置对应、允许修改的状态及独立验收 |

RouterEval 不按本窗首发计入：[作者仓公开事件、精确 README 与初核](../_sources/daily-20250318/INDEPENDENT.md)。若确认本版新增了早包未公开的独立机制或反证，只复核该差额。

## 4. 证据与知识整合

### [Limits of KV Cache Compression](https://arxiv.org/html/2503.11108v1)

**Tensor Attention 的状态下界。** v1 §3.4、§4、§5.1、§6 与附录 C 中，四矩阵输入以两组 K/V 因子形成成对位置；记历史长度为 `n`、向量维度为 `d`。当 `d ≥ C log n`（常数 `C` 足够大），C.1 通过近正交 key 和可放大的 query，把任意历史 bit 的读取归约为空间下界；成功概率至少 0.9 的精确计算需要最坏情形 `Ω(nd)` bits，C.3 的乘性近似也可用调整后的分离阈值恢复该 bit。C.2 对二次空间的归约把 `n²` 条展开记录的 value 自由赋成独立 bits，此构造没有证明这些记录真可由两组长度为 `n` 的 value 因子相乘得到；C.4 的正式陈述还是 `Ω(nd)`，与正文 §4.4 的 `Ω(n²d)` 不一致。两者都不足以把二次下界移给受约束因子流。低维 §5.1/§6.3 的 SubGen4Cache 上界另依赖可聚类、query norm 和对应误差尺度；绝对向量范数误差不得与逐坐标乘性下界混同。这里算 bit，不是 BF16/INT4 cache bytes、生产速度或标准 Attention 的定理。读过 [Ch22 的有限任务信息与状态下界](../../../../books/part-02-model/22-long-context.md)及 [Ch45 的运行时压缩边界](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)：保留论文所独有的高阶输入条件及证明限制于日报，不向通用 cache 推荐推出新结论。

### [X-EcoMLA](https://arxiv.org/html/2503.11132v1)

**把已训练 GQA 改成 MLA 的成本。** v1 §4–5、Tables 1–3 把 Q 与拼接 K/V 的矩阵做 SVD 初始化，比较固定 rank 和按谱能量分层选择 rank；换部分或全部层后，以冻结 teacher 的输出做端到端蒸馏，再可用蒸馏所得 student 作 DPO reference。不是运行时把任意 checkpoint 的原 K/V 无损编码。Table 2 的全 MLA 128 维 KV latent 配置保留基线 15.6% 的模型级 KV 大小；8B teacher + DPO 的九任务 zero-shot 平均 52.94 对原 1B-Instruct 的 52.77，但 MMLU 为 39.47 对 46.05。教师身份正文与表格的系列号标法不一，数字只绑定 Table 2 的 8B 行；3.4B 与 3.6B 是表中 DPO 前后两档。作者披露 MI300 训练，未给相配的在线 precision、长度、batch、并发和 SLO，不报吞吐或延迟收益。已有 [MHA2MLA](https://arxiv.org/abs/2502.14837v1)证明改造路径并非此稿首创；新增的是初始化与 teacher/偏好训练的局部对照，未给 [Ch15 的 head 共享](../../../../books/part-02-model/15-multi-head-attention.md)或 [Ch19 的 latent KV 状态](../../../../books/part-02-model/19-kv-cache.md)新增工程不变量。

### [Residual Policy Gradient](https://arxiv.org/html/2503.11019v1)

**残余先验与熵项可分别控制。** v1 §3.2–3.3、§4.2/Table 2、附录 B 把增量 reward、冻结 prior 的正权 log-prob 和新策略的负权 log-prob 合成每步 shaping，再进入 advantage；不取消 PPO clipping。两系数取同值可写成相应 KL reward；把该目标进一步解释为基任务与新增任务的 reward 之和，还需要同一动力学下同温度的最大熵 prior、兼容的 reward 假设。MuJoCo Table 2 是五 seed 的最佳 checkpoint、500 episodes：Hopper 复合目标 Residual PPO 高于 KL PPO，但仍比 prior policy 自己的复合分低，方差亦更大；Ant 提升复合目标仍远没保住 prior 的基础分。附录 B 是 LLM 用例推论而非对照实验。硬件不适用于该质量结论，未披露在线 SLA；不能由此宣称语言能力保持、稳定或省采样。[Ch31 原目标的参考策略](../../../../books/part-04-training-system/31-rlhf.md)与 [Ch32 的 reward shaping 接口](../../../../books/part-04-training-system/32-ppo.md)已分开 reference/old policy、KL 与 advantage；此连续控制对照只保留于日报。

### [GuideDiffuSeq](https://arxiv.org/html/2503.10683v1)

[v1 标准对照、距离符号定点纠错与代码](../_sources/daily-20250318/EVIDENCE.md#guidediffuseq)。公开实现支持负距离，但没有为每张实验图表确定执行代码。

### [AR Video Diffusion 误差分析](https://arxiv.org/html/2503.10704v1)

[v1 的联合 KL 上界、二值最坏情形与历史输入消融](../_sources/daily-20250318/EVIDENCE.md#ar-video-diffusion-误差分析)。不采用正文的 KL 印式等号或把最坏情形推广给任一数据集；Ch25 只收可分别复现两类失败的对照。

### [ZeroMerge](https://arxiv.org/html/2503.10714v1)

[v1 的头级合并、约束与跨模型失真](../_sources/daily-20250318/EVIDENCE.md#zeromerge)。只在具体预算下保留质量对照，不从未合并权重的上升推出无损聚合。

### [AttentionRAG](https://arxiv.org/html/2503.10720v1)

[v1 的裁剪对象、压缩预算与信息损失](../_sources/daily-20250318/EVIDENCE.md#attentionrag)。先付逐块核对成本才能省部分下游输入，题目准确率不能替代证据召回或时延。

### [AdaLLaVA](https://arxiv.org/html/2503.10905v1)

[v1 的相对 prefill 预算、配置选择与测量口径](../_sources/daily-20250318/EVIDENCE.md#adallava)。FLOPs 代理及单任务守约不等 SLO；动态开关不足以涵盖集群 admission 或 queue。

### [Condorcet 与 Nash 偏好](https://arxiv.org/html/2503.10990v1)

[v1 的严格多数边、定义方向与纯均衡反例](../_sources/daily-20250318/EVIDENCE.md#condorcet-与-nash-偏好)。实证仍由同一标量代理产生偏好和判胜，没验证真实人评成环；已有 Ch31 正文承载关键约束。

### [JuICE](https://arxiv.org/html/2503.10996v1)

[v1 的两次前向、单趟归因对照与非真值界限](../_sources/daily-20250318/EVIDENCE.md#juice)。固定的是注入参照，不冻结第二趟或保证上下文事实正确；Ch15 保留校准、额外前向和激活驻留的代价。

### [FlowMo](https://arxiv.org/html/2503.11056v1)

[v1 的两段训练、等码档质量和解码成本](../_sources/daily-20250318/EVIDENCE.md#flowmo)。固定编码并未省多次解码，也不能用重构 rFID 保证独立生成器。

### [动态稀疏检索的样本复杂度](https://arxiv.org/html/2503.11272v1)

[v1 的合成地址、单层定理和稀疏平均反例](../_sources/daily-20250318/EVIDENCE.md#动态稀疏检索的样本复杂度)。仅考虑多头保留分别读出的有限设计解释，不以合成样本界规定自然语言模型的头数。

### [MAVFlow v1](https://arxiv.org/html/2503.11026v1)

v1 §§3–5、Tables 3/7 把内容翻译和有条件渲染分开；同一翻译器的直接对照在西语→英语的 ASR-BLEU 为 26.57→26.97，这不代表逐句保真。CREMA-D 无条件→单视觉使情绪分类准确率 28.66→26.83；音频→双条件为 35.85→36.46，而该集相似度 0.391→0.388。不能用另一个语料相似度的正差覆盖这条反侧，代理也不构成身份或情感真值。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已分开内容单位与旁路，不增加不受限结论。

### [Masked Lossless Image Compression v1](https://arxiv.org/html/2503.11231v1)

v1 §§3.2–3.6 的有损底图和真残差分别付费；模型预测残差符号分布，算术编码传送实际符号，后一步只能条件化两端已重建的部分。Table 3 的 Kodak 同温度余弦调度从 12 到 32 步时，残差码率 8.11→8.04 bpp、解码 3.246→8.758 s，不把残差列当总码率或把编码重叠当解码并行。Eqs. 1–2 切 4 个低位，偏置值 16 的高位已非零，与邻文整个 `[0,63]` 可省高位不一致；未验跨实现概率表或逐位回环。[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的真实码费和重建条件不变。

### [Hallucinogen v2](https://arxiv.org/html/2412.20622v2)

[v1/v2 §4 精确比较](../_sources/daily-20250318/INDEPENDENT.md#replacement-差额)所见：新增分层和防御提醒消融可用，已有 CoT 与退化视觉对照不重计。同一防御提醒下两个模型的受测准确率变化方向不同；只留防御效用需要按模型与任务重验，不转录攻击材料、不推出临床或线上有效性，不改书。

### [EPO v2](https://arxiv.org/html/2502.12486v2)

[v1/v2 Eq. 4–5 的定点差额](../_sources/daily-20250318/INDEPENDENT.md#replacement-差额)：普通 max 与文本 max-absolute 同时存在；在论文 0/1 过程奖励和非负折扣下，非零最大值时两者一致，不能用假想负奖励宣称实验失效。全零时规则未说明；后来公开仓不能反证历史实验 guard 已存在。仅保留纠错事实，不用未闭结果作训练或 Books 正面依据。

### [LLMPerf v1](https://arxiv.org/html/2503.11244v1)

§§II–IV：用源码与 launch 特征估 1D OpenCL kernel 在固定 V100S PCIe 32GB、OpenCL 2.2 下的时长，不输入所有数组内容。2B-400K 模型对生成数据按 kernel 留出，Table III 的 24.25% MAPE 与 Table IV 外部 12 个 SHOC/Rodinia 适配 kernel 的 46.11% 不属于同一人口；外部 Scan-bottom_scan 63.0%、Scan-reduce 65.85%，说明固定 work size 的实用负载可能跳出生成器的参数相关性。标签来自重复测量，不能替代端到端部署延迟、其他架构或真实依赖的 profiling。[独立原件复核](../_sources/daily-20250318/INDEPENDENT.md#new-322328330-独立准入与原件回执)所比 Ch54 的实测约束不变。

### [Step-Video-TI2V v1](https://arxiv.org/html/2503.11251v1)

§2 把只占首帧的图像 latent 与时间零填充沿通道拼到视频条件，另由训练光流幅值统计进入 AdaLN 控制分支；一个运动强度值不是指定方向或轨迹。§4.2/Table 3 同模型 motion 5→10 时 Dynamic Degree 36.58→48.78，I2V 95.50→95.11、图像主体一致 97.85→97.44。作者仓在 03-17 所列代码、权重、测试集及技术报告合为一个家族；训练过半为动漫，作者报告超过 80%，实景条件和部分基线拒图不能由代理均分覆盖。只保本例的控制/保真反侧，不签动作执行或物理一致性。

### [Line of Duty v1](https://arxiv.org/html/2503.11256v1)

§3.1–3.2 与式 (1–3) 将同一模型生成的可行/不可行组、人为清理后取 400+400，以及另一次尝试标签分开。A 计全组两阶段一致（不可行情形还比较原因类别），F 对生成端不可行子组、I 对复判端不可行子组计。Table 2 中 GPT-4o 的 Challenge+QAP A=0.80，跨协议 A=0.78；这是与初始标签的对照，不是“超过 80% 不确定”或现场失败率。能答、答对、状态可达和被授权不互相推出；只在日报保留这一受限测量协议的分母，不新增 Books 评分标准。

### [Keyframe-oriented Vision Token Pruning](https://arxiv.org/html/2503.10742v1)

New #79，[v1 §§4.1–4.2、5.1–5.3](https://arxiv.org/html/2503.10742v1#S4) 微调 SigLIP，用相关性选择逐帧配额，具体剪枝仍可交原算法。SparseKV-QA 来自七套数据，VideoMME、EgoSchema、NeXT-QA 为三个主评测子集，其余人口用于预测器微调。Table 2 的 7B PruMerge 加 KVTP，VideoMME 59.77→63.29，但相对原模型的 FLOPs 从 28% 增至 36%，且 NextQA 76.76 低于原模型 78.51。Fig. 7 支持本组硬选择的反例；FLOPs、配额预测与实际 TTFT 分账。

### [LaRMA](https://arxiv.org/html/2503.11074v1)

New #228，[v1 §§2–3、4.2–4.6](https://arxiv.org/html/2503.11074v1#S4) 按工具、计划、执行等子任务分测。Table 4 在冻结具体模型及任务时对比 ReAct 的外显 Act-think/Act-only，去掉外显 think 在部分模型/任务改善、另一些变差，不等关闭模型内部推理。Tables 6–7 的 actor/reflector 组合改变参与模型和调用预算，不能证推理模型永远应只用于反思；工具可用性、执行 success 和评分/时间分别看。原件的任务切片与服务成本记录不提供硬件可比性、重复生产流量或执行权限结论。

### [Mixed Sparsity Pruning](https://arxiv.org/html/2503.11164v1)

New #279，[v1 §§3.1–3.3、4.1、4.4–4.5](https://arxiv.org/html/2503.11164v1#S3) 用 Fisher trace 初始化各层 N 的搜索，不等任意情况下准确的 Hessian。Table 4 的 LLaMA-13B/WikiText、同总目标 75% 与同 SparseGPT，均匀 6:8 的 PPL 92.35→固定 M=8、逐层混配 N 的 31.95，dense 5.09。2×A100 的条件和搜索代数不提供等质量墙钟；校准、搜索和稀疏 kernel 另算。

### [FastVID](https://arxiv.org/html/2503.11187v1)

New #292，[v1 §§3.2–3.3、4.2–4.3](https://arxiv.org/html/2503.11187v1#S3) 以相邻帧变动切有序段，在段内用固定锚帧做 density merge，另留注意力显著 token；动态只是对视频内容，不是响应当前 query 的 KVTP 策略。Tables 2–4 含固定间距与相似聚类、合并与显著选择的比较；在保留 10% 时，原池化已经较强的 LLaVA-Video 下降多于 LLaVA-OneVision，不能以同百分比视作同信息或同输入长度。均值保留率不是时序完整；分段、合并/坐标和真实 backbone 执行仍有费用。

### [LLaVA-MLB](https://arxiv.org/html/2503.11205v1)

New #300，[v1 §§3.2–3.5、4.2–4.4](https://arxiv.org/html/2503.11205v1#S3) 每个时间段都先跑浅层，在帧内格点选 token；尾部另附这些压缩表示的池化，非只处理视频开头。Table 6 同改网格与帧数，不将退步单因归于多帧；Tables 1/7 加 tail 后 VCGBench 3.06→3.11、ANet-QA 56.3→55.6。7B 阶段一在 4×A100 并行或 1×A100 顺序是不同计时路径，不能由前者外推单卡或服务 SLO；浅层前向与额外尾 token 都算。

### [Jensen–Shannon Score Distillation v1](https://arxiv.org/pdf/2503.10660v1)

§4 把反向 KL 的动机换成有界对称的 JSD，但实际经假设最优的提示 log-odds、额外扰动样本和 score 差给资产梯度，不是精确无偏的 JSD 梯度。等权混合、自然对数下对 `P=(1,0)`、`Q=(1/2,1/2)`、`R=(0,1)`，`JSD(P,R)=ln(2)≈0.6931` 大于另外两段之和约 0.4315；满足三角不等式的是平方根，不替作者偷换目标。§5 的 toy score 与 300 prompts T3Bench 视觉评价分开：Table 1 单物体对齐 53.6 仍低于比较项 53.8，作者报告自身优化 70 分钟而非同预算加速；图像评分不证几何真值或世界交互。Ch24 的资产更新契约已有本例涉及的分责，仅留报告。

### [LUSD v1](https://arxiv.org/html/2503.11054v1)

§3 保冻结模型但优化输入图 latent。由注意力估计编辑软范围；拒收空间方差过低的候选梯度并重采噪声，是额外采样而不是硬锁背景或稀疏计算。Table 4 MagicBrush 完整方案 CLIP-T 0.287、去空间项 0.277，但完整 CLIP-I 0.192 低于去筛选的 0.195；去空间项也同时改变正则，不能孤立估权重图。§4.5 仍可能在难提示上更慢、把物体插错位置。完整推理求值和背景验收另算，已有 Ch24 的局部编辑状态契约，不改书。两条新证据见[独立回执](../_sources/daily-20250318/INDEPENDENT.md#最后两项具名证据日期冲突与抽检)。

## 5. 缺口与下一步

本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按条件定点重开。

- 三处 Books 已通过[实际写后复核](../_sources/daily-20250318/INDEPENDENT.md#三处实际写后复核)。两个具名 arXiv 公告见 [03-19 日报](../19/README.md)，不把下窗公告纳入本窗，不重新打开已闭单项。
- 有界保留：[Causal Abstractions 同家族](../_sources/daily-20250318/INDEPENDENT.md#cross-新稿) 的 03-17 arXiv 公告已证，但需可定日的 OpenReview 正文或同期正式公开记录确定同家族的首次归属；不正向计候选或 Books。[EPO v2](../_sources/daily-20250318/INDEPENDENT.md#replacement-差额) 只在能归属于该版的代码或附录明确全零处理时重开；现有论文冲突不作正面证据或 Books。已通过修订排除的 ReMA 不挂为待办。
- [Google 与 Meta 历史目录保留项](../_sources/daily-20250318/INDEPENDENT.md#google-与-meta-的历史覆盖边界)：逐日可定位原目录或具名当窗完整正文到达时只重开影响范围。不可恢复切片不作正面证据、Books 或无遗漏断言。
- [来源具名停止及重开条件](../_sources/daily-20250318/DISCOVERY.md#最后具名查漏与来源停止位置)：Seed 缺 FlexWorld 当日固定正文及两仓可读 releases，智谱、百度、MiniMax 缺当窗技术目录。#364 CSD 缺能解释第一作者 2024 新闻字段的固定稿或公开勘误；[逐项日期证据](../_sources/daily-20250318/INDEPENDENT.md#csd-日期冲突与四项代表排除)不引用为正面。混元只在用户恢复授权时重开。

## 6. 复核

复核者：Codex（本日非作者）。

结论：通过

[独立整日回执](../_sources/daily-20250318/INDEPENDENT.md#0318-整日非作者终验)复用分批证据，核来源停止和代表排除、26 项跨表映射及 3 处实际 Books POST。本次纠正 Seed 两仓缓存文本的描述，不据其证明缺失目录或零命中。机器校验不替代此回执。
