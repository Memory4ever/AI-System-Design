# Daily Research — 2023-06-11

**规范：** V3
**窗口：** 2023-06-10 ～ 2023-06-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T16:23:26+08:00

## 1. 结论

本窗未确认新候选，无 Books 改动。窗内回放的 arXiv 公告仍为 6 月 9 日批次，窗后对照确实更换；不靠周末推定零公告。Meta 的具日书目指向此前已公开的同核心论文，不二次收录。独立复核通过；§5 的外部缺档不认作零发布或完整覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,481 项日期字段筛窗为 0；[最邻近 Research 回放](https://web.archive.org/web/20230609143904id_/https://openai.com/research)里的具日条目为 05-31 等；[06-13 API 发布](https://openai.com/index/function-calling-and-other-api-updates/)为窗外。 | 已检查 | 限实际恢复的公开 RSS 和 Research 页，不证明全部历史。 |
| SRC-ANTHROPIC | [旧 News 原始档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)里 06-10 在 05-24 和 06-13 条目之间；近窗 Research 前后回放一致，最新可见带日期记录为 05-24。 | 已检查 | 限所查档与实际可列日期，不外推全部原件。 |
| SRC-GOOGLE-AI | [月度 Blog](https://research.google/blog/2023/06/)的相邻卡为 06-09/06-13；[同期 Publications 索引](https://web.archive.org/web/20230610033429id_/https://research.google/pubs/)的实际后端仅支持出版年；[旧 DeepMind 博客](https://web.archive.org/web/20230609104558id_/https://www.deepmind.com/blog)查相邻原帖。 | 受阻 | 博客与学术书目不是同一覆盖，缺能划定本日首公开的书目或作者原件。 |
| SRC-META-AI | [同期 Research 门户](https://web.archive.org/web/20230609225724id_/https://ai.facebook.com/research/)为选编；[06-10 多语扩展卡](https://ai.meta.com/research/publications/efficiently-upgrading-multilingual-machine-translation-models-to-support-more-languages/)与 5 月 EACL 同核心，去重。 | 受阻 | 具名原件可处置，缺完整日级 FAIR 历史界，见 §5。 |
| SRC-QWEN | [作者模型历程](https://qwenlm.github.io/blog/qwen/)与目标窗的作者仓默认分支提交查询均不产生本日技术发布。 | 受阻 | 开源版本晚于本窗，旧研究目录未恢复，不判零命中。 |
| SRC-DEEPSEEK | [官方 Research](https://www.deepseek.com/)旧站精确归档键无命中；DeepSeek-Coder 作者仓默认分支请求正常空。 | 受阻 | 仅限该切片，待同期具日作者原件或官方目录。 |
| SRC-MOONSHOT | [官网](https://www.moonshot.cn/)现行 Research 入口，平台博客目标日旧归档键无命中；Kimi-K2 默认分支正常空。 | 受阻 | 不以现代项目日期推断机构历史覆盖。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查任何入口或备用来源。 | 受阻 | 仅在解除暂停后定点恢复该窗。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)精确档案键无命中；ChatGLM-6B 默认分支日期过滤正常空。 | 受阻 | 缺同期 Research 目录或带日期的新制品事件；提交时钟不证明首公开。 |
| SRC-BYTEDANCE-SEED | 英文论文两页共 10+1，中文论文及两语博客年查询均为 0；旧 `total=12` 仍返回同序 11 个 ID，无续页。 | 受阻 | 一个未识别的旧条目不能归窗或当零；重开需具名同期原件。 |
| SRC-BAIDU-ERNIE | [中文技术博客](https://ernie.baidu.com/blog/zh/)精确档案键无命中，ERNIE 作者仓默认分支日期过滤正常空。 | 受阻 | 默认分支不能覆盖早期技术文档和其他公开路径。 |
| SRC-XIAOMI-MIMO | [公司一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)记首个开放 MiMo 推理模型为 2025-04。 | 不适用 | 仅指注册 MiMo 模型线。 |
| SRC-MINIMAX | [官方披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)早期 Talkie 按月列，技术 Blog 精确档案键无窗，MiniMax-01 默认分支正常空。 | 受阻 | 缺可定日官方研究目录或技术原件，不把月份赋给 06-10。 |
| SRC-ARXIV | [三个 06-09 旧榜留存、窗后新榜正对照及 DataCite](../_sources/daily-20230611/DISCOVERY.md#同期公告)。 | 已检查 | 只判目标窗有据的公告状态，不提供全球首发保证。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗未确认候选。具名排除：Meta 多语模型扩容书目并无在先 [EACL 正文](https://aclanthology.org/2023.eacl-main.111/)之外的新材料；站内卡片日期不能代替论文首公开。

## 4. 证据与知识整合

未取得归窗的新机制或修订证据，无 Books 改动。本窗的空候选表不代表该时间段没有任意 AI 活动，也不覆盖无法恢复的机构分支。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- Google/DeepMind Publications 的同期索引只到年份，Meta FAIR 旧页只有选编。需可日期裁切的当期发布目录或带可核时区的实际原件，分别重开各自 §2 行；不由博客或旧论文卡推出无遗漏。
- Qwen、DeepSeek、Moonshot、Z.ai、百度、MiniMax 只取得局部当前入口或默认分支数据，缺可定日原件。仅在可枚举的同期官方档或归窗的具名精确作者发布取得时，按[逐源查询与停点](../_sources/daily-20230611/DISCOVERY.md#机构来源)单源重开；不再重跑已有效的空切片。
- Seed 现行和旧档实际所列同为 11 个，旧档另报 `total=12` 但无续页；只有第十二条身份和能够绑定首公开的原件能恢复该项，不把这条差额推为 06-10 发布。
- 腾讯混元仅在用户明确解除暂停后恢复本窗，不经其它途径补查。

## 6. 复核

复核者：Bohr（非报告或来源记录作者）
结论：通过

[独立复核](../_sources/daily-20230611/INDEPENDENT_REVIEW.md)抽核实际公告三种档案内容、目标/相邻注册窗、Meta 与 EACL 的同一材料、独立分页和外部保留范围。无候选或应写 Books 事项。V3 校验只覆盖结构和一致性。
