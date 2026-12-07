# Daily Research — 2025-01-02

**规范：** V3
**窗口：** 2025-01-01 ～ 2025-01-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:35:13+08:00

## 1. 结论

本窗没有确认入选的材料家族，证据审阅 0 项、Books 改动 0 项。能确定的是 arXiv 当天没有常规公告批次：北京时间 1 月 1 日的预期批次对应美东 12 月 31 日晚，而当时的官方日程将 12 月 31 日列为停发日。另有 6 条 OAI 元数据记录标为 1 月 1 日，这不是论文公开日期；其中两条相关 v1 的原始日期证据均落在北京时间 12 月 31 日。

机构来源只按下列实际可见范围作判断。没有入选不等于机构没有发文：个别历史目录未恢复，另有明确暂停范围。上述范围已通过独立复核。

## 2. 来源覆盖

[同日发现与排除依据](../_sources/daily-20250102/DISCOVERY.md)保留了实际查询、时间口径和停止点。只核本窗与项目主线相关的发布，不扫描每周来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)与[官方新闻 RSS](https://openai.com/news/rss.xml)；RSS 按 `pubDate` 取窗，邻项 12-27、01-14，本窗无行 | 已检查 | RSS 的未收录材料不在其覆盖内 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) HTML 中可提取的 `publishedOn`，相关窗口夹于 Building Effective Agents（12-19）与 Anthropic Economic Index（02-10）；未见本窗发布行 | 已检查 | 只及本次可提取的研究目录条目，不外推未在目录露出的材料 |
| SRC-GOOGLE-AI | [DeepMind News 第 8 页](https://deepmind.google/blog/page/8/)从 2025-02 越过 2025-01 至 2024-12；Google Research Blog [2024 首屏](https://research.google/blog/2024/)最新 12-20、[2025 第 9 页](https://research.google/blog/2025/?page=9)末项 01-16。两博客无本窗行；[Google Pubs](https://research.google/pubs/)目录未得到本窗的可核公开日切片 | 受阻 | 需当期 Google Research / DeepMind publication 清单或具名原始发布；用户暂停家族不查 |
| SRC-META-AI | [官方 Blog 第 11 页](https://ai.meta.com/blog/?page=11)末项 12-20、[第 12 页](https://ai.meta.com/blog/?page=12)首项 01-08；可见 Blog 段无本窗行；[Research Publications](https://ai.meta.com/research/publications/)没有得到日级历史条目 | 受阻 | 需当期研究论文目录或具名公开记录；不以 Blog 无条目替代论文目录 |
| SRC-QWEN | [官方 Blog 第 4 页](https://qwenlm.github.io/page/4/)至[第 5 页](https://qwenlm.github.io/page/5/)，相邻 01-14 与 12-25；此段无本窗帖子 | 已检查 | 只及该发布目录 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[官方变更记录](https://api-docs.deepseek.com/updates/)；V3 12-26 → R1 01-20 夹窗，V3 原始技术报告的 arXiv 日期另核 | 已检查 | 只及可见发布/版本记录和具名论文；V3 上线与论文不是一个事件 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog) 2024-09-02 → 2025-02-17 相邻，另核 [Mooncake 发布记录](https://github.com/kvcache-ai/Mooncake/releases)，最早可见 01-20 | 已检查 | 不由 GitHub release 空档推所有早期代码或未列研究无活动 |
| SRC-TENCENT-HUNYUAN | 用户此前明确暂停该来源；本窗不打开、不恢复、不计已检查 | 受阻 | 暂停限制，非零发布结论 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)到 `?page=2`，该页 `hasMore=false`、最早可见 2025-12-07；另核 [官方 Release Notes 入口](https://docs.z.ai/release-notes/new-released)和 [GLM-4 仓库](https://github.com/zai-org/GLM-4) | 受阻 | 现代目录及当前仓库入口不证明已覆盖 2025-01-01；需当日历史 Research 条目或具名原件 |
| SRC-BYTEDANCE-SEED | [Research 与论文目录](https://seed.bytedance.com/en/public_papers)官方 API 以 `x-tt-locale: US` 恢复。2024 年取降序首屏、2025 年取升序首屏：论文目录边界 12-19 → 01-14，博客目录边界 12-12 → 01-06，均无本窗行 | 已检查 | 限该地区公开目录，不外推所有渠道；目录日期不能代替论文首公开日期 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)当前可见段未及本窗；[千帆官方历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024-12、2025-01 两月逐日记录夹住本窗：12-31 → 01-02，无 01-01 条目 | 已检查 | 结论限历史模型/平台变更记录；不外推未列入千帆记录的研究 |
| SRC-XIAOMI-MIMO | [MiMo 官方目录](https://mimo.xiaomi.com/)及[公司披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)：首个开源 MiMo 推理模型为 2025-04，官方项目也晚于本窗 | 不适用 | 只指 MiMo 注册来源，不据此断言小米此前没有 AI 研究 |
| SRC-MINIMAX | [中](https://www.minimax.cn/blog)/[英](https://www.minimax.io/blog)官方 Blog、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与 [MiniMax-01 仓库](https://github.com/MiniMax-AI/MiniMax-01)；可见 MiniMax-01 开源 01-15，仓库创建 01-14 UTC | 受阻 | 可见目录没有夹住本窗；需当期 MiniMax 研究目录或具名首发，不以较晚的首个可见条目证明零发布 |
| SRC-ARXIV | [当期官方公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)明确美东 12-31 停发，涵盖分类共用的常规新稿、替换、撤回与交叉列表批次；DataCite 与 OAI 做有限交叉检查 | 已检查 | 无历史逐条公告快照；日程不证明平台外首发或无异步元数据改动；OAI 和 DOI 索引都不作公告全量证据 |

未发现应触发的新增会议批次、协议或独立版本事件；未启动按需来源扫描。明确暂停的 Google/OpenReview 具名家族未打开、未恢复，不计入任何来源覆盖或候选。

## 3. 候选与判断

当前 0 个确认入选家族；没有待评分的本窗项。原始日期排除与未核材料的区别见[同日记录](../_sources/daily-20250102/DISCOVERY.md)。不将 OAI 更新、目录收录时间或窗外发布列为候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

本窗没有可采用的候选证据、实验结论或 Books 改动。arXiv 停发和官网档案的日期边界只用于确定来源覆盖，不是模型或系统机制的证据。

## 5. 缺口与下一步

- 本窗终态保留项：Google Research / DeepMind Publications、Meta Publications、Z.ai Research、MiniMax 研究目录未恢复。取得覆盖 2025-01-01 的官方日期清单、同期可复核归档，或可确认具体身份和公开日期的作者/机构原件后，只定点重开对应来源行及其具名材料。这些缺口不用于正面证据、Books 或无遗漏断言。
- 已暂停：腾讯混元及明确暂停的 Google/OpenReview 家族，须用户解除限制后才定点重开，不使用替代入口补做。
- 窗外：DeepSeek-V3 技术报告 v1 的 arXiv 日期为 2024-12-30（BJT）；千帆 Qianfan-Agent-Speed-32K 官方记录指 2025-01-02 发布。两者都不因本次发现而移动至本窗。

## 6. 复核

复核者：`/root/jan02_independent`（非日报作者）。

结论：通过

独立核对本窗、全部 14 个每日来源行、实际触发情况与 0 项候选的处置。复查 arXiv 历史停发日程、DataCite 同窗总数和具名登记、OAI 的 6 个身份及无续页，确认 4 个范围外排除、2 个相关 v1 窗外排除；另核 ExpShield 精确版本日期及百度原始发布日期。复现 Seed 四组接口与停止边界，抽查 Meta、Anthropic、Qwen、DeepSeek、Z.ai、MiniMax 官方入口。未穷尽未恢复的当期目录，也未访问已暂停项；没有 Books 写入待验。V3 结构及 `git diff --check` 通过。
