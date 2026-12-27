# Daily Research — 2023-03-08

**规范：** V3
**窗口：** 2023-03-07 ～ 2023-03-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:25:02+08:00

## 1. 结论

已恢复实际标示 3 月 7 日公告的全 CS 原榜。16 个 New 与 4 个重要 Replace，共 20 个家族完成确版证据审阅、Books 处置与日级独立复核。重点区分跨层存储容量与等配置速度、离线输出偏差约束与实测质量、普通代码的有限执行分母、以及更版的实质新证据和旧版结果。6 项已有章节具体论点覆盖，14 项仅报告，无共享写入。Google USM 是增加研究访问申请入口，不重收原论文或计为通用 API 发布；机构档案缺口保留在 §5，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research index](https://web.archive.org/web/20230306160716id_/https://openai.com/research)及 [News RSS](https://openai.com/news/rss.xml) 本窗定点校对，无新研究条目 | 已检查 | 不推断原站历史目录完整 |
| SRC-ANTHROPIC | 旧 Research 具名入口的同期 CDX 空 | 受阻 | 同期带日期的正式研究题录或具名原文 |
| SRC-GOOGLE-AI | [官方 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-06T16%3A00%3A00Z&published-max=2023-03-07T16%3A00%3A00Z&max-results=50) 有 USM；PaLM-E 从 arXiv 原榜恢复；Pubs、DeepMind 同期无可核目录 | 受阻 | 目录缺口待同期日期题录或具名原文；USM 不重复计旧论文 |
| SRC-META-AI | 官方 Newsroom 本窗 1 条平台策略，不是研究；FAIR 旧 Publications 同期 CDX 空 | 受阻 | 同期 FAIR 题录或具名原文 |
| SRC-QWEN | [首代具名公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)晚于本窗 | 不适用 | 不扩扫集团其他研究 |
| SRC-DEEPSEEK | 具名研究入口同期 CDX 空 | 受阻 | 同期第一方技术题录或原发布 |
| SRC-MOONSHOT | [第一方成立记录](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)晚于本窗 | 不适用 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问、不恢复 | 受阻 | 用户解除暂停后方可核相应窗口 |
| SRC-ZAI | 具名研究入口同期 CDX 空 | 受阻 | 同期 GLM 技术题录或带日证原发布 |
| SRC-BYTEDANCE-SEED | 具名 Research 入口同期 CDX 空；非作者复取[官方 2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)，`article_type=1..4` 以 `x-tt-locale` 指定 `en-US`／`zh-CN`，请求均成功且到终页（`has_more:false`），分得 11/0/0/0 与 0/0/0/0；可见日期标签在 02-20 与 05-25 之间没有北京 03-07 条目 | 受阻 | 当前地区切片不能代同期完整目录；需同期 Seed 技术题录或带公开日期的具名原发布 |
| SRC-BAIDU-ERNIE | 文心具名技术博客同期 CDX 空 | 受阻 | 同期文心正文及原发布日期 |
| SRC-XIAOMI-MIMO | [MiMo 具名公开](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚于本窗 | 不适用 | 无 |
| SRC-MINIMAX | 具名研究博客同期 CDX 空 | 受阻 | 同期技术题录或带日证原发布 |
| SRC-ARXIV | [实际全 CS 原榜](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new) New #1–509／Cross #510–586／Replace #587–948，948 条为宽发现范围；DataCite 1,232 个不同 DOI 只辅助；逐项处理限主线及具影响更版 | 已检查 | 具名重要改版、保留项与范围抽检见 [DISCOVERY](../_sources/daily-20230308/DISCOVERY.md) |
| SRC-OPENREVIEW | 按需定点核 MPT、HiCLIP 主会同核心原件及 2023 主会公开规则 | 已检查 | 不推精确早稿时刻、不扩大到其它会议论文 |

## 3. 候选与判断

独立[首六项](../_sources/daily-20230308/ADMISSION_FIRST_SIX_INDEPENDENT.md)、[其余九项 New](../_sources/daily-20230308/ADMISSION_REST_NEW_INDEPENDENT.md)与[具名 xCodeEval／四个 Replace](../_sources/daily-20230308/REPLACE_ADMISSION_INDEPENDENT.md)均基于同一原榜和精确版本；公告日期取北京时间 03-07，不用回放捕获或提交时刻代替。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Fast Training-Free Compression for ViTs](https://arxiv.org/abs/2303.02331v1) | 2023-03-07 | 早层延迟合并、局部与全局合并分配视觉信息预算，实际吞吐受搬运影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MetaGrad](https://arxiv.org/abs/2303.02347v1) | 2023-03-07 | 延迟参数更新让后继任务损失训练梯度量化器，不是已实现低比特反传；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Calibrating Transformers via Sparse Gaussian Processes](https://arxiv.org/abs/2303.02444v1) | 2023-03-07 | 解耦依赖输入的注意力均值与共享诱导键估协方差，分看校准、预测和域外检测；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Outline First, Details Later](https://arxiv.org/abs/2303.02490v1) | 2023-03-07 | 将同尺度的干预时点和方向分开核，轨迹几何不等任意模型粗细顺序；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Prismer](https://arxiv.org/abs/2303.02506v1) | 2023-03-07 | 复用冻结专家，以固定输出 token 的读口适配可变输入，不消除专家前向；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pre-Trained Model Reuse in the Hugging Face Registry](https://arxiv.org/abs/2303.02552v1) | 2023-03-07 | 用调查与被动记录分开查出处、复现证据和部署适配；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代) |
| [Angel-PTM](https://arxiv.org/abs/2303.02868v1) | 2023-03-07 | 训练张量以页跨异构存储，绑定计算和搬运调度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md#offload-把状态放到更慢层级) |
| [Dynamic Prompting](https://arxiv.org/abs/2303.02909v1) | 2023-03-07 | 学习实例级提示的介入位置、长度与向量，消融收益并不一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [xCodeEval](https://arxiv.org/abs/2303.03004v1) | 2023-03-07 | 以编译器和测试输入固定普通代码执行，程序样本、题目和生成次数是不同分母；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从成功层次定位输入接口与证明失败) |
| [Zero-Shot Functional Compositionality](https://arxiv.org/abs/2303.03103v1) | 2023-03-07 | 分验组件与不给中间结果的组合，显式流水线另作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Rotation Invariant Quantization](https://arxiv.org/abs/2303.03106v1) | 2023-03-07 | 全局偏差预算经共享尺度形成分层权重量化，不能把代理约束读成准确率保底；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongEval-Retrieval](https://arxiv.org/abs/2303.03229v1) | 2023-03-07 | 同主题按月更新查询、网页正文与软相关标签，法语与译本另验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Multimodal Prompting with Missing Modalities](https://arxiv.org/abs/2303.03369v1) | 2023-03-07 | 以缺失样式提示冻结模型，但保留真实输入缺失与不同行为切片；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态) |
| [To Stay or Not to Stay in the Pre-train Basin](https://arxiv.org/abs/2303.03374v1) | 2023-03-07 | 控制循环训练扰动，定位共享初始化下多样性收益的有限反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PaLM-E](https://arxiv.org/abs/2303.03378v1) | 2023-03-07 | 将传感观测的连续表示接入文字序列，分别比较冻结、混合数据与下游消费者；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#模型整合改变学习接口不消除执行接口) |
| [Restoration-Degradation Beyond Linear Diffusions](https://arxiv.org/abs/2303.03384v1) | 2023-03-07 | 在明确光滑条件下为确定性反向采样建立非渐近误差结论；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LIMPQ v5](https://arxiv.org/html/2203.08368v5) | 2023-03-07 | 重要修订：增加 DiffQ 参照并更正旧表字段，原方案量化结果不变；不重复评分 | 深入完成 | 仅报告 |
| [U-ViT v3](https://arxiv.org/html/2209.12152v3) | 2023-03-07 | 重要修订：增加同 checkpoint 下 DPM-Solver 步数和 FID 的关系；不重复评分 | 深入完成 | 仅报告 |
| [Chain of Hindsight v5](https://arxiv.org/html/2302.02676v5) | 2023-03-07 | 重要修订：更正默认反馈数的公开约定，指标未变；不重复评分 | 深入完成 | 仅报告 |
| [Hyena v2](https://arxiv.org/html/2302.10866v2) | 2023-03-07 | 重要修订：增加 1024 token 的视觉比较点以及两种 patch 的配置说明；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Fast Training-Free Compression for ViTs](https://arxiv.org/abs/2303.02331v1)

v1 §§3–4 中 DFE 先让早层稠密、后段再减少 token；LGTM 增局部和全局合并选择，减少 FLOPs 的顺序不等同实际吞吐。[Fig. 5](https://arxiv.org/html/2303.02331v1#S4.F5) 扫描配置的准确率与 GFLOPS，不画吞吐曲线。用现成 224 px、patch16 的 ViT，RTX A6000、batch 32、50 次平均，[§4.1](https://arxiv.org/html/2303.02331v1#S4.SS1) 和 [§4.3.1](https://arxiv.org/html/2303.02331v1#S4.SS3.SSS1) 给出了原文的吞吐比较：纯 DFE 高于完整组合。作者将差异联系到排序和搬运，未单独消融每种机制的墙钟。[Table 2](https://arxiv.org/html/2303.02331v1#S3.T2) 原 ViT-B/16 不跳层损失 4.14 个百分点、前两层不合并为 1.18，另训 SAM 的基线本身却低于原 ViT（80.28 对 84.58），不能把 SAM 结果或成本当现成权重免费获得。只报告这条硬件和数据下的合并配置；不把 FLOPs 或吞吐换算为任意请求延迟。

### [MetaGrad](https://arxiv.org/abs/2303.02347v1)

v1 §4.1 Fig. 1 在反传已有全精度权重梯度后才给共享梯度超网络，通过延迟一迭代的可微参数更新，让后继任务损失回传训练这份转换。既不把全精度梯度计算消掉，也不是把上一轮误差作为普通通信 residual。[Tables 1、3](https://arxiv.org/html/2303.02347v1#S5.T1) 的 CIFAR-10 ResNet-20 INT4 比较，自家准确率 91.20%、FP32 91.36%，表中传统对照标 `UINT8` 为 73.45%；不把这一行标记改写成等实现成本的现代量化栈。MultiFC→DualLSTMFC 的小对照 91.06→91.20 也不能替代整数核或全训练算时。超网络状态、持有全精度梯度、下一轮图和训练量化实际执行都要单独验，只报告这组损失感知对照。

### [Calibrating Transformers via Sparse Gaussian Processes](https://arxiv.org/abs/2303.02444v1)

v1 §§3–4 用有效对称核的稀疏 Gaussian process 估计 attention 输出不确定性；解耦做法保留输入相关 keys 为均值服务，以每头共享诱导 keys 报协方差。CoLA [Table 14](https://arxiv.org/html/2303.02444v1#A7.T14) 的域外结果，SGPA 的 MCC 22.9190 对 KFLLLA 18.6250，但 ECE 0.2257 对 0.0361，低 ECE 未同时给更高预测质量。[Table 5](https://arxiv.org/html/2303.02444v1#A6.T5) 的 CoLA 227 样本批、GTX 2080 Ti、十次 MC，SGPA 2.358 s 对 MCD 1.839 s；不给任意 batch 实时主张，不将集成、校准或检测排名混用。Ch66 已规定排序、概率校准、域移复测和放行分责，本实验作为受限验证。

### [Outline First, Details Later](https://arxiv.org/abs/2303.02490v1)

v1 §§3–5 的可计算模式在 Gaussian-like 分布设定下分析轨迹，并非对实用模型的分阶段训练合同。§6.2 固定扰动幅度和方向，较早时点往往改变更多；定同一时点，轨迹主成分方向和普通高维噪声的结果又不同，不能把「早」作为独立充分条件。已知早晚变化的定性现象不是本稿首创；新证据是方向、时点及轨迹几何的区分。[App. B Table 2](https://arxiv.org/html/2303.02490v1#A2.T2) 的 CIFAR-10 DDIM 状态需 2 维解释 99.9% 变异，更新量 4 维；Stable Diffusion/PNDM 分别为 5 和 34，配置不等，不外推统一低秩。多次采样、干预和 PCA 是诊断成本，不等能在线跳过去噪步；不取图像，只保留报告证据。

### [Prismer](https://arxiv.org/abs/2303.02506v1)

v1 §§3–5 的冻结专家先生产多路特征，Experts Resampler 用固定数查询汇聚可变输入，限制交给下游读口的 token 宽度，不限制专家自身的总前向或参数驻留。[Tables 2–3](https://arxiv.org/html/2303.02506v1#S4.T2) 以同 12.7M 图文对比较 BASE：PrismerZ 105M 可训练／275M 总，Prismer 160M／980M；VQAv2 test-dev 76.6→76.8，NoCaps Out 105.8→111.7。缩短训练的 Table 5 中 64→128 latent 的 VQAv2 72.79→70.28；Fig. 5 的专家数量平台、深度受损和噪声试验不授权部署时任意缺专家。图文阶段用量不冲抵专家预训和执行；仅报告这个有条件的复用实验，不把冻结当专家免费。

### [Pre-Trained Model Reuse in the Hugging Face Registry](https://arxiv.org/abs/2303.02552v1)

仅采用 v1 §IV-A、[VI-B](https://arxiv.org/html/2303.02552v1#S6.SS2)、Table I 与相关被动文档分析。12 名生态内自选参与者区分训练来源和变更能否追踪、训练配置能否复现、模型在目标环境能否移植；文档字段与实际可验证证据不同，缺字段不证明不能复现，也不输出有可执行载荷的例子。离线测量只覆盖当时可解析和匹配样本，受样本选择、文档缺失和框架／硬件条件影响，不能推普遍比例；元数据维护、兼容性实测及人工核验有成本。Ch59「Producer provenance 与 consumer compatibility evidence 不能由一张 Model Card 混代」已把声明者、目标消费者与缺失证据分责，不需追加旧注册表数字。

### [Angel-PTM](https://arxiv.org/abs/2303.02868v1)

v1 §§4、6 以可迁移 Page 组织训练张量，把驻留、远端通信和调度的就绪状态明确绑定；分层搬运允许更大 batch，但会新增 PCIe/主存/SSD 压力。单服务器 [Table 5](https://arxiv.org/html/2303.02868v1#S6.T5) 的 GPT-28B 是 DeepSpeed batch 36、7.61 samples/s 对 Angel-PTM batch 38、10.99 samples/s，不是同 batch；8 卡下 1.7B 尺寸比 Megatron-LM 反慢约 2.4%，页管理不是免费。Table 6 的 10T 同 576 GPU 下 Lock-Free 的 317.82→942.31 samples/s 同时验证损失 0.853→0.861，不签训练语义／质量不变。Ch39 已覆盖页身份、跨主存与 NVMe 的关键路径及同配置验收，硬件和容量数据只留本报；此 arXiv 项不恢复 Hunyuan。

### [Dynamic Prompting](https://arxiv.org/abs/2303.02909v1)

v1 §§3、5–6 区分把软提示插在何处、按什么实例产生向量，以及提示长度本身；冻结 T5 不冻结这些附加状态。[Table 4](https://arxiv.org/html/2303.02909v1#S5.T4) 的 T5-Large few-shot 五任务均值，固定位置 58.55、学习位置 60.66、实例向量与位置组合的一个顺序 63.53，不把全差额归单一轴。[Table 6](https://arxiv.org/html/2303.02909v1#S6.T6) 的 Large 长度干预在 BoolQ 81.20→83.46，CB 却 87.50→76.78。提示产生网络、搜索及总 token 数需要另算，作者的 baseline 不等同容量/计算完全匹配；保留特定语言任务的适配反侧，不写成普遍模型侧能力。

### [xCodeEval](https://arxiv.org/abs/2303.03004v1)

New #356。v1 §§3.1、4.1、5.2.1 规定普通程序给定同一测试输入比较执行输出，成功能运行和通过所有给定测试是两份判断；[Table 3](https://arxiv.org/html/2303.03004v1#S4.T3)固定语言运行环境版本，[Table 4](https://arxiv.org/html/2303.03004v1#S5.T4) 的 synthesis 是 11 种语言、5,545,785 个训练程序，验证／测试 108／979 是题目描述，不把每项乘以语言数。pass@k 还依赖采样次数和执行预算，按题隔离并不保证训练资料绝无重叠；有限测试不能证明对所有输入形式等价。Ch66 对输入、执行成功与形式验证另取证的原则已存在。只收这一普通功能协议，不取样例、数据实物或运行代码，后发仓不补日期。

### [Zero-Shot Functional Compositionality](https://arxiv.org/abs/2303.03103v1)

v1 §§3–5 用 StylePTB 的原子转换和复合转换分开训练对照；顺序串接原子模型有实际中间输出，不等模型一次完成新组合。[Table 3](https://arxiv.org/html/2303.03103v1#S4.T3) 的八种组合 exact match 按各组合测试样本数加权：显式流水线 86.55、零样本直接 Prompt 39.31、另有组合训练的 L2C Prompt 79.57；这里的 L2C 并非没有看过辅助组合。匹配训练样本数的 Table 6 也有首个组成动作见过与第二个见过的 66.62／80.40 反差。模板、组合顺序、训练样本支集及流水线调用费用仍会改变可比性，不能从 GPT-2／T5 推全部模型不会组合。

### [Rotation Invariant Quantization](https://arxiv.org/abs/2303.03106v1)

v1 §§3–5 在高率近似和所设 rate-distortion 条件内，使用共同搜索变量与各层权重范数形成不同层量化步宽；优化的是指定的参数失真和输出偏差约束，不是运行时延或任务准确率硬门。[Table 2](https://arxiv.org/html/2303.03106v1#S5.T2) 的未剪 ResNet-50 7.31× 权重压缩、ImageNet Top-1 76.14→75.88，未剪 YOLO 的 mAP 55.7→54.7，不能将偏差列和 mAP 退步列作同一个阈值；带星还预先剪枝，不把总倍率全归量化。校准、变长载荷、解码布局和可用内核须另验；只报告这份数学和压缩配置的受限权衡。

### [LongEval-Retrieval](https://arxiv.org/abs/2303.03229v1)

v1 §§2–6 的跨时评估共享主题，不强行共享每月实际查询；网页正文、日志取样和位置偏差校正后的点击软标签随子集重收，拟议的人审不是首版已有真值。§8 [Tables 4–5](https://arxiv.org/html/2303.03229v1#S8.T5) 只是训练语料的两个查询子集，Terrier heldout 法语 NDCG 0.3540、英文译本 0.2689；不是跨月相关性衰退或索引变旧幅度。翻译、切分、版本、采集及刷新成本是额外的测量条件。不直接推广为在线 RAG 忠实性或把点击转写为用户事实；保留受限检索集实现。

### [Multimodal Prompting with Missing Modalities](https://arxiv.org/abs/2303.03369v1)

v1 §§3–4 给冻结的多模态主干加按已知缺失模式选择的输入级或 attention 级提示，不恢复缺掉的图像或文字。[Table 1](https://arxiv.org/html/2303.03369v1#S4.T1) 在作者合成缺失率 70%、Food-101 图像可用 100%／文本 30% 下，基线／输入级提示为 66.29／74.53；反过来 30%／100% 为 76.66／86.18，不能作为模态对称的比较。训练与测试有明确的缺失人口，未覆盖不可检测故障或真实相关掉线；主干冻结仍须做提示训练、前向和独立切片验收。Ch23 已把输入可用性、补零与可靠性分开，保留该任务数字作为局部对照。

### [To Stay or Not to Stay in the Pre-train Basin](https://arxiv.org/abs/2303.03374v1)

v1 §§3–5区分同一 ImageNet checkpoint 微调多个成员的 Local DE、独立预训起点的 Global DE，以及从单起点用循环学习率收集的 SSE/FGE。ResNet-50 的 [Table 1](https://arxiv.org/html/2303.03374v1#S5.T1) 在 55 成员、CIFAR-100 的监督预训 Local／Global 为 85.52／87.15，自监督为 87.18／88.17；Global 已花额外预训练。Fig. 1–2 中从中等循环跨到较高学习率／长周期，能拉开线性插值质量障碍但大集合反而退化。由有限连线和循环设定只能识别此处的低损失域，不能给全局优化保证；训练、保存和推理集合成本全额计入。

### [PaLM-E](https://arxiv.org/abs/2303.03378v1)

v1 §§3–6 将图像和状态的连续表示投到语言序列空间并与文字并置，冻结或联合训练是不同配置；语言生成仍不是环境观测或执行许可。仅用普通模拟 TAMP 的 [Table 1](https://arxiv.org/html/2303.03378v1#S6.T1)，ViT-4B 单来源／full mixture 的两组规划指标 30.6/32.9→74.1/74.6；数据支集同时变化，不能归给单个编码接口。通用图文 [Table 5](https://arxiv.org/html/2303.03378v1#S6.T5) 的 12B frozen／联训 VQAv2 test-dev 70.3／76.2 与任务专用 checkpoint 另分；不把冻结当旧能力无损或通用安全。训练、编码、上下文和独立受限环境验证都需计费。Ch26「模型整合改变学习接口，不消除执行接口」覆盖该分责；后发机构博文不另计事件。

### [Restoration-Degradation Beyond Linear Diffusions](https://arxiv.org/abs/2303.03384v1)

v1 §§3–4 用先复原、再沿指定方向退化的解释连接确定性 probability-flow ODE 与 DDIM 类离散更新，理论处理的 forward 非线性并不允许任意噪声模型。[Theorem 4.1](https://arxiv.org/html/2303.03384v1#S4.Thmtheorem1) 依赖漂移与 score 的 Lipschitz 条件、时间正则性及高阶导数光滑等，要求选足复原跨度参数 `ℓ` 且 `ℓh` 足够小，给指定初始化下的 KL 误差界；Corollary 4.2 另对 OU 初始化与尾部误差，不把它移给通用非线性流程。常数仍依赖维数、时域、平滑量和所用估计器，不能把理论步数当 FID、低 NFE 或硬件实测；只保留必要假设和受限结果。

### [LIMPQ v5](https://arxiv.org/html/2203.08368v5)

原榜 [Replace #668](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new#item668)。[v4](https://arxiv.org/html/2203.08368v4#S4.T3) 到 [v5 Table 3](https://arxiv.org/html/2203.08368v5#S4.T3) 唯一新行 DiffQ 用混合权重、32 位激活，ResNet-50 ImageNet 量化／全精度 76.3/77.1、权重压缩 11.1×。旧 LQ-Net 的量化 74.2 不变、全精度 70.3→76.0；旧 HAWQ 尺寸 7.99→7.96 MB。自家 3MP/4MP 的 76.9/77.5 与 12.2× 均未变。权重倍率、激活位宽、BitOps、参考 checkpoint 及内核是不同量；只能用新版改正参照，不能将异配置当净收益或低延迟，也不重报 layer importance 算法。

### [U-ViT v3](https://arxiv.org/html/2209.12152v3)

原榜 [Replace #765](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new#item765)。[v2](https://arxiv.org/html/2209.12152v2) 已有 patch／骨干与 skip 对照。[v3 Table 3](https://arxiv.org/html/2209.12152v3#S5.T3) 新加 ImageNet256、DPM-Solver、同 U-ViT-H/2 的 200K checkpoint，4/10/20 步 FID 16.48/3.87/2.91；500K 行 15.44/3.18/2.53，LDM 为 178K 且路线不同。证据支持同模型采样步数与质量关系，不授等训练预算架构优势；全部训练、编码／解码和真实执行时间不在 FID 列，只留配置证据。

### [Chain of Hindsight v5](https://arxiv.org/html/2302.02676v5)

原榜 [Replace #877](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new#item877)。[v4 Table 4](https://arxiv.org/html/2302.02676v4#S4.T4) 的 `HF Diversity=20` 在 [v5 同表](https://arxiv.org/html/2302.02676v5#S4.T4) 改为 `HF Number=all`，默认摘要平均 26.90、对话 78.8% 没改；1/5/15 行和带反馈的 SFT 已在 v4。v5 附录补模板及实现入口，意义是读表和复现时不要假设默认只给 20 条或成本不变。没有运行日志证明重新训练，`all` 不能补成未披露的每例分母。只报告配置纠正，不重写反馈训练机制。

### [Hyena v2](https://arxiv.org/html/2302.10866v2)

原榜 [Replace #903](https://web.archive.org/web/20230307020249id_/https://arxiv.org/list/cs/new#item903)。[v1 Table 4.7](https://arxiv.org/html/2302.10866v1#S4.T7) 已有 ImageNet-1k 的 ViT／Hyena-ViT 78.5／78.5。[v2 同表](https://arxiv.org/html/2302.10866v2#S4.T7) 标出原 16×16/196，新增 8×8/1024 比较：约 87M／88M，Top-1 80.0／79.8，App. A.5 增相关设置。改变 patch 和 token 共同改变工作负载，同表未给该视觉点的吞吐、峰值或总训练成本优势；既有长卷积机制不重报，只收这一新工作点的质量反侧。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- Anthropic Research、Google Pubs/DeepMind、FAIR、DeepSeek、Z.ai、Seed、ERNIE、MiniMax，只有对应同期日期题录或具名带日第一方原文到达才定点重开；现有空档和局部索引不能证明无发布。Hunyuan 暂停未访问，用户解除后才核该窗。
- 原榜具名 #656 的受限流程未读、不用于研究结论。仅取得能够独立定位本窗确版新增量的合规聚合评价及其人口／时间边界才评其项目相关性，不重开或复述操作性材料。其它明确排除、早稿及 USM 访问申请状态见[发现记录](../_sources/daily-20230308/DISCOVERY.md)和[非作者补充回执](../_sources/daily-20230308/REPLACE_ADMISSION_INDEPENDENT.md)。

## 6. 复核

复核者：主线程执行者（非本报告作者）；复用非作者 Laplace 的首批原件核验。

结论：通过

[日级独立终审](../_sources/daily-20230308/FINAL_INDEPENDENT.md)覆盖实际原榜与机构范围、20 项确版证据、影响性及分层抽样排除、六项已有覆盖和十四项仅报告。DFE 的扫描图与吞吐依据已分开，StylePTB 补了测试样本数加权口径，Seed 的双地区终页结果保留同期档案缺口；非作者已读回变更。V3 校验通过，仅确认结构与可判定一致性。
