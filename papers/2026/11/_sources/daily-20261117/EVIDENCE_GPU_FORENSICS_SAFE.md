# 2611.18272v1 — safe evidence quality and measurement limits only

From Bytes to Behavior: Request-Level Attribution from Live GPU Hidden States；exact https://arxiv.org/html/2611.18272v1 / RAW_html_18272.gz，Mon16身份既有。2+1+2=5，仅安全授权取证/防御证据评价采用域：live读数看似不改模型→byte fidelity与observer intrusion/semantic inference分层→不能由实验对齐签现场中立、行为真值或通用平台覆盖。未采用获取隐藏状态、调试attach、地址定位/selector优化/读内存步骤及任何编辑或规避，未读§IV具体方法。

实际§III权限/取证前提、VII完整伦理/限制、VI-B–D聚合fidelity/probe结果与VI-Eoverhead。一次提取连带VI-F平台段后半selector描述，未采用/不保存其操作细节，后续不展开；仅其高层“eager-vdefault采集路径不同，defaultgraph归因未隔离”作配置边界，不补执行recipe。源码/环境/复现均未核。

要求localdebugger privilege，不是远程任意用户/无权限访问；openweight/publicdata受控实验，不提供绕过权限。§III称未修改/取证neutral，VII-B自己承认attach改变执行状态，**non-modifying不等non-intrusive/forensicallyneutral**；byte-reference仅实验室同条件可比，现场无hookreference不能独立证明字节真值/无污染。结构shape、计算state、behaviorinference三层证据分别计权，不以较强前两层替行为层背书。

33models/9arch总体覆盖是作者实验包，实际最大3.4B+一个4bit7B，4bit7BMoE受8GBmem限制未跑；不是所有modernLLM/runtime支持。batch1/fixedlength/限定precision，dynamiccontinuousbatch/varlength与TRTLLM未tested不能写failed；未独核全33逐模型对照。某些engine实际读规范化输入而非rawresidual，不能无条件同名hiddenstate。

VI-B controlledQwen0.5B/eager228rows在比较对象上byteexact不interpretability。VI-C exploratory71prompt error15.5%CI[7,25.4]、another157error4.5%，非preregister/generalerror。VI-D142freshprompt按length挑选/greedy32tokenprefix keywordlabel，103refused；frozenprobe/cv选层在prior228，AUROC.876CI[.808,.929]/balancedacc.777CI[.696,.855]，FPR.282CI[.143,.436]/FNR.165/ECE.160。标签仅“该模型回复开头拒答”不是harmfulness/实际安全/内部意图，selectivecoverage高acc不认证未选人口。HarmBench18宽CI/keywords漏变体、同0.5B单Turing/短prompt局限保。不采用任何具体unsafeprompt或refusal方向读写策略。

VI-E默认无采集prefill9.6–10.7ms、collector157–163s/prompt，约15000×，不能仅引§III/VII46–192×泛称低开销；不同配置/定义分开，不自修成同分母。未time eagercollection/memory/decode/batching；6prompt×5length开发测试只结构匹配，非accuracy外推。图重放配置下原路径不见事件是可见性边界，机制仅推断未受控隔离，未写测试/操作方法。

拟Only：可保权限、observerintrusion与结构/字节/行为证据分层的有限防御测量结果；必要安全评价足，不采用采集机制或可复用定位recipe，拒答probe不成为部署安全监控或取证证书。不是将安全标签自动深审/制造Books缺口，也不声称当前章已承载整个collector。若要重开实际现场采用，需独立授权/完整性与平台适用证据，不能由此报告授访问权限。
