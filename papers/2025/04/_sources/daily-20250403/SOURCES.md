# 04-03 Daily：04-02 具名来源

检查时间 2026-12-02T14:12:28+08:00。本页是已读原件和实际停点，未把具名命中当完整机构覆盖。没有访问混元。

| 来源与原件 | 核到什么 | 处置与停点 |
| --- | --- | --- |
| DeepMind [Taking a responsible path to AGI](https://deepmind.google/blog/taking-a-responsible-path-to-agi/) / [同族 arXiv v1](https://arxiv.org/abs/2504.01849v1) | 作者官文标 April 2，明确当天介绍同题技术报告。精确 v1 §5.1/6.8 把能力评估支持的不能为害论证和依赖监督/约束的控制论证分开；部署监测不等训练监督，且未来类型尚缺证据。 | 局部实读的是保证需要的证据和假设，不是发布模型已过闸门，也不当作原 taxonomy 的首公开。该具名安全项仍待独立证据/范围处置。只记录防御与证据边界。 |
| DeepMind [Evaluating potential cybersecurity threats of advanced AI](https://deepmind.google/blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/) | 官文标 April 2，是具名能力评估发布，不能被上一行的通用安全路线替代。 | 核定点的评价范围、测得能力与真实安全保证边界；不重复为通用报告背书，不传操作或复现细节。 |
| Google Research [4 月博客](https://research.google/blog/2025/04/) / [ECLeKTic](https://research.google/blog/eclektic-a-novel-benchmark-for-evaluating-cross-lingual-knowledge-transfer-in-llms/) | 04-02 的作者解读明确称是在原论文公开后更新；[同题 v1 §4](https://arxiv.org/html/2502.21228v1#S4) 已有 12 语闭卷 QA、源语言正确后再算迁移率及字系分层。官文加 Gemini 2.5 Pro 的 52.6% overall、77.0% transfer，不是重新定义测量。 | 不当本窗论文首发。官文 2.0 Pro 基线 41.6%，v1 同名档 41.3%；保各自原口径，不把模型代际结果写成设计或因果变化。不因新增一行模型评测入候选；维基可见性是代理、非训练暴露证明。 |
| Meta [Tavus 视频会话案例](https://ai.meta.com/blog/tavus-real-feeling-ai-videos-llama/) | April 2 商业用例：以 Llama 3.3 消费视觉信号，介绍实时视频对话和产品组件。 | 未见可据以改变模型系统设计的公开训练/时延对照；案例不入选，不据此关闭整个 Meta 当日页。 |
| Anthropic [Reasoning models don't always say what they think](https://www.anthropic.com/research/reasoning-models-dont-say-think) | 原研究页标 Apr 3, 2025，不是 04-02 日标。 | 仅为具名后界线索，不入本窗；尚待核当期 Research 前侧及相邻条目。 |
| Seed [RoR-Bench 作者原卡](https://seed.bytedance.com/en/public_papers/recitation-over-reasoning-how-cutting-edge-language-models-can-fail-on-elementary-school-level-reasoning-problems) | 04-01 日标、同题同作者，链接对应 2504.00509；本窗 arXiv 再公告不增家族。 | 已定点去重，日期归属不移。其他 Seed 的本日卡另核。 |

下一步按日清单收口而不是扫机构历年目录：优先恢复 OpenAI/Anthropic、Seed/Meta 历史窗口边界；Qwen、DeepSeek、Moonshot、Z.ai、ERNIE、MiMo、MiniMax 检查当期公开入口和可见的具名后界。至此不能为未检查行出具零命中或覆盖结论。

## 第二个来源停点

| 来源 | 实际边界或障碍 |
| --- | --- |
| OpenAI | [04-06 Research index 历史响应](https://web.archive.org/web/20250406192336id_/https://openai.com/research/index/) 只有 262 解压 bytes 的 RSC 路由片段，无卡片。后来恢复 [OpenAI 官方 RSS 与三个发布原件](#openai-官方-rss定点恢复)，有界检查不再依赖该快照。 |
| Anthropic | [04-04 Research 历史原页](https://web.archive.org/web/20250404231652id_/https://www.anthropic.com/research) 解压 366,851 bytes。目标邻近 Research 卡的发布字段是 CoT 忠实性 `2025-04-03T14:32:00.000Z` 和上一批 `2025-03-27T21:00:00.000Z`、`2025-03-27T09:16:00.000Z`，转北京仍夹窗。`2025-04-02T19:37:53Z` 是站点 Education 的 `_updatedAt`，不是论文公告；范围限历史 Research 卡。 |
| Seed | [04-27 Research 历史原页](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 解压 160,890 bytes，目标邻接卡依次是 04-03 Multi-SWE-bench、04-01 RoR-Bench，中间无 04-02 卡。范围限该公开目录和两个具名边界，非全仓。 |
| Qwen | [官 Blog p2](https://qwenlm.github.io/blog/page/2/) 末项 Qwen3 04-29 接 [p3](https://qwenlm.github.io/blog/page/3/) 首项 QVQ-Max 03-28，两页邻接夹住本日；不依首页跳转或搜索缺省结论。 |
| DeepSeek | [官方更新日志](https://api-docs.deepseek.com/updates/#date-2025-03-24) 相邻 05-28 DeepSeek-R1 和 03-24 DeepSeek-V3 更新；范围限 API Change Log，非全仓。 |
| Moonshot | [Kimi 官方 Blog](https://platform.kimi.com/blog) 相邻 04-07 价格通知、03-03 Muon 训练报告夹窗。对具名 [Kimi-VL 官仓元数据](https://api.github.com/repos/MoonshotAI/Kimi-VL)，`created_at=2025-04-09T08:34:29Z`，仅说明这一官仓当日尚不存在，不写成模型发布时刻。范围是 Blog 与该具名官仓，不扩扫全部提交。 |
| Meta | [04-02 Blog 历史响应](https://web.archive.org/web/20250402050801id_/https://ai.meta.com/blog/) 192,703 解压 bytes，未恢复可读当日卡片；已由下面的[官方分页](#具名历史入口补检)补齐当前有界检查。具名 Tavus 所列 vLLM/提供商比较不公布延迟端点/负载，不能批准净收益。 |
| Z.ai、ERNIE、MiniMax | [Z.ai Research](https://www.zhipuai.cn/zh/research) 和 [release notes](https://docs.z.ai/release-notes/new-released) 为现行目录，[About](https://www.zhipuai.cn/en/about) 只把 AutoGLM 沉思列到 3 月，非 04-02 日级夹窗；[ERNIE 中文博客](https://ernie.baidu.com/blog/zh/) 落当前 5.5 首页；[MiniMax Research](https://www.minimax.io/blog) 为现行目录，[04-17 黑客松总结](https://www.minimax.io/news/minimax-x-nyu-tisch-ai-hackathon) 不是目标日机制。按具名早期发布/可读快照继续，当前不足以关历史源。 |
| MiMo | [首代官仓 GitHub 元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 的 `created_at=2025-04-26T09:31:17Z`，[公司 Q1 回顾](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 称首个开源推理模型在 4 月推出。仅关闭首代官仓的具名当日查询，不以仓创建批准实际模型发布时间，不泛化到其它前置活动。 |

## OpenAI 官方 RSS：定点恢复

2026-12-02 14:23 +08:00，按用户指明复用完整 [OpenAI News RSS](https://openai.com/news/rss.xml) 下载件 `/private/tmp/aisd-openai-0311.rss`（872,506 bytes，SHA-256 `7398c2d3c63c6877f55db41e4107f931117da93fbb01d3866241b4ecc5b0da23`，XML self link 为同一官方入口）。按 `channel/item/pubDate` 解析 RFC 2822，转换 UTC+8 后只保留 04-02；遍历该份 RSS 的 item 节点即停止，不扫其它日。三条命中均实际打开原文。

| 同窗原件 | RSS 原值 → 北京 | 技术判断 |
| --- | --- | --- |
| [PaperBench](https://openai.com/index/paperbench/) | `Wed, 02 Apr 2025 10:15:00 GMT` → 04-02 18:15 | 技术官发，原页标 Publication / Release。题名、作者团队、20 篇与 8,316 叶、JudgeEval 和主结果与 arXiv v1 同族。保独立准入与日内判据，不借链接把 arXiv 正文说成已于 18:15 公告。 |
| [Nonprofit commission](https://openai.com/index/nonprofit-commission-guidance/) | `Wed, 02 Apr 2025 12:00:00 GMT` → 04-02 20:00 | 公司治理咨询委员会，介绍征求反馈和提交建议，不是模型或平台新机制。 |
| [UK copyright consultation response](https://openai.com/global-affairs/response-to-uk-copyright-consultation/) | `Wed, 02 Apr 2025 07:00:00 GMT` → 04-02 15:00 | 企业政策建议和咨询提交，不是已施行运行规则，也没有可用作该日报候选的实施证据。 |

[arXiv:2504.01848v1](https://arxiv.org/abs/2504.01848v1) 原提交字段为 04-02 15:55:24 UTC，晚于官宣，且不在本日 CS 原榜。[官方历史公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 给出 v1 最早公告界 04-03 00:00 UTC（周三 20:00 EDT）；[DataCite 同题 DOI 记录](https://api.datacite.org/dois/10.48550/arXiv.2504.01848) 为 `arxiv.content`、`findable`，`registered=2025-04-03T02:09:54.000Z`，是上界而非实际公告刻度，不用早 1 秒的 `created`。整个区间折为北京时间 04-03 08:00 至 10:09:54，故论文的 arXiv 公告在窗外；本日唯一入表事件是 OpenAI 官方发布，精确 arXiv v1 用作同族方法与结果佐证。没有验证 18:15 的原始链接响应或全文字节身份。

## 具名历史入口补检

| 来源 | 原件、实际结束位置及限制 |
| --- | --- |
| Meta | [官方 Blog p5](https://ai.meta.com/blog/?page=5) 实读 Blog Posts 区到 02-12 卡及 Prev/Next；此页并非严格日期顺序，按全部当页卡片日期筛。03-26 Cornerstone、04-02 [Tavus](https://ai.meta.com/blog/tavus-real-feeling-ai-videos-llama/)、04-05 Llama 4 形成已读邻域，04-17 FAIR 在窗外。04-02 命中 Tavus 是应用案例，不以所报加速幅度收录；FAIR 的 MTA 是本日 arXiv 已收同实体，不二计。范围限所读分页/具名原件，不代全站。 |
| Baidu ERNIE | [百度署名稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html) 标 03-16，ERNIE 4.5/X1 和免费访问已在该稿说明；04-01 是原计划，不能从中推出本窗新机制。 [百度千帆官文](https://qianfan.cloud.baidu.com/qianfandev/topic/685928) 标 04-30，正文将 Turbo 服务更新定在 04-25，均在窗外。现行中文入口回 5.5 首页，历史 Research 目录未恢复；不拿具名查证作目录无遗漏。 |
| MiniMax | [T2V/I2V-01-Director 官文](https://www.minimax.io/news/01-director) 标 03-03；[04-17 官文](https://www.minimax.io/news/minimax-x-nyu-tisch-ai-hackathon) 是 04-12/13 活动回顾，不是 04-02 发布。目标历史 Research 列表未得到，仅此两条排除。 |
| Z.ai | 现行 [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 和官网 About 只有当前目录/月份级里程碑；目标日仍待可读历史页或同日原始公告，不以整月字段关闭。 |

## 历史存档的补检结果

仅定点读公开历史响应及具名原件；表中捕获日期是存档时钟，不是发布时刻。

| 来源 | 实际覆盖、缺口与重开条件 |
| --- | --- |
| Google AI | [Google Research 4 月列表](https://research.google/blog/2025/04/)的 ECLeKTic 增量仅是同协议新模型对照。DeepMind 04-02 两条安全原件已分别定点审阅，见 [ROUND3](ROUND3.md#具名来源处置)：AGI 技术路线论证所需条件、非已部署证据；网络安全官文与作者旧稿同族，非 04-02 新评估机制。限该月列表与这两条原件，待非作者复核处置。 |
| MiniMax | [05-14 News 历史页](https://web.archive.org/web/20250514214446id_/https://www.minimax.io/news)读到发布卡 MiniMax-01、Director、Speech-02、Image-01、Music-01、MCP；这六张不是完整研究归档。[04-03 15:19:33 UTC Speech-02 历史响应](https://web.archive.org/web/20250403151933id_/https://www.minimax.io/news/speech-02-series)本体是通用详情路由壳，仅留 `Speech-02-hd` 链接和 `Speech-02-series` 名称，不能还原 04-02 完整正文。[现行同址产品页](https://www.minimax.io/news/speech-02-series)标 04-02，给 HD/Turbo 分档及产品功能，未披露可核模型机制和可比实测；未准入。5 月同品牌[技术官文](https://www.minimax.io/news/minimax-speech-02)及[报告 v1](https://arxiv.org/abs/2505.07916v1)另属后续事件。已检查范围只到这段 News 和具名原件，其余历史入口不作无遗漏判断。 |
| Z.ai | 从 04-03 附近请求官方 `/zh/research` 的公开历史记录，重定向至 [2026-06-28 快照](https://web.archive.org/web/20260628180638id_/https://www.zhipuai.cn/zh/research)，不是目标期列表；现行发布说明和 3 月级的 AutoGLM 里程碑也不能当作日级证据。受阻；有同窗官发原件或可读的当期目录邻接时由本日报协调者重开。 |
| 百度 ERNIE | 中文 Blog 历史近邻实际落在 [2025-06-30 快照](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)，读到 ERNIE 4.5 开源首卡，未夹住 04-02；已有具名 ERNIE 4.5/X1 和千帆更新的定点边界不填补这个缺口。受阻；有能夹窗的技术博客原页或同窗作者原件时由本日报协调者重开。 |

Z.ai、百度及用户暂停的混元不用于正面证据、Books 或无遗漏断言。混元只由用户恢复授权，不因补检而重开。
