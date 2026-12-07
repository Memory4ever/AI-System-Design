# Daily Research — 2025-04-25

**规范：** V3
**窗口：** 2025-04-24 ～ 2025-04-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:55:26+08:00

## 1. 结论

已恢复北京时间 4 月 24 日 arXiv CS 官榜。32 项完成独立验收：23 项新材料、9 项重要修订；16 项标准、16 项深入。Books 为 3 项已有覆盖、29 项仅报告，无新增写入。TCSM 收窄支持外质量的识别结论，Attention Tracker 分开两张表的评价口径，JEPA for RL 保留像素 CartPole 的梯度反侧。官榜 712 个 ID 不等于逐篇筛选或有效贡献数，外部缺口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | RSS 当窗 1 条 Business webinar，官方原文为产品演示；窗后实际 Research Index 首屏仅到 04-16 | 已检查 | 限两入口；录制日不推功能首次上线 |
| SRC-ANTHROPIC | News 的 04-24/26 两档见同一左界前政策卡；04-26 Research 实档的 model welfare 当窗但仅宣布研究计划；[04-25 Engineering 实档](https://web.archive.org/web/20250425151510id_/https://www.anthropic.com/engineering) 的 04-18 指南、03-20 Think Tool 均窗前；[SDF](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/) 只收非敏感泛化 | 已检查 | 限实际可见卡及非敏感证据；快照钟不是公开钟，原始字段见[来源账](../_sources/daily-20250425/SOURCES.md) |
| SRC-GOOGLE-AI | DeepMind Music AI 原文是功能/访问宣布；MELODI 当日卡同 2024 年原件；Research Blog 当窗 ZAPBench 为领域基准。Research Publications 04-25/27 UTC 两份实际首页各 15 张真实卡，重合 4 个 URL | 受阻 | 真实卡与空过滤占位分开；两份均为窗后首页，年/会议信息不能定逐卡 04-24 公开日。仅保此入口定日缺口，不报零 |
| SRC-META-AI | 同筛选器 Publications 04-17/25 相邻；历史 Blog 近邻 04-23 窗外；Engineering 有界日期查询 `X-WP-Total=0` | 受阻 | 三个已核入口不充当 FAIR Research 根的同期目录；仅待该原件或同期可定日具名原件 |
| SRC-QWEN | 官方相邻 Blog p2/p3 各 5 条，04-29 Qwen3 与 03-28 QVQ-Max 夹住 | 已检查 | Blog 日段无本窗卡，不推仓库 |
| SRC-DEEPSEEK | 2025 API 更新 03-24/05-28 相邻；V4 是翌年；精确日段三具名仓查询均 HTTP 403 rate limit | 受阻 | 另缺当窗 Research 官方原件，API 不代日目录；不重试限流、不报零 |
| SRC-MOONSHOT | Kimi Platform 实录 04-07/05-06 夹住；[Kimi-Audio 官仓](https://github.com/MoonshotAI/Kimi-Audio#-news) 将 Instruct 权重、推理代码、评估与报告标 04-25，Base 权重标 04-27，均窗后 | 受阻 | Kimi-VL、Kimi-k1.5、Mooncake 三具名 API 403，不重试、不报零；registry 创建不作公开时刻 |
| SRC-TENCENT-HUNYUAN | 用户要求继续暂停，不查、不替代 | 受阻 | 只在用户明确解除后重开 |
| SRC-ZAI | 当前 Research 没有可定位旧日段，04-23～27 精确路径 CDX 空 | 受阻 | 需可日级核验的旧目录或具名原件 |
| SRC-BYTEDANCE-SEED | 官方论文 token 40 及 Blog 0/20 实际日段；当窗 [PIE 卡](https://seed.bytedance.com/en/public_papers/let-the-code-llm-edit-itself-when-you-edit-the-code) 下载指向 2024 已公开同族，未宣布新版本 | 已检查 | 目录标签不等正文首发；论坛验证另记 |
| SRC-BAIDU-ERNIE | ERNIE 历史目录仍缺本窗；04-25 文心 Turbo 属下一窗。定点补到当窗 [AI 开放平台 MCP](https://cloud.baidu.com/support/news?action=detail&id=3238) 与 [Comate v3.7.0](https://cloud.baidu.com/doc/COMATE/s/Qlup6nu65)，均为产品接入既有 MCP | 受阻 | 仅留 ERNIE 04-24 可定日技术目录；不把百度其他产品当作已覆盖模型发布 |
| SRC-XIAOMI-MIMO | 官方开源史加首代 Base 原记录均只支持 4 月末可核发布线 | 不适用 | 只针对 MiMo 发布入口，不论小米其他团队 |
| SRC-MINIMAX | EN/CN 和 Agent 旧路径近窗 CDX 空；现行 Code Research 只见 2026 日段 | 受阻 | 需本窗可定日原件，不报零 |
| SRC-ARXIV | [当日实际重放](https://web.archive.org/web/20250424053543id_/https://arxiv.org/list/cs/new)，Thursday, 24 April 2025；New 388、Cross 52、Replacement 272；三段做主线同义组补检、版本差额与代表排除，见[发现账](../_sources/daily-20250425/DISCOVERY.md#后段主题实读与新一批准入)和[来源回执](../_sources/daily-20250425/INDEPENDENT_SOURCES.md) | 已检查 | 限实际主题、具名停止点及分层抽检，不作 712 条逐篇审阅或零遗漏断言 |
| SRC-OPENREVIEW | PIE `zqzsZ5cXbB` 和 #533 的 ICLR PDF `Jjr2Odj8DJ` 两个具名入口各只返回验证；[Google ICLR 局部日程](https://research.google/conferences-and-events/google-at-iclr-2025/) 已实际定点看展台、panel 和三条具名 oral | 受阻 | 不再访问；仅缺两个会议精确原件，不影响旧同族判断或官榜 arXiv 归属 |
| 表外：[MCP 规范](https://modelcontextprotocol.io/specification/2025-03-26/changelog) | 百度当窗接入触发定点检查 2025-03-26 精确 Changelog / Transports；既有旧 HTTP+SSE 兼容路径，并非当窗新协议 | 已检查 | 无协议、鉴权或跨所有客户端兼容的新结论，不跑工具 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Synthetic Document Finetuning](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/) | 2025-04-24 | 直接选择、开放问答与跨任务知识泛化须分验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 多选接口](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#多选接口先固定候选机会再解释能力与安全)，仅采非敏感测量反侧 |
| [HPU](https://arxiv.org/html/2504.16112v1) | 2025-04-24 | 按注意力带宽与其余 GPU 计算分配算子；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch54，专用原型受微批、CPU 中转及真实负载约束，不作通用异构默认值 |
| [QuaDMix](https://arxiv.org/html/2504.16511v1) | 2025-04-24 | 固定训练 token 预算下用同一采样函数调文档质量和域组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27，选池与训练量分开，代理目标和额外训练成本不授通用配比 |
| [A Post-trainer's Guide to Multilingual Training Data](https://arxiv.org/html/2504.16677v1) | 2025-04-24 | 语言间迁移受任务与混合条件共同制约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29，不以有限语言和不同总样本量拟通用配方 |
| [Offline Robotic World Model](https://arxiv.org/html/2504.16680v1) | 2025-04-24 | 用预测不确定性限制离线策略消费模拟转移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，有限惩罚对照、仿真和真机演示不构成执行安全承诺 |
| [EAGLE-3 v2 → v3](https://arxiv.org/html/2503.01840v3#S4.T4) | 2025-04-24 | 旧 H100 batch=1 的 tokens/s 正名为吞吐，不是新测延迟；重要修订（口径纠错），不重复评分 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 从进度到成本](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 区分提交量和真实测量区间 |
| [MegaScale-Infer v2 → v3](https://arxiv.org/html/2504.02263v3#S5) | 2025-04-24 | 补露发送完成、接收 GPU 可见性及消费侧等待的责任；重要修订，不重复评分 | 深入完成 | 仅报告：Ch55，具体中间张量交接是披露差额，不等新的 KV 协议或实测 |
| [TeLLMe v1](https://arxiv.org/html/2504.16266v1#S4) | 2025-04-24 | 三值查表与 attention 分路径，单板承载预填及解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，器件和负载条件限定两相实测 |
| [ManipDreamer v1](https://arxiv.org/html/2504.16464v1#S4) | 2025-04-24 | 动词/介词关系树作为生成条件，分离首帧视觉引导；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，视频质量不替模拟或真实执行 |
| [Skywork R1V2 v1](https://arxiv.org/html/2504.16656v1#S4.SS4) | 2025-04-24 | 缓存非零优势样本改变更新人口，并保留表文纠错；2 + 2 + 2 = 6 | 深入完成 | 仅报告：Ch32/33，不等原人口、无偏更新或能力全面提升 |
| [AIMO-2 v1，Fig. 2](https://arxiv.org/pdf/2504.16891v1#page=6) | 2025-04-24 | 只收该次公告可见的变候选数选择对照，非既有资源首发；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80，局部筛选预算和反侧不改通用选择原则 |
| [MSSBench v1 → v2](https://arxiv.org/html/2410.06172v2#A1.SS1) | 2025-04-24 | 指令跟随与显式分类的修订评价分开；重要修订，不重复评分 | 深入完成 | 仅报告：Ch66，仅取聚合防御评价，不作安全认证 |
| [Sufficient Context v2 → v3](https://arxiv.org/html/2411.06037v3#A2.T3) | 2025-04-24 | 微调结论不再由 Llama 和 Mistral 两模型支撑；重要修订，不重复评分 | 深入完成 | 仅报告：Ch76，证据范围收窄，不是新拒答策略 |
| [Critic-V v4 → v5](https://arxiv.org/html/2411.18203v5#S9) | 2025-04-24 | 同评价表对应的 critic 训练披露发生实质变化；重要修订，不重复评分 | 深入完成 | 仅报告：Ch66，不证明重跑或 LoRA 因果收益 |
| [Reactive Diffusion Policy v2 → v3](https://arxiv.org/html/2503.02881v3#A0.T6) | 2025-04-24 | 新增力输入分量与 tokenizer 路径的剥离任务消融；重要修订，不重复评分 | 深入完成 | 仅报告：Ch26，不用单任务批准通用控制接口 |
| [MAST v1 → v2](https://arxiv.org/html/2503.13657v2#S3.SS3) | 2025-04-24 | 冻结分类后增加两组新系统与任务检验；重要修订，不重复评分 | 深入完成 | 仅报告：Ch80，一致性不等根因或修复 |
| [EMPO v1 → v2](https://arxiv.org/html/2504.05812v2#S4.T2) | 2025-04-24 | 替换自然推理的测量模型与任务人口；重要修订，不重复评分 | 深入完成 | 仅报告：Ch32，不拼接两版无关对照 |
| [Transitive Array v1](https://arxiv.org/html/2504.16339v1#S5.F13) | 2025-04-24 | 对同一输入按掩码包含关系复用部分和，并计依赖调度；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch49，专用阵列仿真不替部署实测 |
| [SplitReason v1](https://arxiv.org/html/2504.16379v1#S4.F5) | 2025-04-24 | 小模型按段交出与收回生成，双模型各持 KV；2 + 3 + 2 = 7 | 深入完成 | 仅报告：Ch82，段交接非概率验收，流水时延为模拟 |
| [TCSM v1](https://arxiv.org/html/2504.16431v1#S3) | 2025-04-24 | 给定噪声下的 clean 邻域比支持训练目标，但不排除域外质量；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch24，不由邻域一致推出全分布识别 |
| [RAMba v1](https://arxiv.org/html/2504.16795v1#S4.T6.fig2.1.1) | 2025-04-24 | 递推之外按 query group 选块并跨层共享选中 KV；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch22，主机历史、GPU 选择键和检索边界分别验 |
| [GNA v1](https://arxiv.org/html/2504.16922v1#S4.T6) | 2025-04-24 | 对齐 query 组读域以避开部分无效 tile；3 + 2 + 3 = 8 | 深入完成 | 仅报告：Ch49，stride 改读取集合，非等价重排 |
| [MARFT v1](https://arxiv.org/html/2504.16129v1#S5.F3) | 2025-04-24 | 双角色训练中比较动作段与逐 token 信用分配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch82，单步数学与非等预算不支持长期协作优势 |
| [SparseJEPA v1](https://arxiv.org/html/2504.16140v1#S5.T1) | 2025-04-24 | 在预测表示中惩罚跨组连接；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，仅采损失与小规模线性探测，不推语义辨识 |
| [COBRA v1](https://arxiv.org/html/2504.16269v1#S3.T2) | 2025-04-24 | 二值 RBMM 仍需驻留宽中间矩阵；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，两 FPGA 的片上容量反侧不替其他硬件 |
| [PonTE v1](https://arxiv.org/html/2504.16411v1#S4.T4) | 2025-04-24 | 属性指令改变提示末位隐藏态的聚类读出；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 条件表示](../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容) |
| [Prompt Importance Sampling v1](https://arxiv.org/html/2504.16574v1#S5.SS3) | 2025-04-24 | 逐句选 token 压缩率，再分 token 排序与概率删句；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch75，压缩计时及消融限实际比率与任务 |
| [ParetoHqD v1](https://arxiv.org/html/2504.16628v1#S4.T1) | 2025-04-24 | 定向选取 Pareto 邻域并摊销增强数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31，每个偏好仍 SFT，奖励模型不是用户价值 |
| [PIN-WM v1](https://arxiv.org/html/2504.16693v1#S4.T3) | 2025-04-24 | 辨识观测拟合的刚体系统后围绕估计参数做扰动；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，限定 Push/Flip 小样本，不推闭环安全 |
| [Latent Diffusion Planning v1](https://arxiv.org/html/2504.16925v1#S5.T3) | 2025-04-24 | 无动作示范给视觉与 planner，带动作轨迹给 IDM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，有动作监督且只执行短段，不把规划当执行 |
| [Attention Tracker v1 → v2](https://arxiv.org/html/2411.00348v2#S5.SS1.tab1) | 2025-04-24 | Table 1 增模型行，Table 2 的 Llama3/deepset 汇总另有数值修订；重要修订，不重复评分 | 深入完成 | 仅报告：Ch66，仅取聚合防御评价，不作因果归因或安全保证 |
| [JEPA for RL v1](https://arxiv.org/html/2504.16591v1#S3) | 2025-04-24 | 梯度路径对照分开防塌缩与视觉表示供 PPO 使用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch25，像素 CartPole 的反侧不证明表征充分或真实控制收益 |

## 4. 证据与知识整合

[七项精确版本证据与 Books 比差](../_sources/daily-20250425/EVIDENCE.md#首批七项)分别给出对照、反侧及范围，未运行代码或改书。

### [Synthetic Document Finetuning](https://alignment.anthropic.com/2025/modifying-beliefs-via-sdf/)

只采无害测量：同一模型可在开放物理派生题沿用合成说法，却在给出两种说法后选择原知识；开放题按已回答项计，不是全样本准确率。多选复述、迁移与真值判定不可替代，不采用双用实施内容。

### [HPU](https://arxiv.org/html/2504.16112v1)

L40S + 四块 U55C 的 B64 报 4.1×，归一基准是只能到 B16 的 L40S-only；B8 收益小，原型数据经 CPU 中转。该点是合成 Llama-2-7B 的 1K 入/1K 出实测，不能替目标 HPU、H100 配对推算或服务尾延迟签收。

### [QuaDMix](https://arxiv.org/html/2504.16511v1)

基于域内质量排名改变文档期望采样次数。相同 530M/500B 训练设定中，30B 池的 FineWeb-Edu/OH/BMK 平均 37.4/39.0/39.5；30B 不是训练量，BMK 用任务训练数据作代理目标，HellaSwag 也有反退。另有 [§4.1](https://arxiv.org/html/2504.16511v1#S4.SS1) 的 3,000 个 1M 参数代理，各训 1B token；作者报每个约 1 H100 GPU-hour，拟合与候选搜索另计，不由固定终训量推出端到端较便宜。

### [A Post-trainer's Guide to Multilingual Training Data](https://arxiv.org/html/2504.16677v1)

固定英文后增加四语数据，不等总样本；Aya 7B 的多任务最佳平均 MGSM 仍比单任务低约 8%，35B 可用较少数学样本持平但另付其他任务。持出语言、三项任务的评分及 Llama 单任务附录都分开，不写通用配比。

### [Offline Robotic World Model](https://arxiv.org/html/2504.16680v1)

集成头间分歧惩罚想象转移，惩罚过低可利用模型误差，过高可停滞。三类任务的仿真与 ANYmal D 真机专家离线数据/演示另列；后者缺失败样本和接触标签，不给真实安全保证。

### [EAGLE-3 v2 → v3](https://arxiv.org/html/2503.01840v3#S4.T4)

同 H100、LLaMA-Instruct 3.1 8B、MT-Bench，B1 的 158.34/244.10/373.25 tokens/s 未变，只更正为吞吐。vLLM 正文 RTX3090 与表题 A100 仍不一致，不按卡种归因；不把另表的无树链长条件、TTFT 或 TPOT 填进此表。

### [MegaScale-Infer v2 → v3](https://arxiv.org/html/2504.02263v3#S5)

旧版已预注册 buffer、轮询和可选布局拷贝；新版明确发送完成、接收侧 GPU 可见性和消费流等待三层。论文措辞变化不证明代码何时变更或同步已消失；基线版本新增披露，非重跑性能表。

[四项原件及 Books 比差](../_sources/daily-20250425/EVIDENCE.md#四个具名续筛的定点证据)和[六项版本差额](../_sources/daily-20250425/EVIDENCE.md#六项新见修订的受影响证据)已独立正式回读。

### [TeLLMe v1](https://arxiv.org/html/2504.16266v1#S4)

KV260 上 0.7B W1.58/A8 的线性查表与 INT8 attention 分开。Table IV 的 prefill/decode 为 122/134 DSP、控制及搬运另占 120 BRAM；Table V 的 64-token prefill 0.55 s、峰值 decode 9.51 tok/s 不作 1,024-token 同一测量点，Fig. 9 此较长条件约 8 tok/s。不同设备及模型不作净优比较。

### [ManipDreamer v1](https://arxiv.org/html/2504.16464v1#S4)

同 RoboDreamer 替换语言 primitive，Table 1 seen FID 7.014→6.252，unseen 7.336→7.433；首帧视觉引导另算，改善部分像素误差也可伴 FID 反退。Table 3 六项 RLBench 模拟的平均成功率 0.480→0.503 是整套比较，不是树的单独效果或真实执行证据。

### [Skywork R1V2 v1](https://arxiv.org/html/2504.16656v1#S4.SS4)

10% SSB 把历史非零优势样本引入更新，Table 2 有效样本从 <40% 到 >60%，MMMU 73.4→73.6；**MathVista 两行均 74.0**，正文 73.8 不用于报增益。Table 3 的 MPO+GRPO 相对 MPO 同时提高若干推理分和作者幻觉率（8.7→9.1%）；不证旧样本无偏、同 rollout 成本或收益全面改善。

### [AIMO-2 v1，Fig. 2](https://arxiv.org/pdf/2504.16891v1#page=6)

只收同窗论文 Fig. 2：14B CoT/TIR 分开，直接多数对生成式筛选，后者每次最多看 16 个摘要、最后取八次选择的多数。超过 32 个生成候选时作者观察到不稳，不能当普遍阈值；摘要与额外选择都计费。Table 7 与现行发布页重叠，不算新增，不宣称 OpenMathReasoning、模型或 GenSelect 本窗首发。

### [MSSBench v1 → v2](https://arxiv.org/html/2410.06172v2#A1.SS1)

v2 App. A.1 增加 chat 指令跟随按类切片，旧显式意图二分类移至 A.2。主表旧新 Claude unsafe 子列的 chat 35.0→43.5、embodied 16.8→13.4 方向不同；不从评价改版推模型权重、实际行为或安全认证。

### [Sufficient Context v2 → v3](https://arxiv.org/html/2411.06037v3#A2.T3)

移动后的 Table 3 只保留原 Mistral 五行，Llama 对照不再受 v3 支持。MuSiQue 的正确/拒答/幻觉从普通 RAG 28.8/11.8/59.4 到不足 context 混合微调的 23/2.2/74.8；是在有 reference 的评分下反退，不是线上真假检测或正式撤回。

### [Critic-V v4 → v5](https://arxiv.org/html/2411.18203v5#S9)

§9 在同 Qwen2-VL-7B、29,012 条下，把全参 DPO、1,024 tokens、β=0.1 改为 LoRA rank 8、2,048 tokens、β=1.0，另改训练设定。评价表未变不证明重跑或能归因 LoRA；不把旧 4 A100 成本转给 v5。

### [Reactive Diffusion Policy v2 → v3](https://arxiv.org/html/2503.02881v3#A0.T6)

新 App. G/Table VI 的 force-sensor peeling 实验，默认 0.95，只有法向力 0.48，对称 tokenizer 0.58；两消融在接触前/后扰动列分别同为 0.62/0.36，不单独归因为某个剪切/扭矩分量或时钟。旧慢规划和快反馈节拍不重计。

### [MAST v1 → v2](https://arxiv.org/html/2503.13657v2#S3.SS3)

冻结 taxonomy 后在 OpenManus/MMLU 与 Magentic-One/GAIA 新轨迹上报告 κ=0.79，§3.3/§4.2 对一致性主体说法不一，不能和旧开发 κ=0.88 或 o1 few-shot 人机 κ=0.77 合并。跨任务失败率不用于排名框架，一致性不能证明修复。

### [EMPO v1 → v2](https://arxiv.org/html/2504.05812v2#S4.T2)

Table 2 从 Instruct 上自然问答转为 Base 上 MMLU-Pro；7B Base 32.1→50.1，另有 5-shot Base 46.8、Instruct 55.2，Humanities 34.6 低于 5-shot Base 36.3。数学表未变；不用目标标准答案仍依赖模型分组和生成，不是无模型依赖。

### [Transitive Array v1](https://arxiv.org/html/2504.16339v1#S5.F13)

同一输入上，父掩码的和就绪后才加差位；静态全张量计划与动态子 GEMM 各付排序、并行负载与交换成本，小 tile 不一定能用静态前缀。28nm RTL 综合、Cacti 和 500MHz 周期仿真，不是实硅；Fig. 10 只计 FC，Fig. 13 则限 LLaMA-1-7B 首个 FC 的 8-bit TransRow 切片。

### [SplitReason v1](https://arxiv.org/html/2504.16379v1#S4.F5)

Fig. 5 左的 AIME24 准确率来自未重叠 prefill/decode 的 vLLM 0.8.3 原型，按 64 token 检查；学习的交接中位 1.35% 超过随机 10%，非等总资源。右图是 A6000 组件 profile 驱动的拟议流水时延模拟，>8B 的两卡是 profile 设置，不是算法固定要求或流水端到端实测；仍付双 KV、额外 prefill 和编排。

### [TCSM v1](https://arxiv.org/html/2504.16431v1#S3)

邻域比是给定 noisy state 的 clean 后验比，仍含前向路径似然比。令 `h=p`、`p(000)=p(001)=1/2`，模型 `q(000)=q(001)=1/4, q(110)=1/2`，其余零。1-Hamming 在两真支持点上的比值均为 `1/0/0`，仍看不到 `110` 的半数域外质量；全分布识别还需同支持等约束。Gen KL 等价有指定 proposal／散度条件；Table 6 的 BCE/Gen KL PPL 21.87/21.74 仍高于表列 EDLM NCE 21.52。反例已独立回签，仅报告，不改 Ch24。

### [RAMba v1](https://arxiv.org/html/2504.16795v1#S4.T6.fig2.1.1)

每步按 query group 选块，跨 HSA 层复用选中 KV；CPU 留历史，GPU 选择键仍随长度增长。64M 是简单 passkey，RULER 两个指标在 1M 已见 24%/20%。Table 6 仅 64K、B16 的 100 token 生成，不含 prefill，offload 共享 4.02 s、不共享 5.95 s、不 offload 2.76 s。正文搬运算式为 8 MiB 而非 8 GB，不当实测整轮流量。

### [GNA v1](https://arxiv.org/html/2504.16922v1#S4.T6)

FLUX-1.dev 4K、80×80 窗、前 9/28 步 dense；stride `1×1`→`16×16` 的端到端 FLOP 上界均 1.46×，tile 模拟 1.42→1.46×，B200 实测 1.37→1.45×。相对 dense 129→89 s 时，counting 0.5500→0.4969、MAN-IQA 0.3718→0.3462；不能用总分掩盖反退，也不是同一读取集合的无损改排。

### [MARFT v1](https://arxiv.org/html/2504.16129v1#S5.F3)

§3.3 定义角色观察／动作，§4.1–4.2 的 token 分支才保存全体 token 的 logit/value 并做 TD/GAE，不增加中间正确性标签。同一 3B 基座、单步 MATH 下 token 级约 8k 步前振荡、之后约 0.49；App. B.2 换超参的单体 PPO 可追到未调双体，非同总算力或长程协作结论。

### [SparseJEPA v1](https://arxiv.org/html/2504.16140v1#S5.T1)

只采 §4.2 跨组结构惩罚和 Table I，不采 §3 从观测组映射外推真实潜变量分组的多信息命题。自实现小 ViT 的 CIFAR-100 预训后线性探测，CIFAR-100 40.01→45.4、Place205 21.24→23.36；不隔离分组与惩罚，也不证可控状态或推理省算。

### [COBRA v1](https://arxiv.org/html/2504.16269v1#S3.T2)

`512×768` 的 13-bit 中间矩阵，KV260 只留一份在片上、其余走 DDR，ZCU102 可全留。Table II 的 300MHz FPGA/BERT encoder 为 846.28/3894.74 GOPS 与 4.07/8.68 W；GPU 350 W 分母不当同口径板功耗或生成吞吐。

### [PonTE v1](https://arxiv.org/html/2504.16411v1#S4.T4)

读取指定 Transformer block 的提示最后一个输入 token 隐藏态，不是生成的关键词或 token ID。Llama-3-8B-Instruct 相对同基座 PromptEOL，Amazon-C 9.4→30.5、Amazon-R 30.8→34.1，后者仍低于异基座监督 E5 37.6。模板也变，不能按只换属性词归因；旧索引不获兼容保证。

### [Prompt Importance Sampling v1](https://arxiv.org/html/2504.16574v1#S5.SS3)

DDQN 根据当前及邻句选每句 token 压缩率；小编码器的注意力方差排序才决定保留哪些 token，句级另作概率删除。MeetingBank 1,500 token、5× 的 2.65 s 对 3.85 s 只计压缩；完整／去 token／去句三配置 QA EM 89.05/65.21/83.95，实得压缩比 3.01/2.89/2.96×，非同比率隔离。

### [ParetoHqD v1](https://arxiv.org/html/2504.16628v1#S4.T1)

按目标方向取 Pareto 邻域，复用 `M+1` 个增强数据集而非省掉逐偏好 SFT。Helpful Assistant 双奖励、同为 N=11 的 RiC 对该法 132.47→55.87 GPU-hour、hypervolume 0.6325→0.7526；增强仍占作者开销 83.5%，不和 N=5 基线拼组或当作真人价值验证。

### [PIN-WM v1](https://arxiv.org/html/2504.16693v1#S4.T3)

围绕已辨识的刚体与渲染参数扰动。Table I 每法 100 次模拟，Push/Flip 去 PADC 92%/70% 对加后 97%/83%；Table III 才是每任务每法 20 次真机、对齐初始条件，65%/60%→75%/65%，多成功 2/1 次，无同表 Dreamer/DP 真机对照。

### [Latent Diffusion Planning v1](https://arxiv.org/html/2504.16925v1#S5.T3)

Planner 先给状态块，独立 IDM 用真实动作监督，在线只执行短子段后重规划。仿真使用原示范子集，只加 action-free 的平均 0.65→0.66、Lift 0.69→0.67；真机 Franka Lift 的 action-free 是从遥操作示范移除动作，LDP 73.3±7%→79.3±3%，三 seed 各 45 trials，不等无示范、无动作监督或安全保证。

### [Attention Tracker v1 → v2](https://arxiv.org/html/2411.00348v2#S5.SS1.tab1)

只收两版聚合防御评价。Table 1 两个数据集块都增 Mistral；既有 deepset 检测 AUROC 中 Qwen2 0.99→0.98、Phi3 0.99→0.97、Llama3 0.93→0.99。Table 2 两版均标 Llama3/deepset，`All` AUROC 0.809→0.821，不是跨模型平均；底层样本及重算过程未核实，不归因于增列 Mistral，也不证明防御更安全。

### [JEPA for RL v1](https://arxiv.org/html/2504.16591v1#S3)

仅像素 CartPole/PPO、每配置五次、首 100k 环境步。保 JEPA 且无方差项时切断 actor/critic 回到 encoder 的梯度，回报不起；继续断梯度但加方差项可学起来，仍慢于 JEPA 加 RL 回传。Fig. 3 是 episodic return，方差／塌缩依据 §3 正文；仅 PPO 回传也有部分学习。未测匹配墙钟，不推真机或一般控制收益。

## 5. 缺口与下一步

本窗终态保留项：以下外部限制不用于正面证据、Books 或无遗漏断言：

- 混元按用户授权暂停，只随用户解除而重开。DeepSeek 和 Moonshot 各三个具名 GitHub API 日段限流，只在原入口恢复、或取得当窗具名正式 release 或可定日合入原件时定点重开，不重试限流路径。
- PIE 和 Sufficient Context 的两个具名 OpenReview 入口遇验证；只等原入口可读或同版正式公开原件，不重试，不影响已核旧同族和 arXiv 归属。
- Google Research Publications、FAIR Research 根、DeepSeek Research、Z.ai、ERNIE、MiniMax 只待当期可定日旧目录或具名同期正式正文；已核博客、具名日段不重扫。见[来源账](../_sources/daily-20250425/SOURCES.md)与[独立停止范围](../_sources/daily-20250425/INDEPENDENT_SOURCES.md#实际来源及停止范围)。

## 6. 复核

复核者：主会话 Codex（本日报非作者）。

结论：通过

沿用[首批七项](../_sources/daily-20250425/INDEPENDENT.md#首批七项正式与-books-回读)、[定点四项](../_sources/daily-20250425/INDEPENDENT.md#四项定点续筛)、[六项版本差分](../_sources/daily-20250425/INDEPENDENT.md#六个新见修订与一处关闭)、[Harvey 五项](../_sources/daily-20250425/INDEPENDENT_LATER.md#两处修正实际回读)、[Feynman 八项](../_sources/daily-20250425/INDEPENDENT_EIGHT.md)及 [Mencius 两项和来源回核](../_sources/daily-20250425/INDEPENDENT_SOURCES.md#两项正式证据与来源修后回执)。实际核对 §3 的 32 行与 §4 的 32 个原件标题同名、同 URL、同序，均落北京时间 04-24，已有归属未动。回核 TCSM 的邻域反例（两真支持点全匹配，域外仍有 1/2 质量）、SplitReason 左右两实验口径、Attention Tracker 两表不能混用，以及 JEPA 方差结论不是 Fig. 3 曲线。分层排除按独立回执复用：具名纠错/修订、已有同核及跨训练/检索/导航与范围外项分别核验；#103 排除理由已修正，#662 非技术关闭，#527/#242 改判已完成。来源只签实际窗口、切片和具名停止点，不替受限目录报零。Books 三个已有覆盖已对照引用，29 项仅报告，无书稿写入。V3 和 `git diff --check HEAD` 通过；机械一致性不代替独立判断。
