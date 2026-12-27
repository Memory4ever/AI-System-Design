# 第70章 Cost

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-COST`
**Legacy Chapter:** Ch66
**Status:** 本版定稿

**Roadmap Intent:** GPU 成本、推理成本、训练成本和平台 ROI。

## 本章要回答的问题

AI 成本为什么不能只看 GPU 采购价或利用率？如何把训练、推理、闲置、失败和平台开销归因到有效结果？降低单 token 成本为什么可能让总成本上升？

本章的核心判断是：**AI cost 是资源在时间上的占用与机会成本，必须在质量、可靠性和 SLO 约束下按可归属结果计算；脱离 outcome 的利用率或单价会驱动错误优化。**

第67～69章给出观测与执行证据，本章先把它们转换为同一口径的账本，再判断一次训练或一次合格请求的代价。之后才比较共享分摊、容量和能源控制：能测到用量，不等于已有唯一公平价格；局部便宜，也不等于完整生命周期值得替换。

## 资源时间是共同底座

基础归因可写为：

```text
resource_cost
= Σ(resource_time_i × effective_rate_i)

effective_rate
= acquisition_or_cloud_rate
 + power/cooling/network/storage
 + operations and reserved-capacity effects
```

共享设备、预留实例和自建集群没有天然“正确单价”。平台应记录采用的 rate model 与时间窗口，避免财务口径和工程口径暗中不同。

上式各项要先折成同一种资源时间单位的价格，例如元/GPU·小时；按流量计价的网络不能把元/GB原数直接加进来。资源时间乘价格得到货币成本，功率对时间积分得到能量，再乘电价才是电费；已包含在租赁价里的电力不能重复结算。

回到 R2 小流量窗口。若两方案都尝试 `100` 个符合入口条件的请求，原方案总成本 `100` 单位，`95` 个达到已声明的质量与 SLO；新方案总成本 `90`，但只有 `80` 个合格。那么每尝试请求虽从 `1` 降为 `0.9`，每合格结果却从 `100/95≈1.05` 增为 `90/80=1.125`。失败、重试与共享成本不能从分子移走；质量观测缺失也不能直接当合格。这个算例只说明口径，线上仍应同窗对照两种流量并由发布责任人裁决。

若只知道单 token 价格降了两成，连分子变小都还不能断言。暂不计固定费用，每个入口请求的总计费长度若连重试一起增加四分之一，`0.8 × 1.25 = 1`，原来的折扣刚好用完。合格率再下降，每个合格结果就更贵；还要摊入新增训练、验证与闲置成本时，分界线会再变。

若先看在线决策，用这个例子接[推理成本](#推理成本)、[有效利用率](#利用率与有效利用率)和[共享分摊](#showbackchargeback-与公平)；训练估算和不同资源定价分别回看。共享分摊要解释「按什么政策记给哪个租户」，不从某个 trace 推导唯一价格。

## 训练成本

一次训练的成本不只包含成功 run：

下面每项表示换算后的费用，不是把FLOPs、I/O字节和等待秒数直接相加；尚无价格时，应分别报告这些原始量。

```text
training_cost
= useful_compute
 + data preparation
 + checkpoint I/O
 + communication overhead
 + failed/retried work
 + idle gang time
 + evaluation
```

提高 checkpoint 频率增加 I/O，却减少故障后重算；更大 batch 可能提高吞吐，却改变 optimization 与模型质量。成本优化不能越过 Part IV 的训练语义。

更有意义的指标是“达到目标质量的总成本”，而非单 step 最便宜：

```text
cost_to_quality_target
= total experiment family cost until accepted evidence
```

后训练账本还应把共享阶段与分支费用分开：同一 pretraining/midtraining 可供多个 Think/Instruct 产物复用，不能各自重复计全额，也不能只报告最终成功分支而隐藏开发试验、数据生成与失败运行。在线 RL 则要把 rollout generator 与 trainer 分别计量；长回答使 trainer 等待时，低功率不表示整个训练便宜。[Olmo3 的生命周期账本](https://arxiv.org/html/2605.01158v1)给出这一反侧，但 generation 近似功率、实测 GPU 功率、IT multiplier/PUE 与碳水地域系数不是同一证据层，作者比例不应变成行业常数。测量窗口、共享分摊和估算假设增加维护成本；上游账本或系数不可得时逐项标 unknown，保留窄口径 final-run 与 marginal 成本，不拼出精确生命周期总数。<!-- source-family:SF-2026-ARXIV-2605-01158 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-23546:start -->
同一份训练搬到两张卡，每张平均功率不变，用时降到单卡的六成，设备电量反而是原来的 `2 × 0.6 = 1.2` 倍。平均功率也变了，就要把各设备在同一窗口的功率积分相加。参数量不描述搬运，GPU 小时又没有说明工作点；要解释为什么时间未减半，还须看访存与并行效率。

[一项微调研究](https://arxiv.org/html/2606.23546v1#S3)用计算量、访存代理量和实测加速比推得的效率项拟合能耗，把利用率变化与模型规模分开。作者改变 BERT 类模型的深度和宽度等条件，在剔除预热与收尾的训练区间对齐遥测，报告五个 epoch 的均值。它适合给候选配置排测量优先级，不是逐内核归因；大型公开模型只作趋势对照，不能直接给解码器预训练、MoE、长上下文或流水并行定价。真要选方案，仍须在目标设备上量到同一质量门槛的端到端时间和能耗。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-23546:end -->

### 成本分母要覆盖优化链，而不只看最终服务

蒸馏后的 student serving 可能更省电，但 teacher generation、logit/materialization、student training 与 evaluation 已在
上线前支付资源。如果只比较 student 单次请求，就会把成本转移误写成节能。Cost owner 应以同一 workload 和寿命假设记录
完整 distillation lifecycle，并分别报告一次性与随请求增长的成本。它增加计量与摊销假设；teacher 产物可跨多个 student
复用时必须声明分摊方式。lifetime、allocation 或 reuse 假设失效，或 upstream cost 无法取得时，lifecycle total 应标为
Unknown 并分项报告，不能用缺失项补成一个精确总数；若问题明确限定为已经部署、上游投入已成为 sunk cost 的 student，
marginal per-request serving cost 仍是合法的共存基线。现有证据限作者模型、任务和能耗仪器，不能外推为所有蒸馏都节能。

一个明确的摊销例子是：替换方案先付100元，每个后续合格请求相对原服务节省0.002元，忽略折现和其它差额时，至少5万次请求才收回固定投入。若任务在1万次请求后结束，单位调用更便宜仍不足抵消投入；若质量降低使重试增加，分母和每次实际节省还须重新计算。这是决策算例，不是任何论文的部署收益。

<!-- source-family:SF-2026-ARXIV-2605-13981 -->

模型替换的固定投入还可推迟到运行流中确已出现可重复任务时：wrapper先收集请求/响应、提出任务，再搜索较小模型并蒸馏，用户接受后切换后续调用。[Poodle](https://arxiv.org/html/2512.05525v1#S3)把任务识别、候选资格与费用回收分成阶段，不让较低单价自行授权替换。有限IMDB示例的开发价/5000请求切换是模型假定，student准确率低于原模型；不同batch/长度的GPU计时不授同质量单次加速，十模型小样本搜索亦不证明百万模型规模。须保存任务/数据分布、质量阈值、接受与切换版本，并把收数、全部search/FT、双跑和迁移纳入摊销；原便宜服务会延长break-even。持续监控/energy优化仍是未来项，不冒已实现漂移保护。样本、质量或预计寿命失配时保原调用与显式重新验收，不由JIT名称或低推理价批准无损、净节能和生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-05525 -->

### Adaptation 不是单一路径，而是受预算约束的组合决策

当一个任务只允许 full fine-tuning，先选方法再核算成本是合理的；随着 SFT、PEFT、retrieval-augmented
in-context learning 与组合策略同时可用，训练开销、在线检索开销和可达到质量已经不能用同一单位直接比较。
更稳健的顺序是先冻结决策合同，再让预测模型提出候选：

```text
task and quality target
+ data access / freshness boundary
+ model and hardware revision
+ training, retrieval and serving price model
+ evaluation contract
→ propose an adaptation portfolio
→ measure candidate quality and realized resource use
→ select, reject or fall back
```

<!-- semantic-body-binding:SF-2025-COSMOS-ADAPTATION:start -->
Quality/cost predictor 只拥有 proposal，不拥有最终选择真值。真实 Evaluation 与已经发生的资源账本仍是
decision owner：预测超出校准分布、价格或 workload 发生漂移、失败 run 无法归因时，应回退直接 measurement，
而不是把预测节省写成生产事实。
<!-- semantic-body-binding:SF-2025-COSMOS-ADAPTATION:end -->

联合预测可以减少无效 sweep，却新增 predictor calibration、价格漂移、failed-run attribution 与比较口径
不一致。任务稳定、可选路径少或 measurement 很便宜时，直接执行一个已验证方法仍更简单。作者在 11 个 NLP
classification tasks、给定模型 roster 与 A100 条件下的结果只证明该 proposal path 可行，不证明生产 workload
或未来价格下仍能选中最优策略。

## 推理成本

在线成本应绑定 workload：

```text
cost_per_request
= allocated resource cost / completed requests

cost_per_output_token
= allocated resource cost / generated output tokens

cost_per_good_request
= total serving cost / requests meeting quality and SLO
```

只看 output token 会忽略 Prefill；只看 request 会忽略长度。应同时保留 prompt/output lengths、cache hit、model/quantization、hardware、concurrency 与 SLO。

### Agent Trajectory 的 Token 数必须折算为 State-dependent Work

Tool-integrated reasoning 会在每次 tool pause 后携带更长 Context 继续执行；若 KV 不能跨 round 复用，历史 token
会重复 Prefill，之后每个 Decode token 又在更长 KV 上工作。因此“总输入+输出 token”不能表示实际计算：

```text
per-round accounting:
  context work = newly prefetched or recomputed context work
  decode attention proxy = decode tokens × active KV length
  elapsed-time components = tool / network / idle / coordination time
```

这是逐轮分项账本，不是把工作量、Token交互计数和秒数直接相加。各项须先经对应执行模型换成同单位的work proxy或货币成本；有重叠的elapsed-time也不能直接相加当作端到端时延。随历史增长的乘积主要描述full-history Attention读取压力，不包含全部投影/FFN计算，窗口、稀疏或recurrent路径还须换用实际状态访问量。

Prefill Token Equivalents 可以作为 analytical proxy，把 Context growth、cache reuse 与 tool schedule 统一到近似
work unit；但系数依赖 model、hardware、precision、batch/concurrency、kernel、KV policy 和 lengths，不能当 latency
或账单真值。短单轮、稳定 cache hit 或直接测量完备时，普通 token/accelerator-time 指标仍合理。平台应并列保存
proxy、measured device time、wall-clock、tool cost 与 SLO，而不是用一个静态系数覆盖它们。

Cache还会改变遥测字段的含义，而不只改变实际执行量。同一API的“输入”可能仅指新增未缓存tokens，另将cache creation与cache read分列；另一日志却可能给每轮完整逻辑输入，还有工具只能从可见文字重新估token。比较前必须先保存字段定义、是否互斥、tokenizer与模型/调用、缓存策略和测量窗口，再分别核逻辑输入、实际重算/驻留及按原价模型产生的账单，不能把一个较小的new-input字段直接放进另一系统的total-input列。

[一项多位置代码修复研究](https://arxiv.org/html/2511.11012v1#S4.SS8)给出这种反侧：失败轨迹的新增输入可以更少，而cache写入、读取和输出反而更多，因此单字段下降并不证明失败更便宜。Cache读取也不等于重新执行全部Prefill，字段总和不自动成为GPU工作或总费用；应把所有成功/失败attempt、cache读写与保留、工具/编译/测试、等待和最终验收归到同一目标，另报通过既定质量条件的有效结果。原研究的字段和有限历史工作点不授权跨产品排名、通用失败倍率或生产预算；字段含糊、缺失或政策变化时，保各自窄口径与unknown，补同条件trace/资源实测，而不是用省略的缓存项或订阅价格拼出净省。
<!-- source-family:SF-2025-ARXIV-2511-11012 -->

如果整个 turn 只用同一模型配置且价目口径不变，上面的用量可以在汇总后按一张价表结算。引入 fallback 后，首选 A 可能已消耗输入，B 又重新读入上下文并完成输出。若两者费率不同，用会话默认价 A 或最终出答价 B 乘整轮 token，都会把一部分调用归错价。应在每次调用结束的回执中保留实际服务的模型配置和用量分项，再按相应费率汇总；计费名不能从最后一条回复倒推。[OpenAgentCore v0.26.0 的受限实现](https://github.com/MiniMax-AI/OpenAgentCore/pull/1077)按请求记录中的配置别名分账，预设及更新的成本限额还检查可达模型是否有价格；缺别名或某模型费率的记录可能按会话费率估计，而不是已知真实价格。更细的账本增加调用归属与价目维护；比较策略或决定硬限额时还应记录价目口径、显式区分估价和未知，并与供应商账单对账。这个版本只提供平台标价估算，不保证报价历史固定、用量无缺或成本不会超限。<!-- source-family:SF-2026-MINIMAX-OAC-ATTEMPT-COST -->

要把“低价值 token”变成可执行的省费动作，还须区分事后标注与当时可得信息：看完结局才识别的 detour 不能直接交给在线裁剪器；可见 reasoning 的重复或 padding 标签也只提出候选，应固定任务、原生 harness 与可恢复状态，删去指定历史 span 后继续运行，分别验任务成功、后续动作分布与完整账单。[受限 Agent 轨迹干预](https://arxiv.org/html/2611.07238v1#S4)中，某些时间点删减不降均值，另一些首轮删除明显退步；有限动作文本距离也不认证副作用等价。在线删除再重生成还新增 judge、重采样与恢复费用，删除比例不是净省金额，较短轨迹亦可能降低成功率。Provider 的缓存读写/新增输入与不可见 thought 应分别保留；信息可见性、质量或净预算不合时，继续原轨迹、硬预算与独立 goal 验收，不让事后“浪费”标签自行授权压缩或认定失败成本可免。<!-- source-family:SF-2026-ARXIV-2611-07238 -->

两套协作系统处理同一个问题，第二套少花一半时间。先看它是不是还在做同一份工作。若第二套直接省掉了复核者，这可能是任务流程的改进，也可能只是少查了一次错。要测这种改变，必须让两套系统各自产生调用和回答，再按同一质量要求计费。若要问的是同一批工作能否排得更快，就要固定已经发生的调用内容与必要依赖，只改变合法的放行时机或资源分配。

[MAServeBench的受限合同](https://arxiv.org/html/2610.40293v1#S3)还把重放分成两种：锁长度时，每次调用都使用原轨迹记录的完整输入，只把输出长度固定下来。模型仍自己选词，新生成的内容不替换后续调用的输入；锁 token 则把采样结果替换为原轨迹的 ID。前者可能换掉内容，后者连本次模型是否会答对都测不出来。两者都不能替代改动上下文或控制规则后的原生质量评测。应在固定arrivals、独立低载deadline与所有attempt分母上读goodput，包含drain；TPS变高仍可deadline goodput接近零，删合法barrier不同于删除真实数据依赖。所测vLLM/vLLM-Ascend、BF16/TP1/单exposed accelerator与有限Qwen/设备组合的paired blocks，只支持这些application/原生probe，30bindings不授所有workload，multi-replica/PD/HBF仍讨论假说。Trace capture/重放、初态恢复、tools/delay/queue与全部硬件测量都计费；语义工作、SLO或依赖身份不匹配时保原native端到端验收与独立serving基准，不以fixed replay排名、平均TPS或一组lengths批准协作任务更有效或生产SLO。<!-- source-family:SF-2026-ARXIV-2610-40293 -->

输出表示也会改变生成过程本身：把自由代码换成由固定runtime解释的短声明，省掉的是可见artifact，不保证省掉生成它之前的reasoning。应在相同任务与可观察语义条件下，分别核answer/reasoning/总token、首可见回答与完整生成时间，以及invalid后的全部validation/repair；可运行也不等内容正确。[受限动画格式对照](https://arxiv.org/html/2610.32129v1)中，部分模型为短声明多作推理，另一模型没有复现这种shift但推理原已占主导；关闭thinking虽快，质量却退步，不能把更短的invalid产物当等质量省费。陌生DSL、范例和表达能力仍是共同变化，未隔离唯一原因，也未验证训练熟悉后、streaming或缓存路径。文档/固定runtime维护、prompt处理、推理、回答、渲染和失败重试都进入成本；格式、质量或净收益不合时，保留熟悉的自由代码、已验runtime接口和原生成配置，不由短artifact、schema或一次valid签发更低成本与可靠性。
<!-- source-family:SF-2026-ARXIV-2610-32129 -->

[固定配置的局部decode能耗模型](https://arxiv.org/html/2610.28576v1#S3)还需把共享权重与私有历史分开计量：在dense、full-history前提下，令`T`为副本实际输出数、`S`为迭代数，则有效batch为`T/S`，而不是初始并发数；每输出的逻辑weight需求为`M_w/(T/S)`，KV需求为`K_KV×(按输出token加权的平均历史长度+1)`，其中`M_w`为权重逻辑bytes、`K_KV`为每历史token的KV逻辑bytes。两者与实际decode秒数/`T`可共同拟合GPU-board的局部能量响应，但logical bytes不是HBM实测量，拟合时间系数也不是独立测得的idle power。请求逐步离开时，应更新实际batch与token权重历史；跨model、precision、graph policy或topology要重验系数，MoE也不能把activated参数直接除以全batch。该模型不包含prefill、host或设施，采用已观察时间的局部预测不能冒充未执行配置的能耗、全服务节能或SLO保证；校准失效时仍回到同步实测与较粗资源分账。<!-- source-family:SF-2026-ARXIV-2610-28576 -->

把文字提示渲染进图像，会同时改变计费单位与输入表示，不能用省去的text tokens单独认证省费。应比较被删除的文字费用、增加的image tokens/面积或tile费用、真实output差额与渲染开销，再按相同quality/SLO人口计算有效成本；只有固定output与匹配价模型下，输入两项才可直接相减。[受限视觉提示实验](https://arxiv.org/html/2604.02492v1#S3)在部分schema任务获益，却在另一些模型增加费用，字符敏感代码、空间与非英语切片也退步；选择后的最佳font/color配置不成为通用recipe。价模型、rendering与图像预处理、decoder、失败/重试均须随cost point记录；低账单不等较低物理计算或内容无损。可读性、总费用或任务质量回归时，保留原text+image接口与完整计费，而不是由少输入tokens批准迁移。<!-- source-family:SF-2026-ARXIV-2604-02492 -->

先区分两种可能：图像使证据不可恢复，或证据虽可读，却让当前模型花更多 token 理解它。可以把同一图像转录回文字，再与图像直读和原文直读做成对比较。[受限光学压缩对照](https://arxiv.org/html/2611.30130v1#S3)中，Kimi-K3 在 QuALITY 上转录回读的推理长度接近原文，而图像直读更长；这排除了「不可恢复的信息损失足以解释全部增量」，并未证明 OCR 已保留全部语义或整条转录链更便宜。若先试图像、超预算再回文字，图像路径的已用 token 是沉没成本；按输入节省给它设上限只是止损线，线上还不知道两个分支各自剩余多少推理。论文的回退延迟由单并发实测流拼接，未计取消与重新发起，不能当成实际在线 SLO。输入、输出、质量和失败费用没有同负载对齐以前，保留直接文字路径。<!-- source-family:SF-2026-ARXIV-2611-30130 -->

长度成本实验还必须记录输出上限：设潜在完成长度为 L、cap 为 C，实际统计通常只见到 min(L,C)。大量回答触及 cap，说明该配置下的资源压力，却不能识别 cap 以外的完整尾分布或未截断分位数；这是对测量条件的工程解释，不是由固定 5k-token 实验取得的无限尾部结论。Native token accounting、开放模型采样温度与闭源默认配置也要分别保留，不能把不同 decoder 的计数直接合成统一长度策略。<!-- source-family:SF-2026-ARXIV-2601-08490 -->

提醒模型简短可以减少输出，却同时改变任务效用，不能只据 token 下降签发无损 mitigation。受限对照中某些模型的正常任务完整正确率明显下降，另一些没有同样退步；应共同验收 length/cap-hit、正常任务质量与实际资源时间。论文未测真实服务 latency、跨租户排队或生产 DoS，故这些仍需独立 workload 验收；效用退步或尾部不可见时，应保留硬预算、准入与原 decoder 配置，而不是把文字提醒当作资源隔离。

### Utilization 应由实际负载推出，而不是由计算器假定

把同一组 GPU 每小时的费用除以它们每小时满载产出的 token 数，得到每 token 的 GPU 成本。若费用固定、该吞吐确为同一负载的上限，这才是该项成本的下界。在容量规划早期、持续满载或批处理可任意排队时，这个旧口径仍有用。在线服务的 offered load 较低或到达呈 burst 时，固定填写 `100% utilization` 会把空闲资源时间从账本里消失，使同一硬件看起来拥有并不存在的低 token 成本。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-11690:start -->
成本模型应从到达率 `lambda`、服务时间分布和请求长度推导 in-flight concurrency，再用实测 batching、queue 与 device busy time 得到有效利用率。稳定区间可用 Little's Law 的 `L = lambda * W` 作为一致性检查，但它不是容量真值：接近饱和时，排队会抬高 `W`，不同 Prefill/Decode mix、cache hit 和 SLO admission 也会改变一次请求消耗的资源。于是 `hardware + model + precision + lambda + length/SLO distribution` 共同定义 cost point，而 utilization 是被观测和校准的结果，不是随意输入。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-11690:end -->

这会让自托管与 API 成本比较更诚实，却需要真实流量、尾延迟和 idle allocation 数据；用短 benchmark 外推全天流量仍可能误判。负载不稳定时应报告多档 arrival-rate curve、goodput 与置信区间，并保留 on-demand、共享池或批处理作为低利用率 fallback。任何特定模型、量化或硬件上的饱和收益都只是该 workload 的测量结果，不能取代重新校准。

### Agent 能耗的分母应是 Successful Goal

Per-token/per-request 适合单轮、边界明确的调用；Agent 为同一目标触发多次模型、tool、retry、idle 与失败 run 时，它们必须进入同一 goal lineage。Cost owner 记录所有资源事件，evaluation owner 版本化 success predicate，只有满足该谓词的 goal 才进入 `energy_per_successful_goal` 分母；失败成本不能被静默丢弃。

该口径更接近业务结果，却依赖有争议的成功定义、长尾 attribution 和跨系统计量；goal 无法稳定判定时，应并列报告 per-request、device time 与 failed-run cost。`arXiv:2605.22883v1` 的 §4 与 §8 只支持作者测量合同；§10.1 不证明该 evaluator 适用于所有 Agent、硬件或真实电力边界。

<!-- source-family:SF-2026-ARXIV-2605-22883 -->

在成本读口上，模型选择也可以先消费同任务的质量/能量 profile，而不让名称或 likes 代替实测：离线记录配置，再按在线短 slot 的累计能量与移动估计提出当前可选模型，选择其中质量较高者。[GUIDE 的受限分支](https://arxiv.org/html/2512.01099v1#S4)是 soft 预算选择，不是硬 admission；平均能量不能预留每次实际支出，在途并发、idle、空集等待与 profile 漂移还会使窗口越限。原全程 resident 与逐次 load/unload 是不同费用边界，selector 的毫秒耗时不等完整任务 latency；各任务质量量纲也不能直接合成通用 accuracy/J。Profile/模型/precision、计量边界、slot/EMA 和选择权限须共同保存，全部 profiling/驻留、计量/分类/等待、调用及独立质量/总能量回归都计费；支持、热/SLO 或净预算失配时，保直接测量、较保守固定模型/预算并交实际 scheduler 限流，不由表称 stayed-under 或 Pareto 名称批准逐请求 hard cap、全任务互益和最优服务。<!-- source-family:SF-2025-ARXIV-2512-01099 -->

分母明确后还需防止**只量 GPU、漏掉整机**。Agent 的工具等待和低并发阶段可能让 CPU、内存、主板与空闲基线占更大份额；把 GPU 遥测的 joules/token 直接当成完整服务能耗，会随工作流 phase 和批处理状态改变误差。测量应同步标记 load、prefill、decode、tool/idle 与成功/失败，分别保留 device 与 host 边界，再汇总到 goal lineage。整机计量增加时钟对齐和功率仪表成本，不能把 IPMI/NVML/RAPL 的估计视为外部电表真值；只比较同机 GPU kernel 时 device-only 仍可作局部指标。[单服务器实验](https://arxiv.org/html/2609.29707v1)展示这两种口径的差异，不支持跨硬件固定倍率。
<!-- source-family:SF-2026-ARXIV-2609-29707 -->

从整机扩到共享机房时，一次请求没有独立电表，但站点总表可以约束分摊。[OpenAI 的 2026 年 7 月生产样本](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf#page=7)先把一次用户交互的多条模型请求关联到各 engine-hour，再按未命中缓存的输入和生成 token 分摊测得的 GPU 电量；用当月站点 IT 总电量对账，纳入空闲、待修及 CPU、网络等成本。IT 电量乘 PUE 得到设施总用电；现场水耗用 IT 电量乘 WUE，电网间接水耗则用设施用电匹配所在电网与小时，不能重复计量。这个账本能呈现请求分布与长尾，但给出的是有代理假设的全成本分摊，不是新增一条请求的边际能耗。缺请求谱系、站点电表或区域强度时，保留可验证的分账；不要拿单个均值批准调度选择、跨站点固定费率或节能结论。<!-- source-family:SF-2026-OPENAI-INFERENCE-ENERGY-WATER -->

即使计量边界正确，短phase的归因还受三种异步节奏限制：sensor实际取得数据、driver发布缓存值、tool轮询读取。更频繁poll可能反复读同一值，reported power的延迟、上升/恢复与filter也会把邻phase混在一起；应先用有界负载刻画这些响应，再只在实际有稳态窗口时归因，过短region则保留较粗总量而不伪造kernel能耗。Counter可用时，邻接energy差除实际时间差提供该区间平均功率，不是恢复任意瞬时峰值的保证。[AMD GPU/APU的受限测量](https://arxiv.org/html/2604.06056v1#S3)支持这种cadence/attribution分账，APU共享rail还要求核CPU、memory与NIC边界；sensor表征、同步logging与校准都付费，字段/时钟或窗口不足时回退较长region与独立node/device总量，不把其HPL混精节能迁作LLM收益。<!-- source-family:SF-2026-ARXIV-2604-06056 -->

多卡推理的能耗估计还须把通信等待与传输写进执行图，而不把单GPU算子估计按卡数相加：在实际TP同步点、PP跨stage边界和特定DP汇聚处插入独立模块，离线重复采样rank先后/等待及传输，再以跨卡统计、结构与执行特征预测各模块并聚合。[PIE-P的受限分支](https://arxiv.org/html/2512.12801v1#S4)提供此经验测量接口，不使拟合权成为能量守恒或唯一因果分解；DP独立副本未必有其终局AllGather，overlap/事件树必须跟随真实runtime。外表systemenergy与NVML GPUenergy是不同量，输入还含已观察时间/遥测，不能把offline训练称为任意新配置无需运行/零测量费。应共同保存硬件/拓扑、执行图与等待采样、外表对时/量尺、特征producer和按run/变体/family划分，另验真实新配置。共享module的重复样本不等独立新硬件，留family误差也高于已见配置；不同最高可行batch的时间/能耗图不证明同质量SLO节能。全部外表/遥测、重复profile、树与regressor/特征取得及独立全系统回归均费；事件、测量粒度或校准不足时，保直接整机/device分项实测、较粗资源分账和原配置，不由低平均MAPE、GPU数或更快推理批准跨硬件、真实省电与设施碳收益。<!-- source-family:SF-2025-ARXIV-2512-12801 -->

限定 device 边界之后，能量的总测量与内部归因仍是两份证据。直接测长时间稳态 GPU 功率便于估算总量；若要判断哪类指令耗能，可同时运行多种微基准，用指令计数联立拟合非负能量系数，先分离 idle/static，再把动态部分按指令和 cache 行为分摊。附带的 load、地址计算和循环同样计费；方程在训练样本上零残差不证明指令可以物理独立隔离，未覆盖 opcode 的分组、bucket 平均与 memory scaling 也仍是估计。<!-- source-family:SF-2026-ARXIV-2603-26435 -->

[Wattchmen 的有限 GPU 对照](https://arxiv.org/html/2603.26435v1)支持这个归因接口，但全 SM/全 lane 的稳态校准不保证低占用或短 kernel，同一平均误差也不能批准每条指令准确。ISA/compiler、设备、cooling、activity与profile版本应绑定；NVML采样精度、未知指令和低利用率可改变误差，单GPU模型还不含host或跨GPU通信。反复微基准、冷却、SASS/cache profiling及重校准都付费；条件漂移、测量粒度不足或归因不可靠时，保留直接device/整机测量与较粗费用分账，不让instruction table替代完整服务/成功goal能耗。<!-- source-family:SF-2026-ARXIV-2603-26435 -->

测量边界明确后，缩短输出也不能直接等同于节能。按代码边界暂停、编译并运行测试的早停器，会新增validation时间、CPU工作和等待期间的GPU驻留能耗；只有被省去的decode成本超过这些开销，且任务质量仍满足合同，才达到break-even。校验频率因此是决策量，失败、超时和没有可截断尾部的请求也必须计入。短而正确的基线继续生成可能比频繁检查更便宜。[代码早停实验](https://arxiv.org/html/2604.06755v1)确有少量token减少而GPU总能量增加的配置；其A10、10Hz NVML仅测device，CPU验证能耗未实测，不能把该局部反证换成全服务节能保证。<!-- source-family:SF-2026-ARXIV-2604-06755 -->

生成结果还可以把一部分持久存储费移到未来读取时支付：若系统保留了生成后的model-native latent，就不必对每份冷结果长期保留完整像素，也无需每次从噪声重新去噪，只在读取时消费原decoder恢复图像。这里把latent设为持久对象、把像素设为可重建缓存，前提是latent、decoder权重/配置与解码环境的对应关系仍可取得；这份长期资产绑定是工程要求，不是仅保存tensor便已验证可恢复。Lossless压缩latent不等于跨GPU/compiler的像素逐bit不变，归档或下游要求原像素身份时，仍须保留原图或已验的精确解码路径。

读取成本又决定缓存不宜只选一种表示：热门图以像素命中可跳过GPU，较冷对象以更小latent扩大覆盖，却把decode/排队放回读路径；在线可用两层hit/miss与实测fetch/decode费用提出容量分配，不能由压缩率直接决定最优比例。[LatentBox的受限对照](https://arxiv.org/html/2605.19385v1)支持这种生成后存储—读取分支；hash固定cacheowner、过载时只转移decode并回填owner，可在局部负载下兼顾复用与排队，但不是故障恢复或全局最优证明。模拟的自适应收益、固定模型的trace重放与长期价格投影须分账，latent读取也可能慢于像素命中；保存decoder族、压缩/解压、网络、GPU与像素编码、cache统计和迁移均计费。解码支持失效、原像素要求不符或读放大不合SLO时，保留像素对象、固定分层或传统冷热存储，不由更小对象批准长期TCO与尾延迟保证。<!-- source-family:SF-2026-ARXIV-2605-19385 -->

### Generation Energy 不是 Token 数的线性函数

按 `input_tokens + output_tokens` 估算能耗在窄长度区间容易复算，却隐藏了 prefill 与 autoregressive decode 对计算、内存访存和固定启动成本的不同叠加。更精确的模型应保留 input/output length 二维曲面与 model/runtime/hardware identity，先找到单位有效 token 的局部 operating point，再评估截断、摘要或 generation budget 是否真正降低 `energy_per_successful_goal`。

On-device 与 server 也不能只按一次推理能耗比较。本地路径还要结算 prefill、量化 operating point、电池循环和设备 embodied cost；server 路径则依赖 batching、利用率与网络。Local-first 可能改善隐私或离线可用性，却不天然更绿色；任何结论都应绑定设备、模型、precision、batch、长度、生命周期假设和成功任务分母，条件改变时重新选择 placement。

<!-- source-family:SF-2026-ARXIV-2609-11940 -->

所谓 sweet spot 会随 batch、KV cache、quantization、clock/power cap 和硬件改变，摘要还可能增加额外请求并降低质量。因而分析式模型只用于 proposal/what-if，必须用当前 runtime 能耗与质量/SLO 回执校准；稳定窄负载仍可使用线性模型。公开结果只支持披露的 H100、TensorRT-LLM、模型和长度网格，不可外推跨硬件节能倍数。<!-- source-family:SF-2026-ARXIV-2602-05695 -->

若要在同一runtime工作点比较不同dense架构，可把hiddenwidth d、层数L及KV/queryhead比R显式交给代理，而不为每个模型另拟一组系数。[一个受限四参数分支](https://arxiv.org/html/2611.03330v1#S5)将每输出token能量写为θ0+θ1d²L Tin/Tout+θ2dLR(Tin+Tout/2)+θ3dL，分别表达prefill摊薄、增长的KV读取与每token常项；这是从OP式经统计选项/丢低阶项得到的IO-centric拟合，不是独立测得三条物理rail的因果能量，逻辑MemOP也不等实测HBM事务。Positiveθ1/θ2下的Tout*=sqrt(2θ1dTin/(θ2R))只最小化每输出token，不是总J或最佳任务预算。证据限13个1–9B dense模型、单H100/BF16、固定TensorRTLLM throughput/concurrency1000、batch上限1024与输入输出64–4096网格；NVML500ms的总board能量按请求分摊，不含host/设施。留一架构13.25%平均误差与已见架构的随机fold插值、全数据拟合分开，fold标准差不是独立测量CI，式型选择是否嵌套CV也未说明；更多系数的模型在插值可更准，原逐模型fit仍有精度优势。更长context、prefixcache改项与外部AIME质量合成的IPJ只是外推，不能用其倍率认证真实Agent、任意attention实现或等质省费。采集、式型/参数搜索、重校准与独立质量/成功goal回归均付费；硬件、precision、batch或kernel改变时重新验收，失配便回逐模型拟合、同步实测与保守线性分账，不由可解释公式直接批准节能配置。
<!-- source-family:SF-2026-ARXIV-2611-03330 -->

Context 长度的能效推导还要区分配置窗口、实际驻留 KV 与每步扫描长度。一个[受限 Decode 解析模型](https://arxiv.org/html/2603.17280v1#S2)把效率写为 `n/[(W_weight+H(Lbar)*n)*P(n)]`，容量上限另由 KV 预算与配置窗口决定；`Lbar` 是实际平均扫描长度，不能拿最大窗口直接替换。只有并发贴近容量上限、实际长度随窗口同尺度变化、功率处于近平台且离散余量不主导时，才可能出现近反比区间；分页短请求、低负载或扫描项改变时必须重估，不能据缩短配置窗口签发固定节能倍率。这里的 `W_weight` 是权重搬运时间，不是窗口符号。<!-- source-family:SF-2026-ARXIV-2603-17280 -->

硬件与路由拓扑也应联合测量，而非把各自相对不同基线的收益直接相乘。沿同一路径的两个倍率相乘只是比值恒等式；证明近似独立还需要跨硬件、跨拓扑的条件收益和交互误差。该模型的两种 trace 已出现不同交互，且新硬件功率主要由投影给出，不授普遍正交性或采购保证。Context 分池可能减少短请求的容量暴露，却新增流量分配、闲置和重配成本；输出 Decode 效率还遗漏 Prefill、排队/驱逐、整机与失败工作。只有质量、SLO、计量边界和实际 KV 配置一致时才验收联合收益，否则保留原池和保守余量。

若逐配置实测太贵，还可用少量当前 profile 拟合受限的能量代理：分别给 prefill、decode 建项，再让 TP、PP、batch 与长度作为不同变量，而不以 latency 乘一个固定功率替代全部配置。重用的是函数结构，换模型或设备仍须重新拟合，并在留出配置同时检查能量误差、排序与选错配置的 regret。[EnergyLens 的受限对照](https://arxiv.org/html/2605.10556v1)展示了这种方法，却未把各相位项识别成真实物理因果；部分 image/video 条件仍退步，功率计量及部分硬件/模型身份也不足以认证端到端能耗。采样、拟合重启与独立功率/质量/SLO 验证都要计费，不能把更好排序直接交给在线 controller。跨项交互、输入人口或计量边界失配时，保留实测扫描与保守可行配置，不从闭式公式推导零成本迁移或生产最优。<!-- source-family:SF-2026-ARXIV-2605-10556 -->

扩散生成的能量代理则要另列重复denoiser工作量：步数、每步模型计算、分辨率、precision及真实CFG分支次数共同决定候选，text encoder和最终decode仍须单独结算。[一份受限四模型对照](https://arxiv.org/html/2511.17031v1#S3)用这些特征拟合GPU净能量，不是物理定律；按1Hz采样并扣idle的边界也不包含host、设施和空闲容量。模型留出、已见配置插值与跨设备校准须分开，GPU one-hot系数不能给未知设备零样本迁移，更多步的质量也未被统一控制。功率采集、拟合选择、全部生成/失败重试和同质量回归都付费；原GPU身份或文本编码器口径未唯一时不照录完整配方。测量分辨率、工作点或质量预算失配时，保逐配置实测、阶段分账与保守余量，不从局部拟合批准整个服务节能或与LLM的通用倍率。

<!-- source-family:SF-2025-ARXIV-2511-17031 -->

### Agent 的持久化 Footprint 也是成本

Agent memory、trajectory、tool artifact 与中间摘要把在线计算变成持续增长的存储状态。只计逻辑 bytes 会遗漏
重复 embedding、索引、版本副本和原文回显；只追求压缩率又可能删除 provenance、schema 或重建所需的边界。
因此成本账本至少要同时保存两组量：

```text
footprint_dimensions = logical bytes, growth rate, duplication / echo, index overhead
safety_dimensions    = reconstructability, schema preservation, provenance coverage
```

第一组回答“留下多少、为何增长”，第二组回答“压缩或清理后能否恢复 authoritative state”。可重建的 derived
artifact 可以用更激进的 TTL、压缩或重算策略；不可重建的用户输入、审批与外部 evidence 则要优先保留语义和
审计契约。代价是 storage accounting 必须理解 artifact type，而不再只是统计 bucket bytes。具体 memory merge、
遗忘与 provenance 语义由第 77 章拥有；本章只拥有资源成本与重建成本的联合核算。

## Memory Cost 由内部维护行为决定

两段同样长度的对话，在不同 memory system 中可能触发完全不同的 summary、retrieval、rewrite 和 model-call 次数。只按输入 token 估算会遗漏 write amplification、周期 consolidation、查询 fan-out 与额外 judge。成本模型应逐层记录 archive write、derived view、retrieval、injection 和 rebuild，并与 rolling/full-context baseline 比较 break-even。

break-even 依赖模型价格、对话分布和正确率目标，不能把某个轮数当普遍阈值。会话短或记忆命中低时，保留更多原始 context 可能更便宜；长期、高复用场景才值得承担 memory control plane。

## 利用率与有效利用率

高 GPU utilization 可能来自：

- useful training/inference；
- recompute；
- rejected speculative tokens；
- padding/imbalance；
- job 无进展但 kernel busy；
- 低价值或重复请求。

因此：

```text
effective_utilization
= resource-time attributed to useful work satisfying target contract
 / allocatable resource-time
```

定义 useful work 需要业务和质量参与，不能由 GPU exporter 单独决定。

这里分子和分母都是同口径资源时间，才构成比例；若分子采用有效token或成功任务数，得到的是goodput而非利用率。共享batch和失败重试怎样归属仍需说明，不能把“有用时间”的定义包装成直接硬件测量。

要定位同步训练的浪费，还可把同一批设备的时间逐层缩小。[Google TPU 训练集群的分账](https://arxiv.org/html/2502.06982v1#S4.SS3)先看所有必需芯片同时到位的 chip-time 占池容量多少，再看其中多少时间推进到了已持久化的 checkpoint；故障前未留存的步即使占满设备，也不算这一层的进展。最后才将同一段工作按未优化图的数学 FLOPs 和对应设备峰值换算为理想用时，与实际执行时间比较。三层分别指向排布、启动／I/O／重算和程序实现；第三层是选定模型的估算，并非质量或电表读数。跨设备、精度、任务或观察窗口换了分母时，先分组再汇总，不能把不同人群的均值相乘，或把一家集群的账当通用利用率。<!-- source-family:SF-2025-ARXIV-2502-06982 -->

### 执行中闲置与 Deep Idle 不能合并核算

资源时间账本能说明 GPU 被谁占用，却不能单凭平均 SM 利用率推算能耗。程序仍驻留、计算/显存/通信活动很低的 execution-idle，可能比没有驻留程序的 deep idle 消耗更多功率；同样的池级平均利用率，若工作集中在少数设备、其余设备退出驻留状态，能耗也可能不同。监控负责对齐驻留状态、活动、功率和持续时间，成本账本再积分这些状态的能量；缺失计数器不能当成零活动。

识别这种差别后，才有两个不同的优化分支：集中负载以减少高功耗闲置暴露，或在持续低活动期降频、活动恢复时升频并设置 cooldown。两者都可能增加排队或恢复延迟，不能把节电视为免费收益；是否允许动作仍由请求的尾延迟与质量合同决定。突发负载、计数器不可用或延迟余量不足时，保留均衡调度与默认频率更稳妥。

这一分账得到[756 GPU、31 天遥测及 L40S/Llama-13B/vLLM 回放](https://arxiv.org/html/2604.04745v1#S2)的受限支持：作者的秒级观测不能诊断短 kernel，遥测前序相关也不证明等待原因；其负载集中和降频原型均有尾延迟损失，未建立通用 SLO 保证。板级功率仍不是整机能量，不能替代前述 host/goal 核算。
<!-- source-family:SF-2026-ARXIV-2604-04745 -->

在运行中的异步空隙降频，还可以依赖实际执行图，而不只等待一段平均低利用率。将GPU kernel、runtime调用和通信的happens-before关系保为DAG，按当前pack时长与前驱完成时间重算critical path，才能区分“这段计算可延长而不挡后继”和“看似空闲、其实已有跨stream依赖”。[一个受限能耗分支](https://arxiv.org/html/2607.12324v1)为减少逐kernel校准成本，将短kernel合为pack，但合并会丢掉中间的外部边，因而以critical前驱/后继所在stream限制可合并边界，再把调频生效延迟计入what-if；这是执行图支持下的控制候选，不是低利用率自动获得的安全许可。相同kernel名称序列也不证明shape、输入与资源竞争相同，复用pack校准须重验上下文。固定切换点、离散时长的搜索最优只属于近似模型，所测2%延迟目标也有实际超过2%的反侧，不能批准硬deadline或动态服务请求；NVML GPU节能仍不代整机goal能量。Tracing、profile/采样、搜索、频率切换和原质量/实际延迟回归全付费，profiling比逐kernel快不等模型运行更快；图漂移、依赖丢失或延迟余量不足时，保默认频率、较粗功率策略与独立SLO检查，状态/trace关系仍由第69章维护。
<!-- source-family:SF-2026-ARXIV-2607-12324 -->

有持久 Context 的 Agent 还会把降频反馈到状态压力：执行更慢使 Agent 活得更久，更多轮 Context 同时驻留，继而增加 eviction/recompute，重算又让执行进一步变慢。频率不能只由瞬时活动决定，而须同驻留量、可用 headroom 与 admission 联动；可以按 Context 量选频，用最慢 Agent 的累计进度提出 boost，再以独立阈值限制新接纳。这里 progress proxy 只触发控制候选，实际 KV 可用性和请求提交仍归第56章调度，成本 owner 要核频率、存活时长与重算的完整回路。<!-- source-family:SF-2026-ARXIV-2604-16682 -->

联动控制增加状态观测、阈值校准、router 与频率切换成本，也可能为降低驻留压力牺牲功率或接纳率。原文 H100/vLLM、有限模型及三小时录制请求回放中，最慢5% Agent 的累计 token/s 不是 request-tail、真实任务重新执行成功率或整机 goal 能量，饱和与 PD 边界也未完整测量。预算不稳、状态计数失准或重算反弹时，应保留默认频率、保守 admission 与必要容量余量；节电只能在同质量和任务完成合同下验收，不能以设备瞬时功率降低自签收益。<!-- source-family:SF-2026-ARXIV-2604-16682 -->

## Unit Economics 与总需求反弹

<!-- source-family:SF-2026-ARXIV-2605-27480 -->

只用每 token 的能耗、碳排或水耗衡量 serving，在主要目标是账单与机房资源时合理；但它们不能代理供应链、土地使用与生物多样性等不同生命周期外部性。若平台需要比较这些影响，必须先冻结 functional unit：同一质量门槛下的一次请求、一个有效 token 或一个完成任务，并把硬件制造、运行地点、时间窗口、基础设施分摊和质量退化绑定到同一 identity。

扩展核算能避免用一个环境指标冒充全部影响，却会增加数据缺口、模型假设和不可比性；缺少 site-specific 与 lifecycle 数据时只能报告范围与 uncertainty，不能生成虚假的精确 chargeback。碳/水指标在日常容量优化中仍更可执行，而生物多样性等账本适合采购、选址与长期组合决策。当前单一方法研究只能证明这种 accounting boundary 有必要，不能给出所有部署的通用影响系数。

环境维度不能互相代理，并不意味着每次选择计算配置都需要不同排名。若 workload、质量/延迟可行集合及 functional unit 固定，同一地点和时段下的 operational impact 都写成 IT energy 乘各自相同的正 intensity，能耗更低的配置在这些维度中也更低；这是比例模型的条件结论。改变地点或时段后，各 intensity 的次序可以不同，能耗最优地域不再自然是碳、水或生态影响最优地域。应把计算配置排序和部署排序分开，不将固定部署的经验一致性扩大成跨地域代理权限。

加入配置相关的 embodied impact 后，设配置 i 的 IT energy 低于 j；只有 i 相对 j 的 embodied 劣势大于 `intensity × (energy_j − energy_i)`，对应维度才会偏好更高能耗的 j。关键是差额方向与 crossover，而不是 embodied 总占比大；pairwise 翻转也未必改变全候选最优项。[PRISM v1 §2/§6/A.5.1](https://arxiv.org/html/2609.35569v1) 支持这条条件边界，结论仍依赖相同地域执行 profile、硬件寿命/利用率分摊与环境系数。新增核算与优化不确定性不能变成真实站点合规或生产收益；既有 fleet 的制造负担已发生，运行路由与采购决策还须分账。条件失配、迁移/网络代价未知或数据不足时保留原部署与范围估算，由调度 owner 在硬约束内另行验收。<!-- source-family:SF-2026-ARXIV-2609-35569 -->

低 intensity 时间窗很短且不同站点不同步时，迁移训练不能只换一个碳系数：冷启动、完整参数同步、local-step/FedAvg 与暂停改变了有效训练进度和优化路径，同功能单位应包含这些切换工作与独立质量要求。[有限 curtailment-aware 原型](https://arxiv.org/html/2602.22760v1)用低 marginal-intensity trace 作被弃电力的 proxy，在短窗口中同步/部署可吞掉有效计算时间；较低估算碳排仍伴随更高总能耗。Near-IID 分配和动态参与是其条件，train EMA/best perplexity 不能替代 held-out 能力，地理 trace replay 也不等站点实际弃电或物理排放测量。Provisioning、hysteresis、同步、失败未回报人口与进度恢复须计费，但不在成本章节重写训练状态协议；窗口不足、非IID或质量退化时，保留固定站点连续训练、保守暂停与原同步路径，不由低碳估算自签训练品质、zero-carbon 或账单收益。<!-- source-family:SF-2026-ARXIV-2602-22760 -->

量化、batching、cache reuse 和更小模型可降低单位成本。但更便宜的调用会诱发更多调用、更长 context 或更多 Agent loops，总账单可能上升。

平台需要同时看：

- unit cost；
- demand volume；
- quality/SLO；
- marginal value；
- budget burn rate。

Cost guardrail 应支持 request/tenant/model/workload class，而不是只在月底按 namespace 分摊。

## Showback、Chargeback 与公平

Showback 提供可见性，chargeback 影响真实预算。归因键应沿平台 identity graph：

```text
tenant
→ project
→ run / service
→ model revision
→ resource allocation
→ outcome evidence
```

共享 model server、prefix cache 和 multi-tenant batch 使归因不是简单按 Pod。可以按 token work、reserved capacity 与 shared overhead 分层分摊，并明确近似误差。

当 provider 同时隐藏 model、tokenizer 与 reasoning trace 时，按其自报 token 数计费虽然便宜，却让 evidence producer
与受益方成为同一主体。可审计 meter 应把一次用量绑定为 versioned receipt，由 usage meter 记录请求生命周期和计量
证据，billing plane 做聚合，tenant 或独立 auditor 通过 attestation、proof 或抽样 replay 验证；provider 不能同时
独占原始计量、账单聚合和最终裁决三种权力。

这种分权可降低 token inflation 与争议，却会引入 TEE/证明、重执行、隐私、tokenizer disclosure，以及 streaming
生命周期对账成本；attestation 只能证明某段计量路径运行过，不能证明模型质量、公平或业务价值。低风险且 tokenizer
透明时，公开规则加抽样 replay 仍是更便宜的基线；无法验证的 provider bill 应附 dispute、预算上限或降级条款。
exact-v1 中的攻击幅度只绑定论文使用的三种 audit framework、模型与数据，不应外推所有 hosted reasoning 服务。

<!-- source-family:SF-2026-ARXIV-2605-30040 -->

## 共享 Batch：边际贡献与分摊政策要分开

多个请求共享一次 batch 时，总能耗不是各请求 token 数的线性和：最长序列、padding、KV traffic 与同步会让一个请求改变其他请求的执行成本。按 token 比例分摊虽然便宜，却可能系统性低估长请求或高外部性请求。

先问一个可以重放的问题：在同一设备、同一计量时窗和相同初始缓存下，空批、只跑 A、只跑 B、一起跑分别消耗 0、6、4、8 个能量单位。若只从合批结果里逐个拿走请求，拿走 A 省 `8−4=4`，拿走 B 省 `8−6=2`。两次相加只有 6。这个算法回答的是“现在少跑谁能省多少”，两次都默认另一个请求已经在场，没回答“这 8 个单位如何分完”。

换个方向，从空批开始把请求加回来。先加 A 再加 B，各自增加 6 和 2；先加 B 再加 A，B 增加 4，A 也增加 4。对两种次序等权平均，A 分到 `(6+4)/2=5`，B 分到 `(2+4)/2=3`。这沿用了 [Shapley 对加入次序取平均的思路](https://www.rand.org/content/dam/rand/pubs/papers/2021/P295.pdf#page=8)。次序表示如何构造对照子集，不是把 GPU 上两个请求串行执行，更不能用 5∶3 推断各自的等待时间。

若四次测量各含固定的 2 个单位常驻能耗，读数就成了 2、8、6、10。相对空批的增量仍是 8，另 2 个单位归谁，要按预留容量或平台公共成本等政策另定。这样才能区分可复算的增量、必须对平的账单和对租户的报价。

更可审计的路线是先离线重放请求子集，建立边际能耗或 Shapley-style reference，再用可在线取得的长度、phase 与资源特征拟合估计器。reference 负责校准，不等于唯一公平政策；在线 estimator 还要携带误差预算，误差过大时只用于容量规划而不用于 chargeback。该方法增加重放成本，但把测量模型与业务定价规则分开。
<!-- source-family: arxiv:2608.00026v1; daily: 2026-08-04; semantic-body-binding: request-marginal-energy-attribution -->

### RAG 成本必须沿 Request 与 Tenant 穿过整条 Pipeline

只按生成 token 计费最简单，却把 indexing、embedding、retrieval、rerank、shared cache 与 failed retry 的资源藏在平台总账。更完整的 cost identity 让一次请求在各阶段携带同一 tenant/request tag，并把共享索引、缓存和后台更新按公开规则分摊；chargeback owner 保存原始 usage、allocation policy 与可争议回执。

精细归因增加 instrumentation、标签基数与 shared-cost policy 争议，也不保证云账单与内部计量完全一致。单租户或索引成本可忽略时粗粒度 showback 仍够用；多租户 RAG 的 quota、SLO 与价格决策则不能只看 generation cost。作者原型只支持其 pipeline 与计量设置。

<!-- source-family:SF-2026-ARXIV-2607-12188 -->

## ROI 的边界

平台 ROI 不应只计算节省的 GPU：

- lead time 是否下降；
- successful change rate 是否提高；
- incident/rollback 是否更快；
- policy/security evidence 是否减少风险；
- 用户是否采用 paved road；
- 平台运营成本是否可控。

这些指标不能硬压成一个精确货币数，但需要和平台投入共同 Review。

### 条件化机制分支与共存边界

完成账目和分摊后，下一问题是能否真正改变成本。设施功率先限制可部署集合，地域与时间再提供不同能源信号，最后由有权限的actuator执行控制；what-if收益只有经过实际质量、热与SLO检查后才能进入正式决策。

设计尚未制造的accelerator时，采购单价还不存在，可先将logic/HBM/IO的面积、die yield与assembly yield接到同一配置的计算/通信模型，比较不同硬件组成的制造成本—任务时间前沿。[受限performance–cost模型](https://arxiv.org/html/2507.02456v1#S3)把FA、expert/其它并行和网络拓扑与chiplet成本连接起来，不是以峰值FLOPs单独决定最优器件。它仍是设计proxy：忽略MoE负载偏斜会误估扩展，固定容量padding/drop不代表动态router，逻辑die变小而HBM不变的收益又取决于目标是训练还是推理。模型模板、yield/成本库、workload/并行与权重目标须共同保存，chiplet制造成本不包含完整机房/运营TCO，按相同权重平均归一训练/推理时间也只是人为目标。校准、搜索和真实执行验证均付费；负载、成本库或净预算不可靠时，保已有硬件报价、实测profile与范围估计，不由假想芯片的Pareto点批准已实现吞吐、采购收益和生产SLO。<!-- source-family:SF-2025-ARXIV-2507-02456 -->

### Installed Power 不是可部署 AI Capacity

只用 datacenter 总兆瓦规划容量，在机架功率密度单一、网络和冗余结构稳定时足够粗略；多代 accelerator 共存后，rack limit、busway/UPS hierarchy、网络拓扑、冷却和冗余会让一部分电力无法分配给目标 workload。成本模型应从 installed power 进一步计算可部署容量和 stranded capacity：

```text
facility power and redundancy
+ rack generations / cooling / topology
→ feasible placement set
→ deployable accelerator capacity
→ stranded power and capacity cost
```

这把 power delivery 变成 placement 的硬约束，却增加设施模型、故障域和代际迁移复杂度。规划模型只能支持 what-if，不等于真实 facility measurement；同质小集群或机架约束宽松时，简单功率预算仍合理。任何设计比较都需绑定拓扑、冗余、负载和演进周期，不能从单一 MW 数推断可服务 token。

<!-- source-family:SF-2026-ARXIV-2605.16255 -->

空间上的可部署集合确定后，还要问这些服务器何时同时耗电。按铭牌功率相加保守且易复算，平均功率适合长期能量预算，但两者都抹掉请求排队、计算/空闲切换与跨机突发的重合。一条离线规划分支把请求到达先转换为活动序列，再用特定模型、硬件和并行配置的实测状态功率分布合成 server trace，最后按机架、行与站点聚合；改变流量场景可以复用配置模型，改变运行时仍可能需要重新校准。使用未来活动的序列模型只服务离线 what-if，不能直接拥有在线 admission、power cap 或安全控制权。<!-- source-family:SF-2026-ARXIV-2603-18383 -->

这种组合减少逐个场景全量测量，却把延迟代理、状态识别、服务器间相关性和设施附加功率引入误差预算。独立负载的峰值可能错开，强相关突发则会减少超配余量；聚合能平均部分随机误差，不能消除系统性偏差，更不能用总能量吻合证明峰值、ramp 或尾部安全。[受限功率合成研究](https://arxiv.org/html/2603.18383v1#S5)只核其 vLLM/DGX 配置与到达负载，MoE 隐藏路由的时序拟合更弱，固定 PUE 与功率观测范围也限制外推。实际场站应保留相关性压力场景和独立实测验收；资料不足、负载同步或运行时失配时，仍用保守铭牌/容量预算，而不是把合成 trace 当硬超配许可。<!-- source-family:SF-2026-ARXIV-2603-18383 -->

可部署功率还不能只用峰值或总 energy 描述。同步训练、checkpoint 与启停会使机架瞬时功率迅速变化；设施侧的 ramp-rate 和频谱预算可能先于平均功率触限。一个替代分支不改变训练步骤，而在机架电源边界分开处理时间尺度：被动滤波吸收较快变化，双向辅助储能吸收或释放较慢的功率差，慢速 controller 再纠正损耗与偏置造成的 state-of-charge 漂移。储能需要的容量由功率差对时间的积分决定，波形平滑不是能量免费，也不等于平均功耗减少。

这条分支用额外硬件、转换损耗、热与寿命管理换取训练控制和设施瞬态之间的解耦；过滤只在额定功率、电流、SoC 与可用 headroom 内成立，软件离线后也不能无期限忽略漂移。受限 [EasyRider v1](https://arxiv.org/html/2604.15522v1) 的400VDC、10kW原型及两TitanX/125M训练trace对照支持局部波形与能量取舍，不证明完整MW级电网合规或电池寿命；低电压受25A上限限制，慢controller实验只核inner-loop恢复而非长期aging。Headroom不足、设施接口不相容或额外损耗无法摊销时，原有power cap、负载协调和保守容量预算仍共存，成本账本应同时记录波形条件、buffer损耗与训练完成成本。<!-- source-family:SF-2026-ARXIV-2604-15522 -->

### 水耗从事后 Accounting 演进为受约束 Dispatch

按区域电力水强度汇总月度水耗，适合 showback，却无法指导“何时、在哪里执行”这一控制问题。Cost owner 可以把电网 dispatch、计算负载与虚拟水强度放进同一约束优化层，在满足容量与服务边界后调整 placement。它把环境成本变成可执行目标，但依赖水归因模型、固定点收敛和及时 grid signal；模型错误可能把负担转移到未计量区域。数据不足时应保留静态 accounting 与硬预算，而不是启用自动调度。exact-v1 仅支持 IEEE 30/118-bus 仿真及其水模型，不证明真实数据中心已实现节水或跨区域外部性消失。<!-- source-family:SF-2026-ARXIV-2605-25854 -->

### Energy Geography 只能在硬约束之后优化

电价或碳强度使跨地域 placement 看似直接，但 state locality、capacity、latency、regulation 与 failure domain 通常先限制可行集合。调度器应先冻结这些硬约束，再把 energy geography 作为候选集合内的优化信号；便宜电力不能单独拥有 routing authority。分析模型可以支持 what-if，不等于生产 trace；请求不可迁移或状态搬迁成本超过收益时，原地域固定 placement 仍更合理。

<!-- source-family:SF-2026-ARXIV-2604-27855 -->

### 节能控制前先证明 Actuator Authority

训练系统观测到功率变化，不代表当前 controller 真能通过 group size、并行度或调度动作稳定改变能耗；sharding 与运行时可能覆盖这些设置。闭合节能控制环前，应在明确 measurement window 内做干预，确认 actuator 对 power、step time 与质量的因果影响，并把控制权归属写入运行配置。否则 RL 或自动调参只是在追逐相关性。
<!-- source-family: arxiv:2608.11226v1; semantic-body-binding: energy-control-actuator-authority -->

### GPU Power Budget 应按组件与阶段分配

<!-- semantic-body-binding:SF-2026-ARXIV-2605-21847:start -->
整卡 power cap 容易部署，也在缺少细粒度 actuator 时保持最清楚的安全边界；但它把 core、memory 与 workload phase 的瓶颈压成一个总数。只有 telemetry 和 actuator 能分别观测并控制这些 owner 时，平台才应按组件与阶段分配 power budget，并把 policy revision、阶段分类、热约束与 SLO 一起记录。

细粒度控制可能把压力从 core 移到 memory，或因阶段误判恶化尾延迟，还会增加传感、控制与稳定性成本。现有 exact-v1 的效率数字只属于受测 GPU 和操作，不能外推为通用节能比例。组件可观测性、actuator isolation 或阶段识别不足时，应回退经过验证的整卡 power cap，并保留 thermal/SLO guard。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-21847:end -->

组件与阶段的可控性成立后，频率选择还可以从“每个 kernel 都不能变慢”放宽为“整段执行不能超出允许时长”。对指定调用及 shape 分别测量频率配置的时间与能量，再最小化总能量、约束全部 kernel 的总时长，便允许一个调用局部变慢、由其他调用的时间收益补偿；固定频率或逐 kernel 非变慢规则则保留了更简单的预算边界。[Kernel-level DVFS exact-v1 §4–6](https://arxiv.org/html/2601.08539v1) 使用这种全局分配，但其顺序 kernel 时间总和不等于并发、通信或完整多 GPU 训练的 critical path。

搜索出的频率组合只是待执行 proposal：逐 kernel 切频的延迟可能超过短 kernel，热状态、测量噪声与搜索选择正向异常值也会破坏预算。作者 RTX3080Ti 的重测已从最初零慢化变为约0.6%慢化，§9 明示当前频率不能全部成功逐次应用；因此平台必须把实际切换、overlap/通信和独立重复测量加入端到端验收，不能承诺零损失节能。不能稳定执行或满足热/SLO 约束时，退回阶段级、固定频率或已验证整卡 cap，并保留原 profile 与失败证据。
<!-- source-family:SF-2026-ARXIV-2601-08539 -->

在目标设备尚未可用的设计阶段，实测组件活动与功率曲线也可能拿不到；只按 FLOPs、总 bytes 或 kernel latency 估算，则会抹掉 L2 与 DRAM 访问、SM 间负载分布的能耗差异。一条有条件的预测分支从 tile、threadblock 排布与 pipeline 推导各层流量和 busy/lazy SM 时间线，用已有硬件的离线测量校准相位时延及模块功率系数，再把规则、顺序 kernel 的估计合成待选架构和频率的功率 proposal。它把“先运行每个目标配置再决定”改为“先筛设计点，再在目标设备上测量”，不是免去所有 profiling。<!-- source-family:SF-2026-ARXIV-2604-20105 -->

这种代理提高预选速度，却把 kernel layout 识别、离线校准集和跨架构能效假设引入成本合同。目标平台的内存技术改变、并发 kernel/通信与不规则稀疏出现时，旧模型可能失准；单 GPU 的平均功率误差也不能签多租户尾延迟、整机能量或正式 power cap。相同设备与稳定 workload 已有实测时，直接 profile 更可信；尚未具备目标设备时才用结构预测缩小试验空间，并在取得设备后以真实功率、热与 SLO 测量验收或回退保守预算。作者在 A100/A10 离线训练、H100/L40S 有限外推下的结果仅支持这个受限分支，不是通用功率传感器。<!-- source-family:SF-2026-ARXIV-2604-20105 -->

频率选择还可以减少 profiling，而不是直接发明更强 actuator。完整扫过每个新模型、输入和频率最可信，却支付大量试跑；一个替代分支只在默认频率观察新 workload，再分别用 normalized power 分布与 duration-weighted SM/DRAM 活动寻找参考近邻，借用对应的频率缩放曲线。功率与性能瓶颈不同，两个近邻不必相同；离线聚类用于组织和解释参考库，不等于运行时直接按簇名称控制设备。<!-- source-family:SF-2026-ARXIV-2604-03591 -->

借曲线减少探索成本，却引入 phase、输入、模型和计数器语义失配。功率目标与允许性能退化须分别验收，平均预测或受测 p90 也不是严格 power/SLO bound；作者 QwenMoE 的预测存在约5%超目标反例。平台采用时应保存 profile identity、验证 actuator 权限并在失配时回退实测频率扫描或已验证 power cap，这是采用规则，不是作者已建立的通用保证。MI300X上的 cap 实验不能被 A100 仅 utilization 分析补成跨厂商控制验证；厂商计数器含义、测量噪声和整机账目仍需独立处理。

参考曲线还可能遗漏主机与设备的时间耦合。固定 CPU 频率或同步执行时，按 GPU operating point 估计时延往往足够；异步 kernel launch 与 GPU execution 重叠后，调整任一频率都可能把原来的重叠变成等待，反之亦然。此时应分别拟合主机提交与设备执行，再估计频率依赖的间隙/重叠，按跨层依赖重建整段 timeline；不能把两侧各自按频率比缩放，也不能简单相加逐层时延。稀疏采样可以减少 profiling，却仍支付离线校准、硬件计数器和层类型识别成本。<!-- source-family:SF-2026-ARXIV-2604-15357 -->

这种联合估计是成本与频率选择的 proxy，不是 deadline 或全局能耗最优保证。运行时、上下文或并发改变后，原有耦合关系可能失配，应重新校准，并在误差或热/SLO 风险越界时回退实测扫描或已验证 power cap。现有证据只覆盖受测 Jetson、DNN 与语言模型 decode：平均预测误差和吞吐目标比例不能升级为尾延迟成功概率，先选 GPU 再降 CPU 的 greedy 也不证明全局最优。Kernel 执行实现仍由第49章解释，实际 SLO 调度仍由第56章负责。

## 本章在知识树中的位置

Cost 消费第 67～69 章 evidence，并反馈到 scheduler、autoscaling、model selection 和 lifecycle policy。下一章进入多租户：只有 identity 与 isolation 完整，成本归因和公平政策才可执行。

## 从机制演进到系统设计

成本核算从 GPU-hour 扩展到一次可交付结果的完整资源图：训练 token、checkpoint、Serving bytes、KV transfer、tool/API、evaluation、失败重试、人工复核和 idle capacity 都应归属明确 workload。局部加速只有减少了端到端关键路径或容量成本，才构成系统收益。

更精细的 activity-based accounting 提高决策质量，却增加归因和采集开销。数据缺失时应报告区间和未分配成本，而不是伪造单一精确数字；小规模实验仍可使用简化核算，但不能把 vendor headline 或 kernel speedup 直接升级为 TCO 结论。

## 自检问题

1. 为什么 GPU 单价不是完整 AI cost？
2. `cost_to_quality_target` 比单 step 成本多考虑什么？
3. 为什么 cost per token 必须绑定 workload？
4. 高 utilization 与 effective utilization 有何差别？
5. 单位成本下降为什么可能让总成本上升？
6. 共享 serving 的成本归因为什么只能近似？

## 小结

成本是资源时间、结果与约束的关系。平台应优化满足质量和 SLO 的有效结果，而不是孤立追求 GPU busy 或最低 token 单价。下一章为这些归因和政策建立租户边界。


## Review notes

- `SF-2025-ARXIV-2507-02456` — Lovelace，Daily2025-07-05；exact-v1 III/IV/V-D/TableI/VI必要，2+2+2=6，仅配置→taskgraph/通信→chiplet-yieldcost的规划边界；保FAv1/有限publishedvalidation、top1/capacity/不均未模、假想A100like/1024逻辑GPU非新集群实测与非TCO，全费，不认证实际SKU/器件或普遍最优，未核实现复现。same sole必要源与完整稿PRE通过后实际保存，写后核验以本日REVIEW实际记录为准。

- SF-2025-ARXIV-2511-17031 — Daily2025-11-25补Nov24；2+2+2=6，R18 exact-v1必要复用，仅denoiser重复工作/阶段与计量边界差额深入。保四模型/三GPU、1Hz减idle、sequential prompts非并发、Table6整100prompt总J、A6000ADA/参数文本身份冲突与quality未配平/全费；未核运行，不授跨硬件zero-shot或LLM能耗倍率。完整PRE/POST仅本日实际层。

- `SF-2026-ARXIV-2611-07238` — nov07_daily_author，Daily2026-11-07仅Nov06窗；§2–4/T1–3/§5–7，6分仅删span干预/可见性/净成本差额。root实际source/owner/完整PRE窄授后真实SAVE；保所有局部控制、反侧和fallback，未读全附件/核code或复现；作者完整改段、直接双肩及本人注自读后交root actualPOST，不预签I/DAY。

- `SF-2025-ARXIV-2511-11012` — Maxwell，Daily2025-11-18补Nov17；[exact-v1](https://arxiv.org/html/2511.11012v1)§2.2–2.4/3/4.1–3/4.6–7/4.8.1–2/4.9/6/9必要，1+2+3=6；仅new-input/cache-creation/cache-read typed计量及失败轨迹gap深入。v1 Hunk4J372不回填2026v3的404；保Fig3全agent135超过Qwen总96的交集冲突/不采联合覆盖与产品排名、LS/compile/pass与RRnet分母、Maple改准确率同时增编译/回归风险、原cache三字段/估token差别与全费。不采plausible=correct/失败因果/生产净省；未核trace/图像素/代码或复现，完整PRE/窄SAVE/fullselfread/same sole实际POST以后到真实层计，不预I/DAY。

- `SF-2026-ARXIV-2611-03330` — Daily2026-11-04窗Nov03，2+2+2=6；[exact-v1](https://arxiv.org/html/2611.03330v1) §2Metrics/3.3/4–6/T2–6/7/T7–8/AppAT9首次必要由作者实际读，root R62有限必要及actualowner通过，授05695后/17280前窄位后真实SAVE。只显式dLR跨model拟合/留一架构-v插值与物理分项资格，保IO-centric简化/固定H100 BF16 throughput网格/计量与CV/预测外推、每token非总J/全费，不采普适law或真实Agent倍率。未核code/独立功率/复现；实际POST见本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-40293` — Daily2026-10-31/Oct30，2+2+2=6；root R55实际读exact-v1采用核心/评价/关键反侧，当窗v1/currentnotice/公开组核；作者复用有效必要，完整actualowner与双侧亲读，只所报缺口深入。正文保信息权限/人口、全部成本与旧分支，不授普遍质量/安全/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-32129` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32129v1)§3/4/5.1–5.4/6/7必要，R81前评分2+1+2=5。仅format对完整generation/repair成本与有效质量的条件反证；保内部冻结/20task配对、runtime swallowing纠正、Qwen shift未复现与无thinking低质量、同family参考/DSL熟悉度混杂，不采所有格式无效/净费SLO或视觉教学效用。未核全附件/外部实现或执行复现；必要/actualowner/原三件PRE/SAVE/selfread/solePOST仅本日实际后到，不预签。

- `SF-2026-ARXIV-2610-28576` — Daily2026-10-22，[exact-v1](https://arxiv.org/html/2610.28576v1)§3–6/Eq3–9/Table2/5/6/8，2+2+2=6，weight/KV/time局部能耗坐标差额深入。保dense/BF16/full-history固定stratum、board-only/observed-time、本地校准与MoE/多节点不适用，其他简化拟合也达部分阈值，不采普遍误差界或全服务节能。作者B3与reader R20 Source/owner/PRE通过，实际写后另见当日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2605-10556` — Daily2026-05-13补May12；exact-v1 III-A/IV/V-A/V-B1–3/V-C1/2/4/5/VI必要Source，2+2+2=6。只phase/TPPP结构代理+refit+heldoutregret，不采真实phasecausal、未核power/硬件归因、固定power对照普优或在线控制；保image/video反退、交互/计量/质量SLO与全费。未核代码/复现；逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R13非作者实际POST通过，窄位释放。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-01158` — Daily2026-05-06补May05；[exact-v1](https://arxiv.org/html/2605.01158v1)，2+2+3=7。必要方法/条件、直接对照与反侧见本日SUP A6；只采A7指定受限命题，不授普遍能力/稳定/性能保证，全部测量与准备费用保留。root实际必要Source/具体owner及逐字PRE通过，授本单段及本人注窄位；作者已保存并实际self-read；root非writer实际完整正文/两侧/本人注POST通过，指定窄lease释放；仅同步既成事实，不授DAY；未核代码、全部附件或复现。

- `SF-2026-ARXIV-2604-20105`（Experimental）：[exact-v1](https://arxiv.org/html/2604.20105v1) §III-B、IV-A～C、V、VI-A/C/E；Daily 2026-04-23。只吸收目标设备尚不可测时 kernel 结构→模块活动→离线校准的设计阶段 proposal 与实测回退；A100/A10 训练、H100/L40S 外推、顺序规则单 GPU 限定，不能证明并发通信、整机能量或 SLO。apr02 非作者 source→实际 Ch70 采用核通过；root 已顺读写后正文与相邻段落，未复现实验。

- `SF-2026-ARXIV-2604-15522`（EasyRider；Experimental）：[exact-v1](https://arxiv.org/html/2604.15522v1) §3–4/§5.3–5.4/§6/§7.1–7.4/§8及B.2。只采用设施瞬态波形、被动/储能快滤波与慢SoC纠偏的条件分支；400VDC/25A/10kW原型、两TitanX/125M训练trace与normalized示范分开。inner-loop恢复不是outer aging、电池寿命或MW级电网合规；§8的$66k/$3.7M≈1.78%与文中<1.25%不一致，该成本比率不采用，B.2全局QP保证不采用。root必要源→实际owner与literal有限独立采用通过；root 实际顺读新正文与 Installed Power、水耗相邻交接后，非作者写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-15357`（FLAME；Experimental）：[exact-v1](https://arxiv.org/html/2604.15357v1) §III-A/B、IV、V、VI-A–D，Eq2/4 拟合、Fig16 消融及 Eq13/14 greedy 支持有限联合 timeline 分支。Jetson AGX Orin/Orin NX、PyTorch/Transformers、三类DNN与GPT2-large/Qwen2-1.5B/7B decode，context≤1024、INA3221；平均MAPE8.14%与rate-ratio QoS不当tail/deadline保证。precision、并发和生产SLO未披露；Eq10–11自引用EWMA未自行修补或采用。apr02必要source→owner独立核验通过；root实际顺读正文与相邻交接后，非作者写后核验通过，未复现实验。

- `SF-2026-ARXIV-2604-16682`：[exact-v1](https://arxiv.org/html/2604.16682v1)，Daily 2026-04-21；§3.3–3.4/6.2–6.3/7–8。采用降频→Agent 寿命→Context→evict/recompute 反馈与 admission 联动；H100/vLLM 和录制回放限制保留，P5 累计 token/s 非请求 tail/task success。apr02 必要 source→当前 owner 独立通过；实际正文及相邻衔接写后非作者复核通过（root），未复现实验。

- `SF-2026-ARXIV-2604-06755`，Experimental：[exact-v1](https://arxiv.org/html/2604.06755v1) §4、§5.1–5.3、§6.1–6.2、§7。采用在线stop验证必须结算净成本的反证，不采用普遍节能、完整程序正确或未测CPU能耗。HumanEval/MBPP及Java协议、temperature0.1/top-p0.95、输出上限1000token、单A10/10Hz NVML限定结果；精度、batch/concurrency/SLO未披露。不把§5.3无干扰与§7无法独占GPU的冲突消除；apr01非作者写后核对通过，未复现实验。
- `SF-2026-ARXIV-2604-03591`（Minos；Experimental）：[exact-v1](https://arxiv.org/html/2604.03591v1) §4.1–4.3/5.1–5.3/7.1/7.4/8 支持默认频率单profile、power/performance双近邻与参考频率曲线；MI300X8卡192GB/1300～2100MHz cap，A100PCIe40GB无cap权限。vLLM batch1/8/32、torchtune32/64、QwenMoE32受限，1～2msenergy-counter/EMA与边界idle截断不是整机能耗；Qwen约5%超功率预测不等hard保证，未复现实验。

- Prefill Token Equivalents（trajectory state-cost proxy；Status: Experimental）:
  https://arxiv.org/abs/2604.05404
- Persistent Agent Memory footprint / reconstructability audit（Status: Experimental）:
  https://arxiv.org/abs/2607.11149v1

本章复用第 56 章 goodput、第 63 章 allocation 和第 67～69 章 evidence，不编造硬件价格或通用 ROI 数字。

Primary-source 与实践入口：

- FinOps Framework: https://www.finops.org/framework/
- Google SRE, Service Level Objectives: https://sre.google/sre-book/service-level-objectives/
- DistServe / goodput: https://arxiv.org/abs/2401.09670

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-23546` — primary `arXiv:2606.23546v1`; Method=`arXiv:2606.23546v1 — §2.2 Scale, Architecture, and Efficiency; §3.1 Tasks, Models and Training Protocol; §3.2 Compute, Parameter and Memory Proxies`; Evaluation=`arXiv:2606.23546v1 — §3.3 Instrumentation and Energy Accounting; §6 Validation, Diagnostics, and Ablations; §3.5 Hardware Efficiency via Empirical Speedup Models; §Appendix A Pre-Modeling Exploratory Data Analysis`; non-proof=`arXiv:2606.23546v1 — §7 Discussion; §8 Conclusion`; 换硬件或任务后以同窗实测校准；跨配置拟合不保证未测分布、线上尾部或单算子因果。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-11690:start -->
- `SF-2026-ARXIV-2606-11690` — Daily `2026-06-11`；primary `arXiv:2606.11690v1`；Books review `books-review:SF-2026-ARXIV-2606-11690`。

  **已吸收的语义增量：** LLM 成本必须把 offered load λ 经 Little's Law 映射为 in-flight concurrency 与实际利用率；固定 100% utilization 的每 token 估价会系统性误导低负载自托管。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11690:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-11149:start -->
- `SF-2026-ARXIV-2607-11149` — Daily `2026-07-14`；primary `arXiv:2607.11149v1`；Books review `books-review:SF-2026-ARXIV-2607-11149`。

  **已吸收的语义增量：** 新增证据边界：AgentFootprint diffs fresh per-run sandboxes, classifies retained artifacts, measures logical bytes/composition/duplication/echo/compressibility/growth and separately tests reconstructability. 该 delta 已进入 `books/part-06-ai-infrastructure/70-cost.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-11149:end -->

- `SF-2026-ARXIV-2601-08539` — Daily `2026-01-15`；[Kernel-level DVFS exact-v1](https://arxiv.org/html/2601.08539v1) §4–9/Tables1–2。2+2+2=6，调用级全局时间预算 owner 缺口深入；采用局部慢化补偿、profile 选择偏差与实际切频不可行反侧，不采用生产逐 kernel 实施或零慢化保证。单 GPU 隔离调用估计不是完整训练实测，未核代码或复现；root 必要原源/owner 写前核通过，root 实际正文/前后衔接及末注非作者 POST 通过，日级 Gate 未授。

- `SF-2026-ARXIV-2601-08490` — Daily `2026-01-15`；[BenchOverflow exact-v1](https://arxiv.org/html/2601.08490v1) §4.1固定5k cap/模型native统计、Table3正常任务反侧与限制。2+1+2=5，具体cap-censor/length≠utility gap深入；尾部不可见是工程推断，不授真实latency、cross-tenant DoS或无损提醒。open T1/closed default、质量下降与未披露硬件/runtime保留；未运行代码或复现。root必要原源/现owner写前通过并授窄锁，root已实际核两段正文、前后交接与末注，非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2602-22760` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22760v1)，必要原段/对照与局部反侧见当日core/owner packet。fresh非旧packet作者独核具体原证与actual owner差额，获root该owner窄ownership后写一段；作者正文及完整邻接实际顺读，root非写入者实际正文、完整邻接与自身末注POST通过，窄锁释放。采用正文窄命题，局部错误不授理论/全系统保证，未核实现或复现，不授日级Gate。

- `SF-2026-ARXIV-2603-18383` — [PowerTrace exact-v1](https://arxiv.org/html/2603.18383v1) §3–5；采用离线活动序列/配置功率状态/设施聚合接口及相关性边界。DGX A100/H100、vLLM0.10、250ms实测与固定PUE/1kW设施合成分开；保留MoE残差、隐藏scheduler与范围裁剪。不采TP caption冲突、P95/peak混用的rack倍率及mean文字方向冲突，不授在线因果控制、硬超配安全或通用收益。未核代码或复现实验。

- `SF-2026-ARXIV-2603-17280` — [exact-v1](https://arxiv.org/html/2603.17280v1)必要§2–5/Eq1–4/T1–4与§10.1–2；仅解析成立条件、配置/扫描长度和联合倍率边界。不采严格1/window、独立乘法/数字采购、跨model质量或完整能耗保证；原表profile/分母差、投影/输出only/fullfee保留，未核代码或复现。

- `SF-2026-ARXIV-2603-26435` — [exact-v1](https://arxiv.org/html/2603.26435v1)§3.1/3.3–3.5/4.1–4.3/5.1/5.2.3/6；2+1+2=5。instruction归因与总measurement分责，保squarefit非通用物理证书、activity/unknowninstruction/NVMLgranularity与全部profile费用；不采整机/跨GPU或科学应用保证，未核全部benchmark/code/复现。

- `SF-2026-ARXIV-2604-02492` — 04-07补04-06自然日；IPPg exact-v1 S3/Eq1–5、T2–4/5.2–5.3。2+1+2=5，只表示改变后的text/image/output/render完整计费与质量人口；保费用/字符/空间/非英语反退和后验best局限，不采通用省费、当前产品价或架构因果。root必要Source、实际唯一Ch70 owner/逐字PRE通过并授一body＋本人note窄锁；root实际新body、完整邻接/marker及本人note非writer POST通过；作者同步本注并实际读回后释放窄锁。未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2604-06056` — Daily2026-04-09补Apr08自然日；[AMD计量 exact-v1](https://arxiv.org/html/2604.06056v1)II-A/III-A1–2/Eq1、IV-A/V-A1–3/VI，1+2+2=5。只采sensor/driver/poll cadence、无短稳态窗口时粗总量和区间平均功率；保APU共享rail、配置/人口歧义与全费用，不授瞬时恢复、可迁固定offset、LLM节能或完整SLO。root实际必要Source/日期/owner与逐字PRE通过授一段及本人注窄锁；作者已实际写入并顺读完整局部邻接及本人注，root非writer actual完整邻接与本人注POST通过；作者同步注后最终实际读回，窄锁释放。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2605-19385` — Daily2026-05-21补May20；[exact-v1](https://arxiv.org/html/2605.19385v1)§3–6/8必要，2+2+2=6。仅latent持久对象/读时decode与双格式cache成本接口；保model/decoder依赖是工程责任、跨栈像素非bitexact、固定模型trace重放/P50反退/局部tuning非全局保证及所有存储读取费用，2050只是投影。root R29必要Source/日期/Ch70完整owner及A23逐字PRE通过并授此两段/本人注，作者已实际保存并完整自读，root R30实际完整两新增/两侧/本人注非writerPOST通过并释放；仅同步既成事实，未核artifact/复现，不授DAY。

- `SF-2025-ARXIV-2512-01099` — Daily2025-12-03补Dec02；exact-v1 III–V/Alg1–2/TI–VII，2+2+2=6/sole R156；仅离线profile-v在线softslot能量消费差额深入。保2s/100ms、26model/RTX6000Ada原50GB口径、100J15.3–24.2%越限和resident-vload/全费；不采hardcap或7.2ms服务SLO，未核实现复现，实际POST以后到记录。

- `SF-2025-ARXIV-2512-05525` — Daily2025-12-09补Dec08；2+2+2=6，消费soleR54 exact-v1§2.2/2.4–5标准充分层；仅重复任务识别/请求资产→search/distill→接受切换与摊销触发gap深入。保假定价格/5000请求、accuracy取舍/不同batch长度与全费，monitor/energy未实现，不采规模/同质量/SLO；未核代码复现，PRE/SAVE/POST依实际。

- SF-2026-ARXIV-2607-12324 — Jul16补Jul15；exact-v1 III-A/IV-C–F、V-A/C/TableIII及V-D/VI标准必要，2+2+2=6，仅pack合并的依赖保真→slack/频率控制具体差额采用域深入。保静态trace/频率过渡、hash上下文、离散搜索与目标延迟超标反侧、板级能耗/全费，未核实现复现，不授最优/生产SLO；实际PRE/SAVE/selfread/POST按本日canonical。

- `SF-2025-ARXIV-2512-12801` — Daily2025-12-17补Dec16，2+2+2=6；R141/§119 exact-v1§3/4/E1/T1/5/T2–4/6/7/G-H/J/L必要标准，仅多卡wait/transfer显式树与system-vGPU/特征producer gap深入。保四A6000/7543P/WattsUpPro-vNVML、10k样本各100k次/3fold-v70-30原口径、TP17.6-v无wait36.9/留family24.1–27.6/PP-DP限Vicuna及全费；不采零测量/物理独立归因/跨硬件或实际节能，未核代码/复现，Source/PRE/SAVE/selfread/solePOST各按实际。
