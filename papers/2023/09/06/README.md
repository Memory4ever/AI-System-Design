# Daily Research — 2023-09-06

**规范：** V3
**窗口：** 2023-09-05 ～ 2023-09-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:16:39+08:00

## 1. 结论

arXiv 劳动节延期使这个北京时间自然日没有常规批次。主表 1 个家族已独立复核：llama.cpp 的 Q6_K 零超块纠错只修了写零，下一输出块仍可能错读输入；同窗另核 speculative grammar 状态隔离和 macOS Metal 默认值。已有 Books 原则覆盖，无需写入；未恢复的机构档案仍隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,470 项，按 pubDate 换算，9 月首项为 09-06 DevDay 预告 | 已检查 | 限 RSS 记录 |
| SRC-ANTHROPIC | [官方新闻](https://www.anthropic.com/news?subjects=alignment)未还原同期列表；定点找到 [09-07 Claude Pro](https://www.anthropic.com/news/claude-pro) | 受阻 | 非本窗，不替代同期 Research 原目录 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2023/09/)现有 9 条，最早 09-06；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/) 09-04 后至 09-10，无 09-05 项；另查 Publications 日期定点及 08-30 快照 | 受阻 | 博客与 DeepMind 切片已处理；缺 Google Research Publications 同期可读日切片 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24) 日期由 09-06 跳至 09-03，未见 09-05 条目 | 已检查 | 限带日期的目录，不替代同期博客与未索引制品 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-04&until=2023-09-12) 与 [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-04&until=2023-09-12)末页按北京 09-05 筛；另核三模型 HF 可见修订，窗内 Qwen-VL-Chat 卡片只替换 logo | 已检查 | 只覆盖两主分支及三模型同窗可见修订 |
| SRC-DEEPSEEK | [DeepSeek-Coder 官方历史](https://github.com/deepseek-ai/DeepSeek-Coder)只恢复较晚发布线索 | 受阻 | 缺同期官方技术记录，不把项目年份外推为无事件 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)有有效 ref `4501715…`、提交分组为空；现行 Kimi Blog 不能回放当窗 | 受阻 | 缺同期站点公开档，不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-04&until=2023-09-12)相邻更新为 09-04、09-11 | 受阻 | 默认分支非机构 Research 当期目录 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)：11/11、无续页；最近为 08-28 MagicEdit 与 09-09 AudioLDM 2 | 受阻 | type 2 技术博客返回空，不作历史零命中 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)有有效 ref `c5d8c03…`、提交分组为空；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 缺同期研究档；当前项目只作有限替代 |
| SRC-XIAOMI-MIMO | [官方开源项目](https://github.com/XiaomiMiMo/MiMo)对应 2025 发布线 | 不适用 | 不外推其他小米研究 |
| SRC-MINIMAX | [现行官方技术入口](https://www.minimax.io/blog)有效，返回现代条目，不能夹住 2023-09-05 | 受阻 | 可用同期作者发布、官方公开档案替代 |
| SRC-ARXIV | [同期劳动节公告](https://blog.arxiv.org/2023/08/25/attention-submitters-mailing-deferred-for-usa-labor-day-september-4-2023/)确认 09-04 美东不公告，顺延至北京时间 09-06；DataCite 本窗补检返回 0 | 已检查 | 仅常规批与已知延期，不声称无临时例外 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-04T16%3A00%3A00Z&until=2023-09-05T16%3A00%3A00Z)内嵌列表 14 条、无续页；精确换算后 5 条在窗，收录 #3010、#2991、#2901 | 已检查 | 以公开主线合入口径；`master-d59bd97` 未恢复发布对象 |

[当日原始范围与首批筛选](../_sources/daily-20230906/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp #3010](https://github.com/ggml-org/llama.cpp/pull/3010) | 2023-09-05 | #3010 零超块与输入游标纠错的独立准入为 1 + 2 + 2 = 5；同家族 #2991 隔离草稿与目标的 grammar 状态，家族 2 + 2 + 2 = 6 | 深入完成 | 仅报告：Q6_K 生产者反例；#2991/#2901 的约束状态和部署路径原则已有覆盖，见 §4 |

## 4. 证据与知识整合

### [llama.cpp #3010](https://github.com/ggml-org/llama.cpp/pull/3010)

[PR 原始元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3010)：开帖是 09-04 11:14:01Z，合入是 09-05 07:55:33Z，后者对应北京时间 09-05。只报公开主线变更，不作窗口内首次开帖或独立发版。[确切合入](https://github.com/ggml-org/llama.cpp/commit/d59bd97065cd7ded6c4ecab54b1d5e0b1b11e318.patch)把近零局部块送入保护分支，并让无可用 scale 的 Q6_K 超块写入零表示后直接继续。然而正常路径会推进输入游标，新增提前分支不推进，下一输出块可能再次读取上一输入范围。相邻[后续改动](https://github.com/ggml-org/llama.cpp/commit/178b1850ebd21b349cebbee887950e435c5aa2d3.patch)才在该分支推进游标，仅作为该版本的反证，不计本窗第二项。未跑转换，不声称扫描整个模型或验证数值回归。

Books 只读对照：`INFER-TENSORRT-LLM` 的 [Ch49 表示合同](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)要求编码、实际落盘字段和消费者保持一致，[完整写入与 shape/stride 验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#kernel-能加速多少先取决于它拥有多少端到端时间)要求不能以形状有效替代内容正确。这里的具体差额是发生在量化生产者：零分支的输出块可能合法，但若没有消费相应输入范围，后续块的对应已经错位。适合作为既有验收原则的版本反例，不提出新格式、不增书稿。以后如需要测试说明，建议同时对照逐块独立结果和含相邻非零块的整 row 结果，不只看全零结果。

同一工程家族的 [#2991](https://github.com/ggml-org/llama.cpp/pull/2991) 于 09-05 05:46:17Z 合入，开帖在 09-03，非本窗。[固定补丁](https://github.com/ggml-org/llama.cpp/commit/921772104ba2219bfdc2b2980d05ebc0aa0c92a4.patch)让目标采样推进自己的 grammar；验证后从目标克隆 rules、stacks 和 partial UTF-8 状态供下一轮 draft，草稿在 softmax 前 mask，只在生成后续草稿所需的路径推进其副本。草稿 token 仍需与目标采样 token 相等才接受，未接受的草稿状态不会进入目标。作者 M2 Ultra 的 LLaMA v1 30B F16/7B Q4_1 结构化故事示例约 19.8 tok/s、接受 124/126，使用 `--temp -1`，无同请求同设置的目标单独解码对照；不支撑普遍提速、现代精确随机采样等价、完整 JSON Schema 或工具执行安全。已有覆盖：`INFER-SPECULATIVE-DECODING` 的 [Ch48 分布契约](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约)区分 draft/verify，并约束状态须随验收前缀分叉与提交；此案是历史实现例，不改书。

[#2901 固定补丁](https://github.com/ggml-org/llama.cpp/commit/e36ecdccc8754783f93ad3ac8a09e540101f2ca0.patch)把 Apple CMake 的 Metal 默认设为 ON，并用 CLI 的 `-1` 哨兵保留 runtime 默认（Metal build 为 1、其他为 0），显式的 offload 参数仍可覆盖，不是把全部层自动迁移到 GPU。已有覆盖：`INFER-REQUEST-LIFECYCLE` 的 [Ch42 部署制品](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)要求核实际 runtime/kernel 路径，不能用 CLI/编译默认值代替加载和执行测试。

## 5. 缺口与下一步

- 本窗终态保留项：[机构入口与近邻抓取记录](../_sources/daily-20230906/DISCOVERY.md#停止范围)表列 Google Research Publications、Anthropic Research、DeepSeek、Moonshot、智谱、Seed 技术博客、ERNIE 和 MiniMax 的实际范围。只在有当窗可核的官方目录、正文或制品时定点重开 §2 对应行。不用于正面证据、Books 或无遗漏断言。
- 腾讯混元按授权维持暂停；arXiv 仅有目标窗官方临时公告、同期邮件或带公告日期的当期正文时，才按具名例外重开。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

逐项核 #3010、#2991、#2901 的确版：量化零分支及次日游标修正分开，目标 grammar 克隆保留解析栈和部分 UTF-8 状态，Metal 走默认值不等于 offload 所有层。查实际 Ch49 的表示/制品、Ch48 的分布与状态、Ch42 的加载身份，未发现需写进 Books 的新长期命题。沿同期劳动节公告、Qwen MME、前后两版模型卡、Moonshot 与 ERNIE 两个有效分支抽查原件及边界；模型卡逐行差异确为 logo，空分支仅支持所核仓库范围。其它历史档的缺口不充当覆盖证据，按 §5 定点恢复。

结论：通过
