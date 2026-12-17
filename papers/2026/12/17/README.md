# Daily Research — 2026-12-17

**规范：** V3
**窗口：** 2026-12-16 ～ 2026-12-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-17T09:05:45+08:00

## 1. 结论

这一天最值得带走的是三对区分：**计算发生在哪里，不等于查询从哪里读回；真正的采样概率，不等于日志中任意两份重算概率；热备已经推进，不等于全组已有可安全恢复的边界。** 书稿分别补充诊断与取舍，并保留训练样本、缓存状态和工具授权的不同责任。

55 个独立材料事件：24 项深入（含 8 项不重评分的重要修订）、31 项标准审阅。5 项写入现有章节，5 项已有覆盖，45 项仅用于日报。覆盖限制和确版重开条件见 §5，不宣称无遗漏。

## 2. 来源覆盖

公开日期只取北京时间 12 月 16 日；带时区原件落在 UTC `[2026-12-15T16:00:00Z, 2026-12-16T16:00:00Z)`。只查日频和确有材料触发的定点来源。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 Research](https://openai.com/research/index/)、[RSS](https://openai.com/news/rss.xml)及 [Codex 最近 30 个发行](https://api.github.com/repos/openai/codex/releases?per_page=30)，核具名 RSS 窗内条目及此前后稳定／预览版。 | 已检查 | 稳定版 `12-15T22:13:51Z`；客户故事、评论及重复同族预览不单列。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)及 [Claude Code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348) `12-15T20:07:02Z`。 | 已检查 | Anthropic 的 Scaling 研究原页/PDF 仅标 12-15；伙伴公告无独立技术原件，未作新机制。 |
| SRC-GOOGLE-AI | [DeepMind 正式目录](https://deepmind.google/research/publications/)首块 12-04→3 月；[Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)及 [Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)有确切初发时刻。 | 受阻 | [Google Research Publications](https://research.google/pubs/)可见年份，不足以闭合日报级日期；DeepMind 具名材料不受该缺口影响。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)及当前 [Muse Video 2／Image 2](https://research.meta.ai/blog/muse-video2-and-image2) `12-16T00Z`。 | 受阻 | Muse 公开能力变化但无可审系统机制或受控对照；FAIR 论文目录未提供足够日级公开边界。 |
| SRC-QWEN | [Research](https://qwen.ai/research)、[项目原站](https://qwenlm.github.io/)和 [Code v0.30.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.3) `12-15T19:20:46Z`。 | 受阻 | CLI／SDK／Desktop 同族去重；Research 动态目录仅部分可归日期。 |
| SRC-DEEPSEEK | [News](https://www.deepseek.com/en/news/)和[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)日期切片，检查 V4.1-Flash-1214 与前期发布。 | 已检查 | 日频具名上沿为 12-14，未把转发或变更第三方模型列表当新技术。 |
| SRC-MOONSHOT | [平台](https://platform.kimi.com/blog)、[研究博客](https://www.kimi.com/en/blog/)与 [Kimi Code 最近 35 项](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=35)至 12-08；官方组织项目最近几项到 11-09～07-23。 | 已检查 | Desktop 1.8.0 canary 元数据落窗，只有局部 CI/workbench 验证，未声称部署。 |
| SRC-TENCENT-HUNYUAN | 沿用[既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未访问或绕行。 | 受阻 | 不记零命中；用户解除后补当天官方「全部」。 |
| SRC-ZAI | [官方研究](https://www.zhipuai.cn/zh/research)在 GLM5.4 等项 11-22→08-26，[发布说明](https://docs.z.ai/release-notes/new-released)及具名组织发布对照。 | 已检查 | 可查范围无新的受支持候选，未按网页最近更新时间归属。 |
| SRC-BYTEDANCE-SEED | [英文](https://seed.bytedance.com/en/public_papers)、[中文论文目录](https://seed.bytedance.com/zh/public_papers)、[研究](https://seed.bytedance.com/en/research)及具名项目；博客近端 Seed3D `12-13T16Z`，VeOmni 12-09。 | 已检查 | 12-16 批量更新时间不当成发布日期；停止在早于窗口的切片。 |
| SRC-BAIDU-ERNIE | [研究「全部」](https://ernie.baidu.com/zh/research/)、[Baidu 技术博客](https://ernie.baidu.com/blog/zh/)及 [PaddlePaddle/ERNIE 发布](https://github.com/PaddlePaddle/ERNIE/releases)。研究最新 11-11，之后 11-09、11-05；发布 2025-06-30。 | 已检查 | 本窗实际恢复了原研究日期目录，不沿用昨天的访问缺口。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)可见具名论文、技术博客与 [MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code/releases)日级 tag。 | 受阻 | 未获可以证明 12-16 完整的研究编年；仅对可见条目下判断。 |
| SRC-MINIMAX | [官方博客](https://www.minimax.io/blog)非置顶首项和中英原文标记，[OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore/releases)以 tag 发布日期跨窗，核 9 个落窗发行，[Agent 技术博客](https://code.minimax.io/docs/techblog)已越早边。 | 已检查 | M4 RL/MOPD 是新技术文，不当 M4 首发；同批数学应用不单算新机制。 |
| SRC-ARXIV | [12 分类原榜、RSS、实际分段与筛选回执](../_sources/daily-20261217/ARXIV.md)，同为 Wed Dec 16。 | 已检查 | 以主题切片和 ID/家族去重，不按宽目录行数生成候选；较早公开未决见 §5。 |
| SRC-OPENREVIEW | 按需，仅定点核 [Albus](https://openreview.net/forum?id=E2nid6vm0N) 较早会议稿与确版，不扫描全站。 | 受阻 | 页面/PDF/API 未取得可确认的较早确版和公开日期；仅隔离该家族。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Codex 0.178.0 稳定版](https://github.com/openai/codex/releases/tag/rust-v0.178.0) | 2026-12-16 | 单轮完成与本调用负责的长期目标完成分开，机器调用不应把中间响应当终局；2+2+2=6 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 的执行终态](../../../../books/part-07-agent/81-workflow.md) |
| [Claude Code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348) | 2026-12-16 | 会话重开、取消、回滚和重连必须重核真实工作及落盘状态，不能用显示成功确认；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 恢复分责](../../../../books/part-07-agent/84-agent-platform.md#resume-是新的状态转换不是简单读回-checkpoint) |
| [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | 2026-12-16 | 同一判断问题的生产请求形状属于校准合同；2+2+2=6 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 的批量判断与生产校准](../../../../books/part-07-agent/78-tool-calling.md#abstract-intent-需要有界解析为-primitive-tool) |
| [Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) | 2026-12-16 | 音频参考新增输入契约，不等于有局部编辑保证；2+1+2=5 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24，接口能力扩展 |
| [Qwen Code v0.30.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.3) | 2026-12-16 | 服务端明确拒绝与容量告警是不同压缩触发；默认记忆可被会话收窄且需在委派与恢复路径维持；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 保真与预算](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)、`AGENT-MULTI-AGENT` [Ch82 委派](../../../../books/part-07-agent/82-multi-agent.md) |
| [MiniMax M4 RL 与 MOPD](https://www.minimax.io/blog/m4-rl-mopd) | 2026-12-16 | 同权重训练/采样分布的负对照，以及混合结构桶改变均值的假回退；3+3+2=8 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 的系统成本](../../../../books/part-04-training-system/31-rlhf.md#rlhf-的系统成本) |
| [OpenAgentCore v0.6.0–v0.13.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.13.0) | 2026-12-16 | 稳定操作与尝试分开，凭据授权、持有和远端工具列举各有管辖范围；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 重试与补偿](../../../../books/part-07-agent/81-workflow.md)、`AGENT-MCP` [Ch83 工具准入](../../../../books/part-07-agent/83-mcp.md)、`PLATFORM-SECURITY` [Ch72 凭据授权](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Compute, Commit, Retrieve: How Recurrent Computation Reaches Attention Memory in Hybrid Language Models](https://arxiv.org/abs/2612.23920v1) | 2026-12-16 | 将 recurrent 写入后续 KV 与读出时仍使用 recurrent 状态分开；3+2+2=7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 Hybrid Attention](../../../../books/part-02-model/22-long-context.md#hybrid-attention-还需要按层分配精确访问预算) |
| [The Fidelity-Resolution Principle: When Fine-Grained Credit Helps or Hurts Reinforcement Learning](https://arxiv.org/abs/2612.24328v1) | 2026-12-16 | 核对值误差的时间相关，再选择更细 credit；3+2+2=7 | 深入完成 | 仅报告：`TRAIN-PPO` Ch32 |
| [More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows](https://arxiv.org/abs/2612.24280v1) | 2026-12-16 | 分开传递新事实、回声与投票的独立证据；3+2+2=7 | 深入完成 | 仅报告：`AGENT-MULTI-AGENT` Ch82 的受控 hidden-profile 评测 |
| [Lossless Is Not a Benchmark Score: An Occurrence Contract and Storage Audit for Agent Memory](https://arxiv.org/abs/2612.25039v1) | 2026-12-16 | 检索评测必须经过真正的宿主 ingest、压缩及重放路径；3+2+2=7 | 深入完成 | 仅报告：`AGENT-MEMORY` Ch77 的接入证据 |
| [CoKV: Accelerating Multi-Agent Serving with KV Page Ownership](https://arxiv.org/html/2612.23532v1) | 2026-12-16 | 把目录复制、存页责任及执行 rank 解耦，用并行加载和逐层组装摆脱当前单 rank 亲和；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 分布式 Prefix KV](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#分布式-prefix-kv-是带复制与新鲜度的-materialized-state) |
| [FlashFix: Live Failure Recovery for Distributed Training via Node Hot-Swapping](https://arxiv.org/html/2612.24905v1) | 2026-12-16 | 热备更新与活跃 rank 提交分开，故障夹在更新中途时先回共同边界再替换；3+2+2=7 | 深入完成 | 整合：`TRAIN-CHECKPOINT` [Ch35 在线 Topology Repair](../../../../books/part-04-training-system/35-checkpoint.md#从持久-checkpoint-restart-到在线-topology-repair) |
| [CoPI: Efficient Near-State Replay for Speculative Decoding with Linear Attention](https://arxiv.org/html/2612.23679v1) | 2026-12-16 | 近存储重放已接纳的线性注意力状态更新，改变执行地点和逐层 release 而不是状态语义；2+2+2=6 | 标准完成 | 仅报告：Ch48 的存内架构模拟，未出现集成实现 |
| [Estimating LLM Serving Latency Near and Beyond the Training Data](https://arxiv.org/html/2612.25078v1) | 2026-12-16 | 估算器的邻域泛化与部署变更后的校准分离，少量本地测量比盲目迁移更能约束误差；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 的校准与运行时对账](../../../../books/part-05-inference-system/56-inference-scheduling.md#estimate-必须持续与-observed-runtime-state-对账) |
| [Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act](https://arxiv.org/abs/2612.22981v1) | 2026-12-16 | 把完成同一目标与感知/操作接口纳入不同评测分母；2+2+2=6 | 标准完成 | 仅报告：Ch66，配对设计实例，不新增评价协议 |
| [Global Geometry Hides Local Conflict: Coordinate-Level Control of Preference Drift Under Continual Learning](https://arxiv.org/abs/2612.23314v1) | 2026-12-16 | 全局梯度几何可掩盖坐标级偏好冲突；2+2+2=6 | 标准完成 | 仅报告：Ch34，一阶诊断受约束 |
| [Under Pressure: Characterizing the Reliability of Learned Rewards in Real-World Robot Reinforcement Learning](https://arxiv.org/abs/2612.24602v1) | 2026-12-16 | 增加优化压力时同时跟踪代理奖励和真实终局；2+2+2=6 | 标准完成 | 仅报告：Ch26，三个场景的失配证据 |
| [Count Bytes, Not Vectors: At Equal Storage, Many Low-Bit Vectors Beat Few Full-Precision Ones](https://arxiv.org/abs/2612.23342v1) | 2026-12-16 | 按每页字节而非单个向量比较表征精度与数量；2+2+2=6 | 标准完成 | 仅报告：Ch76，检索索引空间对照 |
| [Efficiency or Collapse? Reward Shaping for Token-Efficient Mathematical Reasoning in GRPO Under Sparse Verifiable Rewards](https://arxiv.org/abs/2612.23441v1) | 2026-12-16 | 正确门控长度奖与无条件惩罚的崩塌路径不同；3+1+2=6 | 标准完成 | 仅报告：Ch33，小规模单训练种子的 reward 对照 |
| [Length Feedback and Reversed Sample Rankings in Direct Preference Optimization](https://arxiv.org/abs/2612.23080v1) | 2026-12-16 | 外层长度压力可翻转内层偏好权重；2+1+2=5 | 标准完成 | 仅报告：Ch34，人工偏噪下的受限现象 |
| [Training LLM Agents to Recover from Tool-Response Interruptions](https://arxiv.org/abs/2612.23508v1) | 2026-12-16 | 单次工具中断恢复与干净路径应分别计质量和费用；2+2+2=6 | 标准完成 | 仅报告：Ch78，单次中断训练的实例 |
| [PACE: Progress-Aware Curriculum from Execution Feedback for Agentic Reinforcement Learning](https://arxiv.org/abs/2612.23090v1) | 2026-12-16 | 按当前恢复收益分配前缀重试，计量重置成本；2+2+2=6 | 标准完成 | 仅报告：Ch33，依赖可检查的环境重置 |
| [Breaking the Orchestration Monoculture: Training Generalizable LLM Agents via Multi-Orchestration RL](https://arxiv.org/abs/2612.24687v1) | 2026-12-16 | 把系统策略作为分层采样配置，而不是混在一个 GRPO 组里；2+2+2=6 | 标准完成 | 仅报告：Ch33，五个给定的编排分支 |
| [Deep Latent State Propagation for Autoregressive Transformers](https://arxiv.org/abs/2612.23076v1) | 2026-12-16 | 用迭代近似的 backward 换取跨 token latent 路径；2+2+2=6 | 标准完成 | 仅报告：Ch17，两个小规模工作点 |
| [How Far Must Gradients Travel in Fast-Weight Language Models?](https://arxiv.org/abs/2612.23341v1) | 2026-12-16 | 固定 forward 快权重的保留边界，单独缩短 backward credit；2+2+2=6 | 标准完成 | 仅报告：Ch22，已有前后向分工，本实验不改取舍 |
| [Rigid Positional Encoding for Multi-View Transformers](https://arxiv.org/abs/2612.23668v1) | 2026-12-16 | 将相对几何写入 QK 和 value 路径并显式绑定校准；2+1+2=5 | 标准完成 | 仅报告：Ch23，依赖已知相机位姿 |
| [Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation](https://arxiv.org/abs/2612.23828v1) | 2026-12-16 | 将教师动态保留为训练期辅助路径，部署不跑视觉生成；2+2+2=6 | 标准完成 | 仅报告：Ch26，只支持受测蒸馏分支 |
| [Resolving Rotational Ambiguity in JEPA World Models with Anisotropic Predictors](https://arxiv.org/abs/2612.24874v1) | 2026-12-16 | 可解码的状态子空间不等于已识别其各轴；2+2+2=6 | 标准完成 | 仅报告：Ch25，受限可识别性与反例 |
| [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](https://arxiv.org/abs/2612.23913v1) | 2026-12-16 | 视频生成作为训练监督，策略部署仅消费中间查询；2+2+2=6 | 标准完成 | 仅报告：Ch26，分支证明不等于普通世界模型能力 |
| [CoSearch: Cooperative Estimation across Memory and SSD for Graph-Based Vector Search](https://arxiv.org/abs/2612.24657v1) | 2026-12-16 | 在 SSD I/O 前用父节点可读的邻边估计排候选优先级；2+2+2=6 | 标准完成 | 仅报告：Ch76，索引盘/内存分工的受限补充 |
| [Mixture-of-Quants: Hosting High-Precision LLMs at Low-Precision Memory Bandwidth](https://arxiv.org/abs/2612.23031v1) | 2026-12-16 | 低位宽快速路径按置信门重试高位宽，收益取决于残差层级放置；3+2+2=7 | 深入完成 | 仅报告：Ch49，缺饱和负载和服务质量阈值 |
| [Sub-Millisecond Causal Transformer Reranking for Mobile Pinyin Input](https://arxiv.org/abs/2612.23074v1) | 2026-12-16 | 小词表候选重排可移出整词表归一化，但须另验已提交前缀；2+1+2=5 | 标准完成 | 仅报告：Ch44，输入法队列不外推生成服务 |
| [BitVLA on an Edge FPGA: Ternary Vision-Language-Action Inference End to End](https://arxiv.org/abs/2612.23092v1) | 2026-12-16 | 划开位级端到端验证与部署控制闭环验收；2+2+2=6 | 标准完成 | 仅报告：Ch26，端设备时间与模拟成功分别计 |
| [CloudFS: An Agent-Native Interface for Cloud Infrastructure Management](https://arxiv.org/abs/2612.23711v1) | 2026-12-16 | 让受权云维护先区分状态新鲜度与提交回执；2+2+2=6 | 标准完成 | 仅报告：Ch78，只用受权维护和恢复对照 |
| [PAIR-V: A Probe-Guided Agent for Optimizing Instruction Sequences and Register Use in LLVM](https://arxiv.org/abs/2612.23059v1) | 2026-12-16 | 把等价序列的寄存器伪依赖纳入目标设备验证；2+1+2=5 | 标准完成 | 仅报告：Ch49 的 operator 编译案例，非 TensorRT 功能 |
| [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](https://arxiv.org/abs/2612.23105v1) | 2026-12-16 | 重要修订：修正『必须用模型自产子目标训练』的过强结论；不重复评分 | 深入完成 | 仅报告：Ch26，只采本窗新增条件反例 |
| [Resource-Constrained LLM Inference in Edge Computing Systems with Provable Guarantees](https://arxiv.org/abs/2612.23325v1) | 2026-12-16 | 将实测单请求资源费用计入预算债，而非以相似度替代；2+1+2=5 | 标准完成 | 仅报告：Ch56，条件预算性质而非正确性 |
| [PACE: PCIe Arbitration for Co-located GPU Execution](https://arxiv.org/abs/2612.23957v1) | 2026-12-16 | GPU 核的排队优先级不能代替 PCIe 拷贝和 mapped-access 仲裁；2+2+2=6 | 标准完成 | 仅报告：Ch54，限同一设备协作环境 |
| [Where the Interconnect Time Goes in MoE Decode - from System-on-Wafer to Scale-Out Clusters](https://arxiv.org/abs/2612.24012v1) | 2026-12-16 | 将传输、传播、同步和算/访存重叠分开核对 MoE 瓶颈；2+2+2=6 | 标准完成 | 仅报告：Ch52，布线模型不是硬件落地 |
| [SIEVE: Scalable Interpretability & EValuation Engine](https://arxiv.org/abs/2612.24307v1) | 2026-12-16 | 评测任务须在模型与凭据均就绪之后启动并锁评估血缘；2+2+2=6 | 标准完成 | 仅报告：Ch66，平台案例；不涉及攻防测试流程 |
| [Reviving Persistent Memory in the AI Era: Characterization and Guidelines for CXL-PCM](https://arxiv.org/abs/2612.24477v1) | 2026-12-16 | CXL 持久层与活跃 KV 层的读回门槛不同；2+2+2=6 | 标准完成 | 仅报告：Ch54，具体设备和长度的条件边界 |
| [RH-H3 Infinite: Real-Time and Long-Horizon Audiovisual Generation with a 33B Diffusion Transformer](https://arxiv.org/abs/2612.24571v1) | 2026-12-16 | 长视频实时性必须分可播放交付、逐窗口 stall 和启动延迟；3+2+2=7 | 深入完成 | 仅报告：Ch24 的固定窗口实验，不泛化为普遍实时 |
| [Asymmetric Optical Broadcast Memory: Slow Fiber for Fast Prefill](https://arxiv.org/abs/2612.24686v1) | 2026-12-16 | 慢光传送与 prefill batch 放大并存，平均吞吐掩盖回退池尾部；2+2+2=6 | 标准完成 | 仅报告：Ch43，架构模拟 |
| [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](https://arxiv.org/abs/2612.24933v1) | 2026-12-16 | 重要修订：Preview 到完整论文新增共享 checkpoint 与专用适配和物理验证的证据边界；不重复评分 | 深入完成 | 仅报告：Ch26，仅约束版本和实验人口 |
| [When Step-Level Gains Vanish: Serving Limits of Self-Speculative Decoding and Conditional Recurrence in a Hybrid Block-Diffusion MoE v2](https://arxiv.org/html/2612.19754v2) | 2026-12-16 | 重要修订：从已接受草稿拆出真正提交长度；局部 verifier slack 与真实轨迹边界纠正；不重复评分 | 深入完成 | 仅报告：Ch48，纠正 v1 解析，不反转既有结论 |
| [Pushdown Is Not Free: A Small-Scale Measurement of Storage-Side PII Redaction in Text-Cleaning Pipelines](https://arxiv.org/html/2612.22970v1) | 2026-12-16 | 重要修订：旧版一次顺序测量扩为重复与分块流式对照，改变可采用边界；不重复评分 | 深入完成 | 仅报告：Ch27，合成测试不认证漏脱敏 |
| [CoAgent: Concurrency Control for Multi-Agent Systems v2](https://arxiv.org/html/2606.15376v2) | 2026-12-16 | 重要修订：将共享状态提交序与缓冲提交分开，补理想模型的序列化边界；不重复评分 | 深入完成 | 仅报告：Ch82，不认证真实工具并发安全 |
| [Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs v2](https://arxiv.org/html/2609.33477v2) | 2026-12-16 | 重要修订：在新增长串和匹配 HBM 预算下区分近似 replay 与物理页利用；不重复评分 | 深入完成 | 仅报告：Ch45，不改本窗 CoKV 窄注 |
| [X-CoSD: Communication-Efficient Cross-Vocabulary Collaborative Speculative Decoding v2](https://arxiv.org/html/2609.09166v2) | 2026-12-16 | 重要修订：把终止后的回退成本纳入逐 token 轮次的可计算边界；不重复评分 | 深入完成 | 仅报告：Ch48，分析模型的新增验证条件 |
| [An AI Agent Execution Environment to Safeguard User Data v4](https://arxiv.org/html/2604.19657v4) | 2026-12-16 | 重要修订：分开撤销未来授权、阻止信息流与已产生的影响；不重复评分 | 深入完成 | 仅报告：Ch72，仅限防御与合规判断 |
| [PairLens: Uncloaking the Secret Representation Space of Linearly Obfuscated LLMs](https://arxiv.org/abs/2612.24450v1) | 2026-12-16 | 线性隐藏表示不能单独支撑第三方推理保密合同；2+2+2=6 | 深入完成 | 仅报告：Ch72，保密保证的反证信号，不采用攻击流程 |
| [CNMSearch: Residency-Preserving Whole-Program Compilation for Compute-Near-Memory Systems](https://arxiv.org/abs/2612.24197v1) | 2026-12-16 | 以整个图的常驻分配约束卸载，不逐算子独立调参；2+2+2=6 | 标准完成 | 仅报告：Ch49，有限近存编译试验 |
| [Differential Architecture: A Workload Characterization-Driven Approach to GPU Product Differentiation](https://arxiv.org/abs/2612.23559v1) | 2026-12-16 | 除算力和 DRAM 带宽之外，还需锁缓存带宽比较 Prefill／Decode；2+1+2=5 | 标准完成 | 仅报告：Ch54，硬件模型受限 |
| [PL-Bench: Can LLM Agents Construct Mechanized Proofs of Type System Metatheory?](https://arxiv.org/abs/2612.24169v1) | 2026-12-16 | 固定证明目标、明确验证器与公理预算，再比较 agent 性能；2+1+2=5 | 标准完成 | 仅报告：Ch66，证明接口配对的评估实例 |

## 4. 证据与知识整合

### [Codex 0.178.0 稳定版](https://github.com/openai/codex/releases/tag/rust-v0.178.0)

GitHub 公布 `12-15T22:13:51Z` 落本窗。只审真实发布语义变化：[PR #66928](https://github.com/openai/codex/pull/66928)将同一次 `exec` 发起的 goal 后续 turn 纳入等待和收据，并按 turn 计 usage；PR 的设计排除 Plan mode 恢复与显式输出 schema 的续接，不能当作所有运行路径的保证。作者提供两轮回归、乱序目标更新及计数重置的局部测试。终轮输出不授目标业务成功，等待也不重跑既有工具。部分 resume/fork 权限修复已在[前一日预览](../16/README.md#4-证据与知识整合)作为事件说明，本次不再作为内核首发。Ch81 已把 turn 结束、控制面完成与真实效果验收分开。

### [Claude Code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348)

厂商 tag 公布 `12-15T20:07:02Z`。这次修另外三种边界：重开不应复活明确停掉的后台执行；服务端未保存 rewind 不能显示完成，压缩前代码备份不能被恢复路径覆盖；短暂 HTTP MCP 重连要恢复工具可见性，不用场景无工具视为能力永久丢失。公开确版 release notes 是行为/版本事实，未披露私有状态机或回归实现，不给恢复一致性、取消及时性和线上全量发布保证。当前 Ch84 已分开事件投影、持久快照与实际执行状态。

### [Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

官网发布时间 `12-15T21:00Z`。只深查迭代改变的接口语义：[校准迁移](https://aistudio.google.com/docs/decisions-api#calibration-migration)区分置信度定义和取值界限，且虽然问题间不做交叉注意力，增减同批问题仍可引起数值差。精确生产请求形状、rubric 与阈值都要复测；不能据此判断内部 kernel 或跨服务的尾延迟。 语义增量见`AGENT-TOOL-CALLING` [Ch78 的批量判断与生产校准](../../../../books/part-07-agent/78-tool-calling.md#abstract-intent-需要有界解析为-primitive-tool)。

### [Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)

官网发布时间 `12-15T18:00Z`。[Lyria 4 模型卡](https://deepmind.google/models/model-cards/lyria-4/)仍为时间音频 latent 上的扩散，新增文本与音频输入相对 [3.5](https://deepmind.google/models/model-cards/lyria-3-5/) 的文本生成。模型卡定性人评和自动评估有限定提示场景；不是保持指定区间、遵从时间编辑约束的对照实验。

### [Qwen Code v0.30.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.3)

稳定包 `12-15T19:20:46Z`；同轮 CLI/SDK/Desktop 不重复家族。[#20686](https://github.com/QwenLM/qwen-code/pull/20686)在特定供应商的结构化拒绝且本次尚未产生可见输出/工具调用时，最多作一次反应式压缩与重试；不是把文本指令、所有报错或正常重复工具调用当触发。压缩失败保原历史，不由重试授权重做已发生效果。[#20662](https://github.com/QwenLM/qwen-code/pull/20662)的 serve/ACP 中，自动 memory opt-out 约束读和写，受测同 daemon 会话恢复路径保留，外部 ACP peer 不能确认有效 opt-out 时不发任务；不能推广到 linked daemon 或未实现字段的传输适配器。它不屏蔽项目说明，不承诺擦除、整个进程无存储或所有适配器都支持。现有 Ch75 区分原始证据与派生视图，Ch82 要求委派处根据实际状态重验约束。

### [MiniMax M4 RL 与 MOPD](https://www.minimax.io/blog/m4-rl-mopd)

双语原页 `12-16T06:00Z`。只在固定 prefix、同 checkpoint、实际归一化采样分布 p 与同位置重算分布 q 的对照，采样对数比的期望为负 KL；所采动作不在 q 支撑集时可为负无穷。另一组专家—学生监测中，总均值变差而固定的 reasoning/tool 等桶内变好，可以只是桶权重变化，不宜先判定框架精度回归。teacher 与 student 不同权重时不能用作算子差异归因。部分 reward 或长度方案的课题内结果不等于真实云环境普遍收益。 语义增量见`TRAIN-RLHF` [Ch31 的系统成本](../../../../books/part-04-training-system/31-rlhf.md#rlhf-的系统成本)。

### [OpenAgentCore v0.6.0–v0.13.0](https://github.com/MiniMax-AI/OpenAgentCore/releases/tag/v0.13.0)

首尾时间 `12-15T19:13:41Z` 至 `12-16T15:47:06Z`，与上一日 v0.5.1 的不同恢复变动去重。[v0.6.0 测试](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.6.0/internal/api/idempotency_test.go)同键同体等待再复用，超过等待不是批准再做，异体拒绝；[v0.11.0 MCP 测试](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.11.0/internal/integration/mcp_tools_test.go#L196)覆盖不在清单内和禁用路径；[v0.12.0 凭据合同](https://github.com/MiniMax-AI/OpenAgentCore/blob/v0.12.0/docs/credentials.md#what-reaches-the-sandbox)按后端区分 proxy、snapshot 和拒绝创建，不认证网络隔离或凭据永不被后续响应泄露。Ch81/83/72 已分别说明操作去重、工具准入与授予用密但不交付秘密。

### [Compute, Commit, Retrieve: How Recurrent Computation Reaches Attention Memory in Hybrid Language Models](https://arxiv.org/abs/2612.23920v1)

[v1 §3–4、附录 A–B](https://arxiv.org/html/2612.23920v1)成对重算前缀得到 `(KV*, S*)`；读出时交换 KV、状态或两者，并比较定位同一证据的 logit margin。在四个受控 hybrid 的探针里，保留反事实 KV 可保留大部分变化；单换 S 未翻转这些精确检索答案。只说明测试中的读出介质；不能推出 S 在置换前未影响后层 KV，更不能把两类状态当可相互替代。 语义增量见`MODEL-LONG-CONTEXT` [Ch22 Hybrid Attention](../../../../books/part-02-model/22-long-context.md#hybrid-attention-还需要按层分配精确访问预算)。

### [The Fidelity-Resolution Principle: When Fine-Grained Credit Helps or Hurts Reinforcement Learning](https://arxiv.org/abs/2612.24328v1)

[v1 §2–4、§6、§8](https://arxiv.org/html/2612.24328v1)在八个有限合成 MDP 中匹配误差信号预算，改变价值误差的相邻相关性；相关过弱时逐步差分易放大噪声，最细 credit 在低相关设定不及仅末端奖励。小规模数学 critic 观测是 operating point，不是通用切换阈值；真实任务还要处理 critic 偏差、状态分布和分支估算成本。

### [More Agents, More Echo: Why LLM Multi-Agent Systems Overlook What Only One Agent Knows](https://arxiv.org/abs/2612.24280v1)

[v1 §3.3、§4.2、§4.4、§4.6、附录 A.6](https://arxiv.org/html/2612.24280v1)按接收方已知事实标注，比较标准汇报、重复和匹配 filler，轻量 fingerprint 只用于受控事实身份。重复意见不能当作独立证据；不能推断开放文本可无损做 semantic hash，也不能外推所有模型和任务。

### [Lossless Is Not a Benchmark Score: An Occurrence Contract and Storage Audit for Agent Memory](https://arxiv.org/abs/2612.25039v1)

[v1 §3、§5–8](https://arxiv.org/html/2612.25039v1)LCM-X v0.30.4 的 29 个 stub 变项检查缺 ID/时间戳导致的重复和遗漏，另有 12 个 Hermes v0.21.5 宿主短流程；这组宿主短流程用脚本模型，未触发压缩也无工具行；另一次新旧确版真实模型存储审计每臂各一趟，不测重建质量。它检验独立 retrieval 测试未触及的宿主入口与压缩语义；不是任意崩溃/并发时恰好一次保证。

### [CoKV: Accelerating Multi-Agent Serving with KV Page Ownership](https://arxiv.org/html/2612.23532v1)

§3–5，图5–9、表2。全局 prefix 目录副本按批交换有效性，每页仅有持久 owner；多个 owner 通过各自层级读取并经 NVLink 逐层拼给执行 rank，不把临时计算缓冲当第二 owner。基线 sticky/非 sticky、低负载、受测 B200/H200 八卡 GLM-5.3、真实 Agent trace 的 prefill 独立比较，decode 用模拟输出时钟；在 SGLang 中仿实现 LMCache MP 模式（非原生 LMCache），外部存储未实现。低负载原 HiCache 仍可领先，目录同步/转运估算和非叶失效的子树处理是额外成本。没有跨节点故障、生产 TPOT 或任意 fabric 保证。 语义增量见`INFER-KV-CACHE` [Ch45 分布式 Prefix KV](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#分布式-prefix-kv-是带复制与新鲜度的-materialized-state)。

### [FlashFix: Live Failure Recovery for Distributed Training via Node Hot-Swapping](https://arxiv.org/html/2612.24905v1)

§3.1–3.3、§4、§5 图5–9：将已规约梯度镜像给备用节点而非不停发送完整参数，世代/屏障区别半步；AdamW 的有限精度逆操作须保纠正元数据，随后只修变化的邻路，再重做受影响更新。四活一备、A100 80GB／100G RoCE、单进程故障的 MTTR 含重做；2–32 A10G 的仅连接修复另计，大规模数值是投影。备用容量、复制链路、保存修正和相关故障不能省，局部恢复不取代耐久 checkpoint。 语义增量见`TRAIN-CHECKPOINT` [Ch35 在线 Topology Repair](../../../../books/part-04-training-system/35-checkpoint.md#从持久-checkpoint-restart-到在线-topology-repair)。

### [CoPI: Efficient Near-State Replay for Speculative Decoding with Linear Attention](https://arxiv.org/html/2612.23679v1)

§III 图3/4、算法1、§IV 表I–III/图6–8：已接纳 prefix 对应的因子就绪后，PIM 擦平同一状态上的重复搬动，通过逐层 ready 和 GPU 核重叠。A100 PCIe 基线、三种模型、BF16 输出/FP32 状态下做 trace-replacement HBM2 模拟，有争用与同步模型。窄并行或朴素卸载可更慢，不是实际部署、真实器件能耗或服务 SLO。

### [Estimating LLM Serving Latency Near and Beyond the Training Data](https://arxiv.org/html/2612.25078v1)

§3–§5 表3/4/6、附录F 表30：InferenceX 按设备/家族/模型/注意力分层 holdout 和 11 GPU 的盲测系列，不以训练分布内拟合差额预测全新部署。单个本地 anchor 在相同卡数配置更有用；将单卡校准外推多卡仍明显偏，MI350X 残余也大。不把 TPOT 中间测量当 TTFT、尾部或服务 SLO，也不能替代目标组合压测。公开工具范围不包括所宣之外的 MoE 设计。

### [Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act](https://arxiv.org/abs/2612.22981v1)

[确版 v1](https://arxiv.org/html/2612.22981v1) §3–6：90 个 GUI 任务中 45 个同时有文字版，匹配规则、目标和初始状态；换接口后五个模型都改善，但排序翻转。观测与动作接口共同改变，不鉴定是感知、动作或 harness 中哪个单因素。

### [Global Geometry Hides Local Conflict: Coordinate-Level Control of Preference Drift Under Continual Learning](https://arxiv.org/abs/2612.23314v1)

[确版 v1](https://arxiv.org/html/2612.23314v1) §4–6、§8：多个种子成对比较 Qwen3 LoRA 的继续训练与等范数对照；抵消可使全局指标不显著，局部 log-likelihood 与生成评价不完全吻合。坐标结论依赖参数基底，不授跨模型的通用修复。

### [Under Pressure: Characterizing the Reliability of Learned Rewards in Real-World Robot Reinforcement Learning](https://arxiv.org/abs/2612.24602v1)

[确版 v1](https://arxiv.org/html/2612.24602v1) §3–4：逐段加训练压力并用终止判据确认任务成功，任务间失配区不同；独立诊断含特权观测。高代理分不能替代物理终态或真实风险验收。

### [Count Bytes, Not Vectors: At Equal Storage, Many Low-Bit Vectors Beat Few Full-Precision Ones](https://arxiv.org/abs/2612.23342v1)

[确版 v1](https://arxiv.org/html/2612.23342v1) §3–4：ViDoRe 与两类 Col 系检索器，固定页容量改变向量量/位宽，对照质心方案；未覆盖 ANN、元数据全部费用和端到端应用表现。

### [Efficiency or Collapse? Reward Shaping for Token-Efficient Mathematical Reasoning in GRPO Under Sparse Verifiable Rewards](https://arxiv.org/abs/2612.23441v1)

[确版 v1](https://arxiv.org/html/2612.23441v1) §4–6、图1、表4–5：同一 Qwen2.5-0.5B 与 GSM8K、改长度奖，正确门控缩短输出而准确率区间跨过零；无条件惩罚很快收缩输出并损伤正确率。早期组内信号归零是日志关联而非独立干预，且答案格式可能混杂。

### [Length Feedback and Reversed Sample Rankings in Direct Preference Optimization](https://arxiv.org/abs/2612.23080v1)

[确版 v1](https://arxiv.org/html/2612.23080v1) §4–6：固定 Llama2-7B、TL;DR、rank16 LoRA，人工改变偏好标签长度噪声；外层奖励改变 learned weighting 的方向。拟合去趋势与局部平衡不证明自然噪声也可被清除。

### [Training LLM Agents to Recover from Tool-Response Interruptions](https://arxiv.org/abs/2612.23508v1)

[确版 v1](https://arxiv.org/html/2612.23508v1) §3–4：在已成功轨迹的有效调用插一次暂态扰动，并分别奖励干净/恢复后缀；三档模型和五个域内任务衡量恢复比例、额外续写。未覆盖持续中断、串联故障或持久副作用。

### [PACE: Progress-Aware Curriculum from Execution Feedback for Agentic Reinforcement Learning](https://arxiv.org/abs/2612.23090v1)

[确版 v1](https://arxiv.org/html/2612.23090v1) §3–4.5、附录 E：全轨迹补充误差前的可达重置点，以可观测错误改善分配调用，兼顾前缀变动及预测不确定性。比较名义调用量，不等于比较总训练算力；需付诊断、状态恢复及历史轨迹成本。

### [Breaking the Orchestration Monoculture: Training Generalizable LLM Agents via Multi-Orchestration RL](https://arxiv.org/abs/2612.24687v1)

[确版 v1](https://arxiv.org/html/2612.24687v1) §3–5、表1、附录 E.1：按现有编排分别组采样，每组 4 个 rollout，bandit 按时变收益调配；对照固定 ReAct 并尽量匹配 rollout 量，其结果不证明任意策略总预算等价。

### [Deep Latent State Propagation for Autoregressive Transformers](https://arxiv.org/abs/2612.23076v1)

[确版 v1](https://arxiv.org/html/2612.23076v1) §2、§4.1–4.3、表5：两段主干把前一 token latent 带到下一 token，保持顺序前向，评估有限项近似 VJP 与准确 BPTT/同构 NoState。125M 受测点有质量回收且反传比精确版本快，仍比基线贵，早期朴素迭代不稳。

### [How Far Must Gradients Travel in Fast-Weight Language Models?](https://arxiv.org/abs/2612.23341v1)

[确版 v1](https://arxiv.org/html/2612.23341v1) §3.2、§4.2、§5.1、表4：保 forward fast weights，用 stop_gradient 跨 chunk 截反传，对比相同 chunk 的 checkpointed full BPTT。临时激活占用下降但困惑度随 chunk 改变；只验证 JAX 路径，不能宣称端到端内存平坦或胜过融合 kernel。

### [Rigid Positional Encoding for Multi-View Transformers](https://arxiv.org/abs/2612.23668v1)

[确版 v1](https://arxiv.org/html/2612.23668v1) §3.2、附录 A、§4.1–4.3：逐 token 的相机/射线变换通过群表示分解相对变换，控制 backbone 比较视角及几何任务；等变条件依赖正确位姿和所选表示，未验证校准误差常态下仍成立。

### [Worlds Teach, Actions Execute: Decoupled World-to-Action Distillation for Robot Manipulation](https://arxiv.org/abs/2612.23828v1)

[确版 v1](https://arxiv.org/html/2612.23828v1) §II-B–C、§III-D、表VI：冻结视频教师，训练时辅助外观分支重构动态，部署剔除；测试有模拟集和少量真实任务，硬件步延迟是单路径且真实成功结果有分歧，不外推任务耗时或泛化。

### [Resolving Rotational Ambiguity in JEPA World Models with Anisotropic Predictors](https://arxiv.org/abs/2612.24874v1)

[v1 PDF](https://arxiv.org/pdf/2612.24874v1) §3–5、表2–4：时间常数分离时线性各向异性预测与 PairSIGReg 有助恢复基底；多种子探针在总体 R² 接近时轴匹配改善，但绑近的时间尺度仍失败，不能推出真实因果状态轴。

### [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](https://arxiv.org/abs/2612.23913v1)

[v1 PDF](https://arxiv.org/pdf/2612.23913v1) §3.2–3.3、§4.2–4.4/表4：用冻结生成器的 flow loss 训练 queries，再在动作学习前移除生成器与 VAE；静态、打乱与无第一阶段对照区分部分因素。受测真实任务改善，但另有随机场景落后，不授泛化或整机实时保证。

### [CoSearch: Cooperative Estimation across Memory and SSD for Graph-Based Vector Search](https://arxiv.org/abs/2612.24657v1)

[确版 v1](https://arxiv.org/html/2612.24657v1) §2.2–3.3、§5、图4–7：驻内存的边编码与点编码协调；单查询线程、固定内存封顶并在同召回率比较，降低的是搜索工作集而不是总索引。无生产并发或下游问答保证。

### [Mixture-of-Quants: Hosting High-Precision LLMs at Low-Precision Memory Bandwidth](https://arxiv.org/abs/2612.23031v1)

[确版 v1](https://arxiv.org/html/2612.23031v1) §3、§5、表2、图3/5、§11：W4 基座与按需 W4 残差可恢复 W8 权重信息，重试仍支付计算、CUDA graphs 路径差异及存储。GH200 单流把残差放 Grace LPDDR 才有带宽节省机会；全 HBM 可负收益。质量和吞吐最优门不是同一测试点，无服务并发保证。

### [Sub-Millisecond Causal Transformer Reranking for Mobile Pinyin Input](https://arxiv.org/abs/2612.23074v1)

[确版 v1](https://arxiv.org/html/2612.23074v1) §3.2、§3.4、§5、表1–4：近似 logZ、packed INT8 与固定前缀覆盖，Apple Silicon 单线程实测区分 rerank 与全链；输入法上的对比质量与延迟不认证通用 LM。

### [BitVLA on an Edge FPGA: Ternary Vision-Language-Action Inference End to End](https://arxiv.org/abs/2612.23092v1)

[确版 v1](https://arxiv.org/html/2612.23092v1) §II、IV、V–VI、表I–IV：PC/仿真/板上验证绑定同算术实现，变更算术后需冻结新基线。KV260 上只测一次动作 chunk，控制成功仍在模拟；无物理闭环频率和场景稳定性证明。

### [CloudFS: An Agent-Native Interface for Cloud Infrastructure Management](https://arxiv.org/abs/2612.23711v1)

[确版 v1](https://arxiv.org/html/2612.23711v1) §3.2–3.3、§4.2、§4.5、§5：按当前对象状态做带版本的预检，变动后告知后续调用，实际效果仍单独读回。实云维护结果不认证跨操作事务、安全、全错误可回滚或数据恢复。

### [PAIR-V: A Probe-Guided Agent for Optimizing Instruction Sequences and Register Use in LLVM](https://arxiv.org/abs/2612.23059v1)

[确版 v1](https://arxiv.org/html/2612.23059v1) §3.1–3.4、§4.1/4.4、图5：受控 LLVM 后端对比 SDPA 等算子的等价序列和分配后依赖；目标 RTL 仿真 cycles 非真实端到端加速。

### [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](https://arxiv.org/abs/2612.23105v1)

[早期作者 README](https://github.com/choiszt/context-for-vla/blob/9f80c8a50dc7db452b4e1900c7188bfb3f5bbb64/README.md)已载同一 Context 主实验，commit 不独立证明当时公开；不将那部分再列首发。当前[确版 PDF](https://arxiv.org/pdf/2612.23105v1) §5 表4 与 [closed_loop.csv](https://github.com/choiszt/context-for-vla/blob/3398a5da964edbaeb00e8234096b2a583f81fc3f/results/closed_loop.csv)表明仅训练在 ground-truth 当前子目标上，测时仍可用两个生成式 planner 在七个受测模拟设置产生改善；不证明所有 VLA 在压力下都依赖该状态。

### [Resource-Constrained LLM Inference in Edge Computing Systems with Provable Guarantees](https://arxiv.org/abs/2612.23325v1)

[确版 v1](https://arxiv.org/html/2612.23325v1) §III–VII、表II：用于边缘推理的 measured-cost virtual queue，在有界成本假设下约束长期预算；仅采 RTX3090 上给定模型与请求的预算边界，不外推其他硬件吞吐及线上质量。

### [PACE: PCIe Arbitration for Co-located GPU Execution](https://arxiv.org/abs/2612.23957v1)

[确版 v1](https://arxiv.org/html/2612.23957v1) §3、§3.5、§4.1/图7：分别切分主机发起的拷贝和对设备 mapped access 设 credits。H100 单卡压力测试比较链路共占，不证明跨设备互联、强隔离或普遍 SLO。

### [Where the Interconnect Time Goes in MoE Decode - from System-on-Wafer to Scale-Out Clusters](https://arxiv.org/abs/2612.24012v1)

[确版 v1](https://arxiv.org/html/2612.24012v1) §3.5、§5、§6.3/图7：按 DeepSeek-V3 trace 模拟拓扑并用公开微基准校准。不同 batch 和假设 hop 延迟可使带宽瓶颈翻转；不是实际 wafer-scale 部署，不能迁移单个最优切分点。

### [SIEVE: Scalable Interpretability & EValuation Engine](https://arxiv.org/abs/2612.24307v1)

[确版 v1](https://arxiv.org/html/2612.24307v1) §4.5、§5.1、§6.2、§7.1–2：按模型暖租约和队列管理 worker，评估冻结产物区分数据版本。部署日志与一次性的 T2 单条路径测量不能给出一般因果提速。

### [Reviving Persistent Memory in the AI Era: Characterization and Guidelines for CXL-PCM](https://arxiv.org/abs/2612.24477v1)

[确版 v1](https://arxiv.org/html/2612.24477v1) §III 表1、§IV.D、§V.C/图15–16：H100 vLLM 的 Llama3.1-8B BF16，CXL-PCM 真设备；短前缀重算占优、较长前缀从持久层回读可较快。读回不认证 cache identity，且不能外推 DDR 替代或全部 CXL 产品。

### [RH-H3 Infinite: Real-Time and Long-Horizon Audiovisual Generation with a 33B Diffusion Transformer](https://arxiv.org/abs/2612.24571v1)

[确版 v1](https://arxiv.org/html/2612.24571v1) §3–6/表7、§12：在 8×5090 双 PCIe switch、33B FP4-RHT16、固定 4 NFE 与两轮启动中，分别测总交付、启动、播放缓冲与单窗失约；近十分钟样本总时钟接近内容时长，但部分窗口超出时限，立即播放时出现交付片段迟到，短任务也有反例。较早的[模型卡](https://huggingface.co/RunningHub-Official/RH-H3-Infinite-Weights/blob/3b492eb21460e9d1b4afe86b7ab51b0b16c29048/README.md)和代码不算本窗发布；本行是新增实测协议。

### [Asymmetric Optical Broadcast Memory: Slow Fiber for Fast Prefill](https://arxiv.org/abs/2612.24686v1)

[确版 v1](https://arxiv.org/html/2612.24686v1) §4–6、§8 表2、§9：按较慢波长速率选较大 batch，并付激活 SRAM；系统仿真出现回退池不足时响应尾部变差、吞吐仍近似不变。不是物理器件测得的加速或供给保证。

### [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](https://arxiv.org/abs/2612.24933v1)

[更早的作者 Preview](https://github.com/HorizonRobotics/HWM/blob/1a7f3770a58c3701a25dd1177054421b55a381e2/assets/hwm-0-technical-report-preview.pdf)已说明模型主干。新增 [v1 原件](https://arxiv.org/pdf/2612.24933v1) §3.4、附录 D–G 给出共享 checkpoint 适用的 benchmark、需专用 checkpoint/adapter 的分支和附加物理结果；不把共享参数等同所有本体或任务零适配。

### [When Step-Level Gains Vanish: Serving Limits of Self-Speculative Decoding and Conditional Recurrence in a Hybrid Block-Diffusion MoE v2](https://arxiv.org/html/2612.19754v2)

[原 v1 记录](../16/README.md#4-证据与知识整合)保留。v2 §2、§3.2 按局部 verifier 条件解释 accepted prefix 与实际 committed token，并在所有 draft 接纳条件下区分额外提交；固定批组成的确定性不意味变更并行脚本后逐项一致。§4.1 保留老师强制块和实跑单 token bridge 未等合同的界线，故不改真实轨迹与局部 step 不可互代的结论。

### [Pushdown Is Not Free: A Small-Scale Measurement of Storage-Side PII Redaction in Text-Cleaning Pipelines](https://arxiv.org/html/2612.22970v1)

[9 月 25 日原作者的出版记录](https://api.datacite.org/dois/10.5281/zenodo.22964229)与[确版旧稿](https://github.com/EDGAhab/llm-cleaning-pushdown/blob/6b03a4693fd9b0e0dfb2592ee094c358c5059e6e/paper/paper.md)支持先前核心。v1 §4.1、§4.4 新增重复试验、算力份额修正和流式变体；它可减少顺序 pushdown 代价，但 NER 成本主导的试点和合成数据不等于真实网络收益或合规。

### [CoAgent: Concurrency Control for Multi-Agent Systems v2](https://arxiv.org/html/2606.15376v2)

v2 §5.2–5.4、附录 A 的单调任务序与带版本读/补偿，要在提交前消解交互；形式证明假设确定性修复及弱公平。§7 修改过的 CAS 式 harness 和回滚停止限不适用于任意 Kubernetes API 或不可逆效果；[旧 v1](https://arxiv.org/html/2606.15376v1)保留。

### [Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs v2](https://arxiv.org/html/2609.33477v2)

v2 附录 D.1–D.2 成对比较 chained/unchained/full prefill，4–8 轮范围未检出单调累计误差，不是精确重建；匹配 63.63 GB 前的池分配不同，vLLM 基线在 HBM-only 对照可明显胜过静态 sidecar，不能只从算法名称归因、也不能外推更长轨迹。[旧 v1](https://arxiv.org/html/2609.33477v1)。

### [X-CoSD: Communication-Efficient Cross-Vocabulary Collaborative Speculative Decoding v2](https://arxiv.org/html/2609.09166v2)

§IV.B、式86–90、§V/表II 加入截尾尝试和时延分解、额外基线。HR/SR-DV 已在[旧 v1](https://arxiv.org/html/2609.09166v1)；新结论仍依赖所给接受分布、下行与回退成本，不能视为任意异构模型或 tokenizer 下的稳定净收益。

### [An AI Agent Execution Environment to Safeguard User Data v4](https://arxiv.org/html/2604.19657v4)

§6.4/图8 匹配设置显示更紧的边界能减少未授权读取，却会使小模型的错误计划/任务失败增加；§7 的撤销不代表回收既披露信息。相对[旧 v3](https://arxiv.org/html/2604.19657v3)的既有执行策略，新增边界不泛化为完整性、全路径保密或持久副作用保证。

### [PairLens: Uncloaking the Secret Representation Space of Linearly Obfuscated LLMs](https://arxiv.org/abs/2612.24450v1)

确版 v1 的威胁假设与多个稠密及 MoE 测试仅用于收紧防御边界：保持相加结构的表示混淆不是密码学保密证明，轮换也不能单独证明用户提示或输出保密。论文的受测保护不能代表所有部署；核对授权范围、机密边界和独立安全验收，不采用攻击步骤、恢复过程或攻击性能数。

### [CNMSearch: Residency-Preserving Whole-Program Compilation for Compute-Near-Memory Systems](https://arxiv.org/abs/2612.24197v1)

[v1 §3.2 图5、§4.1、§4.5 图8–11](https://arxiv.org/html/2612.24197v1)把阶段权重放在常驻 DPU 分组，再选走主机还是设备；跨类时共享同组仍可能需重装程序。受测双路 Xeon、真实 UPMEM、W8A8/int32，是 batch 1、预载后一个 Decode step；先决定哪些算子值得卸载，在此基础上计入跨设备重叠仍可带来局部增益，不能外推满通道 CPU 的软件基线或通用在线服务。

### [Differential Architecture: A Workload Characterization-Driven Approach to GPU Product Differentiation](https://arxiv.org/abs/2612.23559v1)

[v1 §III–IV.B、表I、图1–3/5–6](https://arxiv.org/html/2612.23559v1)回放 A100 数据于周期级模拟器，以 Prefill／Decode 的 GEMM 和 FMHA 为实例分开减 SM、DRAM 与 cache 带宽。部分 Prefill 仍吃 L2；减少 SM 发射能力也能让 Decode 不再处于同一内存瓶颈。不是制造或端到端 SLO 的证据。

### [PL-Bench: Can LLM Agents Construct Mechanized Proofs of Type System Metatheory?](https://arxiv.org/abs/2612.24169v1)

[v1 §2、§3.1、§3.3、§4](https://arxiv.org/html/2612.24169v1)在配对证明目标上改变证明助手与编码，固定 agent、时间与本地 harness；解释器检查证明及授权公理。100 个平行案例中有 20 个做变量绑定表示对照；每个配置只跑一条会话，5 小时内可多轮。排名不是通用数学发现或一般代码执行质量。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、不进入 Books、不支撑无遗漏断言）：

- [Google Research](https://research.google/pubs/)、[Meta FAIR](https://ai.meta.com/research/publications/)、[Qwen Research](https://qwen.ai/research)和 [MiMo](https://mimo.xiaomi.com/)的可见公开切片及具名确版已查；单独的研究编年缺少可核日级条目边界。重开条件：对应原厂日期目录或能证明 12-16 归属的具名原件；只补该入口或项，不重跑本日。
- 混元[原暂停](../_sources/daily-20261204/DISCOVERY.md)仍有效，没访问或优先用转载替代。重开条件：用户解除暂停，再查 12-16 官方「全部」与命中原文。
- [Albus v1](https://arxiv.org/abs/2612.23026v1)的 [OpenReview](https://openreview.net/forum?id=E2nid6vm0N)存较早论坛线索，但公开页、确版附件与 API 未带回可用原件。重开条件：能确认早期公开日及与 v1 的机制/评测差额的原论坛版本或作者确版。
- [AdapLLM v1](https://arxiv.org/abs/2612.22987v1)：[作者 12-03 校方研讨摘要](https://events.st-andrews.ac.uk/events/school-of-computer-science-pgr-seminar-13/)已公开主要机制；一个更早文件名对应近同正文，但文件创建日期不是公开日期。重开条件：可定时的作者完整早期稿，或能证明本窗新增技术结果的原件差额。
- [SkillRefiner v1](https://arxiv.org/abs/2612.22969v1)：本窗原榜可查，但[较早同题材料线索](https://github.com/AkihikoWatanabe/paper_notes/issues/6771)与当期稿核心相符，尚无作者公开确版时间可比对。重开条件：作者档案/会议确版，或核实本窗出现的独立贡献证据。仅来源不明，不作零命中。
- [2612.16465v3](https://arxiv.org/abs/2612.16465v3)有原件、未标 v3 整篇撤回，但作者仍称须完成机构审阅后重交，未见明确确认；不恢复昨日已移除的 v2 正面证据。重开条件：作者确认批准公开或由正式出版版本证明。

窗外独立事项：[Codex #68587](https://github.com/openai/codex/issues/68587)在 `12-16T16:30:42Z`（北京时间 12-17）提交，涉及 schema 情况的运行报告；不修改 v0.178.0 本窗发布归属，也不把未经复现的报告当结论。

## 6. 复核

复核者：`/root/dec17_final_audit`（日级非作者）；`/root/dec17_org`、`/root/dec17_models`、`/root/dec17_systems`（各切片、交叉校准与实际写后读回）

结论：通过

独立检查全部 55 项的日期、原始链接和确版、证据层级、Books 处置及本地锚点；核对 14 个日频来源和 1 个定点触发，并抽查 cs.DC／CL／AI 原榜与 RSS 的日期、分段和停止边界。逐项证据由切片确版审阅与日级定点复核合成，不声明独立全量重读附件。排除样本覆盖范围外应用、一般系统、前期同家族、无实质修订与撤回资格；特别核了 MIA、SafeRetry、API 延迟更正、SkillRefiner 日期线索和表示隐私的防御边界。普通 5～6 分只读支撑命题的相关部分；仅涉及版本行为和纠错的 6 分按受影响条件深入，不扩大至全文全版本。

复核发现并修正了 RH-H3 的片段时限、CNMSearch 的收益归因、LCM-X 的宿主测试边界、Qwen 的继承范围和 Codex 的接口承诺措辞。5 处 Books 实际段落均经非作者读回并比对相邻论证：Ch22、Ch31、Ch35、Ch45、Ch78。报告校验、42 项日期回归、工作树与暂存区的 `git diff --check` 均通过；校验不代表部署复现或 §5 外部缺口已消失。
