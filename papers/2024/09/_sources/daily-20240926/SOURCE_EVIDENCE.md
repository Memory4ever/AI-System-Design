# 2024-09-26 Daily · 来源、筛选及版本收据

窗口为北京时间 2024-09-25，UTC 半开区间 2024-09-24T16:00Z 至 2024-09-25T16:00Z。相邻日证据只用于首公开、重复、日期或书稿边界。

## 原榜、注册切片和筛选停止点

- [当时有效的 arXiv 公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)与回放页内标题共同识别 Wednesday, 25 September 2024。实读 [03:32:06Z](https://web.archive.org/web/20240925033206id_/https://arxiv.org/list/cs/new)、[08:03:09Z](https://web.archive.org/web/20240925080309id_/https://arxiv.org/list/cs/new)和 [14:03:02Z](https://web.archive.org/web/20240925140302id_/https://arxiv.org/list/cs/new) 三份完整榜面。早两份为 2,370,089 B、SHA256 13e84699496e3a749e0f20fee85ceeca61eda43f2795e4f16c549fcbbd84c3dc。晚为 2,370,408 B、SHA256 a10a68a46758e3aab38a33e19389e9c8c3bfbd53394df78924f9e1c25a0305cb，三镜身份集合相同，早两镜槽一致，晚镜为 479 New、77 Cross、254 Replacement。变化是两个临床身份 2409.15744/.15745 从早镜 New #218/#219 转入晚镜 Cross #521/#522，均在项目范围外。正文按 08:03 原锚，早镜 N1–481、C482–556、R557–810，三镜均有 810 个唯一身份。首 2409.15281、尾 2409.14884。窗前 09-24T15:32Z 是其他榜，窗后 09-26T03:07:25Z 内页 Thursday。未以页面抓取时刻代替公告日。
- [DataCite API 日期切片](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-24T16%3A00%3A00Z+TO+2024-09-25T16%3A00%3A00Z%7D&page%5Bsize%5D=100&sort=registered%2Cdoi&page%5Bnumber%5D=1)实得 11 页，1–10 页各 100，末页 8，合并按 DOI 确为 1,008 个独立 arxiv.content 注册。项目关注分类的 422 个 DOI 中 421 已在原 cs 榜相同身份；唯一不在榜的是 [2409.15289v1](https://arxiv.org/abs/2409.15289v1)，原主类 q-bio.NC、辅 cs.AI。实际题摘解释临床心理学 detached mindfulness 理论，没有语言模型、推理、训练或部署设计增量，范围排除。分类数与原始注册数都不是候选数。[HF 辅助日索引](https://huggingface.co/api/daily_papers?date=2024-09-25)有 18 推荐项，输出的 publishedAt 多为提交字段，以原榜和版本为据。
- 题名浏览覆盖大模型架构与表示、训练效率/数据/对齐、KV/attention、端侧/低精度、Speech/VLM/生成和普通 Agent。对 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 以 language/foundation/model、检索、上下文、codec/duplex、sparse/expert、kernel/accelerator、calibration、diffusion/vision、evaluation 等同义查询查题摘，再以摘要反查 Synatra、Watch Your Steps、MaskBit、LoRA-LEGO、ReLEP、ControlMath 等题名未明示 LLM 的机制。New/Cross/Replacement 本窗原料按 ID 去重。候选须题摘、必要原件及原版本可查；相似题材和宽目录不转成逐条全文队列。未扫描独立的每周源组。

## 机构原件与取证边界

- OpenAI [同期 News](https://web.archive.org/web/20240924232352id_/https://openai.com/news/) HTTP 200，846,821 B，SHA256 589db0ac5ff4d1e63d12098ab8dba2953617e91ff023d74e5924d44230afe53e。是选择式 News/Research 入口，官方 RSS 至 2015 最早条目同样不证明同期全目录。公开 Python 1.48.0 先有 GitHub release 2024-09-25T15:33:37Z，PyPI 两件 15:34:10.970796Z、15:34:13.123039Z。精确 compare 两处真实变化见正本，1.49.0 首包在后日。未见独立的当日模型发布。
- Anthropic [09-23T00:11:16Z 历史新闻](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)是前邻控，头档 Contextual Retrieval 的原字段 09-19T19:21Z，见其真实归属日。为当窗请求 09-25T07:30Z 附近新闻遇 429，当前 Research/官方 release notes/PyPI SDK 返回内容不足以替代同日研究原列表。需要同期只列实际发布的目录或具名正文。
- DeepMind Publications 第 4 页跨 09-19/21/26，Blog 第 9 页跨 8 月组织新闻、9 月技术条目及范围外文。Google Research 2024 年过滤缺可封闭日序和历史页码。原 [Gemini 002 开发文章](https://developers.googleblog.com/en/updated-production-ready-gemini-models-reduced-15-pro-pricing-increased-rate-limits-and-more/)的 datePublished 是 2024-09-24，属先前已出现的具名产品，见相邻日原档。Google [AlphaChip](https://deepmind.google/discover/blog/how-alphachip-transformed-computer-chip-design/)机器字段 2024-09-26T00:00:00+00:00 按现目录原口径为下窗线索，不凭跨域日标推本日，也不据后续博客重置原长期芯片方法。
- FAIR Primary Research 当前页和 2024-09 Engineering 月档及 Blog 页 9–10 的实际邻条可读，后者跨 09-18/24/当地 09-25 的 Connect，未恢复期间完整 Research 起落页。[Meta 连接产品原文](https://about.fb.com/news/2024/09/metas-ai-product-news-connect/)原标 09-25T17:28:28Z，[Meta llama-models PR #150](https://github.com/meta-llama/llama-models/pull/150)作者正式软件公开 17:28:13Z / 主干 17:29:55Z，均为北京时间 09-26。HF [合作发布](https://huggingface.co/blog/llama32)标签 2024-09-25T00:00:00.454Z 与 [文章原仓历史](https://github.com/huggingface/blog/commits/main/llama32.md)同日 20:53:26+02:00 起的可见变更不等价。旧权重 [平台公开元数据](https://huggingface.co/api/models/meta-llama/Llama-3.2-1B)含预建仓及当前门限，预置不认证当时可下载。区别发布、软件、平台可用性和技术报告。下窗维护正式模型命题。
- Qwen 官方博客第 6 页三条 09-19 既有正稿，作者仓本窗 [#958](https://github.com/QwenLM/Qwen3/pull/958)改 function_call 文档、[#981](https://github.com/QwenLM/Qwen3/pull/981)改量化 GPTQ 流程文档。扩看 09-24～26 前后日期后，两者改的仍是受调用方框架与既有模型，未改 Qwen 训练或真实调用权限。Qwen2-VL 在前日有视频兼容提交，不能仅凭后续 repo 更名或文档回流重复计。
- DeepSeek [#91 精确 diff](https://github.com/deepseek-ai/DeepSeek-V2/pull/91.diff)主干 09-25 18:23:55 BJT。只改 README 中既有 V2 Chat/V2 Lite/FP8 组合与兼容请求示例，未改模型或 SGLang 代码。其前段同角色已有 #89，沿 [09-04 SGLang 发布](https://lmsys.org/blog/2024-09-04-sglang-v0-3/)；API 正式历史中稳定 V2.5 前邻 09-05。广告文字不充当 measured latency。
- Kimi 变更记录明确邻项 08-28 与 09-30，目标段无条。产品 Blog 和 GitHub 组织当前可读，缺 2024-09-25 历史研究、可能侧分支及完整日期。只把具名可定日来源加入保留恢复。
- Z.ai Research 和官方 release notes 的当前公开段不足以覆盖 2024-09-25，GLM4 main 09-24 和 09-26 两边。CogVideo [UTC08 公共档案](https://data.gharchive.org/2024-09-25-8.json.gz) 102,040,573 B、233,962 JSON 行、SHA256 a079a75b0337efb8b27f2133ac4d636fff13ce6e8f199bd93d86580508b784b9。numeric repo 497512032，public true，event 42248826583 于 08:52:42Z 提请 #358，精确 head 同 [补丁](https://github.com/zai-org/CogVideo/commit/824feef38d110370df44b71e1af63007fd689b6f.patch) 6,372 B／SHA256 93746756e9eb13dd24be82b863048abf909eeed86e4ee11afb3068a50bfccfdd。重新定位 RIFE 受测分支，和前窗只 pad 一帧的差别见正本。另三份 Replicate 路径移动先定为 docs／封装，xDiT 和 GLM4 #569 的下一窗工件不前移。
- Seed 按官方 AJAX get_article_list_v2 的 publish_year=2024，固定 locale=US，两类型倒序 count=20，论文游标 0/20/40 实际 19/18/10，博客 0/20/40 为 2/0/0，终止看 has_more。年度 total 52/31，而实际条目 47/2，本日无可见命中。缺完整当期原目录或具名全文。
- 百度 [千帆历史](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp#2024%E5%B9%B49%E6%9C%88)实选 2024 年 9 月节，只有 09-24 ERNIE-4.0-Turbo-8K-0628 上线与 09-06 ERNIE-Lite-Pro-128K 记录。页面其他年份的 09-25 不混入。主干日期筛选没有结果，旧技术目录未恢复，产品记录不能穷尽。
- MiMo [首技术稿](https://arxiv.org/abs/2505.07608v1)与官网、官方组织公开记录确认年代，2024 不适用。N421 Alibaba 角色视频 MIMO 与本源无关。
- MiniMax 实读 [EN page 9](https://www.minimax.io/api/news?page=9&locale=en)、[ZH page 9](https://www.minimax.cn/api/news?page=9&locale=zh)均 5 条且 hasMore=false，叶页早界 2025-02-09T16:00Z / 2024-10-23T09:11:47Z。两个语种 page 10 都空。Agent 站／官方组织和现 Video-01、API 文章范围不相同，缺的是同日的同期入口、官网原公告或带时间的技术工件，不停在只见当前新闻。
- 整源混元和六部分正本已知停止的 OpenReview 身份没有请求；候选的 NeurIPS / CoRL 发表与 arXiv 只核独立已知日期和必要公开正文，不替代已知停止途径。

## 早工件、撤回和代表性排除

| 身份 | 所见原件及处置 |
| --- | --- |
| N052 Block-Attention | [09-08 作者 commit](https://github.com/TemporaryLoRA/Block-Attention/commit/1f177c246938d224a92ffbbcc535e5ca9b72667b.patch)只有 .gitignore 与 9 行 README。它已说 passage 独立 KV、末段综合、最佳两模型与 45ms，结尾写之后才有代码。提交时间自身不锁定 GitHub 首次公开日。09-25 exact v1 的采用增量是同训练/推理 mask、位置协议、对照质量反退和完整受测范围，当前 repo 的 2025 工件不回填。 |
| N064 Bone | [08-28 实现 commit](https://github.com/Joluck/MiSS/commit/f2c1b2357eefd1cd1ef42d8bcb56c518a66864f4.patch)与[08-30 README](https://github.com/Joluck/MiSS/commit/08e6d5e4d95dec22f955c087af96d5eb8aef0dcd.patch)证早工件身份。项目改名，Git 时间单独不证明公开。09-25 原稿仅用共享块映射与 RWKV6/Llama2-7B、分组/块大小控制的公开技术对照，论文和代码不二次评分。 |
| N067 DS2TA | 原榜 admin 显式标 [2311.09376](https://arxiv.org/abs/2311.09376) 文字重叠。旧和新同组的视觉脉冲注意、降噪与时空关联已有，局部实现换名/更加具体视觉 bench 不足以作为这个项目的独立主线证据。排除主判同时包括受测分类范围，无需据后收录定首次全文。 |
| N113 PixelBytes | [官方版本历史](https://arxiv.org/abs/2409.15512)记录 v2 后撤回，没有正用。当前仅小样本像素/Pokémon 组合与宽泛原型，未给通用方法的可比工件/实证。 |
| N292 Privacy Evaluation Benchmarks | [官方版本历史](https://arxiv.org/abs/2409.15868) v2 09-25 提交显示 withdrawn，v3 是后续替换。无当前撤回版的采用链，首次原稿不纳入的机制理由是 NLP 任务评分，未提供本项目可独立采用的防护门。 |
| R702 Graph Prompt Learning | [撤回原身份](https://arxiv.org/abs/2408.14520) v3 明确撤回，零采用、不评分，不作访问故障。 |
| N079、N423、N429、N461 与 R637/R641/R667/R681、R750 | 原榜题摘和官方提示只用于辨身份及范围。材料处理的重心是攻击、滥用或一般风险包，本窗不记录其操作内容，没有独立可采用的防御设计。本窗防御正面证据仅限 N055 的 guard/误拒审核角色和 GUARD 的普通约束台架。 |
| N001/N040/N045/N070、N193 邻项 N232 | 分别是 RTL 用途、榜单组合、少量广告业务验证、地域任务集和 RAG 题型；具体部署设置或测量不能分离新普适机制的影响。N193 单独有实际压缩选择和受控对照，保其本身。 |
| N030/N032/N102/N138/N186/N264/C518 | 医疗任务、临床问卷、域可靠性或生物序列；项目范围外，隔离临床/生物结论。 |
| N060 与 N376 | N060 只将已有损失用在时间序列局部；N376 另有不同模型和按活跃参数/算力比较，保训练设计的受限证据，不移植其领域预测结论。 |
| N084/N405 | 自然语言自动化和可变运行时的接口类比不是本日报需要的稳定任务权属增量。工程门与基准缺足够对照，排除；不展开操作或自主链。 |
| N111、N368、N373 | 现有控制器配建图/传感或协作流程，台架组合未分离新机制。N478 受测生成中间状态作为政策条件独立，按必要图表纳入。 |
| N087、N421、N446、N474、N478 | 仅核各精确原件及其指向的具名作者页面。项目页多未给可验证的历史首公开日，正文采用来自本次 arXiv New。非原件的搜索推荐不用于更早声称。 |
| R578 / R590 / R597 / R623 / R643 / R708 / R712 / R727 / R728 / R762 / R765 / R769 / R799 | 用榜上身份和当期实际版本 v 前后对读，主题段的结构/抽取正文相同，渲染/编号/格式可变。R762 UELLM、R765 FlashAttention 派发、R727 TinyVLA 不是本窗机制首发。R765/R762 可在相邻日已经读的 v1 对照，不能重复评分。 |
| R661 Quest | 相对 v3 之 500K 数字针只采用 v4 B.2 的独立资源预算；Fig.9 的子集比例反侧在 v3 已有，v3 原指标保持[原接受角色](../../18/README.md#4-证据与知识整合)。 |
| R721 MILO | [v1 PDF](https://arxiv.org/pdf/2409.10702v1) 1,467,843 B／SHA256 407b2de15549863893300f13ac297998eb61cdd7f4e390cc4b20b306789eedb2，[v2 PDF](https://arxiv.org/pdf/2409.10702v2) 11,520,556 B／SHA256 991c955aa5b13a26b0d56e22db814caf1641651a591742261b6468362c39b99b。两原 PDF 均 41 页。PDFKit 对比 §4 文本及渲染页 11 / 18，Table 2 原表 0.963/0.965 与各项 P/R 保持，Fig.7/T7 的视图和复核 397 样本/79.55% 记录已在旧图，v2 增可提取文字，不新增已采用测量。[原日报](../../19/README.md#4-证据与知识整合)可照旧。 |
| R647 BlockLLM / R765 FlashAttention 派发 | 原件技术身份不同，BlockLLM 是模型层块的共享/切换，FlashAttention 的 block 是 kernel tile 的可见性。后者 v2 原方法与实证未变，本报告只增前者实际新 Figs.10–11。 |
| R715 / R717 / R747 / R757 | v 前后比核摘要与正文关键图表，标题、致谢或表序变动未更改本项目判据。R747 Video-XL 的代码/权重另有 10 月发布角色；其 v1 窗前本已定点审读。 |

补检仍只做已命中家族或主要版本。语义判断需复核方按原榜槽和 §§3–4 对原件独立核对，格式校验不代签。
