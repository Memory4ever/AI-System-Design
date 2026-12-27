# 2023-06-07 北京日窗：公告与初筛

对应 [2023-06-08 Daily](../../08/README.md)。UTC 区间为 `[2023-06-06T16:00:00Z, 2023-06-07T16:00:00Z)`。

## 同期公告

读到 [01:43:36 UTC 快照](https://web.archive.org/web/20230607014336id_/https://arxiv.org/list/cs/new)及 [15:56:55 UTC 快照](https://web.archive.org/web/20230607155655id_/https://arxiv.org/list/cs/new)。原榜头尾均为 1–689/689，分页上限 2,000，声明 06-05～06 收稿、06-07 公告。New #1–361，Cross #362–411，Replace #412–689。逐条比较 `itemN<TAB>ID<LF>`：均 689 个唯一 ID，顺序 SHA-256 为 `e33bc487d8a919b41f1d0a42e6c1b82da126bf4808fd9ccb9b92aac102159760`。同窗较早 00:20:32 捕获返回 HTTP 500，不用它推定换榜。快照是同期官方公告的保存，不是 Catchup 或按提交日倒推。

## 初筛范围与恢复点

浏览榜内标题，从模型架构/训练、推理可靠性、GPU 驻留/换入、检索及 Agent 状态、生成与多模态等主题读相关题摘。首批 New #51/#98/#243/#344/#357 已确版处理，具体证据与适用范围见日报 §3–4。首批准入须随后由非作者校准。继续核对相关或含糊的 #3/#17/#34/#88/#132/#140/#171 附近题名与同主题条目，按真实题摘判断；不将宽列表全部入候选。

Cross 仍需补当日主分类差额，不能将交叉收录时钟当 v1 首公开。Replace 的路由、压缩、后训练、模型运行时、评估与上下文相关修订先检查作者版史和已有家族，再判断是否有必须比较的结论差额。SmoothQuant、AutoPEFT、f-divergence 对齐、Video-LLaMA 为具名版本检查入口，不是本日已入选材料。

## 目标主题补检与来源增量

2026-12-21 +08:00，复用上面两份宽榜原档：限定模型生成/改写、GPU 输出层和语音/多模态建模的题名线索（language model、transformer、GPU、scheduling、speech、multimodal 等），优先对读以下具名原件，不把 689 条变成队列。两快照的 #287/#338/#396 对应 ID 一致。限制性主题不展开；未扫其他日期，未访问暂停源。

- **Cross #396 `2306.03509v1`（Mega-TTS）**：[唯一 v1](https://arxiv.org/abs/2306.03509v1)主分类 `eess.AS`，原始提交 `2023-06-06T08:54:49Z`，不是公开时刻。按[同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L25)在星期二 14:00 EDT 前，最早是 06-06 20:00 EDT，即 `2023-06-07T00:00:00Z`。[同 DOI DataCite 原记录](https://api.datacite.org/dois/10.48550/arXiv.2306.03509)为 `arxiv.content`、`findable`，`registered=2023-06-07T01:06:39.000Z`（`created=01:06:38.000Z` 不使用）。完整闭区间换算为北京 `06-07 08:00:00` 至 `09:06:39`，与本窗相符；不是声称精确时刻，不凭 Cross、arXiv 页头或月份独立确定。确版作者栏的 ByteDance / Zhejiang University 只作同家族身份，`SRC-BYTEDANCE-SEED` 的目录和博客覆盖尚未完成。[证据与作者停点](./INDEPENDENT_REVIEW.md#下一批候选证据与作者停点)。
- **New #338 `2306.03856v1`（迭代翻译修订）**：两份窗内公告均为 New；已读 §§2–3 原文，进入[作者停点](./INDEPENDENT_REVIEW.md#下一批候选证据与作者停点)，不将提交字段或 2024 修订混用。**New #287 [`2306.03725v1`](https://arxiv.org/pdf/2306.03725v1#page=8)** 作具名排除：同连接度的稀疏多标签分类器加拓宽中间层，表 2 AMAZON-670K / CASCADE 从 dense 13.4 GiB 到 32 连接、16k 中间层的 1.2 GiB，同时测试 P@1 低 6.2 个点；论文实验是固定特征的极端多标签头和可跳过容易负例的平方 hinge，不是归一词表 softmax、端到端自回归训练或 LLM 输出投影的实证。若以后有上述直接对照才重开；不因「单卡 4GB」把它移入大模型运行时。

| 机构入口 | 本轮实查结果和恢复点 |
| --- | --- |
| `SRC-GOOGLE-AI` | 查了 [Google Research Publications](https://research.google/pubs/)、[DeepMind Research](https://deepmind.google/research/)和域名限日搜索。作者 [SQuId 技术博文](https://research.google/blog/evaluating-speech-synthesis-in-many-languages-with-squid/)署 06-07；其 mSLAM 回归、42 地区训练 / 65 地区测试、24 个 held-out 地区、跨地区消融和基于 Kendall 的比较都已见 [2210.06324v1](https://arxiv.org/pdf/2210.06324v1#page=4) §3–5 和[官方版史](https://arxiv.org/abs/2210.06324)，不是 06-07 首发、独立新发布或实质实验修订。AlphaDev 只留[官方日期级条目](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/)，不在本轮良性主线采用，不追受限内容或精确时区。仍缺同期目录／日期页的本窗停止点；不得把两条命中当作机构全覆盖。 |
| `SRC-OPENAI` | 查 [Research](https://openai.com/research/) 与站内限定日期/域名检索；[过程监督](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision/) 05-31、[函数调用](https://openai.com/index/function-calling-and-other-api-updates/) 06-13，是窗外对照。对 `openai.com/research` 的 Wayback closest 返回 [2023-06-06T07:38:38Z](https://web.archive.org/web/20230606073838id_/https://openai.com/research)（窗前），不能替代窗内订阅或历史索引。恢复：当窗官方 Research 索引/订阅快照或带发布日期的遗漏原件；未签零命中。 |
| `SRC-ANTHROPIC` | 查 [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 及域名限日检索；官方 [100K context](https://www.anthropic.com/news/100k-context-windows) 05-11、[Claude 2](https://www.anthropic.com/news/claude-2) 07-11，只作窗外界标；对 `www.anthropic.com/news` 的 Wayback closest 返回 `2024-01-17T11:08:19Z`，不作同期证据。恢复：目标窗有可回读时间的官网 Research/News/RSS 记录或原始论文归窗；未签零命中。 |

下一步：完成上述两候选的作者证据收口及其后独立校准；其余 arXiv 主分类差额（优先运行时 `cs.AR/PL/OS/PF`、检索/协作 `cs.IR/MA`）和其他机构来源仍未完成。保留原有三个重要修订及 Video-LLaMA 处置，不重复打开已核证据。未用 Catchup，不签日报 §2/§6。

## 运行时、检索与 FAIR/Seed 定点补查

2026-12-21 +08:00。复用两份已保存 `cs/new` 公告，按每条 Subjects 的**全部**分类标记切片，不只取主分类。两档 `(New, Cross, Replace)` 计数一致：`cs.AR` `(2,1,3)`、`cs.PL` `(0,1,6)`、`cs.OS` `(0,0,0)`、`cs.PF` `(1,0,1)`、`cs.IR` `(11,0,9)`、`cs.MA` `(5,0,2)`；跨类互重不相加。这些是 `cs` 聚合榜切片，不等独立分类站的覆盖。查到目标版别的榜尾 #689；限跨区训练成本、模型管线/编译、RAG 改写与上下文、LLM 协作，不把全部条目送深审。相关受限主题仅记范围外，不展开。

- **继续审的三条：** 两份榜均为 New #16 `2306.03163`、New #135 `2306.03411`、Replace #456 `2206.12839`。v1 的 [#16](https://arxiv.org/abs/2306.03163) / [#135](https://arxiv.org/abs/2306.03411v1) 提交分别是 `06-05 18:17:37Z` / `06-06 05:18:21Z`，公开由 06-07 的 New 证明；[#456 版史](https://arxiv.org/abs/2206.12839)的 v3 提交为 `06-05 18:43:50Z`，只核 06-07 的 Replace。未引入同家族后出论文或同题新日期；[具体确版证据与作者停点](./INDEPENDENT_REVIEW.md#补检作者停点跨云训练faq-和仓库级上下文)。#17/#88 复用已有判断，不重读。#637 只作为非模型训练/推理硬件路径的筛选线索，未深审；#569 的评估/提示修订尚需核版差，不标作排除或已通过。
- **分类独立档：** `cs.PF/new` / `cs.IR/new` 的 Wayback closest（请求 `20230607080000`）分别返 `20230316195639` / `20230604021351`，均窗外；现行 [cs.AR 2023-06 目录](https://arxiv.org/list/cs.AR/2023-06) 是月榜、不能替代公告。本轮不从这些结果签零命中；恢复可用当窗分类/RSS 原快照或具名精确原件，不因时戳缺失重跑两份 `cs` 宽榜。`cs.CV/RO` 的剩余主线与多数机构仍未签。
- **`SRC-META-AI`：** 查 [FAIR Research](https://ai.meta.com/research/)与域名限日的开放模型/表征线索；[I-JEPA 模型/代码公告](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa)署 06-13，[FAIR 论文目录条](https://ai.meta.com/research/publications/self-supervised-learning-from-images-with-a-joint-embedding-predictive-architecture/)署 06-18，均不搬入 06-07。本窗 Wayback closest 返 `20230714141513`，只记窗外回收命中。需要当窗目录、官方订阅或具名原始发布才可续，不签零命中。
- **`SRC-BYTEDANCE-SEED`：** 查 [Research/Blog](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers) 的可见首屏/年份入口及当窗 Wayback closest；当前页面不是同期索引，档案接口没有返回该 URL 的快照。已确认 #396 确版的 ByteDance 作者身份，同一事件不为机构重复计。缺当窗年份结果或历史论文/RSS 记录；仅当前首屏不能排除其他 ByteDance 原件。

#396/#338 的作者合入已[单独回读](./INDEPENDENT_REVIEW.md#合入后回读mega-tts-和迭代翻译)。未修改日报、Books、状态或 Git，未用 Catchup，未访问暂停源；只报告侧证增量，不签整日 §2/§6。

## 独立回读后具名补查

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)解析 1,481 条，按 `pubDate` 筛本窗无条目；结合窗前档和具名条目范围，不代表同期旧 Research 索引全量恢复。
- Replace #569 [LIDA v2](https://arxiv.org/html/2303.02927v2#S4) 到 [v3](https://arxiv.org/html/2303.02927v3#S4)：按必要系统接口、评测和附录提示抽取 §3、§4、Appendices B/C，各节正规化可见文本逐一哈希相等（前 14 位 `9f56971b908696 / cd2eb2e92a49fa / 0d9f59641e8ed6 / 344c80b5be96f0`）。57 个数据集、编译错误率与同一 GPT-4 六维自评都已在 v2；没有新评价人口、指标、对照或提示。本窗不是首次发布，不作为重要修订重收。
- Replace #637 [ChipGPT v2 题摘和版史](https://arxiv.org/abs/2305.14019v2)：面向自然语言规格生成硬件逻辑，与更高效训练/执行模型不同；版差范畴内未见改变本项目的生成执行契约，不因 cs.AR/PL 或 Verilog 字样扩池。只记此版范围。
- Cross #375 [LipVoicer v1](https://arxiv.org/abs/2306.03258v1)及 #408 [Streaming Speech-to-Confusion Network v1](https://arxiv.org/abs/2306.03778v1)题摘分别为语音生成的跨表示引导、流式语音中间候选接口，具实质证据路径。两条均无当窗 `eess.AS/new` 或 `eess/new` HTTP 200 档；依合同日期合证，[#375 同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.03258)登记 `2023-06-07T01:00:34Z`，[#408 同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.03778)登记 `2023-06-07T01:13:04Z`，两者均由 `arxiv.content` 且为 `findable`。#375 06-05 21:20:33Z及 #408 06-02 20:28:14Z 的唯一 v1 提交，分别以 06-06 20:00 EDT、06-05 20:00 EDT 为最早可能公告；#375 界同属北京 06-07，#408 横跨北京 06-06/07，不能只据其后界放入。#408 待直接公告、另一可靠首公开原件或缩紧同版界，不改旧候选日期；#375 按确版审必要跨模态机制和反侧后再交独核，不收录可识别说话人样本。

## eess 原榜恢复与具名处置

2026-12-21T17:52:01+08:00。**替代上一条关于没有 `eess/new` 档、#408 日期未闭的停点。** [CDX 定点查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Feess%2Fnew&from=202306070030&to=202306070230&filter=statuscode%3A200&output=json&limit=18)定位到 [2023-06-07T01:12:57Z 原样回放](https://web.archive.org/web/20230607011257id_/https://arxiv.org/list/eess/new)。页头确写 06-07 公告；两个精确 ID 都在 **New submissions**：eess `item2` = `2306.03258`（`cs` Cross #375），eess `item25` = `2306.03778`（`cs` Cross #408），与 `eess.AS` 主分类版史一致。[06-06T00:51:43Z 边界对照](https://web.archive.org/web/20230606005143id_/https://arxiv.org/list/eess/new)实为 06-06 版，无这两个 ID；只点核这两个 ID，不扫其他日报。这里是 `eess` 聚合主分类证据，未恢复 `eess.AS/new` 单分类档。

- **#375 日期通过：** 06-07 北京日由 06-07 eess New 直接确认，且与 [arXiv 唯一 v1 提交](https://arxiv.org/abs/2306.03258v1) `06-05 21:20:33Z`、[公告日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L28)及 [DataCite 同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.03258) `arxiv.content` / `findable` / `registered=2023-06-07T01:00:34.000Z` 联合给出的北京 `08:00:00–09:00:34` 界一致。不是采用 `created`、精确公布时刻或全球首公开；未审该文机制和实稿，留原作者。
- **#408 日期通过、建议准入：** 06-07 eess New 是直接公告；单用 [DataCite 登记](https://api.datacite.org/dois/10.48550/arXiv.2306.03778)和排程仍跨日，不再用这种组合硬推。只把分段候选接口与二次重排作为可审机制。[确版、对照与作者停点](./INDEPENDENT_REVIEW.md#具名终判与作者停点569637408375)。
- **#569 与 #637 独立排除：** 对读原版后均未见本窗值得重收的增量。不是本窗首发，未进入候选或 Books；必要证据对照见同一[回执](./INDEPENDENT_REVIEW.md#具名终判与作者停点569637408375)。不修改机构回执和主稿。

## 每日机构入口补齐

仍只按北京时间 2023-06-07、UTC `[2023-06-06T16:00:00Z, 2023-06-07T16:00:00Z)`。精确 CDX 过滤 HTTP 200、列 timestamp/original/digest、每键上限 60，Anthropic Research / News、旧 Meta Blog、旧 DeepMind Research、Qwen、DeepSeek、Kimi、Z.ai、ERNIE、MiniMax 的指定原路径均返回空数组，不把空响应等同机构无内容。

- [同窗 Google 目录壳](https://web.archive.org/web/20230607133612id_/https://research.google/pubs/)唯一精确键；它引用的[静态目录 JSON](https://web.archive.org/web/20230608043948id_/https://research.google/static/data/publications-dc8c346ef8db85b99a4824857d9af8cd1714f2be10c79183a745096cbb2526ff.json)实回 06-08 04:39:48Z，完整数组 14,964 项、2023 年 252 项，只有年份字段，无法裁到日。博客两项及停止依据见前段。
- [FAIR 老根精确查询](https://web.archive.org/cdx/search/cdx?url=research.facebook.com%2F&from=20230606160000&to=20230607155959&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=60)四份目录都可读。02:32:06Z、05:15:00Z、06:37:01Z 按含 publications 或 /blog/ 的 href 去重排序为 13 条、SHA-256 前缀 `823120271af4`；[10:40:23Z 快照](https://web.archive.org/web/20230607104023id_/https://research.facebook.com/) 13 条、`98b36e904e8b`，论文卡从立体深度系统换成 [AssemblyHands](https://arxiv.org/abs/2304.12301v1)，四月已有原稿，不以首页换卡作为发布。持久三项分别为 [PAIR 原作者 2022 公告](https://ai.meta.com/blog/building-systems-to-reason-securely-over-private-data/)、[Fast Point Cloud Generation v1](https://arxiv.org/abs/2212.01747v1)两个既有正文，及 [XR few-shot 原文](https://openaccess.thecvf.com/content/CVPR2023W/EVW/papers/Parmar_Fully-Binarized_Distance_Computation_Based_On-Device_Few-Shot_Learning_for_XR_Applications_CVPRW_2023_paper.pdf#page=1)的特定嵌入式原型分类距离，不提供生成模型量化、运行时或基础模型计算的新证据。其它是专门动画、硬盘失效、媒体等，不扩池。仍缺可定日的 FAIR Publications。
- [Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)、[DeepSeek-Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)、[Kimi-K2](https://api.github.com/repos/MoonshotAI/Kimi-K2/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)、[ChatGLM-6B](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)、[ERNIE](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)、[MiniMax-01](https://api.github.com/repos/MiniMax-AI/MiniMax-01/commits?since=2023-06-06T16%3A00%3A00Z&until=2023-06-07T15%3A59%3A59Z)当窗默认分支提交过滤均实际返回空数组，仅关闭已查仓和分支。不能由后来项目线推断同期无机构研究。
- Seed 官方 [year=2023 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)，同请求参数分别指定 `x-tt-locale: US` / `zh-CN`。英文论文 11，中文论文和中英文博客均为 0，四次均无下一页。北京时间 `PublishDate` 最近为 05-25 与 06-13；只覆盖当前可见回填。#396 按日合证的确版已在 arXiv 家族内，不因其缺席现代目录而取消，也不再次计为 Seed 本窗事件。

各未恢复机构须有当窗可定日官方目录、作者发布公告或具名正文才定点重开；跨窗口的期刊卡、模型或可见提交不代签。腾讯暂停，只按用户授权重开。
