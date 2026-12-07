# 2025-03-21：具名 Replacement 差分

北京时间 2025-03-20。以下家族来自[当日实际原榜](DISCOVERY.md#原榜和初筛)的 Replacement 组，逐一确认版本史和该公告匹配的相邻版本；03-20 UTC 的更晚提交或 2026 最新版本不代本窗。只比较可见文章文本、相关公式/表格和图注入口；图文件名不变不证明像素未变。不重新评分，不认作新家族，不改原日期。

## 能改变证据口径的待独立判断项

| 家族与精确版本 | 差分定位及采用边界 |
| --- | --- |
| [Active Exploration v2](https://arxiv.org/html/2312.00267v2) 对 [v1](https://arxiv.org/html/2312.00267v1) | v2 §§5–6、附 E/H 新拆出离线数据约束和 reward 区间 acquisition：已给定 context 和 preference pair，选择训练数据，并不在训练中再查询人类 oracle；离线结果用 QLoRA 且与在线 Borda 分支的人口和预算不同。先核版本新增、数据选择基线及代理偏好噪声；不从样本效率推出免费奖励或普遍质量。 |
| [Chat LLM Calibration v3](https://arxiv.org/html/2402.13213v3#A2) 对 [v2](https://arxiv.org/html/2402.13213v2) | v3 §§4–6 和新附 B/C：在 5-shot 中 MSP 的 AUROC 与 QA 准确率仍有关，Max Logit 的相关性不再显著，不能把排序可用当概率校准。Fig.11 与邻正文给 MSP 的相关系数不同，先只认方向与另一个代理的统计反侧；选择题与闭集标签不能证明自由生成可拒答。 |
| [SC-VLA v2](https://arxiv.org/html/2405.17418v2#S4) 对 [v1](https://arxiv.org/html/2405.17418v1) | v1 已有快慢切换，不重作新机制。v2 §§4.1/4.3 和附 F/H/I 新增对闭环原件、网络配置和机制分工的说明；拟只核新增实机对象/失败回退、从纠正样本回写快策略的证据是否独立，而非将演示当稳定控制或安全认证。 |
| [ReAttention v3](https://arxiv.org/html/2407.15176v3#A2) 对 [v2](https://arxiv.org/html/2407.15176v2) | v3 增伪码、九模型与长上下文额外对照并另列效率对比。§3 的 32K 对部分模型有 Dynamic NTK 和中间截断；真实 Q/K 抽取上的 Triton 局部 microbenchmark 不是 TTFT/TPOT 或端到端样本吞吐。只核新增适用边界，不把训练外超长可用性泛化。 |
| [Agent-R v2](https://arxiv.org/html/2501.11425v2#S4) 对 [v1](https://arxiv.org/html/2501.11425v1) | v2 §4 新扩交互任务、死循环与搜索成本对照，Monte Carlo 预算与各环境评分方式不同；检验修改轨迹训练与单纯最优轨迹训练的反侧，模拟策略成绩不证明线上通用反思。 |
| [AVQA RL v3](https://arxiv.org/html/2503.11197v3#S4) 对 [v2](https://arxiv.org/html/2503.11197v2#S4) | v3 实验段新增脚注：AVQA 原训练集约 40k，因为部分源已失效实际仅用约 38k；v2 将 38k 写作数据集训练集大小。修的是样本身份和可复现边界，不是新实验、也不代表所有公开文件仍能重建训练集；MMAU 只用 1k Test-mini，未进入其 9k 无答案部分。 |
| [EXAONE Deep v2](https://arxiv.org/html/2503.12524v2#S3.SS3) 对 [v1](https://arxiv.org/html/2503.12524v1#S3.SS3) | §3.3/3.4 新增多答众数的 `cons@k` 口径和图，需与平均单样本正确率、采样预算、停止条件/生成成本分别核；不视为重训或单样本增益。 |

## 具名排除与保留

- [Speculative MoE v3](https://arxiv.org/html/2503.04398v3#S5)对 [v2](https://arxiv.org/html/2503.04398v2#S5)：实验正文与表 1 将明确 44-core Xeon 8458P 改成泛称 Xeon；GPU/HBM/互联条件和可见读数不变，不作新机制。若复用则不沿袭已从新版删除的 CPU SKU，也不据此判断真实机器已变。
- [Predictable Scale v4](https://arxiv.org/html/2503.04715v4#S2)对 [v3](https://arxiv.org/html/2503.04715v3#S2)：相关工作末句从 batch-size optimization 改为 prediction；未找到改变其核心拟合、评价表或适用域的实质差额。
- [Pruning Redundant Retrievals v2](https://arxiv.org/html/2503.06473v2)对 [v1](https://arxiv.org/html/2503.06473v1)、[Tapered Off-Policy REINFORCE v2](https://arxiv.org/html/2503.14286v2)对 [v1](https://arxiv.org/html/2503.14286v1)：两个精确版本正文段落和表格逐项投影一致，未见学术机制或读数变化，不重收；不声称图像逐位相同。
- [TokenSim v2](https://arxiv.org/html/2503.08415v2)对 [v1](https://arxiv.org/html/2503.08415v1)：可见文章仅在摘要新增[作者制品链接](https://github.com/pku-lemonade/TokenSim)，不作新论文结论。是否有本窗新公开的可验实现需具名工件时间；只见现仓及 v2 链接不推文件内容或独立复现。
- [SemHiTok v2](https://arxiv.org/html/2503.06764v2#S3)对 [v1](https://arxiv.org/html/2503.06764v1#S3)：方法和实验文字含表格及引文调整，尚需定点确认新 FQGAN/码本对照或仅引文字段变化，保持普通待办。

本记录为作者版本筛选，待非作者对关注差额和代表排除独立验证；不以格式校验代替准入或日级结果。
