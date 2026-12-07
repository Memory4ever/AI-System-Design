# Daily Research — 2024-01-01

**规范：** V3
**窗口：** 2023-12-31 ～ 2023-12-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T13:17:26+08:00

## 1. 结论

北京时间 2023-12-31 的两份完整 CS 历史回放仍显示 12-29 榜，窗后实际出现 01-01 新榜。结合同期公告规则及本窗 DataCite 登记切片，未见本窗常规 arXiv CS 新公告。机构已查切片中未确认符合准入的本窗材料；有日级目录缺口的来源不作零命中推断。本窗无入选候选、无 Books 改动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,441 项按北京时间切窗，辅以 [Research 实档](https://web.archive.org/web/20231231210422id_/https://openai.com/research/)的具名近邻卡。 | 已检查 | 限 RSS 和实际索引切片，快照时间不是发布日期。 |
| SRC-ANTHROPIC | [Research 12-20](https://web.archive.org/web/20231220125329id_/https://www.anthropic.com/research) 与 [News 01-17](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 的同期实档；[API 原文](https://www.anthropic.com/news/expanded-legal-protections-api-improvements)为 12-19，次年生效日不算首发。 | 已检查 | 仅两个已恢复入口的实见范围；不由后期 Engineering 档倒推历史。 |
| SRC-GOOGLE-AI | [Google Research 年末 Blog](https://research.google/blog/2023/12/)、[DeepMind p10](https://deepmind.google/blog/page/10/)近邻官文与[独立 Publications 实档](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/) 15 个卡。 | 受阻 | Publications 卡没有本窗逐日公开字段，博客实际切片不受影响。 |
| SRC-META-AI | [Blog 同期实档](https://web.archive.org/web/20240102021609id_/https://ai.meta.com/blog/)、[01-02 Research 根](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)及其目录入口的 [01-05 Publications 首屏](https://web.archive.org/web/20240105173923id_/https://ai.meta.com/results/?content_types%5B0%5D=publication)均已回读；24 张首屏论文卡无本窗条目，最新可见日期为 12-11。 | 受阻 | 目录首屏并非严格日期排序，近窗未恢复第 2 页原件，不能从首屏推全目录。 |
| SRC-QWEN | [原仓发布账](https://github.com/QwenLM/Qwen#news-and-updates)、[01-23 技术回顾](https://qwenlm.github.io/blog/qwen/)和[02-04 Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)的日期及身份。 | 已检查 | 限上述原件与实际 Blog 切片；不以今目录替换历史。 |
| SRC-DEEPSEEK | [旧 67B Chat 公开工件履历](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-67b-chat/commits/main)、LLM/Coder README 定点时段与[技术报告 v1](https://arxiv.org/abs/2401.02954v1)。 | 受阻 | 具体制品与稿件各自核对；Research 当期根目录未恢复。 |
| SRC-MOONSHOT | [12-28 的 Kimi 原站实际产品壳](https://web.archive.org/web/20231228091019id_/https://kimi.moonshot.cn/)及 [Platform Blog](https://platform.kimi.com/blog)可回溯端点。 | 受阻 | 早期当窗带日技术记录缺失，站点存在不代技术发布。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问、不替代。 | 受阻 | 仅用户恢复授权才重开。 |
| SRC-ZAI | [智谱官网 01-16 DevDay 回顾](https://www.zhipuai.cn/zh/news/8)、ChatGLM3 README 精确窗查与 [Research 近窗归档索引](https://web.archive.org/cdx/search/cdx?url=www.zhipuai.cn%2Fzh%2Fresearch&from=20231225&to=20240107&output=json&filter=statuscode%3A200)。 | 受阻 | 缺当期 Research 原始目录，不能从 README 无提交报全机构零。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)首屏、2023 年两种排序仅得 12 条的总数、博客旧年统计无正文；论文路径近窗 CDX 无实档。 | 受阻 | 需带逐条日期的原始目录或具名同窗作者稿。 |
| SRC-BAIDU-ERNIE | [Q3](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results/)及[Q4 原公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-fourth-quarter-and-fiscal-year-2023-results/)之模型背景，技术 Blog 近窗路径未取同期档。 | 受阻 | 财季截至日不是模型发布；缺可定日技术目录或制品。 |
| SRC-XIAOMI-MIMO | [小米正式披露首代 MiMo](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)为 2025-04，[开源史](https://tech.mi.com/opensource)一致。 | 不适用 | 只限 MiMo 指定技术发布线，不外推到小米其他工作。 |
| SRC-MINIMAX | [01-12 中文根实际备案壳](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)与英文 Blog 近窗 CDX；没有逐日技术材料。 | 受阻 | 缺当期模型或语音技术页的带日原件。 |
| SRC-ARXIV | [本窗上午榜](https://web.archive.org/web/20231231050242id_/https://arxiv.org/list/cs/new)与[近右界榜](https://web.archive.org/web/20231231153056id_/https://arxiv.org/list/cs/new)同正文；[窗后新榜](https://web.archive.org/web/20240101052107id_/https://arxiv.org/list/cs/new)、同期规则与 DataCite 实得 0 登记互证。 | 已检查 | 限常规 CS 总榜和指定 DOI 登记字段，不承诺特殊公告、各分分类或作者首发全覆盖。 |

[本日发现记录](../_sources/daily-20240101/DISCOVERY.md)保留查询区间、边界、实档、阳性对照与代表排除。未发现须在本窗启动的具名会议或工程 release 触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

已查范围内无满足日期和贡献准入的材料。被隔离的外部缺口不计已审候选。

## 4. 证据与知识整合

无已准入材料。已核 [Anthropic 原文](https://www.anthropic.com/news/expanded-legal-protections-api-improvements)是 12-19 公告，不把条款在次年生效当 API 正文初次公开；[DeepSeek LLM v1](https://arxiv.org/abs/2401.02954v1)提交也晚于本窗，不将早期权重文件写入和技术稿合并。Books 已纳入判断，现无本窗正面证据可用于书稿。

## 5. 缺口与下一步

本窗终态保留项：Google Research Publications、FAIR Publications 未恢复的分页、DeepSeek Research、早期 Kimi、智谱历史 Research、Seed、ERNIE 与 MiniMax 各缺本窗可定日的完整技术目录或足以判断具名发布的同期一手材料；只在各指定原始入口或同身份的日期原件恢复时重开相应来源。已核的 News、Blog、原始仓库及论文日期不重复搜。各源停止点见[发现记录](../_sources/daily-20240101/DISCOVERY.md#机构收集与停止位置)，FAIR 以[复核恢复记录](../_sources/daily-20240101/INDEPENDENT.md#日级签收)为准。这些缺口不用于正面证据、Books 或无遗漏断言。混元只按用户明确解除暂停后重开，不替代或重试。

## 6. 复核

复核者：Aquinas（非本日报作者）。

结论：通过

[独立日级复核](../_sources/daily-20240101/INDEPENDENT.md#日级签收)核对实际 §§2–5 与 14 个每日 ID，重取正文榜、复算 DataCite 本窗及近邻对照，并按日期排除理由抽核 8 个具名材料。补得 FAIR Research 根和 Publications 首页，已更正缺口表述；未独立重扫未抽样入口或窗外宽榜，不以外部缺口推零命中。无拟入选项需审阅，无需写 Books。V3 格式与一致性校验通过，不替代本次语义复核。
