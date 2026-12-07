# Daily Research — 2024-07-31

**规范：** V3
**窗口：** 2024-07-30 ～ 2024-07-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T03:30:51+08:00

## 1. 结论

两个最值得带回系统设计的变化都与**状态的归属**有关。SAM 2 首版把视频里的提示、派生掩码和重新传播持有在同一交互会话，却不把它们当作同一种证据；ByteCheckpoint 首稿把张量的逻辑区间与持久文件的字节区间分开，并在保存前处理不能直接索引的不规则 optimizer 分片。两项已分别写回 Ch23 与 Ch35，并通过实际写后独立检查。

本窗按唯一家族审阅 25 项（21 项标准、4 项深入；深入含 2 项当窗重要修订）。宽榜规模不是候选规模；筛选、版本信号与来源边界见[本日记录](../_sources/daily-20240731/DISCOVERY.md)。FreeLong 的原榜 v1 与作者所述更早公开稿之间尚无法还原；不计候选，不用作 Books 或本窗无遗漏判断。以下是原始材料的有限结论，没有独立跑模型或复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)按北京时间核 07-30，日期两侧为 SearchGPT（07-25）和 Structured Outputs（08-06）；另定点查 [ChatGPT 更新说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)与已公布 GPT-4o 语音家族。 | 已检查 | 未把产品逐步开放当新研究正文。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [官方新闻历史条目](https://www.anthropic.com/news?subjects=alignment)；2024 年 7 月相邻有 07-17、08-01，另查 [Claude 模型发布](https://www.anthropic.com/news/models)。 | 已检查 | 所见入口未见本窗主线研究新条目，未取得可核全量 Research 日切片。 |
| SRC-GOOGLE-AI | [Google Research 2024-07 月归档](https://research.google/blog/2024/07/)、[DeepMind publications 日期邻接页](https://deepmind.google/research/publications/page/4/)与原榜；MoNE 同家族合并。 | 已检查 | 目录仅用于发现，不用未来会议稿替代 v1。 |
| SRC-META-AI | [FAIR 目录日期切片](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14&sort_by=relevance)、SAM 2 原公告/原提交，并与 Meta-Rewarding v1 原榜交叉查。 | 已检查 | Emu Video 目录标签不是首公开；后来的 SAM 2.1 不回填。 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml)按日期转换，查 07-30 模型、训练及多模态，最近下游边界为 08-08 Qwen2-Math。 | 已检查 | 所核官方 RSS 窗内无相关新条目。 |
| SRC-DEEPSEEK | [官方 API 历史](https://api-docs.deepseek.com/updates/)、[发布对照](https://www.deepseek.com/en/news/deepseek-v2-5/)及[组织入口](https://github.com/deepseek-ai)按 0724 更新附近具名核；不把模型后续回顾当当窗首发。 | 已检查 | 本窗未见新的主线报告或机制。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)、[更新记录](https://platform.kimi.com/blog/posts/changelog)及 [MoonshotAI](https://github.com/MoonshotAI)；博客 07-23、08-02 两侧，缓存记录 07-10、07-31 两侧。 | 已检查 | 07-31 API 管理/调试工具是窗外。 |
| SRC-TENCENT-HUNYUAN | 用户暂停：未访问该来源及不可分材料。 | 受阻 | 明确暂停，不访问、不替换，待用户恢复授权才重开。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补官方 GLM-4/CodeGeeX 的 2024 年 7 月具名查询与 [发布说明](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 当前 Research 公开文字主要覆盖后期条目，未恢复完整窗内历史目录；没有具名确需原文而缺正文的当窗候选。 |
| SRC-BYTEDANCE-SEED | [Seed 论文目录](https://seed.bytedance.com/en/public_papers)与技术博客 2024 年筛选；英语论文 cursor 0→20→40，技术博客 0→20 至终页，检查窗口附近记录及实际触发 ByteCheckpoint。 | 已检查 | 英文论文年筛选可见 47、接口标 52，技术博客同样有计数差，未假定完整；Seed 的 07-29 目录标签不是首版可见性。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方千帆历史记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)及 [ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)；按 2024-07-30 与模型/训练/推理具名查。 | 受阻 | 技术博客当前入口未给完整 2024 归档，千帆版本记录只界定其所列项。 |
| SRC-XIAOMI-MIMO | [MiMo 官方](https://mimo.xiaomi.com/)和[首代 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)，公开项目时间晚于 2024-07。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)博客、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)与[组织](https://github.com/MiniMax-AI)，具名核 abab 6.5、视频与技术动向。 | 受阻 | 现博客无可复查 2024-07 完整切片；不把未来 Agent Tech Blog 当作 2024 来源，也不称零发布。 |
| SRC-ARXIV | [7 月 30 日 CS New/Cross/Replacement 回放](https://web.archive.org/web/20240730024531id_/https://arxiv.org/list/cs/new)，按[主题与停止点](../_sources/daily-20240731/DISCOVERY.md#主题检索与停点)取正文及必要旧版；三段 602/71/411 是原榜原始条目数。 | 已检查 | FreeLong 首发归属的反信号见 §5。 |
| 表外：[InternLM / MindSearch](https://github.com/InternLM/MindSearch) | 本窗论文触发，只核 [2024-07-30 UTC 原 GitHub 快照](https://web.archive.org/web/20240730054406id_/https://github.com/InternLM/MindSearch)与 v1，不以当前 repo 证明首版。 | 已检查 | 未验证运行。 |
| 表外：[FreeLong 作者发布](https://github.com/aniki-ly/FreeLong) | 本窗论文触发，追查原作者站与其自报的 2024-06 早稿。 | 受阻 | 找到的回放已是北京时间 07-31，未找回 6 月正文或能核实 07-30 新增的比较材料。见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SAM 2](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/) | 2024-07-30 | 由逐帧提示走向有对象与修正状态的掩码传播；2 + 3 + 2 = 7 | 深入完成 | 整合 `MULTIMODAL-REPRESENTATION`，[Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) |
| [ByteCheckpoint](https://arxiv.org/abs/2407.20143v1) | 2024-07-30 | 分开逻辑分片和字节地址，让恢复布局不绑定保存 rank；3 + 3 + 2 = 8 | 深入完成 | 整合 `TRAIN-CHECKPOINT`，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) |
| [Rail-only v4](https://arxiv.org/abs/2307.12169v4) | 2024-07-30 | 重要修订：纠正跨域转发相对开销公式，补 MoE 分析；不重复评分 | 深入完成 | 仅报告：理想化拓扑估算，不替现实 collective/故障验收 |
| [Tenspiler v2](https://arxiv.org/abs/2404.18249v2) | 2024-07-30 | 重要修订：核新 3D 类型约束与代码合成边界；不重复评分 | 深入完成 | 仅报告：人工案例不改变运行时算子资格 |
| [Meta-Rewarding Language Models](https://arxiv.org/abs/2407.19594v1) | 2024-07-30 | 增加独立的 judge 偏好闭环；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 rubric、自评训练与受限对照 |
| [FlexAttention for High-Resolution VLMs](https://arxiv.org/abs/2407.20228v1) | 2024-07-30 | 低分辨率 token 保持全局、高分辨率特征按层选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部选择的专项 VQA 成本与召回 |
| [Memory-efficient Training of LLMs with Larger Mini-batches](https://arxiv.org/abs/2407.19580v1) | 2024-07-30 | 用选样近似较大 batch 梯度，而非缩小所有 batch；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单微调配置，不改变通用更新条件 |
| [Greedy Output Approximation](https://arxiv.org/abs/2407.19126v1) | 2024-07-30 | 按局部输出近似重构与结构剪枝；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限通道结构与校准负载 |
| [VCUT](https://arxiv.org/abs/2407.19205v1) | 2024-07-30 | 分测视频 denoiser 中两类条件读出的必要性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：SVD 支线，不是其他 denoiser 的切换规则 |
| [Understanding Memorisation in LLMs](https://arxiv.org/abs/2407.19262v1) | 2024-07-30 | 用受控重复暴露区分记忆形成和上下文能力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控测量不能估算真实隐私风险 |
| [Circular Convolution Adaptation](https://arxiv.org/abs/2407.19342v1) | 2024-07-30 | 用循环结构实现少参数而可高秩的更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖结构先验和 FFT 执行 |
| [LLaVA-Di](https://arxiv.org/abs/2407.19409v1) | 2024-07-30 | 分测隐藏特征、输出 logits 和 affinity 蒸馏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 teacher/student 的读出选择 |
| [Temporal Feature Matters](https://arxiv.org/abs/2407.19547v1) | 2024-07-30 | 对前作扩展：按步与块在计算/缓存两路径间选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 diffusion PTQ 与步表 |
| [Cool-Fusion](https://arxiv.org/abs/2407.19807v1) | 2024-07-30 | 在共同文本边界重排异词表模型的生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：额外模型调用未形成通用延迟契约 |
| [Concise Thoughts](https://arxiv.org/abs/2407.19825v1) | 2024-07-30 | 控制文字长度对计算成本和正确率的影响依模型变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：只验证有限数学任务与软提示 |
| [Mixture of Nested Experts](https://arxiv.org/abs/2407.19985v1) | 2024-07-30 | 单视觉模型内按预算分配共享嵌套专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把 FLOPs 减节当硬件吞吐或解码保证 |
| [DIVA](https://arxiv.org/abs/2407.20171v1) | 2024-07-30 | 用冻结扩散模型的重建梯度补 CLIP 细粒度表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能以单一训练路线保证零样本无损 |
| [AutoScale](https://arxiv.org/abs/2407.20177v1) | 2024-07-30 | 反证小 token 预算最优配比可原样外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体域配比实验外推不普适 |
| [MindSearch](https://arxiv.org/abs/2407.20183v1) | 2024-07-30 | 将分解的检索查询写成按依赖与回执扩展的 DAG；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索任务对照不足以认证工作流可靠性 |
| [Model Agnostic Hybrid Sharding](https://arxiv.org/abs/2407.19775v1) | 2024-07-30 | 同一异构推理网比较带宽、RTT、请求批与吞吐口径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只保六节点条件观察 |
| [MMAU](https://arxiv.org/abs/2407.18961v1) | 2024-07-30 | 用 planner/solver 与执行结果的分步供给定位瓶颈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线控制不替线上 Agent 验收 |
| [Theia](https://arxiv.org/abs/2407.20179v1) | 2024-07-30 | 多教师训练与单 encoder 部署分离，并测教师组合的负增益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定教师与机器人任务上的有效性 |
| [ML-Mamba](https://arxiv.org/abs/2407.19832v1) | 2024-07-30 | 在相同 Mamba 主干下对照视觉 connector 和二维扫描；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定输入路由与混杂的速度口径 |
| [Improving Retrieval Augmented Language Model with Self-Reasoning](https://arxiv.org/abs/2407.19813v1) | 2024-07-30 | 分别检验文档资格、证据选择与答案分析阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练代理与引用判断不能认证事实 |
| [Polynomial Regression as a Task for Understanding In-context Learning](https://arxiv.org/abs/2407.19346v1) | 2024-07-30 | 固定函数族下反证软提示收益随分布变窄可迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可控代理任务，不推演语言模型通用机制 |

## 4. 证据与知识整合

### [SAM 2](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/)

以 Meta 公告 `2024-07-29T22:45:28Z`（北京 07-30）和 [初提交](https://github.com/facebookresearch/sam2/commit/0c5f8c54321b08c451d7680e12892f8017f819ca)的 README、`sam2_base.py` 与 `sam2_video_predictor.py` 为首版证据。Hiera 每帧编码，memory attention 消费条件帧与滚动传播帧；mask encoder 把预测 mask 与帧特征绑定成派生状态。纠正流程按 `obj_id` 定位当帧，可复用此前 logits，重传播前才把临时输出整合进记忆；默认并非每个纠正帧都成为条件帧。没有历史时仍可用单帧提示路径；首版公开参考实现的活跃对象列表也不是任意动态可加，不套用 SAM 2.1 行为。

原公告报告带交互的分割改善，首版提交的 README 提供权重、图像/视频接口及 BF16 示例，但不能用示例认证可部署时延。同家族 [arXiv v1](https://arxiv.org/html/2408.00714v1)晚于窗口，§4 只用作回指原实现机制，不将后发评测计作本日论文证据。受控分割表现不等自然人时或服务 SLO；多对象、长遮挡、换镜与相似目标交互需要另验。落实 [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#时间空间与-provenance-必须进入状态) 的窄段：分开提示、派生记忆和重传播，ID 不是真实身份或世界状态。

### [ByteCheckpoint](https://arxiv.org/abs/2407.20143v1)

§4.1–4.2 / 图 2–6 把 DCP 启发的 `(FQN, offsets, lengths)` 同 `ByteMeta` 分开；目标 rank 求逻辑区间交集，再定位文件字节。扁平拼接后切分的 optimizer 片段不一定能登记成原张量的规则切片，先用有界 P2P 归并不规则部分，把等待推迟至序列化附近。§5 图 7–8 分别说明双 pinned buffer 与加载端局部读、同 DP 组读后交换；额外 host/P2P 带宽没有消失，`save` 前台返回不等持久化。

§6 表 2–3、图 9–10：FSDP DenseGPT 6.7B/10B，A100 80 GB；Megatron-LM SparseGPT 28B/110B，H800 80 GB；IB/HDFS；500 步，每 50/100 步保存。最大前台停顿差来自 256 卡 DenseGPT 10B 对 native 聚合保存，不等 HDFS 吞吐倍数；重分片加载对照含 Megatron 离线转换，不能复用于同布局或不同后端的 SLO。图 9 检查选定布局和训练负载下重分片的 loss 对照；不保证样本游标、RNG、任意框架或逐 bit optimizer 轨迹相同。精度、队列深度及并发负载未充分披露。整合 [Ch35](../../../../books/part-04-training-system/35-checkpoint.md#resharding-为什么比-load-更难) 的不规则分片规范化与双映射边界；回退同步与已验原布局，不用现仓或 NSDI 版代替首稿。

### [Rail-only v4](https://arxiv.org/abs/2307.12169v4)

只审本窗 v4 相对 [v3 附录 D](https://arxiv.org/html/2307.12169v3) 的 §III-C 图 5、§IV-B 式 2–3 差额：理想等尺寸消息下，把分式分母代入后，相对额外项是 `y(x−1) C_S / [x(y−1) C_F]`，近似 `C_S/C_F`，旧稿 Eq.22 把快慢域容量比写反。该关系解释为何取消跨 rail spine 后绕经快域的额外模型成本可较小；新图假设 MoE token 均匀，不是 GPU 集群测量，不能套到拥塞、偏专家、异步并行或失败重映射。§V 的 HFU 对照只是迭代模型相对另一公开训练结果的校核，非这些 MoE AllToAll 估计的实测。两阶段在简化延迟表达式中的顺序不作为生产执行约束。只报告本次纠错，保留全互联与有实测验证的拓扑作为可比基线。

### [Tenspiler v2](https://arxiv.org/abs/2404.18249v2)

相对 [v1](https://arxiv.org/html/2404.18249v1)，主编译流程、69 个实程序和旧 LLM 代码比较均是旧证；本窗新增 §6.6 / 图 15：输出类型限制 3D 元素操作，再复用程序状态约束，在深度 1–5 的人工程序中，作者合成耗时约 6–184 秒。§6.4 添了 pattern-based 对照背景，不能用新增的非同覆盖对照为整体性能签字；合成/验证与目标 hardware 执行也不是同一阶段。验证限原模型化语义（整数/实数、受支持循环与 API），这里没推出浮点逐 bit 等价、复杂 3D LLM kernel 或训练端到端加速。仅报告这个类型与搜索边界。

### [Meta-Rewarding Language Models](https://arxiv.org/abs/2407.19594v1)

§2–3、表 1–5、附录 A：从 Llama-3-8B-Instruct 及带人类排序的 EFT SFT 出发；前两轮用同模型元评审偏好来训练 judge 并训练 actor，后二轮只训 actor。对照不是只比 seed：有同长度控制的 Self-Rewarding；AlpacaEval 2 长度控制胜率 v1 表 1 的发布口径 22.92% → 39.44%，Arena-Hard 20.6% → 29.1%，都是对应裁判与模板下的结果。对生成回答的 judge 排序用 GPT-4 代理，另外对 Open Assistant 人类排序看相关；元评审位置偏好与打高分倾向上升，5 分尺度会饱和，不能由代理同意推出独立真值或无限闭环改进。训练需多样本、多判断和 DPO，不能改称无初始人类监督或免费；不混 v2。

### [FlexAttention for High-Resolution VLMs](https://arxiv.org/abs/2407.20228v1)

§4 / 图 2–3：先编码低分辨率和高分辨率视图，由上一层对低分辨率位置的 attention 提供索引，少数高分辨率特征只加到后段层的 K/V 而不使所有细粒 token 都当查询。与 PyTorch 同名接口无关。§5 表 1–5 比较 LLaVA-1.5-7B 的专项重训分支；高分辨率基线含作者重实现、分辨率不全相同，虽然初始化和微调数据配平，不能归因于选择器单一变化。分辨率与小物体切片并非单调；同一卡 V100 32 GB 上短答案与较长 TextVQA 的总时差不同。全量的双视图 encoder、选择/搬运、后续解码仍需计费，低分辨率先漏掉的细节不一定能召回；不授标准服务加速。

### [Memory-efficient Training of LLMs with Larger Mini-batches](https://arxiv.org/abs/2407.19580v1)

§4–5、表 1–4、图 1–2：先取得低维近似梯度，用代表性子集和加权采样逼近整批更新；不是梯度累积，也不是只训练 LoRA。理论边界以平滑性和近似梯度误差为前提。Phi-2 + LoRA r128、MathInstruct、4 张 A40、每组 3 次，比较随机 64/128 与选择出来的小 batch；同迭代数不等看过的候选量或同总吞吐。1k/2k 及域外集合收益不同；图 2 的墙钟含选样，不推出基础模型预训练、任意数据梯度无偏或节省所有总算力。梯度近似、候选池和隐藏表示可能失效，届时仍可做真实大 batch/梯度累积。

### [Greedy Output Approximation](https://arxiv.org/abs/2407.19126v1)

§3.1–3.3 把相邻矩阵及门控/残差约束划为可成组剪的结构，按 head 相似度和二阶输出近似指标筛；每层先利用稠密目标对被上游剪枝扰动的输入做局部重构，再剪当前组。§4 表 1–3 比较 LLaMA-7B、GPT-2 等不同稀疏任务，剪枝-only 与额外再训的结果必须分开；低校准代价并不意味着无校准，高稀疏下的 PPL 明显退化，选定层的参数/结构减量不能直接当等质量 GPU 或服务吞吐。保留校准分布、剪枝层、稀疏比例与稠密基线。

### [VCUT](https://arxiv.org/abs/2407.19205v1)

§III、§IV-E–G / 表 I–IV：在 SVD 系列，去掉用 CLIP 静图特征的 temporal cross-attention，与把 spatial cross-attention 换成可一次计算的线性读出，是两项改动，不等同移除时间自注意力或全部图像条件；cut step 的晚段省计算与早切是不同路径。作者表 IV 对早切 `c=10` 有主体/背景一致性及质量损失；`c=17/20` 的 VBench 与原实现接近，仍不能由平均分称等质。表 III 的 MAC、单次生成计时和参数去除都不是跨硬件、并发或模型的保证；CLIP 编码、剩余 denoising、解码与质量变化同样计费。仅保存这条 SVD 条件依赖对照。

### [Understanding Memorisation in LLMs](https://arxiv.org/abs/2407.19262v1)

§3–7 对 Pythia、Phi、Llama-2 等做受控重复暴露，分开训练前后的逐位置预测命中／分母与上下文条件；跨家族可见不同阶段，先前学过另一段数据也可改变结果。证据只支持记录重复次数、比较相同测量单位并隔离随上下文产生的正确率；随机序列不是自然数据频率、模型已见内容或真实个人信息发生率，本研究不用于判定生产 privacy、安全保证或做数据提取。

### [Circular Convolution Adaptation](https://arxiv.org/abs/2407.19342v1)

§3 方程、表 1、§4：delta 用循环核生成，Fourier 基能对角化循环矩阵，可高秩却不允许任意矩阵，并非恢复全参数自由度。RoBERTa-Base/Large 与 GLUE 的低参数对照含不同块数及验证选择，小块有相当或较好成绩，不能保证所有任务支配或大 rank 等预算下均胜。训练复杂度涉及 FFT、辅助张量、序列与实际 kernel；存储的参数更少不等同训练峰值或多适配器 serving 性能。

### [LLaVA-Di](https://arxiv.org/abs/2407.19409v1)

§3–4 表 1–4、附录 C：以 CLIP ViT-L/14 + MobileLLaMA-2.7B 之类的小 student，在 instruction tuning 时比较 teacher 特征、logits、affinity。末层隐藏表示匹配有效，连末两层匹配反退；隐藏特征的 token 集合与 logits 的 answer token 支持不能互换，affinity 也未给同类收益。665K 指令与后续 teacher 生成数据分别计费；teacher 对多数任务仍更强，高容量外部基线并非等数据/同参数。只用差异决定应单独验证监督接口，不推定完整迁移或净运行收益。

### [Temporal Feature Matters](https://arxiv.org/abs/2407.19547v1)

官方论文页标注与 [TFMQ-DM 旧稿](https://arxiv.org/html/2311.16503v1#S4) 重叠，作者 §I 也明确是扩展。旧稿已确立 `t` 专用分块、TIAR/FSC 与时步校准；本次仅取 §IV-D2/D3、图 5、表 VI：对样本无关且步/块离散的 feature，预计算量化值；按 `(t, block)` 用局部误差在计算与表读之间离线选择。W4A8 的 DDIM/LDM-4、LSUN-Bedrooms 256 消融与 Stable Diffusion 50 步案例是特定设置；损失指标最小不是所有 FID/采样器均优。校准、预计算、缓存和布局都占资源，不能把旧核心、GPU 宣传峰值或任意样本相关的 condition 一并采用。

### [Cool-Fusion](https://arxiv.org/abs/2407.19807v1)

§2 / 图 2 与 §3 表 2–4：各自解码到共同的词边界，各模型对候选续写评分再选，不混合单 token 概率或平均权重。GSM8K 等的自动评测上，组合在部分源模型和问题上改善，不能假定全部模型组合胜过最强单模型或中文等不同切分语言可等效。§6 明示原型对 k 个模型可能带来约平方级评分调用；异步并发只能改变墙钟，不能消除算力、缓存与尾部等待，未验证生产并发/硬件收益。

### [Concise Thoughts](https://arxiv.org/abs/2407.19825v1)

§6.1–6.2 / 图 4：同 GSM8K 测试集在 TGI、8 张 A100 上给五种模型比较 plain、CoT 与 15–100 词软约束；Llama2-70B 的 100 词条件作者报正确率 36.01% → 41.07%（相对于经典 CoT），但 Falcon-7B 无同类时延受益，较大约束值也会退。提示词数非真实生成 token 数或硬上限；GPU 数不是每个请求的算力分配，分位、并发和 SLO 未闭合。不使用这一设置作为通用输出预算。

### [Mixture of Nested Experts](https://arxiv.org/abs/2407.19985v1)

§4 / Alg.1：窄专家是宽专家的参数子集，路由在给定 capacity 下按优先级分 token，最小专家兜底；单模型用训练期随机 capacity 支持部署时切预算。§5–6 ImageNet-21k 与 Kinetics400/SSv2，包括 Fig.5–6 和表 1 的随机路由／固定与动态预算，支持特定 encoder 保留重要 token 的算量取舍；浅层路由、容量不均及跨 token 混合会改变效果。报告的是该实验算量/质量，不是实际端到端吞吐、延迟或自回归 decode 能力。

### [DIVA](https://arxiv.org/abs/2407.20171v1)

§3 / 图 2，§4 表 1–4：在相同图像上，把 CLIP 表示接入冻结条件扩散模型，梯度传回视觉表示而非把生成图当观测。作者用 8×A100 80GB、global b640 调视觉 CLIP，扩散参数冻结；“没有原配对文本”不等没有生成模型先验或语义条件，dense recap 与条件形式也有影响。MMVP-VLM、LLaVA 和视觉分割表中细节收益不能抹平若干指标退步；多个零样本集的保留也不证明所有分布无损。只记录训练分工，不作为常驻推理组件。

### [AutoScale](https://arxiv.org/abs/2407.20177v1)

§3、§4 / 图 3：DDO 以留出损失做域权重的双层优化，再按累计训练 tokens 拟配比；774M decoder 的 0.3B/1.2B 互换权重实验有真正的预算交叉对照。3B-token 下游任务、验证困惑度和 110M BERT 的曲线是不同证据；不把 proxy loss 当全部能力，或把达到阈值更早按通用 GPU 账单计。报告列明训练硬件，proxy 搜索、拟合和最终训练全部支出依设置；固定域标签、小规模模型及所选预算之外需重做验证。

### [MindSearch](https://arxiv.org/abs/2407.20183v1)

§2 图 1–3：planner 决定分支及结果依赖，searcher 分担摘要与局部证据；可并行的是独立节点，后继仍依赖父节点查询与结果。不把代码形式本身当自治可靠性。§3 表 1/图 4 有 Bing 支持下的封闭 QA 对照与 100 问、5 人评审的开放 QA；商用系统的人评不能配平搜索栈、提示或调用预算，单题几百网页的吞吐说明不是并发/尾延迟。文中亦观察子模型只见局部上下文会漏信息；生产上要回读证据，不能视生成摘要为事实真值。和 [窗内公开仓快照](https://web.archive.org/web/20240730054406id_/https://github.com/InternLM/MindSearch)是同家族，不并列计数。

### [Model Agnostic Hybrid Sharding](https://arxiv.org/abs/2407.19775v1)

§2.2、§2.5、§5.1 表 1–2：分层部署与硬件/链路条件共同决定放置。表 2 固定为六节点、Llama-3 8B 与 Mixtral、3 台原文标为 Nvidia L24、另 3 台 GTX 1650；扫 RTT/带宽、batch 与 64/1024 两种长度列，生成 steps/s 和聚合 tokens/s 方向可不同。表 1 的部分 8 bit 压缩任务准确率差是另一个对照；不把它当等质量端到端延迟，也不把整个技术组合当可分离的路由收益或可信执行安全证据。精度、端到端等待/并发和 SLO 没有充分配平。

### [MMAU](https://arxiv.org/abs/2407.18961v1)

§4–5、表 7 与附录表 9：保持题目条件下分别替换 planner 或给 oracle 执行结果；数学题中 Llama-2-70B 在不同计划输入下的结果差，以及 DS/ML 切片中 oracle execution 与自执行的差距，说明总答案得分不能定位瓶颈；oracle 不是部署可得输入。表 8 v1 自报 distractor 切片因过滤多了 2 例，因此不采用该细项数值。20 项离线测试、模型 API 支持差异和任务受限都不能推出在线工具可靠性；报告不混用 v2。

### [Theia](https://arxiv.org/abs/2407.20179v1)

[精确正文](https://arxiv.org/html/2407.20179v1) §3–4、表 1–3、图 5：同一学生 encoder 的空间 token 经不同浅层 translator 对齐各教师；各教师通道先按 ImageNet 训练分布归一，translator 只用于蒸馏。固定 Theia-T、MuJoCo 子集对照中，全部五教师不如只蒸馏 ViT-H；去掉部分教师可持平或改善，不能用教师数证明互补。真实机器人行为克隆的任务、训练和试验次数按表 2 另算，Toy-Microwave 切片不是统一优胜；仿真与实机结果不能混加。须计所有教师特征生成、学生训练及每种 policy 适配，视觉 MAC 不等完整部署时延或动作安全。

### [ML-Mamba](https://arxiv.org/abs/2407.19832v1)

[精确正文](https://arxiv.org/html/2407.19832v1) §3.3 与 §4.4 表 6–7：改变量不只是把 LLM 换成 SSM；把视觉二维特征先在 connector 内作 selective scan，再给因果 Mamba-2。固定 DINOv2+SigLIP 与 2.7B 主干时，MSC 对 MLP 的局部改善有对照，双向与交叉扫各有反侧（表 7 的 TextVQA、POPE 略偏交叉扫）。§4.3 表 3 的速度来自单 A100 PCIe 80GB、单例同题、目标 256 输出，其他模型的图像分辨率、encoder、视觉 token 数不同，不把它归因于扫描或线性主干一项；训练、双视觉编码及 connector 均计费。

### [Improving Retrieval Augmented Language Model with Self-Reasoning](https://arxiv.org/abs/2407.19813v1)

[精确正文](https://arxiv.org/html/2407.19813v1) §3–4、§6 表 2 与图 3–4 分开训练文档相关性、选可引用片段，再从轨迹生成答案。13B 阶段消融中删证据选择、相关性或分析分别导致相应任务下降；随机换入不相关文档后各模型仍掉分。文档资格、引用和事实正确不是同一输出；对 ASQA 部分支持的引用，自动 NLI 与人评判法不同。GPT-4 生成轨迹和筛选质量都付费，人工标签并非全流程提供；不把消融当独立部署可靠性、引用充分性或通用 retrieval 概率校准。

### [Polynomial Regression as a Task for Understanding In-context Learning](https://arxiv.org/abs/2407.19346v1)

[精确正文](https://arxiv.org/html/2407.19346v1) §3、§4.1–4.3 图 2–4：小 GPT-2 风格模型在 Chebyshev 多项式族做上下文回归，和多项式/岭回归比；保持任务与验证协议，把自由系数钉住改变先验宽度。50-pair soft prompt 在零固定系数条件可比未适配基线更差，缩窄分布时变好；有利的样本范围外仍可能退回旧行为。样例覆盖和函数先验不同，不能译成任意真实语言任务的 alignment、上下文学习算法同一性或安全结论；只保分布宽窄与样例支持的实验边界。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言；用户暂停的腾讯混元及不可分材料、指定 OpenReview 家族及替代入口和 AI for Science 不访问、不恢复。

- **终态保留，FreeLong [2407.19918v1](https://arxiv.org/abs/2407.19918v1)**：原榜可证明本窗 arXiv 首版，但[作者仓](https://github.com/aniki-ly/FreeLong)回顾明确称项目页和论文六月已可访问；[最接近的回放](https://web.archive.org/web/20240730173128id_/http://yulu.net.cn/freelong/)在北京 07-31，链接到同 arXiv 家族，不能确定六月哪天、原稿内容，或 07-30 有什么实质增量。只在取得可带日期的六月正文/项目快照，或作者给出可校验版本对应、07-30 差额时重开[日期核对](../_sources/daily-20240731/DISCOVERY.md#日期冲突与覆盖边界)；目前不作正证、不进入 Books。
- **归档终态保留**：Z.ai、Baidu、MiniMax 的官方历史入口仍有限；Anthropic 未见可恢复的完整 Research 日目录，Seed 可见列表少于官方接口计数。本窗报告只覆盖已取得条目与具名核对；取到对应日期原件、可校验历史发布目录或确切相关的当窗线索后，只补受影响项。静态论文与快照核验没有独立性能复现。

## 6. 复核

复核者：本次任务主代理（独立于 jul31 作者）。
结论：通过

核对了当窗原榜、24 个 arXiv 身份和 SAM 2 的首方正文，复查 25 家族的准入、审阅深度与具体处置。独立校准后只扩查四条已指出可能有误排风险的机制：多教师并非越多越强、视觉序列的扫描与底座不是同一变量、RAG 的子任务可定位而非总分证明、软提示效果依赖训练先验。抽查排除中的两项局部修订（Packing 和幻觉分层）、旧稿、赛事管线、综述和 narrow serving 提议；不把范围外条目的抽查当全榜全文验收。保留 FreeLong 代理日期冲突及历史源缺口；仅按实际纠错、公式和旧版对照采用两项重要修订，未混用其他版本。Ch23 初版交互状态与 Ch35 分片地址的实际写入分别独立核过原始实现、正文及上下文；SAM 2 后发 arXiv 只回指证据位置，不作当日本体。V3 结构校验独立通过。
