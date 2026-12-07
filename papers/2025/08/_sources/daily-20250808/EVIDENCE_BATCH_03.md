# 08-08 作者证据 03：权重、表示、缓存与生成

仅 2025-08-07 BJT。公告身份与原序号见 [筛选原件](SCREENING.md#拟收与作者路由)。精确首版按本批主张读必要段落、表或限制；未核运行/复现，Books 仅为作者判断。未另给的精度/硬件/总费用记 Not Disclosed；本篇未测的服务 SLO 不外推。

## SF-2025-ARXIV-2508-03820 Bernoulli-LoRA

[精确 v1](https://arxiv.org/html/2508.03820v1)。§6.1–6.3/Alg1–2/T2、§7/Thm1、App B–C、§8/App F：Bernoulli 选左右 sketch，求增量再累计到 W；原参数矩阵上的投影分析不是普通 A、B 长期双训收敛。光滑且下有界、期望投影正定及相应步长给取样迭代点的期望全梯度平方界，非末步/全局最优；Gaussian 等向例的投影均值尺度是 r/n。变体另有随机估计/压缩条件，非同一保证。作者回归/MNIST 不验 Transformer 或净通信、GPU 端到端，完整梯度/投影求解和刷新不能免单。

Ch30「低秩更新与轮流更新原参数层是不同的预算分支」已分独立 adapter 和更新基座的路线。这里每步选左右 sketch、把增量合回 W；期望投影覆盖、光滑等条件约束采样点的期望梯度平方，不等固定 LoRA 因子收敛，更不给 Transformer 或端到端资源结论。

作者判断：仅报告：随机 sketch 更新原权重；理论限光滑和期望覆盖，小模型实验不足以替换 Ch30 LoRA 主线。

## SF-2025-ARXIV-2508-03999 TC-LoRA

[精确 v1](https://arxiv.org/html/2508.03999v1)。§3.2–3.3/Eq7–8、§4/T1：按 instruction embedding 分簇后独立训练，CP 共享内外积基、只归约任务坐标，不是 checkpoint 间架构对齐。Mistral 表内 C-LoRA 64.9、TC-LoRA 65.0，资源/秩和契合人口改变；还付文本编码、簇训练、张量拟合和独立任务回归，不能把总收益归分解。

Ch30「从权重距离转向校准输出保持」覆盖共享坐标与合并后行为的区别；分簇改变训练人口，CP 是特定参数近似。单表边际差不支持选择 CP 取代现有增量/行为校准。

作者建议：仅报告：同基座任务聚类贡献与 CP 增益分别保留，未形成新增合并规则。

## SF-2025-ARXIV-2508-04016 S²Q-VDiT

[精确 v1](https://arxiv.org/html/2508.04016v1)。§3.2–3.3/Eq3–9、§4/T1–2/F6、App B/J：候选样本上的扩散信息量与局部量化敏感代理分别归一、乘积排序；重构再按注意力信号选 token。CogVideoX W4A6/W4A4 对照与 2B W4A4 的三 seed 表表明降低部分波动；全 4 bit 仍有损，覆盖受 pool/尺度影响，重构稀疏不证明部署 attention 稀疏或有对应 native kernel。只取 CogVideoX 结果，不请求混元来源。

Ch49 多去噪时刻校准与「校准人口与重构目标不能互相代替」已分时步、统计及重构消费者。候选池上归一后的双代理与注意力 token 子集是 CogVideoX 的取样/重构方案，不作为新规则或部署稀疏。2B W4A4 Dynamic Degree 36.11 对 FP 50.00；5B W4A6 单 A800/B1 为 203.2s 对 PTQ4DiT 203.1s，未测得对应净加速。

作者判断：仅报告：CogVideoX 双代理与重构 token 子集是已知校准分责的局部配方。

## SF-2025-ARXIV-2508-04147 IDCNet

[精确 v1](https://arxiv.org/html/2508.04147v1)。§3.1–3.3/Eq8–10、§4/T1–3：RealEstate10K/DL3DV 处理成相机/深度监督，RGB/深度共去噪再分开解码；逐层 cross-attention 读相机射线。消融对比一步训练与只首层注入；Tanks-and-Temples 的位姿并非全胜，作者生成/重投影不足以证明无绝对尺度误差。标定、伪标签、两阶段训练和独立重建都计费。

正文已分几何通道共同去噪的一致性与外部校准／真尺度；拟合自产几何不能作独立参照。T2 Tanks-and-Temples 的 LPIPS 0.358 与估计平移误差 0.191（Seva 为 0.092）是两轴，不是等协议的独立真实尺度增量。

作者判断：已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何共同生成](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)。

## SF-2025-ARXIV-2508-04153 ICM-Fusion

[精确 v1](https://arxiv.org/html/2508.04153v1)。Methodology Eq1–5、Experiments T1–6：task vector 是末层 token 激活差，不是参数 delta；VAE 编码扁平 LoRA，任务向量约束重建，元训练改变融合器。Florence-2、LLaVA、Llama 各自的实验不是三者互并；长尾检测 0% 近零，加 10% 数据与训练共同变化。须付专家 LoRA、任务前向、VAE 与元适配，不能宣称 zero-shot 治好长尾。

Ch30「从学习适配器到生成适配器」区分任务条件和真实产物，「跨 Backbone 合并前先检查谱兼容性」区分同坐标；没有独立解释质量/净费足以用该 VAE 替换现有条件生成与静态合并决策。

作者建议：仅报告：各表独立基座，不能把重新训练的 VAE 当免费或跨架构合并。

## SF-2025-ARXIV-2508-04257 KVSink

[精确 v1](https://arxiv.org/html/2508.04257v1)。§3–5、App D/F/G：激活异常出现层和通道预选，Prefill 做一次 top-k，据此保存对应 K/V 高精度，避开读 FlashAttention 中间分。对照固定保前 N 同预算、RTN 组 128，主要是 WikiText2/C4 PPL 和有限 Prefill/缓存开销；未证明输出新增 sink 都覆盖或真实生产 SLO。CS New #295 证明本窗 v1 公告，不证明 COLM 正文未曾先公开。 [独立 COLM 日期回执](REVIEW_MENCIUS.md#kvsink-来源复核--colm-批次先后)已区分窗前录用名单与窗后会议正文。

Ch45 已有统一低精度与选定高精度例外、敏感度探针、双路径成本及实际精度预算。Prefill 异常通道只是一种定位 selector，不能把选中的固定位置、阈值或数量写成模型通用常量；不扩为 decode 或服务保证。

作者判断：已有覆盖：`INFER-KV-CACHE` [Ch45 量化误差与精度例外](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#quantization-objective-应对齐-attention-distortion)。

## SF-2025-ARXIV-2508-04403 Dialogue Response Prefetch

[精确 v1](https://arxiv.org/html/2508.04403v1)。§3–5/T1–3：英日分测，阈值以预测完整话与完整输入预测的 SBERT 相似拟标签，比较 literal；SpokenWOZ 高阈值也有 400ms 以上预测提前量，失取/误取并存。人工只看对话自然性比较，不核最终事实/任务结果；表的 P-Gain 非排队、抢占、取消、TTFT 的线上净测量。 [v2 局部勘误](https://arxiv.org/html/2508.04403v2)把英文人评 9 人改为 5 人（日文仍 3），T3 与对应均值未改。v2 在 2026-01-13 UTC 提交，不作本窗事件；不采用 v1 的英文人数或未一致的阈值解释。

Ch56 已让外部状态定期限，并从交付和重试等成本倒推准入。T2 SpokenWOZ `T=.95` 的 419.20ms 是成功预取时相对 EOS 的预测提前量，失取／误取不纳入同一提前量分母；无含排队、取消、资源浪费、最终质量的线上净 SLO 对照。

作者判断：仅报告：成功预取的探针提前量不是线上端到端收益，不改 Ch56 准入。

## SF-2025-ARXIV-2508-04422 Deformable ITSA

[精确 v1](https://arxiv.org/html/2508.04422v1)。§3–4/T1–6：DeMT 的 task features 用 query 依内容采各任务的少量空间位置，未删去整个任务。RTX A3000 6GB/HRNet18/NYUD-v2 的 attention 模块 10.72s→1.34s，不是整网每请求延迟；PASCAL-Context 小骨干的 human-parts 项有反侧，梯度缩放/金字塔也改结果。

Ch14 已分图可达性与内容选择及真实 kernel，视觉候选集合段亦要求按 query 识别支集。这里是密集预测任务地图上的实例，不新增跨任务学习或线上加速结论。

作者建议：已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 稀疏连接与内容路由](../../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由)。

## SF-2025-ARXIV-2508-04461 Small transformer task switching

[精确 v1](https://arxiv.org/html/2508.04461v1)。§3–6/F1/T1：IARC 中控制符在序列中改变输出规则；逐位置矩阵的 Cisformer、共享普通 Transformer 和 expressive attention 分别比较。窗口 24、one-hot 和固定训练设置只在构造人口给局部差异，Cisformer 约 1.3M、常规约 240K，不能将全部对比归结于 attention，未验长度外推/资源净值。

Ch14 已认定位置读出与控制责任、稀疏图与模型能力不可互代；这份小样例依赖规定位置与合成任务，当前只能作反例线索，不支持新增架构选择规则。

作者建议：仅报告：固定 24 位置/合成程序不支持修改一般序列归纳偏置。

## SF-2025-ARXIV-2508-04467 4DVD

[精确 v1](https://arxiv.org/html/2508.04467v1)。§3.2–3.5、§5/T1/T3、§6：SV4D 派生密集布局后通过结构分支输入细化器，单目原片是独立外观条件。T3 stage1→full LPIPS 0.147→0.133；替换 T2I 分支还反退，难几何/复杂动作有界，分开瓦解外观和结构不证明恢复真实表面或计算等量，仍付两批生成和 4D 重建。

Ch24 粗几何作为条件与固定查询不同；几何共同生成下现有 canonical 外观和动态载荷分责，也有粗到细及真实多视独立核验。16 视角/专门注入是该台架的实现，不再加一条同原则。

作者建议：已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 几何与生成消费者](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#几何共同生成扩大了输出类型没有自动升级为环境动力学)。

## SF-2025-ARXIV-2508-04469 FrEVL

[精确 v1](https://arxiv.org/html/2508.04469v1)。§3.2–3.3、§4/T1–2：冻结 CLIP 表示接可训练融合。V100/B32 的同表是 FrEVL-B 512、OFA 203、BLIP-2 892 FPS；正文另称 BLIP 172 FPS 及 2.3 倍，不能与同表对象混用，且 512/172 并非 2.3。不采该倍率或边缘外推。COCO/VQA 指标也并非等质；冻结已丢的 OCR/计数/空间信息不能靠融合保证恢复，未见新输入不能免 encoder。

Ch23 消费者适配开头已有冻结 producer、可训练读出不恢复丢失信息；邻近缓存章节已分可预计算身份与在线新输入。增量是本稿局部对照和成本读数，未形成新的长期接口。

作者建议：已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 消费者适配](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么)。

## SF-2025-ARXIV-2508-04581 MASA

[精确 v1](https://arxiv.org/html/2508.04581v1)。Matrix PCA/Grouping/Local Refinement、Experiments/T1–2/T6–7：权重可以逐 Q/K/V/O 类在组内共享 atom，系数随层不同；pretrained 路径另需激活分组/加权残差。small 从头训局部可胜但 Llama3.2-1B 原 WikiText PPL 11.56、T6 三组压缩 12.55，组/字典增大非单调。attention 参数压缩不等整模型比例，预物化可能恢复原驻留，运行重构和质量回归未证净时延。

Ch30「共享哪些方向，哪些系数保持独立」已给多个投影共基、各自系数以及表达和物化代价；MASA 重构整份层投影，不是同一 LoRA 残差算法。Ch14「Q、K、V 的角色与 shape」仍负责逐层实际投影与内容路由，权重字典不产生共享激活/KV。预物化与在线重构成本未形成独立净收益准则。

作者判断：仅报告：跨层投影字典是共享基与独立系数的有限实例，不共享激活、KV 或 attention 结果。
