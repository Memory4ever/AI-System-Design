# 2023-05-26 Daily：第二组前十一项独立证据复核

**结论：十一项准入、标准审阅范围及「仅报告」处置可保留；下列正文更正后，§6 可引用本分项，不是整日通过。** 复核者为 04-01～04-10 分片作者，未写本日报或相应 Books。本次读实际精确 v1 的方法、必要表格及适用边界，再对照[当前 §3](../../26/README.md#3-候选与判断)、[§4](../../26/README.md#4-证据与知识整合)；[SECOND_ADMISSION](SECOND_ADMISSION_INDEPENDENT.md)只作准入交接。未重做首 26、未读后继 19+7，也不通过本回执关闭 §2 或整日来源。

**身份与窗口。** 北京 2023-05-25，对应 UTC `[2023-05-24T16:00Z, 2023-05-25T16:00Z)`；读取 [01:12:53Z 原榜](https://web.archive.org/web/20230525011253id_/https://arxiv.org/list/cs/new) 与 [15:39:32Z 原榜](https://web.archive.org/web/20230525153932id_/http://arxiv.org/list/cs/new) 缓存，二者 `announced Thu, 25 May 23`，SHA-256 同为 `2bfb3bd25acb2d61841debc6a6dfaf92cac521eaf27df01715cd7ae22c0200d7`。所核 11 个 ID 均在 New 1–614，不以提交时间代公告。原榜 **GRACE 为 #340 / `2305.14934`**；#169 是另一 ID `2305.14678`，不在当前写好的十一项内，未复核。

## 给 05-26 作者：更正 §4

- **#260：** `40` 个标注的等误差说法见摘要及 §1，oracle 口径见 §3.3，设置级比较是 §5.2/Table 1。**Table 2 是 LLaMA-13B/MMLU 的 4-shot、5-shot 和混合设置消融，不是 40 个标签的出处。** `7/12` 是各设置内最佳元模型/特征组合对各自基线，不是预先固定一个配置在七组都赢；另外五组传统代理更准。
- **#327：** 方法是 §4，53 与 95% 的证据位置分别是 **§5.1/Table 1** 和 **§5.3/Table 2**。53 是 Household 初始域的人工错误/修改注释计数，含轻微项，不等 53 个都破坏执行；95% 是作者所报的 Household Fast Downward 结果，Logistics 另列 100%。两者均使用修订域、已给初始状态及 GPT-4 目标翻译；不是跨场景总率或未经修订的模型成功率。
- **#239：** 在成本句区分两个 checkpoint 与测试配置的 logits 路径。§4.2（脚注 15）/Table 3 的对比分支设 `α=1`，有 core、user 带证据、user 不带证据三项；不是逐步只取两个 logits，也不由此猜测实际串行调用次数或墙钟费用。原 factuality 数字不改。
- **#350：** 将「64K、30 词」写成「长度 64K、词表大小 30」。架构边界可指 §3/Fig. 1 的非重叠 time bin 和系数右移一格，再各自做局部 masked attention；Table 2 不认证实际流式实现的逐 token 因果或延时。

## 十一项确版读回

| 原榜位置与版本 | 对照与判定 |
| --- | --- |
| #24 [NeuralMatrix v1](https://arxiv.org/pdf/2305.14405v1) | §3.2 是非线性分段映射，§4.1/Tables 3–4 拆 45nm GEMM 设计建模、CPU/GPU/Orin 实测及借用的 FPGA/ASIC 数据。ALBERT SST-2 FP16 `92.50→88.42`、INT8 `89.76→85.28`，BERT-Base FP16 `92.32→92.32`；GPU 3090Ti/3900Ti 冲突及括号差值不采，不能签一律等质或硬件倍数。 |
| #60 [NAIL v1](https://arxiv.org/pdf/2305.14499v1) | §§5.4–5.5/Table 5，同一 BM25 选集上的 Contriever/NAIL nDCG@10 为 BEIR `.463/.465`（平均不含 MS-MARCO）、MS-MARCO `.371/.377`；全索引检索另列。文档词项权重移到建库，无在线 query encoder；比较并非并发时延或等成本。 |
| #86 [Sources of Hallucination v1](https://arxiv.org/pdf/2305.14552v1) | §5/Table 2，随机前提的分层假阳性率：LLaMA-65B `39.7/20.7`、GPT-3.5 `41.3/18.8`，按各模型自己判假设真或未判真分组，不证自然幻觉率、成员资格或共现因果。 |
| #97 [From Characters to Words v1](https://arxiv.org/pdf/2305.14571v1) | §3.5 的英语 spaCy、1024 字符词表、词内/词间上限 20 字符/512 词实有；§4.2/Table 3 同时扰动微调和评价，SQuAD 仅动问题。不能说消除切词、跨语种等效或运行必更快。 |
| #234 [UniChart v1](https://arxiv.org/pdf/2305.14761v1) | §5.3/Table 5，同 512² 的 ChartQA relaxed accuracy 平均 `64.72`，去 data table generation `63.04`，去 numerical & visual reasoning `59.76`；不能与 Table 4 的微调后 BLEU 同读。§5.4/Table 6 的 150 张图中只首 100 张双标，α `.54`；摘要信息量不保证全部事实或图元忠实。 |
| #239 [SSD-2 v1](https://arxiv.org/pdf/2305.14771v1) | §§4.1–4.3/Table 3，同架构 `λ_user=0/.3/1` 的 factuality `9.34/9.64/7.26` 为 GPT-3.5-turbo 打分。按上补两模型三项 logits 的成本口径；未证事实正确、隐私、与 OPT 隔离架构变量或同成本。 |
| #260 [Estimating Capabilities v1](https://arxiv.org/pdf/2305.14802v1) | §§3.3、5.2/Table 1 + 摘要/§1：任务级聚合 MAE，保 `7/12` 对 `5/12`，迁移需要其他任务标签。按上改 `40` 的定位，不是未标目标的逐例置信校准或保证。 |
| #299 [Teacher-free Distillation v1](https://arxiv.org/pdf/2305.14864v1) | §§4.3、5.1/Tables 3–4，同截断初始化、24 层去 12，加训 C4 20B token；1.1B 是父 checkpoint。8×A100 80GB 的约 32h/48h 与 SST-2 `.5310/.6112` 同属该配置、不同量尺；保留继承预训账，不主张处处同质。 |
| #327 [World Models for Planning v1](https://arxiv.org/pdf/2305.14909v1) | §§4、5.1–5.3/Tables 1–2；只核普通家庭和运输域。将初稿注释计数、人工修域、给定初始状态并译目标后的规划分开；按上改定位和分母，不外推现实约束或权限。 |
| #340 [GRACE v1](https://arxiv.org/pdf/2305.14934v1) | §§3–4/Table 1，LLaMA-7B GSM8K greedy / 20 样本 SC / 单 GRACE / GRACE+SC 为 `12.9/20.7/16.2/30.9`（LLaMA 聚合三次运行）。单 GRACE 不总胜 SC；步骤候选和另训 T5-Large encoder 评分器不免费，算术结果不代外部验真。 |
| #350 [Focus v1](https://arxiv.org/pdf/2305.14952v1) | §5.1/Tables 1–2，在 64K、词表 30、两层宽 64 的合成关联回读上 Focus/Hyena `100/100`，Focus-H `28.0`、Flash Transformer `26.7`；Focus-H 是非自适应已学习滤波消融。§4.2 还计共享 global convolution、FFT 和 chunk attention，不写整体线性延时。 |

**Books 决定。** 逐行读回 11 项均为 `2+2+2=6`、`标准完成`、`仅报告`；上述修正不产生新的长期命题或当前书稿写入。对 #350 定点读了 [Ch22 计算、状态与读取合同](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同) 及本章已有的有限时间滤波论述；该合成固定设置不改这些设计边界。没有改报告、Books 或共享游标；第三方其余审阅另行处理。
