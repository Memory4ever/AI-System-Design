# 2611.17808v1 — standard necessary

CarryOn: Learning What to Keep in Context for Long-Horizon LLM Agents，exact https://arxiv.org/html/2611.17808v1 / RAW_html_17808.gz；Mon16已核。2+2+2=6：wholeinteraction选择混无关细节/summary丢精确值→source-linked细fragment+boundedstate、blockteacher监督冻结selector在部署读fragment/nextuse临时扩展→分开进度状态和可回取证据，不以metrics/多bench平均提分准入。

实际§3–5完整/T1–2、A1–2/B1–2/D1必要及I3extension范围；未全其它附件/逐prompt/图像素/实现/复现。Archive保rawactionobservation，split原文单位附sourceaction，omitted仍可再选，不是摘要即原证据/删除落盘旧史。selector只q/latestobs+unit，不读完整controlstate并不知全部未来真需求；r排名与pnextuse为同backbone不同instruction/head，p非已校准真实可用性。各步扫描所有olderunit无近似index界，archive长度仍grow，细分会丢跨fragment关系。

baseB16384是characters非token/context硬cap，先保recent即使recent自己超B也全留；p≥threshold额外D集无该B约束，system/tools/state/output另占token。MEMORY128proxy words/punctuation非tokenizer，actor同次输出action+state，statebounded/invalid保旧、truncated触发两recent vs正常一recent；acceptedstate在action提交/真实反馈前更新，可有自报done领先效果，不是workflow真实提交回执。Adaptive“invalidaction”只合法性proxy不认证意图/事实，未承诺永久修复。

Qwenrerank.6B LoRA两stage block-levelpairranking+nextuse，successfultraintraj/ClaudeSonnet5offlinecitation和后续publicvalueuse为positive，未citation/use弱负不证明无用，训练futurelabel在offline许可但不是deploy未来输入。freeze后fragment级有监督粒度/长度分布迁移，finegraintrain消融又去statecitation不可唯一归训练粒度。A1 officialtrain→testnormal168/OfficeACONpublic95/Tau2Telecom40、Haiku4.5userpubliconly，selector各bench单独训但跨三actor复用，非一个selector跨所有环境/私有userstate。single runpercondition无seedCI/统计等价结论。

T1macroavg75.7/9equalsettings不是每taskpopulation成功率。Tau2Claude75<LLMLingua80/NCS1.121>FH1，AppWorldQwenNCS1.634>FH1，GemmaApp.885>SWE.769；不授全面成本/质量支配。T2removeMEMORY79.8→66.1、rankingonly76.8/recency76.2支持state+selector组合局部贡献，rankingonly同时改nextuse训练+expansion非唯一扩展因果；128容量最佳success但256NCS低/更大非总好。evidenceage/reselection计selectionevent不是成功任务独立样本/因果longmemory证明，4.4%/12.2%扩展step不是零预算泄漏。

Sα/NCS自己选.8与等token/call权重、FH同splitreference归一，失败tokens和calls确实计入；但D1明确CarryOn/AGORA/LLMLingua/SWEPruner localmodel所处理tokens全部排除。声称无额外LLMcalls仅无actor级managementcall，不免0.6B各unit求值。H100selectortrain4.87/.59/.79h只两stage，不含traj生成/标注/eval，precision/batch/完整contextlatency/并发与SLO未给则NotDisclosed。Tau2total还含usersimulator与compressor，不能和其它环境当等costtoken；token比不等GPU/电费或端到端time。

CarryOn-E只9Bdistill+同selector，I3success47/46.3/67.5说明有限deploymentoption，无与27B同质量保证；未读I1/2训练不采用精确蒸馏recipe/成本或端侧硬件效果。完整原archive/selector与ranking扫描、状态输出/invalidretention、所有teachertraj与annotation、本地/外部模型求值、工具/user/effect与独立完整任务回归费保。Books待Ch75具体owner；不默认全附件/全部case。

Books actual Ch75 126–172 activeforaging/DRDCI/本日reset/path/recursive、facilitylocation完整段与double retrieval/negativeICL/DICE交接读。一般状态+source和选择工作集已有；本篇实际差额是以offline后续evidenceuse监督的小selector逐步重排细单位、nextuse局部加包并以invalidupdate扩大recent窗口，且basebudget不等最终cap。不把q/obs打分说读完整m，也不以state字段发明通用workflow提交协议。唯一`AGENT-CONTEXT`，拟facilitylocation2606-20047 marker后、双检索2511-08977段前单段。

逐字PRE：

> 选择器还可从任务轨迹学“下一步可能用到哪份原证据”，而不只优化静态相似度或集合覆盖：用离线标注的证据引用与后续公开action使用记录训练小ranker，部署按当前任务和最新观察重排可回读的细片段；较短的执行state只记进展与待办，不代替片段里的精确值。[CarryOn的受限接口](https://arxiv.org/html/2611.17808v1#S3)允许预测为next-use的片段临时加到基础工作集，更新无效时另多保近期交互。这里的未来标签只属训练监督，在线分数并非真实需求或完整证据的保证；block监督转到fragment、弱负标签与跨片关系都需consumer回归。基础字符预算也不是完整context硬上限：recent和临时扩展可超额，system、state与output还另占空间。应共同保存原archive/来源action、切分、selector版本、实际扩展/保留和state接受原因，独立核动作效果而不把自报done变回执。Teacher轨迹/标注、所有候选扫描与小模型求值、额外Prefill和真实任务回归都付费；预测、预算或效果不合时，保较完整近期记录、原证据回读与简单topK/固定窗口，不由少Actor调用或短载荷批准语义无损、硬总量和全链净省。<!-- source-family:SF-2026-ARXIV-2611-17808 -->

本人note拟：`SF-2026-ARXIV-2611-17808` — Daily2026-11-17窗Nov16，exactv1§3–5/A1–2/B1–2/D1/I3范围必要，2+2+2=6；仅future-use监督selector→fragment/context扩展与recentfallback差额深入。保basechar非hardcap/state先于effect、block迁移/弱负、localtokens排除/单run与任务反侧，不授本地学生全质量或生产SLO；未核实现/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
