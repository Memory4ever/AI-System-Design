# Weekly Research — 2025-W15

**规范：** V3
**窗口：** 2025-04-06 ～ 2025-04-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T11:24:25+08:00

## 1. 结论

复用周日 04-13 汇编前的七份已验收 Daily（04-07～04-13），不继承 `2040758` 的旧窗口 04-07～04-13、评分或 Books gate。Llama 4 模型与 A2A 首发各自已有当日固定原件；vLLM 0.8.3、Transformers 4.51.0、SGLang 0.4.5 的原已审差额不再列候选。

全周独立验收八项，六项标准、两项深入。训练侧，Megatron RC 确实接入 DeepEP，但与 SGLang 的推理完成 hook 无关；VAPO 只改变 actor 的长度权重。推理侧，SGLang 未从调度器跨 batch 拆开 A/B，Triton 扩展既有 warp specialization，Transformers 修正编译分支、mask 坐标与支持声明；量化论文把质量和生成长度拆开，未实测端到端。视频 TTT 的人评排序随长度反转，长段 TTT-MLP 质量占优但更慢。OLMoTrace 的逐字成员证据已写入 Ch27，[实际独立 POST](./_sources/INDEPENDENT.md#ch27-独立写后)通过。NCCL 两个 post1 的 x86_64 构建有字节差异，无同构建的 collective 行为证据。

## 2. 来源覆盖

[七份 Daily 与具名保留项](./_sources/DAILY_REUSE.md) · [周源页边界](./_sources/WEEKLY_SOURCES.md) · [版本时钟与精确原件](./_sources/RELEASES.md) · [八项证据](./_sources/EVIDENCE.md) · [旧稿具名终点](./_sources/LEGACY_SPOTS.md)。仅“已检查”的限定范围可复用；外部历史资料缺口见 §5。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily 的 Research 与具名原件，复用原记录 | 已检查 | 不将窗外日期或后版材料并入。 |
| SRC-ANTHROPIC | 日源 Research 及具名 News/Engineering | 受阻 | 04-08 同期历史分栏未恢复；只接受具名同期原件。 |
| SRC-GOOGLE-AI | 已审 Cloud Next 原件与七份 Daily | 受阻 | 逐稿 Publications 的旧日日期和 DeepMind 的具名缺片按 §5 保留。 |
| SRC-META-AI | Llama 4 固定历史原文/模型卡，日级 FAIR 部分回放 | 受阻 | FAIR 全旧目录不齐，已核 Llama 4 不扩查。 |
| SRC-QWEN | 七份官方日级记录 | 已检查 | 适配版本与模型首发分开。 |
| SRC-DEEPSEEK | 七份 Daily 与具名 DeepEP 原件边界 | 受阻 | 部分 Research 历史页未恢复。 |
| SRC-MOONSHOT | 七份 Daily 的 Kimi Blog、Kimi-VL 原稿与版本对照 | 受阻 | 个别历史日期卡缺片，不改变已核 Kimi-VL。 |
| SRC-TENCENT-HUNYUAN | 继承暂停，未访问 | 受阻 | 仅明确恢复授权后定点重开，不得替代抓取。 |
| SRC-ZAI | 七份官方日级已查片段 | 受阻 | 当期研究/技术目录无法完全恢复。 |
| SRC-BYTEDANCE-SEED | 七份 Daily 的发布与固定快照 | 受阻 | 若干旧日技术切片未恢复。 |
| SRC-BAIDU-ERNIE | 七份 Daily 的原记录 | 受阻 | 同期具名原件或有界目录未全。 |
| SRC-XIAOMI-MIMO | 日级对公开项目起点的核验 | 不适用 | 该登记来源公开于窗后。 |
| SRC-MINIMAX | 日级中英文及 Agent 技术目录片段 | 受阻 | 历史切片少页。 |
| SRC-ARXIV | 复用七份公告、版本与主题停止点；补批及 TTT 的 04-08 New #821 定点 | 受阻 | 04-09 部分单分类档案、PRIMA.cpp 的早公开证据见 §5；没有重新扫全周列表。 |
| SRC-MISTRAL | News 03-17→04-09 RAG judge→05-07，另外官方产品日志近邻 | 已检查 | 当窗例程未立新机制或对照。 |
| SRC-AI2 | Papers/旧 Research 切片与 OLMoTrace 作者稿 | 受阻 | 定点稿已定日；部分旧目录分页未恢复。 |
| SRC-BLACK-FOREST-LABS | Research/Blog 可见近端 05-29 | 受阻 | 缺具当窗前后界的完整技术旧档。 |
| SRC-PHYSICAL-INTELLIGENCE | Research 429；公司公开首页定 Hi Robot 和 π0.5 | 受阻 | 仅覆盖当前可见公司研究清单，非完整同期 archive。 |
| SRC-WORLD-LABS | Research & Insights 2024-12-02 到 2025-09-16 | 已检查 | 可见条目未命中。 |
| SRC-SSI | Updates + 主页官方旧时间夹 | 已检查 | 可见更新不含当窗研究。 |
| SRC-REFLECTION-AI | Blog/News 官方现行页 | 受阻 | 未恢复 2025-04 同期资料。 |
| SRC-AMI-LABS | Updates、主页的公开起点 | 不适用 | 该来源 2026 年启动。 |
| SRC-THINKING-MACHINES | Connectionism 可见最早 2025-09-10 | 已检查 | 当前发表清单没有当窗稿，不用启动消息代研究。 |
| SRC-PRIME-INTELLECT | Blog 02-28→04-15 INTELLECT-2 启动→05-11 权重 | 已检查 | 可见近邻不含本窗研究。 |
| SRC-SAKANA-AI | Blog 04-04→05-12 CTM，三月旧帖 04-07 更新 | 已检查 | 具名 AI Scientist 只核日期身份，AI for Science 不在本批范围。 |
| SRC-RECURSIVE | 官方主页和 Recent Stories | 不适用 | 公开来源起于 2026。 |
| SRC-MIND-LAB | Publications/Updates | 受阻 | 缺带同期日期边界的旧目录。 |
| SRC-SAND-AI | MAGI-1 与 MagiAttention v1.0.0 各自定点 | 已检查 | 查见两条公开入口均 04-21 窗外，不互借时钟。 |
| SRC-EVERMIND | 现 EverCore/公司主页 | 受阻 | 缺同期可读公开历史。 |
| SRC-METR | 官方 Blog 04-04 Claude 3.7→04-16 o3 | 已检查 | 官方可见两侧中无窗内稿；不采后来回填归因。 |
| SRC-PYTORCH | p1/p2、PyPI 近窗无稳定版；v2.6.0→2.7.0 | 已检查 | 不含 nightly 或常规提交。 |
| SRC-MEGATRON-LM | p5、GitHub 精确发行和 PyPI RC、两固定 tag 与 RC 测试 | 已检查 | 04-09 真 release 与 05-07 `core_` tag 已分；只采用 04-09 RC 接入差额。 |
| SRC-DEEPSPEED | p4 v0.16.5→0.16.6，PyPI 独立定界 | 已检查 | 近邻均窗外。 |
| SRC-VERL | p2 v0.3.0.post1→v0.4.0，PyPI 近窗切片 | 已检查 | 未扫每日 commits。 |
| SRC-VLLM | 精确 release、PyPI 0.8.2→0.8.3→0.8.4 | 已检查 | 0.8.3 已审；列表页超时，支持的是具名发行范围。 |
| SRC-SGLANG | 精确 release/tag 与 post3、post4、0.4.5 包 | 已检查 | p4/p5 超时；0.4.5 已审，post4 现有独立差额。 |
| SRC-TRITON-LANGUAGE | v3.2.0/v3.3.0 固定 tag、v3.3.0 wheel | 已检查 | 不计服务产品和发布描述中的包装改动。 |
| SRC-FLASHINFER | Releases p37 / PyPI 0.2.5→0.2.6 | 已检查 | 正式版范围没有当窗新版本。 |
| SRC-NCCL | 基础 tag、两个 post1 的 PyPI 与 NVIDIA 包，x86_64 ZIP 目录差分 | 受阻 | 动态库变化可证，源码、构建和具体机制未绑定。 |
| SRC-HF-TRANSFORMERS | 三个精确 release、PyPI 双时钟、重点补丁最终 tag | 已检查 | .0 复用 Daily；.1/.2 按同家族修订审阅。 |
| SRC-KSERVE | PyPI 与 GitHub 精确 release 03-31→05-15 | 已检查 | 覆盖具名稳定版，非全提交或 nightly。 |
| SRC-RAY | PyPI 与 GitHub 精确 release 03-27→04-29 | 已检查 | 覆盖具名稳定版，不用 commit 卡代 release。 |
| SRC-MCP | 公开规范 p1 03-26→06-18 和 SDK 1.6.0 邻近 | 已检查 | 规范与 SDK 日期严格分开。 |
| SRC-A2A | 04-09 固定日级树及 Cloud Next 后续同核 | 已检查 | 不用后版协议回填。 |
| SRC-OPENREVIEW | 日级 #130、MTAD/BFPO、REBEL 定点 | 受阻 | 具名缺件按记录，仅必要时恢复；不扫会议、不绕过权限。 |
| SRC-TENSORRT-LLM | 日级 Llama 4 配套，0.18.1 固定发行，0.19.0 具名 dev | 受阻 | 稳定版仅依赖；dev 与实际变更尚未绑定，不以 stable 描述回填。 |
| SRC-LLAMA-CPP | 04-07 日报的具名合入与文本支持 | 已检查 | 不把合入当发布包。 |
| SRC-DEEPEP | 已验 Daily 的具名特定布局 patch | 受阻 | 待同 SHA 同期可见性；非 SGLang post4 的调度差额。 |
| SRC-GATEWAY-INFERENCE | GKE 集成回放对照 04-02 协议 | 已检查 | 当窗没有可证新协议机制。 |
| SRC-MLCOMMONS | 尚无具名新轮次触发 | 未触发 | 不扫全榜。 |
| SRC-STANFORD-CRFM | 尚无具名 HELM 规则触发 | 未触发 | 不扫全集。 |
| SRC-LM-EVAL-HARNESS | 尚无具名复现边界变化 | 未触发 | 不扫全部提交。 |
| SRC-MLSYS | 已复用来源未给新会议稿触发 | 未触发 | 不扫历年会议。 |
| SRC-USENIX | 已复用来源无当窗特定议程触发 | 未触发 | 不顺带扫整站。 |
| SRC-JAX | 无当窗新行为线索；定位 0.6.0 窗外 | 未触发 | 不把 04-17 的发版写入。 |
| SRC-TORCHTITAN | 未见具名训练机制变化 | 未触发 | 不扫高频提交。 |
| SRC-KUBEFLOW | 未见具名生命周期变化 | 未触发 | 不以 GKE 宣传代 Kubeflow。 |
| SRC-LLM-D | 未见本窗具名事件线索 | 未触发 | 不扫高频提交。 |
| SRC-KUEUE | 未见具名队列配额变化 | 未触发 | 不从 Cloud Next 推新版本。 |
| SRC-DEEPGEMM | 未见所核资料中具名当窗新发布 | 未触发 | 未扩大为全库检查。 |

## 3. 候选与判断

下表只列获独立准入、完成作者证据审阅的八项；其中 TTT 单独定点重开。准入校准不代替周级复核。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.4.4.post4](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post4) | 2025-04-06 | post3→post4 的 DeepEP 阶段交接及两种完成分支，实际 wrapper 未跨批拆用；2+2+2=6 | 标准完成 | 仅报告：确版接线与禁用条件，不推出 Ch51/Ch55 的新调度责任。 |
| [Transformers v4.51.1／v4.51.2](https://github.com/huggingface/transformers/releases/tag/v4.51.1) | 2025-04-08 | 相对已审 v4.51.0 的重要修订（不重复评分）：Torch 2.6 的 FlexAttention 首编分支；北京 04-11 的 Llama 4 mask 坐标修复与支持声明。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用完整重算验收真实生成路径) 已区分位置、causal mask 和实际生成；本版兼容细节留周报。 |
| [VAPO exact v1](https://arxiv.org/html/2504.05118v1) | 2025-04-08 | 已有双 GAE 的 actor 侧按回答长度改变估计窗口，含去该项消融；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md#优势估计的分辨率成本与成立条件) 已讲长度自适应及终奖、horizon 的依赖；本周保存 v1 局部对照。 |
| [Quantization Hurts Reasoning? exact v1](https://arxiv.org/html/2504.04823v1) | 2025-04-08 | 联验 W/A/KV、任务和输出长度，校正「低 bit 或难题必然同幅反退」；1+2+2=5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片) 已按任务验收并要求独立计入 runtime；本周仅补局部质量和长度对照。 |
| [One-Minute Video Generation with Test-Time Training](https://arxiv.org/html/2504.05298v1) | 2025-04-08 | 局部 attention 加全序列可写状态：TTT-MLP 与 Gated DeltaNet 的质量排序随长度反转，长段有明确计算代价；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期) 承载可写状态和成本；Ch25 已区分视觉连贯与世界状态，不写书。 |
| [Ai2 OLMoTrace](https://allenai.org/blog/olmotrace) | 2025-04-09 | 在版本绑定的训练语料上输出可核逐字匹配，不迁移为训练因果；2+2+2=6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#provenance-必须追踪到派生记录与-token而不只停在数据集版本) 正文一段及末注一条，实际独立 POST 通过。 |
| [Megatron Core 0.12.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc2) | 2025-04-09 | 对上一发行基线，新增有明确依赖与组合限制的训练 DeepEP dispatcher；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#多个局部正确机制为什么仍不够) 已承载训练 EP group/执行组织，不把历史 RC flags 固化为长期支持矩阵。 |
| [Triton v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0) | 2025-04-10 | 两份固定 tag 间的 warp specialization 分区/lowering 差额；2+2+2=6 | 标准完成 | 仅报告：Ch49 已承载 producer/consumer 生命周期；版本的 pass 组合与启用条件不另写书。 |

## 4. 证据与知识整合

### [SGLang v0.4.4.post4](https://github.com/sgl-project/sglang/releases/tag/v0.4.4.post4)

[两版 dispatcher 与确版调用点](./_sources/EVIDENCE.md#sglang-v044post4)表明，normal 的后半程由 `async_finish` 守卫 event 依赖；low-latency 由配置选择接收 hook 或 event 等待。DeepSeek 前向用 `dispatch()` 和 `combine()`，两种 wrapper 都在各自调用中紧邻执行 A/B。通用 overlap scheduler 是发起新 batch 后回收上一批结果的 CPU/GPU 调度；PD 走自己的循环且关闭该通用选项。三者不能拼成该版实际跨 batch 安排通信分段的证据。未运行 profiler。长期机制仍归 [Ch51 SGLang](../../../../books/part-05-inference-system/51-sglang.md) 的 runtime 与 [Ch55 PD](../../../../books/part-05-inference-system/55-pd-disaggregation.md) 的角色/等待分责，本项版本接线仅报告。

### [Transformers v4.51.1／v4.51.2](https://github.com/huggingface/transformers/releases/tag/v4.51.1)

两个补丁不重计。[确版对照](./_sources/EVIDENCE.md#transformers-v4511v4512)显示 4.51.1 的 Torch 2.6.0 训练首编使用 `dynamic=False` 和 `max-autotune-no-cudagraphs`；04-11 的 4.51.2 从首个 cache position 和 chunk size 统一 flex 局部 K offset 与 eager/SDPA `start_idx`，未采用 PR 中途的末位推导；另移除该模型的 FA2 支持声明。这不是 4.51.0 的层设备映射，也不证明 FA2 全局有错或任一替代后端已回归。[Ch45「用完整重算验收真实生成路径」](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#用完整重算验收真实生成路径)已明确位置与 causal mask 同属语义、正确 shape 不能验收真实生成，本次只留下确版反例。

### [Ai2 OLMoTrace](https://allenai.org/blog/olmotrace)

[04-09 作者公开、04-10 同核 arXiv v1](./_sources/WEEKLY_SOURCES.md#机构初筛与同核心识别)。[v1 证据](./_sources/EVIDENCE.md#ai2-olmotrace)以公开 OLMo-2-32B-Instruct 的索引为例，约 3.2B 文档、4.6T Llama-2 tokenizer tokens；先查 exact、自足且最大的 token span，再按 unigram 稀有度筛选，每 span 检索至多 10 个 snippets，过量时采样，最后合并并按相关性重排文档。作者 4.46 秒是 98 条内部对话上步骤 1–3 的均值，不含全部展示流程。索引命中、训练步骤实际消费、输出的因果来源是三种证据，相关性也不核真。按 [逐字 PRE 与实写交接](./_sources/BOOKS_PRE.md)保存到 Ch27，只补第一种证据的正/阴性边界，未录受限摘录。

### [Megatron Core 0.12.0rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/v0.12.0rc2)

[实际 RC 与 v0.11.0](./_sources/EVIDENCE.md#megatron-core-0120rc2)的差额是把训练 router 的 token / expert 分配交给 DeepEP fused autograd 路径，并保持 dispatch/combine 的配对。该版需 flex、显式开关、可加载的 DeepEP 与 FP32 概率，且拒绝 shared-expert overlap；固定测试也带 CUDA 和依赖守卫。合入和测试文件不能证明实际 EP 矩阵或吞吐。不同于推理的 scheduler/hook；Ch40 的 group/执行责任不变，历史门控仅报告。

### [VAPO exact v1](https://arxiv.org/html/2504.05118v1)

[v1 证据](./_sources/EVIDENCE.md#vapo-exact-v1)只采 actor 的 `λ` 随轨迹长度调整，以免固定系数在长回答中迅速削弱终奖的权重。独立 critic 目标、预训练和 DAPO 组件已有。v1 Table 1 在 Qwen2.5-32B / AIME24 的 avg@32，完整 60、去该项 45；不采其他表行当它的机制效应，不用 step 数推 GPU 成本或跨题域泛化。Ch32 已阐明同一 horizon/terminal residual 边界。

### [Quantization Hurts Reasoning? exact v1](https://arxiv.org/html/2504.04823v1)

[v1 证据](./_sources/EVIDENCE.md#quantization-hurts-reasoning-exact-v1)分别比较权重、KV、联合低位，且保留数学难度、科学问答与编程人群。温和配置的输出长度可接近 BF16，部分激进低位和小模型却拉长回答，不能由位宽缩小推出总服务延迟变短。LiveCodeBench 的估计只是生成 token 数乘外部 TPOT，不是端到端实测。Ch49 已要求目标 runtime 实测与按任务验收，局部数字不进书。

### [One-Minute Video Generation with Test-Time Training](https://arxiv.org/html/2504.05298v1)

[04-08 原榜与 exact v1](./_sources/EVIDENCE.md#one-minute-video-generation-with-test-time-training)支持一条受限选型反证：63 秒的动画生成中 TTT-MLP 人评平均 Elo 1033，高于 Gated DeltaNet 的 991；18 秒淘汰轮改由 Gated DeltaNet 领先 28 Elo。长段 Gated DeltaNet 仍更快：TTT-MLP 的推理／微调时间约为它的 1.4／2.1 倍。双向 TTT 是视频扩散中已知全序列上的读写，不能当成因果流式；两轮也不足以拟合通用交叉阈值。Ch22 已有历史压缩与实际更新成本的分责，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#视觉连贯不证明模型保存了不可见状态) 已覆盖画面连贯不等于不可见状态正确。这里只补原实验的长度与成本对照，无 Books 变更。

### [Triton v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0)

[确版 compiler 与测试输入](./_sources/EVIDENCE.md#triton-v330)确认 3.2.0 已有 WS lowering；3.3.0 NVIDIA 的 capability `//10 in [8,9]` 与 `>=10` 用不同的 pass 次序，前者有 ping-pong、后者有 TMEM 相关 pass，LLVM 段新增 WS 专门 lowering。转换测试只检查分区切换和 barrier 等代码生成，教程留有关闭路径；没有运行编译或 GPU，不宣称首次、全部启用或加速。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)已有 producer/consumer、slot 可见性与 warp 分工的长期取舍，本项只记录 release 的实际覆盖。

### 已验收 Daily 的两个交接边界

1. [Llama 4、vLLM、Transformers 的 04-07 Daily](../../04/07/README.md#4-证据与知识整合) 和 [SGLang 04-08 Daily](../../04/08/README.md#4-证据与知识整合) 说明同为「滑窗/局部」，权重和 KV 物理驻留、逻辑可见性、页分配及库级 mask 正确性不可互推。原 Ch14/45 实写沿用各自发布证据，不把 vLLM V0 MooncakeStore 和 V1 原生窗口拼成这一版兼得。
2. [A2A 的 04-10 Daily](../../04/10/README.md#4-证据与知识整合) 已区分远端可观察的 task、status 与 artifact，对照同日 ADK Runner 的本地 Session append。两者不是同一 contract；[Gateway 集成对照](../../04/_sources/daily-20250410/SOURCES.md) 也不向首版 wire 增加后版权限或服务保障。

## 5. 缺口与下一步

无尚可执行的本窗必需工作。Raman 明确移交后，独立复核定点收口 TTT，并复用原七项、分层排除及 Ch27 实际 POST；见 [独立终验](./_sources/INDEPENDENT.md)。

**本窗终态保留项：** [已验收 Daily 的具名缺片与恢复条件](./_sources/DAILY_REUSE.md#日级保留项的恢复界限)包括同期机构目录、New #130/REBEL 早稿、MTAD/FuseMoE 新代码、DeepEP 同 SHA 公布和指定暂停。[PRIMA.cpp](./_sources/LEGACY_SPOTS.md#去重与公历边界) 的 arXiv 事件属窗外；只有取得带公开时钟的窗内同核作者正文/制品才重开早公开判断。[NCCL 与 TensorRT-LLM](./_sources/RELEASES.md#非候选和待恢复) 分别需同 wheel 的构建和源码绑定或官方变化说明，以及开发包的准确构建绑定。以上缺口不用于正面证据，不进入 Books，不支持无遗漏断言；仅获所列原件时定点重开，不重新发起整个 Daily。

## 6. 复核

复核者：Mencius（非 W15 作者、非 Ch27 写入者）

结论：通过

[独立终验原件](./_sources/INDEPENDENT.md)核七份 Daily、来源停止范围、八个家族及分层排除。TTT 精确 v1 的 63 秒／18 秒人评反转与长段墙钟反侧均保留，不立通用阈值；#37414／#37416、早版、撤回和 NCCL 制品边界未扩写。已实际回读 Ch27 正文、前后邻接和末注，写后通过。V3 结构校验和窗口测试通过，不代独立语义验收；未运行 GPU、训练或服务。
