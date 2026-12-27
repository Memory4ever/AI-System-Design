# 11661 Resonate：实际增量最低投入关闭提案

当前结果：root实际必要原证/身份日期及1+1+2=4关闭独核PASS，本日formal53含该项。以下“待”是准备历史，不重开有效原证，不授DAY。

作者mar14_supplement，独核待root；第六完整题摘准入与Mar13 arXiv事件日已独核，不等Source。本次精确v1官方HTML GET200/177363B/2026-10-10T01:07:57.500771Z已保留[SUP_NECESSARY_11661.raw](https://arxiv.org/html/2603.11661v1)与结果文件。实际读完整题摘/署名字段、§2.1–2.3全式、§3.1–3.4/Tables1–4/直接反侧及Conclusion；正文作者排版分离姓/名，以既有abs完整Authors核身份，不补造作者。未核演示、代码、图像像素或复现，不扩所有引用。

## 原增量与评分

Flow-GRPO的MDP、ODE→SDE、Gaussian transition ratio和group标准化均正文明确继承已有Flow-GRPO，不给这些成熟机制另计DesignDelta。AQAScore的Yes/No归一化概率同样按既有方法；本稿具体增量是470M audio flow上online配置与替换reward的局部验证，不是新credit law或通用在线优于离线。PT→GRPO和CLAP→LALM反侧可能改变音频post-training的局部配置选择，准入P仍成立。**1+1+2=4，拟已关闭/仅报告，Books0**；不以已有主题、耗时或访问状态减分。

## 必要原证/限定

§2.2/B45–64 terminal audio reward共享到轨迹各step；SDE新增随机path和可求Gaussian likelihood是借用Flow-GRPO。连续式B60与离散均值B63的t/(1−t)写法不同，未说明时间重参数，不能由本稿认证唯一可执行sampler或完整实现正确性；不为低分配置遍历代码修式。§2.3/B71–74 LALM只给Yes/No两响应概率，不是细粒度token/action真实credit，single-token答案不等reward模型整条forward无成本。

§3.1–3.2/B77–81：3.7M/10000h预训、AudioCaps prompts、1000steps/G24/a.7/KL.04，rewardQwen2.5Omni而evaluationQwen3Omni是防同judge过拟合的局部措施，不证明human独立真值。主表TTA-BenchAccuracy1500prompts/25NFE只支持此配置，CU最佳不是Resonate；主观评价10waveforms×10专家，不当1500prompt全量human因果。hardware/precision、DPO数据制作和完整训练/总rewardcall匹配预算、重复seed/CI、onlineSLO为Not Disclosed/未认证。

§3.4/Table3–4/B84–102：DPO beta100，但没有闭合所有在线/离线总预算；SFT50K与GRPO1000不能仅由step等效算力。SFT的CU/PQ反退和SFT+GRPO仍不如直接GRPO可报告为局部结果，“wild音频导致overfit/限制exploration”是作者假设非因果隔离。LALMreward的CLAP .476低于CLAPreward .479，保留代理指标取舍；noise .9 AQAScore低于.7且作者提示reward hacking，不把较大noise/group稳定性称理论保证。AQAScore/human相关来自混合自测与引用人口，训练/evaljudge不同仍不授全音频humanalignment。

日期/重复门复用SUP_DATE_SIXTH root实际字段/normal批次Mar13夹证；当前exactabs没有具名先稿/撤回/重要纠错说明，visible版本不证明重要修订，不比较全版本。支持与关闭理由已足够，停止无关附件投入；正式表待非Source作者实际核必要原证与评分/处置，不授DAY。
