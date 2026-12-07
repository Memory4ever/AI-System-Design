# Daily Research — 2024-12-15

**规范：** V3
**窗口：** 2024-12-14 ～ 2024-12-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:02:54+08:00

## 1. 结论

入选并完成标准审阅 1 个家族：ChatGPT Projects 允许同一项目内的多个会话共用用户上传的文件和设定的指令，不必为每个会话重复配置。能确认的是初版产品的输入作用域，不是项目历史自动检索、长期记忆或隔离保证。没有需要写入 Books 的机制差额。

arXiv 当窗无常规公告。NeurIPS 的 Test of Time 回顾落在本窗，但获奖稿是 2014 年原作，不能按现场展示重算首次发表；抽查的周六 workshop 开始时已是北京时间 12-15。[原始发现与筛选记录](../_sources/daily-20241215/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)在 12-13 到 12-17 间无窗内研究条目；补查 [12 Days Day 7](https://openai.com/12-days/?day=7)、[直播原页](https://www.youtube.com/watch?v=FcB97h3vrzk)和[当时发布说明](https://help.openai.com/zh-hant-hk/articles/6825453-chatgpt-release-notes)的 December 13, 2024 段，归并 1 个当窗产品事件。 | 已检查 | 原始发布不披露具体 context assembly；不用现行 Projects FAQ 回填。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[同期 News 窗前回放](https://web.archive.org/web/20241213143850/https://www.anthropic.com/news)及日期切片；Elections 发布字段 `12-12 20:06Z` 在窗前，具名原刊 [Clio](https://www.anthropic.com/research/clio)（12-12）与 [Alignment faking](https://www.anthropic.com/research/alignment-faking)（12-18）均窗外。 | 已检查 | 后侧 News 回放未恢复可读目录；不宣称还原 News 全集。 |
| SRC-GOOGLE-AI | [DeepMind 同期回放](https://web.archive.org/web/20241214013243id_/https://deepmind.google/discover/blog/)看到 12-11 Gemini 2.0；[第 8 页](https://deepmind.google/blog/page/8/)夹到 [12-16 Veo 2/Imagen 3](https://deepmind.google/blog/state-of-the-art-video-and-image-generation-with-veo-2-and-imagen-3/)；[Google Research 2024 年博客](https://research.google/blog/2024/?page=1)从 12-19 到 12-12。 | 已检查 | 仅限官方目录内日期段和相关模型、训练、推理与多模态切片。 |
| SRC-META-AI | [Meta 论文目录第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10)由 12-17 至 12-12，接读[第 11 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=11)的 12-12/11 卡；LCM、Video Seal 的 [FAIR artifact 公告](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)站内日期为 12-12，早于本窗。未找到本窗独立的新版本或 artifact 事件。 | 已检查 | 目录刊日不证明原稿首公开；不覆盖早于本窗、尚未复原日期的原件。 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)在 11-28 QwQ Preview 和 12-25 QVQ 间无条目（原字段 +0800）。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)及 [API 发布日志](https://api-docs.deepseek.com/updates/)在 12-10 V2.5-1210 到 12-26 V3 间未见当窗相关项。 | 已检查 | 仅限公开发布和研究切片。 |
| SRC-MOONSHOT | [Kimi 平台日历](https://platform.kimi.com/blog/posts/changelog)跨 12-02 → 2025-01-13；[MoonshotAI 公开组织](https://github.com/MoonshotAI)按 12-13～15 建仓日期补检未见结果。 | 已检查 | 建仓查询不是全部提交、tag 或发布史。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停整源与不可分材料；未查原件或替代入口。 | 受阻 | 只按用户明确恢复授权重开。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补[技术新闻](https://www.zhipuai.cn/en/news?tab=2)、[发布日志](https://docs.z.ai/release-notes/new-released)、原 `THUDM` 与 `zai-org` 建仓切片及回放索引。 | 受阻 | 当时的研究目录未恢复；新闻切片与较晚的 CogAgent 不能代替历史 Research。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)第 1 批跨 12-19 到 12-08（按北京时间）；[博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)至偏移 20 的 `has_more=false`，未见本窗相关项。 | 已检查 | 官方挂载日期不是论文首发日期；未把年度总数当本窗命中。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE)及[千帆发布日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 **2024 年 12 月**段：12-19 与 12-13 SDK 项夹住本窗。 | 已检查 | 不将其他年份同月同日或 SDK 封装当作当窗模型机制。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)及[小米 2025 Q1 报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)把 MiMo 首个开放推理模型定位在 2025 年 4 月。 | 不适用 | 不反推 2024 年其他小米研究为 MiMo 发布。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[机构仓](https://github.com/MiniMax-AI)的历史切片、回放索引及[较早的 Video-01 原刊](https://www.minimax.io/news/video-01)。 | 受阻 | 未恢复覆盖当窗的历史研究目录；当前博客和具名旧刊不足以计零。 |
| SRC-ARXIV | [同期公告日程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[存档榜单 12-13](https://web.archive.org/web/20241215000005id_/https://arxiv.org/list/cs/new)和[12-16](https://web.archive.org/web/20241217000253id_/https://arxiv.org/list/cs/new)互证；北京时间周六无常规公告。 | 已检查 | 只判断 arXiv 公告，不以提交或归档抓取时刻重归属，也不推及作者站。 |
| SRC-OPENREVIEW | NeurIPS 2024 实际会议触发定点核查：[官方日程](https://neurips.cc/virtual/2024/calendar)的温哥华周五正会和 [Test of Time](https://neurips.cc/virtual/2024/test-of-time/105032)；相关 workshop 依事件时间核边界，定点核对先前已列的 workshop 稿。不按展示日期把论文重新归属。 | 已检查 | 只处理实际相关会议切片，不枚举全部投稿；用户暂停单项保持隔离。 |

其他按需来源没有具名新批次或重要协议、实现变化触发。未扫描每周清单。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Projects — 12 Days of OpenAI: Day 7](https://www.youtube.com/watch?v=FcB97h3vrzk) | 2024-12-14 | 从单会话输入与账户级指令之间增加项目级输入作用域：同一项目内的不同会话可共用显式文件与项目指令，任务级资料不必随每条线程重复配置；2 + 2 + 1 = 5 | 标准完成 | 仅报告：初版产品输入作用域，不改变 Context 机制或证据边界。 |

## 4. 证据与知识整合

### [Projects — 12 Days of OpenAI: Day 7](https://www.youtube.com/watch?v=FcB97h3vrzk)

**版本与归属。** 官方直播页元数据 `startTimestamp=2024-12-13T17:50:26+00:00`，归档视频 `publishDate=2024-12-13T11:05:52-08:00`，两字段都落在北京时间 12-14。前者是直播开始，后者是页面的视频发表字段，都不等于逐账号开通时间。[官方节目](https://openai.com/12-days/?day=7)和[历史发布说明](https://help.openai.com/zh-hant-hk/articles/6825453-chatgpt-release-notes)的 December 13, 2024 → Projects in ChatGPT 段均指这一事件。

**什么变了。** [2023 年的 Custom Instructions](https://openai.com/index/custom-instructions-for-chatgpt/)把用户设定带到之后的会话。Day 7 新增的不是对话列表分组本身，而是显式输入的归属：文件与指令在项目上设置，该项目的各个对话可使用同一组项目资料，即使各会话承担不同子任务。发布说明描述当时 Projects 使用 GPT-4o，面向 Plus、Team、Pro。工程含义是把共享来源与单线程历史分开：例如一个会话解释需求，另一个写测试，两者都可以使用已上传的项目规格，不能因此假定写测试的会话已经看见第一条会话的全部历史。

**证据边界与 Books。** 这是厂商对初版输入可用性的声明和演示，没有对照或独立质量指标，也未披露每次调用实际放入哪些片段、文件选择算法、历史检索、冲突优先级或跨项目隔离测试（Not Disclosed）。因此不推出每次请求完整读入文件、隐式记忆、访问控制保证、质量/延迟/成本收益，亦不把后续 Projects memory 能力记回初版。`AGENT-CONTEXT` [Ch75「Context 是一次调用的可见状态」](../../../../books/part-07-agent/75-context.md#context-是一次调用的可见状态)已把持久来源与单次调用选出的工作集分开；[Context Assembly Pipeline](../../../../books/part-07-agent/75-context.md#context-assembly-pipeline)也区分来源选择和本次视图构造。新增是这个产品将显式文件与指令绑定到哪个对象的版本事实，不新增长期知识，不改 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **[智谱旧研究目录](https://www.zhipuai.cn/zh/research)与 [MiniMax 旧研究目录](https://www.minimax.io/blog)。** 当时的原始目录或能证明本窗发布范围的历史回放未恢复；现行目录、近窗具名稿及仓库切片不能证明当窗无命中。取得覆盖北京时间 2024-12-14 的官方日期目录/可读回放，或有能确定该北京时间日期的具名原始发布时，按[来源记录](../_sources/daily-20241215/DISCOVERY.md#机构切片与停止位置)定点重开对应源或材料。
- **用户暂停范围。** 腾讯混元整源及不可分材料和指定 OpenReview 单项均未检查；只在用户明确恢复后定点重开，不从替代入口取证。AI for Science 领域任务继续按 ROADMAP 暂缓。

## 6. 复核

复核者：主协调（非本日报作者）。

结论：通过

独立核官方历史 Projects 发布记录和原视频的直播／公开字段：均属本窗；项目文件与指令的作用域不授权推断对话历史或隔离机制。对照 Ch75 的来源和调用视图分责，不新增长期命题。核两侧 arXiv 榜题头与当年 EST 公告日程；分层抽查 Day 7 治理／产品边界、Test of Time 与 ENLSP/开放式 Agent 的具名去重、机构相邻目录和可用 Anthropic 原始回放。没有重读宽榜或其它 workshop 投稿；§5 缺口不计为成功覆盖。V3、相对引用与空白检查通过。
