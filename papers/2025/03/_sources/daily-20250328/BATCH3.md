# 2025-03-28 Daily：第三批准入与去重抽核

只看本批未核具名材料；首批正式证据、第二批原案不重读。New 均见 [03-27 官方原榜](DISCOVERY.md#官方原榜)，下列时间为精确 v1 提交 UTC。分数是作者提案，尚无独立回执。

| 位置与版本 | 具体增量及拟分 |
| --- | --- |
| #55 [HM-Diffuser v1](https://arxiv.org/abs/2503.20102v1)，03-25 22:52:46 | 固定训练轨迹时长不能直接覆盖更远计划，PTE 先拼接训练轨迹、再由分层扩散生成不同时间尺度，检验真正 OOD 规划时长及中程拼接误差；不从训练拼接推闭环不累积误差。2+2+2=6。 |
| #67 [TheoryCoder v1](https://arxiv.org/abs/2503.20124v1)，03-26 00:10:01 | 用观测合成低层环境 transition，再让高层操作调用模型做双层计划，而非 LLM 直接输出政策；检验只有网格世界的反侧、动力学正确性与无效合成。2+2+2=6。 |
| #97 [ODS v1](https://arxiv.org/abs/2503.20201v1)，03-26 03:51:32 | [早期固定代码卡](https://raw.githubusercontent.com/sentient-agi/OpenDeepSearch/f5fe0a62401ca9d6d835a3e43c9b59c45b7e79c2/README.md)已描述检索/推理组合及 SimpleQA；不作代码或普通组合首发。[精确 v1 §3.2 Table 4](https://arxiv.org/html/2503.20201v1#S3.T4) 的同 Llama3.1-70B 局部对照里，仅加入 Search 时 500 条 SimpleQA 提高而 FRAMES 34.3→27.6；叠加规划组件才能回升。这个具名反例改变“加检索即提升多跳”的判断，不把不同预算当公平或宣称新通用 Agent。2+2+2=6。 |
| #179 [Self-ReS v1](https://arxiv.org/abs/2503.20362v1)，03-26 09:39:58 | 均匀抽帧会错过事件；独立反射路径用同模型浅层注意力按问题打分，最终跨路径选 top-Nv 视觉 token 而非整帧。比较多次读出和合流的成本，不从较少最终 token 推端到端收益。2+2+2=6。 |
| #202 [Latent Beam Diffusion v1](https://arxiv.org/abs/2503.20429v1)，03-26 11:01:10 | 把跨图叙事一致性从逐图采样改成 latent beam 的路径排名，cross-attention 用于候选评分、裁剪；核按序一致性与提示保真、搜索费用和人评不确定性。2+2+2=6。 |
| #221 [Dissecting and Mitigating Diffusion Bias v1](https://arxiv.org/abs/2503.20483v1)，03-26 12:13:35 | 区分相关特征与干预后生成分布改变；条件/无条件模型分别检验公平性与画质，保无害审计和质量反侧，不外推成控制任意属性或公平保证。2+2+2=6。 |
| #231 [MLLM-Selector v1](https://arxiv.org/abs/2503.20502v1)，03-26 12:42:37 | 数据必要性取决于先建立的指令模型状态。按分数排序后切等大小组，每组等量抽取，组内按分数 softmax 加权；只保证跨分数段取样，不宣称语义多样性。核 seed 训练、全池评分、排序分组和二训成本，区分不足 1% 的局部点与约半量级比较。2+2+2=6。 |
| #278 [Model Merging for Long-to-Short v1](https://arxiv.org/abs/2503.20641v1)，03-26 15:34:37 | 在快/慢两个已训练 checkpoint 合并，不等在线 token 截断，比较长度–正确率取舍、模型尺度和自我修正，不承诺任意 checkpoint 兼容。2+2+2=6。 |
| #635 [Flow/RBF v2](https://arxiv.org/html/2503.19385v2#A5) 对 [v1](https://arxiv.org/html/2503.19385v1#A5)，v2 03-26 12:12:38 提交、03-27 Replacement | 重要修订拟入、不重复评分。App A5 把一条基线的 resampling 从 v1 的无显式门槛描述限定为按 ESS 门控，补未重采样时保持 identity 及重采样后重置权重。实现判据可影响预算和复现，不宣称主 RBF 算法或比较结果改动；App A2 的主要漂移/边际推导只是编号移位。实际阈值与是否有独立新实验另核，未见则仅报告修订。 |

**具名去重。** #12 [LogQuant v1](https://arxiv.org/html/2503.19950v1) 的作者 [二月公开全文](https://www.researchgate.net/publication/388733634_LogQuant_Log-Distributed_2-Bit_Quantization_of_KV_Cache_with_Superior_Accuracy_Preservation) 显示 Chen Han 02-06 / 02-12 上传两份全文，确含 log-sparse 2-bit 机制、Llama3.1-8B/H100 Figure 8 和 LongBench 分组 Table 4（16-bit 对照前两格 71.42、59.78 等与 arXiv v1 相同）；原榜是 New，不是新核心。另实取 [03-27 02:15Z 作者仓回放](https://web.archive.org/web/20250327021542id_/https://github.com/Concyclics/LogQuantKV)（当窗，不作为更早的独立证明），固定 README 链到上述作者全文及 workshop `E26zsSXT3J`，和匿名 review `PHrqpxUczG` 不混；OpenReview 两个 forum/PDF/检索仍按 [触发源](SOURCES.md) 留保留条件。

**给复核的 GAIA-2 差额。** #241 [arXiv v1](https://arxiv.org/pdf/2503.20523v1) 不当 03-27 首发。[03-26 14:22:53Z Wayve 官页回放](https://web.archive.org/web/20250326142253id_/https://wayve.ai/thinking/gaia-2/) 已描述架构并引 [03-26 14:36:53Z Drive 文件页面回放](https://web.archive.org/web/20250326143653id_/https://drive.google.com/file/d/1L_FwiQS0KvrzERaYeG08AA1GO5HpIMfq/view)（均 BJT 03-26）。后者内嵌相同文件 ID、PDF 名和 `29331554` 字节。实际读取的同 ID Drive 与 Wayve 站 [当前原 PDF](https://wayve.ai/wp-content/uploads/2025/03/GAIA_2_Technical_Report.pdf) 内容同 SHA `54ea32586c9932829ce026538abdcba1f6c35368a75149667a9dd09446612edb`，23 页；arXiv v1 29,380,353 B、21 页，SHA `f09e203c36ea055b90ff1d7cf65df7807ccb0aba48f418966adc7477af3dceb1`。Fig. 2/3 同一架构；Fig. 13 官网页 PDF 验证 loss 2,048 / 其它指标 250，而 arXiv v1 为 1,024；保为原件口径分歧，未看到新的独立能力测试，不作为新论文或可复用数值。历史 Drive 回放只有文件对象及大小，不声称回放 PDF 的逐字 hash。仅仿真模型边界，不采用有风险的场景操作内容。

**其它代表排除。** #6 VisualQuest 是新风格的数据集与模型排行，未提出剥离先验知识的对照；#292 SAFEQA 摘要把质量评估专用特征、数据、偏好同时引入，现未找到独立“自知”量或可用因果，不能按术语准入；#329 Reason-RFT 现有 v1 题摘只支持常规 CoT-SFT 加 GRPO 在特定任务应用，没有用已知收益以外的差额支持入选。#332 初判搜索链组合近邻，后以实际反证改判，见 [末次闭合](DISCOVERY.md#末次题摘门槛闭合)。#31 崩溃复现和 #165 对抗越过防护仅登记范围排除，不读/传播操作材料。
