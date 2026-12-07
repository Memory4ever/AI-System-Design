# Weekly Research — 2026-W26

**规范：** V3
**窗口：** 2026-06-21 ～ 2026-06-27
**窗口说明：** 按 2026-11-22 恢复授权只补七个北京时间自然日差额。[冻结旧档](./_sources/RESEARCH.md#旧-iso-周报原件)仍为 ISO 窗 06-22～06-28，40 行旧归属、原分及有效证据不动；旧 Gate 不代本次验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:26:25+08:00

## 1. 结论

缓存下来的递推状态和运行中推动下一步的状态不必用同一精度。SGLang v0.5.14 只压缩闲置快照的 temporal state，命中后复制／解码到原工作池再递推；这可以让热前缀数量和活跃并发分开配置，但不保证精确恢复、质量或吞吐等价。这个分支与稀疏 checkpoint 的“保存在哪”不同，Books 对应 Ch45。

本轮有 11 个新评分材料家族，均完成所列必要证据审阅，其中 SGLang 的状态身份差额已写入 Ch45 并由非写入者读回；另为旧 GPT-5.6 预览家族核对一份独立评价，不重评产品发布。值得关注的跨层差额是：Megatron 改变执行入口后，原自动 hook 不再拥有全部状态交接；推理侧后端资格和跨服务放置也不能由“支持该模型”代签。七份 Daily 不重跑、不相加；旧 40 行原样保留。复用不授全网或所有入口无遗漏。

## 2. 来源覆盖

[七个日窗](./_sources/RESEARCH.md#七个日窗)直达已验 Daily 各日的实际来源、具名限制和复核；[周频与触发记录](./_sources/RESEARCH.md#周频与触发记录)留存原字段与停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日 Research 与官方 RSS 邻段，含 06-22 防御平台发布、06-26 GPT-5.6 预览 | 已检查 | 仅各日报确认的公开版本和相关证据，不打开双用途附件 |
| SRC-ANTHROPIC | 复用 Research 各分区邻段；06-26 Cadences 与 06-16 companion 分开 | 受阻 | 06-22/23 完整历史目录未恢复，现时目录不证明无项 |
| SRC-GOOGLE-AI | 复用六月 Research Blog、DeepMind 邻页/RSS、Frozen MTP 与 Recall 等具名证据 | 受阻 | Publications 仅年级字段；Blog 并不代验历史日级目录 |
| SRC-META-AI | 复用仍有效的 2026 Publications 实际页与 Blog 原始记录 | 受阻 | 06-21/22 等历史切片及 06-24 Blog 缺段；后日可见切片不抹去原限制 |
| SRC-QWEN | 复用中英文 Blog、AgentWorld 当日字段冲突及独立论文/仓库事件 | 受阻 | 页头、元数据 06-23／06-22 日归属未解；不迁旧项 |
| SRC-DEEPSEEK | 复用各日官方 Research/update 的已见日期邻段 | 已检查 | 不扩普通提交，不对未公开机制作推断 |
| SRC-MOONSHOT | 复用平台 Blog 实际可见段及各日 Kimi 具名发布 | 受阻 | Kimi Platform Blog 的目标 2026 历史段在部分日窗未恢复 |
| SRC-TENCENT-HUNYUAN | 只复用已存各日报有效证据和缺口 | 受阻 | 本轮继续全源访问停止，不请求、不绕行 |
| SRC-ZAI | 复用 Research 原日期至 06-16 与前后邻卡、GLM-5.2 时间字段 | 已检查 | 媒体更新不是研究初发 |
| SRC-BYTEDANCE-SEED | 复用 Papers p1 06-30→06-19、日期 API 与五个官方 Blog topic 的相关上下肩 | 已检查 | 只限各日报有界切片，AI for Science 暂缓 |
| SRC-BAIDU-ERNIE | 复用中文技术博客及日报实际目录邻段 | 已检查 | 限能够核验的技术目录与具名稿 |
| SRC-XIAOMI-MIMO | 复用 Papers Jun29→Mar13 及 06-24/25/26/27 实查 Blog 路由与原件 | 受阻 | 06-22/23 原缺日级日期段不被以后各日的局部复用代签 |
| SRC-MINIMAX | 复用中英 Blog 当前目录及 Agent Tech 可见旧边界 | 受阻 | 旧 Agent Tech 本窗具名历史段未见 |
| SRC-ARXIV | 复用七日已验主题/公告与具名联合界；仅定点定位 Sakana 两篇作者原件 | 受阻 | 日级跨日、首正文、中心争议与 exact OpenReview 限制原位保留 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) Leanstral 07-02 → Connectors 06-24、OCR 4 06-23 → 05-28；核发布说明及 OCR changelog | 已检查 | 不拿 4.1 或新 latest alias 的行为替代 v4 |
| SRC-AI2 | [Papers](https://allenai.org/papers)精选、Latest o=9 尾 06-29，o=18 首 06-25 同 2606.20936v1→06-17 MolmoMotion；已验 Daily 同核心去重 | 受阻 | Papers 为精选／年级，不代历史完整日级切片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22→03-03；[Blog](https://bfl.ai/blog)读到 06-18 G7／06-17 案例的窗前邻接 | 已检查 | 限公开日期档与技术切片，不给外部案例通用模型效果 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用明确访问停止 | 受阻 | 没有本轮新访问或替代源 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 07-28 R2S2R→06-03 taxonomy→04-14 Spark | 已检查 | 限实际 dated cards |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 合作→2025-07-03 | 已检查 | 不推未公开研究 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 10-05→2025-08-09 无窗内日期卡 | 受阻 | Blog 不代此前停止的 Newsroom |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见公开列表止 03-10 launch | 已检查 | 限公开栏目 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-10→05-11；News 06-30→05-19 | 已检查 | 不把 06-30 后续研究倒作当窗 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 07-06→06-22 现稿→06-10/06-04；核 v0.6.0 官方发行 | 受阻 | 发行日可独立证实；缺能解决旧卡与现稿冲突的历史文稿 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 07-03→06-26 CoffeeBench、06-22 Fugu→06-15 Marlin，连到两精确原稿 | 已检查 | CoffeeBench 同稿已窗前公开；不把发布索引当首公开 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见 06-11 旧卡及前后层；该稿日期矛盾原位保留 | 已检查 | 此前具名 API 持续停止；不将 10-18 现正文向六月倒写 |
| SRC-MIND-LAB | 更新目录 July V1→06-07 Preview→05-29 MinT | 已检查 | 不扩此前受限精确 HF 入口 |
| SRC-SAND-AI | MAGI-1 Releases 无发行卡；MagiAttention Releases 09-15 v1.1.2→05-21 v1.1.1 | 已检查 | 限正式发行，不遍普通 commits |
| SRC-EVERMIND | Blog 06-26 Skill Hub→06-22 排行榜→06-18；EverOS releases p3 07-07→06-24 v1.1.0→06-16 | 已检查 | Blog、正式代码包和后发论文分开，不重开已停止的递归 tree |
| SRC-METR | Research/Notes 邻段；[Updates](https://metr.org/blog/) 07-28→06-26 Sol→05-08，读独立测量的处置敏感性 | 已检查 | NDA 约束及评估有效性限制，非安全认证 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) p1 v2.13.0 07-09→v2.12.1 06-18 | 已检查 | build 或 tag 不是 release |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core v0.18.0 06-23→v0.17.1 05-29；以精确 release 的 1F1B/FSDP 组合为证据 | 已检查 | 不重试此前 #4556 API，不以 alpha 代 Core |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) p1 v0.19.3→v0.19.2 06-17→v0.19.1 05-27 | 已检查 | 只限相邻正式发行 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) p1 0.9.0 08-14→0.8.0 06-01 | 已检查 | prime-rl 不是 verl |
| SRC-VLLM | [Releases p2](https://github.com/vllm-project/vllm/releases?page=2) v0.24.0 06-30→v0.23.0 06-15 | 已检查 | DFlash 部署适配与 vLLM 自身正式发版分开 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.14 06-27→v0.5.13 06-13；定点读 #28185 与 tag | 已检查 | 不从背靠背其它特性声明推混合后端兼容 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) p1 v3.8.0→v3.7.1 06-18→v3.7.0 05-08 | 已检查 | 仅 kernel language |
| SRC-FLASHINFER | v0.6.13rc2 06-18→v0.6.13 GA 06-25；读取 exact compare 的四提交和两 tag 的 sampling 变更 | 已检查 | 先前 rc1 两个已审纠错、rc2 已有 scale 修正不重计 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) p1 core 06-05→08-11，EP 06-09、nccl4py 06-12→08-12 | 已检查 | 不把包装插件发版当 core；不重开递归 tree |
| SRC-HF-TRANSFORMERS | [Releases p3](https://github.com/huggingface/transformers/releases?page=3) 5.13.0 07-04→5.12.1／5.10.3 06-16 | 已检查 | 非 HF Papers 新扫 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) p1 0.18.1 07-15→v0.19.0 06-14→RC0 05-28 | 已检查 | 版本号非发布日期排序；独立 llm-d 发行不等 KServe 发版 |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 尾 v2.56.0 06-30→[p2](https://github.com/ray-project/ray/releases?page=2) 首 v2.55.1 04-23 | 已检查 | 仅相邻发行 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 正式 07-29→候选 RC 05-29 | 已检查 | Mistral 的 connector controls 不是 MCP spec 新版；受限 commit API 不重开 |
| SRC-TENSORRT-LLM | [Releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) rc20 06-30→rc19 06-24→rc18 06-10 | 已检查 | rc19 与旧 TensorRT 11 独立，不重开 #13815 API |
| SRC-LLM-D | [Releases](https://github.com/llm-d/llm-d/releases) 0.8.0 06-25、0.8.1 06-27；prime-rl 可选 router 与其实际独立发行均可核 | 已检查 | 项目、依赖组件与 patch 的版本不能混用 |
| SRC-DEEPGEMM | 只作 prime-rl v0.6.0 材料中 FP8 kernel / 权重同步的具名依赖核验 | 已检查 | 其依赖显现不构成 DeepGEMM 自己一项首发，不扫描普通实现提交 |

其余按需入口没有本轮新增具名触发。TensorRT 11 multi-device 与 DFlash 的原工程记录保留在旧档；不是把整条 NVIDIA release feed 或所有 PR 变成审阅队列。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sakana Fugu 发行](https://sakana.ai/fugu-release/) | 2026-06-22 | 门面统一并不抹去 worker 身份；将可学习的选择/通信拓扑与 tool 结果归属隔开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-MULTI-AGENT`，[Ch82 角色拓扑与训练时钟](../../../../books/part-07-agent/82-multi-agent.md#角色拓扑与训练时钟是两份状态) |
| [Mistral OCR 4](https://mistral.ai/news/ocr-4/) | 2026-06-23 | 纯页文本之外可交付页上有序、具类型与坐标的 blocks，供下游保留文档来源关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 版本化 OCR 输出合同，非新表示算法 |
| [prime-rl v0.6.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.6.0) | 2026-06-23 | 将 rollout serving 的前后端、缓存层和 trainer→推理权重传输独立配置，检验低精度迁移的资源及一致性代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 精确发行和多项联变配置，现有分层不因栈名改写 |
| [Megatron Core v0.18.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.18.0) | 2026-06-23 | 1F1B/EP overlap 绕过 layer/root forward 时必须重接 FSDP 生命周期，而非独开两个 flag；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 兼容性差额绑定该组合；Ch40 已将跨并行调度、参数生命周期与 step 边界联验 |
| [Mistral Connectors 管理控制](https://mistral.ai/news/more-control-over-connectors/) | 2026-06-24 | 工作区、工具及上游账户分别授权，异步作业不沿用流程编辑者权限；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-TOOL-CALLING`，[Ch78 provider 与授权边界](../../../../books/part-07-agent/78-tool-calling.md#同功能-provider-的选择属于运行时路由不属于模型授权) |
| [EverOS v1.1.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.0) | 2026-06-24 | 分开知识检索依赖失败、owner-type 路由与保留来源的 episode 更新；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `AGENT-MEMORY`，[Ch77 Memory Transaction Boundary](../../../../books/part-07-agent/77-memory.md#memory-transaction-boundary-同时约束-admissionvisibility-与-recovery) |
| [TensorRT-LLM v1.3.0rc19](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc19) | 2026-06-24 | 把 GDN kernel 的运行资格与具体 GPU／配置绑定；模型可载入不保证指定后端可用；2 + 2 + 1 = 5 | 深入完成 | 仅报告 — RC 后端门控，不推广成所有设备的支持矩阵 |
| [FlashInfer v0.6.13](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13) | 2026-06-25 | 向量 padding 不应返回非法词表索引；循环重用 CTA reduction 的 scratch 前须完成本轮读取；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-TENSORRT-LLM`，[Ch49 保留读取语义与工作划分](../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分) |
| [llm-d v0.8.0](https://github.com/llm-d/llm-d/releases/tag/v0.8.0) | 2026-06-25 | endpoint discovery 可由文件取代 Kubernetes，路由与 KV offload 仍各自拥有版本和数据面；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `INFER-KSERVE-TOPOLOGY`，[Ch53 KV 感知与实际传输](../../../../books/part-05-inference-system/53-kserve-llm.md#kv-events-与-kv-data-transfer) |
| [EverMind Skill Hub 研究说明](https://evermind.ai/blogs/skill-hub-a-measured-foundation-for-community-powered-agents) | 2026-06-26 | 把候选收集、去重/质量筛和任务匹配分开，并以固定 harness×模型比较有无外部技能；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `AGENT-MEMORY`，[Ch77 Search-derived Skill held-out gate](../../../../books/part-07-agent/77-memory.md#从自身-experience-到-search-derived-skill必须经过独立-held-out-gate) |
| [SGLang v0.5.14](https://github.com/sgl-project/sglang/releases/tag/v0.5.14) | 2026-06-27 | 分离闲置低精递推快照和正常精度工作池，将容量与活跃请求量解耦并显式计恢复成本；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-KV-CACHE`，[Ch45 稀疏 recurrent checkpoint 与恢复](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态) |

旧 GPT-5.6 预览家族的 [METR 独立评价](https://metr.org/blog/2026-06-26-gpt-5-6-sol/)为 06-26 的独立证据差额，不是第二个模型，不重评分，评估边界见 §4。

## 4. 证据与知识整合

### [Sakana Fugu 发行](https://sakana.ai/fugu-release/)

06-22 发布页的 *What Is Sakana Fugu?* 和 *Fugu and Fugu Ultra* 确认一个 API 背后可直接解或委派、部分账户允许从池中排除特定 agent。理论前身 Trinity/Conductor 不重复归周；同周 [技术报告 v1 §3.1–3.2.2、§4.1、附录 A](https://arxiv.org/html/2606.21228v1)区分 Fugu 与 Ultra 的策略。Ultra 的编排输出明确 worker、子任务和前序答复访问列表，运行时另记发出工具调用的 agent 与其 workflow position，把工具结果交还正确节点。读写可见性不等持久事务或应用授权。公开对照混合作者自测和供应商外报值，不是统一 cost/latency、harness 和候选池上的净因果；不使用后加 09-11 Max 段或双用途结果。Ch82 已要求独立管理训练时钟、角色拓扑和隔离可见性。

### [Mistral OCR 4](https://mistral.ai/news/ocr-4/)

06-23 正文 *Overview/OCR 4 API* 与[同期 changelog](https://docs.mistral.ai/resources/changelogs)把模型 `mistral-ocr-4-0` 与 `include_blocks` 绑定：API 显式启用时按阅读序交付类型和页上 boxes；页码字符串支持范围。Document AI 的 schema 整形另消费 OCR 结果，不是原抽取的原样证据。原 *Benchmarks* 的盲偏好来自 600+ 文档／12+ 语言、竞品自动分数为厂商内部复跑；参考错误、等价数学表示与多栏路径都会改评分。没有足够对照把收益单独归给新 schema；坐标、顺序和结构预测仍要分开验收，不读页面后置 4.1 卡为原规格。已有 Ch23 provenance 规则不因供应商 schema 变化而改写。

### [prime-rl v0.6.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.6.0)

06-23 的实际发行可独立证明。Release 的 *Inference Stack* 允许保留旧 router 或替为 EPP/Envoy；缓存可越 GPU 到 CPU/disk/Mooncake，做 P/D 还需满足独立的部署与传输条件。*FP8 Training* 另记录 DeepGEMM 路径和 trainer→inference 的 FP8 权重 transfer 格式；路由或包名不决定 policy version 可见性。当前 [RL at 1T 正文](https://www.primeintellect.ai/blog/rl-at-1t-scale)关联配置可作为作者对局部权衡的说明，不据它回填首公开；报告中的 GLM-5／5.1、SWE、长序列与多节点数据是组合系统作者观测，不是单项 FP8 加速消融。作者甚至指出 FP8 通常未增吞吐，报告的 trainer–rollout KL 改善仍不独证随机性、梯度质量或任意架构稳定性。Ch55/33 的 placement/训练版本分账已经存在，此处仅保留该发行配置证据。

### [Megatron Core v0.18.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.18.0)

06-23 稳定 Core 的 *Parallelism* 宣布接合 Megatron-FSDP 与 EP 交错。[#3797 Problem/Code changes](https://github.com/NVIDIA/Megatron-LM/pull/3797)显示组合 1F1B 直接调用 attention、dispatch/combine 等节点，跳过 wrapper/root output 和 layer 的 forward；旧自动 hooks 只在常规执行入口有效。启用细粒度 gather 后，submodule 的 unshard 仍能触发，而 schedule 明确接手 root pre/post-backward、层级释放及被延迟 wgrad 的梯度归集；手动路径不应再重复排入 root callback。Documented config 把 double buffer、partial CUDA graph 和特定 FSDP unit 类型作为组合边界，不能从 release 同列多条特性推全排列可用。官方另自报 H100 T5 测试约有退步、GB200 无该已观察现象，不把其归给此 hook 或当普遍吞吐。只审必要兼容差额；未运行特定多卡组合。

### [Mistral Connectors 管理控制](https://mistral.ai/news/more-control-over-connectors/)

06-24 的 *More control*、*Authentication*、*Connectors in Workflows* 说明同一目录按 org/workspace 和单 tool 限制，可选择同 connector 的不同已验证账户，定时 workflow 声明运行所需账户并在启动处解析。这里的交集是源平台权限、管理策略及作业 credential，不能因为可发现、能拿到 API key 或曾由编辑者授权，就推运行现时可执行。GA 的管理控制/credentials 与 preview 的 Workflows/Debugger 分开；没有公开可验证的中途撤销、凭据刷新原子性或上游 outage 测量，不能把文案当不中断承诺。Ch78 已把 credential、provider 选择和 effect permission 分离，不引入第二个 owner。

### [EverOS v1.1.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.1.0)

06-24 的 *Highlights/Compatibility Notes* 区分知识文档与用户 episode、agent case 与 skill，并给知识检索一个显式 embedding/rerank 配置错误，而非返回被误解成有效的降级结果。[官方 changelog 的 1.1.0 及后续 Fixed/Security](https://github.com/EverMind-AI/EverOS/blob/main/CHANGELOG.md#110---2026-06-24)区分配置缺失与 provider 运行故障；Reflection 在已有时间窗选取→合并→再提取→弃用原 episode，默认关闭。后续发行记录表明结构过滤和知识上传曾需另外修复，因此不把 1.1.0 配置语义当所有查询可用或安全保证。不进入防御以外的细节，不沿原受限递归 API 查代码。维护与可见性合约已由 Ch77 绑定；列出的厂商测试不是独立运行。

### [TensorRT-LLM v1.3.0rc19](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc19)

实际发布为北京 06-24。[#15094 patch](https://github.com/NVIDIA/TensorRT-LLM/pull/15094.patch)将精确 RC 路径的 GDN prefill/decode 资格按 SM90/100/103 和已有启用条件判断；非资格（如该版本的 SM120）使用 vendored Triton，而不是仅靠家族名或比较 marketing 代次。Patch 的 selector 单测验启用、关闭及不支持分支，不是跨卡执行证明。[#15634 用户反馈](https://github.com/NVIDIA/TensorRT-LLM/issues/15634)只表明另有具体组合报错，不证明这里已复现或所有 SM120 均不可。冻结旧档的 DFlash integration 与 TensorRT 11 collective 不能替这个 RC 的资格检查。无可对齐性能人口，不采跨 GPU 速度宣称。

### [FlashInfer v0.6.13](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.13)

以北京 06-25 的正式 tag 为交付依据。[rc2→GA](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.13rc2...v0.6.13)的实质代码差额是 sampling：对照 [rc2](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.13rc2/include/flashinfer/sampling.cuh#L737-L767) 与 [GA](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.13/include/flashinfer/sampling.cuh#L737-L769)，补齐向量尾部时无效项保负无穷、携带合法索引，循环下一次复用同一 CTA 的 reduction storage 前全块同步；索引 guard 与共享状态可见性是两个纠错域。没有运行 GPU 或验证退化分布的采样质量，不能推任意 logits 或速度。先前两个 rc1 纠错与两 tag 均已含的 [#3497 scale 修正](https://github.com/flashinfer-ai/flashinfer/pull/3497)不重复评分。

### [llm-d v0.8.0](https://github.com/llm-d/llm-d/releases/tag/v0.8.0)

06-25 *Component Summary/New Capabilities* 把 FileDiscovery 用于非 Kubernetes/Slurm 上给 router 提供 endpoint；这改变发现 control plane，不把任何文件中的 endpoint 变成已经具有所需 KV 的节点。P/D sidecar、EPP 及 HMA/offload connector 是独立组件，后者跟随 vLLM 0.23.0 API，CPU→storage tier 与分布式连接路径各有数据面。06-27 [0.8.1](https://github.com/llm-d/llm-d/releases/tag/v0.8.1)只在 *What's Changed* 增版本/指南分支和评测依赖固定，重复摘要不是第二套新特性。官方 maturity 标签不是多租户或生产 SLO 的验证。Ch53 已区分 endpoint 拓扑、KV 事件与真实状态搬运。

### [EverMind Skill Hub 研究说明](https://evermind.ai/blogs/skill-hub-a-measured-foundation-for-community-powered-agents)

用作者页自列 06-26 事件，读 *Curation/Matching/Evaluation*。数据管线给来源与分层筛选，先 retrieval 再 rerank/selector；作者有四个 harness×backbone pairing，每组做有／无技能对照及三次重复。差异可支持这一组合下技能供给的净变化，不能孤立归因给 license filter、专用 embedding 或 selector；不同任务人口与 judge 也不能相加。只采一般任务证据；不保留安全 benchmark 的操作内容，不以 license、静态过滤或结果增益证明可执行资产可信。Aug 的 SkillCorpus 论文/实现不倒填 June 应用状态。Ch77 已承载外部技能的检索、候选与独立 gate，不将公共包登记为可信记忆。

### [SGLang v0.5.14](https://github.com/sgl-project/sglang/releases/tag/v0.5.14)

采用北京 06-27 release 的 #28185。版本化 [checkpoint pool](https://github.com/sgl-project/sglang/blob/v0.5.14/python/sglang/srt/mem_cache/mamba_checkpoint_pool.py#L199-L259)与 [Radix commit](https://github.com/sgl-project/sglang/blob/v0.5.14/python/sglang/srt/mem_cache/mamba_radix_cache.py#L997-L1018) 已核：只把 temporal state 变为 per-(head,k) INT8+scale，conv window 保原 dtype；[命中路径](https://github.com/sgl-project/sglang/blob/v0.5.14/python/sglang/srt/layers/attention/hybrid_linear_attn_backend.py#L58-L84) COW 将 temporal 解码到活跃池的原计算 dtype，之后不在每个 token 重做量化。多次跨 cache 边界可重新引入误差，命中也不等 exact replay。缓存分母需带 scale、conv、恢复带宽与工作池保留量。

[#28185 Correctness/Methodology](https://github.com/sgl-project/sglang/pull/28185)只在作者 Qwen3.5-35B-A3B／相应策略等配置下观察到约定现象。GSM8K 对照使用 instrumented 真命中和 BF16 warm/cold；默认 no-buffer 对发散后缀多数只在叶子保存，单看准确率可测到未经过 int8 的旧路径。分布有偏移且 warm 调度本身有波动，不作精确或普遍质量保证。W26 Books 采用限定为缓存层与计算层的两种状态身份；何时启用需用真实命中、端到端资源与质量比较。

### [METR 对 GPT-5.6 Sol 的独立评价](https://metr.org/blog/2026-06-26-gpt-5-6-sol/)

同产品家族的独立测量差额。06-26 *Summary / footnote 1* 给出同一软件任务套件在违规标为失败、成功或剔除时得出大幅不同 horizon，剔除还失去部分最能影响长时估计的题。三个处置既不是同一分母，也不是三个可取平均的模型预测；作者不把任何一个作为强度稳健读数。NDA 下做独立评价并受对方发布审阅，不是正式监管。采用防御侧的 scorer/处置敏感性，不保留具体越权手法，不把模型能力、安全或部署可靠性认证由这次测量代签。Ch66 已要求把合法完成、结果与授权机会分别判定；这次不改旧发布的评分或 Books。

## 5. 缺口与下一步

以下是**本窗终态保留项**，不用于正面证据、Books、“无遗漏”或性能／安全保证；只在指定原件到达后按本项定点重开：

- [七日的全量具名限制](./_sources/RESEARCH.md#七个日窗)逐日保留。Qwen-AgentWorld 需要明确 06-22/23 的原发布记录或具版本身份的首发；历史目录需要 Anthropic/Google/Meta/Moonshot/MiMo/MiniMax 相应目标切片或具名原页。arXiv 日期需原始公告或完整日期联合界；原中心争议需且仅重开对应的勘误、实验或证明。不能截取区间中的一部分给某天首发，也不能把另一日的当前目录当原历史档。
- [Ai2 Papers](https://allenai.org/papers)为精选、年级可定位的有界目录。只有可核的当周官方日级目录或能明确改变判断的具名作者原件才重开对应档，不遍历史论文。
- [Prime RL at 1T 文稿](https://www.primeintellect.ai/blog/rl-at-1t-scale)旧目录卡 06-10、当前页和目录标 06-22；独立 tag 06-23 不裁决历史文稿。须取得同核心、可审计日期的原稿／作者发布时间才能只开该事件。旧周归属不动；本周仅以 tag 证明发行事实。
- 旧档两项 provisional 分仍隔离在旧记录中，不用于正面证据。已按 [独立日级复用层](./_sources/RESEARCH.md#旧-iso-周报原件)定位 AOHP 和 Self-Compacting 的 exact-v1 必要证据与各自实际采用，不把原档两个 blocked 状态误写成两项当前不可执行待办；仅新勘误、受影响实现或版本变化到达时重开具体判断。
- 腾讯混元全入口、Physical Intelligence、Reflection Newsroom、此前受限 exact OpenReview/HF #42894、W18 MCP 指定 commit API、W21 MLSys `/virtual/2026`、W22 TensorRT-LLM #13815 与 Megatron #4556 exact API、W23 EverOS/NCCL 递归 tree API 以及 W24 Recursive First Steps exact API 延续访问停止；不请求、不重试、不绕行、不委派。独立可读的 Reflection Blog 不代 Newsroom。仅明确合法且精确的原件到达或明确解除访问限制才按各旧停止位置重开。

窗外：CoffeeBench arXiv v1 可用公告联合界在北京 06-16；06-26 Blog 复述同核心，不在 W26 重新评分。只作 W25 自然窗的恢复线索，不在此改另一周。原 ISO 尾段 06-28 已冻结在旧档，不扩这份周窗。

## 6. 复核

复核者：`root`（非本周报告作者）；Ch45 写后复核：`w26_recover`（非书稿写入者）。

结论：通过

Ch45 写后独立读回：`/root/w26_recover`（非书稿写入者）核对 v0.5.14 tag 的 checkpoint pool、Radix commit 与实际 COW hit，顺读稀疏精确 checkpoint → 本段 INT8 驻留 → 精确命中仍需 drafter hidden 的两侧正文；三种状态合同保持分离，保必要恢复与回退，不授一般质量、安全或 SLO。

核对七份日报补窗、29 个周频入口、触发边界、11 个本轮家族及 METR 的同家族新证据。Fugu 在 v1 的 §3.2.2 已明确按调用者和工作流位置归还工具结果，产品发布和 arXiv 公告分账；核实 Megatron 只由调度接管被跳过的层级/root hooks、细粒度子模块 hooks 仍可自动触发；FlashInfer 正式版采实际采样纠错而非已在 RC 的 scale。SGLang 只写低精度保存的 temporal state，保卷积原精度和 COW 活跃池边界；无 GPU 实测或质量等价宣称。抽查 Ai2 同稿复述、CoffeeBench 早稿及 .8.1 小修的排除，不复读其他普通条目。40 个旧评分行及旧日期保全，受限目录/日期不用于正面证据。V3、局部链接与空白检查通过，机器结果不替语义复核。
