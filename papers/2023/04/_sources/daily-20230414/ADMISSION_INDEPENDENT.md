# 2023-04-14 非作者准入校准与定点证据复核

复核者：04-01～04-10 分片作者（非 04-14 作者）  
结论：下列窄口径准入通过；已有证据勘误和可执行来源待办，**不是整日 FINAL**。交给 04-14 作者 Russell 修订，不代改正文或 Books。

## 直接核对的范围

- 从[同期官方原件](20230413.arxiv.20230413010940.html.gz)重算 `Thu, 13 Apr 23` 三段 252 / 31 / 197，单页共 480 条。12 篇拟入选 arXiv 材料及 4 个代表性不入选/待核均直接读同页完整题摘。只在已列主题中校准，不把全页或 197 个更版视为已逐项核验。
- [定窗 Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-12T16:00:00Z&published-max=2023-04-13T16:00:00Z&max-results=50)实际只有 [UniPi](https://research.google/blog/unipi-learning-universal-policies-via-text-guided-video-generation/)，`2023-04-12T13:04:00.000-07:00` 为北京 04-13 04:04；博文使用视频预报加 inverse dynamics 的组合。[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.00111)回读 `arxiv.content/findable/2023-02-02T01:49:25.000Z`，支持同族早稿的窗外上界，不用 Atom 证明 Google Publications 或 DeepMind 覆盖。
- [v0.9.0 Release](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.9.0)原 HTML 的 release 时间 `2023-04-13T15:33:42Z`（北京时间 23:33:42），[PR #3185](https://github.com/deepspeedai/DeepSpeed/pull/3185)原 HTML `17:19:41Z` 创建、`17:22:43Z` 合并，都在 04-11 UTC（北京 04-12）。准入的是当窗 tag 交付，不是技术首次见报。原 [tag 代码](https://raw.githubusercontent.com/deepspeedai/DeepSpeed/v0.9.0/deepspeed/runtime/hybrid_engine.py) `eval()` 只替换适配的 forward，`train(mode=True)` 恢复；`generate()` 的分组参数物化需 ZeRO-3、pin 路径及推理 TP > 1，释放 workspace 又是独立选项。应把这些开关写明；不要求所有层都替换，也不推零复制或运行中无故障。Ch36 1851 邻近正文已明确阶段独立 TP、布局兼容才可共享、剩余重分片计费；建议 §3 链具体小节，不以 Ch36 文件名代替覆盖证据。

## 通过的准入边界与正文订正

| 原件 | 独立准入边界 / 待修 |
| --- | --- |
| `2304.05430` | 通过。目标硬件与子图联合给 cost model、区分训练/测试切分；代价模型训练与目标设备 autotuning 是不同时间，不能用摘要倍率证明新架构。 |
| [`2304.05511v1`](https://arxiv.org/html/2304.05511v1#S3) | 通过。不同数据流能减少融合链中间外存压力，训练质量和硬件对照须分开。**改 §4 Table 1**：87.5% 稀疏、各自对该表 dense 基准，KBK **6.65×**、DF **7.9×**、理想 **8×**；同表估算外存带宽 KBK 1057、DF 119 GB/s，模型条件不是 A100 实测。4.5× 混合 RDU/A100 和稀疏日程；Ch49 3175 小节实际覆盖逻辑稀疏与物化/生命周期分责，不覆盖同模型训练收敛。 |
| [`2304.05501v1`](https://arxiv.org/html/2304.05501v1#S4.SS1.SSS6) | 通过。语言只选长期 frontier，另有地图/感知和本地路径。**改 §4 Table II**：固定 Exp，去/有 LLM 是 **0.518→0.542**；0.490 行保留 LLM、把 Exp 换成 Near；GT Seg 0.664 是附加理想分割。§IV-B 另有匹配传感空间的 Jackal 单设置实机演示，但不是模拟对照的泛化、统计或安全验证，不应暗示完全没有实机。 |
| `2304.05845` / `2304.05907` | 通过。前者按 novel/base intent 分割改变 few-shot 所测对象，不能承诺底模未见；后者是同框架给非高斯噪声可比较的反例，不能将有限 solver/schedule 结果写成噪声全局最优。 |
| `2304.05970` / `2304.05977` | 通过。前者新机制是用旧 ensemble 的不确定性选下一组示例，不是只增加解码；后者是面向同一文本的人工偏好对与代理校准，不能确保跨人群和跨模型。ImageReward 作者题摘要附已有包地址，核 v1 实验与制品两个事件；本次未证明先行制品的同内容公开日期。 |
| [`2304.06027v1`](https://arxiv.org/html/2304.06027v1#S3) | 通过。逐元素的历史累计 delta 惩罚不是子空间严格正交；Table 1 的 1.65/0.58 与 2.60/0.29 方向不同，不能用一项覆盖另一项。Ch30 现有独立 adapter/知识路由与坐标保护不自动等于相同算子：若保仅报告，写明有限顺序个性化尚不改变所选训练或参数职责，不以存在 LoRA 章节作为理由。 |
| `2304.06028` / `2304.05884` | 通过。RECLIP 的两段分辨率是训练预算分配，纳入高分辨率段和质量反例；Unicom 区分类原型抽样和相似度特征维抽样，第二个不是只在推理拿短向量，不由同数据推出同算力。 |
| `2304.05568` / [`2304.05613v1`](https://arxiv.org/html/2304.05613v1#S4) | 通过。分别是把拼写和样式放进不同条件路径的限定编辑机制，以及同模型换模板语种的非一致效应；后者 Table 2 的 84.5/79.8 是对应 POS 平均，79.3 是不同的 XLM-R 有监督对照，不能当翻译或资源量的因果测量。 |

## 代表性排除及待办交接

- `2304.05406` 完整题摘支持天文问答中的定域压缩演示，不支持新的检索/证据归因；`2304.05774` 做生成后实体链接，原摘要的「fact checking」措辞没有与逐断言验证等价的设计，排除通过。
- `2304.05544` MEMA [v1 §§3–4](https://arxiv.org/html/2304.05544v1#S4)实际有 tile 与 loop order 双层选择，并在 Cortex-M4/M7/A72 测过，不是只套应用；支持排除的理由应是**受测静态矩阵外层积、有限寄存器/本地存储及 roofline 不增加已验模型级工作集/调度选择**，而不是「没有模型 token」或「没有任何机制」。
- `2304.05985` Sedna 的[同名精确发布原件](https://github.com/kubeedge/sedna/releases/tag/v0.3.0)已恢复：`2021-06-08T10:48:35Z`，tag `1e3a9b1`，当时已公布 edge-cloud continual learning、云知识库、合用多任务与增量学习及镜像。**不要再把 v0.3.0 发版视为 2023 当窗未定日期**；应比较 2023 精确论文是否有独立方法/新通用证据。论文精确 HTML 实际未恢复，不按题摘推定全文或支撑 Books。
- 智谱可做的窄恢复：已复算官方历史捕获分支北京时间 04-13 `[1681315200,1681401600)` 17 条 ancestry（百度同口径 0）。至少 `9ac7187` “Add finetune evaluation script” 与 `5fb705c` “Add option for saving checkpoint” 有具体行为线索，`5ade1e4` 加载文档也可定点比；原克隆缺相关 tree 不能作 diff，改用 GitHub 精确 commit/patch 和 GHArchive 公共主支事件。Git 时间不是公开日，公共推送前不判当窗候选。
- 当前稿 §2 Seed、智谱、剩余可达机构/重点更版仍显示有可执行事项。尚未复核这些入口是否穷尽，也未逐篇复核其他 5–6 分的确版方法与结果。作者修订上述正文事实、补 §5 有界终态与候选/Books 判定后可交 FINAL。
