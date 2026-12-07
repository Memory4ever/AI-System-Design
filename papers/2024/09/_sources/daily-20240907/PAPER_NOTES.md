# 2024-09-07 Daily 的论文筛选

公告日期为北京时间 2024-09-06。以 [原始 arXiv CS 回放](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new) `New/Cross/Replacement` 的日期、类别、精确身份先去重。原列表共 318/42/205 行。实际提取后对语言模型与训练（CL/LG/AI）、推理与系统（DC/AR/PL/OS/PF）、多模态、世界模型与机器人（CV/RO）、检索、Agent、评测（IR/MA 及上述交叉）的标题/题摘定点筛选。窄查询人工审读前作为线索的匹配是 106 New、7 Cross、69 Replacement；宽公告其余条目未被转换为逐条待验任务。日期说明、停点和 HTTP 回执见 [SOURCE_NOTES](SOURCE_NOTES.md)。贡献判断以原方法、有限对照和 [正本 §3–4](../../07/README.md#3-候选与判断) 为准。

## 首回与修订证据对应

以下选稿每项对应精确版本和至少一个控制/方法段。编号是原榜全页的 `itemN`，表外 PR 用官方发布对象。

| 身份 | 公开定位 | 原版本核查 |
| --- | --- | --- |
| [2409.03021v1](https://arxiv.org/html/2409.03021v1) | [New #17](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item17) · `28f8ff7bd194…` | CLUE：概念级不确定度。从整段风险转到可审的概念得分，能定位局部矛盾。 |
| [2409.03025v1](https://arxiv.org/html/2409.03025v1) | [New #20](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item20) · `ca03982f19d7…` | No Detail Left Behind：图像字幕的辨别性与忠实性。相似图候选及难负样本课程暴露字幕指标间的取舍。 |
| [2409.03107v1](https://arxiv.org/html/2409.03107v1) | [New #50](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item50) · `73999ddcbdc7…` | RoboKoop：可控的视觉潜状态。把动作条件潜状态的线性推进与谱约束交给明确的控制接口。 |
| [2409.03166v1](https://arxiv.org/html/2409.03166v1) | [New #77](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item77) · `0633cf7c9a38…` | 对话中持续学习新技能的 ACT-LoRA。把判断缺技能、请求示范与条件低秩更新接在同一交互中。 |
| [2409.03256v1](https://arxiv.org/html/2409.03256v1) | [New #122](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item122) · `e297df1d780e…` | E2CL：用环境反馈训练行动纠错。把执行失败及教师引导后的纠错纳入行动轨迹监督。 |
| [2409.03272v1](https://arxiv.org/html/2409.03272v1) | [New #130](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item130) · `0b3b23aa3bc8…` | OccLLaMA：占用预测与动作预测共享序列接口。让稀疏空间状态和动作分别量化后进入自回归运动模型。 |
| [2409.03299v1](https://arxiv.org/html/2409.03299v1) | [New #142](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item142) · `4c98780432af…` | RT-1-X 向 UMI RTX 的窄任务迁移。用原模型零样本失败与少量演示结果检验跨本体适配。 |
| [2409.03403v1](https://arxiv.org/html/2409.03403v1) | [New #180](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item180) · `443019dd618d…` | RoVi-Aug：分开改变训练中的机器人与视点。把换本体外观与换观察相机作为两种有不同误差源的数据变换。 |
| [2409.03621v1](https://arxiv.org/html/2409.03621v1) | [New #264](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item264) · `6c34e7f155c6…` | Attend First：上下层历史交互的干预测量。把阻断历史键值贡献与阻断当前位置计算分开测量。 |
| [2409.03650v1](https://arxiv.org/html/2409.03650v1) | [New #273](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item273) · `aeb0fcc9de82…` | DPO 隐式奖励的分布偏移边界。独立评分器与隐式评分器在候选来源偏移后的可迁移排序存在受控反证。 |
| [2409.03662v1](https://arxiv.org/html/2409.03662v1) | [New #277](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item277) · `96505b4eae8d…` | ICL 与 SFT 的中间表示几何。同题不同适配条件可取得不同的表示转变轨迹。 |
| [2409.03701v1](https://arxiv.org/html/2409.03701v1) | [New #292](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item292) · `e20a73d3c1fa…` | LAST：冻住文本模型监督语音单元。把未配对的文本模型先验接到语音量化学习。 |
| [2409.03733v1](https://arxiv.org/html/2409.03733v1) | [New #304](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item304) · `ac29a68b16d0…` | PlanSearch：先扩展计划再生成代码。将高预算候选覆盖的变化与单样本性能分开。 |
| [2409.03735v1](https://arxiv.org/html/2409.03735v1) | [New #306](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item306) · `8d2d7012414d…` | LLM-CI：隐私情境判断的成对扰动。在同一情境中分离表述、信息角色与模型判断稳定性。 |
| [2409.03755v1](https://arxiv.org/html/2409.03755v1) | [New #317](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item317) · `3ca068966578…` | DC-Solver：少步采样中的局部补偿。单列步骤对齐参数的拟合成本及跨步数变更的验证责任。 |
| [2409.03757v1](https://arxiv.org/html/2409.03757v1) | [New #318](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item318) · `1f65859095bb…` | Lexicon3D：统一 3D 表示的任务探针。在统一读出路线下比较不同预训练特征的四种局部可读性。 |
| [2409.03550v1](https://arxiv.org/html/2409.03550v1) | [New #240](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item240) · `40e4e9f069ee…` | DKDM：从教师去噪轨迹蒸馏较小扩散模型。让教师提供中间状态与后验，不必先合成完整训练图像再给学生加噪。 |
| [2402.17988v2](https://arxiv.org/html/2402.17988v2) | [Replacement #423](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item423) · `c02bddcb5fc3…` | FIM 增量语法约束：Python 切片与开销修订。重要修订。补足右语境的两种切片实测、失败归因和解析开销对照。 |
| [2406.12334v2](https://arxiv.org/html/2406.12334v2) | [Replacement #469](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item469) · `fa633ddbe68a…` | Prompt 敏感度：随机与扰动对照修订。重要修订。加了随机、部分扰动的对照，给有限样本估计的分辨边界。 |
| [2409.03215v1](https://arxiv.org/html/2409.03215v1) | [New #99](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item99) · `11052bc224fd…` | xLAM：新增模型家族的联合评测与清洗对照。重要修订。第一次精确技术报告补上扩大家族的任务读出及清洗对照。 |
| [GLM-4 #550](https://github.com/zai-org/GLM-4/pull/550) | [PR 时间与文件](https://github.com/zai-org/GLM-4/pull/550/files) | GLM-4V 微调冻结视觉塔的公开 PR。把视觉塔是否更新变为配置契约，已有配置及合入阶段须独立检查。 |
| [2310.00935v2](https://arxiv.org/pdf/2310.00935v2) | [Replacement #389](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item389) · `f6b436fc8d25…` | 知识冲突评测补充了参数答案与两套数据对照。重要修订。COLM 版本新列同题多次采样和外部数据集的稳健性检验。 |
| [2409.01679v2](https://arxiv.org/html/2409.01679v2) | [Replacement #514](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item514) · `f5f75ea07ee0…` | AEKT 去掉任务串行化的对照修订。重要修订。追加逐损失组合的无串行化结果，使损失效果可与训练顺序部分拆开。 |
| [2409.02097v2](https://arxiv.org/html/2409.02097v2) | [Replacement #522](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item522) · `5b9f9b124c8a…` | LinFusion 的 MLLA 因果分类纠错。重要修订。token mixer 比较表里将 MLLA 从 causal 改为 non-causal。 |
| [2409.03187v1](https://arxiv.org/html/2409.03187v1) | [New #85](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item85) · `679e40663faf…` | 线性循环记忆与噪声频谱。区分相同功率、不同时间结构的噪声对可读记忆的影响。 |
| [2409.03460v1](https://arxiv.org/html/2409.03460v1) | [New #205](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item205) · `06388f00454a…` | LowFormer：从卷积形状实测反推视觉主干。将同等算术量无法预测的卷积和内核形状代价实测，再回到网络选型。 |
| [2409.03717v1](https://arxiv.org/html/2409.03717v1) | [New #298](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new#item298) · `93ec806d4437…` | SESD：用高噪声权重改善文字对齐。在语音 latent 生成里专门为更依赖文本的去噪阶段调损失。 |

## 重点排除、信号差额和恢复位置

| 身份和来源 | 处置理由 |
| --- | --- |
| [100 instances, 2409.03563v1](https://arxiv.org/html/2409.03563v1)，New #246 | [KDD workshop 组织方 08-25 原 PDF](https://genai-evaluation-kdd2024.github.io/genai-evalution-kdd2024/assets/papers/GenAI_Evaluation_KDD2024_paper_18.pdf) 已有同身份、三种人口划分、100 reference instances 的局部饱和与 Fig./Table 同核。此次未找到实质新估计方法或可另用对照，因此 arXiv 公告只作重复记录。 |
| [LogicGame 2408.15778v3](https://arxiv.org/html/2408.15778v3)，Replacement #499 | 与 exact v2 比较可见正文 782 行，只有 arXiv 版本戳不同，未给新的题目生成、训练和证据；替换未重计。 |
| [2409.00557v2](https://arxiv.org/html/2409.00557v2)，#507 · [2409.02727v2](https://arxiv.org/html/2409.02727v2)，#533 · [2409.02897v2](https://arxiv.org/html/2409.02897v2)，#534 | respective exact v1→v2 可见方法、表格和正文分别只有版本行不同。三次替换都无新采用，#533 旧实证留给 [09-06 Daily](../../06/README.md)。 |
| [SELCC 2409.02088v2](https://arxiv.org/html/2409.02088v2)，#521 | exact v1/v2 可见新增致谢和版本击中，未改 cache 机制、访问条件或对照实证。 |
| [2408.04168v2](https://arxiv.org/abs/2408.04168v2)，#486 | v2 明示撤回、不能用作证据；其后修订的日期不在本日。只留身份和状态。 |
| 2407.16607 Replacement #483 | 主公告明确 v3 有新稳健性对照和模型谱系。文献旨在估计非公开语料混合，本文对此项只保留版本与一般保密审计边界，不采用可用于从目标推得私有材料的步骤、实现和结论，也不拿新增实验给 BPE 普遍保证。 |
| 2409.03274 New #132 · 2409.03363 New #161 · 2409.03291 New #138 | 第一项是攻防综述、无新的非操作防守证据；第二项以目标训练成员推断为核心，排除操作层；第三项只可说明短文本检测结果有样本分布限制，原任务含对抗信息操作，不采用实现或流程。 |
| 2409.02977 New #12 · 2409.03052 New #31 | 现有软件代理方法/CTDE 分类综述，未给可独立归因的新增机制。 |
| [2409.02958v1](https://arxiv.org/abs/2409.02958v1) New #4 · [2409.03155v1](https://arxiv.org/abs/2409.03155v1) New #72 · [2409.03171v1](https://arxiv.org/abs/2409.03171v1) New #81 | 分别是 CLIP 适配器位置、图问答编排、多任务 adapter/现成检索链。分别核摘要中对照范围；目前未识别独立于数据和额外模块的可复用反证或接口改变。 |
| [2409.02976v1](https://arxiv.org/abs/2409.02976v1) New #11 · [2409.03103v1](https://arxiv.org/abs/2409.03103v1) New #48 | 前者用共享低秩集成降运行开销，缺少与当前检测开销分项可复用的新边界；后者是通用微服务预测性扩容，不经过 LLM 调度、GPU 状态/资源或模型服务证据。 |
| [2409.03043v1](https://arxiv.org/abs/2409.03043v1) New #27 · [2409.03046v1](https://arxiv.org/abs/2409.03046v1) New #29 | 前者为图像协变量异常的特定评价，后者为异常分数定义；没有采用其聚合排名来论证模型输出的风险/事实不确定性。 |
| [2409.03115v1](https://arxiv.org/abs/2409.03115v1) New #54 · [2409.03257v1](https://arxiv.org/abs/2409.03257v1) New #123 · [2409.03258v1](https://arxiv.org/abs/2409.03258v1) New #124 | 特定语音激活观察、单一榜单历史分析、图任务位置/表示的专用预处理。未发现需要新增公共机制或纠正既有结论的证据。 |
| [2409.03332v1](https://arxiv.org/html/2409.03332v1) New #153 · [2409.03402v1](https://arxiv.org/html/2409.03402v1) New #179 | 前者定点 §4–5 的掩码训练/传感迁移仅见配套控制器和研究运动任务，已有限度体现“训练必须模拟观测缺失”，未增加可归因的普遍物理安全/观测兼容结果。后者的 VLM 模块在受限模拟器内提出及分析任务，§5 的对照无法独立归因于何种反馈规则；原有闭环课程与实际任务测量分工已有论点，无进一步采用。 |
| [2409.03424v1](https://arxiv.org/html/2409.03424v1) New #187 · [2409.03508v1](https://arxiv.org/html/2409.03508v1) New #223 | 前者定点 §5 对理论小网络的权重调节与 BN、具体分类架构交叠，不推断 LLM 优化器或收敛。后者特定 FPGA DSP48E2 单元的排布，未涉及本项目 GPU kernel、通信或 LLM 运行生命周期契约。 |
| [2409.03514v1](https://arxiv.org/abs/2409.03514v1) New #226 · [2409.03525v1](https://arxiv.org/abs/2409.03525v1) New #229 · [2409.03718v1](https://arxiv.org/html/2409.03718v1) New #299 | 局部视频编辑掩码、开放词表分割融合和 2D 几何图的特定生成接口，目标/训练、库条件随论文改变；没有对现有采样、条件或统一表示接口新增超出作者应用的验证。 |
| [2409.03179v1](https://arxiv.org/abs/2409.03179v1) Cross #333 | 只作跨分类位置。图像超分辨率的 Pareto 目标未改变训练或推理系统接口；表格/图像优化结果不跨任务外推。 |
| 2409.01960 Seed 作者 09-03 · Google 09-05 AlphaProteo · 百度 09-06 H5 | 分别为天体测量、项目范围外的应用研究、既有普通接口更新。均无本窗项目可采用原始贡献。全文安全范围无额外读取。 |

RoVi-Aug 现行 [作者项目页](https://rovi-aug.github.io/) 标 CoRL 2024，且现连展示稿；不以页面现代抓取年龄覆盖 arXiv 原榜日。DC-Solver 的 [出版社 First Online](https://link.springer.com/chapter/10.1007/978-3-031-73247-8_26) 为 2024-11-01，未把正式发表记成 09 月之前。Lexicon3D 使用 [作者 09-05 代码记事](https://github.com/YunzeMan/Lexicon3D) 界定脚本工件与更早空仓，09-06 本次领取精确稿的四任务联合实验。专门查找候选早稿与重要版本时才使用这些表外来源；未进行会议全集扫描。
