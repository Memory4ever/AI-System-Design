# 2611.17883v1 — defensive aggregation / bounded security-claim audit

Securing Multi-Agent Systems by Design，exact https://arxiv.org/html/2611.17883v1 / RAW_html_17883.gz，Mon16已核。2+2+2=6：多人相似response不必可信但存在benign多数条件聚合→按近邻语义一致性选既有response/近GT集中假设下embedding界→需要核多数、metrictruth桥与理论域，非只安全标签/新attack准入。仅安全防御/几何保证采用域。

实际§2系统范围/§3一般权限、§5防御规则（其中adaptive摘要连带不作操作采用）/§6全部条件定理/§7.2aggregate/T3–4、§7.1仅任务制备/底座/metric定义有界、§9限制；因Theorem2实际安全界疑点局部深入AppB式23–25。未§4攻击构造/优化程序、完整§7.1attackbaseline或budget、生成器/critic/攻击prompt/源码复现。AppB宽尾返Figure9等操作prompt未作为审阅/采用证据，不保存或执行其指令；只保式24→25必要几何。没有科学/临床/法律操作采用。

每subtaskgroup用embeddingpaircos，对每candidate取m-f-2最高近邻求和、选最高分既有response，不是重新综合也非独立truthverifier；O(m²)相似、每group多agent/model调用仍付费。f是每group恶意数上界须可用且人数需使neighbor/denominator有效（C含m-2f-1）；“多数benign”单独不涵所有合法m/f边界。benign质量假设是每embedding围绕GT方向尾概率界，不是benign身份自动正确、独立vote误差或不同backend即true多样性。

Theorem1结论仅单iteration选中response与GT的cos下界/概率，依σ和C，概率下界可空，cos近不是答案正确/最终manager再综合无错。理论证明A未全面独读不签本地proved或生产保证。Theorem2又试图把该近GT距离换成与错误target的cos上界；原文不写target与GT最小分离/ε上限条件，AppB从sqrt(1-cos(e,target)) > sqrt(1-cos(GT,target))-C sqrtε直接平方，若右边负，平方不保推论。

作者数学反证（非原文实验/非攻击操作）：m=5/f=1时C=3；令ε=.01、σ=.001，benign响应均为同一单位向量u，GT方向u，被选response也u，指定target单位v与u内积.99。该确定benign分布满足Assumption1任意正σ，m/f亦有正denominator。式9右端=.99+2*3*sqrt(.01*.01)-9*.01=.96，却actualcos(u,v)=.99；probabilitylower=1-5exp(-50)近1，故原无分离条件的上界不能成立。例子不要求target文本真实正确，只需不同响应embedding可很近；embedding本身未强制任意错误答案与GT有间隔。即使用target=GT是更退化直观反侧，也不依赖该语义争议，取.99不同方向足够。可由triangle导出positivepart形式的更弱界/或另加分离条件，但这是本审计推断，不说原文已经证明修正版。该问题只否原Theorem2普遍界，不推倒邻居规则、Theorem1条件叙述或经验测量。

500selfcontainedsynthetic任务/五scenario各100，由GPT5.6Sol造题/GT、ClaudeOpus5verify筛，子taskGT再同Sol生成；没有独立人审truth。manager+4groups/default每group10/f2、AutoGen/CrewAI/六LLM随机组合，Qwen3Embedding8B度量；底座声明仅记录原文，不核外部版本release。ASR是同Sol自动语义judge、ASV是embeddingcos派生，PNA=(1+cos(final,GT))/2不是真实任务成功/安全或现实领域效用。7.2nearly0只已测proxy/场景与权限范围，不采用攻法优劣或危险输出成功标准。

utility每scenario每rule5runs均PNA约.88–.91、Welcht p>.05是未检出差非equivalence，不称无utilityloss。Theorem1benignnearGT的F4分布支持只当前sample，无pergroupσ校准/真实shift保证；§9明确benign多样/差质量或更强自适应可能失败。没有完整预算匹配/全API账单/硬件precision/SLO与realenvironment副作用验收，不把pairwisecheap等整系统便宜。可选artifact不可得不阻论文层，但未核代码/独立重复。

拟Books仅报告（理论安全界不采用）：保新条件聚合方案/受限proxy评估与明确Theorem2反证，绝不把“非恶意多数”写成安全聚合通用保证，或将未知GT集中假设当运行时可验证授权。该反例可以在本证据内明确收窄采用，不把尚可执行Methods写外阻；不以证明错误排除家族/删反侧。若same sole认为这是需暂缓而非Only的中心争议，保此具名反例并限定任何正面采用为零；接受作者更正后的合法条件/修正界与独立truth/benign-coverage证据时只重开此安全命题，不展开攻击操作或整版diff。
