# 2024-02-12 Daily：来源与筛选

窗口：北京时间 2024-02-11（UTC 02-10 16:00 至 02-11 16:00 前）。执行于 2026-12-03 +08:00；非作者校准未签。

## 当日 arXiv 原件

[周日实际回放](https://web.archive.org/web/20240211050005id_/https://arxiv.org/list/cs/new) HTTP 200，Computer Science；正文三个 h3 均为 Fri, 9 Feb 24，New 369／Cross 55／Replace 218，页首尾 1–642。CDX `BR4WMAQJKUFIT5246ZNCIXGZZ4QG6AGD`、解压 SHA-256 `c796f488015c0363724856bb361a0a9ad6124d519fb71bd1e513d6e53196954c`，与[周五原件](https://web.archive.org/web/20240209050810id_/https://arxiv.org/list/cs/new)字节相同，不重计。2024 [同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的 Sunday 20:00 ET 是北京时间下一日 09:00，不在本窗。[DataCite](https://api.datacite.org/dois)实查 `client-id=arxiv.content; registered:[2024-02-10T16:00:00Z TO 2024-02-11T15:59:59.999Z]`，第 1 页每页 1 条，`total=0`。限无新增常规 arXiv 批次信号，非所有原始来源为零。

## 按需触发：llama.cpp 的算子、请求、版本边界

[官方提交页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-10&until=2024-02-12)嵌入 JSON 的第 1 页覆盖两窗邻接：从 02-10 10:53:28Z #5437 之后至 02-11 16:21:38Z BERT 功能之前，当窗实际 10 个提交，核心候选和对照如下。PR 合入时间优先于作者提交时间，不把 BERT 和之后 CUDA 改动计入本窗。

| 事件 | UTC 合入 | 首批校准依据 |
| --- | --- | --- |
| [#4966 ARM MMLA](https://github.com/ggml-org/llama.cpp/pull/4966#event-11766992263) | 02-11 13:22:34Z | [精确补丁](https://github.com/ggml-org/llama.cpp/commit/a07d0fee1f05c5c1dc49948ae1a3293db017275f.patch)改变 vector-dot 契约，增加步幅与输出块列数，若编译支持 `__ARM_FEATURE_MATMUL_INT8`，指定 Q4/Q8 组合走两行两列成组的内核；调度有 `nrc=1` 退路，并非对所有格式或全部端侧推理提速。拟深入算子/dispatch、编译约束与负载实证，未运行。后续同窗 `0f2411f` 是编译警告清理，不另列机制。 |
| [#5003 字符串 logit_bias](https://github.com/ggml-org/llama.cpp/pull/5003#event-11767033976) | 02-11 13:38:14Z | [精确补丁](https://github.com/ggml-org/llama.cpp/commit/684780141a08200ec98eba3e982dbafd1d0b5000.patch)在 server 用目标 model tokenizer 将字符串映成一组 ID，逐 token 写 bias；不是只惩罚完整字符串/序列，也不独立于 tokenizer 版本。真实公开接口变化，拟深入，限原版。 |
| [#5412 Apple Vulkan dispatch](https://github.com/ggml-org/llama.cpp/pull/5412#event-11767125322) | 02-11 14:12:00Z | [补丁](https://github.com/ggml-org/llama.cpp/commit/c88c74f967028ae3d5ebade40ae586d20a961abc.patch)对 Apple vendor 选择具体 m-sized matmul pipeline，仍分别处理 dtype/alignment；不是 Metal 内核或所有 GPU 的最优 tile 声明。原版本兼容边界，拟查作者给出的失败/基准条件。 |
| [#5425 Llama 2 模板](https://github.com/ggml-org/llama.cpp/pull/5425#event-11766684543) | 02-11 10:16:22Z | 合入 server 已有模型的具体模板支持。需查 prompt/history 的边缘行为与官方模板兼容才可收，条目明示而未自动计作新 decoder 机制。 |
| [#5450 draft 统计](https://github.com/ggml-org/llama.cpp/pull/5450#event-11766822380)、[#5418 sampler enum](https://github.com/ggml-org/llama.cpp/pull/5418#event-11767047702) | 11:44:51Z、13:43:31Z | 代表排除待校准：前者新增计时输出，不改变 proposal/verification，后者以 enum 表达既有 sampler 类型，需区分可维护重整与新行为。另有 Ctrl+C 打印、常规编译提示与锁文件更新，不拉入逐项深审。 |

首批曾按一个 llama.cpp 家族暂记；该归并已撤回。以下“候选家族纠偏与精确停止点”保留按机制拆分后的判断。源码证据不能替代运行时跨平台验证。没有共享写入。

## 机构定点

域名限界检索含 `"February 11, 2024"`／`"2024-02-11"` 与语言模型、训练、发布、推理、多模态主题。[DeepMind Chain-of-Table 目录](https://deepmind.google/research/publications/47444/)为 02-11 且标 ICLR 2024，但作者同核心 [2401.04398](https://arxiv.org/abs/2401.04398) v1 提交 UTC 01-09 07:46:26、v2 提交 UTC 01-19；[DataCite 原记录](https://api.datacite.org/dois/10.48550/arxiv.2401.04398)客户端 `arxiv.content`、状态 `findable`、registered `2024-01-10T03:27:09.000Z`。按同期日程 v1 最早公告 01-10 01:00Z，联合限定北京 01-10；不把 DeepMind 的目录日期当首公开。只有取得该目录真正新增的重要修订原稿和日期才重开本日，不改变任何既有日报候选日期。OpenAI 社区编码问题不是作者发布，限界关闭；其他历史机构切片仍需查，不以搜索查询为空代覆盖。混元暂停，不访问、不使用 Catchup。

## 续跑：原件与判断

- 共享原件 `/private/tmp/asd240102-boards/20240211-20240211020936.html`（另一个捕获）SHA-256 `2ccc0c1802a8784b5b012b2c04c7eea15828bf53caaf5f6df04ae081084bb428`。H1 Computer Science，三个 h3 均为 Fri 02-09；首尾 1–642，分段 369/55/218。DataCite 重放得 `total=0,totalPages=0,page=1`。不把 642 条外窗材料投入本日筛选。
- [llama.cpp 主线原 API](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-10T16%3A00%3A00Z&until=2024-02-11T15%3A59%3A59Z&per_page=30) 复算第 1 页 10 条，最早 `907e08c`（UTC 10:16:22），最晚 `97a3365`（15:50:41），止于本窗上界。#4966 commit UTC 13:22:33、PR `merged_at` 13:22:34，均同日，以后者说明 PR 事件。BERT 仍为窗外，不重分。
- #4966：`ggml-quants.c` 的 Q8_0×Q8_0、Q4_0×Q8_0、Q4_1×Q8_1 增加 MMLA 分支，`ggml.c` 的 dtype trait、`ggml_compute_forward_mul_mat` 和 vec-dot ABI 用 nrc/步幅传入分块语义。编译宏限制，`nr0` 或 `ne11` 奇数时置 `nrc=1`。测试文件改的是调用签名，未核单元测试运行结果。作者称 Graviton3 prompt-eval 相对默认 SDOT 最高 1.5 倍；没有模型、各量化对照明细、长度、线程、batch、重复次数或端到端协议，不作为通用速度估计。
- #5003：`examples/server/server.cpp` 解析数字 bias 或 `false` 对应的负无穷；字符串用本 model 的 tokenizer（不加 BOS）得 ID 列表，逐 ID 更新 map。不同上下文的 token 边界可能不同，也会作用于其他使用同 ID 的文本；既不是 sequence mask，也不是训练变化。数字 ID 旧路径仍保留。
- #5412：[PR 原文](https://github.com/ggml-org/llama.cpp/pull/5412)报告 Apple Vulkan 的 S/L matmul 不正常；`ggml-vulkan.cpp` Apple 分支对该 chooser 绑定 M，保留 dtype/对齐分流，不支持未披露的性能或广泛正确性保证。#5425 [补丁](https://github.com/ggml-org/llama.cpp/commit/907e08c1109f498b01036367804cff3082c44524.patch)按启动配置在 ChatML（默认）与 llama2 角色串模板间切换；没有改变 decoder，也不证明任意角色历史都遵循某模型模板。与 [Ch42 输入处理](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md#api-与输入处理) 的既有模型资产边界相符。
- #5450 只记 draft timing，#5418 重整枚举；另四条为 Ctrl+C 打印、两条编译告警、锁文件，未见需要另立系统机制的增量。此处不代独立抽检。
- Books：Ch43 `INFER-PREFILL`「计算量从哪里来」与「不少算，也能改变数据放置与执行顺序」已正文区分 shape/precision/hardware 资格、快路径 fallback 和 kernel 不外推 TTFT；Ch20 `MODEL-SAMPLING`「Logit penalties 与约束的边界」已区分 token 级 logit 变换与语法约束，且不固化具体 API 版本。Ch42 已覆盖模板错配的语义风险。Apple Vulkan 限定版本纠错不新增通用设备机制；不改 Books。

## 续跑：机构源窗、停止与重开

2026-12-03 +08:00，检索英文日期及 ISO 日、时窗两侧、仅模型机制、训练、推理、多模态、Agent；核源站而非以搜索摘要证明覆盖。

| ID | 实取依据和停止位置 |
| --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/?page=15)未进入 2024 切片；[Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)邻接 01-10 和 02-13。日期补检中 [社区 GPT-4 API 讨论](https://community.openai.com/t/using-a-gpt-4-model-not-for-chat-purposes-similar-to-using-gpt-3-5-turbo-instruct/622320)不是原始研究或版本事件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)无 2024 当窗结果，[Alignment archive](https://alignment.anthropic.com/)早期子集及[Claude 3](https://www.anthropic.com/news/claude-3-family)官方 03-04 日期只闭合对应线索，不代替当窗全机构源。 |
| SRC-GOOGLE-AI / SRC-OPENREVIEW | [DeepMind 第 6 页](https://deepmind.google/research/publications/page/6/)从 02-12（2 项）到本日唯一 Chain-of-Table、下至 02-08（2 项）停止。主机制、作者和三任务与既有作者稿一致，[正式稿](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html)是会议刊载，不等同目录日修订。定点的 [OpenReview forum](https://openreview.net/forum?id=4L0xnS4GQM)挑战页，[revisions](https://openreview.net/revisions?id=4L0xnS4GQM)仅壳，notes/edits API 403；没有独立日期化的当窗版本证据。[Google Research Pubs](https://research.google/pubs/)可按年，不能核精确公开日切片。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)当前入口、[Blog 14](https://ai.meta.com/blog/?page=14)/[15](https://ai.meta.com/blog/?page=15)两页混排；官方主题补检的 02-06 内容标注、02-21 水印研究不属本窗；无法限界 FAIR 历史目录。 |
| SRC-QWEN | [旧官方 Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)内 02-04 Qwen1.5 到 03-28 MoE，中间无本窗；第 9 页从 01-23 向前。 |
| SRC-DEEPSEEK | [DeepSeekMath 主线](https://api.github.com/repos/deepseek-ai/DeepSeek-Math/commits?since=2024-02-10T16%3A00%3A00Z&until=2024-02-11T15%3A59%3A59Z&per_page=30)当窗两条，UTC 14:45:44 [32b2faf](https://github.com/deepseek-ai/DeepSeek-Math/commit/32b2faf06e74eec42bf70a6e1805f561e23fe2db.patch)增加 Cog 部署 wrapper，14:51:06 [555ba27](https://github.com/deepseek-ai/DeepSeek-Math/commit/555ba27526a0c8714d0e2a12a44c69edb6abc304.patch)改 README；运行封装不新增训练方法、推理执行机制或受控评价，排除新增候选，不冒充本窗首次论文公开。[官网](https://www.deepseek.com/)未提供本日原目录。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)没有 2024 条目；[MoonshotAI 项目](https://github.com/MoonshotAI)和 [Mooncake v1](https://arxiv.org/abs/2407.00079v1)为窗外定位，未取得同期技术目录。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、发布说明没有给出当窗原件；[ChatGLM3 主线当窗 API](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2024-02-10T16%3A00%3A00Z&until=2024-02-11T15%3A59%3A59Z&per_page=30)返回空数组；项目历史不可代全站。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)与[组织](https://github.com/ByteDance-Seed)的主题日期补检未恢复 2024 当窗数据。 |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/)转现首页，[当前 repo](https://github.com/PaddlePaddle/ERNIE)为 4.5，未恢复早期本日技术档案。 |
| SRC-MINIMAX | [英语](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Agent](https://code.minimax.io/docs/techblog)入口未到目标日期；[官方招股书](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf)印刷 p.202 将 abab6 列于 2024 年 1 月，4 月是下一条所列里程碑；不是 02-11 事件枚举。 |

只触发 llama.cpp 与具名 OpenReview 查证；无法恢复的本日原目录或确证的重要修订按报告 §5 重开，不当作候选或完整覆盖。

## 候选家族纠偏与精确停止点

主线 HTML 首个批次的 `payload.commitsRefRoute.commitGroups` 共 22 条；按嵌入 `committedDate` 转 UTC，再用闭开源窗 `[02-10 16:00Z, 02-11 16:00Z)` 得 10 条。正向止点是窗前 #5437 `f026f81` 02-10 10:53:28Z、当窗首条 #5425 02-11 10:16:22Z；返向止点是当窗末条 `97a3365` 15:50:41Z、窗后 #5423 `2891c8a` 16:21:38Z。首批已经跨两边界；与当窗 REST 首个批次一致，无需再抓其他日期。按来源与判断分层留 #5450/#5418、编译警告、Ctrl+C 计时、锁文件作核查样本。

| 事件 | 独立身份及准入处置 |
| --- | --- |
| #4966 ARM CPU MMLA | 新的量化 GEMM 快路径，按 ARM 指令特性、格式和形状决定双行列块或单行回退；单列新机制，`2 + 2 + 2 = 6`。后续 `0f2411f` 只清同机制的编译告警，不另计。 |
| #5412 Apple Vulkan chooser | 母事件是 [#2059](https://github.com/ggml-org/llama.cpp/pull/2059)，原站嵌入 `mergedTime=2024-01-28T17:03:59Z`；[2307523 的 chooser](https://github.com/ggml-org/llama.cpp/blob/2307523d322af762ae06648b29ec5a9eb1c73032/ggml-vulkan.cpp#L1850)已提供 S/M/L 分支与 dtype/alignment 选择。本窗原站 `mergedTime=2024-02-11T14:12:00Z`，`c88c74f` 给 Apple vendor 单独的 M-only 分支，既不是新 Vulkan 后端，也不依赖 CPU MMLA；实际纠错，列重要修订，不重复评分。没有受控测试证明故障范围或净性能；不将 AMD/Intel 重分流变成其他候选。 |
| #5003 字符串 logit bias | 精确 patch 里旧整数 ID 的词表边界与 `false` 映到负无穷的规则仍在，新增路径只是把字符串用当前模型分词器分解后写入同一个 per-token bias map；屏蔽仍为每个 ID，不追踪多 token 序列。接口方便性不新增采样、分词或可靠性控制机制，排除候选；不同分词上下文可能影响实际 ID，不写成整短语禁令。 |
| #5425 llama2 chat template | [Meta 旧版参考实现](https://github.com/meta-llama/llama/blob/6c7fe276574e78057f917549435a2554000a876d/llama/generation.py#L232)已经有角色交替、系统消息折入及每回合 BOS/EOS；本窗 patch 新配置将已有请求消息渲染为 Llama 2 风格，ChatML 默认不变。其字符串级实现不代表边界/空白/特殊 token 与参考代码逐 token 一致；没有带样本的等价纠错或新 decoder/模板机制，排除候选。 |

本节覆盖前文按仓库聚合的初判，不擦除原取证或另签复核。

## 可恢复的官方目录止点

- **OpenAI：** 直接下载官方 [RSS](https://openai.com/news/rss.xml) XML，解析全部 `channel/item` 的 `pubDate`，逐条换算北京时间并按日筛选，不假设 feed 严格排序。实返 1441 条、北京 2024 年 170 条、02-11 零条；相邻记录原值分别是 `Wed, 31 Jan 2024 08:00:00 GMT` 和 `Tue, 13 Feb 2024 00:00:00 GMT`，为 01-31 风险前沿研究和 02-13 Memory，均窗外；不摘录安全敏感细节。这个完整返回的可核 feed 取代仅凭 index 分页失效作阻塞的旧结论，仅支持 RSS 范围。
- **Qwen：** [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 44 个 `item`；邻接原 `pubDate` 为 `Sun, 04 Feb 2024 13:33:00 +0800` 和 `Thu, 28 Mar 2024 11:31:44 +0800`，与 Blog 第 8 页一致。
- **Seed：** 主站 SSR 英语 `public_papers` 只有首屏，手填 `?page=2` / `?page=20` 均复返同 19 条。顺真实网页的公开接口 [get_article_list_v2](https://seed.bytedance.com/api/get_article_list_v2) 按 `article_type=1,publish_year=2024,count=20,order_desc=true` 请求，并沿前端所用 `x-tt-locale: US` 读取 `sub_article_list`。页 token `0 → 20 → 40`，实返 19/18/10、`has_more=true/true/false`，终页无 next token。按 `ArticleMeta.PublishDate` 毫秒时间戳换算北京时间，02-11 夹在 `28` Depth Anything（01-19）与 `21` MegaScale（02-23）之间，无 US 可见记录。API `total=52` 并非实返 47；不把差额造为文本，也不假定返回的是所有 locale/独立发布渠道。不以宽列表逐项审阅 47 条。
- **Moonshot：** 用官方 [平台 Blog](https://platform.kimi.com/blog)原 HTML 的日期节点复算 26 个可见有日期卡片，最新 2025-11-07、尾项 [2024-05-29](https://platform.kimi.com/blog/posts/kimi-api-update-amazon-cloud-china-summit)，尾部未返回下一页链接。替换早先“没有 2024 条目”的错误描述；仍未覆盖 02-11。
- **Anthropic：** [Research 年份参数](https://www.anthropic.com/research?year=2024)和 [News page=16](https://www.anthropic.com/news?page=16)实取内容仍在 2026，不当作历史分页。官方 sitemap 结构化读取共 604 个 URL、585 个 `lastmod`；字段为修改时间，不能反推出初公开日期。限目标 02-10–15 的 Wayback CDX 查询连接失败，没有可用同窗快照；Alignment archive 与邻接原件保留其有限证据。
- **Chain-of-Table：** [v2 单 note](https://api2.openreview.net/notes?id=4L0xnS4GQM) 与 [v2 单 note 的 edits](https://api2.openreview.net/notes/edits?noteId=4L0xnS4GQM) 均返回 `ChallengeRequiredError` 403；[v1 单 note](https://api.openreview.net/notes?id=4L0xnS4GQM)同受挑战，legacy [references](https://api.openreview.net/references?referent=4L0xnS4GQM) 返回 200 及 0 条，不足证明 v2 无修订。停于这一具名 note，不扫会议。已有一月正文与登记结论不变；恢复只需日期化 edit/原稿，不重复请求整篇。
