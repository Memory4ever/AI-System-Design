# Weekly Research — 2026-W35

**规范：** V3
**窗口：** 2026-08-23 ～ 2026-08-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:23:10+08:00

## 1. 结论

复用 [08-24](../../08/24/README.md)、[08-25](../../08/25/README.md)、[08-26](../../08/26/README.md)、[08-27](../../08/27/README.md)、[08-28](../../08/28/README.md)、[08-29](../../08/29/README.md)、[08-30](../../08/30/README.md) 七份完成且有独立复核的 V3 Daily。每份旧滚动窗口与候选日期保留；它们分别另有当周连续七个自然日的补窗，才据此复用每日组。未找到具名 Git 引用中的 W35 旧稿。本周不改 W34、原 Daily 或冻结日期，不重新抓取七次每日组；腾讯混元全源遵守停止边界。

七日 §3 共 303 个记录行：285 条 arXiv 事件分属 284 个论文基 ID，`2608.25553` 的 v1 与重要修订 v2 属同一家族；另有 18 行官方材料。此为原记录数，不能相加成 303 项周级新贡献。本周新增六个稳定交付家族，候选关注稳定接口、执行正确性与其实际边界；其中 Ray/vLLM 把路由线索、传输结果与可用数据分开，Triton/DeepSpeed/FlashInfer/Transformers 则显示“完成”“rank”“稀疏长度”和“logits”都必须有消费者明确解释。六项均完成必要审阅：五项已有实际 Books 论点承载，Ray 的版本实现仅报告；无新书稿。独立验收通过，无普通可执行待办，不将作者测试改写为本次实测。

## 2. 来源覆盖

每日来源完整日级止点与缺口见上述 Daily 的 §2、§5、§6；本表只汇总复用和真实定点处理。周级 release 的确切 UTC 原字段、相邻版止点与补检范围见[检查记录](./_sources/CHECKPOINT.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报的 Research、官方技术正文与事件更新；不重读事故的操作细节 | 已检查 | 只承诺已核原件与目录片段 |
| SRC-ANTHROPIC | 日报 Research/官方具名公开事件；08-24 仅邻界 08-26 与目标日定点检索，另一语言请求 403 | 受阻 | 08-24 历史技术目录未取得，不重试既有停止入口 |
| SRC-GOOGLE-AI | 复用六处已记录博客/双 RSS/具名正文与日界；Pubs 只作目标日技术补检 | 受阻 | 未取得 08-23/24/29 日级原论文目录，不称零 |
| SRC-META-AI | 七日 Research、Blog/Newsroom 与可见 Publications 切片 | 受阻 | 相关 FAIR 日期目录不能从新闻条目推出；已有限检索 |
| SRC-QWEN | 停在日级旧/新 Blog、具名工程 release 与 npm 窗口，08-23 具名 nightly 已见有效证据 | 受阻 | 新 Blog 的日级目录不够，不等版本列表也未覆盖 |
| SRC-DEEPSEEK | 七日报官方动态和 Changelog；08-24 目录边界到 08-21，不重复扫所有普通提交 | 受阻 | 08-24 独立研究日目录不可审 |
| SRC-MOONSHOT | 七日报 Platform Blog、Kimi Blog、具名 release/npm，08-20 Tenet 在窗外 | 受阻 | 08-23/24/26 的官方历史日截面不全 |
| SRC-TENCENT-HUNYUAN | 全源停止；本轮不访问、不重试、不绕行、不委派 | 受阻 | 已有日报不升级为本周核验或完整覆盖 |
| SRC-ZAI | 七日报官方 Research／Blog/具名 Z.ai 项目与技术原件 | 已检查 | 不以模型索引日替代实际论文首公日 |
| SRC-BYTEDANCE-SEED | 七日报技术首页、官方论文目录及当周具名材料 | 已检查 | 只以已明确的有界记录作复用 |
| SRC-BAIDU-ERNIE | 日报 Paper、技术博客、精选 research/官方项目，末日报 05-09 至 11-05 | 受阻 | 08-28/29 缺历史日期卡或具名原件 |
| SRC-XIAOMI-MIMO | 七日报 Paper/Blog 和官方组织具名子集，若干静态 Paper 末见 06-29 | 受阻 | 不能用静态 Paper 首页代替同月技术 Blog |
| SRC-MINIMAX | 七日中英 Research/Agent Blog、具名原件；09-19 Agent 技文与已有旧卡限定 | 受阻 | 08-24/28/29 缺完整 Agent 日段 |
| SRC-ARXIV | 七个补窗按各日主题、年份与公告身份，只按基 ID、版本和纠错合并，实际 284 基 ID | 已检查 | 不外推整分类全学科召回；具体旧证据限制沿各日 §5 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 09-08 → 08-24 HUMAIN → 08-20；08-24 原文公司合作 | 已检查 | 没有可核模型机制、设计变化或对照，不入选 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 首 10 仅年份；[Latest](https://allenai.org/research?o=9) 第二页经过 09-01 → 08-07，止本页，不扩早页论文 | 受阻 | Latest 目录无窗内文章；Papers 无相关窗口日级法，不能称论文零命中 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 四条有日期，09-22 → 03-03 已越过窗 | 已检查 | 产品菜单不是论文历史日期索引 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 项目研究列表 10-13 → 04-16，展示段到 2024 | 已检查 | 无该目录当周研究条目 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 主列 09-01 → 07-28，旁列首条 07-28 | 已检查 | 无目录窗内正文 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 读到末，近界 07-26 | 已检查 | 只限已公开技术入口 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) Beam 首文 10-05 后接 2025-08-09；[Newsroom](https://reflection.ai/newsroom) 首屏 10-05 → 07-14 | 已检查 | 无该切片窗内基础模型研究 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 仅 03-10 launch 一项 | 已检查 | 无可见窗内研究条目 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 11-13 → 07-31，首页到末 | 已检查 | 无可见窗内技文 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 日列 09-03 后 08-25 安全披露、08-15 测量文章止；只保存防御性问题与正式发布日 | 受阻 | 不读取、复现或传播操作性漏洞路径；尚无采用为正面结论的独立非操作证据，见 §5 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 近界 09-03 → 08-24 委托应用 → 08-21 | 已检查 | 行业合作/委托不披露本项目方法，不入选 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 10-21 Flint、下一技术正文 06-11；09-09 外链访谈非研究 | 已检查 | 不把新闻转载算研究首公开 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications) 10-16 → 08-15；[Updates](https://www.mindlab.im/updates) 08-31 → 08-10 | 已检查 | 无窗内作者条目；不把邻日 μ/LoRA 文章提前 |
| SRC-SAND-AI | [SandAI](https://github.com/SandAI-org) 的 MAGI-2 原作者 08-05，MAGI-1/MagiAttention/MagiCompiler 官方 release 第 1 页 0/15/2 条 | 已检查 | 本窗无 release；空仓 release 表不证明无研究 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 读到 08-20 旧界，实际 08-24/26/27/28 四篇指南/产品比较，各读核心说明并排除；[EverOS](https://github.com/EverMind-AI/EverOS/releases) 首 26 条、目标日前版 08-07 | 受阻 | Blog 有日期不代表 EverCore 学术目录已完整；未找到窗内产品变更或独立技术实验 |
| SRC-METR | [Research](https://metr.org/research/) 11-20 → 08-26 → 07-21；08-26 独立观察同 Daily 08-27 §2 已处理 | 已检查 | 同一事件不另评分，不重新研究操作性过程 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) 已取第 1 页 30 条，旧界 v2.13.0 07-08 UTC | 已检查 | 本窗无 release |
| SRC-MEGATRON-LM | [Repository](https://github.com/NVIDIA/Megatron-LM) releases 已取第 1 页 30 条，旧界 core_v0.19.0 08-19 UTC | 已检查 | 本窗无 release，不扫普通 PR |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) 已取第 1 页 30 条，v0.19.6 BJT 08-28；旧界 v0.19.5 | 已检查 | 采用 #8226 实际 checkpoint rank 错误；另有 #8254 未取得正文，不采用未核机制 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) 已取第 1 页 16 条，旧界 v0.9.0 08-14 | 已检查 | 本窗无 release |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases) 第 1 页 30，08-26 v0.28.0、08-11 v0.27.1；核 Highlights / KV offloading 与具名 PR | 已检查 | 不把众多硬件支持、已知模型接入、单项性能榜单当新家族 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) 第 1 页 30，旧界 v0.5.18 08-22 | 已检查 | 无本窗 release |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 第 1 页 8，v3.8.0 BJT 08-29；已读 Backend & Compiler 关键语义与具名 PR | 已检查 | 不把实验性 sanitizer、硬件扩展和性能注记自动纳入 Books |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases) 第 1 页 30、末项 08-17；v0.6.18 BJT 08-29，读稳定版 Highlights 与 #4380/#3901 | 已检查 | 只采用确切形状/正确性，不从硬件口号推速度或全模型兼容 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) 第 1 页 18，旧界 v2.31.2-1 08-11 | 已检查 | 无本窗 release；host 支持不反推 collective 正确性 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) 第 1 页 30，v5.16.0/1 同 08-26；Generation 与 #48007 | 已检查 | 权重接线与安全 pin 不作为采样算法变化，不阅读操作性材料 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 第 1 页 30，旧界 v0.20.0 08-06 | 已检查 | 无本窗 release |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) 第 1 页 30，2.58.0 08-23、2.57.0 08-11；核 KV routing 及 #65095/#65063 | 已检查 | 只记录稳定交付，旧 preview/PR 不变日期；安全变更不导出利用细节 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 第 1 页 9、近旧界 07-28 规范 | 已检查 | 未发现本窗协议 release |
| 表外：[Dynamo KV 事件接收](https://github.com/ray-project/ray/pull/65063) | Ray 具体实现依赖触发，限 CPU tier 事件从 offload connector 到路由接收 | 已检查 | 不扩扫 Dynamo 日历或把该实现当新增项目家族 |

## 3. 候选与判断

只列本周新处理的稳定交付，已有 Daily 及重要修订继续引用原判断，不搬更早的 PR、日期或分数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ray 2.58.0](https://github.com/ray-project/ray/releases/tag/ray-2.58.0) | 2026-08-23 | ingress 的 token 身份经旁路按请求交付，KV 目录可区分 CPU 与 device，选中不证明可消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：版本旁路与现有路由/状态身份原则的具体应用 |
| [vLLM v0.28.0](https://github.com/vllm-project/vllm/releases/tag/v0.28.0) | 2026-08-26 | 异步搬运批次失败时仍可按 key 接纳成功子集；CPU canonical layout 必须认证后启用；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [Transformers v5.16.0](https://github.com/huggingface/transformers/releases/tag/v5.16.0) | 2026-08-26 | 采样提议 q 采用经过处理后实际抽样分布，而非原始 logits；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [DeepSpeed v0.19.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.6) | 2026-08-28 | 序列分片执行 rank 不拥有模型 checkpoint shard 身份；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-CHECKPOINT` [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) |
| [Triton v3.8.0](https://github.com/triton-lang/triton/releases/tag/v3.8.0) | 2026-08-29 | TMA wait 的源缓冲区可复用与目的全局写可发布是两种条件；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [FlashInfer v0.6.18](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.18) | 2026-08-29 | 稀疏 MLA 的实际有效长度、padding bucket 与入口阶段须分别匹配；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |

## 4. 证据与知识整合

### [Ray 2.58.0](https://github.com/ray-project/ray/releases/tag/ray-2.58.0)

Release §Highlights / Ray Serve LLM 说明稳定交付完成 2.57 的 preview。实际 [#65095](https://github.com/ray-project/ray/pull/65095) 将 ingress 产生的 token IDs 用旁路交给已选 replica，主请求携带关联键，服务器仅在对应 payload 可取时重用；有界 staging/TTL，最佳努力、无 ACK，迟到或未到退回原 tokenize。选中/预留合在路由，而旁路不是请求或缓存就绪承诺。[#65063](https://github.com/ray-project/ray/pull/65063) 使 CPU KV 事件被接收为 `HostPinned` tier，从而本地性分数可计算该层，而不是把 CPU cache hit 当 GPU ready；作者在 L4 双 replica、Qwen3-0.6B、重复长 prompt、限定 GPU KV 和 sticky session 流中观察到搬运/再载入，不证明尾延迟或所有多租户部署。相关 PR 8 月初已合入，此行记录 08-23 release，不作独创日。Ch52 已有 tokenizer/位置/状态兼容与旁路重算边界；独立通道和 staging 是版本实例，只留报告。

### [vLLM v0.28.0](https://github.com/vllm-project/vllm/releases/tag/v0.28.0)

稳定版 §Engine / KV Offloading。[#50321](https://github.com/vllm-project/vllm/pull/50321) 中 transfer job 为摊批成本，把异步多个 key 放一起；老返回值却把结果压成 batch success，一 key 丢失会销毁其余已取回有效块。现在仅对原 job 内的成功 key 执行 promotion，空成功集合保完整失败路径，整批成功仍用既有结果；作者有 full/partial/total 对照。它不授予请求跳过不连续 prefix 或把早先 probe 当真正可消费状态。[#48414](https://github.com/vllm-project/vllm/pull/48414) 则是不同变化：共享 CPU mmap 内按 canonical tensor 区域写入，把 replica/rank 私有 layout 从持久表示分离；显式开启却不能认证当前配置时，启动失败，不会静默切回原格式。旧布局是主动回退选择。关键测试为作者无 GPU 映射断言和 4×H100 上的 Qwen2.5-0.5B/1.5B 若干 TP/DCP 配置、驱逐后 CPU 重载、按 block 对齐 prompt 下 greedy token 与 GPU-cached 基线比较，不能外推任意模型、并行转换或后端容量。Ch54 已将各 rank 的局部成功、全局可消费前缀、layout identity 和完成可见性拆开，这里保留 release 实例。

### [Transformers v5.16.0](https://github.com/huggingface/transformers/releases/tag/v5.16.0)

§Generation 与 [#48007](https://github.com/huggingface/transformers/pull/48007) `240b833` 考察的是采样路径：真正从 processor 改写之后的候选分布生成 token，就应把同一分布的 logits 交给接受/残差流程；回传原始 logits 会把用于计算校正的 q 和真实提议分布弄成两件事。08-17 已有 PR 合入，08-26 是发版交付；相关 CI 页面一轮状态为 failure，即使显示零测试失败，也不当全套通过或全采样等价证据。v5.16.1 另含 TP 兼容和安全 pin，同家族不重复。Ch48 已写逐步 processor、条件分布和状态恢复，需要在给定逻辑 prefix 的尺度上对 p 与 q 分别满足，不为一处库修复改写理论或保证全部 processor。

### [DeepSpeed v0.19.6](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.6)

在 `#8226` 的 [原说明和回归](https://github.com/deepspeedai/DeepSpeed/pull/8226) 中，Ulysses SP 不切参数，记录 `mp_world_size=1`，其执行 MPU 的 rank 却是序列并行序号，非零 SP rank 误被拿去索引单一模型 checkpoint。统一模型、optimizer/ZeRO 及 expert 路径的 rank 解释：复制权重的 SP 模式取模型 shard rank 0，真实 TP 保该 TP rank。作者测试无 SP save → SP=2 module-only load → SP save/full resume，不是任意 PP/TP/DP/版本互换或速度证明。此处是 08-28 BJT 的 v0.19.6 交付而非早期 PR 首公开；Ch35 已用 global tensor coordinates 与 rank 物理映射分开 loader 分片责任，不为本实现重复造规则。

### [Triton v3.8.0](https://github.com/triton-lang/triton/releases/tag/v3.8.0)

Release §Backend & Compiler 的 TMA 等待说明，结合 [#10415](https://github.com/triton-lang/triton/pull/10415) 和 [#10419](https://github.com/triton-lang/triton/pull/10419)：源 shared buffer 已不再被读取可用于流水回收，但并不意味着目标写入已经完成，接在其后的 release 信号不能替那个尚未完成的写入代办。Gluon `tma.store_wait` 在交付版保 `read_only=True` 默认以免把快速重用路径都变成强等待；要以远端数据可见为发布先决条件时才用 `read_only=False` 的写入完成语义。#10415 与 #10419 实现事件先于本窗；[v3.7.1 标签源码](https://github.com/triton-lang/triton/blob/v3.7.1/python/triton/experimental/gluon/language/nvidia/hopper/tma.py) 没有该参数，[v3.8.0 标签源码](https://github.com/triton-lang/triton/blob/v3.8.0/python/triton/experimental/gluon/language/nvidia/hopper/tma.py) 核实实际默认值。作者示例与发布接口支持差别，不证明仅设置该 flag 即足以满足所有 scope、独立 acquire 或拓扑、batch 性能边界。Ch36 已拆开 TMA 加载、归约/store 可见和 stage 回收，具体 API 只作报告例证。

### [FlashInfer v0.6.18](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.18)

08-29 稳定版 Highlights 与 [#4380](https://github.com/flashinfer-ai/flashinfer/pull/4380) 对 SM120/121 的 DSpark/DSv4 sparse MLA：例子中每 query 逻辑 133 条，内核以 64-entry tile 读，被填充为 192 的 slot 并非 192 个有效 token；另有 256 bucket。旧矩阵未填满两阶段形状，会把较小 decode 路由进只适用于 prefill 的路径而中止。精确交付为新 dispatch、active-length 截断校验与不支持时早拒绝，无泛化到不同设备/精度、所有 sparse kernel 或吞吐。作者报 SM120 定向正确性与 sanitizer 测试，非本地复现。另一 [#3901](https://github.com/flashinfer-ai/flashinfer/pull/3901) 允许 previous-step 索引作 top-K warm start，保核验、不同设备/形状选择和对照 `torch.topk`，不把 lagged 候选当当前结果。本周没有根据其他 headline 的 Hopper、Rubin 和低比特数字另评分或写 Books；Ch49 的 tile/descriptor 形状资格与分支选择已有具体承载。

### 本周关系：同一个“就绪”位不能交给所有消费者

Ray 的路由命中线索不等于 CPU 状态已在 GPU、旁路报送也不等实际请求已取得 token 序列；vLLM 的合批搬运结果与单个 key 能否被复用不同；Triton 同一 store 的源读取结束与目的端可见也不同。它们是不同层级的状态边界，不是一个项目直接演化成另一个项目。类似地，DeepSpeed/SP rank 与 checkpoint shard、FlashInfer tile padding 与 active length、Transformers raw logits 与实际采样 q 说明数据结构中同形同名的字段仍须由消费语义验收。

## 5. 缺口与下一步

普通可执行待办：无。下列是本窗终态保留项，不支持正面证据、Books、性能／安全保证或无遗漏结论。

- 腾讯混元全源停止。仅原限制明确解除并得到继续授权时重开此行；本次不访问、重试、绕行或委派。
- 日级动态目录：仍缺 08-23～29 受影响日的 Anthropic 历史研究、Google Pubs、Meta FAIR、Qwen 新 Blog、DeepSeek 独立研究、Moonshot、百度/小米/MiniMax 的具名技术原件或有日期可分页列表；具体日期仅按各日报 §2/§5 重开。日补窗覆盖整日与某个源的历史目录可见是两回事。
- 周级目录/正文：Ai2 Papers 与 EverMind 需要官方日期目录或明确作者原件；Prime 08-25 的具名安全披露只留作防御性高层提示，可接受作者或安全团队公开的非操作性防御说明，不处理任何利用/复现细节；DeepSpeed #8254 当前仅 release 摘要无必要证据，下次只核 last-use/未消费等待的具名原始核心差异，不从相邻版本/PR 编造。书稿不采用这些受限项作为正面依据。

## 6. 复核

复核者：`/root`（非报告作者，首批校准及独立终审）

结论：通过

独立复核实际核对七份自然日补窗及保留的旧日期、43 个到期来源、六个新增家族的精确事件和必要证据，以及停止边界、代表性的 METR 重复、Prime 安全限制与商业/技术范围排除。具体核 Ray 旁路的最佳努力/重新 tokenize，vLLM 同 job 的 key 子集、布局认证与显式回退，Transformers 真实 q 与 CI 边界，DeepSpeed SP 不分参数的回归，Triton 默认兼容及强等待，和 FlashInfer 的真实长度对 padding、入口分阶段。最终明确 vLLM 未通过认证在启动时直接失败，补精确测试配置；EverMind 四篇指南介绍或比较既有产品，没有新的技术机制或受控研究。只作有界证据复核，未重复七日所有全文或运行第三方实现；旧稿、Books、索引和 Git 暂存不变，未 stage、commit 或 push。

终稿 V3、限定本地引用及文本空白检查通过；静态校验不替代上述独立判断。
