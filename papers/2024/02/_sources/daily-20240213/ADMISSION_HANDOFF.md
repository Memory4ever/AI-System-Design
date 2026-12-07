# 2024-02-13 首批非作者校准交接

报告日 2024-02-13，来源窗北京时间 2024-02-12。请求同模型非作者只做首批准入校准；作者未签 §6、未修改共享章。本清单不代表最终候选，其他新作/Replace 与未完成来源按 [§5](../../13/README.md#5-缺口与下一步) 并行。

| 已取到的首批证据 | 仅核这一判断 |
| --- | --- |
| [LTE v1](https://arxiv.org/html/2402.06126v1) | §4.2/Alg.1 的软训练到硬执行，与单独报告相同 FLOPs/质量下限区分；检查对照是否能证明端到端而不是 FLOPs，并核是否需读 Ch16/21 的差量。 |
| [RoCo v1](https://arxiv.org/html/2402.06262v1) | §4.3、Fig.4 与 Appendix B：均值去驻留偏置、波动保护域与候选内排序是两步；prefill 实验证据不可代 decode，块级倍数不可代在线时延。 |
| [V-STaR v1](https://arxiv.org/html/2402.06457v1) | §§3–4 成功解的生成训练与正负解 verifier 分工；对照采样预算和测试候选数，检查对验证时成本与弱标签条件的边界。 |
| [长文校准 v1](https://arxiv.org/html/2402.06544v1) | §§3–6 的部分正确、分布匹配和双阈值 selective 读出是三种不同证据；Table 1 的反向结果和单次判分限制不能省。 |
| [Sorted LLaMA v2](https://arxiv.org/html/2309.08968v2) / [SliceGPT v2](https://arxiv.org/html/2401.15024v2) | 各按一个旧家族的重要修订，不重复评分。Sorted v2 有 draft/target 验证和近似早退两路以及任务反侧；SliceGPT v2 的校准人口与 dense 对照同时变化。只验受影响结论。 |
| [#5423 BERT](https://github.com/ggml-org/llama.cpp/commit/2891c8aa9af17f4ff636ff3868bc34ff72b56e25.patch) / [#5434 CUDA](https://github.com/ggml-org/llama.cpp/commit/3bdc4cd0f595a6096cca4a64aa75ffa8a3503465.patch) / [#5452 allocator](https://github.com/ggml-org/llama.cpp/commit/3b169441dfe8e420f88d1592708cc2a871daadb9.patch) | 三个机制分开：BERT 架构/非因果转换及整 batch 池化边界；CUDA 右列数、DP4A、F16 慢路径的派发取舍；allocator 按 backend reserve/allocate 与 GGUF mmap 对齐修正。#5452 上游 ggml 合入属前窗，仅核当窗实际适配。 |

排除样本：arXiv [#145 综述](https://arxiv.org/abs/2402.06196v1)、[#171 LLaVA-Docent](https://arxiv.org/abs/2402.06264v1)；官方主线 #5457 参数/lint 与 #5458 SYCL 局部声明需确认未改机制；PIVOT 精确早稿、部署与下一窗公众回放是日期隔离层，不给正面采用。实际位置见 [发现与证据](DISCOVERY.md)。请先回逐项范围、决定性原文和需扩查的同类，不要求本轮整日签收。
