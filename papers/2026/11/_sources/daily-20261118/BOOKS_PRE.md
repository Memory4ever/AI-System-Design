# First-seven owner comparison and proposed narrow edits

## Final sidebar four — actual owner comparisons, no write yet

19823拟NC，AGENT-TOOL-CALLING Ch78 264–268：接口签名/说明与executor具体实现分开，预验证不免生成、修复、执行及环境回归；Ch80 153保存incumbent不追回已用探索预算。只采可靠候选先建再受质量门约束压缩、外置body不免全部utility/签名/results/优化费；不称书已有EfficientSkill两阶段optimizer或11/12结果。此有限可靠性/复用成本边界已有，不另写泛skill总结。

20655拟NC，AGENT-MCP Ch83 179–185与AGENT-TOOL-CALLING Ch78 102–108/119–128：行为反馈只提出以后门控，具体policy/authorizer在不可逆effect前验权限；deterministic可执行形式仍不补完整状态/规则覆盖。只消费root R137固定相同failure证据的protective guard与advisory对照，不采用ScienceWorld领域结果、操作复现。原书不是本文compiler/replay实现；本文在小环境对这些既有执行时点/权限义务提供有限验证，不增一般生产安全保证。

20144拟NC，AGENT-MEMORY Ch77 209–215/279/589/593–597/717：持久commit须policy owner按风险、保留期和权限，读取不自动获主动披露许可，输入/写入最小化与response检查分开；后端stable id/空policy及实际删除能力不能由统一API授予，事实仍由ACL/consent/retention/deletion政策管。HEAMS的retain/recall分责、拒绝披露不等删除与用户纠正权由此承载，不称章节已有HEAMS套件/全adapter删除；wrapper只MilaMem的对照保报告，不推广任意memory。

19123拟窄I，AGENT-TOOL-CALLING Ch78：实际350“大目录还可延迟展开schema”完整段后、352 routing loss binding之前。原350分发现/展开/调用与样例/类型，266–268分signature/body，但尚未说明：同一code工具与同一测试人口，给/不给返回形状可独立影响调用成功，不能把差额归router或code能力。R137实际同119题/21family Ext1和强弱模型反侧已核，不能把人工stub hints改称runtime outputSchema。

拟正文一短段：

把工具交给代码消费者时，还要把“选中了哪个工具”与“知道怎样读取返回值”分开。即使候选和实现不变，stub中是否声明返回形状，也可能改变字段访问与后续组合；应在同一组任务上固定目录、模型与执行器，分别比较有无该提示，再判断附加router的增量。[受限code-mode对照](https://arxiv.org/html/2611.19123v1)中的人工返回提示对弱模型影响较大，强模型差额并未显著；这不是runtime已提供标准outputSchema，也不证明加router必有收益。目录选择、stub/实现版本、提示制备、代码执行与失败重试均计费；返回合同不明时保留完整定义、类型检查与可信结果验证，不由更短prompt批准字段正确或实际effect。

拟本人note：`SF-2026-ARXIV-2611-19123` — Daily `2026-11-18`；exact-v1 Ext1与接口定义，R137同119题/21-family配对；只采人工stub返回提示与router附加的分离对照。弱模型差额与强模型CI跨零、router+code未确认保留；人工hint非runtime outputSchema，全部提示/执行/retry费用不免。作者未运行代码、不授部署SLO。待唯一root PRE/实际SAVE/POST；无当前锁。

## Final seven concrete dispositions — R135 necessary consumed, no write requested

19859拟已有覆盖，AGENT-MEMORY Ch77 574–578：Tether明确exact-version依赖、全store祖先失效检查、passing只能降Unknown、更高版本只是保守trigger、漏边与假边及重验预算；TRACE另核整组obligations而非单项通过。本文实际读取/字段依赖只缩窄潜在影响，不能认证未来替代路径或当前结论真失效；这些采用边界已有承载。不称书已含本文graph提取器/60 fresh例或成本数字，保Luna质量反退及同生成器诊断于报告，无新实现保证。

19752拟已有覆盖，AGENT-MEMORY Ch77 368、199及631：WorldDB分别保存valid/ingest time、冲突保留/关闭旧区间与原记录回退，Hindsight写出异步重算可能读旧summary且confidence不裁冲突，bank独立拥有supersession而非提醒controller。StaleBench支持“检索到当前答案仍可能被同context旧值干扰、写键与读时解析须分测”，报告保exact rank1、位置/年份提示和reader条件，不称上述章节已有其29.5/65.6或position-ablation。已有生命周期/消费分责无需再重复一条泛最新优先规则。

19663拟仅报告：条件化repair/replan/abandon与外生稳定价格有理论价值，但本窗采用的是假设/适用域与数值model-check边界，不采用尚未经真实任务校准的阈值作执行policy。Ch81 307–309已有以新证据决定resume/replan/abort并绑定真实effect的系统接口，Ch80 153另将incumbent保护与已消耗探索预算分开；两处不是本文阈值定理，故不冒已有完整覆盖。将完整推导插入执行章会把约化经济模型误作通用runtime准则，当前无书稿修正。

19549拟已有覆盖，AGENT-MCP Ch83 179–185（与AGENT-TOOL-CALLING Ch78 119–128交接）：Host principal/policy、app/runtime blocking approval与不可逆effect commit分责；审批应在effect之前，缺审批fail closed；行为反馈仅改未来selector、不追溯授权。R135限定证据只支持运行中合同相对prompt/检索/posthoc的预防时点，不采有害操作或复现。小fixture、共同oracle盲点、false blocking和prompt对照不显著保报告，不声称书已实现该合同guard或论文证明生产安全。

19237拟已有覆盖，AGENT-WORKFLOW Ch81 41、179–185、307–309、334–344：planned/approval/verifying/终态证据分开，缺UI不成功退出，旧approval不能授权变化action；cancel后仍查effect ledger，恢复时intent/调用/已生效结果分责，at-least-once须postcondition。R135授权审计仅采拒绝安全≠仍合资格动作的有界完成、模型call/harness dispatch/native effect首个可观测分歧；上述具体状态/effect事实已承载采用边界，不把章节宣称为论文的bounded-completeness定理，也不从100工作流把59可比实验推全生态。

19199拟已有覆盖，PLATFORM-EVALUATION-SYSTEM Ch66 187–193、741–745：固定实际返回后分测不同consumer，重放不等原loop；格式/可见信息/judge与原始读数分别保存，独立标签及全部阶段计费。本文同LoCoMo池换prompt与评判器可变榜分，但6dev+4已看结果不是独立heldout，bundle不独立归因reasoning，字符/context下降不含ingest/search；这些实际评价对象与费用边界已有覆盖，不把书称作已含Becos审计或82.2分新保证。

18887拟已有覆盖，AGENT-MCP Ch83 379–385及179–185：card能力文字/实际执行标签/发布者签名、检索排名与effect-time授权各自独立；签名只认证批准文本者，publisher hint/description/index共同回归，heuristic风险标签不作安全准入。R135只采防御评价：protocol合规不证语义可信；97%/1.7%来自真实seed的受控扰动而非in-the-wild，更换judge改变FPR，synthetic-only没有FPR。报告保不同人口与judge分母，不重现操纵内容/程序，不把既有书说成已实现该检测器或具生产漏报保证。

## 20631 concrete NC proposed — MULTIMODAL-EMBODIED-VLA

只消费R127 v1已运行前置语言/真实counterfactual响应，不采用retrospective pending分析。实际Ch26 20–31动作合同要求最新观测/时限/真实控制，86和104明确由未来视图/全episode造出的intent或milestone为hindsight而非部署可见；1681–1685把历史/intent、候选、真实input干预与top1/事后oracle分开。本文行动前语言是否真可见、轨迹fit不等服从、同场景换指令查consumer的有限验证，已有上述时点权限/输入消费/真实轨迹分责承载，不冒书已有其导航app/乘客语料或完整prospective-vretrospective结果。小交叉口/语言形式与评估费用保报告，不签驾驶安全，拟已有覆盖，无锁。

## 21033 proposed narrow PRE — MULTIMODAL-REPRESENTATION Ch23

实际Ch23 877的historyselector/teacher和883的可重选实际pool已保历史/支持，却未讲**在被自己剪过的graph上评分会让先前被删者失去直接路径而自我强化**。拟只在完整`SF-2025-ARXIV-2511-10488` marker后、下一PCA残差剪选段前一短段：

> 选择器的评分图也须与保留结果分开。若用已经剪过的前向图估计 token 对动作的作用，先前删除的位置可能因为失去直接传播路径而持续得到低分，重选便复制旧 mask，而不是独立确认这些位置无用。[POKE 的受限 VLA 对照](https://arxiv.org/html/2611.21033v1#S3)改在离线完整图估计动作敏感度，再训练只读当前观察的轻量选择器，以免线上评分直接继承上一轮遮盖；一阶敏感度仍不是每位置真实动作因果。完整图teacher、替换基线、标注/蒸馏和新选择器前向均要计费，保留原位置/实际池与mask历史作控制；离线代理、当前观测或质量不合时，提高保留量或回原dense/已验静态选择，不由mask稳定、低参数量或低局部importance批准无损动作与闭环净速。

本人note拟：`SF-2026-ARXIV-2611-21033`；Daily2026-11-18窗Nov17，R127 exact-v1有限必要2+2+2=6，仅prunedgraph评分路径/旧mask锁入与fullgraphteacher分离差额深入。保一阶/均值替换proxy、当前观察student、固定比较/完整训练费用，不授每位置因果/物理安全或所有模型净速；未核代码/复现。只本段+本人note，无锁/未写，主S3待SAVE前核ID。

## 21517 proposed narrow PRE — AGENT-PLANNING Ch79

实际Ch79 370 PDDL domain/problem完整段让模型内部一致性不代现实真值；372–380分计划不可行-v执行偏离，尚无廉价learnedeffect先当可撤假设、按依赖延后昂贵仿真与只修受影响子图的搜索路径。拟370完整PDDL段后、Replanning两failure段前一短段：

> 高保真后果检查昂贵时，搜索也可先沿廉价预测展开，但这些后果只能是可撤回假设，不能直接取得有效计划资格。每个后继候选记录依赖的预测；昂贵检查否定一项时，先撤销或重修真正依赖它的部分，保留不受影响的搜索结果，才可能避免每次整树重跑。[Lazy-MOSAIC 的受限 skill-effect 分支](https://arxiv.org/html/2611.21517v1#S3)还要求返回计划中的每个 skill 都经过仿真验证；减少查询量不取消这些验证与失效修复费用。依赖记录、learned model和仿真本身都可能漏条件，仿真通过也不授真实环境安全。模型训练/推理、全部假设与失败检查、局部修复和最终完整验证均计费；支持或依赖不可核、预测偏差过大或净预算不利时，保原逐候选仿真、较短计划与可信planner，不由更多预测节点或有限物理演示批准完备、最优和任意动作许可。

本人note拟：`SF-2026-ARXIV-2611-21517`；Daily2026-11-18窗Nov17，R127 exact-v1有限必要2+2+2=6，仅surrogateeefect假设/依赖失效范围/返回全仿真验证差额深入。保单排序-v延迟验证、查询量与每次成本分开、有限skill/任务及现实sim支持，不授通用物理安全；全部训练/候选/失败/repair/末验费，未核代码或复现。只本段+本人注，无锁/未写，S3待SAVE前核ID。

## R127 three concrete NC proposals — no lock

- **20676 / MULTIMODAL-EMBODIED-VLA，拟NC。** 实际Ch26 104–108先把history里的subgoal/dream/action/stop及真实receipt分开，再讲执行模型预测继续/完成/偏离后分别调用高层的事件触发，明确漏触发、误触发、privilegedexpert/checker训练与部署观察权限及独立controller；Ch29 936–943又保只专家轨迹与studentvisitedstate的分布差。本文独立progress/routecheck才可晋级、训练见到intra/inter偏移，是这些已有可读subgoal≠真实到达/事件触发与匹配失败监督条件的有限实现，不冒已写LeaP-VLN的双phase恢复或某模块因果最优。联合变化/有限verifier、纠偏与失败全费用留报告，拟NC。
- **20971 / MULTIMODAL-EMBODIED-VLA，拟NC。** 只v1 R127。实际Ch26 727–730完整video prior按当前噪声状态供actiondecoder消费、冻结producer不省各step前向/适配/采样，条件质量与闭环动作另验；Ch23 108–110明确固定encoder后用特征shift/scale调原head，初始化等价非适配后保真。本文TTT时序state与flowstep的gate在已冻结actionhead上改变读取，属于该已承载的状态/条件时钟/原消费者分责的具体受限实现，不冒书有FISTA/diagonal闭式或本篇affine后验最优。局部近似/固定gate对照、仿真任务与全部适配/控制费留报告，不引用v2或真实安全。拟NC。
- **20464 / MULTIMODAL-REPRESENTATION（INFER-SCHEDULING支持），拟NC。** 实际Ch23 106–110保存原mask/采集日期、合成观察不恢复真实未见内容，条件选择与原head消费者身份分开；Ch56 312–320先取得依赖可用的readywork再按slack调度，Ch66 5216–5222实际profile绑定model/device/backend/precision/phase再比较可行与费用。本文实收/partialimputation候选utility触发改变的是该模型允许消费哪份输入而不是数据已齐，早退也须同arrival/通信/追加推理及实际质量验收；上述已有观察身份、消费资格与运行调度分责已承载。原书不声称已有AdaModalX异步orchestrator/轻probe，四域/阈值与完整费用留报告，不签任意deadline或估计feature真实，拟NC。

## R118 final two Agent original-set NC proposals — no lock

- **21152 / TRAIN-DATA，拟已有覆盖。** 仅v1 R118。实际Ch27 334–340 data-recipe原池/算子/顺序/realizedsubset与廉价probe→完整SFT验收，进一步把generator/code/fitness视作数据producer、短训效用不代真实分布和独立训练回归，搜索前失败/所有候选也付费；Ch29 593附近LLM4Cov再把有限可观察progress与任务完整正确分开。本文environment合法是最低门、dependencycoupling/coverage只是候选效用proxy、之后仍须实际训练/独立结果，是现有producer搜索—代理—真实下游消费的具体展开，不冒已有RepoFactory环境进化或真实仓库生态。制库、执行合法性、代理搜索、完整训练与末测费用保报告，拟NC，不从省candidate rollout签省全训练。
- **21056 / AGENT-WORKFLOW，拟已有覆盖。** v1 R118。实际Ch81 461–471先冻结roundstart snapshot、各角色对同版提patch，validator检查schema/target/conflict再materialize，全局owner另验realizedstate；固定顺序/可运行不解决语义冲突。473–477又将versioned artifact合并与不可审latent proposal分开。ELITE同parent备选、只在内部核结构运行兼容后重写机制，不能由无任务fitness消费批准组合全部行为正确/零回归；它没有推翻这份proposal/合并与终评分责。原书不声称已有evaluation-free候选选择或ELITE模型实现，benchmark终评、所有分支/改写和独立全任务回归费留报告；拟NC，不引入科学应用或把未看任务分写为无需验收。

## 21372 proposed narrow PRE — MULTIMODAL-REPRESENTATION Ch23

实际1302–1306高阶关系小节先说明三角pair图丢共同事件、保hyperedge/incidence后交consumer，下一1308转图encoder到query桥。现段拥有联合身份，但未讲**有联合critic并不表示训练信号迫使其用超越两两的信息**。拟在完整`SF-2026-ARXIV-2605-21858`段/marker后、CGBridge前一短段：

> 保住联合关系的输入身份，还不等于训练会使用它。若一个负例同时破坏几条两两关系，模型只检查任意一对便可排除；即使评分器能表达三方作用，也未必收到学习剩余信息的有效信号。可先建立受校准的两两参照，再抽取对该参照仍合理的候选，让残差目标只承担联合数据中尚未被它解释的部分。[CHORD 的受限对照](https://arxiv.org/html/2611.21372v1#S3)探索这条负例与目标的分工，不让高阶critic的名称自动认证三路信息都被消费。两两模型、有限bank抽样与实际负例分布必须共同保存；密度比解释有其参考分布条件，内积查询、bank驻留/刷新、训练与独立联合任务回归都付费。参照偏差、负例支持或净质量不合时，保原两两训练、显式联合监督与较保守采样，不由更难负例或更高平均分批准真实模态互补、全局最优和免费高阶学习。

本人note拟：`SF-2026-ARXIV-2611-21372`，Daily2026-11-18窗Nov17；root R122 exact-v1限定必要，2+2+2=6，仅联合critic-v可区分负例/两两参照残差信号差额深入。保有限bank/reference偏离、固定bridge/三通道、密度比目标的条件与全部检索训练费，不证明自然学到高阶/所有模态因果作用，未核代码/复现。S3 HTML实际存在；只该段+本人note，无held/未写。

## R122 two more concrete NC proposals — no write

- **21559 / MULTIMODAL-GENERATIVE-PARADIGMS，拟NC。** 实际Ch24 479完整Soul段将固定首图reference、段间自产history与对偏离支持的修整分开，明确修整不认证正确身份/动作且可能抹稀有细节；481–482双querymemory又保自产错shot回写累积漂移、匹配失效回已核reference；331–335的EMA-sink明确历史可读/驻留不等永久首帧、外观/运动/新条件须分验。本文初帧regionreference、student独立读口及cachevalue回正，是这份已实际承载的锚与自产历史/修整分工的有限实现，不冒书有ReferenceForcing的segmentationteacher、独立attentionpath或valuecorrect算法。初帧是否仍合理/区域匹配、外观-vmotion、完整蒸馏/分割制备/双path与回归费用留报告，不因低drift签任意变景或无限稳定。拟NC，不重复一个回reference修历史段。
- **20505 / MULTIMODAL-REPRESENTATION，拟NC。** 实际Ch23 875完整AnchorPrune把queryanchors与novelty剩余预算分开，明确两种priority代理不认证全部不可缺证据；877–881的跨层historyselector与PCA残差分别保attention统计非未来oracle、稳定子空间不证明每条细节、真实pool/位置与teacher/consumer预算；883又规定重选只能消费真保存的原池。本文局部扰动saliency不稳、不同好用subset非唯一、reliability+diversity需要真实任务验证，是这些已承载priority/稳定proxy/实际保留证据的有限诊断，不冒原书有CoRePruner或其具体扰动结果。不能要求所有变换同subset、不能把另一个近分数集合当等义真值；score/锚点/完整编码费与原任务反侧保报告，拟NC。

## R122 four concrete existing-coverage proposals — no write

- **20653 / PLATFORM-EVALUATION-SYSTEM，拟NC。** 实际Ch66 219–222模型比较须同题看对错翻转而非只看总增益；187–193把选项重排/自由回答映射consumer和原协议分开；741–745格式词表、源题、真实读出与any/all-format不同。RAMP的实际yes/no/typedAB/反向label及rawscore重放是这些已承载输入—读出—最终标签分责的有限测量，不冒书已有全部first-token parser实现。重放只复算规则非重跑模型/真实语义，图像簇、候选词/提示和calibration全费留报告，不新加同义格式敏感段。
- **20006 / MULTIMODAL-REPRESENTATION，拟NC。** 实际Ch23 423–425先区分完整encoder已付与后续delta，再讲初始低分辨率/重新取得高分辨RoI及双编码/往返费；1118密派生网格不制造原始观察。本文glance先挑实际高分辨编码区域、ETD再选decodertokens，实际需要分别结算的两阶段消费者已由上述论点承载，而不是普通decoder剪后自动省encoder。不称原书已有Glance-ETD/scorer/自蒸馏；有限任务/小证据反侧、训练与新增scorer/回读完整费保报告，不将token比例当视觉端全部净速。
- **20478 / PLATFORM-EVALUATION-SYSTEM（归因对照 AGENT-REFLECTION），拟NC。** 实际Ch80 50–54逐treatment/额外采样及内容scaffold的对照要求，及Ch66 634正常/缺陷配对和拒答/识别/生成/效用不同人口，已承载本篇采用的真实执行路径归因、幻觉分降低但覆盖/另一benchmark可退。Pipeline实现过judge/repair不证明它们进入实测或各自有效；只保实际preference与训练路径，原书不声称有severity-DPO配方。该例没有改变分项质量与实际对照的通用条件，数据/judge/adapter/完整回归费保报告，拟已有覆盖。
- **19827 / MULTIMODAL-REPRESENTATION（因果接口 MODEL-KV-CACHE，评价 PLATFORM-EVALUATION-SYSTEM），拟NC。** 实际Ch19 25–34的因果前缀逐层递推说明未来后缀不改较早token，重复同一past-only算子也不能凭空开放反向信息；Ch66 679 Act2Answer把可读出与真实consumer使用分开，741–745的原行为/干预和formatconsumer不能互授。本文开启query-to-image后，query敏感、freeze干预效果、实际检索及预训循环-v后装循环需分开，是这些实际因果可见性/读出/消费论点的有限验证，不冒书已包含11loop设计或78datasets结果。所有训练/额外pass、视觉冻结/换query与真实retrieval成本留报告，不由循环数或状态动了推新能力；拟NC，不为同一因果链再加一段重复层定律。

## R118 three bounded disposition proposals — no lock

- **21488 / PLATFORM-SECURITY + PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 实际Ch72 813–819完整水印接口/探针、标记强度、原生null、几何变化-v下游utility、部分后处理反侧和独立阈值；Ch66 426的真实固定threshold计数及1559的key关联不是内容真伪/lineage，已承载采用资格。本文按同平均干预强度比allocation，再分别检风险/检测门及阈值迁移，是这些已有接口、utility和检测误报分责的有限细化，不冒书有其风险allocator或所有视觉Agent水印。有限calibration/FPR波动、标记改变输出的代价与全部编码/检测/独立变体回归留报告，拟NC，不再加同义“检测不是内容真值”段。
- **20528 / PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 仅消费R118防御域，不读/采命令、侦察或攻击复现。实际Ch66 2098–2104完整多轮历史/动态用户/轨迹人口与单响应合规不能代过程，2575–2577要求相同工具返回/环境状态才有同seed重放资格；SimulatorArena 606附近把消息像真人与实际产生相符结果分开。本文对同一观测在依赖链上的前后状态一致性、真实参照/模板/模型以及单条逼真输出≠真实环境，是这些已承载模拟输入身份、连续状态和过程验收的有限防御benchmark，不冒书已有Linux honeypot/ReconPotBench或实际部署证明。有限模拟/真实参照、judge与全部多轮调用费留报告，不扩大到危险物理/网络操作。
- **20150 / MODEL-SELF-ATTENTION比较，拟仅报告。** 实际Ch14 639–647已将固定Gaussian核的结构先验与自由learned匹配分开，并明确置换不变、affine等变/真实估计不互授；Ch17 338–340另保稳定传播与打破所需对称性的表达性代价。本文预先给群集合后学习强度/时机，是具体可选先验分支，但当前证明/实验只有限二维affine与图像proof of concept，fingerprint也是所选群/坐标结构的产物；不足以更新本项目通用Transformer应采用何种未知数据对称性或把可训强度作真实symmetry识别。不是断言原书已包含其learnablegroup机制，故不冒NC。保有限替代方案和群/坐标/训练/下游效用全部条件与费用，仅报告而不复制缺少更广consumer验证的完整新设计；标准5不改分，未来若有当前模型族的明确结构/质量取舍再定点比较。

## R113/R118 three concrete NC proposals — no lock

- **19439 / AGENT-TOOL-CALLING，拟已有覆盖。** 消费R113，不读翻译Methods。实际Ch78 66–76区分工具可用、直问能答、是否本次主动核验与necessity sensor；244–250只读接口语义布局与执行成功不是问题语义。故资源本身是否含所需信息、工具是否发出、参数支持和发后任务结果不能归成统一MCP使用率，已有具体承载。预计算信息-v模型自调用改变可达性、最强模型同题人工结果/单专家/文学小集和语言支持只留报告；不说通用MCP优于上下文或词典完整。拟NC，不复制领域例子。
- **21478 / AGENT-MEMORY（PLATFORM-EVALUATION-SYSTEM支持），拟已有覆盖。** 只消费R118的v1，不借v2Application成绩。实际Ch77 238–240语义相似只召回经验候选、条件效用由真实测量节点核验；Ch66 1730完整固定候选池上分别比较selector/vote与同selector不见候选独立解题，池内可找/可选与生成收益不能互授，有限poolheadroom不等任意搜索上限。本文直接估utility、top50recognition-vtop1排序及fullpool有gold支持是这份已承载的候选、排序、最终consumer分责的有限审计，不冒原书有Jetriever流程。逐候选独立评分/后续生成与全部pool制备费、词面问题与有限池规模留报告，最终采用域SystemReach1，2+1+2=5按R118，不因NC降分。
- **20430 / AGENT-REFLECTION，拟已有覆盖。** 消费R113。实际Ch80 50–54的pairedtreatment要求把额外采样、critique与重试拆开，259–267完整修复成功不证明原诊断、单项与联合干预可能相反且实际遵循须另验。本文将候选设计/单训练因素执行/新信号反馈分开，是此已承载的proposal、受控改变与结果归因分责在SFT搜索的有限展开；不声称书已有TrainExplorer/优化搜索策略。整系统多因素榜分不独签planning或局部归因、固定框架/model/budget与失败试验/候选总工时/独立验证均留报告，拟NC，不把“自主”再写成通用最优原则。

## 19518 concrete NC proposed — MODEL-SELF-ATTENTION Ch14

消费R115 exact-v1 PDF pp1–6/11–12的有限定理资格，不重Methods/全proof。实际Ch14 329完整受限球面均场构造明确条件/边际、核、auxiliary与真实checkpoint任务不可互授，331起固定单头球面ODE进一步保初态、多稳定状态及层深时间不是训练/生成时间。故本日采用的各向异性对称正定核之唯一能量极小/光滑正密度不代表任意奇异定态不存在、也不代表所有初值趋它或真实Transformer收敛，是既有理论模型—动态收敛—真实任务三份资格的具体支持，不声称原书已有Brownian exit/椭圆正则构造、该SPD定理或精确平衡分布。新理论条件和非Dirac平衡留报告，不在基础Attention章节堆一个未影响实际架构选择的完整新证明；理论模拟/求解与真实模型回归不可省，无实测质量/服务收益。拟已有覆盖，无锁/写，不因纯理论或小分而排除其报告贡献。

## 20936 concrete NC proposed — MULTIMODAL-REPRESENTATION Ch23

消费R107 exact-v1有限标准，不将模型forward内neural memory路由成Agent事实账本；Ch77 277附近也明确此owner界。实际Ch23 301–305把连续表示分别交重建decoder与任务consumer，能保存/重建不代表任务可读或有限consumer同样可用，下面分支改变容量与读取而非统一替代；313–315交错序列检索实际要求问题/区域字段被编码consumer消费，并分别验区域、开放任务和新增训练/编码费用。故本文只采单visualprefill外另制备问题条件记忆、attentionquery与hidden两出口必须靠实际任务/去模块检查，保存/找到不等真实消费；这种已有表示—读取—任务分责不需再造同义记忆原则。原书不声称已包含ReAccess双模块、辅助grounding或其消融配方。冻结基座但新适配、训练/制备/驻留/检索/完整forward仍费，相对无记忆底座更慢不可用更慢重复视觉基线称零成本；模型与benchmark受限及真实视觉证据保报告。拟已有覆盖，不从新增模块本身造Books缺口，无锁。

## R107 two concrete NC proposals — no lock / reviewer-first necessary

- **21020 / TRAIN-SFT，拟已有覆盖。** 消费R107 exact-v1标准。实际Ch29 615–625完整KL方向、prefix人口mu、target与support/weight分账，明确TopK不等同精确KL；936–943完整offline教师轨迹、学生实际visited prefix、冷启动失败/不可恢复与DAgger对照。故本文访问学生历史/失败截断仍留人口、异tokenizer与TopK目标、loss下降不签真实任务收益已有具体承载。其重复行为反退是这份资格的新验证，不冒书已有SWE-OPD实现；教师GPU/缓存/仓库rollout与独立agent任务回归留报告，不给有限失败加新蒸馏配方。
- **20891 / AGENT-MULTI-AGENT，拟已有覆盖。** 消费R107 exact-v1§§4–5标准。实际Ch82 689–710完整latent contract、adapter/runtime费用、不可读embedding不替权威状态，query条件视觉codec仍须多阶段训练与实际consumer，LatentMAS段进一步区分同checkpoint/KV语义与连续消息、最终输出及独立答案验收；710–724异构映射又明示同维并非兼容。本文同步卷积/graph聚合在受训hidden坐标里替一部分显式交换，是这些既有连续消息消费者条件的有限实现，不冒原书已有ConvRSI卷积架构或训练scheme。同步深度/全latent前向/布局/多阶段训练与最终任务费留报告，少token不授原文本语义、开放系统或E2E净速；无新的通用通信权限缺口，拟NC。

## 19588 concrete NC proposed — INFER-TENSORRT-LLM Ch49

实际Ch49 1961–1965区分低位codes与完整部署artifact，metadata、额外bias/lookup及消费者不能从信息位数消失；2094–2104的时间编码完整论证把binary事件、多个累加时步、持久状态和真实执行格式分开，不由模拟MAC/AC数认证实板净速；266–269概率计算段又区分可观测随机原语、读写/settling/相关与完整系统采样资格。PBit1本次采用域是“一元素”不等1bit保存或原生低位运行、重建预算与BF16消费者另计，这些不是书中未有的通用格式/执行身份原则。本文新增的有限命令概率和范围/方差构造只作为该边界的具体可行实例，不称原书已包含PBit1、Bernoulli权重重建或sqrt预算公式；R1全模型与THRML小算子、nominal观察和12bitcontrol/范围/BF16副本、无真实物理收益都留报告。不复制新格式名和一种未测fullnative运行方案，拟已有覆盖；如未来出现实体随机权重消费者与实测新取舍，仅定点恢复该机制。无锁/写。

## 19279 proposed narrow PRE — MODEL-KV-CACHE Ch19

实际Ch19 25–34说明保存每层不变KV避免重跑prefix，219–229说明未消历史读取，283后是重训/低秩结构重定义state；Ch49 3658另有光电配置/完整score非线性边界。尚缺**保存每层历史输入activation而不是已投影KV，以专门计算换cache流量**的不同分支，不应冒为已有低秩重训。拟在Ch19 229完整“KV Cache把重复计算问题转化为显存与状态问题…”后、Runtime标题前一段：

> 缓存对象也可在同一层的投影前选择：对标准 dense MHA，每个历史输入向量可以在读取后重新产生 K 与 V，省去分别读取两份投影结果，却要重复投影并保存原层输入。[OptiDecode 的受限光电设计](https://arxiv.org/html/2611.19279v1#S4)探索用常驻权重的专门矩阵阵列承担这份再生，不是把普通 GPU 重算自动变快。按输入维分片时，必须先合成完整 QK score 再 softmax，不能各片独自归一；概率再交给各 V 分片并合并输出。只有各转换、重放和归约阶段都跟得上 activation 读取，流水才可能受该读取主导，首尾填充、片上保留和权重配置仍要付费。该容量动机依赖 MHA 形状，GQA/latent 已缩小 KV 后不能照搬；数字部分代数相容也不认证光学噪声下原模型质量。全部再投影、转换/驻留、buffer、校准和完整数值/任务回归须计入实际费用；原研究中的光学模型及roofline估计不是已造设备或完整服务加速，条件不合时保各层显式 KV 与已验数字路径。

本人note拟：`SF-2026-ARXIV-2611-19279`；Daily2026-11-18窗Nov17；exact-v1§2/4/5/6.1/6.2/6.4/6.6/8有限必要2+2+2=6，仅activation-state再生与完整score/流水资格差额深入。保denseMHA/B1、group replay/fill/residency、GPU实测组件vsoptical模型/full-layer roofline、转换器能耗/质量噪声和GQA未证；无实芯/源码复现，不将局部约2×写成E2E。只该短段+本人注申请，无锁/写。主S4原件已随本日必要读取，保存前核ID。

## 21408 proposed narrow PRE — MODEL-EMBEDDING Ch12

实际 Ch12 110 明示距离不是语义完整定义；385与391分别把latent间隙/结构proxy、解码和下游支持分开，但尚未讲**连续目标远离旧点，可能根本没有被固定文本decoder实际抵达**。消费R105的有限反证，不采AI科学创意应用或虚构一般优化结论。拟在110完整“但不能把距离近…”段后、112“更重要的是…”前：

> 将距离当作生成控制目标时，还要检查目标是否能被实际解码器抵达：在连续坐标里找到远点或内部空隙，不等于存在一段文本会被编码到那里。可把解码后的文本重新编码，分别核目标偏差、输出重复和任务语义，而不只报告目标点间距。[一项受限距离控制审计](https://arxiv.org/html/2611.21408v1#S3)中，反馈可拉大表示步幅，空内容反馈也可能产生这类变化，因此步幅本身不能认证反馈带来了新内容。编码器、目标构造、decoder与反馈预算须共同固定，解码/重编码、重复调用和独立语义检查均计费；可达性或语义支持不足时，保真实离散候选、任务约束与原生成基线，不由距离变远批准新颖性、有效性或一般搜索收益。

本人note拟：`SF-2026-ARXIV-2611-21408`，Daily2026-11-18窗Nov17；R105 exact-v1§3/反馈空侧/limits有限必要2+1+2=5，仅连续proxy到实际离散decoder可达差额深入，不采领域创意评价；远方向/内部间隙、重复输出/邻居提示与反馈空侧分账，未核代码或复现、不授通用优化。主S3原件ID实际存在。只本段+本人note，未held/未写。

## 19722 proposed narrow PRE — INFER-TENSORRT-LLM Ch49

实际Ch49 2718–2724“Microscaling Format也有阶段身份”绑定shared scale/mode与转换阶段，2726起是scale候选；2280–2286已有层间误差与固定累加精度成本，但没有把同一阵列内部**乘积格式、各行partial-sum阶段精度与operand scale共同选择**。拟在完整`SF-2026-ARXIV-2605-24391` marker后、下一`### Block Scale 也是可搜索的执行状态`前插一短段，不碰他日TEMP/WaferTetris、其他量化原段：

> 固定输入格式也不等乘积和累加格式已经固定。在 weight-stationary 阵列中，一行接收前级 partial sum、加入本行乘积，再把结果送给下一行；可保持共同乘积格式，却沿这条有序路径逐步增加累加尾数。shared operand scale 又会同时改变乘积幅度与输入量化误差，不能只按低位 operand 的名称推导内部字长。[MIAO 的受限设计](https://arxiv.org/html/2611.19722v1#S3)把这些选择联合交给候选数值评价与硬件成本估计，tile 间仍保 BF16，并非整网都以同一低精度累加。较宽阶段增加面积与供数费用，较低 scale 又可能增加下溢；在单调精度序及有限分组中排除更便宜候选的证书，只对该搜索空间与实际质量门槛成立，不是所有数值组合的全局最优。搜索、校准、格式转换和完整模型回归均须计费；原工作中的综合/成本模型不作实芯净速，质量、数值或总预算不合时保原累加格式、较高精度和已验 kernel。

本人note拟：`SF-2026-ARXIV-2611-19722`；Daily2026-11-18窗Nov17，exact-v1§2.1/2.2/3/4/5有限必要2+2+2=6，仅scale/product/有序row accum共同配置差额深入。保tile间BF16、hardware arithmetic有限bitexact≠原模型等价、Triton候选评估非服务、PE面积/估计energy分母、restrictedcertificate假设/校准和FP4及迁移任务退化；无实芯/代码复现。精确S3原件ID实际核在；仅本段与本人注申请，无锁/写，不改既有scale搜索。

## R105 two concrete NC proposals — reviewer-first necessary, no repeated Methods

- **21310 / MODEL-FFN，拟已有覆盖。** 消费 R105 已独核的 exact-v1 §§3–5 命题，不将reviewer阅读冒称作者重读。实际 Ch16 364–368 的核构造与FFN替换区分代数条件、真实Attention query和全网络功能；372–380 的reader/writer同channel配对论证表明几何集合/谱形相似不签函数保持，单侧重配改变原作用，局部干预仍须非目标与真实行为回归。21310的采用范围只是几何摘要到建议、再经 ridge 写入冻结副本与最后能力检验三份资格；category purity并非能力、基准不显著不证明非劣。该机制为现有局部写入/消费者分责的具体有限实现，原书不声称包含该轻量摘要或weight-baking算法。模型分析、建议调用、ridge求解、全部baseline与独立完整任务/非目标回归留报告，不由training-free免数据或免费。拟NC，不默认复制新方法名。
- **20644 / PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 消费 R105 exact-v1 §§3–4 的逐节点有限游戏参照与可评分格，不重复Methods。实际 Ch66 502 的instrument界定、516的量表读口与真实动作空间/概率不能互授，以及518的行为、report producer、承认和外证四标签，承载自陈belief不同于实际policy、分项分母和不可评分人口必须保留。本文节点独立动作/自陈调用及固定游戏oracle将这条测量边界具象化，并未证明真实内部belief；五游戏、temperature/memory人口、常数输出与调用预算留报告，不冒现书已有CFR实现或通用最优行为标准。拟NC，不给分口径增加同义自陈/动作段。

## R103/R104 two evaluation NC proposals — no write or lock

- **19680 / PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 实际 Ch66 908 的 MineTheGap 完整段把有限 reference/encoder 下覆盖 proxy、真实属性分布和搜索后人口分开，明确同一分数筛选后不能把该分数当独立证据；1317–1321 又把开发可见性、反馈与停止规则、真正独立 holdout 分责。本文仅采用防御测量中的 success 不代有效人口内 spread/覆盖、eligible 分母与长度控制，以及看开发结果选择停止不授独立检验；是这两份已承载评价合同的有限压力验证，不冒已有 ADR 定义或攻击训练方案。长度配对后区间未过 .75、held-out 未测、行为单位 bootstrap 非所有 seed、三次看点与无独立 prevention arm 留报告，不把26行为当真实安全覆盖或提供任何改进攻击操作。无新增通用评价原则缺口，拟 NC。
- **19609 / PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 实际 Ch66 459 明示 prefill probe、未来回答分歧和正确性并非同一对象，须保 prompt-only/null、population 与 follow-up 身份；679 的 Act2Answer 完整段把可读出与真实动作消费者使用分开；741 的干预段把局部恢复、消融、跨格式转移和原行为分开。本文名称相似性/多位置状态移植充分效应不授权自然命名使用，Patchscopes近chance、单位置弱与组筛选/非劣限制，正是这些已承载的读出、干预与消费者分责。不称原书已有“舌尖状态”或此 M-state 仪器，外部注册/人类体验与容量解释均未证，不能用它们打开新链。有限模型/precision差与全部 probe/patch、匹配及原命名回归费用留报告，拟已有覆盖而非加入新心理标签。

## R101/R102 two measurement NC proposals — no locks

- **19101 / PLATFORM-EVALUATION-SYSTEM，相关 PLATFORM-COST，拟已有覆盖。** 实际 Ch66 5216–5226 的完整设备 profile 绑定 model/device/backend/precision/phase，分别保原始质量、时间、能量，指出 idle subtraction、采样率和 backend 会改变归因，未披 rails 不补全系统功耗；5264 还明示 RAPL/NVML 增量不含 wallplug/内存/存储。Ch70 428–430 把校准后的能耗代理与目标设备真实功率验收分开。本文相同持续窗口内工作/能量、单 dispatch 拟合不授融合图/DRAM全机能耗，以及不同常量/逐次输入路径须分别 profile，已由这些实际论点承载；不声称原书有 ANE 内部双 DMA、其精确带宽或 roofline 常数。真实随机 LLM 形状不认证生成能力、INT4另一算子/质量与跨代不齐测留报告，不把特定 Apple 工况写成产品选型规则。完整编译、驻留、host交接、校准与独立质量/全机测量成本保留，不新增同义能耗口径段。
- **19931 / PLATFORM-EVALUATION-SYSTEM，拟已有覆盖。** 实际 Ch66 4863–4867 明示 bitwise mismatch、reference/tolerance、compiler mechanism 和 downstream outcome 分责，只看最终任务分数也会掩盖局部危险偏差；5216–5226 的 artifact/device/backend/precision/phase 绑定及原始物理量限定了承载该结果的执行路径。本文采用域仅是同文件/输入必须绑定真实算术参考、饱和/argmax相同不能代整个输出和中间路径、真实板端计量不能继承 host 分数。它提供有限实测诊断，不迫使书重复一个 MCU patch/器具配方；原书不声称已核 TFLite/ESP-NN 或该 MEAN 差异。有限输入/单板/capture内重复、nominal voltage、idle与debug混杂及未核localpatch留报告，不采用任何越界/固件故障操作，未把参考输出当全输入形式证明。拟已有覆盖而非另开算术身份链。

## R98 HBF-EventLab concrete NC proposed — no write or lock

**19861 / INFER-GPU-MEMORY + INFER-SCHEDULING，相关传输边界 TRAIN-DISTRIBUTED-TRAINING。** 实际 Ch54 344 的完整论点是 payload/映射/完成事件准备好才发布，停止新引用并等待最后消费者后才释放 backing；Ch36 262–266 分别把接收槽 credit、fabric 在途窗口和应用/transport buffer 生命周期绑定到真实资源，且发送端容量满不能同时停止负责归还的 progress。Ch56 312–320 先取得依赖满足、KV 可用的 ready work，再按 slack 选本轮工作。因而本文采用的三个有界判断——host-open/command credit/Pending 不可混成一个 outstanding 数、数据缺片时不能回旧值、策略只能排序已有资格的工作——已有实际正文承载，不是仅有“调度/内存”同主题。模型中 read-window 放行错过非抢占 bank 时点的例子，是 ready 资格先于优先级的受限展开，不要求复制其 ns 参数或 HBF 特定状态机。原书不声称已包含 OCP 子集或 EventLab；本文 GPU 仍消费原权重、冻结活动加等待、未校准 HBF 延迟及全部模拟/回归成本只留报告，不用符号桥接认证物理 offload。拟已有覆盖，保精确模型假设，不新增同义生命周期段。

## R94/R97 two serving existing-coverage proposals — no locks

- **20289 proposed NC / TRAIN-TENSOR-PARALLEL + INFER-SCHEDULING**：实际Ch37 206–212完整layercollective频率/固定latency+localGEMM/shape+有效bandwidth分账，节点内TP只是常见而非绝对规则；Ch56 618–622实际把复制吞吐、单请求并行和KVcapacity优势按流量/context分开，保DP/TP驻留/communicator/切换代价与静态fallback。本文四RoCE/hoststaging工况下TP-vPP/derivedreplica反转是该既有选择边界的具体验证，不冒已有其GB10版本/2048chunk/阈值或所有双node测值。GPU-onlyenergy/quality未验、precision+KV/backend共变、crosscampaign非单因素与所有成本留报告；不把有限产品benchmark写成推荐，拟已有覆盖。
- **20095 proposed NC / INFER-TENSORRT-LLM**：实际Ch49 491–495完整persistentexecutor资源/launch-bound/coexistence与粗算子独立launch条件，552–574完整固定部署compile-timepath-vdynamicDAG、phase/shape/model/precision/kernelset绑定与安全切换。本文按当前encoderpass tokens/decoderrows选择粒度、prompt+verify混合时避免分步重读weights，是该已承载“实际工作shape/依赖决定执行plan”的有限 serving展开，不称原书已有所有pass阈值/CTChintedMTP/实现。相对fusedonly差额小、nativehost/deeperdraft共同收益、B128p95不达400ms、opt-inWER反退/跨GPU另实现与全费保报告；没有必要把384/448与此特定speechpipeline复制成通用policy。拟已有覆盖，不默认新增一段同义profile+fallback。

## Systems three concrete dispositions proposed — no locks

- **20824 proposed 仅报告 / MODEL-TRANSFORMER-LAYER comparison**：实际Ch17 433–439已将为设备/等待改模型图与原checkpoint等价分开，FAL也保重新训练/通信及质量资格；本篇进一步以物理DAG合成模型依赖，但其可证明目标只固定module的sumL，带独立links/单request/参数容量与边界之外encoder/head，CIFAR三runtestbest-v单路径LGD不是现有LLM图的保义执行或可泛化架构收益。当前足采的是条件可行性与容量proxy的研究结果，未获得能替换本项目通用模型/执行解释的质量/真实资源命题，不把最大sumL公式写为长期“应按网络造模型”建议，也不冒已有覆盖精确LPAS。没有结构新链缺口；拟仅报告，保原具体证据/反侧，未来若有实际受限模型/真实系统consumer差额再定点重开。标准6不因报告处置降分。
- **20409 proposed NC / MODEL-LONG-CONTEXT + INFER-TENSORRT-LLM**：实际Ch22 652–656完整prefill卷积/scan-v逐tokenrecurrence、输入依赖及矩阵结构限制/结合律不授真实速；Ch49 150完整相同数据流分原语/归约/置换/组成kernel，要求numericformat/lane/吞吐握手/综合与实际全kernel成本，不由primitive或频率批准全model速。20409的II按独立channel而非token、全层projection-vrecurrentcost必须同端点与综合模拟-v真实运行，是该已有执行资格的具体受限硬件proposal，不声称书已有SM-subpartition RescuCore微架构。当前采用域无需把未造silicon/未校正R2/R4切片或Posit口径写成实现事实；软件fusion反退、Amdahl、staticpower假设及全费只报告。拟已有覆盖，无默认I。
- **20333 proposed NC / AGENT-PLANNING (+ TOOL-CALLING)**：实际Ch79 14–18完整合法单次工具不等完成目标，360–362明确合法可预测少量候选不证任务人口覆盖，370–384明确动作前提/effects的domain模型可行性-v实际执行偏离分责；Ch78 343–344 None相对于当前目录/支持而非世界无能力。本文catalogue操作足够性/合法短pipeline仍缺步骤及拒绝出口代价，是这些已承载原则的有限实测，不冒书已有PipeFinder/SQL AST覆盖公式。Default无拒绝接口-v新增inventory+拒绝的权限改变、同题288相关/小control误拒与费用保报告，拟已有覆盖，不再加同样“有工具≠任务完成”段。

## 21288 proposed narrow PRE / INFER-GPU-MEMORY Ch54

实际Ch54 344完整payload/映射完成后publish-v最后consumer后release，448 uGDS完整host拥有队列/buffer寿命、450 DMA共同端点/phase路径比较，452–454 unified-memory expertcache的lease/pin与容量资格；Ch36 244–248实际区分deviceinitiated/完成可见性与SURMA同transactionmarker/跨transaction顺序。尚未承载GPU自己拥有远程storage队列时，**同slot复用代际完成观察与等待者可代reap而不重发**的本地生命周期。拟在Ch54完整uGDS段末`SF-2026-ARXIV-2610-30868`后、下一“即使提交者和buffer寿命已经明确”前：

> 若稳态命令队列也交给 GPU，长往返下还须避免把每次等待都变成持续占用 issue 的轮询。可将已写好的连续命令合并通知设备，完成时一次收割多个响应；每个复用槽保留递增的完成计数，申请者记住本代目标，而不是把一个共享完成标志反复清零。[GNoF 的受限远程 I/O 路径](https://arxiv.org/html/2611.21288v1#S4.SS3)还要求响应结束前不得重用槽，先发布状态再更新计数，并满足 NIC 写入对 GPU 的可见性；代际计数本身不替代这些次序。异步 page fill 的原持有者未推进时，别的等待者可以接手同一在途 handle 的完成收割，而不是重发一份请求；发布页面前仍要确认它属于原 fill，无可替换槽时先退回调用者排空已有引用。这里的 helping 与批处理仍会占用 warp、内存带宽和元数据，DRAM 饱和也会饿住完成队列。全部注册池、队列/页驻留、通知/收割、重试与独立消费回归均计费；生命周期、可见性或净收益不合时，保原 host 队列、显式完成与 staging，不由较低 SM issue、无需清标志或一次 takeover 批准任意并发的活性与端到端净速。<!-- source-family:SF-2026-ARXIV-2611-21288 -->

拟本人note全文：`SF-2026-ARXIV-2611-21288`，Daily2026-11-18窗Nov17；exact-v1§2.4/3–5/6.1–6.8必要，2+2+2=6，仅GPU长RTT同slot完成代际/同fill接管差额深入。保systemfence/L1bypass及inflightguard、batchpoll仍需锁/warpresidency、SYS拓扑/三重复/matchinflight、不同SM指标、C1-vbatchRTT与BFS/vectoradd反退、DRAM饥饿、无LLM质量/应用BaM或多client保证；不授zeroCPU全流程/全局liveness，未核代码/复现。主S4.SS3已实际HTML ID确认，PRE/SAVE/POST依本日事实。

仅一窄位+本人note申请，无锁/实际写；不重复Ch36 transactionordering或Ch54既有通用发布原则。

## R86 two defensive/measurement existing-coverage proposals

- **18933 proposed NC / TRAIN-RLHF (+ TRAIN-DATA measurement boundary)**：实际Ch31 1334–1345完整probe可读-v实际actuator有效/真实行为独核、低logitlens不等无概念/相关控制与OOD分开；Ch27 410–414当前阶段/observable敏感度不等真实SGD因果、表示/排序/消费者合同不能互授。本文lossgradient与probe子空间相对typecontrol的几何和eventsummary，是这些既有测量资格的具体诊断工具，不将它变成optimizer更新量、真实因果“概念学会”时间或训练controller。12tasks/两Pythia、earliest/globalmax/area定义改序/非所有层与全部费用保报告；不声称书已有CE/AGOP算法。拟已有覆盖，不默认添加一套probe配方。
- **18908 proposed NC / PLATFORM-EVALUATION-SYSTEM**：实际Ch66 516完整执行行为、审计producer与承认/外证的四份标签，520–524完整task表现-v可见monitor通道分离、可读/不可读不证内部latent/隐瞒、安全。本文advisor恢复ack却仍多Tier5，及detached-v场景内表述差，是这份已有“报告不代动作/内部真值”的有限安全对照；不是书已包含经济模拟/退出条件实验，也不将人为tier当真实伤害标准。压力因素/条件分母、固定模拟支持和verifier训练/label人口均留报告，仅防御通用采用域。拟已有覆盖，无写锁。

## R85 two concrete existing-coverage proposals — no write

- **19020 proposed NC / PLATFORM-EVALUATION-SYSTEM**：实际Ch66 552–558完整输出映射/额外surrogate成本、单temperature表达力-v更复杂映射容量与分类质量/proper score联合验收；424完整ECE分箱/概率校准非逐例真值。本文两global logitscale中的温度部分-vsidekick额外信息是这份分层的具体有限对照，不称原书已有Duo配方/24cells，也不把1.22×FLOPs当全费。BaseTS对照、错误人口主导NLL/unchangedargmax、RACE反侧、额外model训练驻留和ECE分箱保报告，拟已有覆盖，不为一个新MCQA校准器增加相同通用容量/信息权限段。
- **18996 proposed NC / PLATFORM-EVALUATION-SYSTEM**：实际Ch66 484完整linear/Gaussian读出口posterior不属于LLM参数/事实/真实自知，550完整噪声模型的latent量非客观真值及独立支持，381–383完整多类比例逆问题依赖已知映射/稳定人口并可放大误差。本文已知δ条件下低维u的行为summary与窄区间不识别真实内心理，是该既有估计模型资格的实例；不冒书已含其logratio反演/BBQ映射或有信息δ算法。三token归一、六可映维选择、常数evidence与错设不确定性及全费留报告。拟已有覆盖，无写锁/整合默认。

## R84 two concrete Books proposals — 19042 NC / 19037 narrow PRE

### 19042 proposed NC / TRAIN-DATA

实际Ch27 255–259完整mixture预算与documents/tokens/sequence-loss单位，1350–1353完整“训练消费概念/关系层、测试组合链”与不能从失败自诊断缺概念/推理及独立holdout；455完整fact-answer单位/事实与语言质量不能互授。故本日所采atomic全事实覆盖不替后续组合消费、source归一权不等token配比的长期解释已有实际承载；本文条件性surrogate公式与CE-only数学mix是有限验证，不强迫书复述其最优β或20%recipe。Nestedholdout/重复、早进浓度同时变、CE非generatedaccuracy和所有cost留本日报告，不声称书已包含本篇permutation/小Transformer实现。拟已有覆盖，无写锁。

### 19037 proposed narrow PRE / AGENT-REFLECTION Ch80

实际Ch80 135–153已讲保护原正确candidate、误放/误拒、semanticplacebo及反馈改变后续分布的支持条件；521–523已区分当前分与后代potential/选择bias。但仍未显式区分**保留最优防止倒退，与未探索机会被方向性feedback耗尽**两种资源义务。拟在153完整in-context-search段（末marker2607.06720）后、下一图式connectedregion段前，保原两边：

> 保存最好候选也不保证批评没有代价：它只保护已经发现的结果，不能追回被方向性建议占用的探索轮次。可先冻结候选集合、结果接口与总评估预算，比较有反馈的选择策略和无反馈的独立探索；即使每个新候选都真实评分、较差者不替换当前最优，后续采样仍可能持续绕开有价值区域。[一项受限搜索审计](https://arxiv.org/html/2611.19037v1#S3.SS2)中，批评与提案共用一次模型调用，因而审计的是含解析和回退的整体选择策略，不是文字批评的独立作用。发现最近一次选择较差后再切回无反馈，只能限制继续偏转，不能恢复同预算从头探索的分布；较高有害反馈检测AUC也不保证整条搜索不劣。应分别核已见最优、全部尝试与剩余探索机会，改变候选池、预算或模型后重新比较完整策略。全部候选训练/评价、批评、门控制数与独立最终回归均计费；方向、反馈支持或净预算不合时，保原候选和固定预算的无反馈探索，不由单调incumbent、一次gate改善或平均不劣批准每个任务安全和搜索净收益。<!-- source-family:SF-2026-ARXIV-2611-19037 -->

拟本人note全文：`SF-2026-ARXIV-2611-19037`，Daily2026-11-18窗Nov17；exact-v1§3/4.1–3/5.5/6.2–6.6/7标准必要，2+2+2=6，仅best-so-far已见结果-v有限探索机会差额深入。保shared cachedfrontier/8seed固定split、critic-proposer同call/随机arm非语义placebo、q(m−1)>β仅条件必要、budget与frontier同变、detector特征权限/未来roundgate与平均noninferiority非逐tasksafe、全部费用；不授开放搜索同风险或无损恢复，未核代码/复现。主锚S3.SS2已actualHTML ID确认；PRE/SAVE/POST依实际。

只申请一窄段与本人note，无当前Books锁或SAVE；若已有相同探索机会分责则转具体NC，不默认I。

## R65 remaining two Books — 19299 NC / 19286 narrow PRE proposed

### 19299 proposed NC / TRAIN-SFT (+ generative contract crosslink)

实际Ch29 347–350完整demonstration逐步likelihood不量自产序列分布、frozenfeature不具正确权/有限均值不识别所有模式、各prefix采样/rollout仍非整个部署人口；Ch24 121–134明确目标表示/条件producer/自产误差分别验，GT/自身历史混合与费用，不让teacherforcingloss代rollout质量。19299的stage语义通道与content×schedule控制，是这份实际已承载的条件支持/消费者资格的有限反侧，不要求将新case的1024d/六stage/ratio配方逐篇进书。保R仅同信息条件相对teacher重采样、no-semantic同时删schedule、currentnews预计算/单trace和首轮全费在报告，不称书已含其stagedagent实现/经济模拟/数值。拟已有覆盖，不写书。

### 19286 proposed narrow PRE / TRAIN-DATA Ch27

实际Ch27 410完整归因的阶段/observable与真实SGD因果分责，525–533区分raw/optimizer有效update、投影几何非inverseHessian，未显式说明**两归因代理相互一致的对象也随consumer粒度改变**：fullvectorcorrelation、representation邻域与具体pair/toplist不能彼此认证。拟在原410段及其独立`SF-2025-ARXIV-2510-12071` marker之后、下一课程/可达性段前，保marker仍紧绑旧段：

> 比较两份归因代理时，也应先冻结它将被怎样使用：全训练集的排序相关、表示空间的邻近结构，以及同一 query 下少量样本的相对次序，是三份不同合同。[一项受限对读](https://arxiv.org/html/2611.19286v1#S3.SS1)中，完整排序低相关仍可与较高的局部 pair 预测并存，表示相似也未必使分数次序一致。因此，低全局相关不自动否定某个局部筛选用途，高表示相似更不能批准两个方法可互换。用目标方法的 pair 标签在同一 query 内拟合预测器，还不是无需目标标签的新 query 替身；应另验实际将被消费的 top 集合、更新或删样本后的目标变化。原比较未做的 downstream 替换效果不能由相关结构补证。全部表征/梯度、配对拟合与独立消费者回归均计费；query、粒度、目标或质量支持不足时，保各自原分数与已验选择器，不由一张相似度图、较低平均 rank 相关或局部拟合准确批准真实 influence 与通用低成本替代。<!-- source-family:SF-2026-ARXIV-2611-19286 -->

拟本人note全文：`SF-2026-ARXIV-2611-19286`，Daily2026-11-18窗Nov17；exact-v1§3–5必要，2+1+2=5，仅intermethod alignment的consumer粒度差额深入。保per-query2000pairs随机80/20且可复用doc/非newquery、35LoRA/1000docs与表征选择、Hessian近似非真实retrain、60neighborhood有限/相关非因果和全部费；similar downstream explanation仍futurework，不授替代效用，未核代码/数据删除或复现。主锚S3.SS1已实际核HTML存在；PRE/SAVE/POST依本日实际记录。

一NC/一PRE只申请，无Books锁/实际写；不为慢于必要层增加完整附件要求。

## R65 first four concrete Books proposals — 2NC / 2 narrow PRE, no locks

- **19403 proposed NC / TRAIN-RLHF**：实际Ch31 1334–1345完整probe sensor/原输出投影/实际注入/非目标与OOD控制分责；一层可读/knockout改变logprob不自动说明独立cause或部署safe。本文四rendering监测/单模型cue干预与低功效差CI，是该已有资格的具体有限反侧，不声称原章已有DECOY物理题或所有truth-preservation证书。Layer选后/cluster共用/entropy对照、域外未证留本日必要，拟NC，不把新benchmark配方写成新通用安全controller。
- **19393 proposed NC / MODEL-MOE**：实际Ch21 519–524显式标签/条件对路由的训练支持与不能由可命名router证明语义解耦，327–330共同/unique参数更新分责且不等专家语义互斥、基刷新/质量回归。本文rolegate+softKL/cos训练后更适合有限role编辑，是这一分层的局部验证；原章不含RoleMoE配方，不将cos低/ODS低换成严格参数隔离/真遗忘。虚构role无真实隐私、forget低分/能力损失和百条judge校准只报告；拟已有覆盖，若root识别长期新写权机制应据具体差额重开，不默认I。

### 19349 proposed narrow PRE / TRAIN-DISTRIBUTED-TRAINING Ch36

实际Ch36 669–693联邦共同对象、权限/aggregate、encode-merge-decode类型及共享adapter三份支集；未承载server共同控制输入稀疏支持、local剩余预算的分权。拟在2605.21103独立marker后、下一Shared state adapter段前：

> 联邦共享对象还可以是本地前向的选择约束，而不只是待平均的参数：客户端按层汇总相同位置的 token-block 重要度，server 为其中一部分给出必留或禁留锚，其余名额仍由各端按本地分数填满。[SMELL 的受限分支](https://arxiv.org/html/2611.19349v1#S3.SS3)由此把共同输入支持与局部适配分开，但位置相同不保证不同文本语义可比，必留/禁留比例还须与本地容量共同可行。训练时用过共同锚，也不意味着评价时应继续强制它；开关评价 mask 会改变模型读到的状态，须作为不同消费路径验收。重要度可导出并不提供隐私证书，较小 update payload 也不免去预测器、多次前向或恢复费用。统计上传、锚选择/广播、全部本地适配与独立各端质量回归均计费；坐标、容量或净质量失配时，保本地选择、原 dense 前向与已验聚合，不由部分共识、少分配内存或单次压缩批准无损训练和生产省费。<!-- source-family:SF-2026-ARXIV-2611-19349 -->

拟本人note全文：`SF-2026-ARXIV-2611-19349`，Daily2026-11-18窗Nov17；exact-v1III-B/C/D、IV-A/B/D/E/F/G必要，2+2+2=6，仅server partialanchor-v本地同budget输入支持差额深入。保同position非同语义/anchor容量资格、train-v-evalmask排序反侧、7B memory-vDistilBERT quality/serial30clients分账、FullFT analytic/peakallocated非reserve；CPUR仅条件近似，不采印刷hash无偏/完整recipe，var非真梯度证书，未核代码/真实联邦或复现。主锚S3.SS3已实际核；PRE/SAVE/POST依本日实际记录。

### 19136 proposed narrow PRE / MULTIMODAL-REPRESENTATION Ch23

实际Ch23 129语音交付不同读出、149–157多目标CTC/粗转录+热词的完整衔接；原2509.12508强调past-only输入不是修订/提交/时延协议。拟在其独立marker后、下一热词词形音素对段前补真正有公开条件的分支：

> 转录被流式界面即时消费后，标签还会成为不能任意重排的显示身份：若两侧固定表示佩戴者与对话方，不能再让离线评分为最低错误率交换 speaker 编号；先发角色标签、再发文字也会把角色犹豫变成文字等待。[一项受限流式读出](https://arxiv.org/html/2611.19136v1#S2.SS4)因此联合检查固定角色的词错/漏词与 leading-tag onset。时延分位只来自成功配对的 turn，漏掉、插入或错配的 turn 须另报 coverage 与质量，不能从分位分母消失；负 onset 是提前输出而不是更快正确。按 audio marker 推进的模型时间也不是设备墙钟或完整 UI 延迟。把 onset 作为有界奖励乘子可调整训练偏好，却不提供质量硬优先，仍须另守漏词、错角色和提前发出界限。合成/后训练、标签匹配、全部解码与真实设备质量/端到端时间回归均计费；角色、覆盖或净预算失配时，保原专用转录、较迟但已验的提交与人工核验，不由较小模型时间分位批准识别无损和服务SLO。<!-- source-family:SF-2026-ARXIV-2611-19136 -->

拟本人note全文：`SF-2026-ARXIV-2611-19136`，Daily2026-11-18窗Nov17；exact-v1§2/3必要，2+2+2=6，仅fixedrole显示身份-vleadingtag提交时钟差额深入。保simulated训练/real scripted双人评、RL额外budget/过滤组、pairedpercentile-vcoverage、negativefullcredit/提前率上升、bounded乘子非quality硬优先/1000buffer反退、modeltime非devicewall与全部费，未核实现/设备复现。主锚S2.SS4已实际核；PRE/SAVE/POST依本日实际记录。

两PRE只申请具体位及各本人note，无实际写或锁；不延伸其余源/理论/领域细节。

## 21298 final of R55 seven — proposed narrow PRE / AGENT-WORKFLOW Ch81

实际Ch81 1079–1082完整验证异步前跑与依赖后继重验：允许provisional计算但不释放不可撤销effect，修订后只保可核消费者语义，词面或judge一致不代等价。这不同于新分支在模型还未选定下一节点前，compiler静态证明第一request的准备可提早而不执行其entryprefix/tool。拟在2511.00330独立marker后、Evaluator-Driven Search heading前加：

> 若下一节点的第一份模型请求可以在不改变应用状态的条件下准备，还能在路由选择期间只提前发出这份请求，而不先运行整个候选节点。[Jac 的受限编译分支](https://arxiv.org/html/2611.21298v1#S4.SS3)把模型调用、节点代码与共享状态绑定到共同执行表示，沿依赖和 alias 保守收集读写及外部效果；缺少可信 summary 或无法证明准备有界、无应用效果时，就不投机。提前响应只私有缓存，不执行其中工具；原调用到达后须用当前状态重建完整请求，连同模型/设置/消息/schema、绑定对象及本次访问身份一起核对，只有就绪未消费且一致的结果可用一次，否则不等它、按原路径调用。这个条件性论证保留原程序允许的应用行为，不承诺相同响应概率；还假设额外请求不改变正常请求的可用性与结果，不能忽略共享配额或调度干扰。分析与状态捕获、预测、错投请求和全部回归均计费；效应 summary、身份或净预算不足时，保串行准备与原调用，不由请求看起来相似、少代码或局部等待减少批准业务无副作用与生产净速。<!-- source-family:SF-2026-ARXIV-2611-21298 -->

拟本人note全文：`SF-2026-ARXIV-2611-21298`，Daily2026-11-18窗Nov17；exact-v1§3/4及§5.1/5.3/5.4必要，2+2+2=6，仅typed execution graph的effect-free首request preparation与complete-request once-reuse差额深入。保trusted summaries/fair scheduling/额外请求不改availability的条件、possible behavior非probabilitylaw、sharedalias与原tool执行、五app/一次优化builder且公共compiler费排除、routing至首response间隔非E2E；不授类型即真值或认证，未核sourcecode/运行复现。主锚S4.SS3已实际核；PRE/SAVE/POST依本日实际记录。

仅PRE申请，无Ch81锁/写；若当前章已有相同准备效应/完整请求一次消费命题，则应转具体NC而不造I。

## Seven next four dispositions — 21095 NC / three narrow PRE, no locks

### 21095 proposed NC / PLATFORM-EVALUATION-SYSTEM

实际Ch66 598–604完整UserSWE/SimulatorArena：本轮内容应随真实响应/执行结果选，固定风格不意味着同消息；另验文字像真人与互动outcome是否像真人，profile有事后信息权限/重复失败人口/全部模拟人审计费。SWE-WhatIf的intenttrigger是此已承载“轨迹条件的模拟+两类效度独核”的具体实现，不在书再添多状态枚举或66.3结果；messagecount负担不是概率、隐含接受及固定record支持只报告。拟已有覆盖，不宣书已含其算法/用户实验。

### 21053 proposed narrow PRE / AGENT-TOOL-CALLING Ch78

实际Ch78 130–151 typed合同/discovery→proposal→executor与source授权分责，尚没有“不自由生成参数而消费有界候选”的替代proposal接口。拟在149完整“三次消费”段后、联系人示例前：

> 参数提案不必总由模型自由生成：若所需值可由请求、schema、已观察结果和明确的固定转换规则构成有限集合，可先确定性地产生问题与选项，再由模型只选成员；缺少必需值就澄清，而不是补出一个看似合理的字符串。[一种受限选择式接口](https://arxiv.org/html/2611.21053v1#Sx4.SSx2)把“正确选项是否存在”交给候选构造，把“选了哪个”交给判别模型。关闭集合外生成只约束值的来源，不证明选对工具、绑定对参数、满足schema或获得执行授权；历史结果与派生值也须保原来源。每题一次前向仍可能有多个选择、冲突消解与列表步骤，不等整次调用只算一次。候选提取与校验、全部判别/澄清、日志和独立真实消费者回归均计费；合法值无法穷尽、输入结构失配或净质量不足时，保原生成后严格校验、较窄schema与人工确认，不由不生成新文本批准业务正确、任意schema完备或动作安全。<!-- source-family:SF-2026-ARXIV-2611-21053 -->

拟本人note全文：`SF-2026-ARXIV-2611-21053`，Daily2026-11-18窗Nov17；exact-v1主文通用三层/定性限制及Methods Compiler有限必要，2+1+2=5，仅finite-option proposal消费差额深入。候选可含env/前步/固定转换/policy，closedset不保绑定/type/真值/授权，每question一次非全call；只采用通用机制，不采生物临床工具细节/功能参数/域成绩或能源倍率，未核代码/执行复现。主锚Sx4.SSx2已实际核；PRE/SAVE/POST依实际。

### 21019 proposed narrow PRE / AGENT-MEMORY Ch77

实际Ch77 413–418写入/读取分责、lineage信用归属与共享模型，尚没有wrongvalue经过重写后被正常引用时“源阶段位置≠显现位置”的受控诊断。拟在2610.29671完整construction/retrieval信用段后、SaliMory共享roleloss段前：

> 错误在回答中显现，也不意味着它产生于回答阶段。可保留原观察、逐次record版本和实际检索集合，在可核的clean问题上一次只改变一个阶段的输出，再配同记录的事实保持改写，区分目标错误的传播与重跑本身的随机变化。[MemDoctor的受限诊断](https://arxiv.org/html/2611.21019v1#S4.SS1)分别看错误是否仍在memory、是否被取回、是否被引用与最终是否答错；谱系被标记也不代表内容持续错误，后续重写可能恢复它。按回答、检索、更新、初写逆向查找只能定位当前证据能揭示的缺口：若所有版本自洽地持同一错误，仍需外部信号，引用合法不能补出真值。修复还可能破坏原本正确答案，故应同时保存恢复和破坏的分母，并另验持久修复对后续任务的影响。版本/检索日志、控制重跑、全部诊断修复和独立真值回归均计费；来源、控制或净收益不足时，保原episode、固定writer/reader与人工复核，不由单次修好批准因果定位、全历史正确或无害维护。<!-- source-family:SF-2026-ARXIV-2611-21019 -->

拟本人note全文：`SF-2026-ARXIV-2611-21019`，Daily2026-11-18窗Nov17；exact-v1§3/4/5.1–5.3与limitations必要，2+2+2=6，仅阶段错误源/显现与事实保持control差额深入。保一次一错/cleananswer≤3turn及guard漏检选择、同family editor/judge、自然QA无feedback3round-v注入定位feedback5round、44correct被破和repair不跨题/全费，未核code/复现。主锚S4.SS1已实际核；PRE/SAVE/POST依实际。

### 21129 proposed narrow PRE / AGENT-PLATFORM Ch84

实际Ch84 352–364平台capacity与依赖逐步发现/future状态控制完整交接；未显式区别parent推理session与当前请求工具执行site。拟在356 AgentRM完整段后、“依赖逐步显现时怎样放置执行”heading前：

> 推理会话与工具执行地点也可以分开：parent保留模型调用、历史与编排，同一请求的执行工具固定交给一个child环境，而不是复制整份会话或把每台主机的工具都注册成全局名字。[一个受限运行时](https://arxiv.org/html/2611.21129v1#S4.SS1)把当前请求的site选择、供客户端恢复的session选择及记录实际地点的turn receipt分成三份状态；保存过选择不意味着后续请求自动继承，应明确省略与未知地点分别如何处理。相同sessionID、路径字符串或工具schema也不保证相同文件/实现，child兼容性和实际effect仍须核验，远端调用报错不妨碍parent继续生成文字也不代表工作已成。转发认证、request context、child驻留/日志与独立执行回归均计费；site、权限、实现或取消边界不清时，保显式固定本地/单child路径、重新确认目标与人工处置，不由连接在线或历史metadata批准跨环境动作、任意恢复和生产扩展性。<!-- source-family:SF-2026-ARXIV-2611-21129 -->

拟本人note全文：`SF-2026-ARXIV-2611-21129`，Daily2026-11-18窗Nov17；exact-v1§3/4.1–2/4.4/5.4/7必要，2+1+2=5，仅request site authority-vsession/turn记录差额深入。保catalogue漂移无通用协商、defaultworkspace警告/路径不等资产、connecttimeout非取消、L4prompt非修好/L5未实现、仅作者regression/无concurrency/repair收益及全部费，未核代码/复现。主锚S4.SS1已实际核；PRE/SAVE/POST依实际。

三个拟段与本人notes全在此，无任何Books锁或实际写，需root逐条实际PRE。21298还在对比原Ch81的投机/依赖重验，不预默认整合。

## New seven first two concrete NC proposals — no write lock

- **21407 / AGENT-WORKFLOW proposed NC**：实际Ch81 536–553完整Completion Proposal/Admission Authority与hard/soft分权，明确执行者不能以缺artifact/局部成功自批终态，readonlyverifier核evidence/state/criteria且不是语义真理机；另340–346已区分Stop/真实工具结算。21407的退出/产物/内容三层与终验gate不承担全部progress因果，是这份机制的有限实测反侧，不给原书新“单gate总修复小模型”结论。Repeat拦截具名消融/单run不稳定/Windows工具映射等仍报告，不硬写其规则为通用controller；本章不声称已有五harness实验/具体消融或新产品实现，拟已有覆盖。
- **20873 / PLATFORM-COST proposed NC**：实际Ch70 127–151逐round fresh/context×decode/elapsed分别计、API新增/creation/read字段不混成工作/账单，以及207–215长度二维/模型硬件身份、proxy须当前runtime能量与质量回执校准；Ch82 148完整所有成员与裁决调用计费，不把parent最后call当全团队预算。本文给本client/version的重建反证和长cachedctx未校准的估计器分歧，不改变已有“完整调用人口/账单逻辑量/物理工作/估算或电表”分层。保私有trace不可复算、background9缺失、10×tokens不等10×energy与250kWh非meter；不冒书已有该client日志缺陷/registry系数，拟已有覆盖不写重复警告。

## Remaining original54 Books — two concrete NC / two narrow PRE, no lock yet

### 19446 proposed NC / MODEL-KV-CACHE

实际Ch19 248–272完整“Depth-wise KV Sharing是Model Contract”与生产历史交接：明确loop共享参数仍各hidden不同、训练读自身/相邻/source KV才允许runtime materialize同mapping；额外明确donor的训练producer-v递归deployment历史不相同，不能由teacherforced或较少cache认证真实continuation/latency。这足以承载19446本日报告所采“训练forward的writer/reader拓扑必须同consumer”长期条件，不冒书已有其stride replaydict或hybrid架构。单forward临时表≠持久generationcache、matchedtrain-vposthoc反侧/非匹配406M-v1B/peak差小于std都留报告，不当新无损cache机制。拟NC，不写Books。

### 20844 proposed NC / AGENT-PLANNING

实际Ch79 402可行性通过后仍需固定环境/目标/约束下可靠solver的objectivegap、ties不同最优解不由单标签拒绝；298–302还区分事实不可得/可查未查/已进入context及同预算observation；965–970受控oracletrajectory风险分解要求环境模型完整、不可由oracle给开放世界签成功。DetourBench finite BFS、RT/NDR仍是这份“可行/最优/可观测域分别验”的可复算实例，不在书硬添25tasks或具体ratio。当partialobserver没看答案/有限预算与成功人口变时，不让fullinfo最短路当合理policy的净效率。保wrongterminal未定义RT/NDR、budget与hindsight对照、作者筛选人口均本日报告，不冒已有其公式或真实轨迹实验。拟NC，不占写位。

### 19560 proposed narrow PRE / TRAIN-SFT Ch29

实际Ch29 128旧梯度/熵lossmask、132–140 corruption support与loss分责完整读：已有哪些输入会坏/哪些位置产生目标，不给如何用冻结模型的局部敏感性构造训练corruption。拟在2604.03677 marker后、下一“监督方向还可以…”前：

> 破坏哪些输入位置，也可以由冻结模型提出的局部敏感性安排，而不只均匀抽样：在若干随机mask条件下，将可见token的embedding梯度投向该token到mask的方向，再归一化为候选分数，优先保留一组分散的高分anchor。[SemMask的受限分支](https://arxiv.org/html/2611.19560v1#Sx3)还用这份分数重权被mask目标的loss，因此输入支持与监督权重同时改变；分数不是人类语义重要性真值，组合收益也不能唯一归因于生成器先做了全局规划。带间距的贪心选择还可能无法同时满足指定anchor数，不宜把目标式当精确求解证书。它需要对原DLM继续训练，不能给未训练checkpoint直接套新mask；梯度采样、选点/重权、全部训练与原质量/实际decode回归均计费。代理、长度、任务或总预算失配时，保原随机corruption、未重权监督与已验采样器，不由较少denoise步或更偏离位置顺序批准通用质量与服务提速。<!-- source-family:SF-2026-ARXIV-2611-19560 -->

拟本人note全文：`SF-2026-ARXIV-2611-19560`，Daily2026-11-18窗Nov17；exact-v1 Method/Alg1、setup/main/ablation、B2/B3/C1必要，2+1+2=5，仅frozen gradient方向代理构造corruption-vloss两口具名差额深入。保spacing/K冲突、两者联合不可独因果、GPTfilter/score前处理/LoRA费用、两DLM/MBPP反退与局部4V100 timing；不授语义真值、无训练热换或生产SLO，未核代码/复现。主锚Sx3已实际核HTML存在，PRE/SAVE/POST依实际记录。

### 19413 proposed narrow PRE / MODEL-MOE Ch21

实际Ch21 523–525 ClusIR原型→cluster条件expert输出与631–635 globalstats/SMEBU偏置只改TopK支持且原score混合，尚没有原型条件expert association改变完整概率分布而非仅selectionbias的价格口。拟在SMEBU source-family2602.17004段之后、下一body-source2606.22325 marker之前：

> 均衡状态还可以作用在原型到expert的关联分布，而不只给最终Top-k加偏置：先由输入得到原型权重，再以共享的原型—expert条件概率混合成expert分布；[PMR的受限分支](https://arxiv.org/html/2611.19413v1#S3.SS4)用上一成功optimizer step的dispatch share更新去中心的拥塞价，影响后续关联与路由。这里价格不是语义权重，低负载变异也不证明专家分工正确或真实通信更快；原型、关联与训练共同变化，更不能从固定其中一项的收缩界推出学习全程或Top-k支持不变。历史原型状态须隔离序列、按原训练规则截断梯度并处理padding，eval冻结价；block并行的双pass只是近似消费状态，不因比eager快就与其精确同轨。全部原型/price同步、状态驻留、双pass与训练、真实质量和dispatch回归均计费；统计、状态或净质量不合时，保原平坦router、较简单auxiliary约束与显式capacity，不由小参数增量或固定probe的低CV批准生产均衡和省算。<!-- source-family:SF-2026-ARXIV-2611-19413 -->

拟本人note全文：`SF-2026-ARXIV-2611-19413`，Daily2026-11-18窗Nov17；exact-v1 §III/IV必要与双pass/price主反侧，2+2+2=6，仅prototype→expert关联概率/成功step dispatchprice口具名差额深入。保q/B学习耦合、冻结q条件界非TopK、approx双pass/单一路eager、fixedprobe非生产负载、tiny/denseLoRA不同人口及Wino反退/全费，未核代码/复现。主锚S3.SS4已实际核HTML存在；PRE/SAVE/POST依实际记录。

四项仅剩既有有限必要的owner处置申请；没有实际Books写或锁，不扩大其他主题。若现有owner已有上述精确差额则转具体NC，不为维持拟I造缺口。

## Next existing two concrete NC proposals — author Nov20 12:40+08

- **19700 / AGENT-MEMORY proposed NC**：实际Ch77 1300–1316 Experience Distillation完整两段及CLAM交接，明确external/context在频繁更正、小样本和删除时合理，稳定已验proceduralbehavior才考虑参数固化；teacher/student/sourceepisodes/objective/checkpoint/heldout与回滚分责，不把有history成功就归参数更新。19700对ICL记忆/LoRA与当前checking行为的有限stream对照，是该既有分层的证据，不新增无代价在线学习机制；具体GRPO32/8steps-vSDPO48/3、成功history筛选与first-roundprequential分母留报告，不称书已有同一recipe或未来能力保持实验。当前仅标准6，不作任意参数固化/因果checking或通用“经验越多越好”结论，拟已有覆盖。
- **19649 / INFER-SPECULATIVE-DECODING proposed NC**：实际Ch48 370–374 looped浅draft/full-depthcommit、wavefront与更多inflight/KV代价及低精度同轨分验；650–674共享语义/lexical候选合树且target拥有commit、store身份/预算及batch反退均实读。LoopFill把suffix与shallowtree合在该波前下，保其算法和有限评价，但不比既有“proposal可组合，fulltarget真实prefix/rollback才有提交权；更多节点会吃吞吐”的长期机制增加新资格。本章不冒含其双级treeexpand或uniformCDF实现；算法目标法则也不由此认证BF16实际同轨。decode倍率与prefill-included throughput、不同baseline训练与N64vs16batch反退仍本日报告，不由层内加速扩全service。拟已有覆盖，不占写位，待root实际source→owner核。

## R57 actual SAVE and next two concrete memory comparisons

21520实际Ch66正文426、note10642已保存/完整自读两肩，R57独立POST通过并释放。本文仅具名threshold计数采用域深入，原所有正文/他日note保留；可投26I/20NC=46，不是日级通过。

- **20922 / AGENT-MEMORY proposed NC**：实际Ch77 505–511完整环境/目标双匹配、旧经验只给action context而不重放；601–613原commit分权与验证过期memory的action预算、环境regime/最近确认版本/recheck价值均实读。三合成接口silent变化中的失败、readback费用与有限恢复正是现章“旧事实/经验不自批当前执行、验证并非免费”的局部反侧，不产生新的通用修复机制；书不声称已含其readback成功率或独立因果证明。保127失败/9API排除、程序和内容联合改变/单种memory/同名参数不报错这些有限评价在本日必要，不为了加书重复“必须验证”。拟已有覆盖，尚待root实际对读。
- **20927 / AGENT-MEMORY proposed NC**：实际Ch77 277–286共同SDK不保证逐操作scope/真实recordID/删除合规，admitted可撤销并由canonical重建；893–907 consolidation是有支持集的materializedview，archive也受授权/保留期和删除义务约束，原样保存不豁免删除。这已承载本paper规则删除、canonical/derived/raw消费者必须分账的实际长期命题。本文runner给出显式删除而非学得intent、Mem0只eventID与不同消费者，不能授新一般自动删除机制；保rawfallback、非原子/旧snapshot与参数未撤回等未证限制及固定模拟任务成本，书不冒称已有LEDGER实现/覆盖其代码。拟已有覆盖，尚待root实际对读，不占写位。

## R49 defensive standards — 2NC/1 minimal threshold PRE proposed

- **21577 / AGENT-MCP NC**：实际Ch83 104–115同名tool的serveridentity/version，176–184用户/服务principal与app approval/effect，以及190–197 serveradmission-v-effecttime authorization。provider binding先于合法动作权限这份长期分层已有明确owner，不把names/schema/OAuth当全部认证。本文仅一个mocktask控制反证，signedmanifest等仍建议不授新的已证enforcement机制；拟NC保模型差异/clarification和有限率在报告，不称书已有其五client实验或metadata变体。
- **21259 / AGENT-MCP + AGENT-MEMORY NC**：实际Ch83 180–197 app/runtime enforcement、supplyadmission与业务授权，以及Ch77 10–37 storage保存不批准source/read/污染面。四框架protectedapp的有限对照，不比现有“同SDK/连接/日志非执行前监督；入目录身份≠每effect授权；派生状态≠可信事实”给出新一般机制。拟NC保actualaction与memoryfalseclaim两分母/固定版本，不声称现书已验此四配置或有全部guard实现。

**21520 / PLATFORM-EVALUATION-SYSTEM Ch66 PRE**：实际418–430排序/校准/固定放行完整逻辑。已有AUC非低FPR召回，但尚未把有限样本上“直接阈值的step计数”与“在ROC概率阈值坐标作线性插值”区别为可执行判定。只这一具名错误影响域采用，不添传播/安全操作。拟在424整个ROC/ECE定义段后、426“回答筛选应将…”前加：

> 固定阈值还须落回实际判定规则，而不从ROC图上读一个平滑数值：在同一有限评分集上逐项执行声明的`score >= threshold`，由真实标签分母直接构造混淆矩阵；这些经验率随阈值呈阶梯变化，在数值threshold轴线性插值通常不是该部署gate的TPR/FPR。[一项受限分类器复核](https://arxiv.org/html/2611.21520v1#S5.SS1)中，修正这份计数改变了全部21配置的至少一个工作点读数，却未改变排序AUC，且误差不一定朝更差方向。即使计数正确，按表面文本criterion得到的TPR也不能替下游行为或trustedpolicy授权作标签；少量校准集达标更不保新taskmix同FPR。应保存score/标签、阈值比较符、ties和完整合法/失败人口，另验实际目标、数据变化和使用gate的effect。全部重计、标注审查、合法控制与独立行为/授权回归均计费；条件或目标未闭时，保原分项、人工或显式拒绝，不由高AUC、插值低误报或未告警批准动作安全。<!-- source-family:SF-2026-ARXIV-2611-21520 -->

拟本人note：`SF-2026-ARXIV-2611-21520`，Daily11-18窗Nov17；exact-v1 §3/4/§5.1–5.3/Prop1完整短证明、§6–7必要，2+2+2=6，仅threshold实际计数-vROC坐标插值的具名纠错采用域深入；保误差可改善、AUC不变、proxy无jointbehaviorlabels、policy缺失条件、forcedexposure/noexternalexecution/有限cluster和全部费。不采传播变体或操纵配方；未核代码/复现，PRE/SAVE/POST以后到实际记录为准。主锚`S5.SS1`已实际核HTML存在。

没有占Ch66写锁；NC也待root实际源→owner独核。

## R45/R47 new standards first-three concrete NC proposals

只读当前原章，不占写锁、不把新论文配方冒既有。必要有限域已完成，分别复用R45/R47，不重全源。

- **19419 / TRAIN-PRETRAINING**：实际Ch28 811–851完整matrix/per-coordinate几何与训练trajectory = objective + parameterization + initialization + optimizerstate/rule + schedule + dataorder，以及成熟Adam仍合理/某对称性非更强泛化的边界。KL短程目标/init/recipe/选参/adapter改变正是上述接口必须重验的有限反例，不新增optimizer或一般“矩阵永远不好”结论。拟已有覆盖；四pair负结果/GB200trainer-time/不等调参预算留报告，不说书已有蒸馏实测数字。
- **20565 / INFER-TENSORRT-LLM + INFER-SPECULATIVE-DECODING**：实际Ch49 1724–1740完整量化轴/group/physical layout/metadata与capacity非throughput，Ch48 155–168算法法则/数值重放/任务质量三份合同、processor+KV回滚及低精度代理不授wall。K/V位宽偏好反转是量化粒度改变误差的局部验证，而sequential/batched/packed反侧更不能授新correctserving机制。拟已有覆盖，不说书已实现K4V4或它的精确keygroup，主文无需重复“target BF16不能自动签exact”；报告保实际batched失配、packed更慢/无peak降及geometry对照。
- **19499 / TRAIN-RLHF**：实际Ch31 1328–1345完整direction producer、probe读出/原输出头消费/实际注入/旁侧/IDvsOOD控制的资格链。wλ最佳probe不等最佳steer，以及跨model不同transfer的有限观察，不能提升一条family为普遍新controller；现章已经明确“前者candidate sensor，后两者才effect/sideeffect证据”，与本paper反例吻合。拟已有覆盖，不称书已有其ridge maps或59/60层数据；neutralKL非task损害、matchedtext gain缩/消与9/12inconclusive继续报告。

待root三条实际source→owner核准后才投NC；不由作者自签。

## R39 five bounded owner decisions — proposed 2NC/3 narrow PRE

无新锁/写；R39有限必要复用不重全文。以下去掉paper名仍成立，具体细节不是以主题映射造gap。

### 20071 NC proposal

实际Ch75 306–316准确state table/保留或移除旧reasoning/行动消费者分责与131–143 predicate状态/不把停止当正确；Ch66 330–340弱descriptor可漏差异、未拒绝不等相同、重复相关样本/功效条件已读。20071额外给有限100turn负结果与具体window-warmup失效，不改变已有“派生历史不获事实权、sensor须任务效度/功效”的机制；只报告该局部反证，不说书已有它的五detector或solver summary实现，拟NC。原summary同时改长度/纠正state、null小而不认证5%FA等保留报告，不能把一般原则当实测sensor已知有效。

### 19840 NC proposal

实际Ch31 177–190偏好资产的position/length/style/verbosity与disagreement合同、保持内容改长度/保持长度改质量的双反事实分责和下游回归完整段已读。新研究的同family judge短偏进入DPO，仍落既有“监督label的shortcut不得靠更短输出自签质量”；书不宣已有其SFT-anchor配方，也不采数值冲突的精确恢复长度。单模型中文negative/catch-trial错对象与短训练观察留报告；已有长期判断不需添一段同义限制，拟NC。

### 19913 MODEL-TOKENIZER Ch11 narrow PRE

实际Ch11 89–97 BPE merge/rank完整段、259–274概率子词表/合法subset及567–573 handoff；相邻Ch12开篇tokenID到表资产、Ch10边界已核。现有“subset非任意删词”的跨tokenizer概率投影不负责频率trim后中间merge可达性。拟在93完整固定merge rank段后、Unigram heading前：

> 缩小已部署词表时，保留常见最终token还不够：一个BPE token可能靠从未作为最终输出出现的中间piece合并而成，删掉父piece会让仍保留的行变成不可达孤儿。[受限词表裁剪研究](https://arxiv.org/html/2611.19913v1#S3)因此递归保留merge父节点，再重建规则、整数ID与输入/输出等全部token表的映射；这不同于只保证剩余单字符还能编码原文。应在真实重建后的新文本上测piece与span是否相同，而不只数原编码落入被删行的比例。Good–Turing频次与拟合的样本衰减可估同来源新文本的重切率，却不是分布无关概率证书，换域还需重新测；脚本白名单也须包含共享字符、byte/special及真实混合文字。输出head缩小后softmax重归一能降低BPC，不证明能力增加或生成无损；stored bytes减少也不等mmap后的全部驻留减少。文本制备、closure/重建、全部表资产迁移和新域/生成回归均计费；merge、ID、真实质量或净内存不合时保原词表/更保守保留集，不由低名义漏词率批准checkpoint兼容、任意文本无损或设备提速。<!-- source-family:SF-2026-ARXIV-2611-19913 -->

拟本人note：`SF-2026-ARXIV-2611-19913`，Daily11-18窗Nov17；exact-v1 §3/4/5.2–5.4/5.7–5.8/6必要，2+2+2=6，仅BPE父merge closure与真实重切消费者gap深入。保四BPE/22语言、Llama rebuild差异、估计非finite证书/域移1.7×、renormalization非能力、Belebele反退/低功效、stored≠resident与全费；未核package/真切weights/运行复现。PRE/SAVE/POST以后到实际记录为准。

### 19896 INFER-SPECULATIVE-DECODING Ch48 narrow PRE

实际Ch48 370–378 looped波前/full-depthcommit与下文493–495 absolute-position Gumbel/fresh target完整论点已读。既有波前让浅draft和深verify重叠，但未给在途readout多个深度都可提前纠错的依赖/失效次序。拟在2609.23033 marker后、下一“若同一网络本就支持AR…”前：

> 完整深度拥有commit权，并不要求错误草稿也一路跑到完整深度才丢弃。可在looped波前中加入多个中间readout检查：按深到浅处理组，首次不符就更正该位置并使自身和后继状态失效，停止本步后续admission；只有full-depth在已确认前缀上才真正提交。[LoopSkim的受限分支](https://arxiv.org/html/2611.19896v1#S3)把每个绝对位置的采样noise固定，带随机初态的模型还固定该位置的初态，使重选/重启改变提前计算而非最终目标；这份资格依赖精确算术、AR一致的状态与失效规则，不从共享seed取得BF16逐token同轨。中途检查可少浪费错误后继计算，却扩大在途position、读出与总loop工作；head还增加训练费，长context/大batch要重选配置。全部lookup、检查、KV/初态、预填充与capture及独立质量回归均计费；浮点状态、接受进度或净预算不合时保原波前/分阶段验证或普通AR，不由decode倍率与有限FP32同轨批准低精度lossless、能耗或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-19896 -->

拟本人note：`SF-2026-ARXIV-2611-19896`，Daily11-18窗Nov17；exact-v1 §3/4/Limitations/A4必要，2+2+2=6，仅中间depth纠错与固定位置noise/初态、fullcommit差额深入。保精确算术/BF16分轨、own-engine倍率比/同engine对照、timing对齐长度-vquality各EOS、总loopwork4.74–7.74×/prefillcapture/head费用；未核代码/运行复现，不采全服务/能耗保证。PRE/SAVE/POST以后到实际记录为准。

### 19871 PLATFORM-EVALUATION-SYSTEM Ch66 narrow PRE

实际Ch66 2618–2634题库producer/筛选祖先/证据action可得域及后续实体完整性论点已读：完整split保分母，但还须检查供agent观察的候选空间是否由gold反向构成。拟在2605.25997证据/action可完成性marker之后、下一“若任务要求穷尽一组实体…”前（仅新领域通用测量，不采用旧科学应用）：

> 可取得证据的空间还可能因知道gold而变得过于友好，而不只是漏掉完成所需资源。若每题先抽取包住答案路径的局部子图，候选数、hop距离和节点degree都成了标签相关的输入；应增加不读问题的结构对照，并在未由gold裁剪的可见域、相同调用预算及完整split上另验。[RISE的受限诊断](https://arxiv.org/html/2611.19871v1#A2.SS2)在特定WebQSP抽取图发现这种cue，不证明所有子图都有同一泄漏或学习policy只用了degree。全图后端也仍经实体绑定、语义ranking和row cap，只是撤去按答案抽图，不是全信息oracle；receipt中出现答案entity又不证明关系推理正确。构图/索引、候选过滤与全部调用、结构control及独立fullsplit回归均计费；gold影响、可见域或预算不能隔离时保原任务的限定结论、gold-free固定检索与Unknown，不由全split分母或图规模批准通用搜索能力、无泄漏和生产授权。<!-- source-family:SF-2026-ARXIV-2611-19871 -->

拟本人note：`SF-2026-ARXIV-2611-19871`，Daily11-18窗Nov17；exact-v1 §2/3.1/3.3/B2–B4/J必要，2+2+2=6，仅gold构图结构cue与真实可见域/预算差额深入。保degree baseline口径/单run、typedranking cap非全图oracle、SEC更多querytoken、officialtest定期validation与全部费；不采用variance=0即含KL全部gradient为0、unseen通用能力/安全或生产净速，未核artifact/运行复现。PRE/SAVE/POST以后到实际记录为准。主链接`A2.SS2`已实际核精确HTML id。

## R34 remaining six — first combined three concrete comparisons

R37 PRE后实际SAVE：20384 Ch49正文2706/note3860；20119 Ch21正文1147/note1318；20417 Ch66正文2551/note7707；20331 Ch17正文435、衔接437/note1166。四完整新增/本人notes及实际左右段已自读，保原肩；MARC价格容忍预声明、不授自动上线，LENS→FAL区分改算子/改读谁。四章+本日限定diffcheck0。等待root唯一actualPOST，不预投I；两NC已准可投，无其他Books写。

### Remaining three: 20174 NC / 20417 and 20331 PRE proposals

20174实际对读Ch66 1825–1838重建/解释预测/实际干预，770附近编译等价/原题grounding，以及Ch77 1301–1320经验/参数/外部状态、用户/base/adapter版本与回滚界。本文三访问合同具体观察应保留，但zero网络程序可执行不证明恢复原学习机制，有labeleddata/validation的repair不能冒无数据，cache程序改变consumer也不能冒权重冻结所以行为不变。这三份资格已有实际承载，不声称书已含TabPFN、cache编辑函数或20dataset数字。拟NC，尤其不凭“cache同主题”说已经覆盖算法，不把NoGradient扩成NoCost/NoData。

20417：Ch56 1574–1628已承载配置预测/可实现域/质量与成本/rollback，Ch66 2548完整winner's curse已含选后校正，但两者尚未给“证据界内risk可行≠值得commit最便宜点”的cost-tolerance与retain/replace/defer接口。拟唯一owner Ch66，在winner's curse binding结束marker之后、下一“当开发者可以反复适配现有LLM评委”之前加：

> 校正后的搜索仍应把“哪些候选有证据满足合约”与“这次是否承诺替换”分开。对冻结的模型路由菜单，先用独立audit判断answered错误率、coverage与成本等约束，再在预先声明的价格容忍范围内选择证据余量较足的候选，允许retain、replace或defer；[MARC的受限分支](https://arxiv.org/html/2611.20417v1#S3)不把最低点估成本当作自动上线理由。逐policy的bootstrap区间不能替任意选后菜单签有限同时保证，所给菜单校正也只在规则性、正coverage等条件下渐近成立；不以更多bootstrap消除分布漂移。应同时保存有无commit、条件失败与全部尝试，拒答按零serving费计算也不代表延期/人工和机会成本为零。菜单构建、audit重采样、较贵服务与独立上线回归均计费；统计、价格或人口支持失配时，保原已验路由、保守固定配置与显式延期，不由缓存outcome上的低失败或经验可行批准实时生产安全。<!-- source-family:SF-2026-ARXIV-2611-20417 -->

拟本人note全文：`SF-2026-ARXIV-2611-20417`，Daily11-18窗Nov17；exact-v1 §3–5/§6.1/§7必要，2+2+2=6，仅risk-admission与cost-tolerant commit/retain/defer具名差额深入。保P非finite选后/S条件渐近、19family中12MMLU/缓存split、条件commit成本未价defer、全部菜单和bootstrap费；不采无条件统计或生产SLO。未核代码/完整proof/运行复现，PRE/SAVE/POST以后到实际记录为准。

20331：实际Ch17 411–431完整DyT/Derf、symbolic替代/retrain、finalNorm与“外shape可连不等原函数”交接；没有把归一状态本身交给小MLP的row/global上下文条件。拟在“改变子层顺序与内部计算图”开篇“外部shape相同…”段之后、FAL分支之前加：

> 算子改图还可把一部分归一状态变成可训练的小网络，而不是只换逐元素函数。一个[受限LENS分支](https://arxiv.org/html/2611.20331v1#S2)用输入相关MLP产生广播scale/bias，并以行级状态与逐score小网络替代softmax；它重定义了模型计算，不保持原LayerNorm或概率归一函数。有效长度归一只能给该新映射的范围约束，不使行和等于一；预定最大行长度与causal mask还属于接口条件。已有checkpoint直接换入可崩溃，有限小模型从头训练或对齐恢复也不认证大模型、所有任务或原表示等价。把非GEMM路径映到矩阵core只是一条硬件设计动机，未测硬件就不能记面积/能耗或真实GPU提速。新增MLP、训练/对齐、mask/长度处理和原能力回归均计费；动态长度、质量或设备收益不合时，保成熟LayerNorm/RMSNorm与softmax，不由算子形状兼容或tiny-model收敛批准无损替换和通用执行收益。<!-- source-family:SF-2026-ARXIV-2611-20331 -->

拟本人note全文：`SF-2026-ARXIV-2611-20331`，Daily11-18窗Nov17；exact-v1 §2.2/2.3、§3.1/3.3、§4必要，2+1+2=5，仅learned normalization-state改变计算图的具名差额深入。保scaleclamp/biasfree、rowMLP固定maxlen/和非1、直接Pythia崩溃/域外反退、14–70M有限重训和未测hardware；不采大LLM等价/无损/GPU或芯片百分比，未核代码/硬件/复现。PRE/SAVE/POST以后到实际记录为准。

尚未占任何Books锁。只取已通过必要域，不新增全篇证明/版本义务。

### 20156 proposed NC / PLATFORM-EVALUATION-SYSTEM

实际读Ch66 2532起Harness Test Boundary与2550附近winner's curse完整段：明确冻结可见feedback/候选/预算，test不可见；另明确尝试序列、holdout reuse和stopping须保存，并以独立holdout、sequential correction或重新运行校正选择。本文固定池CP与受限制GnC反馈，是该已有“固定评价不自动授适应搜索”的具体实现，不改变这条长期资格；不声称书已有GnC算法、有限failure预算或本文utility界。标准5有限观察保报告，拟已有覆盖，不写Books；固定分布/停止和benign/malicious分母不能由通用“独立holdout”省略。

### 20384 proposed narrow I / INFER-TENSORRT-LLM

实际读Ch49 2699–2716离线重建/CafeQ/DualQuant及2739附近scale状态：已有matrix-pair rounding、row/column scale不等同同一行full Hessian跨group相互作用下integer move重求scale。拟在离线权重重建开篇source-family2608.11045之后、CafeQ之前新增一段（不改原两边）：

> 在固定group网格中，整数symbol与scale也不必各自只定一次：若用校准输入的完整行Hessian衡量输出误差，不同group的scale会经off-diagonal项耦合，单组换symbol就可能改变其它组的最佳scale。[JointQ的受限分支](https://arxiv.org/html/2611.20384v1#S3)因此交替做局部整数查询与联合scale重求；active group的线性解还依赖正定条件，局部查询只优化受影响group的best-response代理，不保证完整消元目标的全局最优。Damping/正则与原目标下降检查分别决定何时收候选，正则改变重建目标也不能替真实任务签字。格式兼容没有消除校准、FP64搜索和重试费；warm-start、调参与搜索共同变化又限制收益归因。全部Hessian采集、局部/联合求解、调参和独立质量/执行回归均计费；矩阵退化、搜索费用或净质量失配时，保原GPTQ/独立舍入、较高精度与已验产物，不从更低局部重建误差批准准确率、通用最优或服务加速。<!-- source-family:SF-2026-ARXIV-2611-20384 -->

拟本人note全文：`SF-2026-ARXIV-2611-20384`，Daily11-18窗Nov17；exact-v1 §3.1–3.3/3.6–3.9、§4 setup/4.2与Limits必要，2+1+2=5，仅integer/scale条件依赖具名差额深入。保fixed zero-point/signedscale、PD/damping/局部代理非全局、test调lambda与未隔离消融、offline FP64排calibration费用；不采task无损、已核kernel或E2E收益，未核代码/运行复现。PRE/SAVE/POST以后到实际记录为准。

### 20119 proposed narrow I / MODEL-MOE

实际读Ch21 1111–1148 Router-v-placement、prefill画像与TopK组合缓存，现有分支明确runtime不得改已验router。本文不是推翻此约束，而是增加一个需当新模型重新验收的分支：cache状态进入选择。拟在2507.06567 TopK缓存marker之后、固定显存副本/精度小节之前：

> 若缓存状态反过来影响expert选择，系统就跨过了“保持router、只优化执行”的边界：对驻留候选加偏好、再按原rank或驻留资格保留部分集合，会改变原模型计算；继续使用原logit给权重也不恢复原Top-K函数。[CECAR的受限分支](https://arxiv.org/html/2611.20119v1#S4)因此须将选择、裁剪、缓存与搬运一起作为新路径验收，而不能作为精确cache优化。保留条件仍可能留下uncached expert，不能推免SSD读取；频率/recency的学习器也引入训练人口与缓存大小依赖。全VRAM中模拟cache身份测质量，与受host页缓存约束的桌面SSD实测decode速度，是两份证据，不可拼成手机或同人口端到端收益。全部scorer训练/查询、selection/pruning、expert搬运和原模型质量/实际I/O回归均计费；语义漂移、batch或净质量不合时，保原router、按实际访问缓存与原dispatch，不由命中率或局部token速率批准无损和生产SLO。<!-- source-family:SF-2026-ARXIV-2611-20119 -->

拟本人note全文：`SF-2026-ARXIV-2611-20119`，Daily11-18窗Nov17；exact-v1 §4.2/4.3、§5.1–5.2、A2/F/L必要，2+2+2=6，仅cache进入model selection的具名差额深入。保rank-or-resident仍可能miss、权重文字未闭不补配方、virtual质量与5070Ti/SSD/host mlock吞吐两证、decode-only及全部预算，不采mobile或exact等价/普遍quality不退；未核代码/运行复现。PRE/SAVE/POST以后到实际记录为准。

## R30 five concrete owner decisions — 3NC + 2PRE proposed

### NC proposals, each actual compared

- 20608 Ch66：实际418–430排序/概率/放行三分责及3103–3119rubric formation/criterion/scorer/decision版本分层已读。该文swap去分数critique/重评分与去评价词证明version影响不只scalar，但正是既有measurementstate版本/阈值需独立校准的具体观察，未改变长期接口；拟NC，不说书有其20model ladder或prospective通过。
- 20441 Ch31：实际1328–1345完整directionproducer/probe-v-output/ACTOR及相关控制ID-v-OOD三轴。现有明确有害拒绝/无害误拒/知识保持不能相互认证，同方向有旁侧conflict，恰容该三perspective slot对照；拟NC保报告新观察，不声称书已有三轴direction解耦/共同唯一circuit，更不写绕控向量/设置。
- 20415 Ch12：实际288–325完整causal hashlookup/gatedresidual/碰撞/搬运及Engram已读；已有“新表须训练该接口、门控不能保证无关信号全抑、下游质量另验”。增量jointtraining不是新查表或新gate，有限single0.6B/test选择配方与loaded-v-unload结果不改变上述接口；拟NC，不把旧文说成必须从零jointpretrain、不声称已有最佳LR配置，报告保loadedgeneral反退与unload非知识唯一位置。

### 20635 TRAIN-PRETRAINING Ch28 proposed narrow increment

实际728–744零阶成对forward、ZO-Curv/ZO-FC与PAZO低维先验/子空间遗漏完整局部已读。已有公开gradient先验不等用preference两响应的activation差造basis并让momentum随坐标换代。拟在730完整零阶费用/FO默认段后、732Forward-only估二阶分支前：

> 零阶查询的方向还可以由当前目标相关的activation提出，而不总在全部参数轴上均匀扰动。[一条受限偏好优化分支](https://arxiv.org/html/2611.20635v1#S2)以chosen与rejected响应的层输入差构建低秩basis，只在线性层这份支集中采样；momentum保存为低秩系数，basis刷新时先将旧系数投到新坐标。它把目标几何与持久optimizer状态接起来，不证明差分basis含完整DPO梯度，丢弃方向也不能靠旧momentum补回。提basis的activation须先读再释放，每步一轮提取加两轮扰动forward，BF16损失差还受扰动尺度影响；省反传内存不等更快或更少总费。单1.5B/一偏好集与模型judge近均衡不是和一阶等效；全部basis/poweriteration、坐标投影、参数恢复与独立质量回归均费。子空间、数值或净质量失配时，保各向同性零阶、较简单adapter或可用的一阶DPO，不由低rank和少activation批准无偏更新与普遍训练加速。<!-- source-family:SF-2026-ARXIV-2611-20635 -->

### 20549 INFER-TENSORRT-LLM Ch49 proposed narrow increment

实际1013–1033两稀疏地址合同/质量-v-runtime交接，1075–1092动态support/稀疏残差两路及数值/搬运费用完整局部已读。尚未承载SiLU gate重心化后的densecorrection与逐token RMSdependent fusion，不能拿任意SparseResidual当已覆盖。拟在1028“这先确定了两种稀疏性...”段后、1030静态pattern段前：

> 对不天然为零的SiLU门控FFN，稀疏support也可先在平移后的坐标选择，再用另一条dense项纠正未裁剪的代数。[RoShift的受限分支](https://arxiv.org/html/2611.20549v1#S3)将gate减去离线median，把补偿延后到FFN末端；Up输出只算被保留通道，Down消费同一support，校正项本身不稀疏。逐层rotation又引入basis交接，两份矩阵可以共同预烘，但RMS仍依当前token，只能按calibration代表值近似融合，超容差回到实际值的分开计算。故shift恒等不能替稀疏/近似误差签字，选择、离线矩阵与实际RMS/fallback须一同绑定。多代表矩阵以额外VRAM换少fallback，双stream也仍等输出汇合；有限FP16/batch1对照用teacherforced同token并排prefill，不能把decode倍率叫全服务收益。校准/rotation搜索、全部dense补偿/索引和逐任务质量回归均费；驻留、误差或净费用不合时，保原dense FFN、较保守稀疏与显式校正，不由高MAC稀疏率批准无损或生产SLO。<!-- source-family:SF-2026-ARXIV-2611-20549 -->

两拟写owner各只本人note，待root精确PRE/冲突确认，不先写。三NC同样待独核，非作者自结。

## R26 remaining-two concrete PRE — completes one five-item Books batch

与下方R25三NC一并审，不提前投影；两项标准5必要已通过，只采用以下具名域，不全文。

### 21211 TRAIN-SFT Ch29

实际读2082–2107“Demonstration事实目标”完整知识/外证/Unknown分层与后续证据链边界，也读1912–1927 recall/生成分责。既有fullanswer-v-refusal未承载把可稳定表达的较粗层级作为中间监督选项。拟在2097 source-family2608-30987 marker后、2099受控证据链段前：

> 知识不足也不只有“完整细答”和“拒答”两个监督出口。对有可核层级的事实，可按当前base的多次生成一致性或给定候选的识别表现，选择较粗但仍有用的回答层级，再训练模型按支持程度表达；[一组受限粒度适配](https://arxiv.org/html/2611.21211v1#S3)据此增加中间选项，不把更细永远当更好。共识可稳定地错，识别提供的gold不证明能自行生成，地理层级补全还引入外部知识，不能称纯粹恢复原参数事实。验收须同时看正确性、信息量与拒答，且把超过参考精度的不可验证细节、parser失败及真实错误分开；单纯粗化可涨accuracy却丢效用。单seed英语任务中有模型偏好反退，first-sentence judge也不保证后文保真。全部采样/候选核验、层级/改写、训练及独立事实回归均费；层级、支持或效用不合时，保verified-answer/refusal SFT、可信检索和澄清，不以更短或一致答案认证模型真实知识边界。<!-- source-family:SF-2026-ARXIV-2611-21211 -->

### 20818 PLATFORM-EVALUATION-SYSTEM Ch66

实际读2808–2826监督可识别性/有限iid统一评价与函数类尾部限制完整局部。一般复杂度限制已在，但尚缺judge有限description certificate如何同时计适配误差和重构metadata并允许同样本选hypothesis。拟在2818 bounded/finitecomplexity段与2604-05324 marker后、2820tail minimax段前：

> 若部署judge来自可显式编码的有限候选类，还可用样本无关的固定base与重构decoder定义先验，把量化adapter、scale、seed和配置选择全部计入description，再以同分布有界loss的经验风险与复杂度项给出[受限PAC-Bayes证书](https://arxiv.org/html/2611.20818v1#S4)。这允许用同一标注样本训练和选取已计编码的judge，不是省掉标注、重构规则或独立任务检查。描述更短不必证书更紧：低位误差会增加经验risk，scale等metadata在极小adapter中又可能主导长度；跨层共scale只在这份重构与质量预算内成立。风险只相对固定generator、decoding/systemprompt和prompt分布及标签taxonomy，混合generator的平均证书不能授单member，更不认证整个agent安全。全部适配/SVD、量化/编码、风险重算及新域回归均费；prior独立性、编码或分布支持失配时，保独立heldout/较宽适配与Unknown，不由非空统计界批准逐请求正确、任意shift或免人工安全放行。<!-- source-family:SF-2026-ARXIV-2611-20818 -->

当前行号作导航，实际SAVE再核原段；每owner仅本人note，未授两窄锁前不写。

## R25 first-three concrete comparisons — NC proposals, not forced closure

- 21235：实际读Ch66 4372–4382两轴source支持/worldtruth、整合多文档每片为真仍不足结论、scope/冲突/反侧和Unknown，以及required information→supportingchunks与reader组合分责。本文singleclaim GM其实anygrounds标签检查、神经label可错与warning+uncertain联合结果，不提供比现有“组合关系需证据、引用票非独立支持”更强的长期机制。拟具体已有覆盖，报告保48supported多步控制/atomic偏重与jointpremises缺口；不声称书已实现GM或单post criterion可替合法多跳。
- 21449：实际读Ch66 770–778编译合法/双向等价/原题grounding三消费者、1825–1838重建/解释预测/任务干预各验与blackbox规则不代表恢复内电路。本文decompile已测行为同≠学会通用表示，读inputlayer布局≠审得实际行为，正是这些资格分离在小网络的观察。拟已有覆盖，不称书含weightprogramming、所有smallnet等程序或其审计数字；异常pair识别不授模型安全，更不制造自动编辑权重分支。
- 21529：实际读Ch66 4943–4953确定性verifier只证明所编码spec、typedchecks无错不等规范完整，5384–5403reference/可部署monitor与rewardrevision分权，6674–6685评分需匹配真实utility；另实际Ch31的可信最终verifier乘辅助分仍非正确性字典序最优（388段）。本实验精确性把rewardshape/学生迁移失败隔离得更清楚，但没有给新的可执行通用训练机制。拟已有覆盖，报告独立保same148三seed、OOD充分≠minimal和正确reward下held未改善，书不声称已有该枚举oracle或无噪声verifier就无hacking；若root认为现owner还缺“verifier精确与student跨policy分责”的具体一条，请只指出该差额，不默认扩阅读或整合。

以上均不请求写Books或本人notes，等具体源→owner独核，不以相同主题自动NC。原18有效层不重。

## R20 three standard-to-Books comparisons, awaiting independent decision

### 21539 proposed existing coverage

实际读Ch23 4809–4829完整写入→保留→可读→使用→表达链、matched位置幅度干预/原正确样本回归、dual write/read circuit、组件开放更新和有限repair反侧。21539的probe-v-output、mass-preserving/random/matchedheads与QK/Value/all-layer对照，正落该链的诊断义务，未改变现有因果资格；D强于target、necessity未过和InternVL collateral退步也支持已有“probe不授权自动修复”。拟NC保报告局部结果，不声称书已有其head集合或0.02%适配配方，不为head命名补重复段。

### 21384 proposed Ch66 risk-calibration narrow branch

实际读Ch66“不确定性必须绑定覆盖假设”完整局部至conformal-style interval和分组校准；已有边际/组条件不互授，但未解释在同校准集选非单调风险阈值会破坏从经验可行到总体的迁移，也没有anchor reserve用于抵消选择不稳。拟在当前conformal-style interval段后、预测集合按样本难度分箱段前（旧3854后）加：

> 对选择性回答，拒答更多也不保证条件错误率随阈值单调；在校准集扫描后挑出经验可行点，更不能把固定阈值的保证直接交给被选阈值。一个[受限锚定分支](https://arxiv.org/html/2611.21384v1#S3)先独立认证safe anchor的总体余量，再只在有限rank窗口扩展，以该余量补偿选择不稳定性。候选grid/anchor认证、最终校准和测试须分开，失败与全拒留在分母；全拒时条件错误率未定义。高概率只在上游认证随机性上，结论仍平均最终校准和fresh test，不是每个选定阈值或pass条件下的保证；上游失败合并后仍有随retention放大的slack。小余量会使窗口不可用，较简单独立检验也可保留更多样本，不能把局部扩展称全域最优。全部标签、排序/窗口搜索和新域验证均费；iid、score或余量资格失配时，保固定已验阈值、独立校准/人工或abstain，不由经验risk过线签发生产安全。<!-- source-family:SF-2026-ARXIV-2611-21384 -->

### 20759 proposed AGENT-MEMORY / Ch77 branch

按ROADMAP owner是Ch77不是Ch81。实际读1301–1320完整experience distillation与checkpoint来源/删除边界及邻接。现有teacher→student要更新student参数；CLAM差额是已训练hypernetwork在每用户追加时只前向构建adapter，与episodic原文同时供同一回答，不等永久pretrain或逐用户testtime训练。拟在1309 source marker后、1311删除/unlearning段前：

> 参数化记忆也可由预先训练的生成器构建，而不在每条用户轨迹上重新反传。[CLAM的受限分支](https://arxiv.org/html/2611.20759v1#S3)用冻结底座读取每个session，将hidden压进固定carried workspace，由gate在session边界更新，再解码成该用户的低秩adapter；当前query另从episodic原文取细节，两通道共同生成。固定大小不意味着能无损保存任意多事实，追加成本仍含新session编码；无生成调用/梯度不等零构建费用，hypernetwork更须为每个base训练。其有限英语问答中，两路控制支持互补，但oracle evidence下有模型不再受益，拒答类又被排除，不能授普遍矛盾解决、私有隔离或删除保证。部署须另绑定base/adapter/user版本、原文来源及载入/撤销边界；这是采用要求，不冒充论文已验并发协议。全部teacher与hypernetwork训练、history读写、检索/adapter载入和任务回归均费；容量、来源或净质量失配时，保显式原文检索、短期context与受审静态记忆，不由固定rank或省反传批准持久真值和全生命周期省费。<!-- source-family:SF-2026-ARXIV-2611-20759 -->

拟写两owner只本人notes。未授窄位前不写，不扩全文/附录或所有理论证明；Ch23仅NC不占写。

## R16 two bounded evaluation comparisons — no write yet

实际对读Ch66 2638–2664训练provenance/行为memory/runtime leak与WorldReasoner、LLMLagBench完整局部；以及1803–1824显式贡献路径/轨迹解释及前后交接。不是仅凭同属evaluation就说覆盖。

### 21554 temporal audit, proposed one paragraph

现有阴性正控/时间cutoff与未知曝光已清楚，但没解释同题无记忆模型也有年代prior、因此chance非记忆基线。拟在2659 WorldReasoner marker后、2661 LLMLagBench前插：

> 时间探针还须有能利用日期先验、却不能见到结局的同题参照，不能把chance直接当“无记忆”。可用同family不同训练截点的checkpoint，对同一dated题构造严格gate与更晚截点ladder；[一组受限时间污染审计](https://arxiv.org/html/2611.21554v1#S2)中，无未来记忆的模型也能依年代先验超过chance。探针显示能读出未来，不代表实际任务用了未来；任务差异未显著也可能只是sample太小，须另报最小可检效应和关键时期留一敏感性。较大现代模型与小gate模型还混入容量和训练量，span命中只是语料曝光代理，不自动给完整文档membership。截点/gate、同题交集、calibration与全部对照均计费；参照、功效或时间支持不合时，保直接provenance、真正前瞻与Unknown，不由零premium或较高MIA分签发无污染或真实使用。<!-- source-family:SF-2026-ARXIV-2611-21554 -->

### 21545 recourse audit, proposed one paragraph

现有1803路径真实参与≠完整解释、轨迹对照≠全因果已覆盖基础；新差额有限外部规则里“引用一条真实拒绝原因≠建议能改变执行结果”，需要独立outcome oracle而非rationale correctness。拟在1805本小节引入段后、1807Residualized分支前：

> 对由外部规则决定的拒绝，解释也应分别验“所引原因真实”“这些可改字段是否存在能改变结果的取值”和“按建议的具体值执行后是否达成授权结果”。多个独立阻断条件并存时，说对其中一条仍可能没有可用修正；[有限离散规则上的受限审计](https://arxiv.org/html/2611.21545v1#S3)因此把引用集合的可能性与实际执行结果分开。前者是乐观上界，不是工作建议；列出更多事实能抬高它，也可能牺牲精确性。标签提取仍经模型且只有单人子样本核验，具体改值pass未人工核，故不由oracle规则准确追认自然语言提取完全正确。规则建模、所有生成/提取和实际状态检查均费；授权、规则覆盖或字段语义不足时，保原拒绝、可信说明与人工升级，不以judge称理由正确批准动作，更不将简化研究port当现实政策或规避控制建议。<!-- source-family:SF-2026-ARXIV-2611-21545 -->

两项标准5余面R16通过后不扩全文/版本；每章仅本人两条notes，当前未授Ch66窄锁，待root PRE及冲突协调。

## Nov20 second comparison batch — awaiting independent PRE

## Nov20 remaining three system comparisons — awaiting PRE, no write hold

前三项R15实际POST已通过并释放Ch17/21/56；21165 R14具体NC已通过。以下仅正文拟稿与具体差额。Ch49他日held，不抢写；root可先评PRE、后协调窄位。

### CertiSum / INFER-TENSORRT-LLM / Ch49

实际读2312–2335完整“容差、逐位确定性与依赖隔离”。现有2幂epilogue需固定数值/engine选择；本条独特差额是受证书约束的FP32整数格精确累加，允许reduction order变化，不能说现有已覆盖所有次序无关。拟在2324对应纠错研究段后、2326“单个kernel逐位一致”前：

> 有时也能让归约顺序继续变化，而先证明所有partial都精确落在同一数值格上。将量化后MXFP4乘积写成共同2幂单位乘整数，若指数guard与所有绝对乘积和的保守界落在FP32连续整数范围内，则任意reduction树都可精确累加；[CertiSum的受限构造](https://arxiv.org/html/2611.21584v1#S3)先以row/block统计签发充分证书，失败项改走chunk、更宽或整数修复。失败不是实际错误证明，通过也只针对量化后操作数，不恢复未量化真值。跨分片仍要固定全tensor量化块坐标，使partial精确保持到最终merge；Attention归一、高精度余部及其他算子/随机/optimizer状态须另行绑定，不能只换GEMM就宣称整训练不变。作者有限200步的跨设备/拓扑hash一致不是长期time-to-quality证明，同格式非exact twin的额外开销和小TP慢于BF16也须保留。证书统计、repair、尺度与全路径验证均费；范围、格式或预算不合时，保固定顺序、较宽累加与原容差路径，不以可复现批准数值正确或免费跨硬件训练。<!-- source-family:SF-2026-ARXIV-2611-21584 -->

### NVFP4-MLA / INFER-TENSORRT-LLM / Ch49

实际读2362–2392完整scale链：现有SnapMLA需将token-scale乘P再量化；affine-folding已有两归约轴分责，却未给共享latent同时支持两个BMM的二维块布局。拟在SnapMLA marker后、2374“概率与KV低比特消费”小节前：

> 共享latent也可为两个归约方向共同安排scale，而不每次把token尺度折进probability再量化。QK沿channel归约，PV沿token归约；[NVFP4-MLA的受限分支](https://arxiv.org/html/2611.18972v1#S3)让NoPE latent的16×16块共享scale，使两个BMM消费同一缓存布局，RoPE仅用于QK则可另用1×16粒度与残差表示。Q/P仍在线量化、累加与softmax归一仍保高精度，不是整个Attention都变FP4。未满块tail用BF16 ring，推测写入前保snapshot、拒绝后restore，完成页才immutable；较少bit不自动保证拒绝token不污染后续状态。有限模型有逐任务反退，kernel峰值与prefix容量临界点的TTFT改善不能合成固定负载E2E倍率；混合模型中未量化recurrent state更不能计入同一cache压缩率。布局、scale、在线量化、tail/回滚及独立质量与完整服务回归均计费；格式、状态或净预算不合时，保原FP8/BF16 MLA与已验cache，不由平均分接近或单核加速批准无损与通用SLO。<!-- source-family:SF-2026-ARXIV-2611-18972 -->

### SURMA / TRAIN-DISTRIBUTED-TRAINING / Ch36

实际读232–264协议五层、GPU发起/visibility分责、ByteExpress逐QP credit和MailRail共享额度。新差额是GPU片上SQ共享后有意取消同connection事务完成顺序，必须重建消费资格，不是简单增加queue。拟在246当前device-initiated作用域/费用段后、248“AllReduce很慢”例前：

> 发送队列也可由GPU片上共享，而不按SM、应用和目的地复制；credit先授真实slot，producer写完完整WQE才交给NIC。[SURMA的受限协议](https://arxiv.org/html/2611.21274v1#S3)再以共享connection交错不同transaction的packet，因而不再保同connection事务依次完成。一次write-with-atomic只能保证自己的数据先于flag；若多path并行，须在各path FIFO等前提下汇总尾标记，并继续等目的端memory commit，不能把packet到达当可消费。slot、producer提交顺序、path与visibility都成为新合同，不可当无需修改的RNIC替换。FPGA直连原型中的SM/HBM为模拟，GPU端吞吐按原型率缩放并结合真实模型trace估算，不是新NIC装入GPU后的生产实测；无drop/switch省略的可靠性与大消息反退也须保留。共享仲裁、credit、标记与同步均费；ordering、可靠性或净收益不合时，保原有序connection、host/NIC路径与显式完成，不由较少queue或面积估计批准端到端加速与故障保证。<!-- source-family:SF-2026-ARXIV-2611-21274 -->

每章只补本人对应source的Review note，不改他日notes。以上均标准6必要，不再为凑Books默认扩全文/新版本；精确方法锚点待保存前再核。

R13已通过上批四项实际POST，Ch24/25/78释放。以下仅作者比较与拟稿，尚不写入Books。

### MBT / MODEL-TRANSFORMER-LAYER / Ch17

实际读728–756完整Parallel Tracks与ParaFormer及前后交接。现有独立track周期fusion和共初始输入聚合不等同同深度跨branch共享KV bank；这是具体差额。root确认Ch17已空闲，但未占写锁。拟在ParaFormer marker后、758跳层小节前加一段：

> 完整block分支还可以共享同深度的记忆，而不只在末端融合hidden。[一条受限Multi-Branch分支](https://arxiv.org/html/2611.19800v1#S2)先由prelude给各支共同入口，各支独立堆叠，再经逐支归一化、concat和projection交给coda；Joint-KV则在每个对应深度拼接各支的pre-attention输入，形成共同K/V，各支仍有自己的query。这份共享必须随架构训练，不是将现有独立cache事后拼起来；将branch轴折进query-head可少重复读同一bank，却要等待该深度共享状态就绪，跨卡还增加逐深度collective，不能继承周期tracks的少同步承诺。所测小MoE单seed、4K训练context只支持有限等预算结构对照；4K外的长context推理只测速度，特定decode吞吐峰值也不是含prefill的E2E或质量证明。分支、融合、同步与完整cache驻留均计费；跨分支通信、质量或净收益不合时，保留普通顺序stack、独立cache或已验证的周期融合，不由更多并行路径签发多卡普遍加速。<!-- source-family:SF-2026-ARXIV-2611-19800 -->

### Stint / INFER-SCHEDULING / Ch56

实际读Iteration Scheduling 310–357、SuperInfer轮转与copy边界，以及后续抢占语义。现有aging/恢复成本已有；尚未解释“重算恢复不应重置fresh progress资格，否则反复恢复再抢占”的具体反馈。拟在351抢占语义首段后、353受限单server理论前一段：

> 恢复本身也不能被算成新的服务进度：若刚换回或重算的长请求立即再次成为抢占对象，调度器可能不断支付恢复费而没有输出。可在restore开始前给予短期保护，直到实际生成声明数量的新tokens才释放，并另用age把久等请求变为eligible；[Stint的受限实现](https://arxiv.org/html/2611.20106v1#S5)以此把恢复工作与fresh progress分开。Age门限不是等待上界，保护又会推迟其他请求；host snapshot碎片、有限scatter段数和剩长预测都会改变实际可恢复集合与费用。有限BF16长推理重放中，最坏停顿降低同时median gap、TTFT和pooled tail ITL可变坏，固定输出重放也不检验生成质量；不能把单一最大间隔改善当全人口公平或硬TBT保证。预测训练、host backing、搬移和全部恢复均计费；短输出、无抢占、状态或尾部取舍不合时，保简单FCFS、recompute或原已验offload，不把reload完成当服务已交付。<!-- source-family:SF-2026-ARXIV-2611-20106 -->

### Olmo-core LBL / MODEL-MOE / Ch21

实际读115–141完整基础公式和598–634全局/局部负载分责。原文已说proxy非每batch保证，但没有标量甚至可低于均匀值的代数反例，这会具体收紧读者如何解释仪表盘。仅拟该具名反证，不把全部系统优化散写多owner。在137 auxiliary proxy段之后、139交接前一段：

> 这项代理的数值降低甚至不意味着更靠近均匀：令均匀向量为u，同一归一人口下有`E f·q = 1 + E(f−u)·(q−u)`，右侧是有符号交叉项，不是距离。两expert六token中，两份概率为(1,0)、四份为(.4,.6)，便有f=(1/3,2/3)、q=(.6,.4)，loss为14/15，小于均匀时的1。[Olmo-core中的受限反证](https://arxiv.org/html/2611.18956v1#S10.SS7)因此要求把hard requested、实际kept/drop、rank压力与soft mass另列，而不是只看辅助标量。这个构造不证明任意共享linear router都能达到该状态，也不否认stop-gradient count下soft路径仍能提供均衡梯度；单checkpoint改变系数的反向结果更不能授通用最优系数。统计与controller校准都有费用，任务质量或局部负载不合时，保留辅助约束/较简单控制并独立测真实dispatch，不以更低loss批准均衡或吞吐。<!-- source-family:SF-2026-ARXIV-2611-18956 -->

### A Matter of Stages / existing coverage proposal, not write

Ch55 480–482实际已解释Encode microbatch等待、E/P共驻、Decode专池、SM份额不隔离HBM以及小throughput变化仍可恶化TTFT；Ch56 1800–1814完整power段已解释阶段功率预算、低频非最低能、profiling/queue/控制费与固定频率回退。21165的固定memory-clock/core-only扫描及LLaVA decode queue TPOT反退是同一约束的有限新观察，4probe只在已测grid且zero-feasible场景漏解，不改变上述机制，拟已有覆盖而非新增算法段。报告保18配置/3重复/board-energy计量、drain和success分母以及zero域失败，不声称书已含该4probe配方。请root具体源→owner审阅，未批准前不投影NC。

以上三拟写owner每章仅补一条本人Review note，精确v1必要域、反侧/未复现，不写预支POST。SURMA/CertiSum/NVFP4-MLA仍具体比较中，无本批决定；Ch49他日held，未请求写。

已读ROADMAP/PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE/相关最新checkpoint、现有owner局部及相邻交接。root R3/R4已通过七项必要证据。以下是尚未写书的PRE请求，非整合完成或写后证据。任何实际修改等待root协调ownership。

## 具体已有覆盖，无需写入

- ParGLU：`MODEL-FFN` Ch16“GLU与SwiGLU为什么多一条分支”及“参数量与FLOPs”已明确三投影有额外预算、等主矩阵预算gated宽度约普通2/3，并说明activation不能脱模型称始终更好。本文在小MoE里的部分门控实验增加局部验证，不改变这项解释；本日报保留3seed与30M反退，不为新分支名追加一段。Books决定拟**已有覆盖**，不是说正文已有ParGLU配方或全部实验。
- Novelty audit：`PLATFORM-EVALUATION-SYSTEM` Ch66“第一个不变量”完整subject绑定、“替换Baseline会改变被检验的因果命题”与“数值可复算不等于复现同一实验”已承载组件归因不能由多因素整系统分数/代码行数代签的解释。新审计的全LLM coding/无human audit只给局部观察，拟**已有覆盖**；不把19/73变长期行业统计，也不补虚构独立人审。

## Ch24 两个互相衔接的窄增量

Owner `MULTIMODAL-GENERATIVE-PARADIGMS`。已对读masked generation的训练/位置/值/commit分责、Self-revision及BlockDiffusion相邻内容，保留原有依赖导致并行误差的例子，不以新反证删掉它。

### A 20693 插在masked generation“这里的更稳...”段后

拟新增正文：

> 位置顺序与每步提交数量还应分别改变，不能把所有wide-window退化归给“同时生成太多”。对同一模型、prompt与阈值，可交叉比较单点/多点和任意confidence位置/最前端连续位置；[一组受限DLM对照](https://arxiv.org/html/2611.20693v1#S5)中，GSM8K损失主要随提前越过左侧未定上下文而变，减少到每步一个token并未自动恢复。Fallback尤其要独立标记：没有位置过门时强制挑选最自信项，只证明推进；若它提前锁定EOS，还会把之后的回答空间截短。只让EOS在frontier提交可修好部分模型，却不能代替所有内容位置的顺序控制。这个反证限于不回改commit、至多8B且左到右自然的任务，wide窗口又多超训练block；故障起点按结果后选和两模型单步重放不授普遍因果。每轮整窗口计算、批大小与完整质量都要验，不能把近似相同tokens/forward写成等墙钟或所有任务都应左到右。<!-- source-family:SF-2026-ARXIV-2611-20693 -->

### B 19127 插在Self-revision“跨层表示已做真正leave-one-out...”两段后

拟新增正文：

> 若希望一次前向重新预测全部已见位置，还可[改变模型的依赖图](https://arxiv.org/html/2611.19127v1#S3)，而不只在当前Attention行删掉自己：一条左到右流保留左上下文，一条右到左流保留右上下文，独立output流在位置i只读取左侧小于i与右侧大于i的表示；output从MASK开始且不能把自身内容写回方向流，才使多层组合后的预测仍不依赖输入x_i。逐层合并两侧、共享投影，并把merge重排为sliding-window Attention，可用常规FlashAttention实现。这份结构资格允许visible token也作为真实预测目标，再通过边际化mask指示得到all-position监督；它不是普通双向模型直接加全位置loss就不会复制的证明。
>
> 代价是额外的方向流与merge：受限小模型中每次前向约2.24倍FLOPs，OWT长序列likelihood仍弱于普通MDM；生成收益又依赖修订sampler，无修订和某些贪心修订都可更差。256相对2048次求值的差额不能说成8倍墙钟，作者算入单pass后只对应约3.5倍推理FLOPs。留一条件也不自动提供彼此相容的joint或任意Gibbs式更新的精确stationary保证。需要更低单轮成本、长序列质量或模型兼容性时，普通MDM、保守重掩码与AR仍合理；转换checkpoint还要付额外训练费用。<!-- source-family:SF-2026-ARXIV-2611-19127 -->

## Ch25 19822

Owner `MULTIMODAL-WORLD-MODELS`，拟在“Next-observation generation”第一段（correlation不等action cause）后、现有scenegraph分支前插：

> 验收状态读取也不能只逐个视频判断“物理上看起来合理”。可在同一场景和相机下，只微调一个决定结果的量，构造位于临界点两侧的初始帧；除要求预测结果跨边界翻转，还要加入同侧等大扰动与密集sweep，分别检查选择性和边界定位。这样能区分模型没看见关键状态、对任何像素变化都敏感，以及只是把边界估偏。[一组single-frame、mostly-rigid阈值任务](https://arxiv.org/html/2611.19822v1#S3)中，视频模型常给两侧同一未来，而同帧测量agent较好；但agent有约十分钟与大量工具预算，不是同成本替代证明。真实分支300帧中241为反事实编辑/合成，双judge读出的600视频人标子样本吻合也只有79%；25%只是一对独立二元猜测均正确的基线，不是一般chance下界。这些控制不授所有复杂动力学失败的结论。构造/测量、所有rollout和独立结果读出都有费；真实状态、judge或预算未核时，保留显式测量/可信simulator、短预测和真实观察，不以视觉逼真或单条plausibility分签发因果状态。<!-- source-family:SF-2026-ARXIV-2611-19822 -->

## Ch78 20595

Owner `AGENT-TOOL-CALLING`，已对读77/79开篇交接，拟在outcome monitor“检测到violation也不等于存在可恢复路径”后、layering代价段前插：

> Non-binding monitor只提供证据，不代表执行器必须把已被确定性检查否定的值继续交给模型。对具备稳定二值filter语义的计数API，可额外查询条件与否定条件的分区和，或核对list条件、重复与公开参数；[同样检查的受限对照](https://arxiv.org/html/2611.20595v1#S5.SS2)中，只发warning时模型仍可能引用问题值。Harness可在重复检查仍失败后withhold该值，并只接纳通过相应检查的数值；learned contract存在误报时则不能沿用同等强制资格。这是在结果admission处阻断事实提交，不是monitor取得动作授权或自主修复权。未知/缺失值、查询期间总量变化与一直自洽地撒谎的API都会破坏或躲过这份检验；发现异常也可能只能回答Unknown。受限计数对照的错误下降主要来自拒答，额外API查询可约翻倍时延，暂时性错误还可能更适合重试或人工升级，故须同时验coverage、clean harm、最终任务和完整成本，不把HTTP200、同模型judge或无额外模型调用当语义正确/零费用。<!-- source-family:SF-2026-ARXIV-2611-20595 -->

## Ch17 19800 尚不请求实际窄写

root已说明Ch17由Nov19 held。作者已读当前17开篇/基础层与分支导航，完整stack branching/同深Joint-KV不由MultiHead/GQA或既有residual路径完全覆盖，拟在持有释放后具体定位替代分支；当前不抢写/不提前整合。以上四owner拟改正文均须链接精确源并补自己的Review notes（仅来源与边界，不复制过程收据），root源→owner PRE通过再写，写后另独立检查。

## Nov20 current narrow PRE request

本次正文仅以下四个插入单元，保留所有原段，不重排其他日期内容；行号只是当前定位，实际写前再核锚点。Ch24最近他日改动使旧行号整体移位，不能按旧2420/3440盲写。

- A 20693：Ch24当前2464整段“这里的‘更稳’...”后，2466“Masked解码的搜索...”前；新增上述单段。
- B 19127：Ch24当前3486“对固定query...跨层表示已做真正leave-one-out...”整段后、3488“普通masked diffusion...”前；新增上述两段。
- C 19822：Ch25当前73“它让模型学习temporal regularity...”后、75对象支持分支前；新增上述单段，仍在Next-observation owner不移到Ch66。
- D 20595：Ch78当前953“检测到violation也不等存在可恢复路径”后、955“这种layering...”前；新增上述单段，保原monitor与shadow authorization分责。

每owner只在既有Review notes末尾新增自己的来源说明：`SF-2026-ARXIV-2611-ID`、精确v1和上述必要证据范围、标准6/受具名gap定点深入、有限模型/评价/成本反侧、未核artifact/复现；不写拟通过的POST或日级状态。当前请求root核精确稿与锚点后授这四单元及本人notes窄锁，未授权前不实际写书。其余owner（含Ch49）未占写位。
