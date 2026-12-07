# 2024-01-18 Daily｜共享 Books 写前提案

仅供独立证据审核及 PRE。作者未改共享文件，不预写为整合。

| 对象与唯一 owner | 现有内容、最窄差额与反侧 |
| --- | --- |
| ExFlow v1，`MODEL-MOE` [Ch21 路由与放置](../../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行) | 现章已有固定 gate、跨层 transition affinity 与当期负载分工，不另写相关性放置。仅建议在放置分支后加一句条件演进：当 attention 必要上下文在当前 expert rank 可读取，可用迭代边界 AllGather 与上下文复制替换每层把 token 送回原 rank 的一次 Alltoall；剩余派发才是亲和布局的节省对象。反侧：单节点或强互联不值得，长上下文/容量受压及同步费用不合时保原 dispatch，两次通信仍换来局部状态；不把 token 同步粗写成已证实的 KV 管理，也不声称近似无损、普适倍速。 |
| AlphaGeometry，`AGENT-PLANNING` [Ch79 局部验收与解释接口](../../../../../books/part-07-agent/79-planning.md#局部验收条件与解释接口) | 现章已有独立 checker、提议与提交权分离，不重写为“用形式验证 LLM”。差额仅是对同一可执行规则做依赖回溯，在 synthetic 前件中分离结论依赖的对象与求解过程才需要的辅助构造，后一差额提供可核的提议监督；消费方仍必须是相同规则的 verifier。反侧：形式语言、规则与回溯定义了训练支持；无法忠实翻译或搜索成本无法接受时保显式专家规则、人工定式或 Unknown。强启发基线 18/30、完整 25/30 只对该题集，不作推理泛化或净成本结论。 |
| QST v1，`TRAIN-LORA` [Ch30 QLoRA 冻结存储](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) | Ch30 已明确 QLoRA 冻结量化主权重但反向沿主干算输入梯度。仅补“把任务损失接到独立窄旁路，冻结主干仅作层读出生产者”这一选择；由此保存的主干反传激活改变，权重/计算 dtype、旁路反传和整请求前向分别计费。反侧：任务损失受旁路表达限制，OPT-2.7B GLUE 在同测设定下降 1.4；保 QLoRA 或 host/重算等真实基线，不把不同精度实验或 FLOPs/token 宣成实测墙钟，也不宣省掉基础激活读写。 |
