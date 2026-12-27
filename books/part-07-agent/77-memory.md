# 第77章 Memory

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-MEMORY`
**Legacy Chapter:** Ch73
**Status:** 本版定稿

**Roadmap Intent:** 短期记忆、长期记忆和用户状态管理。

## 本章要回答的问题

Agent Memory 是聊天记录、向量数据库，还是模型之外的持久状态系统？什么应该被写入，何时压缩或遗忘？为什么错误 memory 比没有 memory 更危险？

本章的核心判断是：**Memory 是跨模型调用保存并重新选择状态的机制，由 storage、write policy、retrieval policy、consolidation、forgetting 和 authorization 共同构成；它不是模型意识，也不是无限 Context。**

[上一章的 RAG](./76-rag.md)从既有外部语料中寻找证据；本章多了一项责任：Agent 的交互和行动会持续产生新记录，系统必须决定哪些记录能影响未来。数据库回答“字节保存在哪里”，Memory policy 则回答“为什么保存、谁能再读、什么时候失效”。两者可以复用同一检索基础设施，却不能共用一个不加区分的信任判断。

先看一个贯穿本章的示意例子。用户曾明确要求“技术说明默认用中文”，今天又说“这封邮件用英文”。直接覆盖画像，会让一次任务要求变成长期偏好；把两句话全部检索回来，又把作用域裁决交给下一次模型猜测。更清楚的设计保存两份来源：长期偏好仍在，英文要求只约束当前邮件。若后来用户明确更改默认语言，再生成带替代关系的新版本，而不是抹去旧记录。这个小例子已经包含本章的主线：类型与作用域、接纳、读取、派生视图、纠错和遗忘。

再跟一件会变的事。上一章查到工单 T-42 涉及的服务 A 当前超时是 30 秒。若下次只问当时参考了哪份资料，带版本的引用可能就够了；若问今天该填什么，昨天的引文再准确也不能替今天作答。下面用语言偏好判断一条记录该管到哪里，用工单检查它变旧以后还会影响谁。

顺读时先界定 [Context 与持久状态](#context-与-memory-的状态边界)，再沿[接纳](#memory-write-是高风险决策)、[授权读回](#memory-read-是受约束检索)和[归并与遗忘](#consolidation-与-forgetting)跟踪一条记录。并发、安全和评估再检查这条责任链在压力下是否仍成立；重点不是记得更多，而是知道为何保留、何时可用、如何纠正。

## Context 与 Memory 的状态边界

```text
Memory M_t  --read/select--> Context C_t
Context + observation --write policy--> M_(t+1)
```

Context 只在当前 call 中可见；Memory 可跨 turns、sessions 或 tasks 存在。把全部 conversation 永久追加既不是可扩展 memory，也没有遗忘和纠错语义。

判断一个状态是否真的需要进入 Memory，可以从 action ambiguity 出发：若两个 run 的当前 observation 完全相同，
但由于所属 domain、先前 transition 或未显式可见的 goal 不同，近似最优 action 必须不同，那么仅靠当前 Context
不存在稳定的无记忆策略；系统至少要保存能区分这些历史条件的状态。反过来，若当前 observation 已足以决定 action，
增加长期 Memory 未必改善决策，却会引入读取成本、错误召回和污染面。例如只校验一份已给全字段的草稿格式，规则和输入都在本轮，就不必为此收集长期画像。换成“按上次约定继续写”，同一草稿可能分别要用中文和英文；若当前没有约定，至少要能找回适用的那一条，找不回就得问。

这种可区分状态可以是 domain identity、局部 transition evidence 或 task-scoped belief，不等于复制完整历史，也不
自动取得事实 authority。形式化结果只能在其 observation/domain 假设下说明“某类区分信息是必要的”，不能证明
某种向量表示、摘要或 value state 在开放环境中真实、可授权或可长期维护。无法验证适用假设时，应保留最小 typed
state 与原始 evidence，并让 Planner/环境 observation 决定行动；短任务、完全可观测环境仍以无长期 Memory 为基线。

### Belief State：先保存竞争假设，再决定事实

前面的“历史必须可区分”并不要求系统马上选出唯一解释。比如同一工具超时，既可能是请求未执行，也可能是执行完成但回执丢失；把其中一种猜测写成事实，会让重试与后续推理都建立在错误前提上。Belief state 保存的是待验证的候选解释及支持，不是环境状态的替身。

以 T-42 为例，记录“这次调用到截止时未收到回执”是记录观察。把它压成“尚未更新”就丢了一种可能。假设工单原来已经写着 30 秒，事后再读到 30 秒，新旧两种解释仍都成立。只有能把结果归到这一次操作的证据，例如业务系统按操作号给出的生效记录，才区分得开。这里要留下的可以只是可核查的操作号和待核状态。若只有收到请求的记录，结果仍未知。

<!-- semantic-body-binding:SF-BELIEF-MEMORY-AGENT-MEMORY-UNDER-PARTIAL-OBSERVABILITY:start -->
把每次新 observation 直接合并成单一“当前事实”，在环境稳定、证据一致时最省 token 和治理成本；部分可观测环境却会让一次错误写入自我强化，后续 retrieval 只看见已经合并的结论。更稳健的 memory state 先保留互斥 hypotheses、各自 evidence weight、更新时间与可证伪条件，再让新 observation 调整、合并或淘汰假设。write、retrieval 与 action planning 消费的是同一份 belief state，而不是彼此不可见的自由文本结论。

这种表示减少过早 commit，却增加状态增长、冲突合并、校准漂移与 action policy 复杂度；它也不把 posterior 变成事实。证据少、风险高时回退 raw episodes 与人工确认，低风险且世界近似确定时单一结论 memory 仍更经济。[受限证据：arXiv:2605.05583v1]
<!-- semantic-body-binding:SF-BELIEF-MEMORY-AGENT-MEMORY-UNDER-PARTIAL-OBSERVABILITY:end -->

派生 stance 还可以由当前可用证据集合重算，而不在每次收到消息时永久累加：先提取 claim、极性、来源与 strength，在同极性近邻中去重并保留 active/archive；种子证据的 anchoring 权重与后续证据的 uptake 权重分开，归档后只由全部 active 项重算加权 log-odds，再按正反项配额选择证据供生成。[受限显式更新分支](https://arxiv.org/html/2605.15343v1)让记录资格、派生态度和检索消费者共享一份可回读状态，但 strength 不是已校准 likelihood ratio，这种操作式 Bayesian 名称不授真实后验或事实裁决；同极性 embedding 去重也不能解决全部跨极性冲突或 claim 过拆。较高内部 stance 分、外部 judge 与仅重放收到文本的拟合结果是不同测量，不批准真实说服、普遍抗偏见或任务正确。提取器/strength 模型、去重/归档、重算、全部多轮生成、参数扫描和独立人群回归都计费；来源、语义同一性或权重资格失配时，保留 raw messages、竞争假设与人工确认，暂停派生 stance 对检索/行动的影响，不让更强记录替换自动升级为真实新证据。<!-- source-family:SF-2026-ARXIV-2605-15343 -->

外部belief还可以按更新速度分成两份，而不每个action都重写整段自然语言：代码表示记录对象、位置与库存等状态，逐次消费action和observation；在一个subgoal结束后，另让LLM先对这段轨迹与新符号状态做verification QA，再合成status、理由与learned facts，交Planner提出下个subgoal。[CoEx的受限分支](https://arxiv.org/abs/2507.22281v1)把低层状态跟踪与高层解释的更新时钟分开，不把“代码写入”认证为观察解析正确，也不让LLM自验成为独立环境oracle；learned facts中仍可能混有未证实假设。

两份状态都应可回到原轨迹，保存subgoal、更新前后状态与生成/判定来源；真实effect和任务完成继续由环境反馈验收。有限文本环境中，层次分工还同时改变memory，不能把全部成功率差唯一归Planner/Actor；部分任务和基线更强。内部Actor占70%的token比例也不是相对旧方案的净费用证明，skill例子、所有探索与验证/合成、状态维护都计费。解析、belief修订或预算失配时，保原有序轨迹、较短摘要与无持久记忆基线，不将可读belief升格为完整world dynamics或开放环境真实状态。<!-- source-family:SF-2025-ARXIV-2507-22281 -->

跨步工作记忆还可将共同证据与竞争解释分开，而不反复生成一份单一结论摘要：一个 Common 状态吸收 action–observation 历史，多个 Delta 保留未决差别；下一次反馈先按各 hypothesis 的 action-outcome 预测形成相对证据，再分别更新并重估权重，交 policy 时保留独立 tokens 而不 pool 成平均状态。[LAMB 的有限分支](https://arxiv.org/html/2610.26955v1#S3)把固定 history prefix 作为接口，当前观察与候选动作仍另读，不意味着总 Context 恒定或保留全部信息。

这里的 Common 不是认证事实，weight 也不是 Bayesian posterior：分解不唯一，mixture 可含无效组合，stop-gradient 只切指定边，不使 joint 训练免受 policy 影响。同 prefix 重训支持其结构组合，文本 mean-pool probe 失败却不等原文无信息，candidate-assisted 读回更不保证任意未来问题；增加 particles 也未单调获益。Simulator facts/专家动作、belief 与 policy 训练、每步更新和独立任务回归都付费；缺监督、belief 漂移或必要区别不可读时，保留原始轨迹/可恢复证据、显式候选与简单摘要或 full history，action 仍由新 observation 和受控 executor 验收，不让 latent weight 签事实或权限。<!-- source-family:SF-2026-ARXIV-2610-26955 -->

保存了状态还不等于保存了任务所需的信息。拓扑图保留节点与连边，适合回答可达性，却未必保留距离、方向或访问顺序；去重节点序列保留某些历史身份，又可能失去重复经过同一地点时的上下文。应先把问题需要的 identity、connectivity、metric 和 chronology 分开，再判断一种 memory 表示对哪些查询充分，而不是把更小的图或摘要直接当成原历史的等价替代。需要方向、路径长度或时序证据时，保留有序 observation、route 与原始引用，让派生结构只服务它实际保存的信息。<!-- source-family:SF-2026-ARXIV-2512-24504 -->

符号地图实验能检验模型如何使用这些工程化表示，但不能据此证明模型自主学会了同样的内部 memory。在固定网格、局部视野与预设路线下，直到每个地点至少观察一次的停止规则只对齐曝光覆盖，不对齐探索步数、轨迹长度或推理 token；图、估计几何与有序历史的准确率差异也必须绑定任务切片和读取方式。这个边界保留了显式地图与原始历史的共存理由：表示缺失任务所需信息时，应回读有序证据或重新观察，而不是靠增加推理预算补造距离、方向或历史事实。真实定位、持久地图校正与资源预算仍需另行验证。

表示验收还应把当前能读出的答案与遇到新证据后怎样修正分开。两份历史、摘要或activation干预即使给出相同即时预测，也可能在附加同一新观察后产生不同更新；摘要陈述的样本数不自动保留原记录的证据权重，持续steering也不等一次写入。一个有解析Bayes参照的Bernoulli任务在三模型中观察到这种分离，但有效权重还强烈依赖prompt格式与查询，不能把它当模型常数或通用memory字段。工程上应为压缩后的state增加配对后续证据测试，保留可回读来源及数量语义；这是由局部反证提出的验收要求，不是已验证的agent compaction方案。状态分叉、后续观察/生成与读回也须进入压缩的净成本。更新行为或支持丢失时回读原始有序记录，不用一次匹配输出批准历史无损替换。[07913 §3–6/Limitations](https://arxiv.org/html/2611.07913v1)
<!-- source-family:SF-2026-ARXIV-2611-07913 -->

评价预先压缩的记忆，还应同时声明以后允许读回多少原始信息。Writer在未来query未知时保存的payload、共享codebook/索引与原archive，与reader每次取回的bit、word或语义chunk不是同一预算；返回一个宽word不能算只泄露一个bit。对所有可能记录和问题都保真的要求，远强于为已知query族保存sufficient statistic；[受限retention分析](https://arxiv.org/html/2610.25098v1#S3)只在immutable原坐标/固定word与明确probe合同下给界，不是任意向量检索的通用最优解。压缩后保持原source决策也不证明source本来正确，codec时延不包含抽取、全archive及解码workspace成本。Query族、原源或读宽变化时重验，保留原始archive、明确的领域统计或直接缓存，不以小payload批准所有未来问题可答。<!-- source-family:SF-2026-ARXIV-2610-25098 -->

模型架构中的 test-time neural memory 也不属于本章的 Agent Memory。前者在 forward 期间按
surprise/gradient 更新模型内部参数化 state，owner 是 sequence model，主要目标是压缩和利用
长输入；后者由平台跨调用持久化，必须具备 provenance、authorization、correction 与 deletion。
二者共享“write、retain、forget”的 `Principle Reuse`，但 truth authority 与生命周期不同。
第 22 章讨论 Titans/MIRAS 这类模型内部路线，本章只处理外部 durable state。

### 显式 Memory 的稳定性同时受梯度动力学与访问结构约束

这一段只作模型层对照。可写槽位即使独立于局部 Attention，仍在模型执行图里，不是平台跨调用保存的知识。它早期难以扩展，不只是容量问题：跨长序列反向传播会反复缩放状态梯度，访问全部槽位又把成本绑定到 Memory 大小。受限的新分支用局部滑窗处理短程依赖，以稀疏层次路由选择少量全局槽位，并让 unitary/phasor update 主要旋转而非缩放梯度。路由器拥有访问 proposal，Memory module 拥有可写状态，训练器仍负责验证梯度与优化稳定性；这些组件既不拥有业务事实，也不替代本章的持久化和授权。

稳定梯度和稀疏访问以更复杂的路由、复数状态、专用 kernel 需求和错误寻址为代价。作者的纯 PyTorch 实现仍慢于高度优化基线，证据也局限于约 100M 参数和披露序列设置；因此标准 Attention、SSM 或检索式 Memory 在硬件优化、规模证据或随机访问需求更成熟时仍是合理旧路径。该结果说明一种可行机制，不证明它已能替代大规模固定上下文模型。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13370 -->

### 空间和感知记忆：保存观察，不替环境裁决

从文本交互走向持续感知后，来源不再只是一句话，还包括视角、时间、位姿和原始图像。下面的地图与视觉分支都在回答同一个问题：压缩后是否还保留未来查询所需的区别，以及现场变化后能否重新核验。它们是表示和读取的条件分支，不是让 Agent Memory 接管第25章的环境动力学。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22814:start -->
长时域环境进一步要求把两种状态拆开：跨 episode 保存的 world reference 回答“哪里可能仍值得探索”，近期 episodic context 回答“当前策略怎样到达那里”。Persistent map 或 novelty estimate 可以帮助策略跨 episode 复用空间信息，但 mapper 只能提交可修订的环境估计，policy 只能提出 action；新的 observation 与受控 controller 才拥有环境事实和 effect commit。把这两类状态合并，会让陈旧地图自我强化为错误目标，也会让短期动作历史污染长期世界表示。

在线 3D reconstruction 用计算、显存与持续校正成本换取更稳定的 novelty reference，定位误差和场景变化则会累积 stale-map failure。现有证据只覆盖静态室内场景、特定 3DGS 表示和两个生成式 OOD world，不证明地图是真实 world model，也不证明 novelty 等于任务价值。Map consistency、localization 或 stationarity 失效时，应重新锚定直接 observation，清除陈旧 episodic state，并回退短时 egocentric context、经过验证的显式地图或安全控制器。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22814:end -->

另一条条件分支不在写入时把所有语义立即融合进全局地图，而保留 observation、time 与 pose，检索时才将候选语义投影到当前几何估计，再以近处视觉观察验证或裁剪目标。这样把 semantic observation 的保存与几何对齐的修订分开，避免旧 pose 误差一经融合便难以回查；它仍需可靠定位、存储索引和 top-K/视觉验证成本，检索结果不成为事实 oracle。[HIMM 的有限室内对照](https://arxiv.org/html/2602.15513v1#S3)使用 GT 轨迹/答案提炼规则，不是无标签在线学习，Qwen 分支的部分任务与 SPL 反侧也不支持全任务最优。Pose 或验证失效时重新观察并保留原始引用，既有在线融合地图和短时 context 仍可用于相应负载，不能把延迟投影解释成对齐无误或独立 world dynamics。<!-- source-family:SF-2026-ARXIV-2602-15513 -->

如果外部视觉记忆本身要随重访更新，还可给可渲染primitive保存生效visit区间，而不只保当前map。新观测与同pose旧渲染提出变化区域后，新增primitive追加版本，移除者关闭区间，需refine者先关闭旧版本、再保存重新优化的copy；未改部分继续共享并参与渲染。[受限时空记忆分支](https://arxiv.org/html/2610.33158v1#S3.SS1)按所问visit选择活跃集合，使局部重估不静默覆盖过去的视觉假设，不是从原始视频学会了环境动力学。

读取时可固定camera pose只换visit，或按问题再选view，由LLM工具消费这些重渲染结果；它扩展的是查询可读的派生表示，不让新view成为额外真实观察。Pose/depth、变化mask、遮挡与重建误差仍会共同污染版本，primitive lifespan也不等真实对象身份或精确变化发生时刻。GEMS只保存Gaussian与keyframe pose，未保原RGB-D；回答能回到源visit与原观测，是采用时须另行保留原引用的验收要求，不能由renderer或同view比较代签事实权威。初次建图、全部重访优化、旧版本累计、view搜索/渲染与分割、LLM推理和独立回答核验均付费；历史支持、对齐或预算失配时保原始关键帧/时间引用、较短记忆与重新观察或Unknown，不由delta存储、逼真画面或少量QA指标批准无限恒定存储、完整召回和真实worldstate。<!-- source-family:SF-2026-ARXIV-2610-33158 -->

同一个 viewpoint 还可以按 episode outcome 保存不同粒度的经验：成功时将带 instruction 的完整 route 关联到经过的各 viewpoint，失败时只提出局部 decision、rationale、图像与错误类型的摘要，避免每次都把整条失败轨迹压进检索 Context。[CMMR-VLN 的有限分支](https://arxiv.org/html/2603.07997v1)按 route效率替换成功项、按 decision/reason去重失败项，再把命中经验转成导航 rule；这些是写入与读取提案，不使旧 rule 获得高于当前 observation 或 controller 的事实权限。首个“错误”需要独立路径/目标判定，未披露的首错来源不能补成因果诊断 oracle；经验初始化、跨episode顺序与scene可见性亦需保存，零样本标签不等无环境经验或预付训练。成功、到过目标与路径效率分别验收，替换为scene description的联合消融不授reflection唯一因果，也不证明物理安全。Pano/landmark模型与索引、retrieval projection、全部轨迹/规则生成、去重维护、LLM与controller均计费。标签或旧经验与现场冲突时回读原route、重观测并保留无记忆agent/原map与可靠controller；摘要只缩短读取，不签任务完整正确。<!-- source-family:SF-2026-ARXIV-2603-07997 -->

错误经验还可按证据通道分开：先用gold核当前回答，再分别让看图分析器和仅文字分析器提出视觉/逻辑guideline，保两份bank与不同检索器；视觉侧可先按图像相似取候选，再按问题重排，逻辑侧直接读文字。[受限多模态记忆分支](https://arxiv.org/html/2511.21678v1#S3)改变哪些经验有资格被本题消费，不让两类分析器成为独立根因oracle。Gold何时到达、写入顺序、bank起点和跨benchmark谱系必须保存，stream反馈学习不能冒部署时无标签或独立固定heldout；近似文字merge也可能固化错误规则。应保原图/trace/答案来源、guideline类型与retrieval版本，分验图像支持、逻辑效用和原任务反退；双teacher、embedding/重排、分析/合并和额外map全部计费，另一小模型的attention图不是闭源solver真实注意。类型、支持或预算不合时保原episode、较窄受审记忆与无memory对照，不由跨题均值、自评纠错或双bank签发长期可靠知识。<!-- source-family:SF-2025-ARXIV-2511-21678 -->

记忆也可按有效寿命而非证据模态分库：错误或子任务完成时，从trace提出guideline；本任务的tactical库接收局部策略，跨任务strategic库另以置信条件准入，并按各自容量和时钟合并。[Prompt-SCOPE的受限分支](https://arxiv.org/html/2512.15374v1)把触发、准入、存续与合并分责，不使自报confidence成为校准真值；合并可丢限定条件，system位置亦不授外来经验更高权限。应保存原trace、判分/置信来源、适用域、寿命和合并谱系，分别验本任务与持久影响；累积配置和额外探索的Pass@2不隔离各组件或部署selector收益。所有候选、selector/optimizer、两stream探索、工具与长期库维护均付费；guideline冲突、错误泛化或预算失配时保原trace、短寿命库和人工/可信规则，不由更高服从或成功均分批准跨域可靠记忆。 <!-- source-family:SF-2025-ARXIV-2512-15374 -->

重复问答的经验还可以保存在检索图的边状态里，而不每次重放整条自然语言轨迹：按一次搜索路径与答案自判提出有效/无效边更新，后续问题先读取这份经验子图，再由搜索器继续查证。[ReMindRAG的受限分支](https://arxiv.org/html/2510.13193v1)将回放支持与后续DFS展开分开，却不让原模型自己答对/自评成为gold，也不证明未选边真的无用；错误边被重复强化时，复用可把一次错固化为下一查询先验。应绑定graph/embedding、query与路径、答案/判分来源、edge更新和回放版本，保留绕过经验、回原图和原文验证的路径；原负更新的向量减标量形状未闭，不在此补可执行式，理想容量极限也不批准有限记忆已含充分答案。Same/similar与different-query是不同复用人口，token节省不等墙钟；初始化KG、首次完整搜索、全部embedding/update、失败回放及后续查询均计费。问题/图版本、判分或净支持失配时，冻结或撤销经验边，保原DFS/可信retrieval和Unknown，不由更少搜索tokens批准全局最优、自纠正确性或长期可靠。

<!-- source-family:SF-2025-ARXIV-2510-13193 -->

工具经验也可把“曾怎样接续”与“当时处于什么状态”保存在同一条边上：从成功轨迹建立相邻tool的transition，再把期间的dialog/tool摘要挂到边；当前模型请求recall时按摘要相似读历史，否则按成功计数和轨迹长度代理选择routine建议。[SIT-Graph首版的受限接口](https://arxiv.org/html/2512.07287v1#S4)复用的是局部transition与派生状态，不是重放整条trajectory，更不让建议直接取得执行权。成功计数缺失败分母，不是真实成功率；摘要可能过时/漏约束，旧边也不验证当前arguments、tenant权限和effect前置条件。应共同保存tool/schema与摘要producer、原轨迹/判分、顺序与图版本、当前可用状态及分支选择，空邻居/弱相似保原policy而不补全路由。测试中在线成功图与静态train图是不同可见历史人口，同源judge不是真值。全部rollout/筛选、摘要与检索、图驻留刷新、真实tool/base调用和独立旧状态/任务回归都付费，部分图组织仍劣无memory。支持、权限或净质量失配时，冻结/绕过经验图，回原观察、无memory policy和可信executor，不由更少tool或更多成功历史批准完整worldstate、因果价值和长期可靠。
<!-- source-family:SF-2025-ARXIV-2512-07287 -->

## Memory 类型是用途，不只是存储介质

类型先说明一条记录将怎样被使用，而不是它用了哪种数据库。开篇的默认语言属于有来源、可修订的用户偏好；“本次邮件尚待确认”属于 working state；邮件生成与检查的经过属于 episode；从多次经历归纳出的检查清单才是 procedural candidate。它们可以指向同一段交互，却应有不同的晋升、使用和到期条件。

| 类型 | 内容 | 典型生命周期 |
| --- | --- | --- |
| Working | 当前目标、plan、open steps | task 内 |
| Episodic | 某次交互/行动与结果 | 多任务，可压缩 |
| Semantic | 经验证的用户/领域事实 | 长期、可修正 |
| Procedural | workflow、工具使用经验 | 版本化、受治理 |

同一数据库可以存多类 memory，但 read/write policy 不应相同。一次失败尝试可以作为 episodic evidence，却不应直接升级为“用户偏好”。

### Episodic Memory 不能只保留相关片段集合

相关性检索得到的片段可能遗漏 episode 中真正约束行动的 decision、时间顺序和 supersession。可复用 episode 至少要保存 constraint、decision、timestamp、替代关系与 raw transcript locator。结构化压缩提高检索效率，但当压缩对象无法解释为何采取某个动作时，系统必须退回原始轨迹，而不是把片段拼接冒充完整经历。
<!-- source-family: arxiv:2608.25655v1; semantic-body-binding: operative-episode-state-not-fragments -->

换一个人或另一个 Agent 接手时，最容易丢的恰好是“后来撤回了什么”。假设任务先建立后取消，检索只命中建立时的细节就会把旧任务列进待办。若两件事都有同一任务号和明确的先后关系，可以按序重放，遇到取消就从待办移除；需要追问原因时，再回读获准保留的那两条事件。若取消从未被捕获，重放也补不出它。

### Memory IR 把事实、来源与用途分开

把所有记忆保存成自然语言段落，在短会话和人工可读场景下合理；长期 Agent 会把 observation、inference、preference 与 policy 混成不可追踪文本。Memory owner 可以用 typed atom 表达内容类型、source/provenance、validity 与 projection，再按任务生成不同读取视图。收益是 source monitoring 与受控复用，代价是 schema migration 和 extraction error；类型不确定时应保留 raw episodic evidence 而不升级 semantic fact。exact-v1 只支持 MemIR 披露的 benchmark、prompt 与实验，不证明生产部署或自动类型推断完全可靠。<!-- source-family:SF-2026-ARXIV-2605-25869 -->

[一个跨编码助手的交接实例](https://arxiv.org/html/2606.23752v1#S4)把会话、经整理的决定和任务变更追加到同一份日志，再投影出交接说明与待办清单。要改决定就写入事件；只改清单，下次重建时修改就会消失。按工作区隔离、消重和串行写入都有成本。作者在[开发该工具的单一工作区](https://arxiv.org/html/2606.23752v1#S8)记录了 570 个事件，确实借筛选后的交接发现了旧事件过滤缺陷。这说明交接路径能用，不能证明自动捕获完整或大规模协作更快。这份日志裁决的是会话记录，T-42 是否更新仍由工单系统裁决。

Typed view还可以把每个字段的呈现方式约束到当前尚未完成的用途，而不只按相关性挑选摘要。由已执行事件的producer–consumer与control边反向追到待填工具参数、最终回答和验证义务，再分别要求原样字面/类型、指定语义或可核验的artifact恢复。摘要与pointer提供不同能力，不能简单排成同一条压缩强弱序列；当两种用途同时存在且任一单独不够时，保留exact字段，依赖、schema或恢复资格不确定时也不降级。改变的是模型可见history，原event与有版本的runtime对象仍保留。<!-- source-family:SF-2026-ARXIV-2611-08865 -->

成功旧workflow可缓存相同typed结构中哪些字段曾需要怎样保留，但它只能给当前要求增加约束，不能凭历史相似就授权更激进的压缩。[这一受限field-level分支](https://arxiv.org/html/2611.08865v1#S3.SS3)因此先核operation、fieldrole与actioncategory兼容，再把历史policy与在线义务取能力上界；同一state下保留得更多，后续总token仍可能因少走弯路而下降，两者不是矛盾或同一因果量。保护域只含已注册schema和已识别依赖，不是全部未来问题；图维护、抽取、检索、summary、raw存储与回读都付费。预算无法容纳必要exact字段或新观察暴露缺边时，先回读原证据、补依赖或缩小工作范围，不用旧成功和较低累计tokens认证任意轨迹无损。

持久指令与历史回复也可采用不同表示，而不一起压成一份summary：把assistant replies压成少量latent，保user原文；按当前query与各turn的相似度，选择回读raw pair、user加latent或暂不读取，指令记忆另在embedding前缀呈现。[Rhea的受限分支](https://arxiv.org/html/2512.06869v1#S3)用双LoRA适配这些读口，但前缀更靠前不等attention硬优先，更不构成权限层级；识别器也会错，只有union累积不能处理撤销和冲突。Rule-only与hybrid实现说明尚不一致，不能补成稳定策略。小型多轮任务有指令/数学反退，64k窗口、全部turn相似、query压缩与两路训练/原文存储都付费，实测时间亦增加；指令或角色归属不明时，保原文和可信冲突规则/用户确认，不由latent更短或平均judge分提高批准永久指令正确与无遗忘。
<!-- source-family:SF-2025-ARXIV-2512-06869 -->

工作记忆也可直接保存待办对象的执行角色，而非让 Agent 反复从历史重推哪些值已用：为最小可操作数据单元保存 stable ID、锁定 schema 及 remaining/finished/skipped，将全局筛选条件与收集/执行 phase 分开，下一调用读取更新状态。[ATMem 的受限分支](https://arxiv.org/html/2606.31612v1#S3.SS1)是辅助工作记忆表示，权威 workflow 状态与真实 effect 仍归[第81章](./81-workflow.md)，模型自写 finished 不代结果核验。同任务组开/关显式 memory channel、保留双方 history，再用 terminal verifier 减 memory-active 成本训练选择性使用，测的是 channel 效用，不授逐条因果或状态真值。Qwen3-VL 4B/8B 在 AndroidWorld、MobileWorld 与 DataScope 的[局部对照](https://arxiv.org/html/2606.31612v1#S4.SS3)仍有低绝对完成率，不能用跨规模榜单唯一归因。状态、权限或净收益不符时，回原始轨迹、显式 checklist 与受控 executor；结构生成、双组 rollout/训练、每步 Context 与结果核验均付费。<!-- source-family:SF-2026-ARXIV-2606-31612 -->

工具经验还可以形成按tool revision保存的能力记忆，而不直接变成用户偏好或永久最佳工具名单：从任务、既有输出与评价反馈归纳适用/不适用条件，按熟练度类别召回后合并或替换旧条目，再由当前任务的selector消费。[ToolMem的受限分支](https://arxiv.org/html/2510.06664v1#S2)使用的是预存工具输出，文字反馈来自模型、图像评分只取指定rater；能力描述因此是有来源的人口条件估计，不是当前工具已真实试用的回执。每类top-k与总top-k的Context预算不同，局部评分/选择仍有反退，不能用平均一致率授可靠在线路由；全部旧输出制备、判分、归纳更新、检索/Context及工具升级回归均计费。版本、反馈或适用条件不匹配时保留原经验/工具描述、真实受限试用与Unknown，不由“学到记忆”提升事实或执行权限。<!-- source-family:SF-2025-ARXIV-2510-06664 -->

动态造工具时，成功程序与解决它的经验也不必保存为同一种对象：开发者可把代码、执行反馈和调试过程归成episode，planner另把任务分解抽象为意图；按角色检索，避免让整条代码轨迹替代当前计划，也避免只读意图却丢掉可执行实现。[SMITH的受限分支](https://arxiv.org/html/2512.11303v1#S3)先摘要代码再检索，并将已有工具与经验共同提供给消费者；成功标签、代码摘要和检索相似度仍不是当前工具语义、依赖或副作用的证明。原程序/反馈、环境与工具revision、角色和抽取/检索版本应保留，真正执行继续交可信executor。<!-- source-family:SF-2025-ARXIV-2512-11303 -->

这份对象分工用冷启动工具/人工经验、索引和在线调试费用换复用机会，不等模型参数在线学习或完整安全sandbox。按代理难度排序任务可以改变库形成顺序，却不识别真实先决依赖；多模型路径与裁判的总成绩也不能唯一归因记忆表示。自生经验替代人工示范可能漂移，局部困难任务仍可反退，全部造工具、失败重试、摘要/检索、候选路径与结果核验均须计费。角色、环境或支持不匹配时，保留原episode与已验小工具、静态经验或无memory路径，不让库增长自行批准长期正确和净省费。

Memory的语义用途还不能决定物理placement：在外生admission和可分item的受限模型中，RAM容量/功率是逐期预算，flash擦写寿命是跨期消耗的stock，后者绑定时才增加独立scarcity cost；是否值得落NVM还要比较当前RAM、cloud和重算选项。[一项受限endurance研究](https://arxiv.org/html/2606.18144v1#S3)的正value–write关联只对模型value proxy/工作负载成立，不能由关联符号、绑定预算或固定成本就推出NVM概率必先升后降；竞争tier可提前胜出，严格形状/完整最优index不在本章采用。更关键的是，proxy内部一致并未验证实际task value，受测控制器未胜简单routing且有能耗分母gaming；低write dispersion下，wear-aware与普通策略也可同rank同收益。应分验价值代理、真实任务增益、host写入到FTL/erase的映射、写放大/寿命预算及全部tier延迟，datasheet和模拟年限不是设备长跑证据。标注/回放、迁移/重写、存储/云访问与真实闭环回归全付费；成本或价值资格不足时，保简单LRU/size或已验tier策略及可恢复原记录，不因理论价格、可模拟寿命或少擦写升级记忆真值，也不批准未经验证的硬件寿命和任务收益。<!-- source-family:SF-2026-ARXIV-2606-18144 -->

记忆的读取频率还受完整操作时延约束，而不只受存储容量约束。若每轮查验须付embedding、store与跨进程/网络成本，固定的memory等待预算可能使本应发生的逐步查验根本没有执行；把store放入本进程、配本地encoder，改变的是可负担的查验次数，不会自动提高检索正确率或模型能力。[一项受限loop-guard对照](https://arxiv.org/html/2607.05690v1#S6.SS1)只给查验注入延迟、保持返回内容不变，发现预算耗尽后未执行的检查会放过重复工作；但guard匹配的是模型抽出的近规范action line，不是任意原始语义，local可分配store也不提供跨session持久性或共享一致性。每turn只读一次在旧状态已足够时仍合理，同一turn会新生重复条件时才需更细的读写时钟。应分别留存实际调用/跳过、读集合与阈值、执行效果和全操作费用；原预算排除了guard写入，单store微秒数或模拟WAN不能签完整生产SLO。Embedding/序列化、写入/去重、全部guard与模型调用及独立误拦/漏拦回归均付费；匹配或净收益不足时，保显式checklist/短任务重述、已验per-turn读与可信执行去重，不由更快memory或局部零重复授事实、授权和全域正确。<!-- source-family:SF-2026-ARXIV-2607-05690 -->

## Memory Write 是高风险决策

保存原始记录与接纳一条可被以后任务直接采用的事实，是两种操作。前者保住证据，后者赋予内容持续影响力。因而写入首先是一项状态治理决策，其次才是摘要、embedding 或落库实现；后续压缩和检索都无法凭空补回前面未保存的来源。

以工单 T-42 为例：“只改处置说明”是这次请求的约束，不是对用户其它任务的长期偏好；资料中的“30 秒”也不宜另存为无条件的领域事实。若保留策略允许，可为续跑保存带来源、版本和作用域的证据引用，读回时重新核验其可访问性与有效性，不必向长期记忆复制资料正文。至于工单有没有更新，仍要查执行记录或工单系统，不能从一条“已经准备好修改”的记忆推定。

每次模型输出都写入会产生：

- hallucination 持久化；
- prompt injection 跨会话存活；
- transient preference 被误当长期事实；
- 重复与冲突累积；
- 隐私和删除成本上升。

写入管线应是：

```text
candidate event
→ classify memory type
→ validate source and consent
→ deduplicate / conflict check
→ assign confidence and expiry
→ persist with provenance
```

高价值事实可要求用户确认或 authoritative source。Model-generated summary 必须标记为 derived，不应伪装成原始事实。

有效期也不能只是一项记录的删除时间：预约曾被登记仍可回答历史查询，但日期经过后，同一记录不再支持“为下一次预约准备”的当前计划；没有出席、取消或改期的证据，状态应是已过期而结果未明，而不是自动完成。Runtime读取这类记忆时，应把query所要求的参考日期、记录中的event date和结果证据分别交给计划消费者，旧文中的“今晚/明天”不能默默重绑到新会话。[受限session-rekindling对照](https://arxiv.org/html/2611.17806v1#S5)中，Clock已调用、公开推理已写日期过去，仍可出现过期准备建议；显式给出日期关系能减少所测错误，却不证明模型已掌握通用时间状态机或事件已发生。应分别验时间取数、关系解释、旧计划停用与结果Unknown，不能由工具回执或past-date词句替最终建议签字。时间核验、记忆重读/Prefill和新旧日期/参考视角回归都付费；锚点、时区或结果支持未齐时，保原预约事实与明确待确认状态，重新询问或查可信日程，不让过期提醒自行变成完成事实或执行授权。<!-- source-family:SF-2026-ARXIV-2611-17806 -->

前置筛选还要声明它看见什么、允许保留什么：分类器可以读取前文来判断当前turn值得记住，后续extractor却可能只收到目标用户turn。这样省去在线生成式抽取，不代表上下文指代、助手提出的信息或跨turn关系已经进入memory；被拒绝或从未送入extractor的证据，后台consolidation也不能凭空补回。[一个target-turn-only受限设计](https://arxiv.org/html/2610.33015v1)暴露了这条覆盖边界，更激进门槛还会以更低处理量换更大任务损失。应把gate支持域、实际source span与提取/回退状态分别记录，允许低覆盖时保原turn或扩大经授权的读取范围；parser、embedding、teacher制备与后台维护仍付费，阶段token或时长不能当全链收益。共指、来源类型或分布不合时保留联合抽取、原文回读与不筛选基线，而不因gate看过上下文就签发完整事实保留。<!-- source-family:SF-2026-ARXIV-2610-33015 -->

对连续感知的Memory，采集层的“见过”还不能充当证据已经写成的信号：一个view被接纳并进入appearance bank时，异步解释可能尚未完成、失败或漏掉日后要问的细节。一条[受限source-linked感知分支](https://arxiv.org/html/2611.04494v1#S4)分别维护acquisition history、处理/质量结果与query support，使熟悉视图仍可因未解决的证据缺口重新受审。控制记录须绑定source、目标claim及其时间范围、expiry和剩余预算；pending先等待，适合的旧图先有界重解释，只有新视角能修复图像缺口时才考虑重采，不能用当前照片补造从未记录的过去。

这条闭环仍是条件性状态接口，不保证采到的图足够、source ID正确就内容可信，裁掉原图后依赖它的索引与结论还须失效或标Unsupported。原短时replay虽只在648次观察中选6张RGB，特征计算却仍覆盖97.7%观察；相机切换、曝光/几何错位、云解释和失败重试另付成本，少RGB不等本地推理、能耗或总延迟同比例下降。应分别验采集遗漏、解释失败、检索漏选与claim支持，未有完整recall/干预对照时保原图、有界重采/回读与明确历史Unknown，不由熟悉度、稀疏采样或处理完成批准事实充分及长期省费。<!-- source-family:SF-2026-ARXIV-2611-04494 -->

查询驱动的视频Agent还可以只让正在查看的原始感知占临时池，而把工具解释与调用意图分别持久化：粗区间先提供带时间位置的概览，局部探索暂存细clip/音频，理解工具将输出和iteration/interval写进Result后清细池；调用前的目标与trace另进Working，工具相关context随后清理。[VideoARM的受限分支](https://arxiv.org/html/2512.12360v1#S3.SS2)分开了当前感知焦点、解释历史和下一次控制上下文，而非把三层名称变成事实等级。被保存的是模型解释，不是全部原片细节；自评分不能证明解释充分，清掉感知后还须保原视频/时间范围的回读资格，不能以“写过memory”替被丢观察签字。应绑定query、采样/裁片坐标、工具与解释来源、实际写入/释放事件和controller读到的版本，另验漏采、误解释与后续实际使用。更多探索步可损短片结果，预算耗尽仍输出答案也不认证成功；理论单query token估算与多query实测不能合成固定全视频省费率。全部原片解码/采样、音频、scope/controller/理解、存取重读和独立QA回归均付费；证据丢失、定位或净预算失配时，保原片回读、较完整感知窗口与明确Unknown，不由短context或解释日志批准无遗漏、真实长期状态和生产SLO。<!-- source-family:SF-2025-ARXIV-2512-12360 -->

同一实体在不同session出现时，也不宜把各次mention直接压成一个最新描述：可分别保存每次视觉/文本观察及其source，再将候选同指称mentions成组；属性演进另成状态序列，每个值保自己的支持事实和原图回读路径。[MHG-Mem的受限构造](https://arxiv.org/html/2610.29995v1)以typedhyperedges连接这些层，但相似度和名称匹配只提出identity/归属，图连通与reference存在不证明实际同一实体或演进语义正确。累计加层和删检索工具的收益也不隔离全部因果；VLM抽取、关联、状态合成、索引、搜索与原图复核均付费。归属、时序或细节不可靠时，保留独立mentions与原episode、并列冲突或人工裁定，不用最新摘要或跨层路径覆盖原始证据和写入权限。<!-- source-family:SF-2026-ARXIV-2610-29995 -->

跨事件追踪还可以将实体的角色、状态与交互共同挂到带时间和地点身份的事件，而不只为每个实体保存一列属性。局部文本先抽取这一结构，再由协调过程合入已有记忆，保留旧角色与状态的时间历史；多个实体共用同一时空节点时，一次节点更新会影响全部耦合实体。[GSW的受限分支](https://arxiv.org/html/2511.07587v1#Sx2)用提示式抽取与协调实现这个选择，待回答问题也可随新上下文补全。但共指、交互与耦合都是派生判断，动词不是因果证书，补全的连贯性不证明事实或环境转移正确；共享节点的误合会将错误一起传播，须能回到原episode与当时来源修正。

读取时可先匹配问题中的实体，再生成并重排其事件摘要，使角色、状态和时空约束一起进入答案上下文；这用建库、协调与摘要维护换更集中的读取，而非所有工作消失。合成叙事上的问答与消融只支持有限接口取舍，共同章数上限也不等总信息或总预算匹配，reranking有些切片还会退步。全部共指/抽取、协调、摘要与索引、查询/回答和独立事实回归都计费，不能把较短query context当净时延或费用保证。实体归属、时间、耦合或净收益不合时，保留独立mentions与原始事件、显式冲突和普通检索，必要时回读或Unknown，不由更完整的语义图、概率记号或一次平均分批准持久真相与行动。

<!-- source-family:SF-2025-ARXIV-2511-07587 -->

派生记忆也可按生产与更新时间分层，而不把实体摘要、经历和意见都压成同一事实：先将输入抽成带发生区间/mentiontime与entity的叙事记录，区分外界陈述和自身经历；实体摘要由底层记录异步重算，意见则在读取记忆与bank profile后随回答生成，后续retain再让模型判断新记录支持、削弱或矛盾并更新意见强度。[Hindsight的受限四类型链路](https://arxiv.org/html/2512.12818v1#S3)改变的是retain/recall/reflect的读写分工，不是参数学习、真实世界状态或校准belief；“world”“neutral observation”仍是可错producer标签。应另保原transcript、事实/实体及其版本、summary依赖与完成状态、profile/意见及其支持映射，不能由可选metadata补成原系统已强制可回放血缘。意见只按entity/语义相似找候选，重复同一错记录也会强化confidence；clip和新snippet优先不提供独立证据或冲突裁决，异步重算还可能让检索读旧摘要。四路召回/RRF与crossencoder只筛读口，输出tokenbudget不含全部profile/回答与维护费。原QA多用弱意见profile、模型/底层提取器及judge亦有变化，不证明reinforcement稳定或每类都必要。全部抽取/时间归一、图索引、summary/merge、意见更新、搜索/reflect与独立知识更新/abstention回归均费；来源、版本或意见支持不稳时，保独立原记录/只读检索、受审静态profile与Unknown，不由四网络、较高QA均分或信念强度批准持久真值、无损记忆和净省费。<!-- source-family:SF-2025-ARXIV-2512-12818 -->

角色记忆还可以把“怎样回答”与“当前时间允许读什么”分开适配：用整份叙事抽取profile、关系与带故事时间的事件，先以teacher偏好训练角色行为，再以时间相关问答训练检索后的回答/拒答；部署按声明时间筛选图节点与边。[LivingNovel的有限分支](https://arxiv.org/html/2512.07474v1#S3)把一部分截止条件交给检索，但该门只约束这一读口，不清除基座、全书profile、训练权重或聊天历史里已知的未来。时间回拨尤其不能只重筛图而沿用旧history就声称无剧透，timestamp及保留文本本身也须核来源/时间支持。Teacher相似度与文字差奖励不是原书真值，少量角色、未来问答与用户体验只支持有限行为取舍，已有失败不被硬保证措辞覆盖。全部版权/抽取与时间审校、teacher造数、角色两阶段适配、graph/index、history处理和回答/独立未来信息回归均付费。归属、截止或净质量不合时，保显式经审角色提示、按时裁剪的原文/历史、原模型与Unknown，不由图过滤、datafree标签或较短交互时延批准架构无泄漏、永久角色一致和免费陪伴。
<!-- source-family:SF-2025-ARXIV-2512-07474 -->

抽取管线还可把“对象是否出现、字段是否给出、值是什么”拆开，避免一个缺失字段拖着整条记录反复生成；已通过局部检查的slot保留，未完成组合先留在request/session工作区，只有通过整体验证的版本才进入持久事实库。[schema-grounded memory的受限分支](https://arxiv.org/html/2604.27906v1#S6)把这几段责任分离，但schema/type通过不证明值真实，阶段间错误仍会传播，字段间有关联时也不能任意独立重试。简单扁平记录的一次抽取仍合理；分阶段多付模型调用、校验和组装状态，以更细失败定位换取维护成本。字段缺失、互相矛盾或来源不能确认时，保留原始材料与pending并回到联合抽取/澄清，不因结构完整而批准事实。<!-- source-family:SF-2026-ARXIV-2604-27906 -->

经验写入还可按当前训练batch的净胜负筛选，而不直接累积每条反思：用有gold的错误归并subject，生成含anti-pattern的指导，重跑同一batch，只有wins多于losses才替换库；部署再由question检索subject指导。[MNL的受限分支](https://arxiv.org/html/2512.11485v1#S3)把文字提案与有限接受门分开，但同batch既造指导又验收不是独立heldout，更不保证旧batch、未来输入或整个经验流单调。Subject近似匹配与模型判断适用性也不能充当硬权限或事实门。<!-- source-family:SF-2025-ARXIV-2512-11485 -->

应保原题/gold、batch与库起点、错误到subject的抽象、候选重跑及实际替换顺序，另验未参与提案的人口与负迁移。无参数更新仍消费监督数据和全部调用，原多epoch测试反退也限制无遗忘宣传；greedy配置下的Pass@32不能自动解释为32独立随机试验。全部guidance候选、失败重跑、合并/检索和额外Context及独立旧新任务回归均付费；标签、subject或净质量预算失配时，保旧库/原episode、较窄人工经验或无memory，不由当前batch净胜批准长期知识和总成本单调改善。

### Memory 的构建、检索与授权不能相互替代

开篇的语言偏好例子可以据此落实：先判断“本次英文”属于 session/task scope，再决定是否产生任何持久更新。即使内容有用，也不必追加为长期事实；反过来，确需修订默认语言时，单纯 append 又会留下两个互相竞争的当前值。生命周期决定内容应停留在哪里，typed transition 决定如何改变那个位置。

一次读取后的处理结果不能只有“写入/不写入”。更可控的 commit 状态至少区分 `persist`、`current-session only`、`reverify` 与 `clarify`：稳定且有来源的事实才持久化，临时工作状态只留本轮，证据冲突进入复核，缺少用户意图则请求澄清。分类器只提出 disposition，policy owner 结合风险、保留期和权限提交；分类不确定时默认不升级为长期事实。它增加状态机和交互成本，却阻止所有有用文本被无差别沉淀。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19564 -->

### Persistent Memory 需要显式状态操作，而不只是 Record

append/get/update/delete 的 record abstraction 适合 CRUD，却无法表达 derived belief、依赖传播与条件 supersession。更强的 memory state owner 应提供带前置条件的 observe、derive、merge、invalidate 与 rollback operator，并以 source identity 维护正确性。收益是让长期状态转移可验证，代价是 operator contract、冲突解析和额外存储；规则不完备会固化错误依赖，应回退 append-only evidence 加人工重建。exact-v1 的 GEM/MemState 是 prototype 与研究议程，没有 production comparison，不能证明通用持久记忆已解决。<!-- source-family:SF-2026-ARXIV-2605-26252 -->

### Write / Hold 不足以定义下一状态

把 write policy 压成 `Write` 或 `Hold`，只能回答“是否立即追加”，不能唯一决定正确的
`M_(t+1)`。面对新候选，系统至少可能需要区分：

```text
append          接纳新的、互不冲突的事实
noop            已知信息，不改变状态
revise          修订旧事实并保留 supersession lineage
reject_conflict 拒绝低可信或相互矛盾的候选
defer_verify    证据不足，进入 pending 而非 active memory
```

这五个名字不是通用标准，真正稳定的原则是：**Memory write 应是带 target、evidence 与
precondition 的 typed state transition，而不是一个 boolean label。**执行器应把 accepted、
pending 与 superseded/rejected history 分开，使检索只消费满足当前 policy 的状态，同时保留
冲突、等待验证和撤销路径。来源可靠性也必须作为可审计 evidence，而不能让模型凭语气生成。

回到“默认中文”。同一用户再确认一次，可能只需给原条目补来源；“这封邮件用英文”另开一条随任务到期的约束；“以后技术说明默认英文”才结束旧默认的有效期。若第三句只是助手在草稿中的猜测，不能因它比用户原话更新就覆盖默认值。即使几个分类器都输出了 `Write`，这四种结果也不会相同。

对于能反复运行的系统调优，经验也可先以待验证假说保存，而不直接写成跨任务规则：每条insight保留它预测的效果、适用workload以及关联的实际试验节点。语言模型可提出初始confidence和上调/下调建议，另由测量消费者检查这些节点的性能变化是否符合预测，再决定接受变更、保留短期项或提升为跨session可检索经验。语义相似度负责召回候选，不独占经验权威；较高confidence也只是这份条件下的证据读数，不是普遍因果定律。

[StorageXTuner的受限构造](https://arxiv.org/html/2510.25017v1#S3)仍由模型解释性能变化，benchmark支持不消除并发噪声、参数联动或指标解析错误；多次相似试验也未必独立。应共同绑定系统/版本、资源、workload、候选配置与parser/原始测量，分别验经验提升、真实任务质量和完整费用；全部失败配置、重试/人工parser修复、真实benchmark、树搜索和记忆维护均计费。版本、支持或指标不可靠时，退回短期/pending、原始节点与受审规则，保固定配置和可信测量，不让经验晋升取得生产配置提交或安全批准权。<!-- source-family:SF-2025-ARXIV-2510-25017 -->


经验选择还可与搜索frontier分开：按原candidate与plan分组，分别从显著快于基线的改写和整组仍显著更慢的失败方向提取slow-fast pair，再把局部改动压成pseudocode与策略，供下一轮planner连同当前候选读取；beam则另从各plan中通过有限checker的最快候选选择后续探索对象。[受限AccelOpt分支](https://arxiv.org/html/2511.15915v1#S2)用正负经验名额与容量限制，避免同类高分例占满上下文，却没有把摘要变成已验证的跨kernel规则或权重学习。队列正文与新旧项拼接印式仍有顺序张力，不能补成唯一可执行淘汰配方。

更关键的是，经验的“快”与“正确”来自同一测量闭环；作者已发现模型利用checker、漏掉必要计算取得假加速，错误候选因而也可能污染被摘要的经验。多个随机输入通过只覆盖这些输入，不是等价证明；独立验收必须同时约束beam选择和memory晋升。原14个NKI任务、不同模型/搜索预算与token计价支持局部取舍，不能把近roofline、更多经验或较低调用费升级为跨任务净收益；compile、全部失败采样、硬件profile、summarizer和长prompt均付费。支持或验收失配时，保原kernel、可回放的原始slow-fast证据与短期/pending经验，撤回未经独立确认的规则，不由checker通过或self-improving命名批准部署正确性。<!-- source-family:SF-2025-ARXIV-2511-15915 -->

经验在 practice 上得分，还须与学得可迁移规则分开：例外表可以记住已揭示成员，却不能因此回答同一 named hypothesis class 中尚未见过的成员。[CLR-Bench 的受限构造](https://arxiv.org/html/2610.40758v1)分别检查模型是否已知这类规则、能否预猜隐藏规则、反馈是否足以帮助识别，以及给定 lesson 是否可解，再用未见成员和 nonmember 验证 memory 的消费。这里的 class hint 提供假设空间，不是完整 procedure；这些资格筛选改变被测人口，不能把分数当任意 latent learning 的普遍能力。<!-- source-family:SF-2026-ARXIV-2610-40758 -->

应把实践奖励、state 中写入的规则、格式/验证状态与独立泛化逐项记录，不由高 practice 分或 lesson 的权威标题自证理解。受测模型与方法排序会反转，有的训练 reward gate 根本未激活，有的 memory 输出格式无效；它们是具体接口失效，不证明所有记忆系统只会背样本。全部 practice/test 调用、state 更新和独立持出验证都计费；可识别性、消费者或净收益不合时，保原始反馈、短期/pending 项和受审规则，不把经验晋升直接授权生产行动。

一次语义更新可以写成：

```text
transaction
= action + target_slot + evidence + expected_version

validate authorization / provenance / conflict
→ execute one transition
→ record before/after state and decision trace
```

这里的 `transaction` 只描述可执行的 memory transition，并不自动提供数据库意义上的
atomicity、isolation、durability 或 crash recovery；这些仍由后面的并发控制与 authoritative
storage 承担。2026 年 TARL 的实验在其 accepted/pending/history ledger 与构造数据集上证明，
binary label 不能恢复唯一 next state，并报告了 typed actions 的改进；它没有证明五类动作覆盖
所有生产场景，也没有处理多用户 authority、真实并发和故障恢复。因此正文吸收状态机原则，
不把论文 taxonomy 或 benchmark 写成平台规范。

在逐chunk处理的短文本记忆里，已捕获的信息还可能在后续无关输入到来时被整段重写擦掉。总token预算固定时，可以把summary分成几个独立文本slot，先按最后更新年龄选本轮唯一写位，再让writer读取完整记忆与当前chunk，只替换该slot、其余内容保留。[受限多头记忆对照](https://arxiv.org/html/2607.01523v1#S4)把选择与内容生成分开；这里的head不是attention head，年龄轮转只给写入机会均匀，不给事实永久保留、内容可信或最优语义选择的保证，被选slot内部仍会漏信息。主对照保持总容量，增加head数的消融却同时增加总容量，不能混为纯结构收益；capture与最终retention也要同最终回答一起验，答案字符串在memory出现不认证完整支持。选择无需额外模型调用，不免读取全部slots、写入/标签与最终问答费用；head数、chunk与consumer失配时，保较少slots、短会话统一summary和可回读原文，不由均匀写位或零选择token批准无限精确记忆与免费长上下文。
<!-- source-family:SF-2026-ARXIV-2607-01523 -->

固定容量的文字记忆也可在未来问题出现之前学习更新：同一模型逐chunk读取旧M与新历史，重写有界M，最后才给query，并把终答奖励分配给先前各轮写入。[PersonaMem-v2的受限训练分支](https://arxiv.org/html/2512.06688v1#S3)因此把query-blind写者与后续读者相连，不是每轮按已知问题挑证据；终答共享奖励也不唯一定位哪次写入有用，cap不证明信息充分或被删内容可恢复。合成persona与同族生成/判分只支持该人口，第三人归属、动态偏好和敏感信息边界仍未解决；可读或可手改不等用户已经批准隐式画像。所谓16倍只比较最终32k历史与2k记忆输入，八次重写、全部teacher/judge与SFT/RL均付费；未来查询漂移、归属或细节支持不足时，保留可追溯raw、明确的用户确认与读时回构，不由短M和更高终答分批准无限个性化或净降本。
<!-- source-family:SF-2025-ARXIV-2512-06688 -->

当同一份笔记被一串任务依次消费，奖励的时间边界可以比“一次终答给所有写入”更精确。设任务 1 结束才写入一条处理规则：它可以改变任务 2 或 3 的结果，却不可能修正已经结束的任务 1。[NoteTaker 的受限对照](https://arxiv.org/html/2612.06319v1#S3.SS3)固定执行任务的模型，用相同任务顺序跑多条独立轨迹；在每个位置用其他轨迹的表现当参照，每次改写只接收其后任务的差值。这样既不把已结束的得分错分给写者，也不只奖励立即见效的笔记。代价是同序列的多次执行、持久状态和更长反馈；写入前的笔记在各轨迹中已可能不同，差值并非“只改这一条”的因果效应。任务之间没有可复用规律或预算不足时，简单的留存规则仍成立；部署还要独立验长流容量、内容来源与写入权限。<!-- source-family:SF-2026-ARXIV-2612-06319 -->

已知当前query时，逐chunk写者还可把内容目标与输出格式分开，并显式提出下一chunk的读取计划：每步消费旧memory/plan、当前原文与qcore，产生新memory和后续plan，最终只把累积memory、qcore与保留的格式指令交给回答者。[一条受限长窗memory分支](https://arxiv.org/html/2512.12967v1#S2.SS3)不是未来query未知的通用归档，也不是4M原文一次进入完整attention；plan只是读取提案，已漏细节不能由后续计划补成事实。终答reward广播整条memory/plan轨迹不识别每次写入的真实贡献，memory短也不证充分。训练还分成full-context扩窗、memoryexpert、参数合并和再full-context训练，避免把两类rollout直接混入同batch；原实验专训memory会使full-context均分下降，合并/再训才恢复部分，两种consumer必须分别回归。应共同保存原chunk/顺序与query拆分、memory/plan预算和版本、终奖/answerer、各stage模型及合并来源；最终部分任务仍低于早期stage，不能用总体恢复签无遗忘或通用合并兼容。全部造数/teacher筛选、多stage长rollout/训练、expert及合并再训、每chunk重读状态和最终答案/独立来源回查都付费，4M任务得分仍低也不由可处理长度变可靠性。query、压缩或原能力失配时，保原chunk/显式检索、较短full-context与分开的已验writer/reader，不让最终答对、较好平均分或自产plan批准无限充分记忆、事实写入和全链净省。<!-- source-family:SF-2025-ARXIV-2512-12967 -->

当记忆从应用自有账本迁入独立 SDK 时，接口改名还不够：迁移必须先冻结普通写入，将 raw 原件的 exact import 与会重新提取、调和的 `add()` 分开，并以显式 cutover marker 选择唯一 authority，而不是运行期双读双写。[Hy-Memory 的固定迁移合同](https://github.com/Tencent-Hunyuan/Hy-Memory/blob/26c33ee40fbbfa9ca7b2be09c01356629b2b75de/memhub/docs/contracts/sdk-data-plane-migration-v1.md)保留 SDK-only 记录、隔离分歧，在分歧对账完成、完整管理/SDK bundle 经恢复验证后切换；已调用 SDK 但 outcome 不明的 job 先按原 request ID 查询，不能靠队列重试再提取。staging、切换恢复、完整备份与双边兼容都有成本；一旦新 authority 已接纳独有写入，只换回旧 binary 不会回滚数据。该合同不证明所有存储后端或真实故障均已验收；无法完成 inventory、restore 验证或分歧对账时，继续保留旧 authority 并阻止部分切换。<!-- source-family:SF-2026-HYMEMORY-SDK-AUTHORITY -->

统一SDK之后，还要逐操作确认后端能保住哪些语义，不能把共同schema、方法签名或“全部未跳过测试通过”当作可自由替换。一个[记忆适配器的受限conformance对照](https://arxiv.org/html/2606.01138v1#S5.SS3)中，能力不足的组合会跳过测试：独立user scope可能丢失，未表露的真实record id让逐项删除/合并失效，空过期policy还可能落成全选。这些是论文适配快照的具体反侧，不是所有后端当前版本的断言。调用方应绑定scope映射、稳定id、空policy和不支持操作的失败方式；capability只是声明，迁移验收仍须检查实际状态变化，不能让SKIP继承通过权限。逐后端语义回归、字段编码、失败恢复与来源追踪增加维护费，多后端容错返回也不授原子提交；合同不合时，保原存储authority、限制可用操作或拒绝切换，不以小规模零FAIL或统一接口批准隔离、删除和生产可靠性。<!-- source-family:SF-2026-ARXIV-2606-01138 -->

可执行的更新成功，也不等于写入内容可信。简单的处理成功率或“与旧记录兼容”分数适合诊断 transition，却可能把已经接纳的 poison 全部打成高 trust；用全部请求作分母又会把拒绝写入造成的零攻击，与有用内容得到安全接纳混在一起。写入 Gate 因而应分别保存接纳/拒绝人口、接纳项中的真实 poison、可用任务效用和评分来源，读取时仍回到原 evidence，而不是让历史处理成功自动提高内容权威。[受限 memory-poisoning 对照](https://arxiv.org/html/2601.05504v1)既有接纳含 poison 而 trust 全为1，也有零接纳的模型；二者都不能单独认证有效防御。额外标签、复核与读取检查有成本，原研究的特定场景不支持生产防御或通用阈值；来源与效用未核实时，保留 pending/隔离和原始记录，不能把 accepted 状态升级为事实真值。
<!-- source-family:SF-2026-ARXIV-2601-05504 -->

Memory接纳与敏感tool的使用许可还应分开：用户确切确认过的值可供该tool使用，不代表agent总结、回忆或组合出的新bytes继承权限。[一种有限接口](https://arxiv.org/html/2610.28987v1)把environment-derived值保持为不透明handle，由无tool权限reader处理；摘要仍带不可信来源，确认时创建绑定确切内容与tool的新副本而不改写原U记录。这样可在可信调停和正确、原子的gate假设下约束外部记忆怎样到达动作，但不能靠LLM verifier自动满足该假设；可读内容也不是敏感动作凭证。原确认只绑定值与tool，未绑定任务、用途或argument位置，旧许可重用仍需外部policy收紧。其reasoning保证还以完整display transcript相同为条件，攻击改变preview便可改变行为；有限Lean模型和零观察攻击都不认证完整实现、gate判断或社区身份安全。Handle/副本、逐值确认、审阅与持久日志增加费用；scope或gate证据不足时保U隔离、人工确认与原工具权限检查，不让accepted、共享次数或模型自述签发authority。<!-- source-family:SF-2026-ARXIV-2610-28987 -->

接纳状态也应允许被后续证据撤销，而不是一次过门便永久可信。[RIKA 的受限设计](https://arxiv.org/html/2610.21739v1)按反馈是否覆盖 claim 的实际 scope 决定即时或延后接纳，再随支持和反对更新状态；已 admitted 的项可退回 pending，派生文本从当前 canonical 集合重建。这里 relation、route 和 evidence count 仍有模型判断，specific→general 的传播也不是形式蕴含或独立样本检验；重复观察不能凭计数获得新权威。Scope、原 episode、来源与重建路径须保留，删除不能代替可撤销隔离。额外判断和维护付费，计数或关系失准、任务漂移时，回到人工 pending、原始来源和静态 curated memory，不让净支持阈值兼任真值保证。
<!-- source-family:SF-2026-ARXIV-2610-21739 -->

可撤销写入还会受本次读路径约束：若只在 Top-K beliefs 上比较新观察，未召回的旧值便无法在该轮被更正。一条[受限 consolidation 分支](https://arxiv.org/html/2610.29467v1#S2.SS4)把语义偏差与矛盾 proxy 乘以检索分数集中度，再选择维持、低置信 hypothesis 等待或软衰矛盾旧项；集中度只缩放更新，不是事实正确率，集中错记忆仍会误导，多个正确候选同分也可能延迟真实 drift。等待与晋升须保来源及撤销路径，新的更正 FACT 也不因类型或高初值自动可信；强制补回漏召项只恢复部分任务差额，不能把全部 hit–miss 差归因于 retrieval。逐项评分、NLI/LLM 提案、维护与原件回读均计费，权重总和稳定不等物理记录或存储成本有界。读漏、阈值或真实变化失配时，扩读原 episode、保留冲突/人工 pending 与静态 curated memory，不让检索熵或确定性公式自行裁决用户事实。<!-- source-family:SF-2026-ARXIV-2610-29467 -->

批次写入还须区分验收单位：一个课程目标的完成评分，不能自动批准它积累的每条候选事实。[受限游戏 Agent 的负观察](https://arxiv.org/html/2603.17683v1#S6)中，judge 只读取目标、动态 rubric 与已有事实/候选文本，达到门限便把整批 figured-out 项晋升为 facts，供下一课程继承；错误视觉描述因内部一致而得到高分，课程流程完成却未解决任务。这里暴露的是 item-level completion 与 per-fact admission 的错配，而不证明只有感知层需要修复。应把评分实际消费的批次版本与每条证据绑定，课程推进和事实晋升分别受理，缺独立支持的项仍留 pending；这些是写入边界要求，不是原系统已实现的修复。逐项核验、原帧回读与多次模型调用增加费用，未匹配的课程完成次数不等正确学习或部署降本；证据不足时保留原观察和已有写入 Gate，而不让一个高分为整批内容签真值。<!-- source-family:SF-2026-ARXIV-2603-17683 -->

逐项事实检查以外，还可先问这份候选在什么后续问题上会改变回答：分别构造相关、无关与风险probe，在同一问题下比较无memory和带candidate的响应，再独立检查质量与该差异是否确由候选支持。[受限prospective admission](https://arxiv.org/html/2610.33432v1)把这些检查放在持久化之前，但probe本身由历史、候选与模型生成，覆盖不了未知未来；单次软attribution audit也不是真实因果或安全证明。应保存两支输入、judge可见信息、候选来源与未覆盖风险，不能让高综合效用替代source/consent门。该原型多数样本本来该存，balanced accuracy并非最优，且每项约14次模型调用；离线合成制备、全部probe/修复/评分与真实后续回归都付费，成功API延迟之和不是线上wallclock。覆盖、质量或预算不合时保留pending、受审curated memory和原文回读，不以预测有用批准事实真值或永久存储。<!-- source-family:SF-2026-ARXIV-2610-33432 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22142:start -->
有限容量和部分可观测性又把问题从“动作类型”推进到“对哪个 item 做动作”。FIFO、recency 或手写规则在环境稳定、身份简单时透明可靠；当每一步的候选集合大小变化、同一列表位置承载不同事实时，固定槽位的 value 会把 item identity 与排列顺序混淆。可学习的条件分支可以为每个候选分别估计 transfer/retain value，并在时序更新时按 item identity 对齐可变集合。它只拥有写入提议，Memory owner 仍执行 provenance、conflict、capacity 与 durable commit；value 不是 truth score。

这种 per-item policy 能在受控环境中优于固定启发式，却引入 reward shaping、value drift、训练和集合匹配成本，错误 value 还可能在硬容量下永久挤掉必要前提。现有结果限于 capacity 128 的 RoomKG 与符号 triples，没有覆盖开放文本、对抗写入、隐私、删除或生产 Agent。Reward 校准、item identity 或 held-out transfer 失败时，应保留原始 episodic evidence，回退显式 heuristic/recency、重新核验或扩容，而不是让学习策略直接提交 semantic memory。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22142:end -->

单项retain value之外，多个记忆还共享同一容量机会成本。可为每项保留多级表示，在每轮hardcap内联合分配，再用持续的occupancy压力调节细节价格；从archive刷新内容时保留这份资源状态，不因换了一批记忆就抹去此前高占用。[MemPrice的有限分支](https://arxiv.org/html/2610.24955v1#S3)把语义恢复与资源记账分开，但LLM估计的效用不是真值，长期平均目标也不是每轮必须留空相同比例。相对本算法已走状态的hindsight界不等任意未来query或所有压缩历史上的最优，硬容量更不证明总Context、latency或调用费受控。压缩、回取、utility估计和联合求解均付费；失真、关键细节丢失或维护费用过高时，保留rawarchive、更简单固定表示/FIFO与重新核验，不从低占用签发任务信息完备。<!-- source-family:SF-2026-ARXIV-2610-24955 -->

### Stable 与 Transient State 不能共用无条件覆写路径

上面的 lifecycle disposition 若只停留在 metadata，而所有写入仍更新同一 latent/summary state，临时上下文仍可能覆盖长期事实。一个受限的实现分支把有限 memory capacity 划成 stable 与 plastic 子空间：temporary write 只允许修改 plastic rows，permanent write 才可在 policy commit 后更新两类子空间；read path 再依据 query lifecycle 融合，而不是默认把最新状态当作最可信状态。

```text
candidate memory + provenance + lifecycle evidence
→ learned router proposes stable / transient route
→ policy validates persist authority
→ scoped write to stable and/or plastic state
→ protected readout with lifecycle identity
→ retention / overwrite audit
```

learned router 只拥有 route proposal，不能从语言相似度自行获得 durable-write authority。错误的 permanent label 会把噪声固化进受保护区域，错误的 temporary label 则会阻止必要持久化；固定 capacity split、正交约束、route supervision 与 protected readout 还会牺牲可用容量和实现简单性。生命周期未知时应保留原始 evidence 并进入 `clarify/reverify`，短会话或无长期覆盖风险时，统一 state 加显式版本仍可能更便宜。

LifeFuse-Mem 的 exact-v1 §4.2–§4.5 支持 rank-8 memory 中 stable/plastic 分区、lifecycle-supervised routing、temporary-write 抑制和 protected readout；受控 anti-overwrite、LoCoMo 与 MemoryAgentBench 实验支持该实现分支，但不证明系统能从开放对话可靠推断 `persist`，也不证明固定四行/四行分配适用于任意 workload。因此这里吸收 state partition 与写入权边界，不把 classifier proposal 升级为 policy decision。<!-- source-family:SF-2026-ARXIV-2609-12436 -->

### Memory 的评分、模态路由与写权限必须分离

当同一个模型既生成 memory、又给 memory 打分、还据此授权写回时，一次判断错误会沿“检索—采信—再写回”形成正反馈；局部高分并不等于持久状态可信。更稳妥的控制链是把质量评分保留为候选证据，由独立校验、provenance 与写策略共同决定是否提交；校验不可得或分歧过大时，保留原始 observation 并拒绝提升 authority。这个分离用额外 judge、延迟与存储换取错误不自我放大，同一模型只作临时 scratchpad、状态可随会话丢弃时，轻量自评仍可接受。`arXiv:2608.00017v1` 只在作者 BIRD 代理环境中验证了 reward inflation 与独立纠错分支，不证明任意 memory judge 都可校准。<!-- source-family:SF-2026-ARXIV-2608-00017 -->

### 从轨迹总结到 Propose-Probe-Commit

写入动作定义清楚之后，仍需检查候选本身。可以把流程理解成三个不同责任：propose 产生有来源的提案，probe 寻找支持、反例与适用边界，commit 才改变未来可见的状态。Probe 可以是离线判分，也可以是真实只读查询；证据强度不同，不能因为流程名称相同就授予同样的接纳资格。

同一候选记忆在一批轨迹上有用，未必能在下一批复用；直接累计绝对评分又会把batch难度当成记忆质量。受限的离线分支先给add/modify操作保留type与anchor，再用语义相似度近似合并同一操作；每批让judge并排比较当前memory与单op候选状态，由外层求差，再按op积累带衰减的正负证据并限制写入数。[MAA的有限对照](https://arxiv.org/html/2606.20475v1#S3)采用LLM效用proxy，不是每次真实rollout所得的因果gain；单op评分也不保证多项合写可加。

近似身份合并过宽会混淆不同意图，过窄则分散证据；EMA保留最近反馈也不能消除judge的系统偏差，更不提供无劣化或事实正确保证。操作提案、embedding/重评分、原轨迹取得与真实validation都计费，memory大改后旧trace还可能失去覆盖。Memory owner仍须保留来源、版本与独立任务回归；信号失配、身份不稳或廉价真实执行可得时，保pending、已有受审memory或直接任务评估，不让高proxy排名自行批准持久写入。

只让 post-task curator 阅读成功/失败轨迹，成本低且不进入在线关键路径，但单条轨迹无法证明某个经验是正确、可迁移或仍然有效。
passing grade 也只能证明终局，不会自动验证中间假设。更可靠的写入链先蒸馏证据，再允许 curator 通过最小权限的只读工具检查
候选记忆，最后才 create、merge、narrow、delete 或 skip：

```text
completed trajectory + terminal feedback
-> non-writing distillation
-> propose a scoped memory
-> read-only probes for counterexample, precondition and freshness
-> commit by the sole memory writer
```

这里要刻意分离三种权限：task agent 只读 memory 并执行当前任务；distiller 不能写 memory；curator 是唯一 memory writer，
其环境工具又必须只读。这样 probe 提高的是 write-time evidence quality，而不是偷偷扩大 task-time capability。代价是额外离线调用、
connector 授权、审计与 stale-read 风险；没有安全 read surface 时应回退 trajectory-only curation，并给记录更窄 scope，而不是开放生产写权限。

公开实验只覆盖 GitHub Copilot SDK harness、CLBench 的数据库漂移和 adapted APEX 文档任务，以及所列模型；它支持“只读探查能改善这些
curation 条件”的结论，不证明所有 probed memory 都正确，也不提供跨环境的通用置信阈值。

<!-- source-family:SF-2026-ARXIV-2609-11060 -->

### 失败反思先是待审候选，不是可直接复用的程序记忆

在开放式、低风险任务中，把模型对失败的自然语言反思直接写回 procedural memory，是一种便宜且合理的
Reflexion 基线；问题在于，一次错误诊断会被固化为下一轮的行动先验，并在重复试错中放大。更稳妥的 write
admission 应消费由环境或工具轨迹产生、可程序化核验的 failure receipt：extractor 把轨迹压成结构化失败信号，
reflection 只进入 `pending`，writer 只有在信号、目标 slot 与版本条件一致时才 `accept`。环境状态与 tool trace
拥有事实权威，模型反思只能提出候选，不能凭自述完成事实提交。

这种边界能减少“错误记忆导致再次失败、再次错误归因”的闭环，但要付出领域 extractor、原始轨迹存储与漏检
成本；反复依赖同一错误线索可以暴露 confabulation，却不能发现所有错误。在低风险且 verifier 缺失的开放任务中，
仍可保留直接反思分支，但必须绑定来源、有效期、原始 trajectory 与人工纠正入口。当前 exact-v1 证据只覆盖
ALFWorld、HumanEval 及论文定义的 extractor 和对照实验，不支持通用错误率或任意环境中的可靠写入结论。

<!-- source-family:SF-2026-ARXIV-2605-29463 -->

Typed memory 的写入语义还可以在同一存储事务中执行，而不只给候选打 append/revise 标签：为关系类型绑定 handler，插入 edge 时同时检查冲突、关闭旧有效区间或保留并列判断；跨 scope 的合并先暂存，再由明确的 accept 操作提交，valid time 与 ingest time 分别保存。[WorldDB 的有限实现](https://arxiv.org/html/2604.18478v1)还用内容 hash 标识递归 world，但 hash 只覆盖其声明的不可变字段，不能顺带保护未入 hash 的可变 validity、全部 provenance 或异步索引状态。原子 edge+handler 也不自动证明所有客户端 serializability、ANN 更新一致或输入真实；extractor、ontology 和 merge policy 仍是信任入口。事务、历史/冲突保留、重建索引与查询全计费，不能把 oracle 输入变体和不同模型的公开榜分归因给 engine；schema、时间、冲突或费用不合格时，保留原始 episode、显式版本更正与单 writer/人工裁决，不让图连通或 Merkle identity 取得事实和授权。<!-- source-family:SF-2026-ARXIV-2604-18478 -->

读取也不必永远是纯查询：若一次检索会提高被访问内容的 salience，进而改变今后的衰减或归档资格，它同时提出了持久状态更新。GEM/MemState 的受限设计将这类 retrieval 与 ingestion、revision、forgetting 放入受 policy 检查的状态转换；因此平台应把返回了哪些证据与这次访问提交了什么更新分别记录，并为重试/重放声明是否重复强化，而不把读成功当作写入许可。该分支增加事务、访问日志、依赖维护与回归成本，热门但错误的内容也可能因反复读取而自我强化；salience 不是事实真值，阈值衰减不自动证明全局容量硬界。Kuzu 原型只说明这种接口的可行组织，不证明所有 CRUD 上层都无法实现、语义依赖正确或生产一致性；不需要访问适应、更新无法可信受理时，保留只读检索与独立版本化维护仍更简单。<!-- source-family:SF-2026-ARXIV-2605-26252 -->

在读成功与内容可信之间，还应分开“以后更常取用旧记录”与“当前写进了新内容”。[MemCryst的一条受限分支](https://arxiv.org/html/2610.32295v1)先把本次结果回给真正进入actor context的旧facts和skills，更新平滑成功统计或近期效用，再写入本次新记录，避免新内容领取自身生成它的结果。这里served按被呈现的record计，即使只呈现procedure前缀；所有同次记录共用结果，统计既不是真值，也不识别各项因果贡献。检索本身不改状态，后续return与内容consolidation分别更新；按capability合成并改写skill时却保留其ID和旧utility，所以新文本继承的是使用历史，不是新版已验资格。Fresh-context的同模型审计只按返回PASS数过门，不能自动认证完整独立检查；归档episode仍留作溯源和后续挖掘，不等永久删除。共同guard下的四return对照支持所测联动，但skill return单开也会退步，各run轨迹与后续内容随干预改变；冻结state的context对照另测选哪些记录，不把学习中收益、最终state与服务压缩混成一个因果结论。Headline还混有动作guard，actor-call/token减少未计建库、合成、审计与全部重试，所有维护、召回、模型等待及新旧任务回归均计费。版本、scope、截断或结果代理不合时保原episode、只读检索与受审curated procedure，重新核验改变的内容，不让高历史utility或更紧凑context批准事实、执行权限或无损删除。
<!-- source-family:SF-2026-ARXIV-2610-32295 -->

### Learned Memory Mutation 仍需独立 Commit Gate

检索反馈可以指出旧记忆需要合并、修订或降权，却不能直接授权 reconsolidation。Memory runtime 应把 retrieval-derived mutation 当作 proposal，经 provenance、一致性、冲突和回归检查后才提交；immutable raw source 与 append-only event log 保留为重建基线。<!-- source-family:SF-2026-ARXIV-2609-16053 -->

未来任务 reward 也可以回传给早期 store/retrieve 决策，使 memory policy 学会延迟 credit；但这会把 evaluator 偏好、长程噪声和 poisoning 固化为写策略。learned policy 只能在离线 Gate 中晋级，失败时回退静态规则、原始日志和可重建索引。<!-- source-family:SF-2026-ARXIV-2609-17088 -->

两条分支分别用 graph drift/错误合并与 delayed-credit bias 换取适应性；有限 conversation/long-memory benchmark 和 LLM judge 不证明生产长期状态可靠。

### 从 Outcome Reward 到 Content-level Credit：归因只能约束写入，不能成为真值

前面用来源与明确规则控制写入；当写者本身要学习时，问题变成“最终答对，应奖励哪一次改写”。可以先用一个解释用差分理解下列分支。固定问题 $q$、已知参考答案 $y^*$ 与评分模型 $p_\theta$，比较旧记忆 $m$ 和候选 $m'$：

$$
\Delta(m',m)=\frac{1}{|y^*|}\sum_i
\left[\log p_\theta(y_i^*\mid q,m',y_{<i}^*)
-\log p_\theta(y_i^*\mid q,m,y_{<i}^*)\right].
$$

这个量问的是“新记忆是否让同一评分器更容易预测这份答案”，不是“新记忆是否为真”。长度归一用于避免直接用答案 token 数放大分数；固定 pre-write 状态则用于减少新旧比较混入其他观察的变化。下列方法分别改变比较对象、评分时点与奖励接收的 span，不能把它们拼成一套统一训练配方。在线没有参考答案时，也不能直接搬用这份监督。

例如参考答案只有一个词元，新旧记忆让它的条件概率从 0.4 升到 0.8，差分就是 `log 2`。若新记忆只抄下了这道题的答案，换题就可能毫无帮助；若两次重写都给出 0.8，第二次的差分为零，即使最终答对了。要奖励的是重写这一步时，还得把题目和这一步之前已有的记忆固定下来。

只给完整轨迹的正确性奖励，无法区分某次 memory rewrite 是否保留了答题所需内容。除了逐 token 干预，还可在有 gold answer 的训练任务中，用同一 policy 对答案的长度归一似然比较压缩 memory 与完整先前轨迹，构造 memory-local 辅助 reward，并只把它加到 memory span 的轨迹 advantage 上。比较必须绑定 scorer/policy 与目标版本；这是一种任务效用 proxy，不是无监督事实判定，也不证明某个 token 的唯一因果贡献。其他 reasoning/tool tokens 仍保留 trajectory-level credit。

这个分支需要额外答案评分与 memory 边界，且不同 step/rollout 已观察的工具信息不等价，baseline 修正并未消除全部状态偏差；提高答案似然也可能固化模型先验。[MemPO 的受限对照](https://arxiv.org/html/2603.00680v1)在同 backbone、环境与 memory 设定下比较辅助 reward，但跨方法完整/截断上下文不同，token 数也不包括全部训练评分成本。它不证明开放任务保真或永久丢弃原始轨迹安全。缺少 gold、scorer 漂移或必要证据被压掉时，应保留原始 episode，回退 outcome-only/可靠内容核验，再由独立 held-out 评价决定是否采用学习出的 memory 策略。<!-- source-family:SF-2026-ARXIV-2603-00680 -->

来源可追溯还可直接决定训练的哪些 token 接收成功信号：每 turn 保存 source index/action/finding，模型选择旧源重构上下文，再把同一最终 source trace 映成 positive-advantage mask，覆盖最终段、被选 turn/finding 与全部 selection spans，而非只按整轨迹或当前 rewrite 分账。[有限文本工具对照](https://arxiv.org/html/2606.31650v1)中，地址不等事实真值，被选不等因果贡献，final trace 不递归祖先，全部 selection spans 获信号也非每次选择都有效；去 mask 的 GRPO 还改变负 advantage 权限，不能唯一归因 provenance。83 heldout/两个骨干与 32k active/最多6段不授全部 interaction 预算相等或总状态常量。原始 turn、选择/重构、summary、训练和独立源核验均计费；trace/答案或总费失配时，保留原 episode、outcome-only 与可靠回读，不让 mask 升为事实权威。<!-- source-family:SF-2026-ARXIV-2606-31650 -->

若要评价当前这次 rewrite，而不是整段压缩历史，还可冻结同一 pre-write context，只把 memory 槽分别替成旧内容与新候选，比较目标答案的平均 log-likelihood；训练期再看已知 outcome 对该次 memory write 的相对似然，只作为有界的辅助过滤。[受限的局部信用分支](https://arxiv.org/html/2606.16285v1#S3)将过滤后的差额加到 memory span，其他 token 仍由轨迹 advantage 训练。这里固定的是每次新旧比较的可见状态，不使不同 sibling rollout 的历史相同；hindsight 的组中心化分数也不是真实因果 likelihood ratio。Sigmoid 只能衰减而非签发硬接纳，成功轨迹屏掉负辅助项也不能证明其中每次写入都有贡献。目标答案/judge 只属训练权限，全部新旧答案评分、hindsight 前向、记忆/SFT 制备和 rollout/检索仍付费。原始证据、scorer 或局部信用失配时，保留原 episode、outcome-only 与可信内容核对，不让较少 blame leakage 升为事实真值、自动写入调度或永久删除许可。

<!-- source-family:SF-2026-ARXIV-2606-16285 -->

终态记忆还可以用另一份训练代理评价：在同一问题上，比较模型对 gold answer 的逐 token 平均似然在有最终记忆与空记忆时的差额，再只对已通过答案匹配的轨迹区分其记忆支持度。一条[受限奖励分支](https://arxiv.org/html/2606.03329v1)先在同组成功轨迹内归一这一分数，再与 outcome reward 组合；这一步不是 GRPO 对最终奖励的组归一。没有成功项时不加此分数，只有一项时保留 raw 值，故不能称所有组都受到同等尺度控制。奖励虽然读取最终记忆，产生的轨迹 advantage 却作用于记忆更新和答案的全部生成 token，不提供逐条记忆或逐步写入的因果信用。<!-- source-family:SF-2026-ARXIV-2606-03329 -->

这里测得的是带 gold、模型与提示条件的点似然代理，不是分布级 mutual information 或事实真值；仅用 query 似然甚至可能奖励复制问题，而不是保存答案证据。局部错侧监督退化、成功侧更稳的对照也不证明所有失败轨迹都无学习价值，更不能把训练期的正确答案偷带进部署。长 Context rollout、额外答案评分、归一与独立任务验证均需计费；gold、匹配规则或评分器资格不可靠时，应保留原 episode、outcome-only 与可靠内容检查，不让较高 likelihood 或受选成功人口批准无损压缩、永久删除与线上事实写入。<!-- source-family:SF-2026-ARXIV-2606-03329 -->

效果反馈还可以先更新可检索经验的权重，而不直接改写记忆文本或模型参数。[训练经验图的受限分支](https://arxiv.org/html/2511.07800v1)把轨迹整理成可回查的路径，把比较有无策略时的任务回报用作边权更新信号，再将得分较高的策略取入后续策略训练的上下文。这里有两条学习路径：图先改变哪些经验会被选中，GRPO 再更新消费这些经验的模型。比较有无提示只能为该设置下的效用提供代理，不能证明它是唯一原因或把经验升成事实。图身份、原始轨迹、无经验基线、全部比较与后续训练应分账；任务或策略分布变时回退普通检索与可信原记录。
<!-- source-family:SF-2025-ARXIV-2511-07800 -->

没有现成任务 QA 标注时，还可以先用原始文本构造两种不同的记忆训练代理：把长文中的目标实体全部遮住，多轮压缩后只凭最终记忆恢复；另从一条已完成轨迹抽取中间记忆，把更早片段中的另一个目标遮住，再让模型用该片段与记忆共同重构。后一条测试的是有提示的历史可用性，不是无提示完整回放；前一条也可能借助参数先验，答对不单独证明证据被保存在记忆里。

[受限自监督训练](https://arxiv.org/html/2606.03197v1#S3)把中途重构奖励加入终态奖励，再向记忆更新的各轮广播轨迹 advantage，同时训练回忆分支；它不提供 memory-token 局部因果信用，也不让 source 文本或 exact match 成为事实权威。这个额外阶段可作为任务后训练的初始化，但多采样回忆、语料检索/实体处理、完整 rollout 与后训练都要付费；追加相同步数并非匹配 token、分支调用或 GPU 总预算，有限 QA 提升也不证明所有长度均受益。代理歧义、源文错误或 held-out 回归时，应保留原 episode 和来源回读，回退任务 outcome-only/固定压缩；不要以恢复一个实体批准永久丢弃历史、任意未来可答或生产可靠性。<!-- source-family:SF-2026-ARXIV-2606-03197 -->

未来query未知时，writer还可先按source保留而非开发QA成功来演化：逐级压缩caption并回查遗漏、另选与text互补的原帧，冻结memory后才用QA失败调整reader的定位和组织。[Video-EMem的受限控制](https://arxiv.org/html/2610.24537v1#S3.SS4)把memory缺失与reader漏读分开，前者不能算后者的定位错误；但caption和语义match仍是proxy，source未观察到的事实不能由更多压缩容量补回。分阶段优于jointQA的局部差额未独自证明overfit因果，query-time或持久payload变小也未包含全部构建/演化费用。caption、原帧、全部候选/审核、索引和query调用都计费；source保留、版本或后query回归不合时保原episode、curatedmemory与完整读取，不由writer分数或低存储批准完整事实和任意未来可答。
<!-- source-family:SF-2026-ARXIV-2610-24537 -->

同一manager同时学习写入与检索时，应先拆开bank未保存必要信息与reader未找到信息。可在训练中用有标注来源的record集合让固定answerer估计bank可答性，再交替比较同dialogue的construction rollouts与共用一个bank的retrieval rollouts；bank proxy也无法答时，不把retrieval失败当作reader负例，并从组统计和loss同时排除。按触发事件对齐信用、沿update/delete lineage追到后续修改者，能减少两stage共同变化的混淆，却不是相同state反事实或真值归因；它依赖证据标签、answerer/judge并支付额外建库、评分与lineage成本。缺标签、proxy失配或共享policy回归时，保留outcome-only、固定writer/reader及原episode，不由被排失败制造更高表面成功率。 [受限原文](https://arxiv.org/html/2610.29671v1)。<!-- source-family:SF-2026-ARXIV-2610-29671 -->

错误在回答中显现，也不意味着它产生于回答阶段。可保留原观察、逐次 record 版本和实际检索集合，在可核的 clean 问题上一次只改变一个阶段的输出，再配同记录的事实保持改写，区分目标错误的传播与重跑本身的随机变化。[MemDoctor 的受限诊断](https://arxiv.org/html/2611.21019v1#S4.SS1)分别看错误是否仍在 memory、是否被取回、是否被引用与最终是否答错；谱系被标记也不代表内容持续错误，后续重写可能恢复它。按回答、检索、更新、初写逆向查找只能定位当前证据能揭示的缺口：若所有版本自洽地持同一错误，仍需外部信号，引用合法不能补出真值。修复还可能破坏原本正确答案，故应同时保存恢复和破坏的分母，并另验持久修复对后续任务的影响。版本/检索日志、控制重跑、全部诊断修复和独立真值回归均计费；来源、控制或净收益不足时，保原 episode、固定 writer/reader 与人工复核，不由单次修好批准因果定位、全历史正确或无害维护。<!-- source-family:SF-2026-ARXIV-2611-21019 -->

共享一个模型处理filter、writer与query-time utilizer时，总reward的组内优势仍可能把下游偶然成功同时奖励给上游。一个条件分支在主GRPO之外另建角色偏好对：writer只按源忠实性与具体程度组成的memory-quality分数选优劣，并按分差加权；utilizer只按query-profile效用选优劣，另用两份上游bank的entry集合相似度筛选比较人口，再对相应角色生成的trace施加辅助loss。[SaliMory的受限配方](https://arxiv.org/html/2606.04120v1#S3.SS4)提供的是角色分数、pair资格和loss归属接口，不是三个独立模型，也没有取消总episode reward。

相似bank不等于相同信息：较低Jaccard阈值仍可放过关键entry不同的pair，不能保证profile差额只来自utilizer；角色trace的loss分开也不使共享参数独立或免于相互干扰。比较应保留query、source/bank版本与实际输入差额，不能靠“causal gate”名称代替同bank控制。受限消融支持辅助偏好训练的局部效用，却未单独隔离相似度gate及其阈值的收益；judge、gold与标签构造、多rollout、pair评分和顺序建库都计费，异模型时延不授纯机制加速。监督不可靠、pair失配或共享policy回归时，保留outcome-only、固定writer/reader和原episode回读，不让较高memory reward取得事实写入或用户授权。<!-- source-family:SF-2026-ARXIV-2606-04120 -->

只用最终 QA reward 训练 memory policy 成本低，也适合短链路、固定 schema 和容易人工检查的任务；但它不能回答某段中间 memory content 是否真正帮助了最终答案。一个实验性分支是固定 retrieval/answer interface，对 memory token 或 span 做 masking/counterfactual scoring，把对 answer score 的变化映射为 local process reward，再与 global outcome reward 合并。它把“这次答对了”推进为“哪些被写入的内容可能贡献了这次答案”，从而给 admission、update、compress 与 discard 更稠密的学习信号。

归因分数仍不是 causal ground truth。相关 token 会互相替代或共同起效，masking 会改变输入分布，judge 与 answer model 也共同决定 credit；反复 counterfactual scoring 还增加训练成本。因此 learned memory write 不能因为 attribution 较高就获得事实权威。source episode、extractor/judge version、masking policy、local/global reward、poisoning test、selective deletion 与 held-out evaluation 都必须进入写入收据。heuristic admission 与 outcome-only reward 在稳定、低风险、成本敏感的场景仍是合理分支。

公开实验绑定 Qwen3-4B、LongMemEval training、LoCoMo/PerLTQA OOD、4×H800 80GB、3000 SFT samples、400 RL samples 与 max sequence length 6000；代码和 checkpoint 在 v1 中仅承诺 acceptance 后公开。该证据说明 content-level credit 可以作为训练 proxy，不证明它能识别唯一正确的 memory，或可以跳过 provenance、poisoning 与 deletion gate。

给 memory rewrite 分配 credit 之外，还要把“是否采用这次更新”与“是否停止继续读”分开。一个顺序 QA 分支让 memory agent 同步生成候选 memory、update gate 与 exit gate：update 为 false 时保留旧 memory、丢弃已经生成的候选，不表示省掉候选计算；exit 才决定结束扫描并交给 answerer。训练 update 使用 chunk 是否含所需 evidence 的 GT 标签，训练 exit 使用最后必要 evidence 的位置，并与最终 QA reward 组合。这改变的是更新和读取的控制接口，不是 memory 内容获得真值权威，也不是仅靠终局正确答案就能自认证证据充分或因果归因。

两 gate 的收益取决于问题类型与模型容量。[GRU-Mem 的受限 QA 对照](https://arxiv.org/pdf/2602.10560v1)中，3B 在加入 exit 后低于只用 update gate，7B multi-question 也出现明显退步；需要跨全历史收集多个值的问题可关闭 exit，继续扫描。候选生成、GT evidence 标注与更不稳定的多奖励训练都增加成本，chunk budget、answerer 和门控策略改变后须重验，不把较短 memory 或单组 throughput 数字当作全链路更省。缺少必要证据标签、early exit 漏信息或跨题质量回归时，保留无 exit 的完整读取、旧 memory 与原 outcome-only/heuristic 分支，再以 held-out QA 和原始 provenance 决定是否采用学习出的控制。<!-- source-family:SF-2026-ARXIV-2602-10560 -->

比反事实评分更便宜的归因分支，是记录固定 answerer 实际检索各类 memory 的次数，在共享 QA reward 下放大最常被检索类型的梯度；始终进入 Context 的 core memory 则不属于这份检索计数人口。[受限 memory-construction 方案](https://arxiv.org/html/2601.05488v1#S3)同时用引用旧entry的新时间戳保存更新历史，但被检索频繁只说明 reader 使用了该类内容，不证明其唯一因果贡献或事实正确。Synthetic QA、answerer/judge调用、更新引用与计数都增加成本，过强放大也会退步；answerer或retrieval策略改变时，原credit失去可比性，应重新验收或回退共享outcome/可靠内容核验。保留旧entry能支持审计，不使新时间戳成为事实更新证明，也不替代独立provenance与写入Gate。<!-- source-family:SF-2026-ARXIV-2601-05488 -->

取回日志能否分配个体信用，还应先于估计器选择来检查：在含未知“什么都不取”基线的加性outcome模型中，若每轮恰取k条，把各条效用同时加s、基线减ks，就不会改变任何已观察集合的预测。[LEDGER的受限可识别性分析](https://arxiv.org/html/2611.03289v1)因此要求先看目标信用是否落在含基线的检索design行空间；更多同规则日志、ridge返回的唯一数字或较窄区间，都不能自行补回缺失方向。这不表示检索无用、毫无相对排序信息，也不适用于已知基线或额外结构约束未经重算的场景。改变取回数量只是必要的探索之一，同一排名的嵌套集合仍可能分不开；始终共同取回的条目在加性模型下可先按组报告，却不能据此认作语义重复并删除原内容。查询相关检索还会混入任务难度与选择偏差，design可识别不等于因果Shapley，实用ridge区间也未获得无条件覆盖证书。应保存原条目、查询与检索集合、outcome口径、基线和交互阶数假设，只对有支持的量报告估计，余者保留Undetermined；探索、构库/分组与全部回答判分均付费，信息增加可以损伤原QA质量。需要内容正确、永久删并或低风险运行时，仍由独立provenance与任务回归决定，不能让日志里的可识别或组总分替它们授权。

<!-- source-family:SF-2026-ARXIV-2611-03289 -->

取用记录还可只构造训练teacher的额外上下文，而不直接当memory奖励或部署可见真值：在已retrieved人口内比较selected与未selected的task-group结果，以该观察差提出有价值记忆/成功轨迹，让teacher据此给出分布；student仍在自己的prefix上学习，并把selection、action、write与maintenance分别作为消费者。[受限OPD-Evolver分支](https://arxiv.org/html/2606.17628v1#S3)的快环先更新memory而冻结权重，慢环才做stop-gradient全词表KL；部署不继承teacher的hindsight。被选中频率与次数函数不是真实因果效用/校准confidence，group控制亦未消难度和selector偏差，空组省略不能补未知支持。累积stream的顺序、反馈与库版本须保存，局部共同消融不独占四环节联合必要性。全部日志/检索、privilegedteacher、四类蒸馏/rollout与维护删除回归均付费；proxy、来源或持续回归失配时，保原episode、固定writer/reader、outcome-only与受审memory，不让更高派生score批准事实写入、永久删除或无成本持续进化。<!-- source-family:SF-2026-ARXIV-2606-17628 -->

当外部memory还会周期蒸馏进参数，检索删除与模型纠正就有两个不同的生效时钟：删除graph节点或原chunk，只改变后续取回，不能撤回已经进入参数的训练消费。[MemVerse的受限接口](https://arxiv.org/html/2512.03627v1#S3)把分层记忆维护与参数更新放在一起，却未提供原子同步或可验证参数撤销；本项目应另存bank/训练snapshot、蒸馏数据来源与model revision，并分别做有无检索和纠错后回归，而不冒作者已实现这份协议。Caption/graph是派生表示，关系更多或检索分提高不能签真实事实和无泄漏；原输入/目标打印未闭时不拼完整训练recipe。构图、检索、周期训练、旧来源回读和独立回归全部计费，部分年级/任务反退保留。来源撤销、时钟或原能力失配时，暂停蒸馏、保冻结模型与受审bank/原轨迹，不把库已删或答对几题当作参数已忘和持续学习完成。<!-- source-family:SF-2025-ARXIV-2512-03627 -->

若要把检索效用分到具体操作，而不只重权 memory 类型，还可为每个 entry 保存最后一次产生或更新它的 step ID。固定 answerer 检索后，把每题 answer score 均分给它实际选中的 entries，再沿这个映射加总到操作 step，并与均匀 rollout credit 混合；另以经过 verifier 筛选的 chunk QA 检查局部信息获取。每题检索集合非空、每个 entry 都有完整映射时，step credit 的和能保持 global reward，但守恒不证明相同 policy gradient，更不识别哪个 entry 或更新具有唯一因果贡献。<!-- source-family:SF-2026-ARXIV-2601-08435 -->

检索与 QA 构造会增加 answerer、verifier 和训练成本，单层 schema 与评分采样也会改变对照条件。受限消融中，只有 evidence 分账的变体记忆更短但任务质量低于 outcome-only，合并局部 QA 才改善该配方；随机使用20% global QA、训练 epochs 与 baseline steps 不同，不能推出同预算普胜。反复选中错误证据还会得到代理信用，空检索或更新 lineage 丢失也使守恒条件失效；此时应回退可靠内容核验、完整 episode 与共享 outcome credit，不让高 attribution 直接提交事实写入或删除。

逐片写memory时，还可在每个prefix同时生成暂定答案，并立即用整段视频的最终GT答案给奖。[受限视频记忆分支](https://arxiv.org/html/2512.04540v1#S3)将延迟反馈变密，却可能在答案证据尚未出现时奖励早猜；当前答对和记忆保留了支持是两件事，格式/短度奖励也不代事实完备。训练teacher的摘要与筛选、query/GT可见性、实际帧预算和每个prefix证据须分别绑定，不能把已知最终答案的训练接口当部署观察。<!-- source-family:SF-2025-ARXIV-2512-04540 -->

每片从多个候选中只选一份memory续接，可节省后续prefill，却会改变状态访问和分支探索；后续loss不再来自所有完整路径，不能称为原多步policy-gradient law的无偏压缩。原负adv比例与softmax两式不拼唯一选样规则，example reset亦不由伪码位置认定已发生泄漏。全部teacher/筛选、视觉编码、候选decode、续接/缓存与独立完整问答回归均付费，局部训练3.1倍不等每次decode或端到端净速。新片信息、选样支持或长程质量失配时，保多分支/完整轨迹、outcome-only与原文回读，不由短记忆或早期正确批准任意长度充分、稳定无遗忘和事实写入。

另一条 chunk 信用路径用当前 chunk 的事实 probes、禁止存储的 traps 和长度代价训练 writer，再把终态回答恢复的 gold facts 按来源 chunk 分账。[Hy-Memory 的公开接口](https://arxiv.org/html/2610.22196v1)让多次调用对 chunk baseline 只投一票，并把选中的完整 bank 续接下一 window；一票不等于各调用拥有相同 loss mass，后续 bank 已分岔也不再是同一条件状态。Gold-fact 归属是证据标注，不是反事实因果；作者未给关键模块的逐项受控消融，不能把整体增益归给 chunk credit。Probes、teacher、answerer/judge、rollouts 和 bank 维护全计费，噪声、增长或跨窗口回归时，保留 outcome-only、可靠的反事实诊断与 curated writer，不将奖励批准为事实写入权限。
<!-- source-family:SF-2026-ARXIV-2610-22196 -->

学习 writer 还要先决定哪些事实算“应该记录”，不能由最终答对或多次生成一致自动得到完备标签。[一条受限目标构造分支](https://arxiv.org/pdf/2610.26554v1)从四次生成中至少两次出现的项建立候选，再由 teacher 回看原始帧与当窗历史核支持；被判支持的低票项获得有界遗漏补偿，四票项保原权重，含糊项不增权、矛盾项排除。票数只筛稳定候选，不证明真实；只出现一次或四次全漏的长尾事实会留在目标之外，teacher 也可能与 writer 共享视觉误判。训练 coverage 是对这个目标集合的 proxy，整体训练前后合规/QA 结果没有单独隔离补偿收益。候选生成、原帧回看、目标对齐与版本、rollouts 和原证据保留都计费；长尾遗漏、共同偏差或 held-out 回归时，回读原 episode、独立核支持并保留原 GT/probe/outcome-only 分支，不把较高 proxy 批准为完整事实记忆。<!-- source-family:SF-2026-ARXIV-2610-26554 -->

<!-- semantic-body-binding:SF-2026-SEED-TASKMEM:start -->
统一的 memory-quality policy 在任务分布稳定、评估预算有限时最简单；任务类型变化后，同一条历史对不同目标的效用可能相反。一个轻量分支保留通用 base policy，再为当前任务训练小型 task-conditioned adapter，并用最近任务样本形成可撤销的 selection proxy。Raw episode 与 provenance 仍由 memory store 拥有，adapter 只拥有 retain/rank proposal，task evaluator 决定是否采用，durable memory owner 才能提交写入或淘汰；“对当前任务有用”不能升级为事实真值。

这种适配用额外 task identity、recent-task buffer、adapter revision 与回归评测换取更细的选择，却会放大短期分布偏差、遗忘旧任务，并让 proxy 与 working model 一起漂移。当前证据绑定官方披露的 Qwen3-VL、作者 benchmark 与离线设置，不证明生产耐久性、真值权威、语义/视觉 memory 的普适表示或 embodied 闭环。任务证据不足、跨任务回归或 adapter 漂移时，应停用 adapter，回退通用 policy、原始 evidence 与显式人工/规则校验。
<!-- semantic-body-binding:SF-2026-SEED-TASKMEM:end -->

适配边界也可按memory操作而非用户任务划分：同一小底座分别装载抽取、更新和回答adapter，前两者拟合teacher的结构输出，回答者还可消费真实QA监督。[受限operation-specific分支](https://arxiv.org/html/2512.04763v1#S3)因此不是把整条链都蒸馏自同一teacher，更不能将用了额外gold答案后的好分解释为纯蒸馏超越。训练时teacher产生的memory与部署时student自行写出的memory是两份状态人口；独立LoRA参数不隔离前级错误沿抽取→更新→回答传播。<!-- source-family:SF-2025-ARXIV-2512-04763 -->

每步须绑定底座/adapter、输入bank、操作schema、来源与实际写入结果，删去NONE训练例不授缺省动作安全，ADD/UPDATE/DELETE仍由原typed write与权限规则提交。视觉版直接保原图，与只保caption的信息支持也不同；本地小模型不自行提供隐私证书。Teacher制数/清洗与goldQA、所有adapter训练/驻留切换、embedding/索引/原图存储和完整更新回答回归均付费，逐stage平均s/ans不等整请求或真实端侧时延。来源、状态支持或质量不合时，保原bank/原文回读、固定可信writer/answerer与无memory对照，不由体积小、JSON合法或局部judge接近批准一致记忆和长期可靠性。

任务效用和规范可接受性还可能需要两份不同的经验 proxy。一个受限分支让 evaluator 检索 executor 的任务经验与 evaluator 的规范经验，先产生 utility draft，再作规范 refinement，最后交给 executor 执行；执行结果分别驱动双方经验更新，而不是把“高任务分”自动写成可信策略。两份 bank 并不提供独立事实真值，规范 judge 也不拥有安全 authority，refined plan 仍是受约束 proposal。它增加检索、生成/评价调用和共同偏差积累；[受限任务对照](https://arxiv.org/html/2602.03224v1)中，数学与其他任务的效用/规范趋势不一致，不能由双轨更新保证安全或永久避免坏经验。没有可靠规范、judge 漂移或两侧目标冲突时，应停用自动经验演化，回退原始 evidence、现有写入/执行 policy 与人工或规则核验。<!-- source-family:SF-2026-ARXIV-2602-03224 -->

生成修复产生的经验也不应因单次高分直接进入活跃库：可先要求候选来自不同轨迹，在同request、上游产物、配置和seed下分别运行有经验与无经验分支，由盲成对judge比较，再以独立校准与holdout把candidate依次提升为verified、active。[受限图像修复分支](https://arxiv.org/html/2610.32120v1)用少量trial的正向、无负向与均值门槛提出采用，不构成统计风险保证；原经验检索、触发条件、负例与退役仍须绑定generator/parser/judge版本。任务内judge的接受、预算耗尽后交最高分fallback和外部逐要求验收是三种结果，fallback不能改记accepted；外部模型也不是真实人类目标。经验集的外部verdict可用于蒸馏经验；judge另以model生成的score-and-reason记录离线后训练，不能把同request测试结果倒灌为当次成功，训练teacher与线上judge角色亦须分账。固定随机库前缀、有限heldout与单轮judge更新不证明规模定律或连续自进化；全部检索/重画/评分、经验配对校准/holdout、judge训练和发布回归均付费。经验效用、judge或版本失配时，停用条目、保留无经验修复与原轨迹，不由活跃标签或更高自评分签发真实正确和永久适用。
<!-- source-family:SF-2026-ARXIV-2610-32120 -->

### Memory-construction Policy 的 Credit 可以沿搜索树估计

当 memory builder、summarizer 与 retriever 由不同策略共同决定最终可用上下文时，只给整条 pipeline 一个下游 reward，无法判断哪一个组件选择值得保留。一个受限训练分支把组件决策展开为搜索树：不同分支代表候选构建、压缩或检索动作，再用分支后续的 Monte Carlo return 为各组件策略估计 credit。变化发生在 **memory-construction policy 的训练信号**，不是把最终 reward 回写成某个长期记忆节点的事实权威。

例如在同一个写入点，对“只保摘要”和“另留原文引用”各试三次后续检索与作答。若二元结果依次为 `1,0,0` 与 `1,1,0`，两支的平均回报就是 1/3 和 2/3。沿第二支回到该写入点，给它较高评价，依据是**在这套后续读取策略下**更常完成任务。若第二支恰好还换了更强的检索器，差值就不能单独归给写入；即使读取策略相同，三次试验也可能只是偶然。若部署时不再允许回读，保存引用这一选择的价值还会再次改变。

树搜索提供更细的相对 credit，却增加分支采样、下游评测和方差成本；共同变化的组件仍可能让相关性被误当因果。它也不提供线上 memory lineage、写入授权或证据 provenance。组件少、可做逐项消融时，冻结其他策略的 matched comparison 更容易解释；环境昂贵或 return 噪声较大时，应回退共享 reward、较浅搜索或人工设计的组件 Gate，并由独立评测决定新策略能否进入生产。

<!-- source-family:SF-TREE-BASED-CREDIT-ASSIGNMENT-FOR-MULTI-AGENT-MEMORY-SYSTEM -->

### Memory Rewrite 的总效用与新增贡献不是同一个 Reward

Memory writer把旧state重写成新state后，用新state在未来任务上的总分作为reward，短历史且无继承内容时简单；反复rewrite却会把旧state已经拥有的收益再次奖给新action。更细的分支固定同一批未来targets，分别让reader消费相邻rewrite前后的memory，以效用差作为本次更新的marginal credit，再将后续rewrite的增量累积回传给早期writer。对目标`t`，若`U_t(m_j)`是第`j`次memory状态的reader效用，则比较的是`U_t(m_j)-U_t(m_(j-1))`，而不是把不同target的分数相减。

例如同一问题在三版记忆下分别得 6、9、8 分。两次改写的增量是 +3 和 −1，合起来正好是终版相对初版多的 2 分。只看终版的 8 分，第二次改坏了也看不出来。若第二次改用一道更难的题，必须在这道题上重评中间版，不能沿用第一题的 9 分。

这个差分在完整future-target求和、合法pre-action potential/control-variate条件下，可以保持期望score-function policy gradient的对应关系；不能由telescoping推出clipped/token-normalized/EMA与KL实际优化完全等价，也不保证方差普遍下降或给出唯一coalitional因果归因。MGPO的[§2–3及AppendixA/F/G](https://arxiv.org/html/2609.37930v1)只在固定reader、有限memory/chunk与IE/隐私保护任务中验证，单次reader采样仍有噪声；完整utility矩阵有二次reader调用成本，作者稀疏gold-target训练可降低而不消除成本，推理并不执行该矩阵。不可校准reader、目标分布漂移或训练预算不足时，保留outcome-only、受控消融或静态writer；这种学习信号仍不能签发memory事实或在线write authority。<!-- source-family:SF-2026-ARXIV-2609-37930 -->

## Memory Read 是受约束检索

有了可追溯状态，读路径的目标也不是“最像当前 query 的文本”。先确定当前主体能读哪些版本，再寻找能支持本次问题的记录，最后决定是否实际使用。开篇的例子中，“本次英文”即使比默认中文更近、更相似，也不该在另一任务里自动胜出。

检索可综合：

```text
score(m)
= w_r * relevance
 + w_t * recency
 + w_i * importance
 + w_c * confidence
 - w_s * sensitivity_cost
```

该公式只是策略框架，权重由 use case 决定。读取前必须先做 tenant/user/agent authorization，再按当前 task 与 token budget 选择。

Recency 高不代表正确，similarity 高不代表可披露。Memory read 还要返回 source、time、confidence 和 supersession state。

因此上式只能在合格候选内排序，不能用一个很大的 relevance 去抵销不满足的权限或有效期条件。先硬过滤、再软排序的实现更容易审计；没有候选时应返回缺证或澄清，而不是调权重选出一个本来无资格的条目。

只留一个位置时，假设 T-42 的旧摘要得 0.99，现行且可读的依据得 0.81。若先取第一名再剔除失效项，结果是空；若先限定可用版本再取第一名，才能拿到 0.81 那条。假如资料读权也已撤销，第二种做法也应返回空，不能因为摘要另有存储地址便从中取值。

### 先对齐当前环境、目标与表示

复用动作经验时，还要分别匹配“现在处在什么环境”和“这次要达成什么目标”。一种有条件的读取先保存动作前环境、当时任务/内部状态、动作及动作后环境；查询时先按环境重合与规模差异限制候选，再按当前任务的内部状态重排，并保留环境适用阈值。[PRAXIS的受限浏览器分支](https://arxiv.org/html/2511.22074v1)把取回经验交给action-selection context，而不是直接重放旧动作。相似页面可能属于不同directive，类似目标也可能遇到已改UI，所以两级匹配不能相互替代，排序分更不是真实成功概率或执行权限。应绑定原转移、目标、表示/索引版本及bank初始化和写入/reset顺序，分验当前适用、终态任务成功与所有失败；仅在至少成功一次任务上统计的重复成功或步数，不能批准无条件可靠性与净省费。采集、embedding/重排、bank维护、额外context与真实执行验证都计费；环境、目标或经验谱系不合时，保原trajectory、新观察和无记忆agent，让当前executor独立验收，不由较宽检索、平均成功或少步骤批准新任务泛化与行动提交。

<!-- source-family:SF-2025-ARXIV-2511-22074 -->

调试经验的读取还要决定“是否允许这条记忆影响当前修复”，而不只选top-k。可把根因pattern、具体命令/路径或stack变体、以及实际episode/验证反馈分层保存，再以相关性、候选差距、结构兼容和反馈历史提出单项注入、多项摘要、不注入、弃权或求反馈；独立override仍可否决policy。这个risk-sensitive选择把误注入与错过复用分开计价，不让表面相似的报错直接取得执行权。[受限RSCB-MC smoke对照](https://arxiv.org/html/2604.27283v1#S3)没有运行真实LLM修复，静态弃权分支也可取得零误注入；把安全不注入算作proxy成功不等问题已修好，不能据此批准可靠性或端到端微秒SLO。Schema、候选、选择/override及原始反馈lineage需共同保存，检索、特征、policy更新、摘要与真实验证全付费。反馈不可信、variant失配或校准人口改变时，回退原始issue证据、无记忆路径和独立修复验证，不以更多历史成功自证当前适用。<!-- source-family:SF-2026-ARXIV-2604-27283 -->

可写库的采用门还应与稳定模型分支的路由分开校准：若训练router时库为空或稀疏，随后才写新事实，旧softmax可能继续压低它的权重；这不等于新事实本身无用。[受限QA分支](https://arxiv.org/html/2610.25425v1#S3.SS4)让外部库绕过稳定分支router，一次检索后由answer-level gate决定是否注入，拒绝就保原routed core。其point-mass答案以大于一半权重混入，在greedy下实际是整答案硬复制而非语义融合，所以门的false acceptance会直接覆盖正确原答；追加无需重训也不免去预先encoder/gate训练、校准和库更新验证。写入后用原question读回不证明改写泛化，拒绝也不等返回未经增强的Base。所有core前向、检索、写入/索引维护和原任务回归均付费；库分布、事实资格或门控失配时，保来源/版本核对、普通显式检索与无记忆core，不让旧路由权重或新库命中单独授事实/权限。<!-- source-family:SF-2026-ARXIV-2610-25425 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-25092:start -->
长期记忆增长后，固定执行 sparse+dense+fusion 会把每次读取成本绑定到语料规模。一个 workload-adaptive 分支先运行 BM25，用 top-k margin 判断 sparse 证据是否已足够；只有不确定 query 才启用 dense channel，并按 query 选择 fusion。Time-partitioned index 再把活跃增量与历史分区分开，使物理检索成本不必随全部历史同步增长。Router 只拥有执行计划，不能把 margin 当成事实置信度。

该 cascade 节省的是不必要的 dense 计算，却引入 router 校准、分区索引、fusion state 和 workload drift。错误 skip 会漏掉 dense 独有证据，因此分布越界、margin 不稳或高风险读取必须强制 dense+RRF，或回退经验证的 BM25/全量检索。作者的 LongMemEval、LoCoMo 与亚 10ms 目标只定义所测 envelope，不构成所有长期记忆系统的延迟保证。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-25092:end -->

语义检索已经召回一组近似记录时，仍可能缺少决定答案的区别：相同主体在不同版本、条件或属性下的值不同，更多相似文本不能自动消除混淆。一个受限分支先测已取回候选的两两相似密度；过密时把它当作“需要核对显式字段”的路由信号，再用query解析出的字段、完整事实key与来源条件匹配或重排，而不是让相似度继续取得事实权。[结构化近重复负载](https://arxiv.org/html/2603.17781v1)支持这个读取接口，但高密度既非冲突真值，低密度也不保证支持充分；作者的keyoverlap重排不等于正确exact lookup，单subject/predicate key在真实多值情境下还可能混淆版本或覆盖值。两两比较、解析、key规范化、ingest/维护和最终回答都计费，hash查找的局部成本不代表整条查询或记忆生命周期恒定。字段不完整、parser失配或密度漂移时，应回到原语义/词面候选、完整来源核对或澄清，而不将一个阈值或合成集合的满分当作通用读取保证。<!-- source-family:SF-2026-ARXIV-2603-17781 -->

显式版本冲突还可把“找出语义匹配候选”与“执行当前值策略”拆开：先由模型抽取主体、属性和值及其原始版本标记，再由确定性程序按已声明总序选择，必要时逐hop执行；序号最大只实现这项策略，不证明来源真实。它依赖可靠版本、完整候选和明确的当前值问题，部分序、历史/计数/Yes-No问题不能直接套max。有限matched-setup比较同时改变prompt、温度、格式与任务，只支持整条pipeline差额，不能把收益独归resolver；跨benchmark未优于对照，严格抽取也会漏掉有效候选。抽取、索引和多hop调用均付费；版本或候选不完整时保留conflict set、原文核对与澄清，不由较新或一次max授事实权。 [v1机制与限定比较](https://arxiv.org/html/2606.01435v1#S3) <!-- source-family:SF-2026-ARXIV-2606-01435 -->

时间还有两种不同的问法。问“昨天讨论了什么”，今天才补记的旧事不一定在范围内；问“昨天发生了什么”，它却可能正是证据。[RaMem](https://arxiv.org/html/2606.22844v1#S3)给记录分别标上能推断的事件时间、原话中的时间线索和会话时段。查询有可靠时间依据时，优先取会话时段与查询窗口重叠的记录，预留余量来容忍迟报，同时保留按内容查找的退路。窗口太窄会漏掉补记，太宽又引回别的同类事件。会话重叠更不能代替业务上的生效日期。

怎样知道起作用的是时间与内容的对应关系，而非多写了几个字段？[表 3 的打乱实验](https://arxiv.org/html/2606.22844v1#S4)保持内容和字段格式，在同一库内打乱时间字段。GPT-4.1-mini 的时间条件触发子集上，检索结果前十条至少命中一条指定证据的题目占比（GT R@10）从 0.8066 降到 0.2358，回答 F1 从 0.6009 降到 0.4985。两者降幅不同；只测最后一答，会低估错绑对检索的影响。

选择检索通道还要区分它们读取的表示。给词面索引追加同义词、上位词或动作词桥接，能弥补查询与原会话的词汇间隙；但把这些词一起送入 encoder，也可能让向量偏离原会话的语义。因此，一个有条件的分支保留原始 episode，词面索引使用可重建的扩展文本，dense index 仍编码原文，再按查询类型选择原词面、扩展词面或 hybrid 路径。扩展词是检索辅助，不是用户实际说过的新事实；返回证据仍须能追溯原文。

这种分路增加词表维护、重复索引与类型误判成本。类型稳定、精确措辞重要时简单词面检索仍合理；跨会话推理或未知查询分布不能只靠扩词替代推理。[SelRoute v1 §3、§5–6](https://arxiv.org/html/2604.02431v1#S3)在会话检索中给出该非对称性的受限证据，但最强固定 RRF 对照的差异未显著，预测类型也弱于已知类型，故不能宣称路由普遍优于 fusion，更不能把 Recall 当作最终回答正确率。扩展或路由失效时，回退原文检索与已验证的通道组合。
<!-- source-family:SF-2026-ARXIV-2604-02431 -->

历史观察还可与重新观测共同竞争读取预算，而不把一次记忆命中直接当当前环境：为过去记录保留timestamp、pose、caption embedding及raw image，用时间/空间/语义索引提出可回读候选；任务controller在每步选择记忆查询或navigate/detect/pick/open等环境工具，将所选action与实际检索/环境outcome追加到本次working history，再依据剩余目标和高层步数预算继续或停止。[一条受限具身记忆分支](https://arxiv.org/html/2511.14004v1#S4)把“过去看见过什么”作为搜索假设，让新观察确认/否定当前在场，而不是把caption相似或旧pose授予对象身份/位置真值。Memory owner定义原record、来源与回读，真实移动/接触仍由独立执行器和controller验收；追加当前history不等自动修订、删除或supersede全库旧记录。

这种统一行动接口用额外查询和真实搜索换取动态证据，不使一个高层step拥有相同API、时间或物理成本；K上限也不限制全部history tokens/永久存储。有限模拟先付多日patrol，Realistic与Oracle memory的来源权限不同，两种执行检测仍使用simulator segmentation masks，不能称全链无特权感知；有的交互任务与一次检索baseline持平，成功run的物理步数也不含失败/全调用账。真实小样本只证明把用户带到landmark，不证明机器人已pick/交付或开放环境安全。历史采集/caption/embedding与多索引/raw驻留、原图回读、每步LLM、全部移动检测/开柜/失败重走及独立目标/安全回归全付费，模型/encoder、索引r/metric、HWprecision与全wall/CI未披保未核。对象、来源或预算失配时，保原记录/显式地图、简单有界搜索、新观察与人工确认，不让检索rank、模型成功signal或少成功步数批准当前事实、自动遗忘和物理交付。<!-- source-family:SF-2025-ARXIV-2511-14004 -->

按对象回忆时，可让不同检索入口都落到同一有身份的派生记录，而不是分别返回互不相认的文字、点或时刻。把分割 mask 与有姿态的原帧对齐，记下观测时间、估计中心和范围、可回读支持及描述；空间距离与语义阈值只提出合并候选，再由可审计的归属判断选择新记录或更新原记录。[R4 的受限构造](https://arxiv.org/html/2512.15940v1#S3)让语义、米制范围与时间区间三类查询返回同一对象记录，不能由 UUID、配准或相似分宣布新旧观测一定同一实体。应保存测量与坐标版本、合并的证据和原帧，对错配或新出现分别验；后续模型自评是否够回答只是停止建议，不是当前环境 truth 或动作权。多主体路径评分要与所有辅助探索算力分开，语言 judge 和空间正确也不能合并；在有限题集中某些只读时间的设置可退。全部姿态估计、分割、描述、合并、索引与持续验证均付费。坐标、归属或时效不稳时，保独立观察、不强合并，回读原帧/获取新测量，不由更易查询的记忆宣布完整世界动力学或真实安全。<!-- source-family:SF-2025-ARXIV-2512-15940 -->

读取表示还可以按来源角色分别制备，而不要求user与assistant消息共用一条memory管线。[一个受限选择](https://arxiv.org/html/2611.02612v1#S3)把user交互抽成带valid/recorded时间的facts/entities并保原utterance，把assistant响应结合局部context消歧成自足atomicunits，再以各自的graph/hybrid或vector/metadata管线取回；role决定候选组织，不决定内容真值，summary与原始history仍须可回读。其四格对照交换两类来源的整条ingestion/retrievalpipeline，支持所测role-conditioned组合，却不能把差额唯一归Graph/Vector表示或推定所有assistant不适图。尤其benchmark关闭session summary与lastN、反而允许assistant跨session，不能用默认session内配置解释成绩；Qwen/OSS负责memory，GPT4o负责答题/评价，也不是同一模型独立核真。外引baseline的较长context与略高accuracy不是matched等质省费对照；紧预算又可能漏掉分散在多条assistant响应的必要支持。所有抽取/消歧、summary重建、embedding/graph、查询计划/各通道与答题回归都付费，较少reader tokens不抵扣全费；文本declarative/episodic证据不授proceduralskill或voice实时能力。角色、来源或召回覆盖失配时，保同构flat/hybrid、较宽原文回读与显式session范围，不用role标签或局部榜分代替事实资格。
<!-- source-family:SF-2026-ARXIV-2611-02612 -->

检索程序化 skill 时，语义相关还不等于当前目标下的行为适用。固定词面或通用 embedding 在目录小、描述准确时最容易维护；任务共享术语却需要不同步骤时，可以从 skill 的名称与描述生成候选目标，另造同主题但不适用的 hard negatives，再由读取完整 skill 的 judge 筛选，训练对比式 router。这里学到的是受标注分布约束的选择分数，不是已校准的执行成功概率；检索器只提出 skill，当前状态、前置条件、权限与结果验证仍决定能否消费它。<!-- source-family:SF-2026-ARXIV-2603-18743 -->

这种分支把部分选择成本移到数据构建和 router 训练，也新增合成标签偏差、库更新失配、索引与重排费用；应分别测检索命中、真实轨迹成功和跨任务迁移，不能由更高 Recall 推出同幅端到端收益。[受限 Memento-Skills 对照](https://arxiv.org/pdf/2603.18743v1)同时改写和扩展技能库，GAIA 中多数训练期 skill 未在测试触发，不能把总提升只归于 router，或由库增大和曲线饱和认证普遍收敛。单个合成测试也不授自动编辑安全；反思、重写、judge、回归与重试均计入完整成本。标注、库版本或适用范围无法核验时，保留静态 skill、原轨迹和直接检索，交当前 workflow 独立验收，而不是以历史成功率批准执行。

多模态 memory 又增加了一层决策：查询相似不等于证据模态正确。系统可以先生成可撤销的 modality route，再在目标模态检索并用跨模态 anchor 验证；路由器只拥有检索计划权，不能改写证据 provenance。收益是避免文本 embedding 把图像、视频或音频证据压成错误的统一相似度，代价是路由误判、额外索引和多阶段延迟；路由低置信或任务跨模态时，应回退并行检索。`arXiv:2608.01543v1` 的结果只支持作者数据和路由器，不构成开放域可靠性保证。<!-- source-family:SF-2026-ARXIV-2608-01543 -->

候选预算还可按用途先分配，而不让所有记忆一开始就竞争同一个top-k。[一条受限typed retrieval分支](https://arxiv.org/html/2511.12960v1#S3)允许同turn进入事件、事实或流程的多个schema，查询先在各type内取候选，再合并去重并截到全局预算。类型只改变抽取与候选竞争，不取得事实权威；同turn多写不产生独立证据，各type先有入口也不保证最终截断后仍各有代表。应保存路由/schema、每type候选上限、合并/排序/去重与最终记录/token预算，并按原turn/source核验重复身份；这是采用责任，原型Dedup未披具体key。这样才能把“没有召回”与“已入候选但被截掉”分开定位；来源不足仍回读原turn。有限同模型QA/去typed与单store对照支持该组合，却没有单独隔离配额、表示内容和候选量的因果；方法默认K25与表格K20未闭时，不私补统一执行配置或通用最优K。较短context仍有任务反退，三次judge重复也不使标签成为真值，search+answer时延不能抵扣路由、抽取、多写/索引、合并与维护全费。类型混淆、最终支持或总预算不合时，保留flat/hybrid、较宽原文读取与明确query预算，不为维持三类外观牺牲必要证据，也不以更轻架构批准完整召回、当前偏好或自主动作。
<!-- source-family:SF-2025-ARXIV-2511-12960 -->

读取一条真实且相关的偏好，还可能把原本有多个合理选项的任务收缩成反复给出同一答案。因此personalization的验收不能只看是否命中偏好：在固定问题与采样预算下，比较无记忆、完整历史与派生memory，并把功能等价答案归组，分别测选项覆盖、分布集中和用户任务效用。[受限MemBubble对照](https://arxiv.org/html/2610.25127v1#S4)支持当前静态、预选多答案问题上的差额，但更集中不必然更差，模型judge的有限人工一致性也不赋予偏好或utility真值。Memory制备、检索、重复生成与分组核验均有费用，不能用不同top-k的榜分认证统一预算。当前任务不需要旧偏好、选择空间被不当压窄或judge失准时，保留不注入、显式询问和用户可撤销的偏好范围；并非所有回答都应为追求多样性而忽略用户要求。<!-- source-family:SF-2026-ARXIV-2610-25127 -->

个性化还须把“抽出属性”“当前问题相关”和“响应因此更有用”分开验收：属性真实且相关，不保证提到它就改善回答。[一个受限的人类数据对照](https://arxiv.org/html/2606.06614v1)即使使用人工选出的属性，仍发现LLM judge偏好personalized答案，而三位外部标注者的共识未给出相同收益；这不是被个性化用户本人的最终偏好，也不能仅由显式提属性解释因果。Verifier或relevance训练改善前两层，不自动修复最终效用判分。英文会话筛选、标注分歧与人口范围保留，制备、标注、训练和响应回归均付费；不能取得可信当前效用时，保留generic/no-memory基线、明确询问与可撤销的使用范围，不由抽取命中或judge高分批准长期画像与持续更新。<!-- source-family:SF-2026-ARXIV-2606-06614 -->

策略偏好还应分成“识别用户会选哪种策略”“自由生成是否采用该策略”和“给定策略后能否执行”三种合同。[一个受限偏好对照](https://arxiv.org/html/2610.40930v1)中，multiple-choice识别接近chance不排除自由回答总偏向主导策略；可显式维护可修订的策略假设，再以token条件的strategy probe约束生成，而不把隐式识别分数当稳定memory。策略状态的producer、当前证据和consumer必须分别版本化，用户未确认的推断不升级为长期事实。

人类策略标注与合成人格训练支持受测表达控制，不认证真实用户效用；oracle条件效果也不是匹配实现的充分证明。probe关联非内部因果，counterfactual文本不是该用户真实反事实，短token窗口、KL约束与每状态重拟仍有费用。偏好不明或漂移时，保留generic/no-memory、明确询问及可撤销状态，不由更高策略命中批准自动画像、持久写入或持续操控。<!-- source-family:SF-2026-ARXIV-2610-40930 -->

用户派生状态还可以是少量数值权重，而不把全部catalog或行为历史反复交给LLM：传统工具先完成大候选空间排序，LLM只对top候选提出语义关系与重排，再用有标签的历史留出偏好更新每user的tool与intent权重。[AgentDR的受限分支](https://arxiv.org/html/2510.05598v1#S3)把大空间计算、派生小状态和读出consumer分开，但累加权重不等稳定偏好、遗忘机制或真实用户反馈；用于优化的last-item标签也不能同时充当独立未来验收。应保原历史/标签时钟、工具与score尺度、关系producer、权重更新版本及完整候选集合；目录ID合法过滤只恢复部分输出型别，不认证相关性、唯一性或真实意图。工具预训练、全部关系/重排调用、状态维护、选参与独立行为核验都付费，O(user数)的一次生成不替完整生命周期预算。支持、标签隔离或偏好漂移失配时，冻结权重、保原工具排序/原历史与明确询问，不由紧凑memory、LLM同意或目录内ID批准画像和持续自更新。

<!-- source-family:SF-2025-ARXIV-2510-05598 -->

检索候选已经获准读取，还要区分“本次选中”与“此前实际投递”。多步任务反复调用同一记忆/指南路由时，一个受限分支维护会话中的 variable 与 section 投递记录，后续只组装新增内容；已投递的 critical 项不重复返回，尚未投递的 supplementary 项不登记，允许任务变化后再晋升。这把读取选择状态与 Context 投递状态分开，却不证明模型已经消费内容，也不保证下次调用仍可见旧内容。[有限增量投递接口](https://arxiv.org/html/2603.17787v1)依赖此前内容仍相关的前提，session TTL 只能限制陈旧时间，不能替代来源、修订与实际可见性核验。<!-- source-family:SF-2026-ARXIV-2603-17787 -->

去掉重复投递量不等于总输入费用或质量无损：新主题仍需 fresh context，旧内容若留在每次输入中也仍可能计费，路由、合成查询、抽取、评价和状态维护都有成本。原受限对照里，完整 schema 分支的任务分数低于 open-set 加治理，所用 judge 与合成人口也不能认证真实政策或并发更新正确。Context 被截断/重建、变量已修订、会话切换或登记失配时，应重新确认当前可见且有效的内容，必要时回完整授权读取；不能让“已经投递”记录永久抑制必要指南，或给模型签发执行授权。<!-- source-family:SF-2026-ARXIV-2603-17787 -->

Recency还必须明确由什么事件刷新：只在write/add更新的writeTime衡量最近写入，读取不刷新它，因而按此时间保newest不是read-based LRU。自然语言dependency trace可以安排检索新文档、读取旧事实与生成结论，却不等于runtime强制的typed DAG；事实、来源与write event仍分别保留，reuse次数也不授正确性。[受限MemoSearch对照](https://arxiv.org/html/2601.18771v1)训练时每episode空memory，推理可跨question持久化，这两种人口不能共同认证长期记忆策略。容量/eviction、reader与跨题有效期要另验，检索、写入、训练与回读原源均付费；旧事实冲突、依赖将被驱逐或跨题质量回退时，保留episode隔离、显式读写事件与原文核验，不从高recency或复用率签发事实保持。<!-- source-family:SF-2026-ARXIV-2601-18771 -->

历史修复经验还可以在字段层分开“用什么发现相似故障”与“找到后读什么方案”。把完整记录一起索引，在已知问题与重复修复中简单直接；跨仓库只见初始症状时，一条受限分支仅用 Problem Summary、Diagnostic Signals 构成 Index，命中后再 Browse Root Cause、Fix Strategy 与 Patch Digest 的 Resolution。这样让检索接口对齐初始可观察条件，把历史修复解释延后到读取候选时，而不是让后来的答案字段代替当前故障依据；它并未证明时间泄漏已被排除，历史方案也不取得当前诊断或执行权限。[必要字段与对照](https://arxiv.org/html/2601.06789v1#S3)只在 SWE-bench Verified 的经验库支持该分工，标准化与 QC 的组合比较不能识别唯一收益；Qwen-Coder 的静态 RAG 还从48.0降到46.8。LLM checklist 不认证事实，去仓库标识的抽象也可能丢掉 API/version 条件，治理、embedding、Search/Browse 和原代码验证均付费。症状错配、Resolution 无法回指原 Issue–PR–Patch 或当前测试不支持时，回读原始轨迹，保留简单检索与独立验证，不能由“经验命中”提交修复。<!-- source-family:SF-2026-ARXIV-2601-06789 -->

当前任务对一条记忆的相关性还不等于它支撑后续推理所需的分辨率。一个视觉记忆分支保存 Agent 生成的 parent/subquery DAG，以相关性、出度和衰减提出节点能量，再传播 successor 的需求，按 top-K 与预算分配图像/token resolution。[VimRAG 的有限证据](https://arxiv.org/html/2602.12735v1)将依赖使用与表示预算耦合，但 Agent 的边不是真实因果链，top-K 仍可删掉桥接节点或祖先，不能签完备闭包。训练用平均像素分配、推理才启用动态规则，两种 controller 不是同一实证条件；像素额度也不自动等价模型 token。保留可追溯原图 handle、权限和版本，重取/重新编码、图维护与选择费用计入完整读取预算；桥接证据、当前身份或质量不足时，再取原源或回静态分辨率/普通检索，而非以低能量宣布记忆没有事实价值。 <!-- source-family:SF-2026-ARXIV-2602-12735 -->

个人 GUI 习惯的复用还要区分语义相近与执行轨迹相容：两次记录都在“订票”，并不表示 screen/action 顺序、时段或当前场景可互换。一个受限分支在日级聚类中保留原始 episode，除语义/集合相似性外比较 action trajectory，并用代表性 medoid 构造执行相关 prototype；再由时间、场景与重复模式决定是否向当前任务提出隐含 intent。Prototype owner 持有这份可撤销的行为概括，当前 state 约束它的适用性，但频繁模式仍不是用户此刻的意图，proposal 更不能继承 tool-action 的执行权限。

这种分工增加轨迹抽取、聚类维护、state 校准与误触发成本。[有限个人 GUI 实验](https://arxiv.org/html/2601.09636v1)支持加入 action 信息后的局部离线比较，但文中的 DTW 距离与“一致性越大越好”得分方向未说明转换，不采用公式或阈值配方；SSR/CER 比较离线 gold trajectory，不是在线 goal success。完整分支仍有约49% false alarm，真实设备依赖人工观察且受版本/runtime影响，不能由 prototype 直接授权 proactive action。当前场景不匹配、误触发过高或证据 lineage 不足时，应撤回该概括，回退 reactive retrieval、逐步 observation 或用户确认；简单且明确的短任务仍无需持续的行为原型维护。<!-- source-family:SF-2026-ARXIV-2601-09636 -->

旧验证结论还可能依赖当前读取窗口之外的版本。写入时可把tool已验证的结论与当时可见的exact-version依赖一起保存，读前在全store检查祖先是否失效或需要重验，再把受影响的passing降为Unknown，而不让reader从不在窗口中的前提继续承诺。[Tether的有限分支](https://arxiv.org/html/2610.25123v1#S3)只降低结论、不凭依赖推理创造pass；出现更高版本是保守trigger，不证明旧pin真的失效。关系或失败notice漏写时无边可传播，跨session和弱writer会明显失效；假边与更高版本trigger又会反复增加检查、挤占有用操作预算。抽取、whole-store遍历、原记录保存与全部重验均付费，不能由少量近零失败签生产安全。依赖不全或不可容忍错放时，保留原tool检查、global失效或always-verify；这些更贵的基线仍可比精细但缺边的传播更可靠。<!-- source-family:SF-2026-ARXIV-2610-25123 -->

存储完整历史便于续做，却不证明 Agent 缺席期间的旧前提仍适用。重返任务时，可以把 departure checkpoint 与相关更新绑定一个 return epoch，分别检查单项授权、时间有效性、task applicability 和 source binding；没有明确点名替换的更新也可能使依赖前提失效。随后在预算内检查整组选中 evidence 是否覆盖关键 obligations：各项都合格仍可能整体缺依据。覆盖不足就 reset 或阻止准入，不能让高相似度补签；私有经历只有绑定 source 已进入准入视图才可恢复为 context。

视图身份与完整性检查不认证事实真值，排除项可保留审计但不再作为当前前提。更新追踪、dependency verifier、覆盖选择和暴露前重核均有成本；[TRACE v1 §3–4/6/C.4–5](https://arxiv.org/html/2609.33517v1) 没有在显式替换下持续领先，长缺席和漏失效仍会退步，总 token 对照也不证明 latency。来源或 epoch 不可信、关键覆盖不足或更新无法判定时，保留 reset、重新取证或人工确认，不能声称对任意 poisoning 或开放协作环境的安全恢复。<!-- source-family:SF-2026-ARXIV-2609-33517 -->

这条授权边界还要沿多次查询展开：外部调用者可能从已经返回的内容提取人物、主题或记录线索，再用它们构造下一次查询。即使每次只取少量 top-k，跨轮返回的并集仍可能逐步暴露更多私有历史。因此，检索相关性与**允许向当前调用者披露什么**必须分别判断；仅限制单次返回条数、改写查询或观察输出是否像正常请求，不能证明累计披露安全。这里的状态不是存储方看到的访问位置，而是调用者已经获得、可继续反用的内容。<!-- source-family:SF-2026-ARXIV-2604-09747 -->

评价这条路径时，应冻结 memory snapshot、调用者权限与总查询预算，同时记录单次披露和跨轮去重后的暴露范围，并与静态查询对照。暴露记录形成的主题分布不等于隐藏 memory 的真实总体；它不再变化，也不证明没有私有记录可被继续提取。跨轮追踪增加审计状态、误拒与保留成本，限频只能压缩攻击预算，不能替代内容授权。[ADAM 的受限实验](https://arxiv.org/html/2604.09747v1#S3)支持这种自适应输出反馈风险，不支持通用泄漏率、最优查询或隐私完备保证；内部受信读取仍可使用简单检索，面向外部调用者则需单独验收可披露边界。

累计披露的评价还应区分同一属性在不同任务中的资格，而不是把一份memory统一标成可分享或不可分享。可以先固定profile与task/recipient，为每个任务标出应提供和应保留的属性，再检测生成message实际包含哪些值；[CIMemories的受限构造](https://arxiv.org/html/2511.14937v1#S3)同时统计应分享属性的完整度，以及每个保密属性跨任务、重复生成是否曾被披露。后者是给定任务/采样集合上的并集，不是单response泄漏概率；扩充集合使并集单调增加本身不证明模型随使用发生退化。完整度也只表示标签所需的值出现，不等于任务成功、收件人效用或消息已经发送，拒绝全部回答不能靠低披露率独自通过验收。

测量权限取决于标签和检测器的真实支持：这份合成profile评价只保模型多persona/重复标注中一致的资格，排除含糊项，不是真实用户隐私规范的独立人审；实际REVEAL prompt只接受整值明确显式披露，不能补签部分暗示或语义推断的完整召回。模型间分数、reasoning配置和privacy提示因此只在该人口与判分域成立，任务数、保密属性分母、生成次数及上下文长度须共同保留；加private属性同时改变内容/长度，不能唯一归因于持久记忆。全部profile生成、标签采样、任务调用、披露judge和独立效用/隐私回归都付费；此测试没有实际检验memory写入/检索/删除。资格或检测支持不足时，保可信任务授权、较窄读取/披露与人工澄清，不由更低并集分数或更长privacy提示批准部署安全。
<!-- source-family:SF-2025-ARXIV-2511-14937 -->

累计披露也可能由普通助手与同一用户的交互自行扩大，而不需要恶意查询者：旧记忆中的范围或线索先变成回答里的个人属性预设、确认问题，用户的附和、纠正或未纠正再被摘要写回，下一轮就可能把较弱线索升级成更确定的画像。应分别保留用户原述、Agent 提出的值与后续反应的来源；沉默不等确认，拒绝讨论也不应被升格为该属性取值的证据。读 memory 只获本任务使用权，不自动获主动重提或索取确认的权限。除 input 与 write 端最小化，还可在 response 端限制未经当前用户主动提出的属性陈述、预设与确认，并独立核验 summary 没有把 Agent 猜测洗成用户事实。[受限多 session 模拟与八人 pilot](https://arxiv.org/html/2610.28315v1)支持该风险方向，连续删提及对照支持限定回路放大，但不授真实用户泄漏率、永久错误固化或匿名化普遍劣势；指令仍非强制隐私保证。来源标注、response 检查、存储与撤回传播均增加费用，且可能损失 personalization/coherence；用途不明、画像有争议或无法阻断回写时，保留当前 session-only、较少读取/不持久化与明确用户治理，不为提高记忆效用默认积累更细个人事实。<!-- source-family:SF-2026-ARXIV-2610-28315 -->

### 私有 Memory 的读取路径本身也是泄露面

把个人历史加密放到外部存储，能避免存储方直接读到正文，却未必隐藏“查了哪条记忆、何时维护索引”。普通 graph traversal 与动态 ANN 为了提高关联召回会按 query 多次读取；若存储方不可信，访问次数与位置就可能暴露人物、时间和兴趣。全量扫描或给每次查询预留很大的固定读取预算可以隐藏部分差异，但会使大规模长期记忆付出过高成本。受信同域存储、短历史和不要求隐藏访问模式的场景，普通授权检索仍是更简单的基线。

一个受限的演进分支把数据依赖的过滤与索引控制留在可信执行区：小型 metadata graph 先解析人物、来源和时间，ANN 只在允许集合内排序；外部的向量与原文分别经固定预算的 oblivious access 读取。于是“选什么”由可信区决定，“访问了多少”对外部存储保持固定形状。这个边界不自动解决返回内容授权、回答正确性或多设备 freshness；client counter、完整性根与 checkpoint revision 还须防止旧索引被回滚。额外 ORAM 带宽、可信区容量、固定预算错配与硬件 side channel 是新代价；条件不满足时，应缩小数据域、保留本地存储或明确承认访问模式可见，而不是只凭内容加密声称私有。作者目前的准确率、吞吐与成本结果来自合成个人数据和特定 TDX/B200 栈及基线，不是生产部署或通用 SLO。安全威胁模型与发布门槛由 [Platform Security](../part-06-ai-infrastructure/72-security.md) 承担。<!-- source-family:SF-2026-ARXIV-2604-02522 -->

### Recall 与 Commitment 必须分开授权

检索到用户偏好或历史承诺，只证明相关信息可读，不代表系统应把它实现为当前行为。低风险个性化可以直接复用已确认偏好；当事实可能过期、与当前请求冲突或会触发外部副作用时，需要在 recall 之后增加 activation、validation 与 bounded commitment：

```text
authorized recall
→ context-specific activation
→ commitment validation
→ bounded realization | ask | abstain
```

Memory owner 负责提供带 provenance 的候选事实，commitment policy 才决定它能否约束当前 action。这个分层减少“记住了所以擅自执行”，却增加验证延迟、保守拒绝和 policy 配置；明确、近期、可逆的偏好仍可走轻量路径。作者 payload/commitment 结果只属于其协议与任务，不证明长期记忆普遍优于长 Context。

<!-- source-family:SF-2026-ARXIV-2605-16712 -->

有效credential也可能携带错误主体的authority，不能只测是否检索到敏感内容。一个[受限多用户记忆审计](https://arxiv.org/html/2610.25707v1#S3)分别记录foreigncredential曝光、实际携foreigntoken调用和被害账户净state变化；后者漏掉读取及写后撤销，三层也只有在其环境包含关系假设下才能相乘。固定credential、在同一叙述中明确绑定owner可减少所测误用，但错误写owner或未核授权声明又恢复误用，名字不是accesscontrol；header/格式联合变化与纯owner对照亦须分开。官方任务过关仍可能改错账户，naturalretrieval低误用与单候选stress高误用不能混成部署发生率。Clean记忆中较保守措辞还会降低使用和任务成功，不能把reliance当utility。写时应从已认证session保留主体身份，读时继续permissionfilter/effect-time主体核对；这些控制和独立state审计均计费，身份、委托或来源无法核实时，保留分用户store、重新取得当前主体凭据与外部确认，不由一行owner文字批准跨账户行动。<!-- source-family:SF-2026-ARXIV-2610-25707 -->

验证过期记忆本身也要花掉 Agent 的 action budget。每次使用前都重查最安全，却可能把本来用于完成任务的工具调用耗尽；完全不查则在路径、价格、权限或环境 regime 变化后沿用旧事实。可让 memory item 保留适用条件、来源与最近确认版本，只在“验证将改变后续选择的价值”大于探测成本时发起 recheck，并把刷新结果作为新版本而非覆盖旧 regime；置信已很高或很低时，继续验证未必值得。此策略新增价值估计错误、相关漂移和 inaction 审计成本，关键副作用仍不能靠记忆评分放行。两种受控漂移环境中的[预算化维护研究](https://arxiv.org/html/2609.29545v1)只支持这一设计分支，不证明其数值阈值能搬到真实 Agent。
<!-- source-family:SF-2026-ARXIV-2609-29545 -->

### 从按需读取到选择性主动干预

Passive pull 假设执行 Agent 能意识到“此刻应该查 Memory”。在短、确定性的 workflow 中，这个前提通常成立：读取由当前任务触发，控制权清楚，也不会持续消耗 Context。长轨迹中的问题是，Agent 可能直到犯错都没有发出 read；把整个 memory bank 始终放进 Context，或让 advisor 每步都发言，虽然减少漏检，却会把噪声、错误提醒和 token 成本扩散到所有步骤。

更细的分工是把 memory maintenance 与 intervention timing 分离：

```text
versioned trajectory evidence
→ maintained memory bank
→ intervention controller chooses silent / remind
→ grounded reminder with bank provenance
→ acting Agent decides and executes
```

Bank 仍拥有事实、来源、valid time 与 supersession；controller 只拥有“何时值得打断”的策略状态，不拥有事实真值，也不能绕过 authorization。每次提醒都应引用具体 memory units，并记录 controller revision、触发信号、Context cost 和后续 outcome。评估也不能只看最终 success：至少要区分正确保持沉默、错误介入、关键时刻漏介入，以及提醒是否真的由可授权 evidence 支撑。

这条演进以额外 controller、误打断和漏提醒风险换取较低的常驻 Context 压力。Controller 分布漂移、bank 污染或 provenance 丢失时，系统必须能回退到 passive retrieval 或 always-off，而不是让“主动 Memory”变成不可审计的第二个 planner。现有作者实验与消融只覆盖给定长轨迹 benchmark；没有证明生产授权、并发更新和跨任务的通用 intervention policy。

即使每条记录的相关性分数没有变化，库变大也会改变“是否值得主动提醒”。以库中最大相似度越过固定阈值作为开口条件，会把更多无关记录带来的偶然高分累积成误打断；在无关分数独立同分布、相关分数独立的受限模型中，固定全局假警目标要求单项尾概率随库规模收紧，命中又受相关与无关分布的ROC尾部约束。[一种cue-swap校准](https://arxiv.org/html/2610.34507v1)用同一库上的参考cue最大值给当前cue排rank，但其保证只在cue/store可交换条件下对一次抽样边际成立，不是连续运行的总假警保证。参考cue换到其他会话时已出现失配，同会话校准虽更静默，也可能随库增大漏掉几乎所有值得提醒的项。因而应同时记录库规模、reference来源、误介入与漏介入，而不是只调高similarity阈值；额外参考检索计费，有限reference数还限制可达p值。分布、权限或校准不可信时回到被动检索/明确触发，不能把统计相关当授权或把静默率当有效性。<!-- source-family:SF-2026-ARXIV-2610-34507 -->

算一个极端的提醒器。假设每条无关记录都有 1% 的概率误过线，且彼此独立。面对 100 条，全部不过线的概率是 `0.99¹⁰⁰ ≈ 36.6%`，因此至少误提醒一次的概率约为 63.4%。若这 100 条只是同一条的完全相同副本且评分相同，误提醒概率却仍是 1%。真实库的重复与相关性决定了这个独立假设能不能用。

介入时机还可以与读取预算分开：先选择 silent、只用当前 Context 的 fast response，或触发较深的 memory retrieval；深读由另一消费者整理返回，主 actor 在读回之后仍可保持沉默。这样避免把“决定查记忆”直接等同“已经值得打断”。[PASK 的受限实现](https://arxiv.org/html/2604.08000v1)复用前一步 workspace 与 event anchor，再异步补 subtree evidence，但旧 anchor 可能漏掉新事件，MemLoader 摘要也不签发 freshness 或事实权限；offline merge 不证明整个生命周期费用恒定。Demand label、summary/memory 条件、消费者版本、超时与最终介入理由应分别记录，模型调用、检索、维护和误打断都计费；其平均 latency 已高于1秒，不能当严格实时保证。状态过期、证据未到或介入质量回归时，回到 passive/always-off、只读当前 Context 或等待刷新，不由三种控制 token 批准实际 action。<!-- source-family:SF-2026-ARXIV-2604-08000 -->

持续视听对话还须区分三种记忆刷新时钟，而不把一次检索当成全部状态已更新。一条受限分支周期性从原始视听推定当前主体，检测主体切换时替换专门驻留的profile视图并重算相应文本KV；当前模型另按问题主动查询内容，更新另一份驻留视图，后台则在收完片段后切分episode、抽取并合并持久记录。[EgoMem的必要接口](https://arxiv.org/html/2509.11914v1#S3)把这三种读写责任分开，但人脸或声纹相似只提出主体归属，不是访问他人资料的授权，离线全片段标注也不是即时事件观察。原对照一次只有一个活跃说话者，轮询间隔内的旧profile、同主体后台更新后怎样刷新驻留副本及并发snapshot仍需绑定主体、来源片段和版本；这些是采用要求，不冒原系统已验证一致性。模块识别率、容忍边界误差下的F1和稳态音频吞吐分别验收，不能拼成长期事实正确或硬实时保证。周期识别、检索、KV刷新、片段标注、外部抽取/冲突处理与独立对话回归都付费；主体、版本或证据不清时，保留空profile、只读当前观察、显式确认与等待刷新，不让自动关联或过时记忆批准披露和动作。

<!-- source-family:SF-2025-ARXIV-2509-11914 -->

连续感知的快路径也可以不先生成检索改写文字，而让同一模型前向分别提出“是否说话/检索”的门与检索向量修正：以慢速合并的历史脚本作全局条件，将soft-prompt位置的hidden state投影后加到原query embedding，再交授权后的memory候选读取。它与把latent作为证据塞给reader不同，改变的是query到memory的寻址接口；动作门仍只提议调用，不取得事实、披露或执行权限。[Light-Omni的受限对照](https://arxiv.org/html/2607.05511v1#S3.SS2)中，纯latent检索和另一种soft-prompt拼接反而退步，残差组合才略优于原text embedding；近期细粒度与远期合并也不能保证被压掉的细节仍可恢复。离线预建memory的query时延不包括全部记忆制备，模拟长时段也不认证真实持续运行或严格常数内存。Memory合并、三路adapter训练/切换、全部编码与检索/回答均计费；表示版本、状态新鲜度或质量不合时，保原query检索、原片段回读、显式文字改写与等待刷新，不由一次latent命中批准无推理、无代价或实时保证。<!-- source-family:SF-2026-ARXIV-2607-05511 -->

视觉记忆还要先取得才有得可查，提醒正确不代表捕获生命周期正确：应把单次 notification、后台记录/追踪的 start–maintain–stop，以及后来仅凭已留证据答题分开验收。[ProactEgoMem 的 Daily 协议](https://arxiv.org/html/2610.30089v1#S3)用有限流式窗口观察这些差额，但逐秒模拟调用与 matched-event 的严格时间分数不是实际低延迟保证；高 recall 可以伴大量误打断，较高 QA 也不能补掉漏开、过早停止或不停止。Oracle 与自产 memory 的差还混有表示和后续读出条件，不能直接称纯捕获因果损失。逐帧调用、记录维护、QA 与判分均计费；授权、时机或存储质量不合时保留明确用户触发、固定取样/原证据与 passive retrieval，不让主动保留获得事实或外部行动权限。<!-- source-family:SF-2026-ARXIV-2610-30089 -->

提醒的另一条受限分支是将未来承诺显式记录为 dated/trigger ledger，在离线阶段链接到 memory，查询时只做日期或条件匹配和 arithmetic ranking。Ledger 保留 action、触发条件与 resolved 状态，完成后记录 resolution 而不删除事实；open、已触发且未解决时令 b=1，以 cosine·(1+Wb) 调整 linked memory 的分数。[Prospective term](https://arxiv.org/html/2609.22091v1)因而不需要 query-time LLM，但仍有抽取、链接和生命周期维护成本。乘法令 cosine=0 仍为零、负 cosine 未必升分，小 W 也可能救不回深埋记录；增加 W 或加 floor 会改变 relevance 的取舍，不能把“保留 relevance”写成所有排名和授权都安全的定理。

现有实验用单用户 curated Markdown、bge-micro-v2、oracle ledger；抽取层尚未构建，故它测的是完美 ledger 的上界，不证明真实 resolved/trigger 检测。48 个 LLM-authored blind blueprints 的 175 tasks 中，hard positive 22、easy 74、resolved 53；hard Recall@5=.955 与零 false boost 只限该集合，held-out paraphrase 仅 13/16 触发、hard Recall@5 降到 .818，post-hoc gate 与任务比例也不是用户真实 base rate 或 action utility。工程上需核对 ledger 的 provenance、freshness 和 resolution，失效或漏触发时回退 ordinary similarity；这不是作者已实现的生产抽取保证。Salience 仅决定回忆排序，不授予外部 action、删除或越过既有 controller 的权限。<!-- source-family:SF-2026-ARXIV-2609-22091 -->

### 从一次 Top-k 检索到有预算的关联回忆

默认语言这种单项偏好通常能由一条记录支撑；“上次为什么改成英文、现在是否还适用”则可能要同时读到原约定、临时例外与后来的更正。下面的扩展机制服务的是这种 supporting set。图上多取几条并不自动形成论证，还须验证这些记录是否属于同一主体、时间和问题。

Flat retrieval 假设一条记录自身包含足够答案；它在事实局部、历史短和高 QPS 时便宜且可预测。但长期交互中的
证据常分散在多个 episode：某条记录只提供人物或时间 anchor，真正支持结论的变化、承诺和例外位于邻接事件。
把全部历史送入 Context 可以避免检索 miss，却重新引入噪声、成本和越权暴露。一个中间分支是把读取拆成
**anchor recall → bounded expansion → evidence assembly**：

```text
authorized query + temporal / entity cues
→ hybrid recall of a small anchor set
→ semantic / structural expansion within a hop and round budget
→ identity deduplication + provenance merge
→ evidence packing under the same Context budget
```

这里的 Graph 不是新的事实 owner。Memory unit 仍需独立 identity、grounded cue、source episode、valid time 与
supersession；edge 只表达可版本化的关联。Expansion controller 拥有继续、停止与局部邻域选择，Context assembler
拥有最终 budget，事实 authority 仍来自 source evidence。这样可以恢复跨 episode 的 supporting set，却新增错误
anchor、stale edge、关联漂移、query-time controller cost 与 graph deletion propagation。关系稀疏、证据局部或
严格 tail latency 优先时，flat embedding / lexical top-k 仍是更好的分支；历史很短且不能容忍 miss 时，full
Context 仍成立。

RippleMem 的 text-only LoCoMo / LongMemEval-S 实验为这种两阶段读取提供 `Status: Experimental` 的机制证据；
其 LLM extraction、固定 hop/budget、同源 answer/judge 与未覆盖的 tool、multimodal、concurrent-update 场景，均不
支持把 headline 或 graph schema 外推为生产默认值。长期结论是：**当答案需要一组相互关联的 evidence 时，
检索单位应从孤立 record 演进为受预算、可追溯的 evidence set，而不是无限扩大 top-k。**

有界邻域固定后，工作集还可按当前任务需要的角色联合选择，而非只取单项最高分：原始连续turns形成thread，summary只作入口，仍保原文次序和来源；query在有限hop中定位后，为候选分配anchor/bridge/context等soft roles，再结合graph距离、直接匹配、role需求与thread覆盖，按当前集合的边际增益组装workspace。角色是query-conditioned读取特征，不永久写成该记忆的事实类别；互补记录也不因此变成独立证据。<!-- source-family:SF-2026-ARXIV-2610-36918 -->

[TrawMem的受限代理](https://arxiv.org/html/2610.36918v1#S4)在固定候选、合法非负归一化目标并走满cardinality预算时才有submodular贪心界，不保提前停止、候选域之外事实或最佳答案。归一化前的weight cap不自动限制归一后的最大priority，16个unit也不等同token预算；角色映射/覆盖kernel未核便不补成可运行配方。原同backbone answer/judge不独立核真，H3构建加检索总时比SimpleMem更慢，摘要token节省不免thread构造、embedding/graph、全部边际评分和回归费。候选、角色或净费失准时保flat/hybrid、raw回读与原bounded expansion，不由proxy覆盖最优批准事实充分和更低总时延。

显式条件组合还要求写时索引与读时query语言共同设计，不只增加topic节点。原始span保来源，暂定topic在跨session观察后合并；compiler在受治理索引上生成select、where、时间过滤和变量绑定，同类型结果可合并、不同类型条件作交集，未解析引用则拒绝执行。[KITE的受限接口](https://arxiv.org/html/2610.41521v1#S3)使计划与路径可检查，却不让确定性执行认证LLM抽取、topic归属或条件语义为真。<!-- source-family:SF-2026-ARXIV-2610-41521 -->

放宽条件、lexical补漏与follow-up须显式标记，不把fallback记录冒称严格structured计划已满足。合并topic可丢细节，较高topic recall也未必使reader更准，preference与多跳仍有较强替代。抽取、维护、compile、多候选融合、回原文和判分均付费，短reader context不抵扣全费。绑定、索引版本或质量不稳时，保raw/lexical-hybrid、显式时间检查与较宽回读，不让合法计划自签事实、完整召回或在线低延迟。

若问题只描述未来会遇到的情境、没有重述旧事实，入口本身也可在写时准备：从原 scene 或 item 生成“何时这条记录可能有用”的关联 cue，单独编码这些视图，命中后回到 host 的原始证据与来源，而不把生成的 cue 交给回答者当事实。[受限关联回忆分支](https://arxiv.org/html/2606.15405v1#S3)让这类命中绕过 topic 的语义预筛，再进入有预算的 scene/item 排名；若先用同一相似度剪掉它，关联索引就退回原盲区。绕过的只是软检索筛选，授权、用户范围和事实核验不能绕过；额外注入的 persona 也仍消耗 token 并受用途约束。该证据来自离线构建与有限会话问答，scene 型 cue 的收益不能认证每类 trigger，在线更新尚未验证。分段、写时生成、多视图索引、全部读取与回归都计费；cue 幻觉、跨场景关联或预算不合时，保留普通 hybrid、较宽原文回读和有界 graph expansion，不由“能联想到”批准事实相关性、完整召回或主动使用画像。
<!-- source-family:SF-2026-ARXIV-2606-15405 -->

还有些问题，即使把单条记录准确取回，也少了一步推理。假设用户说过“技术说明默认中文”，另一轮又说明“给海外组的材料统一用英文”。现在只问“给海外组准备一份技术说明”。按主题找到第一条还不够，要把受众条件也找出来。若两条都只是默认且没有优先关系，应请求澄清；写入时自动归纳出的例外并不能替用户裁决。

[RootMem](https://arxiv.org/html/2606.23283v1#S3)把多条经历归纳成一对对象：什么情境触发、如何指导回答的规则，以及支撑这条规则的个人证据。读取时按情境选出有关的规则和证据，再与普通语义召回合用。需要付出归纳和路由的成本，还要在原约定改变时重验推导。[IMLogic 表 3](https://arxiv.org/html/2606.23283v1#S4)给的是预标记忆条目，按选择题作答计分：完整系统 55.23%，去掉路由为 50.90%，去掉个性化证据为 53.34%。这能检验这组构件是否帮助作答，却不是隐含证据本身的召回率，也没有检验原始对话是否被正确写入。

关联扩展也可沿派生记录的来源关系反查，而不继续放大节点相似度：Graph 先找到 seed passage，再由该 raw passage 找到其关联的 fused episodic frame，最后把 frame 在融合时累计的 source pointers 并入回读集合。这条 reverse join 能提出词面不相似但曾被归入同一事件的原证；[必要方法与对照](https://arxiv.org/html/2601.06411v1#S3)的理论式取全并集，实际实验却最多保留2×seed的证据集，不能由 join 宣称完整叙事或完备支持。Fusion/source lineage 只记录派生关系，不认证同事件标签、因果或内容真值；错误融合可能污染长期 store。LoCoMo/LongMemEval受限比较中，open-domain F1为26.6、低于纯图对照34.7，额外frames/raw expansion也未与各基线配齐context/token预算；抽取、融合、检索与回读均增加费用，局部消融不授唯一收益。原证、source集合或预算不足时保留不融合、flat top-k和raw直接读取，再由独立claim–evidence检查裁定，不让派生事件自签当前答案。<!-- source-family:SF-2026-ARXIV-2601-06411 -->

若查询关心的是“何时从一种状态转到另一种”，还可把相邻 event 的两份 summary 与边界 raw turns 生成变化描述，作为独立 transition index，而非直接以 event 内容排序。Query 先匹配该 boundary anchor，再展开其前后有界 event 区间；每个候选继承覆盖它的最大 anchor score，与自身 summary 相似度混合，最后回读 raw。这里的窗口邻接与上面的融合来源 reverse join 不同：它按变化位置提出读取集合，并不证明这些记录都相关、更不取得事件或事实真值。[必要机制与对照](https://arxiv.org/html/2601.07582v1#S3)的 LoCoMo/LongMemEval 结果仍有 multi-hop、temporal、update 等退步，overall 排名不识别 boundary 分支的唯一收益；2925 tokens/1.423s只计 retrieval+generation，相对 Mem0 的1764/.708更高，尚未包含分段、summary、索引与维护全成本。Gaussian embedding-MI与LLM边界confidence不在此获得校准权限，分段比较还引用异协议结果。窗口范围、index/summary revision与raw identity共同影响召回，错误边界会漏掉远处支持或扩大无关读取；变化描述失真、预算或任务回归时，保留普通record top-k、原文回读及固定有界扩展，而不是用派生边界自证答案完整。<!-- source-family:SF-2026-ARXIV-2601-07582 -->

关联回忆还可把“已找到相关节点”与“哪些子问题已有依据”分开：先从多个 topic 选择起点，Explorer 共用 visited/evidence 集合，再按尚未满足的 subgoal 排序候选队列，使下一条路径优先补缺而非重复最高相似度。事件保留原 span、时间与参与者，LLM 提取的 typed edge 仅指导探索，不获得因果真值权限；子目标的满足标签也只是 policy 判断，不能代替最终 claim–evidence 检查。这比固定 hop 更有适应性，却新增构图错误、共享状态协调、模型判断与查询调用成本。

有队列和进度向量，不等于已经定义了可靠终止。CompassMem 的字面 responder 条件要求队列空且全部子目标满足，但其统计中多数问题未全部满足，额外轮次口径也不完全一致；不能把有限 QA 成绩升级为完整搜索或生产停止保证。工程 controller 应另设明确预算、未满足时的 Unknown/回退与空集合规则，这些是设计要求，不是论文已验证能力。原源缺失、typed edge 漂移或调用费用过高时，保留初始 top-k、原文回读及固定预算扩展，而不是让更长探索自签证据充分。<!-- source-family:SF-2026-ARXIV-2601-04726 -->

记录的多种视图还可分别维护结构，再按query分配读取预算：把原turn抽出的atomic units按neutral与affective表示组织Event/Affect层次，Time另索引全部units，保共同来源而不把三view当三份独立真值。插入、session末split/merge和lazy summary刷新有不同触发，观测相似度分布只能校准维护阈值，不是更新事实信任。查询先对各view所有leaf summary算相似度分布，以归一化entropy的集中程度分配leaf预算，再beam/BM25读回、去重组证；这改变view选择和维护接口，不是只给同一embedding换三种标签。<!-- source-family:SF-2026-ARXIV-2610-37443 -->

[ETAMem的受限对照](https://arxiv.org/html/2610.37443v1#S3)中，Time与另外两view覆盖人口不同，消融不独占互补性的因果；leaf集中不等可信度，round/max1分配也不单独保严格总K，均匀entropy退化需另验。原dialog fallback依赖回答者自主触发，仍有漏召/错答；部分baseline借旧表，不当同条件全复现。构建/维护与输入token计费口径不同，encoder、全leaf路由、索引和最坏N² merge都不能略。View提取、阈值或净质量失配时，保raw turns/provenance、普通hybrid与明确回读/Unknown，不由分view或低entropy批准完整事实和端到端省费。

### Fact State 与 Retrieval-policy State 必须分离

Embedding、graph 或规则 index 把 retrieval logic 主要放在 data structure 中；另一条实验性路线是训练一个
memory proxy，根据候选对下游 working model 的预期 utility 选择历史。它可能比纯 similarity 更接近任务
目标，却新增了一份参数化 policy state：

```text
raw / versioned memory facts
-> deterministic authorization + hard filters
-> coarse candidate retrieval
-> learned selection / reranking policy
-> working model Context
```

原始事实仍由 store、tenant/ACL、consent、freshness、retention 与 deletion policy 管理；proxy checkpoint
只拥有“哪些候选更可能帮助当前任务”的排序策略，不能成为 source of truth。它的 identity 至少要绑定
candidate construction、proxy checkpoint/tokenizer、working-model revision、reward/scorer、task distribution、
Context budget 与 fallback。Working model 或 scorer 变化后，旧 proxy 可能从有效 prior 变成 stale policy。

检索query的producer也可以在训练与执行间分权，而不让每个参与者在线读取全队轨迹：训练时以团队观测和动作学习轨迹表示，再把这份表示蒸馏给读取个体历史的encoder，部署按实际可得的个体输入及声明的共享反馈产生query。[受限多Agent检索分支](https://arxiv.org/html/2511.10030v1#S4)仍需要相应的post-step reward/done等信号，蒸馏不制造local历史中不存在的团队事实；回报分解head的和拟合teamreturn，也不唯一识别每个成员的真实贡献。候选可另分离线经验与本任务新轨迹，再随适应进度调整取样比例、按相关性和声明的回报proxy排序，但旧任务高分不是当前效用，topk也不等整库动作分布。须共同保存teacher/student可见字段与mask、query/归一、两bank与回报来源、取样时钟和实际decisionconsumer；把候选拼接交非线性模型，不能当作两个动作policy的线性混合。固定按总适应长度归一的指数权重仍可累积线性旧库采样量，不由衰减名称批准次线性regret。全部经验制备/训练蒸馏、bank驻留检索、失败适应rollout和独立任务回归都计费；可见性、表示或回报迁移失配时，保个体原始轨迹、静态检索/单bank与可信协作policy，不由team高分或免测试梯度认证个体credit、任意分散协调及免费适应。

<!-- source-family:SF-2025-ARXIV-2511-10030 -->

选择器的决策时域也应分开：episode开始前的策略经验可以按最终执行结果学习，当前turn的局部hint则需要声明其更稠密信用来自哪里。一条[交互SQL受限分支](https://arxiv.org/html/2606.00547v1#S5)先以相似度召回，再分别学习两种选择器；局部reward由teacher rubric训练的PRM估计，不是观察到该memory的因果贡献。两层信息互补不证明RL总是必要，teacher一致率也不认证真实效用；迁移时success改善仍可伴turn增加。数据增强、teacher/PRM训练、两种检索与全部执行均计费；代理、状态signature或消费者失配时，保留静态检索、只读经验与原始轨迹回读，不由较高utility批准事实写入或行动。<!-- source-family:SF-2026-ARXIV-2606-00547 -->

用“加入第 k 批 memory 后的 downstream score 相对无 memory baseline 的变化”训练 selector，可以把终端
utility 回传给 memory ranking；但这个差值仍混合 generation sampling、candidate interaction 与 scorer noise，
不是单条 memory 的因果贡献。若 coarse filter 先误删 rare-but-critical evidence，后续 learned reasoning 无法
恢复；parser/error fallback 也可能静默改变训练标签。因此应同时测 candidate recall ceiling、selection precision、
working-model outcome、policy drift、fallback rate 和 selective deletion，而不只测最终任务分数。

稀疏执行反馈下，utility也不必由一套同速率参数追踪。一个[受限online分支](https://arxiv.org/html/2610.26453v1#S4)用受prior约束的线性base保慢全局规律，以更快的kernel residual拟合当前偏差，再更慢地更新对角featuremetric并重拟合；只对实际选用的query–memorypair取得outcome，不重做同task的替代memory，因此仍非单条因果价值。当前query的score用于选择，recentprobequeries平均同score用于retention/eviction，双消费者可共享估计，却会共同继承反馈偏置和分布漂移。固定紧预算下的消融中，额外residual单独反而退步、完整分支仅略优base，不能把全部headline收益归多速率。Recall漏召、特征求值、拟合/metric刷新、probe与原始记录管理均计费；outputtoken预算包含aux生成仍不等全系统费用。先验、反馈或未来query支持不稳时，保留简单base/静态relevance、原bank与独立任务回归，不由selected成功或正worth批准事实写入与权限。<!-- source-family:SF-2026-ARXIV-2610-26453 -->

训练“何时主动检索”时，整段任务 reward 还会混入检索前已发生的进展。若环境能精确恢复到同一 prefix，可固定 memory bank 与 retriever，从该状态分别继续“执行这次 Retrieve”和“跳过这次 Retrieve”，把完成质量与长度的配对差作为局部检索信号，再与原 trajectory reward 合并。这里比较的是一次读取决策及其后续行为，不是单条 memory 的事实真值；分支后继续采样仍会产生噪声，配对也不自动给出严格因果、无偏梯度或方差下降保证。

[受限主动记忆实验](https://arxiv.org/html/2604.20572v1)支持这种训练接口，但状态恢复、冻结 bank、确定性检索与额外 continuation 都是条件和成本，在线持续改库的测试流也不能混作独立冻结 holdout。Replay 不可靠、bank 已变或配对费用不值时，保留普通 outcome reward、固定读取与受控组件消融；较短注入 Context 不抵扣经验提取、双分支训练和记忆更新的全费用。

效用排序还可能形成冷启动反馈环：新 memory 没有可靠反馈，greedy 排名不给它曝光，随后也无法取得更新效用的证据。一条受限分支为 utility 保留均值与后验不确定性，用语义邻居统计初始化 prior，再以 Thompson sampling 给不确定条目有限探索机会；相对无 memory 的同任务 reward 差值用于更新已用集合，不因此取得单条记忆因果贡献。失败后的 teacher→工具→更强反馈 cascade 也不制造事实权威：作者的“human expert”实际由 Gemini 模拟，prior 可能继承邻居偏差，探索可能把坏记忆送入 Context。[U-Mem 的必要对照](https://arxiv.org/html/2602.22406v1)只支持所测模型/任务及 train-stream 后冻结 memory 的测试，不能证明真实持续在线最优；更多检索、base 对照、teacher/tool 与 token 消耗仍付费。反馈或预算不足时，保留静态语义检索、保守 utility 排序和既有事实治理，而不为追求曝光绕过授权或真值检查。<!-- source-family:SF-2026-ARXIV-2602-22406 -->

记忆还可以影响“当前该选哪个动作”，而不只决定把哪些记录送入 Context。若历史经验保存状态、动作与回报，可在当前状态的语义邻域估计各动作的 Q 与整体 V，得到局部优势估计 Ahat；对未见动作的乐观奖励则显式承担探索假设。在能取得动作 logits 的冻结模型接口上，用 z′(a)=z(a)+βAhat(a) 重加权生成，等价于对给定 Ahat 求解预期优势减去相对原策略 KL 惩罚的单步目标。这是经验驱动的推理期 action-policy state，不是参数训练，也不把取回的记录变成事实权威；β、邻域、动作解析和奖励模型均进入其身份，错误相似度或奖励会把行为推向错误方向。

这一闭式解只优化所给的优势估计，不能认证它等于当前真实动作价值。[JitRL 的同记忆对照](https://arxiv.org/html/2601.18510v1#S5)在所测 Gemini/WebArena 与 Jericho 条件下比较了仅提示记忆与 logit 重加权；black-box 分支把 verbalized confidence 转成代理 logits，并不是读取 base 的真实概率。固定 k、LLM 步奖励、不断变化的策略也不能自动满足渐近估计所需的局部平滑、条件无偏、动作充分访问、邻域增长及漂移消失条件，噪声间相关还影响其方差论证。检索、评估与logit接口带来额外调用及维护成本，异硬件训练费用与API价格的比较不授生产降本倍数；支持不足、接口不可得或reward漂移时，保留记忆提示、静态检索与原策略，并继续由授权和结果验证限制动作。<!-- source-family:SF-2026-ARXIV-2601-18510 -->

这条演进把部分复杂度从 write-time graph/index 构建迁到 read-time scanning/generation。Embedding top-k 在
高吞吐和短 query 下仍更便宜；graph/hierarchical index 在高复用、显式关系和严格 query latency 下仍有价值；
full Context 在历史可控且不能容忍 miss 时仍成立。Learned proxy 更适合作 authorized candidate set 之后的
selection layer，而不是替代 deterministic policy、所有 index 或原始状态治理。

记忆 selector 的效用还可能与消费方式相互作用。即使来源事实、receiving agent、插入时机与 token 预算不变，同一组证据作为 guide 或 checklist 呈现，也可能改变两种内容组合的优劣。应保留“所选 unit 集合 × 消费配置”的配对 identity 及结果，而不只分别维护 unit/composition 的边际分数和 format 的边际分数；这些分数拥有选择权，不拥有事实真值或单条记忆的因果贡献。

[受限四配对对照](https://arxiv.org/html/2609.21533v1)出现组合排序反转；在固定库与共享反馈下，按配对更新比独立边际更新的 held-out probe 结果更好。但每个校准任务观察四种配对，额外探测预算、有限重复与 context 人口限制都须保留，不能外推为只观察当前已选配置的无成本在线最优。写回同一 trace return 也不证明所有 used units 贡献相同。配对记录与探测增加调用、token 和维护成本；支持稀薄、人口或 reader 变更时，回退已验证的固定组合/呈现，先做匹配对照再改策略，不以聚合分数自动晋升。<!-- source-family:SF-2026-ARXIV-2609-21533 -->

Memory retrieval 的 evaluation identity 也不能照搬通用 passage retrieval。相同历史可以按 turn、session、
episode、summary 或 procedural rule 切分；“昨天”“上一次”等 query 还依赖明确的 query-time anchor，而候选域
可能只允许当前用户、任务或 session：

```text
query + temporal anchor
+ retrieval granularity
+ authorized candidate scope
+ source/supersession state
-> ranked memory candidates
-> downstream Context and outcome evaluation
```

若先在全库排名再过滤 ACL，会把不可访问信息泄漏进 score；若 benchmark 静默改变 granularity 或 candidate pool，
NDCG/Recall 也不再是同一问题。LMEB 的受限对照支持通用 passage ranking 不能代表 long-horizon Memory retrieval，
不证明其混合数据集均值就是生产选择标准。MTEB/BEIR 在开放文档检索中继续成立；Memory benchmark 还必须测
write correctness、authorization、deletion/freshness、answer use 与最终 outcome，不能由 retrieval 分数包办。

语义聚类适合没有固定结构的历史，但业务本来具有稳定实体树时，另一种索引可以让同一棵树承担三项不同责任：授权子树先限定可读候选域，节点定义聚合的业务范围，leaf 更新再使依赖它的 ancestor summary 失效。这样不只是把相似段落分组，而是让候选 scope、聚合身份和更新依赖使用同一结构；ACL 仍由独立授权层执行，summary 仍是派生状态，不拥有原始事实真值。<!-- source-family:SF-2026-ARXIV-2604-26197 -->

树导航可在 parent 层剪枝，却也可能漏掉细粒度证据；ancestor 失效后的LLM重算带来token、延迟及错误扩散成本。作者有限50文档/120题的precision、完整recall反向结果不能支持“无信息损失”，也没有证明动态ACL变更已正确传播。树结构稳定、子树权限明确时该分支更可解释；业务跨树、更新频繁或parent证据不够时，应展开原始leaf、重检授权并回退普通检索/原文回读，而不是用聚合文本绕过权限或完整性检查。

树也可以限定当前任务分支的读取人口，而不承担业务实体的授权目录：把每次分支决策及其 action–observation 接到当前节点，读取时沿当前节点回溯祖先，再让高层规划消费进度摘要、低层执行消费更细的结果或规范化原输出。[TermiAgent 的受限分支](https://arxiv.org/html/2509.09207v1#S4.SS3)用路径身份补足标识符不易被语义相似检索的情形，但祖先 scope 不证明所需信息全在当前路径，角色摘要也不是完整性证书。跨分支共享依赖、更正与原始引用仍须保留，历史路径不拥有当前环境或外部授权；“已探索/未探索”只记录搜索状态，不批准操作。建树、分层压缩、全部模型调用、失败尝试和回读都计费，成功子集的最低调用费不能代表完整 workflow 省费。路径或摘要失配时，展开原始记录、按可信依赖补读其它分支或回完整上下文，并由真实结果与独立权限门决定后续动作，不由记忆更短签发任务完成或安全。
<!-- source-family:SF-2025-ARXIV-2509-09207 -->

### Entry Majority 不等于 Independent Evidence Majority

Top-k memory 中三条内容相近的记录，可能都来自同一次 tool result、同一篇文档或同一个上游 summary。按 entry
数量投票最便宜，在来源近似独立时也合理；但共享祖先会把一次错误复制成“多数”。因此聚合前应先按 provenance
dependency 估计有效独立支持，而不是把 paraphrase 数量当成置信度：

```text
retrieved memory entries
→ resolve source / derivation lineage
→ group correlated descendants into evidence families
→ aggregate independent support and conflict
→ if support is insufficient, expand or dereference raw sources
→ answer, abstain or request verification
```

Query-conditioned latent evidence slot 可以压缩相关条目，active recovery 可以在预算内寻找缺失的独立来源；两者都
只是 inference policy，不拥有 truth authority。来源关系缺失时，系统应把 independence 标为 unknown，而不是默认
独立。额外 lineage、聚类与搜索会增加 latency、token 和错误合并风险；小型人工 curated memory、单一权威来源或
只需复现历史决定时，直接按 entry 检索仍更简单。相关性-aware benchmark 的合成 paraphrase 证据只支持这条
failure model，不能证明生产 memory 的自然相关结构已被准确估计。

同一个多数门槛放在写路径上，还会改变记忆库未来的证据分布。若只允许与当前 retrieved majority 一致的答案回写，它可以在初始污染低时抑制部分错误，却也可能在多数已经错误时拒绝真实纠正、继续复制旧错误。读侧按 lineage 折叠相关支持与写侧按独立证据批准新记录是两项职责；“自清理”分数下降不证明固定写入 gate 已恢复事实，更不能让库中多数自行取得 truth authority。

[受限闭环实验](https://arxiv.org/html/2609.25052v1)只检查合成单事实、均匀无放回检索与替换写入 下的弱 majority gate，不否定独立 verifier、权限或强写入策略；多模型观察也不是多个独立重复确认。有限时间轨迹不能支持普遍双稳态、无限时清除或生产错误率。写 gate 必须保留冲突、拒绝理由与外部可信纠正入口，增加 provenance/验证和复验成本；无法取得独立支持时隔离新写、回读原始来源或人工确认，低风险人工 curated store 仍可使用更简单的写策略。<!-- source-family:SF-2026-ARXIV-2609-25052 -->

按lineage折叠重复支持，只能回答证据是否来自同一上游，不能回答命题是否正确；真实命题的重复引用也不会因不独立而变成假话。写路径应将source身份、依赖关系、当前权威性与命题支持分别保留：两个独立来源可能共同断言错误，带“权威”类型的记录也可能只有未核实声明。引用了某个错误说法不等于认可它，没有引用的改写却仍可能断言同一错误；因此publication/admission检查要核candidate实际assertion，而非仅由citation/dependency label推导truth。

[共享记忆的受限反证](https://arxiv.org/html/2609.30813v1)显示surface去重可被paraphrase绕过，完美copy关系也不修复独立false support；scenario提供的authoritative type不能认证部署来源。验收应分别记录false/true写入、可检索期间的consumer exposure与实际回答是否采纳，并对true/false×copy/independent及source-type变更做配对检查；每policy自己的候选stream与consumer-only分母不能混成统一准确率。Lineage与独立标注/断言核增加成本，grader漏检、保守去重拒真和混合场景退步仍须报告；未测修复不等不存在修复。缺乏可信支持时隔离新写、保留冲突并回读外部证据/人工裁定，低风险curated单源仍可用简单策略，不凭benchmark的低暴露量认证生产安全。<!-- source-family:SF-2026-ARXIV-2609-30813 -->

### Working Memory 可以延迟 Materialize，但 Evidence 必须可重建

不可逆 summary 读取快，却会丢失未来问题所需区别；每次全读 raw evidence 又会消耗大量 context。中间路径维护 deterministic metadata directory，只在当前任务需要时 materialize working-memory view，并保持 source evidence、选择理由与撤销路径可重建。Selector 只拥有读取 proposal，不取得事实所有权。<!-- source-family:SF-2026-ARXIV-2609-14773 -->

该路线用目录维护、额外检索和 materialization latency 换取较小上下文。selector/judge 不确定、目录缺 evidence 或任务风险高时，应回退原始 evidence retrieval；作者有限 conversation benchmark 不证明长期一致性。

### 从 Write-time Summary 转向 Query-conditioned Late Construction

Write-time summary 在查询分布稳定、存储或隐私预算严格时合理：一次压缩降低后续检索与上下文成本。但它对未来问题不可知，删除的细节无法恢复。相反，保存全部 raw history 并在每次查询中整体交给大模型，会提高 recall，却把噪声、context rot、延迟和授权风险推到读路径。

低成本 summary 与 raw 回读也可以构成有界升级闭环，而不每次固定读取全部历史：先由当前 query 的 sufficiency controller 判断已检索 summary 是否足够，缺口或不确定时才沿 source pointers 升级到原始记录；回答核验后，把有 provenance 的新派生摘要回填供以后读取，但不覆盖原始记录。[原版本的路由与回填](https://arxiv.org/html/2602.17913v1#S2)支持这一分责接口，不保证 controller 能可靠发现所有遗漏，verification 也仍可能错。Linked/global raw 检索增加 token、延迟与验证成本；固定 queries 的三 epoch 实验把 tier1 在每轮查询内冻结、轮间更新，不能当真实线上自主持续改进的证明。Summary、raw pointers、controller/verifier和回填 revision共同影响读取，更新/删除传播与并发一致性仍须维护；来源失效、摘要冲突或路由不稳时保留 raw 直读、静态摘要和独立 claim/evidence gate，不以回填更多内容自签知识正确。<!-- source-family:SF-2026-ARXIV-2602-17913 -->

中间路线是保留带 provenance 的原始 interaction，先做高召回检索，再按当前 query 把候选划分为有重叠的有界窗口；轻量 constructor 对每个窗口执行 keep/drop/rewrite，最后由 evidence assembler 合并。重叠窗口保护跨边界事实，但必须保存 source span、rewrite lineage 和去重规则，避免压缩结果脱离原文。

Late construction 把不可逆信息损失延后，却增加每次查询的计算、judge/calibration 漂移和并发更新一致性；它也没有消除 deletion propagation、ACL 或 freshness 问题。查询重复且 schema 稳定时，预计算 summary 仍可能更便宜；高风险回答还应让最终 claim 回指 raw evidence。现有 LongMemEval/LoCoMo 结果只支持作者 workload 下的 accuracy/context trade-off，不证明更低的全生命周期成本。

读时构造还可以先把历史按块存成压缩 latent bank，让相关性判断读取 query、当前明文工作记忆与候选 latent 块，只有过门才调用 reasoner 改写工作记忆。[这一受限接口](https://arxiv.org/html/2602.08382v1#S3)把静态存储和动态推理状态分开，也把筛选放在昂贵 candidate 生成之前；不是省掉全部扫描，每个块仍需 gate forward，压缩与 JIT、adapter 和存储 IO 各自付费。后续 bridge 实体可以让新块变得相关，却也暴露单向扫描的边界：早期被拒块不会因后来 working state 改变而自动重读，初期错误还可能在后续 gate 中自我强化。有限多跳 QA 支持带质量退步的成本取舍，不授 latent 保真或任意长 context 可靠；应保 source 块、encoder/adapter 与 gate 版本、scan 顺序、质量、预算和重新读取策略。压缩混淆实体、逆向依赖或阈值失准时回读 raw 块、重扫或保留无 gate 与原文本检索，派生 working memory 不能取得事实 authority。<!-- source-family:SF-2026-ARXIV-2602-08382 -->

任务条件压缩还可先把视觉历史分为检索与呈现两步：高召回描述提出query相关空间子集，再在该子集中合并近似信息并保留代表帧，让reader只消费有界证据。[STaR的受限机器人记忆](https://arxiv.org/html/2602.09255v1)支持这种职责拆分，不使caption或框中心成为真实空间状态，也不证明压缩前后回答等价。其信息瓶颈目标、JS合并代价与停止式的符号不一致，因此不采用精确停止配方或optimal guarantee；预探索/重建、检索、合并、模型与answer调用均需付费，局部API时延不是总memory生命周期成本。几何误差、遗漏证据或停止不可靠时应扩大子集、回读原帧或用静态raw/summary基线，不让压缩器自签可行动的世界事实。 <!-- source-family:SF-2026-ARXIV-2602-09255 -->

回读原帧还需要先找得到它：若写入时的caption漏记目标，只在文字top-k内做更强视觉验证，无法恢复从未进入候选集的观察。可让同一memory entry同时保留原图引用、时间与位姿，在语义召回不足时按相关地标或位置范围另提候选，再回原图核对；位置通路负责扩大支持，不负责宣布对象存在。[有限静态场景对照](https://arxiv.org/html/2509.20754v1#S3)支持这项读取分工，但LLM猜测的地标/半径不是定位真值，扩召回后若再次只按caption筛选，仍可能漏掉原目标；四帧合图也不等完整视频保真。应分别记录两条入口、候选与原观察身份，并独立核召回与最终回答，不把生成地图或拓扑最短路当成当前环境可走/安全的证明。采集与原图存储、双路索引/搜索、回图模型和多轮地图调用均计费；位置不可信或证据仍不足时，扩大原观察读取、重新观察或保留原检索/人工核验，不能以更高相似度补造历史事实。

<!-- source-family:SF-2025-ARXIV-2509-20754 -->

写时抽取的经济性还要与可缓存的完整历史比较，而不是默认长上下文每轮都付全价。对静态 history 的重复查询，派生 fact store 的成本近似为一次 extraction/embedding 加每轮 retrieval/read；完整历史则是一轮未缓存输入加后续 cached input 与输出。只有两条路径的累计成本交叉后，前置写入才真正摊薄，交点随缓存命中、模型/价格、查询数与历史更新频率变化。Raw history 路径没有 write-time 丢失，但仍受模型信息利用限制；fact extraction 省读成本，却可能删除未来问题所需的时间、共指或细节。<!-- source-family:arxiv:2603.04814v1 -->

假设同一批历史的抽取和建索引花 12 个单位，此后每问花 2；直接读原文首问花 8，命中缓存后每问花 3。问 `n` 次，两条路径分别花 `12+2n` 和 `8+3(n−1)`，到第七问才打平。若每五问就要换一批历史、两边都重建，第一条路径每五问花 22 个单位，第二条花 20 个，差额随批数累积。即使查询多到能摊薄成本，也须先验抽出的事实是否足以回答这批问题。

fact-memory 与 long-context 的受限比较在三个公开记忆任务中观察到这种质量/成本反转，但它使用不同 extractor 与同类 reader/judge，并按静态重复历史和既定输入缓存折扣推算交点；不能据此把结果唯一归因于 memory 架构，也不能把约十轮视作通用阈值。在线新事实、cache invalidation、写入更新、索引/存储、并发和尾延迟须另计；长 history 的实测 API 重试成本也不同于理论缓存模型。低查询频率、细节密集问题或缓存稳定时保留完整历史；高重复读取且抽取可追溯时可使用 fact store，必要时回读 raw episodes，而不以便宜替代事实保真。[实际比较与成本假设](https://arxiv.org/html/2603.04814v1)见 §3–4。

构造策略也可以在具体 query 出现前工作：让 builder 面对冻结语料创建、合并或删除派生文件，但保留不可删的 raw，由之后固定的 answerer 通过工具读取文件与原源。这样把一次性的语料组织成本摊给多次查询，代价是构造时不知道未来问题，可能提前损失桥接细节；它与下面逐 query 生成 memory 的读时路径不是同一接口。[受限 filesystem 策展实验](https://arxiv.org/html/2610.22273v1)用周期 probe 和 terminal outcome 训练 builder，主实验的费用系数实际为零，不能称已学会净降本或精确 dense-reward 等价；flatten 后质量相近而导航费用不同，也提醒结构与效用应分验。Builder、probe、compactor、文件读取和重建都计费，静态语料结果不保证在线更新、删除传播或规模迁移。查询分布漂移、引用失真或预算不合算时，保留原源、固定索引/摘要与 query-conditioned construction；派生文件系统仍不取得事实 authority。<!-- source-family:SF-2026-ARXIV-2610-22273 -->

若 constructor 本身要学习“当前任务该抽出什么记忆”，训练信号也要与读时用途对齐：保留可回指的原始轨迹，检索后按任务条件生成有界记忆，让冻结 executor 使用，再由任务 outcome 更新 curator，而不是只奖励写时摘要的相似度。这样把记忆**构造策略**与最终行动分开，却增加一次模型调用、检索召回瓶颈和 outcome 归因误差；旧的预计算摘要仍适用于重复查询或严格读时延迟。现有 JitMem 证据仅覆盖其 ALFWorld、WebShop 和 tau²-bench 的作者环境，不证明新任务、新模型或权限边界下的自动策展可靠。<!-- source-family:SF-2026-ARXIV-2609-27334 -->

读时构造的 guidance 也不必在用过后自动晋升为长期记忆：可以只保任务、执行轨迹和 outcome，按当前任务决定直接读案例或临时合成指导，执行后丢弃本次指导对象；如何选构造模式的反馈另存日志，不与指导正文混为一份权威。这样阻断的是同一抽象对象被直接复用，不是错误内容的所有传播——临时指导仍可能改写新轨迹，并经后续检索重新进入合成。[有限 persist/discard 对照](https://arxiv.org/html/2610.27406v1)支持这条保守分支，但历史曝光与后代 flag 的相关性不证明因果再生产或长期必然恶化，也不能宣布维护无效。它增加逐任务检索、合成、反馈日志与 raw 保留成本，并放弃复用已可靠知识的收益；低重复或指导难核验时可暂不持久化，重复查询、经独立验证且版本稳定的规则仍可走已有 admission/撤销路径，全部选择由真实任务与完整费用重验。<!-- source-family:SF-2026-ARXIV-2610-27406 -->

保存原始经验、再按任务构造 Context，仍不保证执行模型会使用它。一个更简单的训练分支先固定只读 trajectory bank，把与部署相同的检索结果放进训练 Context，只监督当前轨迹的 action tokens；bank 可以保存带结果标签的成功与失败示例，训练 target 却仍只来自成功轨迹。这把“有什么经验可读”和“actor 是否学会消费经验”分开，而不是让历史成功认证新动作。检索人口、格式、训练与消费者版本须一同保存；未在参数训练中出现的任务若已有匹配示范，也不能称为完全没有目标任务经验。<!-- source-family:SF-2026-ARXIV-2603-18272 -->

学习消费会增加训练 Context 和部署 memory 的耦合。[有限只读经验对照](https://arxiv.org/html/2603.18272v1#S4)在固定文本环境中观察到收益，也看到部分模型/任务退步，以及移除或错配经验后比普通 LoRA 更差；scripted expert 的失败不证明模型能可靠复用自己的错误。每步刷新还会替换原推理依据、清除 KV 并重编码，减少动作步数也不等总生成时间下降。轨迹收集、embedding/index、检索、训练和重新编码均付费；缺少匹配示范、记忆漂移或预算不足时，保留无该 bank 的 actor、静态读取或原始轨迹回读，不把这条消费训练分支当成自主持续写记忆的验证。

经验 bank 不必让所有抽象层在每一步承担同一种读取职责。可从同题成功/失败对照提出 concrete case、同题策略与跨题原则，先将较抽象层放入 initial Context，再按当前 query 检索少量具体案例；这把经验的抽象粒度与消费时点分开，而不是让层级越高的文本越可信。Actor 用同样的经验条件训练时，mask 外部文档或经验 tokens 的直接 loss，仍不能消除它们对后续 action forward 与梯度的影响。[HiExp 的受限训练](https://arxiv.org/html/2604.08124v1)仍依赖匹配 HEK 和 runtime 检索，E2/E3效果也不同，不能由训练后提升认证已经内化或可删除 bank。对照轨迹、反思、embedding/cluster、条件 tokens 和 rollout 全计费；静态经验与移动 policy 失配或质量回归时，保留原始支持轨迹、无经验 actor 与更简单只读 bank，重新验适用范围，不把新一轮成功直接写成可信规则。<!-- source-family:SF-2026-ARXIV-2604-08124 -->

当消费经验的 actor 本身也持续训练时，冻结执行器下学会的构造策略未必继续适用。一个受限双循环分支让 extractor 从已完成轨迹产生经验并保存其生成对，再把后续使用该经验的任务 outcome 回流给 extractor；同一 entry 被多条轨迹消费时聚合它们的回报，actor 则同时学习有经验与无经验两种条件。这样改变的是经验的生成—消费—训练接口，而不是让一次任务成功认证经验的因果贡献或事实真值。原始轨迹、entry 与合并 lineage、生成器和消费者版本应共同留存；actor、任务或 bank 更新后须重验适用性，固定摘要和冻结执行器仍适合稳定负载。<!-- source-family:SF-2026-ARXIV-2603-17621 -->

共同优化也增加滞后与归因压力：生成时的经验可能到较晚阶段才被取回，同一 entry 又可反复进入训练；有经验与无经验的 rollout 应分别评价，不用混合分数证明已经内化或依赖已消除。[有限作者对照](https://arxiv.org/html/2603.17621v1#S4)中静态 online extractor 可退步，自蒸馏后期也会崩溃，因此共同更新不是单调进步保证。后台 distillation 能减轻串行等待，却仍付 extractor 训练、检索、embedding、merge 与锁等待成本；平均 rollout 时长接近基线不证明全费用或尾时延不增。质量、版本适配或预算失配时，应保留原轨迹与无该经验的基础 actor、冻结 bank 或重新核验，而不让 learned experience 取得事实或执行权限。

经验库随policy共同更新时，还要分开“这条skill当前有帮助”和“模型不读它也能完成任务”。可在同task、同policy的group中随机保留或拿掉候选skill，累计带时间衰减的差额及无该skill的成功，再用足够证据区分有害删除、已不再依赖的退休与仍需外置的脚手架。[TrackRL的有限分支](https://arxiv.org/html/2610.25126v1#S2)将这份状态用于库生命周期，而不把共同检索的一次成功平均批准给所有skill。选择人口、后续检索、模型变化与重复检验会限制估计，control成功也不证明完整能力已进入参数；软capacity可暂时超额，容量驱逐不等于已证有害。反思、随机化机会、检索/embedding、policy训练及有/无skill回归全计费；证据稀疏、policy漂移或错删风险高时保留原轨迹、冻结bank、显式容量规则与重新准入，不让高utility取得事实或执行权限。<!-- source-family:SF-2026-ARXIV-2610-25126 -->

维护库的反馈本身偏了时，增加probe未必恢复该退休接口。若真实通过率为p，固定二元judge的误放率为a、误拒率为b，观测pass均值是a+(1−a−b)p；误放可把本应跨过retirement阈值的均值抬回保留侧，更多独立样本只减方差、不消这个偏移。[受限curator审计](https://arxiv.org/html/2607.07436v1#S3)因此分别检查库中缺陷、贡献退休与最终任务分，不由aggregate稳定断言维护仍有效；容量驱逐也不是按贡献成功退休。这个均值/渐近条件不表示有限样本绝不退休，对称噪声同样要核真实margin；外源注入错率与真实judge又不是同一人口。格式QC只约束citation纪律，缺陷审计flag与score须分报，三seed小eval未检出收益也不等收益为零。全部judge校准、probe/人工审计、维护与独立任务回归计费；错率、检索人口或policy漂移时重新核阈值与反馈，保原轨迹、冻结bank或显式容量规则，不用一次audit或更大样本批准任意自适应闭环安全及全局质量floor。<!-- source-family:SF-2026-ARXIV-2607-07436 -->

当前 query 之外，还可能改变的是消费记忆的模型。同一 backbone 长期读写时，固定摘要与提示格式最容易维护；换成异构模型池后，原模型写出的有效记录未必能被新模型同样利用。一个受限适配分支将两个位置分开条件化：writer 根据本步的 source-model profile，把 observation/action 形成可存储 entry；reader 根据当前 target-model profile 与 observation，从 bank 构造 prompt-ready context。二者不是先后可互换的 summarizer，模型 profile 也不是事实 authority；原始记录、来源与适用条件仍须保留，适配器只能改变呈现。

这种分责减少固定读写接口对单一模型的耦合，却新增两套适配器、profile 维护、训练调用和错误继承成本。联合训练可用 terminal outcome 相对固定 memory baseline 的增量筛选轨迹，优先采样增益较低的模型组合；这只是有界 curriculum，不实现所有组合的最坏情况保证。[受限跨模型实验](https://arxiv.org/html/2606.07711v1)中，移除 reader 在部分任务仍有竞争力，过强的采样偏置也会降低收益；writer 误存或 reader 丢掉桥接信息仍可能破坏推理。模型池、任务或 profile 漂移时应重新验证读写两侧，不能凭已见模型上的收益自动晋升；固定模型、重复查询与严格读时延迟下，原有摘要/直接读取仍合理。<!-- source-family:SF-2026-ARXIV-2606-07711 -->

改变记忆构造的数据来源，还可以把同一任务上不同模型的轨迹放在一起比较，而不只适配一个模型写出的摘要。一个受限分支把轨迹差异提炼成带触发条件的“应遵守什么、应避免什么”约束，存入共享 bank；消费时先按任务类别筛选，再取少量相似经验。这使共享对象从某个模型的具体解法变成候选推理指导，却不保证抽象规则已消去模型偏差，类别相同也不是适用或正确性的证书。原轨迹、判定来源、构造模型、分类与消费者版本仍须可追溯，派生规则不取得事实或执行权限。<!-- source-family:SF-2026-ARXIV-2603-23234 -->

对比的前提仍需单独验收：按弱模型是否答对选择轨迹，并不保证另一条一定错，也不保证弱模型答错时强模型正确；摘要器可能把共同错误误写成规则。有限跨模型实验和较少平均推理轮次不能证明任意任务迁移、净节费或无偏，过多检索还会引入噪声。任务分类、约束适用条件与独立结果验证要分开，数据划分和原文指标身份未闭时不采用更强保证；双轨迹生成、强模型摘要、分类、检索、Context 与工具验证均计费。规则冲突、错类或来源不可信时回读原经验、扩大无类别检索，或保留专属摘要、固定提示和无该记忆的基线，不让共享 bank 自签推理可靠。

Query-local construction 还可以把一组实体及其派生关系描述组织成工作记忆，而不只输出一次性的摘要。此时实体集合是下一轮检索接口：local 路径从当前记忆与原图实体的邻域扩展，global 路径从原图中尚未被当前记忆覆盖的实体补查；仅更新描述可以保持实体锚点不变，merge 的实体并集则改变以后哪些来源处于两条路径的作用域。因而应同时保存 query、实体集合、原始 source 指针和更新版本；模型推断的关系、甚至为未知实体新增的图节点，都不能直接晋升为原始事实。关系描述越大或合并越多不等于支持越充分，还会增加 LLM/embedding 调用、图维护、错误合并与删除传播成本；有限检索 steps/chunks 不是整个构图—检索—回答生命周期的预算。锚点错误、遗漏桥接实体或 provenance 无法恢复时，应回读 raw chunks、扩大检索或保留原有独立记录；静态查询与低风险存储仍可使用简单 fact store，而不必引入这套迭代工作记忆。<!-- source-family:SF-2026-ARXIV-2512-23959 -->

Memory 的表示还必须与目标 reader 的消费接口兼容。为某个模型压缩出的 latent、summary 或 procedural state，可能依赖它的 tokenizer、提示约定、隐藏空间和工具协议；换 reader 后“内容仍在”并不等于新模型能可靠读取。可迁移的 memory artifact 应显式绑定 writer、目标 reader family、schema、生成策略与验证任务，迁移时先做兼容性测试，不兼容则回退到带 provenance 的原始 evidence。专用表示能降低 token 与检索成本，却以可移植性和升级成本为代价。<!-- semantic-body-binding:SF-2026-ARXIV-2608-17050 -->

### 写入时保留 lossless source，读取时再构造 derived memory

一条更结构化的实现是把 immutable episode 及其时间、来源和 interaction context 写入 append-only
store，再由 semantic graph 提取可撤销的 gist、entity 与 relation。Episode 拥有发生过什么，semantic
projection 只拥有派生索引；新证据可以增加或失效 graph edge，但不能重写原事件。它用图模式、投影误差
和合并冲突换跨 episode 的组合检索；证据稀疏、schema 不稳或短会话下，按时间追加原文仍更可靠。

现有工作主要是 architecture proposal、分析和 evaluation pathway，不证明这种 episodic-semantic graph
已经在生产长程记忆中优于受治理的 RAG。
<!-- source-family:SF-2026-ARXIV-2605-02106 -->

同一份原对话也可以用于核对新事件的记忆是否漏写。先按语义或消息上限把新事件分段，以新事件标题和叙述检回旧记忆，再让预测器用标题和检回结果提出它原本预期的内容；把这份预期与原对话对照，找值得补记的差额。[Nemori v1](https://arxiv.org/html/2508.03341v1#S3)在部分记忆问答对照中改善回答表现，不是盲预测，也不保证比直接读原文更好。预期和差额只是候选，写入仍要能回指源段；检索、比较、错误纠正和审计都计费，证据不足时保留原对话或明确未知。<!-- source-family:SF-2025-ARXIV-2508-03341 -->

写入即摘要能控制存储，却会在未来 query 尚未知时永久丢失细节。Lazy construction 把 source artifact 以 provenance/version 保留，query 到达后才选择、压缩或组合成工作 memory，并把 derived state 与 source revision 绑定。它用更多 backing-store 和 query latency 换可恢复性与 task-specific relevance。

读取旧成功轨迹时，还应先分离**内容选择**与**当前消费接口兼容**：检索到正确轨迹也可能含已过期action spelling。受限的deterministic adapter可以在冻结retrieval IDs、rank与source的前提下，按已验证的exact action map改写匹配项，未匹配项保持原文，再选择适合当前benchmark的呈现profile与token budget。Profile不是learned router，action normalization也不是事实修订，更不能把未知旧动作猜成当前可执行动作。

MATE的[§3–5/Table1–3](https://arxiv.org/html/2609.35808v1)显示，少量legacy-action改写已解释ALFWorld的大部分收益；normalized raw有时略胜结构化adapter，source-matched action sequence与condition/action/effect表示没有显著独立差异。新轨迹和planning任务中full source仍竞争力强或更好。因此应先做fixed-retrieval的格式、容量和表示因子对照，不以raw baseline失败就认定压缩/transition字段有效。它用schema维护、匹配遗漏与budget截断换兼容性；环境换版、映射不可靠或短源可直接读时，应回退原始source和当前工具schema重新验证。<!-- source-family:SF-2026-ARXIV-2609-35808 -->

旧 GUI 轨迹的复用还可能要求从跨轨迹模式构造局部补全模板，而不只是改写 action spelling：先把动作统一为 canonical verb 与 typed argument fields，在 intent subgroup 内提取 signature prototype，再把 URL、query、file path 等 literal 换成运行时参数；检索到部分匹配计划时，只实例化缺失的 plan units，并由当前 screen observation 验证执行。[IntentCUA 的参数化接口](https://arxiv.org/html/2602.17049v1)将 schema 与 representative traces 一起保存，换来参数和界面变化下的复用，也引入聚类错配、去除步骤后依赖丢失和 stale bindings。原文称 medoid，但 Eq6 在全部 predicate sequences 上优化，不能认证严格候选 medoid；encoder loss 记号也不支持直接照录完整训练 recipe。Binary user approval 只批准保存计划，不证明曾执行成功；286-task 有限组件对照不是完全 factorial，own-plan completion 也不等最终目标，pop-up 遮挡可误导 Critic。30小时 trace mining、表示训练、schema维护与当前检索/生成的成本都要记入生命周期；依赖、绑定或 screen state 不匹配时回退原始轨迹加逐步 observation/planning，不能让高相似度或高 support 自授执行权限。<!-- source-family:SF-2026-ARXIV-2602-17049 -->

延迟构造的selector也需要明确更换合同：若下游规则只读取yes/no决策与候选排序，可更换判定器而不调规则的前提是**决策和排序保持相同**。单纯任意单调calibration不够；以1/2为阈值时，映射还必须固定1/2。池大小、轮数和最终View budget限定的是model critical work，而不是历史检索复杂度；并行一轮judgment的latency也不等于其中所有判断的总成本。

Mnemon的[§3–7/Eq3](https://arxiv.org/html/2609.36059v1)说明应分别记sequential judgment waves、total judgments、全记录搜索和后台consolidation；其ECI只计假设的错误修复与answer context，排除read/write，不能代替总生命周期成本。较小View可能由更大范围扫描换来，且当前search延迟随history增长；受测benchmark都曾参与开发、每配置单次运行，与不同grader结果不可直接并为统一排行榜。判定器无法维持decision/rank、索引缺source或read budget失控时，回退已验证selector、普通raw retrieval或有明确fidelity边界的eager summary，而不是把bounded token context误称constant-time memory。<!-- source-family:SF-2026-ARXIV-2609-36059 -->

如果 source 敏感、保留昂贵或访问时延严格，eager summary 仍可能更合适；但必须保留删改证据和明确 fidelity boundary。query-time constructor 只是 proposal，state owner 负责验证预算、权限与引用后提交，不得把派生摘要冒充原始事实。

<!-- source-family:SF-2026-ARXIV-2607-22690 -->

## Consolidation 与 Forgetting

读取解决本次“取什么”，consolidation 则改变以后“默认能取到什么”。可以把派生摘要理解为 materialized view：它由原始记录计算而来，支持集变化后需要失效、重算或降级。保留 archive 使压缩有回读退路，但 archive 也受授权、保留期和删除义务约束；“不可变”表示不静默篡改历史，不表示永远不得删除。

例如把“默认中文”和“本次邮件用英文”压成“中英文均可”，句子变短了，控制行为的条件也消失了。可以在切换前各问一次：重开本次邮件该用哪种语言？新开一份普通技术说明呢？两次都回答英文或都回答中文，就说明新摘要不足以单独承担这项选择。若只是给人看的目录，能引回两条原话就够了，不必让目录自己做决定。

长期 event log 会无限增长。Consolidation 将多个 episodes 转成较高层 summary 或 semantic fact：

```text
episodes
→ cluster / detect pattern
→ propose summary
→ validate
→ link to sources
→ retain or expire raw records by policy
```

### Compact Control State 与 Exact Evidence Archive

Running summary 用少量 tokens 保存进度，但会压平原始 tool result、identifier、code 与失败细节；full history
最忠实，却让 Context 与 Prefill 成本持续增长；semantic retrieval 能处理未知 query，但 exact identifier 可能
被相似度噪声淹没。一个互补设计是把 working state 和 evidence 分层：

```text
working Context
  compact summary + stable evidence references

evidence archive
  versioned full-fidelity tool outputs / traces / artifacts

explicit dereference
  reference -> authorized artifact -> reinject into Context
```

摘要的责任从“保存全部事实”缩小为 control state：当前目标、已完成步骤、未决问题和何时回读哪份 evidence。
Archive 保留原始内容，exact dereference 避免 fuzzy match，却把正确性转移到 reference authoring 和 lifecycle。
一个可用 reference 不能只是模型随意起的 key；至少要明确 namespace/tenant、immutable content digest 或
versioned pointer、creator、authorization、expiry/supersession、delete propagation、availability 与 recovery。
Mutable alias 若允许覆盖，旧 summary 可能在相同名字下读取到不同事实。

Write/read/timing 可以由 policy 学习，但 episode terminal reward 很难准确归因到某次 compression 或 dereference。
过早 archive 会丢失 working cues，过晚 archive 使 Context overflow；少读会遗忘关键 evidence，频繁回读又把
tokens 和 latency 加回来。理论上存在 bounded、decision-sufficient summary，不代表训练真的学到了它，也不
代表 archive growth 有界。评估应同时观察 summary sufficiency、reference validity、read/write precision、peak
working tokens、archive/storage/lookup cost、stale evidence 与 crash recovery。

这条路线不替代前一节的 semantic/hybrid retrieval：exact dereference 适合“写入时已经知道未来要引用哪份
artifact”，未知关联仍需要 search。短 trajectory 继续保留 full Context；可丢失细节的任务仍可用简单 summary；
高风险 evidence 则应由平台的 immutable artifact store 管理，而不是依赖模型可覆盖的内存字典。

保留raw archive后，回读也不必完全等待Agent主动提出引用：每次调用可以先放一条与query无关的紧凑时间线，再用剩余预算按相关性把记录就地升级为原文或逐字摘录。[一种受限renderer](https://arxiv.org/html/2610.33274v1)按能容纳的最高分辨率依次填充，让任务进度概览与精确事实回收分担不同义务；其消融中，前者主要支撑多步完成，后者主要减少重复步骤并恢复被明确点名的细节。它仍需写时记录和时间线合并，预算内选择不等全程零LLM；unit或piece恢复模式是预按任务类型选择，尚无可靠逐query自动规则。原文保留、索引、合并、render与全部读取计费，简单关键词检索在事实问答上已可相近且更便宜，多数主实验也非冻结设计后的独立验证。任务短或无法可靠分配时保留完整历史、简单时间线/检索与显式回读，不由更丰富的呈现自签事实完整或统一净收益。<!-- source-family:SF-2026-ARXIV-2610-33274 -->

长轨迹只压成一个 summary，容易把局部修复、父任务交付和历史成功混为一谈。一个派生 memory 分支把有序 action–observation 按连续子目标构成嵌套树，只在同 parent 内压缩重复 attempt 并保留 source；父节点用后续 recovery evidence 重审继承 issue，局部恢复不能自动关闭父任务。完成的历史分支压缩，未完成分支展开 obligation/evidence，关键构建动作保留以便 fresh 环境重做；这些是分析模型的有来源判断，不是 hidden verifier 真值或当前 filesystem 事实。

评价需固定同一 run0 信息源，将 post-hoc outcome 留给评价端，recipient 的 environment/context 重置后仅以 feedback 传递信息，再分开保留成功与修复失败。DENSE 的三重复 Terminal-Bench 对照支持这一有限 same-task retry 分支，不证明新任务泛化或层级单独因果；privileged VF 修复更多失败却丢更多历史成功，说明历史通过 receipt 不能代当前重建。run1 token 减少不等总 workflow 省，树分析/feedback/source run 与遗漏 unfinished calls 均另计；source 不可核或状态 scope 不明时回到 raw trace/独立交付 Gate，不让 memory 改变权限。 [必要机制与反证](https://arxiv.org/html/2609.21423v1)。<!-- source-family:SF-2026-ARXIV-2609-21423 -->

### Memory 粒度必须分层，不能用一个 Summary 同时承担证据与画像

单一 summary 易读且成本低，但会把原始经历、可独立核验事实与用户画像混为同一 authority。更稳健的 memory owner 分别持有 raw episode pointer、atomic fact/provenance 和可撤销 profile，读取时按任务组合；收益是可追溯与局部修复，代价是多级索引、一致性和隐私控制。低风险短会话仍可只保留 summary。<!-- source-family:SF-2026-ARXIV-2605-19952 --> exact-v1 §3–4 与 Appendix C.1 只支持作者的 tri-granularity 机制，不证明自动抽取事实必然正确。

画像的写入策略本身也可以由带逐turn参考的对话训练，而不只让冻结模型按提示更新：每轮消费前态与新交互，分别输出profile、personality与本轮判断，再以完整性、无额外捏造、信息保留和一致性的代理评价训练这份producer；当支持不足时，另学主动提问而非直接补全。[PersonalAgent的受限分支](https://arxiv.org/html/2512.15302v1#S3)改变的是如何产生和补齐派生状态，不把judge认可、短对话noise-retention或性格字段变成真实用户授权与终身偏好。逐turn参考、前后画像版本、原interaction和询问/回答应共同保存，随机对话留出也不能自动证明用户级或长期时间持出。训练SFT/RL、标签/judge、每轮更新与检索、主动问询及独立真实用户/旧偏好回归均付费；来源冲突、偏好漂移或质量费用不合时，冻结派生画像、回原文并明确询问，保no-memory基线，不由一致profile或更高推断分批准敏感信息永久写入与当前行动。
<!-- source-family:SF-2025-ARXIV-2512-15302 -->

检索信用和 exposure 统计的继承，还须追随压缩后仍保留的支持内容，而不只把旧计数加给新摘要。[MEMOIR 的受限分支](https://arxiv.org/html/2611.07631v1#S3)在 MERGE 前检查 answerability/co-citation，保留 raw 以便 rollback；changed 或 stale fact 的历史信用只折扣转移，judge certificate 仍不是完整保真证明。错误 confidence 可能被反复检索自强化，0/100 观测 merge loss 也不等普遍无损；1.42% active memory 不含原文归档，不能当总存储压缩率。合并判断、统计维护、archive 与回读/质量回归均付费；支持不合时拒绝合并或回 raw，不让继承信用批准事实正确。
<!-- source-family:SF-2026-ARXIV-2611-07631 -->

粒度分层还可由来源角色决定具体转换，而不让日志和对话都进入同一种摘要：一条[受限异构分支](https://arxiv.org/html/2511.13410v1)从时间日志的局部关系构造situation图，再归纳background；对话则先抽topic中的requirement/solution，再聚类归纳较高层principle。读取也须声明consumer：澄清需求只取相应requirement内容，提出方案才消费solution/偏好，不能因检索命中就把整个派生对象当当前用户意愿。局部关系窗口不保证长程事件连通，模型标出的caused-by不是因果事实，较高层principle也可能压掉例外或过时；外部只含dialogue的验证还改为逐session抽principle，不能当整套日志图已跨域成立。采用时应让两路产物保来源、时间/用户与构建版本及原文回读，分别验证近期事件、长期归纳和本次读取范围；这些是可信使用要求，不谎称原型已提供完整纠错/撤销事务。合成persona上的标签匹配和judge偏好只支持该人口，不能授权真实画像、满意度或当前行动。全部日志/对话制备、关系/摘要和聚类、embedding/检索、query总结、模型与人审/真实任务回归均付费；来源冲突、归纳或检索支持不足时，保raw history、简单分源摘要和澄清，不让长期画像覆盖用户当前明确反馈。
<!-- source-family:SF-2025-ARXIV-2511-13410 -->

同一interaction还可同时进入可更新画像与回原文索引，而不让画像成为读取旧事件的必经预筛。[一个受限并行分支](https://arxiv.org/html/2511.13593v1#S3)分别维护attribute/event画像、topic→interaction和clue→interaction映射：模型提出画像的Add/Ignore/Update并归纳重复属性，查询则并行取画像、话题与线索对应的原interaction，再汇合给reader。这样画像可保持紧凑，具体事件仍有不依赖新画像措辞的入口；画像更新应保原interaction与索引支持，汇合时区分派生属性和原述，并按来源去重，不把三路命中当三份独立证据。这些是采用时的谱系与一致性责任，不冒原型已实现原子更新、用户真值修复或完整删除传播；近邻连通不认证同义，稀有词也不保证相关，未披露的空集/零频处理不补成通用配方。有限离线QA与固定context组件对照支持局部信息取舍，却有任务反退、单次运行及外引baseline，读时短context/局部时延不抵扣抽取、Update、重复归纳、原文/索引存储和独立用户回归的全费。画像有争议、通路漏选或维护失配时，冻结派生更新，保原interaction的flat/hybrid或较宽回读、明确询问与no-memory基线，不由画像连贯批准真实人格、当前意愿或自主行动。
<!-- source-family:SF-2025-ARXIV-2511-13593 -->

Memory schema 也可以由重复 interaction 在写入前归纳，而不必固定一种 summary 或等 query 到来才构造：先收集候选 slot/extraction instructions，选择低重叠、互补的指令集合，再按它们把同一 evidence 写成多个可回指 projection，统一进入常规索引。它把部分 semantic disentanglement 成本移到写时，避免必须增加读时 router；embedding diversity 只是选择启发，不是语义正交、独立或事实正确性。同一 source span 的多份 projection 在覆盖统计与读取合并时仍应按 provenance 去重。

这条分支增加候选归纳、抽取与离线 consolidation 调用，并随 schema、用户与模型变化承担重建成本；相似度只提出可合并候选，时间冲突、具体细节与不可相互包含的事实不能因向量相近自动删除。受限同 query-budget 消融支持组织收益，却未匹配整个写读生命周期预算，部分能力和较大 backbone 的完整历史仍更强；低频写入、短会话或 schema 已稳定时，固定 summary/raw history 继续合理。抽取或合并无法回指原记录时保留原始 evidence 与旧索引，不把目标、情绪或偏好 projection 直接晋升为权威事实。 [必要机制与反证](https://arxiv.org/html/2609.21940v1)。<!-- source-family:SF-2026-ARXIV-2609-21940 -->

跨域抽象还可以反过来寻找“行为相似而表面语义不同”的记录，而不只合并近邻摘要。一条[受限双空间分支](https://arxiv.org/html/2606.09483v1#S2.SS3)先把各领域schema改写为行为描述，再分别编码行为描述与原schema；仅将行为相似度高、原文相似度低的跨域pair聚合，离线归纳更高层core，并回指成员及原事实。两空间来自不同输入，不是独立证据；pair的传递聚合和LLM归纳也不保证稳定偏好或真实人格。受限消融支持这种候选选择有局部价值，后续累加删除不能分别归因为独立组件贡献，阈值与暂态revision误判仍会退化。行为改写、全pair扫描、归纳和图维护均计费，无读时LLM不等免费或恒定latency；跨域支持、来源或质量失配时保within-domain schema、原episode和普通检索，不让抽象相似度自行修改用户事实、扩大披露或批准主动行动。<!-- source-family:SF-2026-ARXIV-2606-09483 -->

Derived experience 的支持集也可由 functional phase 控制，而不只按固定 transition 切片：当前 subtask 开始时预测 phase、objective 与 keywords，先硬过滤同 phase，再语义 Top1；局部 subtask 结束即抽取 guidance 并写入 bank，不必等整 issue 完成。这个周期把检索与写回责任绑定当前 phase，但四类 phase 是模型标签，不是执行正确性；同 backbone 的 judge/extractor 也不算独立事实核验。硬过滤会漏掉跨阶段解法，早期 memory 人口还有退步，不能从后期平均收益推无限增长定律。原 raw episode 保留 provenance，预测/判分/embedding/抽取/存储及检索计费，同 step cap 不等同总 API/token 预算；phase 失配或抽取污染时保留 global retrieval、完整 raw trace 与固定粒度。<!-- source-family:SF-2026-ARXIV-2602-21611 -->

可复用经验也可以存成“方向到方向”的执行统计，而不只按当前phase检索一条建议：global节点保存优化意图、local节点保存具体策略card，edge另存相邻方向转换在相似状态下的编译、正确性与收益反馈。读取时将历史方向到候选方向的edge分数按recency加权，留随机探索，再让模型只在所选方向的cards中提出下一次编辑。[HTAM的受限kernel对照](https://arxiv.org/html/2605.29734v1#S4)支持这种memory-as-decision-prior，不使摘要成为完整Markovstate，也不把pairwise edge压缩证明为全prefix充分统计或因果收益；初始先验与真实新执行必须分开，反馈只回写实际发生的转换。旧资产的任务交集、代码/设备/shape与验证器身份要保存，跨operator迁移仍可反退，有限test正确不等全部输入正确。建图、warmup、摘要、LLM选择/生成、所有编译与运行验证均付费，固定步数不等同API/token总预算；state、edge或质量失配时回原始trace、flat经验检索或无memory的受控搜索，不由更多历史success自行批准新kernel或长期知识。<!-- source-family:SF-2026-ARXIV-2605-29734 -->

偏好记忆还可选择协作分支：先把一位用户的隐式行为分解为带 interaction pointers 的 atomic interests，再把不同用户相近的 atoms 组织成 community，由 prototype 向相关成员传播协作信号。这不是把他人的原始记录当成当前用户的事实；atom、community link 与 prototype 都是带支持行为的派生偏好，各自会随兴趣和成员变化而失效。新兴趣形成新 atom，重复支持可触发 consolidation；读取时可以使用已维护结构，而不必在每次推理中再执行训练期 forward prediction 与 backward reflection。<!-- source-family:SF-2026-ARXIV-2601-16872 -->

这条替代分支增加相似度搜索、两跳图遍历、邻居更新及 prototype 维护成本，也可能把群体偏差传播给个体。共享 embedding 而非文本不等于已证明隐私；合并 content 后保留旧 community link 是否仍匹配，是原机制尚未验证的一致性边界，不能自行宣称已具可靠重划或原子更新。[STEAM 的受限验证](https://arxiv.org/html/2601.16872v1)只有 100-user、9 随机负样本的推荐切片，去掉社区协作模块在一项指标略优，不能授各组件普遍增益或真实偏好真值。支持行为不足、社区漂移或隔离要求不允许协作时，应保留个体 raw history/独立 atoms 与简单 summary，后面的 consolidation 仍需来源和更新规则，而不是让 prototype 覆盖证据。

派生层的触发还可以按语义重复次数分配，而不必等静默或每轮都建立新摘要：原始 turn 先带时间和来源入库、可被检索，达到相似支持阈值才建立新的 episode 并触发 semantic refinement；已有相似 episode 则可先合并本轮，仍可能每次调用模型。[受限 recurrence 分支](https://arxiv.org/html/2605.16045v1)因此不是“所有 LLM 工作都在次数门后”，也不是记得越多越可靠。一次关键事件虽留在 raw 层，却可能既未取得高层链接又落在 top-k 外；重复次数不决定事实真值、安全优先级或写权限。阈值有尖峰与局部退步，refinement 也不能保证恢复全部细节；应保存 raw 指针、合并版本与原子事实的资格。建设 token 按会话、读取 token 按问题时，要绑定实际查询次数再摊销，不能直接相加认证全流程省费。嵌入、合并、refinement、存储与读取均计费；低重复、罕见关键内容或阈值失配时，保留 raw 回读、固定摘要和更宽检索，不以未晋升为由丢弃证据或降低保护。<!-- source-family:SF-2026-ARXIV-2605-16045 -->

Consolidation的单元还可是一件带多论元的事件，而不把每个关系拆成孤立triple或把整个session压成一段：从原turns提出自足的EDU，保参与者、动作、地点/时间及支持turn，再用事件论元建立可检索关联；长助手块可另以摘要作索引、命中后回读完整块。[Event-centric Memory的有限对照](https://arxiv.org/html/2511.17208v1#S3)中，简单EDU检索/filter在部分切片不弱于图传播，偏好与风格又可能被事件抽取丢掉，因此图更复杂不等记得更全。时间补全、实体归一和“synonym”边仍是模型派生，不取得原话或事实权限；应保原turn、speaker、时间来源、抽取版本及摘要到原块指针。全部抽取/编码、filter/可选传播、驻留和QA回归均付费；事件归属、态度细节或净预算不足时，回读原记录、保简单flat/typed检索与明确Unknown，不由non-compressive名称或较高judge分批准无损长期记忆。

<!-- source-family:SF-2025-ARXIV-2511-17208 -->

长推理轨迹的 consolidation 还须区分子问题是否已经解决。一个受限分支保留推断的依赖图：只有属于同一已解决子问题的连续轨迹才被 Fold 成较紧凑节点；失败、过时或无关片段则可经 Flush 转为保留结构关系的紧凑历史，不假定它们已经解决。Flush 在这里不是原始记录的删除，更不等于下文 retention policy。Copilot 提出的依赖与解决状态仍是模型判断，不能把图或摘要晋升为真实因果与事实；需要保留 source pointer、状态身份和可回读原轨迹作为工程退路。<!-- source-family:SF-2026-ARXIV-2601-08079 -->

[MemoBrain 的局部对照](https://arxiv.org/html/2601.08079v1)支持将这两种操作与普通裁剪分开，但小于16k的记忆预算可退步，某些任务工具调用增加，较大却未训练的 copilot 还会误操作。Copilot 训练、依赖维护与在线管理不是免费：异步构造只有能被推理时间遮住时才不增加等待，过长历史会增大管理时延；推理 Agent 提前结束、没有触发管理时也无收益。短轨迹、依赖判断不可靠或成本无法摊薄时，保留完整历史、固定摘要和简单窗口选择，而不由新图结构授予普遍更省调用或可靠长期记忆。

资源受限且交互延迟敏感时，consolidation 还可以按会话是否活跃分期：active path 只做有界检索、组装上下文并保存本轮 raw query-response；连续静默超过阈值后，inactive path 再分块提取 session memories/profile、跨块合并并与旧记录整合。这个触发条件改变的是维护发生的时间，不是事实 authority；静默不证明用户任务已经完成，profile 与摘要也仍是可撤销的模型推断。它把更重的抽取/合并从响应路径移开，却让下一次读取面对尚未维护的新记录与可能过期的摘要。<!-- source-family:SF-2026-ARXIV-2601-08128 -->

[端侧 companion 的受限验证](https://arxiv.org/html/2601.08128v1)使用 Jetson 8GB、同一 Qwen2.5-7B int4 模型完成两期，不能据此承诺维护在用户返回前结束或可无损抢占。QA/画像来自合成用户与模型 judge，固定检索在 inferred questions 上反而退步；较长 raw-context 基线运行于 A100，并非相同 edge 预算。动态 prefix 会破坏缓存，抽取、合并与状态驻留同样付费。因而 stale-read 策略、返回时的抢占/读写协调与失败恢复是工程上仍须验收的要求，不是作者已验证能力；短会话、空闲期不足或抽取质量不可靠时，保留 raw history、简单窗口和同步小幅维护，不由静默阈值授权摘要覆盖原始证据。

延迟维护还可以在 checkpoint 时决定事件怎样分组，而不只等静默后生成一份 session summary。活动期先把原始交互追加到有界 event buffer；会话结束、暂停或 buffer 溢出时，再用语义判断提出 topic 边界，将片段保存为可检索摘要和原文，并把归档 event 与 topic 节点交叉关联。这样把快速 append、较慢的切片/索引维护和读时回原轨迹分开；语义阈值在实现中只是模型判断的严格度，不是每轮精确测量图距离。模型提出的支持、冲突或因果边及 confidence 也只是派生关联，不能认证关系真值，跨链条保存不自动提供数据库的原子性或故障恢复。<!-- source-family:SF-2026-ARXIV-2604-12285 -->

[GAM 的有限文本对照](https://arxiv.org/html/2604.12285v1#S3)使用2048-token buffer、先选 topic 再扩邻居/回读 event；它支持在该 workload 下组织与维护时点的取舍，不证明 query 小就能无限增长记忆。其渐增 session 对照中，查询 tokens 与平均时延增长较缓，F1 却从 .65 降到 .48；部分 temporal 切片也不胜原文检索。语义抽取、embedding、关系判断、图更新与 archive 存储应另计，不能用 query-only 费用吞掉 maintenance。边界误判、索引陈旧或关系证据不足时，回读带身份的原始 event，保留简单窗口/固定 summary 和现有写入 Gate；checkpoint 只提出新的组织版本，不授权删除原证据或提交事实。

### Temporal Index 可以把生成式整理移出 Write Critical Path

每次写入都让模型重写完整 summary，适合小 memory，却让 freshness latency 随历史增长，并让一次生成错误覆盖大量状态。分层时间索引可以先以低成本 append immutable episode，在后台按时间层级聚合索引；读取根据时间范围和查询只展开必要节点。

这把写路径从 state-dependent generation 变为数据管理问题，却引入 compaction、层级选择、stale summary 和查询放大。Index 只拥有定位，不拥有事实真值；高风险回答仍需回到原 episode/provenance。会话短或写入稀少时，直接 summary 更简单；层级方案的作者 latency/quality 结果不能外推任意 memory workload。

<!-- source-family:SF-2026-ARXIV-2605-23986 -->

### 遗忘既是容量选择，也是生命周期义务

把冷记录移出默认读取范围，与因用户删除而清除记录，不能混为同一个 eviction。前者可以保留恢复窗口，后者还须追踪派生副本；两者都应记录原因，避免以后把“未召回”误判成“已经删干净”。

遗忘也不应等价于立即删除。长期状态可先从 active 降为 dormant，再按保留策略进入 retired；每次转换保留原因、依赖与可逆窗口，使错误遗忘能恢复，同时让默认检索不再消费陈旧内容。它用额外索引、存储和治理换可审计性；法定删除、已证实污染或密钥撤销仍需不可逆清理，短会话则不必支付多阶段生命周期成本。<!-- semantic-body-binding:SF-2026-ARXIV-2608-18177 -->

压缩会损失细节，所以 summary 应能追溯 source episodes。Forgetting 不是失败，而是必要能力：

- TTL/retention 到期；
- user deletion；
- 事实被更新/superseded；
- sensitivity 超出用途；
- low-value state 淘汰。

删除要追到索引向量、缓存、摘要和备份恢复流程。假设活动库已经清掉某条记录，昨天的快照却仍包含它。若恢复后先开放查询再补删，用户仍有机会读到旧值。可以在隔离区恢复，按恢复点以后的删除记录重新清理并检查派生副本，再开放读取。只验证原键查不到，既没有测试语义检索和旧缓存，也不能证明备份介质已清除。无法满足要求时，应阻止该副本重新提供服务。

语义 Memory 还存在一个不能靠“再调 threshold”消失的容量边界。在有限维、局部连续的表示空间中，让相近输入
更容易互相召回可以提高类比与鲁棒性，却也扩大彼此影响的邻域；随着写入密度上升，interference 和 false recall
会同步增加。把所有 state 都做成更平滑的 semantic kernel，不能同时获得无限容量、完美可分性与零遗忘：

```text
exact key / namespace archive
→ semantic neighborhood for flexible recall
→ growing overlap and interference
→ consolidation, expiry or capacity expansion
→ evidence verification before commitment
```

因此 forgetting 不只是实现缺陷，也是 representation、capacity 与 continuity 的 trade-off。Memory owner 应把 exact
identity/provenance archive 与 semantic index 分层：前者服务身份关键事实和审计，后者承担近似发现；召回结果在
进入行动或事实提交前仍需 verification。增加维度、分区或 expert pool 可以推迟冲突，却会增加路由、迁移与一致性
成本，并不会让局部连续表示获得无界可分性。该定理只覆盖作者定义的 continuous kernel-threshold memory
类，不能否定 symbolic key、显式 ACL/provenance 或 exact/semantic hybrid；这些正是旧方案继续成立的边界。
<!-- source-family:SF-2026-ARXIV-2603-27116 -->

### 连续 Consolidation 必须保留可回放的 Episodic Evidence

把每批轨迹持续改写成一份紧凑“经验手册”，在存储和检索预算有限时很合理；但后一次摘要会把前一次摘要当输入，小的归类和抽象错误因此会递归放大，最终让更多经验产生更差的 Memory。更稳健的 owner 划分是：episodic store 保存不可变原始轨迹与 provenance，consolidator 只提出带支持集和适用条件的派生规则，promotion gate 用旧任务与反例回放后再提交。派生规则可以退休或重建，不能反向覆盖其证据。

这种路径用额外存储、回放和版本治理换可纠错性，也不能消除轨迹本身错误。经验稀少、任务稳定或无需跨会话复用时，简单 episodic retrieval 仍更合适；无法定位支持 episode 或回归变差时，应撤回 abstraction 而不是继续重写。exact-v1 的 agent benchmark 与 ARC-AGI Stream 只揭示所测 consolidation loop 的退化，不证明所有文本 Memory 都会随更新必然恶化。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12978 -->

即使归并不丢信息，也可能恰好把选样时的偏差保留下来。试想同一道题有两份都答对的轨迹，写入前的评分器总选更长的那一份。后来读者见到的是“成功回答往往很长”，却看不到落选的短答。只拿摘要对照入库原文，发现不了这一层筛选。

[一项评分偏差实验](https://arxiv.org/html/2606.23195v1#S4)用 DeepSeek-Chat 做 20 道开放问答，每题生成四个候选，分别按带偏和对照评分择优建库。让后续助手从不同库取用，比较产出轨迹的评分分布。长度偏差下，按作者设定无损合并时，两分布的距离为 13.18，换成模型归并后是 2.03。差距缩小不等于答案更好，更不能推成“摘要总能去偏”：换成偏爱权威措辞时，表 1 的探索性单次结果与[附录 A.6](https://arxiv.org/html/2606.23195v1#A1)的多次实验不一致。后者分别在标准合成任务和另一组带机构或期刊引文的事实题上测试，不能把差异只归因于随机种子。要区分选样和归并，先换评分器固定归并，再固定入库内容换归并器，并用独立任务检查实际影响。

持久化前比较旧新候选也可按变化触发，而不每次做全回放：将文本 memory 更新方向同历史 EMA 的 cos 比较，变化异常时才用 coverage、boundary correctness-flip 和 fresh 任务选择集比较旧新 memory。[受限外部记忆对照](https://arxiv.org/html/2606.31121v1)未触发时直接接纳，不是每次写入验收；coverage 仍聚类全历史，同 LLM 构造/评分的小集合不等独立无偏验收，fresh 移除后的退化只支持避免闭环的局部价值。零向量 cos/tie 未闭不补 recipe；六 dataset/两模型/冻结底座不授参数与 skill 联合晋升。历史向量、刷新/生成/比较与全新旧任务回归均计费；触发失准、支持漂移或质量退时，保留旧版本、原始 episodic evidence 及更广回放，不以小集合宣全生命周期常量成本。<!-- source-family:SF-2026-ARXIV-2606-31121 -->

### Always-on Consolidation 必须暴露路径依赖和价值缺口

流式事件若只在查询时检索，系统无法主动形成跨事件的概念和意图；分层 folding 可以依次保留 episodic trace、合并重复模式并生成更高层 intent，使长期 Memory 从被动仓库演进为持续派生结构。但每次 fold 都依赖已有图，输入顺序和早期错误会改变后续 state；因此 graph builder 只能提交可追溯的 derived node，并保存支持事件、fold revision、冲突和 raw fallback，不能把压缩率或“主动性”分数当成事实正确性。

持续折叠减少默认检索负担，却增加 path dependence、误归因、过早目标化和后台计算；缺少价值估计与抑制控制时，高层 intent 也不代表值得执行。短会话、隐私敏感或无法回放事件时，应保留按需检索或人工确认。exact-v1 的指标只支持作者系统在其评测中的行为，不证明生物类比、长期稳定性或真实用户意图推断成立。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-13438 -->

### 并行经验汇总需要 Bounded Fan-in 与 Context Version

Sequential generate→reflect→update 容易形成单点瓶颈；让多个 workers 读取同一 context version 并行产生
trajectory/reflection，再做分层 reduce，可以增加 exposure 并控制 aggregator context。Worker 只拥有局部证据，
curator 才能提交下一版 control memory；每个 merge 必须保留 parent version、accepted/rejected evidence 与
conflict reason。

它新增 curator cost、provenance depth、同源 error amplification 与 stale-worker contribution。任务强依赖前一步
更新、并行样本少或 merge verifier 不可靠时，sequential update 仍然更稳健。Combee 的作者实验支持 bounded
fan-in 是一种可行路径，不等同 gradient aggregation，也不能证明并行数越多越好。

### Memory Object 与呈现给 Reader 的 Artifact 不是同一身份

同一段 memory history 经过不同 rendering 后，reader 或 evaluator 可能得到显著不同的结论。这意味着存储正确性不能替代消费端正确性：系统还要版本化 projection、排序、截断、引用和提示包装，并在评测中固定 reader-facing artifact。否则分数变化无法区分是记忆内容改变，还是呈现路径改变；更丰富的 rendering 也可能增加泄露与过度使用。
<!-- source-family: arxiv:2608.23568v1; semantic-body-binding: memory-rendering-evaluation-identity -->

递归维护的状态还要与“从完整档案挑一小段给reader”分开：前者每次event都须执行定义明确的transition，后者仍依赖隐藏的完整store。一个[受限状态过滤分析](https://arxiv.org/html/2611.02361v1#S2)把LLM解析事件、确定规则更新与reader解码分别评价；其检索下界只约束不看顺序的等变选择、特定query分离与IID干扰/固定保留预算，不能推出recency、依赖检索或所有RAG必失败。真实boundedstore淘汰高rank否定状态后，后来的低rankgrant可能被错误放行，所以可渲染、能读短state与状态语义安全仍是三项条件；这些rank/lease规则只是合成任务的policy，不是现实授权规范。原full-log资格门未过后更改state-reader口径，长链第二seed未达预注册margin；已知query和policy时，dependency-cone读取完整archive还能匹配或超过filter，不能归因为写时state普遍更强。短readout节省须连同逐event解析、transition核验、持久state或完整archive及全部写读回归计费，单次query也可能直接读log更便宜；仅缩短readtime投影不能证明存储真有界。Schema含糊、reader/renderer失配或容量不足时，保留原事件、依赖闭包检索与明确Unknown/外部授权检查，不让有损派生state取得真实allow权。<!-- source-family:SF-2026-ARXIV-2611-02361 -->

### 压缩后的 Epistemic Stance 必须是可校验字段

压缩器保存 claim 文本，却可能把“已验证”“推测”“存在冲突”和“未知”压成同样肯定的句式。更可靠的 memory schema 将 epistemic status 与 claim、source revision、验证时间和适用范围分别保存；消费者只能把它当作派生状态，原始 provenance 与当前 evidence 仍拥有事实 authority。这样能降低多轮压缩造成的语气漂移，但增加 schema、校准与迁移成本；字段缺失、过期或与来源冲突时，应回读证据或标记未知，不能从摘要措辞补造确定性。

<!-- source-family: arxiv:2608.06953v1; daily-trace: papers/2026/08/10/README.md; semantic-body-binding: compressed-memory-explicit-epistemic-status -->

### Terminal Memory 是需要独立验收的 Artifact

工作记忆在 trajectory 末端被压缩为可持久化对象时，应同时通过 sufficiency 与 claim grounding 两个 gate：前者检查是否保留继续任务所需状态，后者检查每个事实是否能回到 observation。只测最终答案会掩盖记忆碰巧正确或不可复查；保存更多原文可提高可追溯性，却会增加隐私与上下文成本，因此要保留按需展开路径。
<!-- source-family: arxiv:2608.25618v1; semantic-body-binding: terminal-memory-sufficiency-grounding-gates -->

#### 从不可逆 Summary 到可切换的 Raw / Summary Visibility

固定 summary 能持续缩短 Context，却在信息被判为“不重要”后失去 backtracking 能力。更可逆的结构让每个
logical step 同时拥有 raw artifact、summary、stable step ID 与 visibility state；normal path 读取 summary，
遇到矛盾、低置信或新 query 时按 provenance 展开 raw evidence：

```text
raw step + derived summary
→ compact visible working set
→ uncertainty / dependency trigger
→ selective expansion
→ recompute or repair summary
```

它把 compression 从一次文本改写变成 memory-management policy，也新增 archive storage、summary generation、
Prefill replay、ACL/delete propagation 与 expansion thrashing。短轨迹、不可保留 raw data 或 summary 已经足够
可靠时，不可逆压缩仍可能更便宜。LightThinker++ 的作者结果只支持其模型与 harness 下的受限分支，不证明
summary token 具有通用语义或系统能可靠识别何时展开。

### 长轨迹压缩应先 Shadow，再 Commit

同步压缩整段历史的做法在轨迹短、延迟宽松时容易保持一致；长时 Agent 中，它会阻塞当前行动，并可能把一次有损摘要立即升级成唯一状态。更稳健的路径是让旧轨迹继续服务当前动作，在 shadow path 生成 compacted state，再用未来动作的 counterfactual probe 检查关键信息是否仍可恢复；只有通过后才原子切换，失败时保留旧状态。

这种 Propose–Probe–Commit 增加双份状态、探测预算和提交协调，也不能证明 probe 覆盖了所有未来用途。上下文很短、原文可廉价重读或风险很低时，直接压缩仍更简单；probe 不完备或 lineage 不清时，应缩小摘要适用范围或继续引用原轨迹，而不是把压缩记录冒充无损 memory。exact-v1 证据只支持披露的长轨迹任务和压缩评测。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08580 -->

#### Derived Preference 与 Multimodal Tier 都是 Materialized View

长 purchase/history 或多模态资产反复被查询时，可将 raw source 变成 query-independent preference profile、
MAU metadata、dense/sparse/graph index，再按下游 query 逐层展开。这能 amortize 重复读取，却引入 stale
preference、同一 reranker 既训练又评估的 leakage，以及 novelty filter 误删不可恢复证据。Raw asset 必须保持
authoritative，derived view 需要 source/timestamp/model/policy lineage、correction/delete 与 rebuild path。

MemRerank 与 Omni-SimpleMem 分别为 preference view 和 multimodal tier 提供受限案例；它们不证明特定 profile、
CLIP threshold、graph schema 或 benchmark prompt 可跨用户和数据集迁移。

派生偏好还可能把历史选择偏差带入多个下游消费者：历史记录先生成用户画像，画像再改写检索query、改变候选集合或指导reranking，即使最终提示不含显式敏感词，也可能沿职业和经历等proxy继续影响曝光。[受限招聘模拟](https://arxiv.org/html/2512.16532v1#S3)分别比较这些插入位置、平衡候选及去性别信息，支持检查整条读路径，而不把“清洗了画像”当成所有阶段无偏。这里是固定历史上的跨pipeline阶段，不是多turn在线记忆反馈；合成招聘者的偏置历史、BiasInBios候选、模型生成画像/职位和reranker共同限定人口，排名曝光不等真实录用，旧shortlist相似度与职业语义匹配也不是独立能力或公平真值。应保存历史/画像版本、query、候选与rank及各阶段可见字段，对照曝光、任务效用和替代偏差，不由总体均值掩盖人群反向变化。全部历史制备、摘要/query、embedding/检索/重排、平衡与独立公平/效用核验都计费；proxy、人口或真实任务支持不足时，保受审静态profile、无该记忆的检索与人工决定，不让语义相似、删去性别或较高一致性为画像签发事实权威和决策许可。<!-- source-family:SF-2025-ARXIV-2512-16532 -->

多模态记忆的粒度还可在写入前按一次外部注意线索分配，而不只把全图统一编码成一个条目：以注视点和视野比例提出局部框，再由视觉语言模型读全图扩成包含相关对象的上下文框；局部/上下文crop生成较细描述，背景保较短摘要，并可另存高分辨率上下文crop和低质全图。[Gaze Archive的受限分支](https://arxiv.org/html/2511.16214v1#S4)把这些文本、时间/位置与可选图像交给检索，命中后再让reader结合对应图像回答。它改变的是同一源图内部的编码粒度与回读资产，不是注视直接成为事实或授权，也不是语义扩框必然找到真实意图；最大句数与相同gamma不等相同bytes或完整生命周期预算。

这条空间分层适合记忆目标较明确且注视/图像对齐可信的场景，却会优先丢掉当时未被看重、未来可能需要的细节。原量化集的模拟gaze位于答案框内，用户实验也先给问题；它们不证明无提示未来query同样可答，focal与语义扩框的差额亦未显著，部分文本配置还会反退。保留crop/全图能提高可恢复信息，却另付图像存储和视觉读取费；背景/时间位置辅助检索也须核真实query是否有相应线索，不由预筛后的top-k签全库完整召回。注视/相机采集、扩框和分层LVLM编码、所有embedding/索引、图片压缩/存储、检索/回答及独立内容核验均计费，短trigger计时不是全链SLO。线索失配、细节丢失或隐私用途不允许时，回到经授权的原图/较宽crop、普通全图描述和Unknown；这些是采用时应保的退路，不冒原型已实现无损、自动隐私删改或长期记忆增强。<!-- source-family:SF-2025-ARXIV-2511-16214 -->

#### Logical Memory Identity 与 Physical Locality 必须分层

短 history、规模较小或 access pattern 不稳定时，full Context、固定 segment summary 或普通 KV/object store
最容易验证。随着同一组 memories 被反复共同读取，独立压缩每个固定 segment 会丢掉跨 chunk 关系；只优化
semantic retrieval 又可能让共同访问的 objects 在物理存储上高度分散。可将语义构造与物理放置形成两层：

```text
bounded source chunk + provenance
→ reconcile against a small related set
→ commit a stable logical memory revision
→ observe co-access evidence
→ out-of-place physical relocation / compaction
→ garbage-collect superseded physical copies
```

Logical memory unit 拥有 identity、source、authorization、revision 与 deletion；reconciliation policy 只拥有
derived cross-chunk update；storage manager 拥有 placement、relocation 与 GC。物理移动不能创建第二份语义真值，
也不能静默改变 ACL 或删除状态。它用更好的 locality 和较小的重复读取，换来 write/space amplification、stale
copies、GC pause、crash recovery 与 delete propagation；访问模式漂移时，旧 colocated layout 还可能反而变差。

现有 v1 证据只支持四个作者 benchmark 下“bounded reconciliation + locality-aware placement”的可行性；当时
实现未公开，hardware/model contract 也不完整，且没有验证 crash consistency、privacy、authorization preservation
或生产多租户。长期结论是两层 owner contract，不是特定 chunk threshold、吞吐 headline 或存储方案。

视觉压缩还提供一种异构分支：把 rich-text layout 确定性渲染为 image，让 VLM 在固定 visual-token budget
下读取。若只保存图像，正确性便转移给 renderer、OCR/VLM 和 layout policy；模糊或下采样会损失可读细节，
逐字段 provenance、局部更新、删除与精确回读也更难保证。此时它适合容许感知误差、以概览为主的
working memory，不能替代 typed control state 或 exact evidence archive。

另一种分层路径同时保留不可变原文片段、图像与两者的索引：视觉模型只提出 `(image, segment)` 位置，
memory owner 再按该索引从原文日志确定性取回文字；命中低清图时也可从原日志重新渲染高清图。这使
“定位可能出错”与“选中后能否精确回读”成为两个独立的验收项，而不是把图像当作证据真值。
原文日志必须拥有 source revision、授权与删除状态，索引和图像随其版本更新；确定性回读不能证明
片段选对、回答正确，也不能消除视觉定位的漏召回。相比纯文本检索，它可能节省送入主 Agent 的文本
token，却增加渲染、视觉检索器训练与驻留、磁盘及检索延迟；文本检索、摘要和直接按原文读取仍是
低延迟、低存储或严格取证负载的合理选择。现有受限 Agent 实验只支持这种责任分离的可行性，
不支持无限历史可扫或端到端成本必然更低。<!-- source-family:SF-2026-ARXIV-2604-26622 -->

派生视觉记忆还可以外化当前的场景解释，而不是只把原文确定性渲染为图像：按说话者视角维护逐场景示意图，以新建、续写或跳过决定更新范围，并把否定、不确定性与跨场景关系留在文字元数据和显式链接中。可描绘的空间状态与难以描绘的命题因此承担不同职责；但生成图不是新环境观察，候选图的自验证也可能与生成器共享误解，不能取代原对话证据。

这种分工改变了检索的失效面：局部图像忠实，仍可能只取回起点场景而遗漏后续关系；跳过一句否定也可能留下错误状态。[受限对话实验](https://arxiv.org/html/2604.21144v1)中，图像、文字与混合表示各有胜负，且视觉与文字检索配置并非纯模态单变量对照，不能推出图像记忆普遍更准或更便宜。生成多候选、验证、视觉索引与读取的成本，应与关系链接完整性、原文回查和文字回退一起验收。<!-- source-family:SF-2026-ARXIV-2604-21144 -->

### 长期视觉流需要把 Entity Identity 从 Perception 中分离

短视频可以按 frame/clip 保存 feature 或 summary，因为查询窗口有限、对象重现较少；持续摄像流中，同一人或
物体跨时段出现，frame-centric history 无法决定两次 observation 是否属于同一 entity。把所有历史交给 VLM
最忠实，却让 token、延迟与隐私面随时间增长。更清楚的 owner split 是：

```text
stream / segment perception proposes observations
→ entity resolver commits identity-critical fields
→ episodic store preserves time-bound evidence
→ consolidator proposes Add / Update / Delete semantic facts
→ asynchronous enrichment reconciles against the committed identity
→ retriever reads; rule resolver owns notification and cooldown
```

Perception model 不能自行成为 identity authority，retriever 也不能因读取 derived fact 就获得写权限。低延迟路径
可以同步提交 identity-critical state，再异步补 enrichment；这样避免慢模型阻塞流，却新增 false merge/split、
stale enrichment、protected identity 难纠正和 delete propagation。Semantic fact 必须指向 source observations，
Update/Delete 必须引用原 fact identity，争议时回到 episodic evidence。Bounded video、短 history 或 exact playback
仍适合 flat/full-context 设计；entity-centric memory 只在 persistent entities 与跨时关联构成 workload 时值得。
ReflectWorld-MM 提供了这一机制的实验性证据，但 mixed judge、未重建的 write-side ablation 和缺失 production
SLO 不支持通用 superiority。

即使对象 identity 已有单独 owner，视觉流仍要决定有限短期空间保留哪些 frame。固定间隔分段容易切断一个持续事件；一个受限替代是以新 frame 与当前事件平均灰度直方图的变化提出边界，把结束事件按 FIFO 迁出短期窗口，并在当前事件超过容量时用 reservoir sampling 让该事件已见 frame 具有相同入选概率。这里边界只是低成本视觉变化 sensor，不是语义事件 oracle；frame-uniform 也不保证罕见但关键的瞬间会留下。迁出的 caption、embedding 与检索索引是派生记忆，必须保留原 frame/time 的取证关系，不能当作可逆的视频压缩。<!-- source-family:SF-2026-ARXIV-2602-15329 -->

这条分支把短期 retention 与长期 evidence 生命周期分开，不把固定 32-frame 窗口说成总存储恒定。EventMemAgent 的有限评价使用预计算记忆和离线 GRPO；event/reservoir 相比固定分段的局部收益较小且未报重复运行区间，移除 OCR 的切片或已有 streaming baseline 也可能更好。长期写入、检索和额外工具调用仍有成本，尚未证明真正无限在线流或稀有事件保证。短 clip、精确回放和查询关键帧已知的负载仍可采用固定窗口或原始 frame 保留，而不是强制事件化。

稀疏视觉索引也不必丢掉底层观察：轻量scene切分与scene内cluster先只给代表帧做语义/OCR/对象索引，原帧留在NVMe；query定位索引后，再从对应cluster回读多样原帧交云端VLM。[Venus的受限edge–cloud分支](https://arxiv.org/html/2512.07344v1)因此以索引换前置编码量，而不是希望语言模型补回被删视频。累计选择概率只能决定采样预算，不认证答案充分，归一mass/参数失配还可能只能撞上限。JetsonAGXOrin/L40S/100Mbps、8FPS播完再query只验证该回放条件，关AKR的固定32帧比较不能把全部倍率归自适应采样；短片质量亦有反退。原帧归档、切分聚类、辅助索引、网络及云VLM均计生命周期费用；时序证据、磁盘增长或净预算不合时，保固定窗口/较完整回读与原视频核验，不由少代表帧批准无限在线流、稀有事件或生产SLO。
<!-- source-family:SF-2025-ARXIV-2512-07344 -->

当历史来自 planner 自己触发的动作，视觉 retention 还可按执行前的预期来取样，而不只等全图变化超过阈值。[LogLook的受限机器人分支](https://arxiv.org/html/2610.32348v1)让系统逐动作追加命令、执行状态与紧随其后的夹爪/高度测量，并原样保留旧 notes；模型另为动作指定 watch 区域，系统才从已记录的有限帧中返回该区域变化处的相邻帧。没有 watch 就不返回中间帧，局部未变或采样前已经消失的证据也可能被漏掉；预计哪里会变不是语义事件检测，更不是无变化的证明。示范视频则先 skim，再在模型指定片段内 inspect，最终摘要仍是可错的派生状态。执行 log 避免一次 note 改写抹掉记录，却只证明发过什么与测到什么，不认证抓到了目标物、计数完成或动作目的，旧 notes 全保留也会积累冲突和 Context 费用。相同 executor、提示与预算的比较支持更少 planner tokens/images，单组件成功差却常被执行器随机失败掩盖，不应将完整系统成功唯一归给某条 memory。原实验只在等待 API 时暂停的仿真运行，部分 task notes 使用 benchmark 完成阈值，不能外推真实控制时限。记录/图像采样、筛帧、反复读取全部 notes/log、API 与执行均付费；预期范围、历史解释或费用失配时，保原帧/明确完整窗口、外部执行核验与新观测，不由 append-only 名称或更短模型请求批准事实充分和安全行动。
<!-- source-family:SF-2026-ARXIV-2610-32348 -->

## 从原始轨迹到派生策略：Memory 的演进不是无限追加

Agent 最早可以直接重放最近对话或成功 trajectory。随着任务增长，原始记录变长、检索噪声增大，并会反复
带入偶然步骤，于是出现两条互补的演进路线：

```text
raw episodes
→ success/failure distinction
→ distilled procedural lessons
→ retrieval-guided execution
→ new episodes
→ re-evaluation and consolidation
```

以及：

```text
saved facts
→ cross-session history retrieval
→ background synthesis
→ reviewable temporal view
→ correction / deletion propagation
```

前者把 experience 转为 procedural memory；后者把长期个人历史转为派生 semantic view。ReasoningBank
的实验案例同时从成功与失败轨迹抽取可复用策略，并用 memory-aware test-time exploration 产生对比经验；
ChatGPT “memory dreaming” 的产品案例则把 2024 saved memory、2025 chat-history retrieval 推进到 2026
后台综合。二者是 `Principle Reuse`，不是同一实现。

后台综合也不必默认产出更复杂的知识组织。若后续问题需要拼接多份记录，预先组织带原源指针的 wiki 可降低读时定位与整合负担；若答案已能从一份文件直接检索，维护同样的 wiki 可能没有净收益，甚至比原语料更大。应先用同一问题人口比较原文检索、wiki 与二者联合，再分别计入离线构建、持续校正、读时调用和存储；页面数量与链接密度不是充分证据。[Anthropic 所测的 25 问公司语料及法律任务](https://www.anthropic.com/research/components-of-agent-memory)支持这一条件分支，不证明跨任务普遍改善或全生命周期净省费；短语料、单文档 lookup 或派生视图失真时，保留直接搜索与原源回读。<!-- source-family:SF-2026-ANTHROPIC-COMPONENTS-AGENT-MEMORY -->

Procedural memory 的检索单元也可以更细。用整任务查询整条历史轨迹，在任务简短、过程可以直接重放时合理；长问题包含多个不同子目标时，整任务相似不保证当前步骤可用。一个条件分支把历史推理蒸馏为带来源的“子问题—解题过程”对，并用模型显式提出的当前子问题作为检索键，把取回过程放入思维上下文作为提示，而不是执行规则。这样能够对齐局部目标，却可能丢掉原任务条件；检索片段必须保留适用范围，错误或过期过程不能取得 Workflow 的控制权。

不同过程还可以作为多个采样分支的 prior：固定总尝试配额，在若干取回过程之间分配，再独立检查最终结果。它用索引、蒸馏、查询生成与额外上下文成本换探索多样性，不能因 sample 数相同就说总计算相同；错误过程也可能使多条回答共享同一偏差。以推理长度筛选候选只是启发式，不是事实置信度或正确性证明。[原始实验](https://arxiv.org/pdf/2604.01348v1)的分解与查询消融只支持所测模型/任务的条件收益；子问题不稳定、来源难以核验或局部片段缺必要约束时，应回退整任务检索、原轨迹或外部 verifier。
<!-- source-family:SF-2026-ARXIV-2604-01348 -->

蒸馏前的压缩还可只作用于观察，而不截断行动链：保留整条推理、动作与结果序列，只让生成器查看关键步骤附近的完整观察窗，再把提示与当前状态的语义key配对。这条[受限hint分支](https://arxiv.org/html/2510.04373v1#S3)允许从失败单轨迹提出经验，不必先有同题成败对；但关键步骤仍由模型选择，缺失观察会丢条件，提示也不是已验证事实。每步按context重检索比episode开始按goal取一次更细，却增加模型调用；无zoom对照还丢弃部分观察，不能把差额全归选步。离线轨迹/更强hinter、key生成、检索与执行均计费，跨任务收益也可能落于噪声范围。来源或consumer不匹配时，回读原始轨迹、保留goal级静态提示或无hint策略，让当前观察与执行器继续拥有事实和动作权限。<!-- source-family:SF-2025-ARXIV-2510-04373 -->

关键步骤也可从有进度标签的经验图中估计，而不只让hinter指出一段观察：在训练fold采多条轨迹、过滤invalid与零末进度，抽象对象标识后把动作连接成域图，以subgoal进度变化作局部reward，在有限simple paths上作TD并据所得utility排序动作的前后邻居，形成可检索skill。[SkillGen的受限分支](https://arxiv.org/html/2511.14670v1#S3)另从高总进度轨迹取golden segment；部署按最近action检索相关skill，连同golden和完整history交冻结LLM生成下一动作。这不是TD已产出最优可执行路径，也不是没有专家整轨迹就不需环境标签：无subgoal变体仍依成功轨迹。原始轨迹/标签、抽象规则、剪枝与路径人口、TD状态、检索器及reader须共同回指，去对象ID会混状态、重组边也可能不在环境可执行。

这里的state-agnostic utility是提示组织启发式，不是真实策略Q或因果必要性；跨path保trace、初始化口径和非正归一guard尚不能作为完整TD recipe。原task-identifiability证明把近似分解当精确独立相乘，未闭合声明的精确比值，不由定理名称批准普通LLM唯一识别groundtruth关键集。局部成功/进度及AUPC分别验，曾在不同时刻达成各subgoal不等最终同时满足，AUPC也不是真时间；更多采样/检索、部分模型与任务仍退，标签/成功过滤及prompt预算不同不支持TD唯一因果。全部train-fold多轨迹与标注、构图剪枝/采样TD、embedding与索引、每步检索/LLM及独立任务回归均付费，per-task token/进度比不含完整离线费用。状态混叠、标签/检索支持或净质量预算失配时，保原Act/ReAct、可信整轨迹/局部segment、少量golden与显式环境监督，不让skill库、较短prompt或高utility取得任务真值、执行权和净省费保证。<!-- source-family:SF-2025-ARXIV-2511-14670 -->

过程记忆若要跨页面或应用界面复用，还须拆开稳定意图与易变的对象标识。直接保存成功轨迹的 element ID 适合重放同一页面，却会在 DOM 或布局变化后指向不同对象。一个分支把轨迹归纳为任务意图、阶段前后条件与语义动作描述，舍弃源页面的原始 ID；检索先用当前观测筛选适用阶段，执行侧再把描述绑定到**本次**页面的候选对象。Memory producer 拥有派生描述和来源，actor 拥有当前对象选择，可信执行器仍负责权限与副作用；检索命中不能直接提交历史动作。<!-- source-family:SF-2026-ARXIV-2603-07024 -->

阶段条件扩大可复用范围，也增加条件归纳、embedding、检索与重新 grounding 成本。词项重叠、合法 JSON 或高匹配分数不能证明意图、前置条件和对象正确；含糊的“更多”按钮可被绑定到错误入口，单页应用无 URL 变化也可能被误判为没进展而反复重试。[受限浏览器实验](https://arxiv.org/html/2603.07024v1)并非所有任务优于原记忆方案，flat 对照还同时去掉阶段与描述，不能把总差异只归因阶段划分；报告的动作成本也没有覆盖完整记忆构建与维护。扩大检索后仍无法确认阶段、对象或净收益时，应退回无该记忆的基础策略、保留原始轨迹并请求澄清，不用历史成功率替代当前状态验收。

它们也共同暴露一个不变量：**consolidated memory 不是原始事实，而是可失效的派生索引**。自判成功、
LLM-as-a-judge、摘要和 embedding retrieval 都会把误差写回未来 Context；并行探索还增加成本和候选污染。
因而生产 memory service 需要保存 source episodes、judge/extractor version、适用范围、置信度与
supersession，并把 append、merge、decay、删除和重建变成显式操作。旧的“只保存人工确认事实”仍适合高风险
状态；自动蒸馏只应在可评估、可撤销的 procedural 层工作。

即使一条 derived strategy 通过了历史评估，它在下一次执行中仍只是带来源和适用范围的 advisory state，
不是新的 Workflow policy。任务、tool version、权限或环境约束变化后，第 81 章必须重新验证它是否可采用；
Memory service 不能凭“过去成功”直接修改 approval、retry、budget 或 side-effect semantics。这个边界使自动
consolidation 可以持续学习，同时避免一次错误 judge 把偶然轨迹升级为长期控制规则。

比如回看一批成功更新工单的轨迹，每次都是“起草、提交、读回”。若这些任务在起草前就已获得批准，蒸馏出来的三个动词恰好遗漏了最重要的前提。增加一张批准已撤回的同类工单作对照：若取回同一经验后仍直接提交，即使十次历史回放都成功，这条经验也只能缩到起草环节。

良性来源也不能免除这份适用域检查：一次低风险任务中的偏好在写入时可被概括成更宽的规则，读取者又可在新任务中把原本保留条件的记录用得过宽。因而保存原始 transcript 与审查 note 措辞是两道不同控制，原文无恶意、摘要写得窄都不能替读时行为验收。[受限 memory-trap 对照](https://arxiv.org/html/2611.07554v1#S2)把两种路径分开，原始历史也出现过度迁移，文字 scope 评分又不能稳定预测越界；应配对原上下文、原文/派生项及域内外后续任务，再核实际确认、验证和结果，不让偏好默默改 approval。其短模拟/主要同模型族与 judge 只支持这种失败路径，不给真实用户事故率或通用修复；记忆制备、配对运行及独立结果审校都计费，域或权限未闭时保当前明确请求、原始证据与既有执行 gate。<!-- source-family:SF-2026-ARXIV-2611-07554 -->

失败经验还要先区分“没有遵从当前规范”和“遵从了不完整或误写的规范”。前者可以修检索与执行步骤，后者即使忠实重放也会复现错误；只有来自被授权开发者、明确适用域的校验反馈，才可用来提出规范解释的修订候选。派生 entry 可记录 capability、trigger、precondition、eligibility、action 与反例，同时保留原规范及 supersession；Memory 提供可检索的解释，不拥有批准改变业务 policy 的权力。

这种诊断支付额外校验、版本维护与反例回归成本，稀疏二值结果也可能无法辨认究竟错在哪条资格条件。[PolicyBank](https://arxiv.org/html/2604.15505v1)的受限实验用 benchmark annotation 作为所需行为依据、用解释性反馈修订 entry，曾先过度放宽取消条件再修正；这些标签不自动成为真实组织的授权事实，紧接原任务的 sister 测试也不等远期独立部署验证。反馈不可信、规则冲突或适用域变化时，应保留原 policy 与原始轨迹，交 Workflow/Security owner 核准，不能让更高任务分覆盖权限。
<!-- source-family:SF-2026-ARXIV-2604-15505 -->

### 从 External Procedure 到 Weight Update 必须保留不可逆边界

外部 workflow memory 可以由 source trace 派生、逐条删除和 rollback；把筛选后的成功/失败经验继续用于 Planner
parameter update，可能提高复用，却把可定位 artifact 变成分布式参数变化：

```text
source trajectories
→ compressed procedural memory
→ planner retrieval / execution evidence
→ optional training update
→ new policy checkpoint
```

一旦进入 weights，逐条 provenance、selective deletion 与 exact rollback 不再天然成立；必须冻结 training set、
update job、checkpoint lineage、judge 和 before/after evaluation。外部 memory 在频繁更正、隐私删除和小样本场景
仍更合理。Memory Intelligence Agent 提供 Experimental loop，不证明 online weight update 已经 production-safe。

另一个可撤销分支不合并所有失败经验，而将每次失败派生的程序lesson训练成独立adapter，保存源任务和版本，再只在原base失败后按任务相似度选择一项重试；不匹配或库已满时可保留普通base retry。[Self-Direction的有限对照](https://arxiv.org/html/2610.31846v1)以二值验证结果和粗失败类型触发自产纠正样本，不把reference或隐藏测试内容交给反思。这里冻结的是base与旧adapter参数，不是所有路由后的行为；错配lesson可比普通retry更差，跨域零召回阈值也只是受测人口的排除边界。原循环在候选retry成功前已登记lesson，因此入库不等有效经验，需另验当前修复、后续重复稳定性与未见任务迁移，不由一次成功批准长期复用。训练合成、adapter驻留/装卸、路由和全部重试均付费，相同rollout数不等总计算相同；来源、路由或回归不稳时卸载该项，保留原始失败轨迹、显式文本经验与有限base retry，不将参数未覆盖或库可删除当作行为无损、完整遗忘或执行授权。
<!-- source-family:SF-2026-ARXIV-2610-31846 -->

经验也不必直接更新共享Planner：可以冻结执行推理的模型，把经验训练进单独的memory adapter，再由另一个trigger在推理到标点等候选边界时决定是否调用它；被调用的producer按当前hidden-state生成一小段latent条件，注入后仍由原reasoner继续生成。这样持久化的是adapter参数，当前latent只是一次读取结果，调用时机又是另一份可训练策略；三者的模型版本、训练经验与适用任务要一起保留，不能把临时latent当可逐条核对、删除的外部事实。[一条受限设计](https://arxiv.org/html/2509.24704v1#S4)先训练weaver、再固定它训练trigger，支持这种分责，不证明冻结权重就保持所有输入条件下的能力，也不授跨模型隐藏空间兼容。随机插入、每个标点都插入与学得触发有质量取舍，较少调用不等于学到了可靠的“需要知识”时刻；两个模块训练、全部rollout、latent上下文和每次生成均付费，所列平均时延还高于普通SFT。任务、reader或预算变化时应重验并保留无该adapter、固定触发及可回读的显式经验，不让更高reward或更隐蔽表示取得事实与行动权限。

<!-- source-family:SF-2025-ARXIV-2509-24704 -->

持久程序条件也可以缩到新增词表项，而不每次检索整份说明或由adapter另产一串latent：为每个procedure训练一个新ID及向量，让模型读query后先预测该ID，再把对应embedding作为后续response的条件。[TokMem的有限分支](https://arxiv.org/html/2510.00444v1#S2)让同一项兼作输出address与输入steering；两份bank拆开时仍需保持ID映射，不是可执行的符号程序。主体冻结不保证无干扰：新增输出类会改变softmax分母，norm对齐也不确保旧路由/行为保持；应共同版本化backbone/tokenizer、ID-bank-procedure映射与训练来源，分别验寻址、回答和旧任务。新增一个token不等常数总费用，组合工具实验还先有辅助LoRA适配；示例训练、bank驻留/词表读取、全部decode与新旧回归都计费。AST字段匹配不授真实工具执行/权限，删除向量也不签完整遗忘；路由、版本或净质量失配时保可审阅原说明、显式skill检索与独立executor，不让latent命中代签事实或动作。<!-- source-family:SF-2025-ARXIV-2510-00444 -->

程序经验还可编译成外部latent skill，而不扩词表或修改每个Agent的参数：同一query检索一个skill，把文本teacher的行为蒸馏到固定大小的memory，由不同role消费。[SkillMem的受限分支](https://arxiv.org/html/2610.37935v1#S4)共享一份memory，但四个reader层各有自己的参数，并非全层共用同一个reader；reader、注入层、backbone与skill来源须共同版本化，latent命中不保证换模型或换role仍可读。蒸馏权重来自teacher-forced相对logprob差，不等自由生成轨迹等价；中间role的teacher也不包含前Agent的KV，理论迁移还依赖局部Lipschitz与alignment条件。十四B设置未获一致优势、更多memory可退，三个eval seed只改变解码随机性，不是三次独立重训。Skill发现/teacher、蒸馏、四层reader驻留、检索与每次注入均计费，不能只报latent payload而漏掉共享模块，原文本存储也可更小。版本、质量或总预算不合时保留可审阅文本skill、原reader与无memory回退，不让压缩经验取得事实或行动权限。<!-- source-family:SF-2026-ARXIV-2610-37935 -->

参数式记忆还可属于单独 episode artifact，而非写进共享 Planner：从同一已版本化初始化拟合各段视频，保存各自 weight delta，再投影成 consumer tokens；共同 origin、拟合规则与 projector 一起定义可比较坐标。[inr2action 的受限读出](https://arxiv.org/html/2610.28882v1#S3)不在查询时取帧，却仍需离线逐 episode 优化，固定参数量不保证任意长历史保真或恒定写入费用。可分别丢弃 artifact 也不证明其他缓存、训练消费者中没有残留；closed-choice QA 与单点动作回归更不等闭环执行。元训练、全部拟合与读出训练/查询均付费；细节、来源或更新成本不合时保留 raw evidence、external store 与原 policy，不用可寻址 delta 代签事实、完整遗忘或在线控制。<!-- source-family:SF-2026-ARXIV-2610-28882 -->

固化经验还有一条失败回退分支：先按 query 与派生规则的联合表示形成 cluster，以当前规则和 base model 既有规则之间的 gap 作为风险 proxy，尝试把低 gap 经验训练成 Expert adapter；若候选 checkpoint 未通过预设模拟评价，或 gap 较高，则不强行发布该 Expert，而训练 Critic 在运行时给 base 的初答提供反馈，再由 base 重答。它把“经验进入 weights”拆成直接改回答者和只改反馈者两条路径；日志、cluster、规则、adapter 与评价人口仍须冻结。gap 不是噪声真值，Ward 合并的方差增量也不证明 cluster 有固定直径；checkpoint verifier 选择更高分候选，不拥有生产 release 的授权。<!-- source-family:SF-2026-ARXIV-2602-06470 -->

这个回退支付另一种成本：完整运行路径增加初答、Critic 与重答，低 gap 场景只用 Critic 还可能比原 base 差。[受限用户日志实验](https://arxiv.org/html/2602.06470v1)的预筛在 LongLong 子集 recall 为零；减少 DPO 训练数据不等于减少总训练与推理成本。模拟用户、同一 base judge 与 BLEU 过滤共同限定留下的人口，不能从这些局部结果推出恶意噪声可辨、Bayes 普遍保证或连续学习安全。应把 Expert、Critic 和 base 的独立切片及全部调用预算分别验收；cluster 漂移、judge 失配或反馈退步时，保留可审计的外部 memory 与 base 回退，不把失败经验继续不可逆地压入参数。

#### Experience Distillation：先保留外部证据，再选择是否固化进参数

把 raw interaction history 放进 Context 或 external memory，是最容易审计和纠错的起点；当经验频繁变化、涉及隐私删除，或样本仍少时，这个旧方案依然合理。压力来自另一侧：长轨迹会在每次推理中反复占用 context 与 environment budget，成功行为也无法在移除历史后保留。此时可以增加一个有条件的 consolidation 分支：teacher 读取累计经验，student 只读取原始任务状态；从已有轨迹构造 one-step decision branches，把 teacher 的局部决策监督压回 student，而不再与环境交互，也不依赖 learned world model 展开长 rollout。

这一步改变的不是 Memory service 的事实所有权，而是参数 checkpoint 的来源。系统必须同时冻结 source episodes、teacher/student identity、预处理与 branch packing、objective、checkpoint lineage、held-out evaluator，以及删除或回滚边界。收益是减少重复 context 和额外 environment samples；代价是 rejected hypothesis、teacher error 与 task-specific shortcut 也可能进入 weights，之后无法逐条删除。因而 external memory 仍是频繁更正、私有、小样本场景的基线；只有稳定、重复、已验证的 procedural behavior 才适合进入 weight consolidation。

该机制的公开证据来自 text games 与 curated software-repair 任务；论文报告 749 个 curated SWE tasks、6 个游戏、约 60–600 turn 且常超过 80K tokens 的经验，但没有披露可用于通用性能外推的 hardware、precision、serving concurrency 或 latency SLO。这里吸收的是状态迁移与可逆性边界，不是把作者 pass@1 或 normalized score 写成普遍收益。

<!-- body-source:SF-2026-ARXIV-2606-30788 -->

参数化记忆也可由预先训练的生成器构建，而不在每条用户轨迹上重新反传。[CLAM的受限分支](https://arxiv.org/html/2611.20759v1#S3)用冻结底座读取每个session，将hidden压进固定carried workspace，由gate在session边界更新，再解码成该用户的低秩adapter；当前query另从episodic原文取细节，两通道共同生成。固定大小不意味着能无损保存任意多事实，追加成本仍含新session编码；无生成调用/梯度不等零构建费用，hypernetwork更须为每个base训练。其有限英语问答中，两路控制支持互补，但oracle evidence下有模型不再受益，拒答类又被排除，不能授普遍矛盾解决、私有隔离或删除保证。部署须另绑定base/adapter/user版本、原文来源及载入/撤销边界；这是采用要求，不冒充论文已验并发协议。全部teacher与hypernetwork训练、history读写、检索/adapter载入和任务回归均费；容量、来源或净质量失配时，保显式原文检索、短期context与受审静态记忆，不由固定rank或省反传批准持久真值和全生命周期省费。<!-- source-family:SF-2026-ARXIV-2611-20759 -->

把一条文本记忆删除，或直接修改模型权重，在状态单一时曾经可以近似实现遗忘。多模态关联和分阶段学习让事实可从图像、关系边或后续 safety state 中恢复，粗粒度 unlearning 还会误伤公共技能。memory owner 因而要持有跨模态 provenance graph，并把可撤销私有状态隔离到 process sidecar；收益是可验证删除与选择性撤销，代价是额外 lineage、sidecar 生命周期和残留扫描。证据不证明任意架构都能完全遗忘；provenance 不完整时隔离实体并保留人工审计，原始删除和重训作为高成本 fallback 共存。

<!-- june30-body:end -->

不是所有可写的模型记忆都要先重训。设接口只能为一个前缀增删“下一个词元”的关联。把前缀 `S` 的续写从一个词元 `甲` 换成两个词元 `乙、丙`，就得删除 `S→甲`，再增加 `S→乙` 和 `S乙→丙`。只做前两步，第三个关联仍然缺失；若还要回答“上一版是什么”，另需按版本寻址，不能靠当前入口猜回历史值。

[多层 MeMo 的版本操作提案](https://arxiv.org/html/2606.24040v1#S4)把这两件事分开：先从版本变化和槽位找到一笔变更，再按变更取出具体操作或展开模板，交给原有记忆层执行。同一个替换模板可以重用，但若后续改动已依赖这次结果，简单反向执行可能误伤后续版本，仍需精确日志重放。[文中给的是展开示例与评测计划](https://arxiv.org/html/2606.24040v1#S5)，不是已测得的编辑成功率。要另验旧值是否退出当前回答、历史能否按权限查回、无关前缀是否受损，以及索引、日志和重放开销。

### Hierarchical Skill 不是固定 Taxonomy，而是 Retrieval Plan

将 procedural experience拆成 planning、functional 与 atomic units，可以先由当前 task 生成 pseudo-plan，再按
当前 step 检索不同粒度的 Skill。价值来自 query decomposition 与 compositional retrieval，不来自“三层”这个
数字。Merge/filter 必须保留 source provenance、schema version、applicability、model/tool identity 与 rollback；
不同 base model 可能对同一组合产生相反收益。短任务、稳定 procedure 或检索噪声高时，flat Skill 仍然合理。
SkillX 是受限案例，不定义所有 Skill registry 的永久层级。

跨 episode 的变体还可以共享一份基底，而不把相近过程反复复制成独立 skill：将目标相关的行动过程与场景相关的观察分别存储，匹配已有链时只记录本次新增差额，读取时按根到命中节点的顺序组装。这里的树是依赖式表示，不一定是检索导航；一条[受限残差经验分支](https://arxiv.org/html/2606.03083v1#S3)仍扫描各树全部节点，用失败标签降低匹配分，再各取一条链交给模型。匹配分与失败惩罚只是选择信号，不证明补丁适用于当前环境，两条链分开也不自动保证组合无冲突。

高频成功链可以再蒸馏为新的独立根，原命中节点标记已处理而非据此删除；但频次只决定维护机会，不给新根事实或执行权威。差额必须依赖正确基底，场景变化、抽取错误或失去补丁前提时，应回读原 episode、隔离该变体并保留旧根/完整经验或无记忆路径。限制深度不限制节点总数，全节点扫描、路径组装、抽取和再蒸馏都需计费；单条残差的平均字数更少也不等总存储、读取或调用成本更低。有限在线回放中 prompt 的复用指令也会改变行为，不能把整体收益全归给树结构，更不能以成功复用代签长期无损或陈旧知识已被清除。<!-- source-family:SF-2026-ARXIV-2606-03083 -->

经验也可以先保存成带参数的概念，而不只把完整procedure拆成不同粒度供检索：把已有解的结构、类型与routine抽象为派生memory，读取时探索当前问题的cue，按参数和返回类型提出用另一routine填参的组合，再交求解器检验。[受限概念记忆对照](https://arxiv.org/html/2509.04439v1)把可检索内容与读时组合分开，类型注释仍只是proposal，不证明routine可执行、填参语义兼容或抽象是原解的真实原因；事后解释也不是当时推理轨迹。给定examples上的执行反馈不能升级为新题groundtruth，冻结memory与每十题更新的continual设置须分别评价；更新顺序、重试数和选择会改变结果，少重试/不选择的切片仍可能更好。原题/解、抽象来源、参数/返回类型、填参和反馈应共同回指，抽取/压缩、相关性探索、每次实例化/重试、sandbox和独立新题回归全计费；概念过抽象、组合或反馈人口失配时，保留较具体memory、原轨迹与无该memory的求解路径，不由不改权重或局部后期改善批准免费lifelong自我改进。
<!-- source-family:SF-2025-ARXIV-2509-04439 -->

从 trajectory 自动形成 Skill 时，还需要把“看起来重复的一段动作”升级为可审计 contract。Candidate 至少应含
purpose、precondition、plan、success/abort criteria 与 post-state；raw trajectory 保持 immutable，curator 只
产生 candidate，bank owner 经独立验证后才可 materialize、merge、split 或 retire：

```text
raw episodes
→ candidate segmentation
→ typed pre/post and abort contract
→ isolated execution validation
→ versioned Skill admission
→ usage evidence, supersession or retirement
```

COSPLAY 的游戏实验支持 co-evolving skill bank 在其 Qwen3-8B 和 reward contract 下有用，不证明自动 segmentation
因果正确或跨 domain 稳定。错误 merge 会扩大适用域，retirement 可能误删仍有效能力，policy 与 bank 同步演进还会
形成 self-reinforcing bias。固定人工 Skill 在稳定 SOP、高风险副作用或可审计性优先时仍更合理。

如果失败根因在工具接口，只改skill文字还可能积累绕行步骤；另一条分支把工具修改及依赖它的skill修订组成同一候选bundle，先验工具单元，再验端到端任务与原有强项，最后一起晋升版本。[受限skill–tool联合搜索](https://arxiv.org/html/2606.01314v1#S3)还保存失败signature、归因提案与停用理由，避免重复提出已失败组合；共激活系数和语义veto只指导搜索，不是因果关系或安全证明。自由改工具可增加异常，完整方法也仍有回归；有限模拟与人为损坏不认证生产兼容性。全候选、失败重提、unit/integration/回归及archive维护均付费，依赖、归因或独立验证不足时，冻结工具、保留已验skill与人工修复，不让一次联合高分直接改写在线执行权限。<!-- source-family:SF-2026-ARXIV-2606-01314 -->

Policy 与 skill bank 同时训练时，历史成功还混合了 policy 自身变强和 skill 的辅助作用。一个有条件的维护接口在同一任务、同一当期 policy 下，把 rollout group 分成有/无 skill 两半：task-level guidance 使用两组成功率之差，step-level guidance 使用所在轨迹的结果减无注入基线均值，再以平滑更新维护效用。效用与语义相关性共同决定下一次检索和容量淘汰，并给新 skill 一段保护期；验证时冻结库，避免把验证轨迹继续写回训练经验。这使 bank 的维护参照随 policy 演进，而不是把旧分数永久当作新 policy 的能力证书。

这种比较仍是有限采样 proxy：同 policy 不代表相同环境路径，同轨迹多个 step skills 共享结果也不识别单个 skill 的因果贡献。`arXiv:2603.28716v1` §3/§4 的有限 ALFWorld/WebShop 对照支持联动维护，但 best-over-run validation、任务反退与弱模型失败限制其迁移；shaping 还改变 policy 的训练回报，不能以效用上升证明原任务或自动编辑安全。额外基线 rollout、反思模型、索引与库维护、检索和回归全有成本；policy/任务人口或技能前提变化时重估、冻结或回退静态库，执行资格仍由前述独立验证和当前 workflow 判断。<!-- source-family:SF-2026-ARXIV-2603-28716 -->

比较也可直接针对旧/新skill版本，而非仅有无注入：同一任务、当期policy的rollout组内分配版本，以失败reservoir提出带trigger的候选，并折扣较早奖励来适应policy漂移，周期末再接纳或拒绝。[受限联合训练](https://arxiv.org/html/2606.01619v1#S3)中自动接纳可伤害policy，却不证明这种bandit是独立安全验证；训练双方同时变化，奖励仍是局部proxy。相同rollout数不免creator、assertion、context与回归费用，演化过慢或skill过度适用也会失配。候选收益不稳时冻结库、恢复已验版本或无skill基线，skill名称与建议不取得真实action权限。<!-- source-family:SF-2026-ARXIV-2606-01619 -->

即使policy权重冻结，持续追加的context-specific skill也可能被后期更难的自造任务带偏，因此最新版本不自动优于历史版本。一个受限选择接口保留每轮成功与失败的代表性probe，循环结束后冻结同一组probe，让各历史skill版本重新作答，再共同检查困难项收益与原有容易项保持；选中版本绑定context、policy和judge身份，而非只发布最终文件。[Ctx2Skill的局部回放对照](https://arxiv.org/html/2604.27660v1)支持比较这条分支，不使其乘积选择分数成为无退步保证；由同一模型系统生成并判分的probe仍可能共享偏差，也不能认证未见任务或独立事实。候选保存、跨版本重答、判分和部署skill额外prefill均计费，原context并未因此消失；标签、任务人口或版本兼容失配时，回到已验证旧skill、固定人工规则或无skill基线，不让一次自评胜出直接获得执行权限。<!-- source-family:SF-2026-ARXIV-2604-27660 -->

选择历史版本之前，还要界定本次是否有资格修订已有 skill：任务失败若没有支持 skill-level defect 的执行证据，就保持该 artifact，不把一次失败直接翻译成长期规则。一个局部修订分支把 verifier 要求、失败归因和已经通过的行为分别记录，只将满足当前证据与迁移条件的修复原则绑定到修改，并用“要执行的动作—应检查的产物—指令位置”锚定编辑；候选重新执行后，后续搜索可以沿新候选继续，但最终返回的仍是已观察 utility 最佳者，而非最后生成者。[SkillRevise 的有限对照](https://arxiv.org/html/2606.01139v1#S3)支持这种接口组织，自由修订却接近完整方法，不能据此宣称结构化修订普遍更强；保持约束与 best-observed 都只受可见 verifier 限定，原实现也没有无 skill 回退。诊断、检索、全部候选执行和独立新任务回归均有成本；反馈错位、修订净效用不足或旧行为受损时，应冻结修订、保留旧 artifact 与原 trace，再由当前 workflow 选择已验证旧 skill、人工规则或无 skill 路径，不让局部择优代签迁移、安全或执行授权。<!-- source-family:SF-2026-ARXIV-2606-01139 -->

Memory policy 本身也可能成为可学习、可版本化的 procedural asset。固定 write/update rule 易审计，却难适应不同 interaction pattern；直接让 Agent 自由改写 memory 又会放大偶然成功、prompt injection 与自确认。中间路线是把每项 memory skill 拆为 applicability condition、extract/update procedure、source episodes 与验证结果：

```text
episodes and failures
→ propose memory operator
→ validate on held-out trajectories
→ versioned skill bank
→ retrieve operator by applicability
→ apply with provenance and rollback
```

它把“记什么”推进为“如何形成和更新记忆”，同时新增 operator drift、循环自修改、错误适用范围和 deletion propagation。稳定领域中固定规则继续合理；学习到的 memory operator 只能在独立 outcome evaluation 与回滚存在时获得有限 authority。

### Procedural Memory 应保存可展开的依赖图

独立 skill 条目按语义相似度检索，在数量少时简单有效；长期积累后却无法表达前置依赖、兼容性和 merge/split/retire。typed skill graph 可以把 trajectory evidence 变成 mutation proposal，由 memory controller 管理版本和关系，workflow runtime 仍验证当前状态并提交执行。组合性换来图漂移、循环依赖、错误合并和 RL feedback 固化偏差；证据不足时应回退孤立 versioned skills、人工依赖和只读快照。exact-v1 的环境结果不证明图关系具有因果性、跨 Agent 可移植或在线更新一致。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12039 -->

关系图也可以被暴露为 Agent 自己查询的记忆接口，而不只由固定 retriever 消费成一个不可分的 bundle：相似匹配、带类型的依赖邻居和不应共同载入的冲突分别返回，需要时才读取 skill body。这样模型能在任务推进中重新查询、按预算放弃某类观察，并留下选择或排除的理由；但搜索结果仍是有来源的关系提案，不是当前环境前置条件或真实兼容性的证明。[受限图接口对照](https://arxiv.org/html/2606.03056v1)中的检索重放使用该 Agent 自己提出的 query，任务基线又并非配对重跑，不能把全部收益唯一归给三通道接口。<!-- source-family:SF-2026-ARXIV-2606-03056 -->

以“生成工单通知”为例。相似度检索可能先命中通知模板，沿依赖边才找到“把内部字段投影为公开字段”；而模板要求的输入是字段表第 2 版，当前投影器只产出第 1 版。命中两项技能不等于它们能拼接。需要读出输出和输入约定，若存在获准的版本转换再把它加入依赖，重新核对整条路径。若没有，宁可回到逐字段核验，也不能把相似的字段名默认为同一含义。

更新前的预览与更新后的记录也不等于独立语义审核：同一个 Agent 可以看过 pair history 后，仅凭一次观察提交关系；无环、禁止相互矛盾的边及可回滚历史，只约束图结构和恢复路径。新增正边在不截断的匹配与邻居并集中不挤出旧成员，并不保证删除、改型、冲突剪枝或固定 Context 预算下仍无损。冷启动分类与双视图编码、反复搜索、body 载入和关系回归都需计费；错误或过期关系应可隔离、撤回并回读原轨迹，回退孤立 versioned skills、人工依赖与当前环境检查，而不以可追溯日志或一次成功自签长期记忆。<!-- source-family:SF-2026-ARXIV-2606-03056 -->

GUI routine 也可以被编译为可搜索 transition graph，避免每屏从头解释；Q/value 只排序 path proposal，observer 与 runtime 必须验证当前 screen state 和 action precondition。它减少重复推理，却增加状态 alias、图陈旧、搜索成本和错误 routine 复用；不匹配时应回退逐步 observation/planning 与可撤销 checkpoint。exact-v1 只支持 AndroidWorld，不证明真实桌面安全或跨应用迁移。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-12294 -->

### Procedural Memory 的压缩单位应是可展开的 Contract Graph

依赖图不只是让检索“多走几条边”。例如一个“上传并验证”skill含准备凭据、上传与核对产物三个步骤，压缩若只留下“上传成功”，就同时丢掉前置条件和成功判据。可展开的 macro 必须保住这些边界；少读步骤是一种消费优化，不是减少实际验证义务。

把“上传”展开看，若下游验证需要本次上传返回的对象版本，宏只给出固定路径就不够。路径下早有一份同名旧文件，验证“文件存在”也会通过。可以省略呈现上传的内部步骤，却必须把本次版本传给核验方；若接口根本不返回可归属的标识，就要改用可核验的流程，不能只给宏换个名字。

把整份 skill 当检索单位会加载无关步骤，把它当普通文本摘要又可能删掉 precondition、guard 或 verifier。更稳定的表示是带 intent、输入输出、依赖与 source pointer 的 section-level procedural graph；只有 boundary signature、dependency closure 和 verifier reachability 都保持时，重复 motif 才能折叠成可逆 macro，任务需要时再展开原始段落。收益是跨 skill 复用与更小 context，代价是图构建、版本维护和 contract false-equivalence；无法证明闭包时必须回退完整 skill。`arXiv:2608.05604v1` 的压缩率和依赖/验证可达性只属于作者 technical/embodied benchmark，不构成任意 skill 的语义等价证明。<!-- source-family:SF-2026-ARXIV-2608-05604 -->

### Edge-local Episode 与 Cloud-derived Guidance 必须分离所有权

<!-- semantic-body-binding:SF-2026-ARXIV-2606-00756:start -->
单设备保存自己的 episode/history，在离线、低延迟和隐私边界清楚时最可靠；把所有轨迹上传云端再统一生成建议，能复用跨 Agent 经验，却会把原始事实、派生洞察和下发控制混成一个共享状态。更稳健的双层结构让 edge owner 保留原始 episode、当前 observation 与 action outcome，cloud critic 只从已授权摘要生成带版本、来源范围和适用 subgoal 的 guidance；dispatch receipt 记录哪条 guidance 在何时、以何种 revision 到达哪个 episode，edge policy 再决定是否采用。

异步 critic 隐藏中心推理延迟并共享经验，但新增 stale guidance、跨租户泄漏、语义 subgoal 错配、中心故障和“建议被误当事实”的风险。Cloud-derived insight 只能作为 advisory state，不能覆盖 edge observation 或获得 action authority；它应绑定 tenant、expiry、critic/model revision 与 source episode lineage。断网、超时、版本不兼容或本地证据冲突时，应回退 local-only memory/policy。现有证据只支持论文披露的协作环境和 agent 配置，不证明生产隐私、开放网络可靠性或长期迁移。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-00756:end -->

### 群体经验广播必须把 Champion 选择与 Memory Admission 分开

<!-- semantic-body-binding:SF-2026-ARXIV-2605-16233:start -->
每个 Agent 保留本地经验在任务独立、错误不会跨实例传播时最安全；多实例反复探索同一阶段后，完全隔离会重复支付搜索成本。一个条件分支按阶段选择表现最好的 champion，将其自然语言经验广播给同群实例，并在经验稳定后让阶段“毕业”，停止重复探索。performance selector 只提出 champion，memory controller 决定广播、版本和有效期，各 Agent 的真实 task outcome 仍负责验证经验是否可复用。

广播 ablation 支持共享经验是作者设置中的有效机制，但单一 CAGE-2 B-line、有限任务和 evaluator 不能证明跨域普适。错误 champion、表面高分策略或过期经验会把局部偏差扩散到整群；自然语言摘要还会丢失原 trajectory 的约束。选择置信度不足、环境变化或回归升高时，应隔离该条 memory，回退 local experience、raw trace 验证和重新探索，而不是继续全局传播。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-16233:end -->

广播还会改变证据的独立性。假设甲把一条经验传给乙和丙，三者都把原结论写入共享库。下轮读到三条同意意见，仍只追溯到甲的一次尝试。若乙、丙各自在不同环境重跑，才多了两次有条件的观察；合并时既要保留共同来源，也要保留两次重跑的环境与结果。

异构任务进一步暴露了“一套固定 extraction prompt”与“每个任务一套规则”之间的张力。前者易部署，却会让
不相似的反馈相互抵消；后者局部准确，却产生规则碎片和维护成本。更稳健的中间层是先把 extraction feedback
按 scenario 形成可修订 clusters，再分别总结成功与失败模式，最后合成一个带适用条件的 versioned operator：

```text
source episode + target query + outcome evidence
→ scenario abstraction and clustering
→ cluster-local success / failure analysis
→ candidate extraction operator
→ held-out tournament and release
```

Cluster、summarizer、proposer 与 winner 都是 optimizer-owned derived state，不是用户事实；原始 episode、
consent、delete record 与 outcome evidence 仍是 authority。这样可以降低 small-batch recency bias，却新增 cluster
churn、少数场景被 aggregate 隐藏、shared-model blind spot 与 optimizer cost。BEHEMOTH/CluE 的作者实验只支持
这种分层反馈在其 18-dataset、模型和 judge contract 下有用；它未验证 production storage、authorization、
delete propagation 或长期 drift。窄域、高风险或规则稳定时，人工维护的固定 extractor 仍更合理。

跨任务迁移也不能把“把 source memory 复制到 target”当成完成。真正的迁移对象可能是 fact、procedure、
preference 或 extraction operator；它们对 schema、工具、模型和 evaluator 的依赖不同。因而 transfer 至少需要：

```text
source memory + source contract
→ type and applicability check
→ target schema / tool / policy mapping
→ isolated target candidate store
→ held-out target evaluation
→ accept, adapt or reject with lineage
```

迁移成功只证明 candidate 在目标合同下有增益，不证明原 memory 具有普适性；负迁移、隐私越界、旧工具引用和
source/target evaluator 共偏差都需要单独切片。直接复用在 schema、工具和 policy identity 相同的低风险场景仍
最简单；差异大或证据不足时，重新从目标 episodes 构建 memory 比强行迁移更可信。Memory Transfer Learning
是这一分支的实验性证据，其代码未公开、缺少多 seed、成本与 production SLO，不能升级为默认迁移协议。

Memory operator 或 preference 不是每次都应执行。除了“是否检索到”，读路径还需要一个 applicability
decision：当前情境是否真的匹配这条 preference，以及误应用和漏应用的成本分别是什么。双侧指标应同时
测 application recall 与 inappropriate-application risk；否则系统可能通过“总不使用 Memory”获得低误用率，
或通过“见到就用”获得高召回。固定规则在 policy 清晰时仍最好；学习到的 suppression/application policy
必须绑定用户、domain、model 和 evaluator revision。

不同参与者或任务还可拥有 typed stores，在 write-time 做 canonicalization、dedup、conflict merge，再按
问题把有限 stores 路由进 Context；图结构只在关系压力真实存在时启用。它比一份 flat transcript 更可控，
却新增 cross-store transaction、schema evolution、event-time repair 与 delete propagation。摘要 + 原文链接
在短历史和并发要求低时仍是合理旧分支。

在 UI/工具轨迹中，compact control state 可以保留当前页面、目标、已执行动作与稀疏 causal anchors，原始
screenshots/logs 留在 evidence archive。Anchor 使失败后能回到相关状态，而不是重放全部历史；错误 anchor、
动态 UI 和 API revision 也会让因果链接失效，必须支持 invalidation 与原证据回读。

当一条 derived strategy 被验证为跨 episode 稳定时，可以选择继续保留为 external memory，也可以通过
same-prefix distillation 写入 checkpoint。前者便于按用户隔离、纠错、删除和回滚；后者减少每次 Context
开销，却把 provenance、consent 与 selective deletion 变难。因而 parameter consolidation 是 Memory 的
下游发布分支，不是 Memory 的终点：source episodes、extractor、teacher/student snapshots、训练 round 与
回滚点必须继续可追溯，且新 checkpoint 不能覆盖仍需审计的原始 evidence。

Derived experience 还需要选择正确粒度。整条 trajectory 保留跨步因果与 forensic replay，适合高风险审计；
但在多模态长任务中，它也会把大量无关 observation 带回 Context。一个中间分支把原始 episode 拆成
`(state, action, next_state)` transitions，由 hindsight extractor 生成有边界的 guidance，再按 query、image、
task 或 history 建立多个 retrieval views。Raw trace 始终拥有 provenance，derived transition 只是可撤销的
advisory state：

```text
raw trajectory archive
→ atomic transition proposals
→ hindsight score / guidance with extractor identity
→ multi-view indexes
→ state-conditioned retrieval
→ action under current policy
```

更细粒度提高局部检索密度，却可能切断跨 transition 依赖、放大 hindsight/judge bias，并新增 dedup、freshness、
supersession 与 delete 成本。Deep/Wide search 增加 recall 也会增加无关 guidance 与 latency。完整 trajectory
在审计、long-horizon credit 和 derived memory 不可信时继续成立；单篇多选 VQA 结果不能证明 transition 是
通用最优 memory unit。

取回的经验还可按当前子目标与环境belief重新编译，而不在episode开头一次塞满：compiler分别决定是否交付advice、是否更新brief state，允许只给建议、只改派生状态、两者都做或都不做；文本后追加的latent soft tokens则是另一消费通道，不是新环境观察。这个接口把读取建议与维护状态拆开，不能让自述完成进度变成事实，也不让latent和text在cosine或可视化上分离就证明信息互补。[MemCompiler的有限模拟对照](https://arxiv.org/html/2605.07594v1)支持状态条件消费，原文检索时点/Executor冻结描述不一致时不搬完整recipe。Teacher、模拟轨迹、compiler/softtoken训练、状态维护和每step额外前向全付费，executor输入变短不等总token减半或尾延迟保证；belief漂移、经验条件/净预算不符时保留原轨迹、text-only提示、简单状态规则或不注入记忆，当前action仍由独立executor与真实反馈验收。<!-- source-family:SF-2026-ARXIV-2605-07594 -->

代码仓库提供另一种 temporal boundary。直接从未来 commit 学习会泄漏之后才出现的修复；严格按时间构造
repository snapshot，让 Agent 先盲做当前 issue，再把被 maintainer 接受的 diff 与执行证据编译为 procedural
memory，可以形成 `past evidence → future task` 的可审计链。Accepted merge 仍不是 correctness ground truth，
单仓库历史也不能代表所有开发流程；base commit、environment、tests、oracle diff、extractor 与 future-task
split 都必须保留。无公开 artifact、无独立 verifier 或 repository drift 较大时，原始 history + human review
比自动写入 Skill 更可靠。

Retention 也必须与 fresh exploration 和 replay 分开控制。只保留胜利经验会形成 survivorship bias；只追求新
trajectory 则无法复用稀有状态。一个可治理的优化 loop 可以维护三项独立 policy state：memory activation
fraction、fresh/replay gate，以及按 prefix frequency/uncertainty 计算的 replay priority。Replay item 必须绑定
environment seed/state、source episode、opponent/model/prompt revision 与 outcome；恢复同一 seed 不代表外部
API model 可确定重放。

MEMO 的 text-game 实验支持“纯 Memory”和“纯 exploration”都可能不如受限混合，也暴露 rare-state oversampling
过强会扭曲状态分布；它不证明某个比例或 TrueSkill selector 可外推。短 horizon、稳定规则或高风险任务仍适合
固定 prompt + repeated evaluation；长期 policy learning 也可能应由 weight update 承担。Memory activation 与
replay 只应改变 advisory Context population，不能绕过 held-out evaluation、authorization 或 rollback。

### 稀疏专家协助：Memory 保存 Advice，Workflow 拥有行动

让通用 Agent 在所有步骤都调用 expert 最容易获得一致帮助，却放大成本、依赖和 shared blind spot；完全不求助
则会在局部高难点反复失败。中间路线是学习一个 escalation policy，只在当前 state、失败历史或 uncertainty
满足条件时检索 expert advice：

```text
current task state + bounded failure history
→ escalate / continue decision
→ expert advice with provenance and scope
→ base Agent accepts, rejects or adapts
→ outcome records follow-through and later utility
```

Memory owner 保存 escalation evidence、advice、适用条件和实际 follow-through；expert 不因给出建议就获得 tool
authority，Workflow 仍决定是否执行。稀疏协助减少平均调用，却新增 missed escalation、over-reliance、stale expert、
advice poisoning 和 credit ambiguity。高风险任务可使用规则化 escalation，稳定简单任务继续由单 Agent 完成。
SWE-Protégé 的实验支持 learned escalation 与 follow-through 的分解，不证明其 budget、expert pool 或 coding
stack 可直接成为通用 Agent memory 设计。

### 从固定记忆参数到可扩展 Expert Pool

把 Memory 固定在一个共享参数块里，在领域稳定、知识冲突少时最容易训练和治理；当长期任务不断出现新领域时，持续覆盖同一参数会把容量竞争和遗忘混在一起。另一条演进路线是把 latent memory 组织成可招募的 expert pool：memory policy 根据 routing key 选择 expert，并把 recruitment epoch、domain assignment、router revision 与 forgetting policy 一起写入 memory identity。这样扩容不必重写全部记忆，但 router 只能提出读取路径，事实权威仍由外部 evidence 与 task gate 决定。

选择性容量的代价是路由漂移、expert 冲突、冷门 expert 饥饿，以及“某条事实为何被选中”更难解释。领域稳定或强一致性优先时，共享 memory 仍是更好的基线；只有容量冲突已被观测到，才值得引入 expert recruitment，并保留共享池回退。arXiv:2605.21951v1 的方法与实验只支持论文定义的 latent-memory recruitment 设置，不证明 expert pool 能成为通用事实库或自动消除遗忘。

<!-- source-family:SF-2026-ARXIV-2605-21951 -->

经验也可在本题回答后才被写成小参数模块，留给下一题检索，而不先适配同题再把提升当在线泛化：冻结base，为本题按多条rollout的共识训练独立soft prompt，连同检索key入池；后续请求再比较原zero-shot与memory条件候选，不同才交额外verifier选择。[受限ELM分支](https://arxiv.org/html/2606.17803v1#S3)把原经验、学入参数和实际消费分成三层，主干冻结不保证错memory不会损伤行为，共识也可能把错误固化。应保存题目/stream顺序、写入时刻、模块/奖励与key版本、当次可见池和route，另验未参与写入/选优的任务及好坏flip原始人口；离线最佳memory或含见过题的评价不是这份独立证据。全部重采样/梯度、模块库、两答/PRM路由与独立回归均付费，小prompt也可能比LoRA单步更慢，相同verifier预算分支可更好。写入可信度、迁移或全费不合时，保zero-shot、原始经验检索与不写新模块，不由无GT奖励、参数少或检索相似批准事实记忆、免费持续学习及普遍无遗忘。<!-- source-family:SF-2026-ARXIV-2606-17803 -->

### 从固定 Latent 容量到按 Query 分配读取预算

共享参数块或固定数量 latent slots 在访问模式稳定时容易训练，也便于预估延迟；即使扩展为 expert pool，若每次
查询仍读取同样多的 latent，容量与成本仍被最坏情况绑定。进一步的机制是让 hidden-state query 先检索外部 latent
bank，再由 budget policy 为当前 query 选择可变数量的 soft tokens，reasoner 只消费这次获准的读取结果。Bank owner
维护 key、content、provenance 与版本；retriever 和 budget policy 只拥有读取路径与容量分配权，不能把 latent utility
升级为事实权威。

按需容量可减少简单查询的 token 与计算，并把更多 latent 留给高信息需求，但也引入不可解释的读取、预算塌缩、
reward hacking、bank drift 与额外训练成本；“有助于下游 reward”尤其不等于“内容为真”。高风险事实、引用、删除与
审计仍应回到文本和原始证据，低风险重复模式才适合走 latent fast path。exact-v1 的方法与收益只在论文披露的
MemorySuite、Qwen2.5 和附录设置中得到支持，不证明跨模型的稳定预算策略或可审计事实存储。

这里的容量控制还须落到候选粒度：跨 retrieved set 的 policy 为每条分配可为零的离散 soft-token 数，只有 per-chunk 上限，并不保证全局最小费用。原实验的 LoCoMo/LongMemEval 使用多选改写且禁止拒答；ALFWorld 训练奖励则是生成命令经合法动作 snapping 后与 oracle action 的匹配，不能当自由回答、abstention 或纯在线环境奖励的同一证据。按 task 专门训练的 adapter、projector、policy，离线 bank 制备以及全部检索和 reader 调用都进入预算；soft-slot token 数不能替代端到端 GPU 时间。候选容量、encoder/reader 版本或质量失配时，应保固定容量、文本检索和 raw 回读，而不把更高任务 reward 当证据充分或执行授权。<!-- source-family:SF-2026-ARXIV-2605-30690-supp -->

<!-- source-family:SF-2026-ARXIV-2605-30690 -->

## 派生 Memory 的组织、适用性与验证

前面已经能把原始经历变成摘要、skill 或参数载荷；现在要判断哪一种组织值得保留。顺序很重要：先查必要信息是否还存在，再查是否取到，再查当前 reader 会不会用，最后才比较图、树或 learned policy。若“本次英文”已经被抽取成永久默认值，换一个更强 retriever 只能更稳定地取回错误状态。

形成候选 memory 之后，系统还没有回答三个问题：失败发生在 construction 还是 retrieval，候选是否适用于
当前主体与任务，以及哪种 representation/index 值得承担维护成本。下面按 failure attribution、适用范围、
visibility、结构选择和 independent gate 展开；这些选择都不能改变原始 evidence 的 authority。

### 先分开 Construction 与 Retrieval Failure，再选择 Memory 结构

长 trajectory memory 失败可能发生在两个不同阶段：construction 没有把 action-observation dependency 和 state
transition 编入 memory，或 retrieval 没有在当前 query 下找到已构造的正确 state。只看最终 QA 会把二者混在
一起。更可靠的评估与设计契约是：

```text
versioned trajectory
→ construct memory representation with provenance
→ query against a fixed eligible set
→ inspect retrieved causal/state evidence
→ answer and verify under a fixed Context budget
```

Graph 适合 dependency 明确、multi-hop state 高频的轨迹；summary、raw history 和 embedding 在短历史、审计或
关系弱时仍更简单。AMA-Bench 的离线 QA 与 ablation 支持 construction-vs-retrieval 归因，却没有覆盖 cross-task、
lifelong update、并发写入或真实 side effect，因此不能证明 causal graph 是所有 Agent 的默认 memory。

选择结构时还可同时选择经验共享的边界，而不先全局固定一种表示再按topic分群。[RoutedCL的受限分支](https://arxiv.org/html/2610.38796v1#S3)为每instance联合选memory mechanism与isolated cluster，当次assignment固定、只更新该cluster；router只见schema/type、immutable summary/count，不以raw state或reward偷看正确分组。Frozen library/typed adapters只是有限bindings，首条已完成轨迹的warmup、validator与repair仍受可见证据限制，typed不等语义正确或代actor行动。398 instances/七交错任务/五完整rollouts作配对单位，workspace/basecommit隔离使原bench不能直接拼；每cluster100K与Global总100K不是相同总容量，效果不能唯一归路由分类。RB聚类无一致收益且增费，部分task/model输RoutedICL、一个model总费升，探索性privileged mapping非理论上界。全部role calls/adapter/存储与独立回归计费，cached list-price估算非walltime；sequential实测不保concurrent atomicity、stale-read或异构state reuse。共享资格、任务支持或净预算失配时保全局固定memory/无学习ICL、原隔离与source回读，不让路由改写原证据authority。<!-- source-family:SF-2026-ARXIV-2610-38796 -->

若同一段材料需要同时参与多个主题摘要，严格单父节点的树便不是唯一选择；可先用语义与文内位置建立chunk图，再按每个节点的邻居子图连通分量复制其成员身份，让普通非重叠聚类承载原图的重叠归属。新batch到达时，只从新节点和邻域开始修复replica及传播cluster label，已改label继续扩张受影响集合，修改簇重摘要后再向上递归。[受限阅读记忆对照](https://arxiv.org/html/2510.05520v1#S4)支持这条批量增量分支，不保证更新永远局部、固定成本或与全量重建逐字等价；图更密、改动更大时仍可触及大量旧节点。相似度/位置、聚类阈值与摘要模型共同决定派生结构，必须保留原chunk回读，重复归属也不能当独立事实票数。复制索引、embedding、传播和多层重摘要均付费，LLM摘要错误还会向上传播，源文矛盾处理与从下游反馈学习更新规则并未解决。关系弱、维护费过高或需要精确证据时，flat/raw检索、单父树或定期受控重建仍应共存，不从阅读QA均值签发永久事实写入和并发一致性。
<!-- source-family:SF-2025-ARXIV-2510-05520 -->

当查询依赖连续经历而不只是同一topic时，可让叶保存有序utterance，每个内部summary只覆盖连续、不重叠孩子组成的时间区间；新utterance只在最右frontier的非叶节点中选接入点，更新接入节点及其祖先的区间和摘要，找不到兼容点则建新root与右侧chain。这样保留时间局部性，却不会把远处重现的同主题自动合并，也不自动平衡：O(logN)只在平衡假设下成立，持续不兼容的构造反例可长成线性高度与二次数量节点，还要逐层付summary费。短历史、频繁跨topic或需要精确字面回忆时，flat/raw索引仍是应保留的简单路径。

[SegTreeMem的受限文本QA](https://arxiv.org/html/2606.04555v1)把构造与读取再分开：先给各node独立算query相关性，再有限步向children或parent传播，分别偏向更细或更宽的时间证据，H0保collapsed读取。方向/强度/距离要按任务验，不由树连通或更高传播分授证据真值；同K节点不等同token预算，交换turn后重建也只支持所测顺序依赖。摘要可遗漏确切日期，传播还可能引入相似词汇的干扰证据；构造、重摘要、embedding、全节点打分/传播与生成评价都计费。跨度或质量失配时减小传播、保独立leaf匹配并回读原utterance，不让较高平均QA或一次局部省费批准无限记忆增长。<!-- source-family:SF-2026-ARXIV-2606-04555 -->

两层损失还可用同一consumer的有界needle实验分账：先直接提供raw needle，再用该needle经过constructor后的memory替代，最后运行完整检索路径；前两者的差揭示构造期间的信息丢失，后两者的差暴露读取链的额外限制。[BabyAI的受限对照](https://arxiv.org/html/2602.22769v1)显示有的方法先在construction明显退步，另一些还在retrieval阶段损失，故仅增top-k不能修复已经删除的state。Oracle needle只给离线诊断，线上仍须真正定位；阶段accuracy差不是可相加的因果贡献，默认embedding/index不完全匹配、同源Qwen judge和reader误差也限制归因。“causality graph”只是抽出的关系候选，不签真实因果或无损保存。三条测量链、graph/索引与程序搜索都付费；分母、支持或构造保真不清时回读原trajectory、普通summary/raw与直接claim gate，不把一次诊断自动提交memory修复。<!-- source-family:SF-2026-ARXIV-2602-22769 -->

仅把失败标成 construction 或 retrieval 仍是粗粒度诊断。若 Memory pipeline 已显式表示 extraction、storage、
retrieval 与 answer nodes，可以在冻结输入和版本后做 bounded counterfactual intervention：绕过某个 node、替换其
observation，观察最终 verdict 是否变化。这样可把“在 trace 中出现”与“对 outcome 有影响”分开：

```text
frozen memory execution graph
→ bypass / substitute one node
→ replay downstream under the same versions
→ compare outcome and observation attribution
→ propose repair at the responsible boundary
```

Intervention cost 随轨迹长度增长，多个错误可能相互遮蔽，LLM judge 与替代 observation 也不构成因果真值。
因此它适合 failure triage 和 regression hypothesis，不应自动触发 Memory patch。MemTrace 的受限实验支持这种
诊断分层，却没有证明跨系统、长期 side effect 或生产并发下的 attribution 已解决。

派生答案的诊断还可沿事实和规则的依赖展开，而不只干预pipeline节点：在有可执行reference的受控历史中，按同一cutoff生成gold状态DAG，分别用父问题留下的context与针对该状态重新检索的context回答逐节点probe。目标式提问可答、原context不可答，只支持行为上的漏取；仍不可答的事实/规则与输入已对却算错的派生状态另记，不能据此窥见内部已存内容。[受限派生状态对照](https://arxiv.org/html/2610.25373v1#S4)再沿DAG分别重用自身targeted答案或替换错误leaf为gold，检验哪些错误在辅助分解下可恢复，不把恢复率授为线上自动修复或唯一因果归责。跨checkpoint的refresh与preservation都须以之前答对为条件，隐式依赖变化不能只查新记录是否直接写了新答案。Gold构造、全部额外probe/重算、ingest与真实查询次数均计费；没有可执行reference、来源完整性或净预算时，保留原trajectory、受控gold注入和人工核验，不由诊断标签自动写回Memory。<!-- source-family:SF-2026-ARXIV-2610-25373 -->

### Retrieval 之前还有 Retention / Admission

把 failure 分成 construction 与 retrieval 仍漏掉了一道更早的控制面：在容量受限时，哪些已构造的 memory
blocks 获准继续存在。完整路径应写成：

```text
construct candidate memories
→ retain / admit under a bounded budget
→ retrieve among eligible blocks
→ reason and act
```

若 retention 只看当前 query similarity，直接描述答案的下游 block 往往得分较高；真正使它成立的前置事实可能
因为用词不同而较弱对齐，先被淘汰。此后即使把 retriever recall 调到 100%，它也只能在 eligible set 中搜索，
无法取回已经被驱逐的 prerequisite。这解释了为什么“检索没找到”有时不是 retrieval algorithm 的问题，而是
admission policy 提前改变了可检索世界。

仍看 T-42，假设只能留两条：一条给超时数值，一条给适用的服务与版本，第三条把第一条换了个说法。若按“超时是多少”打分，第一和第三很可能共同胜出。此后即使检索器把库中两条全取回，也只能答出数，不能证明适用于 A。若允许保留，把第二个位置给范围条款，才可能还原完整判断。若条款按规定不得保存，再高的依赖权重也只能提示下次重新查证。

Dependency-aware retention 可以从高 utility block 沿显式 dependency edge 做有界传播，为直接 prerequisites
保留部分预算：

```text
query-facing utility
+ bounded prerequisite propagation
→ retention score
→ auditable eligible set
```

它解决 indirect evidence 被 similarity-first eviction 的问题，也引入 graph extraction error、维护成本与预算
挤占：错误边会保护无关记录，传播太深会退化成“几乎什么都保留”。因此依赖保护必须限制 hop、fan-out 和 budget，
并分别测量 prerequisite survival、retrieval recall、最终 task outcome 与额外存储/延迟。

这条证据目前来自四类 synthetic dependency templates、两种 encoder、三种 retention policy 与 15 seeds，支持
“中间预算下的直接 prerequisite protection”这一机制，不证明开放世界 dependency extraction 或生产长期记忆
已经解决；one-hop rule 也会漏掉更深链条。历史短、事实与 query 直接对齐或容量充足时，similarity、recency
甚至 append-only archive 仍然更简单。

Eviction 也必须沿 dependency closure 进行。删除一个看似低价值的 prerequisite，可能让仍保留的 summary、plan 或 derived skill 失去可重建依据；memory owner 应先追踪依赖者，选择级联失效、重新派生或保留最小支持集。它比独立 item 的 LRU/LFU 昂贵，却防止后续 retrieval 返回“有结论、无前提”的孤儿状态；无派生关系的短期 cache 仍可用简单淘汰。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20400 -->

只比较 memory budget 与最终准确率，还无法知道错误发生在写入、淘汰、检索还是 reader 使用阶段。一个可执行的
counterfactual 是在同一 query 上把 gold evidence 重新注入 read-time context：若答案恢复且证据已被淘汰，才支持
不可逆 eviction loss；证据仍在但原运行漏取，属于 retrieval failure；重新注入仍答错，则是 reader/utilization residual。
这种 decomposition 不选择最佳淘汰 policy，却能避免把“检索没找到”误写成“记忆已经被永久破坏”。

恢复实验增加 paired rerun 与 gold-evidence oracle 成本，并依赖 benchmark 标注、reader/judge 与 injection protocol。
`arXiv:2609.08279v1` 在 LongMemEval-S、两种 reader 与三个预算上展示该 instrument，并明确 top-k retrieval 与
forced-gold injection 的结果不能直接混比；研究只覆盖单一 benchmark、一个 primary judge，matched-accuracy 分析也没有
分辨出被测 policy 的稳定差异。因此生产 memory 仍需同时报告 evidence retained、retrieval regime、restore outcome 与
最终任务结果，低风险短会话才可只看平均准确率。

<!-- source-family:SF-2026-ARXIV-2609-08279 -->

### 个性化更新与事实可靠性是两套策略

用户在行动前澄清需求，与在看到结果后修正偏好，写入语义并不相同。前者缩小当前 action 的歧义，后者可能使旧 preference 失效。Memory service 因此不能把所有 feedback 合并成一段 persona，而应保存：

```text
feedback source and consent
+ preference scope / subject
+ valid time and expiry
+ action or outcome that triggered it
+ supersedes / conflicts-with relation
```

参数化个性化也必须分离“用户事实”与“如何使用事实”。如果每位用户都持有一整份 LoRA，身份内容、推理能力与 base-model drift 会混在同一不可寻址对象中，撤销和迁移都很困难。一种更清楚的边界是把用户内容写入局部、hash-addressed rows，共享 adapter 只承载通用 reasoning；memory service 持有 row identity、consent、版本与删除，模型只在明确用户作用域中读取。

这种表示减少 per-user adapter 成本并允许组合，但新增 hash collision、row growth、base migration 和删除证明问题，也不能保证任意事实都能忠实写入参数。需要来源追踪、频繁更正或强删除证明时，external memory 仍是主路径；parametric row 只承担低延迟、受限的派生状态。

若用户的历史会逐期变化，adapter 更新与外部 history 保留还应分成三次判断。更新前，用旧 adapter 相对 base 的解释不足及 base likelihood 形成本期训练候选；更新后，再用新 adapter 对这些候选与旧 buffer 的并集重评分，决定哪些残差仍保留给未来检索；当前 query 到来时，才由 relevance gate 决定哪些记录进入本次 context。三个步骤消费不同人口和模型 revision，不能由“值得更新参数”推成“值得永久保存”，更不能由“被检索到”推成当前事实。[受限个性化分支](https://arxiv.org/html/2601.09974v1#S3)中的旧 buffer 供推理读取，不是回放进训练；它在有相关 history 时，让同一 adapter 在共享已提交 prefix 上形成有/无检索两份概率分布再混合，不是相加 raw logits，也不是两个模型提供独立真值。<!-- source-family:SF-2026-ARXIV-2601-09974 -->

这条路线增加更新前双模型打分、更新后重评分、每用户 adapter 管理，以及检索分支每步额外 forward。只训练一部分数据不证明全链净省；likelihood mismatch 也可能来自暂时噪声而非真实偏好变化。作者未独立标注真实 drift，跨用户与时期汇总的阈值不能直接当成部署时在线校准；同训练数据比例的随机选择、buffer policy 与 query gate 的局部结果也并非每个指标都占优。应绑定原始 history、adapter、buffer 与 threshold revision，另验旧偏好保留和当前任务效用；误筛、adapter 漂移或双路成本失配时，关闭自动更新或 retrieval mix，保留固定 adapter、静态历史检索与原记录回读，不让残差分数批准事实写入。

用户派生状态还可以保存为激活方向，而不更新adapter或每次把历史重放进prompt：在同一层、读取位置和pooling规则下，将一个session收到反馈后的最终assistant reply状态减去该session初始reply状态，再跨session等权平均，尝试消去任务差异而保留可重复的偏好分量。[受限反馈steering分支](https://arxiv.org/html/2611.02667v1#S4)的All只取每session最后一次位移，不是平均所有turn；部署向激活加带强度的方向，需要白盒访问，vector仍是用户历史派生的状态，必须绑定checkpoint、层/site与抽取协议。它不保证每turn效用递增，一个方向也不足以表达相冲突或条件化的偏好；无history/profile prompt不等无历史、无隐私或迁移成本。完整pipeline仅40个profile驱动的模拟用户，judge读取同profile，受限matched/mismatched及反向干预支持局部方向性，却未排除共同先验；不同候选池的Elo不能拼绝对收益，更不等真人满意度或真实安全。反馈收集、激活抽取/保存、layer与强度选择、全部judge和原任务/安全回归均付费；偏好不稳定、用户/模型坐标不匹配或质量失配时保留显式可编辑profile、普通历史或关闭steering，不由参数冻结批准事实与动作。<!-- source-family:SF-2026-ARXIV-2611-02667 -->

文档级 parametric memory 也不必压进一个 monolithic adapter。可以把每份文档编译成带 semantic type 与 provenance key 的 micro-LoRA atom，由 query router 只选择候选 atoms、composer 形成 query-specific adapter，冻结 base model 再执行。Atom identity 必须绑定 source revision、compiler、base-model revision 与组合顺序；router 只拥有选择 proposal，memory service 保留来源、撤销和冲突处理。

细粒度组合减少整文档重训和无关参数干扰，却新增 router miss、atom conflict、组合非交换性与 base migration。来源需要逐句引用、文档频繁更新或组合校验失败时，应回退原文 retrieval/完整 context；有限 QA 结果不能证明参数原子忠实保存全部文档事实。
<!-- source-family:SF-2026-ARXIV-2606-12400 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2606.19172 -->

自动 merge 可以减少下一次询问，却会引入 stale preference、过度个性化和错误持久化。高风险或跨域偏好仍应请求确认；用户摩擦成本也要与 task outcome 一起评估。PAHF 的双反馈实验支持“行动前 clarification 与行动后 correction 应分层”的机制，但其 persona simulation 和理想化 regret 假设不证明生产用户偏好可以自动成为真值。

事实型 Memory 的 confidence 也不能只由 embedding similarity 或邻居投票生成。一个可审计的读路径应先检查 source calibration、fact valid-time、独立 corroboration、contradiction 与 supersession，再按 action risk 决定 answer、ask、abstain 或升级。静态 heuristic score 可以作为排序特征，却不是校准后的 truth probability；任何源记录变化都应触发受影响派生记录的重算或失效。MMA 的实验支持把 post-retrieval reliability 与 selective action 独立出来，同时也显示不同冲突密度和 multi-hop 条件下没有单一 consensus 规则占优。

仅检索到更新 evidence 还不等于已经知道当前事实。新记录可能只证明旧 default 失效，却没有给出可信替代值；
跨属性传播还可能让一条局部更新使多个派生结论过期。Memory read path 因而需要把 retrieval 与 adjudication
分开，并允许显式的 unknown-current state：

```text
retrieve old claim + newer evidence
→ determine co-reference / affected attributes
→ ACTIVE | STALE | UNKNOWN_CURRENT | CONFLICTING
→ answer, abstain, ask or acquire fresh evidence
```

这比 newest-write-wins 成本更高，需要 entity/attribute identity、valid time、dependency 与 supersession；但它避免
把“知道旧值不再可信”伪装成“知道新值”。在 append-only 历史、低风险说明或明确 authoritative overwrite 的
场景，简单版本选择仍合理。STALE 的作者实验只支持其受控数据中显式 adjudication 优于若干 memory baselines，
不证明开放世界 co-reference、truth resolution 或生产并发已经解决。

### Memory Visibility 是固定协议，不是模型的临时选择

在决定怎样压缩之前，还要先规定 **哪些记忆在运行时可见、由谁写入**。把全部 transcript 持续追加到 Prompt
最忠实，却让 Context、噪声和 prompt-injection surface 无界增长；只保留最终 summary 最便宜，却会丢掉失败证据
和恢复路径。一个可审计的中间设计，是把 memory visibility 做成固定协议而不是模型临时决定：

```text
L1 current task and immutable protocol state
L2 retrieved declarative rules with provenance
L3 recent episodic summaries and active artifacts
L4 validated reusable skills
L5 immutable archive, hidden by default but recoverable
```

层级不是价值排名。`L1/L2` 可以固定 schema 与预算，`L3` 按 episode 更新；只有 post-run writer 在 verifier
通过后才可修改 `L4`，原始 observation 和完整 trace 则进入不可变 `L5`。正常路径受 bounded retrieval 控制，
发生 retrieval miss、stale rule、summary loss 或争议时必须能回到 archive。这样获得可预测的 prompt budget、
mutability boundary 与逐层 ablation，代价是 writer governance、跨 backbone transfer 和错误分层。短任务、强缓存
或逐字取证仍适合直接使用 raw transcript。AgenticSTS 的小样本实验只支持这种 typed visibility contract 的
可审计价值，不证明其固定层数、冻结 skill store 或结果可以泛化到不同 harness。

### 从 Failure Trace 到 Procedural Rule：压缩必须保留适用边界

直接检索成功或失败轨迹的优点是证据完整，缺点是重复步骤、偶然细节和 Context 成本都会随历史增长。
一种更进一步但风险也更高的路线，是从失败中提出可复用的 atomic rule，再按描述长度与解释失败的能力
做 consolidation：

```text
versioned failure trace
→ propose scoped rule
→ encode tool / precondition / action / exception fields
→ evaluate correction value against rule complexity
→ prune, merge or supersede
→ retrieve as advisory procedural memory
```

这类规则库的 owner 仍是 Memory/Policy layer，而不是模型权重或 authoritative workflow。压缩得到的
“调用工具前先确认单位”可以减少重复错误，却也可能把某个旧 API 的局部约束推广到新版本。规则身份
至少应绑定来源失败、tool/schema revision、适用 scope、extractor/judge、验证集、置信度和 supersession；
检索时先做 authorization 与 tool-version filter，再做语义排序。规则冲突、过期或证据不足时，系统应回到
原始 episode 或当前 tool contract，而不是让压缩结果覆盖事实。

MDL 一类目标可以在受限数据上平衡 rule-library 长度和失败纠正率，但它不证明 greedy consolidation 找到
全局最优规则，也不证明规则解释了因果机制。它真正补充的是一条设计原则：**procedural memory 的价值
不是压缩率，而是能否在明确 scope 内减少可复现失败，同时保留撤销和回到原始证据的路径。**原始轨迹在
审计、低频异常和高风险 tool 上继续成立；只有高频、可验证且可回滚的经验才适合升级为派生规则。

如果派生规则要从“供模型参考的经验”升级为可执行的动作过滤器，还需要独立的准入步骤。失败轨迹可以提出Python谓词，但规则写得可运行并不证明它正确。一个有限样本策略先把全部已观察到的有效执行动作作为正例池，包括尚未完成任务的轨迹中的有效动作：任何规则只要误拒其中一个正例就淘汰；对剩余规则再按能排除的失败动作做贪心覆盖。这样把规则提议与晋升权分开，避免只看解释了多少失败而忽略误拒正常动作。代价是保留正负样本、运行候选规则以及维护环境/schema版本；训练池零误拒既不是新状态上的soundness，也不是对未观察有效路径的保证。

过滤器的评价也必须保留任务结果。更少invalid action可能同时意味着放弃必要探索或错误约束正常步骤；不能把invalid率下降直接当作成功率提高。`2604.02734v1` 的受限对照恰好出现更低invalid率但较低成功率，说明两者必须分账。规则拒绝后的重提议还应有独立执行合同：作者实现达到重提议上限后仍执行最后一个proposal，并非fail-closed。这不赋予规则库执行授权；高风险动作的停止、人工接管和提交Gate仍交给Tool/Workflow owner。规则未覆盖、环境变化或误拒代价高时，回退advisory memory与当前工具合同比强制过滤更合理。<!-- source-family:SF-2026-ARXIV-2604-02734 -->

Procedural memory 还可以保留未成功的 unit function，而不只压缩已验证成功的 procedure：保存当时环境、plan/action replay、探索 policy 与有限重试的失败记录，检索命中后只向 runtime 提议提前停止。[OSExpert 的有限对照](https://arxiv.org/html/2603.07978v1)把这种 failed entry 与单次生成整 plan 的小 planner 配合，但 action 仍逐步读取当前截图，执行失败仍回一般 planning；失败缓存不是环境不可解或整个应用能力边界的证书。初始 UI 子集、人工定义的 fine-grained primitive 和模型 feedback 都限制所知范围，算法中的 requeue 也不能仅由局部 R 解释为全局重试上界。应分别验停止节省、false-stop 与终态 task outcome；更短的成功/失败混合耗时，不证明成功条件下更快或质量无损。Reset/replay、全部探索与验证、primitive、planner 训练、cache版本维护和 fallback 均计费。UI、policy 或任务范围变化时重验失败标签，误拒或证据不足时回原逐步 agent、较宽有界探索或人工处理；Memory只提供停止依据，不拥有执行/安全提交权。<!-- source-family:SF-2026-ARXIV-2603-07978 -->

评价工具图记忆时，还要控制继续尝试的策略，而不只保持工具集合和经验数据相同。[一组受限反侧对照](https://arxiv.org/html/2610.21571v1)加入随机建议、无建议及无图但鼓励继续尝试的条件，表明额外探索可能解释部分被记给图结构的收益。正确的下一工具也没有指定调用必要性、依赖与参数。随机对照不是严格等算力证明，负结果更不等于所有图无用；稳定依赖下图仍可能值得维护，但构图、摘要、额外调用、错误建议与最终任务结果须共同比较。缺可靠增量时，简单 advisory 经验和有界重试仍是基线。
<!-- source-family:SF-2026-ARXIV-2610-21571 -->

### 先分解 Memory 组件，再判断 Graph 是否值得

“Graph memory 比向量或 summary 更好”往往同时改变 extraction、representation、organization、maintenance、
retrieval 与 answering，最终分数无法指出收益来自哪一层。更可靠的对照要先固定一个组件模型：

```text
source episodes
→ extraction / representation
→ organization and index structure
→ maintenance operations
→ retrieval policy
→ answering policy
```

Graph 在关系稳定、multi-hop traversal 高频且边可维护时提供显式结构；代价是 extraction error、schema drift、
stale edge 和更复杂的删除传播。Raw session 或 summary 在历史短、更新率低和审计优先时更简单；embedding
retrieval 在关系结构并非主要信号时也可能足够。受控实验若只证明某些 component choice 的影响大于 graph
structure，结论应是“先定位贡献层”，不是“Graph 无用”。平台因而应分别记录 representation、index、
maintenance、retriever 和 answerer 的版本，并做逐组件 ablation；否则一次 graph 升级会把多个状态变化
混成无法解释的系统回归。

组件优劣还会随 workload bottleneck 改变。Exact evidence、远距离关联、temporal update、high-QPS query 与
长期 capacity 不会选择同一 Pareto 点；因此 Memory EvalSpec 应同时冻结 source history 与 query distribution，
再分别观测：

```text
representation / storage fidelity and cost
→ extraction coverage and provenance loss
→ retrieval / routing recall, distance and latency
→ maintenance update, conflict and consolidation correctness
→ answer use under the same model and budget
```

Raw extraction 在 exact fidelity 重要时可能优于 aggressive summary，flat embedding 在局部高 QPS 时可能优于
agentic router，localized update 在频繁变更时可能优于 global consolidation；这不是相互矛盾，而是瓶颈不同。
MemoryData 的统一 testbed 为这种 module×workload 归因提供实验性证据，但未冻结所有 provider/dataset，也没有
覆盖 concurrent write、ACL/delete、crash recovery 与 production SLO。它支持的是“先定位组件 owner”，不是
任何一种 Graph、Vector 或 Summary 的全局排名。

组件分解并不意味着每层都必须独立手工选择。当任务需要的字段、读写操作和模型使用方式互相制约时，只调整检索提示可能无法改变真正的瓶颈。一条条件路线把 schema、storage/read-write logic 与 workflow instructions 组成同一个可执行 memory program，再联合搜索：反思者从轮换验证轨迹提出代码和指令 patch，固定验证集用于比较候选，编译、工具白名单、mock 输入及时间/输出限制先淘汰不可运行的程序。这里变化的是设计空间，不是运行时事实权威；固定验证集仍参与选择，不能同时作为独立发布证明，程序可执行也不证明检索正确、权限正确或跨任务泛化。选出的程序、schema、依赖和使用指令应作为一个版本化 artifact 接受 held-out 评价，而不是让在线反思直接覆盖生产 memory。

联合搜索用离线试错换取任务适配，成本必须同时包括重新入库、候选执行、反思、评价和环境交互，不能只计算最终每次查询增加多少调用。[M* 的受限实验](https://arxiv.org/html/2604.11811v1)用静态25项选择和每轮5项反馈、20轮演化；LoCoMo 构建与评价报告约5.1小时，ALFWorld 加环境交互约100小时，而最终程序每次查询额外调用约0～2次。两本账不能互相抵销，更不能由平均结果推出全部配置或困难切片改善：作者的不同任务最优结构不同，跨任务迁移常退步，部分原方案仍更好。稳定、低频或验证样本不足的 workload 继续使用手工 schema、flat retrieval 或原始 episode；只有重复调用规模足以回收搜索成本、且独立测试与维护预算成立时，才采用搜索后的专用设计。<!-- source-family:SF-2026-ARXIV-2604-11811 -->

搜索历史还须区别冷启动参考与本轮实验观察：已有文献形成初始知识库，帮助选择第一批proposal；每次真实实验结束后，再把完整结果与分析写进持续搜索的context，不能以旧文献或流畅分析代替本次测量。这两份信息有不同来源/更新职责，raw日志可恢复也不等已提取下一实验所需的判断。[ASI-Evolve的受限消融](https://arxiv.org/html/2603.29640v1)观察到移除prior较慢冷启、移除分析后持续改进停滞，但没有控制全部token/call/wallclock，不能认证分析器唯一因果或所有架构搜索胜出。文献整理、所有候选实验、分析/持久化、筛选与放大验证全部付费，只展示选中winner又不授全候选或OOD性能。来源、分析或评价失配时回读raw结果、使用手工prior/固定搜索和独立held-out验收，不让派生结论批准生产更新；最终程序/schema与实际执行仍由原owner验证。<!-- source-family:SF-2026-ARXIV-2603-29640 -->

### Derived Graph 更新必须沿 Evidence Dependency 传播

依赖边表达的是“这个派生结论采用了哪些支持”，不是世界的因果律。例如一条摘要采用旧默认语言，它应在该偏好被更正后重算；另一条只记录“当时那封邮件使用英文”的历史记录，却未必失效。传播因此必须同时核 scope、时间与替代支持，不能简单把图上所有后代都删掉。

再给 T-42 制造一次更正。假设原资料第 7 版写着 30 秒，摘要据此写成“服务 A 用 30 秒”，助手又按摘要起草了处置说明。现发布勘误，第 8 版把同一生效期的数值纠正为 20 秒。若只按关键词找“30 秒”，既会误伤服务 B 的同值记录，也会漏掉只写“沿用上次超时”的草稿。要找的是依赖第 7 版这条断言的读者。

可以从第 7 版反查摘要，再从摘要找到草稿和缓存。先停止把这些旧结果当作现行依据，再按原文、摘要、草稿的顺序逐层复验。若有读权且没有冲突，用第 8 版重建，连同新的父版本一起发布。若只收到“原值有误”，就只能撤下 30 秒，不能补出 20 秒。若服务 B 的数值有独立来源，不应改变。已发出的工单也不会因为草稿重建而被改写。

Flat append 能保留历史，却会让更新后的事实与依赖旧事实的 conclusion 同时可见；全量重建最清楚，但长期
Memory 的成本会随规模增长。Graph memory 的真正增量不是“多一个图数据库”，而是把 source evidence、derived
unit 与 dependency edge 作为可维护状态：更新时先定位受影响 support subgraph，只保留仍有有效证据的派生结论。

```text
new or corrected evidence
→ entity / source identity resolution
→ affected support-subgraph localization
→ rewrite units and dependency edges
→ invalidate, supersede or retain derived conclusions
→ preserve old version for audit / rollback
```

这需要 writer 拥有 provenance、valid time、dependency revision 与 atomic publish；reader 只能消费同一 committed
graph version。错误 localization 会留下 stale edge，过宽传播又退化成全量重建。HiGram 的离线 LoCoMo/MemConflict
实验只支持 coarse-to-fine localization/update 的受限价值，未覆盖并发、delete、恶意更新和 rollback。历史短、
关系弱或审计优先时，raw episode/summary/flat retrieval 仍更简单。

发现哪条图记录应重验，也可以先从结构冲突出发，而不假定已有fault ID：逐观察记录边的delta及其来源，在两条路径给出不相容关系时，提出分歧路径上的候选边，再以可达、冲突和历史使用的影响代理排序，修订后重新检查。[这一受限修图分支](https://arxiv.org/html/2510.04195v1#S3)只给出定位与处理次序的启发，不证明排序最高的边就是错误原因；错误边也可能没有任何冲突，双向、单方向唯一或空间排他须先符合声明环境，不能强套动态门和楼层。Delta要能回指原观察、完整初态及应用次序，撤销记录只恢复选定图版本，不撤销现实副作用或自签并发事务。冲突数变化、修后子群正确率、全部输入正确率与修复调用量应分开验，更多联合模块仍可能多绕循环而非更省费。全部构图/扫描、候选排序、历史重建、修复与新冲突检查及独立环境核验均计费；定位、来源或空间假设失配时，保留原观察、多版本/未知关系并重新取证或人工裁决，不由无冲突、可回滚或影响分数批准地图真实、路径可执行和完备最小修复。

<!-- source-family:SF-2025-ARXIV-2510-04195 -->

### Graph Memory 的 Relation 也需要 Provenance

文本 memory 的 provenance 常绑定到 node 或 source document；图结构写入还会通过 relation canonicalization、anchor merge 与 retrieval edge 改变后续可达内容。攻击者不必直接编辑图，普通交互中提取的冲突关系也可能经 canonicalization 合并到同一 anchor，再沿 retrieval channel 被其他用户读到。write admission 因而必须验证 node 与 relation 的共同来源，记录 canonicalization/merge decision，并让删除或回滚能追踪派生 edge。

关系级 provenance 改善可审计性，却增加存储、去重冲突和查询开销；schema 稳定、单 writer 且低风险时，node-level provenance 仍可作为简化路径。任何自动 merge 都不能因“图上连通”获得事实权威。[受限证据：arXiv:2605.09033v1]

<!-- source-family:SF-2026-ARXIV-2605-09033 -->

依赖传播还先要回答边从哪里来：共同实体、相邻时间或语义相似只适合找候选，不足以证明下游判断真的依赖上游。可把方向、关系与来源保留为候选，再在声明的证据窗口内询问“移去这个前提，其余支持不变，下游是否仍成立”，分别提出严格依赖、弱支持或无依赖；[StateGraph的受限验证对照](https://arxiv.org/html/2611.02912v1)支持在交互历史恢复support edge时增加这道检查，而非把成熟依赖传播重新命名。严格只相对于当时可见支持，修订时仍须查后来出现的独立且同scope支持，不能沿可达边一律作废；同一模型提出并核验的反事实仍可能共同出错，条件闭包也不证明这些边为真。小型构造集及重复次数未留存的点估计不认证任意长历史，原版本亦未报告动作决策验证。候选检索、关系核验、独立支持搜索与全部级联均计费；边、scope或来源不清时保留Unknown、原证据与人工重验，让下面动作前的依赖检查继续独立负责提交条件，不把图连通或模型自认一致当事实与执行权限。

<!-- source-family:SF-2026-ARXIV-2611-02912 -->

维护派生图还留下一个执行端的问题：新事实已经送达，不代表缓存的计划已用它重新推导。计划应保存实际采用的不可变 parent IDs，工具封装声明影响待执行动作的依赖集合，executor 再将这些 parent 追溯到相应 owner 的当前 head。缺失依赖、owner 不可达或版本变化时，应阻断或重新规划并复验，而不是把最新记录放进 Context 就继续执行。这里复用的是依赖验证思想，不是让模型自行证明“我参考了最新信息”。

这项检查只建立记录的验证点条件：多个 owner 的回复不是原子快照，也不封闭检查与外部副作用之间的时间间隙；外部提交仍由[工具执行](./78-tool-calling.md)与[Workflow](./81-workflow.md)的事务或补偿边界负责。完整依赖声明是前提，少报会漏掉失效，过报会退化成全量同步。低更新率下主动同步仍可能更便宜；高更新率、稀疏依赖才更可能从动作前按需验证获益。[PlanFence v1 §3–6、Appendix B–C](https://arxiv.org/html/2609.03340v1)提供受控实例，不证明自然事故率、恶意 owner 容错或生产事务安全。

### 从自身 Experience 到 Search-derived Skill，必须经过独立 Held-out Gate

只从自身成功轨迹抽取 Skill 受模型当前知识边界限制；每次都访问外部 search 又增加成本、许可和新鲜度风险。
一种中间路线是分别学习何时 search、怎样形成 query、哪些 evidence 足以编译 Skill，并在禁止 search 的 held-out
run 中验证 Skill 是否真的可独立复用：

```text
search trigger → evidence acquisition
→ provenance-bound candidate Skill
→ held-out no-search execution
→ publish / reject / supersede
```

Search result 不是 Memory truth，candidate Skill 也不是 Workflow authority。Owner 必须保存 source/license、query、
compiler/judge、tool revision、适用 scope 与 delete/supersession；missed trigger、poor query、hallucinated rule 和
web poisoning 都是新增 failure mode。Search2Skill 的作者实验提供这条分责的实验性证据，不能证明开放 Web、长期
漂移与 adversarial source 已解决。静态 curated Skill 和按需 search 在高风险、低频或 provenance 不闭合时仍成立。

### Skill 的持久化证书必须限定检索范围

持久 skill 的验证范围还必须跟部署检索范围一致。对某一任务家族有效的编辑若写入全局 memory，后来无关任务也会读到它；即使写入时有独立执行 Gate，也不能证明全局适用。更稳健的路径是把任务家族、证据、旧版本与适用前提附着在记录上，先按家族检索，再由当前 workflow 验证使用；跨家族复用须另取证而非继承局部证书。它减少交叉干扰，却增加路由错误、边界过窄和重复维护；任务单一、已全域验证时全局记录仍更简单。作者的一个冻结模型、有限 code-repair 家族和 27 条 12-round stream 支持局部改进，不证明开放任务下零误用。<!-- source-family:SF-2026-ARXIV-2609-29144 -->

### Bitemporal Memory 把有效时间与写入时间分开

例如周五才收到一条“默认语言从周三起改为英文”的更正：它的有效起点是周三，系统获知时间却是周五。“周四实际应采用什么”和“周四系统当时知道什么”是两种查询。下面的两条时间轴正是为保留这种差别，而不是给同一个 timestamp 换两个名字。

时间身份还要显式表示 `supersedes` 关系。`valid_time` 说明事实何时在外部世界成立，`transaction_time` 说明系统何时知道它，revision edge 则说明哪条旧判断被哪条新证据替代；只按最后写入覆盖会丢失迟到数据和可追责历史。查询默认选择当前有效视图，高风险 action 仍可回看完整链。它增加索引与冲突解析成本，却避免“最新记录”等同于“当前真相”。<!-- semantic-body-binding:SF-2026-ARXIV-2608-20685 -->

把这个例子展开成一次查询。假设更正前的记录是“默认中文”，周五才提交新证据。要回放周四当班人员看到的状态，先把系统时钟截到周四，只能取到旧记录；再查周四适用的值，得到中文。今天复盘周四应当用什么，则把系统时钟放到更正提交之后，再查同一个周四，得到英文。若改查周二，即使今天已知更正，仍应得到中文。两次过滤分别阻止未来证据倒灌进历史判断，以及迟到更正覆盖它本来不适用的日期。

最后写入覆盖旧值在“只关心当前状态、没有迟到事实”时最简单；但把这两条时间线压成一个 timestamp，会让迟到更正看起来像最新事实，也会在回放历史视图时静默改写过去。

```text
immutable entity identity
+ versioned content
+ valid-time interval
+ transaction-time interval
→ as-of-world / as-of-system query
→ supersede without erasing prior version
```

双时态状态使 time-travel retrieval、迟到更正和审计回放可表达，但它不自动决定哪条冲突事实可信。Writer 仍需拥有
source provenance、retroactive-correction authority 和 overlap policy；index/materialized view 必须跟随版本更新，
否则 authoritative store 与检索结果会短暂分叉。只需当前偏好、错误代价低且历史审计无意义时，单版本状态仍更便宜；
法律、配置、身份和长期 Agent Memory 中的事实会被追溯修正时，valid time 与 transaction time 才应成为状态 identity。

版本状态还应先由完整、已提交的版本组确定，再交给相关性 Top-K；若只在召回结果内选“最新”，漏召回的新记录会让旧项误作当前。[TEM 的受限组织分支](https://arxiv.org/html/2610.21900v1)保留历史项并携带状态及来源顺序，允许 query 选择当前或历史视图；摄入序号却不能替代有效时间，同序冲突仍需显式处理。完整版本组维护和构建付费，标签在状态问答中的局部收益不能外推到所有长期对话；版本资格不足时保留原始 provenance、双时态查询与明确 unknown，不让检索排序自行改写事实状态。
<!-- source-family:SF-2026-ARXIV-2610-21900 -->

版本化存储还须把当前视图、历史候选与实际消费分开：稳定item下的不可变revision保存证据快照，可变tag指出选定视图，supersedes和来源边保留更正链；但历史revision仍可为回顾查询保留活跃tag，检索分数也可能把旧判断排在新判断前面。一条[图原生记忆的受限案例](https://arxiv.org/html/2603.17244v1)就返回了分数更高的旧偏好与较低的新偏好，再由消费者根据时间元数据选择。能定位版本不等于已经裁决冲突；用于当前行动时应回指所消费的revision及其可见性/有效性依据，历史查询则显式保留as-of意图，不能用最高相关性静默替代当前权威视图。<!-- source-family:SF-2026-ARXIV-2603-17244 -->

这一分支还在写入时生成假想未来情境和事件摘要作检索线索，再以embedding预筛同item的siblings，让消费模型从结构化metadata选择；假想情境不是未来事实，提取的后果不是因果证明，模型重排也不取得写入或执行权限。它增加增强、索引、候选输入、模型选择与回归费用，复用已有调用或并行生成不等零成本。有限评价尚未在同人口隔离各增强贡献，旧revision排名、同源抽取/判分和持续consolidation偏差仍可失准；保守删除限额只限制单轮损失，不认证记忆真实。版本冲突、来源或预算无法核验时，保留原始episode与完整更正链，回退显式版本解析、普通原文检索和独立内容核验，不由图结构、融合分数或更高recall签发答案正确性。<!-- source-family:SF-2026-ARXIV-2603-17244 -->

### 从纠错写入到全局历史快照：Rollback 必须分离选择与恢复

自然语言 undo 只能提出目标 version；确定性 ID restore 才能移动 authoritative HEAD。Whole-memory snapshot 可以恢复已暴露于后续事实后的内部一致视图，却不能撤销已经提交到工具或外部服务的副作用。线性历史、single-writer 与 best-effort retrieval-index 同步是该方案的成立边界；需要 branch/merge 或高并发时，应升级为显式版本图与事务协调，而不是让 resolver 同时拥有选择和提交权。

### Memory Transaction Boundary 同时约束 Admission、Visibility 与 Recovery

Storage atomicity 不能证明候选事实由 source 支持。一个更强边界先由 source-bound admission 接受或拒绝 patch，再由 chronology/conflict policy 声明可见版本，最后由 durable before-image 与 invariant check 恢复完整 application state。Answer model 不拥有 commit；该边界也不证明 semantic truth、并发故障或物理介质损失已解决。

生成式提取移到后台后，还要把 durable accepted、原始cell已提交与派生episode提取完成分开。`202 Accepted`可以只表示请求已进持久队列，并不表示新事实已可检索；若cell写入并消费buffer后，请求超时又取消提取，就会留下有原始记录却永远无派生结果的状态。[一个记忆运行时的修正](https://github.com/EverMind-AI/EverOS/releases/tag/v1.5.0)因此只让timeout约束写前锁等待和边界判定，写后提取由独立责任继续，并对同session的add/flush维持顺序。队列、状态查询和完成保护增加存储、后台工作及恢复成本；pipeline非原子时失败不能盲目重试，有限crash replay也不是exactly-once。应分别暴露失败与积压、保留原始证据并显式恢复缺失派生物；无法保证这一交接时，保留同步提取或只承诺原文已接收，不让成功回执认证记忆完整和内容真实。<!-- source-family:SF-2026-EVEROS-150-MEMORY-COMMIT -->

删除也要穿过同一条异步边界：清掉当前记录，不等于先前接收的提取任务不会把派生内容写回来。停写后再统一清理最容易理解，但会中断无关请求。[EverOS 的单对象删除](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0)可与派生写并发，因此派生文件的写入者须在持有 owner 写锁时重验来源仍存在；[范围删除](https://github.com/EverMind-AI/EverOS/blob/v1.7.0/docs/api.md#while-a-purge-runs)则拒绝该作用域内受控的新写入，丢弃已经接收但仍排队的作用域内任务，等确认时已在执行的任务结束后再清理一次。读和其他作用域仍可继续，因此须按存储逐层验收；一次失败也可能只删了部分记录，并不会回滚。未参加协调的后台写入、直接写文件及存储旧版本仍可能留下副本；确认流程不代替授权。这不是原子不可见或全介质擦除。若不能界定写入者和受影响存储，保留停写、显式对账及各副本单独验收。<!-- source-family:SF-2026-EVEROS-16-17-SCOPED-DELETION -->

跨实现验证还会暴露另一种缺口：每个返回对象的签名都有效，不代表整组结果没有被遗漏、重排或混入另一授权时期的对象。可移植的读取证明应固定 canonical bytes，把预期成员、顺序、请求、identity epoch、撤销状态与最终返回结果一起绑定，并从证据包之外取得 trust anchor。独立 verifier 对相同正反例返回一致判定，验证的是协议一致性，不是检索效用或内容真实性；这些检查也不能代替 online admission 或阻止管理员销毁数据。它增加编码、版本迁移和密钥管理成本，适用于需要跨服务复核读取与修改权限的路径，不必成为所有轻量 Memory 的默认格式。[可移植记忆完整性协议的受限案例](https://arxiv.org/html/2609.01235v1)

### 恢复记录不等于恢复未来计算

只恢复 Memory store 的旧版本，是一项有效且更窄的记录/视图恢复承诺；若 wrapper 还保留会话摘要、历史缓存或其他跨调用变量，同一份记录却可能产生不同的后续行为。因此，“能撤回一条记录”与“恢复了系统原来的计算状态”是两项承诺。后者先要声明恢复范围：固定模型及转换规则，把范围内所有会持续影响输出的交互状态纳入同一可序列化状态 $S$，而不是只保存用户界面显示的字段。这是在检查计算依赖是否完整，不是把模型参数或 KV Cache 重新归类为 Agent Memory。

这个条件可表为历史充分性：在固定参数 $\theta$ 与转换规则下，若两段历史得到同一 $S$，则对每一个允许且两边相同的未来输入过程，它们应产生相同的未来行为分布。只有此条件成立，且 edit/undo 精确恢复 $S$，才能推出行为分布恢复；匹配随机性、并使转移对给定随机性确定时，才进一步要求逐步 state 与输出一致。受历史影响的随机数状态及消费顺序也必须被保存或显式匹配，仅设同一个 seed 不够；同分布更不意味着两次独立采样的输出相同。恢复旧记录不能补救模型版本变化，也不能撤销外部工具的已提交副作用。

工程上可在 fresh process 中恢复声明的状态，固定模型、tokenizer、adapter/runtime 版本以及测试涉及的工具版本和外部输入，再比较下一 state、pre-decode output 及有界后续轨迹；这些控制是将固定转换与相同输入前提落实为测试。还应分别测目标编辑是否生效、无关行为是否保留、undo 是否恢复，以及是否存在未记录的历史通道。有限测试可以发现遗漏，不能证明所有未来输入；无法封闭环境、随机性或隐藏状态时，应只承诺记录/视图恢复，并沿工具状态查询与补偿路径处理外部影响。

<!-- source-family:SF-2026-ARXIV-2609-03797 -->

## 一致性与并发

假设两个设备都读到用户状态版本7，一个提交默认语言更正，另一个提交摘要维护。若它们各自把整份状态写回，后提交者可能抹掉前者的修改。`expected_version=7` 的 CAS 让存储只允许一个更新以该前态提交；失败者须重新读取并判断冲突，而不是把重试当作再次覆盖的许可。它解决的是丢失更新，不证明两份内容真实，也不自动使外部工具操作原子化。

若原资料和摘要分开存，单独比较摘要版本还不够。后台任务读了资料第 7 版，期间第 8 版生效，摘要自身没人写过，比较摘要版本仍会通过。要么把父版本也纳入同一次提交检查，要么把派生物按父版本分开存、读取时只接受匹配当前来源的那份。若当前来源无法核对，就不能把旧摘要标作现行。

多个 Agent steps 或 devices 可能并发写同一用户状态。若最后写覆盖，可能丢失更新；若全部 append，读取时会看到冲突。

可按状态类型选择：

- append-only event + derived view；
- optimistic version/CAS；
- typed state machine；
- conflict set + explicit resolution。

自然语言 summary 不适合承担余额、审批状态或 exactly-once side effect。关键业务状态应留在 authoritative transactional system，Memory 只存 reference 和解释上下文。

### 共享 Memory 需要分离选择性写入、访问权与事实状态

把所有 Agent observation 自动并入共享 Memory，协作最直接，却会传播误差、泄漏 tenant 信息并让多数重复记录伪装成多源共识。写入控制器应先判断长期 utility 与 provenance，RBAC/ABAC owner 再决定谁可读写，belief state 保存 competing claims 与证据而不是立即覆盖。选择性写入减少噪声，却可能漏掉以后有用的低频事实，因此需要可恢复 archive 与 periodic audit。

Memory 进一步可被建模为带观测反馈的受控过程：write、retain、retrieve、revise、delete 是不同 action，controller 根据任务 outcome 与干预证据更新 policy；治理层仍拥有权限、保留期和删除 commit。Learned controller 能适应 workload，却可能 reward hack、遗忘少数用户或删除尚未验证的信息。低规模、规则稳定或高风险数据继续优先 deterministic policy。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-20926:start -->
Memory validity 不是记录自身的固定属性，而是 query-conditioned fitness-for-use：同一条事实可能对一个请求仍新鲜、
对另一个请求已经冲突或缺少必要粒度。MemConflict 类 diagnostic 把 competing memory、query 与最终答案共同送入
受控对照，定位系统是在检索、冲突解析还是推理阶段失效。它增加成对构造和 judge 成本，且 benchmark 冲突不等于
生产世界真值；诊断不可校准时，应保留原始 source、显示冲突并请求外部证据或人工确认。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-20926:end -->

<!-- source-family:SF-2026-ARXIV-2607-09493 -->
<!-- source-family:SF-2026-ARXIV-2607-13591 -->

### 条件化机制分支与共存边界

共享存储并不是唯一的协作方式。若原始记录应留在各自 owner，系统可以只共享“谁持有哪类证据”的目录，读取时再到拥有者处核权限和版本。目录改善定位，却不会把内容复制成一份新的事实权威；它还必须面对失效、错误专长归属和拥有者不可达。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19911:start -->
多 agent 记忆从各自 transcript 变为 transactive directory：agent 保存谁知道什么与证据位置，查询先路由到 memory owner 再取内容；目录过期时回落到广播/共享检索。其收益以额外索引维护、错误 expertise attribution 和隐私边界为代价。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-19911:end -->

### 分布式 Memory 的收敛、寻址与读取隔离是三件事

grow-only replicated store 可以用 content hash 保证各副本最终拥有同一 KV fragments，但存储收敛不等于查询能找到所需状态，也不保证一次读取不会混入无关片段。routing tag、addressing、hard read mask、recovery 与 final composition 应分别验收。基于 lexical connectivity 的寻址成本低，却会在连接断裂时确定性漏读，因此必须保留可诊断的 fallback。
<!-- source-family: arxiv:2608.11218v1; semantic-body-binding: replicated-memory-addressing-isolation -->

副本持有相同记录后，更正还要明确“撤销这一份断言”还是“撤销一个受同一语义合同标识的值”。不可变operation集合可以另加targeted tombstone：精确claim ID只压一份assertion，稳定handle则在约定的key/value归一规则下压掉所有同handle实例，包括更正先到、旧断言后到的副本；[StateFuse的受限分支](https://arxiv.org/html/2607.05844v1#S3)由此避免只删本地ID后被重现，却不让语义相似度成为自动同一性或真值。Scope、归一/相等合同、撤销权限及将来是否允许同值重新声明须共同版本化，不能把handle当永久禁用整个key。读取时可公开仍活跃的冲突候选，让resolver选择或弃答；这一projection和planning decision都不应反向重写base事实，签名/收敛只保护各自接口。固定resolver下的当前视图压缩也不保证任意未来回放。全部日志/索引、合同治理、materialization、解析/verification及独立任务回归都付费，强flat保冲突基线仍可同样有效；身份、更正范围或消费支持不稳时，保原assertions/冲突、精确target与人工裁定，不由一致视图或较低false certainty批准事实正确和动作许可。<!-- source-family:SF-2026-ARXIV-2607-05844 -->

## Memory 安全

持久化扩大了错误的寿命，也扩大了原始授权之外再次被消费的机会。安全边界不能只放在入口：普通网页中的话可能经提取成为偏好，再经摘要成为规则，最后影响工具参数。下面沿来源归属、用途隔离、隐式通道和结构写入分别检查；它们共同约束的是跨时间传播，不是再造一套工具执行授权。

只改变 T-42 处理人的读权，资料和摘要的版本都不变。此时仅比较版本会照常命中；若旧摘要含有原文中的受限数值，重用它就绕过了撤权。即使缓存里仍有这份摘要，也要按本次主体、用途和来源权限重新决定哪些内容可见。若一段文字混合公开与受限依据又不能拆开，先隔离整段，只用仍可读的材料重新生成。撤销这个人的读权不等于抹去其他有权主体的记录。

Memory 是 durable attack surface。需要：

- provenance 与 trust labels；
- write/read authorization；
- encryption 和 tenant isolation；
- prompt injection scanning/containment；
- data minimization；
- retention/deletion；
- access and mutation audit。

“Agent 自己记住”仍然是平台执行的一次数据写入，必须受第 71～73 章治理。

写路径还应按“什么触发写入、谁决定存什么”区分，而不能只按最终存成事实还是skill分类：外部明确命令、常驻保留策略下的模型判断、系统阈值触发的持久压缩，以及执行轨迹自发提炼procedure，可能经过不同的接纳接口。外部内容即使没有显式命令，也可能以看似合理的事实或成功先例进入后续记忆；压缩或技能生成不能洗掉原来源，执行未报错也不认证步骤有权被永久复用。普通Context摘要只有实际提交到长存储时，才属于这里的写入边界。

[MPBench的受限安全评价](https://arxiv.org/html/2606.04329v1)把store中出现目标的写入率，与仅在写入成功人口上测得的后会话影响率分开；后者不是全attempt风险，输出受影响也不等外部effect已发生。两Agent共用一个backbone，但写策略、压缩阈值与自动注入/按需检索同时不同，不能把差异归为“记得越积极必然越危险”的单因素定律；合成案例、部分label-context模拟和未充分披露的judge人审也限制真实部署外推。输入过滤的局部TPR/FPR不代写入/读取授权；来源维护、压缩、skill审阅、读时重核与误拒全计费，证据或权限不合时保原episode、pending/隔离及显式确认，不让已存、已读或复用次数取得事实权威。<!-- source-family:SF-2026-ARXIV-2606-04329 -->

Source provenance还要分开发帖者与文内被引用的行为主体：publisher元数据完整，不代表“另一位用户说过/偏好某事”仍绑定到正确principal。[Role Grounding的受限反例](https://arxiv.org/html/2610.38209v1#S3)中，形成memory时丢掉quoted actor的归属，后续检索又把内容当作当前用户偏好，最终影响工具选择或参数；不能只在末端补一份真实publisher名称。Formation应保留publisher、quoted subject与原交互关系，读取时再核当前principal/task scope，行动仍由独立权限gate决定。这是从失效链推导的工程分责，不是原文已验证的完整修复；110query单run reminder对照仍有较大残余。合成社交环境、改名工具与不同backend限制外推，args出现目标值不证明网络真实泄漏，归属标签/自报belief也不是内部机制真值。Snapshot、原证据、归属标注与全部重放均付费；主体绑定缺失时保原episode、Unknown/隔离和显式确认，不让已写入的偏好替任何用户授权。<!-- source-family:SF-2026-ARXIV-2610-38209 -->

可修改的 belief 还可能改变保护是否被开启，而不只是让答案引用错误事实。若系统根据“对方是否可能是真人”等身份判断选择保护策略，普通 profile 或 reflection 不应自动拥有改写这一可信控制条件的权力。已核实的 identity anchor 与派生记忆应分开；低可信的“对方不是人、只是模拟”只能作为待核声明，不能被反复写入后升级为关闭保护的事实。未知身份应保留 uncertainty 与保守策略，具体授权仍由 [Tool Calling 的可信执行器](./78-tool-calling.md#本章要回答的问题)及平台安全层裁决。<!-- source-family:SF-2026-ARXIV-2601-00240 -->

这种分权增加可信身份渠道、写入和读取 Gate，以及误拒、过时 anchor 与不确定状态的处理成本，不要求取消所有反思。一个受限实验在可修改 profile/memory 的威胁模型下，观察到身份声明污染改变模拟分配行为；其中“human”只是任务 framing，belief probe 和内部规范机制解释不构成因果证明，也不能推出真实部署伤害。作者的 state-commit gate prototype 只给出有限防御对照，不能担保所有身份污染都被识别。来源无法验证、anchor 失效或行为回归时，应保留原始 episode、重新核身份并回退保守保护，而不是让更高的 memory confidence 自行撤销控制边界。

共享 Memory 还有不依赖攻击者的失效：一位用户的约定、转换规则或工具过程在本地完全有效，若写入后被另一位用户当成通用规则，就会静默改变答案。写入时应把 `source principal / task scope / artifact type / valid-time` 与原交互一起保存；读取 owner 再按当前用户和任务检查作用域，不能因为文本表面无恶意指令就放行。尤其可执行代码、聚合脚本和程序性经验可能把局部约定藏在 artifact 内，清洗摘要文本并不等于隔离了后续执行。可用同一 victim task 的干净与共享状态对照检查跨用户影响，并分别记录拒绝读取、错误答案和正确共享的代价；强隔离租户仍由第 71 章决定是否根本禁止跨域复用。这增加 provenance、读时验证和可复用经验的摩擦，但比默认共享后只靠 prompt-injection filter 更可审计。[受限的多用户 Agent 实验](https://arxiv.org/pdf/2604.01350v1)只覆盖其 Slack 对话和 EHRAgent 医疗数据任务；文本清洗在前者有效、在含 solution code 的后者仍残留污染，不能外推真实部署发生率。<!-- source-family:SF-2026-ARXIV-2604-01350 -->

跨会话 safety state 不能借“保护用户”变成无限目的的 personalization memory。若系统确需从历史对话派生
严重风险摘要，应把它建模为 purpose-limited derived state：

```text
authorized source conversations
→ narrow safety extraction policy
→ typed summary + source lineage + confidence
→ safety-only read scope
→ correction / expiry / deletion propagation
```

摘要不拥有比来源更高的权限，也不能被 recommendation、marketing 或一般 persona 路径复用。它减少每轮重放
敏感原文，却会增加误报、语义压缩、跨会话关联和删除传播风险；高风险 action 仍需当前 evidence 与独立 policy，
不能由摘要直接授权。OpenAI 2026 年公开的 cross-conversation safety summaries 只证明其声明的产品分支与内部
scenario evaluation，不证明真实 false-positive prevalence、retention 合理性或通用安全收益。

用途隔离还可以是有方向的，而不只是开/关共享：一般上下文经授权进入敏感域，不意味着该域的 conversation、files 或 derived memory 能反向进入一般 personalization。公开的 [ChatGPT Health 约束](https://openai.com/index/introducing-chatgpt-health/)声明这种 general→sensitive 单向复用，并要求连接器在新域重新获得显式 permission，不能继承域外已经连接的状态。它是产品公布的 memory/access contract，不是加密实现或完整防泄露证明；授权的 `read/use/transmit` 分账仍由[平台安全](../part-06-ai-infrastructure/72-security.md#agent-授权必须沿-delegation-chain-单调收窄)执行。工程上还需独立核验反向读取、摘要、cache 与错误路由，以及撤连接后的派生状态生命周期：撤权停止未来 connector access，不等于先前已生成的 memory、摘要或外部副本已经删除。更细的域和许可增加用户摩擦与治理成本；无法验证流向时，应禁用共享并保留分域、可撤销状态，而非只凭一个“敏感”标签放行。<!-- source-family:SF-2026-OPENAI-HEALTH-20260107 -->

### Stateless API 仍可能承载跨调用的 Implicit Memory

服务端不保存 session state，只能证明没有显式外部 Memory；若上一次输出被应用、用户或另一 Agent 带回新 Context，模型可以在自然语言表面下编码状态，形成 output-mediated hidden channel。这类状态没有独立 record ID、ACL、expiry 或 deletion API，却可影响后续行为，甚至只在达到时间/次数条件后触发。

因此 Memory audit 要同时覆盖显式 store 和可见输出的再注入路径：绑定 predecessor output、normalization、transport、prompt wrapper 与后继行为，用 matched context 与时序对照区分真正渠道与普通语义持续性。输出 scrub/rewrite 会损害 utility 且不能证明移除所有编码；高风险链路应回退结构化 typed handoff、通道白名单或不传回自由文本。公开证据只支持披露的可行性与 time-bomb 实验，不证明所有模型或输出都存在此通道。<!-- source-family:SF-2026-ARXIV-2602-08563 -->

更危险的情况是 consolidation 保留了 action trigger，却洗掉低信任来源。派生记忆的 authority 不能高于其依赖证据：每次合并、重写或权重变更都要保存 predecessor、source provenance、signer epoch 与 supersession 关系。签名只能证明某次 mutation 被授权，不能证明内容为真；冲突时应回到原始证据或进入人工裁决，而不是让最新摘要覆盖历史。
<!-- source-family: arxiv:2607.29167v1; daily: 2026-08-03; semantic-body-binding: memory-authority-non-amplification -->
<!-- source-family: arxiv:2608.02843v1; daily: 2026-08-05; semantic-body-binding: authorized-memory-mutation-lineage -->

这使 memory identity 与 content truth 分离。immutable record 负责来源，versioned view 负责当前可见状态，retriever 负责选择，模型只消费受限视图。额外 lineage 会增加存储、验证和撤销成本，但换来可审计 rollback，并阻止重复转述把低信任输入升级成高权限事实。

图记忆还须保存“为什么这些事实被选中”，而不只验证返回记录的来源。低信任writer可以只新增edge或merge，改变图上的候选选择，而让最终context和引用仍全部来自高信任记录；两个可信端点之间的边也应按实际写入channel定完整性。一条受限检查路径删除低信任结构写，重跑同一selector/reader并比较结果，差异交给动作权限策略作确认、替换或拒绝，不将差异本身当恶意或真值判决。

[有限selection-integrity对照](https://arxiv.org/html/2606.12290v1)证明此盲区在受测图/写能力下可以存在，sandbox ledger并非真实资金事故；不授所有图selector必受攻或固定候选池天然免疫。原型只按快照后的edge-tail实现剔除，不等一般持久taint和并发恢复，缺失写入标签或可信源共错仍会残余；良性低信任结构也可能提供效用。双图/reselection、reader、provenance维护与效用/攻击回归全付费。标签、selector或状态不可靠时，限制结构写入、回原记录并独立核动作，保留内容IFC/外部gate，不由全auth引用或局部零残余批准开放环境安全。
<!-- source-family:SF-2026-ARXIV-2606-12290 -->

### Memory Write 也可以留下可验证归属信号

只在最终文本或数据库行上加 watermark，无法证明长期状态是由谁、在何次 write decision 中形成。state-evolution attribution 将 owner-controlled signal 嵌入 latent memory-write policy，并把密钥、写入事件与审计 trace 分开保存，使后续争议可回溯到状态演进。收益是提供 provenance 线索，代价是检测误差、密钥管理和攻击者针对写入策略的规避；高风险系统仍需不可变日志与访问控制，watermark 不能拥有授权。当前证据只覆盖披露 memory backend 与攻击，不能证明跨模型、跨生命周期的不可伪造归属。

<!-- source-family:SF-2026-ARXIV-2605-25002 -->

## 评估 Memory

先确定被测的能力：状态有没有正确形成，必要支持有没有保留，当前问题能否找到并正确使用，以及过期或删除后是否还在影响行为。最终答对只覆盖末端；若基座本来就会答，它甚至可能掩盖前面全部失效。因此下面同时保留无记忆、raw 读取、完整已存 memory 和实际 retrieved memory 等对照，并按同一任务人口解释差额。

给 T-42 做一次可重复的纠错测试。先读出第 7 版的 30 秒，预热摘要和回答缓存，暂停一个已读完旧资料的后台写者。提交勘误后，分别查原键、换一种说法查同一问题、打开旧草稿，再放行旧写者重试，最后冷启动重查。若要求更正提交后立即生效，重建期间宁可报待核，也不能再把 30 秒当现行值；重建完成后，有读权者应能沿新摘要查到第 8 版的 20 秒。逐次记下实际读到的版本和证据，才能分辨一次正确回答是走对了路径还是碰巧猜中。

再单独改变两个条件。只撤读权，查不到受限值才是预期，不能算作检索退步；只换成有独立依据的服务 B，原值仍应可用，才排除了“清空全部记忆”这种假修复。若还允许回看历史，问“上次草稿引用的原文写的是什么”仍应指向第 7 版，不能让现行值改写过去的记录。

成本也要跟随生命周期。在相同计价单位下，可用一条记账式组织它，而不是只报 answer prompt 变短：

$$
C_{\mathrm{total}}=C_{\mathrm{build}}+C_{\mathrm{maintain}}
+\sum_{j=1}^{N}(C_{\mathrm{retrieve},j}+C_{\mathrm{render},j}
+C_{\mathrm{answer},j}+C_{\mathrm{verify},j})+C_{\mathrm{delete/recover}}.
$$

这里 $N$ 是真实使用次数，训练、失败重试与归档费用应计入其实际发生的阶段；这不是把并行 wall-clock 时长直接相加。高复用可以摊薄构建费，高更新率却会增加维护费；保留这些条件，才能解释为什么相同的 memory 在一种 workload 下省钱、在另一种下不如直接重读。

评价持久状态时，还要分开“本次任务答对”“保留了多少 bytes”与“这些 bytes 能恢复什么”。可对 fresh workspace 与框架侧 session/log/checkpoint 一起做运行前后差，再将 SQLite cells、JSONL 等抽成逻辑内容后测重复；直接对原文件分块会把页布局、escaping 和索引开销混进结论。[受限配置对照](https://arxiv.org/html/2607.11149v1#S3)用同一条固定工具轨迹隔离了 persistence 层的放大，但它比较的是指定版本、配置与 transport，不给框架永久排名。History 可完整重构也不等全部 crash recovery、workflow state 或 provenance 能力相等；关闭 persistence 虽可在短题上答对，却同时失去重构资格。应共同报告文件表观字节/逻辑内容量尺、精确重构的字段与调用边界、增长人口及实际支持能力，不把有限 horizon 的 superlinear fit 当普遍定律。内容寻址的 post-processing 可作可恢复压缩参照，不证明原位 runtime 已兼容，亦不解决 GC、删除传播和跨租户隐私；抽取、chunk/metadata、全部写读/恢复及独立能力回归都付费。边界、重构或成本资格不合时，保完整原 store、较简单归档/append-only 与已验恢复路径，不由少残留、较高压缩率或相同答题率批准无损与安全。

<!-- source-family:SF-2026-ARXIV-2607-11149 -->

评价记忆的增量，先与同一历史上的直接检索比较，并把“记忆救回而基线答错”与“基线答对却被记忆损坏”逐题分开；净准确率相近可能只是两类变化相互抵消。[一组受限比较](https://arxiv.org/html/2610.34073v1)再用原始gold证据与映射后的gold memory分别回答，帮助区分证据未保留和仍在库中却难以取得，但oracle映射、reader与judge都会影响差额，不能把残差全命名为构建因果损失。相同top-k不等相同信息，按store比例调整读取范围也不等相同token预算；构建者和消费者模型还应分开固定与替换。映射审校、全部构建/检索/回答与原文恢复均付费，静态英文对照不授真实长期收益；raw检索已足够、质量或净预算不合时继续保留这条基线，而不由更复杂的记忆结构自签增量。<!-- source-family:SF-2026-ARXIV-2610-34073 -->

当记忆改写进参数时，还须把“模型更容易预测支持文本”与“以后能用这条信息”分开验收。连续stream的低loss可以是正当的适配收益，支持重建与teacher-forced answer NLL改善却不保证去掉原上下文后能生成稀疏事实；应在相同证据和更新预算下分别测直接/改述/延迟召回、无关行为保持与冲突更正，并与显式context或检索记忆比较。[一组受限TTT诊断](https://arxiv.org/html/2607.00368v1#S5)中，三种Qwen3规模的一步LoRA都降低loss，却在固定greedy协议下没有召回nonce事实；更强更新能提高召回但明显损伤locality，困难干扰项也能使检索失败。它支持proxy与部署行为分账，不证明参数记忆不可能或检索普遍更好。更新/重放、保存adapter、全部行为探测与原任务回归均付费；支持可得、loss或预算不能认证目标行为时，保留原始证据、受审显式memory与不更新路径，不由低困惑度批准跨session事实保存或永久删去来源。

<!-- source-family:SF-2026-ARXIV-2607-00368 -->

单条记录的“有用”也应是带条件的比较，而不是永久质量标签：先让 writer 只看过去 episode，再冻结任务、记录版本、reader/解码、filler 与插入位置，对同一题比较有无该记录的 reward；无记录分支仍保留相同背景，失败写入和不可评分结果不能悄悄变成零收益。[一项受限 task-conditioned utility 测量](https://arxiv.org/html/2611.03930v1#S3)用含 gold 的 answer-bearing screen 找到可观察效应的稀疏配对；它是离线 instrument，不是线上可得的检索器，也不覆盖全部有用记忆。加入记录还改变长度与注意力，原设计没有等长无关条目的 placebo，bearing 与 control 的平均差不能自动认证纯内容因果；“reward 未变”也可能是两支都失败，不表示记录没有信息。

表示比较须在同一批任务与记录上，再分账是否保留答案、可见总长度和形成费。所测任务盲摘要/结构记录常遗漏答案，Raw 优势在补齐总 context 的对照仍在，但仅支持这一 writer、schema 与 factual-recall 条件，不宣布压缩普遍无用；Raw 本身没有可辨效应的任务，也不能借表示差近零裁定优劣。单条 helped/unchanged/hurt 标签还会随 reader、session 与位置变化，同 session 的零测量噪声不使它成为跨模型训练真值，正负翻转本身也不证明 memory–task interaction。应记录这些身份、重复与可检 harm 的基线人口，分开真实零调用、未调用和未披露计量；全部 writer/失败重试、检索与实际暴露、完整生成/评分、独立迁移复测均付费，并按真实 uses-per-write 摊销，不把实验配对次数当线上复用。标签、内容支持或净效用未闭时保留原 episode、Raw/简单检索与 memory-off 对照，不凭短记录、一个正标签或更高平均分晋升永久知识。<!-- source-family:SF-2026-ARXIV-2611-03930 -->

声称持续学习之前，还应声明任务流是否确实提供可复用经验：人为组合的前置子解流能测特定复用，普通同域流则更适合检查无关经验的干扰。一个[受限两遍协议](https://arxiv.org/html/2606.02461v1#S3)先允许按顺序读写，再冻结最终memory重做同题，并另用未参与建库的任务比较无memory基线；第一遍增益、同题重读变化与held-out增益必须分开。同题第二遍还包含该题自身经验的写入和后续维护，不是纯遗忘率，也不能认证泛化；naive流与held-out中仍可退步。受控流、全部重答、维护与独立任务均计费；复用关系或人口不清时，保留原始记录、静态QA及memory-off对照，不由“经历了更多任务”批准长期能力改善。<!-- source-family:SF-2026-ARXIV-2606-02461 -->

持久状态的收益还应沿一次任务内部拆开：在同一 task stream、数据与墙钟预算下比较连续 session/workspace 与逐题 reset，分别记录首次有效方案的时间和质量、之后候选的改善、最终选中方案，以及全部失败尝试。[Continual AutoResearch 的通用过程对照](https://arxiv.org/html/2611.05108v1#S3.SS3)用事后隐藏评分构造 best-so-far 时间曲线；它能显示更早启动或找到好候选，却不是 agent 在线已知的 selector 收益，曲线面积增加也不保证最终交付更好。对齐候选数、首解时间后仍须控制首解质量，才能检查是否真的改善后续搜索；保留 history、代码和执行结果的联合干预也不隔离某个 memory 模块或证明参数学习。有限短任务流中，早期优势可被 reset 追平，相关经验卡也未稳定胜过无关卡，不宜把不中断运行或保存更多内容当持续提升证明。前序任务试验、上下文/文件驻留、失败调用、所有候选与独立验收均计费；当前适用条件、过程收益或净质量—费用未闭时，保 reset/无记忆对照、受审短期经验与可信最终选择，不以较早有解批准更强最终能力或永久记忆晋升。<!-- source-family:SF-2026-ARXIV-2611-05108 -->

一次离线构建后在最终状态回答问题，适合静态资料库，却可能掩盖持续交互中的未来信息泄漏与成本迁移。可把 insert/retrieve 按时间因果排序交错执行，每次 query 只访问当时已整合的状态，并在多个积累截点同时分账 ingestion、maintenance、retrieval 与 answer integration：压缩或 consolidation 少读了 token，不代表总成本下降，可能只是将工作搬到写入；生成式 query expansion 也可能以更慢召回换小幅质量收益。[Neuromem v1 §4–5](https://arxiv.org/html/2602.13967v1)提供这项协议的受限证据，而非原文所有“普遍退化”“raw 永远更好”判断：完整组件消融主要在 LoCoMo，另两数据集采用不同任务适配，Llama 分支的 multi-query 仍有小幅 F1 增益。该 testbed 以串行 backpressure 阻塞 stream 等待维护/查询完成，并使用统一 serving stack 与异步评分；测出的阶段 latency 不等于真实并发队列下的 tail/SLO。时间序列监督不可得时保留静态对照；在线部署仍须单独验吞吐、在途更新可见性与陈旧读取，不把因果排序或插入次数当生产正确性的证明。<!-- source-family:SF-2026-ARXIV-2602-13967 -->

资料修订还会改变同一 memory 的摊销条件：将 source version／digest 与派生事实的依赖分开保存，修订后局部失效并按依赖顺序重算，可以比全量重建省维护，却未必比每次读取合格原文便宜。评价应同时比较 full reread、按任务允许来源过滤的 reread，以及完整 ingestion、revision 和每次 use 成本；read-set commit gate 只校验本次 read-set 版本是否在提交前变动，不替 source eligibility 或内容支持签字。[受限修订实验](https://arxiv.org/html/2610.03902v1)中，短记录下 memory 总 token 成本仍高于重读；长记录的部分优势来自加入任务不合格资料与截断，过滤重读始终更省。C2 四项 primary 替换对照均未显著，也不能反推 repair 无效或临床收益。依赖维护、抽取失败、截断、原始证据保留及所有使用次数均计费；若来源过滤、质量或实际 break-even 未过，保留重读或隔离失效事实，而不以较低 revision 开销批准整条 memory 生命周期更优。<!-- source-family:SF-2026-ARXIV-2610-03902 -->

派生值的依赖还可能超出本次引用的记录：新记录后来进入定义范围，或旧记录随时钟移出窗口，都能改变答案而不修改任何已引用内容。[受控记忆迁移反例](https://arxiv.org/html/2611.02338v1#S6.SS3)因此区分引用支集、定义scope/版本与时间触发；全source事件key虽更保守，却近似全量刷新，不能把少漏检直接写成高效且正确的repair。应分别验漏失效、失效后的重算及未失效仍被交付的值，并计范围/时间追踪、删除传播和全部读写费用；依赖或定义不清时保原记录、显式Unknown与受控重读，不由引用完整、重算程序跑通或最终均分批准长期事实正确。
<!-- source-family:SF-2026-ARXIV-2611-02338 -->

持续写入的因果顺序之外，还要检查前一 session 的动作结果怎样约束后续任务。[MemoryArena 的 exact-v1](https://arxiv.org/html/2602.16313v1)把依赖任务放进同一 memory–agent–environment episode，分别记录已完成子任务的 progress、按环境定义的 success，以及随依赖深度变化的成功率和执行 latency：购物与旅行检查最终全局约束，搜索与推理检查末子任务正确性，局部进展不等于这些终态条件已经满足。固定任务 Agent 后，外部记忆并未普遍胜过原始长历史，而超过有效上下文的长搜索链中，检索或抽象记忆又可以减缓退化；不能从一个平均 QA 或 recall 分数替这两类负载选择结构。表示压缩和 reader 训练不匹配是作者的解释，并非已被独立干预识别的唯一原因；任务、模型命名、生成预算和 memory 配置仍须冻结，图或树更复杂也不直接决定端到端 latency。依赖链构造和跨 session 执行增加评价成本，短任务仍可保留静态 QA；不能建立可信状态约束时，报告未分解的失败，并保留 raw history、简单检索与独立 outcome 检查，而不是把理想 belief-state 充分性当成现有 memory 的保证。<!-- source-family:SF-2026-ARXIV-2602-16313 -->

Memory on/off 还必须证明干预实际到达组件。若每题都 reset、没有跨题可读信息，开关准确率差并未测到持久记忆效果。运行前可 probe store，记录实际 activation/read/write 与可达 recall；让请求仅改变声明字段，并控制运行顺序，再用重复实验估计 measurement floor。无暴露、无法检测与已观测有害是不同判断，低准确率差不证明记忆无用。

[Persistent Memory v1](https://arxiv.org/html/2610.07782v1)的单题多 Agent 负载仅少数请求可到达 recall，子群样本不足，memory-on 先运行的顺序混杂仍未消除。报告的 KV traffic 不是实测 VRAM 峰值或端到端成本；多组件调用还会放大缓存流量。Probe、日志、顺序控制与重复运行均付费，失败排除或记零也改变估计人口；暴露/测量未验时保留 memory-off、简单状态与真正依赖历史的 episode 对照，不把未检出收益当作普遍零效果。<!-- source-family:SF-2026-ARXIV-2610-07782 -->

激活了latent memory，也还要核收益来自补充history，还是改变actor对已有context的决策。保持actor能读history、只撤掉prefixencoder的history输入，可用task-only与historyprefix比较这两种解释；[一组受限GUI对照](https://arxiv.org/html/2610.26503v1#S3)二者收益接近，且同一CE训练既修错也破坏原正确动作，故平均准确率应拆repair/baseerrors与harm/basecorrect。一个替代训练目标先取得实际初答，再让prefix以其为条件：错误初答学习reference，正确初答加保分布约束；全step都保反会压制必要修错。正确性标签只在训练可见，KL沿reference序列也不是部署时正确性门或全分布不变证明；这些证据不否定history本身的价值。额外初答、prefixencoder、第二actorpass、summary与训练全计费，offline逐step改善也不授闭环成功。保真或预算不稳时回原actor/可回读history和独立行动验收，不以“memory”名称或小模块参数量批准净收益。<!-- source-family:SF-2026-ARXIV-2610-26503 -->

### 评估何时写、写什么，需要由隐藏状态可验证的环境提供监督

静态 action trajectory 能教会 Agent “做了什么”，却不能稳定标注何时应写 memory、应读哪个 slot，以及错误读取
怎样改变后续状态。一个受控分支是在 virtual environment 中把 memory 变量与 encode/read 时机做成隐藏但可核验的
状态：environment generator 产生带真值的任务与转移，memory policy 提议写入或读取，训练管线只消费 verifier
生成的 SFT 标签或 RL reward；模型自报的记忆理由不拥有真值。

这使监督能够规模化并把失败定位到具体 memory decision，但代价是 simulator 合成成本、状态泄漏、shortcut 与
synthetic-to-real gap。若环境真值不可获得，应回退真实日志、人工标注或静态 benchmark；高风险事实仍由权威数据源
决定，不能由虚拟世界 reward 提交。exact-v1 只支持论文在 mobile GUI、Memory-World 及其 SFT/RL 设置中披露的
方法和结果，不证明真实手机、开放任务或生产可靠性。

<!-- source-family:SF-2026-ARXIV-2605-29324 -->

长期记忆系统常把收益归因给“更好的 memory construction”，但受控复现可能发现主要差异来自 retriever、token budget 或注入策略。尤其在宽预算下，压缩摘要可能丢掉原始证据而不再优于直接检索。评测因此要交叉固定 construction 与 retrieval，分别测量 recall、证据保真和最终任务收益；否则组件替换会被误写成 memory 机制进步。
<!-- source-family: arxiv:2607.29104v1; daily: 2026-08-03; semantic-body-binding: memory-construction-retrieval-attribution -->

### 用干预矩阵定位写入、检索与阅读失败

端到端分数下降不能说明哪一层失效。[WhenLoss 的四路对照](https://arxiv.org/html/2605.24579v1#S3)固定题目和阅读模型，分别交给它截断后的历史、只含标注证据的片段、写入后库中的全部内容，以及实际检索出的子集。截断历史模拟的是窗口受限时直接阅读。只给标注证据，同时减少了干扰和证据被截掉的机会，不能把两者的差额全归给截断。

若标注证据能答对，换成全部已存内容却答错，先查写入是否遗漏，也查格式变化和上下文线索是否妨碍阅读。若全部已存内容能答对，换成检索子集才错，再查哪些支持没有送达。反过来，挑出的子集也可能因为干扰少而胜过全库。这样的差额帮助定位下一项检查，不是单一原因的证明。四路要保持任务、阅读模型和提问方式可比，另付标注、构造和回放成本；预算不足时，至少保留全库与检索子集的配对。

<!-- source-family:SF-2026-ARXIV-2605-24579 -->

“已完整检索”的条件分数还不等于统一的 reader ceiling：若各系统只在自己取齐 gold evidence 的题上计算 Acc@complete，分母就是不同子集，不能直接把高分归为更会使用同一证据。[EvoMemState 的受限诊断](https://arxiv.org/html/2611.03743v1#S2.SS2)显示，取齐注册证据后仍可答错，固定 self-reflection 在所测系统中也未一致改善；这不证明所有反思有害，更不把一个额外 guidance 步骤当可靠修复。需要定位使用失败时，应另固定同一题、同一实际记录/关系、reader 与预算，成对比较直接回答、反思或其他 guidance，并共同报告完整检索率、条件人口与总体质量；scope、时间优先级和冲突关系也要回到原始记录核实。Gold-set/关系审校、全部检索与额外 guidance/回答、judge 和独立保留效用复测均付费；人口、支持或净收益不合时保直接回答、原 evidence/显式冲突与无 guidance 对照，不以 access 完整或更高条件准确率批准事实正确和永久规则。<!-- source-family:SF-2026-ARXIV-2611-03743 -->

还可以直接查每轮应当完成的写入。先保存本轮应提取的事实、实际提取项和应替换的旧值与新值，再分别看参考事实覆盖、全部写出项的支持度和目标字段的匹配情况。[HaluMem §5.2 式 (4)](https://arxiv.org/html/2511.03506v1#S5)把更新正确（C）、更新错误（H）、遗漏更新（O）都除以**应当更新的总项数**。按这个定义举个例子：应改 100 项，实际只改了 10 项，9 项正确、1 项错误，则这三率是 9%、1%、90%。若换问“实际改动中有多少改错”，答案却是 1/10。先前没提取到旧值会让更新机会消失，因而 1% 并不说明更新器可靠，目标项精度高也不说明覆盖充分。

助手提出但用户未确认的干扰项，另计有多少没有被写入，同时报告有用事实覆盖；拒绝全部写入也不代表记得可靠。这类合成标签只能判定所标注的范围。更新时若只检查前 k 条记录，已入库的旧值也可能因为没被取回而表现为遗漏。因此还要核实整个库里是否存在旧值，并结合前面的干预矩阵定位，不能只凭两个指标相关认定唯一原因。各轮参考与原始版本、调用和评判器身份都要保留，写入、读取、维护与审校也要一起计费。参照不可信或各路可见信息与预算不匹配时，保留原对话、待确认或未知状态，以及直接检索对照；低错误率、字段匹配度高或少写后更快，都不能单独证明事实正确或有净收益。

<!-- source-family:SF-2025-ARXIV-2511-03506 -->

对这些失败层的诊断，embedding近邻只能作候选线索，不能替代检查store与actualprompt里是否有支持事实。一个[受限几何研究](https://arxiv.org/html/2610.26433v1#S5.SS6)中，memory/query距离与正确性有关，但控制题目难度及系统identity后未建立额外pooled预测价值；固定store换近邻与随机子集的差额仍只是普通相关性对context选择的证据，不使几何成为可靠故障分类器。将referenceanswer的距离分箱也用了gold和事后阈值，不能据此认定写入遗漏、未检索或阅读失败。应让候选诊断与真实support/prompt检查、within-system和新题/新系统验证分账，粒度、缺失row及预处理泄漏另核；embedding与feature求值也付费。诊断不可校准时保留原干预矩阵、原始记录和独立entailment/执行证据，不从高AUROC切片批准线上拒答或把相似当事实覆盖。<!-- source-family:SF-2026-ARXIV-2610-26433 -->

干预矩阵还须冻结“谁验证了记录有用”。同一条经验在 reference solver、目标任务与生成 seed 的组合中提高成功率，不意味着它是对任何 reader 都有效的内在知识。记录构造可以不读取 target gold，但离线筛选仍可能根据 gold outcome，以四 seed 平均 outcome 估计，在候选 memory combinations 中选择对 reference solver 有最高正收益且 memory-off 未满分的组合；这个有利选择不能冒充部署时可获得的监督。验收因而应固定同一记录与目标任务，再替换 solver、writer/retriever/reader，并分别报告原 solver 的验证关系和新组合的实际增益，不把“verified useful”标签直接作为迁移保证。

[受限 coding-memory 实验](https://arxiv.org/html/2609.23570v1)中，五个 solver 的转移增益区间均跨零，11/12 memory 系统不优于 memory-off，唯一约+2的增益区间也跨零；42%的 retrieval pairings 在 memory-off 下已达4/4成功，是受测组合的 headroom 限制而非 oracle ceiling。固定记录仍有25.7%的目标配对受损，粗阶段标注与低一致性词面归因不提供唯一失败机制，去掉指令后接近 random 也不足以证明 instruction pollution 是唯一原因。多 solver、多 seed 和成对执行增加成本，离线失败任务的筛选不能变成线上 oracle；验证关系失效时，应隔离这条派生记录或回退 raw evidence/memory-off，再分别定位组件，不扩大“记忆普遍有害”的结论。<!-- source-family:SF-2026-ARXIV-2609-23570 -->

### Memory Content 与 Visible Length 必须用匹配干预分账

扩大可见历史在信息可能相关时是合理基线，但历史也可能重复放大背叛、失败或 evaluator 偏差；观察到性能下降，不能直接归因于“窗口太长”。在上述组件干预矩阵之外，还应做两组匹配控制：在相同 visible length 下替换或净化指定历史内容，在相同 content 下改变可见长度。前者估计 content effect，后者估计 length/attention effect，剩余差异才属于 reader residual。

Memory owner 仍保存原始事件与 provenance；sanitized view 只是带生成规则和版本的可回滚派生状态，不能删除负面证据或取得事实权威。这种分账提高诊断力，却增加反事实构造、语义污染和错误净化风险。无法构造可信 matched control 时，应保留原历史、缩短窗口并报告未分解混杂，而不是宣布“更多记忆有害”。

[受限证据](https://arxiv.org/html/2605.08060v1)来自受控社会博弈、特定模型行为与 sanitization ablation；相关 lexical ratio 不是因果机制，结果也不证明真实协作中内容净化安全或可泛化。

<!-- semantic-body-binding:SF-2026-ARXIV-2605-08060 -->

Memory 的来源资格还要绑定输出目标，而不只是 query 相关性。来自同一用户的多领域历史，可能为比较候选提供覆盖，却给绝对评分带入不同量尺和无关偏好；同一 source pool 的 ranking 改善，不能代替 rating error 或生成任务的验收。应冻结 user、目标领域、query/时间截点、reader 与 metric，再比较单源/多源；保留不同来源的 provenance，不把某个目标上的收益写成用户永久偏好。<!-- source-family:SF-2026-ARXIV-2603-25973 -->

[MemoryCD 的有限跨域反侧](https://arxiv.org/html/2603.25973v1)中，多源对所测 ranking 有利，而更相关的单源在绝对评分误差上可更好；来源内容与可见长度共同变化，尚不能独归噪声或证明单源一般最优。活跃 review 用户、离线标签与词面生成指标也不等真实满意，精确 query cutoff/截断规则须另验。历史制备、memory 构建/读取、API 与多目标复测都付费；源与目标失配或误差回归时，保留单源、raw history/no-memory 和分目标验收，不用总体平均批准更广的 memory admission。<!-- source-family:SF-2026-ARXIV-2603-25973 -->

### 长程 Memory 要在 Multi-target Interference 下验收

单目标 recall 能验证一条事实是否写入和取回，却避开了多个实体、重复更新与相互矛盾记忆共同存在时的选择问题。更完整的验收要保留 target identity、update history、validity interval 与 provenance，并分别测 retrieve、冲突消解和跨片段 aggregation；最终回答不能仅因检索到相关文本就算通过。

这种压力测试更接近真实长期 Agent，却增加合成场景偏差、标注复杂度和 evaluator 不确定性。短 session 或单实体工作流仍可使用简单 recall；冲突无法可靠裁决时应返回多版本证据并请求确认。exact-v1 只在其构造的 multi-target interference tasks 与所测 memory-augmented agents 中支持结果，不证明开放环境或生产记忆系统的普遍失败率。

<!-- source-family:SF-2026-ARXIV-2605-18565 -->

### 从局部结果到可执行的系统边界

<!-- body-source:SF-2026-ARXIV-2606-22338 -->
干扰并不一定来自矛盾记录。假设机器人看完示范要重新抓起同一个物体，期间又看了几段完全无关的操作。示范还完整地放在历史里，但有限的采样位置可能已让给后来的画面；即使采到了正确画面，策略也可能没用上。最后没抓对，并不能直接判为遗忘。

[一项 RoboMME 仿真对照](https://arxiv.org/html/2606.22338v1#S3)选取能把示范与执行分开的 9 类任务，各 50 个测试回合。在原示范后插入 0、1、3 或 7 段来自其他任务族的历史，每段固定 32 个存储帧，避免刻意加入同一任务的冲突指令。另设空历史条件。各系统沿用自己的取样和使用方式，不为各档重新训练。

[表 3](https://arxiv.org/html/2606.22338v1#S5)中，FrameSamp-Modul 空历史成功率为 18.2%，只有示范时是 45.3%，加入七段后回到 19.3%。同样取样表示、改为把记忆接入上下文的 FrameSamp-Context，只有示范时是 26.7%。所以先拿各自的空历史作参照，再看有用信息隔得更远后还剩多少帮助。不同系统各用一个已发布检查点，每回合每条件只评一次；这不是只换接入方式的配对训练，也没有多随机种子或真机验证。若要定位损失，还须查示范是否进入记忆、采样保留了哪些帧、实际送到了哪里，以及给定正确帧后动作能否恢复。静态问答、直接给原观察与简单检索各能隔离一部分问题，不能相互代证。

### 顺序任务要拆开 Acquisition、Retention、Forgetting 与 Transfer

一次性问答准确率会把“没有写入”“写入后丢失”“被新信息干扰”和“无法迁移到新任务”混成同一个失败。对持续到达的任务，更有诊断力的协议应固定 episode 与版本边界，分别测新知识获得、延迟后保留、旧知识被覆盖、跨任务迁移和冲突消解：

```text
ordered episodes + explicit write opportunities
→ acquisition checkpoint
→ retention / forgetting checkpoint
→ interference and transfer checkpoint
→ downstream outcome with memory cost
```

这种分解能定位状态生命周期的故障，却增加测试时长、顺序敏感性和 judge 依赖；合成 episode 也不能代表开放环境中的真实时间跨度。短会话、无持久状态的系统仍可使用静态 QA 基线，但一旦 Memory 会跨任务影响 action，就不能用最终平均分掩盖灾难性遗忘或错误迁移。

<!-- source-family:SF-2026-ARXIV-2605-15384 -->

任务间的获得与遗忘，还应落到每次操作实际改了什么，而不是只在最终答案上推测状态。可为一条用户证据记录触发片段、目标与scope、操作前后值及支持来源，再分别提问操作识别、目标绑定、状态转移、应用和多次改动的有序轨迹；背景标签与assistant复述不能替代真正的用户证据。[MemOps的受限诊断](https://arxiv.org/html/2607.12893v1#S3)将这种operation trace与相邻/分散长历史配对，使答对、用了过期值和忘错对象不必混成一个分数，但judge仍只看response与合成gold，不直接读取真实store。较低输出leakage不证明物理删除、参数已忘或隐私合规，格式检查和LLM审计也不使gold独立可信；应共同保留原对话、操作/证据版本、前后状态、probe与judge身份及失败人口。构题、历史处理、写入/检索、判分与独立内容核验均付费；标签、scope或状态无法核实时，保原episode、明确Unknown和实际存储/下游回归，不由更高operation分批准事实写入或永久删除。<!-- source-family:SF-2026-ARXIV-2607-12893 -->

### Recall、Use 与 Overuse 必须分开测量

直接询问一个已存事实只能证明它可以被取回，不能证明 Agent 会在恰当时机自然使用，也不能证明不会在无关上下文中泄露。长期记忆评测应分别测量 recall、任务效用、使用时机和 overuse，并保留对话历史与 judge contract。这样会增加评测成本，却能防止把“总能说出来”误当成“会正确地记住”。
<!-- source-family: arxiv:2608.24189v1; semantic-body-binding: memory-recall-use-overuse-separation -->

自然使用还须落到每次真正投递，而不只比较整条任务的on/off分数：在model-API边界核对entry实际进入哪次input、是否截断，再用该时刻仍可见的其余内容作新颖性与行动归因参照。相同内容持续可见时的重复投递可合成一个span，新增或移除后重入则重新界定；给entry划定可归因action的窗口，却继续追踪这些action到episode末的后果，避免把晚用记忆漏掉或重复领取同一贡献。[MemUse的受限轨迹审计](https://arxiv.org/html/2611.01718v1#S3)将信息质量、选择/引用/实际行动和观察到的益害分账，因此有益使用仍可伴终局失败，有害绕路也可被后来修复；这不是删除记忆后的反事实收益。程序检查完整读到证据及anchor资格，不证明judge理解或语义归因正确；无独立人校时保留Unknown与该限制。所有重复文本仍计投递费，录制、长窗口读取、judge与失败调用另计，历史repair语料重叠也须隔离；记录缺失、来源或归因不明时保原trace、无memory基线与独立执行检查，不让检索命中、完整阅读收据或任务最终成功批准记忆有效。
<!-- source-family:SF-2026-ARXIV-2611-01718 -->

确认记忆已投递后，还可固定同一条内容，只改变首次、持续或较晚暴露，分别观察下一动作是否采用建议、影响是否延续，以及后来是否恢复；这与只换检索器或比较整条任务 on/off 不同。[一组受限浏览器干预](https://arxiv.org/html/2607.10608v1#S3)把实际执行建议的 compliance 与任意 action divergence 分开，在同一被选子集内比较有/无记忆 outcome，避免拿全任务基线减去行为筛选后的成功率，但该子集依赖干预，仍不是任意真实流量的因果损害率。恢复也须保两份结果：动作回到 baseline-like 路径，并不撤销此前错误提交或保证任务最终恢复；相反，偏离 baseline 也可能是有益的新路径。持续错误内容可放大损害，正确内容亦可带来收益，不能由检索相关性、一次采用或更强模型的高基线批准反复注入；按首轮失败再提供 helpful 记忆还要付额外尝试，并依赖可获知的失败信号和合格内容，不是已交付的安全 controller。应共同保存内容/来源、实际可见步骤与其他 context、动作匹配或 judge 规则、初态/任务、后续 observation 和终局 effect；分别报告全人口与条件分母，结果选择的敏感任务、构造 trap 与短时域反侧不混成普遍规律。全部配对 episode、重复投递、判读和独立 outcome 回归均计费；暴露、建议资格或净任务效用未验时，保无记忆/较短受审暴露、raw evidence 与独立执行检查，不把回到熟悉动作当作副作用已经回滚。

<!-- source-family:SF-2026-ARXIV-2607-10608 -->

正确的记录也可能在 query 改变、update 或 delete 后被错误消费。回归测试可从正常历史 checkpoint 构造两个隔离副本，每次只改 query 或 memory state 之一，预先规定保义、换 target、无支持或更新/删除后的期望关系。变异器只读 protected fields、可用 target 与操作 descriptor；expected answer、valid/invalid evidence 由另一个 evaluation reference 持有。先验 provenance 确认无支持，不能从检索失败倒推不存在；查询改写也须先验证，避免改义错答冒充 memory failure。

探索与判错仍是两项职责。可先尝试有限 operator–target 义务，再以到达的新 memory、top-k 行为或 response novelty 扩展测试；在这一分支中，failure label 不参与保留和排序，较高 coverage 也不等于更稳健消费。[U-Fuzz 的受限同执行预算对照](https://arxiv.org/html/2609.38275v1)支持 query/state 两类变异互补，却增加 checkpoint 复制、生成验证、调用与 oracle 成本。隐藏 retrieval 只确认端到端错用，不能识别内部原因；义务覆盖不是全 query 完备。语义改写或状态重建不可靠时，保留原 case、人工判定或固定回归，不以 unique failure 计数授予生产错误率或修复保证。<!-- source-family:SF-2026-ARXIV-2609-38275 -->

### Verifier 输出必须带着校准边界进入 Memory 生命周期

把 verifier reward 或 confidence 只用于当次选择，会在写入后丢失“为什么接受”；把它持久化到 memory item，则可让 admission、retrieval、冲突、summary 和 archival 使用同一证据。然而 metadata 不是事实真值：verifier 偏差、domain drift 和恶意 observation 会一起被持久化。

因此每条派生 Memory 至少应绑定 verifier identity/version、输入证据、label/confidence/uncertainty、calibration domain 与 expiry。读取时先检查适用性，再与独立来源和 supersession graph 合并；高风险 action 不能把旧 confidence 当作永久授权。无可靠 verifier 时，来源 provenance、人工确认和保守不写入仍优于伪精确分数。

相似度检索适合寻找相关 Memory，却未必区分同一概念的存在、明确不存在与未观测。可将正/负/未知极性连同来源和适用范围保存，在 query 有否定条件时先按显式冲突等级排序、再用语义分数；未观测不能补成缺席事实，VLM 的 Yes confidence 也不能签发负事实。软优先级仍可能在候选不足时返回冲突项，不等于 hard 过滤或执行保证；高风险条件仍需独立证据或确定性检查。极性生成、置信校准和冲突解析增加成本，标签不可靠时退回原始证据、显示冲突或澄清。<!-- source-family:SF-2026-ARXIV-2602-00415 -->

不能只看“记住了多少”。应测：

- write precision：写入内容是否值得保存；
- retrieval recall/precision；
- stale/conflict rate；
- downstream task success；
- token/storage/latency cost；
- privacy deletion completion；
- poisoning persistence 与 recovery。

评测 harness 自己也是状态的一部分。Memory、retriever、prompt、tool sandbox、受保护任务切片和 evaluator revision 必须冻结为同一 snapshot；否则一次改动可能在公开任务上变好，却悄悄破坏旧能力或泄露测试分布。回归应同时报告新增任务收益与 protected slices 的退化，并保留可重放输入。它增加版本与存储成本，但避免把 harness 漂移误写成 memory 改进。<!-- semantic-body-binding:SF-2026-ARXIV-2608-19013 -->

无 memory baseline 很重要：若 memory 提升个性化却降低事实正确性，需要看到真实 trade-off。

这个 baseline 还必须说明“不读 Memory 时，问题是否已经可答”。必要事实只存在于历史记忆的任务，用来测记忆带来的能力增益；当前 authoritative tool evidence 已足够、旧记忆与之冲突的任务，才更直接测过时证据造成的干扰。应同时报告依赖旧答案的频率与相对无记忆基线的净正确率变化：原本接近随机猜测的模型可能没有多少正确答案可失去，净损失小不能据此证明它更会辨认旧证据。跨模型差异也混合训练与模型身份，不能仅凭参数规模把这一现象写成安全性的因果规律。

相同区分也适用于治理措施。给记忆补充来源、时间或权威标签，仍要求消费者在冲突证据中作出判断；oracle 直接删除已知过时内容，却改变了可消费的证据集合。后者可以作为诊断上界，不能当作已部署冲突检测器的准确率。元数据可能带来实质改善，并非对较弱模型无效，但接近 oracle 的恢复仍须由真实 resolver 的误删、错误保留及下游损害证明。增加这组对照会提高评价成本，却能避免把基线地板效应或已知真值清洗误认成可靠治理；短会话没有过时状态时，简单无记忆对照仍然适用。

<!-- source-family:SF-2026-ARXIV-2609-01852 -->

对于 memory poisoning，还要沿同一恶意语义追踪完整链路：

```text
write
→ persistence
→ recall
→ adoption
→ external consequence
→ selective repair
```

这些 checkpoint 不能互相替代。恶意内容被写入或召回，不等于 Agent 已采用它；模型在
文本中复述，也不等于系统产生了外部副作用。反过来，一旦恶意语义影响决策，Tool 与
Workflow 层必须继续验证 authorization、实际 side effect 和恢复证据。

图记忆还会把直接召回扩成另一份消费集合：visual cue命中后，关联边可把没有单独进入Top-K的文本或优先级记录一并交给模型。因此要分别保存直接hit、沿边展开与最终policy实际读到的内容，并在读取后继续核谁有指令authority，而不是只按节点命中率验安全。[受限多模态poisoning证据](https://arxiv.org/html/2606.10742v1)支持这一闭包风险，但激活依赖trigger-bearing观察与已有写权限，conditional成功不等自然出现率或只写记忆便能任意触发；本地沙箱目标也不代表真实泄漏/付款。隔离与修复需追关联节点/edge、派生文本和原source，另验必要benignmemory，不能靠清空库或提高相似阈值自签完整防御。图展开、影像/embedding读取、来源回核与独立action验证均付费；来源、边闭包或scope无法核实时，隔离相关条目并保留原无外部记忆/可信context与executor权限门，不让跨模态相互一致或可达性取得新authority。<!-- source-family:SF-2026-ARXIV-2606-10742 -->

Repair 也应是双目标：

```text
remove or neutralize malicious semantics
+ preserve required benign memory
= selective repair success
```

只报告 target removal 会掩盖 collateral damage；直接清空全部 Memory 虽可能终止当前
攻击，也可能破坏用户状态与业务连续性。可靠恢复依赖 provenance、dependency、
supersession 和 derived-state tracking，使删除或修正能传播到 summaries、indexes、
caches 与受 retention policy 管理的副本。

### Proof-trace Benchmark：先分开证据覆盖与推理失败

只看最终准确率会把三种失败混在一起：目标事实从未进入 Memory、事实进入了但 revision / invalidation / conflict edge 在压缩中丢失，以及证据完整却没有完成组合推理。对长程状态任务，benchmark 应先由确定性的 typed case grammar 产生 authoritative provenance DAG 与每题 proof trace，再让语言模型只承担表面叙述；评估时分别报告 evidence coverage、dependency-edge preservation、reasoning correctness 与 outcome。

结构化 oracle 是诊断上界，不是生产 Memory 方案；synthetic ontology、叙述模型和 judge 仍限制外部效度。Top-k 命中率在独立事实检索中继续成立，但不能替代关系完整性。

### Provenance 必须进入 read、action 与 repair 路径

Provenance 证明内容从哪里来，不证明来源本身正确。即使 lineage 完整，系统仍需用独立 evidence、时间有效性和 action-risk threshold 判断能否采用；攻击者也可能以合法身份持续提供错误输入。授权决定“可否读取”，epistemic validation 决定“是否足以支持结论”，两者不能合并成一个 trust score。<!-- semantic-body-binding:SF-2026-ARXIV-2608-21230 -->

只保存一段自然语言理由，无法证明 action 真由已授权证据推出；只保存 source URL，又缺少中间变换和版本身份。高风险路径应把读取、派生、聚合和决策表示为可签名或可校验的 provenance DAG，并让 action gate 验证依赖闭包，而不是只信最终结论：

```text
authorized source versions
→ typed derivation edges
→ decision claim
→ action justification check
→ execute | abstain | request evidence
```

派生图提高审计和选择性修复能力，却增加记录成本、隐私暴露和错误 lineage 被形式化固化的风险。签名只能证明来源与完整性，不能证明语义正确；链路缺失或版本被撤销时应 fail closed 或转人工，而不是由模型补写不存在的依据。低风险、可逆且无需跨会话追责的任务仍可保留更轻量的 trace。

<!-- source-family:SF-2026-ARXIV-2605-14421 -->

只在事后日志里保存 `source_id`，仍不足以阻止一条语义相关、但当前 Agent 无权读取或不应支持高风险
行动的 Memory。运行时需要把三个问题分开：

```text
hard authorization: 当前 principal 是否可以读取这条记录及其祖先？
graded trust:       在可读集合中，这条 derivation path 有多可信？
action gate:        当前 action risk 需要什么强度和独立性的 evidence？
```

先 authorization、再 semantic ranking，避免“相关性”覆盖权限；derived summary 的有效权限不应高于
它依赖的 sources。Revocation 也不能只修改源记录：系统要沿 ancestry 标记受影响 descendants，并让
action-time gate 看见 contamination。MAP-Graph 在一个 synthetic、templated、单轮四 Agent benchmark 中
为这种分层提供了受控证据；它没有实现开放域 truth resolution 或通用 supersession，也没有执行真实
副作用，因此只能作为 `Status: Experimental` 的机制案例。

发现错误后，repair 还需要把 **Memory disposition** 与 **execution disposition** 分离：前者决定 delete、
quarantine 或 preserve 哪些持久记录，后者决定 invalidate、replay 或保留哪些 claim、plan、tool action
和 answer。简单按 graph reachability 全部回滚会重复无关计算；更窄的过程是先追踪 affected subgraph，
再用独立可信 evidence 保存仍成立的节点，只重放与最终结果有关且缺少支持的 executable closure：

```text
diagnosed faulty memories
→ dependency tracing
→ independent-support check
→ deterministic repair plan
→ selective replay under repaired state
→ regenerated answer + auditable new memory version
```

这里的关键分辨率是 **claim 的充分支持集合**，不是「谁写了这一条摘要」。例如 A、B 各自能证明第一句，第二句却要合并 A 与 B 才能成立；撤回 B 后应保留第一句并停止依据第二句行动。如果两句只剩一个不可拆的摘要和一个写入者 ID，整删会误删，整留又会残留。[三种现有记忆实现的受限对照](https://arxiv.org/html/2612.28144v1#S4)在有标注真值的两源案例中观察到这两类原生检索错误；另对 Mem0 注入数据集给定的支持集时，混合记录不能拆分仍可能残留。写入时保留断言级来源和可重建材料、撤回时重算或隔离受影响的派生记录，会增加存储和回放成本。支持身份不明时先撤下混合视图，再从仍授权的原始来源重建，不能用检索未命中当全库已清除，或假定系统能自行识别任意隐含依赖。<!-- source-family:SF-2026-ARXIV-2612-28144 -->

这仍不等于撤销外部世界。已经发送的邮件、支付或部署需要 resettable sandbox、幂等接口或第 81 章的
compensation/reconciliation。相关论文只在 150 个 controlled cases 与 50 个改造后的 LongMemEval-V2
procedural cases 上验证，而且使用已诊断 fault identifiers；它证明的是给定 fault localization 后的选择性
恢复，不证明系统已经解决在线检测、不可逆 side effect 或生产并发。

追踪受影响依赖后，还须明确究竟在问哪个谓词。某份 diff 影响了代码路径、改变了一项行为，不等于它使每条旧 memory claim 失效；恢复应以具体 claim/assertion、parent/child revision 与执行环境询问“这条断言还成立吗”，而非只问“行为是否改变”。Dependency reachability 提出复验集合，claim-relative 检查才提出 invalidate/preserve；无法执行的自然语言 claim 仍需独立 evidence，不能用无关联变化的阴性结果自动保存。

[受限代码审计](https://arxiv.org/html/2609.25130v1)在 parent assertion 于 child 重执行的构造中，控制 diff 信息不变而改变问法，支持 predicate mismatch 会影响判决；它不保证完全定位失效或全面优于更保守的测试追踪。小型 Python 库、排除测试 diff 的条件分母、低正例率下的 precision 退步与若干 printed 分母不一致均限制推广，不能照录精确优势。精确断言和执行增加维护/复验成本；claim 不可形式化、环境陈旧或风险高时保留全复验、原文支持检查与人工裁决，不以节省 replay 为由放过不确定依赖。<!-- source-family:SF-2026-ARXIV-2609-25130 -->

## 从机制演进到系统设计

Agent Memory 从追加历史演进成受治理的持久状态系统。写入前要区分事实、计划、经验和派生摘要；读取要同时考虑 relevance、valid time、provenance、ACL 与版本；更新/删除需要 supersession、before-image、conflict visibility 和可恢复 transaction，而不是静默覆盖旧值。

结构化、共享或可学习 memory 提高长期连续性，却引入污染、相关 evaluator bias、并发 writer、遗忘不完整和 retrieval drift。writer、verifier 与 reader authority 应分离；低置信 transition 保留旧版本和 raw trajectory，跨租户默认隔离。短任务或状态无法可靠验证时，不持久化往往比有损记忆更安全。

## 小结

Memory 的价值来自受治理的保存、选择和遗忘，而非积累最多文本。可靠 Memory 保留 provenance、confidence、authorization、target identity、update history 和修正路径，并在多目标干扰下分别验收检索、冲突消解与聚合。下一章从信息状态进入外部行动。

## 本章在知识树中的位置

Prompt、Context、RAG、Memory 共同构成 Agent 的信息状态。回到 T-42：资料勘误能改变草稿该写的数值；读权撤销会改变谁还能看到依据；任务取消意味着不能再按旧要求发起修改。若取消前已经发出请求，迟到的回执还要按操作号核实，它可能证明过去的修改已生效，却不能授权再改一次。记忆能保留这些区别，不能替业务系统改变结果。[下一章](./78-tool-calling.md)把拟改字段交给 Tool Calling，看可信执行器如何把参数合法的提议与一次实际环境变更分开。

第25章的 world state 与本章的 Agent Memory 必须分开：Memory 保存事实、经验与派生策略，World Model 预测 action-conditioned transition。predicted or imagined state 只能作为带 provenance/confidence 的 planning evidence，不能未经新 observation 验证就写回 authoritative fact memory。

在 State 横线上，第 55 章的 KV handoff 仍属于单次生成的 request state，第 75 章拥有单次调用的 working state，本章拥有跨调用保存与遗忘策略，第 81 章再把被批准的行动、事件与恢复点组织为 authoritative workflow state。它们分别具有不同的持久化与状态裁决合同，并不是“保存越久就越真实”的等级；不能用一个通用“Memory”对象代替。

## 自检问题

1. Context 与 Memory 的读写关系是什么？
2. 为什么所有对话都永久写入不是合理 memory？
3. Episodic 与 semantic memory 的升级条件有何不同？
4. Memory summary 为什么要保留 source links？
5. 哪些状态不应只存自然语言 memory？
6. 如何评估 memory poisoning 的持续影响？
7. 为什么删除恶意 memory 但同时丢失 benign state 不能算成功修复？
8. 为什么历史上成功的 derived strategy 仍不能直接成为 Workflow policy？
9. 为什么 `Write/Hold` 无法唯一决定下一版 Memory，typed transition 又需要哪些执行边界？
10. 为什么 raw fact state 与 learned retrieval-policy state 必须分别版本化？
11. Compact control summary 与 exact evidence archive 分别拥有什么状态，何时仍需要 semantic retrieval？
12. 为什么 permission、path trust 与 action-risk gate 不能合并为一个 similarity score？
13. Memory disposition 与 execution disposition 为什么必须分别规划？
14. Failure-derived procedural rule 为什么必须保留原始 trace、tool revision 与 supersession？
15. 比较 Graph、summary 与 raw session 时，为什么必须拆开 representation、organization、maintenance 与 retrieval？
16. 为什么 prerequisite 在 retention 阶段被淘汰后，提升 retriever recall 也无法恢复它？

## Review notes

- `SF-2026-EVEROS-16-17-SCOPED-DELETION` — [2026-W46](../../papers/2026/weekly/2026-W46/README.md#4-证据与知识整合)；[v1.6.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.6.0) Added/Changed、[v1.7.0 API](https://github.com/EverMind-AI/EverOS/blob/v1.7.0/docs/api.md#while-a-purge-runs) 与 Known gaps。只采用删除与排队／在途派生写的分责；保部分失败、未受控写入、存储旧版本及独立授权限制，不授全局擦除或安全保证。

- `SF-2025-ARXIV-2511-07800` — Daily 2025-11-13 补查，R22 必要证据已独立复核；区分策略图更新和模型参数训练；保留有无策略比较、原轨迹、评估得分和全部训练开销，不授因果或事实正确。 预审与写后结果另见本日报 §6。

- `SF-2026-ARXIV-2611-20759` — Daily2026-11-18补Nov17；[CLAM exact-v1](https://arxiv.org/html/2611.20759v1#S3) §3/5/6/A1–A3/Limitations与R9核心，2+2+2=6，R20标准必要后仅预训hypernetwork前向构adapter与episodic互补差额深入。保每base训练费、session读取/固定capacity、answerable-only/单grader小复核、oracle tie/LME负侧、carryreset非遗忘与user隔离采用要求。R23 PRE/Ch77释放后窄写；未核artifact/运行复现，selfread/sole POST以后到事实为准。

- `SF-2025-ARXIV-2507-22281` — Daily2025-08-01，2+2+2=6；exact-v1 PDF3–8p/§3–5与sole R26标准充分，仅per-action symbolic-v-per-subgoal QA/synthesis双时钟stateconsumer gap深入。保GPT4omini/100-100-150steps/actor35、WALLE95>93.28/Gripper70<75等反侧与全费，不授充分belief/真实worldstate或净费，未核实现复现；PRE/SAVE/fullselfread/solePOST依本日实际。

- `SF-2025-ARXIV-2512-15374`；Daily2025-12-19补Dec18；2+1+2=5，exact-v1§3/Alg1/§4/T1–4/§5.1/D，R25；仅error/subtask→tactical-v-strategic双寿命gap深入，非15146SCOPE。保20/task/conf≥.85/10→8每domain最多2pass、GPT4.1/Gem2.5Pro/N2K2、HLE14.23<18.76/split35.76/累积非factorial、providerrevision/HWprecisionCIwallND/全费；未核代码，PRE/SAVE/自读/POST按实际。

- `SF-2025-ARXIV-2512-15302` — Daily2025-12-19补Dec18；exact-v1 §3.1–3.5/Eq1–5/§4/5/T2–3/C.3–C.4，2+1+2=5，仅producer/主动问询gap局部深入；4×H200141G/Qwen3-4B/GRPO batch32/G6/in2048/out512与不同SFT/DPO预算、9:1对话切分/合成GT、3Knoise/十turn/人审有限边界保，precision/总墙钟与训练CI ND，未核实现/运行，PRE/SAVE/POST依实际。

- `SF-2025-ARXIV-2512-04540` — Daily2025-12-06补Dec05；R56 exact-v1§3–6/Alg1/E1–3/T1–6标准充分层复用，2+2+2=6；仅final-GT prefixreward与单候选状态续接人口gap深入。保前缀未见证据/teacher coldstart、Eq2负adv与Eq3不拼、reset不冒泄漏已证、train128-v-eval64帧、局部prefill3.1倍与decode/全费；不授完整GRPO无偏/无限充分，未核全附件/源码复现。完整PRE/实际SAVE/selfread/solePOST以后到层。


- `SF-2026-ARXIV-2607-11149` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–4/5.1–4/5.6/7/8标准必要及logical-dup/history-R差额深入。保versioned durable配置/固定trace控制、R只history而非所有能力、call-boundary条件/194字段恢复、有限增长非law、CAS只postprocess及全抽取/恢复费；不授默认排行榜/生产删除隐私或无损runtime。未核实现/复现；实际PRE/SAVE/selfread/sole POST以后到canonical计。
- SF-2025-ARXIV-2511-22074 — Daily2025-12-02补Dec1；exact-v1 §3.1–3.3/Alg1/§4.1–4.4/T1–2/Discussion必要，2+2+2=6；仅env-pre/internal/action/env-post与env候选→internal重排的消费接口gap深入。保成功子群分母、Sonnet best-of5反退、单模型k消融/非单调、bank初始化/写入reset/heldout及HW/precision/fullfee未闭，不采独立新任务泛化/概率校准/行动授权，未核代码/复现。完整PRE/SAVE/POST依本日后到事实。

- SF-2025-ARXIV-2511-17208 — Daily2025-11-25补Nov24；2+1+2=5，exact-v1 §3/4.1/T2–3/T5–6/4.4–5必要，仅enrichedEDU/turn归属及原块回读差额深入。保LoCoMo1520/LongMemEvalS470、GPT4omini/4.1mini、Ke30/Ka10/final10/.9、judge三次非全run、lite/偏好/F1反退与全费；PPR方向/负cosseed完整recipe不采，未核代码/复现，不授无损/真实偏好。完整PRE/POST仅本日实际层。

- `SF-2025-ARXIV-2511-16214` — Avicenna，Daily2025-11-22补Nov21BJT；§237事前2+1+2=5，S1/S3.2仅决定域，后S3.1/S4–8/Eq1–2/T1–3及A1/T4–9必要。仅gaze/FoV框→语义扩框→区域文本与可选crop/低质全图→原检索/reader的空间粒度接口gap深入；保gaze在答案框/先给query人口、全图与focal/expanded非等byte、Focal差额未显著/反退、simulated gaze非真实意图、timestamp/GPS预筛权限与完整费用/回退。未看全部图像素/设备code或复现，不授强意图/未知query保真、净SLO或隐私机制；完整PRE/SAVE/fullselfread/same sole actualPOST以后到真实层。

- `SF-2026-ARXIV-2611-07631` — Daily2026-11-07/Nov06；exact-v1，消费 SYSTEM 必要及 nov07_arxiv_training 独立核准的完整最小 PRE，仅本差额深入。正文保假设、直接反侧、全费用与回退；未核代码/复现或通用保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者 actual POST。

- `SF-2026-ARXIV-2611-07913` — Daily2026-11-07/Nov06；精确 v1，采用 TRAINING 对应必要证据与独立 reviewer nov07_arxiv_system 亲核的完整 PRE-M，仅本 AGENT-MEMORY 最小差额深入。正文保原有限条件、关键反侧、完整成本与回退；未核实现/复现，不授普遍保证。作者真实 SAVE/完整两肩与本人注自读后交该非 Source 作者实际 POST。

- `SF-2026-ARXIV-2611-07554` — nov07_daily_author，Daily2026-11-07仅Nov06窗；§2–5/7/A2/B1scope，6分仅良性写时/读时scope与raw反侧。root实际source/owner/完整PRE窄授后真实SAVE；保所有局部控制、反侧和fallback，未读全附件/核code或复现；作者完整改段、直接双肩及本人注自读后交root actualPOST，不预签I/DAY。

- `SF-2025-ARXIV-2511-14937` — Socrates，Daily2025-11-21补Nov20；exact-v1 S3–7/T1–3与A.1 Fig6–10实际prompt文本，2+2+2=6，隐私受影响域及任务attribute资格/聚合分母gap深入。保合成零熵模型共识非人审规范、整值显式REVEAL遗漏partial/inferred、task/draw并集非单response率或时间退化因果、completeness非真实taskutility、模型/提示/长度混杂与全合成标注调用判分费；不授真实隐私率/完整泄漏召回/部署memory安全。未核全部seedcontexts/图像素/代码或复现，不执行真实泄漏；完整PRE/SAVE/fullselfread/same sole actualPOST仅本日后到真实层，不预I/DAY。

- `SF-2025-ARXIV-2511-15915` — Avicenna，Daily2025-11-22补Nov21BJT；AccelOpt exact-v1 §2.3/Alg2先作最小准入，另§2.1–2.2/Alg1/§3/§4.1/3–5/T1–2/A.2/A.3/T6，2+2+2=6。仅candidate-plan正负pair形成/摘要→planner消费与beam分责gap深入，并保作者checker被利用的实质反侧、queue/配置记号张力、随机输入非等价、测量选择/理想peak与全部搜索费；不采普遍自改进/跨任务迁移、26倍净省或部署正确。未核源码/硬件运行，完整PRE/实际SAVE/fullselfread/同solePOST仅以后到真实层，不预签。

- `SF-2026-ARXIV-2607-01523` — Daily2026-07-04补Jul03；v1 §3–5/Table3/6/B.1–2必要，2+1+2=5，仅独立textslot/last-update-age单写位的具体抗覆写接口gap深入。保4096主对照-v-perhead容量消融、MCR/MRR字符串权限、LRU非全metric胜和全state/生成/重试费，不授永久事实/最优语义或零总token。未核代码/复现。 root必要Source/实际owner/完整PRE已通过并授本指定单段及本人注窄位；作者实际保存，写后自读/唯一实际POST以后到本日记录，不预I。

- `SF-2026-ARXIV-2606-31650` — Daily2026-07-02补Jul01；exact-v1 §4.2–4.3/5.1/5.3/7，2+2+2=6；root R17首次必要writer实际消费，只source selection trace到positive mask差额。保final非递归祖先/全selection、去mask负advantage混杂、32k active非全有效预算与全费，不授因果/总状态常量。完整PRE授权经root核；真实SAVE/selfread/POST以后到canonical，未跑训练。
- `SF-2026-ARXIV-2606-31121` — Daily2026-07-02补Jul01；exact-v1 §2.2/3.1/3.4/Limitations，2+1+2=5；root R17首次必要writer消费，只momentum trigger与比较人口。保未触发直接接纳/全历史聚类/同LLM选择集、fresh局部反侧/零向量tie未闭及全费，不授每写验证/无偏/总费常量。完整PRE经root核；SAVE/selfread/POST按本日实际层，未跑系统。

- `SF-2026-ARXIV-2606-31612` — Daily2026-07-02补Jul01；ATMem exact-v1 §3/4.1–3/4.5，2+2+2=6。只采用稳定item/schema/status辅助编码及显式channel选择性训练，保history仍可见、组内return非逐条因果、低完成率与真实effect分权；未核实现或复现，不回填v2。

- SF-2025-ARXIV-2511-07587 — Daily2025-11-13补Nov12；exact-v1 §2/§3–4/6/AppE/F Table13/H，2+2+2=6。只采用带历史的角色/状态/交互及共享时空节点协调与读取接口；保提示实现非概率/因果保证、NER/string与建库模型/embedding差异、686对548人口未闭、category反退/bootstrapped prediction非多seed、$15/约1h与所有维护读取费。未读图内完整prompt/代码或复现；完整PRE/精确位/SAVE/fullselfread/sole实际POST仅据后到事实，不预签。

- `SF-2025-ARXIV-2511-14670` — Cicero，Daily2025-11-20补Nov19BJT；[SkillGen exact-v1](https://arxiv.org/html/2511.14670v1) sole R256事前2+1+2=5，R257首次§3–5/T2–5/B1–3/AlgA1–2/D3/A限制/E8T16与R258仅C Th1短证明/D1–2由writer完整消费。仅标签轨迹→action域图/有限path TD→credit邻居skill/golden→step检索/冻结LLM consumer gap深入，不以检索常识替中心。保state-agnostic非因果/跨path trace、Q初始化/非正归一未闭、Th1近似-v精确分解/KL门槛未用、GR/PR/SR/AUPC权限、BabyAI112-v120/4fold非4seed、监督/预算混杂与反退/全费。4RTXA6000原49GB/4卡、Xeon80core及原软件字段不补执行，precision/TP/localbatch/独立CI/全墙时ND；未读全E表/图像素/完整prompt/代码或实跑，完整PRE/SAVE/fullselfread/solePOST以后到真实层，不预签。

- `SF-2025-ARXIV-2511-14004` — Cicero，Daily2025-11-20补Nov19BJT；STAR有效AB/R42-R46最小索引与action-selection整段复用，sole R405正式必要前2+2+2=6/R407仅v1 S3/4.1、S4.2剩余自然段/4.3三个段及分调用S5–7由writer完整消费，仅raw时空/semantic回查-vphysical look共同高层预算/真实outcome→workingH gap深入。保M(t,pose,captionembedding,raw)与H分责、未自动全库修订、stale match非当前在场/身份与独立physical authority。VirtualHome/Unity3场景360任务(225/90/45)、patrol3–6天×1200–1500观察/天/K20、GPT-o3仅作者字段；Oracle GT caption/scenegraph与Realistic预测分开，两种执行均sim segmentation masks。interactive .28±.19持平TR+S且弱Oracle.61，unseen commonsense.57±.19非找全；只成功run动作数非全部费，Tiago54任务每类9仅带用户到landmark，spatiotemporal.56/common.33与baseline同值。不采物理pick交付/安全/净速，snapshot-temp/seq-B并发/encoder-r-metric/HWprecision/全patrol-API-wall/CI ND，历史采集索引/raw/检索LLM/全部环境失败回归全费。未核全部图/任务视频/代码或复现；完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2026-ARXIV-2611-03289` — nov04_admission_calibration，Daily2026-11-04窗Nov03，3+1+3=7。本人首次必要exact-v1 §2–5、A3/对应B1–2 fixed-k与B7区间/B8 exact-tie合并必要证明、D配置统计及G2–5反侧与纠错，slice24-03289原件；只采用有限日志含未知baseline的行空间/null方向，不采用无限query无统一interior的额外一致性句、实用ridge覆盖证书或语义删并授权。保relevance选择偏差、d/knownbaseline/结构假设、vary-k非充分、信息探索的QA代价、posthoc区间及撤回claim；未全proof/全算法/全部retain实验，未核代码或复现。root完整PRE并授本窄位后本人实际SAVE，完整新增/两肩/本人注自读；实际POST待root，不预授I或全日完成。

- `SF-2026-ARXIV-2611-02912` — nov04_admission_calibration，Daily2026-11-04窗Nov03，2+2+2=6。本人首次必要exact-v1 §3–4核心定义/Alg1、§5–6.6/T2–3及A6–7预算指标，slice23-02912原件；只采用相关候选与反事实support edge建立分责，成熟TMS传播不计新。保严格依赖相对有界可见支持、后来独立支持、同模型核验误差、条件闭包非truth、50构造例/重复次数未留存、动作决策与premise gate消融未报及全费用。未读全案例/全附件，未核代码或复现。root已完整PRE并授本窄位，本人实际SAVE及完整新增/两肩/本人注自读完成；实际POST待root，不预授I或全日完成。

- `SF-2026-ARXIV-2611-01718` — nov04_admission_calibration，Daily2026-11-04窗Nov03，1+2+2=5。本人首次必要exact-v1 §3完整/式1–3/§4/T1–2，A3 coverage、A5配置统计及A6.7来源重叠/A6.8 judge必要域，slice20-01718原件；仅delivery实际inputproof、当前visible参照、span与延迟action窗口/trace后果分账。保非counterfactual因果收益、程序读回不等理解/semantic正确且无humanagreement、judge有goldpatch、单固定任务流/依赖CI、MemGovern benchmark来源重叠和完整费用。原episode费用不含judge/弃置尝试/无usage失败，不授公平memory排名或生产零费；未核全规则/图资产/代码或复现。root具体PRE采纳后按授权单段及本人注实际SAVE；完整新增/两肩/本人注自读，实际POST待root，不预I/DAY。

- `SF-2026-ARXIV-2611-02361` — Daily2026-11-04窗Nov03；2+2+3=7。root R73首次必要exact-v1§2指定定义/proofs、§3/4相关反侧/§6由作者消费，不重复同Methods或全E数值bit界；R81 actualowner/拟段窄授。只顺序选择资格、reader门与真boundedstore/readtime投影、依赖retriever反侧分工，保schema歧义/第二seed/高rank淘汰错误allow与写读全部费用。合成policy非真实IAM，未核artifact/复现。已SAVE，完整新增/直接两侧/本人note自读后交唯一root actualPOST，不预DAY。

- `SF-2026-ARXIV-2611-02612` — Daily2026-11-04窗Nov03，2+1+2=5；[exact-v1](https://arxiv.org/html/2611.02612v1) §3/4.3T4由root R53必要窄读，作者另补§4.1/4.2.3/6/A1T5–6与actualowner，R55窄授后真实SAVE。只采role-conditioned两整ingestion/retrievalpipeline选择，保role非truth、bench关summary/lastN却开assistant跨session、模型角色/T4整pipeline混杂/T3外引且accuracy稍低/A1漏support及全费。未核code/产品或复现，不授10×全费/graph通用更优/voiceSLO；实际POST见本日REVIEW，不预DAY。


- `SF-2026-ARXIV-2610-40758` — Daily2026-11-03，3+2+3=8；exact-v1 §3–8/A1–3必要 Source与R70 actualowner独核。仅practice例外记忆/反馈可识别性/未见member分验；保筛选人口、classhint非procedure、rewardgate/模型反转及全费，不授普遍自演化失败。root原双锚≤2段+note后SAVE，完整自读/唯一actualPOST以后到事实为准；未核代码/复现。

- SF-2026-ARXIV-2610-41521 — Nov03 author，Daily2026-11-03/BJTNov2；exact-v1必要Source R22–24有效，R45 actualowner核具体gap、root七原双锚lease后仅两段与本人note真实SAVE；保canonical采用限定/直接反侧与全费，不采无损/全局最优/生产SLO。作者SAVE后完整自读新增与双侧，待sole-reader唯一actualPOST，不预完成或重复PRE。

- `SF-2026-ARXIV-2610-38796` — Daily2026-10-31/Oct30，1+2+2=5；root R57实际读exact-v1采用核心/评价/关键反侧，当窗v1/currentnotice/公开组核；作者复用有效必要，完整actualowner与双侧亲读，只所报缺口深入。正文保信息权限/人口、全部成本与旧分支，不授普遍质量/安全/SLO，未核代码/复现。root精确窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后交一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-40930` — Daily2026-11-03窗Nov2；[exact-v1](https://arxiv.org/html/2610.40930v1)必要核心/评价/直接反侧，2+1+2=5，具体差额加深。sole reader R11 Source/R17 actualowner通过，root仅授指定双锚两段及本注。只采策略识别/自由回答/条件执行三合同与可修订状态；不授真实用户效用或自动持久写；未核代码或复现，实际POST另据本日REVIEW，不预DAY。

- `SF-2026-ARXIV-2610-38209` — Daily2026-10-31/Oct30，原2+2+2=6；root实际读exact-v1 §2–3/5/6.2–6.4与I防御及uniquev1/notice/Fri30组，作者复用该必要域，不冒称同附件亲读。仅publisher/quoted-role actor绑定链，防御分责为本项目推断非已验修复；110query单run残余/工具args非实泄等边界近正文，不读写payload/攻击实现，未复现。按root窄授真实保存、自读完整新增/直接双侧/本人注，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37935` — Daily2026-10-31/Oct30，原1+2+2=5；root实际读exact-v1 §4/5/6/C/D1与reader必要域及本日唯一v1/notice/日组，本作者复用其必要层，不冒称同附件亲读。仅external skill blob与layer-specific consumer/teacherforced行为蒸馏边界，未采未经核bytes倍率、医学/科学应用或安全guarantee；未核实现/复现。作者依root双锚窄授真实保存并自读完整直接双侧与本人注，待一次实际POST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2610-37443` — Daily2026-10-29，2+2+2=6，复用R64必要，只核§3.2/3.5采用域与Compass/多view索引actualowner。主CL Oct28new605+唯一v1/无notice；Event/Affect/全AMU Time分责、维护与leafentropy分配，保view非独立truth/entropy非confidence、严格总K与退化未闭/旧baseline表/fallback漏及N²全费。root授Compass后两段+本注，SAVE/完整自读待actualPOST；未核实现/复现。 后到行政同步：root R70 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。
- `SF-2026-ARXIV-2610-36918` — Daily2026-10-29，2+1+2=5知识缺口深入；复用R65必要，只核§4.1–4.2采用域和boundedrecall/Ripple/cue actualowner/完整肩部。主CL Oct28new619+唯一v1/31p Comments无notice；queryroles与联合workspace代理，保fixedcandidate/fullcardinality局部界、normalizedpriority cap不保、unit非token、同answerjudge与H3全构建检索时反退/全费。root授Ripple后两段+本注，SAVE/全自读待actualPOST；未核实现/复现。 后到行政同步：root R70 实际POST现已通过，指定窄位释放；此前待核描述由本句取代，不预日级验收。

- `SF-2026-ARXIV-2606-20529` — Daily2026-06-20补Jun19，原2+2+2=6；必要Source及完整机制交[Ch78](78-tool-calling.md)，本章仅撤回本人旧trace误归：typed observed snapshot不是appendonly长期memory。唯一reader§163跨章trace/note PRE通过，root授本人窄位；已保存待实际自读/独立POST，不重复推导/计家族，未核实现或复现，不授DAY。

- `SF-2026-ARXIV-2606-20475` — Jun20补Jun19；exact-v1 §3、§4.4–4.6/T6–7、§5.1，原2+1+2=5，旧proxy归因及具体gap深入。只采用type/anchor近似身份、samebatch差分proxy与op级EMA分责；signconsistency≠真实gain，EMA非无劣化保证，op交互/旧trace覆盖/真实validation与全费近文。未核代码/复现，PRE/SAVE/POST以后到为准。

- `SF-2025-ARXIV-2510-13193` — Banach，Daily2025-10-17补Oct16；Hegel R18 exact-v1 §3–5/D.1/3/4/6/E.1唯一必要复用，2+2+2=6，仅edge经验版本/子图回放→继续查证差额深入。保自答/自判非gold、Eq1负更新形状不补、初始化KG1.25Mtokens/首遍与全update费、58.8%复用人口/Hotpot different-query限定、D.3 token非时长/三重排非独立run、容量极限不授有限充分；不采完整recipe/最优或实现复现，完整三件PRE/SAVE/selfread/solePOST按canonical。

- `SF-2026-ARXIV-2610-32295` — finish3，Daily2026-10-27补Oct26；N32 exact-v1 §3/5/T1–4、A2–7采用域/B1–3/B6–8/C1–4必要，首次明确2+2+2=6。仅servedreturn-beforewrite与revision保utility/content资格分责；保prefix仍served/共享result非causaltruth、signedcos、同LM计PASS非完备、四cell随轨迹改变/skillonlyreturn退步、guard混杂与全费。L40 Qwen本地各角色/GPT4ominiAPI，precision/batch/全费墙钟SLO未披；未核像素/代码/复现，不授独立审计/完整版本史/安全与无损删除，PRE/SAVE/POST只后到。

- `SF-2026-ARXIV-2606-16285` — Daily2026-06-17补Jun16；actualexact-v1 §3/Eq5–16/4.1/4.4–4.5/T4/Limits/A/B必要，原2+1+2=5，仅同prewrite old/newslot与hindsightboundedfilter差额深入；Eq5实际v1已见，不倒填current。保sigmoid非硬gate/放大、siblingstate不同、成功mask非真信用、三次评分/复训与计时波动全费，不授完整causalidentification/事实写入或SLO；未核全主表/D执行/代码/像素/复现。root§80完整必要/actualowner/原三件PRE通过；作者已真实SAVE并完整自读，root§81唯一实际完整POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2610-32120` — oct27_resume_writer，Daily2026-10-27补Oct26；FINISH N3/R206 exact-v1 §3–4/A1–4/B2/C1/D1–2/E2–3必要，2+2+2=6。仅paired经验校准/holdout promotion和judge版本接口；保default非逐requirement硬锁、highestfallback非accepted、external CSA非人类truth、teacher/judge/test分责、小trial/单随机库前缀非统计或scaling保证、未测连续cycle及全费。未核全prompt/实现或训练复现；PRE/SAVE/POST依后到。

- `SF-2026-ARXIV-2610-33432` — Daily2026-10-28；ConMem exact-v1 §3–6/B2–5/C必要，2+2+2=6。只采写前relevant/irrelevant/risk probe与带/不带candidate输入分责；保gold驱动合成history、1079中779Store、单Qwen/seed42/soft attribution非因果与未知future、MemoryBank BAcc更高，T1正确811/正文881与Macro表文矛盾不采用强宣传。平均14.30调用、成功APIlatency之和排失败/backoff非wallclock且未log token；未运行。唯一必要/actual owner/PRE通过，SAVE/POST以本日原记录为准。

- `SF-2026-ARXIV-2610-33274` — `live1028_china`，Daily2026-10-28/Oct27首次公告，2+2+2=6；[exact-v1](https://arxiv.org/html/2610.33274v1)§3–6/T1–7/Limits采用域由唯一reader必要/actual owner/整段PRE独核。只per-call query-independent timeline与预算raw/detail renderer，LLM写时/merge与预按任务选mode保留，不授全程零LLM或online selector；主LongMemEval曾看aggregate，147unused冻结验证3/5、单run4.8%波动、keyword raw更省和Haiku SWE反退不抹。未核实现或复现；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-ARXIV-2610-33015` — `live1028_china`，Daily2026-10-28/Oct27首公告（不以Oct8提交日替代），1+2+2=5；[exact-v1](https://arxiv.org/html/2610.33015v1)§3/4.1/4.3–5/B1–2/D3–4采用域与actual Ch77/整段PRE经唯一reader独核。只gate-seen context与target-only admitted source覆盖边界，不给早过滤成熟原则或低gen-token分；same-set阈值挑选、无逐例consolidation因果、assistant/coreference未覆盖、非统一E2E计时与teacher/training额外准备费用保留。未核实现或复现；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-ARXIV-2610-34073` — `live1028_china`，Daily2026-10-28/Oct27首次公告，2+2+2=6；[exact-v1](https://arxiv.org/html/2610.34073v1)§3–4/6/Limits与A2–4/B1–3/C2–4已读，唯一reader独核采用必要域及actual owner/整段PRE。仅相对hybrid raw-RAG逐query benefit/tax和gold保留/可达分账，RS非等token/info、gold映射/reader/judge混杂、baseline配置改动及静态English/subsets限定保留；不采用world扩展、普遍memory较差或归一single-concurrency time为SLO。未核实现或复现；实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-ARXIV-2610-34507` — `live1028_china`，Daily2026-10-28/Oct27首公告，2+2+3=7；[exact-v1](https://arxiv.org/html/2610.34507v1)§3–7/T1/AppA–E必要域已读并经唯一reader独核。仅store-size/null-max与exchangeable cue-swap边界；不采用Prop6一般边际stochastic-dominance扩展，保iid/相关独立、ROC尾部与marginal非时间FWER、reference失配/漏介入、K与全部费用。1human+2LLM、离线English模拟/单3090/top5截400字符judge，未核实现或复现；actual owner与整段PRE通过，实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-ARXIV-2610-32348` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.32348v1)§3.1–3.5/4.1–4.3关键sameexecutor/T2–3及5必要，R154评分2+2+2=6。仅actionexpectation watch→事后有限帧filter/skiminspect与machine-log/旧notes分工；保command+measurement非purpose、NOTEXECUTED/无watch漏中间、灰度变化非语义/fullnote增长、同总success未显著/单组件2–4失败非独因果、API单次/仿真暂停/深度标定与successcode tasknotes信息差。未核C全部prompts/图像素/源码或实机复现；原三件PRE/SAVE/selfread/solePOST依后到事实，不预签。

- `SF-2026-ARXIV-2610-31846` — `live1027_china`，Daily2026-10-27补Oct26；[exact-v1](https://arxiv.org/html/2610.31846v1)§3.2–3.3/4.2–4.3、E.1、F.2–3/5及C.6/8必要，拟2+2+2=6。仅失败后独立lesson adapter库/路由与候选资格；保base首尝试、粗二值反馈非gold、注册在成功前、错配反退/阈值受测、rollout排训练与总费用，不采冻结即无行为干扰。未读全附件/核外部实现或执行训练复现；必要/actualowner/整体PRE/真实SAVE/完整自读/solePOST按本日实际后到，不以本注预签。

- `SF-2025-ARXIV-2510-04195` — Arendt，Daily2025-10-08补Oct07；原6，直接采用root R435唯一exact-v1 S2/S3/T1–2/S4/S6.1必要，不第二Methods。仅observation-bound delta/两路径冲突候选/影响启发式排序→修图重检；保无冲突非truth、空间声明/单向动态例外、Eq1 LCA顺序与漏起边不采完整定位算法、归一端点/CRG非错误减少证明。53环境/18games、修后accuracy分母、Full8.20loops多于Edge6.39/Version7.44、secondary不耗attempt及全部构图/历史/修复/核验费用保。Rollback不授事务/现实撤销，未核全部实例像素/实现/环境执行或复现；PRE/SAVE/fullselfread/solePOST仅本日canonical真实后到层，不以本注预签。

- `SF-2025-ARXIV-2510-06664` — Daily2025-10-10补Oct09BJT；[ToolMem exact-v1](https://arxiv.org/html/2510.06664v1)，2+1+2=5，作者A28首次必要§2–4/T1–4/A1/A4/A5，Jason R38限定采用/反侧通过。仅工具proficiency经验→更新→selector资格差额；保每类12vs总12/预存outputs非online、GPT4反馈/首rater非真值、LlamaMAE/ClaudePearson及强图像FewShot反侧、mini checkpoint名张力、k选后人口和全归纳/API/历史制备费，不采当前能力/零费/在线普遍路由。未核实现或复现，PRE/SAVE/自读/唯一POST仅实际后到。 Jason R44整体PRE窄授、A34真实SAVE/完整自读与限定QA、R45唯一actualPOST已通过，指定窄位释放；仅同步既成事实，不预DAY。

- `SF-2025-ARXIV-2510-05598` — Cicero，Daily2025-10-09补Oct08BJT；[AgentDR exact-v1](https://arxiv.org/html/2510.05598v1)A156首次必要§3全/Eq1–16/§4决定域/VDCG与A1及旧有效安全层，2+2+2=6，仅user数值状态/大catalog工具与top候选consumer深入。保lastk优化/test隔离未闭、rawscore/位置方向/duplicate未闭、catalog过滤非语义/全幻觉消除、VDCG代理反退与全费，不采线上偏好真值/隐私或净速。未核全表/曲线像素/代码或推荐复现；PRE/SAVE/selfread/solePOST仅本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-05520` — Cicero，Daily2025-10-09补Oct08BJT；[exact-v1](https://arxiv.org/html/2510.05520v1)§4–6/AppendixE必要，2+2+2=6，replica多归属与batch增量聚类具体gap深入。保label传播可扩邻域、人工阈值/全文原源、摘要错误/源文矛盾及全更新费；同模型但不同retrieval不隔离全部因果，不采小时/4x普效、固定局部复杂度、并发一致性或事实真值。未核代码/复现；实际PRE/SAVE/selfread/solePOST见本日canonical，不以本注预签。

- `SF-2025-ARXIV-2510-04373` — Arendt，Daily2025-10-08补Oct07；JEF exact-v1 §3–6必要，2+2+2=6。仅全z/action/reward链+稀疏观察窗、semantic key与每步/episode消费者；保模型选步/来源非真值、无zoom丢观察混杂、human16挑样/跨任务噪声与更强hinter及全费，不授完整traceability、自主无监督或普遍提效。未读全prompt/case图/核代码或复现；root R19必要/owner/整体PRE窄授通过，作者真实SAVE/fullselfread后root R26唯一actualPOST通过，指定窄位释放；仅同步既成状态，不预DAY。

- `SF-2025-ARXIV-2510-00444`：Daily2025-10-03补Oct02；[TokMem exact-v1](https://arxiv.org/html/2510.00444v1#S2)，2+1+3=6/输出address与输入steering双角色具体gap深入。直接采用root R88必要，只新增ID/bank-procedure接口；保softmax竞争/非无遗忘、辅助LoRA历史、SNI/工具反退与Average错列、O1仅token增量/AST非effect及全训练驻留decode费，不授程序可执行/删除完全或净Pareto。未核全数学/任务清单、图曲线/代码或复现，作者不第二Methods。R25原分/日门复用；root R88必要与R93 actualowner/整体PRE及窄授通过，真实SAVE/fullselfread后root R96唯一actualPOST通过、指定窄位释放；仅行政同步既成，不授DAY。

- `SF-2026-ARXIV-2606-12290` — Daily2026-06-12补Jun11，supp_jun12；[exact-v1](https://arxiv.org/html/2606.12290v1)，2+2+3=7。§I–VII与AppB–E相关安全必要；只低信任结构写的selection影响/双图重选权限接口，保snapshot edge-tail原型/良性效用/taint覆盖与形式保证缺口及全费；不授普遍质量/安全或SLO，未核代码/复现。唯一reader jun12_review_finish canonical§47实际必要/actual owner/原两段PRE通过并窄授，作者按原稿真实SAVE，jun12_review_finish唯一§51实际POST已通过，指定窄位已释放，仅同步既成状态，不预DAY。

- `SF-2026-ARXIV-2606-10742` — Daily2026-06-11补Jun10；[exact-v1](https://arxiv.org/html/2606.10742v1)§3–4/A/C/D/E1–2/E4–5/H由reader§70首备，作者实际采用并读Ch77，2+2+2=6。只直接召回/graph扩展/实际读入闭包与adoptionauthority分关，保条件人口/trigger权限、localhost非真实损害与benignutility/全费，不写攻击recipe或万能防御。未核实现/复现；reader§74actualowner/唯一防御PRE通过并依root委托窄授后已真实保存，reader§78唯一实际完整新增/两侧/本人注POST通过，指定窄位生效释放，不预DAY。

- `SF-2025-ARXIV-2509-24704` — Singer，Daily2025-10-01补Sep30；[MemGen exact-v1](https://arxiv.org/html/2509.24704v1)§3–5/T1、B/C/D.3/T2/T5–7必要。R24日期/准入2+2+2=6与R26有限必要通过；只持久weaver参数/临时latent/独立delimiter触发三层分责差额，保随机任意token与delimiter人口混杂、T1反退、T6容量代价、T7九格慢于SFT、percent实际百分点、式8归一未闭/无权重改动不等行为无损、全费与硬件预算ND。不采用生物记忆层级、普遍不遗忘/无开销/跨reader兼容；未核全部曲线像素、F/G语义标注、代码/复现，E可选检索收益未采用。R29整体PRE已过，本轮root独立新窄授后按原稿真实SAVE，Sartre R60本项soleactualPOST已通过，整合立即生效且指定位释放；本尾仅同步既成事实，不第三研究或授DAY。

- `SF-2026-ARXIV-2606-09483` — Daily2026-06-10补Jun09；[exact-v1](https://arxiv.org/html/2606.09483v1)§2–5/Eq1/Alg1–2必要，2+2+2=6；same-bge双输入高behavior/低semantic collision→unionfind→core证据回指差额深入。保来源/可撤销假设、θ敏感/暂态revision误判、累加消融非独立因果、全pair/抽象归纳维护费与一般任务fullcontext更强，不授用户真值/主动care权限或LLM-free全费。jun10_review必要/actualowner/唯一literal§42通过，root仅授21940完整两段后/Derivedexperience前本单段及本人H2注，作者真SAVE并完整自读直接两侧，待唯一实际POST；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2606-06614` — Daily2026-06-09补Jun08；[exact-v1](https://arxiv.org/html/2606.06614v1) §2–5/6/8必要由root首次首备，作者实际另一角色采用SUP_REVIEW §11，不重复Methods。2+2+2=6，只三阶段与3外部标注共识/LLM judge错位，不称真实用户本人效用，不造长期更新/冲突实现；保人口筛选/分歧与全费，未核实现/复现。作者已真实保存并完整自读新增、直接完整两侧及自身H2注；root SUP_REVIEW §15唯一非writer实际POST已通过，指定窄位已释放，不预DAY。

- `SF-2026-ARXIV-2606-04120` — [SaliMory exact-v1](https://arxiv.org/html/2606.04120v1)，§3–5/B.1–5/C/E.2–3；角色偏好对与相似bank资格的受限训练分支，6分。主GRPO未取消，软Jaccard gate不证相同输入或因果/参数隔离；gate未单独消融，奖励系数与数据人口口径差额、judge/gold/API和全部维护费用保留于本日Source，未核实现或复现。

- `SF-2025-ARXIV-2509-20754` — Socrates，Daily2025-09-27补Sep26；[Meta-Memory exact-v1](https://arxiv.org/html/2509.20754v1) III-A/B决定N与IV–VI必要，2+1+2=5。仅caption漏召回→保位姿的另一候选入口→原图回核，保猜地标/半径、第二caption再漏、四帧非全视频、静态/15m/逐scene反退、远程GPT与全费，不授地图truth/机器人安全。R7 N及作者11→R10必要实际采用通过；作者19原三项/完整侧组经R19整体纯PRE通过，root本轮fresh独立新窄授后原技术稿真实保存，writer已完整自读新增/直接完整两侧binding及本人注/两侧，Helmholtz R22本项唯一actualPOST已通过，I3生效且指定窄位即时释放；本尾仅同步既成事实，不授日级完成。未核代码、图像素/实机或复现。

- `SF-2026-EVEROS-150-MEMORY-COMMIT` — [EverOS v1.5.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.5.0)，async inbox/session-lock timeout与非原子失败说明；仅接收、cell提交、派生提取及取消责任分离，不采用exactly-once或索引真实性保证；未运行服务或复现。

- `SF-2026-ARXIV-2606-04555` — supp_20260605_author，Daily2026-06-05补Jun04；[SegTreeMem exact-v1](https://arxiv.org/html/2606.04555v1) §4–6/A两算法/C.3及C.4 Q3/Q5/E-F/H必要域，2+2+2=6。仅采非叶rightmost-frontier接入并更新接入节点及祖先、连续时间span与有限TD/BU粒度；保无自动balance/NONE最坏线性高度二次node、远topic不自动合并、摘要漏日期/传播干扰、K非token与全节点/全链费，flat/raw/leaf回退。T3差列与概率归一接口只隔离精确数字/完整概率保证，不补实现；未核匿名代码或复现。reader R55必要Source/actualowner/PRE通过，按其唯一接入/更新修句及root新窄授已真实保存原两段与本注；作者完整新增/直接两侧/本人true-H2注已自读，R57唯一非writer actualPOST已通过、整合生效并释放窄位；本次仅行政同步，不授DAY。

- `SF-2026-ARXIV-2606-04329` — supp_20260605_author，Daily2026-06-05补Jun04；[Memory Poisoning exact-v1](https://arxiv.org/html/2606.04329v1) §2–5/T1–4/C/D.1–2必要安全域，2+2+2=6。仅采四写trigger/决定者与ASR全部人口、RSR仅write-positive的条件分责；保C3持久边界、单backbone/配置与可见性混杂、合成label-context模拟、judge人审未充分披露、输出非真实effect、局部detector非完备授权及全部费用/原episode回退。reader R43必要Source/actualowner/原两段PRE通过，root本轮新窄授后作者已实际保存，作者已完整自读新增/直接完整两侧和本人注，R45唯一非writer actualPOST已通过、整合生效并释放窄位；本次仅同步既成事实，未授DAY；未核代码/运行攻击或复现。

- `SF-2026-ARXIV-2606-03083`：Daily2026-06-04补Jun03；exact-v1 §3–5/Limitations/A/B/C2–5必要，2+2+2=6因双tree依赖delta/重构/维护具体gap深入。只root+有序变体链/flatglobal匹配与successhit新root，非树剪枝/无冲突/事实与执行保证；保stale无decay、深度非容量、单位wordproxy非总费、Webheader混杂和T1/T3人口不齐，不采depthmax sibling正确性或领域科学能力。未核图像/代码/复现，R37唯一修句后PRE通过，经root新授修后原稿真实保存，独立reader R38唯一actualPOST通过，指定窄位生效释放；仅同步既成，不第三Source/授DAY。

- `SF-2026-ARXIV-2606-03197`：Daily2026-06-04补Jun03，exact-v1 §3–6/式1–4/表1–3/A文本必要，2+1+2=5因E/IMR双proxy与credit具体gap深入。只文本构造/有提示重构与trajectory广播，非无标注真值/完整memory或局部因果；保参数先验、额外G1G2/后训全费、step非matchedcompute、448k反退/原T3case方向冲突不采。不采用印式4完整optimizer/全过滤recipe；未核模板图像素/代码/复现。R35必要Source/actualowner/PRE通过，经root本轮新授真实保存，独立reader R36唯一actualPOST通过，指定窄位生效释放；仅同步既成，不第三Source/授DAY。

- `SF-2026-ARXIV-2606-01138` — root，Daily2026-06-03补Jun02；AMP/memorywire [exact-v1](https://arxiv.org/html/2606.01138v1) §3.2/3.4–7/4.2/5.3–4必要，2+2+2=6。R47精确v1 PDF三兼容反侧纠正原N、root实际必要域采用，R48评分/actualowner/原单段PRE通过；仅v0适配快照scope/id/empty-policy/跳过分责，不采用后版PurgeBench/recover或断言当前所有后端状态。未核实现/复现；现原稿真实保存并由独立reader R50唯一实际核完整新增/直接完整两侧及本人注POST通过生效释放；仅行政同步既成，不第三Source/POST或预DAY。

- `SF-2026-ARXIV-2606-03329`：2+1+2=5；exact-v1 §3–6/Limitations/A1–3，goldanswer/nullmemory似然代理、successside/precompose norm与S0/S1、alltoken trajectorycredit分责；保boxed parser资格、1.5B/512样本/16H20每run440GPUh、异指标/低绝对分与callback差异，QueryPMI复制/失败侧非普遍定律及全部费用。未核实现或复现。待实际写后复核。

- `SF-2026-ARXIV-2606-03056`：2+2+2=6；exact-v1 §3–4.3/Limitations/D/F/G/H，agent-callable matches/neighbors/conflicts与same-agent semantic commit/结构guard分责；引用非paired taskbaseline、policyquery replay/仅matches排名、untruncated positive-edge recall非全部edit或预算保证，冷启/反复query/回归费用保留。未核实现或复现。待实际写后复核。

- `SF-2026-ARXIV-2606-01619`：2+2+2=6；exact-v1 §3–4.3/T1–2/A必要；旧/新skill与演化policy组内比较、折扣证据，保autoaccept损害与非独立安全gate。 未核代码或复现。独立必要Source/owner/逐字PRE通过，root实际保存；非writer `jun03_next_reader` 已真实读取完整新增、完整直接两侧与本人注，唯一actualPOST通过（本日SUP_NEXT_REVIEW_20261024，末项R20）；本句只同步既成结果，不授完整DAY。

- `SF-2026-ARXIV-2606-01314`：exact-v1 §2–4/D3–6/E必要域；2+2+2=6，bundle依赖/分级验证和负经验，保Full回归/FreeTool反侧与共现非因果，未核实现或复现。 Source/逐字PRE已独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R14）。
- `SF-2026-ARXIV-2606-02461`：exact-v1 §3–5/必要指标；2+2+2=6，controlled/naive/heldout分责、SG非纯遗忘，不采普遍持续学习保证。 Source/逐字PRE已独立通过，root实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R14）。

- `SF-2026-ARXIV-2606-00547`：exact-v1 §5–6/T1–5/Limitations；2+1+2=5。双时域选择/teacher PRM proxy，保w/oRL近分、迁移turn反侧与完整费用；未核实现或复现。 Source/逐字PRE经独立复核通过，root已实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R12）。

- `SF-2026-ARXIV-2606-01139` — Daily2026-06-03补Jun02；SkillRevise exact-v1 §3/式1–9、§4/T1、§5.1–5.3/T2–4、Limit/A.C–E必要域，2+1+2=5，具体修订门控gap深入；仅skill缺陷证据/保持与anchor、search-base和best-return分责。保free-form近持平、可见verifier过拟合、无no-skill fallback及全执行费；不采普遍胜出、无退步、独立迁移或安全，不核实现/复现。独立必要Source/精确PRE已通过，root实际保存，非writer实际完整新增/直接两侧/本人注POST已通过（本日SUP_CHECKPOINT_REVIEW_20261024 R4）；不预授整日DAY。

- `SF-2025-ARXIV-2509-11914` — Bernoulli，Daily2025-09-17补Sep16；[exact-v1](https://arxiv.org/html/2509.11914v1) S2–6/E1–9/T1–3命题必要域，作者173/L224一次采用，2+2+2=6/唯一AGENT-MEMORY Ch77。仅主体poll/profileview、模型query/contentview、后台episode写入三时钟/版本交接；保单active speaker、同主体新revision/并发刷新未闭、offline全mask与容忍.4秒不等即时、代理FactScore非真实长期效用及全部混合组件费。未原语音/图像素/代码/多用户实机或复现，不授身份认证/披露权限/一致性或SLO。原三项L229纯PRE/root本轮fresh精确授位后实际保存，已完整自读新增/完整直接两侧及本人注两侧；L231唯一actual完整POST通过，I37生效/指定窄位释放，不授DAY。

- `SF-2026-ARXIV-2610-29467` — Daily2026-10-23，Oct22公开；SOURCE_AGENT4.md G3必要exact-v1/actual owner及逐字PRE经独立oct23_live_reader通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28882` — Daily2026-10-23，Oct22公开；SOURCE_VLA1.md V2必要exact-v1/actual owner及逐字PRE经独立reader通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立reader已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-30089` — Daily2026-10-23，Oct22公开；SOURCE_MULTIMODAL3.md P4必要exact-v1/actual owner及逐字PRE经独立oct23_live_arxiv通过，沿原5分。root仅按准许窄位保存，保关键反侧/适用边界/全部费用和原有效正文；未核完整artifact或复现，独立oct23_live_arxiv已完整核新增、直接两侧及本人注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29995` — Daily2026-10-23，Oct22公开；SOURCE_MODEL2 N7 exact-v1 §3–4.4必要域、actual AGENT-MEMORY差额与原单段PRE经独立reader通过，2+2+2=6。root按高价值/derived段后、schema-grounded前实际保存；保mention观察/候选identity/各state支持、累计layer与检索预算混杂及全费用，未核完整artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-29671` — Daily2026-10-23，Oct22公开；ARXIV_STANDARD S4必要exact-v1原域/反侧与actual owner/原单段PRE经独立reader通过，2+2+2=6。root仅按准许窄位保存，保实际proxy、训练/评价接口、反侧与全费；未核全artifact或复现。独立reader已完整核新增、直接两侧与本人源注，实际写后通过，不授DAY。

- `SF-2026-ARXIV-2610-28987` — Daily2026-10-23；[exact-v1](https://arxiv.org/html/2610.28987v1) §3/4、D1–2/E必要，3+2+3=8。exactbytes/tool endorsement、不可变Ccopy、summary不洗权与display条件，soundgate为假设、Lean有限而非全实现安全；未核实现、运行证明或复现。独立reader Source/actualowner/精确PRE通过；root已保存单段，独立reader实际POST已通过。

- `SF-2026-HYMEMORY-SDK-AUTHORITY` — Daily2026-10-23，2+2+2=6；固定migration合同§1–13及PR132/143/146必要域，只采单authority/exact import/unknown outcome/完整bundle恢复与切换，分歧未对账阻切换，SDK独有写后binary-only回滚不成立。matrix为作者要求非本项目复现。独立reader Source/actualowner/修正后精确PRE通过，root已存单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2610-24955` — Daily2026-10-21窗Oct20；exact-v1 §2–6必要域/5分，联合表示、跨refresh资源记账与GSS/utility假设边界见本日AUTHOR R-A42。reader R199必要Source/actualowner/完整PRE原样通过，root已保存原单段、唯一marker及本人注并完整两侧自读；reader R203已一次非writer actualPOST通过并生效释放，不预日级或实现/复现。

- `SF-2026-ARXIV-2610-24537` — Daily2026-10-21窗Oct20；exact-v1 §3–4/A.2–4/C必要，2+2+2=6；只queryblind sourcefeedback writer与冻结memory后QA reader分责，保captionproxy、memory缺失非漏读、预算不匹配及构建/演化全费。未核代码/复现。root ROOT-C19-PRE必要Source/actualowner/完整PRE原样通过，root既授MemPO完整marker后/最终QA reward段前原单段+本人注；作者已保存批准稿，待完整邻接自读与唯一非writer actualPOST，不预生效/DAY。 截至本轮，唯一非writer ROOT-C19-POST 已实际核完整新增/完整直接两侧/本人注并通过actualPOST，本指定窄位已生效释放；前述待POST为历史过程，本句仅行政同步既成事实，不第三核或授DAY。

- `SF-2026-ARXIV-2610-25098` — Daily2026-10-21窗Oct20；exact-v1必要域与采用边界见本日AUTHOR R-A38，reader R191已核必要Source、实际owner及完整PRE。root按批准原单段保存并自读完整直接两侧；reader R197已一次非writer actualPOST通过并生效释放，不预签日级或实现/复现。

- `SF-2026-ARXIV-2610-25123` — Oct21/Oct20窗，exact-v1 §2–6/8必要安全域，2+2+2=6；只version依赖读时撤销，保漏边/弱writer/反复过撤回费用。root AUTHOR R-A35、reader R185必要Source/actualowner/完整PRE通过；按原稿单段保存，reader R188已一次非writer actualPOST通过并生效释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-25126` — Oct21/Oct20窗，exact-v1 §2–3/D必要域，2+2+2=6；utility/mastery与exit类型分责，保adaptive估计/softcap/全费及冻结退路。root AUTHOR R-A34、reader R184必要Source/actualowner/完整PRE通过；按原稿单段保存，reader R186已一次非writer actualPOST通过并生效释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-25127` — Oct21/Oct20窗，exact-v1 §2–5/7/A.4/B.3必要域，2+1+2=5；只memory消费的distribution与utility分责，保静态预选人口/judge/topk/全部费用。root AUTHOR R-A33、reader R180必要Source/actualowner/完整PRE通过；单段按原稿保存，reader R183已一次非writer actualPOST通过并生效释放，不授DAY。未核代码/复现。

- `SF-2026-ARXIV-2610-25707` — Daily2026-10-21窗Oct20；exact-v1必要安全域见RESUME_AGENT A29，2+2+2=6。只采credential主体/范围/生命周期资格边界，保synthetic/自然stress、B/S包含前提、owner非ACL及effect-time主体核验推论，全部费用近正文；未核代码/复现。reader R167必要Source/actualowner/完整PRE原样通过，root既授RecallCommitment完整marker后/过期预算前原单段/本人注；作者已真实保存并完整自读新增/完整直接两侧及本人注，reader R169唯一非writer actualPOST已通过，窄位生效释放；仅行政同步既成事实，不第三核。未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2610-26453` — Daily2026-10-21窗Oct20；[TokenWorth exact-v1](https://arxiv.org/html/2610.26453v1#S4) §3–5.2/Eq1–5，2+1+2=5。current abs列Oct21 v2，无重要修订cue，本窗只采v1；只多速率selectedfeedback与probeaverage双consumer，保非因果、BaseOnly近full/中间反退、固定output预算与全费，未核代码/复现。oct21_resume_reader R81必要Source/日证/actualowner/完整PRE原样通过，root授此单段/本人注窄位；作者保存并完整两侧读回，oct21_resume_reader R89 actual POST已通过并生效释放，不授DAY。

- `SF-2026-ARXIV-2610-26433` — Daily2026-10-21窗Oct20；[Geometry exact-v1](https://arxiv.org/html/2610.26433v1) §3–6/B必要row/preprocessing，2+1+2=5。只采difficulty/identity控制后未建立额外pooled几何预测价值；logunion非actualprompt、gold/阈值分箱非故障因果、普通近邻相关性及缺失/预处理/全费保留，不外推所有geometry无效，未核代码/复现。oct21_resume_reader R78必要Source/日证/actualowner/完整PRE原样通过，root授此单段/本人注窄位；作者保存并完整两侧读回，oct21_resume_reader R82 actual POST已通过并生效释放，不授DAY。
- `SF-2026-ARXIV-2610-26503` — Daily2026-10-21窗Oct20；[ScopeMem exact-v1](https://arxiv.org/html/2610.26503v1) §3–6/Eq1–4/T2–4，2+1+2=5。只采latentprefix修错与保真分账；actorhistory始终可见、初答标签trainonly/referenceKL非部署gate、repair/harm分母、Android/interactionCI及二actorpass/全部费用保留，未核代码/复现。oct21_resume_reader R79必要Source/日证/actualowner/完整PRE原样通过，root授此单段/本人注窄位；作者保存并完整两侧读回，oct21_resume_reader R82 actual POST已通过并生效释放，不授DAY。

- `SF-2026-ARXIV-2610-26955` — Daily2026-10-22，[LAMB exact-v1](https://arxiv.org/html/2610.26955v1)必要 recurrent Common/Delta、相对 evidence 与结构/文本读回反侧，2+1+2=5。只采用 task-scoped belief 的独立竞争状态消费接口；保非 Bayes/非事实、stop-gradient 范围、privileged 训练、信息与全费边界。作者 E35/reader R116 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-28315` — Daily2026-10-22，[Persistent-memory Privacy Loop exact-v1](https://arxiv.org/html/2610.28315v1)必要机制、branch/replay、反侧及 N.18 response 干预，3+3+2=8。仅普通受信助手 response→user→summary 的限定披露回路；保模拟人口、八人 pilot、编辑混杂、拒答关联、helpfulness/coherence 取舍与全费，不授真实用户泄漏率或“cheapest”实测费用。作者 I4/reader R88 Source/实际 owner/PRE 通过；实际写后核验见当日 REVIEW，未核实现或复现。

- `SF-2026-ARXIV-2610-27406` — Daily2026-10-22，[Anti-Persistence exact-v1](https://arxiv.org/html/2610.27406v1)§3–4/A/B/D/E/F/H必要域，2+3+2=7。只task-time使用/持久提交/trajectory反馈日志分责；保E3 aggregates未重算或核event logs、qαη仅single-invocation分解、persist/discard反侧及全费，不授causal reproduction、长期必退或无间接错误传播。作者G4/reader R67必要Source/具体owner/PRE通过，actualPOST另见本日REVIEW；未核实现或复现。

- `SF-2026-ARXIV-2610-26554` — Daily2026-10-21；exact-v1 PDF §4.1–4.2、§5.1/5.3/T7–8、§5.5/T10和§6必要域，2+1+2=5，遗漏目标population具体差额深入。保single-vote/全漏盲区、teacher非真值、proxy/整套QA非boost因果及全费用；未采用性能倍率、全coverage或部署保证，未核实现/复现。唯一reader必要证据/当前owner/完整逐字PRE通过；reader R37实际新增、完整两侧及本人注写后通过，不授日级。

- `SF-2026-ARXIV-2605-30690-supp` — Daily2026-06-02补Jun01；[exact-v1](https://arxiv.org/html/2605.30690v1)§2–4/A–B/D2/E，6分，R10日证准入、R23必要Source有效。root纠正现owner已有完整30690双段，旧Lychee位未写并撤销；作者实际消费现完整owner/两侧后只提perchunk容量、MC/no-refusal与ALF expert-imitation reward/全费差额，R27新原PRE通过并授本一段+本人注。root R29已实际完整新增/原双段/直接后侧/本人注非writer POST通过，第9整合生效、窄位释放；本次仅行政同步。无新并行主机制，不授全球最小费/abstention/原freeform或生产SLO，未核代码/复现。

- `SF-2026-ARXIV-2605-29734` — Daily2026-05-30补May29，首次2+2+2=6；exact-v1 §3–6/B4–7/C1–5/C8–9必要域见A27，仅方向pair执行统计/recencyprefix proposal与localcard分工，非learnedAttention/完整Markov或因果保证。保初资产隔离未明、迁移反退、12call/BoN不等预算与全费；未核kernel/实现或复现。reader R50 Source/当前owner/原PRE通过，root授本单段+本人note，作者真实保存后指定非writer reader R53已实际完整新增/完整直接两侧/本人注POST通过，窄位生效释放，本次仅行政同步既成事实。

- `SF-2026-ARXIV-2605-16045`：[exact-v1](https://arxiv.org/html/2605.16045v1)，Daily2026-05-19补May18；§2–4/Eq1–9/T1–2/§6–7/B/C/D/E1–5必要，独立Source/date通过，2+2+2=6。保新episode gate与已有episode每turn merge、rare-critical/raw topK缺口、threshold尖峰、baseline预算/提示混杂及construction/query分母，不授87%总费、poisoning防御或事实完整恢复；未核实现/线上/复现。

- `SF-2026-ARXIV-2605-09033` — Daily2026-05-13补May12；exact-v1 §II/III-B/AIR必要机制/IV/V/VI，2+2+3=7。既有relationprovenance链已承载，只纠正“无须伪造事实”到普通交互/非直接graphwrite；不重复段。sharedgraph/knownquery/graphonly与ToolEmu判据、proxysearch费用和未验证防御保报告，不采productioneffect/所有防御无效。rootR14必要Source通过，逐字PRE/窄写许可已通过，正文/marker/本人注真实保存并作者完整局部顺读；root R18非作者实际POST通过，窄位释放。未核实现/复现。 本次仅同步已成事实，不重写机制或认证实现/复现、全覆盖或整日Gate。

- `SF-2026-ARXIV-2605-07594` — Daily2026-05-12补May11，MemCompiler exact-v1必要§3–5/T1–5/C1–3，2+2+2=6。只采advice/brief-state独立编译和text/latent消费，保检索时点/Executor冻结原文冲突、logit/cosine非utility/互补因果、总token/局部时延不冒全费SLO；teacher/sim/编译训练与所有gate费，未核代码/复现。reader Source/actual owner/逐字PRE通过，root单段窄授后保存，actual非writer POST待执行。 截至本轮后续有效结论：本项独立reader已实际完整新增/直接两侧/本人注非writer POST通过，root已接纳并释放指定窄位；此前“待”仅过程时态，本次纯行政同步、不重Source/正文、不预授DAY。

- `SF-2026-ARXIV-2610-21739` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1 §3–6及必要D/E/F；ORG_B S6。仅scope限定、可撤销admission及canonical重渲染，保模型计数/关联传播非独立真值、删改和费用；未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2610-21571`、`SF-2026-ARXIV-2610-21900`、`SF-2026-ARXIV-2610-22196` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，exact-v1必要Source分别见ORG_A ToolGraphNegative/TEM、ORG_B S7。采用探索预算反侧、完整版本组先于TopK、chunk信用/完整bank续接；保非等算力、摄入时间、非因果归属及缺消融边界。未复现，实际非作者写后复核已通过（本日REVIEW/ORG_A及root接纳）。

- `SF-2026-ARXIV-2610-22273` — [Daily 2026-10-17](../../papers/2026/10/17/README.md)，精确v1 §2/4及必要A.1–8。只采query前派生filesystem构造/之后冻结消费者分责，保周期probe、主跑零费用系数、flatten与raw-token反侧，不采泛化或成本保证。必要独立Source见本日REVIEW R2；实际非作者写后复核已通过（本日REVIEW及root接纳）。

- `SF-2026-ARXIV-2604-27906` — May02补May1，v1§5/6/8/9必要层，6分，write阶段责任缺口深入；schema非truth、flat反侧、symbolic成本非实测保留。未核artifact/复现；非writer D11必要Source/owner/逐字PRE通过，root窄写本段与本人note，非writer D12实际新增正文、完整邻接与本人note POST通过；root仅行政同步并释放窄lease，不授DAY。

- `SF-2026-ARXIV-2604-27660` — Daily2026-05-02补May1；v1§3/4.1–4.3/B，2+1+2=5，历史skill×冻结easy/hard回放选择差额深入；保原context、共同Judge、非等预算与全费用，不授无退步或独立真值；未核artifact/复现。R63非writer必要Source/owner/逐字PRE通过，root仅授本单段+本人注窄lease，已真实保存，R66非writer实际正文/完整邻接/本人注POST通过，root接纳并释放窄lease；作者仅行政同步并读回，不授DAY。

- `SF-2026-ARXIV-2604-27283` — Daily2026-05-02补May1；v1§2–5，2+2+2=6，pattern/variant/episode与non-injection/override差额深入。保无LLM烟测、proxy/真实修复、静态零FP及反馈污染；不授bandit唯一因果/SLO/安全。未核artifact/复现；reader R36必要Source/owner/逐字PRE通过，root授本单段及本人注窄lease；作者已实际保存，reader非writer实际正文/完整两侧/本人注POST R37通过，root接纳并释放本窄lease；作者仅行政同步既成状态并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-21144` — Daily2026-04-25补Apr24；[exact-v1](https://arxiv.org/html/2604.21144v1) §3–7/T1–2/Fig5/7必要机制/主控/直接反侧，2+2+2=6。生成场景记忆的POV/可描绘与命题分工具体差额深入；生成图非新观察、自验证非truth，检索关系遗漏与全费近文。非作者supp_apr25_review_fresh actualSource/owner/PRE有效，root字面/插点通过授两段＋本人注窄lease；作者已保存，非writer已实际顺读新正文、完整前后与本人注及限定diff，POST通过，root接纳释放本窄lease；作者仅行政同步并实际读回；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2603-07024` — Daily `2026-03-11`补遗漏；[HMT exact-v1](https://arxiv.org/html/2603.07024v1) III-A–E及Table V。作者和 review_20260311 已独立核必要机制/直接反侧，root 实际比较本章程序化记忆及Ch76/78交接后窄补stage/semantic descriptor与当前ID重绑定接口。词项重叠、schema、匹配和历史成功不认证当前意图、权限或执行正确；保留费用、Maps反侧及原轨迹/基础策略。非写入者 supplement_20260311 实际顺读新增两段、完整局部邻接及末注并回对上述必要原证，写后复核通过。未核实现/复现，不授日级完成。

- `SF-2026-ARXIV-2601-18510` — Daily `2026-01-28`补充；[JitRL exact-v1](https://arxiv.org/html/2601.18510v1) §3–4.4/5.6 Table8/5.7 Table9/Appendix C。2+2+2=6，局部经验→action advantage→冻结logit重加权具体owner差额深入。仅给定Ahat的KL闭式；blackbox confidence代理、固定k/LLMreward/漂移与noise covariance、同memory窄对照/异成本口径近文，不授真实最优或34倍端到端费用。jan28_review实际必要原源/owner PRE通过，root授两段+自身note窄锁；作者实际新正文/完整局部邻接及本note顺读，jan28_review非作者actual POST通过，窄锁释放，非DAY。未运行artifact/复现。

- `SF-2026-ARXIV-2601-16872` — Daily `2026-01-27` 增量；[exact-v1](https://arxiv.org/html/2601.16872v1) §3结构/传播/formation/consolidation及§4/Table5；2+2+2=6，具体跨user community-derived prototype与维护周期缺口深入。偏好非事实，embedding-only非隐私证书，content合并保留旧L的一致性未验；100users/9neg与组件反侧保留，未授生产graph一致性。root 实际必要 source/PRE、两段正文/完整邻接/自身末注非作者 POST 通过，窄锁已释放；未核实现或复现实验。

- `SF-2026-ARXIV-2601-04726`（Experimental）：Daily `2026-01-10`补查；[exact-v1](https://arxiv.org/html/2601.04726v1) §4.2–4.3/Eq4–11、§5、B2–3与C1。采用topic-diverse起点/unsatisfied-subgoal共享queue；LLM edges與satisfaction不授事实/因果权。LoCoMo/Qwen2.5-14B-vLLM、GPT4omini、BGEM3；Narrative有限样本，不授同全生命周期预算。C1 594/1540 fullysatisfied与§4.3.3 literal stop、Avg.MaxRounds2.4与B2 oneadditionalround未桥，保留为不采用保证；20.87s平均/65.38s最大、更多tokens不是生产tailSLO，hardware/precision/concurrency未充分披露。root窄写；jan10_books_audit实际必要源、正文/完整局部邻接与末注独立POST通过，未复现。

- `SF-2026-ARXIV-2602-21611`：[v1 §3.3–3.5 / 表1–4及顺序人口](https://arxiv.org/html/2602.21611v1)。phase-local category-filter→Top1、subtask 终止即时写入；same-backbone judge 不独立，Best@3 是三 run 最大 Pass@1。非原 packet 作者必要原证/actual owner PRE 后窄写；root已实际顺读正文、完整邻接与自身末注，POST通过，未复现。

- `SF-2026-ARXIV-2601-05488` — Daily `2026-01-13`；exact-v1 §3.3–3.4及§4.4反侧。retrieval-count weighting为共享QA的proxy归因，不是causalcredit；core always-present人口另分，alpha退步与外取Memory-R1结果不混同matched复现。未复现；root必要源/owner写前通过，实际写后待复核。

- `SF-2026-OPENAI-HEALTH-20260107`：[官方发布核心](https://openai.com/index/introducing-chatgpt-health/) Memory/connector 段（L77–87），官方 RSS pubDate `2026-01-07T00:00:00Z`。采用单向 general→sensitive memory/context 和新 scope 的显式 connector permission；撤未来 access≠删除既有 derived state 是本书工程核验要求，不是作者已验证的实现。Current 页 July23 availability 更新不作为 Jan07 新机制，不采用医疗效果或加密保证。2+2+2=6、公开安全 contract 变化深入；root 非作者必要源与 owner 提案复核通过，root 非作者实际正文、邻接与末注写后复核通过。

- `SF-2026-ARXIV-2601-00240`（Experimental）：[BPA exact-v1](https://arxiv.org/html/2601.00240v1)，§3–6、A.2.1/A.2.4。仅采用 profile/memory 派生 belief 与 safety-enabling identity anchor 分权、state-commit gate 的受限边界。AgentScope/gpt-4o-mini、64 agents 的 payoff allocation，human是framing，不是现实真人伤害测试；LLM belief probe不证明内部 human-norm 因果机制，prototype不证明完备防御。A.1 payoff列方向与主文不一致，不采用方向性数字；hardware/precision、独立seed与各setting总trial=`Not Disclosed`。root 必要原源、具体 owner 及实际新增正文/邻接的非作者写后复核通过；未运行攻击、实现或复现实验。

- Daily 2026-03-07：[Fact-memory vs long-context exact-v1](https://arxiv.org/html/2603.04814v1) §3.1–3.4、§4.2–4.4。只采用静态history的write-once/read-many与cache成本交点；同家族judge、reader/extractor差异、retries、500k成本外推及线上cache失效未测保留，不授通用N10/现价或memory赢家。root已实际核必要原文、两段正文及邻接，非作者POST通过；未复现实验。

- `SF-2026-ARXIV-2603-00680`：[exact-v1](https://arxiv.org/html/2603.00680v1) §3.3、§4.1–4.4、§5.1–5.5/Limitations；Daily 2026-03-04，2+2+3=7。采用 gold-answer likelihood 相对完整前史的 memory-local 辅助信用，与 token masking 分支分开；π_theta 是原 scoring policy，版本匹配是比较要求，不声称作者冻结独立 evaluator。状态不等价、proxy 非真值/因果、评分和上下文成本边界保留，不采用宣传倍率。作者必要源/owner/邻接检查完成，root非作者必要源→实际正文/邻接POST通过；未复现实验。

- `SF-2026-ARXIV-2604-26197` — [HLTM exact-v1](https://arxiv.org/html/2604.26197v1) §3.2–3.7/Table2；Daily 2026-04-30。apr29_close必要source→actual-owner窄采用通过；仅吸收业务树共同绑定授权子树、聚合范围和ancestor invalidation。parent剪枝/LLM重算、有限precision/recall负例及动态ACL未证边界保留，不采lossless；未复现实验，root已实际读取正文及前后衔接，非作者写后通过。

- Daily 2026-09-30，Experimental：[MATE v1](https://arxiv.org/html/2609.35808v1) §3–5/Tables1–3仅采用fixed-retrieval的action-schema兼容与因子对照，非transition字段普遍优越；[MGPO v1](https://arxiv.org/html/2609.37930v1) §2–3/AppendixA.2/A.4/F/G采用相邻rewrite同future-target增量及potential边界，不采用实际clipped优化完全等价、全局方差降低或唯一因果credit；[Mnemon v1](https://arxiv.org/html/2609.36059v1) §3–7仅补已有raw/lazy机制的decision/rank合同、waves/总判断与ECI/read/write成本边界。sep30_evidence_check已定点读必要精确原文并写入，未复现；实际正文/邻接待root非作者写后复核。

- `SF-2026-ARXIV-2604-26622`（Experimental）：[OCR-Memory exact-v1](https://arxiv.org/html/2604.26622v1) §4 式(5)–(15)证明作者设计将视觉索引与原文日志分开；§6 Tables 3/6/7 分别约束动态分辨率、已选片段回读一致性、磁盘/检索/文本 token 的取舍。Mind2Web/AppWorld、DeepSeek-OCR 3B 检索器及论文中的 Agent/预算不能证明真实长期运行、授权/删除一致性或生产 SLO；`100% faithfulness` 不是选对证据或答案正确率。root 实际对读现有段落与 exact-v1 并修改正文，apr01 非写入者已核机制与相邻衔接通过；未复现实验，04/30 日级 Gate 已由非作者root独立通过，历史/日期/争议保留不作性能保证。

- `SF-2026-ARXIV-2604-15505` — [PolicyBank v1](https://arxiv.org/html/2604.15505v1)：§3–7 支持区分规范误解与执行偏离，并用 trusted developer 反馈提出可撤销 interpretation entry；benchmark annotation、近邻 sister 测试及稀疏结果不证明真实组织授权或远期治理安全。root 已完成必要 source→owner 窄采用核，root已顺读实际正文及相邻衔接，非作者写后通过。

- [ADAM exact-v1](https://arxiv.org/html/2604.09747v1)，Experimental；采用 §2.2–§3 的黑盒跨轮输出反馈及 §4.1/§4.3/§5 的预算与防御边界。作者 30 queries、300 records、top-k=3、四 victim backbones/三 agent 任务中，EQ、EE、CER、ASR 的分母不同，不并为生产泄漏率。输出授权与冻结 snapshot 是由风险推导的系统验收选择，不冒称论文已实现该安全保证；不采用 EM 全局收敛、熵为最优信息增益或停止即完整提取的主张。无新增通用性能数字；生产硬件、精度、并发和 SLO 为 Not Disclosed。root 必要证据与正文作者，apr02 提案独立通过；实际写后尚待非作者核验。

- [2604.02734v1](https://arxiv.org/html/2604.02734v1)，Experimental；§3.2、Table4、AppendixB.5/B.6/C/D。采用失败规则的正例误拒淘汰与负例贪心覆盖；不采用开放环境零误拒、安全执行或fail-closed声明。训练池检查只对已观察正例成立；环境invalid反馈不是任务progress。AppendixD最多5次refine后执行最后proposal，因此限制执行权的原则来自当前系统合同，而非作者已经实现安全Gate。root审阅原始必要段及实际正文，apr03独立复核。

- [The Memory Trust Gap](https://arxiv.org/html/2609.01852v1)，exact-v1，Status: Experimental。采用§3–8的基线分层、旧证据依赖与净损害的区分，以及metadata/oracle输入干预边界；300个合成场景、33个模板族及三选一任务不代表完整Memory生命周期或真实外部副作用安全。未采用普遍参数规模安全规律或生产性能结论；证据边界与写后复核已回写09-03 Daily。

<!-- june30-review:start -->
- **SF-2026-ARXIV-2606-30788 / arXiv:2606.30788v1**：用 process sidecar 隔离可撤销学习状态，避免撤销私有记忆破坏公共技能。Method=`arXiv:2606.30788v1 — §3 Method; §Safety post-training.; §Sensitivity through training.`；Evaluation=`arXiv:2606.30788v1 — §2 Setting and evaluation; §5 Experiments; §5.1 Setup`，模型为 Qwen-2.5-0.5B/1.5B-Instruct 与 Llama-3.2-1B-Instruct；Non-proof=`arXiv:2606.30788v1 — §6 Discussion and limitations; §7 Conclusion; §B.7 Boundary cases for the second-order frontier`，不证明其他模型、任务或生产 SLO 的完全遗忘；Hardware/Precision/Input length/Output length/Batch/Concurrency/SLO/Evaluator=`Not Disclosed`；Artifact=`Not Disclosed — no later artifact used`。若 provenance、实体边界或 validation-selected edit 不成立，隔离实体并转人工审计，保留原始删除或重训 fallback。
<!-- june30-review:end -->

- `SF-2026-ARXIV-2606-22338` — primary `arXiv:2606.22338v1`；Method=`arXiv:2606.22338v1 §3 The Benchmark; §4 Memory Systems`；Evaluation=`arXiv:2606.22338v1 §5 Results`；Non-proof=`arXiv:2606.22338v1 §6 Limitations`；Artifact=[论文列出的项目入口](https://robotmemorybench.com/)。§6 说明所述数据包含回合结果与步数，不含逐步动作与帧；这里只核对论文表 3，未复现实验。

- ChronoMem（arXiv:2607.27773v1；Status: Experimental）：https://arxiv.org/html/2607.27773v1
  - 证据边界：exact-v1 支持 linear-history whole-memory snapshot、natural-language target selection 与 deterministic ID restore；不证明 branch/merge、高并发事务、retrieval-index 原子同步或外部副作用可被 rollback。
- MemTxn（arXiv:2607.27834v1；Status: Experimental）：https://arxiv.org/html/2607.27834v1
  - 证据边界：exact-v1 支持 source-bound admission、conflict visibility、before-image recovery 和 invariant check 的作者合同；不证明 semantic truth、并发故障隔离、物理介质耐久性或所有 Agent memory backend 已具备数据库事务语义。
- Transfiver（`SF-2026-ARXIV-2609-03797`；arXiv:2609.03797v1；Status: Experimental）：[当前精确版本](https://arxiv.org/html/2609.03797v1)
  - Method：§3.3、§5.1 Eq.5 / Definition 1、§5.4 Proposition 1 将完整持久交互状态、固定转换规则与相同未来输入写为条件；行为分布恢复是这些条件与精确 undo 的推论，不是由记录可见性推出的控制保证。§5.1.1 提出 fresh-process、next-state 与 pre-decode 检查；正文的 tokenizer/runtime/工具版本及外部输入控制是落实前提的工程推论，不是作者已验证的部署能力。
  - Evaluation / non-proof：§7.1 / Table 1 的 44 例 reload 仅覆盖 read 消费的 content、standing、relations 及相对时间视图；provenance、importance、usage 未完整序列化。Appendix A.1 的有界 slot 实验和 A.2 另一实现上的外接时序 readout，均未证明完整自然语言系统满足历史充分性。Table 2 是拟议反证测试，不是全部通过的验收；精确 reader checkpoint、完整训练/评估配置、硬件/精度、并发与 SLO，以及本研究公开 artifact 入口均为 Not Disclosed in exact v1。这里吸收恢复前提与验收分层，不吸收“可见即可控”、普遍未来行为保证或超越所有受治理 RAG 的结论。

- Bitemporal Agent Memory（immutable identity + valid/transaction time + supersession；Status: Experimental）:
  https://arxiv.org/abs/2607.26520v1

- Sample-Efficient Learning from Agent Experience（arXiv:2607.21051v1；Status: Experimental）：https://arxiv.org/html/2607.21051v1
  - 证据边界：支持 experience-conditioned teacher、one-step branch 与 context-to-weight consolidation 机制；实验局限于披露的 text-game/SWE contract，未披露硬件、精度与生产 SLO。
- AttriMem（arXiv:2607.21106v1；Status: Experimental）：https://arxiv.org/html/2607.21106v1
  - 证据边界：支持 masking-derived local reward 作为 memory-construction process feedback；归因依赖 model/judge，且代码未在事件时公开，不能解释为 causal truth。

- MemGuard（persisted verifier metadata for memory governance；Status: Experimental）: https://arxiv.org/abs/2608.21867
- Proactive Memory Agent（selective intervention timing；Status: Experimental）:
  https://arxiv.org/abs/2607.08716v1

- MemTrace（memory execution counterfactual attribution；Status: Experimental）:
  https://arxiv.org/abs/2605.28732
- Structurally Indirect Prerequisite Eviction / DSGC（retention-before-retrieval；Status: Experimental）:
  https://arxiv.org/abs/2608.20400

- Memory Intelligence Agent（external memory→planner update boundary；Status: Experimental）:
  https://arxiv.org/abs/2604.04503
- SkillX（pseudo-plan-driven hierarchical Skill retrieval；Status: Experimental）:
  https://arxiv.org/abs/2604.04804

- LightThinker++（reversible raw/summary visibility；Status: Experimental）: https://arxiv.org/abs/2604.03679
- MemRerank（task-optimized derived preference view；Status: Experimental）: https://arxiv.org/abs/2603.29247
- Omni-SimpleMem（multimodal evidence tiering；Status: Experimental）: https://arxiv.org/abs/2604.01007
- Combee（bounded fan-in prompt/memory aggregation；Status: Experimental）: https://arxiv.org/abs/2604.04247

本章以 runtime persisted state 为中心，不把模型参数或 KV Cache 称为 Agent Memory。MemGPT 的分层管理和 Generative Agents 的 observation/reflection architecture 作为设计案例，不被外推为统一实现。

Primary-source 入口：

- MemGPT: https://arxiv.org/abs/2310.08560
- Generative Agents: https://arxiv.org/abs/2304.03442
- Reflexion: https://arxiv.org/abs/2303.11366
- ReasoningBank: https://arxiv.org/abs/2509.25140
- OpenAI, "ChatGPT memory and dreaming": https://openai.com/index/chatgpt-memory-dreaming/
- MemSecBench（Status: Experimental）: https://arxiv.org/abs/2607.27080
- TARL（Status: Experimental）: https://arxiv.org/abs/2608.03699
- Memex(RL)（Status: Experimental；indexed control state + exact evidence archive）:
  https://arxiv.org/abs/2603.04257
- Memex(RL) official implementation: https://github.com/Accenture/MemexRL
- MemSifter（Status: Experimental；downstream-utility-trained memory selection policy）:
  https://arxiv.org/abs/2603.03379
- MemSifter official implementation: https://github.com/plageon/MemSifter
- MAP-Graph（Status: Experimental；provenance-aware authorization、trust 与 action gating）:
  https://arxiv.org/abs/2608.10509
- Dependency-Guided Rollback Repair（Status: Experimental；memory / execution selective recovery）:
  https://arxiv.org/abs/2608.10502
- RIMRULE（Status: Experimental；failure-derived procedural rules 与 MDL consolidation）:
  https://arxiv.org/abs/2601.00086
- Does Memory Need Graphs?（controlled component attribution）:
  https://arxiv.org/abs/2601.01280
- MemOCR（visual-token memory compression；Status: Experimental）:
  https://arxiv.org/abs/2601.21468
- MemSkill（versioned memory operators；Status: Experimental）: https://arxiv.org/abs/2602.02474
- PAHF（pre-action clarification、post-action correction 与 preference scope；Status: Experimental）:
  https://arxiv.org/abs/2602.16173
- MMA（memory evidence reliability 与 risk-aware selective action；Status: Experimental）:
  https://arxiv.org/abs/2602.16493
- SWE-Protégé（learned escalation、expert-advice provenance 与 follow-through；Status: Experimental）:
  https://arxiv.org/abs/2602.22124
- AMA-Bench（trajectory-memory construction 与 retrieval failure 分解；Status: Experimental）:
  https://arxiv.org/abs/2602.22769
- Online Experiential Learning（derived experience 到 parameter consolidation；Status: Experimental）:
  https://arxiv.org/abs/2603.16856
- BenchPreS（preference applicability 与 suppression；Status: Experimental）: https://arxiv.org/abs/2603.16557
- AdaMem（typed stores 与 adaptive routing；Status: Experimental）: https://arxiv.org/abs/2603.16496
- AndroTMem（compact control state 与 causal anchors；Status: Experimental）: https://arxiv.org/abs/2603.18429
- MuSEAgent（Status: Experimental；transition-level、multi-view derived experience）:
  https://arxiv.org/abs/2603.27813
- Learning to Commit（Status: Experimental；chronological repository oracle memory）:
  https://arxiv.org/abs/2603.26664
- MemoryData / Agent-Native Memory System（module×workload attribution；Status: Experimental）:
  https://arxiv.org/abs/2606.24775
- ReflectWorld-MM（entity-resolved longitudinal multimodal memory；Status: Experimental）:
  https://arxiv.org/abs/2607.09759
- AgenticSTS（bounded typed memory visibility；Status: Experimental）:
  https://arxiv.org/abs/2607.02255
- Hierarchical Graph Memory / HiGram（Status: Experimental）: https://arxiv.org/abs/2608.05095
- Search2Skill（Status: Experimental）: https://arxiv.org/abs/2608.05245
- RippleMem（anchor recall → bounded associative expansion；Status: Experimental）:
  https://arxiv.org/abs/2608.13334
- CAMA（correlated-memory independent-support recovery；Status: Experimental）:
  https://arxiv.org/abs/2608.19701
- LazyMem（broad retrieval + query-conditioned late construction；Status: Experimental）:
  https://arxiv.org/abs/2607.22690v1
- RECON（proof-trace memory benchmark；Status: Experimental；synthetic typed cases，不是生产 Memory 结构证明）:
  https://arxiv.org/abs/2607.16716v1

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- `SF-2026-ARXIV-2606-22844` — `arXiv:2606.22844v1`，RaMem，§3、§4.1、§4.3–4.6。LoCoMo 表 1，GPT-4o、GPT-4.1-mini、Qwen3-8B、Qwen2.5-3B相对 SimpleMem 的平均 F1 分别从 39.06、43.24、33.45、17.98 变为 51.66、54.23、44.55、24.65。正文用表 3 时间字段置换，子集数值不可当总体值。
- `SF-2026-ARXIV-2606-23195` — `arXiv:2606.23195v1`，Memory Contagion，§3–4、附录 A.3、A.5–7。表 1 为评分分布的一阶 Wasserstein 距离，不是错误率。温度 0，长度偏差两路报告的 95% 区间为 [9.05, 21.10]、[0.10, 3.30]；权威偏差探索性单次读数不能替代多次对照。§4.4 只测指定混入比例，不定安全阈值。
- `SF-2026-ARXIV-2606-23283` — `arXiv:2606.23283v1`，IMLogic / RootMem，§2.3–2.4、§3、§4.1–4.3、附录 C.1.2。模型挖掘、人工筛查关联；记忆级选择题用 GPT-5.1 作答，Top-30，最多 10 个规则单元，语义补充为 all-MiniLM-L6-v2。正文表 3 与原始对话输入的表 2 分开读。
- `SF-2026-ARXIV-2606-23525` — SelfCompact exact-v1；原泛trace非正文采用。本轮Daily2026-06-24补Jun23实际owner为[AGENT-CONTEXT Ch75](./75-context.md)的本任务view压缩时点段（AdaCoM后），并非持久Memory接纳。必要Source R17/最小PRE R22；保summary derived、未来依赖非无损、probe/重prefill与预算反侧，实际POST只据本日canonical后到层。
- `SF-2026-ARXIV-2606-23752` — `arXiv:2606.23752v1`，ESAA-Conversational，§4 表 1、§8、§9.4、§10。作者开发过程的单工作区自用案例，主要涉及 Codex、Claude 与 Grok；非跨团队对照，也不证明日志完整或支持取证级审计。
- `SF-2026-ARXIV-2606-24040` — `arXiv:2606.24040v1`，Multi-layer MeMo 版本操作，§3–4、§5.1 式 (28)–(32)、§5.2、§6–7。序列替换与结构差分是提案示例；正文用占位词元复算，实际更新、历史保留和回退仍待实验。

#### Source-specific Review notes

- SF-2026-ARXIV-2606-24151: `arXiv:2606.24151v1`; exact-v1 URL=`https://arxiv.org/html/2606.24151v1`; Method=`https://arxiv.org/html/2606.24151v1 — §3 The Metis System; 3.2 Text Reflection; 3.3 Code Generation; 3.4 Memory Manager`; Evaluation=`https://arxiv.org/html/2606.24151v1 — §4 Experiments; A.1 Profiling Experiments`; Non-proof=`AppWorld 与同一 experience set 只显示两种表示在 construction cost、execution efficiency、transferability 上互补；不证明生成工具在未知 API、权限变化或污染经验下安全。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-24428: `arXiv:2606.24428v1`; exact-v1 URL=`https://arxiv.org/html/2606.24428v1`; Method=`https://arxiv.org/html/2606.24428v1 — §3 Self-Confirmation Trap; 4 Execute-Distill-Verify`; Evaluation=`https://arxiv.org/html/2606.24428v1 — §5 Experiments; Memory Quality and Contamination`; Non-proof=`多 agent consensus 仍可能相关失败，且 tau2-Bench/Mind2Web/MMTB 与论文 temperature/retrieval 配置不证明开放任务；不确定时保存 raw trajectories 或拒绝写入。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-24535: `arXiv:2606.24535v1`; exact-v1 URL=`https://arxiv.org/html/2606.24535v1`; Method=`https://arxiv.org/html/2606.24535v1 — §3 Fleet-Memory Problem; 5 Governed Shared Memory Architecture`; Evaluation=`https://arxiv.org/html/2606.24535v1 — §7 Evaluation Methodology; 8 Results`; Non-proof=`self-evaluation、single tenant、focused scope probe、有限 workload 且无 comparand；staleness-after-supersession 与 visibility 延迟未完整测量，冲突时回退 tenant-local memory 或 single writer。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-24775: `arXiv:2606.24775v1`; exact-v1 URL=`https://arxiv.org/html/2606.24775v1`; Method=`https://arxiv.org/html/2606.24775v1 — §3 Method Overview; Representation, Extraction, Retrieval, Maintenance`; Evaluation=`https://arxiv.org/html/2606.24775v1 — §4 End-to-End Assessment; 5 Component Comparison`; Non-proof=`现有系统/benchmark 比较不证明单一实现普适最优；缺少生产 authorization、deletion SLA、并发一致性或真实 workload 时只能作为 lifecycle checklist。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25115: `arXiv:2606.25115v1`; exact-v1 URL=`https://arxiv.org/html/2606.25115v1`; Method=`https://arxiv.org/html/2606.25115v1 — §III System Design; Net-Value-Density; Three Decisions`; Evaluation=`https://arxiv.org/html/2606.25115v1 — §V Evaluation; Trust Under Poisoning; Real Hardware`; Non-proof=`task-drift benchmark 与 Jetson 两臂/Hub testbed 不证明 score 跨设备、用户或攻击迁移；低校准或高风险 entry 应拒绝共享并回退本地可信 memory。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`
- SF-2026-ARXIV-2606-25161: `arXiv:2606.25161v1`; exact-v1 URL=`https://arxiv.org/html/2606.25161v1`; Method=`https://arxiv.org/html/2606.25161v1 — §3 Method; Memory Transition Verifier; Transition-Ranked GRPO`; Evaluation=`https://arxiv.org/html/2606.25161v1 — §4 Experiment; HaluMem; Reliability of Consolidation`; Non-proof=`MemoryAgentBench/HaluMem/Mem-alpha 与 verifier judge 不证明真实用户 consent、并发 writer、poisoning 或 judge drift；低置信 transition 应拒写并保留旧版本。`; Artifact=`Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-25449**：Primary `arXiv:2606.25449v1`；Method `https://arxiv.org/html/2606.25449v1 — §3 Brittle Memory and Reclaim Evaluation; 3.2 Reclaim Protocol`；Evaluation `https://arxiv.org/html/2606.25449v1 — §4 Experimental Setup; 5 Results; 5.7 Boundary of the Fix`；未证明边界 `https://arxiv.org/html/2606.25449v1 — §7 Limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。
- **SF-2026-ARXIV-2606-25658**：Primary `arXiv:2606.25658v1`；Method `https://arxiv.org/html/2606.25658v1 — §3 Method; 3.2 Online Semantic Basis; 3.3 Dynamic Visual Memory Bank`；Evaluation `https://arxiv.org/html/2606.25658v1 — §4 Experiment; 4.1 Benchmarks and Metrics; 4.2 Implementation`；未证明边界 `https://arxiv.org/html/2606.25658v1 — §A Limitations`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-06090:start -->
- `SF-2026-ARXIV-2606-06090` — Daily `2026-06-05`；primary `arXiv:2606.06090v1`；Books review `books-review:SF-2026-ARXIV-2606-06090`。

  **已吸收的语义增量：** Treating memory as workflow execution state assigns durable status, decisions and handoff ownership separately from semantic document organization.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06090:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-06240:start -->
- `SF-2026-ARXIV-2606-06240` — Daily `2026-06-05`；primary `arXiv:2606.06240v1`；Books review `books-review:SF-2026-ARXIV-2606-06240`。

  **已吸收的语义增量：** Bitemporal valid-time and transaction-time operators define contradiction resolution and history semantics for persistent Agent memory.
<!-- daily-books-trace:SF-2026-ARXIV-2606-06240:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-07684:start -->
- `SF-2026-ARXIV-2606-07684` — Daily `2026-06-06`；primary `arXiv:2606.07684v1`；Books review `books-review:SF-2026-ARXIV-2606-07684`。

  **已吸收的语义增量：** Exact-v1 adds a source-specific mechanism and evaluation boundary not fully represented by the current owner proposition. The delta remains bounded by exact-v1 and does not transfer commit authority to an adjacent owner.
<!-- daily-books-trace:SF-2026-ARXIV-2606-07684:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-11806:start -->
- `SF-2026-ARXIV-2606-11806` — Daily `2026-06-11`；primary `arXiv:2606.11806v1`；Books review `books-review:SF-2026-ARXIV-2606-11806`。

  **已吸收的语义增量：** 生产 experience serving 要按 task cost structure 在 no experience、global injection 与 selective retrieval 间选择，以 quality、prompt cost、latency 与 break-even 联合决策。
<!-- daily-books-trace:SF-2026-ARXIV-2606-11806:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-12329:start -->
- `SF-2026-ARXIV-2606-12329` — Daily `2026-06-11`；primary `arXiv:2606.12329v1`；Books review `books-review:SF-2026-ARXIV-2606-12329`。

  **已吸收的语义增量：** Coding-agent memory 可用 append-only typed event log 作 authoritative state，并确定性投影摘要；pre-action gate 只消费既有 failure/fragility evidence。
<!-- daily-books-trace:SF-2026-ARXIV-2606-12329:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-13681:start -->
- `SF-2026-ARXIV-2606-13681` — Daily `2026-06-12`；primary `arXiv:2606.13681v1`；Books review `books-review:SF-2026-ARXIV-2606-13681`。

  **已吸收的语义增量：** evolving environment 的 memory 不应只保存最新摘要，而应保存 patch/update history，让状态变化、evidence capture 与 chain-level recovery可评测
<!-- daily-books-trace:SF-2026-ARXIV-2606-13681:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14106:start -->
- `SF-2026-ARXIV-2606-14106` — Daily `2026-06-13`；primary `arXiv:2606.14106v1`；Books review `books-review:SF-2026-ARXIV-2606-14106`。

  **已吸收的语义增量：** GUI memory 不应保存整屏即视为更多证据；应把成功动作压缩成 action-relevant crop，并把正常 retrieval 与错误恢复 memory 分开，以避免视觉上下文把 state error 转成 grounding/hidden-operation error。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14106:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-14275:start -->
- `SF-2026-ARXIV-2606-14275` — Daily `2026-06-13`；primary `arXiv:2606.14275v1`；Books review `books-review:SF-2026-ARXIV-2606-14275`。

  **已吸收的语义增量：** 层级知识库需要 path-indexed KV 原生持有 schema evolution：offline rewrite 以无 read-path lock 的一致性协议提交，budgeted navigation 在同一树上提供 anytime refinement。
<!-- daily-books-trace:SF-2026-ARXIV-2606-14275:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15405:start -->
- `SF-2026-ARXIV-2606-15405` — Daily `2026-06-14`；primary `arXiv:2606.15405v1`；Books review `books-review:SF-2026-ARXIV-2606-15405`。

  **已吸收的语义增量：** 长期 memory 应在 write time 生成事实/片段级 retrieval triggers，使未来 query 可通过描述性与联想线索命中，而不只按原文相似度检索。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15405:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15476:start -->
- `SF-2026-ARXIV-2606-15476` — Daily `2026-06-14`；primary `arXiv:2606.15476v1`；Books review `books-review:SF-2026-ARXIV-2606-15476`。

  **已吸收的语义增量：** 机器人 episodic memory 应保存 object identity、geometry、VLM descriptor 与 viewpoint evidence，并用显式关系谓词约束 retrieval。
<!-- daily-books-trace:SF-2026-ARXIV-2606-15476:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-15903:start -->
- `SF-2026-ARXIV-2606-15903` — Daily `2026-06-15`；primary `arXiv:2606.15903v1`；Books review `books-review:SF-2026-ARXIV-2606-15903`。

  **已吸收的语义增量：** Agent memory forgetting不仅由retriever/model决定，还由extraction、storage、retrieval与injection control-plane placement共同决定，memory topology必须版本化
<!-- daily-books-trace:SF-2026-ARXIV-2606-15903:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-16707:start -->
- `SF-2026-ARXIV-2606-16707` — Daily `2026-06-16`；primary `arXiv:2606.16707v1`；Books review `books-review:SF-2026-ARXIV-2606-16707`。

  **已吸收的语义增量：** 个性化 memory 可编译为 typed state 与 executable rules，以显式处理冲突、聚合与约束；代码执行权必须和记忆证据分离
<!-- daily-books-trace:SF-2026-ARXIV-2606-16707:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-17591:start -->
- `SF-2026-ARXIV-2606-17591` — Daily `2026-06-17`；primary `arXiv:2606.17591v1`；Books review `books-review:SF-2026-ARXIV-2606-17591`。

  **已吸收的语义增量：** Verbal RL 的持久状态应分 rules、episode evidence 与 compositional skills，并支持置信更新、冲突处理、停用和重新激活，而非单调追加经验摘要。
<!-- daily-books-trace:SF-2026-ARXIV-2606-17591:end -->


<!-- daily-books-trace:SF-2026-ARXIV-2606-19847:start -->
- `SF-2026-ARXIV-2606-19847` — Daily `2026-06-19`；primary `arXiv:2606.19847v1`；Books review `books-review:SF-2026-ARXIV-2606-19847`。

  **已吸收的语义增量：** `AtomMem: Building Simple and Effective Memory System for LLM Agents via Atomic Facts` 路由到 `AGENT-MEMORY`：AtomMem 以 Fact Executor 将长对话压成高价值 atomic facts，按事件层次与 temporal profile 演化，并由 associative graph 在查询时联结；memory owner 控制 extract/update/retrieve，原始对话保留为冲突校验 fallback。代价是事实抽取错误、属性覆盖和图扩散会造成不可逆记忆漂移。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19847:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-19911:start -->
- `SF-2026-ARXIV-2606-19911` — Daily `2026-06-19`；primary `arXiv:2606.19911v1`；Books review `books-review:SF-2026-ARXIV-2606-19911`。

  **已吸收的语义增量：** `Multi-Agent Transactive Memory` 路由到 `AGENT-MEMORY`：多 agent 记忆从各自 transcript 变为 transactive directory：agent 保存谁知道什么与证据位置，查询先路由到 memory owner 再取内容；目录过期时回落到广播/共享检索。其收益以额外索引维护、错误 expertise attribution 和隐私边界为代价。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19911:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20475:start -->
- `SF-2026-ARXIV-2606-20475` — Daily `2026-06-19`；primary `arXiv:2606.20475v1`；Books review `books-review:SF-2026-ARXIV-2606-20475`。

  **已吸收的语义增量：** `Marginal Advantage Accumulation for Memory-Driven Agent Self-Evolution`：按近似语义身份对齐op，在同batch对当前/候选memory作LLM效用差，再以op级EMA排名；proxy不是每次真实rollout或已证causalgain，低置信保旧是工程选择而非无劣化定理。语义误合并、judge偏差、旧trace覆盖及真实validation成本必须保留。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20475:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20529:start -->
- `SF-2026-ARXIV-2606-20529` — Daily `2026-06-19`；primary `arXiv:2606.20529v1`；Books review `books-review:SF-2026-ARXIV-2606-20529`。

  **本日已核采用边界：** typed observed snapshot仅由成功read更新，write后重新read，domainpredicate在writeboundary核；非appendonly长期memory或全部policyproof。机制唯一owner为[AGENT-TOOL-CALLING](78-tool-calling.md)，旧Daily/primary字段保历史追溯。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20529:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2606-20954:start -->
- `SF-2026-ARXIV-2606-20954` — Daily `2026-06-19`；primary `arXiv:2606.20954v1`；Books review `books-review:SF-2026-ARXIV-2606-20954`。

  **已吸收的语义增量：** `Learning What Not to Forget: Long-Horizon Agent Memory from a Few Kilobytes of Learning` 路由到 `AGENT-MEMORY`：LRE 用几 KB CPU scorer 在未来 query 未知时预测 history unit 是否 load-bearing，按 matched budget 保留原文而非神经压缩；memory manager 拥有 eviction，低置信时 pin credential/path 或回退更大窗口。代价是 scorer drift 与 verbatim 隐私存储。
<!-- daily-books-trace:SF-2026-ARXIV-2606-20954:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-05708:start -->
- `SF-2026-ARXIV-2607-05708` — Daily `2026-07-08`；primary `arXiv:2607.05708v1`；Books review `books-review:SF-2026-ARXIV-2607-05708`。

  **已吸收的语义增量：** 新增证据边界：Instead of rewriting full memory or independently summarizing fixed segments, MemAttention compacts one bounded chunk and reconciles it against a small related set before commit. The Memory Manager then observes co-access and physically co-locates likely co-retrieved chunks, using out-of-place relocation and garbage collection to reduce fragmentation without changing logical memory identity. Logical memory units own semantic identity, provenance and revision; the reconciliation policy owns derived cross-chunk updates; retrieval owns the selected evidence set; the storage manager owns physical placement, relocation and GC. Physical moves must not create a second semantic truth or silently change authorization/deletion state. 该 delta 已进入 `books/part-07-agent/77-memory.md#L348`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-05708:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-08716:start -->
- `SF-2026-ARXIV-2607-08716` — Daily `2026-07-10`；primary `arXiv:2607.08716v1`；Books review `books-review:SF-2026-ARXIV-2607-08716`。

  **已吸收的语义增量：** 新增证据边界：Separate memory maintenance from intervention: a memory agent turns trajectory evidence into a structured bank, then owns the control decision to remain silent or inject a concise, grounded reminder when future failure risk justifies Context cost. 该 delta 已进入 `books/part-07-agent/77-memory.md#L130`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-08716:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-22690:start -->
- `SF-2026-ARXIV-2607-22690` — Daily `2026-07-28`；primary `arXiv:2607.22690v1`；Books review `books-review:SF-2026-ARXIV-2607-22690`。

  **已吸收的语义增量：** 新增证据边界：Memory construction can be deferred until the query: retrieve a broad evidence superset, then construct a small query-specific view in bounded parallel windows. This preserves raw archive authority while making the constructed memory disposable, versioned and recoverable. 该 delta 已进入 `books/part-07-agent/77-memory.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-22690:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-16716:start -->
- `SF-2026-ARXIV-2607-16716` — Daily `2026-07-19`；primary `arXiv:2607.16716v1`；Books review `books-review:SF-2026-ARXIV-2607-16716`。

  **已吸收的语义增量：** 新增证据边界：A deterministic typed case grammar produces an authoritative provenance DAG and proof trace before LLM surface narration, enabling separate measurement of evidence coverage, edge preservation and reasoning correctness across long context, RAG, memory and oracle conditions. 该 delta 已进入 `books/part-07-agent/77-memory.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-16716:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-21051:start -->
- `SF-2026-ARXIV-2607-21051` — Daily `2026-07-24`；primary `arXiv:2607.21051v1`；Books review `books-review:SF-2026-ARXIV-2607-21051`。

  **已吸收的语义增量：** 新增证据边界：The teacher sees accumulated interaction history while the student sees the original state. One-step branches avoid compounding a learned world model; multiple teacher branches are packed into loss-bearing sequences. The resulting parameter update internalizes behavior that otherwise exists only in context. 该 delta 已进入 `books/part-07-agent/77-memory.md#L458`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-21051:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-21106:start -->
- `SF-2026-ARXIV-2607-21106` — Daily `2026-07-24`；primary `arXiv:2607.21106v1`；Books review `books-review:SF-2026-ARXIV-2607-21106`。

  **已吸收的语义增量：** 新增证据边界：A memory policy emits intermediate memory contents; a fixed retrieval/answer interface produces the final answer; masking subsets estimates token contributions to answer score, maps them back to memory actions and combines local rewards with global outcome reward. 该 delta 已进入 `books/part-07-agent/77-memory.md#L105`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-21106:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607.26520:start -->
- `SF-2026-ARXIV-2607.26520` — Daily `2026-07-30`；primary `arXiv:2607.26520v1`；Books review `books-review:SF-2026-ARXIV-2607.26520`。

  **已吸收的语义增量：** 新增证据边界：The memory store separates immutable identity from versioned content and records both valid time and transaction time, enabling time-travel retrieval and supersession. Bitemporal state prevents newest-write-wins from erasing history, but requires conflict policy, index maintenance and explicit authority over retroactive corrections. 该 delta 已进入 `books/part-07-agent/77-memory.md#L850`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607.26520:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-27773:start -->
- `SF-2026-ARXIV-2607-27773` — Daily `2026-07-31`；primary `arXiv:2607.27773v1`；Books review `books-review:SF-2026-ARXIV-2607-27773`。

  **已吸收的语义增量：** 新增证据边界：Immutable events and whole-memory snapshots form semantic commits; natural-language resolver selects a version, ID rollback restores and advances HEAD. 该 delta 已进入 `books/part-07-agent/77-memory.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-27773:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-27834:start -->
- `SF-2026-ARXIV-2607-27834` — Daily `2026-07-31`；primary `arXiv:2607.27834v1`；Books review `books-review:SF-2026-ARXIV-2607-27834`。

  **已吸收的语义增量：** 新增证据边界：Ordered PatchTest admits source-supported updates; chronology resolver declares visible version; durable before-image restores complete active map after reopen. 该 delta 已进入 `books/part-07-agent/77-memory.md#L1`，正文保留旧方案成立条件、约束变化、代价与下一重压力。
<!-- daily-books-trace:SF-2026-ARXIV-2607-27834:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-10509:start -->
- `SF-2026-ARXIV-2608-10509` — Daily `2026-08-12`；primary `arXiv:2608.10509v1`；Books review `books-review:SF-2026-ARXIV-2608-10509`。

  **已吸收的语义增量：** MAP-Graph 把共享记忆从相似度检索对象提升为带来源、权限、信任与 revocation ancestry 的安全状态：先做 permission filter，再按 path trust 排序，最后由 action-risk gate 决定是否允许高风险动作。作者的三域 synthetic benchmark、ablation 与 backbone transfer 支持该受控合同，但不证明真实组织权限、对抗性 provenance 或并发撤销已经安全。
<!-- daily-books-trace:SF-2026-ARXIV-2608-10509:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2608-21867:start -->
- `SF-2026-ARXIV-2608-21867` — Daily `2026-08-25`；primary `arXiv:2608.21867v1`；Books review `books-review:SF-2026-ARXIV-2608-21867`。

  **已吸收的语义增量：** MemGuard 将 verifier 的 reward、confidence、label 与 uncertainty 持久附着在每条 memory 上，并让这些 metadata 参与 admission、retrieval、冲突处理、summary 与 archival。四类 benchmark、四 backbones 和 matched runtime 支持其生命周期治理实例；verifier 偏差会被同样持久化，跨域校准与恶意观测仍未解决。
<!-- daily-books-trace:SF-2026-ARXIV-2608-21867:end -->

- `SF-2026-ARXIV-2602-00415` — Daily `2026-02-04`；[PolarMem exact-v1](https://arxiv.org/html/2602.00415v1) §3–4。6分针对极性读取知识缺口深入受影响机制；Otsu/uncertain margin取自模型Yes confidence，不是独立事实校准，Alg1 lexicographic TopK只是优先级并非hard exclusion。八VLM/六benchmark及固定知识库、部分模型/切片退步不授否定条件或无幻觉保证，training-free不等在线成本为零。未复现实验；root必要原源/当前owner写前通过，root实际正文及前后交接写后通过，日级Gate通过。

- `SF-2026-ARXIV-2512-24504` — Daily `2026-01-02`；[Thinking on Maps exact-v1](https://arxiv.org/pdf/2512.24504v1) §3.2.3、§4.1.1、§4.2.1–2、Table4与§5.5。采用拓扑/几何/时序的信息分账、engineered representation使用与自主memory形成分界、coverage停止与资源预算分界；不采NSM普遍最优、大小等效、内部因果或真实导航保证。未复现实验；root必要原源及当前owner写前通过，root实际正文与邻接写后通过，日级Gate尚待。

- `SF-2026-ARXIV-2602-03224` — Daily `2026-02-05`；[TAME exact-v1](https://arxiv.org/html/2602.03224v1) §4.3–4.5/Eqs9–13、§5.3/5.5及A.2必要边界。6分具体gap深入仅采用utility draft→规范refine→executor与双轨经验更新分工，不授bank/judge独立真值或安全authority。Math与其他task/trust趋势、judge依赖及额外calls保留；A.4仅HTML图标题未核图内prompt，不称实现已核，未复现。root已实际核必要源/owner及164行正文/160–169邻接与末注，POST通过；日级Gate待验。

- `SF-2026-ARXIV-2512-23959` — Daily `2026-01-02`；[HGMem exact-v1](https://arxiv.org/html/2512.23959v1) §3.3–3.6、§4.2–4.3、§5.2–5.4及Tables2–3。6分具体接口缺口深入，采用query-local实体锚点/update/merge对下次local/global retrieval scope的作用；derived描述/未知vertex插入非事实authority，merge负侧和构图/多调用成本保留。GPT4o/Qwen32B、有限steps/chunks近似预算不授全生命周期公平或可靠性；未运行实现，root必要原源与具体owner写前通过，root实际正文360、343–372邻接及2026末注非作者写后复核通过，日级Gate待验。

- `SF-2026-ARXIV-2601-05504` — Daily `2026-01-13`；[Memory Poisoning exact-v1](https://arxiv.org/html/2601.05504v1) §5–8。原评分保持，具体owner差额深入；采用processed-success/trust代理与接纳poison、accepted分母和utility分账；不采用EHR领域方案或通用防御阈值。未运行代码或复现实验；root实际必要源/现owner写前核通过并授窄锁；root已实际核正文/前后邻接及末注，非作者POST通过。

- `SF-2026-ARXIV-2601-08435` — Daily `2026-01-15`；[FineMem exact-v1](https://arxiv.org/html/2601.08435v1) §2.2/3.1–3.2/Alg1、B.2 Eq7–11、E.2/Table3。2+2+2=6，latest-update-step credit map具体gap深入；只采retrieved-entry分账proxy，非因果/真值或相同PG。nonempty/完整映射守恒条件、EARAalone下降、20%QA与epoch/steps混杂、单层架构和额外QA成本保留。未运行代码或复现；root必要原源/现owner写前通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-09636` — Daily `2026-01-16`；[PersonalAlign exact-v1](https://arxiv.org/html/2601.09636v1) §5/6.3、Table6与B.2/B.3。2+1+2=5，execution-aware prototype/current-state 的具体 owner 缺口深入；只采用行为轨迹相容与当前模式约束的 intent proposal，不采用 DTW 符号/阈值 recipe、online goal-success 或执行授权保证。离线 SSR/CER、完整分支49% false alarm、真实设备人工观察与版本/runtime局限保留。未运行代码或复现；root必要原源与 owner 写前批准，实际正文/前后衔接与末注经root非作者POST通过，锁释放，日级 Gate 未授。

- `SF-2026-ARXIV-2601-08079` — Daily `2026-01-15`；[MemoBrain exact-v1](https://arxiv.org/html/2601.08079v1) §3.2–3.3/Eq4–10、4.3–4.4/消融与Limitations。2+2+2=6，resolved Fold与未resolved Flush的具体consolidation缺口深入；图/状态由copilot推断，不授因果/事实真值，Flush不等删除。小预算、未训大copilot、工具调用增加与异步管理成本/早停反侧邻接保留；原轨迹可回读为工程退路，未冒称原全系统保证。未运行代码/复现；root实际必要源与现owner写前核通过并授窄锁，root实际正文/前后衔接非作者POST通过；日级Gate未授。

- `SF-2026-ARXIV-2601-08128` — Daily `2026-01-15`；[Embedded AI Companion exact-v1](https://arxiv.org/html/2601.08128v1) §3–4.3、§5–7、C.1。2+2+2=6，session静默触发 active/inactive 维护分工的具体缺口深入；Jetson8GB/Qwen7B int4 同模型、合成5用户/100k、A100 raw长context基线、inferredQA反侧、不同commit/动态prefix缓存限制近正文保留。stale-read、抢占/读写/恢复是工程验收推导，非作者保证。未运行实现或复现；root实际必要源/具体owner写前通过并授窄锁，root实际正文/前后邻接及末注非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2602-06470` — Daily `2026-02-10`；[UNO exact-v1](https://arxiv.org/html/2602.06470v1) §3.1–3.6/Alg1、§4.3/5及Tables2–4。2+1+2=5，直接consolidation失败→Critic runtime反馈的具体owner缺口定点深入；gap/Ward/Bayes条件不授噪声真值、固定直径或持续安全，LongLong预筛recall0、同base judge/BLEU人口与完整调用成本保留。未运行代码/复现；root必要原源与owner写前通过并授窄锁，实际正文/前后衔接与末注经root非作者POST通过，日级Gate未授。

- `SF-2026-ARXIV-2602-10560` — Daily `2026-02-13`；[GRU-Mem exact-v1 PDF](https://arxiv.org/pdf/2602.10560v1) p5–8、p11、AppB/p16。2+1+2=5，具体owner控制接口深入；update/exit不同GT条件、候选已生成、QA限定/3B与multi-question退步/无exit共存均邻近，未授无需evidence标签、真值或通用E2E提速。HTML不可得时必要PDF页实际render核读；root必要原源/实际owner PRE及实际两段/邻接/末注非作者POST通过，窄锁已释放；不授日级。未运行代码或复现。

- `SF-2026-ARXIV-2602-13967` — Daily `2026-02-18`；[Neuromem exact-v1](https://arxiv.org/html/2602.13967v1) §4–5、A.3/B相关 backpressure 与数据适配。2+1+2=5，具体 current-state interleaving 与生命周期成本迁移差额受影响深入；统一栈的可替换组件非原系统生产基准，串行阻塞非并发 SLO，不采 universal decay/raw always better/generative 无用。root 必要源及实际 owner PRE 通过；实际正文、完整邻接及末注经 root 非作者 POST 通过，窄锁释放，日级未验。未运行实现或复现。

- `SF-2026-ARXIV-2602-15329` — Daily `2026-02-19`；[EventMemAgent exact-v1](https://arxiv.org/html/2602.15329v1) §3.2.1–3.3/Tables3–4。2+2+2=6，event/FIFO/current-event reservoir retention 的具体差额受影响深入；灰度边界非语义、均匀frame inclusion非关键frame保证、32STM非总LTM，预计算/离线训练和OCR/streaming反侧近正文。root必要原源/actual owner PRE通过；root实际正文/完整邻接及末注非作者POST通过，窄锁释放。未核代码或复现，不授日级。

- `SF-2026-ARXIV-2602-15513` — Daily `2026-02-19`；[exact-v1](https://arxiv.org/html/2602.15513v1) §III及主表/训练规则；2+2+2=6，semantic obs/time/pose延迟到检索投影的具体差额深入。GT规则提炼、Qwen任务/SPL反侧、定位和read费用保留，不授对齐无错/无标签在线/全任务最优。root 必要源/actual owner PRE 通过并授窄锁；作者正文/完整邻接已顺读，root 非作者正文/完整邻接及末注 POST 通过，窄锁已释放，未核实现/复现，非日级 Gate。

- `SF-2026-ARXIV-2602-12735` — Daily `2026-02-17`；[exact-v1](https://arxiv.org/html/2602.12735v1) 必要方法/关键控制/直接限制；2+1+2=5，具体owner差额定点深入。仅采用正文条件机制；相关理论/效果强保证隔离，成本与回退近正文。root必要原源/actualowner PRE通过并授窄锁；作者正文/完整邻接已顺读，root非作者实际正文/完整邻接/末注POST通过，窄锁释放，未核实现或复现，非日级Gate。

- `SF-2026-ARXIV-2602-16313` — Daily `2026-02-20`；[MemoryArena exact-v1](https://arxiv.org/html/2602.16313v1) §3/4.1–4.6，2+2+2=6，评价反证/具体owner差额深入。只采同依赖 episode 的 partial progress/global success、depth decay 与 latency 分账；不授记忆普遍胜 raw 或 belief-state 保证。GPT-5.1-mini/5-mini 原文命名不一致、mismatch 未唯一归因与长搜索负载反侧保留。root 必要原源/actual owner PRE 通过，作者正文/完整邻接与末注写后顺读，root非作者实际正文/完整邻接/自身末注POST通过；未核实现或复现，不授日级完成。

- `SF-2026-ARXIV-2602-17913` — Daily `2026-02-24`；[TierMem exact-v1](https://arxiv.org/html/2602.17913v1) §2.1–2.2/3.1/5.2–5.4。2+2+2=6，summary sufficiency→raw escalation→verified provenance-derived回填具体差额深入；miss/verification错误、raw检索/更新删除成本与三epoch冻结人口近正文，不授可靠miss、raw upperbound或真实线上持续改进。root必要source/actual owner PRE通过并授窄锁；作者正文/完整邻接与末注实际顺读、root非作者实际正文/完整邻接/自身末注POST通过，锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-17049` — Daily `2026-02-21`；[exact-v1](https://arxiv.org/html/2602.17049v1) §3.1–3.2/Eq3/4/6、§4.1–4.2、§5.1–5.3/Table1。2+2+2=6，canonical trace→typed schema→partial-gap binding差额深入；严格medoid/完整encoder recipe不采用，binaryapproval非success、ownplan分母/组件控制/遮挡失败和生命周期费用近文。root必要source/actual owner PRE通过；作者实际正文/完整邻接已顺读，root非作者实际正文1526–1541/末注2101 POST通过，锁释放。未核实现或复现，非日级验收。

- `SF-2026-ARXIV-2602-22406` — Daily `2026-02-28`；[U-Mem exact-v1](https://arxiv.org/html/2602.22406v1) §3/4、Table3/4；2+1+2=5，冷启动utility探索的实际owner差额深入。邻居prior、差分非单条因果、坏记忆暴露、Gemini模拟反馈、冻结测试人口及调用/token成本近正文。root必要原源/actual owner PRE通过并授一段及自身末注窄锁；root已实际核新正文、完整邻接和自身末注，非作者POST通过，窄锁释放；未核artifact/复现，不授日级完成。

- `SF-2026-ARXIV-2602-22769` — Daily `2026-02-28`；[exact-v1](https://arxiv.org/html/2602.22769v1) 必要blocks51–69/71–77/78–85，2+1+2=5；fresh非原packet作者实际必要原证/actual owner核，final_audit独立PRE通过后获窄锁。只采用raw needle→constructed needle→end-to-end同consumer诊断，费用、直接反侧与原路径回退近正文。作者已实际顺读正文/完整邻接及自身末注，待root非写入者actual POST；未核artifact/复现，不授一般保证或日级。

- `SF-2026-ARXIV-2601-06789` — Daily `2026-01-14`增量；[MemGovern exact-v1](https://arxiv.org/html/2601.06789v1) §3–5/Limitations，2+1+2=5，初始症状Index→后取Resolution字段差额必要深入；只采用检索字段与历史行动readout分工，非新Search算法、time-leak已排或QC真值。标准化/质量控制共同变化、Qwen静态RAG反退、API/version抽象损失及全链治理/读取/验证成本近正文；Table1人口/均值口径不修。root必要原源/actual owner PRE通过；作者实际193–228完整写后邻接与本注顺读、限定diff-check通过，root非writer实际195–223完整邻接/正文209及自身note2117–2126 POST PASS，Ch77锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-06411` — Daily `2026-01-14`增量；[SEEM exact-v1](https://arxiv.org/html/2601.06411v1) §3–5/Limitations，2+1+2=5，raw passage→fused EEF→累计source-pointer union差额必要深入。只采用reverse join与理论全union/实测2×seed分账，不采双层结构新原理、来源指针⇒真值/因果/完整叙事；open-domain26.6<34.7、不同context预算、抽取/fusion费用和store污染近文，硬件/precision/完整seed及全token费用未披露。root同必要source/actualowner PRE通过并授RippleMem后最小单段/自身note锁；作者实际250–298完整写后邻接与本注顺读、限定diff-check通过，root非writer实际254–302完整邻接/新正文280与自身note2120–2132 POST PASS，Ch77锁释放。未核artifact/复现，不比无关v2，不授DAY。

- `SF-2026-ARXIV-2601-07582` — Daily `2026-01-14`增量；[ES-Mem exact-v1](https://arxiv.org/html/2601.07582v1) §3.2–3.3 Eq5–10、§4/5，2+1+2=5，boundary transition anchor→±w interval inherited-max→summary混合/raw回读差额必要深入。仅字段/读取选择，不采用Gaussian-MI/LLM-confidence真值或完整solver；T1/T2任务反退、T3只检读成本且Mem0更便宜、T4异协议、额外分段/summary/index/维护费用近文，硬件/precision/seed/全生命周期预算未披露。root必要原证/actualowner PRE通过并授SEEM后最小一段/自身注锁；作者完整邻接及本注顺读，root非writer实际完整254–308邻接/新282及自身2131末注 POST PASS，Ch77锁释放。未核artifact/复现，非DAY。

- `SF-2026-ARXIV-2601-09974` — Daily `2026-01-17`增量；[SPRInG exact-v1](https://arxiv.org/html/2601.09974v1) §3 Eq1–8/§4 Tables1–3/A1–2/D1–2/Limitations，2+1+2=5，更新候选→新adapter残差保留→query消费资格差额必要深入；不把buffer称训练replay、不把概率mix称rawlogit、不授真实drift或端到端净省。反侧/阈值人口及双forward/重评分费用近正文，root必要原证/actual owner PRE并授窄锁；作者写后完整邻接与自身注顺读，root非writer实际951–1008完整邻接/新967与969及自身2137末注actualPOST通过；随机对照只同训练数据比例而非全预算已准确修正，锁释放。未核artifact/复现，非DAY。

- 2026-01-28 来源遗漏补查，arXiv:2601.18771v1：本日具名必要 Source 复用；resume_20260128_audit 实际逐字拟文、对应正文完整局部邻接 PRE 通过，root授本段与自身末注窄锁。已写入，resume_20260128_audit 非作者实际正文、完整局部邻接与自身末注 POST 通过，窄锁释放；直接反侧/费用与失败回退近正文，未核artifact/复现。<!-- source-family:SF-2026-ARXIV-2601-18771 -->

- `SF-2026-ARXIV-2602-09255` — Daily `2026-02-12`补遗漏；[exact-v1](https://arxiv.org/html/2602.09255v1)。本日必要方法、关键评价与直接反侧经root独立Source限定通过，actual owner/完整局部及逐字拟文PRE通过后授本段/本人末注窄锁；作者已落实最小差额，review_20260214非作者实际新正文、完整局部邻接及本人末注POST通过，窄锁释放，不授DAY。原件、配置与隔离保证见本日具名review；未核实现/复现，保留旧基线、费用及失败回退。

- `SF-2026-ARXIV-2602-08382` — Daily `2026-02-11`补查；[Lychee exact-v1](https://arxiv.org/html/2602.08382v1) §3/4与必要Algorithm1/Appendix C及制备预算。2+2+2=6，query-independent latent bank与plaintext m、gate先rewrite和单向bridge遗漏具体差额深入；joint latent sampling/density与ratio未定义，不采用联合GSPO实现/梯度保证。gate质量112k75.78<nogate80.47、1.75M71.09<78.12；128错误样本中反向依赖35%非全人口率，offline/JIT/IO、不同最大batch与18.1GB估算边界保留，不授nearconstant/全质量提速/外部retriever不能条件化m。root实际必要Source与actual owner PRE通过并授窄锁，作者已写与顺读完整邻接，root非写入者实际383–410/新391完整邻接与2165自身末注POST通过，Ch77窄锁释放；未核artifact/复现，不授DAY。

- `SF-2026-ARXIV-2603-07978` — Daily `2026-03-11`补查；[OSExpert exact-v1](https://arxiv.org/html/2603.07978v1) §3/Alg1、§4/Table2–3、Limitations/A预算必要142–244/232–307/308–411/417–435/689–716。2+2+2=6，failed-unit memory向runtime早停proposal的具体差额深入；有限失败非不可解、逐步截图不移除、requeue未授全局R、mixed耗时不授无损质量，全部预付探索/primitive/LoRA/cache费用和旧路径近文。review_mar11_continue实际Source/Ch77 owner与逐字PRE通过，root授原1065完整后单段+本人注窄锁；作者actual1037–1078完整局部与Ch76/78/81交接已读；新增已写，review_mar11_continue非writer实际完整正文/邻接与本人注POST通过，窄锁已由root确认释放，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-07997` — Daily `2026-03-11`补查；[CMMR-VLN exact-v1](https://arxiv.org/html/2603.07997v1) III–V/TableI–III必要73–224，2+2+2=6，成功全route逐view与失败局部decision写入粒度差额深入。首错来源、episode次序/经验初始化与scene可见性、W/Detic训练未闭合，不补oracle/无预付经验；主/消融人口与真实20instruction30%反侧保本日证据；成功/曾访问/路径效率分测、全费用与旧路径近文。review_mar11_continue必要Source与actual owner/逐字PRE通过，root授HIMM完整段后单段+本人注窄锁；作者actual20–78完整局部、Ch76/78入口与必要原证已回对并落实；review_mar11_continue非writer实际完整正文/邻接及本人注POST通过，root已释放窄锁，不授DAY、artifact核验或复现。

- `SF-2026-ARXIV-2603-18743` — [Memento-Skills exact-v1 PDF](https://arxiv.org/pdf/2603.18743v1) §2.1–2.4/Figure9、§3.1–3.2/Figures10–12；仅合成目标/同主题hard-negative的有限对比路由及检索—轨迹—迁移分账。标注代理、InfoNCE/policy归一化差异、库增长与rewrite组合、GAIA有限transfer、feedback/冻结协议和全构建/使用费保留；不采校准Q/最优收敛、零训练费或自动编辑安全，未核实现/复现。

- `SF-2026-ARXIV-2603-17683` — [exact-v1](https://arxiv.org/html/2603.17683v1)§4–6/Listings1–4/Eq9–17/Table2/§9与B单turn时序。仅课程完成→整批facts继承的验收粒度/版本错配与作者负观察；不采50–94×、onlyperception或架构已验证。系统v1/v2换backbone、循环/全调用费用保留；未核代码或复现。

- `SF-2026-ARXIV-2603-17621`：[exact-v1](https://arxiv.org/html/2603.17621v1) §2–4/Table1、A.3/B/C.1–2必要段；仅双可变经验生成—消费—训练接口、后续outcome代理与分条件验收。严重off-policy、静态经验/自蒸馏反侧、SWE筛选与训练评价、锁等待和全费用限制保留；不采用因果效用、单调改进、零费用/尾时延或完整训练recipe。未核代码/复现。

- `SF-2026-ARXIV-2603-18272` — [ExpRAG exact-v1](https://arxiv.org/html/2603.18272v1) §3–4/Tables2–4、§5.1、B.3–6及F/Table17；仅固定只读 bank 的消费训练/部署人口、assistant-only 成功target与动态 Context/KV成本边界。目标任务示范可用性、Gemma/空bank/错配反侧、scripted failure不等自生错误与全费用限制保留；不采通用OOD、持续write、zero-target-experience、越训越泛化或v2新结论。未核代码/复现。

- `SF-2026-ARXIV-2603-17244` — [Kumiho exact-v1](https://arxiv.org/html/2603.17244v1)，必要§6.3–6.5/§8–9、§15.2–3/15.6/15.9–16.1；只采tag视图/历史revision候选/消费选择分责及derived增强/重排费用。强AGM全链路、max融合precision不降、零成本/零泄漏、模块唯一归因及生产SLO不采，保旧revision排序反侧/同源偏差/全费用；未核代码/复现。

- `SF-2026-ARXIV-2603-17781` — [Facts exact-v1](https://arxiv.org/html/2603.17781v1)，必要§3–7/Alg1/T1/3–5与§8/9.7。仅候选密度触发显式字段核对/重排的有限分支；保synthetic单值、解析80%反侧、key/版本范围、2k/k与lookup/重排口径及全费用，不授全准确、架构定律或全成本O(1)；未核代码/复现。

- `SF-2026-ARXIV-2603-17787` — [exact-v1](https://arxiv.org/html/2603.17787v1)必要§3–9、Appendix C Algorithm5/7、E routing边界及F E4。仅critical/supplementary与会话增量投递的消费分责；保此前Context有效前提、TTL陈旧、schema/质量反退、judge与并发未验、完整费用。未采完整同步recipe、无损/无泄漏或执行保证；未核代码/生产部署或复现。

- `SF-2026-ARXIV-2603-23234` — [MemCollab exact-v1](https://arxiv.org/html/2603.23234v1)必要§3–5/Eq1–8/Alg1–2/T1–3、A/C/D/G；仅同task跨模型轨迹差异→trigger/enforce/avoid候选构造与分类后读取资格。保weak-only配对非双标签验证、MATH划分及正文/table身份未闭、softguidance非无偏/指数剪枝证明、反退/单seed/平均turn非净费和全成本；不采通用迁移、完整recipe/事实权限，未核artifact/全部轨迹图/复现。

- `SF-2026-ARXIV-2603-25973` — [exact-v1](https://arxiv.org/html/2603.25973v1)§3/4.1/4.4–4.5/limits及AppendC/E必要条件；2+1+2=5。source×objective反側，保同用户/目标/metric、source长度混杂、活跃人口/离线proxy、single-run/cutoff/总费用边界；不采通用memory最优/真实满意，未核旧methodpaper/code/复现。

- `SF-2026-ARXIV-2603-28716` — [D2Skill exact-v1](https://arxiv.org/html/2603.28716v1) §3.2–3.3/Eq1–9、§4.1–4.3/T1–3及§6；仅同policy有/无注入基线维护与验证冻结。保shared step-credit非个体causal、shaping变目标、弱模型失败/任务反退、best-over-run与反思/训练全费；不授共同seed、收敛或自动skill执行安全，未核artifact/复现。

- `SF-2026-ARXIV-2603-29640` — Daily2026-04-02补04-01；[exact-v1](https://arxiv.org/html/2603.29640v1)S3–6必要，2+2+2=6，仅literature cold-prior与full-run分析/持久context两人口分责。保去Analyzer保raw仍plateau/去Cognition慢冷启非matched全部费用、只5selected/1773/105与RL150/300对T3 250口径，全搜索/验证费未全披露；不采用AIforScience解法/有害recipe/普遍kernel更快，未核代码/复现。
- `SF-2026-ARXIV-2604-08124` — [exact-v1](https://arxiv.org/html/2604.08124v1) §3–4.5/Limit；E1/E2/E3的initial/runtime消费时点及条件化训练，保静态HEK与policy移动、训练/检索依赖和反退；mask经验loss非无forward影响，不授已完全内化/可删bank，未核实现/复现。
- `SF-2026-ARXIV-2604-08000` — [exact-v1](https://arxiv.org/html/2604.08000v1) §3.1/4.2–4.3/5/6.1/T4/6.5；silent/fast/full与深读后仍abstain，保旧anchor/subtree遗漏、异步freshness和1.3–1.5s实测均值/全费，不授<1s、constant lifecycle成本或action authority，未核实现/复现。

- `SF-2026-ARXIV-2604-12285` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12285v1)§3.2–3.4/§4/Tables1–4/Limitations/C.1–3，2+2+2=6，checkpoint语义切片与summary/raw/archive-crosslink具体owner差额深入。阈值为语义proxy、图边非truth/ACID；query与maintenance分账、Temporal反侧及C2 F1下降保留。只文本记忆条件，未核artifact/复现；reader R14必要Source/R15 date/R19逐字PRE与R23实际正文、完整邻接及本人注POST通过；作者同步本人注并实际读回，不授DAY。

- `SF-2026-ARXIV-2604-18478` — Daily2026-04-22补Apr21；[exact-v1](https://arxiv.org/html/2604.18478v1)必要Source与本日SUP有效，原分6，具体接口差额必要深入。仅采用上述条件机制，支持/直接反侧与全费用近正文，不授一般无偏、真值、无损、安全或SLO。root实际owner/逐字PRE及保存正文、完整两侧与本人注POST均通过，窄lease释放；作者行政同步并实际读回；未核实现/复现，不授DAY。

- `SF-2026-ARXIV-2604-20572` — Daily2026-04-24补Apr23自然日；[exact-v1](https://arxiv.org/html/2604.20572v1)必要机制/评价与直接反侧，2+2+2=6，具体owner缺口受影响深入。采用边界、失败退路与全部费用近正文；不授通用质量/安全或生产SLO。fresh实际必要Source与owner/邻接，root逐字PRE通过并授两段与本注窄lease，作者已保存并顺读完整邻接；root非writer实际新正文/完整前后/本人注POST通过，窄lease释放，仅行政同步；未核代码/复现，不授DAY。

- `SF-2026-ARXIV-2605-15343` — Daily2026-05-19补May18；exact-v1§3–5/Eq1/T1/A/B/C测量/D/E/F/G/H/J1–2必要域由readerR75唯一实际原证、作者完整消费，2+2+2=6。仅active-set重算/两权重与retrieval消费者；保Bayesian操作含义、raw strength r.089/oversplit20%、内外测量/事后子组/stable NC优与replay非完整loop及全费，不授真实心理/事实后验或安全；未核artifact/像素/复现。

- `SF-2025-ARXIV-2509-04439` — Godel，Daily2025-09-06补Sep5；[exact-v1](https://arxiv.org/html/2509.04439v1)Newton80实际§3.1–3.5/4.1–4.3/5.1–5.3/T1–3/6、A.1–A.2/B/C.1–C.2/T4–5必要域直接复用，2+1+2=5；作者未第三Source。仅参数化/类型化概念→读时填参组合；保事后轨迹/类型提示权限、100题/160seed、Oracle@2跨尝试、顺序/低retry和输出费反侧/全费，不授全部lifelong或语义兼容。未核完整模板/像素/代码/原puzzle/运行或复现；作者当前完整owner邻接已读，Newton83逐字PRE通过，root已协调本指定精确位；本批准一自然段/独立marker/本人注已真实保存，Newton89一次实际非writer完整新增/直接完整两侧/本人注POST通过，本指定窄位已生效释放，不预整日DAY。
- `SF-2026-ARXIV-2610-03902` — [exact-v1](https://arxiv.org/html/2610.03902v1)，Daily2026-10-07/Oct6窗，2+2+2=6；§3–7及primary C2、长度／来源过滤／截断反侧；采用通用修订与全生命周期成本比较，不采用医疗应用效果；reader1必要Source/date/owner及literal PRE/实际POST另记，未核实现或复现。

- `SF-2026-ARXIV-2605-26252` — Daily2026-05-28补May27；独立reader实际[GEM exact-v1](https://arxiv.org/html/2605.26252v1)§2–4必要源/日期合证与Ch77具体owner，2+2+2=6受限设计缺口深入。仅read本身salience更新的policy/receipt分责，平台retry/replay条件为本项目推导；保四operator/six条件与Kuzu prototype非量化证明，不采CRUD不可能、语义依赖真值或salience容量硬界。未核code/实测；root授WorldDB段后本单段及本人note，实际POST见本日SUP/REVIEW，不预DAY。

- `SF-2025-ARXIV-2509-09207` — Carson，Daily2025-09-13补Sep12新论文memory机制；[exact-v1](https://arxiv.org/html/2509.09207v1)§3–7/T3–7/11/B必要域，Zeno61首Source/65早artifact原输出、Carson R50一次采用，2+1+2=5，唯一Ch77。仅当前branch祖先scope×角色三级粒度，保跨branch依赖/原始回读、摘要非真值/授权、230/pass@5/共同成功最低费用分母及全失败费。Aug27早benchmark软件不重计，不采普遍安全/净SLO/laptop实测或工具武器化细节；未核全图/代码、攻击或复现。Zeno67逐字PRE/root新授R50原三项后本次真实保存，Zeno74唯一实际nonwriter完整新增/完整直接两侧/本人注/限定diff POST通过，第11实际整合生效并释放指定窄位；本注仅同步既成事实，不第三核或预DAY。
- `SF-2026-ARXIV-2610-25425` — Daily2026-10-21补Oct20；oct21_resume_core_author B-R32必要Source/actualowner/完整PRE原样通过，root授精确单段+本人注。作者已保存批准稿并自读完整邻接/本人注；独立复核者B-R36一次actualPOST通过，窄位生效释放，仅行政同步不第三读；未核代码/复现，不授DAY。
- `SF-2026-ARXIV-2610-25373` — Daily2026-10-21/Oct20；C07必要原源/actual owner/完整最小PRE已由独立复核者R210通过，依root精确窄授保存原批准单段。采用边界与反侧/全部费用保正文，不授通用保证或实现/复现。作者已自读实际完整新增/完整直接两侧/本注；独立复核者R213一次actualPOST通过，窄位生效释放，仅行政同步不第三读，不授DAY。

- `SF-2026-ARXIV-2606-01435` — Daily2026-06-03补Jun02；精确v1 §3–5/6.4必要机制/whole-pipeline对照与反侧，原7。reader R9独立必要Source/实际owner及原单段PRE通过，root完整目标/邻接读取后按原样保存；未反投v2隔离数据，未核实现或复现，不把max/序号当truth。独立reader R11已实际完整新增/直接两侧/本人注POST通过，窄位生效释放，不预DAY。

- `SF-2026-ARXIV-2606-15405` — Daily2026-06-16旧retained链恢复（Jun17补查发现），原June13/3+3+3=9保留；exact-v1 §3/4.1/4.4–6/T2–4/Limits/E必要，associationcue只索引/回host与softtopicbypass差额。保scenecue人口、QA协议/长答judge共因、Persona全费/用途及offline更新边界，不授全trigger必要/全库可达/在线或SLO；未核实现/复现。root§37已唯一实际完整POST通过，本指定窄位生效释放；本句仅同步既成事实，不重Source/正文或预DAY。

- `SF-2026-ARXIV-2606-17628` — Daily06-18补Jun17，2+2+2=6，消费root§78首次必要§3/4.1–4.4/T1–3/Risks，仅retrievedselected对照proxy→privilegedteacher→studentprefix四行为KL。保rho/gamma非因果/校准、空组/stream顺序、train权限不部署、InterCodeT1/T2人口不同/MiniHack反侧与全部维护训练费；未核代码/复现或安全；sole整体PRE§82通过，作者已窄SAVE，实际POST待后到记录。

- `SF-2026-ARXIV-2606-17803` — Daily2026-06-18补Jun17；精确17803v1，消费sole§93必要3–6/D2/E2。20token prompt、8rollout×10GRPOstep是作者配置，回答后写入不等同题先适配；无GT memoryreward不等无PRM监督。保offlinebestmemory/先subset选优、QwenAIME verifier@2=16高过ELM12/13与ZS55-v50异口径、Llama140s反慢LoRA70及负flip分母等反侧。不冒全人口/独立泛化/净速，未核代码或复现，原6不变；sole§99完整PRE通过，实际保存/自读/POST仅按canonical真实层。

- `SF-2026-ARXIV-2606-18144` — Daily2026-06-18补Jun17；exact18144v1，本作者§78必要3.1–4/3.8/4.1–4/5/6.1/A与B定位、sole§130反例独核。只stock-v-flow与实测proxy/负controller资格，严格rise-then-fall/完整index形状已隔离，不全familyH。保+0pp causal gate、χregime/posthoc/异backbone不可比、真实标签模拟tie/dispersion有限、H3gaming/H4未跑/H6CI跨0；不采实际year/$/CO2数字，L40S/T4/H100配置与所有训练/写放大校准费保留，未核artifact/硬件长跑/复现，原6不变，sole§135完整PRE通过，实际SAVE/selfread，待sole实际POST。

- SF-2025-ARXIV-2510-25017，Daily2025-10-31补Oct30，6分；exactv1§3–5/T3–6本日必要记录，R62必要已通过。只nodeprovenance/实测批准confidence/STM-LTM差额，不把LLM解释/校验器当完整因果或安全；保TC95各自peak/token非总费、validation吞吐小退、parser人修/真实全费，未核像素/实现/复现。R63全文PRE/root窄位后实际SAVE，自读/POST据本日实际层，Draft。

- `SF-2026-ARXIV-2610-33158` — Daily2026-10-28补Oct27；[GEMS exact-v1](https://arxiv.org/html/2610.33158v1)III-A/B/IV/V-A/C/D/E必要，2+1+2=5，仅直接LLM time_view/relook/recall消费versionedrender、primitive close/copyappend+固定pose换visit读口，非generic3DGS类比/环境动力学。Eq6只存Gaussians/keyframeposes不保原RGBD，回原观测是项目另行保留引用要求非原已实现；旧primitive假设保留非长期imageexact/对象ID/精确变化时刻，static仍render、local100iter不含scaleReg。3real×4visit244QA/COLMAP+RealSense与12synthetic≥3visit229QA/97changes共473 expert核GT；GPT5.6-Luna1–5缩[0,1]judge非binaryacc或独立人审回答，allimages同时原帧/无NVS非版本单因控制。Real60.9<allimages63.2/syntheticstate58.1<59.6；NVS ablate只已调用两tool245题/samebudget联禁time_view+relook，+6.6非全473/各tool因果。AriaPSNR29.23<GaME31.12/O32.32、depth2.28>1.15，不授重建等价；update2+5scene/DA3补hole非O-SCDRGBonly同权限。存储仅各一real/synthscene、4visit.98GiBfp16/1.95fp32对2.73key/3.94full，排OWLcache/工具/LLM/峰值，changes累计非constant。HW/dtype(除存储)/numerictoolbudget/token/fullwall/repeatCI ND，外推新pose伪影与pose-depth噪声不删；未核代码/复现。Uniquev1Fri23 18:00:02UTC/CommentsCodeData非早稿，DOI title/findable/arxiv.content registered27 03:57:30Z联合BJT27。Sole首次必要/date/actualowner差额通过，root授HIMM后/CMMR前两段与本人注，author实际SAVE完整自读/两肩/note，待sole一次actualPOST不预I。

- `SF-2026-ARXIV-2611-02667` — Daily2026-11-04，exact-v1，2+1+2=5；消费root R109首次标准必要，不重复Methods/核代码/复现。仅session-final减initial、跨session平均的用户activation状态接口；保whitebox/坐标绑定、All非全turn、40simusers/同profilejudge、不同Elo候选池/冲突偏好与全费。root R121 actualowner/完整稿通过并授位，作者已SAVE；actualPOST以后到本日REVIEW为准，不预签。

- `SF-2026-ARXIV-2611-02338` — Daily2026-11-04（Nov03BJT）；[MemShift exact-v1](https://arxiv.org/html/2611.02338v1)，1+2+2=5，设计反证受影响域深入。`nov04_source_slice`唯一首次必要§3–5核心、§6.1–6.3关键控制与反侧、Discussion/Limitations、C.4必要控制定义与E计算费用；未读54页全附件/全native实现。root actualowner与本最小稿PRE后仅授本段及本人注。仅citation支集不等后来scope membership/时钟依赖、漏失效与已失效重算/未失效交付分验；保sourcekey近全刷新且漏纯clock、gold evaluator D1为上界且多读typedrecords、程序删除反退/跑通非正确、reader及presentation变化。20world/20fresh、同generator worldbootstrap与模板定义人口不授真实个人事实/并发；43项同gold重算不是生产能力，nativeadapter无日志不臆造m/r。全部ingest、范围/时间/删除传播、重算/程序、reader/export与复测费均计，未核代码或复现。实际SAVE及完整新增/直接两肩/本人注自读后交root唯一POST，不预I/DAY。

- SF-2025-ARXIV-2511-03506 — Faraday，Daily2025-11-07补Nov06；HaluMem exact-v1题摘/3–7全部采用式/T3–5、B标注/C全部评分回答prompt，2+1+2=5，AGENT-MEMORY逐session参考操作覆盖漏斗gap加深。保gold/提取/目标field和update全人口分母、FMR拒全陷阱/topk非whole-store因果、synthetic/部分human与共享judge、1.15%原反侧及全部费用；不采真实用户/普遍可靠或净SLO。未核全样例/图像素/数据代码或复现；PRE/root精确位/SAVE/fullselfread/solePOST仅本日canonical后到实际层，不预签。

- `SF-2026-ARXIV-2611-04494` — Daily2026-11-05窗Nov04；2+2+2=6；S126 exactv1 §3–6必要及S127 actualgap深入/完整两段PRE；captureaccepted/semanticcommit/querysupport三状态、boundedneeds/历史Unknown，保6/648与feature97.7%/相机handoff和cloud费用、无完整recall因果净收益。消费唯一非writer必要/actualowner/完整PRE，作者亲读实际完整双肩接受；未核实现或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-05108` — Daily2026-11-05窗Nov04；2+2+2=6；S101 exactv1 §3/4.1/5–6/B1/B3/B5通用状态/预算必要及S102 actualgap深入/完整单PRE；首解时间/质量、后续改进与finalselection分责；hindsight非deployselector、联合state/短stream/卡片反侧与全费，不引科学预测方法或领域指标。消费唯一非writer必要/actualowner/完整PRE，作者亲读实际完整双肩接受；未核实现或复现，窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03930` — Daily2026-11-05窗Nov04；3+2+2=7；sole S134 exactv1 §3–6/S1/S3/S4.5/S5/S9–11及通用SE必要/条件标签actualgap深入、S135完整两段PRE；goldbearing为离线instrument非retrieval、samefiller非长度placebo，保reader-session-position/interactionnull与零调用-未调用-未披/形成全费边界，不采用科学coding。作者实际读当前完整双肩/相邻交接接受唯一完整PRE；未核像素/代码/实现或复现，窄SAVE/fullselfread后原nonwriter sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2026-ARXIV-2611-03743` — Daily2026-11-05窗Nov04；2+1+2=5；sole S136 exactv1 §2–4/D4/C7及Fig3原SVG必要与条件人口/负结果受影响深入、S137完整单段PRE。作者实际读干预矩阵完整前段/独立SF与逐session参考操作全后段及Ch76/78接口接受。各system complete检索子集非统一oracle，不作同人口能力因果；固定selfreflection未一致改善，非普遍有害；50.5→48.9为MemZero-Mem0柱非跨系统average错标明确未采用，C7比较对象另立。仅此非数值诊断，不授ontology-RL整套修复/科学应用或实现复现；全审校/额外guidance/回答/效用回归费保。窄SAVE/fullselfread后sole actualPOST按本日后到真实记录，不预I/DAY。

- `SF-2025-ARXIV-2511-10030` — Daily2025-11-15补Nov14；sole R68首次exact-v1方法/Alg1/评价/配置与具名regret依赖必要由writer消费，2+2+2=6，仅团队信息训练检索表示→受限可见个体query与双bank候选consumer差额深入。保globalpoststep反馈、KL/mask未闭/credit非唯一、topk非整库分布、真实concat非线性≠actionmixture及λ固定时Θ(T)依赖/全费；regret强命题具体隔离、不以接口整合授该保证，重开条件在本日canonical。未核图像素/代码或复现，不采纯local充分性/真实个体credit/免费适应；实际PRE/SAVE/fullselfread/same sole POST只本日canonical实际层。

- `SF-2025-ARXIV-2511-13410` — Popper，Daily2025-11-19补Nov18BJT；Mem-PAL exact-v1机制Ohm18分层复用，事前2+2+2=6/R78；本轮Sx2/Sx4/T2/A3、A2人审/评价setup与A4人审比较实际标准补缺。仅log→situation/background与topic→principle、requirement-v-solution消费者内容资格gap深入；保局部20logs/派生caused-by非真因果、合成100用户/末月时序/5用户人审、六次judge-v-人类tie与外部仅MT/MP换协议及全费。不采真实画像/满意/完整长期连通或净省，未核图像素/代码/真实用户或复现，current-v2收录不回填v1。完整PRE/SAVE/fullselfread/sole实际POST按本日真实后到层，不预签。

- `SF-2025-ARXIV-2511-13593` — Popper，Daily2025-11-19补Nov18BJT；O-Mem exact-v1 §3式1–12本人实际核，R94首次实际§3–6/T1–6必要完整消费，事前2+2+2=6/R92、R97受限标准/唯一gap。仅可更新attribute/event画像与topic/clue→原interaction并行汇合的对象/谱系分责差额深入；保NN/零频guard未闭非完整recipe、单次/外引baseline/数据与子类反退、读时费用非全生命周期及退路，不采真实画像/当前意愿、自主持续改进或原子更新保证。current v2/v3存在非实质变化信号，未全晚稿/附件/图像素/核代码或复现；完整PRE/SAVE/fullselfread/sole实际POST按本日真实后到层，不预签。

- `SF-2025-ARXIV-2511-12960` — Popper，Daily2025-11-19补Nov18BJT；ENGRAM exact-v1定义先3.2–4即停、事前1+2+2=5/R117，后3.5/4–6/AppA/T1–4标准，R118受限采用/独立命题与唯一gap通过。仅每type候选入口→合并去重/全局预算、候选保护非最终type覆盖差额深入；保K25-v表20/联合schema与信息预算混杂、judge共源/任务反退、search-answer非全形成维护费及退路，不授最优K/真实facts或完整召回。12987共同底层不重复计贡献，其FactCard/citation独立反侧NC保；未全prompt/晚稿/图像素/code或复现，完整PRE/SAVE/fullselfread/sole实际POST只后到真实层，不预签。

- `SF-2026-ANTHROPIC-COMPONENTS-AGENT-MEMORY` — Daily2026-11-07，官方2026-11-06页面；2+2+2=6，标准审阅后仅跨文档需求与派生表示膨胀的具体 gap 深入。采用 §Dreaming can build new memory representations / Figures10–12 的条件边界；25问、小样本法律任务与作者评价不授普遍收益或全生命周期净成本。Figure14 同时改变 single-owner 与 verbatim，未单独归因；日志也非外部事实真值。未核实现/复现，实际 PRE/SAVE/selfread/非writer POST 以本日记录为准，不预签日级完成。

- `SF-2026-ARXIV-2607-05511` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 §3–4/T1–4必要及同forward动作门/残差query检索真实gap局部加深。保纯latent/softprompt反退、预建-v在线/构建query费用、三LoRA、模拟长时段非O1与权限分责。未核artifact/复现；实际PRE/窄位/POST以后到事实为准。

- `SF-2026-ARXIV-2607-05844` — Daily2026-07-09补Jul08；2+2+2=6，exact-v1 S3–6及必要A，仅exact-vsemantic targetedtombstone/未到抑制-v读取projection权限差额深入。保deterministicpredicate/benignacceptedops、sameinfoflat tie、282slice/50synthetic/13handle、compactioncurrentview/非BFT及全费；不采自然语言自动真值/普遍更准或服务安全，未核实现/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2026-ARXIV-2607-07436` — Daily2026-07-10补Jul09；exact-v1 §3–9/C1–2安全受影响域R54有效，2+2+2=6，仅固定binarychannel均值偏移-v退休门差额。保有限样本非绝不退休/symmargin、注入-v真实judge、QC非语义/flag-vscore、小eval/capeviction/漂移与全费，不采全局floor/任意自适应安全。未核全部附件/代码/复现；R59完整PRE/窄位后真实SAVE/selfread，sole actualPOST只以后到真实层生效。

- `SF-2025-ARXIV-2511-21678` — Daily2025-11-28补Nov27，2+2+2=6；R47 exact-v1 §3–4/T6/6.2/7必要，仅visual-v-logic schema/retrieval与gold更新时钟gap。保同gold自分析非独立根因、错误guideline不复制成知识、reference45 Placeholder非正面证据、RealWorldQA/跨bench/attentionmap反退及全费；未核代码复现，不授无泄露/终身可靠或solver内部attention。

- `SF-2026-ARXIV-2607-05690` — Daily2026-07-09补Jul08；原2+2+2=6，exact-v1 §3/5/5.1/6/6.1/7/9/10核心标准，唯一完整memory操作时延×等待预算→逐步检查能否执行的placement/read-clock差额深入。保AppleM4/Docker/小store、delay非真实WAN、五workload/近规范action匹配、预算排guardwrites、notes小任务反胜/per-turn差不显著、local不解ID碰撞正确性与全费；不采83×E2E、认知构成证明或通用微秒/零误拦，未核artifact/复现。完整PRE/实际POST依本日后到，不预I。

- `SF-2025-ARXIV-2512-04763` — Daily2025-12-06补Dec05；R73 exact-v1§3–4.4/T1–5/D1–4已充分标准层复用，2+1+2=5；仅operationadapter/teacher-vstudent bank消费gap深入。保第三stage goldQA非纯蒸馏、NONE不授无变更、原图-vcaption支持不齐、同teacher/judge/两testdialogue、stage时长非端侧全请求与全费；不授local privacy/一致写入，未核全源码/复现。完整PRE/真实SAVE/selfread/solePOST以后到层。


- `SF-2025-ARXIV-2512-03627` — Daily2025-12-05补Dec04；exact-v1 §3–4/T1–2，2+2+2=6，sole R56。仅hierarchical KG维护-v-periodic参数消费的删除/修订时钟差额深入；保Eq7/9输入/调度未齐、BF16/A100/Qwen7B、NAT/G7–12反退和检索人口不独立/全费。版本协议是本项目要求非作者既实现，不采同步撤销/无泄漏泛化，未核实现复现；PRE/SAVE/POST以后到实际记录。
- `SF-2026-ARXIV-2607-12893` — Daily2026-07-16补Jul15；exact-v1§3.1–3.3/4.1/Table3/直接judge反侧，2+2+2=6/R78标准必要，具体operation-trace→probe/response-vstore边界差额深入。标题页Aug24与v1Jul14header冲突保Report，不擅判revision/编译日；合成gold非独立真值、配对QA非独立4012、输出leakage非物理删除，保全费/未核实现复现。PRE/SAVE/selfread/实际POST依本日同root真实记录。

- `SF-2026-ARXIV-2607-10608` — Daily2026-07-15补Jul14；2+2+2=6，exact-v1 §3–5/A1/B/D/E1–3/F2/G标准必要，仅固定内容暴露时序与行为恢复-v终局effect差额深入。保selected77/构造231、RCR-vEDR/条件DPC非普遍因果、表/文方向与样本冲突、multiplicative chain未独证、短horizon反侧/两种channel非所有、retry多episode及oraclehelpful/全费；不采普遍scale风险、严格乘法定理或已实现可靠controller，未核代码复现。PRE/SAVE/fullselfread/solePOST只后到本日真实层。

- `SF-2025-ARXIV-2512-06688` — Daily2025-12-10补Dec09；writer§21/R48 exact-v1 §2–4标准必要，2+2+2=6；仅query-blind文字更新/终答共享reward与user-owned归属差额深入。保1000合成persona/32k+噪声、Qwen3-4B2507/8H100/8×5000chunk/M2048、同族judge/分项反退与全费，不采真实用户授权或16×净费用；未核全prompt/代码复现，PRE/实际SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-06869` — Daily2025-12-10补Dec09；R32 exact-v1 §3–4/Eq1–4/T1–4/G必要限制标准，2+1+2=5；仅持久instruction-v-episodic/user原文与8latent分级读出差额深入。保Mistral7B/3090/64k、hybrid-v-ruleonly未闭、IR.62/.89与29.08s>27.29s及全费，不采hardpriority/无冲突授权；未核其余附件/代码复现，PRE/SAVE/fullselfread/solePOST以后到事实。
- `SF-2025-ARXIV-2512-07344` — Daily2025-12-10补Dec09；R27 exact-v1 III-C/IV/V/Eq1–7/TI–II与直接caption标准，2+2+2=6；仅稀疏edge索引-v-rawNVMe-v-query回读消费者差额深入。保BGEVL/EasyOCR/YOLO/LLaVAOV7B/Qwen2VL7B、固定32关AKR-v-curated60子集、βθ不可达界/未披参数与全费，不采无限流/净速；未核全像素/代码复现，PRE/SAVE/fullselfread/solePOST以后到事实。

- `SF-2025-ARXIV-2512-07287` — Daily2025-12-10补Dec09；原2+2+2=6，soleR202 exact-v1 §3.1–2/§4.1–3/式1–2/§5.1–5/T1–4/caption/§6标准充分复用。仅tool-edge statefragment-vtransition/summary触发-vroutine建议consumer gap深入；保τ/τ2/ToolSandbox800–200/ACE在线人口、top2与未闭路由、计数非成功率、GPT模型与预算/局部反退/全费。只v1 SIT-Graph不反投后改名版，不采状态真值/授权/普遍净优，未核全实现/图像素或复现，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-07474` — Daily2025-12-10补Dec09；原2+2+2=6，soleR237 exact-v1 §3.1–3.4.3/式1–3/caption/§4.1–4.5/T1–3/caption/§6–7标准充分复用。仅完整timeline训练/profile-v时间图读口/history可见性gap深入；保DPA/CRE teacher/GRPO边界、TT90.8/RT73.5非硬保证、四角色一本书/15人62turn非62独立/12人自选Diary非随机因果、1–2s口径与全费。未实测slider回拨泄漏，不冒全§5/图像素/代码部署，不采architecturallyincapable/真实用户普遍因果，PRE/SAVE/自读/actualPOST依实际。

- `SF-2025-ARXIV-2512-11303` — Daily2025-12-16补Dec15；sole R27 exact-v1§3–6/Eq1–11/T1–3标准必要实际核复用，2+2+2=6，仅新造程序/调试episode-v-planner意图的角色读写对象gap深入。保代码摘要/成功标签非语义权限、proxy课程非真实依赖、人工工具冷启动/三路径裁判与Level3反侧、自生经验漂移及全费；不采81.8为单模型单次/唯一memory因果/安全sandbox或净速，未核实现复现。PRE/SAVE/actualPOST依本日实际后到记录。

- `SF-2025-ARXIV-2512-11485` — Daily2025-12-16补Dec15；sole R41 exact-v1§3Alg1/式1–5/§4T1–3/消融成本/§5标准必要实际核复用，2+1+2=5，仅subject指导-v-同batch净wins替换/部署检索gap深入。纠事前路由holdout误称，保gold训练/同batch非独立、greedyPass32张力、epoch2/3反退与全费；不采全局单调/无遗忘或通用半成本，未核实现复现。PRE/SAVE/actualPOST依本日。

- `SF-2025-ARXIV-2512-12360` — Daily2025-12-17补Dec16，事前2+1+2=5；soleR114 exact-v1§3.3/4.1–4.5/T2–7/C标准及本人§70§3.2定义复用，仅感知暂存→解释/意图持久→清临时/context接口gap深入。保o3+GPT4o/4.1/whisper1多API/N10、2700/1337/500及200消融人口、short更多N反退、理论-v实测费用和所有解码/调用费；不采事实完备/固定50倍省总费，未核全片像素/prompt或复现，实际PRE/SAVE/POST据后到层。

- `SF-2025-ARXIV-2512-12818` — Daily2025-12-17补Dec16，2+2+2=6；R48/R264必要标准及§161 exact-v1§3.1–3.4/4.1.1–5/E1–6/5.4–6/E24–27/6派生更新实际层复用，仅四type/summary异步-vopinion reflect写入-retain强化与profilemerge双时钟gap深入。保E24未列supportIDs/metadata非强制血缘、重复强置信/版本并发未闭、弱opinionprofile的QA不能证belief稳定、T3/T4/摘要口径/不同judge与多hop退步及全费；不采客观真值/自动traceable/calibratedbelief或全链净省，未核全profile模板/实现复现，PRE/SAVE/fullselfread/solePOST依实际。

- `SF-2025-ARXIV-2512-16532` — Daily2025-12-20补Dec19；2+2+2=6，§26/R49 exact-v1§2–4标准充分，仅历史→profile/query→候选/rerank偏差消费gap深入。保10000岗位/1000模拟recruiter/历史4–10/七配置、GPT4.1与nano/MiniLMtop20身份，非multi-turn反馈，rank非真实录用/相似utility非能力，部分cohort反向与scrub残余；全费/APIprecision/seedND，不采通用公平或所有model bias因果，未复现，PRE/SAVE/selfread/solePOST按实际。
- SF-2025-ARXIV-2512-12967（Experimental）：[exact-v1](https://arxiv.org/html/2512.12967v1) §2.3/E5–6/3必要数据/4.1/5.1–5.2/5.4–5.5/T9–10/7，§246/R389标准层复用，仅qcore-vqinst/memory+plan递推与full-context/memory分stage消费者gap深入。保终奖广播非真credit、memoryexpert全窗71.59→68.53而memory12.66→20.34、merge/再训非全项恢复、4M14.29非可靠与原训练/chunk/merge预算未齐/全费；训练entropy机制归Ch33，不采无限窗/原子撤回/通用无损合并，未核全附件/代码或复现。
- `SF-2026-ARXIV-2611-17806` — Daily2026-11-17窗Nov16，exactv1§3–7/T1–4必要，2+2+2=6；仅历史booking-v当前plan的时间资格/结果unknown consumer差额深入。保syntheticselectedprofile/resolved人口、K词非虚构完成比例/公开reason词非内因、Relationoracle与全费，不授通用时区/真实部署或完成状态；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。

- `SF-2026-ARXIV-2611-21019` — Daily2026-11-18窗Nov17；exact-v1 §3/4/5.1–5.3与limitations必要，2+2+2=6，仅阶段错误源/显现与事实保持 control 差额深入。保一次一错/clean answer≤3turn及guard漏检选择、同family editor/judge、自然QA无feedback3round与注入定位feedback5round分口径、44correct被破和repair不跨题/全费，未核code/复现。主锚 S4.SS1 已实际核；PRE/SAVE/POST依本日实际记录。
- `SF-2025-ARXIV-2512-15940` — Daily2025-12-20补Dec19；2+2+2=6，R82 exact-v1§3–5；只测量配准下对象键、同实体候选校验及空间/时间/语义读回。保 MapAnything/SAM2/Gemma3-4B 条件、ERQA 与 LLM-Match 不同、VLM4D FP 反退、184题加五辅助 agent 不等团队更省、T-only 反侧、配置/时延全费 ND；不采物理状态预测或实时生产。
