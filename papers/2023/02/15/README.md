# Daily Research — 2023-02-15

**规范：** V3
**窗口：** 2023-02-14 ～ 2023-02-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:08:05+08:00

## 1. 结论

12 项具名 v1 事件通过日级独立复核：11 项机制证据及 ControlNet 的窄论文增量，不重报其窗外权重和原方法。代码评分不等实际功能测试，检索召回可能牺牲流畅度，子字节算子模拟不等生产端到端。逐项 Books 判断已独立复核，无书稿改动。恢复的 arXiv 回放是 02-13 旧榜，本窗缺失的原榜及各机构目录按 §5 隔离，不称全面覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 原件 1,492 项，裁窗零；Research 精确 CDX 200 空。 | 受阻 | 未恢复同期 Research 历史目录，RSS 不代全源。 |
| SRC-ANTHROPIC | Research/News 精确 CDX 200 空；[具名自纠研究页](https://www.anthropic.com/research/the-capacity-for-moral-self-correction-in-large-language-models) 标签 02-15，不是本窗机构候选。 | 受阻 | 缺同期目录或具名官方原发证据。 |
| SRC-GOOGLE-AI | [Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-13T16%3A00%3A00Z&published-max=2023-02-14T16%3A00%3A00Z&max-results=50) 零，Pubs/旧 DeepMind 精确 CDX 空，最近分别为 [02-06 Pubs](https://web.archive.org/web/20230206211302/https://research.google/pubs/)与 [02-16 Blog](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog)。 | 受阻 | Blog Atom 已查，Pubs/DeepMind 缺可核本窗目录。 |
| SRC-META-AI | [Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-13T16%3A00%3A00Z&before=2023-02-14T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 一项高管变动非技术；[FAIR 02-14 首页](https://web.archive.org/web/20230214071630id_/https://research.facebook.com/publications/) 实取十卡，标签未见 02-14。 | 受阻 | 首页不覆盖 FAIR 动态后续页，目录标签也不证首发。 |
| SRC-QWEN | [阿里云具名通义发布时间](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 晚至 04-11，开放模型也窗外。 | 不适用 | 只限所列通义/Qwen 路径。 |
| SRC-DEEPSEEK | Research 精确 CDX 请求 TLS 35；[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder)具名项目明显后发。 | 受阻 | 需要真实同期目录或日级作者原件，TLS 不充零。 |
| SRC-MOONSHOT | Kimi Blog 精确 CDX 请求 TLS 35；[现项目目录](https://www.kimi.com/en/help/new-user-guide/overview)非当时原件。 | 受阻 | 需要可核日的同期目录或具名技术原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 用户明确解除后才重开。 |
| SRC-ZAI | Research CDX TLS 35，GLM-130B 当窗默认分支原 API 为 403 限额。 | 受阻 | 不绕过或当空；仍需正式历史研究目录。 |
| SRC-BYTEDANCE-SEED | [官方年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 2023 四类型第一页均 `total=0; has_more=false`。 | 已检查 | 仅当前接口年档回填。 |
| SRC-BAIDU-ERNIE | ERNIE Blog CDX TLS 35，ERNIE 原仓当窗默认分支匿名查询 403 限额。 | 受阻 | 需当时技术论文/博客目录；限制不绕、不当空。 |
| SRC-XIAOMI-MIMO | [官方项目时间线](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)具名首代开源推理模型为 2025-04。 | 不适用 | 只限 MiMo 指定路线。 |
| SRC-MINIMAX | 中英技术 Blog CDX TLS 35；[官方公司资料](https://ir.minimax.io/corporate-information/company-profile)只足以确认窗前已存在。 | 受阻 | 缺可核日期的同期研究/技术列表。 |
| SRC-ARXIV | [精确与扩展 CDX、真实旧页头和 v1 日期联合界](../_sources/daily-20230215/DISCOVERY.md#实物边界及精确-doi-联合日期)，DataCite 同窗 1,000 + 163，两页全取；按主题定点取确版，[独立准入复算](../_sources/daily-20230215/ADMISSION_COORDINATOR.md)。 | 受阻 | 具名 v1 已处理；无法恢复本日原榜，特别是 Cross/Replace。旧回放及登记不代原榜。 |

## 3. 候选与判断

[独立首批校准](../_sources/daily-20230215/ADMISSION_COORDINATOR.md)通过以下 12 个 v1 事件及分层排除；ControlNet 限本窗论文新增证据，不称全新方法或工件。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Decision Transformers for Text Games v1](https://arxiv.org/abs/2302.05507v1) | 2023-02-14 | 按实际文字观察估计目标回报，再选动作；另用未来观察训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一游戏系列、模拟器有效动作列表和示范轨迹的有限证据，不作通用 Agent 评判。 |
| [CodeBERTScore v1](https://arxiv.org/abs/2302.05527v1) | 2023-02-14 | 代码表示可读题意，但评分只让代码 token 参与相似比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：参考相关性是代理，不替代实际功能测试，早底模不代表同指标。 |
| [Attribution and Fluency v1](https://arxiv.org/abs/2302.05578v1) | 2023-02-14 | 同上下文预算下，更多检索候选可能改善有据程度同时损伤对话表达；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 证据实际交付](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名)并将检索、消费和支持分开；不采用论文代理阈值。 |
| [CEIL v1](https://arxiv.org/abs/2302.05698v1) | 2023-02-14 | 学习按查询的示例集合得分，将候选相关和集合冗余分别计入；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md)在固定示例数后已讨论按边际主题缺口补互补信息，并独立验收任务；不增加一套选择器实现。 |
| [Reparameterized Discrete Diffusion v1](https://arxiv.org/abs/2302.05737v1) | 2023-02-14 | 用反向离散分支将训练的匹配条件、去噪概率和推断路由分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先对齐预测参数化再对齐离散事件与采样时钟)已有参数化、目标和实际采样三方一致性及可重掩不等精确采样。 |
| [VQ-WAE v1](https://arxiv.org/abs/2302.05917v1) | 2023-02-14 | 用分布对齐与占用正则和重构并列优化离散码；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 离散表示](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离散表示)已区分量化误差、码利用和可预测性；不普遍采用图像码本目标。 |
| [CMoA v1](https://arxiv.org/abs/2302.05936v1) | 2023-02-14 | 适配器专门化与原型更新承担持续分类中的不同职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模分阶段类/域迁移，不据保留原型认证无遗忘或隐私。 |
| [Quark v1](https://arxiv.org/abs/2302.05996v1) | 2023-02-14 | 子字节向量 ISA 把 bit-serial dot 和打包都算入算子；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化的执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)区分数值布局、打包和实际执行，不把 Quark 的 EDA 数据改写为部署收益。 |
| [Multimodal Contrastive Learning v1](https://arxiv.org/abs/2302.06232v1) | 2023-02-14 | 对齐问题可写成受权重影响的跨模态谱估计；错配与无配对代价不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：线性潜变量、SNR 和初始化前提，不从解析条件改写现代非线性对齐。 |
| [ReLU and Softmax in Transformer v1](https://arxiv.org/abs/2302.06461v1) | 2023-02-14 | 权重变换改变随 slot 数的方差与稀疏程度，不能作为无状态替换；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 权重分配](../../../../books/part-02-model/14-self-attention.md#softmax-分配权重value-完成读取)已明确概率归一与读取算子职责；局部 ReLU 配方不代标准注意力。 |
| [Model Grafting v1](https://arxiv.org/abs/2302.06600v1) | 2023-02-14 | 从已微调模型事后定位可迁移参数，与先验约束可训练参数不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：基地模型、任务、搜索和重训预算受限，不把稀疏权重解释成可移植能力或训练开销减少。 |
| [ControlNet v1 新证据](https://arxiv.org/abs/2302.05543v1) | 2023-02-14 | 窄论文证据：定性比较基线、训练快照及去噪后半段关闭条件的限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窗前核心与权重不重报，v1 定性差分不足以改变通用控制强度与质量约束。 |

## 4. 证据与知识整合

### [Decision Transformers for Text Games v1](https://arxiv.org/abs/2302.05507v1)

[§§2.2–2.3、4、5 / Tables 2–3](https://arxiv.org/html/2302.05507v1#S5.T3)：从观察预测目标、通过指数倾斜提高大回报目标的采样权重，避免测试前先知游戏最大值；未来观察是训练辅助目标，不是执行时的真实预测回报。五个同系列 Jericho 游戏、五 seed、有效动作来自引擎，训练轨迹用人工 walkthrough 前缀加随机偏离。聚合四种目标条件的均分加观察损失是 24.71%→33.34%（各游戏按人类最高分归一）；Table 2 的不同目标在不同游戏有反转，且不把有限轨迹协议外推到真实环境。

### [CodeBERTScore v1](https://arxiv.org/abs/2302.05527v1)

[§2.2、§§4–5](https://arxiv.org/html/2302.05527v1#S2.SS2)：候选和参考分别连同同一题意编码，最终只配对代码 token；作者还评估标点屏蔽与偏重召回的 F3。CoNaLa 人工偏好 Kendall `τ`，chrF .470 对本法 .517（Table 1，三次均值）；多语言 HumanEval 功能正确性 Table 3 的平均 Spearman .395，但 Java 的 METEOR .383 高于本法 .369。是相似度与已测功能的关联，不是单测或安全证明；[早期底模](https://huggingface.co/neulab/codebert-java/commits/main)和[后发行工具包](https://pypi.org/pypi/code-bert-score/json)不替代本窗指标事件。

### [Attribution and Fluency v1](https://arxiv.org/abs/2302.05578v1)

[§§4–5、§7.4 Fig. 4–5](https://arxiv.org/html/2302.05578v1#S7.SS4)：在 QReCC 去语境问题中分测 AIS 和流畅性/对话质量；端到端 NLI 对人评一致 75%，多数类基线 60%，切成两句窗并取局部最大后达 87%，只能用作本协议的代理。在同 100 例、540B PaLM、温度 0 下用金标/非证据和对话历史交换模拟检索召回，top-k 相对 top-1 可增归因而损流畅；该对照没有直接实测任意检索器，固定近似长度也不是生产吞吐匹配。

### [CEIL v1](https://arxiv.org/abs/2302.05698v1)

[§§3.1–3.3、§4 Table 6](https://arxiv.org/html/2302.05698v1#S4.T6)：用冻结推断模型对候选集合的偏好监督 DPP，权衡查询相关和组内冗余；测试先 KNN 缩池再增量 Cholesky 贪心近似 MAP，不求全局最优。固定 CEIL 表示下 DPP 对 TopK，SST5 45.78→47.05，MRPC 81.37→80.15；不把多样性当方向一致。原版的近邻候选 100、典型 shots 16，额外选择与更长上下文仍需计费，未证通用加速。

### [Reparameterized Discrete Diffusion v1](https://arxiv.org/abs/2302.05737v1)

[PDF §§3–4、Proposition 4.1](https://arxiv.org/pdf/2302.05737v1#page=4)将离散反向步骤拆成噪声/干净分支，精确转写依赖原前向核和路由分布；在所声明近似下训练化为对不匹配真值的 token 加权 CE。推断的 confidence 子集路由不是原随机轨迹等价的保证。[Table 1](https://arxiv.org/pdf/2302.05737v1#page=7) 同 10 迭代的 absorbing IWSLT14 从 28.32 到 33.91 BLEU，仍低于 AR 34.51；Table 2 同 10 迭代检验的是 QG/QQP，QG 的 RDM-absorbing BLEU .1791 高于 DiffuSeq .1731，但 ROUGE-L .3565 低于 .3665。迭代数不可当同硬件同环境实际耗时。

### [VQ-WAE v1](https://arxiv.org/abs/2302.05917v1)

[§2.2 Eq. (8)、§4 Tables 1–3](https://arxiv.org/html/2302.05917v1#S4.T1)用每位置的概率码权重、带熵最优传输及近均匀正则，重构仍经确定性解码。CIFAR-10 的同 8×8 latent/512 码中，较 SQ-VAE 的码本困惑度 434.8→497.3、rFID 55.4→54.3，但 PSNR 26.11→25.93；生成还另训生成模型，不用重建结果替代生成质量。OT 优化和解码要算成本，不从较高占用推断语义或码率。

### [CMoA v1](https://arxiv.org/abs/2302.05936v1)

[§§3.2–3.3、4.1/4.4及 Table 5](https://arxiv.org/html/2302.05936v1#S4.T5)：对图像 ViT 做样本相关适配混合，同时为历史类存中心并校准监督，不是动态权重一种机制独占收益。mini-DomainNet 的 base 遗忘指标相对 EWC 26.50→19.90，novel 均分 60.67→69.07，但单阶段未全胜；未见 Painting 域为另一路评价，不能用已见任务指标代替。额外适配器与原型存储仍收费，rehearsal-free 不授隐私承诺。

### [Quark v1](https://arxiv.org/abs/2302.05996v1)

[§III.A、§IV.A/B、Tables I–II](https://arxiv.org/html/2302.05996v1#S4.SS1)：RISC-V 自定义指令把位平面打包和 AND/popcount/移位累加放入向量路径，仍需格式转换与高精度外围。CIFAR-100、ResNet-18、batch=1，Questasim 模拟中 INT2 带打包的层级平均比 Ara INT8 快 5.67 倍；INT2 76.81% 对 INT8 78.45%，INT1 降到 57.32%。22FDX 的面积/静态功耗另由工具综合和布局估算，不能混成实芯片、同精度或 GPU/全服务净速。

### [Multimodal Contrastive Learning v1](https://arxiv.org/abs/2302.06232v1)

[§§2–4、§5 Table 1/Fig. 2](https://arxiv.org/html/2302.06232v1#S3.SS2)：线性编码时，更新受加权跨模态协方差影响；可恢复条件含协方差条件数、SNR 与足量真配对。错配会改变交叉统计，补未配对数据的办法则要求已有配对初始化再找高置信匹配。模拟中扰动率 .30 的无 partition 准确率 .159 对 `k=10` .662，但 .10 下 .684 对 .675，说明不是总要加此步骤；合成潜变量上的进步不能泛用到 CLIP 或零配对无监督对齐。

### [ReLU and Softmax in Transformer v1](https://arxiv.org/abs/2302.06461v1)

[§§3.3、4.1–4.3、Tables 2/6](https://arxiv.org/html/2302.06461v1#S4.T2)：ReLU 不会像 Softmax 自动限制总权重，值槽数量改变输出尺度；作者加与槽数相关的方差缩放、另看稀疏度/熵。IWSLT14 朴素 ReLU 不收敛，加缩放 33.19 BLEU 对原 Softmax 34.22；Europarl7 长度 1024 的 ReLUFormer 32.89 对 Transformer 31.74，另含训练正则。不能从长文翻译一项数值推出两种读取代数等价或部署提速。

### [Model Grafting v1](https://arxiv.org/abs/2302.06600v1)

[§§2–3、§5 / Tables 2/5](https://arxiv.org/html/2302.06600v1#S3.T2)：先独立完成微调，再优化 mask，把少量任务参数移植回同底座。RoBERTa-base 的 13 个任务、至多 0.01%（小于 8,500 参数）的区域，在所测配置一般保留约 95% 的原微调性能，分母是任务指标而非模型能力总量；Table 2 的 TREC 64-shot 93.1→86.8 低于 95% 保留，不能照录“所有”断言。Table 5 的连续 QNLI 从普通连续微调 67.5 到 grafting 86.5，仍低于单任务 88.0；掩码搜索、原微调、回归都计费，不证任意组合、落地训练省算或普遍持续学习。

### [ControlNet v1 新证据](https://arxiv.org/abs/2302.05543v1)

[§4.3 Fig. 20–22](https://arxiv.org/html/2302.05543v1#S4.SS3)加入同类深度条件化的无 ControlNet 分支对照、训练中支持条件的转折快照和 Canny 训练集规模视觉对照；所报默认 DDIM 20 步、CFG 9.0，不是同预算定量分布证据。[§4.6 Fig. 27](https://arxiv.org/html/2302.05543v1#Sx1.F27)前半仍使用控制、后半改标准 SD 后可不再保持形状，不能宣布一条通用步数阈值。只认这一组 v1 新见对照；[早期权重卡](https://huggingface.co/lllyasviel/ControlNet/raw/703a9194e2224a498d610a8384aa7edbb6dc24e3/README.md)早已说明条件化权重与接口，本日不收原方法、旧工件或后来新版的定量结果。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- arXiv 原榜仍缺实际 `Tue, 14 Feb 23` 页头；有同期 CS 原公告或具名同日确版原件时仅补对应 Cross/Replace 或该条目。[CR-CIM v1](https://arxiv.org/abs/2302.06463v1) 收件→登记跨日，需官方精确发布证据或见同窗具名作者原发才重开，不借后发 ISSCC 2024 倒填。
- OpenAI Research、Anthropic Research/News 各需同期原研究分页、日期可验的具名原发；Google Pubs/DeepMind 各需同期发表目录载荷或原技术正文；Meta FAIR 需相应后续分页或未出现在首页的具名技术发布。RSS、近邻目录和十张首页卡片不代对应历史档。
- DeepSeek、Kimi、Z.ai、ERNIE 与 MiniMax 各需可读当窗官方技术目录或带日戳的具名原件；不绕过 403，不把 TLS、缺页或当前项目索引当零命中。Hunyuan 仅在用户解除暂停时重开。

## 6. 复核

复核者：本对话协调者（非本日报告作者）
结论：通过

[日级独立复核回执](../_sources/daily-20230215/FINAL_INDEPENDENT.md)复核实际 12 项证据、逐项 Books 决定、来源及影响性排除和终态恢复条件；复用已通过的[独立准入](../_sources/daily-20230215/ADMISSION_COORDINATOR.md)。本日无 Books 写入，V3 校验接口，不代语义验收或弥补历史原件。
