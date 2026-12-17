# 2023-09-28 Daily：2023-09-27 来源窗

北京时间 2023-09-27，UTC `[2023-09-26T16:00:00Z,2023-09-27T16:00:00Z)`。不使用 Catchup，不访问暂停来源；Mistral 是已知具名发行，不顺带检查周频目录。

## arXiv

- [同期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：本批最早名义公告 09-27 00:00Z，美东前后截止为周一/周二 14:00。exact CS new 09-25～28 无。 [CS recent 09-27 18:42:30Z 原件](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent)正文为 `Wed, 27 Sep 2023 (showing first 25 of 364 entries)`，ID 前端 2309.15117、停止 2309.15049；在这 25 项中直接见 2309.15112 与 2309.15098。抓取时刻在窗外，但原栏日期可复核；没有保存全 364 项或 Cross/Replace。
- [DataCite 2309 月前缀查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-26T16%3A00%3A00Z+TO+2023-09-27T16%3A00%3A00Z%5D&page%5Bsize%5D=1) 777 项；按同一日期与 DOI 条件，对 `titles.title` 的 language model/multimodal/foundation model/inference/mixture of experts/retrieval augmented/diffusion model/vision language/transformer/attention/quantization/kernel/speculative/cache 求或，40 项，`page[size]=100` 读至一页末。原榜补检限真页 25 项，不全量审普通领域文。例：`2309.15025` 综述未发现新的独立机制反证；`2309.14704` 是特定视口预测、`2309.14500` 是领域应用，题名足以排除主线；不取风险主题的操作性内容。

| v1 原件 | 提交 UTC | DOI 登记 UTC |
| --- | --- | --- |
| [2309.14509](https://arxiv.org/abs/2309.14509v1) | 09-25 20:15:57 | [09-27 01:21:54](https://api.datacite.org/dois/10.48550/arXiv.2309.14509) |
| [2309.14525](https://arxiv.org/abs/2309.14525v1) | 09-25 20:59:33 | [09-27 01:22:19](https://api.datacite.org/dois/10.48550/arXiv.2309.14525) |
| [2309.14592](https://arxiv.org/abs/2309.14592v1) | 09-26 00:58:36 | [09-27 01:23:52](https://api.datacite.org/dois/10.48550/arXiv.2309.14592) |
| [2309.14717](https://arxiv.org/abs/2309.14717v1) | 09-26 07:22:23 | [09-27 01:26:49](https://api.datacite.org/dois/10.48550/arXiv.2309.14717) |
| [2309.15098](https://arxiv.org/abs/2309.15098v1) | 09-26 17:48:55 | [09-27 01:35:30](https://api.datacite.org/dois/10.48550/arXiv.2309.15098) |
| [2309.15112](https://arxiv.org/abs/2309.15112v1) | 09-26 17:58:20 | [09-27 01:35:50](https://api.datacite.org/dois/10.48550/arXiv.2309.15112) |

登记主体均为 `arxiv.content/findable`，与公告最早界一起定北京时间 09-27，不当实际公开分钟。

## 机构日期与工件

- Meta 分开 09-27 机构公开日期与 arXiv。[Emu v1](https://arxiv.org/abs/2309.15807v1) 09-27 17:30:19Z 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.15807) 09-28 07:04:31Z；[Effective Long-Context v1](https://arxiv.org/abs/2309.16039v1) 09-27 21:41:49Z 提交，已越过周三 cutoff，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.16039)为 09-29 01:27:07Z。两者都不算本窗 arXiv v1；作者页标 09-27 所支持的公开命题另计。实际点击两份机构 PDF 都访问失败；后发 v1 只辅助分清确切机制和现有声明，不能冒充已取同日 PDF。
- Mistral 官方标 09-27，原作者短帖 [1706877320844509405](https://x.com/MistralAI/status/1706877320844509405) 所载基座分发与作者后来提供给 [Stanford FMTI](https://crfm.stanford.edu/fmti/May-2024/company-reports/Mistral_Mistral%207B.html)的“先经该帖分发”一致。Hub 基座确版快照 09-27 14:16:15Z；更早上传不自动变公开。Instruct 有 09-27 14:31:52Z 初始提交和一组 README 编辑，已见模型上传 16:12:57Z 跨北京右界；该仓不能独证权重当窗可取。分别保存公告、基座确版和 Instruct 尽早分发的可见性条件。
- [InternLM 作者旧版 News](https://github.com/InternLM/InternLM-XComposer)明记 09-27 评测代码；[机构历程](https://internlm.intern-ai.org.cn/)另记 09-20 开源 XComposer。二者与本窗论文定日不冲突，代码与论文不增加家族数。
- [OpenAI 09-27 产品变更](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)只证浏览重新可用及来源链接，不采用抓取执行细节。Google 当月 Research 近邻 09-26、09-28 仍不能替深度研究目录；百度月表 09-26 与 09-28 夹窗。

## 本窗续查

- 前轮 Meta 下载阻塞已部分解除：直接从两张机构页取 `Download the Paper` 的当前签名链接，实际 HTTP 200 `application/pdf`。Long-Context 23 页、SHA-256 `aa70c029…`，PDF `CreationDate/ModDate=2023-09-26 16:27:17Z`，与 arXiv v1 的 `eea0a898…` 文字实差包含 §3.1 增补 Rozière/Code Llama 引用；机构文件与 §3–4/表 4 重读。Emu 13 页、SHA-256 `048f73f1…`，编译 `2023-09-27 18:26:07Z`，已过当窗，机构稿与后发 v1 去 arXiv 页眉、忽略空白后的 PDFKit 文本 SHA-256 同为 `ec0ace4c…`，不是相同 PDF 字节或逐像素证明。历史当日可见的基础命题仍据机构日期与作者披露，已不需要把下载失败列为阻塞；要确认当日完整显示，需当时快照。
- [Meta 自有 Beta 公告](https://about.fb.com/news/2023/09/introducing-ai-powered-assistants-characters-and-creative-tools/)当日披露定制模型用 Llama 2 等研究为基础、文本实时信息依 Bing、美国 Beta 正开始，部分扩展仍是预告；助手和 Emu 共同产品使用不重复计生成模型，也不从功能清单推断排序/安全执行机制。Bard 扩展原件是 09-19，后来的政策更新不反填本窗。
- 本窗查 GitHub 官方页结构化分组（`2023-09-26T16:00:00Z` 到 `2023-09-27T16:00:00Z`）：Moonshot master `4501715…`、ChatGLM2 main `cb8e8b4…`、ERNIE release/v1.5 `c5d8c03…` 各有效且空。Qwen 与 VL 分别仅 `94826ab`（北京 11:06:28，中文缓存文档）和 `00f56cf`（10:53:27，日文 README）在窗；补丁不改代码，日文的性能文字不以翻译时钟重发。Seed US type 1 2023 年 11/11 停，近邻 09-09/10-20，类型 2 空不当阴性。
- DataCite 777 当窗登记与 stat.ML 月榜 344 唯一 ID 实交 11 条。另用别名 `reranking` 补入 [2309.15088v1](https://arxiv.org/abs/2309.15088v1)：提交 09-26 17:31:57Z，最早 09-27 00:00Z，[`arxiv.content/findable` 上界](https://api.datacite.org/dois/10.48550/arXiv.2309.15088)09-27 01:35:17Z。[ConPET v1](https://arxiv.org/abs/2309.14763v1) 09-26 08:52:04Z 投稿，最早 09-27 00:00Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.14763)09-27 01:27:52Z，二者均在 09-27 北京日。
- [LLMCarbon v1](https://arxiv.org/abs/2309.14393v1) 09-25 14:50:04Z 投稿，早于当日 18:00Z 截止，最早可在 09-26 00:00Z 公告；[`arxiv.content/findable` 上界](https://api.datacite.org/dois/10.48550/arXiv.2309.14393)为 09-27 01:19:10Z，跨北京日，不入选。已读 §4–6：区分运行排放与按使用份额分摊的制造排放，T5 的 0.64 对 0.66 tCO₂eq 是依赖硬件、20.4 天和五年寿命假设的估算，不是逐设备实测。该阅读不计本窗证据；有同期公告或可定首次匿名公开的原件才重开。
- 三套 14B Hub 在窗 2/2/2，VL-Chat 的 50 条在窗 0。14B `fa98d75` 06:42:48Z → `a6e3f8f` 11:29:06Z、14B-Chat `8da9235` 06:43:05Z → `091b76e` 11:29:17Z、Int4 `b980709` 06:43:20Z → `5d52159` 11:29:28Z，均为 UTC 09-27。`modeling_qwen.py` 逐阶段三仓同哈希，分别 `928a5253…` / `a69d61ff…`；首版本身已改加载和 guard、末版另改 FlashAttention padding。父版比的是 09-26 最晚 `a5c7dd6` 对 09-27 首版，及该首版对本日末版，不把跨日累计差分当单事件。

## 本窗来源收束

- Google：[Research 博客 2023-09 月档](https://research.google/blog/2023/09/)实取 200、10 个日期卡片，09-06 到 09-28，窗邻 09-26 与 09-28；[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)实取 200，从秋季条目顺序读到 10-02 后直接为 09-23。Bard Extensions 保原 09-19，不从近邻或产品功能推本日新机制。只关闭这两个有日期目录的同窗检查。
- DeepSeek：[组织仓库早序](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=3) HTTP 200，最早三仓为 DeepSeek-Coder 10-20 06:38:01Z、DreamCraft3D 10-23 07:40:20Z、awesome-deepseek-coder 11-06 04:51:04Z；[创建日至 09-27 的公开仓库查询](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+created%3A%3C%3D2023-09-27&per_page=20) HTTP 200，`total_count=0`、`incomplete_results=false`。09-25～29 的 [www 根域 CDX](https://web.archive.org/cdx/search/cdx?url=www.deepseek.com%2F&from=20230925&to=20230929&output=json&filter=statuscode:200)及裸域同条件均 HTTP 200 空数组。仓库结果不证明机构没发布；同窗带日期官网目录、具名公告或作者正文才重开。
- MiniMax：[英文博客](https://www.minimax.io/blog)登记为现代目录，不回填 2023。对 `www.minimax.io/blog`、`www.minimaxi.com/blog`、`api.minimax.chat/` 分别做与 DeepSeek 相同的日期/状态 CDX，各为 HTTP 200 空数组；[公开仓库日期过滤](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A%3C%3D2023-09-27&per_page=20)为 200/0、非截断。缺同期官方内容，保留日窗，不把搜索空代零发布。
- 相同 CDX 条件下，Moonshot 的 `platform.kimi.com/blog`、Z.ai 的 `www.zhipuai.cn/zh/research`、Seed 的 `seed.bytedance.com/en/research`、ERNIE 的 `ernie.baidu.com/blog/zh/` 均 HTTP 200 空数组。复用上节的分支、论文末页与平台日期边界；需恢复同窗作者带日发布或相应官方历史目录时，仅重开该源。未访问暂停源。

## arXiv 具名补查与停止点

- [按客户端与注册时间限定的 DataCite 完整单页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-09-26T16%3A00%3A00Z+TO+2023-09-27T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000) 为 `total=777,totalPages=1`；实得 777 个唯一 DOI，全部 `arxiv.content` 和 `findable`。按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的 arXiv 分类标签并集 269 个。在此前 40 条题名主题查询之外，选训练/推理架构、异构调度、Agent 恢复、示例生成和校准、视频布局/时间生成、视觉读出/索引和适配为补查切片；用词面及语义选具名，再读 20 个相关或含糊确版题摘，不把 269 或 777 当作全量题摘审阅或引用时钟。
- [CS recent 09-27 栏](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent) 重取 200，原分组为 `Wed, 27 Sep 2023 (showing first 25 of 364 entries)`，25 个唯一 ID 从 `2309.15117` 到 `2309.15049`，直接含 `2309.15088 / .15091 / .15103`。09-25～29 的 CDX 中，CS recent 的 `skip=25&show=25`、`skip=50&show=25`、`skip=0&show=2000` 为 HTTP 200 空数组；实际尝试 `skip=25` 和 2000 回放分别跳到 2024-06 和 2024-05，不能用。export/www 的 CS new、cs.CL/new、cs.DC/new 与旧 `export.arxiv.org/rss/cs` 有效空；CV/new 唯一回放为 [09-25 批](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new)，实见三个 Mon 25 Sep 标题，并非本窗。未恢复的只能保留为历史后页和带类型公告缺件，不由登记补证 Cross/Replacement。LLMCarbon 不在已恢复的片段内，仍按原跨日区间保留。
- [HF 日期接口](https://huggingface.co/api/daily_papers?date=2023-09-27) HTTP 200，5 个 arXiv ID：`.14717/.15103/.14509/.14592/.15098`；实跟 [Link next](https://huggingface.co/api/daily_papers?date=2023-09-27&p=1) 为 200/空、没有新 Link。LaVie 已按独立 arXiv 原件和下表归属，其余与原清单合并。聚合日不作公告日。
- LLMCarbon 定点追到作者 [MLCarbon](https://github.com/SotaroKaneda/MLCarbon)：[历史 README](https://github.com/SotaroKaneda/MLCarbon/blob/e9f7c855995cf8e9572d47e9c59e3d4292434e5d/README.md) 的提交时钟为 09-24 19:02:06Z，只提论文名称，未链接完整确版；同树唯一 PDF 是一页参数/硬件拟合图，不是论文。仓库 releases API 实得空；从现行 README 追到 [OpenReview 记录](https://openreview.net/forum?id=aIok3ZD9to)，当期公开时间未取得，官方 notes 两个入口均 403。工具、图表和提交钟不替正文首公开。保持原跨日保留；只用含公告类型的当期 arXiv 原件或可核日期的匿名可见全文重开。

新增十项下表的精确 v1 投稿全在 `09-25 18:00Z` 截止之后、`09-26 18:00Z` 截止前；共同最早公告界 `09-27 00:00Z`，与各行登记最晚上界均落北京 09-27。
`.14425` 的唯一 v1 只晚过前批截止 3 秒，不能按常见日期近似；其 v2 `09-27 02:46:20Z` 与 LaVie v2 `09-27 03:51:52Z` 都已过本批提交截止，不把后版内容倒入。同一 DOI 登记不再给 v2 定分钟。

| 确版 | 提交 UTC | 09-27 DOI 登记 UTC |
| --- | --- | --- |
| [2309.14425v1](https://arxiv.org/abs/2309.14425v1) | 09-25 18:00:03Z | [01:19:54Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14425) |
| [2309.14494v1](https://arxiv.org/abs/2309.14494v1) | 09-25 19:42:16Z | [01:21:33Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14494) |
| [2309.14675v1](https://arxiv.org/abs/2309.14675v1) | 09-26 05:03:13Z | [01:25:49Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14675) |
| [2309.14681v1](https://arxiv.org/abs/2309.14681v1) | 09-26 05:10:08Z | [01:25:57Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14681) |
| [2309.14771v1](https://arxiv.org/abs/2309.14771v1) | 09-26 09:06:39Z | [01:28:03Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14771) |
| [2309.14859v1](https://arxiv.org/abs/2309.14859v1) | 09-26 11:36:26Z | [01:30:03Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14859) |
| [2309.14928v1](https://arxiv.org/abs/2309.14928v1) | 09-26 13:35:31Z | [01:31:39Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14928) |
| [2309.14999v1](https://arxiv.org/abs/2309.14999v1) | 09-26 15:13:09Z | [01:33:17Z](https://api.datacite.org/dois/10.48550/arXiv.2309.14999) |
| [2309.15091v1](https://arxiv.org/abs/2309.15091v1) | 09-26 17:36:26Z | [01:35:21Z](https://api.datacite.org/dois/10.48550/arXiv.2309.15091) |
| [2309.15103v1](https://arxiv.org/abs/2309.15103v1) | 09-26 17:52:03Z | [01:35:38Z](https://api.datacite.org/dois/10.48550/arXiv.2309.15103) |

具名排除（以下不作候选公告归属，不补做无关评分）：

- [2309.14683v1](https://arxiv.org/pdf/2309.14683v1) §3 只在小型 GPT-2 + U-Net 上展示 UCF101 低分辨率原型、每类少量视频的样例；无可分辨“去噪图像进入序列”与普通视频模型取舍的同预算比较。[2309.14774v1](https://arxiv.org/abs/2309.14774v1) 把既有适配器组合迁入手机截图 caption，并未给一种新的写入接口或跨任务适配边界。[2309.14726v1](https://arxiv.org/pdf/2309.14726v1) pp. 1–3 是端—专家—通用模型的分工设想，无可核调度、驻留或设备对照，不拿隐私/实时愿景作事实。
- [2309.14718v1](https://arxiv.org/abs/2309.14718v1) 是不同环境动态下训练委派策略的学习实验，并非给模型工具权限、接手或运行时状态新增证据。[2309.14837v1](https://arxiv.org/abs/2309.14837v1) 是特定烹饪技能的递归传感配权及示教，[2309.14945v1](https://arxiv.org/abs/2309.14945v1) 将既有 LLM 接到 ROS2 和 PDDL planner，均不把领域组合当通用规划/执行机制。
- [2309.14756v1](https://arxiv.org/pdf/2309.14756v1) 仅看 Tables 3–4 的评价边界：在定义好的生成集及 ImageNet 对照上比较单图统计，固定混合人口不证明自然输入上的通用真实性，亦不使训练中所优化的代理成为独立品质证据。不采用生成或检测规避办法。[2309.14972v1](https://arxiv.org/abs/2309.14972v1) 的训练集重写需要形状程序的领域规则与重建验收；[2309.15079v1](https://arxiv.org/abs/2309.15079v1) 为驾驶模拟的专家轨迹原语搜索；[2309.15086v1](https://arxiv.org/abs/2309.15086v1) 是限定动作/副词标签的组成检索与划分。各有任务贡献，但不从这些定制语言、控制器或标签迁出新的基础模型系统验收规则。已有记录的综述与非主线排除沿用，不重开本窗隐含配额。

## 运行时具名补查

- [llama.cpp master 的精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-26T16%3A00%3A00Z&until=2023-09-27T16%3A00%3A00Z) 实读 `payload.commitsRefRoute` 的 6 个结果，`hasNextPage=false`；将返回的当地时区逐条转 UTC，只有 [#3340](https://github.com/ggml-org/llama.cpp/commit/ffe88a36a913e5792aa383f0726bdbcf632e7191.patch) 15:30:36Z、[#3342](https://github.com/ggml-org/llama.cpp/commit/527e57cfd8a9a26bf622c0510c21c2508a24be26.patch) 15:34:32Z、[#3152](https://github.com/ggml-org/llama.cpp/commit/dc6897404e141c74cbbf8030ecfebd74e1815411.patch) 15:48:33Z 落在北京 09-27。#3340 的 README 新增 Llama 2 70B PPL/大小表并指向既有 k-quants PR，不重报旧实现，不把 PPL 或存储 GiB 当墙钟；#3342 在 CMake/Make/Swift Package 加 Accelerate LAPACK 编译宏消告警，不据静态补丁认证系统兼容；#3152 把 Metal 日志接入回调及 bench 的空日志入口，不改算子或调度。三条只记来源。
- 返回的 #3341 `16:18:07Z`、#3290 `16:25:12Z`、#3364 `18:45:20Z` 均为北京次日，保留原点，不把这些 GGUF key / converter 的正确性变化扩进本窗。本日不跟另一天项目事件，不用 Catchup。
