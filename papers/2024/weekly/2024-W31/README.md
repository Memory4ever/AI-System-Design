# Weekly Research — 2024-W31

**规范：** V3
**窗口：** 2024-07-28 ～ 2024-08-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T14:25:41+08:00

## 1. 结论

08-04 汇编。同周两个 FlashInfer 版本分别修清 layout stride 与 replay 的批长语义；SGLang 的 chunked prefill 另有请求内缓存，不能由它推出跨请求共享。KServe 的 template 输入与 FLUX.1 的模型分发都按确版分层。

逐份复用了七份已验收 Daily。四个家族通过独立复核，本周未写 Books；Mistral 同期 JS/Agents 确版等外部材料单独保留。

## 2. 来源覆盖

[七日路径、窗口与实际复用](../_sources/DAILY_REUSE.md#2024-w31)、[机构实查及停止](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[工程 A 正式对象](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[工程 B 正式对象](../_sources/RELEASES_B.md#全年-github-release-时钟索引)、[同期 PyPI](../_sources/PYPI.md#2024-w31)、[实际触发](../_sources/DAILY_TRIGGERS.md)、[本周证据与排除](_sources/FIRST_PASS.md)。日级只复用路径、窗口、来源、证据及 Books 决定，不重抓。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-ANTHROPIC | 受阻 3 / 检查 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-GOOGLE-AI | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-META-AI | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-QWEN | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-DEEPSEEK | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MOONSHOT | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-TENCENT-HUNYUAN | 受阻 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 原授权暂停，不访问 |
| SRC-ZAI | 受阻 5 / 检查 2，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BYTEDANCE-SEED | 受阻 3 / 检查 4，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-BAIDU-ERNIE | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-XIAOMI-MIMO | 不适用 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 不适用 | 限该公开发布线 |
| SRC-MINIMAX | 受阻 6 / 检查 1，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 受阻 | 沿相应日报 §5 等同日官方具名证据，不推零 |
| SRC-ARXIV | 检查 7，复用[本周实际 Daily 切片](../_sources/DAILY_REUSE.md#2024-w31) | 已检查 | 限原报告实际主题、查询和停止边界 |
| SRC-MISTRAL | 7 月发布档有 07-29 两条，但 Python 1.0.0 固定对象与包为 BJT 08-08 | 已检查 | 不从 2025 API 反推早期接口；详见证据账 |
| SRC-AI2 | Research offsets 81/90/99/108 跨年夹界，Papers 按可见主题抽取 | 已检查 | 发表年不代公开日，Papers 宽列表不全扫 |
| SRC-BLACK-FOREST-LABS | 08-01 初发原件和 dev 库日期分开 | 已检查 | 仅按官方公开路径和版内披露 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 实读旧端 10-31 π₀ | 受阻 | 只保本窗缺可定日同期技术档，不从早端推此前不存在 |
| SRC-WORLD-LABS | 官方 Research 最旧 12-02，个人外链不作机构原件 | 受阻 | 欠可定日的本窗技术档 |
| SRC-SSI | 官网使命与 Updates 最早 09-04 融资 | 受阻 | 不能据融资、下界或当前目录写历史零；不读风险正文 |
| SRC-REFLECTION-AI | Blog/Newsroom 实读早端在 2025/2026 | 受阻 | 需要同期官方公开资料 |
| SRC-AMI-LABS | 2026-03-10 Official launch | 不适用 | 不拿前身项目填 2024 |
| SRC-THINKING-MACHINES | Connectionism 与 News 实读旧端 2025-09/10 | 受阻 | 只能补同期技术档或正式公开起点 |
| SRC-PRIME-INTELLECT | 官方 Blog 04-23→07-01/07-11→10-11→11-29，2025-01-06 夹界 | 已检查 | 商业入口、开训和完成分别记 |
| SRC-SAKANA-AI | 08-02 EvoVLM-JP 官方制品、官方评估与母路线区分 | 已检查 | 不把底座已有多图接口当合并新机制 |
| SRC-RECURSIVE | 官方 2026 公开启动 | 不适用 | 不以个人先前活动倒签 |
| SRC-MIND-LAB | Updates 早端 2025-12-01 机构公开研究线 | 不适用 | 不套母机构材料 |
| SRC-SAND-AI | Research 三条具名原件止于 2025-04-21 | 受阻 | 缺可定日同期原件，不推机构未存在 |
| SRC-EVERMIND | Blogs 实得最早 2025-11-18 | 受阻 | 缺同期署名材料 |
| SRC-METR | Research 可见 2023-07→2025-01，复用普通评估切片 | 已检查 | 范围外材料不打开，不作目录命中为零 |
| SRC-PYTORCH | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-MEGATRON-LM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-DEEPSPEED | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VERL | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-VLLM | 恢复后的正式清单，无当窗对象；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 限正式 Release 对象，不评价仓库全部提交或分发 |
| SRC-SGLANG | v0.2.9 在 08-02 BJT（08-02T08:55:00Z，ID 168404687）；邻近 0.2.6/.7/.8/.9.post1 仍只是包记录；[同入口 9 页收据](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单) | 已检查 | 确版审阅和 Books 另见 §3–5；对象时钟不代包时钟 |
| SRC-TRITON-LANGUAGE | 已验末页，2024 没有正式 Release 对象 | 受阻 | 仅裸 tag 首发时钟待有日期的同期原件，不由对象空推无源码 |
| SRC-FLASHINFER | 0.1.2（07-29）与 0.1.3（07-31）；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-NCCL | 厂商归档与 PyPI 已见范围；[原 API 恢复后 8 个具名旧对象均 404](../_sources/RELEASES_B.md#nccl-旧档与受阻) | 受阻 | 仅旧正式对象不可取得；不是当前限流、不是未发版本 |
| SRC-HF-TRANSFORMERS | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-KSERVE | 0.13.1（07-29），官方对象及同日 PyPI；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-RAY | 2.34.0 的 PyPI 07-31、Release 08-01，实读普通变更后排除；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 已检查 | 仅可复核的正式对象和具名范围 |
| SRC-MCP | 恢复前共享 B 已检查正式列表至末页，本周无该源正式对象；[B 实查](../_sources/RELEASES_B.md#全年-github-release-时钟索引) | 不适用 | 仅可复核的正式对象和具名范围 |
| SRC-OPENREVIEW | 日报登记仅未触发，不新增查询 | 未触发 | 只复用日报实查，不打开无关入口 |
| SRC-LLAMA-CPP | 07-29、08-01 Daily 已核具名事件 | 已检查 | 只复用日报实查，不打开无关入口 |
| SRC-LM-EVAL-HARNESS | 08-01、08-02 Daily 已核具体事件 | 已检查 | 只复用日报实查，不打开无关入口 |
| SRC-TENSORRT-LLM | 08-01 Daily 原记录 | 已检查 | 只复用日报实查，不打开无关入口 |

## 3. 候选与判断

下列四项已按确版独立核证；已验收 Daily 的同一事件不另计。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.1.2/0.1.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.2) | 2024-07-29 | packed 输入 stride 与 ragged Graph 的批长反例；2+2+2=6 | 标准完成 | 已有覆盖 · `INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) 已分开 layout 和 sequence 边界；版本算式仅报告 |
| [KServe 0.13.1](https://github.com/kserve/kserve/releases/tag/v0.13.1) | 2024-07-29 | 模板请求是否渲染 generation prompt 是可检接口；2+2+1=5 | 标准完成 | 仅报告：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#control-plane-与-data-plane) 已分资产、接口与实际运行；不新增配置名清单 |
| [FLUX.1](https://bfl.ai/blog/24-08-01-bfl) | 2024-08-01 | 混合 flow 模型与分发变体分开；2+2+1=5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已讲 flow 范式，不用版本方案替代机制 |
| [SGLang 0.2.9](https://github.com/sgl-project/sglang/releases/tag/v0.2.9) | 2024-08-02 | 关闭前缀共享仍可用请求内分块 cache；2+2+2=6 | 标准完成 | 仅报告：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 已讲 RadixCache 的共享和请求生命周期；只补版本回退关系，不改变通用语义 |

## 4. 证据与知识整合

### [FlashInfer 0.1.2/0.1.3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.1.2)

[#404](https://github.com/flashinfer-ai/flashinfer/pull/404.diff) 把 packed prefill 的 Q/KV stride 带进偏移，并把 Q 的读 stride 与 O 的写 stride 分开，不等任意布局。[0.1.3 #412](https://github.com/flashinfer-ai/flashinfer/pull/412.diff) 固定 batch 为 `len(qo_indptr)-1`，检查 `len(kv_indptr)==batch+1`，因为两组指针含批尾端点。不推 CUDA Graph 支持任意形状或 decode 同等适用。

### [KServe 0.13.1](https://github.com/kserve/kserve/releases/tag/v0.13.1)

[#3775](https://github.com/kserve/kserve/pull/3775.diff) 给 HF 与 vLLM completions 的指定 `apply_chat_template` 调用传 `add_generation_prompt=True`；实际输出由模板决定，不是修改权重或任意模板统一添加固定 marker。同版依赖升级不作新机制。

### [FLUX.1](https://bfl.ai/blog/24-08-01-bfl)

官发只担保 12B 家族用 multimodal/parallel diffusion transformer blocks 与 flow matching，并区分 pro 的服务入口、从 pro guidance-distilled 的 dev 权重及另发的 schnell。仓库创建时钟不代权重首次公开；无同预算、同算力实验可隔离架构组件，不读后到技报补日期。

### [SGLang 0.2.9](https://github.com/sgl-project/sglang/releases/tag/v0.2.9)

[发布说明的 #800/#811](https://github.com/sgl-project/sglang/releases/tag/v0.2.9#highlights) 给 chunked prefill；[#811](https://github.com/sgl-project/sglang/pull/811.diff) 在开启 chunk 且关 RadixCache 的入口改用 ChunkCache。这保留请求内分块执行的 KV 状态，不等能跨请求匹配 radix prefix，不将 logprob 改名或模型注册解释为新调度。

## 5. 缺口与下一步

**本窗终态保留项：** 机构、每日来源及 Mistral JS/Agents 同期入口缺件按原材料、原 §5，只接可以定日的同版资料；不把后出 SDK 倒填。混元及原暂停身份不打开，不使用 Catchup。NCCL 原 API 已恢复、具名旧对象 404；只待同版同期发布原件。Triton 裸 tag 只待同期官方可定日原件。条件满足才定点重开，不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

核 07-29～08-04 七份原日窗与触发记录，A 唯一 SGLang，B 的两份 FlashInfer、KServe 和 Ray 四个正式对象与独立分发时钟。实读 FlashInfer #404 的 Q/O stride 单独计算、#412 批尾指针减一、KServe #3775 两处模板入口、BFL 当日变体与 flow 表述、SGLang #811 在禁用 Radix 但启用 chunk 条件下的请求 cache。边界是不承诺任意 layout、任意模板文本或跨请求 radix 命中。代表排除包括 Ray 2.34.0 的兼容/日志等范围、Sakana 新工件非独立合并机制、Mistral 后出的同名 SDK。Ch47/61/24/51 已有机制保持，不写 Books，未运行测试。

