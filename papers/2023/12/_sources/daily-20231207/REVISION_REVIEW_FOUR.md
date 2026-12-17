# 2023-12-07 Daily：四组 Replace 独立确版复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`，非本日报作者。只处理 [FOLLOWUP](FOLLOWUP.md#replace-首组确版) 的 #497/#526/#538/#607；不重复 [#441/#475/#528](REVISION_REVIEW_THREE.md)，不签全日。

[15:17:16Z 实榜](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new) 重放 SHA-256 `4cc448b49b7ea6797147198a8912ce1810ec2fe2d8e82e83fc64e11fbf1bcef1`，627 个 ID；四项均在 Wed, 6 Dec 的 Replace，来源窗 2023-12-06 BJT。实取八份精确 HTML（HTTP 200），核页头、原榜 ID 和 arXiv 版本历史；版本历史的提交时刻只负责匹配父子，不作公告日期。不重算旧家族分数。

## #497 Statler：重要修订，仅报告

[v2 §4.2/App. C](https://arxiv.org/html/2306.17840v2#S4.SS2) 已有状态读写器、模拟桌面任务和 UR5 桌面定性轨迹；新版不是首次上真机。[v3 §§IV-B/C、TIII](https://arxiv.org/html/2306.17840v3#S4.SS3) 新发布的是具分母的真机对照与分工/提示消融：文中 10 个 UR5 episode 的整轮/逐步为 Statler 40%/70%、CaP 20%/46%，旧定性样例不增加分母；失败还来自感知与操作。TIII 是另一组模拟测试，每领域 20 个 episode。独立读写比 Unified 的整轮结果 0.50/0.40/0.55 对 0.40/0.35/0.50；无写入示例的 Auto 在前两域反超到 0.75/0.45，但重量域退到 0.40。分离读写同时改了提示组织，不能当纯模块因果。[附录 D](https://arxiv.org/html/2306.17840v3#A4) 的例子分别有“写入正确但读出错”和“先写错、下一步继承错误”；v2 T2 的逐模型遇错截断读数不是新实验，且 v2 App. C 原另有两模型共同截断比较，不能以 TII 的相同读数推出两个表口径一样。只采小样本与职责边界，Ch25/79 已分估计状态、真实观察和任务验收；不改 Books，不推物理安全或泛化。

## #526 Multimodal Forgetting：重要修订，仅报告

[v3 §§3–5](https://arxiv.org/html/2309.10313v3#S4) 已有 ResNet/CLIP 遗忘、EMT 和 LLaVA 线性/LoRA 对照；不重算这些。v4 [附录 B.2/Figs. 8–9](https://arxiv.org/html/2309.10313v4#A2.SS2) 新做 ResNet18 训练切换实验：重置分类头未消除遗忘，实看 MNIST 与 CIFAR100 曲线，后者仍大幅退；重启 optimizer 和 LR scheduler 也未消除所测旧类别退化，实看 miniImageNet。这里纵轴是旧类别训练准确率，不是 held-out 迁移。v4 [附录 D.4/T4–8](https://arxiv.org/html/2309.10313v4#A4.SS4) 新增独立读出：将生成句和固定类名分别经 CLIP 文本嵌入，以最小平方距离匹配；和原 EMT 的语义裁决不是同一标签合同。T7 中 LLaVA-7B-v0 用 CIFAR-10 三轮时，linear→LoRA 的本域 92.25→94.59，而 CIFAR-100 34.77→6.06；这是同一替代读出内的数字，不跨两 scorer 凑收益。作者也给出语义不成立的输出仍被特征匹配判成正确标签的反例；附录 D.1 说 EMT 对训练划分随机抽 20%，不说成独立 held-out。仅报告评估边界和两个有限反侧，Ch23/66 不因这些局部数据改通用结论。

## #538 LATS：重要纠错及补充对照，仅报告

[v1 T3/5](https://arxiv.org/html/2310.04406v1#S5.T3) 已有树搜索、反思和四行 HotPotQA 消融；v2 [T3](https://arxiv.org/html/2310.04406v2#S5.T3) 将 GPT-3.5／HumanEval Pass@1 从 `86.9` 改为 `83.8`；两版摘要提的是 GPT-4 94.4%，不是这次改动的读数。不沿用旧值，不假定论文说明了变化原因或重跑方式，也不把 GPT-4 94.4 或 MBPP 81.1 搬进此行。v2 [§3.2/Eq. 1、§4.2](https://arxiv.org/html/2310.04406v2#S3.SS2) 将 UCT 的 exploitation 项明确为平均值 `V(s)`，回传给出递推平均；v1 §4.2 的式子用 `V(s)/M(s)` 且同段没有定义 `M`，所以只采新版书面公式、不断言实际实现此前多除了一次。v2 [附录 C T6–7](https://arxiv.org/html/2310.04406v2#A3) 新给宽度/深度及预算：T6 同 `n=5,k=50` 的 EM 0.61，`w=0.5` 0.55、`d=4` 0.58；不重计原来的去启发式 0.37。T7 的 66.65/70.60/84.05 为成功轨迹条件下 LATS/RAP/ToT 展开节点，不是总体 token、延时或公平硬预算；ToT (ReAct) 在正文 T5 是 0.39、T7 是 0.49，不能把它们当同一点，无同配置记录不推原因。Ch79 已区分搜索预算、可恢复状态与真实验收；保勘误和受限预算代价，不称新算法或开放环境自动行动资格。

## #607 Nash Learning from Human Feedback：重复，不重计

[v1](https://arxiv.org/html/2312.00886v1) / [v2 §2](https://arxiv.org/html/2312.00886v2#S2)：结构化提取的 332 个正文、表格及图注块，只有 “Optimization without reward function” 下对 Wang、Liu、Jin 同一引文的描述改为先说人类偏好 Nash，再说明约化为受限分解 Markov 博弈。§§3–8 的 NLHF 目标、Nash-MD 递推、正则策略梯度和实验没有据此新增；不把补充归属当算法/定理纠错，不主张两 PDF 逐像素相同。仅在发现本版实际改变证明、配置或中心实证时定点复开。不进候选、不改 Books。
