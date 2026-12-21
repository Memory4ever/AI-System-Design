# 2023-10-05：Books 写入请求复查

只对照[日报已有 v1 收据](../../05/README.md#4-证据与知识整合)和当前 Books 主体及邻文。未重跑取证或日期，未改 Books。本页是待审核的最大写入范围，不是授权、写入或独立复核。

| 材料 | 当前正文已经承载什么 | 仅保留的差额与放置位置 |
| --- | --- | --- |
| Pause Tokens，6，标准审阅 | [Ch18 预置工作区](../../../../../books/part-02-model/18-decoder-only.md#预置工作区与逐请求搜索改变的是输入状态)的 RiM 已有固定输入位置、一次 Prefill、固定首答读出和额外 Attention/KV 成本；后面逐请求 embedding 搜索不属于同一接口。 | 在 RiM 段后、embedding 搜索前，仅对照另一种监督：占位位置参与前向，但占位符本身不是预测目标，也不要求显式中间步骤标签；适配 checkpoint、尾部占位数量和从末位读首答一起验收。保留取消占位的反侧；不重复介绍 Prefill 或显式 CoT，不能把适配模型直接删位当同一基线。 |
| FastGen，7，深入审阅 | [Ch45 逐头保留](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任)已有逐头策略、DuoAttention 学习与 MoA 离线长度规则、cache identity。紧邻 Prefill/Decode 段已说明代理失配，章内也已有同请求 FullKV 风险校准和 ThinK 的请求级 K 通道选择。 | 放在 MoA 后、Prefill/Decode 小节前，仅说明从**当前请求**稠密 Prefill 选的是逐头的 token 淘汰规则组合，并在该请求的 Decode 延续，不是选一组固定 K 通道，也不是先离线确定统一的上线策略。声明历史保真阈值的适用域；在仍可保留全缓存时回 FullKV，驱逐后不能免费恢复。保留 95% 阈值的质量反侧，不重写布局、通用回退或 SLO。 |
| PolySketchFormer，7，深入审阅 | [Ch22 线性 Attention](../../../../../books/part-02-model/22-long-context.md#线性attention的最小读写桥梁)已有归一化统计和前块聚合/当前块遮罩；同章[高阶状态](../../../../../books/part-02-model/22-long-context.md#扩大特征阶数会把长度成本转成维度成本)的 Power Attention 已讲多项式替换、精确特征去冗余和块执行的代价。 | 如采用，仅在 Power Attention 段后区分**更换核**和**近似该核的有限特征压缩**两层误差。块内严格因果沿已有正文，不另写草图构造或重复三角调度；只保留普通 ML、小模型质量退步以及短序列仍可能由精确 Attention 获胜的反例，不写等质速度。 |
| Stack Attention，7，深入审阅 | [Ch17 执行深度与序列历史](../../../../../books/part-02-model/17-transformer-layer.md#执行深度与序列历史是不同的状态预算)已实际写有可微 LIFO、动作权重、合法路径加权栈顶读出、状态预算和局部语法泛化的反例，并把完整历史容量问题交给 Ch22。 | **撤销 Ch22 写入请求。** 既有持久机制归 `MODEL-TRANSFORMER-LAYER`，不在 Ch22 重写；v1 的确定/非确定栈、超长语法反退及小模型困惑度差异继续留在原深审，不把不同小实验硬并为一条结论。 |
| HallE-Switch，6，已有深入审阅 | [Ch23 对象幻觉](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取)已区分视觉证据与语言先验，[配对诊断](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#反事实诊断与局部表示干预)已要求同时验真实对象覆盖和误报；caption 小节已要求原图回退。 | 不再扩写 caption 证据。若采用，在对象幻觉的写入/读取分责处，仅保留**训练过的同一读出可切换只报告观察或另标推断**；模式、标签口径和输出标记须共同验收。代理标注不是视觉真值，含/不含推断对象的分母不合并；Ch66 不新增同一计量。 |
| SIEVE，6，已有深入审阅 | [Ch27 Quality filtering](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)已有打分改变准入分布和固定原池检查；紧邻 VideoCC 的对照则保留素材、替换标注。章内另一个同名 SIEVE（2026）不是本家族。 | 仅在 VideoCC 段后对举：同图生成的描述只为已有 alt-text 的相容性打分，改变**哪些原图文对入训**，不改变所保留样本的监督文字。冻结候选池和下游预算，保留覆盖、captioner 代价与池规模/检索反侧；不重写通用质量过滤或 Ch23 的 caption 消费。 |

五条均只剩上表的最小命题；有没有必要写入由对应 owner 的独立采用复核决定。FastGen、PolySketchFormer、Stack Attention 的 7 分深审和原反证保留，不因提案缩减或撤销改分。先核现有句子与采用差额，只有明确放行后才在指定位置写入并另做独立写后；作者不代签。

## PRE：四处拟入正文，等待 root 逐段核准

下列正文均只提议新增一段，不删除或改写邻文，也不增末注、目录、索引或 Learning State。当前仅保存本页，四章未写入。若 root 放行，先核邻文仍匹配，再协调一个实际写入者完成保存、自查并交 root 读回；本页不签 PRE 通过或 POST。HallE-Switch 不进写前：Ch23 已分视觉证据、语言先验与输出忠实，现有代理分组和可见模式切换不足以证明可信输出，保留日报证据即可。

### Pause Tokens — Ch18

位置：`MODEL-DECODER-ONLY` [预置工作区与逐请求搜索](../../../../../books/part-02-model/18-decoder-only.md#预置工作区与逐请求搜索改变的是输入状态)。紧接「中间状态也可以不由decoder逐步生成再回灌」的 RiM 段（`SF-2026-ARXIV-2605-30343`），在「冻结主模型也不意味着中间输入状态必须固定」的逐请求 embedding 搜索段之前。

预置位置也可以不带显式中间步骤标签。[Pause Tokens v1 §3.1–3.2、§5.2](https://arxiv.org/html/2310.02226v1#S3.SS1)在预训练中让占位参与前向，但当下一词的目标是占位符时不计该项损失；下游把固定数量的占位附在输入末尾，从最后一个占位的位置读首个答案 token 的分布，只监督答案。它改变的是计算位置和读出边界，不要求模型自行生成占位或新增逐轮采样。部署须把适配 checkpoint、占位 token ID、数量和首答读出位置一起版本化，并计入适配训练及线上额外的 Prefill、KV 与首答延迟。原受测适配分支直接去掉占位可明显退步；预算或质量不合时，回到单独验证过的普通 checkpoint 和普通首答路径，不把同一适配 checkpoint 静默改成零占位。<!-- source-family:SF-2023-ARXIV-2310-02226 -->

### FastGen — Ch45

位置：`INFER-KV-CACHE` [Head-aware Cache](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任)。紧接「同一层的头也可以按输入长度使用不同的保留规则」的 MoA 段（`SF-2024-ARXIV-2406-14909`），在「Multimodal KV 选择必须区分 Prefill key 统计与 Decode query 需求」标题之前。

不必离线固定头组或按长度套规则，也可在[FastGen v1 §§3.2–3.4、§5.2 表 1](https://arxiv.org/pdf/2310.01801v1#page=4)中，在当前请求的稠密 Prefill 上按头核对因果范围内实际读到的 prompt 注意力，在有限的 token 保留规则里选满足历史注意力保留阈值的省空间组合，随后该请求的 Decode 沿用这组规则管理新旧位置。这是选淘汰规则，不是选一批跨请求固定的头、K 通道或 token；历史注意力保留也不保证未来 query 仍能读到所需证据。其微调 LLaMA-65B 在 95% 阈值下削减 44.9% KV、对 FullKV 的 AlpacaEval 胜率为 44.2%，不能当成等质收益，也不提供端到端提速证据。须合计 Prefill 画像和候选评分、Decode 统计与实际布局/算子开销；历史支持、质量或总费用不合时，应在驱逐前保留 FullKV，已删除的 KV 不能仅切回策略就恢复。<!-- source-family:SF-2023-ARXIV-2310-01801 -->

### SIEVE — Ch27

位置：`TRAIN-DATA` [Quality filtering](../../../../../books/part-04-training-system/27-data.md#quality-filtering-在过滤什么)。紧接「当数据的瓶颈是监督而不是素材数量时」的 VideoCC 段（`SF-2024-ARXIV-2401-06129`），在「文档级过滤会丢掉一份大体有用」的 RefineX 段之前。

生成描述也可以只当评审信号，不做替换监督。[SIEVE v1 §§3–4、表 1](https://arxiv.org/pdf/2310.02110v1#page=6)把同一图的若干生成描述与原 alt-text 比较，按相容性决定保留哪些原图文对；被保留的监督仍是原 alt-text。这与在固定素材上改写标签不同：须冻结候选池和下游训练预算，另记保留规模、重复采样与各来源覆盖，并计入生成与打分费用。作者的大池同训练规模下，SIEVE 单独筛选的 38 项均分 52.3，低于 CLIPScore 的 52.9；生成描述是复核线索，不是重标真值。目标覆盖或净收益不合时，保留已验证的原筛选条件；确需重标则用原图独立验证新标签，不从相容分直接升级为监督。<!-- source-family:SF-2023-ARXIV-2310-02110 -->

### PolySketchFormer — Ch22

位置：`MODEL-LONG-CONTEXT` [扩大特征阶数会把长度成本转成维度成本](../../../../../books/part-02-model/22-long-context.md#扩大特征阶数会把长度成本转成维度成本)。紧接「高阶状态还存在『表示了多少独立单项式』与『为硬件展开了多少坐标』的差别」的 Power Attention 段，在「高阶交互也可由几份矩阵统计组合」的 HLA 段（`SF-2025-ARXIV-2510-27258`）之前。

若同一多项式核的精确特征仍太大，也可以放弃精确性。[PolySketchFormer v1 §§3–5、表 1–2](https://arxiv.org/pdf/2310.01655v1#page=9)先把 Attention 的指数核换成多项式核，再用 sketch 近似这个新核的特征内积；前者改变目标，后者给新目标再引入近似误差，不同于上文只归并冗余坐标、仍保持同一核。两类对照不能拼：110M 模型在 PG-19 的 4K 困惑度，softmax、精确多项式和 sketch 分别为 12.8、13.1、14.8；另一个 32×A100 的 4K 训练计时比较的是 sketch 3.1 对 FlashAttention 3.5 steps/s，短窗没有收益，也不是匹配质量的比较。应把目标核、数值误差、任务质量和真实训练/执行费用分开验收；质量或目标长度不合时，保留精确多项式或已验证的显式 Attention，不由更小状态推出无损或净加速。<!-- source-family:SF-2023-ARXIV-2310-01655 -->

## 作者保存回执（待独立 POST）

`/root` 在读取确版、对应章节和相邻约束后授权四个窄范围；下方为现行正文，上方保留写前稿。写前确认三个目标章无已有工作树改动；Ch22 的既有 Laughing Hyena 改动与目标不重叠，原样保留。只分别添加一段及唯一锚点；未写索引、Learning State 或其他章节。

| 现行正文 | 作者已读回的写入边界 |
| --- | --- |
| [Ch18 Pause Tokens](../../../../../books/part-02-model/18-decoder-only.md#pause-tokens-fixed-workspace) | RiM 后、逐请求搜索前。预训练占位损失屏蔽，微调/推理固定布局与末位首答读出；没有动态测试预算。 |
| [Ch45 FastGen](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#fastgen-request-local-head-policy) | MoA 后、下一小节前。记录请求内逐头画像和选策，不将统计更新当滚动重选或保真阈值当业务验收；保留驱逐前 FullKV 回退。 |
| [Ch22 PolySketchFormer](../../../../../books/part-02-model/22-long-context.md#polysketchformer-kernel-and-feature-error) | Power Attention 后、HLA 前。换核与有限特征误差分开；保留块内三角和块间前缀累计以及非等质质量/计时对照。 |
| [Ch27 SIEVE](../../../../../books/part-04-training-system/27-data.md#sieve-caption-as-selection-signal) | VideoCC 后、RefineX 前。多字幕弱监督筛选原 alt-text 对；不称重标真值或生产泛化。 |

HallE-Switch 和 Stack Attention 不落书。四项尚未有独立 POST；见 [日报 §§3–6](../../05/README.md#3-候选与判断)。

## 四段独立写后复核

复核者：主对话（非四章写入者）。读实际已保存段、直接两侧、固定 v1 的必要位置及表格，不用写前样稿替代。

- Ch18：§3.1/式 (3) 排除占位符作为目标，微调/推理从固定尾部占位后读答案；§5.2 对照是更改推理占位数的分布偏移。与前段 RiM 显式步骤读出、后段逐请求搜索是不同接口，未将固定预算写成在线动态搜索。
- Ch45：比较 MoA 后的真实段及下一节的 Prefill/Decode 条件。FastGen §§3.2–3.4 的选策与选策后可变统计未混；v1 Table 1 和 §5.2 的 65B 95%／44.9%／44.2% 同一作者行，不能补成等质吞吐。删除前回退与删除后状态恢复分开。
- Ch22：Power Attention 的精确去冗余与实际新增段的换核、特征近似不同。v1 块算法保因果前缀并在当前块直接计算相应特征；Tables 1–2 的 4K PPL 12.8/13.1/14.8 和训练计时 3.1/3.5 分开，不称同质量或服务 SLO。后继 HLA 的多矩状态保持独立。
- Ch27：与 VideoCC 替换标签、RefineX 可执行删除都不同，仅用生成的多字幕给原图文对排序。v1 Table 1 及 §4.1 的大池在同 1.28B 训练样本预算下 52.3 对 52.9，实际入选池大小不相同；真实段保留范围和筛选成本，不认证真值或通用提高。

结论：四段写后通过。独立检查仅限四项 Books，未签整日，未运行代码或 benchmark。
