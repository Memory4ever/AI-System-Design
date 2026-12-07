# Daily Research — 2024-05-27

**规范：** V3
**窗口：** 2024-05-26 ～ 2024-05-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:53:51+08:00

## 1. 结论

本窗前后的四份 arXiv 原榜都显示 Friday 24 May，1,671 个 ID 和顺序一致。Monday 27 May 的原榜属于后窗。本窗 DataCite 注册查询为空，UTC 两日的 arXiv OAI 日期片亦无记录。

已查的机构与工程入口中，无日期与技术增量均满足本窗的候选。0 项进入审阅，无 Books 改动。历史目录与具名时钟的限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[05-27T04:26Z 近邻原页](https://web.archive.org/web/20240527042643id_/https://openai.com/news/)、[API](https://developers.openai.com/api/docs/changelog)与[Python 包](https://pypi.org/pypi/openai/json)核 05-23～28。 | 受阻 | 新闻近邻和分发时间未给出本窗工件；缺 05-26 Research 日级原目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[05-27 News 近邻](https://web.archive.org/web/20240527170036id_/https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)与[SDK](https://pypi.org/pypi/anthropic/json)。 | 受阻 | Golden Gate 原发布时间 05-23T18:45Z，Python 当窗无新分发；当日历史 Research 目录缺。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)、[技术博客 p9](https://deepmind.google/blog/page/9/)～p11、[Google 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | Gemini 05-23 及 Vertex 05-24、05-28 变更在窗外。缺本日研究日目录。未请求停止的身份。 |
| SRC-META-AI | [05-24 Blog](https://web.archive.org/web/20240524062635id_/https://ai.meta.com/blog/)、[05-27 Blog](https://web.archive.org/web/20240527150326id_/https://ai.meta.com/blog/)、[FAIR](https://ai.meta.com/research/)、[Engineering 05 月](https://engineering.fb.com/2024/05/)与 Llama3/Cookbook 主线 05-25～27。 | 受阻 | 两份目录最晚可见 05-22，主线和恢复后的 API 日期切片未见本日事件。FAIR 日档缺。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/)～p8、[主线 05-25～27](https://github.com/QwenLM/Qwen/commits/main/?since=2024-05-25&until=2024-05-27)、旧 Qwen1.5 主线。 | 已检查 | [#1265](https://github.com/QwenLM/Qwen/pull/1265) 最早可确证公开落后窗。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、[V2 主线](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-05-25&until=2024-05-27)、旧 LLM 主线和 [HF Base](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)/[Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Chat/commits/main)。 | 已检查 | 具名 PDF 对象早于本窗，无本窗公开证据；HF Base dtype 对象属于后窗。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog) 的 04-30～05-29 可见时段及[官方组织](https://github.com/MoonshotAI)。 | 受阻 | 可见 API/博客记录无本窗条目，缺当日研究原目录。 |
| SRC-TENCENT-HUNYUAN | 用户整源与同身份停止。 | 受阻 | 仅在用户恢复明确范围或提供获准原件后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、新闻 p4、[发布记录](https://docs.z.ai/release-notes/new-released)、ChatGLM3/GLM-4/CogVideo/旧 CogVLM 与 [CogVLM2](https://github.com/zai-org/CogVLM2/commits/main/?since=2024-05-25&until=2024-05-27) 主线。 | 受阻 | #49 量化合入属于后窗，当窗 API 切片已复查，缺公司日档。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[博客](https://seed.bytedance.com/en/research) 以 2024 年、type 1/2 限量分页。 | 受阻 | 实际 47/52、2/31，目标日两侧可见 05-23、05-28，空页不代表其余条目不存在。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[历史服务日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年5月)、[主仓](https://github.com/PaddlePaddle/ERNIE)与[Python](https://pypi.org/pypi/qianfan/json)/[JS](https://registry.npmjs.org/@baiducloud/qianfan) 包。 | 受阻 | 服务表、包的可证时间和主线无本日事件，缺研究日级原目录。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)与[首代 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 登记的 MiMo 研究源在 2025 年出现。 |
| SRC-MINIMAX | [技术博客英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)及双语 News p8～10。 | 受阻 | News 分页回站点壳，当前真实技术目录不覆盖本日。 |
| SRC-ARXIV | [当窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240525160000&to=20240526155959&output=json)、[窗前原文](https://web.archive.org/web/20240524235548id_/https://arxiv.org/list/cs/new)、[窗后原文](https://web.archive.org/web/20240526224915id_/https://arxiv.org/list/cs/new)与独立日期查询。 | 已检查 | 窗内索引空，四实际回放仍为同一 Friday 公告，无目标日新批可筛。 |

[来源证据和停止位置](../_sources/daily-20240527/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗无合格候选。旧论文、后窗工件及没有当窗公开证据的 PDF 均不计入。

## 4. 证据与知识整合

无本窗新增技术主张需要审阅。Friday 旧榜只用于验证日期，Monday 榜及后窗具名工程事件已定点交接。Books 无改动。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。取得对应材料后只重开具体项。

- OpenAI、Anthropic、Google Research、FAIR、Kimi、Z.ai、百度文心及 MiniMax 的同期研究目录不完整。需可追到 05-26 的官方目录或可绑定的技术原件，按 §2 对应行复查。Seed 若补得 5 篇论文及 29 条博客的目录差额，先判断当日归属。
- GitHub 补充查询已在正常额度恢复后完成。已有 DeepSeek PDF 对象仍缺窗内公开信号。取得绑定该对象的窗内公开事件时，只重开其技术正文版本差额。
- 腾讯混元整源和同身份继续停止。本次无请求，按用户明确恢复范围或提供获准材料定点重开。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

独立复算五份 arXiv 原榜的分页、唯一身份和顺序，前四份为旧 Friday 榜，第五份为后窗 Monday 榜。复查两组 DataCite 总量与两天 OAI 原响应、机构公开档边界、Qwen #1265、DeepSeek 的 PDF/HF 和 CogVLM2 #49 的日期角色。正常额度恢复后，Llama3、Cookbook、DeepSeek-V2、CogVLM2 四查询均 HTTP 200，窗内提交列表均为空。0 候选，无 Books 改动；未取得的历史档仍按 §5 保留。V3、本地链接、两侧 Git 空白检查通过。
