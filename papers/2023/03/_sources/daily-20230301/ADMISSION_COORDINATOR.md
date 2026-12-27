# 2023-03-01 Daily：独立首批与重要排除

复核者：主线程，非本报告作者。只核北京 02-28。实际复核精确 v1 提交、同 DOI `arxiv.content/findable` 登记（九项 02-28 02:15:16–02:43:14Z），均在 EST 周五 cutoff 02-24 19:00Z 至周一 cutoff 02-27 19:00Z 的批。最早公告 02-28 01:00Z。实际旧 cs.CL 和 CS 榜均为 Mon 27 Feb，联合不消除当窗原榜/Cross/Replace 缺口；见[当日原件](DISCOVERY.md)。

| 原件 | 独立准入及证据边界 |
| --- | --- |
| [SpikeGPT](https://arxiv.org/abs/2302.13939v1) | 准入。时序状态与脉冲激活如何减少估算算术可核；事件计数、器件能耗模型、普通 GPU 端到端测量分开。 |
| [Diffusion-BC](https://arxiv.org/abs/2302.13335v1) | 限仿真的训练目标准入。不将扩散专家先验与上线每步直接生成动作等同，核普通算法对照与覆盖/实际数据费用。 |
| [Kosmos-1](https://arxiv.org/abs/2302.14045v1) | 准入确版为并训文本/图像交错与因果预测；同时查未变对照和 OCR-free 条件，微软正式论文年/月字段不能证明更早公开同版。 |
| [Grey Area](https://arxiv.org/abs/2302.13439v1) | 准入测表达不确定性及其干预效应，受测 QA 中措辞与实际校准不一致；不从更会写概率校准扯到可靠性。 |
| [Semantic Mechanical Search](https://arxiv.org/abs/2302.12915v1) | 窄入普通遮挡情形的语义选择和知觉优先级证据；只核指标及几何不确定性，不指导实体执行。 |
| [Long Video Localization](https://arxiv.org/abs/2302.13372v1) | 准入粗候选筛选与细定位分工；核召回损失、候选数、基座和实际算量，不取视频。 |
| [Systematic Rectification](https://arxiv.org/abs/2302.14003v1) | 仅准入防御性聚合指标和与固定词面策略的差额；不读触发、绕过样本或方法，不授普适防护。 |
| [Private Diffusion](https://arxiv.org/abs/2302.13861v1) | 仅准入合法使用的数据保护、预算与普通 CIFAR-10 聚合，训练费/采样后处理分开，不读临床资料、反推记录或绕过。 |
| [Behavior Tree](https://arxiv.org/abs/2302.12927v1) | 窄入让规划产物具有树形接口和局部验证；只核普通离线模拟和布局，不复现实物设备或权限执行。 |

LLaMA 2302.13971 v1 的 arXiv 公告联合界在窗，但 [Meta 同题历史回放](https://web.archive.org/web/20230224160919id_/https://research.facebook.com/publications/llama-open-and-efficient-foundation-language-models/)显著早于此窗。发现所列变化是来源归因及有限评估措辞，不以现存 PDF 字节证明历史部署或涨点。先排同核心重报；若有真正新增实验或原稿独立定位再定点恢复。FAIR 实读首页、Load More 回跳及较早同款均需分开，不采受限实现。后续待作者证据和日级独立。
