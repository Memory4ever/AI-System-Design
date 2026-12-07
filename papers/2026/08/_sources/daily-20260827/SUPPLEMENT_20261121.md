# 2026-08-27 Daily：08-26 增量补查依据

执行：2026-11-21 20:42 起（Asia/Shanghai）。只补北京时间 08-26 自然日；[补查前档案](baseline-before-supplement-20260827.md)保存既有滚动窗、32 行原候选和原证据；仅为其新存放位置重连相对章节引用，不变更原日报链接。[初始发现](DISCOVERY_20261121.md)保存实际 12 类官方日期页的 New / Cross / Replacement 计数、窗口和停点。补查直接复用这批页面：以模型架构与训练、检索式 Agent、生成/世界模型、VLA、GPU 推理及评价为切片，不全量重新初筛原 519 个身份，不当作所有论文的召回证明。首批准入、后续题摘及修订批次与 `/root` 独立校准，复核不等于整日报通过。未扫周频源。

## 官方 arXiv 日期与去重

下表每行均在 [arXiv 日期回溯](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-26)切换对应主类查询核到 **New** 精确号码；精确 v1 `Submission history` 与 [DataCite REST](https://api.datacite.org/dois) 同 DOI `10.48550/arxiv.2608.<编号>` 的 `Submitted v1` 核对。十条记录均为 `arxiv.content`、`findable`，依据 [官方公告/发号](https://info.arxiv.org/help/availability.html)最早界均为 08-26T00:00:00Z。登记最晚界也在北京时间 08-26。两界和直接公告是日期证据，不宣称哪个字段是实际公布时刻，不推出全球首发；并核现有窗内/相邻报告精确编号，不搬日期。

| v1 | 主类 | 原 v1 提交 UTC | DataCite registered UTC |
| --- | --- | --- | --- |
| [2608.23806](https://arxiv.org/abs/2608.23806v1) | cs.CL | 08-24 20:16:44 | 08-26 02:08:42 |
| [2608.24024](https://arxiv.org/abs/2608.24024v1) | cs.AI | 08-25 03:28:17 | 08-26 02:13:34 |
| [2608.24310](https://arxiv.org/abs/2608.24310v1) | cs.AI | 08-25 09:39:16 | 08-26 02:19:58 |
| [2608.24314](https://arxiv.org/abs/2608.24314v1) | cs.AI | 08-25 09:44:36 | 08-26 02:20:04 |
| [2608.23720](https://arxiv.org/abs/2608.23720v1) | cs.CV | 08-24 18:08:30 | 08-26 02:06:46 |
| [2608.24646](https://arxiv.org/abs/2608.24646v1) | cs.CV | 08-25 14:55:24 | 08-26 02:27:38 |
| [2608.24680](https://arxiv.org/abs/2608.24680v1) | cs.CV | 08-25 15:13:32 | 08-26 02:28:24 |
| [2608.24855](https://arxiv.org/abs/2608.24855v1) | cs.CV | 08-25 17:42:30 | 08-26 02:32:21 |
| [2608.24042](https://arxiv.org/abs/2608.24042v1) | cs.RO | 08-25 04:04:49 | 08-26 02:13:58 |
| [2608.24603](https://arxiv.org/abs/2608.24603v1) | cs.RO | 08-25 14:24:51 | 08-26 02:26:41 |

- [Game2World Engine](https://arxiv.org/html/2608.24680v1#S3) 完整题摘与 §3、§8：控制用 clean 与叠加 UI 的视频微调 text-to-video proxy，只测生成视频评分，明确未训练 action-conditioning；大幅遮挡也可能无法还原。它是游戏画面清理的局部证据，不能建立游戏实轨迹到 action-conditioned transition 的训练合同，排除、不评分。
- `2608.23953`、`2608.07265` 在本轮定点入口仅为 Cross，不据另一分类重复索引重开首次事件；没有把所有 Cross 视为新的正文。 `2608.23720v2` 是 08-27 Replacement，官方说明只改作者元数据与项目链接，不改变本窗 v1 实验。 `2608.24314v1` 的 arXiv 题录标题与 exact-v1 HTML 页标题略异；同 ID、作者、题摘所述两域三种配置及表格相符。评阅绑定 v1；09-16 提交的 v2 不属于补窗。
- 具名修订只定位影响区：cs.CL 的 `2607.04469v2` 与 cs.AI/cs.CV 的 `2603.00188v2` 都在 08-26 Replacement，有指标口径或可隔离的新增对照，详见日报。后者 v3 提交 08-26T08:42:41Z，不能替代本次公告的 v2；`2606.18974v3`（cs.CV）题摘、JSD/KL 诊断与九项 3-run 对照未见影响既有主张的差分；`2608.01381v2`（cs.RO）题摘、MS-HAB/真机和消融评价结构不变；`2608.11668v3`（cs.AR）题名感叹号变问号，但两版题摘、模拟 workload 表和限制未改变 08-13 已采 near/far tier 判断。仅对此次指定事件和影响区停止，不把更晚现行版借给 08-26，也不再查别的修订。

## 日频机构实际停点

| 来源 | 检查依据、范围或保留限制 |
| --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)实际解析 1,421 项，按 `pubDate` 只取 08-26 BJT。有 4 项：教师计划／学习内容各 18:00，产品客户案例及 Hugging Face 事故各 08:00。两项学习与客户案例无研究机制；事故与历史正文同一家族，不改原时间或证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)取公开列表及 [Enabling independent research](https://www.anthropic.com/research/enabling-independent-research) 列表记录 `publishedOn=2026-08-26`；说明在隐私保护条件下开放外部用户研究及既有使用分析，非本窗模型、Agent 执行或训练机制。只判已见条目，不把页面日期补到时分秒。 |
| SRC-GOOGLE-AI | [DeepMind News 第 2 页](https://deepmind.google/blog/page/2/)的八月切片和 [Publications](https://deepmind.google/research/publications/)、[Google Research](https://research.google/pubs/)定点模型/训练/多模态/Agent。参照同日独立核对的 [Google Research RSS](https://research.google/blog/rss/)：AgentHands 原值 `2026-08-25T19:10:59Z` → 08-26 BJT。其[官方正文](https://research.google/blog/agenthands-generating-interactive-hand-gestures-for-spatially-grounded-agent-conversations-in-xr/)为较早 CHI 工作的发布复述，手势事件用词级语音时钟驱动虚拟呈现，12 人脚本评价并未测试生成质量、控制时限或物理动作正确性，不另收。GlucoFM 是医疗专用应用，不进入当前范围。精选列表、RSS 与搜索不等全部索引。 |
| SRC-META-AI | [Meta Research Publications](https://ai.meta.com/research/publications/)和[官方 Blog](https://ai.meta.com/blog/)本次未返回可按日复核的 08-26 目录；以 Meta 官方域加 August 26 及 FAIR／model／training 首屏补检，未回收具名条目，不自称完整覆盖。 |
| SRC-QWEN | [官方 Blog](https://qwen.ai/blog)历史目录未在直接响应提供日期索引；查到 [QwenCloud 官方新闻](https://www.qwencloud.com/news)与[官方模型更新](https://docs.qwencloud.com/changelog/models)的 08-26 Qwen3.8-Flash；以唯一 [开权重家族固定卡](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/f5d08274bafd880402bd16f5e3e6c514136ec06c/README.md) 与定点实际 [技术报告](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/4f58f4ddd855bedaf7eadcd53bbbb1b3362cecff/tech_report.pdf)验机制。另有下节 Qwen Code 发行家族，不从 npm 推模型技术发布时间。 |
| SRC-DEEPSEEK | 官网及 [API News 侧栏](https://api-docs.deepseek.com/news/news251201/)跨过本窗，09-10 → 08-21 DeepSeek-V4-Flash-Vision-Exp → 08-13 V4-Pro；仅日期与关键发布标题，没有本窗具名技术交付。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)的可见历史页面和 Kimi 模型／Agent 的官方域 08-26 定点查漏；没有可复核的完整历史日目录。具名 [Harvey Tenet 原文](https://www.harvey.ai/blog/post-training-update-harvey-tenet)明示 08-20 且为法律场景，不移入或展开。 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)有平台明确停止要求；此次未回访、未用替代通道绕开。只在平台重新允许或用户提供本日原目录时精确恢复；不报告零命中。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research) 08-26 GLM-5.3-Flash → 08-14 GLM-5.3；[New Released](https://docs.z.ai/release-notes/new-released) 08-26 → 08-18。08-26 `createAt=2026-08-26T14:00:00.000Z` 与旧候选同一产品，不重计。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)日期降序首屏 08-31 → 08-26 → 08-18，首屏 19 条，末条 08-06，`has_more=true` 到跨过本窗即停。08-26 条目 `ArticleMeta.ID=2259` 只含题摘和链接至 [2608.25826](https://arxiv.org/abs/2608.25826)，没有显示当日可复查的全文；该 arXiv 正文是 08-27 公告，不拿目录字段或提交日冒充更早首公开。本次不扩大到垂直科学写作。 |
| SRC-BAIDU-ERNIE | [ERNIE Research](https://ernie.baidu.com/research/)的公开日期切片及[原技术博客](https://ernie.baidu.com/blog/zh/)；用官方域补模型／系统 08-26 具名线索，没有本日可确定文档。 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/)直接响应未呈可用 08-26 目录；MiMo 正式发布／模型技术的官方窄查未发现当日原件，不由搜索空结果证明覆盖。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)技术列表跨过 08-26 至 08-13；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)只查当前可见历史窗口，未恢复 08-26。没有具名未处理的本日技术报告。 |

## Qwen 的两个独立家族

- **Qwen3.8-Flash-Next 与托管 Flash**： [HF 原始 main 提交序列](https://huggingface.co/api/models/Qwen/Qwen3.8-Flash-Next/commits/main)最早制品提交 `34567a4712bc9766c4449e2e98e4468bfa24d915` 原值 08-26 08:17:26Z，首个同日正文卡 `f5d08274bafd880402bd16f5e3e6c514136ec06c` 08-26 12:29:54Z；仓库 `createdAt=08-24T08:24:59Z` 不是公开文件。官方 [FP8 提交序列](https://huggingface.co/api/models/Qwen/Qwen3.8-Flash-Next-FP8/commits/main)的 08-26 文件/卡是同一家族制品，不把量化包计新架构。技术报告 commit `4f58f4ddd855bedaf7eadcd53bbbb1b3362cecff` 08-26 12:29:38Z，封面日期同一天；QwenCloud 原 News 和 Changelog 独立标明托管 Flash 08-26。固定卡写开权重 native 262,144、可配置延至约 1M；托管服务宣传默认 1M、内置 tools；不把服务配置、代码兼容性或厂商数字外推到所有部署。不同入口与版本是同一发布家族的可分辨事件。
- **Qwen Code MCP 会话恢复**： [npm registry](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 08-26 的五个版本及时间见[初始发现](DISCOVERY_20261121.md)。定点 [PR #9962](https://github.com/QwenLM/qwen-code/pull/9962) merge `a770aefddd0434736372a13804d5dfc330d1662d`，08-26T04:34:27Z；GitHub compare 以其为 base，到 0.22.1／夜版／preview.0 均 diverged，前一共同 base `a6d30ebc6b856587bf66262938a83549101f3694`，不能据公布较早就声称包含修复。到 preview.1 `ec7d9d4063e7d216fc8c072f68a71824d1863845` 为 ahead 2、behind 0，npm `06:11:32.845Z`，为此次可见最早交付快照；同日 stable `0d573e45275fdc800ebc6b458fd019ccc6e7b7bf` ahead 32、behind 0。读 preview.1 的 [mcp-tool.ts](https://github.com/QwenLM/qwen-code/blob/ec7d9d4063e7d216fc8c072f68a71824d1863845/packages/core/src/tools/mcp-tool.ts#L448) 独立恢复分支、stable 的 [reconnect.ts](https://github.com/QwenLM/qwen-code/blob/0d573e45275fdc800ebc6b458fd019ccc6e7b7bf/packages/cli/src/commands/mcp/reconnect.ts#L216) 状态确认和进程范围、[mcp-client.ts](https://github.com/QwenLM/qwen-code/blob/0d573e45275fdc800ebc6b458fd019ccc6e7b7bf/packages/core/src/tools/mcp-client.ts#L780) 有界清理。Linux fixture 与单/多会话 server 是作者实测，未独立执行。#9723／#9873／#9626／#9705 均在 08-25 UTC 白天已 merge，不搬其代码公开事件、不当本日独立候选；不扫整版安全修复。
