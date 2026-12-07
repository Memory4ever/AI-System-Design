# Complete PRE proposals and exact dispositions, batch2

Not saved to Books yet. Same sole only. Current owner/neighbor/background actually loaded; earlier unchanged Ch21-25 handoffs reused. This file supplies full prose, exact local anchors, full own notes and counterevidence for PRE, not a paragraph-name approval. Necessary deep affected domains for confirmed gaps are the exact evidence domains in EVIDENCE; no default full code/appendix extension.

## D. Chopper -> PLATFORM-MONITORING, Ch67

Gap: current Ch67 `四层指标` / mobile runtime paragraph separates event phases and perturbation, but does not define alignment of serialized hardware-counter runs with unmodified overlapping runtime trace. Ch68 opening owns discrete logs, not profiling-time attribution. Insert immediately before paragraph beginning `当瓶颈已进入融合 GPU kernel 内部`.

完整拟稿：

硬件计数器与真实时间线不能直接拼成同一次执行：某些计数器采集会串行化原本重叠的kernel，因此可保留一份较少扰动的runtime trace，再在独立采样中取得counter，按kernel、算子、层与训练phase的稳定身份对齐。[Chopper的受限训练测量](https://arxiv.org/html/2512.08242v1)提供这种跨粒度诊断分支；对齐恢复的是对应关系，不会把串行化运行的时间戳变回原生overlap。必须同时保留run、配置、计数器组、重复次数与未匹配事件，不能把多轮结果当一个原始sample。

时间损失还应分开有效指令、频率、通信重叠与launch空档：以cycles除峰值clock构造的频率差额是近似诊断，除以overlap比例也不证明唯一因果。八卡MI300X上的FSDP局部对照提出更确定的内存分配与更高clock相关，但没有隔离证明分配策略就是频率变化的原因；全机CPU利用率低也不排除某个关键线程受阻。采集、序列化重跑与端到端无探针复测均付费；身份不齐、clock漂移或重叠近似失效时，保留原trace、粗粒度phase耗时和多种瓶颈假说，不由counter分解批准自动调频、功率重分配或普遍训练净速。<!-- source-family:SF-2025-ARXIV-2512-08242 -->

完整Review note：

- `SF-2025-ARXIV-2512-08242` — Daily2025-12-11补Dec10；Chopper exact-v1 III/IV/V必要域与VI边界，2+2+2=6。只采用跨run counter/runtime identity、粒度与频率归因资格差额；保serialized采样、overlap/launch定义、8MI300X/Llama3-8B BF16/FA2/FSDP配置与DVFS假说，不授CPU局部无瓶颈、因果调频或功率重分配实现。未复现；完整PRE/现场SAVE/selfread/同sole实际POST仅本日canonical，Draft。

## E. Magneton -> PLATFORM-MONITORING, Ch67

Gap: current component replay paragraph after external-meter discussion owns measurement window/cache limits, not cross-system equivalent-work selection and mismatch-to-configuration diagnosis. Insert immediately after that full `组件执行短于计数器可分辨窗口时` paragraph, before `SLO 应说明事件`.

完整拟稿：

有了能量读数，还须决定比较的两份工作是否等价。同一模型功能可由不同算子、layout或融合方式实现，直接比较API名称会漏掉对应；可先按tensor/dataflow和图的共同支配关系提出等价子图，再比较相同输入下的能量，沿实际GPU调用路径回溯kernel或参数分歧。[Magneton的受限差分诊断](https://arxiv.org/html/2512.08365v1#S4)将能耗热点与可修改配置区分开，却不让tensor谱相同变成语义证明：不同tensor可以有相同奇异值，有限输入的匹配F1也不覆盖所有输入。对应关系、输出容差、真实任务与性能约束必须共同保存，低能耗但改变质量或更慢的实现不能直接叫浪费修复。

重复执行算子能扩大功率观察窗口，仍不恢复原生并发下的能量归属；调用路径分歧只是根因候选，须通过实际改配置及完整无探针任务重新核验。作者九个系统中的issue样本、GPU计量和开发者确认不代表所有问题都能检出，CPU polling几乎不改变GPU能耗时就可能漏掉。图匹配、trace、重放、独立功率校准与修复后回归全部计费；等价性、能量边界或输出质量不足时，保留原实现、粗粒度计量和人工诊断，不由更低局部Joule或已报issue签发通用节能、生产SLO与自动修复。<!-- source-family:SF-2025-ARXIV-2512-08365 -->

完整Review note：

- `SF-2025-ARXIV-2512-08365` — Daily2025-12-11补Dec10；Magneton exact-v1 §3–6，2+2+2=6，实际纠错/能耗归因必要深入。只采用等价工作候选、counter窗口与GPU调用分歧诊断资格，保谱匹配非语义证明、replay与native差异、输出/性能容差、CPU漏检和有限case；作者确认不冒独立PR复现。未核代码运行，完整PRE/SAVE/selfread/sole实际POST仅本日canonical，Draft。

## F. Norm discrepancy -> MULTIMODAL-REPRESENTATION, Ch23

Gap: actual stage2 projector bottleneck paragraph explains width/information interfaces, but no forward norm versus backward-scale contract. Adjacent InternVideo paragraph owns teacher/noise objectives; Ch24 owns generation factorization, not modality entrance scaling. Insert after complete paragraph beginning `当目标以理解为主、数据有限` and before `感知encoder的预训练目标也可分阶段承担不同责任`.

完整拟稿：

维度匹配后，还要检查模态入口的数值尺度：在pre-norm残差主干中，若不同token获得相近大小与方向的更新，较大原始范数会使同样更新造成较小转角。因此视觉projector的输出宽度正确，不代表它与文字embedding具有相同更新动态；但相近更新这一前提必须测量，不能由pre-norm名称或静态范数比直接推出信息失联。[受限范数对照](https://arxiv.org/html/2512.08374v1#S3)自身也报告离散视觉词表模型具有大范数差、却没有相同更新不对称，说明表示形式和实际更新几何不可省略。

一种局部干预是在projector后增加归一化，并按文字embedding平均范数初始化gain；这又把前向对齐与反向学习分开：很小gain会缩小传向上游的梯度，反向补偿可恢复其量级，却改变了优化路径，不是普通LayerNorm的完全等价实现。应共同保存encoder/projector、文字尺度、gain/bias、梯度补偿与数值下界，分别验模态更新和完整任务；局部LLaVA式对照中补偿对两个backbone的收益不同，不能宣布普遍更优或已经证明attention必然塌缩。额外训练、统计与梯度处理都付费；动态、稳定性或质量不合时，保原projector与较窄已验尺度干预，不以更整齐的范数、同步曲线或注意力图替语义保真签字。<!-- source-family:SF-2025-ARXIV-2512-08374 -->

完整Review note：

- `SF-2025-ARXIV-2512-08374` — Daily2025-12-11补Dec10；exact-v1 §3–5/AppendixB,D,E，3+1+3=7。只整合模态入口forward norm/backward scale及architecture条件差额；保固定更新/角度/对称旋转、固定tan乘积与近似协方差等理论前提、Ovis反例、GWC非单调和seed42局部LLaVA训练；不采用普遍塌缩定理或净速。未复现，PRE/SAVE/selfread/同sole实际POST仅本日canonical，Draft。

## G. InfiniteDiffusion -> MULTIMODAL-GENERATIVE-PARADIGMS, Ch24

Gap: actual pyramid-continuation and active-window paragraphs limit long generation, but no unordered spatial random-access consistency contract. Insert after `SF-2025-ARXIV-2511-04675` body/marker, before paragraph `跨尺度控制的训练预算还可与部署采样律分开调整`.

完整拟稿：

生成的扩展方向也不必是一条时间前缀：若用户能先查看任意空间坐标，再回到旧区域，普通顺序拼tile就会使内容依访问顺序改变。可将世界划成固定重叠窗口，为每份噪声与条件绑定全局坐标，按固定权重累计局部贡献，并缓存已处理窗口及累计分子/分母；查询时只展开影响当前区域的依赖halo。[InfiniteDiffusion的受限构造](https://arxiv.org/html/2512.08309v1#S3)由此提出可重复随机访问，而不是每次重新独立抽一张看起来相似的图。条件、seed、网格、权重和处理记录都是生成状态，任一改变都可能使旧区域不能按原约定复现。

有界的是固定查询大小、步数与层级下的活跃计算，不是整个已探索世界或外存永不增长；依赖halo随去噪步数扩展，原分析给出O(T³)代价。更少步的蒸馏又有质量损失，顶层prior不一致也会破坏跨区域连贯，数学确定性不替实现中的并行数值顺序验证。窗口缓存、层级条件、全部采样/解码与独立拼接及回访测试都计费；条件支持、复访一致或预算不合时，保有限画布、顺序生成与可信固定锚点，不由无限坐标、局部低显存或tile计时批准无限全局一致、任意交互SLO或真实环境状态。<!-- source-family:SF-2025-ARXIV-2512-08309 -->

完整Review note：

- `SF-2025-ARXIV-2512-08309` — Daily2025-12-11补Dec10；InfiniteDiffusion exact-v1 §3,5–7，2+2+2=6，随机访问状态/有限支持具体gap必要深入。保固定query/T/层级、O(T³)、cache/ledger增长、顶层prior与distill/tiling质量代价；tile7.60/2.40s不授TTFT/交互SLO，未核bitwise并行或游戏运行。完整PRE/SAVE/selfread/sole实际POST仅本日canonical，Draft。

## H. PAVAS -> MULTIMODAL-GENERATIVE-PARADIGMS, Ch24

Gap: actual ProPhy/retrieved-memory paragraphs limit physical proxies, but not the shared-estimator dependency between quantitative physical conditioning and its consistency metric. Insert after ProPhy complete paragraph/marker before `流式去噪还可把单帧经历的采样轨迹`.

完整拟稿：

物理条件还可从语义类别前进一步，成为显式估计的数值：由视频估质量和三维速度，映成动能等代理，再用adapter调制声音生成器，让碰撞强弱不只依外观相关。[PAVAS的受限分支](https://arxiv.org/html/2512.08282v1#S3)提出这种条件接口，但质量、深度和速度来自VLM/视觉模型估计，而非真实秤量、测距或接触测量；噪声、遮挡与尺度错误会进入声音条件。它仍是生成先验，不是物理守恒求解器，也不构成机器人接触状态。

评价若再次用同一组估计量计算物理一致性，就与条件共享误差：较高一致性可能说明生成器更服从自己的代理，不证明音量或接触事件更接近真实物理。应另验独立量测/人工同步与内容质量，分别保存估计器、单位/尺度、无对象和遮挡处理、adapter及音频采样率；不同频率、文字条件或模型规模的对照不可拼成同预算收益。估计、训练、音视频编码、完整生成和独立评价均付费，部分同步消融仍会反退；物理量、时序或净质量预算不足时，保原视觉条件音频、较窄显式事件或可信测量，不由能量名称、共享估计的一致性分数或小adapter批准真实守恒和生产实时。<!-- source-family:SF-2025-ARXIV-2512-08282 -->

完整Review note：

- `SF-2025-ARXIV-2512-08282` — Daily2025-12-11补Dec10；PAVAS exact-v1 §3–5，2+2+2=6，量值条件/共估计评价具体gap必要深入。保VLM/CUT3R估计与APCC共享偏差、16k/44.1k及文字/规模不齐、272事件/15人局部评价、同步反侧与全部费用；不授真实质量/动能、守恒或实时。未复现，完整PRE/SAVE/selfread/sole实际POST仅本日canonical，Draft。

## Other ready dispositions, not easy whole-family NC

- 08123/08131: Books暂缓, required calibration metric/objective sign and implementation definition remain disputed; Ch72 generic attack-access principles do not close this center. No Books write of disputed calibrated-transfer guarantee.
- 08228: Books暂缓 on quantitative reflection/correction conclusion, Table2/Table9 disagree. Actual Ch66 paragraphs on per-step object grounding versus logic and reference entailment separately carry subclaims; not familyNC or removeP/5.
- 08240: Books暂缓, exact additive mask/shape unresolved and timing tables explicitly placeholders. Generic lossy bottleneck coverage does not close dual-channel executable interface or measured efficiency.
- 08317: Books暂缓 on strict bound/regularizer stability, not entire manifold-learning principleNC.
- 08329: Books暂缓 on center content-coupling causal claim dueAlg2 confound; one-detector detection facts remain report-only evidence, no universal protection failure.
- 08330: specific已有覆盖 `MULTIMODAL-REPRESENTATION` stage2 InternVideo paragraph and `MULTIMODAL-GENERATIVE-PARADIGMS` self-distillation stopgrad paragraphs: distinct denoising/representation consumers, frozen targets/teacher identity, gradient boundaries and multiobjective nonmonotonicity. PointDico's multiscale/DIP local architecture and its dataset-specific gain do not change those choices; no broad generative=better representation adoption. This compares the central gradient-routing/teacher-complementarity mechanism, not just the word3D.
- 08358: specific已有覆盖 `MULTIMODAL-REPRESENTATION` depth-motion prior, dynamic-mask static-BA paragraph and reference-frame tracking paragraph: camera/object decomposition, uncertain static support, consumer-specific depth/tracking/pose and arbitrary-scale limitation. Its new-point tracking/clip-global optimizer is a local implementation refinement; no action dynamics or real-time guarantee inferred.
- 08366: specific已有覆盖 `AGENT-PLANNING` postcondition/replanning and graph-subgoal paragraphs plus `AGENT-REFLECTION` thresholded self-review/STOP-not-outcome paragraphs: hierarchy and observation-conditioned revision preserve intent but self-score cannot certify completion. DuSAR selfscore thresholds/K10 and task-specific token counts do not change that long-term choice; no demonstrations universally inferior claim.
- 08404: first-event check remains ordinary due explicit IC2S2 signal; no Books adoption before bounded earlier-body check. Read evidence retained.
- 08269/08325/08406/08410: owner comparison still ordinary, not presetNC/hold. All formal standards already complete; no source-access request invented.
