# Weekly Research — 2024-W25

**规范：** V3
**窗口：** 2024-06-16 ～ 2024-06-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:25:41+08:00

## 1. 结论

06-23 汇编。FlashInfer 将 Q/KV 的 dtype 装配与 prefill 的 split-KV 排程分开；NCCL 将一部分连接支出移到首次使用；Ray 区分相关标识与内部状态键；DeepSpeed 修正 sequence all-to-all 回排的实际轴。

逐份复用了七份已验收 Daily。4 个家族通过独立复核，均保持已有覆盖或仅报告，未写 Books。NCCL 2.22.3 日期指 06-19 分发包，不声称同日官方 GitHub Release。

## 2. 来源覆盖

[七日路径、窗口与实际复用](../_sources/DAILY_REUSE.md#2024-w25)、[机构实查及停止](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 正式对象](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[同期 PyPI](../_sources/PYPI.md#2024-w25)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[本周证据与排除](_sources/FIRST_PASS.md)。日级只复用路径、窗口、来源、证据及 Books 决定，不重抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ANTHROPIC | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-GOOGLE-AI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-META-AI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-QWEN | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-DEEPSEEK | 受阻 5 / 检查 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-MOONSHOT | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-TENCENT-HUNYUAN | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 原授权暂停，不访问 |
| SRC-ZAI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BYTEDANCE-SEED | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BAIDU-ERNIE | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-XIAOMI-MIMO | 不适用 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 不适用 | 限该公开发布线 |
| SRC-MINIMAX | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ARXIV | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w25) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MISTRAL | 复用官方 News 混合旧切片和发布档至 2024-01-11 | 已检查 | 只限可见档；已审工件不按后出官博挪日 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年夹界，Papers 按可见主题抽取 | 已检查 | 发表年不代公开日，Papers 宽列表不全扫 |
| SRC-BLACK-FOREST-LABS | 08-01 官网公开启动与首次模型套件 | 不适用 | 限该公开发布线 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 实读旧端 10-31 π₀ | 受阻 | 只保本窗缺可定日同期技术档，不从早端推此前不存在 |
| SRC-WORLD-LABS | 官方 Research 最旧 12-02，个人外链不作机构原件 | 受阻 | 欠可定日的本窗技术档 |
| SRC-SSI | 官网使命与 Updates 最早 09-04 融资 | 受阻 | 不能据融资、下界或当前目录写历史零；不读风险正文 |
| SRC-REFLECTION-AI | Blog/Newsroom 实读早端在 2025/2026 | 受阻 | 需要同期官方公开资料 |
| SRC-AMI-LABS | 2026-03-10 Official launch | 不适用 | 不拿前身项目填 2024 |
| SRC-THINKING-MACHINES | Connectionism 与 News 实读旧端 2025-09/10 | 受阻 | 只能补同期技术档或正式公开起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 04-23→07-01/07-11→10-11→11-29，2025-01-06 夹界 | 已检查 | 商业入口、开训和完成分别记 |
| SRC-SAKANA-AI | 官方 Blog 2023-07 与 2025-01 夹住 2024；中间按具名稿、英日去重 | 已检查 | 不续母项目/安全范围外的主题 |
| SRC-RECURSIVE | 官方 2026 公开启动 | 不适用 | 不以个人先前活动倒签 |
| SRC-MIND-LAB | Updates 早端 2025-12-01 机构公开研究线 | 不适用 | 不套母机构材料 |
| SRC-SAND-AI | Research 三条具名原件止于 2025-04-21 | 受阻 | 缺可定日同期原件，不推机构未存在 |
| SRC-EVERMIND | Blogs 实得最早 2025-11-18 | 受阻 | 缺同期署名材料 |
| SRC-METR | Research 可见 2023-07→2025-01，复用普通评估切片 | 已检查 | 范围外材料不打开，不作目录命中为零 |
| SRC-PYTORCH | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-MEGATRON-LM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-DEEPSPEED | v0.14.4 在 06-22 BJT（2024-06-21T17:33:01Z，ID 161715802）；窗内 A 唯一正式对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-VERL | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VLLM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-SGLANG | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-TRITON-LANGUAGE | 已验末页，2024 没有正式 Release 对象 | 受阻 | 仅裸 tag 首发时钟待有日期的同期原件，不由对象空推无源码 |
| SRC-FLASHINFER | v0.0.5（06-20）与 0.0.6（06-22）；后者注记的小 query 1×4 warp 路径未启用；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-NCCL | cu12 2.22.3 06-19 包与确版档；[原 API 恢复后 8 个具名旧对象均 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) | 受阻 | 仅旧正式对象不可取得；不是当前限流、不是未发版本 |
| SRC-HF-TRANSFORMERS | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-KSERVE | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-RAY | ray-2.30.0，06-21 BJT；发布与 PyPI 同日不同钟；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-MCP | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 不适用 | 仅可复核的正式对象和具名范围 |
| SRC-LLAMA-CPP | [06-19 Daily 的具名范围](../../06/19/README.md#2-来源覆盖) | 已检查 | 只复用日报实查，不打开无关入口 |

## 3. 候选与判断

以下四个家族已独立核证；已验收 Daily 的同一事件不另计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.0.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.5) | 2024-06-20 | 解码 Q/KV 独立类型，另有 prefill 按 Q tile/KV chunk 估算 split；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) 解释分段统计及合并；具名类型装配仅报告 |
| [NCCL 2.22.3 分发包](https://pypi.org/project/nvidia-nccl-cu12/2.22.3/#files) | 2024-06-19 | 初始化和按需连接成本分开；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#先分清五个通信层次) 的算法与通信状态分责不因此改变；该版没有同拓扑运行对照 |
| [Ray 2.30.0](https://github.com/ray-project/ray/releases/tag/ray-2.30.0) | 2024-06-21 | 外部相关 ID 与内部接收状态的索引分工；2+2+2=6 | 标准完成 | 仅报告：`PLATFORM-LOGGING` [Ch68](../../../../books/part-06-ai-infrastructure/68-logging.md#correlation-与因果边界) 已讲 ID 语义，特定 proxy 状态表不泛化 |
| [DeepSpeed 0.14.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.4) | 2024-06-22 | 固定 sequence all-to-all 回排轴，区分 shape 合法与 token/head 身份；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 已拥有 Ulysses 的 sequence/head 交接；只记录该版分支修正 |

## 4. 证据与知识整合

### [FlashInfer 0.0.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.5)

[#286](https://github.com/flashinfer-ai/flashinfer/pull/286.diff) 给 single/paged decode 独立的 Q 和 KV 类型，K/V 仍共享后者，不保证任意 dtype 组合。[#310](https://github.com/flashinfer-ai/flashinfer/pull/310.diff) 的 prefill handler 依据 Q tile 和 KV chunk 共同估算网格，只在分割路径配临时状态；不等引擎把 prompt 分成多轮，也没有普遍收益证据。[0.0.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.0.6) 把 1×4 warp 路径列作未启用，不另计。

### [NCCL 2.22.3 分发包](https://pypi.org/project/nvidia-nccl-cu12/2.22.3/#files)

日期是 [cu12 包](https://pypi.org/pypi/nvidia-nccl-cu12/2.22.3/json)，不是旧 GitHub 对象。[init L1153–1179](https://github.com/NVIDIA/nccl/blob/v2.22.3-1/src/init.cc#L1153-L1179) 以 cuMem 支持与运行期开关作入口，仍做通道与 NVLS 等准备；否则 eager Ring/Tree。[enqueue L503–514](https://github.com/NVIDIA/nccl/blob/v2.22.3-1/src/enqueue.cc#L503-L514) 只在选定算法的通道未初始化时标记连接。不能推出所有 transport 都改成懒建，或每个拓扑的首次 collective 更快。

### [Ray 2.30.0](https://github.com/ray-project/ray/releases/tag/ray-2.30.0)

[#45761](https://github.com/ray-project/ray/pull/45761.diff) 的 proxy 生成内部 ID，ASGI 接收队列按内部 ID 查找、登记和清理，另保 API 相关 ID。只采用状态身份与可观察相关标识分工；不推业务幂等、exactly-once、取消或吞吐。

### [DeepSpeed 0.14.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.4)

[#5664](https://github.com/deepspeedai/DeepSpeed/pull/5664.diff) 在 `single_all_to_all` 且 `scatter_idx < 2` 的回排中把 `transpose(0, 1)` 改为 `transpose(0, 2)` 再做连续化及 reshape。它不是换 collective；仅 shape 正确不足以保证序列与 head 的元素对应。未运行分布式测试，不替其他布局或已存 checkpoint 签正确性。同版构建兼容、依赖改动不另计。

## 5. 缺口与下一步

**本窗终态保留项：** 机构与每日来源的同期缺件沿上述实际日期、原入口和原 §5，只接有日期的同版资料。混元及原暂停身份不打开，不使用 Catchup。NCCL 原 API 已恢复、具名旧对象 404；只待同版同期发布原件。Triton 裸 tag 只待同期官方可定日原件。具名材料或授权可核才定点重开，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 06-17～06-23 七份 Daily 原窗口、唯一注册按需切片、同族和原隔离事项，核 A 的单个 DeepSpeed 正式对象及 B 的 FlashInfer/Ray 发行。另核 PyPI 确版 NCCL 2.22.3 时间、原 tag 的初始化与 enqueue 条件，旧对象 404 不改变分发或消费。独立对读 FlashInfer #286/#310 两条机制、Ray #45761 的内部 ID 与 API 相关 ID、DeepSpeed #5664 的单 scatter 分支；未把不同 dtype 的接口推出任意可用、把版本修补当所有布局正确，或用 0.0.6 未启用项扩大能力。已有 Ch47、Ch36、Ch68 的机制边界不重写；未运行 GPU 回归。

