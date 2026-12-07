# Daily Research — 2024-11-03

**规范：** V3

**窗口：** 2024-11-02 ～ 2024-11-02

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T17:34:40+08:00

## 1. 结论

北京时间 11-02 是周六，arXiv 没有常规公告批次。补检确认一条落窗的 SmolLM2-1.7B-Instruct 模型卡更改：它修正使用示例中多余的闭合符号，未更换权重、默认模板或模型接口。确定准入 **0** 家族，证据审阅与 Books 写入均为 **0**；这不是全源零命中，三项来源的历史研究目录仍未能恢复。混元及指定 Google/OpenReview 材料按用户授权暂停。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 历史页与官方 News RSS](../_sources/daily-20241103/DISCOVERY.md#日报来源)；RSS 中 10-31 ChatGPT Search 的明确时钟早于本窗，后续最近条目为 11-13 | 已检查 | 限实际历史首页与 RSS，不扩展到旧站全部栏目 |
| SRC-ANTHROPIC | [跨窗 News、Research 实页与 Platform 发布记录](../_sources/daily-20241103/DISCOVERY.md#日报来源)，News 最新 10-31；API 11-01 PDF 与 token counting 写作官方日期级事件 | 已检查 | 限实际目录和日志；未发现把 11-01 两条 API 记录归入北京 11-02 的一手时钟 |
| SRC-GOOGLE-AI | [Research 10、11 月档和 DeepMind 11-01、11-09 Blog 实页](../_sources/daily-20241103/DISCOVERY.md#日报来源)；月档 10-28/11-11 夹窗，Blog 两份快照的最新日期均为 10-30 | 已检查 | 限月档与所获 Blog 切片；指定 Google/OpenReview 材料暂停，未核其原文、镜像或同族旁证 |
| SRC-META-AI | [AI at Meta Blog 11-02、11-04 实页与公司 11 月档](../_sources/daily-20241103/DISCOVERY.md#日报来源)；Blog 两端最新卡均为 10-31，Newsroom 11 月档最早为 11-04 | 已检查 | 限实际博客与 Newsroom 月档，不把它们当 FAIR 全论文库 |
| SRC-QWEN | [官方 Blog p5](https://qwenlm.github.io/blog/page/5/) 五张卡，Qwen2.5 09-19、Qwen2.5-Coder 11-12 夹窗 | 已检查 | 限该 Blog 分页 |
| SRC-DEEPSEEK | [官方变更日志](https://api-docs.deepseek.com/updates/)，`date-2024-09-05` 与 `date-2024-12-10` 夹窗 | 已检查 | 限 API 日志中的可见发布，不推断所有仓库活动 |
| SRC-MOONSHOT | [开放平台 Blog 现有完整列表、09-27 历史 Blog 与具名 Kimi k1.5 仓](../_sources/daily-20241103/DISCOVERY.md#日报来源)；现有列表相邻 2024-09-02、2025-02-17，k1.5 建仓在 2025-01 | 已检查 | 限该 Blog 与具名仓；11-08 公司首页重放是壳，不替其他入口提供历史覆盖 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及所属、不可拆分材料；没有向这些材料发起定点核验 | 受阻 | 仅在用户明确恢复授权后重开 |
| SRC-ZAI | [Research 现页、最近历史页线索及官方 GLM-4/CogVideo 记录](../_sources/daily-20241103/DISCOVERY.md#历史档案缺口)；CogVideoX1.5 11-08 窗外 | 受阻 | 未复原当期 Research 目录或同窗原件 |
| SRC-BYTEDANCE-SEED | [双官方目录与年筛 p0 接口](../_sources/daily-20241103/DISCOVERY.md#历史档案缺口)；论文 11-04/10-27、技术 Blog 12-12/10-11 两侧相邻条目均夹住本窗 | 已检查 | 限实际返回的英文编年切片，无 11-02 目录行，非机构全域覆盖 |
| SRC-BAIDU-ERNIE | [技术博客现页、历史重放与具名官发](../_sources/daily-20241103/DISCOVERY.md#历史档案缺口)；可见 ERNIE 4.0 Turbo 精调 08-22、百度世界发布 11-12 | 受阻 | 具名窗外原件不等于当期技术目录 |
| SRC-XIAOMI-MIMO | [首代文档](https://github.com/XiaomiMiMo/MiMo) 列 `2025/04/29` 首批模型；[官方仓库元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) 显示 2025-04-26 才建档 | 不适用 | 指注册表所列 MiMo 模型源尚未存在，不延伸到小米其他团队或项目 |
| SRC-MINIMAX | [双语 Research、Agent 入口与历史页面](../_sources/daily-20241103/DISCOVERY.md#历史档案缺口)；11-13 首页和 12-07 News 重放均未恢复当日技术清单 | 受阻 | 缺当期 Research/模型技术发布目录或同窗原件 |
| SRC-ARXIV | [2024 官方日程、跨夏令时换算、前后两个真实快照](../_sources/daily-20241103/DISCOVERY.md#arxiv-公告边界)；两次抓到的同一标题为 Friday, 1 November 2024 | 已检查 | 最近常规公告折算北京 11-01 08:00、11-04 09:00；不从提交日期或周榜反推，也不主张不存在例外 |
| 表外：[Hugging Face Smol Models Research](https://huggingface.co/HuggingFaceTB) | [SmolLM2 家族的具名模型卡历史与 PR #6](../_sources/daily-20241103/DISCOVERY.md#当窗代表排除smollm2-模型卡) | 已检查 | 一项落窗的文档修正，不准入；未扫 Hugging Face 全站 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗没有同时满足日期与贡献门槛的确定候选。SmolLM2 模型卡修正只留原始记录。

## 4. 证据与知识整合

没有候选进入证据审阅或 Books。SmolLM2 的 [合并事件和前后模型卡](../_sources/daily-20241103/DISCOVERY.md#当窗代表排除smollm2-模型卡)显示单行示例 typo；不能用 11-02 的模型卡修正日期重定 10-31 已有的模型卡与权重发布，也不把用户示例动词、标点调整当作训练或接口机制。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言，只在取得指定原件后定点重开：

- **历史目录：** [智谱 Research、百度 ERNIE 技术博客、MiniMax Research/Agent](../_sources/daily-20241103/DISCOVERY.md#历史档案缺口)。需要覆盖 2024-11-02 的官方目录实页及相邻发布边界，或带可核公开日期的同窗正式技术原件；现站壳、后期目录和窗外具名官发不能替代。
- **用户暂停：** 混元及其所属、不可拆分材料；指定 Google/OpenReview `FDruZlKWUb`。仅在用户明确恢复授权后检查相关来源；AI for Science 按路线图暂缓。

## 6. 复核

复核者：主会话（非本日报作者）。

结论：通过

独立核对 14 个日源、表外具名工件及截止位置，分层抽查日期边缘、部署来源和候选排除。复算 arXiv 周末与夏令时边界，确认两次重放均是前一批；OpenAI Search 和 Anthropic API 日标不归本窗，SmolLM2 是已落窗但不改机制的模型卡更正。补核 Seed 2024 年筛两个接口的排序边界，关闭原目录切片缺口；Anthropic Research 的嵌入日期字段不作可见卡片全集证据。零候选无 Books 修改。V3、本地链接与 whitespace 检查通过；没有把上述窄切片写成全源无遗漏。
