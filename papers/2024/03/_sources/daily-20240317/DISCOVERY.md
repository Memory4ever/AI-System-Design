# 2024-03-17 历史 Daily：发现与筛选

检查：2026-12-03 08:12 北京时间附近；窗口为北京时间 2024-03-16，UTC 半开区间 `[2024-03-15T16:00:00Z, 2024-03-16T16:00:00Z)`。目录日期、论文公告、repo 初始化、权重上传和默认分支合入各自记录，不合并为一个时间字段。只覆盖 ROADMAP 模型、训练、推理、平台、Agent 及多模态/生成/世界模型/VLA 机制，不扫描 Weekly 或暂缓领域。

## 机构每日入口

| ID | 实际入口、相邻边界及停止点 |
| --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及[官方 RSS](https://openai.com/news/rss.xml)的 03-13～03-21 日期段。03-13 [新闻合作](https://openai.com/index/global-news-partnerships-le-monde-and-prisa-media)和 03-18 [Superhuman](https://openai.com/index/superhuman)、[Holiday Extras](https://openai.com/index/holiday-extras)、[Salesforce](https://openai.com/index/salesforce)为前后非本窗条目，不将案例当作研究原发。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Newsroom](https://www.anthropic.com/news)与官方域近邻筛选。原件 [Claude 3 Haiku](https://www.anthropic.com/news/claude-3-haiku)显示 Published 03-13；当前栏目及后置更新不改日期。 |
| SRC-GOOGLE-AI | [DeepMind Blog p8](https://deepmind.google/blog/page/8/)、[p9](https://deepmind.google/blog/page/9/)，[Research Blog 2024-03](https://research.google/blog/2024/03/)在 03-14 Cappy、03-15 非本主线条目到 03-19 ScreenAI 之间没有 03-16 模型/系统研究；[2024 Publications](https://research.google/pubs/?category=2024)仅辅助定点。[SIMA 作者原件](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments/)为 03-13，不按转述另立。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Blog p8](https://ai.meta.com/blog/?page=8)覆盖 03 月可见记录；[SceneScript](https://ai.meta.com/blog/scenescript-3d-scene-reconstruction-reality-labs-research/)标 03-20，不归本窗。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/)覆盖 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 02-04 与 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/) 03-28 附近发布，未见本窗具名增量。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[News](https://www.deepseek.com/news)、[API Updates](https://api-docs.deepseek.com/updates/)历史及 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)、[DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math)作者发布近邻。VL 初发和 Math 作者原件均早于本窗，API 页可见主段晚于本窗，未把现行首页当作 2024 全年原始清单。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)、[Changelog](https://platform.kimi.com/blog/posts/changelog)、[官方组织](https://github.com/orgs/MoonshotAI/repositories)，定点 `Kimi / 长上下文 / 2024-03-16` 官方域。现存平台历史不覆盖完整早期产品时间线；后置超长窗口报道不提供 03-16 的作者技术原件，未以第三方宣传采纳机制。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问其入口、等价内容或不可分割材料。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首查，配合[官方里程碑](https://www.zhipuai.cn/en/about)、[原 DevDay](https://www.zhipuai.cn/zh/news/8)、[GLM-4 项目](https://github.com/zai-org/GLM-4)和[官方发布说明](https://docs.z.ai/release-notes/new-released)。01-16 初代 GLM-4 与 06 月开放权重为外窗阶段。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[作者项目](https://github.com/orgs/ByteDance-Seed/repositories)；可见年度分页、终点及缺口另列。 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)、[作者仓库](https://github.com/PaddlePaddle/ERNIE)及[百度原发 ERNIE 4.0](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html) 2023-10-17；未发现可指向 03-16 的技术原件。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代作者项目](https://github.com/XiaomiMiMo/MiMo)、[首代技术报告](https://arxiv.org/abs/2505.07608v1)定位 2025 年；对本窗不适用。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01)与 [abab6.5 作者公告](https://www.minimax.io/news/abab65-series) 04-17 为有界近邻，未以较晚栏目首篇替代历史全量目录。 |

辅助发现只看一次有界靠前结果：`"March 16, 2024" ("language model" OR "inference" OR "multimodal")`、主要实验室官网模型/长上下文关键词，及具名 llama.cpp 合入信号；查询索引近邻为 03-15～03-17。搜索得到的 Yi-9B-200K 回到作者卡与权重记录；xAI Grok-1 回到作者原发所示 03-17，只路由。其他排名、后来的模型目录、传统应用、稿件收稿/修回日期不作本窗发布。不调用 Catchup、不以旧 Weekly 补候选。没有需要打开其他会议或工程项目的当窗确切信号。

### Seed 分页与差额

公开站客户端入口 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)和[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)请求均限定 2024 年、`count=20`。英文 `x-tt-locale: US`：论文 token 0/20/40 返回 19/18/10 条，按 ArticleID 无重复，`total=52`，40 的 `has_more=false`、60 为 0；博客 token 0/20 返回 2/0，`total=31`，20 已 `has_more=false`，40 为 0。以 `ArticleMeta.PublishDate` 转北京时间，最近可见论文目录日：ID 220 `1710000000000` = 03-10（链到 2025 arXiv，目录日不是论文首发），ID 75 `1710864000000` = 03-20；可见博客两条为 10-11、12-12。没有可见 03-16 项不能推出缺失记录为零。以中文 locale `CN` 补查：论文 token 0/20/40/60 均 0、`total=52`；博客 token 0/20/40/60 分别 2/0/0/0、`total=43`，40 的 `has_more=false`。没有继续盲翻页；差额隔离在日报 §5。

## arXiv 公告与登记交叉核验

1. [官方规则](https://info.arxiv.org/help/availability.html)与[历史原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：目标窗口对应纽约时间周五 12:00 至周六 12:00 之前（EDT，UTC−4）；周五、周六无常规公告。纽约周四 20:00 和周日 20:00 对应北京 03-15 与 03-18 的 08:00，这是前后**计划**批次，不是实际发布时刻。
2. [Internet Archive CDX 窗口索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20240315160000&to=20240316155959&filter=statuscode:200&output=json)得 118 个 HTTP 200 捕获、3 个 CDX digest。实际重放[BJT 窗口首份 20240315160759](https://web.archive.org/web/20240315160759id_/https://arxiv.org/list/cs/new)、[窗中 20240316002027](https://web.archive.org/web/20240316002027id_/https://arxiv.org/list/cs/new)、[末份 20240316154816](https://web.archive.org/web/20240316154816id_/https://arxiv.org/list/cs/new)，均明确显示 New/Cross-lists/Replacements for Fri, 15 Mar 24。共享恢复的[最后一份完整前榜 20240318002158](https://web.archive.org/web/20240318002158id_/https://arxiv.org/list/cs/new)仍为周五，420/50/268 项，HTML 哈希 `918d4969cb521a7d4156c514e21fa68ae3c40948bfb59cba6549a232df47d335`；这是前榜复现，不是 738 个本窗命中。CDX 数量不是公告数量，抽查不是 118 次内容比对。
3. [本窗登记](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-15T16%3A00%3A00.000Z%20TO%202024-03-16T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2)返 `meta.total=0, data=[]`；对应 [BJT 周五](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-14T16%3A00%3A00.000Z%20TO%202024-03-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) 869（例如 `10.48550/arxiv.2403.09563`，`registered=2024-03-15T01:53:34Z`）与 [BJT 周一](https://api.datacite.org/dois?client-id=arxiv.content&state=findable&query=registered%3A%5B2024-03-17T16%3A00%3A00.000Z%20TO%202024-03-18T15%3A59%3A59.999Z%5D&page%5Bsize%5D=2) 882（例如 `10.48550/arxiv.2403.10481`，`2024-03-18T02:20:00Z`）。三次以 `client-id=arxiv.content`、`state=findable`、`page[size]=2`，读取总数，不展开窗外正文。[DataCite 字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)：登记不是提交、草稿创建、作者首公开或 arXiv 修订的通用时间戳。

按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 约定主题做公告覆盖判断：LLM 架构与对齐、训练并行、推理 kernel 与运行时、Agent/RAG、多模态基础模型及生成/世界模型/VLA。未出现常规新榜；前榜的题摘不是当前执行队列。已在有界作者/代码渠道继续检查外部发布，不凭登记零否定独立新材料或特殊无时标修订。

## 触发工程来源：llama.cpp

[主分支窄检索](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-15&until=2024-03-17)返回 19 个可见提交；[前端多放一天的对照](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-14&until=2024-03-17)返回 34 个。取 HTML 内 `payload.commitsRefRoute.commitGroups` 每条 offset-bearing `committedDate` 转到 UTC，严格过滤半开窗口，均是相同八条。GitHub PR 的 `mergedTime` 用于交叉核验当窗默认分支落点（如 #6092 commit `21:14:16Z`、PR `21:14:17Z`，均同一北京日）。不将 PR 创建日、页面按浏览时区显示的日期或命令行下载视为运行证据。

| 本窗身份／UTC committedDate | 筛选结果 |
| --- | --- |
| [#5970 / 877b4d0](https://github.com/ggml-org/llama.cpp/commit/877b4d0c628cc70dddb5df72ed8fc14d126ca7e8)／03-15 20:43:02 | 入选。Llama 构图在残差后消费 context 的独立状态；模型文件不变不推出状态相容。PR 的合入同为 `20:43:02Z`。仅分析 benign 运行状态、快照和 cache 合同；不复述行为示例或操作参数。 |
| [#6033 / 12247f4](https://github.com/ggml-org/llama.cpp/commit/12247f4c69a173b9482f68aaa174ec37fc909ccf.patch)／03-15 20:41:22 | 已查实现和元数据：将已有 Command-R 的共享 LayerNorm 并行喂给 attention 和 FFN，合并两支和 residual，并保留输出 logits 缩放。是已有模型语义在转换及执行图的端侧接入，不是新模型、对照测出的数值等价或不同的服务资源结论。 |
| [#6092 / d84c485](https://github.com/ggml-org/llama.cpp/commit/d84c48505f60bcd358b82a751d40418c4d235643.patch)／03-15 21:14:16 | 正确性信号复核：只在 RoPE 的 Baichuan 7B 支路建立显式 positions，13B ALiBi 路径不读取这份张量。在该构图版本减少不存在的输入依赖；未改相对位置方法，不宣称推理已经回归通过。 |
| [#6088 / c47cf41](https://github.com/ggml-org/llama.cpp/commit/c47cf414efafb8f60596edc7edb5a2d68065e992.patch)／03-16 15:52:02 | ISA 变化复核：`__AVX512F__` 才选择新的 16 lane SIMD；FP16 存储路径把数值转成 FP32 计算，不是 AVX512-FP16 原生半精度 MAC，也不是改低位量化格式。分支提供局部兼容/向量宽度事实，未出现足以改变部署选择的端到端可比证据。 |
| [#6086 / b5f4ae0](https://github.com/ggml-org/llama.cpp/commit/b5f4ae09c3244ae1644b67c03ed9f4227ab25ad2.patch)／03-16 15:46:29，[#6100 / dfbfdd6](https://github.com/ggml-org/llama.cpp/commit/dfbfdd60f90207404039c6578d709231496831d9)／03-16 15:42:08 | 分别新增 GritLM 示例 README 和 wllama 绑定链接；没有新执行图、embedding 状态或 WASM 调用合同，不重立相关原研究的代际。 |
| [#6101 / 15961ec](https://github.com/ggml-org/llama.cpp/commit/15961ec04dbd59d21d8984d42e4c0f7e7e7d320a.patch)／03-16 15:39:15，[#6053 / a56d09a](https://github.com/ggml-org/llama.cpp/commit/a56d09a4407f29c21e149b44fd5308f83aa1cb09)／03-16 12:20:53 | 前者将过深的参数分支改成独立条件与已匹配标志，解决 MSVC C1061 的构建问题，不引入新的推理资源或接口 contract；后者 issue 工作流自动化，不是基础设施运行机制。 |

窗口外边界：[LLaVA C-style FFI #6079](https://github.com/ggml-org/llama.cpp/commit/4e9a7f7f7fb6acbddd1462909c8d696e38edbfcc) 的 `committedDate=2024-03-15T16:31:05.000+02:00`（03-15 22:31 北京），不能因显示日期或日报日期为次日而列入。另有翌日之后的代码变更，未扩查。

## 表外原件：Yi-9B-200K

[01.AI 公告及卡](https://huggingface.co/01-ai/Yi-9B-200K)、[官方仓库发布时间线](https://github.com/01-ai/Yi) 与[权重提交 API](https://huggingface.co/api/models/01-ai/Yi-9B-200K/commits/main)联合定日：`40b1e3b` 03-15 06:03:01Z 是仓库初建，`fc73d30` 03-16 02:08:54Z 首次有权重；`c904a50` 08:10:12Z 更新权重；`133bf4f` 08:39:27Z 是本窗末合并，前有 `c032765` 作者 README 同步。对比 [fc73d30 树](https://huggingface.co/api/models/01-ai/Yi-9B-200K/tree/fc73d30e727e186e1a16c676c51423d3a6f9cee3)与 [133bf4f 树](https://huggingface.co/api/models/01-ai/Yi-9B-200K/tree/133bf4f560192c621b21e2408889d7da6aec30a7)，四个 safetensors 对象均发生变化且大小不变；[早版配置](https://huggingface.co/01-ai/Yi-9B-200K/raw/fc73d30e727e186e1a16c676c51423d3a6f9cee3/config.json)与本窗末版字段相同，未下载/运行权重。长期增量仅取已发布长窗与短窗的契约差异及初版任务实测不是窗口长度本身；Yi 论文 `2403.04652` 为已存在家族技术背景，不在本窗重列，34B 数据不代替 9B。03-18 的 change log 分开列 `initial` 与后续修订，不注明首日评测 SHA；首次发布与重要修订各按自己的窗口。

PRE（主会话）：要求 Yi 落在可核权重、配置或任务边界，不凭名义长度入选；确认 #5970 只采用推理状态合同，#6033 / #6092 / #6088 等若仅有版本局部信号则保留证据化排除，#6086 不以文档当机制。两候选与来源覆盖仍待非作者终审。
