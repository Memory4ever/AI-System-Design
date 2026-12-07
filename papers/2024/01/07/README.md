# Daily Research — 2024-01-07

**规范：** V3
**窗口：** 2024-01-06 ～ 2024-01-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T15:58:00+08:00

## 1. 结论

本窗重点是 llama.cpp 三项历史正确性与兼容性变化：Metal 图执行失败可以由后端接口返回，但同版 llama.cpp 主推理路径未消费此值；预编译 metallib 构建产物与加载器统一名称；SwiftUI 改由模型对象读取 EOS。三者分别属于状态、制品和模型接口，不是新推理算法；未跑历史构建或服务回归，Books 不改。arXiv 实取仍为前一日旧榜；未把表外版本评测、窗外讨论或首公开未定的权重制品计为新贡献。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,441 项换北京时间本窗 0、邻 01-04/01-08；[01-07 Research 回放](https://web.archive.org/web/20240107102020id_/https://openai.com/research)实见上一年 12 月前列研究 | 已检查 | 限实际可见索引及 RSS |
| SRC-ANTHROPIC | [01-19 Research 原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)最晚可定日研究 01-14，近窗无足以复原 01-06 的档 | 受阻 | 同期 Research/News 日期切片 |
| SRC-GOOGLE-AI | [普通论文库当窗回放](https://web.archive.org/web/20240106094606id_/https://research.google/pubs/)实读 15 卡不带逐条日期；[DeepMind P7](https://deepmind.google/research/publications/page/7/)跨 01-04/01-10；[一月博客](https://research.google/blog/2024/01/)最早 01-08，MetaMix 回源至旧稿 | 受阻 | 普通论文库未取得可枚举本窗的日期，不能把早稿重登写成新增 |
| SRC-META-AI | [01-02 Research 快照](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)实读精选、官方域主题补检未取得同期稿 | 受阻 | FAIR 日期化研究切片 |
| SRC-QWEN | [官方 Blog 末页](https://qwenlm.github.io/page/9/)与[01-30 可见原档](https://web.archive.org/web/20240130032147id_/https://qwenlm.github.io/blog/)夹住较早发布和 01-23/01-25 更新，未见 01-06 事件 | 已检查 | 仅可见 Blog，非其它渠道覆盖 |
| SRC-DEEPSEEK | [官方 DeepSeek-LLM 单仓当窗](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-05T16%3A00%3A00Z&until=2024-01-06T15%3A59%3A59Z&per_page=100)实返空，具名论文只有本窗提交并不在旧榜 | 受阻 | 主线切片不代官网同期目录，须具名公开原件 |
| SRC-MOONSHOT | Kimi 当窗归档未返回技术目录；[官方平台博客](https://platform.kimi.com/blog)正式可见条目未达本窗 | 受阻 | 早期独立技术稿/发布记录 |
| SRC-TENCENT-HUNYUAN | 用户暂停、未查 | 受阻 | 仅用户明确恢复才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)当前稿和现发布说明，近档在 2026 | 受阻 | 缺可定日的同期技术稿或目录 |
| SRC-BYTEDANCE-SEED | [公开 2024 年目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) `x-tt-locale: US` 三页至终端实返 47、最早 01-19；两语种博客可见项均窗外 | 受阻 | 与声明论文总量 52 有差，博客也未全返回 |
| SRC-BAIDU-ERNIE | [官版千帆产品变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)2024 年一月小节 01-04/01-12 邻接，本窗无列项 | 受阻 | 仅实际产品表；技术博客同期 CDX 没有原件 |
| SRC-XIAOMI-MIMO | [小米公司披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)确认首次开源 MiMo 为 2025-04 | 不适用 | 只限 MiMo 项目 |
| SRC-MINIMAX | [中文末五项](https://www.minimaxi.com/api/news?page=9&locale=zh)最早 2024-10-23，不能定位 2024 年 1 月的具体技术公开日 | 受阻 | 无同期原日历或正文 |
| SRC-ARXIV | [早档](https://web.archive.org/web/20240106050235id_/https://arxiv.org/list/cs/new)和[右缘](https://web.archive.org/web/20240106150152id_/https://arxiv.org/list/cs/new)同为 01-05 三段 206/27/168，401 个身份；[DataCite/OAI](../_sources/daily-20240107/DISCOVERY.md#arxiv当窗看见的是旧榜不是同日新发布)补证可见公告边界 | 已检查 | 不对非例行修订或架外公开作零断言 |
| SRC-LLAMA-CPP | [官方主线](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-05&until=2024-01-07)首批 19 跨过两边界，7 条在窗；补核原上游和端侧讨论 | 已检查 | 无历史构建或目标设备实测；不扫开发分支 |
| 表外：[OpenChat](https://github.com/imoneoi/openchat#-news) | 新闻列 3.5-0106 更新；[精确仓历史](https://huggingface.co/openchat/openchat-3.5-0106/commits/main)在 01-07 才有该仓首条与权重，文章和制品分开 | 已检查 | 仅官方声称的日期和对象；未见本窗模型训练机制的实质披露 |
| 表外：[Mixtral GGUF 制品](https://huggingface.co/api/models/ikawrakow/mixtral-8x7b-quantized-gguf/tree/60c825d236aa33d6c221b56abea4eb31e114b02a) | 固定树实见 6 个 GGUF 对象；[提交史](https://huggingface.co/api/models/ikawrakow/mixtral-8x7b-quantized-gguf/commits/main)在本窗 17:35:37 有对象提交 | 受阻 | 宿主首次公开可见时间未定，不能以提交时间或窗外讨论代替 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：graph_compute 错误状态接入](https://github.com/ggml-org/llama.cpp/commit/1bf681f90ef4cf37b36e6d604d3e30fc57eda650) | 2024-01-06 | 下游纳入 [whisper.cpp #1714](https://github.com/ggml-org/whisper.cpp/pull/1714) 的重要修订：Metal 完成失败可经后端返回值传出，不是故障已恢复；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 状态与接口验证](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责) |
| [llama.cpp：Metal 资源命名与消费修订](https://github.com/ggml-org/llama.cpp/commit/91d38876dfa10332359ac671b62353aeceb448d3) | 2024-01-06 | [ggml #681](https://api.github.com/repos/ggml-org/ggml/pulls/681) 的下游重要修订：预编译库名与 CMake 产物、SwiftUI 资源和加载查找配套；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 分发与目标执行的回归条件](../../../../books/part-05-inference-system/49-tensorrt-llm.md#lowering-与低精度执行都需要可回归的-commit-boundary) |
| [llama.cpp #4797：SwiftUI EOS 绑定修订](https://github.com/ggml-org/llama.cpp/pull/4797) | 2024-01-06 | 修正此版 C 接口的消费对象，EOS 来自模型而非推理上下文；2 + 1 + 2 = 5 | 深入完成 | 仅报告：历史调用方纠错，未新增采样或流式完成算法 |

## 4. 证据与知识整合

### [llama.cpp：graph_compute 错误状态接入](https://github.com/ggml-org/llama.cpp/commit/1bf681f90ef4cf37b36e6d604d3e30fc57eda650)

[1bf681f 精确补丁](https://github.com/ggml-org/llama.cpp/commit/1bf681f90ef4cf37b36e6d604d3e30fc57eda650.patch)中 vtable、导出接口和实现从无返回改成 `bool`；Metal command buffer 没有完成时从断言改成 false，wrapper 透传且跳过正常成功分支的同步。CPU/CUDA 的具体实现末尾仍为 true，未增加通用运行故障检查；[同版 llama.cpp 推理 helper](https://github.com/ggml-org/llama.cpp/blob/1bf681f90ef4cf37b36e6d604d3e30fc57eda650/llama.cpp#L6763-L6767)及两处状态拷贝未消费此值，不能写成请求失败传播或恢复。原 [#1714](https://github.com/ggml-org/whisper.cpp/pull/1714) 01-03 已合入，本日只记下游对这一错误渠道的接入。Ch49 已要求区分数值、接口和状态，不增书稿。

### [llama.cpp：Metal 资源命名与消费修订](https://github.com/ggml-org/llama.cpp/commit/91d38876dfa10332359ac671b62353aeceb448d3)

[ggml #681](https://api.github.com/repos/ggml-org/ggml/pulls/681)已于 01-05T14:30:52Z 合入上游 loader 改名。[91d3887 精确补丁](https://github.com/ggml-org/llama.cpp/commit/91d38876dfa10332359ac671b62353aeceb448d3.patch)在本窗配齐 CMake shader-debug 输出与 bundle 的 `default.metallib` 查找；SwiftUI 移除自定义预编译规则但仍保留 .metal 资源。只有找不到预编译资源路径才进入原源码后备，不表示预编译库加载失败也能回退。未改 shader 算法，未验证各构建配置与设备运行；Ch49 已区分分发产物、目标环境与真实执行回归。

### [llama.cpp #4797：SwiftUI EOS 绑定修订](https://github.com/ggml-org/llama.cpp/pull/4797)

[c75ca5d 补丁](https://github.com/ggml-org/llama.cpp/commit/c75ca5d96f902564cbbbdd7f5cade80d53c288bb.patch)与[同一版本 `llama.h`](https://github.com/ggml-org/llama.cpp/blob/c75ca5d96f902564cbbbdd7f5cade80d53c288bb/llama.h#L608-L614)互证：`llama_token_eos` 取 `const struct llama_model *`，SwiftUI 从 context 改传 model；原长度结束条件与后续缓冲逻辑不变。只说明切换绑定能满足该版签名，不证明所有停止 token、多字节串、历史版本或流式接入均已修复。Books 保持原有流式完成约束。

另对 OpenBLAS、Q2_K、Nix 与示例做[分层排除](../_sources/daily-20240107/INDEPENDENT_FIRST.md#首批校准)。#4134 仅在 OpenBLAS 已找到但缺 include dirs 的分支做 pkg-config 头文件回退，链接仍取 `BLAS_LIBRARIES`；Q2_K 仅更正块位率注释，均非实现重测。MetaMix 是 2023 旧稿重现；OpenChat 只有日期级版本公告与不足以归因的版本评测。

## 5. 缺口与下一步

本窗终态保留项：§2 真正缺档的机构与 Seed 缺实体仅凭可定日的 2024-01-06 官方目录或具名同期研究原件定点重开；非例行 arXiv 批次也仅在有具名同期公告后复核。以上不用于正面证据、Books 或无遗漏断言。混元仅获用户授权后重开。

Mixtral GGUF 制品单独隔离：只在取得窗内公开原档、绑定精确提交的时戳公开链接或宿主可见性记录时重开；现不入候选或 Books，不采性能主张。

窗外：[Mixtral 量化讨论 #4800](https://github.com/ggml-org/llama.cpp/discussions/4800)是北京 01-07 01:25:37，不在本窗；仅作后窗线索，不调动既有候选日期。

## 6. 复核

复核者：Aquinas（非作者）

结论：通过

核对 14 个每日来源和已触发的 llama.cpp、具名表外项；独立重取 arXiv 旧榜并复算登记窗、重核 Google 原档与 Seed 返回实体，抽检其它机构原件及外部限制。精确主线核全 3 项入选和 4 项排除，纠正两个上游/下游归属及 Metal 后端状态的调用方边界；分开 Mixtral 讨论与制品公开时间。对照 Ch49 实际正文确认两项已有覆盖、一项仅报告，无必要 Books 写入。未测试历史构建或目标设备，不声称历史来源全覆盖。详见[首批及终审回执](../_sources/daily-20240107/INDEPENDENT_FIRST.md)。

机器校验：V3 通过。
