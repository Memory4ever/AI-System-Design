# Daily Research — 2024-02-03

**规范：** V3
**窗口：** 2024-02-02 ～ 2024-02-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:11:07+08:00

## 1. 结论

28 个候选家族已完成必要审阅，其中 21 个精确首版、7 个重要修订。冻结主干、只训练 stage-local 出口会改变流水线反向依赖；这不证明浅层与完整深度输出相同。奖励变换即使保留回答的严格排序，也不保证期望奖励与 KL 权衡下的最优策略不变；逐 token 奖励的分配也不能自证真实信用。两处长期判断分别整合到 Ch38 和 Ch31，已通过独立写后复核。OLMo 与 Dolma 分别说明训练的可回读性和过滤反证，不重报 Dolma 已公开的旧制品；无法验证的来源版本隔离在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,444 个可解析时间，窗内 0；历史 Research 窗前/后、Blog 两个窗内快照各有 21 个内容路径，同入口集合相同 | 已检查 | 只覆盖 feed 和快照可见切片，不能推全站其它短期发布 |
| SRC-ANTHROPIC | [News 窗内快照](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news) 63 项；历史 Research 窗前后各 32 项且路径集合相同 | 已检查 | 只覆盖可见两入口，不外推子专题或两次快照之间的变化 |
| SRC-GOOGLE-AI | [DeepMind p6](https://deepmind.google/research/publications/page/6/)和 [Research 二月 Blog](https://research.google/blog/2024/02/)按题逐个落在旧稿、版本或日期留项；#182 及 #549 不重复计数。Imagen 2／Bard／ImageFX 官网 UTC 02-01 15:00 均在窗外 | 受阻 | 同期完整 Publications 未恢复；Fractal、Robust Agent 和 REVEAL 缺可定时的当时正文或版本差 |
| SRC-META-AI | [历史 Research 左](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/)／[右](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)显示同样六条精选；[W4A16 原页](https://ai.meta.com/research/publications/accelerating-a-triton-fused-kernel-for-w4a16-quantized-inference-with-splitk-work-decomposition/)标 01-09 | 受阻 | 缺完整同期目录和 #14 可对比的旧全文；不按 New 推首发 |
| SRC-QWEN | [团队 Blog RSS](https://qwenlm.github.io/blog/index.xml) 44 个时间，UTC 前后最近 01-25 05:33、02-04 05:33，窗内 0；[Qwen1.5 公告](https://qwenlm.github.io/blog/qwen1.5/)标 02-04 | 已检查 | 只证明该博客归档未查到本窗，不从公告页推所有制品时间 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/news/)可见段未到此窗；Coder 示范与 README 让终止 ID 读 tokenizer，Coder/LLM 另改原论文链接，MoE 具名窗口无提交 | 受阻 | 这几处分支无新模型或系统机制；机构档案缺，不能把提交时刻当公告 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)到 2024-05-29；旧域根与 /blog 的 UTC 01-28～02-05 CDX 200 查询无返回 | 受阻 | 缺本窗 Kimi/长上下文同期目录或具名正文 |
| SRC-TENCENT-HUNYUAN | 用户持续暂停，未访问该源或不可拆分材料 | 受阻 | 用户明确恢复时才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)未到 2024；[ChatGLM3 固定 commit](https://github.com/zai-org/ChatGLM3/commit/f5a1b8c28d267261a7dc8f77eaa534e74c457d57)核得依赖下限、量化使用注释和已测硬件范围变化 | 受阻 | 不是模型发布，缺同期研究目录 |
| SRC-BYTEDANCE-SEED | 官方 2024 年筛选论文及博客各走 0/20/40 至 `has_more=false`；实返 0/2、当窗 0，声明为 52/43 | 受阻 | 分母不合；默认区域不外推为全目录，需当前缺失实体或同期正文 |
| SRC-BAIDU-ERNIE | [旧文心一言窗内](https://web.archive.org/web/20240201164954id_/https://yiyan.baidu.com/)及窗后均实取 1,812 bytes 产品壳，无研究入口；千帆 02-05 初版不属本窗 | 受阻 | 缺同期 Research / Blog，不用近期 ERNIE 仓倒推 |
| SRC-XIAOMI-MIMO | [小米 Q1 公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 2025-04 首开 MiMo 推理模型 | 不适用 | 限 MiMo 指定发布线 |
| SRC-MINIMAX | [Minimax 英文](https://www.minimax.io/blog)与中文研究现站未到目标年；[旧 API 左邻界](https://web.archive.org/web/20240129143742id_/https://api.minimax.chat/)只为产品壳，无发布 href | 受阻 | 缺同期 ABAB 具名版本或历史目录 |
| SRC-ARXIV | [本窗原榜](https://web.archive.org/web/20240202050737id_/https://arxiv.org/list/cs/new)上、下均 1–643；379 New、49 Cross、215 Replace。按注册表题名主题读命中题摘与必要正文，修订只读具名 vN−1/vN | 已检查 | [作者筛选及恢复点](../_sources/daily-20240203/DISCOVERY.md#author-screening)；本榜筛选不是逐篇深审；入选的必要证据见 §6 |
| SRC-OPENREVIEW | 只触发 [REVEAL](https://openreview.net/forum?id=V8qau7Y2jL)与 [Robust Agents](https://openreview.net/forum?id=pOoKI3ouv1)具名论坛，均到浏览器验证停止 | 受阻 | 不绕过，等待真实带版本的公开回执；不扫会议总榜 |
| 表外：[Ai2](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580) | 按 #359 OLMo / #82 Dolma 追官方技术报告、旧制品与发布时间证据 | 已检查 | 只计独立技术报告内容，不由站级日历或单一 commit 增加制品发布日期 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EE-Tuning v1](https://arxiv.org/html/2402.00518v1) | 2024-02-02 | 冻结主干后局部监督使出口反传停在 stage 内，降低增设/适配出口的成本；2+2+3=7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 排程合法性](../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)；独立写后通过，见 §6，不迁移 Decode 默认路径 |
| [Understanding the Expressive Power and Mechanisms of Transformer v1](https://arxiv.org/html/2402.00522v1) | 2024-02-02 | 固定稀疏历史与输入相关历史需要不同读出，位置衰减形状影响特定函数族的逼近难度；2+1+3=6 | 标准完成 | 仅报告：`MODEL-LONG-CONTEXT` 的可寻址状态不变，不从构造性存在定理定 RoPE/T5 或训练预算 |
| [Transforming and Combining Rewards v1](https://arxiv.org/html/2402.00742v1) | 2024-02-02 | 严格单调递增变换维持严格排序，不保证期望奖励与 KL 权衡不变；联合条件独立时对数概率和对应合取；3+2+2=7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 多目标聚合](../../../../books/part-04-training-system/31-rlhf.md#从人群差异到多目标聚合)；独立写后通过，见 §6，不当普适安全奖 |
| [Formal-LLM v1](https://arxiv.org/html/2402.00798v1) | 2024-02-02 | 生成中运行自动机约束，把产物类型、回溯和终局质量分开；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [计划状态机](../../../../books/part-07-agent/79-planning.md#decomposition-language-让计划成为可执行状态机)及 tool graph 仍由 runtime 核合法性 |
| [LLM Evaluation by Data Compression v1](https://arxiv.org/html/2402.00861v1) | 2024-02-02 | 时间切片压缩率与跨窗退化各自衡量，显式暴露上下文和 tokenizer 混杂；2+2+2=6 | 标准完成 | 仅报告：Ch66 的已知时间切片、独立参考和评价可比性不变；压缩不是闭源训练谱系或任务可靠性的证据 |
| [OLMo v1](https://arxiv.org/html/2402.00838v1) | 2024-02-02 | 开放中间 checkpoint、训练输入与评测协议，让基座训练选择可逐段回读；2+2+2=6 | 标准完成 | 仅报告：不把训练进度/公开材料误称复现，或把单沿途学习率变化当单因果；初始 owner `TRAIN-PRETRAINING` |
| [Dolma 技术报告 v1](https://arxiv.org/html/2402.00159v1) | 2024-02-02 | 以 1B 同协议消融对照旧过滤线：组合的评价收益与 PII 结果无可测差异是不同判据；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DATA` 已区分训练效果、许可和真实隐私风险；无效用差不能授权不脱敏 |
| [Efficient Exploration for LLMs v1](https://arxiv.org/html/2402.00396v1) | 2024-02-02 | 主动选反馈对把有限标注预算移向候选的不确定性；2+2+2=6 | 标准完成 | 仅报告：Ch31 只将模拟比较读成采样效率反例，不作为真人反馈或真实质量提升 |
| [Dense Reward for Free in RLHF v1](https://arxiv.org/html/2402.00782v1) | 2024-02-02 | 奖励模型最后位置的 attention 提供完成轨迹后的分量分配，不等中间步骤真值；2+2+2=6 | 标准完成 | 仅报告：Ch31 保终局结果与真实 credit 的边界；不采用“零成本”或一般最优政策保证 |
| [EXO v1](https://arxiv.org/html/2402.00856v1) | 2024-02-02 | 有限参数策略到同一目标分布可用反向或正向 KL 近似，极限梯度不相同；2+2+3=7 | 深入完成 | 仅报告：`TRAIN-DPO` 的偏好损失与 reward/KL 目标保持分开，不以渐近等式替换生产训练 |
| [Non-Exchangeable Conformal Language Generation v1](https://arxiv.org/html/2402.00707v1) | 2024-02-02 | 用近邻校准控制预测集宽度与 token 覆盖的取舍；2+2+2=6 | 标准完成 | 仅报告：`MODEL-SAMPLING` 的候选集操作不保证事实性，近邻预算和分布错配需另测 |
| [Unlearnable Algorithms for In-context Learning v1](https://arxiv.org/html/2402.00751v1) | 2024-02-02 | 删除任务适配样本的分布重建与部署期每请求成本是两本账；2+2+2=6 | 标准完成 | 仅报告：`AGENT-CONTEXT` 只承载读取和可删除证据；不等清除预训练和所有留存状态 |
| [Learning Planning-based Reasoning by Trajectories v1](https://arxiv.org/html/2402.00658v1) | 2024-02-02 | 可把在线搜索压力搬到离线偏好训练，但过程对的添加比例并非越大越好；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DPO` 只取配对人口和反侧，不把合成过程奖认作独立人类推理真值 |
| [DOTA v1](https://arxiv.org/html/2402.00235v1) | 2024-02-02 | 解码器式 ASR 仍可对整段语音做双向可见，掩码和编解码器各自改变质量；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的输入表示与输出因果边界不变，不授流式延迟 |
| [AnimateLCM v1](https://arxiv.org/html/2402.00769v1) | 2024-02-02 | 分开图像与运动先验蒸馏，保留适配界面和少步生成的画质反侧；2+2+2=6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 只取一致性蒸馏的历史受限选择，不以 NFE 当服务时延 |
| [PAM v1](https://arxiv.org/html/2402.00282v1) | 2024-02-02 | 无参考音频质量代理在域内和域外排序可翻转，句级与系统级分别看；2+2+2=6 | 标准完成 | 仅报告：Ch66 的代理评价需独立校准；不得替人耳、参考录音或其他质量维度 |
| [Soft Mixture of Adapters v1](https://arxiv.org/html/2402.00828v1) | 2024-02-02 | 用软合成 slot 而非每 token 过每 adapter 改变预算，增加 expert 不保证增益；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-LORA` 中参数效率和执行成本继续分账，不把 AST 的结果移植到 LLM 路由 |
| [LMCor v2](https://arxiv.org/html/2305.13514v2) | 2024-02-02 | 重要修订：增加英德翻译与更强摘要基座对照，核重写与候选内选择的反侧；不重复评分 | 深入完成 | 仅报告：Ch80 的修订成本、语义和基线需独立，新增受限评测不定默认纠错器 |
| [Revisiting Language Priors in VLMs v3](https://arxiv.org/html/2306.01879v3) | 2024-02-02 | 重要修订：加 ImageNet 标签人口及跨评分器对照，验证语言先验扣除的方向和未胜基线；不重复评分 | 深入完成 | 仅报告：`MULTIMODAL-REPRESENTATION` 的视觉证据与先验应分开，不能普遍固定校准权重 |
| [InstructRetro v2](https://arxiv.org/html/2310.07713v2) | 2024-02-02 | 重要修订：新增继续训练 GPU-hour 分母、索引质量／查询开销与摘要对照；不重复评分 | 深入完成 | 仅报告：Ch76 不按作者历史点定现代索引/SLO，不重复写 v1 的检索预训练 |
| [ERASER v2](https://arxiv.org/html/2311.16136v2) | 2024-02-02 | 重要修订：已有平均等待对照新增请求等待分布，分离可立即响应和尾部风险；不重复评分 | 深入完成 | 仅报告：`INFER-SCHEDULING` 只保分布反侧，类别预测一致不等隐私、删改完成或线上 SLO |
| [EE-LLM v2](https://arxiv.org/html/2312.04916v2) | 2024-02-02 | 重要修订：同 7B 的阈值、逐出口 token 和输出例子补足提前提交反例；不重复评分 | 深入完成 | 已有覆盖：`INFER-DECODE` [Depth State](../../../../books/part-05-inference-system/44-decode.md#depth-与-session-都可以成为-decode-state)已有直接退出改变分布、需要核验或回退；不把例子当工作负载 |
| [α-UMi v2](https://arxiv.org/html/2401.07324v2) | 2024-02-02 | 重要修订：ToolBench 实时工具执行的新对照，拆离线 GT 路径、pass 与相对 win；不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 的评价分母与真实工具状态各有边界，不因作者指标改生产执行器 |
| [TimesFM v2](https://arxiv.org/html/2310.10688v2) | 2024-02-02 | 重要修订：新增 200M/更大数据基座、跨数据组零样本与规模对照；不重复评分 | 深入完成 | 仅报告：Ch7 的规模、数据和评价量纲需分开，不把领域 MAE 或五月开放的权重回填 |
| [LF-ViT v1](https://arxiv.org/html/2402.00033v1) | 2024-02-02 | 先用低分辨率判是否充分，再按证据选择原图区域追加计算；2+2+2=6 | 标准完成 | 仅报告：Ch23 现有主动补观测语义不变，图像分类批量点不等 VLM 推理 |
| [ICL on Separated Input/Label Tokens v1](https://arxiv.org/html/2402.00743v1) | 2024-02-02 | 把线性回归的特征/标签分 token 后，遮罩及前两层的职责可在受限实验中拆开；2+1+3=6 | 标准完成 | 仅报告：Ch14 的因果访问与读出机制不变，不推出通用层数下界 |
| [CroissantLLM v1](https://arxiv.org/html/2402.00786v1) | 2024-02-02 | 语料配比与 tokenizer 切分同时改变双语有效预算，需分别验同侧质量；2+2+2=6 | 标准完成 | 仅报告：`MODEL-TOKENIZER` 只取相近词表规模的切分反差，没把训练混合、能力或服务延迟归给 tokenizer |
| [LLM Architectures on Frontier v1](https://arxiv.org/html/2402.00691v1) | 2024-02-02 | AMD 跨节点训练下每 GCD 配置与 DP/TP 依赖改变可扩展性；2+2+2=6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` 已以网络拓扑和参数驻留判单机／跨节点；只取通用训练系统测量，不纳科学应用 |

## 4. 证据与知识整合

### [EE-Tuning v1](https://arxiv.org/html/2402.00518v1)

#227。[§2.2、图 3](https://arxiv.org/html/2402.00518v1#S2.F3)先在各深度加独立出口，固定原主干，让各 stage 的出口用本阶段收到的 hidden 计算本地 LM loss、局部反传，不等后续 stage 传回主干梯度；仍有主干前向和跨段前向。训练 batch 16、长 2048、4 万步约 1.3B token，不是包括既有 Llama 2-Chat 预训的费用。[§3、图 5/9](https://arxiv.org/html/2402.00518v1#S3.F5)按阈值改变退出深度，以阈值 1 的完整模型 wall-clock 作分母，测试 5-shot、greedy、最大上下文 2048；部分任务更激进退出会丢质量。无同连续批／同 SLO 的服务吞吐证明；有限出口不能补完整目标的分布验证。Ch38 仅整合本训练路径消除跨 stage 反向依赖的条件，不整合推理收益。

### [Understanding the Expressive Power and Mechanisms of Transformer v1](https://arxiv.org/html/2402.00522v1)

#229。[定理 4.1](https://arxiv.org/html/2402.00522v1#S4.Thmtheorem1)在目标仅依赖若干固定历史偏移、外部函数有 Barron/Lipschitz 约束时，用无点积的单层构造将读 history 的误差和 FFN 误差分开；[定理 5.1](https://arxiv.org/html/2402.00522v1#S5.Thmtheorem1)是输入相关偏移的热身情形，加两层及宽度条件。[定理 6.1](https://arxiv.org/html/2402.00522v1#S6.Thmtheorem1)的指数尾／多项式尾比较只针对书中定义的 memory kernel 族和位置衰减，不是标准生产 Transformer 训练或 RNN/SSM 统败证明。更多 head、宽度与追踪远史需要计算/状态；不存在原文等训练预算或端到端证据。

### [Transforming and Combining Rewards v1](https://arxiv.org/html/2402.00742v1)

#319。[§§3–4](https://arxiv.org/html/2402.00742v1#S3)先按该提示的选定参考回答居中 Bradley–Terry 分数，再取 `log sigmoid(r-r_ref)`；该严格单调递增变换保留严格排序，但不保证期望奖励与 KL 权衡下的最优策略相同。[假设 1](https://arxiv.org/html/2402.00742v1#Thmassumption1)在给定同一个 prompt 和回答后要求各目标比较事件联合条件独立，才据边际 log 概率和解释合取。参考回答和偏好模型必须可复查；分值不是真实人类认可。[§5 图 4/5](https://arxiv.org/html/2402.00742v1#S5.F4)将 KL/对齐目标的工作点与外部评价模型分开，基线在更大优化偏移可能退化；不合并 PPO 与 best-of-k 的控制条件，不批准泛用防 reward hacking。额外响应、比较、评分和独立人评仍计费。Ch31 仅整合保序与策略目标的区别及合取的前提。

### [Formal-LLM v1](https://arxiv.org/html/2402.00798v1)

#344。[§4](https://arxiv.org/html/2402.00798v1#S4)把预先编码的任务/工具类型约束编成下推自动机；LLM 在允许的工具或控制动作中选，死路回溯；它只认证已编码的语法、模态链与分支，用户意图、运行时帮助和实际结果需另核。[OpenAGI 表 1](https://arxiv.org/html/2402.00798v1#S5.T1)同 GPT-4 few-shot→Formal 的合法率 76%→100%，但 Task 2 BERTScore 0.6307→0.5102。同表的任务指标不共义，不能把合法率当完成率；表 2 又含 RLTF 训练差异。约束制作、重试、工具与真实状态检查仍付费，不批准实际执行。

### [LLM Evaluation by Data Compression v1](https://arxiv.org/html/2402.00861v1)

#374。[§3–5](https://arxiv.org/html/2402.00861v1#S3)用逐 token 概率做算术编码，通过同类跨月份文本比压缩率与前后差；主汇总以 2017–22／2023 作统一分段，若干模型实际训练截止月未披露，LLaMA 2020 是估计，不能把域变化或时间相关当逐条训练成员证据。[表 5](https://arxiv.org/html/2402.00861v1#S5.T5)同 Qwen-7B、2023 Wikitext，把 2K 改为滑窗 2K 时压缩率 7.768%→7.555%，该压缩处理时间 100→401s；表 6 的 BPT 与 BPB 分母不同且模型、词表一起变，不能定 tokenizer 单因果。编解码、重复模型前向与域内分层检查都付费；对灰度裸像素字节的结果不代表多模态模型视觉质量。

### [OLMo v1](https://arxiv.org/html/2402.00838v1)

#359 New；[Ai2 官方说明](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)标当地 02-01，[v1](https://arxiv.org/abs/2402.00838v1)提交 UTC 02-01 18:28:55、官榜 02-02，精确 DOI 的 [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.00838)登记 UTC 02-02 02:25:08。只判技术报告，不把[权重仓](https://huggingface.co/api/models/allenai/OLMo-1B/commits/main)的窗前 commit 当当时已公开，也不分计同家族公告。§5 记代码、1B/7B 等已列产物与每千步 500+ 中间 checkpoint，[图 1](https://arxiv.org/html/2402.00838v1#S4.F1)显示末段 LR 衰减与 7/9 项提升同现；不是有不衰减反事实的因果测量。Table 1 的 65B 仍训练，后续版本、更多上下文和复现均不追认。开放交付仍需保存 checkpoint、语料、eval 版本与重跑成本。

### [Dolma 技术报告 v1](https://arxiv.org/html/2402.00159v1)

#82 New；[2023-08-18 首次制品公告](https://allenai.org/blog/dolma-3-trillion-tokens-open-llm-corpus-9a0ff4b8da64)已有 3T 语料和数据过滤、重复检查说明，不计制品首发。这里采用 02-02 公告所指 v1 报告的受控消融：[图 4](https://arxiv.org/html/2402.00159v1#S3.F4)在 1B 语言模型受试效用测量未辨出不同 PII 过滤策略的差；[图 5](https://arxiv.org/html/2402.00159v1#S3.F5)组合网页质量/内容/段落去重优于部分管线的语言拟合与 HellaSwag 对照。该实验不检验每项隐私保护或所有训练域；语料构建、模型消融、分布漂移和独立隐私评价各有成本。

### [Efficient Exploration for LLMs v1](https://arxiv.org/html/2402.00396v1)

#182。[§2、图 2/3](https://arxiv.org/html/2402.00396v1#S2)每题先从 Gemini Nano 生成候选，比较被动选对、Boltzmann 和带 epistemic 估计的主动选对；[图 5](https://arxiv.org/html/2402.00396v1#S5.F5)在样本经济性上 double Thompson sampling 较优。训练反馈与测胜率均有模拟比较器，后一项将候选重排结果与 Gemini Nano 单次回答比，不是固定同生成预算的真人 A/B。候选生成、估计不确定性及比较器仍计费，不把少查询写成整体便宜或人类偏好已验证。

### [Dense Reward for Free in RLHF v1](https://arxiv.org/html/2402.00782v1)

#335。[§3.1–2](https://arxiv.org/html/2402.00782v1#S3.SS1)用完成整段后奖励模型末位对生成 token 的归一化注意力分摊终局分。按 Eq.7 原终局分仍在，未折扣、覆盖全部生成 token、权重归一时，总回报比原回报多一份同一终局分；这不足以把依赖完整续写的权重视为仅由在线 prefix 决定的 Markov 势，也不扩及折扣、正则预算或真实逐 token credit。[图 5/6](https://arxiv.org/html/2402.00782v1#S5.F5)用训练 reward / KL 与 value loss 观察该策略；不能代独立质量或人评。共享 tokenizer 是前提，attention 读取、存储、禁用不支持的 fused 路径等成本不由论文名称归零。

### [EXO v1](https://arxiv.org/html/2402.00856v1)

#371。[定理 3.2/3.3](https://arxiv.org/html/2402.00856v1#S3.Thmtheorem2)在从 SFT 采样、`K→∞` 及论文定义的平滑策略/目标下，比较 EXO 的 reverse-KL 梯度与 DPO-rw 的 forward-KL 梯度，有限样本和模型不能表达同一目标时两个近似不是同一路径；不把极限称为任意有限数据的 exact optimizer。[TL;DR 表 1](https://arxiv.org/html/2402.00856v1#S4.T1)在偏好数据支路、GPT-4 judge、相对 chosen 的胜率是 55.0 vs DPO 30.5；同表另一支路读 reward model，不能跨支路称同数据同生成预算。生成 K 个候选、偏好或奖励标注与质量核验均计费。

### [Non-Exchangeable Conformal Language Generation v1](https://arxiv.org/html/2402.00707v1)

#302。[§3.1](https://arxiv.org/html/2402.00707v1#S3.SS1)取 decoder 隐状态近邻、按距离重权并重新取不符合度分位数；非交换方法的理论界留有分布变化误差，§5 明说作者任务不能计算该 gap。[表 1](https://arxiv.org/html/2402.00707v1#S4.T1)M2M100 400M 德英、100 邻居，cos 方案平均集合词表占比 0.17，nucleus 0.48，但覆盖分别 0.8371 和 0.9207，不能声称同覆盖且更小。噪声试验不等真实离域；建索引、逐 token 查询及重标定付费，集合覆盖不认证答案正确。

### [Unlearnable Algorithms for In-context Learning v1](https://arxiv.org/html/2402.00751v1)

#324。[§3–4](https://arxiv.org/html/2402.00751v1#S3)处理固定基座后的示例适配，让删改影响进入 prompt 或重抽 exemplar 而非重训 base；exact 指删样后相对于从未用它的该适配算法，随机时比较分布，不代表基座抹除或历史输出撤回。[§5 表 2](https://arxiv.org/html/2402.00751v1#S5.T2)以 1-SISA FLOP 为成本锚，WinoWhy 的 2-shot、4-shot 和 4-SISA 可承受约 2.5k、1.2k、1.4k 次推理/次删改，说明每次删得便宜不等生命周期更便宜。模型、任务/性能和 FLOP 估计有限，实际缓存、日志删除与服务预算另测。

### [Learning Planning-based Reasoning by Trajectories v1](https://arxiv.org/html/2402.00658v1)

#275。[§4](https://arxiv.org/html/2402.00658v1#S4)先收轨迹与中间状态，在离线生成/评价后构成过程偏好对，再训练 DPO；不把额外搜索和打分算成免费，也不以最终正确给每个思考步骤签字。[表 3](https://arxiv.org/html/2402.00658v1#S6.T3)同 LogiQA-v2，纯 DPO 54.4 test；过程对占 17.2% 为 55.5，25.8% 则 50.4；总配对数也同时变，不能隔离为最佳比例或真实真人偏好。适用限论文监督和测试人口。

### [DOTA v1](https://arxiv.org/html/2402.00235v1)

#107。[§2 Table 2](https://arxiv.org/html/2402.00235v1#S2.T2)同 117M、公开英语约 93k 小时的音频条件下，对音频前缀允许双向可见，AMI-SDM WER 从 42.8 到 35.0；同 bidirec 在 6 kbps DAC 测试条件变为 50.7。模型输出文本仍自回归，音频段内部看未来，不能当流式无前视；其他模型/数据规模和解码口径不同。声学编码、缓冲全段与解码成本不能由 WER 推迟延。

### [AnimateLCM v1](https://arxiv.org/html/2402.00769v1)

#330。[§4、图 3](https://arxiv.org/html/2402.00769v1#S4.F3)将图像一致性与运动先验学习分开，适配器逐步进入目标模型；[图 5](https://arxiv.org/html/2402.00769v1#S5.F5)是初始化和解耦消融，[图 7](https://arxiv.org/html/2402.00769v1#S6.F7)比较步数，但少步仍有质量随步数增益，不认证完整 teacher 等价。教师预训练、蒸馏、控制适配、帧分辨率与视频解码都付费。作者仓后续空间和训练代码不补进 v1。

### [PAM v1](https://arxiv.org/html/2402.00282v1)

#396 Cross；精确 [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.00282) `arxiv.content/findable` 登记 UTC 02-02 02:11:45，与当天名义界及公告一致。用音文模型在正常与失真提示上估计无参考音频质量，不替代人耳。[表 7](https://arxiv.org/html/2402.00282v1#S5.T7)VoiceMOS 句级 PCC：PAM 对 MOS-SSL 在 VCC 域内是 0.389 vs 0.891，OOD 是 0.582 vs 0.467，反序；系统级与其他音频任务要分开。[表 8](https://arxiv.org/html/2402.00282v1#S5.T8)降噪上依然低于专门 DNS-MOS 的 SRCC。换语言、噪声或 prompt 需要人评校准，完整模型与多提示评分有成本。

### [Soft Mixture of Adapters v1](https://arxiv.org/html/2402.00828v1)

#427 Cross；精确 [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.00828) `arxiv.content/findable` 登记 UTC 02-02 02:24:53，与当天名义界及公告一致。冻结 AST，Soft-MoA 的专家处理全 token 的软组合 slot，不是每 token 路由到零散专家。[表 3](https://arxiv.org/html/2402.00828v1#S3.T3)12×2 slots 为 accuracy 83.24，24×1 是 82.87：加 expert 不单调，例子也不能由 slot 乘积推出训练量及实际 latency 等价；全量权重输入混合、router、各 adapter 和输出派发都需计费。语音分类证据不移植到 LLM serving。

### [LMCor v2](https://arxiv.org/html/2305.13514v2)

#484 Replace，[v1](https://arxiv.org/html/2305.13514v1#S3)已含从多候选学习一次重写。v2 [表 4](https://arxiv.org/html/2305.13514v2#S3.T4)新增 WMT22 英德，在同 XGLM-2.9B 候选基础上，MBR 选取 BLEU 18.01、oracle 选取 21.21，LMCor 单候选重写 24.51、多候选重写 25.15；oracle 只给候选池内参考，不是可部署对照。[表 8](https://arxiv.org/html/2305.13514v2#S4.T8)新 Pegasus 摘要对照的 ROUGE-2 23.88→23.78，非每指标都胜。源输入、候选全部采样、训练及核对成本要计，指标受限不等无幻觉或同服务预算。

### [Revisiting Language Priors in VLMs v3](https://arxiv.org/html/2306.01879v3)

#492 Replace，[v2](https://arxiv.org/html/2306.01879v2#S4)已有用文本边际估计扣除语言先验。v3 [表 3](https://arxiv.org/html/2306.01879v3#S5.T3)新 ImageNet1K 行的原始生成分 18.6、固定扣除 36.2、留出校准 40.0，ITM 37.4；并非固定规则也超过 ITM。[表 4](https://arxiv.org/html/2306.01879v3#S5.T4)同评分口的组分数可增，Winoground 的 image score 未动；各跨模型工具对照不等同推理预算。边际 proxy、额外模型前向与留出校准都付费，不把仅换候选分布测成视觉能力／普适去偏。

### [InstructRetro v2](https://arxiv.org/html/2310.07713v2)

#547 Replace，[v1](https://arxiv.org/html/2310.07713v1)已有 retrieval continued pretraining 和 43B 去 encoder 工作点。v2 [附录表 5](https://arxiv.org/html/2310.07713v2#A1.T5)同 100B 继续训练下，43B GPT / 48B Retro 报 53,329 / 69,995 GPU-hour（+31%），作者将其摊到 1.2T 才成为 +2.58%；参数/执行路径也异，不能说是单纯检索开销。[附录表 8](https://arxiv.org/html/2310.07713v2#A2.T8)另改 HNSW/IVF 搜索参数：相对最慢查询配置，21ms/1.00 到 4ms/0.93，属于单次索引相对准确性，非生成正确率或服务延迟；[表 3](https://arxiv.org/html/2310.07713v2#S5.T3)另增摘要评测。训练索引建造、检索与模型输出各计费。

### [ERASER v2](https://arxiv.org/html/2311.16136v2)

#569 Replace，[v1](https://arxiv.org/html/2311.16136v1#S6.T3)已有按预测一致性决定是否等待及平均等待表。v2 [§6.2、图 5](https://arxiv.org/html/2311.16136v2#S6.F5)新增全部推理等待的累积分布，可区分很多请求立即完成与少数推迟；条件仍是 20 shards、5,000 请求、10% 删除、统一生成到达，训练/任务兼容性不能外推到突发线上。两上下文、等待队列和重跑模型更新均付费；一致条件只限指定推理，不能认证训练数据消除或通用隐私。

### [EE-LLM v2](https://arxiv.org/html/2312.04916v2)

#575 Replace，[v1](https://arxiv.org/html/2312.04916v1#S7)已经有并行训练、提前退出和 KV 补算、A100 上的主要性能。v2 只取新 [表 2](https://arxiv.org/html/2312.04916v2#S7.T2)和[表 3](https://arxiv.org/html/2312.04916v2#S7.T3)：单个 7B 例子全模型 1.42s，阈值 0.8 为 1.17s 且文本一致，阈值 0.4 为 0.89s 且内容已变；逐出口表给有限例子下置信与最终 token 比较，不是通用阈值校准。§7.2 的推理设备是 4×A100-40GB，单例不推 batch、吞吐或尾延迟。与 #227 的冻结主干、出口训练依赖改变不是同一事件。

### [α-UMi v2](https://arxiv.org/html/2401.07324v2)

#601 Replace，[v1](https://arxiv.org/html/2401.07324v1#S3)已有 planner/caller/summarizer 和离线工具轨迹。v2 新 [§4.2、表 2](https://arxiv.org/html/2401.07324v2#S4.T2)在 RapidAPI 对可执行测试集跑 ToolEval，ChatGPT judge 分开 pass 与相对 ChatGPT-ReACT win；同表 α-UMi 7B 平均 70.9/65.9，GPT-4+DFSDT 为 71.1/70.4，两者方法和预算不等价，不能报 α-UMi 全胜。附录说明离线是上一步给 GT 路径、避免服务错误传播；不能拼同分母。工具额度、调用/分支、失败及 evaluator 均计费，不证明稳健安全或真实任务完成。

### [TimesFM v2](https://arxiv.org/html/2310.10688v2)

#549 Replace，[提交史](https://arxiv.org/abs/2310.10688v2)是 UTC 01-31 19:05:49 提交的 v2，[v1](https://arxiv.org/html/2310.10688v1#S5.T6)已有不同输入/输出 patch 设计与 512 步消融。v2 的 [§5/6 与图 2–3](https://arxiv.org/html/2310.10688v2#S6.F3)换到 200M 与约 100B 时间点，用 Monash、Darts、ETT 分人口比较，新规模曲线是 Monash 的 scaled MAE，勿和旧表 NRMSE/WAPE 拼增长百分比；Darts 仅八个系列，与最佳基线接近不等广泛胜。更长输出 patch 减少自回归调用，但不等相同状态精度、短周期适用或等算力时延。只采用本窗技术版；[Google 博客](https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/)五月更新的代码/权重不回填。

### [LF-ViT v1](https://arxiv.org/html/2402.00033v1)

#21。[§3/表 2](https://arxiv.org/html/2402.00033v1#Sx5.T2)共享一个 DeiT 主干，先做粗判，低置信回原图局部并复用部分特征。单 A100、ImageNet 验证集 50,000 张、batch 1024，DeiT-S 与 m=5/阈值 0.47 同为 79.8% top-1，吞吐 2601→5271 img/s；阈值 0.76 质量 80.8% 而吞吐回落至 3686。不是单张尾时延；要计低分辨率前向、局部读出、按分支编排与训练，置信错校准或定位错误时保全图路径。AAAI 正式出版和当前代码资源不另记当日。

### [ICL on Separated Input/Label Tokens v1](https://arxiv.org/html/2402.00743v1)

#320。[§4–5](https://arxiv.org/html/2402.00743v1#S4)在合成线性回归里比较同 token 编码与 `x_i,y_i` 分两个连续 token，分开后保留因果访问的两层注意力能先聚合局部配对线索，再实现读出；[图 3](https://arxiv.org/html/2402.00743v1#S4.F3)冻结第一层 Q/K 为零仍能学习，非第一层要学习任意检索的证据。改位置编码、头数或隐藏维度不等算力，分析里的无限训练 prompt 也不等有限数据通用下界，不由合成平方误差批准任意任务架构。

### [CroissantLLM v1](https://arxiv.org/html/2402.00786v1)

#336。只取本窗 arXiv 报告，制品 model repo 的 createdAt UTC 01-09 不是发布日期；[作者公开博客](https://huggingface.co/blog/manu/croissant-llm-blog)标 02-05。[§3.2、图 2](https://arxiv.org/html/2402.00786v1#S3.F2)在相近 32k 词表下，法语互联网文本的 token/word 明显不同，clean encyclopedia 差异又更大，不能用一条比率换算全量预算。[图 4](https://arxiv.org/html/2402.00786v1#S3.F4)是规模/混合的拟合结果，非词表探针控制了语料、训练和服务负载。额外语料清洗、训练词表和分语种质量评测计费，不从 token 更短推出更强或同机器延迟。

### [LLM Architectures on Frontier v1](https://arxiv.org/html/2402.00691v1)

#293。只取 [§4 图 7/8](https://arxiv.org/html/2402.00691v1#S4.F8) 的通用 LLM 训练布局：Frontier 节点 4×MI250X（8 GCD，论文称 effective GPU），6.7B 单节点所测 ZeRO-1 为 81 TFLOPS/GCD，不能同 256 GCD 的另一容量模型比同 scale；跨到 256 后，1.7B DP 路径与带 TP 的任务通信占比不同。Table 3 中 Adam/LAMB 同时改变 batch、学习率等，不归功于某一个并行开关；内核移植、互联、I/O 和质量/时间到目标要独立核。不纳论文的材料预测应用，亦不以平台结果授权更大模型的通用架构。

## 5. 缺口与下一步

- 以下无法恢复的原件和目录均为**本窗终态保留项，不用于正面证据、Books 或无遗漏断言**。只按[明确的恢复条件](../_sources/daily-20240203/DISCOVERY.md#author-screening)重开相应项。
- **条件留项：** #14 W4A16、#240 REVEAL、#264 Cocco，以及 Google 具名 Fractal／Robust Agents 没有能证明当窗技术增量的同版本公开证据。只在得到[对应的公开版本时间或差额](../_sources/daily-20240203/DISCOVERY.md#author-screening)时重开，不入 Books；也不把早发表线索强移至本窗。
- **来源余项：** Google/Meta/DeepSeek/Moonshot/Z.ai/Seed/文心/MiniMax 的完整同期研究档未恢复；仅在拿到对应发布目录、Seed 缺失分页项或具名作者正文时恢复。混元暂停。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

核 02-02 的同期官方原榜三栏与 643 个唯一位置、代表排除及全部 28 项的必要证据和 Books 去向。只用确版证明差额：例如 TimesFM v1/v2 的评价人口和量纲不共用；EE-LLM v2 的阈值与样例不代表实际负载，OLMo 本日只纳技术报告，不重复计前窗模型发布。核 LF-ViT 的同表质量／吞吐和 Frontier 单节点 GCD 口径；均不将工作点外推成生产保证。W4A16、REVEAL 等具名早版缺口及机构档案仍按 §5 隔离。

实际顺读 Ch38 与 Ch31 插入段、各自前后完整原段和落盘差分，并对照原文。Ch38 仅在冻结主干、独立局部损失时消除跨 stage 后向依赖，保留前向和本地成本；不与 ZeroPP 通用训练排程混写。Ch31 只用严格单调变换保序，合取要求联合条件独立；不将边际奖励当作群体效用或治理义务。两处写后通过。
