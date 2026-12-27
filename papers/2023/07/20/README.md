# Daily Research — 2023-07-20

**规范：** V3
**窗口：** 2023-07-19 ～ 2023-07-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:39:00+08:00

## 1. 结论

恢复北京时间 07-19 三类同期公告与具名机构原件，正文保留 27 个家族（20 个新贡献、7 个重要修订）。Llama 2 的官文、论文和权重可取性分别记录；跨轮指令监督已整合到 Ch29 并独立回读。学习到的边界可以缩小预测集，但不取得逐题覆盖；工具选择少用大模型也不表示少执行工具。较早技术稿、跨榜重复和只有展示变动的版本不计本窗新贡献。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)本次 1,487 项，窗内为 0，旧 Research 精确 CDX 无 200 | 受阻 | 缺同期旧研究日档；RSS 不代技术目录 |
| SRC-ANTHROPIC | [两篇 CoT 同作者材料及合帖](../_sources/daily-20230720/DISCOVERY.md#机构来源和同事件)读到双原 PDF 链接与方法；当窗能证合帖分发，不足以确定两篇的完整正文首公开 | 受阻 | 缺跨窗前的带时区首发或同期完整正文证据；不在本窗首发正表套用分发日 |
| SRC-GOOGLE-AI | [Google Research 七月页](https://research.google/blog/2023/07/)从 07-20 越过 07-18，无 07-19 卡；[当窗旧 DeepMind Blog](https://web.archive.org/web/20230719065019id_/https://www.deepmind.com/blog)第一页首篇日期为 07-17；[07-22 Pubs 回放](https://web.archive.org/web/20230722122652id_/https://research.google/pubs/)仅 Angular 列表模板 | 受阻 | 缺同期具日期出版目录，不将已核 Blog 条目替作全研究来源 |
| SRC-META-AI | Newsroom 日切空，但已实取与独核 [Llama 2 同期 76 页技术正文](../_sources/daily-20230720/INDEPENDENT_FIRST_BATCH.md#247meta-原件的日期边界)，与 CS New #247 合并；[窗前 FAIR 列表](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/)有论文卡，但早于窗口 | 受阻 | 缺当窗日期切片，不把已查 Llama 2 当 FAIR 全部来源覆盖；权重可取是独立事件 |
| SRC-QWEN | [官方仓发布记录](https://github.com/QwenLM/Qwen)首批 Qwen-7B/Chat 记 08-03，Qwen 主分支具日切片无可见记录 | 受阻 | 限已查公开模型线，缺此前通义服务历史的可裁技术目录 |
| SRC-DEEPSEEK | 官方主页同期无 200 CDX；[现存官方仓按创建时间升序首 15](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=15)中最早是 10-20 DeepSeek-Coder | 受阻 | 现存仓/主页不证明此前无发布；只在获同期原当日目录或作者技术原件时重开 |
| SRC-MOONSHOT | [官方开发者历史](https://platform.kimi.com/blog/posts/changelog)始于 2024，现列技术官站无 200 同期回放 | 受阻 | 缺同期可裁研究目录或具日期作者稿，不报历史零命中 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户解除后重开，不用备用入口 |
| SRC-ZAI | [ChatGLM2 主分支 README 差分](https://github.com/zai-org/ChatGLM2-6B/commit/a023ad9227a2e525c85d8d7d5d18532bf604c2a6.patch)只更新已有商用登记入口，合并去重；[07-14 版本](https://github.com/zai-org/ChatGLM2-6B/commit/a2560762abbe1b61ba0ff2e8b5338718d856aad9.patch)已有相同公开说明 | 受阻 | 未得旧 Research 目录；文档链接更新不改变模型或增加许可 |
| SRC-BYTEDANCE-SEED | [2023 年限定 US API](../_sources/daily-20230720/DISCOVERY.md#机构来源和同事件)论文 11、博客 0，均到末页 | 受阻 | 只认回填目录；缺同期原发布或目录，不写成无遗漏 |
| SRC-BAIDU-ERNIE | ERNIE develop 当窗分支切片空、技术博客无 200 同期 CDX | 受阻 | 需当窗可裁历史技术目录或作者原文 |
| SRC-XIAOMI-MIMO | [发行人资料](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)为 2025-04 首开放 MiMo 推理模型 | 不适用 | 限注册 MiMo 产品线 |
| SRC-MINIMAX | [发行资料](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)的 Talkie App 仅到 6 月、Web 到 12 月；同期英文入口无 200 CDX | 受阻 | 缺 07-19 同期具日技术原稿或索引 |
| SRC-ARXIV | [当期 CS/eess/stat 原始公告](../_sources/daily-20230720/DISCOVERY.md#同期-arxiv-公告)分别 326/41/182、34/24/25、18/16/29；[按机制主题和版差查漏](../_sources/daily-20230720/DISCOVERY.md#后续主题与版本筛选停点) | 已检查 | 限同期可见榜、主题和具名线索；不因宽榜槽数宣布全文覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GEAR v1](https://arxiv.org/pdf/2307.08775v1) | 2023-07-19 | 将工具选择与大模型答案消费分开，对语义/输出模式作有界对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择前已执行候选，不采为更少工具副作用或权限边界 |
| [PAC Neural Prediction Set v1](https://arxiv.org/pdf/2307.09254v1) | 2023-07-19 | 输入相关的集合边界与总体覆盖校准成为不同学习步骤；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称)分离停止阈值、预测集合构造及校准人口；不追加历史数字 |
| [Llama 2 v1](https://arxiv.org/html/2307.09288v1) | 2023-07-19 | 将拒绝采样、参数更新和跨轮指令监督纳入一条可检查训练路线；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 Context Distillation](../../../../books/part-04-training-system/29-sft.md#context-distillation把可逆-prompt-行为迁移进权重) 的末轮硬监督已写入且[写后通过](../_sources/daily-20230720/FOLLOW_ON_INDEPENDENT.md#ch29-gatt-实际写后通过) |
| [ChatSpot v1](https://arxiv.org/html/2307.09474v1) | 2023-07-19 | 把点、框的引用变为独立的多模态输入合同，并区分真实框和候选框；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)区分区域地址与原始坐标边界，保留定量反例于日报 |
| [Overthinking the Truth v1](https://arxiv.org/pdf/2307.09476v1) | 2023-07-19 | 把错误示例的层间轨迹与局部对照消融分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限干预诊断不升级为生产的通用可靠性或防护方案 |
| [Neural Algorithmic Reasoners v1](https://arxiv.org/pdf/2307.08874v1) | 2023-07-19 | 用受控数值条件区分近值分辨不足和超训练范围，分别测试聚合与状态衰减；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图任务的有限内部诊断，不推广到语言模型 |
| [Online Multicalibration and Omniprediction v1](https://arxiv.org/pdf/2307.08999v1) | 2023-07-19 | 将在线多群校准的显式枚举换为相对回归 oracle 的归约，并揭示一般率界；2 + 2 + 3 = 7 | 深入完成 | 仅报告：有限理论合同，不代离线预测集或部署置信措施 |
| [TypeGen v1](https://arxiv.org/pdf/2307.09163v1) | 2023-07-19 | 把静态类型依赖片段变成模型可消费的输入，分开依赖覆盖、类型建议与语言模型生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定类型推断协议，不等通用代码执行验证 |
| [TrustDD v1](https://arxiv.org/pdf/2307.09165v1) | 2023-07-19 | 合成数据压缩时把已知类质量与分布外拒判作为不同训练与验收目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留局部反侧，不把合成离群当开放世界覆盖 |
| [SDS-CLIP v1](https://arxiv.org/pdf/2307.09233v1) | 2023-07-19 | 用生成模型的去噪约束加到已有对比骨干上，比较关系绑定与词序辨别的异向结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测对照不足以认证通用多模态推理 |
| [MOCA v1](https://arxiv.org/pdf/2307.09361v1) | 2023-07-19 | 拆开跨视图和局部遮挡预测，利用在线 codebook 产生目标，并单列部分解码成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分开训练表示、运行时消费者和参数分工；这里只保特定视觉训练对照 |
| [Conditional Slot Attention v1](https://arxiv.org/pdf/2307.09437v1) | 2023-07-19 | 学物体属性条件的初始化分布再让动态 slot 读取实例，分开 slot 专门化与对象个数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测对象聚类/生成，不视为标签或真实对象关系 |
| [Pseudo Outlier Exposure v1](https://arxiv.org/pdf/2307.09455v1) | 2023-07-19 | 外部离群数据不足时，用 ID 文本的受控变化构成拒判训练代理并按真实测试人口验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定六个分类数据集，不外推到生产隐私和安全 |
| [Edit at Your Own Risk v2](https://arxiv.org/pdf/2303.00046v2) | 2023-07-19 | 新增按损坏类型分开的 OOD 切片与比较呈现；重要修订，不重复评分 | 深入完成 | 仅报告：图像编辑和差异切片是有限负证据，不把它当 LLM 保留承诺 |
| [Evaluating Open-QA Evaluation v2](https://arxiv.org/pdf/2305.12421v2) | 2023-07-19 | v2 展开同一批输出的模型排名与裁判每例一致性，量尺更换能改变模型净排序；重要修订，不重复评分 | 深入完成 | 仅报告：裁判与模型结果的边界已有，保 v2 新对照 |
| [Two Failures of Self-Consistency v2](https://arxiv.org/pdf/2305.14279v2) | 2023-07-19 | v2 加 GPT-4/davinci-001 且更新算术一致性与正确率相关的验证；重要修订，不重复评分 | 深入完成 | 仅报告：新模型和合成任务边界不替泛化、推理忠实性或投票有效性 |
| [LRFormer v2](https://arxiv.org/pdf/2306.06849v2) | 2023-07-19 | 新附录使组件 Lipschitz 边界和训练配置可核，约束推论成立域；重要修订，不重复评分 | 深入完成 | 仅报告：组件上界不代端到端校准或 OOD 检测保证 |
| [A Mixed Policy for Math Problems v1](https://arxiv.org/pdf/2307.08767v1) | 2023-07-19 | 混合监督和奖励控制在同一任务中分开比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定小模型和任务不证明推理泛化 |
| [Learning to Sample Tasks for Meta Learning v1](https://arxiv.org/pdf/2307.08924v1) | 2023-07-19 | 按当前模型任务难度与不确定性更新 meta-training 分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本实验不代基础模型配方 |
| [Light-Weight PLG-ViT v1](https://arxiv.org/pdf/2307.09120v1) | 2023-07-19 | 继承并联局部/全局块后分开质量与成本选型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定视觉骨干负载，不将算量等同线上时钟 |
| [UniTabE v1](https://arxiv.org/pdf/2307.09249v1) | 2023-07-19 | 将列语义和整格缺失作为预训练接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：表格预训练切片，不迁到一般 Tokenizer |
| [Stability of Stochastic Optimization v3](https://arxiv.org/pdf/2206.07082v3) | 2023-07-19 | 新增稳定性分析得到非空界的时间范围及 one-pass 差异；重要修订，不重复评分 | 深入完成 | 仅报告：该证明的成立域，不是新训练率界 |
| [Limitations of Information-Theoretic Generalization Bounds v3](https://arxiv.org/pdf/2212.13556v3) | 2023-07-19 | 修正把额外事件当成可观察条件的步骤；重要修订，不重复评分 | 深入完成 | 仅报告：限文中优化泛化证明，不采用安全或密码应用 |
| [Scalable Coupling of Deep Learning with Logical Reasoning v2](https://arxiv.org/pdf/2305.07617v2) | 2023-07-19 | 修正条件项导数作用域并澄清随机遮掩；重要修订，不重复评分 | 深入完成 | 仅报告：结构化任务训练纠错，非新模型表现 |
| [Learned Scalable Video Coding v1](https://arxiv.org/pdf/2307.08978v1) | 2023-07-19 | 让机器任务与人看重建分别消费基础码流和增强码流，按工作负载决定是否付费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定检测器/视频域的码率比较，不另写通用表示接口 |
| [Adapting an ASR Foundation Model v1](https://arxiv.org/pdf/2307.09378v1) | 2023-07-19 | 分开可读转录和保留说话现象的精确转录、比较适配方式；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)明确将原声、原参考和去 filler 等变换纳入不同评价合同 |
| [Scaling Laws for Imitation Learning in NetHack v1](https://arxiv.org/pdf/2307.09423v1) | 2023-07-19 | 分开行为克隆损失和闭环回报，验证预算拟合的条件和局限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：游戏和示范者内估计，不以这组指数更换通用 scaling 解释 |

## 4. 证据与知识整合

[首批独立核验](../_sources/daily-20230720/INDEPENDENT_FIRST_BATCH.md)对照原榜、精确版本和代表排除。以下为必要证据；只实际整合 Llama 2 的跨轮监督边界到 Ch29，并已独立写后通过。

### [GEAR v1](https://arxiv.org/pdf/2307.08775v1)

§3.1–3.3、Fig. 2 区分小模型初答、任务与工具说明的语义相似、工具实际响应与初答的输出模式相容，以及最后大模型汇总。判选并非在所有执行之前：可解析的多个候选先被实际调用来取得响应。少用大模型做选配不等少调用工具，带副作用的动作不能继承此调用路径。Table 3 的 ASDiv 在同 GPT3davinci-003 后端设置下，GEAR 为 74.9、ART 为 86.7，但 grounding 系统不同，并非单因素对照。未验部署权限或端到端服务预算，仅保留日报。

### [PAC Neural Prediction Set v1](https://arxiv.org/pdf/2307.09254v1)

§2–3 先拟合依赖输入的集合阈值形状，再由独立校准样本选择偏置，对未来 i.i.d. 人口的集合误覆盖作 PAC 控制。概率涉及随机校准样本和总体错失事件，不是每个问题的条件置信度，也不跨分布。Table 1 的 50,000 条校准、五次拆分与 1% 目标只在该实验设置解释；LLaMA-7B 实测误覆盖 SPS 0.0082、NPS 0.0083，不能用集合平均变小宣称误覆盖也处处下降。分开报告真实输出落选后的覆盖损失、预测集合尺寸和标注口径；不将 token 级对照等同语义等价。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称)已分开校准留出、构造与实际覆盖。

### [ChatSpot v1](https://arxiv.org/html/2307.09474v1)

§3.2 将点/框作为可与文本配合的输入引用，不是由语言的一致性反推图像坐标。Table 1 COCO-1000 以 GT 框得到 48.8 AP，DINO 框得到 39.6 AP；GT 框另有 64.5 分类准确率，DINO 设置未报其对应准确率。Fig. 5 是对框坐标加噪的独立对照，不说明替换检测器只改一个参数。定位器、几何预处理和生成器都承担成本与失效路径；[Ch23 区域地址监督](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从长描述覆盖到区域地址监督)已有该分工，不从这组模型推出任意区域语义可解。

### [Overthinking the Truth v1](https://arxiv.org/pdf/2307.09476v1)

Fig. 4 对照正常文本分类示例与标签置换后的分层趋势，Table 1 分开后层 attention/MLP 干预，Table 2 再比较挑出的头与随机头。论文的 38.38% 是给定置换标签和任务的平均差距相对降幅，非准确率回升 38.38 个百分点；SICK 等设置存在反退。探针和局部因果干预只支持该输入、模型及层范围的解释，不能据此批准通用推理可靠性。不保存面向绕过的细节，不迁入 Books。

### [Llama 2 v1](https://arxiv.org/html/2307.09288v1)

§3.2.3 的拒绝采样从同一生成策略对每题取多个响应，以当轮奖励模型挑其中一个，再做监督更新；PPO 的训练采样读取更新后的策略。这里的一个响应与多个响应是论文这两个阶段的采样安排，不是 PPO 数学上只能每题采一道；V4 以前只做拒绝采样微调，后段以该 checkpoint 接 PPO 后再采样。Fig. 7 比的是代理中奖励最高值与中位数，不能外推独立偏好、任意大 `K` 或净训练成本。

§3.3 [Ghost Attention](https://arxiv.org/html/2307.09288v1#S3.SS3) 则换了监督数据：生成者看到每轮重复的持续指令；训练输入去掉除首轮外的重复，并将所有较早轮 token 的直接 loss 置零，包括中间 assistant 历史。最后一轮学硬目标，较早历史仍可见，不是同 prefix 两边匹配整个词表，不更改 attention kernel。附录 A.3.5/Table 30 的人工检查只问人设/兴趣属性，20 轮内、总计 <4048 tokens；论文未将人评延伸到更长或中途更换指令，不能从例子、最大 attention 图推安全指令可靠性。独立 [Meta PDF 日期核验](../_sources/daily-20230720/INDEPENDENT_FIRST_BATCH.md#247meta-原件的日期边界)已确认本窗。 Ch29 的实际写入通过[独立写后复核](../_sources/daily-20230720/FOLLOW_ON_INDEPENDENT.md#ch29-gatt-实际写后通过)。

### [Neural Algorithmic Reasoners v1](https://arxiv.org/pdf/2307.08874v1)

CS New #65。§4–5 用 Bellman-Ford 诊断小差值随层传播丢失、输入超范围失配，再将 hard max 改为软聚合或逐步衰减隐状态。CLRS-30 Table 2 是 5 次试验、4 倍图规模、固定 Triplet-GMPNN：两项合用只在 11/30 胜 baseline，单软聚合 15/30，未改基线自身有 11 项最好。误差类别不是通用深网因果，聚合和衰减也没有普遍单调性。

### [Online Multicalibration and Omniprediction v1](https://arxiv.org/pdf/2307.08999v1)

CS New #126。Thm.1.1/1.2 对指定比较函数类使用在线回归 oracle；有界线性类给出具体次线性序列结果，并区分更强 swap-omniprediction 与一般 omniprediction。Thm.1.3/1.4 给不同对象的速率障碍与可达界，不能把较强目标下的 lower bound 转给较弱目标，也不能把 oracle-efficient 当没有真实学习/更新成本。无 LLM 置信、个例覆盖或生产分布漂移验收。

### [TypeGen v1](https://arxiv.org/pdf/2307.09163v1)

CS New #195。§3/Figs. 4–5 先静态抽取目标变量的类型依赖图，只保可达片段，以人工类型例构造 in-context 输入；模型的自然语言解释和类型预测不替静态语义。Table IV 的 Top-1 Exact Match 按局部变量、参数和返回值拆分；原文 Table VII 的自身消融是另一项 Top-5 口径，全类型为 87.5，去代码切片 70.8、去 CoT Prompt 84.9。不能把切片信息的收益记为 CoT 收益，也不与有不同候选或训练条件的监督模型一一归因。仅作为一般类型建议证据；没有运行代码或生产正确性保证。

### [TrustDD v1](https://arxiv.org/pdf/2307.09165v1)

CS New #196。§4.1–4.2 在给定记忆预算下为域内与外部分布蒸馏两类结果，实外例不足则另用合成代理。Table 3 CIFAR10/高斯噪声 FPR95，DSA baseline 68.62、用真外样本 69.59、用代理 28.70；同一 DSA 表的 CIFAR100/Places365 行代理相对真外样本 FPR95 89.02 对 87.28，方向并不通用。Table 4 换成 TESLA 蒸馏，不混用。少标签不等少训练，人工污染不能代真实漂移覆盖。

### [SDS-CLIP v1](https://arxiv.org/pdf/2307.09233v1)

CS New #220。§5 对同 CLIP 骨干比较仅用 COCO 微调与加入扩散教师的约束，生成教师不驻留于同一推理输出回路。Table 2 ViT-B/32 的 VG-Relation .50→.53，与 COCO-Order .37→.36 异向；Table 1 不同变体也有子类退步。教师调用、额外训练和独立下游测量不能从新最高均值中省略。

### [MOCA v1](https://arxiv.org/pdf/2307.09361v1)

CS New #273。§3 以教师 token 更新 codebook，在被遮挡输入上用局部预测及跨视图全局预测一起验，非预测原像素。Table 1 ViT-B/16 深度 2、8-A100、总 batch 2048 的 partial decoding 为 9.00→8.15 分钟/epoch、30.4→23.0GB；Table 3 双 mask k-NN 71.8→74.4 需要 10.35 分钟、39.5GB。分开表示收益、训练显存与时间，不把训练的部分解码解释为量产推理优化。

### [Conditional Slot Attention v1](https://arxiv.org/pdf/2307.09437v1)

CS New #305。§3–4 从学习的条件分布采初始 slot、再做迭代注意以分配实例。Table 1 同 CoSA 系列，COCO ARI 的 cosine 35.55 对 DINOSAUR 28.40，Euclidean 27.04 低于基线，不是引入词典就提高。无监督属性也不能从词典键直接当自然语义标签；聚类、迭代读出和外部任务验收分开计费。

### [Pseudo Outlier Exposure v1](https://arxiv.org/pdf/2307.09455v1)

CS New #311。§3 先由 ID 数据构造近边界离群代理，再保留跨分布实际任务来验检测；Table 3 的 CLINC（论文表作 CLINIC）分两个距离设置、RoBERTa 五种子。固定打分的 POE+Maha 与 Maha 有局部改进，仍不能说任一训练法支配所有参照，例如 MCL+Maha 一侧 FPR 11.24 胜 POE+Maha 12.33。不将数据变换视为真实标签或线上安全保障。

### [Edit at Your Own Risk v2](https://arxiv.org/pdf/2303.00046v2)

CS Replace #437。v1 已把原任务与编辑任务漂移分开，也已有命名的 1-LI；v2 只采用 Fig.1 的比较呈现及附录 Fig.10/13 按损坏类型补的切片。固定 CLIP 在 KITTI 有晚层单层分支更好，MNIST/SVHN 的二维准确率比较通常全量微调更好；ImageNet-C 和 ImageNet-R 是不同 OOD 教具。保反例，不推出任何模型的最优层或局部编辑不破坏基座。

### [Evaluating Open-QA Evaluation v2](https://arxiv.org/pdf/2305.12421v2)

CS Replace #477。v1 已比较人工、词面和模型裁判；v2 §§4–5 Tables 4–6 把逐回答裁判一致性与各生成器最终排名分账。NQ 的人评 FiD 68.4 高于 ChatGPT-3.5 64.3，词匹配 56.1 则低于其 57.9；Table 5 对 NQ-BingChat 的 GPT-3.5 判分准确为 69.5，不把 Table 6 的总分读成相同统计。Table 4 标题内说明与数据列标顺序冲突，按列标、Table 6 与正文交叉核，保留此排版限制。问题清理、答案长度与二次标注会改变预算，不替独立真实任务。

### [Two Failures of Self-Consistency v2](https://arxiv.org/pdf/2305.14279v2)

CS Replace #480。v1 两类一致性已存在；v2 Fig.4 追加 GPT-4、davinci-001 和对照，App. A.4/Fig.5 改为报告所测算术题上准确性与 compositional consistency 正相关（v1 对更早四款 GPT 明写没有观察到明显线性关系；模型和测点不同）。受限任务的结构一致性不是多次解码投票，也不是内部推理忠实度；不能把平均 <50% 解释成每模型或每个点都失败。

### [LRFormer v2](https://arxiv.org/pdf/2306.06849v2)

CS Replace #491。相对无附录 v1，v2 App.A–B 给 LayerNorm 与其 LRSA 的导数界推导，App.C 明确 GP 分类头是可选分支，App.D/Table 7 补不同深度的图像训练配置。LayerNorm 的上界依赖 epsilon 与可学习尺度，LRSA 有输入与 query 范数出现在分母；式 (20) 后的估界未显式处理随输入变化的 query 范数，亦未说明零范数或统一正下界。不能把一段 Jacobian 界包装成任意输入的端到端校准证书。主表 ECE/NLL 是特定视觉模型和数据人口；不重收主实验或写入书中一般性校准保证。

### [A Mixed Policy for Math Problems v1](https://arxiv.org/pdf/2307.08767v1)

CS New #19。§§2–4 区分受监督语言目标和生成奖励。Table 1 GPT-2/GSM8K 20 epoch，纯监督 6.40%、加入普通奖励项 8.11%、本法 8.42%；后两项差额是 0.31 个百分点，不能把相对纯监督档的全部提升归新增控制。[较早作者工件](../_sources/daily-20230720/TAIL_INDEPENDENT.md#作者需回修)已列三组目标，绘图末轮的计数与本表不同，不是独立复验；本窗只收确版新增书面对照。训练目标、采样和工具均另计，不用这一数据证明跨题型泛化。

### [Learning to Sample Tasks for Meta Learning v1](https://arxiv.org/pdf/2307.08924v1)

CS New #89。§3–4 在同一 sampler 中联合用任务散度、熵近似和当前 learner 的难度重加权。Table 1 动机实验不支持越多样越好；Table 4 跨域 one-shot 的 Baseline++ 两测试，自适应 38.99/42.23、均匀 39.29/42.24。这两列均值未提高；额外任务构造和评分不能忽略。

### [Light-Weight PLG-ViT v1](https://arxiv.org/pdf/2307.09120v1)

CS New #176。§§II–III 从已有并联局部/全局结构重排低成本块和尺度，A/R 分别侧重质量与资源。Table II ImageNet 分类与 Table IV 的 NuScenes/FCOS3D 不是同一消费者；后者 R 24.4 mAP/214G FLOPs、A 28.1/232G，对 ResNet50 26.0/312G。较低算量不证明同等质量、相同硬件时钟或物理安全。

### [UniTabE v1](https://arxiv.org/pdf/2307.09249v1)

CS New #229。§3–5 将列名和不同类型格子映射到统一表格输入，缺失模拟覆盖整格。§6 Table 4 的数值 MAE 与文本 BLEU 分属不同消费者，DS 列数值 scratch .83、finetune .61，GPT-3 .69 另有不同接口。不能把联合差额归给单一遮掩机制或推到任意缺失人口。

### [Stability of Stochastic Optimization v3](https://arxiv.org/pdf/2206.07082v3)

CS Replace #384。v2 已有主定理，v3 Remark 5.9 只补明确边界：T 为 SGD 步数，n 为样本数，这里的非空稳定界需 T=o(n)；有放回取样不等每样本只用一次。不能借其他 one-pass 上界变成本文新结论，不推一般大模型最优停止步。

### [Limitations of Information-Theoretic Generalization Bounds v3](https://arxiv.org/pdf/2212.13556v3)

CS Replace #425。v3 App.E.1 明确纠正前版证明 Thm.17 的条件熵步骤：额外好事件并非观察变量的函数，不能加入条件并假定熵不变。新版构造基于实际观测的估计，再用错误概率界；主定理陈述未改。本文只用于讨论该优化泛化证明的资格，不作本领域之外的硬度或安全主张。

### [Scalable Coupling of Deep Learning with Logical Reasoning v2](https://arxiv.org/pdf/2305.07617v2)

CS Replace #469。App. B（PDF pp. 8–9）负伪对数似然的 v2 梯度在两个条件项上各补观测值匹配的指示函数，不匹配时该项导数为零。Definition 2 另明确只在未遮掩邻接代价和上定义 softmax，不是精确边缘化。两版机制仍相同，但采用旧导数式可能改实现。未发现支持此修正端到端增益的受控实验；不外推到一般语言推理。

### [Learned Scalable Video Coding v1](https://arxiv.org/pdf/2307.08978v1)

eess New #12 与 CS Cross #340 同一家族。§III 的基础层供固定 YOLOv5 后端读取，学习匹配教师的中间特征；增强层再利用基础帧和时序上下文做重建。§IV Table I 对 x265 的帧数加权 BD-Rate-mAP 为 −53.2%，短片 TVD −14.6% 与多个基线持平；Table II TVD 在完整码流的 BD-Rate-PSNR 为 +17.6%，只计增强码流的 −7.8% 不代表完整交付。§IV-E 的收看比例只用于相对 VVenC 的码率盈亏；编码时钟需另实测，不视作检测或端到端时延全面改善。

### [Adapting an ASR Foundation Model v1](https://arxiv.org/pdf/2307.09378v1)

CS New #287 与 eess Cross #53 同一家族。§3 Table 2 对同一参考示例的 Raw/Standard/Speech WER 为 0.50/0/0.33，表明预设规范化会改变被测问题。§4.3 Table 7 在 17h Linguaskill 调整后的 General 为原 Whisper 16.4、全量微调 8.1、软提示 8.9；插入从 1.3 升到 2.1/2.8，删除却大降。Table 8 也显示残词仍难恢复。说明评分需独立保留停顿和不流利，不等学习者能量化评价、不同语种迁移或生产可部署。

### [Scaling Laws for Imitation Learning in NetHack v1](https://arxiv.org/pdf/2307.09423v1)

CS New #301 与 stat Cross #34 同一家族。§4 Table 1 对 isoFLOP 拟合分开行为克隆监督损失和在线 rollout 回报：参数/样本指数分别约 .57/.43 和 .35/.65，95% 区间重叠，不能夸为严格系数差异。Table 2b 单训练种子 30M/115B 样本的行为克隆，在随机角色和指定 human monk 两种协议得分分别 2740/5218，未恢复约 10k 的目标示范者；Table 2a 更大模型达到人类平均的两组配置是从头 RL 的外推，不是更大 BC 或 RL 实测。固定超参、中途快照、数据生成、线上 rollout 和预算拟合均有限。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得各条所列原件后定点重开。

- 本窗早源保留：#97 MLP Fusion 有 PMLR 和 07-03 出版仓快照，#20 UPSCALE 有 [6 月 Apple 官文与 PMLR 同稿](../_sources/daily-20230720/FOLLOW_ON_INDEPENDENT.md#九个-new)。确有早技术披露，正式全文首次可取日期尚不能靠会期确定。只在取得可裁日的公开全文、编辑历史或本窗独立新增证据时定点恢复；不依赖它们作本窗技术正项、Books 或无遗漏断言。
- 窗外去重：#161 AoSE 在 [ReNeuIR 07-05 官方发布源](https://github.com/reneuir/reneuir-web/commit/b5b30f15259b7dfc39f34f4ae0686e20a483d6c4)已具名附完整正文。相同会议稿与本窗 v1 对照的核心式、复杂度和 Table 5 实际相符；7 月 19 日仍是 arXiv 榜日，不重收、不移日期或补写他日。
- 机构：Anthropic 两项可证本窗分发但不知完整正文首次公开；只以具时区原作者发布或横跨窗前后的同期正文重开。Llama 2 本窗有明确公开原件，除非有窗前同完整技术稿，不重查日期。其余机构的同窗技术日档或具名原稿按 §2 定点恢复；暂停源只在用户解除后重开，不能用替代入口。
- #457 另有[同实验表的编辑附件](../_sources/daily-20230720/DISCOVERY.md#后续主题与版本筛选停点)，只在取得可裁日的正式编辑历史或独立新增证据后恢复，当前不支持候选、Books 或无遗漏判断。

## 6. 复核

复核者：Feynman，非报告与 Ch29 写入作者。
结论：通过

[整日独立回执](../_sources/daily-20230720/FINAL_INDEPENDENT.md#日级判定)逐 ID 复核 27 个家族、14 个每日源的实际范围、实质版差和分层排除，确认具名早稿未重收、候选日期不移动。[Ch29 实写 POST](../_sources/daily-20230720/FOLLOW_ON_INDEPENDENT.md#ch29-gatt-实际写后通过)已通过。§5 外部缺口与采用结论隔离。单份 V3 结构和一致性校验通过。
