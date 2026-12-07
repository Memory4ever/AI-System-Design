# 2024-03-24 Daily：03-23 北京时间发现依据

- 窗口：`2024-03-23 Asia/Shanghai`，对应 `2024-03-22T16:00:00Z` 至 `2024-03-23T16:00:00Z`（不含右端）。本历史补跑检查于 2026-12-03 09:18 左右（`+08:00`）；重取/读取日期不作为首次公开日期。
- 主题：架构、上下文与生成、后训练、量化/加载、并行/运行时、服务治理、评价、RAG/Agent、表征/多模态/VLA。不用 Catchup，不扫描每周组；暂停项不访问、不用等价材料回填。先按事件和精确版本归并，再筛贡献。

## arXiv 公告边界

按[历史日程与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，常规公告在美东周日到周四晚；2024 年该周使用 EDT，最近两个常规点为周四 `03-21 20:00 EDT` → 北京时间 `03-22 08:00`、周日 `03-24 20:00 EDT` → 北京时间 `03-25 08:00`。以[存档定位接口](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240323060000)定位并回读实际 `id_` HTML，而非把捕获日期当公告日期。`find-board.rb` 在 `03-23` 无榜只作入口定位；实际五份窗内捕获才是对旧榜持续可见的正面证据：

| arXiv CS 原件捕获（UTC） | 公告标签 | 新 / 交叉 / 替换 | 原件 SHA-256 |
| --- | --- | --- | --- |
| [03-22 16:18:09](https://web.archive.org/web/20240322161809id_/https://arxiv.org/list/cs/new)、[03-23 00:02:55](https://web.archive.org/web/20240323000255id_/https://arxiv.org/list/cs/new)、[06:02:47](https://web.archive.org/web/20240323060247id_/https://arxiv.org/list/cs/new)、[12:02:53](https://web.archive.org/web/20240323120253id_/https://arxiv.org/list/cs/new)、[15:57:20](https://web.archive.org/web/20240323155720id_/https://arxiv.org/list/cs/new) | Fri 22 Mar 24 | 384 / 45 / 270（同一份，不相加） | `ff96da374f6046a8097f9829c41472576b6cefc45297d60c0ce6b25227ffae27` |
| [03-26 00:03:24](https://web.archive.org/web/20240326000324id_/https://arxiv.org/list/cs/new) | Mon 25 Mar 24 | 397 / 42 / 237 | `5cf1078f7acabc62b5b8ce00384aa35b140c2d3e9020ce27f618128e81d0000a` |

这里只查相邻榜的分组/日期，以及其与登记样本的交集，不把 1,375 条窗外榜行放进本日题摘队列。以 [DataCite REST](https://api.datacite.org/dois) 的独立参数 `client-id=arxiv.content`、`page[size]=5`、`query=registered:[<UTC 起始> TO <UTC 末端>]` 实际查询。查询只覆盖 API 的当前可发现登记，不是 arXiv 对外发布流水：

| 北京时间 / 控制 | 实测 UTC 闭区间 | `meta.total` | 本页回读 |
| --- | --- | ---: | --- |
| 03-23 本日 | `2024-03-22T16:00:00Z` → `2024-03-23T15:59:59.999Z` | 0 | 空数组，无下一页 |
| 03-22 正控 | `2024-03-21T16:00:00Z` → `2024-03-22T15:59:59.999Z` | 1,168 | 5/5 `findable/arxiv.content`，如 [`2403.13850`](https://api.datacite.org/dois/10.48550/arxiv.2403.13850) `2024-03-22T03:15:29Z`，同周五新公告原件；抽看题摘为流体领域应用，未纳入 |
| 03-25 后界正控 | `2024-03-24T16:00:00Z` → `2024-03-25T15:59:59.999Z` | 761 | 5/5 同 client/state；如 [`2403.15191`](https://api.datacite.org/dois/10.48550/arxiv.2403.15191) `2024-03-25T02:04:35Z`，同周一新公告原件，为加密账本应用，不纳入 |
| 周一美东晚公告后的控制（北京时间 03-26） | `2024-03-25T23:59:00Z` → `2024-03-26T15:59:59.999Z` | 1,621 | 5/5 同 client/state；如 `2403.16619` `2024-03-26T04:13:55Z`，绝非本日 |

控制证明查询不是恒空，不把登记时刻写成公告时刻。窗内同榜、常规日程、登记检索与公开状态关键词补检共同支持“未识别可归属本窗的新 arXiv 公告”；无法据此排除所有点间特发、后补登记或并非 arXiv 公告的作者早稿，不用 submission day 或替换 metadata 补空。仅获具名本日官方异常公告、同版首公开或特发通知时重开。

## 每日机构来源：本日切片与停止点

| 来源 | 校验入口 / 停止点 | 本窗结果与限制 |
| --- | --- | --- |
| OpenAI | [官方 News RSS](https://openai.com/news/rss.xml) 读全部 `Mar 2024` 的 `item/pubDate`，最近前后为 [JetBrains](https://openai.com/index/jetbrains) `03-21T07:00Z`、[Sora first impressions](https://openai.com/index/sora-first-impressions) `03-25T00:00Z` | 本日无命中；后者亦非实验/机制首稿，不是边界内替代 |
| Anthropic | [Research](https://www.anthropic.com/research) / [Newsroom 的 alignment 历史切片](https://www.anthropic.com/news?subjects=alignment)，官方查找 `03-22/23/24` 的 Claude/agent/eval/interpretability；已校原始 [Claude 3](https://www.anthropic.com/news/claude-3-family) `03-04`、[Claude 3 Haiku](https://www.anthropic.com/news/claude-3-haiku) `03-13` | 无可归属的本日技术事件；动态 Research 列表不作完整历史镜像 |
| Google AI | [Google Research 2024 年 3 月的日期归档](https://research.google/blog/2024/03/)，查看 `03-19 ScreenAI`、`03-20` 相邻发布到 `03-28 AutoBNN`；DeepMind [Blog 历史第 9 页](https://deepmind.google/blog/?page=9)，读取进入并离开 `March 2024` 分组，原页列 TacticAI/SIMA；另以作者域限日主题补检 | 用途领域论文或已早发模型不重入；无本窗具名新增；月底条目没有回填到本日 |
| Meta / FAIR | [AI at Meta 历史第 8 页](https://ai.meta.com/blog/?page=8) 的 `V-JEPA`、`03-20 SceneScript` 与 `04-11 OpenEQA` 等近窗相关卡片，另查作者域 03-22/23/24 | SceneScript 日期窗外，无本窗技术增量，不能用近期同题索引作时间证据 |
| Qwen | [Blog 历史第 8 页](https://qwenlm.github.io/blog/page/8/)，边界为 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) `02-04`、[Qwen1.5-MoE-A2.7B](https://qwenlm.github.io/blog/qwen-moe/) `03-28` 和 32B 的 `04-02`；查到该页的 `February 2024` 分组 | 本窗未见机制发布；博客日不替代早期模型仓公开日 |
| DeepSeek | 当前主页未提供可跨回本日的历史序列；回 [DeepSeek-VL 作者 release](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) 的家族入口，配合作者域精确日期补检 | VL 模型/演示 `03-11/13/14`；未识别本日新增，只限可访问作者记录 |
| Kimi / Moonshot | [官方 Blog](https://platform.kimi.com/blog) 历史可见条目最早到 `2024-05-29`，用 [作者仓](https://github.com/MoonshotAI) 与日期/长上下文定点查询补边界 | 现存 Blog 不能覆盖 `03-23`；未见同日可核机制正文，保留历史目录缺口 |
| 腾讯混元 | 用户已暂停 | 不访问，不纳入覆盖或替代源 |
| Z.ai / 智谱 | [Research](https://www.zhipuai.cn/zh/research) 与[发布说明](https://docs.z.ai/release-notes/new-released) 描述可见材料；用[作者 GLM-4 技术稿 v1](https://arxiv.org/html/2406.12793v1)和 [GLM-4 开放家族](https://github.com/zai-org/GLM-4) 区分早期服务与六月材料 | 无具名本日命中；当前目录/发布说明不能证明覆盖 2024-03-23 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[Public papers](https://seed.bytedance.com/en/public_papers) 和 [ByteDance-Seed](https://github.com/ByteDance-Seed)；重新按本窗过滤已经实取的公开 JSON binding 响应，type=1 token 0/20/40 分别 `19/18/10`，末页 `has_more=false`，总 `47/52`；type=2 0/20 `2/0`、到终点，总 `2/31`（额外 token 40 仍空） | type 1 的 `PublishDate` 毫秒按北京时间仅有 03-02/10/20（ID 26/220/75）；可见记录无本日，`total` 差不能当漏报数量或空日证据，不外推到未返回集 |
| Baidu ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) / [Research](https://ernie.baidu.com/zh/research)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 及精确日期/家族检索 | 可见新目录与当前 ERNIE 4.5 库不是 2024 档；未找到本日具名技术原文，保留历史切片限制 |
| Xiaomi MiMo | [作者项目](https://github.com/XiaomiMiMo) 与[首代 MiMo 报告](https://arxiv.org/abs/2505.07608)，时间均在 2025 | MiMo 研究源对本窗不适用，不代说整个小米没有其他研究 |
| MiniMax | [英文](https://www.minimax.io/blog) / [中文](https://www.minimaxi.com/blog) 作者 Blog 可见卡片下界分别 `2025-10-27` / `2025-01-15`；[组织仓](https://github.com/MiniMax-AI) 与 [Agent 技术 Blog](https://agent.minimax.io/docs/techblog) 及定点查询 | 未识别本日技术事件；现目录不能覆盖本窗口 |

## 实际触发：llama.cpp

在按需范围内查询[官方默认分支的本窗 commits](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-03-22T16%3A00%3A00Z&until=2024-03-23T16%3A00%3A00Z&per_page=100)，实返 7 项、首屏结束；再用具体 PR 的 `merged_at` / timeline 与 merge SHA 区分公开合入时刻、提交者时钟和早公开讨论。三个入选项是不同的设计/合入事件，不把备选 artifact、PR、commit 三重计数，也不说是今天首次提出机制。四个其余命中全部作了摘要/具名 diff 复查：

| 事件与精确证据 | 处置 |
| --- | --- |
| [#5479](https://github.com/ggml-org/llama.cpp/pull/5479)；[`50ccaf5`](https://github.com/ggml-org/llama.cpp/commit/50ccaf5eacb50a2ca378a4ef0dc7aeb45fead652)，`merged_at=2024-03-23T00:24:36Z` | 首批保留；lookup 的候选来源与跨运行状态可变化，提交权限不变化。PR 主描述不是 final cache path 的全集 |
| [#6187](https://github.com/ggml-org/llama.cpp/pull/6187)；[`dba1af6`](https://github.com/ggml-org/llama.cpp/commit/dba1af612926cbd4ebe2d876277af1e3305177e0)，`merged_at=2024-03-22T18:00:02Z`（commit 列为前一秒） | 首批保留；前序 `gguf-split` 打包不等到本次才有文件拆分，当前增量是分片可直接被 loader 消费与旧格式兼容边界 |
| [#6239](https://github.com/ggml-org/llama.cpp/pull/6239)；[`1d0331c`](https://github.com/ggml-org/llama.cpp/commit/1d0331c12a2f2a6296b471232bd4e66fbf06e6a1)，`merged_at=2024-03-22T18:47:14Z` | 首批保留；分角色类型选项是可验证的 converter 控制，不是新量化算法或支持所有目的 dtype 的能力 |
| [#6237](https://github.com/ggml-org/llama.cpp/pull/6237) / [#5608](https://github.com/ggml-org/llama.cpp/issues/5608)；[`92397d8`](https://github.com/ggml-org/llama.cpp/commit/92397d87a45a09b5449d845a64856f177cd7a920)，`merged_at=2024-03-22T18:49:06Z` | 具名兼容纠错；深入核 `n_head/n_head_kv` 驱动 K/V stride/分配、`KV_ATTENTION_HEAD_COUNT_KV` 和 `stories260K` 自身 tokenizer/CI 转换运行。修的是 llama2.c 旧示例 artifact bridge，已有推理 GQA 并非此处引入；smoke 不证明 logits 对齐、通用 checkpoint 兼容或运行时机制改变，无长期新增，关闭。 |
| [#6253](https://github.com/ggml-org/llama.cpp/pull/6253) / [#6251](https://github.com/ggml-org/llama.cpp/issues/6251)；[`1b26aeb`](https://github.com/ggml-org/llama.cpp/commit/1b26aebe4de4f048ac99996efd8a2c9af150904d)，`merged_at=2024-03-23T12:18:45Z` | 具名行为纠错；之前 JSON 路径未 `fflush(stdout)`，有 Windows 子进程 host 收不到日志的实报，diff 把 flush 放两分支共尾；不说没有行为变化，但不涉及生成/传输/并发合同，不用一条观察推导跨平台日志排序/实时保证，因此关闭。 |
| [`56a00f0`](https://github.com/ggml-org/llama.cpp/commit/56a00f0a2f48a85376f48b5ce77699df781631ae) | 该 SHA 是解析器对省略 `hf_file` 的默认补齐；不要把同标号 [#6234](https://github.com/ggml-org/llama.cpp/pull/6234) 更早合入的整个下载接口归入本日。新增无下载协议/权重身份校验机制，关闭。 |
| [#6243](https://github.com/ggml-org/llama.cpp/pull/6243#event-12218662795)；[`ee804f6`](https://github.com/ggml-org/llama.cpp/commit/ee804f6223777019cf921e0d99cc24669313ab98) | 官方 timeline `2024-03-22T17:15:07Z`；取消同 workflow+ref 的过期 CI 作业，未改模型运行/调度语义，关闭。 |

## 表外实际事件、纠偏与停点

- 经 GDC 当天具名线索追到[上海市会议记录](https://www.shanghai.gov.cn/nw4411/20240324/24342d87aa4346dabd3f3883a35edfeb.html)（复述当地大会 03-23/24；不是厂商技术原件）。展开首日具名的三条主线信号，未扫描全会议：
  - 万卷 2.0/WanJuan-CC：作者[官方 03-06 发布正文](https://www.shlab.org.cn/news/5443877)与[同家族数据卡](https://github.com/opendatalab/WanJuan2.0-WanJuan-CC/blob/main/README-zh.md)已经公开同一英语 CC 数据的处理口径。03-23 大会展示不当首发；没有可区分的新处理协议、发布批次或实验，不移候选。
  - RWKV-6 Finch：作者 [BlinkDL 模型提交原件](https://huggingface.co/api/models/BlinkDL/rwkv-6-world/commits/main) 在 02-08 与 02-29 已有权重，03-14 有说明，下一次模型提交 `2024-03-28T22:57:56Z`。组织 [1B6 适配](https://huggingface.co/api/models/RWKV/rwkv-6-world-1b6/commits/main) 的 11 文件上传 `03-21T07:41:06Z` 到下一 `03-28T08:09:06Z` 无窗内提交；[论文](https://arxiv.org/abs/2404.05892)不是 03-23 公开。展台说法未标识新可核版本；旧 v6 架构与已有权重不重列，仅当具名的窗内新 artifact 找回才重开。
  - Step-1 / Step-1V / Step-2 Preview：从大会首日线索回作者 [开放平台](https://platform.stepfun.com/)、[组织仓库](https://github.com/stepfun-ai) 和 2024-03-23 场次定点搜，只有后来入口/二手转述可见；未取得能绑定三款当日版本的作者报告、原现场技术披露或可核模型卡。MoE 标签、参数名义与效果口号不足作新增机制，不能用正式版或后代覆盖；隔离为 §5 保留项。
- Mistral-7B-v0.2 base：只按具名 artifact 回 [HF 组织确切提交](https://huggingface.co/api/models/mistral-community/Mistral-7B-v0.2/commits/main)；首权重上传 `3e3f3cf56deb1e741cd6e761e2a351bb03e29b8d` 为 `03-23T22:28:21Z`（北京时间 03-24），创建字段亦晚于本窗，不证明合作方较早的首公开。与既有 Instruct v0.2 分开，未扫描 Mistral 周组。若归属日需核，定点找同版作者首发，不从文件提交时间反推整个发布。
- 没有从本窗可用的原始活动/精确日期发现其他按需项的触发，不查询未触发档，更不访问暂停的 OpenReview 单项。使用定点日期、机构和主题词检索仅补线索；二手或后来索引不得提供机制事实。
