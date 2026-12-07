# 2024-06-30 Daily 来源旁证

本报告的源窗口为北京时间 2024-06-29，UTC 2024-06-28T16:00:00Z（含）至 2024-06-29T16:00:00Z（不含）。记录有实际日期区分、原始可复查证据或排除意义的对象。院站与仓库查询的对象数均不是研究候选数。

## arXiv 原榜、边界与独立元数据

| 原始回放 UTC | 窗口角色 | 读取到的发布日和栏目 |
| --- | --- | --- |
| [06-28 10:02:27](https://web.archive.org/web/20240628100227id_/https://arxiv.org/list/cs/new) | 左侧控制 | Friday 28 June 2024，365 New / 56 Cross / 249 Replacement |
| [06-28 16:02:43](https://web.archive.org/web/20240628160243id_/https://arxiv.org/list/cs/new) | 窗内开端 | 同日、同三栏 |
| [06-29 10:01:14](https://web.archive.org/web/20240629100114id_/https://arxiv.org/list/cs/new) | 窗中 | 同日、同三栏 |
| [06-29 15:33:50](https://web.archive.org/web/20240629153350id_/https://arxiv.org/list/cs/new) | 窗内末端 | 同日、同三栏 |
| [06-29 16:19:45](https://web.archive.org/web/20240629161945id_/https://arxiv.org/list/cs/new) | 右侧控制 | 同日、同三栏 |

五份直接原件均 HTTP 200，解压后各 1,977,186 字节，同 SHA-256 cba857818d2bf02997c812fbb75769b0bc0813615898a187dd11e09d91c13b0e。按原三栏顺序解析 670 个 ID，去重仍 670。将每行编码为 New、Cross 或 Replacement 加冒号加版本无关 ID，换行拼接，SHA-256 为 665d4d8e3c13473449d26978616b6b52a454d9e2e11fb82182295bc38d113fee。分栏首尾分别为 2406.18536–2406.19396、2406.17552–2406.19378、1911.02142–2406.18069。这里验证旧榜覆盖范围，无需把旧论文当作本日逐项审阅队列。[06-28～30 CDX 同一入口](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20240628&to=20240630&output=json&filter=statuscode%3A200) 返回 228 条，其中本窗 73 条，全为原摘要 WGRLEKQA4BWFXIY32VZTXPSPXYVC3GHI。直接抓原件验证其内部日期。

[DataCite 本窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-06-28T16%3A00%3A00Z%20TO%202024-06-29T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1) 返回 total=0，使用独立参数 client-id=arxiv.content 与相同日窗口径，前一北京日 862，后一北京日 0。[OAI CS UTC 06-29](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-29&until=2024-06-29&set=cs) HTTP 200，noRecordsMatch。相同入口的 UTC 06-28 返回 383 个 record，06-30 亦 noRecordsMatch。OAI datestamp 和 DOI 注册都只作边界交叉证据。[存档的同期 arXiv 公告说明](https://raw.githubusercontent.com/arXiv/arxiv-docs/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md) 的常规公告按美国东部时间 Sunday–Thursday。UTC 06-29 的当期原榜直接支持无独立常规批次。

## 具名 Git 差分与归属

对下列 12 个 Git 仓，用 since=2024-06-28T16:00:00Z、until=2024-06-29T15:59:59Z 的正常网页提交过滤后，再校返回 committedDate。两家族的 public PR 和实际 merge 来自机器可读 createdTime/mergedTime 字段，commit 对象本身不单独当作公开时间。

- Llama3 为 0，Cookbook 为 21 个窗内对象。Qwen1.5、Qwen2-VL、DeepSeek-V2、DeepSeek-Coder、MoonshotAI-Cookbook、ChatGLM3、CogVLM2、CogVLM、ERNIE 均为 0。GLM-4 原页返回两条，OpenVINO 对象的 06-28T08:09:51Z 落于左侧，剩一条主合入。原锚可见 [GLM-4 同查询](https://github.com/zai-org/GLM-4/commits/?since=2024-06-28T16%3A00%3A00Z&until=2024-06-29T15%3A59%3A59Z)。
- Meta [Cookbook #577](https://github.com/meta-llama/llama-cookbook/pull/577) 06-27T20:21:45Z 首开，北京时间 06-28 04:21:45。主合入 f01bbe233d27673eb441e36f51003274d791b9fa，06-28T18:51:19Z（北京时间 06-29 02:51:19）。[精确 patch](https://github.com/meta-llama/llama-cookbook/pull/577.patch) SHA-256 2d68d709cea2c3f52f88146fc78efa22979e24acf8b34dc235da4a19b832bb51，示例里将 stream 的字符串替为布尔值、从 MODEL_PATH 选 tokenizer，并为普通文本与 Chat 保持相应 API 路径与样例配置。源兼容决定来自较早的 PR。06-29 只证入主线，没有同日新增实测、服务运行时、模型质量或额外打包发布。
- Meta [#575](https://github.com/meta-llama/llama-cookbook/pull/575)、[#576](https://github.com/meta-llama/llama-cookbook/pull/576)、[#578](https://github.com/meta-llama/llama-cookbook/pull/578) 北京 06-28 开、北京 06-29 合。#575 大范围移目录、改相对路径、删除冗余 bundled tokenizer，连同基准脚本移动核对。跟变更的是依赖资产路径和测试路径，未见增加 tokenizer 算法或运行证据。#576 收原集成样例，窗内后续三个 notebook 修改仅换 Colab 链。#578 整理 quickstart 与 CodeLlama 入口。
- Meta [#581](https://github.com/meta-llama/llama-cookbook/pull/581) 与 [#582](https://github.com/meta-llama/llama-cookbook/pull/582) 开合都在北京 06-29。#581 是 3p_integrations 目录、相对链接和静态资源更新。#582 把已有 LlamaIndex notebook 移到集成目录，移走旧 Agents 目录的重复材料，并移动 prompt engineering notebook。另一个 [7439b9d 精确补丁](https://github.com/meta-llama/llama-cookbook/commit/7439b9df2c78dc409eadf581a6cee2e02f20769e.patch) 补三项演示依赖、移除 aiofiles，说明 DirectoryLoader 对额外格式需另装依赖。纯发行/示例配置，无新的检索、训练或集成机制，未实际运行安装。
- GLM-4 [#242](https://github.com/zai-org/GLM-4/pull/242) 06-26T03:39:02Z 首开，前窗完整小时公共 PR 事件也在 03:39:03Z。[唯一精确补丁](https://github.com/zai-org/GLM-4/pull/242.patch) 为 bee81e673c4a4c23ab5f2d76a9a569c6576e7fd6，SHA-256 d1d0c263bbad3885ff640bae7e8342cf6cdede109eafbc1a0f853fc61a80f4fd。实际在普通 composite demo 中整理前序 system message、历史与提示构建，工具头改为按条件纳入。06-28T17:53:43Z（北京时间 06-29 01:53:43）合入 aa6c942c19d656c6cffed7392607d8e3e9b0b748。已公开的同一 patch 未作为新主张，无 API 服务线上结果或新权限。
- GLM-4 [d8828b19 精确 patch](https://github.com/zai-org/GLM-4/commit/d8828b19fd846774b6c055b97a652f8ebc62fa2d.patch) 实际含 IR 转换和 CLI，原 README 的官方提示也标 06-28，包和转换对象不属于此窗口。[associated PR](https://api.github.com/repos/zai-org/GLM-4/commits/d8828b19fd846774b6c055b97a652f8ebc62fa2d/pulls) 当次 200 空。将上一日日期对象交接，未以对象解决精确 public push 首见。

## 机构检索停点、时序及具名排除

- OpenAI RSS 解析 1,440 个时间。从当前完整 PyPI JSON 读取每版本最早分发时间，OpenAI 484、Anthropic 247、ERNIE Bot 18、Qianfan 75 个可定时版本中本窗分别为 0。今存日级 RSS/API 日志不能补全 2024 研究目录。Anthropic [同期 News 左侧回放](https://web.archive.org/web/20240628002042id_/https://www.anthropic.com/news) HTTP 200，234,429 字节，SHA-256 4d073bdb15f23d49d7e05a287fa49744a056aaa638c20c7c9e7642090fe2c99f，已出现 [Projects](https://www.anthropic.com/news/projects) 与 Claude 3.5 Sonnet，前者原稿日期为 06-25。
- 2024-06-28～30 的 CDX 正常精确 URL 查询，在 OpenAI Research、Anthropic Research、DeepMind Publications p4、Meta Research、DeepSeek 首页、Kimi 博客、Z.ai Research、ERNIE 中文技术博客、MiniMax 英中博客未返回 200 捕获。Anthropic News 单有上述左侧捕获。Meta Engineering 06 月页、Kimi changelog 也未检出同期 200 原捕获。现行入口正常读取，仅支持有日期的可见范围与具名项目，无完整历史声明。
- Google [Vertex 2024-06-28 条](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_28_2024) 已提 Hex-LLM、TPU 多芯片并行、量化与动态 LoRA。行是官方日期标签。到 [07-26 的技术原稿](https://cloud.google.com/blog/products/ai-machine-learning/hex-llm-on-tpus-in-vertex-ai-model-garden/) 才有详细技术对照。较早和较晚角色分别保留，不把扩适配清单、首次模型发布和服务上线合并。DeepMind 两历史分页、Google Research 年度和月度读取未补齐目标日论文目录。
- DeepSeek [官方 06-28 日志](https://api-docs.deepseek.com/zh-cn/updates/#时间2024-06-28) 指 deepseek-chat 托管子版本升级。[HF 0628 原库](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2-Chat-0628) 的 createdAt 是 07-18T02:47:09Z，[首个权重目录上传对象](https://huggingface.co/deepseek-ai/DeepSeek-V2-Chat-0628/commit/634e29e7661eba49d468e37ba5e9c7656e7683a5) 是 07-18T07:48:53Z。名称与对象钟分开，均没有把模型权重定位到 06-29。此处不将 HF 对象时间当首次开放分钟。
- Kimi [官方 06-28 日志](https://platform.kimi.com/blog/posts/changelog#2024年6月28日) 的账号/运营条与早文登记无 06-29 新协议证据。[长文本首篇](https://platform.kimi.com/blog/posts/introduction-to-context-caching)、[首个示例](https://platform.kimi.com/blog/posts/enhance-kimi-api-bot-with-context-caching) 当前目录分别标 06-19、06-26。正式 [Context Caching 公测](https://platform.kimi.com/blog/posts/context-caching) 为 07-01 独立角色。百度千帆 2024 的 06-28 到 07-01 之间无 06-29 更新行，两类 SDK 当前分发也不在窗。
- Seed [2024 年度论文数据](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true&locale=en) offset 0/20/40 返回 19/18/10，offset 60 空。合计 47，声明 52。按北京时间目录时钟，offset 20 覆盖 10-02 至 05-02，06-29 记录 0。[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true&locale=en) 回 2，声明 31，20/40/60 空。MiniMax 的中文及英文相同模式 p8/p9/p10 为 6/5/0，p9 hasMore=false，部分旧项仅媒体外链；这些停点没有还原本日官方旧目录。
- BAAI [官方 release log](https://github.com/FlagOpen/FlagEmbedding/blob/master/README.md?plain=1) 直接标 BGE-Multilingual-Gemma2 为 07-26， [HF 历史](https://huggingface.co/api/models/BAAI/bge-multilingual-gemma2/commits/main) 最早两个对象 07-25T16:55:46Z 与 17:22:56Z，均是北京 07-26。具名相邻模型不属于 06-29。[ISCA 2024 计划](https://www.iscaconf.org/isca2024/program/) 将 06-29、06-30 列为当地 workshop 与教程日期，已知论文的主会日程不在本窗。会程页不证明共用内容的新发布日期和实现。
- 用户停用的腾讯混元整源、同身份，及已知需要验证或授权的入口未访问。本旁证中历史完整性保留按报告 §5 恢复，现有原件未支持正向候选，也无 Books 改动。
