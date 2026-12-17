# 2023-12-02：第二次证据补批 B（八项）

非日报作者独立实读，接[第二批校准](CALIBRATION_SECOND.md)。只核确版必要段落与对照；未重跑代码、基准或已完成的首次证据批。

| 原件 | 审阅与实际稿处置 |
| --- | --- |
| [RDMA SpMM v1](https://arxiv.org/html/2311.18141v1#S6) §§III、V、VI/Figs.3–5 | 轮次同步与一侧细粒度请求的差异成立；DGX-2 上 Nm7/Nm8 的 128 列较少工作在 16 卡可能变慢，跨 Summit 的每卡约 3.8 GB/s 是共享注入口径，非网卡额定规格或任意消息流。SpGEMM 是偏计算，官方列大 isolates 上 CUDA-aware MPI 可相当，不外推 EP 或多节点线性扩展。原稿「实测共享带宽」宜改为「共享链路的平均每卡份额」；无新 Books。 |
| [Packrat v1](https://arxiv.org/html/2311.18174v1#S5.SS3) §3/T3/Fig.11/§7 | CPU 固定资源和 batch 分给多实例，使用单实例测得的样本优化；双配置交叠而非无代价迁移。T3 的 TorchServe BERT 1.43× 确为 Graph；GPT-2 1.71× **明确脚注为 Eager**（Graph 当时不可用），需修现 §4 的合写，均为跨批尺寸平均，Inception-V3 另一次流量阶跃的 5 s/2–3× 不用于两语言模型。无 Books。 |
| [ICL Invariance v1](https://arxiv.org/html/2311.18194v1#S3.SS1) §2.1/Figs.1–2/§4 | 定义是交换完整演示对保持 query，DeepSet 满足特定问题的集合置换；改位置编码让 Transformer 更接近，不证明一般有因果 mask 的模型严格不变。OLS/ridge 是此任务参照，不能外推自然语言所有提示或抛弃顺序。仅报告。 |
| [LMRL Gym v1](https://arxiv.org/html/2311.18232v1#S5) §§4、5、6 / Fig.5 / App.C.4、C.6 | 原 PPO 少于 100k 样本，离线法用已经构造的轨迹，不是同交互预算。Maze/Text-Nav 去定位使各算法下降；并非所有 Wordle/Maze 结果都支持 PPO。训练与评估的 Stockfish 对手固定同 Elo，20Qs 也复用生成资料的模拟 oracle；有限模拟不能证明真实环境或泛化。仅报告。 |
| [TrustMark v1](https://arxiv.org/html/2311.18297v1#S4) §§4.1–4.2/T1–2 | 画质与 bit 恢复分别度量，125/25 ms 是 RTX 3090 作者报告的平均编码/解码，不是服务延迟。仅授权溯源，不给规避办法；论文受测噪声恢复率不能替部署事件假阳性、身份或内容权属。只报告。 |
| [CDS v1](https://arxiv.org/html/2311.18608v1#S4) §3.2 / T1–2 / §4 | 从现有上采样 self-attention 中取得空间块匹配，附加一致性目标，没有因此免本次编辑迭代。T1 对 DDS 的 DINO 距离下降而 CLIP Acc 略降，T2 是不同人评协议。示例不能证任意输入、三维结构或边界固定。仅报告。 |
| [RPQ v1](https://arxiv.org/html/2311.18724v1#S8.SS2) §§3–8 / Figs.5–7/T4–7 | 图邻域与访问路径共同监督压缩键；在 SSD/内存混合、8 搜索线程、95% Recall@10 的 GIST 点 142.3→251.98 QPS，SIFT 仅 12% 提升，训练开销与不同图的容量仍计。T7 纯内存各数据集用了不同 recall 门槛，不拿来与混合结果等价拼接。仅报告，部署结论还需索引版本和真实任务。 |
| [AlignBench v1](https://arxiv.org/html/2311.18743v1#S4.SS1) §§3–4/T4–5 | 400题×8模型是抽样人评对照，三种 GPT-4-0613 judge 的系统 Pearson 是 `0.998/0.999/0.998`（general/rules/ours），不是三者 0.998；样本 Pearson `0.618/0.628/0.638` 是按题相关再聚合，不能代替 pairwise 或解释质量。写作与开放切片方向不一。修实际稿的 T4 描述，不混 CritiqueLLM 训练，无 Books。 |
