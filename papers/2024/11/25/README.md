# Daily Research — 2024-11-25

**规范：** V3
**窗口：** 2024-11-24 ～ 2024-11-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:18:24+08:00

## 1. 结论

在已核验范围内，未确认新增的项目相关公开事件进入候选。北京时间 11 月 24 日（周日）没有 arXiv 例行公开批次；相邻原始公告夹住本窗。机构侧能核对的 RSS、目录和公告未给出可确认落窗的研究增量。候选 0 个家族，无证据审阅或 Books 改动；这不等于未恢复或暂停的历史渠道没有材料。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [官方 RSS](https://openai.com/news/rss.xml)，读取 pubDate 并换算北京时间；窗口被 11-21 与 12-04 夹住 | 已检查 | 仅对 feed 所覆盖的发布 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 补以 [11-22 官方 News 存档](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news) 和 [MCP 官方公告](https://www.anthropic.com/news/model-context-protocol) 的 11-25 发布日 | 已检查 | News 原件是可见公开目录，不是站点全部文章历史 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 11-22 → 11-26，[DeepMind News 第 8 页](https://deepmind.google/blog/page/8/) 到 2024 年 11 月，[Google Research 2024 Blog](https://research.google/blog/2024/) 11-21 → 11-25；Google Research 论文目录用官方站点有界补查 | 已检查 | Research Blog 夹点不等同 Publications 全量历史；另有一个用户暂停的材料家族，见 §5 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [AI Blog 第 13 页](https://ai.meta.com/blog/?page=13) 可见 11-13 → 12-06；[FAIR 官方专题发布](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/) 为 12-12；定点补查官方研究域 | 受阻 | 当前专题和站内索引不是当时逐日的 FAIR 出版目录；未见具体在窗线索 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 的目标日期夹在 11-15 和 11-28（均为 +08）；按 pubDate 核对 | 已检查 | 仅对 feed 所覆盖的发布 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/) 与 [API 更新日志](https://api-docs.deepseek.com/updates/)；用官方 [R1-Lite-Preview](https://www.deepseek.com/en/news/r1-lite-preview/) 11-20 和日志 12-10 夹界 | 已检查 | 更新日志不是所有研究活动的流水 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 的[功能发布记录](https://platform.kimi.com/blog/posts/changelog) 11-04 → 12-02；[MoonshotAI GitHub](https://github.com/MoonshotAI) 公开项目及有界日期补查 | 已检查 | 只覆盖官方平台日志和可见公开项目；GitHub 组织 API 未给出仓库创建历史 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停清单整源与不可独立拆分的同一材料家族；没有请求该源 | 受阻 | 这是用户暂停，不是访问失败或无命中；见 §5 |
| SRC-ZAI | 首查 [Research](https://www.zhipuai.cn/zh/research)，补 [官方里程碑](https://z.ai/company)、[发布说明](https://docs.z.ai/release-notes/new-released) 和 [GLM-Edge 官方库](https://github.com/zai-org/GLM-Edge)；里程碑有 11-15 与 12-20，当前发布入口未给 11-24 记录 | 受阻 | 里程碑不是逐日论文目录；未取得本窗 Research 历史页，未见具体在窗材料 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 的 2024 年 API 英文论文第一页（19 可见行）已越过窗口，最近 11-20 → 11-26（+08）；英文博客第 0、20 页，中文博客首屏越窗；另查[中文论文入口](https://seed.bytedance.com/zh/public_papers)与[团队仓库](https://github.com/ByteDance-Seed) | 受阻 | 中文论文请求返回总数但无可读论文行；不将英文结果或空响应当作中文目录零命中。[分页及转换](../_sources/daily-20241125/SOURCES.md#seed) |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)，以[千帆功能更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 实际 2024-11 小节夹界；11-22 的 API 项和 11-25 的 SDK 项均窗外 | 已检查 | API/SDK 日志不能代替未保留的历史技术文章目录 |
| SRC-XIAOMI-MIMO | [小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 将首个开源推理模型 MiMo 定在 2025 年 4 月，参见 [MiMo 项目](https://github.com/XiaomiMiMo/MiMo) | 不适用 | 本窗不向小米其他历史研究扩扫 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客、[Agent 研究目录](https://agent.minimax.io/docs/techblog) 和 [MiniMax-01 官方库](https://github.com/MiniMax-AI/MiniMax-01)；相关模型发布原件为 [Video-01](https://www.minimax.io/news/Video-01) 2024-08-31、[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 2025-01 | 受阻 | 当前博客未提供覆盖本窗的旧日逐日列表；项目及定点原始发布中未见本窗条目 |
| SRC-ARXIV | [2024 公告日程](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，并查 [11-22](https://web.archive.org/web/20241122025103id_/https://arxiv.org/list/cs/new)、[11-25](https://web.archive.org/web/20241125023439id_/https://arxiv.org/list/cs/new) 原榜页眉；本窗无例行批次。[北京时间换算与 DataCite 旁证](../_sources/daily-20241125/SOURCES.md#arxiv) | 已检查 | 不把提交日或 DOI 登记页当实际公告；不进入相邻批次题摘 |

未触发按需来源。没有扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

无入选材料，不作评分、证据采用或 Books 修改。代表性日期排除和历史覆盖限度见[来源记录](../_sources/daily-20241125/SOURCES.md)。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在列明的授权或原件实际变化后定点重开。
- 本窗保留项（用户暂停）：不恢复 SRC-TENCENT-HUNYUAN 及与之不可独立拆分的材料；Google/OpenReview 的指定材料 `FDruZlKWUb` 同样暂停，只保留已知标识，不补题名、正文、镜像或日期。恢复须有用户授权；届时只重开对应源或家族。其他独立 Google 原始入口仍检查。
- 本窗保留项（历史目录限度）：Meta/FAIR、智谱、MiniMax 的逐日目录和 Seed 的中文论文列表未能用当前索引覆盖本窗。没有具名在窗线索，不继续扩大查询。将来若取得可列出本窗日期的原始目录、具体条目的官方发布或等价历史快照，只重开受影响的来源和材料；在此之前不用于断言零漏检、正面证据或 Books。

窗外对照：[Anthropic MCP 公告](https://www.anthropic.com/news/model-context-protocol) 为官方 2024-11-25，不迁入本窗；本报告不另建周报或协议发布队列。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）。

结论：通过

核对美东周日公告换算为北京次日、11-22/11-25 原榜页眉，日期先判空、不扫描邻榜。作者记录的 DataCite 仅作旁证；回读原始 RSS、Seed 可见英中片/分页限制、百度 2024 年 11 月分段和 MCP 窗外来源。抽查三类边界：非本窗、授权暂停、历史索引缺日；均未处理成正面或零遗漏。可核范围无候选与书稿修改；V3 日期、格式和空白检查没有替代这些语义检查。
