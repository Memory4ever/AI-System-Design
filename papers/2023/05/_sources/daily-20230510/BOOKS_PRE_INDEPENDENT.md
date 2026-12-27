# 2023-05-10：Ch5 写前独立复核

复核者：主协调，非日报作者或书稿拟写者。实读 [OpenAI 发布页](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.html#sec-ablation-scoring)及[同源静态正文包](https://openaipublic.blob.core.windows.net/neuron-explainer/paper/index.bundle.js)（只提取文本，未执行脚本）。以经线性校准的模拟值替换单神经元，和原 forward 输出的 JSD 相比，再除以均值替换的同量并取 `1 -`；相同约 0.9 的相关分对应随机片段约 0.3、top+random 约 0.6 的平均替换分，不能转写成准确率或采样的因果解释。

[Ch5 实际证据阶梯](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强)已区分自然使用、必要、充分和唯一，也有后文的主动文本解释与留出激活相关。只准一短段补现书缺的、同一解释可先用便宜相关排序、再把预测激活代回实际模型并对均值参照的操作性差分；放一般 patch 段后，不重复阶梯或开发观察。保 GPT-2 单元、两种刺激人口、模拟器和尺度校准、额外前向成本与未知结论，不推出普适可解释性。仍须核实际写入与邻段；本回执不代整日。
