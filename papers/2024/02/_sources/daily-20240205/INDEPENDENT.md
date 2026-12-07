# 独立复核回执：2024-02-05 Daily

- 复核者：Codex 续班对话，非本日作者。北京时间 2026-12-03。结论：通过。核对 [README](../../05/README.md) 的路径、标题、2024-02-04 北京窗口和 §6；[首批](INDEPENDENT_FIRST.md)为本次逐项精确证据。

## 来源与排除

- arXiv 实读 643 条旧榜的三段、首尾和日期，复算 DataCite 0 及同期名义排期；不重筛旧榜，不宣告无旧 DOI 修订。llama.cpp 官方切片 24 取 6，精确版 6/6；18 条窗外只核日期，不读开发支线。除了两项精确机制，核完 GNU Make 参数、Windows CMake 版本缓存、Nix 可选打包和 nvcc 版本打印四类。#5298 核实该版本 `_WIN32_WINNT` 消费路径与上游作者所报构建失败，不能与无行为变化的 banner 混称日志修理。
- OpenAI RSS 重算 1,441 个有效日期，北京 02-04 为零，邻接 01-31/02-13。实取 [Anthropic 02-02 News](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)及 [02-05 Research](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)，可见最近的研究记录为 01-14。Google 二月 Blog 与 DeepMind P6 可见 02-02/02-06 邻接；[普通论文库回放](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)和 [Meta 旧精选](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/)正文可读但没有目标日可核的出版目录。
- [DeepSeek-Math 早期权重](https://huggingface.co/deepseek-ai/deepseek-math-7b-base/commits/main)的初始化与上传 UTC 分别 02-05 08:10:45 / 09:06:11，均属后窗。其有限主线窗口没有当窗记录；[ChatGLM3 主线](https://github.com/zai-org/ChatGLM3/commits/main/?since=2024-02-03&until=2024-02-05)实返 3 条全在北京时间 02-05，不当本窗候选。两个具名仓都不代机构历史论文库。Kimi 近窗原档是产品页，Blog 历史不及当窗；MiniMax 中文 p9 有 5 条且无下一页，最早 2024-10-23。Wayback 日期查询 Kimi/MiniMax 的现博客均仅返回 2026 捕获。
- Seed 复核 0/20/40，实返 47 个唯一 ID，夹界是 ID 28（01-19）与 ID 21（02-23），当窗 0，只计实返部分，不将元数据 52 与实体缺口归零。百度千帆 2 月真实产品表夹定 02-02/02-05，未覆盖机构论文或技术博客。MiMo 官方披露首次开源为 2025-04，不适用于本项目当窗。没查暂停混元、每周来源或其他未触发接口。

## 证据与 Books

- Qwen1.5：官方 RSS 日期、早期博客 87,204 bytes 与精确配置绑定首发六档。另复核 [7B 不可变目录](https://huggingface.co/api/models/Qwen/Qwen1.5-7B/tree/9dedb0ec5a2e89303a5123f4cf1701460805f82c)有 15 个对象、4 片权重和索引，未下载权重，也不把现在可见 Git 目录当作 02-03 公开记录。两份配置的 MHA 和位置字段不证明实际长文质量。Ch35 的[目标制品生成与重新评估](../../../../../books/part-04-training-system/35-checkpoint.md#格式转换与在线交接让目标消费者接收到同一候选)明确覆盖兼容的模型配置、tokenizer、数值表示与独立运行回归。
- #5302：同键后读覆盖与继续采集分开；Ch49 的[校准人口与重构](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已有绑定样本人口、校准统计和目标、重新验 artifact 的责任。此版 map 行为只留日报，不说书稿已经记录该实现。
- #5301：具体母事件为 [Vulkan #2059](https://github.com/ggml-org/llama.cpp/pull/2059)，本窗只审 Intel 的适用路径及反量化防回归；公开 set/get/copy async 和 synchronize 四槽仍无回调。支持限定当前版本，不把补丁登记成新后端或泛化设备选择规则；仅报告。
- Books 两项已有覆盖、一项仅报告；没有新增书稿落点，未改共享章节。报告未运行历史编译、模型、GPU 测试，不据代码审阅发运行保证。
