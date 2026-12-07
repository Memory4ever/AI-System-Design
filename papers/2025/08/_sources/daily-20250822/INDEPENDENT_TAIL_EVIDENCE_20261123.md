# 08-22 · 15 项尾批实际证据

复核者：主协调者（非作者）。只验 08-21 窗新收的 12 New、1 Cross、2 Replacement。固定版本必要原文与实际日报 §3/4 对读；证据和 Books 处置通过，不代整日。

| 原件 | 实际核点和采用边界 |
| --- | --- |
| [FinAgentBench](https://arxiv.org/html/2508.14052v1#S3) | 表 3 文种 nDCG@5 .758→.808、段落 .345→.371；段落标签先限已知文种，不能相减或代端到端召回。 |
| [PersRM-R1](https://arxiv.org/html/2508.14076v1#S4) | 同规模风格比较可收，跨域 92.3 对 70B 93.7 保反侧；不认证真实个人体验，也不归为统一基座。 |
| [SimGenHOI](https://arxiv.org/html/2508.14120v1) | 仅良性仿真，7/7 与 6/7 的接触对象比例和 92.10%/95.00% 的跟踪测量不同，不取控制方法或硬件。 |
| [FOCUS](https://arxiv.org/html/2508.14437v1#S4) | 将独立条件恢复与下游更新拆开；同场景 FOCUS 17.72s/约 24 GB，未适配 .12s/约 2 GB，质量不能独立代表在线代价。 |
| [Ouroboros](https://arxiv.org/html/2508.14461v1#S4) | Hypersim 对同表 RGB↔X 的 PSNR 20.71/20.17、LPIPS .19/.11 反向；联合约束不使真实内禀量唯一。 |
| [Vivid-VR](https://arxiv.org/html/2508.14483v1) | 普通 SPMCS 恢复保每种量尺，20.18/21.05 和 MUSIQ 70.03/53.23 不同向。 |
| [SATURN](https://arxiv.org/html/2508.14502v1#S5) | 表 III 56.45→21.62 是 Visual Genome FID 分值，不能写成百分比；预测图上的 IS 反侧另列。 |
| [Robust Inference Scheduling](https://arxiv.org/html/2508.14544v1#S4) | 取消时保留已产生长度下界来自单调 KV 和可重新排队的策略；理论渐近和 A100 拟合仿真都非流式 Serving 效果。 |
| [Collaborative Coordination](https://arxiv.org/html/2508.14635v1#S6.SS1) | 同一抽象场景 Qwen2.5-32B、T=0.0 的 7 个同室事项对启发式 1 个，确实两者都能完成；不取行动步骤，不外推。 |
| [Source-Guided Flow Matching](https://arxiv.org/html/2508.14807v1#S3) | 测试函数换元在固定精确映射、有可积终点权重且可取样下成立，不采印式逆 Jacobian；MNIST FID 46.7/57.1 与标签 87.6%/98.5% 反向。实读 [Ch24 初态重权](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#guidance-可以前移到-prior但误差会集中到初始状态) 固定生成映射、支持/可积条件、后验语义与费用已说明，保持已有覆盖。 |
| [Tinker](https://arxiv.org/html/2508.14811v1#S4) | One-shot 和 DGE 的 DINO .958/.948 与 15/10 min 条件同表，区分额外生成/对齐，普通场景相似度非真实几何。 |
| [Squeezed Diffusion](https://arxiv.org/html/2508.14871v1) | CIFAR-10 固定 10k 评价的 39.8→33.6 位于主方向噪声增加区，有限范围非普适；普通图像、无身份用途。 |
| [Context-Aware Memory](https://arxiv.org/html/2508.14713v1#S3) | 模型音频连贯度量限普通段落；原表 4.140%→4.633% 的 64-token 消融有条件，其余两项删模块只剩 32 tokens，不是纯组件控制。核得精确 DOI 的登记区间，明确早会期不等早稿上线。 |
| [In-Context Recall v1→v2](https://arxiv.org/html/2505.15009v2) | 窄证明修补、撤去随机初始化延伸，保原有限零起点；不能重算该家族或改原采用。 |
| [Critique-GRPO v4→v5](https://arxiv.org/html/2506.03106v5#S5.SS7) | 表 6 新增真实基线与训练全失败列，保 43.95→47.08 / 16.83%→32.63% 为不同人口；不归纳稳定训练机制。 |

其余 14 项按日报仅报告，不另改书。Anthropic 具名企业接口的历史 `publishedOn=08-20T16:00Z` 与实际公开时点语义有独立反证（历史目录可看到另一条尚晚于捕获时间的 CMS 卡）；留在日期隔离，拒绝后续替代受限官方账号入口。Cross #406 仅持当日 Cross，不强行推原类首公开。
