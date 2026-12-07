# 2611.18471v1 — Verification Transport

Do Verifier Judgments Survive Abstraction? Measuring Verification Transport for LLM Agent Evaluation；exact https://arxiv.org/html/2611.18471v1 / RAW_html_18471.gz，Mon16资格既有。2+2+2=6：nativeverifier正确不保证压缩/委派视图仍正确→固定trace/label的删除-恢复、sameviewrequery及审计-v新增provenance对照→分离证据可见性/错判/拒答，不只新metric。actual§3–4完整/§5主T1与T2及RQ文字/5.2/6–7、B1–3/C1和C3、E2–3/Fbootstrap/G必要；T2各cell只主表浏览不推未逐cell数字，未D逐字prompt/示例操作或全部附表CI像素/代码/复现。AgentDojo只安全aggregate，不展开利用任务。

APB250 designatedstep label非wholetrace；ATBench758/PRB441pair/AgentDojo754为eligiblematchedsubset，不是所有benchmark/全部triples同population。PRB单侧eligible可只改一候选，pair/orderlabel固定。抽象不是重跑agent：macro≥2completecall/result连续block、delegation≥1但**无实际worker**；compaction earlierblock替boundarymarker保最后call/result，不是LLM优质摘要和真实压缩同义保持。执行/groundtruth固定但证据确实删，不称全输入信息不变或只是排版变化；丢必要材料难判断属预期，贡献是controlledfailure/recovery而非所有抽象有害。

四protocol同backbone但不同可得证据/调用：direct1pass、Evidence需evidence-sufficiency无额外source、Agentic可请求原trace、Deliberative冻结Evidence D1再同view+D1审计D2无新provenance。Protocol最终native判也可变，因此VTFR分母**各nativecorrectsubset不同**，非同题公平因果ranking；不能“deliberation更不可靠”无切片/无等费控制。T0/structuredoutput不自动独立重训run/绝对确定。

VTFR只nativecorrect里abstractwrong或invalid，wrong-vnoverdict分账；OBA对goldclass宏recall把invalid算错，coverage另对象。RRR是已nativecorrect且abstractionfailed被恢复正确/usable，RDR是nativecorrect且abstractionstillcorrect被restoration损；不是全populationtruth或新增真实证据质量。Pooledsum分母非简单cellmean，benchmark和模型相关不算独立实验。Bootstraptrajectorywithinbenchmark保全matchedconditions，未实际所有intervalcell不补CI或显著性。

mainaggregateVTFRmacro31/deleg30.9/compact20.3跨28backbonebenchmark四protocol，不授实际系统风险通用率。Direct16.4macro-vDelib49.3但wrong15.8/no.7-v9.4/no39.9，拒答保守不是同“错误率”；Agenticprovenance37.4%与FCR/FRR只binarybench AT/Dojo。D2 BRR8.7/HRR28.5是不同conditioning分母，不当同任务net损19.8pp。Nativeperformance也受D2审计降，不能把全部变坏归abstraction。

restoration总85.5%且RDR5.2%，非100恢复/原judge真值；相同trace恢复原events未重新执行/修工具，requery-lossy-exact区分额外思考与信息回补。消融仅APB/AT两model，A25→A75四cell升而A50不全monotonic；counts是eligible语义atoms比例近似非同token/cost，ExactR更长/更多本身是实际预算。Requery22.5/24.6/33.1/30.2也恢复，故不是全部恢复只归provenance，Lossy/Exact受支持量变化不能唯一“fidelity”因果。当前构造marker与真实有信息summary不同，不能宣布tool封装/多agent部署必坏；raworiginal可得是假设，availability/privacy/retention需另核。

全部四协议/多stage/requests/原trace保留与重读、判分校准和独立评价费；论文未在必要域给全wall/token/硬件precision比较，NotDisclosed不补净速。拟NC唯一AGENT-MULTI-AGENT Ch82：actual169–198完整report-v再取证/保原trace与独立核验、两层义务/更强aggregator非支持、verifier粒度与history-vsummary/成本jointcalibration及终态-v过程链，已具体承载“视图会丢依赖，报告不代原证据/独立核验”；本篇固定trace删除-恢复是对这条具体责任的有限新验证，不要求追加指标族或把marker抽象写成真实性能承诺。不是已含本篇exactbenchmark算法，也不抹新证据；不为行政计数造Booksgap。标准6/具体NC待sole核，不预闭。
