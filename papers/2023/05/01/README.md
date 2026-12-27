# Daily Research — 2023-05-01

**规范：** V3
**窗口：** 2023-04-30 ～ 2023-04-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:20:00+08:00

## 1. 结论

恢复的 arXiv 公告边界未显示本窗有新 CS 公告批次：窗末前仍是 04-28 邮件批次，下一批 05-01 的名义公开时间已在窗外。DataCite 当窗无登记，仅作为交叉核对，不代替公告。机构档案能检验的公开切片没有发现当窗拟入选材料；未恢复的研究目录不能判作零发布。候选、完成证据审阅和 Books 写入各为 0；限定覆盖与无候选处置经独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 的 1,492 条带日期记录转北京时间，窗内 0；近邻 04-25、05-09。另按当日和模型训练/系统主题检索 [Research](https://openai.com/research/)，未见可定日在窗的稿件。 | 受阻 | RSS 不替代同期 Research 目录。 |
| SRC-ANTHROPIC | [旧 News 存档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)窗内 0，邻近可见 04-26 与 05-04；[Alignment](https://alignment.anthropic.com/)档该段跳过 2023 年 4 月。 | 受阻 | 两个入口不是同期 [Research](https://www.anthropic.com/research) 的完整目录。 |
| SRC-GOOGLE-AI | [Google 4 月博客 1](https://research.google/blog/2023/04/)、[2](https://research.google/blog/2023/04/?page=2)最晚 04-27，窗内 0；[DeepMind ICLR 预告](https://deepmind.google/blog/deepminds-latest-research-at-iclr-2023/)明确标 04-27，不回填 04-30。 | 受阻 | 博客及定日核查不替代两家的同期 Publications 列表。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)在 04-30 定日查询模型、训练、推理和多模态原件；命中附近的 [Diplomacy](https://ai.meta.com/research/publications/mastering-the-game-of-no-press-diplomacy-via-human-regularized-reinforcement-learning-and-planning/)官方卡标 04-24。 | 受阻 | 无可按日读完的同期 FAIR 研究分页。 |
| SRC-QWEN | [官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)确认 04-11 已公开模型；[Qwen 作者仓](https://github.com/QwenLM/Qwen#news)8 月开放记录不是项目起点。 | 受阻 | 缺 04-30 官方目录或具名技术原件，不能记不适用。 |
| SRC-DEEPSEEK | 定点恢复线索仅取得 [DeepSeek Coder 官方许可](https://github.com/deepseek-ai/DeepSeek-Coder/blob/main/LICENSE-MODEL)自身 10-23 标签。 | 受阻 | 晚材料不能判机构在 04-30 有无研究公开。 |
| SRC-MOONSHOT | 读取 [Kimi 平台博客](https://platform.kimi.com/blog)当前页面日期线索，最早见 2024-05-29。 | 受阻 | 当前切片不能证明 2023-04-30 当日档案或该来源不存在；缺可按日检验的同期原件。 |
| SRC-TENCENT-HUNYUAN | 按授权持续暂停，未访问原入口或镜像。 | 受阻 | 仅用户解除暂停才重开。 |
| SRC-ZAI | [GLM-130B 作者仓](https://github.com/zai-org/GLM-130B#news)明确列 03-14 ChatGLM 与 06-25 ChatGLM2；04-30 官方定日搜索未定位技术原件。 | 受阻 | 旧仓公告跳段不是同期 Research/ChatGLM 技术变更全集。 |
| SRC-BYTEDANCE-SEED | [官方年筛 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)的论文/博客 × US/CN 四切片，11/0/0/0 且均无下一页；按 PublishDate 当窗为 0。 | 已检查 | 只覆盖现行官方目录的 2023 年筛；不代表旧目录完整。 |
| SRC-BAIDU-ERNIE | [ERNIE 仓 Releases](https://github.com/PaddlePaddle/ERNIE/releases)读取到 2025 ERNIE 4.5 发布，目标日的 ERNIE 架构/MoE/训练推理定点检索没有相应第一方正文。 | 受阻 | 当前 Releases 不等于 2023 技术档。 |
| SRC-XIAOMI-MIMO | [小米正式业绩公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)明确首个开源推理大模型 Xiaomi MiMo 在 2025 年 4 月推出。 | 不适用 | 限 MiMo 项目，不推断小米其他团队在 2023 年的研究。 |
| SRC-MINIMAX | [官方公司资料](https://ir.minimax.io/en/corporate-information/company-profile)确认公司在 2022 年已成立；已见技术发布线索为后期内容。 | 受阻 | 缺可覆盖当窗的模型研究/技术公告原件。 |
| SRC-ARXIV | [窗末前 04-30 15:42:59 UTC](https://web.archive.org/web/20230430154259id_/https://arxiv.org/list/cs/new)仍是 04-28 标签、517 条；[窗后 05-01 02:27:46 UTC](https://web.archive.org/web/20230501022746id_/https://arxiv.org/list/cs/new)是 05-01 标签、432 条。New / Cross / Replace 以及 DataCite 查询口径见[记录](../_sources/daily-20230501/DISCOVERY.md)。 | 已检查 | 核的是综合公告日期边界，不把 517 或 432 算作本窗论文，也不覆盖机构独立先发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有已核验落窗并通过准入的材料。DeepMind 预告属于 04-27；[ICLR 官方日程](https://www.iclr.cc/Conferences/2023/Dates)显示会议从 05-01 起，不能以会议日期替换单篇正文首公开日，本窗未启会务补检。没有 Books 改动。

## 5. 缺口与下一步

- 本窗终态保留项：§2 标受阻的机构同期目录。仅当取得可按 2023-04-30 定位的原研究目录分页、官方技术原件，或足以重建具体事件的公开版次时，重开相应来源；当前不用于正面证据、Books 或无遗漏判断。
- 本窗终态保留项：Hunyuan 按授权暂停，未扫描；仅用户解除暂停后定点重开，不用于覆盖断言、正面证据或 Books。

## 6. 复核

复核者：主协调（非日报作者）
结论：通过

[独立复核记录](../_sources/daily-20230501/FINAL_INDEPENDENT.md)核对 arXiv 窗中相同的 517 条和窗后 432 条批次、登记查询、OpenAI RSS、Google 当窗 Atom、Anthropic 同期 Research 切片、代表性日期排除与 Books 无写入。可见切片不替代未取得的同期目录。
