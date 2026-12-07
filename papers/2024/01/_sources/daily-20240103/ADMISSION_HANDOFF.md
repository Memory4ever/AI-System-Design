# 2024-01-03 首轮准入校准交接

请协调者安排同模型、非本日报作者。只校准北京时间 **2024-01-02** 的准入门槛与代表性排除。不要求本轮完整证据审阅、Books 预写或日级签收；只回逐项 `准入 / 排除 / 定点待证`、决定性依据、必要评分或影响到的同类判断。原始范围见[当日发现](DISCOVERY.md#同期原榜和实际筛选边界)和[补查/更早工件](CONTINUATION.md)。以下 8 项是首轮最小拟入选集，不是总候选表；其余首批线索及补查项保留原样。

| 首轮拟入选 | 请非作者只判这一题 |
| --- | --- |
| [Unicron v1](https://arxiv.org/pdf/2401.00134v1) | §5–7 是否有独立的系统增量：故障后把跨任务 WAF、恢复后的稳态收益与重配置代价同决策，而不是已有弹性重启的又一实例？实机与故障回放不可拼为同一证据。 |
| [VTC v1](https://arxiv.org/pdf/2401.00588v1) | §4.1/Alg. 2/Thm. 4.4 的新到/回流虚拟计数与连续积压份额是否构成独立增量？和 Ch56 已覆盖的 DLPM 额度补给区分，不能以加权服务差代替延迟公平。 |
| [RAGTruth v1](https://arxiv.org/pdf/2401.00396v1) | §3–4 的 span 标注及 response/span 分开评估，是否改变只有整答分数时无法定位的评价判断？[同窗早仓](https://web.archive.org/web/20240102021907id_/https://github.com/ParticleMedia/RAGTruth)只有标题，不代论文。 |
| [E5-Mistral v1](https://arxiv.org/pdf/2401.00368v1) | [旧卡](https://huggingface.co/intfloat/e5-mistral-7b-instruct/raw/7e2aa4f340d9b42558fdf983a6194a2bbe98dbd4/README.md)已有合成训练预告与实际模型；§3–4/Table 1 的纯合成/加 MS-MARCO/完整混合对照，是否足以仅作为新的研究证据入选？ |
| [HQ-VAE v1](https://arxiv.org/pdf/2401.00365v1) | §3–5 的不同层级注入与残差式量化对照，是否真正区分码本/层塌缩与容量效应，而非单组重建分数？ |
| [SODE 防御评估 v1](https://arxiv.org/pdf/2401.00287v1) | 仅看正常请求过拒与聚合防御结果：是否给出单看拒绝率会错判的可比较证据？不读、不保存攻击样例或步骤，不把评测当部署安全边界。 |
| [Corr2Cause v2](https://arxiv.org/pdf/2306.05836v2) | 作为重要修订而非首次：§3.7/Appendix D 的对称重复去除、跨集处理是否足以改变评测口径？原文没有用新 dev 完整重选后验证旧得分等价。 |
| [代码切换 ASR v1](https://arxiv.org/pdf/2401.00273v1) | 本日唯一优先 Cross 判题：Table 1/2 的句中切换误差与输出语言读出是否给出跨语诊断增量，而不是把 ASR 的 MER、翻译的 BLEU 和提示变更叠在一起？ |

代表排除抽样（不签其他条目）：`2401.00448v1` 检查[工作坊原文](https://neurips2023-enlsp.github.io/papers/paper_75.pdf)是否已包含同一推理需求证据；`2312.14557v2` 检查 [Aurora 版本差分](CONTINUATION.md#replace-差分入口)是否仅更正 Mistral/Mixtral 名称；`2401.00031v1` 用[原摘要](https://arxiv.org/abs/2401.00031v1)核决策预训练综述有无超出归类的可验证约束。若发现误排，给出影响剩余候选的统一判据。已证实的其它日外重复仍保留在续核记录。
