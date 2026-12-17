# Daily Research — 2023-08-21

**规范：** V3
**窗口：** 2023-08-20 ～ 2023-08-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:35:53+08:00

## 1. 结论

08-20 周日无常规 arXiv 公告。两项已独立复核：llama.cpp 的 HellaSwag 复用公共前缀，但不能据此认定分词和计分等价；LocalAI 为格式切换增加独立旧后端，不等已验收制品兼容。未恢复的历史档案不作覆盖断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 条 pubDate 转北京；无 08-20，最近邻 08-16 收购公告和 08-22 微调 | 已检查 | 限 RSS |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [News](https://www.anthropic.com/news?subjects=alignment)读日期切片，以 08-20 和模型/对齐/推理补检，仅见窗外近邻；Research 的同期 CDX 空 | 已检查 | 限可恢复官网栏目 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)两页为 08-21 越到 08-18；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)越至 08-19 Levin Tree Search，并核 DeepMind 博客邻项及同期 CDX | 受阻 | Google Research 论文日档缺同期快照；可读博客和 DeepMind 出版切片已查 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；第 25 页从 08-21 跳至 08-19 的两个历史稿，未见 08-20 带日标结果 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主线日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-19T16%3A00%3A00Z&until=2023-08-20T16%3A00%3A00Z)窗内 3 个、无续页；日文 tokenizer 说明、FAQ、README 为文档，不改权重或 tokenizer 实现 | 已检查 | 限作者主分支与已核的 3 个补丁 |
| SRC-DEEPSEEK | 组织 REST 403；[官方网页](https://www.deepseek.com/)、[公开组织仓列表](https://github.com/deepseek-ai?tab=repositories)和官方日期主题补找未恢复当窗具名研究；CDX 空 | 受阻 | 缺同期研究目录 |
| SRC-MOONSHOT | [早期网站仓 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-19T16%3A00%3A00Z&until=2023-08-20T16%3A00%3A00Z)有效空分组无续页；当前平台博客及早期站点同期 CDX 未恢复窗口 | 受阻 | 代码分支非同期部署或发布档 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页可读、CDX 空；[ChatGLM2 主线](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-19T16%3A00%3A00Z&until=2023-08-20T16%3A00%3A00Z)有效空且无续页，项目发布史无该日 | 受阻 | 缺机构同期研究档 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现页可读、同期 CDX 空；[千帆变更档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2023-08 节从 08-22 到 08-16 无同日行；ERNIE release/v1.5 当窗有效空、无续页 | 受阻 | 平台档和分支不能替代同期研究原件 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)及[中文](https://www.minimaxi.com/blog)技术入口，官方域限定 08-20 与模型/训练/推理补查；同期英文入口 CDX 空 | 受阻 | 缺 2023 当期技术档 |
| SRC-ARXIV | 同期规则无美东周六 20:00 常规批次；DataCite registered 0，CS 同窗 CDX 无直接捕获、CL/LG/CV 定点也空；08-17 延期批次落北京 08-21，非本窗 | 已检查 | 限公告制度、元数据和实际存档查询；异常公告或具名反证才定点重开 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-19T16%3A00%3A00Z&until=2023-08-20T16%3A00%3A00Z)两个显示项仅 5e9ff54 落窗；对读合入、确版及原 PR。#2398 当日讨论并非 GGUF 上游正式制品 | 已检查 | 讨论中的制品仍在改动，不据讨论宣称已发布 |
| 表外：[LocalAI](https://github.com/mudler/LocalAI) | 定点追踪 GGUF #2398 交叉引用到 [#932 主线合入](https://github.com/mudler/LocalAI/pull/932#event-10138418742)，实读 patch | 已检查 | 限此 PR，不扫任何周源或同期全仓 |

[发现和本日恢复记录](../_sources/daily-20230821/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp master-5e9ff54 HellaSwag evaluator](https://github.com/ggml-org/llama.cpp/releases/tag/master-5e9ff54) | 2023-08-20 | 原评估每个选项重算同一前缀；复用前缀状态和下一 token 读口，性能选择须以分支 token 身份及计分等价为前提；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评测执行身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径)，Ch45 负责缓存机制 |
| [LocalAI llama-stable #932](https://github.com/mudler/LocalAI/pull/932#event-10138418742) | 2023-08-20 | 为旧 GGML 制品保留固定旧后端，迁移时不必同时转换所有模型；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 制品与消费方兼容证据](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代) |

## 4. 证据与知识整合

### [llama.cpp master-5e9ff54 HellaSwag evaluator](https://github.com/ggml-org/llama.cpp/releases/tag/master-5e9ff54)

Release relative-time 为 08-20 14:15:52Z，PR 合入为 13:44:46Z。同家族不双计。[确版 diff](https://github.com/ggml-org/llama.cpp/commit/5e9ff54a675d163d9f42aad1b5b3e734f17b2701)显示第一选项仍对串接上下文进行 tokenization，余选项改为分别 tokenize 并复用前缀和首步分布。若拼接处的 tokenizer 边界发生变化，单独算出的 `context_size` 就不能证明第一条联合序列的前缀与其他选项相同；相同归一化公式也补不上这一点。未运行计分等价或速度对照。

作者在 PR 头部给出原执行路径与同任务的复用路径，并区分短前缀与有 few-shot 样例的较长前缀；没有匹配的逐题分数等价证据，也没有观察服务工作负载。执行路径减少对共用前缀的重复前向，不能凭代码证明 token 化后实际共享或逐题排序不变。对应 [Ch45「Prefix reuse」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#prefix-reuse) 已区分文本相同和 token/position/执行身份匹配，并要求和完整重算对照；[Ch66「完整对象怎样落到输入、适配器与执行路径」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#完整对象怎样落到输入适配器与执行路径) 已将代码路径与评价对象绑定，无需新增书稿。

### [LocalAI llama-stable #932](https://github.com/mudler/LocalAI/pull/932#event-10138418742)

主线合入 `ab5b75e` 的公开时间为 08-20 14:35:43Z。[原始补丁](https://github.com/mudler/LocalAI/pull/932.patch)单独固定 `GOLLAMA_STABLE_VERSION`，增加独立 gRPC 后端的构建目标，模型初始化允许显式选择 `llama-stable`。PR 说明它用于保留旧格式兼容，是迁移准备；不是上游 GGUF 当天发布、自动选择格式、热切换或全制品双向转换的证据。静态 Makefile 不证明实际绑定及 ABI 无冲突，未运行构建或加载测试。

[Ch59「Producer provenance 与 consumer compatibility evidence 不能由一张 Model Card 混代」](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代) 已要求把实际 consumer/runtime 的加载和行为证据与制品身份绑定；新增可选后端只是该原则的实例。此版本的构建规则分别指定稳定仓的头文件和可见库搜索路径，实际绑定仍需用落盘制品验证。不能把静态注册成功当成旧权重通过加载；不改 Books。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Research、DeepSeek、Moonshot、智谱、ERNIE、MiniMax 缺同期研究日档，Seed 缺同期技术博客；已完成该窗实际替代查询，需有北京 08-20 的官方快照、作者原件或当日公开制品才重开相应源。不用于正面证据、Books 或无遗漏断言。异常 arXiv 批次仅凭具名官方公告重开，混元继续暂停。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

两项均核原始补丁和公开事件时钟；#2677 按分词、前缀状态和计分支路深入复核，不授等价或提速；#932 核稳定版依赖与可选后端，不授 ABI 或旧权重加载。核现有 Ch45、Ch66 与 Ch59 的实际正文，不需 Books 写入。其余按合同抽查同期周末规则、Moonshot 真分支空切片和 Qwen 三个日文文档提交（tokenizer 说明取 patch 核仅文档）；邻榜、当前入口和空索引不扩作整源覆盖，§5 有定点恢复条件。

结论：通过
