# Daily Research — 2023-09-10

**规范：** V3
**窗口：** 2023-09-09 ～ 2023-09-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:26:12+08:00

## 1. 结论

北京时间周六无常规 arXiv 公告。保留 1 个已独立复核的家族：llama.cpp 的 Swift/Metal 制品交付和独立的 Metal 低位 kernel 合入。同一后端的装载可用性与解码速度不能相互证明。Seed 目录的 AudioLDM 2 不是本窗首发；v2 投稿不等于公告。现有 Books 已覆盖相关原则，无写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；9 月邻项为 09-06 DevDay 与 09-13 Dublin  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [官方新闻](https://www.anthropic.com/news?subjects=alignment)与[历史具名项](https://www.anthropic.com/news/claude-pro)；09-07 Claude Pro 裸日期不属本窗 | 受阻 | 现行栏目未恢复同期 Research 日档 |
| SRC-GOOGLE-AI | [Google Research 9 月归档](https://research.google/blog/2023/09/) 09-08 与 09-12 间无 09-09 行；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/) 09-04 与 09-10 间无 09-09 行；Publications 日期补检及邻日回放未恢复日切片 | 受阻 | 博客与 DeepMind 切片已处理，缺 Google Research Publications 同期可读日切片 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，标日序列涵盖 09-12 至 09-03；出版第 24 页在 09-10 与 09-06 之间没有 09-09 日期项 | 已检查 | 目录日期不是论文首次公开；仅作限域定位 |
| SRC-QWEN | [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-04&until=2023-09-12) / [Qwen-VL](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-04&until=2023-09-12) 的主分支历史 JSON 无下页，按北京日期过滤；两主分支该北京时间日均无提交 | 已检查 | 只覆盖两个主分支；不外推全部权重/机构发布 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)检索到较晚的发布材料，不能回填当期官网 | 受阻 | 需同期官方公开档或具名正文 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)有有效 ref `4501715…`、提交分组为空；现行 Kimi Blog 不能回放当窗 | 受阻 | 缺同期站点公开档，不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-04&until=2023-09-12)：09-04 与 09-11 有记录；本窗没有提交 | 受阻 | 项目主线不能代机构 Research |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11、无续页；AudioLDM 2 的根 DOI 8 月已登记，09-09 UTC 的周六 v2 投稿最早常规公告归下一北京时间工作日 | 受阻 | 缺同期技术博客；作者项目页无本窗独立制品时间凭证 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)有有效 ref `c5d8c03…`、提交分组为空；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 缺同期研究档；当前项目只作有限替代 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)可打开但可见返回为现代条目 | 受阻 | 待同期作者正文或官方快照 |
| SRC-ARXIV | [同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)周五晚无常规公告；[最近原榜](https://web.archive.org/web/20230908125216id_/https://arxiv.org/list/cs/new)实为此前的 Fri, 8 Sep 23 批次，单窗 DataCite 登记为 0 | 已检查 | 如果有当日临时公告/邮件，仅重开出示的分类 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-08T16%3A00%3A00Z&until=2023-09-09T16%3A00%3A00Z)内嵌列表 13 条、无续页；精确换算后 5 条在窗，收录 #3078、#3089、#2995 | 已检查 | 以公开主线合入为口径；不把 Apple 装载证据当性能证据 |

详见[当日本窗来源与日期停点](../_sources/daily-20230910/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp Swift/Metal 制品交付](https://github.com/ggml-org/llama.cpp/pull/3078) | 2023-09-09 | 把编译、实际 Metal library 装载及可用 API 绑定部署目标；同窗 Q3_K kernel 是另一项局部性能改动；1 + 2 + 2 = 5，制品兼容深入 | 深入完成 | 已有覆盖：`INFER-REQUEST-LIFECYCLE`，[Ch42 部署制品与执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份) |

## 4. 证据与知识整合

### [llama.cpp Swift/Metal 制品交付](https://github.com/ggml-org/llama.cpp/pull/3078)

[#3078 固定补丁](https://github.com/ggml-org/llama.cpp/commit/21ac3a1503001020122db5dce6adf34b761675f5.patch)拆分 ARM Swift package 与非 ARM 构建；前者以 `GGML_SWIFT` 定位 `llama_llama.bundle/default.metallib`，非 Swift 分支仍以 Metal 源创建 library。这是不同构建下的制品选择，不是同一运行中加载失败就自动回退。PR 的 Apple M1 Pro、13B Q4_K_M 日志显示作者机器实际加载 Metal 核，未覆盖 iOS/tvOS。[#3089 固定补丁](https://github.com/ggml-org/llama.cpp/commit/4fd54779550e43e2a29f6840ebcf8f395a2f879e.patch)将设备枚举与传输速率限制为 macOS，对工作集信息按 API 可用性分支，只支持编译兼容改动，不由宏或部署声明批准端上验收。

同一家族不同事件：[#2995 固定补丁](https://github.com/ggml-org/llama.cpp/commit/ba7ffbb2517ff8cf4c689f94a9ad866f3ee71225.patch)在已有 Q3_K 块上重排位解包、scale 合成和 SIMD 归约，另有小幅 Q5_K 改动，不是新格式。[PR 原表](https://github.com/ggml-org/llama.cpp/pull/2995)对 30 核 M2 Max / LLaMA 7B mostly Q3_K - Small 的相同 token 生成长度，`tg32` 从 46.14 到 52.77 tok/s，`tg256` 从 44.19 到 51.31；作者报告 PP 不受影响，仍比 Q4_0 慢约 20%。未复现实验，不以结果认证数值等价、其他硬件或 Swift 支持改动的提速。三个事件的 API 时间和窗口在 [DISCOVERY](../_sources/daily-20230910/DISCOVERY.md#日期与实际入口)。

Books 只读判断：[Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)已有 runtime 版本、映射、kernel 和量化路径必须经制品转换验证的命题；这里把它具体化为 Apple 平台能否打开属于该 build 的 Metal library。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有低位表示不自动加速、实际解包与 workload 决定盈亏的命题，#2995 正好展示同一 GPU 上 Q3_K 变快仍可能输给 Q4_0。两个案例无长期命题差额，不写书。

## 5. 缺口与下一步

- 本窗终态保留项：[机构入口与近邻抓取记录](../_sources/daily-20230910/DISCOVERY.md#停止范围)表列 Google Research Publications、Anthropic Research、DeepSeek、Moonshot、智谱、Seed 技术博客、ERNIE 和 MiniMax 的实际范围。只在收到本窗官方可读目录、带日期的技术正文或制品时重开 §2 相应行。不用于正面证据、Books 或无遗漏断言。腾讯混元按授权暂停。
- 若取得本窗 arXiv 临时公告或同期邮件，定点重开相应分类；AudioLDM 2 仅有能证实本窗实质修订或制品公开的当期作者原件时重开，不按同名目录再入选。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

逐一查三份固定 patch 和 PR 的北京时间边界，复算 #2995 的原表对照，确认未把 Swift 制品的装载例归为 Q3_K 提速。核读 Ch42 制品身份、Ch49 低位解码费用，当前不写 Books。来源按合同仅抽查普通排除和恢复范围：09-08 旧榜三栏及 DataCite 当窗 0、AudioLDM 2 先前版本与周六提交、Google 博客日期邻点；另实取有效 Moonshot / ERNIE 分支指针、当日空列表和无续页。其余未恢复机构档不计覆盖通过，依 §5 定点重开。

结论：通过
