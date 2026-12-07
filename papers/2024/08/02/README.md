# Daily Research — 2024-08-02

**规范：** V3
**窗口：** 2024-08-01 ～ 2024-08-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:50:54+08:00

## 1. 结论

本窗有两个不同的「用空间换等待」实例：Palu 改写产生 KV 的表示，省下 HBM 但需要处理重建、RoPE 和近似误差；AQUA 保留状态内容，把暂停请求的状态借放到有高速互联的邻卡，允许更频繁地切换请求，但把 donor 压力和搬移引入调度。Flash 修订提供第三个反面约束：即使少从 SSD 取数据，热权重在 DRAM 内的重新布局也不是免费的。

按主题筛选后的 27 个唯一材料家族均已按所列精确版本审阅，其中 3 个是重要修订、未重复评分；原榜总条数不是已筛选数或候选数。Books 不改：已有章节确实承载的机制标在 §3，其余实验仍是具名案例，不给出生产性能、安全或收敛保证。来源留档、外部限制及独立验收见 §2、§5、§6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [原 RSS](https://openai.com/news/rss.xml) 绝对日期夹在 07-25 SearchGPT 与 08-06 Structured Outputs，两端原文确认；不把 08-08 System Card 提前。 | 已检查 | 无 |
| SRC-ANTHROPIC | [官方 News](https://www.anthropic.com/news?subjects=alignment) 从 07-17 跨至 08-08；08-01 [巴西开放](https://www.anthropic.com/news/claude-brazil)是地域供应，未见模型或接口机制变化。 | 已检查 | 仅现存回溯栏目，缺历史完整快照，见 §5。 |
| SRC-GOOGLE-AI | [Google Research 07 月](https://research.google/blog/2024/07/)和 [08 月](https://research.google/blog/2024/08/)的窗口边界、[DeepMind 原研究入口](https://deepmind.google/research/)及 Gemma 作者定点。ShieldGemma 技报、Gemma 2 与 Scope 归属分开。 | 已检查 | ShieldGemma 早版在北京时间跨日的可下载性见 §5；不由站点显示 07-31 推定。 |
| SRC-META-AI | FAIR 目录 [第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)的 08-08 与[第 14 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)的 07-29 在 2024 子集中夹住本窗；另用[发布页](https://ai.meta.com/blog/?page=10)及 [Llama 3.1 旧作者 PDF 回放](https://web.archive.org/web/20240723161604id_/https://scontent-sjc3-1.xx.fbcdn.net/v/t39.2365-6/452256780_3788187148167392_9020150332553839453_n.pdf?_nc_cat=103&ccb=1-7&_nc_sid=3c67a6&_nc_ohc=XG3_BvYG0wwQ7kNvgGQDYiT&_nc_ht=scontent-sjc3-1.xx&oh=00_AYCW2Szv4wLVEGMhnL1wWsWrqCjyhBVVtYDK8GobdHCcCQ&oe=66A5A0DC)去重。MoMa 精确文本循官榜与 Meta FAIR 署名。 | 已检查 | 目录并非严格日期排序；Llama 比较仅限确认相关训练/后训练内容已经公开。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 读取至 08-08 Qwen2-Math、08-09 Audio，连同此前模型系列官方项夹住本窗。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/) 核 07-25 到 [08-02 Context Caching](https://api-docs.deepseek.com/news/news0802/)及 [组织入口](https://github.com/deepseek-ai)具名模型。 | 已检查 | 08-02 本地日期的缓存说明属次窗。 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/blog/posts/changelog) 07-31 → 08-28，[08-07 价格通知](https://platform.kimi.com/blog/posts/cache-price-reduction)及[官方组织](https://github.com/MoonshotAI)历史线索。 | 已检查 | 不把 07-31 控制台翻页或 08-07 计费变化记本窗。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问、未搜索替代来源，未展开同族材料。 | 受阻 | 授权排除，不属于外部缺口。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及旧 [GLM 仓库](https://github.com/THUDM/GLM)按 08-01、GLM 版本与发布主题定点。 | 受阻 | 未恢复目标窗带完整条目的官方旧目录；见 §5。 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers) 2024 论文 API 页键 0/20/40 返回 47 个实际结果，Blog 0/20，并核中文端停止位；未见目标日具名首发。 | 已检查 | 声明 `total=52`，没有找到其余 5 项身份；见 §5。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[作者组织](https://github.com/PaddlePaddle/ERNIE)，限 08-01 文心模型/架构/系统的可识别记录。 | 受阻 | 现目录无法证明目标窗旧目录覆盖；见 §5。 |
| SRC-XIAOMI-MIMO | [官方首代仓库](https://github.com/XiaomiMiMo/MiMo) 检查首代发布时间，目标年代无 MiMo 源。 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 与 [组织](https://github.com/MiniMax-AI)按 08-01 abab、长序列及多模态查历史公开记录。 | 受阻 | 未恢复有完整目标日条目的 2024 官方目录；见 §5。 |
| SRC-ARXIV | [CS 08-01 原榜](https://web.archive.org/web/20240801014456id_/https://arxiv.org/list/cs/new)，338 New／39 Cross／206 Replacement；主线题摘、发现标题补检、实质修订及安全信号定点。 | 已检查 | 不是全学科逐项审阅；具体隔离条目见 §5。 |
| 表外：[ICML / PMLR](https://proceedings.mlr.press/v235/) | 只触发 ICML 同稿去重，以 [ICML 2024 会程和论文入口](https://icml.cc/Downloads/2024)、PMLR 精确出版正文联查；不展开其它稿件或审稿检索。 | 已检查 | 独立正式出版与同日 arXiv 修改分开。 |
| SRC-LM-EVAL-HARNESS | Palu §4 引用的 [harness](https://github.com/EleutherAI/lm-evaluation-harness)，仅核作者任务及基线口径。 | 已检查 | 作者未给足版本/环境用于复现；不构成当天独立发布。 |
| 表外：[Tora 作者项目](https://ali-videoai.github.io/tora_video/) | arXiv 候选触发；读本窗 [原项目回放](https://web.archive.org/web/20240801045931id_/https://ali-videoai.github.io/tora_video/)与作者 repo 发行记录，不扩展到后来的 CogVideoX 载体。 | 已检查 | repo 的无时区 07-31 标签不另作北京时间独立事件。 |

[来源和去重记录](../_sources/daily-20240802/DISCOVERY.md)记录原榜指纹、主题切片、边界与修订比较。不扫周频；其余按需来源无具名触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Responsive ML inference in multi-tenanted environments using AQUA](https://arxiv.org/html/2407.21255v1) | 2024-08-01 | 把公平时间片的 KV 换入/换出从 host DRAM 改到同节点可回收的 peer HBM，使放置带宽成为抢占约束；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54：Peer GPU Spare Memory](../../../../books/part-05-inference-system/54-gpu-memory.md#peer-gpu-spare-memory-是可撤销的中间-cache-tier) |
| [Palu: Compressing KV-Cache with Low-Rank Projection](https://arxiv.org/html/2407.21118v1) | 2024-08-01 | 删除 token／降低 bit 之外，用 producer 低秩改写 KV，head 分组控制质量和在线重建代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45：压缩表示](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩表示从少存条目到降低每条记录的成本) |
| [MoMa: Efficient Early-Fusion Pre-training with Mixture of Modality-Aware Experts](https://arxiv.org/html/2407.21770v1) | 2024-08-01 | 一组共享专家 → 按模态划定资格，再在组内以学习打分分配；因果推理可用性不能从训练 FLOPs 预测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体混合比例、目标与路由对照 |
| [Accelerating Large Language Model Inference with Self-Supervised Early Exits](https://arxiv.org/html/2407.21082v1) | 2024-08-01 | 冻结主干，学中间 head 模仿最终预测，按数据校准深度；任务质量不随节省计算统一保持；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md)的路由、输出分布和全模型回退 |
| [PMoE: Progressive Mixture of Experts with Asymmetric Transformer for Continual Learning](https://arxiv.org/html/2407.21571v1) | 2024-08-01 | 共享完整深度的 adapter → 浅层共享、仅在后段随新任务增添 LoRA experts，比较遗忘与新任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告：一个模型与有限任务流的 adapter 容量证据 |
| [FTuner: A Fast Dynamic Shape Tensors Program Auto-Tuner for Deep Learning Compilers](https://arxiv.org/html/2407.21418v1) | 2024-08-01 | 为动态维度编译少量可组合微内核，用硬件信息约束调优搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限编译器、算子与 GPU 的对照 |
| [Convergence rates for the Adam optimizer](https://arxiv.org/html/2407.21078v1) | 2024-08-01 | 随机归一化方向的平均场零点不等于总体 loss 驻点，强凸也不能直接替代条件；3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md)明确带噪 Adam 不保证原损失精确驻点 |
| [Dancing in Chains: Reconciling Instruction Following and Faithfulness in Language Models](https://arxiv.org/html/2407.21417v1) | 2024-08-01 | 两类后训练目标可能冲突，用控制输出长度与多评审拒采来检查简单混合的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LLaMA/Vicuna 任务与评分协议特定 |
| [Informed Correctors for Discrete Diffusion Models](https://arxiv.org/html/2407.21243v1) | 2024-08-01 | 吸收态随机重遮盖不优先修正错误；把模型学到的替换概率与离散转移步数用于纠错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限离散扩散分支，不替代一般采样机制 |
| [Evaluating Long Range Dependency Handling in Code Generation Models using Multi-Step Key Retrieval](https://arxiv.org/html/2407.21049v1) | 2024-08-01 | 从长窗单针定位扩展到前向/后向依赖和跨窗跨度的受控测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成代码任务给出诊断，不代表代码生成整体 |
| [MLLM Is a Strong Reranker](https://arxiv.org/html/2407.21439v1) | 2024-08-01 | 多模态粗检后，把证据重排与生成端抗噪分开做对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：WebQA 与 MultimodalQA 切片中的分工证据 |
| [Adaptive Retrieval-Augmented Generation for Conversational Systems](https://arxiv.org/html/2407.21712v1) | 2024-08-01 | 从始终注入证据到用人工增强偏好训练 turn-level gate，按同配额比较随机策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对话增强的适用条件，不证明省掉检索 |
| [ReplanVLM](https://arxiv.org/html/2407.21762v1) | 2024-08-01 | 执行前的计划检查与执行后的观察反馈分开校验和补救；2 + 2 + 1 = 5 | 标准完成 | 仅报告：受控机器人试验，不建立产品安全判定 |
| [Paying More Attention to Image](https://arxiv.org/html/2407.21771v1) | 2024-08-01 | 将对图像的注意力干预和纯文本先验对比用于同一冻结 VLM，报告幻觉和基准质量冲突；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限模型及合成/标注诊断 |
| [Benchmarking AIGC Video Quality Assessment](https://arxiv.org/html/2407.21408v1) | 2024-08-01 | 视频质量拆成空间、时间与文本对齐，逐轴量出现有代理指标失配；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评审协议与生成器样本特定 |
| [ControlMLLM](https://arxiv.org/html/2407.21534v1) | 2024-08-01 | 固定权重，在单请求内按区域约束优化视觉 latent，不把免重训误作零运行成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小范围区域描述和对照任务 |
| [Fine-gained Zero-shot Video Sampling](https://arxiv.org/html/2407.21475v1) | 2024-08-01 | 冻结图像扩散模型的帧间噪声和注意力改造，在不重训的情况下约束视觉一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：采样分支不代表可交互动力学 |
| [ShieldGemma 技报 v1](https://arxiv.org/html/2407.21772v1) | 2024-08-01 | 将此前发布的尺寸/政策入口推进到分评估集、分阈值的明确证据和已知盲区；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的 policy、sensor 与 enforcement 分责 |
| [CIDER v1](https://arxiv.org/html/2407.21659v1) | 2024-08-01 | 在主 VLM 外设置跨模态检测器，用效用、误拒和额外时间约束防御；2 + 2 + 1 = 5 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的联合风险信号与误拒回归 |
| [Safeguard Text-to-Image Diffusion Models with Human Feedback Inversion](https://arxiv.org/html/2407.21032v1) | 2024-08-01 | 以人类标注构建更窄的删除目标，独立量目标删除与不相关能力保存；2 + 1 + 2 = 5 | 深入完成 | 仅报告：固定扩散底座和有限概念上的防御证据 |
| [Direct Unlearning Optimization for Robust and Safe Text-to-Image Models](https://arxiv.org/html/2407.21035v1) | 2024-08-01 | 在成对视觉样本上分离应忘/应保特征，并给基础去噪行为单独加保留约束；2 + 1 + 2 = 5 | 深入完成 | 仅报告：单底座、有限类别与协议，非内容保证 |
| [LLM in a flash v3 修订](https://arxiv.org/html/2312.11514v3) | 2024-08-01 | 旧 flash 读放大分析增补 DRAM 热行原位更新以及长生成、speculation 边界；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)的权重分层与传输账 |
| [Multi-Level Querying using A Knowledge Pyramid](https://arxiv.org/html/2407.21276v1) | 2024-08-01 | 从统一向量路径变为 schema／图／原文阶梯，比较向下回退对精确率和召回率的影响；2 + 2 + 1 = 5 | 标准完成 | 仅报告：两套领域协议、维护成本未量化 |
| [Tree-of-Traversals](https://arxiv.org/html/2407.21358v1) | 2024-08-01 | 从单条图检索链变为有状态、可回溯的动作树，并以受控分支比较回来再试的价值；2 + 2 + 1 = 5 | 标准完成 | 仅报告：需要正确索引、工具权限与搜索预算 |
| [Tora: Trajectory-oriented Diffusion Transformer for Video Generation](https://arxiv.org/html/2407.21705v1) | 2024-08-01 | 轨迹变为与时空 tokens 对齐的条件，比较有/无 3D 压缩与融合端口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：轨迹跟随不等行动条件世界模型 |
| [Understanding GPU Triggering APIs for MPI+X Communication v3 修订](https://arxiv.org/html/2406.05594v3) | 2024-08-01 | 修正初始化/匹配语义及 API 的部分 collective 档位，约束集成完成点判断；重要修订，不重复评分 | 深入完成 | 仅报告：具名接口语义，不当作训练运行时支持声明 |
| [Offline Training of Language Model Agents with Functions as Learnable Weights v4 修订](https://arxiv.org/html/2402.11359v4) | 2024-08-01 | 翻转两套评价的训练/测试样本数声明，但结果表保留，影响对因果比较的解读；重要修订，不重复评分 | 深入完成 | 仅报告：修正评价口径，不用两版表格推断哪批实跑 |

## 4. 证据与知识整合

### [Responsive ML inference in multi-tenanted environments using AQUA](https://arxiv.org/html/2407.21255v1)

§2.3、§3～5 与 Fig.3/5/6：在 GPU 消费者与能够临时出借容量的 GPU 生产者之间放置可回收 tensor；把小 KV 拷贝聚合后跨 NVLink，再恢复同一请求的状态；用作者修改的 CFS 按 token 时间片轮换，而非只能等请求自然完成。§6 Fig.9 在 CodeLlama-34B 与 Kandinsky 共置、双 A100 80GB 同机高速链路下 TTFT 改善；增加换入/换出后 RCT 并没有同样改善。Fig.10/11 在 donor 流量回升时借出内存被收回，消费者长提示吞吐下降；该吞吐与 Fig.9 不是同一试验。作者也有同节点 8×A100/NVSwitch 的局部扩展测试；不把链路峰值除以字节数当无竞争恢复时间。Ch54 已写明 peer HBM 的可撤销合同、独立 canonical identity 和回退；Ch56 继续拥有谁被抢占及何时换入的决策。

### [Palu: Compressing KV-Cache with Low-Rank Projection](https://arxiv.org/html/2407.21118v1)

§3.1～3.5、Fig.2/3：先分解 K/V 投影，缓存小 latent；V 的重建可推到聚合后并融合，带 RoPE 的 K 路径有位置依赖，不能直接沿用一般 Q 侧离线融合。按 head 分得太细会错过公共成分，全部联合则提高重建/临时空间，这就是分组的作用。§4.3 Fig.5 在 A6000、4-head group 和 64K 下，相较 Hugging Face PyTorch attention（无 FlashAttention）看到局部时间改善，不是完整请求；App.D T4 的 Llama2-7B decode 中，全 head 联合在测试最长档 OOM，而较小分组仍可运行，较快分组也不能抹掉质量折损。§4.1 T2 的 50% LongBench 在 Vicuna/Mistral 配置明显回落；量化的 PPL 对照不授全场景质量等价。Ch45 已写 producer–consumer/RoPE/rank 配对，保未压缩 KV 与其他近似路径。不使用 v2 的量化组合性能。

### [MoMa: Efficient Early-Fusion Pre-training with Mixture of Modality-Aware Experts](https://arxiv.org/html/2407.21770v1)

§2.2、Fig.1：共享 self-attention 混合视觉/文本，上层 FFN 先按 token 模态划分资格，再在组内按 learned score 选；并不取消跨模态交互。§4.1–2 Fig.3/4 和 T1：4 文本+4 图像 experts 与 8 shared experts 在同 active FLOPs/token 的 1.4B dense-equivalent 档、约 1T token 上，体现以训练 loss 观察的相对效率，不是等总参数、整机墙时或部署延迟。§4.5 T2 在 A100 的另一规模显示 sparse router 和梯度同步有开销；§4.6 T3/4 的 auxiliary causal routing 错误让叠加 MoD 条件下的模型反而下降。作者以不足一 epoch 的训练 loss 作为 proxy；优质区间不能直接外推。

### [Accelerating Large Language Model Inference with Self-Supervised Early Exits](https://arxiv.org/html/2407.21082v1)

§3.2～3.3：冻结主干，exit heads 模仿深层预测；在校准集为每头独立选阈值，任一不足继续执行至最终头。§4.2 Figs.2–4 是 Phi-2：MMLU 较稳，但更积极退出时 HellaSwag、WinoGrande 掉分。局部节省不等目标分布保持、完整请求加速或大模型有效；KV 在层提前退出后的完整性要单独验。Ch44 已写近似 early exit 与 verifier 的分界；2026 年后版新增 DSSD 等证据不进入本日。

### [PMoE: Progressive Mixture of Experts with Asymmetric Transformer for Continual Learning](https://arxiv.org/html/2407.21571v1)

§3.1 Fig.1／Eqs.4–6：浅段共享一个低秩 adapter，边界后一份路由分布驱动较深层的 LoRA 组合，随新任务扩充，不能把它写成整个网络的稀疏 top-k gate。§3 T1 与 §4 T2/3：在 Llama2-7B、八个 TRACE 序列对照下，整体表现与遗忘量有利，但部分任务、基础模型的通用项和强制 expert 专门化有反例；不同 adapter rank 量级的比较也不是严格等 trainable parameters。已有任务访问与重放条件、router/容量增长均计入成本；不声明无限任务无遗忘。

### [FTuner: A Fast Dynamic Shape Tensors Program Auto-Tuner for Deep Learning Compilers](https://arxiv.org/html/2407.21418v1)

§III–V Fig.5/8 将动态张量拆成可拼接 uKernel，先用硬件约束及分析分数缩短编译搜索，再按运行 shape 装配；其优化目的包括减 padding，不是每次重做全面 autotune。§VI Fig.9/13–16、T5：V100/K80 的 Dense/BatchMatmul 以及 V100 BERT、GPT-2 几个 shape 切片显示调优时间明显下降，若干小区间仍因 block 不够而不及 HAOTuner；不把 GPT-2 小 shape 个例当任何模型吞吐提升。精度、真实线上动态 shape 分布、并发与 SLO 未固定或不适用于此比较。

### [Convergence rates for the Adam optimizer](https://arxiv.org/html/2407.21078v1)

Theorem 1.1、Def.2.4 式 (9)、Thm.2.5：冻结当前位置后，对随机历史的一阶矩与其相关的二阶矩归一化**整体**取期望，一般不等于按总体梯度预条件；有界 i.i.d.、固定矩衰减参数、满足下降条件的步长和足够的 batch 等前提下，二次例子也是收敛到 Adam 场的零点，不自动落在原 loss 的均值最小点。一般定理另需局部矩、Lipschitz/收缩和轨迹条件；没有 transformer 训练测量，也不是否定 AdamW 或任意非凸收敛。Ch28 已写带噪 Adam 的驻点解释边界。

### [Dancing in Chains: Reconciling Instruction Following and Faithfulness in Language Models](https://arxiv.org/html/2407.21417v1)

§3–4 Fig.3/5/6/7：LLaMA-7B 再学 instruction 会损失部分 grounded score，Vicuna-7B 再学 grounding 也可能降 instruction；分输出长度组检查后仍见差异，并未彻底控制所有数据或评审混杂。§5 Fig.8／T4：MTL 为起点，多次采样、外部评审选择后继续 SFT，三次运行的训练口径下更好的 grounding 与接近的 instruction 分数可以共存。不同数据吸收、样本及 judge 成本不能忽略；ReSet-S 改了生成预算和判分器，不能单独归功于样本质量。

### [Informed Correctors for Discrete Diffusion Models](https://arxiv.org/html/2407.21243v1)

§2.4/3/4：吸收式 mask 的常规 forward–backward corrector 用随机 mask 撤销已定 token，使修订不一定瞄准错误；informed corrector 选择模型有辨别力的转移，模型必须给出传统 mask-only 学习没有的 score。k-Gillespie 按事件数批量利用一次模型评估，仍有近似。§6.1／Fig.1 的五种 seed 合成序列与 §6.3/T1 的条件单音符实验中，受限方案用较少 NFE 达到可比或较好的指定指标，音乐对照还改变 forward process，不能把全部差额归因于采样器。§7 明确有架构/重训成本，不能直接用于现成 absorbing checkpoint；不使用暂停的领域实证。

### [Evaluating Long Range Dependency Handling in Code Generation Models using Multi-Step Key Retrieval](https://arxiv.org/html/2407.21049v1)

§3.1～3.5/Fig.1/5–7 随机化函数名和返回值，再分别变更解引用路径、跨度和相对顺序：forward reference 在一些多跳设置下显著退化，特定 sliding-window 模型在窗口外更难，但不能由此把绝对 context length 当理解上限。§4/T2 的 call graph 改写只在合成填空与 Accuracy@3 有效证据；增加结构提示、token 预算与答案可读性不是同一个变量，也不代替仓库级编译测试。

### [MLLM Is a Strong Reranker](https://arxiv.org/html/2407.21439v1)

§3、T2–4 分开对比 CLIP/FAISS 粗筛、MLLM 重排和生成模态噪声适应。WebQA 消融在作者阈值下去掉 reranker 使 overall 从 67.95 到 66.22，去掉噪声数据对单图子集反而小幅上升；局部以准确率/EM 比较，不证明更快或生产更稳。两套需图像检索的 QA 子集、训练数据构造和单/多图分布要保留，不能从重排取代召回。

### [Adaptive Retrieval-Augmented Generation for Conversational Systems](https://arxiv.org/html/2407.21712v1)

§3～5：先学习 KETOD 用户回合对知识增强的标注，比较 prompt、QLoRA 与 MHA gate。T2 精确率和召回的相对排序不同；T3 在同 230/787 个增强回合对照随机分派，一些文本指标改善，但非所有条件超过 always augment，且生成置信度只是模型 logit 指标。部分 gate 看已召回证据或初始回复，只证明少注入，不证明免掉检索、生成成本或部署收益。

### [ReplanVLM](https://arxiv.org/html/2407.21762v1)

§III/Fig.1、§IV–V/Tables II–V 在七种桌面操作与模拟任务分别对计划内自检与新观察的执行后检查消融：两者同时存在 94.2%，都去除 68.6%；错误检测与修复率也不同。预算、传感器可见性、控制接口、现场反馈是同一受控流程，基线工具能力不完全等价；没有未经界定环境的可达性或安全证明，也不把代理确认当物理动作已完成。

### [Paying More Attention to Image](https://arxiv.org/html/2407.21771v1)

§4 将图像 token attention 干预与无图文本分支的 logit 对比组合；同样输出在无图仍出现是诊断，不是因果证明所有幻觉都源于语言 prior。§5 T1/2/4/5：对若干同家族视觉模型 CHAIR 改善，但放大注意力过度可令回答失衡，F1 反例也在表中。额外文本分支、不同解码策略/任务与超参需要计量；不把 attention score 当真值。

### [Benchmarking AIGC Video Quality Assessment](https://arxiv.org/html/2407.21408v1)

§III 468 prompts × 6 生成器构成 2,808 视频，分别采集空间、时间和文本对齐 MOS；§IV/T2 暴露已有图像/视频质量和对齐指标在三轴都不能互代。§VI/T3–5 有与 MOS 的关联、跨数据测试及消融，但生成器、格式和评分人群有限，不能把审美评定或文本匹配当作世界物理正确，也不从回归头分数推可泛化的发布阈值。

### [ControlMLLM](https://arxiv.org/html/2407.21534v1)

§4/Fig.4 固定模型，将区域提示转换为 mask 后，为当前样本反向调整视觉 latent；不是无额外算子的 prompt。§5 比较区域对象和文本分类、不同区域提示和优化停止条件；小区域、文本描述及分辨率改变会影响收益。附录 B.3 把推理成本独立列出；未检验大批并发或跨模型一致性。有限任务改进不等因果识别视觉 token。

### [Fine-gained Zero-shot Video Sampling](https://arxiv.org/html/2407.21475v1)

§3–5 固定已有图像扩散权重，通过时间相关噪声和跨帧 attention 保持外观同时引入运动；不用视频再训练并不消除采样、选预噪和后处理成本。§6 T1 的 CLIP 相关性搭配定性视频比较，DDIM 对照只生成单帧，定性监督模型对照非统一等预算和时长；保留可见运动的一致性证据，不宣称学到物理动力学或长序列可控。

### [ShieldGemma 技报 v1](https://arxiv.org/html/2407.21772v1)

本条只纳入比地区日期标 07-31 的发布说明更详细且在本窗证实可得的技术证据。§5.1～5.4 T1 分 Prompt／Response 与外部语料，以 fixed scoring 配置报 optimal F1/AU-PRC；2B、9B、27B 的指标并非单调，外部基线部分引自其他测评，最优阈值不能直接上线。§6 给出覆盖与训练数据界限；未宣称其他语言、风险类别或者部署环境同等有效。Ch72 的 policy/sensor/enforcement 分责及误拒、漏拦独立审计已覆盖；不写样例、生成方法或规避步骤。

### [CIDER v1](https://arxiv.org/html/2407.21659v1)

§3–4 Fig.4/6、T1/2 只读防御：外置图像-文本检测信号不要求改主 VLM，但需校准阈值并量良性任务误拒；T1 的离线检测有未检出输入，T2 在单输入对、至多 300 tokens 下观察到额外处理耗时，MM-Vet 有质量和覆盖边界。未检查攻击流程、样例、复现，也不从离线成功率给予生产安全声明。Ch72 已有检测分数与执行授权分别验收。

### [Safeguard Text-to-Image Diffusion Models with Human Feedback Inversion](https://arxiv.org/html/2407.21032v1)

§3 与 §5.1/5.2 T1、Fig.8：用人类偏好刻画窄目标并为扩散模型限制输出，分别观察目标相似度、非目标图像保留和过度退化；比较 SD v1.4 及同方案有/无 HFI，微调型干预提升大于某些只修改 attention 的方法。CLIP 与 LPIPS 只是代理，有限人群偏好的宽泛判定、跨分布适用性和版权结论均未证。仅采用防御评价与非目标保留，不展开有害样本或测试路径。

### [Direct Unlearning Optimization for Robust and Safe Text-to-Image Models](https://arxiv.org/html/2407.21035v1)

§3.2–3.4、§4 的保留侧对照：成对样本把待删视觉语义与保留内容分开，额外去噪保留约束针对只破坏整幅生成能力也会使狭窄指标变好的混淆。SD 1.4 有限消融的保留侧结果与 FID／CLIP 评估可用于设定防御验收，不可当「已彻底忘记」或未来输入鲁棒保证。不处理测试输入、攻击步骤或复现。

### [LLM in a flash v3 修订](https://arxiv.org/html/2312.11514v3)

对照 [v2](https://arxiv.org/html/2312.11514v2)：本窗增量是 v3 §3.3/Fig.6 的 DRAM 热权重行账本，删失效行时用尾部已保留行填洞并同步索引，再加载新行，避免整块重分配；v2 的 windowing 与 row-column bundling 不重计。§4/T2/3 的 M1 Max 等设备比较需绑定 FFN 激活稀疏感知、OPT-6.7B、所列内存与单 batch，§5.1/5.2 仅给更长生成和 speculation 初步边界，不授任意模型速度或总能耗。Ch54 已有跨层搬移、粒度/有效带宽与工作集假定；不再平行增一份案例。

### [Multi-Level Querying using A Knowledge Pyramid](https://arxiv.org/html/2407.21276v1)

§3–4/Alg.1 先查询结构化 ontology，证据不足再看 KG triples 和原文；索引层要先做补全和压缩。§5/T1–3 在 AcadChall/FiQA 比较按相同 backbone 换尺寸/测试路径；例如 GPT-4 补全单独加入时并非提升，合并才更好。SPARQL 生成错误、更新一致性及提前停止误判的回归成本都未由 F1 覆盖，不能宣传由瀑布结构单独带来整体倍率。

### [Tree-of-Traversals](https://arxiv.org/html/2407.21358v1)

§2.1～2.4/Alg.1：图邻接限制动作候选，节点保存已取到的子图，按模型对路径的估值决定尝试或回退。§3～4/T1/2 与 Fig.5/6 将分支数 1 和 3 比较；后退反事实只看实际发生回溯的 2WikiMultiHop 子集，不是全部请求因果效果，且更多分支加调用。跨两张图的音乐数据不让没有同一 KG 接口的 baseline 当等信息对手；这里没有搜索估值校准或延迟保证。

### [Tora: Trajectory-oriented Diffusion Transformer for Video Generation](https://arxiv.org/html/2407.21705v1)

Methodology Fig.3/4、Experiments T1–4：把输入轨迹用 3D 压缩对齐时空 patches，进 DiT 内的条件融合；相同文章内比较 adaptive norm、cross-attention 等，前者条件跟随更好但花费不低，dense-flow-only 训练应对稀疏输入也退。对照限制 512²、16/64/128 帧及不同 U-Net/DiT 底座，有 FVD／CLIPSIM／跟踪轨迹误差，并非真实物理或控制回路评价。早期项目回放可核摘要与方法，不用 10 月 CogVideoX 实现代替本次版本。

### [Understanding GPU Triggering APIs for MPI+X Communication v3 修订](https://arxiv.org/html/2406.05594v3)

仅比较 [v2](https://arxiv.org/html/2406.05594v2) 与 v3 的 Partitioned、HPE/Intel 和 API comparison 对照表。新版澄清 partitioned send 初始化返回并不保证已匹配，匹配可以等到后续；不由名称把 buffer 可复用提早。HPE 的初始化与 stream 触发分离、Intel 的 SYCL 排序说明、MPICH collective 从无到 partial 的表项是各原型/文档判断，不声称 MPI standard 或现有训练框架通用支持、不带性能和运行复现结论。

### [Offline Training of Language Model Agents with Functions as Learnable Weights v4 修订](https://arxiv.org/html/2402.11359v4)

对照 [v3](https://arxiv.org/html/2402.11359v3) 与 v4 的任务人口段：MATH 每类由 80 训练/20 测试改成 20 训练/80 测试；TabMWP 从 100 训练/10 测试改成 10 训练/100 测试。结果数列没有同样重算，不能从正文改字断言跑的是哪一份，也不回读整篇来重新评分。当前可采用的是「结果须与精确分割绑定」这条评价纠错，不从不一致叙述向 Books 迁移分数。若做数字复用，需要作者当次 split manifest 或带对应实验日志的修正版，只在此条重开。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **来源覆盖终态保留**：Z.ai、百度 ERNIE、MiniMax 旧站目录没有恢复目标窗完整正文。当前站、官方发布/组织与窗口主题补查均不能替代旧目录；只在获得可识别目标日的同源完整列表、当时 RSS 或确切作者原文时重新打开该行。由这些缺失材料不能形成正面证据、贡献评分、Books 或无遗漏/性能/安全断言。
- **索引边界终态保留**：Anthropic 只核现存回溯栏目与具名发布，缺本窗历史完整 Research/News；Seed 的 2024 英文目录 3 个响应在 `has_more=false` 停止，但实际 47 项少于 `total=52`，不得把差额估为相关或无关材料。获得日期可核的历史官方目录/RSS，或目标日具名额外原始正文后，只按对应源定点重开。
- **ShieldGemma 未证的更早日期**：实际历史对象和 arXiv v1 已分别限定到本窗观察/公告；早版对象的 Last-Modified 落在上个 BJT 日，不能单独证明当时已向公众开放。若恢复 BJT 07-31 的实际 PDF 公共回放或确切官方发布时刻，只重查技报首公开归属，不重复发行一次。该未证命题不支持候选、Books 或覆盖完整性。
- **窗外及再发行，不阻塞**：实际取回的 Llama 3 作者旧 PDF 在 07-23 UTC 已被抓取（BJT 当时为 07-24 00:16）；其 4D 并行、扩上下文、训练中断、DPO 等关键论证已在旧稿，08-01 的 arXiv v1 不按新研究重计，不修改已有日报日期。Gemma 2 arXiv v1 在 08-02 CS 官榜，06-27 作者发布连至先行报告，07-31 Gemma 2 2B 发布属于前窗。DeepSeek 08-02 Context Caching 同样归次日报告。暂停源和 AI for Science 不属于本次缺失正文。

## 6. 复核

复核者：本次任务主代理（独立于 aug02 作者）。
结论：通过

按本窗 CS 原榜核 27 个拟入选家族的日期和逐项处置；对 Adam 的 CS Cross 条目另取 math New 与前日回放，确认是同日首批而非旧稿跨列。复查 Palu、AQUA、ShieldGemma 的证据深度与精确版本，删去缺全量可比条件或误导的速度倍数，保留实际对照。审阅三项 Replacement 差额并抽检撤回、较早正式发表、范围外和方案复述的多个排除；不把抽检当全榜全文。Meta 实取的旧 PDF 已含被提出的 Llama 3.1 机制，不重计；ShieldGemma 只采本窗正文支持的评价界限，不证更早可见日或线上防护能力。书稿未写：独立读过 Ch54 的可撤销层级和 canonical owner 及 Ch45 等对应现有内容，未造增量。独立语义与格式校验各自通过，保留 §5 的具体历史限制。
