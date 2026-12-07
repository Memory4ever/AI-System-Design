# 2611.17780v1 — standard necessary / primary PDF recovery

LuthorSQL: A One-Pass Text-to-SQL Model as System 1 for a Slower LLM Agent，exact https://arxiv.org/pdf/2611.17780v1 / RAW_pdf_17780.gz；Mon16已核。HTML404不作方法/终态；primaryPDF200，pypdf bundledruntime实际提取必要。2+2+2=6：小模型自由SQL串行生成/候选全局耦合→单pass factorizedslot、确定编译/执行/独立validator与结果组margin→预算内fastgate及持有集边际收益重验，不仅新SQL产品组合提分。

实际PDF pp1–9主文必要、p15–16 E硬件/训练/splits、pp19–21 G1–6/H/I必要成本/路由反侧；未全A–D历史尝试/J–L全部grammar/template实现/图像素或复现。不读全文23页作为默认。typedplan有限schema/literal候选、可groundvalue不是可任意答所有自然语言，grammar84.6%dev覆盖上界不等正确率；oracle83.4差额保，不补未给原因。singlepass仅generator所有slot，最多32distinctplan从相同scores lazybestfirst/不足fixedsample；编译joinFK Steiner与hint可错语义，read-only/3sec执行不自动安全/完整exactSQL语义。执行结果相同只该DB等价，可错query偶合；empty正确query也可能被live优先排除。

validator第二LoRA同7B底座、读取fullSQL/schema/q/e但不读executionresult/原rank，livefilter先看执行非空；trainresultgroup logmeanexp防duplicate抬mass，与testgroupmargin不同。onepass不是一次模型求值整体完成：generator/schema/prep+32编译执行+validator/batch/IO都费。旧freeSQLwriter/不同模型不等同预算对照；grammar/trainingdata/template范围改变可行域，不授任意query兼容。

DECISION796/8DB用于所有阈值和hardnegativecategory选择，选后VALHARD+1.76pp databasep.19未过、自留不能签confirmatory；这些DB还在OmniSQL原fine-tune数据，RES348也在开发期被System1看过/checkpointselection，只有agent未跑，不授全pipelineclean。DECISION126outgrammar用goldcover直接路由/不生成，另26无二resultgroup，候选handoff70/400无坏candidate，夸大部署可用性；后heldout真margin全题无gold才有限真部署依据。

threshold按先写效用/agentlistprice grid选而非通用3.0confidence校准。同margin上strongagent增益在dev大不同，t3 dev丢2.93pp、t2.5失败NI，不能由S1confidence迁移批准cascade质量；需要逐confidenceband重新验slowagent的增益。RES firstregistered run cost/time/accuracy下界三bar没过，后pool不能回签首run。置信区间wide/不显著不是等价：freshdirectAPI95.15vs95.59/p1只有限点差，nonAPI97.36vs94.27 gap3.08/CI[-6,0]亦保。

agentClaudeCode每25题/subagent/8query只是instruction可batch超，gold在旧DECISION repo靠指令隔离不等硬sandbox；后heldout数据库/tool only+transcriptscan。API后来每题会话、codeenforced8exec/14turn/promptcache不同协议不混。G5初API还传candidate增1250uncachedtokens/更多output，+18.3%成本而无accuracy收益，改只交question后才freshcost-33.3%；RES后测cost-35.3但accuracy-2.0pp/p.03。不能抄“no significant loss”授不损质量。

E 200seededDECISION batch1/3warmup，H100PCIe或A10080GB/CUDA12.2，exclude模型load与onceDBsetup；.84s是该samplemedian不是BIRDtest每题SLO。goldtest68.03为email未publicleaderboard/差dev8.64未解释，不能和本地latency拼统一hidden硬件包。M3int8linear/LoRAembedheadbf16只239/6DB留存setmemorypressure停、207/239答案相同/159vs158对是meanaccuracy近但非逐答案等价；约9GB不是全7B4bitserving/所有负载。I package每adapter另load峰42GB与M3共享版本分开，概念可共享不冒当前GPUartifact已共享；未核code。

API费按log/listprice非invoice，ClaudeCode固定session费/少session也是收益；ownedGPU算0只marginal假设非electricity/折旧全费。time降低对alwayscandidateagent较清楚、对Opusalone不成立因路由难题，非lowtailSLO。style/schema/initload/DBsetup、所有candidateSQLexecute/validator、teachertraining/调路由、agentfailure/工具和独立准确率回归全计费。

contamination无schema能verbatim复现48–92%只是公开benchrecall证据；renamed+reword blockingexactnames不排structure记忆，也同时改question；fresh8DB227由LLM生成/多judge留存、20手核非全人验，13removed作miss仍92.1/89.2；postcutoff数据并非保证模型没见template。公开数据发布日期/私有registration文件hash不是外部注册/正文首公开；G6首RES registration与result共同commit不宣全面外部prospective。当前无具名早公开正文线索，不把Octprivatecommit/tablemilestone当首公开。Books待具体owner，有限机制/关键反证足够，不扩全历史尝试与版本。

Books actual Ch51 174–225完整tokenconstraint/FSMjump→三类变化/MetaJuLS/STATIC/templateSQL与span交接读，Ch50/52开篇engine/distributed职责对照。现有compressedFSM只是确定字符跳过但仍AR路径，templateSQL仍token检查；未讲直接learnedslotscore在有限plan域一次生成、runtime枚举/compile/exec/独立scorer接管。唯一`INFER-SGLANG`，拟compressedFSM完整段之后、“下面分开讨论三种变化”之前单段。只采用结构化执行替代分支；cascade阈值/contamination有限证据留报告，不在Ch84/Ch56另铺一套。

逐字PRE：

> 当输出可被有限typed plan承载时，还可以把串行工作移出token decoder，而不只跳过grammar已知的字符：一次模型前向给schema项、有限literal与结构slot打分，再从同一份factorized scores枚举候选，由确定编译器补关系并执行，最后让独立全query scorer检查局部slot无法看到的组合。[LuthorSQL的受限分支](https://arxiv.org/pdf/2611.17780v1)因此省的是生成器的逐token选择，不是整个请求只跑一次模型；候选、数据库执行、第二adapter与结果分组都仍付费。有限grammar会排除真实问题，最短join或可运行query也不等语义正确，同一数据库上结果相同更非所有数据上的程序等价。应保存schema/值与grammar版本、候选预算、compile/timeout/live过滤和scorer身份，分验域覆盖、候选正确率、最终选择与全链费用；训练内枚举分数不能直接当部署概率或正确性保证。更自由的任务、缺少关系约束或预算不合时，保逐token GCD、完整SQL/普通生成加verifier或受控Agent回退；不能在部署借gold判断超grammar，也不把小样本median、少API调用或合法输出签成全面净速。这里承载结构化runtime的替代接口，不宣称SGLang已实现该论文。<!-- source-family:SF-2026-ARXIV-2611-17780 -->

本人note拟：`SF-2026-ARXIV-2611-17780` — Daily2026-11-17窗Nov16，exactv1primaryPDF pp1–9/15–16/19–21必要，2+2+2=6；仅factorizedplan→compile/exec→独立scorer的结构化执行差额深入。保grammar/goldcoverage/validator组合限制、候选与第二adapter全费；cascade负结果/dirtysplit/私有注册/成本协议反侧留报告，不授SGLang原生实现、hiddenlatency拼接或部署安全。未核图像素/代码/复现；PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
