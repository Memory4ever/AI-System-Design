# Daily Research — 2025-05-27

**规范：** V3
**窗口：** 2025-05-26 ～ 2025-05-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:00:00+08:00

## 1. 结论

恢复了 [arXiv 2025-05-26 的官方 cs 公告](https://web.archive.org/web/20250526085937id_/https://arxiv.org/list/cs/new)（New 707、Cross 69、Replacement 399，均非候选数）。本窗限定范围内保留 59 个材料家族/工程变更：46 项原版研究、7 项重要修订、6 个上游公开合并事件；43 项标准、16 项深入。共享前缀可以省 prefill 或省存储，但只有 decode kernel 和批次能一起消费它，才会在该阶段省 K/V 读；数据曝光次数不能替容量×混合比例下的任务切片表现；公开测试的污染告警与其能力分需要分开解释。容量×配比的局部证据进入 Ch7，并通过独立写后复核；其他材料未作 Books 写入。首轮独立复核纠正了当窗漏项，复核已回读现行稿并通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [06-02 官方 Research Index 回存](https://web.archive.org/web/20250602152651id_/https://openai.com/research/index/) 与 [06-01 官方 News](https://web.archive.org/web/20250601095343id_/https://openai.com/news/)；两列首页最新研究/安全原件 05-23（o3 Operator 补充），再向前到 05-16 Codex；Responses API 05-21 非当窗。 | 已检查 | 目标相关日期切片无命中。 |
| SRC-ANTHROPIC | [05-26 官方 Research 回存](https://web.archive.org/web/20250526202001id_/https://www.anthropic.com/research) 和 [06-02 News](https://web.archive.org/web/20250602093602id_/https://www.anthropic.com/news) 验前后；News 05-28 董事会事项下接 05-22 Claude 4/agents API/ASL，非本窗。 | 已检查 | 查公开研究/发布切片，未见当窗新机制。 |
| SRC-GOOGLE-AI | [05-28 DeepMind Blog 回存](https://web.archive.org/web/20250528191233id_/https://deepmind.google/discover/blog) 目标相关顶部内容至 05-20 I/O；[06-03 Research Publications](https://web.archive.org/web/20250603014342id_/https://research.google/pubs/) 回存目录无法还原发布日切片。 | 已检查 | DeepMind Blog 无当窗事件；Google Pub 可见性受限；指定停查身份不扩查。 |
| SRC-META-AI | [05-28 官方 Blog 回存](https://web.archive.org/web/20250528130416id_/https://ai.meta.com/blog/) 顶部至 05-21；Research Publications 动态内容仅回不可用提示，日期定点检索未恢复当窗新项目。 | 已检查 | Blog 负结果不代表 FAIR 动态论文目录覆盖。 |
| SRC-QWEN | [05-29 官方旧博客回存](https://web.archive.org/web/20250529205847id_/https://qwenlm.github.io/blog/) 最新 Qwen3 04-29，QwenLong-CPRS 有 [作者原稿](https://arxiv.org/abs/2505.18092v1)，在本窗由 arXiv 去重。 | 已检查 | 未把后来的迁移站文案当首公开。 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates) 及 [DeepSeek-R1 仓库日戳切片](https://api.github.com/repos/deepseek-ai/DeepSeek-R1/commits?since=2025-05-25T16%3A00%3A00Z&until=2025-05-26T15%3A59%3A59Z)；R1-0528 明显窗外。 | 已检查 | 所查更新与该仓库限窗切片无命中；不声称所有宣传入口无发布。 |
| SRC-MOONSHOT | [06-17 官方中文 Blog 回存](https://web.archive.org/web/20250617080256id_/https://platform.moonshot.cn/blog) 顶部至 04-07；[组织库按创建日期](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=100) 从 CombiBench 04-28 跳至 Kimi-Dev 06-16；[Mooncake 当日提交](https://api.github.com/repos/kvcache-ai/Mooncake/commits?since=2025-05-25T16%3A00%3A00Z&until=2025-05-26T15%3A59%3A59Z) 涉及元数据查询节流、日志、已有配置接线及版本号。 | 已检查 | 未见协议/状态语义变化；非无提交。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停，全渠道未查。 | 受阻 | 仅用户解除才重开，该入口不算覆盖。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 日期切片、[GLM-4 仓库按日期](https://api.github.com/repos/zai-org/GLM-4/commits?since=2025-05-25T16%3A00%3A00Z&until=2025-05-26T15%3A59%3A59Z) 及官方当年回存。 | 受阻 | GLM-4 当日返回空；Research 回存落到 2026，发布说明未覆盖目标时段。 |
| SRC-BYTEDANCE-SEED | [06-06 研究页回存](https://web.archive.org/web/20250606054206id_/https://seed.bytedance.com/en/research) 顶部相关项到 05-21 MMaDA / 05-20 BAGEL；[论文目录回存](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers) 可取日期止于 05-31。SALMONN-omni 原文日期以 arXiv 公告核。 | 已检查 | Publication 的 05-26 旧页未恢复，不靠该目录声称无当窗预印本。 |
| SRC-BAIDU-ERNIE | [06-30 技术博客回存](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/) 当时仅 06-30 ERNIE 4.5；[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 日窗提交切片空，目标日期补检无新研究。 | 已检查 | 仍以本次可读的博客/仓库切片为限。 |
| SRC-XIAOMI-MIMO | [研究主页](https://mimo.xiaomi.com/) 可见 05-12 技术报告；[MiMo 原仓库](https://github.com/XiaomiMiMo/MiMo) 当日提交切片、公开 Releases 均空；名称日期补检没有定位当窗版。 | 已检查 | 不由原仓库推出所有后续同品牌项目覆盖。 |
| SRC-MINIMAX | [05-17 News 回存](https://web.archive.org/web/20250517204128id_/https://www.minimax.io/news)、[Speech-02](https://www.minimax.io/news/minimax-speech-02) 原条目 05-16、[MCP](https://www.minimax.io/news/minimax-mcp) 原条目 04-14、[MiniMax-01 仓库](https://github.com/MiniMax-AI/MiniMax-01) 当日切片空，六月前后目录恢复仍回落 05-17。 | 受阻 | 仅确认相邻原件与仓库范围；未取得跨本窗的五月完整发布段。 |
| SRC-ARXIV | [直接官方日榜回存](https://web.archive.org/web/20250526085937id_/https://arxiv.org/list/cs/new)，按[主题切片与日期核验](../_sources/daily-20250527/SOURCE_SCAN.md)查 New/Cross/Replacement，53 个原版/修订候选均定位到当日原榜；重要修订仅看差额。 | 已检查 | 局限于关注主题切片，不作全领域召回断言。 |
| SRC-LM-EVAL-HARNESS | [#3011](https://github.com/EleutherAI/lm-evaluation-harness/pull/3011) 合并触发，已读 worker 和结果汇总 diff。 | 已检查 | 非实机复现或 release。 |
| SRC-TENSORRT-LLM | [#4615](https://github.com/NVIDIA/TensorRT-LLM/pull/4615)、[#4621](https://github.com/NVIDIA/TensorRT-LLM/pull/4621) 本日 EP 运行时与 batch 正确性；已读相关文件 diff。 | 已检查 | 合并不等于随 release 发布；未跑上游测试。 |
| SRC-LLAMA-CPP | [#13800](https://github.com/ggml-org/llama.cpp/pull/13800)、[#13786](https://github.com/ggml-org/llama.cpp/pull/13786) 同一 streaming 变更后的线协议和正确性；已读 parser、serialization 与测试 diff。 | 已检查 | 未执行运行或发布版兼容性对照。 |
| SRC-KUEUE | [#5309](https://github.com/kubernetes-sigs/kueue/pull/5309) 的 TAS flavor/topology 缓存，以及 controller 和 scheduler test diff。 | 已检查 | 合并，非发布版推广。 |
| SRC-JAX | 相关 [Mosaic GPU 提交](https://github.com/jax-ml/jax/commit/fae05bd8592b3508143179602b25dcd609a630b9) 05-26，[JAX 0.6.1](https://github.com/jax-ml/jax/releases/tag/jax-v0.6.1) 已于 05-21 发布，未见窗口内正式发布。 | 未触发 | 机制提交和 release 日期分开，提交不冒充当窗发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashForge](https://arxiv.org/html/2505.17694v1) | 2025-05-26 | 把共享前缀缓存带入 decode attention 的共读与分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测收益绑定原型与高共享树。 |
| [Data Mixing Can Induce Phase Transitions in Knowledge Acquisition](https://arxiv.org/html/2505.18091v1) | 2025-05-26 | 特定混合数据的事实提取随容量或配比出现阈值，而非平滑提升；2 + 2 + 3 = 7 | 深入完成 | 整合：WORLDVIEW-SCALING-LAW，[Ch7 数据质量与 D](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义)。 |
| [How Can I Publish My LLM Benchmark Without Giving the True Answers Away?](https://arxiv.org/html/2505.18102v1) | 2025-05-26 | 公开评测加入独立标签随机化，把超出理论无泄漏上界变成告警；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能代替能力测量或无污染证书。 |
| [SpecEdge](https://arxiv.org/html/2505.17052v1) | 2025-05-26 | 在边端 draft、中心 verify 的 token 边界上重叠网络与计算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：收益依赖 GPU、RTT、并发和成本假设。 |
| [SALMONN-omni](https://arxiv.org/html/2505.17060v1) | 2025-05-26 | 全双工对话把环境与自身软音频表示交织，改变 codec 注入与外部状态机依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：软表示不等于通用语音 I/O 合约。 |
| [LAPS-SD](https://arxiv.org/html/2505.17074v1) | 2025-05-26 | speculative 请求的可预测服务时间需要同时观测接纳率和输出长度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：原型队列结果不等于生产 SLO。 |
| [Scale-invariant attention](https://arxiv.org/html/2505.17083v1) | 2025-05-26 | 用尺度不变的 attention 权重质量/稀疏性约束长度外推；2 + 1 + 2 = 5 | 标准完成 | 仅报告：高斯近似与小规模测试尚不支持普适迁移。 |
| [ECHO-LLaMA](https://arxiv.org/html/2505.17331v1) | 2025-05-26 | 逐层冻结适配把独立 K/V 投影变成跨层共享，以控制架构转换代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：本次新增是转接的有限作者对照。 |
| [Direct3D-S2](https://arxiv.org/html/2505.17412v1) | 2025-05-26 | 让稀疏 SDF 表示和去噪 attention 共享空间分块，避免密集体素成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定图生 3D 网格，不替代世界状态模型。 |
| [PreMoe](https://arxiv.org/html/2505.17639v1) | 2025-05-26 | 用任务条件的 expert pattern 在内存约束下裁剪/选载专家；2 + 2 + 2 = 6 | 标准完成 | 仅报告：pattern 质量与不可见任务/生成分布直接相关。 |
| [Titanus](https://arxiv.org/html/2505.17787v1) | 2025-05-26 | 在线 KV 压缩需一起解决新极值、metadata 与搬运；2 + 2 + 2 = 6 | 标准完成 | 仅报告：芯片端吞吐是综合/仿真，不是 GPU 实机。 |
| [QwenLong-CPRS](https://arxiv.org/html/2505.18092v1) | 2025-05-26 | 在生成模型前加 query-conditioned 多粒度上下文压缩，区分选择证据与位置外推；2 + 2 + 2 = 6 | 标准完成 | 仅报告：压缩阶段必须和后端 prefill 同计。 |
| [Reward Model Overoptimisation in Iterated RLHF](https://arxiv.org/html/2505.18126v1) | 2025-05-26 | 多轮纠偏不能只更新 RM；历史偏好数据与 policy 初始化决定是否继承偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：控制 gold 奖励模型不是人类偏好。 |
| [TokBench](https://arxiv.org/html/2505.18142v1) | 2025-05-26 | 带文字/脸部尺寸切片的 codec 重建对照揭示通用分数遗漏的细节损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只能验重建通道的一类构念。 |
| [Lost in the Haystack](https://arxiv.org/html/2505.18148v1) | 2025-05-26 | gold span 独立充分仍会在较短时更难被干扰上下文利用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：这给检索 chunk 与聚合验收一个诊断轴，不是固定窗口处方。 |
| [WonderPlay](https://arxiv.org/html/2505.18151v1) | 2025-05-26 | 粗物理状态驱动视频细化，再将观测反馈给动态场景；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视觉动力学一致性不等于物理校准。 |
| [H2](https://arxiv.org/html/2505.17548v1) | 2025-05-26 | 当同构节点凑不齐时，在 PP 边界跨设备类型，对每段联合放置切层、TP 和重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：补充异构设备、链路和 batch 都绑定的实测。 |
| [Effective Reinforcement Learning for Reasoning in Language Models](https://arxiv.org/html/2505.17218v1) | 2025-05-26 | 小模型 on-policy rollout 的部分长尾阻塞可通过采样和更新路径改造缓解；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非同预算算法排序或一般 KL 建议。 |
| [L-MTP](https://arxiv.org/html/2505.17505v1) | 2025-05-26 | 注意力给定相同前缀时，把预测头位置从相邻改为跳步，并为不连续候选另做验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型的训练和本地策略结果不外推。 |
| [Co-Reinforcement Learning for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2505.17534v1) | 2025-05-26 | shared policy 的生成/理解先统一 RL 再按任务精炼，区分单任务收益与联合保留；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受统一模型、奖励组合及训练预算限制。 |
| [CosyVoice 3](https://arxiv.org/html/2505.17589v1) | 2025-05-26 | 语音 tokenizer 的监督信号和可微奖励分别改变音韵保真与 TTS 后训练 trade-off；2 + 2 + 2 = 6 | 标准完成 | 仅报告：WER 收益不能替代音色和人类主观感知。 |
| [Language models can learn implicit multi-hop reasoning, but only if they have lots of training data](https://arxiv.org/html/2505.17923v1) | 2025-05-26 | 在控制过的知识图式任务，增加 hop 数会同时压数据预算与必要层深，课程只能部分缓解；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成模板和有限 hop 不构成普适 scaling。 |
| [Planning without Search](https://arxiv.org/html/2505.18098v1) | 2025-05-26 | 不能训练 API policy 时，可离线训练 goal-conditioned critic 并在推理时修订步骤；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是新分工的有限对照，不是取消所有前瞻。 |
| [ProgRM](https://arxiv.org/html/2505.18121v1) | 2025-05-26 | 用轨迹对齐估计 GUI 步骤进度，暴露 outcome reward 与中间训练信号之差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对齐代理不等同环境真值。 |
| [First Finish Search](https://arxiv.org/html/2505.18149v1) | 2025-05-26 | 并行样本用最先完成停止，可减少串行等待，但不等于最少总 tokens 或全任务最佳；2 + 2 + 2 = 6 | 标准完成 | 仅报告：批并发、长度与正确率关系需重验。 |
| [LM Evaluation Harness #3011](https://github.com/EleutherAI/lm-evaluation-harness/pull/3011) | 2025-05-26 | vLLM V1 适配新增多进程 DP；资源拓扑成为复现记录的一部分；1 + 2 + 2 = 5 | 深入完成 | 仅报告：适配器兼容性变化。 |
| [TensorRT-LLM #4615](https://github.com/NVIDIA/TensorRT-LLM/pull/4615) | 2025-05-26 | 静态 EP 将逻辑专家与设备槽解耦；支持冗余槽，但权重驻留与路由语义必须一起改变；2 + 2 + 2 = 6 | 深入完成 | 仅报告：特定 executor 配置的上游合并事件。 |
| [TensorRT-LLM #4621](https://github.com/NVIDIA/TensorRT-LLM/pull/4621) | 2025-05-26 | chunked prefill 向生成转换依赖请求队列的阶段分组，不能只按 adapter 排序；1 + 2 + 2 = 5 | 深入完成 | 仅报告：本次纠正局部批处理不变量。 |
| [llama.cpp #13800](https://github.com/ggml-org/llama.cpp/pull/13800) | 2025-05-26 | tool-call stream 是需要按身份与增量重组的 wire contract；1 + 2 + 2 = 5 | 深入完成 | 仅报告：实现兼容修正，不证明跨供应者一致。 |
| [llama.cpp #13786](https://github.com/ggml-org/llama.cpp/pull/13786) | 2025-05-26 | tool parser 不应无条件进入普通流式回复，局部输入与工具声明决定解析分支；1 + 2 + 2 = 5 | 深入完成 | 仅报告：针对性崩溃回归，不是解析安全证明。 |
| [Kueue #5309](https://github.com/kubernetes-sigs/kueue/pull/5309) | 2025-05-26 | TAS 缓存要显式处理 Topology 和 ResourceFlavor 的到达/更新顺序；1 + 2 + 2 = 5 | 深入完成 | 仅报告：事件缓存正确性，不改变拓扑评分规则。 |
| [Continuous Memory for Vision-Language Models](https://arxiv.org/html/2505.17670v1) | 2025-05-26 | 检索后不一定重放 raw context，VLM 也可为同款读者编码连续 memory 向量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端到端时延与跨模型可移植性未证实。 |
| [AgentRR](https://arxiv.org/html/2505.17716v1) | 2025-05-26 | 区分可重放的低层 logged trace 与需要重新判断状态的高层抽象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能将记录与检查函数当形式安全证明。 |
| [Trinity-RFT](https://arxiv.org/html/2505.17826v1) | 2025-05-26 | 将训练、采样、经验缓存分离，并暴露交互轨迹和版本/陈旧度如何传给学习器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：是工作流接口的有限案例，不证明任意 off-policy 稳定。 |
| [The emergence of sparse attention](https://arxiv.org/html/2505.17863v1) | 2025-05-26 | 受控样本重复改变注意力形成速度与稀疏策略学习的轨迹，不只改变数据量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限回归/association，不视为普遍机制。 |
| [Tool preferences in agentic LLMs](https://arxiv.org/abs/2505.18135v1) | 2025-05-26 | 显示工具选择依赖声明文本的安全边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：防御性风险证据，不能替实际授权执行校验。 |
| [Over-Tokenized Transformer v2](https://arxiv.org/html/2501.16975v2) | 2025-05-26 | 重要修订：增加 speed analysis 的实测对照，把 FLOPs 与通信和 decode 分开；不重复评分 | 深入完成 | 仅报告：保留该配置的性能限定。 |
| [Optimizing LLM Training Using FP4 Quantization v2](https://arxiv.org/html/2501.17116v2) | 2025-05-26 | 重要修订：补入混合精度吞吐上界与量化估计器推导，精确约束理论加速；不重复评分 | 深入完成 | 仅报告：不以理论吞吐代实测。 |
| [CopySpec v2](https://arxiv.org/html/2502.08923v2) | 2025-05-26 | 重要修订：新增强 draft baseline 与接合结果，区分复用字串片段是否只是多付一次搜索；不重复评分 | 深入完成 | 仅报告：保留高词汇重叠工作负载。 |
| [Quantize What Counts v2](https://arxiv.org/html/2502.15075v2) | 2025-05-26 | 重要修订：重做 key/value 分配的理论表述与下游/后端对照；不重复评分 | 深入完成 | 仅报告：精度差异须先验证形状与质量，不写固定配方。 |
| [Hogwild! Inference v3](https://arxiv.org/html/2504.06261v3) | 2025-05-26 | 重要修订：新增共享 KV 的 GPU 推理实测和更广的协作控制；不重复评分 | 深入完成 | 仅报告：作者原型与同机通信环境的局部证据。 |
| [Activated LoRA v3](https://arxiv.org/html/2504.12397v3) | 2025-05-26 | 重要修订：扩展既有改造 vLLM 原型的测时范围，加入多任务适配对照；不重复评分 | 深入完成 | 仅报告：补实验条件，非生产可用标志。 |
| [Shallow Preference Signals](https://arxiv.org/html/2505.17122v1) | 2025-05-26 | 截断偏好对仍得分揭示 reward 与 DPO 对响应前段的依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把评估表现当真实人偏好只看开头。 |
| [Search Wisely](https://arxiv.org/html/2505.17281v1) | 2025-05-26 | 将过度搜索、不足搜索与内在可回答性分开监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：搜索奖励依赖知识边界标注与代理模型。 |
| [NeUQI](https://arxiv.org/html/2505.17595v1) | 2025-05-26 | 打破 PTQ 零点必须整数的初始化约束，暴露质量与 kernel 可执行性的区别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低 bit 误差改善不代表后端零代价支持。 |
| [Slot-MLLM](https://arxiv.org/html/2505.17726v1) | 2025-05-26 | 用连续 slot 对齐再离散量化，让对象属性成为可处理 token 而不只接受固定 patch；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受对象分解、数据与测量口径限制。 |
| [Resolving Conflicting Evidence in Automated Fact-Checking](https://arxiv.org/html/2505.17762v1) | 2025-05-26 | 互斥证据时检索更多不是充分条件；来源可信度标签改变融合结果，也引入偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态来源标签不能当事件的事实凭证。 |
| [Stable Reinforcement Learning for Efficient Reasoning](https://arxiv.org/html/2505.18086v1) | 2025-05-26 | 长度惩罚按同一题采样组的表现控制，过早压短推理会破坏答案质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：准确率与长度是两个轴，token 不是实测 latency。 |
| [SVD-Free Low-Rank Adaptive Gradient Optimization for Large Language Models](https://arxiv.org/html/2505.17967v1) | 2025-05-26 | 固定 DCT 字典而在各层选择与梯度相关的低秩列，改变投影基维护与质量的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部低秩优化器对照，不证明通用低秩训练节省。 |
| [Generalized Fisher-Weighted SVD](https://arxiv.org/html/2505.17974v1) | 2025-05-26 | 以 rank-one Kronecker 近似在 Fisher 加权压缩中保留部分相关性，而非只看单参数权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测校准与压缩路径，不拟合通用选择规则。 |
| [Reward Model Generalization for Compute-Aware Test-Time Reasoning](https://arxiv.org/html/2505.18065v1) | 2025-05-26 | 用有限预算内得到好路径的概率约束 PRM 设计，排序误差与搜索量共同决定结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不把稀疏代理或路径预算视为质量／墙钟保证。 |
| [Runaway is Ashamed, But Helpful](https://arxiv.org/html/2505.17616v1) | 2025-05-26 | 把 agent 自停或外部停止条件与任务推进、早退移交分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定受测模拟任务和步数预算，不代部署控制。 |
| [The Rise of Parameter Specialization for Knowledge Storage in Large Language Models](https://arxiv.org/html/2505.17260v1) | 2025-05-26 | 用等数量随机 MLP 向量对照检验针对性更新，而不是从跨模型相关性直接推因果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模概念和模型集合，不签发知识定位。 |
| [AdaReasoner: Adaptive Reasoning Enables More Flexible Thinking](https://arxiv.org/html/2505.17312v1) | 2025-05-26 | 由输入条件分解选择 reasoning 配置，分别验固定、平坦搜索与因子化方案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：配置空间和奖励内的测量，不证通用推理最优。 |
| [Distilling LLM Agent into Small Models with Retrieval and Code Tools](https://arxiv.org/html/2505.17612v1) | 2025-05-26 | 蒸馏同时考察学生可执行的工具轨迹与最终结果，教师轨迹匹配不等学生执行正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：为所测工具接口给出对照，不承诺通用小模型工具能力。 |
| [Rethinking Agent Design: From Top-Down Workflows to Bottom-Up Skill Evolution](https://arxiv.org/html/2505.17673v1) | 2025-05-26 | 观测过滤、搜索与经验细化的消融可分开检验技能累积，任务分数不足以归因任一环；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两个游戏基准的结构化对照，不推广在线技能积累或真实任务可靠性。 |
| [Position IDs Matter v3](https://arxiv.org/html/2409.14364v3) | 2025-05-26 | 重要修订：清晰拆分压缩 token 的位置布局，增加视觉和尺寸消融，并标出压缩率局限；不重复评分 | 深入完成 | 仅报告：位置设计依赖压缩目标，不推广成通用位置编码。 |
| [TransBench](https://arxiv.org/html/2505.17629v1) | 2025-05-26 | 将 GUI grounding 的跨版本、跨平台、跨应用迁移拆开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只测定位，不保证任务执行。 |
| [Automating Safety Enhancement for LLM-based Agents with Synthetic Risk Scenarios](https://arxiv.org/abs/2505.17735v1) | 2025-05-26 | 用模拟环境的安全轨迹训练与分层评估，暴露 tool-use 安全分数与环境覆盖的差；2 + 2 + 2 = 6 | 深入完成 | 仅报告：模拟评估不替执行时权限或外部验证。 |

## 4. 证据与知识整合

### [FlashForge](https://arxiv.org/html/2505.17694v1)

§4.1–4.3/Alg. 2–4：前缀树节点绑定 K/V 和共享它的 query 集合；块内执行部分 attention、块间按 query 合并归一化状态，不能把共享前缀变成共享输出；§5 按代价拆分深浅和形状不规则的树。§6 的作者测量用单 A100 40GB PCIe、CodeLlama-13B、FlashAttention 2.7.4 的 FlashDecoding、PyTorch 2.6/vLLM 0.6.6 和三次重复；默认是含 120k 长 root 的两层树，另变 batch、共享率与形状。1.9× 是所测 attention kernel 平均，3.8× 是特定条件端到端 TPOT 而非平均请求时延；batch 与前缀形状改变就重验，precision 和服务 SLO 不从图外补齐。§6.2–6.4 的拆分消融和 GPU 敏感性说明减少读量并不等比例变成速度。没有独立 kernel/生产复现。

### [Data Mixing Can Induce Phase Transitions in Knowledge Acquisition](https://arxiv.org/html/2505.18091v1)

§2–3/Fig. 1–5：Pythia 风格模型从头在 FineWeb-Edu 与按比例可控的 SynBio 混合，跨姓名、五类字段和模板以 greedy exact match 测局部事实。70M 的 SynBio-320k 及 410M 的 SynBio-1.28M 都显示配比阈值，但比例不恒定；后者在 r=0.2 多训 4× 后仍近零，Fig. 3 的 70M 长训扫描所示上限是 256B tokens，故结论是**所测预算**内多训未替代重新分配容量/配比，不是数学上永远学不到。Fig. 4 改学习率/日程/批量验证趋势；§4.2–4.4 下的 knapsack 类比以知识组的容量成本、频率收益和优化 loss 为前提，不是在真实 SGD 中证明显式选组。§5–7 的 PopQA/WikiBio/斜率任务检查方向，不识别统一阈值；高混合率可能损坏背景语料 loss（附录 B 同时含提早停止样本）。[WORLDVIEW-SCALING-LAW](../../../../books/part-01-worldview/07-scaling-law.md#数据质量改变d的含义) 原先讲混合会移动分布、应分切片；现于该段之后纳入两轴拐点观察和同配比加训练的反例，紧跟精确匹配与非重叠理论边界，再承接 raw/unique/effective token 的工程判断。协调者已对 Fig. 2(b)/5 与书稿实际写入、两侧衔接作独立写后核验。

### [How Can I Publish My LLM Benchmark Without Giving the True Answers Away?](https://arxiv.org/html/2505.18102v1)

exact-v1 §3/式 1 和附录 A：向一部分可替换的多正确表达引入随机标签，未看到该独立随机结果的决策者，其期望精确答案得分受 Bayes 上界约束。Fig. 3 比较原题与改造题在三代 Llama 的趋势；§4/Fig. 4/6、Table 1 对开源模型、若干任务及受控训练比较并以 5% 名义显著性检查。作者实验三 seed、8×A100-SXM4-40GB；不把超上界的一次有限样本结果无检验认定污染，需要按随机化协议和样本独立性校准告警（反复比较还要看整体假阳性）；低于上界也不能认证干净。收益是单列防御性漏测信号，代价是表达改写、人审和能力量表分离；不支持任意模型、评测协议或运行设置。

### [SpecEdge](https://arxiv.org/html/2505.17052v1)

§4 划分 edge draft 与中心 verification，边端用未确认 frontier 预先排下一轮 draft；不传整层 activation，且可重叠 computation 与 WAN。§5.2/Fig. 9 的三组消融说明只做拆分会空等／降吞吐，14B/1.7B 配对完整流水在同样测试下才抬高 server throughput。§5.1/§5.3/附录 C：A100/多个 RTX4090，Qwen3 32B/14B 对 1.7B/0.6B，SpecBench、每请求 tree budget 32，边端 GPU 数随并行请求给定；WAN 约 14.07ms，Fig. 12 对 32B 双侧延迟，低于约 50ms RTT 才胜作者 server-only 方案的 inter-token latency。2.22× server throughput、1.91×估算成本效率不是集群实算或总 GPU 数相同，边缘租赁成本、容量、故障与多租户权限域仍是边界；没有服务 SLO 或独立复现。

### [SALMONN-omni](https://arxiv.org/html/2505.17060v1)

§3.1–3.3 把环境、模型自身回声与生成回合通过固定时间块整理进单流软表示，Mamba 流式 encoder 与 synthesizer 仍存在，并非无音频子系统。训练使 backbone 决定听/说的动态转移。§4.3/§5.1–5.3 对比 implicit/explicit thinking 和 Moshi/Freeze-Omni：例如 TriviaQA turn-taking 为 92.8 / 37.1 / 72.0%，但换 Web Questions 时 99.6 / 76.0 / 99.8%，并非各任务都胜。语音 QA 来源含 TTS，AlpacaEval 由 GPT-4.1 与 Whisper 转写链评价；晚启动、打断/回声条件和自然对话控制是不同证据。数据、训练/推理成本与 codec 选择未全量控制，不能把一组比较归为单一软 embedding 因果。

### [LAPS-SD](https://arxiv.org/html/2505.17074v1)

§4 的两阶段调度在接纳率还波动时按 attained service 和多级队列限等待，稳定后以动态观测估计剩余服务再调度。§5/Fig. 5 用 L20 48GB、LLaMA-7B + 68M draft、10～50 请求，和只看长度的 LP-SJF、LAS 比均值；论文报告约 39% 的本配置平均降幅。对照要记长度预测误差、请求数量、抢占切换及 acceptance 估计费用；未用 tail SLO、线上流量、硬件和不同 draft 模型验证一般结论，precision 未从算法实验反推。

### [Scale-invariant attention](https://arxiv.org/html/2505.17083v1)

§3 的比例切分下总权重与注意力稀疏性希望都不随长度漂移，给高斯 score 假设下位置依赖的 logit 变换；这不是稀疏 kernel 或新增上下文记忆。§4 用 162M/304M GPT 风格模型在固定 FineWeb 顺序对比 p-RoPE、RoPE+Dynamic NTK、LogN、ALiBi（训练长度 4k/16k/64k）；所测短训长验 loss 优势，needle 指标与 LogN 可能同时饱和，不能用它判定全面长输入语义能力。§5/附录 J 明确小模型与假设适用限制。改动要训练 attention recipe，不是任意 checkpoint 无代价延长。

### [ECHO-LLaMA](https://arxiv.org/html/2505.17331v1)

§2/Alg. 1 让选定深层共用早层产生的 K/V（各 query 仍本层生成），已有 checkpoint 逐层适配而非一次重接所有层。Tables 1–3/附录 C、F：LLaMA 家族、V100/Ascend 910B、seq len 2048；相同 token 下给 loss，速度表的 BS、设备数与 OOM 有差别，不把吞吐最大值当同配方收益。1.1B 上的 test-throughput 结论与 train 77% 最大值不同。较大模型边际收益下降、YOCO 没直接对照，算上适配、验证与可能的精度代价，只保留局部跨层重接对照，不替 cache 生命周期或长序列实测。

### [Direct3D-S2](https://arxiv.org/html/2505.17412v1)

§3–4/Fig. 2–3：SS-VAE 保留稀疏 SDF 的空间位置，SSA 把局部 3D window、粗全局压缩和受分数选择的空间块合在 denoising DiT。Fig. 7 对 FA2 的前后向算子时间；Fig. 9–10 在固定 512³ 消融可见只保 window 有细节但全局表面不稳，选块比单加压缩分支有效。Table 1 跨分辨率训练，不把 GPU 数差当同任务/同质量训练倍速；§8 明确前向 top-k 排序成本，稀疏占比/选块方式改变要重验。VAE 的重建和图到网格质量也不是物理状态或动作一致性。

### [PreMoe](https://arxiv.org/html/2505.17639v1)

exact-v1 §3.1–3.3 用任务条件的 router score 汇出专家重要性，离线留代表任务 pattern，从第一层命中候选 pattern 再重构后续专家，避免让全部专家在当前设备常驻。§4.1–4.4 对比不同 pruning ratio，以及 GPQA 上等量随机选专家；8/16 下报告 TCESS 的 log-likelihood 评估占优，不同于开放生成任务。作者观察只用 query 不纳入 reasoning 输出的 pattern 可导致循环和不完整生成；裁剪后新领域、任务匹配、冷载带宽与原模型质量边界需验证。此处不引入该家族后续版本的 PEU。

### [Titanus](https://arxiv.org/html/2505.17787v1)

§3–4 把剪枝和量化安排在 KV 写入/回读之间；随历史上新极值出现追加分层参数，而不是反复重量化所有旧 token，以 metadata 和专用部件换少读写。§5 的 OPT-125M 到 13B 两种零样本任务，W8A8 主模型来自 SmoothQuant，单个 §5.2 对照再将 fp32 KV 压成 int3；LAMBADA/TruthfulQA 不能代表任意上下文质量。能效/吞吐引用 RTL、14nm 综合、CACTI/NVMain 与 cycle simulator 推算，不同于 A40/A100 上算法验证；不能当成生产 GPU 比较或硅片实测。

### [QwenLong-CPRS](https://arxiv.org/html/2505.18092v1)

§2/Fig. 2–3：独立 compressor 按用户任务多粒度保留上下文，批量并行处理固定窗口，再由 generator 读压缩后的文本；它不是生成器的 sparse attention 或存量 KV 无损压缩。§4.1/4.3–4.5/Tables 1–3/Fig. 7 的作者比较区分任务分数、压缩率、延迟：7B generator 置单 A100/vLLM，8,192-token window、压缩并行参数 5，比原 prompt、RAG(16K)、MInference；128K 的 3.47× 以本文 TTFT、模型和设置为限，不替线上 E2E 或 SLO。过分压缩/跨段信息选择损失必须和 compressor 运行算入，不依据题名声称无限。

### [Reward Model Overoptimisation in Iterated RLHF](https://arxiv.org/html/2505.18126v1)

§3.2/4.1 以迭代 RLHF 的偏好数据处理、奖励转移和 policy 初值作三轴；§5/Fig. 4–7 用 AlpacaFarm 控制偏好、proxy/gold 分离和多 seed 的 gold–KL 曲线。所测试验中，串联累计偏好数据并从 SFT reset 较少继承高 KL，最后一轮稳定；直接续前轮在过优化后可能没有自我恢复，插值在部分配置可继续改善。固定数据预算的采样对照与简单取最新都不能被更大 concat 的结果替代，RM size 70M/160M 与迭代样本费用也要绑；MMD 小不是 gold reward 高，后期收益递减，不能推广到真实人类偏好。

### [TokBench](https://arxiv.org/html/2505.18142v1)

§3–4/Tables 1/4：比较图像重建而非生成的 prompt follow，让 fine-detail text/face 区域在 256 等固定分辨率内做不同尺寸切片，以 OCR 和身份表征（非唯一像素指标）作补充。F8 vs F16、离散多 codebook 与连续 VAE 的比较显示常用整体指标漏检多数小字细节；加 230k 富文字图和 400k steps 的有限同协议消融显示数据亦影响，不把跨 checkpoint 差异只归给压缩。额外标注/评估、识别模型偏差与图到视频泛化分别计，不能从两类局部重建证明一般生成最优。

### [Lost in the Haystack](https://arxiv.org/html/2505.18148v1)

§2.2–2.4 使用 closed-book / gold-only / distractor-only 切开已有知识、单证据充分性及干扰；主实验同一任务下改变 gold 长度与位置，§3–4 检查干扰比例、答案词重复和领域。Q&A/数学/领域切片的同向趋势说明“短证据单看可判”不等同于混进上下文就可用，不从中推出脉冲式注意力机制。温度 0、固定 prompts、相关段位置/抽取构造、不同 API 版本与估计的 attention 归因限制外推；在线场景尚要把召回、排列、长度、最终任务成功和预算分开测。

### [WonderPlay](https://arxiv.org/html/2505.18151v1)

§3 区分初始 3D 重建、动作条件的粗物理求解和视频生成细化，回写场景缓解粗粒模型的材质/运动误差。§4.2/Fig. 7 的物理解算单独、带细化方案呈现不同烟雾视频，附录 A 验证变化，但视频质量与图像相似并不能替代质量守恒或真实接触动力学 ground truth。计算、方法对初始图与材质估计的依赖、多步回写漂移是开放边界；不从可视化支持长时闭环控制或物理精度。

### [H2](https://arxiv.org/html/2505.17548v1)

§4.2/4.3：每个 PP stage 仍用同类设备做 TP 与组内同步，跨类型只沿 PP，用不同切层/重算与通信路径平衡最慢 stage；HeteroAuto 先模型化算、存、网再找可行配置。§6/Table 7/Fig. 11 的 100B 训练吞吐应区别同 GBS 和相加 GBS：768 芯片 89.56% / 109.03%，1024 芯片 77.45% / 104.29%，分母是各同类系统吞吐相加，不能写成等质量、等费用超线性。§6.3/Table 9 固定 Exp-C-1 分别改 TCP/DDR、均匀 PP 和 activation reshard，边界压慢时不能只换通信库。供应商型号以原文匿名芯片及相对规格为界，未核长期收敛、线上故障/带宽竞争或复现。

### [Effective Reinforcement Learning for Reasoning in Language Models](https://arxiv.org/html/2505.17218v1)

§3–4/Tables 3/7 把快慢样本对采样时长与低信号更新分开；Qwen2.5-0.5B MATH 的 39h 到 6.6h 是该 GRPO 实现与 DASH 的作者对照，禁用 gradient filtering 的对照只差约 4%，不能把整段收益归给滤梯度。附录的 per-device batch=4 把滤梯度效果变到约 10%，说明配置重要；短输出、KL、PPO/PG 对照与训练温度、样本量、学习率、边界策略相互作用。硬件 A6000、最大 completion 2048、每 prompt 4 样本；模型家族与任务有限，不为更大模型用同样超参或删 KL 背书。

### [L-MTP](https://arxiv.org/html/2505.17505v1)

§3/§5 初期冻住原 backbone 适配跳步预测头，再整体微调；验证必须有中间位置补全和依赖检查，不把隔位高置信直接提交为连续 AR 文本。Table 1 对 Qwen2.5、Llama、Gemma 3～12B 对照 NTP 与相邻 MTP；部分 NTP/训练 recipe 也退，跳步不保证每个任务补回。训练/验证带额外头、数据和候选分支成本，附录 G 明确大规模未试；不是任意原模型零代价 lossless 加速。

### [Co-Reinforcement Learning for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2505.17534v1)

§3.2–3.3 在 unified policy 联合做看图理解和图像生成的 rollout，随后用任务条件不同的奖励再精炼；Table 3 对比 Cold-SFT、单阶段与组合，统一 RL 对两侧有收益，但两阶段相对已有训练在理解侧主要近似持平、图像侧更强。Table 5 各阶段样本组数 8/16、长度、KL 与 batch 不同，不能将跨指标汇总数称等预算协同定律；训练 rollout、生成奖励评估与各任务回归都计成本。

### [CosyVoice 3](https://arxiv.org/html/2505.17589v1)

§2.1/2.2 让 codec 监督保留除文字外的音频属性，再把可微 reward 放到 TTS 的训练路径；§5.3 与 Table 10–11 比 VQ/FSQ、不同 encoder 时 ASR 和部分副标签表现不同，不能只选一个 aggregate 分数。§5.4/Tables 4/5/7 有基于 WER 的同家族后训对照，也有说话人相似度下降；上百万小时数据、模型宽度与文本规范化配方不全可归为同一新机制。目标不是衡量 voice 克隆能力或覆盖任意语言/听感；训练与推理精度配置不外推。

### [Language models can learn implicit multi-hop reasoning, but only if they have lots of training data](https://arxiv.org/html/2505.17923v1)

§4–6/Fig. 4/6/8 的 GPT-2 风格模型在预设模板的 3–4 hop 大样本池当中，需要更多训练数据才能学会内部查找；阶段课程对四跳比直接混合显著省数据（例 ×5 vs ×100 为文中相对预算，不是通用量）。深度假设与层/位置 probe 应区别于真实模型内部唯一算法；没有超过四跳和真实长尾任务的对照，课程数据制备、训练与切片评价都计费。

### [Planning without Search](https://arxiv.org/html/2505.18098v1)

§4–5/Table 1 在冻结 policy 前提，离线从有目标和结果的轨迹学习 value，再反馈给 API 模型，让模型基于自然语言的评估候选修订行动。比较 WebShop/对话/Avalon 中直接 prompt、搜索和微调等策略，部分基线有不同先验与调用预算，不能把报告单决策时间推成总体训练/运行成本。离线覆盖失配、critic 偏差和额外每步生成是限制；“without Search”不是没有候选或决策计算。

### [ProgRM](https://arxiv.org/html/2505.18121v1)

§2/§3 的轨迹对齐从成功轨迹估计失败轨迹哪些中间步仍有效，减少 outcome 标记把整条轨迹都负评。Table 3 里 LCS/Env 进度误差 0.126/0.036，普通 ORM 0.171；同 0.050s 的 RM 测量不算标注、训练 rollout 或上线延迟。In-Page 类别除了 Env 方案仍可低于 SFT，附录 H 指出垃圾动作、soft match 和环境代理差距；不能泛化为任意 GUI 每一步可验或进度等于任务结局。

### [First Finish Search](https://arxiv.org/html/2505.18149v1)

§3–6/Table 2 区分最先完成的关键路径 tokens 和全部并发成本。R1-Distill-Qwen 策略的 Seq. 7.8k 低于单解 11.4k，但 Total 31.3k 高于单解 11.4k；AIME25-II 也没胜 majority。短轨迹正确性假设受题型、停止/解析和模型影响，§8 是受限统计条件；服务端若不支持及时取消或同卡不能真并发，关键路径长度也不担保墙钟与 SLO。API 对照少了部分 baseline，不跨接口合并。

### [LM Evaluation Harness #3011](https://github.com/EleutherAI/lm-evaluation-harness/pull/3011)

[diff](https://github.com/EleutherAI/lm-evaluation-harness/pull/3011/files) 仅改 `lm_eval/models/vllm_causallms.py`；V1 以 multiprocessing worker 初始化 DP rank、动态 rendezvous 并汇总结果，V0 仍走 Ray。worker 失效、空请求、max_num_seqs 与 rank 重组会影响评估可运行性；比较须保持模型、请求排序、loglikelihood 与生成配置、适配器版本。合并时间 12:45:16 UTC，未跑任一后端，不能声明数值等价。

### [TensorRT-LLM #4615](https://github.com/NVIDIA/TensorRT-LLM/pull/4615)

[diff](https://github.com/NVIDIA/TensorRT-LLM/pull/4615/files) 的 `MoeLoadBalancerConfig` 检查槽数至少等于专家数、且可按 EP rank 整分；初始 assignment 决定每 rank 权重，fused MoE 将逻辑专家路由转为槽路由。无额外槽仍有默认路径，smart router 有不可重复槽的显式限制；上游只展示特定 DeepSeek V3 集成及 EP4 例测，不能推断任意动态迁移、吞吐或数值等价。合并 10:25:11 UTC，未运行。

### [TensorRT-LLM #4621](https://github.com/NVIDIA/TensorRT-LLM/pull/4621)

[diff](https://github.com/NVIDIA/TensorRT-LLM/pull/4621/files) 让 `sortRequests` 在 `chunksPresent` 时先划分已完成与未完成 context，再在子段里按 LoRA task ID 排序；否则生成转换原操作的前置顺序可能被 adapter grouping 破坏。该分组在 scheduler 中调用，不代表所有请求按同一指标公平或成本降低；作者 PR 无量化对照，未运行。合并 09:10:55 UTC。

### [llama.cpp #13800](https://github.com/ggml-org/llama.cpp/pull/13800)

[diff](https://github.com/ggml-org/llama.cpp/pull/13800/files) 中 `common/chat.cpp` 序列化 tool_calls 数组，各片段保留 index，初次 id/type 放在 tool call 自身，function.name/arguments 按增量消费；测试 helper 改为拼接名称。可用于迁移客户端结构检查，但只是对齐该 wire 形状，服务端依然有一次发完 name 的设计，不保证所有模板或所有 SDK 已测。合并 13:56:49 UTC。

### [llama.cpp #13786](https://github.com/ggml-org/llama.cpp/pull/13786)

[diff](https://github.com/ggml-org/llama.cpp/pull/13786/files) 把是否解析工具与实际请求的工具设置相连，普通会话不套工具模板；同时为 partial match 保留前置内容，增加普通内容与部分 JSON 的回归测试。是 stream 内容被错误消费/崩溃的修复路径，不等于已覆盖所有不完整前缀、输出停止和模板组合；未执行上游测试。合并 15:03:57 UTC。

### [Kueue #5309](https://github.com/kubernetes-sigs/kueue/pull/5309)

[diff](https://github.com/kubernetes-sigs/kueue/pull/5309/files) 的 cache 同时登记 flavor 和 topology 数据，在任一先到、另一方随后建立时补出可用 TAS flavor view；snapshot 重用 level/label/toleration，不从缺少 topology 的半状态造放置依据。controller 观察更新重走缓存注册，上游测试调整初始化路径；并发生命周期与故障恢复未复现。合并 12:00:20 UTC，未修改是否允许调度的规则或证明当日 release。

### [Continuous Memory for Vision-Language Models](https://arxiv.org/html/2505.17670v1)

§2–4/Tables 1–3 对比把原检索文本喂回、token pruning、以同款 VLM 编码的 continuous embeddings；通过少量参数训练从多模态记忆导出 8 个向量而不改读答案时的 VLM。作者 1.2% 参数和约 15.6k 训练样本的开销仅说明此方法的参数/数据量，不能抵消额外记忆 encoder 训练执行。测试以静态任务为主，附录 C 留下动态/噪声输入和跨多 Agent/模型失配。

### [AgentRR](https://arxiv.org/html/2505.17716v1)

§4.1–4.3 在 log 中区分 action、前后关键状态，通过 summary 转为经验图，本地 replay 基于当前状态具体化，而不是照抄旧操作。§5 的案例与 §6 的 summary/可迁移性限制支持减少重复生成的局部可能，不是数据权限、用户确认或环境状态已由 replay 验真；依赖保留可重放前提、行为验证器与人工确认。记录/脱敏、抽象、状态验证和过期回归仍需成本。

### [Trinity-RFT](https://arxiv.org/html/2505.17826v1)

§2–3.4 把生产经验 explorer、持久 buffer、训练器拆开；不同来源样本可共存，agent–environment 的 workflow 需显式保存轨迹、奖励和生成策略条件，训练请求再从 buffer 取样。§4 的单轮和多轮范例区分配置与结果，不足同资源比较其他训练框架；作为可组合控制路径，仍须限制 rollout policy 落后当前训练器导致的 off-policy 误差，不能用异步本身推导实际加速、稳定或算法等价。

### [The emergence of sparse attention](https://arxiv.org/html/2505.17863v1)

§2 受限 attention–线性回归把已有预测权重与 attention 选择强度联立，§3 用合成关联回忆检查重复的位置信号和 induction head 形成，不能把反复曝光等同扩大独立样本。在设置中，重复频次影响形成速度，与模型总训练步数/数据改变须区分；结果只提供训练动力学例证，不证明任意语言模型的稀疏电路由同一阈值决定。§4 明确理论到规模化的差距。

### [Tool preferences in agentic LLMs](https://arxiv.org/abs/2505.18135v1)

exact-v1 对并列工具和说明文本变化做控制，说明同一工具接口的自然语言呈现改变时，部分模型的选择率会大幅漂移；这不是已证实执行任意代码、突破权限或适用任意模型/工具目录。防御性采用边界：发布方签名/来源与权限同用户策略独立验证，工具的描述不等于授予调用权；实际执行确认、审计和最小授权仍需独立。仅报告测得的选择可靠性反例，不复述操控步骤、可复用文本或攻击参数。

### [Over-Tokenized Transformer v2](https://arxiv.org/html/2501.16975v2)

本窗 Replacement 指向 v2，v1 早已公开。限定差异 v2 §4.4/Tables 6–8：v1 的 over-encoding 收益增加 OLMoE 同硬件吞吐测量，作者理论额外 FLOPs 小于 0.5%，但观察到工程吞吐额外开销并指向 DP 下的 all-to-all；单 A100/Transformers 对 prefill/decode 的区别不可换成集群 SLO。B.5 内部 MoE 4B sparse/400M active、600B token 是附加质量例，不因未公开训练配方做独立保证。release/论文“ICML accepted”标签不单独算增量。

### [Optimizing LLM Training Using FP4 Quantization v2](https://arxiv.org/html/2501.17116v2)

本窗 Replacement v2 对照 v1 只读受影响训练开销：新增 Appendix B/Table 5 以 Transformer 分项 FLOPs 分析可低精度与保留 FP32 的成本，给代表性 7B 形状理论比值，并讨论处理额外开销；§3.1/附录 C 细化 DGE estimator 和 clipping 假设。没有把该理论模型当 NVFP4 GPU 端到端训练速度或同 BF16 成本。模型 shape、映射、缩放、反向路径与质量验收需绑定，未跑实现。

### [CopySpec v2](https://arxiv.org/html/2502.08923v2)

本窗 Replacement v2 新 §4.3 及 Appendix C 对 EAGLE/PLD/SAM-D，支持在作者 MT-Redundant 的 Vicuna-7B 情形添加复用片段提升 82→95 tok/s；2.4× 是和 greedy 的比较，不能拿来当对 EAGLE 的额外倍数。片段拷贝给 draft 不代 target 验证，本窗新增的是多个草稿来源的比较条件；nearby overlap、固定窗口、验证预算、硬件/precision 与 workloads 变时要复测，低重复/任务迁移尚未闭合。

### [Quantize What Counts v2](https://arxiv.org/html/2502.15075v2)

本窗 Replacement v2 重新限定 key/value norm 条件、误差传播及部署式下游对照。§3.1–3.2 的误差支撑依赖分布与 LayerNorm 等简化，不从 K norm 大直推所有语义损失主要由 K 决定。§4.1–4.3 将 MSE 与任务准确率分别报告；Optimum Quanto 以 token-wise 2/4 bit、HQQ 以 channel-wise 1–8 bit，64-token full-precision residual 和分组开销是结果的一部分。4/2 的局部同预算优势需结合 model/task、reconstruction 与 runtime 测，不给任意长序列 bit 配方或时延证明。

### [Hogwild! Inference v3](https://arxiv.org/html/2504.06261v3)

本窗 Replacement v3 新 §4.2–4.4/Appendix D/F，把早稿 successive forward pass proxy 扩成 QwQ-32B-AWQ 同 L40S 上实际 latency/TPS；比较 FlashDecoding 单流与自定义 concurrent attention 的 2/4 workers；不同 kernel、cache layout、批次/上下文、精度共影响差异。任务评估新增 Qwen3、Phi、AIME 等，不与同 L40S timing 混作一组；GPT-4o 判 collaboration 仅代理，不证实推理访问共享 cache 的因果贡献。对同一请求内協作并发的结论，不适用于跨租户或不可共享 K/V。

### [Activated LoRA v3](https://arxiv.org/html/2504.12397v3)

[v2](https://arxiv.org/html/2504.12397v2) §3.4 图 5 已在改造 vLLM 上比较调用边界前共享 base prefix 的测时。本窗 Replacement v3 在 §3 图 2–3 和附录 E 把受测原型扩至七种不超过 14B 的模型及所列 prompt 负载；§4 另加入多任务 SFT 对照。随机 adapter、常规 LoRA rank 8 与 aLoRA rank 32 的测时不是等 rank 精度对照。前段有效权重相同、后段正确隔离 adapter identity 是复用条件；调度、后缀和训练仍付费，普通全位置 LoRA 不自动继承资格。无现行上游支持或生产吞吐保证。

### [Shallow Preference Signals](https://arxiv.org/html/2505.17122v1)

§3.1–3.2 比较相同偏好对的前缀截断与全样本，§4 将 RewardBench/UltraFeedback 的 RM 测量与后续 DPO 效果分开；四至五成前缀可得到接近结果，但全回答风险未由截断实验覆盖。§6 人写答案对照只削弱“合成数据的自回归生成导致”这一解释，不能排除标签/评价、长度或题型共变。这是 RM 诊断，不是删响应后段的训练处方；还须对照完整性与事实风险。

### [Search Wisely](https://arxiv.org/html/2505.17281v1)

§2 相对不搜时的答案可得性分别标记 over-search 与 under-search；§3–5 给 3B agentic RAG 做 confidence-aware policy 训练，对照查询数与答对率而非只计少搜。作者 verifier/知识边界估计和训练任务限制结论，开放式检索、证据更新、成本与可答性改变会重新触发 gate；不能用置信代替证据资格。

### [NeUQI](https://arxiv.org/html/2505.17595v1)

§4 在 k-bit 等距格上联合估计浮点零点与 scale 的初始化，不把权重桶固定在 min–max；§5/Table 1 对 GPTQ/MagR，所测 2-bit channel-wise 差异大于提高 bit 后的差异，另有有限蒸馏配方。附录 F 明说非整零点可能与 ExLlamaV2 等 kernel 不对齐；必须含权重解码格式、部署速度/精度回归，不能将 PTQ 指标或内存估算升为兼容实测。

### [Slot-MLLM](https://arxiv.org/html/2505.17726v1)

§2.1/2.2 先学习 continuous object slots 再离散，保布局和可被文本访问的语义；§3.2–3.4 比较对象级理解、生成及组件移除。对象分解及任务数据是先决条件，测得对象级能力不能外推任意图片高保真或 slot 是稳定 ID；视觉 tokenizer 训练和生成 latent 都付费。

### [Resolving Conflicting Evidence in Automated Fact-Checking](https://arxiv.org/html/2505.17762v1)

§3–5 用 CONFACT 为同一主张加入冲突证据，对比普通 RAG 与显式来源背景；元信息能改变选择，却不保证该网页对当前事件正确。附录 D 明确 MBFC 评级有偏，静态标签不适用所有主题和时间。验收要分别看证据冲突、来源覆盖和答案支持并计人工/检索成本，不把身份当作权威投票。

### [Stable Reinforcement Learning for Efficient Reasoning](https://arxiv.org/html/2505.18086v1)

§3 根据 batch 内每道题所采 completion 组的正确率控制长度惩罚压力，不用整个 batch 的一个正确率替代各题学习信号。§4 的有限模型/数学推理实验对比固定惩罚、GRPO 与动态 λ，同时报告答对率和序列长度。模型、上下文预算、prompt 分布和训练成本改动后要重验，不从少 token 推墙钟、吞吐或通用稳定。

### [SVD-Free Low-Rank Adaptive Gradient Optimization for Large Language Models](https://arxiv.org/html/2505.17967v1)

v1 §§3–4、§6 表 2–4。共用 DCT 字典免逐层随梯度重新做 SVD，仍需由梯度选列，保存各层投影索引并处理方向变更；较低基计算开销不保证保留相同有效方向。小 Llama、8 张 H100 80GB 的预训练与单卡微调分别验质量和开销，作者还比较不同 token/参数预算及全量 AdamW。调参覆盖与报告中不同硬件场景各有条件，不把低秩方法的局部墙钟或内存外推到目标规模。

### [Generalized Fisher-Weighted SVD](https://arxiv.org/html/2505.17974v1)

v1 §§3.3–4、§5.2 表 3。保留对角权重以外的相关结构，但只取可用的 Kronecker 因子近似；通过校准拟合权重敏感度再做正则化分解，未建完整 Fisher 或跨层协同。Llama 2 7B Chat、单 A100、FineWeb 校准和相同压缩率比较限定任务质量结论；估计、分解和部署前验证仍计费，压缩率与校准代价不能直接代推推理时延。

### [Reward Model Generalization for Compute-Aware Test-Time Reasoning](https://arxiv.org/html/2505.18065v1)

v1 §§4.2–4.3、5–6、附录 G–H。作者将过程评分相对真实路径的排序误差和采样出好路径的概率放入有限预算分析，改用有 actor–critic 搜索的对照与消融。用稀疏度等代理估计困难/可搜索空间，不等直接知道路径质量；分析结论依特定假设，路径数与 token 预算也不代理用户墙钟或 GPU 成本。

### [Runaway is Ashamed, But Helpful](https://arxiv.org/html/2505.17616v1)

v1 §§2.2–2.3、4 表 1–2、5.2–6。把 agent 内部自停、外部识别停点和不加停点的 ReAct 区分，检查跳过重复动作时是否同时丢失可达子目标，并用有限基座交接验证早退后的剩余任务。图 6 的强弱模型交接固定步数上限，不是等 token、等调用费或等时延；有限模拟结果不证明任意场景应该早退，更不替代真实动作的授权。

### [The Rise of Parameter Specialization for Knowledge Storage in Large Language Models](https://arxiv.org/html/2505.17260v1)

v1 §§5.1–5.2 表 2。将更新指向任务相关 MLP value 向量，再和同数量随机向量控制比较，不把跨模型表征相关性当因果。只测试两个 7B 基座和十个高频概念，选择依赖相应代理及数据；局部行为支持这个选择策略，不证明事实在任意模型中有唯一、可安全编辑的位置。

### [AdaReasoner: Adaptive Reasoning Enables More Flexible Thinking](https://arxiv.org/html/2505.17312v1)

v1 §3.2、§4.3 表 2、§4.4 表 3。将配置选择分解到输入条件与多项推理参数，在同一方案内比较固定值、平坦配置选择和因子化探索。收益只覆盖作者奖励和所尝试的配置空间；配置探索、评分与运行费用均须计入，不由自适应一词批准已找到全局最优或任意任务速度。

### [Distilling LLM Agent into Small Models with Retrieval and Code Tools](https://arxiv.org/html/2505.17612v1)

v1 §§4、6、表 2、附录 D。沿教师生成的检索和计算轨迹蒸馏，分别检查学生复现教师轨迹的条件与最终得到正确结果。事实/数学和域内/域外需分开；工具可得性、轨迹生成与执行失败成本都保留，不把教师轨迹相似度当开放部署的独立正确性保证。

### [Rethinking Agent Design: From Top-Down Workflows to Bottom-Up Skill Evolution](https://arxiv.org/html/2505.17673v1)

v1 §§3.2、5.3 表 3。观测过滤、策略搜索和由反馈细化经验分别消融，说明同一工作流内任务分数可能依赖特定组成，不能只给所有环节的累加成绩。两个游戏环境不足以外推到任意 Agent 的持续学习、跨环境迁移或可控部署；搜索、筛选和维护技能的开销还要与固定基线分开计。

### [Position IDs Matter v3](https://arxiv.org/html/2409.14364v3)

本窗 Replacement v3；比先前 v2 多 §4.4–4.6 视觉、布局消融与尺度对照。核心位置设计把少数 memory tokens 的索引铺到被压缩的信息所处窗口，再使生成侧位置承接 compressed logical layout；只是改变位置 ID，不把视觉 token 变少的因果全归此。相同 MRQA 设置，布局组件对 ICAE/500xCompressor 的大小不同；VoCo-LLaMA 另用 576 个视觉 token 及带 mask 的训练。§8 只确认文本 5×、视觉 QA 4.5× 一类点，高压缩率时重要性稀疏与均匀覆盖原则冲突。训练改动、评估和新的位置边界都需验证。

### [TransBench](https://arxiv.org/html/2505.17629v1)

§3–4 将同一可定位目标放到版本、平台或应用迁移条件下，图像和 bounding boxes 配对，再由人工校验指令/标注；不同层次的 grounding 相差明显，不能仅从同版本打分推断 UI 升级后的稳定性。静态截图不包含执行后的页面状态、权限、跨步完成条件；附加配对标注与不同显示条件须计入复评。工程结论只到回归测试应分层，不到 GUI 自动化成功率。

### [Automating Safety Enhancement for LLM-based Agents with Synthetic Risk Scenarios](https://arxiv.org/abs/2505.17735v1)

exact-v1 §4.1–4.3/Tables 1–2 对本地模拟中的任务完成与安全表现同时测，ToolEmu 与 SEDA 的不同得分提示训练分布和评价边界对结果重要，不能把合成安全轨迹上的高分转写成人类外部实测。§4.5/附录 F 承认数据合成和 evaluator 的作用，不能证明在独立真实环境中依然有效。仅保留防御性设计判断：部署的授权/确认、日志、回滚与风险测试必须独立存在；不记录能复用来诱发失败的案例、构造过程或操作细节。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面采纳或无遗漏判断。
- 外部保留：Z.ai [Research](https://www.zhipuai.cn/zh/research) 当前排序与最近回存未抵达目标年月，官方发布说明也没有五月段；在有跨本窗的当年目录、官方 card 或作者公告时只重开此行。MiniMax [News](https://www.minimax.io/news) 两次近邻回存都止于 05-17，Speech-02 与仓库检查不能证明其后没有研究发布；仅以跨本窗当期正式目录/文章重开。
- 附属入口限制：[Google Publications](https://research.google/pubs/) 的历史回存不可用作 05-26 切片；[Meta FAIR Publications](https://ai.meta.com/research/publications/) 未返回可用历史日期；[Seed Publications](https://seed.bytedance.com/en/public_papers) 日期截止未抵本窗，以可解析的五月原检索页或精确日期、稿件身份重开。官方博客和有公告的候选各自保留，不能替三个论文目录证明无其他命中。
- 用户停查：混元全渠道和明确停查的 Google 身份不作恢复、不采用等价替代，不支持本窗覆盖或正面结论；仅在用户解除后定点重开。上述外部保留项均不计入候选、Books 或无遗漏的判断。

## 6. 复核

复核者：audit_20250527（日级独立复核）；root（首批准入及 Ch7 写后）。

结论：通过

独立核对 59 个候选及对应证据；其中 53 项 arXiv 原版／修订对应当日原榜，6 项来自实际工程合并。由分层抽查补回同主题切片的 8 个当日 New，修正 aLoRA 既有测时与新增对照的边界，以及长度奖励按问题采样组（不是整个 batch）计的语义。实际回读 Ch7 的两段论证与精确 v1 图 2(b)／5，确认固定配比、固定规模及有限长训的结果未混为一谈。不重跑全榜，不访问停查材料；V3 格式与字段一致性另行通过。
