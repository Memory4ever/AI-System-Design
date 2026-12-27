# 05-03 独立尾批准入/差额裁定

复核者：主协调（非本日报作者）。这不是整日验收。

- 读指定的四个确版对照。PAC 把图像/深度一致的对象约束用于伪标签，限 Tables 1–3 的域迁移；里程计 Table 1 缺 Depth 的 S 26.1/60.9，59.3 是单 RGB 基线；Sliced Wasserstein Table 同投影数的 FID 21.72/18.67/21.71 不代表所有控制有效；CORSD 可报告类别关系训练有额外开销，**不要把作者歧义的 152%/163% 解释为净增加**。§3 给的可核算样例是 CIFAR100 ResNet18 从 2.6 到 4.3 小时，解释训练与评估代价分开。
- 精确 v1/v2：GPU register-pressure 1.171/1.194 的同 4437 DAG 组合次序反侧成立，不是 LLM kernel；MiniALBERT v2 Table 1 多两个同数据同训练步 baseline，不把共享机制或 embedding loss 重算；Multilevel Diffusion 的 v2 Theorem 10/13 路径和跨级定量口径有新增，但只在一致条件下，不当 v1 没有 Lipschitz 假设。AccelTran 仍为同 DynaTran 与原对照，不重复。
- 独立实取 [Consolidator 17 页](https://web.archive.org/web/20230314214611id_/https://openreview.net/pdf?id=J_Cja7cpgW)、[PEDA 18 页](https://web.archive.org/web/20230314214413id_/https://openreview.net/pdf?id=Ki4ocDm364)、[SSL ViT 19 页](https://web.archive.org/web/20230315032659id_/http://openreview.net/pdf?id=azCKuYyS74)并读对应旧 PDF 中的原划分、分组关系与 0.35%/76.53、Pareto 条件/偏好、CL/MIM 频率和中层以及旧 MoCo/t-SNE 段落，与实际 v1 核对应命题。三项均早有该贡献，不需要猜它们绝对第一次上线的日期。EACL 2305.00593 预览指卷和版本提交不证明当时单篇正文外部可读，按报告只隔离这一篇，不从日期缺口推无遗漏。
- 其余明确排除的代表样本以作者确版 delta 和理由定界：纯视觉提示标签先验、既有 matcher 区域重排、已有记忆栈没有新增隔离对照、仅观点变更的综述。保留有限核验范围，不扩写工程适用性。
