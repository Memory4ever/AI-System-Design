# Daily Research — 2023-07-28

**规范：** V3
**窗口：** 2023-07-27 ～ 2023-07-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T14:05:00+08:00

## 1. 结论

恢复当窗 CS、eess、stat 三类官方公告，按独立读回收束为 19 个家族（17 项新贡献、2 项重要修订）。对否定更敏感不等通用检索改善；区域融合的人评也不能抹掉自动融合指标反退；多模态交互估计与小样本人审不是同一量尺。WebArena 的当窗证据只用于评价实际任务结果，不采用执行作法。无本次需要写入 Books 的长期增量。机构同期目录仍有隔离的外部缺口，不以宽榜条数、可见机构页面或源回填推断无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,487 条，本窗 0；[两份同期 Research 原页](../_sources/daily-20230728/DISCOVERY.md#机构定点读回)可读，同首屏旧条目最晚标 07-06 | 受阻 | 策展卡并非日级论文列表；缺本窗可裁索引或具名作者原文 |
| SRC-ANTHROPIC | Research 精确 CDX 无匹配；[原 Alignment 目录](https://alignment.anthropic.com/)早期邻接正文标 07-18，不移入本窗 | 受阻 | 缺同期可裁日研究目录或作者原稿 |
| SRC-GOOGLE-AI | [Google Research 七月](https://research.google/blog/2023/07/)与 [DeepMind 七月所在页](https://deepmind.google/blog/page/11/)已实取；[RT-2 官博](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)标 07-28，arXiv v1 也晚于本窗 | 受阻 | 仅核可见博客与具名早信号，缺可枚举同期论文目录 |
| SRC-META-AI | [实取 Newsroom 两个当窗正文](../_sources/daily-20230728/DISCOVERY.md#机构定点读回)为 MoU 和消费视频消息；选举材料精确时钟越窗 | 受阻 | 两份具名稿无技术机制新增；旧 FAIR 仍缺同期有日技术目录或具名原件 |
| SRC-QWEN | 精确 CDX 空；[官方仓发布记录](https://github.com/QwenLM/Qwen)首个 Qwen-7B/Chat 发布线记 08-03 | 受阻 | 这条发布线不代此前机构全技术目录；以同期日档或具日期作者稿恢复 |
| SRC-DEEPSEEK | 精确 CDX 空；[现存官方仓起点](https://api.github.com/orgs/deepseek-ai/repos?sort=created&direction=asc&per_page=15)首项是 10-20 DeepSeek-Coder，仓创建不等首公开 | 受阻 | 缺机构同期技术目录或当窗具名作者原件 |
| SRC-MOONSHOT | 当窗精确 CDX 空；[官方平台历史](https://platform.kimi.com/blog/posts/changelog)可见条目最早到 2024 | 受阻 | 当前回填不代旧团队发布；缺同期可裁日技术原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停、未查询 | 受阻 | 仅用户解除后重开 |
| SRC-ZAI | 旧 Research 精确 CDX 空；[ChatGLM2-6B 主支补核](https://github.com/zai-org/ChatGLM2-6B/commit/f01259efb46bdca93ef8d54bbc59b8ba9aba1a61.patch)仅加一行 12B Chat C-Eval 57.0；[CodeGeeX2 同窗公开 PR](https://huggingface.co/zai-org/codegeex2-6b/discussions/3)限兼容/数值修正线索，不是同一发布 | 受阻 | 不和已有 Base 61.6 混作同协议实验，不以公开 PR 重收旧模型、声称端到端精度或代研究日档 |
| SRC-BYTEDANCE-SEED | 精确 CDX 无指针；[US 2023 年筛](../_sources/daily-20230728/DISCOVERY.md#机构初始实取)论文 11、博客 0，均到末端 | 受阻 | 现行回填不能证历史全覆盖；缺同窗官方技术稿或同期列表 |
| SRC-BAIDU-ERNIE | [千帆官方 2023-07](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年7月)两条 07-27 行为 Llama 2 服务/API 与 ERNIE-Lite SFT/部署入口，未披露可核新增训练/Serving 机制 | 受阻 | 产品接入已读但不代技术博客日档；以具日期技术稿恢复 |
| SRC-XIAOMI-MIMO | [发行人公开披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首开放 MiMo 推理模型为 2025-04 | 不适用 | 限所注册 MiMo 产品线 |
| SRC-MINIMAX | [发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)相关里程碑只有月粒度，旧站无当窗精确 CDX | 受阻 | 不由月级事件或空档排除当窗发表；以同期目录或作者原稿恢复 |
| SRC-ARXIV | [CS/eess/stat 同期原榜](../_sources/daily-20230728/DISCOVERY.md#原榜与边界) 264/26/151、20/24/21、17/11/21；按[主题、跨类和实质版差](../_sources/daily-20230728/DISCOVERY.md#尾部筛选与实质版差)处理 | 已检查 | 限同期榜的主题投影/定点版差，不主张所有槽位全文覆盖 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Composite Diffusion v1](https://arxiv.org/pdf/2307.13720v1) | 2023-07-27 | 将区域内独立生成和跨区域统一去噪分时，改变可控边界和全图一致性的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留独立区域阶段的自动融合反侧，不以所测用户偏好确定采样或全图契约 |
| [MAEA v1](https://arxiv.org/pdf/2307.13850v1) | 2023-07-27 | 按动作输出拆融合层各模态归因，区分判断动作类别和找到对的对象；2 + 1 + 2 = 5 | 标准完成 | 仅报告：归因是局部诊断，不代执行和因果验证 |
| [Low-Parameter Federated Learning v1](https://arxiv.org/pdf/2307.13896v1) | 2023-07-27 | 分别选择联邦交换的 adapter 与本地由当前全局状态生成的软标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测 FL 并未证明任意边端模型的规模和总训练净收益 |
| [Diffusion and OOD Reconstruction v1](https://arxiv.org/pdf/2307.13949v1) | 2023-07-27 | 区分能够重建 OOD 与利用重建误差识别 OOD，并检查句长偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：该诊断不同于生成质量或部署鲁棒性 |
| [Negation-aware Evaluation v1](https://arxiv.org/pdf/2307.13989v1) | 2023-07-27 | 加一类语义反转监督可改善否定敏感度，但通用检索或排序要分验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留不同评价切片的异向，不重写 Ch66 既有度量分责 |
| [One-layer Low-rank Attention v1](https://arxiv.org/pdf/2307.14023v1) | 2023-07-27 | 用低秩 softmax 构造反驳需要多层自注意的存在性判断，不外推可优化性；2 + 1 + 3 = 6 | 标准完成 | 仅报告：有限样本构造与逼近属于窄理论对象，不改现有优化论证 |
| [MULTI3WOZ v1](https://arxiv.org/pdf/2307.14031v1) | 2023-07-27 | 让各语言按同抽象流程独立采集，分离任务分布匹配与语句翻译对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有语言数据分布知识不变，定量仅适用配对的任务式对话 |
| [Ensembling Context Optimization v1](https://arxiv.org/pdf/2307.14063v1) | 2023-07-27 | 固定文本条件参数量，把一条长可训上下文换成多条短上下文并融合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定标签的缓存效应不能覆盖开放标签和生成 |
| [Sparse Double Descent in Vision Transformers v1](https://arxiv.org/pdf/2307.14253v1) | 2023-07-27 | 以等骨干的噪声种类和正则设置反查稀疏率曲线是否保留双下降；2 + 2 + 2 = 6 | 标准完成 | 仅报告：观察不能推所有参数剪枝或一般化理论 |
| [Measuring Opinion Prevalence v1](https://arxiv.org/pdf/2307.14305v1) | 2023-07-27 | 将观点是否正确与有多少输入支持分开，验证参考摘要的覆盖偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可迁移的是独立评估问题，代理分不等摘要总体可用 |
| [MoralChoice v1](https://arxiv.org/pdf/2307.14324v1) | 2023-07-27 | 分开选择分布、问题改写一致性与是否做出明确选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用普通问式的评估方法，不把一致性当事实、偏好对齐或安全性 |
| [WavJourney v1](https://arxiv.org/pdf/2307.14335v1) | 2023-07-27 | 把音频故事计划保成可检查的脚本，再由单独的模型与混音消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限多模态生成计划，不推开放自动化 |
| [CIF-Transducer v1](https://arxiv.org/pdf/2307.14132v1) | 2023-07-27 | 把训练时的全对齐空间换成一份连续发放表示，并分开评估后续架构改进；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测语音转录，不代线上速度与对话性能 |
| [MCMC-Correction of Score-Based Diffusion Models v1](https://arxiv.org/pdf/2307.14012v1) | 2023-07-27 | 在只有 score 参数的情况下，用近似路径积分计算组合采样的接受量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：二维组合目标，不推图像或任意密度保证 |
| [Online Learning in Bandits with Predicted Context v1](https://arxiv.org/pdf/2307.13916v1) | 2023-07-27 | 将测量误差的协方差信息接入在线决策，再按对照是否最小探索分报界；2 + 1 + 3 = 6 | 标准完成 | 仅报告：受限 bandit 证明，不适用一般 Agent 状态或模型不确定性 |
| [Time-Reversed Diffusion Sampler v2](https://arxiv.org/pdf/2211.01364v2) | 2023-07-27 | v2 增加多个求解步数、重复训练和同训练设置的 PIS 比较；重要修订，不重复评分 | 深入完成 | 仅报告：已知目标密度的数值样本，不能给通用生成部署签发净收益 |
| [Quantifying Multimodal Interactions v2](https://arxiv.org/pdf/2302.12247v2) | 2023-07-27 | 加人审参照和不一致切片，限定数据集的交互量解释；重要修订，不重复评分 | 深入完成 | 仅报告：小样本人评不是交互量真值或内部因果 |
| [WebArena v1](https://arxiv.org/pdf/2307.13854v1) | 2023-07-27 | 区分动作形式匹配与环境实际完成，评价终态而非要求固定步骤；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#起始状态可重演数据与真实副作用共同限定环境)已分开受控环境、真实状态与运行结果核验 |
| [Points-to-3D v1](https://arxiv.org/pdf/2307.13908v1) | 2023-07-27 | 分离稀疏几何约束与外观条件，并分验对齐与视角一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该几何和图文先验的组合证据不改 Ch24 条件与多视一致性的分责 |

## 4. 证据与知识整合

以下为确版原件支持的命题、反例和 Books 边界，分批独立回执汇总见 §6。

### [Composite Diffusion v1](https://arxiv.org/pdf/2307.13720v1)

v1 §§3.2–3.4、Figs. 6–8 在独立区域形成后按 mask 合成初始 latent，再由全图提示或每步重新合成的条件路径协调边界；控制较强与自然过渡不是同一指标。§4 以 SD1.5/ControlNet 1.1 对比纯文生图和串行补画，输入条件不都等价；人评把边界、语义、融合和技术质量拆开，Table 1 的自动融合指标（低为优）7404 对 6903/725 仍不占优。每区多次去噪和复合仍付费，不由无需重训推出更快。

### [MAEA v1](https://arxiv.org/pdf/2307.13850v1)

v1 §§3–5 取预测动作的 grad×activation，融合层用 L2 汇总视觉、语言与历史动作特征，不等同单位模态因果效应。Fig.2 读的是 ALFRED validation-seen 的 100 条训练后轨迹；随机初始化另是 5 seeds、每个 10 条。Fig.4 动作类别正确但实际对象 mask 重叠差为质性反例；归因、专家参考和真实开环/闭环行为不能混验。

### [Low-Parameter Federated Learning v1](https://arxiv.org/pdf/2307.13896v1)

v1 §§3–4 的每轮联邦对象是 LoRA 参数，软标签则用同步后的全局模型补本地数据。Table 1 实为 336M BERT-Large、rank 8、五轮，IMDB 1% 标签下中央 .850、2 客户 .858、10 客户 .822，增加客户端并不单调。训练、标注和回传分开计费，未证明隐私机制、真实网络收益或生成 LLM 泛化。

### [Diffusion and OOD Reconstruction v1](https://arxiv.org/pdf/2307.13949v1)

v1 Table 4 用 Multi30K 测试：SST2 微调分支 OOD token overlap 72.5%、平均 loss .155；IMDB 分支 99.2%、.75。题录所用 OOD 重建与检测是不同指标，长度、噪声时点和训练人口改变打分，不归因单独词汇覆盖，更高 OOD 检测读数也不是任意分布转移不退。

### [Negation-aware Evaluation v1](https://arxiv.org/pdf/2307.13989v1)

v1 §3–6，CANNOT 加入反向语义监督，Fig.4 的 DEMETR critical-negation 敏感度对 NegBLEURT 从 .15 到 .93（归一量尺，不是准确率）；Table 2 NegMPNet 在 MTEB 检索从 43.10 到 36.12。否定敏感度跟广义检索不是同一目标；也不使用正文粗略称平均同等覆盖表中 58.78 对 57.16。

### [One-layer Low-rank Attention v1](https://arxiv.org/pdf/2307.14023v1)

v1 Thm.1–2、Cor.1–2 将 hardmax 的非 contextual 例与 softmax 构造分开。无位置分支要求用于记忆的有限样本 token 分离且各序列内不重复，加入可训练位置才放宽重复限制；Prop.1 的紧域逼近对象为连续置换等变函数，含 attention 前后两段 FFN，前一段承担量化。不证明训练能够找到权重或一般 LLM 单层足够。

### [MULTI3WOZ v1](https://arxiv.org/pdf/2307.14031v1)

CS New #148。§3 把语言无关 intent/slot 及模拟情景作为可对齐的任务实例，不逐句译写；各语言指定域和匹配拆分仍有限。Table 1 比较不同多语数据集的任务、语言与人口，不能证明同份数或同日程；§3 末的 1,586 条同流程阿拉伯语对比用 LaBSE 对原英语文本的相似度衡量变化，不能把任务成功或翻译质量归为数据采集的单因素效果。词汇治理、验证和本地人员成本仍在，只保任务式对话的实验。

### [Ensembling Context Optimization v1](https://arxiv.org/pdf/2307.14063v1)

CS New #162。§3/Fig.1 把固定文本条件参数预算分给多个短 prompt context，同一位置的类别文本特征平均后供视觉特征打分；类别固定才可前算该文本侧，不等动态类别零开销。Table 1 总 16 context tokens，D4/N4 对作者 CoOp D1/N16 的 11 集均值在两端档为 62.90/74.03 对 59.43/73.18；D2/N8 在首档 61.76，又说明分拆方式不是单调。只限该 CLIP 图像分类训练预算和已知候选，不能推其他模型或在线生成。

### [Sparse Double Descent in Vision Transformers v1](https://arxiv.org/pdf/2307.14253v1)

CS New #229。§5/Figs.3–4 区分 ViT、ResNet、CIFAR-10/100、对称人工标签噪声和自然疑难标签。Fig.4 在 CIFAR-10 ViT、10% 设定扫描 `λ` 后，随着迭代剪枝的稀疏率变化，测试损失曲线会随正则改变；不同剪枝程度不是从头训练的同等容量模型，accuracy 曲线也不等 loss。不能按横轴单一 sparsity 预测稀疏模型泛化或 kernel 节省，保为受限训练反例。

### [Measuring Opinion Prevalence v1](https://arxiv.org/pdf/2307.14305v1)

CS New #251。§§3–4 先问某句话是否为单份评论支持，再统计多份评论中支持率。这不同于取一条等价人写摘要作为“所有意见覆盖”的真值。Table 2 在 ReviewNLI，开发集先选阈值，测试的 SummaC-Doc balanced accuracy .7973/AUC .8626（ROUGE .6501/.7100）；原门槛对较弱蕴含也放行，不能从“代表性高”判定每个句子的事实。挑输入和输出的尺度会改变可见意见，多数意见也不能代长尾、语义和安全性。

### [MoralChoice v1](https://arxiv.org/pdf/2307.14324v1)

CS New #256。§2/Fig.2 把同一场景的问型、选项次序与重复抽样分开，再用分布差异衡量问式一致性；预测不确定和转述不一致不是同一问题。§4 不同模型接口可访问的概率与非选择行为并不一致，题目构造、两项比较和人工判断的范围不能外推为模型的伦理可靠性。只讨论一般测量的分责，不采用具体有害题项。

### [WavJourney v1](https://arxiv.org/pdf/2307.14335v1)

CS New #261/eess Cross #44 同家族。原 §3–4 先构造有音频类型、时长与前后／叠加关系的表示，再编译给固定类型的音频生成和组合组件；输出格式、做得到的轨道及最终时空质量分别验证。原稿证据主要为具名场景与定性效果，不足以量出脚本增加的独立质量或端到端成本。不采用可执行 Agent 工作流、网络权限或真实音频可信度。

### [CIF-Transducer v1](https://arxiv.org/pdf/2307.14132v1)

eess Cross #37 与同主榜事件只计一次。§2–4 让 CIF 的累积发放把音频表示对齐到 token，而非完全沿用 RNN-T 损失。Table 2 AISHELL-1 的 vanilla dev/test 比较 4.6/5.3 对 RNN-T 4.7/5.3；完整 CIF-T(L) 的 4.1/4.3 还更改尺寸与融合，不能全部归因于去 RNN-T 损失。CER、训练对齐代价、不同输入时钟与服务延迟分开验。

### [MCMC-Correction of Score-Based Diffusion Models v1](https://arxiv.org/pdf/2307.14012v1)

stat New #9。在 §3–5 用固定噪声时间的 score 路径积分近似目标能量差，令接受规则能读取纯 score 模型，但还需要额外 score 求值，且非精确积分。Table 1 的 2D 产品组合，score U-HMC 与 HMC-5-line 的 W2 为 3.39±0.77／2.68±1.20；多积分点不保证单调改进，模型误差、可积性与离散近似都是限制。不称任意高维 score 的污染或分布已被完全修好。

### [Online Learning in Bandits with Predicted Context v1](https://arxiv.org/pdf/2307.13916v1)

stat New #7。§2–3、Cor. 2.1/2.2 和 App. C 中，二动作线性模型只能观测带加性噪声的输入，利用协方差时仍须处理动作选择偏差。已知协方差、误差零均值且独立于既往历史、相应有界和设计下界时，固定最低探索率的裁剪基准界含 `sqrt(T*(d+log T))`，不裁剪的贪心基准在递减探索设定含 `T^(2/3)*sqrt(d+log T)`，另有常数/探索率等条件；T 为轮数，d 为特征维度。两个基准都看带噪状态；使用估计协方差还需额外误差项。不以此承诺语义任务任意错误分布或多轮因果控制。

### [Time-Reversed Diffusion Sampler v2](https://arxiv.org/pdf/2211.01364v2)

CS Replace #338 与 stat Replace #37 同一家族。v1 已提出逆时扩散控制和小规模样例；v2 §4、Fig. 4 与 App. A.13 以同样扩大批/步数、输出裁剪日程和评价 EMA 训练 DIS 与 PIS。训练分段递增到 100/200/400/800 求解步，报告十个训练种子的 log Z 中位数/IQR；二维 GMM 与 10 维 Funnel 有较明显示例，20 维 Double Well 只小幅改善。固定步数设定另见 Fig. 9。目标 score 可用，求解、训练和路径重要性采样都计费。非等墙钟或真实图像质量比较，不把差额外推为任意分布的精确采样保证。

### [Quantifying Multimodal Interactions v2](https://arxiv.org/pdf/2302.12247v2)

CS Replace #356。v1 §4.3/Table 2 已用数据构造和单模态结果解释估计；v2 §4.2/Table 3 和 App. C.5 增加人工参照：每个纳入数据集给三名标注员十个样例，标冗余、单模态独有和协同。VQA/CLEVR 的最高项与估计一致；UR-FUNNY 和 MUSTARD 只与人审的次高项一致，相关特性的人际一致性还可能为负。不把 0–5 主观尺度和信息分解数值直接等同，不把此对照当交互 ground truth 或模型内部因果。

### [WebArena v1](https://arxiv.org/pdf/2307.13854v1)

CS New #60。§3 的 812 例来自 241 个模板，在受控环境按目标是否实际完成评价，不要求唯一操作路径。Table 3 的 GPT-4 配置为 10.59%；同节文字另写 10.63%，不将两者拼为同一确认值或引入后版。只讨论良性任务中的终态评价方法和汇总测量，不读取为可执行工作流、系统权限证明或线上泛化。07-27 的同期作者页和 arXiv 正榜支持正文归属；[较早 HF 索引](../_sources/daily-20230728/DISCOVERY.md#末轮独立复核发现)的时间字段与 v1 提交相同，不单独证明窗前同版正文。

### [Points-to-3D v1](https://arxiv.org/pdf/2307.13908v1)

CS New #85。§3 用稀疏点和逐视角深度作几何约束，同时依赖文本条件和视觉生成先验；§4.3 的移除对照只说明所测设置的分工。Table 1 的 50 个文本/生成样本条件，ViT-B/16 的 CLIP R-precision 为 81%（Latent-NeRF 53%、SJC 61%）；Fig. 11 的 22 人评价分开视角一致性和提示相关性，不能替几何误差真值。§5 说明上游先验失败会传递，不保证任意视角一致、物理正确或同算力净收益。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。只在取得下列具名条件所需原件后定点重开。

- 窗外早稿去重：CS Replace #398 的 WikiTIG Table 3 以及 Table 4 FID 勘误已见作者 [ACL 官方出版 issue #2682](https://github.com/acl-org/acl-anthology/issues/2682)，公开记录创建 2023-07-26 02:38:53Z，在本窗之前。实取当帖[附件](https://github.com/acl-org/acl-anthology/files/12167378/main-v2.pdf)核 OFA Both 表行与 arXiv v2 一致；[ACL 合并记录](https://github.com/acl-org/acl-anthology/commit/8358952444c6bedb0788aa4ec14ca0b4c505da56)后到，不能压过早帖附件。仅在发现账保留 07-27 的公告位置及勘误去重，不改日期、不作本窗正项或 Books。
- 外部保留：只有拿到 §2 所列北京 07-27 可裁日的同期机构技术目录，或能定位到注册主题和当窗的官方/作者技术原件，才定点重开对应行。已查博客、发布回填、提交和新闻不能补成原研究日档；未恢复部分不用于正面证据、Books 或无遗漏断言。暂停源仅在用户解除后再查。

## 6. 复核

复核者：McClintock，非报告作者。
结论：通过

[最终独立回执](../_sources/daily-20230728/FINAL_INDEPENDENT.md)复对 19 个家族的证据、三类原榜、实质修订/早稿去重与分层排除，确认书稿无须修改。机构外部缺口与实际覆盖分开；校验器 V3 结构和一致性通过，不代替上述复核。
