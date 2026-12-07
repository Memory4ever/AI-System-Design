# Daily Research — 2024-08-29

**规范：** V3
**窗口：** 2024-08-28 ～ 2024-08-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:45:18+08:00

## 1. 结论

本窗值得区分三类收益。TEAL 把低幅激活转成实际少读权重的 decode 路径，但它不保证高 batch 或 prefill 同样受益；PAT 改的是训练后导出的固定形状，两者不能共用一条稀疏率—时延换算。Mamba in the Llama 展示了从已对齐 Transformer 迁移到混合 SSM 的可行性，却未把保留 attention 的需求消掉。MLPerf 把 Mixtral 套件的多任务质量、输出长度和服务场景写成独立验收条件，不能拿 Offline 吞吐证明 Server 容量。

本次按 arXiv 日榜的主题切片读题摘、复核重要版本，另核 MLCommons 当日变更；336/41/263 是三个原榜区段的未作主题筛选的记录数，不是候选或审阅量。22 个入选家族均已审阅：15 篇首次论文、6 篇窗内重要修订、1 项 MLPerf 套件。4 项已有具体 Books 覆盖，其余保留限定的实验或契约背景，不新增书稿；未复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 和 [API Changelog](https://developers.openai.com/api/docs/changelog) 检查 8 月 28 日附近；微调已在 8 月 20 日，File Search 配置在 8 月 29 日 | 已检查 | 无窗内机制候选 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 定窗查询，以 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 历史段核 Artifacts（8 月 27 日）与缓存（8 月 14 日） | 受阻 | 可见范围无窗内机制候选，历史研究原目录不完整 |
| SRC-GOOGLE-AI | [DeepMind 2024 相邻批次](https://deepmind.google/research/publications/page/4/)、[Google Research 8 月归档](https://research.google/blog/2024/08/)；GameNGen 归 arXiv 去重 | 受阻 | 未恢复当日完整论文目录；[Gems / Imagen 3](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-august-2024/) 的带时区发布字段换算为北京 08-29，且是产品 rollout |
| SRC-META-AI | [官方历史目录](https://ai.meta.com/blog/?page=10) 8 月 28–29 日边界；[Infosys/Llama](https://ai.meta.com/blog/built-with-llama-infosys) 是部署案例，未给新执行机制或可比较对照 | 受阻 | 官方 Blog 切片不证明当日研究目录完整 |
| SRC-QWEN | [官方博客第 6 页](https://qwenlm.github.io/blog/page/6/) 及 [RSS](https://qwenlm.github.io/blog/index.xml)；Qwen2-VL 原公开字段换算到 8 月 29 日 00:24（北京时间），不纳入 | 已检查 | 无窗内命中 |
| SRC-DEEPSEEK | [模型公开目录](https://deepseek.com/en/transparency/) 与 [API 变更记录](https://api-docs.deepseek.com/updates/) 的 2024 年相关段；不把 9 月 V2.5 更新提前 | 已检查 | 无窗内命中 |
| SRC-MOONSHOT | [Kimi 变更记录](https://platform.kimi.com/blog/posts/changelog) 8 月 28 日条，核 `moonshot-v1-auto`、企业 API 与缓存价格；[官方组织入口](https://github.com/MoonshotAI) 定窗补线索 | 已检查 | 只确认模型 ID 上线、企业 API 发布和存储降价；没有可支持当日自动路由、兼容性或 TTL 的同期契约，不入选 |
| SRC-TENCENT-HUNYUAN | 按用户暂停边界，不检查混元及无法分离的相关材料 | 受阻 | 用户暂停；不声明该源无发布，不以其他来源补查 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[KDD 回顾](https://www.zhipuai.cn/zh/news/69) 与 [CogVideo 项目更新](https://github.com/zai-org/CogVideo)；5B 权重发布在 8 月 27 日，8 月 28 日 [card](https://huggingface.co/zai-org/CogVideoX-5b/commit/eb62d3daa28387c6fbf81735de3110353ba7e419) 是既有量化路径用法 | 受阻 | KDD 回顾页面未给 GLM-4-Plus 等所称亮相的日级首公开证据，见 §5 |
| SRC-BYTEDANCE-SEED | [英文论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) `0 → 20 → 40`，19+18+10=47 个可见记录，`total=52`，以 `has_more=false` 停止；可见 7 月 29 日到 9 月 3 日夹边；[技术博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 定窗补检 | 受阻 | 可见记录未见当日；论文缺 5 个条目，博客目录亦不完整 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/) 与 [千帆历史变更表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 2024 年 8 月段；28 日是 Python、Node.js SDK 接入现有管理、停止批量预测等接口 | 已检查 | SDK 可调用性变化，原条目没有改变运行中取消/提交语义的证据 |
| SRC-XIAOMI-MIMO | [MiMo 首代项目](https://github.com/XiaomiMiMo/MiMo) 官方记录从 2025 年开始 | 不适用 | 目标日早于 MiMo 品牌/项目发布 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 研究入口、Agent Tech Blog，定窗补官方发布；[Video-01](https://www.minimax.io/news/Video-01) 为 8 月 31 日 | 受阻 | 可见范围内无窗内机制候选；当前目录不替代历史全库 |
| SRC-ARXIV | [8 月 28 日官方 CS 日榜回放](https://web.archive.org/web/20240828124601id_/https://arxiv.org/list/cs/new)，New / Cross / Replacement 均取到当日末条；按模型、训练、推理、评价、跨模态及 Agent 六组主题、再做相关标题补检与版本去重 | 已检查 | 非全学科召回；仅窗口与主题切片，详见 [DISCOVERY](../_sources/daily-20240829/DISCOVERY.md) |
| SRC-MLCOMMONS | [v4.1 公告](https://mlcommons.org/2024/08/mlperf-inference-v4-1-results/)、[Mixtral 设计](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/) 及 v4.1 规则；定点查同日 [v4.0 结果勘误](https://mlcommons.org/results-change-log/) | 已检查 | 只验新 Mixtral 工作负载及可比条件；不评整个轮次的厂商表现 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Training-Free Activation Sparsity in Large Language Models](https://arxiv.org/html/2408.14690v1) | 2024-08-28 | 免重训校准的逐 token 阈值只有被跳列 GEMV 消费才兑现减少带宽的机会；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [The Mamba in the Llama](https://arxiv.org/html/2408.15237v1) | 2024-08-28 | 复用投影、逐步换层后蒸馏，并为混合状态实现拒绝后重算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Writing in the Margins](https://arxiv.org/html/2408.14906v1) | 2024-08-28 | 在分段 prefill 旁生成查询相关摘录，检验摘录、原文与筛选的代价；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/html/2408.14837v1) | 2024-08-28 | 评估自生成历史的漂移，并用历史观测增广缓解训练、运行分布差；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Instruct-SkillMix](https://arxiv.org/html/2408.14774v1) | 2024-08-28 | 用可控技能共现组织 SFT 样本，分离题量、教师版本与响应退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Surprisingly Fragile](https://arxiv.org/html/2408.14595v1) | 2024-08-28 | 固定模态输入，单独检验等义改写敏感性和训练覆盖；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Is Functional Correctness Enough to Evaluate Code Language Models?](https://arxiv.org/html/2408.14504v1) | 2024-08-28 | 同一解题预算下把通过率与通过解之间的冗余分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Unveiling the Statistical Foundations of Chain-of-Thought Prompting Methods](https://arxiv.org/html/2408.14511v1) | 2024-08-28 | 潜任务模型区分示例识别误差、预训练近似误差与题目分布错配；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CURLoRA](https://arxiv.org/html/2408.14572v1) | 2024-08-28 | 以固定权重行列约束 adapter 更新子空间，测试任务与基座保留；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Pruning-Aware Tuning](https://arxiv.org/html/2408.14721v1) | 2024-08-28 | 调优时联合学通道删选，导出变窄形状，而不是事后只置零；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BaichuanSEED](https://arxiv.org/html/2408.15079v1) | 2024-08-28 | 以小模型对照判断多粒度去重后的训练分布，而非把大模型最终分数归因给去重；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [How transformers learn structured data](https://arxiv.org/html/2408.15138v1) | 2024-08-28 | 通过可过滤的树形生成分布隔离远距离相关性，并以精确推断作参照；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Can Unconfident LLM Annotations Be Used for Confident Conclusions?](https://arxiv.org/html/2408.15204v1) | 2024-08-28 | 不把模型置信当标签真值，用带已知抽样概率的人工残差纠偏总体统计；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Relation Also Knows](https://arxiv.org/html/2408.15091v1) | 2024-08-28 | 同主体的其他关系应作为独立编辑回归轴；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Constrained Diffusion Models via Dual Training](https://arxiv.org/html/2408.15094v1) | 2024-08-28 | 将期望生成分布作为约束进入训练，而不是只调整采样权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Learning to Decode Collaboratively with Multiple Language Models](https://arxiv.org/html/2403.03870v2) | 2024-08-28 | 重要修订 v2 新增 dense/MoE token 级协作对照；不重复评分 | 深入完成 | 仅报告 |
| [C3DM: Constrained-Context Conditional Diffusion Models for Imitation Learning](https://arxiv.org/html/2311.01419v2) | 2024-08-28 | 重要修订 v2 将环境背景相关性的反证扩到新干扰物和模拟到实体交付；不重复评分 | 深入完成 | 仅报告 |
| [Integrating Paralinguistics in Speech-Empowered Large Language Models for Natural Conversation](https://arxiv.org/html/2402.05706v2) | 2024-08-28 | 重要修订 v2 同时读出中间文本和最终语音转写，显化语义评估与语音接口混杂；不重复评分 | 深入完成 | 仅报告 |
| [MPC-Pipe: an Efficient Pipeline Scheme for Secure Multi-party Machine Learning Inference](https://arxiv.org/html/2209.13643v2) | 2024-08-28 | 重要修订 v2 扩到跨 batch 重叠，并实测训练/推理和网络边界；不重复评分 | 深入完成 | 仅报告 |
| [Tora: Trajectory-oriented Diffusion Transformer for Video Generation](https://arxiv.org/html/2407.21705v2) | 2024-08-28 | 重要修订 v2 提供视频 VAE 初始化再训与直接复用的运动表示对照；不重复评分 | 深入完成 | 仅报告 |
| [Explain then Rank: Scale Calibration of Neural Rankers Using Natural Language Explanations from LLMs](https://arxiv.org/html/2402.12276v2) | 2024-08-28 | 重要修订 v2 显式对照校准分在 query-performance predictor 中的可消费性；不重复评分 | 深入完成 | 仅报告 |
| [Mixtral 8×7B: a new MLPerf Inference benchmark](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/) | 2024-08-28 | 发布新套件合同，给不同质量项、输出长度与场景分别设门；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |

## 4. 证据与知识整合

### [Training-Free Activation Sparsity in Large Language Models](https://arxiv.org/html/2408.14690v1)

v1 §4.2–4.4：以校准文本的激活分位数产生阈值，运行时在原坐标比较幅值；列优先布局、融合 mask、实际跳过对应权重列，才有 HBM 读取节约。§5.1–5.4 的质量与 batch-one decode 是两种对照；与 GPT-Fast dense 基线比较，启用 CUDA Graph/compile，硬件为 A100/A6000，零稀疏点也可能更慢。更高 batch 多 token 的激活 support 合并后节约变小；prefill 初始位置更敏感。不把零置换称为无损，不把作者 decode 工作点当请求 SLO。Ch49「两种稀疏性必须共享地址合同，却不必共享 Kernel」已说明逐 token 输入选择使 GEMV 跳列、质量和端到端费用仍要独立校验；TEAL 是不旋转的具体基线，不另写相同机制。

### [The Mamba in the Llama](https://arxiv.org/html/2408.15237v1)

v1 §2.3/3/5：已有 attention 投影初始化线性递推，保留 MLP，按阶段把部分 attention 替换，再使用教师序列、token KL 和偏好信号。与 [MOHAWK v1](https://arxiv.org/html/2408.10189v1#S4) 自 mixing matrix 到 block 再到 logits 的对齐不同；二者不是同一篇，也不是控制训练 budget 的头对头。Table 3–4 的 Zephyr/Llama 系列对照中，移除更多 attention 可让部分通用任务下降，不能以 chat 结果代替长程或全能力保留。§4/5.4 验证混合状态时存有限快照、拒绝后重算，而非照 KV 逻辑把所有 SSM 中间态挂成可截断数组；有额外回放、draft 与部署匹配成本。作为已有 [Ch22 混合架构](../../../../books/part-02-model/22-long-context.md) 和 [Ch48 投机验证](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的历史对照，仅保留本文具体权重迁移和实测边界，不主张一套跨教师或跨使用场景的替换配方。

### [Writing in the Margins](https://arxiv.org/html/2408.14906v1)

v1 §2–5：在每段原始输入的 prefill 旁生成 query-conditioned margin，按相关性过滤后交给最终解答，既不是把中间生成写回原证据，也不是省掉原文和 KV。Table 4 去除过滤后部分模型退化；Table 5 只给摘录的压缩路径对模型有分化，多数设置仍靠原文与摘录共同给答。长窗口 SQuAD 中作者 RAG 对照经常更强，但检索近似用大模型分类，不可直接替代生产向量检索成本。新增生成、判别、暂存和长文重读均是代价。Ch76「Packing 提交的是有预算的实际证据，而非完整排名」及「先拆开证据交付、实际消费与评价人口」已有候选证据、最终交付与支持性分开的规则，不把这条实现写成唯一检索架构。

### [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/html/2408.14837v1)

v1 §3.2.1 与 §5.2.2：只看干净历史的 teacher forcing 会掩盖自产历史漂移。作者在训练历史帧的 latent 加不同级别的噪声并输入级别，在同类持出轨迹上比较到 64 帧内的无增广 rollout，观察到较慢的视觉指标退化；无增广臂说明为训练 200k 步，标准臂在这项对照的预算未充分说明，不能把差异全归给增广。保留动作序列与真实下一帧监督，这是对输入分布差的近似，并非真正收集自回归误差。§3.3 的速度预算还含自编码器和连续采样；§5.1 的单帧重建、短 clip 感知与环境状态正确性不是一件事。局限是一套模拟器、有限历史和持出轨迹，不声明长时一致性、真实动作安全或通用物理。Ch25「检索到的长期记忆还必须与近期 history 一起面对训练和部署的分布差异」已有分别扰动输入历史和在自产历史上蒸馏两种分支，且在其 history 诊断段分开真值/自产回灌与随步误差增长；此处保留早期对照，不新增书稿。

### [Instruct-SkillMix](https://arxiv.org/html/2408.14774v1)

v1 §2、§3.3–3.5：先抽取技能，再让教师基于随机组合产生指令和响应。Table 3 的单、双技能对照在 AlpacaEval 和 WildBench 变化较明显，MT-Bench 相近；Table 4 两代教师的匹配比较与 Table 5 改用 Claude grader 限定了同源教师/裁判这类混杂，不证明与人类完全等价。Table 6 固定一组指令、更换少量响应为短答或故意低质量后表现分化；不能把单个百分比当通用污染阈值。只保留固定受测 Mistral/Llama、教师和 judge 的历史边界，不把任务技能名字当可验证覆盖率。

### [Surprisingly Fragile](https://arxiv.org/html/2408.14595v1)

v1 §3、§4/Table 3–6：在不替换图像、音频或视频输入的情况下，用生成式改写比较 OFASys 与 Unified-IO 的表现；将原题再训练作为对照，使收益不能都归给更多训练。增广只改变题面，文本/模态筛选和随机子样训练之间没有稳定赢家；有些原 prompt 得分略反退。改写是自动生成，文本/模态相似度不能认证同义，模型和任务范围也窄。它支撑把原题与等义扰动质量分开测，不支持哪套 similarity filter 一定更强；仅留报告。

### [Is Functional Correctness Enough to Evaluate Code Language Models?](https://arxiv.org/html/2408.14504v1)

v1 §3.3、§4.1–4.5/Fig. 4–5：对同一道 HumanEval/APPS 编程题先以测试筛出通过的候选，再度量通过者间相似性；不会把一堆不通过、但表面不同的方案当有效探索。指令调优后的 Pass@1 差异不按同幅度出现在 Pass@10；两指标均应固定采样预算、温度、测试和任务。相似度判定本身为代理，Table 4 的人类对照只是 100 对和特定标注人群，测试也非功能等价证明。与广义 evaluator contract 共存，报告保留具体代码质量定义及其局限。

### [Unveiling the Statistical Foundations of Chain-of-Thought Prompting Methods](https://arxiv.org/html/2408.14511v1)

v1 §4–5.1、§6.4 与 §7：若 trace 来自共享潜任务并且语言模型逼近生成分布，CoT 条件预测可由示范后验的 Bayesian model averaging 解释。在论文的可分离与正则假设下，增加同任务示例可降低识别误差，不能代替模型近似误差、也不能消除查询分布换任务。回归任务的浅 MLP/决策树模拟和构造性 Transformer 不说明通用模型内部逐步计算该后验。保留限定的误差分解，不写为通用 CoT 机理。

### [CURLoRA](https://arxiv.org/html/2408.14572v1)

v1 §4–7：固定从基座选出的 C/R，仅训练零初始化 U，使初始增量为零且每任务可塑空间受限；维数与普通 LoRA 的同 rank 不代表同可训练参数或可塑性。Mistral-7B/GPT-2 Large、MRPC/SST-2/Sentiment140 序列和 WikiText-2 PPL 的 Table 1–2 中，保留/新任务的方向并不处处一致，部分新任务低于 LoRA。PPL 是基座回归代理而非无遗忘证明，未扩大到通用指令训练；保留受限对照，不外推设计默认值。

### [Pruning-Aware Tuning](https://arxiv.org/html/2408.14721v1)

v1 Methodology、Table 1–2 和 Fig. 5–6：可训练共享 mask 与近似基底变换结合，使相邻投影沿统一通道裁切；训练后是更窄的 dense artifact，不是每 token 重选权重。与先剪后调、先调后剪保持剪枝率及大致训练参数量；不同模型和率仍有反退，Llama2 7B 的局部吞吐随 batch 而变。新任务微调、mask 搜索、导出后重新编译与质量回归要共同计价。没有用局部 GPU 结果给生产 SLO 背书，仅留本评阅的对照。

### [BaichuanSEED](https://arxiv.org/html/2408.15079v1)

v1 §3.1/Table 1/Fig. 2：用 2B 小模型比较全局/粒度不同的去重策略，观察持出 loss，真正被改变的是有效内容及频率分布，不只是删除的条数。§5–6 的 7B 训练、配比调整和最终 benchmark 与去重一起变化，不能把结果全分给去重；基准相似性/污染也须另查。报告留作数据清洁的受限量化对照，不将中文/英文同一比例当固定设计。

### [How transformers learn structured data](https://arxiv.org/html/2408.15138v1)

v1 §2.2–2.5、§3.2–3.5/Fig. 3–5：使用过滤层级的序列生成器拆开近邻和远程相关性，比较相同骨干对不同过滤视图的学习；已知树规则下的精确 belief propagation 是可计算参考。分类与 masked 预测的观测不是相同任务；attention map 只是执行线索，Appendix C 的构造可实现，不证明已训练网络逐步运行同一算法。结论限受控树模型和小 encoder，不当自然语言层级定律。

### [Can Unconfident LLM Annotations Be Used for Confident Conclusions?](https://arxiv.org/html/2408.15204v1)

v1 §3.2、§4/Table 1、§6、Appendix B.2：先取模型标注，再按可记录概率抽人工标注，对两者的差做逆概率校正；置信决定标注预算，不决定标签真伪。对五个总体量目标，Table 1 用 100 次抽样、500 个人工标注比较非自适应、人类和 LLM-only；语言礼貌、立场、偏见样本上的有效样本量收益不能当逐条准确率。独立样本/可控抽样条件不成立时，理论覆盖不能照搬，误校准可反而提高方差；用 power tuning 或退回人工对照。只保留此试验的统计合同。

### [Relation Also Knows](https://arxiv.org/html/2408.15091v1)

v1 Recall 与 Editing、Table 1–3 与 Limitations：在最后关系 token 的激活与 subject 线索上干预，将同实体其他关系的预测保留作为单独指标。以 GPT-2 XL 的 CounterFact 为例，RETS 的 R-Specificity 高于 ROME，generalization 和 S-Specificity 则低于 ROME，不能叫无副作用；测试以未编辑模型的部分预测作为回归参考，不证逐项事实正确。单事实编辑与连续写入不是同一设置；仅留局部反证。

### [Constrained Diffusion Models via Dual Training](https://arxiv.org/html/2408.15094v1)

v1 §3–5：用 KL 合同对生成分布相对指定数据分布的差异设约束；非参数形式下目标与约束共同决定 mixture，参数化训练则用对偶权重调整训练。类频平衡与保留旧域的微调对照支持特定设置下的可控取舍，不是有限容量训练必达最优或任意子群行为公平。额外参考分布、评估及对偶迭代都付成本，报告只保留软兼容与硬验收的区分。

### [Learning to Decode Collaboratively with Multiple Language Models](https://arxiv.org/html/2403.03870v2)

相对 [v1](https://arxiv.org/html/2403.03870v1)，v2 §5.3/Table 3 才加入 Mistral 7B dense 与 Mixtral 8×7B MoE 的 GSM/MATH 比较，分列各自单用与微调的 base；结果说明所测 token 概率接口能跨不同内部 mixer 支持协作。共同 token 语义、同步前缀/缓存、两模型驻留和转交代价不能省略；Limitation 还观察到一次差的 assistant token 可引发后续错误，没有 verifier 回滚，也不叫 exact speculation。不把答题对照当不兼容词表可互通、跨服务净吞吐或生产 SLO；仅留本次新对照而非重写模型 routing 总结。

### [C3DM: Constrained-Context Conditional Diffusion Models for Imitation Learning](https://arxiv.org/html/2311.01419v2)

[v1](https://arxiv.org/html/2311.01419v1) 已有条件约束机制与部分真实机器人实验。v2 §5/Table 2 把背景干扰物替换为训练未见类型，在一个模拟任务的 3 个 seed、每次 20 rollout 下比较 Diffusion Policy；Table 4 新加 UR10 两种模拟到实体任务，并给特定示范数的基线。Table 3 中 mask-only 分支也有失败，不把人工指定任务相关上下文当充分条件。可支持的范围是受测物体、背景和姿态分布变化下的局部证据，不是任意 context 可用，也不移交控制安全。报告只保留新边界，未复现真实执行。

### [Integrating Paralinguistics in Speech-Empowered Large Language Models for Natural Conversation](https://arxiv.org/html/2402.05706v2)

[v1](https://arxiv.org/html/2402.05706v1) 已有 units、interleaving 及中间文本机制。v2 §4.1.2/Appendix A.5.1 Table 7 新分列最终 TTS 波形经 ASR 后的 METEOR/ROUGE-L 与中间计划文本的同项得分，并给 TTS WER。读出差出现在 speech 生成和转写链路，不能都归为 LLM 语义错误，也不能由文字领先认证音频自然度；独立 MOS/P-MOS 与韵律条件仍必要。DailyTalk 说话者和内容范围有限，报告保留评价接口边界，不由此改写通用跨模态表示结论。

### [MPC-Pipe: an Efficient Pipeline Scheme for Secure Multi-party Machine Learning Inference](https://arxiv.org/html/2209.13643v2)

[v1](https://arxiv.org/html/2209.13643v1) 已有层间、层内重叠；v2 §4–5 增加跨输入 batch，用一批线性计算覆盖另一批非线性通信。Tables 2–6 的 XLM-R 系 Transformer、CNN、2PC/3PC、LAN/WAN 与训练/推理比较区分吞吐和单批延迟；占用掩蔽效果随网络与工作负载变化。这个范围假设既定 secret sharing 与半诚实方，额外 batch residency/等待是代价，不能移植为一般 LLM autoregressive serving 或强安全保证；仅报告修订的执行条件。

### [Tora: Trajectory-oriented Diffusion Transformer for Video Generation](https://arxiv.org/html/2407.21705v2)

[v1](https://arxiv.org/html/2407.21705v1) 已有 trajectory compression 与融合、稠密到稀疏训练的 Tables 2–4；不把它们重算为当日增量。v2 Appendix `Motion VAE Training`/Table 7 比较直接视频 VAE 与针对 motion 域适配的 VAE，在同类 flow 编码对照中联合观察 PSNR、SSIM 和 TrajError，支持输入域变化时 codec 不能只按 shape 复用。新增 data、训练和预处理本身有成本，匀速、尺度、遮挡和未见动作不能从 proxy 推出真实动力学；报告记录新增对照，不引入 world-model 或控制权威主张。

### [Explain then Rank: Scale Calibration of Neural Rankers Using Natural Language Explanations from LLMs](https://arxiv.org/html/2402.12276v2)

[v1](https://arxiv.org/html/2402.12276v1) 已有自然语言解释作为 ranker 输入的机制。v2 §4.6/Table 4 在相同检索评估范围新增 post-hoc WIG/NQC 的 QPP 对照；生成条件式解释的得分在所测相关系数中更好，单一 literal explanation 则不是所有读取器都优于不校准。排序指标、score 的跨查询尺度、预测本次查询效果是不同验收；多次解释生成和评分开销，及下游 retrieval 环境差异仍存在。报告只采本次变更证据，不把该数值当 RAG 的可移植相关性保证。

### [Mixtral 8×7B: a new MLPerf Inference benchmark](https://mlcommons.org/2024/08/moe-mlperf-inference-benchmark/)

历史 [v4.1 参考实现 README](https://github.com/mlcommons/inference/blob/v4.1/language/mixtral-8x7b/README.md) 指向固定 Mixtral-8×7B-Instruct-v0.1 FP16 reference，三组各 5,000 条（OpenOrca、GSM8K、MBXP），分别验 ROUGE-1/2/L、EM、pass@1；相对各 reference 分数至少 99%，另要求平均生成 token 数在 145.9 的 90%–110%，不能用高综合分抵掉某一门。Offline 检验大批量可用请求下的生成 token throughput；Server 在随机到达负载下绑定 P99 TTFT 2 s 与 TPOT 200 ms（[v4.1 LoadGen 配置](https://github.com/mlcommons/inference/blob/v4.1/mlperf.conf)）。不同质量门、division、实测系统精度/设备以及流量合同不能拼成通用 MoE 加速结论；此处没有采用单厂商性能数字。8 月 28 日勘误属 v4.0 的 preview 条目未在下一轮补 available 验证，不是 v4.1 新套件撤回。Ch66 的「从目标到证据，而不是从指标到目标」与「性能与准确性需要不同负载时」已分别覆盖质量、生成长度和性能运行不可拼接的验收边界；本轮精确阈值留在报告。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。
- 本窗终态保留项：[智谱 KDD 回顾](https://www.zhipuai.cn/zh/news/69) 发布页标 9 月 12 日，只说在会上介绍 GLM-4-Plus、GLM-4V-Plus 与 CogView3-Plus；窗边二手报道分别写 28/29 日，未取得同期主办方公开场次或带可核日的官方发布。不用于正面证据，不进入 Books，不支持无遗漏断言；取得同期可定日的官方讲稿、公告或 KDD 发布录影，只重开 SRC-ZAI 该行。在 HF 当天可确认的 CogVideoX-5B card 更新不是这些模型的发布日期。
- Anthropic、Google、Meta、MiniMax 当日研究截面及 Seed 目录差额，已查目前可见官方记录及定向相关题材，无法验证剩余部分。取得 08-28 期原始目录页、能解释差额的页或带可核日期的具名作者正文，只重开对应来源。混元及不可分材料和用户暂停的 OpenReview 事项仅在用户恢复授权后重开；不以替代来源代跑。AI for Science 不在阶段范围。

## 6. 复核

复核者：`root`（未撰写该日报的独立复核角色）
结论：通过

复核了 14 个每日来源及 MLCommons 的实际触发、22 个家族的公告日与精确正文、6 项修订增量，以及发现记录中的不合范围、旧工件和非实质修订样本。使用当日 New 榜而非 GameNGen 提交日，以 v4.1 版本规则核质量门和场景阈值，与同日 v4.0 勘误分开；检查 Co-LLM 的 Mixtral 对照、C3DM 的真实实验差额、USDM、MPC-Pipe、Tora 与 Explain then Rank 的原精确版本。确认了 Ch25 的已有覆盖及历史帧增广、TEAL、WiM 和评价应沿既有位置判断，本次没有新落书稿；终态缺档不当零命中。V3 格式与一致性校验通过。
