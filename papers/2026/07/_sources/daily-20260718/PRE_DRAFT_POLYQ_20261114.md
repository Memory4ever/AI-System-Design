# PolyQ — 完整 PRE 草稿

**后到处置：原PRE未通过、未写。** same sole R80发现当前Ch49 2021–2029已有完整Fractional Precision→Physical Layout链，作者实际完整读回同段及4072/4219 trace后改具体NC；旧trace只路由，不当旧有效审阅/公开日证明，也不改其他日报。下稿只保历史拟案，禁止据此写1599位置。snapping→error reassignment留本Report方法细节，不为I配额再复制同链。

Owner：`INFER-TENSORRT-LLM`，Ch49。本人已读精确v1 §3.1–4.4/5.1–5.5/6必要层，当前Ch49 899–912联合width/precision段与1599–1621格式/粒度/LoopVQ前后、相邻Ch48/50职责。已有正文解释nominal bits≠实际format和group metadata、静态width/precision搜索；未见“per-channel bit map→ISA counts snap后再按error重分配→compatible basis保持”的具体交接。若现文其他实际段已承载，可NC；不为I配额新增。

精确位：Ch49 `### 粒度与校准决定谁共享同一份误差预算` 下首段（末句‘这只是容量算式，不是吞吐结论。’）后→‘分组轴还可以跨越共享参数的不同循环’前，一短段+本人唯一末注。双肩不改。

拟主文全文：

同层channels使用不同位宽时，还需把理想精度分配交给可执行的block形状：先按activation加权误差/新增bit提出逐通道升级，再将各位宽的channel数对齐目标LUT或SIMD quantum，并按误差收益重新选择哪些channel升降，不能只给原map补padding。[受限CPU分支](https://arxiv.org/html/2607.14618v1#S3)把最终平均位宽视为接近目标而非恒等的实现结果；随后按位宽聚成静态kernel blocks，只在producer/consumer基底兼容处把permutation吸入weights，其他边界仍保显式shuffle。贪心proxy不证明全局最优，任意normalization/attention也不能未经参数与head语义核验就传播基底。校准/搜索、quanta重分配、packing/编译与全部转换和质量回归都付费；低bit区域、布局或净时延不合时，保较高整数位宽与成熟单格式kernel，不由fractional目标或流量模型宣布无损、零shuffle或服务净速。

<!-- source-family:SF-2026-ARXIV-2607-14618 -->

唯一末注全文：

- `SF-2026-ARXIV-2607-14618` — Daily2026-07-18补Jul17；exact-v1 §3.1–4.4/5.1–5.5/6必要，2+2+2=6，仅per-channel precision map到ISA quantum/error-aware reassignment/兼容basis的静态交接差额深入。保greedy非全局opt、snapping平均预算近似、op/head相容和显式边界shuffle；3model capped质量/128WT2calibration、peak为b1/256prefill与cached256decode模型估计、70.8%为reorder byte模型非time，实际CPU Llama13B同T-MAC可慢8.2%/7.3%，不采结论within2%或全系统0overhead。全部制备/编译和回归费未闭，未核code/复现；PRE/窄位/SAVE/fullselfread/sole实际POST以后到真实事实为准。

采用边界：只收静态分配到实际kernel可执行性这份局部机制，不采完整图零shuffle/精确compiler证明，不把fractional平均bit当某种原生小数位格式；hardware三CPU、质量三model与timing仅Llama2-13B不合成全矩阵性能。全稿与note均不引用宣传速度作为长期保证。
