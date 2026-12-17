# 2023-09-29 Daily：2023-09-28 来源窗

北京 2023-09-28，UTC `[2023-09-27T16:00:00Z,2023-09-28T16:00:00Z)`。不使用 Catchup，不访问暂停来源。不以提交或仓创建时钟代替公开时钟。

## arXiv

- [2023 同期排期](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：常规批对应最早 09-28 00:00Z；提交窗 09-26 18:00Z 至 09-27 18:00Z。下表以 v1 提交所在批、在窗有效 DOI 登记与正文相互约束，登记不当作确切发布分秒。
- [前近邻 CS recent](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent) 属 09-27，不替本窗。[后近邻 CS recent](https://web.archive.org/web/20230930133424id_/https://arxiv.org/list/cs/recent) 给 Thu 28 的 `/list/cs/pastweek?skip=379&show=25`、Wed 27 的 `skip=709`，故 09-28 区段 330 条；该回放正文是其他日首 25 条，不提供这 330 条。CDX 20230928–30 对 `pastweek?skip=379&show=25`、同 skip 及 `skip=0` 的 2000 条页、`recent?skip=0&show=2000` 和 cs.AI/CL/CV/DC/LG 的 `/new` 均未返回成功指针。精确 CS `/new` 取到的 [后近邻](https://web.archive.org/web/20230930133330id_/https://arxiv.org/list/cs/new) 非目标三栏。不能由此填 09-28 逐条编号或 Replacement 零。
- [DataCite 月前缀/登记窗口](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-27T16%3A00%3A00Z+TO+2023-09-28T16%3A00%3A00Z%5D&page%5Bsize%5D=1) 728 条。与 `titles.title` 上的 `"language model" OR multimodal OR "foundation model" OR inference OR "mixture of experts" OR "retrieval augmented" OR "diffusion model" OR "vision language" OR transformer OR attention OR quantization OR kernel OR speculative OR cache OR agent OR alignment` 相交得 31 条；`page[size]=100` 第 1 页即停止，`.meta.totalPages=1`。标题不是学科过滤，更不覆盖交叉列和版更。Emu 由具名机构补，不是落在该标题词表中的命中。

| 确版 | v1 提交 UTC | DataCite `findable` 登记 UTC |
| --- | --- | --- |
| [2309.15217v1](https://arxiv.org/abs/2309.15217v1) | 09-26 19:23:54 | [09-28 02:20:02](https://api.datacite.org/dois/10.48550/arXiv.2309.15217) |
| [2309.15275v1](https://arxiv.org/abs/2309.15275v1) | 09-26 21:27:55 | [09-28 02:44:45](https://api.datacite.org/dois/10.48550/arXiv.2309.15275) |
| [2309.15505v1](https://arxiv.org/abs/2309.15505v1) | 09-27 09:13:40 | [09-28 04:25:11](https://api.datacite.org/dois/10.48550/arXiv.2309.15505) |
| [2309.15531v1](https://arxiv.org/abs/2309.15531v1) | 09-27 09:48:31 | [09-28 04:39:47](https://api.datacite.org/dois/10.48550/arXiv.2309.15531) |
| [2309.15564v1](https://arxiv.org/abs/2309.15564v1) | 09-27 10:40:23 | [09-28 04:59:16](https://api.datacite.org/dois/10.48550/arXiv.2309.15564) |
| [2309.15664v1](https://arxiv.org/abs/2309.15664v1) | 09-27 13:55:57 | [09-28 05:45:07](https://api.datacite.org/dois/10.48550/arXiv.2309.15664) |
| [2309.15755v1](https://arxiv.org/abs/2309.15755v1) | 09-27 16:12:07 | [09-28 06:29:11](https://api.datacite.org/dois/10.48550/arXiv.2309.15755) |
| [2309.15789v1](https://arxiv.org/abs/2309.15789v1) | 09-27 17:08:40 | [09-28 06:51:44](https://api.datacite.org/dois/10.48550/arXiv.2309.15789) |
| [2309.15807v1](https://arxiv.org/abs/2309.15807v1) | 09-27 17:30:19 | [09-28 07:04:31](https://api.datacite.org/dois/10.48550/arXiv.2309.15807)；Emu 具名补证，非新增 |

登记主体均为 `arxiv.content`。筛除的代表：`2309.15562v1` 用 SAM 作特定语义分割域适配正则，没有改动基础模型或通用 VLA 执行合同；`2309.15234v1` 是多机器人社交导航任务，不以 Multi-Agent 题名替代 LLM/基础模型工程证据；`2309.15494v1` 是旧刊论文再分发（IEEE Access 2023 卷 11 pp. 51229–51240），不凭 DOI 登记再报首发；`2309.15435v1` 题摘的边云传递对象是车牌图块和专用识别器，未证通用基础模型推理合同。`2309.15223v1` 是 ASR 候选二遍排序，在 BERT 上应用 LoRA 与判别式目标，未据题摘认定新的 adapter/反传合同。两篇近阈值 `2309.15755v1` 与 `2309.15664v1` 补读确版方法与任务对照后纳入，分别看稠密空间消费和条件外溢的证据。科学应用不展开。

## 具名作者原件与边界

- 当日机构补查： [OpenAI RSS](https://openai.com/news/rss.xml)实读 1,470 个条目，BJT 09-25 的图像/语音及 GPT-4V 卡至 10-03 的 DALL·E 3 系统卡无 09-28 条目；另查 [产品发行说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)的具名 09-27 更新，非本次新增。Seed [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)使用 `x-tt-locale: US`，取 11/11、`has_more=false`，按 `ArticleMeta.PublishDate` 转北京日期，09-09/10-20 之间无标日；type 2 不返回条目，留作技术博客历史窗口限制。

- PFN [09-28 技术正文](https://www.preferred.jp/en/blog/tech/llm-plamo)配[确版文件树 `49cc9f0`](https://huggingface.co/pfnet/plamo-13b/tree/49cc9f008452826562392c8940b4dc7ac1e4d83c)；09-27 23:43:51Z 时的快照含三片 safetensors、三片 bin、索引、配置与 tokenizer，[公开讨论 #1](https://huggingface.co/pfnet/plamo-13b/discussions/1)始于 09-28 02:02:36Z。同仓 09-25 创建与上传只证明文件先置，不证明那时匿名可用；归日取作者发布与同窗使用信号。只实读仓元数据，不拉模型权重、不运行原代码。
- [AWS Bedrock GA 当日原件](https://aws.amazon.com/blogs/aws/amazon-bedrock-is-now-generally-available-build-and-scale-generative-ai-applications-with-foundation-models/)核服务可用范围与已列 Anthropic 模型；不把该日云分发变更当成模型版本或训练方案，亦不和 09-25 投资公告重复归类。
- Google Research 具名两篇解读分别追到 [DynIBaR 2211.11082v1](https://arxiv.org/abs/2211.11082v1) 和 [RGD 2306.09222v1](https://arxiv.org/abs/2306.09222v1)，原论文均早于本窗。不由解读或今天代码链接宣布 09-28 新论文、新机制或代码首公开；后者待同期标签/发行或匿名访问证据。
- Meta [Emu v1](https://arxiv.org/html/2309.15807v1) 与 [09-27 机构披露](https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/)同家族。Long-Context `2309.16039v1` 提交 09-27 21:41:49Z 已过本批截止，[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.16039) 落次窗。Qwen `2309.16609v1` 提交是 09-28 17:07:49Z，[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.16609)09-29 01:40:39Z，两钟均在本窗之后；不改其他日记录。
- Mistral Instruct 的[完整上传 `d4a74b6`](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1/commit/d4a74b6075d67c7c4517c50c60f9f0315918f16d)为 09-27 16:12:57Z（北京 09-28 00:12:57），初始仓/README 与 09-27 基座公告不证明完整权重更早公开。主线[chat template `6d7932e`](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1/commit/6d7932ef94e2b5409c007b855fbb34229b6d2dc5)为 09-28 16:30:59Z，超本窗；不把它倒灌进上传修订。本窗只记录确切主线工件与未知的精确匿名可见时刻，不凭后续模板重复入选架构家族。

## 停止与恢复

已有证据可独立复核。两项具名近阈值已经处置；机构日期切片和新的术语仍可按 §5 续补。原榜具体条目、Cross/Replacement 和被阻机构历史材料另按 §5 恢复，不因登记层结束宣称收全。暂停来源仅在用户授权后恢复。

## 本窗续查

- DeepMind Publications 第 9 页从 10-02 两条回到 09-23 一条，再到 09-21；本窗无目录日期，Research 月档两篇分别是旧论文解读。DynIBaR [早期公开互动 #1](https://github.com/google/dynibar/issues/1)可见 05-19，且 [05-08 实际仓修订](https://github.com/google/dynibar/commit/339726d218deb56862210e5ffaa3b90e16676120)早于博客；不把 09-28 宣传指向的仓算新的作者代码首发。另核同日原公告 Google-Extended，按独立用途控制事件入表；当代介绍不回填历史。
- GitHub 官方页面的 `payload.commitsRefRoute` 用 `since=2023-09-27T16:00:00Z`、`until=2023-09-28T16:00:00Z`；Moonshot master `4501715…`、ChatGLM2 main `cb8e8b4…`、ERNIE release/v1.5 `c5d8c03…` 各有效、当窗为空。Qwen main `dd18992`（北京 20:01:52）只改中文介绍、`3e5ade9`（北京 17:10:20）除三语文档外删单卡 QLoRA 脚本，VL master 无在窗；未把脚本撤下误当只改 README。
- [14B](https://huggingface.co/api/models/Qwen/Qwen-14B/commits/main)、[14B-Chat](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)、[14B-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat-Int4/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main) 可见 30/34/36/50 条，窗内 1/1/1/0。三个 raw 文件 `5e88027`/`11d7120`/`6c6ec1c` 日期为 09-28 09:11:09/09:11:27/09:14:00Z，`modeling_qwen.py` SHA-256 同为 `1619e51b…`。以 [14B-Chat 的直接父版 `091b76e`](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/091b76e8628795aea72147700342c1a9c0c3914d/modeling_qwen.py) 的同文件比较，本窗只改普通 softmax 显式精度开关；`a5c7dd6` 早于父版，不能把中间的扩展加载、FlashAttention 解填充差分重复归到此窗。静态差分不等训练/推理兼容测试。
- 728 条月前缀登记以紧凑字段 `doi,titles,registered` 一页复取，与 stat.ML 月榜 344 个 ID 交出 7；额外用 tracking/memory 与 planning 术语查漏。[2309.15278v1](https://arxiv.org/abs/2309.15278v1) 09-26 21:31:24Z 提交，名义最早 09-28 00:00Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.15278) `arxiv.content/findable` 09-28 02:44:50Z，归本窗。
- [WavLabLM `2309.15317v1`](https://arxiv.org/abs/2309.15317v1) 09-26 23:55:57Z 投稿，过当日 18:00Z 截止后最早 09-28 00:00Z；[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2309.15317) 09-28 03:02:23Z，两界在窗。v2 的 09-28 02:28:16Z 是提交时间，不倒读；[作者实验室项目页](https://www.wavlab.org/activities/2023/foundations/)只作家族互证，不用年份标签定日或反推制品可见。
- [CogEval `2309.15129v1`](https://arxiv.org/abs/2309.15129v1) 09-25 01:20:13Z 投稿，最早 09-26 00:00Z；[DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2309.15129) 09-28 01:28:13Z，跨北京日。[微软机构所连 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/09/cogEval_Cognitive_Maps_and_planning_in_LLMs.pdf)的 URL 只有年月，不能解开归日；不入选，恢复同期公告或带时钟的首次匿名公开原件才重开。

## 补查小批：候选、日期与机构原件

Archimedes 作者侧补查，非独立预签；只写本日 §5 和此记录。复算原 31 条题名查询仍为一页。沿原 DataCite 月前缀与登记窗，在 `titles.title` 分别作两组 OR：`"in-context learning", "instruction tuning", "prompt tuning", "parameter efficient", adapter, distillation` 得 4 条（一页读止）；`"state space model", "kv cache", "context window", "tensor parallel", "pipeline parallel", "all-reduce", checkpointing` 得 0 条。后者只说明固定题名切片，无原榜、Cross/Replacement 或主题完全覆盖之意。

- [BT-Adapter 精确 v1](https://arxiv.org/html/2309.15785v1)（原 31 条未命中）：完整题摘及 §§3.1–3.3/4.1–4.3、Tables 1/3/4/5/6、Appendices A/B 已读。主类 `cs.CV`，v1 标题 `One For All: Video Conversation is Feasible Without Video Instruction Tuning`；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.15785) 标题用 BT-Adapter 前缀，与精确 v1 的 ID、作者家族与版本记录相符，非另一家族。arXiv Submitted 09-27 16:58:35Z，常规最早 09-28 00:00Z，`arxiv.content/findable` registered 09-28 06:50:12Z，限北京 09-28 的 arXiv 公告；[作者仓](https://api.github.com/repos/farewellthree/BT-Adapter)创建 10-04，未发现早于本窗的具名正文，不以仓创建证首公开，不倒用 2024 v2。
- **BT-Adapter 拟准入 2+2+2=6，等独立校准，不入现有计数。** 单帧池化便宜但没有显式时序读路；保持 CLIP-L/14 的帧级空间表示冻结，另加可训练时序支路，从多层主干取同位置特征再合并，接语言模型时先沿时间池化为 N 个空间 token，而不是声称主干未跑或保全所有时序。§3.3 只 mask 支路，未 mask 主干同次产物给对应的可见 patch 作对齐目标；另有视频/文字对比，仍需 WebVid-2M 视频文本预训练。「无视频指令微调」只指 ZS 条件，不等没读过视频或未训 adapter。Table 1 同为冻结 CLIP 的 ST Pooling/BT-Adapter，Temporal 1.98/2.26、Correctness 2.40/2.55；同一表明确做了视频指令调优，不作 ZS 证据。Table 3 的 ZS Temporal 2.13 高过 VideoChatGPT 1.98，但 Correctness 2.16 低于 2.40；Table 4 的 ActivityNet-QA 里同方法 ZS/FT 的 Acc 46.1/45.7，不能把 FT 读成每项必升。Table 6 在同 VTC 消融中 Separate-ST/移入支路/再加多层交互的 Temporal 1.81/1.97/2.06；是作者任务和 GPT-3.5 评分，不是模型普适兼容、同 GPU 预算比较或墙钟保证，§4.1 与 Table 8 的指令调优 GPU 数 8/4 亦未统一。拟仅报告：实际 Ch23 [静态生产者与时间消费者的交接](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#静态生产者与时间消费者的交接)已有把额外时序支路、冻结图像主干、接口及费用分开的判断；该稿的有限多层融合和支路 mask 是有价值对照，不足以改章节约束。
- 其余三条题名已读：新命中 [.15413v1](https://arxiv.org/abs/2309.15413v1)以类级伪标签引导蒸馏并做区域对比，针对无 exemplar 的类增量语义分割；摘要未证通用基础模型适配/推理，关闭。已有 [.15223v1](https://arxiv.org/abs/2309.15223v1)是把已有低秩更新和判别损失用于 BERT 重排固定 ASR 候选；训练耗时变化不等新反传合同或前端 ASR 推理机制，沿用排除。已有 [.15494v1](https://arxiv.org/abs/2309.15494v1)指向同一作品的 [IEEE DOI](https://doi.org/10.1109/ACCESS.2023.3280187)，仍作再分发，不把卷年份或本窗登记当首次公布日。

### Meta 同期公开证据与归期冲突

- [Connect Newsroom 20230927174848 回放](https://web.archive.org/web/20230927174848id_/https://about.fb.com/news/2023/09/introducing-ai-powered-assistants-characters-and-creative-tools/) 200 原始 HTML 已解 gzip，实读到 Emu 用于 AI stickers。原版 `article:published_time=2023-09-27T17:47:30+00:00`，原 `time` 为 10:47:30−07:00，均为北京 09-28 01:47:30；[现页](https://about.fb.com/news/2023/09/introducing-ai-powered-assistants-characters-and-creative-tools/)仍同发布时间。它是可定日本窗产品公告，不替代研究正文；不把产品 Beta 或逐步上线当普遍可用或另一套生成机制。
- [Emu 研究页 20230927203001 回放](https://web.archive.org/web/20230927203001id_/https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/)实读到 quality-tuning 摘要、比较及 PDF 链接。跟链接的归档 PDF [20230927212655 回放](https://web.archive.org/web/20230927212655id_/https://scontent-sjc3-1.xx.fbcdn.net/v/t39.2365-6/10000000_210375442059452_321995130515097708_n.pdf?_nc_cat=105&ccb=1-7&_nc_sid=3c67a6&_nc_ohc=e9tnYBRMYV4AX95QjJP&_nc_ht=scontent-sjc3-1.xx&oh=00_AfAtDL0rcvx_KglFB8DOcwK6XtpIzUQbuTXm2h5XBr5RWg&oe=6518904D)完整取到 15,863,529 bytes / 13 页，实际提取标题和 quality-tuning/82.9 证据；SHA-256 `048f73f1f007b39a576a79beecec8f9c2de15af64e3af65589a976ad4aba59db` 与既有当前机构稿一致。PDF 内部 CreationDate 09-27 18:26:07Z 不是公开时钟，历史回放确认此版北京 09-28 05:26:55 前已提供；arXiv v1 也在本窗。此前页面的日期级 09-27 不能单独证明北京前窗的机构首发；不能反过来用最早可取快照断言不存在更早的其他版本。与相邻日同家族的归期和去重交由主会话定点裁定，本次不改旧候选。
- [Long-Context 研究页 20230927233431 回放](https://web.archive.org/web/20230927233431id_/https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)实读到 32,768 条件性主张、继续预训练和评估摘要，确认本窗有作者摘要，不替次窗 arXiv v1。该回放所连的同名 PDF 实取归档为 09-29 08:10:54Z，23 页 SHA-256 `aa70c029d991c59acc0b0ca2a01493f7b9e388bca4d078ed732703925bc3546e`（内部编译为 09-26 16:27:17Z）；链接存在和内部编译均不证本窗已匿名交付全文。
- CDX `ai.meta.com/research/publications*` 查 UTC 09-27～29 后按本窗秒界切片，得 13 条 200 捕获，归并上述两个内容路径（含 Emu 参数副本）。不是机构全目录。DeepSeek 英文/根路径和 MiniMax 英文、中文、Agent Tech Blog 的同窗 exact CDX 均返回 200 空数组；只约束所查路径，恢复需当窗目录或带日期的原件，不判定零发布。未访问暂停来源。

### CogEval 定点恢复

实读 [精确 v1](https://arxiv.org/abs/2309.15129v1)、[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.15129)、[微软作者页](https://www.microsoft.com/en-us/research/publication/evaluating-cognitive-maps-in-large-language-models-with-cogeval-no-emergent-planning/)和 [NeurIPS poster 71431](https://neurips.cc/virtual/2023/poster/71431)。`v1 Updated=09-28 00:00:43Z` 是新增线索，`Available` 仅到月，原公告日期联合界仍跨日；作者页会议记录标 October 2023。会议连到 [OpenReview VtkGvGcGe3](https://openreview.net/forum?id=VtkGvGcGe3)；论坛验证页，两个公开 API 定点按 id 及 v2 按 forum 返回 403 challenge，未核出历史可见字段。作者项目 [cogeval/cogmaps](https://github.com/cogeval/cogmaps/commit/e210ec6eff3baa46a442bf1b3715c6099c7582e2)有先于窗口的 09-14 提交，只证当前公开仓可见早期内容版本。arXiv abs/PDF、微软原 PDF、项目/Pages 和论坛的同期具名 CDX 未得可用快照。保持不入选，不给早期或本窗首公开判词；以同期公告、公开版历史读权限与时间，或带时钟的作者正文定点重开。
## 归属纠正与终审新增题目

- 原候选行 [Google-Extended](https://blog.google/innovation-and-ai/products/an-update-on-web-publisher-controls/) 记录日期 `2023-09-28`，原判断为 `2 + 2 + 2 = 6`、Ch27 已有覆盖；历史记录保留，不改日期、不迁表。作者原页的 `datePublished` 为 `2023-09-28T19:00Z`；[同期快照](https://web.archive.org/web/20230928200341id_/https://blog.google/technology/ai/an-update-on-web-publisher-controls/)也保留同一时钟，对应北京时间 09-29 03:00，故不纳 09-28 窗。旧判断只保留为观察：用途控制并非抓取限制或最终授权，并无历史数据处置承诺。
- [Learning from SAM v1](https://arxiv.org/pdf/2309.15562v1#page=4) 的已登记标题层从范围排除改为准入：论文 §§III-D/E 和 Table I 显示区域先验能为未标注目标图像提供独立学习约束，并未改变合成类别监督。[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2309.15562) 当窗登记上界 04:58:30Z，配合本批公告下界。以 #1–§4 已核范围收录，不扩大其它局部姿态/机器人题目。

本节覆盖上述两项的旧准入判断。主线程非补查作者另以同一 DataCite 切片复算两组题名，取到 4／0、无下一页，四个 DOI 与具名记录相同。BT-Adapter 的 v1 从公告下界到登记均在窗，Tables 3–4 的较高时间分仍伴正确性反退；现已入 §3。CogEval 相同字段只给跨日区间，仍不入。Meta 的公告时钟、窗内 Emu 正文和窗内 Long-Context 摘要分开存证；PDF 内部日期及更晚抓取不变成更早可见时刻。
