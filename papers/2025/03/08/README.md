# Daily Research — 2025-03-08

**规范：** V3
**窗口：** 2025-03-07 ～ 2025-03-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:00:00+08:00

## 1. 结论

16 个候选家族均通过独立证据及 Books 复核：12 项当窗 arXiv New、4 项重要修订；1 项整合、4 项已有覆盖、11 项仅报告。历史状态能接收长输入不代表有足够容量保留不断增长的整段依赖；这条有前提的必要条件已入 Ch22，并通过独立写后复核。修订证据还区分了可行解与最优证书、长上下文跨榜名次与实际能力，以及调优用时与解码速度。七个来源限制已隔离，不作零命中断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research Index 旧档](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/) 的 03-10 推理监控下一项直至 02-27 GPT-4.5；另查 [News RSS 的 Nubank](../_sources/daily-20250308/DISCOVERY.md#机构先导查询) | 已检查 | Nubank 是应用案例，无独立技术增量；未声明全部渠道零遗漏 |
| SRC-ANTHROPIC | [Research、Alignment、News、Engineering 与 API 日志](../_sources/daily-20250308/DISCOVERY.md#机构先导查询)的历史或日期相邻条目 | 已检查 | 当前 Engineering 可见历史段与 changelog 均无 03-07；官网 03-11 列表历史快照重放超时，不推断未入索引的公告 |
| SRC-GOOGLE-AI | [DeepMind 历史页与 Research 3 月 Blog](../_sources/daily-20250308/DISCOVERY.md#机构先导查询)；[Research 2025 目录四主题八页](../_sources/daily-20250308/DISCOVERY.md#四个机构来源的历史限制) | 受阻 | 两路邻窗已查；论文目录只给年／会议，定点原件未提供 03-07 事件。取得同窗日级目录或具名原件再开 |
| SRC-META-AI | [官方 publication p9、Blog p5 和 Engineering](../_sources/daily-20250308/DISCOVERY.md#机构先导查询)，补取 Blog p6 | 受阻 | p6 返回验证页，停止，不作未见条目零命中判断；若同日原档或具名官方原件可读再开 |
| SRC-QWEN | [Blog p3 和模型卡历史](../_sources/daily-20250308/DISCOVERY.md#机构先导查询)，读完 03-07 唯一具名修订 diff | 已检查 | QwQ 改 Bibliography，未见权重、训练或运行语义改动 |
| SRC-DEEPSEEK | [API 公告](https://api-docs.deepseek.com/updates/)、[开源周目录](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)及 [DeepEP #51](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383) 定点 | 已检查 | 具名带宽口径的原作者答复属北京 03-06；窗内用户追问不另计；不推断未检查仓库的历史提交 |
| SRC-MOONSHOT | [Blog 历史段、Moonlight 模型/官仓历史、MoBA 03-07 原始 diff](../_sources/daily-20250308/DISCOVERY.md#追加来源实核) | 已检查 | 具名 MoBA 变动仅新增局部计时脚本、删除内部重复返回槽；无测量结果或新执行约束 |
| SRC-TENCENT-HUNYUAN | 按用户已有要求不访问、不找替代 | 受阻 | 用户恢复范围后定点重开 |
| SRC-ZAI | [Research、Release、里程碑与具名仓库原件](../_sources/daily-20250308/DISCOVERY.md#四个机构来源的历史限制) | 受阻 | AutoGLM 只有月级；03-07 GLM-4 merge 的评测切片与 02-21 公开修改同 blob，不重计。旧日档或具名新技术正文才重开 |
| SRC-BYTEDANCE-SEED | [官方论文目录 offset=200](https://seed.bytedance.com/en/public_papers?order_desc=true&offset=200)和 [Frontier Research 技术博客](https://seed.bytedance.com/en/blog_list/frontier-research)两路夹窗 | 已检查 | 论文表 03-10 Seedream 2.0 与 03-04 LLaVA-Critic；技术博客 04-14 与 03-04。03-11 项目页和 03-12 正式披露不回填本窗 |
| SRC-BAIDU-ERNIE | [技术博客原路由的近窗快照索引、现 Research 和百度署名 03-16 首发](../_sources/daily-20250308/DISCOVERY.md#四个机构来源的历史限制) | 受阻 | 4.5/X1 两个具名事件在窗外；未取得旧博客日级档，不把新主页算覆盖，遇同窗原件再开 |
| SRC-XIAOMI-MIMO | [小米原始季度披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)指明首个 MiMo 推理模型于 2025 年 4 月公开，本窗尚无该研究线 | 不适用 | 无 |
| SRC-MINIMAX | [中英文 Research、Agent Blog、英文旧路由索引及 Director/MCP 原件](../_sources/daily-20250308/DISCOVERY.md#四个机构来源的历史限制) | 受阻 | 03-03 与 04-14 为各自窗外具名发布，不是连续目录。需 03-07 日档、官方 release log 或具名原件 |
| SRC-ARXIV | [同期官方 CS 原榜](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)，450 New、57 Cross、337 Replacement 全页读入；[主线筛选](../_sources/daily-20250308/DISCOVERY.md#arxiv-原榜与第一轮范围)后核 [8 个具名修订](../_sources/daily-20250308/DISCOVERY.md#本窗具名修订停止点) | 已检查 | 4 个修订进入证据、4 个未改判断而排除；复核通过限约定切片，不是对 337 个替换项逐份读正文 |
| SRC-OPENREVIEW | 仅针对 AB-MCTS 与 DiffPO 的 workshop 版本线索；[原 workshop 日程](https://fm-wild-community.github.io/) 及其具名会议稿的目标论坛／附件入口 | 受阻 | workshop 为 04-27，通知日不是公开正文日；目标入口要求验证，未恢复早期同版正文。仅在可读且带日级的同版会议记录到达时复查 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlexInfer](https://arxiv.org/abs/2503.03777v1) | 2025-03-07 | 把固定层驻留改成跨层分散的权重 tensor 保留，并安排磁盘预读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CPU/SSD 的有限分层驻留对照，不改 Ch54 的层级与关键路径判断 |
| [Not-Just-Scaling Laws](https://arxiv.org/abs/2503.03862v1) | 2025-03-07 | 比较参数/token 数模型与设计变量与训练后输出指纹能解释的预测误差；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7 的适用边界](../../../../books/part-01-worldview/07-scaling-law.md#scaling-的适用边界) |
| [A Little Depth Goes a Long Way](https://arxiv.org/abs/2503.03961v1) | 2025-03-07 | 固定深度与按输入长度展开的计算图表达能力不同；2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留构造条件和有限状态测试，不以深度替代具体机制证据 |
| [FuseChat-3.0](https://arxiv.org/abs/2503.04222v1) | 2025-03-07 | 在 prompt 级分来源生成，SFT 选可验证示范，DPO 在同一教师的输出内建 pair；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有资格成对与归一化的局部配方，未隔离同教师采对的独立效果 |
| [ADOR](https://arxiv.org/abs/2503.04253v1) | 2025-03-07 | 算力与访存并非同一调度资源；双数据流设计显式限制共享 DRAM 时的阶段重叠；2 + 2 + 2 = 6 | 标准完成 | 仅报告：建模例可解释干扰，未足以改 Ch55 的运行时决策 |
| [Speculative MoE](https://arxiv.org/abs/2503.04398v1) | 2025-03-07 | 预测未来路由以提前安排 token/专家位置，但真实 gate 仍负责选择；3 + 2 + 2 = 7 | 深入完成 | 仅报告：局部 EP collectives 的实现分支，原文配置标签冲突不支持引入部署性能判断 |
| [L1](https://arxiv.org/abs/2503.04697v1) | 2025-03-07 | 训练时按输出长度调整正确轨迹的奖励，减少全靠推理端强制终止；2 + 2 + 2 = 6 | 标准完成 | 仅报告：软长度偏好的实证，不改训练目标与执行约束边界 |
| [Predictable Scale Part I](https://arxiv.org/abs/2503.04715v1) | 2025-03-07 | LR/BS scaling 与固定配方导出的规模规律不是同一拟合；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 的多尺度试验与超参迁移](../../../../books/part-04-training-system/28-pretraining.md#scaling-law-pilot-也是有预算的实验调度) |
| [L²M](https://arxiv.org/abs/2503.04725v1) | 2025-03-07 | 用两段文本共享的信息量给可表示历史依赖设必要状态容量条件，区分固定状态与显式历史；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 容量与读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)，仅采用必要条件，已独立写后复核 |
| [LoLCATs v3](https://arxiv.org/html/2410.10254v3#A2.SS5.SSS2) | 2025-03-07 | 重要修订：补混合层对照与线性化数据/长检索的失败样本，相对 [v2](https://arxiv.org/html/2410.10254v2) 不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的混合显式状态](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史)和按实际依赖测试 |
| [Helix v2](https://arxiv.org/html/2406.01566v2#S6.SS9) | 2025-03-07 | 重要修订：相对 [v1](https://arxiv.org/html/2406.01566v1) 增加 placement 质量与求解时间的对照，说明找到可行解和证实最优所费时间不同；不重复评分 | 深入完成 | 仅报告：Ch56 的配置搜索边界不变，限原实例的 solver 结果 |
| [HELMET v3](https://arxiv.org/html/2410.02694v3#A1.SS1) | 2025-03-07 | 重要修订：相对 [v2](https://arxiv.org/html/2410.02694v2) 补 128K 跨评测的 11 模型并列名次，显示报告排序随评测协议改变；不重复评分 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 的有效利用](../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) |
| [Swift v2](https://arxiv.org/html/2410.06916v2#A4.SS4) | 2025-03-07 | 重要修订：相对 [v1](https://arxiv.org/html/2410.06916v1) 增加相近搜索预算下的 Self-SD 对照，暴露搜索用时和稳态 decode 收益不能混算；不重复评分 | 深入完成 | 仅报告：Ch48 的成本分账不变，不改验证机制或推广搜索配置 |
| [DiffPO](https://arxiv.org/abs/2503.04240v1) | 2025-03-07 | 另训编辑器在基础 AR 生成后成块并行改写，将偏好适配移到第二条生成路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 有限块生成对照，不把后置改写当分布保持或净加速 |
| [Dedicated Feedback and Edit Models](https://arxiv.org/abs/2503.04378v1) | 2025-03-07 | 将开放题中的反馈、修订和排序分成不同学习/执行接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 保留受测主模型、指标反侧和全费用，不引入固定分工默认值 |
| [AB-MCTS](https://arxiv.org/abs/2503.04412v1) | 2025-03-07 | 把生成新分支纳入与继续改旧分支同一后验动作空间，用工具得分自适应分配控制；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch79 搜索预算与独立验收已分开，具体先验和排名只在作者场景中有效 |

## 4. 证据与知识整合

### [FlexInfer](https://arxiv.org/abs/2503.03777v1)

[精确 v1 §3–4](https://arxiv.org/html/2503.03777v1#S3)在 llama.cpp 的 CPU 推理中用 Direct I/O 读未驻留权重，先按预算静态选择保留的 tensor，预读线程在有限窗口内把其余权重读入，计算用完即释放。把整层优先保留改成每层留部分 tensor，减少每层 I/O 压力的凹凸与两条线程互等。固定总驻留字节并不保证同样的等待分布。这里是 SSD/host 内存相关路径，不是 GPU 页锁、HBM 或 KV Cache 专属机制。

Fig.4–5 在装有 512GB 主存的 AMD 7995WX Ubuntu 主机上用 cgroups/taskset 限制实际可用内存与 CPU。Fig.4 比 mmap、同步大块读及预取；不同限额从严重 I/O stall 到放得下更多权重，不能将最大倍率全部归给锁定。Fig.5 单比保留策略，最小内存点收益较小；两种 GQA 模型在多数组合与 Attn-first 选相同权重。这里只比较 CPU/SSD 上指定模型受限 decode 的吞吐，不采用论文头条倍率、不外推到 GPU Serving、并发或 SLO。

Ch54 [Storage 成为显式权重层级](../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级) 已区分工作集能否常驻与实际权重补给。FlexInfer 的每层均摊是一种具体的 CPU/SSD 配置选择，不改章节里的 GPU/存储验收边界；留日报作为对照。

### [Not-Just-Scaling Laws](https://arxiv.org/abs/2503.03862v1)

精确 [v1 §3–5、Table 2](https://arxiv.org/html/2503.03862v1#S4)以 92 个开源底座为观测样本，用同类树模型、调参流程和随机切分比较二变量与全特征预测器。后者除架构和公开训练数据统计外，还包含各模型训练后以约 5,000–10,000 次无上下文生成统计的输出指纹，因此不是只凭训练前设计就能预测。Lambada 0-shot 的 MAE 9.51%→6.85% 是准确率预测误差的相对降低，MathQA 约 3% 对应 Brier 分数预测误差；ANLI 的全特征仍不及训练集 median 基线。二变量树也不是经典 power law。切分与多次 seed 不证模型家族外外推或因果，生成指纹及 fit 都有成本。

Ch7 已要求将架构、数据、优化配方作为 scaling regime，不能用预训练 loss 替独立能力评测。本例只给预测误差需分配方衡量的观察，不授权写具体因果排名或重新定义 scaling。

### [A Little Depth Goes a Long Way](https://arxiv.org/abs/2503.03961v1)

精确 [v1 §2、4–7、附录 C](https://arxiv.org/html/2503.03961v1#S4)用 averaging-hard attention 和 masked pre-norm 的统一理论模型构造关联组合树。因果的正则语言识别在终止位置读出；图连通另需双向 heads、邻接矩阵输入、`n³` 项工作区。允许长度有固定上限时，正文给出常深度可实现的正例；负面结论约束的是相应模型下 L-uniformity、多项式宽度的固定层，以及固定深度加 `O(log n)` CoT 的 `TC^0` 表达范围。任务分离还依赖所述复杂度假设，不能套给所有更长 CoT、数值精度或现有 causal LLM。

A5 人工状态跟踪测试对固定宽度改深度、固定深度改宽度作两条系列，训练长度至 1024；95% accuracy 按位置取最大合格长度，再在同一配置取最好 seed。因此实验支持「深度影响有限状态组合的有效长度」的局部观察，不证明学得与理论构造同一算法，不推出通用数学推理的深度法则或相同墙钟效率。

与直接 owner [Ch17 理论可表达性与实际工作空间](../../../../books/part-02-model/17-transformer-layer.md#理论可表达性与实际工作空间) 比差：现文已要求声明算子、精度、uniformity、输入表示与 padding 成本，并分离构造、训练和部署。从有限 A5 行为量测到机制证据另见 [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)。本例的有限状态和图构造留日报，不改任何通用架构规则。

### [Speculative MoE](https://arxiv.org/abs/2503.04398v1)

[精确 v1 §3、§4 和附录 B](https://arxiv.org/html/2503.04398v1#S3) 把 token 到设备的表和专家的离线分组分开。先按 token ID / 先前激活的专家簇预测本层放置，通过带重排的 reduce-scatter 使 token 更可能与目标专家共置；EP 并不拿预测结果替掉本层 gate。预测 miss 仍由实际激活的专家经 dispatch/combine 执行与归约；恢复顺序要保全 token 与置换映射，接收端传一次 activation 也不等于少执行一个被选专家。这个机制保持逻辑模型路由，不证明不同归约顺序逐 bit 一致；查表、离线 profile、重排、填充与实际远端传输都计费。

§5.1–5.5 用 DeepSeek-V2 / Mixtral-8x7B 在两种单机 8 卡拓扑测试，从生产 trace 重采样 prompt/生成长度。Fig.4 中开启 token shuffle 后吞吐方向改善，增加离线专家分组对 8 专家 Mixtral 的附加收益小于 DeepSeek-V2；不能把全系统差额都归于分组，系统也改了通信包与去重。TTFT/TPOT/p90-TBT 三门槛分别来自最轻输入负载的延迟乘五，不是实际业务 SLO。§5.1 慢机叙述与表和 §5.4 的机器编号口径冲突，不使用对应的数值倍率，不外推跨节点、量化或任意请求混合。Ch56 [MoE 预测性工作集](../../../../books/part-05-inference-system/56-inference-scheduling.md#moe-调度从事后搬运到预测性-working-set-control) 已区分预测与实际执行；具体 shuffle 实证留日报。

### [L1](https://arxiv.org/abs/2503.04697v1)

精确 [v1 §3–5、附录 A.2](https://arxiv.org/html/2503.04697v1#S3)先用 exact 目标训练；Max 对最大长度提示，把正确答案的奖励乘以有截断的线性项，目标长度处乘 0.5，轻度超长的正确答案还能得分。DeepScaleR-1.5B 初始模型已做过 RL；LCPO 上下文训练上限 4K、测试上限 8K，而 512–3600 是请求指定的目标生成长度。Fig.2 在论文数学任务的 512 和 1024 目标档，比 S1 在 Agentica-24K 上的 budget forcing 得到约高 20–25 个百分点的题目准确率；L1-Exact 对不设长度目标的同源 Agentica-4K 则略退，主要在 AIME。Fig.5 是带符号的平均长度偏差（正负可抵消），MMLU 等域外高档更大，不替逐请求越限、准确率、硬上限或 p99 签字。

训练的长度权重属于 Ch33 的奖励契约，最大输出、请求停止和 SLO 属于推理执行。此例不提供硬上限的替代，也没有新机制足以改这项分工；仅报告 length-conditioned reward 的局部效果。

### [Predictable Scale Part I](https://arxiv.org/abs/2503.04715v1)

[精确 v1 §3.2、§4.1–4.2 与 §5](https://arxiv.org/html/2503.04715v1#S4) 对固定非 embedding 参数量、训练 token 数、优化器、上下文与 LR 日程的训练，用网格上的 LR 峰值和 token batch 取低 loss 区间，再以 log-linear 拟合跨尺度值。近最优平台是测得的局部表面，不是训练参数或全部超参数上的凸性定理；把 LR 末值从峰值的比例改为固定绝对值也会移动这个工作点。

Fig. 3 的训练/验证最低点在该网格一致，loss 数值不同；不能用该代理替代其它数据配方或任务行为。§4.2.4 的 1B 参数/100B token 是训练规模留出点，Fig. 1 对应 120 个实跑设置；该拟合比所列基线更接近实测最低 loss，只是对受测网格的比较，不是未知全局最优。§5 的低 D/N MoE 与数据切片中，其它外推规则可能给出数值不合理甚至不稳定的配置，不能拿受测成功推普适。搜网格、失败与墙钟不由拟合缩短。Ch28 已要求版本化超参配方、留出检验及失配时重跑小网格；日内保留对固定末 LR 的敏感性，不添加默认公式。

### [FuseChat-3.0](https://arxiv.org/abs/2503.04222v1)

[v1 §3–5](https://arxiv.org/html/2503.04222v1#S3) 用四个主要来源模型生成候选，数学还额外纳入 Llama-3.1-405B-Instruct 和 Qwen-2.5-Math-72B-Instruct。指令按偏好评分；数学查终答并用 RM 排序；代码做静态检查和测试再结合评分。SFT 先让目标模型接触筛出的生成分布，DPO 再从同一来源模型选同题正负样本，减少把教师身份当偏好捷径的机会，不保证消除了风格和裁判偏差。代码所有生成都未通过的题不强行造正例，中文只用 Qwen-2.5-72B-Instruct，因缺适用评分器只进入 SFT。LN-DPO 除以各自回答长度的是 policy/reference 的 log-ratio 项，不是去掉 reference，也不是推理时控制输出长度。

Table 3 中整体平均改善不代表逐任务改善，Llama-3.1-8B 的 GPQA 从 SFT 到完整配方下降；Fig. 4 在该目标基座上比较 LN-DPO 与 vanilla，未单独隔离同源采对与跨教师采对的因果。生成、评分、判题与两阶段训练的预算都应计入。现有 Ch34 把偏好对构成与 loss 分开解释，这里仅保留这种筛选配方和局部对照，不引入通用数据默认值。

### [ADOR](https://arxiv.org/abs/2503.04253v1)

[v1 §IV–VI](https://arxiv.org/html/2503.04253v1#S4) 将窄 GEMV 的 MAC tree 和大矩阵的 systolic array 配在同一设计中，计算阵列异构并不会自动消除互扰：小批 decode 的 attention 让 MAC tree 占据 DRAM 带宽时，阵列只有在所需 K/V 由片上全局存储供给时才能无该项争用重叠，否则就等。高并行工作负载再按编译分工让两种单元一起做矩阵计算。共享存储与链路、片上面积、编译与调度都要计费，不能把替换 collective 名称当成自动复用相同布局。

§V-D 用 Poisson 到达和 Hugging Face 长度样本在模拟器复建请求，§VI 的 LLaMA3 8B/70B 与 A100/LLMCompass 比较包含不同阵列、片上资源和 P2P 配置，面积也是估算；不是量产芯片实测。Fig. 15 中 batch 16 时模拟表现与 A100 接近，批增大后模拟 TBT 相对改善；这不是同硬件隔离单因果。Table III 的 lane count 与 §VI-A 的叙述口径并不一致，正文也未给足实际生产验收条件，故不采用倍率。与 Ch55 的干扰及资源解耦分支相容，仅把此例留作同设备资源争用对照。

### [L²M](https://arxiv.org/abs/2503.04725v1)

[精确 v1 §4.3–4.4、§5、§6 与附录 C](https://arxiv.org/html/2503.04725v1#S5) 区分成对 token 的统计依赖与过去/未来整段的共享信息。把序列从中间分开，模型若只能通过有限精度的历史状态和边界处当前 token 传递过去信息，数据处理不等式将它能表达的两段互信息上界限制在这个通道的容量内。若要求一系列模型在增长的长度上匹配数据的整段互信息，历史状态容量不能比它增长得更慢。这是对应目标下的必要条件，不证明只要增加 KV 或递推状态就能学会或完成检索，也不直接给出 HBM 字节预算。稠密注意力的历史 K/V 随长度增长，固定模型的纯递推状态不会；混合注意力或可访问外部历史时，需重新数实际读得到的状态，不按架构标签推断。

PG19 和 Wikipedia 的文本互信息是模型辅助估计，不是直接得到的语言统计真值；两点依赖同形的合成高斯族可有不同的整段信息增长。Fig. 4 在可求真条件分布的合成数据上按位置和总长度比较 KL，Fig. 5 在训练序列为 4,096 token 的 PG19 上比较位置 NLL，不能把后者等同于绝对 KL 或通用任务准确率。GPT2-125M 与 Mamba-130M 早段相近、后段出现差距，较大的 Mamba-790M 到后段可与 GPT2-Medium 接近；原文没有给出等运行成本下的架构胜负。Ch22 已区分压缩状态、回读显式历史与任务验收；这次只补必要容量条件的明确目标和有限精度边界并通过独立写后复核，不采固定通用指数。

### [LoLCATs v3](https://arxiv.org/html/2410.10254v3#A2.SS5.SSS2)

[官方 03-07 榜](https://web.archive.org/web/20250307030741id_/https://arxiv.org/list/cs/new)列这次 Replacement；[v2](https://arxiv.org/html/2410.10254v2) 已有 softmax 输出匹配后用 LoRA 修正的两阶段方法，不能把它计为今天新增。对比两版附录标题及 [v3 附录 B.2、B.5.2](https://arxiv.org/html/2410.10254v3#A2.SS2)，这次新增两类反侧。Table 12 的 Llama 3 8B 保留前 16 层全注意力、末 16 层线性化，使用仅做输出迁移且 token 数减半的配方，MMLU 回到更接近原模型；不同配方同时改变保留层、训练阶段和数据量，不能把差额全部归因给某层。仍保留全注意力的层仍需保存其显式历史，没有免费把整个模型变成固定大小状态。

Table 21 在 8,192 token 人工 passkey 中按位置十分位分桶；只将普通 Alpaca 样本拼到这个长度来线性化，在此设置下各桶均失败；改用同类合成检索样本，两阶段适配后在同任务各桶恢复。在 Fig. 11 的 10,240 档，该线性化配方不能回取，不把恢复外推到更长长度、异任务或一般自然文档。数据构造、重新训练、历史状态和新增任务回归都计费。独立对读确认 Ch22 已要求分开拼接长度、训练实际依赖与读取范围，且已有全 Attention/递推状态混合的边界；此实证留日报。

### [Helix v2](https://arxiv.org/html/2406.01566v2#S6.SS9)

[v1 §3.2–3.4、§5.7–5.8](https://arxiv.org/html/2406.01566v1#S3) 已有 max-flow 目标、整数层放置、启发式起点、LP 取整风险与拥塞案例，不把这些算作本窗新增。[本窗 v2 §6.9 Fig.12](https://arxiv.org/html/2406.01566v2#S6.SS9) 新测规划时长：对 LLaMA 30B、4 张 L4 和 6 张 T4 的拟服务集群，Gurobi 在不到 5 分钟时找到了后来被证实最优的解，但超过 1 小时才确认最优；求解主机 CPU 与线程数未披露。前一个时刻不能预知后来的最优证书，适合记录当前可行目标、上界和剩余 gap 再考虑是否早停，不可按 5 分钟通用承诺。已有 LP 反侧仍成立：取整可使边从有效变无效，原松弛流量不能直接执行。该实验没有证明生产 topology 的真实可交付率或尾时延，profile、求解、部署与实测回归都计费。Ch56 [配置搜索](../../../../books/part-05-inference-system/56-inference-scheduling.md#从逐配置压测到校准后的配置搜索) 已把候选搜索与实测验收分开；这次仅保留求解器具体反例，不引入提前停止默认阈值。

### [HELMET v3](https://arxiv.org/html/2410.02694v3#A1.SS1)

[v2 A.1 Tables 5–8](https://arxiv.org/html/2410.02694v2#A1.SS1) 已有七类任务、128K 跨榜结果、∞Bench 重跑及 0/2-shot 消融；不算本窗新增，模型计数扩大也不独立支持更强的结论。[v3 A.1 Table 9](https://arxiv.org/html/2410.02694v3#A1.SS1) 新给 11 个共同模型的并列排名：Llama-3.2-3B-Instruct 在该组排名 HELMET 第 5、∞Bench 第 8。两个榜同时改了任务、提示和评价，分数不是同一量表，不能单归因于示范。此前的 0/2-shot 消融也是局部且非单调；v3 Table 8 中 GPT-4o-05 的 JSON KV 是反例。没有以大规模独立人评建立真实排名，也未证明某个模板修复所有长输入退化。Ch22 已把接收长度、有效使用、任务质量与运行容量分开；此处只保留新增排名对照。

### [Swift v2](https://arxiv.org/html/2410.06916v2#A4.SS4)

[v1](https://arxiv.org/html/2410.06916v1) 已有同骨干跳层、在线随机搜索及阶段性的 Bayesian 搜索，也已经由全模型验证。新增 [v2 D.4 Table 12](https://arxiv.org/html/2410.06916v2#A4.SS4) 分别报告优化耗时与 greedy 生成加速：在 LLaMA-2-13B、CNN/DM、batch 1 的测试，Swift 的调优时间低于 Self-SD，表内生成速度读数更高。预算相近而不完全相同；把 Self-SD 每次搜索的数据缩到一条、8 token 后仍不是同一工作量，也不能把全差额归给换 verifier 或只看接受率。表注未明确逐行倍率是否排除优化时间，本文不采用具体倍率，不用它推算冷启动或跨请求的回本点。Ch48 已区分 [验证分权](../../../../books/part-05-inference-system/48-speculative-decoding.md#草稿模型和目标模型) 与 [真实成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本)，只留计费口径和有限对照。

### [DiffPO](https://arxiv.org/abs/2503.04240v1)

[v1 §2.3–2.5、§3.1–3.3、Tables 1–3](https://arxiv.org/html/2503.04240v1#S2)先在同问的多基础回答上用 ArmoRM 排序，构成偏好轨迹；AR loss 保持编辑器建模能力，consistency loss 为不同质量条件对齐高分目标。推理仍先从原模型生成一个答复，再由独立编辑器按块改写；块内并行、块间仍顺序，并非取消原 AR 生成。Table 3 中完整编辑的 AlpacaEval 2 长度控制分更高，计时也更高；该实验不是同 SLO 的服务比较。Table 2 的 Qwen2.5-7B-Instruct 加 DiffPO-2B 后，MT-Bench 第一轮 7.11→7.01、均分 7.03→6.67，不能外推为逐模型或逐题改善。只留受控类人偏好评价；对齐轨迹制备、另外驻留的编辑器及两段推理都付费。Ch24 的 AR/块生成边界不变：原生成分布已被改写，不作为精确投机验证。

### [Dedicated Feedback and Edit Models](https://arxiv.org/abs/2503.04378v1)

[v1 §2–5、§6 与 Table 4](https://arxiv.org/html/2503.04378v1#S3)把针对初答的文本建议和依据建议的修订分开标注，再用专门 SFT 模型产意见/改答，并对 editor 另加 RL 分支。推理可分别增加初答、有效反馈和编辑候选，最后以 RM 排序；三个预算不能互换。Table 4 比较同为无 RL 的两行：无反馈直接编辑的 AlpacaEval 2 LC 为 67.4，高于有反馈的 64.4；Arena Hard 却更低（84.5 对 86.4）。同初答模型、同一指标的评审协议不变，但反馈输入、编辑提示和输出长度有区别，不能推每个任务都应专训两模型，或由文字长度推实际低延迟。反馈数据、过滤和重复编辑、排序及最终任务核验都计费。Ch80 [反馈来源与可见信息](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息)已分输入、诊断/编辑与最终验收，保留此处的评价反侧，不新增固定流程。

### [AB-MCTS](https://arxiv.org/abs/2503.04412v1)

[v1 §3–4、§5.1–5.2](https://arxiv.org/html/2503.04412v1#S3)将扩宽和加深都作为选择，但两种算法分组不同。AB-MCTS-M 把 GEN（生成新子节点）与已存在子节点并列后用后验抽样选择；AB-MCTS-A 先在 GEN 与聚合动作 CONT 间抽样，选到 CONT 后才在已有子节点间再选。外部反馈既影响预算分配，也供后续修订，但最终验收仍由保留测试负责。A 的 Beta 分支把连续的 `[0,1]` 得分放进通常用于 Bernoulli 的参数更新，这是实用近似，非已证后验校准或有限预算全局最优。

Fig. 4 Code Contest 用公开测试给节点打分、隐藏测试验最终选出的一条；预算是完整解的 API 调用次数，GPT-4o 上限 128、DeepSeek-V3 上限 512，不能把两种模型的最终点直接互比。Fig. 5 只含三个低复杂度 MLE-Bench 任务；Random Acts of Pizza 上 AB-MCTS-M 最后略落后 repeated sampling。还应计外部测试/执行、后验拟合与选择、实际 token 和端到端时间；等调用不等同等成本或生产完成率。Ch79 [有限预算下的扩树](../../../../books/part-07-agent/79-planning.md#rollout-预算应投向边际信息而不是均匀扩树)和最终验收分责适用，本窗保存 GEN 的具体候选形式与观察，不批准通用优先级。

## 5. 缺口与下一步

**本窗终态保留项：** Google Research、Z.ai、百度文心、MiniMax 未取得同窗的可核历史目录或具名原文，恢复条件见[机构停止点](../_sources/daily-20250308/DISCOVERY.md#四个机构来源的历史限制)。Meta AI Blog p6 与 OpenReview 的 workshop 记录触发验证，不绕过；有可读且带历史日期的原件才重开相应记录。腾讯混元按用户停查，仅待重新授权。以上缺口不用于正面证据、Books 写入或「无遗漏」断言。未使用 Catchup，未移动任何原候选日期。

## 6. 复核

复核者：Darwin（首批准入）、Dirac（候选证据与 Books）；二者均非报告作者。
结论：通过

[最终独立记录](../_sources/daily-20250308/INDEPENDENT.md#03-08-最终日级独立签署)核实 16 项的公告日、证据、Books 处置及 L²M 实际正文；候选修正、4 项具名修订排除、2 项 Moonshot 代码变动排除与分层样本均已复核。验收限本窗约定范围，七个外部限制仅按 §5 隔离。V3 格式与一致性另经机器检查。
