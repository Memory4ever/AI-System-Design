# 2023-07-11 Daily：修订、排除、来源终态独立复核

主协调，非本日作者。只验北京 07-10。复用[第一批及日期](INDEPENDENT_FIRST_BATCH.md)、[八项增量](INDEPENDENT_EVIDENCE_BATCH.md)、[十五项增量](INDEPENDENT_EVIDENCE_SECOND.md)；#203 4-bit 读回完成。#117 实际主稿已将等价的换底和量化、定标、截断、移位的近似区分，其余实验边界未变；无需重读第一批。

## 五组修订

- #253 [v2](https://arxiv.org/pdf/2202.03466v2)→[v3](https://arxiv.org/html/2202.03466v3#S6)：父版已有选项对照，v3 新增停止奖励强度扫参以及用诱导策略在实际模拟动力学里计算的独立回报。App. B 1,000 步未结束用部分回报，按 30 runs 与裁零/聚合解释，不等真机、等预算或最优停止函数。
- #291 [v1](https://arxiv.org/pdf/2212.08286v1)→[v2](https://arxiv.org/html/2212.08286v2#A3)：父版无 ROSCOE。Table 3 的 OPT-13B 基座与 FT，LI .863/.944、SS .926/.916，方向不同；App. C 的长度、重复、困惑度和模板测量不认证推理真实正确。
- #309 [v2](https://arxiv.org/pdf/2302.11520v2)→[v3](https://arxiv.org/html/2302.11520v3#S3.SS2)：已有 Codex MultiWOZ；新增 ChatGPT 同模型切片，80 条训练数据、Combined 68.4→96.7、BLEU 10.5→10.2，两指标不互代。小刺激模型训练、目标调用和语料依赖仍在，不重复采用既有方法。
- #312 [v1](https://arxiv.org/html/2303.00800v1)→[v2](https://arxiv.org/html/2303.00800v2#S6)：实取双方确版，§6/Table 1 新 CelebA-64。FDP、fd2f、普通 score diffusion 的 FID 34/40.4/3.3 对应不同网络规模；4.57 带 * 是 FID-CLIP，非同表指标，比较不代质量/硬件/推理资源对齐。
- #352 [v1](https://arxiv.org/html/2305.19066v1)→[v2](https://arxiv.org/html/2305.19066v2#S4.SS3)：两个确版成功取回，只有 v2 增加 DDRM 作为整个内采样器；Table 2 保障 30 NFE 的 CelebA-HQ256 上色 PSNR/FID 21.55/6.95 与 DDRM 23.92/4.28，不能当任意逆问题等质。Table 3 的 250 NFE FID 2.16/2.28 不证明等时。旧日的早停机制不重收；保留新观测条件局部权衡。

## 排除与覆盖

- 定点读当窗末榜实际题摘，重新绑定 New #21/#57/#64/#89/#156/#178 与 Cross #210/#221/#237。分别限于综述、15 人领域组合、已先发会议文章、已公开 CVPR 实证、固定知识图一项任务、给定 WKT 的属性回归，以及无现有机制改变的网络分析/回归/因果判据。#64 [登记](https://api.crossref.org/works/10.1609/icaps.v33i1.27226)是 07-01 published-online、07-02 登记，不作 07-10 新论文；#89 同一 [官方 CVPR 制品](https://openaccess.thecvf.com/content/CVPR2023/papers/Kang_Distilling_Self-Supervised_Vision_Transformers_for_Weakly-Supervised_Few-Shot_Classification__Segmentation_CVPR_2023_paper.pdf)在先。没有将已知范围外主题重读成全文队列。
- 对 [具名 Replace 排除](REVISIONS.md)的重点纠错实取确版重比：#341 只补 18.3 的正号，与 64.8−46.5 同口径；#367 对应表标签从 2-1/2-2 到 2-4/2-5，模型行值不变；#397 删除 Locomotion 从零训练字样并将 Atari 的 GPT-v2 写明 GPT-2 子集，不用作新训练或将 Atari 倒填 Locomotion。普通对照复算包括 #267 两版相关表相同；#268 的 v4 ProDA 81.40 是补参照、DPT 83.18 保持；#340 拼写改而表数值不变；#350、#380、#384、#394、#404、#405 的对应主要表格未编号外添新实验（其中 #404 代码指针，#394 资助声明）。均不复制旧候选或汇报窗外新版本。
- 独立复析保存的 OpenAI 07-06/14 两份确版 Research 原页，两者各 21 路径含 overview、主要增项为更早的官方内容；RSS 原 1,481 条不延伸范围。Anthropic 当窗首页的三条和后继 Research 的 20 条是实际不同集合；[Claude 2](https://www.anthropic.com/news/claude-2)确为 07-11，不移动。复用已独核 [Google ACL 和 DeepMind](DISCOVERY.md#机构切片)，出版社日级缺口保持。Meta 保存两原页分别为窗前旧 Blog 切片与窗后六条 Research 精选，CM3leon [07-14](https://ai.meta.com/blog/generative-ai-text-images-cm3leon/) 非本窗、不等完整目录。
- [Qwen 作者矩阵](https://qwenlm.github.io/zh/blog/qwen/)的 7B 日期 08-03 仅限具名发布；DeepSeek 作者可见仓和 Kimi 后期可见索引不证早期零。独立用精确 UTC 窗复取两个智谱 main 和 ERNIE develop，皆是 commitGroups 空而不是机构首发列表。Seed 的官方英文年筛只按现可枚举 10+1 到末页，两种语言的早期覆盖不以此补满；MiMo 限发行人具名线。ERNIE 3.5 公司回顾和 MiniMax 的带月表不作日证。腾讯暂停不查。

所有 31 项证据与 Books 处置、具名强信号排除、代表性其他排除和 14 个来源停止点已独立覆盖。没有 Books 写入，不签同期机构全网无遗漏或跨窗口的新模型结论。通过。
