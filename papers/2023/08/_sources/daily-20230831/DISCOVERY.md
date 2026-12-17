# 2023-08-31 Daily 来源记录

- 报告：[Daily Research — 2023-08-31](../../31/README.md)
- 来源窗：北京时间 2023-08-30 的完整自然日；UTC `2023-08-29T16:00:00Z`（含）至 `2023-08-30T16:00:00Z`（不含）。主检查阶段 2026-12-16 11:27 北京时间；未用 Catchup 或暂停来源，无 Books 写入。

## 新增候选的窗前去重与制品增量

- [TTS arXiv v1](https://arxiv.org/html/2308.14909v1)的公告日仍为北京 08-30。[ISCA 会议确版](https://www.isca-archive.org/interspeech_2023/yoon23_interspeech.pdf)已包含 StyleSpeech decoder 的软掩码训练、冻结阈值和硬掩码再训练，及 MOS 3.76/3.65、CER 3.73/3.96 的同组对照。移出本轮新增名单，不重新将旧方法记为本窗贡献，也不称训练掩码可直接转成稀疏执行加速。
- [Learned Human-Attention Feature Maps v1](https://arxiv.org/html/2308.15327v1)的 arXiv 公告日仍为北京 08-30。[RAP4Robots 官方 05-29 日程](https://sites.google.com/view/rap4robots)链接同名[会议稿](https://drive.google.com/file/d/1vSq1PLrVwEk-1Cpfr3J6dy2G1mv9B8df/view)，Avicenna 对读确认已有 Mosaic 交叉和录制注视用于模仿的结果。拟采用差额早于本窗，移出本轮新增名单；分类检测与闭环动作仍不得合并。
- [gguf 0.3.0 平台元数据](https://pypi.org/pypi/gguf/0.3.0/json)精确时间分别为 wheel `2023-08-30T09:57:30.432810Z`、sdist `2023-08-30T09:57:34.455444Z`。固定 sdist 比较支持 writer v1→v2、头部计数 32→64 位和 `SpecialVocab`。归入本日既有 llama.cpp 家族的确版制品，不当运行时回归测试或 08-28 格式事件重发。

### ScienceCast 三条具名线索

三条均读 v1 与同 DOI 原字段：ParaGuide 提交 `08-29 17:36:02Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.15459) `08-30 01:33:37Z`；SpikeBERT 提交 `08-29 08:41:16Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.15122) `08-30 01:25:46Z`；Multi-party Goal Tracking 提交 `08-29 11:40:03Z`、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.15231) `08-30 01:28:17Z`。登记均为 `arxiv.content/findable`，与同期规则最早可能日 `08-30 00:00Z` 同属北京 08-30，不是实际上线时刻。

- ParaGuide 的[窗前固定树](https://github.com/zacharyhorvitz/ParaGuide/tree/1f3df01c799c839326727a43523e5200f086bab3)仅有标题与发布提示；[SSD-LM](https://arxiv.org/abs/2210.17432)已有外部引导，本日只收释义重建和强度的确版对照。
- SpikeBERT 的[作者脉冲 TextCNN 前作](https://openreview.net/pdf?id=pgU3k7QXuz0)及 [TinyBERT](https://arxiv.org/abs/1909.10351)各自早有相关构件，不重复计两阶段蒸馏为新方法；关注这套脉冲 Transformer 的受限比较。
- 多方目标跟踪的[早期会议稿](https://researchportal.hw.ac.uk/en/publications/data-collection-for-multi-party-task-based-dialogue-in-social-rob/)已有采集设计，[七月公开推送](https://data.gharchive.org/2023-07-06-0.json.gz) `30226151171` 的[固定树](https://github.com/AddleseeHQ/mpgt-eval/tree/e32c2861993db9f22d1041df39be61ee11a8354d)已有语料和模型脚本；只保留八月确版的评测，不重列数据/代码传播。
- 音频检索 [`.15090` v1](https://arxiv.org/abs/2308.15090v1) `08-29 07:53:17Z` 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.15090) `08-30 01:25:01Z`；事实核查解释 [`.15202` v1](https://arxiv.org/abs/2308.15202v1) `08-29 10:40:46Z` 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.15202) `08-30 01:27:37Z`。同样以 `arxiv.content/findable` 和最早界限制于北京 08-30。前者 [DCASE 早报](https://dcase.community/documents/challenge2023/technical_reports/DCASE2023_Labbe_59_t6b.pdf)只支持已知正向排序，不重报；后者[七月固定仓](https://github.com/LanD-FBK/benchmark-gen-explanations/tree/65d44209dc7a037567bd0cd4ba94c71d0551f5cb)已有数据重建，保留此次发布的删句反证。未将登记写为首发时钟。

## arXiv 时间与主题范围

- [DataCite 查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-29T16%3A00%3A00Z%20TO%202023-08-30T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) `meta.total=727` 一页实得 727 个唯一 DOI，均 `findable`；`2308.14754–2308.15480`，注册 08-30 01:17:01–01:34:06Z。重叠分类 CL 40、LG 101、DC 16、AI 87、CV 85、RO 27、AR 6、PL 1、OS 0、PF 2、IR 15、MA 2；以系统、优化、模型架构、生成、感知、检索、Agent 以及主要同义词联合题摘定向，初筛标出 66 条，不是候选或逐项全文队列；科学应用、通用学科分类、只换数据场景均不因出现术语准入。
- [原始 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230829160000&to=20230830155959&output=json&matchType=exact&filter=statuscode%3A200) 对 `cs/new`、`cs/recent`、`cs.CL/cs.CV recent` 及 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的 `/new` 全部 HTTP 200 `[]`。宽榜查询停在窗口内无存证，精确分榜与段落保留。[ScienceCast cs.CL](https://www.sciencecast.org/digest_issues/3075) Tue 29 Aug 2023 页面 20 唯一 ID 对上本 DOI 范围，最小 `.15022`、最大 `.15459`；时间标签是其归档口径，不代精确 v1，也不能用一条 CL 摘录补 12 分类或 Cross/Replacement。
- [当期公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51) 周一 14:00 ET～周二 14:00 ET 的名义首发下界 08-30 00:00Z，北京 08-30 08:00。逐项查 `Submitted v1` 后同 DOI 的 `registered` 与 `state=findable` 给上界；两界同日才采用。格外早的 `.14761` 是 Fri `08-25T17:59:59Z`，在周五截止前一秒，名义下界已经能落北京 08-28，而上界 `08-30 01:17:10Z`；这个跨度不构成本日论文证据，不改变已有日期。

| 确版 DOI | UTC Submitted v1（08-29） | UTC Registered（08-30） | 筛选依据 |
| --- | --- | --- | --- |
| [SwapMoE `.15030`](https://api.datacite.org/dois/10.48550/arXiv.2308.15030) | 05:25:21 | 01:23:36 | v1 原标题是 Serving MoE Models on Resource-constrained Edge Devices via Dynamic Expert Swapping；§§4–7，质量变化不可写成原路径 |
| [CAGRA `.15136`](https://api.datacite.org/dois/10.48550/arXiv.2308.15136) | 09:10:53 | 01:26:06 | RAFT v23.08.00 release UTC 08-09 17:02:49；只能收 v1 工程证据差额 |
| [LVLM 幻觉 `.15126`](https://api.datacite.org/dois/10.48550/arXiv.2308.15126) | 08:51:24 | 01:25:52 | §3 与 v1 B 表 9–11；开放描述非封闭问答的同一事件 |
| [递归摘要 `.15022`](https://api.datacite.org/dois/10.48550/arXiv.2308.15022) | 04:59:53 | 01:23:25 | §3、表 1 与 Fig.4 的错误持续 |
| [学习曲线 `.15419`](https://api.datacite.org/dois/10.48550/arXiv.2308.15419) | 16:24:09 | 01:32:42 | v1 PDF §§3–5、表 2，最终 loss 和训练动态分开 |
| [扩散 exposure bias `.15321`](https://api.datacite.org/dois/10.48550/arXiv.2308.15321) | 14:16:09 | 01:30:22 | v1 §§4–6，50K 样本的 FID 对照，不迁移调参值 |
| [CLEVER `.14968`](https://api.datacite.org/dois/10.48550/arXiv.2308.14968) | 01:46:06 | 01:22:10 | v1 §§3–5，负担从外部索引转向持续训练，不援引后发 ACM 日期 |
| [AutoDroid `.15272`](https://api.datacite.org/dois/10.48550/arXiv.2308.15272) | 13:02:30 | 01:29:14 | v1 §§3、5、6.3/6.6，用户确认的人群/动作检测边界不混入任务分数 |
| [ABS-SGD `.15164`](https://api.datacite.org/dois/10.48550/arXiv.2308.15164) | 09:46:52 | 01:26:44 | v1 Algorithm 1、§§6–7，模拟异构与真的互联/调度分开 |
| [Program-of-Thought `.15452`](https://api.datacite.org/dois/10.48550/arXiv.2308.15452) | 17:22:39 | 01:33:28 | v1 PDF 原题与 DOI 标题语法不同，Fig.3/Fig.5 等数量切片与表 2–3 不混为因果 |
| [DAIL-SQL `.15363`](https://api.datacite.org/dois/10.48550/arXiv.2308.15363) | 14:59:54 | 01:31:22 | v1 HTML/PDF 均只到概述和引用，PDF 共 3 页；v2 是 09-08 UTC 提交，不能补本窗配置 |

## 当期机构与工程

- [Google Cloud Next 原稿](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next-23?hl=en)编辑说明 08-29 09:00 PT，= 08-29 16:00Z，恰为本窗下界；[正式专题页](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga?hl=en)的 `published_time` `2023-08-29T12:00:57-07:00` 也在窗。正文分别称 v5e、Multislice preview，A3 VM 下月 GA，[后来的 GA](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-in-ga) 独立。Google Research 08-30 [Live Captions](https://research.google/blog/modeling-and-improving-text-stability-in-live-captions/) 的亮度差/DFT 度量、平滑与 I/O 是 [CHI EA 2023 4 月原稿](https://ruofeidu.com/papers/Liu_ModelingAndImprovingTextStabilityInLiveCaptions_CHIEA2023.pdf)同一研究，无材料变化不重收。
- Meta 出版列表第 24 页 `August 30, 2023` 卡是 FACET，不能仅按时区猜改时间：[原稿页面](https://ai.meta.com/research/publications/facet-fairness-in-computer-vision-evaluation-benchmark/)及制品、[官方发布](https://ai.meta.com/blog/dinov2-facet-computer-vision-fairness-evaluation)均写 08-31。[DataCite `.00035`](https://api.datacite.org/dois/10.48550/arXiv.2309.00035) v1 自 08-31 17:59:48Z，登记 09-04 01:05:33Z，均非本窗；不对其他日期改判。
- Qwen 更邻近事件为 Chat 08-29 15:21:44Z，早于左界；base 及 Chat 08-31 05:33Z 后的批次已超右界；不拿模型卡更新覆盖整机构。Seed 2023 论文 `count=20,page_token=0,order_desc=true` 11/11 无下一页，博客同年列表 0、无下一页，MagicEdit 的已确认 arXiv v1 为北京 08-29。Baidu、MiniMax 均没有 08-30 公众开放的已见原件。机构目录访问成功不表示取到同期全档；混元未访问。
- [llama.cpp 主线日期入口](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-29T16%3A00%3A00Z&until=2023-08-30T16%3A00%3A00Z)返回 22 条，`commitsRefRoute.commitGroups` 的 `committedDate` 转 UTC 裁出 13 条，API 限额不是唯一恢复渠道。`e37e69d` #2876 `08-29 20:55:03Z`、`06abf8e` #2874 `21:24:42Z`、`dc07dc4` #2842 `08-30 08:25:50Z` 逐一取 patch。本日其余 10 条为命名、错误说明、测试/CI、日志、Vim UI、PyPI 工作流或 README，本轮不授新机制或制品发布。#2912 `19:46:19Z` 和 #2884 `16:14:53Z` 窗外，即使页面显示 Aug 30 也不能纳入；同样裁除左界前 7 条已见项目。

## 作者重核与交叉复核最小范围

- 原报告及本轮证据补记均由本续跑会话执笔；以下不是独立回执。实取上表 11 个 DOI，全部为 `arxiv.content` / `findable`；v1 提交均在 08-28 18:00Z 至 08-29 18:00Z 的正常窗口，08-30 00:00Z 名义下界与逐篇登记上界同北京日。其余两项分别复取 Google 原始 HTML（专题 `12:00:57-07:00`、开幕正文 `9am PT` 编辑注）及 llama.cpp 三份 `.patch`，不把 push、Git 标题或页面摘要替代原件。
- 工程三项：Cloud Next 核预览/下月 GA 与拓扑，不采发布时间界外的 GA 或价格性能；SwapMoE §5.3/§6–7 核 miss 旁路和换选会改计算、测试切片 profile 与 batch 1；llama.cpp 核 #2842 tokenizer metadata、#2876 正则行为/不采 10×、#2874 别名和生命周期，均未跑。Ch21 已把驻留集合反向改变选择当不同算法；三项保留历史实现或公告事实，不另写 Books。
- 检索和评测：CAGRA §IV-D Fig.10 新补 GloVe 10K 高目标召回的反侧，须交叉核；CLEVER §3.1–3.2 与 §5 分开稳定地址、保持旧查询和删除，不类比为常规 ANN upsert；LVLM Appendix B 表 9–11 的 QH/AY/CH 是不同计数，不认修复率。Ch76 已区分索引、更新与查准，Ch66 已将任务人口与 score contract 分开；本组不移动现有章节边界。
- 训练/生成/Agent：递归摘要表 1 与 Fig.4 分对照和错因果案例；学习曲线 §5.3 的 0.622 是 final surprisal 与 forgettability；扩散表 2 的 5.15 为统一尺度、4.31 为线性日程，不互换；ABS-SGD Algorithm 1 与 §7 区分一轮旧梯度和模拟异构；PoT Fig.3 等样本不等 token/题难度；AutoDroid §6.3 排除完成判断、§6.6 的确认风险分类另行统计。仅采用各自限制，留作基线/反例，不提交 Books 改动。
- 保留项：DAIL-SQL v1 原 PDF 三页，不挪用 v2；FACET 目录卡、发布页与 arXiv 分开；UCE 的日期区间跨日；原公告榜覆盖为外部保留而非零命中。交叉复核只需以上实际判断和 §2 停止条件，不重读整批 727 DOI。

## 具名补检的确版及边界

按 §2 已取的当窗 DataCite 批次定点核低秩、端侧训练、语义规划与编码器适配，不复扫无信号大类。以下四条 v1 的提交在正常批次（08-28 18:00Z 至 08-29 18:00Z），名义下界 08-30 00:00Z，同 DOI `arxiv.content/findable` 的登记上界仍在 08-30 北京日。不改原候选日期。

| v1 | Submitted UTC | DOI registered UTC |
| --- | --- | --- |
| [Maestro](https://arxiv.org/abs/2308.14929v1) | 08-28 23:08:15 | [14929](https://api.datacite.org/dois/10.48550/arXiv.2308.14929) 08-30 01:21:15 |
| [Read-only Prompt Optimization](https://arxiv.org/abs/2308.14960v1) | 08-29 01:22:30 | [14960](https://api.datacite.org/dois/10.48550/arXiv.2308.14960) 08-30 01:21:58 |
| [R³](https://arxiv.org/abs/2308.15039v1) | 08-29 05:48:28 | [15039](https://api.datacite.org/dois/10.48550/arXiv.2308.15039) 08-30 01:23:49 |
| [TaskLAMA](https://arxiv.org/abs/2308.15299v1) | 08-29 13:36:45 | [15299](https://api.datacite.org/dois/10.48550/arXiv.2308.15299) 08-30 01:29:52 |

[2308.15152v1](https://arxiv.org/html/2308.15152v1) 题名提示有 Tensor Core 共享内存增量，但首页标注相同作者、方法和会议 DOI；[ACM Crossref 原记录](https://api.crossref.org/works/10.1145/3578178.3578238) 给出 `published-online=2023-02-27`。本日不把早期 HPC Asia 方案重复认作 arXiv 首发；只有可定位的独特技术增量才重开。新增四项的具体对照和待独立回读位置在日报 §4。

## 追加主题筛选

主线程从同一已取 DOI 切片定点筛表示、语音和行为证据。下面的 `registered` 是 UTC 同日 08-30，具体 v1 提交已分别核在本公告批次；登记提供上界，不作公告瞬时。

| v1 | UTC 登记 | 需要核的增量 |
| --- | --- | --- |
| [概念对齐 `.15047`](https://arxiv.org/pdf/2308.15047v1) | 01:24:00 | 分开拟合映射后的保留词检索与未拟合距离关系；Ridge 最大档的逆向结果限制普遍尺度推断。 |
| [语音连接裁剪 `.14909`](https://arxiv.org/html/2308.14909v1) | 01:20:46 | 区分软掩码适配、硬掩码再训练与测试；表中自然度、说话人和错字并不由同一稀疏点最优。 |
| [可视注意 `.15327`](https://arxiv.org/html/2308.15327v1) | 01:30:30 | 照明扰动效果取决于 Mosaic 对照；检测使用预测注视，模仿使用录制注视，不能混推部署。 |
| [棋局 `.15118`](https://arxiv.org/html/2308.15118v1) | 01:25:41 | 相同提示改动时，错误回合、重试和落子质量并不同向；核协议和停止条件。 |
| [语言歧义与偏见 `.14921`](https://arxiv.org/html/2308.14921v1) | 01:21:04 | 对调主宾、代词及复问条件，区分初答独断、复问承认歧义与外部参照。 |
| [故障定位 `.15276`](https://arxiv.org/abs/2308.15276v1) | 01:29:20 | 核扩大代码上下文的负结果、日志的新信息、Top-1 与解释准确不同；只取非攻击调试任务。 |
| [AnomalyGPT `.15366`](https://arxiv.org/html/2308.15366v1) | 01:31:27 | 检查是否只是已有特征匹配复用，还是报告出位置证据、阈值与文字判定之间的可采用差额。 |
