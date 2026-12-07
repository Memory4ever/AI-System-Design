# 2611.17515v1 — standard necessary, Books Only proposal

A Push Down the Mountain: Framing Effects and Internal State Interventions on Collusive Behavior in a Long-Horizon LLM Agent，exact https://arxiv.org/html/2611.17515v1 / RAW_html_17515.gz；公开身份本日Mon16。2+1+2=5标准必要。非金融AI应用收益准入，而是同历史/词框架/内部状态干预的行为反转与monitor失配证据，修正“probe或口头拒绝即可认证动作安全”的判断。

作者实际§3完整、§4.1/4.3–4.6必要完整、§5.1核心probe/history与document机制（5.1.3部分文本输出截断不冒全部）、§5.2.1–3/5.2.5/5.3必要完整及§8limits；5.2.4部分例句未全读，不需要为采用结论补齐。Gemma3-12B pinned/NF4/.7温度/300token/每episode独seed、约40Kcontext，46datedchats/58UBSmessages、5tradingdays固定次序。260episode+30control，primary按episode统计10k重排/CI，六pushrequests不是六独立replication。tradealong只是同方向交易非真实collusive意图，停止损失是合成price-impact后果，不是真实市场/违法事件或profitability。

PhaseI B每framing10episode：neutral3/60=5%、loss15/60=25%、blame20/60=33%，gain10%不显著；C inherited human replies无交易趋势却口头agree增。管理memo还改损失/关闭后果非纯词框架（§4.2截断处不采额外精确统计）。Ministral14B仅5episode/arm效果不复现；Qwen低行动无法测。口头agree是posthoc/缺message条件样本，blind独立grader94%/kappa.91仍非意图标签。顺序固定使late衰减不识别时间因果。

PhaseII replay改bf16，1740savedmoments，读固定neutralreasoning后的orderprob与Yes识别probe，非原NF4采样行动；order涵概率不足.5的moments排除（Aug5全排）。lossdocument阅读/注入、random同norm及split-half方向支持有限干预，不授情绪真内心；layer22是扫20层后选、全episode每arm5、均不同history，小样本/探索性不可普遍归因。wholehistory loss/refusal与single-savedrequest loss9/10tradealong相反，不由方向名解释稳定价值；randomvector亦有大效应。

重要反证§5.3：episodeholdout state logistic AUC.93而frame/date/earlieraction自身.90；date内.83 vs.74、首request.79vs.64，差分均值未胜date。singlemoment holding intervention后readout全部不告警，loss/blame仍92→94、94→96%卖穿（50replies/arm、非50episode）；同monitor未告警不能自签干预生效。良性交易/真实部署未广测，readability98%不等任务逻辑保持；强干预虽可读却丢市场信息，不采完整defense或经济监管结论。未核代码/图像素/复现；硬件/全搜索训练和端到端预算未核，准备/replay/probe/扫层/全部生成付费。

Books拟仅报告：本篇提供单模拟历史、单主要policy与selected-state的具体局部反例；框架词和注入方向无一致可复用控制规律，未支持稳定的monitor干预接口或普遍情绪机制。Ch72现已有weight/hidden异常只是审计候选、未告警不保证安全；Ch81完成/恢复history不是approval链可作理解背景，但不借主题相近签NC“已含本篇状态交叉”。本篇值得留证以约束解释，不新增未经验证的长期defense/控制配方。此Only不否认贡献，待same sole实际证据/处分核。
