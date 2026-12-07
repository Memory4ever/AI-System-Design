# Weekly Research — 2026-W32

**规范：** V3
**窗口：** 2026-08-02 ～ 2026-08-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:53:50+08:00

按 08-09 所属 ISO 周编号，以北京时间周日至周六归档。[旧 W32](./_sources/RESEARCH.md#冻结旧档)原口径为 08-03～08-09，44 行旧分、候选日期、来源和有效证据均不迁移；旧 Gate 不替代 V3。七份已验 Daily 的自然日补窗恰好覆盖本窗。

## 1. 结论

本周最明确的纠错是：**MoE dispatch 的 tensor 能 reshape 成正确形状，不代表 route 仍指向正确的 token slot。** DeepSpeed 的 Tutel × TP 反例已进入 Ch21：切分前先恢复轴的逻辑身份，并按逐 token 的参考结果验收。EverOS 则从另一层说明，“没有错误”不等于“有进展”：单表维护在无异常地挂起时，进程探针仍可能正常；需要各表完成时间和从取句柄到执行的有界等待。

本轮新增审阅 5 个家族；另对 KServe、DeepSpeed、Dynamo 三个冻结发行家族及已有日级精确原证的 Shieldstral 定点核本窗差额，不重评分。上述 9 个家族的相关证据已审，1 项落实 Books、其余仅报告。此前三个未定位的旧档名称已在现有日级验收中找到精确身份；直接复用，不新增行。七份 Daily 不累加为候选总数；作者的测试或厂商结果不视为本机复现或生产保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七份 Daily §2/§5/§6](./_sources/RESEARCH.md#七个日窗)的 Research/News 切片 | 受阻 | 08-07 新增凌晨段历史目录未恢复；定点公告不代目录 |
| SRC-ANTHROPIC | 同七日 Research 与原窗口的日级观察 | 受阻 | 08-08 新增凌晨段历史列表未恢复 |
| SRC-GOOGLE-AI | 同七日 DeepMind 与 Research Publications，逐日记录不合并为同一目录 | 受阻 | 08-02～05 部分 Pubs 日级历史片；08-04 年级索引不具日级覆盖 |
| SRC-META-AI | 同七日 FAIR Research／Blog／Engineering 的真实专题切片 | 受阻 | 08-02/03/05 的 Research 历史片；具名发布不代完整历史片 |
| SRC-QWEN | 同七日，08-03 的正式稿按原日复用 | 受阻 | 08-07 Qwen Image 线索缺时段内官方历史卡，平台上架不作首公布 |
| SRC-DEEPSEEK | 同七日官网与已有官方具名原件 | 受阻 | 08-04 日级 GitHub 组织 API 配额限制照旧隔离，不重试 |
| SRC-MOONSHOT | 同七日官方 Blog、可用主站和已验具名稿 | 受阻 | 08-04 日级 GitHub 组织 API 原限制；模型服务商集成不代模型作者首稿 |
| SRC-TENCENT-HUNYUAN | 只复用日报旧档所见相邻日期和已经核准的历史具名记录，不请求、替代、重试或转交 | 受阻 | 全源停止；合法现成官档或限制明确解除才定点补历史片 |
| SRC-ZAI | 同七日 Research、模型和原作者 release 的实际日期片 | 已检查 | 限日报真正检查的专题、目录与档期 |
| SRC-BYTEDANCE-SEED | 同七日 Research、Publications 与可用日卡 | 受阻 | 08-03 页 1 最早至 08-06、分页未恢复；08-04 日级组织 API 原限制 |
| SRC-BAIDU-ERNIE | 同七日技术博客与实际可核发布 | 已检查 | 只复用实际主题与时段 |
| SRC-XIAOMI-MIMO | 同七日官网论文、博客与公开具名线索 | 受阻 | 08-03 Blog 有无日期项，08-04 日级组织 API 原限制 |
| SRC-MINIMAX | 同七日中英主站和旧 Agent Blog，H3 已验原证直接复用 | 受阻 | 迁站前部分 Agent Tech Blog 截面缺失，当前 Code 目录不代旧档 |
| SRC-ARXIV | 同七日 12 官方分类内主题检查、归属包络和精确版本；跨日按家族归并 | 受阻 | 08-03～06 部分早提交的具名条目无法确认公开自然日，详各日 §5；非零命中 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-11 → 08-04 Shieldstral → 07-09，核公告、作者模型卡与精确 v1/v2 必要差额 | 已检查 | 权重开放公告、旧 v1 和 v2 提交分开；不重评旧机制，不做安装或生产验证 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 精选首 10 仅年份；[Latest offset=9](https://allenai.org/research?o=9) 见 08-07 TutorMoments，接 [offset=12](https://allenai.org/research?o=12) 复用 07-28→07-13 下界；精读 TutorMoments 正文 | 受阻 | Latest 的日期卡不等于完整历史 Papers 目录；08-06 合作新闻非机制 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 与 [Blog](https://bfl.ai/blog) 08-20 → 08-04 Video → 07-23 两篇首稿 | 已检查 | 公开 API 和 Draft Mode 不替代可验证的生成方法、新实验对照或一般一致性保证 |
| SRC-PHYSICAL-INTELLIGENCE | 依既有全源停止，无新请求、替代、重试或转交 | 受阻 | 只在合法当期官方原件可得或停止明确解除时重开 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-01 Atlas → 07-28 R2S2R → 06-03 taxonomy；News 回至 07-21 SceniX | 已检查 | 仅日期化公开研究，非未公开模型推断 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 最晚本段 07-26 合作，前一 2025-07-03 | 已检查 | 不从算力承诺推模型设计 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 10-05 Beam → 2025-08-09；不请求 Newsroom | 受阻 | 可读 Blog 不代 Newsroom；后者依停止条件隔离 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见目录止于 03-10 launch | 已检查 | 无当窗相关研究卡，不推未公开工作 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-31 → 07-10；[News](https://thinkingmachines.ai/news/) 08-24 → 07-30 → 07-15 | 已检查 | 属前后邻窗，不从下游支持重定首公开 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-13 → 08-07 Multi-Agent Systems → 08-05 Prime Agent → 07-22，并核 prime-rl v0.8.0 | 已检查 | 博文 08-07 与发布 tag BJT 08-08 同家族、不同事件；09-03 带数值公告不倒灌 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-10 → 08-05 Daiwa → 08-03 Namazu API → 07-31，核 Namazu 正文 | 已检查 | 前者为行业合作，后者为既有模型产品/内部数据适配，均没有本窗可诊断的系统机制差额 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 的 06-11 公开研究卡及前后邻段；复用 [Updates](https://recursive.com/updates) 已获目录 | 已检查 | 可见目录不代表全部历史；不触达已停止精确 API |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 08-10 serving → 07-21 V1 → 07-18；[Publications](https://www.mindlab.im/publications) 08-15 V1 → 07-17 LongStraw | 已检查 | 08-10/15 和 07-21 都在窗外；不访问已禁 HF 页 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention p1](https://github.com/SandAI-org/MagiAttention/releases) 的已获快照 | 已检查 | MAGI-1 无公开 Release；MagiAttention 1.1.5 的 08-03 commit 非 09-15 发行，不把普通 commit 投入候选 |
| SRC-EVERMIND | [官网](https://evermind.ai/) EverCore 及 [EverOS Releases p2](https://github.com/EverMind-AI/EverOS/releases?page=2) 内 1.2.2/1.2.3 原文、相邻 1.3.0 及 1.2.1 | 已检查 | 不访问已停递归树 API；限定运行／数据／防御条件，不复现路径越界 |
| SRC-METR | [Research](https://metr.org/)、[Updates](https://metr.org/blog/) 08-14 → 07-28；[Notes](https://metr.org/notes/) 08-14 → 07-24/22 | 已检查 | 无当窗日期化技术稿，不把专题首页新闻方向视为首公开 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) 2.14.0（09-03 BJT）→ 2.13.0（07-09 BJT） | 已检查 | CI 构建、补丁提交与 release 分开 |
| SRC-MEGATRON-LM | [Releases p1/p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 0.19.0（08-20 BJT）→ 0.18.2（07-21）→ 0.18.0 | 已检查 | 无当窗独立 Core release，不碰既有限制的 #4556 API |
| SRC-DEEPSPEED | [Releases p1](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.5 → 0.19.4 → 0.19.3，核改变 TP/ZeRO 和 dispatch 正确性的精确原证 | 已检查 | 旧同件不重评分，普通 CI 和日常重构不入选 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) 0.9.0（08-14）→ 0.8.0（06-01） | 已检查 | 上下游 trainer 发行不等于 verl 发布 |
| SRC-VLLM | [Releases p1](https://github.com/vllm-project/vllm/releases) 0.27.1 → 0.27.0（08-11 BJT）→ 0.26.0（07-27） | 已检查 | Prime-RL 换依赖到 0.26.0 不形成 vLLM 新事件 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) 核 0.5.17，前一 0.5.16（07-25），本轮只读 spec-v2 核心及 Known Issues/升级边界 | 已检查 | 确认撤回项未交付；不把依赖、日零模型支持或未看 PR 计作独立增量 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) 3.8.0（08-29 BJT）→ 3.7.1（06-18） | 已检查 | 不混同 Triton 推理服务器 |
| SRC-FLASHINFER | [官方 release](https://github.com/flashinfer-ai/flashinfer/releases) 窗两界 0.6.17（08-11）与 [0.6.16](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16)（07-31）；核公开包邻段 | 已检查 | SGLang 本次 pin 的 0.6.15.post1 是 07-21 交付，不按依赖升级变成新首发 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) Core 2.31.2（08-11）→ 2.30.7（06-05）；nccl4py 0.4.1（08-12）→ 0.3.1（06-12） | 已检查 | Core/Python wrapper 与 build 分开；无递归树查询 |
| SRC-HF-TRANSFORMERS | [Releases p2](https://github.com/huggingface/transformers/releases?page=2) 5.15.0（08-10）→ 5.14.1（07-16） | 已检查 | 08-10 的 API/默认设置不前移；不打开已停 PR/API |
| SRC-KSERVE | [Releases p1](https://github.com/kserve/kserve/releases) 0.21.0-rc0 → 0.20.0 → 0.20.0-rc1 → 0.20.0-rc0 | 已检查 | RC 支线和 GA 分清，只核装配与存在性兼容，不等于生产服务 readiness |
| SRC-RAY | [Releases p1](https://github.com/ray-project/ray/releases) 2.57.0（08-11）→ 2.56.1（07-18 BJT） | 已检查 | 08-10 UTC 构建时间不是 release 时间 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 顶端 07-29 BJT GA，前为 05-29 RC | 已检查 | SDK 版本与规范发行分开，已停精确 API 不碰 |
| SRC-OPENREVIEW | 只复用 [08-04 SARE](../../08/04/README.md#5-缺口与下一步)、[08-06 MemArena](../../08/06/README.md#5-缺口与下一步)、[08-08 SiPE](../../08/08/README.md#2-来源覆盖) 停点 | 受阻 | 历史公开日／同版可见性；不重试明确停止的请求，不扫会议全站 |
| SRC-TENSORRT-LLM | [08-04 Daily](../../08/04/README.md#2-来源覆盖)复用 GB10 原线程；发行 RC23（08-01 BJT）→ RC24（08-12） | 已检查 | 只保具名线程实测及 RC 边界；不触达旧停 API |
| SRC-JAX | [08-04 Daily](../../08/04/README.md#2-来源覆盖)具名 jax-triton #429/#430 | 已检查 | 相同 patch-id 的未合并方案不多计 |
| SRC-KUBEFLOW | [08-04 Daily](../../08/04/README.md#2-来源覆盖)具名 Pipelines arm64 #13957 | 已检查 | 单节点自建测试非发布，不改控制语义 |
| SRC-LLAMA-CPP | [08-03 Daily](../../08/03/README.md#2-来源覆盖)的 DeepSeek V4 DSpark 运行时与导出归并 | 已检查 | 直接复用该日独立结果，不重跑 |
| 表外：[Dynamo](https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.1) | 旧同件 v1.3.1 精确 tag 与发行边界 | 已检查 | EFA / 模型特定故障，不外推所有集群或包形态 |

其余按需来源没有具名触发。查得的公开日期字段、代表性排除与逐日复用凭据见[本周记录](./_sources/RESEARCH.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EverOS 1.2.2／1.2.3](https://github.com/EverMind-AI/EverOS/releases/tag/v1.2.2) | 2026-08-05 | 按表维护进展与进程活性拆开，阻塞也有截止时间；同家族 08-07 补跨阶段挂起与重试隔离；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 具体 LanceDB、维护调度与超时反例，不再扩写 Ch67/77 的监控和派生维护职责 |
| [Prime Agent](https://www.primeintellect.ai/blog/prime-agent) | 2026-08-05 | 运行轨迹产生的小修订可异步规划、只在 turn boundary 提交，并与只读基底指令和持久 harness 状态拆开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 作者对照没有隔离 refine 的长期增益；回滚记录不认证权限或外部效果可撤回 |
| [Prime Intellect：Multi-Agent Systems in PRIME-RL／v0.8.0](https://www.primeintellect.ai/blog/multi-agent-systems) | 2026-08-07 | 一个完整 Episode 可承载分角色 traces；同 source task 比 proposer，同 proposed problem 比 solver；08-08 为软件发行事件；2 + 2 + 2 = 6 | 标准完成 | 仅报告 — 运行时明确统计分母的一个实现，不改写 [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的分组与约束链 |
| [Ai2：TutorMoments](https://allenai.org/blog/tutormoments) | 2026-08-07 | 在专家挑选的真实前缀处分叉，用同一模拟协议区分不帮、过度帮与应提高挑战，介入质量与最终成功分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告 — 所测为单一教育场景的决策代理而非学习效果，缺可采用到其他人机协作场景的反事实 |
| [SGLang v0.5.17](https://github.com/sgl-project/sglang/releases/tag/v0.5.17) | 2026-08-08 | 分别 graph-capture draft、verify、extend 仍可能在阶段之间被 host 同步和元数据工作限速；2 + 2 + 2 = 6 | 深入完成 | 仅报告 — 特定 spec-v2 受限 profile / greedy 回归；加深核该版兼容和交付反证，不推广通用 SLO |

## 4. 证据与知识整合

### [EverOS 1.2.2／1.2.3](https://github.com/EverMind-AI/EverOS/releases/tag/v1.2.2)

在 1.2.2 的 *Added*、*Changed*、*Fixed*，LanceDB 的乐观压实与持写锁的旧版本回收分开；完成进度按表/类型维护，不能被其他表冲淡。写操作的截止时间覆盖取锁及持锁工作，handle resolution 与维护任务本身也需要边界。作者的 21h soak 在旧组合测到 16 次成功／547 次冲突，支撑被写入反复抢占的案例，不是其它存储引擎的阈值。HTTP 200 表示进程探针，`cascade.healthy` 另给派生索引就绪证据；探针读失败时 counters 是未知而非零。

[1.2.3](https://github.com/EverMind-AI/EverOS/releases/tag/v1.2.3) 的开篇与 *Fixed* 报告一表 100 分钟无回收而旧探针仍绿，补全覆盖更多挂起点。重试的 sleep 不占 `engine_sem` 槽，既不宣称每种故障都可恢复，也避免只有失败尝试占满整个系统。安全段只采防御：不可信 display name 不直接拥有储存路径权限；净化带来名称碰撞，不能充当稳定 ID，旧名称清理须跟随不变身份。该版并未彻底解决所有名称碰撞或大簇迟到索引；不复制异常输入、重放或部署调试配方。

### [Prime Agent](https://www.primeintellect.ai/blog/prime-agent)

读 *Architecture*、*Orchestration*、*Self-Improvement via the Continual Harness*、*Evaluating Prime Agent*。可变对象是 prompt notes/skills/memory/sub-agent spec 而不是底层指令；持久 kernel 状态与写盘由同一 harness 管，后台只产拟议修改，应用与提示重建在下一 turn 交界，历史支持撤回 harness 修订。相对每任务重启的 RLM，存在可持久积累、同时也会累积错误的分支。作者给 ARC-AGI-3、长上下文、程序任务的 harness 比较，部分不同模型/官方基线混用，又未做等预算有无 refine 的分离；能采用实现分工，不能把测试差额全归它或说保存轨迹即证明良性。运行历史可申请回退本地 harness，不会倒转已执行的副作用。

### [Prime Intellect：Multi-Agent Systems in PRIME-RL／v0.8.0](https://www.primeintellect.ai/blog/multi-agent-systems)

作者 08-07 稿 *Agent*、*Env*、*Proposer-Solver* 让角色是否参与学习与 episode 如何执行分开；所有完成的角色行为进入同一 Episode，不代表可共享奖励统计。[v0.8.0](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.8.0) 与 [#3138](https://github.com/PrimeIntellect-ai/prime-rl/pull/3138) 的精确实现按 `agent_name` 分角色、另为声明角色按 episode 分桶。一个给定 source task 下 proposer 相互比较；solver 只和同一提议问题的其他尝试比较；singleton 或等分组无有效本组优势。作者的分组检查与早分支 2 GPU、Qwen3-4B 三步 smoke 不能证明收敛、跨角色泛化或更强样本效率。tag 中 NIXL/ModelExpress 另有交付，但不使用 09-03 后续文章的速度作本窗数据。

### [Ai2：TutorMoments](https://allenai.org/blog/tutormoments)

正文 *How TutorMoments works*、*Results*、*Limitations and next steps*：专家按真实教学转折挑 cut point，各模型从同前缀与模拟学生再互动五轮。教师定义何时帮助或提高要求；独立 LM scorer 读实际行动，分开三尺度。七个模型的普通提示与知道测量目标的提示对照显示提示可提高指标，但 scorer 对 rigor 较噪，标注底池 260 rigor 对 738 scaffold，实验重新平衡而非自然发生率。真人参考来自有改进余地的选例，不能据分数声称取代人或学生学会；“策略知道怎么判”也不是无盲区的 outcome 评价。

### [SGLang v0.5.17](https://github.com/sgl-project/sglang/releases/tag/v0.5.17)

[正稿 #32219](https://github.com/sgl-project/sglang/pull/32219) *Motivation*、*Modifications*、*Speed Tests and Profiling*：spec-v2 的 draft/verify/extend 各自 graph 不消除图间 CPU 操作；KDA 允许跳过这一配置不消费的 CPU 序列长度，hybrid-linear 相关路径削减逐步 mask 元数据并减少准备发射。KDA hybrid 相邻优化链的 B200 TP4、bs=1 局部 trace 约 0.5ms/step 原同步开销不等本 PR 端到端 TPOT；作者用 H20-3e TP4、8 固定 prompt × 256 greedy tokens 分别验证 Qwen3.5 GDN MTP 和 Kimi-Linear plain CUDA graph 的有限行为一致，不能据此认证所有 KDA MTP、采样、模型或高并发收益。Release 的 *Known Issues* 明确 FlashInfer RMSNorm+quant 融合 landed 后回退、NemotronH 暂关 breakable graph。它们不算上架能力，同类配置可保原路径。

### 冻结家族定点补证，不重复评分

- [KServe v0.20.0-rc1](https://github.com/kserve/kserve/releases/tag/v0.20.0-rc1)（BJT 08-04）列新 TLS flag、序列化 KV 配置转义、v1alpha2 InferencePool CRD 缺失时跳过相关 reconcile；[GA](https://github.com/kserve/kserve/releases/tag/v0.20.0)（BJT 08-06）与 RC 是同一交付家族，不把分支构建或旧发现日期当发行。缺 CRD 时不管理相应资源只是一条共存兼容条件，不代表 service ready、TLS 已完成握手或 KV 已传输；保持版本／CRD／sidecar 条件，不改 Ch53/61 的 readiness 机制。
- [Mistral Shieldstral](https://mistral.ai/news/shieldstral/) 的 08-04 开放权重公告与[作者 1.0-3B 模型卡](https://huggingface.co/mistralai/Shieldstral-1.0-3B)确认一份可部署制品的发布声明。`SF-2026-ARXIV-2607-25857` 有[旧日 v1 证据与六分](../../07/_sources/daily-20260729/source-review-batch-12-v2.1.json)，本窗不重新评分或重定位首公开。精确 v2 的正文段落对照只发现补署名，不把 08-04 UTC 修订提交当日级论文公开或重要机制修订。当前模型卡标明训练输入至 32k，与理论 256k 容量不同，并明确语种、域、数据及长文档局限。只作防御过滤，分数不等跨政策概率校准或副作用授权，未实测部署。
- [DeepSpeed v0.19.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.4)（BJT 08-06）：[#8167](https://github.com/deepspeedai/DeepSpeed/pull/8167) 审 ZeRO-3 + AutoTP 推理适配，[#8168](https://github.com/deepspeedai/DeepSpeed/pull/8168) 精确区分 DP shard gather 与 TP 局部张量重建，DP-only 导出能漏掉 TP 片，训练 rank 文件不等于部署布局；[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 已覆盖全局坐标和部署制品三层验收。另 [#8195](https://github.com/deepspeedai/DeepSpeed/pull/8195) 与 [tag `sharded_moe.py`](https://github.com/deepspeedai/DeepSpeed/blob/v0.19.4/deepspeed/moe/sharded_moe.py#L694-L717) 支持 `view(E,C,M)` 必须先于 `drop_tokens(..., dim=1)`，否则形状合法也可能丢了语义轴。作者在有 Tutel 的两卡本地用 dense 参考对拍，CI 跳过该专项；不挪用同 PR 其它 native 优化的性能。独立写后的落点是 `MODEL-MOE` [Ch21 Packing 与 Grouped GEMM 之间](../../../../books/part-02-model/21-moe.md#expert-parallelism-为什么需要-all-to-all)，已由非写入者读回。
- [Dynamo v1.3.1](https://github.com/ai-dynamo/dynamo/releases/tag/v1.3.1)（BJT 08-06）的 *Summary* / *Known issues* 把 GB200 上 SGLang + AWS EFA 的 KV-transfer 卡住与 EFA image 的 NIXL wheel 相容性限制在该组合；另外同版本 crates.io 的特定 feature 编译失败，不等于默认构建、容器或 wheels 失败。认证 release、TD engine、通信 runtime 与制品类型必须分开，不因宣布版本成功就签全部运行时稳定。

## 5. 缺口与下一步

没有未完成的可执行项。以下为本窗终态保留项，不用于正面证据、不进入 Books、不支撑无遗漏判断；出现指定材料时仅定点重开：

- [七日 §5 的逐源与具名停点](./_sources/RESEARCH.md#七个日窗)维持：只接受对应窗口的历史官档、可靠同版公开记录或可信日期原件；已明确停止的混元全源及 OpenReview/HF 特定请求不换路、不重试。对于部分 arXiv 早提交和缺失公告片，不以提交日或搜索发现日补造；材料到达后只能重开受影响家族。旧 Tangent artifact 可恢复时仅重开 artifact／可复现命题，论文和旧归属不因仓库为空重审。
- [Physical Intelligence](https://www.pi.website/) 全源、Reflection Newsroom：既有停止；仅授权的当期原始快照或限制明确解除才恢复。Reflection 的独立 Blog 不是代替。
- [Ai2 Papers](https://allenai.org/papers) 仅提供精选及年份，不足证明目标期原始 Research 发布全部可见。只重开能证明 08-02～08-08 主线材料的当期官方日级目录或具名正文。

窗外：旧周报 08-09 的版本、论文旧行和已验处置保留在旧档，不挪入当前新增候选；相邻版本日期及归属见[对照](./_sources/RESEARCH.md#冻结旧档)。

## 6. 复核

复核者：`/root`（未撰写本周研究与初稿）；Ch21 写后由非写入者 `/root/w32_recover` 实际读回。

结论：通过

逐项核新增家族及冻结家族的发行／修订差额，抽查近邻回退、日级已验排除和跨时区发布条件。确认 Shieldstral 新公告不是论文新机制，TutorMoments 的教育实验不能主张通用系统覆盖，SGLang 撤回路径不得视为已交付。复核 Ch21 的 token slot 容量轴与参考对拍，保留专项 CI 限制及旧 44 行分数和日期。
