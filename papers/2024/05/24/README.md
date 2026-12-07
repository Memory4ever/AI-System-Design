# Daily Research — 2024-05-24

**规范：** V3
**窗口：** 2024-05-23 ～ 2024-05-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:24:27+08:00

## 1. 结论

- arXiv 按编辑部事先公告停掉纽约时间 05-22 晚的一批。本窗首尾原榜都保留前一日的 Wednesday 22 May，604 个 ID 未变。补出的 Friday 24 May 公告属于次窗。没有把前日材料算成当日论文。
- 千帆 JS 重排客户端先在 05-21 的公共 PR 出现，本窗首次进入可下载的 npm alpha 工件。Python 官方同日文档新增列出创建精调任务的 `samplingRate`，首个确认含该路径的轮子则跨到次日。两条各按实际通道记证据，不从包装、注释或接口字段推出在线行为。
- 本窗保留 2 个家族，1 项深入、1 项标准，JS 包为重要版本事件不重复评分，两个均仅报告。当前等已经独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API](https://developers.openai.com/api/docs/changelog)和 [SDK](https://pypi.org/pypi/openai/json)，22–24 日近邻；[v1.30.2 exact patch](https://github.com/openai/openai-python/compare/v1.30.1...v1.30.2.patch) 与 [状态记录](https://status.openai.com/incidents/01JMYB51KQVDVWS4HVVSN6MK99)。 | 受阻 | v1.30.2 本窗首轮子，实际只改 CI 与版本。事故后发状态包含本窗部分时段，但没有机制根因。旧 Research 全表不完整。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[平台历史](https://platform.claude.com/docs/en/release-notes/overview)、[SDK](https://pypi.org/pypi/anthropic/json)；定点 [Golden Gate 同期回放](https://web.archive.org/web/20240523205313id_/https://www.anthropic.com/news/golden-gate-claude) 已读。 | 受阻 | Golden Gate 原始 publishedOn=05-23T18:45:35.460Z 为下一北京时间自然日。现归档不能封住本窗所有旧研究条目。 |
| SRC-GOOGLE-AI | [DeepMind p4–5](https://deepmind.google/research/publications/page/4/)、[博客 p9–11](https://deepmind.google/blog/page/9/)、[Google 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)及 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | [Android for Work](https://blog.google/products-and-platforms/products/android-enterprise/google-ai-on-android-at-work/) JSON-LD 是 05-23T16:00Z，落次窗。门户历史日级范围不足，不以整理页补停源。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[博客 p13–14](https://ai.meta.com/blog/?page=13)、[工程月](https://engineering.fb.com/2024/05/)及 Llama3 限日代码切片，定点 [Composable data management](https://engineering.fb.com/2024/05/22/data-infrastructure/composable-data-management-at-meta/)。 | 受阻 | 当窗文章重复早期 Manifesto、Velox/Arrow 对齐与已公开 Nimble 的主体；本窗研究目录不全。 |
| SRC-QWEN | [博客 7–8 页](https://qwenlm.github.io/page/7/)和 [主线限日](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-22&until=2024-05-24)。 | 已检查 | 相邻 05-22 二维码对象和 06-06 博客不算本日，读取范围仅旧月邻接。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)、V2 和 LLM 分支限日及正式 HF 工件。 | 已检查 | V2 最近相邻 05-24 23:29+08 对象留后窗核实；本窗不将已有 Lite 发布重新计。 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)、[GitHub](https://github.com/MoonshotAI) 定 04-30→05-29。 | 受阻 | 尚无可核 05-23 历史研究页或细粒度 API 文档，不能由日志空隙断言无技术发布。 |
| SRC-TENCENT-HUNYUAN | 用户已停止整源和识别同身份。 | 受阻 | 只在用户明确恢复范围或提供允许原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[新闻 p4](https://www.zhipuai.cn/zh/news?page=4)、[发布记录](https://docs.z.ai/release-notes/new-released)、旧 GLM/Cog 分支及 CogVLM2 卡片近邻。 | 受阻 | CogVLM2 首发及 05-24 int4 是相邻角色，已登记日的机构研究原目录不足。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)、[研究/博客](https://seed.bytedance.com/en/research) 2024 官方 API 从首至实际尾页。 | 受阻 | 论文 19/18/10 共 47/52；博客 2/0 共 2/31。可见页不代未返回项目。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024 年 5 月条](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、旧 ERNIE 主线及[官方千帆仓](https://github.com/baidubce/bce-qianfan-sdk)，实际 #539/#532/#541/#528、npm 和 Python 工件。 | 受阻 | 两项技术证据可单独采用。官方登记日研究正文仍不完备，产品文档不能替代运行验证。 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/)与[早期精确 v1](https://arxiv.org/abs/2505.07608v1)定项目出现年份。 | 不适用 | 当前源登记的 MiMo 项目在 2025 才存在。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[GitHub](https://github.com/MiniMax-AI)和双语 News p8/9/10。 | 受阻 | 可见历史目录截止在 2024 年末和以后，同日旧材料待可核。 |
| SRC-ARXIV | [原厂调整公告](https://blog.arxiv.org/2024/05/15/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays-and-staff-development/)；[窗首 22T16:30Z](https://web.archive.org/web/20240522163021id_/https://arxiv.org/list/cs/new)、[23T03:07Z](https://web.archive.org/web/20240523030741id_/https://arxiv.org/list/cs/new)、[窗尾 23T15:51Z](https://web.archive.org/web/20240523155104id_/https://arxiv.org/list/cs/new) 和[次日新榜](https://web.archive.org/web/20240524035958id_/https://arxiv.org/list/cs/new)；DataCite 0、OAI 1。 | 已检查 | 四份本窗档头均为 Wed 22 May，308 New、50 Cross、246 Replacement，604 ID 原次序不变。OAI 仅一篇汽车感知记录活动，不构成新日报批。 |

[时钟与精确版本证据](../_sources/daily-20240524/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [千帆 JS SDK 的 Reranker alpha 工件](https://registry.npmjs.org/@baiducloud%2Fqianfan/0.0.11-alpha.1) | 2024-05-23 | 既有 PR 代码进入真实 npm bundle，与旧包对照确认新增公开 symbol、请求字段和默认静态入口。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [千帆 Python 精调任务采样率字段说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月) | 2024-05-23 | 文档给创建任务的 `samplingRate` 字段，将当日契约、已支持的旧功能与后到工件拆开。 1+2+1=4 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [千帆 JS SDK 的 Reranker alpha 工件](https://registry.npmjs.org/@baiducloud%2Fqianfan/0.0.11-alpha.1)

[项目 PR #539](https://github.com/baidubce/bce-qianfan-sdk/pull/539) 于 05-21T03:06:14Z 公布实现，早于本窗。本窗是 05-23T09:15:38Z 入主线，以及 05-23T09:38:01.276Z 对应 `@baiducloud/qianfan@0.0.11-alpha.1` npm 工件。取实际 [alpha.0](https://registry.npmjs.org/@baiducloud/qianfan/-/qianfan-0.0.11-alpha.0.tgz)→[alpha.1](https://registry.npmjs.org/@baiducloud/qianfan/-/qianfan-0.0.11-alpha.1.tgz) tarballs 验 registry 摘要。公开入口 `dist/bundle.js` 确有 Reranker，旧版没有；源码 `src/index.ts` 也有显式导出。请求需有 query 和 documents，返回类型声明有 relevance_score 与原输入 index，`DYNAMIC_INVALID` 将 reranker 排除在动态刷新外。原测试只断言有响应，未验证真实后端排序、跨语种能力、稳定版行为或 API 可用范围。仓内第二补丁只增 README 和版本名，不能仅凭该文本判断包内功能。Ch76 既有检索与重排阶段约束；当前变化只在客户端工件交付，保报告。

### [千帆 Python 精调任务采样率字段说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)

读取 2024 条下 5月23日的 Python SDK 文档，采用创建精调任务新增 `samplingRate` 的字段含义与入口。实际相邻 [0.3.12](https://pypi.org/pypi/qianfan/0.3.12/json)→[0.3.13](https://pypi.org/pypi/qianfan/0.3.13/json) 轮子比较，旧轮子已有 Prompt 类型、`etl_task_name` 和 Chat 的 128K 模型身份。Completions 文件在两轮字节相同，不能仅据日期条推断本日发布了该客户端实现。次日首轮子 `0.3.13` 增 `qianfan/trainer/actions.py` 中从配置 `sampling_rate` 到任务 `samplingRate` 的条件序列化，明确证据属于后到发行。本日保公开文档接口，不推服务端采样策略、有效范围或训练收益。长期训练数据采样既有 owner，局部 SDK 文档不改变其机制，留报告。

## 5. 缺口与下一步

以下是本窗终态保留项，不支持正面证据、Books 或无遗漏断言。补到对应原始证据或获明确恢复授权才定点重开。

- OpenAI、Anthropic、Google Research、FAIR、Kimi、Z.ai、百度、MiniMax 的旧深度目录不全。按 §2 对应机构补同期可读技术原图、可证日目录或具名工件，不能从邻日及平台当前日期倒推。
- Seed 论文和博客页返回少于 API 标称值。需要缺页的完整官方响应或具名作品同期记录，只打开受影响入口。
- 混元整源及识别身份维持停止。当前没有对该源的访问记录。
- 次窗的具名手交是 Golden Gate 的公开演示、千帆 Python 0.3.13 工件、npm alpha.2 及 arXiv Fri 24 May 新榜。它们按自己的日期执行，与本窗完成状态分开。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

核对 14 个每日源、窗内各原榜的同一旧批次、官方公告日期与次日真实 Friday。核实千帆两项实际证据，重读 npm 同名相邻构件的导出和路由、Python 同期文档与后到 wheel 的字段角色。检查 Meta、Golden Gate、Android、OpenAI CI 版本的代表性关闭原因或其它窗归属。Books 无改动。V3、两份 Markdown 的相对链接及 Git 空白检查通过。
