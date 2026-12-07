# Daily Research — 2024-12-30

**规范：** V3
**窗口：** 2024-12-29 ～ 2024-12-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:04+08:00

## 1. 结论

在已恢复入口没有本窗新增贡献（0 家族），不改 Books。北京时间周日没有常规 arXiv 公告；节后恢复的美国东部周日晚一批，在北京时间是次日。DeepSeek-V3 的前后两批公开变动不移入本日。[原件和日期依据](../_sources/daily-20241230/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按 GMT 定位 12-27 公司说明至次年 01-14，检查模型与系统原稿。 | 已检查 | 夹段无本日技术发布；不把讨论区或文章推荐当作者证据。 |
| SRC-ANTHROPIC | [12-29](https://web.archive.org/web/20241229124040id_/https://www.anthropic.com/research)与[12-30](https://web.archive.org/web/20241230150334/https://www.anthropic.com/research)原研究目录，核模型、Agent 与可靠性可见条目。 | 已检查 | 原快照的可见标题不代替未归档页面。 |
| SRC-GOOGLE-AI | [Google Research 12 月](https://research.google/blog/2024/12/)末稿为 12-20；[DeepMind 出版第 3 页](https://deepmind.google/research/publications/page/3/)查 12-26 理论条目到 12-31 TMLR 编目，并核当年模型新闻段。 | 已检查 | 可见目录不证明 CompWoB 于年末首次公开。 |
| SRC-META-AI | [FAIR 出版 p10](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10)及 [Meta AI 博客 p13](https://ai.meta.com/blog/?page=13)内本窗附近开放模型和学习机制。 | 已检查 | 可见目录未定位本窗具名技术稿；不代表未收录材料。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)用显式 +0800 字段核 12-25 到次年 01-14。 | 已检查 | 无此日公开技术稿。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)、[主分支北京 12-29 时间切片](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2024-12-29T00%3A00%3A00%2B08%3A00&until=2024-12-29T23%3A59%3A59%2B08%3A00)和[权重仓版本史](https://huggingface.co/deepseek-ai/DeepSeek-V3/commits/main)核 V3 具名变化。 | 已检查 | 主分支无本日修改，邻近模型卡和正文收录归各自日期，不外推其他分支。 |
| SRC-MOONSHOT | [Kimi 平台发布](https://platform.kimi.com/blog/posts/changelog)12-02 至 01-13 夹窗，加[作者组织](https://github.com/MoonshotAI)主线模型、长上下文与 Agent。 | 已检查 | 只限可见档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源与不可分材料，不访问或改用其他入口。 | 受阻 | 只凭恢复授权重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)及 [CogAgent 同日 README diff](https://github.com/zai-org/CogAgent/commit/2c72ab6a0f4564d011e1d3c23b1084f5cd77f896.patch)。 | 受阻 | README 对既有可选配置补说明；无同期完整目录，次日技术公告不前移。 |
| SRC-BYTEDANCE-SEED | 2024 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)采用官网 `x-tt-locale: US`，降序首项 12-19、12-12，停止于页 0。 | 已检查 | 无请求头的论文响应只给总数/分页，不用于覆盖。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆官方 2024 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)12-26 训练/推理与 12-30 资源池 API 间日期。 | 已检查 | 没有本窗具名接口变化；不前移次日状态。 |
| SRC-XIAOMI-MIMO | [小米官方半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认 MiMo 2025 年 4 月首次发布。 | 不适用 | 仅指 MiMo。 |
| SRC-MINIMAX | [英文技术档](https://www.minimax.io/blog)、[中文档](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)和[具名组织](https://github.com/MiniMax-AI)，按本日长上下文/生成/Agent 主题。 | 受阻 | 未恢复 12-29 官方历史切片。 |
| SRC-ARXIV | [历史公告表](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)与[2024 假日](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)指向美东 12-29 周日 20:00，换算北京时间 12-30 09:00。 | 已检查 | 北京周日无普通批次；未把 UTC/美东标签直接当本窗。 |
| SRC-OPENREVIEW | [NeurIPS 2024 官方会期](https://neurips.cc/Conferences/2024/Dates)已结束，未看到目标日具名批次触发。 | 未触发 | 暂停项不查。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

本日没有候选或 Books 改动。[官方节后日程](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)使下一次公告不在本窗；原 V3 稿及前一次转换器修复不是本日贡献。CogAgent 新说明为[既有 demo 选项](https://github.com/zai-org/CogAgent/commit/2c72ab6a0f4564d011e1d3c23b1084f5cd77f896.patch)补 NVIDIA 限定与显存估算，未改脚本或权重、没有对照实验；不把文档数字当成新的发布兼容性或机制。也不拿一个空提交查询证明所有原始来源零命中。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 智谱、MiniMax 缺北京 12-29 同期研究目录；接受当日目录原回放、具日期依据的官方作者正文或明确 release。只重开对应源，不把当前页无条目当历史无命中。
- 暂停的腾讯混元整源、不可分材料与指定 OpenReview 单项未访问或通过替代来源恢复；仅随对应授权重开。AI for Science 暂缓。

## 6. 复核

复核者：`audit20241230`（独立、非作者）。

结论：通过

在零候选条件下复核 arXiv 跨到北京次日的日界，确认 v3 论文后收录不改首发；核 DeepSeek 精确过滤、CogAgent 当窗原推送、父版已存在的配置路径以及 Seed 官网请求头。按来源及排除类别抽检 OpenAI、Qwen、Anthropic、Google、Meta、Kimi、百度和 NeurIPS；未重扫各机构历史。补入当窗 README 与 CLI 的证据区别，仍然无候选或 Books 变更。V3 和空白检查通过。
