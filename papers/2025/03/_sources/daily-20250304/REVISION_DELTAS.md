# 2025-03-04 Daily：当窗修订原件的定点差分

作者检查，尚无独立签核。[当日官方原榜归档](https://web.archive.org/web/20250303035013id_/https://arxiv.org/list/cs/new)的 Replacement 段确定 2025-03-03（北京时间）arXiv 修订事件。比较精确 HTML 的正文纯文本，再回读新增段及直接反侧；未核代码、未复现实验。只处理针对原结论的事实修正、对照和适用域，不重开家族首次事件。

## #754 Emergent Misalignment v3：对照同一性纠错

[前版 v2](https://arxiv.org/html/2502.17424v2#S1) 与 [当日 v3](https://arxiv.org/html/2502.17424v3#S1) §1/Fig. 4：作者把安全对照的 prompts 从「identical」改为「very similar」。§6 限制和图 4 的主要现象并未因这句更正而撤回，附录 Fig. 18 只补训练曲线计算说明。应纠正的是归因强度：对照相近不等于输入完全配对，原始提示词差异仍可能混杂；可保留「窄任务质量验收不足，需独立跨任务安全回归」，不能据此断言某一训练因素在其他条件完全相同下是必要原因，也不能由该评估推出生产风险概率。不复述危险样例、数据配方或复现步骤。

Books 候选 owner：`TRAIN-SFT`（Ch29）。只在「领域适配不能替代独立回归」论点处区分同样本隔离与近似匹配，保留安全回归的效果但收窄因果归因；是否已有同义覆盖留待独立核对。

## #509 Fiddler v2：从分场景模型到通用逐 expert 局部判定

[前版 v1 §3.2](https://arxiv.org/html/2402.07033v1#S3.SS2)已经按 expert 输入 token 数选 CPU/GPU，在长 prefill 上最小化 CPU/GPU 两侧总耗时的较大者。依据独立反例，撤回“v2 才出现 token 数判定和长 prefill”这一归因。[当日 v2](https://arxiv.org/html/2402.07033v2#S3) §3.2–3.4/Alg. 1 的增量是把路由后的选择整理成逐 expert 的局部成本判定，在多种 workload 通用接入，并描述 AVX512_BF16 CPU kernel。局部较快不证明全层并行 makespan 最优，kernel 与评估扩展收益也不能全部归因算法。

§4/Figs. 4–6 给 Mixtral-8x7B、16-bit、ShareGPT 的三条互不等价的比较曲线：batch=1 请求，长 prefill 的 TTFT，以及输入 32/输出 64、beam width 4/8/12/16 的 beam search。beam 只与支持该路径的 llama.cpp 比较，不能把三条比值并成一项优势或推广到并发 SLO。CPU/GPU、线程和内存配置按原文 Table 1 分系统，当前摘要不摘录跨平台的加速数；请求并发/SLO 和生产队列未测。

Books 候选 owner：`INFER-GPU-MEMORY`（Ch54）只比较「多负载下局部选择 vs 全层 makespan」是否为缺口；不将 v1 早有的 token 阈值作为本窗增量，不把 MoE 模型路由机制移出 Ch21。

## #571 Speculative RAG v2：第五个证据任务与并行成本

[前版 v1 §4/Table 1、§4.4/Fig. 2](https://arxiv.org/html/2407.08223v1#S4)已有 ARC-Challenge 的质量与时延实验、5 drafter endpoints，以及 distill drafter、分文档多视角、rationale 与 verifier 架构。独立对读纠正本作者的第五任务误判：[当日 v2 §4/Table 1、§4.5/Fig. 3](https://arxiv.org/html/2407.08223v2#S4)新增的是 **PopQA**，并扩到 Self-RAG 延迟对照。ARC 作者测得的时延比例亦随版次不同，不拼接。§4.5 每项取 100 个样本访问独立 drafter endpoints，不 batch，Mixtral verifier TP=4；多草稿缩短关键路径不代表同容量吞吐或总费用下降。不能把闭集/开放问答评分汇成同一指标，亦不是保目标分布的 token speculation。

有额外负载/对照证据，但无新的算法设计；即使首发确定，也只考虑报告级复核，不改 `AGENT-RAG`。当前 [ICLR 原件](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2ea06b52f613716e67458f5ab3fb7558-Abstract-Conference.html)有 PopQA 但不证旧附件公开日期，暂保留早发缺口。

## #675 BrowserGym v4：可复核的环境故障与错误分析

原榜未给 HTML 后缀，以 [arXiv 完整版本史](https://arxiv.org/abs/2412.05467)定位 2025-02-28 提交的 v4；v3 还是 2024-12-11。[前版 v3 §6/Table 2](https://arxiv.org/html/2412.05467v3#S6)已有统一 observation/action、跨 benchmark 汇表，预算跳过 0.0 和解析重试也在前版；依据独立对读不把它们算入 v4。[当日 v4 §5–6/Appendix H](https://arxiv.org/html/2412.05467v4#S6)新增外部 API/network/崩溃与任务内部故障的区分、live web 漂移说明、两条同任务质性轨迹，以及明确部分非 Claude WorkArena L3 借以前研究值。质性错误模式不能估计各机制争议的统计比例。

Books 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`（Ch66）评价环境构建与可执行分母明确区分无法执行、失败与成功（约 2481 行），后文另区分未执行和预算失败（约 4088 行）；不重复添“跳过不是失败”的段。

## #561 Cascading KV v3：同机制的新对照和实现边界

[v2](https://arxiv.org/html/2406.17808v2)已有级联存储、strided prefill、1M passkey 与声称的 6.8× 对比，不算本窗的新机制。[v3](https://arxiv.org/html/2406.17808v3)附录 Tables 6–10 增列 MInference、PyramidKV 和 MInference+Cascade 的单层 attention/全层 prefill 延迟及 LongBench/InfiniteBench。给出了 sparse prefill+dense decode 与级联持续裁减不同阶段的反例。一处比较要固定 cache 或清楚标明不同预算；MInference 在披露 GPU 的长输入会 OOM，不能把失败点拿来算加速。8B A6000、70B 4×A100 的环境不互换；单层/全层、passkey/复杂任务不合并。实质修订，仅报告新增比较条件；不重写原 KV eviction 机制。

## #721 AQUA-KV v4：Qwen LongBench 表值替换

[v3](https://arxiv.org/html/2501.19392v3)和[当日 v4](https://arxiv.org/html/2501.19392v4)的 Table 2 与 Appendix E 逐表比对：Llama 列和 WikiText-2 PPL 保持；Qwen2.5 3B/7B LongBench 多个数值被替换，包含 uncompressed 和 HIGGS/AQUA-KV 对照。例如未压缩从 31.61/39.14 改为 38.80/46.82，AQUA-KV 2.09-bit 从 29.92/39.27 改为 38.31/46.43。故旧版 Qwen 7B 在该行看似超过未压缩、v4 实为略低，不得沿用旧方向。不能推定换表原因（原文未解释），也不能从 70B、131K、batch=1 的 cache GiB 列读出所有 Qwen 配置内存费。保留同表的 accuracy 边界，不据此承诺量化 wall time；仅报告修订，若资料引用旧数才触发定点勘误。

## 代表性非实质修订

| 榜位、精确比较 | 判定 |
| --- | --- |
| #512 [DropBP v3](https://arxiv.org/html/2402.17812v3) → [v4](https://arxiv.org/html/2402.17812v4) | 正文机制及主要评价论点没有因该版的作者等贡标注与 NeurIPS checklist 改变；不重收原反传机制。 |
| #619 [REPA v2](https://arxiv.org/html/2410.06940v2) → [v3](https://arxiv.org/html/2410.06940v3) | 已有 Fig. 8 的两类 target encoder 对照；新版补解释、复现声明及会议信息，不按文字扩充认作新机制或新对照。没有带日期的独立 release 事件则不认定同日首次公开 artifact。 |
| #791 [Concise Reasoning v1](https://arxiv.org/html/2502.20122v1) → [v2](https://arxiv.org/html/2502.20122v2) | 标准化文章区文字差分仅见作者字段变化；同榜 Replacement 不是新机制。 |
