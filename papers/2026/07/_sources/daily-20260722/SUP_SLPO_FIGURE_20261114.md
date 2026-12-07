# SLPO：Jul21官方方法图实际审阅

精确图源：[immutable head main.png](https://raw.githubusercontent.com/ModalityDance/SLPO/f186f305586c6863c9bee6ca2f5fc6d54cb723ae/docs/assets/main.png)。与[同head官方core](SUP_PAGE_SLPO_IMMUTABLE_CORE_20261114.json)及[托管平台时间原件](SUP_SLPO_PUBLICATION_TIME_20261114.json)合用；不是后到arXiv正文。shell urllib成功取回PNG 1,365,443 bytes、6288×2504；PIL内存缩览后实际看图，无文件下载替换原件、无代码运行/训练复现。

图中候选latent轨迹在不同长度STOP后生成答案，由verifier给组内advantage。联合目标把latent-transition surrogate log likelihood、first-stop event log probability及answer-token log likelihood相加，再乘advantage；first-stop写为P(τ)=ρ_T乘先前各步(1−ρ_j)。图不证明MC-dropout diagonal Gaussian等于真实latent density，也未提供无偏gradient或quality/compute保证。页面说明coldstart由各candidate length的可验证答案正确性监督stop gate，随后RLOO/GRPO；COCONUT/CODI阈值0.6/0.7仅版本配置。

本次只采用官方机制提案及公开身份：页面无量化结果表、matched预算/对照、hardware/precision、完整训练/推理费或置信区间，不采用其Acc/Pass@k改善宣传。Only6，未把后来2607.19691的数据倒灌Jul21、未遍训练代码、未提出Books缺口。
