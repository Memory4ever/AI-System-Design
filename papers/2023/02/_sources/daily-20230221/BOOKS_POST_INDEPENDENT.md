# 2023-02-21：三处 Books 实际写后独立复核

复核者：Lagrange（非报告作者、非三处写入者）。继承 [独立 PRE](BOOKS_PRE_INDEPENDENT.md) 的限定，核实际正文和相邻两侧论证。对 `/tmp/asd-0221-books-pre.AhCiDuEY` 写前快照逐章比对，三处各 +2 行、无删除；按三书路径执行 `git diff --check` 通过。

| 实物 | 结论 | 写后核验 |
| --- | --- | --- |
| `TRAIN-DISTRIBUTED-TRAINING` [Ch36 压缩](../../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path) | **通过** | 实际夹在逐跳解码/重编码与稀疏格式选择之间。共同格含共同原点及尺度；实际正文区分非等距索引必须先查表、加宽累加、聚合后重建和保留成本。原文 [THC v1 §§4–5、8.1](https://arxiv.org/html/2302.08545v1#S4) 的有限原型和 fallback 未泛化，无冲突模型倍率。 |
| `PLATFORM-EVALUATION-SYSTEM` [Ch66 结构化拒答](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) | **通过** | 实际在全答/全拒阈值之后、级联前。写明独立同分布校准、新样本总体风险，高概率不是逐条正确；[exact-v1 §§2–5](https://arxiv.org/html/2302.08703v1#S3) 支持带洞 AST 和同覆盖保留更多节点，正文没有授执行或语义正确。 |
| `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) | **通过** | 有限步误差说明后、零末端 SNR 前；[CDM exact-v1 §§3–5](https://arxiv.org/html/2302.09057v1#S4) 的反向短段、条件期望与边缘相同不等条件相同均准确。保留理论前提、训练开销、同预算有限证据、去 DSM 反侧和原去噪回退；没有将 CDM 写成一步或全轨迹覆盖。 |

结论：三处实际 Books 段写后通过。未改 Books、作者日报、索引或 Learning State；不构成整日 §6 通过。
