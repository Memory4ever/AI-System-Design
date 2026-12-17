# 2023-09-07 Daily：发现与续做

北京时间来源日 2023-09-06；UTC `[2023-09-05T16:00:00Z, 2023-09-06T16:00:00Z)`。检查时间 2026-12-16T10:26:12+08:00。只处理本日工作，不用 Catchup，不访问暂停来源。

## 日期与实际入口

- [适用的同期 arXiv 日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)。如使用首发组合依据，只对具名 v1 核投稿、日历和对应 DOI 的 `findable/arxiv.content` 登记。正文原公告优先；不将登记时刻改称实际公开时刻。
- [本窗 DataCite 登记入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-05T16:00:00Z%20TO%202023-09-06T15:59:59Z%5D&page%5Bsize%5D=10)。已执行的宽检索只是标题/主题查漏；非题摘证据，不枚举无关领域或拟造候选数。
- 原榜抓取 `20230906231553` 的 HTTP 200 正文为 gzip，解压才能见到 1,342 项。同期节假日规则把周二公告名义点换算至 09-06 08:00 BJT；捕获时间在北京日界之后，但正文仍明确保留这批历史分栏。用系统/多模态/模型机制题名作定位，再读确版完整摘要；没有把整榜派成逐项队列。
- 原榜 v1 定位：#17 00667、#90 00857、#139 00964、#146 00986、#218 01141、#224 01155、#230 01172；抓取标题与编号用来查身份，不用注册批量排序代替原榜。#146 [ModelScope-Agent](https://arxiv.org/abs/2309.00986v1)摘要提出数据、注册、检索与模型接入；作者已有开源项目，需核当日新增工具学习/控制机制或更早正文。#230 [FusionAI](https://arxiv.org/abs/2309.01172v1)区分分布式原型、分析与真实公网训练前暂不采用其硬件等价说法。
- 代表性范围保留：DataCite 所见领域病理图像生成 [2309.00748](https://arxiv.org/abs/2309.00748)仅用题名识别专病理任务，不收作通用生成证据；[2309.00770](https://arxiv.org/abs/2309.00770)适合作背景索引，独立筛选时核是否有新的校准证据，暂不当独立机制。#17 仅核评测构念与外部效度，不采用决策逃避或训练规避细节。

## 首批确版日期线索

| 材料 | v1 投稿 / 登记（UTC） | 精确 DOI |
| --- | --- | --- |
| [eDKM](https://arxiv.org/abs/2309.00964v1) | 09-02 15:16:35Z / 09-06 03:09:12Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00964) |
| [VGDiffZero](https://arxiv.org/abs/2309.01141v1) | 09-03 11:32:28Z / 09-06 03:13:21Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.01141) |
| [LoGoPrompt](https://arxiv.org/abs/2309.01155v1) | 09-03 12:23:33Z / 09-06 03:13:41Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.01155) |
| [Transformer 的弱上下文敏感语言外推](https://arxiv.org/abs/2309.00857v1) | 09-02 08:17:29Z / 09-06 03:06:41Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00857) |
| [Taken out of context](https://arxiv.org/abs/2309.00667v1) | 09-01 17:27:37Z / 09-06 03:02:12Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00667) |

## 停止范围

分支修正（本日单独实查 UTC `[2023-09-05T16:00:00Z,2023-09-06T16:00:00Z)`）：[Moonshot 默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z) `currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`；[ERNIE 默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z) `currentOid=c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`。二者过滤字段与本窗一致，`commitGroups=[]`、`filters.pagination.hasNextPage=false`。撤回之前把无效 `main` 路由的空结果当分支凭据；实际结果只界定项目，机构覆盖限制不变。

机构替代入口、源限制和候选提案见[日报 §2–4](../../07/README.md#2-来源覆盖)。以本窗实际原件为依据；没有找到的当期目录不等于零命中。沿原榜定位未处理的同主题线索与 Replacement；不要把非主线或重复 Cross 扩成逐项队列。
## 确版证据交接

- 六个既有候选不迁日期。独立最小范围：eDKM §2、Table 2 的单注意力投影剪裁与额外 backward 通信；VGDiffZero §2–3 同提案与换基座对照；LoGoPrompt Table 4 单改变尺寸的反退；语言外推 Tables 2–5 分开 ID／长度／位置编码；Taken out of context 只核 §3.1 与 §4.1 代理对照和局限，不审危险因果路径；llama.cpp 旧稿的两 patch 仅静态回读，确认 Q6_K 零块分支更新源游标、旧格式转换另有格式门，未跑测试。这不代替独立候选或日级验收。
- Google [TSMixer](https://research.google/blog/tsmixer-an-all-mlp-architecture-for-time-series-forecasting/)日期为 09-06，09-12 另有更新；[精确 3 月 v1](https://arxiv.org/abs/2303.06053v1)已经有交替时间／特征混合，且证据限时序预测，博客不新增可转用的 LLM 对照；不把 IBM 同名论文合并。Anthropic 已实取 Research 与后补 News，按本窗无结果结束所查切片。
- 百川 2 [Git 主线](https://github.com/baichuan-inc/Baichuan2/commits/main/?since=2023-09-05&until=2023-09-07)取十条、无下一页；[初始 d796a65](https://github.com/baichuan-inc/Baichuan2/blob/d796a6504afb76ba047e6181d9397838a70464ee/README.md)为 09-06 13:48:20+08:00，[HF 7B Base](https://huggingface.co/api/models/baichuan-inc/Baichuan2-7B-Base/commits/main)最早返回 `0b435f4023fe4f995eb294968e2792a9988d917d` `2023-09-06T05:26:59.000Z`；只报告具名权重／卡这一事件，不把 repo 时钟当所有权重开始服务，不用后版实验证明当日原始技术报告可读。
- [FusionAI v1 §§4–5](https://arxiv.org/html/2309.01172v1#S4)的消费 GPU 与 H100 对照由 FLOPs、带宽与流水时延估算；未闭合实际公网训练的容错、重启、checkpoint 与尾部。只作范围分流，不把估算倍率或未闭合提案立成候选。[ModelScope-Agent v1](https://arxiv.org/html/2309.00986v1#S4)的实际入口可读，但已知更早项目；仍仅对照是否有独立新增评测协议，不从接入、注册或编排代码推广模型安全、工具授权或自治。

## 具名工具评测与 Qwen 工件

- ModelScope-Agent：[旧提交切片](https://github.com/modelscope/ms-agent/commits/main/?until=2023-08-09T00%3A00%3A00Z)实际三条、无下页，08-07 20:01:06 BJT 的 [b373750e 确版](https://github.com/modelscope/ms-agent/blob/b373750e6d0075f10be151c919a832c3ddc7929e/README.md)已有框架、工具和一般 evaluation 描述；[作者现史](https://github.com/modelscope/ms-agent#news)也标 08-07 初版。窗前 [09-05 README](https://github.com/modelscope/ms-agent/blob/6551e076bea8b2665d88b61b6584490e0070c070/README.md)仍未列显式 Action EM、Argument F1 或该次对照结果。只把 New #146 的 v1 §4/附录 B 的可复查评测差额送审，不从两版 README 的未提及断言全球首次。若找到本窗前已经公开相同指标与对应对照的正文，才重开该项去重。
- 非作者最小复核：v1 §4.1 与附录 B.1/B.2 的键值部分信用、测试分母及训练不配平，§4.2 仅为用户偏好协议；不得把静态同值当实际执行，或给工具授权/安全保证。Ch66 的轨迹证据顺序已明确行为、实况和真正完成分层；本日不写 Books。
- Qwen-VL 的 [当日精确 master 入口](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z)返回九条、无下页，按 BJT 五条；[b553964 的 patch](https://github.com/QwenLM/Qwen-VL/commit/b5539648bcfc88b3adb468f908cb219184a1f6fb.patch)在 17:43:48 增加选项文本输入、评测、数据准备及提交格式转换。它不是仅改 README，也未改变 MMBench 任务构念或模型身份；没有本轮运行结果，不从提交导出或已有结果表授榜单复现。

## 原榜定点续筛与修订

- 2026-12-16 17:07 BJT 实取[同一历史回放](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)，解压 2,621,100 bytes，SHA-256 `6aa387e5d1cf87d518f2a6c95326416bb533eef371910a15e98c15b3853bced4`。实际 New #1–741、Cross #742–861、Replacement #862–1342，栏头均为 Wed, 6 Sep 23；按 arXiv ID 去重 1,342。标题定位词组包含 PTQ/softmax/checkpoint、data processing/tensor、retrieval/RAG/in-context/reasoning、foundation/vision-language/conditioning，再读具名题摘或双版受影响段；不是逐篇筛除三栏。安全题材跳过机制、附件和工件，保留防御评测或安全主张的边界，不作阴性。
- **当批身份。** New #350 [RGB](https://arxiv.org/abs/2309.01431v1)、#456 [Softmax Bias Correction](https://arxiv.org/abs/2309.01729v1)、#487 [ICL 混杂](https://arxiv.org/abs/2309.01809v1)、#588 [Data-Juicer](https://arxiv.org/abs/2309.02033v1)，以及 Cross #826 [QuantEase](https://arxiv.org/abs/2309.01885v1) `primary=stat.ML`，本页只出现一次。RGB、ICL、Data-Juicer、QuantEase 在 09-07 的 DOI 登记曾导致边界疑问；[09-08 的定点核销](../../08/README.md#5-缺口与下一步)不重计该登记事件，不移任何旧项。Data-Juicer [PyPI 0.1.0](https://pypi.org/project/py-data-juicer/0.1.0/)实际 wheel 标 Sep 15，本文只采用 09-06 v1 论文。QuantEase 仅用 v1，含同一表中的 13B 反侧，无需借后续修订支撑。

| Replacement 绝对位次、当批确版 | exact 对照与处置 |
| --- | --- |
| #1017 [ControlNet v2](https://arxiv.org/abs/2302.05543v2)，v2 投稿 09-02 11:39:28Z | 对 [v1](https://arxiv.org/pdf/2302.05543v1) §3–4 的旧结构/定性对照，只采用 [v2 §4.3/表 1–3](https://arxiv.org/pdf/2302.05543v2#page=7) 的草图人评、分割重建、保真与画质分项；重要修订，不把后版引用更正或已知结构当第二次事件。 |
| #1159 [DynaQuant v2](https://arxiv.org/abs/2306.11800v2)，v2 投稿 09-02 04:08:31Z | [v1 §9.2](https://arxiv.org/pdf/2306.11800v1#page=11)已有压缩迁移及同一 Pythia 反侧；非作者复核改用 [v2 §9.1](https://arxiv.org/pdf/2306.11800v2#page=10)表 3 的 QD+ 与图 10b 的次数扫描。重要修订，不重复评分。 |
| #1172 [KNOWNO v2](https://arxiv.org/abs/2307.01928v2)，v2 投稿 09-04 16:06:48Z | [v1](https://arxiv.org/pdf/2307.01928v1) §4–5/Fig.5/T1 已有共形辅助、多步桌面硬件与求助率；[v2](https://arxiv.org/pdf/2307.01928v2)同表任务成功 0.74/0.72、步求助 0.58/0.72 未变，附录加场景、校准人口说明。保同人口校准和求助边界，不重计实验或认证物理安全。 |
| #1194 [Learning Dynamics of Attention Networks v3](https://arxiv.org/abs/2307.13421v3)，v3 投稿 09-04 12:13:14Z | 对 [v2](https://arxiv.org/pdf/2307.13421v2) 与 [v3](https://arxiv.org/pdf/2307.13421v3) 的主结论、结果及 simultaneous-updates 证明：新增从相同归一假设到原 softmax 项的中间推导与稿件整理，未选出变更的定理条件、递推式或证据。窄排除，不代签其他版本。 |
| #1220 [CausalLM v2](https://arxiv.org/abs/2308.06912v2)，v2 投稿 09-03 00:31:07Z | [v1 原收](../../../08/16/README.md)的线性构造与 PaLM 2 表不重计；[v2 D.2–D.5/图 6、表 3–4](https://arxiv.org/pdf/2308.06912v2#page=14)新增 L2 × 层共享、训练例数及 encoder 掩码的 PaLI-X 对照。重要修订。 |
| #1300 [LM-Infinite v2](https://arxiv.org/abs/2308.16137v2)，v2 投稿 09-05 15:09:11Z | 与 [v1](https://arxiv.org/pdf/2308.16137v1) 对核 [v2 §§3–5](https://arxiv.org/pdf/2308.16137v2)：更新 RoPE 符号、说明和引用；Λ 掩码、距离界、T1/T2、Fig.4 与中段提取限制旧稿已具，不记新长度成绩；首版仍归 [09-01](../../01/README.md)。 |
| #1326 [TouchStone v2](https://arxiv.org/abs/2308.16890v2)，v2 投稿 09-04 15:06:15Z | [v1 §4.1 Fig.4–5](https://arxiv.org/pdf/2308.16890v1#page=7)与 [v2 同段及末附录](https://arxiv.org/pdf/2308.16890v2)对核：附录补评测示例和裁判提示，主体人评对照、方法及英文榜未变；增加复核材料，不重计 [09-02](../../02/README.md)的人评增量。 |

- **代表性排除与剩项。** New #127 [Othello 线性表示 v1](https://arxiv.org/abs/2309.00941v1)所拟「相对当前玩家编码，比绝对黑白更可线性读出」及棋盘干预结论已见[作者三月公开正文](https://www.lesswrong.com/s/nhGNHyJHbrofpPbRG/p/nmxzr2zsjNtjaHh7x)，不因期刊式整理重计该命题。New #527 [OpenMP 层级并行](https://arxiv.org/abs/2309.01906v1)摘要重定义通用嵌套机器层级，未给张量算子或训练调度的特异承诺，本次不扩到通用标准；Cross #850 [SeisCLIP](https://arxiv.org/abs/2309.02320v1)限地震观测任务，不采通用图文基础模型类比。题摘有具体系统差额但未完成的 #370 [DAS](https://arxiv.org/abs/2309.01479v1)、#468 [门控 RNN](https://arxiv.org/abs/2309.01775v1)、#495 [LoopTune](https://arxiv.org/abs/2309.01825v1)、#615 [TensorBank](https://arxiv.org/abs/2309.02094v1)留普通续点，不标作外部缺源或已排除。
- 本段是作者侧；非作者只需按实际原榜核新五项身份、三份修订差分和上述代表排除，并保留原未核清单。已检查的三栏切片不是其他学科、机构或整日验收结论。

## 四条具名续点的作者交接

以上标记为普通续点的四条已定点读确版并落入[日报 §3–4](../../07/README.md#3-候选与判断)，不再待作者初审。沿用[原榜 New 栏](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)已重取的 `Wed, 6 Sep 23` 公告，以下位置均为原页绝对位次；提交时刻、后来登记及回放捕获时刻均不替公告。仅核四条 v1，不扩榜或借后版数字，不声称运行复现。

| 原榜与确版 | 最小独立复核位置与采用边界 |
| --- | --- |
| New #370 [DAS v1](https://arxiv.org/pdf/2309.01479v1#page=5) | §§4.1–4.2、Alg. 1 和 §5 表 1–2／图 3；验证奖励更新的是任务级层冗余分数，落地是所选子网及适配器。比较同跳四层的 Global/Fusion 和 ViLT 一层反退，不把采样搜索当在线逐样本路由。 |
| New #468 [Gated RNNs discover attention v1](https://arxiv.org/html/2309.01775v1#S2) | §2、§3 图 2–3、§4 图 4；分别核外积记忆与 query 乘法读出、`d²+d` 朴素构造和 GRU 任务反侧。只核无 softmax 的线性单头及小任务；后来的 v2 未用于本判断。 |
| New #495 [LoopTune v1](https://arxiv.org/pdf/2309.01825v1#page=7) | §§III–IV、§VI-A–D 和 §VIII；区分同 LoopNest 后端的搜索比较、跨后端的 Fig. 11、策略训练与每形状生成。固定 CPU 张量形状，约 1 秒不含策略训练，NumPy/MKL 平均反侧保留；v2/v3 未采用。 |
| New #615 [TensorBank v1](https://arxiv.org/pdf/2309.02094v1#page=2) | §III 的块/索引和 Dataset 接口，§IV 的 8 MB 随机块、线程数及 Fig. 7–10 的客户端终点。客户端链路饱和不独立鉴别 HSI 提速，也不构成 GPU 或端到端训练实测；v2/v3 未采用。 |
