# 2023-03-17 Daily：首批准入独立校准

复核者：主线程，非本日报作者。北京 03-16 的实际 [00:30:14Z 原榜](https://web.archive.org/web/20230316003014id_/https://arxiv.org/list/cs/new)文内是 Thu, 16 Mar，New 1–264、Cross 265–315、Replace 316–537；按[发现范围](DISCOVERY.md)核原序号及九个精确身份、摘要和具名来源，不将提交日当公告，不增加宽榜队列。

| 原稿 | 裁定及必须控制的证据 |
| --- | --- |
| #39 [R² v1](https://arxiv.org/abs/2303.08253v1) | 入：把可用数值范围变成训练期约束而不是部署时补裁。核低位下同骨干基础正则与极值/软极值、原质量，模型规模不扩展到 LLM；[同作者 Apple 出版档](https://machinelearning.apple.com/research/range-regularization)为 08 月，不是早于 arXiv 的证明。 |
| #47 [Chat with the Environment v1](https://arxiv.org/abs/2303.08268v1) | 窄入：把获取信息的动作作为外部观察，与依据该观察执行任务分开。限一般部分可观测任务与汇总结果，不使用实际机器人接口、动作实现、真实安全结论或媒体。 |
| #61 [PTQ for LLMs v1](https://arxiv.org/abs/2303.08302v1) | 入：作者比较实际分组开销下的有效位宽、粒度与质量，而非只比位宽标签；不要把后版标题、LoRC 等新内容读回 v1，不由质量结果许诺部署速度。 |
| #70 [VideoFusion v1](https://arxiv.org/abs/2303.08320v1) | 入：共享/逐帧噪声分解和继承图像先验分别核，控制帧、训练预算与生成质量；无真实环境预测证明，生成媒体不取。 |
| #168 [Few-shot IE reranking v1](https://arxiv.org/abs/2303.08559v1) | 入：小模型先筛难样本和候选，再由 LLM 重排，预算与候选失误分开。核同任务负例、困难比例、API 及输入费用；不是直接的 RAG 或实时执行承诺。 |
| #231 [ResDiff v1](https://arxiv.org/abs/2303.08714v1) | 入：低频条件下只拟合残差是可验替代，核相同尺度、预算或承认证据不匹配，以及 CNN/频域模块和采样成本。仅普通超分设置与汇总。 |
| #278 [Shared Conformer v1](https://arxiv.org/abs/2303.08343v1) | 入：多个粒度的共享与低秩编码必须把参数和独立执行深度分开。只核 WER/容量局部，无法以等模型大小推出端侧能耗或时延。 |
| #301 [Causal Speech Diffusion v1](https://arxiv.org/abs/2303.08674v1) | 入：只改卷积不能约束整段标准化，需验证完整信号链因果接口；不把 non-real-time 挑战当实时，限原文技术与汇总结果，不取语音或音乐。 |
| [Microsoft 365 Copilot 原发](https://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/) | 限发布证据入：源元数据 15:00:04Z = BJT 23:00:04；作者明确说预处理的 grounding、模型调用与后处理/应用交付，以及继承权限。可用来说明产品披露的责任分配，不能据此证明隔离有效、所有工作流实现、质量或性能。 |

独立近邻：#249 的确版题摘仍是 Socratic 模板及示例组织，未提出必须审的可归因对照。百度原新闻稿的本窗时间为 14:20Z，无可验架构或口径可作机制证据；不把新闻稿宣传当原技术数据。GPT-4 同核心不重报，撤回条目不发放正面证据。其余重要修订需与确版父稿继续定点比较；本回执不代 §6。
