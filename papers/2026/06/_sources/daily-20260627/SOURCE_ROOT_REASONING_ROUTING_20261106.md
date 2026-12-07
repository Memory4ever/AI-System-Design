# Jun27：四项策略选择与条件计算的标准审阅

root，非Report作者，2026-11-06。27103/27136/27144/27161保持原5/6/5/5、既成题摘与Jun26日门；四exact-v1 HTML均实际200，保存 `ROOT_BODY_2606.<ID>v1_20261106.html`。只补必要支持和直接反侧，没有运行代码/训练/机器人、遍历旧版本或无关附件。以下READY不等实际Books采用。

## 2606.27103v1 The Riddle Riddle

[HTML](https://arxiv.org/html/2606.27103v1)。实际读§3、§4.1–4.2主要方法/结果及§6.3限制；未把人类实验的细节当作本次已审结论。

30网络riddle各改少数词去掉trick而保结构，测题目内容是否使策略从inventive转literal。九模型、60项×10次=5400调用，无extended-thinking；Qwen thinking因timeout关闭。LLM judge按canonical/允许合法替代解两口径，240随机样本人审校准；87无响应/ambiguous排除后的5313为分析人口。该配对诊断说明**riddle准确率不能单测自适应策略选择**，不是证明所有LLM不推理或人类必然更灵活。

主结果原题较强、去trick较弱，但模型差异存在；结构相近仍可能改变语用预期/答案歧义。40%prefix continuation与原题成功相关仅提供记忆线索，不是训练集原件、唯一错误成因或因果中介识别。来源是小型riddle集合，无思考模式/其他域泛化保证；judge校准样本也不授全标签真值。全部重复生成、超时/排除、judge/人审与持出改写验收计费，provider/模型设置不等可比较系统吞吐，未给硬件/长度/并发/SLO。标准完成；具体“结构外观不等任务需求、改题对照/失效分母”已有覆盖可NC，局部新题资产留Report。

## 2606.27136v1 JERP

[HTML](https://arxiv.org/html/2606.27136v1)。实际读§IV完整核心含Algorithm1/structured edits、§V-A/C/D/E与超参/结果表，不补推未公开模型身份。

同时维护policy weights与按taskinstance的文本rulepool；每episode固定top-k working rules，同轨迹group既作终态reward的GRPO/LoRA更新，又由**冻结参数的反思LLM**结合此前训练成功轨迹提出ADD/EDIT/UPVOTE/DOWNVOTE/MERGE。规则不是梯度，也不是事实/权限；utility是启发式保留分，merge取原max不证明合并后语义/效用。没有同task成功历史时仍可仅据当前轨迹改规则；不应给这种派生物成功证据资格。没有test成功轨迹输入，不等无任务绑定或所有split泄漏已排除。

AlfWorld/WebShop、四A30、三run；表列LR3e-6、group8、LoRArank64、epochs200/300、batch256/64、maxepisode50/15。规则freeze消融支持动态rule更新的受限作用，但多了反思/可消费context，不能将所有差额归“weights与rules已对齐”。GRPO仍在Pick/Look等子任务更高。实际所读方法/设置未给可复查的base与reflector精确model ID、token预算/精度/SLO，因此不采用跨模型部署排名、净节费或完整可复现训练recipe。参数更新、rule版本/容量维护、全部rollout/反思和独立持出回归均计费。标准完成；可对照Agent memory/reflection中参数与外部派生规则、不同更新/验收状态的已有论证，没实际缺口不强I。

## 2606.27144v1 PAMAE

[HTML](https://arxiv.org/html/2606.27144v1)。实际读§III-B/C/D、§IV-A/B/C及§V，定点完整核训练/部署信号，不读额外未知附件。

冻结VLA backbone、将原actionexpert换sharedtrunk+六experts/top3；router消费context、flowtime和gripper/上一步action范数/由训练长度95分位定义的progresscue。训练以gripper/运动阈值构三粗phase，aux phasehead、routeprior、smoothness、loadbalance分责，先warmup再加phase约束并late anneal；部署没有goldphase，但仍需要那些实际可得状态/计时信号，不能把无phase标签称无额外状态。

五模拟task、20trials×5seeds、4A100，π0/π0.5对应backbone与labeled共享expert对照；expert化总参数300M→450M，非全部容量固定。阶段相关purity/runlength与消融支持局部routing取舍，不证明真实phase语义/唯一因果或实机安全。正文`zτ=τa+(1−τ)ε`，却给target`ε−a`并从noise用正步长积分；**打印方向未一致，不照录完整flow recipe**，但不靠修正符号虚构实现。原phase定义以首次接触/运输阈值分段，不能自动推多次接触/重入阶段正确；未触发阈值的分支也未补造。训练/多expert存储/路由与所有积分和模拟trial均费，未给端到端实时SLO/精度/并发，实机留future。标准完成，保phase监督-v-部署条件、容量/路由取舍；已有owner覆盖可NC，精确未闭recipe不整合。

## 2606.27161v1 TOPS

[HTML](https://arxiv.org/html/2606.27161v1)。准入时已读§3.1/3.3/4.1；本次只补§4.1–4.2完整选择器、§5.1/5.5/5.6、Limitations与直接计费相关C.4，不重复全理论附录。

给定保留预算，贪心以text-rater attention relevance、对剩余tokens的边际相似coverage与相对已选集合的diversity组合；共享maxsim状态仍要算pairwise相似矩阵/逐层greedy。projector后无textattention时用CLS，LLM内不同层再用query-conditioned raters，丢弃后重建序列/attention/position不是免费删除。MI preservation是动机目标，**实际代理不提供optimal/无损/真值保证**，relevance/coverage/diversity的相对作用随预算和任务变化。

LLaVA1.5/NeXT/Video、Qwen2.5VL/InternVL3，有限图像/OCR/video基准；小预算有相对改善仍有task退步。成本对照为LLaVANeXT7B、POPE、A80080GB、batch1/greedy，2880→320visualtokens；主要收益在prefill，decode改善很小，不能外推整个服务SLO。精度/生成长度/并发未给可比较完整合同，prune层、attention读出与序列/KV更新也需计费。**正文称min-max normalization，AppendixAlgorithm2写按mean归一，精确选择器口径有差异；本次不采用一份已闭实现或把算法名叫最优。** 全attention/similarity/贪心与序列重建、独立任务回归均费，CLS缺失/attention不可靠/极端budget时保原token或较保守pruning。标准完成；若现有多模态压缩owner已承载预算下的任务相关/冗余/coverage及完整费用，具体NC即可，不为threecriteria新名称默认深审/加段。

## 待采用

交sole writer作实际owner/Report处置；root核自己四项实际采用一次，其余reader不重Methods。存在打印口径矛盾的精确recipe只限该命题，不借此把所有局部实验归零或泛化全候选为争议。

## 实际 owner 比较（root，2026-11-06）

- **27103：已有覆盖，PLATFORM-EVALUATION-SYSTEM / Ch66。** 实际完整读当前576–596行的负控制、输入/输出通道干预与合成配对世界：相同结构不能保证语义/难度相同，差额不能唯一识别记忆因果，须保存原题/变换、条件人口及独立语义复核。Riddle对照新增的是有限任务资产和测量结果，不改变这一评价选择；不声称这些段已记载本篇结果，也不把prefix continuation相关升为训练记忆证明。无需改书。
- **27136：已有覆盖，AGENT-REFLECTION / Ch80。** 实际完整读25–66行的verbal reflection-v-parameter adaptation与反馈权限，以及410–444行的working-state-v-long-term memory、外部bank/参数诊断、跨时干扰与heldout回归。它们已经要求把参数、文本经验、消费者及独立验收分开。JERP同组轨迹更新weights/rules是这一接口的组合实现；未控制反思/context等预算，不能由组合收益增加“规则与权重已对齐”的长期结论。原ADD/EDIT等细节留本报告，不强行新增第二份优化owner。无需改书。
- **27144：已有覆盖，MULTIMODAL-EMBODIED-VLA / Ch26。** 实际完整读当前781–790行KDP：逐去噪步按状态选专家/混noise、生成时钟与执行权分开；905–913行LAR/MAST把phase/skill监督、部署可见条件、router与expert更新、热图非真实技能和额外容量/计算分账。PAMAE的粗phase伪标与训练进度cue可作为有限实现对照，不能增加真实阶段语义或安全保证。本文打印flow方向不闭只阻止精确recipe采用，不删除原5分候选，也不把局部仿真结果全部判无效。无需改书。
- **27161：已有覆盖，MULTIMODAL-REPRESENTATION / Ch23。** 实际完整读当前1969–1985行：重要性与空间覆盖分责、固定预算可行性、query-conditioned选择和原token顺序，以及selector/encoder/gather/全部下游成本。后续global/detail与AVIS段亦已区分覆盖代理和真实理解、视觉多样性与回答预算。TOPS的三项代理组合不证明最优或信息无损，有限prefill收益不改变这些取舍；min-max/mean差异不补成实现。无需改书。

上述为真实现有命题比较，不宣称旧书已有四份论文实现；等待writer将具体NC理由融入Report后，由本reader一次实际采用核回。

## 实际保存核回（root，2026-11-06）

root已实际完整读Report四行与四个独立§4；四NC的真实owner论点、原5/6/5/5、日期与受限证据一致。TOPS贡献cell另残留初筛旧“尚未完整Source/证据完成”，已指明仅删该失效状态片语；四必要与NC内容均通过，不重Methods或owner，待该一处实际保存仅核片语。无新增Books修改或全日验收。

后到实际窄纠已核：TOPS cell明确初筛之后标准必要完成、不授optimal/无损，原5/旧日期不变。四项采用关闭，无待重复审阅。
