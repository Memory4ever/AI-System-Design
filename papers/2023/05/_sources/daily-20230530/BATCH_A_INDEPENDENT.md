# 05-30 第一批八项独立审阅与 Books 写前判断

主协调、非日报作者；核 2023-05-29 北京窗与实际 §3–4 的八个原榜 New。结论：八项的确版证据和所述限制通过。下列写前判断不批准任何脚本执行或不受限 Agent 操作，也不代日级终审。

- [LATM v1](https://arxiv.org/pdf/2305.17126v1#page=7) §3–4/Table 2 的 Word Sorting 59.2→98.3 是同便宜模型从普通推理改用已制备工具，99.1 是 GPT-4 消费同类工具；94%±2% 与 95%±4% 是路由和需制作判断，不是整条任务。Ch78 现有资产和 executor 分责未把**跨模型的制作/验收与每次调用的配置**直接讲清；准一处窄段补“同任务族先制作并独立测试的工件，可换较低成本的调用方；回本取决于实测复用、失败、回退与维护，不从合成任务成绩授权执行或保证更省”。旧固定工具、普通推理与人工回退保留，不搬数字成线上的结论。实际写后另核。
- [AlignScore v1](https://arxiv.org/pdf/2305.16739v1#page=6) Table 2 的 SummaC 87.4／88.6 与 XSumFaith 79.4／75.8 显示规模方向不恒定；区分来源一致性、客观事实和部署阈值。只报告。
- [Backpack v1](https://arxiv.org/pdf/2305.16765v1#page=5) 的固定 sense 向量与上下文非负读出是**输出侧合成**，并没有把常规 Ch12 输入行换成上下文输入。170M/124M 对比同训练步数和 token batch，PPL 20.1/20.2、BLiMP 76.3/81.9，非同模型大小或同 FLOPs；不把干预、词法相似和整体能力互证。拒绝所提 Ch12 插段：该节明确只拥有输入及训练接口，Ch18 的目标读出分责保既有描述，单小模型结果不足以新增通用输出设计建议。保报告窄例。
- [ICL Shift v1](https://arxiv.org/pdf/2305.16704v1#page=6) Fig.1–2 按噪声与位移强度分别读，合成 10 维回归里严重位移双反退，不用 OLS 相似证明模型具同算法。只报告。
- [Randomized Position v1](https://arxiv.org/pdf/2305.16843v1#page=4) 固定 token 数、长坐标集的排序子样本；Table 1 Missing Duplicate 54.0→100.0、Parity Check 多数近随机。训练到 40，测 41–500，跨初始化和学习率择优须明示；Ch13 已解释生成坐标和真实序列预算分责，不额外写。
- [DPOK v1](https://arxiv.org/pdf/2305.16381v1#page=8) 使用当前模型轨迹、逐步骤参考 KL 与整图代理，同普通固定数据 SFT 有训练接口差别。Figs.3、4 与 Table 1 各有 prompt 分母，代理模型曾学自人评不等当前独立人评；只报告良性普通图像，不作语言 DPO 或通用最优。
- [Sparse Retrieval ICL v1](https://arxiv.org/pdf/2305.17040v1#page=9) Theorem 1 的分隔可识别性与之后稀疏特征构造分开，Fig.3 是高斯/Rademacher 合成受限学习，不授真实模型内部机理或部署推断。只报告。
- [Few-shot FT vs ICL v1](https://arxiv.org/pdf/2305.16938v1#page=4) 16 例、10 seeds 的 OPT 受测格，30B MNLI OOD 差 0.00 而其它任务/配置可不同；FT checkpoint 选择与 ICL 固定提示另计，同样本支持不意味着同系统成本。只报告。
