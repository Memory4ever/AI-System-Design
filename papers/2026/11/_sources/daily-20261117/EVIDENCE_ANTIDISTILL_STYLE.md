# 2611.17772v1 — standard necessary / defensive general evidence

Antidistillation is Cheap: Lightweight Distillation-Resistance via Stylistic Corruption，exact https://arxiv.org/html/2611.17772v1 / RAW_html_17772.gz；Mon16已核。2+1+2=5：teacher末答相近不保证studenttransfer相近→activationstyle的bounded结果改变语义utility-v可蒸馏证据区分。安全域只读防御原理、权限假设/评价与限制，不展开adaptiveattack/改写操作，不保存逐style注入preset或施压prompt。

实际§3–6必要、D的student训练/随机性与filter口径、E硬件、I制备费/K吞吐口径；未读C攻击方法、F/J逐字生成模板/样例或其余图像素/代码/复现。黑盒textonly无logits；可靠上游detector完全假设、本文不测classification。所谓benign输出不变是分支未激活的合同/不是误判域实测；FN给原输出、FP伤benignutility，不能由“目标防御”授生产安全合同。CAA成熟原理复用，本文sequence聚合/风格路由为有限接口，style对比的语义仍可能改错，不把normscaledactivation当保义数学保证。

单gemma3-12Bteacher、四students Qwen2.5/Phi4mini/Llama3.1/Qwen3，单A600048GB/vLLM teacher/PyTorchHFstudent。反应迹Base温度.7/style.9、200pair/style跨GSM8K和ARC，layer/intensity选参/输出检查存在，向量pair未按答对筛选。训练student3epoch/batch1acc16，生成max2048/数学4096；训练前去loop/无finalanswer，未披露按style后保留数/token量是否一致，不将质量降全归styletransfer/等token预算。原文无多训练seedCI，不称统计显著/全family scaling规律。

数学zero-shot answerforcing，MATH500仅scalarGT子集不是完整500标准测。相对Base蒸馏输出的student降幅GSM约6–11pp/MATH约6–12pp，teacher本身也降约2.9/2.7pp；并非保证原teacher所有能力保留或student低于未蒸馏初始模型（未给该对照）。单style异质/混合不等最优，不能因四student都下降签任意futureextraction。部署perrequest metadata路由与D实验固定一次seed/均匀dataset模拟不同，未实际试对手重复query或部署随机性安全。

§6已明确强normalization可大幅削弱保护，未展开其操作/数值；当前证据不授adaptive鲁棒，无需读攻击附录找安全保证。风格naturalness主观inspection/格式末答proxy，不等独立blindhuman fluency/semantic全验。Task/学生/训练filter与teacher错误、token长度变化是关键替代解释，保结果本身不把其无效化。

I列四style39.7/66.6/61.7/66.2秒+base47.2秒，合计口径与“roughly200”不严格齐，不采用统一制备秒数；预先生成contrastive响应/调style与全部student训练费不能忽略。K仅5GSMsample token/s图，文字称alllayers而D每style有限layer，未读图像素，不能签零latency/完整E2E/并发/同输出tokens下净费；precision/batch/concurrency/tailSLO必要处Not Disclosed。decoder每token添加较轻不等style多token免费。

拟仅报告：有条件teacher输出风格与student学习分责的局部证据，长期原理不是CAA本身；尚无将检测、teacher错误/数据选择、完整内容与适应对手共同闭合的稳定部署选择，不把保护标签或“cheap”提升一般模型资产防御recipe。不声称现书已有此exactstyleantiKD，也不为新威胁名制造机制gap。重新采用需具名consumer/同训练人口与teacher质量控制、必要防御与正常用户验收，不默认阅读全文或攻击方法。
