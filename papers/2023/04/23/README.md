# Daily Research — 2023-04-23

**规范：** V3
**窗口：** 2023-04-22 ～ 2023-04-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T09:32:00+08:00

## 1. 结论

当窗 CS 公告仍为前一日的三栏 502 条，未把旧榜算作新进展。Google 唯一当窗博文是已正式发表于 04-19 的 Rapsai 机制介绍，开源说明又是 05-08 更新，不能作为当窗的新模型或原型运行时发行。无准入候选和 Books 改动；独立复核只覆盖已核入口和下列保留项，不是全源穷尽。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 17:53Z](https://web.archive.org/web/20230421175356id_/https://openai.com/research)读取首屏 20 条日期（最晚 03-17），[RSS](https://openai.com/news/rss.xml) 1492 条按 BJT 切片无当窗条目。 | 已检查 | 首屏和 RSS 非历史全集。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)当窗 exact CDX TLS 失败，日期限域发现不足。 | 受阻 | 当窗快照或具名官方研究正文。 |
| SRC-GOOGLE-AI | [当窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-21T16%3A00%3A00Z&published-max=2023-04-22T16%3A00%3A00Z&max-results=50) 1/1，Visual Blocks 03:01 BJT，读原文与先发论文后排除；Google 与旧 DeepMind 出版目录 exact CDX 200 空。 | 受阻 | Blog 范围已读，缺独立研究目录。 |
| SRC-META-AI | 旧 [FAIR Publications](https://ai.facebook.com/research/publications/)当窗 exact CDX 200 空。 | 受阻 | 当窗旧档或有公示时间的具名官方研究原件。 |
| SRC-QWEN | [Qwen](https://qwenlm.github.io/)当窗 exact CDX TLS 失败；[04-11 原公告](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)只证已有通义。 | 受阻 | 当窗历史公告，不从 04-11 的事件推零。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)首页 exact CDX TLS 失败。 | 受阻 | 历史适用性记录或当窗研究原件。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)当窗 exact CDX 两次超时。 | 受阻 | 仅可读历史目录或具名发布补足。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅用户恢复授权后重开。 |
| SRC-ZAI | [ChatGLM-6B 主支当窗](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-04-21T16%3A00%3A00Z&until=2023-04-22T15%3A59%3A59Z&per_page=100) 200 空；Research 的 CDX TLS 失败。 | 受阻 | 主支不能代独立研究发布。 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) US 11/11、无续页，PublishDate 转 BJT 无本窗项。 | 已检查 | 只证在站可见年档，不代旧博客和站外首发。 |
| SRC-BAIDU-ERNIE | [ERNIE develop 当窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-04-21T16%3A00%3A00Z&until=2023-04-22T15%3A59%3A59Z&per_page=100) 200 空，文心 Blog 的 CDX TLS 失败。 | 受阻 | 当窗其他文心/官方模型原件。 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 原始披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)所列首代公开期在 2025-04。 | 不适用 | 仅 MiMo 项目。 |
| SRC-MINIMAX | [官方英文技术博客](https://www.minimax.io/blog)的 exact CDX TLS 失败。 | 受阻 | 缺模型、训练、推理当窗官方发布记录。 |
| SRC-ARXIV | [09:18Z](https://web.archive.org/web/20230422091804id_/https://arxiv.org/list/cs/new)、[12:02Z](https://web.archive.org/web/20230422120240id_/https://arxiv.org/list/cs/new)三栏皆前日，502 个序号及 ID 与前日榜逐序相同；[同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)无常规槽，DataCite 登记窗为 0。 | 已检查 | 核对官方 CS 榜本窗变化，不代特殊未捕获事件或站外。 |

[逐源日期、对照与停止点](../_sources/daily-20230423/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

当窗已检范围无符合准入的候选。Visual Blocks 的博文不是其研究的首次公开；见下一节的分事件依据。

## 4. 证据与知识整合

[Visual Blocks 官方说明](https://research.google/blog/visual-blocks-for-ml-accelerating-machine-learning-prototyping-with-interactive-tools/)的节点图、阶段预览、实时扰动及对照评价见较早的 [Rapsai 论文](https://doi.org/10.1145/3544548.3581338)；博客的 15 人原型评价亦为同一材料，不重新评分。4 月 22 日北京窗口的新增传播不等新实现；发行说明被标明为 05-08 更新。没有研究／发行候选进入 Books；不据此判定工具无价值。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 的未恢复官方日档或当窗原文不用于正面证据、Books 或无遗漏断言。取得带日期官方切片、可辨版本正文或能证明当窗 Visual Blocks 发布实质变更的材料才定点重开；不重扫 Fri 旧榜。用户暂停的来源只在明确解除后定点重开。

## 6. 复核

复核者：主协调（非本日报作者）

结论：通过

[独立复核回执](../_sources/daily-20230423/FINAL_INDEPENDENT.md)复算了三份榜的 502 条主 ID 完整顺序，重新核对 Atom 日期、ACM 先发与 05-08 更新，分层检查命中、范围排除和缺口。无候选或 Books 改动；未恢复的目录不在通过声明内。V3 报告校验通过。
