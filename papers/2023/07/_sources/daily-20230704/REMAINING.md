# 2023-07-03 北京日窗：具名主题准入

对应[日报](../../04/README.md)。编号固定为 [Mon 3 Jul 原始公告](DISCOVERY.md#公告与窗口)的行号；下列 DOI 时间为 07-03 UTC 登记，不当作当日精确公告时间。逐项采用作者／官方确版，后续出版卡只用于辨明家族。没有复现实验或运行制品；下列为作者侧处置，非独立签收。

## 入选及证据

| 位置／确版；DOI 登记 UTC | 必要机制、原始对照及反侧 | 范围 |
| --- | --- | --- |
| #24 [CASTLE v1](https://arxiv.org/html/2306.17204v1)；00:55:53 | §4–6 将连续观测映至离散簇、从轨迹拟合概率状态机，再用当前 MDP 求出的策略主动补采样。§7 表 1 同为 2,500 示教轨迹的 Lunar Lander，手工映射与 LDA＋Power Transformer 最佳策略回报分别为 213±80、103±138，五次运行均值。 | 映射产生状态混叠，恰是可验的反侧；整套参数化比较不是只改一个超参，也不是证明恢复了真实状态或可校验安全模型。 |
| #28 [HYDRA v1](https://arxiv.org/html/2306.17237v1)；00:56:43 | §4.1–4.2 明示模式标注；仅在稀疏移动段原示教状态上用 waypoint controller 补稠密动作标签，供模式误判时的稠密备用接口训练；密集接触段不重标，也没有新轨迹。图 3 是 3 seed 的 best checkpoint；NutAssemblySquare／ToolHang 不重标版下降约 7–8 个点。图 4 真机 PegInsertion 为 50 示教、32 rollouts、41% 完成而该 BC-RNN 未完成插入。 | 图 3 不是固定最终训练点，图 4 样本少；专家标注、模式切错与控制器都算成本。仅桌面操作。后续 [CoRL 官方版](https://proceedings.mlr.press/v229/belkhale23a.html)在 11 月，未用其结果替换 v1。 |
| #46 [HPC-Coder v1](https://arxiv.org/html/2306.17281v1)；00:57:46 | §5–7 对同一 PolyCoder 继续训练；图 5 约 50k 样本后验证 perplexity 仍改善，但下游分数降低。图 6–8 分离测试通过率与构建率；§7.4 的 88% 对 86% 是两个仓代码变更是否变慢的分类结果。 | 不当作生成程序的运行加速，更不能把编译成功替代语义测试。后续 [作者项目](https://github.com/SpeedCodeOrg/LLM4PP)指向 ISC 2024；正文只采用当日 v1。 |
| #56 [Citations as Queries v1](https://arxiv.org/html/2306.17322v1)；00:58:44 | §3–5 以引用上下文/已有文本复用作为可监督的引用位置，分离首阶段检索、评分与重排。表 2 Wiki 的 baseline MRR .478、BART .927、仅 span 监督 .895、无监督 RAG .077；Maqrizi 同一 BART 完整/仅 span 为 .948/.947。 | 已有引用至来源的候选重排、特定旧文献任务与候选集，不测开放 web 无引用的事实归因，更不能由分数推知引用真值。 |
| #100 [Ternary support/mass equalization v1](https://arxiv.org/html/2306.17442v1)；01:01:40 | §2 分开阈值支持域等分与占用质量均衡。§3 表 1 CIFAR10/ResNet8 的 BRECQ W2/A32：原生 25.78%、MQuant 63.54%、TQuant 58.00%；表 2 W2/A4 的 QAT 中排序反向，MQuant 68.25%、TQuant 82.62%。 | 表 1/2 改了激活精度与训练方式；可说明选择依赖设置，不可把反转只归因于是否 QAT。RTX 2070 报的是 PTQ 预处理时间，不是部署吞吐。 |
| #111 [FedBone v1](https://arxiv.org/html/2306.17465v1)；01:02:13 | §3.2–3.4 把各端任务头与云端共享骨干拆开，端间交换中间表示/梯度，再做冲突梯度投影。§4 表 3 对 Swin-B，FedAvg 客户端 33.32 GB，FedBone 客户端 3.31 GB、服务端另 32.12 GB。NYUDv2 表 1 的分割均值 42.34 对 FedEM 40.55、FedAvg 39.51。 | 只取通用 ML 与公开场景视觉对照；客户端降本不能替代云端、通信与并发预算，未凭分离设计证明隐私或安全。 |
| #127 [SSAM 系统扩展 v1](https://arxiv.org/html/2306.17504v1)；01:03:10 | 官方明确与[2022 先行版](https://arxiv.org/html/2210.05177v1)文字重叠；后者已有 Fisher／动态稀疏扰动，不计新发。只收 v1 §IV-D/V-D 的结构掩码和显式参数梯度／隐式中间梯度分离：表 VI 的 CIFAR ViT 单步 A100，原 SAM 4.10 s、隐式 1:2 为 3.58 s、2:4 为 3.53 s。 | 同方法家族的系统扩展、只记差额；具体形状、稀疏后端及两次梯度路径仍需计费，非一般稀疏 mask 自动提速或生产加速。 |
| #142 [Synthetic distillation/replay v1](https://arxiv.org/html/2306.17560v1)；01:04:29 | §3.2 将受冻结教师软标签约束的 synthetic distillation 与旧类合成样本 replay 分开。CIFAR100 表 3 在 25 阶段时，LUCIR 57.07，SD distill 62.15，SD Replay 59.59，两者 61.73；5/10 阶段两者指标更高。 | 不是每项都叠加获益，不等合成样本替代真实存档；生成、teacher、筛样和回放容量都算，图像分类证据不能直接推及 LLM。 |
| #189 [X-RiSAWOZ v1](https://arxiv.org/html/2306.17674v1)；01:07:20 | §3–7 将人工校对和实体 slot 对齐用于跨语言任务对话并保留端到端状态/action/API 口。表 2 喂每项 gold input；表 3 不喂 gold，法语完整方案的 JGA 30.85、dialogue success 11.83，few-shot only 为 20.66／5.17（组合变化，不能只归因于字典）。 | 逐项准确不等端到端任务完成；小数据及翻译实体误差不能外推现场任务。官方 [ACL 卡](https://aclanthology.org/2023.findings-acl.174/)只给 July，不靠它定日。 |
| #216 [Grounded Rationales v1](https://arxiv.org/html/2306.17778v1)；01:09:48 | §3.2–3.3 做高层视觉回读及可验证的跟踪/re-ID surrogate。表 2 ACRE Compositional 全体正确率 99.3% 对去 re-ID 89.7%，而 OPT+ViT 96.9%；表 4 移动视角 CATER Top-1 75.1% 对去 tracking 49.3%。 | 移除的是辅助监督，不能由高分证明生成解释是模型决策的因果描述；合成场景和任务标签都须保留。 |
| #232 [Act3D v1](https://arxiv.org/html/2306.17817v1)；01:10:44 | §3 用 RGB-D 提升特征、在相对 3D 位置迭代评分；只在当前获选区域继续细采样。§4 区分 74 个单任务与 18 个多任务模拟协议，不能合池；表 2 五任务 98.1 对两级并回归 offset 的 93.6、推理只采 1,000 点的 93.2。 | 预算控制、粗阶段漏选和标定误差都影响物理提案；“Infinite”不授无限精度。实机八小任务独列，不把 keypose 预测当控制器完成。后续[官方程序集](https://proceedings.mlr.press/v229/gervet23a.html)不替换 v1。 |
| #233 [Meta-Reasoning v1](https://arxiv.org/html/2306.17820v1)；01:10:49 | §3 把实体／运算的字符串表述规约到结构化示例，§4 表 3 的 text-davinci-003 平均 96.7 对 few-shot CoT 85.8；但 AddSub 为 88.3 对 91.6。 | 更换的是按任务构造的演示而非固定求解器；保持相同模型仍不等 prompt token、人工成本或任意任务的效果。 |
| #238 [Optimizer Reset in Deep RL v1](https://arxiv.org/html/2306.17833v1)；01:11:08 | §2–4 在 DQN/Rainbow 硬目标网络刷新时重置优化器内部状态、保留模型权重。图 1/3 的 12 游戏比较在 K=8000 改善有限，K=1000 更明显，K=1 不是同方向；§4.4 SAC 软目标下定期 reset 的效果较弱。 | 只支持目标变化后旧 moment 可能不再有用；不把目标网络、模型、replay buffer 重启混成一步，也不外推 RLHF、预训练或任意阶段切换。后续[NeurIPS 正式版](https://proceedings.neurips.cc/paper_files/paper/2023/hash/e4bf5c3245fd92a4554a16af9803b757-Abstract-Conference.html)不用作 7 月的附录替代。 |
| #242 [Magic123 v1](https://arxiv.org/html/2306.17843v1)；01:11:23 | §2 用视角条件的先验约束未知面，再用 2D 先验补外观细节；§3 表 2 的 2D-only 权重 1→2，CLIP .60→.72，PSNR 24.11→22.42、LPIPS .04→.07。 | 单参考图不能恢复唯一真值；渲染指标不等真实未知面几何，按作者原表不采异常行作结论。[作者时间线](https://github.com/guochengqian/Magic123)分列 07-03 论文与 07-25 代码公开，06-25 写的是内部改善，不是公开。 |
| #243 [Clock and Pizza v1](https://arxiv.org/html/2306.17844v1)；01:11:24 | §2–4 在同一个合成加法任务及高准确率下，用干预与 logit 比较区分不同学习到的计算机制；表 2 Model A 分离后一个分量的两种解释 FVE 为 75.41%／99.18%。图 6 只纳入圆形 embedding 且验证准确率已达 100% 的运行。 | 共享输出不等共享内部机制；筛后小模型、受控任务既不刻画所有训练运行，也不证明大型 LM 的解释能照搬。 |

## 排除及证据

- #13 [graphical languages v1](https://arxiv.org/html/2306.17184v1)：§4.1–4.2 是给定路径规则和按类型编码后构造零误差的两层前馈存在性；§4.4 将从样本用 SGD 恢复这些规则列为后续问题。不能回答自然语言 next-word 如何学到结构；不以标题或零误差作为准入。
- #147 [Counting Guidance v1](https://arxiv.org/html/2306.17567v1)：方法分为可微计数引导与多类注意力掩码，实验固定 Stable Diffusion v1.4／50 步 DDIM，图 4–5 供定性比较。未给独立的大规模计数、一致性/质量分布与额外反传成本对照，不能为数量控制在工程上优于既有控制建立证据；不宣称没有方法。仅在精确原版可定位的独立定量/预算对照出现时重开。
- #190 [MPR v1](https://arxiv.org/html/2306.17675v1)：§3 的图文联合检索—拼接—生成机制可识别；§4–5 的比较都在特定领域 VQA 适配，变更领域检索集或可访问标签也会改变输入资格。无独立通用 VQA 对照，不取领域结论为本项目 RAG 机制新增。
- Cross 范围复核：发现范围外关联，排除，不保留题名、链接、机制、操作路径或制品。

作者侧具名 19 项：15 项入表（14 新稿、1 家族扩展）；4 项关闭（3 具名普通排除、1 范围外）。与[确版 Replace](REVISIONS.md#arxiv-replace)单独计数。
