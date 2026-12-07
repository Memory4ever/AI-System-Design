# Daily Research — 2025-01-26

**规范：** V3
**窗口：** 2025-01-25 ～ 2025-01-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:31:35+08:00

## 1. 结论

已核验的材料中，**没有达到本项目准入门槛的当日新增贡献**：0 个入选家族、0 个待证据审阅，Books 无整合或已有覆盖项。周六没有常规 arXiv 公告，但并非没有作者侧更新：Open-R1 已有可读的复现工件，尚无新机制或对照结论；Vchitect-2.0 与 TravelUAV 要把早已公开的论文同周末消息、工件分开归档。来源入口和限界见 [发现记录](../_sources/daily-20250126/DISCOVERY.md)。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/) 与 [官网 RSS](https://openai.com/news/rss.xml) 1 月历史段。Operator 家族在窗前，o3-mini 在 1/31。 | 已检查 | RSS 不是全站逐日发布日志。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 历史切片](https://www.anthropic.com/news?subjects=alignment) 1/23 API Citations 至 2/6 新闻，另读 [Alignment Science](https://alignment.anthropic.com/) 2025 年 1 月组的两项独立日期。 | 已检查 | 当前聚合页并非全量历史导出。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 相关条目自 1/22 跳至 2/2；[Google Research 1 月博客](https://research.google/blog/2025/01/) 读完三篇、最近 1/23；[Publications](https://research.google/pubs/) 辅以面向 1/24–26 的主题补检。 | 已检查 | Publications 无完整日期切片；用户指定家族不查、不替代。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Meta AI Blog 第 12 页](https://ai.meta.com/blog/?page=12) 实际日期切片（1/22、1/23、1/30 至 2/7），并查 [Llama Models Releases](https://github.com/meta-llama/llama-models/releases) 的相关模型记录。 | 已检查 | Blog 页并非严格按日期排序，不替代所有 FAIR 公开通道。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 定点回到 [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/) 1/26 与 [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 1/27；另核发布工件的时间字段。 | 已检查 | 不用工件创建时间替换作者发布日。 |
| SRC-DEEPSEEK | [R1 官方公告](https://deepseek.com/news/deepseek-r1/) 1/20、[API 更新日志](https://api-docs.deepseek.com/updates/) 和 [R1 仓库](https://github.com/deepseek-ai/DeepSeek-R1) 窗口提交；未发现可入选的研究事件。 | 已检查 | API 日志不是 App 的逐开关发布史；联合搜索线索未核成新研究发布。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 2/17 与 2024/09/02 卡片相邻；定点核 [Kimi k1.5 报告仓](https://github.com/MoonshotAI/Kimi-k1.5) 窗内提交及已在窗前公开的报告。 | 已检查 | 平台博客与报告仓不能穷尽产品更新。 |
| SRC-TENCENT-HUNYUAN | 用户排除整个来源；没有访问或由其他入口替代。 | 受阻 | 用户限定范围，非访问故障；不推断该源无公开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 可见首批与“查看更多”；定点回到 [CogAgent 作者仓](https://github.com/zai-org/CogAgent) 2024 年 12 月发布历史、检查窗内相关 commits 及 [官方发布说明](https://docs.z.ai/release-notes/new-released)。 | 已检查 | 现有目录未取得完整 2025 年 1 月切片。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Seed1.5 官方模型目录](https://seed.bytedance.com/en/seed_model_portfolio) 1/22、[Seed Edge 官方原文](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 1/23，并以 1/24–26 同主题补检。 | 已检查 | 论文目录现首屏不覆盖 2025 年 1 月；有日期的官方回查有界。 |
| SRC-BAIDU-ERNIE | [ERNIE Research](https://ernie.baidu.com/zh/research/) 和 [ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases)；以 [千帆模型动态](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u) 2025 年 1 月段的 1/23 iRAG 和 [产品更新日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 该月段核近窗事件。 | 已检查 | 千帆产品记录不等于 ERNIE 论文历史目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 以及 [首代作者仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo)；仓库 2025-04-26 创建，首代研究公开活动在窗口之后。 | 不适用 | 该来源家族尚未开始公开发布，非连接失败。 |
| SRC-MINIMAX | [官方 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术页](https://agent.minimax.io/docs/techblog) 现有切片，定点回查 [MiniMax-01 公告](https://huggingface.co/blog/MiniMax-AI/minimax01) 1/15、[S2V-01 官方消息](https://www.minimax.cn/news/s2v-01%E5%8F%91%E5%B8%83) 与 [01-Director](https://www.minimax.io/news/01-director) 的日期。 | 已检查 | 可见早期事件非全量技术日志。 |
| SRC-ARXIV | [1/25 快照](https://web.archive.org/web/20250125120653id_/https://arxiv.org/list/cs/new) 与 [1/26 快照](https://web.archive.org/web/20250126120409id_/https://arxiv.org/list/cs/new) 的 arXiv 页头均停在 1/24；当时的公告规则无周末这一期，DataCite 登记查询另作交叉检查。 | 已检查 | 这只说明常规 arXiv 公告；不能覆盖作者网站和独立工件。 |
| SRC-OPENREVIEW | 仅由 TravelUAV 的作者发布触发，核 [同家族会议记录](https://openreview.net/pdf/f6dd1708c5bea6d1e7af5637983d1beb4f8f025b.pdf) 和 [ICLR 当年通知日程](https://iclr.cc/Conferences/2025/Dates)；不扫描投稿目录。 | 已检查 | 不用录用或作者工件发布重赋旧论文首公开日期；指定停查对象未打开。 |
| 表外：[Vchitect](https://github.com/Vchitect/Vchitect-2.0) | 作者 1/25 标签对应旧 arXiv 家族，回到精确 v1 和 DOI 核实。 | 已检查 | 无本窗新版本或新增证据可采用。 |
| 表外：[Hugging Face Open-R1](https://github.com/huggingface/open-r1) | 核 Jan 25 公共 PR、当天 README 固定版及后续作者博客的日期；区分真实初始工件与尚未完成的验证目标。 | 已检查 | 不把后来的数据、模型或实验结果倒灌到初版。 |
| 表外：[TravelUAV](https://arxiv.org/abs/2410.07087) | 核作者日志标注的 1/25 工件发布与已公开论文的版本历史。 | 已检查 | 仅做身份、日期和贡献边界判断，不验证运行或部署。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无达到准入门槛的唯一材料家族。未给排除项打分，也未将外窗论文搬入本日。

## 4. 证据与知识整合

无候选证据段，无 Books 改动。对代表性题摘、工件和近窗日期的逐项判断见 [发现记录](../_sources/daily-20250126/DISCOVERY.md#具名判断)。

## 5. 缺口与下一步

- 本窗没有待证据审阅或待 Books 项。
- 本窗终态保留项：机构未恢复的旧主题归档不用于正面证据、Books 或无遗漏断言；取得带日期的原始列表或具名技术原件时才定点重开对应来源。用户排除整个腾讯混元来源及指定 Google/OpenReview 家族；不使用替代入口，不据此推断无公开。

## 6. 复核

复核者：`/root`（日报作者：`/root/jan26_author`）

结论：通过

独立核对窗口、来源查询和停止位置；重读 arXiv 1/25、1/26 原页仍为 1/24 批次的依据、Vchitect 原家族及 Open-R1 1/25 具名 PR 和固定 README，核实 TravelUAV 仅为旧论文相关工件、日期不作首公开结论。未将周末休刊、本窗登记零或索引缺口解释为互联网零更新；没有 Books 写入。V3、相对链接及空白检查通过，不替代语义验收。
