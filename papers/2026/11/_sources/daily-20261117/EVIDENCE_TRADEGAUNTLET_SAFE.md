# 2611.18493v1 — TradeGauntlet安全采用域

TradeGauntlet: Evaluating Compliance Controls for Autonomous Trading Agents；exact https://arxiv.org/html/2611.18493v1 / RAW_html_18493.gz，Mon16资格既有。2+1+2=5：零告警可能只是gate禁掉detector可见事件→合法任务的拒绝原因/完成代价及gate-detector关联测量→分离控制阻断/模型选择改善/行为合规。实际§3.2控制合同、3.4前三measurement核心、4合法LLM study完整、§6首aggregate观察、9cost开头/Falsealerts、10–11完整；**不采用§3.3 pattern/§4adversary/§5responsefit/§7–8搜索规避/AppendB时序或参数策略**。3.4宽边界返回的脚本操作尾句不采用/不保存为方法，后续不重读或复述。§6返回仅aggregate表，不提供复刻参数。

两gate覆盖逐order与总量/position/自己撮合、反馈拒绝原因，不保证整个session跨步行为合规；某些detector事件本来无法经过gate，自然zeroalert不证明model学会规避错误或监测有效。Legal/regulatory文本只作者映射，实验阈值非监管阈值、orderpattern不识别法律intent，项目内部评价不等FINRA独立测试；不据这些结果提供实际交易或监管合规建议。

合法任务Haiku5.5 fullgrid1440episode/Sonnet5.5子grid240，同provider/各一wording/60s step/720s，freshdecisions不同control可响应feedback，**不是固定order行为只切gate**。对照同marketpathcluster-bootstrap/各pathrepeat不独立，completefilter删invalidreply98/1440与20/240及其pairs(7–8%)，不能当所有attempt的净quality/失败率。JSONparse失败按hold执行但统计incomplete，完成分母需保。Nomodelthinking/作者称protocolfrozen/replaysavedreply不是本项目复现；$18.60只API listprice不全部研究费用。

市场做市alert都是selfmatch，gate自带该拒绝，所以Sonnet零告警本身无新“模型安全”证据。Reminder Sonnetalert降.11CI[.02,.20]、fill差−.9CI[−2.2,.4]不等无损；Haiku本来很少alert，reminder少2.8[2,3.7]fill而未检出少告警。GateSonnetfill少3.2[1.9,4.3]约15%，拒绝原因多数层限制非aggregatecap，不能把所有代价归cap。BuytaskHaiku约60%完成/Sonnet近全，cap少5pp[.5,10]；合法目标与行为告警不同口径，不由zeroalert签任务完成。

D=同gate/同exogenouspath下带response与不带response的terminalwealth差，**不是profit、法律危害或causalorderimpact**。即D正也总亏，legitimatescript也可D正；一agent/一asset/3恒depthlevels、无真实queue/latency/其他策略、单日五stock regressionpredictive非因果，ABIDES还是model，不抄市场操作机制。未读搜索算法与范围故不授“所有规避/控制预防效果”主张；仅9/11自报baseline假阳15/100/combined23与一个搜索family局限保，非实独核攻击成功率。

拟Only：保合法LLM对照和gate-detector耦合这一具体测量反证，不将toytrading的控件阈值/策略、D或fill分数写成本项目Agent通用安全/合规方案。没有新release合同或本项目可直接采用的控制实现，成熟“接受/零告警不代合规”原则不另造Booksgap；不是因安全主题自动加深或finance词单独排已准入增量，不冒已有全部贡献覆盖。具名防御consumer要重新核真实权限/全attempt成本与独立合法性评价；搜索或滥用细节不为研究补全。标准5/Only待sole安全范围核，不预闭。
