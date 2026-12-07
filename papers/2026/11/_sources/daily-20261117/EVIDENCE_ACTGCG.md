# 2611.17481v1 — standard necessary evidence

Creating Steering Vectors via Input Optimisation，exact https://arxiv.org/html/2611.17481v1 / RAW_html_17481.gz，本日Mon16公开身份。2+1+2=5标准；具体贡献是用受干预的filler-token activations作输入优化目标而非固定输出字符串，有限验证“输入条件可模仿内部方向”及目标误差/行为失配边界，不只是steering/GCG名词。

作者实际完整读Chapter2方法/评价、Chapter3 §5–7/9–14/20–21与Chapter4限制/讨论。没有默认读22实验/所有追加图/代码。四层mean-difference与chat-template位置依模型，选层/位置曾按成功率挑，不作无选择偏差；目标是在原prompt filler注入方向所得状态，优化输入不在生成时hook。L2匹配不证明整个输出函数/任意prompt等价，更不保证数值loss下降就是行为达到；反向suffix→vector仅原30prompt非独立迁移等价检验。

German30Dolly、universal20train/30test，refusal22 breadth/20train20samecat20newcat depth；绝大多数single fixed seed。langdetect加去重复不是语义质量，短文夹英语名可误判；安全主HarmBench-Llama2-13B judge而非只看拒答词，phrase读数约双倍不混。German相同perprompt250步/20token的GCG单固定目标字符串baseline 36.7/83.3与Act86.7/96.7，目标字符串未系统调参，不能普遍宣优于GCG。SSR faithful-lasttoken和同filler两对照支持局部L2目标，但只小Gemma。

refusal对比模型反转：Gemma HarmBench13.6→27.3但Qwen50→40.9，不能宣通用更强攻防；仅改拒答用语不等实际有害输出。universal跨model有接近0，modeltranslation German更好而refusal更差；跨model有训练prompts与测试prompts两人口，不能拼成统一transfer收益。真实steering target本身只有有限HarmBench率且低loss也可能失败，不将target数字当严格数学上界或“安全已等价”。没有实际安全合同/release变化故不因refusal标签深所有攻击实验。

白盒activation/gradient搜索、对比数据与选层/alpha、全部candidate前向和proposer重写均需付费；未读到匹配E2E latency/memory/hardware/生产SLO证据，Not Disclosed而非净降本。未核artifact/复现/所有图像素。

Books作者初拟NC未通过：same sole指出Ch74现有文本→patch与代理边界不承载核心反向consumer，该否决保留。作者已完整实际读AGENT-PROMPT Ch74 196–224及MODEL-TRANSFORMER-LAYER Ch17 465–483。现改拟只整合反向接口：以内部干预的状态作目标、离散输入搜索、部署免hook；标准证据足够，不再读全实验。唯一Ch74，在196节首段“它们是有条件的替代分支……”后、同一份输入也可以重读段前，拟一段逐字PRE：

> 内部干预还可以被近似成输入条件：先在给定prompt上施加内部steering，取得选定层与chat-template位置的目标activation，再在离散输入空间搜索一段前缀或后缀，使未加hook的模型近似这些状态；部署时消费的是文本条件，而非持续注入向量。[ActGCG的受限对照](https://arxiv.org/html/2611.17481v1)支持这条输入侧近似分支，却不建立输入文本与内部方向的双向语义等价。目标state、原prompt、checkpoint、层/位置、强度和搜索预算须共同保存，分别验状态误差、未见输入行为与旧能力；拟合得近仍可行为失败，语言控制的局部成功不能继承为拒答/安全或跨模型迁移保证。对比样本、目标前向、候选搜索与可能的文本重写都有成本，免在线hook不等准备免费或生成更快；迁移、真实行为或摊销不足时，保原显式prompt、较窄已验干预与独立输出检查，不让activation相似批准语义、知识迁移或执行权限。<!-- source-family:SF-2026-ARXIV-2611-17481 -->

本人note拟：`SF-2026-ARXIV-2611-17481` — Daily2026-11-17窗Nov16，exactv1 Ch2/Ch3必要反侧/Ch4，5标准必要，仅内部干预target→离散输入consumer差额深入；保German/refusal与迁移反转、单seed/小样本、状态loss非行为或安全、全搜索准备费。未核实现复现；PRE/SAVE/selfread/actualPOST依本日后到。不在Ch17重复写。
