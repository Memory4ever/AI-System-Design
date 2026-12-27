# RTL-HQI：exact-v1实际最低增量关闭提案

mar14_supplement准备，仅Mar13 BJT。完整题摘准入与root七精确v1日级身份/日期独核复用；[SUP_SOURCE_REM11_11287.raw](https://arxiv.org/html/2603.11287v1) GET200151010B/2026-10-10T03:28:02.199963Z。实际完整题摘、§3 B30–50全部gate/公式/身份与§4必要B51–76 T1、B86–99真实fail判别与直接限制；没有逐像素读heatmap/费用图，无代码或复现，也不倒灌currentv2变更tier。v1 header的2018会议/placeholder DOI是未填写模板，不作早稿出版证据。

拟1+1+2=4/已关闭/仅报告Books0，非EX/NC。通过simulation不等可综合及QoR的本问题→同Yosys/库/参考流的HQI配方＋修正top-module解析/诊断分型→局部RTL评测recipe。Design1只给本具体参考归一权重、gate与failure标签接口，不借成熟多gate/verification≠implementation或best-of-five≠single成本加重要机制分；Reach1局部RTL-code evaluator；Durability2限评价身份/单次与oracle挑优分母的可复用受限命题。未建立新综合/语义verification机制或training-data组成因果。

176有gold任务计quality/26无有效gold只计coverage；202全population不能作HQI分母。HQI=min(100/cost,100)，cost=.5 area比+.5 delay比+.1 excess-warning；100封顶包括比reference更好，不是精确parity。best-of-five max与五次均值差可标有限采样差，oracle max不等已部署selector质量；重采样/综合/模拟/reference维护全成本付费。pass率百分比减HQI分数的7.5/15点不作同单位效应或15%硬件部署退化；bench-test通过不认证功能全正确/实际place-route。

真实fail定为Icarus通过但Yosys失败，RTLLM task模块名解析修正分开evaluator error。正文195 failures与59/50/41各30.0/25.4/20.8%对应约197标签而非一致195唯一分母，protocol未在所读文精确解释多标签；保留事件/标签单位，不补造计数实现。32模型×202×5=32320 attempts中195 synth-fail不是全部失败率，前置syntax也会退出。0组合loop/multi-driver只属该诊断器样本，不证明模型总能避坑；30s timeout限预算，access类型差异不识别私有训练数据。主文4.2所谓releases可靠改善与其73.5→72.2/80.8→74.7不单调，未来rank/synthesis-grade训练建议不采因果。

Nangate45＋另两库rank相关仅同通过样本；post-synthesis area/delay不等place-route/timing closure。OpenRouter同prompt不使model/hardware/precision/provider后端matched，metadata不可推全服务SLO。single-turn/有限tasks/未测systemintegration、analog/floorplan与真实hardware均明确限制。必要日级公开门已核、无具名有效早稿；以上最低处置待非准备者实际必要原证评分核验，不需owner/PRE。
