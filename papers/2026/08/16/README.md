# Daily Research — 2026-08-16

**规范：** V3
**窗口：** 2026-08-15T09:00:00+08:00 ～ 2026-08-16T09:00:00+08:00
**窗口说明：** 用户于 2026-11-21 授权仅补既有日报的来源遗漏；保留原滚动窗口及原证据，新增按北京时间前一自然日归档。
**补充窗口：** 2026-08-15 ～ 2026-08-15
**冻结候选日期：** [补查前原稿](../_sources/daily-20260816/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:35:17+08:00

## 1. 结论

原滚动窗的候选为 0。新增的 08-15 北京时间自然日检查中，已查证的材料未产生新候选：arXiv 无常规公告批次，登记批次对照也未显示例外；具名的机构发布和版本线索落在窗外。补窗新增候选、证据审阅和 Books 改动各 0，不对未复原的目录作无遗漏断言。

## 2. 来源覆盖

[补窗原件与日期切片](../_sources/daily-20260816/SUPPLEMENT_20261121.md)记录 14 个每日来源的实际入口、停止位置、日期信号与局限。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 的 1,421 条按发布字段核 BJT；目标日 0，前后可见技术公告落在其他日期 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research Publications](https://www.anthropic.com/research?hsLang=en)日期段跨 08-18 科学应用至 08-13 Multiagent、08-12 就业及 08-10 数学；未见 08-15 新项 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind [News 第 2 页](https://deepmind.google/blog/page/2/)的 7 张 8 月卡回原文；[Research RSS](https://research.google/blog/rss/)100 条跨 08-12、08-17。均无窗内项目；[Publications](https://research.google/pubs/?year=2026)按主线定点补检，不以年份字段推日 | 已检查 | 无 |
| SRC-META-AI | [Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication)第 2、3 页可见 09-06、08-04 两侧，列表并非全时序；[Newsroom 8 月档](https://about.fb.com/news/2026/08/)两页 13 条按 published 字段核验，无当日项 | 已检查 | 无 |
| SRC-QWEN | [作者英文文章 JSON](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)41 条目标日 0；Qwen3.8 仓日志、版本发布和 27B FP8 制品历次公开记录定点核对，08-12 与 08-14 事件不重列 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)08-13 GA → 08-21 Vision，作者制品同查；08-16 UTC 价格生效不是新公告，也不落 08-15 BJT | 已检查 | 无 |
| SRC-MOONSHOT | [Kimi Research](https://www.kimi.com/blog/)07-16 → 10-24；开放平台 changelog、[CLI Releases](https://github.com/MoonshotAI/kimi-cli/releases)第 1 页 1.49.0 → 1.50.0、作者模型条目均无目标日新事件 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 维持原动态目录的平台停止；未复访或换入口。仅查独立的官方普通项目 release，Image 3.0、3D 2.1、T1 未见发布记录 | 受阻 | 缺合法的同日 Research“全部”目录或其原始归档 |
| SRC-ZAI | Research 15 条文章字段与[API 发布记录](https://docs.z.ai/release-notes/new-released)夹界；GLM-5.3 官方文章为 08-14 14:00 BJT，8/17 附件与 8/18 API 不误作本日首发 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers)日期切片 08-12 → 08-18；Research 可见卡、VeOmni/Seed 模型仓 release 与作者权重无同日材料 | 受阻 | Blog 独立入口仅返回壳层，未获得目标日独立历史目录 |
| SRC-BAIDU-ERNIE | [Research](https://ernie.baidu.com/research/)可见目录由 11 月到 5 月附近；ERNIE Releases 及 39 条作者制品记录无当日发布线索 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)可见论文到 06-29、15 张重点博客卡及可访问单篇；MiMo release 与作者制品记录无当日发布线索 | 受阻 | 无可定位到每日的历史 Blog 发布索引，当前卡片不足以关闭此段 |
| SRC-MINIMAX | [中英文 Research/Blog](https://www.minimax.io/blog)及 repo/model 版本定点检查，Music 3.0 仍是 08-13 既有事件；Agent Tech Blog 可见 11-17 至 09-19 | 受阻 | Agent 技术博客可见历史停于 09-19，未复原 08-15 对应切片 |
| SRC-ARXIV | [官方美东日程](https://info.arxiv.org/help/availability.html#announcement-schedule)指向 BJT 08-15 无常规批次；DataCite 08-14/15/17 为 1,242 / 0 / 988 条，前后批次有精确 DOI 正对照 | 已检查 | 无；只覆盖该日常规批次和注册可见例外，不外推到索引外或非 v1 |

没有新的按需来源触发；未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

原窗口无候选；补窗无新增候选。具名窗外材料和排除理由见[本日记录](../_sources/daily-20260816/SUPPLEMENT_20261121.md)。

## 4. 证据与知识整合

无候选，不需要 Books 修改。旧日报中的 `2608.14967`、`2608.14992`、`2608.15001`、`2608.15347`、`2608.15383` 等身份均按首次公告回拨到 8 月 18 日，不以旧 submitted/updated 字段维持错误归属。

补窗对上述五个已列 arXiv DOI 定点复算：唯一 v1 提交对应的最早常规批次为 08-18 08:00 BJT，登记最晚界也在 08-18。没有为验证日期而筛查整个周末提交积压。机构侧同样区分正文公开、附件更新时间、服务开放和费用生效，不为重复或窗外事件另打分。本次无新增证据命题要采用，不改变 ROADMAP 或 Books。

## 5. 缺口与下一步

**本窗外部保留：** 终态保留项不用于正面证据、Books 或无遗漏断言。

- 腾讯混元缺本日 Research“全部”目录原件。仅在已有合法留存快照或平台明确允许的同日原始材料到达时，定点重开该来源；保留停止限制。
- Seed 独立 Blog、MiMo 历史 Blog 与 MiniMax Agent Tech Blog 的目标日完整目录未恢复。可见目录及普通 release 不替代缺段。若收到带同日日期的官方条目、注明范围的目录原件或明确指向本日的新发布信号，只重开对应位置；无具名的必要正文待读。

**定点重开条件：** 取得上述具名官方材料后，仅重开对应来源和真实归属日。无本窗普通可执行待办。

窗外线索 [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) 的官方字段折合 08-14 北京时间，交 08-15 日报定点判断，不在本日报计数。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

重放登记接口的目标日与前后正对照（1,242／0／988），与官方美东日程、旧五个精确身份的隔日归属相互校验；空窗只支持常规批次及可见例外边界。独立复算 OpenAI 官方 RSS 的日期过滤并复核 Qwen 英文发布记录、Meta 官方列表的非全时序限制、Gemini 与具名邻日发布的日期和排除理由。检查 14 个规定来源的实际入口、结果与目录缺段，不以代表性排除或无新增外推全部来源无遗漏。原证据冻结；补窗候选、评分、Books 更新均为零。V3、链接与限定差异检查通过。原报告的 09:00 窗验收另保存在[冻结原稿](../_sources/daily-20260816/baseline-before-supplement-20261121.md#6-复核)，不替代此终审。
