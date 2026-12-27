# 2023-07-26 Daily：原榜、来源与首批交接

当日作者：Codex（Kuhn）；只写 07-26 日报和该目录。既有首公开日期不移动。来源窗为北京时间 2023-07-25，即 UTC `[2023-07-24T16:00:00Z, 2023-07-25T16:00:00Z)`，不用 Catchup，不访问暂停源。

## arXiv 原榜与日期夹界

[官方列表的 CDX 指针查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230724160000&to=20230725155959&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200&output=json)与原卡 `/tmp/asd-0725-29-historical/26/cs.cdx`用于找回放，不作正面日期证据。实取六份原始 HTML，检查每个 `dt` 的主 Abstract 链接；分段并记录顺序，指纹按一基榜位、Tab、arXiv ID、LF。

| UTC 捕获 | 原页日签及 New/Cross/Replace | 榜位顺序指纹 |
| --- | --- | --- |
| [07-24 16:02:08](https://web.archive.org/web/20230724160208id_/https://arxiv.org/list/cs/new)、[07-25 00:00:21](https://web.archive.org/web/20230725000021id_/https://arxiv.org/list/cs/new) | Mon, 24 Jul 23；227/38/168，433 唯一 | `34e340113c0eb134fd8a115d160cbaa473310796d284301e1febaf3247651bc0` |
| [01:19:52](https://web.archive.org/web/20230725011952id_/https://arxiv.org/list/cs/new)、[01:35:52](https://web.archive.org/web/20230725013552id_/https://arxiv.org/list/cs/new)、[01:53:10](https://web.archive.org/web/20230725015310id_/https://arxiv.org/list/cs/new)、[15:47:20](https://web.archive.org/web/20230725154720id_/https://arxiv.org/list/cs/new) | Tue, 25 Jul 23；509/67/337，913 唯一 | `282e427e5bcbf18ebf19dada1d3a9016bd3ba7584c15623e5701223f6e6779df` |

首次可见榜期变化能夹在 00:00:21Z 到 01:19:52Z，不能把回放钟当实际发布秒。首批全部在 07-25 榜 New，六份回放中的两份旧榜不含这些 ID；精确 v1 题摘和 PDF 均取得。判断是论文公告事件，不从提交日反推全球首次公开，也不把项目页、代码或后来论文集算第二家族。

[DataCite 辅助登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-07-24T16%3A00%3A00.000Z+TO+2023-07-25T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&fields%5Bdois%5D=titles%2Csubjects%2Cregistered%2Cstate)：实取第一、第二页 1,000 + 234，第二页无下一页，共 1,234 个唯一 DOI。取 `subjectScheme=arXiv` 的分类名末尾精确括号码，与来源清单 12 类相交为 409 个；408 在当期综合榜，唯一榜外是 cs.PF 的 `2307.12875`，题名只关于移动广告到访衡量，按题名出范围。只用作本窗登记切片，不覆盖修订、延期登记或其它学科全集；卡内 eess/stat 指针没有被当作已读榜或来源覆盖。

已按语言模型/ICL/检索与评价、多模态表示/生成/Agent，以及大模型 GPU 训练通信/低精度路径做跨 12 类题名投影。原始计数读到三段末锚 509/576/913。关键词只协助定位；涉及初筛决策的项读完整题摘，安全排除停在题名。尚未完成所有相关题摘与重要修订，不把 913 当逐篇全文任务。

## 首批独立校准与继续点

请对照旧/新榜和当前 [日报 §3](../../26/README.md#3-候选与判断)，核以下 7 个 New 的精确身份、归属和采用命题，并抽查下列不同原因的排除项。分数是作者拟判，证据与 Books 未获签收。下列登记钟是本窗辅助旁证，不是公告秒值。

| 当期榜位 / 作者原件 | 拟收最小差额 / 首个反侧 |
| --- | --- |
| #76 [BLINDER v1](https://arxiv.org/pdf/2307.11922v1)，登记 02:01:21Z | §§4.1–4.3、5–6 区分真实环境状态与送给 LLM actor 的任务条件描述，用状态描述价值选择字段。核全量/人工约定输入、控制回报和输入成本；不把受测任务成功替代观测正确性或通用安全。Ch75。 |
| #180 [Rail-only v1](https://arxiv.org/pdf/2307.12169v1)，02:07:05Z | §§2.2/3.1–3.4 以高通信强度 GPU 组划 HB domain，只按跨组训练流量连 rail。对照批次、并行划分、拓扑/设备数量和理想带宽；先判估算或仿真 vs 实测，不从标题费用外推混合流量或故障条件。Ch36。 |
| #263 [ResShift v1](https://arxiv.org/pdf/2307.12348v1)，02:11:14Z | §§2.1–2.2、Tables 1–2 把残差迁移放进训练轨迹，而不是只对现成模型减少采样步。核 ImageNet-Test 与真实图适配、相同步数与同质量的不同分母。v2 提交时间也在本窗，不先并入 v1 或重记公开修订。Ch24。 |
| #269 [ICL Label Relationships v1](https://arxiv.org/pdf/2307.12375v1)，02:11:52Z | Figs.3–8 拆随机、替换、翻转标签和顺序内翻转，区分示例映射、已学语义与上下文聚合。须看准确率、似然和熵并非同向；不把受测分类模型的反例扩展为 ICL 永远不是学习。Ch8。 |
| #495 [RLCD v1](https://arxiv.org/pdf/2307.12950v1)，02:25:22Z | §§3–5，区别正负条件生成成对响应、以评价器在生成后判对、单侧监督蒸馏。只核一般偏好数据机制及帮助性/故事构思评价，评价器和成对生成的成本单列，不把模型评分当人类偏好真值。Ch31。 |
| #505 [RippleEdits v1](https://arxiv.org/pdf/2307.12976v1)，02:25:58Z | §§3.1/4–5 将同主体、实体别名、组合、多值关系等涉及编辑的预期变化和应保留事实分开；跟踪单笔编辑真正成功时的所测后效。重核 IKE 输入记忆和参数编辑的比较边界，诊断不是自动修复或全局知识一致。Ch66。 |
| #508 [3D-LLM v1](https://arxiv.org/pdf/2307.12981v1)，02:26:06Z | §§4–5/Tables 1–3 区分渲染多视图产出的 3D feature、空间定位以及语言任务监督，先核持出 ScanQA 和持内任务不是同一迁移证据。作者项目页仅用于身份，未证另一个更早公开正文或制品。Ch23。 |

代表性排除：#44 [银行文档 v1](https://arxiv.org/abs/2307.11845v1)全文题摘是用 LayoutXLM 做德国注册文档的局部分类和数据量比较，未给出新多模态架构或通用训练差额；#497 [Alignment Survey v1](https://arxiv.org/abs/2307.12966v1)全文题摘整理数据/SFT/偏好训练/评价，没有新增可用机制、混杂纠正或受控对照；#303/#313/#320/#471/#897 等仅按原标题的范围与安全判断，不扩查摘要或方法。Anthropic 的具日原件另见下节，作为来源效用与贡献不同的负例。

首批已收到[独立回执](FIRST_BATCH_INDEPENDENT.md)，七项已写入日报 §4。其余主题、后批确版及机构边界见下方最新停点。

## 机构已查段

- 以 UTC `from=20230724160000&to=20230725155959`、精确 URL、`statuscode:200`、按 digest 去重查询 [Wayback CDX](https://web.archive.org/cdx/search/cdx)，以下实回空数组：OpenAI Research、Anthropic Research、Google `research.google/pubs`、DeepMind 旧 Publications、FAIR 新/旧两域 Publications、Qwen 官网、DeepSeek 官网、Kimi Platform Blog、智谱 Research、Seed 英文 Research 与论文目录、ERNIE 中文技术 Blog、MiniMax 英文 Blog。这里只核这些键，不猜站内空发布。暂停源未请求。
- OpenAI [RSS](https://openai.com/news/rss.xml)重取 1,487 条有日期项，转北京时间当窗为零，邻项 07-21 15:00 与 07-26 15:00；当窗 [官方产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)却有 ChatGPT Android 在部分地区上架。属于产品可用性，不见训练、推理或部署机制差额。这也直接说明 RSS 空不代当窗全站。
- [Anthropic 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的 `publishedOn` 给出 `2023-07-25T00:00:00-07:00`（北京 15:00），[Frontier model security 原件](https://www.anthropic.com/news/frontier-model-security)可读。其双人授权、时限与供应链溯源是把通用防护要求应用于 AI 关键环境，作者表述处于实施过程中，并无新测量、训练或运行时机制；不随行业提案写 Books。只评价防护建议的证据角色，未展开攻击事项。旧 Research 尚缺同期页。
- [Google 2023-07 月页](https://research.google/blog/2023/07/)实读 07-23 ICML 导览与 07-26 domain adaptation 相邻日期卡，所读段无 07-25 卡。两站出版目录不可由博客日签关闭；会议导览不代每篇公开归属。Meta [Newsroom 窗口 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-24T16:00:00&before=2023-07-25T15:59:59&per_page=100&_fields=link,date_gmt,title)实际 HTTP 200 为空；[Llama 2 作者发布](https://ai.meta.com/blog/llama-2/)标 07-18，不重收，FAIR 同期原件仍需定点查。
- GitHub 实取页面的 `payload.commitsRefRoute.commitGroups`，查询参数 `since=2023-07-24T16:00:00Z&until=2023-07-25T15:59:59Z`，QwenLM/Qwen、DeepSeek-Coder、Moonshot 官网仓、ChatGLM2-6B、PaddlePaddle/ERNIE、MiniMax-01 所查 `main` 均为空。只限该分支和字段，不把提交史、官网旧档或公开事件互相替代。
- Seed [英语 Blog 正确类型](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&page_token=0&count=20&order_desc=true)和[论文筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)均加 `x-tt-locale: US` 与 `Accept-Language: en-US`。成功响应分别 0/11 条、无下一页；所见论文日期无 07-25。现存年筛不是当年站点，更不代其他日报；缺具日技术原件。MiMo [发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)说明最早的开放 MiMo 模型是 2025 年 4 月，只对该模型线判不适用。

## 机构原件续查

- 智谱 [ChatGLM2 总表](https://github.com/zai-org/ChatGLM2-6B)列 07-25，而 [CodeGeeX 首代仓补记](https://github.com/zai-org/CodeGeeX)列 07-24；不能用没有时区的 README 标签选一边。仓 ID `669882047` 的 [GH Archive 07-25 01Z](https://data.gharchive.org/2023-07-25-1.json.gz)实际含 `PublicEvent 30643710663`、`2023-07-25T01:36:41Z`（北京 09:36），同小时也有公开关注事件，不把该秒写成全球首发；[09Z 原流](https://data.gharchive.org/2023-07-25-9.json.gz)的 public `PushEvent 30652378411` 于 `09:45:25Z` 更新 main 到 [956a7c3](https://github.com/zai-org/CodeGeeX2/commit/956a7c3c5f5433f7ca835b8eaa7d3c6e7d25788a)，已实际读取[该 SHA 的英文 README](https://raw.githubusercontent.com/zai-org/CodeGeeX2/956a7c3c5f5433f7ca835b8eaa7d3c6e7d25788a/README_EN.md)。[07-26 02:27:01Z 原始仓回放](https://web.archive.org/web/20230726022701id_/https://github.com/THUDM/CodeGeeX2)给出同仓 ID、同发布正文，作为不同原件旁证，不用回放钟改本窗。Hugging Face 提交日志和 WeChat 访问校验不能给权重或作者发帖首公开时刻；只采用上述公开仓事件和确版公开技术内容。当前主支表已经变化，不覆盖 07-25 版本。
- Google [07-22 Publications](https://web.archive.org/web/20230722122652id_/https://research.google/pubs)与 [07-28 Publications](https://web.archive.org/web/20230728084012id_/https://research.google/pubs)实际返回同样大小、同样的列表入口/少量示例链接，未取得可切分 07-25 的研究索引。[DeepMind 07-22 原 Publications](https://web.archive.org/web/20230722084954id_/https://www.deepmind.com/research/publications)可取，25 张静态条目最晚 05-29；[DeepMind ICML 导览](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)标 07-20，Google 的导览为 07-23，不能调至 07-25。Blog 和旧静态页面均不是全集。
- 对 Anthropic Research、FAIR 新/旧 Publications、百度旧 Research Blog、MiniMax 中文 Blog、Seed 英语 Blog 精确年筛展开到相邻 07-18～07-31 的单键 CDX，返回的索引仍为空；不把这批空索引当作 07-25 机构没有发布。与当日现可核的官方新闻、发行文件、作者原件和仓片分别记账。MiniMax 的 [公司披露第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)只给 2023 年月级产品里程碑；不将任何月份摊给本窗。
- 历史目录待恢复的条件：针对 07-25 的可定日官方/作者技术正文或实际可分日的同期目录；CodeGeeX2 权重事件另需可证明该制品公开的同期模型卡/制品公告，不反推仓日期。已读取的现代年筛、新闻窗与期边旧档均不证明无遗漏。暂停项仍等待用户授权。

## 后批确版与停止边界

- #95、#389、#418、#504、#514 的精确 v1 与 #790 的 v3/v4 已读必要证据，见[报告 §4](../../26/README.md#4-证据与知识整合)。#514 同期 eess 原榜 New #2、cs Cross #514 只算一次；DataCite 的 findable v1 登记为 01:58:20Z，而非公告钟。#790 只采 v4 指令训练扩大后新增的 MMBench 分项和反侧，原 IPN 机制不重新收。
- #465、#111、#502、#316 的本窗 v1 和 CodeGeeX2 确版发布证据已写 [§4](../../26/README.md#4-证据与知识整合)，已纳入[后批独立证据核验](FOLLOW_ON_INDEPENDENT.md)，不替代整日来源验收。#23 [Extractive–Abstractive Axis](https://arxiv.org/abs/2307.11779v1)只有评价轴与未来数据/指标建议，无受控新对照。#211 [MARS](https://arxiv.org/pdf/2307.12234v1)原件 §V 的设计探索以 CNN 和 ResNet 系为负载，ASTRA-Sim 所得延迟不是本项目基础模型训练/服务的实测核；不迁其营销速度。#100 [Sparse then Prune](https://arxiv.org/pdf/2307.11988v1)核固定分类 ViT 的稀疏位置/剪枝对照，复用既有稀疏正则和剪枝，没有新的可执行稀疏布局或隔离出的系统条件，不将参数/FLOP 改为延迟结论。
- #893 [TokenFlow v1](https://arxiv.org/pdf/2307.10373v1)→[v2](https://arxiv.org/pdf/2307.10373v2)只补资助与致谢和排版，扩散特征传播和 GEN-1 对照已在 v1。#900 [Invalid Logic v1](https://arxiv.org/pdf/2307.10573v1)→[v2](https://arxiv.org/pdf/2307.10573v2)澄清两类 prompt 无逐例调参，未更换数据或增加对照；保留该核对，不再重收旧结论。#908 [Knowledge Boundary v1](https://arxiv.org/pdf/2307.11019v1)→[v2](https://arxiv.org/pdf/2307.11019v2)补图指标说明和采样/可忽略文档的文字口径；Table 4 四档相关度及低质量文档反退方向与 v1 一致，不重收机制。#813 [ITI v2](https://arxiv.org/pdf/2306.03341v2)→[v3](https://arxiv.org/pdf/2306.03341v3)增加可把固定向量折进 bias 的实现说明，但加向量及其 bias 等价关系在 v2 §3.3 已有；v3 不提供新部署实证，Tables 1/3 的测量口径和可采用反侧无新结果。
- #263 [ResShift v2](https://arxiv.org/pdf/2307.12348v2)只见相关图像版式/标注变化，Tables 1–2 反侧不变；v2 提交钟不决定公开日，不影响 v1 New。首批 ResShift/RLCD/rail-only 的反侧已按独立回执写进正文；rail-only 的 Ch36 单段已在[独立 PRE](RAIL_ONLY_PRE_INDEPENDENT.md)批准后落盘，[实际 POST](RAIL_ONLY_POST_INDEPENDENT.md)已通过；未改相邻正文。
- #6 [EmotionPrompt v1](https://arxiv.org/pdf/2307.11760v1) §§3–4 的对比是原提示与 Zero-shot-CoT 等，词语归因仍不能隔离情感语义、一般提示修饰和附加文本的贡献；不采“情感理解”或新模型机制。对照 [v2](https://arxiv.org/pdf/2307.11760v2) 的可提取差异为措辞/排版，未见新对照，且提交记录不等本窗公开修订。#18 [AutoAlign v1](https://arxiv.org/abs/2307.11772v1)只用现成 LLM 辅助谓词近邻，再以 TransE/属性做特定异构知识图配准；题摘未给可采用的模型训练或 RAG 读写证据，不泛化领域效果。
- 末批新增：[报告 §4](../../26/README.md#4-证据与知识整合) #503 只采主题/情感的模型标注聚合及最佳单模型反侧；#678 [DSNO v2](https://arxiv.org/pdf/2211.13449v2)→[v3](https://arxiv.org/pdf/2211.13449v3) 的 LPIPS 训练目标对照和新质量点单独采用，不重收 Fourier 时间求解和单模型求值；#904 [BoxDiff v1](https://arxiv.org/pdf/2307.10816v1)→[v2](https://arxiv.org/pdf/2307.10816v2) 仅采用新增同 GLIGEN 底座 FP16 叠加对照。#316 [TF-ICON v2](https://arxiv.org/pdf/2307.12493v2) 与 v1 的可提取正文只有机构名称补全，无新机制；不以提交时刻判发布。
- 最终作者停止点：原榜 New/Cross/Replace 分别读到 509/576/913 末锚，针对注册 12 个分类投影复查训练和并行、低精度、ICL/后训练、视觉语言、扩散、三维/语音、检索、Agent 和评估，辅以协议/主题同义词、原始说明、具名版本和两页登记补集。#514 eess 主榜仅定点补原件，不等 eess/stat 全扫。21 个家族的采用范围与否决理由已写入作者稿；首批 7 项与后批 14 项各有独立回执。#389 已按 v1 Table 4 将 32 句改为所选工作点，表中实测到 128 句；不设硬上限。Ch36 实际 POST 已通过。仅待来源、代表性排除与停止边界的独立读回，以及非作者签日报 §6；已隔离的原始目录缺口不贡献覆盖或正面证据。
