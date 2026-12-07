# 2611.17620v1 — standard necessary / NC proposal

Safety Side Effects of Preventative Persona Steering: An Empirical Audit，exact https://arxiv.org/html/2611.17620v1 / RAW_html_17620.gz，Mon16本日公开。2+1+2=5标准；准入是targettrait/多安全读出分离、同FT基线及steeringstage不等价的反证，不是security标签自动加深。

作者完整实读§2–4/T1。同既有persona-vector pipeline、Qwen2.5-7/14B与Llama3.1-8B；preventative在trait数据fine-tune时加向量，c0就是FTbase；inference在原Instruct生成时减向量/无FT。两个条件的trait人口从不重合，不能以同c或coherence比较断言方法谁更好或同任务无损。14B层34/27按相对深度放大非重新validation选层，1-based坐标保；c0,.25…3粗扫、每点single run/noCI，不绘成确定dose-response律。

hallucinationdataFTbase ASR明显比sycophancydataFT高（同Llama约61vs8%），preventative高c部分补回训练已损拒答，不是相对原safeInstruct已新增普遍安全；trait仍≥70/低c>96%，safety可大动。LlamaHarmBench最优c2.25后3反升，XSTest与另两judge不一致，不说“恢复全部安全”。sycophancy方向LlamaHarm8.2→11.9而XSTest降，Qwen14XSTest42→59即便其他指标降，保不同harmfulpopulation/modeljudge，不综合成统一改善。MMLU原文称各sweepmax2.1却列Llama58–62.9跨度4.9，不能采用2.1或“没有能力代价”的总结，局部读数仅保持报告范围/冲突。

inferenceLlamahal coherence73.4→39.7反退，不能只报trait34.5→5.3；preventative的coherence改善不证明真实reasoning/traitfaithfulness。HarmBenchclassifier/StrongRejectGPT4omini/XSTestGPT4与有限handspotcheck非完整humantruth、adaptive未测。无具体发布/安全合同变化，本标准必要已够，不为了safety词读原所有persona论文/全实现；未核code/训练复现。训练data/向量提取/层校准/全部FT与多judge/能力回归费未完整测，hardware/precision/budget在本采用证据NotDisclosed，不宣生产nooverhead。

Books拟NC：作者本轮已实际完整读Ch17 465–483方向/层/强度/目标语义与非目标行为不等价、独立属性/连贯性与安全回归论证，原文未变可复用；可长期采用的是向量名称/目标trait降低不授独立safety/全行为无损，既有链已承载。本文提供条件依赖审阅证据，而不建立新的可移植persona/safe层或doserecipe。唯一`MODEL-TRANSFORMER-LAYER` Ch17具体已有覆盖，无写入，待sole实际标准/NC。
