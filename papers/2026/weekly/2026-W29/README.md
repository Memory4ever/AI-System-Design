# Weekly Research — 2026-W29

**规范：** V3
**窗口：** 2026-07-12 ～ 2026-07-18
**窗口说明：** 按 2026-11-22 缺周恢复授权，在本窗七个北京时间自然日补周频、真实触发和具名缺口；[原 ISO 周档](./_sources/RESEARCH.md#冻结旧档)的窗口、候选、日期和原始评分不迁移、不重算。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:35:17+08:00

## 1. 结论

Inkling 把路由的入选集合与输出归一化集合分开：shared experts 不占 routed top-k 名额，却会争用同一份输出权重。这个差别已写入 Ch21，并经非写入者回读，不采用未证的专家计算节省或部署收益。发行差额里，FlashInfer 的工作区恢复、vLLM 的融合资格、KServe 的路由状态和 JAX 的内存初始化，各自暴露同一类问题：能匹配一个调度或编译入口，不等于满足真实执行条件。

本轮单独处理 **46 个新增评分家族和 1 项不重复评分的重要修订**：36 项为 OSDI ’26 按正式版完成标准审阅，另 11 项完成版本/机制的必要深入审阅（10 个新增、1 项修订）。Ch21 和 Ch55 各有一处实写，已由非写入者读回；Ch55 补的是 P/D 交接中可重算的派生状态，不把它与不可丢的 KV 本体绑定成同一就绪条件。OSDI 正式版没有给已处理的预印本改期；日频直接复用七份已验自然日和原限制，旧档的 38 个评分行不加入本轮统计。

## 2. 来源覆盖

[七个日窗](./_sources/RESEARCH.md#七个日窗)给出各日报的来源、证据、缺口和独立回执。[周频原字段与停止段](./_sources/RESEARCH.md#周频原字段与停止段)区分项目日期、正式发行与包上传；[OSDI 正式论文集](./_sources/OSDI26.md)仅核与本项目直接相关的正式版。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报的 Research 与具名官方发布 | 已检查 | 不扩扫其他产品或领域 |
| SRC-ANTHROPIC | 七日报 §2；Claude Values 沿原日与精确作者材料 | 已检查 | 不将有限评价作为安全保证 |
| SRC-GOOGLE-AI | 七日报的 DeepMind 与 Google Research Blog、RSS 及具名论文 | 受阻 | Google Research 独立 Publications 日级历史片，见 §5 |
| SRC-META-AI | 复用七日报官方 Blog 与实际 Research／Publications 恢复记录 | 受阻 | 历史 Research／Publications 尺度，见 §5 |
| SRC-QWEN | 七日报的官方博客／具名 release | 已检查 | 不把产品更新当训练或推理机制 |
| SRC-DEEPSEEK | 七日报的官方研究、新闻和具名仓库 | 已检查 | 不扫描普通 commit |
| SRC-MOONSHOT | 七日报 Blog／GitHub；K3、PerceptionBench 同期原件和证据仅沿原日 | 已检查 | 7 月末技术报告非当窗公开证据 |
| SRC-TENCENT-HUNYUAN | 仅引用七日报停止记录；未访问、换入口或转交 | 受阻 | 全源停止，现未取得本窗 Research 历史目录 |
| SRC-ZAI | 七日报官方 Research、精确模型／技术事件 | 已检查 | 仅已验的本窗可见历史片 |
| SRC-BYTEDANCE-SEED | 七日报的 Blog、论文目录和具名源 | 已检查 | 沿原日期与性质，不加科学生物领域材料 |
| SRC-BAIDU-ERNIE | 七日报官方 Blog 与具名仓库 | 已检查 | 限原实际切片 |
| SRC-XIAOMI-MIMO | 七日报官方 Papers／Blog、具名 VLA/推理 | 已检查 | 不倒灌更晚证据或给原候选改期 |
| SRC-MINIMAX | 七日报中英文 Blog 与迁站后的 Code/Agent 已见目录 | 受阻 | 迁站后索引不能替 7 月 Agent Tech Blog 历史目录 |
| SRC-ARXIV | 七日报的主题发现、去重、精确版本、公告界与证据，不重跑 | 受阻 | 具名日期、早稿和独立中心反证沿原 §5，详见下文 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的 07-09 Studio→07-08 Robostral→07-02 Leanstral 截面；目标段无新增主线技术稿 | 已检查 | 仅可见日期卡；非全量文章档案 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选；[Latest 相关分页](https://allenai.org/research?o=12) 07-28→07-13 Shippy→06-29；读具名原稿 | 受阻 | 旧 Papers 无完整逐日目录，博客不替目录 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22→03-03；[Blog](https://bfl.ai/blog) 07-23 FLUX 3→06-18 G7 | 已检查 | 07-23 后一周，不倒填为本窗 |
| SRC-PHYSICAL-INTELLIGENCE | 既有停止，未打开、替代、转交 | 受阻 | 需限制解除后合法取得本窗原件 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R→06-03 taxonomy；News 07-21→02-18 | 已检查 | 已暴露的有日期目录切片 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26/27 合作相邻项→2025-07-03；未见本窗技术稿 | 已检查 | 不推断公司内部研究 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 2026-10-05 Beam→2025-08-09；Newsroom 不请求 | 受阻 | 可见 Blog 不代已停止 Newsroom 的本窗历史片 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见名单与 03-10 launch；未见本窗技术发表 | 已检查 | 不推断未公开工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 07-15 Inkling→06-30；读模型和 SGLang/Miles 联合原稿 | 已检查 | 精确发布语义≠所有权重身份、测试均由同一检查点给出 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 与 [prime-rl Releases](https://github.com/PrimeIntellect-ai/prime-rl/releases) v0.8.0→v0.7.0→v0.6.0 | 已检查 | 只审 v0.7.0 部署/配置差额；07-06 作者论述随 W28 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-16 合作、07-13 cellular bricks、07-10 Picbreeder；读研究摘要与范围 | 已检查 | 合作非研究交付，硬件 NCA 原型不是 VLA／world model |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见公开目录片，不触达曾拒精确 API | 受阻 | 只认实际可见日期卡；缺可全部夹住 W29 的正式历史目录 |
| SRC-MIND-LAB | [Publications/Updates](https://macaron.im/mindlab)：07-16 REPL Harness、07-18 UI4A 两条具名卡 | 受阻 | 作者入口返回 404，不能用卡／后稿来代正文；见 §5 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org) 与 [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) v1.1.1→v1.1.2，[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 无正式 GitHub 发版 | 已检查 | 仓库更新字段不作公开技术事件 |
| SRC-EVERMIND | [机构目录](https://evermind.ai/) 07-14 LangGraph 导引及 [EverOS releases](https://github.com/EverMind-AI/EverOS/releases) v1.1.1→v1.1.2/v1.1.3 | 已检查 | 当前 guide 不证明当日逐字版本；无当窗正式 release，递归树 API 未调用 |
| SRC-METR | [Research](https://metr.org/research/) 与 [Blog](https://metr.org/blog/) 两片；07-08→07-22，Research 07-21 NanoGPT 为后件 | 已检查 | 博客片不同于正式研究；不用窗外材料补正面证据 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases)：2.13.0→2.14.0 | 已检查 | 两相邻正式发布夹窗 |
| SRC-MEGATRON-LM | [Releases p1–2](https://github.com/NVIDIA/Megatron-LM/releases)：core 0.18.0→0.18.2 | 已检查 | 未触达已停止的具名精确 API |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases)：0.19.2→0.19.3 | 已检查 | 两相邻正式发布夹窗 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases)：0.8.0→0.9.0 | 已检查 | 只认 own release，不以标签更晚签名作发布日期 |
| SRC-VLLM | [Releases p1–2](https://github.com/vllm-project/vllm/releases?page=2)：0.25.0／0.25.1→0.26.0 | 已检查 | 0.25.0 UTC 07-11 晚在 BJT 07-12，本窗；0.26.0 窗外 |
| SRC-SGLANG | [Releases p1](https://github.com/sgl-project/sglang/releases)：0.5.15→0.5.15.post1→0.5.16；另同期 Inkling 联合原稿 | 已检查 | day-0 形态不归入更早发布的 post1 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases)：3.7.1→3.8.0 | 已检查 | kernel language，不代表 Triton Inference Server |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases) 相关正式 tag、nightly 邻页与包上传对照 | 已检查 | 只认版本显式机制与兼容，不逐项审 nightly |
| SRC-NCCL | [Releases p1](https://github.com/NVIDIA/nccl/releases) nccl4py 0.3.1→0.4.1，NCCL 2.30.7→2.31.2 | 已检查 | 不用 FlashInfer 下游发布代上游 NCCL tag，不触达递归树 API |
| SRC-HF-TRANSFORMERS | [Releases p2](https://github.com/huggingface/transformers/releases?page=2) 5.13.1→5.14.0→5.14.1→5.15.0 | 已检查 | 已拒的精确 HF 项不请求，只核本窗版本差额 |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 0.19.0→0.18.1（并行维护线）→0.20.0-rc0→rc1 | 已检查 | 不将回补支线误作主线顺序或 GA |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 2.56.0→2.56.1→2.57.0 | 已检查 | 旧仅记录项含具体挂起修复；只审该差额，不重新研究 v2.56.0 |
| SRC-MCP | [Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 07-28-RC→07-28 稳定规范 | 已检查 | 本周无正式规范 tag；沿此前已有协议和 SDK 预发的日期，既有精确 API 停止 |
| SRC-USENIX | [OSDI ’26 技术议程](https://www.usenix.org/conference/osdi26/technical-sessions) public proceedings 07-13 PDT；只查 LLM、GPU/训练、Agent、向量检索的系统机制 | 已检查 | 不是全球首公开或所有 OSDI 论文证据 |
| SRC-TENSORRT-LLM | [Releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) rc20→rc21→rc22，读取 exact rc21 迁移和纠错 | 已检查 | Edge 与 core 不混名；既有 #13815 停止不变 |
| SRC-JAX | [Releases p1](https://github.com/jax-ml/jax/releases) 0.10.2→0.11.0→0.11.1，读 0.11.0 初始化语义 | 已检查 | 不以新版性能概括任意框架或设备 |
| SRC-DEEPEP | 由 vLLM／FlashInfer 通信集成定点核 [DeepEP release r1.2.1](https://github.com/deepseek-ai/DeepEP/releases/tag/v1.2.1) 上下游身份 | 已检查 | 下游能链接不证明上游此窗出了新正式版 |
| SRC-DEEPGEMM | 由 Transformers 补丁触发，只核其精确发行的多设备边界 | 已检查 | Transformers 修复不为上游 DeepGEMM 新版定日 |
| SRC-LLM-D | KServe 下游依赖迁移触发，只核 [llm-d releases](https://github.com/llm-d/llm-d/releases) 0.8.1→0.9.0 | 已检查 | KServe 集成不制造本周 llm-d 正式 release |
| SRC-GATEWAY-INFERENCE | KServe 0.20.0-rc0 触发，核 release 中 GIE v1.5.0 与 InferencePool shim／所引用 gateway parents | 已检查 | 不把下游引用当上游首次发布 |
| SRC-OPENREVIEW | 复用 07-15～17 日报具名触发与既有停止；ICML 会期 07-06～11 不触发本周全会重扫 | 受阻 | 确切早稿／身份原件见日报；不绕经其他端点 |

其它按需入口不作常规扫描。本次没有新增的 MLPerf/HELM 评估轮次、lm-eval 语义、MLSys 正式版、llama.cpp／TorchTitan／Kubeflow／Kueue 发布或 A2A 协议变化触发；旧档罗列项目不等于触发，不把未触发写成已扫描或零命中。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Inkling: Our Open-Weights Model](https://thinkingmachines.ai/news/introducing-inkling/) | 2026-07-15 | 路由 top-k 仍仅选 routed experts；选中分支与常开 shared experts 才进入共同归一化，固定执行名单下也会重分路由权重；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MOE`，[Ch21 选择支持集与输出贡献权重](../../../../books/part-02-model/21-moe.md#选择支持集与输出贡献权重分别控制) |
| [prime-rl v0.7.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.7.0) | 2026-07-14 | rollout schema 与 trainer 默认值变更改变旧配置能否复用；本周按发布能力，不重算 07-06 算法设计；2 + 2 + 1 = 5 | 深入完成 | 仅报告：发行配置和运行默认值变化；算法分母沿 W28 |
| [vLLM v0.25.0 与 v0.25.1](https://github.com/vllm-project/vllm/releases/tag/v0.25.0) | 2026-07-12 | Dense 的 MRv2 默认与 legacy kernel 退出改变运行资格；本周 0.25.1 为两类 dtype 不一致的融合保留正确 fallback；2 + 2 + 2 = 6 | 深入完成 | 仅报告：v0.25 发行代际的后端资格与融合 guard，不把删除旧 kernel 写成删除分页 |
| [SGLang v0.5.15.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.15.post1) | 2026-07-14 | [W28 v0.5.15 同机制](../2026-W28/README.md#4-证据与知识整合) 的重要修订：跨 P/D 的 DSA top-k 种子单独有判定与缺失回退，不从 KV bytes 完整推辅助状态可用；不重复评分 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION`，[Ch55 Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [KServe v0.18.1](https://github.com/kserve/kserve/releases/tag/v0.18.1) | 2026-07-15 | 升级时“资源已存在”不等于应略过渲染 → 检查 CRD 由哪个 release 持有，再决定是否省略；2 + 2 + 1 = 5 | 深入完成 | 仅报告：并行维护线的 Helm 升级所有权修正 |
| [KServe v0.20.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.20.0-rc0) | 2026-07-17 | 旧 preset 不具备路由名称时不能静默开启 feature；status 与 readiness 也必须引用真正生效的当前 model 与 gateway 父对象；2 + 2 + 2 = 6 | 深入完成 | 仅报告：LLMInferenceService 的预发版 controller/依赖行为 |
| [Transformers v5.14.0 与 v5.14.1](https://github.com/huggingface/transformers/releases/tag/v5.14.0) | 2026-07-16 | 模型支持名单不能代签 backend cache 路由和 processor identity；旧权重键和 assisted generation／SDPA 兼容条件变化；2 + 2 + 1 = 5 | 深入完成 | 仅报告：两同日发行的明确兼容/回归，不代所有模型与后端验收 |
| [TensorRT-LLM v1.3.0rc21](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc21) | 2026-07-16 | legacy TensorRT engine backend 被移除、旧 engine CLI 和 Triton 对应后端不可用；PyTorch backend 仍承担 disaggregated serving，Eagle3 随机校正另有受限修复；2 + 2 + 2 = 6 | 深入完成 | 仅报告：当前预发行 runtime 的兼容移除与确切纠错；不改变 Ch49 的历史 execution-plan 解释 |
| [JAX v0.11.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.11.0) | 2026-07-17 | 依赖 `empty` 的隐式全零会改变未全写缓冲的含义；该版本把空分配改为未初始化，想读零值须显式初始化；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确项目版本的初始化承诺与迁移边界 |
| [FlashInfer v0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15) | 2026-07-17 | 在 quiesce 后可释放 collective workspace 的 physical backing 而保留 graph VA，restore 以新通信上下文重建 mappings，不把地址相同当内容／peer readiness 同时成立；2 + 2 + 2 = 6 | 深入完成 | 仅报告：CUDA graph 工作区的地址复用是一处精确 backend contract，非完整进程/模型 checkpoint |
| [Ray 2.56.1](https://github.com/ray-project/ray/releases/tag/ray-2.56.1) | 2026-07-18 | 替换 stream 路径时 raw bytes 没得到旧 router 所需的可判定内容键，导致挂起或退到普通负载均衡；应在 ingress 统一解析合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：直连流式和内容感知 router 的输入接线回归 |
| [Strata: Hierarchical Context Caching for Long Context Language Model Serving](https://www.usenix.org/conference/osdi26/presentation/xie-zhiqiang) | 2026-07-13 | 碎片化 KV 传输和同前缀延迟命中阻塞 prefill → GPU 侧搬运改变 host/GPU 布局耦合，并让未就绪命中参与批次调度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分层缓存的 SGLang 实验，非任意介质收益 |
| [ECHO: Efficient KV Cache Offloading with Lossless Prefetching for Serving Native Sparse Attention LLMs](https://www.usenix.org/conference/osdi26/presentation/liu-guangda) | 2026-07-13 | 稀疏注意力减少实际访问但 HBM 的 KV 容量仍限并发 → CUDA Graph 内 cache 管理加候选页预测，真实选页仍由原索引决定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预测只用于搬运，不替 sparse indexer 决定读集 |
| [DirectKV: No Buffer, No Bottleneck](https://www.usenix.org/conference/osdi26/presentation/luo) | 2026-07-13 | 用完整 GPU staging 搬 host KV 会重复占 HBM 和内存交通 → kernel 直读 CPU memory，将一次有显式 staging 的传输改为运算内消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：直读取决于互连与数据通路 |
| [Prism: Cost-Efficient Multi-LLM Serving via GPU Memory Ballooning](https://www.usenix.org/conference/osdi26/presentation/yu-shan) | 2026-07-13 | 静态模型分区不能跟踪一组模型的关联突发 → KV ballooning 把 GPU memory 回收与在线放置/请求仲裁协同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：多模型共享的作者 trace 负载，未验证通用抢占 SLA |
| [Tessera: A Holistic Pipeline Parallelism Framework for Trillion-Parameter Heterogeneous MoE Training](https://www.usenix.org/conference/osdi26/presentation/hu-weifang) | 2026-07-13 | 仅按串行层耗时切 PP 会错估异构 MoE stage → 分区与 overlap 调度共同优化，运行时把可移动工作塞入真实泡沫；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在所示模型与拓扑中估算重叠后的 stage 成本 |
| [Hetu v2: Hierarchical and Heterogeneous SPMD](https://www.usenix.org/conference/osdi26/presentation/li-haoyang) | 2026-07-13 | 普通 SPMD 对称划分不表达异构设备与变长输入 → HSPMD 允许分层非对称 shard，并让通信解析和算子特化分层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一种不对称 shard 编译分支，非自动支持任意异构图 |
| [Teaching the Old Dog New Tricks: Efficient Data Pipelines for Large-Scale LLM Pre-Training](https://www.usenix.org/conference/osdi26/presentation/chen-luofan) | 2026-07-13 | 训练数据带宽瓶颈分布在 checkpoint 远程评估、启动热点加载与多模态转换 → 分别预复制、预测热点与把转换交给存储侧 CPU；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生产数据路径诊断＋对应部署，效果不跨存储体系直接外推 |
| [SPEX: Breaking the Reward Barrier in Tree-of-Thought Reasoning](https://www.usenix.org/conference/osdi26/presentation/zhong) | 2026-07-13 | 树搜索每轮都等 reward 才展开 → 在 reward 返回前先做受预算的分支推测，再按评分/预算决定是否继续；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索重叠不等随机 token 分布保证 |
| [Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms](https://www.usenix.org/conference/osdi26/presentation/chaudhry) | 2026-07-13 | imperative workflow 将模型、硬件与逻辑耦死 → 声明式组件/候选执行配置与约束分离，运行时依据负载切换配置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 workflow profile 和资源条件，不是通用 Agent 控制面替代 |
| [ECO: An AI-Driven Code Efficiency Optimizer for Warehouse Scale Computers](https://www.usenix.org/conference/osdi26/presentation/lin-hannah) | 2026-07-13 | 全仓生成优化补丁太广也难验证 → 用持续 profile 先定位，再按 anti-pattern 索引生成，最后过测试、审核和上线监测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限生产资格链，不据此批准自动改写任意服务 |
| [StriaTrace: Efficient Tracing and Diagnosis for Online LLM Inference](https://www.usenix.org/conference/osdi26/presentation/wu-haonan) | 2026-07-13 | 始终采满所有 GPU 事件成本高而粗 trace 漏短时异常 → 正常阶段跟关键同步/路径，异常时升级细化并保具体设备因果证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生产样本中的分级诊断与开销边界 |
| [WEAVE: Efficient Co-Scheduling for Disaggregated RL Post-Training](https://www.usenix.org/conference/osdi26/presentation/wu-tianyuan) | 2026-07-13 | 保持每个 RL job on-policy 同步也可填另一 job 的 rollout/trainer 时间空洞 → co-execution group 限定拓扑域与组内相位相容性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分集群同步 RL 的调度评估，不代表通用异步方法 |
| [DynaRL: Flexible and Dynamic Scheduling of Large-Scale Reinforcement Learning Training](https://www.usenix.org/conference/osdi26/presentation/wang-yuanqing) | 2026-07-13 | trace 的瓶颈在 rollout、训练与工具阶段间移动 → hypergraph 控制面可迁移资源并按上下文重新路由工作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定 H100 网络下的执行方案，非学习目标改变 |
| [SEER: Online Context Learning for Fast Synchronous LLM Reinforcement Learning](https://www.usenix.org/conference/osdi26/presentation/qin) | 2026-07-13 | 复制同 prompt 的 rollout 可借相似输出长度/模式降低尾部 → 切 rollout 工作、按上下文排队与分组投机协同，不直接放宽策略版本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 prompt 家族可预测性与严格同步负载有限 |
| [Achieving Cloud-Grade SLOs for Local MoE Inference through CPU–GPU Hybrid Design](https://www.usenix.org/conference/osdi26/presentation/wang-wenxin) | 2026-07-13 | 本地 MoE 不必只缩小模型才控制 TTFT/TPOT → stream-load prefill、CPU 专家协作、GPU decode/多请求配比共同测试；2 + 2 + 2 = 6 | 标准完成 | 仅报告：面向双路 CPU 和 1–2 张消费卡的预设 SLO |
| [UEP: Portable Expert-Parallel Communication](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-uep) | 2026-07-13 | GPU-initiated RDMA 绑 NIC 控制接口 → CPU proxy 提交小 routing descriptors，而真正的 token 数据仍可直接 RDMA；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对具体 GPU/NIC 的通信实现，非无需校准的可移植性 |
| [UCCL-Tran: Extensible Software Transport for GPU Networking](https://www.usenix.org/conference/osdi26/presentation/zhou-yang) | 2026-07-13 | 固定 NIC transport 遇单路径碰撞难调整 → 由 CPU 软件控制平面选择可用路径，设备仍保直接数据传输；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定网络栈的多路与扩展性对照 |
| [Quota Marketplace: Dynamic Pricing for Efficient Allocation of ML Training Resources](https://www.usenix.org/conference/osdi26/presentation/sivan) | 2026-07-13 | 相同 chip-hour 对租户未必同值 → 租户预算与随供需变化的价格替代所有时段同价的配额；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部预算/租户配置及模型假设，非普遍公平定理 |
| [SDCs in the Wild: Characterizing and Diagnosing SDC-Defective GPUs in Production LLM Training](https://www.usenix.org/conference/osdi26/presentation/zheng) | 2026-07-13 | 通用 stress test 会漏真实训练中的 data-dependent SDC → 同输入确定性重放，比对分组后才对可疑设备定位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：生产样本与定位协议，非普遍硬件失效率 |
| [AEGIS: Safeguarding LLM Training at Scale with Online SDC Detection](https://www.usenix.org/conference/osdi26/presentation/lei) | 2026-07-13 | 低开销在线信号不能独自确认损坏 → 低价 cSensor 提升触发范围，cVerifier 再核潜在损坏的确定性证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在线监测与复核的有限范围 |
| [OpGuard: Bitwise Alignment for Production LLM Training Debugging](https://www.usenix.org/conference/osdi26/presentation/zhou-ziming) | 2026-07-13 | 只看 loss 偏差难定位第一个错误位置 → preflight 找稳定边界、边界 fingerprint 与可容忍调度变化的对齐共同缩小范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：取证与排除的受限训练调试对照 |
| [Umap: Revisiting Memory-Mapped I/O on Distributed File Systems](https://www.usenix.org/conference/osdi26/presentation/he-yongchao) | 2026-07-13 | mmap 的页粒度网络 I/O 与 deferred flush 在 DFS 裸用效率差 → 独立用户态 runtime 以聚合 I/O 和一致管理绕过按页远程读写成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DFS 下的矩阵访问与模型装载实测，非训练计算提速法 |
| [CoPilotIO: CPU as a Co-Pilot for GPU I/O to Free GPU Compute](https://www.usenix.org/conference/osdi26/presentation/chen-guanyi) | 2026-07-13 | GPU 负责发 I/O，轮询若都占 GPU 会挤算力 → CPU 接手完成检查、设备按通知继续，不把低延迟需求等同全程自旋；2 + 1 + 2 = 5 | 标准完成 | 仅报告：A100/H800 设备的 I/O 原语，非完整 LLM 性能测量 |
| [Helmsman: Clustering-Based ANNS at Scale on Flash](https://www.usenix.org/conference/osdi26/presentation/huang-yuchen) | 2026-07-13 | 全内存 HNSW 带来的容量账难扩 → 聚类式 SSD 索引联合 I/O、裁剪与构建路径，验相同召回预算下的相容性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：RedRAG 与检索负载的持久索引证据，非迁移所有推荐方法 |
| [EcoServe: Efficient LLM Serving on Commodity GPU Clusters](https://www.usenix.org/conference/osdi26/presentation/du) | 2026-07-13 | 低带宽硬件既受同实例 P/D 干扰也付不起完全分离 → PaDG 用较少跨实例数据实现有条件的协作与弹性扩缩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：commodity fabric 的部分分离边界，不代替全量 PD 配置 |
| [Revisiting Pipeline Parallelism for LLM Serving](https://www.usenix.org/conference/osdi26/presentation/hwang) | 2026-07-13 | 在线 PP 的 stage 空泡不是固定层均衡可以单独消除 → 动态 prefill chunk 与基于预测延迟的 rebalance 协同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：四卡 PCIe 拆 PP 可行性的有限对照 |
| [OpenTela: Unifying Decentralized Computing Resources for Heterogeneous LLM Serving](https://www.usenix.org/conference/osdi26/presentation/yao) | 2026-07-13 | HPC 域无 K8s 服务控制面 → user-space overlay 用分布式 discovery、跨域选择与调度承载既有模型服务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可信成员范围与科研部署 trace，不授权公网任意节点 |
| [Kairox: Adaptive GPU-CPU Hybrid LLM Inference via Online Neuron Balancing](https://www.usenix.org/conference/osdi26/presentation/jiang-yapeng) | 2026-07-13 | 离线 hot-neuron placement 在请求漂移时过时 → 对在线共激活进行 locality-aware 分组与 placement，算上 CPU/GPU 和移动费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受 GPU/CPU 型号、PCIe 和模型激活分布制约 |
| [ADAngel: Accelerating Arbitrary-Precision Quantized LLMs with Adaptive Computing Mapping](https://www.usenix.org/conference/osdi26/presentation/liu-yao) | 2026-07-13 | 不同比特宽度和矩阵形状让同一种拆位 kernel 效率不稳 → 按任务选择混合精度乘法策略；2 + 1 + 2 = 5 | 标准完成 | 仅报告：边缘设备的精度 × shape 策略库，不是量化质量授权 |
| [TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators](https://www.usenix.org/conference/osdi26/presentation/li-wei) | 2026-07-13 | 只按 tile executor 选位置会漏显式 on-chip traffic 和数据复用 → compiler 在 space、time、hardware 模型约束下联合划分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：显式数据流加速器实测，不将十芯片拓扑推到其他 GPU |
| [MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs](https://www.usenix.org/conference/osdi26/presentation/cheng) | 2026-07-13 | operator-per-kernel 难表达细粒跨 op 和 cross GPU 重叠 → SM-level 依赖图加持久 event-driven kernel runtime；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实测 mega-kernel 分工，不能以减少 launch 数单独保证效果 |
| [GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads](https://www.usenix.org/conference/osdi26/presentation/ghosh) | 2026-07-13 | CUDA Graph 绕开 launch 却有参数复制与不可 capture 边界 → 编译变换扩大资格、参数间接引用及成本选择避免盲抓全图；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有条件的 compiler 变换，不是所有动态图均可 capture |
| [TrainMover: An Interruption-Resilient Runtime for ML Training](https://www.usenix.org/conference/osdi26/presentation/lao) | 2026-07-13 | 故障/迁移重启重复做和真实通信无关的初始化 → sandbox shadow iteration 预热，再按 delta 建组并激活 standby；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练 warm-up/通信组建立与中断场景证据，非任意恢复 SLA |
| [MoonBright: GPU Memory Allocator with Device-Side Page Table Materialization and Deferred TLB Coherence](https://www.usenix.org/conference/osdi26/presentation/zhang-yangyu) | 2026-07-13 | 主机串行修改映射/刷新 TLB 的固定代价高 → host 验证保留，device 构建页表，重新给新 VA 避免旧同址 TLB 命中；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 CUDA/ROCm 设备的地址范围与安全复用约束 |
| [Heterogeneity at Hyperscale: Characterization and Scheduling of Large Production AI Clusters at Alibaba](https://www.usenix.org/conference/osdi26/presentation/li-suyi) | 2026-07-13 | GPU 有空闲并不等于 job 可接纳 → 跟踪 CPU/任务需求、跨节点碎片与网络地缘，而非只数空闲卡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一套实际集群 trace、碎片归因与模拟/部署分账 |
| [Sereno: Taming Memory Bandwidth Contention in Mobile LLM Inference](https://www.usenix.org/conference/osdi26/presentation/xin) | 2026-07-13 | 后台 NPU LLM 可抢内存优先权并破坏前台帧时限 → 以内生竞争信号控制弹性投机和带宽节奏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：手机 SoC QoS 实验，非桌面/GPU general throughput |

## 4. 证据与知识整合

### [Inkling: Our Open-Weights Model](https://thinkingmachines.ai/news/introducing-inkling/)

[原发布 Architecture](https://thinkingmachines.ai/news/introducing-inkling/#architecture)与[联合稿 Router](https://www.lmsys.org/blog/2026-07-15-inkling-day0-support/#moe-with-shared-expert-sink)、[Miles replay](https://www.lmsys.org/blog/2026-07-15-inkling-day0-support/#routing-replay-for-the-shared-sink-moe)分别支持模型设计、运行时分工与训练侧显式 sigmoid 兼容。原稿的 shared/routed 混合不是裁剪计算；共享正分数升高时只在其他分数固定下递减 routed 总质量。没有同一模型与公共等预算对照把质量独立归因为该 router；作者效率曲线部分 checkpoint 不同且各自 harness/effort/SLO 不齐，不采用总吞吐和 benchmark 排名。联合稿的 ShortConv/相对位置 bias 与 mixed-state serving 是同家族的 day-0 执行外缘，不宣称部署兼容所有 CUDA/ROCm；与此前 SGLang post1 不是同一发布。Ch21 实写和非写入者实读见[回执](./_sources/RESEARCH.md#books-写后读回)。

### [prime-rl v0.7.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.7.0)

发行 Release 的 Verifiers V1、Breaking Changes 段把旧裸环境 ID 的 legacy bridge 与 taskset/harness 及 renderer 的 V1 入口分开，并把 env 的 equal-weight 默认和 user step 与 policy version 的编号分开。Trainer memory-saving option 改默认、`fused_lm_head_token_chunk_size` 不再接 `auto`（[#2890](https://github.com/PrimeIntellect-ai/prime-rl/pull/2890.patch)）。并发 runs 与 CPU offload 有具体兼容约束。实际依赖、router dtype、weight broadcast 的配置变更是部署成本，不取 release 自称容量和速度；[W28 作者研究](../2026-W28/README.md#4-证据与知识整合) 已负责按环境算法与 reduction 的主要命题，本次不将该机制计成第二份。

### [vLLM v0.25.0 与 v0.25.1](https://github.com/vllm-project/vllm/releases/tag/v0.25.0)

0.25.0 own UTC 07-11T20:06:44Z，即北京 07-12。Release Highlights 的 PagedAttention 指 legacy attention implementation；block table/paging 仍由 V1 中状态管理提供，不能说引擎不再分页，MRv2 的 default 也仅该通告的 dense 条件。0.25.1 为北京 07-14，修复 [#48330](https://github.com/vllm-project/vllm/pull/48330) 的 residual allreduce→add→RMSNorm→static quant rewrite：BF16 residual 与 FP32 effective norm weight 不再走完整混合不兼容融合，同 dtype 保留，支持情形可用 allreduce+norm 后独立量化；还将无 FFmpeg 的 TorchCodec 失败从 import 移到真正用时。发行/回归代码证据不证明在本机实测，也不将不同配置的 vLLM 与 Transformers backend 速度当等价。

### [SGLang v0.5.15.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.15.post1)

[#30842](https://github.com/sgl-project/sglang/pull/30842) 是 07-11 NPU regression 分支的回退，不是已发 v0.5.15 撤掉；EXACT post1 列 [#30839](https://github.com/sgl-project/sglang/pull/30839) 的 PD 修复（[#31083](https://github.com/sgl-project/sglang/pull/31083) release branch cherry-pick）与另一个 CP 修复。PD `output_dsa_topk_indices` 同 schema：Prefill 跟 request 保存种子，Decode 取合法当前种子；wire/unit 测对 None/全 sentinel 不拼该批种子，缺失时 step0 重算、不是跳过 target verify。没有新线上实测，且初稿端到端测试在同 PR 07/14 patch 删除，不能引为已通过； post1 同时 [#31001](https://github.com/sgl-project/sglang/pull/31001.patch) 有特定 FP4 长输入 router NaN 保护，两项不共同证明所有量化、graph replay/CP 或平台兼容。Ch55 实际写入与非写入者回读见[回执](./_sources/RESEARCH.md#books-写后读回)。

### [KServe v0.18.1](https://github.com/kserve/kserve/releases/tag/v0.18.1)

[回补 #5811](https://github.com/kserve/kserve/pull/5811) 指明旧 `lookup` 存在即跳过会使本 Helm release 的 ClusterStorageContainer CRD 在升级中被删除；改为不同 release 持有才跳过，另一修正为模板嵌套分支兼容。只绑定该历史 chart 与对应 release 元数据，不把所有 CRD 升级、历史对象迁移/恢复或从 0.19 回滚说成有验证；这不是 RC0 的路由设计。

### [KServe v0.20.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.20.0-rc0)

[#5579](https://github.com/kserve/kserve/pull/5579) 使用 annotation gate，模型名（含 LoRA）作为 status 观察，路由规则在 HTTPRoute 构造时处理而不悄悄传播 gate 给 Pod。[#5691](https://github.com/kserve/kserve/pull/5691) 让 InferencePool readiness 只看当前 HTTPRoute 所指 Gateway，旧 parent 未收敛不应替当前 controller 投否决票。精确发行还注明 GIE v1.5.0 的 v1alpha2 shim 和 llm-d routing CRD 迁移，不由 RC 宣称 GA 或所有 ingress 都可用，亦不根据依赖更新推测额外安全结论。

### [Transformers v5.14.0 与 v5.14.1](https://github.com/huggingface/transformers/releases/tag/v5.14.0)

5.14.0 和 [5.14.1](https://github.com/huggingface/transformers/releases/tag/v5.14.1) own 北京均 07-16；前者 [#47198](https://github.com/huggingface/transformers/pull/47198) 变更 GPTNeoX 权重键和 GPTBigCode attention backend 资格，后者 [#47359](https://github.com/huggingface/transformers/pull/47359.patch) 在无 padding 的 causal SDPA prefill 裁对 position_bias 的 KV 维；[#47361](https://github.com/huggingface/transformers/pull/47361.patch) 修 EncoderDecoderCache 的 assisted 解码状态，另 #47323 多设备 DeepGEMM 整理。只接受按模型、路径和 shape 的版本兼容事实，无作者端到端速度比较/本机回归，不能与 vLLM 同编号 PR 混用。

### [TensorRT-LLM v1.3.0rc21](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc21)

[#15767](https://github.com/NVIDIA/TensorRT-LLM/pull/15767.patch) 的 Migration Guide 指定 `LLM(backend="tensorrt")` 不再是合法入口、无需旧 checkpoint conversion/build，PyTorch 是该 RC 唯一 execution backend（由它构造的 AutoDeploy 继续可用）；保留旧概念文档不是保留旧 engine，移除特定 Triton 后端也不等 PD/Triton kernel language 消失。[#15098](https://github.com/NVIDIA/TensorRT-LLM/pull/15098.patch) 的 non-greedy dynamic-tree target-only 校正查候选 sibling 时用剩余 target mass；全拒才从对应 residual 抽样，纯 greedy 不走此分支。按 exact patch 的接口与回归讨论 correctness，不宣称在任意 sampling/量化、全动态 tree、任意 cache/hardware 都有分布证明或无挂起。

### [JAX v0.11.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.11.0)

[发行和官方 changelog](https://docs.jax.dev/en/latest/changelog.html)的 Breaking changes 以 NumPy 行为对齐说明 `empty/empty_like` 语义变化；闭合证据是版本公开合同，不是观察到特定设备上会出现哪些 bytes。必须复核 read-before-write 及 Python/NumPy/SciPy 最低版本预算；`custom_remat` 只是该版新增入口，不能把后续文档的删除/替代倒填本周，也不作编译性能比较。

### [FlashInfer v0.6.15](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.15)

[#3745](https://github.com/flashinfer-ai/flashinfer/pull/3745.patch) 在 TRTLLM 与 MNNVL allreduce workspace 的 prepare 按 barrier 拆物理、保留预留 VA；restore 建立 backing 和通信关系，完成同步后才可 replay。原 patch 对 torch symmetric memory backing 明确不支持该序列，含重复成功 prepare/restore 与多进程案例；未本地运行 GPU，不将其视为无条件恢复、旧数据完整或 CUDA graph 跨进程持久化。该 release 的默认 MoE-EP 明示 CUDA13+、dispatch→per-expert GEMM→combine 的职责，但不据其推出 NCCL 上游新发行。

### [Ray 2.56.1](https://github.com/ray-project/ray/releases/tag/ray-2.56.1)

[#64488](https://github.com/ray-project/ray/pull/64488) 给 direct streaming 归一 body 到 router 所读的请求形状，无可提取键时返回普通路由，而非为 prefix affinity 伪造键；它结合 direct streaming 与 HAProxy 相关的特定路径，既不证明新 affinity 策略，也不外推性能或所有直连模式稳定。只复核旧档 Record Only 的实质正确性与 UTC 对应北京 07-18，v2.56.0 placement/其他 Ray Data 修复不重审。

OSDI 以下同属 07-13 的正式论文集，不把会议实验同此前预印本或其他 benchmark 合并；具体原版证据、原分工与排除见 [OSDI 窗口记录](./_sources/OSDI26.md)。

### [Strata: Hierarchical Context Caching for Long Context Language Model Serving](https://www.usenix.org/conference/osdi26/presentation/xie-zhiqiang)

碎片化 KV 传输和同前缀延迟命中阻塞 prefill → GPU 侧搬运改变 host/GPU 布局耦合，并让未就绪命中参与批次调度。[精确方法、对照及反侧](./_sources/OSDI26.md#xie-zhiqiang)。仅报告：分层缓存的 SGLang 实验，非任意介质收益。

### [ECHO: Efficient KV Cache Offloading with Lossless Prefetching for Serving Native Sparse Attention LLMs](https://www.usenix.org/conference/osdi26/presentation/liu-guangda)

稀疏注意力减少实际访问但 HBM 的 KV 容量仍限并发 → CUDA Graph 内 cache 管理加候选页预测，真实选页仍由原索引决定。[精确方法、对照及反侧](./_sources/OSDI26.md#liu-guangda)。仅报告：预测只用于搬运，不替 sparse indexer 决定读集。

### [DirectKV: No Buffer, No Bottleneck](https://www.usenix.org/conference/osdi26/presentation/luo)

用完整 GPU staging 搬 host KV 会重复占 HBM 和内存交通 → kernel 直读 CPU memory，将一次有显式 staging 的传输改为运算内消费。[精确方法、对照及反侧](./_sources/OSDI26.md#luo)。仅报告：直读取决于互连与数据通路。

### [Prism: Cost-Efficient Multi-LLM Serving via GPU Memory Ballooning](https://www.usenix.org/conference/osdi26/presentation/yu-shan)

静态模型分区不能跟踪一组模型的关联突发 → KV ballooning 把 GPU memory 回收与在线放置/请求仲裁协同。[精确方法、对照及反侧](./_sources/OSDI26.md#yu-shan)。仅报告：多模型共享的作者 trace 负载，未验证通用抢占 SLA。

### [Tessera: A Holistic Pipeline Parallelism Framework for Trillion-Parameter Heterogeneous MoE Training](https://www.usenix.org/conference/osdi26/presentation/hu-weifang)

仅按串行层耗时切 PP 会错估异构 MoE stage → 分区与 overlap 调度共同优化，运行时把可移动工作塞入真实泡沫。[精确方法、对照及反侧](./_sources/OSDI26.md#hu-weifang)。仅报告：在所示模型与拓扑中估算重叠后的 stage 成本。

### [Hetu v2: Hierarchical and Heterogeneous SPMD](https://www.usenix.org/conference/osdi26/presentation/li-haoyang)

普通 SPMD 对称划分不表达异构设备与变长输入 → HSPMD 允许分层非对称 shard，并让通信解析和算子特化分层。[精确方法、对照及反侧](./_sources/OSDI26.md#li-haoyang)。仅报告：一种不对称 shard 编译分支，非自动支持任意异构图。

### [Teaching the Old Dog New Tricks: Efficient Data Pipelines for Large-Scale LLM Pre-Training](https://www.usenix.org/conference/osdi26/presentation/chen-luofan)

训练数据带宽瓶颈分布在 checkpoint 远程评估、启动热点加载与多模态转换 → 分别预复制、预测热点与把转换交给存储侧 CPU。[精确方法、对照及反侧](./_sources/OSDI26.md#chen-luofan)。仅报告：生产数据路径诊断＋对应部署，效果不跨存储体系直接外推。

### [SPEX: Breaking the Reward Barrier in Tree-of-Thought Reasoning](https://www.usenix.org/conference/osdi26/presentation/zhong)

树搜索每轮都等 reward 才展开 → 在 reward 返回前先做受预算的分支推测，再按评分/预算决定是否继续。[精确方法、对照及反侧](./_sources/OSDI26.md#zhong)。仅报告：搜索重叠不等随机 token 分布保证。

### [Murakkab: Resource-Efficient Agentic Workflow Orchestration in Cloud Platforms](https://www.usenix.org/conference/osdi26/presentation/chaudhry)

imperative workflow 将模型、硬件与逻辑耦死 → 声明式组件/候选执行配置与约束分离，运行时依据负载切换配置。[精确方法、对照及反侧](./_sources/OSDI26.md#chaudhry)。仅报告：受限 workflow profile 和资源条件，不是通用 Agent 控制面替代。

### [ECO: An AI-Driven Code Efficiency Optimizer for Warehouse Scale Computers](https://www.usenix.org/conference/osdi26/presentation/lin-hannah)

全仓生成优化补丁太广也难验证 → 用持续 profile 先定位，再按 anti-pattern 索引生成，最后过测试、审核和上线监测。[精确方法、对照及反侧](./_sources/OSDI26.md#lin-hannah)。仅报告：受限生产资格链，不据此批准自动改写任意服务。

### [StriaTrace: Efficient Tracing and Diagnosis for Online LLM Inference](https://www.usenix.org/conference/osdi26/presentation/wu-haonan)

始终采满所有 GPU 事件成本高而粗 trace 漏短时异常 → 正常阶段跟关键同步/路径，异常时升级细化并保具体设备因果证据。[精确方法、对照及反侧](./_sources/OSDI26.md#wu-haonan)。仅报告：生产样本中的分级诊断与开销边界。

### [WEAVE: Efficient Co-Scheduling for Disaggregated RL Post-Training](https://www.usenix.org/conference/osdi26/presentation/wu-tianyuan)

保持每个 RL job on-policy 同步也可填另一 job 的 rollout/trainer 时间空洞 → co-execution group 限定拓扑域与组内相位相容性。[精确方法、对照及反侧](./_sources/OSDI26.md#wu-tianyuan)。仅报告：分集群同步 RL 的调度评估，不代表通用异步方法。

### [DynaRL: Flexible and Dynamic Scheduling of Large-Scale Reinforcement Learning Training](https://www.usenix.org/conference/osdi26/presentation/wang-yuanqing)

trace 的瓶颈在 rollout、训练与工具阶段间移动 → hypergraph 控制面可迁移资源并按上下文重新路由工作。[精确方法、对照及反侧](./_sources/OSDI26.md#wang-yuanqing)。仅报告：固定 H100 网络下的执行方案，非学习目标改变。

### [SEER: Online Context Learning for Fast Synchronous LLM Reinforcement Learning](https://www.usenix.org/conference/osdi26/presentation/qin)

复制同 prompt 的 rollout 可借相似输出长度/模式降低尾部 → 切 rollout 工作、按上下文排队与分组投机协同，不直接放宽策略版本。[精确方法、对照及反侧](./_sources/OSDI26.md#qin)。仅报告：同 prompt 家族可预测性与严格同步负载有限。

### [Achieving Cloud-Grade SLOs for Local MoE Inference through CPU–GPU Hybrid Design](https://www.usenix.org/conference/osdi26/presentation/wang-wenxin)

本地 MoE 不必只缩小模型才控制 TTFT/TPOT → stream-load prefill、CPU 专家协作、GPU decode/多请求配比共同测试。[精确方法、对照及反侧](./_sources/OSDI26.md#wang-wenxin)。仅报告：面向双路 CPU 和 1–2 张消费卡的预设 SLO。

### [UEP: Portable Expert-Parallel Communication](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-uep)

GPU-initiated RDMA 绑 NIC 控制接口 → CPU proxy 提交小 routing descriptors，而真正的 token 数据仍可直接 RDMA。[精确方法、对照及反侧](./_sources/OSDI26.md#mao-ziming-uep)。仅报告：对具体 GPU/NIC 的通信实现，非无需校准的可移植性。

### [UCCL-Tran: Extensible Software Transport for GPU Networking](https://www.usenix.org/conference/osdi26/presentation/zhou-yang)

固定 NIC transport 遇单路径碰撞难调整 → 由 CPU 软件控制平面选择可用路径，设备仍保直接数据传输。[精确方法、对照及反侧](./_sources/OSDI26.md#zhou-yang)。仅报告：指定网络栈的多路与扩展性对照。

### [Quota Marketplace: Dynamic Pricing for Efficient Allocation of ML Training Resources](https://www.usenix.org/conference/osdi26/presentation/sivan)

相同 chip-hour 对租户未必同值 → 租户预算与随供需变化的价格替代所有时段同价的配额。[精确方法、对照及反侧](./_sources/OSDI26.md#sivan)。仅报告：内部预算/租户配置及模型假设，非普遍公平定理。

### [SDCs in the Wild: Characterizing and Diagnosing SDC-Defective GPUs in Production LLM Training](https://www.usenix.org/conference/osdi26/presentation/zheng)

通用 stress test 会漏真实训练中的 data-dependent SDC → 同输入确定性重放，比对分组后才对可疑设备定位。[精确方法、对照及反侧](./_sources/OSDI26.md#zheng)。仅报告：生产样本与定位协议，非普遍硬件失效率。

### [AEGIS: Safeguarding LLM Training at Scale with Online SDC Detection](https://www.usenix.org/conference/osdi26/presentation/lei)

低开销在线信号不能独自确认损坏 → 低价 cSensor 提升触发范围，cVerifier 再核潜在损坏的确定性证据。[精确方法、对照及反侧](./_sources/OSDI26.md#lei)。仅报告：在线监测与复核的有限范围。

### [OpGuard: Bitwise Alignment for Production LLM Training Debugging](https://www.usenix.org/conference/osdi26/presentation/zhou-ziming)

只看 loss 偏差难定位第一个错误位置 → preflight 找稳定边界、边界 fingerprint 与可容忍调度变化的对齐共同缩小范围。[精确方法、对照及反侧](./_sources/OSDI26.md#zhou-ziming)。仅报告：取证与排除的受限训练调试对照。

### [Umap: Revisiting Memory-Mapped I/O on Distributed File Systems](https://www.usenix.org/conference/osdi26/presentation/he-yongchao)

mmap 的页粒度网络 I/O 与 deferred flush 在 DFS 裸用效率差 → 独立用户态 runtime 以聚合 I/O 和一致管理绕过按页远程读写成本。[精确方法、对照及反侧](./_sources/OSDI26.md#he-yongchao)。仅报告：DFS 下的矩阵访问与模型装载实测，非训练计算提速法。

### [CoPilotIO: CPU as a Co-Pilot for GPU I/O to Free GPU Compute](https://www.usenix.org/conference/osdi26/presentation/chen-guanyi)

GPU 负责发 I/O，轮询若都占 GPU 会挤算力 → CPU 接手完成检查、设备按通知继续，不把低延迟需求等同全程自旋。[精确方法、对照及反侧](./_sources/OSDI26.md#chen-guanyi)。仅报告：A100/H800 设备的 I/O 原语，非完整 LLM 性能测量。

### [Helmsman: Clustering-Based ANNS at Scale on Flash](https://www.usenix.org/conference/osdi26/presentation/huang-yuchen)

全内存 HNSW 带来的容量账难扩 → 聚类式 SSD 索引联合 I/O、裁剪与构建路径，验相同召回预算下的相容性。[精确方法、对照及反侧](./_sources/OSDI26.md#huang-yuchen)。仅报告：RedRAG 与检索负载的持久索引证据，非迁移所有推荐方法。

### [EcoServe: Efficient LLM Serving on Commodity GPU Clusters](https://www.usenix.org/conference/osdi26/presentation/du)

低带宽硬件既受同实例 P/D 干扰也付不起完全分离 → PaDG 用较少跨实例数据实现有条件的协作与弹性扩缩。[精确方法、对照及反侧](./_sources/OSDI26.md#du)。仅报告：commodity fabric 的部分分离边界，不代替全量 PD 配置。

### [Revisiting Pipeline Parallelism for LLM Serving](https://www.usenix.org/conference/osdi26/presentation/hwang)

在线 PP 的 stage 空泡不是固定层均衡可以单独消除 → 动态 prefill chunk 与基于预测延迟的 rebalance 协同。[精确方法、对照及反侧](./_sources/OSDI26.md#hwang)。仅报告：四卡 PCIe 拆 PP 可行性的有限对照。

### [OpenTela: Unifying Decentralized Computing Resources for Heterogeneous LLM Serving](https://www.usenix.org/conference/osdi26/presentation/yao)

HPC 域无 K8s 服务控制面 → user-space overlay 用分布式 discovery、跨域选择与调度承载既有模型服务。[精确方法、对照及反侧](./_sources/OSDI26.md#yao)。仅报告：可信成员范围与科研部署 trace，不授权公网任意节点。

### [Kairox: Adaptive GPU-CPU Hybrid LLM Inference via Online Neuron Balancing](https://www.usenix.org/conference/osdi26/presentation/jiang-yapeng)

离线 hot-neuron placement 在请求漂移时过时 → 对在线共激活进行 locality-aware 分组与 placement，算上 CPU/GPU 和移动费。[精确方法、对照及反侧](./_sources/OSDI26.md#jiang-yapeng)。仅报告：受 GPU/CPU 型号、PCIe 和模型激活分布制约。

### [ADAngel: Accelerating Arbitrary-Precision Quantized LLMs with Adaptive Computing Mapping](https://www.usenix.org/conference/osdi26/presentation/liu-yao)

不同比特宽度和矩阵形状让同一种拆位 kernel 效率不稳 → 按任务选择混合精度乘法策略。[精确方法、对照及反侧](./_sources/OSDI26.md#liu-yao)。仅报告：边缘设备的精度 × shape 策略库，不是量化质量授权。

### [TileLoom: Automatic Dataflow Planning for Tile-Based Languages on Spatial Dataflow Accelerators](https://www.usenix.org/conference/osdi26/presentation/li-wei)

只按 tile executor 选位置会漏显式 on-chip traffic 和数据复用 → compiler 在 space、time、hardware 模型约束下联合划分。[精确方法、对照及反侧](./_sources/OSDI26.md#li-wei)。仅报告：显式数据流加速器实测，不将十芯片拓扑推到其他 GPU。

### [MPK: A Compiler and Runtime for Mega-Kernelizing Tensor Programs](https://www.usenix.org/conference/osdi26/presentation/cheng)

operator-per-kernel 难表达细粒跨 op 和 cross GPU 重叠 → SM-level 依赖图加持久 event-driven kernel runtime。[精确方法、对照及反侧](./_sources/OSDI26.md#cheng)。仅报告：实测 mega-kernel 分工，不能以减少 launch 数单独保证效果。

### [GraCE: Unlocking CUDA Graphs with Compiler Support for ML Workloads](https://www.usenix.org/conference/osdi26/presentation/ghosh)

CUDA Graph 绕开 launch 却有参数复制与不可 capture 边界 → 编译变换扩大资格、参数间接引用及成本选择避免盲抓全图。[精确方法、对照及反侧](./_sources/OSDI26.md#ghosh)。仅报告：有条件的 compiler 变换，不是所有动态图均可 capture。

### [TrainMover: An Interruption-Resilient Runtime for ML Training](https://www.usenix.org/conference/osdi26/presentation/lao)

故障/迁移重启重复做和真实通信无关的初始化 → sandbox shadow iteration 预热，再按 delta 建组并激活 standby。[精确方法、对照及反侧](./_sources/OSDI26.md#lao)。仅报告：训练 warm-up/通信组建立与中断场景证据，非任意恢复 SLA。

### [MoonBright: GPU Memory Allocator with Device-Side Page Table Materialization and Deferred TLB Coherence](https://www.usenix.org/conference/osdi26/presentation/zhang-yangyu)

主机串行修改映射/刷新 TLB 的固定代价高 → host 验证保留，device 构建页表，重新给新 VA 避免旧同址 TLB 命中。[精确方法、对照及反侧](./_sources/OSDI26.md#zhang-yangyu)。仅报告：所测 CUDA/ROCm 设备的地址范围与安全复用约束。

### [Heterogeneity at Hyperscale: Characterization and Scheduling of Large Production AI Clusters at Alibaba](https://www.usenix.org/conference/osdi26/presentation/li-suyi)

GPU 有空闲并不等于 job 可接纳 → 跟踪 CPU/任务需求、跨节点碎片与网络地缘，而非只数空闲卡。[精确方法、对照及反侧](./_sources/OSDI26.md#li-suyi)。仅报告：一套实际集群 trace、碎片归因与模拟/部署分账。

### [Sereno: Taming Memory Bandwidth Contention in Mobile LLM Inference](https://www.usenix.org/conference/osdi26/presentation/xin)

后台 NPU LLM 可抢内存优先权并破坏前台帧时限 → 以内生竞争信号控制弹性投机和带宽节奏。[精确方法、对照及反侧](./_sources/OSDI26.md#xin)。仅报告：手机 SoC QoS 实验，非桌面/GPU general throughput。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、生产保证或无遗漏判断；只按各自条件定点重开：

- [七日报 §5](./_sources/RESEARCH.md#七个日窗)分别保留 Google Research／Meta 独立论文历史清单、MiniMax 迁站前 Agent Tech Blog、混元 Research 历史片，以及 exact arXiv 公告／更早正文／证据争议。只接受相应历史官方日期清单或具名原文原日期；混元及已停止 OpenReview 项须满足明确合法恢复条件。本周不重搜整个日频组，也不扩大同事件的采用边界。
- [Physical Intelligence](https://www.pi.website/) 与 Reflection [Newsroom](https://reflection.ai/news) 延续停止，不尝试访问、代理或委派；同时隔离 [Ai2 Papers](https://allenai.org/papers) 的历史逐日目录、[Recursive Recent Stories](https://www.recursive.com/) 缺少可夹日期的旧切片。合法开放的当周官方目录或相关正文及首公开日到达时，只重开该项；当前可读 Blog 不代受限／缺失目录。
- [Mind Lab](https://macaron.im/mindlab) 的 UI4A 与 Efficient LLM Agents with REPL Harnesses 是具名准入线索；官方现有卡只说明主题与显示日，对应历史作者详情路径返回 404。需可公开核的原始正文或确切作者发布（公开日期、方法、对照），方可确定本窗资格和是否改变设计；不以 08 月后同项目论文代 07 月卡、不评分。
- 旧档四个“blocked”的当代处置见[归属和证据差额](./_sources/RESEARCH.md#归属和证据差额)；三个沿原日报已读结果，一个 AI for Science 仍暂缓。既有日期和旧评分一律未改。旧档域内 K3 后出技术报告以及 07-21 之后的发行均非本窗新增，保原真实归属，不阻塞本窗。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch21、Ch55 写后复核：`w29_recover`（非书稿写入者）。

结论：通过

核七份日报复用与 29 个周频、按需触发、旧 38 行和 47 个当窗处置。比较 OSDI 两层入口：目录的 137 个链接不是候选分母；50 个定点题摘中，36 个有本项目原版机制，11 个与已验早稿同核不重评，三个在分母前关闭。逐项查看保留命题及其按篇原证定位；独立抽核 Strata 的 delay hit、Murakkab 的执行配置、Tessera 的 pipeline 估价、Helmsman 的适用工作负载与 CoPilotIO 的合成边界，确认三种 SDC 证据不拼接。未系统重读全文或无关会场，不将正式论文集的批次日期改写成全球首发。

发行复核区分 vLLM 逻辑分页与旧 kernel、KServe CRD 保存与当前路由状态、JAX 初始化与回归测试。Ch21 的 shared 不占 top-k 但参与归一化、Ch55 的种子单独校验/回退均实写经非写入者读回；后者是同家族的重要修订，不重复评分，不引用已删除的初稿 E2E 测试为证。§5 的外部缺口按项隔离。V3、候选与证据对应、本地链接与空白检查通过，机器不替代语义复核。
