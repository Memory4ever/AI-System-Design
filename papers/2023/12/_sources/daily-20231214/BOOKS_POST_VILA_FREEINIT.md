# 2023-12-14 Daily：VILA 与 FreeInit 独立 Books 写后复核

复核者：Goodall（非本日报作者，未写两处 Books）

结论：通过

只验 [写前批准的两处窄差额](BOOKS_PRE_VILA_FREEINIT.md)及实际邻接；两段由主对话写入，本回执不代日报 §6，不验邻段中的其它来源。

## VILA｜Ch28

- 实读 `TRAIN-PRETRAINING` [Mid-training 阶段交接](../../../../../books/part-04-training-system/28-pretraining.md#mid-training能力生产链中的独立阶段)当前实际段落：前段定义入口 checkpoint、数据和预算、retention 与出口评价；新段把视觉零样本、视觉上下文示例、原文本回归设成三条独立的验收线；后段仍讨论混合时机与累计曝光，未把视觉对照说成时机或比例的因果结论。
- 对照 [确版 v1 §3.1/T1](https://arxiv.org/html/2312.07533v1#S3.T1)：(b)/(c) 都用 Transformer 投影、SFT 都更新 LLM，只比较视觉预训练阶段的 LLM 更新。0-shot 综合同为 66.8，4-shot 57.6→68.8；OKVQA 0-shot 47.1→44.8，且综合分混合准确率与 CIDEr。实际正文保留反侧和口径，不把另一个 Linear projector 组拼进对照。[§3.2–3.3/T3–4](https://arxiv.org/html/2312.07533v1#S3.SS2)注明图文对的重新匹配、文本丢弃；文本 SFT 的 MMLU 对照 51.2%，两种联合组 51.4/50.9%，不认证统一恢复，书稿未搬这三个值。
- 回退实际在段末：记录语料、可训练部分、后续 SFT 和三路回归；未过训练收益或原能力门时保留已验的冻结接入或原文本路径。没有从同一配方的 4-shot 成绩推出一律更新主干。

## FreeInit｜Ch24

- 实读 `MULTIMODAL-GENERATIVE-PARADIGMS` [频带、噪声时钟与执行网格](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#频带噪声时钟与执行网格分别改变什么)当前实际段落：前段 SCoRe 是改变候选的再生时刻，FreeInit 改的是下一轮采样初态；后段仍是 decoder 像素监督、冻结与梯度传播的区分，不是另一种初噪调整。新增不重复候选初噪搜索、频带交换或扩网格。
- 对照 [确版 v1 §4/Fig. 7 与式(8)–(11)](https://arxiv.org/html/2312.07537v1#S4)：先生成，用第一份高斯噪声按前向日程把自产 latent 投回末端，保留三维时空低频，拼入另一份独立噪声的高频后重新去噪；不是当前轨迹加几步，不用真实视频作本机制的参考。正文限定统计失配，不认证重整后的分布与训练相同。[§5/T2 与 Figs. 9–10](https://arxiv.org/html/2312.07537v1#S5)有滤波/不重整的反侧，首轮边际较大，等求值次数比较不等墙钟。书稿未拼表或把有限结果推广为越迭代越好。
- 回退实际在段末：频谱变换和每轮完整去噪均计费，独立验时序、纹理、提示对齐；弱相关、错误结构传递或净收益不合时保留原独立高斯采样和可信参考。没有以时序代理代真实运动验收；“完整去噪”指重新走完该轮采样路径，不声称各轮步数相等。

两个 source-family 标记在 Books 各出现一次。实际标记所在整段（含末尾换行）SHA-256：VILA `f76de59299d693a10968d7a5d012f4b78d850f9d1920ca0581e3bf84e249cb3b`；FreeInit `028ecabd184f0cad1b76b0cbf9219c5f5533d89584f7abebfa1910595135b441`。未运行或复现实验，未修改 Books。
