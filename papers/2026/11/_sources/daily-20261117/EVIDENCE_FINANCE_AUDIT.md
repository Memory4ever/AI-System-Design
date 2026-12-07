# 2611.17939v1 — general agent evaluation only

Can You Trust Your Finance Agent? Drift, Diagnosis and Auditable Intervention on One Shipped Financial Research Agent；exact https://arxiv.org/html/2611.17939v1 / RAW_html_17939.gz，Mon16资格既有。2+1+2=5：单run优化门槛看似客观→同配置漂移超过门槛、trace fault一致不等remedy归属因果，预冻结test只cost明确成功而accuracy未分辨→promotion不得自授修复有效。采用一般Agent评价，不采投资/财务决策建议。

实际完整题摘、§2–7.1全部必要/T1–10，未全AppA–E/raw日志/代码/复现。Shipped Vals FABv2 reference agent但有EDGAR backend substitution，用官方SEC替付费index，相同schema不等结果完全等价；53queries/81mainfilings共同命中不证明所有排序/内容等价，不能称原leaderboard复现。

Agent Sonnet4.5/嵌套retrieval，judge Gemini3.8Flash temp0三votes/criterion，analyzer/proposer/applier Sonnet5；blind四reader三家族，有一个与judge同模型，pair同fault由Opus5裁；不是人类analyst independent truth。18dev/9test issuerdisjoint，publicbenchmark的问题本身可先验知晓，test冻结两次打开后已关闭，accuracy复用先前baseline不同时间窗。一次prompt保留79m示例数字，作者披露，不能称零泄漏保证。

7次完全同配置149criteria pass105–123，consecutive flips15–28；costtotal最宽ratio .83，单question漂移更宽。5%cost/1ppaccuracy parent单run门槛位于噪声内；geomean可掩重费用item使totalbill上涨的例是基于已测费用构造，不是额外真实部署事故。多个criteria/三replica不等独立270题；test bootstrap单位question n9。温度0judge投票稳定不等人类准确/家族独立/外部校准，未第二judge重评。

20failed trajectories/27test，primarypolicy13/tool3/model4/data0是预冻结projection；数据0不等无retrieval failure，正确材料已到而选错被定义policy。RuleM依据missinginstruction/decisivestep/context，model residual不是实际逐个swap控制证明“换模型即可修”；calculator敏感读model5。analyzer重复byteidenticalpayload categories/标签变动，none字段变化可使model计数0vs3，不能用owner比分作主因population因果。

fault一致75/80对比reader112/120，仅命名相同错误；定位±5只有45/80 vs84/120。第二reader照RuleM8/8是规则可重复性非remedy真实有效。CZR某反事实声称单点修会全通过，被sister replica同修仍fail反驳；ASPI被误称benchmarkartifact但trace中已有目标exhibit，不因难题排分母。财务领域数字只用于识别错误证据，不作为项目金融知识。

Costarm5round/accuracy4round，onechange并非因果隔离全部机制；无随机/no-diagnosis control。nested模型更便宜与批处理/emptysearchpivot共同改变，收益归整体loop不归analyzer唯一因果。Costwinner三replica总ratio .341 CI[.216,.580]低于预定.83噪声界，但accuracy−3.7pp CI[−8.9,+1.1]是**未分辨不是noninferiority/等效**，允许最多约9pp损害仍相容；mustpass11/27非全可靠。

Accuracy dev+14points但test+1.5 CI[−5.3,+7.2]/p.74不证无效或等价；费用1.082CI[.844,1.505]亦不等费用保持。Costsecondaryround3预声明不同配置可报告，不是额外test挑best。CRM变更后129turn/114calculator而更贵，timeout/长context嵌套失败被分数遗漏，price账不含developer/全部优化search/诊断费用，不称全生命周期净省66%。API硬件/precision不适用直接推kernel；完整decode并发/SLO/独立长程训练NotDisclosed。

拟Only：保预冻结protocol与真实噪声-v门槛/一致性-v归因/成本-v质量分辨受限证据，不把9题case升为通用promote threshold或“harness比模型重要”原则。未建立当前具名consumer可直接采用的新已校准门槛/真实修复因果，不借泛审计链NC整篇，也不因金融应用或负结果本身否贡献。Books若有新长期差额需具体论证，本拟不写。
