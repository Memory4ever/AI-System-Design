# 2023-05-27：尾部第二组八对精确版本

非作者主协调。已按 05-26 北京窗的官方 Replace 与相应版本记录识别版本；实施定点章节/图表对比。不是全榜手工审阅。

| 项 | 具体差额与处置 |
| --- | --- |
| #583 BLOOM+1 [v1](https://arxiv.org/pdf/2212.09535v1)→[v2](https://arxiv.org/pdf/2212.09535v2#page=19) | v1 的俄语迁移、旧多任务收益早有。v2 Appendix L/Fig.17 新把随机初始化 BLOOM 同 continued pretraining/MAD-X 的既有预训练起点分开：随机起点在受测俄语 XNLI 近随机。Fig.19 的泰语/希腊语适配长度也是新切片，不与俄语冷启动汇总。不把继续预训练用的数据和原起点看作等成本或普遍语言迁移，收重要修订，仅报告。 |
| #591 Intrinsic Dimension [v4](https://arxiv.org/pdf/2212.12611v4)→[v5](https://arxiv.org/pdf/2212.12611v5) | 两次实 PDF 都 27 页；Appendix D 同一局部投影、Morse lemma、条件和式子；主要用 `ϕ` 统一符号，主合成数据和维数识别的表未变，不重计。 |
| #603 Trajectory Curvature [v2](https://arxiv.org/pdf/2301.12003v2)→[v3](https://arxiv.org/pdf/2301.12003v3#page=9) | v2 已有改前向耦合降曲率和采样试验；v3 Table 4 追加普通 CIFAR-10 的同配置 B 重实现 Rectified Flow：RK45 的 132→118 NFE、FID 2.66→2.45；相同 5 NFE Heun 对照 FID 37.19→24.40，两种 solver 不混为同延时，训练和耦合开销不免费。重要修订，仅报告新可比对照，不改采样章节。 |
| #630 Cross-domain Compositing [v1](https://arxiv.org/pdf/2302.10167v1)→[v2](https://arxiv.org/pdf/2302.10167v2#page=14) | v1 已有用生成背景辅训单视图模型与 2D IoU 代理；v2 Appendix H–J / Table 5 给多对象、更多视角的窄压力：20 个方向的椅子由原始 0.416、直接合成粘贴 0.491 到扩散增强 0.581，但仍披露薄部件还原困难。预测相机位姿与轮廓重合不是 3D 真值，增强成本与几何回归须另看。可收重要差额，仅报告普通对象图像。 |
| #663 RAFT [v1](https://arxiv.org/pdf/2304.06767v1)→[v2](https://arxiv.org/pdf/2304.06767v2#page=17) | v1 已有打分选样再监督更新，不能重复方法。v2 新 HH-RLHF (§3.1，Appendix A/Table 6) 同 SFT 起点给 PPO 与 RAFT/RAFT-LoRA 比较；选择代表 checkpoint 后 RAFT/PPO 的代理 reward 3.458±.023/3.448±.024，不足以认显著优胜，平均长度 70.1/55.5 不同。不同训练 budget/候选及多样性约束要计，不取具安全风险的例文。收重要修订，仅报告新有限适用性对照。 |
| #683 Multi-Prompt [v1](https://arxiv.org/pdf/2305.06221v1)→[v2](https://arxiv.org/pdf/2305.06221v2) | 作者、文字、图注和相关工作更新，层分割、交叉提示、对照数据表均原有，不能将新说明当新试验；不重计。 |
| #715 Prefix Propagation [v1](https://arxiv.org/pdf/2305.12086v1)→[v2](https://arxiv.org/pdf/2305.12086v2) | 两份都 10 页，Longformer 长文本上的 prefix 传播及主要成绩表在前版；引言/断行改写未改实验分支，保已知成本而不重计。 |
| #750 HARD [v1](https://arxiv.org/pdf/2305.14890v1)→[v2](https://arxiv.org/pdf/2305.14890v2) | 16 页两版，文字差集中在版本戳与作者单位，蒸馏机制、普通对照和限制不改变，不重计；不延伸到其它领域。 |

结论：通过本组四个差额的有界读回与四项排除。仅在作者按相同命题同步后复用，不代 New 与整日报验收。
