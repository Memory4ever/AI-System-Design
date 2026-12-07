# 第59章 Model Registry

**Knowledge Tree:** Part VI AI Infrastructure：从工具到平台
**Stable Knowledge Node ID:** `PLATFORM-MODEL-REGISTRY`
**Legacy Chapter:** Ch55
**Status:** 本版定稿

**Roadmap Intent:** 模型资产、版本、元数据和血缘管理。

## 本章要回答的问题

为什么把 checkpoint 放进 object storage 还不够？Model Registry 管理的是二进制文件、模型名字，还是一个可验证的部署承诺？

本章的核心判断是：**Registry 是模型身份与证据的索引。它把不可变 artifact、训练 lineage、评估结果、批准状态和部署引用绑定起来，但不替代 artifact store，也不主动编排 workload。**

[第 58 章](58-kubeflow.md)把训练、评估和服务连成生命周期，却还没有回答为什么三者看到的是同一个模型。对问答服务 `R2`，主线是从[可变路径](#文件路径不能承担模型身份)收紧到[实际行为组成](#identity-必须覆盖模型行为)，再看[冻结版本怎样获准部署](#一次-promotion-的状态转换)。沿这条线即可判断评估用了什么、批准了什么、上线时要核验什么；走完可先读[小结](#小结)。

遇到特定约束再深入：看不到权重时读[黑盒 provenance](#黑盒服务的-provenance-只能形成统计证据不能替代-artifact-lineage)；重新导出或合并时读[变换产生的新身份](#adapter-与合并产物一次变换产生一个新身份)；第三方复用时读[产物准入](#资产准入还要检查可执行组成与隐含载荷)与[生产者、消费者各自的证据](#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代)；同源版本增多时再查[物理共享与独立恢复](#物理共享不能合并逻辑模型身份)。这些是发生额外变化时的分支，不是每次注册的必做清单。

## 文件路径不能承担模型身份

单人实验只需把产物交给下一次本地运行时，用一个约定目录就够了。跨团队发布若仍沿用该路径，问题是路径可不变，内容却能变。朴素方案常用：

```text
s3://models/team-a/llm/latest/
```

这里至少有四个不确定性：

- `latest` 是否发生过覆盖？
- 目录中是否同时包含 tokenizer、config、adapter 和 quantization metadata？
- 该产物来自哪次训练与哪份数据？
- 当前线上服务加载的是目录的哪个时间点？

第 35 章已经把 checkpoint 定义为可恢复、可转换的训练资产。进入平台后，还需要一个 deployment artifact contract，把 source checkpoint、转换过程和 runtime artifact 区分开。

## Registry 的逻辑模型

可以用以下关系理解：

```text
RegisteredModel
  └─ ModelVersion (immutable identity)
       ├─ artifact references + digests
       ├─ tokenizer / config / adapter identity
       ├─ source run and dataset lineage
       ├─ evaluation evidence
       ├─ compatibility metadata
       └─ deployment status / references

Alias or Channel (mutable pointer)
  └─ points to one ModelVersion
```

`ModelVersion` 应不可变；`candidate`、`champion`、`production` 等 alias 可以移动。若部署只记录 alias 而不解析并固化实际 version/digest，事后就无法重建行为。

这里不可变的是版本指向的 artifact 组合及其内容身份，不是把所有治理 metadata 永久锁死。补充评估、追加批准或更正描述，不必假装生成了新权重；但要保存证据版本、执行者与历史，不能覆盖旧结论后仍声称审计可复现。反之，weights、tokenizer、adapter 组合等行为组成变化，应产生新身份并重新绑定证据。[MLflow 的版本工作流](https://mlflow.org/docs/latest/ml/model-registry/workflow/)也区分版本与可编辑 aliases/tags/description；是否真正冻结底层 bytes，仍须由 artifact store、digest 与准入策略共同落实，不能仅凭一个版本号推定。

## Identity 必须覆盖模型行为

对 LLM，单纯 weight digest 不够。可部署身份通常至少包含：

```text
model_identity =
  weights
  + architecture config
  + tokenizer and special tokens
  + chat template
  + adapters and merge order
  + quantization scheme and calibration
  + runtime compatibility contract
```

同一 checkpoint 配不同 tokenizer 或 chat template，logits 与行为会变化；同一 LoRA adapter 应用到错误 base model，shape 可能可加载但语义错误。Registry 必须能够表达这些组合关系。

把 `R2` 写进 Registry 时，团队先锁定一份 manifest：基座、adapter、tokenizer 与 chat template 等各自的身份和适用 runtime，连同训练 run、输入与转换记录。评估回执引用被测组合与实际环境，而不是候选别名；服务部署也按冻结引用读取，并由运行时回报实际加载的组合。如果另一个基座恰好能加载同一 adapter，能运行只说明至少满足了一部分兼容条件，不能继承 `R2` 的评估回执。

## Registry 与 Artifact Store 的边界

Artifact store 保存大对象，Registry 保存 metadata 与引用：

| 系统 | 优化目标 |
| --- | --- |
| Object store | durable bytes、throughput、retention |
| Registry | identity、query、lineage、policy、status |

把大权重存进 Registry database 会使 metadata control plane 被数据传输拖垮；只存 URI 而没有 digest，又无法验证内容未被替换。合理设计是 URI + content digest + provenance + access policy。

Kubeflow 官方当前也明确 Model Registry/Hub 是 passive metadata repository，不是主动 control plane。部署 controller 可以读取 Registry 决策，但 Registry 不应自行创建 GPU workloads。

## Evidence 而不是“分阶段按钮”

模型升级不能只做 `old → new` 二选一。每个能力与接口应分别决定 retain、port、refresh 或 retrain：权重兼容说明 artifact 能加载，行为兼容说明关键契约未破坏，evaluation compatibility 说明分数仍可比较，三者不可互相替代。Registry 保存 upgrade plan、迁移证据和 rollback target；全面重训在差异过大或 lineage 不可信时仍是清晰基线。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20918 -->

传统 registry 常提供 stage 字段。真正的 production promotion 应由 evidence 支撑：

- offline quality/evaluation suite；
- safety 与 policy checks；
- artifact conversion 的 logits regression；
- target hardware/runtime compatibility；
- owner、approval 与风险例外；
- canary/shadow 的线上证据。

Stage 只是状态；状态转换的输入、执行者和时间才构成可审计决策。

## 一次 Promotion 的状态转换

```text
registered
→ validated
→ approved
→ deployed-canary
→ serving
→ deprecated
```

这描述的是一次面向特定环境的发布记录，不是给 `ModelVersion` 强加唯一全局状态：同一版本可以已在 staging 服务、仍在 production 做 canary；全局批准也不等于每个环境都部署成功。Registry 索引批准与发布引用，部署 controller/在线验收再按环境、service revision 和实际 digest 回写观测证据。只移动 `production` alias 代表意图变化，不证明 Pod 已加载、流量已切换或旧 revision 已排空；这些事实须由后面的 Serving 机制确认。

在本例中，`R2` 已通过离线门并不允许直接取代 `R1`。授权记录只允许在目标环境做小流量验证，关联 `R2` 的实际版本、证据版本和负责放行的一方。若开始验证前候选 alias 已指向其他版本，要么仍按已批准的冻结版本执行，要么回到审批，不能把旧批准转移到新指向。回滚也要按 `R1` 的冻结引用找回可读取的产物和兼容 runtime；移动 alias 无法恢复已删除的底层 bytes。

转换应采用 compare-and-set 或明确 version precondition，防止两个审批或发布流程覆盖彼此。Mutable alias 需要审计日志和 rollback target。

删除也不是简单删文件：必须先检查 deployment references、retention/legal hold、下游 derived artifacts 和 reproducibility requirement。

### 发布权限也属于资产交付合同

<!-- body-source:SF-2026-ARXIV-2606-22593 -->
registry 的 release authority 不是 package presence；必须测量谁能发布、撤回、覆盖 metadata，以及 registry mediator 是否保留身份和审计链。 这项变化只在 exact-v1 披露的 workload、状态身份和评估合同内成立；公开 registry metadata 只能观察可见 authority，不证明离线凭据、组织流程或未披露 compromise。 因此旧路径在这些新增约束不存在、证据条件不足或失败回退被触发时仍然成立，不能被新的局部结果静默覆盖。

从平台设计看，要保存的不只是“仓库里有这个包”，还包括发布主体、其授权范围、被操作的version/alias及批准证据。能上传候选权重不应自动得到移动production alias的权限；同样，撤回一个版本也不能静默删除仍被线上revision引用的恢复对象。权限检查与实际状态转换应指向同一对象和前置版本，否则先验某个旧alias、后操作已变化alias，会留下检查与使用之间的空隙。这是本章的交付边界，访问与撤回策略的完整机制由第72章负责。

## Trade-off

强制所有 metadata 完整后才能注册，可提高治理质量，却会阻碍探索阶段；允许任意 tags 灵活，但会产生不可查询的 metadata 方言。

一个实用策略是分层 schema：

- 核心字段强约束：identity、owner、digest、source、format；
- lifecycle 字段按阶段逐步必填；
- domain-specific metadata 允许扩展，但需 namespace 与版本；
- promotion gate 比 initial registration 更严格。

## 黑盒服务的 Provenance 只能形成统计证据，不能替代 Artifact Lineage

文件 digest、签名和构建记录适合可取得 artifact 的部署；第三方黑盒 API 无法直接提供同等证明。此时可以用
一组经过稳定性、鲁棒性和区分度筛选的 probes，估计服务输出是否仍落在某个候选模型的决策区域，并把结果作为
behavior-sensitive provenance evidence：

```text
declared service revision
→ versioned probe set and evaluator
→ response distribution / decision-region evidence
→ statistical match with uncertainty
→ promotion or escalation decision
```

这个分支补足的是“无法读取权重时怎样发现身份漂移”，不是证明模型所有权或字节等价。蒸馏、代理转发、probe
泄露、采样设置和 API 后处理都可能产生误判；Registry 必须保存 probe version、调用配置、置信区间与复验条件，
并与供应商声明、attestation 和运行审计并列。可访问 artifact 时，签名/hash 仍是更直接的 baseline；黑盒匹配
不足或结果冲突时应停止自动 promotion，转人工或要求更强 provenance。

<!-- source-family:SF-2026-ARXIV-2607-25880; daily-trace:papers/2026/07/29/README.md -->

文件身份无法解释的 drift，可以用版本化的行为指纹补充观测。例如在固定 structured-action / tool schema 下，
重复采样模型的类别策略，并用预先校准的统计检验与可信 reference 比较；这比自由文本相似度更少受措辞变化影响。
但 receipt 必须同时绑定 template 与 schema revision、hidden prompt、sampling configuration、query budget、reference
population、显著性阈值和测试实现。少任一项，都无法区分 model drift、wrapper change 与测量条件变化。

行为指纹是 revalidation trigger，不是权重、provider 或所有权证书。同一权重经过 wrapper 或低比特量化后可能被拒，
不同实现也可能在有限 probes 上碰巧通过；知道完整 probe 的服务方还可能重放目标分布。因此 Registry 应把指纹结果与
digest、lineage、部署 receipt 和独立 evaluation 并列保存：变化时阻断 promotion 或启动重评，不能仅凭接受或拒绝
裁定模型是否被替换。

### 从固定 Challenge 到 Query-varying 流量：黑盒身份只能逐步累积证据

预先设计的一组 probes 适合周期性验收已知服务，却会改变输入分布，也可能被服务识别并针对性适配。真实流量中的 query
不断变化时，Registry 需要另一条被动证据链：由冻结的 proxy model 读取黑盒响应，把 token hidden states 做时间聚合，再用带
正则的多类线性 probe 产生单次 posterior；跨独立 query 的 evidence accumulation 才逐步提高区分度。Registry 保存的不是
“模型已被证明是谁”，而是 `candidate set + proxy/probe revision + query distribution + evidence epoch + query budget +
calibration + confidence/abstention`。

这种方法把一次响应的弱统计信号变成可审计的累计身份 sensor，但它没有获得 artifact authority。closed-set 分类会把未知模型
硬塞进已知候选，蒸馏、路由、temperature、wrapper 和多个 provider 混合也会改变表示；同一 query stream 的相关性还会让朴素
Bayesian 累积过度自信。因此低置信或分布漂移时必须输出 Unknown，并回退 provider attestation、签名 artifact、固定 challenge
probe 或人工复验。Trace 章节负责保存调用证据，Security 章节决定异常后的权限处置；两者都不重定义模型身份。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-10794 -->

### 私有权重 Artifact 可以增加 Behavior-sensitive Proof

digest 能确认公开字节完全一致，却无法让不暴露权重的服务证明自己运行了预期模型。对行为敏感的 adversarial probes 配合隐私保护证明，可以补充 registry 的远程身份验证；它只能证明被探测行为与承诺模型一致，不能证明完整权重等价，也可能受蒸馏、转发和 probe 泄露影响。因此行为证明应与 artifact digest、attestation 和运行证据并列，而不是替代它们。
<!-- source-family: arxiv:2608.27954v1; semantic-body-binding: private-model-behavior-sensitive-proof -->

若能白盒读取权重与 activations，provenance 还可以增加一个 family-level sensor：对 harmful/harmless prompts 的最后 token hidden states 求 centroid 差，逐层归一后聚合中间层拒绝方向，再用方向相似性或 SimHash 检查候选是否接近某个参考家族。这里的对象是安全行为相关的表示几何，不是黑盒拒绝率，也不是 digest；量化、adapter 或微调后保留方向，只说明某个受测行为子空间仍相似。Registry 应把参考 revision、prompt 人口、层集合、精度与阈值保存为派生证据，不让这个 sensor 获得身份认证或 promotion 权限。

[受限原始证据](https://arxiv.org/html/2602.09434v1)中的高 top-1 是已知家族 closed-set 识别，样本内阈值不构成未知家族校准；部分 SFT/merge 的相似度低于正文概括，pruning 与 distillation 也会削弱方向。针对拒绝子空间的定向擦除尚未测试，所提 ZKP/escrow 不是已实现的私有权重绑定，白盒访问更不能直接移交为未知 API 的归属证明。故该分支用于触发 provenance 调查与补充回归，而非判定安全 tampering 必被发现；证据冲突或参考人口越界时，仍保留签名、artifact digest、可信运行证据和人工审查。<!-- source-family:SF-2026-ARXIV-2602-09434 -->

## Byte integrity 与 Behavior integrity 必须联合验收

签名和 content digest 可以证明拿到的 bytes 是否等于已批准 artifact，因而是存储、传输和部署前验证的第一道门；但它们不能说明一次微小、未经授权的权重变化会影响哪类决策。反过来，有限行为 canary 能发现指定语义面的漂移，却无法穷举模型行为，也不能证明未命中的 bytes 没有变化。模型完整性因此需要两类 owner 并列：artifact pipeline 验证签名、hash 和 provenance，evaluation owner 对高风险决策面执行版本化 canary；任何一侧不一致都把 artifact 留在 quarantine，而不是继续 promotion。

部署后少量 bit changes 的受限攻击实验表明，在保持一般输出近似正常时，定向立场仍可能持续偏移。这证明“通用 sanity check 通过”不能替代权重完整性与定向回归，但不证明任意硬件、模型或 bit budget 都存在相同攻击面，也不能估计真实供应链发生率。更强 gate 会增加 canary 维护、误报和发布延迟；若 artifact bytes 可端到端信任且模型只用于低风险离线实验，digest-only 仍可作为较低成本基线。

<!-- source-family:SF-2026-ARXIV-2607-25227 -->

## Adapter 与合并产物：一次变换产生一个新身份

接下来把身份合同用于会继续产生新权重的路径。Adapter导出与模型合并都必须形成可追溯的新revision；来源与额外审阅记录见章末，决定能否采用的实验边界仍随机制保留在正文。

### Adapter 从文件变成 Policy Revision

少量 adapter 时，把 LoRA 文件挂到 base model 上已经足够；当训练持续产生大量 policy variants，文件身份却
不能回答“哪次 rollout 产生了它、何时可服务、哪些 working sets 已激活”。更完整的 managed unit 应拆开：

```text
mutable training adapter + optimizer / rollout state
→ immutable exported adapter revision
→ policy record + rollout / evaluation lineage
→ catalog-visible but not necessarily resident
→ CPU cache → GPU batch → readiness
→ serving exposure, retirement or rollback
```

Catalog addressability、CPU/GPU residency 与 request readiness 是三种状态；“能命名百万 revisions”不等于单机
同时加载百万 adapters。Export 还必须绑定 base、rank、target modules、layout/conversion 与 runtime compatibility，
并在 files 和 metadata 原子可见后才允许 exposure。预热可以降低 cold activation，却会挤压 warm tenants；packed
layout 减少 object fanout，却可能形成 runtime lock-in。因而 Registry 拥有 immutable policy identity 与 lineage，
runtime 拥有 cache/activation，scheduler 拥有 admission，training worker 仍拥有未提交的可变状态。MinT 的
作者系统为这条分层提供了实现证据，但不证明 catalog population 等于并发 residency，也不提供跨 runtime
format portability 的通用保证。

### Distributed Model Merge 需要把 Replication 与 Merge Strategy 分层

权重平均、task arithmetic 等 merge strategy 不能被一般地假定为同时满足交换、结合与幂等；即使某种算式满足其中一项，也不等于它能直接成为CRDT operation。更稳健的两层结构让外层 CRDT 只复制有唯一身份的贡献集合，所有 replica 再以同一排序、strategy revision 和参数执行 deterministic merge：

```text
immutable contribution IDs
→ conflict-free replicated contribution set
→ deterministic ordered merge strategy
→ merged artifact + lineage
```

外层可保证相同贡献集合最终收敛，却不能证明 merge 后模型质量，也不能让非确定 kernel 自动可复现。它增加 metadata、重复计算和 contribution retention；单写者 registry 或集中式 merge 仍更简单。Promotion 必须继续由独立 evaluation 决定，而不是由 replica convergence 授权。

一个标量例子足以区分这两层：合并算子若为两两等权平均，`merge(merge(0,2),4)=2.5`，但`merge(0,merge(2,4))=1.5`，尽管任意两项交换顺序都不变。复制集合只保证各方拿到`{A,B,C}`；计算层还须约定一次性三方平均，或固定同一归约顺序和权重。重收到A也不应再加一次贡献，因此贡献ID的去重先于数值合并；这些条件仍不判断合并模型的质量。

<!-- source-family:SF-2026-ARXIV-2605-19373 -->

### 合并后的能力回归与 MoE Router Calibration

即使是更简单的冻结 base + LoRA delta 合并，也不能只测合并后在原训练目标上保留了多少能力。Adapter 可能同时表现出从未作为训练目标的 held-out 行为；与不携带它的 partner 合并时，这些行为可能比显式训练能力更早消失，反过来，共有的行为可能继续保留。Registry 应把 merge parents、权重、方法与 digest 形成新 artifact identity，并让独立 Evaluation 对**原训练目标和未训练但可观察的重要行为**分别回归，尤其不能把某项危险行为消失当作其他风险也已消失。两套切片增加评测和误报成本；单一可信 adapter、无需合并时仍保留原 artifact 作为最直接基线。现有实证仅覆盖固定 base 上 LoRA-space 合并、两个测试床和所列模型家族，不证明全模型权重插值或未知行为可被完备枚举。<!-- semantic-body-binding:SF-2026-ARXIV-2609-24504 -->

把两个 dense checkpoint 合并后，registry 至少可以用贡献集合、merge strategy 与结果 digest 标识新 artifact；MoE
还多了一层非线性 routing state。即使 expert weights 的合并可复算，合并后的 router 也可能不再把 token 分配到原本承担
相应能力的 experts。因而 promotion identity 应进一步绑定 `merged weights + router calibration data/revision +
expert-assignment regression + load-balance evidence + source-model fallback`。Merge job 只产生候选权重和 calibration proposal，
registry 保存 lineage，Evaluation gate 才能决定该组合是否可发布。

额外校准能修复一部分 routing drift，却会增加数据选择、router overfit、能力迁移和线上负载偏移；恢复 source routing
也不证明它是合并后唯一正确的目标。校准集不能代表目标 workload、assignment regression 与任务质量冲突，或生产流量出现
新热点时，应阻止 promotion，回退 source models、重新训练 router，或保留未合并部署。exact-v1 的 OLMoE math/code merge
只支持所测 merge algorithms、calibration data 与 expert assignment，不证明跨 MoE 架构或生产负载普适。

<!-- semantic-body-binding:SF-MODEL-MERGE-ROUTER-CALIBRATION -->

## 资产准入还要检查可执行组成与隐含载荷

文件可定位、派生过程可追溯以后，仍要问它究竟包含什么。以下sensor或攻击案例补充不同风险面，不把“未报警”当作不存在未知风险。

### Adapter 准入可以在生成之前增加 Weight-only Sensor

对来源未知的 LoRA，最直接的内容检查是加载并生成样本；它能够观察实际行为，却可能先产生不应被生成的内容，而且成本随 adapter 数量增长。一个前置分支对 LoRA weight update 做奇异值分解，以主导 left-singular direction 构造内容 fingerprint，在加载到 serving runtime 之前给出风险信号。Registry 必须把 sensor 结果绑定到 base model、adapter digest、特征提取版本、threshold 和 abstention 状态；命中只触发 quarantine 与后续政策处置，不能把统计分类结果写成“该 adapter 必然生成某类内容”。

受限实验以人类年龄 proxy 观察到信号在部分 base models、噪声和精度变化下仍存在，但 proxy 不等于真实违法内容，也没有覆盖主动规避攻击。Weight-only scan 的收益是减少高风险 artifact 首次执行，代价是阈值漂移、跨 base 失配、误杀与未知概念盲区；sensor 无法校准或 abstain 时，应保持隔离并交给独立人工与政策流程，而不是自动放行或自动定罪。对可信 lineage、低风险内部 adapter，现有 digest、compatibility 与行为 evaluation 仍是可接受基线。

<!-- source-family:SF-2026-ARXIV-2607-25750 -->

### Weight Artifact 也可能是 Payload Carrier

签名、hash 与行为 canary 能证明字节来源和有限输入下的行为，却不能证明参数只承载模型语义。Transformer 的权重置换对称性允许在几乎保持函数不变的同时编码额外 payload；因此第三方权重进入 Registry 时，artifact admission 还应按 threat model 执行结构/隐写扫描，并把“在对称变换族中重新 materialize 后再签名”作为高风险 neutralization proposal。<!-- source-family:SF-2026-ARXIV-2609-16193 -->

这种重排只对已知 permutation encoding 提供受限缓解，会增加 materialization、兼容性检查和数值回归成本，也不能清除其他隐写或恶意加载代码。低风险、可信供应链仍以签名与 provenance 为基线；高风险来源应先隔离，neutralization 后重新执行 capability/safety regression，无法证明兼容时拒绝 promotion。

### 模型 artifact 的身份必须覆盖可执行架构，而不只覆盖权重

只扫描 weights、训练数据和 clean utility，会漏掉藏在 architecture definition、remote code、custom operator、text encoder/config 或 exported graph 中的 dormant behavior。模型 registry 因而应把这些可执行组成一起纳入 artifact manifest、content hash、provenance 与隔离构建，并在允许 remote code 前检查实际计算图和 trigger-sensitive behavior。

受控 VLM backdoor 证明这种攻击面存在，却没有提供“扫描通过即安全”的完备 detector。更强 artifact trust 会增加构建隔离、签名、行为 probe 与兼容成本；无法验证自定义逻辑时，应禁用 remote code、转换到受支持 graph 或拒绝发布，而不是让权重 digest 替代执行身份。

<!-- source-family:SF-2026-ARXIV-2607-25479 -->

### Multimodal Connector 也必须进入 Promotion Identity

把 multimodal connector 当成可以随 backbone 任意替换的小附件，在 connector 只做无状态格式转换、来源可信且 clean utility 足够时很方便；但 learned connector 本身也可能保存跨模态触发状态。共享 latent space 甚至会让一种模态植入的 activation 被另一种模态触发，因此只验证 backbone weights 与 clean task accuracy，会遗漏真正改变系统行为的 artifact。

Registry 应把 connector weights、训练 provenance、activation modality、cross-modal trigger slices、backbone/codec revision 一起纳入组合身份；artifact pipeline 提交这组不可变 manifest，独立 security/evaluation gate 对 clean 与 attack slices 分别验收，只有两侧都通过才允许 promotion。这样把触发面从“模型内部未知行为”变成可追踪的发布条件，却增加跨模态 red-team 成本，也无法证明未覆盖 trigger 不存在。connector 来源不可信、模态覆盖不足或结果冲突时，应冻结或拒绝该 connector，回退已验收组合或专用模态路径，而不能让 clean utility 取得安全裁决权。

[受限证据](https://arxiv.org/html/2605.07490v1)来自受控 poisoning、指定 connector/target 与 exact/relaxed ASR；它证明跨模态持久触发是可实现攻击面，不证明现实 prevalence、未知 trigger 可被完备检测或扫描通过即安全。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-07490 -->

## Producer provenance 与 consumer compatibility evidence 不能由一张 Model Card 混代

模型生产者关心训练 lineage、许可和发布声明，复用者还需要目标 runtime、量化、输入 schema、可靠性与治理证据；双方即使引用同一 artifact，也可能对记录深度、位置和用途有不同要求。Registry schema 应显式保存 claim owner、intended consumer、required evidence 与 missing status，而不是假设发布者提供的 metadata 自动满足部署判断。

调查型人因证据不能证明某一 schema 会因果提高可靠性，但足以说明缺失状态必须是一等信息。更丰富 contract 增加维护和迁移成本；低风险内部复用可采用较小 profile，高风险跨组织发布则应 fail closed 或要求 consumer-side validation。

<!-- source-family:SF-2026-ARXIV-2607-21738 -->

许可证据还应沿具体依赖边交接，而不只在最终模型或应用上留一个license标签：分别绑定dataset、model与application的不可变身份、原条款及其版本、声明的使用/分发关系，再保留检测器所用的条款分类、兼容矩阵和缺失状态。[受限依赖链审计](https://arxiv.org/html/2509.09873v1)以元数据与静态调用线索建立关系，将编码后的义务/禁止条件交给规则矩阵检查；这能提出条款丢失或显式冲突的审查线索，不会把标签变更、代码提及或规则命中升级成真实执行、法律适用或违法裁决。多个上游允许集合的交集可产生待审声明候选，空集提示换组件或补授权，但有建议不等仓库已改、原权利人已许可或全部实际用途合规；未知/错误元数据也不能靠矩阵补真。收集消歧、依赖核验、条款维护与版本迁移、完整用途及独立人工审查均计费，受支持链接上的比例不外推全部生态。关系、原条款或适用条件不可信时保留Unknown与原声明，阻断高风险复用或交独立权利审核，不用一个推荐名称自动放行或重许可。
<!-- source-family:SF-2025-ARXIV-2509-09873 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606-22875:start -->
联邦生成模型的 ownership 证据不能只保存最终 watermark 命中；Registry 应把 watermark revision、artifact hash、client identity、训练/聚合 lineage 与泄露追踪结果绑定。它提高归责能力，却不自动证明法律所有权，也不能让watermark 检测覆盖未观测的模型变换。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-22875:end -->

## 物理共享不能合并逻辑模型身份

少量、彼此独立的 checkpoint 直接保存完整副本，恢复路径最短，也最容易验证。一个 base model 派生出大量
同源 fine-tuning checkpoint 后，完整复制会把重复 tensor 同时放大为容量、传输和缓存压力。Artifact Store
可以在 bytes 层引入 family clustering、tensor/chunk-level dedup 与 lossless delta compression，但这不改变
Registry 的逻辑对象：

```text
logical model revision
→ base / delta lineage
→ content digest and authorization
→ physical chunks shared by the artifact store
→ independent materialization and hash verification
→ deployment reference / rollback target
```

<!-- semantic-body-binding:SF-2025-ZIPLLM-STORAGE:start -->
物理 dedup owner 只能决定 bytes 怎样共享；Registry 仍保存每个逻辑模型的 identity、base/delta lineage、
完整性 hash、访问策略和可独立 materialize 的恢复路径。删除 base 或共享 chunk 前必须证明所有引用均可恢复，
否则一次存储优化会同时破坏多个 deployment revision。
<!-- semantic-body-binding:SF-2025-ZIPLLM-STORAGE:end -->

<!-- semantic-body-binding:SF-2026-ARXIV-2604-17104:start -->
物理共享怎样选 base，也需要区分身份与压缩预测。共同 model family 或 fine-tuning lineage 能缩小搜索范围，却不保证任意两组 tensor 的 delta 都便宜；已有位距方法也会为读取完整 tensor 付出成本。一个在线规划分支先对 raw bits 建紧凑 sketch，以它估计相似性，再把估计位距映射成候选 delta 的压缩率，最后按预计总存储成本选择 base。对已经膨胀的 cluster，重新提升一个成员为新 base 必须把完整新 base 的保存成本和其他成员的 delta 节省一并计算，而不能只挑局部最相似的配对。

这条路径用 sketch、预测器和增量 split 换取少读大 tensor，新增预测偏差、编码器依赖和重规划成本；预测压缩率不是内容完整性证明，在线 heuristic 也不是全局最优。Registry 因而仍保留每个逻辑 revision 的 digest、授权与可验证 materialization，压缩 planner 只拥有物理布局。受限研究使用 2,890 模型、40.11TB trace；其 192 线程吞吐是在数据全驻内存、没有存储 I/O 的条件下测得，不能作为下载尾延迟或远程恢复 SLO。小规模资产、family 漂移、授权不允许共享或恢复确定性更重要时，完整保存与直接位距检查仍是合理分支。
<!-- semantic-body-binding:SF-2026-ARXIV-2604-17104:end -->

发布者重打包还可能让whole-file hash不同而大部分tensor仍相同；交付层可按tensor的name/shape/type与位置对齐，为兼容块选择lossless delta，不兼容块则完整下载，而不是将目标模型换成语义相近的基座。一个[受限浏览器broker方案](https://arxiv.org/html/2611.04638v1)只让页面指定授权target/manifest，base与重建plan由broker私下选择；逐chunk检查后，还须重读完整临时文件验证最终target，再commit并交付handle。签名、变换catalog与完整digest共同约束实际数值版本，较少下载字节不证明模型行为安全，也不能让页面列举共享缓存或自行指定另一站点的base。

跨站复用又有两种不同效用：独立于浏览history的预置publicanchor可立即交付；history-derived缓存则让hit/miss遵守同一公开deadline，早重建也不能早返回。这个隐藏只在发布端不与调用站串通、admission/quota、错误/handle和内部进度均不随秘密状态泄漏、两条路径赶上deadline等条件下约束API transcript，任意页面可见CPU/storage/network侧信道仍需资源隔离，不能靠一个返回延时宣称完整隐私。原型是特权扩展，不是现成标准浏览器接口；已预装anchor的verified-handle时间也不包含anchor下载、模型初始化或首token。锚点pin/更新、残差catalog、临时文件/全文件重读和隔离回归均付费；授权、deadline或资源条件未闭时保callerpartition与完整独立下载，不由压缩比或同model名称批准跨站共享和冷启SLO。<!-- source-family:SF-2026-ARXIV-2611-04638 -->

收益是减少容量和传输，代价是 clustering 误判、base deletion、恢复放大、加密/量化不兼容和跨租户侧信道。
family 相似性不稳定、license/tenant boundary 不允许共享，或独立恢复比容量更重要时，完整 checkpoint 仍是正确
分支。公开实验只覆盖作者披露的 Hugging Face model families 与编码组合，不能外推到任意 encrypted、quantized
或受不同授权约束的 artifact。

## 从机制演进到系统设计

Registry 从保存权重文件演进为模型交付身份图：base、adapter、tokenizer、data/objective、checkpoint、quantization、runtime compatibility、evaluation evidence 和 deployment decision 必须可追溯。规模化 PEFT 进一步说明，一个 base 可以对应大量租户 adapter，版本和访问边界不能只靠文件名表达。

更完整的 lineage 支持复现、promotion 和 rollback，却增加元数据一致性与存储治理成本。缺少兼容性或 evidence 的 artifact 只能处于 candidate 状态，不能被 registry 的“已注册”误解为“可生产发布”；简单目录仍可用于本地实验，但不承担跨团队 release authority。

## 本章在知识树中的位置

```text
Chapter 35 checkpoint
→ conversion / packaging
→ Model Registry identity and evidence
→ Chapter 61 KServe desired deployment
→ runtime load and logits regression
```

本章管理“部署什么”的可信身份。下一章回到“如何运行生产任务”，讨论 Training Operator 怎样把分布式训练意图转为可恢复的 Kubernetes workload。

沿 State 横线，第 55 章管理单个在线请求的 KV ownership 与 handoff，本章切换到跨运行长期存在的 artifact identity、revision 和 promotion state；第 75 章再把被授权的 artifact、evidence 与当前任务输入组装为一次调用的 working state。三者分别位于 request、asset 与 invocation 边界。

## 自检问题

1. 为什么 object storage 路径不能作为模型身份？
2. Immutable version 与 mutable alias 应怎样配合？
3. LLM 的行为身份为什么超出 weights？
4. Registry 与 artifact store 的责任边界是什么？
5. 为什么 stage 字段本身不是 promotion evidence？
6. Registry 为什么不应主动创建 serving workload？

## 小结

Model Registry 让模型从一组文件变成有身份、有来源、有证据、可发布和可回滚的资产。它连接 Part IV 的 checkpoint 与 Part V 的 runtime artifact，但保持 metadata control plane 的被动边界。至于 `R2` 的训练产物当初是怎么交付的，[第 60 章](60-training-operator.md)接手执行问题：怎样让失败后重启的一组训练进程仍能提交一份可追溯、可恢复的产物？

## Review notes

- `SF-2026-ARXIV-2604-17104` — [TensorHub exact-v1](https://arxiv.org/html/2604.17104v1)，Daily `2026-04-21`；库存 alias `TStore`，官方 abs/HTML/PDF 标题与必要正文一致。必要证据 §4.1–4.4/Alg1、§6.1–6.4/Table3；EC2 c6a.48xlarge、96 cores、384GB，Table3 的 192 threads 全内存无 I/O。采用 tensor sketch→压缩率预测→含新 base 成本的在线规划，不作为 hash 认证、下载 SLO 或全局最优保证。有限非作者 source→owner 核验及 root 对实际正文、两侧 identity/恢复成本交接的写后独立复核通过，实验未复现。

- `SF-2026-ARXIV-2606-10794`（Status: Experimental）：官方 exact-v1 的 frozen proxy、token-state temporal mean、L2
  multinomial probe 与 Bayesian evidence accumulation 支持“query-varying 黑盒流量可形成累计身份 sensor”。Agent500 为
  50 个目标模型、每个 500 prompts、共 25,000 trajectories；单响应 top-1 为 31.0–42.4%，50 响应累积为
  70.0–84.0%，并测试 9 个 proxy readers。closed-set、single-source、无 closed API、换 label 需重训及未覆盖
  adaptive/mixed provider 限制其结论；统计 sensor 不等于模型所有权、字节身份或 attestation。

- `SF-2026-ARXIV-2606-22593` — primary `arXiv:2606.22593v1`；Method=`arXiv:2606.22593v1 §3 Authority Model and Measurement; §3.4 Evaluation`；Evaluation=`arXiv:2606.22593v1 §4 Results`；Non-proof=`arXiv:2606.22593v1 §5 Limitations and Discussion`；Artifact=`Not Disclosed — exact-v1 manuscript does not name a separate artifact used for this review`。

本章承接第 35、49、54、56 章的 artifact contract，明确训练 checkpoint、deployment artifact 与 service revision 不能混为一谈。第 66 章定义 Evaluation Run 怎样把 subject、dataset/environment、scorer 与结果绑定，并把 MLflow 作为一种 evidence implementation；本章只索引 evidence 和 promotion state，不定义质量语义。

Primary-source 与官方入口：

- ML Metadata paper: https://arxiv.org/abs/2010.03067
- Kubeflow Hub Model Registry architecture: https://www.kubeflow.org/docs/components/hub/reference/architecture/
- MLflow Model Registry workflow: https://mlflow.org/docs/latest/ml/model-registry/workflow
- MinT（managed adapter/policy revision lifecycle；作者系统边界）:
  https://arxiv.org/abs/2605.13779
- AgentProv（Status: Experimental；structured tool-policy fingerprint、permutation-calibrated MMD 与 prompt/
  quantization/wrapper controls；结果只触发 deployment revalidation，不证明 provider identity 或 model ownership）:
  https://arxiv.org/html/2609.00052v1

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22875` — primary `arXiv:2606.22875v1`; Method=`arXiv:2606.22875v1 — §3.1 FedOT Framework; §3.2 Watermark Design and Training; §0.A.1 Federated LDMs and Threat Model`; Evaluation=`arXiv:2606.22875v1 — §0.C.2 Analysis of LVT`; non-proof=`arXiv:2606.22875v1 — §5 Conclusion`; fallback=该 family 的 failure pressure 是：However, FL requires sharing the global model with multiple participants, which risks unauthorized model distribution or resale by malicious clients. 披露的 evaluation signal 是：Extensive experiments demonstrate that FedOT achieves superior performance in both ownership verification and traceability. 证据只支持 exact-v1 在披露 workload/model/hardware 范围内的机制与结果，不证明生产尾部、未测分布或形式安全；前提、identity 或预算越界时停止新路径，回退到该 owner 已验证的旧路径并保留失败回执。旧路径在其原约束成立时继续共存。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-21787:start -->
- `SF-2026-ARXIV-2606-21787` — Daily `2026-06-20`；primary `arXiv:2606.21787v1`；Books review `books-review:SF-2026-ARXIV-2606-21787`。

  **已吸收的语义增量：** 模型 artifact 的 semantic fingerprint 应与文件 hash、版本和部署证据并存，用于识别行为差异而非替代 lineage
<!-- daily-books-trace:SF-2026-ARXIV-2606-21787:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25227:start -->
- `SF-2026-ARXIV-2607-25227` — Daily `2026-07-29`；primary `arXiv:2607.25227v1`；正文锚点“Byte integrity 与 Behavior integrity 必须联合验收”。
  证据限三个开放模型与两类定向场景，不证明普遍可攻击性或真实供应链发生率。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25227:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25750:start -->
- `SF-2026-ARXIV-2607-25750` — Daily `2026-07-29`；primary `arXiv:2607.25750v1`；正文锚点“Adapter 准入可以在生成之前增加 Weight-only Sensor”。
  证据只支持人类年龄 proxy 与部分 base/noise/precision 条件下的前置风险信号，不等价真实 CSAM、内容必然生成或规避鲁棒性。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25750:end -->

- `SF-2026-ARXIV-2602-09434` — Daily `2026-02-12`；[exact-v1](https://arxiv.org/html/2602.09434v1) §3–7/Table1–2/D.3。具体 owner 差额受影响深入：whitebox refusal geometry family sensor；closed-set、定向擦除未测、非身份/promotion proof。root 必要原源/具体 owner 写前通过并授窄锁；root 已实际顺读两段、完整邻接与本末注，非作者 POST 通过，窄锁释放。未核代码/复现，非日级 Gate。

- `SF-2025-ARXIV-2509-09873` — Carson，Daily2025-09-16补Sep15BJT；Zeno244/245唯一先行首必要exact-v1，作者135/136发生交接延迟重取/原读，137复用该已读层作唯一不同角色必要采用，正式2+2+2=6/唯一Ch59；本原一自然段/独立marker/本人注及完整两侧经Zeno250纯PRE通过，root本轮fresh仅授完整producer-consumer两段/21738独立marker后、水印标题及完整两段/17123绑定前；本人已按原稿真实保存，Zeno281唯一actual完整nonwriter POST通过，本日按真实顺序I31即时生效/窄位释放；仅同步既成事实，不第三Source/书段或预DAY。只artifact依赖身份/条款与检测规则/缺失状态交接；保元数据/静态关系误差、自有矩阵非独立legal truth、已支持link分母与建议非实际授权/修复。未核完整矩阵/法律文本/代码/图像素或复现，不提供法律裁决、全生态合规率或自动重许可保证，后到层仅按真实状态同步，不预POST/DAY。

- `SF-2026-ARXIV-2611-04638` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_independent_slice S21首次必要exactv1 §2–5/7+A/B/C/E及S23实际owner/完整PRE。仅授权publisher exacttarget/broker独占base与publicanchor/strictdeadline差异；正文保发布端不串通/API条件证明非完整page侧信道、240runs anchor预装/排下载和verifiedhandle非TTFT、16MiB非1.42–1.49GiB全峰、7B仅offline。pin/重建/全文件验证与隔离/回归全费，未核artifact或复现；solePRE窄SAVE，自读/actualPOST以后到真实记录为准。
