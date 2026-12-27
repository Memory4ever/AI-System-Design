# 2023-07-12：实际 Books 写后复核

复核者：本轮主协调对话，非实际写入者；依据[限定 PRE](BOOKS_PRE_INDEPENDENT.md)。实际回读下列源码正文及其直接相邻段，各精确来源标记只在指定段一次。仅通过这四段，不签整日候选证据、机构覆盖或 §6。

- [Ch31 远程记忆与信用](../../../../../books/part-04-training-system/31-rlhf.md#sequence-reward-与-token-updates-的错位)：奖励标量不给局部归因 → 观察记忆与奖励区分两轴 → PPO/GRPO/DPO 分工。实际保留 Active 250 步双失败和探索混杂；不能从长记忆表现推出 RLHF 算法排名。**通过**。
- [Ch56 同卡共置](../../../../../books/part-05-inference-system/56-inference-scheduling.md#从固定-workload-隔离到-slo-约束的-co-serving)：接 controller 的短时配额，补执行阻塞与共享缓存/带宽两个层次，再转 routing。实际指明 2060、Xavier 两种硬件、闭环 AlexNet/CifarNet 的顺序对照以及关键请求反侧；不代替尾部 SLO。**通过**。
- [Ch24 时序模块](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#写入协议正确以后仍要面对自产历史误差)：ShowMe 分任务训练后，只讲同 SD v1 基座派生的时间注意力复用，之后进入弱运动噪声。实际保首次运动训练与每步费用、定性比较和跨基座限制。**通过**。
- [Ch20 标签规则](../../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)：软惩罚到确定语法接入前，增加同一近似规则训练/推断双重施压的联合测试。实际保局部分类、真值误剪及软回退；不扩大到通用序列定理。**通过**。

Ch66 的 TRAC 仍按 [PRE 判定](BOOKS_PRE_INDEPENDENT.md)已有覆盖，不写。上述四处写权限释放，报告可以将具体处置写为整合。
