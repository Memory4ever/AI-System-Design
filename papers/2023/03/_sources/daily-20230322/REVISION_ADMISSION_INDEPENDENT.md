# 2023-03-22 Daily：更版与两项登记线索独立准入

复核者：Laplace（非作者）。独立结论：五项更版窄准入（#670、#692、#738、#807、#852），#103 只收同模型可解析率对照，#151 为早公开同家族；不是整日 §6 终审。

依据：北京时间 2023-03-21（UTC `[2023-03-20T16:00:00Z,2023-03-21T16:00:00Z)`）；[实际 Tue 21 Mar 23 原榜](https://web.archive.org/web/20230321011040id_/https://arxiv.org/list/cs/new)已有独立回抓与比对，本次定点读该榜对应 New/Replace 的 ID、arXiv 官方版本历和 `/tmp/asd-march22-writer/` 的直接父版、当窗确版原件。提交记录只辅助分辨版本，不当成公告时刻。只读具名的普通评价、系统和生成对照，不读安全排除材料，不提取媒体。

## 实质更版

| 原榜 | 原件实差与准入限度 |
| --- | --- |
| #670 [Distrust v4](https://arxiv.org/html/2204.07682v4#S7.SS2) | **准入新的实证，不重报旧方法。** [v3](https://arxiv.org/html/2204.07682v3) 已有 60 个 SYN、旧 proof-of-concept 及超参附录；v4 §7.1/§7.2 明确从五个真实数据集变七个。直接父版无 Real-sim/SRAA 或 Gisette，当窗版为这两个新增文本/图像分类切片训练相应的模型，Fig. 8(e–h) 只画各 distrust 分箱的 FPR，整体模型准确率高不消除错误集中这一观察。只能作为两个高维任务的关联/反侧；不把分箱 FPR 当每例置信校准，也不推广到所有分布或设普适阈值。 |
| #692 [Merak v3](https://arxiv.org/html/2206.04959v3#S4.T2) | **准入准备开销的新量化。** [v2 §5.2](https://arxiv.org/html/2206.04959v2#S5.SS2) 已有同图子图序列缓存与重启/遍历配置动机。v3 Table II 的 W/o Cache → Cache（分钟）为 GPT-1.4B 6.25→0.19、2.5B 9.85→0.26、175B 48.57→0.48；这是 graph-sharding 步骤重复准备，不是新并行机制、单步吞吐或训练总时长，也不证明异构模型可复用相同缓存。版本历 v4 是后一次，不读入本窗。 |
| #738 [Plug-and-Play VQA v3](https://arxiv.org/html/2210.08773v3#S3.E2) | **准入关键公式纠错。** [v2 §3.1 Eq. 2](https://arxiv.org/html/2210.08773v2#S3.E2) 截取梯度的非正半轴（`min(0,g)`），v3 同式改取非负半轴（`max(0,g)`），两者对参与 patch relevance 加权的梯度不同。紧接公式用 relevance 决定问句引导的 patch 采样，不能按“正文/指标相同”略过。可说 v3 修正可复查的公式口径，不能说新版重跑、历史实现曾取负梯度或实验结果已变化；主表对照数原样保留。 |
| #807 [Query-as-context v2](https://arxiv.org/html/2212.09598v2#S4.T2) | **准入新反侧。** [v1](https://arxiv.org/html/2212.09598v1) 的方法和 query 数量本来就有。v2 Table 2 的 BEIR 平均 coCondenser 0.441→0.456、CoT-MAE 0.417→0.456，但 FEVER 两者均降；Table 3 coCondenser 1.41→1.06 s/it、16684→11822 MB，CoT-MAE 也列，但属于预训练迭代与驻留内存，不包括生成 query，也不是在线检索。Table 5 的两种训练配对各半抽取，个别切片有升、整体不一致优于 query-only；可附新 Table 6 的 200/组人评 35.5% 对 56.5%，不代替检索效度。 |
| #852 [T2I-Adapter v2](https://arxiv.org/html/2302.08453v2#S4.T2) | **准入新评价，不重报冻结主干和结构组合。** [v1](https://arxiv.org/html/2302.08453v1) 已有相应机制但无同表。v2 Table 1 的 COCO val 5,000、各输入仅一次随机输出；原 SD 文本条件 FID 24.68、文字+分割 16.78，输入条件不同，不能归因架构改动。Table 2 四尺度 encoder-only/decoder-only/两处注入 FID 17.36/18.32/18.08；固定 encoder 时一尺度为 22.66，是该图像控制实验的证据，不是越多越好、普遍的控制匹配证明或推理成本比较。 |

## 有影响的排除及轻量直比

- #725 [EcoFormer v3](https://arxiv.org/html/2209.09004v3#S5.T2) 非新增机制，但不能写“无技术版差”。[v2](https://arxiv.org/html/2209.09004v2) App. A attention-only 操作数/能耗估算与 App. B RTX 3090 对 MSA、KLA 的单独吞吐表在 v3 删除。Table 2 全模型口径与 MSA 850→1379 images/s（PVTv2-B0）仍在；不能用 v3 支持被删的 attention-only 数或 KLA 对照，能耗亦非板卡测电。原件未说明删除缘由，不虚构结果被撤回。
- #785 [LVDM v2](https://arxiv.org/html/2211.13221v2#S5) 新 §5 确增文本条件的空间初始化与恒等初始化时序块，同时改变训练规模，未提供同任务受控新结果，故只保线索；v2 重排的无条件 Tables 1/2 关键读数在 [v1](https://arxiv.org/html/2211.13221v1) 已有，v1 的正则消融不能作为 v2 新证据。仅取原文及表，不取生成媒体。
- #904 [AdaDFQ v3](https://arxiv.org/html/2303.06869v3#S3.T3) 和 [v2](https://arxiv.org/html/2303.06869v2#S3.T3) 的 Table 3 五行消融改读值（如双缺失行第二列 70.06→66.27），全组件 38.10/70.29 未动。应以 v3 读取本版消融且不沿用排序；没有说明同配方怎样改变、主体工作点没变，作为确版纠错提示隔离、不立独立机制候选，不用普通量化数据推论隐私。
- #740 [Imagic](https://arxiv.org/html/2210.09276v3) 的直接父版已写 Stable Diffusion 适用、八个 seed 择优、人评及固定 seed 的 fine-tuning 对比；#784 [InST](https://arxiv.org/html/2211.13203v3) 结论改写但两版结果表一致；#897 [Grounding DINO](https://arxiv.org/html/2303.05499v4) v3/v4 的十四个表一致，编辑说明不产生新对照。#933 [Conversational Search](https://arxiv.org/html/2303.09258v2) 两版 §3/4 的方法和长段相同，原件有十个编号表（不是七个），全表读数相同；新增 venue/DOI 不是实验。以上不报为新首发或新技术结论。

## New 定点补检

- #103 [GPT 历史模型 NLU 评估 v1](https://arxiv.org/pdf/2303.10420v1#page=27)：独立读完整摘要、PDF §3.2/3.3、§4.1.2 与 App. A.3 Table 24。**窄准入同一个 davinci 的零样本格式对照**：加末尾 `Answer` 后 SNLI 可解析率 0→86、MRPC 0→100、Laptop 13→87，而 Restaurant 14→13、IMDB 95→94。增量是评估必须保留输出可解析率及实际计分分母；不是正确率增加，也不保证换模板/端点仍同样。其余六模型比较的不同 100/1000/全量选择及每数据集挑三组较佳提示限制因果，不能归因为 RLHF 或模型版本的普遍退步。
- #151 [AdaLoRA arXiv v1](https://arxiv.org/html/2303.10512v1)：核 [2023-01-28 论坛原回放](https://web.archive.org/web/20230128050104id_/https://openreview.net/forum?id=lq62uWRJjiY) 和 [2023-03-14 论坛原回放](https://web.archive.org/web/20230314215230id_/http://openreview.net/forum?id=lq62uWRJjiY) 的作者保存实物，前者同 forum ID、公开 readers 与可读 MARVEL 核心描述，后者具名 AdaLoRA、同一裁剪思路并指向作者实现。可关闭此窗“首公开”身份，不将聚合或存档日期冒充具体首发时刻；没有具名本窗实差则不重报。未绕当前挑战页。

本回执只解决上述准入、确版差分与具名排除，不代替 03-22 正文逐项证据、Books 处置、机构源限额或整日验收。
