# Daily Research — 2023-10-29

**规范：** V3
**窗口：** 2023-10-28 ～ 2023-10-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T19:42:00+08:00

## 1. 结论

本窗 arXiv 未换榜；另从实证入口找到 ChatGLM3 的综合工具演示与接口说明，以及同题会场记录。前者只取可复查的工具请求、应用执行和返回路由的职责差额：演示的流式处理不是模型公开 `stream_chat` 方法已经具备同等工具语义，更不等生产执行许可。两篇具名会议记录都早已有同题论文，只有恢复会议精确差额才重开，不改旧候选日期。作者稿已完成这一批证据与 Books 比较，待非作者复核。

## 2. 来源覆盖

逐项依据、时钟、范围及停止点见[来源账](../_sources/daily-20231029/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,481 条，本窗 0，最近前后为北京时间 10-26／11-06；[10-25 Research 索引](https://web.archive.org/web/20231025165641id_/https://openai.com/research)已实取 | 受阻 | 核完 RSS 和邻档，缺同期完整 Research 目录或具名官方正文 |
| SRC-ANTHROPIC | [旧 Research 10-23 回放](https://web.archive.org/web/20231023072207id_/https://www.anthropic.com/research)含最新可见 10-17 研究卡；[现代入口](https://www.anthropic.com/research)实取，当窗 CDX/Availability 未恢复同期正文 | 受阻 | 需本窗旧研究目录或可定日技术原件，不用邻档代覆盖 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/10/)到 10-27，[DeepMind p9](https://deepmind.google/research/publications/page/9/)的 30→26 切片跨窗，未见 28 日卡 | 受阻 | 缺同期完整 Pubs 或具名主要技术发布，选集不能做无遗漏证据 |
| SRC-META-AI | [10-28 07:31:01Z](https://web.archive.org/web/20231028073101id_/https://research.facebook.com/)实取旧 Research，六条精选均旧，另复对同窗 10-27 19:55:44Z 回放及链接 | 受阻 | 首屏精选与栏目不代表按日 Publications 全档，需同期目录／具名制品 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-27&until=2023-10-29)、[Qwen-VL main](https://github.com/QwenLM/Qwen-VL/commits/main/?since=2023-10-27&until=2023-10-29)限窗组为空；7B/14B Chat 官方模型提交历史夹窗，无窗内提交 | 受阻 | 当前站和具名代码／制品只能覆盖所列切片；需同期目录或可定日叶页扩充 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)与[早期 Coder main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-10-27&until=2023-10-29)，后者限窗组为空 | 受阻 | 需同期目录或可定日早期研究原件 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)与[早期官网仓 main](https://github.com/MoonshotAI/MoonshotAI.github.io/commits/main/?since=2023-10-27&until=2023-10-29)限窗组；无本窗提交 | 受阻 | 欠同期站点页面或具名技术制品；早期仓不是团队发布全集 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停，未访问 | 受阻 | 仅用户明确恢复后重开，不记零 |
| SRC-ZAI | [ChatGLM3 主分支](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-10-27&until=2023-10-29)、[#32 时间线](https://github.com/zai-org/ChatGLM3/pull/32)、确版目录及工具文档。ChatGLM2/CogVLM 邻日说明，官方 ChatGLM3 三制品历史未见窗内权重修订 | 受阻 | 具名工程增量已核，旧 Research 全站仍无同日目录；10-27 产品初发不移入本页 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)英文 11 条、末页无后续，窗内 0，近邻北京 10-20／11-18；博客年筛 `total=0` | 受阻 | 回填目录的日期不能证明站外首发，需同期原目录或具名原件 |
| SRC-BAIDU-ERNIE | [现行技术博客](https://ernie.baidu.com/blog/zh/)及[release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-27&until=2023-10-29)限窗，分支组为空、4.0 在 10-17 已发布 | 受阻 | 需本窗的正式研究内容或可枚举旧目录 |
| SRC-XIAOMI-MIMO | [集团披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)正式 MiMo 首款为 2025 年 4 月 | 不适用 | 不外推小米其他研究线 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)和[MiniMax-01 主支](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-10-27&until=2023-10-29)限窗组；未恢复同期内容 | 受阻 | 缺同期目录或可定日 abab 等原始技术材料 |
| SRC-ARXIV | [窗内 10-28](https://web.archive.org/web/20231028143525id_/https://arxiv.org/list/cs/new)、[窗后 10-29](https://web.archive.org/web/20231029141934id_/https://arxiv.org/list/cs/new)原页均为 Fri 27，New/Cross/Replacement 346/38/275，全部 ID 序列同；[10-30](https://web.archive.org/web/20231030111525id_/https://arxiv.org/list/cs/new)才是 Mon 30 | 已检查 | 仅公告周末空档，不把提交、旧榜或外站发布当日公告 |
| SRC-OPENREVIEW | [Tabular Representation](https://openreview.net/forum?id=Ld5UCpiT07)及[Llemma MATH-AI](https://openreview.net/forum?id=0QHZrCWCH0)在本窗出现会场公开记录，但已有同题早稿 | 受阻 | Tabular 附件 403；Llemma 会场题录不带固定 PDF。只在能绑定当批原件和明确差额时重开，不扫描整个会场 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3 综合工具演示 #32](https://github.com/zai-org/ChatGLM3/pull/32) | 2023-10-28 | 同一预训练权重外新增应用级工具循环，区分调用提出、工具回传和公开流式接口能做什么；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 模型输出只是 Proposal](../../../../books/part-07-agent/78-tool-calling.md#模型输出只是-proposal) 区分提案、验证、授权和执行；演示不是生产信任证据 |

## 4. 证据与知识整合

### [ChatGLM3 综合工具演示 #32](https://github.com/zai-org/ChatGLM3/pull/32)

公开提案 09:22:46Z，11:14:26Z 合入 [固定快照](https://github.com/zai-org/ChatGLM3/commit/e1372814606973e8d6024d5aebd47336459f4e4f)，是北京当日，不是 10-27 基座发布。对读[固定综合示例说明](https://raw.githubusercontent.com/zai-org/ChatGLM3/e1372814606973e8d6024d5aebd47336459f4e4f/composite_demo/README.md)及合并前后 `composite_demo/client.py`、`demo_tool.py` 的良性只读分支：应用把生成输出识别为候选请求，人工回填与注册工具返回是两条不同消费路径，结果再被标记为 `observation` 放回历史。观察被截断后不是完整结果；收到字符串也不认证真实外部事实和本次工具执行身份。演示自用的流式生成逻辑和模型方法边界分开；当天[工具文档修订](https://github.com/zai-org/ChatGLM3/commit/2cf2ef98de27175a2be56b0f1c6b586d28a3ee63.patch)明确当时标准工具接口的 `chat` 支持不自动扩到 `stream_chat`，不能从演示画面批准服务兼容。

只取应用级良性流程及「不可信输出不得取得应用执行权」的防御边界，不说明解释器操作、不复现失效，也不把实现当作合格隔离。源码无配对的请求成功率、并发、失败恢复或端到端成本测量；应用选路、参数审核、工具调用、历史增长、独立结果核验都仍计入。相对于 Ch78 的提案／执行分责与 Ch81 的 observation/effect 对账，本材料只是早期版本反例与兼容说明，没确认新长期机制，不改书。

## 5. 缺口与下一步

非作者复核已见 §6；无未处理的普通待办。

本窗终态保留项不用于正面证据、Books 或无遗漏断言：[Tabular Representation](https://openreview.net/forum?id=Ld5UCpiT07)只在获得固定同批附件、核表结构和扰动对照确有新增后重开；[Llemma 会场记录](https://openreview.net/forum?id=0QHZrCWCH0)只在取得当批数学训练或评价的冻结原证后重开，不把已公开机制再次入表。§2 各历史来源的定点重开条件需同期原件；混元仅依用户授权恢复。

## 6. 复核

复核者：Codex（10-20 作者对话，受托独立复核 10-29，非本日作者）

结论：通过

- 独立解析三份历史榜的实际条目：窗内与窗后 Fri 27 的 346/38/275 段内及跨段共 659 个不同 ID，整段顺序完全相同；再晚的 Mon 30 为 257/42/247、共 546 个不同 ID，不能倒算到本日。公告日历与快照相合。
- 全查唯一候选 #32。GitHub 原 PR 公共记录重取确认 09:22:46Z／11:14:26Z 和合入 `e1372814`；固定差分新增综合演示。只读核应用自己的流式输出、人工回填/良性工具结果和 observation 截断，不把工具演示当模型公开 `stream_chat` 支持、可信执行或生产回归。主支 `2cf2ef9` 的同日工具 README 明文区分 `chat` 与 `stream_chat`；Ch78 的 proposal/授权/执行及 Ch81 的 observation/effect 对账已覆盖，无需 Books 写入。未运行示例或研究受限执行路径。
- 具名排除全查两项：Tabular 当前公开 note 与 arXiv v1 的任务和表格式对照同家族，固定 PDF 两个入口仍 403；Llemma MATH-AI 当日 note 无 PDF，早期 ICLR 公开时钟及 arXiv v1 身份匹配。仅保冻结材料可恢复后的版本差额，不重新首发。重算 OpenAI RSS、Qwen 两模型与 GLM 三制品窗口，抽核 Anthropic/Meta 邻档、Google 月档、Seed 年度页及其他机构的具名限窗与停止边界。没有把机构缺档或暂停项当作零命中、全覆盖或正面证据。
- V3 结构校验通过；独立语义范围如上，机构历史缺页仍按 §5 定点重开。
