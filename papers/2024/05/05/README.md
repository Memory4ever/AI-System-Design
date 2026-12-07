# Daily Research — 2024-05-05

**规范：** V3
**窗口：** 2024-05-04 ～ 2024-05-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:52:00+08:00

## 1. 结论

北京时间 05-04 的周末窗无普通 arXiv 公告。窗口首尾的原站回放都仍展示 05-03 的 710 条宽榜，本窗 arXiv DOI 登记为零。前面一轮和周末后的一轮各有独立的原榜与登记正控。

Llama Cookbook 将 FSDP checkpoint 转换示例切换到 AutoTokenizer 的主分支合入发生在本窗。同一个两行兼容修正在 05-02 的公开 PR 已可核，主支确证只补采用时点。另一个当窗 LangChain 教程 PR 把已有组件用于示例，设计与实验不足以单独采用。没有通过准入的新增家族，也没有 Books 改动。独立复核通过，机构目录限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 早回放](https://web.archive.org/web/20240501151329id_/https://openai.com/research)至[晚回放](https://web.archive.org/web/20240508055459id_/https://openai.com/research)，[RSS](https://openai.com/news/rss.xml)按日期过滤，另读[API 日志](https://developers.openai.com/api/docs/changelog)及 [SDK 工件](https://pypi.org/pypi/openai/json)。 | 受阻 | [SDK #1393](https://github.com/openai/openai-python/pull/1393)是当窗 README 示例纠错，无运行变化。RSS、包和可见日志无独立技术项，历史 Research 缺本日可读段。 |
| SRC-ANTHROPIC | [Research 05-02](https://web.archive.org/web/20240502221931id_/https://www.anthropic.com/research)至[05-08](https://web.archive.org/web/20240508234405id_/https://www.anthropic.com/research)原回放内容均夹到 04-26 circuits，[Team/iOS 原发布](https://web.archive.org/web/20240501153208id_/https://www.anthropic.com/news/team-plan-and-ios)为 05-01。另核 [API](https://platform.claude.com/docs/en/release-notes/overview) 最早 05-10 和 [Python SDK](https://pypi.org/pypi/anthropic/json) 05-08 近端。 | 已检查 | 可见当期研究夹窗和产品日志无本窗独立项。 |
| SRC-GOOGLE-AI | [DeepMind p5](https://deepmind.google/research/publications/page/5/)夹 04-25→05-06，[Blog p9](https://deepmind.google/blog/page/9/)，[Google Research 2024 年目录](https://research.google/pubs/?category=2024)，[Gemini](https://ai.google.dev/gemini-api/docs/changelog) 04-09→05-10 和 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 04-18→05-14。 | 受阻 | 可见日志没有本日独立技术项，Google Research 的历史日级目录不完整。 |
| SRC-META-AI | [05-04 原研究回放](https://web.archive.org/web/20240504122251id_/https://ai.meta.com/research/)、[05-04 原 Blog](https://web.archive.org/web/20240504121153id_/https://ai.meta.com/blog/)、[5 月工程月档](https://engineering.fb.com/2024/05/)，另定点核 Llama Cookbook [#483](https://github.com/meta-llama/llama-cookbook/pull/483) 和 [#485](https://github.com/meta-llama/llama-cookbook/pull/485) 原合入和早公开证据。 | 受阻 | 两个工程身份已关闭。05-04 Research 原站仅有专题入口和精选，完整历史 FAIR 日级出版范围缺。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/)夹 04-25→05-11，[p8](https://qwenlm.github.io/page/8/)底至 01-25。核[Qwen1.5 主支限窗](https://github.com/QwenLM/Qwen1.5/commits/?since=2024-05-03T16%3A00%3A00Z&until=2024-05-04T15%3A59%3A59Z)。 | 已检查 | Blog 与定点主支可见范围无新增模型机制。 |
| SRC-DEEPSEEK | [官方 Updates](https://api-docs.deepseek.com/updates/)、[Coder 主支限窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/?since=2024-05-03T16%3A00%3A00Z&until=2024-05-04T15%3A59%3A59Z)及[V2 原仓](https://github.com/deepseek-ai/DeepSeek-V2) 05-06 发布行。 | 已检查 | 指定 Coder 主支为空，V2 的作者公开落后窗。 |
| SRC-MOONSHOT | [官方 Blog](https://platform.kimi.com/blog)、[版本日志](https://platform.kimi.com/blog/posts/changelog)、[组织](https://github.com/MoonshotAI)及[同期回放索引查询](https://web.archive.org/cdx/search/cdx?url=platform.kimi.com%2Fblog&from=20240501&to=20240508&output=json)。 | 受阻 | 早期本日 Blog 未恢复，站点当前 shell 或更晚日期不支持早研究结论。 |
| SRC-TENCENT-HUNYUAN | 用户要求停止整源和已识别同身份材料。本日未访问相关入口。 | 受阻 | 待用户解除对应停止后按日定点重开。 |
| SRC-ZAI | [研究](https://www.zhipuai.cn/zh/research)、[版本目录](https://docs.z.ai/release-notes/new-released)、[GLM-4 原仓](https://github.com/zai-org/GLM-4)，[ChatGLM3](https://github.com/zai-org/ChatGLM3/commits/?since=2024-05-03T16%3A00%3A00Z&until=2024-05-04T15%3A59%3A59Z)及 [CogVLM](https://github.com/zai-org/CogVLM/commits/?since=2024-05-03T16%3A00%3A00Z&until=2024-05-04T15%3A59%3A59Z)窗口限查。 | 受阻 | 两仓窗内默认分支空，研究档不足以重建 05-04 的全日原目录。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[2024 一方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，论文 0/20/40/60 页标 19/18/10/0，Blog 0/20 页标 2/0。 | 受阻 | 实得论文 47 对总数 52、Blog 2 对 31，论文目录相邻可见 05-02 和 05-23。完整历史日级段不足。 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 限窗主支](https://github.com/PaddlePaddle/ERNIE/commits/?since=2024-05-03T16%3A00%3A00Z&until=2024-05-04T15%3A59%3A59Z)、[ERNIE Bot 分发历史](https://pypi.org/project/erniebot/#history)，另查同窗 CDX 和[平台变更页](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)。 | 受阻 | SDK 无当窗发布且默认支限窗无提交，缺早期博客正文及完整发布段。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)、[初代工件](https://huggingface.co/XiaomiMiMo/MiMo-7B-RL)及[首篇原稿](https://arxiv.org/abs/2505.07608v1)确认其 MiMo 时间。 | 不适用 | MiMo 初代工件所属年份为 2025。 |
| SRC-MINIMAX | [研究 Blog 英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog)、双语 News 请求页标 8/9/10，[Agent 技术页](https://agent.minimax.io/docs/techblog)和[组织](https://github.com/MiniMax-AI)。 | 受阻 | 当前 News 参数版仍返同一近年可见项，未触及 2024-05 早历史。 |
| SRC-ARXIV | [当期官方日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)、[00:03Z 原榜](https://web.archive.org/web/20240504000304id_/https://arxiv.org/list/cs/new)与[13:34:43Z 原榜](https://web.archive.org/web/20240504133443id_/https://arxiv.org/list/cs/new)实际仍 05-03；当窗 DOI 0、OAI cs 无记录。 | 已检查 | 710 条原榜为上一轮，未当成本日候选。已用正控划定普通公告范围。 |

[日期、来源与具体排除记录](../_sources/daily-20240505/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本日准入材料。

## 4. 证据与知识整合

无。本日核实的主分支时间与公开 PR 是同一个局部兼容性案例，证据已经收录在来源附录。书稿的 tokenizer 资产与基座 checkpoint 交付原则无需修改。

## 5. 缺口与下一步

**本窗终态保留**

以下各项不用于正面证据、Books 或无遗漏断言。

- OpenAI Research、Google Research、Meta FAIR、Kimi、Z.ai、ERNIE、MiniMax 的历史完整日目录未恢复。各表行只代表实际取得的当前段、当期回放、具名原件或发布区间。可接受 05-04 可读的一方历史目录、明确包含原文身份和日期的技术发布或原公开工件。当原件可用时只恢复对应来源与角色。
- Seed 论文原 API 实回 47 对总 52，Blog 实回 2 对总 31。只有当期可读的缺项及原始日期会重开差额，不用年度表的空窗裁决缺项是否相关。
- 腾讯混元整源、已识别同族及已经停止的 OpenReview 身份保持原停止。只在解除对应停止且可读必要原件时处理本身份。

**窗外归属**

- Llama Cookbook #483 的公开 PR 在北京时间 05-02，主分支采用在当窗，后者只补版本角色。OpenAI SDK 1.25.2 原分发时间为 05-05T20:01Z，属北京时间 05-06。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

复核了 14 个每日源的实际区间与停止依据、三份窗内原榜的批次标签、前后正控及 DataCite 登记口径。复核 OpenAI #1393 的公开时间和纯文档 patch，Llama Cookbook #483 公开 PR 与主支采用的两个角色、#485 仅属教学材料，另核 Anthropic 产品事件时间、Seed 页尾差额与暂停入口。本日无可入选材料，未写 Books。以上是定点复核，旧日宽榜没有作为本日逐项队列。V3、两份 Markdown 的本地链接和空白检查通过。
