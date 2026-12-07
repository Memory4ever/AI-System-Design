# Weekly Research — 2026-W38

**规范：** V3
**窗口：** 2026-09-13 ～ 2026-09-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:30:48+08:00

## 1. 结论

本次历史补跑复用 [09-14](../../09/14/README.md)、[09-15](../../09/15/README.md)、[09-16](../../09/16/README.md)、[09-17](../../09/17/README.md)、[09-18](../../09/18/README.md)、[09-19](../../09/19/README.md)、[09-20](../../09/20/README.md) 七份已验收 V3 日报。它们保留原 09:00 滚动窗口，补充窗逐日覆盖 09-13～19 北京时间自然日。未找到具名 Git 归档中的旧 W38，不补造历史报告/候选日期。全程遵守腾讯混元全源停止，不访问、不重试、不绕行、不委派。

七份日报 §3 有 484 个不同 arXiv 基 ID 与 24 个官方材料记录行；其中 09-20 日报的两条官方记录原公开时间已在周末界之外，保留原日证据、不转成周内候选。以上是原记录分母，不是周级新增家族数。周内新收录五个家族：MagiAttention 把稀疏索引、range IR、后端能力和构件验证边界分开；DeepSpeed 的测试说明双向 tensor layout 不能只凭 collective 成功或默认路由判断；NCCL 给出具体的 CUDA launch 与可消费结果分界；SGLang 把推理模拟与实机验收分别建模，也在发行版明确默认不保留 Responses 应用状态；Prime/Goodfire 的配对比较限定了廉价监测器的用途。Megatron 仅发行版回植，非周内机制首公开。Books 已承载这些判断所需的机制，本次不新增正文；独立复核通过，无普通可执行待办，外部缺口按 §5 隔离。

## 2. 来源覆盖

每日组只复用实际检查、原文和停止点；合规缺口按下表与 §5 保留。仓库日期使用确切发布值，不用相对时间、`pushed_at` 或 tag 提交日期代替。发布页边界、事件归属和排除记录见 [过程记录](./_sources/CHECKPOINT.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日日报的 Research/Blog 及定点正文；misalignment reporting 的 Sep16 UTC 夜间归至 09-17 BJT | 已检查 | 同一机制沿原日报处置，不重计 |
| SRC-ANTHROPIC | 七日日报的 Research、具名正文及目标日切片 | 已检查 | 不把档案入口作未披露事件的保证 |
| SRC-GOOGLE-AI | 七日日报的 DeepMind 与 Google Research/Blog 已检查切片 | 已检查 | 保留检索主题、日期和证据限制 |
| SRC-META-AI | 日报 Research/FAIR、原稿与 09-17 UnStep 精确去重 | 受阻 | 缺 09-13/14/18/19 部分可定日期历史清单 |
| SRC-QWEN | 日报官方模型/项目及 release 定点、项目工件身份 | 已检查 | 不把后续产品可用/普通提交作同机制第二次首发 |
| SRC-DEEPSEEK | 日报官方动态和定点项目/研究记录 | 已检查 | 限各日实际入口 |
| SRC-MOONSHOT | 日报 Kimi Platform / Kimi Code 发布与具名记录 | 已检查 | 不把版本可用性当研究首发 |
| SRC-TENCENT-HUNYUAN | 本轮全源暂停；仅保留现有本地日报 | 受阻 | 无本轮访问、重试、绕行或委派，不授予覆盖 |
| SRC-ZAI | 日报 Research/官方发布注与项目，按模型/科研性质筛选 | 已检查 | 限所列资料 |
| SRC-BYTEDANCE-SEED | 日报 Research/Papers 与具名项目 | 已检查 | 不扩展 AI for Science |
| SRC-BAIDU-ERNIE | 日报有日期 Blog 和仓库；09-18/19 同日仓库切片不补 Blog 档案 | 受阻 | 产品重定向不能替代技术清单 |
| SRC-XIAOMI-MIMO | 日报模型/技术页与 MiMo-Code 定点主干证据 | 受阻 | 09-13/14/17/18 的自然日历史片段不完整 |
| SRC-MINIMAX | 日报 Research/Blog 与 Agent Tech Blog、具名 harness | 已检查 | 只复用已验证项目身份和实施边界 |
| SRC-ARXIV | 日报公告批次和主题切片、484 个 §3 基 ID、具名早发/修订去重 | 已检查 | 正文、首公开和现存个案保留见 §5，分母不代表全 arXiv |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-28→09-16 Mozilla→09-10，读[联发技术段](https://mistral.ai/news/mistral-x-mozilla/) | 已检查 | 官方称默认不保存对话、合作方零保留，未披露新隔离或训练机制及可验协议 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 首 10 项仅年；[Latest 第二页](https://allenai.org/research?o=9) 10-01→09-01 可定日条目 | 受阻 | Latest 不代全部 Papers 目录的日级记录 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四篇，最近 09-22，随后为更早记录 | 已检查 | 无该目录窗内技术条目 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 具日期研究/发布 10-13→04-16 | 已检查 | 无该目录窗内新研究 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-28→09-01 夹窗 | 已检查 | 不把后续发布提前 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 首项 07-26 到末 | 已检查 | 无该目录窗内公开技术文章 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 10-05→2025-08-09，[Newsroom](https://reflection.ai/newsroom) 10-05→07-14 夹窗 | 已检查 | 无该目录窗内公开技术文章 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 只有 03-10 launch | 已检查 | 无该目录窗内公开技术文章 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 11-13→07-31，核有日期列表 | 已检查 | 无该目录窗内技术文章 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 09-23→09-17 Goodfire→09-03；定点作者原件 | 已检查 | 只检查同一研究/算力报道家族，不展开安全攻击细节 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 读 09-14～18 原件，包括 [PC-ALM](https://sakana.ai/pc-alm/) 与 [Chat](https://sakana.ai/chat-fugumax/) | 已检查 | PC-ALM v1 更早，Chat 公开用户功能而非记忆存储合同；其他是产品/合作/团队消息 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 10-21 后下一项自研技术条目 06-11，中间 09-09 为媒体链接 | 已检查 | 无该目录窗内作者技术文章 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 10-16→08-15；[Updates](https://www.mindlab.im/updates) 09-22→09-02 | 已检查 | 无该目录窗内公开技术更新 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)；MAGI-1 / MagiCompiler / MagiAttention 共 0/2/15 个首屏发布，核 1.1.2–1.1.6 五个精确 tag | 已检查 | 五版同一发布家族；不把空目录或普通提交作研究结果 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 窗内指南及 09-04 具名研究；[EverOS](https://github.com/EverMind-AI/EverOS/releases) 首 26 条，09-08→09-24 夹窗 | 已检查 | 有 09-14～18 具名指南，未披露新可验比较机制；不以指南替代未索引研究 |
| SRC-METR | [Research](https://metr.org/) 标日期文章段 11-20→08-26 | 已检查 | 限目录具日期条目，专题方法/旧页面更新不据此定首发 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) 首 30，v2.14.0 09-02 UTC 为窗前边界 | 已检查 | 无窗内发行家族 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) 首 30；核 [Core 0.19.2](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.19.2) 及 FP4 原 PR/回植 | 已检查 | 只认本窗稳定版交付，原 #6135 和回植均更早，未给第二次机制评分 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) 首 30，核 [v0.19.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.7) 与确切修复 | 已检查 | 重点保布局正确性，其他局部适配不各计一案 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) 首 16，v0.9.0 08-14、v0.9.1 09-20 | 已检查 | 稳定版不提前入周 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases) 首 30，v0.29.0 09-09 | 已检查 | 无窗内发行家族 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) 首 30，核 [v0.5.20](https://github.com/sgl-project/sglang/releases/tag/v0.5.20) 及两个核心 PR | 已检查 | 只作该 release 收录/升级边界，非全部开发提交扫描 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 首 8，v3.8.0 08-28 为窗前 | 已检查 | 无窗内发行版 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases) 首 30，核 [0.7.0rc3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.0rc3) 与 [PR #5216](https://github.com/flashinfer-ai/flashinfer/pull/5216) | 已检查 | 只移走测试清单中分支未交付的条目，不改 ship 的代码/运行路径 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 首 18，核 [v2.32.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.3-1) 与同版文档 | 已检查 | 不把 main 或 nccl4py 后续能力倒灌 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) 首 30，v5.17.0 09-09 | 已检查 | 无窗内发行家族 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 首 30，v0.21.0-rc0 09-10、stable 09-25 跨窗 | 已检查 | 无窗内发行家族 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) 首 30，Ray 2.58.0 08-23 | 已检查 | 无窗内发行家族 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 首 9，最新 2026-07-28 | 已检查 | 无窗内标准发布 |
| SRC-OPENREVIEW | 复用 Daily 09-18 的 CAWM 与 Tri-Metric 两个定点查重，不扫会议 | 受阻 | 受访问限制/更早正文公开性不足，见 §5 |

## 3. 候选与判断

下表为新周级发行或研究家族；旧日级判断不成批搬入，也不回填已知旧日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MagiAttention v1.1.2–1.1.6](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.6) | 2026-09-15T17:47:22+08:00 | logical 索引与物理行分离、范围 IR 下沉须绑定实际后端能力；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)；版本兼容细节仅报告 |
| [DeepSpeed v0.19.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.7) | 2026-09-17 | 同一 all-to-all 两个方向、layout 和路由须独立覆盖，避免错位通过；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)；此版验证夹具保留报告 |
| [Goodfire activation monitors / Prime 个案](https://www.goodfire.com/research/reward-hacking-activation-monitors) | 2026-09-17 | 在匹配误报率下内外信号的漏报可不同；廉价筛查可分级但不能替最终判定；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖 `PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，仅报告有反侧的实证 |
| [NCCL v2.32.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.3-1) | 2026-09-18 | 可观测 kernel launch 的事件不是 collective 可消费的完成；另有设备进度诊断；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#数据可用存储可回收与同步会话可复用不是同一种完成) |
| [SGLang v0.5.20](https://github.com/sgl-project/sglang/releases/tag/v0.5.20) | 2026-09-19 | 原调度语义可和预测 forward 分验；共用 API 不授予 PD 运行时可重建应用状态；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md)、`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)；发行开关不入 Books |

## 4. 证据与知识整合

### [MagiAttention v1.1.2–1.1.6](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.6)

[v1.1.2](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.2) 的 `BlockMeta` 为原 FFA 的前后向统一一份 block 描述，RangeMerge 和 sparse backward 要正确处理空块。`index_attn_indices` 从物理 KV 行改成逻辑 token 位置，不迁移直接构造旧索引的调用者可能读错；逻辑索引可跨所支持的 GQA 布局复用，不等任意物理布局都零转换。[v1.1.4](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.4) 对原 FFA 区分 BlockSparse/IndexSparse，补 2D TMA 与 index 路径的散射/归约及保留的 atomic fallback；[v1.1.5](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.5) 是独立 FFA_FA4 的 192/128 与 256/256 两条 K/V packing 合同，不等 native CuTe DSL 已覆盖这些名字相似的路径。

[v1.1.3](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.3) 的 native 原型还在 host 把关系表示降为累积长度；v1.1.6 才让 SM100 的 runtime-mask kernel 直接消费校验后的 Q/K ranges，在 forward 与 backward 处理重叠 Q、合并与 coverage。BF16/FP16 精确适用；发布明确仍缺 deterministic、attention sinks、max-logits 及要求 `sm_margin` 的 Q/O overlap。内部 CI 的内容寻址 wheel 与验证 marker 分别保证构件完整性与指定测试身份；B300 初期可选地用 H100 构建出的同一 wheel 测另一 backend profile，不能视为通用硬件支持或公共发布 wheel。Ch49 已说明 attention 语义、layout/物化、kernel 能力和部署验收分离；候选保留发布纠错合同，不用未同配置复测的性能说法。

### [DeepSpeed v0.19.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.7)

版本 [PR #8317](https://github.com/deepspeedai/DeepSpeed/pull/8317) 改回 seq-first Ulysses head→sequence 的 reshape，这是输出投影和 q/k/v 反向实际共用的方向；不是修改 all-to-all 算法。原有 batch-first 测试不走这分支，另一个 seq-first 测试从不整除的 heads 先设置状态，后续都被路由到 uneven-heads，掩盖了缺口。作者用纯 CPU 的 rank/chunk emulation 验已知 tensor 的双向 `(sequence, head)` 分片：原先 2 失败/6 通过，修后 8 通过；全文件另有 43 GPU 测试跳过，不授 NCCL 或真实训练通过。Ch36 已保 layout、可见性及双端完成合同，本项用一个确切回归说明测试须断言走到目标路径，而不只达到相同名称的算子。另有 opt-in AutoEP DeepEP transport 与 ZeRO-3 guard changelog，未借 release 推出第二个 DeepEP 底层机制或跨平台性能结论。

### [Goodfire activation monitors / Prime 个案](https://www.goodfire.com/research/reward-hacking-activation-monitors)

09-17 作者原报告把内部表征的廉价 probe 与基于可见输出的 LLM monitor 在匹配误报率下比较，Kimi K3 与 GLM 5.2 对照方向不同；本项只采用两路观测不能相互代理的反例。可把廉价信号作为筛查再升级审查，不能把预测信号变成授权、确认恶意或自动裁定，也未证明部署能减少违规行为。Prime 同日[个案](https://www.primeintellect.ai/case-study/goodfire)说明训练平台与共用环境接口，非第二项研究；不给训练/监控跨模型通用倍率。Ch72 已规定廉价 activation probe 只触发第二级、阈值与上下文要单验，因而仅保报告中的实验反侧，不写具体攻击途径或实例。

### [NCCL v2.32.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.3-1)

同版 [Types](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2323/user-guide/docs/api/types.html#ncclcollconfig-t) 给出 `launchCompletionEvent` 的条件：对应 collective 各 rank 一致决定提供 rank-local event 或全省略；group/nonblocking 调用须在相应成功状态后登记相关 wait，并维护 event 在排队等待/graph replay 中的寿命。CUDA ≥12.3 的 best-effort 记录只观察 collective 的 kernel-launch 阶段，不代数据可读、依赖实际重叠或生产进度；旧 CUDA 发警告并在 launch 前记录。Copy Engine 与 RMA 不写该 event。发布 RAS 另增加设备进度计数/看门狗镜像，定位卡住不等故障恢复或根因证明；支持 Rubin 初始功能也不作调优后性能结论。Ch36 已实际写入 launch/event 生命周期、旧 CUDA 降级与三类 completion 分责，不另写重复句。

### [SGLang v0.5.20](https://github.com/sgl-project/sglang/releases/tag/v0.5.20)

[PR #33824](https://github.com/sgl-project/sglang/pull/33824) 已于 09-04 合入并承接更早原型，本周记录稳定版的交付，不把它重新计为当周机制首公开。CPU simulator 复用真实 scheduler、cache allocator、radix/分层 cache 与 request lifecycle，用可替代的 latency predictor 代 model forward。离线模式推进逻辑时钟，用服务端指标；阻塞模式等待预测 forward 与可见缓存读取，不能把 HTTP 客户端墙钟与离线 TTFT 混用。作者表含 Qwen3 8B/32B FP8 部分 H20 设置与不同版本；DeepSeek-V4 等 PD trace 的输出仅一 token，不能据其验 TPOT/ITL；32–128K 的误差上界更宽。只有已校准场景支持低成本筛选，部署 SLO、kernel、token 正确性及不同缓存/并发要回实机。Ch56 已有 simulator 保留状态反馈链与实机校准原则，本项只记录用真调度器与模型成本代换的实现。

[PR #39122](https://github.com/sgl-project/sglang/pull/39122) 的 09-11 讨论、09-13 合入与 09-19 稳定版交付分开。本版将 `/v1/responses` 存储默认关掉：前台生成可带默认 `store=true` 但不会真实留存，复用、查询与后台执行须有 server capability；单机显式开启也仍是无 TTL 的进程内存，不是 durable 服务。PD 两边必须重建同一 prompt，只让一侧保存会让另一侧无法按 ID 重建 prompt，decode 可能等不到 KV；现在拒绝 PD 启用存储，在两边生成前拒绝需状态的请求，保显式完整历史的无状态调用。Ch51/Ch55 的请求、运行控制域与 KV 读写隔离给出了现有原则。发行还移除旧 prefill CP 路径，策略式 CP 单一路径，并拒绝尚未迁移的 HIP/NPU/MUSA prefill CP，不能误称 decode CP 同时被删除。未独立复跑 PR 的 unit/mutation tests 或 GPU 路径。

## 5. 缺口与下一步

- 无普通可执行待办。以下是本窗终态保留项及窗外日期线索；终态保留项不用于正面证据、Books 或无遗漏断言，取得相应原件或许可才定点重开。
- 本窗外部保留：`SRC-TENCENT-HUNYUAN` 全源停止；仅在用户明确解除、且平台以官方方式恢复合规前提时定点重开受影响行，不用旧日报覆盖该缺口。
- 本窗外部保留：Meta FAIR 09-13/14/18/19、MiMo 09-13/14/17/18、ERNIE 09-18/19 与 Ai2 Papers 的原作者带日期历史清单未恢复；若提供相应官方原页/日期明确的归档，只重开这些切片，不作零事件判断。
- 本窗外部保留：复用 [09-18 的 CAWM、Tri-Metric](../../09/18/README.md#5-缺口与下一步)、[09-17 的早版本公开性](../../09/17/README.md#5-缺口与下一步)、[09-15 文档审计修订的精确 PDF](../../09/15/README.md#5-缺口与下一步) 扣留，不把 arXiv 收录日强作首公开，也不把较早制品冒充精确修订。CAWM 早期 RSS 同题/OpenReview 人机校验不尝试替代入口；Tri-Metric 只接受可核完整原稿及最早公开时间；文档审计仅重开未见修订证据。未用这几项作正面证据或 Books 输入。
- 窗外：PC-ALM 的 [精确 v1](https://arxiv.org/abs/2605.31022v1) 记录 05-29 UTC 提交，官方公告下界和 DOI 登记均落在 06-01 BJT（见 [日期依据](./_sources/CHECKPOINT.md#周级精确事件与停止规则)）；09-14 Sakana Blog 不改变论文归属，11-11 v2 也不回填 W38。Megatron [原 PR #6135](https://github.com/NVIDIA/Megatron-LM/pull/6135) 早在 09-09 入主干、[回植 PR #7198](https://github.com/NVIDIA/Megatron-LM/pull/7198) 也在周前，稳定交付并非一次新机制。此前两项不计 W38 分母，不补改旧报告。

## 6. 复核

复核者：`/root`（独立于报告作者）

结论：通过

复核实际核对七份 Daily 的自然日补窗与两条留在原日的窗外官方记录、43 个到期来源及 OpenReview 的具名停点；五个入选家族逐项检查首公开/发行身份、原证限定、实际 Books owner 与无需写回的理由。关键排除抽检包括 Megatron FP4 回植、FlashInfer RC 测试专用修改、PC-ALM 已有早版和产品可用性；不是全部早期提交或机构历史档案的全量复读。SGLang 已补 09-04/09-13 PR 合入与 09-19 稳定交付的区别，Responses 仅作为已有 Ch51/55 原则的版本例证。其他核验边界见 [过程记录](./_sources/CHECKPOINT.md#books-判据与独立复核)；没有据不完整目录、外部停止项或未运行测试授予覆盖或性能保证。

报告 V3、相对链接与锚点、来源 ID 和本周变更的空白检查通过；这些机器检查不替代上述独立复核。
