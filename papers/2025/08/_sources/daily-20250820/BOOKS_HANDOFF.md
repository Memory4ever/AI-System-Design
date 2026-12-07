# 08-20 Daily · 作者 Books 差额交接

窗口 08-19 BJT。这里只记录现有 owner 和最小证据差额，非独立 PRE、POST、章节锁或写入授权。独立 Evidence 回执通过前不写共享书稿；Ch44、Ch45、Ch36 现有 08-23 作者段本会话不占用、不排插点、不写。本日 Ch45 两项只交论文证据与既有内容比较，需 owner 另行协调后再决定是否有新增段落。

后续实际决定以[独立 Evidence/写前](INDEPENDENT_EVIDENCE_PRE_20261123.md)、[日报 §3](../../20/README.md#3-候选与判断)及[四段写后交接](BOOKS_WRITEBACK.md)为准；以下保留原提议理由，不再要求其余五项排书稿。

| 材料 | 当前 owner 与可协调的缺口 |
| --- | --- |
| SamKV | Ch45 `INFER-KV-CACHE` [跨块位置与条件缺失](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L397)已说明对齐 RoPE 不会补跨文档 hidden/Value，及选择性重算可以回退。可讨论的另一个选择是**别的文档先改变本段的读集，再在较小读集上补依赖**；不要重复讲 cache identity 或把部分位置补回写成 exact。若 Ch45 已有同一阶段分工，只保具体定位，不增段。 |
| ZigzagAttention | Ch45 `INFER-KV-CACHE` [Head-level Exact Owner](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L844)已保 retrieval head 与轻量稀疏 head 并存。仅交证据比较同名义预算下的**角色粒度与 kernel 粒度**：层内混排保角色自由度，整层择一有较少分支的可能，但放弃头级自由度；保 2WikiMQA 回退和同预算成对测。不提出书稿插点。 |
| MI300A | Ch54 `INFER-GPU-MEMORY` [统一物理容量段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L518)已排除 CPU/GPU 双计容量；与下一段离散设备 placement 不混。潜在差额是**同物理池下 allocator 与 first-touch 仍改变关键路径**，预触页只有能隐藏总工作才成立，消除双缓冲不保证 wall-clock。待独立证据和 owner 定点比较；若相邻章节已覆盖相同的共享池触页反例，不再写。 |
| Uncalibrated Reasoning | Ch33 `TRAIN-GRPO` [均值与尺度](../../../../../books/part-04-training-system/33-grpo.md#L89)已有标准差改变题目更新权重，[二值归一恒等式](../../../../../books/part-04-training-system/33-grpo.md#L227)区分样本组的成功幅度。拟新增的是**共享随机二值结果下，条件标准差不同改变正负 outcome 的相对权重**，严格 proper score 下也可能过置信；在定义组均值/尺度之后用合成例衔接，限定期望估计与模型/预算，不重写确定性正确率章节。 |
| TCEC | Ch49 `INFER-TENSORRT-LLM` [扩散跨时间的精度与权重校准](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#L1956)已有按时间步选 activation bit。这里潜在差额是固定 PTQ 之后**在线补相邻步的轨迹误差**，不是每步换位宽、不是重训权重；保线性化/近邻假设、离线拟合与额外 latent 缓冲，先核邻接是否已有同补偿分支。 |
| MaxScore | Ch21 `MODEL-MOE` [稠密 transport 后 Top-k](../../../../../books/part-02-model/21-moe.md#L579)已有截断可能破坏列边际，[Expert Choice](../../../../../books/part-02-model/21-moe.md#L670)已有专家选 token。可比较**把 token 配额与专家容量直接绑到离散匹配**，再单列亲和分学习和实际匹配近似；不以流模型数学最优证明 top-2 分阶段实现、逐步均衡或通信收益。 |
| MixCache | Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` 将 CFG 分支求值与 solver 时间分开（[现文](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1934)）。若同章尚无混合缓存粒度反例，增量是用定期全算决定复用间隔，与本步选择复用粒度分开；不泛写单一阈值/多种缓存均优，也不从 LPIPS 推正确性。 |
| Signal and Noise | Ch66 `PLATFORM-EVALUATION-SYSTEM` [跨 checkpoint 比较](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#L424)已防同题、同运行重复计数。可独立区分**功能排名是否会改变选型**与**单次测量是否稳定**，用便宜模型的配方排名预测较大规模与 scaling 误差两个消费者检验，包括反退、任务选后独立复测及额外 checkpoint 费用。 |
| MDPO | Ch24 `MULTIMODAL-GENERATIVE-PARADIGMS` [重掩与训练/推理验收](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L651)、[内部 accept 与外部 commit](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2562)已有训练式修订和推理重掩的一般边界。只剩可能的新证据是**训练按已显露轨迹选状态**与**推理按历史 confidence 开放重新遮蔽**同时出现时不能把收益合并归因；先比相邻现章是否已有同一反侧，再决定仅报告或窄加入。 |
