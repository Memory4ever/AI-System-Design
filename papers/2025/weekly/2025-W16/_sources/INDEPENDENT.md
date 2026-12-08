# W16 独立复核

2026-12-08（北京时间），主协调为本周报告及 Ch27 实写的非作者。逐一确认 [04-14～04-20 七份 Daily](SOURCE_RECONCILIATION.md#日级窗口与原停止位置)的路径、窗、完成状态和 §6，覆盖 04-13～04-19。复用原件和已验判断；窗内日报候选未迁日。复查周源夹窗、具名 GitHub 标签/主线题名与 PyPI 包时钟、arXiv 具名历史 `New` 与 DataCite 界；这些范围均不扩大为全主题或全部实现。Ray 403、明确暂停与受限入口均不绕过。

## 正面证据、排除与复核问题

- [首批四项](FIRST_BATCH.md#实际首批准入)：DeepSpeed 确版 pass 排期、连续缓冲及 optimizer-less 守卫；INTELLECT-2 的四步只对应 DeepScaleR；SGLang wheel 仅证 receiver 的替代分派；DataDecide v1 §§2.4、3.2–3.4 区分金标、同预算前沿、默认种子和近目标/数学反侧。
- [第二批五项](SOURCE_RECONCILIATION.md#第二批实际独立准入)：Megatron RC3 的计数和结束判据不替回收；Transformers 4.51.3 的 `glm4` AutoClass 不替模型质量；JAX #27873 的实际对象属性及 `wraps` 对照不扩大到所有包装器；TensorRT-LLM RC 的声明、双游标、尺寸检查不抹掉已存在的请求接口；METR 只取 04-16 原评早期 checkpoint 与更新题集，不引用风险任务、性能或给 OpenAI 官件补日期。查的是机制成立范围，不是端到端测试。
- [具名三项](SOURCE_RECONCILIATION.md#具名增量的后续筛选)：WorldMem v1 §6.1、§6.2/Table 7 确认库增长、遮挡和读入 8→16 的反退；SAIL v1 §4.3.1、Table 6 区分相同语言初始化及 token 口径、SigLIP 的前置训练和空间/知识反向；InstructRAG v1 §5.2/Table 5 的无图和去两个 agent 分开，只采 HotpotQA 的选择问题，不外推通用规划。当前章位均有机制落点，三项不写书。
- 必审排除和分层抽样：M1 Fig. 3 正文年份与图注不同，右图是 8K/峰值吞吐推算，不是实测固定墙钟；xVerify 5,366 和 6,468 分别为增强前后，核 §4.1.2–3 及附录，撤销原矛盾理由，不因修正就把预测分当独立真值；Heimdall 抽样和逐解重复不等总费用；Layer-wise 的同族关联不建立跨族阈值；BitNet 的 LFS 元数据不证明部署及可比设置；vLLM formatter、FlashInfer LSE 返回和 KServe 日志的可选字段只保局部实施差额，不扩成传输、kernel 或权限保证。上游 W17 的 MAGI-1 及 Prime 成品保窗外，不迁日期。核对上述修正均实际写入来源账。

## Books 实际写后

按 [Ch27 写前、作者回读与独立 POST](BOOKS_PROPOSAL.md#pre实际写入与-post)，实际读 Ch27 的 DataDecide 段及独立末注，并顺读 Data Mixing Laws 和后面的条件表示段。正文保留同预算单尺度基线、目标 1B 正确率、默认种子差、排序反转与两数学任务；没有把代理似然或实验前沿提升为普遍规律。原邻接和 W15 OLMoTrace 两处未重写。独立 POST 通过。其余项的已有覆盖和仅报告理由与日报原处置不互换。
