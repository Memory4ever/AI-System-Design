# Weekly Research — 2025-W10

**规范：** V3
**窗口：** 2025-03-02 ～ 2025-03-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:18:34+08:00

## 1. 结论

北京时间 03-09 汇编。七份 Daily 的窗口连续且已独立验收；本周仅增量审阅尚需处理的事件，不把七份候选数相加。完成独立复核的周级增量为 15 项（11 项标准、4 项深入）；旧条件不明的日期、保护项和历史目录缺口不计入候选。

两个系统差异值得保留。第一，平台支持某个接口不等于具体终端可按相同语义消费：KServe RC 的 embedding 分路、Gateway RC 的接纳/引用解析、lm-eval 的后端适配和 ORT 的 EP 分配分别改了不同的契约。第二，相同 token 预算不等价于相同决策输入：STORM 改的是视频信息进模型的形态，More Documents 改的是已有证据与干扰文本的组织。[Ch76 一段正文及一条末注](_sources/BOOKS_PROPOSAL.md#独立-post)已通过独立写后；其余逐项说明已有覆盖或仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日窗口、来源和独立记录](_sources/REUSE_AND_DATES.md)，只复用 Daily | 已检查 | 不外推未审表外发布 |
| SRC-ANTHROPIC | [七日 Daily](_sources/REUSE_AND_DATES.md) 的 Research/具名文章 | 已检查 | 以原发布切片为界 |
| SRC-GOOGLE-AI | [七日 Daily](_sources/REUSE_AND_DATES.md)；[03-08 来源日](../../03/09/README.md)的 Gemini Embedding API | 受阻 | Google Pubs 历史目录不全，API 不等后出论文；保护项不重开 |
| SRC-META-AI | [七日 Daily](_sources/REUSE_AND_DATES.md) 的 FAIR、博客切片 | 受阻 | 同期完整旧目录及 p6 挑战停点，见 §5 |
| SRC-QWEN | [七日 Daily](_sources/REUSE_AND_DATES.md)，Qwen 具名发布与仓库 | 已检查 | 只认报告范围内原始事件 |
| SRC-DEEPSEEK | [七日 Daily](_sources/REUSE_AND_DATES.md)，开源周、版本和 DeepEP #51 | 已检查 | 早发布与窗内纠错分开，不扫普通讨论 |
| SRC-MOONSHOT | [七日 Daily](_sources/REUSE_AND_DATES.md)，博客及具名仓库 diff | 已检查 | 角色顺序、一般修补不另记机制事件 |
| SRC-TENCENT-HUNYUAN | [七日原停点](_sources/REUSE_AND_DATES.md) | 受阻 | 来源暂停，不访问主站、仓库或镜像替代 |
| SRC-ZAI | [七日 Daily](_sources/REUSE_AND_DATES.md)，Research/发布切片 | 受阻 | 缺当期完整可读目录 |
| SRC-BYTEDANCE-SEED | [七日 Daily](_sources/REUSE_AND_DATES.md)，论文分页及具名早稿 | 受阻 | FlexPrefill/LLaVA-Critic/Babel 等版本权界沿原 §5 |
| SRC-BAIDU-ERNIE | [七日 Daily](_sources/REUSE_AND_DATES.md)，Blog/Repository | 受阻 | 缺当期目录；不记零 |
| SRC-XIAOMI-MIMO | [七日 Daily](_sources/REUSE_AND_DATES.md)，历史首发边界 | 不适用 | 原始项目公开面晚于本窗，沿日级边界 |
| SRC-MINIMAX | [七日 Daily](_sources/REUSE_AND_DATES.md)，公司博客与仓库切片 | 受阻 | 缺完整当期目录 |
| SRC-ARXIV | [七日 Daily 及旧稿具名差额](_sources/REUSE_AND_DATES.md)；重新定位指定 ID，不重抓日组，不用 Catchup | 受阻 | 独立保留早稿、两条跨窗日期与 cs.OS/PL 历史日页头缺口 |
| SRC-MISTRAL | [新闻日期片段](https://mistral.ai/news/?category=Solutions) 02-17 Saba → [03-04 workflow](https://mistral.ai/news/agentic-workflows-from-meetings-to-dev-tickets/) → 03-06 OCR → 03-17 Small 3.1 | 已检查 | workflow 原件是方案/案例，不支持新通用机制；OCR 内部与独立基准未公开 |
| SRC-AI2 | [Papers](https://allenai.org/papers?o=81) 2025 切片、[Research 82–90](https://allenai.org/research?o=81) 的 02-25 olmOCR → 03-13 OLMo 2 32B，另核 [ScholarQA 03-05 更新](https://allenai.org/blog/ai2-scholarqa) | 已检查 | Papers 是 selected work 而非日期完整导出；ScholarQA 发代码、扩库、换模型不证明流程是本周新设计 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 到最早列出的 05-29 Kontext；[官方博客](https://bfl.ai/blog) 定点 | 受阻 | 当前研究档最早项晚于本窗，不证 3 月无早稿 |
| SRC-PHYSICAL-INTELLIGENCE | [研究列表](https://www.pi.website/) 02-26 HiRobot 到 04-22 π0.5 的相邻段 | 已检查 | 无本窗具名首发；不外推未发布工作 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 2024-12-02 → 2025-09-16 的相邻公开条目 | 已检查 | 已列公开目录并非研发全史 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 到最早 2025-07-03，机构主页只定界 | 受阻 | 无同期技术档；不把同名 SSI-FM 当该机构证据 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) 与 03-07 CEO 公开访谈线索 | 受阻 | 当周机构介绍/路线无可核技术交付，不以首现补研究机制 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 Official launch | 不适用 | 本窗早于公开入口 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 至最早 09-10，再区分 02 月机构成立 | 已检查 | 2 月成立不等 3 月有技术原件 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 02-20 SYNTHETIC-1、02-28 公告 → 04-15 INTELLECT-2 | 已检查 | 不把 2 月材料在 3 月重新归期 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)、[03-03 原机构事后说明](https://sakana.ai/ai-cuda-engineer-post-mortem/)、03-04 业务成立 | 已检查 | 03-03 只作防御性基准证据，非成效；不复述评测绕过细节 |
| SRC-RECURSIVE | [Recent Stories](https://recursive.com/)、[2026-05-12 公司条款](https://recursive.com/legal/terms-of-use)及后出研究入口 | 受阻 | 未定位同期来源，现有晚期官方页面不能证明不存在早版 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications)、[Updates 尾部](https://www.mindlab.im/zh/updates) 2025-12-01 官方 Introducing | 不适用 | 正式来源晚于窗口 |
| SRC-SAND-AI | [MAGI-1 官方 Latest News](https://github.com/SandAI-org/MAGI-1) 与 [MagiAttention 官方博客日期](https://github.com/SandAI-org/MagiAttention/blob/main/docs/source/blog/magi_attn.md)均到 04-21 | 已检查 | 可见首发在窗后；不据后来 README 倒填早发布 |
| SRC-EVERMIND | [EverCore](https://evermind.ai/) 和[官方 research 对照](https://evermind.ai/ai-info-page) | 受阻 | 新站只给后出的研究入口，缺同期时间轴 |
| SRC-METR | [Research](https://metr.org/research/) 和 [Updates 02-08 → 03-11](https://metr.org/blog/)，另核 [Time Horizon 事后时间轴](https://metr.org/time-horizons/) | 已检查 | 事后记录 03-06 添 DeepSeek-R1，不证明同日公开原始测量或整份方法 |
| SRC-PYTORCH | [2.6→2.7 与具名 main](_sources/VERSIONS.md#周源版本切片) | 已检查 | PyPI 当窗无发行；具名兼容改动不是稳定版 |
| SRC-MEGATRON-LM | [03-08 main 与题名 MoE 约束查询](_sources/VERSIONS.md#周源版本切片) | 已检查 | 限指定分支/检索面，不以一条 commit 断言周内全无 |
| SRC-DEEPSPEED | [0.16.4→0.16.5 和当窗 Gaudi CI](_sources/VERSIONS.md#周源版本切片) | 已检查 | 未纳入普通 CI 改动 |
| SRC-VERL | [v0.2、v0.3.0.post1、03-08 #322](_sources/VERSIONS.md#周源版本切片)，SGLang 对接另记 | 已检查 | 不用接入点推模型质量或分布式性能 |
| SRC-VLLM | [v0.7.3→v0.8.0、PyPI 与 scheduler 题名](_sources/VERSIONS.md#周源版本切片) | 已检查 | KServe 集成不是独立当窗 upstream release |
| SRC-SGLANG | [post2→post3→post4 的 exact wheel、hash 与关联 PR](_sources/VERSIONS.md#sglang) | 已检查 | 无运行压测，Feb PR/本窗 wheel/现版能力不混 |
| SRC-TRITON-LANGUAGE | [v3.2/3.3 及 #6130、#6033](_sources/VERSIONS.md#周源版本切片) | 已检查 | 合并时间不等同稳定发布或全设备支持 |
| SRC-FLASHINFER | [0.2.2→0.2.3、#921 diff](_sources/VERSIONS.md#周源版本切片) | 已检查 | PR 先于发布；noncontiguous 仅指本路径支持的 stride |
| SRC-NCCL | [相邻 release 及当窗默认分支查询](_sources/VERSIONS.md#周源版本切片) | 已检查 | 只到官方记录；不证明未公开进度 |
| SRC-HF-TRANSFORMERS | [4.49→4.50、PyPI、XPU 具名 commit](_sources/VERSIONS.md#周源版本切片) | 已检查 | 窄兼容记录不等模型/生成接口改版 |
| SRC-KSERVE | [releases p3、rc0→rc1→stable、#4177/#4282](_sources/VERSIONS.md#周源版本切片) | 已检查 | rc1 明确北京 03-08，不继承 stable 或旧 multi-node 首发 |
| SRC-RAY | [2.43→2.44、PyPI、窗末 main](_sources/VERSIONS.md#周源版本切片) | 已检查 | 不把一般 CI 测试重排计作调度机制 |
| SRC-MCP | [2024-11-05→2025-03-26、#172](_sources/VERSIONS.md#周源版本切片) | 已检查 | 文档更正非权限语义演进 |
| SRC-LM-EVAL-HARNESS | [确版 artifact、测试及适配器](_sources/VERSIONS.md#实际触发) | 已检查 | 功能覆盖不等同后端数值一致 |
| SRC-OPENREVIEW | [七日具名会议/早稿的已验停点](_sources/REUSE_AND_DATES.md#日级外部边界) | 受阻 | 不重试验证挑战；指定保护家族不访问 |
| SRC-JAX | [0.5.2 changelog、release 与 PyPI](_sources/VERSIONS.md#实际触发) | 已检查 | 03-04 文档标注，03-05 BJT 确版；仅 TPU 工具修复 |
| SRC-TENSORRT-LLM | [03-05 Daily 的公告/槽位 diff 与开发包核时](_sources/VERSIONS.md#实际触发) | 受阻 | #2849 只按原停点等同日精确源；已审 #2787 不重列 |
| SRC-GATEWAY-INFERENCE | [0.2.0-rc.1 与后续稳定版、#398/#405/#446](_sources/VERSIONS.md#实际触发) | 已检查 | CRD 与 RC 代码，不保证实际集群或任意迁移 |
| SRC-LLAMA-CPP | [窗内 infill #12254 与相邻确版止点](_sources/VERSIONS.md#实际触发) | 已检查 | 定点未采普通修补，非全天 build tag 枚举 |
| SRC-DEEPEP | [#51、相邻追问和版本停点](../../03/07/README.md#2-来源覆盖) | 已检查 | 与 [03-09 日期复核](../../03/09/README.md#2-来源覆盖) 去重；只复用日级纠错 |
| 表外：[ONNX Runtime](https://github.com/microsoft/onnxruntime/releases/tag/v1.21.0) | 旧稿线索；[确版 release、EP 与具体 diff](_sources/VERSIONS.md#实际触发) | 已检查 | GenAI 子项目单独发版，不并入核心 wheel |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral OCR 2503](https://mistral.ai/news/mistral-ocr/) | 2025-03-06 | PDF/图像到按序文本与图像的文档交付边界；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Document-level State](../../../../books/part-07-agent/76-rag.md#ocr-之后仍需要-document-level-state-owner) |
| [lm-eval v0.4.8](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.8) | 2025-03-05 | 在同一 harness 接入 SGLang 生成、似然和滚动似然请求；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |
| [SGLang 0.4.3.post3/post4](https://pypi.org/project/sglang/0.4.3.post4/) | 2025-03-07 | 03-06 rollout、缓存/grammar 路径入包，03-07 EAGLE 执行语义补正及缓存计数；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 Release 中的 Ownership](../../../../books/part-05-inference-system/51-sglang.md#一个-release-可能同时改变三种不同-ownership) |
| [KServe v0.15.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc1) | 2025-03-08 | RC 交付 OpenAI-compatible embedding 的独立服务分路；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-KSERVE` [Ch61 Readiness](../../../../books/part-06-ai-infrastructure/61-kserve.md#readiness-不是进程存活) |
| [Gateway Inference v0.2.0-rc.1](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.2.0-rc.1) | 2025-03-06 | v1alpha2 资源接口及按 Gateway 的接受和引用解析语义；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GATEWAY` [Ch62 Gateway/EPP/Engine 分责](../../../../books/part-06-ai-infrastructure/62-gateway.md#gatewayepp-与-engine-scheduler) |
| [FlashInfer #921](https://github.com/flashinfer-ai/flashinfer/pull/921) | 2025-03-08 | norm 把 input/output/residual 的行跨度独立传给 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：确版局部算子契约，不泛化为任意布局或统一拷贝开销 |
| [Triton #6130](https://github.com/triton-lang/triton/pull/6130) | 2025-03-08 | Hopper 共享内存子视图的 WGMMA lowering 支持非整块操作数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体后端/版本的降级条件，不改算法或全 GPU 兼容知识 |
| [Triton AMD #6033](https://github.com/triton-lang/triton/pull/6033) | 2025-03-05 | 由 scaled-dot 的 linear operand 追到 MFMA 使用者以推导流水化共享布局；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 AMD pass/IR 的结构条件，不换现有执行知识或性能结论 |
| [ONNX Runtime v1.21.0](https://github.com/microsoft/onnxruntime/releases/tag/v1.21.0) | 2025-03-08 | TensorRT EP 默认算子分配变化，并允许显式按 op type 排除；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 EP 版本合同，不能取代通用执行路径知识 |
| [STORM](https://arxiv.org/html/2503.04130v1) | 2025-03-07 | 训练时把视频时序信息汇入 token，再比较时空池化和推理时抽样；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 固定预算](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |
| [More Documents, Same Length](https://arxiv.org/html/2503.04388v1) | 2025-03-07 | 固定上下文 token/支持文档，比较文档数与不同干扰组，存在结论反侧；3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 Reader 净收益](../../../../books/part-07-agent/76-rag.md#扩库与缩库都必须回到指定-reader-的净收益)，PRE 与独立 POST 通过 |
| [IVO](https://arxiv.org/html/2503.02368v1) | 2025-03-05 | 冻结 base 生成器，反复用受价值引导的策略采样、更新前缀价值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留受限搜索对照，无等预算选择边界改变 |
| [START](https://arxiv.org/html/2503.04625v1) | 2025-03-07 | 用 hint 对照收集普通数学/受控代码工具收益轨迹，再做拒绝采样 SFT；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 执行不变量与轨迹](../../../../books/part-07-agent/78-tool-calling.md#tool-composition-reward-应绑定执行不变量而非参考轨迹) |
| [LLM Apprehension](https://arxiv.org/html/2503.01688v1) | 2025-03-04 | 把选择题 entropy 的排序能力与分域校准拆开，保留数学弱区与 judge 反侧；2 + 2 + 2 = 6，定点深入反证 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 排序、校准与放行分责](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [AppAgentX](https://arxiv.org/html/2503.02268v1) | 2025-03-05 | 从 GUI 交互历史提取可复用短程子流程，行为与记忆消融分记；2 + 2 + 1 = 5 | 标准完成 | 仅报告：局部原型可复用性不足以改变既有 workflow 责任；不提供操作复现 |

## 4. 证据与知识整合

### [Mistral OCR 2503](https://mistral.ai/news/mistral-ocr/)

原公告 Highlights、文档样例及 [2503 模型卡](https://docs.mistral.ai/models/ocr-25-03)支持此时发布了专门 OCR 接口：输入 PDF/图像，交付保留次序的文本及图像供下游。内部公开对比按 text-only 检验，不能从厂商表格推出图文关系、读序或答案正确，也不从后出的 OCR 版本倒填字段。当前页面的 deprecated 提示不是 03-06 事件。Ch76 已明确保留原页和区域来源、OCR 后跨页 document revision，现有论点强于把 OCR 当最终证据。

### [lm-eval v0.4.8](https://github.com/EleutherAI/lm-evaluation-harness/releases/tag/v0.4.8)

核 `v0.4.8` 的 `sglang_causallms.py` 与 #2703，分别走普通生成、请求级 loglikelihood 及 rolling loglikelihood；原测试有三类请求，并不等于所有任务/后端数值相等。固定模型与题集后，tokenizer、prompt/chat template、logprob 定义、停止协议和依赖仍可能不同；Ch66 已把 adapter、runner 与口径绑定成评估对象，本周只补可用后端史。详见[确版接口](_sources/VERSIONS.md#实际触发)。

### [SGLang 0.4.3.post3/post4](https://pypi.org/project/sglang/0.4.3.post4/)

三份 wheel 验哈希及字节差分：[post3](https://pypi.org/project/sglang/0.4.3.post3/) 的 CPU/GPU 分层缓存、LLGuidance 和 verl 插口证明进入发行包；不把早期公开 #2693 改成 03-06 首创。post4 解除 EAGLE prefill 单请求限制；同时必须让逐请求的 extend offset、单步树 parent 和 replay 批维度一致，否则“能提交批”并不等正确消费每条序列。仍关闭相关 overlap 与 CUDA graph padding，计数新增只是可观测性，不是命中收益。证据有 [exact wheel 时钟/SHA 与定位](_sources/VERSIONS.md#sglang)及具名 PR 测试；无硬件结果，不关联为论文 EAGLE-3 的支持。Ch51 已分索引身份/物理放置、约束状态、配置迁移和 release ownership；Ch48 既有 EAGLE-3 的 target/draft 知识，不把本周实现史另写成算法。

### [KServe v0.15.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc1)

发布时钟 `03-07T16:01:32Z` 即北京时间 03-08 00:01:32；以 rc0 与 rc1 原页、[#4177 patch](https://github.com/kserve/kserve/pull/4177.diff) 和 [rc1 `endpoints.py`](https://raw.githubusercontent.com/kserve/kserve/v0.15.0-rc1/python/kserve/kserve/protocol/rest/openai/endpoints.py) 为准。明确新增 `/v1/embeddings` 及 embedding request/data plane 路径，具名 adapter 由 encoder 或受支持 runtime 消费，不能拿 completion 通路证明同模型也支持 embeddings。rc0 已有多节点推理；Helm 发布与 vLLM 0.7.3/解析器升级不是重新发明其拓扑。未验证集群或矩阵；Ch61 已要求服务能力与可实际执行 Readiness 独立验收。

### [Gateway Inference v0.2.0-rc.1](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v0.2.0-rc.1)

03-06 release 中 #398 新 v1alpha2、#405 移除 v1alpha1、#446 在 InferencePool 建立 `Accepted` / `ResolvedRefs`；[确版类型定义](https://raw.githubusercontent.com/kubernetes-sigs/gateway-api-inference-extension/v0.2.0-rc.1/api/v1alpha2/inferencepool_types.go)可直接检查。接纳表示 controller/Gateway 的接纳决策，可解析引用是另一状态；两者均不能代 EPP 对单次流量的选择、pod 健康、引擎准入或回滚。仅 RC，有配置与对象迁移成本，未运行集群或验证 GA；Ch62 已明确路由与引擎分责。它不是 KServe CRD，也不因 KServe 支持 Gateway 就承诺同一路由实现。

### [FlashInfer #921](https://github.com/flashinfer-ai/flashinfer/pull/921)

03-08 合并 `0daed1a`。查 `csrc/norm.cu`、`include/flashinfer/norm.cuh` 与 `tests/test_norm.py` 的差分：每一行以自己的 `stride(0)` 定位，然后沿末维保持向量读写；融合 residual 的行距因此可与输入不同。它扩大了“相邻行未必紧密”的契约，不支持任意末维 stride、所有 norm 或性能提升。仅记录窗口内主线提交，不从后出的 0.2.3 反推发包日期。

### [Triton #6130](https://github.com/triton-lang/triton/pull/6130)

以合并 `2ca510fd` 的 `2025-03-07T23:06:18Z` 归北京时间 03-08，PR 公开讨论早于合并。[diff](https://github.com/triton-lang/triton/pull/6130.diff) 改 Hopper WGMMA lowering 及共享内存 descriptor 路径，测试 `wgmma_on_subtile` 特意用有父布局的 K 子块，检查编译后仍为 WGMMA。等价依赖父布局/swizzle 及 offset 的解释，不据转换测试保证任意子片、不将 AMD FP8 pipeline 作为同一核心，未跑 GPU 性能。

### [Triton AMD #6033](https://github.com/triton-lang/triton/pull/6033)

03-05 北京时间合并（PR 已在 2 月公开讨论）。[确切 diff](https://github.com/triton-lang/triton/pull/6033.diff) 的 `StreamPipeline.cpp` 从 linear encoding 的 def-use 链找到 dot/MFMA 的操作数身份和向量连续长度，保持不同使用者对共享布局需求相容才继续；`loop-pipeline-hip.mlir` 在 `mxfp8_mxfp4_matmul` 检查 staged local alloc/load/store 与循环中的 `tt.dot_scaled`。这不是添加通用新 dtype、WGMMA 子块同一路径或直接提高 FP8 吞吐；未执行测试或核所有图形设备。

### [ONNX Runtime v1.21.0](https://github.com/microsoft/onnxruntime/releases/tag/v1.21.0)

03-08 正式 release；核 EP Updates 与 [v1.21.0 TensorRT provider](https://raw.githubusercontent.com/microsoft/onnxruntime/v1.21.0/onnxruntime/core/providers/tensorrt/tensorrt_execution_provider.cc)。披露把部分 data-dependent-shape ops 默认委派 TensorRT，并允许按 op type exclude。实际子图归属仍依赖模型、Provider 顺序与构建的 TensorRT，图能载入不等全部算子在该 EP；放宽/回退也需另测拷贝与正确性。release 同页含 GenAI/Extensions 概览，不作为核心包内 chat、MultiLoRA 或 tokenizer 的确版可用证据。

### [STORM](https://arxiv.org/html/2503.04130v1)

v1 §3 区分训练中的 Mamba temporal projector/池化与测试时 temporal sampling。Table 5 的表注是同为 32 training frames；不启用测试抽样的时序池化与空间池化两行各为 2K token、1.82 秒，但前者在 MVBench 和 MLVU 较高，后者在 LongVideoBench 较高，VideoMME 接近。该组不是 128 帧扩展，也不证明最强压缩无损或生产延迟。Ch23 已分固定预算下的 token 责任、选择/合并/查询与长视频可回读分支，不另写书。

### [More Documents, Same Length](https://arxiv.org/html/2503.04388v1)

v1 §2 固定支持文档，从原检索结果的非支持文档中嵌套取干扰，再扩展留下的同源原文以匹配 context 长度和近似支持位置。Fig. 2 比较等长多档，Llama-3.1 和 Gemma 2 的 overlap F1 通常随文档增加而下降，Qwen2 档间差距小；Fig. 3 用随机 Wikipedia 段落换掉干扰，受试大模型趋势反转。Table 1 的未扩展支持文档与无文档是另两组信息条件，不混入等长曲线。补齐 token 仍改变内容/分段，顺序和 prompt 变体未覆盖，不能证明纯文档数效应、无污染或生产规则。只在 Ch76 原位写入该对照和末注，实际书稿通过[独立 POST](_sources/BOOKS_PROPOSAL.md#独立-post)。

### [IVO](https://arxiv.org/html/2503.02368v1)

v1 §3–4 将前缀价值用于候选选择，用多条续答的回报重估前缀，再从已引导的政策取得新训练轨迹；不是搜索时更新大模型参数。Fig. 3 与 Appendix D 的反侧是采样/迭代训练、value forward 和 beam 额外费用；分块虽可缓解相对逐 token 搜索的延迟，却不消除与原无引导解码的预算差异。只采用一般摘要、多轮/指令的条件结果，不把偏好裁判、reward 或榜单当独立事实、对齐/安全保证。Books 不重写通用生成分支。

### [START](https://arxiv.org/html/2503.04625v1)

v1 §3.2–3.3：在普通数学/受控解释器任务保存 greedy 未成而 hint 路径成功的样本，清洗后让 START-0 学可执行交互范式，再拒绝采样和重做 SFT。只采用这条 producer→经过筛选的工具反馈→student 训练边界；“提示下成功”不表明工具必要、所有样本能重做，也不把 RFT 误说 PPO。§4/Table 3 简单题不变而较难组增量不同，§4.3 有调用上限；多环节共同变化，不能给单一 hint 因果权或生产安全。[03-07 CS.CL 榜与日级排除](_sources/ADMISSION_RECHECK.md#收到后作者回查)支持 W10 v1 归期；03-09 Daily 并未将此项列为候选。Ch78 已描述执行证据、工具结果权限和给定轨迹不能代替执行不变量；本周不另写训练手册。

### [LLM Apprehension](https://arxiv.org/html/2503.01688v1)

v1 §3 使用全词表的逐 token entropy 与提示型 model-as-judge；标注“推理需求”的还是辅助模型，而非独立的推理难度真值。格式错误样本被过滤。§4.4 的数学错误识别约 0.55 ROC-AUC；Fig. 6 将归一化 entropy 反向后检查经验正确率，仍见模型间偏差。故可作短答案测量下的反例，不把有些分域能排序读作所有任务有统一拒答阈值，不用代理测量拆出可识别的 aleatoric/epistemic 真值。Ch66 已分排序信号、概率校准及放行效用，保留既有覆盖。

### [AppAgentX](https://arxiv.org/html/2503.02268v1)

v1 §4.1–4.3 区分原观察、历史链与从反复交互里抽象出来的高层活动；§5.2 按基础系统、记忆变更、再加高层活动比较。选择它只说明在有限 UI 任务里可以把派生工作流和单次请求的原操作分开，不能用成功率证明跨版本动作语义、系统权限或生产可靠性。比较对具体视觉解析器和所选任务绑定，作者没有在本报告中运行 GUI。保留已核上下文的普通流程作回退，既不提供自动化侵入或越权用法，也不另写 Books。

### 日报综合：状态身份与计量单位

[03-05 Daily EAGLE-3、PipeOffload、ToolRet 与 #2787](../../03/05/README.md#4-证据与知识整合)分别说明验证状态、激活生命周期、候选工具全集和持久 beam slot 不能被临时批表示偷换。它们和本窗 SGLang post4 属不同证据层；已处理论文不再列 §3。[03-07 Daily DeepEP 与 Ch36](../../03/07/README.md#4-证据与知识整合)把逻辑工作量与物理发送分开；同理，缓存 token counter 与请求吞吐、采纳 token 与总端到端时延不是一个分母。日级 Books 与复核以[实际记录](_sources/REUSE_AND_DATES.md)为准，不产生本周写后记录。

## 5. 缺口与下一步

**已关闭的可执行工作。** 15 个新纳入家族、[准入校准后的定点再审](_sources/ADMISSION_RECHECK.md)、重要修订与排除均已独立复核；[Ch76 实际正文、相邻内容及末注](_sources/BOOKS_PROPOSAL.md#独立-post)写后通过。保留初稿先于完整校准的真实时序。

**本窗终态保留项。** [日级缺口原位置及恢复条件](_sources/REUSE_AND_DATES.md#日级外部边界)包括 Google/Meta/Z.ai/ERNIE/MiniMax 同期目录，Seed 早稿/修订，OpenReview/MPAW 和 TensorRT-LLM #2849 核验材料。只有逐条同期官方可读清单、具名首发原文/合法受权材料、精确版本及日期才能定点重开；停查家族不访问、挑战不绕过。月目录不是日页头；cs.OS/PL 必须提供相应官方日页头（或可验证的同批原始记录）。[两项跨窗 DOI](./_sources/REUSE_AND_DATES.md#旧稿范围隔离)只有实际公告批次能闭合归期。Reflection、BFL、SSI、Recursive、EverMind 的可见公开面缺同期技术档，不拼贴同期传闻；METR 03-06 R1 是事后时间轴记录，无独立同期发布页及可冻结评测对象。所有保留项不用于正面证据，不进入 Books，不支撑无遗漏断言；不得以查更多日期来补现行窗。

**窗外。** ONNX/KServe/Gateway 的后续版本不倒填，SGLang 加入 PyTorch 在 03-19；旧稿里 [03-10/11 公告](_sources/REUSE_AND_DATES.md#旧稿范围隔离)只留划界，不在本周新增或移写其他日期。

## 6. 复核

复核者：主协调（非 W10 原作者、非 Ch76 正文写入者）

结论：通过

逐份回读 7/7 份 Daily 的路径、日期、前日窗和独立 §6；核本周源入口和停止范围。15/15 候选按原贡献、确版证据、反侧和 Books 处置检查。复算六件候选 arXiv 与两个跨窗线索的 DOI 字段，核 KServe RC 午夜边界、Gateway 两条件、FlashInfer 行距、Triton 两个不同后端改动及 SGLang 发行与旧 PR 的边界。分层抽核了 Mistral workflow、ScholarQA、长输出综述、METR 回填、版本未触发项和日期未闭对象；未重访保护家族。Ch76 实际段、相邻正文和末注独立 POST 通过。最初稿件的准入顺序不足，按实际后补校准重新审阅、保留路径后才签本周，不伪造先后。V3 校验只证明格式与一致性；未运行论文或框架。
