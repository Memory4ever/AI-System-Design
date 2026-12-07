# 08-14 首批准入与官方公告

窗口只覆盖 2025-08-13 北京自然日。2026-11-23 15:05 北京时间取回 [Wayback 定位原响应](arxiv-availability.json)，快照 UTC `20250813120311`，对应实际正文为 [arXiv 官方 CS 公告](arxiv-cs-20250813-official.html)。SHA-256 `89b70e160e85abc5792091cf290c6516f4eaec407973e9b496ca5c0da4e00356`；HTML 的 `Showing new listings for` 是 Wednesday, 13 August 2025。按 New/Cross/Replacement 三栏复算 415/50/270，735 个唯一 ID；规定分类 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 交集为 342/30/214。标题首轮窄键覆盖 KV cache、prefill、speculative decoding、training、quantization、tokenization、scheduling、RL、MoE、world model、alignment、long context、parallelism 和 serving，共 29/0/19，只是定路线索，后面须查与项目有关而不命中宽键的内容及明确重要修订。未用 Catchup。

| New 榜内序 | 约束、增量与待验选择 |
| --- | --- |
| #54 [2508.08343v1](https://arxiv.org/abs/2508.08343v1) | 多租户 adapter 切换改变开销 → 单节点按负载拟合驻留与请求等待 → 是否比全驻留或简单缓存更好，匹配哪些实际负载。后续 v3 改题并注明 workshop 接收，不用 v3 替当窗。 |
| #74 [2508.08424v1](https://arxiv.org/abs/2508.08424v1) | 规则词素切分直觉不等模型收益 → 同研究区分 BPE/Unigram 与形态基准，语法指标及内在指标分开 → 什么时候应按语言另换 tokenizer，而不是仅压 token 数。 |
| #86 [2508.08457v1](https://arxiv.org/abs/2508.08457v1) | 长上下文 KV 带宽高 → 把批内打包、预取和片上容量共同设计 → 何时靠隐藏搬运，何时必须另添暂存；明确模拟和实机的区别。 |
| #123 [2508.08531v1](https://arxiv.org/abs/2508.08531v1) | 低位宽并不必然让统一内存设备更快 → 加入反量化、ALU 与带宽 profile → 何时仅解决容量、何时改善实测生成。 |
| #298 [2508.08895v1](https://arxiv.org/abs/2508.08895v1) | 串行生成无法并行任意位置 → 训练和运行时分别识别结构化分支与衔接状态 → 代价从 token 依赖转到适配、边界与汇合质量。后续 v2 不回填。 |
| #351 [2508.09001v1](https://arxiv.org/abs/2508.09001v1) | 稀疏读取令长生成中的近似误差积累 → 增加 output cache，利用之后被取回的相关 KV 修订历史近似 → 哪些中间态可改，是否仍因果，输出是否重写。后续 2026 v2 不倒填。 |

代表排除：New #268 [2508.08825v1](https://arxiv.org/abs/2508.08825v1) 为时序预测的 wavelet MoE，题摘的频段处理与数据基线没有证明通用模型的专家路由或部署增量；New #359 [2508.09016v1](https://arxiv.org/abs/2508.09016v1) 为 training-free alignment 综述，题摘提供分类与回顾，未见足以改变当前选择的独立机制或反证。New #358 为半监督医疗图像分割，不扩大到医学正文。New #98 cardinal human feedback 与 #114 pluralistic few-shot 可能触及评价语义，作为待定向看题摘/必要方法的漏选反例，不计排除。

尚未进行独立准入、必要域审阅或 Books 处置。
