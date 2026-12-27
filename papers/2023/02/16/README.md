# Daily Research — 2023-02-16

**规范：** V3
**窗口：** 2023-02-15 ～ 2023-02-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:08:50+08:00

## 1. 结论

11 个 v1 与一项 PlanBench 同族新增对照已通过独立日级终审，本日无书稿改动。方块候选交求解器可以修复，但论文缺同成本无种子对照；多变量扩散的似然上界改善也随数据集而变。未恢复 02-15 的实际 CS 原榜；Google Robotics 是旧作回顾，Anthropic 网页标 02-15 不证明该日可见全文，其 arXiv v1 另落北京 02-16。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)原件的 1,492 项裁本窗 0；Research 精确 CDX 空。 | 受阻 | RSS 切片已查，缺本窗 Research 题录。 |
| SRC-ANTHROPIC | Research/News 精确 CDX 空，[Moral Self-Correction 官方页](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)标 02-15，现版只有摘要和论文链接；同题 /research/ 和 /index/ 的[定点 CDX](../_sources/daily-20230216/DISCOVERY.md#分层排除和仍须定点裁的事件)实回 200 空，论文发行联合日期为北京次日。 | 受阻 | 需旧页可核公众可见的正文、日期或同期机构目录，不用当前页面回填。 |
| SRC-GOOGLE-AI | [Google Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-14T16%3A00%3A00Z&published-max=2023-02-15T16%3A00%3A00Z&max-results=50)一项 [Robotics 回顾](https://research.google/blog/google-research-2022-beyond-robotics/)，北京 02-15 04:48，已与原稿去重；Pubs、旧 DeepMind 当窗 CDX 为空，最近分别 02-22 与 02-16。 | 受阻 | Atom 已查；Pubs/DeepMind 的同期技术目录尚未恢复。 |
| SRC-META-AI | [Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-14T16%3A00%3A00Z&before=2023-02-15T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle)两条非机制；FAIR 精确 CDX 空，[近邻 BJT 02-16 原页](https://web.archive.org/web/20230215232405id_/https://research.facebook.com/publications/)十卡，02-15 标签的物体重排见 [1 月 v1](https://arxiv.org/abs/2301.09854v1)。 | 受阻 | 近邻首屏只补具名去重；[实际下一页路径](../_sources/daily-20230216/DISCOVERY.md#分层排除和仍须定点裁的事件)的 CDX 空、Availability TLS，均不代同期页载荷。 |
| SRC-QWEN | [通义具名官方首次发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)为 04-11，开放模型亦窗外。 | 不适用 | 仅限 Qwen 路线。 |
| SRC-DEEPSEEK | Research 本窗 CDX 空；[官方 DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)为后发边界。 | 受阻 | 缺历史研究目录或带当窗日期的具名原件。 |
| SRC-MOONSHOT | Kimi Blog 本窗 CDX 空，[现项目帮助](https://www.kimi.com/en/help/new-user-guide/overview)不替当年目录。 | 受阻 | 需同期官方档或可核初发时间的具名研究。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 明确解除时才重开。 |
| SRC-ZAI | Research 精确 CDX 空，GLM-130B 当窗原仓默认分支 403 限额。 | 受阻 | 不规避、不记零；需可核历史技术源。 |
| SRC-BYTEDANCE-SEED | [官方年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四类各一页 `total=0 / has_more=false`。 | 已检查 | 限接口当前回填。 |
| SRC-BAIDU-ERNIE | Blog 精确 CDX 空，ERNIE 默认分支本窗原 API 403。 | 受阻 | 限制不等零，需要旧技术披露或具名原件。 |
| SRC-XIAOMI-MIMO | [官方项目首代披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)为 2025-04。 | 不适用 | 限 MiMo 具名开源推理模型路线。 |
| SRC-MINIMAX | 中英技术 Blog 精确 CDX TLS 35，[公司披露](https://ir.minimax.io/corporate-information/company-profile)仅证窗前存在。 | 受阻 | 需要同期目录或具名公司技术原发，TLS 不作零。 |
| SRC-ARXIV | [当窗 CDX、实际旧回放和 DOI 日期界](../_sources/daily-20230216/DISCOVERY.md#arxiv-实物边界和联合日期)。DataCite 一页 658 条辅助发现，11 项 v1 和一项 PlanBench 同族续作已过[独立校准](../_sources/daily-20230216/ADMISSION_COORDINATOR.md)。 | 受阻 | 具名确版已处理；正确当日公告未恢复，保留 Cross/Replace 范围缺口。 |

## 3. 候选与判断

[非作者准入回执](../_sources/daily-20230216/ADMISSION_COORDINATOR.md)通过 11 个 v1 和一项同族续作的具名证据；并非整日验收。旧的 PlanBench、Google 回顾、FAIR 卷会卡和 Anthropic 日期标签均不当新的本窗全文。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Calibration of Pretrained Transformers v1](https://arxiv.org/abs/2302.06690v1) | 2023-02-15 | 同域校准措施随准确率与数据量改变，不从集成推校准；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已区分置信度分箱、评价人口、准确率和阈值决策。 |
| [ELLM v1](https://arxiv.org/abs/2302.06692v1) | 2023-02-15 | 让语言先验提议探索目标，让环境转移描述另决定奖励；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)已分开候选目标、环境执行与可观测完成；本稿只含模拟奖励代理。 |
| [RCIG v1](https://arxiv.org/abs/2302.06755v1) | 2023-02-15 | 对有限宽线性化内层做凸化和重新参数化，以隐式梯度优化合成图；2 + 1 + 2 = 5 | 标准完成 | 仅报告：少图分类、有限近似及外层费用，不能变成 LLM 训练数据缩减比例。 |
| [Transferable MPQ v1](https://arxiv.org/abs/2302.06845v1) | 2023-02-15 | 代理数据的类几何用于搜索位宽，不必以完整目标训练集调每个候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 校准人口](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已将代理搜索、独立人口与目标执行分开。 |
| [CSVE v1](https://arxiv.org/abs/2302.06884v1) | 2023-02-15 | 给训练集支持外的后继状态压低 V，与只限制动作 Q 的策略不同；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线模拟与有限假设，不据保守价值界承诺真实控制安全。 |
| [AdapterSoup v1](https://arxiv.org/abs/2302.07027v1) | 2023-02-15 | 让代表性目标域样本选已有同底适配器，再离线平均权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同初始化、同适配器接口与域内外 PPL 下的参数比较，不直接推广为 LoRA 因子平均或任意底座可合并。 |
| [Universal Guidance v1](https://arxiv.org/abs/2302.07121v1) | 2023-02-15 | 在每步干净估计上消费只懂干净输入的外部可导判据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：迭代引导把评价器嵌入采样，对域外估计/损失不保真，不扩到身份识别或媒体。 |
| [Linear-subspace Diffusion v1](https://arxiv.org/abs/2302.07194v1) | 2023-02-15 | 分离在支持内的学习与支持外收缩，缩小 score 估计维度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：带早停、线性子空间和潜变量条件的定理，不据此解释任意图像 latent 或扩散加速。 |
| [ConceptFusion v1](https://arxiv.org/abs/2302.07241v1) | 2023-02-15 | 将对齐像素的语义特征写入同一几何点支持并查询；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 三维表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#三维表示从多视图读取到可修订几何)分开跨视图读取、估计几何和持续状态；不从查询成功授权实际动作。 |
| [Energy Transformer v1](https://arxiv.org/abs/2302.07253v1) | 2023-02-15 | 给迭代层指定共同能量，限制交互以实现该状态更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限视觉重构与监督图异常评价，不能取代通用 Attention 层的表达或稳定性合同。 |
| [Multivariate Diffusion v1](https://arxiv.org/abs/2302.07261v1) | 2023-02-15 | 参数化多变量线性前向过程和辅助状态，使扩散选择可随 ELBO 优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受矩阵和端点约束的似然界，不从 BPD/参数量批准更好的感知生成或更省推理。 |
| [PlanBench 新对照 v1](https://arxiv.org/abs/2302.06706v1) | 2023-02-15 | 重要修订（同族续作）：模型候选交给 LPG 修复，另测对人的建议；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)已分开计划候选、求解和完成证据，实差是普通方块试验，不作新采用。 |

## 4. 证据与知识整合

### [Calibration of Pretrained Transformers v1](https://arxiv.org/abs/2302.06690v1)

[v1 §§3–5、Tables 2–3](https://arxiv.org/html/2302.06690v1#S5.T3)在同域 RoBERTa 分类任务比较置信惩罚、增广和集成。全数据 20NG 的 BL+ERL 相对原 CE：ECE×100 9.51→6.75，准确率 86.00→85.77；标签平滑单用同任务 ECE 9.51→9.81。10% 数据的集成在其他项较强，不把 ECE、准确率和推理成本合成单指标；这不是跨域校准、固定惩罚档或通用拒答策略。

### [ELLM v1](https://arxiv.org/abs/2302.06692v1)

[v1 §§3.3–3.4、§4 Table 2](https://arxiv.org/html/2302.06692v1#S4.T2)：语言模型从观察描述提议探索目标，动作后的环境转移先转成说明，再以语义阈值/相似度计算内奖。Crafter 的提议中不可能目标 5.0%，已奖组为 0%，但常识不敏感所占 16.4% 对 32.4%；这是提议与已奖的不同分母，不是常识被因果降低的同群差值。Housekeep 测试仍有假匹配；模拟器信息、描述器/LLM 调用与预训练交互计费，不能把语言提议当成达成证明。

### [RCIG v1](https://arxiv.org/abs/2302.06755v1)

[v1 §3、§4 Tables 1/2/4](https://arxiv.org/html/2302.06755v1#S4.T4)：将双层合成数据问题的内层做有限宽线性化、凸化并重参数化；末层用解析方案，仍须计算外层与合成样本优化。在 64×64 ImageNet 一图/类，FRePo 7.5±0.3 对 RCIG 15.6±0.2；ImageWoof 十图/类两者均 42.2。CIFAR-100 五十图/类甚至不胜 MTT（46.7 对 47.7）。少图预算与耗时、模型迁移、真实数据合规是不同命题。不取原附录攻击内容。

### [Transferable MPQ v1](https://arxiv.org/abs/2302.06845v1)

[v1 §3.2、Tables 1/3](https://arxiv.org/html/2302.06845v1#S4.T3)以类内与类间结构给代理数据位宽搜索提供信号，随后把配置移到原任务。ResNet18 的 4% ISLVRC 子集同代理，有/无方法为 69.8%/69.1%；CIFAR-10、StanfordCars 代理为 70.0/69.6。在相近 23.07G BitOps，LIMPQ 69.7%、搜索 3.3 GPU 小时，CIFAR 代理 70.0%、0.9 GPU 小时。该时间是特定搜索账，不是器件运行延迟；无独立 SLO/生产测量，目标端仍需量化训练与验证。

### [CSVE v1](https://arxiv.org/abs/2302.06884v1)

[v1 §§3.1–3.2、4.1 / Table 1](https://arxiv.org/html/2302.06884v1#S4.T1)：在训练数据上投影 Bellman 目标，同时对模型产生的支持外邻近后继额外压低 V；其样本分布及误差界有条件。普通 D4RL Gym v2 的 Hopper Medium 给 CSVE 99.4±5.3，AWAC 97.5；Walker2D Medium 为 82.5±1.5，低于 AWAC 89.1。部分基线来自原文而非同次复跑，三 seed 不授真实控制安全或所有数据策略更优。

### [AdapterSoup v1](https://arxiv.org/abs/2302.07027v1)

[v1 §§2.1–2.3、Table 1/3](https://arxiv.org/html/2302.07027v1#S2.T1)冻结同一 GPT-2 底座、使用同架构适配器；用少量目标域验证句和相似度/聚类选择最多五份再做参数平均。十个未见域上单聚类适配器平均 PPL 24.0，均匀 soup 24.3、聚类 soup 23.1；单域 Table 3 里最佳域外 soup 将 Booking 域内 PPL 从单适配器 10.2 抬到 26.8，且域内择优与域外择优不是同一配置。不能从目标域不用再训练推零样本或零代价，源适配训练、选取和测试都计入。

### [Universal Guidance v1](https://arxiv.org/abs/2302.07121v1)

[v1 §§3.1–3.3、4](https://arxiv.org/html/2302.07121v1#S3.SS1)先由当前噪声状态估干净图，让原本只识别干净输入的普通分割/物体判据导出梯度；backward 支路先优化干净估计再映回带噪状态，单步可重往返。更强的 forward guidance 会在去噪器来不及纠正时偏离自然图像，低强度也不保证能同时保真和满足条件。有限作者对照与额外梯度/反复求值不等通用适配、可控性保证或省推理。只核普通物体、分割与方法条件，不采用身份识别或媒体。

### [Linear-subspace Diffusion v1](https://arxiv.org/abs/2302.07194v1)

[v1 §3 Lemma 1、§§4–5 Theorems 2–3](https://arxiv.org/html/2302.07194v1#S5)：若干净数据位于未知正交线性子空间，支持内 score 只读投影，支持外项随噪声下降把样本压回空间。结论分别评估子空间投影误差、早停时支持内的总变差，以及空间外噪声；需适当潜分布、非退化性、有限步长，投影后对比还允许正交变换。这是证据的假设与误差链，不是以定理测得像素系统时延、任意非线性流形或零偏差。

### [ConceptFusion v1](https://arxiv.org/abs/2302.07241v1)

[v1 §§4.1–4.3、5.1–5.2 / Tables 1/5](https://arxiv.org/html/2302.07241v1#S4.T4)：对 RGB-D 帧估计位姿，把区域与全图融合的描述投到共享点状态，文本或示例查询读同一语义特征；投影的相机和深度身份不能由语言相似取代。UnCoCo 结构化文本定位，mIoU .446 对 OpenSeg-3D .289；ScanNet 的 f-mIoU .58，仍低于有特定微调的 LSeg .63。依赖位姿、融合、特征提取与查询预算，只采普通观察、映射和评价，不取媒体或实际执行流程。

### [Energy Transformer v1](https://arxiv.org/abs/2302.07253v1)

[v1 §§2–4 / Table 1](https://arxiv.org/html/2302.07253v1#S4.T1)：状态更新取组合能量的梯度，注意力更新和关联记忆项在选定能量和迭代规则下相容，不是现成 Transformer 的层等价。图评估为受控异常分类，1% 训练节点、五个划分，Amazon macro-F1 89.3±0.7 高于 GT 88.6±0.5 但低于 BWGNN 90.9±0.7；ImageNet 部分为定性重构观察。容量、反复更新和预算未证通用性能提升。

### [Multivariate Diffusion v1](https://arxiv.org/abs/2302.07261v1)

[v1 §3、Theorem 1、§5 Table 2](https://arxiv.org/html/2302.07261v1#S5.T2)给辅助变量与数据共同定义线性前向过程，全状态计算多变量 ELBO以学习推断过程；稳定性截断与末端先验是界的一部分。固定网络架构、`K=2` 的学习过程在 CIFAR-10 的 BPD 上界 3.07 对 VPSDE 3.20，但 ImageNet32 3.71 对 3.70，MNIST 1.28 对 1.26；并非每个基准都优于单变量。辅助状态和求解器仍付费，BPD 上界不等于感知生成、速度或精确 likelihood。

### [PlanBench 新对照 v1](https://arxiv.org/abs/2302.06706v1)

[2022 v1/v2](https://arxiv.org/html/2206.10498v2)已给普通方块规划失败和独立人组表现；[本窗 v1 §§6.2–6.3](https://arxiv.org/html/2302.06706v1#S6.SS2)只处理新的 600 题 LPG 有种子修复及人与模型建议组。修复的平均 edit distance 7.22、最终平均长 11.7，不是逐动作错误率；小题在该配置能解，不提供同预算无 seed 对照判断净加速。人无帮助 17/23、有建议 18/22，时间/负担无显著差异；不把口头建议、被验证的正式计划、可执行于真实环境混为一项。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- 只在取得带真实 `Wed, 15 Feb 23` 页头的原榜、准确同期公告或具名同版本事件时补 Cross/Replace 或受影响条目；邻榜或登记不等价。
- Anthropic [同题官方页](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)需可核公众可见日期与正文范围的原发页/同期档，保网页日期与次日 arXiv 分立。OpenAI Research、Anthropic 的其他历史覆盖需同期目录或具名正文。
- Google Pubs/DeepMind 分别需当窗历史发表载荷、Blog 目录/正文；FAIR 需可读当窗分页或具名发布，近邻十卡和 Newsroom 不替代后续研究目录。DeepSeek、Kimi、Z.ai、ERNIE 和 MiniMax 各需可核同窗的官方目录、原发页或技术文本；不规避 403，不以空档存证明无发布。
- Hunyuan 保持暂停，只在用户明确解除时重开。

## 6. 复核

复核者：主线程（非本日报作者）
结论：通过

[日级独立终审](../_sources/daily-20230216/FINAL_INDEPENDENT.md)核实际 12 项证据、PlanBench 的窄差分、机构旧稿排除、Books 处置和终态恢复条件；复用[独立准入](../_sources/daily-20230216/ADMISSION_COORDINATOR.md)。V3 只核接口，不消除历史档案缺口。
