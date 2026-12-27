# Daily Research — 2023-02-04

**规范：** V3
**窗口：** 2023-02-03 ～ 2023-02-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:47:59+08:00

## 1. 结论

arXiv 原榜可核三段 456 条。去重后的 12 个家族均已证据审阅及独立复核，其中两个是重要修订。Chinchilla 的推测采样提供了精确目标分布下的早期执行成本案例，采用命题第 48 章已有覆盖；第 23 章已用 LQAE 区分语言码本能否供消费者使用与图像编码是否具可解释词义，独立写后通过。较早会议稿与日内 arXiv 公告分开，不把归档当首发。Google 两篇窗内博文主要回顾已公开成果；§5 的机构缺口不计为覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 实际 1,492 项，按原发日窗口为零 | 已检查 | 只限可读 RSS 历史节点 |
| SRC-ANTHROPIC | Research 当窗 CDX 实无，最近定位 03-09；[Moral Self-Correction](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models)署 02-15，不作封底 | 受阻 | 缺同步原目录或具名窗内原件 |
| SRC-GOOGLE-AI | [Google Atom 精确窗](https://blog.research.google/feeds/posts/default?published-min=2023-02-02T16%3A00%3A00Z&published-max=2023-02-03T16%3A00%3A00Z&max-results=50)有 2 条；Pubs 与 DeepMind 同窗 CDX 无件 | 受阻 | Blog 已读；XLA 部署具名线索及 Pubs/DeepMind 原件边界见 §5 |
| SRC-META-AI | Newsroom 当窗回应空；[FAIR 同窗首屏](https://web.archive.org/web/20230203103633id_/https://research.facebook.com/publications/)有十卡，实际翻页回放到 02-06 | 受阻 | 可读首屏与缺同期分页分开；目录标签不是首公开 |
| SRC-QWEN | [具名通义发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)日期 04-11 | 不适用 | 只限通义/Qwen 模型路线 |
| SRC-DEEPSEEK | [现名公开仓](https://api.github.com/orgs/deepseek-ai)晚起；未恢复目标同期研究目录 | 受阻 | 不据仓日期判断前身工作的有无 |
| SRC-MOONSHOT | [Kimi 公开项目组织](https://api.github.com/orgs/MoonshotAI) 03-28 才建立 | 不适用 | 仅核具名路线 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户确认后才定点重开 |
| SRC-ZAI | [GLM-130B 历史日切片](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-02T16%3A00%3A00Z&until=2023-02-03T15%3A59%3A59.999Z&per_page=100)403 限额，现 Research 非原日期 | 受阻 | 缺本窗可读初始技术发布 |
| SRC-BYTEDANCE-SEED | [官方英语论文目录](https://seed.bytedance.com/en/public_papers)现接口的 2023 年论文切片实返 11 条，最低标签 02-20 | 已检查 | 限可访问题录，不代历史活动或发布日期 |
| SRC-BAIDU-ERNIE | [ERNIE develop](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-02T16%3A00%3A00Z&until=2023-02-03T15%3A59%3A59.999Z&per_page=100)403 限额、现 Blog 只作定位 | 受阻 | 缺带日原文、版本或日级题录 |
| SRC-XIAOMI-MIMO | [小米发行披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首代路线在 2025 年 4 月 | 不适用 | 不外推集团研究 |
| SRC-MINIMAX | [历史研究入口](https://www.minimax.io/blog)只获现行目录 | 受阻 | 缺同期题录或可定位日和版本的具名发布 |
| SRC-ARXIV | [本窗原榜 09:06Z](https://web.archive.org/web/20230203090618id_/https://arxiv.org/list/cs/new)，与窗末复查同为 Fri 3 Feb 三段 456 项；DataCite 实取 661 条补线索，按约定主题筛选并核具名修订 | 已检查 | 覆盖实际三段与有界主题；不据此宣称全学科覆盖或全球首次公开 |
| SRC-OPENREVIEW | 仅针对 PEX 与 Single Model/Lipschitz 的[历史先稿](../_sources/daily-20230204/DISCOVERY.md#首公开反证定点)，查 ICLR 匿名及接收的可检索正文与较早 NeurIPS Workshop 当年日程 | 受阻 | 当前对应论坛或老 Workshop PDF 直达受限，不把本窗 arXiv 公告当成较早机制的首发，也不外推全部会议目录 |

## 3. 候选与判断

确版身份、原榜序号及分层排除见[当日记录](../_sources/daily-20230204/DISCOVERY.md)。前七条初筛线索及具名修订见[Laplace 回执](../_sources/daily-20230204/ADMISSION_FIRST_HALF_INDEPENDENT.md)，其余与日级见 [Pauli 回执](../_sources/daily-20230204/FINAL_INDEPENDENT.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FAVOR# v1](https://arxiv.org/abs/2302.00787v1) | 2023-02-03 | 将固定随机特征换成可选参的正特征估计，需单独验证方差与任务质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限估计器对照不改变精确 attention 的机制。 |
| [Language Quantized AutoEncoders v1](https://arxiv.org/abs/2302.00902v1) | 2023-02-03 | 无配对的图像 codec 使用冻结语言去噪器约束编码，消费效用仍分叉；2 + 2 + 2 = 6 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION` [共享离散编码协议](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议) |
| [Multimodal Chain-of-Thought v1](https://arxiv.org/abs/2302.00923v1) | 2023-02-03 | 解释生成与答题均可用视觉特征，隔离纯文本解释的条件缺失；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务条件限制，解释可读不证忠实。 |
| [Saliency Prompt v1](https://arxiv.org/abs/2302.01171v1) | 2023-02-03 | 利用伪显著区域与分割 query 匹配构造低标注监督，不等文字提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低标注分割实例，不改跨模态通路。 |
| [ReLOAD v1](https://arxiv.org/abs/2302.01275v1) | 2023-02-03 | 平均迭代可满足最优或约束，最后的可交付策略仍可震荡；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CMDP 分布与条件、值估计边界，非 LLM 对齐保证。 |
| [Accelerating Large Language Model Decoding with Speculative Sampling v1](https://arxiv.org/abs/2302.01318v1) | 2023-02-03 | 同目标分布的早期独立硬件测量，草稿步数的选择受前缀存活率和工作负载牵制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [接受进度与成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) |
| [Dreamix v1](https://arxiv.org/abs/2302.01329v1) | 2023-02-03 | 通过降质原片与独立混合微调，让运动布局及细节不必由同一路信号决定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人评局部设置，不改变通用生成计划。 |
| [Interventional and Counterfactual Inference with Diffusion Models v1](https://arxiv.org/abs/2302.00860v1) | 2023-02-03 | 在给定图下，用编码的外生噪声保持反事实身份，而非另一次无条件采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知图与个体 latent 的证据不足以改真因果判断。 |
| [RePaint+ v1](https://arxiv.org/abs/2302.01217v1) | 2023-02-03 | 由线性生成模型反例分离漂移和回填噪声误配，再核修正条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限线性恢复不授权自然图像保证。 |
| [Avoiding Model Estimation in Robust MDPs v1](https://arxiv.org/abs/2302.01248v1) | 2023-02-03 | 显式转移表转为可采样的随机逼近，把空间要求换为访问条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型访问假设不等实际交互可取得同样样本。 |
| [Improved Analysis of Score-based Generative Modeling v2](https://arxiv.org/html/2211.01916v2) | 2023-02-03 | 重要修订：修正组合界，新增带截断条件的纯 Wasserstein 保证；不重复评分 | 深入完成 | 仅报告：理论量级、误差度量和运行预算不可并用。 |
| [Distillation Policy Optimization v2](https://arxiv.org/html/2302.00533v2) | 2023-02-03 | 重要修订：删除 PPO 基线环境版本不同的披露，结果表不变；不重复评分 | 深入完成 | 仅报告：证据口径而非偏好优化或新机制。 |

## 4. 证据与知识整合

逐项原件、比较及采用边界见[必要证据](../_sources/daily-20230204/EVIDENCE.md)和 §6 的独立复核。

### [FAVOR# v1](https://arxiv.org/abs/2302.00787v1)

§3–5.3 为规模有限的正随机特征选择方差较小的估计器。核无偏不推出归一 Attention 无偏；Conformer 的少特征改善不外推到更多特征和所有 NLP，GLUE 的 STS-B 可比行低于 FAVOR++ 和 ELU。与精确的 IO 优化分别验误差，不用理论方差当加速比。

### [Language Quantized AutoEncoders v1](https://arxiv.org/abs/2302.00902v1)

§3.2 冻结 RoBERTa 码本及去噪器，用词表 logits 前的连续输出重建；Table 3 的 ImageNet 线性探针和带标签提示的 miniImageNet 下游随 loss 权重提高反向，不能解读成获得可解释词义。为核长期缺口，实际读到消费者设置和反侧对照；落点 [MULTIMODAL-REPRESENTATION：共享离散编码协议](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享离散编码协议) 用来分清监督方式与消费效果，[写前](../_sources/daily-20230204/LQAE_PRE_INDEPENDENT.md)与[实际写后](../_sources/daily-20230204/LQAE_POST_INDEPENDENT.md)均通过。

### [Multimodal Chain-of-Thought v1](https://arxiv.org/abs/2302.00923v1)

§§3–5 的两阶段均给图像特征，先写解释再将解释连同原输入交给答题器。ScienceQA 的 caption/视觉输入与独立阶段对照不证明模型因果过程由可读解释决定，也不复用后版 A-OKVQA 或错误分析；推理费用需包括两个阶段。

### [Saliency Prompt v1](https://arxiv.org/abs/2302.01171v1)

§3 的伪区域监督匹配 query/kernel，并非替用户写 prompt。§4 用少标签 COCO 对照掩码、匹配和 kernel 学习；伪掩码的漏物和域偏移、预标注及训练成本仍在，不能外推普适视觉标注替代。

### [ReLOAD v1](https://arxiv.org/abs/2302.01275v1)

§2.2–4 展示有约束占用度问题的平均解和最终可部署 policy 不等，并给出条件化 optimistic update 下的最后迭代收敛。§5 的受测结果用八个种子、误差条为一标准误；低维精确评价与近似价值估计分开，不外推任何 PPO 或 LLM 策略必然收敛。

### [Accelerating Large Language Model Decoding with Speculative Sampling v1](https://arxiv.org/abs/2302.01318v1)

§§4–6 的残差修正维持同一目标分布，不要求验证序列逐条相同。70B/4B、16 TPU v4、batch 1 的作者结果对草稿长度和 workload 敏感；服务并发、尾时延、精度配置与 SLO 未披露。采用命题是先比较草稿与验证费用、前缀接受率和可用并行面，推导已见第 48 章；新测量只在日报留早期样例。

### [Dreamix v1](https://arxiv.org/abs/2302.01329v1)

§4 的降质源视频保留部分空间/时序结构；同一次逐视频微调用整段 clip 与打散帧的两个联合目标，分别给出运动和外观信号。§6 的保真、视觉质量和文本匹配不是同一指标，局部改风格或运动的设置并非都受益于适配。逐视频训练和每个提示的重新生成分别计费。

### [Interventional and Counterfactual Inference with Diffusion Models v1](https://arxiv.org/abs/2302.00860v1)

§§3–6 假设已知因果图且无隐混杂；反事实需先对已观测对象恢复代理噪声再复用，不能另抽一组独立样本。局部扩散编码的拟合不提供真实图或真实个体外生噪声的证据。

### [RePaint+ v1](https://arxiv.org/abs/2302.01217v1)

§3 的两过程反例与恢复证明均以低维线性生成、正交列及可识别 mask 为边界。漂移与扩散对齐可修该偏差；不能据此给自然图像、复杂遮蔽或有限模型保证。

### [Avoiding Model Estimation in Robust MDPs v1](https://arxiv.org/abs/2302.01248v1)

§§3–4 的鲁棒目标使用分布距离和可抽取的转移样本；§5 Alg. 1 / Thm. 5.1 的双层随机逼近在规定生成式访问条件下以状态数×动作数规模存储，§6 的数值效果不能替统计/内层求解成本。必须能按状态与动作访问名义生成模型，不能以现有行为日志覆盖直接替代该条件。

### [Improved Analysis of Score-based Generative Modeling v2](https://arxiv.org/html/2211.01916v2)

§§2.1–2.3 核 v2 对已有组合界的修正（Cor. 3 的缩放后平滑代理及误差口径），以及新增的带缩放、截断与尾部条件的纯平方 Wasserstein 保证（Cor. 4）。Theorem 2 的早停 KL 从平滑目标指向采样分布；理论步数不能和硬件时延或实际训练开销互换。

### [Distillation Policy Optimization v2](https://arxiv.org/html/2302.00533v2)

相对 [v1](https://arxiv.org/html/2302.00533v1) 的结果表未变，但 v2 移去 PPO v2 环境对主对照 v3 环境的披露。不能依据新版的缺省说法判定环境对齐或已经重跑；不把后续撤回倒填成 v2 当窗事实。

## 5. 缺口与下一步

- 本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：各受阻机构需要相应的同期原题录、FAIR 合同日期内的后续分页，或带可核公开日期的具名原发。Google Systems 对 XLA tile size 成果的汇总没有可验证部署日、新工件或可比分母；仅获得同部署的具名原件和条件后重开，不采用总计数。腾讯混元只在用户解除后访问。
- PEX 与 Single Model/Lipschitz 有较早同核心稿/报告，无当窗独立新贡献的实证，不作本窗确定候选；老论坛与 Workshop 正文有平台限制。只在获得相应的单件可读历史版本及可核日期、能够确认具体新增对照的原件时重开对应家族。

## 6. 复核

复核者：Pauli（本日报及书稿非作者，汇总 Laplace 的已核部分）

结论：通过

[完整日级回执](../_sources/daily-20230204/FINAL_INDEPENDENT.md)核实际原件、停止范围、12 个候选的证据与 Books 处置及外部隔离事由，复用[先前准入](../_sources/daily-20230204/ADMISSION_FIRST_HALF_INDEPENDENT.md)、[后七项](../_sources/daily-20230204/SECOND_HALF_INDEPENDENT_PAULI.md)和 [LQAE 实际写入](../_sources/daily-20230204/LQAE_POST_INDEPENDENT.md)。已读回微调目标、取样条件和 v2 新旧界的修正。V3 结构检查另行通过。
