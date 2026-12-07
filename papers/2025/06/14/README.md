# Daily Research — 2025-06-14

**规范：** V3
**窗口：** 2025-06-13 ～ 2025-06-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:21:23+08:00

## 1. 结论

按 2025-06-13 BJT 归属，保留 37 个唯一家族（Anthropic 工程文 1、arXiv v1 36；标准 28、深入 9）。这不是原始命中数，不包括更早正文、日期不定项或仅有相关题词的命中。Books 整合 1 项、已有覆盖 6 项、仅报告 30 项。隐私、安全与具身安全项在 5–6 分仍定点深读实际影响的防御／验收，不扩至攻击方法。

TD-Pipe 在离线吞吐目标下比较切相位的 pipeline 气泡与继续处理薄微批的浪费，不能外推交互尾延迟；Anthropic 的并行检索是已发布工程做法，但批间同步等待与 token 成本仍在，内部对照不能单独证明拓扑的作用。Duo 的三项核心结论与相同采样对照早已公开，不计作当日增量。Ch56 的 TD-Pipe 段已落盘，通过了写后及日级独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 首屏＋窗口日期和模型/训练/系统主题定向检索；[官方模型日志](https://help.openai.com/en/articles/9624314-model-release-notes) 06-10 o3-pro 与 [ChatGPT 日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 06-12 产品配置是相邻线索，不以项目功能增项推出新系统机制 | 已检查 | Research 首屏不是 2025-06 历史事件全集；本主题检索未确认窗内正文 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)＋[Engineering 历史结果](https://www.anthropic.com/engineering?type=research) 2025 年 04-18 / 06-13 / 06-26 段，[Alignment Blog](https://alignment.anthropic.com/2025/unsupervised-elicitation/) 明示 ICM 早稿 06-11；工程文核可见日期及结构化发布日期 | 已检查 | 1 家族入选；采用当前可读官方工程文，未核历史逐字快照 |
| SRC-GOOGLE-AI | [DeepMind 历史档第 7 页](https://deepmind.google/blog/page/7/) 六月切片、[Google Research Blog 2025-06 档](https://research.google/blog/2025/06/) 06-03/05/06 跳到 06-23、[Publications](https://research.google/pubs/) 限日期和主线题词查漏 | 受阻 | Google OpenReview 指定条目 FDruZlKWUb 按用户指令停止；不请求原件或替代，让它不参与覆盖/采用断言 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)＋[Global Search P8](https://ai.meta.com/global_search/?page=8) 夹查 06-11/13/27，多模态/评估相关含 June 13 Measuring multi-calibration；另确认 V-JEPA 2 在 06-11 | 已检查 | 窗内目录命中 Measuring multi-calibration，题摘判断排除；不声称整站无遗漏 |
| SRC-QWEN | [历史 Blog](https://qwenlm.github.io/blog/) 与 [Qwen3 Embedding 原文](https://qwenlm.github.io/blog/qwen3-embedding/) HTML 2025-06-05T21:00:00+08:00；限定 06-12～14 的发布及表征/架构/训练主题捕获 | 已检查 | 博客迁移，当前首屏和日期检索不能证明历史清单全；未确认窗内正文 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)→[官方 Change Log](https://api-docs.deepseek.com/updates/)，实际 2025 年 05-28 R1 版本后跳至 08-21 V3.1；[透明度页](https://deepseek.com/en/transparency/) 模型条目作定点补检 | 已检查 | 限模型/研究发布和变更日志节段，未见窗内机制；不扩扫每个仓库 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 目录历史段、[Kimi Research Blog](https://www.kimi.com/en/blog/) 原档显示 Kimi-Dev 06-17、Researcher 06-20，辅查 [MoonshotAI 项目索引](https://github.com/MoonshotAI) 具名发布 | 已检查 | 未确认窗内本主题原文，非 GitHub 全组织历史 |
| SRC-TENCENT-HUNYUAN | 遵用户停止指令，未访问默认入口、搜索或替代入口 | 受阻 | 未覆盖；获用户明确授权才重开；不进入 Books 或覆盖断言 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research) 工具访问超时且未恢复 2025-06 历史目录；[GLM-4 更新记录](https://github.com/zai-org/GLM-4) 04-14 / 07-02 与 [GLM-V](https://github.com/zai-org/GLM-V) 技术报告 07-01 区间和 [官方发布说明](https://docs.z.ai/release-notes/new-released) 定点补检 | 受阻 | 可用替代只证明列示发布，不覆盖所有历史研究论文 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与 [论文目录](https://seed.bytedance.com/en/public_papers) 首屏；日期与模型/视觉生成定向回到 [06-10 CVPR 预告](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks)、[06-11 Seedance](https://seed.bytedance.com/en/public_papers/seedance-1-0-exploring-the-boundaries-of-video-generation-models)、[06-25 Seed1.6 工程文](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6) | 已检查 | 目录首屏为现行数据；6/13 CDT 讲话为日程，非本窗首次公开正文；未确认新候选 |
| SRC-BAIDU-ERNIE | [ERNIE 研究/技术博客](https://ernie.baidu.com/blog/zh/)→日期和文心模型定向查询，[06-30 ERNIE 4.5 正式开源](https://ernie.baidu.com/blog/zh/posts/ernie4.5/) 核该事件，辅查 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) | 已检查 | 历史首页被重路由到当前内容，命中不足以重建完整日档 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/)＋[MiMo repo](https://github.com/XiaomiMiMo/MiMo) 技术/更新段（05-30 7B-RL-0530）及日期主题定向检索 | 已检查 | 没有可读 06-13 日目录，未确认窗内独立技术发布 |
| SRC-MINIMAX | [官方 Blog/News](https://www.minimax.io/news) 官方 [MiniMax-M1](https://www.minimax.io/news/minimaxm1) 06-16、[Hailuo 02](https://www.minimax.io/news/minimax-hailuo-02) 06-18 与日期主题定向检索的相邻原件 | 已检查 | 有限发布档，不声称今天的动态目录代表历史日档 |
| SRC-ARXIV | 官方高级检索与五组主题 × DataCite 日期与分类联合，按 arXiv ID 去重，逐件精确公告区间；[检索式、停点与日期核验](../_sources/daily-20250614/RESEARCH_20261123.md) | 受阻 | 确切日期成员在下列候选；三项具体跨日身份和完整旧日主题公告未恢复；不把登记和最新替换注册为同一事件 |
| SRC-OPENREVIEW | 具名 AWP ICML ES-FoMo III workshop 触发；[AWP forum](https://openreview.net/forum?id=cy6uCZcua5) 返回验证页；API/PDF curl 均 403。另查 [ICML 2025 workshop 归档](https://icml.cc/Downloads/2025)、[MERL 原文记录](https://www.merl.com/publications/docs/TR2025-111.pdf) 与可读 ICLR DeLTa 同题原件 | 受阻 | AWP 的论坛公开元数据未取；MERL 原文日期 07-31，本窗 arXiv v1 正文可核。Google 指定条目仍停 |
| 表外：[CVPR/CVF](https://cvpr.thecvf.com/Conferences/2025) | 只定点核 [Proceedings 发布消息](https://cvpr.thecvf.com/Conferences/2025) 的 06-12、[06-13 奖项](https://cvpr.thecvf.com/Conferences/2025/News/Awards_Press) 与 Seed 两讲时点；主会 06-13～15 不是正文日期 | 已检查 | 会议 award 不新增机制，且正式收录不搬移先公开论文；未扩扫整届 |
| SRC-USENIX | 只为 SOFT 同身份核 [USENIX Security ’25 正式稿](https://www.usenix.org/conference/usenixsecurity25/presentation/zhang-kaiyuan)，归档为 August 2025。不扫描全会。 | 已检查 | 正式发表不替代更早可核 arXiv v1，未把新版材料并入本窗。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) | 2025-06-13 | 把可独立检索分支的 context／工具执行拆给 worker，而不是单 Agent 顺次搜索；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [TD-Pipe: Temporally-Disaggregated Pipeline Parallelism Architecture for High-Throughput LLM Inference](https://arxiv.org/html/2506.10470v1) | 2025-06-13 | 同一套按层 pipeline 分时处理 P/D，把切换气泡与变薄微批的空转放在同一决策；3+2+2=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [AWP: Activation-Aware Weight Pruning and Quantization with Projected Gradient Descent](https://arxiv.org/html/2506.10205v1) | 2025-06-13 | 以共同层输出重构目标比较联合剪枝+低位量化与顺次管线；2+1+2=5 | 标准完成 | 仅报告 |
| [Towards Understanding Bugs in Distributed Training and Inference Frameworks for Large Language Models](https://arxiv.org/html/2506.10426v1) | 2025-06-13 | 已修 bug 证据把可见症状与跨 rank、dtype、分配/同步根因分开；2+2+2=6 | 标准完成 | 仅报告 |
| [Accelerating Diffusion Large Language Models with SlowFast Sampling: The Three Golden Principles](https://arxiv.org/html/2506.10848v1) | 2025-06-13 | 先用边界稳定性估计探查、再并行揭示局部高置信区域，缓存是另一个旋钮；2+2+2=6 | 标准完成 | 仅报告 |
| [Self-Adapting Language Models](https://arxiv.org/html/2506.10943v1) | 2025-06-13 | 模型提出 self-edit，实际执行 LoRA 更新后评分再训练提议者；2+2+3=7 | 深入完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [Farseer: A Refined Scaling Law in Large Language Models](https://arxiv.org/html/2506.10972v1) | 2025-06-13 | 用固定数据倍数的验证差分诊断 N×D 交互，并以离网留出 BPC 检验拟合；2+2+2=6 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md) |
| [Beyond Attention or Similarity: Maximizing Conditional Diversity for Token Pruning in MLLMs](https://arxiv.org/html/2506.10967v1) | 2025-06-13 | 条件 DPP 同时区分冗余和指令相关，替代只取注意力或纯相似度；2+1+3=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [ReCUT: Balancing Reasoning Length and Accuracy in LLMs via Stepwise Trails and Preference Optimization](https://arxiv.org/html/2506.10822v1) | 2025-06-13 | 在中间 reasoning prefix 分支构造长短偏好，再分别训长度与正确性权重；2+1+2=5 | 标准完成 | 仅报告 |
| [Burn After Reading: Do Multimodal Large Language Models Truly Capture Order of Events in Image Sequences?](https://arxiv.org/html/2506.10415v1) | 2025-06-13 | 用同一事件组的 grounding 对照定位排序失效，而不把认出图像当相对顺序理解；2+2+2=6 | 标准完成 | 仅报告 |
| [Time To Impeach LLM-as-a-Judge: Programs are the Future of Evaluation](https://arxiv.org/html/2506.10403v1) | 2025-06-13 | 把部分逐例 judge 调用提前成可版本化本地程序与弱标签聚合；2+2+2=6 | 标准完成 | 仅报告 |
| [Discovering Hierarchical Latent Capabilities of Language Models via Causal Representation Learning](https://arxiv.org/html/2506.10378v1) | 2025-06-13 | 对 leaderboard 分层保留 base-family，使能力因素相关性不全由祖先模型驱动；2+1+2=5 | 标准完成 | 仅报告 |
| [ClusterUCB: Efficient Gradient-Based Data Selection for Targeted Fine-Tuning of LLMs](https://arxiv.org/html/2506.10288v1) | 2025-06-13 | 按梯度簇分配后续 influence 测算预算，而不把所有样本每轮重扫；2+1+2=5 | 标准完成 | 仅报告 |
| [M4V: Multi-Modal Mamba for Text-to-Video Generation](https://arxiv.org/html/2506.10915v1) | 2025-06-13 | 把视频扩散块的视觉/文字交互改作双向 token 重排＋register，而不是直接移植单向序列器；2+2+2=6 | 标准完成 | 仅报告 |
| [What Exactly Does Guidance Do in Masked Discrete Diffusion Models](https://arxiv.org/html/2506.10971v1) | 2025-06-13 | 同一 guidance 下单位置 tilted target 与多位置路径后果不可直接套用；2+1+3=6 | 标准完成 | 仅报告 |
| [EfficientVLA: Training-Free Acceleration and Compression for Vision-Language-Action Models](https://arxiv.org/html/2506.10100v1) | 2025-06-13 | 语言层、视觉 token 和扩散动作头缓存按不同冗余分账，单点 FLOP 省不代表机器人速度；2+2+2=6 | 标准完成 | 仅报告 |
| [TableRAG: A Retrieval Augmented Generation Framework for Heterogeneous Document Reasoning](https://arxiv.org/html/2506.10380v1) | 2025-06-13 | 保留表的关系语义并让 SQL 执行中间聚合，而不是让扁平文本 chunk 同时当检索与计算表示；2+2+2=6 | 标准完成 | 仅报告 |
| [Mirage-1: Augmenting and Updating GUI Agent with Hierarchical Multimodal Skills](https://arxiv.org/html/2506.10387v1) | 2025-06-13 | 把离线轨迹分级变成在线规划和动作树先验，而不是回放固定示例；2+1+2=5 | 标准完成 | 仅报告 |
| [Understanding In-Context Learning on Structured Manifolds: Bridging Attention to Kernel Methods](https://arxiv.org/html/2506.10959v1) | 2025-06-13 | 在有内在几何的数据上，构造用 attention 近似核估计并把 prompt 样本与训练任务数分账；2+1+3=6 | 标准完成 | 仅报告 |
| [SWE-Factory: Your Automated Factory for Issue Resolution Training Data and Evaluation Benchmarks](https://arxiv.org/html/2506.10954v1) | 2025-06-13 | 把原/修复态可执行测试环境与 fail-to-pass 判分变成可筛的训练数据合同；2+2+2=6 | 标准完成 | 仅报告 |
| [ViCrit: A Verifiable Reinforcement Learning Proxy Task for Visual Perception in VLMs](https://arxiv.org/html/2506.10128v1) | 2025-06-13 | 把困难的图文瑕疵定位压成可判分 span，使奖励无需给整段主观描述打分；2+2+2=6 | 标准完成 | 仅报告 |
| [Pisces: An Auto-regressive Foundation Model for Image Understanding and Generation](https://arxiv.org/html/2506.10395v1) | 2025-06-13 | 统一 AR 主干而解耦理解与生成的视觉载荷、保留后端像素重构；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) |
| [RationalVLA: A Rational Vision-Language-Action Model with Dual System](https://arxiv.org/html/2506.10826v1) | 2025-06-13 | 把不可执行指令拒绝与有效指令任务成功分开，并用显式 latent 连接高层识别与低层动作；2+2+2=6 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [GUARD: Guided Unlearning and Retention via Data Attribution for Large Language Models](https://arxiv.org/html/2506.10946v1) | 2025-06-13 | 以 forget-retain 的样本耦合改变 unlearning 权重；保留损失必须与遗忘尺度共同验；2+2+2=6 | 深入完成 | 仅报告 |
| [SoK: Evaluating Jailbreak Guardrails for Large Language Models](https://arxiv.org/html/2506.10597v1) | 2025-06-13 | 把入口、生成中、输出后控制的延迟、拒绝代价与安全效果拆成不同轴；2+2+2=6 | 深入完成 | 仅报告 |
| [Disclosure Audits for LLM Agents](https://arxiv.org/html/2506.10171v1) | 2025-06-13 | 隐私审计把逐轮信息累积与直接输出分开，而非只测单轮敏感字符串；2+2+2=6 | 深入完成 | 仅报告 |
| [Monitoring Decomposition Attacks in LLMs with Lightweight Sequential Monitors](https://arxiv.org/html/2506.10949v1) | 2025-06-13 | 把防御通过定义为伤害边界前及时阻断，同时验对正常交互的误拦；2+2+2=6 | 深入完成 | 仅报告 |
| [SOFT: Selective Data Obfuscation for Protecting LLM Fine-tuning against Membership Inference Attacks](https://arxiv.org/html/2506.10424v1) | 2025-06-13 | 以数据替换调整微调样本的逐例记忆风险，并把效用退化作为同一验收；2+2+2=6 | 深入完成 | 仅报告 |
| [Code Execution as Grounded Supervision for LLM Reasoning](https://arxiv.org/html/2506.10343v1) | 2025-06-13 | 用实际执行中的中间状态约束 CoT 训练标签，区分最后通过与每步曾执行；2+1+2=5 | 标准完成 | 仅报告 |
| [PAL: Probing Audio Encoders via LLMs - A Study of Information Transfer from Audio Encoders to LLMs](https://arxiv.org/html/2506.10423v1) | 2025-06-13 | 把音频全量状态只接到选定 attention，省逐层 FFN，不把音频跨层传播当必要条件；2+2+2=6 | 标准完成 | 仅报告 |
| [Spelling-out is not Straightforward: LLMs' Capability of Tokenization from Token to Characters](https://arxiv.org/html/2506.10641v1) | 2025-06-13 | 将 token 映射回字符的能力分解成 embedding 可读性与上层重建；2+1+2=5 | 标准完成 | 仅报告 |
| [Do Language Models Have Bayesian Brains? Distinguishing Stochastic and Deterministic Decision Patterns within Large Language Models](https://arxiv.org/html/2506.10268v1) | 2025-06-13 | 非零采样温度也可出现近确定性选择，模拟 Gibbs 的平稳状态未必是模型的真实先验；2+1+2=5 | 标准完成 | 仅报告 |
| [Precise Zero-Shot Pointwise Ranking with LLMs through Post-Aggregated Global Context Information](https://arxiv.org/html/2506.10859v1) | 2025-06-13 | 先生成全局公共锚点，再用可并行逐文档比较弥补各自打分量尺不一致；2+1+2=5 | 标准完成 | 仅报告 |
| [VideoDeepResearch: Long Video Understanding With Agentic Tool Using](https://arxiv.org/html/2506.10821v1) | 2025-06-13 | 长视频使用分步证据读取，按途中信息主动回到新片段而非固定一次选帧；2+2+2=6 | 标准完成 | 仅报告 |
| [Beyond Single-User Dialogue: Assessing Multi-User Dialogue State Tracking Capabilities of Large Language Models](https://arxiv.org/html/2506.10504v1) | 2025-06-13 | 对照同对话加入第二说话者，显示单一 user 状态跟踪分数不验发言归属；2+1+2=5 | 标准完成 | 仅报告 |
| [Fine-Grained Perturbation Guidance via Attention Head Selection](https://arxiv.org/html/2506.10978v1) | 2025-06-13 | 将整层 perturbation 换为 head 组合与连续强度，暴露统一扰动的异质性；2+1+2=5 | 标准完成 | 仅报告 |
| [ReGuidance: A Simple Diffusion Wrapper for Boosting Sample Quality on Hard Inverse Problems](https://arxiv.org/html/2506.10955v1) | 2025-06-13 | 把已有重建映回生成 prior 再应用测量 guidance，低信号时用于减轻偏离数据流形；2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)

官方 Architecture overview / Effective evaluation / Production reliability / Appendix：lead 保存计划、以独立 context 并发分派，回收一批全部结果后决定再分派或汇总，末端单列 citation 处理；大载荷可存入外部 artifact、返回引用，失败时 checkpoint/确定性 retry 并结合工具失败反馈。子 Agent 并行不等 lead 可以在途调度；当前是批间同步等待，最慢 worker 可阻塞，异步只是设想。内部 Research eval 中 Opus 4 lead + Sonnet 4 子 Agent 对单 Opus 4 报告 90.2% 改进；任务数量、重复与匹配 token/工具费用对照 Not Disclosed，不是 90.2 个百分点也不能归因纯拓扑。约 15 倍 token 的分母是普通聊天，不是该对照的单 Agent；BrowseComp 中 token 与表现的解释度也不等独立因果。初期约 20 条用于开发迭代，不等 90.2% 那组独立样本；模型 rubric 衡量事实、引用、覆盖、来源和工具，人评发现过内容农场和边缘失败，不能把 judge 与人工复核等同。Ch82“典型拓扑”“扩展 Agent 数量之前，先测量 Coordination Tax”“把新增信息与新增流程分开验收”已经约束独立分解、预算、合并验收与串行对照；本案例不新增通用机制。

### [TD-Pipe: Temporally-Disaggregated Pipeline Parallelism Architecture for High-Throughput LLM Inference](https://arxiv.org/html/2506.10470v1)

v1 §2.3、§3.1–3.5、§4.1–4.4：P/D 用同组分层设备，传 activation 而非将整个 KV 交往独立 Decode 池。Prefill 时预测输出长度，按离散未来步估 KV 峰值，不是 OOM 保证；Decode 按滑窗微批请求数暂扣/补回存活请求，长短 KV 混合时只是近似。回 Prefill 时比较当前薄批的利用效率与换相位的流水线气泡；不是通常只以空 slot 触发的 exclusive batching。四卡 PCIe 单节点分别用 L20 48GB 或 A100 80GB；Table 2 的 Llama2-13B-chat/70B-chat 为 FP16，Qwen2.5-32B-Instruct 为 BF16。ShareGPT 5,000 条、输入小于 1024 tokens，统计整批 tokens/s；图 11 最高为 TP+分批的 1.91 倍、PP+分批的 2.73 倍，混批/分块 PP 是另一个对照，增显存带来的收益也不能全归调度。该实验没有在线并发请求或服务 SLO 证据。Ch56“Exclusive Batching 的 Phase Switch 是 Workload-dependent State”小节的新增段已经独立写后复核，区分排空/重新填流水线与剩余微批太薄。

### [AWP: Activation-Aware Weight Pruning and Quantization with Projected Gradient Descent](https://arxiv.org/html/2506.10205v1)

v1 §3–4：用校准激活约束原层与压缩层的输出差，在 PGD 每次迭代投影到保留权重与目标位宽；联合实验先升稀疏率再量化并重新施加 mask，不是无条件的最近点联合投影。Llama-2 7/13B 剪枝用 128×2048 C4 校准；Llama-3.1 8B 单独 group-128 权重量化用小 Pile 集，WikiText2 4/3-bit 对照有收益、2-bit 所有路线质量很差；Llama-3.1-8B 和 Llama-3.2-1B 的联合结果只支持当次剪枝比例和码宽的 PPL 比较。压缩迭代费用、mask/scale/layout 与目标 sparse kernel 另验，不把粗略等效 bits 当可部署净收益。标注 ICML workshop 与 7/31 MERL 副本未给出本窗更早可访问正文。

### [Towards Understanding Bugs in Distributed Training and Inference Frameworks for Large Language Models](https://arxiv.org/html/2506.10426v1)

v1 §II-B–D、§III-B/C、§IV-B：308 是 DeepSpeed、Megatron-LM、Colossal-AI 的关闭 bug 标签 issue 中匹配已合并 PR 的去重样本，阶段不明的部分不进按阶段比较。同一种 crash、性能下降或 hang 可来自不同根因；误判日志模块问题的例子最后由通信精度身份差异解释，最低复现规模也会改变能否观察症状。按固定样本标注、必要时第三作者仲裁；48% ≤10 LOC 是 patch 长度分布，不能推出排障简单、训练比推理更常故障或自动修复可靠。没有总体运行暴露量，日志/rank/精度的排查只作有界观察。

### [Accelerating Diffusion Large Language Models with SlowFast Sampling: The Three Golden Principles](https://arxiv.org/html/2506.10848v1)

v1 §3.2/3.3、§4.1–4.3：慢阶段保守 top-k，记录最远高置信位置的历史波动；局部 span 稳定后才快速揭示，阈值不够时回退到选少数位置。作者另提 span 外复用，与仅减少 denoise 调用的贡献分开；最大探查步数到期时，正文对取最后位置/均值/保守回退有不同描述，不补唯一实现。LLaDA 8B 和 Dream 7B、RTX 4090；Fig.2 GPQA 8-shot、长度 1024 的 15.63× 与加缓存 34.22× 是相对相应低速对照的吞吐，不能与 Table 2 另一 GPQA baseline 合并，也不授在线并发或同答案质量。Ch24 现有保守 unmask 与 cache-validity 分责，不加入未经代码消歧的新 recipe。

### [Self-Adapting Language Models](https://arxiv.org/html/2506.10943v1)

v1 §3.1–3.2、§4.1–4.2、§5、附录 A/B：Qwen2.5-7B 知识写入分支用 passage 派生文本作 LoRA SFT，再在不给原 passage 的问答验更新；Llama-3.2-1B-Instruct ARC 分支提议 augmentation/训练设置，用留出项的效果作为外环奖励，而非让模型自己评价自己说法。ARC 的 72.5% vs 未经 RL 自写编辑 20% 属受限改编筛选，未超 oracle TTT；知识分支持续写入有旧知识回退。采多个提议、内环实际反传和回归都付费，文中外环用 stop-gradient 与接受成功编辑的监督更新，不是任意生产流量持续自训。Ch29“Test-time Self-training 把参数更新带入请求生命周期”已把更新、保留、隔离与 rollback 划分；外环是受限提议来源，不改变这些长期边界。

### [Farseer: A Refined Scaling Law in Large Language Models](https://arxiv.org/html/2506.10972v1)

v1 §2.2、§3.1、§4.2/4.3、§5.3：同一 N 对 D 作倍数差分消掉仅依 N 的残项，以数据改变量对 N 的依赖诊断固定独立指数失配；Llama 类、65,536 BPE、context 2048、排除 embedding 计 N，同一留出 30M-token 上算 BPC。基线配方六个外推位置，相对 BPC 误差均值 0.50% vs Chinchilla 2.68%；摘要“433% reduction”方向不可用，§4.3 的 433% 是以后者相对前者的增量，保原误差口径。双语另配方重新拟合，不是同参数跨域；以 6ND 规划 D/N 是拟合面 argmin，不是前沿实测预算或普遍最优。Ch7“从单轴经验律到联合可检验外推”与“参数、数据和 Compute 不能独立解释”已经解释联合拟合、可辨识性及留出尺度的约束。

### [Beyond Attention or Similarity: Maximizing Conditional Diversity for Token Pruning in MLLMs](https://arxiv.org/html/2506.10967v1)

v1 §3.2–3.4、§4.1–4.3/§4.6：用 instruction relevance 缩放视觉相似 kernel，再对联合保留子集作 greedy DPP；训练免除不等 margin 搜索免费，原图编码与选择/gather 仍在。LLaVA-1.5 7B 的 576→32 保留约 94.3% 平均得分，并不等单项无损；VizWiz 的泛问相关性提示弱，高分辨率条件须单独比较。FLOP、GPU CUDA latency 和端到端服务的分母不同，也不能将 token 筛选当恢复视觉事实。Ch23“固定预算要先分配信息责任，再选择具体 Token”及其方向性压缩、指令相似与 DPP 小节已要求选择代理与证据资格分离。

### [ReCUT: Balancing Reasoning Length and Accuracy in LLMs via Stepwise Trails and Preference Optimization](https://arxiv.org/html/2506.10822v1)

v1 §3、§4、§5.1/Table 2：逐步扩出可比较的长短轨迹，分别构造准确率和长度的偏好，再以 Gemini LLM 参数插值调折中；不以最终长度单目标保证无信息损失。8,000 个数学训练 QA，核 GSM8K、MATH500、AMC23、AIME24/25 的 Pass@1 和生成 token 数，与提示缩写、SFT、Direct-DPO 等对照。它衡量输出 token而不是同硬件墙钟；候选分支搜索与两次后训练的费用另计，不能推广到开放任务或所有插值比例。

### [Burn After Reading: Do Multimodal Large Language Models Truly Capture Order of Events in Image Sequences?](https://arxiv.org/html/2506.10415v1)

v1 §3.1–3.2、§4.2、Table 3：同设 event relation、句序、图序与单事件 grounding，按 grounding 条件切片以防只靠语言先验；系列模型可在单事件识别较好时仍错序，图序与句序难度也不同（所测最佳 53.8% 和 86.3%，不属同模型承诺）。38 个模型和该构造的图序对照只支持测试轴独立，不代表所有视频、因果理解或生产可靠性；不能将规模或偏好训练之间的横向差距当唯一因果。

### [Time To Impeach LLM-as-a-Judge: Programs are the Future of Evaluation](https://arxiv.org/html/2506.10403v1)

v1 §2.2–2.4、§3、Table 1：GPT-4o 先产可执行的多个维度代理，带 BERT 等依赖的程序为 pair 打分，弱监督聚合后可直接消费也可蒸馏。RewardBench Chat-Hard、Prometheus、JudgeLM 与同原任务的直接 judge 比较，不同数据和不同 stage 的估算价格不能混作实际成本结算。稳定复跑与可读规则不证明事实判断或少偏见；rubric、依赖、沙箱权限和人工标签独立验收才可考虑上线，不运行或复现生成程序。

### [Discovering Hierarchical Latent Capabilities of Language Models via Causal Representation Learning](https://arxiv.org/html/2506.10378v1)

v1 §3、§4.1–4.2：以 base model 条件排除一类共同变异，假设观测基准分数由少量 latent 线性混合，在模拟回收结构与 1,500+ 模型、6 项 Open LLM Leaderboard 上比较。IFEval SFT 是少数 base 的操作性参照；数学 latent 并无可逐一施加的干预，模型系谱、数据与表示假设仍可能生成同结构，不接受“通用→指令→数学”是真实唯一因果顺序。保留的是评价分层、对这类能力结论设更高因果资格。

### [ClusterUCB: Efficient Gradient-Based Data Selection for Targeted Fine-Tuning of LLMs](https://arxiv.org/html/2506.10288v1)

v1 §3.1–3.3、§4.1–4.2/Table 1：先用 warmup checkpoint、LoRA 梯度和低维投影/K-means 分簇，再以簇奖励统计和冷启动给后续 one-step approximation 分配抽样；第一轮全梯度和聚类仍付费。Llama-2-7B、选 5% 数据、主实验 influence 预算为数据的 20%，3 seeds；对照同预算随机重排和未限预算 LESS/Dynamic，报告的是打分预算与四个任务效果，不是整体训练墙钟保证；梯度漂移／簇内异质会破坏近似。

### [M4V: Multi-Modal Mamba for Text-to-Video Generation](https://arxiv.org/html/2506.10915v1)

v1 §3.2–3.3、§4：MM-DiM 以双向 multistream token 组合及视觉 registers 承载跨模态/时空信息。768×1280、241 帧的块级对照给出 55.44→29.52 TFLOPs，原文概称节省 45%；不把该概数当精确百分比，也不等同整条生成流水线的耗时。VBench 评价另用 121 帧、768p、每 prompt 5 个随机样本；训练还用了分辨率/长度 curriculum、VAE 与部分 attention 权重初始化，含内部与合成数据，不能把跨模型排名归因于单一 mixer。未测闭环世界状态或通用实时时延。

### [What Exactly Does Guidance Do in Masked Discrete Diffusion Models](https://arxiv.org/html/2506.10971v1)

v1 §3–4、§5：在 score 完全正确、连续反向动力学无离散化误差的吸收模型里，D=1 可以明确写出持续加权的目标 PMF 与 TV 收敛；D=2 需区别先揭示哪位置及另一个位置的条件分布，不是简单统一倾斜每个样本。有限低维数值模型用以核展不同类别的共享/特有支持，理论快收敛不等低 NFE 实际质量，不能替任意高维采样定强 guidance。

### [EfficientVLA: Training-Free Acceleration and Compression for Vision-Language-Action Models](https://arxiv.org/html/2506.10100v1)

v1 §3–4/Table 2：在 CogACT 的非连续语言层选择、视觉重要性/多样性与 action head 的跨去噪步中间值复用联合实验中，SIMPLER/A40、224×224 input 的单步推理为 1.93×，Visual Matching 四项平均成功率 74.8→74.2%，部分任务方向不同；不是完整控制闭环，更不是实体机器人或紧急响应延迟保证。联合运行还做 MLP sparsity，不可把总收益全归一种 cache；动作质量过关与部署周期/成本须分别测。

### [TableRAG: A Retrieval Augmented Generation Framework for Heterogeneous Document Reasoning](https://arxiv.org/html/2506.10380v1)

v1 §3、§4–5.2、§7：按上下文拆问并交替做文档检索/SQL，再组合中间值；验证集 HeteQA 304 题由表操作和可执行 SQL/Python 导出，82% 单源，不是泛互联网表场景。与 ReAct、单纯检索及专用模型作同任务对比，错误仍会从检索、SQL、联合条件传递；用 SQL 当计算证据不代表表已找到、程序正确或有外部写入授权。Ch76 原则不用这一局部实验替代。

### [Mirage-1: Augmenting and Updating GUI Agent with Hierarchical Multimodal Skills](https://arxiv.org/html/2506.10387v1)

v1 §3.2–3.4、§4.1/4.4：执行、core、meta 三层技能支撑不同粒度节点，SA-MCTS 用已提炼技能与 model reflector 缩小在线 GUI 行为搜索；实验对照 AndroidWorld、MobileMiniWoB++、Mind2Web-Live、AndroidLH，随静态/实时接口而变，作者性能来自含较强 planner 与多工具的组合。局部减少分支不能用作整个交互墙钟/调用账或无副作用承诺；预测后果不是观测状态，失败仍需验权限和真实效果。

### [Understanding In-Context Learning on Structured Manifolds: Bridging Attention to Kernel Methods](https://arxiv.org/html/2506.10959v1)

v1 §3、Theorem 1/§4.2、§5–6：紧致 Riemannian 流形上的 Hölder 回归，数据的内在维度和覆盖条件限住复杂度；构造令 attention 实现核式预测，训练任务足够多时可达到有对数因子的 minimax 率。prompt 样本数和跨任务经验是两项约束，指数也须分清依赖内在维度而不是说随 prompt 指数减少。合成得分和 Gaussian kernel 相关不证明真实 LLM 固定采用该算法，函数族、噪声与固定长度假设均保留。

### [SWE-Factory: Your Automated Factory for Issue Resolution Training Data and Evaluation Benchmarks](https://arxiv.org/html/2506.10954v1)

v1 §2.1/2.4–2.5 与 §3–4：SWE-Builder 建立可执行环境，用统一的测试结果核原状态和修复状态。Table 3 中 671 个 issue、4 种语言的 GPT-4.1-mini 配置生成 384/671 个实例（57.2%），有效 269/671（40.1%）；§3.2 的平均推理加评估成本是每任务 $0.045，不是每个有效实例的成本。Table 4 在 2,085 份可评日志上报告 pass/fail 状态识别，不能代替 Table 5 在 1,030 个合格实例上给出的 fail-to-pass 整体 precision 92%、recall 100%；原状态测试本身不可运行可造成误报。Table 5 的分母排除了无法构建或没有有效退出值的实例；这不是全部问题均可解决的证据，复现、隔离与训练污染要单独验收。

### [ViCrit: A Verifiable Reinforcement Learning Proxy Task for Visual Perception in VLMs](https://arxiv.org/html/2506.10128v1)

v1 §3.1–3.2、§4/5.1：在长人工图注中注入一次细粒错误，Qwen2.5-VL 全参 GRPO 根据错误 span 与格式奖励学习。答案主要 exact match，允许正确原文上下文附带，不把代理称完美语义等价。作者在自然图、抽象图与数学视觉任务对照有迁移，生成错误的分布和文本线索仍影响结果；能查一个错不证明可无遗漏描述整图、奖励完全无偏或能覆盖自然多错误。

### [Pisces: An Auto-regressive Foundation Model for Image Understanding and Generation](https://arxiv.org/html/2506.10395v1)

v1 §2.1–2.3、§4–5：理解和生成读不同视觉编码，主干对离散图像码生成，后端还用扩散解码补像素；统一调用界面不等一路视觉表征同时匹配语义识别与细节失真预算。理解多项与 GenEval 指令生成是两类评估，整个方案还换预训/SFT/分辨率，不把排行榜全归解耦编码。Ch23“统一 Visual Tokenizer 也可以拆分表示责任”已把共享接口和不同任务载荷/后端分开。

### [RationalVLA: A Rational Vision-Language-Action Model with Dual System](https://arxiv.org/html/2506.10826v1)

v1 §III 及 IV–V：RAMA 基于 CALVIN 的 14,412 条中 159 指令留作 test；每次先暴露不可执行指令，再测后续可执行链，后者的执行成功率不把拒绝的指令算作成功。双系统用高层 VLM 的动作 latent 驱动低层策略；接受门/拒绝与实际动作安全仍是不同消费者。作者比较直接 VLA 和预训练 VLM gate，实体试验规模与开放环境不具充分外推性；不能作碰撞、部件、人员安全认证。Ch26 已按执行前可行性、低层闭环和独立 safety envelope 分责。

### [GUARD: Guided Unlearning and Retention via Data Attribution for Large Language Models](https://arxiv.org/html/2506.10946v1)

v1 §3–5.2、Tables 1–4：以 proxy attribution 评估遗忘与保留样本的相互影响，改变 forget objective 的样本权重；理论结果受代理、目标与局部模型条件限制。v1 只写 TOFU 4,000 合成 QA、Phi-1.5B/Llama-2-7B、1/5/10% 忘记集与 GA、GD、KL 和 preference 对照，保留效果从 collapse 恢复不能当完全数据删除。Sacrifice rate 的分母是忘记幅度，带符号且对小分母敏感，要一起看 forget 与 retain 绝对值。后来的 MUSE/NPO 结果没有回灌本窗，只采质量—遗忘验收边界，不作为隐私或合规认证。

### [SoK: Evaluating Jailbreak Guardrails for Large Language Models](https://arxiv.org/html/2506.10597v1)

v1 §III-C、§IV-A、后续实验的度量约束：同类任务要同时报安全识别、正常请求损失与守护额外延迟；输出后判断等待生成、需多路前向的局部防线会延长关键路径，不能只按命中率评估。分类框架和有限实现/配置实验不授所有类型 guardrail 的性能排序，正常请求的标签与上游模型/策略版本会移动 trade-off；不从题库实验颁发部署安全证明，不展开规避内容。

### [Disclosure Audits for LLM Agents](https://arxiv.org/html/2506.10171v1)

v1 §3、§4.3、§5、§6.1/6.2：直接泄漏由 rubric judge 判断文本蕴含，间接侧由已知真值、推断置信和轮次统计度量；应用任务完成、提前拒绝和暴露亦须从同一人口分账。作者只测试有限模拟场景和模型，不能由单轮通过证明历史组合无泄漏，也不能从预测猜对断言直接输出了私密值。受限案例用于说明多轮防御评价要记录泄漏口径与正常任务效用，不能代传输授权、脱敏或生产隐私审计。

### [Monitoring Decomposition Attacks in LLMs with Lightweight Sequential Monitors](https://arxiv.org/html/2506.10949v1)

v1 §3.1–3.2、§4.1–4.2：防御 monitor 对累计交互上下文决策；提前拦截率以有害事件的标注时间为界，正常一轮误停算该整段的 FP。Table 2 同任务单输入监测对照与 Fig.5 成本曲线分别观测检测和 API 价格，不能把标注停止点视任意环境的已知 oracle；验证集调 rubric 后须用不同测试记录，各任务 F1 亦明显不同。请求前缀重复输入、输出、等待均有费，不把小模型或有限题库的召回率当安全保证；仅保防御端评价合同，不记录攻击制作、测试复现或规避方法。

### [SOFT: Selective Data Obfuscation for Protecting LLM Fine-tuning against Membership Inference Attacks](https://arxiv.org/html/2506.10424v1)

v1 §3.2、§4–5：按微调数据与验证损失代理选择部分样本，用语义改写替换，然后比较隐私度量与任务效果。文章在 Pythia 及所选 Pile 子集下看到预训练到 full fine-tuning 的泄漏风险差异，减少损失型测试的成员可分性不等差分隐私、语义不泄漏或删除原记录；预热已见过原样本，改写模型本身另有接触和成本。不会写成无需数据分类授权或上线防外泄的一般方案。

### [Code Execution as Grounded Supervision for LLM Reasoning](https://arxiv.org/html/2506.10343v1)

v1 §2.2–2.3、§3.1–3.3：对程序求解问题记录执行状态，再翻译成自然语言训练轨迹，和直接生成的 CoT 作模型训练对照。确定的是那份程序对记录输入的 trace，不能担保程序规格、自然语言翻译的蕴含或模型后来照这条链推理。作者用多个推理数据集与生成 token 数评价，数据生成/执行/筛查要单列；没有完整延迟与执行可扩展性复现。

### [PAL: Probing Audio Encoders via LLMs - A Study of Information Transfer from Audio Encoders to LLMs](https://arxiv.org/html/2506.10423v1)

v1 §2.1–2.4、Tables 1/4、§4：基线将 audio tokens prepend，LAL 一类实验在选定层输入音频、attention 后只保留 text 过 FFN；组合 summary 路径把音频细节与跨层载荷分开。以 OpenAQA-5M 多阶段训练和分类语义相似、audio caption CIDEr/SPICE 看信息转移，不能由分数证明足够表示一切音频。v1 的接口与控制对照可以学习；不混入现版的跨模型吞吐最大值或据此宣布量产速度。

### [Spelling-out is not Straightforward: LLMs' Capability of Tokenization from Token to Characters](https://arxiv.org/html/2506.10641v1)

v1 §3–7：检查模型把整 token 逐字符拼出时的行为；用输入 embedding probe 与逐层输出、神经元分析及消融交叉比较。第一字符比后续字符更容易从输入向量读出，拼写正确也不等模型内部有显式字符分割器。probe 的容量、英文/词表人口、字符位置和随机基线限定结论；不挑选 tokenizer 或宣称所有语言模型同样分解。

### [Do Language Models Have Bayesian Brains? Distinguishing Stochastic and Deterministic Decision Patterns within Large Language Models](https://arxiv.org/html/2506.10268v1)

v1 §3.1–3.2、§4.1–4.2/§6：用已知确定/随机生成对照区分从选择频率采样与产生 MLE 式点估计，模拟迭代即使收敛也可能得到假先验。CoinFlip、LifeExpectancy 对不同 LLM、问题及温度表现不一致；提示接受率和输出解释都是多变量，拒绝从温度参数、单主题 tally 和模型采样输出逆推出普适 Bayesian brain。

### [Precise Zero-Shot Pointwise Ranking with LLMs through Post-Aggregated Global Context Information](https://arxiv.org/html/2506.10859v1)

v1 §3、§4：GCCP 先合并伪相关文档作为查询级公共条件，再逐文档相对锚点打分，与原 pointwise 分数后聚合；TREC DL/BEIR 对 pointwise 及相对打分比较。锚点摘要调用与源文档质量是新开销和失败来源，错误的初检会污染整个 query；沿用已支持的人口、top-k 与代价分母，不泛化为无需比较或所有延迟相同。

### [VideoDeepResearch: Long Video Understanding With Agentic Tool Using](https://arxiv.org/html/2506.10821v1)

v1 §2–3/T1 原名 VideoDeepResearch：DeepSeek-R1-0528 作为文本决策，检索视频/字幕并按需要让视觉 reader 局部读帧；无字幕数据集不能借这路工具，Qwen2.5VL-7B 和 Seed1.5VL-Pro 每次视觉输入最多 32 帧。比较四组 benchmark，其中同一视觉模型看似相同的帧上限不等相同累计调用、全视频预切片/编码或总 token；不能授线上完整成本。后来的 VideoExplorer 训练版不混入 v1。

### [Beyond Single-User Dialogue: Assessing Multi-User Dialogue State Tracking Capabilities of Large Language Models](https://arxiv.org/html/2506.10504v1)

v1 §2.2、§3.1–3.2、Limitations：向既有 DST 数据插入合成的第二说话者，zero-shot 跟踪在多方任务上下降；这类轻量对照改变的是会话人群和状态/证据归属，而不是部署新记忆组件。合成发言、说话人标注与模板会引入线索，只用来要求多说话者评估分桶，不把持续偏好混淆或数据授权风险定量外推。

### [Fine-Grained Perturbation Guidance via Attention Head Selection](https://arxiv.org/html/2506.10978v1)

v1 §3.1、§4.1–4.2、Fig.4–6：对单 head 或小集合逐步评价有针对的 perturbation，注意力图向 identity 回缩可调强度；SD3/FLUX 等有限目标效果不证明 head 某语义永久唯一、可跨 checkpoint 转移。所有候选生成、评价、选择成本以及额外指导前向应单计；选出有用头不等在线省掉这些成本。现版论文题名变化不改变本窗证据版本。

### [ReGuidance: A Simple Diffusion Wrapper for Boosting Sample Quality on Hard Inverse Problems](https://arxiv.org/html/2506.10955v1)

v1 §2.2、§3.1–3.4、Theorem 2 的假设：用初始候选沿无条件 PF-ODE 执行反演，作为后续 ODE-DPS 起点，与同算法随机初始及直接 posterior sampler 比较。ImageNet 256、有限 box-inpainting/超分尺度、A100-40GB 区分 measurement consistency 与 realism；理论仅特定混合分布与理想积分，实测数值与真实细节无保证。反演/求解都会花算力和时延，这里不是建议替换视频、文本或测量系统的通用 posterior。

## 5. 缺口与下一步

- 以下本窗终态保留项不用于正面证据、Books 或无遗漏断言。取得对应原件或用户明确解除停查时，只定点重开所受影响的条目。
- 本窗外部保留：腾讯混元及 Google OpenReview `FDruZlKWUb` 按用户要求停止，只在用户明确重新授权时定点重开。无代查、无替代猜测，不用于正面证据、Books 或无遗漏断言。
- 本窗日期保留：[Ambient Diffusion Omni](https://arxiv.org/abs/2506.10038)、[TaskCraft](https://arxiv.org/abs/2506.10055)、[Textual Bayes](https://arxiv.org/abs/2506.10060) 的 v1 日程下界与登记上界跨 06-12/13 BJT；现有精确可复算字段不能决定当窗归属。仅在官方旧日公告、权威公告日字段或能证明更早独立正文的作者原件可取时按 ID 定点重开；不用于正面证据、Books 或无遗漏断言。
- AWP 的 OpenReview 访问保留仅指其论坛公开状态；如后来取得可证早于 6/13 的同题公开正文及可靠日期，按该论坛 ID 定点复核首公开日。当前结论只由已读 arXiv v1 支持，不使用无法读到的 OpenReview 条目作证据。
- 历史机构目录和 arXiv 官方旧公告覆盖的缺口只限 §2 所列入口；用可核档案、确切可访问的首次正文或官方主题日列表定点补，不重复运行月份。

## 6. 复核

复核者：`/root/audit_20250614`（独立日级及 Books 写后）；`/root`（分批准入校准）

结论：通过

逐项核对 37 个最终候选的正文与处置，读 9 项深入的关键原件，定点抽核 11 项标准审阅的一手证据；另查 7 篇 arXiv 与一项 Meta 代表性排除、具名跨日及早稿信号。Duo 确认早发并移出本窗候选；修正三个 v1 题名、SWE-Factory 统计与标注分母、M4V 批形状与运算量、Farseer 章节定位及 TD-Pipe 的模型精度口径。独立回读 Ch56 的实改与相邻章节边界。未重跑历史宽列表、逐篇重读全文或触碰停查项。V3、本地引用和限定文件空白检查通过。
