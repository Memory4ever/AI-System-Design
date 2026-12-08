# Weekly Research — 2025-W05

**规范：** V3
**窗口：** 2025-01-26 ～ 2025-02-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:52:31+08:00

## 1. 结论

本周最值得保留的是三个不同的边界：**调度工作量不等于可用状态，编译成功不等于产物可跨运行库使用，端侧能装入模型不等于生成速率达标。** vLLM V1 Alpha 将调度统一到每请求 token 预算，并用 worker 局部状态和增量同步隔离 EngineCore；SGLang、Transformers 与 FlashInfer 的具名修复则分别展示了同步范围、可见位置和任务计数错配时的不同后果。PyTorch 2.6 缩小 AOT 编译产物的二进制依赖面，同时收紧 checkpoint 默认加载路径。这些是受具体版本限制的机制与纠错，不是统一引擎、低精度路径或新兼容接口的普遍性能保证。

七份独立验收的 Daily 已核窗复用，不重跑、不重计。周级新增 **7 个材料家族**，6 个深入、1 个标准审阅；4 项已有章节覆盖，3 项实际整合并独立读回。原稿的 55 件旧候选与分数不继承。原始入口、发行时间和外部保留的恢复条件见[发现记录](_sources/DISCOVERY.md)。

## 2. 来源覆盖

每日来源直接复用以下 Daily 的 §2～§6 和原始记录。[七日原件索引](_sources/DISCOVERY.md#日级归并与日期原件)逐日链接到实际采集和复核。日期不因旧稿周一至周日口径移动：02-02 为汇编日，并非本周来源日。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日复用；[01-31、02-01 跨日卡片/模型入口](../../02/01/README.md#5-缺口与下一步)与 [02-01 API 同时公告](../../02/02/README.md#4-证据与知识整合)分开；本周核卡片具名证据。 | 受阻 | 01-30 Research 历史切片与原版卡的单日归属见 §5；并非 API 发布受阻。 |
| SRC-ANTHROPIC | 七日复用 Research/News；[01-29 原站档案](../../01/30/README.md#2-来源覆盖)与 [01-30 定向检索](../../01/31/README.md#2-来源覆盖)。 | 受阻 | 当日目录不足，不以旧列表代表最新一日；旧稿窗尾的 Constitutional Classifiers 无 W05 日期正证。 |
| SRC-GOOGLE-AI | 七日复用 DeepMind News/Google Research；[01-28 选录](../../01/29/README.md#2-来源覆盖)、[01-30 具名 Flash 可用性](../../01/31/README.md#2-来源覆盖)和 StagFormer 同核心 2025 COLM 原件。 | 受阻 | 选录不证明完整出版列表；StagFormer 缺 ICLR 早稿公开时间。 |
| SRC-META-AI | 七日复用 FAIR Publications、Meta Newsroom 与当日日报窄查；[01-29 近邻](../../01/30/README.md#2-来源覆盖)及 [01-30 滚动入口](../../01/31/README.md#2-来源覆盖)。 | 受阻 | 近邻新闻页非 FAIR 历史论文目录。 |
| SRC-QWEN | 七日复用；[01-26 VL](../../01/27/README.md)、[01-27 1M](../../01/28/README.md)与 [01-28 Max](../../01/29/README.md)分据原站。 | 受阻 | 具名材料可核，不代替 [01-30 迁移目录缺段](../../01/31/README.md#2-来源覆盖)。 |
| SRC-DEEPSEEK | 七日复用；[01-27 权重与 01-28 Janus-Pro 技术正文](../../01/29/README.md#4-证据与知识整合)不与较晚 arXiv 重计。 | 受阻 | [01-30 新闻与透明度目录](../../01/31/README.md#2-来源覆盖)具名已核，未还原整日研究目录。 |
| SRC-MOONSHOT | 七日复用 Kimi Blog 与作者仓；[01-30 日窗](../../01/31/README.md#2-来源覆盖)与已知 k1.5 窗前事件区分。 | 受阻 | 现行滚动 Blog 未提供当日历史目录。 |
| SRC-TENCENT-HUNYUAN | 继承七日报用户授权暂停，不查任何入口、分支及替代镜像。 | 不适用 | 不作覆盖或零发布断言。 |
| SRC-ZAI | 七日复用 Research、GLM 仓和发行说明；[01-28](../../01/29/README.md#2-来源覆盖)、[01-31](../../02/01/README.md#2-来源覆盖)代表历史停点。 | 受阻 | 当期模型/Agent 历史发布日期段未恢复。 |
| SRC-BYTEDANCE-SEED | 七日复用研究/技术博客、论文页、型号时间轴；[01-31 UI-TARS 具名定点](../../02/01/README.md#2-来源覆盖)确认早稿在前。 | 受阻 | Blog 近邻与当日出版目录不同，缺当窗历史段。 |
| SRC-BAIDU-ERNIE | 七日复用技术博客/维护仓；[01-29](../../01/30/README.md#2-来源覆盖)与 [01-31](../../02/01/README.md#2-来源覆盖)具名切片。 | 受阻 | 后出的 ERNIE 4.5 及最近归档不能恢复完整当日列表。 |
| SRC-XIAOMI-MIMO | 七日复用 [小米 MiMo 公开入口的历史适用性判断](../../01/31/README.md#2-来源覆盖)。 | 不适用 | 登记的公开研究与工件窗口后出。 |
| SRC-MINIMAX | 七日复用英文/中文 Blog 和 Agent 入口；[01-29](../../01/30/README.md#2-来源覆盖)限定 MiniMax-01 01-15 与 Image-01 02-28。 | 受阻 | 当前列表未恢复指定历史切片，不等于当时无技术发布。 |
| SRC-ARXIV | [七日公告原件](_sources/DISCOVERY.md#日级归并与日期原件)和原复核：01-27～01-31 五份历史主题榜，01-26 和 02-01 常规公告空档。 | 已检查 | 只授原榜窄主题；全球首公开、近邻提交和被排除家族不据此推断，未用 Catchup。 |
| SRC-MISTRAL | [News](https://mistral.ai/fr/news/?category=Product)、[发行日志](https://docs.mistral.ai/fr/resources/release-notes)核 01-13 至 02-06 的模型/API 条目；初筛 Small 3 和结构化输出普及。 | 已检查 | 不用产品整模对比归因层数或端到端延迟。 |
| SRC-AI2 | [Research 历史页](https://allenai.org/research?o=81)到 01-21 ScholarQA、02-11 OLMoE；[Papers](https://allenai.org/papers?o=111)用于身份。[Tülu 3 405B](https://allenai.org/blog/tulu-3-405b)与 01-31 Daily 精确 v3 同件。 | 已检查 | 选录不保证机构全部发布，不重复收 405B。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)到 05-29 Kontext；[Blog](https://bfl.ai/blog)页面内嵌 `publishedAt` 共 32 个不同日期值，01-16 与 05-29 相邻；再核 [Sitemap](https://bfl.ai/sitemap.xml)中的 Blog 路径。 | 已检查 | 当前公开日期层未见本窗技术条目；不宣称已恢复被下架的历史页面。 |
| SRC-PHYSICAL-INTELLIGENCE | [官网](https://www.pi.website/)相邻 01-16 FAST 和 02-04 π0/FAST 开源。 | 已检查 | 无当窗可见技术条目。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 2024-12-02 Generating Worlds 至 2025-09-16 生成进展；News 切片并核。 | 已检查 | 无当窗可见空间模型技术条目。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)从 2024-09-04 到 2025-07-03 相邻。 | 已检查 | 无当窗公开技术条目。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)可读 9/13、[Newsroom](https://reflection.ai/newsroom)及机构名日期窄查。 | 受阻 | 现有入口不提供 2025 年 1 月技术历史目录，不能用滚动首屏作零命中。 |
| SRC-AMI-LABS | [官方启动](https://amilabs.xyz/updates)为 2026-03-10。 | 不适用 | 登记来源后出。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)与[News](https://thinkingmachines.ai/news/)的技术更新最早可见为 2025 年 9 月。 | 不适用 | 登记的公开技术栏目后出，不含成员个人早稿。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 01-21 训练至 02-06 SYNTHETIC-1；01-28 TOPLOC 对照 01-29 Daily。 | 已检查 | 同家族不重列；不将检测实验当安全保证。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 01-15 Transformer² 至 02-25 TAID 总结，核 01-30 [TinySwallow](https://sakana.ai/taid-jp/)独立工件及 Daily 早稿记录。 | 已检查 | 不重算旧 TAID 机制；设备演示不支持通用质量/系统归因。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)与首页近期技术发布，检查登记范围。 | 受阻 | 无同期技术目录可界定；未确证当时入口状态。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 2026-05-12 至 10-16。 | 不适用 | 登记的论文目录后出。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1)和 [MagiAttention](https://github.com/SandAI-org/MagiAttention)作者时间线到 2025-04 初次公开。 | 不适用 | 登记的代码/论文工件后出。 |
| SRC-EVERMIND | [官方博客](https://evermind.ai/blogs)最早可见 2025-11，[EverMemOS 原稿](https://arxiv.org/abs/2601.02163) 2026-01。 | 不适用 | 登记的公开研究切片后出。 |
| SRC-METR | [Research](https://metr.org/research/)及 [Updates](https://metr.org/blog/) 01-17 至 02-08；具名 o3/o4-mini 评估在 04-16。 | 已检查 | 不移植后出评估作本窗卡片或 Beta 证据。 |
| SRC-PYTORCH | [2.6.0 release](https://github.com/pytorch/pytorch/releases/tag/v2.6.0)、包上传及 [Blog](https://pytorch.org/blog/pytorch2-6/)，版本切片 2.5.1 至 2.7.0。 | 已检查 | 只深入 AOT ABI 与默认加载两处分支。 |
| SRC-MEGATRON-LM | [Megatron Core 分发](https://pypi.org/project/megatron-core/#history) 0.9.0 至 0.10.0，核相应项目 tag 为后补。 | 已检查 | 稳定分发切片未见当窗版本，不外推到未打标签改动。 |
| SRC-DEEPSPEED | [0.16.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) 至 [0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4)及包记录夹窗。 | 已检查 | 无当窗正式发行。 |
| SRC-VERL | [项目 Releases](https://github.com/verl-project/verl/releases)、[包历史](https://pypi.org/pypi/verl/json) 0.1 至 0.2 夹窗。 | 已检查 | 未见当窗分发；未标记提交不属于这个判断。 |
| SRC-VLLM | [v0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0)与 [V1 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release)合并；v0.7.1 release 为北京时间 02-02。 | 已检查 | 不用 v0.7.1 或后续版本倒填 Alpha 能力。 |
| SRC-SGLANG | [0.4.2 差分](https://github.com/sgl-project/sglang/compare/v0.4.1.post7...v0.4.2.patch)和 [post1 差分](https://github.com/sgl-project/sglang/compare/v0.4.2...v0.4.2.post1.patch)按标题后切到受影响层，包目录核 0.4.1.post7 至 0.4.2.post2。 | 已检查 | 不把普通 patch 当逐项深审队列。 |
| SRC-TRITON-LANGUAGE | [3.2.0 tag](https://github.com/triton-lang/triton/releases/tag/v3.2.0)及[分发历史](https://pypi.org/pypi/triton/json)到 3.3.0。 | 已检查 | 本窗无独立 kernel language 发布；不混入同名推理服务器。 |
| SRC-FLASHINFER | [0.2.0.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2)变更与 [#728](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)，包目录夹于 0.2.0.post1、0.2.1。 | 已检查 | 只采受影响的 prefill planner；不据 release 说明给 SM90 通用性能结论。 |
| SRC-NCCL | [2.25.1-1 tag](https://github.com/NVIDIA/nccl/releases/tag/v2.25.1-1)、[2.25.1 厂商说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-25-1.html)及同版本包发布；后者 01-24 UTC 已可取。 | 已检查 | 保留 Blackwell 源码标签与版本边界，不重复认作 2.25.1 二进制首发。 |
| SRC-HF-TRANSFORMERS | [4.48.2](https://github.com/huggingface/transformers/releases/tag/v4.48.2)、精确 tag 和 PR，分发夹于 4.48.1 至 4.48.3。 | 已检查 | Python 3.9 回补与 HybridCache 正确性分开。 |
| SRC-KSERVE | [0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0)及包历史的 0.14.1 至 0.15.0rc1；核节点缓存、Gateway Raw Deployment 改动。 | 已检查 | RC 及控制面行为不证明稳定实现或数据面达标。 |
| SRC-RAY | [2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)至[2.42.0](https://github.com/ray-project/ray/releases/tag/ray-2.42.0)；后者 release 02-05，提交不是发版。 | 已检查 | 未见当窗正式发行。 |
| SRC-MCP | [协议 release](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2024-11-05 与 2025-03-26 相邻。 | 已检查 | 无当窗协议修订，不涵盖每个 SDK。 |
| SRC-OPENREVIEW | 复用 Daily 早稿原件；本周只补 StagFormer 标题、别名、匿名稿和 COLM 出版源。 | 受阻 | 匿名稿从何日公开未定，验证停点见 §5。 |
| SRC-MLCOMMONS | AI Field Day 触发，核 [Client 发行](https://github.com/mlcommons/mlperf_client/releases)初版 2024-12 与 v0.6 2025-04，另核 v5.0 回合时间。 | 已检查 | 不把当窗演示当新 suite。 |
| SRC-LM-EVAL-HARNESS | TinySwallow 点名后核 [v0.4.7](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.7)至 0.4.8 的发行轴。 | 已检查 | 两版均窗外；使用 harness 不证明跨模型可比。 |
| SRC-USENIX | [FAST '25 规则](https://www.usenix.org/conference/fast25/call-for-papers)与程序；区分 01-28 交稿、01-31 后可能对注册人开放和 02-25 公众批次。 | 已检查 | 不访问仅注册人可得的材料，不当公众发布日期。 |
| SRC-TENSORRT-LLM | [0.17.0 包原件](https://pypi.org/pypi/tensorrt-llm/0.17.0/json)、[NVIDIA 包索引](https://pypi.nvidia.com/tensorrt-llm/)、[正式发行](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.17.0)及 25.01 镜像矩阵。 | 受阻 | 01-31 仅见 `wheel-stub`；NVIDIA 索引现有 dev 和 post1，无 exact 0.17.0 正式 wheel。正式公告 02-07，目标版本可用日期见 §5。 |
| SRC-LLAMA-CPP | 低比特 DeepSeek-R1 当窗测量反证触发；核 [#11474 作者更正](https://github.com/ggml-org/llama.cpp/issues/11474#issuecomment-2620680641)与前后运行口径，未扫自动 build。 | 已检查 | 只采指标纠错，不宣称 MLA 路径、跨设备或生产吞吐。 |
| SRC-GATEWAY-INFERENCE | KServe Raw Deployment 触发具名检查，[#3952 diff](https://github.com/kserve/kserve/pull/3952.diff)是普通 Gateway API；Inference Extension [v0.1.0 公告](https://github.com/kubernetes-sigs/gateway-api-inference-extension/discussions/296)是 02-06。 | 已检查 | 不认定 KServe RC 已有 inference-aware 路由。 |

其余按需入口的实际触发检查与边界见[按需入口记录](_sources/DISCOVERY.md#按需入口与具名缺口)：没有为 Stanford CRFM、MLSys、JAX、TorchTitan、llm-d、Kueue、DeepEP、DeepGEMM 或 A2A 启动常规扫源；Kubeflow 只核 KServe 邻接的训练 operator 版本。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [vLLM V1 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release) | 2025-01-27 | 统一 token 预算与 TP 局部状态/diff，降低分阶段 control path 组合成本；3 + 3 + 2 = 8 | 深入完成 | 已有覆盖：`INFER-VLLM` [Ch50 V0 到 V1](../../../../books/part-05-inference-system/50-vllm.md#v0-到-v1统一的是控制对象不是阶段物理特征) |
| [PyTorch 2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) | 2025-01-30 | 稳定 C shim 缩小编译产物的 ABI 依赖面，受限加载改默认 checkpoint 信任边界；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 · 执行计划装载](../../../../books/part-05-inference-system/49-tensorrt-llm.md#冷启动的执行计划要包含加载和解包)；加载信任已有 `TRAIN-CHECKPOINT` |
| [Transformers 4.48.2 HybridCache 修复](https://github.com/huggingface/transformers/releases/tag/v4.48.2) | 2025-01-31 | 明确 K/V 窗口与 mask 的不同坐标，并暴露跨 wrapper 不匹配；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [SGLang 0.4.2](https://github.com/sgl-project/sglang/compare/v0.4.1.post7...v0.4.2.patch) | 2025-01-27 | 将采样一致性限制在共享同一请求的 attention TP 子组，避免误用全 TP 域；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-SGLANG` [Ch51 · 生效配置与同步域](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数)；post1 不作新家族 |
| [FlashInfer 0.2.0.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2) | 2025-02-01 | 真实任务构造计入空行占位，split 预算搜索必须用相同计数语义；2 + 1 + 2 = 5 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 · 空 KV 计数反例](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [KServe 0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0) | 2025-01-28 | 以节点 agent 持续核本地权重存在性，将集群缓存意图与节点实际状态分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61 Readiness](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活) |
| [llama.cpp 低比特 R1 测量纠错](https://github.com/ggml-org/llama.cpp/issues/11474#issuecomment-2620680641) | 2025-01-29 | 作者原始回贴区分误报的 prompt eval 与 decode，不能用加载能力推算生成服务成本；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md) |

## 4. 证据与知识整合

### [vLLM V1 Alpha](https://vllm.ai/blog/2025-01-27-v1-alpha-release)

V0 将 worker0 与 scheduler 放一起，原是减少整批输入的 IPC；当多功能要组合，API 输入准备和执行控制的相互阻塞成为新约束。Alpha 原文 §1/2/4/5 与 [v0.7.0 Highlights](https://github.com/vllm-project/vllm/releases/tag/v0.7.0#highlights)显示：EngineCore 从 API 路径独立，每轮分配请求 token 数，worker 局部缓存 request state，Persistent Batch 增量更新输入。这个表示可容纳多种工作，不等于 Alpha 已实现全部能力；原文限制了 NVIDIA Ampere+，且欠缺推测解码、LoRA、PP 和 logprobs 等路径。ShareGPT 的 Llama-3.1-8B/Llama-3.3-70B 和 VisionArena 的 Qwen2-VL 是作者整引擎对照，V0 未开 multi-step，不据此分配每项优化的单独收益。Ch50 已有 V0 合理性、V1 状态归属、丢失/乱序 diff 与取消恢复边界，不需重复写入。

### [PyTorch 2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0)

[官方 Beta 说明](https://pytorch.org/blog/pytorch2-6/#beta-aotinductor-abi-compatible-mode-code-generation)与[精确 v2.6.0 C shim](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/csrc/inductor/aoti_torch/c/shim.h)显示，生成的模型库仅调用声明的 C 边界，使用不透明句柄和错误码，扩展接口时保留原符号签名。这个承诺缩小 LibTorch ABI 变化的影响，不承诺跨 CUDA、架构、libstdc++ 或 custom op 的任意兼容；PT2 archive 也不是运行兼容证书。另一条变化见[序列化语义](https://docs.pytorch.org/docs/2.6/notes/serialization.html#torch-load-with-weights-only-true)：不显式传 `pickle_module` 时默认使用受限加载，旧自定义对象 checkpoint 可能失败。Ch35 的“安全与 Provenance”已有加载信任边界，不能因默认改变而认证不可信文件。Ch49 的冷启动/装载论证补了 ABI 的边界，未把 PyTorch 的实现归给 TensorRT-LLM。

### [Transformers 4.48.2 HybridCache 修复](https://github.com/huggingface/transformers/releases/tag/v4.48.2)

[PR #35681](https://github.com/huggingface/transformers/pull/35681.diff)与[精确 Gemma2 tag](https://github.com/huggingface/transformers/blob/v4.48.2/src/transformers/models/gemma2/modeling_gemma2.py#L289-L312)表明：使用 FlashAttention 2 的 2D mask 是已处理 token 的坐标，取对应尾段；其他路径的 4D mask 背靠静态 cache capacity，要按缓存位置与有效窗算偏移，不能统一随意取末尾。传递的 `last_cache_position` 使切片避免直接依赖 tracing 中的数据读出，却需要外层兼容。窗后 [PaliGemma2 #36029](https://github.com/huggingface/transformers/issues/36029)在精确 v4.48.2 暴露 wrapper 未接收该参数的失败， [#36044](https://github.com/huggingface/transformers/pull/36044)窗后修复，不追记为本周行为。Ch45 已说明固定容量里的无效位置不得参与 attention 归一化，mask 按当前有效 prefix 和原位置推进；本次是明确的版本级反例和覆盖边界。

### [SGLang 0.4.2](https://github.com/sgl-project/sglang/compare/v0.4.1.post7...v0.4.2.patch)

[精确 #3062 diff](https://github.com/sgl-project/sglang/pull/3062.diff)只改 sampler 的同步组：普通路径用模型 TP 的 device group，启用 DP attention 则用 attention TP 的 device group；reduce 操作并没有被改写。这个 correctness delta 是同步域必须与 token 副本身份对齐，不是 DP attention 首发或独立加速证据。01-31 [post1](https://github.com/sgl-project/sglang/compare/v0.4.2...v0.4.2.post1.patch)把 protected cache 计入 sanity check，相关 gate 默认为关；不用来声称已经实现完整的分层传输、命中策略或端到端收益。Ch51 已有 cache identity/驻留和引用的分责；sync group 随拓扑保持同一请求身份的差额提交独立 Books 判断。

### [FlashInfer 0.2.0.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2)

01-09 主干 [#728](https://github.com/flashinfer-ai/flashinfer/pull/728.diff)在本次 post2 发行：[精确 tag](https://github.com/flashinfer-ai/flashinfer/blob/v0.2.0.post2/include/flashinfer/attention/scheduler.cuh#L96-L108)在 prefill split 的二分试算把计数长度下限设为 1，与实际任务分割方式相符。否则，零 KV 行可以占一个物理任务位，却对试算的 split batch 不贡献，预算与执行不能对账。下限只用于计数，不新增 KV、读越界权限或有效注意力。没有证据授予 decode kernel、所有输入或端到端吞吐收益。Ch56 已介绍异质行分组和归并；本例补的是空行在规划和任务生成中仍要维护同一计数规则。

### [KServe 0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0)

RC 包含 [#3978](https://github.com/kserve/kserve/pull/3978)的节点对象、[#4089](https://github.com/kserve/kserve/pull/4089)的 cache controller 与 node agent，以及发行列表的缺件重拉 #4095。已成功的下载 Job 无法持续描述节点上是否还实际存在字节；本地观察和重建职责因而从集群的配置意图分离。这是发布全部组件的预发行事件，而非相关 PR 代码首次公开；没有崩溃恢复时延、实际内容完整性验证或 SLO 测量。Ch61 的 Readiness 与 desired/applied/observed 已拥有独立缓存状态、真实可读性和按组件负责恢复的论点，不为发布例重复加入机制。

### [llama.cpp 低比特 R1 测量纠错](https://github.com/ggml-org/llama.cpp/issues/11474#issuecomment-2620680641)

原站回贴 `createdAt=2025-01-29T04:08:24Z`，最后编辑 `2025-01-29T04:51:20Z`，都在北京时间 01-29。作者纠正低比特 R1 在双 H100 的读数：原对外宣传拿到了处理输入的行，而不是生成的行；同日志两行的分母分别为 220 个输入 token 和 2,538 次生成评估。作者单次记录没有控制质量、batch、并发和 SLO；不引用其数字作模型部署比较，也不把这条更正视为新增量化机制。Ch44 已分开端侧 backend、形状与 decode 测量；本周保留实测纠错，不增加一般命题。

### 跨材料：优化离开原路径后，谁负责正确性

1. **请求进度和设备执行必须分别确认。** vLLM 把全局 token 预算交给 core，worker 用本地增量执行；配合 SGLang 的组修复、Transformers mask 与 FlashInfer 的空行计数，可以看到同一失败模式的不同切面：身份、可见性和资源预算必须由真正产生对应状态的一层维护。抽象能去重复工作，但不能替代具体版本的边界测试。
2. **分层不能只数节省的阶段。** 已审 [Streaming DiLoCo](../../02/01/README.md#4-证据与知识整合)把 WAN 峰值、通信位数和阻塞分开，Ch36 已整合；[Tülu 3 405B](../../01/31/README.md#4-证据与知识整合)将 rollout、权重广播和训练时间分账，是单次 RLVR 工程结果，不证明算力或并行配置通用最优。两者说明怎样结账，既不互证同一性能结论，也不重列为 Weekly 候选。
3. **能执行、能读、可信是不同验收。** PyTorch 的 C shim 限制产物与运行库的链接界面，KServe agent 观察所在节点的存储状态，已审 [TOPLOC](../../01/29/README.md#4-证据与知识整合)只提供特定防御实验下配置一致性的证据；任何一个检查都不能代替另两个，更不能给安全保证。

## 5. 缺口与下一步

以下是**本窗终态保留项**：不用于正面证据、Books 或无遗漏断言，收到所列原件后只定点重开相关范围。

- **外部保留：** StagFormer 缺同核心匿名版公开 forum/首版时间或同核心作者公告，哪怕 01-28 arXiv 已确证也不把它标成首公开。o3-mini 原卡缺能把同一初版限定在 01-31 或 02-01 单一北京时间日期的发布原件；API、Beta 外评和 Feb 10 修订不得代替。只有取得对应原件才重开 [各自日报停点](_sources/DISCOVERY.md#按需入口与具名缺口)。
- **外部保留：** TensorRT-LLM 0.17.0 需匹配该版本的可用 wheel/容器 digest 与带时区公开记录，或同期精确变更原文。不能从 PyPI 小包的上传时间、容器月份标签或 02-07 的说明倒推本周已交付 Blackwell/NVFP4 路径。
- **外部保留：** §2 具名的 Daily 机构目录、Reflection AI、Recursive 未恢复到所需历史切片。可接受目标日/周的机构官方归档、域内分页或带日期具名一手发布；只重开有关来源段，不重跑七份 Daily。上述保留项不用于正面证据、Books、性能/安全保证或无遗漏断言，暂停来源不在恢复请求之列。

窗外，不阻塞 W05：旧稿中的 OpenAI deep research、s1、Reward-Guided Speculative Decoding、ChunkKV 等未按旧发现日搬入本窗。[窗口隔离记录](_sources/DISCOVERY.md#按需入口与具名缺口)给出已有归属或外部日期保留。

## 6. 复核

复核者：本批主执行者（独立于 W05 作者 Mencius、Ch49/51 写入者 Erdos、Ch56 写入者 Carver）。

结论：通过

核七份 Daily、实际周窗、规定来源及触发范围、原公开字段与各限制。逐一复核 7 个家族：V1 Alpha 的 worker 增量与未启用能力、PyTorch Beta 的同版 header 和加载信任、Gemma2 固定 tag 与外层 wrapper 反侧、SGLang #3062 的组条件及 post1 的 protected count、FlashInfer 的试算/任务构造/真实读长三处、KServe 具名 RC 及 node agent、llama.cpp 作者回贴的两个测量分母。只采版本可支持的因果与设计边界，没有用作者数字替生产性能。代表排除分层抽核 Mistral 模型声明、TensorRT-LLM stub 与实物区别、窗外 OpenAI deep research，以及 01-31/02-01 o3-mini 原卡与 API 的时间身份；未逐项重读全部无关标题。

Books 独立写前与写后通过：逐处读实际 Ch49 的 AOT 二进制装载、Ch51 的 DP-attention 同步组、Ch56 的空 KV 计数（只影响工作表），对回固定源码和邻段。保留原硬件/操作者条件及回退，没有读取不存在的 KV 或更改共享文件的无关段落。

机器校验：`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W05/README.md`；仅验证 V3 结构与可判定一致性。
