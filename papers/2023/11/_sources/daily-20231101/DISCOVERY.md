# 2023-11-01 Daily：来源发现与续跑点

范围只限 `2023-10-31` 北京时间自然日，即 UTC `[2023-10-30T16:00:00Z, 2023-10-31T16:00:00Z)`。2026-12-11 10:34～10:38 +08:00 执行。日报作者为当前主对话，首批准入交非作者复核。本文不代整日报签收。

## arXiv 同期公告

[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231031&to=20231031&output=json&filter=statuscode:200) HTTP 200。完整实播 [04:09:02Z](https://web.archive.org/web/20231031040902id_/https://arxiv.org/list/cs/new) 2,600,714 B、SHA-256 `bd8b5f2cf3477504f0b1970037566a94b657d92709b9fd21d7cfcf7f1345e2dd`，[15:51:23Z](https://web.archive.org/web/20231031155123id_/https://arxiv.org/list/cs/new) 2,601,136 B、SHA-256 `624d69c34da78423940f09446f4df5b8e86474acc44fca4d850323e0f7817f01`，均 HTTP 200 且读到页尾闭合。两份有相同的 1,394 个榜位 ID 序列，New #1–683、Cross #684–761、Replace #762–1394，榜显示 `announced Tue, 31 Oct 23`，已含全页，无后续分页。较早 00:19:07Z 返回 Mon, 30 Oct 23，必须辨认真实榜头，不能按回放日期或 HTTP 200 认覆盖。按[同时期公开规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)周一 20:00 EDT 对应周二 00:00 UTC；以日榜支持本窗公告，不把该推算当单篇精确公开时刻或全球首发。

从完整榜按项目 12 类别及标题语义补检：模型和语言训练（语言模型、in-context、alignment、LoRA、Transformer）、多模态和生成（vision-language、audio token、diffusion、video、world model）、系统与硬件（GPU、distributed、quantization、serving、speculation）、评价、检索与 Agent（reasoning、retrieval、critic、calibration）。已核榜位边界，先读受影响的相关题摘或必要更正，新术语仍需逐栏补查；辅助关键词不是排除依据。非项目领域可直接排除，评审不是 1,394 篇全文任务。

## 首批拟入选及代表排除

| 榜位、精确版本 | 初步判断与需核验的对照 |
| --- | --- |
| #251 [Speculative Decoding × Batching v1](https://arxiv.org/html/2310.18813v1) | 当并行验证与跨请求合批竞争硬件余量时，最优草稿长度成为批形状的决策而非常数。§5.1–5.3 的 RTX 3090、OPT-6.7B/125M 固定输出和合成到达不同；核固定与动态负载及离线 profiling 成本，勿承诺 SLO。 |
| #390 [Atom v1](https://arxiv.org/pdf/2310.19102v1) | 混精通道、grouping、量化激活与 KV 同时影响质量和可容 batch；不可用同 batch、固定 HBM 和模拟大 batch 三种对照互换。核 §§4–5/T4/Fig.11。 |
| #134 [LITE v1](https://arxiv.org/pdf/2310.18581v1) | 中层施加损失可提前出 token；可退出与可持续使用深层状态不同。核 §2 与 §5 的质量、论文 FLOPs 账和报告反侧；不推完整服务墙钟。 |
| #33 [LoRAShear v1](https://arxiv.org/html/2310.18356v1) | 在低秩适配空间做结构化裁剪并阶段恢复，与直接量化或仅冻结底座不同；须把拓扑、裁剪比例、恢复训练、质量和部署维度分开。 |
| #21 [CXR-LLaVA v1](https://arxiv.org/abs/2310.18341v1) | 代表排除：当前声称的增量针对胸片解释与医学数据/评价，不当通用模型系统机制，不需复读应用细节。 |

四项及代表排除已有[独立首批校准](CALIBRATION.md)；不是已冻结的整个日窗。第二批见[证据与停点](EVIDENCE.md)，继续查相关 New/Cross 与重要 Replace 的更正和技术差额，不把全榜变成逐项正文队列。安全相关仅作非操作性、限定防御评价，不采可复现的攻击细节。

## 机构初查

- [Alibaba 中文官方公告](https://www.alibabagroup.com/zh-HK/document-1656794610027986944)和[英文同族](https://home.alibabagroup.com/en-US/document-1656794610027986944)标 10-31、杭州当日发布通义千问 2.0 与云平台项目。正文可支持发布和 API 入口事实，不提供足以解释效果的机制、固定模型/工作负载或第三方对照。按覆盖保留、暂不拟入技术候选；不与 11 月底的开放权重混作一条。[Qwen 博客首页](https://qwenlm.github.io/) HTTP 200；待读历史导航和必要的同期制品时钟。
- [Google Research 月档](https://research.google/blog/2023/10/)和 [DeepMind 具名公告](https://deepmind.google/blog/a-glimpse-of-the-next-generation-of-alphafold/)均实返 200。后者 10-31 的主题属于 ROADMAP 暂缓的 AI for Science，仅记范围排除，不采生物流程或结果。Research 月档和 DeepMind 论文入口仍须按历史题项定位，不能把具名排除当完整覆盖。
- [Anthropic Research](https://www.anthropic.com/research)、[Meta Research](https://ai.meta.com/research/)、[Kimi Blog](https://platform.kimi.com/blog)、[Z.ai Research](https://www.zhipuai.cn/zh/research)、[ERNIE 博客](https://ernie.baidu.com/blog/zh/)及[MiniMax 博客](https://www.minimaxi.com/blog)现入口均实返 HTTP 200；不是已检查历史窗口的证据。下一步从官方年月档、具名制品和历史快照恢复，本轮不报零。OpenAI RSS 首次 TLS 失败，需再核官方入口或同期捕获。
- [DeepSeek-Coder 仓接口](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)和[Seed 2023 官方 paper API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实返 200，尚待解仓公开/创建时间和实际分页实体。本次不访问已暂停的混元；MiMo 发行人中报无片段 PDF 请求 403，查历史官方首代原文后才能定不适用。

### 机构补查的实际停止点

- 以 OpenAI [官方 RSS](https://openai.com/news/rss.xml)的完整 1,457 个带日期 item 复算北京时间。发布条目在 10-26 的风险准备后跳至 11-06 GPTs/DevDay；当窗无 RSS 条目。首次接近 609 KB 的传输因 CDATA 未闭合弃用，不据此计条。同期官方[10-26 文章](https://openai.com/global-affairs/our-approach-to-frontier-risk/)及 [11-06 DevDay](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)均为窗外。该切片不代历史 Research 完整目录。
- Anthropic [News 带年代条目](https://www.anthropic.com/news?subjects=alignment)近邻可见 09-28 与 11-01 政策活动；查相关 10-30～11-01 LLM、训练、Agent 和政策更新，未恢复 10-31 的同期 Research 切片。Meta [官方年代搜索页](https://ai.meta.com/global_search/?page=10)可见 10-06 与 11-15 附近的项目卡；定点补查没有取得当窗可核研究档，不以站内排序当无遗漏。Google Research [十月 Blog](https://research.google/blog/2023/10/)所见没有带 10-31 日期的技术 Blog；[当日 DeepMind 已查原文](https://deepmind.google/blog/a-glimpse-of-the-next-generation-of-alphafold/)范围外。两机构的论文发布日期切片仍未恢复。
- Z.ai ChatGLM3 的 6 个默认分支结果合并为 10-31 [输入长度改动](https://github.com/zai-org/ChatGLM3/commit/490f4cba29d2a951b3c19a5e1dabba3314b2cdb3)、#80 拼写、#86 README 工具链接、bf99871 未用代码清理四组；关联 PR 查询 HTTP 403，当前提交图只供 commit 时钟。输入长度改动需复核：原件可见边界检查但无实际运行或可靠错误响应证据。需同窗 public push 记录、公开合并记录或同期获准回放；不把 commit 时钟当首公开。
- Seed 2023 年 papers 原入口实际含 11/12 实体；另一次显式语言参数响应只有 total=12、无下一页且无列表键。Blog article_type=2 得 total=0 且无列表键，不能用来补论文第 12 条。MiniMax 中文入口迁移可达，重试旧路径窗边 exact CDX HTTP 200 空，现行博客、带日官方域名补查未找到同期正文。MiMo 以[小米发行人中报 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)的 2025-04 首个开源推理模型厘定历史不适用，不泛化至 Xiaomi 其他研究。

### 机构定点追加

- 智谱：用[官方闭合 PR 清单](https://api.github.com/repos/zai-org/ChatGLM3/pulls?state=closed&sort=created&direction=asc&per_page=100)定位 [#93](https://github.com/zai-org/ChatGLM3/pull/93)。PR 自身的公开时钟为 `createdTime=2023-10-31T12:26:56Z`、`mergedTime=2023-11-01T02:07:30Z`；属于本窗的是提案，不是合并。[确版 PR diff](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/93.diff)与 `490f4cb` 相同：在 stream generator 中，输入已转设备后才检查长度，`input_echo_len >= model.config.seq_length` 分支是没有活跃异常的裸 `raise`。独立小函数按 7/8/9 与上限 8 测到 guard 通过 / RuntimeError / RuntimeError；未启动模型，不能推 server 崩溃或确定 HTTP 响应。实际增量是生成前的拒绝边界及错误表达反例，不是可靠提前准入；拟 2 + 2 + 1 = 5，待独立准入。11-08 的 [#214](https://github.com/zai-org/ChatGLM3/pull/214) 是另一实现路径、不同合并事件，不倒填。Research 同期目录未恢复。
- DeepSeek：当前 [33B Base 官方模型历史](https://huggingface.co/deepseek-ai/deepseek-coder-33b-base/commits/main)列 10-28 上载权重、11-01 更新卡及 11-02 另一次卡更新；仅固定载荷历史，不提供 10-31 对公众可见的原件。同窗 Coder/LLM 项目切片无对象、Research 旧档未恢复；无论仓库创建、提交还是二手发布日均不移动到本窗。只有可绑定同版模型公告／当窗公开制品原件时重开。
- Moonshot：现行 [Kimi 开放平台博客](https://platform.kimi.com/blog)实读至 2024-05；[官方回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确 2024-01-31 是 API 公测，不能回填 2023-10-31 的聊天端、长文本能力或研究。对 `kimi.com`、`moonshot.cn` 的早期长上下文与 Agent 具名发布做日级补检，未恢复同期可定日的技术原件；其他时代产品页不代替。只在同期官网原文、可定日官方账号原帖或可定位发布目录出现时重开。
- ChatGLM3 剩余主支：复取[官方时间切片](https://github.com/THUDM/ChatGLM3/commits/?since=2023-10-30T16%3A00%3A00Z&until=2023-10-31T15%3A59%3A59Z) HTTP 200。网页还向前补了 10-30 的历史，逐条按 API 内嵌时区换算后本窗是 6 条、四组。[#80 补丁](https://github.com/zai-org/ChatGLM3/pull/80.patch)只改 `PROMPT_en.md` 的拼写与代码块；角色边界的旧主张不是新防护或保证。[#86 补丁](https://github.com/zai-org/ChatGLM3/pull/86.patch)只补第三方仓链接，不是同日新内核；[bf99871 确版](https://github.com/zai-org/ChatGLM3/commit/bf99871053ad01a45ec707b0e84415648f1cd3a7.patch)删掉两个 CLI 示例中未注册的 handler 和依赖，不把它解释为流取消能力变更。只留已独立校准的当日 #93 提案，合并日期不动；缺的是机构 Research 同期原档，不再把这些提交当普通待办。

### OpenAI 历史研究载荷恢复

[精确 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F_payload.js&matchType=exact&from=20231030&to=20231101&output=json&filter=statuscode%3A200) 共 7 宗捕获，按 BJT 窗仅 [10-31T01:01:46Z](https://web.archive.org/web/20231031010146id_/https://openai.com/research/_payload.js) 在内。实际 HTTP 200，解码 199,697 B，SHA-256 `9f4326362216f41f6482d99d76ff3c9549461d626597a921f6f8690b68cd7ace`，窗后 10-31T17:10:32Z 的 Brotli 回放实解码同哈希；窗前 10-30T01:01:55Z、窗后 11-01T08:13:42Z 不同哈希但发布日期序列同。静态解析 IIFE 字面绑定，未执行网页 JS：`currentPage=1, lastPage=9, perPage=20, total=166`；20 个 `publicationDate` 从 `2023-10-03T00:00:00-07:00` 至 `2022-05-28T00:00:00-07:00`，无 BJT 10-31。`_payload.js?page=2` 和根 URL 的两个 `?page=2` 形式在 10-30～11-01 的 exact CDX 均空，无可读第二页；20 条加官方 RSS 仍不当作 166 条完整或独立发布渠道覆盖。只有找到可解析的同期分页载荷或携带 10-31 正文的具名官方发布才重开该缺口。该恢复仅属 11-01 Daily，无跨日复用候选或日期变动。
