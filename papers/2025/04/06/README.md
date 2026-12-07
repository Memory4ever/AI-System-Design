# Daily Research — 2025-04-06

**规范：** V3

**窗口：** 2025-04-05 ～ 2025-04-05

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T15:53:51+08:00

## 1. 结论

北京时间 04-05 无 arXiv 常规公告；未扫相邻榜。独立复核确认三个当窗事件均不准入：OpenAI Vision 通告不披露根因或设计改动，llama.cpp MLA 提案延续前案，Vulkan 调参未形成新的设计判断且实际合入已越过午夜。确定且符合准入的候选为 **0**，不是全源零命中。Meta Llama 4 英文原文的首公开日继续隔离；已定时的同族官发另交 04-07。无 Books 修改。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [04-13 Research Index 实页](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)的 9 张发布卡；另核 [News RSS 与 Vision 状态原页](../_sources/daily-20250406/SOURCES.md#已抽取的入口) | 已检查 | BrowseComp 04-10、PaperBench 04-02 夹窗，其余卡均为 3 月或更早；PaperBench 素材更新不算文章修订。RSS 窗内无条目，Vision 有一条贡献排除；仅限实读索引切片、RSS 与具名状态页 |
| SRC-ANTHROPIC | [04-06 Research 快照](https://web.archive.org/web/20250406110159id_/https://www.anthropic.com/research)最新发布字段 04-03；[News](https://www.anthropic.com/news) 04-02/04-18 夹窗 | 已检查 | 限当期 Research 可读卡与 News 发布字段，不作全站断言 |
| SRC-GOOGLE-AI | [Research 官方 4 月](https://research.google/blog/2025/04/)与 [DeepMind 04-11/17 历史 Blog 卡](../_sources/daily-20250406/SOURCES.md#已抽取的入口) | 已检查 | 只核实际目录，DeepMind Blog 是选集，不代表全部论文库 |
| SRC-META-AI | [Blog p5、Llama 4 英文历史实页与具名原件](../_sources/daily-20250406/SOURCES.md#已抽取的入口) | 受阻 | 官方 LinkedIn 帖与西语官发确在北京 04-06；英文快照只证北京 04-06 02:51:32 已公开，不能确认此前何时发布，不计本窗候选 |
| SRC-QWEN | [官方 Blog p2](https://qwenlm.github.io/blog/page/2/) 尾 Qwen3 04-29 与 [p3](https://qwenlm.github.io/blog/page/3/) 首 QVQ-Max 03-28 | 已检查 | 限实际 Blog 分页 |
| SRC-DEEPSEEK | [官方 API Change Log](https://api-docs.deepseek.com/updates/#date-2025-03-24)，03-24 与 05-28 夹窗 | 已检查 | 限发布日志；llama.cpp 第三方提案不算 DeepSeek 发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 04-07 调价与 03-03 Muon 夹窗；[具名 Kimi-VL 仓](https://api.github.com/repos/MoonshotAI/Kimi-VL) 04-09 建档 | 已检查 | 限该目录/具名仓，不拿创建字段作首发 |
| SRC-TENCENT-HUNYUAN | 用户暂停，本次未请求 | 受阻 | 不作零命中判断，仅按用户恢复授权重开 |
| SRC-ZAI | [Research 现页、最近历史重放及官方发布记录](../_sources/daily-20250406/SOURCES.md#历史缺口与重开) | 受阻 | 近邻请求实际重放 2026-06-28，未复原夹窗目录或同窗官发 |
| SRC-BYTEDANCE-SEED | [04-27 Research 原快照](https://web.archive.org/web/20250427134132id_/https://seed.bytedance.com/en/research) 04-10 与 04-03 两侧，另读 04-01 卡 | 已检查 | 限实际 Research 卡，不宣称全仓 |
| SRC-BAIDU-ERNIE | [中文技术目录、06-30 存档与具名公司记录](../_sources/daily-20250406/SOURCES.md#历史缺口与重开) | 受阻 | 产品免费与模型公告是不同事件，未恢复当期技术目录 |
| SRC-XIAOMI-MIMO | [首代官方仓](https://api.github.com/repos/XiaomiMiMo/MiMo) 04-26 建档及 [对应技术说明](https://github.com/XiaomiMiMo/MiMo) | 已检查 | 限具名首代入口；创建字段不是首发日 |
| SRC-MINIMAX | [双语现有目录、Agent 路由及 05-14 历史 News](../_sources/daily-20250406/SOURCES.md#历史缺口与重开) | 受阻 | 所得 News 卡和 Speech-02 原页不代当窗 Research/Agent 历史 |
| SRC-ARXIV | [2025 版官方日程和北京窗口换算](../_sources/daily-20250406/DISCOVERY.md#arxiv-周末边界) | 已检查 | 最近常规批次在北京 04-04 08:00 和 04-07 08:00；不从提交、周一列表反推，不用 Catchup |
| SRC-TENSORRT-LLM | [NVIDIA 官文时钟、#3302 及后续 rc](../_sources/daily-20250406/SOURCES.md#按需停点) | 已检查 | Llama 4 具体触发；所核发布与合入均窗外，不采厂商吞吐 |
| SRC-LLAMA-CPP | [三项具名定位](../_sources/daily-20250406/SOURCES.md#按需停点)：Llama 4 text-only、DeepSeek MLA、Vulkan DP4A | 已检查 | 后两者区分提案与实际合入；不从题名、提交或组织列表报 Release |
| 表外：[vLLM](https://vllm.ai/blog/2025-04-05-llama4) | [Blog 原址、参与方官文和 rc/正式 release 时钟](../_sources/daily-20250406/SOURCES.md#按需停点) | 已检查 | 同族兼容说明不另计模型机制；正式包窗外。Blog 的日期级与模板字段限其原精度，不替代可安装版本 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

经独立复核，本窗无同时满足发布日期与贡献门槛的确定候选。Meta 英文原文首公开不明，保留于 §5，不入本表。

## 4. 证据与知识整合

无准入材料，无 Books 修改或待 POST。[临界时钟原件](../_sources/daily-20250406/DISCOVERY.md#首批具名对照)、[Vision 通告](../_sources/daily-20250406/SOURCES.md#本窗真实事件和代表排除)和 [Vulkan/MLA 提案](../_sources/daily-20250406/SOURCES.md#按需停点)保留出处及排除依据，不将窗外或日期未定证据写入 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言。仅按各项条件定点重开。

- **历史外部保留：** [Llama 4 英文首公开](../_sources/daily-20250406/SOURCES.md#已抽取的入口)缺能区分北京 04-05 与 04-06 的一手发布时点；只在取得同窗且已公开的同版正文/正式公告，或足以界定原件首公开自然日的可靠字段时重开。HF 仓门禁照原平台处理，不请求闯过。
- **来源外部保留：** [智谱当期 Research、百度当期技术目录、MiniMax 当期 Research/Agent](../_sources/daily-20250406/SOURCES.md#历史缺口与重开)。只在有同窗官方正文或可验证历史目录邻接时重开，不以搜索、路由壳或商用产品证据代替。混元仅在用户恢复授权后重开。
- **窗外定点交接（不属于本日待办）：** 04-07 报告作者可对 [AI at Meta 官方帖](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM)定点处理：`datePublished=2025-04-05T19:18:56.322Z`（北京 04-06 03:18:56.322），是确定的 Scout/Maverick 同族发布事件；不凭它重定英文正文首发，也不把英、西、社媒各算一个家族。

## 6. 复核

复核者：主会话（非本日报作者）。

结论：通过

依据 [独立准入与日级回执](../_sources/daily-20250406/INDEPENDENT.md)同步：

- **来源范围：** 14 项日源、两项定点触发及 vLLM 具名旁证；arXiv 日程夹窗，不扫邻榜。OpenAI 恢复 9 卡历史实页，与 News RSS 各自限域；智谱、百度、MiniMax 与混元不作零命中判断。
- **日期与排除：** 复核 Meta 一个日期未定的家族并保留英文原文隔离；LinkedIn 官发仅交 04-07。三个当窗事件均排除；#12722 的早期 NaN 修复不算 #12767 的新机制。
- **候选与 Books：** 0 项确定准入，无候选证据、稿件写入或 POST 待验。V3 机械校验通过，不代替独立语义复核。
