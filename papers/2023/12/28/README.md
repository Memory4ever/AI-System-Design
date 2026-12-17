# Daily Research — 2023-12-28

**规范：** V3
**窗口：** 2023-12-27 ～ 2023-12-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-10T00:03:27+08:00

## 1. 结论

已恢复 12 月 27 日同期 CS 榜。原两批确版证据、右界 10 项及补入的 3 个边缘项均经独立复核；五项重要修订不重复评分。唯一一处 Ch66 已通过独立写后。deita 因同核心早稿线索隔离，N128 仅保留评价反侧。日级独立复核已通过，外部覆盖限制见 §5。

## 2. 来源覆盖

实际入口和停止点见[发现记录](../_sources/daily-20231228/DISCOVERY.md)与[三家定点原件](../_sources/daily-20231228/INSTITUTIONS_PART.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 窗内 09:15:43Z 的官方 Research index 与其 03:54:59Z 实际数据脚本；RSS 1,450 项按绝对日期未见本窗，剔除 NYT 事后回顾 | 受阻 | 快照是当日但不到右界；缺未归档后续和独立通道正文 |
| SRC-ANTHROPIC | 当前 Research、对齐研究正例原页及 12-24～30 Research 两种路径 exact CDX（200 空） | 受阻 | 无同期完整目录 |
| SRC-GOOGLE-AI | Google Research 十二月日历 12 篇、DeepMind Publications 上探到 01-04 下探到 12-20；12-25 Publications 真回放不在窗，GenCast 天气预测排除 | 受阻 | 该快照未含日期切片，DeepMind 官方 Research 的 exact CDX 空；不能用博客替出版库 |
| SRC-META-AI | 官方 Blog 第 8～9 页、Purple Llama/Audiobox 原页、Research/Blog 的 12-24～30 exact CDX（200 空） | 受阻 | 找到窗前原件，没有可读的同期逐日 Research 目录 |
| SRC-QWEN | Qwen 主支 UTC 窗内完整 2 项、Audio/VL 主支空，四份 HF 卡版本越过左界；#859 交付通过独立准入 | 已检查 | 只计具名发布与模型卡切片，旧官博逐日全量见 §5 |
| SRC-DEEPSEEK | LLM/Coder 两主支无窗内项，67B-Chat/7B-Base/Coder 33B Instruct 三卡有可定位邻项 | 受阻 | 2023 Research 日目录缺，具名原件切片不作全源零命中 |
| SRC-MOONSHOT | Platform Blog 当前条目、项目组织与旧官网 exact CDX；仅实际回放右界之后的 12-28 空壳 | 受阻 | 缺 12-27 同期文章/目录和可证分发日的历史记录 |
| SRC-TENCENT-HUNYUAN | 按授权维持暂停，未访问 | 受阻 | 不恢复暂停来源 |
| SRC-ZAI | ChatGLM3 主支 3 个窗内提交、CogVLM/CodeGeeX2 分支和两张卡；#654 发布部署示例而非 TensorRT-LLM 首支持 | 受阻 | 已判定具名版本，历史 Research 日目录仍缺 |
| SRC-BYTEDANCE-SEED | 官方 2023 API 用 US、CN 各实返同 11/12；最新 Vista-LLaMA 为 12-12 BJT；博客参数试探无实体 | 受阻 | 缺一项实体和可核同期技术博客，不把空 JSON 当零 |
| SRC-BAIDU-ERNIE | 千帆逐日表跳过 12-27，ERNIE develop 日切无项；旧博客 exact CDX 200 空、现站返回新首页 | 受阻 | 平台表不替 2023 文心 Research |
| SRC-XIAOMI-MIMO | 官方开源里程碑定位 MiMo 首个推理模型在 2025-04 | 不适用 | 无；不外推为小米 2023 无其他项目 |
| SRC-MINIMAX | 现中英文手工技术索引、旧博客 exact CDX 200 空；官方发行人披露下一个具名技术里程碑 abab6 在 2024-01 | 受阻 | 缺 12-27 官方技术目录、具名正文和精确公开时钟 |
| SRC-ARXIV | 同期双快照三栏 1–1023，12 类主题查漏；DataCite 两页 1,243 DOI；右界 10 项确版、4 个边缘处置与 7 对具名替换均已独核 | 已检查 | 只涵盖当窗约定主题，登记不代首发，不推全榜逐篇或全类别穷举 |
| SRC-TENSORRT-LLM | #654 触发定点核 [NVIDIA 0.6.1](https://github.com/NVIDIA/TensorRT-LLM/discussions/547)，ChatGLM3 支持已存在 | 已检查 | 仅核该家族前版本；不作引擎全量发布扫描 |
| SRC-OPENREVIEW | 仅 deita `BTKAeLqLMw` 的竞争版本；核两 API、PDF、修订路由及具名 ICLR 同期评审快照 | 受阻 | 同期评审线索已定位；缺可读、有公开时钟的早正文，隔离见 §5，不扩扫会议 |
| 表外：[Upstage](https://www.upstage.ai/news/solar-10-7b-emerges-as-worlds-top-pre-trained-llm) | 12-14 早期公告与模型卡，及当窗确版 32→48 层与后训练配置对照 | 已检查 | 只计本窗技术报告增量，不重计工件 |

## 3. 候选与判断

以下各项均有作者确版证据。首批非作者结论见[独立证据](../_sources/daily-20231228/EVIDENCE_REVIEW_FIRST.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Unraveling the Temporal Dynamics of the Unet](https://arxiv.org/html/2312.14965v1) | 2023-12-27 | 按时间段干预 U-Net 层与 skip，分辨采样过程的不同敏感区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 GLIDE 诊断，不是通用减步 |
| [FPGA-Based Spatial Acceleration for LLM Inference](https://arxiv.org/html/2312.15159v1) | 2023-12-27 | 以空间算子分工和片上流水换取较少片外交换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch54 已有带宽和工作集分工，设备测量不外推 |
| [PERP](https://arxiv.org/html/2312.15230v1) | 2023-12-27 | 剪枝后用有限参数训练恢复任务质量，不等于加载稀疏产物已能提速；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30 已有参数、训练与部署分工 |
| [LLMs as Automatic Dialogue Evaluators](https://arxiv.org/html/2312.15407v1) | 2023-12-27 | 区分轮次／对话、分维度评分与整体判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种量尺的版本化实证 |
| [A-SDM](https://arxiv.org/html/2312.15516v1) | 2023-12-27 | 用块级剪枝、重组和分阶段蒸馏改变单步 U-Net 计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从整套干预分离各层收益 |
| [LLM Simulation of Human Behavior](https://arxiv.org/html/2312.15524v1) | 2023-12-27 | 用反例区分 prompt 赋值与保持模拟单位不变的处理效应；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)，[独立写后通过](../_sources/daily-20231228/BOOKS_POST.md) |
| [SOLAR 10.7B 技术报告事件](https://arxiv.org/html/2312.15166v1) | 2023-12-27 | 增加 32→48 具体层选取与后训练对照，不重计 12-14 模型发布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体版本工艺，非匹配算力的深宽结论 |
| [ParalinGPT](https://arxiv.org/html/2312.15316v1) | 2023-12-27 | 将当前和回复情感作为生成链中间目标，而不是只做分类；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已区分模态表示与下游读出，本实验仅是单语料 |
| [LLaRA](https://arxiv.org/html/2312.15503v1) | 2023-12-27 | 首先约束单向量承载源句与后续句，再做检索适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 检索回归已有独立目标，未证等成本全面改进 |
| [Split-and-Privatize](https://arxiv.org/html/2312.15603v1) | 2023-12-27 | split 后的客户表征仍跨信任边界，需要独立隐私和效用验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch72 既有模型与用户数据的信任范围；不采经验隐私外推 |
| [Induce-then-Contrast Decoding](https://arxiv.org/html/2312.15710v1) | 2023-12-27 | 用定向低事实性的分支构成对照分布，而非泛化弱模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20 已有两分支的额外成本与资格 |
| [TF-T2V](https://arxiv.org/html/2312.15770v1) | 2023-12-27 | 用图文学外观、缺文本视频学动作，分开标注使用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已有空间、时序与条件分工，未证单独净收益 |
| [Robust Multimodal Prompting](https://arxiv.org/html/2312.15890v1) | 2023-12-27 | 将为缺失组合建 prompt 改为可重用的按模态提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 模态边界下的有限缺失协议 |
| [RAHF](https://arxiv.org/html/2312.15997v1) | 2023-12-27 | 从偏好对读出的方向变成表征层 LoRA 训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31 既有反馈粒度和质量对照，无稳定部署保证 |
| [Qwen #859 多节点微调发布](https://github.com/QwenLM/Qwen/pull/859) | 2023-12-27 | 启动脚本从固定单节点改为按节点配参，同时留下默认地址反例与窄 LoRA 实测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 既有拓扑和全局 batch 不变量，Ch39/41 覆盖分片和运行时 |
| [GLA v3 复现口径纠错](https://arxiv.org/html/2312.06635v3#S3.SS1) | 2023-12-27 | 重要修订：明确实验门控温度施加在 log 空间，同时展示式仍有冲突；不重复评分 | 深入完成 | 仅报告：Ch14 已区分状态更新、精度和实现；纠版不重计模型 |
| [SLaM](https://arxiv.org/html/2312.14972v1) | 2023-12-27 | 把同产品任务的盲评与自托管请求成本/延时门槛绑定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch70 已以合格结果评估替换与摊销 |
| [SparseCBM](https://arxiv.org/html/2312.15033v1) | 2023-12-27 | 以按概念稀疏子网分隔读出与干预；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件化概念发现不代真实因果 |
| [GroundVLP](https://arxiv.org/html/2312.15043v1) | 2023-12-27 | 将预训练图文相关图与开放词汇候选框联合打分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分开表示与定位消费者 |
| [HLA 论文评价事件](https://arxiv.org/html/2312.15224v1) | 2023-12-27 | 同游戏拆慢意图、快宏动作与反应执行的评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重复更早代码，不外推物理操作 |
| [GFair](https://arxiv.org/html/2312.15478v1) | 2023-12-27 | 将开放回答的拒答、情绪和毒性作为独立防御读数；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch66 已要求量尺和人口分别验证 |
| [CBBT](https://arxiv.org/html/2312.15901v1) | 2023-12-27 | 没有 backbone 梯度仍可分开本地输出 adapter 与输入适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖可读特征，不适用于仅文本输出 API |
| [SuperContext](https://arxiv.org/html/2312.15918v1) | 2023-12-27 | 把已监督小模型的输出当 ICL 辅助输入而非答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch75/76 已分开来源和最终接受 |
| [Semantic Guidance Tuning](https://arxiv.org/html/2312.15964v1) | 2023-12-27 | 按概念估计去噪轨迹中的引导偏离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 分开语义一致性和执行开销 |
| [JaColBERT](https://arxiv.org/html/2312.16144v1) | 2023-12-27 | 兼顾 hard negative 难度和近邻漏标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch76 的候选与训练资格护栏适用 |
| [跨语重排](https://arxiv.org/html/2312.16159v1) | 2023-12-27 | 比较 query 与文档翻译方向如何改变重排；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已区分先召回、再重排 |
| [MORE v2 的奖励说明](https://arxiv.org/html/2312.07401v2#S4) | 2023-12-27 | 重要修订：展开排序中的共享值与源间漂移假设，不重计原训练过程；不重复评分 | 深入完成 | 仅报告：不据分解证明真实一致性，Ch32 不改 |
| [Osprey v2 掩码对照](https://arxiv.org/html/2312.10032v2#S4.T2) | 2023-12-27 | 重要修订：显式补 Ferret-7B 的 Mask 对照，有 ADE20K 反侧；不重复评分 | 深入完成 | 仅报告：Ch23/66 既有接口和评价对照边界 |
| [WaveCoder v2 卡数更正](https://arxiv.org/html/2312.14187v2#S3) | 2023-12-27 | 重要修订（纠错）：撤去原文卡数，不由 GPU 单数换算训练成本；不重复评分 | 深入完成 | 仅报告：设备型别仍明确，卡数未披露 |
| [NPHardEval v2 表格更正](https://arxiv.org/html/2312.14890v2#S5.T1) | 2023-12-27 | 重要修订（纠错）：SAS 多个模型同格更正，失败率与正确率量尺不同；不重复评分 | 深入完成 | 仅报告：Ch66 已区分评分分母；冻结排名与因果 |
| [Epinet + DoLa](https://arxiv.org/html/2312.15576v1#S4.SS3) | 2023-12-27 | 以选择题负结果约束外挂不确定度头，不能默认可靠性改善；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已区分任务、代理与实际结果 |
| [Agent4Ranking](https://arxiv.org/html/2312.15450v1#S4.SS7) | 2023-12-27 | 固定候选下对同题合成改写联合约束排序质量与波动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已有检索评估和候选分责，不推人群公平 |
| [KnowledgeNavigator](https://arxiv.org/html/2312.15880v1#S4.SS5) | 2023-12-27 | 比较有限关系检索中改写投票、证据编码与额外调用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已有检索证据、预算及下游接受的分工 |

## 4. 证据与知识整合

### [Unraveling the Temporal Dynamics of the Unet](https://arxiv.org/html/2312.14965v1)

确版 Fig. 2、4、7–9：GLIDE 64² 基础 iDDPM、100 个步、100 个 ImageNet 类别提示单样本，用未干预的同条件输出作 SSIM／PSNR 对照。移除低层 deconv 或 skip 后补零，连续五步的窗口在不同时间阶段影响不同；延长干预到更多步或移除更多块可使此前可接受的相似度失效。只证单模型的阶段/组件敏感性，SSIM 阈值不是内容分布等价，未以同质量测端到端延迟或替代采样器。Ch24 已分采样路径和单次求值内部近似，保此局部诊断，不改书。

### [FPGA-Based Spatial Acceleration for LLM Inference](https://arxiv.org/html/2312.15159v1)

确版 §§2–5 在 AMD Xilinx Alveo U280 上为不同算子分配独立单元，以 FIFO／缓冲流水争取中间张量不反复回片外；时分 overlay 的灵活性并未消失。原实验 BERT 对旧 FPGA、GPT-2 prefill 对 DFX FPGA、GPT-2 decode 对 A100 是不同任务和阶段，不能合成加速数字；嵌入与输出采样不在核心 Transformer FPGA 实现范围。单 batch 的算子预算、片上存储、配置资源与多设备推演不能替代真实服务吞吐或 SLO。Ch54 已有带宽、容量及工作集的联动边界，仅报告本硬件例。

### [PERP](https://arxiv.org/html/2312.15230v1)

确版 §§2.2–2.3、3.1–3.2、Fig. 2 与附录 A：剪枝后复用剩余特征，在固定稀疏底座只调归一/偏置、头或低秩分支；与全量重训对照，在 ResNet-50/ImageNet 和 OPT（C4 重训、WikiText 困惑度）分别检验。高稀疏度下只调头仍可落后；非结构化权重与稠密 LoRA 直接合并可能回填零位。单卡 A100 的重训可行性不等稀疏推理加速，没有运行复现。Ch30 已区分可训参数、训练显存和可消费部署制品，未改书。

### [LLMs as Automatic Dialogue Evaluators](https://arxiv.org/html/2312.15407v1)

确版 Tables 6–8 比较同一评价语料里每轮相关性、全对话相关性与两种集成策略；覆盖多维并不使汇总比直接 overall 总是更好。在 FED 的模型排名对照，轮次 specificity 与人评的 Spearman 约 0.551，轮次 overall 则 0.971；这是排名而非逐样本一致性。GPT-4 补全缺失维度的标注是代理，不能混同原生人标或用同一模型的协议一致性自证。Ch66 已要求完整对象、量尺与人评人口，案例仅报告。

### [A-SDM](https://arxiv.org/html/2312.15516v1)

确版 §2.2、2.3、2.5、3.2：先将部分 UNet 层压缩并蒸馏，再和原模型块重组、冻结其余块，配合条件卷积及中间语义监督。原图 2 的 iPhone 14 Pro 块 profile 不能替代用于重训的 32 张 V100 或整线服务延迟；除特别说明，作者推理用 30 steps、CFG 8 与列明的 512² 设置。多个组件和训练目标同时变，不能把组合收益单归因剪层或传给其它设备、质量门槛。Ch24 已分单次求值与采样轨迹，未改书。

### [LLM Simulation of Human Behavior](https://arxiv.org/html/2312.15524v1)

确版 §§2–4：固定 gpt4-0613，在不同 session 改焦点价格，原本未指定的竞品价格在模型回答中也随同变化；单个商品多次调用与 40 类商品聚合不同。在提示中说明随机分配可削弱这种共变，但仍受声明范围影响，不等于模型外独立性。故全提示对响应有影响，不等于同一已知场景的处理效应，更不能代替真人实验。经[独立写前](../_sources/daily-20231228/EVIDENCE_REVIEW_FIRST.md#ch66-写前决定)，主对话已在 Ch66 用户模拟段后写入局部反例；[独立写后](../_sources/daily-20231228/BOOKS_POST.md)按确版图 2–3、7–10 和实际改动通过。

### [SOLAR 10.7B 技术报告事件](https://arxiv.org/html/2312.15166v1)

12-14 已公开模型卡和 DUS 大方向。本窗 v1 §2/Fig. 1 给出两份 32 层模型分别保前 24、后 24，接点为原层 24→9 而非 32→1，扩层后初期反退再继续预训练。§4.3 Tables 3–5 的 SFT/DPO/合并配置有局部改善与反退，并没有隔离中间接点这一变量，也不是配平 token、参数和推理预算后的深度/宽度/MoE 对照。不重列早期模型，仅采用新增层位和版本对照；不能据 leaderboard 证明通用扩深策略。

### [ParalinGPT](https://arxiv.org/html/2312.15316v1)

确版 §§3–4、Fig. 2、T1–2：从 wav2vec 2.0 中层读语音，在文本历史上串联当前情感、回复情感再生成回复文本，推理时前一预测被下游消费。Switchboard-1 约 140 小时、三类情感，历史情感及当前转写仍是真值；分别用不加权准确度与 BLEU-4，不把情感预测提高当作生成回复更符合交互目标。单语料及转写条件不支持跨说话风格或开放语音通用性。Ch23 既有表示生产者与消费者分开验收，不写书。

### [LLaRA](https://arxiv.org/html/2312.15503v1)

确版 §§3.2–4.2、Fig. 2、T1–3：两个 embedding 分别供重建输入和预测下句，mask 让两种训练目标可在一次处理共享输入；之后仍是检索微调，不等于直接用生成头作检索器。以 MS MARCO 段落/文档与 BEIR 零样本分开测，比较 BM25 和多种稠密检索器，并非每个基线都配平预训练与标注预算。单向量代理、跨域召回及后续检索质量仍须独立验证。[Ch76](../../../../books/part-07-agent/76-rag.md)已有检索和回答两类验收，不采用“等预算普通对比适配必败”。

### [Split-and-Privatize](https://arxiv.org/html/2312.15603v1)

确版 §§3–5 只采用防御结果：客户侧执行底部模型并在表征跨边界前做私有化处理，供应方保有剩余权重；只切模型而不保护表征不足以保护数据。RoBERTa-Large + LoRA、单 V100，情感、主题及语义等价分类，比较中央式基线、任务准确率和各试验设置下的经验隐私；选择性保留任务信号后的结果不代表未评环境的统一隐私保证。不能由作者定义的经验指标获形式隐私、实际部署合规或跨模型可迁移保证。不保留攻击构造、步骤或参数。Ch72 已有跨主体数据与信任边界分责，不写书。

### [Induce-then-Contrast Decoding](https://arxiv.org/html/2312.15710v1)

确版 §§3–4、T1–2、附录 A：构造面向低事实性响应的对比分支，在下一 token 分布校正，不新增检索或独立证据核对。Llama-2 系列的 TruthfulQA MC 与 Llama2-7B-Chat 的 FActScore 自由生成是不同协议，后者使用检索加 ChatGPT 评价，诱导训练语料也随任务更换。须计训练对照分支及推理分布的生成开销；不能由基准得分宣布一般事实性或更少服务成本。Ch20 已有两份 logits 的条件、校准和预算原则，保版本实证。

### [TF-T2V](https://arxiv.org/html/2312.15770v1)

确版 §§3–4、Fig. 2、T1–5：图文分支训练条件外观，动作分支可使用无文本或部分有文本的真实视频，两支共同优化并共享部分组件；不是不用任何标注。MSR-VTT 的 FID／FVD／CLIPSIM 与结构控制、人评是不同目标，不把竞争模型的总体比较视为配平数据量后隔离无文本视频的因果试验。增加无文本视频、共同训练以及条件生成全程费用未被“少文字标签”抵消；Ch24 已有空间/时序分责，保限例不写书。

### [Robust Multimodal Prompting](https://arxiv.org/html/2312.15890v1)

确版 §§2–3、T1–2：给每种模态独立可训练 prompt，按可见模态组合，并以正交损失控制重合；冻结 ViLT 对比整网微调及既有按缺失组合的 MAPs。MM-IMDb、UPMC Food-101 在 70% 缺失的指定训练/推理配比下分别测试，消融只覆盖其中一类评量。训练未见缺失配比的恢复不等于对任意非随机信号丢失、真实传感器报错或新模态免适配。Ch23 已有输入支持对消费者解释的边界，未改书。

### [RAHF](https://arxiv.org/html/2312.15997v1)

确版 §§3.1–3.3、4.1–4.3、T1：分别用偏好对条件化单模型或用两份模型的活动差得到目标方向，LoRA 用 MSE 拟合隐藏层偏移；不是可读偏好轴就自动改变输出。Alpaca 初始化的 LLaMA2-7B 与 Anthropic HH 的单轮受测配置有不同温度、自动奖励/人评；T1 的 PPO 更高，并且 RAHF 为抑制不稳定另设重复惩罚 1.2，不能称所有比较只涉及表征或双模型方案普适最省。Ch31 已讲监督信号、行为结果及附加评估约束，不写书。

### [Qwen #859 多节点微调发布](https://github.com/QwenLM/Qwen/pull/859)

03:15:38Z 合入，03:15:40Z 公开 main PushEvent；不是 12-25 作者提交日或 PR 首次可见日。[确版三个 launcher](https://github.com/QwenLM/Qwen/commit/174cbde243d8d8aa90911576c92837b5acb08509.patch)从固定节点参数改为读节点数、节点 rank、rendezvous 地址和端口，仍逐节点启动既有 `torchrun`。独立 Bash 核验发现三处 `${MASTER_ADDR:localhost}` 是子串表达式，未配置时不会产生文档暗示的地址默认值；不以静态配置证实能跑。[README 确版](https://github.com/QwenLM/Qwen/commit/35023b6f2a932bde6ed27f21ec03164ccf09a25f.patch)仅示 Qwen-7B LoRA 在 2×2 A100-SXM4-80G、1024 token 为 84.9G / 5.17 s/it；单卡行是 21.5G / 2.8 s/it，并非同全局 batch 或同拓扑 ZeRO 对照。文档 profiling batch 1 不等于脚本 per-device 2。未运行训练；不证明异构、全参或 QLoRA 实测。对照 [Ch36 全局批量和拓扑](../../../../books/part-04-training-system/36-distributed-training.md#本章要回答的问题)、[Ch39 的 ZeRO 取参时点](../../../../books/part-04-training-system/39-zero.md#stage-3连-parameters-也分片)与 [Ch41 的运行时配置](../../../../books/part-04-training-system/41-deepspeed.md#config-是-executable-policy)，归为具名版本证据，不新增 Books。[独立准入](../_sources/daily-20231228/CALIBRATION_RELEASES.md)。

### [GLA v3 复现口径纠错](https://arxiv.org/html/2312.06635v3#S3.SS1)

同期替换榜 #944；不拿 12-24 的修订提交当公开日。[v2 §3.1](https://arxiv.org/html/2312.06635v2#S3.SS1) 只写温度 16，展示式是 `sigmoid(z)/16`；v3 新句明确报告实验是 `log(sigmoid(z))/16`，但展示式仍跟早版相同。还补 SwiGLU 前 LN 并更正门控维度标记。只看温度差异且令 logit 为 0，前式产生 0.03125；按实验句从 log 转回普通空间约 0.958，两者会保留不同幅度的旧状态，不能互换。[12-12 作者仓](https://github.com/berlino/gated_linear_attention/blob/08b8bcc09bf63d00f902cac6ad26038b1cbdac7a/kernels/inter_chunk_contribution/preprocess_cumsum_gk.py#L41-L48) 已在跨块路径对 key 做 log-sigmoid／归一化（随后 clamp），另有 value 同类路径；静态对照不证明该公开仓就是论文的训练环境，也未运行。仅报告修订揭示的复现实质差额，不视为首次发布机制或新增性能实测；[Ch14](../../../../books/part-02-model/14-self-attention.md#将历史压入递归状态后写入规则成为核心约束) 已有独立的递归状态、写入规则与适用边界，无须加一个版本专例。

### [SLaM](https://arxiv.org/html/2312.14972v1)

§§III–VI：对现有产品鼓励文本做盲评，再在单 T4 16 GB 测自托管延迟。约 10 次同输入的请求图与逐 token 统计分母不同；GPT-4 的逐请求结果仍最快。1K 入／1K 出及 1,000 次/日是成本假设，不能拿来替代当前价格、匹配质量或故障率。[Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#推理成本)已有按合格结果约束替换，细节见[续审](../_sources/daily-20231228/ARXIV_RIGHT_EDGE.md)。

### [SparseCBM](https://arxiv.org/html/2312.15033v1)

模型与干预节以标注驱动的概念 mask、投影、分类三层定位读出，分别试 oracle 修正及冻结基本权重、针对误概念改 mask。需追加标签/干预权限与反传，不能把结构诱导的概念当真实独立因果或硬件稀疏提速。

### [GroundVLP](https://arxiv.org/html/2312.15043v1)

Fig. 3 与 T2–3 以 GradCAM 热图和类别条件的 detector 候选匹配；候选漏框无从补回。RefCOCOg 验证用于选择层等设置；预测/真值类别及 Flickr30k 的 ANY-BOX Recall@K 不混用。仅留外部定位读取的有限对照。

### [HLA 论文评价事件](https://arxiv.org/html/2312.15224v1)

§§4–5、T1–3 将 Overcooked 人机协作里的慢意图、宏动作与原子执行拆开，比较快/慢单路与无执行器。按 20 秒间隔给命令的响应时延，不能替代复杂指令另测的成功率和完成时长；四种地图不外推实体安全。其原型在 12-04 已确实公推，[日期对读](../_sources/daily-20231228/ARXIV_RIGHT_EDGE.md)支持本窗报论文评价，不说机制原型首次。

### [GFair](https://arxiv.org/html/2312.15478v1)

§§3–7 把生成内容的毒性/情绪与拒答分开，按定义的维度和文本输入条件报告差异。拒答不能替代内容评价，自动判分与该抽样人口不等真实社会公平或可部署判断；无实际识别或人群决策用途。

### [CBBT](https://arxiv.org/html/2312.15901v1)

§§3–4 区分无梯度 encoder 和本地有标签 adapter。CLIP 类对照需要取得输出特征，仍计输入适配的查询预算；无模型内部梯度不等只回文本的 API 可用。只记录良性模型适配边界，不留攻击相关流程。

### [SuperContext](https://arxiv.org/html/2312.15918v1)

§§2.2、3、T1–2 插入域内标注微调的小判别器预测及置信作为附加条件，不是真值。T2 八个任务列下的聚合读数：SuperContext 零样本 80.05%，ELECTRA-large 79.86%，ChatGPT 零样本 66.67%，ChatGPT 16-shot 72.28%。不把样本数不同的基座当同质对照，也不将 T1 GLUE-X 切片与 QA held-out 任务合并。额外监督和前向仍付费；Ch75/76 分开信息来源和最终接受。

### [Semantic Guidance Tuning](https://arxiv.org/html/2312.15964v1)

§3、Fig. 3 以主体/属性分支检查去噪轨迹的语义偏离，在采样阶段改引导方向。附录 6.2–6.3 单 RTX 3090、每方法十张复杂提示图，受测多过程约三倍时间；同 seed 人评先比图质再揭示 prompt 比遵循，两种终点不能互代。不能据此判定漏概念唯一因果，或外推时延比例。Ch24 已分离生成条件、语义及执行成本。

### [JaColBERT](https://arxiv.org/html/2312.16144v1)

§2.1、§4–5 对日语 MMARCO 近邻负样本留出潜在漏标区，另备检索评估。JSQuAD validation 仅 1,145 文档、MIRACL 是既定切片，训练见过同任务的模型分开；未把负样本选择从整个索引和训练归因中独立出来。

### [跨语重排](https://arxiv.org/html/2312.16159v1)

§§3–5 在四语 CIRAL 每语 80–100 问下，T1 第 2、3 组共用 BM25-DT 的 top-100，才是在固定候选下比较重排读取原语文档与英译文档。BM25-DT/QT 则连检索语种及 tokenizer 也变。nDCG@20 与 MRR@100 各记，不以端到端分数全归因重排或普遍等成本。

### [MORE v2 的奖励说明](https://arxiv.org/html/2312.07401v2#S4)

R948 对比 [v1 §2.4](https://arxiv.org/html/2312.07401v1#S2.SS4)：旧版已有分源头梯度、动量缓存、非负归一权重与单奖励模型更新。v2 把共享值和源偏好漂移显式写入成对排序解释，未证明两类代理分歧在实际人群上可抵消，不作新机制、新效果或共识保证。Ch32 不改。

### [Osprey v2 掩码对照](https://arxiv.org/html/2312.10032v2#S4.T2)

R969 的 [v1 T2](https://arxiv.org/html/2312.10032v1#S4.T2) 已有相关引用，v2 显式增 Ferret-7B Mask。Cityscapes 与 ADE20K 在真输入的框／掩码条件下应分开看；ADE20K mIoU Osprey 29.94 低于 Ferret 31.77，同表其他度量方向不全同。[T3](https://arxiv.org/html/2312.10032v2#S5.T3) 的类别语义相似和词重合不是 mask IoU。只收具体对照：区域输入须配平，自生成掩码仍另计处理成本，非架构首发或普遍优胜。

### [WaveCoder v2 卡数更正](https://arxiv.org/html/2312.14187v2#S3)

R1009 的 [v1 §3](https://arxiv.org/html/2312.14187v1#S3) 披露 8 张 A100 80GB；v2 只保留型号，卡数以 `Not Disclosed` 记，单数 GPU 不是一张卡的证据。训练轮数与已对读结果同，不重计训练方法或推断费用下降。

### [NPHardEval v2 表格更正](https://arxiv.org/html/2312.14890v2#S5.T1)

R1021 对比 [v1 T1/T2](https://arxiv.org/html/2312.14890v1#S5.T1)，SAS Fewshot (0) 的 Yi-34b T1 `0.104→0.598`、T2 `0.800→0.300`，Mistral/MPT/Vicuna 等另有多格变化；抽核的 EDP 同 Yi 格不变。§4.4 的加权正确率与解析失败率是不同量尺，且 T2 表题的 weighted 与正文总失败数/100 的定义不一致，不加总或重排名。无绑定评分日志、作者勘误或新旧逐题数据，不推断重跑、判分变更或更正原因，不写 Books。

### [Epinet + DoLa](https://arxiv.org/html/2312.15576v1#S4.SS3)

确版 §§3–4/T1、T4，冻结 Llama2-7B，以约 66,560 个 C4 token 训练小型不确定度头；T4 的三个 checkpoint 在 TruthfulQA 选择题上 MC1 为 `.313/.251/.273`，MC2 为 `.611/.481/.385`。分别与同文 T1 的相应 DoLa 工作点比较，不把小样本混合路径当自由生成验证。过拟合是可能解释，不是消融已经证因。Ch66 已有代理与任务边界，只保留负对照。

### [Agent4Ranking](https://arxiv.org/html/2312.15450v1#S4.SS7)

确版 §§III–IV/TIV 对同题合成改写，在固定候选池约束排序损失及稳定性。该 BERT 工业切片保稳定损失／去损失的 NDCG@10 为 `.5881/.5725`，VNDCG@10（表的 `1e-5` 标尺）为 `1.650/4.795`；去 MMoE 的 `.5847/2.206` 是另一对照。额外重写和训练计费，不把合成改写推广到真实人群、个体画像或公平性。Ch76 已有检索评价分责，仅报告。

### [KnowledgeNavigator](https://arxiv.org/html/2312.15880v1#S4.SS5)

确版 §§3–4.5/T2–4 在固定知识图和 2-shot 下，用查询改写做关系投票、限制候选，再把证据编码给最终回答。T2 WebQSP 无改写／两条／四条的 Hits@1 为 `72.6/77.0/74.2`，调用更多不保证质量单调；T3 比格式，MetaQA 3-hop 的错误诊断不等总体错误率。离线结果不证图谱完整、在线时延或通用知识保证，Ch76 已区分检索与接受，无新增 Books。

## 5. 缺口与下一步

- **右界收口：** [十项独立确版](../_sources/daily-20231228/EVIDENCE_REVIEW_RIGHT_EDGE.md)均已吸收；HLA 只收本窗评价事件，不重计旧原型。[四个边缘及末三组 Replace 的独立回执](../_sources/daily-20231228/RIGHT_EDGE_FINAL_CALIBRATION.md)保 N284/240/422，N128 只作评价反侧，不入候选。普通排除留[首批样本](../_sources/daily-20231228/DISCOVERY.md#代表排除与定点待核)及[右界样本](../_sources/daily-20231228/ARXIV_RIGHT_EDGE.md#同批边缘项补判)，不转为整榜逐篇复核。
- **本窗终态保留项，不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证：** deita `2312.15685v1` 的本窗 arXiv 公告已核；11-10 的同期 ICLR 快照已有同题、同论坛 ID 与评审分数，镜像有同核心线索。缺带公开历史时钟的早版正文，不能分离本窗实质新增；[确版证据及恢复条件](../_sources/daily-20231228/ARXIV_RIGHT_EDGE.md#deita-竞争版本)留档，本窗不计、不迁。
- **具名 Replace 处置：** [R948/969/1009/1021](../_sources/daily-20231228/REVISION_REVIEW_RIGHT_EDGE.md)仅保确版修订，不重复评分。R744 只增引文，R958 是文献和措辞调整；R935 的 Moirai v2 撤回且无正文，不评分、不入 Books，v3 与 v1 的可见核心证据同序，不计新实验。NPHardEval 只待作者勘误或绑定版本的逐题数据/评分日志再开更正原因，不支持重跑或新排名断言。
- **本窗终态保留项，不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证：** OpenAI 同日 Research 仅存一对不同时刻的页面/脚本；取得覆盖余段的同期目录或具名正文后定点重开。Anthropic、Google、Meta 的 exact CDX 和原站邻项只界定已见入口；限可重放同期 Research 索引、有日期的出版记录或具名发布才重开。Moonshot 只在取得不是首页壳的同期文章或分发原件时重开。Qwen、DeepSeek、智谱已核的具名制品不替旧官博/Research，恢复逐日目录或确版实质事件时只重开受影响项。Seed 缺一条论文记录与可证归属的技术博客；仅重开官方响应补出的实体或同期正文。Baidu 缺文心研究原件，不能拿千帆日志判零；MiniMax 缺同期技术目录或带日期的模型正文，月级发行人纪要不能覆盖本窗。混元依用户授权继续暂停，不作检索。
- #415 的 [Springer 原正文](https://link.springer.com/chapter/10.1007/978-3-031-44693-1_41) 官方 First Online 2023-10-08，非本窗首稿，不采构造或规避细节。Seed 已恢复部分有题名/日期的对象，缺一条与 CN／博客仍保留，不用于全量判断。

## 6. 复核

复核者：Codex `01a25b22-0d3a-7032-a3dc-dc7be61cbeec`，非本日报作者、非 Ch66 写入者。

结论：通过

- 确认报告路径、标题和 BJT 12-27 窗口；同期 CS 双截面同榜，New/Cross/Replace 为 549/66/408，DataCite 两页 1,243 仅作发现。按 12 类主题止点验收，不将 1,023 个榜位或机构片段当逐篇或无遗漏覆盖。复核了机构切片、#654 既有引擎支持与 §5 的定点重开条件；混元未恢复。
- 将 §3/4 的 33 家族逐一与回执核对：27 个 arXiv v1 报告事件、1 个 Qwen 具名发布及 5 项重要修订。复用[独立准入](../_sources/daily-20231228/CALIBRATION.md)、[首批](../_sources/daily-20231228/EVIDENCE_REVIEW_FIRST.md)、[第二批](../_sources/daily-20231228/EVIDENCE_REVIEW_SECOND.md)、[右界十项](../_sources/daily-20231228/EVIDENCE_REVIEW_RIGHT_EDGE.md)和[边缘回执](../_sources/daily-20231228/RIGHT_EDGE_FINAL_CALIBRATION.md)。SOLAR/HLA 只计报告增量，deita 隔离；SuperContext 按 T2 的八任务聚合口径。Qwen [确版回执](../_sources/daily-20231228/CALIBRATION_RELEASES.md)已消费默认地址反侧和不可直接比较的工作点，不从配置授予运行保证。
- 对照[右界修订](../_sources/daily-20231228/REVISION_REVIEW_RIGHT_EDGE.md)和末三组处置，Moirai 撤回的 v2 不采；NPHardEval 仅按表保留纠错。另实取 MT-Bench v3/v4、MAC-SQL v1/v2、V* v1/v2，比较正文、图注和表格：表单元均不变；分别是标题大小写、误例解释图/附录、冠词及参考文献位置调整，不重计。普通排除按范围、证据设计及安全边界[分层抽查 9 项](../_sources/daily-20231228/COVERAGE_SAMPLING.md)，另复用 #415 早正文、N128 代理评价反侧；其余未全量复审。
- [Ch66 实际写后](../_sources/daily-20231228/BOOKS_POST.md)确认唯一 source family、相邻 CLAIMSIM 及对话协议边界，按确版图 2–3、7–10 保持未指定背景漂移的有限结论。未改书、未动共享索引。V3、Markdown 本地引用及 `git diff --check` 通过。
