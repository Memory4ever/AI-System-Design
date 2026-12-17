# 2023-12-12 Daily：独立首批证据与 Books 写前检查

复核者：12-06～12-10 日期隔离作者（非本日作者），2026-12-09 北京时间。独立核 BJT 12-11 窗首批已写入 [日报 §3–4](../../12/README.md) 的十项，与[首批准入](CALIBRATION.md)分开；不签日报 §6，不批准共享写入，亦不作 Books 写后复核。

| 证据 | 独立结果 |
| --- | --- |
| ECLIPSE v1 | [§3.3 和 §4](https://arxiv.org/html/2312.04655v1#S3.SS3)支持固定图像 decoder、单步去除 **prior** 的扩散采样、保留投影和对比约束。Table 2 两个颜色方向及 Table 1 完整 Karlo 的 FID 反侧均支持稿件；为避免歧义，“蒸馏”是利用预训练视觉语言表示/对齐，不是以同规模多步 diffusion prior 的输出作 teacher，也不是把整条扩散图像生成变为一步。仅报告合理。 |
| UDiffText v1 | [§3、表 2 和限制](https://arxiv.org/html/2312.04884v1#S4.T2)确为同合成训练/测试口径下累加 8→40→54→65→76 的序列准确率、有字符定位和推理 latent refine，不能各减做独立边际或把 12 字符当硬编码全域上限。仅报告。 |
| EE-LLM v1 | [§4 表 1](https://arxiv.org/html/2312.04916v1#S4.T1)与 [§5 和图 12](https://arxiv.org/html/2312.04916v1#S7.SS2)支持同形边界梯度加本地出口 loss、正常尾段写 KV 和与下一 token 浅层流水重叠；7B 的 PP4 在两个摘要任务下对 TP1 更快、TP4 重算更快。训练表同配置的时间/峰值相符，保留早退出 token 不经深层重新选取的边界。 |
| Zoology v1 | [§3、表 2](https://arxiv.org/html/2312.04927v1#S5.T2)支持多查询跨位 MQAR、同文其它 token 对照和 11.01/12.90/11.06、2.16/8.68/3.20 的口径。Pile 表的 AR Hits 是基于历史重复/关联的特定标注代理，不是对内部状态做可解释性认证；随机选择在较大组败给 BaseConv。匹配的是近似算术量，非同参数同墙钟。 |
| R-VLM v1 | [表 3](https://arxiv.org/html/2312.04931v1#S4.T3)值与相同指令训练输入相合，检索和均匀对照都取 5×68 tokens。**小修：** [附录 C](https://arxiv.org/html/2312.04931v1#A3)把 2.42 s 定义为第二段（检索 5 块并送 LLM），不是单独 LLM；0.14 s 为视觉提取，作者测单 A100 120 个 60s 视频。附录 D 也有正确取块但仍答错的样例。仅报告。 |
| SparQ v1 | [§3、表 1、附录 E](https://arxiv.org/html/2312.04985v1#A5)支持在线按 query 选通道→整段粗分→选中项精读→用均值补剩余概率质量。按两个轴各存 K 是为连续访问的实现方案，等宽 K/V 假设下加 50% 驻留量且增加写入，不是无条件常量；Llama 2 7B 同评测 SQuAD 为 76.9→70.2。少读不是少存，v1 的读量表不能当作内核/端到端时延。 |
| TENPLEX v1 | [§4.3 和 §6.2–6.4](https://arxiv.org/html/2312.05181v1#S6.SS2)对照重配置和失效三实验。409/538 分钟是 16/8/4 卡模拟调度下到同 loss；8→8 中央瓶颈是另实验；故障假设平均 50 步、可存活模型副本时才避免回放旧 checkpoint。写前要保全状态和同一步身份，不把“有模型块”当 optimizer、数据及进度都一致，不能宣称不中断或 bitwise 恢复。 |
| DeltaZip v1 | [§4、表 2](https://arxiv.org/html/2312.05215v1#S6.T2)支持共享底座与压缩全参 delta，Pythia NI-372 94.23→78.29 阻止无损说法。[§6.2、图 10](https://arxiv.org/html/2312.05215v1#S6.F10)将同原型两执行路径与普通 HF 基线分开；短输出混合矩阵有益，长输出 decode/attention 占比上升、不一定值得改 kernel。基础模型/压缩版本不同不可互换 KV。 |
| SwiftBrush v1 | [表 1、§5–6](https://arxiv.org/html/2312.05239v1#S4.T1)支持一步 FID/CLIP 的取舍与明确训练/组件成本，4.11 A100 GPU 日仅所述 65k iterations 的蒸馏估算。固定教师与更新 LoRA 教师不是两套已经可忽略开销的免费教师；一步失去额外测试时算力可修正的路径。仅报告。 |
| Mixtral 作者技术披露 | [官方发布](https://mistral.ai/news/mixtral-of-experts/)确列 top-2、46.7B vs 12.9B。保留 12-11 技术披露，作者早期磁链另事件；厂宣 6× 等未给可比测量约束，不采。一 token 活跃数不同于权重驻留、通信和 SLO。仅报告。 |

**Books 写前判定（针对独立复核前的现书，不写共享文件）：**

- `MODEL-LONG-CONTEXT` [Ch22](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出)：**有窄差额。** 现有单针限制、单点与组合拆分及 matched-state 诊断；不要补成“长上下文不等检索”复述。可补有可控目标的交错多查询，再对同一自然文本划 AR hits/其它 token，并保留近算力非同参数、随机选择的失败对照。
- `INFER-KV-CACHE` [Ch45 稀疏读](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#读取保留与淘汰先问决策时知道什么)：**有窄差额。** 现有少读/少存、静态/早期可见代理与前取分支；当前 token 的同层 query 通道探测与整段粗排，再对行精读并按两取向常驻 K，是不同的读路径与存储代价。不要以 SparQ 首版给后版实测背书。
- `INFER-KV-CACHE` [Ch45 退出深度](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#改变执行深度也必须补齐未来可读状态)：**有窄差额。** 现有重算和轻量近似补齐；加入完整后段执行但移出 token 交付关键路径、必须满足层/token 状态依赖这一对照即可，不重复训练算法或已有 alias 实例。
- `TRAIN-CHECKPOINT` [Ch35 Resharding](../../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难)：**已有逻辑切片与不可混 step；有窄差额。** 只补活跃副本选择与点到点传输避免中心收集的条件，写出完整状态不在时的退路。旧/新全局坐标、FQN 和按范围求交已在章内，不再补一轮。
- `INFER-CONTINUOUS-BATCHING` [Ch46 异权重合批](../../../../../books/part-05-inference-system/46-continuous-batching.md#只读权重也可能有合批限制)：**有窄差额。** 现有同 base+LoRA 的分组/逐行运行和 KV 身份已覆盖；只补压缩的全参 delta 可分别执行或先展开，连同模型交换成本及长输出路径相近的反侧。无须另建压缩或模型管理分节。

稿件仅首批可继续。除上述措辞小修外，后续必须处理 §5 尚可执行来源/修订、具名日期去重、共享协调后的 Books 实际采用或不采用及其独立写后检查。当前不具备日期级通过条件。
