# 2023-06-27 后批独立复核与 RPT 写前检查

复核者：Kuhn（非 06-27 日报作者，前轮首批准入复核者）。范围为[现稿 §3–4](../../27/README.md#3-候选与判断)、[后批版本与排除](DISCOVERY.md#后批版本与来源补查)和 Ch22 的 RPT 内容差额。**发现需修正的家族、方法措辞及基准口径；不签整日 §6，不授写权限或 POST。**

## 范围与日期

用先前独立重取的 [00:20:56Z 旧榜](https://web.archive.org/web/20230626002056id_/https://arxiv.org/list/cs/new)和 [00:35:29Z 新榜](https://web.archive.org/web/20230626003529id_/https://arxiv.org/list/cs/new)重新取主 Abstract 锚：旧榜无这九个 ID，新榜 8 个 New 为 #4/#28/#87/#102/#135/#156/#169/#180，1 个 Replace 为 #257。06-26 公告归属不移动；#257 只核 v2 修订，不用 PDF 提交日替换榜日。IRCoT 的 v1 规模实验从修订增量移除，现稿修正符合[首批回执](FIRST_BATCH_REVIEW.md)。

发现入口是注册类 × 项目主题，三个段落的停止位 180/225/360 与原榜相符；不把宽榜计为全量初筛或逐篇深读。本轮仅查九项、下列具名排除与两张 Meta 卡；不复验其它机构覆盖。安全排除项仍只看标题。

## 九项证据与需改处

| 位置 | 回读结果 |
| --- | --- |
| #4 [NoRefER](https://arxiv.org/pdf/2306.13114v1) | **收窄并去重。** 原页的 arXiv 重叠通知指向 [2306.12577v1](https://arxiv.org/pdf/2306.12577v1)，实在 06-23 旧榜 New #34 且 [06-24 日报已审](../../24/README.md#norefer)。同作者、同 Whisper 压缩代理/Siamese 自监督路径，Table 1 所列自监督排序及分数相关系数与旧稿对应行相同；不能给共同机制再计一次独立首发评分。此次可留的实质增量仅为 Table 2 在固定多引擎候选池里实际挑选转写（英语 7.68%→6.75%，4.89% 为同池事后 oracle）。作者需按同族的新增选用证据处理，不移原日期。训练排序由压缩等级代理、用两份候选间 WER 加权，不依赖人工参考转写；测试 WER/事后 oracle 才依赖参考。 |
| #28 [DiMSam](https://arxiv.org/pdf/2306.13196v1) | **有限通过，修措辞。** Tables I/IV 的角度与模拟条件吻合。§VI-C 补全运动用随机 BiRRT，§VI-D 是 PDDLStream 搜索/采样；将「确定性规划」改为「后续规划及约束/碰撞检查」，不要把规划器说成确定性，也不由仿真检查批准执行。只作报告。 |
| #87 [Grouped Recall](https://arxiv.org/pdf/2306.13357v1) | §3/Eq.6 先在类数相同的组内重算 Recall 再取组均值；跨组方差供 §3.2 的估计，不是指标本身。Table 2 的 8.9 对 3.6 是同 dropout 下两个度量的 train–test 差，不是模型收益；分组独立性不能由等类数推出。增量与仅报告处置成立；正文宜明写组均值。 |
| #102 [Neural Algorithmic Reasoning](https://arxiv.org/pdf/2306.13411v1) | §3–4、Table 1 核无 hint 改版与其加对比目标的 90.67±8.22 对 98.74±1.12；多个排序行共享数字，不能当多份独立效果。任务已给输入规模和传播步数；该增量不外推语言推理或所有任务胜。仅报告成立。 |
| #135 [KSAT](https://arxiv.org/pdf/2306.13501v1) | §3/Table 1 QNLI 的 84.17→92.3 为 XLNet 基线对 Deep-Infusion，非只开 attention bias；Shallow/Semi-Deep 也分别改变输入及注入层。可作表示/内部读口的有限对照，不读取为知识真值或新检索接口。仅报告成立。 |
| #156 [Few-Shot Policy Imitation](https://arxiv.org/pdf/2306.13554v1) | §3、§4.4 核一条 support 轨迹的 HalfCheetah 0.12/0.01 及 10-shot 0.030/0.028；是留出轨迹模仿损失，不是回报或真实过程。预训练环境和额外训练/适配计费。仅报告成立。 |
| #169 [Margin Maximization in Attention](https://arxiv.org/pdf/2306.13596v1) | Theorem 3 是固定读头和局部最优 token 条件下的受限方向收敛：足够大且在指定锥内的初始化与步长，范数趋于无穷。Fig.1(b) 局部图不识别真实 head 功能。仅报告成立。 |
| #180 [ProRes](https://arxiv.org/pdf/2306.13653v1) | §3/Table 5 核预训练提示 detached vs learnable 的 LoL PSNR 22.73/22.47；不与随机初始化行混作同一因素。额外视觉提示分离的是任务条件与恢复器，非认证任意退化或自然语言泛化。仅报告成立。 |
| #257 [SpeedLimit v1](https://arxiv.org/pdf/2209.12127v1) → [v2](https://arxiv.org/pdf/2209.12127v2) | v1 §3/§4.2 已有 INT8-aware 搜索/共享模型和 MNLI；v2 §4 Fig.5 新增多任务及两个 STS-B 工作点例外，支持重要修订、不重评分。五个 128-token 单句均值的原文明指 §4/Fig.4 CPU 校时，勿无条件移作 Fig.5 整条前沿的 workload 或生产延迟。保留准确率—实测目标及 STS-B 反侧，仅报告成立。 |

## 具名排除

- #318 [AutoPrompt v1](https://arxiv.org/pdf/2304.03609v1)/[v2](https://arxiv.org/pdf/2304.03609v2) 核 Table 1 同 MNLI-Matched 100-shot 63.1/42.3/72.1/74.1 与既有对照，未见该稿带来实质新试验。#352 [SIDDM v1](https://arxiv.org/pdf/2306.12511v1)/[v2](https://arxiv.org/pdf/2306.12511v2) 沿用本人先前双版检查，机制及目标不变。#54 [联邦数据 shuffle](https://arxiv.org/abs/2306.13263v1)的客户端目标与单训练作业数据并行不是同一约束，不以术语移入。
- #347 [INT4 v1](https://arxiv.org/pdf/2306.11987v1)/[v2](https://arxiv.org/pdf/2306.11987v2)保持原机制及结果。独取 [GH Archive](https://data.gharchive.org/2023-06-22-19.json.gz) 验 `29946620104` 为公开 PushEvent，库 ID `657298301`、`refs/heads/main`、`a3244e235c0ffdba2bd18f25491316096217ed2f`、06-22 19:56:39Z。能排除把 06-26 的 v2 链接当仓首次公开，不证明当时完全可运行或完整复现。
- 独取 [Meta 06-23 旧回放](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)解析实际卡：HDD 的 epoch 为 `1687849200`（06-27 07:00Z），检索论文为 `1688022000`（06-29 07:00Z），两卡可见日期为 06-27/06-29。HDD 为磁盘故障预测，检索卡日期亦非 06-26 首公开证明；同名[早稿](https://arxiv.org/abs/2203.11027v1)另有公开记录。该排除只限前档这两张卡，不关闭当窗 Meta 整体目录缺口。

## RPT 与 Ch22

[Ch22 现有读出论证](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)的 MemoryAthena 段已有以未来 token likelihood 的增量训练 router；FoT 段已有把固定采样的外文档干扰混入训练，并提醒干扰过多会让读者忽略历史。两段均不能替代这个更窄的决定：把训练期可取得的参考模型排序邻居与**当前检索器自己预测**的邻居逐步换入同一文档的 CCA 读者，让训练所见逐渐接近部署所见。找到实际差额，只建议在 FoT 段后补这一条，不重述检索器语义标签、历史索引或一般抗干扰。

[RPT 精确 v1](https://arxiv.org/pdf/2306.13421v1) 的日程在 §3.4（非现稿所写 §4）；所谓 gold 是参考 LM 按后继块预测效用筛出的代理，不是人工真值，也不在推理时用未来块。§5.3/Table 4 同一 RPT-Sem 的 Books3 PPL 为混合 13.91、始终只用代理邻居 14.66、始终只用预测邻居 14.40；无门控 18.68 是另一去项，不与邻居日程的收益合并。保参考打标、搜索/融合与训练费用，结论仅限所测 PPL，不授通用日程、QA、端到端时延或 SLO。**通过采纳范围检查；尚未看到作者拟写的逐字段落，不签实际文本 PRE，不启动共享写入。**

## 修订读回与实际文本 PRE

复核者：Kuhn，非日报及拟写段落作者。实际读回[当前 §§3–4](../../27/README.md#3-候选与判断)：#4 已按同族新选用证据处理，不再评分，训练代理和离线参考拆开；#28 已写 BiRRT 的随机采样；#87 已拆组均值和跨组方差；#257 已把五个 128-token 单句的校时范围限定在 Fig.4，不移作 Fig.5。四项复核发现已解决；其余五项沿用上面的有限通过，不授外推。

**逐字段落 PRE：通过。** 实际读回 [RPT_PRE_DRAFT.md](RPT_PRE_DRAFT.md) 的唯一引用段（开头「读取层遇到的历史候选还可能随训练和部署而变」）及 [Ch22](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) 的完整直接前后段。v1 §3.1–3.4 是 CCA 读者在训练中从参考 LM 正邻居渐换到本检索器预测邻居；未来真实后继块只进入训练时代理评分。§5.3/Table 4 确实分别比较始终参考邻居、始终预测邻居及混合日程；拟稿没有将门控去项的差额并入日程，也未推出正确证据回查、外部文档、延迟或 SLO。位置只限 `MODEL-LONG-CONTEXT` 的 FoT 段后、Speech-LLM 跨层残留段前；两侧分别拥有外文档干扰与既读状态残留，均不改。

当前核到拟稿尚未写入。主协调可在上述位置落实原段，保存后请非写作者读回实际新增段和直接两侧作 POST。日报正文尚应把混合日程引文的 §4 更正为 §3.4，并仅在写入和 POST 后同步 §3–5 的状态与来源收口；本回执不签全日 §6。

## RPT 实际写后复核

复核者：Kuhn，非写入者。**POST：通过。** 实际读回 [Ch22](../../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用) 的新增正文（本次第 201 行，`SF-2023-ARXIV-2306-13421` 仅一处）及直接相邻段落。正文逐字匹配批准稿，只有来源标记附在段末。前段仍解释 FoT 的跨文档训练干扰与局部读取，新增段只解释同文档的训练/部署候选错配，后段仍解释早层读过的状态怎样跨层残留；三者没有混作同一机制。代理标签只供训练、Books3 只支持受测困惑度对照、费用与回退边界均在实际新增段中。没有改书或重开 PRE；本轮窄位置可释放，日报同步与 §6 整日验收由主协调处理。

## 补集与首批证据读回

- 独立重取同一 [DataCite 单页查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-25T16%3A00%3A00.000Z+TO+2023-06-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1)，字段投影为 subjects/registered/state。实收 562 个唯一 DOI，按 12 个来源清单分类和 `subjectScheme=arXiv` 取 157 个 ID，与作者留存响应的 ID 集合一致。与 06-26 新榜的 360 个唯一主 Abstract ID 做差为 0。此结果只验该过滤条件的登记补集，不证明其它分类、延迟登记或重要修订没有漏项。
- **是，首批五项的必要证据及 Books 边界充分。** MME 的配对诊断、BYOD 的受限变换诊断均仅报告；GKD 与 IRCoT 修订分别由 Ch33 的学生轨迹/教师监督分工、Ch76 的多跳绑定和原文支持承载；RPT 仅上述实际写入并已通过 POST 的窄增量。GKD 若细写数据量对照，应注明 Fig.4 是 T5-small，Fig.1 才跨三个学生规模；不影响主判断。不据此签全日 §6。

## 日级来源收口抽检

复核者：Kuhn（Codex，非日报作者）。用北京时间 2023-06-26 完整日，即 UTC `[2023-06-25T16:00:00Z, 2023-06-26T16:00:00Z)`，对照[日报 §2](../../27/README.md#2-来源覆盖)和[作者的查询与停止边界](DISCOVERY.md#机构当窗检查)。

- [OpenAI News RSS](https://openai.com/news/rss.xml)独立重取 XML，以 `pubDate` 转 `Asia/Shanghai`：1,487 条，日期范围 2015-12-11 至 2026-12-21，本窗为零，邻项 Function calling 为 06-13、Introducing OpenAI London 为 06-28。同窗 Research 精确地址的 CDX 空，不是同期 Research 覆盖或无发布结论。RSS 切片已核，目录缺口单独保留。
- 机构旧档：独立重取 [Anthropic 06-18 Research](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)，最新可见卡为 05-24；重解析留存的[旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)，实际有 06-13/06-29 日期卡，不能外推到 Research。[Google 六月 Blog](https://research.google/blog/2023/06/)实有 06-23/06-27 夹界；[后者正文](https://research.google/blog/unifying-image-caption-and-image-classification-datasets-with-prefix-conditioning/)实际指向已存在的 [2206.01125](https://arxiv.org/abs/2206.01125)，不是当窗首稿。DeepMind 06-28 旧目录静态 25 卡均为 05-29 或更早，不能代表全目录。重取 Meta 的 Newsroom 同窗响应为空及 [FAIR 06-23 前档](https://web.archive.org/web/20230623035757id_/https://research.facebook.com/publications/)；抽核两个易混卡，机器日期分别为 06-27 07:00Z、06-29 07:00Z。早期捕获中出现未来卡恰说明该页不可替代 06-26 日切片；不按显示提示时区或回放时刻移动日期。
- 末组：重解析 7 份默认分支 UTC 切片，按 Qwen、DeepSeek、Moonshot、ChatGLM-6B、ChatGLM2-6B、ERNIE、MiniMax 顺序为 0/0/0/0/17/0/0；抽读 [GLM2 确版 patch](https://github.com/zai-org/ChatGLM2-6B/commit/08ffab941faab32c6f347bf5265daa1b5dc5162e.patch)，是既有层放置代码迁移和调用，不是 TP 或模型版发布。[Qwen 日期表](https://qwenlm.github.io/blog/qwen/)仅把 7B 的开放定在 08-03，不否定更早通义事件。[Seed 旧年筛](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)独立重取为 12 元数据、11 个实际 ID、`has_more=false` 且下一页为空；现代官方年筛的两页合计 11 个相同 ID，不能恢复第 12 项。百度[演讲全文](https://cloud.baidu.com/news/news_a0af97bc-e5c3-4503-907e-a73b3e26a4eb)只证 06-26 提及 3.5；[官方回顾](https://cloud.baidu.com/news/news_747c5551-1df7-40d8-be08-8d7910df2531)指向五月升级，未找到演讲新增的可复查条件或机制。[MiniMax 披露 PDF 第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)只给 Talkie 的六月产品发布，不给日期或技术正文；[MiMo 披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)只支持该模型线不适用。CDX 定点空响应和现存默认分支无条目均不视为全站同期无发布；暂停源未访问，未使用 Catchup。

**来源层裁决：支持按现有隔离边界收口。** 独立抽检没有找到可补入本窗的技术原件，也没有把机构旧档缺口转为覆盖通过。仅在取得对应日期、可归属的官方或作者原件时重开该项；Seed 还可由补出的第 12 个实体触发，暂停源等待用户授权。未重扫全站、全历史分支或 360 篇全文，不移动候选日期。

**实际结构读回：** 路径、V3 标题及单日窗口匹配；§2 有 14 行不同注册源，§3 与 §4 各 14 个候选，按主链接逐项比对版本及顺序一致且日期均为 06-26；RPT 是唯一实际 Books 整合，以上 POST 已通过。V3 校验器通过。当前作者停点还须消除两处歧义：日报 §5 仍把本抽检列为可执行；Discovery 的宽榜筛选与 MME 分支旧交接还写「待」，应指向实际后批终点和首批 MME 处置，不要求重跑或移动归属。日级结论以最终日报 §6 为准。
