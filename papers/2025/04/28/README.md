# Daily Research — 2025-04-28

**规范：** V3
**窗口：** 2025-04-27 ～ 2025-04-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:18:16+08:00

## 1. 结论

本窗的末段 arXiv 实档仍为周五，周一另换实际新榜，不入本日。Kimi-Audio-7B Base 发布了可按固定分片索引检查的预训练权重；与先前的 Instruct、技术报告不同，不改同族其他事件日期。本项仅留日报，不改 Books；独立终验通过，来源保留条件见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 历史卡与官方 RSS](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 已检查 | 限可见实际切片 |
| SRC-ANTHROPIC | [三入口 Research/News/Engineering](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 已检查 | 不移动具体旧稿或治理新闻 |
| SRC-GOOGLE-AI | [DeepMind 实档、April Blog、Pubs 原始首页和相邻卡](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | Google Research Pubs 只有年份级，单入口缺口 |
| SRC-META-AI | [FAIR 历史专题、Publication p8、Blog p5](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | 只支持具名目录切片，缺本窗原 Research |
| SRC-QWEN | [Qwen3/QVQ-Max 日期夹窗](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 已检查 | 不按抓取日期改 Qwen3 |
| SRC-DEEPSEEK | [官文新闻、API 及具名 V3/R1 发布](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | 可见夹窗已核，Research 历史整理缺 |
| SRC-MOONSHOT | [Kimi-Audio-7B Base 公开声明与固定资产树](../_sources/daily-20250428/DISCOVERY.md#kimi-audio-7b-base-的具名制品) | 已检查 | 只准入同家族的新可复查基础权重，不移动报告日期 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只在用户恢复授权后定点 |
| SRC-ZAI | [现目录、具名 GLM 历史](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | 缺近窗可读旧 Research |
| SRC-BYTEDANCE-SEED | [两条官方日期 API、同期精选分开](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 已检查 | 两实际日期切片盖窗，不从精选宣称全量 |
| SRC-BAIDU-ERNIE | [官方 Turbo、06-30 技术档与可见边界](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | 近邻技术资料需同窗带日原件 |
| SRC-XIAOMI-MIMO | [官方仓证据](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除)；当窗早于能看到的第一版公开技术说明 | 不适用 | 不按创仓字段定首发 |
| SRC-MINIMAX | [官网历史、Agent 与具名 MCP](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | bb7a79c 定点核为北京 04-28 14:33 后续动作，窗外；当前仍缺旧研究目录 |
| SRC-ARXIV | [实际 Sunday 末档及 Monday 换榜](../_sources/daily-20250428/DISCOVERY.md#官方公告日历和实际原榜) | 已检查 | 没有本窗例行公告，不查旧 663 条 |
| SRC-OPENREVIEW | [ICLR 官方日程及限定主题](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除) | 受阻 | 不以会议计划代首公开，验证限制不重试 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi-Audio-7B Base](https://huggingface.co/moonshotai/Kimi-Audio-7B/tree/491aabd05d3ac66cb2bc561d2217b77314bf8461) | 2025-04-27 | 可检查的预训练资产，不只是 Instruct 成品；2+2+1=5，标准 | 标准完成 | 仅报告：Ch35 已有发布资产与训练恢复的区分 |

## 4. 证据与知识整合

### [Kimi-Audio-7B Base](https://huggingface.co/moonshotai/Kimi-Audio-7B/tree/491aabd05d3ac66cb2bc561d2217b77314bf8461)

- **审阅范围与证据：** [当日固定作者公告](https://raw.githubusercontent.com/MoonshotAI/Kimi-Audio/8d79a4e48c6053651ff5933f2a12e72e07745319/README.md)区分 Base 与先前 Instruct；对读初始树、名为上传但没有分片的中间树、实际固定 index 和发布树。最后树的 index 含 453 个张量键，实际引用 36 个文件，和发布路径集合的差为空（35 个 `of-35` 加一个 `model-36-of-36`，不计另列音频模块）；[发现与版本对照](../_sources/daily-20250428/DISCOVERY.md#kimi-audio-7b-base-的具名制品)、[独立准入](../_sources/daily-20250428/INDEPENDENT.md#kimi-audio-7b-base一个独立发布事件)。
- **边界与 Books：** 版本化配置、索引及实际路径是交接权重的必要条件，比单独见到仓库或 index 更强，但这里只验证文件存在与索引相合，未逐个下载或核内容、未运行、无效果或精确恢复结论。实际比对 [TRAIN-CHECKPOINT](../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约)的权重版本、消费端身份和恢复边界；没有新发布机制，只留日报，不写书。

## 5. 缺口与下一步

- 无待执行项。MiniMax MCP 具名差分日界已按原字段闭合，不代表其历史研究目录已恢复。
- **本窗终态保留项**：Google Research Pubs、Meta FAIR、DeepSeek、Z.ai、ERNIE、MiniMax 限各自缺少本窗可定日的历史原目录；仅有对应带公开日期的原始分页或具名官方发布时分别重开。OpenReview 仅限 ICLR 本窗须有可读官方作品表或带实际公开时间的具名原件；不重试验证限制。详见[实际来源缺口](../_sources/daily-20250428/DISCOVERY.md#实际机构窗口触发与排除)。这些保留项均不用于正面证据，不进入 Books，不支持无遗漏断言。混元保持暂停，仅用户恢复授权才查。

## 6. 复核

复核者：Codex（本日非作者）。

结论：通过

见[正式证据及 DAY 回执](../_sources/daily-20250428/INDEPENDENT.md#day-通过)：已独立核回唯一候选的精确制品、仅报告处置、来源停止点和代表排除。§5 保留项未转为已覆盖；V3 与 `git diff --check` 不替代语义复核。
