# Jun27 — root 首次必要 Source

只接writer具名分配的26287/26441/26285/26387/26493/26515；复用本日各已成准入、精确日门/current notice，不因工作量或Books决定改分。root不是本日独核者；sole reader验必要，writer另核actual owner/采用差额。本文件不授Books或日级完成。

## 26287 GeMoE — ready

[Exact v1](https://arxiv.org/html/2606.26287v1)。原件：[`SUP_BODY_2606.26287v1_20261105.html`](https://arxiv.org/html/2606.26287v1)，本次官方HTML实际获取成功；MathML alttext保留。实际读§3–4/Eq1–13、T1–5、A/Alg1、B1/T7和B3/T9；未读无关可视化/全参考，未核代码或复现。

Router与独立linear count predictor均读token hidden；后者softmax期望经round/STE选k。Entropy在训练时提供pairwise排序监督，另有CE/load balancing，不是推理时直接读取“真实不确定度”。冻结experts不等冻结router或无训练成本。MolmoE/DeepSeek-VL2受限训练，A800-40G效率表；FP16/2048最大训练长度/每GPU16来自T7，不代实际推理输入输出长度、batch、并发或SLO（Not Disclosed）。

独立边界检查：相同gate weights而不同expert条件输出，可以有相同H却不同增量gain；§3.3未给hidden FFN到独立predictive probability的等价构造，MDL是解释/代理，不授最优性。反向/去entropy消融同时改变平均k，未固定费用。T9四项GeMoE均值实际41.845、非印43.58；MMLU/GSM有反退，不采普胜。T3 weights/resident memory未减；activation sparsity不等同HBM或端到端收益。T7 signed margin与Eq12/pseudocode的实现口径未闭，不补recipe。

建议最小采用：将expert身份与数量控制分开、训练proxy-v-真实质量/预算分责；count head、排序/负载loss、ragged dispatch、调参/回归均计费。实际owner及已有覆盖另核，保fixed-k退路；不授entropy为事实置信度或服务保证。

## 26441 GPUSparse — ready

[Exact v1](https://arxiv.org/html/2606.26441v1)。原件：[`SUP_BODY_2606.26441v1_20261105.html`](https://arxiv.org/html/2606.26441v1)；官方HTML实际获取成功、精确v1标题/身份已核，不借当前v2。实际读§3–5/Eq2–5、§6.1–6.4/6.8–6.10/6.12及§7，含相应对照表；未核代码/复现、未遍历其余多GPU/BEIR切片，不作这些采用。

机制：按term存连续int32 doc-ID/FP32 score posting，warp padding与offset/真实length；query×term programs逐posting atomic累加至[B,N]，融合原逐term PyTorch launches。另一个doc-CSR gather无atomic却扫描更大人口，说明少做工作和高带宽利用率不是同一目标。它没有发明scatter加法；source自己把SPARe相同表达式的融合实现作直接对照。

限定测量：H100 80GB/CUDA12.4、SPLADE-cocondenser-ensembledistil/MS MARCO；CPU Xeon单线程Pyserini与GPU batch500之比不授同费用单请求加速。FP32索引/累加不是模型量化；actual文本长度、在线并发/排队、SLO未披露。§6.10的1M/B128 encoding+score共46.4ms，除128的0.36ms是摊销不是请求延迟；8.8M E2E只是估算。§6.8 full规模实测峰值44GB，不能只计索引或称GPU共驻留免费。

独立必要边界：unpruned实数求和与有限精度bitwise/ranking相等不同；T10的100K R@1000=.9989直接反对“所有≥.999”的字面保证，三位聚合metric相同也不证所有结果一致。§5 crossover式的带宽比约.006，不蕴含必须接近全扫描才会反转，不能普遍宣称work-efficiency永远压过utilization。padding -1必须与实际length/地址mask及清零buffer共同正确；展示伪码未核实现，不自签exact runtime。

建议最小采用：将检索表示、posting布局/执行与batch完成时延分账；按稀疏选择性比较work/通信/利用率，包含[B,N] buffer、top-k/encoder、索引制备/重建和服务共驻留费用。无增删支持时保full rebuild/版本切换边界；低batch/资源不足保CPU WAND或明确近似检索。候选不因已有主题覆盖而撤，actual owner/是否有新增论点由writer另核，sole reader独核；不授新kernel已验、排名bitwise等价、普遍快于CPU或生产SLO。

## 26285 TEMPO-Diffusion — ready

[Exact v1](https://arxiv.org/html/2606.26285v1)，官方获取的本日[`SUP_BODY_2606.26285v1_20261105.html`](https://arxiv.org/html/2606.26285v1)。本日R26/R34准入/日门/current层复用；首次读§3威胁模型/训练语义、§4设置、§5核心结果/限制及T1–3；未运行攻击、核实现或遍历额外sampler/数据集附录，不提供攻击recipe。

攻击者训练并分发整份模型供受害者合成训练数据；不是已证能低权限改可信checkpoint。所称时间是逆扩散step，不是墙钟；训练关联集中于部分step/类别，普通初始噪声仍可产生少量恶意样本，因此仅查外来输入trigger并不覆盖此威胁。采用域只到生成器→合成数据→下游classifier的权限传播，不能由clean指标/FID小变自签无后门。

直接反侧：小class-conditional DDPM、CIFAR10/GTSRB/CALISA和ResNet-50，不是大foundation/道路实车证明。T1自然噪声与显式trigger、victim与arbitrary类必须分开；DDPM/DDIM改变结果，非victim有非零反例，§5.3明确下游严格one-to-one目标未实现，不能只报高ASR。T2文字“约12%”与所列clean基线/差额不一致，不合并；T3 recovery成功不等部署上可识别/已消除，不能把部分未测试防御称已绕过。训练/推理硬件、精度和完整费用未披露，不捏造SLO。

建议最小采用：可信生成器artifact/类别与sampler-step配置、派生数据lineage和独立下游行为分验，审查覆盖无外来trigger的自然生成；支付重采样、分层检测/反演、人核和下游重训成本，保可信真实数据/已验生成器/隔离与回滚。实际owner差额另核。端点/窗口伪码不作为已验recipe，局部backdoor现象不授任意模型全程不可区分、全部防御失效或精确targeting。

## 26387 visual VIGIL — ready

[Exact v1](https://arxiv.org/html/2606.26387v1)，官方本日[`SUP_BODY_2606.26387v1_20261105.html`](https://arxiv.org/html/2606.26387v1)；R26/R34已有准入/日门/current复用。实际读§2–4/Eq1–8/T1–6、§7/Alg1、§8/9/10/12相应表；未核代码/训练实现、未做像素图验或复现，不称看到了真实内部推理。

最小机制：固定图文token/位置/projector输出，在每层阻断text-query→visual-KV，构成配对seeing/blind；同一winner的两个policy/reference log-ratio相减，两份reference各用匹配mask，另加DPO/hard-negative项与动态gate。可采用的是介入定义与reference职责，不是换黑图等价、免费第二路或像素真值认证。原件§8为120K池/混合任务，§10分别有25%与100%数据；不是全表同费用。

独立必要反侧：masked模型分布不自动等于对image边缘化的文本分布，winner池期望也非模型联合分布期望，Eq3–4不能无条件认成PMI/CMI或do-causal proof。增大gap可只降blind likelihood，不能自签seeing正确；Eq7取绝对gap也会在大负gap时减弱约束。固定lambda/BT surrogate不是已解MI约束，alpha per-sample公式与per-batch实现/gradient口径未闭，不补recipe。S12 entropy与VIG表是代理读数，不是信息论证明。

评价限制：T4把与T1 Adv相同的82.8标Rand，不能混算效果；可选图例/attention框与首视觉premise的VCC judge都不证真实因果路径。VCC的300人核/92.3%不是全偏好标签真值。文本保留只有两任务三seed，非无能力税保证；两模型规模不成scaling law。A100/H100、7B/72B/full fine-tune/一epoch有披露，完整序列/在线SLO未披；复用encoder不自动消除LLM额外前后向，<1%/70%不作通用性能采用，保全部hard-negative、reference、双路和独立回归费用。

建议由writer核actual owner：若有新增，窄承配对访问介入与reference mask匹配、代理信号/真正grounding分验；强MI/因果、全部模型胜出与免费成本均不采用。原拟分不因费用/Book决定改；必要理论争议及是否影响剩余采用域交sole reader判断，不预I/NC/H。

## 26515 Frame Forgetting Network — ready

[Exact v1](https://arxiv.org/html/2606.26515v1)，官方本日[`SUP_BODY_2606.26515v1_20261105.html`](https://arxiv.org/html/2606.26515v1)。R44/R46准入/日门/current复用，v3/ECCV不倒灌；本次读§2–4/6、Eq1–7/T1–8及直接图caption；未核代码/复现/全额外消融。作者GitHub当前README同研究但未见具名更早公开声明，accepted不作publicday。

机制是缓存离窗样本适配前feature、用时间conditioned backbone作feature恢复，另以前瞻预测残差与历史feature相似性决定是否适配；冻结task head但训练期还有有标签任务/SSL联合训练。不是精确撤销一个旧梯度，也不是数组滑窗running-sum天然等价。旧feature producer/时间、当前参数、buffer与SSL监督各有状态，不能把feature匹配叫隐私删除。

直接重要边界：§2.1声称不看未来，但§2.4/2.6实际比较真实x(t+1)与预测，再决定x(t)更新/推理；至少要承认一帧lookahead/延迟，不与strictcausal基线等访问权限。Eq2原印非标量而Fig3称L2；Eq4/5 similarity索引/聚合、buffer N/W及阈值样本域未完全闭，不补统一recipe。CLT不使单点surprise为Gaussian或一sigma成风险门。Feature跨参数版本的可比性、skip与forget时序仍须核实现。

有限A100 80GB/Adam/3seed平均、TTT-MAE/Mask2Former/VideoDepth/DINO视频实验，不证大VLM或任意3小时流；precision/分辨率/在线并发与SLO未披。0.7s每步非高FPS实时；冷启动正文60帧/42s与主配置W50不一致，须分账，保前瞻/feature缓存、恢复梯度、预测与回归费用。不同SSL/temporal/backbone配置不把收益唯一归因于‘只三帧’。

建议最小采用仅到有延迟预算的参数状态恢复/条件更新分责、信号非真值、真实访问权限与净费用；实际owner/现有覆盖由writer核。不能采用严格无未来、常数全内存/精确窗口最优或法律/隐私遗忘保证。

## 26493 TwoTower — ready（保留有限首公开边界）

[Exact v1](https://arxiv.org/html/2606.26493v1)及本日精确raw已获取。paper原HF collection本次404，官方NVIDIA Labs替代model的[immutable commit 0ea6f1b](https://huggingface.co/nvidia/Nemotron-Labs-TwoTower-30B-A3B-Base-BF16/commit/0ea6f1b635a450241a5800565451b394c2f4b912)原件保存为`SUP_TWOTOWER_HF_COMMIT_0ea6f1b_20261105.html`；实际time字段`2026-06-05T01:48:02`/title GMT，卡已有两tower/frozen-context/2.1T与同聚合数字，但逐任务表待填且注report公开后填arxiv。这是具体早同core线索，不是已证Jun05 publicday；repo createdApr11和ModelDates训练期都不代公开日。

已发sole reader；其同R56原则完成NVIDIA官方题名公告有限检索，尚无datedpublicbody，不把可能私有→公开历史变全球firstdate失败。继续使用本日arxiv Jun26联合界，保留尚未证明更早公开的限界；不扫全HF史/权重，不把当前卡当v1运行验证。

首次实际读v1§2–4/Alg1–2/T1–4；未核训练/推理代码、权重、全sampling附图或复现。两塔同AR backbone初始化，冻结context塔只读clean prompt/已完成块，提供逐层KV/Mamba边界；denoiser在当前noisy块内双向attention、读对应clean层state，Mamba保因果。每次refinement读同一prefix，整块完成后才由context塔推进持久状态；块内高置信unmask与跨块prefix commit不是一个提交层。训练可全clean context一次，但当前/未来clean KV不得给本块，Mamba需前一块边界；chunk size与训练block边界绑定。

必要边界：额外常驻context权重与瞬态denoiser工作区不因单persistent prefix cache而免费；冻结AR塔不令diffusion分布等于AR，更不构成exact speculative验收。损失省略理论1/t权重，只masked均值；预算末步强制填完不代表全部过置信门，代码guard未核。训练/采样block size不匹配有明确灾难反侧，不能仅线上调大块提速。内部两phase约1.4T与released三stage约2.1T须分人口，不凭数字差强造同一配置错误。

作者BF16/2×H100、base benchmarks与有限质量/吞吐trade-off；实际input/output长度、batch/并发/SLO和全部seed未披，98.7%均值藏code/math退步，不入正文作普遍2.42倍。冻结/共享消融还有容量/目标差，额外phase也改变训练量，不授唯一因果。只统计answer-producing blocks的100题traces不代全服务人口。支付额外训练、双权重、context prefill/块后推进、全部refinement及dispatch/回归费，保单塔AR/较小匹配块退路。

建议writer核actual owner，仅承clean/noisy状态的独立权重与持久/瞬态提交接口，不授所有AR架构可无损转换或runtime已验。首次必要已交sole reader，不预I/NC/H；具名早artifact若获真实更早公开证明，只重开本family日期/新增资格，保已有有效技术阅读。

## 本片交接

六个正式具名首次必要均已交writer与sole reader；26493仍保首公开有限边界，不冒全球首发保证。root未写本日Report/canonical/REVIEW或这些Book正文；无新增发现、评分或日级完成声明。有效原件与本片分析保留，后续只由实际新反例定点重开，不第三重读整篇。
