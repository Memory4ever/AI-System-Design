# 2023-11-30 高信号修订：确版差分

BJT 来源窗 2023-11-29。依据[当日原榜](DISCOVERY.md#cs-发现范围)，仅比较被宣布的精确子版与紧邻父版。已按[非作者修订回执](REVISIONS-CALIBRATION.md)修正，仍待全日终核，不单独评分，不写 Books。

## #637 LoftQ v3→v4

[v3](https://arxiv.org/html/2310.08659v3) 与 [v4](https://arxiv.org/html/2310.08659v4)完整 HTML（312,204 / 338,293 bytes）差分。#637 在当日 Replacement，v4 提交 11-28T16:06:59Z。不重复收最初低秩初始化：v3 已含 first 4/8/16 层以 4-bit、余下 2-bit 的混合设定与 WikiText-2/GSM8K 表 5，**不是 v4 新增机制**；两个版本的 DeBERTaV3 2-bit Uniform 表 2 关键结果亦一致。

v4 新增 [Appendix A/Table 8](https://arxiv.org/html/2310.08659v4#A1.T8) 的 GPU memory footprint：GSM8K、sequence 384、batch 1，Llama-2 7B 15 GB、13B 24 GB。它补足实验资源口径，不是吞吐、部署占用或端到端省显存倍数，表本身未给可比对照与产品 GPU 配置。[Appendix H](https://arxiv.org/html/2310.08659v4#A8)将标准二维卷积权重展开到矩阵，将低秩残差分解后还原为 d×d 卷积再接 1×1 跨通道投影；只是适用形状的构造，不由等式推出实际量化 kernel、速度或所有 stride/groups 支持。拟作为重要修订保留：新增“如何从线性层扩展到卷积残差，以及原运行资源表的上限”证据，处置建议仅报告。优先对照 Ch30 对低秩适配的现有论点，不把实现可行性当实测。

## #687 ShareGPT4V v1→v2

[v1](https://arxiv.org/html/2311.12793v1) 与 [v2](https://arxiv.org/html/2311.12793v2)完整 HTML（193,096 / 208,398 bytes）差分。#687 在当日 Replacement，v2 提交 11-28T08:52:50Z。v1 §3.3 已披露 44 A100 GPU-days，v1 §5.4/Tables 4–6 已有 558K 同图 caption 对照、冻结逐层消融及预训/SFT 拆分，两版 §5.4 的同一 ShareGPT4V-PT-558K 行，表 5 报 MME Perception 1539.8，正文写 1549.8，冲突未修；不择值、不重算相对增益、不把它列为效果证据。44 A100 GPU-days 和 558K 对照已在父版。

真实新增为 v2 Appendix A–D：来源组成、caption 词法对照、数据源特定 prompt 与示例。 [Table 7](https://arxiv.org/html/2311.12793v2#A2.T7)给出 GPT4-Vision / Share-Captioner 的粗粒度词类统计，例如名词 27.3% / 27.4%、形容词 9.5% / 8.8%。可用于审计语料组织与生成差异；词性比例接近不证明语义、事实性或单图标注质量相同，也不产生新的主表效果。拟保留为狭义数据谱系/审计扩展，不重复评分或采用已有模型性能。

## #711 Video-Bench v1→v2

[v1](https://arxiv.org/html/2311.16103v1) 与 [v2](https://arxiv.org/html/2311.16103v2)完整 HTML（302,612 / 302,636 bytes）直接比对。#711 为 Replacement 末条，v2 提交 11-28T18:16:29Z。本版换 Fig. 2 图片并修订多处评价表：v1→v2 的 [Table 2](https://arxiv.org/html/2311.16103v2#S3.T2) C-UniVi 平均 33.05→35.31，MSVD-QA 38.15→48.60、TGIF-QA 33.48→41.30；Video-ChatGPT 的平均 38.52 不动。在单独的 [Table 3](https://arxiv.org/html/2311.16103v2#S6.T3)，其对应 D 面板 C-UniVi 平均 33.61→35.10，E 面板对应的 GPT-based 汇总 33.05→35.31。按 evaluator 与表号分别记录，绝不混均值。v2 把 C-UniVi 提到表 2 TGIF-QA 的第一名，但不改变表 2 全部任务汇总的最高者。未取得正文声明的可复猜测变更原因，不推重跑、版本更新、模型质量提升或排名普遍不变。此校正直接改变采用的 benchmark 结果，重要修订、仅报告、待独立复核。

## 其余待办

其它已定位的 Replace 父子见[发现记录](DISCOVERY.md#版本定位进度)。#601／#650 的非操作性处置见本页高信号排除；未作风险部分的正文评估。

## 追加确版差分

| 榜位与精确父子 | 实际变化、限制及待独立核项 |
| --- | --- |
| #512 [DSI++ v1](https://arxiv.org/html/2212.09744v1) → [v2](https://arxiv.org/html/2212.09744v2#S5.T1) | 拟为重要反证修订。表 1 新增 NQ 以 `U1=D0∪D1` 继续训练、只更新文档 ID 参数：旧库 `D0` Index acc. 78.9、Hits@1 32.7；新库 `D1` 分别 94.6、10.8。全参数 `cl(U1)` 分别为旧库 78.2、28.9；新库 91.8、34.0。索引成功并不等于能用查询找到新文档；这条对照比 v1 已有的 SAM 和重放机制更直接。须独立核结果方差、NQ/T5 范围，不外推到普通向量库或生产更新。 |
| #555 [CED v1](https://arxiv.org/html/2305.14726v1) → [v2](https://arxiv.org/html/2305.14726v2#S4.T2) | §3.2 新增等大小聚类扩容并以种子代表，表 2 `+Clusters` 以 2,048 样本、256 个小模型成本位对比同样 256 个小模型的基本 CED。Davinci 八任务宏均值为 NN 0.629、CED 0.648、Clusters 0.645；扩大可筛查池未增加此宏均值，分任务方向相异。聚类前还要对样本打分，不把模型个数固定读成总成本固定；表 1 `AVG` 是旧列聚合而不是新增实验。 |
| #570 [Masked Diffusion v3](https://arxiv.org/html/2306.11363v3) → [v4](https://arxiv.org/html/2306.11363v4#S4.T2) | [v4 表 2](https://arxiv.org/html/2306.11363v4#S4.T2)是 CelebA 64²：U-ViT 与 MaskDM-S 的 FID 为 2.87／2.27，成本为 2.08（估算）／2.09（作者运行）V100-days。[表 3](https://arxiv.org/html/2306.11363v4#S4.T3)是 LSUN Church 64²，§4.3 将 MaskDM-S 的训练预算分为 1.63 预训练和 0.17 微调 V100-days。两阶段机制及 CelebA 的 MaskDM-S 2.09 已见 v3；本次只取新增预算对照，不把估算、换卡折算或额外模型费用当成同卡同条件测速。 |
| #619 [FELM v1](https://arxiv.org/html/2310.00741v1) → [v2](https://arxiv.org/html/2310.00741v2#S4.T4) | 拟重要评价纠错。正文与表 2 样本总数不动，表 4 多个 segment 列变更；Vicuna-33B 的 All / segment / vanilla 从 F1/精度/召回 28.7/17.6/79.0 变 28.9/18.0/73.3；All / response / Link 的 segment 流程 F1 从 40.7 变 46.4。claim 流程旁列不应混用。未见作者公开改动原因，不推新模型、重跑方式或显著性。本报告只用评价元数据，不搜集安全边界外例题。 |
| #557 [DINO + Diffusion v1](https://arxiv.org/html/2305.15347v1) → [v2](https://arxiv.org/html/2305.15347v2#S4.T3) | 重要评价修订。融合已在 v1；v2 表 3 才明确增加带训练 bottleneck 的配对结果（同为 SPair-71k PCK@0.10，DINOv2 69.9、SD 66.3、融合 74.6）；无 bottleneck 的三行 v2 则为 55.6、57.2、64.0。不能把 74.6 当纯零训练的融合性能。表 6 另给错误交集，SPair 的三个阈值下 SD/DINO 各自单独成功之和为 29.7/31.1/30.0%，是互补信号而不证明何种机制导致互补。表 3 某些监督基线 per-image、其余 per-point，不做直接排名外推。 |
| #569 [E3VA v1](https://arxiv.org/html/2306.09729v1) → [v2](https://arxiv.org/html/2306.09729v2#A0.T8) | 重要成本边界。绕开骨干反传在 v1 已有；v2 表 5–6 分别测试低秩和并行，表 8 补 Pascal VOC 训练/推理分账：E3VA vs LoRA 训练峰值 4,819 vs 10,127 MB，而推理 3,623 vs 3,617 MB、8.5 vs 8.9 batch/s。参数量和训练内存不是推理提速代理，需按原测试硬件、任务与运行条件限制，不类推语言模型。 |
| #634 [Reward SAE v1](https://arxiv.org/html/2310.08164v1) → [v2](https://arxiv.org/html/2310.08164v2#S6.T3) | 重要方法评价修订：v2 增 GPT-Neo-125m 与两组重构/稀疏对照（附录表 6–7），定义表 3 为 top-30 特征、每模型 3 次采样的聚合效用，表 4 为 30-token 前缀上 100 个续写的聚合效用。Pythia-70m 表 3 61.2/94.3 与表 4 的 68.8/137.6 不是同一指标样本；不可与 v1 原表 58.1/90.9 作简单改进归因。只作小模型解释/可靠性审阅，不外推任意奖励模型或行为安全。 |
| #696 [Griffon v1](https://arxiv.org/html/2311.14552v1) → [v2](https://arxiv.org/html/2311.14552v2#A1.T7) | 重要评价及数据修订。统一定位输出在 v1 已有；v2 附录追加扩充数据、不同增强模型与短语定位的 ANY/MERGED 协议。表 5 中 7M 的 Griffon-13B+ RefCOCO val 89.4，4M 的任务特化 13B* 为 90.1，更多数据不等于相同目标更优。表 6 24.8 mAP 限 MSCOCO val2017、448 输入，表 7 两种框协议不合并；不将不同分辨率、数据及任务的结果解释为统一成本收益。 |

## 末轮确版核验

此外采用 #553 EM/F1 列位纠错、#554 可靠性训练预算、#563 新增消融协议、#616 逐类失败、#636 归纳提示成本、#680 多图子集、#695 深度条件扩展；每项精确父版、关键表和反例见[日报 §4](../../30/README.md#4-证据与知识整合)。与上面的 11 项合计 18 个重要修订，均不重复评分。#695：v1 已有相对视图与边缘条件；v2 [附录 D](https://arxiv.org/html/2311.14494v2#A4)明确按同类训练设置另训深度条件版，[图 6](https://arxiv.org/html/2311.14494v2#A2.F6)在 HTML 中排于附录 B.1。新增证据只支持另训后得到的定性多视图结果，不证明原边缘 checkpoint 零样本接收深度，也没有 3D 几何误差、等耗时或相同质量的对照。本日仅采用条件扩展。

| 高信号排除 | 定点依据 |
| --- | --- |
| #519 [ChatGPT Multitask v3](https://arxiv.org/html/2302.04023v3) → [v4](https://arxiv.org/html/2302.04023v4) | 主体 474 行中新增的是 FLoRes 标签说明的差异，GPT-4 的小样本附录前后已在；标题和样本口径重写不认新训练/评测。 |
| #548 [Marsellus v2](https://arxiv.org/html/2305.08415v2) → [v3](https://arxiv.org/html/2305.08415v3) | 两确版章节标题、21 图表注及 69 正文段规范化一致；不以作者登记时钟另封装成新器件性能。 |
| #552 [RECODE v3](https://arxiv.org/html/2305.12476v3) → [v4](https://arxiv.org/html/2305.12476v4) | #29 日已处理 v3 的训练/免训练对照。本日 v4 表中 4 行差为引用编号、数值 8.9/15.2/18.5 等不动，不搞重复修订。 |
| #623 [Embodied Decision v3](https://arxiv.org/html/2310.02071v3) → [v4](https://arxiv.org/html/2310.02071v4) | 26 个表格行一致；表 1 表注确将 P/C/A 的 C 从 Action 改为 Cognition，另删重复符号解释，原表结构和方法已分三维。是表注勘误，不改评价协议、样本分数或真实设备行为。 |
| #626 [v1 表 5](https://arxiv.org/html/2310.03211v1#S3.T5) → [v2 表 5](https://arxiv.org/html/2310.03211v2#S3.T5) | 父版 §3 已比较不同规模的冻结视觉骨干 ViT-L／ViT-g；v2 只在 Params 列明示 304M／1.0B，评价数不变，VSR 52.7→50.16 的反例也已见 v1。仅作为父版读表注，不改对照、实际成本或采用结论；不单列重要修订或进入本日 Books。 |
| #629 [Optimizing with LLM v1](https://arxiv.org/html/2310.05204v1) → [v2](https://arxiv.org/html/2310.05204v2) | 方法动线与六类图基本对应，术语和图释重写；未新增可隔离的等迭代预算或系统工作负载，作为局部黑箱优化说明排除。 |
| #632 [C-VQA v2](https://arxiv.org/html/2310.06627v2) → [v3](https://arxiv.org/html/2310.06627v3) | 昨日 v2 新的分量比较已采用；本次 48 个表格行一致，改示例注和补充材料层级，不升级协议。 |
| #663 [On the Road v1](https://arxiv.org/html/2311.05332v1) → [v2](https://arxiv.org/html/2311.05332v2) | 加少量非英语路牌误解叙述，图注/表格不变；作为实车边界的定性案例不足以作新可比技术判断，不收驾驶操作。 |
| #601 `2309.02705v1→v2` | v1→v2 题摘确实变化：v2 新增经验性防御主张，并将其与有界形式化保证分开。未获可独立审阅的非操作性保证范围、正常输入误拒与成本结果，不采用为正面证据；不评判全文，不记录攻击或复现。 |
| #650 `2310.17025v1→v2` | 确版 v1/v2 官方题摘相同，但未深入风险部分；没有取到足以改变项目防御判断的非操作性证据。按安全／范围排除，不从题摘相同推断全文或制品无差异。 |
| #710 [Replay Across Experiments v1](https://arxiv.org/html/2311.15951v1) → [v2](https://arxiv.org/html/2311.15951v2) | 两版 HTML 的 89 段正文、表行与图注相同；独立回执定位 p.3 图 1：同一流程图由 500×236 换为 1679×795，标签和箭头不变。图像分辨率确有变化，不算方法或评价增量，不据此判断早公开。 |

## Seed ID13 Diffusion Glancing Transformer 窗外重要修订

[旧 v1 原件](https://arxiv.org/pdf/2212.10240v1)（17 页）§3 与合成数据表 1–2 已给模态扩散和残余 glancing，表 3–7 已含翻译、释义、图像描述和消融；[v2 原件](https://arxiv.org/pdf/2212.10240v2)（15 页）仍为同一机制，新增附录 G 表 10–11 的 chrF 与 COMET，结论随指标变化，不能当作原有 BLEU 或速度的重测。此处只定点比较采用差额，不重复记家族或以 2024 会议稿代父版。

[官方履历](https://arxiv.org/abs/2212.10240v2)给 v1 提交 2022-12-20 13:36:25 UTC，v2 提交 2023-11-29 08:30:34 UTC（BJT 16:30:34）；[本窗原榜](https://web.archive.org/web/20231129050646id_/https://arxiv.org/list/cs/new)实读至 #711 未见该 ID，[次日原榜](https://web.archive.org/web/20231130040911id_/https://arxiv.org/list/cs/new)实见 Replacement #430。Seed ID 13 的 BJT 11-29 标签不证明 v2 增量在本窗可见；本日排除。仅在取得 BJT 11-29 已有附录 G 同等增量的具时钟公开原件时重开。
