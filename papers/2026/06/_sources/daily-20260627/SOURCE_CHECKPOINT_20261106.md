# Jun27 单家族 checkpoint — 2606.26290v1

执行日期：2026-11-06（Asia/Shanghai）。首次必要 reader：`jun27_checkpoint_reader`；Report/Books writer：`jun27_checkpoint_author`。只补这一家族，不启动全日发现、其他普通待办或别日。

## 身份、日期与准入复用

[精确 v1 HTML](https://arxiv.org/html/2606.26290v1)及[当前事件页](https://arxiv.org/abs/2606.26290)实际打开。当前仍唯一 v1，未见撤回、勘误或实质修订告示；HiLD workshop 字样不是另一个已证公开正文日期。复用本日 R26 的完整题摘准入与 R34 日门，不从 Submitted 标头重定日期。原件为 [`SUP_BODY_2606.26290v1_20261105.html`](https://arxiv.org/html/2606.26290v1)（360573 bytes）、`SUP_CURRENT_2606.26290_20261105.html`、`SUP_EXACT_2606.26290_20261105.json`；后者精确 DOI/client=arxiv.content/state=findable、Submitted Jun24 18:36:31Z、registered Jun26 01:49:18Z 与 R34 一致。按已核官方公告/发号规则，可能公告区间在 Jun26 北京日内；非证明全球首次公开。

原准入“静态参数更新的适配范围 → 在冻结 backbone 的 MLP 输出流旁增加可压缩递归支路 → 检验任务与适配器状态/注入点的取舍”有效；保原拟 `2+2+2=6`，标准审阅。以下冲突只加深对应受影响命题，不以反侧、工时、访问或 Books 决定降分。

## 实际首次必要范围

HTML 完整题摘，§3–8（机制、主要对照、训练条件、限制），必要 Appendix A/B 的参数与计时口径、C/C.1 的 HSV 解释、D/T3 的长度模式、E 的 parity 反侧、F/T4 的结果冲突、G 的数据量/参数对照及相关 caption。未读全部引用、图像像素、代码或运行实验。[精确 v1 PDF](https://arxiv.org/pdf/2606.26290v1)仅定点核 p8 的截断/局限及 p11/T1–2、p13/T4 原字段；PDF 文本确认冲突并非仅 HTML 转换，p13 截图调用 cache miss，未冒称视觉验证。

## 可采用机制及证明边界

§4 Eq18–23：冻结 backbone；并行 MLP 残差支路以 B 投影输入，经固定于序列时间轴的对角 A 递推，再以 C 和层级 scalar gate 写回。A 的 exp(-exp(.)) 参数化把精确实数特征值置于 (0,1)；不证明浮点全范围、全模型训练或任意门控稳定。B/C 仍训练，时间不变不等参数不学习。LoRA 是当前位置 hidden 的静态更新，不另持 token 递推状态；hidden 本身已有 attention/context，不能推成 LoRA 整模无记忆或原则上不能状态追踪。

固定线性支路可按因果卷积用 FFT 求完整序列，与逐步递推相容；不是把整个 Transformer 变成 LTI，也不是内容选择性 SSM。BT 针对支路已训练系统的输入输出约化，不是任务最小记忆或全模型质量保证。经验 Grammians/校准分布不自动取得精确 Lyapunov/Glover 证书；Eq16 输出外积的维度说明、训练后一般 balancing 与对角执行的衔接、§4 的 top90% HSV 与 epsilon=.01 不等价，均未由原文闭合，不能交付 certified compression recipe。§8 明确 initial training 后再 BT，与摘要 initialized-via-BT 也不宜混成单一已证流程。

## 评价与直接反侧

- §5/D/G 小型任务：DFA 10k train/1k validation、三 seeds；TinyGPT 四层 d_model128。T3 enwik8 在已列配置 BPC 较低，但前两 tier 差值不随 T 单调增长。AppD 同时写 fixed memory reach、给出随 T 下降的覆盖比例，却概括比例增长，不采“更长即记得更多”。AppE/G 的 parity 近 chance、无 HRM 增益；不能照摘要宣称全部状态累积任务胜出。DFA 较小样本下 LoRA 更有效，约2500才追平只限该配置，不是普适样本下限。HSV维度取决模型/训练/阈值，不是任务 intrinsic memory 证书。
- §7：Mistral-7B-v0.1，d32 对 LoRA r16，作者约8.4M参数；5 epochs/lr5e-4/AdamW/batch1/accum8，QuALITY/QMSum held-out10%，NarrativeQA official split。原§7统一4096 max input，后述 NarrativeQA 为5000，保留冲突不补成一致。硬件仅具名双 RTX4090/合48GB；dtype/QLoRA量化细则、seed方差、decode预算/并发/SLO/完整walltime未披，不把相同超参视为调优预算已完全匹配。
- QuALITY .4743 vs .3518 是该实验局部结果。QMSum R1 .2531 vs 最佳 .1641（QLoRA）应区分于 .1477（LoRA/AdaLoRA）；T4 delta行的“vs LoRA”标签与+.0890算术不合。NarrativeQA §7 写 HRM .0391/T4 HRM 行 .1492/delta行 -.1201(-75.4%)；PDF p13 同样存在，不能替作者修表或采精确失败幅度。有限共同结论只是未证全面支配，截断/任务适配可能混杂；不是已因果证明 site 决定适用性。
- §7 gates 接近关闭，frozen-gate capacity probe 不等真实训练支路贡献或质量提升；§8 将 attention-v-MLP 同类型注入对照、mixed injection、冻结gate训练列未来工作。LoRA-attention 对 HRM-MLP 同时改变机制与位置，不能单独归因注入点，也不能由正结果证明 recurrence 唯一原因。
- AppA 宣称参数差≤.1%，T1打印计数/差值并不支持这一精度；只称约同预算。AppB/T2 计时是 MacBook Pro M2/MPS、T512/1024/2048 的epoch墙钟9/70/265秒，FFT与LoRA打印值相同，非所有context/硬件 parity；无计时方差，float32数值核是100随机序列有限误差测试。不能外推 GPU/decode/merged-LoRA/SLO或端到端免费。

## 交 writer 的采用域与重开条件

可比较“可 merge 的静态更新”与“额外维护 token 状态的适配分支”，以及其任务/门控/数据/计算边界；不认证 first method、注入点因果、通用优势、exact参数对齐、端到端等价或全模型压缩证书。训练、校准/轨迹采集、Grammians/BT、FFT临时量、递推状态生命周期、选参与独立质量/成本回归均付费。后两项属于部署所需工程判断，非本文已交付的 serving 实现；代码/复现未核。

拟 owner `TRAIN-LORA`，由 writer 实际正文判 gap/已有覆盖，不为制造 diff 预设整合。强结论只在匹配原始结果/修订解决数值与截断冲突、同 adapter 类型的 placement 对照、准确BT实施与假设、匹配硬件/预算的端到端质量成本证据到达时定点重开。当前支持与直接反侧已足，停止首次必要读取，不把这些强子命题保留扩大成整项受阻，也不授 DAY/FINAL。
