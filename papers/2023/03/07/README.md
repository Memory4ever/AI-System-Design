# Daily Research — 2023-03-07

**规范：** V3
**窗口：** 2023-03-06 ～ 2023-03-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T09:50:42+08:00

## 1. 结论

已恢复实际标示 3 月 6 日公告的 arXiv 全 CS 原榜。21 个家族（14 个首发、7 个重要修订）的确版证据、Books 判断及整日独立复核均已完成。Ada-Grouper 在 Ch38 补入同一 stage 布局下按实测通信选择微批组的条件，通过实际写后；其余材料留报告。RePreM 与 Diffusion Minimax 的早公开线索及机构历史目录缺段已隔离，不用来支持当窗首次或无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当天 Research 快照](https://web.archive.org/web/20230306012935id_/https://openai.com/research)及 [News RSS](https://openai.com/news/rss.xml)；无本窗具名研究 | 已检查 | 只覆盖可恢复的研究索引与当前 RSS 条目，不推断原站完整 |
| SRC-ANTHROPIC | 旧 Research 精确入口、同 UTC 跨日范围 CDX 空；[Claude 公开](https://www.anthropic.com/news/introducing-claude)晚于本窗 | 受阻 | 同期日期题录或本窗具名原发布 |
| SRC-GOOGLE-AI | [官方 Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-05T16%3A00%3A00Z&published-max=2023-03-06T16%3A00%3A00Z&max-results=50)有效 0；[Pubs 03-06 快照](https://web.archive.org/web/20230306033720id_/https://research.google/pubs/)仅目录壳；DeepMind 旧 Blog CDX 空 | 受阻 | Pubs/DeepMind 同期日期题录或具名作者正文，不能用 Atom 零命中替换 |
| SRC-META-AI | [Newsroom UTC 定窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-05T16%3A00%3A00&before=2023-03-06T15%3A59%3A59&per_page=100&_fields=link,date,date_gmt,title)核一条体育内容；FAIR 旧 Publications CDX 空 | 受阻 | 同期 FAIR 题录或具名原文 |
| SRC-QWEN | [首代具名公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)晚于本窗 | 不适用 | 不扩扫集团下其他研究 |
| SRC-DEEPSEEK | 具名研究入口精确 CDX 空 | 受阻 | 同期第一方研究题录或具名原发布 |
| SRC-MOONSHOT | [第一方成立记录](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)晚于本窗 | 不适用 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问，不恢复 | 受阻 | 用户解除暂停后方能核相应窗口 |
| SRC-ZAI | 具名研究入口同期 CDX 空 | 受阻 | 同期 GLM 技术题录或带日证原发布 |
| SRC-BYTEDANCE-SEED | 当前研究入口同期 CDX 空 | 受阻 | 同期 Seed 技术题录或带日证原发布 |
| SRC-BAIDU-ERNIE | 文心技术博客具名路径 CDX 空 | 受阻 | 同期文心正文及原发布日期 |
| SRC-XIAOMI-MIMO | [MiMo 具名公开](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚于本窗 | 不适用 | 无 |
| SRC-MINIMAX | 研究博客具名入口同期 CDX 空 | 受阻 | 同期技术题录或带日证原发布 |
| SRC-ARXIV | [全 CS 原榜](https://web.archive.org/web/20230306015225id_/https://arxiv.org/list/cs/new)头标 03-06，New/Cross/Replace 481 条作为有界线索；DataCite 651 个 DOI，三页；定点核查 8 个具名替换 | 已检查 | 只处理约定主题，不以 DOI 证明更版或扩成全榜队列，见[作者记录](../_sources/daily-20230307/DISCOVERY.md) |
| SRC-OPENREVIEW | 具名核找到 ICLR 主会早稿、[ME-FoMo 录用版](https://openreview.net/references/pdf?id=cfuExYs_B) 与 TMLR 通知，两类会议不共用公开规则 | 受阻 | 需 #265 录用版至 03-06 的公开事件与内容绑定，当前 PDF 或精确历史 CDX 空不能定早公开 |
| 表外：[AAAI 2023](https://aaai-23.aaai.org/) | [02-12 海报日程 #10329](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=11) 与 [AAAI 书目元数据](https://api.crossref.org/works/10.1609/aaai.v37i6.25842)仅复核 RePreM 同题同作者的早期海报信号 | 受阻 | 候选所需的 02-12 同核心公开海报或正文未恢复，不替代当期会议实物 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ViT Self-attention Performs Perceptual Grouping](https://arxiv.org/abs/2303.01542v1) | 2023-03-06 | 分开视觉特征分组与目标显著性的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控刺激和内部权重分析 |
| [Counterfactual Edits for Generative Evaluation](https://arxiv.org/abs/2303.01555v1) | 2023-03-06 | 以概念编辑追踪条件违背，同时暴露抽取器依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断量尺受外部分类和词表制约 |
| [Mixture of Soft Prompts](https://arxiv.org/abs/2303.01580v1) | 2023-03-06 | 将稀标注下的受控合成与下游预测分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定骨干、标签本体和选择配方 |
| [Alexa Arena](https://arxiv.org/abs/2303.01586v1) | 2023-03-06 | 将虚拟任务反馈、人类标注和 agent 提交状态连成可评流程；2 + 2 + 1 = 5 | 标准完成 | 仅报告：虚拟环境 benchmark 与平台事实 |
| [Ada-Grouper](https://arxiv.org/abs/2303.01675v1) | 2023-03-06 | 同 stage 切分下按实测通信在显存边界内切换微批排程，另验有效批量；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 1F1B 段后](../../../../books/part-04-training-system/38-pipeline-parallel.md#1f1b缩短-activation-lifetime)，已独立写后 |
| [NovPhy](https://arxiv.org/abs/2303.01711v1) | 2023-03-06 | 分开新情况的检测延迟、跨环境适应轨迹与末段结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟协议，未外推实际环境 |
| [Generative Diffusions in Augmented Spaces](https://arxiv.org/abs/2303.01748v1) | 2023-03-06 | 辅助状态的噪声可改变前向动力学而保指定不变分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 NFE 的局部图像证据和模型参数化条件 |
| [FedML Parrot](https://arxiv.org/abs/2303.01778v1) | 2023-03-06 | 用设备复用、局部聚合和外置状态改变联邦模拟规模；2 + 2 + 2 = 6 | 标准完成 | 仅报告：测试运行时事实，不改变真实客户端更新协议 |
| [Prophet](https://arxiv.org/abs/2303.01903v1) | 2023-03-06 | 将 VQA 答案候选与匹配演示交给冻结 LM，而非仅加通用检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定答案字表、题型和多段预算 |
| [EcoTTA](https://arxiv.org/abs/2303.01904v1) | 2023-03-06 | 把反传常驻量移到小模块，并借原冻结流约束连续适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：腐蚀序列下的实际误差与驻留反侧 |
| [BLOOM Translation](https://arxiv.org/abs/2303.01911v1) | 2023-03-06 | 将目标语言遵守和过生成从译文对齐分数拆出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型家族与模板的诊断 |
| [Coreset Stability](https://arxiv.org/abs/2303.02095v1) | 2023-03-06 | 对照随机选取，区分训练时间与选取加训练总预算的排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测常规视觉任务和预训练条件 |
| [CaFo](https://arxiv.org/abs/2303.02151v1) | 2023-03-06 | 分离上游合成、双表征缓存与推断的适配读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本分类，离线成本未清零 |
| [VPD](https://arxiv.org/abs/2303.02153v1) | 2023-03-06 | 将预训练去噪过程的中间空间特征和文字注意读给感知头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：还要微调 U-Net 与任务头，收益依评价配置 |
| [4-bit Conformer v4](https://arxiv.org/html/2203.15952v4#S4.SS1) | 2023-03-06 | 重要修订：Large 的模型大小改值，不重复评分 | 深入完成 | 仅报告：同表资源数字修正，非延迟结论 |
| [Teach Programs v3](https://arxiv.org/html/2207.14502v3#A5) | 2023-03-06 | 重要修订：补已知训练／测试题和合成题的表征邻距对照，不重复评分 | 深入完成 | 仅报告：可检出的数据集邻距，不证无污染 |
| [Learning Better Masking v2](https://arxiv.org/html/2208.10806v2#S5.SS2) | 2023-03-06 | 重要修订：补具名 NER 任务与训练配置，不重复评分 | 深入完成 | 仅报告：不重列 MLM 方案或普适收益 |
| [LED v2](https://arxiv.org/html/2208.13661v2#S4.T1) | 2023-03-06 | 重要修订：更正 BM25 参照和报告列，不重复评分 | 深入完成 | 仅报告：旧表与新表不直接合并 |
| [Petals v2](https://arxiv.org/html/2209.01188v2#S3.T3) | 2023-03-06 | 重要修订：更正单请求推理数值，保持并行前向数值分立，不重复评分 | 深入完成 | 仅报告：旧/新单位相同，但与并行 tokens/s 非同一指标 |
| [Spatial Entropy v2](https://arxiv.org/html/2210.00841v2#S5.SS2) | 2023-03-06 | 重要修订：同 ID 作品身份异常，真实家族补两组下游任务，不重复评分 | 深入完成 | 仅报告：VOC07/VOC12 不与既有 ADE20K 合并 |
| [Where to Diffuse v2](https://arxiv.org/html/2302.07261v2#A1) | 2023-03-06 | 重要修订：补 score/noise 估计和终态先验约束的关系，不重复评分 | 深入完成 | 仅报告：附录条件，不当作新的效率实验 |

## 4. 证据与知识整合

以下是[第一段准入](../_sources/daily-20230307/FIRST_SLICE_INDEPENDENT.md)和[第二段及修订准入](../_sources/daily-20230307/SECOND_SLICE_INDEPENDENT.md)之后的作者证据，尚不代作独立终审。其他来源、排除和恢复范围见 [DISCOVERY](../_sources/daily-20230307/DISCOVERY.md)。

### [ViT Self-attention Performs Perceptual Grouping](https://arxiv.org/abs/2303.01542v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01542v1#S3)。

v1 §2.2 把同一视觉因素相似的形状分组，另用 P3/O3 单例刺激做显著性；§3.1 Figs. 4–7 中多种 ViT/DeiT 的平均注意力比支持按颜色等特征归组，但并非所有层、特征都显著，§3.2 Figs. 8–11 的目标命中/背景比较也不能把权重直接当目标显著性。只限受测输入和按头汇总的图，不测真实用户注视或因果归因。Ch14 的权重读 Value 是算子语义，这里是视觉内部探针，不改算子论点。

### [Counterfactual Edits for Generative Evaluation](https://arxiv.org/abs/2303.01555v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01555v1#S4)。

v1 §§4–5 将生成图检测出的概念集与条件中的概念集作最小代价插入、删除或替换，对故事帧和 scene 合计。CLEVR-SV Tables 1–4 可诊断材质与形状错配；COCO Tables 5–7 换 YOLO-v8/YOLOS 和置信阈值，较高阈值使漏检更容易计为应插入概念，且评估只用每图第一条 caption。因此分数解释的是外部检测器/抽取器在确定参考口径下的诊断差，不是模型内部因果路径；未见独立人评证实编辑是真实视觉解释。Ch66 已区分 scorer 读数与目标；本例保留在报告而非新通用量尺。

### [Mixture of Soft Prompts](https://arxiv.org/abs/2303.01580v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01580v1#S5)。

v1 §§3–5 先为结构化标签的属性学习提示、混合成复合条件，用大模型生成下游可训文本，再让较小 GODEL 预测结构标签。§3.4 多生成 20%，用选择器降噪后回到原样本量；Table 7 逐个移除组件，而 Tables 5–6 将标签正确、语言质量和多样性分开，并有人评。报告保留端到端 F1/准确率在三套不同少样本任务上的分立条件，不能把上游生成筛选代价算作零，也不能把专用标签正确器泛化到新任务。Ch27 现有生成后验收与选择改变语料分布，此处的具体软提示配方只留报告。

### [Alexa Arena](https://arxiv.org/abs/2303.01586v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01586v1#S6)。

v1 §§3–4 把虚拟房间任务条件、话语、模拟状态和动作轨迹作为可重放数据。§6 Table 3 分开做有/无问答的 neural-symbolic 与视觉语言 baseline；成功须满足所有目标，验证最多 50 步或 10 次失败步。真人可用性试验有 31 名参与者，与模型验证不是同一结果，更不是实体机器人的实时闭环。Ch26 已将状态到反馈、控制和执行三者分开，本篇只新增特定虚拟平台的测量条件。

### [Ada-Grouper](https://arxiv.org/abs/2303.01675v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01675v1#S6)。

v1 §§3–5 在同一 stage 切分内，对候选 k 先生成任务图，减少单 micro-batch 大小以满足容量；连做 k 个前向再连做 k 个反向，让部分跨阶段 P2P 等待有无依赖计算可覆盖，同时延长在途激活寿命。运行时重测链路并按代价模型选已编译计划，不是每次传输都重新编译。§6.2.1/Fig. 6 是 S1 共享网络 8×V100S PCIe 32 GB、100 GbE RoCE 的 GPT-Medium（约 350M、全局 batch 192）五个时段，k 为 1–6、微批为整数除法 `6//k`，不能说两者乘积恒定或各配置天然梯度等价。图以首轮 1F1B 为共同归一基线，不能把跨轮差异当逐轮同负载的归因；Fig. 10 是四小时且每小时重测的个例，不能证明总优于最佳固定 k、重测免费、净收敛等价或低争用时加速。没有生产 SLO 结论。

书稿：[TRAIN-PIPELINE-PARALLEL，Ch38 1F1B](../../../../books/part-04-training-system/38-pipeline-parallel.md#1f1b缩短-activation-lifetime)末段与 Interleaving 之间已补同 stage 布局下按链路耗时选择已预备微批组计划的一段（`SF-2023-ARXIV-2303-01675`），保留有效批量、提交、驻留及整步验收。不改 virtual-stage 布局或原 1F1B 定义。[独立写前](../_sources/daily-20230307/ADA_GROUPER_PRE_INDEPENDENT.md)与[实际写后](../_sources/daily-20230307/ADA_GROUPER_POST_INDEPENDENT.md)均已通过。

### [NovPhy](https://arxiv.org/abs/2303.01711v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01711v1#S6)。

v1 §§3–4 将八类新情况与五种普通物理现象分别取样；在每个 trial 中比较常规任务与引入变化后的进度，将检测率/迟延同适应曲线面积、最后少数任务的成功率分开。§6 Figs. 6–9 及 Tables 2–3 显示人类通常可适应，但模拟 baseline 的差异依赖测试族，较高平台末段表现不能说明早期及时适应。只采用评价指标的区分，不复现实物动作，也不证明真实环境泛化或安全，作为 Ch66 分布约束的本地例子。

### [Generative Diffusions in Augmented Spaces](https://arxiv.org/abs/2303.01748v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01748v1#S4)。

v1 §2 Thm. 1 在规定的漂移参数化、半正定扩散和反对称耦合下给出指定不变分布；这不等于学得反向分数、任意步长或求解器都正确。§§3–4 在相空间让数据变量及动量都可带噪，并在 CIFAR-10 Eq./Tables 1–5 以 VP-SDE、CLD 及不同 sampler 作局部比较。97M 条件下报告 SDE 1000 NFE、FID 2.21 和另一 ODE 配置 246 NFE、FID 2.10，采样配置与噪声参数都不同，不把 NFE 当等时墙钟或无条件改良；增加噪声超出适用范围会丢细节。Ch24 的随机过程和采样数值分工不变，本篇只留受限家族对照。

### [FedML Parrot](https://arxiv.org/abs/2303.01778v1)

精确证据入口：[v1 正文](https://arxiv.org/html/2303.01778v1#S5)。

v1 §§2–3 Table 1 及 Fig. 3：用设备串行模拟多个客户端，保留每客户历史状态的外置 owner，拆分本地和全局聚合，并给需要不同合并算子的算法留接口。§5 用 100 或 1,000 并发模拟客户端、4–32 设备，分开 ResNet/FEMNIST、ImageNet 与 ALBERT/Reddit 等对照；stateful SCAFFOLD、FedDyn 的 FedML 对照也附加状态管理，避免误称一般框架完全不能运行。Fig. 4 分别比较受测算法的准确率和每轮时间，Fig. 5/Table 3 的速度和 GPU 显存受设备、算法和存储位置限制：减的是同一时刻驻留，未消除 I/O 或持久状态，也不等于部署保密。仅报告模拟运行机制，它不改变现场训练或客户端更新协议。

### [Prophet](https://arxiv.org/abs/2303.01903v1)

[v1 §§3.2–3.3、4.2–4.3/Table 1](https://arxiv.org/html/2303.01903v1#S4.T1) 的第一阶段以训练过的普通 VQA 模型给答案候选置信度与答案相近的样例，第二阶段才把问题、OSCAR+ 图像描述、候选与样例给冻结 GPT-3。OK-VQA 消融把候选与按答案选样的收益分开，A-OKVQA 主结果另有自己的任务口径；不把起提示作用的答案当当前图像经过核验的事实。额外视觉转述、候选学习、样例和上下文开销未消失，不能从专用 VQA 改动推任意知识检索。仅报告这一组合。

### [EcoTTA](https://arxiv.org/abs/2303.01904v1)

[v1 §§3–4](https://arxiv.org/html/2303.01904v1#S3) 切分冻结 backbone，把需要反传驻留的状态集中在轻量 meta networks，并让这些网络读取未适配分支的特征以抑制持续漂移。[Table 2](https://arxiv.org/html/2303.01904v1#S3.T2) 的 ImageNet-C severity 5、十种腐蚀顺序，K=4 的模型参数加激活为 438 MB，EATA 1486 MB；K=4 在 AugMix 与普通 ResNet-50 的平均错误分别 55.2/64.6，对照 EATA 54.9/62.8，K=5 要花更多内存且不是两种条件都占优。存的是训练反传状态而非推理权重减少；冻结的计算仍执行，反侧不支持无遗忘或多租户线上可直接启用。仅报告场景与误差折衷。

### [BLOOM Translation](https://arxiv.org/abs/2303.01911v1)

[v1 §§4.2–5.4/Tables 2–3 和 App. B](https://arxiv.org/html/2303.01911v1#S5) 比较原始输出、规则截断后的译文分数和语言识别，错误目标语言和生成过长不等译义质量。Table 2 的 WMT、DiaBLa 和 Flores-101 不共用完全同一指标与人口；Table 3 只对 WMT 截断后按 0/1-shot 数对/错语种，不能用它估所有语对。截断可提高 BLEU，需和原输出的多余语句分开报告；模板更换、语种和 shot 数仍共同影响。只作固定模型族的诊断对照。

### [Coreset Stability](https://arxiv.org/abs/2303.02095v1)

[v1 §4.2/Figs. 2–5](https://arxiv.org/html/2303.02095v1#S4.SS2) 用 CRAIG、GradMatch、GLISTER 与随机选择，分训练耗时和选取加训练总费用验证精度排序。ImageNet21k 预训练后的 TinyImageNet 比较中，ResNet/MobileNet 的部分小预算下随机胜过 GLISTER，GradMatch 仍可能划算；ViT-B16/Swin 的结果与容量、预训练和集大小相关，不是架构单因素。仅报告普通视觉，不能由随机反侧推所有选择都无效或直接回填大模型语料。

### [CaFo](https://arxiv.org/abs/2303.02151v1)

[v1 §§3.2–3.3、4.3/Tables 4–6](https://arxiv.org/html/2303.02151v1#S4.SS3) 将 GPT-3 的类别描述与 DALL-E 图像生成放在准备阶段，用 CLIP/DINO 缓存真实和合成训练样本，推断时依据已有键与类别分布做适配，而不再逐请求生成图。ImageNet 1/4/16-shot 的骨干组合、不同 ensemble 和合成扩充分别消融，分布偏移表另列；先验、生成图质量及实际预算未被消融成零成本，也未核服务实现。只报告局部分类接口，不取任何图像资产。

### [VPD](https://arxiv.org/abs/2303.02153v1)

[v1 PDF §§3.3–4.1、4.3/Table 5](https://arxiv.org/pdf/2303.02153v1#page=5) 把文字、去噪 U-Net 的空间表征和明确的 cross-attention maps 送给任务头，不执行完整图像生成链；冻结的是 VQGAN 图像 encoder 和 CLIP 文本 encoder，去噪 U-Net 仍以基础学习率的 1/10 训练。同 ADE20K 8K 迭代，文字提示+adapter 时 48.0 mIoU，加入 up+down 为 48.7，中间层图为 47.8；条件词、注意读取分辨率和训练阶段都影响结果。Table 1 的 512²/80K/Semantic FPN 统计不与不同裁剪和任务头的 FLOPs 混比；仅报告预训练表示的有限下游复用。

### [4-bit Conformer v4](https://arxiv.org/html/2203.15952v4#S4.SS1)

[v4 §4.1/Table 1](https://arxiv.org/html/2203.15952v4#S4.SS1)相对 [v3](https://arxiv.org/html/2203.15952v3#S4.SS1)，同一 Large 模型在表中浮点、仅权重 8-bit、仅权重 4-bit 从 472/118/61 MB 修为 475/139/82 MB，相关 WER 未改；§4.2 Table 2 的生产实验另有口径。不能由权重文件大小推实际内存、时延或改值原因，只保会影响容量比较的数值纠正。仅核文本表格。

### [Teach Programs v3](https://arxiv.org/html/2207.14502v3#A5)

相对 [v2 §4.3](https://arxiv.org/html/2207.14502v2#S4.SS3)，[v3 App. E](https://arxiv.org/html/2207.14502v3#A5)为同一 10k 合成题抽样补相对于已知训练、测试题的最近邻表征距离，受原 2,048 维表征及切片所限。采用的是普通程序合成评价的泄漏诊断反侧：隐表示邻近不等同题或标签泄漏，未找到近邻也不能排除文本变体或语义污染。旧总体生成成绩不重新采纳，不复刻程序工作流。

### [Learning Better Masking v2](https://arxiv.org/html/2208.10806v2#S5.SS2)

[v2 §5.2/Table 3](https://arxiv.org/html/2208.10806v2#S5.SS2)对 [v1](https://arxiv.org/html/2208.10806v1#S5.SS2)补 CoNLL-2003 NER 的表现及 App. B 的微调设置，和已在 v1 的 GLUE/SQuAD 与 mask 比率衰减、按词性调权不同层。此时的标签粒度与打分口径和句子分类/问答不互换，原文只增加有限任务对照，不能宣称发明新目标、损失下降必然或预训练普遍省时。

### [LED v2](https://arxiv.org/html/2208.13661v2#S4.T1)

[v2 Table 1](https://arxiv.org/html/2208.13661v2#S4.T1)比 [v1](https://arxiv.org/html/2208.13661v1#S4.T1)，BM25 在 TREC DL’19 和 DL’20 的 nDCG@10 由 49.7/48.7 调成 50.6/48.0，某些召回列被移除。§4.5/Table 4 的 LED 39.6 MRR@10、98.3 R@1k 保持，部分比较加显著性标记；不拼接两版分母和列，也没有证据将修正归因给新的检索训练或重跑条件。仅纠正已发布基线口径。

### [Petals v2](https://arxiv.org/html/2209.01188v2#S3.T3)

[v2 Table 3](https://arxiv.org/html/2209.01188v2#S3.T3)相比 [v1](https://arxiv.org/html/2209.01188v1#S3.T3)，BLOOM-176B 分三台单 A100 80GB，长度 128/2048，1 Gbit/s、RTT <5 ms 的单请求推理由 1.22/1.11 改成 1.71/1.54 **steps/s**；100 Mbit/s、100 ms 行由 0.89/0.80 改成 1.23/1.11 **steps/s**。网络前一行并行前向保持 70.0/253.6 **tokens/s**，不是同一消费者；版本改值不证明新路由、端到端 SLO 或新的安全保证。只保特定分区、硬件和网络的测量修订。

### [Spatial Entropy v2](https://arxiv.org/html/2210.00841v2#S5.SS2)

[同 ID 的 v1 PDF](https://arxiv.org/pdf/2210.00841v1)实为不同家族，只用身份页区分；真正可比较的早稿是 [2206.04636v2](https://arxiv.org/html/2206.04636v2)。本窗确版的 Tables 5–6 各补 VOC07 检测 mAP 77.1→79.2 和 VOC12 语义分割 mIoU 66.17→68.68，不能合并成同实验或与已有 ADE20K 直接纵比。现有空间熵预训练机制不重收，[后来同标题版](https://arxiv.org/html/2206.04636v3)不代本窗归属。补的是两套有限迁移验证，而不是同 ID 变更的原因。

### [Where to Diffuse v2](https://arxiv.org/html/2302.07261v2#A1)

[v2 App. A](https://arxiv.org/html/2302.07261v2#A1)与 [v1 App. A](https://arxiv.org/html/2302.07261v1#A1)相比，扩写了 score matching 与噪声回归时可学习扩散转移的条件：在中间时刻拟合 marginal score 不保证过程终态是推断初始化的先验，后者须另约束。v1 已有可学习多变量过程，Tables 1–3 没形成这两种替代训练目标下的新对照；理论条件不能作超出所验任务的效率、生成质量或先验保证，只报告本版澄清。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- [RePreM](https://arxiv.org/abs/2303.01668v1) 03-06 arXiv 事件确证，但 [AAAI 02-12 海报日程 #10329](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=11) 显示同题同作者的早期场次，[AAAI 书目元数据](https://api.crossref.org/works/10.1609/aaai.v37i6.25842)只有 6 月出版事件，不证明 02-12 披露了哪些内容。需要同期同核心公开海报/正文，或能定日区分该场次与 v1 的实质变化，再定位首发或重大修订；当前不评分、不入候选或 Books，不另派日期。
- [Diffusion Minimax](https://arxiv.org/abs/2303.01861v1) 的 arXiv 公告在本窗，但存在 [ME-FoMo 录用正文](https://openreview.net/references/pdf?id=cfuExYs_B)先行可能；03-03 通知和现今可见 PDF 不是当日开放证据，录用 PDF 的精确 03-03～06 CDX 返回空。需带公开权限、日期和同文的 Workshop 记录或带原日期的更早作者正文。暂隔离，不用作候选、Books 或覆盖依据。
- 外部恢复：Anthropic Research、Google Pubs/DeepMind、FAIR，以及 DeepSeek、Z.ai、Seed、ERNIE、MiniMax，仅在取得 §2 所列同期日期题录或有可核验日期的具名第一方原发布后重开对应来源。本次不据档案空/仅壳作零命中或无遗漏判断；Hunyuan 未获解除暂停，不查。

## 6. 复核

复核者：本对话协调者（非本日作者或 Ch38 段落作者）。

结论：通过

[实际终审](../_sources/daily-20230307/FINAL_INDEPENDENT.md)复用[第一段](../_sources/daily-20230307/FIRST_SLICE_INDEPENDENT.md)、[第二段与具名修订](../_sources/daily-20230307/SECOND_SLICE_INDEPENDENT.md)及 Ch38 [实际书稿写后](../_sources/daily-20230307/ADA_GROUPER_POST_INDEPENDENT.md)，点核 21 项、具影响排除、各机构覆盖与保留范围；一般排除按范围分层样本抽查，不代整榜验收。按终审校正 EcoTTA 精确表格链接及 FedML 仅报告理由。V3 格式及一致性检查通过，不作为语义验收依据。
