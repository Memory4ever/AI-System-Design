# Daily Research — 2023-08-19

**规范：** V3
**窗口：** 2023-08-18 ～ 2023-08-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:24:29+08:00

## 1. 结论

08-18 常规 arXiv 公告受官方延期影响，实取邻榜仍是 08-17 批次。三条候选分别核实了 Unicode grammar 的增量状态、benchmark 的分阶段计量和 IP-Adapter SDXL 的兼容接口，Books 已有覆盖，无需改书。#2626 同一确版的 scratch 修订单独归因；GGUF README 预告不算格式上线。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗无条目，相邻日期为 08-01、08-15、08-16、08-22 内的最近条目 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)实际点到末页，日期从 [10-04 AI 评价](https://www.anthropic.com/research/evaluating-ai-systems)跳至 [08-08 influence functions](https://www.anthropic.com/research/influence-functions)；[新闻 alignment 切片](https://www.anthropic.com/news?subjects=alignment)及 [08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)未见窗内事件 | 已检查 | 限可遍历作者研究档及 News 抽样 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；唯一同月档日标 [08-18 AVIS 博客](https://research.google/blog/autonomous-visual-information-seeking-with-large-language-models/)与 [2306.08129v1](https://arxiv.org/html/2306.08129v1#S4)为同工作，关键数字均在旧 v1 | 已检查 | 限月档和出版页可复取范围，不宣称 Google 历史全档 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；第 25 页由 08-19 越至 08-14，本窗无日标 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)有效末页，显示两项都在 08-17；HF 基座及 Chat 提交档 30/36 条，窗内均无 | 已检查 | 限两可见权重制品与主线 |
| SRC-DEEPSEEK | [组织早期仓库接口](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5) 403；[组织 GitHub HTML](https://github.com/orgs/deepseek-ai/repositories?type=all)可读；具名 [DeepSeek-Coder 主线](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)有效 ref、当窗空，官网同期 exact CDX 空 | 受阻 | 需可枚举同日的官方目录或具名研究原件，代码仓空不判机构零命中 |
| SRC-MOONSHOT | [早期网站仓默认分支](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z) 有效 `4501715…`，无条目与续页，官网同期 exact CDX 空 | 受阻 | 需当期网站部署、博客或带日期的作者原件 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)有效 `cb8e8b4…`，空分组、无续页；Research 同期 exact CDX 空 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)与[仓库默认分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)；有效 `c5d8c03…`，空且末页；同期技术博客 CDX 空 | 受阻 | 需技术博客、同期具名研究；后续项目线与平台日志不代替研究覆盖 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)取到的 ISO 日期最早 2025-10-27；同期 exact CDX 空 | 受阻 | 要求 2023-08-18 同期可读归档或具名作者材料；晚近日期只能说明当前切片边界 |
| SRC-ARXIV | [延期通知](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)取消美东周四常规公告；本窗 [08-18 10:07:37Z 快照](https://web.archive.org/web/20230818100737id_/https://arxiv.org/list/cs/new)仍为 08-17 的三段、481 项；DataCite 同窗补检空 | 已检查 | 限常规公告、实取原榜和索引；异常修订公告或具名日期反证再定点重开 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-17T16%3A00%3A00Z&until=2023-08-18T16%3A00%3A00Z)；15 项，窗内 8，末页；#2553/#2626 合入与 release 二次对齐，GGUF 仅 README 预告，排除样本见来源记录 | 已检查 | 只签静态确版，不签运行安全或性能 |

[发现和本日恢复记录](../_sources/daily-20230819/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #2553 Unicode grammar 修订](https://github.com/ggml-org/llama.cpp/pull/2553#event-10124785681) | 2023-08-18 | grammar 状态不只含规则栈，还需维持跨 token 的部分字符状态；2 + 2 + 2 = 6（正确性变化） | 深入完成 | 已有覆盖：`INFER-SGLANG`，[Ch51 结构化约束状态](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state)；增量字符状态由 Ch11 明确承载 |
| [llama.cpp #2626 benchmark 示例](https://github.com/ggml-org/llama.cpp/pull/2626#event-10128708176) | 2023-08-18 | 示例把 prompt processing 与生成分开测，避免用一个混合速率选择执行配置；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 吞吐口径](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#throughput-与-goodput)；scratch 仅为同确版另项 |
| [IP-Adapter SDXL 制品](https://huggingface.co/h94/IP-Adapter/commit/c8a452fe3981dfbf208ecaeb26b0e19a9fbdb6ff) | 2023-08-18 | 重要修订：同一图像条件机制并非可直接跨底座迁移；SDXL 需要自己的 checkpoint、processor 和 pooled text 条件接口；不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 消费者适配](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#消费者适配冻结权重之外还会变化什么)；旧底座的适配器不能单独认证新消费者 |

## 4. 证据与知识整合

### [llama.cpp #2553 Unicode grammar 修订](https://github.com/ggml-org/llama.cpp/pull/2553#event-10124785681)

确版 604b8bd；[release](https://github.com/ggml-org/llama.cpp/releases/tag/master-604b8bd) UTC 08-18 00:25:29Z、合入 UTC 08-17 23:54:44Z，均不跨北京窗口。补丁使候选检查与已接受 token 状态携带未完成 UTF-8 状态，而不把每个 token 字节片段当独立已解码字符。这里只采用静态状态边界；[Ch51 结构化生成状态](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state)已有选中后推进与拒绝/回退状态，[Ch11 Tokenizer](../../../../books/part-02-model/11-tokenizer.md)已有增量字节解码。此处是已有机制的具名对照，不另改 Books。

### [llama.cpp #2626 benchmark 示例](https://github.com/ggml-org/llama.cpp/pull/2626#event-10128708176)

确版 097e121；[release](https://github.com/ggml-org/llama.cpp/releases/tag/master-097e121) UTC 08-18 11:20:42Z。原补丁系列含独立 prompt/generation 测量、重复统计、环境信息及 scratch 配置变更。没有证据表明此版本有端到端加速；工具输出是运行条件下的测量，不是用户请求级 SLO。Ch42 [吞吐口径](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#throughput-与-goodput)已分处理输入、生成与可见交付三种分子，作者侧看不需因该示例再改定义。

### [IP-Adapter SDXL 制品](https://huggingface.co/h94/IP-Adapter/commit/c8a452fe3981dfbf208ecaeb26b0e19a9fbdb6ff)

官方发布日志写 08-18，HF exact commit 为 08-18 07:41:08Z，新增 SDXL checkpoint；[GitHub 确版补丁](https://github.com/tencent-ailab/IP-Adapter/commit/ca2e4a380bdab821ef8c41647754081432cb3512)区分 SDXL 专用 adapter 包装与既有图像条件处理，并将 pooled text 条件传入 SDXL pipeline。源代码与制品共同证明支持目标底座的实现接口变化，不证明原 1.x checkpoint 可在 SDXL 无转换使用、更不等超出官方 demo 的质量验证。此条只查具名项目，不恢复暂停的混元来源。

## 5. 缺口与下一步

- **本窗终态保留项：** DeepSeek、Moonshot、智谱、Seed、百度 ERNIE 与 MiniMax 缺当窗完整官方目录或带可信日期的具名原件，分别定位在 §2。现行分支、Seed 11 项和发布近邻仅支持所取范围；同期 CDX 空不证明无发布。新原件到达后只重开相应 §2 行及源记录，未取到的材料不用于正面证据，不进入 Books，不支持无遗漏断言。混元按授权暂停，不作覆盖承诺。

## 6. 复核

复核者：Codex 主线程（非原作者；来源补记与确版变更按交叉回执验收）

结论：通过

复取 #2553、#2626 两个主线补丁与 release 时钟，核候选试算/接受推进的增量字符状态、独立 `pp` 和 `tg` 场景及重复统计；复取 SDXL 权重提交、作者日标和 pooled text 的确版代码。三条候选的证据与 Books 处置分别核过，候选日期不变，无 Books 写入。以官方延期与本窗回放限定旧榜，不把 481 个邻日条目当本窗样本；查 Anthropic 实际分页停止点、Google 当窗日标及六月 AVIS v1 结果，标题或图注差异不是增量结论。重读 #2626 确版 diff 证实 `MEM_REQ_SCRATCH0(n_ctx)` 由静态表改为每调用构造，不归因于计量功能，也不据此声明加速。复取范围及排除样例见[来源记录](../_sources/daily-20230819/DISCOVERY.md#独立局部回执与补证)，未覆盖部分按 §5 保留。
