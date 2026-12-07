# 2611.17563v1 — standard necessary

Benchmarks Don’t Talk Back: Learning Through Self-Disagreement，exact https://arxiv.org/html/2611.17563v1 / RAW_html_17563.gz，Mon16本日公开。2+2+2=6标准；准入是终局/初稿正确不自动保证遇挑战会hold/yield、verdict与合成answer的具体分责controlled evidence，不是17模型新榜。

作者实际§2/3核心目标完整（一次输出仅中间设计重述截断未依赖）、§4方法/主要T1/T3/§4.3及§5完整必要（§4.2分解中间未全呈现，不采精确skillterm因果数）、AppB完整。未遍历A–R/代码，也未宣全部SCoRe实现独核。训练同一policy先answer T、隔context生成opposition A、再判A答案verdict+finalS；只T/S作优化，A inferenceonly/noGT。共享weights更新仍可能改A分布，不由无直接reward宣challenge必不软化，固定externalchallenge与frozenbase有效支持只实测域。

reward exactanswerGT核T/S、verdict核对A答案是否正确，非critique逐句真值；capitulation与stubbornness对称罚，bothwrong finalreward倍数、formatfloor及initialanswerreward保。挑战有content-v无content对照也同时去掉contentdependentreward，不把差额唯一归文本意义。offline32sample frozenbasepass(0.05,.6]筛476/2629训练，327val不筛，题目支持选择限定。group8/globalbatch128/8B200node，QwenT1/其他T.7、familycontextlength12K/8K；主要三trainseeds与8samplingdraw分开、扩四model仅2seeds。

主九benchmark Qwen50→55.9、Gemma19.9→37.8为challenge后非singlepass纯accuracy；frozenexternalfirstanswer+sameantithesis对照限制challengepopulationconfound，仍只checkableanswers。Dprobe same327×17相关不是5559独立问题；cap/stub报告全gradable人口非各risk条件，和§2条件holding/yieldrate不混。AppB只初/终均可grade样本进分母，parsefailure不能不计全请求效用；没有全gradable/excluded计数则不授allrequest成功率。artifact称pretrain overlap同items“cancels”不能采，训练可重加权记忆，paired差额不等无污染。

各arm主要250steps，Accuracy/Revise275exportexceptions，Gemma早converged，不是全生命周期matchedcompute；同GPUallocation/steps也多turn/token差，Maj64不等训练费对照。APIchallengerproviderdefaults异，benchmarkmacroCI/seedCI各有统计人口。Jury三frontier对121放弃正确样本仅再标不等外部truth/推理因果，未读完整G不发布其更多细分。Exactverifier强监督、singlechallenge主测，不授开放域自监/无需更强任何监督。训练/反对生成/筛选32样本/verdict全部费，未核吞吐wall/SLO/代码复现。

Books拟NC：复用作者本轮实际完整读的Ch31 570–586/700–714（文本未变）：初解/检错verdict/修订与末端成功各自标签、同角色输入condition的GRPO、共同错误与独立终验已有承载。本文特定selfopposition sampling/对称罚/formatreward为有限实现，不能由reused verifier宣critic真推理；不新增必须采用的完整自监督配方。`TRAIN-RLHF` Ch31具体已有覆盖，非已有此exactrecipe；无写入，待same sole实际核。
