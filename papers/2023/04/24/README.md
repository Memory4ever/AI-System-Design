# Daily Research — 2023-04-24

**规范：** V3
**窗口：** 2023-04-23 ～ 2023-04-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:34:00+08:00

## 1. 结论

可恢复的 CS 合并榜仍指向前一工作日，无常规当窗公告。ChatGLM-6B 当窗两条可核修改是文档链接，不是本体运行机制变化；已查的 CHI 正式论文集公开日期属于窗外，不能以开会日重收。独立复核确认限定范围内无准入候选和 Books 更改；未恢复的研究目录不作零命中。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1492 条转 BJT 无本窗项；Research 的日级精确 CDX 无记录。 | 已检查 | 只支持 News 切片，独立日档未得。 |
| SRC-ANTHROPIC | [01:31Z 同期 Research 索引](https://web.archive.org/web/20230423013101id_/https://www.anthropic.com/research)实际重放失败；限域补检未恢复原件。 | 受阻 | 上述索引的可读正文或具名作者原文。 |
| SRC-GOOGLE-AI | [BJT 04-23 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-22T16%3A00%3A00Z&published-max=2023-04-23T16%3A00%3A00Z&max-results=50)空；Research、旧 DeepMind publication 当窗 CDX 空。 | 受阻 | 博客范围结清，不代旧论文目录。 |
| SRC-META-AI | 旧 [FAIR Publications](https://ai.facebook.com/research/publications/)精确日级 CDX 200／空及主题限域补检。 | 受阻 | 当窗页或可定位原始正文。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)精确日级 CDX 200／空，已有 04-11 早公告。 | 受阻 | 当窗项目/研究原件仍缺。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/)精确日级 CDX 200／空。 | 受阻 | 需历史原件，非品牌覆盖声明。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)精确日级 CDX 200／空。 | 受阻 | 不能据平台路径判断机构当时无公开。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查。 | 受阻 | 只在明确解除暂停后重开。 |
| SRC-ZAI | [ChatGLM-6B GitHub](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-04-22&until=2023-04-23)两个 +08:00 当窗提交只增第三方链接；原项目当窗发行定点见 §4；Research CDX 200/空。 | 受阻 | 主支证据不代研究主页。 |
| SRC-BYTEDANCE-SEED | [官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)US 11/11、无续页，原 PublishDate 无落窗。 | 已检查 | 只限当前 US 论文年档。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 定日 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-04-22&until=2023-04-23)无提交；ERNIE Blog CDX TLS 失败。 | 受阻 | 需恢复具名当窗官方模型材料或 Blog。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)首代公开在 2025-04。 | 不适用 | 仅指 MiMo 项目。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)精确日级 CDX 200/空。 | 受阻 | 需同期模型或系统原件。 |
| SRC-ARXIV | [05:28:47Z 三栏旧榜](https://web.archive.org/web/20230423052847id_/https://arxiv.org/list/cs/new)502 条序号/ID 与 Fri, 21 Apr 23 实际公告完全一致；无周六 ET 名义槽，登记为零。 | 已检查 | 仅证可恢复的普通公告；其余捕获失败和站外记录不作否定。 |
| 表外：[CHI 2023](https://chi2023.acm.org/) | 04-23 开会触发具名 Rapsai 定点；[ACM 论文集](https://api.crossref.org/works/10.1145/3544548)与其 [论文](https://api.crossref.org/works/10.1145/3544548.3581338)均 04-19 发布。 | 已检查 | 只查相关出版批次与具名论文，不穷举 workshop。 |

[实际 CDX／停止点、GitHub 补丁与场外定点](../_sources/daily-20230424/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

已处理的本窗入口无符合贡献准入的新事件。两个文档补丁不把已列的第三方能力变成本项目的新机制；不等于独立调查了第三方的所有发布。

## 4. 证据与知识整合

可定位的当窗 ChatGLM 补丁只增加项目索引，不改变现有模型或执行路径。Langchain-ChatGLM [v0.1.0](https://github.com/chatchat-space/Langchain-Chatchat/releases/tag/v0.1.0) 已在 BJT 04-15 公开；[相邻发行记录](https://github.com/chatchat-space/Langchain-Chatchat/releases?page=3)由 BJT 04-22 17:05 的 v0.1.5 与 04-26 23:37 的 v0.1.6 夹住本窗。[ChatGLM-6B-Engineering 发行入口](https://github.com/LemonQu-GIT/ChatGLM-6B-Engineering/releases) 200 且无可见 Release。只关闭具名发行和官方仓链接事件，不声称两个第三方项目全部代码或站外渠道无活动。相关 CHI 工作也不能从会期移动首公开日期。无 Books 采用和写入。

## 5. 缺口与下一步

- **本窗终态保留项：** 机构旧档和个别快照的外部缺口限 §2 入口，不用于正面证据、Books 或无遗漏断言；出现可读日档、版本化官方正文或可确认当窗异常发布时才定点重开受影响项。用户暂停的来源只在明确解除后定点重开。

## 6. 复核

复核者：主协调（非本日报作者）

结论：通过

[独立复核回执](../_sources/daily-20230424/FINAL_INDEPENDENT.md)核了同期三栏及 502 个有序主 ID、ChatGLM 两个补丁与第三方发行窗、Atom 与 CHI 论文集公开日期。无当窗候选、无 Books 写入；未恢复入口限 §5 保留。V3 报告校验通过。
