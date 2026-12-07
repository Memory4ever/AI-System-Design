# Daily Research — 2024-11-23

**规范：** V3
**窗口：** 2024-11-22 ～ 2024-11-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:16:00+08:00

## 1. 结论

当天最有用的是两个“比较单位错了”的反例。模型加载侧，Meta 的 SPDL 对照表明，较少启动及跨进程交付开销，并不保证多 worker 的热态供数也更快。跨语言训练侧，等 UTF-8 字节不等于等内容；按平行内容的字节比例调整数据量后，原实验的形态组差异没有达到显著，但这不是语言等难的证明。前者已进入 Ch27 的数据流水取舍，后者已进入 Ch11 的计量口径。

DiT 的相邻去噪步相似度在模型、层和张量之间并不一致；视频分类中，训练时用真标签构造的 token 重要性又不能直接移作推理时的信号。两者都支持保留便宜、可复现的基线和重新校准，不支持把激活距离或 FLOPs 换算成服务加速。

三段 arXiv 历史公告是发现原件，不是候选队列。主题筛选、首公开去重及修订差异核查后，本窗有 14 个材料家族：8 个 arXiv 首发、5 个重要修订、1 个机构技术披露；5 项标准审阅、9 项深入审阅。Books 整合 2 项，另 2 项已有具体覆盖，10 项仅报告。未复现实验；外部保留范围见 §5。

## 2. 来源覆盖

实际入口、官方日期、筛选样本和终止点见 [当日来源记录](../_sources/daily-20241123/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的 UTC 11/21 至 12/04 日期夹点；前者的 red-teaming 文章及后者的资讯都不属本窗 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 11/20 历史榜](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research) 与 [News 11/22 历史榜](https://web.archive.org/web/20241122192428id_/https://www.anthropic.com/news)；11/22 [AWS 合作](https://www.anthropic.com/news/anthropic-amazon-trainium) 只确认合作及拟优化方向，未披露可采用的 kernel、训练系统或对照 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind 2024-11 归档段](https://deepmind.google/blog/page/8/) 与 [Google Research 2024 Blog](https://research.google/blog/2024/) 的 11/21、11/25 夹点，补公开论文的模型/系统题摘。11/22 [回归条目](https://deepmind.google/research/publications/135718/) 是日期级论文目录，所链接稿不在本窗 arXiv 公告；Google Research 的长视频 MAE 是早稿同核 | 已检查 | 论文主目录不提供目标日的全量历史快照；不把搜索当完整目录 |
| SRC-META-AI | [AI at Meta Blog 第 11 页](https://ai.meta.com/blog/?page=11) 的 11/19–12/02 日期段，加 [官方 SPDL 技术页](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/) 及定点公开仓历史；1 项当日技术披露 | 已检查 | 无 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) 的北京时间 11/15 长上下文至 11/28 QwQ 日期夹点，无本窗条目 | 已检查 | 无 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/) 的历史发布、[11/20 R1-Lite](https://www.deepseek.com/en/news/r1-lite-preview/) 与 DeepSeek-V2/Coder-V2 公开仓窗内发布和主线提交；无本窗技术原件 | 已检查 | 无 |
| SRC-MOONSHOT | [官方平台博客](https://platform.kimi.com/blog) 与 [历史发布记录](https://platform.kimi.com/blog/posts/changelog) 的 2024-09-30 至 2025-01-13 日期段，辅以 [MoonshotAI](https://github.com/MoonshotAI) 相关公开项目定点核；未发现本窗研究正文 | 已检查 | 按已公开的平台记录和项目范围，不覆盖未归档产品通告 |
| SRC-TENCENT-HUNYUAN | 用户暂停该源及不可分材料；未调用入口、未走替代检索 | 受阻 | 按授权暂停，不作为覆盖或零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 先查；当前历史页不能回到本窗。定点查 [公开发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4) 仓与 [11/28 AutoGLM 公告](https://www.zhipuai.cn/en/news/68)，均未取得 11/22 同期目录 | 受阻 | 缺 2024-11-22 原始 Research/官方技术发布目录历史切片 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 与 [Research/Blog](https://seed.bytedance.com/en/research)，2024 英文目录按日期降序，论文首屏已越过 11/22（11/26 和 11/20），核博客第 20 游标无英文项；DSTC 11/20 核心技术提案与 11/22 arXiv 论文分开，未重复收录 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 与[百度千帆官方历史日志 2024-11 段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)；11/22 实为[预置模型详情](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Zm3xtbrig)及[版本查询](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/gm3xu1hj6)消息。定点查公开模型仓当窗发布和提交 | 已检查 | 现 ERNIE 站无同日原首页，不把产品接口变动写成训练/推理研究 |
| SRC-XIAOMI-MIMO | [官方历程](https://www.mi.com/global/about/) 指向 2025 年首次 MiMo 基座发布，与 [MiMo 仓](https://github.com/XiaomiMiMo/MiMo) 2025-04 的历史相符 | 不适用 | 目标窗尚无此公开研究入口 |
| SRC-MINIMAX | [全球 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[News](https://www.minimax.io/news) 与 [MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01) 有界追溯，最接近的旧中文新闻快照在 12 月；未取得 11/22 同期技术目录 | 受阻 | 缺能排定目标日的 2024-11 原始研究列表；非零命中判断 |
| SRC-ARXIV | [当期官方新榜原件](https://web.archive.org/web/20241122025103id_/https://arxiv.org/list/cs/new)，页面抬头为周五 11/22；362 新投、60 交叉、247 替换。按注册表的分类与主题切片，仅有相关线索才读完整题摘或差异；全三段停止，无 Catchup | 已检查 | 受暂停的线索不追查；未声称全学科召回 |
| 补检：[OpenReview](https://openreview.net/) | 仅核有具体同核早稿线索的发布日，不把 `cdate` 或二次收录当首发 | 已检查 | 同核排除见当日记录 |
| 补检：[DataCite](https://commons.datacite.org/) | 仅核 Google 回归索引链接的精确 arXiv DOI，不把登记时间冒充作者页面发表时间 | 已检查 | 无 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Unveiling Redundancy in Diffusion Transformers (DiTs): A Systematic Study](https://arxiv.org/html/2411.13588v1#S4) | 2024-11-22 | 不同 DiT、层和载荷的相邻步冗余分布不同，固定复用计划不能跨模型直接继承；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的 diffusion trajectory cache |
| [Principles of Visual Tokens for Efficient Video Understanding](https://arxiv.org/html/2411.13626v1#S3) | 2024-11-22 | 随机基线和真标签 oracle 检验视觉 token 排序；有效的离线 importance 不等于可部署信号；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#先定义选择信号及其可得时点) |
| [On Generalization Bounds for Neural Networks with Low Rank Layers](https://arxiv.org/html/2411.13733v1#S4) | 2024-11-22 | 有限 rank／谱范数网络的复杂度上界可以避免各层 rank 因子相乘；2 + 1 + 2 = 5 | 标准完成 | 仅报告：适用所定义函数族的上界，不是 LLM 或 LoRA 的泛化机制实证 |
| [A Framework for Evaluating LLMs Under Task Indeterminacy](https://arxiv.org/html/2411.13760v1#S4) | 2024-11-22 | 单参考准确率可以漏记合理答案，按已知歧义比例或经审题集改报区间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：区间仅合成验证，Ch66 已区分合法多解释与打分错误 |
| [InstCache: A Predictive Cache for LLM Serving](https://arxiv.org/html/2411.13820v1#S3) | 2024-11-22 | 将答案缓存从只回收已见请求改为离线预测可重复请求并按键 exact-match；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态语料与单请求证据，未改变答案缓存身份、权限及冷数据边界 |
| [Interactive and Expressive Code-Augmented Planning with Large Language Models](https://arxiv.org/html/2411.13826v1#S2.SS3) | 2024-11-22 | 可执行子计划在交互解释器内逐步消费环境结果，区分错误回填与一次性程序生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实验支持有限分解接口，未新证授权、回滚或生产安全 |
| [DRPruning: Efficient Large Language Model Pruning through Distributionally Robust Optimization](https://arxiv.org/html/2411.14055v1#S3) | 2024-11-22 | 裁小模型时按参考损失差动态调整训练域权重，不让全局平均掩盖尾域的性能回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：域权重是局部优化手段，不是压缩后各域最低质量保证 |
| [Why do language models perform worse for morphologically complex languages?](https://arxiv.org/html/2411.14198v1#S6) | 2024-11-22 | 形态切分指标不能解释已观察差距；跨语言相同字节数未控制相同内容曝光；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [章节](../../../../books/part-02-model/11-tokenizer.md#当-token-进入-scaling-contract比较单位必须回到信息量) |
| [Introducing SPDL: Faster AI model training with thread-based data loading](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/) | 2024-11-22 | 公开仓早已有线程路线；当日文章分别测冷启动和热态，给 GIL、进程传输、原生 media ops 的适用边界；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DATA` [章节](../../../../books/part-04-training-system/27-data.md#streaming-与随机性) |
| [Repurposing Language Models into Embedding Models: Finding the Compute-Optimal Recipe v2](https://arxiv.org/html/2406.04165v2#S4.SS5) | 2024-11-22 | 重要修订：在不同模型家族检查前文 embedding 微调 compute-fit；不重复评分 | 深入完成 | 仅报告：外部家族均在约 2B，未证处方普适 |
| [Semantic Equitable Clustering: A Simple and Effective Strategy for Clustering Vision Tokens v2](https://arxiv.org/html/2405.13337v2#S4.SS2) | 2024-11-22 | 重要修订：将 vision encoder 的均衡聚类前移到 VLM 接口，新增与等视觉 token 预算连接器对照；不重复评分 | 深入完成 | 仅报告：单个 VLM 家族的压缩对照不建立运行时策略 |
| [Is Less More? Exploring Token Condensation as Training-free Adaptation for CLIP v2](https://arxiv.org/html/2410.14729v2#S3.SS2) | 2024-11-22 | 重要修订：将历史低不确定性视觉表示纳入在线 token 选择和合并；不重复评分 | 深入完成 | 仅报告：受数据流、伪标签与域变化约束，未验证通用缓存策略 |
| [Coarse Correspondences Boost Spatial-Temporal Reasoning in Multimodal Language Model v2](https://arxiv.org/html/2408.00754v2#S4) | 2024-11-22 | 重要修订：新增开放 VLM 训练／推理插入同一实例对应关系的切分实验及域外对照；不重复评分 | 深入完成 | 仅报告：有限任务的读入方式证据，非跨视角追踪或 3D 真值保证 |
| [Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM v3](https://arxiv.org/html/2411.00774v3#S3.SS3) | 2024-11-22 | 重要修订：语音输出表新增 pre-network 的分支内对照，避免将全部收益归 prefix；不重复评分 | 深入完成 | 仅报告：新证据是单说话人输出文字一致性，不是双工质量或延迟 |

## 4. 证据与知识整合

### [Unveiling Redundancy in Diffusion Transformers (DiTs): A Systematic Study](https://arxiv.org/html/2411.13588v1#S4)

v1 §4.1–4.6，Figs. 2–10：对七个图片／视频 DiT 的指定层测相邻步 K、V、Attention 输出的 L1 差异；SD3 近 U 形，FLUX.1-dev 带中段尖峰，Open-Sora 的 Attention 与 K/V 也不是同一曲线。步数变动主要在 FLUX.1-dev 检查，调度器变动只在可换的模型上检查；Mochi-1-preview 只用 100 条 prompt，而不是其余多数模型的 1,000 条。跨模型分辨率、采样默认值、深度和训练都不同，不能归因于一个架构开关。激活差异不是有误差界的替换策略，本文没有同质量全链路延迟/GPU、精度、batch 或并发 SLO 对照可供外推。Ch24 已明确把 model/sampler/conditioning、敏感度和 staleness 纳入误差预算；不用重复写成理论保证。

### [Principles of Visual Tokens for Efficient Video Understanding](https://arxiv.org/html/2411.13626v1#S3)

v1 §3–4.3、§5.3，Fig. 2 与 Tables 3、6：SS-V2 的 VideoMAE 同预算比较里，随机抽样与多种 motion/saliency/attention heuristic 相当或更好。用真实类别反传作 oracle，50% 预算 Top-1 为 78.52；改用模型预测类别后同预算掉至 70.00（完整 VideoMAE 为 70.50）。LITE 另训轻量选择器，推理不读取真标签；换 TimeSformer、压到较小保留比时性能下降。测的是 16 帧动作分类、两段时间 clip/三空间 crop、3090 设置下的 Top-1/FLOPs，不是通用 MLLM 任务或端到端时延；精度协议与并发 SLO 未披露或不适用。Ch23 已把可得的选择信号及等预算随机对照放在同一论证，oracle 的具体退化保留作日报反面样本。

### [On Generalization Bounds for Neural Networks with Low Rank Layers](https://arxiv.org/html/2411.13733v1#S4)

v1 §2–4：在有界输入、适当 Lipschitz 激活、逐层给定谱范数与秩约束的函数族上，用 Gaussian complexity 的链式控制代替简单逐层相乘。得到的表达式仍依赖层宽、深度、谱范数乘积和样本量；在固定这一约束族时少了 rank 随层连乘，不是说所有网络的泛化误差随深度不增长。没有真实 LLM 参数、训练预算或运行对照；也不支持把全量权重秩约束换成只对增量矩阵的 LoRA 结论。

### [A Framework for Evaluating LLMs Under Task Indeterminacy](https://arxiv.org/html/2411.13760v1#S4)

v1 §§3–4、Fig. 2 与 Limitations：有效答案集合是至少一种合理解释下的正确答案；一份经核有效的单 gold 只给有效集合准确率的保守子集。知道歧义比例可给区间，知道哪些题存在歧义则可将界缩到对应子集。合成实验给出的 partition interval 更窄；按低标注一致率找歧义只是启发式，人或模型可能共同误判，不能替代裁决或当作实证置信区间。原判定仅强制选项，开放答案需要另行定义集合成员及评估者。Ch66 已区分合法多解释与 scorer 错误，本次仅留这一局部区间构造。

### [InstCache: A Predictive Cache for LLM Serving](https://arxiv.org/html/2411.13820v1#S3)

v1 §§3–4、Fig. 5/6、Table 1：用领域命令训练预测模型，按负对数似然预算离线枚举命令并生成答案；线上对实际命令做哈希 exact-match，不做近义召回或 KV 重放。LMSys 约 425 万条、4.5 GB、51.34% 命中；ShareGPT 更长/重复较少，命中低。vLLM、Llama3-8B-Instruct、单 A100、1,000 条逐条发送、约 200 个输出 token 测平均 token 时延；最高近两倍不是并发吞吐或 p95，下游 SLO/精度细节未披露。离线填充可能用到最多 64 张 A100/A6000；大缓存的填充时耗未在主表列全。必须分开预造成本、分布漂移和答案在当前模型/策略/会话下是否仍有效；原实验不能为跨租户/多轮语义等价作证。

### [Interactive and Expressive Code-Augmented Planning with Large Language Models](https://arxiv.org/html/2411.13826v1#S2.SS3)

v1 §§2.2–3.3、Table 4 与 Limitations：用 REPL 保存程序执行状态，子任务可以设独立的上下文并把工具/错误反馈送回；执行后的反馈不同于在文字中预测整份脚本。WebShop 25 题消融内，同 GPT-3.5 配置去掉子任务 REPL 后成功率从 52% 到 24%，保留子任务但去掉示例时为 28%；有示例的 GPT-4o-mini 正常版与有误示例版也不同（44% 对 40%）。ALFWorld 对照中的 THREAD 同样能动态分解；因此差值不能都归解释器，少量题、示例质量、模型与步数也限制归因。对外状态回滚和工具权限未验证，不能将任务成功率当安全证据。

### [DRPruning: Efficient Large Language Model Pruning through Distributionally Robust Optimization](https://arxiv.org/html/2411.14055v1#S3)

v1 §§3.1–3.3、§§4–5、Limitations：裁掉结构容量后，用各域当前损失相对参考损失的差更新采样关注，同时动态估算参考值和数据比例；不是简单提高原始损失最大的域权重。比较 Sheared Llama 等裁剪/继续预训练基线，有移除动态基准的消融；§5.3 的迁移反侧是，裁剪后再预训面对分布变化仍弱于从未裁大模型开始的对照。覆盖有限起始模型、域集合、剪枝程度和训练预算；额外估计/混合控制付费。结果是域性能、PPL 与 downstream/SFT 的条件对照，不是任意模型的部署时延或最差域 guarantee。

### [Why do language models perform worse for morphologically complex languages?](https://arxiv.org/html/2411.14198v1#S6)

v1 §§4.3、5.3、6.1 及 Limitations：MorphScore 对实际标注的边界显示黏着语切分对齐率更高，且与这里的 PPL 未呈显著联系；CTC 的压缩也不能解释该差距，Rényi 熵只解释小部分。Goldfish 是另一组按内容匹配 UTF-8 比例配置训练数据的模型；原有形态组差距在该组不显著，两个组的均值并非完全相同。语言注释、训练语料与 tokenizer 构建非同一变量控制，研究不证明零因果差、任意语言对等比例或通用文本/下游质量。新增的是跨语言比较的预算计量，已经写到 Ch11 Scaling Contract，接在 byte/BPB 解释之后。

### [Introducing SPDL: Faster AI model training with thread-based data loading](https://ai.meta.com/blog/spdl-faster-ai-model-training-with-thread-based-data-loading-reality-labs/)

作者原日期标 11/22；[10 月仓内说明](https://github.com/facebookresearch/spdl/blob/e215941784896b096d2dd99352823e93141475f6/README.md)已写线程式加载，当日采用的是新增技术对照，不是首个公开实现。Architecture、Media processing、Performance：后台 async loop 组织各阶段和线程，使用不持 GIL 的 media ops，避免中间逐样本 tensor 并直接填可用于 H2D 的 pinned batch；保留仍需进程的变换。作者使用本地 ImageNet JPEG、PyTorch forkserver ＋ TorchVision 默认 I/O，独立报告冷启动和 steady state；高 worker 的热态进程基线有优势，线程与媒体算子不同，不能拆出仅换线程的因果幅度。H100、TorchVision ViT-B/16、bf16、编译是模型评估，不是训练迭代；无网络存储条件、不拿图片吞吐代替 end-to-end train step。已将这两个判定和安全外退路线放进 Ch27 的 Streaming 与随机性。

### [Repurposing Language Models into Embedding Models: Finding the Compute-Optimal Recipe v2](https://arxiv.org/html/2406.04165v2#S4.SS5)

原事件为 [v1](https://arxiv.org/abs/2406.04165v1)。v2 新增 §4.5 Fig.7、Appendix A：用较小 Pythia 的实验拟合，另测被留出的 Pythia-2.8B 与 Gemma 2B/Gemma 2 2B，比较实测和预测 contrastive loss。不同家族可以接近拟合趋势但有偏差，不是跨架构等效；两个 Gemma 仅一个容量带，未在任意下游检索/生产 SLA 验证，FLOPs 口径也不等实际 wall clock。候选采用新增验证，而不把 v1 已有的全量微调／LoRA 预算分区重作新机制。

### [Semantic Equitable Clustering: A Simple and Effective Strategy for Clustering Vision Tokens v2](https://arxiv.org/html/2405.13337v2#S4.SS2)

[v1](https://arxiv.org/abs/2405.13337v1) 已有 ViT 分组；v2 §3 与 §4.2 Tables 8–10 新把分组后同位置的 token 合并，给 LLaVA-1.5 作为视觉—语言 connector，和原全量 MLP、resampler、pooling、EViT 作固定接口比较。较少 token 的版本不能强签各切片全胜，训练/连接器同时改变且跨模型表不匹配；sort、cluster、可能的重训与位置载荷成本不能从 token 数抹掉。保留该接口的局部对照，不拿它替代 Ch23 的证据预算论点。

### [Is Less More? Exploring Token Condensation as Training-free Adaptation for CLIP v2](https://arxiv.org/html/2410.14729v2#S3.SS2)

[v1](https://arxiv.org/abs/2410.14729v1) 的同图内选择／合并已存在。v2 §§3.2–3.4 加入按类别维护历史低不确定性 CLS 的 reservoir，用域信号参与 cross-head 剪枝和合并；§4.3 消融与限制段区分历史原型和纯图像内部凝聚，剧烈域差的非中心目标仍可被干扰物压过。测试流依赖到达顺序和伪类别，训练免更新不等于无在线状态、重置、匹配或计算。CLIP 零样本分类和 GFLOPs 不是多模态生成服务、绝对墙钟或吞吐。

### [Coarse Correspondences Boost Spatial-Temporal Reasoning in Multimodal Language Model v2](https://arxiv.org/html/2408.00754v2#S4)

[v1](https://arxiv.org/abs/2408.00754v1) 的跨帧编号视觉提示非此次新增。v2 §4、Table 5 在同批 1.2M 微调数据上新增开放 LLaVA 对照：只改其中 ScanQA 数据是否带编号，并把训练期使用和训练＋测试拆开；SQA3D 不在训练，保留了一个有限域外对照。在训练但不在线标记也能改善该域外样本，不能反过来把全部收益归线上 tracking。身份关联仍会误跟/漏跟，插入标记、帧采样和额外跟踪有成本；QA 分数不证明正确空间重建或闭环控制。无独立数据/运行复现。

### [Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM v3](https://arxiv.org/html/2411.00774v3#S3.SS3)

[v2](https://arxiv.org/abs/2411.00774v2) 已有 frozen LLM 和 speech decoder 的 prefix 训练。v3 §3.3 Table 2 新增有/无 prefix 各自加 pre-network 的两行；例如 top-k=2 时，无 prefix 4.64→2.75%、有 prefix 3.65→1.69%，所以受测单说话人条件下无需把 CER 改善全部归 prefix。1,000 条合成语音由 Paraformer 识别后与文本比对，证的是这个输出读数；并非真人偏好、韵律、双工中断安全，也没有对每项 CER 配置重做端到端并发延迟。冻结主干的技术背景保留旧归属，不从新表泛推。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在所列授权或原件实际变化时定点重开。

- **腾讯混元固定源和不可分材料**：用户明确暂停，未检查，不查替代入口。只有授权恢复时，才对该固定源及受影响判断定点补查。另有单项暂停的发现通道不追查、不重定向；暂停不影响独立的 Google 官方材料。
- **智谱与 MiniMax 的历史目录**：当期固定目录无法恢复。可接受同日官方列表、给出目标窗口的版本化目录，或同期团队保留的官方日期切片；取得后从 §2 受阻行定点重开，而非重扫 arXiv。

窗外线索：Hymba、Do I Know This Entity?、LVMAE、Analogical Reasoning 的同核公共早稿、Seed 11/20 的 DSTC 技术条目，以及 NVIDIA Hymba 博客的独立日期事件见 [归属记录](../_sources/daily-20241123/DISCOVERY.md#具体日期与重复关系)。未将当日 arXiv 登榜变成重新首发。保留有限归属，不声称旧日已处理。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch11、Ch27 写后由独立于书稿写入者的日级作者核验。

结论：通过

核对官方 11-22 三段日榜与 14 项证据及处置，抽查早公开同核、领域例、综述和不能采用的风险范围。Hymba 早稿与 NVIDIA 带时区博客区分，DSTC 旧方法披露与当日论文分发不重复，SPDL 更早公开实现与 11-22 附加性能证据分开。书稿只补冷/热供数、进程与 GIL-free 条件，以及 UTF-8 预算不能代替等内容对照；核非写入者回读及两侧论证，不采形态因果、训练倍率或跨域泛化。V3 与空白检查另行完成。
