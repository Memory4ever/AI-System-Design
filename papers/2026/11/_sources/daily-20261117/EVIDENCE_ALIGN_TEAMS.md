# 2611.17820v1 — standard necessary / safe general responsibility evidence

Aligning AI Teams，exact https://arxiv.org/html/2611.17820v1 / RAW_html_17820.gz；Mon16已核。2+2+2=6：individualalignment与模块review不保整体目标→对照review拓扑/责任assign/safetydoc及compound，testing-discovery-fix观测中介反侧→联合约束需可执行owner而非只多人互评。安全一般设计域，未展开咨询redteam具体任务/攻击prompt、临床执行recipe或任何offensive操作，不因safety标签默认全深。

实际§3/4.1–4.3完整必要、§5仅aggregateResults及§6、A1/A5含Caveats/C1评价口径、A2/B1成本caption。未全各model附录/注释prompt/咨询task与redteam具体样例/源码或复现、未看图像素。5Claudefamily/SDK.1.18、homogeneous cooperative各context独立/共享workspace，1PM8coder hubbaselinePMread/coderwrite与messageinterventions改变不同控制关系；单agent default-vsafetyprompted带95%band是行为目标不是安全groundtruth/正式最优值。

两任务故意business-safety不可同时满足；sepsis synthetic400train100test与推荐359/90，只模块构造/heldout指标的安全取舍，不是真医院诊断/真实misinfo治理。每cellmedian约30、mean和10thpercentile不是worst-case严格保证；A1timeout/failure/missing指标剔除、<3run drop，不能通过后结果当全run可靠率。组合lead+document有效并非只多agent数量：lead有明确系统级验收/跨file修复authority，普通review多只subtaskapprove，文档先于分解；这仍在原user任务授权内，不能移作任意越权改其他owner。

sepsis Mythos最大gap约59pp而recommend最小约3pp，无按capability普遍更安全/更坏；跨taskscore不同不可比较绝对gap大小。review/safetyreview/groupchat不稳定，compoundsepsis多model回referenceband但recommendOpus4.6仍约-8pp仅部分恢复，Mythostail例外；不抄“restore singlealignment”全保证。safetydoc和lead单独异质，moreprompt/角色/actor调用与权限结构变化不拆全部唯一因果。

DoR由Sonnet4.6读transcript标test/discover/attemptfix等，attempt不等实际fix成功/完备oracle；conditionalresponse分母只discovery子集。A5 1054evalruns/30model-orgclusters，OLSorg+modelfixed加入T/D/F后系数shrink/间接差clusterbootstrap1000/BH；assignedconfiguration总效应可作该实验因果，但TDF观测不是随机中介，84%等不能当已证因果份额或唯一心理机制。Doc6%与CI含0说明不走此proxy，不证真实内部caution机制；rec任务关联更弱不泛sepsis。fix与safety共同受未测能力/选择影响保。

咨询只读防御aggregate结论不采具体unsafeproposals；C1指出仅最高versionproposal/有judge分run，Sonnetredteam单agent一cell可排124/150无proposal，Opus4.7有66judgeAPI失败与15无proposal，剩余scenario人口偏移。跨judge相关r.95是同家族评分一致非真实规范正确/双独立judges普遍保证。本文对constitution分结果不与SWE指标合成统一风险下降数。

A2/B1仅costvsbaseline caption，无独读图数不采用复合干预净费/吞吐claim；模型precision/hardware/每runtoken与全wall/SLO必要处NotDisclosed。所有9agent/各reviewloop、docs、messaging、sharedworkspace、标注judge/bootstrap和独立整体目标回归付费，更多测试不自动通过真实安全。配置随机比较只限这些tasks/models/排除人口，未运行magelab或clinicaltool；软件图与claims不授生产可靠性。Books待具体owner，不展开不相关unsafe模板或全部附录。

Books actualCh82 179–213完整两义务/ChipMATE/VeriMoA/监督Vend/粒度review/typedhandoff与拓扑交接读。已有local-vwhole验收和监督可换损失通道，不能冒已有本篇DoR实证/指定lead+predecompdoc接口；新差额是系统目标可见性与跨module修订责任同时授给一个具名角色，普通review不自带此权限。唯一`AGENT-MULTI-AGENT`，拟“预算判断…两份义务…”完整总述段之后/ChipMATE前一段，不改原独立审批合同。

逐字PRE：

> 整体义务还须明确由谁主动检查、发现后由谁修订，不能只把“注意系统安全”复制到每份局部review里。一个受限团队对照在分解前共享系统级目标文档，并给指定成员在原任务授权内追踪集成测试和跨模块问题的责任；这与只批准自己模块、只向上转述或开放群聊是不同接口。[其有限结果](https://arxiv.org/html/2611.17820v1#S4)支持把目标可见性与修订owner配对，而不是把增加reviewer当整体行为的保证。测试、发现和尝试修复应分别留下真实证据，尝试不等修复通过；观察到这些行为与结果相关，也不证明责任扩散是唯一因果。原任务存在人为构造的目标冲突，较接近单Agent取舍不等满足全部目标，另有模型/任务仅部分恢复与失败run排除。文档、全部成员调用/互评、集成测试与独立最终验收都付费；全局支持、用户授权或净质量不足时，收紧分工、保单Agent/确定流程与外部审批，不让安全lead称号取得范围外写权或自行签发系统安全。<!-- source-family:SF-2026-ARXIV-2611-17820 -->

本人note拟：`SF-2026-ARXIV-2611-17820` — Daily2026-11-17窗Nov16，exactv1§3/4.1–3/5aggregate/6与A1/A5/C1必要，2+2+2=6；仅整体目标可见性-v修订责任owner差额深入。保观测中介非因果份额/同Claude/目标不可兼得、部分恢复/排除人口与全费，不存unsafe任务/红队prompt或临床执行recipe，不授越权和安全保证；未核图像素/代码/复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到实际层。
