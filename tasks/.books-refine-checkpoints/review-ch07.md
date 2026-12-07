# Ch07 独立语义复核收据（2026-11-17）

- Owner：`WORLDVIEW-SCALING-LAW`；只改 `books/part-01-worldview/07-scaling-law.md` 与本收据，未改邻章、共享索引、State、研究队列或 Git index。
- 本轮完整实读 Ch07 全文（含全部机制正文与末尾证据注），并读 Ch06 收尾和 Ch08 开篇的相关交接；不以首轮收据或旧通过判断为依据。前置完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅作当前 Books 授权/研究暂停路由，不恢复研究。
- 内部主线可顺读为：可扩展结构仍需分预算 → 可约loss幂律 → `C≈kND`约束与边际平衡 → 实验如何识别前沿 → 平滑曲线的条件解释 → loss/能力分责 → 数据、架构与生命周期成本改写预算。Ch06交付架构可扩展性、Ch08接手能力而非loss证明，交接无须强改。
- 修复量纲与变量前置：明确D为累计曝光、C为FLOP而非速率/时间、L为固定验证口径的平均cross-entropy；补单轴关系的非瓶颈条件与拟合系数单位。TPP配比改用r，双视toy改用n_pair/T_step，保留与原文N/L的对应，避免偷换参数量与loss。
- 修复历史差异只报结论：定点核 [Kaplan v1](https://arxiv.org/html/2001.08361v1) 摘要/§1，以及 [Chinchilla v1 §2–3](https://arxiv.org/html/2203.15556v1#S2)，补长计划中间checkpoint与匹配短horizon学习率终点的区别、包络/IsoFLOP/联合拟合交叉估计；不声称schedule是全部差异的唯一原因。
- 修复关系/工程错误：局部抛物线与联合拟合改画替代估计分支，不再暗示先后必经；MFU放入运行时间分母，并区分已计入利用率和需另计的开销，不假定加卡仍保持利用率。
- 保留依据：联合幂律的驻点推导正确，平方根配置已受alpha=beta限制；原有模式谱、token事件、数据复用、多语、架构、TTC、宽深分支均已解释条件/代价/失败回退，不因文风密集删除有效机制。旧曲线、反例与现代分支共存，未重新全审旧论文或认证实现/benchmark。
- 对双视记号仅定点核 [v1 Compute Budget Allocation](https://arxiv.org/html/2606.26617v1) 的horizon约束与`LNM²`记账含义；不升级为CLIP/Transformer通用预算。
- 保全边界：本轮前快照与启动Ch07字节相同，SHA256 `20aa22eeb1088aaa56ff6bea83104a8664c22a1daa49fd0cd73bed0158ecfb76`。与本轮快照比较，全部HTML证据marker同序相同、Review notes逐字相同、旧来源URL删除0；这些只是辅助检查，实际修改逐段读回后未见有效条件/证据被删。首轮完整基线已缺失，Git index只是有限旧稿，不能宣称跨首轮绝对无损。
- QA：实际读回全部改动及直接两侧；`validate_markdown_structure`与`validate_local_markdown_links`均0错误；限定`git diff --check`通过。数值sanity验证预算约束、驻点边际平衡与邻域最小值，以及MFU减半时运行时间翻倍，均通过；未运行GPU实验。
- Ch07最终446行，SHA256 `9d6dadcf01c49329cb8988206e1177aa4ab5f542f3e0c8061218c3b922b43a75`。本收据仅覆盖本章独立语义复核，不授全书或研究报告完成；未stage/commit/push。
