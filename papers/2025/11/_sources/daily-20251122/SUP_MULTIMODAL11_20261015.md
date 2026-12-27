# Nov22 多模态十一题摘

作者Noether；本日原abs/receipt全title/AB/comments/history实际逐项读完，5v1/6current；不是11正文/重要修订。来自已观察有限题名，不扩新发现。

| 精确当前原件 | 决定与具体新增 | 边界 |
| --- | --- | --- |
| [16990v1 Senti-iFusion](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2511.16990_20261015.html) | P：估计integrity→按完整/质量分配completion与dominant modality，处理不预知inter/intra missingness | completeness估计不是可信度真值，重建一致不等恢复缺失原观测 |
| [16917v1 UniModel](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2511.16917_20261015.html) | P：text画成RGB，理解/生成均pixel-to-pixel rectified-flow同骨干/任务embedding，改变tokenizer/双向模态边界 | cycle consistency不授语义正确/完全消除模态差，不采通用智能 |
| [16423v1 TOFA](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2511.16423_20261015.html) | P：class-specific hierarchicalBayes prototype及全局text prompt对齐/weight校准的one-shot个体适配 | training-free不等统计估计/通信免费，一轮不等无攻击；不采9数据集普遍安全 |
| [16229v1 Q-MLLM](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2511.16229_20261015.html) | P：patch和semantic两层vector-quantization bottleneck，改变连续视觉攻击路径和文本安全向视觉转移 | 必要adaptive threat/utility域待核，不授gradient被挡即安全或100%防御 |
| [16150v1 RGE](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2511.16150_20261015.html) | P：先生成instruction-conditioned rationale再extract embedding并contrastive训练，改变直接编码/表示预算 | rationale非真实解释，未采4.9%/无费表示 |
| [2510.22946v4 LightFusion](SUP_AB_2510.22946_20261015.html) | P：保原generation/understanding blocks并交错multimodal selfattention，融合语义/空间又保各自路径 | history v2 withdrawn后v3/v4有正文，不把整家族W；必要原v2说明待局部核，不采35B/全部协同收益 |
| [2505.12114v2 Interview Counterfactual](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2505.12114_20261015.html) | M：GAN改protected属性审blackbox多模态personality，是否有基础模型/一般评价增量或只是领域审计 | 必要改动保持/下游公平判据；attribute classifier只验能识别，不自动证明其他特征不变，不采歧视因果/法规结论 |
| [2504.15669v4 UINO-FSS](SUP_AB_2504.15669_20261015.html) | P：earlyDINO与SAM输出分布一致→分层蒸馏至单encoder、Mamba4D support-query correlation，改变双branch融合开销 | 观察一致不等所有层/模型同分布，不采mIoU或所有teacher能力保留 |
| [2503.23463v2 OpenDriveVLA](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2503.23463_20261015.html) | P：2D/3D结构token分层vision-language对齐与agent/env/ego交互接AR动作 | nuScenes open-loop不是闭环/真实安全，不采challenging scenario可靠性 |
| [2407.07026v2 CoDe](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2407.07026_20261015.html) | P：in-image text completion及exclusive projection/contrastive显式保留跨模态矛盾，再融合consistent/discrepant信息 | 不是所有模态都应一致的假设，非仅sentiment新数据；不授矛盾真值/全任务 |
| [2305.07419v2 KSI](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251122/SUP_AB_2305.07419_20261015.html) | P：抽取表示与推荐prior错配，RGNN加redundancy regularizer与self-supervised retrieval软注入，改变把多模态当单纯辅助特征的条件 | 不由三个bench识别所有知识偏置/因果，current事件未知 |

互斥11=10P1M。Q-MLLM/LightFusion与Interview仅必要受影响域，不把这些日期潜力变全文所有实验。无评分/当窗新增家族或Books锁；继续具体M、日期与six。
