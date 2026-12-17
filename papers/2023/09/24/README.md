# Daily Research — 2023-09-24

**规范：** V3
**窗口：** 2023-09-23 ～ 2023-09-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:54:29+08:00

## 1. 结论

周六窗内捕获的 arXiv CS 原榜仍是 09-22 公告；同期规则和登记近邻支持无常规新批，不代表其他渠道无发布。两项当窗家族经独立复核：LangChain v0.0.300 分开并发扇出与全结果汇聚；Anthropic 的长文多选实验中，组合提示的均分改善可伴随末段退步。DeepMind 同日归档页未提供新的影响函数证据。两项均仅报告，没有 Books 写入；来源边界见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 的 2023-09 XML 条目，近邻 09-19 及 09-25；另对照 [Research](https://openai.com/research/) 与具名图像、语音条目 | 已检查 | 停于实际 News RSS 和具名原件，不把 RSS 当全站历史快照 |
| SRC-ANTHROPIC | [作者 Newsroom 的历史段](https://www.anthropic.com/news?subjects=alignment)从 09-19 RSP 至 09-25 Amazon；09-23 [长文召回](https://www.anthropic.com/news/prompting-long-context)恢复原文及 70K、95K 原图 | 已检查 | 只限已恢复的公开目录和具名原件，不将现代 Research 列表当同期全集 |
| SRC-GOOGLE-AI | [Google Research 9 月档](https://research.google/blog/2023/09/) 09-21 至 09-26；[DeepMind 09-23 研究页](https://deepmind.google/research/publications/56635/)与五月作者稿归并；[同期出版物 JSON](../_sources/daily-20230924/DISCOVERY.md#机构目录与工件补查)为年份级 | 受阻 | 已核博客和具名论文；同期出版物清单没有可作日级首公开凭据的字段 |
| SRC-META-AI | [FAIR 出版入口](https://ai.meta.com/research/publications/)，历史筛选页回放未取；核 CoVe、编译优化，另核两窗内 [Llama 主线唯一变更](https://github.com/facebookresearch/llama/commit/4660bd3b288d1beabe68bb724dfe18d2d55e768b) | 受阻 | 主线变更仅恢复下载；外部保留是 FAIR 同期出版清单或具名首发，不是未读补丁 |
| SRC-QWEN | [Qwen News](https://github.com/QwenLM/Qwen#news-and-updates)夹于 09-12、09-25；两窗 Qwen / Qwen-VL 主线结果 0 / 1；本窗 [VL 确版](https://github.com/QwenLM/Qwen-VL/commit/a1f5e1f7aed3b2925db10775d98237aaa745ab7b)仅改一处标题层级 | 已检查 | 仅限作者公告和所列主线；09-24 上传疑点不提前放本窗 |
| SRC-DEEPSEEK | [现站](https://www.deepseek.com/en/)和 [DeepSeek-Coder 作者仓元数据](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)；后者创建于 10-20 | 受阻 | 缺可切分的 2023-09 同期作者研究档或具名原件；仓库日期不否定其它研究 |
| SRC-MOONSHOT | [作者历程](https://www.moonshot.cn/about/)、官方仓与日期补查，见[来源记录](../_sources/daily-20230924/DISCOVERY.md#机构目录与工件补查) | 受阻 | 缺当期原件；不将组织已存在判作不适用 |
| SRC-TENCENT-HUNYUAN | 按原授权暂停，未访问 | 受阻 | 仅在用户授权后重开，不计零命中 |
| SRC-ZAI | [正式发布页](https://docs.z.ai/release-notes/new-released)、ChatGLM2-6B/ChatGLM-6B 的两窗主线，均无提交；[ChatGLM2-6B Activity](https://github.com/zai-org/ChatGLM2-6B/activity)可验 09-11 和 10-27 近邻 | 受阻 | 缺作者 Research 同期可读清单或其他具名原件；不以现代 release notes 否定所有旧项目 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 的 2023 EN 论文 API 11/11、无下一页；按北京时间查标日，09-09 AudioLDM 2 与 10-20 SALMONN 夹窗 | 受阻 | 论文目录切片已核；技术博客的 US/CN 2023 入口均空，需可读历史目录或正文，不据空响应报零 |
| SRC-BAIDU-ERNIE | [千帆平台更新 2023 年 9 月段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)：09-22 训练与部署和 09-25 插件 API 夹窗；Paddle ERNIE 两窗主线无提交 | 已检查 | 平台日志与作者分支内无本窗项；不把 2024 年 09-24 的 ERNIE 4.0 Turbo 事件移入 2023 |
| SRC-XIAOMI-MIMO | [该模型官方仓](https://github.com/XiaomiMiMo/MiMo#updates) 的系列早期发布在 2025 | 不适用 | 仅限登记的 MiMo 系列，不推其它小米研究团队 |
| SRC-MINIMAX | [MiniMax Blog](https://www.minimax.io/blog)、About、同期 CDX 及具名检索，未取得 2023-09 目录正文 | 受阻 | 需同期作者发布、首发工件或可定日归档 |
| SRC-ARXIV | [窗内回放](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)三栏均为 09-22；[同期公告规则与查询对照](../_sources/daily-20230924/DISCOVERY.md#arxiv) | 已检查 | 无常规批的判断限所核机制和原榜；不排除未归档例外事件 |
| 表外：[LangChain](https://github.com/langchain-ai/langchain/releases/tag/v0.0.300) | 版本通知、分发时间、两条检索增量的前后标签；其他六个相关包同窗发布查漏见 [来源记录](../_sources/daily-20230924/DISCOVERY.md#表外运行时与-agent-发布) | 已检查 | 只核本版本改动，不把包索引当代码主分支和全生态发布全集 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LangChain v0.0.300 检索异步变更](https://github.com/langchain-ai/langchain/releases/tag/v0.0.300) | 2023-09-23 | 将多查询及多检索器的等待改成各自的并发扇出，仍等待完整候选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：确版实现例；不新增 Ch76 已有的并发与汇聚边界 |
| [Anthropic：Claude 长上下文提示对照](https://www.anthropic.com/news/prompting-long-context) | 2023-09-23 | 拆开摘引、同文示例与答案位置，显示均分改善和同位置退步可以并存；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定模型、题集和模板下的实证，不重写位置或筛选规则 |

## 4. 证据与知识整合

### [LangChain v0.0.300 检索异步变更](https://github.com/langchain-ai/langchain/releases/tag/v0.0.300)

[v0.0.299 MergerRetriever](https://github.com/langchain-ai/langchain/blob/v0.0.299/libs/langchain/langchain/retrievers/merger_retriever.py#L89) 在异步函数里逐个 await；[v0.0.300](https://github.com/langchain-ai/langchain/blob/v0.0.300/libs/langchain/langchain/retrievers/merger_retriever.py#L90) 用一次 gather 对同一 query 派发多个检索器，等待结果后仍交织合并，不按响应先后决定名次。另一个 [MultiQueryRetriever 差额](https://github.com/langchain-ai/langchain/blob/v0.0.300/libs/langchain/langchain/retrievers/multi_query.py#L90) 是先异步生成多个 query，再并发调用同一检索器，最后展平、取去重并集；不是把生成和检索重叠，也没有改变同步入口。两条路径均不是 quorum、流式首结果、明确的并发上限或失败后部分返回合同；依赖慢分支、后端限额与汇聚费用，没有同负载性能实验。Ch76 [分布式证据汇聚](../../../../books/part-07-agent/76-rag.md#分布式证据汇聚应按-sufficiency-收敛而不是等待所有节点)已给出全收齐与有条件先收敛的边界；本版本只给出历史实现例，不写 Books。

同一版本两项正确性修订不重复评分：[默认 refine prompt](https://github.com/langchain-ai/langchain/pull/10928.patch)从字面字符串改为传入模板变量，恢复该默认对话分支对待补材料的消费；[SQL chat history](https://github.com/langchain-ai/langchain/pull/10869.patch)在按 session 过滤后加 `id ASC`，固定该后端读出顺序，不保证它等于跨后端的事件时间。两者由确版补丁支持，不外推全链质量或全后端迁移。

### [Anthropic：Claude 长上下文提示对照](https://www.anthropic.com/news/prompting-long-context)

采用标日 09-23 的作者原文，Evaluation、Results 与两张原始表。四选一题由模型从同一期公报选段生成；把目标片段置首、中、尾，并用其他片段拼成长文。用正确短段先筛去约一成 Instant 1.2 答错的题；用不含目标证据的随机段仍答对约 34%，高于四选一的 25%。这是选后人口上的受控诊断，既有题面捷径也有作者自报的错标，不能把其正确率解释成所有文档上的真实证据召回。

[95K 原表](https://assets.claude.com/d8f6e82f34d694395cb24fee8265d5b4ac28759f.png)标题为 n=395：Instant 1.2 基线均分 76.6%，同文五例加先摘引后答为 79.6%，中段 72%→79% 但末段 91%→88%；Claude 2 仅对比基线和这组联合设置，均分 93.9%→96.1%，不能拆给单项。[70K 原表](https://assets.claude.com/6a76b74a871eff3c91334df78f6f1b57d189e329.png)标题为 n=388：Instant 1.2 只加摘引，均分 85.7% 持平且中段 87%→85%；两例加摘引 89.2% 与五例加摘引 89.3% 很近，不推例数单调或显著性。篇幅以 Results 原表为准；附加输入/输出 tokens 与实际延迟未量化。结论是按位置和同一题集比较提示变体，而非强制先摘引。[Ch75 的位置敏感性](../../../../books/part-07-agent/75-context.md#为什么全塞进去会失败)已明确不能推广固定排序，[Ch66 的选后评测人口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dataset-是受治理的评估资产)亦已分开筛选与全分布。保留为历史受限对照，不改两处规则。

## 5. 缺口与下一步

- 本窗终态保留项：Google Research 的同期目录仅有年份；FAIR、DeepSeek、Moonshot、智谱、Seed 技术博客和 MiniMax 缺可定日的同期清单或具名首发。只在获得对应官方原件或带日期归档时重开 §2 对应行，不用于正面证据、Books 或无遗漏断言。
- 本窗终态保留项：腾讯混元维持原授权暂停，无新授权不重开。arXiv 下一常规批的 09-25 精确回放并不划入本窗；只有取得足以证明本窗有异常公告或版本的官方原件，才重开本日 arXiv，不以邻日登记代正文，也不用于无遗漏断言。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

核两项候选的原始日期、确版实现/原图、评分和 Books 落点；查异步扇出未改变全量汇聚、联合提示不支持单因素归因及末段退步。核两个正确性修订；具名核 DeepMind 重复、Meta Llama 下载变更和 Qwen-VL 标题编辑，分层抽查 Google Blog 与百度日期边界、Seed 论文与技术博客范围差别、周末 CS 栏头及登记阳性对照。未重读全月论文目录、相邻日旧批或所有包版本。机构证据不足的部分单列，未写 Books。

结论：通过
