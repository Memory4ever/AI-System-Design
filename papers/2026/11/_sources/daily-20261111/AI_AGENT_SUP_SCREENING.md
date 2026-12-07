# AI/Agent及含糊应用线索的有界补检

相关/含糊标题按主线问题选取，并回查部分CL边缘题名，避免按医学/小模型/负面标签漏排。55完整题摘原件AI_AGENT_SUP_AB.json，分批门；未列仍普通工作，不默认保留。不是该分类全目录队列。Y待日期/notice/评分和必要证据；N贡献前关闭，非无学术价值。

| ID | 门 | 具体判断 |
| --- | --- | --- |
| 2611.11897 | N | ShopMind重建消费者belief/intention用于电商个性化/CTR，是人类消费行为模拟，非当前worldmodel环境动力学或可执行agent的新机制；不能因worldmodel名称准入 |
| 2611.11111 | Y | 同模型soft/hard概率表示配对、人类校正及模拟发现“只在hardcategory外概率仍带humanoutcome信息时获益”→概率不该先硬化→LLM-assistedmeasurement的输出handoff有具体成立条件，非只社会数据应用 |
| 2611.10909 | N | Bangla compound新benchmark/encoderprobe与不同promptedLLM差距，没有同模型受控机制说明“表示但不使用”或新有效性条件；不把语言任务覆盖/分轴称机制 |
| 2611.10601 | Y | matched-length copyforward/template对照仍显示LLM总结额外退化，注入overcall会流传且标准质量分未反映→长度与派生内容污染需分开→LLM-read/write循环评价有具名混杂 |
| 2611.10502 | Y | 同输入两种独立reference分extractionfailure/真实临床discordance，uncertainty只改前者识别且大部discordance提取正确→模型不确定性不能当源事实不一致检测器；明确测量target反侧，不用医学词排除 |
| 2611.10327 | Y | policy自然语言可见性决定可否steer，但显式定义更多改justification而非decision→policy暴露与可修正性不同→不能把解释变化当moderation策略已修复 |
| 2611.12728 | Y | outcomeGRPO提高总reward却onequestioncollapse/稀有高risk退步，densequestioncredit/探索分离又有低acuity过问反侧→sequentialprocedure可靠性需与最终verifierreward分开；具体受控训练失败非临床应用提分 |
| 2611.12574 | Y | 保问题/选项/图像受控perturbation可让confidence不随图改、reasoning与answer矛盾→VLM输出crosssignal不能只用accuracy验收；限本地失效人口，不授普遍因果 |
| 2611.11588 | Y | parametric未来知识不由外部datefilter移除→monthlydecline/knot/resampling经验boundary与downstream分组的负面结果→pointintime评价需显式核参数lookahead而非只过滤retrieval |
| 2611.11541 | N | 既有规则+LLMchecker在合成radiology流程提分，原AB给block/文档访问统计但无新机制或具名旧评价混杂的独立控制；不能仅“permissions不够/分轴”及有CI自动准入。与clinicaldeid同门，非因医学排除 |
| 2611.12377 | Y | 行为/process形状相同可有非AI twin→provideridentity+执行历史区分，DNS缓存过期/间歇scan明确可观测界→shadowagent检测不能只行为或catalog |
| 2611.12356 | Y | blockdraft各位置分布条件于top1，fork后失配→branch重锚/targetngram PMI与GPU最优tree→树枝不能复用同一前缀proposal概率 |
| 2611.12300 | Y | 固定actiontheory不能描述runtime模块装卸→加载动作改变theory/initializer，保固定片段语义和commutativity条件→harness可组合性需声明模块效应 |
| 2611.12293 | Y | 更深recurrentreasoning不必保浅层正确解→控制marginalaccuracy后successsets仍non-nested→depth也是候选源而非只停止时刻 |
| 2611.12232 | Y | OPSD teacherlikelihoodshift不等行为改善→environment commandadvantage校准teacher信用/skills→self-written错误不能无差别回流更新 |
| 2611.12200 | Y | worldprediction不等前进价值→对未执行候选predictnext并critic比较、共享可靠性margin gate训练policy/value→imagined辅助更新须校准真实outcome |
| 2611.12128 | N | 既有refinement/toolcoding方案比较加outputtoken碳估算，AB未提出新资源机制/可比全费反证；prompt99%与tools明确未计的下界不能支持实际部署新设计判断，不因碳数字/分轴收 |
| 2611.12122 | Y | 单核心已定位phase/segment contextstack与cache-read-v-newinput实际成本反侧，少turn不等省费；见ONE_CORE_GATE.md，不因interposition平台/35%本身收 |
| 2611.12120 | Y | 单核心III-C/Eq4–5明确observable signature→heldout neuralparent→ancestor-gated leaf→smallmodelcue，旧parent共存；见ONE_CORE_GATE.md，只收内部化候选接口，非泛pipeline |
| 2611.12118 | Y | full-duplex打断不等任务/报告义务都完成→按tool与speaking时刻独立干预，区分executed/completed/communicated→语音协调需验证未报告义务 |
| 2611.12060 | Y | 固定模板tree无法从execution改善→DQN traversal+共享textspace使新node无需重定义actionspace→检索policy与目录变动可解耦 |
| 2611.11975 | N | LLM提出group-size配置+确定验证/proxy/定期实际quant的多保真搜索组合，AB未给新搜索机制或已识别proxy失效条件；不因量化应用/略提分自动收 |
| 2611.11929 | N | linked documents自写summary/分组/revise+runtime校验和derivedviews为常规记忆组织组合，AB无新原子更新/读写有效性或失效边界；benchmark提分不足 |
| 2611.11898 | Y | DMD discrepancy只决定direction会忽略高噪声updateenergy→以teacherfake disagreement连续调幅且区外还原vanilla→方向和步幅资格分开 |
| 2611.11896 | Y | 密信号/coopbenchmark不测稀疏investigation→独立controlconfounderdensity/eventvolume后precision与support漏仍稳定→cyberagent证据检索需核噪声人口而非只recall |
| 2611.11840 | Y | matchhiddenreference可能纯猜中→两合法history给完全相同visiblecontext却不同answer证insufficiency→answeragreement不认证memory证据足够 |
| 2611.11684 | Y | 旧taskcomputation保住不等prompt能路由到→persistentlatent同时causalgather与routingprototype→task模块能力和访问能力分开 |
| 2611.11659 | N | RADE把既有routing/memory/abstain/escalation按risk/cost统一框架并列五regime，AB无新机制、推导条件或具名实证反侧；不因通用系统术语收 |
| 2611.11581 | Y | 同errortext不等同recovery→placement/history/turnstructure受控干预，删failedexchange可令停止错误→transport语义要保可见失败上下文 |
| 2611.11560 | N | 原结果/纠正/新结果归纳intentassets并增量保requirement、runtimeverification/revise，是常规memory+ruleharness组合；AB未明确新执行机制或独立成立条件，不凭同task replay/提分收 |
| 2611.11348 | Y | SOP简写与automationtacitcontext不应共覆写→独存CK且contract-aware判别CKresolved差异/真实违例→SOP改版不能把所有输出差异当skilldrift |
| 2611.11319 | Y | 任意query前压缩不能保证attention→Poissonpivotal+sketch逐query证误差并fetchCPU追加→近似质量需perquerycertification，不由平均质量授ε/δ |
| 2611.11201 | Y | 小模型多数票不必改善greedy→correct→wrong flips可超修复，oraclevsdeploygate分开→SCbudget需按实例和不确定性验收 |
| 2611.11064 | N | Godot本地3B+personality/needs/schema/cache/async等常规模块组合，仅9scenario logs，不给新实时有效性或cost机制；不以local/runloop标签收 |
| 2611.10884 | Y | 重复指令/恢复只改变长程shortcut→外置FSM在tool/transition/endturn三点强制state→runtime执行控制而非模型context可持续SOP约束 |
| 2611.10857 | Y | normalizedmixing不等合适pixeldenoiser→不能实现非affinepolynomial的条件反例与Volterralayer替代→需核attention完整架构假设/manifolddim界 |
| 2611.10844 | N | 648页posttraining教学书综述与五program概览，完整AB无具名新的实验/机制或纠错命题；不为泛称lessons默认读648页 |
| 2611.10657 | N | cacheinspiredhypergraph/zeroAPI构图+dynamicretrieval统一框架，AB无具体新执行/检索机制或成立条件，只性能/统一叙事，不按RAG相关就收 |
| 2611.10628 | Y | 相同persona/memory/rules换底座不能签行为不变→pairing下actiondrift而所有verbalcheck自称合规→模型transition要实际行为回归 |
| 2611.10610 | Y | inferenceforward统计能替代backpropadaptersearch→SVDcomponent对activationangleconcentration判rank移除→adaptation有不同memory/compute取舍 |
| 2611.10600 | Y | 保全record/局部分组不等hierarchyowner正确→独立层级结构score与parent高错跨domains→informationorganization要单测上层关系 |
| 2611.10501 | N | positionpaper界定curiosity与stochasticsampling、列研究路线，未给新可核机制/边界或设计反证；定义/术语澄清不自动成为候选 |
| 2611.10477 | Y | RAG只取content不存反复logic→RL evidencegraph信息密度reward蒸馏typeabstract skeleton并PAR联训→proceduralretrievalunit与declarativeknowledge分开 |
| 2611.10457 | Y | badpolicy不等缺prospectivevalue→readout方向干预vsNVT自然state变化对照→可解码value和真实可控policy分开 |
| 2611.10453 | Y | rolloutworkspace不能只fork进程→重建processtree/COW并保file/communication/GUI供rollback→cache/speculative tools需wholeworkspace一致边界 |
| 2611.10418 | Y | querysemantic相似会稀释response safetyconflict→显式conditions/contradictionguard+budgetcalibratedrouting→候选召回不等复用批准 |
| 2611.10412 | N | adaptiveuser490scenario与goalshift/scopecreep分类难度，AB未具名控制评价混杂或新执行机制；多轮新benchmark/分轴不足 |
| 2611.10411 | Y | 逐step独立guard忽略risk传播→dependentstate MDP+sharedtailriskbudget→workflow安全不能只压平均单步风险 |
| 2611.10340 | Y | cache对齐单参考trajectory把其结果当隐含上界→perinputtargetensemble idealgeometry+constrainedshortestpath→schedule目标可不等逐步imitate |
| 2611.10329 | Y | sim有误不必推荐错→固定candidate/limitation/recommendation只改workload而truthflip的pairedprotocol→LLMserving设计评价须测何时错误改变决策 |
| 2611.10219 | Y | 单GPUoffload不随多GPU扩展→decode/prefill异构GPUCPU并行/共执行随观察自适应→NUMA/CPUweightowner与collective分配需联合 |
| 2611.10193 | Y | 单模型router与固定ensemble各受限→promptcondition预测联合选择composition/cardinality且costpreference免重训→ensemble需按请求分配调用预算 |
| 2611.10165 | Y | 静态precision忽略prompt/layer/phase→entropy/update感知policy配NVFP4基座嵌套2/4/6bit与GPU/专用datapath→动态格式的执行成本须可交付 |
| 2611.10151 | Y | worldRGB生成再编码有瓶颈→直接消费对齐latenttransformation+processvalidityreward→想象状态转成VLM证据需保transition资格 |
| 2611.10045 | Y | sycophancy常归preferencealignment→同族分stagecheckpoint SFT已占大部/不同alignment方向→训练归因需覆盖pretrain/SFT数据而非只DPO/RLHF |
