# Daily Research — 2023-11-26

**规范：** V3
**窗口：** 2023-11-25 ～ 2023-11-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:14:53+08:00

## 1. 结论

本窗没有可证实归属的入选家族，证据审阅与 Books 产出均为 0。arXiv 的结论更具体：北京时间周六没有常规公告批次，实际回放仍是 11-23 的旧批次，不重收这 567 条。几条机构线索经定点核查排除或隔离；尚不可读取的机构目录不能被计入已覆盖，更不能推出所有来源均无新材料。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 和当地日期跨窗检索；[ChatGPT 发布说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 的 11-21 语音发布不在窗内 | 受阻 | 当时的 Research 全量目录没有可读切片；产品日志不是论文目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和模型/发布主题补检；[Claude 2.1](https://www.anthropic.com/news/claude-2-1) 原文明确是 11-21 | 受阻 | 当前目录未提供可回溯到该日的完整切片。 |
| SRC-GOOGLE-AI | [11 月博客月档](https://research.google/blog/2023/11/) 未列 11-25；[历史论文目录](https://web.archive.org/web/20231126022028id_/https://research.google/pubs/) 对应的索引数据已读取；[DeepMind Debate](https://deepmind.google/research/publications/34920/) 定点核期 | 受阻 | 2023 年论文记录 522 条，只有年份字段，不能按日定归属；具名论文的可核时间不支持本窗。 |
| SRC-META-AI | [Research 附近回放](https://web.archive.org/web/20231126113544id_/https://ai.meta.com/research/) 及官方语言/多模态主题；[Emu](https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/) 为 11-16、[Seamless](https://ai.meta.com/resources/models-and-libraries/seamless-downloads) 为 11-30 | 受阻 | 回放晚于本窗，未提供本窗完整论文切片；两项官方发布仅作排除。 |
| SRC-QWEN | [官方 Publication](https://qwenlm.github.io/publication/) 与 [Qwen](https://github.com/QwenLM/Qwen#readme)、[Qwen-VL](https://github.com/QwenLM/Qwen-VL#news-and-updates)、[Qwen-Audio](https://github.com/QwenLM/Qwen-Audio#news-and-updates) 的版本记录 | 已检查 | 只覆盖这些官方出版与已知模型版本记录；未发现本窗新事件。 |
| SRC-DEEPSEEK | [Coder 项目页](https://deepseekcoder.github.io/) 和 [仓库本窗提交](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-24T16:00:00Z&until=2023-11-25T15:59:59Z)；[语言基座仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM) | 受阻 | 所核仓库记录不等于机构目录覆盖，缺当窗原始研究/公告索引。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 和 [MoonshotAI](https://github.com/MoonshotAI)，定点长上下文/模型及历史站点 | 受阻 | 未取回本窗的历史模型公告或研究目录，现代产品页不能反推。 |
| SRC-TENCENT-HUNYUAN | 按用户授权保持先前暂停 | 受阻 | 不恢复，不计覆盖。 |
| SRC-ZAI | [现行研究目录](https://www.zhipuai.cn/zh/research)、[当窗历史主页回放](https://web.archive.org/web/20231124175241id_/https://www.zhipuai.cn/) 和 [ChatGLM3 项目提交](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2023-11-24T16:00:00Z&until=2023-11-25T15:59:59Z) | 受阻 | 回放只有页面壳，未恢复其绑定目录；项目提交不能证明研究目录无发布。 |
| SRC-BYTEDANCE-SEED | [Seed 论文目录](https://seed.bytedance.com/en/public_papers)、[研究](https://seed.bytedance.com/en/research) 和 [2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)；加 `x-tt-locale: US` 实取 11 个条目，逐项换算 `PublishDate` 后均非 BJT 11-25 | 受阻 | 11 条日期已筛；计数 12 与明细 11 的差额另行隔离。单条分页的首个位置没有身份和日期；不把可见 11 条的结果推及全部。 |
| SRC-BAIDU-ERNIE | [千帆 2023 年 11 月原始更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 和 [ERNIE 技术入口](https://ernie.baidu.com/blog/zh/) | 已检查 | 千帆有 11-24 与 11-30 记录，未列 11-25。不是未列入千帆日志的所有百度研究的全量保证。 |
| SRC-XIAOMI-MIMO | [小米官方发布历程](https://www.mi.com/global/about/) 和 [原始 MiMo 系列仓](https://github.com/XiaomiMiMo/MiMo) | 不适用 | 该专属研究线首发在 2025；不代表 2023 年小米没有其他研究。 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[MiniMax-AI](https://github.com/MiniMax-AI) 与 [speech-01 官方回顾](https://www.minimaxi.com/news/%E6%9C%8D%E5%8A%A1%E8%B6%85%E8%BF%87-2000-%E5%AE%B6%E4%BC%81%E4%B8%9A%E7%94%A8%E6%88%B7) | 受阻 | 回顾只标至月份，没有同期版本公告、首公开日及对应技术原件。 |
| SRC-ARXIV | [2023 同期官方时钟](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md#L17-L40) 与 [窗末完整回放](https://web.archive.org/web/20231125154804id_/https://arxiv.org/list/cs/new)，对照 [窗前完整回放](https://web.archive.org/web/20231124154902id_/https://arxiv.org/list/cs/new) | 已检查 | 同榜 #1–567，属早先批次。结论限于常规 New / Cross / Replacement 公告，不否认窗外提交、独立公开或未捕获异常。 |

## 3. 候选与判断

无经当窗时间和贡献门槛证实的候选。日期相邻或只标月份的线索及其处置见[发现记录](../_sources/daily-20231126/DISCOVERY.md)，不把它们记为当窗候选或重新评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无可支撑新增知识的当窗材料；不修改 Books，不作性能或机制判断。arXiv 时钟与存档只支撑来源处置。机构记录缺口不进入 Books。

## 5. 缺口与下一步

- **终态保留项：机构历史档案。** [发现与恢复记录](../_sources/daily-20231126/DISCOVERY.md)保留了各受阻机构的原件、所缺字段与恢复条件。取得当窗原始清单或具名可定日正文时，只定点重开相应来源。Google 的年度 payload 不支持逐日覆盖；DeepMind Debate 和 MiniMax speech-01 仅有当窗同稿发布或制品原件时才重开具体归属。混元仍须用户明确授权。
- **终态保留项：Seed 的一条明细差额。** [已核 11 条及分页证据](../_sources/daily-20231126/DISCOVERY.md#seed-逐条日期筛选与缺项)。首个分页位置返回身份和日期、取得同期原件、或官方给出可核的计数差异解释时定点重开。以上缺口不用于正面证据、Books 或无遗漏判断。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

独立重取窗末 arXiv 全榜，核验正文闭合、末项 2311.12764、567 栏位与作者记录 SHA-256 一致；同期周末公告规则和两个只取得首段的回放不能外推异常事件。抽核 Google 月档与 Debate 的作者页、精确 v1 和 DOI，MiniMax 原回顾、Anthropic 11-21 原文、百度千帆 11-24/30 相邻条目，以及 Seed 11 条原始明细和末页返回。Seed 原未取条目问题已部分修复，余一计数差隔离；其他机构未全面重抓，按可核停止位置和定点重开条件验收。无候选或 Books 写入，未把源缺口记成零。

机器检查：`python3 -B scripts/validate_research.py --report papers/2023/11/26/README.md` 通过；范围仅为结构和一致性。
