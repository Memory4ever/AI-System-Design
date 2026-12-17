# 2023-09-08 Daily：发现与续做

北京时间来源日 2023-09-07；UTC `[2023-09-06T16:00:00Z, 2023-09-07T16:00:00Z)`。首读 2026-12-16T10:26:12+08:00，具名复核 2026-12-16T16:07:11+08:00。只处理本日工作，不用 Catchup，不访问暂停来源。

## 日期与实际入口

- [适用的同期 arXiv 日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)。如使用首发组合依据，只对具名 v1 核投稿、日历和对应 DOI 的 `findable/arxiv.content` 登记。正文原公告优先；不将登记时刻改称实际公开时刻。
- [本窗 DataCite 登记入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-06T16:00:00Z%20TO%202023-09-07T15:59:59Z%5D&page%5Bsize%5D=10)。已执行的宽检索只是标题/主题查漏；非题摘证据，不枚举无关领域或拟造候选数。
- 常规公告 Wed Sep 6 20:00 EDT → 北京 09-07 08:00。常规日历只能给下界；取 DOI 的 `arxiv.content` + `findable` 登记为上界，不以查询批数量作覆盖。现有 [09-06 原页](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)和[09-08 原页](https://web.archive.org/web/20230908125216id_/https://arxiv.org/list/cs/new)只能作为邻批，不能替代目标批。
- [QuantEase 2309.01885](https://arxiv.org/abs/2309.01885v1) 09-05 01:39:09Z 投稿、09-07 14:52:16Z 登记；[Data-Juicer 2309.02033](https://arxiv.org/abs/2309.02033v1) 09-05 08:22:07Z / 09-07 14:58:16Z；[RGB 2309.01431](https://arxiv.org/abs/2309.01431v1) 09-04 08:28:44Z / 09-07 14:33:49Z；新论文都可能在劳动节合并批北京 09-06 公告，不能据 09-07 的登记直接收入。优先定点查它们在 09-06/09-07 原 CS、主类存档或作者原告；不用分组合并规则裁掉前日。早界同理跨日的 [2309.01809](https://arxiv.org/abs/2309.01809v1)检验 ICL 与涌现混杂，也仅作日期待核。
- 题名范围外样本 [2309.02455](https://arxiv.org/abs/2309.02455) 是遥感图像生成任务，不把领域测点写成通用扩散设计。`2309.01446` 为上批 09-06 CS New #356，定点核 ID 和栏标题即排出本窗，未读操作。

## 首批确版日期线索

| 材料 | v1 投稿 / 登记（UTC） | 精确 DOI |
| --- | --- | --- |
| [Norm Tweaking](https://arxiv.org/abs/2309.02784v1) | 09-06 06:51:15Z / 09-07 01:20:16Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.02784) |

## 停止范围

- Persimmon： [Adept 原发布](https://www.adept.ai/blog/persimmon-8b/)标 September 7, 2023 并链代码与权重，[仓原入口](https://github.com/persimmon-ai-labs/adept-inference)列 OCI base/chat 两种档。精确 CDX 09-06～09-09 取到的首份博客为 `20230907173828Z`、仓主页为 `20230907190411Z`（两者在北京 09-08）；可读仓回放包含 base/chat 文件名，但回放不证窗内匿名下载。当前 base 对象 HEAD 为 404，HTTP 状态也不是历史可见性；仓 API 本轮 403，仍未取得当期直接分发时钟。官方文章日标本身保留，不借它迁移权重事件、不借镜像时间重定文章。未下载权重。

分支修正（本日单独实查 UTC `[2023-09-06T16:00:00Z,2023-09-07T16:00:00Z)`）：[Moonshot 默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-06T16%3A00%3A00Z&until=2023-09-07T16%3A00%3A00Z) `currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`；[ERNIE 默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-06T16%3A00%3A00Z&until=2023-09-07T16%3A00%3A00Z) `currentOid=c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`。二者过滤字段与本窗一致，`commitGroups=[]`、`filters.pagination.hasNextPage=false`。撤回之前把无效 `main` 路由的空结果当分支凭据；实际结果只界定项目，机构覆盖限制不变。

机构替代入口、源限制和候选提案见[日报 §2–4](../../08/README.md#2-来源覆盖)。以本窗实际原件为依据；没有找到的当期目录不等于零命中。优先恢复目标批原始 New/Cross/Replacement 或同期邮件，再检查已有具名日期碰撞；可用的分页/主题补查不列作终态。
## 定点收口

- 对四个既有日期冲突，只在已知[上批 CS 原榜](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)查精确 ID，没有扩扫：解压实件三栏标题 `Wed, 6 Sep 23`；RGB `2309.01431` New #350，ICL 混杂 `2309.01809` New #487，Data-Juicer `2309.02033` New #588，QuantEase `2309.01885` Cross #826（来自 stat.ML）。这证实已有较早 arXiv 公榜可见事件，不赋 QuantEase Cross 为全球首发；09-07 DOI 登记不是新修订，四条在本窗不再等日期。不改其他报告。
- Persimmon [作者博客](https://www.adept.ai/blog/persimmon-8b/) Model Details 的日期级公告足以供所述设计判断；不替代原权重分发。写前差额是绑权重段只写同一逻辑参数，缺以两份独立参数换慢链路共享归约的互补分支。主线程已在 `TRAIN-PIPELINE-PARALLEL` [Ch38 Tied Weights](../../../../../books/part-04-training-system/38-pipeline-parallel.md#tied-weights-与跨-stage-依赖)落盘唯一 `SF-2023-ADEPT-PERSIMMON-8B`，位于原绑权重段与其他跨 stage 依赖之间。复用 Hegel 非书稿作者的实际 POST：通过；并行布局决定常规 TP/DP，不省词表投影，也没有搬用博文未经同条件对照的推理等价宣称。这是书稿局部回执，不代替整日报复核。
- 最小交叉复核：上批四行号与栏目身份；Norm Tweaking v1 Tables 3/6/8–9 的加工成本、过校准与校准来源反侧；Persimmon 文章的拆绑行与 Ch38 现有位置。Metal 仅回读旧固定 patch 的 shader 分工和两个邻接工件，不将静态回读算运行测试。原发现查询不重跑。

## HF 窄补与登记分页

- [HF 09-07](https://huggingface.co/papers?date=2023-09-07)实读 8 条至 Previous/Next。全部取题名及 arXiv 确版；HF 推荐及外部元数据不直接定北京公开日。2023-09-07 UTC 零点公告下界结合 arXiv.findable 登记上界，PhysObjects [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.02561) `01:15:02Z`、CM3Leon [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.02591) `01:15:44Z`、ResFields [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.03160) `01:29:02Z`、Bayes' Rays [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.03185) `01:29:36Z`、Matcha-TTS [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.03199) `01:29:56Z`；前两篇提交已过 09-05 18:00Z 截点，后三篇在 09-06 18:00Z 之前且超过 09-05 截点。CM3Leon 的 arXiv 事件不改日，但其工作点不是新证据，见下方否决记录。
- [MathGLM PDF v1](https://arxiv.org/abs/2309.03241v1) 虽 09-06 06:18:16Z 提交，却是 [Fri 8 Sep 原榜 New #29](https://web.archive.org/web/20230908125216id_/https://arxiv.org/list/cs/new#item29)；DOI 登记为 09-08 01:12:23Z，排本窗，不跨写另一日报。[MyoDex](https://proceedings.mlr.press/v202/caggiano23a.html) 已于 07-23～29 ICML 正式公开；仅是 09-07 再登记，未发现新的跨场景设计证据。SLiMe 详见具名恢复。本轮不把 HF 补检当官方三栏。
- [DataCite 登记半开区间](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-09-06T16%3A00%3A00Z%20TO%202023-09-07T16%3A00%3A00Z%7D&page%5Bsize%5D=1000&sort=registered) 两页 `1000+981=1981` 唯一 DOI，到第二页无 next。在两页合并结果只筛 cs.DC/OS/PF/MA 标记的 40 个题名，相关条目做具名核验，不把登记主体转为全宽审阅。Saturn 01226、Gradient Domain Diffusion 01875、系统调用检测 02206 的[前批原榜](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)分别为 New #253/#517/#659；不改日期、不从安全线索提取操作信息。[02521 v1](https://arxiv.org/pdf/2309.02521v1)当窗登记 `01:14:07Z`；§VII 是 DenseNet121 猫狗分类改末层后训练的 CPU/GPU profiler 对照，不提出新的模型执行路径，也不支持泛化到服务负载，排除。02820 当窗登记 `01:21:06Z`，主线程只核防御价值与范围，本轮不读攻击正文。

## 三条具名恢复与判断

从 [cs.DC recent 回放](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent)的 `Thu, 7 Sep 2023` 标题下读到九行（`item7` 至 `item15`）；本轮只定点裁决 #7、#12，并从 HF 复核 SLiMe，未按逐行队列补其他题名。recent 是公榜日期的局部切片，不显示完整 New/Cross/Replacement；#7/#12 是本回放页的 item 锚点，不是总榜排名。其余主题的 [cs.CL](https://web.archive.org/web/20230908125349id_/https://arxiv.org/list/cs.CL/recent)、[cs.LG](https://web.archive.org/web/20230908130637id_/https://arxiv.org/list/cs.LG/recent)、[cs.CV](https://web.archive.org/web/20230908125649id_/https://arxiv.org/list/cs.CV/recent)、[cs.AI](https://web.archive.org/web/20230908125314id_/https://arxiv.org/list/cs.AI/recent) 首屏只显示次批 09-08 前 25 项；相应 `pastweek` 目标偏移 32/107/93/68 的近时点查询未返回同期捕获。不能由此判目标日空榜；后续只对约定主题和具名重要修订恢复原榜、同期邮件或版本原件。

| 材料与发现路径 | 分类；精确 v1 投稿及根 DOI 登记 UTC | 日期及处置 |
| --- | --- | --- |
| [UMS 2309.03168v1](https://arxiv.org/abs/2309.03168v1)，[cs.DC #7](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent#item7) | cs.DC 主类／cs.NI；09-06 17:09:21Z， [DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.03168) 09-07 01:29:13Z | 直接日栏 + 同窗组合均支持 09-07；GLOBECOM 正式版不替换本窗 v1。入选：跨控制边界的迁移分支和视觉推理负载实测，含多进程反例，限报告。 |
| [Grove 2309.03046v1](https://arxiv.org/pdf/2309.03046v1)，[cs.DC #12](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent#item12) | cs.LO 主类／cs.DC；09-06 14:41:35Z，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.03046) 09-07 01:26:22Z | 直接日栏 + 同窗组合均支持 09-07；v2 与 [10 月 SOSP 版](https://dspace.mit.edu/entities/publication/7ff70aa5-6a97-412c-b87c-cd6eb3068814)不替换本窗原件。范围排除，不评分。 |
| [SLiMe 2309.03179v1](https://arxiv.org/abs/2309.03179v1)，[HF 日期页](https://huggingface.co/papers?date=2023-09-07) | cs.CV 主类／cs.LG；09-06 17:39:05Z，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.03179) 09-07 01:29:28Z | 此次未取得目标公榜定位，按同窗组合限 arXiv 09-07；不以 HF 标日或后续 ICLR 版定日。入选：标注模板驱动冻结扩散表示的定粒度任务读出，限报告。 |

三条 DOI 回包均为 `arxiv.content / findable`。三个 v1 提交均在 09-05 18:00Z 截点之后、09-06 18:00Z 截点之前，按同期规则最早公告是 09-07 00:00Z；对应登记上界均在 09-07 北京日内。不把时刻改称精确公告钟；定点未见更早公开正文，亦未用后续版覆盖确版。按三个精确身份去重，不扩到其他日。

- UMS：[v1 §§III–IV](https://arxiv.org/pdf/2309.03168v1)含编排器、服务进程、嵌套容器三种控制边界；原 Decision Maker 仅占位。Fig. 4 的单进程 memhog、Fig. 5 的 YOLOv3-tiny 心跳停顿、Fig. 6 的 1～8 进程敏感性，以及 Table I 的异构编排器静态体量对照不能互换。确认 “能迁”不等恢复全部推理状态；[Ch56 抢占先定义状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)原有 SpotServe 段核的是已提交解码迭代、权重与请求 KV 的可恢复性。UMS 只能作附条件的进程证据，不以心跳、128 MiB 分组或迁完进程代替生成延迟、正确性或模型状态契约。
- Grove：[v1 §§2–4、Fig. 1](https://arxiv.org/pdf/2309.03046v1)是基于时间约束的不变量和可组合规范，证明 Go RPC、复制重配置、崩溃恢复及受租约约束的只读路径；§1 明说只证明安全性质，不证明活性，实验是通用 KV 服务与 Redis 比较。未读作安全操作，未发现针对推理状态、token 提交、Agent 已执行副作用或 AI 运行时的验证。与部署状态可能类比不足以进主线；不是因题名写着 Extended Version 或 10 月正式出版而排除。若本窗确版存在直接验证上述 AI 状态约束的证据，才重开此条。
- SLiMe：[v1 §§4.1–4.2、5.1–5.4、6–7](https://arxiv.org/pdf/2309.03179v1)的原件为 21 页，不引用 2024 版数字。对照分别是单样本 SegGPT 和 10 样本 ReGAN；保留马头／腿、车类部分部件和极小目标反例，不能把定粒度掩码推广为开放类别或实时方法。§6 的 150 epochs 属模板适配而非每张测试图重新优化。[Ch23 表示生产者与读出](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)与既有冻结层选取／读出容量论证提供承接边界；该有限数据集的掩码读出不构成新的通用表示契约。

## CM3Leon 原候选去重

原候选 `SF-2023-ARXIV-2309-02591`、[arXiv v1 §3.2](https://arxiv.org/html/2309.02591v1#S3.SS2)、2023-09-07 arXiv 事件均保留，不迁日期或改写其他报告。此前暂采的增量是 7B 模型 0／1／2 检索对照；仅对照 07-14 博文的 4.88 漏读了同日正文。[Meta 07-14 正式论文页](https://ai.meta.com/research/publications/scaling-autoregressive-multi-modal-models-pretraining-and-instruction-tuning/)的 “Download the Paper” 实取 19 页 PDF（文件尾名 `358725877_789390529544546_1176484804732743296_n.pdf`）；其 PDF 第 6 页 Table 1 已逐行包含相同的 7B、340M、0／1／2 检索和 FID-30K 10.82／5.78／4.88，表注同样说明每提示八个样本、CLIP 选优。以正式发布页与正文判断，不用 PDF 元数据单独定日。该主张并非 09-07 增量，撤销原分数与采用，不把旧表注时延误称本对照或申请 Books；只保留排除证据。

## Google 官方月档与历史目录边界

主线程定点实查 [Google Research 9 月官方月档](https://research.google/blog/2023/09/)：09-07 仅 CFD，属暂缓范围；[DeepMind Publications p9](https://deepmind.google/research/publications/page/9/)当窗无条。另以 `matchType=exact`、`from=20230906`、`to=20230909`、`filter=statuscode:200` 查 [CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20230906&to=20230909&filter=statuscode%3A200&output=json)：`research.google/pubs/`、`research.google/publications/`、`deepmind.google/research/publications/`、`www.deepmind.com/research/publications` 四个精确入口均返回 `[]`。只证明这些入口未恢复同期 200 捕获，不证明机构没有发布，也不把博客当论文目录。只在找到同窗历史官方目录、出版社原始记录或具名作者正文时重开。实查／初判是主线程提供，待非作者复核。

## Roulette 防御证据交接

[v1 元数据](https://arxiv.org/abs/2309.02820v1)的主类为 cs.LG，提交 09-06 08:08:12Z；[cs.DC recent #13](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent#item13)直接落在 `Thu, 7 Sep 2023` 标题下；[根 DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.02820)登记 `2023-09-07T01:21:06Z`、`arxiv.content / findable`。候选仅一次计数，登记及榜位限 BJT 09-07 arXiv 事件。

主线程作窄准入；Leibniz 独立确认 v1 §1.2、§5.2/Table II 的防御口径：前段本地适配、共享远端冻结，保护目标含真实标签；采用作者同一 CIFAR10 设置的服务任务准确率及 100 张重建相似性，不从代理测量承诺完整安全机制、全路径差分隐私或真实部署保护。不采用攻击流程或复现材料。

## 目标分类与具名续查

- 实取目标窗的 DataCite [cs.CL](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-09-06T16%3A00%3A00Z%20TO%202023-09-07T15%3A59%3A59Z%5D%20AND%20subjects.subject%3A%22cs.CL%22&page%5Bsize%5D=1000)、cs.CV、cs.LG、cs.DC（替换同 URL 的精确 subject 值），每类一页，89/220/291/29；交叠不能相加。标题补查的四组匹配数是 32/17/33/1，随即用前邻原 CS 组和同批 cs.DC 定点去重，并对相关或含糊者读完整题摘。DeltaLoRA、PromptTTS2、LoopTune、Planning Search、幻觉综述均先见 09-06 原榜，09-07 登记不重作首发。CS 三栏仍仅找到邻日；不把四个分类的登记发现集当替代。
- [CS.DC 同窗原组](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent)正文 `Thu, 7 Sep 2023` 覆盖 #7–15，#10 是 Microsoft 365 缺测插补，#15 是 EMO 的影像追踪，皆已取得确版及反侧。前者在 08-03 已投稿，故**用日榜直接定 arXiv 公布**，不主张日程给 09-07 下界。#8 SymED 只将边侧分段和接收侧符号压缩拆开，未给模型 tokenizer 或推理状态的对照；#9 是通用 peer sampling，Grove 是通用一致性证明。另有 #7 UMS、#13 Roulette 已在早批。
- 其余五条新审 v1（均过上批 09-05 18:00Z 截止、未越 09-06 18:00Z 截止；名义早界 09-07 00:00Z）：[HERON](https://arxiv.org/abs/2309.02632v1) 于 09-06 00:44:29Z 提交，[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.02632)登记次日 01:16:42Z；[Self-Familiarity](https://arxiv.org/abs/2309.02654v1) 01:57:36Z／[01:17:14Z](https://api.datacite.org/dois/10.48550/arXiv.2309.02654)；[Phrase Grounding](https://arxiv.org/abs/2309.02691v1) 03:54:57Z／[01:18:05Z](https://api.datacite.org/dois/10.48550/arXiv.2309.02691)；[AdapT](https://arxiv.org/abs/2309.02772v1) 06:27:33Z／[01:19:57Z](https://api.datacite.org/dois/10.48550/arXiv.2309.02772)；[DiffSegmenter](https://arxiv.org/abs/2309.02773v1) 06:31:08Z／[01:19:58Z](https://api.datacite.org/dois/10.48550/arXiv.2309.02773)。均按 `arxiv.content/findable` 同 DOI 的上界，而不是修订后的题名或第三方日期。七项确版与 Books 处置见日报 §4，非作者还需独立核文字。

## 定点尾项

- [02869 v1](https://arxiv.org/abs/2309.02869v1) 09-06 09:47:36Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.02869) 09-07 01:22:15Z（有条件的状态—动作惩罚）；[02706 v1](https://arxiv.org/abs/2309.02706v1) 09-06 04:38:16Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.02706) 09-07 01:18:25Z（六个韩语评估切片）；[03175 v1](https://arxiv.org/abs/2309.03175v1) 09-06 17:24:06Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.03175) 09-07 01:29:22Z（翻译参照和歧义）；[02617 v1](https://arxiv.org/abs/2309.02617v1) 09-05 23:33:39Z／[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.02617) 09-07 01:16:22Z（Visual Transformer 真实边缘设备反侧）。均在 09-05 到 09-06 两个收稿截止之间，名义公开下界为 09-07 00:00Z，登记均 `findable` 而非精确首发钟。只采用 §4 的确版受限实证；未以 02706 后续 v2 或其本窗内的提交时钟替代 v1。
- [03177 v1](https://arxiv.org/pdf/2309.03177v1) §III–IV 优化已知渲染场景里的对象位置，第二模态是模拟 LiDAR；没有开放世界的预测状态、控制或真实跨传感器验收，按范围不入。[02556 v1](https://arxiv.org/abs/2309.02556v1) 是加密图像上的 ViT 域适配；§IV 的 CIFAR-10/100 分类恢复限定给定图像变换，不证一般训练路径收益或隐私保证。两条均不因定日元数据而抬为候选。有关主动安全研究不获取或复述攻击方法；只使用已独立核过的防御性证据，不能作为技术复现或认证凭据。
