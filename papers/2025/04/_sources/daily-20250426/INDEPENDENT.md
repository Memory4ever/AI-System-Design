# 2025-04-26 首批独立准入

复核者：Mencius（Codex，本日非作者）。仅校准 [DISCOVERY 首批八项](DISCOVERY.md#首批建议待独立准入) 及邻近抽样；窗口为北京时间 04-25。实取 [04-25 05:02:41Z 官方 CS 原榜回放](https://web.archive.org/web/20250425050241id_/https://arxiv.org/list/cs/new) 1,974,466 B、SHA-256 `22a1fb6dbd0f8bf55dad255f4f543fcccf43b178d61e75d2f27a94ec0ee98298`，页头 Friday, 25 April 2025，377 New / 42 Cross / 244 Replacement；北京 13:02:41 的快照是已见榜面的上界，不是公告瞬间。逐份核榜位、完整题摘、精确 v1 页及其可见版本/撤回提示；日期依据本日 New，不拿提交时刻当首次公开，不宣称排除了全网早稿。本批不查其他版本、机构源或整榜。

| 榜位／精确原件 | 独立校准与后续证据边界 |
| --- | --- |
| #18 [Backslash v1](https://arxiv.org/abs/2504.16968v1) | **2+2+2=6，标准。** 在训练时用 rate–distortion 目标约束参数表示的可压缩性，和训练后选位宽/剪枝不同。正式区分估计率、实际码流/模型存储、训练峰值与运行时内存；核任务/精度对照和编码解码费用。论文所谓不降分不是码流无损或推理无损；v2 的提交字段不代本榜 v1。 |
| #25 [(Im)possibility of Automated Hallucination Detection v1](https://arxiv.org/html/2504.17004v1) | **2+2+2=6，标准；形式结论定点核条件。** v1 定义/Thms.2.1、2.2 把检测表为固定 `G ⊆ K` 的极限判定，未知 `K` 属可数候选族、可询问候选语言成员资格。正例情形与极限识别等价，不是所有语言族无解；正反标注情形给的是最终覆盖整个可数域的有标签枚举，不是少数线上负例就充分。继续核量词、对 `G` 的查询条件和可识别族反侧；无有限停止/样本复杂度、自然语言真假或 RLHF 生产保证。 |
| #68 [Sailor v1](https://arxiv.org/abs/2504.17096v1) | **2+3+2=7，深入。** 异构与跨区可用资源同时改变内存可行域、straggler 和成本，联合搜索、运行时/占用模拟和真实执行框架可改变集群计划。核预测误差、不对称带宽、并行配置搜索/重配成本、同步与输入负载，不能把异构资源可用直接等同高性价比。 |
| #117 [MCAF v1](https://arxiv.org/abs/2504.17213v1) | **2+2+1=5，标准。** 先按多模态相关度粗选段，再做时间扩张以及基于回答 confidence 的复查；改变长视频证据获取，不是只给已读帧换提示。核漏选、错误高置信停止、扩张及反思的额外帧/调用/时延。EgoSchema 的差额不能代表 Next-QA/IntentQA 或所有长视频。 |
| #228 [HMI v1](https://arxiv.org/abs/2504.17449v1) | **2+2+2=6，标准。** 共同层、按访问组织的领域树和任务参数换入改变不同模型租户共有部分的驻留；不能视作给任意现有租户共享 prompt 或 LoRA。核 hBERT/hGPT 如何构造、层共享和任务隔离、重用/换入费用；“10,000 hPLM”是受测服务规模描述，不等同时全驻留或并发 SLO。 |
| #283 [L3 DIMM-PIM v1](https://arxiv.org/html/2504.17584v1#S6.SS1) | **2+2+2=6，标准。** 在容量维度扩展的 DIMM-PIM 做 decode 的 MHA/KV 操作，GPU 保留其它计算，用布局、通信重叠和调度补跨设备成本。§6.1 的 DGX-A100 参数与实际负载 trace 支持模拟，不是 PIM 实机测量；核 MHA 与 GQA/MQA 不同 KV 压力、PCIe/内存通道及跨层依赖，6.1× 基线是特定 HBM-PIM 对照，不外推全部 decode 或 TTFT。 |
| #326 [Energy Considerations v1](https://arxiv.org/abs/2504.17674v1) | **2+3+2=7，深入。** 重构输入/输出 token 与 batch 分布，再将 serving 分支和实际能耗连接，不能用 FLOPs/利用率代替测量。核分桶如何近似到达与长尾、功率采样边界、线上/离线和相同 SLA 下比较；最大节能点不是某 kernel 或任意 workload 的保证。 |
| #367 [Sparse Frontier v1](https://arxiv.org/abs/2504.17768v1) | **2+3+2=7，深入。** isoFLOPS 比较更大稀疏与更小稠密模型，分别审 prefill、decode 容许稀疏率及至少一项任务反退。统计准确性说明限样本、置信与测试条件；稀疏拟合不是跨设备实测墙钟，synthetic/自然长上下文、同任务阈值和完整 selector 开销必须分开。 |

代表抽样只用本次原榜完整题摘：**#23 [Indic NER 分词比较](https://arxiv.org/abs/2504.16977)**不把 SentencePiece 与 BPE 当互斥算法，现有是特定任务语料/分词配置的比较，不批准通用分词结论；**#141 [ASQ](https://arxiv.org/abs/2504.17263)**确有学习尺度与非均匀码表，题摘给定的代表实证是 ResNet34/ImageNet，不由这一例推定同 LLM 路径的长期增量。**#196 [Qwen2.5/KV260](https://arxiv.org/abs/2504.17376)**单次配置比较混合 AWQ 与 CPU/FPGA 任务分置：保具名线索，须有可隔离的流水、量化或 offload 对照才另判，不以本次题摘替作者做最终排除。

本批准入 **8 项：5 标准、3 深入**。未签正式证据、Books、来源完整性或 DAY，未查 Kimi-Audio/其它官发或具名 Replacement，未用 Catchup、未访混元。只写本日独立回执；不改日报、作者发现稿、Books、State 或 Git 索引。
