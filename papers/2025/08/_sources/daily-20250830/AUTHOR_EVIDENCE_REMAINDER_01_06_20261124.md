# 08-30 · 作者证据：具名补集第二节前六项

范围：仅 [Pascal 准入回执第二节](INDEPENDENT_ADMISSION_REMAINDER_20261124.md#其余十二项)的 #24、#59、#69、#75、#85、#110；供 [08-30 日报](../../30/README.md)作者与非作者复核者接手。检查日为 2026-11-24 BJT；日报窗是 **2025-08-29 BJT**。本文是作者标准审阅和 Books 建议，不是独立 Evidence、Books 审核或整日验收。

身份：实读[当窗 arXiv 官方 CS 原榜回放](https://web.archive.org/web/20250829113836id_/https://arxiv.org/list/cs/new)的本地同 SHA 副本 `5aaa87f8f1c07ec9e3c43e0e1626b2ded32c163bdc2658b20625d9009834dd2f`，页头 Friday, 29 August 2025，六个榜位和 ID 均在 New 区，与准入回执相符；不以提交或回放时刻定首分。六个固定 v1 HTML 均实取；当前 arXiv 摘要页已查可见版本、撤回与勘误标记，未用后版替换，DALI 和 DGPO 后续修订不回填。#24 [BMVC 正式条目](https://bmvc2025.bmva.org/proceedings/666/)和 #69 [COLM 正式稿](https://openreview.net/pdf/f1fc281cc94ab858757534be1c0097d1b92201cc.pdf)仅辨同家族；#110 arXiv 标 IEEE 接受，并非已证窗前正文。这里确认当窗 v1 公告，不宣称全球首发。

| 榜位 / 固定版本 | 当窗公告 | 准入评分沿用 | 作者证据 | Books 建议 |
| --- | --- | --- | --- | --- |
| #24 [CHAIR-DPO v1](https://arxiv.org/html/2508.20181v1) | 2025-08-29 | 2+1+2=5 | 标准完成 | 仅报告 |
| #59 [SwizzlePerf v1](https://arxiv.org/html/2508.20258v1) | 2025-08-29 | 2+2+2=6 | 标准完成 | 已有覆盖，`INFER-TENSORRT-LLM` Ch49 |
| #69 [视觉探针 v1](https://arxiv.org/html/2508.20279v1) | 2025-08-29 | 2+1+2=5 | 标准完成 | 已有覆盖，`PLATFORM-EVALUATION-SYSTEM` Ch66 |
| #75 [DALI v1](https://arxiv.org/html/2508.20294v1) | 2025-08-29 | 2+2+2=6 | 标准完成，仅仿真 | 已有覆盖，`MULTIMODAL-WORLD-MODELS` Ch25 |
| #85 [DGPO v1](https://arxiv.org/html/2508.20324v1) | 2025-08-29 | 2+2+2=6 | 标准完成，仅良性静态 QA 和聚合指标 | 仅报告 |
| #110 [CoFormer v1](https://arxiv.org/html/2508.20375v1) | 2025-08-29 | 2+2+2=6 | 标准完成 | 仅报告 |

## #24 CHAIR-DPO：压低对象错误不能只看错误率

**证据。** [§3.2–3.3/Fig. 2](https://arxiv.org/html/2508.20181v1#S3)从同图同问题的两条模型答复中，用预训练检测器给出的类别表加同义词匹配计算 CHAIR_i（未被类别表支持的对象提及次数 / 全部对象提及次数），以低错率者偏好训练 DPO；过滤等分对，不产生人工偏好真值。App. A.1 在 500 个留出样本上以 micro-CHAIR_i 选 checkpoint；[App. A.2](https://arxiv.org/html/2508.20181v1#A1.SS2)的 AMBER 用 1,004 张手工标注图做逐例 macro，COCO 两个子集走 micro。评价标注并不是训练检测器，但核心代理重复，不能据此判更完整的像素 grounding。

**对照与反侧。** [Table 1](https://arxiv.org/html/2508.20181v1#S4.T1)同 LLaVA-1.5-7B、AMBER，基座到过滤后 β=0.2 的 HalRate 35.0→14.7，Cover 51.7→46.6；不用该打分采偏好的 DoLa/其他微调比较不是同数据同预算。Table 2 同 β=0.2 去过滤后，Cover 48.4、HalRate 17.2，且在 CHAIR-MSCOCO 的两项 CHAIR 反而略优于过滤臂（14.0/3.3 vs 14.4/3.6）。Table 3 的 LLaVA-MORE-8B 同一 β 下 MMMU 39.4→36.8。保留两候选生成、检测、LoRA、按指标选点及回归费用；无匹配检测漏标、提及量或真实 grounding 的单因素控制，不采用普遍认知保持。

**Books：仅报告。** [`MULTIMODAL-REPRESENTATION` Ch23 · Object Hallucination](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取)已经分开视觉证据写入、内部读出与最终表达。本篇提供的是对象提及偏好及其覆盖代价，不定位写/读故障，也不足以把该打分取代独立 grounding 评价。

## #59 SwizzlePerf：硬件反馈可指导布局，代理不是时延

**证据。** [§2–4/Fig. 2](https://arxiv.org/html/2508.20258v1#S3)在 MI300X 类多 XCD、每 XCD 独立 L2 的工作组放置场景，给候选生成器结构化的访问局部性、设备/调度属性和 profiler 反馈来选择 tile→workgroup 映射；与不提供硬件/调度上下文的 IntelliPerf、整份长硬件文档的 overload 臂比较；候选先编译且对参考输出验证，再主要按 L2 命中率选择。只采用六类 ML kernel 中的具名对照：中等约 5 ms 问题上，GEMM 命中改善约 14% 但 kernel 只约 1.03×，softmax 1.54×、transpose 峰值 2.06×。Fig. 2 明列无效及错误布置；不是整模型或服务请求测量。

**对照与反侧。** [App. A.5–A.7](https://arxiv.org/html/2508.20258v1#A1.SS5)的 GEMM 进度对照在五次迭代内观察到结构化臂很早找到正确映射，另两臂五次均未找到；同轮数不是同上下文 token、墙时或总搜索费。A.6 的形状测试、A.7 的换模型只检验边界，不是其余条件完全固定的 profiler 关/开；A.4 另报特定尺寸的 overload 成功及跨形状失败，不把 §4 主台架无加速推广到所有尺寸。论文所核主对照未充分披露统一的精度、重复不确定性和全调用/编译/测量预算，不采“省两周”、跨架构或生产 SLO。

**Books：已有覆盖。** [`INFER-TENSORRT-LLM` Ch49 · 硬件行为代理](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#硬件行为代理可以选-kernel但不认证执行)已经用 cache working-set、occupancy 等目标硬件特征指导候选选择，并把合法性、测时与未成功候选分账；[同章调优身份](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产)限定 shape、执行和测量路径。SwizzlePerf 的特定 XCD 映射不改变这条采用判据。

## #69 视觉探针：配对提示定位可读性，不定位因果职责

**证据。** [§2.1–2.2](https://arxiv.org/html/2508.20279v1#S2)用 ImageNet 狗品种、统一 anchor，冻结主模型，对每层末 token 表示训练线性品种读出；同图分别换词面、修改概念并翻转答案、保持概念只换输出编码，测试仍用 anchor 训练好的探针。每类从原训练集挪 300 图作验证，测试只保留 anchor 与对应变体都答出期望值者。因而是对双条件成功人口的描述，不是全量行为正确率；不同变体/模型的留存人口也可能不同。

**对照与反侧。** [§3/Figs. 3–6](https://arxiv.org/html/2508.20279v1#S3)中 LLaVA-1.5 的词面差在中层显著、后层恢复，语义否定不恢复；纯格式变体在约第 12–15 层回升后下降。Qwen2-VL 的格式曲线约第 10–20 层逐步上升，LLaVA-Next 更接近 LLaVA-1.5。架构、tokenizer、数据和模态接线未单因素控制，语义否定也同时改概念与符号；不由曲线认证固定阶段边界、不可读即不存在、或可读即模型用于决策。逐变体前向、hidden 收集及每层探针成本均需付出，无真实因果干预。

**Books：已有覆盖。** [`PLATFORM-EVALUATION-SYSTEM` Ch66 · 表征审计](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#表征审计必须先消除模板混淆再谈因果)已经要求匹配 prompt 合同、区分模板与概念，并用独立干预验证行为；[同章可解码、可干预与行为保持](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#可解码可干预与实际行为保持分层验收)已给出三层区分。不把此题族的层号移进 Ch23 或 Ch66。

## #75 DALI：从历史估上下文，不等观测到真实物理状态

**证据。** 仅 CARL 仿真。[§4.2–4.3](https://arxiv.org/html/2508.20294v1#S4)用短观测/动作历史估计未直接给出的 context，以一步观测预测训练，可附与 DreamerV3 观察后验之间的重建约束；shallow 只接观察编码器，deep 也改递推与策略的条件口。对照是带 domain randomization、不显式得 context 的 Dreamer-DR，以及分别在 shallow/deep 口拿已知 context 的 cRSSM-S/D；评价分别按结构化状态/像素与插值、外推、混合。§6.1 是 small DreamerV3、Ball-in-Cup 200K / Walker 500K 仿真步、10 seeds，Fig. 1 报跨 seed/context 的 IQM 与 bootstrap 区间，不是现实环境样本。

**对照与反侧。** [§6.2/Fig. 1](https://arxiv.org/html/2508.20294v1#S6.SS2)的主要可比臂是 shallow：Ball-in-Cup 结构化外推，DALI-S-χ 为 0.372、cRSSM-S/D 为 0.227/0.278；同任务像素混合，DALI-S-χ 0.603 低于 cRSSM-D 0.625；Walker 像素外推 DALI-S 0.758 低于 cRSSM-S 0.777，且多数 Walker 切片不加 χ 更好。不把带/不带已知 context 称为同信息实验，不把一项 OOD 较高归成物理变量已识别。历史编码、附加目标、仿真交互与训练均付费，未核实真实传感、实机动作或闭环安全。

**Books：已有覆盖。** [`MULTIMODAL-WORLD-MODELS` Ch25 · Policy 支持与动力学](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#policy-支持内的续写不等于任意干预下的动力学)已明确区分用历史辨别环境、估计当前 belief 和识别新环境条件转移；会随模态与支持域失配，latent 可读不授规划安全。DALI 的局部正则选择留在报告，不能写成 Ch26 可执行的控制保证。

## #85 DGPO：冷启动与错误样本上的教师信号分别验收

**证据。** 仅良性静态 QA 评价。[§4.1–4.3](https://arxiv.org/html/2508.20324v1#S4)先用正确教师样本做离线 KD 初始化；后续 PPO 用最终答案 EM，并只在学生终答错误时加冻结教师的 KL 引导，区别于处处约束初始参考。§5.1 的学生为 Qwen2.5-0.5B-Instruct、教师为 Qwen2.5-3B 系，训练人口为 NQ/HotpotQA。[Table 2](https://arxiv.org/html/2508.20324v1#S5.T2)七个静态 QA 集平均 EM：PPO 0.238、KD 0.298、DGPO 0.329、teacher 0.353。Table 5/Fig. 6：去冷启动 0.320 是约 step 800 崩溃前的取点，固定 KL 0.314，KD 后普通 PPO 0.306；附录 A.3 说明训练各一次，普通 PPO 取 step 200，不能当等训练步或多 seed 稳定性证明。

**ARC 分项与代价。** [§5.3–5.7/Tables 3–5](https://arxiv.org/html/2508.20324v1#S5.SS3)分别测给 gold contexts 的直接答题、首跳命中、额外推理条件和多跳命中/步数，不是一个综合能力真值。DGPO 在 NQ gold-context 条件 EM 0.565→0.593，MuSiQue 同条件 0.312→0.287；NQ 首跳 hit 0.682 低于 PPO 0.711，MuSiQue 的终命中 0.583 对 PPO 0.568，却用更多步（2.64 对 1.68）。额外推理臂仍允许继续查找，不能单归因于内部思考。离线教师样本、RL 中教师前向及采样均付费；论文报 8×H200 单次约一天，不拆成同费收益，不采自主工具执行结论。

**Books：仅报告。** [`TRAIN-PPO` Ch32 · Reference、散度与探索](../../../../../books/part-04-training-system/32-ppo.md#reference散度与探索各自控制什么)已分开原参考限制漂移、训练教师与探索收益。错误门控是可比较的局部训练分支，但 checkpoint 与教师付费未配平，且 ARC 子项反退；不改写 Ch32 默认约束或 Ch33 的 PPO/GRPO 适用性。

## #110 CoFormer：并行子模型加融合，不是整模型无损拆分

**证据。** [§III-A–C](https://arxiv.org/html/2508.20375v1#S3)先离线画像异构设备，用延迟与质量约束选不同大小的子 Transformer，再逐个蒸馏校准；较晚子模型利用前一子模型的残余错误重新分配训练权重。在线并行处理共享输入，在中心汇聚池化后的末层特征，由融合头输出；不是把同一原模型的连续层或逐 token 串行传给各端。离线画像、选型、蒸馏、多端输入分发、最慢分支和融合通信不能被少传中间张量抵销。

**对照与反侧。** [§IV/Appendix A-C](https://arxiv.org/html/2508.20375v1#S4)的作者台架为 Jetson Nano/TX2/Orin Nano 加千兆交换机、软件限速，full precision、batch 1，预热后 50 次计均值、不含权重加载。Table III 同 DeiT-B/CIFAR-100，原模型 91.3%/123.5 ms，单独三个分支 52.2%/68.7%/76.5%，合并回到 90.3%/51.8 ms：这是原模型与协同台架的取舍，不是同设备预算的算法加速。Table IV 固定同一组分解分支、ImageNet-1K 下，CoFormer 聚合 82.26%/54.89 ms，投票 80.71%/54.42 ms，SENet 82.67%/58.74 ms；所以不能照录正文“聚合最低时延”。§IV-C Fig. 12 的 100/500/1,000 Mbps 是单独扫点，附录另写固定 2 Mb/s，未把不同表图的网络口径统一成一个台架速度。GLUE 也不是自回归生成服务；无冷启动、尾时延、故障退化或并发吞吐结论。

**Books：仅报告。** [`INFER-SCHEDULING` Ch56 · 低带宽拓扑](../../../../../books/part-05-inference-system/56-inference-scheduling.md#低带宽拓扑要联合预算-hopsbytes-与-steps)已经将设备画像、布局、链路、关键路径和真实测量分账。CoFormer 不是该章的 decoder chain：当前稳妥采用的是指定设备、任务与带宽下融合换质量的局部对照，不用它改写 LLM placement 或扩缩容规则。

交接：六项作者标准审阅与章节比较已落盘，独立复核和正式日报合并不在本文签发范围。未运行或复现论文代码，未写 08-30 README、Books、索引或 State，未查本节其余条目、Catchup 或暂停源。
