# Weekly Research — 2026-W34

**规范：** V3
**窗口：** 2026-08-16 ～ 2026-08-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:02:12+08:00

08-23 为汇总日。[旧档](./_sources/RESEARCH.md#冻结旧档)的窗口是 08-17～23；旧候选身份、日期、旧评分和有效原证原样冻结，不用旧 Gate 验收本周。七份已验 Daily 的自然日补窗覆盖现行周窗；历史滚动窗的日期口径仍分别保存。

## 1. 结论

**同一个中间结果要按实际消费者验收。** Transformers 的草稿器不能用处理前的分布解释处理后抽到的 token；Megatron 即使能重建正确的低精度目标，也可能在读盘前为整份量化参数预分配暂存而 OOM。前者须对齐概率律，后者须把高精度暂存的生命周期与目的 tensor、量化器状态绑定。二者都不是“数值正确便可无代价采用”。

周级增量入选并审完 4 家族，3 项因正确性或兼容性局部深入，1 项标准审阅。[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#低精度参数恢复要区分数值编码与更新状态) 已补入低精度加载的暂存生命周期与整张量缩放的回退条件，已通过实际写后核对。旧档的 22 行不是本轮候选数：旧 SGLang 定点核版本边界、不重评分；Dynamo 1.4.1 的旧 08-22 行冻结，实际发行是北京时间 08-23。其余日级结果直接复用，不把七份的表行相加说成周新增，也不把上游测试说成自己的实测或生产保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily §2/§5/§6](./_sources/RESEARCH.md#七个日窗) 的 Research、News、具名 API 变更 | 已检查 | 保留 08-20 ZDR 与 08-21 请求区域的不同合同，不把可选项当默认 |
| SRC-ANTHROPIC | 同七份 Research 可见切片及 08-19 平台具名变更 | 受阻 | 08-19、08-22 等历史逐日研究目录缺段 |
| SRC-GOOGLE-AI | 同七份 DeepMind／Google Research RSS、Publications 与具名材料 | 受阻 | Publications 的月份索引及新闻夹界不代 08-18/19/21/22 逐日论文表 |
| SRC-META-AI | 同七份 FAIR、Blog 和具名 Muse Spark／MoE-ViE 工作 | 受阻 | 部分逐日 Research/FAIR Publication 历史片缺失 |
| SRC-QWEN | 同七份 Qwen Blog 与 Qwen Code 具名版本，08-16/17/18/21/22 原处置复用 | 已检查 | 不将 nightly 版本号当日期依据 |
| SRC-DEEPSEEK | 同七份官方 Research、项目与 08-21 V4-Flash-Vision-Exp 公告 | 已检查 | 08-31 后续开源制品不是本窗同次发布 |
| SRC-MOONSHOT | 同七份平台 Blog 和具名 Kimi Code 变更 | 受阻 | 08-17 平台 Blog 部分历史目录不完整 |
| SRC-TENCENT-HUNYUAN | 七日报旧结果仅复用；全源停止 | 受阻 | 未取新证；不访问、重试、绕行、委派或回读被禁止原件 |
| SRC-ZAI | 同七份 Research、发布日志与日级原证 | 已检查 | 只限项目主线及各日实际来源切片 |
| SRC-BYTEDANCE-SEED | 同七份 Research/Publications、已获单件 | 受阻 | 独立 Blog 历史片、CoE 的同题首正文/可证修订日期 |
| SRC-BAIDU-ERNIE | 同七份文心技博、发行与已验具名线索 | 已检查 | 只限各日报实际切片 |
| SRC-XIAOMI-MIMO | 同七份技术博客与公开具名材料 | 受阻 | 08-16/19/21 部分 Blog 或无日期历史截面 |
| SRC-MINIMAX | 同七份中英主页与 Agent Tech Blog 日级结果 | 受阻 | 迁移前 Agent Blog 目标段不由新 Code 目录推定 |
| SRC-ARXIV | 复用同七份各主题检索、12 类有界补检、精确版本与日期记录；本周以基 ID、事件归并 | 受阻 | 08-17～21 的具名跨日日期包络与部分历史公告仍隔离，非零命中 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-24 → 08-20 Agentic Search → 08-11；读 08-20 正文的流程及三组对照 | 已检查 | 评测限定，不代真实流量与权限验收 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 专题可见条；[Latest，offset=9](https://allenai.org/research?o=9) 09-01 → 08-07 → 07-28；[News，offset=9](https://allenai.org/news?o=9) 08 月合作与 07 月 | 受阻 | 日期化 Blog 夹界与科研合作新闻不代完整历史 Papers 目录 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22 → 03-03；[Blog](https://bfl.ai/blog) 08-20 Upscale → 08-04 Video，核 Upscale 核心与两模式 | 已检查 | 未披露足以归因的技术/评估合同，不入选 |
| SRC-PHYSICAL-INTELLIGENCE | 继承先前全源停止 | 受阻 | 不访问、重试、替代、委派或回读被禁止原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-01 Atlas → 07-28 R2S2R；相邻公开日期夹界 | 已检查 | 不从站点未披露内容反推世界模型架构 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 合作 → 2025-07-03，未见当窗研究条目 | 已检查 | 不以合作或公司声明当机制 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 10-05 Beam → 2025-08-09；Newsroom 保持停止 | 受阻 | Blog 并不覆盖 Newsroom，不访问禁停入口或旧缓存 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见 03-10 launch | 已检查 | 可见官方目录无当窗新增技术稿，不推未公开工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 11-13 → 07-31；[News](https://thinkingmachines.ai/news/) 08-24 → 07-30 | 已检查 | 邻窗产品或公告不倒灌 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-25 → 08-15 → 08-13 | 已检查 | 以此次公开 Blog 的相关技术切片为界，不扩到组织普通提交 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-24 → 08-21 Translate → 08-13/10；核本窗公告与早 API | 已检查 | 已上线模型换入口、文化翻译案例不足以认作新训练方法 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 09-09 → 06-11，按公开官网列表 | 已检查 | 不触达既有停止的精确 API |
| SRC-MIND-LAB | [Publications / Updates](https://macaron.im/mindlab) 08-31 → 08-10，已读日期化公开内容邻段 | 已检查 | 没有本窗具名候选触发 HF 非公开/已停入口 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention p1](https://github.com/SandAI-org/MagiAttention/releases)；后者 09-15 → 05-21，前者无 GitHub Release | 已检查 | 不将普通提交、tag 创建日当实际发行 |
| SRC-EVERMIND | [EverCore/博客](https://evermind.ai/) 08-24 → 08-20/19/17 → 08-14，核三篇；[EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 09-07 → 08-07 | 已检查 | 可见指南和发行邻段，不触达已停 recursive tree |
| SRC-METR | [Research](https://metr.org/) 08-26 前后及 [Updates](https://metr.org/blog/)、[Notes](https://metr.org/notes/) 08-26 → 08-14 | 已检查 | 下一份技术发布不回填本窗，不复现安全材料 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 2.14.0 → 2.13.0；旧具名 [Spyre](https://pytorch.org/blog/harnessing-ai-for-day-one-model-enablement/) 08-20 | 已检查 | release 未见本窗交付；官方 Blog 是快照，不重计旧分 |
| SRC-MEGATRON-LM | [官方 Release 首 30 项](./_sources/RESEARCH.md#发行日期与停止点)，Core 0.19.0 北京 08-20；定点 #4451、标签实现和已知问题 | 已检查 | 不碰 #4556 停止 API；标签支持不代表全配置或全部功能 SLO |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases)，0.19.6 BJT 08-28 → 0.19.5 BJT 08-11 | 已检查 | 无窗内改变训练状态/并行的 release；不扫普通修复 PR |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases)，0.9.1 09-20 → 0.9.0 08-14 | 已检查 | 不把下游项目发布当作 verl 事件 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases)，0.28.0 08-26 → 0.27.1 08-11 | 已检查 | 不把候选或 tag 构建当发行，其他普通 PR 不扩扫 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases)，0.5.19 → 0.5.18 08-22 → 0.5.17 08-08；复核 #32017 与同版本 NVFP4→MXFP4 兼容性 | 已检查 | 冻结旧评分；限实际 release 特性与对照，不推所有 load/编排组合 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases)，3.8.0 BJT 08-29 → 3.7.1 06-18 | 已检查 | 与 Triton 推理服务器、编译依赖分别记 |
| SRC-FLASHINFER | [Release 日期快照](./_sources/RESEARCH.md#发行日期与停止点)，0.6.18 08-29 → 四个本窗 automated dev nightly → 0.6.17 08-11 | 已检查 | 四条 body 为自动构建，无具名机制/纠错证明；SGLang pin 不是 FlashInfer 新版 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases)，Core 2.32.3-1 09-18 → 2.31.2-1 08-11，nccl4py 0.5.0 09-02 → 0.4.1 08-12；保 Megatron release 的传输已知风险 | 已检查 | 核心/绑定/第三方插件分开；不碰停止的树 API |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases?page=2)，5.16.0/1 08-26 → 5.15.1 08-19 → 5.15.0 08-10；跟具名正确性补丁 | 已检查 | 不触及已停 #42894 或 #47174；后继修复不提前写入 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases)，0.21.0-rc0 BJT 09-11 → 0.20.0 08-06 | 已检查 | 旧 Lazy Pod 论文不构成 release 事件 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases)，2.58.0 对应 BJT 08-23 → 2.57.0 08-11 | 已检查 | 2.58.0 窗外，复用 W35 判断，不按版本号推日期 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)，顶端 GA 07-29 BJT，之前 05-29 RC | 已检查 | SDK、新闻、部署集成不是规范发行；不碰已停 API |
| SRC-OPENREVIEW | 只指向 [08-19 Daily 的具名 Seed CoE R](../../08/19/README.md#5-缺口与下一步) | 受阻 | 已停同题 Notes／PDF 恢复不重试、不换路；非会议整站审查 |
| SRC-LLAMA-CPP | [08-21 Daily](../../08/21/README.md#4-证据与知识整合) 的 b10524 OpenCL MoE 复现性修复及 b10505 | 已检查 | 复用已验具体发行与范围，不按每日发现重定日期 |
| SRC-TENSORRT-LLM | [Releases](https://github.com/NVIDIA/TensorRT-LLM/releases) 仅核 Dynamo 关联的 RC25 08-31 → RC24 08-12 邻段 | 已检查 | 依赖引用不是本窗 NVIDIA release；不触碰 #13815 停止 API |
| 表外：[IJCAI-ECAI 2026](https://ijcai.org/proceedings/2026/) | 08-15～21 会期与 08-16 SAFER 日级触发；主会正式目录主题补检见[记录](./_sources/RESEARCH.md#会议触发与外部缺口) | 受阻 | 会期不证正文日；三份具名项目相关项缺首公开日，未作已去重或零 |
| 表外：[oMLX](https://github.com/jundot/omlx/releases/tag/v0.6.0) | 08-16 rc1/GA 同家族，定点读 #2550/#2620；分开 08-18 #2775 的已验问题 | 已检查 | 既有合入、RC、GA 和后续问题分别记；不做项目全 PR 扫描 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v1.4.1) | 原 W34 spillback 定点：原 PR #12540、分支 #13432、实际 1.4.1 release 时间与到期周 | 已检查 | 正式发行 BJT 08-23；旧 UTC 日期/评分不改，不把重发当机制首见 |

其他按需源未见本窗具名触发。查阅限主题，不把列表所有项目变成审阅队列。[发行日期原字段与代表性排除](./_sources/RESEARCH.md)保留实际入口和停止点。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [oMLX v0.6.0rc1 / v0.6.0](https://github.com/jundot/omlx/releases/tag/v0.6.0) | 2026-08-16 | 将可拼接的每块 KV 与必须按边界恢复的状态分开保存，多 rank 只复用各自完整链的共同边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) 已区分各自的 KV/状态身份与可恢复边界；具名 SSD 实现不证明多机通用 |
| [Transformers v5.15.1](https://github.com/huggingface/transformers/releases/tag/v5.15.1) | 2026-08-19 | 实际抽样按 processor 后的概率律，verifier 不能收到原始 logits；另补 DFlash 跨设备兼容；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的条件分布和逻辑 prefix 边界 |
| [Megatron Core v0.19.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.19.0) | 2026-08-20 | 从全模型高精度暂存改为按读项 resolve/commit，同时保护延时缩放状态；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-CHECKPOINT，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#低精度参数恢复要区分数值编码与更新状态) 的低精度参数恢复段；实际写后复核通过 |
| [Mistral Agentic Search](https://mistral.ai/news/agentic-search/) | 2026-08-20 | 以搜索循环为对照，定点打开和导航原文时，长/密文档的附加工具可以替代重复广搜，而非只叠加成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — [Ch76](../../../../books/part-07-agent/76-rag.md) 已区分检索键、原始证据与有预算的证据选择；此为两组特定文档评测的实现例证 |

旧候选与评分见[冻结旧档](./_sources/RESEARCH.md#冻结旧档)，不重复入表或把失效证据当当前结论。

## 4. 证据与知识整合

### [oMLX v0.6.0rc1 / v0.6.0](https://github.com/jundot/omlx/releases/tag/v0.6.0)

[RC1](https://github.com/jundot/omlx/releases/tag/v0.6.0rc1) 与 GA 同在 08-16 BJT，均含 #2550/#2620，合并为一个发行家族，不把 PR 合入或 RC/GA 差异重作机制首公开。[#2550](https://github.com/jundot/omlx/pull/2550) 的 *Problem / Restore / Review fixes / Testing* 显示：旧 mixed CacheList 的不可切分成员使每一边界都重存累计 KV，改为各块只存其 KV 增量＋保存该端点的小型非切片状态；恢复时拼接连续的 KV 段，并取末端状态。断洞时截断/重算，加长度核对和 layout 身份以拒绝新旧混链，不能把 token hash 命中当可恢复。作者有单条 10,009-token、Inkling-small-6bit、temperature 0 的 fresh/SSD restore 等价对照；不同长度的旧/新 SSD 占用不是等负载的固定倍数。

[#2620](https://github.com/jundot/omlx/pull/2620) 为每 rank 保本地进程期快照，只有所有 rank 都具备一整条链的共同边界才恢复；恢复只能支持一段合法余量，不能把过窗或不完整状态冒充当前请求。作者只在单台 Mac 对实权重路径做对照，不能拿 release 里的其他双机 demo 当 SSD 验证，未给所有模型、缓存族、双机或重启后真持久性的证据。这个校验和 Ch45 的 per-token KV / exact recurrent checkpoint 各自身份以及不合回退具体对应；不新增书稿，不混作 08-18 #2775 的不同问题。

### [Transformers v5.15.1](https://github.com/huggingface/transformers/releases/tag/v5.15.1)

在 [#48007](https://github.com/huggingface/transformers/pull/48007) 及其 [修改](https://github.com/huggingface/transformers/pull/48007/files)，processor 改过 logits 后才取样，返回给主模型做接受/剩余分布计算的也应是这份 logits；原始输出即使形状相同也不是实际提议的 `q`。独立的 [#47877](https://github.com/huggingface/transformers/pull/47877) 把生成 token、处理器输入与拼接目标的设备对齐，限定 `device_map="auto"` 分片 DFlash 路径；[#48015](https://github.com/huggingface/transformers/pull/48015) 处理 MTP config 缺少 `mlp_layer_types` 的兼容分支。合入与 08-19 发行分开，5.16.0 的后续修补不归本版。精确代码与定向回归不证明任意 processor、拒绝状态推进、全部多 GPU 拓扑或部署吞吐。Ch48 的同一逻辑前缀下概率律及状态边界已足够解释，不重写理论。

### [Megatron Core v0.19.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.19.0)

发行 *Performance and Memory* 列 [#4451](https://github.com/NVIDIA/Megatron-LM/pull/4451)，该原件 *Problem/Solution/Tests* 与 [tag 源码](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/core/dist_checkpointing/strategies/torch.py) 的 `MCoreLoadPlanner.resolve_tensor/commit_tensor` 对上：旧流程在读前为量化目标批量预分配；流式分支按 `ReadItem` 为 TE 识别的 CUDA 量化目的生成同 device、高精度 dtype 暂存，读取后 copy-quantize 回原目标，对存在的 `amax` 做快照和恢复。单个 BF16 读项依次完成才有约 `2 × max(numel)` 的理想暂存增量，而非读前的 `2 × sum(numel)`；并行时看同时活跃项，不是模型总峰值。用原生 view 去单轴避免进入全量反量化后备路径。旧 PR 描述说默认关，但本版 planner/strategy 默认开启，且 [参数验证](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/megatron/training/arguments.py#L1089-L1098) 对 tensorwise FP8 强制回退，因逐片量化不能保持共同的整张量尺度。[精确 tag 测试](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.19.0/tests/unit_tests/dist_checkpointing/test_stream_ckpt_dequant.py) 对 FP8/MXFP8/NVFP4 round-trip 用各自数值容差，MXFP8/NVFP4 还需 Blackwell+ 及相应 TE 类型；另验普通 BF16、默认和 amax。它们不是任意布局、逐 bit 编码、全状态续训等价或性能数据。

另列负面边界：该 release 警告部分模型的 TE fused CE 收敛问题，[TE #3193](https://github.com/NVIDIA/TransformerEngine/pull/3193) 的作者说明是借用输入 buffer 存梯度中间值损失精度；公告指向原生路径或已修的 TE 2.18。另一个高 EP grouped all-to-all 已知问题限定在 release 所述 SPCX 传输栈，不能归因到 MoE/router 本身或推广所有 NCCL；不从告警推导复现或利用。两条兼容提醒只限定该版适用边界。Ch35 现有论点区分恢复的数值、编码和后续更新，新段补「即使恢复目标已确定，暂存与量化器副状态仍有各自生命周期」；[实际写后核对](./_sources/RESEARCH.md#ch35-写后核对)通过。

### [Mistral Agentic Search](https://mistral.ai/news/agentic-search/)

作者在 *How it works* 与两组 *Benchmark* 中以模型/基准内的 one-shot、search-only loop、full loop + Navigation 分开评估。广搜先给候选，打开原文后才有页/段、表格的定点读口；它减少反复重新搜索的机会。FinanceBench（150 问／368 SEC 文件、经人工标签校准的 LLM judge）中，相较 search-only，导航路径准确率对 Mistral Medium 3.5 / GLM-5.2 分别多 8.7 / 6.7 个百分点、token 少 23.9% / 33.7%；更大的一段准确率差来自 search-only 相对 one-shot。OfficeQA Pro（133 个首轮 numeric 问题／696 期 Treasury bulletins）同样可见导航增量，不能和 FinanceBench 合并判分。每个导航动作没有独立消融；硬件、precision、batch、并发与 SLO `Not Disclosed`；不以厂商 p90 推通用延迟、跨语料或隔离保证，不改变 Books 中由原件/权限/充分性共同放行的约束。

### 已有家族的定点复核（不重评分）

- [SGLang v0.5.18](https://github.com/sgl-project/sglang/releases/tag/v0.5.18) 的 [#32017](https://github.com/sgl-project/sglang/pull/32017) 仅把 staging 与 capture 重叠，真实权重原址提交并保 graph 所见身份。作者 Qwen3-32B BF16/H100，本地 NVMe 冷 checkpoint 页、编译及 graph cache 预热，Triton decode-only capture 至 batch 256；TP1/2 各 3 轮。相同 prefetch 基线 8.6～11.7% 才是新增排序的对照，2.38× 合并了预取，不计给 overlap，NFS 不报速。另一步 [AMD NVFP4→MXFP4 #29328](https://github.com/sgl-project/sglang/pull/29328) 是逐相关张量/专家重新量化，不是无损改元数据或用完整 BF16 副本；ModelOpt/Quark export 的 metadata 入口、量化 routed 与 BF16 shared experts 不可盲目融合。Release headline 的相对基线与 PR 主表标名不一致，不采用其汇总 recovery 比例作为 NVFP4 等价证据。Ch49 已承载 [capture-safe staging/提交](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 和格式 scale/执行合同；新增只保版本兼容实例。
- [PyTorch Spyre adapter](https://pytorch.org/blog/harnessing-ai-for-day-one-model-enablement/) 的官方原证和 08-20 日期仍有效；以运行过程中生成的 adapter rewrite 暴露模型/编译器/设备接口不匹配，实验性桥接只覆盖本次验证过的模型与算子。未用 released runtime、全模型架构或实机对照证明一般开箱即用；原 Ch49 的 lowering 和参考执行验证已经承载此判断。
- [Dynamo #13432](https://github.com/ai-dynamo/dynamo/pull/13432) 是已有机制在发布分支的 cherry-pick；[原 #12540](https://github.com/ai-dynamo/dynamo/pull/12540) 的定向回归是外部 request-path 标记使 Client 的状态脏，下一条健康指标即使与 monitor 缓存相同也要重发布权威集合。没有下一条指标仍无此恢复路径，不宣告新 heartbeat 或普遍生产恢复。Ch52 已覆盖该恢复合同；发行实际 BJT 08-23，仅路由窗外，旧 08-22 记录仍可追溯。

## 5. 缺口与下一步

没有留待处理的窗内可执行工作。以下为本窗终态保留项，不用于正面证据、不进入 Books、不支撑无遗漏或安全／性能断言；出现指定材料时只定点重开。

- 既有 [七日 §5](./_sources/RESEARCH.md#七个日窗) 的原始历史目录、arXiv 具名日期、Seed CoE 和混元访问限制继承。Physical Intelligence 全源、Reflection Newsroom 及其他已停的精确原件只在明确允许且有合法日期化原证时定点重开；不访问/绕行。Ai2 也只在有明确目标日 Papers 目录或具名正文时重开历史目录，不从 Latest 夹界推全站。
- IJCAI 正式论文 [M-LoRA](https://ijcai.org/proceedings/2026/502)、[SplitScaling](https://ijcai.org/proceedings/2026/568)、[Tool Call Dependency Graphs](https://ijcai.org/proceedings/2026/64) 的本页公开字段为年、议程日期只是报告日；缺具名论文首份可读正文的日期化原始发布。只在作品身份匹配的早稿或官方 proceedings 发布时证可得时恢复相应论文；暂不用于候选、Books 或“无遗漏”。
- [冻结旧档与后续定点差异](./_sources/RESEARCH.md#冻结旧档)：不能仅由原周的历史自述恢复当前被剔除的 `2608.20290`，也不以 14 个历史 spillback 名称替代已验日报的当前出处和分母。

窗外：Ray 2.58.0 与 Dynamo 1.4.1 的发行均为 08-23 BJT。Ray 已在 W35；Dynamo 的同机制和发行原件已由 Ch52 承载，不重开 W35、不重评分、不迁移旧记录。

## 6. 复核

复核者：`/root`（未撰写本周研究与初稿）；Ch35 写后由非写入者 `/root/w34_recover` 对照实际正文与精确 tag 回读。

结论：通过

逐项核四个新增家族及 SGLang、Spyre、Dynamo 的既有证据，抽查邻版/预发、场景宣传和具名会议日期排除。门槛复核保留 oMLX 同日 RC／GA 同家族、不同成员的恢复边界和单机回归限制；Mistral 只作标准审阅，不以未披露条件的尾延迟作结论。独立纠正 Megatron 早期 PR 与发布 tag 的默认差别，并明确 tensorwise FP8 回退原因；会议日期不替代论文公开日期。Dynamo 正式发行的 08-23 BJT 和旧候选日期并列，旧 22 行不动。
