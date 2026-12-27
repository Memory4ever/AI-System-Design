# 2023-06-01 日报发现记录

## arXiv 公告和主题

- 本窗为北京时间 2023-05-31，UTC 范围 2023-05-30 16:00（含）到 2023-05-31 16:00（不含）。美国夏令时周二晚的公告对应北京周三上午。当前规则见 [arXiv 说明](https://info.arxiv.org/help/availability.html)，历史口径参照[当时版本](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)。
- 2026-12-12 北京时间执行。通过 [Wayback CDX 当日索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230531&to=20230531&output=json)选择 [01:03:24 UTC 的官方榜原响应](https://web.archive.org/web/20230531010324id_/https://arxiv.org/list/cs/new)和[靠近窗尾的 15:21:00 UTC 回放](https://web.archive.org/web/20230531152100id_/https://arxiv.org/list/cs/new)。首份原响应[压缩保存](./ARXIV_CS_NEW_20230531010324.html.gz)。两份原响应 dateline 都是 `announced Wed, 31 May 23`，页尾总数同为 868（1–868，页大小 2000）。核对分段与 ID 的顺序相同。序号 1–518 为 New，519–586 为 Cross，587–868 为 Replace，各 ID 在本表只出现一次；Cross 仍须回到首公开，Replace 仍须核精确版本。
- 以本窗原榜的 cs.CL/LG/DC/AI、cs.CV/RO、cs.AR/PL、cs.OS/PF、cs.IR/MA 为定位范围。优先核语言模型结构、训练状态、后训练/人类与可验证反馈、上下文和生成、多模态编码与扩散、环境/Agent/工具、GPU/硬件/编译及运行、检索和可靠性评价。先用标题、摘要和信号词定位，再以完整题摘或原帖核心决定范围与贡献。预计跳过领域视觉、通用优化以及纯用法的清晰范围外项。868 为宽榜计数。
- OpenAI RSS 的该条原字段为 `Wed, 31 May 2023 07:00:00 GMT`，5～6 月的九个条目全部按 PDT 午夜编码。查看 [17:06:09 UTC 旧站原响应](https://web.archive.org/web/20230531170609id_/https://openai.com/research/improving-mathematical-reasoning-with-process-supervision)所链的 [17:08:59 UTC CDN 原响应](https://web.archive.org/web/20230531170859id_/https://cdn.openai.com/improving-mathematical-reasoning-with-process-supervision/Lets_Verify_Step_by_Step.pdf)，PDF 的 `/CreationDate` 和 `/ModDate` 均为 `20230531160204Z`，服务器 `Last-Modified` 为 `2023-05-31 16:27:09 UTC`。当前 CDN 的正文与回放字节相同。该确版及可见证据都落在北京 06-01，RSS 仅提供作者标示的日期。
- PRM800K 论文的 [arXiv v1](https://arxiv.org/abs/2305.20050v1) 提交于 05-31 17:24 UTC，公告日程给出最早界 06-01 00:00 UTC。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2305.20050) 精确 DOI 的登记方为 `arxiv.content`，状态 `findable`，原 `registered` 为 `2023-06-01T01:19:07Z`，包络落在北京 06-01。确版证据与已复核的 Books 采用点在后一天独立处理。如果发现北京 05-31 窗内的同正文公开原件，只重开该家族的日期归属。

## 首批判断

- New 原榜序号 21（ReWOO）、34（编译反馈）、167（SlimFit）、180（PaLI-X）通过独立准入，原文入口与限制写入[日报 §4](../../01/README.md#4-证据与知识整合)。精确 DOI 的 DataCite `registered` 分别为 05-31 UTC 的 01:01:15、01:01:41、01:05:56、01:07:11，仅交叉印证公告日期。ReWOO 作者 [05-29 原仓回放](https://web.archive.org/web/20230529054706id_/https://github.com/billxbf/ReWOO)已见摘要与实现，回放及 `73abf3a`、`8b8e253` 文件树未找到论文正文。本窗保留新公开正文的对照与边界。
- 首批抽检排除 [2305.18324v1](https://arxiv.org/abs/2305.18324v1)（22，金融文本分类的正则特征与结果限于领域任务）、[2305.18410v1](https://arxiv.org/abs/2305.18410v1)（81，乳癌多组学的医学应用属阶段暂缓）、[2305.18703v1](https://arxiv.org/abs/2305.18703v1)（246，黑盒及白盒域适配整理尚无可改变项目设计判断的新增机制或实证）。独立复核以当天精确 v1 为据，综述 v2 的作者变化不套入 v1。
- 机构首批定位 OpenAI 发布和 DIDACT。DIDACT 原站日期标签按美西时间，独立复核实读 [05-31 官方 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-31T00%3A00%3A00-07%3A00&published-max=2023-06-01T00%3A00%3A00-07%3A00)唯一记录，原字段 `published=2023-05-31T10:13:00.004-07:00`，[同期原站回放](https://web.archive.org/web/20230531174838id_/https://ai.googleblog.com/2023/05/large-sequence-models-for-software.html)也有同分钟字段，故归 06-01 北京窗。该篇的 DevScript 接口与 [05-23 单项 Code Review](https://research.google/blog/resolving-code-review-comments-with-ml/)是不同事件。Google 的 [Gboard 文档入口](https://research.google/pubs/federated-learning-of-gboard-language-models-with-differential-privacy/)和 [PaLI-X 文档入口](https://research.google/pubs/pali-x-on-scaling-up-a-multilingual-vision-and-language-model/)与 arXiv 分别按同一论文家族去重。

## 机构历史入口

- [05-30 Google Publications 原响应](https://web.archive.org/web/20230530203634id_/https://research.google/pubs/)返回旧 Angular 索引壳。其 `publicationsJsonPath` 指定[精确旧 JSON](https://research.google/static/data/publications-9b0a415399d386eaca03d72b30f94733865268f1e39873e00a9373685b185739.json)；直接和指定时间 [Wayback 回放](https://web.archive.org/web/20230530203634id_/https://research.google/static/data/publications-9b0a415399d386eaca03d72b30f94733865268f1e39873e00a9373685b185739.json)都返回 404，2022–2024 精确 URL 的 CDX 查询为空。可接受的恢复材料是含日期和当期条目的原 JSON、可验证的官方机构列表或可独立查证的具名原件。过程中已恢复可直接回读的 Gboard、PaLI-X 论文和 DIDACT 原始发稿时间。
- [旧 DeepMind Research](https://web.archive.org/web/20230530075627id_/https://www.deepmind.com/research)实取当时专题列表，可见 05-29 及更早日期。[现行新闻第 11 页](https://deepmind.google/blog/page/11/)跨过本窗，上邻是 6 月 MuZero/AlphaDev，下一相关项为 [05-25 预警方法](https://deepmind.google/blog/an-early-warning-system-for-novel-ai-risks/)。新闻切片和机构发表目录分别计口径。
- [旧 Anthropic Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)返回带日期的历史原列表，证明 05-24 Circuits Updates 已列。近窗右侧列表尚需恢复。[旧文心 05-26](https://web.archive.org/web/20230526193557id_/https://wenxin.baidu.com/)、[近窗通义](https://web.archive.org/web/20230601002105id_/https://tongyi.aliyun.com/)和 [06-05 智谱](https://web.archive.org/web/20230605030232id_/https://www.zhipuai.cn/)的原响应均缺时代相关技术内容；页壳不支持按天判定无材料。
- 混元[当前研究列表](https://hunyuan.tencent.com/research)的[官方动态接口](https://api.hunyuan.tencent.com/api/blog/publicList)用第一页、页大小 100、`renderType=0`、中文返回 16/16，`displayPublishTime` 最早为 2026-02-03。该结果确认当前目录停点，仍需同期研究发布或官方档案来界定 2023 年覆盖。

## 待续

- 第二批判定 New 119、128、129、157、502 入选，依次是 Diff-Instruct、Gboard DP、Test-Time Training on Nearest Neighbors、ContextWM、Grammar Prompting。原文和边界在日报 §4。
- New 65、94、207、274、516 已审，依次为 Emergent Modularity、ERE、Plaid、GPT4Tools、Intriguing Properties of Quantization。确版、独立证据和 Books 去向见[日报 §4](../../01/README.md#4-证据与知识整合)。
- 其余 New 从精确 v1 的题摘及必要正文续查。模型/训练：2305.18354、2305.18395、2305.18438、2305.18475。推理/评价：2305.18396、2305.18404、2305.19187、2305.19249。Agent/多模态：2305.18498、2305.18500、2305.18723、2305.18786、2305.18898、2305.19066、2305.19118、2305.19165、2305.19256、2305.19270。
- Replace 745（UniDiffuser v2）、771（NaturalSpeech 2 v3）、844（Few-shot vs ICL v2）已用精确父子版和独立复核完成处置，见日报 §4。844 的 Pythia 实验 v1 已有，保留评价协议的正文调整。680（LMQL [v2](https://arxiv.org/html/2212.06094v2)→[v3](https://arxiv.org/html/2212.06094v3)）经两人对读，第 4 节 scripted beam search 在算法块处换段，原有控制流和 top-n 剪枝不变。独立比较了 105 个表行和可读取的标题、文本块，按无实质增量排除。687（Training Trajectories v2→v3）和 689（PopQA v2→v3）的标题、段落、图表标题对比没有文字差异，继续核图表、数值和事件确版。835（Scaling Data-Constrained LMs v1→v2）已发现报告条件和限制有增补，还须逐项确认实际新证据。
- Replace 721、803、866 已独立核精确父子版，入选的实质修订见日报 §4。779（GPT-2 greater-than）对读 [v2](https://arxiv.org/html/2305.00586v2) 和 [v3](https://arxiv.org/html/2305.00586v3)，v3 删除补充代码的可用性一句并添加致谢，其余已查正文与表格归一化相同，关闭为无科学证据增量。
- 对 New 2305.18355、2305.18456、2305.18462、2305.18503 继续复核评价约束及防御边界。Cross 从 519–586 的相关主题核首公开和去重。Cross 568 MiniSUPERB 的 [v1 提交](https://arxiv.org/abs/2305.19011v1)是 05-30 13:07:33 UTC，符合北京 05-31 的最早公告界。[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.19011) 由 `arxiv.content` 登记、`findable`，`registered=2023-05-31T01:17:59.000Z`。按合同约束均落同一北京日，独立复核已读 v1 原 PDF 的代表任务、缓存存储与排序相关性，待整理在日报。
- 机构续作见[日报 §2](../../01/README.md#2-来源覆盖)。Seed 用 10 项分页复测，`x-tt-locale: US` 先得 9 项带 token 10，再得 2 项且终页，`x-tt-locale: CN` 两页均空，总量仍为 12。Type 2 返回空及总量 0。旧站原件仍需核。百度 ERNIE 3.5 先处理月份与精确日的差别。

## 续跑：New、Cross 与 Replace

- 2026-12-21 北京时间，仍只处理北京 2023-05-31；原榜序号和提交历史分别记录，不将日期水印或版本提交时刻当公开时刻。本轮不打开作者正文、代码或附件以追查超出安全范围的材料；只依据原榜定位，New #41 等此类项不纳入新增候选、不详述。对既存安全相关记录不扩展，也不把旧复核结论当本轮复核。New #77 明确为一般分类不确定性评价，仅用学科迁移的聚合覆盖证据。
- 首批之后的 New 精确 v1 原件已实读题摘。#40、#69、#77、#105、#137、#156、#158、#258、#294、#351、#424、#447、#469、#477、#508、#511、#517 均有设计或评价增量，正文证据和限制见日报 §3–4。#469 限矩阵游戏与受控议价，不延伸到现实博弈自动化。
- Cross 的 519–586 按当日快照查漏，聚焦模型容量、视听表征和训练/评价，不扩大为通用优化、统计、医学、量子等全类审阅。首批 #524、#529、#531、#534、#557、#568 的日期与证据处置见下；#552、#553、#564、#586 等后批具名处置见下一小节。

| Cross 原榜序号 | 精确 v1 与提交 UTC | DataCite 登记 UTC | 定位与筛选 |
| --- | --- | --- | --- |
| 524 | [2305.18383v1](https://arxiv.org/abs/2305.18383v1)，05-28 08:09:25 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18383) 05-31 01:02:42 | 剪枝反转是可转移的实验疑问；必须检查训练与剪枝协议，不能把有效温度当通用量。 |
| 529 | [2305.18423v1](https://arxiv.org/abs/2305.18423v1)，05-28 20:32:16 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18423) 05-31 01:03:41 | 独立高斯噪声下 sigmoid RNN 的 PAC 样本复杂度依赖变化；须核定理假设与无噪下界，不能套到 Transformer。 |
| 531 | [2305.18441v1](https://arxiv.org/abs/2305.18441v1)，05-29 02:25:03 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18441) 05-31 01:04:08 | 用延迟码本保留旧表示，需核无回放的控制、开销和保留/适应取舍。 |
| 534 | [2305.18484v1](https://arxiv.org/abs/2305.18484v1)，05-29 12:06:53 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18484) 05-31 01:05:11 | 题摘新增在未知数据群作用下学习等变表示的判据；需核定理及合成、图像对照，不能沿用 2024 v2。 |
| 557 | [2305.18802v1](https://arxiv.org/abs/2305.18802v1)，05-30 07:30:21 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18802) 05-31 01:12:52 | 保持语料样本和文本不变的音质恢复对照，检验数据采集或恢复能否改变 TTS 训练结果。 |

上述精确 DOI 的 DataCite `relationships.client.data.id` 均为 `arxiv.content`，`state=findable`，登记字段为 `registered`。纠正本轮初判：#524、#529、#531、#534 的提交早于 **05-29 18:00 UTC**，按[同期公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)其名义最早公告为 05-30 00:00 UTC。该历史假日表未列 05-29，[05-30 23:33:22 UTC 的 CS 原榜](https://web.archive.org/web/20230530233322id_/https://arxiv.org/list/cs/new)也确有 05-30 公告，四个 ID 未出现于该 CS 榜；只能证明这四个条目不在该 CS 原榜，不能证明主分类当天未先公开。对 `arxiv.org` 和 `export.arxiv.org` 的 [stat.ML](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fstat.ML%2Fnew&from=20230529&to=20230601&output=json)、[eess.AS](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Feess.AS%2Fnew&from=20230529&to=20230601&output=json) 日榜查 05-29～06-01 CDX 均无原件；[stat.ML 月表](https://arxiv.org/list/stat.ML/2023-05?show=2000)和 [eess.AS 月表](https://arxiv.org/list/eess.AS/2023-05?show=2000)仅证收录，不显示逐日公告。四项的联合区间跨北京 05-30/31，移出本轮新增候选和 Books；不把此改判写成无贡献。可接受的恢复是主分类带准确日期的 New 列或实际同版公告邮件/原件，也可由官方单篇公开元数据确认。#557 与 #568 均在 05-29 18:00 UTC 之后提交，其包络仍落北京 05-31。

日期隔离的证据笔记（不作本窗正面证据，恢复日期后复用，不重新找正文）：

- #524 [2305.18383v1](https://arxiv.org/html/2305.18383v1) §2–4：温度代理不是物理量；图 2 的 PreResNet-20/CIFAR 以误率、线性模态连接和表征相似度划分区，图 4 比较按未剪或剪后诊断选训练长度。剪后诊断需再训练多份权重，不证明结构化剪枝加速。
- #529 [2305.18423v1](https://arxiv.org/html/2305.18423v1) 定理 10/15：无噪 sigmoid RNN 下界关于序列长度线性；独立高斯噪声、输出取期望的相应假设族给不同上界，`0 < σ < 1`。不是运行复杂度或其他模型的训练律。
- #531 [2305.18441v1](https://arxiv.org/html/2305.18441v1) §3–4 图 2–4、表 1–2：延迟码本为持续训练提供辅助目标，声学任务比较末期探测、遗忘与存储，更多码/更深预测器并非总更好。码本和预测器仍有代价。
- #534 [2305.18484v1](https://arxiv.org/html/2305.18484v1) 定理 4.1 的紧群、不变核与线性潜在作用的对应不自动给可注入特征；定理 4.2 另需更强假设。§5 的旋转和视角对照不证明识别任意未标注对称性。

- Replace #689：[v2](https://arxiv.org/html/2212.10511v2) 与 [v3](https://arxiv.org/html/2212.10511v3)，[官方版本史](https://arxiv.org/abs/2212.10511) v3 为 05-30 17:27:40 UTC 提交，原榜在本窗公告替换。两版标题、段落、表格单元、图注及公式的 267 个规范化节点全同；两份外链图在 v2/v3 逐文件比对也相同（PopQA SHA-256 前缀 `fedf8a64465d`，EntityQuestions `910bb27ec574`）。此次没有改变结果或设计，不重计为候选，待独立抽核。
- Replace #687：[v2](https://arxiv.org/html/2212.09803v2) 与 [v3](https://arxiv.org/html/2212.09803v3)，[版本史](https://arxiv.org/abs/2212.09803) v3 为 05-30 03:33:27 UTC 提交。两版 565 个正文、表格、公式、图注节点归一相同。重取精确版本中 `article object[data]` 引用的 114 个唯一 SVG 资源，228 个响应均为 200，逐对文件 SHA-256 全同。版本水印及链接前缀变化不构成证据增量，排除，待独立抽核。
- Replace #835：[v1](https://arxiv.org/html/2305.16264v1) → [v2](https://arxiv.org/html/2305.16264v2)，[版本史](https://arxiv.org/abs/2305.16264) v2 提交 05-30 17:51:41 UTC。原榜序号佐证本窗公告。v2 自带版本说明；复核到附录 F/G、K、P 的实质变化，见日报 §4。初版已提出 Unique Data 与重复次数分账，不能把 v1 主张冒充本次修订。

### Cross 第二批确版

同上方法；均为 `arxiv.content`、`findable` 的精确 DOI，最早公告界均为 05-31 00:00 UTC。以下四个作者正文进入日报。只记覆盖到的切片，不以 Cross 当天展示本身排除其他精确家族的更早正文。

| 原榜序号 | 精确 v1、提交 UTC | DOI 登记 UTC |
| --- | --- | --- |
| 552 | [2305.18747v1](https://arxiv.org/abs/2305.18747v1)，05-30 05:05:52 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18747)，05-31 01:11:34 |
| 559 | [2305.18925v1](https://arxiv.org/abs/2305.18925v1)，05-30 10:32:53 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.18925)，05-31 01:15:50 |
| 572 | [2305.19079v1](https://arxiv.org/abs/2305.19079v1)，05-30 14:42:04 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.19079)，05-31 01:19:39 |
| 579 | [2305.19184v1](https://arxiv.org/abs/2305.19184v1)，05-30 16:29:33 | [同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.19184)，05-31 01:22:12 |

- #553 [2305.18753v1](https://arxiv.org/abs/2305.18753v1)读完整题摘后排除：低高维特征融合和双 decoder 只报告现有音频字幕指标提升，未给改变跨模态机制选择的成立域；不为该排除追加精确日期请求。#569 等非基础模型/系统主线项按明示主题排除，不深扫附件。
- #564 [2305.18975v1](https://arxiv.org/abs/2305.18975v1) 的 05-30 12:19:07 UTC 提交及 [DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2305.18975) 05-31 01:17:05 UTC 同样落窗；所需采用命题集中于不纳入本次的定向声音转换，不进候选或 Books，不留操作细节。
- #570、#586 的拟议命题未进入本轮独立研究范围，隔离为不采用线索。保留榜号即可；不列为候选、覆盖证据或 Books。

## Books 只读交接

- **Nested Diffusion / `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：从基线路径出发](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)。** 主文 prototype/morph 分支通过重新训练产生提前可解码的 clean-image 序列，外步/轻 head 的视频蒸馏分支也需两阶段训练；AR 尺度独立可解码段已经要求逐尺度质量及编解码费。因此「提前交付要另外验」不是新增。新命题是**保持预训练 denoiser 不变**，以每一外步的内层条件采样结果同时作可解码预览和下一外步的端点估计，区别于直接解码带噪中间态和另训练 clean 序列。只在匹配总 NFE、按外步完成边界比较中间/终图，并计预览解码；不许推任意时刻、终图无损或墙钟更快。证据与定位可交独立 PRE。
- **Ambient Diffusion / `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24：先辨认 clean 端点](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先辨认-clean-端点再讨论观测后的恢复)。** 现有固定 Gaussian 段已经讲再加噪后以原带噪观测作监督、换算至 clean 条件均值；相邻完成+mask 段已讲只在原观测位置计 loss；后面的 continuation 段也已限制未知 channel 和分布可识别性。新增只保留**已知的嵌套线性观测下，在进一步退化条件中原观测 Gram 的条件均值满秩是论文目标识别 clean 条件均值的充分条件**。单个低秩 mask 可以符合，永久不可见维度在该条件下不符合；识别的是进一步退化观测下的条件均值，不是逐样本真实值或完整分布。证据与定位可交独立 PRE。
- **DCPPO / `TRAIN-RLHF` [Ch31：从示范推测奖励](../../../../../books/part-04-training-system/31-rlhf.md#从示范推测奖励不等于恢复唯一动机)。** 主文 BT 段已说明同 prompt 共同偏移不识别，本段 Min-Max-IRL 又已区分 soft-optimal policy 似然、reward 不唯一以及不可达支持。不是再加通用「要锚点」段；差额是**有限期动态离散选择中，先用已声明的参考动作 Q 约束消去每状态 softmax 共同偏移，再由已识别的行为 Q 和同一工作模型的转移回推相对该模型的当期奖励；部署目标策略的特征覆盖是独立于识别的第二条件**。不等「真实」奖励唯一，不用静态回答对替代时序状态转移。可以提交极窄的示范反馈对照给 PRE；若复核认为对章节读者仅是该模型的辨识例，已有通用边界足够，转仅报告。
- 06-03 的 StableRep 是 `TRAIN-DATA` Ch27（由该日现有 §3/§5 确认），不与上述两处 Ch24 和一处 Ch31 同 owner。Ch24 内的两处差额也不同：采样中断与观测监督。未写共享 Books/索引/Learning State；独立 PRE、写入授权、实际 POST 和整日 §6 均未签。

### Replace 第二批父子版

[公告快照](./ARXIV_CS_NEW_20230531010324.html.gz)定位本窗事件。下列时间均为官方 `Submission history` 原值，不冒作公告时刻；以下父子版是本次公告对应的确版，不使用后来修订。

| 序号 | 版本、提交 UTC | 对读指向 |
| --- | --- | --- |
| 616 | [2203.13151v1](https://arxiv.org/html/2203.13151v1)→[v2](https://arxiv.org/html/2203.13151v2)，05-30 11:23:41 | 新增持续预训练对照与远非统一的下游结果；进入 §4。 |
| 643 | [2209.01540v3](https://arxiv.org/html/2209.01540v3)→[v4](https://arxiv.org/html/2209.01540v4)，05-30 06:56:20 | 正文只有附录一个空白差异，表 15 的 teacher/初始化对照不变；6/6 图资产逐对 SHA-256 一致，排除。 |
| 670 | [2211.01484v2](https://arxiv.org/html/2211.01484v2)→[v3](https://arxiv.org/html/2211.01484v3)，05-29 19:26:50 | v3 移除附录（含 Swin 传统剪枝和同 MAC 对照），剩余 3 图逐对 SHA-256 相同；被删的第 4 图是附录可视化。删减限制确版支持范围，进入 §4。 |
| 702 | [2301.10743v1](https://arxiv.org/html/2301.10743v1)→[v2](https://arxiv.org/html/2301.10743v2)，05-30 15:34:53 | 补转换复杂度和模型变种、严格关系的解释；进入 §4。 |
| 723 | [2302.02257v2](https://arxiv.org/html/2302.02257v2)→[v3](https://arxiv.org/html/2302.02257v3)，05-30 15:21:55 | 弱监督对照的方向变化，需保持新旧不同训练/采样配置；进入 §4。 |
| 728 | [2302.04440v1](https://arxiv.org/html/2302.04440v1)→[v2](https://arxiv.org/html/2302.04440v2)，05-29 18:59:56 | 增加分离新颖性、保真和多样性的实验诊断；进入 §4。 |
| 774 | [2304.12824v1](https://arxiv.org/html/2304.12824v1)→[v2](https://arxiv.org/html/2304.12824v2)，05-30 13:15:39 | 所读正文差额为格式、引文与致谢，核心算法和表数值未变；68/68 图资产逐对 SHA-256 一致，排除。 |
| 813 | [2305.13016v1](https://arxiv.org/html/2305.13016v1)→[v2](https://arxiv.org/html/2305.13016v2)，05-30 05:47:19 | 976 个标题、段落、图注、表格节点归一一致，6/6 图逐对 SHA-256 一致，排除。 |
| 817 | [2305.13777v3](https://arxiv.org/html/2305.13777v3)→[v4](https://arxiv.org/html/2305.13777v4)，05-30 15:12:41 | 摘要与排版变化，正文既有论点、图注、表数值及 12/12 图资产未变，排除。 |
| 825 | [2305.14571v1](https://arxiv.org/html/2305.14571v1)→[v2](https://arxiv.org/html/2305.14571v2)，05-30 03:36:13 | 增加预训练不足步数的同量级模型比较；进入 §4。 |
| 858 | [2305.17701v1](https://arxiv.org/html/2305.17701v1)→[v2](https://arxiv.org/html/2305.17701v2)，05-30 01:42:07 | 761 个标题、正文、图注、表格节点归一一致，8/8 图资产逐对 SHA-256 一致；无新增实质证据。属可靠性信号，必须独立确认。 |

## 续跑：机构具名恢复

- Anthropic：[CDX 05-28 至 06-15 限定](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&from=20230528&to=20230615&filter=statuscode%3A200&output=json)命中 06-09、06-11 两条；[06-09 03:15:42 UTC 旧研究列表](https://web.archive.org/web/20230609031542id_/https://www.anthropic.com/research)实读带日期条目，最近两项均是 05-24；与 05-27 回放交叠，目标日没有新增可见研究条目。06-11 原响应未提供等价列表。不从 Research 切片外推全站。
- Meta：[官方 Newsroom 接口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-30T00:00:00&before=2023-06-02T23:59:59&per_page=100&_fields=link,date,date_gmt,title)返回 5 项；用 `date_gmt` 裁北京窗，05-30 12:41:22 UTC 在窗前，05-31 两条 16:05:12 和 16:22:13 均在窗后，其余更晚。具名查 [Massively Multilingual Speech](https://about.fb.com/news/2023/05/ai-massively-multilingual-speech-technology/)（05-22）及 [Voicebox 机构发布](https://about.fb.com/news/2023/06/introducing-voicebox-ai-for-speech-generation/)（06-16），不是本窗。Newsroom 不能填补 FAIR 独立出版目录缺口。
- Qwen：[阿里云发布原文](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)确认 04-11 产品亮相；[Qwen 作者仓的 News](https://github.com/QwenLM/Qwen#news)最早具名技术 memo、公开权重记录为 08-03，不能据此否认 5 月产品线存在。05-31 技术档案仍缺。
- DeepSeek：[DeepSeek-Coder 仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)原 `created_at=2023-10-20T06:38:01Z`，此字段只界定该仓，不等于机构成立或论文公开；五月仍缺机构的一手历史边界。
- Moonshot：[官方主页](https://www.moonshot.cn/)的原响应里，`p.about.journey.date` 与相邻说明记为 2023 年春成立，`p.about.journey.item2.date` 与相邻说明记为 2023 年 10 月 Kimi 产品亮相。证明该产品事件在窗外，不能把产品起点反推为机构此前没有研究发布。补原站同期档案或具日期的作者发布才能重开机构覆盖。
- Z.ai：[ChatGLM-6B 原仓默认分支提交 API](https://api.github.com/repos/THUDM/ChatGLM-6B/commits?since=2023-05-27T00:00:00Z&until=2023-06-04T00:00:00Z&per_page=100) 2 项均为 05-28 UTC 合并，提交 `9c71c05b3bd4`、`8a8cb0aed423` 均在窗前；单仓提交不是机构发布目录，也不等同首次公开。
- Baidu：[作者平台历史说明](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)明确 3.5 为「2023年5月」**内测可用**；与二季报用词不同，均无具体日。[ERNIE 原仓默认分支同日期段](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-05-27T00:00:00Z&until=2023-06-04T00:00:00Z&per_page=100)返回空，不能决定产品发布日。将具日外部可查的技术发稿、版本日志或同期作者原件设为恢复条件，不以五月最后一天补日期。
- MiniMax：[作者招股文件，PDF 第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)的组织里程碑同时列 2023 年 5 月首位 API 客户签约和 abab5.5 发布，Talkie 为 6 月。签约、产品发布和技术正文是三种事件；月份尚不能证明 abab5.5 公开技术材料在北京 05-31，只有具日作者公告、版本日志或同期确版正文可解除保留。
- Tencent 混元按用户要求暂停；既有记录保留为历史读数，本轮未恢复该来源，不用旧动态目录宣称 2023 年覆盖。
