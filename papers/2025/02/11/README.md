# Daily Research — 2025-02-11

**规范：** V3
**窗口：** 2025-02-10 ～ 2025-02-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:57:45+08:00

## 1. 结论

本窗核入 60 个唯一材料家族：56 个经核落窗的 arXiv 首稿事件、3 个重要修订和 1 个已知家族的重要工件发布。3 项修订、VideoWorld 工件与 Joint MoE Scaling 共 5 项深入审阅，其余 55 项为标准审阅；不把原榜条目数当筛选或候选数。Books 落地 1 处（Ch21），其余按已有论证或仅报告处置。全日终验由非作者完成，外部限制不纳入采用。

最直接的系统判断：减小激活参数、KV 位宽、视觉稀疏度和采样次数，各自改变不同的预算，不能彼此代换为可服务的内存或吞吐。配置选择应另计 KV 和生命周期流量；判“提速”时，应把前向、分类采样、通信各自计费。工件“已开源”也须以当日的代码、配置、权重和依赖实物为准。

## 2. 来源覆盖

入口、限定查询、具体筛选与停止点见[原始发现记录](../_sources/daily-20250211/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[模型发布说明](https://help.openai.com/en/articles/9624314-model-release-notes)与一次限日定向检索；o3-mini 1/31，deep research 原发布 2/2、2/5 更新与 2026/2/10 更新分开，[系统卡](https://cdn.openai.com/deep-research-system-card.pdf) 2/25；巴黎峰会是活动和发布回顾 | 已检查 | 有界切片内无入选事件 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 [Economic Index](https://www.anthropic.com/research/the-anthropic-economic-index) 2/10 首篇；标注 Claude 对话对应职业任务和使用方式，不是模型可靠性或训练有效性试验 | 已检查 | 无；稍后 arXiv 登记不重计 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)、[Google Research](https://research.google/pubs/)和限日域名切片；2/10 [巴黎讲话](https://blog.google/innovation-and-ai/products/sundar-pichai-ai-action-summit/)未新增模型机制；其他独立论文从 arXiv 主题检查 | 受阻 | 缺当窗历史索引；仅用户指定的一个家族不访问、搜索或镜像 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)及 [FAIR 公告](https://ai.meta.com/blog/machine-intelligence-research-new-models)追至 2/10 原榜 #27 Audiobox；[官方论文页](https://ai.meta.com/research/publications/meta-audiobox-aesthetics-unified-automatic-quality-assessment-for-speech-music-and-sound/) 2/7 已给同核心与论文下载入口 | 已检查 | 仅所查历史主题切片；Audiobox 的这次收录不计新贡献 |
| SRC-QWEN | [Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)最早 2/25、第 4 页最新 1/28；[Qwen2.5-VL 仓库限窗](https://github.com/QwenLM/Qwen2.5-VL/commits/main/?since=2025-02-09&until=2025-02-11)查到 VideoMME 两型号无字幕/有字幕顺序更正 | 受阻 | 已核改动含义，缺北京时间 2/10 的同日公开原件，见 §5 |
| SRC-DEEPSEEK | [API Changelog](https://api-docs.deepseek.com/updates/)目标日两邻技术版为 R1 1/20、V3-0324 3/24；[R1](https://github.com/deepseek-ai/DeepSeek-R1/commits/main/?since=2025-02-09&until=2025-02-11)与 [V3](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2025-02-09&until=2025-02-11)具名仓库限窗未见提交，并用一次官方域名查漏 | 已检查 | 无具名额外技术发布，不拿无提交支持全域覆盖 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[发布记录](https://platform.kimi.com/blog/posts/changelog)两侧为 1/13 与 2/17，[k1.5 限窗](https://github.com/MoonshotAI/Kimi-k1.5/commits/?since=2025-02-09&until=2025-02-11)未见提交 | 已检查 | 不把邻窗的功能上线算为本窗 |
| SRC-TENCENT-HUNYUAN | 用户暂停此来源与关联材料，未访问、补检或镜像 | 受阻 | 须用户明确恢复授权；不等于零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)可见首段至 2025 年 12 月；[发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4 限窗](https://github.com/zai-org/GLM-4/commits/?since=2025-02-09&until=2025-02-11)和域名检索作有界替代 | 受阻 | 最近 Research 快照为 2026/06，缺当窗历史目录 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)与目标日域名检索；细查发布原文和 VideoWorld 工件，Goku / FlashVideo 用 arXiv 精确底稿，不重计 | 已检查 | 作者记录支持发布子集，不支持 CALVIN 当日全链可复现 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库限窗](https://github.com/PaddlePaddle/ERNIE/commits/?since=2025-02-09&until=2025-02-11)、官方域名早期训练/推理主题切片；原站最近快照为 2025/06/30 | 受阻 | 缺本窗技术 Blog 原目录/具名早期原件，不用 4.5 材料填窗 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/)、[原项目](https://github.com/XiaomiMiMo/MiMo)与 MiMo-7B [Base](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-Base)/[RL](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) 工件历史在 2025 年 4 月后段 | 不适用 | 当窗尚非 MiMo 研究公开期，不以小米其他业务代替 |
| SRC-MINIMAX | [英语 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)限日切片；[MiniMax-01 1/15 首发](https://www.minimax.io/news/minimax-01-series-2)，[具名限窗变更](https://github.com/MiniMax-AI/MiniMax-01/commit/0633f4eafc7b3cfec2c80d006e75f685a4f34631.patch)只改徽章拼写 | 已检查 | 不扩大为其他产品状态 |
| SRC-ARXIV | [CS 历史原榜](https://web.archive.org/web/20250210163135id_/http://arxiv.org/list/cs/recent?show=2000&skip=0) 481 New/Cross；[本窗 cs.AI/new](https://web.archive.org/web/20250210134606id_/http://www.arxiv.org/list/cs.AI/new) 17 New、139 Cross 去重，87 Replacements 按具体主题/修订信号检查；3 个具名重要修订入选 | 受阻 | 其他重点类别当窗 Replacements 仍缺；已恢复的 New/Cross 与 cs.AI 子集已处置 |
| SRC-OPENREVIEW | 仅触发 Hummingbird / Cached Multi-LoRA 的同核心早稿核对和 PDDL 后期发表；作者链接与论坛/公开附件检查，两个 ICLR 旧根论坛出现验证页 | 受阻 | 两家族缺带旧公开日期的根 note 或同核心旧原件；不扩扫会议，不查暂停家族 |
| 表外：[Hao AI Lab](https://haoailab.com/summary/gamearena/) | GameArena 2/10 示例公告定点去重至 [2412.06394](https://arxiv.org/abs/2412.06394)，原方法早已公开；[维护仓库](https://github.com/lmgame-org/ai-space-escape-roblox)记录 2/26 创建 | 已检查 | 当日页未给新受控评价机制，不倒填后续仓库文件 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [QLIP](https://arxiv.org/html/2502.05178v1) | 2025-02-10 | 在一个 BSQ 图像 tokenizer 上先共同优化语义对齐与重建，再分阶段支付精细重建成本，解耦目标与批量需求；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任) |
| [Joint MoE Scaling Laws](https://arxiv.org/html/2502.05172v1) | 2025-02-10 | 在固定训练 FLOPs、参数上限与加入 MHA KV/推理 tokens 的不同约束下求 MoE 配置；3+2+2=7 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#total--active-parameters-只是约束坐标不是架构答案) |
| [Recurrent-depth Latent Reasoning](https://arxiv.org/html/2502.05171v1) | 2025-02-10 | 在不提交中间文本的情况下让同一模型重复共享深度块；同模型预算变化仍需区分预测质量与累计串行开销；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#parameter-depth-与-execution-depth-可以分离) |
| [WaferLLM](https://arxiv.org/html/2502.04563v1) | 2025-02-10 | 晶圆网格的分布式局部容量、距离及路由资源改变计算布局、归约和 KV 路径；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Fast Video Generation with Sliding Tile Attention](https://arxiv.org/html/2502.04507v1) | 2025-02-10 | 把局部性约束从 per-query 改为同 tile 共享邻域，换取计算块全满或全空；2+2+2=6 | 标准完成 | 仅报告：保留不依赖暂停基座的几何与二维证据，尚不采用选择视频 mask 的经验结论 |
| [KVTuner](https://arxiv.org/html/2502.04420v1) | 2025-02-10 | 离线逐层选 K/V 精度配对并压缩搜索空间，避免在线逐请求决策；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Simple and Provable Scaling Laws for Test-Time Compute v2](https://arxiv.org/html/2411.19477v2) | 2025-02-10 | 重要修订：新增固定配对比较次数的 knockout 定理及 league-style 的相对平均胜分和另一假设；不重复评分 | 深入完成 | 仅报告：保留其成对独立性/候选分布假设下的理论，尚非现实验证器预算承诺 |
| [LV-XAttn v2](https://arxiv.org/html/2502.02406v2) | 2025-02-10 | 重要修订：在线 softmax 行极值的载荷由向量误记纠正为逐 query 标量并修正 Eq. 1；不重复评分 | 深入完成 | 仅报告：[旧报告](../06/README.md)已按行级统计解释，公式版本事实不新写 Books |
| [FlashVideo](https://arxiv.org/html/2502.05179v1) | 2025-02-10 | 将大模型多次采样留在低分辨率，使用小模型和少量步数恢复高分辨率细节；2+2+2=6 | 标准完成 | 仅报告：特定基座和画质协议下的计算分工，不把低分辨率普遍视为保留运动语义 |
| [In-context denoising with one-layer transformers](https://arxiv.org/html/2502.05164v1) | 2025-02-10 | 上下文既是关联记忆也可定义去噪估计，不只返回已见 token；2+1+2=5 | 标准完成 | 仅报告：受控 Bayes/合成模型推导，不改变真实 LLM 学到了何种算法的结论 |
| [DuoGuard](https://arxiv.org/html/2502.05163v1) | 2025-02-10 | 用迭代式数据构造弥补多语言 guardrail 与敏感良性样本的不平衡，分别验误拦和漏拦；2+1+2=5 | 标准完成 | 仅报告：实验语种、标签和评估分布下的防御性证据，不迁移安全承诺 |
| [TokenSwap](https://arxiv.org/html/2502.05159v1) | 2025-02-10 | 主模型不可训练且只可用 token 输出时，用外部轻量模型保护逐字记忆外泄；2+1+2=5 | 标准完成 | 仅报告：局部防泄漏，不是隐私保证或生产过滤阈值 |
| [Mitigating Unintended Memorization with LoRA](https://arxiv.org/html/2502.05087v1) | 2025-02-10 | 对照联邦/集中训练时 full FT 与 LoRA 的意外记忆和下游质量，检验 PEFT 是降低风险而非隐私保证；2+1+2=5 | 标准完成 | 仅报告：数据、攻击面和模型选择绑定的防御性实验 |
| [Paying Attention to Facts](https://arxiv.org/html/2502.05076v1) | 2025-02-10 | 用三元组张量的秩描述事实结构，区分 QK、OV 和非线性选择对容量的作用；2+1+2=5 | 标准完成 | 仅报告：单层与合成库不代表真实知识存储容量或归属 |
| [EcoServe](https://arxiv.org/html/2502.05043v1) | 2025-02-10 | 把主机与加速器制造和运行碳分开，再按在线/离线延迟约束求资源配比；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md) |
| [QuEST](https://arxiv.org/html/2502.05003v1) | 2025-02-10 | 极低位训练分离前向分布匹配和可信梯度估计，与位宽/训练预算共同决策；2+2+2=6 | 标准完成 | 仅报告：受测模型和 token 预算下的低位 recipe，不采用普适位宽或实测服务收益 |
| [CoCoA](https://arxiv.org/html/2502.04964v1) | 2025-02-10 | 以拒答风险口径比较单回答 token 置信度与采样间语义一致性的互补，以及校准与开销；2+1+2=5 | 标准完成 | 仅报告：任务和选择预算限定的 UQ 样例，不等正确率或普适不确定性度量 |
| [Isotropic Model Merging](https://arxiv.org/html/2502.04959v1) | 2025-02-10 | 比较谱平坦化和补充任务子空间，改变只按 update cosine 或保共同主成分的选择；2+1+2=5 | 标准完成 | 仅报告：同基座视觉任务合并，不能改写 LLM checkpoint 或 adapter 合并准则 |
| [Goku](https://arxiv.org/html/2502.04896v1) | 2025-02-10 | 图像视作时间长为 1 的视频，联合 VAE/Flow 主干用按分辨率与持续时间变化的训练组合来承接混合输入；2+2+2=6 | 标准完成 | 仅报告：联合表示与分阶段负载的系统实例，未隔离各基础组件普适收益 |
| [S²-MAD](https://arxiv.org/html/2502.04790v1) | 2025-02-10 | 可在辩论中的局部置信判断和停止策略减少昂贵的全图交换，按正确率和总 tokens 联读；2+1+2=5 | 标准完成 | 仅报告：固定任务和对照协议的多轮拓扑案例，不用少 token 签 SLO |
| [Self-Rationalization in the Wild](https://arxiv.org/html/2502.04797v1) | 2025-02-10 | OOD 测试分开标签判断与人工解释可接受性，避免用 fluency 代可迁移理由；2+1+2=5 | 标准完成 | 仅报告：两种可用性读数不等因果忠实性 |
| [Behavior-Regularized Diffusion Policy Optimization](https://arxiv.org/html/2502.04778v1) | 2025-02-10 | 将离线行为正则 applied 到扩散采样路径，列明以行为范围换可靠性的设计；2+1+2=5 | 标准完成 | 仅报告：有限离线控制任务，不推广真机或用户安全 |
| [Can Diffusion Models Learn Hidden Inter-Feature Rules Behind Images?](https://arxiv.org/html/2502.04725v1) | 2025-02-10 | 在控制已知跨特征规律的合成数据中，外观好不能证明守规则；2+2+2=6 | 标准完成 | 仅报告：规律是受控函数，不能推出所有真实世界视觉规律都学不到 |
| [EigenLoRAx](https://arxiv.org/html/2502.04700v1) | 2025-02-10 | 用既有 LoRA 的共享子空间替部分新 adapter 自由度，同时保留域外自由度；2+1+2=5 | 标准完成 | 仅报告：有适配器库和相关任务的局部参数效率 |
| [Controllable and Constrained Sampling](https://arxiv.org/html/2502.04670v1) | 2025-02-10 | 用同初始噪声邻域到输出位移的关系建议采样控制，与训练额外控制器分开比较；2+1+2=5 | 标准完成 | 仅报告：局部距离、条件和动力系统的近似，不授语义或规则可控 |
| [Unveiling the Mechanisms of Explicit CoT Training](https://arxiv.org/html/2502.04667v1) | 2025-02-10 | 用系统组合分布与 CoT 部件消融，隔离组合迁移而非简单记忆，只支持受测训练路线；2+2+2=6 | 标准完成 | 仅报告：不是所有 CoT 真实因果或跨任务增益 |
| [Extracting and Understanding the Superficial Knowledge in Alignment](https://arxiv.org/html/2502.04602v1) | 2025-02-10 | 以输入对齐和少量校准重新检验 SFT “只是格式”的主张，把浅层输出约定与推理/上下文整合分开；2+1+2=5 | 标准完成 | 仅报告：论文操作化定义与特定底座，不等知识位置定位 |
| [Probing a VLA Model for Symbolic States](https://arxiv.org/html/2502.04558v1) | 2025-02-10 | 以层级 probe 向外部认知架构提供可检查对象/动作候选状态，不把黑箱动作当显式状态；2+1+2=5 | 标准完成 | 仅报告：模拟及 probe 证据不签真实状态或硬可靠合同 |
| [SPRINTER](https://arxiv.org/html/2502.04557v1) | 2025-02-10 | 以侧路 approximate verifier 替一部分 target 调用，明确从 exact sampling 退为近似；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [TruthFlow](https://arxiv.org/html/2502.04556v1) | 2025-02-10 | 学按 query 选择激活修正，不给全体输入固定 intervention 方向；2+1+2=5 | 标准完成 | 仅报告：模型/层/评价绑定的有限干预 |
| [Mechanisms of Projective Composition of Diffusion Models](https://arxiv.org/html/2502.04549v1) | 2025-02-10 | 用目标投影的边际定义组合是否正确，给出条件独立时可组合的条件和反例；2+2+2=6 | 标准完成 | 仅报告：受限分解与有限图像支持，不给任意 pretrained 条件控制保证 |
| [Revisiting Intermediate-Layer Matching in Knowledge Distillation](https://arxiv.org/html/2502.04499v1) | 2025-02-10 | 允许反序/随机层匹配作反事实，比只看最佳有序匹配更能区分额外监督和层语义对应；2+1+2=5 | 标准完成 | 仅报告：架构、任务和配方有限，不把层指标从 KD 工程中删去 |
| [Verifiable Format Control for Large Language Model Generations](https://arxiv.org/html/2502.04498v1) | 2025-02-10 | 用程序验证格式将结构违规与主观正确性分开，作针对性微调及评价；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Active Task Disambiguation with LLMs](https://arxiv.org/html/2502.04485v1) | 2025-02-10 | 不凭措辞先猜澄清问题，先抽样多个可行意图的解再比较问题的可区分性；2+2+2=6 | 标准完成 | 仅报告：额外候选及反馈模型下的信息增益证据，不代真实用户偏好 |
| [Confident or Seek Stronger](https://arxiv.org/html/2502.04428v1) | 2025-02-10 | 检查 SLM 置信路由跨场景的校准迁移，并构造校准集，不把分数直接跨任务复用；2+2+2=6 | 标准完成 | 仅报告：本地与云模型的错误/分流权衡，非真实并发与电量承诺 |
| [CMoE](https://arxiv.org/html/2502.04416v1) | 2025-02-10 | 从已有 dense FFN 统计划分共享与路由专家，用校准构造路由，不从零训练 MoE；2+2+2=6 | 标准完成 | 仅报告：固定模型和校准的转换设计，未取得普遍 wall-clock 结论 |
| [UniCP](https://arxiv.org/html/2502.04393v1) | 2025-02-10 | DiT 跨时间步的近似缓存要和空间压缩的误差共同调整；2+2+2=6 | 标准完成 | 仅报告：模型与质量约束绑定的动态近似案例 |
| [Reusing Embeddings](https://arxiv.org/html/2502.04357v1) | 2025-02-10 | 把冻结表征生成和训练许多奖励模型分开计费，检验 ensemble 是否可复用；2+1+2=5 | 标准完成 | 仅报告：便宜的研究代理不替代学习强奖励表征的模型 |
| [Reviving The Classics: Active Reward Modeling](https://arxiv.org/html/2502.04354v1) | 2025-02-10 | 奖励模型比较样本要兼顾特征覆盖与可辨别难度，不只选最不确定的一对；2+1+2=5 | 标准完成 | 仅报告：成对偏好与 reward 分布受控，不外推标注收益 |
| [Prompt-based Depth Pruning](https://arxiv.org/html/2502.04348v1) | 2025-02-10 | 按 prompt 从有限删层模板选执行深度，暴露静态重要层排序的任务依赖；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md#parameter-depth-与-execution-depth-可以分离) |
| [Masked Diffusion Models and Inaccurate Categorical Sampling v4](https://arxiv.org/html/2409.02908v4) | 2025-02-10 | 重要修订：把 first-hitting sampler 的效率分成模型调用与分类采样，追加几乎不加速的反侧；不重复评分 | 深入完成 | 仅报告：这次新增是速度条件分析，不重写旧版抽样与数值纠错 |
| [Latent Swap Joint Diffusion](https://arxiv.org/html/2502.05130v1) | 2025-02-10 | 重叠 latent 的联合生成不一定适合平均，交换重叠区域以保高频；2+1+2=5 | 标准完成 | 仅报告：有限音频/全景参数下的 overlap 设计 |
| [Adaptive Graph of Thoughts](https://arxiv.org/html/2502.05078v1) | 2025-02-10 | 允许推理 DAG 的节点依证据递归拆解，选择性调度优于对所有子题同等展开的条件；2+1+2=5 | 标准完成 | 仅报告：展开代理及同等调用预算未跨环境验收 |
| [SiriuS](https://arxiv.org/html/2502.04780v1) | 2025-02-10 | 把已验证的多 Agent 成功轨迹与有条件修正的失败轨迹作为专门后训练数据；2+2+2=6 | 标准完成 | 仅报告：可判定任务上的角色学习分支，不授开环自改进保证 |
| [Generating Symbolic World Models via Test-time Scaling](https://arxiv.org/html/2502.04728v1) | 2025-02-10 | 将查证责任由自然语言计划转成 PDDL 状态和转移验证，再按错误反馈更新；2+2+2=6 | 标准完成 | 仅报告：规则环境的整体编解码假设和局部样例 |
| [Mechanistic Understandings of Representation Vulnerabilities in Vision Transformers](https://arxiv.org/html/2502.04679v1) | 2025-02-10 | 用不同层级测量表示损伤与选择性单元防护，不能靠干净准确率替代；2+1+2=5 | 标准完成 | 仅报告：限定为受测 ViT 的防御性证据 |
| [Heterogeneous Swarms](https://arxiv.org/html/2502.04510v1) | 2025-02-10 | 交替选择 LLM 的通信 DAG 角色和 checkpoint 权重，不假定角色权重彼此独立；2+2+2=6 | 标准完成 | 仅报告：有限搜索空间和具体效用函数，不承诺全局最优 |
| [Provable Sample-Efficient Transfer Learning Conditional Diffusion Models](https://arxiv.org/html/2502.04491v1) | 2025-02-10 | 区分任务多样性保证与元学习人口假设，对迁移 score error 给出不同统计边界；2+1+2=5 | 标准完成 | 仅报告：共享表示及误差假设下的理论，不推配方普适 |
| [Understanding and Mitigating Bias Inheritance](https://arxiv.org/html/2502.04419v1) | 2025-02-10 | 把合成端偏差与下游判别/开放生成及迭代频次分别控制，不以数量替人口覆盖；2+2+2=6 | 标准完成 | 仅报告：对被测标签、群体和分布有效的评估建议 |
| [Decoder-Only LLMs are Better Controllers for Diffusion Models](https://arxiv.org/html/2502.04412v1) | 2025-02-10 | 在既有生成器前以 decoder-only 表示和轻量 adapter 承接提示语义，条件生产者和消费者分验；2+2+2=6 | 标准完成 | 仅报告：特定 encoder/adapter 与扩散基座下的结果，标题排序不普适 |
| [Step Back to Leap Forward](https://arxiv.org/html/2502.04404v1) | 2025-02-10 | 训练模型辨认回退位置，测试时付出重算换自我修正，非单纯加长输出；2+2+2=6 | 标准完成 | 仅报告：受测可验证推理任务，不从自评推稳定正确 |
| [Division-of-Thoughts](https://arxiv.org/html/2502.04392v1) | 2025-02-10 | 端上分解请求，只把部分子任务跨边界交给云端，考虑依赖与结果回流；2+2+2=6 | 标准完成 | 仅报告：不把不上传原始请求推广为输入保密 |
| [In Praise of Stubbornness](https://arxiv.org/html/2502.04390v1) | 2025-02-10 | 在相同更新流程分开测试冲突事实与新事实，揭示未修改知识可能回退；2+1+2=5 | 标准完成 | 仅报告：固定编辑环境下的反例，不签已知事实鉴定或安全 |
| [Diversity as a Reward](https://arxiv.org/html/2502.04380v1) | 2025-02-10 | 当数据域标签不可用时，按模型可学和覆盖信号比较选样而非依赖已知域配比；2+2+2=6 | 标准完成 | 仅报告：多领域实验中的选择代理，不把模型奖励当独立数据价值 |
| [An Analysis for Reasoning Bias of Language Models with Small Initialization](https://arxiv.org/html/2502.04375v1) | 2025-02-10 | 对照初始化量级如何移动组合学习与记忆路径的先后，非仅调初始 loss；2+1+2=5 | 标准完成 | 仅报告：受控函数、模型和若干真数据的局部归纳偏置 |
| [On-device Sora](https://arxiv.org/html/2502.04363v1) | 2025-02-10 | 联合减少去噪评估、时域 token 及移动执行驻留，以实机分项考察瓶颈转移；2+2+2=6 | 标准完成 | 仅报告：短样例移动设备配置，不授任意 Sora 系统或实时 |
| [LLMs can be easily Confused by Instructional Distractions](https://arxiv.org/html/2502.04362v1) | 2025-02-10 | 将输入数据与任务指令的界线作为独立评估分母；仅取防御性验证，不转述生成或注入办法；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/html/2502.04352v1) | 2025-02-10 | 区分答案、形式化、可执行性和失败回退，用受控扰动揭示形式系统的错误入口；2+2+2=6 | 标准完成 | 仅报告：只对应所测形式化工具、逻辑任务与模型 |
| [Analysis of Diffusion Models for Manifold Data](https://arxiv.org/html/2502.04339v1) | 2025-02-10 | 用可解流形模型区分反向扩散的模态分化与经验 score 的样本坍塌；2+1+2=5 | 标准完成 | 仅报告：近似高维分布和理想 score，不给实际生成记忆界 |
| [VideoWorld 官方工件发布](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source) | 2025-02-10 | 重要发布，不重计 1/20 论文首发：核对新增模型基础工件、FSQ 与 MAGVIT 的可得性和仍缺项；2+1+2=5 | 深入完成 | 仅报告：工件可复现边界，不改变既有 Ch25 的视觉动力学论证 |

## 4. 证据与知识整合

### [QLIP](https://arxiv.org/html/2502.05178v1)

v1 §4 Eq. 3–5、Table 3、附录 A Table 8：BSQ autoencoder 视觉编码器共享，额外全局 CLS 特征与文本对比；第一阶段保留像素重建、量化和对齐，并用大 batch，第二阶段对齐权重为零、引入感知与对抗重建成本。对齐过重损伤重建，重建过重牺牲零样本语义；短程 ViT-B/16 权衡有初始预训练混杂。§4.1/§5.4 Table 4–5 将离散视觉码与文本码交给同一 AR 主干，但 LLaVA encoder 对比最佳的是倒数第二层连续特征，直接读量化后特征掉分；同报告 UM³ 的图像生成也弱于计算口径接近的 LlamaGen 参照。共享 tokenizer 可行，不代表任何同一层、离散特征或同消费端表现等价。

Ch23 已按内部载荷、训练阶段与实际消费者拆解统一 tokenizer：UniTok 段隔离量化容量，UniLiP 段要求分别回归理解、重建、生成，二维到一维 codec 段解释阶段与重建 consumer 不等价。QLIP 的题内证据补充大 batch 与解码器成本分离的一种实现，未改变现有三步判断或回退条件，保留其精确实验证据而不重复添章。

### [Joint MoE Scaling Laws](https://arxiv.org/html/2502.05172v1)

v1 §3 把 active 参数、训练 tokens 与 expert 数作为相互作用的缩放坐标；§4.2 Eq. 8/Fig. 1 固定约 1.1B 参数与训练 FLOPs，比较 Dense、2/4 experts，后者较低每 token 计算允许用更多训练 tokens，在该组观察到更低验证 loss。§4.3 Eq. 9/Fig. 3 把模型参数加 MHA KV 大小（示例 T=8192 已缓存 tokens），§4.4 Eq. 10 再把生命周期推理 FLOPs 算入（示例 100B tokens）；后两项的最优前沿是模型估算，不是服务实验。§6 限标准同宽 experts、未计分布式实现对墙钟影响；不能用它判断 GQA、其他精度、SLO 或上线规模。[Ch21 实际段落](../../../../books/part-02-model/21-moe.md#total--active-parameters-只是约束坐标不是架构答案)已补清这三个不同约束；写后顺读确认仍保留后节固定参数/FLOPs 后增数据的论证，不重复归因或把拟合最优写为生产性能。

### [Recurrent-depth Latent Reasoning](https://arxiv.org/html/2502.05171v1)

v1 §3.1–3.3：prelude 给出 token 表示，同一 recurrent core 反复更新连续 hidden，coda 才做词表读出；以可变循环深度训练，并截断反向图。因此循环次数改变的是 token 内有效深度和串行前向成本，而非多输出一步显式 CoT。§5/Fig. 7 在一个 3.5B、800B 训练 tokens 的 checkpoint 上，不同任务达到边际饱和的深度不同；Table 4 的 180B 数据对照匹配训练数据与设置，不匹配每 token 实际 FLOPs。材料支持同一模型可调预算，不支持等算力胜过固定深度、可无限提高准确率或更低服务延迟；§6 的自适应停止和 cache 共享是另有条件的实验性方案。

Ch17 的参数深度/执行深度论证已要求分账共享权重与执行深度，并保留激活、KV 与重复前向代价；Ch18 的 latent reasoning 节仅说明其可见性与终止口径。这篇使用变深训练的模型级实证，不另立重复的章节机制。

### [WaferLLM](https://arxiv.org/html/2502.04563v1)

v1 §3.1 将片上分散存储、hop 距离、受限局部存储和网络路由编码为 PLMR 模型；§4–6 为两个阶段选择不同数据布局，KV 通过邻接移动而不是每步长距离拼接，GEMM/GEMV 分别匹配网格并行及归约。§7.1 Table 2 记录 Cerebras 上 Llama3-8B 与 Llama2-13B 的 2048/128、4096/128、2048/2048、4096/4096 形状，§7.2–7.5 区分微基准、移植和 GPU 比较。特定晶圆端实现与基线是系统层局部证据，不把不同软件栈/硬件或单请求吞吐当等资源、等精度、等 SLO 的跨 GPU 结论；服务并发及尾延迟未据此建立量化收益。

Ch49 的晶圆路径已以联合切分、相邻 relay 和带容量的物理路由阐明同一长期约束，明确逻辑环不能替物理 hop 计费；WaferLLM 是在可用实物网格上重划 prefill/decode 和 KV layout 的案例，不替现有布局论点，也不外推到普通 GPU。

### [Fast Video Generation with Sliding Tile Attention](https://arxiv.org/html/2502.04507v1)

v1 §3.1 Fig. 5、Table 1 可单独支持几何机制：把同一个空间—时间 tile 的 query 连续排列并共享完整键 tile 的局部窗口，使块内不再出现逐 query mask 的混合块。不等价于每点独立中心的普通滑窗；同等算术稀疏度也不保证同一吞吐。§4.5/App. D 仅以 FLUX + SDEdit、COCO-2014 抽取的 1,000 条 caption 支撑同一设计可用于 2D 图像超分辨率的作者局部对照；不代视频生成质量或跨模型结果，另一个被暂停的基座工件与相关实测不采用。Ch14 已分开全/空/混合块、mask 表达和可跳块 kernel，保持布局/任务和 dense 回退，未重复加入该局部实证。

### [KVTuner](https://arxiv.org/html/2502.04420v1)

v1 §4.3–4.5 分开 key 对权重与 value 对聚合的误差通路；§5.3 通过层内候选剪枝及层间分组压低离线搜索量，再选定每层 K/V 位宽，不增加在线动态决策。§6.2 Table 5/6 的数学任务以具体模型、量化模式和 few-shot 格式比较，低位有明显模型差异，混合位亦非逐项无损。§6.3 Table 7 则是独立 Llama2-7B、单 L40 48GB、输入 512–8192、输出 128、有优化 KIVI kernel 时的**各模式最大吞吐**；batch 随模式变化，不是同 batch/延迟或本文质量实验同模型工作点。收益是该条件下的容量—质量选项；峰值临时空间、实际延迟、客户并发及 SLO 必须另验。

Ch45 的低位预算论证已把 token/channel/layer 与 K/V 路径分作分配轴，要求把 bit map、校准 population、packed reader 与真实回归一起验收；其离线固定与在线选档仍是不同分支。KVTuner 补充层内剪枝/层间分组的搜索选择和分离的容量/质量比较，不要求改动通用缓存契约。

### [Simple and Provable Scaling Laws for Test-Time Compute v2](https://arxiv.org/html/2411.19477v2)

原榜替换指向 v2。v1 §2/§4.3 已有 knockout，且讨论去除 K 的启发式；这不是 v2 新发现。v2 §2.1 Theorem 2/A.2 才证明在单题独立生成、生成正确的概率为正、任意正确与错误候选的随机对比有固定正优势等条件下，含两次幂个候选的完整淘汰赛固定每对比较次数，增加候选仍可使该理论错误界下降；不是每轮一定选对。新 §3/Theorem 3/A.3 模拟每个候选对来自同提案分布的随机对手的平均比较胜分，要求可生成一类足够强的正确候选，并与错误候选在平均胜分上存在 gap；不是无对手的绝对评分，两个假设不能互相替代。§4.1–4.2 的有限预算实验有平台，不能把可控随机例中的界直接给相关评判、已有偏置或真实 Agent。通用搜索与验证分责已有 [Ch79](../../../../books/part-07-agent/79-planning.md)，这一组概率边界作为理论例证留在日报。

### [LV-XAttn v2](https://arxiv.org/html/2502.02406v2)

本窗官方 replacement 指向 v2，不重报 [2 月 5 日的 v1 事件](../06/README.md)。精确比对 v1/v2 §2.2/§3.1、Alg. 1 与运行时 Eq. 1：传输的 Q、局部 O 每行各有 `d` 个元素，softmax 的最大值 `m` 与指数和 `l` 每行各一个；仅作者式中载荷由 `3·S_Q·d/n + S_Q/n` 改为 `2·S_Q·d/n + 2·S_Q/n`（元素数，不是已测字节），Ring Attention 的大 KV 发送口径不变。此前原报告已用行统计说明合并，且实验章节未给出本次新的硬件、负载或观测；不变更吞吐、完全重叠或实测结论，也不把算术更正外推到任意低精度或拓扑。

### [FlashVideo](https://arxiv.org/html/2502.05179v1)

v1 §3/Fig. 2 是两阶段 DiT：低分辨率阶段付大部分模型容量和去噪次数以形成 prompt 语义与运动，高分辨率阶段以更小模型沿第一阶段输出补细节，并在训练端模拟输入退化。§4.4/Table 1 的 VBench-Long 每 prompt 产生五个视频，原生 8 fps 和插帧后 24 fps 分开报告，帧率本身会改变评分；§4.5 比较同样从 Stage I 输出开始的其他增强器，不能把全组合的跨模型测量只归因给步数。§5.5/§6.2 支持调整第二阶段资源的局部收益边界，不授任意长视频、同成本同画质或部署吞吐。

### [In-context denoising with one-layer transformers](https://arxiv.org/html/2502.05164v1)

v1 §2.2–3.4 给定洁净上下文和带噪 query，分别构造线性流形、非线性流形和高斯混合的后验参照；在部分模型和充分上下文条件下，单层注意力逼近或达到对应 Bayes 估计。§4 把从当前 noisy query 出发的一步状态更新关联到上下文定义的联想能量，而不是必须逐个匹配洁净记忆。有限上下文、子空间维数变化和带宽调节条件决定近似何时有效；不能由该构造推断深层 LLM 运行相同能量算法。

### [DuoGuard](https://arxiv.org/html/2502.05163v1)

v1 §4–5/Table 1–2 关注多语种 guardrail 的训练样本与分类器错误，报告英语、法语、西语、德语及多组安全评价的 F1，并用同一数据更换小基座验证。比较的是作者标签、语种和测试分布上的分类 trade-off；有限跨基座和人群不授未测语种、策略冲突、部署安全或零误拦。本次只取防御性质量与数据覆盖判断，不采用生成或攻击复现细节。

### [TokenSwap](https://arxiv.org/html/2502.05159v1)

v1 §4.1–4.3 将需要调整的输出限于小模型与高容量主模型都强烈支持的 token 区域，代价是多一条模型读出路径；目的为减少逐字复现，不是删除训练数据。§5.1/Table 1–2 的一支对照故意加强特定 Llama-3.2-3B 训练样本记忆，§5.2 检查既有保留语料，重复与验证交叉熵分别对照。选择性替换会改变输出；没有测试通用防提取、任意温度、真实延迟或合规保证。本次仅保留防御性边界。

### [Mitigating Unintended Memorization with LoRA](https://arxiv.org/html/2502.05087v1)

v1 §4.1/§4.3–4.5 在对应模型分别核小 rank 更新与全参更新的任务表现和可抽取记忆代理，将集中与联邦配置区分。受测 LoRA 的质量相近且意外记忆信号下降；它没有隔离 rank、训练自由度或超参所有混杂，也不提供 DP / 泄漏上界。对模型、更新策略、威胁模型和未测人口不得外推；不采用提取测试的操作细节。

### [Paying Attention to Facts](https://arxiv.org/html/2502.05076v1)

v1 §2/§3.1–3.2 定义数据库和 attention 表达的三阶张量及相应 rank；QK/OV 的线性秩界遇到逐行 argmax/softmax 后不再是相同的秩约束。§4–5 以单层模型和随机关系数据库观察 rank 与记忆关联，保留参数、head 维度和所用表示结构限制；不是多层 Transformer 的事实计数器或知识纠错证明。

### [EcoServe](https://arxiv.org/html/2502.05043v1)

v1 §III–IV 把电力碳强度、主机和加速器的隐含碳按使用寿命和任务摊销，允许离线 CPU 复用、在线 GPU 按负载选型、主机和加速器错开更换；不是只压一次 GPU 功耗。§VI/Fig. 13 用两类云服务 trace 与配置模型比较性能优先、能耗、成本优化；TTFT 与吞吐分别讨论，碳分摊、地点、寿命与负载混合改变排序。数据来自作者 trace/建模，不是跨站部署、固定 SLO 或此处独立复跑；Ch70 已用相同功能单位和寿命分摊明确比较取舍。

### [QuEST](https://arxiv.org/html/2502.05003v1)

v1 §3.1–3.2 以归一化/旋转后的拟合网格控制量化误差，再门控不可信的 STE 梯度；低位训练稳定性是优化问题，低位推理则另依赖可用 kernel。§4.2–4.4/Fig. 3 和缩放拟合将 30M 起点的 LSQ/PACT 对照与更大模型的位宽/预算前沿分开，1-bit 稳定不等同 BF16 质量。§5/Fig. 6 的单 RTX 4090 计时仅为 INT4 对 BF16 逐层执行（含转换），不能继承为 1-bit 或端到端吞吐。

### [CoCoA](https://arxiv.org/html/2502.04964v1)

v1 §§2–4 以要提交的候选为锚，把 token 概率与多样本间的语义相似性纳入同一拒答排序，比较单回答置信度、纯一致性和组合。§4 的 prediction-rejection 曲线比较不同拒绝率下保留样本质量，不是同覆盖率所有模型上正确性无条件提高；多样本解码和语义判断都付费，挑中可错候选或同源样本一致也不等证据可靠。

### [Isotropic Model Merging](https://arxiv.org/html/2502.04959v1)

v1 §3.2–4 观察 update cosine 不充分，用奇异子空间的对齐拆查合并损失；Iso-C 平坦化共享谱，Iso-CTS 再加任务特定方向。§5/Table 1 在同基座视觉任务的 8/14/20 模型合并比较 task arithmetic 与相关合并基线，较多任务增加共享空间拥挤，追加方向比只平坦化更有帮助；8 个任务下近似。SVD、保留 rank、所选任务和通用能力都是独立预算，不从样本内子空间相关性替代文本或硬件验证。

### [Goku](https://arxiv.org/html/2502.04896v1)

v1 §2.1–2.4 将静态图像作为时间长度为 1 的输入，以 3D 联合 VAE 形成同接口 latent，再经同一 flow Transformer 学图像与视频目标；混合 batch、训练分辨率阶段和 I2V 条件不是同一个变量。§3 的模型并行、选择性重算和续训提高执行可行性，不是质量因果对照。§5 分开 GenEval/DPG 图像评估和 VBench 视频；不能按跨模型排行榜将收益只归于 flow 或把闭源不同协议当等预算，数据清洗、训练负载及参数共同影响结果。

### [S²-MAD](https://arxiv.org/html/2502.04790v1)

v1 §3.1–3.3 使用选择性稀疏通信和中间决策，而不是所有 agent 每轮向所有人交换；token 复杂度按消息、参与者与停止判据变化。§4/Table 1 对 CoT、self-consistency、MAD 等比较正确率与总 tokens，含 GPT-3.5-turbo-0125 的 GSM8K、MATH、MMLU、GPQA、Arithmetic 等作者运行；稀疏依赖可以更省相对基线，但单链仍最省，较早停止也可能错过未发声的证据。未固定硬件、serving batch/并发、实际交易费用或尾延迟，不能以 token 总数签性能。

### [Self-Rationalization in the Wild](https://arxiv.org/html/2502.04797v1)

v1 §§3–6 在固定合成方式外分开训练数据、few-shot 选择与 OOD 任务，测试不同大小底座的标签 F1 与 explanation acceptability；人工评价覆盖 13 个所测集合而非全部 19 个 OOD 集，§5.3 的解释组合表按 gold label 计算，不能当自由生成标签和理由都正确。相关性不证明理由决定标签，额外解释及标注也有费用。

### [Behavior-Regularized Diffusion Policy Optimization](https://arxiv.org/html/2502.04778v1)

v1 §§3–5 将基线行为与候选策略的 KL 约束放到含去噪中间步骤的联合轨迹；可处理隐式动作分布，却不等于用同一数值精确计算边缘动作 KL。2D 合成与 D4RL 对照测有限任务回报和约束参数敏感度；多个采样步、离线数据覆盖与行为模型误差仍付费。不能把 benchmark 回报推广到未观测动作或真实控制安全。

### [Can Diffusion Models Learn Hidden Inter-Feature Rules Behind Images?](https://arxiv.org/html/2502.04725v1)

v1 §3 用已知图像特征关系的合成任务比规则遵守与生成外观；§4 的 multi-patch/DDPM 模型分析给定分布和容量条件下的规则误差，§5 的额外引导能缓解而依赖可用规律信号。生成视觉质量与规则一致是不同 evaluator；并非“扩散无法学因果”，加规则引导也未证明一般真实物理。

### [EigenLoRAx](https://arxiv.org/html/2502.04700v1)

v1 §3.2 用多个同基座 adapter 抽出主要子空间，对新任务学小维系数，需要时保留补充正交基；无需从零学全部形状并不意味着新的任务一定落在旧基。§4/Tables 1–2 比普通 LoRA 的视觉分类、GLUE 和配置，Fig. 3 另比较 loss 收敛；跨域时额外 basis、制备旧 adapter 与选择 rank 都有开销。可训练参数和所测收敛不自动等 runtime FLOPs 或服务吞吐。

### [Controllable and Constrained Sampling](https://arxiv.org/html/2502.04670v1)

v1 §3–4 将初始噪声局部扰动到 ODE/离散采样输出的距离变化用作调节量，依赖采样路径和局部稳定意义；不是线性分解了图像语义。§5 的均值/MSE、感知质量及编辑设置分开，中心、距离预算、模型条件不同会改变能否同时满足；约束代理的数值偏差和为搜索/插值支付的采样开销须分账。

### [Unveiling the Mechanisms of Explicit CoT Training](https://arxiv.org/html/2502.04667v1)

v1 §4.1–4.4 的组合泛化以训练未见组合和多 hop 为单位，比较有无 CoT 与不同组件、再在 §5 的小受控模型分析更新阶段。显式步骤是额外监督，不能据这些对照把其表述认作实际内部路径；技能组合、训练支持和更长输出的推理成本需分开，逐题或其他域的作者结果不等普适。

### [Extracting and Understanding the Superficial Knowledge in Alignment](https://arxiv.org/html/2502.04602v1)

v1 §3/§4 以可通过输入表示/提示代偿的浅层协议作为操作化，同基本模型对照 SFT 后若干可达能力；结论是在所测对齐中浅层成分相当多但不足以解释推理和 contextual integration。输入适配改变 prompt 支持和推理预算，不能由行为相同反推内部权重未变，亦不签仅 instruction-format 的整个分布。

### [Probing a VLA Model for Symbolic States](https://arxiv.org/html/2502.04558v1)

v1 §§3–5 在模拟 pick-and-place 中从 OpenVLA Llama 2 7B 的 33 个层表示各训对象状态/动作状态 probe，把坐标和关系候选交给符号执行系统。被 probe 读出与行动因果、归一检测器校准以及真实成功是不同证据；多层存取、外部标注和执行恢复仍付费。有限受控模拟不能代物理感测、权限或 action safety。

### [SPRINTER](https://arxiv.org/html/2502.04557v1)

v1 §3 分开小 drafter、训练出的廉价 verifier 和 target 批量校验；替换部分提交判定后不保证 target 的同分布，不能归 exact speculation。§4 在 Wiki-summary 与 LM1B 比近似方案、标准 SD 和相应模型配对，有局部生成质量退步；额外 verifier、错接纳及较少 target 调用需要一同计费。Ch48 已区分 exact verifying、减少验证与质量近似，不能用论文小样本替目标任务的退化和完整延迟验收。

### [TruthFlow](https://arxiv.org/html/2502.04556v1)

v1 §3–5 先选受调的激活子空间，再从当前 query 产生流式变换方向，以固定向量和相关干预作为参照。TruthfulQA Table 1 的开放答案有 GPT-4/BLEURT evaluator，多选与 informative score 不同；改善评分不认证真实事实，模型、层、截取奇异方向及额外 flow 开销不可省略。跨模型/任务迁移仍实验性。

### [Mechanisms of Projective Composition of Diffusion Models](https://arxiv.org/html/2502.04549v1)

v1 §§3–5 把简单密度乘积与保所需投影边际区分；把指定投影/条件结构写入 composition 定义后，才可对满足分解假设的分布构造组合，非任意条件去噪场可相加。§5–7 的 CLEVR/分解与长度泛化结果显示限制来自模型近似与 conditioner，不能用受控投影交换替任何布局、冲突对象或真实图像物理。

### [Revisiting Intermediate-Layer Matching in Knowledge Distillation](https://arxiv.org/html/2502.04499v1)

v1 §§3–4/Table 1 将 student 相同训练骨架下的真实对齐、反序和随机策略并列，某些设置结果差异有限，有中间层辅助损失不蕴含必须精细配对层语义。不同 teacher/student 和任务、蒸馏目标/权重、loss 工程依然付费；不能由当前受测 NLP 设置否证结构不匹配或训练较困难场景。

### [Verifiable Format Control for Large Language Model Generations](https://arxiv.org/html/2502.04498v1)

v1 §§3–5 比 7B 模型微调前后和 LLM vs Python judge，在规则明确的测试上程序能逐条裁决结构，而不是让模型主观打分等价于解析。生成的 format 样本、开放任务的语义、脚本未定义的边界均另验，验证率不是生产提交正确性。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已分可机器判、rubric 和抽样人核，不重复该任务实现。

### [Active Task Disambiguation with LLMs](https://arxiv.org/html/2502.04485v1)

v1 §§2–4 对未指定需求，先抽样可能解，再从这些解预测回答的区分程度并选择问题。对照 20 Questions 和由单测表述的代码需求，排序质量取决于解的覆盖以及响应模型；数量增大会增加采样、评分与来回请求，有限模拟不代表实际人愿答、所有候选穷尽或生成代码安全。

### [Confident or Seek Stronger](https://arxiv.org/html/2502.04428v1)

v1 §§3–4 对比以 SLM 的多种不确定性指标与外部更强模型进行拒答/路由，并测试使用不同校准数据时跨任务的工作点。目标质量与请求交给更大模型的比例是共同指标；校准数据不能替实际场景，采样 UQ、网络传输和模型各自的运行代价要算，不能由分流比例推出端上电量或服务收益。

### [CMoE](https://arxiv.org/html/2502.04416v1)

v1 §IV 以激活统计划出总常驻共享组，再聚类其余 FFN 神经元，基准路由从代表单元统计构造；可选轻量适配是另一组实验。§V 对照随机拆分的 LLaMA-MoE 与语言建模/推理工作点，激活减少并不能证明同质量、同内核吞吐。真正部署另需确认专家驻留、路由和通信，并区分校准、训练及 serving 的成本。

### [UniCP](https://arxiv.org/html/2502.04393v1)

v1 §III 将跨步引用窗口、误差代理以及空间主成分切片作为耦合控制，避免只固定复用次数而在误差尖峰时继续用旧量。§IV/Table I 对不同视频 DiT、若干阈值、MACs、用时、VBench 和相似分数分别比较，减少算术不等同比低延迟或保持运动。质量—成本还依赖分辨率、模型、去噪步数、整个执行网格，不将不同模型的点合并。

### [Reusing Embeddings](https://arxiv.org/html/2502.04357v1)

v1 §§2–4 用冻结 embedding 配轻量 reward 回归器反复重训，复核既有 ensemble 缓和 reward overoptimization 的现象；Fig. 4 是在这份表示/任务上的许多配置，而非许多独立底座。可消除每个实验重算整 LM 的训练依赖，但产生、存储表示仍需要资源；embedding 未覆盖的信息、转域偏好与真实目标保真不能由可跑 cheap sweep 推断。

### [Reviving The Classics: Active Reward Modeling](https://arxiv.org/html/2502.04354v1)

v1 §§2–3 将 Bradley–Terry 对比的局部梯度信息和查询分布联合考察，较好的对不仅覆盖空间，还需要 reward 差适中。§4 先用已知二维奖励函数检验采样差别，§5 再用 LLM 数据/不同标注 batch 对照；候选抽取、初始 reward、未知特征及因果顺序是前提，不承诺对任何人类标注 population 的固定节省。

### [Prompt-based Depth Pruning](https://arxiv.org/html/2502.04348v1)

v1 §3/§5 根据任务构造有限候选删层集合并学习 prompt router，后续生成沿选定子图执行，不是每 token 任意跳层。§6–7 将主任务、附加 LoRA、复杂任务与 wall-clock 分开；标注选模板及候选构造前置收费，跨任务路径错误可损害质量，批内不同路径会改变调度。Ch17 已分参数深度、执行深度与路由/KV 状态，具体路由模板留报道。

### [Masked Diffusion Models and Inaccurate Categorical Sampling v4](https://arxiv.org/html/2409.02908v4)

[v3](https://arxiv.org/html/2409.02908v3) §4–6 已有 first-hitting sampler、数值精度令多样性失真的纠错和效率观察，不作本窗新发现。v4 改了 §6.1 速度限制和 App. J.3 的成本比：网络前向次数、位置及词表上的 categorical 抽样数分别乘各自费用，因此同 NFE 只粗略对应前向量，不等总时间或严格同质量。较大模型或小词表使前向占优，新增 DiffSound 工作点是根据该成本模型估算的弱加速反侧，不是新的通用实测。保留分母与原耦合边界，不用最高工作点给容量或延迟签字。

### [Latent Swap Joint Diffusion](https://arxiv.org/html/2502.05130v1)

v1 §2.1–2.3 先分析重叠窗口平均会抑制 Mel latent 高频，再提出将边界 latent 在相邻轨迹间交换以维持一致，不将不同局部估计一律求均值。§3 与 §5 的长音频和全景对照使用不同管线，边界连续和全局语义仍分开测；交叠宽度、轨迹调度和额外窗口费用限制迁移，不能由短分段改进推任意长序列。

### [Adaptive Graph of Thoughts](https://arxiv.org/html/2502.05078v1)

v1 §§2–4 把节点是否继续拆和怎样回填其依赖做成动态图执行；允许完成容易子题而把更多调用留给未解分支。§5 对现有 CoT/图式参照做 reasoning 与多跳 retrieval，后者的 exact match/F1 和 LLM 辅评口径分开。展开决策需为每个小问题付分类、状态与并行的成本，同源判断易共错，也未在同固定时间/调用预算下认证所有任务收益。

### [SiriuS](https://arxiv.org/html/2502.04780v1)

v1 §§2.2–4 在角色化多 Agent 对话中，以评价通过的轨迹产生经验池，失败轨迹只能在获得纠正后作为候选训练数据；训练使用外部选择和微调，不是运行时自发变强。问题求解、actor–critic 和竞争设置各有不同评价；作者使用 GPT-3.5-turbo-0125 与 GPT-4o-mini-2024-07-18 的固定温度对照。样本合成、复核和可访问微调 API 均收费，任务反馈不可信时仍保人工/外部评估，不从少数成功轨迹认证泛化。

### [Generating Symbolic World Models via Test-time Scaling](https://arxiv.org/html/2502.04728v1)

v1 §3.1–3.3 先从采样的候选中选 PDDL 环境，按可检查实例的误差迭代文字反馈，而非让 LLM 直接作为状态转移真值。§4/Table 2 分独立的自然语言给域、从问题恢复域任务，比较最佳候选搜索和同搜索起点加反馈；§4.6 的外部 planner 只有在已用对的域定义时提供规划语义。BoN 和附加反馈不是同一预算；合成域与有限例子成立不证规则完整、现实可控或规划最优。

### [Mechanistic Understandings of Representation Vulnerabilities in Vision Transformers](https://arxiv.org/html/2502.04679v1)

v1 §§III–V 记录部分 ViT 的受扰表示偏差沿深度变化，再以有限的单元选择策略减少响应，§V-B–E 分别看鲁棒性、选择参数和迁移对照。此处只采用“中间层和干净准确率必须同时验”的防御性结果，不复述攻击或规避细节。试验架构和评价设置不等所有视觉底座、部署数据或任意故障鲁棒。

### [Heterogeneous Swarms](https://arxiv.org/html/2502.04510v1)

v1 §3 将 DAG 结构和节点 checkpoint 组合分两个交替搜索步骤，模型角色不是事先由一种模板指定。§§4–6 在给定专家池和任务效用比较单模型、组合和搜索对照；发现的结构依赖候选、反复评分与目标选择，不能归因所有收益到某条边。权重兼容、显存、全部搜索预算与最终调用分别付费，局部优化不支持通用协作或线上自动修改策略。

### [Provable Sample-Efficient Transfer Learning Conditional Diffusion Models](https://arxiv.org/html/2502.04491v1)

v1 §§2–4 在共享表示、分布及正则条件下对目标 score matching 风险分解；使用显式任务多样性时可转移不同样本界，无该条件时转用元任务抽样假设，不是无条件保证。由 score 误差到最终分布还受网络逼近和额外条件约束；§6 示例不能为真实机器人环境、任意数据异质性或所有采样器授权。

### [Understanding and Mitigating Bias Inheritance](https://arxiv.org/html/2502.04419v1)

v1 §§3–6 对合成数据的维度与生成轮次做有限对照，再比较下游分类和开放生成表现；两类 evaluator 的错误和标签基线不同。不应只提高合成量，也不能用去偏流程后的同源输出认证真实群体正确性。基座、采样、数据人口及目标限制变化后需独立评价；结果不构成人群安全保证。

### [Decoder-Only LLMs are Better Controllers for Diffusion Models](https://arxiv.org/html/2502.04412v1)

v1 §3–4 从 decoder-only 的指定隐藏状态提取文本条件，通过 LLMDiff adapter 对接已有文本到图像扩散模型，与常规 encoder-side 条件区分。§5 按模型和规模比较 generation/语义对齐与 reasoning 信号；模型规模、适配数据与条件 consumer 均影响结果，标题不证明任何 decoder-only 底座都更优；探针和图像评价不证明生成器实际忠实使用推理。

### [Step Back to Leap Forward](https://arxiv.org/html/2502.04404v1)

v1 §4 的训练样例指定何时何处回退，部署按可生成的回退信号恢复较早推理分支，§5 将基础推理、训练后和开搜索的样例分别比较。已消费的 token、模型反复前向和失败搜索都要计费，可靠性受回退位置标签和最终评价制约；复写推理文本不是撤销外部 action，也不自动优于同资源的多采样。

### [Division-of-Thoughts](https://arxiv.org/html/2502.04392v1)

v1 §§3–5 用端侧 SLM 分解、依赖图安排子工作，将部分工作给较强的云端模型；另一种端侧/全云策略是成本和质量参照。原请求不出端并不排除分解任务及回填状态泄漏内容；训练分配器、联网延迟、各模型和最终合并算真实总成本。作者评价给受测题、模型和费用口径上的折中，不支持把换端 SLO 当通用隐私属性。

### [In Praise of Stubbornness](https://arxiv.org/html/2502.04390v1)

v1 §§2–3 对比向既有模型写入新的与矛盾的题内事实，另外检查未定向改动的问题；报告冲突类编辑的干扰更大，并用历史激活/梯度选择受限的写入集合。是否属于旧知识的权威判断不能取自模型置信度，实验中的事实约束及有限编辑不外推至实时知识治理。回归必须覆盖目标与非目标题、次数和跨上下文；额外状态及选择仍需付费。

### [Diversity as a Reward](https://arxiv.org/html/2502.04380v1)

v1 §3 对比域间/域内多样性与任务，§4 指出未知域使直接按比例优化不封闭，§5 用模型感知的数据选择和 self-reward 作为近似。模型评分会继承模型盲区，数据筛选、产生 reward 及额外训练预算不等普通随机选样；局部综合评分无法替各领域质量与独立评价。

### [An Analysis for Reasoning Bias of Language Models with Small Initialization](https://arxiv.org/html/2502.04375v1)

v1 §3–4 在 composite anchors 控制“可记住样本”与“需组合的新样本”，比较初始化尺度与训练轨迹，用嵌入加 MLP 的简化设置分析动力学，另用实际语言任务关联。尺度会改变训练起点及收敛速率；受控 toy model 的函数分工和实测相关不是对任意深宽/优化器设定的证明。

### [On-device Sora](https://arxiv.org/html/2502.04363v1)

v1 §§3–7/Table 1、latency ablation 在 iPhone 15 Pro 测 Open-Sora 部件，减少去噪函数次数并合并邻近时域 token，再处分时内存与复用。STDiT 的缩短和含 T5/VAE 的总耗时分别报告，短 clip 质量及较少计算不能授手机实时、其他系统或任何视频内容质量；模型载入、热和电量仍需更多实机数据。

### [LLMs can be easily Confused by Instructional Distractions](https://arxiv.org/html/2502.04362v1)

v1 §§3–5 的 DIM-Bench 区分“系统本应执行的主任务”和“输入数据内的指令式文本”，对照多个模型、长度及评分口径，说明保持任务合规与处理内容要分别验收。应用上仍需隔离执行权限与不可信数据、在有副作用处独立确认。只采用防御性判断，不提供复现文本、构造策略或规避流程；Ch72 已有数据不授指令权限和受限工具边界。

### [Investigating the Robustness of Deductive Reasoning with Large Language Models](https://arxiv.org/html/2502.04352v1)

v1 §§3–6 把自然演绎、自动形式化的 syntax 和执行失败的回退作为独立评估轴，比较改变前提、加入无关条件时结论能否保持逻辑一致。solver 只保证对其收到的表示求值，不能修复自然语言到形式化的丢失；修复语法、额外 solver 和检测耗时须算入。结论局限于对应的基准、模型和二分类答案。

### [Analysis of Diffusion Models for Manifold Data](https://arxiv.org/html/2502.04339v1)

v1 §§II–IV 将数据放在可解析流形，以两个高斯模态及经验 score 推导反向过程的分化和坍塌时刻。早段可近似真实 score，近数据分布后经验 score 依赖有限样本；两种估计的尺度不是任意真实扩散系统的噪声步长阈值。假设、指数级样本/维数关系和选定流形是结论必要条件，不声称已测大模型记忆。

### [VideoWorld 官方工件发布](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source)

原论文 [2501.09781v1](https://arxiv.org/abs/2501.09781v1) 已在北京时间 1/20 首公开，同核心不重计。此次 Seed 2/10 公告称代码和模型已开源，但公开 [Issue #1](https://github.com/ByteDance-Seed/VideoWorld/issues/1) 于 `08:04:36Z` 报训练脚本和初始化权重缺失，[同日作者答复](https://github.com/ByteDance-Seed/VideoWorld/issues/1#issuecomment-2647784296) `12:01:10Z` 说明待补。相对 [1/21 Go 工件快照](https://huggingface.co/api/models/maverickrzw/VideoWorld-GoBattle/revision/f5b8920326e8906cd4d0dbea6a56a14ad66f88e3)，[2/10 14:46:10Z 精确文件清单](https://huggingface.co/api/models/maverickrzw/VideoWorld-GoBattle/revision/36e8082c8c67421c9f7b16c419ff3a95f753ea1c)新增 Intern 模型、Go/CALVIN 的 FSQ 和 MAGVIT 初始化，并沿用 Go 权重；同时有 [CALVIN 配置](https://github.com/ByteDance-Seed/VideoWorld/commit/a1b6972bdbfd20a61c2c4f4a96d076b69be46a3d.patch)的同日源码变更。到 2/14 的 [tokenizer 工件](https://huggingface.co/api/models/maverickrzw/VideoWorld-GoBattle/revision/b46bec6d71130407eadf8031db2f70ba69fe7d67)及 [CALVIN policy checkpoint](https://huggingface.co/api/models/maverickrzw/VideoWorld-GoBattle/revision/dd32db3670915366a312b2e1e4d319280ba85c8c)才首次出现在这份作者仓版本序列。结论只针对这份发布可复查的工件面：增加了可核查材料，但不是 CALVIN 完整依赖、训练或控制闭环已复现。未下载运行权重，不从公告、文件名和作者配置推算训练成本或质量。

## 5. 缺口与下一步

- 以下是本窗终态保留项，不用于正面证据、Books、性能/安全保证或无遗漏断言；只在取得相应原件或授权时定点重开。
- 授权隔离：用户暂停的腾讯混元及关联材料、Google/OpenReview 单一具名家族不作为候选、Books、性能或覆盖证明，不访问、不补查。原榜 #3 Long-VITA 归入关联边界隔离，不对其技术结论或关联关系下判断。
- 历史目录：arXiv 已恢复 CS New/Cross 及 cs.AI Replacements；其他核心类别需带本批页头的目标主题 Replacement 原榜或指向具体修订的同期官网公告。Z.ai、Google 与 ERNIE 需要相关日期筛选的官方目录/快照或可复查当窗项目公开物，不重扫其他日期。查到的子集不冒充其他目录。
- Qwen2.5-VL 重要纠错：[精确补丁](https://github.com/QwenLM/Qwen3-VL/commit/f0af2996e843cf46aa5f778c38d6694500c2ca81.patch)记录 `2025-02-10 14:03:57+08:00` 的提交，交换 3B/7B VideoMME 的配对值；[后来的技术报告 v1 Table 5](https://arxiv.org/html/2502.13923v1)明确 `w/o sub.` 与 `w/ sub.`，支持纠错含义，不能证明 README 修订的当日公开。恢复同日官方更新说明、带该版的公开快照或服务器 push 记录时，只重开这项。
- ICLR 早稿：[Hummingbird 2502.05153](https://arxiv.org/abs/2502.05153)及 [Cached Multi-LoRA 2502.04923](https://arxiv.org/abs/2502.04923) 的版本身份已核，作者指向同核心会议家族但两个原论坛未取到原日期。需带公开时间和当时正文的对应 OpenReview 根 note、文件存档或独立作者发布；不把接受、提交或当前全文当首公开日期。

## 6. 复核

复核者：主会话（非本报告作者）；`feb11_author` 为 Ch21 的非写入复核者

结论：通过

独立核对 14 个每日来源的实际检查边界，以及 OpenReview 与 VideoWorld 的具名查证；59 个 arXiv 身份与 CS New/Cross 和 cs.AI Replacements 原榜相符，另核 VideoWorld 版本文件清单和同日 issue。逐项复核 60 个家族的准入、证据、日期与处置；定点复查三条修订及 Qwen 纠错日期，对明确排除的领域应用、暂缓科学主题、窄语种任务和防御边界分层抽检，不把抽检视作宽榜全量审阅。Ch21 已写入共同参数预算下的 KV/生命周期费用区分，非写入者核对实际位置和相邻内容。V3 结构校验不替语义验收；未宣称模型、硬件或公开工件运行已复现。
