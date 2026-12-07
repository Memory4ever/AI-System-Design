# Daily Research — 2024-07-13

**规范：** V3
**窗口：** 2024-07-12 ～ 2024-07-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T01:06:21+08:00

## 1. 结论

今天最值得对照的是三种不同的设计变化：FlashAttention-3 在已有 IO-aware tiling 上，再把搬运、矩阵乘和 softmax 的执行时序错开；Q-GaLore 把训练状态的低秩、低精度和刷新频率分开；ECoT 把依据相机和当前机械臂状态的中间推理插到动作之前。这三条路径分别受硬件、训练预算和闭环延迟约束，不能用各自最好的一个数字替代完整系统验证。

本窗保留 53 个去重家族：46 个 arXiv 首发正文、6 个 arXiv 实质修订和 1 个独立工程复现。45 项标准审阅、8 项深入审阅；同日 FA3 的联合发布与初始代码同属一族。原始目录的 374 New、41 Cross、294 Replacement 不是候选数。3 项在 Books 已有覆盖，50 项仅报告，无书稿改动；独立验收见 §6，历史档限制见 §5。

## 2. 来源覆盖

窗口为北京时间 2024-07-12。查询/停止点、边界样本与版本记录见[本日发现记录](../_sources/daily-20240713/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 在本窗及相邻日期换算 `pubDate`；相邻条目为 07-10、07-17 | 已检查 | 无窗内相关发布 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的语言模型、训练、可靠性主题 日期定点；[Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024) 单独核页日 | 已检查 | 本次有界官方检索无窗内相关发布，不是旧全站索引 |
| SRC-GOOGLE-AI | [Research 2024-07 日历](https://research.google/blog/2024/07/) 读至月末尾的 07-09；[DeepMind Research](https://deepmind.google/research/) 本窗主题定点及 arXiv 交叉归并 | 已检查 | Automata、Speculative RAG、Still-Moving 各只算一个家族，后发目录不改归属 |
| SRC-META-AI | [官方 Research](https://ai.meta.com/research/) 和 [Blog 2024 切片](https://ai.meta.com/blog/?page=9) 定点核模型、训练、内核；作者原件与宽榜去重 | 已检查 | FA3 有 Meta 合作作者，以官方联合公告和精确版归并；不把所有作者关联算 Meta 独立发布 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 核 2024-07 的日期切片，定点回查 [Qwen2](https://qwenlm.github.io/blog/qwen2/) | 已检查 | 无本窗机制更新 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/) 2024-06-28 到 07-25 邻接；[DeepSeek-V2.5 版本史](https://www.deepseek.com/en/news/deepseek-v2-5/)校对 0628、0724 | 已检查 | 无本窗机制更新 |
| SRC-MOONSHOT | [官方 changelog](https://platform.kimi.com/blog/posts/changelog) 07-01、07-10、07-31 段及 [MoonshotAI Research](https://github.com/MoonshotAI) 主题定点 | 已检查 | 07-10 context caching 文章非当窗新事件 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不打开混元及无法与其分离的内容 | 受阻 | 仅用户明确恢复才重开；不构成已覆盖或零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 入口；以 [GLM-4 版本记录](https://github.com/THUDM/GLM-4) 与 [官方发布说明](https://docs.z.ai/release-notes/new-released) 定点核 2024-07 的 GLM/推理机制 | 已检查 | 现行 Research 不是完整 2024 逐日清单；未见准入的 07-12 原件 |
| SRC-BYTEDANCE-SEED | [论文入口](https://seed.bytedance.com/en/public_papers) 2024 目录 `0/20/40` 至 `has_more=false`，技术 Blog `0/20`；核对记录内链接指向的公告日 | 已检查 | 目录日不是 arXiv 公告日；无窗内新增 Seed 家族 |
| SRC-BAIDU-ERNIE | [官方千帆平台更新 2024-07](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)，07-12 行及 [ERNIE 官方仓库](https://github.com/PaddlePaddle/ERNIE) 定点 | 已检查 | SDK 多一条既有预览端点调用和批量预测参数，不是技术报告或独立模型机制 |
| SRC-XIAOMI-MIMO | [官方 MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 自列 2025 年首发阶段 | 不适用 | 2024-07 该公开系列尚未启动 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)／[中文 Blog](https://www.minimaxi.com/blog) 与 [官方 dated News](https://www.minimax.io/news/3-billion-interactions)、[MiniMax-AI](https://github.com/MiniMax-AI) 定点 2024-07 | 已检查 | 未见窗内技术原件；现行 Blog 不能证明旧市场动态无遗漏 |
| SRC-ARXIV | [arXiv CS 当日快照](https://web.archive.org/web/20240712015921id_/https://arxiv.org/list/cs/new) 三段到末尾；在约定分类内按机制主题找线索、浏览相关标题、读完整题摘、定点比较精确修订 | 已检查 | 快照是该 CS 用途的入口，未全量审阅所有条目或分类 |
| SRC-USENIX | [OSDI ’24](https://www.usenix.org/conference/osdi24/technical-sessions)、[ATC ’24](https://www.usenix.org/conference/atc24/technical-sessions) 当地 07-11 下午及 07-12 议程的 AI 系统相关项；会议页明确正文已于 07-10 起开放 | 已检查 | 复核演讲不改正文日期；无本窗可确认的另行技术发布 |
| SRC-OPENREVIEW | 仅对有会议信号的候选身份和当前发表页定点补核，不做全站扫描、不恢复暂停条目 | 已检查 | [COLM 2024 Automata 发表页](https://openreview.net/forum?id=BDBdblmyzY) 与当窗同论文，既有会议信号未改变原榜归属 |
| 表外：[NVIDIA 技术博客](https://developer.nvidia.com/blog/next-generation-of-flashattention/) | 只核 07-12 FA3 联合发布，与 PyTorch、作者和仓库证据合并 | 已检查 | 作者个人页未见可唯一换算的时间，见 §5 |
| 表外：[llm.c](https://github.com/karpathy/llm.c/discussions/677) | 核 #677 开贴 UTC 时间、原作者训练和评价记录 | 已检查 | 原文不是匹配数据的历史复现；未重跑 |
| 表外：[Patronus AI](https://www.patronus.ai/research/lynx-hallucination-detection-model) | 厂商供稿的准确时区及当窗 arXiv 论文分别归档 | 已检查 | 不重复计前一日制品发布 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Deconstructing What Makes a Good Optimizer for Language Models](https://arxiv.org/html/2407.07972v1) | 2024-07-12 | Adam 的全参数预条件并非比较预训练优化器时的唯一假设，跨超参 sweep 后进一步隔离层级作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小中型 C4 受限对照 |
| [AutoMate](https://arxiv.org/html/2407.08028v1) | 2024-07-12 | 借可拆解轨迹生成专家监督，再按几何条件把专家蒸馏到一条策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：时序匹配、仿真与真机受限装配 |
| [Knowledge Overshadowing Causes Amalgamated Hallucination in Large Language Models](https://arxiv.org/html/2407.08039v1) | 2024-07-12 | 语料事实可全为真而合取问句仍错：控制条件频率与长度揭示不平衡导致的过泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：控制任务，不升级为普遍因果 |
| [RoLoRA](https://arxiv.org/html/2407.08044v1) | 2024-07-12 | 把低秩适配放到旋转后的基底，减少微调破坏激活量化前提的情况；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型、量化流程及旋转成本有限 |
| [Towards Interpretable Foundation Models of Robot Behavior](https://arxiv.org/html/2407.08065v1) | 2024-07-12 | 将任务条件变成单独生成的策略参数，隔离通用生成器与每份上线行为的更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟证明单任务参数生成，不认证个性化可靠性 |
| [Non-convergence of Adam and other adaptive SGD methods](https://arxiv.org/html/2407.08100v1) | 2024-07-12 | 自适应分母不能保证非消失外部步长下的随机迭代收敛，论文给出严格条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：非生产优化器通用定理 |
| [Automata-based constraints for language model decoding](https://arxiv.org/html/2407.08103v1) | 2024-07-12 | 用 detokenization transducer 将字符正规语言或确定下推文法转换到 token 边界；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md) 的 token mask 与状态同步 |
| [How Well Can a Long Sequence Model Model Long Sequences?](https://arxiv.org/html/2407.08112v1) | 2024-07-12 | 不同归纳偏置的长度外推、内容和位置敏感性须分轴比较，固定状态不等于可用无限历史；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#生产评估不能只看最大长度) |
| [Privacy-Preserving Data Deduplication for Enhancing Federated Learning of Language Models](https://arxiv.org/html/2407.08152v1) | 2024-07-12 | 允许跨客户端去重但不汇集原始语料，代价变成私有集合协议和明确的威胁模型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定协议和参与者信任边界 |
| [SoupLM](https://arxiv.org/html/2407.08196v1) | 2024-07-12 | 对同源模型分层学习可合并权重，直接比较统一插值与任务间能力偏移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：兼容检查点和有限的选择/评估条件 |
| [PrefCLM](https://arxiv.org/html/2407.08213v1) | 2024-07-12 | 将多教师的分歧保在证据融合中而非简单多数票，改变机器人偏好监督的信任边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模反馈与受限模拟对照 |
| [Speculative RAG](https://arxiv.org/html/2407.08223v1) | 2024-07-12 | 小模型并行生成带理由的证据子集答案，大模型只评分择一，改变 RAG 的质量—延迟分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该验证不是原文审计或 exact speculation |
| [Beyond Benchmarks: Evaluating Embedding Model Similarity for RAG Systems](https://arxiv.org/html/2407.08275v1) | 2024-07-12 | 向量相似、排序相似和小 k 的实际文档重叠并不等价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：五数据集与较小查询样本 |
| [Continual Visual Mapping](https://arxiv.org/html/2407.08279v1) | 2024-07-12 | 用冻结语言语义空间加结构化距离损失约束不断更新的轻量视觉模型；2 + 1 + 2 = 5 | 标准完成 | 仅报告：紧资源模拟和图像分类，不当作整机实测 |
| [Q-GaLore](https://arxiv.org/html/2407.08296v1) | 2024-07-12 | 随层自适应换投影基底、压低状态位宽，利用随机舍入保低幅更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限训练预算下的可行性，不以单卡完成等价全量训练 |
| [DenseFusion-1M](https://arxiv.org/html/2407.08303v1) | 2024-07-12 | 把视觉专家产物先作为 caption 训练数据的可见先验，而非只换更大的 captioner；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉任务和数据工程路径 |
| [HDT: Hierarchical Document Transformer](https://arxiv.org/html/2407.08330v1) | 2024-07-12 | 文档结构决定每样本 mask，需按层级布局 KV 才能将逻辑稀疏兑现为可跳过块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构化文档的机制与实测边界 |
| [Skywork-Math](https://arxiv.org/html/2407.08348v1) | 2024-07-12 | 单扩合成 SFT 量先补简单题，另配难题数据改变较难切片的增长；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同系列合成策略和有限训练预算 |
| [AutoBencher](https://arxiv.org/html/2407.08351v1) | 2024-07-12 | 用不同于既有评测的模型排序与区分度约束生成 benchmark，而非只扩题数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有条件的评测生成方法 |
| [OrthCR](https://arxiv.org/html/2407.08374v1) | 2024-07-12 | 正交适配仍可能漂移，固定预训练锚和跨塔蒸馏使保新旧任务的因素可分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP few-shot 对照及后续命名边界 |
| [Self-training Language Models for Arithmetic Reasoning](https://arxiv.org/html/2407.08400v1) | 2024-07-12 | 固定生成数据和当前策略在线生成的反馈不同，比较 SFT 与偏好更新的稳定性和迁移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：算术答案可程序验的窄对照 |
| [Parallelizing Autoregressive Generation with Variational State Space Models](https://arxiv.org/html/2407.08415v1) | 2024-07-12 | 把未观察输出的逐步依赖移到结构化隐变量与 SSM scan，改变生成因子分解而非并行执行同一个 LM；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小图像序列的机制实验 |
| [Beyond Instruction Following: Evaluating Rule Following of Large Language Models](https://arxiv.org/html/2407.08440v1) | 2024-07-12 | 规则触发和执行是不同错误，常见 CoT 不保证规则忠实度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：基准构造及提示边界 |
| [Infinite Motion: Extended Motion Generation via Long Text Instructions](https://arxiv.org/html/2407.08443v1) | 2024-07-12 | 对既有短段 latent diffusion 另学过渡与时戳接口，以分段拼接换长序列生成；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测动作过渡不等全局一致 |
| [KVMerger](https://arxiv.org/html/2407.08454v1) | 2024-07-12 | 从删 token 改为按相邻 key 相似分组、围绕枢轴合并 KV；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语义近似与预填充额外费用 |
| [Lynx: An Open Source Hallucination Evaluation Model](https://arxiv.org/html/2407.08488v1) | 2024-07-12 | 论文新增可复查的 groundedness 标签、专用 judge 数据和对照；前一日制品发布不重算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 judge 和基准口径 |
| [Emergent Visual-Semantic Hierarchies in Image-Text Representations](https://arxiv.org/html/2407.08521v1) | 2024-07-12 | 不以一般零样本分数代替层级关系，径向顺序目标可在文本对上校准视觉—语义嵌入；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人造描述层级及所测 VLM |
| [MELLE: Autoregressive Speech Synthesis without Vector Quantization](https://arxiv.org/html/2407.08551v1) | 2024-07-12 | 连续 mel 帧直接自回归，回归外还需要采样分布与停止头，不只是删 VQ；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测单语 zero-shot TTS 与独立声码器 |
| [On the Universal Truthfulness Hyperplane Inside LLMs](https://arxiv.org/html/2407.08582v1) | 2024-07-12 | 相同规模下训练任务多样性比重复加样本更能支持 OOD probe，单任务 probe 不能代表通用真值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可分性非因果或普适几何 |
| [FlashAttention-3](https://arxiv.org/html/2407.08608v1) | 2024-07-12 | 在 IO-aware 分块上显式重叠搬运、矩阵乘与 softmax，用 FP8 数值对照界定低精度代价；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#flashattention-在这里的位置) 的硬件感知执行和数值边界；实验细节保留在此 |
| [β-DPO](https://arxiv.org/html/2407.08639v1) | 2024-07-12 | 以 batch 内 preference gap 代理修正 β、另做随机过滤，要求两种因素分开对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理未校准成人类真偏好 |
| [Confidence-based Estimators for Predictive Performance in Model Monitoring](https://arxiv.org/html/2407.08649v1) | 2024-07-12 | 延迟标签下给出 average confidence 估 accuracy 所需校准条件、区间与失效比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类校准定理和比较，并非无标签质量保证 |
| [Still-Moving](https://arxiv.org/html/2407.08674v1) | 2024-07-12 | 训练引入再移除可吸收静止样本约束的 motion adapter，将个性化空间先验与运动先验分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 inflation 主干条件 |
| [SEED-Story](https://arxiv.org/html/2407.08683v1) | 2024-07-12 | 交替文本/连续图像通路的历史预算不能直接复用文字 attention sink；保留图像边界近邻并对照超过训练长度的生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：独立公开底座，局部故事连续性 |
| [Robotic Control via Embodied Chain-of-Thought Reasoning](https://arxiv.org/html/2407.08693v1) | 2024-07-12 | 增加感知和机器人状态推理监督，区分视觉接地分支与语义 CoT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 VLA/机械臂的质量—频率边界 |
| [Mitigating Catastrophic Forgetting in Language Transfer via Model Merging](https://arxiv.org/html/2407.08699v1) | 2024-07-12 | 分支在数据块独立适配后周期合并，控制源域遗忘与目标域收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：继续预训/指令微调及语言对有限 |
| [Flex-TPU](https://arxiv.org/html/2407.08700v1) | 2024-07-12 | 逐层可切换驻留数据流，选择依赖 shape 与阵列，并拿强静态 OS 做反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CNN/FC 模拟不是实硅或 LLM 证据 |
| [Live2Diff](https://arxiv.org/html/2407.08701v1) | 2024-07-12 | 因果帧读口、warmup、按 denoise 阶段留 KV 与跨帧流水共同使实时处理可选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频翻译，质量和等待时间须一起评 |
| [HiRes-LLaVA](https://arxiv.org/html/2407.08706v1) | 2024-07-12 | tile 不是独立像素 token 池，保原空间邻接再压缩 token，并用边界诊断测碎片化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：拆块重组的特定 VLM 对照 |
| [GTA: A Benchmark for General Tool Agents](https://arxiv.org/html/2407.08713v1) | 2024-07-12 | 同评工具选择、参数、返回理解与最终任务，真实良性工具比虚构 schema 更能暴露执行落差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限工具、任务和匹配规则 |
| [A Taxonomy for Data Contamination in Large Language Models](https://arxiv.org/html/2407.08716v1) | 2024-07-12 | 通过训练控制发现非逐字暴露也可能抬高评价，对去重与评估独立性有意义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验性泄漏诊断，不作真实语料断言 |
| [Unifying 3D Representation and Control of Diverse Robots with a Single Camera](https://arxiv.org/html/2407.08722v1) | 2024-07-12 | 用视觉条件化的几何和微分运动场替代已知解析运动学，在观测中闭环修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单相机是部署条件，非训练或通用 VLA |
| [MetaUrban](https://arxiv.org/html/2407.08725v1) | 2024-07-12 | 将场景布局和动态参与者密度成组合因素，训练/测试分开检验观察到的泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真中测到的边界，不认证实际安全 |
| [MATHCHECK](https://arxiv.org/html/2407.08733v1) | 2024-07-12 | 同题的任务与输入变换拆开静态正确率和行为稳健性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：基准构造、打分与切片 |
| [Real-Time Anomaly Detection and Reactive Planning with LLMs](https://arxiv.org/html/2407.08735v1) | 2024-07-12 | 快检测/慢推理各设时限并把等待纳入候选回退的闭环可行性，不能由模型推荐代替控制；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限安全实验和控制假设，不保证开放环境 |
| [Video Diffusion Alignment via Reward Gradients](https://arxiv.org/html/2407.08737v1) | 2024-07-12 | 用可微像素 reward 的密集梯度替代仅采样评分，截断反传控制代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 reward、采样、模型和反传口径 |
| [llm.c GPT-2 1.6B reproduction outcome](https://github.com/karpathy/llm.c/discussions/677) | 2024-07-12 | 给出完整 1.56B 级运行的单节点训练证据及评价不等价界线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史训练费用和非等价同规模复现 |
| [SpikeGPT v5](https://arxiv.org/html/2302.13939v5) | 2024-07-12 | 重要修订：新增算术能耗模型及架构替换对照；不重复评分 | 深入完成 | 仅报告：所列功耗是代理而非实测 |
| [AdaDiff v2](https://arxiv.org/html/2309.17074v2) | 2024-07-12 | 重要修订：增加小模型、静态深度与 sampler 的对照；不重复评分 | 深入完成 | 仅报告：分辨运行深度、分布与实际延迟 |
| [Understanding Transferable Representation Learning and Zero-shot Transfer in CLIP v2](https://arxiv.org/html/2310.00927v2) | 2024-07-12 | 重要修订：补充跨模态检索和负对正则的反侧；不重复评分 | 深入完成 | 仅报告：正负对的身份约束仍未普遍闭合 |
| [A Long Way to Go: Investigating Length Correlations in RLHF v2](https://arxiv.org/html/2310.03716v2) | 2024-07-12 | 重要修订：补无 KL 长度对照、DPO 和扩大 RM 的反侧；不重复评分 | 深入完成 | 仅报告：评价协议与 reward 数据依赖 |
| [Alice in Wonderland v3](https://arxiv.org/html/2406.02061v3) | 2024-07-12 | 重要修订：新增参数化及等价改写控制，区分评测模板捷径；不重复评分 | 深入完成 | 仅报告：单类关系推理诊断 |
| [Is It Good Data for Multilingual Instruction Tuning or Just Bad Multilingual Evaluation for Large Language Models? v2](https://arxiv.org/html/2406.12822v2) | 2024-07-12 | 重要修订：新增往返翻译控制本地知识与翻译痕迹；不重复评分 | 深入完成 | 仅报告：有限语种、译器和评价的混合结果 |

## 4. 证据与知识整合

### [Deconstructing What Makes a Good Optimizer for Language Models](https://arxiv.org/html/2407.07972v1)

v1 §3.1–3.5、§4/Figs. 1–8：在 C4/T5 tokenizer 上分别比较最优验证 loss 和对学习率、动量误设的敏感性。改变模型规模、去掉 QK norm/z-loss、延长训练后，Adam、Adafactor、Lion、Signum 仍多有重叠；SGD 对学习率/动量更敏感。层级二阶缩放的 Adalayer 在输出层和 LayerNorm 恢复更细预条件后接近 Adam；这不是“所有剩余参数始终可改普通 SGD”。以所测小中型解码器、样本/步数和验证 loss 为界。优化器状态、算子实现和真实训练吞吐不能由 loss sweep 代替，归属 `TRAIN-PRETRAINING`。

### [AutoMate](https://arxiv.org/html/2407.08028v1)

v1 §IV–VI：构造仿真可用几何后，专家阶段反用可行拆解轨迹配合时序匹配和 RL；几何编码、教师蒸馏、课程 RL 把专家并为共享策略。仿真约 100 种持有任务与真机子集不是同一人口，仍要约束初始位姿、部件几何和接触误差。真机观察支持所测装配的迁移，不等所有新件可零样本执行，也不宣称逆向路径自动为真机计划。归属 `MULTIMODAL-EMBODIED-VLA`。

### [Knowledge Overshadowing Causes Amalgamated Hallucination in Large Language Models](https://arxiv.org/html/2407.08039v1)

v1 §2–4/Tables 1–4：用同时含常见和稀有条件的问句测试事实合取，再在微调控制实验中固定条件构造、改变频率比或条件 token 长度。单个条件对应答案可正确，组合时模型仍倾向热门条件答案。Pythia/Llama-2/Mistral 等合成设置使数据不平衡成为可检验的原因之一，而非证明真实预训语料的每次错误皆如此。§5 的对比解码依赖可识别的遮蔽条件、有额外模型求值；只保留 `TRAIN-DATA` 的切片与归因启发。

### [RoLoRA](https://arxiv.org/html/2407.08044v1)

v1 §3–5/Tables 1–3：先吸收 RMSNorm scale，块间旋转可折入权重；SwiGLU 等非线性无法任意移过，FFN 下投影前仍需在线 Hadamard。作者对照先旋转再适配与先适配再旋转，随后核 Alpaca 52K 微调的 LLaMA2-7B/13B、LLaMA3-8B 与特别的 LLaVA 实验，权重 RTN/GPTQ、activation RTN，W/A 同低比特时收窄普通 LoRA 的退步。等价是量化前的代数条件；在线旋转、再校准与原/新任务回归计入成本，分类分数未验证服务时延。归属 `TRAIN-LORA` 的适配器位置，执行约束交给 Ch49。

### [Towards Interpretable Foundation Models of Robot Behavior](https://arxiv.org/html/2407.08065v1)

v1 §3–5/Tables 1–2：共享生成器从任务文字条件采样一组完整策略权重，低级执行只读冻结策略，因而更新一份实例时可隔离其他任务参数。64 个模拟任务、各 10 次重跑，对照随机、训练参数逐坐标统计和多份采样；多份候选的质量包含选择费用，不能将其等同于单次采样。未测真实交互编辑、生疏任务或策略安全。归属 `MULTIMODAL-EMBODIED-VLA`，保参数生成与直接动作推理的区别。

### [Non-convergence of Adam and other adaptive SGD methods](https://arxiv.org/html/2407.08100v1)

v1 Theorems 1.1–1.2、4.11、Corollaries 4.20/4.22；结论是受约束随机迭代不能几乎处处收敛至任何随机点，不是 loss 必发散。例如平方目标、i.i.d. 有界数据、持续噪声、batch 有界、正学习率上下界及 Adam 动量参数关系满足时，自适应缩放不能消除该限制。它不裁决步长衰减、增长 batch、有限时长稳态质量等不同问题；后续 v2 不作为今天发表的证据。归属 `TRAIN-PRETRAINING`，保理论反例。

### [Automata-based constraints for language model decoding](https://arxiv.org/html/2407.08103v1)

v1 §2.3–2.5、3.2/Figs. 4–7：先把 detokenization 表成 token→字符的转换器，再与字符 FSA 或确定语法 PDA compose，允许一个 token 穿越多个语法边界；有限状态或状态+栈提供下一 token 合法集合以及 EOS 前提。只覆盖词表可表达的串，不等于所有 JSON Schema 或值的业务正确性；大分支和预编译成本仍在。后续 COLM 版的速度数据不移进 v1。Ch51 已有类似的完整字符消费、合法 token mask 和 beam 回滚同一状态边界，保本例为形式化佐证。

### [How Well Can a Long Sequence Model Model Long Sequences?](https://arxiv.org/html/2407.08112v1)

v1 §4–5/Tables 1–4：同 2.7B 同数据部分比较 Mamba2、Mamba2Attn、Transformer++，另列训练条件不同的 RecurrentGemma、RWKV、Sheared-LLaMA。RULER 和位置/内容受控 needle 的排名不同；训练长度两倍时部分 attention 配置接近零，有些 recurrence 也明显退步，把 essay 换重复句或将数字换 UUID 会改结果。合成 exact-match 不估计真实 workload，更不宣布架构一边倒。Ch22 已将 max length、状态、证据位置与实际读取分开。

### [Privacy-Preserving Data Deduplication for Enhancing Federated Learning of Language Models](https://arxiv.org/html/2407.08152v1)

v1 §II-D、IV–VI：以多方集合交集删除跨站重复，比集中原始材料或各客户端两两穷举更符合受限的协作条件；同时检查协议耗时以及去重前后的本地模型 perplexity 与训练费。它依赖协议披露的输出与被动参与者边界，不能延伸到恶意参与者、隐私攻击或任意非独立数据人口，也不把去重改善等同于隐私证明。归属 `TRAIN-DATA`，作为跨域去重的条件例。

### [SoupLM](https://arxiv.org/html/2407.08196v1)

v1 §2–4/Tables 2–3：保持两个亲缘 checkpoint 原权重冻结，比较全局插值系数与可训练细粒度系数，元数据训练和搜索改变语言/多模态测试项表现。Vicuna/LLaVA 的共享基底和可映射权重是前提，样本、LR、epoch 和评价选择成本均在；部分项随最优解移动不代表所有模态都改善，也不能据此任意模型混合。归属 `TRAIN-PRETRAINING` 的产物组合边界。

### [PrefCLM](https://arxiv.org/html/2407.08213v1)

v1 §III–IV：候选教师提供 preference 证据，融合允许保留不同意见；以多数投票 MajCLM、手写偏好、迭代生成的教师作为对照，并拆同质/异质人数。在 Walker、Button Press 等有限条件和 N=10 人机偏好例中，教师人群、交互反馈与执行中的安全并不等价。语义反馈、教师求值和重复训练都要计费，不用小规模满意度批准自主执行。归属 `MULTIMODAL-EMBODIED-VLA`。

### [Speculative RAG](https://arxiv.org/html/2407.08223v1)

v1 §3/Alg. 1、§4/Tables 1–2/Fig. 2：按 query-conditioned embeddings 将文档分簇，从各簇抽文档形成多组输入。Mistral-7B 专用 drafter 生成答案与理由，通用 Mistral-7B 或 Mixtral-8×7B 按 self-consistency/self-reflection 和 drafter score 择一。后者并未重读原文，也不保持大模型的原始 token 分布。四个 benchmark、每种随机 100 条独立处理无跨请求 batching 的延迟对照依赖可并行 endpoint 且有额外 embedding、分簇、蒸馏和多份草稿费用；不把 PubHealth 最大分差或平均时延当通用 SLO。归属 `AGENT-RAG`，不是 Ch48 的无损采样。

### [Beyond Benchmarks: Evaluating Embedding Model Similarity for RAG Systems](https://arxiv.org/html/2407.08275v1)

v1 §3–6/Figs. 2–4：分别比较表示 CKA、top-k Jaccard 与带排序相似，五个 BEIR 数据集上模型家族可相近，却可能在 k 小时返回不同文本。以 NFCorpus 的 25 查询可视化为例，前十选择与排序相似不完全同向。没有冻结 query/population 和下游回答质量复测，不能由相似排名批准索引替换或兼容向量。归属 `AGENT-RAG`。

### [Continual Visual Mapping](https://arxiv.org/html/2407.08279v1)

v1 §3.2、§4/Tables 1–2：视觉侧用缩小 ResNet，向固定语言类别空间学习而非新增孤立分类头，并以语义距离监督相近/相远类别；分开比分类损失、映射损失和回放 buffer 大小。CIFAR100、Tiny-ImageNet 与 CORe50 检查准确率、遗忘（CORe50 不同协议不能同算），不等目标端侧硬件上已经实时、低成本或可随时纳入任意新概念。归属 `MULTIMODAL-REPRESENTATION`。

### [Q-GaLore](https://arxiv.org/html/2407.08296v1)

v1 §3.2–3.5、§4.2–4.4/Tables 1–2：GaLore 的固定周期 SVD 改为按各层相邻投影相似度拉长刷新间隔；投影用 INT4、权重 INT8，保高精梯度做更新，在写回用随机舍入而非直接丢低于量级的小更新。C4 上 60M–1B 的验证 PPL 和 7B 的 40K 步、RTX 4060 Ti 16GB 运行只验证有限预算可行，并未证明训练到同等能力；与 8-bit Adam、GaLore、LoRA/QLoRA 的预训练/微调基线也不能混用。SVD、反量化、舍入、内存峰值与并行训练兼容均需另核。归属 `TRAIN-PRETRAINING` 的训练预算。

### [DenseFusion-1M](https://arxiv.org/html/2407.08303v1)

v1 §3.2、§4.1–4.3/Tables 2–5：目标、区域和 OCR 等专用感知输出先变成 captioner 的显式输入；不是推理时所有专家并出答案。数据用于 LLaVA 多种分辨率配置，同预算的较小消融区分有/无融合与 vision encoder 冻结/解冻，增强多项感知和文档能力但幅度随靠近像素任务而变。筛图、专家求值、caption 质量及训练都计费，有些任务混有分辨率或数据变化，不归因给单一模块；归属 `TRAIN-DATA` 的监督构造。

### [HDT: Hierarchical Document Transformer](https://arxiv.org/html/2407.08330v1)

v1 §3.2/Eq.3、§4/App. A.1/Alg.1：以章节、句子和文档 anchor 构成父子和同层可见性，跨层路径需要堆叠 block。各样本不同 mask，KV 可按层级重排而 Q 保原序，增多可整块跳过的区域。ListOps 与书面长文分别检验归纳偏置和目标任务；固定墙钟的编码器/编码器—解码器预算与旧 baseline 的训练量并不总匹配。归属 `MODEL-LONG-CONTEXT`，不把已知文档树或 kernel 局部比较外推开放请求。

### [Skywork-Math](https://arxiv.org/html/2407.08348v1)

v1 §3、§4.1–4.3/Figs. 5–7/Table 2：三种 7B 底座、SFT 每组 3 epochs，比较合成量与题难度。第一阶段到 2.1M 首先改善简单题；增加约 0.4M 难题后困难桶移动，提示不能只看总量。扩量同时增加训练步数和合成调用，30-gram 去重不排除语义重合，闭源对照评分条件亦不同；不拟合通用 scaling law。归属 `TRAIN-SFT`。

### [AutoBencher](https://arxiv.org/html/2407.08351v1)

v1 §3–6/Tables 1–3：以 salience 筛选 topic，并将与已有 benchmark 排序相关性较低、较难但模型可分辨写进搜索目标；对照不递归读取前轮成绩的搜索和按同题域人工生成。有限生成器、测试模型和已有基准决定 novelty，50 问每主题以及多阶段搜索和判分全付费。它找出新的差异切片，不证明其排名更接近真实普适能力，也不采用领域科学评测结果。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [OrthCR](https://arxiv.org/html/2407.08374v1)

v1 §3.2–3.5、§4/Tables 1–3：Cayley 参数化保变换范数，交替借冻结图像/文本锚支撑 KL 约束，否则正交更新也会丢原 zero-shot；用单独 ablation 检查蒸馏、Cutout 和适配。CLIP 16-shot、base/new 和 ImageNet 域移对照给局部收益，不由范数保存推语义保持或部署低耗。当前版本改称 self-regularization，本日只使用标题、方法和表格都可复核的早期 OrthCR 版本。归属 `MULTIMODAL-REPRESENTATION`。

### [Self-training Language Models for Arithmetic Reasoning](https://arxiv.org/html/2407.08400v1)

v1 §3.1–3.2/Tables 1–2、Limitations/App. A：以最后数值可验的 Ape210K 构造对，离线一轮上平衡过的 SFT 与 DPO/KTO/IPO 的部分收益接近；在线从当前模型取样时，SFT 对外推题出现更明显反退，参数/正则不同的偏好更新相对稳。只比较已挑的离线配置，在线取样作者报告耗时 15–30 天；不是所有 verifier 或在线 SFT 的通则。归属 `TRAIN-DPO` 的更新条件。

### [Parallelizing Autoregressive Generation with Variational State Space Models](https://arxiv.org/html/2407.08415v1)

v1 §3/Eqs. 4–10、§4/App. A：VSSM 用并行采样的逐步噪声驱动因果 latent SSM，再以 SSM decoder 恢复序列；有前缀时单独求条件分支，不同于在每个生成步获得新 token 后才更新下一步。MNIST/CIFAR 序列的受限生成质量与速度对照支持不同因子分解的可行性，不是同一语言模型分布、密集 text sampling 或线上速度证明。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`，保机制示例。

### [Beyond Instruction Following: Evaluating Rule Following of Large Language Models](https://arxiv.org/html/2407.08440v1)

v1 §3、§4.2–4.7/Figs. 3–7：在同题测试规则供给、自然/形式表述及反事实规则，分辨没触发规则与触发后执行错。CoT 文本不保证更准的规则遵循，常识和反事实冲突是明显失败分支；使用给定规则的任务结果不验证从线上政策找对版本。归属 `PLATFORM-EVALUATION-SYSTEM`，不作为约束成立或权限批准。

### [Infinite Motion: Extended Motion Generation via Long Text Instructions](https://arxiv.org/html/2407.08443v1)

v1 §III.B–C、§IV.A–D/Tables II–IV：先以分段文字在 MLD/VAE latent 生成动作短片段，再用独立训练的 timestamp stitcher 只补两侧接缝。相比直接更长生成，改变的是过渡与长文本对齐职责；5/10/15 帧在位置与方差等指标不都同向，短/长 benchmark 的训练分布和支持长度也不同。两阶段训练、两段条件和接缝推理都付费；不从拼接长度推无限一致性、可物理执行或真世界状态。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。较早的项目源码/部署记录已含方案摘要但当时 PDF/arXiv 为空链接，限定本日贡献为首个可复查的完整正文与评价，不把项目介绍另算一次。

### [KVMerger](https://arxiv.org/html/2407.08454v1)

v1 §3、§4/Algs. 1–2、§5/Tables 1–3：以同层/同头相邻 key 相似组成候选，保留近期 token 与高注意力项；对其他组以 attention 选 pivot，以 key 距离给 K/V 加权。Llama2-7B/13B-chat 的 LongBench/ZeroScrolls 在保留 50% 或 35% 条目时有改善，枢轴换错也可比删除更差。合并后改变 softmax 参与项，不因相似便保持注意力精确；计算相似度、缓存布局和真实 decode path 费用须另测。归属 `INFER-KV-CACHE`，仅保留此特定近似。

### [Lynx: An Open Source Hallucination Evaluation Model](https://arxiv.org/html/2407.08488v1)

v1 §3.1–3.3、§4/Table 2：judge 读 question/context/answer 后判是否由输入支持，区别于判断外部真假；以合成负例加人工标注构成 HaluBench，以训练后的 8B/70B 对照通用 judge，模型表现随子集变化。基准构造和训练法为原论文证据，不由厂商榜首结论证明真值；judge 不确定、上下文缺失、投产速度均需另核。归属 `PLATFORM-EVALUATION-SYSTEM`。Patronus 供稿发布时写明模型和数据已可用，时间 2024-07-11 09:00 ET（北京时间 07-11 21:00）；本窗不重记制品发布或营销声明。

### [Emergent Visual-Semantic Hierarchies in Image-Text Representations](https://arxiv.org/html/2407.08521v1)

v1 §4/§6/Tables 1–3：预训练模型上的 radial probe 以外角相对顺序表示上位/下位描述；text-only contrastive 微调使匹配方向更贴近构造的图文层级，并对照 EC 与原始 VLM。评价使用合成 HierarCaps 的层级标签和原有零样本任务；监督定义的语义关系不等模型学到完整本体，也不识别唯一底层表示。归属 `MULTIMODAL-REPRESENTATION`。

### [MELLE: Autoregressive Speech Synthesis without Vector Quantization](https://arxiv.org/html/2407.08551v1)

v1 §3–4/§5、§7：从预测离散 codec index 改为自回归预测连续 mel frames，用变分 latent 采样防止逐帧回归坍为条件均值，以 flux 和 stop loss 约束短时变化和完结；最后仍用 vocoder。LibriSpeech test-clean 未见 speaker 的 continuation/cross-sentence 评价、受限 960h 版本与 VALL-E 类对照需区分训练预算和 WER / speaker similarity / 人评。作者只报英语场景，不从去 VQ 推断语音生成无误差或无需编码器/声码器。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [On the Universal Truthfulness Hyperplane Inside LLMs](https://arxiv.org/html/2407.08582v1)

v1 §2–3/Tables 1–4：收集 17 类任务/49 个数据集，以 logistic regression 和 mass-mean probes 对照 in-domain、cross-task/domain，并拆训练多样性和样本量。单任务最高 in-domain 不能推出 OOD；LLaMA 分组、Mistral-7B 的改变量依读位置与任务而异。标签和错误构造随 task，probe 的可分性不是因果可控，也不是跨模型世界真值超平面。归属 `PLATFORM-EVALUATION-SYSTEM` 的 OOD 诊断。

### [FlashAttention-3](https://arxiv.org/html/2407.08608v1)

v1 §3.1–3.3/Algs. 1–3：先由 producer TMA 供数、consumer 执行 WGMMA；两个 consumer warpgroup 错开使用不同执行单元，一个 warpgroup 内再跨迭代重叠前块的 softmax 和后块独立矩阵乘。在线归一与共享缓冲区就绪依赖没有消失；FP8 还需块定标、incoherent rotation 和满足布局的 V 转置。

§4.1–4.3：H100 80GB SXM5、head dim 64/128、causal/非 causal、FP16 对 FA2，实测提升是 attention kernel 前向，不是解码系统时延。Table 2 去两种流水之一均慢于同时开启；Table 3 在随机加重尾样本上相对 FP64 参考测 RMSE，去 incoherent processing 的 FP8 误差显著回退，不能签数值等价或模型质量。§5 明列 LLM inference 仍需专门优化、原 FP8 benchmark 无相同持久化调度。原 beta [GitHub commit](https://github.com/Dao-AILab/flash-attention/commit/7f67966cc742029c0a93755a20c583667836f9d5) 与 [NVIDIA 联合公告](https://developer.nvidia.com/blog/next-generation-of-flashattention/) 共同证明当天发布，初始可公开的实现不等于论文中全部 FP8 结果。Ch49 已从 IO/布局过渡至 Hopper 的异步执行分工，并约束完整归一及浮点回归；本文细分的重叠实验留在报告，不为加型号和峰值开 Books 新段。

### [β-DPO](https://arxiv.org/html/2407.08639v1)

v1 §4.1–4.2、§5/Tables 1–2：以当前策略相对 reference 的 pair gap 作为数据的信息代理，按 batch 改 β，并采样筛选更接近当前结构的 pairs。Anthropic HH 的 Pythia 多尺度、摘要和 GPT-4 win-rate 对照拆固定 β、动态 β、过滤及联合；结果不证明 beta 本身是线上真实 KL、或选出来的数据可靠无偏。代理随训练移动、有效 batch 和额外的 scorer/reference 成本均不能略掉。归属 `TRAIN-DPO`。

### [Confidence-based Estimators for Predictive Performance in Model Monitoring](https://arxiv.org/html/2407.08649v1)

v1 §4.1–4.3、§5、Fig. 1：若线上正确性在给定 top confidence 下保持校准，逐样本置信均值是预测准确率估计量；还能用其条件 Bernoulli 方差估不确定性。合成受控校准/漂移与实际分类数据对照显示复杂估计器不是总更好；落到目标域 shift 时，原验证集校准不继承，样本依赖和缺标签不能以窄区间化解。归属 `PLATFORM-MONITORING`；需真实标签回填后才核在线质量。

### [Still-Moving](https://arxiv.org/html/2407.08674v1)

v1 §3.1–3.3、§4/Figs. 7–8：直接把个性化 T2I 权重注入 inflated T2V 会丢运动或出现伪影。在重复静态图训练时用 motion adapter 吸收静止约束，以 spatial adapter 对接外来图像表征；推理去掉前者，保留后者并复用原时间通路。人工比较与自动 CLIP 是不同测量；用同一帧循环也可拿高一致性，不能只据此奖励良好运动。适用于其 inflation 主干，适配、合成数据和测试成本仍付费。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [SEED-Story](https://arxiv.org/html/2407.08683v1)

v1 §3.1–3.2、§5/Figs. 3、10/App. A：LLaMA2-7B 预测文字 token 与可解码的连续图像特征，SDXL de-tokenizer 另作适配。图像开始/结束附近的视觉状态加入初始 sink 和滑动窗；高注意力但 value norm 小的标点未保留，说明不能以权重排名单独选 cache。长故事训练/推理的有效长度及风格对照是 StoryStream 的有限样例和 judge，不是长期语义状态或真世界动态。论文与 [作者项目](https://github.com/TencentARC/SEED-Story) 的底座依赖明确，作为 ARC/PCG 的独立 arXiv 家族，既不归字节 Seed，也不恢复 Hunyuan。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Robotic Control via Embodied Chain-of-Thought Reasoning](https://arxiv.org/html/2407.08693v1)

v1 §4–5/Tables 1–2：Bridge V2 上把子任务、物体框、夹爪位姿与运动原语形成合成中间监督，随后读真实相机观察预测动作；相较同底座/同机器人数据的 OpenVLA 和纯语义 CoT，在两种视角和有限 WidowX 任务有收益，也存在单任务反侧。推理可隔五步刷新或异步执行，异步要第二份 policy compute，延用旧文字状态不等环境未变；检测器/教师数据生成的额外费用也在。归属 `MULTIMODAL-EMBODIED-VLA`；自然语言回显不是完备可诊断性或安全控制认证。

### [Mitigating Catastrophic Forgetting in Language Transfer via Model Merging](https://arxiv.org/html/2407.08699v1)

v1 §3–6/App. A：将有效训练数据划成不同分支，从共同起点训练，再把权重更新做周期合并；与标准 CPT/IFT 和近似重放比较保留英文能力、适应德语/保加利亚语。合并可能降低更新范数，但不能把范数当作遗忘指标；源域测集、训练数据口径、模型初始化和额外的分支/合并费用仍应显式报告。归属 `TRAIN-PRETRAINING`，不移植为任意分支融合合同。

### [Flex-TPU](https://arxiv.org/html/2407.08700v1)

v1 §II–III/Tables I–II/Figs. 6–7：把 input/weight/output stationary 选择编码到每层的运行配置与数据传输逻辑，而不是每层固定同一阵列模式。ScaleSim V2 的规模/卷积、FC shape 和设计综合路径下，32×32 相对最佳的静态 OS 平均约 1.09 倍，远小于 headline 的 2.75 倍个案；须乘上不同关键路径时延，算面积/功耗和切换。对 Ch49 的区别是 shape-sensitive 计划能力，并无 LLM 负载或实硅验证。

### [Live2Diff](https://arxiv.org/html/2407.08701v1)

v1 §3.3–3.5/§4/Tables 1–3：先以少量 warmup 帧建立时间参考，之后当前帧不读未来帧；不同扩散步的 KV 各自留下，流水让不同帧在不同去噪阶段一起推进。DAVIS-2017 90 序列、训练长度 16/warmup 8 的对照中，去掉 KV 重算慢、StreamDiffusion 可更快、FreeNoise 某些平滑分更好。需要计 warmup、各阶段驻留和图像条件/深度模型开销，不能由稳态单帧时延推首帧/SLO。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [HiRes-LLaVA](https://arxiv.org/html/2407.08706v1)

v1 §3、§4.2–4.4/EntityGrid-QA：把视觉编码器给出的 tiles 对齐原位，再用局部卷积和采样压缩视觉 token；按 edge/center 的几何对照把拼块破坏和一般能力分开。文档任务以及人工格线是所测场景，模型/图像预算比较不能全归给 sampler，需计重建和高分辨率前处理，不推出任意图像无碎片。归属 `MULTIMODAL-REPRESENTATION`。

### [GTA: A Benchmark for General Tool Agents](https://arxiv.org/html/2407.08713v1)

v1 §3/Tables 2–3、§4/Tables 4–5：229 个良性多模态任务、14 个实例化工具，将最终答案正确与工具、参数、执行返回理解分开，包含实际工具返回条件下的诊断。高成品答复不是执行链无错；ground-truth 工具链和 GPT 判分并非开放任务的全部可行路径，API 基线有限也未检验生产权限和副作用。归属 `AGENT-TOOL-CALLING`，只保良性执行与评测分责。

### [A Taxonomy for Data Contamination in Large Language Models](https://arxiv.org/html/2407.08716v1)

v1 §2–4/Tables 1–2：区分实例级和数据集级、输入和标签的暴露，以基础 checkpoint 与继续预训的控制比较问答/摘要；多种非逐字暴露的测试分也能超过只训练正常子集的 baseline，但不是所有改写或所有数据集都涨。相似度筛查只能提供证据而不是训练成员证明，合成标签质量和续训混比不能外推真实语料。归属 `TRAIN-DATA`，保为防污染的诊断证据。

### [Unifying 3D Representation and Control of Diverse Robots with a Single Camera](https://arxiv.org/html/2407.08722v1)

v1 §2–4、§5.1–5.3：从观测预测 radiance field 与每三维点的 actuator→局部位移 Jacobian，用新观测重复估计和闭环求动作。部署只需一台相机，数据收集用多视角 RGB-D 和随机动作，地点、材质和可观测状态并不免费。示例涵盖不同构型但不能授权迁移到任意接触/遮挡、惯性或语言任务；归属 `MULTIMODAL-EMBODIED-VLA` 的视觉闭环替代机制。

### [MetaUrban](https://arxiv.org/html/2407.08725v1)

v1 §3–5/Table 1/Fig. 7：将路网、静态布置与不同动态参与者独立构造，在 held-out 组合上测 PointNav/SocialNav；PPO 消融增加训练场景种类和改变人/物密度不是同一对照。只验证模拟内的路线/社会避障，场景分布和动力学靠建模，不能将模拟成功率当实地人机安全证据。归属 `MULTIMODAL-EMBODIED-VLA` 的环境与评价接口。

### [MATHCHECK](https://arxiv.org/html/2407.08733v1)

v1 §2–4/Tables 1–4：对同基础题生成规则一致的变体，分别测求解、判断修订、缺失信息等行为和鲁棒性而非单一答题率。GSM、几何图、不同 LLM/MLLM 的对照有些模型对题型切换大幅敏感；与私有 QA 的相关性只验证其抽样同向，不是真实通用数学能力。题目生成与复核的成本和关联样本须留。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [Real-Time Anomaly Detection and Reactive Planning with LLMs](https://arxiv.org/html/2407.08735v1)

v1 §III–V/Tables I–II：在快检测与慢评估之间显式保留回退决策的可行时间，不让生成判断直接驱动控制。用分类、生成、删模块的闭环仿真及有限硬件时序比较，检测器、已有计划和预测时间上界必须同时成立；快层可能错过新异常，慢层也不保证正确分类。一旦观测、预算或保留的候选不成立，就不能由作者的安全表述担保。归属 `MULTIMODAL-EMBODIED-VLA`，只保留防护与执行边界。

### [Video Diffusion Alignment via Reward Gradients](https://arxiv.org/html/2407.08737v1)

v1 §4–5/Figs. 5–7/Tables 1–2：在可微的 RGB reward 上穿过 decoder 和若干去噪步反传，仅更新 LoRA；截断在显存/反传成本与所得梯度之间取舍。相对 DDPO/DPO 的 reward-query 与 GPU-hours 切片可支持局部效率，作者偏好模型、样本、视频主干不同仍需质量回归；人评与训练 reward 不是同一个指标。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`，不能从可微宣称代理有因果真实性。

### [llm.c GPT-2 1.6B reproduction outcome](https://github.com/karpathy/llm.c/discussions/677)

作者首帖 `2024-07-11T16:29:28Z` 为北京时间 07-12；Training、Evals、Args/Memory guide 提供 8×H100 BF16、C/CUDA+cuDNN、ZeRO-1、每步 1,048,576 tokens、长度 1024、32K 步约 33.6B FineWeb-Edu tokens 的实际训练记录和 HellaSwag 曲线。约 24h/$672 为原配置当时作者估算，不能移给其他算力或算入数据和工程费。WebText 未公开，FineWeb validation loss 是分布不匹配对照；HellaSwag 也不验证全能力。未运行等预算 PyTorch 端到端对照，不声称 C 路径普遍更快。归属 `TRAIN-PRETRAINING`，只记录历史可行性。

### [SpikeGPT v5](https://arxiv.org/html/2302.13939v5)

比较 [v4](https://arxiv.org/html/2302.13939v4)：本次新增 §3.7/Table 1 按 AC/MAC、设定 firing rate 核算 token mixer/FFN 的理论算术成本，以及 §4.4/Table 5 对各构件替换的验证。1/0 稀疏只有执行真正跳过工作才省；46M 样本的 firing、旧常数估算、16-bit 与更高精度费用的口径不同，V100 的训练时长与器件运行耗电不是同一实验。未用此代理证明设备整体能耗、内存传输或生成性能。原 v4 的 recurrent/spike 架构不是今天新贡献；归属 `MODEL-LONG-CONTEXT` 的有限低状态网络例。

### [AdaDiff v2](https://arxiv.org/html/2309.17074v2)

比较 [v1](https://arxiv.org/html/2309.17074v1)：原逐去噪步的 uncertainty-aware early exit 不重复；v2 §4.2–4.5/Tables 2、4–6 添加 S-Pruning、从头训浅 U-ViT、静态退出及 DPM solver 的隔离对照。CIFAR-10/CelebA 固定采样器/步数的相近平均深度可比较 FID，但深缩约 60% 后 FID 明显恶化；DPM 的实测行在省深度时可能不及同模型 full，不能与换训练得到的提升混记。用时间步/输入的不确定性分配深度并不平白减少步骤，训练辅助头与阈值评估另付费。归属 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [Understanding Transferable Representation Learning and Zero-shot Transfer in CLIP v2](https://arxiv.org/html/2310.00927v2)

比较 [v1](https://arxiv.org/html/2310.00927v1)：只记 v2 App. A.3 的 Flickr30K/MSCOCO 双向零样本检索和正、负对 regularization 补充实验。不同正则改变 margin 与下游检索，对批内非对角样本不能全当真负例的设计选择有用。它与 §4/§6 假设的一一对应数据及 margin 条件是不同证据层；同一个图像可有不同有效描述，观测到的变化不使所有 CLIP 负样本、视觉分类或真实检索质量可保证。归属 `MULTIMODAL-REPRESENTATION`。

### [A Long Way to Go: Investigating Length Correlations in RLHF v2](https://arxiv.org/html/2310.03716v2)

比较 [v1](https://arxiv.org/html/2310.03716v1)：长度捷径早已报告。本次 v2 §3.2/Table 2 增无 KL 控制、App. C.1–C.3/Tables 7–8 增 DPO 与较大 RM，并给 harmlessness reward 无同方向长度关系的有限反侧。三类帮助性 preference 数据的长度分桶、AlpacaFarm 模拟偏好及小到中尺寸 RM 只支持按 reward population 诊断，不能判定 PPO 或 DPO 必然只学长度、或者 simulated judge 代表真实人群胜率。归属 `TRAIN-RLHF`。

### [Alice in Wonderland v3](https://arxiv.org/html/2406.02061v3)

比较 [v2](https://arxiv.org/html/2406.02061v2)：首个失败例不是新证据。v3 §3.2/Figs. 5–6/App. C.1/C.3–4 将保答案的冗余描述、符号化变量、名字与问法互换作独立控制；固定核心亲属关系仍能改变部分模型处理结果，且同样提示格式在不同模型上不稳定。说明应把等价表述和任务模板从静态 benchmark 分中拆出来；不据单类样题判认知机制、所有模型推理不可行或未来 checkpoint。归属 `PLATFORM-EVALUATION-SYSTEM`。

### [Is It Good Data for Multilingual Instruction Tuning or Just Bad Multilingual Evaluation for Large Language Models? v2](https://arxiv.org/html/2406.12822v2)

比较 [v1](https://arxiv.org/html/2406.12822v1)：v2 §3.4/Fig. 5/Tables 1–2 新增俄语/中文 native 数据经英文双向翻译的控制，尽量保留同域知识同时引入译文痕迹，对照英文直接译入。CMMLU 上往返译优于同译器直接译，TyDi QA 上随 Cohere/Google 有混合结果，往返也未必保真。结合 §3.2 的 judge/任务效应，不能把翻译痕迹充当唯一归因，也不能证明 native 人工数据在所有语言和训练预算都更优。归属 `TRAIN-SFT`。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏判断）：

- FlashAttention-3 的 [作者技术页](https://tridao.me/blog/2024/flash3/) 与 [Together 页面](https://www.together.ai/blog/flashattention-3) 只有当地或时区不明的日期，无法证明与已核本窗公告同一首发时刻，也不能据此推到北京 07-11。只保留可核的 07-12 arXiv 正文、联合公开发布和 beta 出现，不据这两页断言全球最早或无遗漏。若有带时区的历史发布、部署或可界定北京时间公开日的同期官方存档，只重开该家族的最早技术披露。
- [Infinite Motion](https://shuochengzhai.github.io/Infinite-motion.github.io/) 有北京时间 07-11 的项目部署记录和同 SHA 摘要/演示，未能从早期部署状态证实确切开放时点或取得早期完整 PDF；候选只依靠隔天 arXiv v1 的方法及实验。若出现早期公开版完整原稿或带日期的公开归档，只重开项目与正文首公开归属，不用部署时间证明正文更早。
- [Anthropic Research](https://www.anthropic.com/research)、[DeepMind Research](https://deepmind.google/research/)、[Meta Research](https://ai.meta.com/research/)、[智谱 Research](https://www.zhipuai.cn/zh/research)、[字节 Seed bilingual directory](https://seed.bytedance.com/en/public_papers) 与 [MiniMax Blog](https://www.minimax.io/blog) 未恢复能证明旧站完整逐日边界的索引：只依 §2 和发现记录说明已核主题、公开日期与可见目录，不声称未见项目不存在。若取得这些入口在 2024-07-12 北京窗口的历史官方索引/页快照，或新增有日期与身份的具名正文，只重开对应入口及相关条目；不重扫已处理家族或整月。
- 用户暂停的混元整源、不可分材料和指定 OpenReview 条目未查；无正面证据、Books 或覆盖断言。仅用户明确恢复对应范围才重开。

窗外、不阻塞本窗：[Lynx/HaluBench 制品发布](https://www.prnewswire.com/news-releases/patronus-ai-launches-lynx-state-of-the-art-open-source-hallucination-detection-model-302194659.html)为北京时间 07-11，通知相邻日路线定点保留；这里不移动同家族 07-12 论文证据。

## 6. 复核

复核者：主审（非 `jul13` 作者）

结论：通过

核对来源停止范围、全部 53 项的准入/证据/处置与版本链接；报告内 46 个 `New`、6 个 `Replacement` 在原榜对应栏逐项对得上，llm.c 独立查原作者首帖。抽检领域应用、仿真/编译边界和同一工作复发；复看源稿的安全边界、方法反证与版本差，例如 BlindTest 的局部微调对照已在 v1，不因 v2 重新算增量；多语指令稿 v2 只采往返翻译控制，不把已存在的总体相关性当新发现。FA3 报本窗原稿和有时间证据的合发，不将源码提交或页显示的单一日期当全球首发。复核 Q-GaLore INT4 投影、INT8 权重与低幅更新边界，确认 5～6 分按必要证据标准审阅，只针对实际安全或重要修订加深。Ch22、Ch49、Ch51 现有论证覆盖相应长期判断，无书稿改动。

V3、相对引用、变更范围与空白检查通过；没有复现实验或确认所有历史索引完整。
