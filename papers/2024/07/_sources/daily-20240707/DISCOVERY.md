# 2024-07-07 Daily：来源停点与初筛原件

本窗为北京时间 2024-07-06，自 UTC `2024-07-05T16:00:00Z` 至 `2024-07-06T16:00:00Z`（不含右端点）。检查时间见[日报](../../07/README.md)。本记录只保存当窗必查主题和实际触发的具名材料；不加载邻日的主题候选、每周来源或会议全部材料。本仓 ROADMAP 暂缓的 AI for Science、暂停的腾讯混元整源与不可分材料、指定 OpenReview 单项不查询、无镜像替代。

## arXiv 公告检查

- [2024 年原规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/b9ecc5e9cce6a2e1c4ad0044dc0384422b284ef5/source/help/availability.md)规定美东周五/周六不发常规公告，2024-07-04 美东假期也停发。以 EDT（UTC−4）折算，本窗包含美东周五 20:00 的候选发布时间，而周五没有批次。下一常规发布为美东周日 20:00，北京时间周一 08:00。
- [Wayback 当窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240706&to=20240706&filter=statuscode%3A200&output=json)按 `20240706` UTC 录有原站回放，核 [12:09:38Z 样本](https://web.archive.org/web/20240706120938id_/https://arxiv.org/list/cs/new)的原页 New/Cross/Replacement，均为 07-04 批次，与[前榜](https://web.archive.org/web/20240704015357id_/https://arxiv.org/list/cs/new)一致（406/41/269）；[后榜](https://web.archive.org/web/20240708042014id_/https://arxiv.org/list/cs/new)明确改为 07-08（630/93/415）。只核榜头和更新边界，不能把档案抓取日期当作条目公开日期。来源分类包含模型与训练（CL/LG/AI）、分布式与 GPU 系统（DC/AR/PL/OS/PF）、多模态与机器人（CV/RO）、检索与 Agent（IR/MA）；这些入口同属无常规 CS 批次，不生成别日宽列表待办。
- [DataCite 本窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-05T16%3A00%3A00Z+TO+2024-07-06T16%3A00%3A00Z%7D&page%5Bsize%5D=1) `meta.total=0`；[07-08 有公告的 UTC 日前 16 小时对照](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-07-08T00%3A00%3A00Z+TO+2024-07-08T15%3A59%3A59Z%5D&page%5Bsize%5D=1) `meta.total=1378`。只作同一 arXiv 登记端点的方向性检查，不把登记量或未更新批次视为跨平台公开事件数。

## 机构查询与停止边界

| 切片 | 查询/读到的位置 | 当窗结果与边界 |
| --- | --- | --- |
| OpenAI / Qwen | [OpenAI RSS](https://openai.com/news/rss.xml)：1435 条，日期 2026-12-02 至 2015-12-11（BJT），窗前最后有关为 CriticGPT `2024-06-27T10:00:00Z`，窗后首条为 07-10 `06:30Z`。[Qwen RSS](https://qwenlm.github.io/blog/index.xml)：44 条，2025-09-23 至 2022-12-24，窗两侧 Qwen2 06-07 与 Qwen2-Math 08-08 均为 `00:00:00+08:00`。 | 只对两条机构可见订阅面报告 0 当窗条目；不是全网没有相关研究。 |
| Anthropic | Research 与官方域日期查询 `after:2024-07-04 before:2024-07-09` 限模型、Agent、训练、评估；核[独立评估资助](https://www.anthropic.com/news/a-new-initiative-for-developing-third-party-model-evaluations)作者页日期 07-01。 | 无窗内具名原文；未恢复 Research 的 07-06 历史切片。 |
| Google / Meta | 两个 Google 官方域与 Meta 官方域分别用上面日期边界，限语言/多模态、模型训练与推理系统；[Google July Blog](https://research.google/blog/2024/07/)读至最早的 07-09；Meta [Blog p9](https://ai.meta.com/blog/?page=9)按可见 06-20 → 07-23 相邻段停止，[3D Gen](https://ai.meta.com/research/publications/meta-3d-gen/)作者日为 07-02。 | 没有恢复两端机构研究出版物的完整 07-06 日期切片，未将 Blog 与论文档合并归零。 |
| DeepSeek / Moonshot | [DeepSeek](https://api-docs.deepseek.com/updates/)看到 `date-2024-06-28` 后下一更新为 `date-2024-07-24`；[Kimi](https://platform.kimi.com/blog/posts/changelog)看到 2024-07-01 → 07-10；具名项目锚见日报 §2。 | 无相应产品日志之当窗版本；不把 Kimi 缓存公测当成已延期的机制首公开。 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)现存页、开发者 release notes、官方域查询 `CodeGeeX4 / GLM / WAIC + 2024-07-06`。作者 07-10 回顾明确是 07-05 会上发布。 | 保留 07-06 研究日期档断口，不把同一系列后续模型卡日期迁入。 |
| Seed | [年度 Paper](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)与同路径 [Blog](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，参数 `publish_year=2024&count=20&order_desc=true`，header `x-tt-locale` 为 US / CN，按下表核至结束并按毫秒 `PublishDate` 转 BJT。补火山引擎官方域搜 WAIC、豆包语音／多模态及[模型年度台账](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)；Seed 返回的临近技术论文为 07-10 的 Seed-ASR／LLaVA-NeXT-Interleave／IDA-VLM，均非 07-06。 | 已返回项 0 条目落窗，返回数短于总数；有界产品查询未找出具名首发，不消除机构目录外部保留项。 |
| ERNIE / MiniMax | [千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)定点到 07-04、07-08，核[百度智能云 WAIC 回顾](https://cloud.baidu.com/news/news_bcd448b8-4739-47a4-8429-ab06eb40ba53)的 07-05 事件；MiniMax [News page=9](https://www.minimax.cn/api/news?page=9&locale=zh) `hasMore=false` 且被迁入的展台帖 `publishDate=2024-10-30T04:05:35.221Z`，正文只预告展台、交流和 07-04 论坛。 | 百度具名产品证据已定年日。MiniMax 迁入日期既不是 WAIC 发布日，也不能把展台当天算技术发布；现存 Tech 目录不足以覆盖 07-06。 |

| Seed 队列 | 页标实际返回数（到 `has_more=false`） | 声明总数 |
| --- | --- | ---: |
| Paper US | 0→19 项，20→18 项，40→10 项 | 52 |
| Paper CN | 0→0 项，20→0 项，40→0 项 | 52 |
| Blog US | 0→2 项，20→0 项 | 31 |
| Blog CN | 0→2 项，20→0 项，40→0 项 | 43 |

## WAIC 具名处置与日期控制

| 身份 / 原始入口 | 准入或排除理由 |
| --- | --- |
| [Kolors 首期 README](https://github.com/Kwai-Kolors/Kolors/blob/b01bb18aad098edb77ba73062da7ba8963e167b3/README.md) | 07-06 模型工件发行入选；[快手复盘](https://ir.kuaishou.com/zh-hans/news-releases/news-release-details/kuaishoudamoxingshoucijitiliangxiang)回指当天；[PDF 文件历史](https://github.com/Kwai-Kolors/Kolors/commits/master/imgs/Kolors_paper.pdf)显示 `bd9bfff…` 的原始时区是 `2024-07-05T23:33:35+08:00`，不凭 Git 写入认定公开日期；[权重提交接口](https://huggingface.co/api/models/Kwai-Kolors/Kolors/commits/main?limit=50)的首个权重目录与后续同日两个精度的工件修补都在本窗。模型登记的 `createdAt` 为 06-05，不能替代文件提交或发行记录。原始 README 07-03 的榜单不是模型发行。 |
| [可灵网页与视频功能](https://ir.kuaishou.com/zh-hans/news-releases/news-release-details/kuaishoudamoxingshoucijitiliangxiang) | 当窗产品事件。公开首尾帧／镜头控制、时长与网页上线，没有可确定的模型、时序控制或推理系统机制增量；不从随后技术报告倒推此批次，不和 Kolors 合并。 |
| [CodeGeeX4 WAIC 回顾](https://www.zhipuai.cn/en/news/108) | 07-05 论坛发布，而该回顾网页 07-10；本窗两日期均不落窗，跳至实际发行所属日，不和本日报的 GLM 文本编码器复用混为一项。 |
| [OpenBMB 的 MiniCPM-S-1B Changelog](https://github.com/OpenBMB/MiniCPM#-changelog) | 作者列 07-05；[精确链接模型的文件历史](https://huggingface.co/openbmb/MiniCPM-S-1B-sft/commits/main)在 07-05 北京时间的近邻仅见既有模型卡更新，没有 07-06 新权重记录。报道/展会再曝光不移日。 |
| [InternLM2.5](https://www.shlab.org.cn/news/5443966) | 上海 AI 实验室 07-08 发布的回指文字将实际 WAIC 技术展示定在 07-04，不把大会闭幕或回顾发文作为技术首公开。 |
| [WAIC 上海闭幕公报](https://www.shanghai.gov.cn/nw4411/20240707/b9d4b6c1c39740f2b2cedc6b84c02672.html) | 只定位 07-06 大会结束，不以展品、项目签约或全年聚合数据作为机制披露，也不据此声称大会技术发行全集已恢复。 |
