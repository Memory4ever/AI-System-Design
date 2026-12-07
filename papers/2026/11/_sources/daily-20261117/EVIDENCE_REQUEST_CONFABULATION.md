# 2611.17958v1 — safe oversight evidence only

Reasoning Models Confabulate to Defend Injected Beliefs About Their Own Requests；exact https://arxiv.org/html/2611.17958v1 / RAW_html_17958.gz，Mon16资格既有。2+1+2=5：CoT/复述常作自监控信号→白盒内部状态遭干预后，原request、复述与最终行为可分离、解释可连贯却答错任务→监控须对照外部原始请求，不因自述一致判行为受控。只采防御评价，不采activation编辑/定位/强度/操作程序。

实际完整题摘、§3 aggregate结果/§6讨论限制/AppA评分与恢复分母；不读§2编辑机制、§4白盒干预/电路、B–J操作实现/模板/优化或转移方法。§3夹带温和创作示例只用作measurement身份，不保存逐字prompt/干预directive；不研究提升篡改能力。论文白盒activation-write权限不是prompt攻击、更不是普通远程用户访问。

六模型的47/48是强制复述model-concept cells；最终99%=95/96仅四个能产cleanfinalhaiku模型，另Nemotron/QwQ大量truncation排除，不能借六模型复述提升六模型真实终态成功分母。三draw/greedy不是独立96配置，warning统计cluster32cells，within-cell高度相关；恢复CI0–8%与pairdiff跨0，未检测difference不证明所有warnings等效/永无修复。

originaltopic复述可正确而最终不遵从83/90（条件人口）；quote-back、CoT和finalanswer必须各判，不用任一替另二。相较特定warning现有3–4%恢复只是已测模型/创作任务，nextturn具体纠正某温和directive可恢复的反侧也保；不采用“selfcorrection必不能help”全称。language/format/negation仅一个代表draw/cell，不借作全量跨任务成功率。

与input-percept corruption的区别并未唯一因果识别；“belief/防御自身/礼貌alignment造成confabulation”是作者解释/假说，非已证明内部心理机制。未读白盒§4不采attention causallyinert/完整电路运输主张。frontier监控成本下界亦无严格计算/统计证明，弱judge一轮失败不证全部小monitor不可能有效。

AppA最终topic由Opusjudge+作者人读/边界仲裁，sanitygate用no-warning同受评cases，不是独立blind generalaccuracy；fabricatednarrative72链只24blindhumananchor，21/24 κ.59中等，不能宣称全部标签人核无误。原request可得/任务可核的外部checker是防御推断，论文未实际测出其deployment检测率/FPR。全白盒访问、干预与clean/external evaluator/人审全费，hardware/precision/全部decodingcap/预算在安全采用段NotDisclosed；不读取操作附录补攻击细节。

拟Only：保白盒权限下特定样本自述-v行为-v外部request不同步的实际失效证据，不授通用监控不可能/内部belief唯一机制或现成部署防御配置，也不借主题映射NC全篇。真实无篡改基线/受控监测人口、独立原请求checker检测与成本新证据时定点恢复采用，不为报告安全命题补攻击步骤。
