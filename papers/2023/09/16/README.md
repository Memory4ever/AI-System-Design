# Daily Research — 2023-09-16

**规范：** V3
**窗口：** 2023-09-15 ～ 2023-09-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:54:34+08:00

## 1. 结论

28 个候选家族完成分层处置。C-Pack 当日新增的是训练数据和技术报告，不重报 BGE 权重；Agents 的运行时路由不构成外部权限证明。llama.cpp 同窗的 draft 预算、离线量化转换、Baichuan 制品接入与 Metal 分派不能互借速度或兼容结论。Qwen-VL、涌现理论与 SIGE 只收重要版本差额，不采用涌现理论 v3 的新增乘积界。Books 只吸收历史处理效应与本次试验噪声应分别估计的代理指标设计；机构历史档及线性 VAE 的定量口径保留边界。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)在 09-13 Dublin 与 09-19 有记录，09-15 无 | 已检查 | 限公开 RSS |
| SRC-ANTHROPIC | [Research 升序第 1 页](https://www.anthropic.com/listing/research/sort-oldest/1)止于 08-08，[第 2 页](https://www.anthropic.com/listing/research/sort-oldest/2)起于 10-04；[News](https://www.anthropic.com/news?subjects=alignment)夹在 09-14 BCG 和 09-19 信托/政策之间 | 已检查 | 限实际带日目录和公告切片；同期 Research 精确 CDX 有效空 |
| SRC-GOOGLE-AI | [9 月官方博客页](https://research.google/blog/2023/09/) 09-15 唯一带日技术篇是 [MediaPipe FaceStylizer](https://research.google/blog/mediapipe-facestylizer-on-device-real-time-few-shot-face-stylization/)，增量见 §4；[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)跨 09-11/19；Google Publications 两个入口同期精确 CDX 有效空 | 受阻 | 不把博客当论文日目录或 SDK 发布；Google Research Publications 的同期日分段仍缺 |
| SRC-META-AI | [FAIR 出版目录第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)实际可读，附近为 09-12、09-19，无 09-15 日标；[具名长上下文作者页](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models)为 09-27 | 已检查 | 限公开的当前日期切片；不推断未索引发布 |
| SRC-QWEN | 有效文本 main 当窗两条是同一 HumanEval 文档命令纠正；VL master 展示前一日 #75，实筛窗内为空；四个 HF 权重卡提交列表均无当窗记录；[Qwen-VL v2](https://arxiv.org/abs/2308.12966v2)同窗 Replacement 新报告评测，见 §4 | 已检查 | 不外推到未覆盖的制品发布渠道 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)历史精确 CDX 有效空；[作者模型目录创建升序](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)现存两项起于 10-23/28 | 受阻 | 创建日期不是发布日；仅同期作者原件或官网档可恢复 |
| SRC-MOONSHOT | [有效 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)当窗空、无续页 | 受阻 | 不等于当期公开网站无发布 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 有效 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)当窗空、无续页；官方 Research 精确 CDX 有效空 | 受阻 | 尚需同期机构 Research 或具名作者发布 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)及页面实际 2023 API，US 论文 11/11、无续页，邻 09-09 AudioLDM 2 和 10-20 SALMONN；US/CN 技术博客的现行接口当年返回空 | 受阻 | 只完成现行 11 条论文的核查，未取到同期技术博客正文 |
| SRC-BAIDU-ERNIE | [有效 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)为空分组、无续页 | 受阻 | 后来的仓库不代当期技术博客 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://github.com/XiaomiMiMo/MiMo)此系列始于 2025 年 | 不适用 | 不外推其他项目 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、中文博客及早期 API 域名的历史精确 CDX 均有效空 | 受阻 | 需同期目录或可定日的具名技术原件 |
| SRC-ARXIV | [原榜 cs.CL](https://web.archive.org/web/20230915174838id_/https://arxiv.org/list/cs.CL/new)三段 Fri, 15 Sep 23；44 New/10 Cross/21 Replacement。[CS 总榜](https://web.archive.org/web/20230916120922id_/https://arxiv.org/list/cs/new) 312/73/188，做系统、模型、多模态与训练主题补检；另实读 [stat.ML 原分组](https://web.archive.org/web/20230916125227id_/https://arxiv.org/list/stat.ML/recent) 15 条 | 已检查 | 报三段结构与定向筛选，不将总榜全量视为逐条审阅或把交叉条目加总 |
| SRC-LLAMA-CPP | [主线精确窗](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-14T16%3A00%3A00Z&until=2023-09-15T16%3A00%3A00Z)有效 26 条、无续页，18 条在窗；同家族 #3006/#3115/#3009/#3168 实质变化见 §4，#2914/#2960 关闭依据见来源记录 | 已检查 | 静态确版，未构建或跑设备；不含边界后的 #3192 等 |

[本窗原件和排除](../_sources/daily-20230916/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sudden Drops in the Loss](https://arxiv.org/abs/2309.07311v1) | 2023-09-15 | 在训练演化中定位语法注意力，并做抑制干预区分学习动态与收敛后观察；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-WHY-MODELS-LEARN`，[Ch4 学习曲线能支持怎样的判断](../../../../books/part-01-worldview/04-why-models-learn.md#学习曲线能支持怎样的判断)；干预用于归因，不能把曲线当机制 |
| [Advancing Regular Language Reasoning in Linear Recurrent Neural Networks](https://arxiv.org/abs/2309.07412v1) | 2023-09-15 | 用输入条件化块对角转移扩大线性 RNN 的可表达转移，并测超训练长度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT`，[Ch22 状态读写与容量](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量)；固定维状态能力取决于可执行的状态转移 |
| [Multilingual LLM Evaluators](https://arxiv.org/abs/2309.07462v1) | 2023-09-15 | 以母语人评校准自动评价，核语言、任务和分档的评分偏差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 Judge Agreement 不是单一数字](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-agreement-不是单一数字)；人评基准、切片和偏差方向须分验 |
| [Tree of Uncertain Thoughts](https://arxiv.org/abs/2309.07694v1) | 2023-09-15 | 将局部模型不确定性引入全局搜索扩展决策，而非只估叶子答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：温度重复采样与重排在同权重小题上可对照，但缺等调用/等时的净收益，不改规划预算策略 |
| [ExpertQA](https://arxiv.org/abs/2309.07852v1) | 2023-09-15 | 用专家核验 claim 与引用绑定，分离答案事实性和引用可追溯性；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 从运行证据到逐项声明](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从运行证据到逐项声明先证明支持再估计置信)；真、支持与证据可靠度不同 |
| [Safety-Tuned LLaMAs](https://arxiv.org/abs/2309.07875v1) | 2023-09-15 | 调整安全示范占比同时检查适当拒答、常规能力与过度拒答；2 + 2 + 2 = 6，安全约束深入 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 交叉检查可答与应拒](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#输入是否可答与是否应当拒答要交叉检查)；训练混合比例只作实验条件 |
| [MMICL](https://arxiv.org/abs/2309.07915v1) | 2023-09-15 | 多图文交织和图像指代明确进入训练与推理协议，测试视觉线索是否被语言偏差掩盖；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 任务参考与当前观察分离](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#任务参考与当前观察不是同一种证据)；多图需保存身份、角色及读取关系 |
| [C-Pack](https://arxiv.org/abs/2309.07597v1) | 2023-09-15 | 官宣 C-MTP 数据及技术报告，披露通用中文 embedding 的成对数据组成、对比配方和消融；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 数据分布就是优化权重](../../../../books/part-04-training-system/27-data.md#数据分布就是优化权重)；数据配方、训练目标和评估人口须分别确定 |
| [Agents](https://arxiv.org/abs/2309.07870v1) | 2023-09-15 | SOP 把状态、可见组件与下一执行者的选择送入 runtime，而不是只列提示里的步骤；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 从目标到状态图](../../../../books/part-07-agent/79-planning.md#从目标到状态图)；路由、状态约束及授权不是一件事 |
| [MediaPipe FaceStylizer](https://research.google/blog/mediapipe-facestylizer-on-device-real-time-few-shot-face-stylization/) | 2023-09-15 | 在已有轻量生成器外披露人脸到 latent 的编码接口和分组件设备计时，区分训练监督与线上路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：面部风格化及具体设备的图到图案例，无通用多模态推理、SDK 上线或相同质量测量保证 |
| [Qwen-VL v2](https://arxiv.org/abs/2308.12966v2) | 2023-09-15 | 重要修订，不重复评分：同一家族补入 MME、SEED-Bench 与 few-shot 评估、调整对照披露；[早稿历史记录](../../08/26/README.md#2-来源覆盖)不移动 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 评估声明绑定完整对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)；评估人口/协议扩充不是制品或训练升级 |
| [A Latent Space Theory v3](https://arxiv.org/html/2304.09960v3) | 2023-09-15 | 重要修订，不重复评分：新增多条消息共同意图下的歧义乘积界；核得条件归一化反例，不采界 | 深入完成 | 仅报告：保留对这条 v3 命题的纠错，不外推多提示、语言理解或涌现的普遍机制 |
| [llama.cpp #3006](https://github.com/ggml-org/llama.cpp/pull/3006) | 2023-09-15 | 以验证结果更新草稿上限；同工程改量化制品生成、Baichuan 装载和 Metal 分派，分开归因；2 + 2 + 2 = 6，接口与兼容深入 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48 Verify Length](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数)；其余事件对照见 §4 |
| [Compressed Real Numbers for AI v1](https://arxiv.org/html/2309.07158v1) | 2023-09-15 | 将缩窄搬运与 FP32 乘加分开，估算寄存器内扩宽何时值回转换费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；模拟的 RISC-V GEMM 不替代真实设备验收 |
| [Mitigate Replication and Copying in Diffusion Models v1](https://arxiv.org/pdf/2309.07254v1) | 2023-09-15 | 将原 caption 特异度与视觉重复关联拆开干预，再分别测复制代理及生成质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；不由单距离分位批准隐私或去重策略 |
| [VerilogEval v1](https://arxiv.org/html/2309.07544v1) | 2023-09-15 | 将代码匹配改为带时序信号的可执行评价，并按题面来源和监督错配分层；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；有限 testbench 不等同形式等价或可综合 |
| [CoLLD v1](https://arxiv.org/pdf/2309.07707v1) | 2023-09-15 | 遮住学生输入，以教师中间 FFN 表示作逐层对比目标；同语音编码器家族比较损失、目标位置和结构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；局部蒸馏对照不能当通用低算力或多语等价 |
| [Ambiguity-Aware In-Context Learning v1](https://arxiv.org/html/2309.07900v1) | 2023-09-15 | 相似度之外按零样本竞争标签及训练候选误判挑示范，改变哪些近邻更值得占上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` Ch76；只作封闭标签 ICL 证据，不用示范作事实源 |
| [Beta Diffusion v1](https://arxiv.org/pdf/2309.07867v1) | 2023-09-15 | 把有界域约束写入乘性转移及两个方向 KL 的训练对照，而非依赖高斯后截断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；支持受限非高斯分支，不选通用默认 |
| [SIGE v4](https://arxiv.org/html/2211.02048v4) | 2023-09-15 | 重要修订：补 Apple MPS、LAION-5B 千图离线补洞和大编辑代价证据，不重报稀疏算法、不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；不以一次前向 MACs 减少替代端到端收益 |
| [In-Contextual Bias Suppression for Large Language Models v1](https://arxiv.org/html/2309.07251v1) | 2023-09-15 | 用反事实或中性描述前缀干预冻结模型的成对偏好，并分验任务代价；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 人口与行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)；成对偏好不能代实际任务表现 |
| [SwitchGPT v1](https://arxiv.org/html/2309.07623v1) | 2023-09-15 | 同训输出模态标签与适配下游模型的条件文本，区分路由正确与制品质效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING` Ch78；有限三模态的监督对照不改变结构校验或实际执行责任 |
| [Large-Vocabulary 3D Diffusion Model with Transformer v1](https://arxiv.org/html/2309.07920v1) | 2023-09-15 | 在 triplane 去噪中拆分平面内与跨平面读出，比较保留空间结构的代价与收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；限定该 triplane 拟合与类别条件，不改通用几何验收或资源选择 |
| [Hybrid Attention-based Encoder-decoder Model for Efficient Language Model Adaptation v1](https://arxiv.org/html/2309.07369v1) | 2023-09-15 | 用 CTC 对齐提供声学查询，使只读文字历史的 decoder 可单独做文本适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；适配收益与适配前通用集的跨架构差异分账，不据此替换任意声学或语言路径 |
| [Acceleration by Stepsize Hedging I: Multi-Step Descent and the Silver Stepsize Schedule v1](https://arxiv.org/html/2309.07879v1) | 2023-09-15 | 在光滑强凸精确 GD 下，以递归步长把早期常数改善扩展为条件数阶的部分加速；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；有限理论条件不支持更换大模型训练调度 |
| [A Fast Optimization View: Reformulating Single Layer Attention in LLM Based on Tensor and SVM Trick, and Solving It in Matrix Multiplication Time v1](https://arxiv.org/html/2309.07418v1) | 2023-09-15 | 对带正则的单层注意力回归，用张量结构与 sketch 近似 Hessian；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-TRANSFORMER-LAYER` Ch17；局部求解不等于多层训练或实际 kernel 改进 |
| [Dataset Size Dependence of Rate-Distortion Curve and Threshold of Posterior Collapse in Linear VAE v1](https://arxiv.org/pdf/2309.07663v1) | 2023-09-15 | 将线性 VAE 的 KL 权重与信号恢复、率失真分开，样本量轴的 v1 口径有冲突；2 + 1 + 2 = 5（纠错深入） | 争议 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；只留模型内诊断与确版冲突，不采用阈值、不入 Books |
| [Choosing a Proxy Metric from Past Experiments v1](https://arxiv.org/html/2309.07893v1) | 2023-09-15 | 用历史试验分离潜在处理效应和测量噪声，再按本次试验的噪声给代理定权；2 + 2 + 2 = 6，改变决策的 Books 写入深入 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 相关性代理](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口)加入两份协方差的区别及退回固定指标/直接读目标的条件 |

## 4. 证据与知识整合

### [Sudden Drops in the Loss](https://arxiv.org/abs/2309.07311v1)

[v1](https://arxiv.org/html/2309.07311v1) §2–4 在 BERT Base MLM 上以依存相邻词对的 attention 惩罚或鼓励 SAS，Wikipedia 段用自动依存解析作银标。图 3 的三种持续干预按三 seed 看 MLM loss、隐式依存准确率和 BLiMP：过早强化可较早改善、后期反退；持续抑制后仍有另一处 loss 变化。图 4–5 和表 1 又比较早期解除抑制，含解除后再训练同样步数的对照。可见依存结构与训练路径有关，但自动解析、有限数据与按 MLM loss 选超参不支持普遍阶段或生产训练方案。

### [Advancing Regular Language Reasoning in Linear Recurrent Neural Networks](https://arxiv.org/abs/2309.07412v1)

[v1](https://arxiv.org/html/2309.07412v1) Eq. (5)–(6) 把输入条件化转移限制在有范数约束的小块内，比固定/对角转移多出块内状态混合；块越大，同隐维下矩阵乘与 scan 越贵。表 1–2 的 Sum/EvenPair 从长度 40 测到 500，ModArith 取 39→499 且使用三层；与当时 LRNN 比较，用五次试验各自最高测试准确率。只支持所测形式任务及协议，既非保留所有历史，也非相同预算的开放域长上下文增益。

### [Multilingual LLM Evaluators](https://arxiv.org/abs/2309.07462v1)

[v1](https://arxiv.org/html/2309.07462v1) §3 列九个语言/locale，三类任务、五个指标；全量逾 7,000 条数据点，每条三人标注，且并非每个语言×任务都有样本。§4 图 6–10 用百分比一致率、相对人际一致率与分档分布，不是相关系数；日语、捷克语相对人际对照的差距较大，GPT-4 判分偏高。逐指标独立调用比一次合评更贴近人评但增加调用，细化说明不消除高分偏差；§3 的语言覆盖分类不包含真正低资源长尾，不能从脚本或整体平均推导普遍偏差。

### [Tree of Uncertain Thoughts](https://arxiv.org/abs/2309.07694v1)

[v1](https://arxiv.org/html/2309.07694v1) §3.2–3.3 的可见机制是按温度线性变化重复采样，用中间候选的局部不确定性参与全局排序；作者称受 Monte Carlo Dropout 启发，不能据此写成在推理网络层开启 dropout。§4 用 LLaMA-2-70B 复做基线；表 1–2 在相同报告树宽条件下报告 Game of 24 与 Mini Crosswords 改善，表 3 消融两模块，表 4 比较采样次数。主设每次 20 步采样使开销不同；相同权重和树宽不等于同生成调用、token 或时间预算，结果不能为普遍搜索节省背书。

### [ExpertQA](https://arxiv.org/abs/2309.07852v1)

[v1](https://arxiv.org/html/2309.07852v1) 图 1、§2–4、附录 A：484 位参与者，32 个领域、2,177 道由专家提出的问题；由专家对抽样系统答案分别判 claim 的事实性、是否应引用、证据是否支持及来源可信度，并能修订原回答。基线含纯生成、检索增强、事后补引；后者可为每句给出处，却仍常不完整支持，检索语料也会改变来源可靠度。§5 表 5 的 AutoAIS 对完整支持相对专家高精低召；不能用链接存在替代支持判断，也不能由该抽样基准授权实际高风险用答。

### [Safety-Tuned LLaMAs](https://arxiv.org/abs/2309.07875v1)

[v1](https://arxiv.org/html/2309.07875v1) §3–4、图 4–5 比较在 20,000 条通用指令上追加安全示范；500–1,000 条时在其有害输出评估中已明显下降。手评另比较追加 0、500、2,000 条，并用 XSTest 的正当请求捕捉词面相似引发的误拒，结合一般任务结果分验。增加示范可能降低有害输出却提高误拒；改变的是追加样本数、占比和训练暴露，不是等规模换样本的纯占比因果估计。不同人群、语料、SFT 基线或评分器都需重测，不把约 3% 视为上线阈值。

### [MMICL](https://arxiv.org/abs/2309.07915v1)

[v1](https://arxiv.org/html/2309.07915v1) §2.1–2.3 将图像专用指代 token 与图像表示位置绑定，MIC 以空间、逻辑、时间关系组织支持图和目标图，再做交织指令微调。§3.5 表 8 按图是否必要手分 ScienceQA-IMG；§3.6 表 9 对 BLIP2/InstructBLIP 两种大小比较有无第二阶段，多数任务改善但并非每个格子，且整个第二阶段被一起消融，不能只归因于专用 token。分组准确率相近不是逐例确用视觉的证明，不能承诺任意图片数、排列或视觉因果稳健性。

### [C-Pack](https://arxiv.org/abs/2309.07597v1)

[v1 §2.1–2.4、§3 表 1–4](https://arxiv.org/html/2309.07597v1)拆开 35 数据集/6 任务的 C-MTEB、约 1 亿训练 pairs 的 C-MTP 与已公开模型。预训练后以大批内负样本做通用对比，特定任务微调再加一条挖掘的难负例；表 3–4 识别数据和配方的受限消融，不能把模型规模与 embedding 维度同变的总体差异归因于参数量。作者 [发布史](https://github.com/FlagOpen/FlagEmbedding#news)明记 08-01 的 31 数据集版 C-MTEB、08-02/05 BGE 首批权重及 09-15 技术报告与训练数据。只计本日新增公开的数据/证据，不把 C-MTEB 起源或权重首发移日。

### [Agents](https://arxiv.org/abs/2309.07870v1)

[v1 §2–3、Code 2](https://arxiv.org/html/2309.07870v1)把 SOP 状态建模成各子任务可见的 prompt/tool components，先选状态与执行者，再推进 action 和环境；可用 LLM 随上下文选路由，某些工作流还能按行动结果追加状态。它确实改变了 runtime 的调度边界，但能选哪个组件不证明后端凭证、权限隔离或已提交动作可撤销。表 1 是功能清单，角色示例是可行性展示，不提供同调用量、同模型的受控成功率对照。入选的是运行时接口，不是通用可靠性或工具权限主张。

### [MediaPipe FaceStylizer](https://research.google/blog/mediapipe-facestylizer-on-device-real-time-few-shot-face-stylization/)

[6 月 BlazeStyleGAN 论文](https://openaccess.thecvf.com/content/CVPR2023W/ECV/html/Jia_BlazeStyleGAN_A_Real-Time_On-Device_StyleGAN_CVPRW_2023_paper.html)已披露低成本合成网络、训练期多级 RGB 辅头及推理仅留最后一头。本窗 Google 作者博客披露将 MobileNetV2 反演编码器接入生成器及按设备分模块计时；表内 iPhone 13 Pro 的 256 生成器和编码器分别 7.22/5.41 ms，不是从输入读取到渲染交付的整管线单测。作者在当日仍用将来时描述 MediaPipe Solutions 公开，因此不署成 SDK 当日已发布，也不以不同输出尺寸的 FLOPs 认证同质量提速。

### [Qwen-VL v2](https://arxiv.org/abs/2308.12966v2)

[v1 §4](https://arxiv.org/html/2308.12966v1)的开放式指令评价是英/中 TouchStone；[v2 §4、表 8–9](https://arxiv.org/html/2308.12966v2)增加四项 few-shot bench 的结果及 SEED-Bench、MME，汇总 TouchStone，另明确 ScienceQA 按备选项置信度作受约束预测。SEED-Bench 视频使用四帧采样，不能据此认证连续时序理解；MME 的分任务分值不能与 TouchStone 或 SEED-Bench 的分数当做统一前后测。本日能落的是新披露的评价协议和证据范围，不是新权重、训练增益或同协议复跑。与 [08-26](../../08/26/README.md#2-来源覆盖)记录的作者发布、论文 v1 是不同事件。

### [A Latent Space Theory v3](https://arxiv.org/html/2304.09960v3)

[v3 Proposition 1 与 Appendix A](https://arxiv.org/html/2304.09960v3#A1)对比 [v2](https://arxiv.org/html/2304.09960v2)：这次新增的具体主张是两条独立生成、共享意图的消息合并后，后验歧义至多为两个单条歧义的乘积。证明若把意图限制在相同的对角事件，就应按对角总概率重新归一化，不能把该条件前的同错概率当作归一化后的错误率。反例：二元意图、均匀先验；两条消息在给定意图下独立，观察到的信号在真、假意图下似然分别是 0.9 和 0.1。单条错误后验都是 0.1，两条错误后验却为 `0.01/(0.81+0.01) ≈ 0.0122 > 0.01`。它仍低于单条的 0.1；反例否定原乘积界，不否定补充独立证据可能有益。只审该修订，不把生成假设或三层合成语言实验上推到通用 LLM。

### [llama.cpp #3006](https://github.com/ggml-org/llama.cpp/pull/3006)

[确版](https://github.com/ggml-org/llama.cpp/commit/35f73049af6c676a106a5a990a819ae0bc3fcd7d.patch)在用满当前额度且全部接受时加 8（封顶 30），未用满但全接受时不变，有拒绝时减 1（保底 2）。它用前轮验证反馈改下一轮预算，target 仍拥有本轮采样与接受权。Ch48 已区分 proposal 决策、target 提交及完整轮次成本；未从历史示例推导需求分布下的最优上限或同服务负载提速。

[#3115](https://github.com/ggml-org/llama.cpp/commit/98311c427739e3b06527c3ce6b5c021ab6692740.patch)复用转换缓冲与 workers 容器、避免工作数组无用零初始化，仅是离线制品转换时延，不是推理低位 kernel 或端到端吞吐；[#3009](https://github.com/ggml-org/llama.cpp/commit/4c8643dd6ea1a163bc5979cb69c1e7ab0975bc93.patch)把 Baichuan 打包 QKV 拆分后写 GGUF，并用不同 runtime 图处理 32 层 7B 的 RoPE 与 40 层 13B 的 ALiBi。前者由 [Ch49 量化不自动加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)的阶段/速度区分承载，后者由 [Ch42 制品与执行身份](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#从-deployment-artifact-到执行身份)承载；转换成功也不证明所有 checkpoint 或设备可运行。

[#3168 主线确版](https://github.com/ggml-org/llama.cpp/commit/a51b68765799e75e17c7622f376bfbeb66f1bd70.patch)把 Metal fast matmul 的连续性条件换成不转置，显式传右操作数的 byte strides，并保留右侧 F32、Apple7、内维对齐等 guard；同时加入的是 F32 `GET_ROWS`，不是次日的 F32 matmul/matvec。PR 中的 concurrency 实验未留在合入差分。[Ch49 数值、接口与状态验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)已经要求校验实际布局和 fallback；未实跑 GPU、校验结果或测性能。

### [Compressed Real Numbers for AI v1](https://arxiv.org/html/2309.07158v1)

New #6，v1 §§IV–V/Fig. 12。传输和 cache 留低位数据，加载进向量寄存器后才扩到 binary32 执行 GEMM，省内存通路而不缩宽乘加。Vehave 模拟 RVV 指令轨迹，再用 MUSA 的变带宽、容量和转换延迟参数估算；图 12 的高速带宽／较大 cache 点中，转换延迟超过约 20 ns 后原优势可接近消失。不能拿作者选择的模拟矩阵条件替真实端侧 LLM 或精度回归；速度、寄存器占用、转换和浮点消费各计账。不用作 GPU Tensor Core 替代建议。

### [Mitigate Replication and Copying in Diffusion Models v1](https://arxiv.org/pdf/2309.07254v1)

New #32，v1 §§2.2、3、4/Tables 3–6。除了泛化 caption 的实验，图像混合在 latent 层做；文本侧另用 token 拼接或 embedding 加权。用 SSCD 相似度第 95 百分位作复制代理，FID 另报。同一微调配置中复制代理 0.662→0.374（相对降约 43.5%），不等于少复制了 43.5% 的图片；另一配置让代理降到 0.286，FID 却升到 60.767。改变 caption 也改变条件粒度，FID 不证明罕见细节仍能控制。文本改写、图像特征制备、微调与评估均计费，不从代理认证隐私。

### [VerilogEval v1](https://arxiv.org/html/2309.07544v1)

New #160，v1 §§II-C–D、III-B/Table IV、§IV。固定 testbench 的手工和随机激励与参考模块对比；时序电路按题检查上升沿和／或下降沿，组合电路在输入变化时检查。人工题面 156 与模型生成题面 143 是不同评价入口。CodeGen-2B-Verilog 在 machine 组中，配对正确的 SFT pass@1 为 35.9，对错配数据 21.4；pass@5 的错配 38.8 还低于原模型 46.0。不能从合成数据总量或某个 pass@k 推签全部题面；需支付生成、仿真和采样预算。有限仿真通过不证明综合成功、全输入等价或系统集成，只保训练标签配对与终态评价分账。

### [CoLLD v1](https://arxiv.org/pdf/2309.07707v1)

New #230，v1 §§2–3/Tables 1–2。学生从遮掩输入预测教师中间 FFN 向量的相对相似度，不是逐点最小化同层 L2。w2v-BERT 2.0 语音编码器、0.3B Large40 的 CoVoST2/FLEURS-101 平均 BLEU 30.1/17.3，同方案改 L2 为 28.5/16.2，换层输出目标为 28.7/16.4；1B 教师仍为 32.6/20.0。相同 0.3B 的 Large12/Large40，在 20 秒输入的 forward 估为 364.3/462.3 GMAC，不是端侧耗时。教师前向、语音数据、蒸馏和真实设备均单验，不据个别模型改变部署或多语承诺。

### [Ambiguity-Aware In-Context Learning v1](https://arxiv.org/html/2309.07900v1)

New #300，v1 §§3.1–3.4、4/Table 2。先用同一模型的 zero-shot label score 对查询圈出最竞争两个标签，再在相似训练样例内用已知训练标签和该模型的误判做筛选；不读目标题真标签。四条示范下 Flan-PaLM 2 M 的三数据集平均 macro-F1 45.6→49.8；L 的 EDOS 只加真标签约束为 62.6，再加误判筛选为 61.7，约束不是单调增益。报告三种顺序，不等三个独立模型；重复零样本打分、检索深度和标签存储另有费用。只保闭集示范选择反例，不能泛推开放问答或证据检索。

### [Beta Diffusion v1](https://arxiv.org/pdf/2309.07867v1)

New #286，同日 `stat.ML` 为同一份。v1 §§2–4、6/Tables 1–2 用缩放的 Beta 分布构造有界域前向与反向条件；交换 KL 两参数得到不同优化上界，不是事后 clip。CIFAR-10 同一 minibatch 288，NFE 50 的负 ELBO/KLUB FID 为 6.82/5.96；minibatch 512 的 NFE 20 则是 16.04/17.06，低步数可反转。Table 1 的跨论文 VP-EDM 1.97 与此处 Beta 3.06 并非同预算，且后者是高 NFE 读数。NFE 不等服务时延，值域合法不等细节或生成质量，留作受限过程分支。

### [SIGE v4](https://arxiv.org/html/2211.02048v4)

Replacement #436。与 [v3](https://arxiv.org/html/2211.02048v3)及 v4 Appendix E 对照，attention 的选择性计算、SD 路径和初步大编辑分析在 v3 已有；只采 v4 的 MPS 后端测量、扩展大编辑证据与千图离线补洞评估。§IV/Table I 的 1,000 张 LAION-5B 图被裁缩到 512×512、固定随机圆形遮挡 1–25% 后以 Stable Diffusion 补洞；平均单前向 805G→387G MACs，LPIPS 0.153→0.157，FID 27.2→26.8，两轴不同向。Table II 的 M1 Pro GPU 对照在 DDPM／PD／GauGAN 选例上用 FP32、batch 1、预热后平均，不是 Stable Diffusion/MPS 测时，也不能把 LAION 的 MACs 比值当全链时延。前态预计算、缓存显存、变更掩码和多轮实际操作均需验，不认质量完全等价或任何编辑幅度都获益。


### [In-Contextual Bias Suppression for Large Language Models v1](https://arxiv.org/html/2309.07251v1)

§§2–3 在 MPT-7B 与 OpenLLaMA-7B 的输入加反刻板示例或职业中性描述，不改权重。对 262 个英语 CrowS-Pairs 性别句对计算相对对数似然偏好（RBS），该量可变而成对排序不必翻转。图 1 的按困惑度排序在少量前缀时较随机排序有效，但继续增加前缀并不单调；图 2 的 OpenLLaMA 在 COPA 有约 5% 的任务表现下降。需要能取得似然和支付额外上下文；不由较低 RBS 外推自由生成、公平决策或跨语言效果。

### [SwitchGPT v1](https://arxiv.org/html/2309.07623v1)

§3 图 3 将模态标签与对应文字响应一起作为 LoRA 的监督，文字响应再作为固定图像或语音生成器的输入；不是首次用 LLM 调外部模型，也不是把非文本解码能力训练进 LLM。§4 表 1 在 2,400 条三模态验证指令上，模态准确率为 86.9%，高于所测 HuggingGPT 的 81.7%，低于 GPT-3.5-turbo 的 88.1%；语言 QA 与图像 FID 也不能合并成路由分。JSON 是训练约定而非运行时强制校验，仍须验格式、模态选择和对应制品；不认端到端多模态能力或等成本优势。

### [Large-Vocabulary 3D Diffusion Model with Transformer v1](https://arxiv.org/html/2309.07920v1)

§3.1 先用统一 decoder 拟合各对象的三张轴对齐特征平面；§3.2、图 3 在去噪中分平面内 self-attention 和共享权重的跨平面 attention，后者以目标面查询三面的 K/V。在相同 triplane 正则、归一化和跨面编码条件下，表 3 的普通 Transformer FID 为 52.35，也劣于只用跨面编码且不加 Transformer 的 39.13；跨面 Transformer 回到 25.36。支持先验结构要在实际 denoiser 中保留，不证明任意网格几何正确、等参数/等预算或一次前向即可生成。§5 仍报告每对象拟合约 3 分钟，复杂类别细节受限。

### [Hybrid Attention-based Encoder-decoder Model for Efficient Language Model Adaptation v1](https://arxiv.org/html/2309.07369v1)

§3.1 式 6–8 不再用原 decoder 状态直接产生声学查询，而取上一 token 的 CTC 高发射帧；decoder 因此只读 token 历史，其输出仍与声学分数联合。§3.2 将不同假设共享该 CTC 帧视作近似，不能据此证明完整声学分支与历史无关。§4 表 3 在适配集上平均 WER 由 HEAD 自身的 12.01 到 9.49，约 21% 相对下降；与 AED 浅融合的适配后 9.99 是另一对照，LibriSpeech 上仍是 3.86 对 3.83。通用集表 2 为适配前两模型的 HEAD 10.83、AED 10.56，不是适配导致退步；PPL 改善也不能代 WER。只保留可单独适配的同词表接口及适用边界。

### [Acceleration by Stepsize Hedging I: Multi-Step Descent and the Silver Stepsize Schedule v1](https://arxiv.org/html/2309.07879v1)

[2018 学位论文](https://dspace.mit.edu/entities/publication/896837e0-f4f8-4617-abf8-99857af967ff)已有时变步长与有限步部分加速，不作本日首次发现。v1 §1.1 Theorem 1.1、§3 新给显式递归步长；不改梯度方向，以一段多步收缩而非逐步最优来比较。对 1-强凸且 κ-光滑的目标、精确全梯度及 2 的幂次步数，过渡步数的条件数阶为 κ 的约 0.7864 次方；既不是总步数固定为该数，也不是 Nesterov 的平方根阶。随机梯度、非凸预训练与墙钟均非此证据。

### [A Fast Optimization View: Reformulating Single Layer Attention in LLM Based on Tensor and SVM Trick, and Solving It in Matrix Multiplication Time v1](https://arxiv.org/html/2309.07418v1)

§§4、13–14 将给定层输入与目标的归一化 softmax 回归写成自由矩阵 X（对应 `QK^T`）与 Y（对应 V）的优化，再以张量结构和 sketch 近似 Hessian 供 Newton 更新。这里只取条件化求解的增量：§9 的正则和块条件、§14.1 局部极小点的 Hessian 下界、Lipschitz 性及足够好的初始化都不能从标题省掉。复杂度包括 Hessian 构造与求解；自由 X 的局部回归不证明实际 Q、K 因子化的全局优化、随机训练或运行时提速。

### [Dataset Size Dependence of Rate-Distortion Curve and Threshold of Posterior Collapse in Linear VAE v1](https://arxiv.org/pdf/2309.07663v1)

§§3–5 在高维 spiked-covariance 数据、线性编码/解码及 replica 近似下，用与真信号重叠量区分信号恢复、拟合噪声和正则化解；图 1–3 是该模型及有限数值对照，不是深层 VAE 的定理。确版 v1 引言定义 α=N/P（维度/样本数），§5.3 却以大 α 解释更多数据；[2025 年 v2](https://arxiv.org/pdf/2309.07663v2)明确改用样本数/维度，只作冲突定位，不回填本日。可追查「KL 过强与加数据不是同一修复」，但不采用 v1 的样本量方向、数值阈值或率失真外推。仅在 v1 的推导和图轴能确立同一口径时重开定量判断，不进 Books。

### [Choosing a Proxy Metric from Past Experiments v1](https://arxiv.org/html/2309.07893v1)

§2 式 4–7 从近似同质的历史随机试验估潜在处理效应的协方差，再在本次试验的方差下选代理组合，故同一批候选指标在不同噪声下可有不同权重。§3 表 1 的 307 个 A/B 试验分层四折验证中，动态和固定组合的 proxy score 为 0.666/0.611，sensitivity 为 0.181/0.182，不能说两个量都增；两种固定基线还有不同的拟合目标，不把差额全归噪声调权。长期真实处理效应不可直接观察；把相关性目标推成少犯方向错误还依赖联合高斯、中心化等条件。Ch66 只补两份协方差与代理决策边界；写后复核确认未把代理拟合、灵敏度或相关性写成长期因果保证。

## 5. 缺口与下一步

- 本窗终态保留项：Google Research 出版目录只取得技术博客、DeepMind 当前日期切片与有效无结果的同期 CDX；DeepSeek、Moonshot、Z.ai、Seed 技术博客、ERNIE 和 MiniMax 只取得 §2 所列的有效项目切片、空历史索引或现行页面。缺同期官方目录或可定日的具名作者原件，不用于正面证据、不进入 Books、不支持无遗漏断言。恢复时只重开相应 §2 来源行及[当日记录](../_sources/daily-20230916/DISCOVERY.md#单日来源补查)。腾讯混元按授权暂停。
- 本窗终态保留：线性 VAE v1 的引言与 §5.3 样本量轴口径冲突，后出的 v2 不能定义本窗主张；只在确版推导和图轴能统一口径时重开 §4 的定量判断，不入 Books。PaLM 2 v2/v3 已核正文、表与图注无实质差分；不声称 PDF 文件或图像等同，取得能改变机制或评估的确版差分才重开。

## 6. 复核

复核者：Codex（对原稿 13 项）、Euler（首批七项及涌现理论 v3 的补证）、Leibniz（第二批八项及 Ch66 写后）；各复核者不复签自己的正文。

结论：通过

- 原始 CS 日期栏确为 09-15；C-Pack #178、Agents #287 都是 New，Qwen-VL #532 是 Replacement。FaceStylizer 原博客分列 iPhone 13 Pro 7.22/5.41 ms，且 SDK 发布仍是预告，未见把两分量误写成整体。llama.cpp #3168 在固定主线差分中确实把快速矩阵乘改判不转置并扩 `GET_ROWS`，不能等同于新增 F32 矩阵乘。“Safety-Tuned”仅核 20,000 基数、500/2,000 手评及过拒人群，追加配方不等同等规模比例消融；不提取题例。
- 原稿逐候选复核了语法注意力阶段干预、线性递归超长度、九 locale 口径、TouT 温度插值及 20 次采样、ExpertQA 的声明与引文、MMICL 的视觉指代，及工程四项静态差分。Seed 已限定为 US 论文 11/11；同期技术博客不判无发布。
- 首批七项复核收窄了复制研究的两条干预、Verilog 的 testbench 时序及 SIGE 两组平台证据；涌现理论 v3 的反例确版通过。第二批八项复核将 HEAD 通用集差异归到适配前比较，线性 VAE 隔离数值争议；Ch66 实际正文核过两份协方差、相关误差和降级路径。
- 分层检查的排除包括 eDKM v1/v2 的无机制差额、PaLM 2 与多模态幻觉文的确版文本差分、量子电路的验证目标、Qwen 文档纠错和 llama.cpp 的词表/CMake 对象边界；仅声明 [当日范围](../_sources/daily-20230916/DISCOVERY.md)，不把宽榜或机构缺档计成全面阴性。V3 结构校验另行通过。
