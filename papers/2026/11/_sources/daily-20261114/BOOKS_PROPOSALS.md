# 已核证据到Books比较

已完整读PROJECT_CONTEXT/学习理念/写作指南，ROADMAP与Live checkpoint；root协调实际写位。
15126现有Ch45可恢复分层及依赖前沿/批次带宽承载transfer/recompute全费与单请求/全批区别；NPU同步路径的局部反证与预测错号留报告。sole R7已有覆盖通过，无写入。
15271现有Ch35 RNG/replay区分bitwise/statistically-equivalent、固定layout非充分保证与改layout另证；小MoE near-tie/两个resume时点保局部证据不升级全域safe threshold。sole R7已有覆盖通过，无写入。

## 15842拟段：INFER-GPU-MEMORY Ch54

位置：现有“模型持续大于显存时，预取对象可以从Tensor缩到Row Delta”之后、“Speculative Verification Window...”之前。相邻已讲真实activation拥有correctness、predictor只hint。本段补replacement与routing不是同控制层，并显式oracle与causal gap。

> 缓存还可以只改变淘汰对象，而不限制router下一步可选的expert。切换次数不是搬运量：在能容纳A、B的cache里，A、B交替访问不断切换却只需首次装载；A、A、B、B、C、C切换更少仍会持续miss。保留完整路由、只换replacement规则，才可把较少copy与模型质量改变分开。一个受限OLMoE对照在batch-one、teacher forcing和阻塞H2D条件下，以离线未来请求淘汰最晚再用者，展示了比LRU更低的copy下界空间；未来16token的oracle不等在线可得信号，过去计数与router分数只追回部分差距。改变路由的dwell策略又可能以NLL损失换速度，因而应分别验收真实copy bytes、端到端等待和质量，而不是将低switch rate当免费offload收益。异步overlap、batching或预测漂移改变后仍要重测；预测不足时保LRU/on-demand，不把oracle的估计吞吐当部署结果。[受限原始证据](https://arxiv.org/html/2611.15842v1#S3)

PRE条件：sole指出上段“更低的copy下界空间”改为“保路由仍可减少copy的空间”；farthest-future不是optimum lower bound。实际写入采用此修正。
仅采用这项gap而深入受影响域，未核代码/复现；不写量化数值或承诺next-use可预测。

## 16467拟段：TRAIN-ZERO Ch39

位置：“分片粒度还要满足Optimizer与参数结构”内，现有ragged-placement段之后、“Shard Ownership...”前。既有段保留：这是另一条替代分支，不宣ragged错误/被替代。

> 另一条分支不要求执行kernel的参数布局与optimizer的更新单元共用边界。可以让按head独立更新的矩阵保留逻辑身份，而forward一次消费完整packed projection；runtime weight/gradient视图与update tensors通过显式变换连接，只有root分配storage，兼容子对象以offset views共享它。Shard映射继续记录各片段的逻辑位置；完整矩阵操作缺少本地片段时，再只汇聚该阶段所需中间量并返回修改结果，而不是为optimizer重新复制所有main weights和moments。[受限分离设计](https://arxiv.org/html/2611.16467v1#S3)因此以view、变换和更新阶段调度换取布局自由，不是任意optimizer都能零成本拆开。Scale relayout仍要执行，direct gradient write的首次写入必须覆盖全部目标区（含零贡献），后续贡献才可累加；异步通信/共享buffer又必须等producer完成和旧消费者退出。原实现专用copy-engine/RMA路径不支持CUDA Graph replay，且小负载下可比SM通信更慢；形状/单位、梯度完整性或生命周期无法验证时，保留普通均匀分片、显式packing和同步更新，不由“zero-copy”签发更新等价或净加速。

PRE条件：sole指出上段“完整矩阵操作缺少本地片段时...”改为“按声明operand汇聚所需片段；例如per-head Muon矩阵阶段只交换中间量，main weights/momentum保持分片”，避免泛化任意operation。实际写入采用此修正。
只采用runtime/update分离及其lifecycle边界；ZeroSM细节不另复制到Ch36，性能小负载反侧近文；无发布artifact/生产能力声明。
