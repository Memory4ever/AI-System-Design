# 04-03 Daily：具名修订与有界扩展

作者停点，非独立回执。仅北京时间 04-02 的 [CS 原榜](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)。本批三个 Replacement 按修改影响读必要文段，三个 New 只取训练与分片、RAG 的具名节点，不关闭同区间其它榜项。未执行任何代码或复现实验。

## 三项修订

| 本窗事件 | 直接差额及取舍 |
| --- | --- |
| #623 [WebDreamer v2](https://arxiv.org/abs/2411.06559v2) | v1 已用 GPT-4o 短视野模拟；v2 [§3.3](https://arxiv.org/html/2411.06559v2#S3.SS3) 才用约 310 万网页交互的前后状态差异描述训练 Dreamer-7B，描述由教师生成，非物化环境。附录 D 的 44 项/141 状态/279 偏离动作是 checkpoint 内部量尺，不能当现实完成证明。v2 表 1 的 Online-Mind2Web 35.0/31.0/37.0 分属 Dreamer-7B/原 Qwen2-VL-7B/GPT-4o，同人口对照；真实网站没有回滚树搜同表对照。表 3 的域内 25K/环境过滤相同 query，不等站点或状态完全独立，Reddit 15.9 持平。只保专用模型与适配代价，包括采集、教师、训练和实际行为核验；Ch79 已分预测、真实执行与反馈，不因这一小样本新增规格。 |
| #706 [Forgetting Transformer v2](https://arxiv.org/abs/2503.02130v2) | 比对精确 [v1/v2 Fig. 3](https://arxiv.org/html/2503.02130v2#S4.F3)：可见阈值 (0.5→0.1)。[v2 F.10/Fig. 28](https://arxiv.org/html/2503.02130v2#A6.F28) 补记显示阈值 >0.1，原图注未列。§4.2 对两头局部/远距的定性段仍在；两版主文 Table 1/2 的 HTML 表格正文去标签后逐字相同，未检全论文每条结果。仅保可视化证据纠错，图上未画不等真实为零，不把门槛当执行剪枝、不指认为新算子或重训。未以像素反推阵列。 |
| #707 [Reactive Diffusion Policy v2](https://arxiv.org/abs/2503.02881v2) | [v1](https://arxiv.org/html/2503.02881v1#S5.SS2) → [v2 §V-B 表 II](https://arxiv.org/html/2503.02881v2#S5.SS2)，剥皮任务 DP + raw tactile image 的 All 从 0.03 改为 0.41；DP + tactile embedding 均为 0.39，视觉 DP 均为 0.44。v1 用前两项差解释高维输入退化，v2 改说成绩接近并提出 embedding 对纹理变化更稳的观察；未披露旧行变化具体起因，不签跨纹理泛化或物理安全。附 G/H 新列人机协议/超参，不是首次提出快慢策略或跨传感器。保控制与输入表征的归因反侧，Ch26 不改。 |

## 三项扩展

| 本窗事件 | 采用命题与正式进度 |
| --- | --- |
| New #259 [SCARLet v1](https://arxiv.org/abs/2504.00573v1) | 2+2+2=6，标准。原完整题摘、§3.3–3.5/§5.2 核同一共享上下文上造多任务，再抽样遮挡 passages，读固定生成器真值 token logit、以 ridge 回归作每段标签。线性系数不能显式识别交互项或固定一段的跨语料因果效应；它也不是在线可得的标签。[GTI Table 3](https://arxiv.org/html/2504.00573v1#S5.T3) 的 Contriever HotpotQA nDCG@1 33.3→41.3 是相关性人口，不是回答事实率；§5.2 的主要端到端消融没有单独移除归因，保生成器、数据制备、遮挡与训练的费用。仅报告，不批准普遍检索排序。 |
| New #265 [Open-Qwen2VL v1](https://arxiv.org/abs/2504.00595v1) | 2+2+2=6，标准。§2.2–2.4 切换图像分辨率并按视觉+文字实际长度做约 4K packing；报告 8×A100 40GB、442 GPU 小时、约 5B packed tokens 的学术预训练路径。§4.1/Table 5 用同一已 packing 的 base 比 0-shot vs 8-shot，不是 packing on/off；§4.2/Table 6 解冻视觉编码器平均升但 MMMU 退。29M 对、过滤、分辨率、基座初始化与 SFT 都不能从厂商 tokens 比例中消失。是第三方工作，不当 Qwen 官发；不声称下载或验证了所有开放资产。仅报告。 |
| New #267 [CFP v1](https://arxiv.org/abs/2504.00598v1) | 3+2+2=7，深入。§3.1–3.3 以仿射依赖及分片内闭合检查构造候选块，只枚举入口布局，不给整图移除通信。§4.4 式 8/9 仍对段内执行、段内通信和相邻段 reshard 分项计价，以所述显存模型约束搜索；§5.5 的 BERT/GPT/LLAMA 隐层例子仍要编译测量 (2×81+2×9=180) 份程序，按形状相同不能自动复用第一层与后续层。§5.1 A100 PCIe TF32、V100 NVLink FP16 的组间结果非一个变量；§5.4 承认剪枝丢掉部分全分片方案，不授全空间最优或更省显存。只记编译/实测取舍；Ch37 的消费者通信与切分边界原理不因此改写，不把局部搜索器扩张为全局规则。 |

[六项独立回执](INDEPENDENT.md#六项扩展的证据及-books-复核)已核版本、实际差额及仅报告处置。三个 New 的 `arxiv.content/findable` DOI `registered` 原值，按 #259/#265/#267 依次为 04-02 02:15:11Z、02:15:42Z、02:15:46Z，为公告上界而非实际公告时刻；本日原榜仍是直接日期证据。FoX 仅核图注与相关表，RDP 不由新版反推旧实验；CFP 的实际 profile 与内存剪枝反侧保留。此次无新增 Books 写入，不代整日。
