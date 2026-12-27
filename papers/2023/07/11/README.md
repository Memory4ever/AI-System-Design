# Daily Research — 2023-07-11

**规范：** V3
**窗口：** 2023-07-10 ～ 2023-07-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T21:08:27+08:00

## 1. 结论

本窗周一 arXiv 三组 207 / 30 / 168 是原榜出现数。保留 31 个家族：26 个首次公告、5 个重要修订；不是把整榜或八个 ACL 旧家族算新候选。新增证据包括量化精度与真实执行分开验、局部视觉与多机器人接口的独立边界、以及用户提示和规划代理的反例。机构未增加候选；无法裁到本窗的旧档明确隔离。候选、QIGen/ITA 修正、机构范围均已独立复核；无 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,481 条无本窗日期；[当日机构回执](../_sources/daily-20230711/INSTITUTIONS.md)核 07-06 与 07-14 两个旧 Research 索引，无 07-10 技术项。 | 已检查 | 限 RSS 与实际回放范围。 |
| SRC-ANTHROPIC | [当窗首页](https://web.archive.org/web/20230710104804id_/https://www.anthropic.com/)与[07-11 Research 回放](https://web.archive.org/web/20230711191335id_/https://www.anthropic.com/research)只显示更早研究条目；[Claude 2](https://www.anthropic.com/news/claude-2)是 07-11，非本窗。 | 已检查 | 当窗首页、历史 Research/News 索引及具名发布，不称全站零发布。 |
| SRC-GOOGLE-AI | [非作者机构点检](../_sources/daily-20230711/DISCOVERY.md#机构切片)：Google Research 7 月档 9 张卡；窗内 ACL 总览中的 8 个具名技术家族均为既有材料，无新版本或方法/评价差额。DeepMind 官方新闻第 11 页有邻接日期，无窗内相关新增。 | 受阻 | Google Research 原 Publications 同窗 CDX 为空，现代 DeepMind Publications 是选编；只隔离论文目录缺口，不推断历史零发布。 |
| SRC-META-AI | [当日机构回执](../_sources/daily-20230711/INSTITUTIONS.md)核 07-01 旧 Blog 与窗后 Research 精选；CM3leon 07-14、Llama 2 07-18，非本窗。 | 受阻 | 需能裁到 07-10 的旧 FAIR/Research 日期目录或作者具日原发。 |
| SRC-QWEN | [作者发布矩阵](https://qwenlm.github.io/zh/blog/qwen/)与 HF 制品证实 7B/7B-Chat 在 08-03，通义千问机构公告在 04-11。 | 已检查 | 限公开技术和具名版本；不推断全部服务变动。 |
| SRC-DEEPSEEK | [作者 HF](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=3&full=true)的升序首三仓均在 10 月。 | 受阻 | 缺 07-10 旧 Research 或具日作者原件；仓创建不能代机构公开目录。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)首屏最早 2024-05-29，旧平台博客回放线索最早能定位到 2024。 | 受阻 | 缺当日平台和作者具日原发；不用晚目录算零。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问或启用备用入口。 | 受阻 | 用户解除暂停后才恢复。 |
| SRC-ZAI | [两代作者仓与 Research 核对](../_sources/daily-20230711/INSTITUTIONS.md)找出相邻两条 07-11 主分支更新，本窗无提交；现代 Research 首屏只到 2025。 | 受阻 | 需同期 Research 档或具日原发；主分支不代发布时间。 |
| SRC-BYTEDANCE-SEED | [官方目录](../_sources/daily-20230711/INSTITUTIONS.md)的 2023 英文论文 10+1 条，博客 0 条，均到实际分页终点，无本窗条目。 | 已检查 | 仅当前 Seed 回填索引；目录日期不等首次公开。 |
| SRC-BAIDU-ERNIE | [技术博客与 `develop` 回执](../_sources/daily-20230711/INSTITUTIONS.md)无可定日的本窗项；机构明确 ERNIE 3.5 在 05 月升级。 | 受阻 | 需当期技术博客、历史分支或具日作者原件；不以空分支报零。 |
| SRC-XIAOMI-MIMO | [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个 MiMo 开放推理模型为 2025-04。 | 不适用 | 只对这一具名模型线。 |
| SRC-MINIMAX | [发行人主要里程碑 PDF 第 212 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)：abab5.5 05 月、Talkie 06 月；现代 Blog 未及 2023。 | 受阻 | 缺可裁到 07-10 的同期技术发布档；月粒度不报日级零。 |
| SRC-ARXIV | [原榜](../_sources/daily-20230711/DISCOVERY.md#同期公告)三组 207 / 30 / 168；[主线主题与 Cross](../_sources/daily-20230711/TOPICS.md)定点筛选，[17 个实际版本差额](../_sources/daily-20230711/REVISIONS.md)保留 5。 | 已检查 | 整榜是发现入口，不是逐项全文队列；受限原件不打开，机构覆盖另计。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Teaching Arithmetic to Small Transformers v1](https://arxiv.org/html/2307.03381v1#S12) | 2023-07-10 | 同一算术目标改变输出顺序与中间监督后，训练有效样本数变了，但仍可能不能跨 digits 长度泛化。2 + 1 + 3 = 6 | 标准完成 | 仅报告：Ch8 已分算法证据与有限迁移，保留受控反例 |
| [One Step of Gradient Descent v1](https://arxiv.org/html/2307.03576v1#S3) | 2023-07-10 | 将“存在可表达构造”推进到给定单层模型类的全部最优解的预测行为。2 + 1 + 3 = 6 | 标准完成 | 仅报告：指定模型类与预训练人口内的理论机制，不证明一般 Transformer 或优化器收敛 |
| [QIGen v1](https://arxiv.org/html/2307.03738v1#S4) | 2023-07-10 | CPU 低比特生成按寄存器容量与缓存选择不同级别的 GEMV block，分开形式、不同比特和真实工作点。2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期 AVX2 量化与代码生成联合比较，Ch49 已区分低比特驻留与执行支持 |
| [Contextual Valence Evaluation v1](https://arxiv.org/html/2307.03360v1#S4) | 2023-07-10 | 先在指定层校验词汇情感方向，再测同一目标词在交叉上下文中的关联；两个测量层不能互代。2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语模板和表示探针的受限证据，不作线上输出验收 |
| [Distilled Pruning v1](https://arxiv.org/html/2307.03364v1#S3) | 2023-07-10 | 蒸馏集只用于搜稀疏 mask，原训练集仍验 mask；搜索、数据制备和最终训练分账。2 + 2 + 2 = 6 | 标准完成 | 仅报告：小图像网络上的稀疏搜索案例，未证实可迁移到大模型的净收益 |
| [LLMs in Learning on Graphs v1](https://arxiv.org/html/2307.03393v1#S4) | 2023-07-10 | 节点文字编码、显式图拓扑与 LLM 直接分类是不同消费接口，在相同图任务里表现与代价并不一致。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限节点分类比较，不把图数据当作通用检索或推理结论 |
| [GCPC v1](https://arxiv.org/html/2307.03406v1#S3) | 2023-07-10 | 目标条件未来预测蒸馏进 latent bottleneck，部署策略不再要求逐步生成显式未来。2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线控制实验，不认证动作反事实或显式 planner 替代 |
| [TBGC v1](https://arxiv.org/pdf/2307.03465v1#page=3) | 2023-07-10 | 将任务分别裁剪与共享 backbone 梯度范数重标分成两个干预，而非一项 global clip。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定多任务视觉赛道内的消融，未改变一般训练优化设计 |
| [ITA v1](https://arxiv.org/html/2307.03493v1#S4) | 2023-07-10 | 把 base-2 整数归一、分段 running max/分母和倒数调度联合映射到低比特 attention 数据流。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 分开归一状态、数值精度和目标执行；保留早期 ASIC 估算口径 |
| [SpawnNet v1](https://arxiv.org/html/2307.03567v1#S3) | 2023-07-10 | 冻结视觉主干不等只用全局向量；策略支路查询多层空间特征，并付出额外消费开销。2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定操作任务的局部冻结主干对照，未证明可泛化的实时控制收益 |
| [GPT4RoI v1](https://arxiv.org/html/2307.03601v1#S3) | 2023-07-10 | 用户框不只是文字坐标；保留整图序列，按显式引用槽替换为多层 RoI 特征。2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期具体接口与定性反例，不把 v2 定量数据倒灌为长期证据 |
| [Decomposing the Generalization Gap v1](https://arxiv.org/html/2307.03659v1#S5) | 2023-07-10 | 按相机、背景、材质等因素分别控制 shift，再验哪些增强作用于真实失效。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定人群、相机与小任务集的压力测试，不固定普遍难度排序 |
| [INT-FP-QSim v1](https://arxiv.org/html/2307.03712v1#S4) | 2023-07-10 | 相同 ABFP 块与 W4 下对照 INT8/E4M3 激活，分离数值模拟质量与真实低比特执行。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) 明确表示、Q/DQ 与内核分别验收 |
| [Polybot v1](https://arxiv.org/html/2307.03719v1#S3) | 2023-07-10 | 对齐观察、上层动作接口和训练表示后仍用分机器人控制分支，few-shot 与零样本分别验。2 + 2 + 2 = 6 | 标准完成 | 仅报告：三种既有机械臂和有限任务支持，不作任意异构机器人零样本承诺 |
| [LLM Search for Consumer Choice v1](https://arxiv.org/pdf/2307.03744v1#page=22) | 2023-07-10 | 固定答复后随机比较数值风险提示：改变用户何时回查，不改变生成器正确率。2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定界面、群体和错误类型的决策实验；不采 token 概率通用校准 |
| [PreAdD v1](https://arxiv.org/html/2307.03214v1#S4.SS3) | 2023-07-10 | 用同一模型有/无常规风格前缀的输出差控制解码，强度、相关性和额外推理分别付费。2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用电影评论情感续写对照，不授通用目标或质量保证 |
| [Aligned Joint tSOT v1](https://arxiv.org/html/2307.03354v1#S3.SS2) | 2023-07-10 | 以双语文本对齐构造一个可流式交错的 ASR/翻译目标，不必平均轮换或等待整个转录。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测语对的质量与语音输出延迟，不当作完整 serving 时延 |
| [STG-MTL v1](https://arxiv.org/html/2307.03374v1#S3) | 2023-07-10 | 直接复用参考训练的点级学习轨迹聚类任务，换掉反复试训组合，但部署须加权消费多个专用模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉任务分组，不把训练候选复杂度宣传成部署加速 |
| [Semantic-Guided Object Discovery v1](https://arxiv.org/html/2307.03376v1#S4.T5) | 2023-07-10 | 比较同一视觉主干的冻结/普通微调/对比微调，测试同一读出是否还保留可定位的前景。2 + 1 + 2 = 5 | 标准完成 | 仅报告：高显著度前景的局部表征验证，不等开放实例分割或类真值 |
| [Implicit Discourse Relation Comparison v1](https://arxiv.org/html/2307.03378v1#A1.T5) | 2023-07-10 | 金标短 span 更好并不意味着应在运行时先抽取；两级错误会反转与完整句的选择。2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定 14 类语篇任务的反事实管线对照，不能外推任意检索或长上下文策略 |
| [Collaborative Consistency Training v1](https://arxiv.org/html/2307.03449v1#S3) | 2023-07-10 | 用源预训与仅目标自监督两路交叉一致，分别处理共享与目标私有类；不是一份模型对所有标签自训。2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本有标注的视觉适配，不作开放标签发现保证 |
| [Hierarchical Achievement Distillation v1](https://arxiv.org/html/2307.03486v1#S4) | 2023-07-10 | 从已观测轨迹学习层级成就的表示，并把最近成就交给策略/价值网络，而非显式展开搜索树。2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一虚拟环境的成就指标与回报分开，不代理现实规划能力 |
| [Compositional Action Generation v1](https://arxiv.org/html/2307.03538v1#S3) | 2023-07-10 | 无组合动作标注时先合成伪目标，再借冻结视觉先验对分支语义加约束；证据限动作生成基准。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成分类/FID 证据不保证单个子动作、真实物理或个体交互 |
| [MALIBO v1](https://arxiv.org/html/2307.03565v1#S4) | 2023-07-10 | 复用任务先验作为采集器而非直接移植最优配置，目标任务残差和后验采样保留失败回退。2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线 AutoML 回放里的选参取舍，不授权任意训练规模的端到端成本 |
| [Surprisal Theory in 11 Languages v1](https://arxiv.org/html/2307.03667v1#S4) | 2023-07-10 | 在多语眼动数据中分开比较词实现的惊奇度、上下文熵和语言模型 PPL 三种代理。2 + 1 + 2 = 5 | 标准完成 | 仅报告：阅读时间的限定统计证据，不从 LM 预测推出认知机制 |
| [Active Learning with Inliers and Outliers v1](https://arxiv.org/html/2307.03741v1#S3.SS4) | 2023-07-10 | 把已标离群例用于联合训练，获取阶段可单独过滤，而非把高分歧直接当有用监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控图像标注池型，不能视为开放语料离群真值或通用预算保证 |
| [Reward-Respecting Subtasks v3](https://arxiv.org/html/2202.03466v3#S6) | 2023-07-10 | 重要修订 v2→v3：停止奖励扫参和对诱导策略的 rollout 对照；不重复评分。 | 深入完成 | 仅报告：受限网格中分开停止子目标、规划状态值代理和真实回报 |
| [ALERT v2](https://arxiv.org/html/2212.08286v2#A3) | 2023-07-10 | 重要修订 v1→v2：增加 reasoning chain 按维度评分与长度相关诊断；不重复评分。 | 深入完成 | 仅报告：只采评估代理对长度/模板敏感，非人评链真值或任务准确率证明 |
| [Directional Stimulus Prompting v3](https://arxiv.org/html/2302.11520v3#S3.SS2) | 2023-07-10 | 重要修订 v2→v3：在此前 Codex 的对话实验旁新增 ChatGPT 同模型基线和刺激适配；不重复评分。 | 深入完成 | 仅报告：限定模型服务与 MultiWOZ 对照，不能跨运行条件归因为普适策略迁移 |
| [Continuous-Time Functional Diffusion v2](https://arxiv.org/html/2303.00800v2#S6) | 2023-07-10 | 重要修订 v1→v2：在原函数空间方法上新增真实图像质量与 score 网络规模边界；不重复评分。 | 深入完成 | 仅报告：CelebA 小网络的可行对照，不作为离散扩散通用替换 |
| [Nested Diffusion v2](https://arxiv.org/html/2305.19066v2#S4.SS3) | 2023-07-10 | 重要修订 v1→v2：观测条件进入内层逆问题求解，新增阶段性保真与感知对照；不重复评分。 | 深入完成 | 仅报告：既有 v1 中断交付判断不变；本版只补指定 DDRM 任务的可行与反退 |

## 4. 证据与知识整合

### [Teaching Arithmetic to Small Transformers v1](https://arxiv.org/html/2307.03381v1#S12)

New #75。§§4.1–4.2、6 让字符级小模型在目标顺序中更早输出低位，从而让其余位置有机会看到与进位顺序更一致的前缀；显式中间步骤另给监督，不能与输出倒序视为一项消融。§12 Fig. 19 的反例：从 10,000 个加法数据去除两位输入后剩 7,655 条，只按一位与三位训练；每长度抽 100 条，二位和四位均无法可靠处理；训练到 7 位也未外推到 8 位。训练 token 数额外上涨使“更少样本”不等总预算更小；不能把行为结果写成内部已掌握进位算法。Ch8 已保留规则、条件与出分口径的区别，暂仅报告。

### [One Step of Gradient Descent v1](https://arxiv.org/html/2307.03576v1#S3)

New #150。§2–3 在标准高斯输入、合成带噪线性回归中，限定单层线性注意力且无 MLP，给定期望平方损失的**全局**最小解，Theorem 1 的预测可等价写为从零开始对上下文回归做一步梯度下降。这里等价的是一次前向的读出，不在推理时真的更新网络权重，也不说 SGD 必达最小点。§4 独立讨论协方差改变的条件，保留究竟是数据分布还是结构强制了这个计算，不能用来断言 softmax LLM 内部实现同一优化流程。Ch8 的可表达与实际学习分开，保留此受限理论证据而不增加通用结论。

### [QIGen v1](https://arxiv.org/html/2307.03738v1#S4)

New #203。§3 用向量寄存器预算搜 micro-GEMV，再按缓存预算和整除条件选择外层 block；累加量分层保留，避免将全局低比特权重先都展开。§4 在 EPYC 7742、64 线程、AVX2 上的主吞吐对照限于 4 bit：QIGen 使用 GPTQ，旧 llama.cpp 使用 q4_0，格式、组设置及实现并未匹配。Figure 3 与 Table 2 中的 3/4 bit 比较属于 QIGen 的组大小、吞吐和 WikiText-2 PPL 分析，不是对 q4_0 的主吞吐对照。Figure 4 在 LLaMA-30B 的 group 16/32 可慢于对照；减小组通常改善 PPL 但削弱吞吐。Table 3 的 LLaMA-13B 生成 128 token 案例，FP32 50,712 MiB 与 4 bit group 128 的 16,483 MiB 是该执行的总内存对照，不是显存、固定等质压缩倍率或现代低并发 SLO。只保这种 CPU 布局与规模 trade-off。

### [Contextual Valence Evaluation v1](https://arxiv.org/html/2307.03360v1#S4)

New #63。§4.1 用 25 个正向/25 个负向词形成线性 SVC 方向，不直接清理嵌入；§4.2 把被测词留在句尾，让因果模型也能读取全部定义好的描述上下文。§§5.1、6 分别用 399 词 ValNorm 验与人类词汇分数的相关，以及 SC-WEAT/Table 2 的分组效应。图 2 的词汇代理校验和 Table 2 的固定英文模板不是同一验收，也不是生成后行为或因果归因；五个冻结模型和指定词汇的结果不支持通用偏差排名。

### [Distilled Pruning v1](https://arxiv.org/html/2307.03364v1#S3)

New #66。§2/Alg. 1 只用 MTT 蒸馏数据替换 IMP 的 mask 搜索集，选中的 mask 回到真实数据重新训练。Fig. 1/§3.2 在 RTX A4000、CIFAR-10 50 images/class、AlexNet 约 90% 稀疏度处报告约 5 倍；每次候选训练约 55 s 对 7.25 min，但这不是最终端到端速度，图不含约 133 min 的一次性蒸馏，10 images/class 明显掉质量。Fig. 2 的线性插值只是两次噪声训练之间的相连性证据，不认证所有 mask 或部署稀疏内核。

### [LLMs in Learning on Graphs v1](https://arxiv.org/html/2307.03393v1#S4)

New #82。§§3、4 把节点文字先变向量或补写，再由 GNN 消费边；§5 才改成 LLM 直接猜标签，整图序列化在 Cora 上不可行，局部邻居读出仍受规模和提示选取约束。Table 4 的 Ogbn-arxiv/GCN：TF-IDF 的 GNN 阶段为 53 s，Sentence-BERT 是 48 s 加 239 s LM 阶段；分开的投产/复用频率决定哪条更便宜，不能取 48/53 当完整节省。对比限于几个带文本节点数据集；没有证明猜标签等价显式图推理。

### [GCPC v1](https://arxiv.org/html/2307.03406v1#S3)

New #88。§3.3/Alg. 1 用带 goal 和 learnable slots 的 Transformer 训练掩蔽状态预测，不用动作作为表示学习输入；部署取历史与目标的压缩 latent，由 PolicyNet 给动作。§4 Tables 2、3：AntMaze 两设定去掉 goal 的均值 18.4 对 77.2；同 Future 窗有显式/latent 比较 70.5 对 76.7（另一受控实验），不能相减当同一消融。Table 6 的 Locomotion 平均 80.5 低于 DD 81.8。latent 不是现实观测、反事实 rollout，也不证明比任意显式规划更省全费。

### [TBGC v1](https://arxiv.org/pdf/2307.03465v1#page=3)

New #109。PDF p.2–4/§2.2 Eqs. (1)–(3)、§3.1 Table 2：逐任务裁剪，再对共享 backbone 的各任务梯度归一到同一范数目标；相同范数不等方向对齐、相同参数贡献或无任务冲突。Table 2 的 vanilla / 仅任务裁剪 / 再作 backbone 重标为 77.50 / 79.82 / 80.45，混合检测 mAP50、分割 mIoU、分类 Top-1，仅在同组竞赛设定解释，不拿两个榜的名次或另做的多分支增强证明因果。

### [ITA v1](https://arxiv.org/html/2307.03493v1#S4)

New #117。§§III–IV/Figs. 3–4：将指数等价换底后，以量化定标、截断和移位近似、分段更新 max 并重标旧分母、串行倒数与分母累加重叠，再重读已存局部 attention score。不是无中间存储，也非任意结果等价于浮点。§V-A/C/E：22FDX 500 MHz 的 0.80 V 功耗是合成负载后布局门级估算；Table I 的 16.9 TOPS/W 是裸 accelerator，带 64 KiB SRAM 的系统是 8.46；I-BERT 的 MAE 0.35% 对本实现 0.46%，但输入位宽 32/8 不匹配。只签特定整数量化数据流，不签实测芯片、GPU serving 或任意任务等质量。

### [SpawnNet v1](https://arxiv.org/html/2307.03567v1#S3)

New #146。§3/Fig. 3 让可训策略支路查询冻结视觉模型中的多层 dense feature，而非只喂全局向量；§4 Table 1 去掉 dense 特征后，Open Door 59.6→52.5、Place Bag 86.7→61.7；去多层在这两任务的影响不同（59.6→58.3、86.7→73.3）。附录 B Table 3 把已缓存与未缓存分开：DINO 57.27 ms / 0.27 ms，Spawn-DINO 59.17 ms / 2.91 ms。证据仅覆盖作者具体任务和 cache 条件，改进不能冒充零计算、普遍真实控制安全或已知接触状态。

### [GPT4RoI v1](https://arxiv.org/html/2307.03601v1#S3)

New #160。§§3.1–3.2 从冻结视觉网四层得到 RoIAlign 特征并融合，保留整图前缀，在 `<region>` 所指位置插入对应特征；§4 先固定其他组件对齐短区域文本，再冻结 vision encoder 做区域指令微调。§5/Figs. 5–6 为单区和多区示例，App. A.5 有改变引用句式即误作描述及细粒度颜色/物体误判。v1 Table 1 是能力对比，不是匹配质量基准；VCR Table 6 的 81.6/75.6 属后版，不在本日采用。框为用户/检测器指定的观察区域，不是正确指代、足够像素或已验证的关系真值。

### [Decomposing the Generalization Gap v1](https://arxiv.org/html/2307.03659v1#S5)

New #173。§§3–5 以 Factor World 的 19 个模拟任务及 RT-1 六项真实操作分别改变视觉因素；§5.1/Fig. 6 固定相机训练族的实机基线 91.7%、换背景 88.9%、换相机姿态 45.8%，而并非所有视觉变化同难。§5.2 随机 crop 与 photometric augmentation 对不同因素的效果不同。加域外演示有数量与分布的联合变化，不能从 §5.3 单认多样性或替代所有实机验证。

### [INT-FP-QSim v1](https://arxiv.org/html/2307.03712v1#S4)

New #195。§III 把 Q/DQ 接到 matmul 周围，模拟仍在 FP32 上执行，不能拿 PPL 当低位宽实机正确性或快路径。§IV-B/Table VI 在 W4、ABFP n=64 下比较 INT8 与 E4M3 激活；如 OPT 1.3B/1024 的 ABFP 为 12.73 对 13.04，加入 SmoothQuant 为 12.26 对 12.54，E4M3 在该对照未优于 INT8。不是所有模型/格式无差，不同表的 256 与 1024 长度及 GPTQ A16 不混用。无端到端性能、额外转换与同驻留内存测量。

### [Polybot v1](https://arxiv.org/html/2307.03719v1#S3)

New #198。§§3.1–3.3 对齐腕相机与上层相对 pose 命令，底层仍因机器人而异；用相对轨迹和跨机器人表示目标预训，再作机器人相关控制适配。§5/Table 1 的五示范真机迁移有效；Table 2 在 S3/S5 三种机器人均为 0，不能从已适配任务推出开放零样本。Table 3/4 的对照区分对比预训和硬等待控制，但后者在部分简单任务能相近，且作者没有任意机器人、任务与运行时保证。

### [LLM Search for Consumer Choice v1](https://arxiv.org/pdf/2307.03744v1#page=22)

New #206。PDF p.18–20/图 7 的常见 SUV 决策准确性相近，故意放入模型容易把数值条件混淆的一题才显出过度依赖。p.22–26/图 9–10 的二次随机实验保持同查询答复，仅随机显示无提示、红绿或只标风险；用生成概率 ≤0.5 标红并非正确率校准。难题准确率依次为 26%、58%、53%，普通两题相近；增益伴随更多回查和额外时间，未单独隔离中介贡献，不推为模型错误率下降、普遍搜索净速或同样适用高置信错误。

### [PreAdD v1](https://arxiv.org/html/2307.03214v1#S4.SS3)

New #14。§3.1、§4.3/Table 5：在同一 OPT-6.7B 前缀分支与常规输入分支之间对比下一个词的分数，按系数改变普通情感续写；IMDb 正负各 1000 条，32 token 输入、64 token 输出。PosToNeg 成功率 0.631 对 PosPrompt 0.307，但困惑度 68.4 对 53.5、相关性 0.253 对 0.298；限制节记录更强系数可退化。必须取得每步两条件分数，缓存与解码成本不免费；仅审普通情感，不把控制成功当内容真实性或更好写作。

### [Aligned Joint tSOT v1](https://arxiv.org/html/2307.03354v1#S3.SS2)

New #59。§3.2/Fig. 2 在训练使用文本对齐来序列化转录和译文目标，推理是一个带通道标记的流，而不是两个独立生成器；与早期多说话人 tSOT 需区分。§5 Table 2 意→英的 INTER ALIGN 对独立 ASR/ST，翻译 BLEU 18.65/16.41、LAAL 1355/1844 ms；对固定 INTER .5 的 ASR WER 25.20/24.65 反退。多语 Table 3 的文本重排和 LAAL 不能签 GPU 排队、网络或实际播放的端到端延迟。

### [STG-MTL v1](https://arxiv.org/html/2307.03374v1#S3)

New #69。§§3.2–3.5 从一份参考多任务模型的各样本真类平均信心和跨 epoch 波动导出任务描述，软分组后仍分别训练组模型、用测试加权输出。§4/Figs. 6–7 的 CIFAR-100 G3 有 100 个二元任务，部分分组不合人定义的超类，且 G3 的 STL 因过拟合没有和其他结果同图比较。只采避免指数试训的候选生成方式；数据映射、训练组数、推理吞吐和没有测试泄漏的跨群体泛化仍需另验。

### [Semantic-Guided Object Discovery v1](https://arxiv.org/html/2307.03376v1#S4.T5)

New #70。§3 的语义约束微调后才以第一主成分读前景；PCA 高响应本身不是对象数量或身份。§4/Table V 的 CUB IoU：vanilla DINO+PCA 65.7，普通微调+PCA 51.7，语义约束方案 77.8；弱化某个 loss 可牺牲部分数据域的收益。§5/Figs. 8–9 留粘连、遮挡和低显著度漏分；不同数据/训练预算和下游目标不能从此证实“任何区域都可读”。只采用冻结与任务微调后空间读出的分离验证。

### [Implicit Discourse Relation Comparison v1](https://arxiv.org/html/2307.03378v1#A1.T5)

New #72。§3.4 先对同语言任务比较金标 argument span 与源句，测试集一般偏向更集中的 span；但附录 A.3/Table 5 在 PDTB-3 14-way 的 DeBERTa 配置中，金标 span／前级自动抽取／完整句 Accuracy 0.670／0.476／0.634。Table 4 的 0.912 是前级的宽松 70% token 命中口径，不能代末级 0.476 或人工段边界完全正确；后者是明确的错误传播反例，不采用七个不同大模型间的相关性推定预训目标因果。

### [Collaborative Consistency Training v1](https://arxiv.org/html/2307.03449v1#S3)

New #105。§3/Fig. 3 用同架构、不同初值的源模型与仅目标自监督模型共同训练；目标侧少量标签且先规定标签集合，样本/类一致性是不同约束，不等无标签类发现。§4 Table IV 的 DomainNet 5-shot H-score：仅样本 inner 65.7、加样本 cross 68.5、再加两类一致性 73.3；逐任务可反退，如 C→S 的 cross-only 67.2 高于全方法 66.8。双路训练成本、目标私有类先验和源偏差需另验，不能把均值当通用开集保证。

### [Hierarchical Achievement Distillation v1](https://arxiv.org/html/2307.03486v1#S4)

New #114。§3.2 的 PPO 表示可读出下一成就（22 类准确率 44.9%，预测置信中位 0.240），不等策略内部显式规划；§4 用轨迹内预测与跨轨迹匹配训练表示，把前一成就接给策略/价值网络。§5 Table 1，Crafter 从头训练的本法 9M、PPO 4M，score 21.79 对 15.60；预训练 MuZero+SPR 的 score 16.4、reward 12.7，本法 reward 12.60。容量、数据和搜索成本不同，不能把较高成就覆盖归因于单组件或证明显式规划无用。

### [Compositional Action Generation v1](https://arxiv.org/html/2307.03538v1#S3)

New #134。§§3.2–3.4 在已见子动作间合成伪复合姿态轨迹，渲染后用冻结 MAE 提供分支特征约束；伪目标不是已拍摄的复合动作。§4/Table 2 加 DR 后 UESTC-C FID-C 102.48→90.13、Acc. 84.80→87.20，而 HumanAct-C Acc. 63.6→64.1；是指定代理与数据的消融，不保证对新组合、视角、人体动力学或真实互动一致。

### [MALIBO v1](https://arxiv.org/html/2307.03565v1#S4)

New #144。§4/Alg. 1/Fig. 3 在历史任务学习分类采集器的共享部分，以任务后验采样探索，再用 gradient-boosted residual 修正不适配的目标；不是直接用旧任务最优参数。§5/Fig. 4 用 NASBench201/HPOBench/MLBench 已查询目标库比较归一 regret，HPOBench 用验证损失，跨任务尺度不能直接比较；App. D 使用查询器时间加库中已有记录模拟墙钟，部分 NAS 起步不及 LFBO+BB。不能用曲线批准未计旧任务制备/离线元训练费用的实训提速。

### [Surprisal Theory in 11 Languages v1](https://arxiv.org/html/2307.03667v1#S4)

New #174。§3.3 的 10 折以词长、词频和前两词 spillover 作基线；§4/Figs. 1–3 中 mGPT 的 surprisal 对 11 语 gaze/total fixation 增加预测力，但用熵替换 surprisal 在 6/11 语中反退，另加熵与替换不是同检验；跨语 mGPT PPL 与预测增益未得显著稳定关系。§5 的线性/nonlinear 比较未取得普遍非线性优势，不代表证明线性人类机制或跨语言 tokenizer 无混杂。

### [Active Learning with Inliers and Outliers v1](https://arxiv.org/html/2307.03741v1#S3.SS4)

New #204。§3.3–3.4 用 `K+1` 分类显式学习已被辨识的离群类，集成分歧为获取代理；硬过滤可开可关。§4/Figs. 3–7 用指定 ImageNet 子集配 0～90% 外类，过滤对随机/entropy 帮助明显，对 VR 接近无增益，inlier rate 最优也不必是分类最优；共同训练和筛选不应合报一项独立收益。未对开放 Web 非封闭类、标注返工和训练集成总费提供外推。

### [Reward-Respecting Subtasks v3](https://arxiv.org/html/2202.03466v3#S6)

Replace #253。[直接父版 v2](https://arxiv.org/html/2202.03466v2#S4)已有 reward-respecting/短路径和多个 options 对照，不重复算。v3 §6/Figs. 4–5 新扫停止奖励 0.1/1/10/100：100 接近最短路径并穿过惩罚区，0.1 初段估计较好却在后段转慢，不能取最快初段当最优系数。新增 App. B 在真实模拟环境从诱导策略 rollout，1000 步仍未停止则取部分回报，30 runs 平均再分箱，并把早期负值裁在零线。支持另验策略回报，而非把规划值代理当真值或推断任意子目标的奖励最优。

### [ALERT v2](https://arxiv.org/html/2212.08286v2#A3)

Replace #291。[v1](https://arxiv.org/html/2212.08286v1#S4)已有 ALERT 分技能及格式对比；v2 §4/Table 3、App. C Tables 10–11 新增 ROSCOE。OPT-13B 的 FT 对预训逻辑分项 LI 0.944 对 0.863、语义相似 SS 0.916 对 0.926（跨模板平均）；长度与不同重复分项的 Kendall 约 −0.87，却与逐步 PPL 约 0。Template 5 仍可诱导更短、无推理的链。不同字段和跨模板平均不能拼成人评总体链正确；相关性不证明用长度改变真实推理能力。

### [Directional Stimulus Prompting v3](https://arxiv.org/html/2302.11520v3#S3.SS2)

Replace #309。[v2 §3.2](https://arxiv.org/html/2302.11520v2#S3.SS2)已用 Codex 和 MultiWOZ，DSP 小模型生成对话 act 刺激的机制不是此日新增。v3 Table 1 保留 Codex 行，新增 ChatGPT 同基座对照：80 条对话训练刺激模型，MultiWOZ 2.0 Combined 68.4→96.7，而 BLEU 10.5→10.2；Combined 含 Inform/Success，不是单一成功率。权重适配在小 policy 模型，score 来自指定数据和闭源生成服务；不签同成本、任意 LLM 迁移或真实任务完成与语言质量同步增长。

### [Continuous-Time Functional Diffusion v2](https://arxiv.org/html/2303.00800v2#S6)

Replace #312。[v1 §6](https://arxiv.org/html/2303.00800v1#S6)已有函数空间构造与有限实验；v2 §6/Table 1 与 App. E 新增 CelebA-64：FDP 的 FID 34、score 网络 O(1M)，From Data to Functa 为 40.4/O(10M)，普通 Score-Based Diffusion 为 3.3/O(100M)，∞-diff 的 4.57 标的是 FID-CLIP，不能并排名次。网络大小不代表相同算力、步数、硬件或同质量；v2 给图像质量/架构大小坐标而非一般性更优。§7 保留其他模态和直接 INR 替代对照未闭。

### [Nested Diffusion v2](https://arxiv.org/html/2305.19066v2#S4.SS3)

Replace #352。[06-01 的 v1](../../06/01/README.md)已有内外层与早停交付；[v1 原件](https://arxiv.org/html/2305.19066v1#S3)未出现该逆问题对照。v2 §4.3/Fig. 7、App. B.3/Table 2 用条件 DDRM 替换整个内求解器，仍消费观测。CelebA-HQ256 的 30 NFE 上色 PSNR/FID 21.55/6.95 对原 DDRM 23.92/4.28，去噪、补全接近但非等质统一承诺。§5 人选预览只为示例；App. C Table 3 终点同 250 NFE 的 2.16/2.28 也不签同墙钟或同终态。把新逆问题证据留在本日报告，不把 v1 已有预览写第二次。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：** Google/DeepMind 论文、Meta、DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 缺与本窗可对应的历史研究原档；需同期可裁日目录或具名带日期的原件，取得后只重开受影响来源，细项见 [机构原始记录](../_sources/daily-20230711/INSTITUTIONS.md)。腾讯仅解除暂停后恢复。

## 6. 复核

复核者：主协调者（非本日作者）
结论：通过

[首批](../_sources/daily-20230711/INDEPENDENT_FIRST_BATCH.md)、[八项](../_sources/daily-20230711/INDEPENDENT_EVIDENCE_BATCH.md)和[十五项](../_sources/daily-20230711/INDEPENDENT_EVIDENCE_SECOND.md)覆盖 26 个首次公告、候选证据及 Books 处置。[终态回执](../_sources/daily-20230711/INDEPENDENT_CLOSURE.md)覆盖五组修订、严重归因风险/纠错、分层排除和机构范围，读回 QIGen 与 ITA 的修正。外部保留不视为全部覆盖；V3 校验随验收执行。
