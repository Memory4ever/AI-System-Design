# Daily Research — 2025-01-31

**规范：** V3
**窗口：** 2025-01-30 ～ 2025-01-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T14:26:30+08:00

## 1. 结论

本窗保留 22 个材料家族：20 个首次公开研究、2 个重要修订；完成 17 项标准审阅与 5 项深入审阅。原始 CS 榜的 294 New、33 Cross、226 Replacement 是三个入口的显示数，不是候选数。原 21 项独立验收保留；本次仅补同日作者先公开的 SANA 1.5，不另计次日 arXiv 公示。

最有用的纠正是：**解释指标高，并不能证明解释器读到了底座通过训练学会的计算。** Ch5 补入随机底座对照，使它与冻结解释器组件的对照各答一个问题，已完成独立写后复核。两项实质修订分别补了大模型 RLVR 的阶段分账，以及连续虚拟 KV 布局在在线长上下文与不同 attention kernel 上的证据；比较范围仍有限，不把作者运行方式升格成通用配置建议。

SANA 1.5 补的是线性 DiT 的局部选型：先扩深训练、再剪层和短微调，可以得到接近原尺寸的新配置；多次采样再由 VLM 选择是另一笔计算，不等于同样资源下替换大模型。这组作者实验仅报告，不改 Books。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/)、当窗官方站查 1/30；[实验室合作](https://openai.com/index/strengthening-americas-ai-leadership-with-the-us-national-laboratories/) 未披露本项目所需的模型/部署实现，不纳入暂缓方向；[官方 o3-mini release](https://openai.com/index/openai-o3-mini/) 与其 system card 注 1/31，不是下文的第三方 beta 稿。 | 受阻 | 定点事件已处理，滚动索引未提供可确认完整的 1/30 历史研究切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 与当日官方站检索模型、评估、可靠性；无足以确认的窗内原件。 | 受阻 | 当前列表及搜索不能证明历史目录完整。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)、[Google Research Publications](https://research.google/pubs/)、[1 月官方回顾](https://blog.google/innovation-and-ai/products/google-ai-updates-january-2025/) 与当日主题查询；[Gemini 1/30 release note](https://gemini.google/release-notes/) 是 App 切换到已发布 Flash 2.0 的可用性变更，无新架构或受控系统证据；用户指定材料不访问。 | 受阻 | 证实具体发布不等于恢复 DeepMind 和 Research 当日完整主线切片。 |
| SRC-META-AI | [Meta Research](https://ai.meta.com/research/) 与官方域当日窄检索；恢复页为滚动门户，未检得有本窗证据的 FAIR 原稿。 | 受阻 | 所需的带日期历史目录未恢复。 |
| SRC-QWEN | [Qwen 官方旧博客](https://qwenlm.github.io/blog/) 迁移提示及[官方 Max](https://qwenlm.github.io/blog/qwen2.5-max/) 1/28、[1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 1/27、[VL](https://qwenlm.github.io/blog/qwen2.5-vl/) 1/26；可核对具名产品发布，不能据此证明本窗零命中。 | 受阻 | 迁移后的公开索引未暴露足够的历史日切片。 |
| SRC-DEEPSEEK | [官方研究与新闻](https://deepseek.com/en/news/)、[模型透明度索引](https://deepseek.com/en/transparency/)；[Janus-Pro 作者项目](https://github.com/deepseek-ai/Janus#news) 把产品/权重发布标为 1/27，[报告原始提交](https://github.com/deepseek-ai/Janus/commit/a42ad6dab3e4515c4cf57487498fefb399b541e8) 为北京时间 1/28 00:43:10，早于 1/30 arXiv 刊载。 | 受阻 | 具名原稿已定点去重，滚动门户未恢复可承诺完整的 1/30 目录。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog) 可见全页，未找到 1 月切片；[Moonshot 官方 GitHub](https://github.com/MoonshotAI) 及 [Kimi k1.5](https://github.com/MoonshotAI/Kimi-k1.5) 作具名核查，不把当前仓库页面当历史日报。 | 受阻 | 缺 1/30 可读的技术发布或历史索引。 |
| SRC-TENCENT-HUNYUAN | 用户明确排除整个源；不访问、不从替代路径补填。 | 不适用 | 授权范围之外。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，[zai-org](https://github.com/zai-org) 和[官方 release notes](https://docs.z.ai/release-notes/new-released) 定点查 GLM/GUI Agent；未出现可支持当窗新技术事件的记录。 | 受阻 | 缺带日期、可分页直到 1/30 的历史技术目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[技术博客](https://seed.bytedance.com/en/blog_list/frontier-research)、[官方型号时间轴](https://seed.bytedance.com/en/seed_model_portfolio)；1/22 Seed1.5 和 1/23 Seed Edge 招募/项目公告不扩入本窗。 | 受阻 | 技术博客恢复段只到 2/25，论文页未提供足够的 1/30 切片。 |
| SRC-BAIDU-ERNIE | [ERNIE 官方技术入口](https://ernie.baidu.com/blog/zh/) 转到[研究页](https://ernie.baidu.com/zh/research/)，并查 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 及官方域同期技术线索；4.5 是后出可见事件。 | 受阻 | 未恢复文心当日历史研究目录，4.5 仓库不能代表此前全部事件。 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://mimo.xiaomi.com/) 与[首代公开项目](https://github.com/XiaomiMiMo/MiMo) 的首代发布及记录均晚于本窗口；不借全小米目录追其他项目。 | 不适用 | 当期无该来源的公开 MiMo 研究发布入口。 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 与[官方 MiniMax-01 发布](https://www.minimax.io/news/minimax-01-series-2)（1/15）。 | 受阻 | 公开滚动列表/迁移入口未暴露 1/30 历史技术切片。 |
| SRC-ARXIV | [当日完整 CS 官方快照](https://web.archive.org/web/20250130120640id_/https://arxiv.org/list/cs/new)；New 294、Cross 33、Replacement 226 均检查到末，按主题和贡献筛，不是全集逐篇审阅。精确窗口与正文见[发现记录](../_sources/daily-20250131/DISCOVERY.md)。 | 已检查 | 仅此快照的当日约定主题；非学科召回或互联网完整度承诺。 |
| 表外：[Scale Labs](https://labs.scale.com/papers/multichallenge) | 作者题摘页为 1/29，正文指向当榜同一 arXiv，未发现更早的单独全文。 | 已检查 | 后出基准更新不回填 v1 指标。 |
| 表外：[Atla](https://huggingface.co/blog/AtlaAI/selene-1-mini) | 作者 1/29 已发布同核心 Selene Mini 的研究结果及训练方法，去重。 | 已检查 | 不是全站扫描。 |
| 表外：[Ai2](https://allenai.org/blog/tulu-3-405b) | 同日 405B 官方说明与当榜 Tülu 3 v3 合并。 | 已检查 | 不是按周扫描。 |
| 表外：[UK AISI / Redwood](https://www.alignmentforum.org/posts/vWYzSorAEWwoJnnXq/a-sketch-of-an-ai-control-safety-case) | 作者 1/30 提供伴读并引用同一 arXiv；不另计。 | 已检查 | 仅审查与部署论证有关的防御证据。 |
| 表外：[NVlabs/Sana](https://github.com/NVlabs/Sana) | 仅定点核查 SANA 1.5：[首加提交](https://github.com/NVlabs/Sana/commit/d7825c47073db80e667a37884ed7789045262563)和[同日公开快照](https://web.archive.org/web/20250130153925id_/https://github.com/NVlabs/Sana)将作者正文首公开限定为北京时间 1/30；精确首稿和后续同一家族公示见[发现记录](../_sources/daily-20250131/DISCOVERY.md#定点补查sana-15)。 | 已检查 | 仅该家族，不代表 NVIDIA 全站或仓库发布扫描。 |

无独立证据显示同期有需专项审阅的新会议批次、协议或系统版本触发。有“将发表”备注的不作为新会议事件；保留的是这一天的精确 arXiv 修订。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Sparse Autoencoders Can Interpret Randomly Initialized Transformers](https://arxiv.org/abs/2501.17727v1) | 2025-01-30 | 同管线下随机底座对照否决自动解释分数足以归因给底座训练；3 + 1 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) |
| [Dynamics of Transient Structure in In-Context Linear Regression Transformers](https://arxiv.org/abs/2501.17745v1) | 2025-01-30 | 训练中间解与终点可不同，用受控轨迹校准终点泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：玩具任务/机制解释未获因果辨识 |
| [Learning Free Token Reduction for Multi-Modal LLM](https://arxiv.org/abs/2501.17391v1) | 2025-01-30 | 分开去除跨帧重复和帧内内容；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单 Video-QA 条件 |
| [MultiChallenge](https://arxiv.org/abs/2501.17399v1) | 2025-01-30 | 复合历史依赖和实例 rubric 把多轮交互盲区变成可检查任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：历史评测协议，分数不跨数据/judge 版本 |
| [On the Partitioning of GPU Power among Multi-Instances](https://arxiv.org/abs/2501.17752v1) | 2025-01-30 | 并发和低利用率下整卡模型不可直接按 MIG 分摊；2 + 2 + 2 = 6 | 标准完成 | 仅报告：没有分区真值、不可校准真实租户费用 |
| [WARP](https://arxiv.org/abs/2501.17788v1) | 2025-01-30 | 多向量检索改用隐式解压和分级归约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：XTR、CPU 检索而非全 RAG |
| [QualityFlow](https://arxiv.org/abs/2501.17167v1) | 2025-01-30 | 预测质量驱动停止、继续或回退而不是静态全跑；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可见测试和预算影响可比性 |
| [Tuning LLM Judges Hyperparameters](https://arxiv.org/abs/2501.17178v1) | 2025-01-30 | judge 一致/成本前沿可用逐级增加判断样本的预算搜索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：样本和硬件决定前沿 |
| [Improving LLM Leaderboards with Psychometrical Methodology](https://arxiv.org/abs/2501.17200v1) | 2025-01-30 | 因子分析与排行不确定性指出平均分的解释边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：榜单适配质量与能力定义不足 |
| [Music2Latent2](https://arxiv.org/abs/2501.17578v1) | 2025-01-30 | 无序全局 latent 和有序跨块解码职责可分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：音乐压缩中的率失真/下游对照 |
| [FeedSign](https://arxiv.org/abs/2501.17610v1) | 2025-01-30 | 共享伪随机方向减少稳态同步有效载荷，代价转入前向和同步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部设置不是全部通信成本 |
| [In-Context Meta LoRA Generation](https://arxiv.org/abs/2501.17635v1) | 2025-01-30 | 以任务向量条件化重建 adapter，改变已知任务适配器库存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需预训练既有任务 LoRA，未证新任务 |
| [Critique Fine-Tuning](https://arxiv.org/abs/2501.17703v1) | 2025-01-30 | 改 SFT 监督为批评已有尝试，并分开部署时是否自评；2 + 1 + 2 = 5 | 标准完成 | 仅报告：教师和数学数据的受限结果 |
| [2SSP](https://arxiv.org/abs/2501.17771v1) | 2025-01-30 | 同全局稀疏预算分配 FFN 宽度与 attention 深度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型、校准和运行栈受限 |
| [A sketch of an AI control safety case](https://arxiv.org/abs/2501.17315v1) | 2025-01-30 | 拆开部署代理环境、控制迁移与外推，防止将受限评测视作部署批准；3 + 2 + 2 = 7 | 深入完成 | 仅报告：假设案例，未验证真实部署 |
| [Extractive Schema Linking for Text-to-SQL](https://arxiv.org/abs/2501.17174v1) | 2025-01-30 | 判别式提取和阈值将 schema 召回与 prompt 预算分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单任务域关联系统 |
| [Temperature-Free Loss Function for Contrastive Learning](https://arxiv.org/abs/2501.17683v1) | 2025-01-30 | 非线性替代常温缩放改变近端点梯度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：对比预训练局部数据 |
| [U2A](https://arxiv.org/abs/2501.17823v1) | 2025-01-30 | 用跨模态的缺失标记重建可消费特征，并保留完整输入切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限的分类与缺失设置 |
| [Early External Safety Testing of OpenAI’s o3-mini](https://arxiv.org/abs/2501.17749v1) | 2025-01-30 | Beta 的策略层与模型作用混杂，人工只复核部分标注；2 + 1 + 2 = 5 | 深入完成 | 仅报告：早期外测，非产品或安全保证 |
| [Tülu 3 v3 / Ai2 405B](https://arxiv.org/abs/2411.15124v3) | 2025-01-30 | 重要修订 v3 增 405B 的 RLVR 与执行分账；不重复评分 | 深入完成 | 仅报告：作者单次工程回执，不增加通用最优配置 |
| [vAttention v3](https://arxiv.org/abs/2405.04437v3) | 2025-01-30 | 重要修订 v3 新增在线请求和 FA3 条件，关乎虚拟布局跨 kernel 与负载的适用边界；不重复评分 | 深入完成 | 仅报告：原机制不变，不能把受限在线结果推广到其他负载 |
| [SANA 1.5: Efficient Scaling of Training-Time and Inference-Time Compute in Linear Diffusion Transformer](https://raw.githubusercontent.com/NVlabs/Sana/d7825c47073db80e667a37884ed7789045262563/asset/SANA_1.5.pdf) | 2025-01-30 | 从小模型扩深、再裁层并短微调，为同尺寸部署新增一条质量取舍；多次采样后用 VLM 择优是另一条推理预算轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单家族的训练路径和选择器对照，未得到同预算替代结论 |

## 4. 证据与知识整合

精确证据位置和未获支持的结论见[分项证据](../_sources/daily-20250131/EVIDENCE.md)。

### [Sparse Autoencoders Can Interpret Randomly Initialized Transformers](https://arxiv.org/abs/2501.17727v1)

同样的 Pythia 模型族、文本和 TopK SAE 分析方法下，训练前模型和不同方式的重随机化模型，也可获得接近训练后模型的自动解释指标。独立噪声不同：同一个 token 每次出现不再给出一致输入。这个对照说明指标没有识别学习来源，不说明真实模型内部没有已学特征，也没有分别辨识语料、架构与标签生成的贡献。[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从重构字典到读写接口) 补入该区分，保持冻结 SAE 组件的 null test 独立。写后对读通过。

### [Dynamics of Transient Structure in In-Context Linear Regression Transformers](https://arxiv.org/abs/2501.17745v1)

§4 图 1 表明受控线性回归里中间任务多样性会先接近 ridge，随后趋向训练任务的离散先验。轨迹 PCA 和 local learning coefficient 只支持有限的 loss–complexity 解释，不是模型内部等价于某确定算法的证明。

### [Learning Free Token Reduction for Multi-Modal LLM](https://arxiv.org/abs/2501.17391v1)

§IV–V 分别衡量按帧选取和按帧内问题相关性剪除的代价；同一 Video-LLaVA / MSVD-VQA 上有更短平均时间的配置，质量随规则和保留范围变化，不能按一个 token 比例推全服务延迟。

### [MultiChallenge](https://arxiv.org/abs/2501.17399v1)

实例 rubric 将“历史相关要求是否满足”先写成针对最终答复的问题；v1 表 4 的人评一致性说明这一协议胜过该实验中的通用看全文判分，不是当前榜单真实性或自动人评替代资格。

### [On the Partitioning of GPU Power among Multi-Instances](https://arxiv.org/abs/2501.17752v1)

A100 上两种重叠推理的独立预测相加可以系统性偏离整卡遥测；拟合总功率不能唯一解出每租户的功耗。适合保留为粗粒度计量的反例，不能拿作者估计当分区电表。

### [WARP](https://arxiv.org/abs/2501.17788v1)

同 XTR encoder 的部分 LoTTE 切片维持相近质量并缩减 CPU 查询延迟；与不同 encoder/索引的对照不能混用，更不是全 RAG 请求数据。

### [QualityFlow](https://arxiv.org/abs/2501.17167v1)

把质量门放在接受、澄清和回退之前可以减少错误调试迭代，但模型预测测试结果不等于运行真实测试；去控制器的对照跑了不同工作量。

### [Tuning LLM Judges Hyperparameters](https://arxiv.org/abs/2501.17178v1)

低保真样本用于数千候选的便宜筛查，人评一致与每判成本作为两个目标；全榜相关和成对判断不是同一分母。

### [Improving LLM Leaderboards with Psychometrical Methodology](https://arxiv.org/abs/2501.17200v1)

榜单 v1 的因子模型拟合不佳，v2 的原分与归一化又会改变分数解释；不把因子分数当无条件的能力真值。

### [Music2Latent2](https://arxiv.org/abs/2501.17578v1)

同压缩维度消融支持全局 summary latent，跨 chunk 仍需要时序解码条件。波形保真和分布质量并不等价。

### [FeedSign](https://arxiv.org/abs/2501.17610v1)

“一位”限定为已同步参数/伪随机方向之后的稳态消息载荷；连接、状态迁移、零阶前向和实际训练收敛成本不随之变成一位。

### [In-Context Meta LoRA Generation](https://arxiv.org/abs/2501.17635v1)

按任务向量重建已知任务 LoRA 可以改变存储形式，但需要先有可学习的任务适配器，不是未知领域的零数据适配。

### [Critique Fine-Tuning](https://arxiv.org/abs/2501.17703v1)

相同尺度的数学监督对照支持训练时改标签目标；作者的部署直接回答优于尝试的自评，因此不把训练学批评误写为推理阶段要批评。

### [2SSP](https://arxiv.org/abs/2501.17771v1)

在比较同整体参数预算时，FFN 宽度和 attention 深度可以联合选择；仍需分别测校准成本、任务质量、真实推理时间。

### [A sketch of an AI control safety case](https://arxiv.org/abs/2501.17315v1)

评测代理的代表性、部署控制保持和实际规模外推应分别证明。它提供的是如何审视防御证据的样例，不给真实部署批准。

### [Extractive Schema Linking for Text-to-SQL](https://arxiv.org/abs/2501.17174v1)

针对结构化 schema 的提取输出避免冗余生成，置信阈值可在漏链接和多放上下文间取舍。不保证提取后任意模型 SQL 正确。

### [Temperature-Free Loss Function for Contrastive Learning](https://arxiv.org/abs/2501.17683v1)

将线性温度缩放替换为反双曲正切，改变极端相似度的梯度权重；小组基准不是所有对比学习的一致优势。

### [U2A](https://arxiv.org/abs/2501.17823v1)

把缺失情况作为单独输入条件，用仍存在的模态产生替代表示；合成缺失切片不代表部署相关性缺失或世界状态复原。

### [Early External Safety Testing of OpenAI’s o3-mini](https://arxiv.org/abs/2501.17749v1)

标注复核并未覆盖所有自动判定安全的样本；观测到的服务拒绝不能直接归因给底座。这项外测不用于推导产品故障率、绕过策略或安全保证。

### [Tülu 3 v3 / Ai2 405B](https://arxiv.org/abs/2411.15124v3)

附录和同日官方技术说明分开 16 TP rollout、240 GPU train 和 NCCL 同步。阶段耗时解释单个系统运行，不提供同成本跨拓扑或训练数据因果；选择小 critic 或特定数学数据仍是配置。

### [vAttention v3](https://arxiv.org/abs/2405.04437v3)

§7.4 给出 512 条长上下文在线请求在各负载下的端到端条件，§7.5 检验 FA3 的 H100 离线吞吐；两种硬件/指标不能合并。该修订给已有虚拟连续 KV 机制增加限定证据，不证明替代所有 PagedAttention。

### [SANA 1.5: Efficient Scaling of Training-Time and Inference-Time Compute in Linear Diffusion Transformer](https://raw.githubusercontent.com/NVlabs/Sana/d7825c47073db80e667a37884ed7789045262563/asset/SANA_1.5.pdf)

精确首稿 `d7825c4` 的 §2.2–2.4、图 2/4/7 与表 3：同宽线性 DiT 由 20 层、1.6B 扩到 60 层、4.8B。保留小模型的大部分层，把新增残差块的输出投影置零，使这些块初始近似只走恒等路径；实际配方还调整了 Q/K 归一化、去掉原末两层，不能说整个初始模型逐项等价。图 2 在 GenEval 0.70 处报告扩深路径比从头训练 4.8B 需要更少新增训练步，不是计入小基座的总训练费或墙钟。裁层按跨去噪时间与校准提示的块输入/输出余弦差排序，再用原目标短微调；无高质量 SFT 的 512×512 对照中，4.8B 为 0.693，裁至 1.6B 为 0.571，微调 100 步后为 0.672，原 SANA 1.0 1.6B 为 0.664。这个差别支持保留两条小模型训练路线，不支持无损裁层或全成本更低。

§2.3、图 6 的 CAME-8bit 压缩部分一阶动量，保留分解后的 FP32 二阶统计；不是权重量化，也不是整卡显存缩至八分之一。§2.5、图 3/8、表 2 和附录 B 的另一条路径是换初始噪声生成多份完整候选，用专门微调的 NVILA-2B 做锦标赛比较；这与把同一轨迹从 20 步延长到 50 步不同。4.8B 的 GenEval 0.72→0.80 用到 2,048 个候选，须另计生成、解码和筛选，不能套用表 1 的单图时延，也不能把小模型多采样与大模型单次的分数相近当等成本。

仅报告。[Ch24 的「一次求值内部的压缩」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一次求值内部的压缩不等于压短采样轨迹)已有裁小去噪器与缩短采样轨迹的分账，[Ch7 的「把训练配置与部署期计算一起选择」](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择)已有小模型多次尝试必须负担生成及验证成本的适用边界。首稿新增的是这一线性 DiT 的增长、回剪和恢复案例，不改变两条设计判断。更细的版本界线与指标条件见[分项证据](../_sources/daily-20250131/EVIDENCE.md#定点补查sana-15)。

## 5. 缺口与下一步

无剩余可执行的补查。SANA 1.5 首稿与日期证据已恢复并复核，其他候选不重开。本窗终态保留项仍为覆盖表内标为受阻的机构历史切片：当前原始滚动目录、同期具名作者材料与官方域定点查询不足以恢复完整当日目录。可接受替代是目标日官方研究日志/原站历史页（含与主线对应的完整分页或当窗日期段），或一份有可核日期和精确正文的当日机构发布。只定点重开对应来源/条目；受阻来源不支持本窗“无遗漏”、正面证据或 Books。用户排除不是来源故障，不请求替代材料。

## 6. 复核

原 21 项复核者：`/root`（独立于日报作者 `/root/jan31_author`）。
原 21 项结论：通过

按 1 月 30 日原榜独立核对 19 个 New、两个精确 Replacement 的身份，分三批复核题摘准入、必要证据与 Books 决定。重点检查随机底座与逐次噪声的对照、Tülu 405B 的阶段分账与 vAttention v3 的新对照，划清小样本或外部 beta 的防御性结论。分层抽检撤回 #91、静态视觉 #56、缺少闭环证据的 #208、受限防御证据 #117/#227/#292 及无新技术结论的修订信号；未逐篇重读整榜。区分 MultiChallenge 作者题摘和实际 v1 正文，去重更早的 Atla、Janus-Pro，未以后一版本替代。Ch5 实际改动另由非写入者对读精确 v1 及相邻论证；未从代理分数推断真实模型不具特征。

机器校验：V3 结构、日期、评分与引用一致性，Markdown 和变更空白检查通过，不能替代独立语义复核。

复核者：主智能体（独立于原报告及补充作者）
结论：通过

SANA 1.5 单项补充在 2026-12-02T14:30:44+08:00 验收。核对首加提交、能限定北京时间 1 月 30 日实际公开的作者仓库快照、锁定首稿 SHA-256 与 Git blob；依原 §2.2–2.5、图 2／4、表 2／3 区分扩深起点、剪层后的恢复训练和额外生成/选择预算，收窄训练步的数字表述。查对 Ch24／Ch7 的已有分账，不改 Books；后一日的同核心 arXiv 公示不重复计数。原 21 项未重跑、原验收不变。V3 结构和空白检查通过。
