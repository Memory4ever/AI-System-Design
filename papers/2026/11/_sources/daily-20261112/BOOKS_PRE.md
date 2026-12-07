# 本日 Books 窄修改提案


## 2611.13017：factorized tree之外的多未来耦合（待PRE）

Owner `INFER-SPECULATIVE-DECODING` Ch48，root实际读328–341及相邻47/49相关交接；放DDTree两个完整段后、随机tree抽样合同段前，保原factorized树适用性，不重source R74域。

当一个block可能沿几条互斥的未来继续时，仅把每个位置的边际概率相乘，还会把不同未来的片段拼成高分却不连贯的路径，消耗有限树预算；无tie等条件下的构造给出这种chimeras开销下界，不说明所有真实续写都服从该例。[一个替代分支](https://arxiv.org/html/2611.13017v1#S3)在同一drafter前向中引入多个mode embedding，各自提出整块候选，以共享latent mode保留跨位置耦合，再让target沿自己的已接受路径选中可覆盖的未来。它不把排序heap的best-mode proxy等同完整mixture概率，也不恢复target联合分布本身；验证仍须守ancestor mask、位置和仅提交已接受路径的状态合同。多mode新增queries、训练与树构造/验证费用，少量新增参数不等恒定计算，较大batch还会输给原树或chain。Hybrid kernel的实数等价亦不保BF16近tie逐token一致；模式、数值或净收益不合时，保单mode、parent-conditioned tree或target-only，不由较长接受路径签分布/质量与SLO全保证。

<!-- source-family:SF-2026-ARXIV-2611-13017 -->

拟末注：`SF-2026-ARXIV-2611-13017`：Daily2026-11-12，2+2+2=6/R74标准，仅factorized tree多未来耦合与mode分支的具体差额深入。保无tie下界条件/heap proxy非mixture概率、target-own-token/ancestor/commit、K×L实际工作、matched compute与bestbudget分开、BF16 near-tie与批量反侧及全费，不授bitexact或生产SLO；未核实现/复现。
root为唯一writer；前四项已实际写入并通过POST，以下后到两项仍是待独核PRE，不预签。依据仅本日原件，保护现有staged内容。

## 2611.14387：跨块启动与正式提交分责

Owner：`MULTIMODAL-GENERATIVE-PARADIGMS` / Ch24。已读当前Ch24:3093–3127、Ch23/25交接及此前相关block-state段。现有论证有块内并行、AR batch摊薄、块后causal重编码及总NFE/完整费用，但此处未解释利用当前块低产出的尾段，提前启动可修订下一块这一替代日程。拟插在现DiffusionGemma官方段后、总K计数段前，不改旧段。

### 拟正文（两段）

跨请求batch之外，还可利用同一请求的块间重叠：严格等当前块全部完成再启动下一块，最容易维护已提交prefix，却会让少数未稳定位置独占后几次求值。若模型允许self-editing，可让下一块先读取仍在变化的当前块，两块共用一次forward，但保持block-causal可见性：当前块不读未来块，各自保存sampler与noise状态，下一块的提前接受仍可修订。当前块完成后才进入正式历史；采用token-causal历史的模型仍须按该接口重编码，不能把带噪的工作块直接晋升为持久KV。这改变了“什么时候开始下一块”，不是撤掉“什么时候提交当前块”的边界。

启动时机要在重叠收益与不稳定前缀之间取舍。[一条受限的在线校准分支](https://arxiv.org/html/2611.14387v1#S3)在frontier前进的步骤，取当前块中本轮推进后frontier左侧各位置在前一轮的最大entropy，形成参考阈值；未来块已活跃时不再把这些样本混入校准，并用当前块最大entropy及EOS条件决定是否启动。它是模型自身接受行为的heuristic，不是内容正确性、单调收敛或原分布保持证书；已接受位置也可能撤销。另一块的活跃计算、工作状态、gate统计与正式历史重编码都有费用，较少forward不等全服务无损加速。三个公开checkpoint的受限对照有平均收益，也有单任务质量退步，LLaDA的比较还共同使用了作者的MoE/KV基础实现修正；不能借此承诺任意模型、batch或SLO。当self-editing不可靠、质量回归或净费用不合时，保留严格逐块推进、较小块与成熟AR路径。

<!-- source-family:SF-2026-ARXIV-2611-14387 -->

### 拟末注

`SF-2026-ARXIV-2611-14387`：Daily2026-11-12，exact-v1 §3–5/A/G；2+2+2=6，标准必要后仅因跨块启动/可修订工作状态与正式commit的具体差额加深该域。仅采用条件机制，不采普遍hyperparameter-free/质量保持或服务speedup；保单任务反退、共同基础实现修正及全费。未核代码或复现。

## Kimi PR4822：提交、保留和投影使用同一tail边界

Owner `AGENT-CONTEXT` / Ch75。root实际读151–187、453–505与Ch74/76交接，已有snapshot watermark / compare-and-commit、处理新tail或拒绝旧proposal，但没有说明“提交允许哪些tail”必须与摘要变换及后续transcript投影共同实现同一边界。拟接在该小节首段后、MiMo前移writer段前；只此段和末注，不改旧段。

### 拟正文

后台压缩的提交条件还必须与实际保留、计费和历史投影一致：若snapshot前缀未变、尾部只追加了协议允许的用户输入或运行时注入，直接取消会浪费已完成的摘要；允许提交却只保用户消息，又会丢掉期间新增的工具状态提醒。应分别保存snapshot截止位置与新tail，先验证旧前缀及追加类型，再将合格的新tail并入变换结果，按实际保留结果更新token估算，并让持久事件和transcript折叠使用同一保留数量。[一个具体修复](https://github.com/MoonshotAI/kimi-code/pull/4822)同时修改了这三条路径，并保留前缀被改写、或出现不合格tail时的取消；它只保snapshot之后的新注入，不承诺永久保存旧提醒。这里保留的是消息身份和消费边界，不让注入内容获得新的事实或执行权限；静态回归测试也不证明摘要语义无损、通用exactly-once或桌面端到端正确。若无法证明新tail能一致并入，取消并保原历史仍比静默丢消息安全，代价是摘要重做及额外上下文。

<!-- source-family:SF-2026-KIMI-COMPACTION-4822 -->

### 拟末注

`SF-2026-KIMI-COMPACTION-4822`：Daily2026-11-12，Nov11 PR4822/merge4ac656c5028a91210d3eff135f0f2063b005332f及当天canary；1+2+2=5，仅具体compaction正确性变化加深八patch及三组相关静态测试。保identity前缀/追加资格、仅snapshot后injection、tokensAfter与event/foldedLength一致、旧字段默认0；未运行作者218tests/typecheck或DesktopE2E，不授通用replay/语义无损。

## 2611.13412：恢复已接纳人口

Owner `INFER-SCHEDULING` Ch56，root已读1660–1675及Ch55/57交接；已有session驻留承诺和cache-miss/departure闭环，不重写它。仅在现02543闭环段后、Agent Serving标题前补以下一段。R11标准必要及R18具体差额已核。

### 拟正文

预防过载与从已退化状态恢复，还需要不同的控制对象。触发burst已经结束，不代表已接纳会话的工作集会自行缩小；只挡住新session，仍可能让原有会话持续互相驱逐prefix并重算。[受限配对恢复实验](https://arxiv.org/html/2611.13412v1#S6)中，按容量暂停部分已接纳会话比只限新到达更可靠；暂停发生在turn边界，不中断正在执行的turn，也不是撤销工具副作用。需求估计可保守双计共享prefix，不能当实际物理页占用或严格稳定性证明；原文也没有逐block eviction测量来独证反馈的每一环。Park后仍有排队、KV保留或重算及恢复公平性费用，不能把较快离开退化区写成所有任务更早完成。新负载或状态估计失配时，保守限流、较低active-session额度、扩容或拒绝仍须保留，不让cache命中率单项认证恢复。

<!-- source-family:SF-2026-ARXIV-2611-13412 -->

### 拟末注

`SF-2026-ARXIV-2611-13412`：Daily2026-11-12，exact-v1 §2–8/T1–3，2+2+2=6/R11标准；仅已接纳人口的turn-boundary park与新admission恢复差额深入。保传统working-set策略非新算法、D非物理页真值、无逐block eviction证据、有限单卡trace-shape及全费，不授生产稳定/SLO；未核代码/复现。

## 2611.14467：固定reference与覆盖不是同一保证

Owner `TRAIN-PPO` Ch32，root实际读430–464与Ch31/33交接；接在pi_old/pi_ref区别段后、sampled KL estimator段前，保原固定reference默认和clip解释。root已重新打开v1 §2/§3.1，reader R9深入；不写成GRPO专属定理或LLM通用配方。

### 拟正文

固定reference限制偏离，不等于保住所有高reward响应的采样机会。以完整response为动作、reward有界的一个tabular-softmax反例中，即使使用精确梯度、base原本容易采到最优响应，期望reward上升仍可伴随最优响应概率指数级下降；对base的固定KL也不能普遍消除这种路径。[这项受限分析](https://arxiv.org/html/2611.14467v1#S2)用各prompt最优响应概率倒数的期望衡量coverage困难度，不能把它换成平均成功率的倒数，更不能从一次reward曲线认定真实LLM发生了同样机制。

一个替代分支是在外层把reference重置为最近policy，再以内层优化逼近该reference经reward指数倾斜的目标。严格解沿mirror-descent路径推进；近似解的覆盖结论则要求每轮内解KL误差随base覆盖困难度和总轮数平方收紧，只在大多数prompt上保住各轮至少base一半的最优响应概率，不保证每题、每步单调改善。端到端多项式采样/更新界还依赖冻结特征的softmax-linear policy、同特征可实现reward及规定内解算法，不直接覆盖全参数PPO/GRPO。重置增加参考版本、内解计算、质量与保留能力回归，且真实任务通常不知道全部最优响应，不能把coverage定理当线上可直接测的安全证书。若只是控制相对原模型的漂移，原固定reference仍有独立用途；条件不合时保它与clip、独立KL/质量监测，不把定期reset自行升级为收敛保证。

<!-- source-family:SF-2026-ARXIV-2611-14467 -->

### 拟末注

`SF-2026-ARXIV-2611-14467`：Daily2026-11-12，3+2+2=7；R9深入，root实际§2/3.1及Ch32首尾衔接。仅coverage-collapse反例与APMD条件边界，保inverse-probability期望、内解误差、most-prompts同步覆盖及frozen-feature/reward realizability，不把reset/clip或固定KL当任意LLM保证；未遍141页证明/源码或复现。


## 2611.14246：固定基之外的在线压缩

Owner `MODEL-LONG-CONTEXT` Ch22。root已读879–895及Ch21/23相关交接（后者本轮只复用未变化层）；放SPARE固定校准段后、扩大特征阶数前。R33标准必要/root §3–4，差额是随序列低秩因子更新和冻结域异步回收的有效期，不把整个CPU运行时放此章。

### 拟正文

固定校准子空间之外，还可随当前序列维护低秩因子，直接从因子与近期更新buffer读出，而不每token重建dense状态。每次只将buffer并入少数active方向，余下方向暂时冻结，再按奇异值阈值截断；这降低更新成本，却会让局部基之间的冗余逐渐积累。[SinkState的受限分支](https://arxiv.org/html/2611.14246v1#S4)将冻结部分交给CPU异步合并，但结果只有在GPU尚未再次改写同一冻结部分时才能换入，迟到就丢弃重排；异步因此依赖一段明确的有效期，而不是可随时提交的旧状态。阈值控制的是因子保留规则，不是未来查询误差或语义无损证书。初始化、局部SVD、buffer、CPU合并与往返搬运均计费，分散各层compaction可降低尖峰却也提高部分中位延迟。受测模型仍有单项质量退步，idle CPU与链路条件也不能移植到所有部署；rank过高不省内存、质量或净费用失配时，保dense状态、较宽rank或已验固定子空间。

<!-- source-family:SF-2026-ARXIV-2611-14246 -->

### 拟末注

`SF-2026-ARXIV-2611-14246`：Daily2026-11-12，2+2+2=6；R33标准及root实际§3–4，仅固定校准与在线局部SVD/冻结域合并的差额深入。保frozen有效期、迟到丢弃、阈值非语义保证、rank/CPU/搬运/尾延迟与quality反侧；不授全state exact SVD、通用零等待或生产SLO，未核实现/复现。

## 2611.13413：层计划还要带读取期限

Owner `INFER-GPU-MEMORY` Ch54。root读388–403当前两侧，LM-CXD已有层计划/ready分责；差额是索引预知的两层deadline如何共同决定tier/cache及sequential stalls，放LM-CXD段后/SAC稀疏选择前。

### 拟正文

层访问计划还要表达“何时必须读到”，而不只表达“读哪些数据”。若lookup索引只依赖输入token，就可在同一个decode step开头提前发起多个层的读取，并让短窗口层先提交；较深层有较长计算窗口，早层却可能只容纳一次很短的往返。即使命中率相近，也应分别选择层的tier与cache预算，并优先服务短窗口读取。[受限lookup-table实验](https://arxiv.org/html/2611.13413v1#S4)还表明，早层stall会给晚层更多完成时间，不能把各层超过窗口的延迟独立相加；共享盘争用也会改写读取时间。窗口应通过目标负载下的延迟注入等方式测量，不能由一个未触及晚层瓶颈的拟合唯一反推所有参数。

这条分支依赖索引预知与稀疏读取，不适用于每步几乎读遍的dense或expert权重。缓存、目录、CPU/I/O线程、graph event、预取和迁移都要计费；取回原行与把未见行置零是exact和lossy两种合同，不能混用后者的速度与前者的质量。作者两模型的单节点端到端结果只支持相应硬件与会话人口，小并发仍暴露往返，释放host内存在KV预算宽裕时也没有额外吞吐收益。窗口、介质或净收益失配时，早层常驻DRAM/HBM、保守按需读取和原加载路径仍合理，不从step-time近似不变承诺生产SLO。

<!-- source-family:SF-2026-ARXIV-2611-13413 -->

### 拟末注

`SF-2026-ARXIV-2611-13413`：Daily2026-11-12，2+2+2=6；R40标准及root实际§4–7，只有per-layer预取deadline/争用差额深入。保先验索引条件、sequential stalls/参数可识别性、same-path与unmodified基线分开、exact/lossy分支与全费、单节点/硬件与会话边界，不采普遍权重offload或SLO；未核代码/复现。


## 后到三项具体长期差额（待PRE）

### 2611.13334

Owner `MODEL-POSITION-ENCODING`，books/part-02-model/13-position-encoding.md；root已读当前插入点完整两侧及相关交接，来源复用本日独核必要域，不把整篇转为深入。插入点：[隔离空间分量的有限对照]之后。

跨模态匹配与视觉内部的相对位置还可能需要不同的旋转合同。在共享坐标RoPE且要求对任意Query/Key都消除视觉空间坐标对文字—视觉打分的影响时，相关rotation operator必须相同；由共享相对旋转恒等式，同一视觉空间轴也就不能再提供非平凡的视觉—视觉位置关系。[这一受限分析](https://arxiv.org/html/2611.13334v1#S3)说明冲突来自两类Attention共用空间映射，不说明所有位置法都应删空间信息，也不把operator neutrality等同几何等距。一个替代分支按Attention配对类型分开视觉坐标，保留视觉内部关系、避免把文字伪装成图像原点；内容匹配和时间位置仍要独立处理。原checkpoint上删旋转与重新训练后的适配是不同实验，局部grounding改善也有OCR等反退。额外位置接口、训练及原任务回归需计费，数据或兼容条件不合时保原多轴RoPE/受验隔离分量，不由条件代数证明签全域质量。

<!-- source-family:SF-2026-ARXIV-2611-13334 -->

拟末注：`SF-2026-ARXIV-2611-13334`：Daily2026-11-12，2+2+2=6；R45标准必要，仅shared-coordinate RoPE的crossmodal operator neutrality与nontrivial intravisual冲突/配对类型分责差额深入；保任意q/k假设、neutrality非几何等距、pretrained干预与clean-start训练分开、有限2/4B/seed及反侧，不授任意位置法/视频结论。未核代码/复现。

### 2611.13393

Owner `TRAIN-DISTRIBUTED-TRAINING`，books/part-04-training-system/36-distributed-training.md；root已读当前插入点完整两侧及相关交接，来源复用本日独核必要域，不把整篇转为深入。插入点：<!-- source-family:SF-2026-ARXIV-2608-30769 -->之后。

同样的分层判断也适用于软件语义错误，而不只硬件bit flip。Loss能够下降，只说明当前实现沿某条可优化路径运行；它不能证明加载的是正确checkpoint、resume保住了状态，或Attention/路由等算子实现了原模型。可分别以官方资产或保存状态核生命周期不变量，以独立数值reference核关键算子，再观察训练recipe的收敛与能力，不能让后一层代签前两层。[一项受限训练栈审计](https://arxiv.org/html/2611.13393v1#S4)确实发现能通过convergence的静默故障，但少数层/一步匹配不证明长期全图正确，共用reference也会共漏。缺可信reference、检查未完成时应记未判，而不是pass；规则与参考实现还须绑定版本。独立重算、噪声阈值校准、故障注入、长程回归和人工诊断都有费用，常规训练仍可保分层抽检与成熟基线，不把有限故障发现率变成检测完备或自动修复保证。

<!-- source-family:SF-2026-ARXIV-2611-13393 -->

拟末注：`SF-2026-ARXIV-2611-13393`：Daily2026-11-12，2+2+2=6；R41标准必要，仅loss/convergence不能代软件生命周期/算子语义与缺reference未判的差额深入；保独立reference共漏、初层一步范围、版本规则/人工与全费，不授全stack验证或自动修复。未核源码/复现。

### 2611.14488

Owner `MULTIMODAL-EMBODIED-VLA`，books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md；root已读当前插入点完整两侧及相关交接，来源复用本日独核必要域，不把整篇转为深入。插入点：debug 和 retry 复杂度；短任务、可完整观察环境或每次 reset 都更换动力学条件时，无状态 policy 仍更可靠。之后。

保住记忆身份后，还要验证策略究竟读了事件，还是把经过时间当作进度。若训练中的物理事件与采样slot/时间戳高度相关，记忆模型可能用后两者推断“已经做了几次”；在不增加真实事件的pause或fidget中，仍可能提前推进。[受限VLA记忆干预](https://arxiv.org/html/2611.14488v1#S4)用frame、stamp及null-slot的分离控制定位这种捷径，不能只由一次同时删帧与删时间戳的对照归因。按事件而非均匀时间写入可作为替代分支，但模拟器特权event detector只是诊断，部署还会漏事件、误合并真实回返，短暂停顿恢复也有限；持续时间本身是任务变量时更不能一律删除clock。Detector、重训、存储和完整任务回归均付费，时间与事件支持不可靠时，保真实新观测、已验短窗/显式计数及独立controller，不把更大memory或一个仿真成功率当作可靠进度。

<!-- source-family:SF-2026-ARXIV-2611-14488 -->

拟末注：`SF-2026-ARXIV-2611-14488`：Daily2026-11-12，2+2+2=6；R47标准必要，仅event与slot/stamp捷径的独立验收差额深入；保visible/hidden同时变两路后再分离、配对episode非多训练seed、sim因果与实机相关、特权detector/真实回返/microstop/duration边界及全费，不授通用去时钟或部署detector。未核视频/代码或复现。
