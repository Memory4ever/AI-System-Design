# W06：Books 逐字建议，待协调

未写书，未提交任何 Books 后验通过。建议只在主执行者核对确版、确认 owner 且安排写后复核后落地。

## INFER-REQUEST-LIFECYCLE：共享 batch 的取消边界

位置：[Ch42 请求状态段](../../../../../books/part-05-inference-system/42-what-happens-during-inference.md)，放在“当取消恰好与副本分配并发”这一段之后、进入 retry / attempt / execution 的段落之前。现有段落已有逻辑取消与物理释放，以及晚到副本的清理；缺的是共享执行单元仍有其他请求时，单请求取消不拥有取消整个执行或关联接收任务的权力。

> 应用层合批还要区分单请求的等待状态和共享批的执行状态。一个请求在批形成时已取消，可以不把它交给批函数；若剩余请求为空，直接等待下一批。但批已能继续执行时，单个请求断开不能作为整个批停止的凭据。[Ray Serve 2.42.0 的修订](https://github.com/ray-project/ray/pull/50054)在调用批函数前滤去已取消的 future，并在副本的取消分支不无条件终止批调用关联的输入接收任务。这里保护的是仍在运行的共享执行与它消费的输入，不等于已确认设备侧停止或资源已可重用。应分别验证批前全取消、部分取消与批内仍有活请求；在没有执行方确认时，只报告请求取消，不推断共享批、传输与设备资源同时终止。

确版 [batching.py](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/batching.py#L289)、[replica.py](https://github.com/ray-project/ray/blob/ray-2.42.0/python/ray/serve/_private/replica.py#L1636)。PR 作者仅手测特定分支；建议是一条设计/验收约束，不是本仓运行证明或防护保证。

## MULTIMODAL-GENERATIVE-PARADIGMS：latent 的一致性损失不继承像素尺度

位置：[Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) `Few-step Distillation 要在 Student 实际访问的状态上验收` 下，接在 sCM 的离散相邻点/连续切向目标段之后，放在视频运动监督段之前。前段讲相邻点构造或切向约束，后段讲视频额外监督；这里补同一个离散 consistency 目标在表示空间改变后的失效条件，不改正文的前向噪声分布或教师定位。

> 选择离散一致性训练时，把监督从像素搬到 latent 不只缩短输入：同一组噪声时间的相邻预测差也可能出现更重的尾部，足够大的少数残差会改变更新由谁主导。[一项受限 latent 对照](https://arxiv.org/html/2502.01441v1#S5.SS2)在原 iCT 基线之外用 Cauchy 损失减弱极端残差的梯度；额外 diffusion loss、端点配对和尺度调度是另外的改动，不能把整套结果归给一种损失。应固定 codec、模型和采样步数，对照原损失与换损失，分验残差分布、样本质量和训练代价。尾部包含真实稀有结构时，过度降权也可能丢覆盖；仅凭更低 FID 或训练更稳，不能批准跨 codec 的最优损失或更低服务时延。

实际证据为精确 v1 §4.1–4.6 及 §5.2 表 2(a)/(c)；逐加组件与固定其它组件的损失替换是不同对照。不声称本仓复现。
