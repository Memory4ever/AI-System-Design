# 2026-08-29 Daily：08-28 自然日补查证据

北京时间 2026-11-21 开始。冻结[原报告](baseline-before-supplement-20260829.md)的窗口、四项日期／评分／URL 和既有原证据；本次实际追的是 08-28 自然日，不回填滚动窗、不读取每周清单。按[初始查漏](DISCOVERY_20261121.md)选择具名高信号条目，标题／完整题摘先作贡献判断。没有把分类公告的全部条目送成重跑队列。首批由独立复核者校准 RLVR 三种融合对照、回访校准、会话权限补丁的窄采用边界，并用泰国创业公告校准业务排除。

## 日期页与精确身份

官方 [08-28 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-28) 查漏入口固定 `date`、只换项目的 12 个 `subject`；实际各段尾界见[初始查漏表](DISCOVERY_20261121.md#日期页边界)。日期依据是 New/Replacement 所属公告批次，不是论文页的提交日、HTML 链接指向的后来版本，也不补造公开时分。实际逐项按正本定位：

| 日期页位置 | 精确身份与本次用途 |
| --- | --- |
| [cs.CL New](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-28) | `2608.26374v1`、`26735v1`、`27409v1`、`27420v1`：控制生成长度、两种不同的后训练控制、三种融合对照。 |
| [cs.LG New](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-28) | `2608.26453v1`；`cs.DC` 交叉列不重计。 |
| [cs.AI New](https://arxiv.org/catchup?subject=cs.AI&date=2026-08-28) | `2608.26190v1`、`26983v1`：动作后果与补充证据选择。 |
| [cs.CV New](https://arxiv.org/catchup?subject=cs.CV&date=2026-08-28) | `2608.26872v1`、`27065v1`、`27328v1`、`27367v1`；`27367` 在 cs.AI 交叉列不重计。 |
| [cs.RO New](https://arxiv.org/catchup?subject=cs.RO&date=2026-08-28) | `2608.26239v1`、`27406v1`；后者在 cs.CV/cs.AI 交叉列不重计。 |

相邻 08-28、08-27、08-30 正文只用 exact ID／URL 检查归属；不回读其全体候选或以其它日期发现表代替当前 New。`25553` 是先前日报 v1 家族的本日重要修订；`25643` 前日 v1 是原归属线索，本次没有以同一内容再次加候选。示例未入选：OpenAI 同日泰国创业支持没有新的模型、训练或运行时技术合同；通用领域应用不是系统验证，不为无关项补查首发日。从安全主题只保留材料已披露的防护状态与限制，未追读或演绎触发、绕过、攻击或高风险双用方法。

### 六个 Replacement 信号

| 当前公告精确版本 | 原件证据与处置 |
| --- | --- |
| [2607.07050v5](https://arxiv.org/html/2607.07050v5) | 唯一公告对应修订为 v5（08-27 07:19:42Z 提交；v6 为 09-05）。§3.1、3.3–4、5.4/5.7、App B 增加冻结审计、配对假干预及跨模型对照，收窄对过度调用的归因。深入，仅本次修订增量，不重评。 |
| [2608.25553v2](https://arxiv.org/html/2608.25553v2) | v2 为 08-27 08:32:16Z；v3 08-28 16:13:37Z 晚于当天公告，不读入。本次的真实反证是旧 held-out 场景有时间矛盾，修正文案后前瞻登记并复跑；仍然是 oracle 指定保留核验槽，不是自动调度策略。深入。 |
| [2605.26678v2](https://arxiv.org/html/2605.26678v2) | v2 为 08-27 09:52:00Z。摘要未变，但正文 §3.2/3.4–5、App B 等新增 32B RULER、同保留条目效率与同 top-k 答案跨度证据、以及历史 attention 的 OOM 分账；不能因摘要相同排除。深入。 |
| [2608.25643v2](https://arxiv.org/html/2608.25643v2) | v2 为 08-27 06:20:00Z，v3 是 10-13。与 [v1](https://arxiv.org/html/2608.25643v1) 完整摘要及 112 段可提取正文／图注归一化逐项相同；无具体机制、勘误或评价变更信号。只关闭本次 Replacement，不冻结或取代前日首发判断。 |
| [2608.04893v2](https://arxiv.org/html/2608.04893v2) | v2 为 08-27 04:35:16Z。与 [v1](https://arxiv.org/html/2608.04893v1) 归一化的 127 段正文／图注相同；摘要差异为引号和强调排版。Ch82 的错配样例因果审计判断不变，本次无独立修订候选。 |
| [2606.08357v2](https://arxiv.org/html/2606.08357v2) | v2 为 08-27 08:53:04Z；对比原日报明确采用的 [v1 §3](https://arxiv.org/html/2606.08357v1#S3) 与 [v2 §3.4](https://arxiv.org/html/2606.08357v2#S3.SS4)：draft-space Looped Transformer 与无跨轮 BPTT 是对原有前轮 stop-gradient、末轮反传的命名与解释，不是新训练流程；v2 §4.2 的迭代图补充关闭 early-stop 的口径，不产生新的线上墙钟结论。复核受影响机制／评价，无独立修订候选；Ch24 原有段落保留。 |

全文 HTML 在 12 个 New 家族可取得；`26453` 的 HTML 404 后以[精确 PDF](https://arxiv.org/pdf/2608.26453v1) §2–5 恢复。题目、关键实验组与边界下沉报告 §4，不把摘要样本记录当深入读据。不需要执行作者程序，所有性能观察均为作者数据，未复现。

## 日频机构实际止点

| 来源 | 当日入口与停止边界 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,421 项中本窗 2 项：Cursor 原候选精确 URL 去重，另一项为泰国创业支持公告，缺主线技术差分。 |
| SRC-ANTHROPIC | [Research 日期切片](https://www.anthropic.com/research?hsLang=en) 临近日 08-26 / 08-31；Alignment Science 的 08-28 两个原家族精确去重。不把 Research curated 切片当完整历史日历。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条中发现 Omni 1.1；[原文](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash/)可见站点日 08-27、`datePublished=2026-08-27T16:00:00+00:00`（北京时间 08-28）。[Google Research RSS](https://research.google/blog/rss/) 临界 08-27 17:37Z Planetary Prediction Engine 转为北京时间 08-28，但属地球系统科学应用；另见 08-31 17:19Z TimesFM 3，不移入本日。以具名技术主题与精选切片为界。 |
| SRC-META-AI | [August Newsroom](https://about.fb.com/news/2026/08/) 可见 08-27/28 日期，不能替代 FAIR 技术历史，[FAIR 主页](https://ai.meta.com/research/)与官方域窄搜不提供可稳定翻页的 08-28 界面。没有认定本日 FAIR 零命中。 |
| SRC-QWEN | [官方英文模型目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)结构化 `extra.date` 唯一临近技术卡为 08-26 20:30 +08:00，不把正文旅行示例中的旧日期当发布；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)本窗精确 nightly `0.22.2-nightly.20260828.7357136dd1`（03:37:30.887Z，`27e3250147647e0eb805a7800df6957ce569eeb3`），前一发行 `0.22.2`（08-26 12:55:44.532Z，GitHub 发布 12:57:21Z）；只定位 standalone SDK 专用入口，不重审整个 nightly。 |
| SRC-DEEPSEEK | [官方 API 发布记录](https://api-docs.deepseek.com/updates/)可见八月 08-21、08-13 与九月记录；当前切片无具名 08-28 新机制，不宣称覆盖未披露制品。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)首页稀疏，公开机构博客可见的旧邻界为 07-31；[Kimi Code 官方日志](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html#v0-39-0-august-27-2026)将补丁放在 08-27 主版下，[npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)本补窗身份 `0.39.1` 精确发布 10:01:03.520Z，[精确 GitHub tag](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.39.1)发布 10:01:05Z，指向 `5efca0c3116743855c28426000073bfe34a4862f`；官方说明标出单会话状态，未运行。主版与补丁不合并首发日期。 |
| SRC-TENCENT-HUNYUAN | 保留既有官方动态 Research 停止边界，未重访、未换路径；原 `Hy4 preview` 保持独立。无本窗历史“全部”目录，不作覆盖或零命中判断。 |
| SRC-ZAI | [日期目录](https://www.zhipuai.cn/zh/research)可见 08-26 GLM-5.3-Flash 与素材的 08-27 `updatedAt`，后者不是发布；[release notes](https://docs.z.ai/release-notes/new-released)停于跨目标窗后最近 08-26 技术项。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)可读近界 08-26 / 08-31，逐级只看本日主线日期信号，不把精选目录扩成全年。 |
| SRC-BAIDU-ERNIE | [技术博客中文入口](https://ernie.baidu.com/blog/zh/)返回壳，官方域限定窗的定点结果未提供足以盘点的 08-28 日期截面；保留限定缺口。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)公开页面未给本窗可枚举的日期截面，官方域限定窗没有找回可定日正文；保留限定缺口。 |
| SRC-MINIMAX | [Research/Blog](https://www.minimax.io/blog)及 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)公开页面未给本日可枚举的日期截面；定点官方域补查仅作线索，保留限定缺口。 |

修订、来源缺口及外部保留项均可定点恢复；停止边界表示不支持本窗的正面采用或零命中断言，不是全网无遗漏。
