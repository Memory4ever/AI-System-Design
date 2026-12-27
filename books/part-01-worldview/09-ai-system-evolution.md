# 第9章 AI System 的演化路线

**Knowledge Tree:** Part I 世界观：AI 为什么会发展成今天这样
**Stable Knowledge Node ID:** `WORLDVIEW-SYSTEM-EVOLUTION`
**Legacy Chapter:** Ch9
**Status:** 本版定稿

**Roadmap Intent:** 从单机训练到分布式训练，从离线模型到在线 Serving，从 MLOps 到 LLMOps。

## 本章要回答的问题

一个能在 notebook 中训练和预测的模型，什么时候需要 Pipeline、分布式训练、Serving、LLM runtime、平台控制面乃至 Agent runtime？什么条件下保留脚本就够了？

第 2 章从规则系统、机器学习、深度学习、LLM 到 Agent 讨论**能力范式**迁移。本章追踪另一条线：**支撑能力生产与交付的系统形态，如何从单人实验演化为可复现 Pipeline、计算集群、在线服务、状态化 runtime 和治理平台。**与此同时，Compute、Memory、Communication、Scheduling 与 State 会横向穿过这些阶段，形成可单独追踪的约束迁移。

中心命题是：AI System 的演化由主瓶颈迁移推动。证明实验有效之后，“能否复现”“能否扩大计算”“能否在线交付”“能否管理运行时状态”和“能否跨团队控制质量、成本、风险与行动”会在不同约束下成为主瓶颈；它们可以并存，也不必依次出现。

[第 8 章](08-why-llms-show-intelligence.md)用评论分类区分了模型读懂评价、按本次规则选标签、产生可消费结果三件事。本章接着问谁保存规则和模型版本、谁执行控制、失败后由谁恢复：离线标注能重跑，先保留脚本和明确的数据版本就可能够用；实时分类承诺响应时限，才需要服务生命周期；若还让系统据此创建工单，就要在调用前判断权限，在调用超时后查明工单是否已经提交，而不能把它当成一次普通分类重试。这个分支无需先经历分布式训练或 token 调度。七个阶段按问题依赖展开，已有系统可先用[瓶颈表](#一条统一的演化逻辑)定位，再回读对应阶段。

## 系统考古不是寻找相似名词

理解新系统时，回看操作系统、HPC、数据库与分布式系统很有价值。许多 AI Runtime 设计继续面对 locality、copy、synchronization、paging、pipeline、failure 与 scheduling 等长期问题。但“问题相似”不自动意味着“技术直接继承”。

关系分类沿用[学习理念](../../docs/LEARNING_PHILOSOPHY.md)，下面用系统例子说明怎样判断：

| 关系 | 判断标准 | 例子 |
| --- | --- | --- |
| Direct Evolution | 新设计明确继承、扩展或替换旧机制 | 同一训练流程保留原处理逻辑，将长脚本改成具有显式步骤与产物的 Pipeline |
| Layering / Dependency | 两个机制处于不同层并组合工作 | MPI implementation 可以使用 UCX；AI framework 可以调用 NCCL |
| Principle Reuse | 相似约束促使系统复用同一设计原则 | PagedAttention 把分页思想用于 KV block placement |
| Explanatory Analogy | 类比帮助理解，但不存在充分的继承关系 | 把 KV Cache 类比为 CPU Cache |
| Alternative Branch | 在不同约束下解决同一问题，可以长期共存 | 小规模离线任务保留单机执行，大模型训练采用多机分布式执行 |

因此，`IPC → MPI → NCCL → UCC → NIXL` 不能被理解为单一产品替代史。更稳定的观察方式是分别追踪下面四个维度。每行列出可能共存的对象、身份或责任，不表示时间先后：

```text
execution participant / identity:
  process / rank / GPU participant / inference worker

communication object:
  bytes / messages / tensor chunks / KV blocks / memory regions

communication semantics:
  shared state / P2P / collective / asynchronous state transfer

system owner:
  kernel / parallel runtime / AI inference runtime
```

对象、语义和 owner 可能同时变化，也可能只变化一项。比如两张卡各算出一份梯度，下一次更新要用两份的加权平均；换成把同一请求的历史状态交给另一张卡续写，接收方要的是原状态，还得核对请求和位置。即使走同一条链路，前者要合并数值，后者要交接一份有身份的状态，传完相同字节数不能证明完成了同一种工作。[第 36 章](../part-04-training-system/36-distributed-training.md)再拆开通信接口和实现层次。这里先找出被保留的约束和被重新划分的责任。

## 第一阶段：单机实验解决可行性

最初的目标通常很简单：准备一份数据，训练一个模型，在 validation set 上看到指标改善。代码、数据路径、超参数和环境可能都由同一个人管理。

```text
local data -> training script -> model file -> offline metric
```

这种形态的优势是反馈快。研究者可以自由修改特征、架构和 loss，不必先设计稳定接口。对于探索未知问题，过早平台化反而会增加摩擦。

回到「电池用了两天，续航很好」。若验证集里正面总标为甲，模型始终把好评判为甲，也可能得到高分。把同一批正负评论各按两套相反规则测一次，若模型始终不换标签，要求它按规则分类的方案就还没通过。此时先查规则是否送到模型、训练样本能否区分两种映射，增加算力本身不会补上缺失的条件。

另一种失败是当时通过了交叉测试，几周后同事却无法重现分数。究竟用了哪版数据和规则、哪些 preprocessing、什么依赖、哪个 seed，哪个 checkpoint 对应哪组指标？如果这些状态只留在工作目录和人的记忆里，连两次是否在测同一个任务都说不清。这时第一个系统瓶颈是**实验无法成为可追踪资产**。只跑一两次、全量重跑也便宜时，先连同脚本保存不可变输入、环境配置和产物到指标的对应记录，就能做第一次核对。

## 第二阶段：Pipeline 解决可复现生产

朴素修复是写一个更长的 shell script，把数据处理、训练和评估串起来。这在步骤较少时有效，随着数据校验、特征生成、训练、评估、审批和发布增多，脚本会积累路径耦合、重复计算、隐式依赖和人工恢复逻辑。

Pipeline 把过程显式表示为有输入、输出和依赖的步骤：

```text
ingest -> validate -> transform -> train -> evaluate -> register
```

关键收益不是画出 DAG，而是让 artifact、metadata 和 execution 关联起来。某个 checkpoint 可以追溯到数据版本、代码、配置和评估；失败步骤可以有边界地重试；相同组件可以在不同实验中复用。

例如只把验证程序从单套规则改为双套，训练输入、代码和配置都没变，原 checkpoint 完整可读，直接重评就能回答「原模型能否换规则」。若改的是**训练**样本中的规则和目标标签，想知道新训练会得到什么，就要从受影响的样本生成步骤重新往下跑。两次都叫「改规则」，重跑边界却取决于谁实际读了变化的输入。若训练还依赖验证结果来提前停止，更换那份验证逻辑也可能改变训练轨迹。

TFX 等生产 ML 平台工作说明，训练只是持续 ML Pipeline 的一个组件，数据验证、模型验证和 Serving 连接同样重要。Sculley 等人对 hidden technical debt 的分析则提醒：ML 系统的复杂性常来自数据依赖、配置、反馈回路、胶水代码和外部世界变化，而不只是模型代码。

Pipeline 也有代价。组件接口降低自由度，metadata 和 artifact 管理增加系统复杂性，错误地缓存或复用还可能制造静默数据问题。只有当复现、协作和持续运行成为真实需求时，这层抽象才产生净收益。

例如同一数据路径下的文件已经更新，若缓存只按路径命中，训练步骤就可能复用旧产物，DAG 虽然全部显示成功，结果却不属于当前输入。因此要按实际输入身份、代码、配置和相关环境判断复用资格。能追溯这次执行，也不保证从头重训能逐位相同。训练中断后要恢复哪些状态，见[第 35 章](../part-04-training-system/35-checkpoint.md)；发布产物如何绑定来源，见[第 59 章](../part-06-ai-infrastructure/59-model-registry.md)。

## 第三阶段：分布式训练解决规模约束

当模型、数据或期限超过单设备能力，即使 Pipeline 能复现实验，也不能让一次训练装得下或按时完成。系统瓶颈转向 compute、memory 和 communication。

分布式训练把原本单设备中的对象切分到多个 worker：

- 普通 Data Parallel 复制模型，切分 batch，并聚合梯度；
- Tensor Parallel 切分单层矩阵计算；
- Pipeline Parallel 把不同层交给不同阶段，让多个 micro-batch 流过这些阶段；
- ZeRO 类方法切分参数、梯度或 optimizer state。

先问哪一部分放不下。若光是完整参数就超过一张卡的容量，把评论分成两半送给两张卡，每张仍要放一份完整参数。此时要考虑切分参数或层，不能指望多开副本解决。这里的流水线并行切的是**一次训练计算**，上一节的 Pipeline 组织的是**生产步骤和产物**，两者可以单独采用。

若放得下但担心赶不上交付，算的又是另一笔账。做个教学估算：固定样本、全局 batch 和更新次数，单卡训练要 8 分钟。两卡每步各算一半等权样本，用平均梯度做同一次更新。假设全程计算降到 5 分钟，还要等 1 分钟无法与计算重叠的同步。训练省下 2 分钟，可等齐两卡比单卡多排队 3 分钟。扣掉两边相同的等待和其他开销，交付时间是 `5 + 1 + 3 = 9` 分钟对 8 分钟，反而晚了 1 分钟。只有额外排队少于 2 分钟，扩卡才有时间收益。实际选择要测排队与整步时间，核对更新和质量，再看是否值得多占一张卡。

这不是纯加速问题。worker 必须在 collective communication、拓扑、同步语义和 failure recovery 下维持正确优化过程。集群越大，单卡性能越不能代表 job completion time；straggler、网络拥塞、checkpoint I/O 和节点故障的影响都可能放大。

此时 Scheduler 也从“找空闲机器”演化为表达 gang、拓扑、优先级、配额和抢占策略的控制系统。训练任务需要一组资源同时可用，跨机互联位置可能直接影响吞吐，失败重启还需要重建分布式状态。

规模化训练有机会提高能力生产上限，却引出了资源治理与组织公平性问题：谁能使用多少 GPU，紧急任务是否可抢占，实验吞吐与集群利用率如何平衡，成本归属怎样计算。

## 第四阶段：在线 Serving 解决能力交付

即使单卡绰绰有余，交付方式也可能先变。评论只需每天汇总一次时，离线 batch prediction 可以等整批任务完成。若客服在提交每条评论后就等着看标签，夜间跑得再快也赶不上白天那次等待。在线业务要求请求在约定的服务目标（SLO）内返回，并能处理流量变化、故障和版本切换。系统形态从 job 转向 service：

```text
model artifact -> deployment -> replica -> endpoint -> traffic
```

Serving 需要管理模型加载、健康检查、扩缩容、版本发布、回滚、流量路由、认证和观测。模型成功启动不等于服务可用：输入 schema、preprocessing、依赖版本和训练/Serving skew 都可能让线上行为偏离离线评估。

传统预测服务常把一次请求近似看作独立前向计算。平台可以按 QPS、CPU/GPU utilization 和 latency 做容量管理。随着模型变大，加载时间、显存占用和硬件异构性增加，模型生命周期逐渐不同于普通微服务。

假设新副本按「好评为乙」返回乙，客服界面却仍把乙显示成负评。即使 HTTP 200 且按时返回，用户看到的结论也反了。重放同一条评论，把发给模型的规则、原始标签和界面实际使用的映射逐个对齐。若前两项相符而最后一项过期，先恢复配套映射或切回兼容的版本组合；只回滚权重未必能修好它。接入流量前怎样验证实际服务路径，见[第 61 章](../part-06-ai-infrastructure/61-kserve.md)。

在线化还让质量反馈进入系统。服务指标、业务结果、数据 drift 和模型 Evaluation 必须关联，才能形成从部署回到能力生产的闭环。

## 第五阶段：LLM Runtime 管理 token 与状态

若用自回归 Transformer 分类，并约定只输出一个 token 的标签就停止，处理完整段输入（Prefill）就能得到第一个 token 的分布，选出标签便可返回。现在让同一模型接着解释理由。它要把刚选的标签作为下一步输入，利用前文已算出的键和值（KV Cache）预测后一个 token，反复执行直到结束。这就是逐 token Decode。保留了相同的服务生命周期，单个请求却要跨多轮占用计算机会和状态。

各条评论的输入和解释长度并不整齐。若缓存完整历史，KV Cache 就随已处理的上下文和输出增长。流式返回时，用户既在等首个标签，也在等后续解释，两段可以有不同的 SLO。下面是多 token 请求的主要依赖，输出可以边生成边送出：

```text
request lifecycle
  -> Prefill compute
  -> KV Cache state
  -> iterative Decode
  -> streamed output
```

朴素方案是一个请求占用一个 worker 直到生成结束。低负载下容易实现，但只算一条序列可能用不满 GPU，长请求还可能挡住后到的短请求。若把一批请求一起送入，等最长的一条结束才换批，先完成的短请求又会留下空位。能否先把这些空位交给排队的请求？

LLM runtime 因而引入 token-level 或 iteration-level scheduling、continuous batching、paged KV memory、prefix reuse、speculative decoding、parallelism 和 admission control。系统负载单位不再只是 request，而包含 prompt token、generated token、active sequence 和 KV block。

这些机制不是同义的提速开关。Continuous batching 在迭代边界移除已完成请求、加入新请求，不必等整个 batch 结束；但可参与下一轮的序列仍受 KV 容量限制。PagedAttention 允许逻辑连续的 KV 映射到不连续的物理块，配套的内存管理器可以按需分配，减少预留与碎片浪费；代价是维护块表并配套实现 kernel。若退出的短请求只腾出一块，下一条长评论在本轮需要两块，池里又没有其他空闲块，调度器有空位也不能原样派发。因此调度和内存管理必须协同，不能把更高并发直接等同于更低延迟。这里的生成与管理机制依据[原始论文 §2.2–2.3、§4.1–4.3](https://arxiv.org/html/2309.06180v1)；完整推导分别归[Ch46](../part-05-inference-system/46-continuous-batching.md)与[Ch47](../part-05-inference-system/47-pagedattention.md)。

这使 Runtime 与 Serving 的边界更重要。Runtime 决定模型怎样在 GPU 上执行和共享状态；Serving 决定副本、发布、流量和生命周期；Gateway 决定入口策略。把三者全部称为“模型服务”会让性能和治理问题无法定位。

LLM 也让 prompt、context、retrieval、sampling 和 safety policy 进入可版本化配置。即使 checkpoint 不变，运行时行为也可能改变。传统只围绕 model artifact 的 MLOps 资产模型不再足够。

## 第六阶段：平台治理解决跨团队控制

当多个团队共享训练、模型、Serving 和 GPU，局部最优开始互相冲突。业务希望快速上线，平台希望统一接口，基础设施希望提高利用率，安全与合规要求审批和审计，财务要求成本可归因。

把更多工具放进一个 Portal 不是平台化。真正的平台控制面至少要建立稳定对象与策略：

```text
identity / tenant / quota
data / experiment / model / deployment
runtime / resource / policy
metric / evaluation / trace / cost
```

控制面声明期望状态，data plane 执行训练、推理和流量处理，observability 提供实际状态，controller 根据偏差采取动作。这个闭环与 Kubernetes control loop 有相似性，但 AI 对象还包含概率质量、数据血缘和模型版本，不能只看资源状态。

例如分类团队与客服团队各自发布，双方的进程都健康，界面仍可能把好评显示成负评。若平台只展示两张绿色状态卡，连谁正在接收哪套标签都看不出来。可以约定每条流量路径只允许兼容的规则与界面版本组合，发布前用正负评论测试候选路径，放量时核对实际命中的版本与显示结果。发现错配就暂停放量，保留或切回已验证的组合。这样做要跨团队维护兼容关系和回退目标；同一人维护、可以一起发布的小工具，先把映射和模型打包并做端到端测试就可能足够。

平台抽象过薄，团队会重复搭建胶水代码；抽象过厚，则可能隐藏 runtime 关键参数、阻碍新模型接入并造成最低公分母。成熟平台需要分层：稳定治理契约放在上层，性能敏感与快速变化能力通过可扩展 runtime interface 暴露。

## 第七阶段：Agent Runtime 管理行动闭环

LLM 返回文本时，系统可以先在发布边界检查结果；错误文本仍可能造成现实影响，但不一定已经触发受控系统的直接写操作。Agent 调用数据库、代码环境、工单、支付或基础设施后，工具执行本身就可能改变外部状态，不能等最终答案生成后才决定是否允许。

运行过程也从单次生成变成多步状态机：

```text
goal -> plan -> tool call -> observation -> state update -> next action
```

朴素实现让模型在循环里自由决定下一步。它缺少可靠终止、权限边界、幂等、补偿、人工确认和 durable state，因而很难用于高风险任务。

Agent runtime 需要把模型决策放入受控执行环境：工具 schema 与身份、最小权限、预算、超时、重试、checkpoint、审计 trace、评估和 human-in-the-loop。模型提供开放式判断，workflow 与 policy 只有被执行器在真实调用边界强制检查时，才成为硬约束，而不是 prompt 中的行为愿望。

例如负评触发建单。若只让模型草拟工单，超时可以重新起草；若执行器已核准并发出创建请求，超时既可能是请求没到，也可能是工单已建、回执丢失。执行器要在派发前记下操作标识和获准的写入内容，恢复时按原标识向工单系统核对。查到对应提交就接着处理已有工单；一时查不到也可能还在途中，若不能确认重试会被安全去重，就保留待核状态，必要时交给人核实。换个标识重发，反而可能把同一次投诉变成两张工单。[第 81 章](../part-07-agent/81-workflow.md)展开重试与对账。

这一步把 AI System 从“交付预测能力”推进到“治理行动能力”。平台不再只管理 model deployment，也要管理任务状态、工具连接、用户上下文和外部副作用。

## MLOps、LLMOps 与 AgentOps 的边界

这些词更适合描述运维对象扩展，而不是三代互相替代的产品类别。

| 范围 | 核心资产与状态 | 主要运行问题 |
| --- | --- | --- |
| MLOps | data、feature、experiment、model、deployment | 可复现、训练/Serving skew、持续评估与发布 |
| LLMOps | 上述对象 + prompt、context、retrieval、token runtime、KV state | 生成质量、长上下文、成本、token 调度与安全 |
| AgentOps | 上述对象 + tool、memory、workflow、action、environment state | 权限、持久状态、多步恢复、副作用与审计 |

LLMOps 没有让数据血缘、模型版本和部署治理失效；AgentOps 也没有让 LLM runtime 消失。每一层继承前一层问题，再增加新的运行时对象。

所以引入新术语前应先问：系统新增了什么必须管理的状态、控制环和失败模式？如果只是更换产品名，没有新增对象或责任边界，就没有必要建立新的知识树分支。

## 一条统一的演化逻辑

七个阶段可以压缩为瓶颈迁移表：

| 阶段 | 首要目标 | 暴露的新瓶颈 |
| --- | --- | --- |
| 单机实验 | 证明任务可行 | 隐式状态、不可复现 |
| 可复现 Pipeline | 让能力生产可追踪 | 组件契约、持续数据变化 |
| 分布式训练 | 突破单设备规模与时间 | 通信、容错、集群调度、成本 |
| 在线 Serving | 在 SLO 内交付模型 | 生命周期、流量、线上质量 |
| LLM Runtime | 高效生成并管理 KV 状态 | token 调度、长尾、显存与长上下文 |
| 平台治理 | 跨团队复用与控制 | 抽象边界、策略冲突、组织复杂性 |
| Agent Runtime | 在环境反馈中执行任务 | 权限、持久状态、副作用与责任 |

演化不是所有团队都必须走完的成熟度阶梯。一个小规模离线模型没有必要复制大型 Agent 平台；一个高风险工具 Agent 即使流量很小，也可能从第一天就需要严格权限和审计。阶段描述的是问题何时出现，不是采购清单。

## 五条横向约束怎样穿过七个阶段

纵向阶段解释系统责任为何扩大，横向约束解释同一个设计矛盾怎样换了对象和时间尺度：

| 主线 | 早期形态 | AI System 中的形态 | 没有改变的核心问题 |
| --- | --- | --- | --- |
| Compute | CPU 上的通用程序 | GPU tensor kernel、并行训练与 token execution | 怎样让昂贵执行单元持续完成有效工作 |
| Memory | process memory、cache、virtual memory | parameter、activation、KV、Context 与 Agent state | 哪些状态应靠近计算，何时移动或淘汰 |
| Communication | IPC、socket、message passing | collective、activation exchange、KV transfer | 谁与谁交换什么，何时才算完成 |
| Scheduling | process/thread scheduling | pipeline、token、GPU、queue 与 workflow scheduling | 有限资源和执行机会怎样分配 |
| State | file、process 与 transaction state | checkpoint、request、cache、artifact 与 action state | identity、ordering、ownership 与恢复怎样保持 |

这些路线不应各自扩成一套重复的书。第 3 章负责提供索引，后续章节在自己的主要责任边界内展开机制，并通过横向路线连接相邻 Part。

## 控制闭环是系统成熟的共同标志

无论处于哪个阶段，系统从脚本走向平台的关键不是组件数量，而是能否形成闭环：

```text
declare objective
-> execute
-> observe
-> evaluate
-> decide
-> change with rollback
```

训练 Pipeline 的闭环比较新 checkpoint 与基线；Serving 的闭环比较实际 SLO 与期望；LLM 系统还比较输出质量与成本；Agent 系统还要评估动作结果和副作用。

自动化不等于闭环。没有 Evaluation 的自动重训，可能更快发布退化模型；没有权限约束的自动 Agent，可能更快执行错误动作；没有回滚和血缘的控制器，也无法安全纠偏。

闭环也不等于所有动作都能撤销。若自动建单也读了那份过期映射，恢复正确映射能阻止后续同类错误，却不会关闭此前误建的工单。即使逐张核实并关闭，已经发出的通知也未必能收回。同样，模型版本可切回旧版，但已发送的消息、已执行的交易或已泄露的数据未必可逆。系统应在动作前限制权限和风险，动作后区分回滚、补偿与只能止损的情况；这正是 Agent 状态机不能直接照搬部署控制器的原因。

## 本章在知识树中的位置

本章把第 3 章的能力生产、能力交付、控制治理和 Agent 闭环放到时间轴上。它解释了为什么后续 Part IV、V、VI、VII 分别会形成 Training System、Inference Runtime、AI Platform 与 Agent Platform。

本章不重复第 2 章：第 2 章问“模型和任务能力为何从规则演化到 LLM 与 Agent”，本章问“工程系统为何从 notebook 演化到 Pipeline、Runtime 和治理控制面”。能力突破会触发系统变化，系统成熟又会让能力规模化，二者相互推动但不是同一叙事。

当这些责任已经可定位，讨论未来才不必猜下一款框架名称。[第 10 章](10-future-of-ai.md)承接这套约束坐标，比较新设计把计算和状态移到哪里、把哪些风险交给新的执行者。

## 自检问题

1. 单机实验的第一个系统瓶颈为什么常常不是算力？
2. Pipeline 相比长脚本新增了哪些可追踪对象？
3. 分布式训练为什么同时是优化语义、通信和调度问题？
4. 在线 Serving 与离线 prediction 的控制目标有什么不同？
5. LLM runtime 为什么需要 token-level 状态与调度？
6. Runtime、Serving 与 Gateway 应怎样分工？
7. 平台 Portal 与平台 control plane 有什么区别？
8. MLOps、LLMOps、AgentOps 各自新增了哪些状态？
9. Direct Evolution、Layering、Principle Reuse、Analogy与Alternative Branch为什么不能混用？
10. 为什么演化阶段不是每个团队都要照搬的成熟度清单？
11. 自动化为什么不能替代 Evaluation、权限和回滚闭环？

## 小结

AI System 从单机脚本演化到平台，不是因为系统天然喜欢复杂，而是能力规模与交付责任不断暴露隐式状态。可行性之外，协作带来复现要求，单设备装不下或期限不足带来计算扩展，在线业务带来服务交付要求；自回归 LLM 引入 token 与 KV 状态，Agent 则把权限和外部行动带入运行时。这些责任可以组合，不要求先建分布式训练集群才能做在线服务。Compute、Memory、Communication、Scheduling 与 State 则提供另一组坐标，用来观察相同约束如何在不同阶段重新出现。

MLOps、LLMOps 和 AgentOps 描述的是被管理对象逐步扩展。系统设计应从当前瓶颈出发，引入足够的 Pipeline、Runtime 和治理能力，同时警惕没有真实复用或控制收益的平台抽象。

## Review notes

本章保持“系统形态演化”主线，不按年份罗列框架，也不重述第 2 章的模型范式。本轮结构 Review 增加系统考古的关系分类和五条横向约束，避免把原理复用误写成直接继承。后续 Review 应重点检查各阶段是否由明确瓶颈触发，以及 MLOps、LLMOps、AgentOps 是否仍以状态和控制责任区分，而不是变成市场术语。

优先核验入口：

- D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems", 2015: https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html
- Denis Baylor et al., "TFX: A TensorFlow-Based Production-Scale Machine Learning Platform", 2017: https://research.google/pubs/tfx-a-tensorflow-based-production-scale-machine-learning-platform/
- Martin Abadi et al., "TensorFlow: A System for Large-Scale Machine Learning", 2016: https://research.google/pubs/tensorflow-a-system-for-large-scale-machine-learning/
- Eric Breck et al., "What's your ML test score? A rubric for ML production systems", 2016: https://research.google/pubs/whats-your-ml-test-score-a-rubric-for-ml-production-systems/
- Woosuk Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention", 2023: https://arxiv.org/abs/2309.06180
- Shunyu Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", 2022: https://arxiv.org/abs/2210.03629
