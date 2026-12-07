# 2025-02-21 Daily — 来源发现与归属记录

- 唯一补跑窗：北京时间 2025-02-20。初次检查 2026-12-02 15:33:44 +08:00；在同一执行轮对具名疑点作补核。旧 Daily 仅定点核同家族归属，不用 Weekly、Catchup 或跨日池。
- [arXiv 历史公开榜](https://web.archive.org/web/20250221001126id_/https://arxiv.org/list/cs/new) replay 保存 SHA-256 `b19af0b135b43671b5dee215863a9788a1f510ebef0446ce711b3d995ad8d5b6`；页头 Thursday, 20 February 2025，New 407 / Cross 38 / Replacements 328，全榜是发现入口，非本项目筛选完成量。对应 [官方公告/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 的 02-19 周三 20:00 ET 公告批次，即 02-20 北京；Wayback 抓取时刻不是论文公开时刻。按同一 ID/版本去重，`submitted` 字段不作公开日。
- 搜索主题与停止点：在当批 `#item1`–`#item773` 中，按 `cs.CL/LG/DC/AI` 的预训练、语言/长上下文、推理/后训练/压缩、训练系统、推理/工具与可靠性；`cs.CV/RO` 的基模、生成、world model、VLA、闭环控制；`cs.AR/PL/OS/PF` 的 kernel、编译、GPU 调度、算子或并行；`cs.IR/MA` 的检索、记忆、Agent 协作。标题与摘要分别搜索同义词如 Transformer、MoE、recurrent、KV、attention、draft/verification、inference serving、collective、runtime、cache、quantization、resource allocation、multimodal、action-conditioned、RAG/agent；再以相关标题和 `Technical Report/System Card/Qwen/DeepSeek/foundation model/audio language/VLA` 补扫新命名；范围、贡献与重要变化都以完整题摘/精确原件而非字符串命中决定。覆盖止于这一页的主题切片，不展开非相关 Cross 或全部 328 个替换。当前官方页轻量核撤回、勘误、纠错、重要修订信号；对具名疑点定点取 exact HTML/版本记录。
- 检查时将暂停的腾讯混元官方/关联/无法隔离内容排除，及指定的单个 OpenReview 条目不访问、不搜索、不使用镜像。不泛排其他 Google/会议来源。AI for Science 暂缓。敏感材料不复现/不执行，安全材料只核具名防御范围，未采用攻击方法。

## 官方来源：入口、边界与停止

| 来源 | 实际检查与复查入口 | 执行结果 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/) 与 [RSS](https://openai.com/news/rss.xml)，看 02-18 的 SWE-Lancer 至 02-21 安全公告；同 RSS 还核到 02-25 深度研究 System Card、02-27 GPT-4.5 System Card。 | 02-20 10:00 GMT [Uber 官方文章](https://openai.com/index/uber-enables-outstanding-experiences)是已有 API 客户案例，不是新训练/推理机制。SWE-Lancer 精确替换窗内看同稿，不能重复计。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Sitemap](https://www.anthropic.com/sitemap.xml)、[News](https://www.anthropic.com/news)；官方域定点查 02-18～24 模型、Agent、可靠性；停在可核 [Claude 3.7 Sonnet/Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) 的 02-24。 | 当期可浏览的 Research 档案未恢复，不报零；只接合法同日报告、缓存目录或带公开日期的一手条目。 |
| SRC-GOOGLE-AI | [DeepMind Blog p8](https://deepmind.google/blog/page/8/) 有 2025 Feb 分组，核到 Frontier Safety Framework、Gemini 2.0、Flash-Lite 的近窗原件；[DeepMind Publications](https://deepmind.google/research/publications/) 与 [Google Research Blog](https://research.google/blog/)、[Publications](https://research.google/pubs/) 按日期/主题定点。 | Blog 边界可核，目录不足覆盖 Google Research 全部当日主线研究，保留。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 与 [Blog](https://ai.meta.com/blog/)，02-18～22 主题；02-20 [Orakl/DINOv2](https://ai.meta.com/blog/orakl-oncology-dinov2-accelerating-cancer-treatment/) 是既有模型医学应用，范围外；核 [MLGym PR #1](https://github.com/facebookresearch/MLGym/pull/1) 和 [PR base 精确 README](https://github.com/facebookresearch/MLGym/blob/aa16a477fcb01f21a08150e0f5cc23130a9a4c3b/README.md)。 | 目录历史切片不足。MLGym PR 的 `created_at=2025-02-19T23:28:13Z` 为北京时间 02-20，已可读的 base README 有 task config 入口和 harness 名，不证创建当时 public/最终 PDF 发布，PR 改 headers、gitignore 等不独立准入。 |
| SRC-QWEN | [官方 Blog](https://qwenlm.github.io/blog/) 与 [镜像源码提交窗口](https://github.com/QwenLM/QwenLM.github.io/commits/main/?since=2025-02-15&until=2025-02-25)；[02-20 patch](https://github.com/QwenLM/QwenLM.github.io/commit/2390e5dd660cb720cf8bc464067a7d2b44edf290) 只涉及站点 config、404 页面/CSS/head；相邻 QwQ-Max preview UTC 提交 02-24 本窗外。精确对照 [01-26 原博客](https://qwenlm.github.io/blog/qwen2.5-vl/#model-architecture) 与 [New #382 技术报告](https://arxiv.org/html/2502.13923v1)。 | 不重计 architecture 和 model launch；本窗仅采用技术报告的阶段配方/数据等新公开信息。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/) 和 [API Docs](https://api-docs.deepseek.com/)，近邻技术/版本查漏，日期近邻尝试 `/news/news250218` / `/news` 均 404，官网有效响应只给动态当前站。 | 定点入口用尽，不能证明历史窗覆盖。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 读 02-17 与 02-19，和 [MoBA](https://github.com/MoonshotAI/MoBA) 02-16～21 版本切片，从 `28458cc...` initial (02-18 UTC) 到 `ae6f80b...` (02-19 UTC)；核 arXiv New #23。 | Blog、仓已披露块路由与 sparse/full attention 分支。论文将同核心写成正式稿，不冒充新增独立技术，不以 repo creation 单独断言首次公开。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不调用任何入口。 | 本次不恢复。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查、[发布说明](https://docs.z.ai/release-notes/new-released)，限定 02-20 GLM/多模态/训练/Agent。 | 目录可返回，但只得到较新记录，缺目标日连续范围。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)，官方英文接口带 `x-tt-locale: US`，[论文 p60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true)、[p80](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=80&order_desc=true)、[技术 Blog p20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&count=20&page_token=20&order_desc=true)。 | p60 尾 `ID219 PublishDate=1740412800000`=02-25、next=80；p80 头 `ID202=1739721600000`=02-17，has_more=false。Blog p20 相邻 `ID2455=1740412800000`=02-25、`ID2439=1739289600000`=02-12，止于跨窗，不扫下页；接口切片无 02-20 条目。 |
| SRC-BAIDU-ERNIE | [中文 Blog](https://ernie.baidu.com/blog/zh/)、[仓库 releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)，近窗技术主题，现存 release 最早列 ERNIE 4.5 公开开源。 | 2025-06-30 release 与历史当窗不同；未恢复更早的连续 02-20 目录。 |
| SRC-XIAOMI-MIMO | [官方站点](https://mimo.xiaomi.com/) 与 [XiaomiMiMo 的仓列表](https://api.github.com/users/XiaomiMiMo/repos?per_page=100)，最早工件 MiMo 的 `created_at=2025-04-26T09:31:17Z`。 | 当窗早于 MiMo 对外来源，不适用；不外推小米所有研发不存在。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 为分组来源，实际近窗核英文/中文 Blog 和 [MiniMax-01 当期官方首发](https://www.minimax.io/news/minimax-01-series-2)，原标 2025.1.15。 | 模型首发已窗外；当前目录重整未恢复 02-20 当日快照，不拿旧首发解释为零新增。 |
| SRC-OPENREVIEW | 仅按实际论文线索，MATS [本届作者规则](https://icml.cc/Conferences/2025/AuthorInstructions#reviewing-and-author-response) 明确稿件评审期不公开；MMTEB [ICLR 2025 正式条目](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fc0e3f908a2116ba529ad0a1530a3675-Abstract-Conference.html) 与早期稿面/接口恢复尝试；用户暂停单项未触碰。 | MATS 的投稿不是一个更早公众事件。MMTEB 有 2024 项目工件，但不能由仓库活动或后日录用倒推精确正文公众日期，§5 隔离。 |
| 按需其他 | 未见源清单定义的可确认当日新会议批次、重要协议或系统 release 触发，不扫描整组。定点核 [vLLM v0.7.3 API](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.7.3) 只判断归窗，非 Weekly release 扫描。 | release 的 UTC 字段 02-20 17:08:41 对应北京时间 02-21，窗外。 |

## 原始筛选与转折

标题含义明确且无重要纠错/风险信号的范围外条目仅记判断；阈值争议项读完整题摘与必要对照。入选正例的精确版本、审阅与处置见日报 §3–4；以下仅保留排除、版本与改判依据，非另一份候选账本。

| 身份 | 类型 | 处置与依据 |
| --- | --- | --- |
| 2502.13160，2502.13165 | New；Agent | 前者用 Agent 仿真社会传播/信息不对称，摘要没有支持可用于任意协作的执行语义；后者为金融交易应用，不把指标改善当通用 Agent 执行机制。 |
| 2502.13172，2502.13167 | New；安全 | 13172 的中心对象是攻击方法，未采用或复现，没有不依赖该方法的独立防御准入依据。13167 是合约工具场景；不扩展到漏洞复现或构造。 |
| 2502.13162，2502.13603，2502.13946 | New；敏感内容 | 完整公开题摘只作准入，候选主要依赖涉及规避或攻击的原实验，当前不核其复现，不以结论作通用防御保证。最小防御判断是保留独立验证与授权/隔离边界，不收攻击器。 |
| 2502.13189 | New #23；MoBA | [原作者 Blog](https://platform.kimi.com/blog) 与 repo 已公开核心；同核心不重复收录。 |
| 2502.13295 | New；Palisade | [作者公开页](https://palisaderesearch.org/research/specification-gaming) 标 02-19，有同核心正文线索，按窗外关闭本项。不采用操作素材。 |
| 2502.13233、2502.13361、2502.13449、2502.13886、2502.13959、2502.13775 | New；暂缓范围 | 医学 QA/药物/材料等 AI for Science 及行业对齐任务，正文不收。 |
| 2502.13337、2502.13476 | New；表层相关 | 前者为学生作答评分 RAG/少样本说明；后者为 Agent+6G 用例展望，均未证新增长期系统设计。 |
| 2502.13200、2502.13234、2502.13335 | New；视觉/世界模型 | 13200 的 Atari 内在奖励比较不足以把各认知组件收益独立归因，所提传统目标组合不新增一般世界预测机制；13234 与 13335 分别为指定运动编辑/场景 inpainting，关注本任务效果，未进入本日生成基模的机制证据。 |
| 2502.13394、2502.13339 | New；理论与图模型 | 13394 自述教程，归整已知 ODE/gradient flow 理论；13339 对知识图链接预测的特定 message-passing motif 有理论贡献，但没有与项目模型/训练/推理主线的具体桥，不能仅凭 foundation model 命名准入。 |
| 2502.13619、2502.13566、2502.13713、2502.13843 | New；应用 | ontology matching、难民访谈、音乐推荐和跨域推荐，题摘限行业输出，未建立本项目机制差额。 |
| 2502.13753、2502.13897 | New；研究工作评测 | SCALAR 和 DataSciBench 的具体场景分别使用论文引用任务与数据科学任务；未从分数直接归纳通用 Agent 机制，前者也不恢复暂缓的科学应用。 |
| 2502.13406 等 | New，复核留存 | 具名控制反例（复杂人形失败）不因负面效果剔除； Bi-Fact 的双向人标统计、SPIRIT 同任务裁剪条件、WebQA 的召回/UCR 反例，三项经准入争议定点复读后保留。 |
| 2502.13595 | New #223；MMTEB | [2024-03 MMTEB 原仓 PR](https://github.com/embeddings-benchmark/mteb/pull/275) 证更早同项目 artifact 非论文日期；ICLR 早稿与 arXiv 的公开关系未闭，§5 单独收口。 |
| 2502.06807v2、2502.05172v2、2502.07365v2 | Replacement | 比较 exact v1/v2 的标题、机制/对照定位，Competition reasoning、Joint MoE、LongReD 未发现改变关键主张的本窗更新；不因 v2 记新候选。 |
| 2502.11718v2、2502.12784v2、2501.03035v3 | Replacement | 数字表、机制小节与结果范围差分未显示本窗新核心对照；SparkAttention 的正式发表标签不是性能重测，Quantization Meets Reasoning 的 v3 不按重排或图像附件量计。 |
| 2502.12115v2 | Replacement | 02-18 的 [原始 SWE-Lancer 官方发表](https://openai.com/index/swe-lancer/) 与本批相同测量目标；作者另标 07-28 major dataset notice，不能回填到 02-20 的 v2。 |
| 2408.15417、2408.17221、2410.05317 | Replacement | 快照报文只提示 code link / conference accept 等，没发现更改核心机制、评价、正确性。 |
| 2411.18948v2 | Replacement；安全 | 篇章/安全论证表述有改，现有小节证据不足以独立得出新防御契约；不追攻击过程，不移植方法或参数。 |
| 2410.22118v2、2412.09282v2 | Replacement | 对照新表及直接方法，存在实质补证；只审此次变更，不重复计旧稿。 |
