# Daily Research — 2023-08-14

**规范：** V3
**窗口：** 2023-08-13 ～ 2023-08-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:13:27+08:00

## 1. 结论

北京时间周日窗内没有常规 arXiv 公告，实取原榜仍是上一批。两个家族完成了确版审阅及独立复核：llama.cpp 的量化矩阵乘写回修订由 Ch49 的验收原则覆盖；Qwen wrapper 同家族修订留下了 schema 枚举与请求处理不一致的历史例，Ch51 已覆盖。未改 Books。缺失机构历史档案只保留恢复条件，不算零命中或无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 条带日期项；北京时间相邻 08-01 和 08-15 | 已检查 | 限公开 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News 切片](https://www.anthropic.com/news?subjects=alignment)与官网限定模型/对齐检索；同期具名原件 influence functions、Claude Instant、SKT 均窗外 | 已检查 | 限可恢复目录、官方原件及目标主题 |
| SRC-GOOGLE-AI | [Google 8 月博客](https://research.google/blog/2023/08/)两页、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)跨过 08-13；[DeepMind Blog](https://deepmind.google/blog/page/10/)和官网主题补检未见本窗具名原件 | 受阻 | Google Research 完整同期论文目录未恢复 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)从 08-14 越至 08-11 | 已检查 | 限返回的带日期出版条目 |
| SRC-QWEN | [Qwen 主分支切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-12T16%3A00%3A00Z&until=2023-08-13T16%3A00%3A00Z)，16 个展示结果，转换后 12 条在窗；核 #177、#181 与独立 README 改动 | 已检查 | 限公开主线与精确 PR |
| SRC-DEEPSEEK | 官网/官方组织替代页可读，仓库 REST 403；同期 URL 的 CDX 为有效空结果 | 受阻 | 缺同期日档或具名官方原件 |
| SRC-MOONSHOT | [早期网站仓 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-12T16%3A00%3A00Z&until=2023-08-13T16%3A00%3A00Z)无提交、无续页；平台博客未见历史切片、站点 CDX 空 | 受阻 | 分支记录不代替同期部署和其他发布 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | Research 页面可达但 CDX 空；[ChatGLM2 主线日切片](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-12T16%3A00%3A00Z&until=2023-08-13T16%3A00%3A00Z)为空、无续页 | 受阻 | 主线切片不替代机构目录 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)返回 11/11、无续页，相邻为 06-13 PolyVoice 与 08-28 MagicEdit | 受阻 | 当期技术博客未恢复 |
| SRC-BAIDU-ERNIE | [千帆变更档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[技术博客](https://ernie.baidu.com/blog/zh/)与仓库默认分支替代路径已查；CDX 空 | 受阻 | 未取到同期研究日档 |
| SRC-XIAOMI-MIMO | [系列官方首代仓库](https://github.com/XiaomiMiMo/MiMo)发布史始于 2025 | 不适用 | 不外推早期小米其他团队研究 |
| SRC-MINIMAX | 英文、[中文技术入口](https://www.minimaxi.com/blog)与官方域日期/主题补检，英文博客同期 URL 的 CDX 空 | 受阻 | 未取到同期模型技术发布档 |
| SRC-ARXIV | [北京时间窗内原榜](https://web.archive.org/web/20230813060231id_/https://arxiv.org/list/cs/new)三段均标 08-11，416 条；同窗无常规公告 | 已检查 | 限常规公告和实际快照，异常批次只凭官方公告/邮件重开 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-12T16%3A00%3A00Z&until=2023-08-13T16%3A00%3A00Z)两条；对读 #2590、#2594 及确版补丁 | 已检查 | 不以合并或 PR 构建测试推定运行效果 |

[本窗发现记录](../_sources/daily-20230814/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp master-f64d44a](https://github.com/ggml-org/llama.cpp/releases/tag/master-f64d44a) | 2023-08-13 | 量化矩阵乘尾块需要按实际逻辑输出范围验证写回；2 + 1 + 2 = 5（正确性修复深入） | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 Build-time 与 Runtime-time](../../../../books/part-05-inference-system/49-tensorrt-llm.md#build-time-与-runtime-time) |
| [Qwen-7B wrapper #177 合入](https://github.com/QwenLM/Qwen/pull/177#event-10079275061) | 2023-08-13 | 同家族重要修订：服务 schema 可接收的角色与该确版 handler 实际接纳的历史不同；不重复评分 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 对适配前声明与实际行为分责](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数) |

## 4. 证据与知识整合

### [llama.cpp master-f64d44a](https://github.com/ggml-org/llama.cpp/releases/tag/master-f64d44a)

Release 页的 `relative-time` 为 `2023-08-12T22:53:07Z`（北京 08-13 06:53:07）；同页 2024-11-07 字段属于 tag commit 验签，不是发布时间。[PR #2590](https://github.com/ggml-org/llama.cpp/pull/2590)是较早的开发讨论，本窗记录的是确版制品。对读[确版投递差异](https://github.com/ggml-org/llama.cpp/commit/f64d44a9b9581cd58f7ec40f4fa1c3ca5ca18e1e)和前态：`ggml-cuda.cu` 的 MMQ 写回按每个实际输出位置核验合法行，列边界保持独立；设备编译按目标架构与量化类型减少无关模板配置。这是两个不同变化，构建时间或二进制大小下降不能证明写回正确性，也不能推断 runtime 速度。作者只报告单机构建对照和 OpenLLaMA 3B 修复范围，未披露匹配的端到端服务负载、并发、精度分层和 SLO；本报告未运行旧实现。防御性验收应绑定 GPU 架构、量化格式和受支持的逻辑形状，分别核数值回归、内存安全检查与回退，证据不支持全部形状或设备均已通过。

**Books 已有覆盖。** Ch49「Build-time 与 Runtime-time」已把 kernel 要求、GPU 能力和实际 shape limit 绑到交付物，并用另一个 llama.cpp 分派修订解释为什么按配置列出的行区间不能替代按 shape 得到的真实区间。其「Lowering 与低精度执行都需要可回归的 Commit Boundary」已分离编译、数值等价、真实负载与失败回退。此次为同一验收原则的局部反例，不要求新 owner 或修改正文，不将两种具体 bug 当作同一实现。

### [Qwen-7B wrapper #177 合入](https://github.com/QwenLM/Qwen/pull/177#event-10079275061)

原 PR 的合并事件 `2023-08-13T07:43:53Z` 指向确版 `7741635`，与 08-12 已记录的初版 wrapper 是同一材料家族。对读 [PR 变更](https://github.com/QwenLM/Qwen/pull/177.patch) 的第 7、8 个提交和[合入源码](https://github.com/QwenLM/Qwen/blob/77416359118be131920b4e88db588bde3691201e/openai_api.py#L54)：补充无效历史的显式拒绝，同时停用把 `system` 内容处理到请求文本的旧路径；请求角色枚举没有同步收窄。此处只是静态接口契约证据，不推断模型的对齐能力、所有客户端的兼容性或线上影响。不将新增的 Python 调用例当成调度机制。

这个版本不是静默丢弃任意 `system` 消息：schema 解析接受枚举值，但确版 handler 要求结尾为 `user`、此前由 `user`/`assistant` 成对交替，否则拒绝并返回 400；没有执行实际请求，只确认代码路径。**Books 已有覆盖。** `INFER-SGLANG` [Ch51「Framework 到 Engine 的配置适配不能静默丢弃参数」](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)已区分声明 schema、实际消费和可观察的兼容失败；该发布只是这一原则的历史例，不新增一般适配机制。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Research 缺当日完整论文目录；DeepSeek、Moonshot、智谱、文心和 MiniMax 缺同期研究发布史；Seed 缺同期技术博客，现行论文档不是博客。准确 URL 的 CDX 空和可读替代页的覆盖边界详见 [DISCOVERY](../_sources/daily-20230814/DISCOVERY.md)。不支持正面证据、Books 或无遗漏断言。只在取得同窗官方快照、具名作者原件或可核公开制品记录时定点重开相应源；arXiv 例外须取得同窗公告原件。混元仅在明确解除暂停时重开。

## 6. 复核

复核者：主会话（非报告原作者）

结论：通过

核同期周末公告、08-13 回放原榜三段的 08-11 标题与窗后原榜切至 08-14；原榜既没有当窗大类队列，也未用 Catchup。机构分层回对 RSS 1,470 记录及 08-01/15 两邻、Meta 实际 p25 的 08-14/11 跳点、Seed 11/11 的无续页回执，并确认 Moonshot 和 ChatGLM2 是有效分支且空组，并非错分支空。抽取五个原历史 URL 的 CDX 均为空，百度和 MiniMax 另实际取得现行入口；没有把这些地方签成历史覆盖无遗漏。明确排除的测试和文档样本为 llama.cpp #2594、Qwen #181 的确版 patch；未重扫 416 条前窗宽榜及未恢复的机构档。

逐项回对两个候选。#2590 采用确版 artifact 日期，不混验签字段或首次 PR；原补丁、前态和 Ch49 两节支持绑定逻辑 shape、防御性正确性验证与失败回退，仅量化写回修订，不从构建对照推运行性能。#177 从原 PR 的 event 与 `7741635` 源码核到确版 400 条件，收窄为 schema/handler 差额，核 Ch51 已解释；不重算此前家族，不改原日期，无 Books 写回需要。外部缺口按 §5 定点恢复，没有把局部通过当补齐缺失机构原档。

机器检查：V3 结构与一致性校验通过，不替代本节语义判断。
