# 2611.18104v1 — safe model-service audit

Contagious Fingerprints: When LLMs Inherit Another Model’s Identity；exact https://arxiv.org/html/2611.18104v1 / RAW_html_18104.gz，Mon16资格既有。2+2+2=6：freshcontext模型fingerprint常当固定身份→同history官方reference的随机rank审计处理historyshift，freshreference会误报honest→身份审计须匹配context/config/provider时点，检测分数不自带稳定null。仅防御审计，未采用欺诈relay/规避分类器优化方法。

实际题摘/§3设定与§4aggregate、§7test/Prop1–2/7.1与7.2普通closedvalidation、8/9防御限制。跳§5风格编辑/§6具体probes模板、7.2 score-aware relay策略与B/H等规避附件。首轮误用rfind('7 Lineup')返回尾Table7后参考材料/evader一句统计，被限定为未采用，不读/保存操作选择预算或训练规避配置；后用正heading重取完整安全§7。

前提stateless API fullhistory、官方access可fork **实际relay已有history**，reply与references同sampling/effort/config且近时。metadata不可信→textauditor不能证明完整供应链身份，更不授provider只靠输出绝对识别。13models/2closedclaimed，200seed8turn/额外60confirmation，userturn预写simscript不随answer改变，不是实际toolAgent轨迹；5foldbyseed避免同seedclassifiertrain/test，仍conveniencesubstitutes非全modelcoverage。

§4 passivehandoff影响依claimed/scorer不同：SonnetHaiku .87→.54、DeepSeek .97→.72，但Sol小退/local .96仍高，不能所有fingerprint都失效。claimedturn5quantile crossfit realFPR.06–.10非精确5%。重训仅seen替代改善，不证任何unseen模型都不可检测。未读style干预不签“style唯一机制”或证明history中哪些可被操控。

§7rankrandomties conditionalexchangeability ⇒ conditionaluniformp，再freshreference/固定score与horizon下Fisher sessionalpha；这为真实null条件结论，不是实证永久stationarity。provider改version/hiddenprompt/sampling会破前提，same-minute只是受测采样安排，未测可容时窗；officialpinnedprovider也不证明底层snapshot绝不变。不同时间2–4days honest3/24reject反侧保。knownscorefixed对全部nobodyforwardnull条件成立，不适用看本次reply后挑score/statistic/长度的自适应审计。

singleturnpower≤(m+1)alpha，m4/alpha.05最大.25，四turn16officialcall，非单turnsnapshotcert。rank与MMD/likelihood神经score不同testobject：likelihood可拒honesttemperaturechange，classifier所测较稳不等所有benignconfiguration不拒。多turn固定horizon不是anytime无代价；anytime方案只是future/附录有限讨论，本篇不采全G/H。MMD k4满检只本pair/finiteN且另embedding费，不授所有API100%准确。

Closed80honest/model、40session×6pairs/loweffort、4auditedturn，FPR.056CI[.025,.094]/preregisterupper.088<.10，不能说已证真实FPR≤.05；detection.81CI[.76,.85]有限人口。posthocTable1 neural.82vsfavorbaseline.77，samevendor优势p.23未confirmed；单turnpassivethreshold .55强于rank.25，少refs m1/m2较弱，不能全面支配。subset/同history校正与score能力各自分责。

tools未执行的agentstylepilot不授codingagents；用户simscript与conveniencepairs/少closedmodels限制。审计官方16refs约$.45/.12仅文中价，不含classifier训练/embedding/所有pilot/失败与业务延迟；tokenlength/cap/pricing随provider，不能作实时生产成本保证。未查artifact/code/复现，未保存fraud/evasionrecipe。

Books具体owner/采用待对照，不预NC或整合。稳态防御命题为context/config-conditioned null，而非可执行身份欺骗机制。

## Ch66实际差额/窄PRE

实际读取subject_identity完整字段/独立变化段、model-RAG-Agent例、provider adapter完整段与后方完成披露两段/分布小节交接。已有配置身份未承载“实际history使诚实输出分布也漂移”与同history官方reference的null消费；差额不是再列metadata，而是行为服务身份测量需条件化参考，拒绝不等身份已伪造。拟adapter完整段后/“对象身份相同之外…”前单段+note。

> 审计服务是否仍由声明的模型提供时，参考分布也必须带上本轮实际 history，而不能把新会话中的输出风格当成固定身份证。前文由别的模型写成的历史可改变后续诚实模型的表达，旧 reference 因而既可能漏检替代，也可能误报正常服务。[一项受限同历史审计](https://arxiv.org/html/2611.18104v1#S7)在每个被审回合向官方声明模型采样相同输入与配置的 contemporaneous references，再用预先固定的分数做随机 rank 检验；只有 reply 与这些参考在条件下可交换时，组合检验才继承其假阳性承诺。Provider 更新、采样或 hidden prompt 不匹配会破坏这份前提，拒绝也可能是配置变化而非模型替换；少量参考的单回合功效受限，多回合与官方重复调用都有费用。参考资格、配置或时点未闭时，保留未知身份、可信服务来源和原质量审计，不由一个 fingerprint 分数、同风格回答或未拒绝结果批准供应链身份与整体能力。<!-- source-family:SF-2026-ARXIV-2611-18104 -->

本人note拟：`SF-2026-ARXIV-2611-18104` — Daily2026-11-17；exact-v1§3/4/7安全test与普通closedvalidation/8–9必要，2+2+2=6，history/config-conditioned reference null差额深入。保exchangeability/固定score-horizon、singleturnpower界与16ref费、near-time未测窗口/FPR CI容>.05、baseline反侧及tool未执行；不采风格欺骗/规避优化或完整服务身份/供应链证书。未核artifact/复现；PRE/SAVE/fullselfread/same sole POST依本日实际记录。
