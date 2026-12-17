# Daily Research — 2023-08-13

**规范：** V3
**窗口：** 2023-08-12 ～ 2023-08-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T09:53:00+08:00

## 1. 结论

本窗没有常规 arXiv 公告；实际回放的两份窗内 CS 榜仍显示上一批。经独立复核保留 2 个家族：llama.cpp 修正写错阶段的观测字段；Qwen-7B 公开新对照并删去量化能显著提速的泛化说法。Ch42、Ch54 已区分对应的计量边界，不改书。机构历史档案缺口不等于无发布。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 解析 1,470 个日期条目，转北京时间；邻项为 08-01 Confidence-Building Measures 和 08-15 GPT-4 内容审核 | 已检查 | 限公开 RSS，不外推非 RSS 条目 |
| SRC-ANTHROPIC | [新闻历史切片](https://www.anthropic.com/news?subjects=alignment) 08-09 Claude Instant 1.2、08-15 SKT；[8 月研究具名原件](https://www.anthropic.com/research/influence-functions) 08-08，官方域 08-12 前后按预训练、对齐、推理补查 | 已检查 | 未见本窗落窗原件，限可恢复栏目与目标主题 |
| SRC-GOOGLE-AI | [Google Research 8 月归档](https://research.google/blog/2023/08/)两页，末页日期 08-03、08-08、08-09；[DeepMind 博客](https://deepmind.google/blog/page/10/)的 SynthID 与 RT-2 原件不在本窗，[出版目录第 9–10 页](https://deepmind.google/research/publications/page/9/)邻项 08-04 和 08-19 | 受阻 | 已检查两个博客、DeepMind 出版切片；Google Research 完整研究目录的当日记录未恢复 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)在同一页越过 08-11 到 08-14；没有 08-12 日期条目 | 已检查 | 限现行带日期的出版目录切片，不作未收录制品无发布结论 |
| SRC-QWEN | [初代发布日志](https://github.com/QwenLM/Qwen#news-and-updates)与[确切主线日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-11T16%3A00%3A00Z&until=2023-08-12T16%3A00%3A00Z)实取 5 个显示项，按带时区字段保留当日 3 项：实质性 README 评测及其 merge 一家族、另 1 个聊天/SSE wrapper | 已检查 | 限已公开主线与作者日志，不外推其他制品 |
| SRC-DEEPSEEK | [公开仓库按创建时间排序的前五项](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=5)首个 DeepSeek-Coder 10-20；站点限定日期和主题检索无具名本窗原件 | 受阻 | 创建时间不是首公开时间，缺早期官方研究或制品日档 |
| SRC-MOONSHOT | [团队最早仓库](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=5)含 3 月团队网站仓；该仓的目标 UTC 带 [commits API](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?since=2023-08-11T16:00:00Z&until=2023-08-12T16:00:00Z)为空；[现行平台博客](https://platform.kimi.com/blog)无同期日档 | 受阻 | 空提交不能证明官网没有部署或其他渠道没有发布 |
| SRC-TENCENT-HUNYUAN | 依用户授权仍暂停 | 受阻 | 不访问，不记零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)定点查历史；[ChatGLM2 初代作者发布史](https://github.com/zai-org/ChatGLM2-6B#更新信息)与[主分支日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-11T16%3A00%3A00Z&until=2023-08-12T16%3A00%3A00Z)没有本窗已知发行，后者实际空 | 受阻 | 该项目切片不能代替 2023 年机构研究目录 |
| SRC-BYTEDANCE-SEED | [2023 论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US` 返回 11/11、无续页，日期邻项 06-13 PolyVoice 和 08-28 MagicEdit | 受阻 | 当前读取的论文切片无窗内命中，不能代替同期技术博客 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)定点查同期；[千帆变更史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)目标日期无明确记录 | 受阻 | 平台日志不能证明当期文心研究目录已覆盖 |
| SRC-XIAOMI-MIMO | [小米技术开源与里程碑](https://tech.mi.com/opensource)与[官方发布仓](https://github.com/XiaomiMiMo/MiMo)指向 2025 年该系列发布 | 不适用 | 不外推 2023 年其他小米研究 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)与[中文技术入口](https://www.minimaxi.com/blog)定点查 08-12 主线；公司[较晚公开披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf)只用于查已知 2023 发布节点 | 受阻 | 缺同期技术博客和原始发布记录，不由回顾推断无事件 |
| SRC-ARXIV | [同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)；两份[窗内原榜](https://web.archive.org/web/20230812013305id_/https://arxiv.org/list/cs/new)三段同标 08-11，共 416，随后 [08-14 原榜](https://web.archive.org/web/20230814095054id_/https://arxiv.org/list/cs/new)共 418；未用 Catchup | 已检查 | 限正常公告与实际回放证据；异常批次恢复条件见 §5 |
| SRC-LLAMA-CPP | [本窗上游主线](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2023-08-11T16:00:00Z&until=2023-08-12T16:00:00Z&per_page=100)返回 2 条，核对应 release 和关键 diff | 已检查 | 保留指标纠错；模型转换示例仅是该版兼容性扩展 |

具体日期、源范围和筛选见[本窗发现记录](../_sources/daily-20230813/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp `master-53dc399`](https://github.com/ggml-org/llama.cpp/releases/tag/master-53dc399) | 2023-08-12 | 输出计数被填进 prompt 字段，影响序列化消费者的阶段计量；1 + 2 + 2 = 5，因正确性修复对受影响路径深入 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE` [Ch42 吞吐口径](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#throughput-与-goodput) |
| [Qwen-7B 量化证据修订](https://github.com/QwenLM/Qwen/pull/180) | 2023-08-12 | 重要修订：08-03 权重家族删去未经匹配测速支持的泛化结论，补入执行配置、生成计量和显存峰值；不重复评分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 容量与带宽](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) |

## 4. 证据与知识整合

### [llama.cpp `master-53dc399`](https://github.com/ggml-org/llama.cpp/releases/tag/master-53dc399)

[确版 Release API](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-53dc399) 的 `published_at` 为 `2023-08-11T23:06:27Z`，对应北京 08-12；[PR #2579](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2579) 的合入较早，仍是同一发布家族。对读[精确补丁](https://github.com/ggml-org/llama.cpp/commit/53dc399472d5bd35ee739b865e843b1996bd3814)，`format_timings` 中 `prompt_n` 从 `timings.n_eval` 换成 `timings.n_p_eval`，同一版本还删除了顶层 `tokens_predicted`。这是同一 JSON 接口涉及的两个不同变化：字段值对应的阶段恢复正确；读取旧顶层字段的客户端需要兼容处理。已输出的 `prompt_per_second` 原本便使用 `n_p_eval`，不受这次替换改变。

如果一个外部仪表板自己用 `prompt_n/prompt_ms`，在假设处理 128 个输入位置而生成 8 个 token 的请求上，会用 8 而非 128 作分子；这只是说明错误传递的反例，未运行旧服务或压测。代码差异足以证明阶段绑定错误，不证明实际客户受到影响、任何吞吐变化，或 `n_p_eval` 等于用户提交的 prompt 长度。后续若遇 prefix 复用仍须核哪些位置真正执行。

**Books 已有覆盖。** [Ch42「Throughput 与 Goodput」](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#throughput-与-goodput) 已明定分子是处理输入位置、生成 token 或交付可见 token 的哪一种。该确版是阶段标签失真导致误读的具体反例，没有改变指标计算逻辑或长期设计判定，本次不改书稿。

### [Qwen-7B 量化证据修订](https://github.com/QwenLM/Qwen/pull/180)

官方 PR #180 于 08-12 北京 17:48:17 合入；审阅对象为 [af6486a0 的双语 README 差异](https://github.com/QwenLM/Qwen/commit/af6486a0a9c2fd1eec9f7b5404f0527c909baa77.patch)。对比前态，MMLU 结果不变，原本泛称量化能提升推理效率的语句被收窄为降低显存开销；另加 BF16、bitsandbytes Int8/NF4 的分阶段实测。单张 A100-SXM4-80G、PyTorch 2.0.1、CUDA 11.8，英语确版表的速度来自输入 1 token、生成 2048 tokens 的平均，三种精度都分别列 FlashAttention 开/关。两种量化相对同列 BF16 均较慢，同时所测加载和两个序列形状的显存更低。显存峰值使用输入 2048/输出 1 与输入 1/输出 8192 两个工作点，不能与测速表合用以估算同形状速度或内存。中英文表头对速度单位表达不一致，不采用绝对速率；没有同条件的短输出/高并发/线上 SLO、重复运行分布或分项算子归因可推。

**Books 已有覆盖。** [Ch54「装得下之后，还要检查搬得动」](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动)已把驻留字节、每步流量、解包和执行延迟分开。新证据只证实一个确版测点上这两种量化配置的显存与速度方向不同，不证明低位宽都变慢；不复制相同论点或将该确版测量补到 08-03 首发。

## 5. 缺口与下一步

- **本窗无剩余的具名审阅待办。** [§2](#2-来源覆盖)的原始入口和可取得的替代切片已按当前主题边界止步；以下为终态保留项，不用于正面证据、Books 或无遗漏断言。
- **机构历史档保留。** Google Research 缺当日论文目录（博客、DeepMind 出版切片不是该目录）；DeepSeek、Moonshot、智谱及 MiniMax 缺当期技术发布档或同日具名原件；Seed 缺同期技术博客，已取完整的现行 2023 论文返回切片；ERNIE 缺同期研究档，平台日志和主分支不等于研究档。取得北京 08-12 的官方目录快照、带公开时点的制品记录或具名作者原件时，只重开 §2 对应源。
- **arXiv 异常批次与授权。** 同期官方临时公告或邮件原件若证明窗内另有批次，只重开相关分类；不将邻批或索引空结果作本窗新发。腾讯混元只在另有授权时重开，不访问、不计覆盖。

## 6. 复核

复核者：Codex 独立复核会话（非正文或 Books 作者）

结论：通过

- **来源与停止点：** 复取 [01:04:50Z](https://web.archive.org/web/20230812010450id_/https://arxiv.org/list/cs/new)、[01:33:05Z](https://web.archive.org/web/20230812013305id_/https://arxiv.org/list/cs/new) 两份窗内原页，同为 416 项且三段均标 08-11；[窗前 08-11 10:44:55Z 原页](https://web.archive.org/web/20230811104455id_/https://arxiv.org/list/cs/new)也呈现这批，窗后 08-14 为 418 项。同期日历没有当窗常规批次；未把两份邻榜派作筛选队列。独立抽核 OpenAI RSS、Anthropic 具名原件、Google 月档尾页 / DeepMind 出版第 9 页、Meta 第 25 页、Seed 无续页论文切片，以及 Qwen、ChatGLM2 与 ERNIE 的公开分支替代路径；仅核这些切片，未声称恢复机构全部日档。
- **候选 2/2、具名排除 2/2：** [llama.cpp 发布页](https://github.com/ggml-org/llama.cpp/releases/tag/master-53dc399)的发布时间与正文一致；直连 REST 限流后，由 GitHub PR 元数据核实 [#2579](https://github.com/ggml-org/llama.cpp/pull/2579) 合入提交与确版匹配。对读补丁确认只修正该字段的阶段绑定、原速率公式不变，另有旧顶层字段删除。确认 [Qwen #180](https://github.com/QwenLM/Qwen/pull/180) 已入 §3–4：同卡受限对照支持省显存不等于更快，MMLU 分数不是此次新增，速度单位冲突不强行换算。抽核 [#2559](https://github.com/ggml-org/llama.cpp/commit/b19edd54d5.patch) 是将特定制品转为既有 GGML 格式，[Qwen wrapper](https://github.com/QwenLM/Qwen/commit/3006ef34e99a09b02e1fed3b3076b2de2a183cd9)仅接现有聊天接口；两者的窄排除成立。
- **Books：** 核实 Ch42 已要求区分处理输入位置、生成和交付三种吞吐分子；Ch54 已区分驻留字节、每步流量和解包成本。两项均已有覆盖，无需书稿变更。V3 校验仅检查结构与一致性。
