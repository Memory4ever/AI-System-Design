# 08-19 · 最后五项独立读回与两条日期边界

复核人 Popper。唯一窗口 2025-08-18 北京自然日。对读[日报 §3/4](../../19/README.md#3-候选与判断)、[同日官方 CS 公告原件](arxiv-cs-20250818-official.html)、五份固定 v1 的必要段与表，以及 ROADMAP 所指的现有章节。只核 New #20/#223/#322/#360/#367 及 #66/#78 的日期边界；不重读先前已经签过的材料。

## 五项实际证据与 Books

| 具名项 | 固定 v1 和报告结论 | 实际 Books 处置 |
| --- | --- | --- |
| #20 VSF，5 | [§3.1–3.2、§4.5–4.6、Table 2、Figs. 6/8](https://arxiv.org/html/2508.10931v1#S4.SS5)。给负面条件的 value 另一路径；SD3.5 的联合注意力还要隔离被翻转的那份条件，不是零额外 token。VSF/NAG 的负向 0.545/0.220、正向 0.870/0.993、画质 0.952/0.968 均对；画质是裁判分，明显失真也能获高分。扫点 66/287/10 次，前 100 提示、单种子，不把挑出的前沿或跨产品外表签成通用质量或速度。通过。 | 仅报告通过。[Ch24 引导改动与去噪成本](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L644)已有引导、计算与质量的核算；本项的 value 路线确有区别，但现有局部评测不足以批准新的默认引导规律。 |
| #223 NeMo，5 | [§§3–4.2，Table 3](https://arxiv.org/html/2508.11348v1#S4.SS2)的 ViT/CIFAR10 是标准整模/MwT/NeMo ACC 77.20/75.19/76.57，后两者 NRR 20.53%/8.03%。ViT/SVHN 的反侧是 **MwT→NeMo**：ACC 92.89→92.78、NRR 28.38%→9.21%；标准整模为 94.34，不参与这组箭头。§4.2.2 把后 11 个 encoder 的 NRR 与覆盖 12 层的 WRR 分开。通过单行读数；建议在稿中补出 SVHN 两端名称，不迁移到参数或墙钟。 | 仅报告通过。[Ch21 的独立模块与 Router](../../../../../books/part-02-model/21-moe.md#L975)处理执行图、路由与驻留；按已知类子集拆神经元并不产生 token Router，也没有可移到该章的运行时证据。 |
| #322 Finite-Width NTK，5 | [v1 §§3–6、附录 H](https://arxiv.org/pdf/2508.11522v1)：初始化 MLP 的 Jacobian 核、一阶学习率描述、逆宽展开及递推成立。§5.2 的临界深度行为与 §5.3 的齐次激活是两条结果；§5.3 消去的是同输入的 **NTK 均值的领先逆宽修正**，并非单次初始化或整个核；§6 的有限采样不能扩大该理论口径。主要证据通过；请把稿内“对角结论”明写为“§5.3 同输入 NTK 均值”，把 §5/6 加入证据定位。 | 仅报告通过。[Ch4 的联合随机极限与局部 NTK](../../../../../books/part-01-worldview/04-why-models-learn.md#L429)已经区分局部模型、有限宽验证与真实轨迹。图展开是实际理论增量，但这一 MLP 初始化结果不改 Ch4/Ch5 的学习与表示边界。 |
| #360 CoreEditor，5 | [v1 §§III-D/E、IV-D/E，Tables II–III](https://arxiv.org/html/2508.11603v1#S4.SS4)：完整 0.281，几何由语义对应替代 0.351，去语义仅剩几何 0.294；同方法自动/人工参考 0.283/0.281 是另一表。大变形失败不否定局部保形编辑；Met3R 不等物理验证。通过；建议把“移去几何”写成“改用纯语义对应”，不暗示移去全部对应。仅限良性场景编辑。 | 仅报告通过。[Ch24 的跨视角修复及几何验收](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1087)已分开参考、生成一致和真实几何核验。本项提供新的局部实现与指标对照，不替主要命题。 |
| #367 MRGD，6 | [v1 §§3–4，Tables 1/4](https://arxiv.org/html/2508.11616v1#S4.SS1)：两类 reward 改候选选择，不改基座权重。Table 1 的“同预算”只签固定候选设置（k=30、T=1），不签同 FLOPs 或秒数；w=1→0 的 COCO 实例幻觉 4.53→24.20、召回 76.04→85.23 对。Table 4 同 vLLM/A100 的 greedy、@10、@30 为 1.35±0.49、6.79±1.93、14.78±4.38 s；是作者解码计时，异框架 beam 不作单因素，不能代 SLO。读数通过；请在稿中用“固定候选设置”替换“同 MRGD 预算”。 | 仅报告通过。[Ch20 的生成、裁决与独立验收](../../../../../books/part-02-model/20-sampling.md#L709)已经分开候选预算与判分责任。错报/漏报双轴是静态视觉描述的局部证据，未改变通用搜索规则，也不证明属性、关系或视觉真值。 |

## #66 / #78：日期保留项

- **#66 Hell or High Water：** 实核 New #66、[精确 v1](https://arxiv.org/abs/2508.11027v1)和[官方 COLM 预论文集](https://proceedings.colm.cc/paper_files/paper/2025/hash/80e77d9ed2f74dcaf1a42cb1a2593559-Abstract-Conference.html)同核。预论文集未给可用的早期公开日期；定位到 [OpenReview 正常 forum](https://openreview.net/forum?id=Zk224WPT42)时出现浏览器验证，即停，未调用替代入口。作者的固定 README 提交（08-14T19:00:42Z，08-15 BJT）及现在可读的 PDF 均不能倒推当时匿名可读。未证实更早首次公开或本窗相较早件的实质增量。
- **#78 MV-ScanQA：** 实核 New #78、[精确 v1](https://arxiv.org/abs/2508.11058v1)和[当前作者项目页](https://matthewdm0816.github.io/tripalign-mvscanqa/)均含跨视角问答、TripAlign 与 LEGO；实际项目页含分层，但读不到历史公开日。项目页的 Wayback Availability 未取得证据（直连 TLS 未建立）；无快照证据不等没有公开过。直接解析[出版方注册元数据](https://api.crossref.org/works/10.1145/3746027.3758244)，10/27 为 `published-online`，不是项目页公开日。作者的固定 README 提交（08-15 23:58Z，08-16 BJT）不当公开事件。ACM 既有 403 未重试。

两项都承认 08-18 BJT 的 arXiv 公告事实，不按提交时刻重归属，也不据公告声称整个家族首次公开；日期/版差无法确定时，仅留 §5 与[具名尾段覆盖](COVERAGE_TAIL.md#七条具名后批的实际停点)，不进入 §3/4 正选或 Books，不支持无遗漏断言。只在可独立定日的同核公开原件或确凿的本窗实质增量到达时重开，不要求扩大搜索。

## DAY 停点

**本次不签 DAY。** 五项只需上述定点口径与写回，不必重审论文或改书。实际 §2 arXiv 行仍写“未完成”、§5 仍列已通过的 MoNaCo 点修为可执行且未列这两条日期限制、§6 的 Qwen/点修/Books 仍显示待核。作者将三处与实际覆盖及既有回执对齐、给日期保留项直接锚点、列定点重开条件之后，再读回日级结构；五个机构历史目标域与一个用户停查源可以隔离，不宣称无遗漏。MoNaCo 和两项 Books 复用[点修回执](INDEPENDENT_TAIL_20261123.md)，前三条新增复用[实际证据回执](INDEPENDENT_TAIL_EVIDENCE_20261123.md)，Qwen 和机构复用[已落盘读回](INDEPENDENT_READBACK_20261123.md)。未改日报、Books、索引或 State。
