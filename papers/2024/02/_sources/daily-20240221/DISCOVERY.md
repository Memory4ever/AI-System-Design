# 发现记录 — 2024-02-21 Daily

- 接力 `ASD-DAILY-2024-0102-RELAY`；独立加载本日合同，未见现有日报。北京时间自然日 2024-02-20，等于 UTC 02-19 16:00 至 02-20 16:00（不含末端）。检查时点 2026-12-03T13:27:48+08:00。混元暂停，不用 Catchup。

## arXiv 实际榜与首批

作者续跑复核共享 `20240220-20240220051515.html` 与下段 SHA-256 完全一致；现场定位首批 New #36 / #50 / #162 / #181 / #266 / #337，LMPC #261。追加 New [#582 ULD v1](https://arxiv.org/abs/2402.12030v1)（解除 logits 蒸馏的 tokenizer 相同约束，核质量与对齐成本）和 [#600 WKVQuant v1](https://arxiv.org/abs/2402.12065v1)（过去 KV 与权重共同量化，核校准与推理实际精度），两项均读完 v1 原题摘，待独立校准。两者后续 v2 是另一事件，不能以新版本代替本次首发证据。#337 原榜标题和现行精确 v1 标题一致，榜内摘要使用 Extensible Embedding，但公开版本记录只有 v1；不再凭摘要术语声称存在另一个正式版本。采用命题仅依实际 v1 正文。

[原始 cs/new 回放](https://web.archive.org/web/20240220051515id_/https://arxiv.org/list/cs/new) HTTP 200；共享 CDX `5L5ZTCRLBUBGKY2AAOEVU3DLHJQRCWMX`，但证据是实际响应，SHA-256 `ce22123f47c02a762df6819792a24f8d1ed6a4cbec0558afc7219d4f23612a1a`。响应 `memento-datetime=Tue, 20 Feb 2024 05:15:15 GMT`，源 `date=05:15:16 GMT`；H1 是 `Computer Science`、H2 是 `New submissions`，New/Cross/Replace 都是 `Tue, 20 Feb 24`，各 749/71/486，合 1306，页首尾均 1–1306。不把榜单变成全文队列。

首轮按标题窄筛语言模型、生成、Transformer ICL、多模态基础、偏好学习、LoRA、低位、长上下文/RAG、训练及 GPU runtime；下面是落实到完整原榜题摘的首批，不表示余下主题与 Cross/Replace 已关。

| 材料 | 准入理由与核验点 |
| --- | --- |
| [2402.10978v1 Conformal Factuality](https://arxiv.org/abs/2402.10978v1) | 原有置信过滤难说明覆盖 → conformal 回退改变断言具体程度，将语义蕴含集作为校准对象 → 核样本可交换性及少说多少才兑现错误控制，不能当逐条保证。New 段；v1 02-15 18:31:53 UTC 提交但实际榜为 02-20，不能用理论最早发榜日否认晚发。 |
| [2402.11004v1 Statistical Induction Heads](https://arxiv.org/abs/2402.11004v1) | 没有区分 ICL 学会边际或转移统计 → 合成 Markov 链跟踪一元到二元解与层间配合 → 确认一元捷径是否只在作者先验/模型下延迟转换；不推广到任意 LLM。New 段，v1 提交 02-16 18:28:36 UTC。 |
| [2402.11253v1 SELF-JUDGE](https://arxiv.org/abs/2402.11253v1) | on-policy 偏好采样通常需要独立评分模型 → JSFT 同一模型承担策略和成对判断，并对当前采样打分 → 核同模型 judge 的偏差、自评再采样预算和人偏好对照。New 段，v1 提交 02-17 11:25:26 UTC。 |
| [2402.11295v1 OneBit](https://arxiv.org/abs/2402.11295v1) | 仅降低权重位数会损失模型质量 → 1-bit 权表示配合 QAT 和分解初始化 → 核训练/尺度及真实模型可执行路径，不能把“1-bit 矩阵”称整套系统 1-bit。New 段，v1 提交 02-17 14:26:57 UTC。 |
| [2402.11455v1 LoRA-Flow](https://arxiv.org/abs/2402.11455v1) | 任务固定融合无法按生成阶段选 adapter → 小型门控每步调整现有 adapter 权重 → 核数据、推理成本、固定权重和质量基线；不能当多 adapter 热切换免费。New 段，v1 提交 02-18 04:41:25 UTC。 |
| [2402.11573v1 BGE Landmark Embedding](https://arxiv.org/abs/2402.11573v1) | New #337，v1 提交 02-18 12:41:01 UTC。用精确 v1 正文判句级 landmark 与检索，榜内摘要误复用 N340 的 Extensible Embedding 摘要；不以这个摘要给 N337 归机制，亦不将 N340 视作 N337 的别名版本。 |

代表排除：[2402.11068v1](https://arxiv.org/abs/2402.11068v1) 读完整题摘，为 LLM 用于因果发现的文献组织，尚未提出变更模型或训练系统判断的验证；[2402.11656v1](https://arxiv.org/abs/2402.11656v1) 读完整题摘，指标来自面向通信链路传输的仿真，不把领域集成当 LLM runtime 证明。按授权隔离双用/攻击类和 AI for Science，不追相关实现。

具名日期线索：[2402.11450v1 LMPC](https://arxiv.org/abs/2402.11450v1) 明列 New 段；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.11450) 登记 02-20 03:49:18Z、`arxiv.content/findable` 与本批一致。题摘机制落在可打断的学习型机器人反馈轨迹，可能入选，但作者站更早全文可见性需先由 [02-19 的定点日期证据](../daily-20240219/DISCOVERY.md#deepmindlmpc-日期联合证据与限制)裁决。只复用此家族的传播原件，不把前日日筛当本日扫描，也不重复收入两个日的候选。

## 机构源首批日期核对

- [OpenAI “Unexpected responses” 官方事件](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1) 原页面机器字段 `published_at=2024-02-20T23:40:22.187Z`（北京时间 02-21 07:40），最初 investigating 更新 `published_at=2024-02-20T23:40:22.246Z`；带推理 kernel 错误归因的公开写入更新为 `2024-02-22T01:02:13.461Z`（北京 02-22）。浏览器展示的 02-20 是当地标签，本日报不挪候选日期。留作 02-22/02-23 分别核故障披露及重要事后分析，注意同一材料家族、事件类型不同。
- [DeepMind 目录第 6 页](https://deepmind.google/research/publications/page/6/) 标 02-20 的 The Next 700 ML-Enabled Compiler Optimizations；[arXiv 原件](https://arxiv.org/abs/2311.10800) 只有 2023-11-17 提交的 v1，目录收录非新版本。保留代表性窗外排除，若存在原作者另发实现重要事件则定点恢复，不给目录重复计分。
- 官方域名加 `"February 20, 2024"` / `"2024-02-20"`，主题模型、训练、多模态、系统，邻近日期补检放到 02-18～02-23，止于首批返回；OpenAI 用户询问 Sora 连贯性等不是机构披露。不把其他机构首批未命中写成覆盖。

续点：首批独立校准、Cross/Replace 与其他主线同义词纠偏、触发源和其余每日机构分组，然后按证据深度审阅。不签收或写共享 Books。

## LMPC 后续 arXiv 版定点去重

已获得 [02-18 公开 push 与作者首发 PDF](../daily-20240219/DISCOVERY.md#lmpc-日期重开公开-push-绑定精确正文)，解决前面提出的早稿可见性停点（不反推 Pages 成功）。本窗 [arXiv v1 PDF](https://arxiv.org/pdf/2402.11450v1) SHA-256 `b2a767cdc78fe4fc348b9fe3e0a8036ecf06491ad3850afd0414c329548cefe0`。与作者首发 PDF 均是 26 页；逐页提取比较，方法、评估与中心结论的可抽取文字未变，差异在版本戳、致谢、贡献者列表及其排版。当前作后续镜像，不因榜显示 New 重复入选；独立抽核若发现实质图表/证据变化，仅重开本事件。

## 当窗补检：MARS 首发

[同日原榜](https://web.archive.org/web/20240220051515id_/https://arxiv.org/list/cs/new) New #428 是 [MARS v1](https://arxiv.org/abs/2402.11756v1)，已核完整题摘与 PDF 身份（SHA-256 `8ff38421e36b7b8d9bffb2198ad7ba21da17d5ce54728d91a23af467a67858c2`）。题摘提出按词元语义贡献评分，与等权长度归一的实质区别成立；评价检验是可用信息是否转化成可靠排序，而非医学应用或真实性保证。进首批准入校准；后来 [v2 差分](../daily-20240222/DISCOVERY.md#02-22-原始来源与修订续查)未显示模型或评价实变。

## 九项独立准入交接

接力作者独占本日 README 与作者材料。02-20 北京时间源窗的三段同题头公告、末位 #1306、共享原件 SHA-256 已复算；以下九项全在 New。精确 v1 PDF 均实返 `200 application/pdf`（720,782–6,389,035 bytes）。交接时只有备读；此后[主对话非作者准入](INDEPENDENT_FIRST.md)与[作者 §4 证据](../../21/README.md#4-证据与知识整合)分开落盘，Books 无写入。

| 公告位置与确版 | 首批准入核点 |
| --- | --- |
| #36 [2402.10978v1](https://arxiv.org/pdf/2402.10978v1) | 更弱断言的覆盖对象与保留信息，不是逐条保证 |
| #50 [2402.11004v1](https://arxiv.org/pdf/2402.11004v1) | 一元捷径和二元转移的分布与模型前提 |
| #162 [2402.11253v1](https://arxiv.org/pdf/2402.11253v1) | 同模型两种职责与独立偏好评价分开 |
| #181 [2402.11295v1](https://arxiv.org/pdf/2402.11295v1) | 极低位训练与实际运行数值路径、蒸馏成本分开 |
| #266 [2402.11455v1](https://arxiv.org/pdf/2402.11455v1) | token/layer 路由代价不等门控参数量 |
| #337 [2402.11573v1](https://arxiv.org/pdf/2402.11573v1) | 联合窗口编码和按句索引；同一 v1 不按旧摘要名称另计 |
| #428 [2402.11756v1](https://arxiv.org/pdf/2402.11756v1) | 通用问答上的语义加权评分，非医学采用，不保证正确 |
| #582 [2402.12030v1](https://arxiv.org/pdf/2402.12030v1) | 跨 tokenizer 蒸馏的对齐替代与教师成本 |
| #600 [2402.12065v1](https://arxiv.org/pdf/2402.12065v1) | 权重、历史 KV 和当步计算分开，不由位宽推吞吐 |

## 每日机构源续查

以下“查无本窗新增”只指列明的主题/目录边界；不以现代页面存在推断 2024 历史完整。

| 来源 | 实读范围与停止位置 | 结果或定点恢复条件 |
| --- | --- | --- |
| OpenAI | [02-18 05:32:57Z Research index](https://web.archive.org/web/20240218053257id_/https://openai.com/research) 与 [02-20 19:37:14Z](https://web.archive.org/web/20240220193714id_/https://openai.com/research)（本窗右界后）均为 51,907 bytes，SHA-256 同为 `b0df5a7c6fc775afbf494b7f0d2b00d6e93e017433b3ac45d0723d9206f8be1e`；顶栏仍是 02-15 Sora 研究。另核官方状态机器时钟，见上。 | 同期 Research 两端内容相同，所读范围无新技术条目；不主张无短暂下架条目。状态事件不迁日。 |
| Anthropic | [Research 当前入口](https://www.anthropic.com/research)、[Newsroom 研究/Alignment 邻接页](https://www.anthropic.com/news?subjects=alignment)（02-16 政策后为 02-29 企业提示词文章、03-04 Claude 3）、按官方域 02-18～02-23 查模型、Agent、可靠性；旧 Research URL 的同期 CDX 未见记录。 | 已读官方日期替代范围，无本窗正面条目；缺同期完整 research 子目录，不用新闻列表证明历史全量。仅收到同期 Research 日志/可定日原文时重开其独有条目。 |
| Google AI | [DeepMind p6](https://deepmind.google/research/publications/page/6/) 定位到 02-20 的唯一具名编译条目和邻日；并读 [Google Research 2024 p8](https://research.google/blog/2024/?page=8) 末 02-22、[p9](https://research.google/blog/2024/?page=9) 首 02-21 下一篇 02-14。另核 Gemini 1.5 的[作者发布](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)，不是本窗。 | 该日编译目录项为旧稿，不另计；LMPC 已独立去重。ScreenAI 窗内修订属于 arXiv，后来的 Research 博客不是这次事件。 |
| Meta | [Research 02-20 09:52:48Z](https://web.archive.org/web/20240220095248id_/https://ai.meta.com/research/) 真正返回 curated 卡和专题入口（42,965 bytes）；[历史 Blog 回放](https://web.archive.org/web/20240220095248id_/https://ai.meta.com/blog/) 与 [官方 Blog p8](https://ai.meta.com/blog/?page=8) 可见 V-JEPA 02-15；另定点检查 [Watermarking](https://ai.meta.com/research/publications/watermarking-makes-language-models-radioactive/) 标 02-21。 | 已查官方归档和具名材料；curation 不是全文索引。若出现同期 NLP/模型系统结果页或本窗带时钟的作者正文，仅复开新增命题。 |
| Qwen | [02-20 05:08:52Z Blog](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/) 实返 5,630 bytes，首条 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/) 源日期 02-04，其后 Qwen-VL、Qwen、OFA、OFASys 跨窗更早；[Publication](https://qwenlm.github.io/publication/) 作题名补查。 | 历史博客最新边界在窗前，无当窗新条目；不拿后日更新替代原快照。 |
| DeepSeek | [02-22 01:39:28Z 官网快照](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/) 是 6,781-byte 入口，不是日期化档；[News](https://www.deepseek.com/en/news/)、[DeepSeek-LLM Releases](https://github.com/deepseek-ai/DeepSeek-LLM/releases)、[Coder Releases](https://github.com/deepseek-ai/DeepSeek-Coder/releases) 与 [DeepSeekMath 项目](https://github.com/deepseek-ai/DeepSeek-Math) 定点互查，Math 项目 README 02-05 窗外。 | 同期 Research 全目录未恢复。接受 02-20 本窗日期化官网 Research、项目提交与公开记录绑定，或带版本的技术原文；已有仓库结果不重跑。 |
| Moonshot | [Kimi 02-20 13:49:23Z](https://web.archive.org/web/20240220134923id_/https://kimi.moonshot.cn/) 实返 2,372 bytes 应用壳，无文章数据；又查 [Platform Blog](https://platform.kimi.com/blog)、[官方仓库组织](https://github.com/MoonshotAI)，没有 2024-02 目录页，组织按创建日 API 403。 | 需要 02-20 平台历史文章索引、可见正文或可定公开日的官方技术归档；不要再把应用 shell 或邻日融资消息计作技术覆盖。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)、[官方发布索引](https://docs.z.ai/release-notes/new-released) 及 [ChatGLM-Math 作者原仓](https://github.com/THUDM/ChatGLM-Math)（仓页首日期 04-04），02-18～02-23 的官方 GLM 模型/训练关键词未恢复本窗技术项。 | 需要同期 Research 日期档或现存能定日的作者原件，不能用 04-04 证明整个项目此前无研究。 |
| ByteDance Seed | [官方列表 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)，论文 type=1、博客 type=2，`x-tt-locale: US/CN` 分跑，跟 `next_page_token` 至 `has_more=false`；用实返 `sub_article_list[].ArticleMeta.PublishDate` 毫秒换 BJT。论文 US 19/18/10、CN 0/0/0，共 47 可见 ID（不是后台 total=52），最早 01-19、最晚 12-19；博客 US 2/0、CN 2/0/0，各只见 10-11、12-12。 | 已检查可见历史目录，02-20 无项；后台 total 和实返差额不作隐藏条目或全覆盖推断。若出现同期公开且有真实日期的差额项，再定点核验。 |
| Baidu ERNIE | [技术博客入口](https://ernie.baidu.com/blog/zh/) 实际返回站点壳；[PaddlePaddle Releases](https://github.com/PaddlePaddle/ERNIE/releases) 可见当前 4.5 后发布，不是同期文心模型日期索引。[公司 01-15 原通告](https://ir.baidu.com/news-releases/news-release-details/baidu-responds-recent-media-reports-ernie-bot/)非本窗技术变更。 | 需要 2024-02-20 的文心技术历史索引/原报告或可定时的当时官方发布记录，不拿较旧 Paddle 工具链替代。 |
| MiniMax | [国际博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[仓库组织](https://github.com/MiniMax-AI) 和 [Agent Tech Blog](https://code.minimax.io/docs/techblog) 当前均实返；中文页面旧可见模型条目为 MiniMax-01，仍晚于本窗；02-18～02-23 官网模型/技术日期搜索与同期 CDX 无材料。 | 需要 2024-02 的日期化官方博客存档、作者技术报告或可绑定到本窗的原始 release；不把当前站点栏目当 2024 历史档。 |

MiMo 按 §2 的出版披露为不适用；混元按明确暂停不访问。没有从延后的 OpenAI 状态事件触发本日候选。

## 实际触发：llama.cpp 主线合并

GitHub API 当次 403，改用 [官方主线日期页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-02-19&until=2024-02-21) 的嵌入原始提交数据，按 `committedDate` 转 UTC 过滤；两个界外哨兵为 02-19 14:14:07Z 和 02-20 17:30:27Z。实际窗内为 *14 条主线提交*（02-19 20:54:12Z 到 02-20 14:58:27Z），Vulkan 同批七条不按七次产品发布计。PR 的最初公开与主线合并不是同一事件；下列是合并事件。

| 主线原件 | 处置 |
| --- | --- |
| [#5594 / c0a8c6d](https://github.com/ggml-org/llama.cpp/commit/c0a8c6db371cb3e4379900867b948879f5842201) 02-20 07:48:19Z | **交独立准入。** 原代码 ready 但满槽返回 503；此提交默认返回 200 与满槽状态，仅 opt-in 才返回 503，加载中与加载失败仍另分。客户端探针、负载准入与 liveness 不可把同一 HTTP code 永久绑定成一种语义。已读最终合并 diff 中 server 和 README，没有跑服务。 |
| [#5593 / 9c405c9](https://github.com/ggml-org/llama.cpp/commit/9c405c9f9a7cfd23511fd6b2de05dc72481119b4) 02-20 14:58:27Z | **交独立准入。** server 从独立的 prompt formatter 接入共用 `llama_chat_apply_template`；无显式覆盖时读模型元数据。改变兼容与模型实际收到的角色序列，需以模板身份和版本做一致性验证，不宣称解释任意模板。已读合并版 server/format 接口。 |
| [#5502 / b9111bd](https://github.com/ggml-org/llama.cpp/commit/b9111bd209c7b11b0592450a6ed2e0ca545b2c84) 02-20 07:01:25Z | **交独立准入。** SYCL 量化 matvec 路径变动仍留下显式不支持的 type 和路径，GGUF 格式存在不是后端/kernel 已可执行；只采兼容边界，不采未测的运行结果。 |
| [#5604 / 8dbbd75](https://github.com/ggml-org/llama.cpp/commit/8dbbd75754d43ec7b4bbe42fb287cc2553fdf0e9) 02-20 09:58:36Z | CMake/Make 接入可选 Metal shader 源嵌入，默认关闭；改的是构建/打包，不是新计算 kernel 或已跑 GPU 的证据，作为局部变动不另提候选。 |
| 其余 | 七条 Vulkan/MoltenVK 批为 Mac 构建/兼容/CI；[CUDA #5597](https://github.com/ggml-org/llama.cpp/pull/5597) 是已启用 peer-access 的返回状态处理，nvcc flags 与 README UI 清单不构成新机制；LLaVA 1.6 的主线合并在 19:07:22Z，越过本窗右界。 |

## 原榜补检：重要修订与第二批交接

三段按题目/主题与修订提示筛，不把 1,306 篇变成审阅清单。以下是已读原件并发现具体变化的项目。待独立准入项不是 §3 已审候选，后续版本与初始事件保持分开；若母事件未审，补作必要原证与一次家族评分。

| 原榜与当窗版本 | 差额与原件就绪 |
| --- | --- |
| N340 [2402.11577v1 Extensible Embedding](https://arxiv.org/abs/2402.11577v1) | 确版题摘和 N337 原榜误用摘要一致，但采用链不同：给语言模型交付可变范围的压缩向量，不是 N337 的语境句索引与原文回读。独立准入时应比较压缩的真实 QA/LM 保真并分开 encoder 与生成器预算；原榜两条均在本窗。 |
| C812 [2402.12208v1 Language-Codec](https://arxiv.org/pdf/2402.12208v1) | 确版 PDF 11 页，§3.3、§4.4–4.5；通过在 codec 量化通路中约束首级负担并改变下游要生成的离散码，必须有同模型/码本数下游对照；分开重建、可预测性与数据量。提交 02-19 15:12:12Z，实际 Cross 公告是 02-20；网页 v2 提交发生于本窗，不将其署作这张榜的 v1。 |
| C813 [2402.12220v1 Bayesian PEFT](https://arxiv.org/pdf/2402.12220v1) | 确版 PDF 10 页，§III、语言模型控制及 TTS 反侧：在底层权重位移而非孤立 LoRA 因子上施加旧任务曲率代价，核 diagonal/KFAC 与 L2、旧域曲率制备成本、新旧任务权衡。提交 02-19 15:26:19Z，实际 Cross 是 02-20。 |
| R1240 [ScreenAI v1](https://arxiv.org/html/2402.04615v1) → [v2](https://arxiv.org/html/2402.04615v2) | §4.2、Table 4、Fig. 4、App. I 的评测资产与成绩不同；标注切片 776→4.2K，Table 4 同行 Screen Annotation 74.1→81.9、Complex ScreenQA 64.3→42.4，另一个模型行 70.5→43.5。不可解释成同人口模型改进/退化；App. I 只实指 Short 数据原件，其余写将来发布。强修订，待独核母事件/评测差额。 |
| R1248 [RoCo v1](https://arxiv.org/html/2402.06262v1) → [v2](https://arxiv.org/html/2402.06262v2) | v1 已有 block eviction。v1 App. B 将旧 Table 8 归为 LLaMA2-13B-Chat，v2 §5.3 把同组表值移作 Table 6，却写 LLaMA2-7B-Chat/XSum；不得当两次测量。真正新增的是 v2 Appendix B/Table 9 Zephyr-7B 摘要切片，block 1→16 的 BLEU 26.5→26.4、ROUGE-2 35.4→35.4，8 为 26.9/35.8；16× 是受限 prompt encoding 比值，不用于完整请求或 decode。母事件 [02-13 RoCo](../../13/README.md#roco-v1) 已审，本次不重评分。 |
| R1049 [OWL v1](https://arxiv.org/html/2310.05175v1) → [v2](https://arxiv.org/html/2310.05175v2) | v2 Appendix B 多出 N:M、结构化剪枝与混合精度结果，须拆局部稀疏结构/硬件执行与真实质量；新层级不是旧非结构化稀疏分数直接外推。强修订、精确 HTML 双边实读，待母事件与新执行条件校准。 |
| R1167 [INTERS v1](https://arxiv.org/html/2401.06532v1) → [v2](https://arxiv.org/html/2401.06532v2) | v2 新增 Appendix C 重排控制、B/E 分项与材料版本，不能只按 repo 链接排除。先核新增评价是否与 [01-16 v1](../../../01/16/README.md#inters) 的任务组结论独立。 |
| R1208 [MoE-LLaVA v2](https://arxiv.org/html/2401.15947v2) → [v3](https://arxiv.org/html/2401.15947v3) | 不是改题名：Table 5 新增 (d) `✗HbLV` 一整行；其余相邻主表文本行一致。以 [01-31 母事件](../../../01/31/README.md#moe-llava-v1) 的三阶段消融为基线，核该新增反事实是否改变训练阶段判断。 |
| R1206 [MultipanelVQA v1](https://arxiv.org/html/2401.15847v1) → [v2](https://arxiv.org/html/2401.15847v2) | 新附录 C 列所测开源模型的输入分辨率（如 LLaVA 336，若干 224）；主结果表对位数值未见变化。与 [01-31 v1](../../../01/31/README.md#multipanelvqa-v1) 的 Fig. 4/T3 区分，分辨率记录不等配平的新处理对照。[第二批独立准入](INDEPENDENT_SECOND_ADMISSION.md)确认该修订不进候选，原日报不重开。 |
| R1124 [Can LLMs Patch Security Issues? v2](https://arxiv.org/pdf/2312.00024v2) → [v3](https://arxiv.org/pdf/2312.00024v3) | 两份确版均 9 页，原件对照仅限功能测试 Table 2 与 mock 有效性局限；文字相关字段在所读范围无变化，复用 [01-27 已独核的防御评价](../../../01/27/README.md#can-llms-patch-security-issues-v2)，不采攻击实例或复现。 |
| R1140 [Math-Shepherd v2](https://arxiv.org/pdf/2312.08935v2) → [v3](https://arxiv.org/pdf/2312.08935v3) | 02-20 榜注称新增 step-by-step PPO，但两个 15 页 PDF 首屏均为正确版戳，逐页抽取文字只有版戳差异，v2 摘要、方法和数值已含逐步 PPO；未凭注释重开。不声称像素级比较。 |
| R1053 [Understanding the Effects of RLHF on LLM Generalisation and Diversity v2](https://arxiv.org/pdf/2310.06452v2) → [v3](https://arxiv.org/pdf/2310.06452v3) | 两版 34 页，可抽文字对比只有版戳变化，未见 generalisation/diversity 结论差额；仍是具名排除待非作者核。 |
| R1300 [Rewards-in-Context v1](https://arxiv.org/pdf/2402.10207v1#page=2) → [v2](https://arxiv.org/pdf/2402.10207v2#page=2) | **重开重要纠错准入。** Table 1 的 `Num of trained LLMs` 在 MODPO 行由 `1` 改为 `M`；最右列的 margin loss 没变。M 是表内偏好配置数，N 是奖励模型数，RiC 行仍是 `1`。 [MODPO 确版](https://arxiv.org/pdf/2310.03708v1#page=1)确实把不同权重配置对应到不同训练模型；不能把表格概括成所有实现必须训 M 份，也不写成新增 RiC 训练/实验或新耗时读数。母事件定位于 [02-16 官方公告回放 New #363](https://web.archive.org/web/20240216054815id_/https://arxiv.org/list/cs/new#item363)，不迁日期；未见母事件既有审阅回执，若准入须补核母事件并仅给家族一次评分。 |
| R1207 [CRAG v1](https://arxiv.org/html/2401.15884v1) → [v2](https://arxiv.org/html/2401.15884v2) | §4 三状态阈值未新建；Table 3 的 Self-CRAG `w/o selection` 第一生成器列由 57.9 更正为 24.9，另一列 57.9 不变；新 Limitations/Appendix B.3 说明搜索质量风险及输出格式失败可计入准确率。拟独核评估差额，不用未归一 Eq. (1) 作为概率证明，不以领域案例作外推。 |
| R1165 [EASYTOOL v1](https://arxiv.org/html/2401.06201v1) → [v2](https://arxiv.org/html/2401.06201v2) | §5.1 新增 ToolBench 的检索器对照，Table 5 的 GPT Ada 是额外候选池来源，不能把全链解决率归因于工具说明压缩，也不改变调用权限。待独核是否具备可比条件及母事件。 |
| R1145 [Instruction Mixing v2](https://arxiv.org/html/2312.10793v2) → [v3](https://arxiv.org/html/2312.10793v3) | §4 已有 7B/13B、比例/样本量和 FLASK 的相同实验；Table 1 小数精度降低、部分复述、追加示例和资源附录，没找到新数据干预或相反结论。仅具名排除重开，若发现舍入以外的单元格纠错再核。 |
| R1187 [SSR v1](https://arxiv.org/html/2401.10417v1) → [v2](https://arxiv.org/html/2401.10417v2) | 两版 §4.1–4.5 调度、§5–6 实验与映射讨论章节不变；可抽正文主要是引用措辞、Eq. (2) 排版等，未见布局/资源实验差额。不以引文新版重开。 |

### New 补查交接：可改变系统判断

以下 exact v1 HTML 实返全文，均在 02-20 原榜 New，记录的是作者准入主张与可独立复核的定位，不提前写成证据验收。对 N26/N27/N28/N98/N212/N250/N327/N340/N346/N367/N457/N507/N549/N594/N677/N741/N747/N748，另取得 DataCite 登记钟在 02-20 03:37–04:12Z 与原榜一致，仅作联合日期旁证；直接归属仍用实际公告及确版。未发现可实证的早正文时不扩大为无条件全球首发。

| New 项 | 原设计疑点 → 实际增量 → 应核选择 |
| --- | --- |
| N26 [Relative Preference Optimization](https://arxiv.org/html/2402.10958v1) | 同 prompt 成对未覆盖异 prompt 数据 → 相似问题的加权跨 prompt 对照 → 核不相干或难度不同的问题会否引入伪偏好；§§3–4/B。 |
| N27 [Persona Drift](https://arxiv.org/html/2402.10962v1) | system persona 稍有上下文就保持的假设 → 多轮自聊跟踪、split softmax 分组归一 → 核固定权重/提示提醒的替代，以及自聊、开源受测模型和真实对话不同；§§3/6。 |
| N28 [GLoRe](https://arxiv.org/html/2402.10963v1) | 终答正确不足以定位改哪一步 → 继续 rollout 成功率做前缀 value 代理，区分全局/局部修复 → 核固定 best-of-3 与额外训练/采样，非逐步正确真值；§§4–5/G。 |
| N73 [Model Editing by Pure Fine-Tuning](https://arxiv.org/html/2402.11078v1) / N92 [Sequential Memory Editing](https://arxiv.org/html/2402.11122v1) | 不是同一事件：前者检验是否真需特殊 editor（conditional likelihood、paraphrase/随机事实）；后者检验连续修改与隔离方法的旧能力反侧及新格式取回。核两者自己的反事实，勿把单编辑分数与连续更新的内存验收合并。 |
| N98 [Speculative Streaming](https://arxiv.org/html/2402.11131v1) / N457 [SPACE](https://arxiv.org/html/2402.11809v1) | 两条单模型提议路径：前者以 future n-gram 目标在 target 内提供草稿，后者用半自回归微调与同次调用并行提议/验证。分别核固定模型、解码策略与提交语义，勿把匹配贪婪输出外推任意采样、也不比较未配平加速数。 |
| N112 [PANDA](https://arxiv.org/html/2402.11161v1) / N182 [Dissecting Human and LLM Preferences](https://arxiv.org/html/2402.11296v1) | 前者测自由答案 correctness 对人工判据的匹配、模型 size/域外反侧；后者分离模型偏好和人工偏好对属性的依赖。仅核普通评估切片、标签与排序资格，不纳入可用于操纵评价的操作。 |
| N127 [LaCo](https://arxiv.org/html/2402.11187v1) / N164 [MoRAL](https://arxiv.org/html/2402.11260v1) | 前者将末层权重差折回保留层，需比直接删层及旧能力；后者用 LoRA 专家承接连续学习，需分离容量增加与真实减少遗忘。均须区分参数/活跃数、运行和同预算质量。 |
| N212 [AgentOptimizer](https://arxiv.org/html/2402.11359v1) | 模型权重不可更新 → 迭代离线改函数库，回滚与早停作用于工具资产 → 只核良性任务、验证和控制边界，不给任意函数生成自动执行权；§§2–3。 |
| N232 [Modality Preference Fine-tuning](https://arxiv.org/html/2402.11411v1) / N338 [Visual ICL](https://arxiv.org/html/2402.11574v1) | 前者核视觉条件偏好与文本捷径的控制；后者核视觉示例/查询格式及信息流分析，不当同一模态对齐方法，也不把注意力读出当独立因果。 |
| N236 [LoRETTA](https://arxiv.org/html/2402.11417v1) / N300 [FlexLoRA](https://arxiv.org/html/2402.11505v1) | 张量列车低参数更新与异构客户端不同 rank 的全矩阵/SVD 聚合是两种成本问题；分别核低秩容量、实际训练算子与服务/保留资产、秩下发与服务器成本。 |
| N249 [Momentor](https://arxiv.org/html/2402.11435v1) | 全视频语义分不清时间定位 → grounding 的时间编码与事件序列消费 → 核有无真实定位控制及相近时间边界反例，而非仅记录新视频 benchmark。 |
| N250 [Perils of Self-Feedback](https://arxiv.org/html/2402.11436v1) | 自评文字改善不等于任务改进 → 交换自身/外部来源与质量条件，分 self-bias 和真实结果 → 核独立反馈成本与何时需外部检查；作为 Self-Judge 的相邻反侧，不混合协议。 |
| N268 [When Do LLMs Need Retrieval Augmentation?](https://arxiv.org/html/2402.11457v1) / N593 [SlimPLM](https://arxiv.org/html/2402.12052v1) | 一个校准消费者的过度自信再触发检索，一个另用小代理同时决定何时和检什么；分检索召回、生成净收益及代理/漏触发费用，目录同类不能去重。 |
| N287 [Planning-Aware Techniques](https://arxiv.org/html/2402.11489v1) / N679 [FFN Keys vs Values](https://arxiv.org/html/2402.12233v1) | 前者以计划相关控制检验生成器是否执行约束；后者对 FFN 两侧更新做受控编辑/适配对照。避免把规划格式或 FFN“记忆”比喻视为因果证据。 |
| N327 [LongAgent](https://arxiv.org/html/2402.11550v1) | 单窗口不足 → 给并行局部读者并加入冲突处理，汇总长文答案 → 核跨块证据/冲突退路和多调用费用，128K 任务不等基础模型原生窗口。 |
| N346 [Zeroth-Order Benchmark](https://arxiv.org/html/2402.11592v1) | 免反向传播降低峰值的判断 → 受测多种 ZO/FO 及迭代、任务难度，核由多少 forward 和墙钟换内存，不能将可装入当成可训练到同质。 |
| N367 [Softmax Attention Adapts to Function Lipschitzness](https://arxiv.org/html/2402.11639v1) / N526 [Symbolic Multi-Step Mechanistic Analysis](https://arxiv.org/html/2402.11917v1) | 一份在受控回归中比较 softmax 的邻域适应与线性替代，一份用合成多步任务与干预测跨层可读状态；分别核假设与替代解释，不抄自然任务的 ICL/推理保证。 |
| N374 [Competition of Mechanisms](https://arxiv.org/html/2402.11655v1) / N444 [What Evidence Do LMs Find Convincing?](https://arxiv.org/html/2402.11782v1) / N450 [Attention Distillation in RAG](https://arxiv.org/html/2402.11794v1) | 分别定点核 counterfactual 与参数记忆竞争、冲突文档的相关性/文风干预、teacher 注意力选作 retrieval 监督时何种 token 有效；保一般机制和聚合结果，不对专业内容作建议。 |
| N466 [Head-wise Shareable Attention](https://arxiv.org/html/2402.11819v1) | 全层共享过粗 → head 级直接共享与训练后共享对照 → 需核是输入投影或输出、共享参数不等 KV 共享，及质量和真实存储。 |
| N471 [RetPO](https://arxiv.org/html/2402.11827v1) / N653 [BIDER](https://arxiv.org/html/2402.12174v1) | 不只组合两层 API：前者把指定检索器偏好用作 query rewrite 监督，后者优化已取文档对特定生成器的消费形态；训练模型变更后各有重验证，不能把旧检索分/摘要当独立 grounding。 |
| N507 [Revisiting KD for Autoregressive LMs](https://arxiv.org/html/2402.11890v1) | 更强 teacher 一概更好 → 受测更大 teacher 可劣，按 token 分开预测/蒸馏分布 → 核模型/预算对照、改动 loss 与不同任务退化。 |
| N519 [Learning to Edit](https://arxiv.org/html/2402.11905v1) / N520 [DLMA](https://arxiv.org/html/2402.11907v1) | 前者编辑训练与线上检索分责，分别验资格内改和资格外保留；后者用对比提示分布产生训练 pair 和自奖励信号，区别冻结 JM 的 Self-Judge，并核共错及独立反馈。 |
| N540 [CoCo-Agent](https://arxiv.org/html/2402.11941v1) | 一个 action 单序列将类型和目标缠在一起 → 类型先行、目标有条件并读细布局与截图 → 核感知提升和分解效果各自是否有消融；仅良性离线执行。 |
| N549 [DB-LLM](https://arxiv.org/html/2402.11960v1) | 二位表示不规定实际算子 → 两个二值分支与依预测歧义调整蒸馏 → 核同位宽基线、模拟算量与真实 kernel；与 OneBit 的单 sign 矩阵/FP16 scale 不同。 |
| N592 [Model Tailor](https://arxiv.org/html/2402.12048v1) | 微调后用小 patch 与补偿保护旧能力 → 对照微调全权重与剪掉局部更新；拆新旧任务分母，不能将 patch 数量当部署开销。 |
| N594 [Confused NLG Criteria](https://arxiv.org/html/2402.12055v1) / N639 [Meta Ranking](https://arxiv.org/html/2402.12146v1) | 前者用单维度扰动和人审界定 scorer 维度串扰，后者用参考问答比较估单答案可靠性；两者共同要求标出依据与误判分母，不记录操纵方法，不把排序当概率。 |
| N634 [BiXT](https://arxiv.org/html/2402.12138v1) / N665 [Browse and Concentrate](https://arxiv.org/html/2402.12195v1) / N677 [AnyGPT](https://arxiv.org/html/2402.12226v1) | 输入/latent 双向读写、视觉编码前多图上下文反馈、多模态统一离散词流是三个不同交付接口；分别核复杂度、额外视觉读取与码本/解码器预算，不从指标推通用多模态能力。 |
| N698 [LoRA Ensembles](https://arxiv.org/html/2402.12264v1) / N706 [Explain then Rank](https://arxiv.org/html/2402.12276v1) | LoRA 后验近似与语言解释用于分数尺度校准各有条件；核 ensemble 成本/选择题分母，以及监督、独立概率校准和排序净收益。 |
| N705 [WorldCoder](https://arxiv.org/html/2402.12275v1) / N708 [Adaptive Skeleton Graph Decoding](https://arxiv.org/html/2402.12280v1) | 前者在良性 gridworld 中将预测模型写成可测试状态转移并做规划，后者先显式提出小任务依赖与难度再调度并行/选模型。模拟器、并行运动不作真实安全或服务净提速授权。 |
| N741 [Critical Evaluation of AI Feedback](https://arxiv.org/html/2402.12366v1) | RL 后增益可能只是 judge 更强 → 含同教师强度的 SFT 分支、SFT 数据量与多模型/协议对照 → 必须分算法与标注强度，不能写成 RL 总是无效；§4、App. A/C。 |
| N747 [Sequoia v1](https://arxiv.org/html/2402.12374v1) | 固定 proposal tree 不能同时最优适配预算、温度和硬件 → 树结构优化、提议验证与硬件测时分责，核 §4/App. C。后来的 L40 数字纠错已归 [03-02 的 v2 事件](../../../03/02/README.md)，不能反向把 v1 数称有效实测，也不迁本窗。 |
| N748 [FiT](https://arxiv.org/html/2402.12376v1) | 固定裁剪画布与 test 分辨率延展混淆 → 可变长度 patch 序列训练及位置外推分别消融 → 区分 OOD 尺寸、序列成本和画质，不能拿自由 aspect 当任意分辨率保证。 |

系统同义词补检（GEMM/collective/kernel/serving/prefill/compile/offload/parallel）落位：N44 是通用异步 FL 的更新陈旧度与统计异质性加权，未提供大模型状态/链路或运行约束；N61 是通用光子 GEMM，四 DNN 的跨层估算尚未进入 LLM 计算/数据流可比口径；N416 是 MNIST/FNN 压缩修复，不给 LLM 数值或可执行约束；R1187 已具名版本排除。两条有明确主线增量的原件另交准入：N243 [OptEx](https://arxiv.org/abs/2402.11427v1) 用历史梯度做预测以并行部分优化迭代，核有误差的依赖与理论速度条件，而不仅是分布式 batch；N553 [COMEDY](https://arxiv.org/abs/2402.11975v1) 单模型持续维护有损会话记忆，与可回读检索库分责，核跨会话事实遗漏与记忆重写费用，不从拟人/对话评分推事实持久性。N558 [PrivateLoRA](https://arxiv.org/abs/2402.11989v1) 候选限于防御性聚合证据：只核适配效用与隐私读数/训练稳定性之间的权衡，不采成员攻击做法或以经验测试认证隐私。

分层排除样本：N71 因果发现文献编排、N375 通信任务仿真见前；N1 是社会偏差题库/量表的局部检查，尚无改变通用模型部署或判分机制的控制；N579 是 SFM+LLM 语音翻译既有文献比较，文中反而说明协议不支持识别最佳构件；C762 SFT 专用科学教学对话/评测，主实证不隔离通用长窗输入交付或训练机制，暂不沿 AI for Science 主题展开；N725 社会模拟的三案例不足以改变 Agent 共识协议；N626 图像评论人机秩相关范例不直接改变证据交付或判分机制。对双用与攻击路线仅记录按范围隔离，不读实施/复现，不把此范围视为安全证据。首批九项以外的这些准入主张尚不是正式审阅或日级覆盖批准。

### 重点原件核对

- **N340**（确版 §2.1–2.4、Tables 2–3）：逐块用 embedder 生成表示，按缩放因子等间隔取样，decoder 消费旧压缩表示和当块原 token；双阶段自回归训练时 decoder 冻结。用 LLaMA-2-7B 的 4K 读出，Table 2 多文档均分 22.60→26.92，MultiFieldQA 36.80→33.90。Table 3 单 A800-80G、100 次、预测末 512 token、缩放 32 下，32K online/offline 21.59/15.79 GB，1.57/0.12s；离线路径不计预制 embedder，且不能用这个时钟推生成服务。预制/复用身份、在线预算、局部事实保留另验，不是 N337 的返回原文或无损压缩。
- **N741**（确版 §4.1–4.2、Figs. 3–4、App. A/C）：固定单轮 ShareGPT prompt 池，示范教师、偏好 critic、held-out evaluator 三角色；主实验评估与 critic 同身份同评分模板。DPO 的训练偏好对优先用教师回答加学生回答，不应写成完全由当前策略抽两答。更强的 teacher-only SFT 匹配或超过弱 teacher＋强 critic 的全链；作者还测强模型同时作为前置 SFT 教师与 critic（强教师示范 10%），新增代理收益缩小。两分支预算和评估独立性均有限，不授“RL 没价值”。Ch31 [现有教师强度与反馈信息分责](../../../../../books/part-04-training-system/31-rlhf.md#L667)是反馈改写实例；若独核准入，优先判断是否需补同 teacher/critic/catalog 角色控制，而不是重写 RL。
- **N747**（确版 §§3.1–3.3、4.1–4.2/Tables 3–4、App. C）：同验证过程对比树结构 Fig. 5a，同树对比验证/采样 Fig. 5b；带硬件测时选择不等最大平均接收长度。Table 3 A100/Vicuna-33B/SL1.3B，硬件选型 2.37×（4.41 token/步）对固定 256 的 1.72×（5.30 token/步）；不是服务延迟/SLO或单独改变深度的对照。验证的分布结论绑定剩余质量处理和替代 proposal 的定义；树规模结论另需接受率假设。明确排除 Table 5 后续已纠错的 L40 数值。需比 Ch48 硬件预算与树验证的实际现有正文，不写书。
- **N98**（确版 §3.2/§4、Tables 1–2、App. B）：多流 LoRA、部分上层初始化，只主流保存 KV；同一前向验证前草稿并生成下一草稿。是重新微调后的目标模型，不证原 checkpoint 分布等价。主表单 A100-80G、FP16、batch 1、greedy；当树更大进入计算瓶颈时 Fig. 5 速度反向，剪枝多一项训练/搜索成本。保 T=1 另协议、线上 TTFT/适配费用和多并发局限。
- **#5594**：核最终 diff 的旧 503→新默认 200 与 opt-in 503，ready/空闲和模型加载状态仍有独立逻辑。[Ch61 Readiness](../../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活)现有实现资格与 probe 路径，[Ch56 admission](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L86)现有槽与 KV 容量；这个具体版本用以检验常规探针不能把短时饱和误表为进程失活，也不能用 HTTP 200 自动授一个新请求的容量。没有重跑服务或测试。

下一步：[独立第二批证据](INDEPENDENT_EVIDENCE_SECOND.md)的 C812/C813 条件已更正到[日报 §4](../../21/README.md#4-证据与知识整合)，对应 Ch22/Ch30 窄段均已[独立写后通过](INDEPENDENT_BOOKS_POST.md#第二批写后复核)，两处局部写权释放。#5594/#5593/#5502 已从最终合并差分写入日报并通过[独立工程证据](INDEPENDENT_ENGINEERING_EVIDENCE.md)，已有 Books 覆盖，不写共享章、不重取受限 API。其余 New 和具名排除仍按独立分批处理；普通排除按项目主题抽检，不将未独核的 1,306 条写成逐篇扫清。只有缺同期档案的具体机构源才按外部条件重开。

第三批 A 组按[独立准入](INDEPENDENT_TOPIC_ADMISSION_A.md)逐项匹配同一 SHA-256 的 02-20 原榜：N26/27/28/73/92/98/112/127/164/182/212/232/249/250/268/287/300/327/338/346/457/593，均为首段 New，原页止于 1306。确版 HTML 的 18 项标准、4 项必要深入证据已写[日报 §4](../../21/README.md#4-证据与知识整合)；本组不写 Books，待非作者按局部控制和安全范围复核。A 组回执不代表其他 New 或排除项验收。

## 剩余具名与独立复核交接

以本日 §3 和独立准入回执相减，剩余具名 New 是 N236/243/367/374/444/450/466/471/507/519/520/526/540/549/553/558/592/594/634/639/653/665/677/679/698/705/706/708/741/748（30 项），不是全榜余数；R1300 另外按重要纠错送准入。上述 New 的原榜位置与确版均已恢复：N243 [OptEx](https://arxiv.org/html/2402.11427v1#S6) 只需比较梯度历史近似、串行迭代与实测全时钟（Fig. 4 为小 Transformer）；N553 [COMEDY](https://arxiv.org/html/2402.11975v1#S2) 限通用会话的有损摘要/重压缩成本及留存边界；N558 [PrivateLoRA](https://arxiv.org/html/2402.11989v1#S4.T1) 只备防御性聚合、非人物类别的效用与稳定性结果，不取攻击方法、操作或实例。N592 [Model Tailor 主文 PDF v1](https://arxiv.org/pdf/2402.12048v1#page=6) 实返 18 页，核 §§4–5/Tables 1–3；HTML 标题是 Appendix，不替代主文。其余 26 项沿上面逐项给出的 v1 HTML 或 N679 的确版定位，未准入不进 §3。

具名排除仍需非作者实核：R1053/R1140 可从两版逐页 PDF 文本核是否只有版戳；R1145 必须用匹配实验行排除小数舍入与新示例，不复用输出样例；R1187 核方法、实验与 Eq. (2) 的排版位置；R1124 只核相同功能单测表和 mock 有效性，不从整份论文提取攻击材料。R1206 已有第二批准入排除回执，不重做未变化结论。LMPC N261 复用前日公开 push 与精确 PDF 的对照；对其他母事件不以同家族替代有效证据。

普通排除样本供独立抽检：作者从原榜重读以下 10 条的题摘，按不同理由分层，不声称这是非作者抽检结果。系统相邻 N44 [异步联邦](https://arxiv.org/abs/2402.10991v1)、N61 [光子 GEMM](https://arxiv.org/abs/2402.11047v1)、N375 [物理层仿真](https://arxiv.org/abs/2402.11656v1)、N416 [MNIST/FNN 压缩修复](https://arxiv.org/abs/2402.11737v1) 均未建立可迁移到本日报主线的大模型执行或状态约束；综述 N71 [因果发现](https://arxiv.org/abs/2402.11068v1)、N579 [语音翻译](https://arxiv.org/abs/2402.12025v1) 没有新对照或实现；评估/应用 N1 [CheckList](https://arxiv.org/abs/2402.10899v1)、N626 [图像评论](https://arxiv.org/abs/2402.12121v1)、N725 [社会模拟](https://arxiv.org/abs/2402.12327v1)、C762 [科学导师](https://arxiv.org/abs/2402.11111v1) 分别是局部题集、特定评论秩对照、三个模拟案例及专域训练/评价，不改通用判分、执行或输入交付机制。其余非抽中不称逐篇核验，出现共同误判再只扩对应层。

## 日级复核前来源对位

- 冻结 arXiv 的同 SHA-256 原页实际数为 New/Cross/Replace 749/71/486，末位 #1306。此数仅验原榜覆盖，不替代项目主题筛选或候选证据。验收可沿上方具名与分层样本回点，避免再把宽榜变成待办。
- ByteDance Seed 原始分页的 `BaseResp.StatusCode` 均成功；按 `ArticleID` 与 BJT 机器字段复算，论文 US 19/18/10 共 47 个、CN 0/0/0，博客 US 2/0、CN 2/0/0，两语种各走到 `has_more=false`；实返日期无 02-20。总量差不是可定日漏项，不用它声称官方全历史库无遗漏。
- llama.cpp 原日期页以各 commit 自带时区转 UTC 后复算：本窗 14 条，左哨兵 [#5039](https://github.com/ggml-org/llama.cpp/commit/9d679f0fccd4030779ed3c7684a40122fe41806c) 为 02-19 14:14:07Z，右哨兵 [#5611](https://github.com/ggml-org/llama.cpp/commit/4ed8e4fbe) 为 02-20 17:30:27Z，均不在本窗。普通工程排除样本是 #5604（可选构建打包）、#5597（已启用状态的返回处理）、[Vulkan CI](https://github.com/ggml-org/llama.cpp/commit/22f83f0c383e12106692b8afc224d61b8993a52c)（测试构建），不重开已通过的三项。
- 机构源按上方具体日期路径和停止位置复核。OpenAI 两端缓存 SHA 再核一致，[官方状态](https://status.openai.com/incidents/01JMYB5NB6F20YWVCM96ABDTC1)第一条在北京时间 02-21 07:40；不入本窗。Anthropic 仅对有日期的官方替代范围下结论，缺同期 Research 全目录；同 DeepSeek、Moonshot、Z.ai、Baidu ERNIE、MiniMax 的原档分别依各自恢复条件，不因目录缺失阻塞已得到的原件。混元继续停用。
