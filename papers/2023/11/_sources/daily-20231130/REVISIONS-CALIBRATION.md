# 2023-11-30 Daily：独立版本复核

复核者：当前会话（非本日作者 Nash）；检查于 `2026-12-11T12:53+08:00`。对象为 [作者版本记录](REVISIONS.md)、[发现记录](DISCOVERY.md) 及 [报告 §4](../../30/README.md#4-证据与知识整合)。本回执只处理 19 个拟采纳 Replacement、8 个具名版本排除、2 个安全边界 Replacement 和 2 个归属排除；不是首批、机构覆盖、Books 写后或整日验收，不签 §6。

## 原榜和判定口径

- BJT 来源窗 2023-11-29，即 UTC `[2023-11-28T16:00Z, 2023-11-29T16:00Z)`。独立下载 [11-29 05:06:46Z](https://web.archive.org/web/20231129050646id_/https://arxiv.org/list/cs/new) 和 [15:59:42Z](https://web.archive.org/web/20231129155942id_/https://arxiv.org/list/cs/new) 两份完整回放，解压后分别 1,440,574 / 1,440,513 bytes，SHA-256 为 `d646a31c6960511af1245680f583e267273f6c9211937da4794e6f09049f0075` / `fc703fd3adc66d6781bb556855461cc3aa2b4395edb11474be5e2abb86b7bc68`。实际计 711 个条目，Replacement #473–711；这里核指定主题材料，不把 239 行扩成全文队列。用榜位、官方 Submission History、相邻精确父子版核对。提交较早的 8 个拟采纳项（#512/#554/#555/#569/#570/#680/#695/#696）另点查[前日完整榜](https://web.archive.org/web/20231128040905id_/https://arxiv.org/list/cs/new)，均未在该榜出现；未把提交时钟当公告日。
- 指定 19 项均完成精确文本和相关图表／证据差分。建议保留 **18 项**重要修订、**#626 改判不单列**。#570/#695 需要正文定位修正，#687 数值冲突没有修复。所有保留项都只采本版差额、不重复评分；现有证据可限于日报，不据此签 Books 整合。下表判断不替代其他批次复核。

## 19 个拟纳入 Replacement

| 榜位、精确父子版 | 独立判断与正文边界 |
| --- | --- |
| #512 DSI++ [v1](https://arxiv.org/html/2212.09744v1) → [v2 表 1](https://arxiv.org/html/2212.09744v2#S5.T1) | **保留。** 新增只更新 doc ID 参数的 NQ 对照。以联合库继续训练时，新库 Index acc. 94.6、Hits@1 10.8；全参数对应 91.8、34.0。前者是正确生成 doc ID 的索引任务指标，不是底层数据库事务写入成功率；均为作者实验，不外推所有 RAG。父版已有 SAM 与重放。 |
| #553 Comparative Reasoning [v3](https://arxiv.org/html/2305.14457v3) → [v4](https://arxiv.org/html/2305.14457v4) | **保留纠错。** 标准化后 90 个表格行仅变 ChatGPT 一行：HotpotQA、2WikiQA 两对 EM/F1 交换为 62.68/73.45、74.33/82.95；均值 35.85 与余列不动。可按当前列位取值，不能说重跑或性能提升。 |
| #554 Negative Feedback Training [v1](https://arxiv.org/html/2305.14561v1) → [v2 表 2](https://arxiv.org/html/2305.14561v2#S4.T2) | **保留。** 新表区分 OVF 预训 +0/+50/+100/+200 epoch（10.75/55.97/57.15/56.05）与从零 200 epoch（63.50）；IRS 是另一行，训练路径及合计预算不同。仅保留模拟条件下训练选择及 100→200 非单调结果，不涉设备攻击或对真实器件的保证。 |
| #555 CED [v1](https://arxiv.org/html/2305.14726v1) → [v2 表 2](https://arxiv.org/html/2305.14726v2#S4.T2) | **保留。** §3.2 与聚类对照确为增量；Davinci 八任务宏平均 NN/CED/+Clusters 为 .629/.648/.645，扩至 2,048 候选并固定 256 个小模型不保证收益。另有预评分及聚类成本，不能写等总预算。 |
| #557 DINO + Diffusion [v1](https://arxiv.org/html/2305.15347v1) → [v2 表 3](https://arxiv.org/html/2305.15347v2#S4.T3) | **保留。** 父版已有融合；新表同 SPair-71k PCK@.10 比三个特征分支、有训练瓶颈 69.9/66.3/74.6、无瓶颈 55.6/57.2/64.0。表 6 错误互补不识别起因；不混 per-point 与 per-image，不称 74.6 为免训练成绩。 |
| #563 HiFA [v2](https://arxiv.org/html/2305.18766v2) → [v3 §5.2](https://arxiv.org/html/2305.18766v3#S5.SS2) | **保留。** 父版原有去 image-space loss 的对照；图 5 加 image-only/latent-only 及完整设置的直接展示，图 6–7 补替代正则和退火比较。图中局部纹理和深度变化不是定量几何误差，也不是端到端速度。 |
| #569 E3VA [v1](https://arxiv.org/html/2306.09729v1) → [v2 表 8](https://arxiv.org/html/2306.09729v2#A0.T8) | **保留。** 新 VOC 表 E3VA/LoRA 训练峰值 4,819/10,127 MB，但推理 3,623/3,617 MB、8.5/8.9 batch/s； v1 已有骨干反传绕行。不得借另一张 GPU 可训练性表为表 8 补未明确绑定的设备配置，也不泛化至 LLM。 |
| #570 Masked Diffusion [v3](https://arxiv.org/html/2306.11363v3) → [v4 表 2](https://arxiv.org/html/2306.11363v4#S4.T2) / [表 3](https://arxiv.org/html/2306.11363v4#S4.T3) | **保留，修正文定位。** CelebA 64² 的 U-ViT 2.08（估算）/MaskDM-S 2.09 V100-days、FID 2.87/2.27 在 **表 2**，非 §4 现写的表 3；表 3 是 LSUN（另有 §4.3 的 1.63+0.17 V100-days）。父版已有 CelebA 的 MaskDM-S 2.09 实验口径及主机制；折算或估算均不作同卡实测速。 |
| #616 CLIP-DIY [v1](https://arxiv.org/html/2309.14289v1) → [v2 A.3.4/表 5](https://arxiv.org/html/2309.14289v2#A1.T5) | **保留。** 新表是 Pascal VOC 逐类 IoU（含 background 87.6），家具类的低表现和前置显著性是诊断，不是遮挡因果干预；原主表与旧例图不重收。 |
| #619 FELM [v1](https://arxiv.org/html/2310.00741v1) → [v2 表 4](https://arxiv.org/html/2310.00741v2#S4.T4) | **保留评价修订。** Vicuna-33B All/seg/Vanilla 的 segment 列 F1/P/R 28.7/17.6/79.0→28.9/18.0/73.3；All/resp/Link 的 segment 列是另一行 40.7→46.4（F1）。样本总表未动，不推重跑、准确性提升或统计显著；未采用敏感例题。 |
| #626 Multimodal Performance [v1 表 5](https://arxiv.org/html/2310.03211v1#S3.T5) → [v2 表 5](https://arxiv.org/html/2310.03211v2#S3.T5) | **改判，不单列重要修订。** v1 §3 已明确较大冻结视觉骨干 ViT-g 对 ViT-L、其余配置保持；v2 加 Params 栏 304M/1.0B，60 个格式化表行中变化来自表头和这两行，结果全相同。补注有助读表，但没有改变干预、对照人口、预算或结论；VSR 52.7→50.16 的反例也早已在 v1，两版仍泛称整体改善。建议附记父版，不当当日新家族或 Books 证据。若维持纳入，须点出仅靠此新增字段才可作的实质设计判断。 |
| #634 Reward SAE [v1](https://arxiv.org/html/2310.08164v1) → [v2 表 3–4](https://arxiv.org/html/2310.08164v2#S6.T3) | **保留。** 新增 GPT-Neo-125m，以及表 3 top-30/每模型三次采样、表 4 30-token 前缀/100 个续写的不同效用估计，附录另有稀疏和重构。Pythia-70m 的 61.2/94.3 与 68.8/137.6 分属两组；只作小模型解释性测量，不作行为安全、因果或真实奖励保证。 |
| #636 Hypothesis Refinement [v1](https://arxiv.org/html/2310.08559v1) → [v2 表 12](https://arxiv.org/html/2310.08559v2#A2.T12) | **保留。** 新的人类／外推和预算证据改变对照口径。MiniARC GPT-4 IO vs T=3,N=5 为平均 3.0/27.2 次、6.4/36.5 美分，只是该历史实验；提示、调用数、例子噪声不同，表 2/13 的可读偏好不能替代执行指标。 |
| #637 LoftQ [v3](https://arxiv.org/html/2310.08659v3) → [v4 表 8](https://arxiv.org/html/2310.08659v4#A1.T8) / [附录 H](https://arxiv.org/html/2310.08659v4#A8) | **保留。** 新 GPU footprint 的 GSM8K、sequence 384、batch 1、7B/13B 15/24 GB 无同条件性能分母；附录新增 2D 卷积低秩分解的形状构造，不能当实测部署或 group/stride 普遍支持。混合位宽与主要 2-bit 数值早已有。 |
| #680 CORE-MM [v1](https://arxiv.org/html/2311.11567v1) → [v2 表 6](https://arxiv.org/html/2311.11567v2#A3.T6) | **保留。** 新子集 47 项（27 中、20 高复杂度）。拼图/分别供图 GPT-4V 57.61/71.19，Fuyu-8B 8.21/7.16，EMU 28.21/27.76。反方向是真实的，不能从这组子集判定统一拼接策略或复用总榜。 |
| #687 ShareGPT4V [v1](https://arxiv.org/html/2311.12793v1) → [v2 表 7](https://arxiv.org/html/2311.12793v2#A2.T7) | **保留谱系审计，不采新性能。** 附录 A–D 确增来源组成、提示来源、词法统计与样本；27.3%/27.4% 名词比例不是语义或真值一致。两版正文 1549.8 对表 5 的 1539.8 都存在，44 A100 GPU-days 与 558K 对照已在 v1。 |
| #695 MVControl [v1](https://arxiv.org/html/2311.14494v1) → [v2 附录 D](https://arxiv.org/html/2311.14494v2#A4) / [图 6](https://arxiv.org/html/2311.14494v2#A2.F6) | **保留，修正文定位。** v2 明文声明另训深度版的位置是 **Appendix D**，图 6 在 HTML 被放进 B.1 部分；应引两者，不只引 B.1。相对视图、边缘条件是旧机制；新增只证这种训练路径下的定性支持，不证边缘 checkpoint 零样本接受深度、3D 几何质量或等耗时。 |
| #696 Griffon [v1](https://arxiv.org/html/2311.14552v1) → [v2 表 7 与附录](https://arxiv.org/html/2311.14552v2#A1.T7) | **保留。** 7M 的 Griffon-13B+ / 4M 特化 13B* 在 RefCOCO val 为 89.4/90.1，训练数据和目标都不同。24.8 mAP 只对应表 6 MSCOCO val2017、448 输入；Flickr30K Entities 的 ANY/MERGED 不能合并。统一坐标接口不是新版发明。 |
| #711 Video-Bench [v1](https://arxiv.org/html/2311.16103v1) → [v2 表 2](https://arxiv.org/html/2311.16103v2#S3.T2) / [表 3](https://arxiv.org/html/2311.16103v2#S6.T3) | **保留评价修订。** C-UniVi 总均值 33.05→35.31、MSVD-QA 38.15→48.60、TGIF-QA 33.48→41.30；Video-ChatGPT 总均值 38.52 不变。表 3 D 面板 33.61→35.10 单列，不能拿它替 E 面板；名次局部变，不推作者重跑或模型权重改变。 |

## 具名排除与日期归属

| 榜位、精确父子版 | 独立处置 |
| --- | --- |
| #519 [v3](https://arxiv.org/html/2302.04023v3) → [v4](https://arxiv.org/html/2302.04023v4) | **维持排除。** 474 个表格行仅 FLoRes 目录行变，Goyal 引用年份／后缀改了，12 语种、每语种 30 及评价数值不动；GPT-4 小样本评估父版已在。不是新增样本、重新评价或训练。 |
| #548 [v2](https://arxiv.org/pdf/2305.08415v2) → [v3](https://arxiv.org/pdf/2305.08415v3) | **维持排除。** 官方更正说明是补作者、加期刊 DOI；两版 15 页，16 个可解码 PDF 栅格资源内容指纹相同，HTML 正文、表行和图注同；不把书目修复当模拟器件性能更新。 |
| #552 [v3](https://arxiv.org/html/2305.12476v3) → [v4](https://arxiv.org/html/2305.12476v4) | **维持排除。** 四处表行差异是 Motifs/COACHER/DPL/CaCao 等引文字样，评价列未变。父版已有训练法与免训练法的对照，不重收。 |
| #623 [v3](https://arxiv.org/html/2310.02071v3) → [v4](https://arxiv.org/html/2310.02071v4) | **维持排除，记录真变化。** 表 1 文字确将 P/C/A 的 C 从误写 Action 更正到 Cognition，并去掉表注末尾的重复符号解释；所有表格行不变，原表结构和方法已经区分三维。是表注勘误，不改变评价协议、样本分数或真实设备行为。 |
| #629 [v1](https://arxiv.org/html/2310.05204v1) → [v2](https://arxiv.org/html/2310.05204v2) | **维持排除。** 图 1 真重画，明确历史结果回馈；但父版正文已经从样本构造 loss 并迭代反馈。另 10 个图像资源逐件 SHA-256 相同，三条度量仅公式编号/版式重排；没有新等预算证据。 |
| #632 [v2](https://arxiv.org/html/2310.06627v2) → [v3](https://arxiv.org/html/2310.06627v3) | **维持排除。** 两版 48 个表格行相同，补充材料标题层级和三幅例图编号变；正文里的 31.2% 及原题／反事实的不对称解释未变，不升格为协议修订。 |
| #663 [v1](https://arxiv.org/html/2311.05332v1) → [v2](https://arxiv.org/html/2311.05332v2) | **维持排除。** 补充部分多语路牌和拥挤计数的定性界限，并加总结；29 个图注未变，未见新样本口径或有条件对照。不把早有的感知问题升格为新增实证，不记驾驶操作。 |
| #710 [v1](https://arxiv.org/html/2311.15951v1) → [v2](https://arxiv.org/html/2311.15951v2) | **维持排除，不能称制品无变化。** 89 段文字、表行与图注相同；两精确 PDF 中一张栅格资源变化，定位 p.3/Fig.1。从 [500×236](https://arxiv.org/html/2311.15951v1/figures/rae_draft4_big.png) 到 [1679×795](https://arxiv.org/html/2311.15951v2/figures/rae_draft4_big.png) 实看同一回放流程、箭头和标签，只提高分辨率；不夹带前日 v1 早公开判断。 |
| #601 `2309.02705v1→v2` | **不纳入正面证据，安全范围保留。** 原榜与官方履历确认本日修订；两确版题摘非同文，v2 实际新增经验性防御主张，并把它与有界形式化保证分开。不能记为「只改版号」或宣称无实质变化；在没有可单独复核的非操作性保证范围、正常输入误拒及成本结果时，不采用。未审操作性部分，不记录攻击或复现。 |
| #650 `2310.17025v1→v2` | **安全／范围排除。** 原榜确为 v2 Replacement，两个官方题摘相同；没有采纳足以变更本项目系统防御边界的非操作性证据。不是全文或制品无差异的认证，未深入风险部分。 |
| Seed ID 13 [v1](https://arxiv.org/pdf/2212.10240v1) → [v2](https://arxiv.org/pdf/2212.10240v2) | **维持窗外。** 两精确 PDF 为 17/15 页；v2 p.15 新增 Appendix G/Tables 10–11 的 chrF/COMET，不能当 BLEU／速度重新测。11-29 BJT 原榜无此 ID；[下一份同期榜](https://web.archive.org/web/20231130040911id_/https://arxiv.org/list/cs/new)独立实见 #430。11-29 贡献归属只接受带时钟的同等新版证据，不以现行目录日期或投稿时钟代证。 |
| #167 MagicAnimate： [先前公开原件](https://raw.githubusercontent.com/magic-research/magic-animate/c0682319ff979f97fc8e028f841a041f0e2bee9c/assets/preprint/MagicAnimate.pdf) 对 [v1](https://arxiv.org/pdf/2311.16498v1) | **维持不重收。** [GH Archive 原档](https://data.gharchive.org/2023-11-23-3.json.gz)复取 id `33562605728`、`public=true`、北京时间 11-23 11:14:35、head 与固定原件一致。两 PDF 都是 10 页，SHA-256 不同，但 p.7 表 2 的 3.13/3.03 与 21.75/22.50 原采用证据一致。只有找到相对旧正文的实质采用差额才重开；并非声明全文逐字同一。 |

给作者及主会话：请定点修正 #570/#695 的证据定位，处理 #626 的准入与全表计数，不改其他候选日期。保留 #601 的安全边界和 #687 未修复的口径冲突。本回执不动正文、Books 或索引，也不代签。
