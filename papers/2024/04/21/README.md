# Daily Research — 2024-04-21

**规范：** V3
**窗口：** 2024-04-20 ～ 2024-04-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:09:22+08:00

## 1. 结论

本窗没有可确认入选的家族（0 个候选、0 个完成证据审阅、0 处 Books 整合）。OpenAI 的 Instruction Hierarchy 有落在本窗的官方摘要公告，但公告没有方法正文和可比实验；同一论文的 arXiv v1 有独立的 04-23 北京时间公开证据，不能用后来可读的全文为 04-20 背书。同日公开的 Llama 3 Apple Silicon 移植 PR 提议把部分计算回退到 CPU，但并未合入，也没有可核的成功运行，不能据它确认新平台支持或推理设计改善。

北京时间周六无 arXiv 常规批次。这不等于当天没有其他发布，也不消除 §5 的历史来源缺口。

## 2. 来源覆盖

日期原字段、检索边界和具体筛选见[发现记录](../_sources/daily-20240421/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)按北京时间本日过滤，命中 [Instruction Hierarchy](https://openai.com/index/the-instruction-hierarchy/) 摘要公告；定点比较作者页、历史捕获、精确 arXiv v1 和原公告榜。 | 已检查 | 公告与正文分开；未恢复本日曾公开完整作者稿的证据，见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[Alignment 新闻档](https://www.anthropic.com/news?subjects=alignment)，以当日 Claude、训练及可靠性限域补检；相关 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024) 原页标 04-26。 | 已检查 | 仅覆盖可见目录及主题补检。 |
| SRC-GOOGLE-AI | [DeepMind 历史页](https://deepmind.google/blog/page/9/)与 [Google Research 四月档](https://research.google/blog/2024/04/)核 04-19／04-23 邻接及具名作者稿；AI 助手伦理与 Gboard 发布未新增本日可确认全文。 | 已检查 | 新闻和出版目录仅取相关可见切片，不等于论文全集。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog p8](https://ai.meta.com/blog/?page=8) 的 Llama 3 04-18／04-25 相邻记录；定点核 Meta 仓的[第三方 MPS 提案 #87](https://github.com/meta-llama/llama3/pull/87)及精确代码差分。 | 已检查 | PR 不是 Meta 发布；目前仍未合入，未验证运行。 |
| SRC-QWEN | [Blog p8](https://qwenlm.github.io/blog/page/8/) 的 04-16 CodeQwen1.5 相邻公告和本日模型、训练、推理具名补检。 | 已检查 | 仅可见官方公告与本日主题检索，不推断仓库所有改动。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[更新日志](https://api-docs.deepseek.com/updates/)及 [VL](https://github.com/deepseek-ai/DeepSeek-VL)／[V2](https://github.com/deepseek-ai/DeepSeek-V2)定位历史技术切片。 | 受阻 | 未恢复覆盖本日的官方技术档。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)可见旧端 05-29；[MoonshotAI](https://github.com/MoonshotAI)只查早期 Kimi 长上下文和模型/API 技术具名线索。 | 受阻 | 未恢复覆盖本日的官方技术档。 |
| SRC-TENCENT-HUNYUAN | 保持来源暂停，不访问官方站、仓库或等价路径。 | 受阻 | 只有明确恢复授权才重新检查。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [GLM-4](https://github.com/zai-org/GLM-4)／[CogView3](https://arxiv.org/abs/2403.05121v1)只核具名历史线索。 | 受阻 | 当前可见目录不足以恢复本日技术档。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)与 2024 官方论文 API 0/20/40、博客 API 0/20，到 `has_more=false`；实返 49 条的 `PublishDate` 转北京时间，不命中本日。 | 受阻 | 论文 47/52、博客 2/31，差额未知；Hyper-SD 目录字段为翌日，并非正文日期。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)与季度公开披露，限界核文心模型、预训练和多模态。 | 受阻 | 缺覆盖本日的原始技术档；季度口径不替代日档。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)、[首代仓](https://github.com/XiaomiMiMo/MiMo)与 [2025-05 作者报告](https://arxiv.org/abs/2505.07608)定界。 | 不适用 | 本窗早于来源存在。 |
| SRC-MINIMAX | [英文站](https://www.minimax.io/blog)、[中文站](https://www.minimaxi.com/blog)、[官方仓](https://github.com/MiniMax-AI)及[Agent 技术博客](https://agent.minimax.io/docs/techblog)；具名 [abab6.5](https://www.minimax.io/news/abab65-series)原页标 04-17。 | 受阻 | 未恢复本日技术发布段。 |
| SRC-ARXIV | [官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)，[Fri 04-19 原榜](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new)与 [Mon 04-22 原榜](https://web.archive.org/web/20240423004749id_/https://arxiv.org/list/cs/new)夹核；12 个合同分类共用公告边界，邻榜不作题摘队列。 | 已检查 | 无本日常规批；具名论文分别回各自公告。 |
| SRC-LLAMA-CPP | Llama 3/端侧适配线索触发：限核[项目当日主线邻接](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-04-19T16%3A00%3A00Z&until=2024-04-20T15%3A59%3A59Z)及 OLMo、构建、Android CI 三份相关 PR 的实质变化。 | 已检查 | 主线切片不是全部 issue/分支，未把 CI 包装当推理机制。 |

其余按需来源没有触发具体材料；未扫描每周来源，未使用 Catchup，未访问暂停的 OpenReview 路径或等价入口。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无。公告、未入选提案和日期归属见发现记录，未确认的当日正文不列候选、不评分。

## 4. 证据与知识整合

本窗不采用论文证据或改书。[`PLATFORM-SECURITY` Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#prompt-injection-与-tool-boundary) 已将模型的来源区分与执行器的独立授权分开，也明确训练式防御必须分别验安全行为与正常任务效用；[`AGENT-PROMPT` Ch74](../../../../books/part-07-agent/74-prompt.md#prompt-作为软程序) 区分模型经验性遵循和硬执行语义。OpenAI 摘要的模型行为主张不改变这条边界，也不能用于证明训练收益、泛化、正常任务效用或部署安全。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **Instruction Hierarchy 正文首公开边界**：[官方摘要页](https://openai.com/index/the-instruction-hierarchy/)和 [RSS](https://openai.com/news/rss.xml) 支持公告归本日，未证明论文全文当日可读。正文精确 v1 可查，但公开榜在北京时间 04-23。只有取得具日期且能证明北京时间 04-20 可公开访问的作者完整正文、出版方完整稿或其存档，才在本日报重开首次公开归属；不以提交时刻、摘要、后来可点开的链接或宽索引代替。
- **历史技术档**：[DeepSeek](https://api-docs.deepseek.com/updates/)、[Moonshot](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/)与 [MiniMax](https://www.minimax.io/blog) 只在获得覆盖 04-20 的官方目录快照、发布事件或带日期技术原文时定点恢复对应行；邻接日和聚合页不能补齐。
- **Seed 目录差额**：[论文末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)与[博客末页](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true)均宣告终止，但分别缺 5、29 条且未知身份。只在官方缺页、完整同窗目录或可绑定的本日具名技术正文可得时恢复受影响切片。
- **暂停来源**：混元和指定 OpenReview 路径（含等价路径）无恢复授权，不计覆盖；须得明确授权才重开。

窗外线索，不阻塞本窗：`2404.13208v1` 的 [04-23 原榜新稿 #64](https://web.archive.org/web/20240424000243id_/https://arxiv.org/list/cs/new#item64)交报告日 04-24 评估（不在此处评分、整合或移动已有候选）。Hyper-SD 的当窗无命中，见发现记录中的原榜证据，不从机构目录移日期。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

复核了 RSS 原字段与北京时间边界、周末两侧公告、04-23 New 中的精确 v1、Meta 未合入的 MPS 差分，及 llama.cpp 的窗外合入与仅构建类改动。确认 OpenAI 摘要不构成技术全文或实效证据，设备回退不等于已支持或量化依赖已解决，Ch72/74 原有模型与执行器分责无需改动。历史目录和纸面首公开缺口保持在 §5，不把本日无候选当成全来源无遗漏。
