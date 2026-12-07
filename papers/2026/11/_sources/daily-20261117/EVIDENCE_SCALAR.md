# 2611.17784v1 — standard necessary

Direction or Magnitude? Learning Scalars over Task-Calibrated Directions，exact https://arxiv.org/html/2611.17784v1 / RAW_html_17784.gz；Mon16已核。2+2+2=6：fixedbasis参数少不等runtime省→taskactivation输入basis/每方向randomoutputgroup系数训练、token前聚合+兼容层共享→分开trainable/fixedresident/checkpoint/deploy资源，非一般“scalar也能学”入。

实际§3–6完整、B1–2/C6.1/D必要；未全A证明/其余C/E/图像素/代码/复现。Motivation先完整训练LoRAr1再冻结方向重学196scalar，是有付费teacher方向的diagnostic不是从头196参数达到同能力，更不计为实际SCALAR cost。理论Σ为uncentered二阶矩、A正交row、zeroB初始化，gradientweightedM≈cΣ误差ε才初梯度能量gap≤2Rε；不是loss下降/后续训练/泛化保证，无covalignment时不能叫activationSVD最优taskgradient。

实际A由calibration rawactivations不mean-center的leadingrightsingularvector，冻结；每inputdirection配独立m×H randomoutputdictionary，γ零起始，K=RH而updaterank≤R非K。group先B_rγ_r聚合再token A、Btilde乘，减少O(LK)→O(LR)但仍O(mK)组装/固定buffer。输出同module/dim跨层共享不共享A/γ，必须seed/版本再生匹配，任意异构层不能共享。s=1/sqrtK条件方差动机不是trainedγ独立/永恒范数界；randomgramtopR近全subspace不是全训练19.6倍加速。

主commonsense170k/8bench/Qwen7B,Llama8B all-linear、bf16DDP2H20，3epochbatch32/maxlen384/seed0,1,2/各法不同LR搜索匹配其范围与scaling；主SCALARK4096≈LoRAr8accuracy88.9vs88.8/87.3vs87.4，三seedSD非所有task不退/统计等效，BoolQ等反侧保。math/code1epochbatch256/max1024，K256codeavg79.4但HumanEval/MBPP随K反转，不授更大K总更好。较大模型/其它C实验未读不额外授范围。

主memory-20%/throughput+6%只Qwen7B2H20/devicebatch16，不由4%trainable推4%全HBM/费用。C6.1 groupedK1024R16 .75vsungroup.58iter/s/两者49.1GB，rank/输入方向也变非纯kernel等价；sharingK4096 49.7vs59.4GB/accuracy88.9vs88.8，本sharedbuffer有实际节省，未独核图像素不抄更多绝对throughput。需要原frozenweights/activations/矩阵basis，gradient/optimizer省不是全部工作免费。

B1 calibration streamingGram避免fullX驻留但保n²Gram/前向，qkv同input可共统计；84groupR16 topRsolve6.29vs123秒只已收集Gram求解，未含采数/Gram。D三份身份：训练固定RnA+mRH共享dictionary与layerRH可训；compactcheckpoint Rn+RH+seedmetadata；deploy生成Btilde/A后仍R(m+n)，相同R的LoRA并不更大。seed不替代calibratedA/采样配置、重建时间与materialization/merge；不可将仅γ字节当adapter全部存储。

直接理论/结构系统控制必要已足。主traininghardware/precision/context/batch已给，完整warmup/重复计时/E2E calibration生命周期/生产并发SLO未披露，不补“ondevice已跑”，端侧为动机非原手机GPU验证。全部calibration/Gram/eigensolve、共享buffer与重建、training/选LR/RK和独立质量回归计费。Books待Ch30具体owner，不默认全proof或全版本。

Books actualCh30 426–452完整共享basis/组合系数/MASA及496–513任务basis/TLoRA/FO/固定SVD压缩两侧读。固定A或共享basis只学core已存在；本篇实际差额是每inputdirection的H outputatom先合并再token应用，从K系数解耦R执行rank及compactseedcheckpoint-v物化adapter的三份资源身份，不拿一般“只训scalar”造gap。唯一`TRAIN-LORA`，拟TLoRA2604-18124完整段之后/FO2607-01125前单段，保原校准/漂移限定，不搬主谱定理。

逐字PRE：

> 固定输入basis之后，还可把每个输入方向可选的输出空间拆成一组冻结atoms，只训练其组合系数：[SCALAR的受限分支](https://arxiv.org/html/2611.17784v1#S4)让R个输入方向各带H个输出atoms，但先按当前系数组合成R个有效输出向量，再把它们应用到所有tokens。于是K=RH个可训系数不意味着rank-K执行，组装仍付O(mK)，token相关投影才沿R而非K展开；同形模块共享dictionary也不能丢掉各层自己的输入basis与系数。这里要核三份不同产物：训练时固定basis/dictionary仍占驻留，compact checkpoint可用seed与采样配置重建随机部分却必须保存任务校准basis，物化后的同rank低秩adapter仍具有普通LoRA的因子存储。少optimizer状态、少persistent bytes和少token计算不能互相代签，seed亦不免重建/物化费。校准前向、Gram/分解、全部字典组装/训练与独立任务回归都计费；初始activation覆盖不保证后续任务方向充分，较少trainable参数也不批准任意端侧净速。支持漂移、共享串扰或完整质量预算不足时，保更宽/可训basis、独立LoRA或full update，不由受限均值接近和局部训练吞吐批准无损全生命周期省费。<!-- source-family:SF-2026-ARXIV-2611-17784 -->

本人note拟：`SF-2026-ARXIV-2611-17784` — Daily2026-11-17窗Nov16，exactv1§3–6/B1–2/C6.1/D必要，2+2+2=6；仅groupedoutputatoms/有效rank与train-compact-deploy资源三身份差额深入。保初gradientalignment非后续最优、calibration/Gram全费、sharing控制与2H20局部口径，不授端侧实测/全质量等价；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
