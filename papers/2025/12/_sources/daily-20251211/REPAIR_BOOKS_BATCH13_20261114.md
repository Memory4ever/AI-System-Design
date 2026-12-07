# Final eight complete gap proposals

Not SAVE/POST. R68/R69/R72/R73 confirmed gaps, necessary original evidence unchanged. Current full shoulders actually read: Ch24 EM/singlepair, Canvas/SCAIL, LoTTS/EditCtrl, GLYPH-SR/MaskCFG; Ch55 full3DLS/ZCube; Ch36 FIRM/GradsSharding; Ch23 geometry-feature-flow/dynamicprior and4DP-QA/DRIFT. Background/adjacent valid reuse. SAME sole completePRE requested; no new sources/Methods.

## BE. 08022 PDPS, MULTIMODAL-GENERATIVE-PARADIGMS

Before `未知域的噪声也可先由` after complete EM SF2510-12691.

给定观测后的采样误差，还可拆成initial warmstart、Monte Carlo score估计与early stop三项，而不把重建质量直接当后验可信度。[PDPS的受限分析](https://arxiv.org/html/2512.08022v1#S3)用有限嵌套Langevin实现近似，条件结论依posterior正则性与非空T的严格区间；打印的非严格等号边界不在此采用。理论iid估计与工程上相关的LMC样本是不同资格，不能从前者自动认证后者收敛。

平滑EDM score及末端denoiser会改变实际law，best-of重建PSNR也不是posterior calibration。应保存观测/channel、initialization、各层score/步长、内外步与停止时间，计全部预训、warmstart、嵌套采样和独立不确定性检查。假设或预算失配时，保可信解析例、原观测与较窄近似后验，不由漂亮重建或条件界批准通用无偏采样和真实内容恢复。<!-- source-family:SF-2025-ARXIV-2512-08022 -->

Own note:

- `SF-2025-ARXIV-2512-08022` — Daily2025-12-11补Dec10，2+1+3=6，exact-v1必要/soleR68复用；仅init/MCscore/stop误差分责gap深入。保严格非空T/正则性、相关LMC/平滑denoiser改变law/bestPSNR非calibration与全费；未核实现/复现。

## BF. 08897 UniLayDiff, MULTIMODAL-GENERATIVE-PARADIGMS

Before `动画的pose条件还可先从` after complete Canvas SF2511-21691.

布局约束还可以作为独立modality而不只画在RGB载体：将partial-layout mask接入共同MMDiT，分别训练image-layout与mask-layout读路，再用relation LoRA适配相对关系。[UniLayDiff的受限分支](https://arxiv.org/html/2512.08897v1#S3)把共同表示与后续条件更新分开；attention bias和soft relation loss并非硬约束，来自GT的10%关系也不是任意用户意图。布局/类别、缺失mask、训练读路与后阶段更新集合须共同保存。

Joint mode collapse与非零violation保留，saliency图不是真实attention或关系因果；AR更快的反侧也不因统一模型被删除。全部数据/关系制备、两阶段训练、图像/布局采样及独立约束核验计费。支持、关系或净预算失配时，保显式布局工具、分路模型与较少已验约束，不由统一名称批准任意关系满足或全链更快。<!-- source-family:SF-2025-ARXIV-2512-08897 -->

Own note:

- `SF-2025-ARXIV-2512-08897` — Daily2025-12-11补Dec10，2+1+2=5，必要原件/soleR68复用；仅partialmask modality/双训练读路/relationLoRA gap深入。保soft非hard/GT10%/collapse/AR反侧与全费，不采任意意图；未核实现/复现。

## BG. 08774 flaw proxy, MULTIMODAL-GENERATIVE-PARADIGMS

Before `局部视频编辑还有另一种计算分工` after complete LoTTS SF2511-19917.

缺陷代理也可在训练期改变两处接口，而非部署时选局部重采样区：由real/fake classifier的batch GradCAM提出map，一路加入forward噪声均值，另一路调制reverse的K/V。[受限self-refining分支](https://arxiv.org/html/2512.08774v1#S3)并不使分类器拥有真实缺陷标签；epsilon加确定图改变mean而非variance，batch平均也不是每例的精确缺陷。Classifier、map聚合与两消费口须共同保存，不能把训练代理直接当部署观测。

原“inference no FAM”的实现交接未闭，不补唯一移除配方；latent实验只改reverse，不能拼成同一双口验证。局部FID与遮挡反侧保留，全部classifier制备/刷新、生成训练和独立图像回归均计费。Proxy、推断接口或净质量失配时，保普通噪声/denoiser、显式mask与原图，不由self-refining名称批准逐例纠错、全域更优或免费推断。<!-- source-family:SF-2025-ARXIV-2512-08774 -->

Own note:

- `SF-2025-ARXIV-2512-08774` — Daily2025-12-11补Dec10，2+1+2=5，必要原件/soleR69复用；仅训练batchGradCAM→forwardmean/reverseKV gap深入。保非variance/逐例truth、inference交接未闭、latent仅reverse/反侧与全费；未核实现/复现。

## BH. 08922 UniT, MULTIMODAL-GENERATIVE-PARADIGMS

Before `同一生成状态也可以对不同角色` after complete GLYPH-SR SF2510-26339.

文字条件还可随恢复过程重新估计，而不只按固定日程切换两份先验：让内部diffusion features进入OCR消费者，再按当前step由VLM重问文本，将新语义交给后续恢复。[UniT的受限分支](https://arxiv.org/html/2512.08922v1#S3)把带噪特征读出与图像生成串联，不让共享OCR/语言先验成为独立字符真值。实际先训练D2恢复、冻结后训练TSM，第三联合阶段已放弃，不能补成端到端联合最优。

English人口、FR负侧、TSM与evaluator架构关系保留，所写noise目标也不静默改成velocity recipe。应保存step、features/模型、OCR/VLM条件版本与最终图，计全部恢复/TSM训练、多轮特征和VLM重问及独立字符核验。文字支持或质量失配时，保原图、可信转录与较弱固定条件，不由更清楚字形或自身OCR高分批准原始字符真实恢复。<!-- source-family:SF-2025-ARXIV-2512-08922 -->

Own note:

- `SF-2025-ARXIV-2512-08922` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR69复用；仅stepfeatureOCR→VLM重问→laterrestoration gap深入。保D2freeze后TSM/第三阶段放弃、共享OCR/English/FR反侧与全费，不授字符truth；未核实现/复现。

## BI. 08731 LaMoSys, INFER-PD-DISAGGREGATION

Before ZCube semantic-body-binding start after complete 3DLS argument.

内存丰富的封装还须按prefill与decode的compute-memory比例共同配置：联合选择3D堆叠、systolic-array放置与事件调度，并把热/refresh约束放回延迟比较。[LaMoSys的受限模拟](https://arxiv.org/html/2512.08731v1#S3)将硬件与workload mapping接在一起，不让decode局部收益代签prefill或全请求；原A100被写HBM3的参照口径应按官方datasheet保HBM2e，不延续错误硬件解释。

全部结果来自in-house simulation而非制成芯片，TTFT/TETRIS与长输入负侧须保；最大设计power不是J/request，未闭的layer搜索范围不补完整最优配置。建模/校准、设计搜索、封装/冷却及全工作负载调度成本均须计入。热、布局或流量支持失配时，保成熟GPU/内存系统与软件调度、真实端到端测试，不由3.5D名称或模拟倍率批准能效、生产SLO与制造可行。<!-- source-family:SF-2025-ARXIV-2512-08731 -->

Own note:

- `SF-2025-ARXIV-2512-08731` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/官方A100datasheet纠错/soleR73复用；仅prefill-decode/stack-SA/event/thermal联合gap深入。保simulation/长输入反侧/最大power非J与全费，不授chip/SLO；未核实现/制造/复现。

## BJ. 08870 FedSE, TRAIN-DISTRIBUTED-TRAINING

Before `聚合工作集超过单个function内存时` after complete FIRM SF2511-16992.

各端的学习信号还可以来自本地探索后筛出的成功轨迹：跨round保存success-only buffer，以LoRA MLE更新，再同步聚合因子。[FedSE的受限分支](https://arxiv.org/html/2512.08870v1#S3)把探索、选择和监督更新分开，不因具有fixed-reference目标界就成为精确policy-gradient；旧buffer也非当前policy人口。平均A/B因子一般不等平均BA完整更新，空成功client与token mask未闭时不补统一算法。

在线额外采样不能与静态baseline当同费，WebShop反侧及per-transfer与全round通信区别保留。全部探索/失败、成功驻留与训练、同步/聚合和各端独立回归均计费，未披露DP/HE不自带privacy。成功支持、陈旧轨迹或聚合质量失配时，保本地基线、可信固定监督与每端验收，不由成功过滤或小LoRA批准全局收敛、所有client获益与隐私。<!-- source-family:SF-2025-ARXIV-2512-08870 -->

Own note:

- `SF-2025-ARXIV-2512-08870` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR73复用；仅local探索→跨round成功buffer→LoRAMLE/factor聚合gap深入。保fixedref非精确RL/旧分布/A-B平均/空client未闭、WebShop和全费，不授DP；未核实现/复现。

## BK. 08930 Selfi, MULTIMODAL-REPRESENTATION

Before `语义prior还可先提出哪些区域` after complete geometry-feature-flow SF2509-05297.

几何特征也可先由teacher产生伪对应、训练feature head后冻结，再交给RGB Gaussian renderer与feature BA消费；camera修正后另处理depth affine/scale，再进入原GS优化。[Selfi的受限分支](https://arxiv.org/html/2512.08930v1#S3)把表示对齐与重建分阶段，不让自派生对应取得独立真值。Soft匹配均值可能落在实际匹配之间，view-dependent density也可掩盖几何错误，低重投影/漂亮render不能相互认证。

Intrinsics、静态支持、teacher与两阶段冻结集合须绑定，two-view PSNR反侧保留，不能由归一对齐恢复绝对尺度。全部teacher/伪标、128 H100两阶段训练、feature BA、深度修正与完整GS/render及独立几何核验均计费。对应、相机或质量支持失配时，保可信标定/原view、传统BA/GS与独立深度参照，不由自监督名称批准真实完整几何或免费重建。<!-- source-family:SF-2025-ARXIV-2512-08930 -->

Own note:

- `SF-2025-ARXIV-2512-08930` — Daily2025-12-11补Dec10，2+1+2=5，必要原件/soleR73复用；仅pseudo对应featurehead→freeze/render/featureBA/depthscale gap深入。保非独立truth/softmean/viewdensity/intrinsics-static/反侧与全费，不授绝对几何；未核实现/复现。

## BL. 08924 D4RT, MULTIMODAL-REPRESENTATION

Before `图像生成器的投影也可作为跨帧标签传播核` after complete 4DP-QA SF2606-11568.

视频几何还可以由共享encoder配独立query读出，而非每帧解码全部稠密结果：query同时指定source pixel/time、target time与reference-camera time，分别决定跟踪哪个点、问何时的位置和用哪个坐标系表达。[D4RT的受限分支](https://arxiv.org/html/2512.08924v1#S3)把三只时钟分开，独立query数近线性不等encoder免费，也不保证跨query的joint cycle一致；应保存video、query可见支持与共同坐标。

归一Sim3不恢复米制尺度，访问覆盖多也非几何真值，Bonn辅助任务反侧保留。全部训练/标注、视频编码、所有queries与独立tracking/geometry核验均计费。遮挡、坐标或预算失配时，保原帧、可信相机/专用tracker与较窄query，不由灵活query或长视频演示批准未来物理预测、无限无漂移和真实world state。<!-- source-family:SF-2025-ARXIV-2512-08924 -->

Own note:

- `SF-2025-ARXIV-2512-08924` — Daily2025-12-11补Dec10，2+2+2=6，必要原件/soleR72复用；仅sharedencode/independentquery三时间接口gap深入。保query线性非encoderfree/jointcycle、Sim3/Bonn/全费，不授未来physics或无限漂移free；未核实现/复现。
