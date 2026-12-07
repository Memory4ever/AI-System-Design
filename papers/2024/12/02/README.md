# Daily Research — 2024-12-02

**规范：** V3
**窗口：** 2024-12-01 ～ 2024-12-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:49:58+08:00

## 1. 结论

在当窗可核的来源范围内，没有发现足以修改核心知识库的进展。北京 12 月 1 日是周日；arXiv 按美东日期运行，周日美东晚的延期公告归北京 12 月 2 日，不在本日报窗。机构资料独立核查，没有候选达到准入门槛，Books 无改动。末节保留当期官方目录缺失与暂停范围；不以无候选推断所有厂商当天无活动。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml) 按原时区核相邻 11-21 与 12-04；两条之间无发布时间落窗的官方 feed 条目。 | 已检查 | 仅证明该 feed 与当窗模型、训练、系统定点检查。 |
| SRC-ANTHROPIC | [历史 News 档 12-01](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news) 和[窗后 12-04](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news)，检查 `publishedOn`：前窗最近 11-26 16:00Z，后一相邻为 12-03 19:40Z；[Research](https://www.anthropic.com/research) 限当日模型、Agent 与系统研究补检。 | 已检查 | 无本窗技术命中；回放时间不是文章发布日。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 的 12-04→11-26 历史段与 [Google Research](https://research.google/pubs/) 组合查 12-01 的基础模型、训练、推理与多模态原文；[Genie 2](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model/) 为 12-04，未入窗。 | 已检查 | 不涉及单独暂停的 OpenReview 材料，非全站穷尽。 |
| SRC-META-AI | [Meta/FAIR](https://ai.meta.com/research/)、[官方检索第 11 页](https://ai.meta.com/global_search/?page=11) 跨 12-09→11-20 边界，[第 12 页](https://ai.meta.com/global_search/?page=12) 至 11-06；检查官方 12-12 FAIR artifact 刊期不挪入。 | 已检查 | 仅当前可恢复的历史目录与模型、架构、训练主题切片。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 按 +0800；11-28 00:00:03 QwQ Preview 与 12-25 00:00:03 QVQ 之间无新刊。 | 已检查 | 无当窗命中。 |
| SRC-DEEPSEEK | [官方发布记录](https://api-docs.deepseek.com/news/news1120/) 从 11-20 R1-Lite 至 12-10 V2.5-1210，结合[官方项目](https://github.com/deepseek-ai)定点核 12-01 训练、架构和推理发布。 | 已检查 | 可核范围内无当窗命中，不倒灌 V3。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[官方变更记录](https://platform.kimi.com/blog/posts/changelog) 11-04→12-02，加[官方项目](https://github.com/MoonshotAI) 12-01 长上下文、Agent 定点。 | 已检查 | 12-02 更新窗外，不挪入。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可分材料；未访问，不用其他路径恢复。 | 受阻 | §5 仅在恢复授权后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[技术公告档](https://www.zhipuai.cn/en/news?tab=2)、[研究项目](https://github.com/zai-org)对 12-01 同主题定点；公告档 11-28 Agent OpenDay 页面至 12-30 CogAgent 单独权重发布未见本窗技术件。 | 受阻 | 现有技术公告切片不等完整历史研究目录，无当窗技术线索不当零命中。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)与[同站 2024 英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)，`x-tt-locale: US`，第一页 19 项；12-03 与 11-26 北京日期越窗即止。博客 `article_type=2` 页 0 有 2 项，页 20 空。 | 已检查 | 无本窗新命中；未把全站总量当本窗计数。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[官方千帆更新日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 `2024年12月`、`2024年11月` 正文 h2：12-04 是该月最早条目，前一条 11-29。 | 已检查 | 以原发布日志这一技术切片为限。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓库](https://github.com/XiaomiMiMo/MiMo)与[小米同期披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)核首个 MiMo 开放模型发生于 2025-04。 | 不适用 | 指 MiMo 研究入口，不代表小米全机构。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech archive](https://agent.minimax.io/docs/techblog)与[官方项目](https://github.com/MiniMax-AI)查 12-01 模型及长上下文、多模态和训练推理技术。 | 受阻 | 未恢复足以跨窗的 2024 官方研究/发布目录；不计零。 |
| SRC-ARXIV | [2024 年同期延后公告](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)和[同期规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)：无周五/周六美东夜公告，延期批在美东 12-01 20:00（北京时间 12-02 09:00）；[前份列表](https://web.archive.org/web/20241129010043id_/https://arxiv.org/list/cs/new)原页眉 Nov 28、[下一份](https://web.archive.org/web/20241202033509id_/https://arxiv.org/list/cs/new)页眉 Dec 2。[DataCite 原查](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-11-30T16%3A00%3A00Z%20TO%202024-12-01T15%3A59%3A59Z%5D&page%5Bsize%5D=1)相符，为 0 个 arXiv DOI 登记，只作交叉检查。 | 已检查 | 当窗无公告，含 New、Cross、Replacement，不用提交日或抓取日补候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有候选。arXiv 批次顺延是来源边界，不是当前窗口内研究；机构结果未给出新的可核、可归因机制或证据。Books 保持原样。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- 本窗外部限制：MiniMax 与智谱旧站研究没有足以限定本日的一手归档切片；只在得到相应官方 dated archive 或具名当窗发布原件时重开对应来源，不用于正面证据、Books 或无遗漏判断。
- 腾讯混元整源、不可分材料和指定 OpenReview 材料均保留用户暂停；不查题名、替代入口或镜像，不纳入当前结论。

## 6. 复核

复核者：独立智能体 `audit20241202`（非报告作者）

结论：通过

14 个每日 ID 逐行核对。重取 arXiv 节日原公告与相邻两份官方列表，复算延期批是北京 12-02 而非本窗；DataCite 零只交叉核。核 Anthropic 两档内嵌日期与快照日期分开，另按来源分层抽查 OpenAI/Qwen RSS、DeepMind/Meta 历史日期、DeepSeek 版本、Seed 目录、Kimi 与千帆跨窗记录。后续管理变动、模型发布与演示不搬进本日；授权暂停未扩查，MiniMax 与智谱缺口不用作零命中。可核窗内没有可审候选且 Books 不修改。V3 和新文件空白检查通过。
