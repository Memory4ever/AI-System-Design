# Daily Research — 2025-02-03

**规范：** V3
**窗口：** 2025-02-02 ～ 2025-02-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T13:33:43+08:00

## 1. 结论

没有确认在北京时间 2 月 2 日首次公开且达到准入门槛的材料，候选与证据审阅各 0 个家族，Books 无改动。近期线索中，OpenAI Deep Research 发布与 Google DeepMind 的 Decoding-based Regression 首版 arXiv 公告均落在北京时间 2 月 3 日；月历上的 `February 2` 不是它们落在本窗的证据。Moonshot 仓库有提交时间落窗的预览文档删减，但未说明模型或接口行为变了。

## 2. 来源覆盖

见[来源与筛选记录](../_sources/daily-20250203/screening.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)定点检查模型与 Agent 发布；[Deep Research 正文](https://openai.com/index/introducing-deep-research/)与[官方预告原始时间](https://cdn.syndication.twimg.com/tweet-result?id=1886149471249264675&lang=en&token=1)、[作者发布会](https://www.youtube.com/watch?v=YkCDVn3_wiw)交叉核对，为北京 02-03 | 已检查 | 同日预告与发布会只算发布边界证据；不据现站断言无其他发布 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [Claude API 变更档](https://platform.claude.com/docs/en/release-notes/overview#january-31-2025) Jan 31–Feb 10 段；[Java SDK v0.1.0](https://api.github.com/repos/anthropics/anthropic-sdk-java/releases/tags/v0.1.0)为北京 02-01，[Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers)署 02-03 | 已检查 | 只核邻近发布身份与日期，不将防护发布写入本窗 |
| SRC-GOOGLE-AI | [DeepMind 新闻第 8 页](https://deepmind.google/blog/page/8/)的模型切片、[Google Research](https://research.google/pubs/)和 [Decoding-based Regression 目录项](https://deepmind.google/research/publications/141785/)；论文正文只链接 arXiv，[当时 cs.AI 原榜](https://web.archive.org/web/20250203131144id_/https://arxiv.org/list/cs.AI/recent)确认为北京 02-03 的公告 | 已检查 | Google 目录不是逐日存档；用户排除的单一家族未获取原件或镜像 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/)仅核 Llama、FAIR 及安全治理方向；[Frontier AI 说明](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)原页 `article:published_time=2025-02-03T20:00:51+00:00`，为北京 02-04 | 已检查 | 现站没有可用的历史逐日切片，不作无遗漏断言 |
| SRC-QWEN | [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)、[Qwen2.5-Max](https://qwenlm.github.io/blog/qwen2.5-max/)核到 1 月下旬；[Model Studio](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models)目标期邻近条目含 02-03 的 `qwen-plus-2025-01-25`，定点比对版本后缀与档案日期 | 已检查 | 编号后缀不是上架日期；未定位本窗独立发布 |
| SRC-DEEPSEEK | [官方 API 变更档](https://api-docs.deepseek.com/updates/)的 R1 01-20 至 V3 03-24 段、[Janus 项目](https://github.com/deepseek-ai/Janus#news)及 R1 作者仓库目标窗提交查询 | 已检查 | 只核 R1 与 Janus 模型、接口和相关变更，未定位本窗技术事件 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)至 Kimi Latest 02-17 前一条，及 [Kimi k1.5 目标窗提交查询](https://api.github.com/repos/MoonshotAI/Kimi-k1.5/commits?since=2025-02-01T16%3A00%3A00Z&until=2025-02-02T15%3A59%3A59Z&per_page=100)一页，返回 [README 改动](https://github.com/MoonshotAI/Kimi-k1.5/commit/613e53d43769601d2b74304d138f7a1873e67f41) | 已检查 | 仅撤下预览申请与示例；没有后端、接口契约或停服证据 |
| SRC-TENCENT-HUNYUAN | 用户要求停查整源，未访问、重试或取镜像 | 受阻 | 不代表该来源无事件；见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)首屏止于 2025-12-09；以 [发布说明](https://docs.z.ai/release-notes/new-released)、[里程碑](https://www.zhipuai.cn/en/about)和 [GLM-4 Releases 一页](https://api.github.com/repos/THUDM/GLM-4/releases?per_page=100)定点查 GLM/AutoGLM 目标期 | 受阻 | 现站和里程碑不提供目标窗 Research 目录；只确认已查切片 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)只看语言、多模态、推理与 Agent，核 [官方模型表](https://seed.bytedance.com/en/seed_model_portfolio)的相邻里程碑 Doubao-1.5-pro 01-22、Seed1.5-VL 05-13 | 已检查 | 不扫描 AI for Science；模型表不是逐日论文目录，未定位本窗新增 |
| SRC-BAIDU-ERNIE | [文心研究入口](https://ernie.baidu.com/blog/zh/)与 [ERNIE Releases 一页](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)核 01–03 月；[一季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)确认 4.5/X1 为 3 月发布 | 已检查 | 现站不提供逐日历史；未定位本窗同类发布 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)与[作者仓库](https://api.github.com/repos/XiaomiMiMo/MiMo)的创建字段 `2025-04-26T09:31:17Z` | 不适用 | 该公开研究来源尚未建立，不外推其他小米业务 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)研究博客、[Agent 技术博客](https://agent.minimax.io/docs/techblog)及 MiniMax-01 作者仓库目标窗提交；核 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 01-15 与 [Image-01](https://www.minimax.io/news/image-01) 02-28 公告 | 已检查 | 目录不是目标日快照，未定位本窗技术事件 |
| SRC-ARXIV | [2025 年公告排程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)适用于约定 12 类；恢复的 [cs](https://web.archive.org/web/20250131225931id_/https://arxiv.org/list/cs/new) 与 [cs.CL](https://web.archive.org/web/20250201102801id_/https://arxiv.org/list/cs.CL/new) 都是前一 Friday 榜。下个正常公告为北京时间 02-03，本窗没有正常公告批次 | 已检查 | 日期边界不等于证明全球任何地方都无新论文；未拿旧榜或下一批次当本窗清单 |

未发生需要另起发现扫描的按需来源触发；未加载每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本窗候选。已核到的窗内文档改动不满足准入；两份有技术相关性的具名材料按其实际公开日移交，不列入本窗评分。

## 4. 证据与知识整合

无本窗候选需要证据审阅或 Books 处置。排除理由及日期原件见[筛选记录](../_sources/daily-20250203/screening.md#代表性排除与日期边界)。

## 5. 缺口与下一步

无剩余可执行的本窗证据恢复工作。本窗终态保留项不用于正面证据、Books 或无遗漏断言：腾讯混元整源及 Google/OpenReview `FDruZlKWUb` 单一家族依用户要求不再访问或请求材料；只有用户解除停查才定点重开。智谱仅核明定点档案与前后边界，不知当时 Research 目录的全部内容；取得落窗官方目录或具名同版发布后才定点重开对应事件。其余机构的检查范围及限制见 §2。

窗外：Deep Research、Decoding-based Regression v1 交由覆盖北京时间 02-03 的 Daily 独立作技术判断，不在本窗采纳。Anthropic 的防护发布属邻窗，Meta Frontier AI 的公开元数据属北京时间 02-04；两者均未在本窗审阅。

## 6. 复核

复核者：`/root`（非报告作者）

结论：通过

独立核对同期公告排程和旧榜日期头、OpenAI 主办方两条原始时间及 Google 目录指向的同一 v1（两份 arXiv 日期切片）、Moonshot 精确提交的单一 README 变化，以及 Anthropic、Meta 相邻日发布边界。具名排除不等于目录全量检验；修正用户暂停及智谱旧目录的状态，未将不可见范围写成零。无候选，不改 Books；V3 校验通过。
