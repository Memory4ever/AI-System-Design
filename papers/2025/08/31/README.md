# Daily Research — 2025-08-31

**规范：** V3
**窗口：** 2025-08-30 ～ 2025-08-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T22:04:04+08:00

## 1. 结论

本窗确认两个候选家族，均通过独立证据复核。Moreh 的同机对照说明软件栈会改变 MI300X 的吞吐—延迟曲线，但吞吐和平均 TPOT 改善并不保证 TTFT 同向，更不等于 SLO 达标。llama.cpp 同日的发布说明了三个不同的边界：复用读缓冲不必在每次使用前同步、存储半精度不要求用半精度做累加、默认启用优化仍须检查实际设备与 KV 表示能否回退。

Books：Moreh 和 Vulkan 局部屏障仅报告，CUDA 计算类型纠错已有覆盖；[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置) 实际整合默认算子、实际设备与 KV 格式能否回退的边界，并通过独立写后复核。arXiv 无可见的本窗常规公告，不等无任意来源发表；其他历史目录限制和腾讯混元停查仍按 §5 隔离。

## 2. 来源覆盖

查询、停止位置、排除项和原始链接见[本日 sources](../_sources/daily-20250831/SOURCES.md)，首批见[校准记录](../_sources/daily-20250831/CALIBRATION.md)。只扫日频及命中触发的按需入口。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 08-31 与 Index 09-04 UTC 回放，读到 08-28 gpt-realtime/08-27 的首屏记录；补 API 八月变更及 09-02 官方公告 | 已检查 | 限 Research/Index 首屏与日期补检 |
| SRC-ANTHROPIC | 08-31 与 09-02 UTC Research 双回放，核研究条目发布时间和 08-27 联合安全评估 | 已检查 | 回放只覆盖目录当时可见条目 |
| SRC-GOOGLE-AI | DeepMind News 第 6 页和 Publications 第 2 页跨 08/09 边界；Google Research pubs 两个 09-01 UTC 首屏实际回放及具名补检 | 受阻 | Google Research 列表只有出版年，无法恢复当窗完整历史分页及逐日归属 |
| SRC-META-AI | FAIR Research 08-30/09-01 UTC 与 Blog 09-02 UTC 第 1 页实际回放；定点排 DINOv3、08-27 Llama 应用 | 已检查 | 仅可见目录与话题，未证明已迁移的历史发表页完整 |
| SRC-QWEN | 官方旧 Blog 09-01 UTC 第 1 页，最新当时条目 Qwen-Image-Edit（08-19 BJT）；定点核公开制品线索 | 已检查 | 旧 Blog 首屏范围，不覆盖仓库普通改动 |
| SRC-DEEPSEEK | 官方 News/API News，核 V3.1（08-21）和 Terminus（09-22）之间日期及组织新仓线索 | 已检查 | 不把无新仓当作无版本事件 |
| SRC-MOONSHOT | Kimi Platform Blog 的 08-22 至 09-05 相邻条目、MoonshotAI 组织及具名 Edge 线索 | 已检查 | 无可信官方 Edge 制品/技术发布，不计入候选 |
| SRC-TENCENT-HUNYUAN | 按明确停查要求跳过全部入口 | 受阻 | 未请求，未绕过，不能判零命中 |
| SRC-ZAI | Research 首查，官方发布表、GLM-4.5V 制品和 AMA 定点辨日 | 受阻 | Research 未恢复目标时段完整有日期目录；发布表有界检查不补齐论文目录 |
| SRC-BYTEDANCE-SEED | Research/Papers 近窗回放、官网 2025 论文与 Blog API 首批、次页边界和 Seed-OSS 制品 | 已检查 | 年度可见日期切片跨窗，未见本窗技术条目；不包含目录外首发。 |
| SRC-BAIDU-ERNIE | 旧官方 Blog 09-27 UTC 回放及现 Research 目录均见 08-14 FastDeploy 2.0 → 09-12 PLAS；补官方 GitHub 入口 | 已检查 | 限官方目录可见技术发布，不扫普通提交 |
| SRC-XIAOMI-MIMO | 官方 Paper/Blog、组织仓及 MiMo-VL 2508 两个制品页；核 08-07 Hub 创建事实及后续 MiMo-Audio 入口 | 已检查 | “2508”不是公开日；未把 Hub 创建或当前更新时间当首次公开 |
| SRC-MINIMAX | 中英 Blog、Agent Tech Blog、组织仓；定点跨 08-28 Hailuo 与 09-11 Music 原始公告 | 受阻 | 当前 Blog/Agent 列表没有回到目标日的完整历史切片 |
| SRC-ARXIV | 2025 公告规则、Labor Day 特例、cs 全分类实质回放、具名前后正控与 DataCite 注册例外检查 | 已检查 | 不含外站首公开、无列表痕迹的异常或未被存档的瞬时变化 |
| SRC-LLAMA-CPP | b6327 及 Nemotron 适配线索触发；定点 b6318 至 b6327 发布时间及本窗四条关联 PR | 已检查 | 只判所见版本和关联实现，不扫其他日或全部 PR |
| 表外：[Moreh](https://moreh.io/blog/) | 定点 08-30 Llama 70B 报告；08-29 DeepSeek 同系列是另一事件 | 已检查 | 厂商整栈证据，不验证独立复现 |
| 表外：[NHSJS](https://nhsjs.com/) | 命中一篇端侧音频分类材料，核摘要、Fig. 1 和出版日期口径 | 已检查 | PDF 与网页日期不同，已明确贡献排除，不追具体首公开日 |
| 补检：[Hugging Face](https://huggingface.co/) | 具名索引线索回到实际模型卡、提交和作者公告；非全站扫描 | 已检查 | 只覆盖具名线索 |

其余按需入口没有可证的窗内重要发布、协议变更或候选证据依赖，未启动；周频未扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Moreh vLLM Performance Evaluation: Llama 3.3 70B on AMD Instinct MI300X GPUs](https://moreh.io/technical-report/moreh-vllm-performance-evaluation-llama-3-3-70b-on-amd-instinct-mi300x-gpus-250830/) | 2025-08-30 | 固定模型、设备和 TP 的整栈替换使负载曲线和指标变化可见；2 + 2 + 1 = 5 | 标准完成 | 仅报告：具名厂商对照，不增加可归因的长期机制 |
| [llama.cpp b6323–b6325 当窗发布](https://github.com/ggml-org/llama.cpp/releases/tag/b6325) | 2025-08-30 | 设备放置、注意力支持与 KV 类型共同决定默认路径是否可用及能否回退；2 + 2 + 2 = 6，同家族不累加发布数量 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置)，回退取决于实际执行路径与 KV 表示，独立写后通过；另两件处置见 §4 |

## 4. 证据与知识整合

### [Moreh vLLM Performance Evaluation: Llama 3.3 70B on AMD Instinct MI300X GPUs](https://moreh.io/technical-report/moreh-vllm-performance-evaluation-llama-3-3-70b-on-amd-instinct-mi300x-gpus-250830/)

官方页 08-30 版，读 Experimental Setup、Table 2、Figs. 1–4 与 [PDF Appendix](https://moreh.io/assets/moreh-vllm-performance-evaluation-llama-3-3-70b-on-amd-instinct-mi300x-gpus-250830.pdf#page=10) 相关行。Moreh vLLM 0.9.0 对 ROCm vLLM 0.9.2；一台 8 卡 MI300X 服务器实际用两卡，TP=2、报告列 ROCm 6.8.5。作者用 `benchmark_serving` 比较 64 点：ISL 1/4/16/32K，OSL 1/4K，每个输入长度分两组，最大并发依次为 512/256/64/32。专有计算/通信库、模型改动、engine 改动同时变化，不能拆出各项因果贡献。

当 ISL/OSL 为 1024/1024 且并发 1，Moreh/基线分别为 45.78/31.83 output tok/s，均值 TPOT 21.73/31.33 ms，但均值 TTFT 135.29/124.99 ms，首 token 更慢；图 4 画的是 TPOT 而非 TTFT。ISL/OSL 16384/4096 时，Moreh 从并发 32 增到 64，输出吞吐 412.69 → 413.45 tok/s，均值 TTFT 26.94 → 161.15 s，显示吞吐平台并非可用容量平台。精度/量化、实际 batch 和调度参数、到达过程与失败人口、重复统计、输出质量和 SLO：`Not Disclosed`。无尾分位或 goodput 证据，不支持普遍提速、成本节省、换卡或生产准入。

**Books：仅报告。** `INFER-VLLM` [Ch50 多 backend 执行身份](../../../../books/part-05-inference-system/50-vllm.md#从机制演进到系统设计)已要求记录实际 dispatch，`INFER-SCHEDULING` [Ch56 目标函数](../../../../books/part-05-inference-system/56-inference-scheduling.md#目标函数不止吞吐)已将达标人口、TTFT、平均 TPOT、goodput 分开。本评测未公开新机制，也没有同精度及等质控制和路径归因，保留案例而不补写倍数。

### [llama.cpp b6323–b6325 当窗发布](https://github.com/ggml-org/llama.cpp/releases/tag/b6325)

- **[b6325](https://github.com/ggml-org/llama.cpp/releases/tag/b6325) / [#15434 精确合入](https://github.com/ggml-org/llama.cpp/commit/e81b8e4b7f5ab870836fad26d154a7507b341b36)**：本窗处理合并与 release，非 08-19 PR 首公开。精确差分 `common/arg.cpp`、`include/llama.h`、`src/llama-model.cpp` 和 `src/llama-context.cpp`：通用默认请求最大 GPU 层数（旧 Metal 例外已是该选择），FlashAttention 由布尔值改成三态，默认 `auto`。预留图中逐层核已排定 FA 节点设备与层设备；失配时可关 FA 并重新预留，量化 V 依赖 FA 时直接拒绝而非静默回退。另有量化 K/V block 与 head width 对齐检查；源码明示 `--no-kv-offload` 的设备判据不可靠。多了一次图计划/可能重新预留，不证明更省显存、更快或设备容量自动适配。无匹配性能评测：模型/硬件/负载/批并发/精度/SLO/evaluator 不适用作性能结论。因默认与兼容合同实际变化，仅深入这条链。**Books：整合。** `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#异构-kernel-placement-先证明依赖再决定放置)已落盘；独立回读确认未把默认值等同于已验兼容或性能。
- **[b6323](https://github.com/ggml-org/llama.cpp/releases/tag/b6323) / [#15544](https://github.com/ggml-org/llama.cpp/pull/15544/files)**：比较合并差分中四个 Vulkan matmul/matvec 路径；同 tensor 与转换 pipeline 命中时复用已转换 `prealloc_y`，仅在要覆盖写且 pending 标记要求时保留屏障；不是无条件删除同步。作者对 RTX 5090/4070 的 Qwen3-30B-A3B Q2_K、DeepSeek-V2-Lite Q4_K_M、gpt-oss-20b MXFP4 做 FA 开启的 `pp512` 前后对照（100 重复，0 生成 token）；5090 的前两项有改善，gpt-oss 很小，4070 差距更小。不是在线吞吐；实际 batch、并发、整模型质量与 SLO `Not Disclosed`。**Books：仅报告** `INFER-TENSORRT-LLM` Ch49；这次只证明该实现将屏障移动到覆盖写分支，不给一般跨图或跨队列复用安全保证，也没有书稿约束需要改变。
- **[b6324](https://github.com/ggml-org/llama.cpp/releases/tag/b6324) / [#15683](https://github.com/ggml-org/llama.cpp/pull/15683/files)**：因编译纠错深入核对 [#15680](https://github.com/ggml-org/llama.cpp/issues/15680) 状态与 `ggml/src/ggml-cuda/conv2d.cu`，模板权重类型仍在，输入本来就是 FP32；不再转成权重类型后运算，乘法和累加均保持 FP32，避免 CUDA `half` 转换歧义；不是把所有权重改成 FP32。作者只给 RTX 4090 的 F16/F32 kernel 权重与一组 Conv2D shape 的算子级前后 TFLOPS，差别很小；无 Pascal 实测，无等价证明或端到端回归，模型、请求 ISL/OSL、并发和 SLO 不适用于该算子测试。**Books：已有覆盖** `INFER-TENSORRT-LLM` [Ch49 Lowering 与低精度执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#lowering-与低精度执行都需要可回归的-commit-boundary)已经将编译、数值等价和实际负载回归分成不同验收，不能用编译修复或微测结果跳过后两项。

## 5. 缺口与下一步

- **本窗终态保留项**如下，不用于正面证据、Books 或无遗漏断言；只按所列条件定点重开。
- **隔离的覆盖片段**：Google Research pubs、Z.ai Research、MiniMax 的历史切片缺口，详见 sources 对应行；仅在取得目标日有效目录/分页或具名原件时定点重开。腾讯混元按用户指示停止，不请求、不绕过、不推定无发布。
- **窗外，不属于本窗**：GAM 已由真实 09-03 BJT 公告证明窗外，并在既有 09-03 sources 命中，原归属保留；b6327 的 UTC 08-30 17:24:47 对应 BJT 08-31。两者均未作为本日候选，其他日期未改。

## 6. 复核

复核者：主会话（非作者，日期、证据和整日）；Epicurus（非写入者，Ch49 写后）。

结论：通过

复核了 14 个日频来源及实际触发的 llama.cpp，按来源记录核其停止点、历史限制及三条表外/补检范围。抽核 Seed 官方历史 API、arXiv 2025 公告和 Labor Day 例外、具名正控与发布时间；未把快照、提交或 DOI 登记单独当公开日，不用 Catchup。两家族全部复核：Moreh 复算附录的 1024/1024、并发 1 的逆向 TTFT 与高并发长请求的均值 TTFT 反例；llama.cpp 核 b6323/24/25 的合并补丁和发布时刻。b6322 只去警告，b6327 为次日；原始来源记录中的 #15676 只作既有模型适配线索；不把提案当通用工具语义变化。分层复核 Jackrong 精确模型卡、旧权重的 GreenBitAI 复用和 NHSJS 特定任务组合，未重读所有普通排除。Epicurus 实读 Ch49 实际段落与前后文、章末注，确认拒绝量化 V 的分支及 no-KV-offload 限制。其余历史范围只按 §5 采用可得证据。

机械检查：V3、限定本地链接与 Markdown diff 空白检查通过。机械校验不替代独立语义复核。
