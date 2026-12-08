# Weekly Research — 2024-W37

**规范：** V3
**窗口：** 2024-09-08 ～ 2024-09-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:25:41+08:00

## 1. 结论

09-15 汇编。NCCL 增加的是具名拓扑的 PAT 算法与可选 profiling 两条线；vLLM 的小版本分别约束视觉 chunking、文本流结束的最后释放。Pixtral 工件与 Qwen2-VL 的初次后端交付已在日报验收，不重列。

逐份复用了七份已验收 Daily。两项周级家族已通过独立复核，不写 Books；NCCL 的早期官方 Release 时钟缺件不改变同期分发时钟。

## 2. 来源覆盖

[七日路径、窗口与实际复用](../_sources/DAILY_REUSE.md#2024-w37)、[机构实查及停止](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 正式对象](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[同期 PyPI](../_sources/PYPI.md#2024-w37)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[本周证据与排除](_sources/FIRST_PASS.md)。日级只复用路径、窗口、来源、证据及 Books 决定，不重抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 检查 6 / 受阻 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ANTHROPIC | 检查 3 / 受阻 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-GOOGLE-AI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-META-AI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-QWEN | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-DEEPSEEK | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MOONSHOT | 检查 5 / 受阻 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-TENCENT-HUNYUAN | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 原授权暂停，不访问 |
| SRC-ZAI | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BYTEDANCE-SEED | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BAIDU-ERNIE | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-XIAOMI-MIMO | 不适用 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 不适用 | 限该公开发布线 |
| SRC-MINIMAX | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ARXIV | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w37) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MISTRAL | 09-12 Daily 已验 Pixtral 初期工件；09-17 官网 API/评测在窗外 | 已检查 | 不以作者 HF 同配置提交改已验首次公开 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年夹界，Papers 按可见主题抽取 | 已检查 | 发表年不代公开日，Papers 宽列表不全扫 |
| SRC-BLACK-FOREST-LABS | 官方 sitemap 的四个可见 2024 官稿；Research 最早 2025-05-29 | 已检查 | 只限已取得的旧页，日期冲突的后出 Tools 不当本周证据 |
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
| SRC-DEEPSPEED | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VERL | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VLLM | v0.6.1 / .post1 / .post2 分别 BJT 09-12 / 13 / 14，UTC 09-11T21:44:44Z / 09-13T04:40:28Z / 09-13T18:35:43Z；各自独立对象，消费为一族；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-SGLANG | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-TRITON-LANGUAGE | 已验末页，2024 没有正式 Release 对象 | 受阻 | 仅裸 tag 首发时钟待有日期的同期原件，不由对象空推无源码 |
| SRC-FLASHINFER | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-NCCL | 09-12 的 2.23.4 cu12 包和对应厂商原档；[原 API 恢复后 8 个具名旧对象均 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) | 受阻 | 仅旧正式对象不可取得；不是当前限流、不是未发版本 |
| SRC-HF-TRANSFORMERS | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-KSERVE | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-RAY | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-MCP | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 不适用 | 仅可复核的正式对象和具名范围 |
| SRC-TENSORRT-LLM | [09-09 Daily](../../09/09/README.md#2-来源覆盖) 的原具名触发 | 已检查 | 只复用日报实查，不打开无关入口 |
| SRC-OPENREVIEW | 原日级登记未触发，不打开其它论坛 | 未触发 | 只复用日报实查，不打开无关入口 |

## 3. 候选与判断

两个家族均实际独立核证；已验收 Daily 的同一事件不另计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [NCCL 2.23.4 分发包](https://pypi.org/project/nvidia-nccl-cu12/2.23.4/#files) | 2024-09-12 | PAT 在自动模式按拓扑与协议筛选，profiler 是另一接口；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#先分清五个通信层次) 已区分原语、算法和测量，不从小版推广拓扑 |
| [vLLM 0.6.1 系列的可见状态修正](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post2) | 2024-09-14 | 流式 delta 不在完成后继续扣停止字符串留尾，视觉分块另为受限路径；2+2+2=6 | 标准完成 | 仅报告：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md) 已区分输出、停止与消费；历史 `delta` 留尾修补不改采样 |

## 4. 证据与知识整合

### [NCCL 2.23.4 分发包](https://pypi.org/project/nvidia-nccl-cu12/2.23.4/#files)

日期取 [2.23.4 精确包](https://pypi.org/pypi/nvidia-nccl-cu12/2.23.4/json)，不替 GitHub 旧对象。确版 [调优条件](https://github.com/NVIDIA/nccl/blob/v2.23.4-1/src/graph/tuning.cc#L169-L179) 将 PAT 限于 SIMPLE 的 AllGather/ReduceScatter 候选而非 AllReduce；[自动门 `PAT_ENABLE=2`](https://github.com/NVIDIA/nccl/blob/v2.23.4-1/src/graph/tuning.cc#L108-L115)检查每节点一个 rank 与 host net device，非自动设置直接走其值，不能把强制设置当支持其它拓扑的证据。[Profiler](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2234/user-guide/docs/env.html#nccl-profiler-plugin) 无插件时未启用，观察与选择分开。

### [vLLM 0.6.1 系列的可见状态修正](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post2)

[0.6.1](https://github.com/vllm-project/vllm/releases/tag/v0.6.1) 的 Qwen2-VL 适配沿 [09-13 Daily](../../09/13/README.md#4-证据与知识整合)。[.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.1.post1) 明说本版视觉分块关闭，[#8415](https://github.com/vllm-project/vllm/pull/8415.diff) 的 Pixtral 测试明确设为 false；不把普通文本 chunking 或后来所有视觉路径写成关闭。[.post2 #8468](https://github.com/vllm-project/vllm/pull/8468.diff) 只在确需 truncate 时从 `delta` 终点扣留尾长，并用输出模式和完成标志的测试覆盖接口。这不是重定义 EOS，不代表所有 tokenizer 或流质量已复现。

0.6.1 两项具名发布声明另限在确版内：[#8248](https://github.com/vllm-project/vllm/pull/8248.diff) 从重复的 packed 读取地址改为读取压缩列、在核内 interleave，组内 zero/scale 广播；不改 AWQ 格式或由此采纳发布说明的吞吐倍数。[#6566 的适配器接口](https://github.com/vllm-project/vllm/blob/v0.6.1/vllm/entrypoints/openai/serving_engine.py#L454-L482) 写的是 Serving 实例的 adapter 请求记录；其返回不能当各 worker 已加载、旧流已排空或显存已回收的确认。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 与 [Ch50](../../../../books/part-05-inference-system/50-vllm.md#dynamic-lora-进入-runtime-后改变了什么) 已分别区分表示/执行与资产/驻留；此处只保历史确版边界，同族不重计。

## 5. 缺口与下一步

**本窗终态保留项：** 机构与每日来源的同期缺件沿上述实际日期、原入口和原 §5，只接有日期的同版资料。混元及原暂停身份不打开，不使用 Catchup。NCCL 原 API 已恢复、具名旧对象 404；只待同版同期发布原件。Triton 裸 tag 只待同期官方可定日原件。只在证据或授权对应原窗时定点重开，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 09-09～09-15 日级回执与触发，A 三个正式对象及同期包的具体日期、B 确定的旧 NCCL 延续边界。实读 NCCL 调优门、SIMPLE 与非 AllReduce 的反侧及包首件，补自动设置与显式强制的差异；实读 vLLM post2 的 truncate 分支/具名测试、post1 的 Pixtral 实际开关、AWQ #8248 和旧 adapter 服务映射，均不外推服务性能或通用 GPU 驻留。前序模型工件已获日级处置，不另纳 Books；Ch36/44/49/50 的现有边界不改。未运行历史回归。

