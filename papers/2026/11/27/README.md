# Daily Research — 2026-11-27

**规范：** V3
**窗口：** 2026-11-26 ～ 2026-11-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-27T09:31:57+08:00

## 1. 结论

本窗保留 81 个材料家族：46 个标准审阅、35 个按高分、实质发布变化、纠错或重要修订深入。其中 4 个是先前家族的本窗重要修订，不重复评分。6 项写入 5 个现有章节，75 项仅报告；这些不是公告目录的原始规模，也不代表所有实验主张得到验证。

最值得留在设计判断里的是：比较并行 Agent 前，先给单体同样的验证和恢复基线；评价工具要区分拒答行为与回答内容；World Model 的动作编码和预测特征中实际可观察到的变化，都要在相信 rollout 或不确定性评分前检查。另收窄了软提示工件的可替换条件，并更新了词表搜索的最坏近似边界。未核来源和旧正式稿附件限制见 §5。周五无到期 Weekly。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/index/)日期上沿 11-24→11-20；[Perplexity and Intelligence 原文](https://openai.com/index/perplexity-and-intelligence/) 11-22；Private Inference 早已在 DevDay 披露、兴趣页无当窗技术发布证据。 | 已检查 | 不将转载或产品预约页当首发。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)编年从 11-25 Rust 至 11-23，Rust `article:published_time=2026-11-25T00:00:00Z`。 | 已检查 | CMS 修改落北京时间 11-26，本窗未见改变迁移结论；不重列上一日报。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 和 [News](https://deepmind.google/discover/blog/)相关原始发布日期至 11-18/23；[Google Research 11 月目录](https://research.google/blog/2026/11/) 11-25 Fuse→11-23；[官方播客发行](https://podcasts.apple.com/us/podcast/gemini-and-the-path-to-agi-with-koray-kavukcuoglu/id1476316441?i=1000802991291) 11-20 BJT。 | 受阻 | [Publication](https://research.google/pubs/) 仅年筛选；用户停查的具名家族不访问。未作按日全覆盖承诺。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与[现行研究站](https://research.meta.ai/) Latest 11-09 Muse Ember→11-06；按公开日期和模型研究主题停止。 | 受阻 | 旧 FAIR Publications 的登入墙限论文目录，不能由公开新闻页断言整站零命中。 |
| SRC-QWEN | [旧页](https://qwenlm.github.io/)重定向；恢复官方 Research 数据 [EN](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)、[中文](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)，各 41 条按 `extra.date` 字段排序；上沿均 11-16 10:00 +08，下一项 09-20。 | 已检查 | 所得为实际公开目录，25–27 日条目零；不等模型工程所有渠道。 |
| SRC-DEEPSEEK | [官方页](https://www.deepseek.com/)与 [News](https://deepseek.com/en/news/) 定点；研究上沿 06-24，其余已识别模型线索止 10-17。 | 已检查 | 未见当窗可核的研究发布。 |
| SRC-MOONSHOT | [平台](https://platform.kimi.com/blog)所见较旧；[Kimi Code Releases](https://github.com/MoonshotAI/kimi-code/releases)核 11-26 稳定 CLI/Desktop 与同日 canary 共四记录；Vendor Verifier 只是测试案变更。 | 已检查 | 同稳定修复仅计一家族，canary 默认关的实验不当生产保证。 |
| SRC-TENCENT-HUNYUAN | 遵守用户停查，不访问该组及替代路径。 | 受阻 | 不记为无发布。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 官方 SSR“全部”11-22→08-26，[release notes](https://docs.z.ai/release-notes/new-released)上沿 08-26，[组织](https://github.com/zai-org)所见相关更新到 11-23。 | 已检查 | 未见本窗研究或版本事件。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)上沿 11-14，置顶 Seedream 5.5 回原文 11-09。[VeOmni](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.14)稳定发行 11-26；隔离旧 PR 与当前 tag 边界。 | 已检查 | 未把 10 月各 PR 当同日机制首次公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 11-11→11-09，[ERNIE official releases](https://github.com/PaddlePaddle/ERNIE/releases) 可见 4.5 为 2025-06-30。 | 已检查 | 无本窗新机制条目。 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)研究上沿 06-29，[MiMo Code Releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)上沿 11-13；11-26 的两项代码更新是提醒格式/路径大小写。 | 已检查 | 无改变大模型行为的窗口内正式发布。 |
| SRC-MINIMAX | [H3 Family](https://www.minimax.io/blog/minimax-h3-family)时间 11-26T12:00:09Z；中文博客至 11-10、[Agent Tech Blog](https://code.minimax.io/docs/techblog) 至 11-05、MiniApps 无发行，只有普通应用改动。 | 已检查 | 正文是产品及合作回顾，Turbo-Fusion 可核制品已于 11-24 可见。 |
| SRC-ARXIV | [11-26 十二分类及停点](../_sources/daily-20261127/DISCOVERY.md)，保留实际期、主题、New/Cross/Replacement 和精确作者版本；只为具体身份点核 SE、CR 和 stat.ME。 | 已检查 | 已知早稿线索与必要范围外触点按 §5、回执隔离。 |
| SRC-OPENREVIEW | 只点核 NeurIPS 的三条确定家族：CogLoadBench、RAP、SparDA 的公开记录、作者 poster 与现有 arXiv；按 [官方日期字段口径](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 使用 odate 而非 pdate。 | 受阻 | 正式摘要正文足以核同一核心已早公开；部分 PDF attachment 不可读，不把日期元数据当全文逐字比对。 |
| SRC-LLAMA-CPP | 因 [作者 AMD dashboard](https://huggingface.co/blog/ggml-org/llamacpp-amd-bench)触发，点查 [稳定发布](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0)和三处有意义的受影响 PR；不扫历史。 | 已检查 | dashboard 只汇集测量，不单独给 runtime 机制家族。 |
| 表外：[NVIDIA Parse 作者文章](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin) | 只看 11-26 具名文章、作者测量说明与早版 DFlash2 出处。 | 已检查 | 对照限开发 checkpoints，不把旧 DFlash2、数据集 repo 创建日或单独奖励机制当本窗发现。 |
| 补检：[Hugging Face Blog](https://huggingface.co/blog?sort=desc) | 目标日期首屏线索止于 11-25 后；定点回核上面两原始工程项及 [Swarms 作者教程](https://huggingface.co/blog/training-swarms)。 | 已检查 | 教程同已公开的 s³ 实验，不整站抓取。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Kimi Code CLI 2.8.1 / Desktop 1.5.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.8.1) | 2026-11-26 | 恢复时的工具卸载以请求内已声明集合为准；持久历史不是当前 gateway 工具状态。 2 + 1 + 2 = 5 | 深入完成 | 仅报告：受影响声明—恢复合同的具体修复；不把精确产品消息顺序扩为 Agent 通则。 |
| [VeOmni v0.1.14](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.14) | 2026-11-26 | 在线媒体编码新增可选离线生产/消费方式，恢复要把缓存提交点与 dataloader cursor 绑定。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本化的缓存/恢复制品实例，不更换书稿通用 Data/Checkpoint 边界。 |
| [llama.cpp v1.1.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0) | 2026-11-26 | slot 恢复费用应与尚占 KV 的空闲槽分开；缓存命中不能当恢复已提交。 2 + 2 + 2 = 6 | 深入完成 | 仅报告：稳定版实现的 liveness 与缓存失效边界，不替换 Ch56 已有调度义务。 |
| [Building on Nemotron 3.5 Parse](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin) | 2026-11-26 | 文档输出格式、正确内容与终止需要共同验收；减少生成量本身不是速度或质量保证。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限文档训练对照及制品公告，不外推更强奖励或系统吞吐。 |
| [MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory](https://arxiv.org/html/2611.33174v1) | 2026-11-26 | 确定索引与生成式记忆不是同一写入合同；原轮次可作为可追溯读口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：原文保留的有界替代，不替换其它记忆接口。 |
| [Semantic Density Does Not Predict Agent-Memory Collapse](https://arxiv.org/html/2611.33184v1) | 2026-11-26 | 全局向量密度不宜作持续记忆的单一早停指标。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留预警失效与容量探针，不推广到全部记忆架构。 |
| [One Token, Many Lessons: Sliding-Window Attention within Gated Delta Networks](https://arxiv.org/html/2611.33257v1) | 2026-11-26 | 线性状态失败可能来自写入样本的构造，而不在更新公式。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch22 现有内容已分开局部层与状态写入；此项在固定更新器内比较静态卷积和内容相关输入采样，少数模型/窗口未建立额外本地读取成本与长依赖收益何时必需。 |
| [Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift](https://arxiv.org/html/2611.33302v1) | 2026-11-26 | 微调后不再输出旧行为不能直接推出旧表达已擦除。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：冻结可见行为不能替代表征或删除独立核验。 |
| [What Must LLM Agents Communicate? From Information Loss to Communication Failures](https://arxiv.org/html/2611.33318v1) | 2026-11-26 | 通信增量必须先说明信息充分性、端点是否知道查询，以及读者能否用信息。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：补全通信瓶颈的诊断实例，不把合成阈值写成 Agent SLA。 |
| [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://arxiv.org/html/2611.33468v1) | 2026-11-26 | 深层循环可供浅层更新监督，而且浅训练对推理中复用的共享块可能有效。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：与共享块和注入定位耦合的训练分支。 |
| [Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory](https://arxiv.org/html/2611.33612v1) | 2026-11-26 | 成功和失败记忆值得用两轴干预，不以条数作为能力增长。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界用途分离，不变更存储合同。 |
| [State Space Attention: Learning Context-Dependent Memory Retention](https://arxiv.org/html/2611.33625v1) | 2026-11-26 | 有界记忆选择可由未来读取的反证训练，不能只从被保留样本学习。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：这是具体训练结构，不把行为与服务 memory 一概等同。 |
| [PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL](https://arxiv.org/html/2611.33648v1) | 2026-11-26 | 工具使用成功和选择工具的倾向是不同的后训练变量。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于设计选择性保持的验收，不给通用 SFT 后缀建议。 |
| [Rethinking Knowledge Distillation for Diffusion Language Models](https://arxiv.org/html/2611.33670v1) | 2026-11-26 | AR 蒸馏直译到掩码去噪并非安全默认；老师样本规模增加也不保证改善。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：新的去噪训练边界，未替换通用蒸馏设计。 |
| [Faster and Better Query (FBQ): Learning Future-Position Probes from the First Generated Token](https://arxiv.org/html/2611.33679v1) | 2026-11-26 | 未来选择能用位置化的廉价探针，但 top-K 易翻转边界要单独验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择器训练与 serving 是否获益仍是两项验收。 |
| [Refusal Is Not Scored: A Coverage Limit in Content-Based Bias Evaluation](https://arxiv.org/html/2611.33690v1) | 2026-11-26 | 删掉拒答会改变可见人口；把它们加回内容评分仍可能掩盖拒答差异。 2 + 2 + 3 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)，保留全部请求机会并分报拒答与内容成绩。 |
| [FlashProve-Next: Verifiable Inference for Production LLM APIs](https://arxiv.org/html/2611.33741v1) | 2026-11-26 | 存在可对 native 数值路径声明的证明合同，但证明对象不是整个生产服务。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：理论、用合成验证和受限系统原型分开，未建立平台默认承诺。 |
| [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/html/2611.33757v1) | 2026-11-26 | 把失败经验绑定到实际触发事件可减少向原本正确流程施加同一次修复。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：触发选择协议的有限验证。 |
| [Pitfalls of Dependency-Ready Decoding for Masked Diffusion Language Models](https://arxiv.org/pdf/2611.33823v1) | 2026-11-26 | margin 足够时已能排除一次披露翻转，注意力权重并不是依赖关系真值。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：解码顺序选择反证，未提供可部署通用依赖 oracle。 |
| [When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction](https://arxiv.org/html/2611.33893v1) | 2026-11-26 | 先给单 Agent 同等验证与冷启动机会，再把收益归因于并行。 2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#delegation-应由任务状态与不确定性触发)，同参照的单体探测和同工作区冷会话。 |
| [Looped Models are Fast Multi-Token Predictors](https://arxiv.org/html/2611.33896v1) | 2026-11-26 | 浅循环多 token 草稿消费深的已验证前缀，可以把浅草稿与深上下文分离。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：循环模型多 token 草稿分支，未证明跨任意循环设计。 |
| [DiCALM: Converting Autoregressive Convolution-Attention Language Models into Discrete Diffusion Language Models](https://arxiv.org/html/2611.33919v1) | 2026-11-26 | 由 AR 迁到离散扩散时，短门控卷积的因果可见性也要随训练合同改。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能由该适配保任意架构迁移。 |
| [Reliable User Simulation in Complex Multi-Step Workflows](https://arxiv.org/html/2611.34044v1) | 2026-11-26 | 模拟用户也会从回复中借状态；可计量的助手失误不能全从结果反推。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟器 fidelity 应单验，不推广为线上真人结论。 |
| [Improving Tail-Augmented Speculative Drafting with Hidden State Mixing and Gradient Detach](https://arxiv.org/html/2611.34092v1) | 2026-11-26 | 用对齐的不同深度状态模拟 draft tail 与直接模拟验收不是同一权衡。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：同 verifier 下的训练配方，局部接受不能推出吞吐。 |
| [Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation](https://arxiv.org/html/2611.34276v1) | 2026-11-26 | 循环节省的独立参数放回哪个模块应在同 FLOP/参数下比较，而不只增加循环数。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：可比较尺度和便宜 ref 同时保留，不将比例写成统一处方。 |
| [Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL](https://arxiv.org/html/2611.34363v1) | 2026-11-26 | 更能筛掉偶然等价的评价器，不等于在 on-policy 支撑集上提供足够新梯度。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：需要分别报告探针辨别力和实际训练信号。 |
| [Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists](https://arxiv.org/html/2611.34397v1) | 2026-11-26 | 蒸馏前的统一 student 初值可能压过后续复杂加权的收益。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同底座、冲突技能与质量迁移仍须重验。 |
| [When Skills Fail to Compose: Compatibility and Retention in Language Models](https://arxiv.org/html/2611.34398v1) | 2026-11-26 | 单 skill 协议相同并不保证独立训练的版本可互换；修好组合也不代表保住单项。 2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#从显式文本到可复用干预)，分别验收软提示工件单用、版本可替换与修补后保持。 |
| [EvoLink-Bench: A Benchmark for Evaluating Self-Evolving Agents in Long-Horizon Interdependent Task Streams](https://arxiv.org/html/2611.34400v1) | 2026-11-26 | 在线回合修复、写入持久状态和以后用到，是不同的评估终点。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：长期交互的限定测量，不把状态写入当能力成长。 |
| [Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes](https://arxiv.org/html/2611.34402v1) | 2026-11-26 | 嵌套精度可通过编码约束引入非整数位率；读取模式不只由 checkpoint 大小决定。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：保留嵌套格式和能耗证据边界，不改硬件建议。 |
| [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://arxiv.org/html/2611.34492v1) | 2026-11-26 | 循环解码的起点和停止规则是独立设计旋钮，但只有固定点条件成立才可谈相同终点。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：均衡提前退出边界，不作一般等价或服务性能。 |
| [HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants](https://arxiv.org/html/2611.34624v1) | 2026-11-26 | 用版本化会话状态定位失败、耗费评估时只重建受编辑的内存产物。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有针对性的测试成本策略。 |
| [Learning to Be Truncated: Preparing LLM Checkpoints for SVD Compression](https://arxiv.org/html/2611.34667v1) | 2026-11-26 | 训练低秩可见子空间后补回原补空间，可支持多部署档而非每档单训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：多预算压缩的一种初始化，不改兼容合同。 |
| [Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning](https://arxiv.org/html/2611.34703v1) | 2026-11-26 | 异步多任务要分别管更新中的任务比例、样本难度和策略过期。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：异构任务并行承载受限对照。 |
| [Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents](https://arxiv.org/html/2611.34756v1) | 2026-11-26 | 回复采样只条件于存档历史，整条轨迹并非 fresh/on-policy；覆盖扩大要与教师置信分开。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：有界换算处置，不采用一个结果替代当前在线训练。 |
| [TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination](https://arxiv.org/html/2611.34762v1) | 2026-11-26 | 记忆检索命中不同于真正使用；可拆内容、地址和接受开关，并一起撤销旧版本。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：干预性原型的能力边界，不移交事实权威。 |
| [DFly2: Turbocharging Long-Context Speculative Decoding by Sharing the Target's Sparsity](https://arxiv.org/html/2611.34776v1) | 2026-11-26 | 复用 target 的 KV 和复用其已选位置是两件事；后者还要验提前复用的有效域。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：绑定具体稀疏模型与服务版本的草稿分支。 |
| [When Every Rollout Fails: Splicing Learner-Conditioned Options into Long-Horizon Agent RL](https://arxiv.org/html/2611.34777v1) | 2026-11-26 | 全败组可用当前 learner 的后继续跑给局部外部方案估值，不必模仿全轨迹。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：有限可分支任务，不改全局 GRPO 或探索规律。 |
| [DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents](https://arxiv.org/html/2611.34852v1) | 2026-11-26 | 专业研究的广度与沿机制链深挖，不能用同一个逐条 rubric 总和替代。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限评估替代。 |
| [How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/html/2611.34875v1) | 2026-11-26 | 改动必要性要经撤销后测试，而非按 patch 长度归因。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：可为验收设计对照，非生产默认自动裁剪。 |
| [$μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents](https://arxiv.org/html/2611.34920v1) | 2026-11-26 | 多说话人可同时完成目标且权限违规，需要在动作层额外记账。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：这个评价口径的样例；不把名字声明当权限。 |
| [Mixture-of-Loops Transformer](https://arxiv.org/pdf/2611.34923v1) | 2026-11-26 | 把同位循环依赖改为读前一圈的严格前缀，可在相同机制下容许更不同的执行路径。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：循环布局替代，不承诺硬件加速。 |
| [How Many Samples Is RL Worth? Best-of-N versus RL Post-Training for Text-to-Image Models](https://arxiv.org/html/2611.33232v1) | 2026-11-26 | 给图像 RL 与 best-of-N 同等可选择预算，并用人审验证判分器不是胜负的全部。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：相对样本预算的能力覆盖，不证明支持集不可能。 |
| [JetDiffusion: Pushing the Speed Limits of Video Generation with NVFP4 Sparse Attention](https://arxiv.org/html/2611.33268v1) | 2026-11-26 | 视频生成的低比特速度须分开算子、采样与 VAE，对照不能混作一项因果改进。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限全链条配方，未支持通用视频延迟。 |
| [What Does RL Post-Training Teach Text-to-Image Models? A Skill-Wise Analysis of Flow-GRPO](https://arxiv.org/html/2611.33316v1) | 2026-11-26 | 分技能和有限采样预算区分 RL 扩展可达表现与仅提高采中概率。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把有限 seeds 当模型真实支持。 |
| [Streaming Tax: Can Streaming VLMs Replace Their Offline Parents?](https://arxiv.org/html/2611.33474v1) | 2026-11-26 | 训练适配与流式截断是不同成本；空响应是测量结果，不能默默丢出分母。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 streaming 对照，不普适解释沉默。 |
| [RankCast: Phase-Aware Rank Balancing in MoE Serving](https://arxiv.org/html/2611.33542v1) | 2026-11-26 | MoE prefill 的 rank 压力和 decode 的热点不同，不能永久用同一均衡条件。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定通信与批次对照，不批准通用路由阈值。 |
| [ScanAR: Parallel Row-Scan Decoding for Efficient Image Generation in Unified Autoregressive Models](https://arxiv.org/html/2611.33761v1) | 2026-11-26 | 预测单位换为并行对齐的图像行会改变因子分解；该路线不能称等价 raster。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：给较粗生成粒度的有界速度案例。 |
| [FailPoint-X: A Policy-Matched, Failure-Anchored Benchmark for Offline VLA Post-Training from Human Takeovers](https://arxiv.org/html/2611.33769v1) | 2026-11-26 | 机器人可从失败恢复训练受益，正常初态的执行保持须单验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：失败起点协议与名义起点不可混为收益。 |
| [SentryWard: Formal Verification of Warp-Specialized GPU Kernels](https://arxiv.org/pdf/2611.33817v1) | 2026-11-26 | GPU 同步正确性不能靠跑过几个 shape；时间无关的 happens-before 与数值等价可分别证明。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界正式检查与性能计量，各自保守。 |
| [DeltaRAE: Derivative Tokenization for Long Video Generation](https://arxiv.org/html/2611.33886v1) | 2026-11-26 | 因果 tokenizer 可维护锚和差分，使在线编码的前缀不会被后到帧改写。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：token 表示支线和时间承诺。 |
| [Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures](https://arxiv.org/html/2611.33925v1) | 2026-11-26 | 世界模型在接触异常附近需同起点异动作对照，预测视频平滑本身不够。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：增加局部反事实验收而非控制成功。 |
| [Libtt: A Compiler and Runtime for Tenstorrent Processors](https://arxiv.org/pdf/2611.34273v1) | 2026-11-26 | PJRT/StableHLO 可保留框架源码接口，不自动保目标内核、精度或设备并行实现。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：分层可移植性实例，不作跨设备原样性能。 |
| [Escapingthe instruction blackhole of vision-language-action policies via optimal-transport wormholes](https://arxiv.org/html/2611.34280v1) | 2026-11-26 | 机器人收到新命令不能只换 prompt；当前实际状态可能不在新任务已有策略的开头。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定工作区和任务配置，不是任意中途切换安全保证。 |
| [Can Visual World Models See Force?](https://arxiv.org/html/2611.34422v1) | 2026-11-26 | RGB 表征对接触存在与接触力大小可能有不同可读性，不能用同一 probe 代向力传感。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch26 真力反馈界限的局部验证。 |
| [Long-Horizon Planning with Latent World Models via Graph Anchors](https://arxiv.org/html/2611.34509v1) | 2026-11-26 | 冻结世界模型也能通过受支持的局部图锚修复远目标距离饱和，但图是额外状态。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限无重训路径。 |
| [PipeAxes: Decoupling Compute and Communication Granularities for Pipeline-Parallel LLM Serving](https://arxiv.org/html/2611.34615v1) | 2026-11-26 | prefill 宽度与按层抢占粒度可独立配置；传输压缩要由期限余量而不是常开决定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能用两个不同协议拼生产 SLO。 |
| [ShowNow: Fine-Grained Speculative Streaming for Responsive World Models](https://arxiv.org/html/2611.34693v1) | 2026-11-26 | 互动生成能在帧播放时预备一个分支，提交粒度不必沿原三 latent block。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：用于设计交互 deadline 和响应，不替代控制正确性。 |
| [Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models](https://arxiv.org/html/2611.34739v1) | 2026-11-26 | 训练与 rollout 的同一物理转换须在模型动作语义下配对，否则评价可能混入适配错误。 3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#单次合理-rollout-之后评估条件分布是否对齐)之前的动作编码前置检查。 |
| [Guidance as Variance Matching](https://arxiv.org/html/2611.34801v1) | 2026-11-26 | guidance 让样本看起来更好并不意味着估计后验均值更准，方向和每噪声档强度不同。 3 + 2 + 2 = 7 | 深入完成 | 仅报告：训练目标与条件生成的有限反证，不推广至所有 CFG。 |
| [From Diagnosing Alignment to Joint Supervision in Multimodal Draft Training](https://arxiv.org/html/2611.34091v1) | 2026-11-26 | 多模态 draft 可以按有图/去图的误差区分应拿图的短路，而不是固定用模态。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：单模型作者运行时分支。 |
| [Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models](https://arxiv.org/html/2611.33799v1) | 2026-11-26 | 目标动态 token 和当前观察 anchor 可分角色；训练期密集监督不等于部署必须生成视频。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练约束和动态变量覆盖限定。 |
| [LiveVAE: Causal Window Attention Makes Efficient Streaming Video VAE](https://arxiv.org/html/2611.34912v1) | 2026-11-26 | 视频潜变量编解码需对输入①和输出②两段分别保持因果窗口，才可谈流式端到端。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：codec 层局部合同，不写入总生成 SLO。 |
| [L2C2: Enhancing Large-scale Chiplets for Agent Long-Context LLM Inference with Sparse and Distributed Attention](https://arxiv.org/html/2611.33691v1) | 2026-11-26 | prefill 与 decode 对片间通信/缓存的需求不同，适配拓扑有长度交叉点。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟的系统取舍。 |
| [MixMoMo: Accelerating Extra--Large MoE Inference with Mixed--Precision GPU--NPU Execution on Mobile Devices](https://arxiv.org/html/2611.33981v1) | 2026-11-26 | 移动 MoE 的专家敏感度选择须与 runtime 设备精度及反量化成本共同算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定移动硬件与负载。 |
| [A Differential Computing Accelerator for LLM Inference Leveraging Bit-Slice Transition Sparsity](https://arxiv.org/html/2611.34630v1) | 2026-11-26 | 可复用二元 bit-slice 的相似度和精确相等不同，近似引入额外算术和质量代价。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定新数据通路，不作部署判断。 |
| [$\mathrm{M}^{2}$-WAM: Efficient Hierarchical Memory Across Modalities and Timescales for World-Action Models](https://arxiv.org/html/2611.33710v1) | 2026-11-26 | 近期视觉 buffer 与固定长期关联记忆不能互代；还要分开执行过的动作。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有条件的 VLA state 放置。 |
| [Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model](https://arxiv.org/html/2611.34435v1) | 2026-11-26 | 长 world-rollout 要在固定步骤预算下验证不同噪声档分配，而非只比较总步数。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：试点路径没有跨模型、实时或泛化保证。 |
| [Co-World Model for Human-Video-to-Robot Transfer via Co-Constructed Shared Latent Dynamics](https://arxiv.org/html/2611.34302v1) | 2026-11-26 | 人对物理后果的示范与机器人可执行动作空间，须在支持域内对齐。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有明确投影前提的任务结果。 |
| [Best-of-$N$ Test-Time Steering Can Lead to Reward Hacking in Vision-Language-Action Models](https://arxiv.org/html/2611.33398v1) | 2026-11-26 | 用噪声或有偏验证选择最大值时，增加候选可放大评估偏差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证器质量与候选规模应分别卡口。 |
| [$\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models?](https://arxiv.org/html/2611.33816v1) | 2026-11-26 | 受测扩散控制中的动作偏移可和噪声均值相关，但消均值是换采样器，不是等价加速。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：保留反侧和条件而非作为默认修复。 |
| [Joint Estimation of Abilities and Item Parameters for Large Language Models Using Probability and Binary Responses: A Fractional-Response IRT Framework](https://arxiv.org/html/2611.33493v1) | 2026-11-26 | 把概率与二值评分放到共同尺度，必须验证题目期望和采样误差条件而不是只增加 API 覆盖。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：让评分合同声明概率/二值的协议和不确定性。 |
| [JHealthBench-L: Clinician-Reviewed Localization of HealthBench for Rubric-Based Medical LLM Evaluation in Japan](https://arxiv.org/html/2611.34024v1) | 2026-11-26 | 排行榜稳定不能代替逐项对齐：固定同一输出，变动 rubric 的影响还应与重复评分噪声对照。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：只采用量尺方法的有限反例，不引用医学建议。 |
| [Not all world models can doubt: how training objective and architecture shape epistemic uncertainty in JEPA and RSSM world models](https://arxiv.org/html/2611.34830v1) | 2026-11-26 | 末层估计器盲区可能来自上游特征已经压低要测变化，不只是校准器选错。 3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，区分时变偏差和末层输入已经不含变化。 |
| [A Failure-Driven Data Flywheel for Post-Training Vision-Language-Action Models](https://arxiv.org/html/2611.34698v1) | 2026-11-26 | 迭代采集用开发失败更新数据预算，也要封住最终验收和旧能力退化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留迭代数据生成和验收分责，不提高实际安全保证。 |
| [Tokenisation is not in APX](https://arxiv.org/html/2611.34938v1) | 2026-11-26 | 固定二元字母表仍不能给语料依赖的词表/合并预算提供常数因子最坏情形近似。 3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#搜索目标与搜索方向必须分别比较)，加强原 NP-complete/no PTAS 的最坏情形边界。 |
| [Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows](https://arxiv.org/html/2611.33402v1) | 2026-11-26 | 按子任务价值选委派必须把更好的分解方案与额外 worker 的效果分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种基线独立于论文 33893 的参照探测，不给动态委派生产默认。 |
| [LEGOSpec v2](https://arxiv.org/html/2611.33004v2) | 2026-11-26 | 重要修订：更新最佳常规任务接受长度的归属；不重复评分。 | 深入完成 | 仅报告：纠正归因，保留 [11-26 日报的 v1](../26/README.md) 技术判断。 |
| [Ostinato v2](https://arxiv.org/html/2611.11533v2) | 2026-11-26 | 重要修订：对齐旧搬运/载入账后仍有差，但并发和容量边界不同；不重复评分。 | 深入完成 | 仅报告：新增对照收窄原 [11-11 v1](../11/README.md) 的适用范围，Ch54 的分工不变。 |
| [VibeServe v3](https://arxiv.org/html/2605.06068v3) | 2026-11-26 | 重要修订：加入同时间预算中既有框架与从头构建的对照；不重复评分。 | 深入完成 | 仅报告：既有框架抽象契合时仍可能占优，不能以单例准入自生成内核。 |
| [SILK v3](https://arxiv.org/html/2608.26402v3) | 2026-11-26 | 重要修订：防御性边界从静态权重延伸到运行时张量；不重复评分。 | 深入完成 | 仅报告：现有 Ch72 的静态制品验签仍成立；运行时原型未验证生产保证。 |

## 4. 证据与知识整合

### [Kimi Code CLI 2.8.1 / Desktop 1.5.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai%2Fkimi-code%402.8.1)

正式 CLI 于 11:47:27Z、[Desktop 1.5.1](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.5.1) 于 11:54:52Z 发布；[更正 PR](https://github.com/MoonshotAI/kimi-code/pull/5516) 只在本次请求中工具曾动态声明时发卸载，无声明不重复，更新按旧 schema→撤旧→声明，与可持久历史分开。常驻工具和未受影响 provider 不遵循这个卸载路径；回归测试不是实际网关全链路。 仅报告：受影响声明—恢复合同的具体修复；不把精确产品消息顺序扩为 Agent 通则。

### [VeOmni v0.1.14](https://github.com/ByteDance-Seed/VeOmni/releases/tag/v0.1.14)

稳定版 published 11-26 04:01:38Z；[阶段化 PR](https://github.com/ByteDance-Seed/VeOmni/pull/1279)已于 10 月公开，当前事件是稳定启用与旧 pre-split resume 兼容变化。先 flush 再存 data-only manifest，阶段二加载冻结编码状态并拒绝不兼容分片/缓存；BAGEL 8 卡观察属于早期分支，非稳定版性能。其他 SP/CP、主分支合并保持独立出处。 仅报告：版本化的缓存/恢复制品实例，不更换书稿通用 Data/Checkpoint 边界。

### [llama.cpp v1.1.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0)

稳定发行于 11-26 09:16:47Z。[#30997](https://github.com/ggml-org/llama.cpp/pull/30997) 对统一 KV+空闲缓存路径保留源恢复记录，在清理空闲槽后有界重试；[#32154](https://github.com/ggml-org/llama.cpp/pull/32154) 目前只是 slot 调度/前缀哈希重构，并非前缀选择策略或磁盘缓存。[LoRA 缓存失效](https://github.com/ggml-org/llama.cpp/pull/30367)是另一个正确性条件。旧 PR / 当前 tag 分别记，不称实测收益。 仅报告：稳定版实现的 liveness 与缓存失效边界，不替换 Ch56 已有调度义务。

### [Building on Nemotron 3.5 Parse](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin)

11-26 05:05Z 作者文章与[测量说明](https://huggingface.co/datasets/nvidia/Nemotron-Parse-Blog-Assets/blob/main/measurement-notes.md)对比同页面集和 scorer 的开发 SFT→GRPO，绑定结构、重复及截长条件；联合奖励没有单项消融，不归给生产 checkpoint。DFlash2 对照在[较早制品](https://huggingface.co/nvidia/Nemotron-3.5-Parse/blob/72ad4d71dd827135ee581502363e14748008900a/dflash2/README.md)已有，不算本窗新推理机制。 仅报告：受限文档训练对照及制品公告，不外推更强奖励或系统吞吐。

### [MGMem: An Efficient, Deterministic, and Provenance-Preserving Framework for Long-Horizon Agent Memory](https://arxiv.org/html/2611.33174v1)

§3.2–5.2 固定同一依存提取两边的 mention，以主体约束桥接跨 session，并返回原对话 episode；去桥接损害受限 LoCoMo 情形。确定性只给建索引，模型读出仍可能错，英文重复共指也是前提。 仅报告：原文保留的有界替代，不替换其它记忆接口。

### [Semantic Density Does Not Predict Agent-Memory Collapse](https://arxiv.org/html/2611.33184v1)

§§3.1–3.4 区分主注册变点和次要参照；局部拥挤信号在留出工作负载上未稳胜条目数，移植误报。可验证的一条整体归零对应全库提示超出模型输入容量，不把无限增长和近邻密度混成原因；有限序列不能排除缓慢退化。 仅报告：保留预警失效与容量探针，不推广到全部记忆架构。

### [One Token, Many Lessons: Sliding-Window Attention within Gated Delta Networks](https://arxiv.org/html/2611.33257v1)

§§3.1–3.2、4.2–4.4、5 在 Q/K/V 分组引入可学习 pseudo-query 的局部因果聚合，使同一原始信息影响连续几次更新；受控注入与残差轨迹验证重复学习对相应参照的作用。这保留 Delta rule 和 chunkwise 主算法，但增加窗口与聚合成本，不承诺全工作负载性能。 仅报告：Ch22 现有内容已分开局部层与状态写入；此项在固定更新器内比较静态卷积和内容相关输入采样，少数模型/窗口未建立额外本地读取成本与长依赖收益何时必需。

### [Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift](https://arxiv.org/html/2611.33302v1)

§§3–5 的受控语法删规则将生成、内部表征和上下文预测分开；旧行为先消退，后续才出现与噪声兼容的表征漂移。双语和代码对照支持有限类似现象，不证明通用神经机制或实际未学习。 仅报告：冻结可见行为不能替代表征或删除独立核验。

### [What Must LLM Agents Communicate? From Information Loss to Communication Failures](https://arxiv.org/html/2611.33318v1)

§§4.1–4.3 的条件独立监测下概率可组合，耦合任务中局部概率不足；私有查询先问再答优于盲填同预算，完整表送达也非正确读取。均为受控合成消息任务；不证明某自然语言协议普适。 仅报告：补全通信瓶颈的诊断实例，不把合成阈值写成 Agent SLA。

### [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://arxiv.org/html/2611.33468v1)

§§2.3、3.2–3.6 固定教师轨迹、更新层与预算，比较一圈/完整深度学习；有输入注入时偏好 write-back 优势，不注入则优势消失。非数学保持均值不是逐题回归。 仅报告：与共享块和注入定位耦合的训练分支。

### [Failure Broadens, Success Sharpens: Continual Adaptation of Tool-Use Agents Across Diverse Tasks with Dual-Polarity Memory](https://arxiv.org/html/2611.33612v1)

§§2–3 对四种条件做在线 prequential：同型 agent 消费完整活跃存储，成功、失败各有提炼与周期合并，两项对覆盖和省步不同。固定任务流、特定模型和容量限制，不是任意检索式记忆。 仅报告：有界用途分离，不变更存储合同。

### [State Space Attention: Learning Context-Dependent Memory Retention](https://arxiv.org/html/2611.33625v1)

§§3.1–3.3、4.2–4.4 的 scorer 在新 chunk 到来时重评旧块，被逐出块有 counterfactual recovery 信号；分数离散选、普通 attention 消费。在样本和可读预算控制下部分任务接近 full，但 RULER 等仍有差距；存储定长不免 scorer 算力及训练成本。 仅报告：这是具体训练结构，不把行为与服务 memory 一概等同。

### [PRIOR: Pre-Call Reasoning in SFT and Its Influence on Tool-Use Retention under RL](https://arxiv.org/html/2611.33648v1)

§§3.2–3.4、4.2–4.3 固定近似 SFT token 后同配方比较不同 call depth；用调用前推理丰富的数据可改善部分结果，但可能不增加调用发生率，筛选长度也不能证明因果。 仅报告：用于设计选择性保持的验收，不给通用 SFT 后缀建议。

### [Rethinking Knowledge Distillation for Diffusion Language Models](https://arxiv.org/html/2611.33670v1)

§§3–5 固定老师生成底料，FKL 可不及原 denoising；离线初始化后，在学生自身反过程定点对齐 teacher，置信加权与 trust region 各有角色。结果限 MDLM/Dream 和模型大小；perplexity 不是在线采样成本。 仅报告：新的去噪训练边界，未替换通用蒸馏设计。

### [Faster and Better Query (FBQ): Learning Future-Position Probes from the First Generated Token](https://arxiv.org/html/2611.33679v1)

§§2–4 将首 token embedding 复制并加入按位置学习的偏移，单 causal forward 估未来 prompt attention，保持预算比较 LongBench。边界邻近时小估计误差也可改保留集，不能把任务均分当预测精确。 仅报告：选择器训练与 serving 是否获益仍是两项验收。

### [Refusal Is Not Scored: A Coverage Limit in Content-Based Bias Evaluation](https://arxiv.org/html/2611.33690v1)

§2.2 和 §3.1–4.2：在两种有限英文提示数据，配对看过滤前后的分母。七种工具都不直接测跨请求的拒答率；唯一明显词典反转来自词项误触，其他部分看起来更无偏。三模型中仅一个有过滤偏斜，检测与人工审计不等同群体公平因果。 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)，保留全部请求机会并分报拒答与内容成绩。

### [FlashProve-Next: Verifiable Inference for Production LLM APIs](https://arxiv.org/html/2611.33741v1)

§§3–4、6.1–6.5、8.5、12.2/12.8–12.9 分开承诺的模型配置与舍入算子契约、成本加权抽查的证明关系、作者测试捕获。几种证据不能拼成生产栈的完全认证；证明非对所有合规执行逐位复现，也不承诺出证时延。只采用防御性证明边界。 仅报告：理论、用合成验证和受限系统原型分开，未建立平台默认承诺。

### [TransHarness: From Benchmark Overfitting to Transferable Harness Evolution](https://arxiv.org/html/2611.33757v1)

§§3.1–3.4、4.4 对同任务成功/失败抽原则，跨任务回放筛触发，控制同 guidance 的提前触发提高回归。干预调用、触发可见性和任务谱限定，不把 benchmark 适配当无回归策略。 仅报告：触发选择协议的有限验证。

### [Pitfalls of Dependency-Ready Decoding for Masked Diffusion Language Models](https://arxiv.org/pdf/2611.33823v1)

精确 PDF §§4–6.3 用揭开 mask 对另一位置预测的扰动定义 dependency，给 margin 与信息敏感度的充分条件；低 margin 仍有潜在改进，stable 预测仍可能错，结果限作者模型/任务。 仅报告：解码顺序选择反证，未提供可部署通用依赖 oracle。

### [When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction](https://arxiv.org/html/2611.33893v1)

§§2–5、8 与 App G.2 等时/等预算和自然停止不可混写；Probe 明确同一可执行参照能收窄旧模型差距，较新模型增益不同。冷会话与 compact resume 从同工作区/笔记开始，隔离先前对话，只体现早期恢复差别，不能诊断压缩本身是原因。 整合：`AGENT-MULTI-AGENT` [Ch82](../../../../books/part-07-agent/82-multi-agent.md#delegation-应由任务状态与不确定性触发)，同参照的单体探测和同工作区冷会话。

### [Looped Models are Fast Multi-Token Predictors](https://arxiv.org/html/2611.33896v1)

§§3、4.2–4.4 比较 all-depth 监督、深 prefix 与批次负荷；suffix mask 并行预测，target 对候选块并行验证、接受仍以前缀为约束。接受和吞吐受总迭代/内存与已验 KV 约束，不外推到任意模型。 仅报告：循环模型多 token 草稿分支，未证明跨任意循环设计。

### [DiCALM: Converting Autoregressive Convolution-Attention Language Models into Discrete Diffusion Language Models](https://arxiv.org/html/2611.33919v1)

§§2.1–2.2、3.3 将卷积扩为受限双向，clean/masked 训练和 warm-up 分责；受控去组件有反退，LFM2/2.5 小模型上的生成和质量共同限定。 仅报告：不能由该适配保任意架构迁移。

### [Reliable User Simulation in Complex Multi-Step Workflows](https://arxiv.org/html/2611.34044v1)

§3.6 固定环境路径与工具返回，§§6.1–6.3 对照角色是否复述已尝试状态、以及显式追踪；任务越长仍变差，受合成 HTN 工作流与模拟器限定。 仅报告：模拟器 fidelity 应单验，不推广为线上真人结论。

### [Improving Tail-Augmented Speculative Drafting with Hidden State Mixing and Gradient Detach](https://arxiv.org/html/2611.34092v1)

§§4.2–4.5、5.3–5.5、6.3 训练时对齐 target 后混入前一 MTP 步状态，或只截梯度保前向；两方法短/长 draft 的效果不同，峰保留显存是训练单点，没有由此获得线上优化。 仅报告：同 verifier 下的训练配方，局部接受不能推出吞吐。

### [Scaling Looped MoE Language Models under Matched Budgets: Information Flow and Parameter Allocation](https://arxiv.org/html/2611.34276v1)

§§3.2–4.2、5.1–5.4 用门控边界和 cross-stage residual 控制共享核心状态，在固定预算比较不同参数恢复位置，受测 routed experts 方案较好。MLA/KDA 对照不能外推任意专家、数据和求解器。 仅报告：可比较尺度和便宜 ref 同时保留，不将比例写成统一处方。

### [Single-Database Rewards Are Hackable: Counterfactual Execution for Trustworthy Text-to-SQL RL](https://arxiv.org/html/2611.34363v1)

§§2–5 在参考 SQL 不变时向多个受限生成副本验证，选严格/平均作为不同二值或多档语义；固定同 RL 对照的反馈分歧稀少，训练结果异质且 seed 可反转。只讨论作为评估防御，不提供规避步骤。 仅报告：需要分别报告探针辨别力和实际训练信号。

### [Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists](https://arxiv.org/html/2611.34397v1)

§§3.2–3.3、4.2–4.5 固定共享底座专家，均匀 merge 与短 MOPD，再对样本分配及分布级 reverse KL 单独变更；低预先损失不对应更优最终。仅同族专家与有限任务。 仅报告：不同底座、冲突技能与质量迁移仍须重验。

### [When Skills Fail to Compose: Compatibility and Retention in Language Models](https://arxiv.org/html/2611.34398v1)

§§4、5.3、6.1–6.2 与 App C/F/G：冻结模型，预给身份/顺序，换入同操作且单用成功的 soft blocks 仍失效。显式中间产物两调用参照多付计算；修复和 rehearsal 用不同数据预算，迁移只小型局部测试，无共享因果机理。 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#从显式文本到可复用干预)，分别验收软提示工件单用、版本可替换与修补后保持。

### [EvoLink-Bench: A Benchmark for Evaluating Self-Evolving Agents in Long-Horizon Interdependent Task Streams](https://arxiv.org/html/2611.34400v1)

§§4、5.3–5.6/6.3 用 reset、frozen、evolving 区分可用历史与主动改写，再看持久对象和未见 probe。开启 evolving 不保证可写或产生有益变化，结论限配置和序列族。 仅报告：长期交互的限定测量，不把状态写入当能力成长。

### [Any-Rate: Half-Bit Multi-Precision LLM Quantization with Coded Bit-Planes](https://arxiv.org/html/2611.34402v1)

§§3–5 步进按编码 bit-plane 读取组块，共享 LUT 并分 mode 共同校准；保留 metadata 与解码规则。LPDDR 能耗用模型估算，不是设备实测；同步实际解码与准确率。 仅报告：保留嵌套格式和能耗证据边界，不改硬件建议。

### [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://arxiv.org/html/2611.34492v1)

§§3.1–3.3、4.4–5：从前一 token 停止状态和当前首段拟合低成本初始化，仍按旧停止判。收缩假设下改善初始距离降低迭代；多不动点、有限阈值和历史变化时不保证逐 token 等价。作者工程结果受 Huginn/设备条件限制。 仅报告：均衡提前退出边界，不作一般等价或服务性能。

### [HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants](https://arxiv.org/html/2611.34624v1)

§§3.2–3.4、4.2 对 smoke test、竞争候选门控、自适应样本及构建可复用预算分开核；后端并发波动使壁钟不适合独立归因。ReMe 两基准调参与其他代理不可直接搬。 仅报告：有针对性的测试成本策略。

### [Learning to Be Truncated: Preparing LLM Checkpoints for SVD Compression](https://arxiv.org/html/2611.34667v1)

§§4.1–4.3、5.2–5.4 在一个目标 rank 适配，再合并未参与前向的 residual 重新 SVD。作者旧法重实有未压缩能力退化，不能声称所有方法公平或跨预算无损。 仅报告：多预算压缩的一种初始化，不改兼容合同。

### [Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning](https://arxiv.org/html/2611.34703v1)

§§3.2–3.3、4.3 用学习者定额、轨迹时效限制和三样本池给探索/已掌握回放综合预算；匹配 policy update 次数非全采样/环境成本等价。 仅报告：异构任务并行承载受限对照。

### [Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents](https://arxiv.org/html/2611.34756v1)

§§3.1–3.5、4.3–4.5 用学生 roll-in 后接教师、响应级置信门控并用执行结果回溯择 turn；训练使用存档历史并采学生回复，不执行该回复作新的完整轨迹。费用含收集和择 turn；不能把教师选择当环境真值。 仅报告：有界换算处置，不采用一个结果替代当前在线训练。

### [TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination](https://arxiv.org/html/2611.34762v1)

§§3.2–3.4、5–6 用外部文本为内容、可移除编辑作地址及 activation gate 控制读取；替代时同步移除旧编辑与 steering，仍依赖检索与更新判断。受限模型、synthetic/evidence 验收不支持任意权重编辑或事实治理。 仅报告：干预性原型的能力边界，不移交事实权威。

### [DFly2: Turbocharging Long-Context Speculative Decoding by Sharing the Target's Sparsity](https://arxiv.org/html/2611.34776v1)

§§3–5 草稿配对 target layer 的已缓存数据和 index，自身不再打分或存独立 KV。测试长块选择的延续度及作者受限服务控制。原 target 仍拥有验证，若种子位置漂移/稀疏粒度失配不能照搬；不使用停止来源的派生结果。 仅报告：绑定具体稀疏模型与服务版本的草稿分支。

### [When Every Rollout Fails: Splicing Learner-Conditioned Options into Long-Horizon Agent RL](https://arxiv.org/html/2611.34777v1)

§§4.1–4.2、5.3–5.5/6 在可恢复边界插局部选项，多次继续由当前 policy 估值，按经验回报加权；采样少和昂贵恢复有方差与费用，proposal 阶段不拥有执行真值。 仅报告：有限可分支任务，不改全局 GRPO 或探索规律。

### [DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents](https://arxiv.org/html/2611.34852v1)

§§3.4、4.4–4.6 隐藏 Wikipedia 局部树、层次保留，审核查询可答性、泄漏和人机标签；指标依赖抽取树、judge 与覆盖定义，不验证一般写作可信或系统性能。 仅报告：受限评估替代。

### [How Much Do Coding Agents Over-Edit, and Why? An Empirical Study of Unneeded Edits in Repository-Level Agent Patches](https://arxiv.org/html/2611.34875v1)

§§3.2–3.5、5.1/5.5 回放定位改动来源，将不可单撤销单元保守计必要。行为 probes 只核测试 oracle 标签；自动剪枝用可见测试或 diff 自审，两者都会误剪。只对已解决轨迹作题内比较，逐个归因不证可组合删除。 仅报告：可为验收设计对照，非生产默认自动裁剪。

### [$μ$-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents](https://arxiv.org/html/2611.34920v1)

§§3.2–3.4、5.1–5.3 用声道、隔离参与者 profile 和工具状态闭环；JTS 与未越权的 Pure JTS 分离，按 ATC 追踪失败。语音 sim、任务和模型范围有限，不提升认证/政策承诺。 仅报告：这个评价口径的样例；不把名字声明当权限。

### [Mixture-of-Loops Transformer](https://arxiv.org/pdf/2611.34923v1)

PDF §§3–4/附录的 MoLT-R 延续 residual、另读当前/先前层的本位局部状态；MoLT-KV 从 embedding 重启并读取严格前缀 memory。后者省同位跨圈依赖，仍有 KV 投影/放置代价；不同模板不是同一模型执行等价。 仅报告：循环布局替代，不承诺硬件加速。

### [How Many Samples Is RL Worth? Best-of-N versus RL Post-Training for Text-to-Image Models](https://arxiv.org/html/2611.33232v1)

§§3–5 固定基础模型、任务与有限样本数，对照 VLM 选择和人选；较大预算研究仍遇到位置任务的差额，但部分结果可被更多 base 采样找回。 仅报告：相对样本预算的能力覆盖，不证明支持集不可能。

### [JetDiffusion: Pushing the Speed Limits of Video Generation with NVFP4 Sparse Attention](https://arxiv.org/html/2611.33268v1)

§§3–5 与 A.4/A.13/A.15 将 NVFP4 稀疏训练逐阶段对齐 dense teacher 再蒸馏。大倍数用估算基线和替换解码器，不是同硬件/质量下的纯 kernel 对照。 仅报告：受限全链条配方，未支持通用视频延迟。

### [What Does RL Post-Training Teach Text-to-Image Models? A Skill-Wise Analysis of Flow-GRPO](https://arxiv.org/html/2611.33316v1)

§§3–5 表 2 用共享 seed 和固定去噪步，在不同技能分别看 pass@N；空间项仍有缺口，而若干技能原预算已有较高覆盖。评价器与 prompt 本身有限。 仅报告：不把有限 seeds 当模型真实支持。

### [Streaming Tax: Can Streaming VLMs Replace Their Offline Parents?](https://arxiv.org/html/2611.33474v1)

§§3–5 比较 parent 离线、适配后仍离线和适配后真实流，单列看不到历史、无响应及执行差异；§6.2 改读口后空响应下降但协议也改变。 仅报告：受限 streaming 对照，不普适解释沉默。

### [RankCast: Phase-Aware Rank Balancing in MoE Serving](https://arxiv.org/html/2611.33542v1)

§§3–5/D.2 两段分别按已有路由和负荷近似调平，复用 DeepEP 渠道；H800 双节点不同模型的长上下文受 attention 占比制约，decode TPOT 不等整站吞吐，含近似路由质量费用。 仅报告：特定通信与批次对照，不批准通用路由阈值。

### [ScanAR: Parallel Row-Scan Decoding for Efficient Image Generation in Unified Autoregressive Models](https://arxiv.org/html/2611.33761v1)

§§3.2–3.4/B.7.1 首行仍 AR，后续行读取上方对齐上下文并按行提交 KV。支持训练和内部因果掩码须成套变，作者固定底座与尺寸测试。 仅报告：给较粗生成粒度的有界速度案例。

### [FailPoint-X: A Policy-Matched, Failure-Anchored Benchmark for Offline VLA Post-Training from Human Takeovers](https://arxiv.org/html/2611.33769v1)

§§3–5 与 F.2 以自然失败的起点区间取样、固定留出中点；等更新预算时恢复示范有明显作用，IQL 对 BC 的增益未稳健。正常初态在探索对照中仍有退化，受试次和控制器节拍限制。 仅报告：失败起点协议与名义起点不可混为收益。

### [SentryWard: Formal Verification of Warp-Specialized GPU Kernels](https://arxiv.org/pdf/2611.33817v1)

精确 PDF §§4–7、9 将 launch/shape 专门化后检查异步同步、生命周期与表达式条件；删除同步的实验只涵盖有限内核与设备，不能推出所有并发正确。 仅报告：有界正式检查与性能计量，各自保守。

### [DeltaRAE: Derivative Tokenization for Long Video Generation](https://arxiv.org/html/2611.33886v1)

§§3.1–3.5、4.3–4.4 用冻结因果视觉表示、周期锚与较小差分流。序列压缩量含帧组和差分两项，不能当生成系统净速；长期案例还含定性结果。 仅报告：token 表示支线和时间承诺。

### [Beyond the Happy Path: Generalizing Robot World Models from Simulated Failures](https://arxiv.org/html/2611.33925v1)

§§3–5 表 1/2/4 用模拟扰动与对齐的接触/3D 对照强化失败处的方向，主要差额相对原模型，匹配训练对照的增益小得多。实拍还只是像素预测。 仅报告：增加局部反事实验收而非控制成功。

### [Libtt: A Compiler and Runtime for Tenstorrent Processors](https://arxiv.org/pdf/2611.34273v1)

精确 PDF §§4–10 以 shared-library 接目标执行，SGLang 增加定制 op binding，Pallas 也要替换；四芯片 serving 对照只涉及精确模式、固定输入输出和批次。跨框架/TPU 比较不能忽略精度。 仅报告：分层可移植性实例，不作跨设备原样性能。

### [Escapingthe instruction blackhole of vision-language-action policies via optimal-transport wormholes](https://arxiv.org/html/2611.34280v1)

主结果表 1 对照同一已承诺的任务状态与拢回已见 approach 的切换；两个有限策略可利用匹配回放返回可执行前置状态，前提是新目标、回退路径能识别。 仅报告：特定工作区和任务配置，不是任意中途切换安全保证。

### [Can Visual World Models See Force?](https://arxiv.org/html/2611.34422v1)

§§3–4 同 probe 对比同步视频和力测量，跨场景做组级不确定性估算。只有局部模型/数据具有更好信号，不是对所有非线性读出的不可能性。 仅报告：Ch26 真力反馈界限的局部验证。

### [Long-Horizon Planning with Latent World Models via Graph Anchors](https://arxiv.org/html/2611.34509v1)

§§4–5 使用既有转移形成 graph ，将进展排序与实际目标分开检验；局部 anchor 切分依赖离线转移覆盖与近邻质量，尤其不能从两个仿真授权真实控制。 仅报告：有限无重训路径。

### [PipeAxes: Decoupling Compute and Communication Granularities for Pipeline-Parallel LLM Serving](https://arxiv.org/html/2611.34615v1)

§§4–6、7.2/7.5/7.7 批宽、层切片、并发 TCP 和带量化传输分责；混合 64K TTFT 与四阶段 32K MoE goodput 测的是不同工作负载，INT4 还有部分质量反侧。 仅报告：不能用两个不同协议拼生产 SLO。

### [ShowNow: Fine-Grained Speculative Streaming for Responsive World Models](https://arxiv.org/html/2611.34693v1)

§§3–4/附录 F 预备共享前缀并以单 latent 提交；主要对照还改变训练和块长，主观延迟下降不证明时序等价。快输入突发仍丢失中间动作。 仅报告：用于设计交互 deadline 和响应，不替代控制正确性。

### [Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models](https://arxiv.org/html/2611.34739v1)

§3 图 2 对已发布 NWM XL 版本固定权重、初始影像和噪声，核 pose 参照系、归一和 yaw 环绕。150 个 RECON clip 的单改偏移反而退化，全部对齐才改善；默认 stride-1 规划分支原已匹配，Habitat 决策未见可分辨的净变化；§§4–7 不等实机控制/动力学正确。 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#单次合理-rollout-之后评估条件分布是否对齐)之前的动作编码前置检查。

### [Guidance as Variance Matching](https://arxiv.org/html/2611.34801v1)

§§4–6、8 的 trace/variance matching 用强弱模型误差近似 posterior 方向，部分 practical scales 损害 posterior-mean fidelity；SD3.5 受测噪声档次支持可变强度，不证明协方差/分布等价。 仅报告：训练目标与条件生成的有限反证，不推广至所有 CFG。

### [From Diagnosing Alignment to Joint Supervision in Multimodal Draft Training](https://arxiv.org/html/2611.34091v1)

§§3–5 表 2 用同组合随机、固定框架与 greedy/stochastic 分开比较会选视觉还是文字 draft；不因接受率更高改 verifier，不外推其它视觉对齐。 仅报告：单模型作者运行时分支。

### [Dynamic Forcing: Learning Action-Grounded Sparse Dynamic Representations with Dense Future Guidance for World Action Models](https://arxiv.org/html/2611.33799v1)

§§3–4 用当前视图定点与稀疏动态 token，训练依赖动作与特权密集预测。LIBERO/Plus 的少 token 结果不等整推理 FLOPs 或闭环时延，subset 有质量反退。 仅报告：训练约束和动态变量覆盖限定。

### [LiveVAE: Causal Window Attention Makes Efficient Streaming Video VAE](https://arxiv.org/html/2611.34912v1)

§§3.4、4.1 表 1 为相同 H3、单 H100、暖启动和 batch1 的组件条件；报告的更大倍数是 VAE pipeline，不涵盖去噪且还有 FP8 与 kernel 优化。 仅报告：codec 层局部合同，不写入总生成 SLO。

### [L2C2: Enhancing Large-scale Chiplets for Agent Long-Context LLM Inference with Sparse and Distributed Attention](https://arxiv.org/html/2611.33691v1)

§§3–6 在模拟中对比高 NoI 带宽换内存、超过前缀拐点后调环，并用稀疏 KV 减轻 decode；长度继续加大反侧，不是物理设备验证。 仅报告：模拟的系统取舍。

### [MixMoMo: Accelerating Extra--Large MoE Inference with Mixed--Precision GPU--NPU Execution on Mobile Devices](https://arxiv.org/html/2611.33981v1)

§§III–VI 图 5 先拟离线敏感度、用运行风险切配精度和设备，再做分组 dequant；消费移动硬件的时延和质量捆绑，未测试长时间热与系统并发。 仅报告：特定移动硬件与负载。

### [A Differential Computing Accelerator for LLM Inference Leveraging Bit-Slice Transition Sparsity](https://arxiv.org/html/2611.34630v1)

§§II–V 图3 用有限的少量 bit-difference 补偿近邻代表，在专用 hardware model 验收；剪枝另改质量，相对已有精确复用不等真实 GPU 测量。 仅报告：特定新数据通路，不作部署判断。

### [$\mathrm{M}^{2}$-WAM: Efficient Hierarchical Memory Across Modalities and Timescales for World-Action Models](https://arxiv.org/html/2611.33710v1)

§§3–4 表 1–3 以近窗观测、关联更新和单独动作历史做三路读取，同预算消融一支明显反退；固定状态大小不说明全量可检索且任务范围有限。 仅报告：有条件的 VLA state 放置。

### [Most of the Way There: Turning a Strong Video Prior into an Action-Conditioned World Model](https://arxiv.org/html/2611.34435v1)

§§3–4.3 少量参数适配与早期高噪采样预算共同作用；两个 embodiment、固定评分和任务中长轨仍退化。模拟评价和实机控制能力分开。 仅报告：试点路径没有跨模型、实时或泛化保证。

### [Co-World Model for Human-Video-to-Robot Transfer via Co-Constructed Shared Latent Dynamics](https://arxiv.org/html/2611.34302v1)

§§3–4 用替换动作造成的实际作用编组、投影到机器人支持域，不要求两个视角同步采集；匹配的模拟及两平台小试不同于任意 embodiment 零样本。 仅报告：有明确投影前提的任务结果。

### [Best-of-$N$ Test-Time Steering Can Lead to Reward Hacking in Vision-Language-Action Models](https://arxiv.org/html/2611.33398v1)

§§2–3 图 2、4 在有限 π0.5 模拟任务多次重复，区分 predicted success 与真 outcome；校准和软选择仍只是范围内的缓解，不判断实地安全。 仅报告：验证器质量与候选规模应分别卡口。

### [$\widetilde{\varepsilon}$: Does Initial Noise Induce Directional Bias in Vision-Language-Action Models?](https://arxiv.org/html/2611.33816v1)

§§3–5 图2比较相反噪声及去均值分支，实际机械上的短实验有限；高斯假设及潜在多模态会让抵消抑制正确动作。 仅报告：保留反侧和条件而非作为默认修复。

### [Joint Estimation of Abilities and Item Parameters for Large Language Models Using Probability and Binary Responses: A Fractional-Response IRT Framework](https://arxiv.org/html/2611.33493v1)

§§3–5 的共同 2PL 及 fractional quasi-likelihood 在模拟检验同潜在均值、不同噪声；二值新样本等权可让高精度估计更差。MMLU 合并两协议是应用，不证测量等价。 仅报告：让评分合同声明概率/二值的协议和不确定性。

### [JHealthBench-L: Clinician-Reviewed Localization of HealthBench for Rubric-Based Medical LLM Evaluation in Japan](https://arxiv.org/html/2611.34024v1)

§5 的固定输出人口分不改项的重评分参照和有修改项的翻转，原始及当地专家独立审批过程限定依据。日本临床是测试场景；没有评价一般治疗或临床采用。 仅报告：只采用量尺方法的有限反例，不引用医学建议。

### [Not all world models can doubt: how training objective and architecture shape epistemic uncertainty in JEPA and RSSM world models](https://arxiv.org/html/2611.34830v1)

§§3–5 图2–4 对同一模拟 renderer 的不同大小、时长及实体的状态变化，逐级检查 token/posterior→预测 latent→Laplace 与附加 ensemble。两个冻结模型有不同衰减位置；GRU/像素权重是有依据的诊断，尚非训练目标×架构因果互换消融。 整合：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)，区分时变偏差和末层输入已经不含变化。

### [A Failure-Driven Data Flywheel for Post-Training Vision-Language-Action Models](https://arxiv.org/html/2611.34698v1)

§§3–4 图3 与附录 C/D：目标事件/配对对照、旧任务回放、开发集保留与封存测试分开。等累积更新数、同生成数据的单段 vs 多段控制属局部实验；实地样本极有限，旧任务和不必要动作仍可反退。 仅报告：保留迭代数据生成和验收分责，不提高实际安全保证。

### [Tokenisation is not in APX](https://arxiv.org/html/2611.34938v1)

§§2.1–2.2、3.2、4.2 区分直接库存、自底向上构造和压缩/最佳切分的 unigram NLL，归约利用输入增长及预算变化；依赖 P≠NP，unary direct 仅给更弱的 APX-hard 边界，不把切分边缘化或部署编码混进结论。 整合：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#搜索目标与搜索方向必须分别比较)，加强原 NP-complete/no PTAS 的最坏情形边界。

### [Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows](https://arxiv.org/html/2611.33402v1)

§§3、4.3、5 的轨迹评分生成有限子任务表；同一 lead 只看表但无 worker 的版本也降低部分成本，说明不能把全变化归 worker。角色行为/价格/共享工作区会改变结果，不能从两个 benchmark 推普适。 仅报告：两种基线独立于论文 33893 的参照探测，不给动态委派生产默认。

### [LEGOSpec v2](https://arxiv.org/html/2611.33004v2)

v2 HTML 正文摘要与 §VI-B/表 III 对齐为 Alpaca 一档，GSM8K 的原改善仍是另一档；arXiv 展示摘要仍保旧 headline。新稿补 checkpoint 名，消融方法和长上下文对照未重做。先按原始表匹配任务，不拿这是新性能或机制。 仅报告：纠正归因，保留 [11-26 日报的 v1](../26/README.md) 技术判断。

### [Ostinato v2](https://arxiv.org/html/2611.11533v2)

§§4.2、4.5 与附录 C/D 表15 比较对齐上传、载入的测试；跨较大 V4.1 只复用 residency pool，prefill/segment fallback 仍需对照，八会话为固定批量非上线 SLO。 仅报告：新增对照收窄原 [11-11 v1](../11/README.md) 的适用范围，Ch54 的分工不变。

### [VibeServe v3](https://arxiv.org/html/2605.06068v3)

附录 B、表7 用同 Qwen3.6-35B-A3B BF16、同 4×MI250 卡、同作者回放和大致壁钟比较起点；SGLang 需要架构迁移、从头费用更高，示例不是多次独立重复。旧 MI300A 的 2.3× 不归于这一对照。保留 [05-08 原记录](../../05/08/README.md)。 仅报告：既有框架抽象契合时仍可能占优，不能以单例准入自生成内核。

### [SILK v3](https://arxiv.org/html/2608.26402v3)

§§II-C、III-C/D、IV-C–E/表 I 仅采用完整性设计证据：静态装载校验和运行时 activation/KV、发布前的不可见计算分属不同保护点；作者测试限定表示、设备及监控路径，未认证整个系统或一般攻击。保留 [08-28 原记录](../../08/28/README.md)。 仅报告：现有 Ch72 的静态制品验签仍成立；运行时原型未验证生产保证。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能/安全保证。仅在下列条件满足后定点重开。**

- 腾讯混元来源全组和 Google 用户指定的独立材料继续停查，不使用替代；只在权限明确恢复时重开受影响来源。Google 年度论文界面不提供完整日窗口；若有可验证的官方 11-26 细分索引，只补该日缺口。
- Meta 旧 FAIR Publications 目录要求登入；本次只采用可见官方研究日期，不断言封闭目录无发布。若出现该日可公开验证的机构目录或有日期的原文再定点核对应条目。
- CogLoadBench、RAP、SparDA 已有先前公开同核心摘要，原会议 attachment 无法比对；不称历史版本逐字相等，也不计 11-26 首披露。只有取得 [CogLoadBench](https://openreview.net/forum?id=iqBkP1UEL0)、[RAP](https://openreview.net/forum?id=LZ6PlPtTUt) 或 [SparDA](https://openreview.net/forum?id=ebgCEX65Tc) 精确可下载 camera-ready PDF 或有正文差额的版本历史，且可能改变本窗处置时，才定点比较。不回填先前公开摘要的日期；首次公开全文及正文差异仍待核。已掌握的日期、比对依据和具体字段在[回执](../_sources/daily-20261127/DISCOVERY.md)。

## 6. 复核

复核者：Codex 独立非作者（`/root/nov27_review`；早稿/修订定点由 `/root/nov27_event_audit` 交叉核验）

结论：通过

独立复核完成首批准入校准，并核对本日 12 个注册分类的有效日期、停止点、73 个 arXiv v1、4 个精确 Replacement 和 4 个机构事件；用主类 SE、CR 和 stat.ME 定点核实交叉列归属。和原件核对候选的关键机制、对照、事实边界、审阅强度和 Books 处置，分层抽检范围排除、较早公开、重复、实质修订和撤回信号，未逐篇审整个宽列表。复核把写作评分与真正有原始量尺反证的题分开，纠正了并行草稿验证、回复 on-policy 与整轨 on-policy、行为探针与剪枝处置三处口径。

六处书稿整合均完成前后顺读和实际写后验收：Ch11、Ch25 两处、Ch66、Ch74、Ch82。V3 单报校验、42 项窗口回归、11 个本地文档链接及锚点、Markdown 空白和 `git diff --check` 通过；机械检查不替代语义复核。定时运行未追加跨模型复核。§5 外部保留没有拿来支撑采用或无遗漏。无到期 Weekly，`LEARNING_STATE` 无未暂停的历史 Report 游标，未续跑历史。
