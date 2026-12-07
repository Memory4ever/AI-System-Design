# 2611.17527v1 — standard necessary / Only proposed

GraphScent: Calibrating Directional Relevance Signals for Bounded-Context Code Localization，exact https://arxiv.org/html/2611.17527v1 / RAW_html_17527.gz；本日Mon16公开。2+1+2=5标准；准入因caller/callee方向与局部score误校准的控制能改变图传播选择，不是新benchmark排行。

作者实际完整读§2.1–2.2、3.2、4.1–4.3、5.1–5.2及§7。211任务/86Pythonrepo来自public129过滤113与post102过滤98，20个只改modulelevel/new-symbol/nonPython等先排，不能推所有bug定位。post2025只repo disjoint/timestamp新，不保证pretrain非暴露；无context pathrecall也非训练污染充分排除。provided graph reciprocal/zero-degree等缺陷与runtime AST变化分别验，静态PPR仍输BM25，图更连接不等自动有用。

核心在线从BM25prior作24statelessprobes，对离线outrepo（public LORO / 新repo冻public表）四档score用relation-v-far LLR、degree damping与有向caller→callee/scope→child传播，最后top6 listwise再一call；代码邻居方向label叫called_by是relative-to-target角色，不能误写成从callee逆行扩caller。LLR叠加是启发式，相关节点/复用信息不保证Bayesian calibratedposterior。phase0.55阈值是线性diffusion simulation域/固定rubric拟合，不普遍phase transition。

parent maskedgold与headerdoc、span-disjointcaller/callee、BM25/length控制支持局部结构信号，不证因果rootcause；统计按taskcluster、非独立节点。E4B noisyscore可受LLR益，12B FixedDir44.1>Graph41.7，31B NoGate44.5>Graph43.6；31B hard23.4vsBM12.8局部CI[2.1,19.1]支持hard条件，overall仅1.9–2.4point。发现Found/Top6/commit分开，GraphPW36与LW43.6不把listwise额外call算无费；2hop有反退、No2Hop达26.2>Graph21.5，不能宣全部组件最优。

单Gemma4 E4B/12B/31B w4a16、vLLM.19.1/H200 NVL、T0/thinkingoff、≤60linesfolded，每task25calls输入15.2–18.9K/输出225，GPU20.28GiB等仅受测负载，stateless清KV不等整链免费。离线图+BM25 EPYC9575F median.17s/P90 1.48s/max7.94s、calibration/所有评分/listwise另费；无完整repairSLO/端到端patch成功。ASTRipple只漏改referencefile recall非testpass，本稿不采用§5.3未审精确效果。fine-tuning邻居scent0.570→.536与thinkingon parse100→96反侧见§7，未泛化多训/推理有害。未核代码/图像素/复现。

Books拟Only：有用的具体结论是此Python/folded-view/rubric/三scale下directional LLR选择及其反转；尚不足把0.55、LLR权重或callers优先设为长期图检索原则，不把heuristicposterior写成概率保证。普通结构检索/证据支持规则无需用一套有限code search配置替换。保本报告controlled evidence与反侧，不为新controller组合加一套独立知识owner或配方；小模型/局部负结果并未被排准入。待same sole实际证据/Only核。
