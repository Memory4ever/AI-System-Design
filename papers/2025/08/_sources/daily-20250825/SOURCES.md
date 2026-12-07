# 2025-08-25 Daily：来源与日期原证

执行：2026-11-22 20:52 +08:00 启动，本窗 `[2025-08-23T16:00:00Z, 2025-08-24T16:00:00Z)`。下列页面均为本轮实际读取，除特别注明；不是旧周报回填。范围为 ROADMAP 的模型/训练/推理/多模态/Agent 系统；不查询腾讯混元，也不扫描每周条目。只对本次具名 DOI 和 PR 执行八月归档局部去重，未见既有日报重复事件。

## arXiv：公开批而非提交日

1. [当期规则原件（2025-01-06）](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)核公告为纽约当地周日至周四 20:00、14:00 截止，以及公告前不分配最终 ID；[2025 年 8 月官方公告档](https://blog.arxiv.org/2025/08/)共两项，当月该日附近未见公告异动，[已公布的 Labor Day 调度变更](https://blog.arxiv.org/2025/08/27/laborday2025/)针对 09-01 而非本窗。当前 status 首页不是历史证明。纽约 EDT 下前一常规公开点是 `2025-08-22T00:00Z`，后一常规公开点是 `2025-08-25T00:00Z`，BJT 分别 08-22 和 08-25；本窗不包含它们。该规则覆盖常规 new/cross-list/replacement 批，不排除脱离通常公告规则的可核例外。
2. [官方 DC 榜历史捕获](https://web.archive.org/web/20250823051951id_/https://arxiv.org/list/cs.DC/new) HTTP 200，`20250823051951` 是窗前快照（BJT 08-23 13:19:51）；榜头 `Friday, 22 August 2025`，单页 23 条，new 6、cross-list 6、replacement 11，均有完整页头/页尾。只用于前批边界、主题标题补检及版本队列的实际存在，不把榜中记录归 08-24。历史查询 `https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs.<分类>/new&from=20250822&to=20250826&filter=statuscode%3A200&output=json` 覆盖 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA，只有 DC 得有效快照；其余 11 个空响应不算证明。另开 [CL 月榜 1001–1100](https://arxiv.org/list/cs.CL/2025-08?skip=1000&show=100)、[1051–1150](https://arxiv.org/list/cs.CL/2025-08?skip=1050&show=100) 与 [DC 月榜 51–100](https://arxiv.org/list/cs.DC/2025-08?skip=50&show=50) 作有界标题补检；月榜仅帮助定位题摘，不是当日事件列表。
3. 同一 DataCite `client-id=arxiv.content` 日期过滤，`page[size]=6`，返回三组 HTTP 200：[前批 08-22 00:00–04:00 UTC](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-08-22T00%3A00%3A00Z%20TO%202025-08-22T04%3A00%3A00Z%5D&page%5Bsize%5D=6) `total=876 / totalPages=146 / page=1`；[目标 `[23 16:00Z,24 16:00Z)`](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-08-23T16%3A00%3A00Z%20TO%202025-08-24T16%3A00%3A00Z%7D&page%5Bsize%5D=6) `total=0 / totalPages=0 / page=1`；[后批 08-25 00:00–04:00 UTC](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-08-25T00%3A00%3A00Z%20TO%202025-08-25T04%3A00%3A00Z%5D&page%5Bsize%5D=6) `total=802 / totalPages=134 / page=1`。两侧仅读第一页以验证同接口非空，不分析两侧批次。该查法只校验批样本和窗口异常，不证明零 replacement 或每篇原始公开日期；`created` 不参与界定。
4. 主题补缺用「LLM/Transformer/attention/MoE/训练与后训练/推理与 KV/加速和编译/VLA/多模态与生成/RAG、工具和 Agent」同义表达作日期检索，浏览返回的日期带题名和上述官方榜边界；例如 `site:arxiv.org after:2025-08-23 before:2025-08-26 arxiv August 24 2025 LLM v1 architecture training attention`，另针对静态分析防护误标、非 arXiv 的模型和 Agent 系统分开查。看完实际返回页/命中的具名原件止，不按提交日捞全类，不用 arXiv Catchup。该组结论只是所检查的常规公告和已知例外线索中未确认窗内相关事件；不是所有早稿、版本上传或全网覆盖断言。

| 原件正控/误标 | 唯一 v1 提交原字段 | DOI 原字段（均 `arxiv.content` / `findable`） | 可核处置 |
| --- | --- | --- | --- |
| [IPIGuard 2508.15310v1](https://arxiv.org/abs/2508.15310v1) | `Thu, 21 Aug 2025 07:08:16 UTC` | [registered](https://api.datacite.org/dois/10.48550/arXiv.2508.15310) `2025-08-22T01:30:48.000Z` | 08-22 00:00–01:30:48 UTC 全在 BJT 08-22。题摘仅核防护贡献及日期，不收集攻击方法。 |
| [Boardwalk 2508.16447v1](https://arxiv.org/abs/2508.16447v1) | `Fri, 22 Aug 2025 15:02:07 UTC` | [registered](https://api.datacite.org/dois/10.48550/arXiv.2508.16447) `2025-08-25T01:36:21.000Z` | 08-25 00:00–01:36:21 UTC 全在 BJT 08-25。v2 提交 11-07 不参与。 |
| [2508.17361v1](https://arxiv.org/abs/2508.17361v1)，代码分析可靠性线索 | `Sun, 24 Aug 2025 13:42:48 UTC` | [registered](https://api.datacite.org/dois/10.48550/arXiv.2508.17361) `2025-08-26T02:39:05.000Z` | 周五截止之后，最早 08-26 00:00 UTC，整个区间在 BJT 08-26。第三方 08-24 标记实与 v1 提交日期相符，不是公告；只核元数据及防护边界，不保存操作性攻击内容。 |

原字段组合参照[登记定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。审阅对象是已识别的公告事件；不以包络证明全球首公开。窗外不新建报告。

## 每日机构来源实查

| ID | 实际入口、日期止点及限制 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [官方 News RSS](https://openai.com/news/rss.xml) 的 2025-08 段。紧邻窗口为 `Fri, 22 Aug 2025 08:30:00 GMT` 与 `Mon, 25 Aug 2025 06:00:00 GMT`，均窗外。另核 [API 更新日志 2025 八月](https://developers.openai.com/api/docs/changelog) 的 08-21 connectors / 08-28 Realtime。RSS 与更新日志在该切片中没有窗内事件，不读窗外科学稿。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Product](https://www.anthropic.com/news/product)、[Safeguards](https://www.anthropic.com/news/safeguards)、[Threat Intelligence](https://www.anthropic.com/threat-intelligence) 有日期的八月段。补取 [20250824031953](https://web.archive.org/web/20250824031953id_/https://www.anthropic.com/research)（BJT 08-24 11:19:53）、[20250825031629](https://web.archive.org/web/20250825031629id_/https://www.anthropic.com/research)（BJT 08-25 11:16:29）两份 200 gzip 实页，解包见 `Research`，目录 `publishedOn` 最新均 `2025-08-15T16:52:42.888Z`，次项 `2025-08-01T12:38:00.000Z`，无窗内；新闻原件 08-20、08-21、08-27 也在窗外。以这两个目录实页与公开新闻切片为限，不做全网断言。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 及 [News 第 6 页](https://deepmind.google/blog/page/6/) 下钻相邻 08 月模型稿，Gemma 3 270M 08-14、Gemini 新图像编辑[原件 08-26](https://blog.google/products-and-platforms/products/gemini/updated-image-editing-model/)；[Google Research 目录](https://research.google/pubs/?year=2025) 与官方域 August 20–27 主题查询。年级 publication 字段不能判当天，未取得这部分带日的当期原始清单。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 现页与官方域日期主题补检；确认 [DeepConf 08-22](https://ai.meta.com/research/publications/deep-think-with-confidence/) 与 [DINOv3 08-14](https://ai.meta.com/research/publications/dinov3/) 均窗外。[20250825021619](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/) 可解包，含研究项目链接等入口但未提取到目标日有日期的论文列表；不把壳页/抓取日当报表覆盖。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 从 2025-09-23 降至 `[2025-08-19 01:30 +0800]` 图像编辑、再至 08-04；[Qwen-Image 官方仓](https://github.com/QwenLM/Qwen-Image) 新闻中 08-19 纠偏也是窗外。只判此历史发布切片，无当窗命中。 |
| SRC-DEEPSEEK | [官方更新日志](https://api-docs.deepseek.com/zh-cn/updates/) 08-21 V3.1 至 09-22 Terminus；[作者 V3.1 制品提交记录](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1/commits/main) 相邻是 08-22 说明修订与 08-26 UE8M0 配置/说明，未见当窗记录。提交只给 artifact 边界，不改变版本公告日。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog) 检可见的八月卡片：08-22 价格说明、08-01 turbo；[官方 changelog](https://platform.kimi.com/blog/posts/changelog) 08-01 到 09-05 模型更新。[Kimi-K2 官方仓](https://github.com/MoonshotAI/Kimi-K2) 检公布的版本；GitHub API 按日期的提交查 403，既无该日具名实质修订线索，也不用 403 当无事件证据。 |
| SRC-TENCENT-HUNYUAN | 按当前访问停止，未请求任何混元入口、API、镜像或替代路径。不是零命中；仅解除停止或主会话交当期授权官方原件后重开。 |
| SRC-ZAI | [官方 Research 首查](https://www.zhipuai.cn/zh/research) 可达，但未提供可界定目标日的原始有日列表；[官方 release notes](https://docs.z.ai/release-notes/new-released) 2025 可定位至 09-30，[GLM-4.5 官方仓](https://github.com/zai-org/GLM-4.5) 和 [GLM-4.5V 卡](https://huggingface.co/zai-org/GLM-4.5V) 作定点补检。未捕获 08-24 相关发布；不把新版本页或无日期目录当历史覆盖。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 现页，及 [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation) 08-21 [Seed-OSS](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release) 至可见下一条 12-18；[作者制品提交](https://huggingface.co/api/models/ByteDance-Seed/Seed-OSS-36B-Instruct/commits/main) 08-22 到 08-25，未见窗内。现有论文目录无可判日的当期段，不能保证技术报告目录覆盖。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 及 [FastDeploy 2.0 原文 08-14](https://ernie.baidu.com/blog/zh/posts/fastdeploy2.0/)、[官方 GitHub Releases API](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100) 仅 `ernie-4.5`（06-30）；日期域补检未见当窗。Blog 当前入口与 posts 不呈现可核的 08-24 技术博客列表。 |
| SRC-XIAOMI-MIMO | [MiMo Paper/Blog](https://mimo.xiaomi.com/) 的研究卡片，06-04 MiMo-VL 到 09-19 MiMo-Audio；[XiaomiMiMo](https://github.com/XiaomiMiMo) 早期 MiMo/MiMo-VL 和 [MiMo-Audio 仓](https://github.com/XiaomiMiMo/MiMo-Audio) 核公开的报告线，未见当窗模型/技术发布。 |
| SRC-MINIMAX | [国际 Blog](https://www.minimax.io/blog)、[中文 Blog（当前重定向）](https://www.minimax.cn/blog)、[Agent 技术档（当前重定向）](https://code.minimax.io/docs/techblog)；现有 blog 选集未覆盖 2025-08 的旧 News。官方域历史锚点为 [M1 06-16](https://www.minimax.io/news/minimaxm1)、[M1 技术研讨 07-14](https://www.minimax.io/news/minimax-m1-technical-seminar-2)、[Hailuo 2.3 10-28](https://www.minimax.io/news/minimax-hailuo-23)，没看到窗内命中，旧站带日清单未复原。 |

对有缺口入口补做精确 origin URL 的 CDX 200 限定查询（`from=20250823&to=20250826`），Google Research、Z.ai、Seed、ERNIE、MiniMax News/Blog 中英入口均未取到历史快照；前一次编码路径曾 TLS 失败，以上为改用保留斜线后的有效查询，不把两者当无内容证据。Meta 和 Anthropic 的非空恢复结果分别见表。腾讯不访问，也没有把它放入归档探查。

## 触发补检与分层排除

### llama.cpp：定点检查推理路径改变

`SRC-LLAMA-CPP` 按需触发：检查本日 GGML Attention 形状或 KV/runtime 语义变化与关联发布，不遍历一般 PR，也不扫 vLLM/SGLang 等每周源。官方 [BJT 窗内已合并 PR 查询](https://api.github.com/search/issues?q=repo%3Aggml-org%2Fllama.cpp+is%3Apr+is%3Amerged+merged%3A2025-08-23T16%3A00%3A00Z..2025-08-24T15%3A59%3A59Z&per_page=30) `total_count=6`、`incomplete_results=false`、一页全部 6 条。逐件核具名 PR API `created_at, merged_at, merge_commit_sha`、精确 merge patch，并用三项实际版本/相邻 compare 核可执行事件；搜索自身不是合并事实。主会话要求同项目及相邻构建只计一个家族：四组当窗实质事件逐一审，不为 #15506 重复立家族。具名 PR API 首读 HTTP 200；复查若遇 403 限流，用原 PR HTML 的版本记录、compare 或发布页核本文转记字段，保留准确事件类型。

| PR | `created_at` UTC | `merged_at` UTC / 精确 merge SHA | 当窗结算 |
| --- | --- | --- | --- |
| [15281](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15281) | `2025-08-13T04:23:36Z` | `2025-08-23T18:16:17Z` / `611f419cff11e4952228162a1c44cb35dff2274a` | [b6258](https://github.com/ggml-org/llama.cpp/releases/tag/b6258) `2025-08-23T18:46:39Z`。本日合并和发行合一，旧草案不是本日首公开。 |
| [15529](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15529) | `2025-08-23T18:59:04Z` | `2025-08-23T19:37:06Z` / `710dfc465a68f7443b87d9f792cffba00ed739fe` | [b6258…b6261](https://github.com/ggml-org/llama.cpp/compare/b6258...b6261) 含此提交。核单行用显式 `__low2half` 代隐式转换，[原问题](https://github.com/ggml-org/llama.cpp/issues/15196) 包含其他构建因素。保留为具名兼容纠错排除：没有证据显示此单行恢复 HIP 全构建或改变 Attention 数学、后端选择；不比作弱化安全修复。 |
| [15506](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15506) | `2025-08-22T15:01:10Z` | `2025-08-24T08:48:21Z` / `e78cf0d4b1bdbbc2479f11d58ce0c8f51f755875` | [b6258…b6261](https://github.com/ggml-org/llama.cpp/compare/b6258...b6261) 含此提交；[原问题](https://github.com/ggml-org/llama.cpp/issues/15498) 是 MoltenVK shader 编译故障。patch 去掉共享 binding 上的 `readonly/writeonly`，不改算式；作为 #15281 同一 `multi_add` 执行路径的后续兼容性证据，不单增家族或宣称全设备正常。 |
| [15526](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15526) | `2025-08-23T13:58:40Z` | `2025-08-24T08:48:53Z` / `a9c6ffcbfacee092bfaaa400306fceda18199737` | [b6261](https://github.com/ggml-org/llama.cpp/releases/tag/b6261) `2025-08-24T09:49:22Z` 直指 SHA；实际改变 Apple 的 Conv2D 支持声明，非 generic fix。 |
| [15537](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15537) | `2025-08-24T03:37:30Z` | `2025-08-24T09:24:26Z` / `c9a24fb93208fbbd3da6d903eb75431bfa97e59e` | [b6262](https://github.com/ggml-org/llama.cpp/releases/tag/b6262) `2025-08-24T09:49:51Z`，一个家族，PR/合并/发行三事件同窗。 |
| [15504](https://api.github.com/repos/ggml-org/llama.cpp/pulls/15504) | `2025-08-22T10:49:53Z` | `2025-08-24T10:07:08Z` / `b730706a49e576fb882dc34d9966345778b3ab0b` | [b6262…b6264](https://github.com/ggml-org/llama.cpp/compare/b6262...b6264) 含此 SHA；`b6264` 页的发布时刻 `2025-08-24T18:06:13Z` 已是 BJT 08-25。只把 08-24 主线 merge 列入，不猜不存在的 b6263 独立发布。 |

### medRxiv：定点主题补页

由混合任务 Agent 线索进入原站 [08-24 刊期 API](https://api.biorxiv.org/details/medrxiv/2025-08-24/2025-08-24/0)，按 cursor 0/30/60/90 实得 30/30/30/15，`total=105`、`count_new_papers=102`，第 4 页止。发现带 `-07:00` 电子发布字段后，补查可与 BJT 窗交叠的 [08-23 刊期 API](https://api.biorxiv.org/details/medrxiv/2025-08-23/2025-08-23/0)，`total=9`、`count_new_papers=0`、第一页 9 条，主题题名无新增命中。105 与 9 是来源本地日的版本记录，不是 BJT 或 AI 命中。只用相关标题与同义词找到明确的 LLM/Agent/评估线索，然后读完整题摘，不处理未触发的医学领域文章。五个具名 DOI 中三项先通过主题准入并审阅、后由[精确 JATS 日期换算](EVIDENCE.md#medrxiv精确日期与-books-判断)停在窗外，不计本日入选；另外两项贡献明确排除：

- [25333995 v1](https://api.biorxiv.org/details/medrxiv/10.1101/2025.08.19.25333995)：14 模型在 800 手术记录上对照提取领域标签，结果与频次和专家标注相关；没有改变通用抽取机制、提示预算或系统验收的证据。不是因没有提升而排除。
- [25334182 v1](https://api.biorxiv.org/details/medrxiv/10.1101/2025.08.21.25334182)：比较 o3 与统计插补在特定数字健康数据的缺失设置，接近的结果是该应用负结果；没有改变项目达标的训练数据 pipeline、检索或 Agent 设计。不是因负结果或小规模本身而排除。

### 额外反证及边界线索

- [作者 WanGP changelog](https://github.com/deepbeepmeep/WanGP/blob/main/docs/CHANGELOG.md#august-24-2025-wangp-v81---the-ram-liberator) 将 v8.1 标 `August 24 2025`；[主分支查询](https://github.com/deepbeepmeep/WanGP/commits/main/?since=2025-08-23&until=2025-08-26) 有 8 条且无后页，精确 [RAM Liberator patch](https://github.com/deepbeepmeep/WanGP/commit/e2273ef726b6ccfe5c5fb07ec51592189b1fa681.patch) 的原始时间 `2025-08-24 18:04:05 +0200` 是 BJT 08-25 00:04:05。该 commit 同时写入对应 changelog，未见同编号 tag release（`v8.1` 404）；确有主动模型释放/重新加载的设计边界，但无法把此前独立发布或制品落进 BJT 08-24。不是把 commit 当真实公开时间；查到的 commit 是本窗之外的实现线索。只有带时间的同期作者发布/实际 release 能重开。
- [Griffith Voice 官方说明](https://github.com/Si7li/Griffith-Voice)：把现有语音转写、翻译、合成串接，发现页日期不用于归属；明确无新的低内存机制或可比配置证据，不为排除补找日期。[Google ADK PR #252](https://github.com/google/adk-recipes/pull/252) 原 PR 为 2025-07-10/11 事件，8 月显示的 CI 时间不是原提案/实质合并日；没有新增当窗材料，未扫该仓。
- Hugging Face Papers 日期入口 `2025-08-24` 反而重定向 `2025-08-22`；不作 08-24 无事件证据。跨源搜索关键词与 arXiv 同一主题切片外，再补查 `"August 24, 2025" + LLM/Agent/quantization/multimodal` 的非 arXiv 论文/发布结果，按具名项目回原稿或变更说明；只检实际显现的当天线索，不扩展每周入口。
