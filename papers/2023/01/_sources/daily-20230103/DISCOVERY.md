# 2023-01-03 发现与筛选

北京时间 2023-01-02。[当期官方列表存档](https://web.archive.org/web/20230103010329id_/https://arxiv.org/list/cs/new)三栏页头均为 Mon, 2 Jan 23；序号 New 1–290、Cross 291–352、Replace 353–516，页脚 1–516/516。序号沿用该页，下述编号可直接回查题名与 ID。快照时间、v1 提交日都不代替公告日。

按 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 任一主交叉类取 381 条，标题、可见摘要和 comments 按 language model/GPT/prompt/pre-train、transformer/attention/gradient descent、parallel/GPU/accelerator/pruning/quantization、vision-language/diffusion/embodied/world model、retrieval-augmented 等及撤回、更正语义命中 82 条，按 ID 合并；同类标题补漏包括 #43、131、403、456。仅相关或含糊项展开题摘，未把全表当候选。修订栏没有完整摘要，沿 /abs/ID 查相关版本说明；入选项核当前页和 v1 页戳。机构切片见报告 §2；核查时间同报告。

- 当窗 #5、71、114、188、197、232、242、252、266、280 的增量与判断在正文。#5 只核较[早稿](https://openreview.net/references/pdf?id=dwq94EHFo)新增的大参数验证，不能把早稿的 FFT/移位状态记作新机制。#197 第 6 页列明两个早期短篇及本稿新估计器，不把 MAUVE 名称算首发。
- [ICLR 2023 公开讨论规则](https://iclr.cc/Conferences/2023/AuthorGuide)说明：2022 年 11 月已公开讨论匿名投稿。[#131 DLH](https://openreview.net/pdf?id=TZG_XsO4x6y) 的多时标潜状态、[#160 LeMDA](https://openreview.net/forum?id=6SRDbbvU8s) 的联合特征增强、[#320 ResGrad](https://openreview.net/pdf?id=4daKS8wEze5) 的残差去噪均有此前 ICLR 同题投稿，未发现本次另有实质变更。#142 GPT Bar Exam [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4314839) 标 Posted 31 Dec 2022，非本日首稿。#274 另见 §5。
- #1 GPT-3 散点图图注只是提示试例；#16 遥感火灾和 #67 蛋白文献检索属暂缓科学应用；#27 对话模拟按预设交互奖励打分，未给跨场景信用分配新证；#43 离散鞍点阶段结论依赖矩阵重建与秩，不支持一般训练阶段划分；#47 二值视觉 MLP 的空间下采样分支、#51 GAN 判别器辅助压缩、#62 点云到轮廓的预任务未给基础模型量化或跨模态对齐边界。
- #50 TRL 归类未给纠正证据；#107 利用生成模型造四类分割标签；#161 实体重放只针对跨图谱实体匹配；#174 感知损失与增强打包只报告单模态迁移；#182 任务相似度下的 meta-RL 时域界与 #184 观测历史双 Transformer 不涉及基础模型规划；#189 立场分类没有检验生成解释；#248 残差图像分类加噪未建立预训练扩深的尺度条件；#262 联邦客户端抽样与模型量化混合，不改同步训练通信选择；#294 连续图像插值并未改变基础生成模型的采样路径。
- [#386 v3](https://arxiv.org/abs/2107.05341v3) 与 [#490 v3](https://arxiv.org/abs/2212.03423v3) 正式撤回，不评分，后者 v4 另计。[#413](https://arxiv.org/abs/2201.05729) v2 撤回，逐页抽取 v3 对 v1 仅版本戳有差异，改稿链接指向另一个早期 ID 2204.10496。核 [#477 v1](https://arxiv.org/pdf/2210.05958v1#page=8) 与 [v2](https://arxiv.org/pdf/2210.05958v2#page=8) CIFAR-100 表，WRN28-10 的 GFLOPs 从 0.3 改为 5.2，准确率 80.75 未动；是小图像分类算量纠正，不能再引旧成本，未检得相应书稿依赖。
- #360 有偏压缩、#403 CGX、#409 CLIP 分割、#419 EdgeFormer 定稿、#464 置换合并、#493 语义引导，摘要与修订说明未指明当窗增加的主线变化。#447 v1 已有提示标历史答案及鲁棒性对照，v2 引入名称不能直接判为新机制；#456 v1/v2 都是模型编译一致性检查，更新报告数量未揭示新的主线执行约束。以上不为所有版本作等价保证。
