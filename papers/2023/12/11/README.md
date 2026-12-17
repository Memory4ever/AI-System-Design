# Daily Research — 2023-12-11

**规范：** V3
**窗口：** 2023-12-10 ～ 2023-12-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:09:04+08:00

## 1. 结论

本窗确认 1 个候选家族，已完成深入审阅及非作者复核：llama.cpp 的 grammar 路径回退说明，裸词表符号不能作为解码字符的等价快路径。Ch51 已有对应约束，未改 Books。两份窗内 arXiv CS 原榜同为旧榜；Google 会议信息不重新归档先前公开的论文。历史来源限制见 §2、§5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)换算北京日期，12-05～12-12 未见条目 | 受阻 | RSS 不代同期 Research 目录 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)为现有精选研究，未定位当窗 | 受阻 | 需同期可按日枚举的研究档 |
| SRC-GOOGLE-AI | [12 月博客](https://research.google/blog/2023/12/)同日为会讯；[DeepMind p7](https://deepmind.google/research/publications/page/7/)/[p8](https://deepmind.google/research/publications/page/8/)翻过 12-10 段，分离旧稿和会议日期 | 受阻 | Google Research 论文库未见可按日枚举的同期切片，不影响已核定排除项 |
| SRC-META-AI | [工程月档](https://engineering.fb.com/2023/12/)邻 12-06、12-19；[FAIR 研究页](https://ai.meta.com/research/)非逐日历史档 | 受阻 | 缺同期研究档 |
| SRC-QWEN | [博客 p9](https://qwenlm.github.io/page/9/)跨目标日；Qwen / Qwen-VL [当窗公开主线查询](../_sources/daily-20231211/DISCOVERY.md#完成的当窗边界检查)各返空 | 已检查 | 只限博客可见内容与两仓提交 |
| SRC-DEEPSEEK | [DeepSeek-LLM 当窗查询](../_sources/daily-20231211/DISCOVERY.md#完成的当窗边界检查)返空 | 受阻 | 缺同期技术公告目录 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)无可定日的目标期切片 | 受阻 | 缺同期技术目录或具名正文 |
| SRC-TENCENT-HUNYUAN | 用户指定继续暂停，未访问 | 受阻 | 仅用户授权后重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)是现有精选；ChatGLM3 当窗主线查询返空 | 受阻 | 缺 GLM 同期研究档 |
| SRC-BYTEDANCE-SEED | [双 locale 2023 论文和博客接口补核](../_sources/daily-20231211/DISCOVERY.md#机构日期定点补核)；US 论文实返的 11 条均不落本窗，CN 有总量但无实体，博客接口总量 0 | 受阻 | 论文声明 12 条，仍缺未返实体；不以博客接口代同期技术发文全集 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)为新模型页；ERNIE 当窗主线查询返空；[千帆月日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)未列 12-10 变化 | 受阻 | 平台日志不代同期研究与工程博客 |
| SRC-XIAOMI-MIMO | [官方财报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记首次 MiMo 开源推理模型为 2025 年 4 月 | 不适用 | 无 |
| SRC-MINIMAX | [中文目录第 9 页](https://www.minimaxi.com/api/news?page=9&locale=zh)无后页，最早可见 2024-10-23 | 受阻 | 缺同期技术档 |
| SRC-ARXIV | [日内早/右缘原榜及 DataCite/OAI](../_sources/daily-20231211/DISCOVERY.md#完成的当窗边界检查)：旧 12-08 榜 384/40/212，格式为完整 CS 列表，无新例行榜；相邻阳性对照实际命中 | 已检查 | 不主张非例行发布或站外材料为零 |
| SRC-OPENREVIEW | [NeurIPS 2023 触发线索](../_sources/daily-20231211/DISCOVERY.md#完成的当窗边界检查)只查当发布批次、会期及相关旧正文，不扫全会稿件 | 受阻 | 未恢复可以按公开日期区分的当窗释放清单；会期不是公开日期 |
| SRC-LLAMA-CPP | [当窗主线查询及 #4396 上游](../_sources/daily-20231211/DISCOVERY.md)得到一个纠错家族 | 已检查 | 静态审阅及社区报告，不是作者复现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #4396](https://github.com/ggml-org/llama.cpp/pull/4396) | 2023-12-10 | SentencePiece 空白恢复反驳直接读词表字符串替代 tokenizer piece 转换；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 Structured Generation](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |

## 4. 证据与知识整合

### [llama.cpp #4396](https://github.com/ggml-org/llama.cpp/pull/4396)

[旧优化 #4330 的精确补丁](https://github.com/ggml-org/llama.cpp/commit/5f6e0c0dff1e7a89331e6b25eca9a9fd71324069)希望减少字符串复制与分配，保留容量预分配等改动，并将两处 piece 转换换成裸词表字符串引用。问题是表示语义不等价：[同版解码源码](https://github.com/ggml-org/llama.cpp/blob/e18f7345a300920e234f732077bda660cc6cda9c/llama.cpp#L9983)的 SPM 普通 token 分支把词表中的空白标记转换成 ASCII 空格，byte、control 等 token 另有分支。词表保存的符号不能直接作为 grammar 实际消费的字节。[#4396 合入差异](https://github.com/ggml-org/llama.cpp/commit/e18f7345a300920e234f732077bda660cc6cda9c)只在 `llama_sample_grammar` 和 `llama_grammar_accept_token` 恢复同一转换；仍用原有 UTF-8 部分序列状态推进，不是改 grammar 语言或回退全部优化。

[回归问题 #4376](https://github.com/ggml-org/llama.cpp/issues/4376)的症状最早在 12-08 报告，涉及要求空白字符的规则；正反观察和后续恢复来自 [issue 讨论](https://api.github.com/repos/ggml-org/llama.cpp/issues/4376/comments?per_page=100)，不是本次运行复现。12-10 事件是主线合入，不是症状首公开。合入不含新测试；[同版 grammar 测试](https://github.com/ggml-org/llama.cpp/blob/e18f7345a300920e234f732077bda660cc6cda9c/tests/test-llama-grammar.cpp#L194)该对照直接构造 code-point 候选，未覆盖所核 token-to-piece 路径。没有配平性能对照或全 tokenizer 回归矩阵，不主张提速、通用修复或性能回退幅度。

Books：Ch51 已明确约束改变合法 token 集、选中 token 必须按解码后的完整字符序列推进，并在其后关于约束执行开销的章节要求统计与候选更新保持同一 tokenizer/automaton 映射。此历史补丁是该约束的具体反例，不改现有机制论证，也不把 llama.cpp 的修复写成 SGLang 实现。

## 5. 缺口与下一步

- 本窗终态保留项：§2 各机构分别缺其所列同期技术档；接受可日期过滤的当时目录、具名官方发布/工件存档或真实实体与日期字段。只重开该来源或具名条目，不支持正面证据、Books 或无遗漏断言。OpenReview 只在有带公开时间的当窗发布批次或具名正文时重开；混元继续暂停。
- 窗外：[Mixtral 技术介绍](https://mistral.ai/news/mixtral-of-experts/)官方页标 12-11；不占用本窗候选。
- 会议去重边界：FLD/FLS 会稿与 [2302.04440](https://arxiv.org/abs/2302.04440v1)是同家族，不宣称精确版本逐字相同；[v3](https://arxiv.org/abs/2302.04440v3)的 12-03 是提交时钟，不能证明会稿在本窗有实质修订。若取得有明确当窗公开日期的修订及实际增量，才单独重开 `SRC-OPENREVIEW` 这一事件。

## 6. 复核

复核者：主对话复核（非本日报告作者）
结论：通过

承接[独立准入](../_sources/daily-20231211/CALIBRATION.md)，回读全部 1 个入选家族的精确修复、前后代码、测试限制和 Books 已有覆盖，另抽核旧例行榜、会议重复、邻日发布和历史来源停止边界；未以保留项签署来源全覆盖。详见[独立回执](../_sources/daily-20231211/REVIEW.md)。
