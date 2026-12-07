# Daily Research — 2024-10-20

**规范：** V3
**窗口：** 2024-10-19 ～ 2024-10-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:13:34+08:00

## 1. 结论

- 本窗未发现符合准入的新增材料。arXiv 周末无例行公告。回放实际保留前一批 Friday New 571、Cross 67、Replacement 321，补检另见 60 个窗内提交和零更新，均未转成当日公开候选。
- MovieGenBench 的 527 个成对音频提示对象在北京时间 10-18 已有公开主线证据。10-19 公开的 PR 只改文档拼写，视频标签是次日新增发布。Janus 本窗有可见示例和拼写更正，CogVideo 两个具名变更只改 README。Books 无实际改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)，定点 [Python 1.52.0](https://pypi.org/pypi/openai/1.52.0/json)及 [Whisper releases](https://api.github.com/repos/openai/whisper/releases?per_page=20)。 | 受阻 | 所见近期索引与具名版本已核；两个明确日期在前期。未恢复 10-19 研究日档。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 历史](https://docs.anthropic.com/en/release-notes/api) 10-08→10-22 和 [Python 0.36.2](https://pypi.org/pypi/anthropic/0.36.2/json)。 | 受阻 | 0.36.2 wheel 北京 10-18。可见发布历史间无具名差额，完整研究日档未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 和 [博客 p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)，[Vertex 历史](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)10-18→22，[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)10-03→31。 | 受阻 | Llama 3.1 405B 托管 GA 按 10-18 原公告归前一窗。机构可见目录只支持所列范围。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR 博客 p10](https://ai.meta.com/blog/?page=10) 10-18→22、[Engineering](https://engineering.fb.com/2024/10/)，定点 FAIR 汇总和 [MovieGenBench #4](https://github.com/facebookresearch/MovieGenBench/pull/4) 及仓公共事件。 | 受阻 | 音频原树实际公开在 10-18，10-19 为 README。缺完整机构日档，具名 HF 历史 401 已停。 |
| SRC-QWEN | [作者 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 可见 09-19→11-12。 | 受阻 | 所列官方博文夹界暂无本窗具名增量，旧工件日档缺。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/)09-05→12-10，[Janus 主线](https://github.com/deepseek-ai/Janus/commits/main/) 和三张具名 PR。 | 受阻 | 本窗 notebook/CLI 范例和拼写更正均无机制差额。历史研究日档缺，未泛化至全部项目。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[更新日志](https://platform.kimi.com/blog/posts/changelog)09-30→11-04、[官方仓库索引](https://github.com/MoonshotAI)。 | 已检查 | 平台已查段无本窗分支；可见范围不含未公开机构材料。 |
| SRC-TENCENT-HUNYUAN | 用户整源停止，本窗未请求。 | 受阻 | 仅按解除范围定点恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)09-12→10-28、[API 历史](https://docs.z.ai/release-notes/new-released)、[GLM-4 主线](https://github.com/zai-org/GLM-4/commits/main/?since=2024-10-18&until=2024-10-20)、[CogVideo #432](https://github.com/zai-org/CogVideo/pull/432)／[#434](https://github.com/zai-org/CogVideo/pull/434)。 | 受阻 | 具名 Cog PR 各只改文档，合并日另外记录，GLM 主线已查段为空；完整研究档缺。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[公开论文](https://seed.bytedance.com/en/public_papers)、[2024 Article API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 两类各 0／20／40 与 [作者组织](https://github.com/ByteDance-Seed)。 | 受阻 | 日期型 API 实返 0 和 2 个对象，不能用目录宣称恢复完整研究日。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方 releases](https://github.com/PaddlePaddle/ERNIE/releases)、[默认 release/v1.5 日期片段](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-10-18&until=2024-10-20)、[develop 日期片段](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2024-10-18&until=2024-10-20)及 [sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 默认分支原页面所见日期切片为空。现目录主要为后来版本，缺当日研究历史。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[作者仓](https://github.com/XiaomiMiMo/MiMo)、[首份精确 v1](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 已登记 MiMo 项目首证在 2025。 |
| SRC-MINIMAX | [英文 blog](https://www.minimax.io/blog)、[中文 blog](https://www.minimaxi.com/blog)、[Agent](https://agent.minimax.io/docs/techblog)、[官方组织](https://github.com/MiniMax-AI) 及中英文 news p9–10。 | 受阻 | 当前公开片段无可证本窗技术增量，缺同期研究日档。 |
| SRC-ARXIV | [公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)、[实际最后 Friday 正文](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new)、八分类历史索引及 [官方 OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-19&until=2024-10-19&set=cs)。 | 已检查 | 周末无例行公告。前榜不移入本窗，补检只证所见公开记录。 |
| SRC-OPENREVIEW | 本窗无必须核验的新论坛身份。 | 未触发 | 原用户停止及挑战限制维持。 |
| 补检：[DataCite](https://api.datacite.org/dois) | 当窗精确注册 0，UTC 18/19 两自然日 facets 合并 2,582 DOI，精确过滤 60 个 Submitted、零 Updated。 | 已检查 | 仅辅助区分提交、注册和公告，不能用聚合数替代证据。 |
| 补检：[GH Archive](https://data.gharchive.org/2024-10-18-14.json.gz) | MovieGenBench 具名公开 PushEvent 及原递归树，记录并入路径前后的日期。 | 已检查 | 附记区分提交时间、公开证明及最早上界。 |

[原件、日期与停止位置](../_sources/daily-20241020/SOURCE_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本日准入材料。

## 4. 证据与知识整合

MovieGenBench 的 [10-18 公开主线事件](https://data.gharchive.org/2024-10-18-14.json.gz)与 [005d3d6 原树](https://api.github.com/repos/facebookresearch/MovieGenBench/git/trees/005d3d6ee2bc460e548c426fe697aef7465ea003?recursive=1)已经绑定两套音频文件，工作表内共用 527 个视频身份，音效提示的字符串也随实验组变化。10-19 公共 [PR #4](https://github.com/facebookresearch/MovieGenBench/pull/4) 只有拼写。实际视频标签又在北京 10-20 发布，两者均不能在本窗重开早音频证据。

Janus 的 [#7](https://github.com/deepseek-ai/Janus/pull/7) 和 [#10](https://github.com/deepseek-ai/Janus/pull/10) 在已有理解／图像生成链上添加 notebook 与命令行触点，显存条件来自作者备注，没有新训练或后端测量；[#8](https://github.com/deepseek-ai/Janus/pull/8) 与两条 CogVideo 只记录明确的文档差额。Books 无改动。

## 5. 缺口与下一步

本窗终态保留项限 §2 所列机构历史目录或已停接口。若获同一北京时间窗口的同期研究日档、具名技术稿或发布事件和对应原件，定点重开受影响来源与身份。腾讯混元整源由用户停止，HF MovieGenBench 历史及已标示工件权限受限，不凭该失败响应判断无工作。本窗终态保留项不支持正面证据、Books 或无遗漏断言。

窗外后续的 MovieGenBench 视频标签与 Janus tokenizer 对象已各交北京时间 10-20 日窗。前期音频公开证据已交北京时间 10-18 的原作者。周末没有例行 arXiv 日榜，无需用邻榜为本窗填候选。

## 6. 复核

复核者：`/root/week_acceptance`（非作者）

结论：通过

核对 14 个每日来源的原始入口与实际停止位置、按需 OpenReview 未触发及整源停止，复算前榜 571/67/321、八分类 CDX 与 12 个邻近 Availability、OAI 正反例和 DataCite 两日四页。2,582 个去重 DOI 中仅 60 个提交事件落窗，其 30 个 v1 和 30 个旧版的相应 `Updated` 皆在窗外，日程亦无本窗例行公告。定点核 IANUS 的 ASPLOS 原发表身份、奖励评价与系统训练各 1 个新稿、文档检索与 Spirit LM 共 2 个早版本，以及保密计算修订、VLM 防御和 Agent 安全共 3 个信号，只用版本与公开日期作排除。该范围未重新浏览前榜 959 条正文或各机构历年目录。

复核 MovieGenBench 的原始公共事件、两音频文件及视频标签的窗外角色，逐查 Janus 3 个与 CogVideo 2 个原始 PR 差分，再抽查 OpenAI、Anthropic、Google、FAIR、Seed、百度的版本或目录边界。补查 ERNIE 默认分支的日期切片，并区分 Janus notebook 调用与独立 CLI 包装。结论仍为 0 候选，0 Books 写入。机构旧目录及权限保留项仅按 §5 条件重开，本窗没有可继续执行的工作。V3、Markdown 引用及工作区、暂存区空白检查通过。
