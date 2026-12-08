# Weekly Research — 2025-W12

**规范：** V3
**窗口：** 2025-03-16 ～ 2025-03-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:36:37+08:00

## 1. 结论

本周的版本差额集中在**声明的资源约束有没有在实际执行中生效**。vLLM v0.8.1 修复多模态预处理缓存的张量计量，不是 v0.8.0 已审的 KV 读资格；Transformers v4.50.0 将支持 TP 的参数拆分提前到装载过程；Ray 2.44.0 明确解码后的张量设备，不承诺传输链路因此改变。MCP Python SDK 1.5.0 只改本地 stdio 环境合并和 SSE 宿主接口等实现，不是协议升级。Kueue 把抢占释放的资源按实际拓扑域计入可放置性；Dynamo v0.1.0 将跨池路由与传输连起来，但不能将未来 Planner 计为当期实现。

七份 V3 Daily 已核窗口与独立验收，直接复用，不与 Weekly 候选相加。**本轮验收 11 个新处理家族**：5 个版本/SDK、Dynamo、METR、4 个定点恢复的精确 v1。vLLM、Transformers、Kueue 各有一处书稿通过实际写后复核；Dynamo、METR 等已有机制覆盖，其余限定为报告。原草稿的准入校准顺序已记录，按独立反馈重新审过受影响的证据后才验收。

## 2. 来源覆盖

日级只查[七份实际原件及逐日停点](_sources/DISCOVERY.md#日级复用与停点)。独立签收按 [03-17](../../03/17/README.md#6-复核)、[03-18](../../03/18/README.md#6-复核)、[03-19](../../03/19/README.md#6-复核)、[03-20](../../03/20/README.md#6-复核)、[03-21](../../03/21/README.md#6-复核)、[03-22](../../03/22/README.md#6-复核)、[03-23](../../03/23/README.md#6-复核)分别复用。周级逐源入口、分页或停止位置、原字段与代表排除保存于[发现记录](_sources/DISCOVERY.md#每周主源实际入口与停止位置)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报 Research、News RSS 原件；窗尾 RSS 与研究原档夹窗 | 已检查 | 限原档／RSS 实见切片 |
| SRC-ANTHROPIC | 七日报 Research 与 News；Web Search、Frontier Red Team／Think Tool 定点复用 | 已检查 | 03-22 Research 逐条日索引、两个具名归属问题见 §5 |
| SRC-GOOGLE-AI | 七日报 DeepMind 与 Google Research 双入口；定点核旧稿 private prediction 更早正文 | 已检查 | Google Pubs 若干日缺有日期的历史全切片，不能以 Blog 替代 |
| SRC-META-AI | 七日报 FAIR Publications 停点、实读历史 Blog，含 reWordBench 实证 | 已检查 | FAIR 逐日历史范围不完整 |
| SRC-QWEN | 七日报 Blog p3 03-06／03-24 夹窗，Omni 单独窗外 | 已检查 | 仅所查官方博客，不签组织仓史 |
| SRC-DEEPSEEK | 七日报可读 API/Research 记录，限窗口及具名发布 | 受阻 | 03-18 Research 429 不重试，API 夹窗不替 Research |
| SRC-MOONSHOT | 七日报 Kimi Blog 03-03／04-07、发布日志、具名官仓记录 | 已检查 | 官仓旧清单未恢复，限已见入口 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不查任何注册入口或替代来源 | 受阻 | 仅用户可恢复，不请求本轮材料 |
| SRC-ZAI | 七日报官方 Research、版本及可读官仓的近窗切片 | 受阻 | 缺有日期的历史技术目录或具名正文 |
| SRC-BYTEDANCE-SEED | 七日报历史 Research 和 2025 论文 API；ID 216／243、FlexWorld 以及旧稿 TokenBridge 定点核 | 已检查 | 216 当期未固定 v2；仓 release 旧范围不可推完备 |
| SRC-BAIDU-ERNIE | 复用 03-16 4.5／X1 通稿、千帆原表，排除以 06-30 替早稿 | 受阻 | 具名发布已核；其余日的历史技术目录仍待原件 |
| SRC-XIAOMI-MIMO | 七日报首代项目官件和季报窗口 | 不适用 | 登记的 MiMo 研究来源 04 月才启用，不外推其他团队 |
| SRC-MINIMAX | 七日报 English/中文 Research 与可读 News，04-02 Speech-02 不回填 | 受阻 | 缺期限内 Research／Agent 技术目录原件 |
| SRC-ARXIV | 七日报主题与官方公告停点，另以[具名 DOI 联合界](_sources/DISCOVERY.md#旧稿具名补查与日期恢复)复核五旧稿及 METR | 已检查 | 不用 Catchup；具名早稿日期/版本限制见 §5，不称全站无遗漏 |
| SRC-MISTRAL | News 03-06→03-17→04-09，同窗 Small 3.1 的作者说明和型号日期 | 已检查 | 没有能隔离本轮视觉/长度机制的比较 |
| SRC-AI2 | Papers 身份、Research 历史页 03-13／03-26 与当月 Newsletter | 已检查 | 只签实见技术选录，月份不证明单日 |
| SRC-BLACK-FOREST-LABS | Research 最新可见回溯至 05-29；Blog 与官方域近窗日期窄查 | 已检查 | 当前可见索引不能证明已移除历史项 |
| SRC-PHYSICAL-INTELLIGENCE | 官方时间线 Teaching Robots 02-26 至 π0.5 04-22 | 已检查 | 无当窗条目 |
| SRC-WORLD-LABS | Research、News 2024-12-02／2025-09-16 可见相邻段 | 已检查 | 无当窗技术件 |
| SRC-SSI | Updates 中 2024-09-04／2025-07-03 相邻 | 已检查 | 无当窗技术件 |
| SRC-REFLECTION-AI | Blog、Newsroom 和 2025 年 3 月具名窄查 | 受阻 | 无可夹窗的同期目录；不以当前首屏证明历史无发布 |
| SRC-AMI-LABS | Updates 官方启动 2026-03-10 | 不适用 | 登记来源晚于窗口 |
| SRC-THINKING-MACHINES | Connectionism 最早可见技术文章 2025-09-10 | 不适用 | 登记技术刊物晚于窗口，不排组织成员早期个人工作 |
| SRC-PRIME-INTELLECT | Blog 02-28／04-15 邻接及近窗发布核查 | 已检查 | 未检出当窗新技术条 |
| SRC-SAKANA-AI | Blog 历史片段及 3 月官方域技术窄查 | 已检查 | 公司活动及范围外材料不当研究证据 |
| SRC-RECURSIVE | Recent Stories 和 Updates | 受阻 | 当前列表没有可夹窗当期原档 |
| SRC-MIND-LAB | 原入口跳转 Publications，读到现行目录尾 | 受阻 | 现有条目晚于窗口，不能认证当期完整目录 |
| SRC-SAND-AI | 官方仓 README MAGI-1 04-21 和 MagiAttention 04 月首发 | 不适用 | 登记两件均未公开；不外推成员其他来源 |
| SRC-EVERMIND | EverMind/EverCore 当前正文入口及具名日期查询 | 受阻 | 缺目标周有日期原件或夹窗目录 |
| SRC-METR | Research 定点到 03-19 及原始论文 v1，网页动态 TH1.1 不纳入 | 已检查 | 任务族与方法边界见 §4 |
| SRC-PYTORCH | GitHub 2.6.0／2.7.0；官方 GTC 与 SGLang 03-19 | 已检查 | 同周无稳定 release，生态公告不代新实现 |
| SRC-MEGATRON-LM | 核 0.11.0、0.12.0rc2、0.12.0 的官网 tag/稳定 release | 已检查 | 限已定位版本；tag 页提交时间不能补发行时间 |
| SRC-DEEPSPEED | 正式 0.16.4（02-20）与 0.16.5（北京 03-28）夹窗 | 已检查 | 无当窗稳定件 |
| SRC-VERL | 0.2 官方 release、后继 release 与 0.3.0.post0 包纪录 | 已检查 | 限具名发行；包日期不替必要正文 |
| SRC-VLLM | 正式 v0.8.0、v0.8.1 和后继 v0.8.2 | 已检查 | 0.8.0 日报已审；0.8.1 限相应正确性差额 |
| SRC-SGLANG | v0.4.4.post1／post2 tag 和 03-19 SGLang 生态公告 | 已检查 | 无已定位的同周 release；生态事件机制不足 |
| SRC-TRITON-LANGUAGE | kernel language 3.2.0／3.3.0 tag 和官方 RELEASE.md | 已检查 | 不纳入 Triton Inference Server |
| SRC-FLASHINFER | 正式 v0.2.3（03-11）至 v0.2.4（03-29） | 已检查 | 无同窗发布 |
| SRC-NCCL | 源码 2.26.2-1 北京 03-13 与后继分发边界 | 已检查 | Ray device 契约并非 NCCL 新版 |
| SRC-HF-TRANSFORMERS | v4.50.0 正式发行、模型单独 tag、TP/生成代码差分及后版隔离 | 已检查 | 只采确版支持的变化 |
| SRC-KSERVE | 0.15.0-rc1 及正式 0.15.0 夹窗 | 已检查 | 没有定位最终版前本窗另一次发布 |
| SRC-RAY | 正式 2.43.0、2.44.0、2.44.1，定位 exact device 路径 | 已检查 | 只审 beta 设备契约，不用厂商延迟替实测 |
| SRC-MCP | 协议 2024-11-05／2025-03-26 夹窗；Python SDK v1.5.0 另核 | 已检查 | 前述 SDK 差额不替代协议变更 |
| SRC-JAX | [v0.5.3](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.3)本周，核 negative-index/replacement | 已检查 | 普通选择，不采未给规模和测量的性能推断 |
| SRC-TENSORRT-LLM | 03-23 Daily 的 03/22 官仓说明，v0.18.0 04-02 与 0.19 dev 分开 | 受阻 | 仅差同窗具名工件及改变技术/兼容判断的同期原件 |
| SRC-KUEUE | [v0.11.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.0)与 TAS 两 PR | 已检查 | 只采精确功能边界 |
| SRC-OPENREVIEW | 复用日报具名早稿与访问停点；ICLR 官方日历只判批次线索 | 受阻 | 个别根帖/修订公开日期未定；无重试或扩大扫描 |
| SRC-MLSYS | 2025 正式会期与论文批次入口 | 未触发 | 无同窗具名会议正式发布触发 |
| SRC-USENIX | NSDI 2025 正式技术程序，核批次线索 | 未触发 | 未见应扫当窗正式论文批次 |
| SRC-MLCOMMONS | GTC 线索核 MLPerf Inference v5.0 结果为 04 月 | 已检查 | 不借后出结果支持本窗演示 |
| SRC-STANFORD-CRFM | METR 比较只定点核 HELM 公开定义 | 已检查 | 未发现须合并的同窗评估口径变更 |
| SRC-LM-EVAL-HARNESS | METR 及评估线索定点 v0.4.8 | 已检查 | 发行窗前，不复跑榜 |
| SRC-GATEWAY-INFERENCE | 由 Dynamo／KServe 定点核发行入口 | 已检查 | 没有同机制当期具名原件，不倒写后来 API |
| SRC-LLM-D | 由 Dynamo 的 Kubernetes 边界核官方项目 | 已检查 | 不借后期实现支持本周 |
| SRC-DEEPEP | vLLM/MoE 具名官仓线索核可归属版本 | 已检查 | 未定位本窗独立 release |
| SRC-DEEPGEMM | 同上，核 kernel 家族记录 | 已检查 | 不把后出能力给本周 |
| SRC-A2A | [04-09 首发](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)用于 MCP 兼容边界 | 已检查 | 明确窗外 |
| SRC-LLAMA-CPP | 无影响本周已入候选的具名发布触发 | 未触发 | 无 |
| SRC-TORCHTITAN | 无影响本周研究的具名 runtime 发布触发 | 未触发 | 无 |
| SRC-KUBEFLOW | KServe 本窗无对应训练工作负载集成的新事件 | 未触发 | 无 |
| 表外：[NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0) | GTC 初始正式 tag、发布计划与同期官文 | 已检查 | tag 有交付范围，不把文章中的未来 Planner 合并为当期实现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [RSD v1](https://arxiv.org/html/2503.13358v1) | 2025-03-18 | 用学生数据训练代理反向过程并与教师对齐，分开保真与感知；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部超分对照与质量轴，不改变已有少步生成的通用论证 |
| [NVIDIA Dynamo v0.1.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0) | 2025-03-18 | 本地引擎外独立 PD 池、KV 路由与状态运输相接；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-DYNAMO` [Ch52](../../../../books/part-05-inference-system/52-dynamo.md) 的首发与三路径边界 |
| [METR Time Horizon v1](https://arxiv.org/pdf/2503.14499v1) | 2025-03-19 | 用成功人类任务时长与指定成功率比较 Agent 能力，替代只报单一任务集平均；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#不确定性必须绑定覆盖假设而不是装饰性置信区间) 的阈值、分层重采样与拟合敏感性 |
| [vLLM v0.8.1](https://github.com/vllm-project/vllm/releases/tag/v0.8.1) | 2025-03-20 | 多模态预处理缓存按包装内张量有效大小计账，修复容量合同；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-VLLM` [Ch50 请求流](../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流)，独立 POST 通过 |
| [Kueue v0.11.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.0) | 2025-03-20 | 抢占候选的资源模拟释放与拓扑域可放置性接通；2 + 3 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 Workload Snapshot](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从-pod-placement-到-workload-snapshot)，独立 POST 通过 |
| [TULIP v1](https://arxiv.org/html/2503.15485v1) | 2025-03-20 | 用模态内视图和重建补语义对齐留下的感知盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在特定监督组合上的反侧，不重写现有视觉／语言消费者分别验收的论证 |
| [VideoRFSplat v1](https://arxiv.org/html/2503.15855v1) | 2025-03-21 | 分离 pose/video 两路时钟，使早清晰的生成 pose 成为图像侧条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部生成调度证据，不成为真实观测或世界状态写入机制 |
| [TokenBridge v1](https://arxiv.org/html/2503.16430v1) | 2025-03-21 | 后量化逐维离散，再在轻量 head 恢复通道依赖，拆开 codec 与生成代价；2 + 2 + 2 = 6 | 深入完成 | 仅报告：确版反例保留，不另外重写 Ch23 量化成本与 Ch24 的生成依赖分账 |
| [Ray 2.44.0](https://github.com/ray-project/ray/releases/tag/ray-2.44.0) | 2025-03-21 | 按源设备类型或显式目标重建，区分传输与放置；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确 Beta 版本的设备合同，不能移植为通用后端规则 |
| [MCP Python SDK v1.5.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.5.0) | 2025-03-21 | stdio 显式环境从替换改为叠加默认名单；1 + 2 + 2 = 5 | 深入完成 | 仅报告：SDK 的默认继承兼容边界，不改一般协议与权限职责 |
| [Transformers v4.50.0](https://github.com/huggingface/transformers/releases/tag/v4.50.0) | 2025-03-21 | 在装载路径中分片而非整模装载后再定 TP，区分启动峰值与稳态；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37 Checkpoint 与 Layout Conversion](../../../../books/part-04-training-system/37-tensor-parallel.md#checkpoint-与-layout-conversion)，独立 POST 通过 |

## 4. 证据与知识整合

### [RSD v1](https://arxiv.org/html/2503.13358v1)

原稿 §3 用学生生成的样本训练另一条 ResShift 作为代理，区分联合反向过程与逐时刻边缘对齐。Table 2 见 LPIPS 降而 PSNR 低于 15 步 teacher，App. F 仍有伪影；不能将完整损失收益归给单一蒸馏项，也不能把一步 NFE 当无损复原或端到端加速。[确版证据](_sources/EVIDENCE.md#四项旧稿已恢复的精确-v1)

### [NVIDIA Dynamo v0.1.0](https://github.com/ai-dynamo/dynamo/releases/tag/v0.1.0)

正式 tag 限 PD、KV-aware routing、系统内存 offload 与 NIXL；vLLM 具备发布说明的较完整组合，不给其他后端同等范围。早期 Planner/独立多级存储被列为后续。Ch52 已分别处理请求、状态和控制职责，也用两池排队与 KV 搬运抵消局部命中的算例交代旧聚合路径仍成立。[证据](_sources/EVIDENCE.md#dynamo-初次发布与-metr-原始度量)

### [METR Time Horizon v1](https://arxiv.org/pdf/2503.14499v1)

确版 §3–4、§6、§8.2 只支持在特定任务、成功的人类参照以及给定 Agent scaffold 上估计任务时长阈值，分层 bootstrap 不替曲线模型敏感性；结构化题集不能认证任意工作。Ch66 已写 50%/80% 交点、拟合与横轴估计误差分开，不再重复写。[证据](_sources/EVIDENCE.md#dynamo-初次发布与-metr-原始度量)

### [vLLM v0.8.1](https://github.com/vllm-project/vllm/releases/tag/v0.8.1)

[#15114](https://github.com/vllm-project/vllm/pull/15114)恢复对 result wrapper 下的载荷计量；精确 tag 的 LRU 按张量 `nbytes` 及其它叶子大小扣预算，原回归核 `currsize`，不能替实际 RSS/alias 中 storage 归属测量。这个缓存既不是已审 KV cache，也不是新 dtype/TPU 路径对所有请求都成立。[两版、测试、Ch50 逐字建议](_sources/EVIDENCE.md#vllm-v081预处理结果的容量记账)

### [Kueue v0.11.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.11.0)

[#4171](https://github.com/kubernetes-sigs/kueue/pull/4171.diff)与 [#4418](https://github.com/kubernetes-sigs/kueue/pull/4418.diff)让候选抢占在快照变更域占用后再求新任务放置；真驱逐和最终 Pod 落点另验。只看队列总 GPU 不足以证明同域 gang 可放，反过来也不从有可行快照批准已完成启动。[tag 与 Ch63 建议](_sources/EVIDENCE.md#kueue-v0110拓扑感知抢占与快照)

### [TULIP v1](https://arxiv.org/html/2503.15485v1)

Table 5 中模态内对比、重建与 GeCo 在视觉项的增量不等语言项同向改善。不同视图的生成和 recaption 都改变训练投入；不能给所有语义/感知指标一个统一排序或把整套模型收益归一个 loss。[精确证据与 Ch23 边界](_sources/EVIDENCE.md#四项旧稿已恢复的精确-v1)

### [VideoRFSplat v1](https://arxiv.org/html/2503.15855v1)

§4.1 的两路噪声时刻允许 pose 较早成为条件；Table 3 里较大偏移和 CFG 变化并非单调，同步 baseline 也不是不同模型主表。生成的相机不授真实观测写入权；这里取模型内部先把互相模糊的条件拆开一小步，不把文生渲染代理理解成几何全正确。[确版证据](_sources/EVIDENCE.md#四项旧稿已恢复的精确-v1)

### [TokenBridge v1](https://arxiv.org/html/2503.16430v1)

先训练连续 codec 后逐维量化，再用通道级 AR 补相关性；Table 2 中简单独立预测退步，扩大分组词表亦未解决。App. B 是单 token、batch=1 A100 对特定 100 步设置，不是全图服务收益。Ch23 的并列分组/符号费用与 Ch24 的有序条件生成已覆盖这两条设计判断；具体位置内 AR 与 Table 2 比较保留为报告反例。[确版证据与覆盖判断](_sources/EVIDENCE.md#四项旧稿已恢复的精确-v1)

### [Ray 2.44.0](https://github.com/ray-project/ray/releases/tag/ray-2.44.0)

共享内存路径从 v2.43.0 按接收 worker CUDA 设备推断落点，变为 v2.44.0 记录源设备类型并允许显式目标；CPU/NCCL 组合约束与 shared-memory staging 仍分别成立，不能把含 GPU device 的 API 理解为零拷贝或普遍 `<50 us`。[代码与边界](_sources/EVIDENCE.md#ray-2440接收设备不是传输路径)

### [MCP Python SDK v1.5.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.5.0)

[#327](https://github.com/modelcontextprotocol/python-sdk/pull/327.diff)把有显式 `env` 时的整份替换改为叠加默认名单，显式同名值可覆盖；不是无条件继承父环境。SSE ASGI 挂载（#312）不改变 wire protocol；3 月 26 日协议修订是窗外事件。[defensive-only 边界](_sources/EVIDENCE.md#mcp-python-sdk-150本地子进程环境兼容边界)

### [Transformers v4.50.0](https://github.com/huggingface/transformers/releases/tag/v4.50.0)

精确 v4.49.0 对 v4.50.0 装载调用顺序可见：有网格时逐参数交给 TP 分片路径，safetensors slice 有未量化前提；不能承诺聚合或转换峰值没有开销。另有跨 tokenizer sampling 的确版实现差额，但受可映射支持集和 `do_sample` 路由限定，Ch48 已写概率同事件及共同 token 限制，不重复写，不采 ANY model 的营销泛化。[两版、确版生成与 Ch37 逐字建议](_sources/EVIDENCE.md#transformers-v4500装载算出的-tp-布局何时落地)

### 日报复用：先问哪条路径拥有这份状态

缓存读资格参见 [03-20 Daily 的 v0.8.0 证据、Ch50 写后](../../03/_sources/daily-20250320/INDEPENDENT.md#0320-整日非作者终验)，其问题是一次请求要求的评分是否能够由已缓存状态提供；v0.8.1 则是另一个缓存的容量记账。分布式执行也分两层：Ray 的接收张量类型和 Dynamo 的目标 KV 真正可读都不能由“数据通道已选”推出来，不把机制混成一个 framework 选型。

训练方面，[03-18 Daily 的 AR video diffusion](../../03/18/README.md#4-证据与知识整合)讨论序列自产历史误差；VideoRFSplat 是同一次生成的 pose 和图像不同进度，既不是跨帧 error propagation 的解决效果，也不是世界状态校正。评估方面，[03-19 Daily reWordBench](../../03/_sources/daily-20250319/INDEPENDENT.md#rewordbench-实际写后复核)控制措辞引入的偏差；METR 控制和披露的是任务时长、难度支持与阈值的拟合。两个测量仪器不可以互相替代。

## 5. 缺口与下一步

**已关闭的可执行工作：** [后置校准后的作者定点再审](_sources/EVIDENCE.md#后置校准后的作者定点再审)保留真实顺序，原草稿未获得的早期校准不倒填。三处[实际 Books 写后](_sources/EVIDENCE.md#独立-post)及 11 项整周复核均已通过。TokenBridge 与 TULIP 保留报告，不新增书稿。

**本窗终态保留项：** 以下外部缺口不用于正面证据，不进入 Books，不支撑无遗漏断言。仅按各项指定原件和条件定点重开。

- 日级 Google Pubs／FAIR 及 03-22 Anthropic Research 的未覆盖部分、DeepSeek 03-18 429、Z.ai／ERNIE／MiniMax 未日期化目录，各在取得对应官方日索引或同窗具名原始稿时才定点重开；详见[逐日停点](_sources/DISCOVERY.md#日级复用与停点)。已暂停混元只按用户授权恢复，不列索取或替代路径。
- Seed FlexWorld、ID 216（v2）、DAPO 早发布、CAKE 早稿、Causal Abstractions／CSD、EPO v2、TokenSim artifact、Frontier Red Team、Think Tool 与 OpenReview 具名根帖，分别沿[日级原始保留](_sources/DISCOVERY.md#日级复用与停点)重开：只接受能够解释其既有具体时标、v2 归属／内容、附录处理、或同期严格同核版本的作者原件，不以相邻日的活跃、后出全文或当前链接推公开日。
- Reflection、Recursive、Mind Lab、EverMind：当前官网能读到的范围不能夹住对应日期；只有当期带时标的官方研究目录、等价 RSS 或具名作者正文可以重开对应源。TensorRT-LLM 仅需与本窗公开 wheel／容器 digest 或同版 commit 绑定、且能说明实质兼容或执行变化的 NVIDIA 原件；不能把 04-02 稳定版或 dev 包时标代替。

**窗外：** Judge Anything 为北京时间 03-25 公告（不是 03-21 提交日）；其它明显窗外项目保原归属，不另生成 Daily/Weekly。五份旧稿阻塞中四份现有精确 v1 HTML 可读，已取消本周对应原件请求；具体日期证据和隔离见[具名恢复表](_sources/DISCOVERY.md#旧稿具名补查与日期恢复)。

## 6. 复核

复核者：主协调（非 W12 原作者，也未写入此周三处 Books 正文）

结论：通过

核 7/7 份 Daily 路径、标题、前日窗口与独立签收；复核 §2 在当时档案上能证明的范围。11/11 个家族逐项核对确版、贡献、反证和 Books 处置。Kueue 的假设回收不是真驱逐；vLLM 记账不等 RSS；Transformers 的 slice 与设备网格、未量化条件绑定。其他候选分别复核了 Dynamo 首版/规划、METR 的分层采样、Ray 的设备身份与 transport、SDK 与 wire，以及四篇确版论文的对照与失效边界。日级重复、错窗、兼容修订及缺档有分层抽核；不以旧稿或其他周的版本代证。原草稿先于完整独立校准，验收的是作者随后按独立反馈定点再审后的版本，实录不反填。三处 Books 实际正文、相邻段和末注已独立回读通过；未做运行复现。V3 通过只证明结构与可判定一致性，§5 保留项不构成来源或证据通过。
