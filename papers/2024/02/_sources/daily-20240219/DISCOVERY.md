# 发现记录 — 2024-02-19 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`。本日独立重载入口及 ROADMAP，未发现既有日报或验收；北京时间来源窗 2024-02-18，即 UTC 02-17 16:00 至 02-18 16:00（不含末端）。检查时间 2026-12-03T13:18:38+08:00。不用 Catchup，不恢复暂停的混元。

## arXiv 当日回放

[原档回放](https://web.archive.org/web/20240218050220id_/https://arxiv.org/list/cs/new) HTTP 200，CDX `G45U3CYJMDQXCU3SCL4UIWR26KB7IGYB`；来自共享只读 CDX，指数不作证据。响应 `memento-datetime` 和 `x-archive-orig-date` 均是 `Sun, 18 Feb 2024 05:02:20 GMT`；回放体 SHA-256 `d6c3c5fd6d5bfed911e1af549a08e567e2e57d7db24a499304320295f7d09e8c`。实际三段 h3 均标 `Fri, 16 Feb 24`，New 366 / Cross 84 / Replacements 242，页共 692 条，未见当日新批，不把旧榜作为本窗逐篇筛选队列。

[历史官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的相邻名义批次为美东 02-15 周四 20:00（北京 02-16 09:00）、02-18 周日 20:00（北京 02-19 09:00）；并非逐篇公开依据。[本窗 DataCite 查询](https://api.datacite.org/dois?query=registered%3A%5B2024-02-17T16%3A00%3A00.000Z%20TO%202024-02-18T15%3A59%3A59.999Z%5D&client-id=arxiv.content&state=findable&page%5Bsize%5D=5) `total=0,totalPages=0,page=1`、无下一页。不能覆盖旧 DOI 奇例或站外先发。

## 首批校准：端侧推理实现

[llama.cpp 当窗 GitHub 主线](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-17T16%3A00%3A00Z&until=2024-02-18T15%3A59%3A59Z&per_page=100) 第一页四条，读取该页，不把普通开发活动列作逐 PR 队列。

| 条目 | 贡献筛选及复核重点 |
| --- | --- |
| [#5488 ALiBi](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5488) | **拟入选**，`merged_at=2024-02-17T21:04:16Z`（北京时间 02-18），`8f1be0d42f23016cb6819dbae01126699c4bd9bc`，PR 创建在 02-14 UTC。现有按位置偏置的旧图路径无法仅凭物理 KV cell 槽证明逻辑位置一致；`KQ_pos` 将每个 KV cell 的 token 位置交给融合 softmax 路径，允许检查多序列 batching 时逻辑/物理位置分离。反证：PR 把 SYCL 勾选，与合入 [`llama.cpp` patch](https://github.com/ggml-org/llama.cpp/commit/8f1be0d42f23016cb6819dbae01126699c4bd9bc) 对 Vulkan、Kompute、SYCL 的编译分支明确保留旧 `ggml_alibi` 不一致，须以精确代码为准，不宣称实机、准确率、SLO 或所有后端等价。 |
| [#3952](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3952) | **代表排除**，`merged_at=2024-02-17T21:03:15Z`；Make 与 CMake 可选 warning-as-error、默认关闭。核心 PR 说明未显示改变数值、调度或后端选择，也不能把通用编译警告策略直接记作新推理机制。 |
| [IDE 忽略](https://github.com/ggml-org/llama.cpp/commit/d250c9d61d4d9f7346930814cc4aef3f3673dc3e) / [flake.lock 更新](https://github.com/ggml-org/llama.cpp/commit/c8e0d7efeb7634ecc2e9832e879ab9fca4510e71) | 按提交主题止，开发配置和依赖锁更新，不计机制；发布窗判断仅限主线合入/提交事件。 |

## DeepMind：LMPC 日期联合证据与限制

本节保留初查停点。其「日期暂隔离」已被下方[公开 push 新证据](#lmpc-日期重开公开-push-绑定精确正文)定点重开；不覆盖原 Pages 状态反侧。

- [DeepMind 目录第 6 页](https://deepmind.google/research/publications/page/6/)标 18 February 2024。[原作者 arXiv v1](https://arxiv.org/abs/2402.11450v1)是 02-18 04:16:24 UTC **提交**；按当周日程最早周一美东 20:00，即 02-20 01:00 UTC，[DataCite DOI](https://api.datacite.org/dois/10.48550/arxiv.2402.11450) `registered=2024-02-20T03:49:18.000Z`、`findable`、`arxiv.content`，二界均在北京时间 02-20。本窗不能归为 arXiv 首公开事件。
- [作者仓库 PDF 历史](https://api.github.com/repos/robot-teaching/robot-teaching.github.io/commits?path=assets/lmpc.pdf&per_page=30)：`c92753a0edeb2049054bdca3182099d784b1f999` 在 02-17 22:15:38 UTC 加入 [精确正文](https://raw.githubusercontent.com/robot-teaching/robot-teaching.github.io/c92753a0edeb2049054bdca3182099d784b1f999/assets/lmpc.pdf)（blob `6b54de409e53727fb6c6ca54b4273f6c70a46137`），同 SHA 的 `index.html` 有 PDF 链接；`e1ea4a53a66a9c6905f827e9ff19b008ae72b11f` 于 02-18 05:21:15 UTC 改 PDF。都在北京时间 02-18。[首个有正文的 Pages 部署记录](https://api.github.com/repos/robot-teaching/robot-teaching.github.io/deployments/1335850787) 02-17 22:16:34 UTC，下一 PDF 版 [部署 #1336090643](https://api.github.com/repos/robot-teaching/robot-teaching.github.io/deployments/1336090643) 02-18 05:22:00 UTC。但两者状态 API 只保留 `inactive`；[GitHub 对状态的定义](https://docs.github.com/en/rest/deployments/deployments)不能从 inactive 反推该实例必曾 success，现行公开仓库也不证明历史可见性。**拟入选机制，日期暂隔离**：需恢复作者站正文同期可公开快照、成功公开部署记录或同期作者带全文的公开通告。在此之前不拿目录或现行 PDF 倒填首公开。
- 读 arXiv 作者题摘，问题是机器人犯错后人类反复给自然语言反馈；机制是训练语言模型预期后续纠正与候选程序轨迹，而非仅在上下文重送反馈。拟比对 `MULTIMODAL-EMBODIED-VLA`，但此记录仅准入线索，不以较晚版本或摘要效果作为窗内正面证据。

## 机构日期定点

用官方域名加 `"February 18, 2024"`、`"2024-02-18"`、`"2024年2月18日"`，加模型、训练、多模态、长上下文、Agent／系统主题；搜索放宽到 02-16～02-20 作近邻召回，仅把精确原文日期作为归属。分组首批找到日期和主题相符的 DeepMind 目录 LMPC，按上节处理。OpenAI [Research](https://openai.com/research/) 定点检出 [社区用户的微调讨论](https://community.openai.com/t/fine-tune-chat-model-based-on-plain-text/634946)，不属于官方增量，不能据此推断训练机制。Anthropic [News 主题页](https://www.anthropic.com/news?subjects=alignment) 返回后来发布；[Claude 3 官方](https://www.anthropic.com/news/claude-3-family) 标 03-04。Google Research 日期搜索无具名可核当窗稿，Meta [Research](https://ai.meta.com/research/) 当前入口加日期过滤，公开 [V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/) 邻近但为 02-15。

Qwen [Publication](https://qwenlm.github.io/publication/) 及 [Qwen1.5 中文原文](https://qwenlm.github.io/zh/blog/qwen1.5/)的 02-04 日期；[DeepSeek 研究官网](https://www.deepseek.com/) 当前重点为后来的模型，按名称回到 [DeepSeekMath 的 v1](https://arxiv.org/abs/2402.03300v1)，实际版本边界不支持本窗新增；止于以上原件及本窗首批搜索。Moonshot [官方组织](https://github.com/MoonshotAI)与平台日期检索未恢复本窗；智谱以 [官方发布说明](https://docs.z.ai/release-notes/new-released)定点替代首选 Research，但说明只覆盖后来产品。字节 [Foundation Model 技术博客](https://seed.bytedance.com/en/blog_list/foundation)、Seed/ERNIE 窗口关键词返回后来文章；[文心博客](https://ernie.baidu.com/blog/zh/)当前跳首页，非同期目录。小米 [2025Q1 法定披露 p3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)证 MiMo 2025-04 引入，对本日不适用。MiniMax [英文技术博客](https://www.minimax.io/blog)与日期查询首批未到当窗。以上当前页和首批定点搜索不算历史全量，不为弥补目录缺失扫每周源。

[LMPC RSS 论文页](https://roboticsconference.org/2024/program/papers/125/)属于后来会议资料，不补 02-18 公开边界；项目 Pages builds API 404、2024-02-17～19 Actions 查询 0 条（不能从当前动作保留记录反推未部署）。无另一个有具名讯号的按需批次在本窗初筛入列。

独立校准待主会话读盘协调；带 `hostId=local` 发送也返回 `thread not loaded`，当日文件留作交接。

后续[主协调者回执](INDEPENDENT_FIRST.md)已独立确认 #5488、LMPC 及代表排除；本段早期交接状态保留。#3952 以[精确补丁](https://patch-diff.githubusercontent.com/raw/ggml-org/llama.cpp/pull/3952.patch)确认 Make/CMake 的 warning-as-error 为默认关闭的构建质量选项，不改变模型语义、后端或调度。它不进入候选、不评分；首批回执不签其余机构来源是否闭环。

## 作者续跑：精确合入与反侧

- 另读共享 [05:48:26 UTC 当窗回放](https://web.archive.org/web/20240218054826id_/https://arxiv.org/list/cs/new) 的 `20240218-20240218054826.html`，SHA-256 `3aa6cb2bd5c9a0cffdf551a09a478b470773b5056cd4d0094146a4569d75a10f`。此文件与上文 05:02:20 正文不是同一个对象；三个段标题仍为 02-16，页面标上限 2000、无 more，未将旧榜作为当日候选集。
- 重新取得 [PR 元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/5488)和[精确 patch](https://github.com/ggml-org/llama.cpp/commit/8f1be0d42f23016cb6819dbae01126699c4bd9bc.patch)，patch SHA-256 `e2f5dc60dc6a112a1e8c0a29d6265e20793aef69edfd2d6c9c47df0f1a005d9b`。归属的是主线合入事件，PR 提案 02-14 已公开；更早的 [#3470](https://github.com/ggml-org/llama.cpp/issues/3470) 是以加法替代独立 ALiBi 的动机，不是主线已合入位置输入的证据。
- 证据定位：`llama_set_inputs` 构造 mask 与 position 向量；`llm_build_kqv` 选择 fused 或 fallback；`ggml_compute_forward_soft_max_f32`、CUDA `soft_max_f32`、Metal `kernel_soft_max{,_4}` 在归一化前施加位置项；`ggml_compute_forward_alibi_f32` 的旧路径按列索引施加偏置。后端兼容变化已从 PR 声明推进到实际条件编译和受影响算子；没有以 PR 勾选替代源码。
- [算子测试图](https://github.com/ggml-org/llama.cpp/blob/8f1be0d42f23016cb6819dbae01126699c4bd9bc/tests/test-backend-ops.cpp#L1085-L1118)在 `max_bias > 0` 才建 position tensor；通用 harness 只比较支持相应 op 的后端，未构造跨请求 KV cell 枚举或验证不支持后端的旧路径。未在本地执行测试，也没有可归因端到端性能数字。

## LMPC 日期重开：公开 push 绑定精确正文

读取 [GH Archive 的 2024-02-17 22Z 原始 GitHub 事件分片](https://data.gharchive.org/2024-02-17-22.json.gz)及 [02-18 05Z 分片](https://data.gharchive.org/2024-02-18-5.json.gz)，各解压至 EOF，仅筛 repo 全名 `robot-teaching/robot-teaching.github.io`、repo ID `757561907`。这些是同期原 GitHub public timeline 的存档事件，不是从现在仓库权限或提交对象 author time 反推公开。

| GitHub event ID | `created_at` | 原始事件字段和正文核对 |
| --- | --- | --- |
| `35766638125` | 2024-02-17T22:13:28Z | `PushEvent`、`public=true`、`refs/heads/main`、head `cb365105675adc055fc0c3e8f4212724e4bafbf8`。同 SHA `index.html` 的论文链接尚为占位，精确 `assets/lmpc.pdf` 返回 404。 |
| `35766657051` | 2024-02-17T22:15:57Z | `PushEvent`、`public=true`、`refs/heads/main`，before 为上行，head `c92753a0edeb2049054bdca3182099d784b1f999`，message 是添加 PDF。精确 `index.html` 已链接 `assets/lmpc.pdf`，该 [PDF](https://raw.githubusercontent.com/robot-teaching/robot-teaching.github.io/c92753a0edeb2049054bdca3182099d784b1f999/assets/lmpc.pdf) 可取；26 页，blob `6b54de409e53727fb6c6ca54b4273f6c70a46137`、SHA-256 `a6690608d5b4e487cd81a00a74dacf663bb525c810544377c6c040699157b654`。 |
| `35769928891` | 2024-02-18T05:21:22Z | `PushEvent`、`public=true`、`refs/heads/main`，before 为上行，head `e1ea4a53a66a9c6905f827e9ff19b008ae72b11f`，是同窗作者 PDF 更新，不上推为首发。 |

据原件组合，作者仓库公开正文事件在北京时间 02-18，当前候选用首次 PDF 而非后来 arXiv 版；不能证明 Pages 已成功部署或排除未知更早路径。精确树 API HTTP 403，不用该失败作排除依据，改核两个 SHA 的 raw 文件及 index 指针。后续机器可从两个分片复算上述事件，人工核对应 PDF 的 §III–IV、试验限制和 Books 归属，不复现物理行为。

## 当窗来源续查

- **OpenAI**：CDX 按 UTC `[02-17 16:00,02-18 16:00)`、HTTP 200 查注册 Research，返回 `20240218053257`、`20240218145510` 同 digest `BDVX6RJAP6RIDB6JIOHKOZYFELRJMGKU`。直接重取的普通回放、`id_`、`if_` 均有 TLS 失败；复用[原抓取回执](../../_sources/daily-20240218/DISCOVERY.md#当窗机构目录补检)对应的**同窗原字节** `/private/tmp/asd240218-openai.html`，不是沿用该日报的前一天检查结论。自主复算实际 345,208 bytes，SHA-256 `b0df5a7c6fc775afbf494b7f0d2b00d6e93e017433b3ac45d0723d9206f8be1e`；正文为 Research index，首项 Sora 02-15，不是本窗公开。另读取官方 RSS 全部 1,441 项 `pubDate`（本次正文 SHA-256 `da4ef53a468877ef3cdb5089e7bcf87bb97448cbc3490a59a2d7bf692d94b8b1`），换算本窗 0，夹窗条目为 02-15 Sora 技术报告与 03-05 机构声明。仅对两个入口的已观察范围判定覆盖。
- **Google/Qwen**：[Google Research 2 月官方月档](https://research.google/blog/2024/02/)共 7 项，无 02-18 标签；[DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/)同日唯一命中是 LMPC，已经回作者稿。Google Research [普通论文库](https://research.google/pubs/)可按年和方向，不能替代当窗公告；若恢复可按日查的同期列表或出现具名原稿则再查该来源缺口。[Qwen 博客第 8 页](https://qwenlm.github.io/blog/page/8/)的有序发布列表覆盖目标日，无 02-18 条目；不把站外事件也计零。
- **其余外部档案及未做项**：Anthropic Research/News、Meta FAIR 与 DeepSeek 的 Wayback availability 仅返回窗外 02-10/02-14、02-17 与 02-22；Anthropic/Meta 精确 CDX 请求遇 TLS，Anthropic Common Crawl 该期索引超时。这些都是恢复未果，不是零条目。所需替代是能落 02-18 的同期目录或公开、带日期的同一技术正文；Anthropic/Meta 具名新线索与实际档案可找回时定点重开。DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 仍需补原发布项目的当窗版本或可读机构史档，目前不以现站首屏宣称终态；混元按用户暂停不访问。
