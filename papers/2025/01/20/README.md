# Daily Research — 2025-01-20

**规范：** V3
**窗口：** 2025-01-19 ～ 2025-01-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:40:29+08:00

## 1. 结论

在可复查的本窗范围内，未确认有材料同时满足公开日与贡献门槛。本窗候选 0 个、全文证据审阅 0 个，Books 无改动。DeepSeek-R1、Kimi k1.5、UI-TARS 和 MiniMax-01 是技术上相关的邻日材料；这里的排除是日期判断，不是贡献判断。Kimi k1.5 和 UI-TARS 的 GitHub 建仓时间虽然落在本窗，但不是发布证据。

arXiv 当年例行周日公告换算为北京时间 **1 月 20 日**；1 月 19 日的 DataCite 登记检索为空，邻批阳性对照正常。这个组合说明不能把周日批次移入本窗，不证明本日历史公告完整可查。另有未恢复的机构历史档与用户明确排除的来源，均不支持无遗漏判断。

## 2. 来源覆盖

实际查询、分页/停止点、原始字段、对照样本和去重见 [发现与筛选记录](../_sources/daily-20250120/DISCOVERY.md)。仅查 14 个每日来源和具名触发，不扫 Weekly 来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Newsroom](https://openai.com/news/research/) 首屏及 1/18–1/21 左右的模型/Agent 日期补检；止于官方 1/14 Tasks 与 1/23 Operator 锚点，均窗外。 | 受阻 | 当前目录没有可供复核的 1/19 Research 历史切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 日期定位和 [Engineering 研究过滤档](https://www.anthropic.com/engineering?type=research) 1/6–3/20 相邻条目；1/6 SWE-bench 评价窗外。 | 受阻 | 工程过滤档不等于目标日完整 Research 存档。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 1/17 与 1/22 相关标题间、[Google Research Blog 1 月档](https://research.google/blog/2025/01/) 1/23、1/22、1/16 至月档尾，以及 [Research Pubs](https://research.google/pubs/) 有界主题查询。未打开用户排除的家族。 | 受阻 | 已读目录切片未见本日条目；Research Pubs 确切历史日档未恢复；指定家族不在范围内。 |
| SRC-META-AI | [Meta Blog 第 12 页](https://ai.meta.com/blog/?page=12) 查 1/14、1/16 至 1/22、1/23，前翻第 11 页止于 12/20。BrightHeart 是既有 DINOv2 的领域应用且标 1/23。 | 已检查 | 无；此判断限于已读取的官方归档。 |
| SRC-QWEN | [Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 1/21 与 1/14 相邻卡片跨过本日；第 5 页始于 12/25，停止。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [官网 R1](https://deepseek.com/en/news/deepseek-r1/) 与 [API 更新日志](https://api-docs.deepseek.com/zh-cn/updates/) 同为 1/20；1/15 App 是既有 V3 产品入口。 | 已检查 | 无。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 与 [官方研究档](https://www.kimi.com/blog/) 查到 Kimi k1.5 研究条目 1/20；定点核作者仓元数据及 `2501.12599v1` 公告日期，均无 1/19 发布证据。 | 已检查 | 无；不以当前可访问仓库回推当时可见性。 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整源；没有访问、查询、重试或替代入口。 | 受阻 | 授权边界，不是零命中，不作恢复待办。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 目录查 2025/01，结合 [发布说明](https://docs.z.ai/release-notes/new-released) 和 [官方仓](https://github.com/zai-org) 当前索引；未定位到本日 GLM 事件。 | 受阻 | 1/19 的旧研究/发布目录未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 当前页与 1 月定点排查；[UI-TARS 作者页](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 1/21、Seed Edge 1/23；arXiv 公开日与建仓时间另判。 | 受阻 | 两条邻日身份已定，1/19 论文/博客历史切片未恢复。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/posts/)、[论文目录](https://ernie.baidu.com/blog/zh/publication/) 与 [作者仓](https://github.com/PaddlePaddle/ERNIE) 重点看模型及训练推理；定位到 6 月 ERNIE 4.5 技术披露而非 1 月事件。 | 受阻 | 早期技术发布目录没有可定位的 1/19 记录。 |
| SRC-XIAOMI-MIMO | [首代项目](https://github.com/XiaomiMiMo/MiMo) 和 [小米季报第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 相核：首个 MiMo 开源推理模型 2025 年 4 月开始。 | 不适用 | 目标日早于该来源的公开 MiMo 项目。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[官方 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 1/15 查看；定点到作者仓与 Agent 技术博客重定向，未发现本日发布。 | 受阻 | 可见条目不是 1/19 历史全档；旧 Agent 技术入口已重定向。 |
| SRC-ARXIV | 12 分类的 ROADMAP 主题 API（403）；代表类官方日历路径 400，代表档案索引无快照。[当年公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 和 DataCite UTC 当窗登记 0，邻批阳性对照分别为 737 和 603 条登记、各取少量头部记录核对。 | 受阻 | 没有当年目标日官方公告切片；提交时间、空登记、邻批记录不等同于发布日期或无遗漏。 |
| SRC-OPENREVIEW | [ICLR 2025 官方时间表](https://iclr.cc/Conferences/2025/Dates) 显示通知为 1/22 AoE，不是 1/19 批次。未访 OpenReview 目录或论坛。 | 未触发 | 指定家族明确排除，也不作为恢复待办。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

## 4. 证据与知识整合

没有可归属本窗的候选，不写入 Books。日期判定只用于候选归属：[Moonshot 官方研究博客](https://www.kimi.com/blog/) 将 Kimi k1.5 列在 1/20，[Seed 官方论文页](https://seed.bytedance.com/en/public_papers/ui-tars-pioneering-automated-gui-interaction-with-native-agents) 将 UI-TARS 列在 1/21；同族 arXiv v1 公告包络分别是北京时间 1/23、1/22，不能替换作者站披露日期。同样，建仓、提交和当前可见性都不能反推论文正文或模型当时已公开。

arXiv 日期方法经四个具名记录复算：同 DOI 的 `arxiv.content` / `findable` 登记可作上界，精确 v1 提交按当年日程折算下界；例如后侧对照 [2501.10088](https://api.datacite.org/dois/10.48550/arxiv.2501.10088) 的 UTC 包络 `[2025-01-20T01:00:00Z, 2025-01-20T02:33:31.000Z]` 完全落在北京时间 1/20。这里证明的是该样本公告归属与目标窗口不相交，不是所有论文的首次公开都由该机制决定。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言，也不支持性能或安全保证。只有取得相应材料才定点重开：

- **arXiv 2025-01-19 公告切片。** 需要当年官方按日公告、可验证原始快照，或具名精确 arXiv ID + 同一 DOI 登记与独立公告原件，可确定确落北京时间 1/19；只有提交日期或空注册结果不够。仅从 [arXiv 查询与边界](../_sources/daily-20250120/DISCOVERY.md#arxiv-当年规则与有界检索) 对本窗相关主题或该 ID 重开，不重扫月目录。
- **OpenAI、Anthropic、Google Research Pubs。** [OpenAI Research Newsroom](https://openai.com/news/research/)、[Anthropic Research](https://www.anthropic.com/research)、[Google Research Pubs](https://research.google/pubs/) 缺目标日精确历史切片，已恢复的发布锚或其他过滤目录不能证明它们在该日无条目。可接受这些官方目录的 1/19 存档，或带当日日期和可读技术正文的作者原始发布；仅在 [机构记录对应行](../_sources/daily-20250120/DISCOVERY.md#机构来源查询与止点) 定点校准，Google 仍排除指定家族。
- **Z.ai、ByteDance Seed、Baidu ERNIE、MiniMax。** 同一记录的四个来源行分别保留了 [智谱旧研究目录](https://www.zhipuai.cn/zh/research)、[Seed 论文目录](https://seed.bytedance.com/en/public_papers)、[ERNIE 中文技术目录](https://ernie.baidu.com/blog/zh/posts/) 和 [MiniMax 技术博客](https://www.minimax.io/blog) 的止点。需要各自的 1/19 官方目录或对应的可核日期+正文；现有首页、相邻披露或仓库活动不能补这个缺口。仅重开实际收到证据的来源。
- **用户范围排除。** 腾讯混元整源与指定的 Google/OpenReview 家族不查、不重试、不换入口，与外部取证缺口不同；不请求补料或自动重开。

**不属于本窗：** MiniMax-01（1/15），DeepSeek-R1 与 Kimi k1.5（1/20），UI-TARS（作者页 1/21，arXiv v1 1/22）按实日保留为发现线索，不在本日延伸审阅。若以后取得证据证明某个同族正文确于本窗先行公开，仅重开该家族。

## 6. 复核

复核者：`/root`（独立于本日作者 `/root/jan20_author`）
结论：通过

独立复算北京时间自然日、窗内登记两段 `0/0`、邻批阳性样本和当年周日公告换算，检查 14 个每日入口的停止位置及唯一具名会议触发。回抽 DeepSeek-R1、Kimi k1.5、UI-TARS、MiniMax-01 的官方日期/版本以及 Seed Edge、Meta 应用的范围与归属；不以建仓或普通 commit 当公开。未发现可核验当窗入选项，无 Books 写入；未恢复的历史日档和授权排除均不是覆盖通过。V3 机器校验通过，仅作结构检查。
