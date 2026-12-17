# 2023-11-28 版本定点复核交接

入口是[同期 CS Replacement](DISCOVERY.md#原榜和实际主题入口)。只取影响正确性、对照采用或实现约束的版本，不把 284 项当逐项精读队列。确版标记与官方履历约束父子，来稿时间不等于公告。已按[独立全表回执](CALIBRATION.md#交接状态)更新，实际变更待非作者重核。

## 拟采用的增量

前四项（CrossGET、污染测量、Think-on-Graph、MovieChat）与第一轮代表排除在 [DISCOVERY](DISCOVERY.md#定点版本比较与机构续查)；这些家族不重复评分。下表其余增量全部有 [正文 §4](../../28/README.md#4-证据与知识整合) 的关键证据和反侧。仅采用安全范围内的具体增量。

| 榜位和父子 | 变化边界 |
| --- | --- |
| #539 [v3](https://arxiv.org/html/2205.14415v3) → [v4](https://arxiv.org/html/2205.14415v4) | 反归一化公式括号改位，直接影响实现正确性；Non-stationary Transformers v4，采用见 §4。 |
| #546 [v1](https://arxiv.org/html/2209.03048v1) → [v2](https://arxiv.org/html/2209.03048v2) | v1 已含五级及 Strict/Feats/Letters；v2 表 4 扩至四个模型、附录 12–15 增模型对照，表 6 分列 150/250 epochs；不称度量新出。 |
| #575 [v1](https://arxiv.org/html/2302.07400v1) → [v2](https://arxiv.org/html/2302.07400v2) | 函数值扩散新增多分辨率实测及对照；DDO v2，采用见 §4。 |
| #584 [v2](https://arxiv.org/html/2303.03982v2) → [v3](https://arxiv.org/html/2303.03982v3) | 新增 POPGym 与随机投影 CartPole，把单任务记忆结论扩到多种部分可观测任务；S5 Reinforcement Learning v3，采用见 §4。 |
| #603 [v2](https://arxiv.org/html/2305.12476v2) → [v3](https://arxiv.org/html/2305.12476v3) | 新增显式区分有训练和无训练的关系检测对照；RECODE Visual Relation v3，采用见 §4。 |
| #633 [v1](https://arxiv.org/html/2307.08187v1) → [v2](https://arxiv.org/html/2307.08187v2) | v2 §1／§4 覆盖 97 个预训练模型，包含 ImageNet 家族和 JFT-300M；比较 DomainBed 的 ID/OOD 排序及 ECE，不外推阈值。 |
| #672 [v1](https://arxiv.org/html/2309.12862v1) → [v2](https://arxiv.org/html/2309.12862v2) | 新增冻结存储与完全跳过 memory-forward 的消融，更新平滑公式的权重位置；Associative Transformer v2，采用见 §4。 |
| #706 [v1](https://arxiv.org/html/2310.13102v1#S3) → [v2](https://arxiv.org/html/2310.13102v2#A1.SS1) | 新增固定势形式与合成分布评估，区分组内差异与单样本边缘忠实度；Particle Guidance v2（非生物实验），采用见 §4。 |
| #722 [v1](https://arxiv.org/html/2310.19653v1) → [v2](https://arxiv.org/html/2310.19653v2) | v1 §5.4 已有鲁棒性差距；v2 的增量是附录 F 表 8 的下游评估与附录 G 的逐图 ELBO，33 种子下多项差小于标准差。只收非操作性的评价边界。 |
| #727 [v1](https://arxiv.org/html/2311.01017v1) → [v2](https://arxiv.org/html/2311.01017v2) | 新增点云 tokenizer 消融，补报另一误差指标对引导强度的反侧；Discrete Diffusion World Model v2，采用见 §4。 |
| #737 [v1](https://arxiv.org/html/2311.03739v1) → [v2](https://arxiv.org/html/2311.03739v2) | 补形式证明自动完成重测，但模型与重试预算共同变化；GPT-4 Rust Proof Synthesis v2，采用见 §4。 |
| #752 [v1](https://arxiv.org/html/2311.06607v1) → [v2](https://arxiv.org/html/2311.06607v2) | 新增分辨率、插值与适配器数量的分列消融；Monkey v2，采用见 §4。 |
| #774 [v2](https://arxiv.org/html/2311.10986v2) → [v3](https://arxiv.org/html/2311.10986v3) | 新增全云开集识别基线的网络延时范围；EdgeFM v3，采用见 §4。 |
| #797 [v1](https://arxiv.org/html/2311.13120v1) → [v2](https://arxiv.org/html/2311.13120v2) | 新增上下文长度、检索池规模与域偏移三种测量；E2STR v2，采用见 §4。 |

## 附加高信号排除

| 榜位和父子 | 定点排除依据 |
| --- | --- |
| #533 [v4](https://arxiv.org/html/2203.04838v4) → [v5](https://arxiv.org/html/2203.04838v5) | CMX：移除引用编号和版式差后，168 个数据表格行逐行相同；前后文修改和表源/编号变化不足以新增融合机制或改变效果，不纳入。 |
| #565 [v1](https://arxiv.org/abs/2212.13766v1) → [v2](https://arxiv.org/abs/2212.13766v2) | OVO：v2 的官方履历明确已撤回，理由是工作未实施；这结束该版本的证据资格，不据 v1 作为训练实现或实验。无旧项目结论要改，留排除、不重复家族。 |
| #573 [v1](https://arxiv.org/html/2301.13636v1) → [v2](https://arxiv.org/html/2301.13636v2) | 约束 transport：仅核通用 toy 与 B.5 MNIST；观察条件下的第二种数字混合主要补定性例图，未改变识别的约束关系或给可将变更归因给单项的新对照，不采用。其他应用不进入筛选。 |
| #621 [v2](https://arxiv.org/html/2306.12070v2) → [v3](https://arxiv.org/html/2306.12070v3) | Minimax PoS-BERT：GLUE 表 1 BERT 79.6、PoS-BERT 无平衡 79.3、Minimax 81.4 的主结论不变，v3 明确模型标签并加 Remark 5.2 的附录构造说明，不立新方法或关键纠错候选。 |
| #659 [v1](https://arxiv.org/html/2309.02301v1) → [v2](https://arxiv.org/html/2309.02301v2) | CIEM/CIT：v1 的表 3 两组指标拆成 v2 表 3/4，Vicuna-7B 未调／无 CoT／有 CoT 的 F1 为 82.5、60.1、86.7，specificity 为 66.2、96.9、84.7，两版相同；不是新增 F1、训练或认定改善。 |
| #692 [v3](https://arxiv.org/html/2310.05028v3) → [v4](https://arxiv.org/html/2310.05028v4) | 零样本关系抽取：章节、304 个表格/公式行、17 个图表注及正文关键比较无变化，规范化正文只新增经费说明。 |
| #716 [v3](https://arxiv.org/html/2310.18075v3) → [v4](https://arxiv.org/html/2310.18075v4) | 精确父子完整 HTML 标题、摘要、段落、表格、图注规范化一致，未发现影响项目判断的变化。 |
| #718 [v1](https://arxiv.org/abs/2310.18333v1) → [v2](https://arxiv.org/abs/2310.18333v2) | 测试套件修订：只查非操作性防御评价。示例/附录大幅缩短，六人评审及三项分量的汇总表对应值未变；不采用测试提示或泛化安全主张。 |
| #749 [v1](https://arxiv.org/html/2311.06214v1) → [v2](https://arxiv.org/html/2311.06214v2) | Instant3D：v1 附录 A.3 已给五视角 CLIP 均值及人工标签二元 SVM，图 7 已有等 10K 的筛选／随机对照，附录 B 已有一致性与纹理失败讨论。v2 图 15 新增计数、组合概念等定性失败示例，无频率、性能差或新采用门槛；原采用理由不成立，不计候选，也不为补表继续挖版本。 |
| #751 [v2](https://arxiv.org/html/2311.06330v2) → [v3](https://arxiv.org/html/2311.06330v3) | Smart Agent-Based Modeling：两版场景小图改编号和 persona 解释，表内变化集中在任务映射/文字；未发现改变运行预算或新可推广的长期系统实验。 |
| #753 [v1](https://arxiv.org/html/2311.06622v1) → [v2](https://arxiv.org/html/2311.06622v2) | TrainerAgent：补产品促销文本分类交互和定性失败判断，不是量化拒绝率或全流程的新机制。无对照支撑把案例当作通用自治验证。 |
| #776 [v1](https://arxiv.org/html/2311.11462v1) → [v2](https://arxiv.org/html/2311.11462v2) | 正确版本标记；章节、图表字段、正文和实验段规范化均相同，未见新证据。 |
| #781 [v2 PDF](https://arxiv.org/pdf/2311.12144v2) → [v3 PDF](https://arxiv.org/pdf/2311.12144v3) | HTML 404 不妨碍独立方取得两份确版 PDF（各 23 页）；核官方完整题摘和七个一级章，仍为自动驾驶基础模型综述。无具名新实验则维持范围排除，未做两版逐行比较；v4 提交为 BJT 11-28 00:38:44，不能替 v3。仅在出现可定位的新增实验或标准时重开相应段。 |
| #792 [v1](https://arxiv.org/html/2311.12727v1) → [v2](https://arxiv.org/html/2311.12727v2) | Coreset：新增明确 SRS/G-M 同 epoch、batch size、iteration 的说明，图表数值未见变化；没有新增等时间对照、且不把运行代价另记一项方法。 |
