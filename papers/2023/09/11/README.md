# Daily Research — 2023-09-11

**规范：** V3
**窗口：** 2023-09-10 ～ 2023-09-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:26:12+08:00

## 1. 结论

北京时间周日没有常规 arXiv 公告。保留 1 个经独立复核的家族：llama.cpp 转换器不再要求已知的 FFN 宽度符合旧 LLaMA 生成公式。Google Maps 路由论文为既有工作，Meta PhaseMP 的窄域姿态重建不外推为通用 world model。现有 Books 已覆盖制品校验原则，无写入；未恢复的机构档案仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；9 月邻项为 09-06 DevDay 与 09-13 Dublin  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [官方新闻](https://www.anthropic.com/news?subjects=alignment)与[历史具名项](https://www.anthropic.com/news/claude-pro)；09-07 Claude Pro 裸日期不属本窗 | 受阻 | 现行栏目未恢复同期 Research 日档 |
| SRC-GOOGLE-AI | [博客月档](https://research.google/blog/2023/09/) 09-08 至 09-12 无 09-10 行；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)命中 [Route Optimization](https://deepmind.google/research/publications/34011/)，同一工作的 [arXiv v1](https://arxiv.org/abs/2305.11290v1) 已在 5 月公开。另查 Publications 日期定点及邻日快照 | 受阻 | 博客与 DeepMind 切片已处理；缺 Google Research Publications 同期可读日切片，不把索引标日当修订 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)夹住当日；[PhaseMP](https://openaccess.thecvf.com/content/ICCV2023/html/Shi_PhaseMP_Robust_3D_Pose_Estimation_via_Phase-conditioned_Human_Motion_Prior_ICCV_2023_paper.html)用相位先验从间歇观测补姿态，采用范围是人体估计，排除为通用世界模型或控制候选 | 已检查 | 7 月录用通知不证明当时已有公开正文；排除不依赖首次日期 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-04&until=2023-09-12) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-04&until=2023-09-12) 的主分支历史 JSON 无下页，按北京日期过滤；Qwen/Qwen-VL 两主分支该北京日为空 | 已检查 | 只覆盖两个主分支；不外推全部权重/机构发布 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)检索到较晚的发布材料，不能回填当期官网 | 受阻 | 需同期官方公开档或具名正文 |
| SRC-MOONSHOT | [官网仓 master 精确切片](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)有真实分支指针，当窗无提交、无续页；亦查现行 [Kimi Blog](https://platform.kimi.com/blog) | 受阻 | 缺 2023 年同期站点发布档；仓库空不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-04&until=2023-09-12)：09-04 与 09-11 有记录；本窗没有提交 | 受阻 | 项目主线不能代机构 Research |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11 、无续页；09-09 AudioLDM 2 与其他日期条目不是本窗论文公告 | 受阻 | type 2 技术博客接口空，不推同期博客无发布 |
| SRC-BAIDU-ERNIE | [ERNIE release/v1.5 精确切片](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)有真实分支指针，当窗无提交、无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 缺同期研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)可打开但可见返回为现代条目 | 受阻 | 待同期作者正文或官方快照 |
| SRC-ARXIV | [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周六晚无公告；[前一原榜](https://web.archive.org/web/20230908125216id_/https://arxiv.org/list/cs/new)三段均标 09-08；DataCite 单窗登记 0 | 已检查 | 官方临时公告或同期邮件才重开当窗批次 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-09T16%3A00%3A00Z&until=2023-09-10T16%3A00%3A00Z)内嵌列表 3 条、无续页；时区换算后只有 [#3098](https://github.com/ggml-org/llama.cpp/pull/3098)在窗内 | 已检查 | 以公开主线事件为口径；`master-6eeb4d9` 未恢复发布对象 |

详见[当日本窗来源与日期停点](../_sources/daily-20230911/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #3098](https://github.com/ggml-org/llama.cpp/pull/3098) | 2023-09-10 | 导出以已知 FFN 形状而非旧 LLaMA 倍数公式为输入；1 + 2 + 2 = 5，兼容纠错深入 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 部署制品与执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份) |

## 4. 证据与知识整合

### [llama.cpp #3098](https://github.com/ggml-org/llama.cpp/pull/3098)

[PR 元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3098)的开帖为 09-09 15:48:42Z（北京 09-09，窗外），合入为 09-10 15:06:53Z（北京 09-10 23:06:53）。[确版补丁](https://github.com/ggml-org/llama.cpp/commit/6eeb4d90839bac1e6085e5544654ab5c319ad09a.patch)移除 HF 转换中的 `Params.find_n_mult`：旧逻辑遍历 8192 至 2 反推使 LLaMA 历史公式成立的倍数，找不到就抛异常，即使已有 `intermediate_size`。[确版 convert.py](https://github.com/ggml-org/llama.cpp/blob/6eeb4d90839bac1e6085e5544654ab5c319ad09a/convert.py#L205)仍从配置取 `n_ff`，最后交给 `add_feed_forward_length(params.n_ff)`；旧格式分支仍可按其原始约定或权重形状得到宽度，补丁未改 GGUF 消费方的 FFN 算子。PR 以 Falcon 尺寸说明旧公式为何不可靠，不证明这一提交使 Falcon 端到端可用。未运行转换、加载或数值回归。

Books 只读判断：[Ch42 的执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)已要求绑定模型架构与通过转换验证的制品，不能把训练产物布局直接交给 runtime；[Ch49 的接口与数值验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)分开检查真实形状和输出正确性。这里给出反例：转换器在已有宽度上再强加源架构特有的反推，会在写制品前误拒；解除误拒仍不能跳过运行时对实际 tensor、metadata 及输出的验收。不新增书稿。

## 5. 缺口与下一步

- 本窗终态保留项：[机构入口与近邻抓取记录](../_sources/daily-20230911/DISCOVERY.md#停止范围)表列 Google Research Publications、Anthropic Research、DeepSeek、Moonshot、智谱、Seed 技术博客、ERNIE 和 MiniMax 的实际范围。缺本窗公开目录、带日期的技术正文或制品记录；只在收到相应官方可读快照、作者正文或原始制品记录时重开 §2 对应一行。不用于正面证据、Books 或无遗漏断言。腾讯混元按授权暂停。
- arXiv 仅在收到本窗临时公告或同期邮件时定点重开相应分类；release 仅在找到链到该 SHA 的同窗原发布对象时补记，不影响主线事件的判定。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

重查 PR 开帖和合入时刻、确版 patch 与 `convert.py`，确认只准入当窗合入差额，保留 `n_ff` 的读取和写出，不签 Falcon 兼容或运行正确性。核读 Ch42 的现有制品转换验证和 Ch49 数值/接口验收位置，无需新增 Books。抽查 09-08 原榜三栏、DataCite 当窗空结果、Google 博客邻点、Maps v1/v3 原记录和 PhaseMP 窄任务范围；纠正候选之外的 Moonshot 无效分支，补用有指针的 Moonshot / ERNIE 精确切片。§5 隔离不支持正面结论的源，不把空窗口替代机构覆盖。

结论：通过
