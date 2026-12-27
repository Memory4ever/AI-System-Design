# Daily Research — 2023-05-07

**规范：** V3
**窗口：** 2023-05-06 ～ 2023-05-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:40:00+08:00

## 1. 结论

窗首、窗末的 arXiv CS 综合页均为 05-05 同一批次，523 个 ID 顺序一致；下一份已读官方页为 05-08 批次。加上同期日程与登记查询，支持“恢复范围未见 05-06 CS 新批次”，不支持“所有目录无发布”。Google Research Atom 本窗为 0，MPT-7B 属前一来源窗；ChatGLM-6B 的当窗合入只处理 CLI 输入。无候选、候选审阅或 Books 改动，限定覆盖和处置已经独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research](https://web.archive.org/web/20230506103256id_/https://openai.com/research)窗内快照实取，Research Papers 首屏 1–20/160、倒序从 03-17 起；[RSS](https://openai.com/news/rss.xml) 1,492 个日期转 BJT 后本窗为 0。 | 已检查 | 索引首屏与 News 并非同一人口，不替代索引未列材料。 |
| SRC-ANTHROPIC | [旧 Research](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 [Composition & Superposition](https://www.anthropic.com/research/distributed-representations-composition-superposition)标 05-04；[旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)可见 05-04 至 05-09 的空档，05-06 精确 Research CDX 无捕获。 | 受阻 | 后期可见切片不替 05-06 同期 Research 档。 |
| SRC-GOOGLE-AI | [Google Research 定日 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-05T16%3A00%3A00Z&published-max=2023-05-06T16%3A00%3A00Z&max-results=50)的 totalResults=0；[Google Publications](https://research.google/pubs/) 与 [旧 DeepMind Publications](https://www.deepmind.com/research/publications)精确 CDX 均无捕获。 | 受阻 | 已核 Blog 窗口，缺两家同期 Publications 覆盖。 |
| SRC-META-AI | [旧 FAIR Publications](https://ai.facebook.com/research/publications/)当窗 CDX 无捕获；主题定日查未定位第一方原件。 | 受阻 | 当窗 FAIR 技术分页未恢复。 |
| SRC-QWEN | [Qwen 入口](https://qwenlm.github.io/)当窗精确 CDX 无捕获；[04-11 官方模型公告](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)证实模型已存在。 | 受阻 | 需 05-06 同期技术目录或具名官方原件。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)当窗精确 CDX 无捕获。 | 受阻 | 无当窗研究页或模型发布原件。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)当窗精确 CDX 无捕获，现行页面最早可见年份是 2024。 | 受阻 | 缺同期切片或具名官方原件。 |
| SRC-TENCENT-HUNYUAN | 按授权持续暂停，未访问原入口或镜像。 | 受阻 | 仅解除暂停后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当窗 CDX 空；实查 [ChatGLM-6B 主分支历史](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-05-05T16%3A00%3A00Z&until=2023-05-06T15%3A59%3A59Z)，本窗 [PR #934](https://github.com/zai-org/ChatGLM-6B/pull/934)为 CLI Unicode 输入处理，不改变模型机制。 | 受阻 | 仓库切片已核，仍缺同期 Research 分页或相关技术发布原件。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四切片到终页；PublishDate 05-06 为 0，邻近 02-20/05-25。 | 已检查 | 仅现行年筛覆盖。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)当窗 CDX 空；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE/branches)实际取得 5 个 legacy 分支的可达提交（并集 512），按提交时间切 BJT 日窗未见当窗提交；当前默认分支起于 2025。 | 受阻 | 仓库提交时刻不是历史发布日志；需目标日技术博客历史页、旧正式 release 或具名原件。 |
| SRC-XIAOMI-MIMO | [官方业绩公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记 MiMo 首个开放推理模型 2025-04 推出。 | 不适用 | 仅 MiMo 项目。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)当窗精确 CDX 无捕获。 | 受阻 | 缺同期模型/推理/训练技术目录。 |
| SRC-ARXIV | [窗首](https://web.archive.org/web/20230505160927id_/https://arxiv.org/list/cs/new)和[窗末](https://web.archive.org/web/20230506155902id_/https://arxiv.org/list/cs/new)是同一 05-05 期 523 条完整页；[窗后](https://web.archive.org/web/20230508012031id_/https://arxiv.org/list/cs/new)05-08 期 456 条。本窗登记空仅作旁证。 | 已检查 | 只检验 CS 综合公告与目标主题，不把相邻两批当 05-06 学科全集。 |
| 表外：[MosaicML / Databricks](https://www.databricks.com/blog/mpt-7b) | 具名补检原始发布页的 datePublished，把 MPT-7B 定在 05-05 BJT。 | 已检查 | 仅具名制品的前窗排除，不扩扫平台。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

本窗没有已证实公开且过筛的候选。[MPT-7B 原始发布](https://www.databricks.com/blog/mpt-7b)的时间是 05-05 11:57:41 UTC，即 05-05 19:57 BJT，不从这里采用。[ChatGLM-6B 合并 diff](https://github.com/zai-org/ChatGLM-6B/commit/9d7bcf62e8359d45100a44d1d152201004bf96dc)仅给 CLI 引入 readline，不改变模型权重、训练或推理路径；不是修订机制证据。05-05 ICLR Workshop 的日期也不替代单篇首公开。无 Books 写入。

## 5. 缺口与下一步

- 本窗终态保留项：§2 受阻机构的同期目录。取得可按 2023-05-06 BJT 切分的原 Research/Publication 分页、带当天日期的官方技术正文，或对 ERNIE 提供可定位至本窗的官方旧发布原件时，只重开对应来源和身份。现有空 CDX、相邻档和 Git 提交缺口不用于正面采用、不进入 Books，也不支持无遗漏判断。
- 本窗终态保留项：Hunyuan 按授权暂停，未扫描、不得采用，且不支持 Books 或覆盖无遗漏；只在用户解除暂停时定点重开。

窗外线索：MPT-7B 归 05-05 BJT（报告 05-06），独立处理，不阻塞本窗。

## 6. 复核

复核者：主协调（非本日报作者）
结论：通过

[独立复核记录](../_sources/daily-20230507/FINAL_INDEPENDENT.md)复算 arXiv 窗首、窗末及邻期 ID、核原始 MPT 时间戳、ChatGLM 的一行合入、ERNIE 的五个历史分支，并抽核机构限定范围。未将相邻两批视为本窗、未使用终态缺口作采用证据，无 Books 写入。
