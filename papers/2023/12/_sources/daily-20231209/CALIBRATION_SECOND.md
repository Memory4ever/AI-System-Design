# 2023-12-09 Daily：第二轮独立准入

复核者：主对话，非该日报作者。重放 [2023-12-08 04:48:49Z CS 原榜](https://web.archive.org/web/20231208044849id_/https://arxiv.org/list/cs/new)，正文 1,290,824 bytes，按 `item1` 到 `item636` 实解析 636 个条目。只读下列具名题摘及代表性排除、定点早稿；不重复[首批](CALIBRATION.md)，不签原文证据、Books 或日级结论。北京时间来源窗 12-08，arXiv New/Cross 是公告事件而非必然全球首发。

| 当榜位置 | 校准后的准入边界 |
| --- | --- |
| N25 MoPE，N54 DreamInpainter，N55 DiffusionAtlas | 继续。N25 是跨模态表征供另一编码器的动态 prompt router，不能把参数数目当吞吐；N54 是参考身份与文本编辑的冲突，用 token selection 和解耦对照核各自作用；N55 是固定 UV atlas 契约与扩散精炼，须查跨帧一致和可编辑性的确版对照。三项分别审，不能拼为统一影像效果。 |
| N71 AnimateZero，N85 AVID | 继续。N71 固定首帧的 appearance producer 与位置修正时间窗分开，训练不变不免执行成本；N85 构造块间融合及中帧 guidance，长序列可执行不等无限时域保真。各核模型、输入窗、评估和反侧。 |
| N188 VRPTEST，N260 Proxima | 继续。N188 用指代形式的等价变换作定点鲁棒测试，需分 2,275 图、prompt 组合、拒答与标注代理；N260 是近存图检索的距离近似、停止和数据映射联合设计，作者倍率摘要不是相同 recall、实芯硬件或端到端 RAG 收益。 |
| N273 Prompt Highlighter，N312 Smooth Diffusion，N353 RAVE | 继续。N273 从用户选 span 形成两条条件预测，只证控制方向，不认可靠输出；N312 是逐噪声步的局部输入输出变化正则与插值测量，须分别核 FID/平滑，不把 proxy 当全域连续；N353 是跨帧噪声分组交互与复用，证据要分运行、语义保持及原项目首发。 |
| N375 GenTron | 继续。类条件到文条件的接口改动有研究价值；只采能隔离的设计对照。原摘要视觉和文本对比方向不同，扩宽/扩规模和基础模型的异族比较不能直接归因。 |
| C387 FdeHBO，C416 DiaPer，C419 Diffusion Speech Enhancement | 继续。C387 的样本界只在非凸－下层强凸等数学条件下，报告应核 oracle/迭代和“单步常数样本”；C416 是可独立验时延、重叠说话人与轻模型的 consumer 替换，不把通用 ASR 或语音 LLM 当同一任务；C419 把入模条件、SDE、loss 与 sampler 拆开，端到端加速须划出 NFE 和实际执行。 |
| N83 Pearl，N349 EMMA | Pearl 可推进但须限定明确的可替换角色和实验，不接受 `Production-ready` 自证生产或以论文覆盖名称自动准入；若原件只是组件罗列则按实际证据收窄。EMMA 不重计：原榜证明本窗公告，作者所载 PDF 的同文对照与已知早期机制支持无新的已证差额，不推旧作者附件具体时钟。恢复条件见 [作者回执](FOLLOWUP.md#早稿与异源时钟)。 |
| N101 FoMo Rewards，N356 LLM HPO | 两项机制可审，但 [NeurIPS FMDM 原目录](https://sites.google.com/view/fmdm-neurips23/papers) 指向 [FoMo forum](https://openreview.net/forum?id=nQp1FURyua) 与 [HPO forum](https://openreview.net/forum?id=FUdZ6HEOre)。Shell 的 FoMo PDF/API 及 HPO PDF 均 403；可访问搜索索引上的出版描述不证最早正文日。FoMo 的正负轨迹排序不是策略收敛；HPO 的提议候选、执行目标和有限试验预算需分开。仅在核到同期同正文公开钟、或能够确认本日 arXiv 具有可独立归属的新增证据时重开入表；不由会议日或存档的新日期替旧首发。 |
| N127 PECANN | 题摘存在 predicate NN 与批量倍增查询的结构贡献，但主要目标是密度峰值聚类，并未为知识库线上查询证明召回/分区/延迟合同。若确版给出对独立通用 predicate 查询机制的直接对照，可限定到索引；当前不把聚类时间或 ARI 当检索证据、不自动入池。 |
| N369 PlayFusion | 不重计同核心：[PMLR v229 正文集](https://proceedings.mlr.press/v229/)明确 2023-12-02 发布，[单篇原 PDF](https://proceedings.mlr.press/v229/chen23c/chen23c.pdf)与 [arXiv v1](https://arxiv.org/pdf/2312.04549v1)已实际取回：均 18 页，p14–17 归一文字全同，核心动作/离散技能与主实机/仿真表早稿已有。页漂移和新增引用/鸣谢不计增量；如能定位本版新增的独立方法/消融再定点校准，不改另一日。 |

代表排除抽检：N24 临床任务上的置信量尺未证通用校准，N31 综述，N88 单窄域帧生成需与动作策略区分，N340 为针对性可视化 PoC；N381 正文方向有有用压缩，但候选题摘聚焦单场景资产优化，未证模型系统接口或长期可迁增量。C394、C400、C421 仍是当前暂缓领域，C401 是传统编解码，C405 专项感知模型组合，C412/C414 不以更快拟合或仿真自动代表本路线通信和优化。其余重要替换、纠错/风险线索仍需独立核对；未重审全榜或全文，不宣布来源闭合。
