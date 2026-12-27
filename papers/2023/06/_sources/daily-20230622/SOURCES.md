# 2023-06-22 Daily：来源与首批校准交接

作者工作范围仅 06-22 [日报](../../22/README.md)及本记录，窗口北京时间 2023-06-21，UTC `[2023-06-20T16:00:00Z, 2023-06-21T16:00:00Z)`。启动做文件/游标去重：未见日报或同日来源目录。本文件不是独立签署。不查 Catchup，不恢复腾讯，不写共享文件。

## 同期 arXiv 公告

实取 [CDX 窗口](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230620160000&to=20230621155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&output=json)、[06-21 02:42:36Z](https://web.archive.org/web/20230621024236id_/https://arxiv.org/list/cs/new)及[06-21 15:44:02Z](https://web.archive.org/web/20230621154402id_/https://arxiv.org/list/cs/new)官方原榜回放。两版各 2,526,506 bytes，三段都标 `Wed, 21 Jun 23`；New #1–682、Cross #683–813、Replace #814–1299。只解析各 `<dt>` 的主 /abs/，不计说明链接；各得 1,299 个唯一 ID，逐行「序号、Tab、ID、LF」的 SHA-256 同为 `6b58405f8089f6ff8916fd19cd9794c44685d6f2bab82f18ff4b973e505864c7`。公告日与回放时间分开，不把列表规模视为候选或覆盖。

续跑取回 [02:42:36Z 公告原件](ARXIV_CS_NEW_20230621024236.html.gz)，重算编号、身份和顺序哈希与上文一致。该 gzip 保存公告 HTML，不是论文正文，也不补成独立分类页面。

## 首批校准交接

四个 New 的榜位和精确 v1 来自同期公告及各自 arXiv 版本历史。下列提交字段只用来绑定版本；公开日为榜所证 06-21，不从提交字段推导。

| 榜位 | v1 提交字段（UTC） | 可独立校准的准入判断 |
| --- | --- | --- |
| #81 [2306.10165v1](https://arxiv.org/abs/2306.10165v1) | 06-16 20:07:38 | 不是只报告更高分：同一目标的近似估值换代理表示有具体反侧，支持用廉价代理选集但不验普遍目标价值。确版 §§3–4、Tables 1–2 与 App. A；[正式 ACL](https://aclanthology.org/2023.acl-srw.37/)为后续七月，不作本次日期依据。 |
| #221 [2306.10512v1](https://arxiv.org/abs/2306.10512v1) | 06-18 09:54:33 | 改变的是逐题支出和可比量尺，不是新增排行榜。对 §3 / Fig. 5、7、8 校验真实判题与合成真值分离；后续 v2 不填进来。 |
| #547 [2306.11363v1](https://arxiv.org/abs/2306.11363v1) | 06-20 08:02:59 | 预训能跳过不可见块但最终仍须密集全图；核 §§3.3/4.2/4.3、Table 2 和 Fig. 7。阶段时间与印刷总成本判断冲突属明确反侧，保留候选而不采摘要的全程宣传。 |
| #668 [2306.11695v1](https://arxiv.org/abs/2306.11695v1) | 06-20 17:18:20 | 没有可负担的重构预算时，比较同输出行活跃度排序而非盲剪；保 §§3–5、Tables 2–6 的较弱 2:4 与图像架构反侧，区分离线制备与消费。 |

排除校准样本：

- #16 `2306.10037`：仅同期榜题名足以判断是教育使用的法律/伦理主题，非模型评估或运行设计；不读正文，不讨论法律结论。
- #109 [2306.10249v1](https://arxiv.org/abs/2306.10249v1)：已读完整 v1 题摘，列电信 LLM 机会、远景与部署挑战，未提出可核的校准、运行或接口差额；不是因为标题有 Telecom 就排除。
- #422 [2306.11029v1](https://arxiv.org/abs/2306.11029v1)：已读 v1 题摘。真正改动是把异质遥感框/掩码转换成训练数据并扩大该域，再验域内检索及计数；未给支持通用 VLM 训练接口/跨域选择变化的对照。按现行范围排除该域结果，不否认该域的工程贡献。
- 另见机构两条已公开家族；不把 Meta 目录日期当平台新论文。越界题录不进入技术审阅或核验样本。

## Wanda Books 提案（未写）

以下为 PRE 当时的原拟稿；实际写入与独立通过见[写后回执](FIRST_BATCH_REVIEW.md#wanda-实际写后通过)，不再等待 Wanda PRE/POST。

唯一 owner `INFER-TENSORRT-LLM` Ch49。现存「选择可执行稀疏 pattern 之前，局部剪枝目标本身也需要明确」与「选好importance公式以后」已分评分目标、竞争池和执行，后文也提 Wanda，但已点查附近未独立说明它怎样用单列统计与每行配额避开保留权重重构，可在「选好importance公式以后」既有段前补一短段；不用改第二章。

原 PRE 文本：「当重构预算有限，可先用校准输入的列范数校正纯幅度：[Wanda v1](https://arxiv.org/html/2306.11695v1#S3)在同一输出行内按权重绝对值乘输入列的 L2 范数排序，按配额将低分权重置零，保留值不重构；后层用已剪前层的激活估计自己的列统计。N:M 仍要在该行的连续小组里竞争。校准人口与分组共同决定结果：同输出行纯幅度在所测 LLaMA-7B 仍较差，2:4 却不一律赢重构对照。应分别验校准前向与制备、冻结 mask 的质量、实际稀疏格式和目标 kernel；不合时保留较保守稀疏率、重构方案或 dense，不由剪枝计时推导部署加速。」

## 发现范围与下一批

首轮从实际同期三段按主题取题名，涵盖 language/foundation/ICL、训练与数据筛选、图文/视频/扩散、GPU/编译与权重稀疏、RAG/工具；没有逐条读 1,299 个摘要。剩余优先串：New #82/#159/#161/#187/#298/#369/#398/#485/#497/#506/#565/#672/#674/#682，Cross 先核多模态/系统/检索相关 #683–813 的具体首公开，Replace 先定点 #951/#973/#997/#1032/#1053/#1080/#1125/#1127/#1163/#1206/#1222/#1227，核实际父子或更早公开说明，不把榜段加入未关闭队列。另按注册 12 分类检查各主题同义词和漏项；相应覆盖与机构当前未验。

## 机构实际进度

- OpenAI：取官方 RSS 并用原 `pubDate` 解析 1,481 条；没有窗口内条目。相邻为 06-13 07:00 UTC 功能公告和 06-28 07:00 UTC 机构公告；仅限当前 RSS 可见记录，下一步是 Research 同期存档。
- Google：年度 Blog 六月第一页同时见 06-22 SoundStorm、06-21 [Euphonia / USM 文章](https://research.google/blog/responsible-ai-at-google-research-ai-for-social-good/)、06-21 量子文章、06-18 CVPR，已夹住本窗；量子条目按题目排除，Euphonia 只核良性 ASR 泛化和组间 WER 的量尺，不读个体录音。DeepMind News 第 11 页有五张六月卡，需要对原件逐张确认原日。原榜 New #674 [RoboCat v1](https://arxiv.org/abs/2306.11706v1)属本窗 arXiv 公告，但[作者公开页](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)已有标 06-20 的同项目及论文链接，结构化字段为日期序列化。精确 CDX 首个旧站是 06-20 16:09:41Z，晚于 BJT 日边界 9 分 41 秒，不能用捕获反推较早或较晚首发。待核早期可见证明与同正文身份，本次不先重收。
- Meta：Newsroom 查询空指该 API 的日期切片。06-21 [SS-ORL 官方题录](https://ai.meta.com/research/publications/semi-supervised-offline-reinforcement-learning-with-action-free-trajectories/)的 action-free 离线训练与 [2022 年已有 v1](https://arxiv.org/abs/2210.06518v1)相同核心家族，v3 提交在 06-22 16:12:20Z，不把题录回填为新修订。[组合评估机构条目](https://ai.meta.com/people/adina-williams)的状态转导器、transition coverage 已见 [2022 v1](https://arxiv.org/abs/2208.08195v1)及[2022 COLING 正文](https://aclanthology.org/2022.coling-1.525/)，不重复评分。FAIR 2023 的完整目录入口未闭。

## 续跑来源核对

检查于 2026-12-22（UTC+08:00）。Wayback 精确 URL 查询用 `from=20230620160000`、`to=20230621155959`、`filter=statuscode:200`、`fl=timestamp,original`，不把返回空数组当作当日零发布。

- **OpenAI**：除先前 RSS，读取现行 [Research index](https://openai.com/research/index/) 并尝试 `page=20/25/30/35/40/45/50`，均显示同段 2026-12-21～11-24；旧 `openai.com/research/` 当窗 CDX HTTP 200 空。日期区间内的当前 Research 目录仍缺，接受同期历史分页、快照或直接可定日的官方研究正文。
- **Anthropic**：实取[旧 News 存档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)，解压后读到 [06-13](https://www.anthropic.com/news/charting-a-path-to-ai-accountability) 与 [06-29](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models) 相邻两卡及对应结构化日期；未见 06-21。此为存档 News 检查，不称抓到了 06-21 当天快照。
- **Google / Meta**：现行 [Google Publications](https://research.google/pubs/) 与 [Meta Research](https://ai.meta.com/research/) 可取，但未给日级旧目录；CDX 对 `research.google/pubs/`、`deepmind.com/research/`、`ai.meta.com/research/` 返回 HTTP 200 空，旧 `ai.facebook.com/research/` TLS 失败。两条 FAIR 回绑已关闭；剩余仅以可日切旧目录或具名作者原文恢复。RoboCat 官方 06-20 作者稿及稿件差额已经由 [06-21 的 §4](../../21/README.md#4-证据与知识整合)处理。作为可见性的独立旁证，[同期公开链接记录](https://hacker-news.firebaseio.com/v0/item/36406139.json)的 `time=1687277252` 为 06-20 16:07:32Z，只给旧作者 URL 一个可见上界，已晚于本窗起点 7m32s；并不改写作者日期、证明 PDF 此前匿名可下载，或把次日 arXiv 载体变成另一项贡献。New #674 不重计；若得到确切的另版中心主张或对照变化，再只重开该差异。
- **Qwen / DeepSeek / Moonshot / Z.ai**：各注册主入口现页不提供可读的目标日历史档，精确 CDX HTTP 200、空数组。Qwen 作者仓[版本表](https://github.com/QwenLM/Qwen)只证 Qwen-7B/Chat 在 08-03；[DeepSeek Transparency](https://www.deepseek.com/en/transparency/) 是当前主要模型表，不向前补全。重开需各自旧目录、精确有日的作者发行物或论文，不用这些后来的产品记录宣布当日无发布。
- **Seed**：[英文论文年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)，`x-tt-locale: US`，offset 0 返回 10 条及 token 10，offset 10 返回 1 条且 `has_more=false`，主动查 11 无条目；不加 locale 的 0/10/11 全为空，不能拿来否定前者。北京时间 06-13（ID 15，PolyVoice）/08-28（ID 29，MagicEdit）两卡夹住窗口。[旧回放](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=) 解压实返相同 11 个 ID，末页却声明 `total=12`。具体缺口是未给第 12 个实体；需列出它的旧官方响应或该实体的作者、ID、日期，不将计数差补成零或候选。
- **ERNIE / MiniMax**：当窗精确 CDX 两入口本轮 TLS 失败；需同期技术档或具名作者原文。MiniMax 的[发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只把海外 Talkie App 定到 2023-06，不给技术正文、日或本日候选。
- **MiMo**：[发行人 2025Q1 披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)列首个开放推理 MiMo 为 2025-04；判定只覆盖注册的 MiMo 产品线，不推断小米所有 AI 研究。腾讯维持暂停，未访问。

定点补检停止：

- [DeepMind News 第 11 页](https://deepmind.google/blog/page/11/)五张六月卡回到作者正文：RoboCat 06-20、[YouTube](https://deepmind.google/blog/youtube-enhancing-the-user-experience/) 06-16、[Google Cloud](https://deepmind.google/blog/google-cloud-driving-digital-transformation/) 06-14、[系统优化](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/) 06-12、[AlphaDev](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms/) 06-07；上下是 7 月及 5 月卡。Publications 的当前页面虽能切 2023 年（830 条），日期粒度显示为年，不把整年逐条当当日待办。已完成博客切片，Publications 仍是独立覆盖缺口。
- 公开作者仓的默认分支 `commits?since=2023-06-20T16:00:00Z&until=2023-06-21T15:59:59Z&per_page=30`，DeepSeek-Coder、Kimi-K2、ChatGLM-6B、MiniMax-01 的 `main`、PaddlePaddle/ERNIE 的 `release/v1.5` 均为 HTTP 200 空数组。空只限分支和端点，不是当日开源/作者站发布的排除。Seed 英文/中文博客年筛 `article_type=2`、locale US/CN、offset 0 均 `total=0`、空 token。
- [微软研究正式发布正文](https://www.microsoft.com/en-us/research/blog/deepspeed-zero-a-leap-in-speed-for-llm-and-chat-model-training-with-4x-less-communication/)区分当时宣布可取的 LLM 训练版与尚待发布的 DeepSpeed-Chat 支持；不将正文中的 RLHF 阶段实验当即日可用产品。与 arXiv New #98 同家族，仅定点读发布与正文，不扫描周更来源。

## arXiv 续跑筛选与定日

复跑只投影 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的 primary/secondary 标签，综合榜 1,299 个身份中得 New 522、Cross 91、Replace 360 个标题索引。先按语言模型、预训练和适配、推理/工具/校准、扩散/跨模态/物理行动、GPU/集体通信/内存、压缩/路由、检索/向量索引及同义词作主题线索（标题初投影 151/19/88），再用 `collective, train, representation, token, vocabulary, memory, retrieval, distill, planning, hardware` 等标题补检；例如 #98 ZeRO++、#244 DropCompute、#619 query distillation、#628 HomeRobot 不是由第一轮标题词命中获得。粗投影不是题摘审阅、候选或逐项任务。精确 CDX `arxiv.org/list/<class>/new` 在上述同窗内对 12 类均返回 HTTP 200 空；故以有内容的同时期综合榜做注册主题补检，独立分类档不可由空响应证明无事件。

### Cross 的首公开

以官方同期日历的[生效版本](https://github.com/arXiv/arxiv-docs/blob/5d5a52ed02cbb4ab5b41286936d12bbbeb42c689/source/help/availability.md#L17-L40)核 06-19（纽约）停发。下列三个 v1 都在 06-20 14:00 EDT 截止之前，且前一期提交截止后；最早界为 06-21 00:00Z（北京时间 08:00）。逐一查同 DOI：登记主体 `arxiv.content`、状态 `findable`，最晚界如下。整个包络在北京时间 06-21；登记字段不是公告秒值，Cross 行本身也不证明其他渠道不存在。

| 榜位 | 官方 v1 唯一提交 UTC | DataCite registered UTC | 处置 |
| --- | --- | --- | --- |
| #729 [2306.10563v1](https://arxiv.org/abs/2306.10563v1) | 06-18 13:53:34 | [06-21 01:50:27](https://api.datacite.org/dois/10.48550/arXiv.2306.10563) | 入选；§4 分开视觉到音频特征的传递和合成／未见噪声基线。 |
| #731 [2306.10567v1](https://arxiv.org/abs/2306.10567v1) | 06-18 14:02:20 | [06-21 01:50:33](https://api.datacite.org/dois/10.48550/arXiv.2306.10567) | 入选；§4 分开帧级共享表示相对只做句级融合的增量，不和 #729 合并计数。 |
| #783 [2306.11371v1](https://arxiv.org/abs/2306.11371v1) | 06-20 08:27:42 | [06-21 02:09:44](https://api.datacite.org/dois/10.48550/arXiv.2306.11371) | 与管理备注指向的 [2305.15937v1](https://arxiv.org/abs/2305.15937v1)同家族；仅收确版新增的 §VI Yorùbá 实验和跨语预训练对照。 |

### 代表性续跑排除

- #159 [LLMVA-GEBC](https://arxiv.org/abs/2306.10354v1)：完整题摘；冻结视觉和语言端，训练 Q-former 接现成边界任务，单赛榜未给改变适配选择的对照。#187 [Image Harmonization](https://arxiv.org/abs/2306.10441v1)：完整题摘；把现有扩散 guidance 套到合成照明一致化，未提出新选择或明确的失效边界。
- #298 [Jamp](https://arxiv.org/abs/2306.10727v1)：完整题摘并点查模板分割与误差，现有证据只给特定日语时态现象的 NLI 探针，不支持通用题库量尺或交付变化。#596 [KGPLM 回顾](https://arxiv.org/abs/2306.11489v1)读题摘：已有方法回顾和研究建议，未给具名实现／比较。#618 [Event Stream GPT](https://arxiv.org/html/2306.11547v1)读摘要与 §4–6：有连续就诊流的预处理和 intra-event schema，未验迁移至本项目的模型执行或训练流水线；仅临床用例不作为通用机制。
- #687 [Diffusion-Conductor](https://arxiv.org/abs/2306.10065v1)读完整题摘：已知两阶段 DDIM、随机掩蔽和几何正则的指挥动作方案，只支持域内动作指标；日期不决定处置。#804 是将模型用于天文假设的领域应用，标题足以排除。#674 依前日已审同家族，不重复计入；现榜见上述版本身份。

### 具名 Replace 版本差额

按同期 Replace 位置与官方 [abs] 版本历史绑定分批查阅。只在确有差额疑问时比对父版，图题变化本身不算最终判断。

- **只收确版差额**：#951 [2210.11633v3](https://arxiv.org/html/2210.11633v3#S4.SS1) Fig. 6 配置纠正与结构条件；#973 [2211.11743v3](https://arxiv.org/html/2211.11743v3#A2.SS3) 新增单图 GAN 与消融；#997 [2212.04488v2](https://arxiv.org/html/2212.04488v2#A1) 新增 CustomConcept101；#1032 [2301.11706v3](https://arxiv.org/html/2301.11706v3#S6) 新增 FFHQ 和预算分层；#1053 [2302.05698v3](https://arxiv.org/html/2302.05698v3#A1) 新增 Table 8；#1163 [2305.07895v4](https://arxiv.org/html/2305.07895v4#S2) 新增 CAR-A 与无语义对照，旧 IAM/ReCTS 见 [06-10](../../10/README.md#4-证据与知识整合)；#1222 [2306.00974v3](https://arxiv.org/html/2306.00974v3#A2.SS2) 新增局部变形观察。具体边界均在 §4，不重列旧版本。
- **#1086** [2303.06182v2](https://arxiv.org/pdf/2303.06182v2)：同 ID 的 HTML 转换取到 ASPLOS 投稿模板；PDF 实读为 12 页 MoE 技术稿。用 PDF §V Figure 9 和 v1 对照取新增 throughput 口径，不以错误转码判撤回。
- **不重列的具名 Replace**：#1080 [v1](https://arxiv.org/html/2303.05511v1#S4)/[v2](https://arxiv.org/html/2303.05511v2#S4)，Table 2–3 的 0.13s 与不同协议的蒸馏对照父版已有；A100-days 细数移出标题并披露，但没有统一训练预算证明，现有限时对照不重收。#1125 [2304.07919v2](https://arxiv.org/html/2304.07919v2#S4)，父子主要对照、消融表与具体方法无该次有影响变化。#1127 [2304.08587v3 PDF](https://arxiv.org/pdf/2304.08587v3)，与 v2 的 6 页确版 PDF 比预条件、失败重规划、已披露评价数值；可见变化主要为文献段和重新排版，不重计已有视觉执行闭环。#1206 [2305.18723v3](https://arxiv.org/html/2305.18723v3#S4)，父版 [v2](https://arxiv.org/html/2305.18723v2#S4) 到 v3 的表格数据一致，Fig. 9 改成所提方法的样图展示，不另作为量化性能证据。#1227 [2306.02207v2](https://arxiv.org/html/2306.02207v2#S5) 更新呈现和案例，移除续写表中 `Original + ASR` 诊断行，原三任务仍无新的匹配比较足以改变 v1 的排除；不得把删行当能力提升。#1297 [2306.09896v2](https://arxiv.org/html/2306.09896v2#S4)，与确切 v1 抽核主要结果和预算表为同组证据，不重复入选，不把当前较后版反投到本窗。

## 五个 Books 差额（作者 PRE 准备，只读）

本节保留 PRE 当时的章节比较；实际落点与写后状态以日报 §4／§6 为准。Ch66 留给 07-15 的 Kuhn，未写入；Ch22 局部写入已交接，不占用 06-27 的后续 PRE。

| Owner、定位 | 已读的现成论点 | 独立 PRE 只需检验的差额 |
| --- | --- | --- |
| `TRAIN-ZERO` [Ch39 ZeRO++](../../../../../books/part-04-training-system/39-zero.md#zero-移动-communication-瓶颈) | 已写分片把瓶颈移到 collective、量化/跨节点条件及 Frontier ZeRO-topo 具体例；Ch41 已写运行栈旋钮及后续尾片一致性。 | 在 Ch39 通信压缩成本段后，至多一段：前向参数用按块量化发送，反向从次级参数分片收集，梯度低位分层交换、在中间恢复精度归约。分别绑定传输字节、额外驻留、量化/归约数值；Table 2 不替 Table 5 收敛，反侧时保原 collective。不是 Ch41 再解释一遍。 |
| `TRAIN-DISTRIBUTED-TRAINING` [Ch36 Straggler](../../../../../books/part-04-training-system/36-distributed-training.md#straggler-与同步放大) | 同步最慢者、不同 batch 但不改结果的 BLS 重叠、预先异构分配的 Cephalo 有权重分母；这些没用步内时间来决定样本进不进本次提交。 | Ch36 实际段已据独立 POST 纠正：各 rank 仍同步归约完整微批，[Algorithm 1](https://arxiv.org/html/2306.10598v1#alg1)累加每项梯度除以计划微批数 M；[App. A.2](https://arxiv.org/html/2306.10598v1#A1.SS2)的实处理量分母为另测修正，需每步同步全局计数。两种口径都不消除 input-dependent 掉样偏差；验实处理吞吐、质量和全程耗时，回退完整累积。更正仅替该段，待独立读回。 |
| `MODEL-LONG-CONTEXT` [Ch22 Hybrid](../../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) | Hybrid 开头已有背景状态与显式局部读取的分工；Conditional Attention 已有按 prompt/层、head 和静态 relay，但不是对活跃 token 流定义窗口。 | 在 Hybrid 开头的分工后，至多一段：SSM 表示驱动逐 token 选开注意力，把选中的位置按原序压紧后保有限近期活跃项；窗口按「触发次数」而非「原 token 步」计，相邻活跃项能相隔很远，但漏选位置没有精确可寻址历史。计 routed packing、状态与实际内核费用，保显式注意力或静态窗口分支。 |
| `PLATFORM-EVALUATION-SYSTEM` [Ch66 Miscoverage](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#miscoverage-要拆成-sampling-failure-与-selection-failure) | 同页的完整随机 LTT、Structured Prediction Set 和 Miscoverage 都已解释总体风险、返回结构与条件选择，参考列表也已有 CLM。 | 只在未来锁解除后核是否有必要追加一句历史证据：直接**交付集合**时，联合校准采样停止与候选筛除，损失是集合没有一个满足预声明标签的答案；集合覆盖并不验证集合中每项或任何单项选择。不另写校准基础或另一节；若本句已落在实际邻段则记已有覆盖。 |
| `MODEL-SAMPLING` [Ch20 约束输出](../../../../../books/part-02-model/20-sampling.md#约束输出合法前缀完整序列与内容正确) | 已有静态语言、词法 mask、分数型动态支持、Trie/PDA 预算和最终语义；尚未在本节看到「由洁净工作区语言服务按需产出可用符号」。Ch76 的语言服务检索是补提示和诊断，不是 token 支持。 | 只限普通 Java 自动补全：编辑前缀触发静态分析，受工作区、依赖、前缀的同一版本约束，已知的成员集合只限制该标识符。分析失败/空集合要卸载该约束或显式停止，最终编译与行为正确分开验收；不涉及利用漏洞、绕过或任何攻击流程。是否值得插入一段由独立 PRE 决定。 |

另查 FANNS 的 [Ch76](../../../../../books/part-07-agent/76-rag.md)正文已经要求在同 recall 下报告驻留、传输、QPS 和尾延迟，且独立计分片合并代价；不建议为一组固定 FPGA/V100 的数字额外写章，保留为报告中的历史案例。

## 作者停止与最小独核范围

- **arXiv 首批指名的尾部已处理。** New #82 / [2306.10169v1](https://arxiv.org/abs/2306.10169v1) 与 [CVF 2023 正文](https://openaccess.thecvf.com/content/CVPR2023/papers/Yeh_Meta-Personalizing_Vision-Language_Models_To_Find_Named_Instances_in_Video_CVPR_2023_paper.pdf) 同家族。实取[同期保存的 05-22 09:49:12Z 完整 PDF](https://web.archive.org/web/20230522094912id_/https://openaccess.thecvf.com/content/CVPR2023/papers/Yeh_Meta-Personalizing_Vision-Language_Models_To_Find_Named_Instances_in_Video_CVPR_2023_paper.pdf)，HTTP 200、5,567,588 bytes，已含实例嵌入、无监督定位准备与双基准，故即使不知道最初公开秒值，也确认早于本窗；不以 [Adobe 的 06-21 汇总](https://research.adobe.com/news/adobe-research-at-cvpr-2023/)重计。#159/#187/#298 已排；#161/#369/#398/#485/#497/#506/#565/#672/#682 见 §3–4；#674 是前日报作者稿同家族，不重收。Cross #729/#731/#783、本节上方的 14 个具名 Replace 均已有处置；不把「没有独立分类回放」当作没有分类事件。
- **排除抽核可新增以下分层样本。** 机制题 #94 [STA](https://arxiv.org/html/2306.10196v1#S3) 给执行语义和一个 choice runner，但没有与已有约束解码的同接口对照或被实测的可靠性差额；不由新 DSL 自称首个证明。#667 [GPU First](https://arxiv.org/pdf/2306.11686v1) PDF §§2–5 的宿主调用与编译设计确有独立价值，作者测对象仍是 legacy CPU/HPC 微基准，未给模型算子边界或训练/推理 plan 的区别性证据，按本项目范围排除而非称通用编译没有价值。#671 [GenPlot](https://arxiv.org/html/2306.11699v1#S3) 的可扩量图表生成没有下游训练或合成规模／质量受控比较，不把可生成数量当贡献。#603 [TrustGPT](https://arxiv.org/abs/2306.11507v1) 读题摘，只给三类模板化测量，无新增已验证的可靠性交互或基线；不采攻击或复现过程。有安全信号的 #670 改为只采用良性 OOD/拒答切片；#1175 [2305.10847](https://arxiv.org/abs/2305.10847) 只保既知类型与本次不采用的范围，不能用于通过、复现或外推防御。审计时同时抽核版本错转 #1086、诊断行被删 #1227 以及机构题录回绑，不由签 New 样本替这些例外。
- **最小来源独核包**：① [同期综合榜](ARXIV_CS_NEW_20230621024236.html.gz) 只需抽对编号、三段切点和主题投影（跨语、系统、多模态、检索各举一），如 #98/#244 的同义标题补检；回读 Cross #729/#731/#783 的确版与公开日包络。② 抽查博客/旧档现有的相邻条目（Anthropic 06-13/29，Google Research/DeepMind 的相邻与 Euphonia）、#82 的五月 CVF 正文、Seed 末页 11/12 的差，不要求重扫各站。③ 检查 §2 对不可定日的旧目录、Seed 第 12 项及暂停的状态，确认为外部保留而非零命中。其余以 §3–4 精确版本和上一节表内材料独核未签的候选、修订以及分层排除；这一作者停止说明本身不是签署，也不宣称所有网站、全部学科或全球首公开无遗漏。

本窗之外只留真有原件的归属线索：#82 此前 05-22 已可见，不生成旧日；#674 保留 06-21 日报的 06-20 作者事件，此处不移日。其余机构缺口的可接受替代材料见[续跑来源核对](#续跑来源核对)，只提前暴露恢复条件，不请求重复遍历。
