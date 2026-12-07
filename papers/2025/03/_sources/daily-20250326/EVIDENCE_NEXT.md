# 2025-03-26 后续候选：作者证据与对照

只覆盖 2025-03-25（北京时间）。以 [原公开榜与已有筛选](DISCOVERY.md#窗口与实际原榜) 为归属依据；精确 v1 正文优先。这里是作者笔记，不能替代非作者准入校准、证据复核或整日验收。以下分值是具体拟核命题的暂定分值。

## 长序列训练与异构 KV

- **#271 [WLB-LLM v1](https://arxiv.org/html/2503.17924v1)：3 + 2 + 2 = 7，深入。** §§3–5 / Fig. 7、8、9、11：等 token pack 不能均衡文档间不互看的 causal attention 工作；按 attention 与其余线性算子的时间分别估计可变长度 pack。PP 可把极长样本延迟到后续 batch 的分桶队列；CP 另为每篇文档配对首尾切片，余量 round-robin 避免数据 padding，不等 kernel tile 不补齐；变细后的可用 TMA/tiling 效率会变，因此在 per-sequence 和 per-document 间按实际 kernel profile 估计、按 microbatch 选择，不由较少 FLOPs 断言更快。§6 用 H100 SXM 80GB / BF16 / NVLink+RoCE、内部 LLaMA-like 系列与两种上下文配置，对比 Plain-4D 与 Fixed-4D；拆分和装包也有开销，有限训练曲线不证明换入队时点后每步样本、optimizer 状态、收敛必等价。Ch36 现有「从等 Token Packing 到有界 Attention Workload Pool」**明确不改变该步样本集合**，仅在范围末提到 WLB；建议补一条反向选择：延迟 outlier 属于 sampler/step membership 改变，应把等待、用样本口径和恢复单独验收，同时保固定步集合路径。这是实际差异，不移植性能倍率。
- **#457 [Jenga v1](https://arxiv.org/html/2503.18292v1)：3 + 2 + 2 = 7，深入。** §§4.1–4.4 / Fig. 6–8、§§5.1–5.4：用 LCM 大页在状态类型间交还容量，小页仍用类型自己的大小；page-then-layer 布局用适配的地址、步长与页号保持已有 kernel 读接口。尽量让同请求小页落在同一大页，才可能使页生命周期一致，避免 A/B 交错后 A 完成却几乎无可换型的大页。可用两级状态判断全 empty/全 evictable，不能把 live 或引用一律当 free；滑窗只要所需尾段，Mamba 每 512 token 检查点限命中粒度，逐出部分图像 token 可能触发整图 encoder。§7 对照为 vLLM v0.6.3 内仅改 memory manager，H100 80GB / L4 24GB、Table 1 指定模型及部分 FP8；Fig. 14 的 Llama Vision 高请求率 TTFT 改善可伴 TPOT 变差，模拟 20 个并发长输入的调度曲线不是生产 workload 或全引擎比较。Ch54 现有 Rimuru 段覆盖 LCM 及子页全空才合并，尚未解释按回收时机分配为何影响可换型页数；建议只补这一条，与大页驻留和 per-layer 命中条件分开，未核 kernel 或实现。

## 对齐、生成与具身评估

- **#201 [CODA v1](https://arxiv.org/html/2503.17760v1)：2 + 2 + 2 = 6，标准。** §§3–5 / Tables 2–4：冻结已有 MAR/FLUX VAE 主干，在卷积块加 rank-32 LoRA 并训练多级残差码及注意力量化；量化器利用归一化相似度改善码分派，再单独训练 MaskGIT 消费分级 codes。ImageNet 256 上 8×/16× 的 rFID 与生成 FID 是不同评估；MaskGIT 训练为 500K 步、累计 batch 2048，tokenizer 训练另计 10 epochs，继承的连续 VAE 成本不在适配阶段账内。较少采样步、码本利用率和特定重建质量不能证明相同端到端费优于连续方案。仅报告，不改 Ch23/Ch24 对分级表示、先验和解码器分开评价。
- **#272 [NaPO v1](https://arxiv.org/html/2503.17928v1)：2 + 2 + 2 = 6，标准。** §§2–4 从 RLAIF-V 构造偏语言、偏视觉的响应对；生成负例不保证真的应判负，用负 Box–Cox 在 DPO 的 BCE 和更稳健但可能较慢收敛的 MAE 间调节，噪声代理不是错误标签真值。Table 2 同数据组 A1/A2/A3 对比完整、自适应项去除、替回 DPO，CB 58.9/50.0/43.4、CHAIRs 25.7/27.7/29.0；视觉偏置单路对 CB 达 62.3，说明并非逐指标占优。仅报告：受具体负例生成及指标条件约束，不改单/多模态偏好评估或推广为任意噪声率。
- **#19 [IRef-VLA v1](https://arxiv.org/html/2503.17406v1)：2 + 2 + 2 = 6，标准。** §§III–V 分开评估语言指代目标是否存在、缺失时替代对象及其启发式相似度；ReferIt3D 相应测试切分 Table III 的 MVT+二分类 78.3% F1 对图搜索 94.4%，后者给了预生成的场景图，不能当同观测权限的整体能力提升。Table IV 的 94% 是结构解析，61% 是替代相似度，不是人类接受率；§VI 单轮、合成语言和视角样式限制仍在。仅报告，不从用有结构图恢复指代推向真实机器人控制或用户意图真值。
- **#547 [DDIM-InPO v1](https://arxiv.org/html/2503.18454v1)：2 + 2 + 2 = 6，标准。** §§4–5 Eqs. 8–15 将展示的偏好图像映回估计能一步恢复目标的状态，而非将随机前向噪声当成同一训练条件；用联合项的 KL 上界重参数化，反演是近似。Table 1 在 HPDv2/HPS 中 InPO-SDXL 对 DPO-SDXL 65.81% 胜率只对应该 evaluator，独立人评是另一个实验，不加总。Fig. 4 收敛曲线与反演、偏好数据、离线生成/训练全成本分开，不能把减少优化步直接当同倍 wall time。仅报告：不替 Ch24 的生成—去噪不变量，也不将离线偏好假设移作语言 DPO 的一般结论。
- **#649 [Similar v1](https://arxiv.org/html/2503.18665v1)：2 + 2 + 2 = 6，标准。** §§3–5 代理交互步骤由模拟的帮助度、成功机会、效率与模型评判的相关性、连贯性分开标记；数据由同源 GPT-4o-1120 采轨迹，环境内按任务拆训练与人工标注评测。Table 1 的 reward-model 5 维对齐、Table 2 的 DPO 后代理表现不是一个结果，分数不等真实任务状态；MCTS 预算、自动标注偏差与额外候选计费。仅报告：有限基准对现有过程分数边界的验证，不授生产操作可靠性。
- **#777 [Bottleneck Sampling v1](https://arxiv.org/html/2503.18940v1)：2 + 2 + 2 = 6，标准。** §§3–4 在粗阶段用较低分辨率 latent、修细节时恢复高分辨率，迁移时重引可控噪声并调整 scheduler，不能将纯低分辨率采样和插值当等价。FLUX.1-dev Table 1 对降步数和缓存方法，实际计的是 DiT 路径，不含文本 encoder 和 VAE；HunyuanVideo Table 2 同架构只比减步模型，并非同其他跨基座缓存比较。Fig. 7 无 re-shift 的重影与细节反侧支持局部机制，不证任意噪声调度、画质无损或完整请求加速。仅报告。

## 代表性排除与独立首批抽检材料

- **#325 [(G)I-DLE v1](https://arxiv.org/html/2503.18050v1)：不入选。** §§3.1–3.4 (2)–(7) 目标仍为对 allowed set 的条件分布。任意约束集上的 q 满足 D_KL(q‖p)=D_KL(q‖p(·|allowed))−log p(allowed)，所以 minimizer 就是保留 logits、把其余设成负无穷后 softmax；对保留项只减同常数也不改变 softmax，概率比不变，前提是 allowed 非空且有正概率。§4/Table 1 的 GPT-4o judge 均值差不能据此归因于新机制；未见能区分两个实际采样过程的必要控制，不把负证据升级为实验造假判断。
- **#703 [AlphaSpace v1](https://arxiv.org/html/2503.18769v1)：不入选。** §§3–5 及 Table 1，预给 tokenized 场景坐标和合成序列、固定每类 12 次 picking / stacking。开源稿展示输入和任务特化可工作，无法隔离新机制与手工 scene 表征或训练比较条件；对无感知动态环境的反侧已公开。不是本日应采用的通用设计差额。

## DeepSeek-V3-0324 03-25 技术公告

**[DeepSeek-V3-0324 部署兼容性公告](https://www.deepseek.com/news/v3-0324/)：2 + 2 + 2 = 6，兼容性局部深入。** 中文官文明确日期 03-25、同一 base/仅改后训练、自托管同时替换 checkpoint 和 tokenizer_config，托管 API 使用方式不变；[API 发布页](https://api-docs.deepseek.com/news/news250325/)独立确认 API 层与授权说明，将 [03-24 运行切换](https://api-docs.deepseek.com/updates/#date-2025-03-24)保持为另一事件而不迁移。比过 [部署资产 f6be68c](https://huggingface.co/deepseek-ai/DeepSeek-V3-0324/raw/f6be68c847f9ac8d52255b2c5b888cc6723fbcb2/tokenizer_config.json) 与 [旧配置 8651896](https://huggingface.co/deepseek-ai/DeepSeek-V3/raw/86518964eaef84e3fdd98e9861759a1384f9c29d/tokenizer_config.json) 的完整 JSON：旧按有无正文分支，新检查 tool_calls 已定义且非 null，可在工具调用标记之前保已有 assistant 文本，工具结果组有独立边界及重置；该条件不等数组长度非零。另一差异 model_max_length=131072→16384 是配置字段，不等官网所称开源/托管上下文规格、有效长度或运行验证。不由静态差异推出服务端模板、模型成功率或 RL 因果。与 03-25 日报的 [上一窗停点](../daily-20250325/SOURCES.md#deepseek-0324-部署资产定点重开)仅核归属、未复审更早材料；候选是本窗首次可核的部署说明，不是宣称资产 03-25 首传或首可见。Books 待非作者核对 Ch35 实际现有兼容说明。

## 重要修订：原榜所列事件，不回填首发

以下对照均实取两个精确版本 HTML；原榜的 Replacement 日期与 [各 arXiv 版史](https://arxiv.org/abs/2503.01840)一同限定版本。版史的提交日期本身不作公开日。比较方法和表格的实际字段、必要定义与反侧，不以标题、注释或页数变化判修订。

- **#1306 [EAGLE-3 v2](https://arxiv.org/html/2503.01840v2#S4.SS3)，重要版本，沿用家族不重估分。** 相对 [v1](https://arxiv.org/html/2503.01840v1)，v2 新增 SGLang §4.3/Tables 3–4；vLLM 的 §4.4 新增配置说明，Table 5 数值逐格仍是 v1 Table 3。单 H100、LLaMA-Instruct 3.1 8B、MT-Bench、SGLang v0.4.4 的无树链 3 对照，batch 24 EAGLE 0.93×，EAGLE-3 1.39×，batch 64 EAGLE-3 1.38×；比率以**同框架禁投机**为 1，并非对 vLLM。Table 4 标 latency、数据实际上为 token/s。vLLM Table 5 正文写 RTX3090、图注写 A100，且文字「最大提升」与数值对应的是仍获益的较大 batch，不是最大倍率；不签其 GPU 或通用排序。作者实验的树深 6→8 不替实测无树链配置。Ch48 已保饱和、接受率与 target 验证成本；仅报告新增验证边界。
- **#1236 [SANA-1.5 v3](https://arxiv.org/html/2501.18427v3#S2.SS5)，重要版本，不重估分。** [v2](https://arxiv.org/html/2501.18427v2) 已有 growth、剪层和 NVILA-2B 的解释式成对筛选；v3 进一步给逐图 yes/no 及同答时按 logprob 比较的选择接口、GenEval 风格训练集与另一个校正 SFT 数据切片，不能说 v3 首创赛事。§3/Table 2 的 4.8B v2→best-of-2048 0.81→0.96 是指定选择预算的绝对变化（不是 15% 相对改善），筛选器、采样与训练数据同时变，未隔离二元 judge，也不以同 benchmark 相似 prompt 证明通用泛化。主代价须计生成数、VLM 打分及训练；仅报告。
- **#1200 [VisionReward v2](https://arxiv.org/html/2412.21059v2#S3.SS3)，重要版本，不重估分。** 对 [v1](https://arxiv.org/html/2412.21059v1) 的多维度优选主张，v2 §3.3/Table 9 给出新关键反侧：CogVideoX-5B 将 dominance 约束从维度收紧到子维度及每个问题，约 5k 对、batch 64、lr 2e-6、DPO β=500、300 steps，VisionReward 分为 4.573 / 4.539 / 4.514（base 4.303）；v1 已有整体 MPO 4.573 以及相邻实验，不能把同值复用算一项新成功。三路的总分阈分别为 0.6 / 0.5 / 0.4，评价又使用同系列 scorer；不是只改粒度的析因，也非人类偏好或更严条件单调提高。仅报告新边界，稳定消费者不改。

**具名修订排除：** #1253 [PIM v1](https://arxiv.org/html/2502.07578v1) / [v2](https://arxiv.org/html/2502.07578v2) 的机制、硬件/评价正文与表述保持，变化集中在摘要呈现/会议信息，未见新增资源取舍；#1339 [SANA-Sprint v1](https://arxiv.org/html/2503.09641v1#S3.T2) / [v2](https://arxiv.org/html/2503.09641v2#S3.T2) 独立核对补回原段落比较漏掉的实际表格变动：1.6B 4／2／1 步的 FID 6.66／6.76／7.59 → 6.54／6.50／7.69；1 步 GenEval 0.74→0.76，CLIP 三档也更新。延迟、步数和连续时间主机制未变；目前没有依赖这几行数值的采用判断或书稿，保订正不新增；#1288 [AIOS ECCOS v2](https://arxiv.org/html/2502.20576v2) / [v3](https://arxiv.org/html/2502.20576v3) 简化摘要，双阶段及正文无新增实质；#1247 [Dynamic Noise v3](https://arxiv.org/html/2502.05400v3) 恢复 [v1](https://arxiv.org/html/2502.05400v1) 的正文与结果，段落对比一致，v2 曾经撤回仍不得用。本窗不是拒绝后续实质修订；不从恢复版本推断撤回原因或原方法已证。

DeepSeek 的实际对照落到 `TRAIN-CHECKPOINT` [Ch35 发布资产完整交接](../../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约)：现文把 exact weight revision 与 tokenizer/vocabulary、chat template/stop metadata 作为同一发布资产，并要求在真实组合上做 request-level smoke。静态配置提供这一已覆盖命题的具体例子，不另立 owner，不复制到 Books。
