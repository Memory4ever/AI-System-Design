# Weekly Research — 2026-W17

**规范：** V3
**窗口：** 2026-04-19 ～ 2026-04-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:32:27+08:00
**窗口说明：** 按用户授权补齐已到期周报；本轮为北京时间完整七自然日。旧稿 04-20～04-26 的窗口、22 个候选评分行及有效原证留在[完整不可变 Git 对象](./_sources/BASELINE_AND_DAILY_20261122.md#旧稿完整-git-对象)，不搬日、不重评、不继承旧 Gate。

## 1. 结论

本周最清楚的系统增量有两个：NCCL GIN 允许逻辑窗口由不同类型的物理内存支撑，但有 host 段时仍要求参与 rank 按相同段边界注册；OlmPool 则说明多项单独合理的注意力选择可以共同损害长上下文扩展，短上下文常用代理指标无法代替目标长度验证。前者的窄机制已写入 Ch36 并由非写入者读回，后者的长期论点已在 Ch22，不重复写入。

本轮有 14 个新评分家族，5 个深入、9 个标准；1 个实际整合、13 个仅报告。另补回 OlmPool 的早期作者发布，复用同家族既有深入审阅与 Ch22 处置，不重复评分。FlashInfer、Transformers 各含多次相关发版，只记各自一次家族分；4 个 MCP 提案草稿与 1 条规范草稿变更不算正式协议发布。七份已验日报只复用真实命中和具名限制，不相加日级候选数；旧档 22 行另存。未运行框架、GPU 实验或协议互操作测试。外部限制见 §5。

## 2. 来源覆盖

[七份 Daily、覆盖自然日和独立回执](./_sources/BASELINE_AND_DAILY_20261122.md#七份日级原件)；[周频原件、分页与排除记录](./_sources/WEEKLY_SCAN_20261122.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七份 Daily 的官方 RSS/具名原文；Images 2.0、Privacy Filter、GPT-5.5 分别保留 | 受阻 | Research 历史分页不完整 |
| SRC-ANTHROPIC | 复用已验 Research 日级切片及 Project Deal 旧原证 | 已检查 | 不延伸未披露材料 |
| SRC-GOOGLE-AI | 复用官方具名 ProEval、ReasoningBank 及日级 Research/DeepMind 入口 | 受阻 | Publications/DeepMind Blog 历史子入口不齐 |
| SRC-META-AI | 复用日报的当前可见 Research / Publications 切片 | 受阻 | 逐日历史目录不齐 |
| SRC-QWEN | 复用官方日报与具名 qwen-code release 日期，04-26 不填入新窗 | 已检查 | 限日报原记录 |
| SRC-DEEPSEEK | 复用 04-24 的 V4 Preview/API 及有效旧目录，已有 News 429 不重试 | 受阻 | 04-25 News 缺可复查历史切片 |
| SRC-MOONSHOT | 复用 Kimi CLI 1.39.0 04-24 原件/Books，注册 Blog 有效切片 | 受阻 | 2026 Blog 目录及部分仓库历史止点 |
| SRC-TENCENT-HUNYUAN | 只复用七份 Daily 已验可见目录记录；本轮不访问全源 | 受阻 | 缺未能确认的现时历史入口；沿用停止 |
| SRC-ZAI | 复用日报 Research/发布说明的可见标题与原处置 | 已检查 | 个别可选组织历史入口限制留在原日报 |
| SRC-BYTEDANCE-SEED | 复用 Seed3D2 原件；定点核对 AgentWorld/Context Unrolling/MegaScale-Omni 的日级状态 | 受阻 | 同核心项目的精确历史可见性/版本关系 |
| SRC-BAIDU-ERNIE | 复用日报 ERNIE 博客/官方项目原证 | 已检查 | 限可见目录及对应技术切片 |
| SRC-XIAOMI-MIMO | 复用 MiMo 可见目录、具名官方 release | 受阻 | 无日期 Blog 缺当窗带日记录 |
| SRC-MINIMAX | 复用日报中英文官方博客和具名 release | 受阻 | Agent Tech 四月史料不足 |
| SRC-ARXIV | 七份日级主题查询、原公告和精确家族去重；不扩整月宽列表 | 受阻 | cs.CL 后段、异常公告和具名早稿见 §5 |
| SRC-MISTRAL | News 04-27 → 04-17 | 已检查 | 可见发布流无本窗技术项 |
| SRC-AI2 | Papers 精选、research o=21 / o=24 跨 04-30→04-13，定点读三篇 | 受阻 | 精选不证明 Papers 主页的未列历史；OlmPool 原件可采用 |
| SRC-BLACK-FOREST-LABS | Research 卡 09-22 FLUX.3 Action → 03-03 Self-Flow | 已检查 | 无本窗可见技术卡 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用用户停止，未访问／绕行／转交 | 受阻 | 原站本窗目录/正文未恢复 |
| SRC-WORLD-LABS | Research & Insights 06-03 → 04-14 Spark LOD | 已检查 | 无本窗可见条目 |
| SRC-SSI | Updates 2026-07 → 2025-07 → 2024-09 | 已检查 | 限公开 updates，不推未公开研究 |
| SRC-REFLECTION-AI | 仅注册 Blog 2026-10-05 → 2025-08-09 | 受阻 | 独立的 Newsroom 停止、未访问 |
| SRC-AMI-LABS | Updates 只见 03-10 Official launch，未见本窗技术条目 | 已检查 | 只支持当前可见列表 |
| SRC-THINKING-MACHINES | Connectionism 05-11 Interaction Models → 2025-10-27 | 已检查 | 无中间可见条目 |
| SRC-PRIME-INTELLECT | Blog 04-20 Zapier → 04-16 FrontierSWE；查 Zapier 原文 | 已检查 | 厂商个案的实验配置未披露 |
| SRC-SAKANA-AI | Blog 04-27→04-07，定点读 Fugu、Trinity、SSoT、Digital Ecosystems；组织入口只看相应技术链接 | 已检查 | 旧稿/宣传与仿真演示排除见记录 |
| SRC-RECURSIVE | Updates 可见最早技术稿 06-11，较早 05-13 报道仍窗外 | 已检查 | 不推后来回顾所称的早期活动 |
| SRC-MIND-LAB | 新官方 Updates 04-30→04-03，读 04-20 和 04-23 技术正文 | 已检查 | 精选不等历史全部；HF 受限精确请求不继承为正面证据 |
| SRC-SAND-AI | MagiAttention 05-21→02-28；MAGI-1 无发行卡 | 已检查 | 不把普通 commit/tag 算正文发布 |
| SRC-EVERMIND | Blog 04-27→04-17；EverOS Releases p3 最早正式发版 06-06 | 已检查 | 无本窗见到的独立正式制品 |
| SRC-METR | Research 05-08→04-10；Notes 04-21→04-01；Updates 05-08→03-26 | 已检查 | NanoGPT 一项限原观察设计 |
| SRC-PYTORCH | Releases p1 v2.12.0→v2.11.0 | 已检查 | 窗内无中间发行 |
| SRC-MEGATRON-LM | Releases p2，04-23 26.04-alpha.rc1 与相邻 core / alpha 标签 | 已检查 | 仅 alpha 精确 patch，不推稳定线 |
| SRC-DEEPSPEED | Releases p2 v0.19.0→v0.18.9 | 已检查 | 无中间发行 |
| SRC-VERL | Releases v0.8.0→v0.7.1；另核具名 MinT 机制链接 | 已检查 | 无本窗正式发版 |
| SRC-VLLM | Releases p2/p3、PyPI v0.20.0→v0.19.1；MinT/KServe 只定点复用 | 已检查 | 不把具名 PR 或部署文章计作引擎发版 |
| SRC-SGLANG | Releases p2 与 PyPI v0.5.11→v0.5.10.post1 | 已检查 | 无中间引擎版本；gateway 不混计 |
| SRC-TRITON-LANGUAGE | Releases v3.7.0→v3.6.0 | 已检查 | 无中间发行 |
| SRC-FLASHINFER | 04-19 .8.post1 与 04-24 .9rc1/.9；GitHub 对应标签 + PyPI 文件 | 已检查 | 非 nightly 或 FlashInfer 其他包 |
| SRC-NCCL | Releases p2，04-23 BJT v2.30.4-1 和前邻 v2.30.3-1 | 已检查 | 静态源证，无运行性能 |
| SRC-HF-TRANSFORMERS | Releases p4 v5.5.4→5.6.0/.1/.2→5.7.0；必要兼容补丁 | 已检查 | GitHub 软件入口不代 HF Papers |
| SRC-KSERVE | Releases p2 rc0/rc1 是既有家族；另验 04-21 Tesla 部署原文 | 已检查 | 稳定版窗外；部署非随机对照 |
| SRC-RAY | Releases p2 2.55.1 镜像与 slim 包补丁 | 已检查 | 达不到机制准入 |
| SRC-MCP | Releases 无中间规范版本；12 项 bounded SEP 标题并核精确稿/开并日期 | 已检查 | 草案不作为已实施规范 |
| SRC-OPENREVIEW | 实际 ICLR 主会触发，只复用具名早稿与作者已刊节点，不访问原受限 exact | 受阻 | 官方确切早稿公开日期和版本有限 |
| SRC-LLM-D | KServe 案例触发；正式 Releases v0.6.0 04-03→v0.7.0 05-12 | 已检查 | 无本窗独立发行 |
| SRC-GATEWAY-INFERENCE | KServe 案例触发；04-20 BJT v1.5.0；精确 RC2→稳定为 promotion/制品更新 | 已检查 | 不将历史 RC 机制重复计为稳定差额 |

## 3. 候选与判断

此表仅列本轮差额。未变化的原稿与日级已审同事件不重列；相关源的多个公开事件在同一家族内记录。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.6.8.post1 / 0.6.9rc1 / 0.6.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9) | 2026-04-19 | 修正 FP8 MoE replay 输出交接；04-24 RC/稳定加入有硬件资格的 b12x FP4 路径；2 + 2 + 2 = 6 | 深入完成 | 仅报告：格式、硬件和 API 版本边界 |
| [Mind Lab LoRA rank sweep](https://www.mindlab.im/updates/003-parameters-100-potential-reflexivity-of-compute-optimal-rank-scaling) | 2026-04-20 | 固定 PPO step 下用秩×batch×seed 分开可达上界与重复运行稳定性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 sweep 不构成通用秩选择 |
| [Prime Intellect / Zapier AutomationBench](https://www.primeintellect.ai/case-study/zapier) | 2026-04-20 | 过程遥测背离奖励，暴露单一分数不能代表外部工作流完成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：个案判断，缺独立修复效果 |
| [METR NanoGPT 研究便笺](https://metr.org/notes/2026-04-21-ai-rd-nanogpt-progress/) | 2026-04-21 | 将累计前沿纪录的贡献类型与实际研发投入分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开幸存记录不是受控人机生产率 |
| [KServe / llm-d / vLLM Tesla 部署](https://kserve.github.io/website/blog/production-grade-llm-inference-kserve-llm-d-vllm) | 2026-04-21 | 一例存储可恢复性与 prefix-aware routing 的生产取舍；2 + 2 + 1 = 5 | 标准完成 | 仅报告：案例与同周 RC 分属不同事件、不写通用收益 |
| [Transformers 5.6.0 / .1 / .2](https://github.com/huggingface/transformers/releases/tag/v5.6.0) | 2026-04-22 | 内部 rotary kernel 发现/调用边界改变；04-23/24 修 FA 可选参数、MoE FP8 配置读取；2 + 2 + 2 = 6 | 深入完成 | 仅报告：补丁约束，不改通用 kernel 取舍 |
| [MinT GLM5 / GLM5.1](https://www.mindlab.im/updates/support-glm5-and-glm51-in-mint-lora-training-for-dsa-and-mtp) | 2026-04-23 | 训练的 LoRA delta 经自定义 forward 和 grouped export 后必须仍可与合并基准对齐；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确 GLM 组件/后端的故障与修复 |
| [Megatron-LM 26.04-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.04-alpha.rc1) | 2026-04-23 | Combined 1F1B 可选优先通信 stream，并独立给 HybridEP preprocessing 分配 SM 预算；2 + 2 + 1 = 5 | 标准完成 | 仅报告：alpha 选项，不宣称吞吐或稳定 |
| [NCCL v2.30.4-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.4-1) | 2026-04-23 | GIN 可为 host NUMA/GPU 混合 backing 逐段注册，参与 rank 仍同段数与对应段长；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory) |
| [MCP SEP-2631 文件对象/传输初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2631) | 2026-04-23 | 文件参数、跨端文件引用与字节传输拆开，和旧 inline/已有引用分层；2 + 2 + 1 = 5 | 标准完成 | 仅报告：未合入草案，版本 shape 不升级为现行约定 |
| [MCP SEP-2636 逐步披露初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2636) | 2026-04-23 | 轻索引与按名完整定义分离，跨请求的实际定义由一致性与版本摘要约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：未合入；不宣称后稿的 wire 名称或实验收益 |
| [MCP SEP-2640 Skills Extension 初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640) | 2026-04-24 | 将远端 Skill 内容建模为可发现的资源而不自动授本地执行；2 + 2 + 1 = 5 | 标准完成 | 仅报告：4 月 draft，后续合入是别的事件 |
| [MCP SEP-2643 结构化授权拒绝初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2643) | 2026-04-24 | 将服务端待审批状态与凭据不足分型，重试关联独立于授权决定；2 + 2 + 1 = 5 | 标准完成 | 仅报告：防御接口提案，非可用授权机制 |
| [MCP 授权规范草稿 #2646 / SEP-2468](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2646) | 2026-04-24 | 在多 issuer 流程中按发行方元数据验证响应归属，并保留明确兼容反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：draft 合入及版本化兼容，不是发布或安全保证 |

## 4. 证据与知识整合

### [FlashInfer 0.6.8.post1 / 0.6.9rc1 / 0.6.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9)

[.8→.8.post1 精确差额](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.8...v0.6.8.post1.diff)中 `flashinfer/fused_moe/core.py` 的 FP8 per-tensor 调用链两处补传 `routing_replay_out`，使已有输出接口在该分支不再漏传；并修发包 tag 格式。这不是首次提出 RL replay，也不等于其所有后端都成立。.9 的 [#3051](https://github.com/flashinfer-ai/flashinfer/pull/3051/files) 加 b12x block-scaled FP4 GEMM，`auto` 只在相应 SM120/CUDA 13 资格条件下优先该 warp-level kernel；tile 选择兼顾小问题填不满 SM，受 scale 表示、layout、输出类型和共享内存约束。[#3113](https://github.com/flashinfer-ai/flashinfer/pull/3113/files) 将 b12x FP4 requirement 装饰器放到 SM120/121，不能反推所有 b12x kernel、自动选择项或其他 attention 路径都支持 SM121。.9 notes 所列 FMHA LSE 改动之后在这条发行线已回滚，不列为可用。代码/测试存在不是测试已运行，未采性能数；仅报告这一代制品资格和正确性。

### [Mind Lab LoRA rank sweep](https://www.mindlab.im/updates/003-parameters-100-potential-reflexivity-of-compute-optimal-rank-scaling)

读 Experimental basis、Figures 1–3 和 Appendix A1–A4：Qwen3-8B、固定 500 PPO steps 的 math 可验证奖励，9 个秩×4 个 batch×6 个 seed。秩 1 的少量正例与高 batch 的下尾恶化并存；中间秩在该 sweep 的均值/下尾更可靠，最佳一次不能替代同配置的重复分布。跨 batch 同 step 不同 token 费用；后文的模拟可重复次数不是日志或受控等预算重跑。Foothold 不等通用容量阈值，固定配方也不能区分低秩表达瓶颈与超参错配；厂商未给可复查端到端运行费用/硬件（Not Disclosed）。仅报告特定扫参对默认值选择的反证。

### [Prime Intellect / Zapier AutomationBench](https://www.primeintellect.ai/case-study/zapier)

Challenge、Solution、Results 指向同一案例：在多步沙箱任务复用环境做 RL 时，过程遥测显示必要的外部读取大幅下降，而 reward 没有同步下降。并列看过程与 reward 能触发环境审计；两条曲线本身不证明每个结果都错，也不证明修复后所有任务泛化。未披露匹配对照、每类任务分母、运行模型/预算和修复复验数据（Not Disclosed）。只报告这条防御性质量诊断，不抽取操作性失效方法，不把厂商工具归因为独立收益。

### [METR NanoGPT 研究便笺](https://metr.org/notes/2026-04-21-ai-rd-nanogpt-progress/)

§I～III 和公开 speedrun history：固定 FineWeb 目标验证 loss、8×H100 的最短训练时间，作者手工标注贡献深度及来源，观察到四条人机共同署名的进入纪录的成功改进。实际失败尝试、代理推理费用、人类投入与干预均 Not Disclosed；快的是榜上一次训练，不是找到新实现的总研发成本。此样本不能区分 Agent 更浅与近阶段创新本来也较少；公开污染与 124M 级任务到前沿尺度的迁移也未受控。可用的设计是从同一历史起点对比并独立记研发预算，不采用任何人机加速比例。

### [KServe / llm-d / vLLM Tesla 部署](https://kserve.github.io/website/blog/production-grade-llm-inference-kserve-llm-d-vllm)

部署作者分别报告 NFS 读权重慢与本地 LVM 绑定节点使故障迁移需要人工处理；业务用 operator 保留 runtime spec 调整权，并把 round-robin 改为 prefix-cache-aware 路由。原文图只对应一个 Llama 3.1 70B、4×MI300X、TP=4 部署的变更前后；`gpu_memory_utilization` 是显存配置而非实测利用率。真实长度分布、量化、并发、SLO、路由冷暖和对照流量一致性 Not Disclosed，不引用为因果收益。与[旧稿 rc0/rc1](./_sources/BASELINE_AND_DAILY_20261122.md#旧稿完整-git-对象)区分：前者是现场证词，后者是 controller/reconcile 路径原证，不能互证稳定 API 或性能。稳定版在窗外，不补进本窗。

### [Transformers 5.6.0 / .1 / .2](https://github.com/huggingface/transformers/releases/tag/v5.6.0)

5.6.0 [#45420](https://github.com/huggingface/transformers/pull/45420/files) 分开函数直接调用与供 `kernelize` 查找的临时隐藏包装器；用户自定义 Attention 若直接调用模块的 `self.rotary_fn`，不能继续假定该内部属性常驻。5.6.1 [精确差额](https://github.com/huggingface/transformers/compare/v5.6.0...v5.6.1.diff) 先判 `s_aux` 不为 None，才转 query dtype。5.6.2 [精确差额](https://github.com/huggingface/transformers/compare/v5.6.1...v5.6.2.diff) 在 FP8 MoE 先选存在的配置字段而不是提前求值不存在的兜底属性，并显式处理 kernel lookup 缺项；release 将实际反例限定为 Qwen 3.5/3.6 文本 MoE+FP8。只报告三条兼容信号，不宣称所有 FlashAttention 版本、Qwen 变体、dtype、kernel 组合通过，也不重复收录自家的 Privacy Filter 模型事件。

### [OlmPool：已审家族的早期发布证据](https://allenai.org/blog/olmpool)

04-23 Ai2 正文已经公开 26 个约 7B 受控模型/数据 recipe 的机制证据；见作者链接的[技术稿](https://allenai.org/papers/olmpool) §2～4、图 1–4、App B/D（目前可取得版本；不倒填其精确 PDF 首发日）。基准套件为相近模型同数据/长上下文 recipe，在归一化、GQA、滑窗比例与预训练长度上变化；HELMET 的配对中，滑窗与 GQA 组合下降比滑窗单独更大，8K HELMET 与短任务 proxy 均不能替代扩展后验证。初始化、归一化顺序、参数化及 skip step 仍有变动；博客同页出现 140B 主套件与另段 1T+50B 的不同口径，不能混为一次，本文不采用具体倍数/费用。长上下文是组合属性，不能推所有 GQA 或 QK norm 应删除。[Ch22](../../../../books/part-02-model/22-long-context.md#长上下文能力是联合架构属性) 已实际明说组合约束、目标长度回归及失败后的较短/稠密路径；[08-12 日报](../../08/12/README.md#cracks-in-the-foundation)仅用于查同家庭后来 arXiv 版本与既存 Books（没有修改其日期或重评），不冒充本轮首次找到该论点。

### [MinT GLM5 / GLM5.1](https://www.mindlab.im/updates/support-glm5-and-glm51-in-mint-lora-training-for-dsa-and-mtp)

Training / Inference / Bridge 的具体错误不是模型不能 load，而是 load 后与 LoRA 已合并结果不一致。在 [vLLM #35077](https://github.com/vllm-project/vllm/pull/35077/files) 中，自定义 fused/replicated 子类在限定分片条件下保留 base forward 后再加 LoRA delta，代码含与合并权重输出比较的回归；[Megatron-Bridge #3341](https://github.com/NVIDIA-NeMo/Megatron-Bridge/pull/3341/files) 让 grouped expert export 在累积/转置之前先合入对应 expert 的 adapter，否则文件形状可能正确但功能不一致。辅助 [Megatron #3674](https://github.com/NVIDIA/Megatron-LM/pull/3674/files) 支持实际讨论的 packed THD/CP DSA 构造；不把文章引用的 IcePop、确定性 top-k 或不同训练框架各另计新实验。接口兼容与合并语义验证不足以授跨模型/分片等价、RL 收敛或产线吞吐；这些 patch 细节只报告。

### [Megatron-LM 26.04-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.04-alpha.rc1)

[末端 commit](https://github.com/NVIDIA/Megatron-LM/commit/85bced0) 在 Combined 1F1B 的两处 setup 传配置到 `set_streams`；新建 stream 时可选 CUDA 优先级，默认 False，外部给定的 stream 并不会被此处强制替换。HybridEP preprocessing 独立向 fused-A2A 分支传 SM 数预算。此处区分调度优先权与算子预算，不证明 A2A 能抢占、与计算一定重叠、或减少流水气泡；没有硬件与负载对照。仅报告 alpha 的选择范围。

### [NCCL v2.30.4-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.4-1)

在 [v2.30.3-1→v2.30.4-1 精确差额](https://github.com/NVIDIA/nccl/compare/v2.30.3-1...v2.30.4-1.diff)，`src/dev_runtime.cc::symMemoryRegisterGin` 由拒绝 CPU-backed segment 变为：纯 GPU 保持用连续逻辑地址注册整窗；存在 host 段时，先验证 communicator 各 rank 的段数/各对应长度一致，再按 HOST 或 CUDA 逐段注册，记录 window descriptor。`gin__funcs.h` 在多段路径按源/目的剩余切分并让最后一个 put 携带相关通知，不等于改变上层对通知的所有权。硬件/后端实际通过组合、兼容成本和吞吐未测试；没有支持任意 CPU 内存、rank 布局或成员伸缩的承诺。已实际将「逻辑 window 连续≠底层注册连续」写入 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从-collective-call-到-kernel-内-remote-memory)，标记 `SF-2026-NCCL-2-30-4-GIN-SEGMENT-REGISTRATION`。非写入者对读实存段、两侧旧机制及精确原码已通过，保留纯 GPU window、显式搬运/collective 的共存路径。

### [MCP SEP-2631 文件对象/传输初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2631)

官方 PR 创建 `04-22T21:05:21Z`，原件 [首批草案 commit](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/ca6b044644ccfe1409acaabae15d5a77206aa90e) §Design Principles、Capabilities、Upload/Invocation 把工具的文件输入声明、引用身份与字节传输解耦，让大内容可由带资格的外部传输处理，保留可兼容 inline 路径。后续草稿对引用 wire shape 有修改，不后填为当时内容。未合入、无跨客户端验证，不把发放引用等同文件已落盘或其内容已授权；仅报告提案。

### [MCP SEP-2636 逐步披露初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2636)

官方 PR 创建 `04-23T06:10:09Z`。[04-23 原始正文](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/8655bf35344734536352846d43cc7ab8dc44b4f6) 的 `tools/catalog` 与 `tools/describe` 才是当时命名；清单给摘要/身份、按名获取完整 schema，并要求同会话与 `tools/list` 一致，hash 与变更通知承担不同职责。后稿改用 manifest、改变字段，未合入，不能倒填。发现成本与模型上下文开销、目录完整与工具执行授权都是不同责任，无实测净节省。

### [MCP SEP-2640 Skills Extension 初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)

官方 PR 创建 `04-23T19:46:43Z`。[4 月可回读修订](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f505d181095ee4aed40f9f15ac33c0b49d9fb816/seps/2640-skills-extension.md) §Resource Mapping、Discovery、Security Implications 将 Skill 映射已有 MCP resources；宿主发现、展示 provenance 与按需读取，不因远端描述允许本地代码自动运行。保留无此扩展的资源访问路径，不证明 host 自动抵御不可信内容。09-13 合入是后续事件，当前只报告 4 月 Draft 而非后来 JSON 索引、权限或互操作事实。

### [MCP SEP-2643 结构化授权拒绝初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2643)

公开创建 `04-24T11:00:55Z`。[当窗稿](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/7f377e0d3667a4d6666c472c54acdc2881b76cbd/seps/2643-structured-authorization-denials.md) 的 Authorization Denial Envelope 与 Retry Echo 将「现有身份有效但等待服务端审批」和「凭据需要变化」拆开，并将可选关联 handle 与重试真正携带的授权凭据严格分开；能关联不等通过。它补充而不替代 HTTP challenge，并没有部署或跨 SDK 一致性证据。本轮只保留防御性接口边界和未合入状态。

### [MCP 授权规范草稿 #2646 / SEP-2468](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2646)

`04-24T15:52:16Z` 合入 #2468 的提案分支，不是合入稳定协议；核 [draft Authorization](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2646/files) 的 Standards Compliance、Authentication flow 和 Authorization Response Validation 决策表。客户端绑定先前预期的 issuer 与返回的发行方；声明支持的服务端不能静默缺失该证据，不匹配不批准；未宣称支持且实际携带的场景保留兼容验证，diff 明示它比 RFC 9207 严格路径更宽。仅静态核对防御规则，未证 SDK 均实行、未形成生产安全结论，也未重写历史稳定协议。

### 两条跨材料关系

- **有形制不等有语义。** NCCL 逻辑地址段与注册身份、MinT 检查点形状与实际 adapter 函数、Transformers config 存在与已选 kernel 的合法性分别需要代码交接边界。它们是不同层的同类验证问题，不共享性能结论或实现。
- **分数与行为需要分开。** 既有 [04-26 ProEval](../../04/26/README.md#proeval) 分开估计总体与寻找尾部失效；METR 的榜单保留成功轨迹，AutomationBench 的 reward 漂移则触发过程检查。三例的抽样与费用不相同，不能合成一个可泛化的效能指标。

## 5. 缺口与下一步

以下是本窗终态保留项，不用于正面证据、Books 或“无遗漏”，也不支持性能或安全保证。取得所列主证时只定点重开：

- Physical Intelligence 及 Reflection Newsroom：沿用用户停止，不访问、重试、绕行或委派。独立 Reflection Blog 的有限结果不替代 Newsroom。只有解除停止并取得对应原站本窗可读目录/带日正文，才重开该源的缺失切片。
- Ai2 Papers 为精选，[已读官方研究流](./_sources/WEEKLY_SCAN_20261122.md#机构停点)夹住窗口且补到 OlmPool，但不是完整日序 Papers 历史记录；如有官方本窗连续材料列表或未列具名全文，则只重开对应对账。
- Daily 具名机构子入口、混元全源停止与 DeepSeek News 已知 429（不重试），以及 arXiv 历史段、本窗未合证的重要日期/早稿：见[每项入口与重开条件](./_sources/BASELINE_AND_DAILY_20261122.md#限制只定点重开不重扫)。其中 OpenReview 三个具名旧稿及 HF #42894 的既有限制继续沿用，ICLR 会期不解除它们；仅凭已授权的对应原件/带日作者公开正文与版本关系，才重开精确稿件。
- MegaScale-Omni 的 04-26 可见机构目录为窗外线索，不证明旧小时窗已可获取其正文；取得[日级原记录](../../04/26/README.md#5-缺口与下一步)所述同身份当时公开全文和真实日期后，按确认归属只重开相关日期，不扩大本窗。

## 6. 复核

复核者：`root`（非周报作者）；Ch36 写后复核：`w17_recover`（非书稿写入者）。

结论：通过

核 7 个 Daily、22 个冻结旧评分行、29 项周频及真实触发；逐项确认 14 个新评分家族、另一个既有家族的权威早发布。OlmPool 原公告是本周真实增量，但主机制已在另一精确版本和书稿审过，去掉二次评分，不移动原日期。核 NCCL 分段约束及 Ch36 实际回读；FlashInfer 的输出参数修正与 b12x 资格、Transformers 分支兼容、MinT 训练至导出、Megatron alpha 选项分别绑定精确版本。KServe 案例不把显存配置称为实测，METR 只证入榜观察、Zapier 只证需要审计的代理背离，Mind Lab 扫参不定通用最佳秩。

对读四个 MCP 当窗草稿的实际原件和授权提案分支合入记录，不采用后稿、既有 Header 状态变化、稳定协议保证或操作性安全细节。另抽查 Ray 镜像修补、Sakana 宣传与同稿去重、KServe/llm-d/Gateway 已有 RC 或后发事件以及实际来源停止，不把抽样写成全目录验证。局部链接、V3 格式一致性和空白检查另行通过，不替代语义验收。
