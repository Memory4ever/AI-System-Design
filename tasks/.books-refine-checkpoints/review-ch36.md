# Ch36 第二轮独立语义复核

日期：2026-11-17。Owner `TRAIN-DISTRIBUTED-TRAINING`。root 每章独立读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 全文，State 只用于当前 Books 授权和路由；邻接定点读取 Ch35 末尾与 Ch37 开篇。未恢复暂停的研究队列。

## 实际阅读与修补

连续实读全部机制正文 1–2357，2358 为真正 `Review notes`。有界输出中 66–185 曾未可见，665–792 与1852–1955曾截断；已实际补读66–237、713–753、1885–1928，未用截断输出签完成。最后2146–2250、2251–2357实际读完，包含收尾、章际交接、自检和总结。来源尾仅机械保全，不冒充全部旧论文再审。

整体主线从 DP 的更新不变量与容量瓶颈，进入通信层次/collective、布局与状态 owner，再解释全局 batch、运行时调度、压缩/驻留与异构资源合同；各局部分支保留成本、失败边界和旧方案适用条件。修三处具体接缝：

1. rank 数只能乘独立轴。原式把已包含 EP 子划分的 DP 又乘 EP，会重复计数；现保留独立 TP/PP/CP 条件，解释 `D=EP*expert_DP`，用8/4例子展开，而非把并行旋钮全部相乘。
2. Teacher/Student 标题由无条件“不应共享”改为“何时需要不同”，与正文保留的对称基线一致。
3. Phase 重叠分别绑定 actor `theta_k` 与 reference `theta_ref`，排除由重叠推导跨模型 KV 复用。原同步提交、读者退出和生命周期成本不变。

第一项实际核 [NVIDIA Megatron Core 配置定义](https://docs.nvidia.com/megatron-core/developer-guide/latest/apidocs/core/core.model_parallel_config.html#core.model_parallel_config.ModelParallelConfig.expert_model_parallel_size)，其 EP 明确为 sub data parallel dimension；不是新增生产兼容性或性能证明。其余是本章既有逻辑的身份/条件澄清，不重审 Rollplex 全文，不声称重现实验。

## 完整差额与保全

- 写前完整快照 `/private/tmp/books-ch36-independent-YDcyMs/36-before.md`，SHA256 `454ddaedebcd1b7e72632cd3f7aefd3da3cce460faf7bee1e73dec13278ba0db`。
- 终稿 SHA256 `25fe9a22ec2b0a77afcd603c78f0d8aaec2db45b0c382486a408ede8e4aa03b7`，全文件仍2963行，机制正文与Notes分界未移动。
- 实际完整阅读快照→终稿 diff，并读回190–209、1265–1278、1681–1704及双侧。除三组局部修补外不改原论证。
- 363个comments/markers与原367个URL全保留，新增1个官方URL；92个围栏行序列保留，全部相对本地链接目标存在，整个Notes尾逐字节相同。
- scoped `git diff --check` 通过。没有stage/commit/push；已有暂存修改保留，不据共享index哈希声称无外部变化。

结论：Ch36全部机制正文独立语义复核完成，具体错误已修并实际读回。未据此授邻章、全部旧论文或首轮缺失原稿的全量无损证明。
