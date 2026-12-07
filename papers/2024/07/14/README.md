# Daily Research — 2024-07-14

**规范：** V3
**窗口：** 2024-07-13 ～ 2024-07-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:33:42+08:00

## 1. 结论

在已恢复的本窗证据中，没有确认可新增的候选家族；证据审阅 0，Books 改动 0。arXiv 的窗内原榜仍是前一批次。USENIX 的圣克拉拉周五演讲部分落入北京时间周六，但已公开的论文不会因此成为本窗新材料。

若干机构的历史技术目录没有闭合，腾讯混元另受用户暂停约束。以下结果不能外推为这些来源零命中或全网无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)；1435 条按北京时间定位，相邻记录为 07-10 合作公告 → 07-17 Prover-Verifier Games。 | 已检查 | 两锚点间无本窗订阅项；仅限公开订阅面。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[07-13 UTC 近窗回放](https://web.archive.org/web/20240713183538id_/https://www.anthropic.com/research)和官方域日期窄查；07-01 资助公告和 07-31 Circuits 更新均非本窗。 | 受阻 | 回放可到 Research 页面，但未恢复可闭合本窗的带日期条目切片。 |
| SRC-GOOGLE-AI | [Google Research July Blog](https://research.google/blog/2024/07/) 07-09 → 07-16；[DeepMind News p9](https://deepmind.google/blog/page/9/) July 相关条目定点，ICML 博客为 07-19、Gemma Scope 为 07-31；核 [Google Research Publications 近窗回放](https://web.archive.org/web/20240714040838id_/https://research.google/pubs/)及双域相关主题查询。 | 受阻 | Blog 段无当窗项；出版物入口不能还原两个研究档的 07-13 首公开日期段。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR Blog p9](https://ai.meta.com/blog/?page=9) 06-20 → 07-23，以及官方域语言/多模态、训练及推理窄查。 | 受阻 | Blog 夹窗不替代 FAIR 论文目录；近窗目录未见可用回放。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 44 条，相邻 Qwen2（06-07）→ Qwen2-Math（08-08），转北京时间后无本窗条目。 | 已检查 | 仅限公开订阅面。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[官方产品日志](https://api-docs.deepseek.com/updates/) 06-28 → 07-24，与 [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)／[Coder-V2](https://github.com/deepseek-ai/DeepSeek-Coder-V2) 具名项目和官方域近窗查询。 | 已检查 | 该日志和具名发行面未见窗内版本；不覆盖未在这些入口留档的原文。 |
| SRC-MOONSHOT | [Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31，交叉查 [MoonshotAI](https://github.com/MoonshotAI) 与官方域的模型、长上下文和缓存发布。 | 已检查 | 只限日志与具名项目面；未找到窗内新发行。 |
| SRC-TENCENT-HUNYUAN | 按用户指示暂停整源及不可分材料，不查询替代入口。 | 受阻 | 只凭明确恢复授权重开，不计零。 |
| SRC-ZAI | 首查[研究目录](https://www.zhipuai.cn/zh/research)，补[开发者发行说明](https://docs.z.ai/release-notes/new-released)和官方域 GLM/推理/Agent 日期窄查；[CodeGeeX4 回顾](https://www.zhipuai.cn/en/news/108)的发布与原事件均在窗外。 | 受阻 | 现行研究目录及发布说明不是 2024-07 技术档，近窗研究目录原回放未恢复。 |
| SRC-BYTEDANCE-SEED | [2024 Paper](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)／[Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)各按 US/CN 分页至 `has_more=false`，已返回项无本窗；[火山方舟 2024 台账](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)最近 07-11 → 07-15。 | 受阻 | 目录实际返回数与声明总数不合；产品台账不补齐原研究档。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方项目](https://github.com/PaddlePaddle/ERNIE)具名定点及[千帆 2024-07 更新表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B47%E6%9C%88) 07-12 SDK 变更 → 07-15 SDK/配额文档。 | 已检查 | 台账相邻无本窗变更；可见材料不等于完整论文库。 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓库](https://github.com/XiaomiMiMo/MiMo)及[小米公告第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 首个开源推理模型在 2025 年 4 月推出。 | 不适用 | 只限 MiMo，不泛指小米其它工作。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech](https://agent.minimax.io/docs/techblog)和[中文 News p9](https://www.minimax.cn/api/news?page=9&locale=zh)；已定位的[具名技术活动公告](https://www.minimax.io/news/3-billion-interactions)为 08-31。 | 受阻 | 现存博客和 News 末页不能恢复 07-13 技术档；近窗英文 Blog 未见可用回放。 |
| SRC-ARXIV | [当年公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)、[窗内原站 CS 回放](https://web.archive.org/web/20240713000511id_/https://arxiv.org/list/cs/new)与[下一批公告](https://web.archive.org/web/20240715013713id_/https://arxiv.org/list/cs/new)。窗内回放三个分段均仍标 Friday, 12 July 2024。 | 已检查 | 只确认该窗没有常规 CS 公开批次，不排除其他渠道的独立发布。 |
| SRC-USENIX | [OSDI '24](https://www.usenix.org/conference/osdi24/technical-sessions)、[ATC '24](https://www.usenix.org/conference/atc24/technical-sessions)周五相关分场，按圣克拉拉时区定位；两个会议页均写明论文和全文论文集已自当地 07-10 向所有人开放。 | 已检查 | 未发现由本窗演讲触发的独立技术公开事件；不以会期或现在有媒体文件反推上传日。 |
| SRC-OPENREVIEW | [ICML 官方日期表](https://icml.cc/Conferences/2024/Dates)的近窗日期是 workshop 排期与海报元数据截止，而非论文公开批次；未打开投稿或审稿列表。 | 未触发 | 指定暂停单项不查看。 |
| 补检：[DataCite](https://api.datacite.org/dois) | [arXiv 登记方的本窗查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-12T16%3A00%3A00Z+TO+2024-07-13T15%3A59%3A59Z%5D&page%5Bsize%5D=1)，返回 `meta.total=0`。 | 已检查 | 只是登记旁证，不替代原榜，也不覆盖版本修订。 |

查询边界、原榜标记和代表性排除见[发现记录](../_sources/daily-20240714/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有本窗材料进入证据审阅或 Books。原榜仍显示 07-12 的新稿、跨列和修订，不能把抓取于 07-13 当成本日新批次；USENIX 的演讲排期与正式正文开放是不同事件，未对会议既有论文重新评分。

## 5. 缺口与下一步

以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言。只有恢复能覆盖本窗的目录，或有日期依据的具名原始发布，才定点重开相应表行。

- [Anthropic](https://www.anthropic.com/research)、[Google Research / DeepMind](https://research.google/pubs/)、[Meta FAIR](https://ai.meta.com/research/publications/)、[Z.ai](https://www.zhipuai.cn/zh/research)和 [MiniMax](https://www.minimax.io/blog)：未恢复带可核日界的 07-13 研究档。现有 Blog、产品日志或无当日日期切片的近窗回放不能替代。可接受覆盖该日的原始目录回放，或能定日并区分独立事件的作者正文／技术发布。
- [ByteDance Seed](https://seed.bytedance.com/en/public_papers)：缺能解释返回值差异的完整研究／技术 Blog 分页，或窗内具名原文；只对对应来源切片恢复。07-15 的产品台账条目属窗外，另按实际日期处理。
- 腾讯混元整源和不可分材料、指定 OpenReview `FDruZlKWUb` 按授权维持暂停，不绕行恢复；AI for Science 按 ROADMAP 暂缓。

## 6. 复核

复核者：主审（非 `jul14` 作者）

结论：通过

独立核对了前一自然日窗口、前后原榜、当窗回放以及 DataCite 登记界限。不同摘要的近窗回放是验证码，不是漏掉的公告批次；保留了其中不包含修订的元数据边界。检查 14 个日源停点，抽核机构频道迁移、Seed 游标与官方文档邻界；单列 USENIX 会场触发，复核正文在会前开放和演讲的日期分离，ICML 的 poster 元数据截止不当新的论文发布日期。没有候选、需要写的 Books 内容或可证的新增版本；外部未恢复切片未计零。V3、相对链接和 diff 范围/空白检查通过。
