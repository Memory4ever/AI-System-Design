# 2025-08-22 Daily：来源与实际停点

仅 2025-08-21 BJT（UTC `[2025-08-20T16:00:00Z, 2025-08-21T16:00:00Z)`）。新起一日，不从邻日日报反推；旧材料只为具名日期或去重查验。执行 2026-11-23，混元零请求，无 Catchup，无周频或无关按需扫查。

## arXiv 官方公告实取

- `[20250821120000]` 的 [Wayback Availability](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20250821120000) 返回官方 `cs/new` 快照 `20250821120705`。已实际 GET [原响应](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new)，`Memento-Datetime: Thu, 21 Aug 2025 12:07:05 GMT`，页头 `Thursday, 21 August 2025`。文件 `/tmp/asd-20250822.30rl1L/cs.html`，解压后 2,126,102 bytes，SHA-256 `b934ed2ec885ea88237a6686940d3d757320841ce1f0d418d7bac639dc43e22a`。
- 实解析 405/405 New、43/43 Cross、256/256 Replacement，704 个连续位置、704 个不同 arXiv ID；三栏起点 [#1](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new#item1)、[#406](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new#item406)、[#449](https://web.archive.org/web/20250821120705id_/https://arxiv.org/list/cs/new#item449)。这是公告分母，不是候选数。原始抓取时刻、投稿字段与公开归属分别使用。
- [arXiv 公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)按美东通常 20:00 公开，周三晚约为 BJT 周四 08:00。以本窗官方周四公告原件配对固定版本，不能把 abs 的投稿时刻或快照抓取时刻替代宣布；Cross 保留原分类较早披露可能性，不因跨列自动重记首次。
- 首批围绕低精度/推理执行、训练选样/反馈、异步扩散、多工具评估；题名预筛只作路由，回读具名完整题摘和原件，见 [CALIBRATION](CALIBRATION.md)。Cross 只按补主题候选定点；Replacement 只查纠错、撤回或实质变化，不拉成逐项队列。

## 已实际命中的机构原件

- [DeepSeek V3.1 官方公告](https://api-docs.deepseek.com/news/news250821/)和[API 日期轴](https://api-docs.deepseek.com/updates/)锁 08-21。公告实述同一模型 Think/Non-Think、128K、长窗继续预训与 tokenizer/chat template 更新；两 API 端点是模式接口，不计两个独立模型家族；精确制品路径与运行边界另核。
- [Seed-OSS 英文原公告](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)标 08-21。两个英文目录原 API 已实取：`type=1` 页 18 条、total 94、next 20；`type=2` 页 18 条、total 45、next 20。Blog 原对象 ID 2051 的 `ArticleMeta.PublishDate=1755705600000` 对应 BJT 08-21 日期，不代表实际公开秒；原文披露 512K 与可控 thinking budget、分列模型权重，模式和制品身份不混。
- [OpenAI API Changelog](https://developers.openai.com/api/docs/changelog)的 August 2025 段明确列 08-21 Responses connectors，08-20 Conversations 分列。变化是 Responses 的厂商维护 connector 包装，不当 MCP 协议发明；不把 ChatGPT 产品与 API 的不同日期混为同发布。
- [Google Research 八月目录](https://research.google/blog/2025/08/)与[目标日原文](https://research.google/blog/from-massive-models-to-mobile-magic-the-tech-behind-youtube-real-time-generative-ai-effects/)实见 08-21 YouTube 端侧生成技术披露；只取单任务 teacher/student 与 MediaPipe 端侧阶段分工，不取身份或模仿用途。Blog 不是所有论文目录。

## 日期通路与固定 14 源的补充停点

- SRC-ANTHROPIC：[Newsroom 历史正文](https://web.archive.org/web/20250821195003id_/https://www.anthropic.com/news)前部已有 Aug 21 与 Aug 20 卡。在原对象中，教育公告 08-21 20:49Z = 08-22 04:49 BJT；08-21 07:00Z 的机构安全合作公告在窗内，仅按公开合作议题标识，无受测技术控制差额，不展开风险内容；[Claude Code / 合规接口](https://www.anthropic.com/news/claude-code-on-team-and-enterprise)独立对象为 08-20 16:00Z = 08-21 00:00 BJT，卡显示 08-20；这个算术边界不能单独认证首公开，复查见下。公告实读 Admin control and management / Compliance API，仅核窄题材，不采客户速度或审计有效性宣传。该办公室产品面不由 [平台发布日志](https://platform.claude.com/docs/en/release-notes/overview)的 08-19/26 夹点排除；[Research 历史响应](https://web.archive.org/web/20250822030938id_/https://www.anthropic.com/research)可读，但未取到日期连续卡片，不能拿站点设置的 08-21 更新时间当论文发表。
- SRC-OPENAI：[实际研究快照](https://web.archive.org/web/20250818150836id_/https://openai.com/research/)停在可见 08-07 / 08-05，目标日研究未闭；API August 日志给具名正项，不把 API 当研究覆盖。
- SRC-GOOGLE-AI：Research Blog 月页实见 08-20、08-21、08-26；[Research Publications](https://research.google/pubs/)与 [DeepMind Publications](https://deepmind.google/research/publications/)读入，但后来日期的当前页及第二页 08-08/08-01 不能证明目标日论文流完整。仅目标题材日期限定官方网站补检，不送医学等无关页。
- SRC-META-AI：[官方 Research 历史响应](https://web.archive.org/web/20250825021619id_/https://ai.meta.com/research/)已实际取得但无相邻日期卡；当前主页与按目标日限定官方网站检索也未提供历史连续入口，保缺口。
- SRC-QWEN：英文 [Blog](https://qwenlm.github.io/blog/)正文中 Qwen-Image-Edit 08-19 与 Qwen3Guard 09-23 为相邻；老博客虽提示迁移，仍能从实际卡片证明该 Blog 窄范围。
- SRC-DEEPSEEK：[制品 git 原时间](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3.1/commits/main)：Chat 目录 08-21 02:37:52Z 创建，作者发布提交 6599f8e755113ef5dcf38bb8eb70364a591f7376 为 06:29:34Z；两者不当作公网精确可见时刻。08-21 官方 API 日期仍是采用事件；Base 的较早日期独立，不能以制品创建或重复声明搬移。
- SRC-MOONSHOT：[Blog](https://platform.kimi.com/blog)目标日夹在 08-01 日志与 [08-22 提升公告](https://platform.kimi.com/blog/posts/k2-turbo-enhance)；精确窗内不采用后者。无每天遍历作者项目仓库。
- SRC-TENCENT-HUNYUAN：暂停，**0 请求**，无其他入口或替代；不是零发布。
- SRC-ZAI：[Research](https://www.zhipuai.cn/zh/research) HTTP 200（1,276,381 bytes）、[官方发布记录](https://docs.z.ai/release-notes/new-released)可取；未得到目标日期可读历史目录。保可日期限定的原始研究页/发行记录一个恢复条件。
- SRC-BYTEDANCE-SEED：站方 get_article_list_v2 的英文两流实际次序，论文 ID 311 (09-01) → 859 (08-13)；Blog ID 2094 (09-09) → 2051 (08-21) → 2003 (08-14)。[非作者回执](INDEPENDENT_ENTRY_20261123.md#机构事件的差额)按[作者发布 README](https://github.com/ByteDance-Seed/seed-oss)已有三制品/512K/预算同机制，官网日期保留，不因网页日重列。
- SRC-BAIDU-ERNIE：按配置的旧入口跳到现站，[Technical Blog](https://ernie.baidu.com/research/)有历史时间字段；08-14 FastDeploy 与 09-12 PLAS 在页内相邻，已覆盖官网技术文章日期轴。
- SRC-XIAOMI-MIMO：[原入口](https://mimo.xiaomi.com/)实际响应约 58 KB，未得到目标日期的历史卡；按具体日期与机构补检未恢复该条日期轴。保风险很低的可日期定位具名 Paper 或 Blog 原件，不扩大现行功能。
- SRC-MINIMAX：英文/中文 Blog 与 News 的可读卡片最近只见 2026，英文 Blog 给旧档能力查询近点 2026-06-01；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)可读的日期从 2026-11-05 到 09-19，仍不是目标日可回收源。保可日期定位原始技术资料为恢复条件；不由 2026 模板推断历史空窗。
- 未触发周频全扫。DeepSeek 文中引用同家族模型和接口不构成 llama.cpp、DeepEP、DeepGEMM 等独立发布；Responses 包装不是 MCP 协议发布。ISCA 只为 Cross 具名日期/同稿线索，看作者条目而不全扫 proceedings。后批主题计数与修订对照另见 [TAIL_CALIBRATION](TAIL_CALIBRATION.md)。

## 机构补检的实际停点

仅本窗，复用上节已闭子流。检索限定机构官方域、目标日附近和模型/系统主题；检索结果不作日期证据。以下档案是实际 GET/解码的原站响应，区别于可用性接口反馈；本节是作者覆盖记录，待独立验收。

### Claude Code 企业公告：发布时间复查

[历史 Newsroom](https://web.archive.org/web/20250821195003id_/https://www.anthropic.com/news)与[历史文章详情](https://web.archive.org/web/20250821065647id_/https://www.anthropic.com/news/claude-code-on-team-and-enterprise)均实取原站 HTML。再以窗口下界前一秒查询、实取 [08-20 09:49:10Z Newsroom](https://web.archive.org/web/20250820094910id_/https://www.anthropic.com/news)及[08-20 18:20:02Z 更早文章详情](https://web.archive.org/web/20250820182002id_/https://www.anthropic.com/news/claude-code-on-team-and-enterprise)，均 HTTP 200。前者 08-20 17:49:10 BJT 的列表未见目标卡；后者 08-21 02:20:02 BJT 已有文章、Compliance API 正文和同一 CMS 字段。两快照跨本窗下界，且列表未见不能当详情未公开的证明；最早实取可见上界缩短，不能认定首次。

解码 Next.js 页面里的 JSON 字符串，Newsroom 的 post 原字段形态是：

```json
{"publishedOn":"2025-08-20T16:00:00.000Z","slug":{"_type":"slug","current":"claude-code-on-team-and-enterprise"}}
```

同一历史文章详情的对象也含字面字段 `"publishedOn":"2025-08-20T16:00:00.000Z"`，两个渲染层显然可能共享 CMS 值，不是两个独立时钟。历史 Newsroom 同导航对照（均为账面字段，不推这些旁文的首公开）：

| 同导航对象 | 卡片字面 | 原 publishedOn |
| --- | --- | --- |
| Claude Code on Team and Enterprise | Aug 20, 2025 | 2025-08-20T16:00:00.000Z |
| Higher education initiatives | Aug 21, 2025 | 2025-08-21T20:49:00.000Z |
| Usage policy update | Aug 15, 2025 | 2025-08-15T22:52:00.000Z |
| Claude Opus 4.1 | Aug 05, 2025 | 2025-08-05T16:00:00.000Z |

历史值不是机械全部统一 00:00Z 或 16:00Z，但 16:00Z 重复、没有字段定义排除该对象被安排到某个固定时点。且 08-21 19:50:03Z 的 Newsroom 快照已含标 20:49Z 的教育卡片，说明“卡在源页可见”与 CMS 时间不能简单等同。重新实取[现行详情](https://www.anthropic.com/news/claude-code-on-team-and-enterprise)：对象值是 `"publishedOn":"2025-08-20"`；可见标记 `<time dateTime="2025-08-20">`；`article:published_time` 和 JSON-LD `datePublished` 均为 `2025-08-20T00:00:00.000Z`。现行精确午夜是由同一日级值得到的序列化形态，不用来证明实际分钟或跨日。历史 16:00Z 则恰等于本窗下界，亦不能仅凭格式精确认定首公开。

官方站点定点搜索仅确认同一新闻稿；另找到可能的官方账号发布对象 `@claudeai/status/1958230849171952118`，但实访返回 HTTP 403，原对象同事件身份和发布时间未获验证，不从转载或 ID 倒推采用，不绕过。**本窗保题材、日期未闭，不列正面候选**。窄重开证据：能直接核验且确指同一企业发布的官方本窗对象、已发布邮件/新闻通告的带时区原时间，或可核的历史 CMS 时间语义。若站方确认公开在窗外，只留真实归属线索，不移动既有候选。

### 其他历史目录与机构子流

- **OpenAI Research**：[Research Index](https://openai.com/research/index/)的两次可用性查询（以 08-21 和 08-24 UTC 尾端为中心）均只回 [08-18T15:08:36Z 的同一个原页](https://web.archive.org/web/20250818150836id_/https://openai.com/research/index/)。当前目录不提供这个历史日期批次，按 08-20 至 08-23 限定官方站点补检未能恢复夹点。API 的 08-21 条目已证，不重读；只在目标日原索引或带确切日期的具名主线原件出现时重开 Research 行。
- **Anthropic Research 与企业交付**：[08-22](https://web.archive.org/web/20250822030938id_/https://www.anthropic.com/research)和[08-25](https://web.archive.org/web/20250825031629id_/https://www.anthropic.com/research) Research 原页都能打开，但没有本窗按日连续的文章卡。可见文章对象的最近 publish 字段为 08-15T16:52:42.888Z；HTML 里的 08-21 是站点设置更新时间，不当文章日期。企业候选的 [当时公告](https://www.anthropic.com/news/claude-code-on-team-and-enterprise)明确区分管理员部署工具/文件访问和 MCP 配置策略，与 Enterprise 对使用数据、客户内容的审计读取；同节另声称有限删除能力，所以不把整套 API 称为只读。未披露日志时延/覆盖、策略优先级、实际拒绝点、留存影响和租户隔离验证，客户自述无匹配测量，不作为技术效能。当前 [帮助页](https://support.claude.com/en/articles/13015708-access-the-compliance-api)的角色资格只能说明现行口径，不倒填 2025。只保防御性交付的题材判断，不提调用操作，不用审计入口证明运行时强制。主协调者仅过题材，日期仍按上方复查隔离。
- **Google**：[DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/)实际相邻为 09-03 与 08-08，覆盖该精选日期轴；[Gemini API Changelog](https://aistudio.google.com/docs/changelog#08-18-2025)实际相邻 08-18 / 08-26，无 08-21 条目。Google Research [08-20](https://web.archive.org/web/20250820084958id_/https://research.google/pubs/)及 [08-29](https://web.archive.org/web/20250829044059id_/https://research.google/pubs/) Publications 原页各 15 张卡，11 张换入且列表无精确公开日。与主线直接相关的换入线索按原件核：Hotspot-Aware Placement 是[早已公开的 NSDI '25 原论文](https://www.usenix.org/conference/nsdi25/presentation/bazzaz)，Mufu 的[原 arXiv 家族](https://arxiv.org/abs/2409.13949)只有 2024-09 v1、2025-02 v2、2025-11 v3，不从换卡产生 08-21 事件。其他换入卡为领域应用、综述等非本轮筛查主题；不拿这两份首屏外推全部历史论文。目标日技术 Blog 已核，Publication 未闭合单列。
- **Meta**：[08-21 14:39 BJT](https://web.archive.org/web/20250821063950id_/https://ai.meta.com/blog/)及 [08-24 06:52 BJT](https://web.archive.org/web/20250823225254id_/https://ai.meta.com/blog/)站方 Blog 首屏各 12 个唯一原文链接，前后集合一样；最上方 [DINOv3 原文](https://ai.meta.com/blog/dinov3-self-supervised-vision-model/)为 08-14。停在后档同一页，无日期信号不追更旧的 page=2；该对照只覆盖可见 Blog 首屏，不替 FAIR Research 的历史日索引。
- **Z.ai / MiMo / MiniMax / Moonshot**：逐个定点看已知作者仓库发行轨，不搜整个组织。[GLM-4.5](https://github.com/zai-org/GLM-4.5/releases)正常发行响应空；GLM-4.5V 单名 API 返回 404，实读实际官方 [GLM-V News](https://github.com/zai-org/GLM-V)中相邻 08-11 GLM-4.5V 与 10-27 Glyph，GLM-V 的 [Releases](https://github.com/zai-org/GLM-V/releases)同为空。[MiMo](https://github.com/XiaomiMiMo/MiMo/releases)、[MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL/releases)、[MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1/releases)、[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2/releases)的 GitHub Releases API 各 HTTP 200、空数组且无分页。只排除这些具名路径的正式 release 记录，不用空数组否定 README、技术稿、其他制品或未恢复的历史官网。Kimi Blog 已知的两个时间边界及 MiniMax 具名技术原件都不移动日期。暂停的混元不查，不重开已定来源路径。
