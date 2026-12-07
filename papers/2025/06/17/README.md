# Daily Research — 2025-06-17

**规范：** V3
**窗口：** 2025-06-16 ～ 2025-06-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T12:51:27+08:00

## 1. 结论

本窗最值得保留的是两种把旧成本拆开的设计。MiniMax-M1 把限制策略更新的裁剪改成裁剪并停止求导的采样权重，改变越界 token 是否继续参与更新；作者给的是相近 AIME 成绩所需步数，不是训练墙钟减半。SwiftSpec 让草稿端在正式验证时继续扩树，等已验证路径回来才提交并回收不相容的状态；结果限于单机低延迟解码台架。

本窗 31 个独立材料家族已完成审阅和独立复核，其中 3 个深入、28 个标准。相邻机制的对照提供三条实用提醒：KV 压缩的维度轴、token 合并轴和部署前的训练分布不能互换；训练期共享前缀分叉能重用终局 verdict，但不是可无偏计数的独立样本；代理质量、引用支持和防御检测阈值必须分别验。4 项核心判断已有 Books 覆盖，27 项仅保留在日报，无书稿改动。1,033 条 DOI 登记仅是主题发现入口，不是当天有效论文或审阅总量。

## 2. 来源覆盖

可复查查询、日期字段、筛选与续跑位置见[来源记录](../_sources/daily-20250617/RESEARCH_20261123.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [研究入口](https://openai.com/research/)及研究索引、6 月 16 日近邻检索；[产品日志](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)的企业模型选择扩容不是机制贡献。 | 已检查 | 历史首页未直接覆盖本窗，结论不超出披露与主题查询。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及 6 月 16 日近邻的模型/代理研究检索；[SHADE 作者公告](https://www.anthropic.com/research/shade-arena-sabotage-monitoring)只采用防御检测结果。 | 已检查 | 不扩搜任务攻击细节，不用窗后 arXiv 版本替换本窗公告。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)与[Google Research](https://research.google/pubs/)；06-15～17 近邻查基础模型、多模态、推理和 Agent；[Gemini 2.5 正式扩展](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-model-family-expands/)06-17。 | 已检查 | 未恢复逐日历史目录，只以两主站主题结果与具名原件为准。 |
| SRC-META-AI | [研究入口](https://ai.meta.com/research/)与[博客第四页](https://ai.meta.com/blog/?page=4)覆盖 6 月中旬；V-JEPA 2 6 月 11 日、Llama Startup cohort 6 月 17 日不入本窗。 | 已检查 | 无。 |
| SRC-QWEN | [官网历史第 2 页](https://qwenlm.github.io/page/2/)，06-05 Qwen3 Embedding 至 06-26/27 后续发布；结合 06-15～17 作者域主题查询未见当日新披露。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [Research & News](https://deepseek.com/en/news/)、[模型与技术报告](https://deepseek.com/en/transparency/)，同一主题近邻查询止于 [R1-0528](https://api-docs.deepseek.com/news/news250528/)和 [V3.1](https://api-docs.deepseek.com/news/news250821/)前后界；本窗未见相关新原件。 | 已检查 | 不全扫既有仓普通提交。 |
| SRC-MOONSHOT | [Kimi 平台博客](https://platform.kimi.com/blog)中 05-06～07-11 间的目录、[作者技术页](https://moonshotai.github.io/Kimi-Dev/)、精确 GitHub 源码和 HF 互动。 | 受阻 | 只缺 Kimi-Dev 页的历史成功上线记录；页面构建与晚于窗口的 HF 互动不能确定首次可见日在窗口内还是外。 |
| SRC-TENCENT-HUNYUAN | 按恢复停查边界，源及替代入口均未访问。 | 受阻 | 本日不恢复，不把未查作零命中或覆盖通过。 |
| SRC-ZAI | 首查[官方 Research](https://www.zhipuai.cn/zh/research)，补[官方发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4)及[GLM-4.5](https://z.ai/blog/glm-4.5)近邻；未见当日有机制披露的具名结果。 | 受阻 | 核到的较新版本入口未覆盖 2025 年 6 月历史原目录；无足以恢复该日完整切片的官方备份，不作零命中判断。 |
| SRC-BYTEDANCE-SEED | [研究与博客](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)，06-11 Seedance 技报与 06-25 Seed1.6 技术说明在窗外；SwiftSpec 是本窗 Seed 研究，与 arXiv 去重。 | 已检查 | 只查实际时间窗口、主题和具名原件。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)与[作者仓](https://github.com/PaddlePaddle/ERNIE)，架构与 MoE 近邻定位 [ERNIE 4.5 开源公告](https://ernie.baidu.com/research/posts/ernie4.5/)为 06-30。 | 已检查 | 无本窗具名机制原件。 |
| SRC-XIAOMI-MIMO | [小米 MiMo](https://mimo.xiaomi.com/)与[官方组织](https://github.com/XiaomiMiMo)检索训练、推理与 VLM；MiMo-VL 原发布与技术报告日期都在窗外。 | 已检查 | 无。 |
| SRC-MINIMAX | [中](https://www.minimax.cn/blog)、[英文博客](https://www.minimax.io/blog)及 [Agent 博客](https://agent.minimax.io/docs/techblog)；[中](https://www.minimax.cn/news/minimaxm1)、[英](https://www.minimax.io/news/minimaxm1)公告同一 M1，作者提交给出技术正文。 | 已检查 | 本窗只定公开披露事件；6 月 15 日权重文件可见性仍是前一日报的保留项。 |
| SRC-ARXIV | 12 分类月表 ID 线索区间补检，按训练/推理/多模态/Agent 主题归并；[DataCite 两页登记](../_sources/daily-20250617/RESEARCH_20261123.md#arxiv主题检索与日期证据)定点复算 exact-v1。 | 受阻 | 具名较早提交的公告包络跨日，9 条保留；FIMA-Q 不以本窗索引建立首次公开。无法证明旧修订或全站无遗漏。 |
| SRC-OPENREVIEW | 仅核 RandomWorld 的[后来会议稿](https://openreview.net/pdf?id=5fvhciAyVu)与 Data Remixing 的[同名记录](https://openreview.net/forum?id=hDH3KfZSsF)两条具名线索。 | 已检查 | 后稿不证明本窗首次公开；同名记录的公开时点未核定，补检不支持更早日期。用户指定的另一具名原件保持停查，未访问或换源。 |
| 表外：[CVF](https://cvpr.thecvf.com/Conferences/2025/AcceptedPapers) | FIMA-Q 触发同家族早公开核查，只看其正式论文及同名会程。 | 已检查 | 没有证据把本窗 arXiv 入口当机制首发；CVF 全文开放的精确首日未单证。 |
| 表外：[Scale Labs](https://labs.scale.com/papers/agent_rlvr) | 仅核 Agent-RLVR 同家族，在 06-13 作者页面已见与本窗 v1 同核心机制与结果。 | 已检查 | 非例行新机构扫描。 |
| 补检：[HF 当日纸单](https://huggingface.co/papers/date/2025-06-16) | 日期收录只作具名发现入口；Diffusion Duality、AbstentionBench 已由原件判到更早公开日。 | 已检查 | 不以收录日定首公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MiniMax-M1](https://www.minimax.cn/news/minimaxm1) | 2025-06-16 | 变 PPO 式 token 更新截平为裁剪 detached IS weight，改变复用 rollout 的梯度路径；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#dapo-之后各分支继续修改不同约束) |
| [SwiftSpec](https://arxiv.org/html/2506.11309v1) | 2025-06-16 | 分设备异步扩展、验证与恢复草稿树，以额外候选换更短的低并发解码间隙；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前) |
| [TreeRL](https://arxiv.org/html/2506.11902v1) | 2025-06-16 | 同策略分叉叶 verdict 沿树变成父/根双基线的局部信用，避免另训 PRM；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#sequence-reward-怎样作用到-tokens) |
| [Feedback Friction](https://arxiv.org/html/2506.11930v1) | 2025-06-16 | 把给反馈和消费反馈分开评估，仍出现修复平台期；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件实验保留为循环分责证据，不推通用修复上界 |
| [FourierAttention](https://arxiv.org/html/2506.11886v1) | 2025-06-16 | 在 head 内选择一部分维度做时序谱近似，而不是整 token 统一裁剪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小范围质量对照，内核与运行成本未闭 |
| [SHADE-Arena：防御检测](https://www.anthropic.com/research/shade-arena-sabotage-monitoring) | 2025-06-16 | transcript 审查在较高召回点付出显著误报，提示上线阈值须按本地人审容量校准；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#cot-monitor-是-policy-bound-sensor不是-authority) |
| [Chelsea：KV cache clustering](https://arxiv.org/html/2506.11418v1) | 2025-06-16 | 分块匹配相似 key 后合并 KV，而不是逐 token 丢弃历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合并质量依赖当前模型、历史冗余和准入配置 |
| [Lag-Relative Sparse Attention](https://arxiv.org/html/2506.11498v1) | 2025-06-16 | 将 LagKV 近似引入后训练，直接比较训练与压缩部署分布是否匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成时序与 1.5B 单配置不足改写一般稀疏机制 |
| [Long-Short Alignment](https://arxiv.org/html/2506.11769v1) | 2025-06-16 | 在不同输入长度读取同一目标位置时约束预测差，提供位置编码之外的训练信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：正则只在有限长度任务与位置适配下测试 |
| [Mixed-Precision Matrix Multiplication](https://arxiv.org/html/2506.11728v1) | 2025-06-16 | 把 axpy 导向的旧向量微核改为适配整数 dot-product 或矩阵引擎的数据布局；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留多类 ISA 的 microkernel 证据，不写成硬件或模型普遍对比 |
| [TruncQuant](https://arxiv.org/html/2506.11431v1) | 2025-06-16 | 训练按部署时真正的位移截断模拟各档权重，不拿各档独立四舍五入充当同一运算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：边缘视觉档位的局部证据 |
| [Curriculum-Guided Layer Scaling](https://arxiv.org/html/2506.11389v1) | 2025-06-16 | 把预训练语料难度与逐阶段叠加网络层耦合后进行计算量匹配对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务准确率与困惑度不一致，不替代随机混合和完整深度基线 |
| [Beyond Random Sampling](https://arxiv.org/html/2506.11300v1) | 2025-06-16 | 拆开顺序、pacing 与交织，显示早期课程优势未必保持到末端；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据顺序与训练时钟的受限对照 |
| [LearnAlign](https://arxiv.org/html/2506.11480v1) | 2025-06-16 | 在 gradient alignment 选 RL 题时引入成功率 learnability 修正长度偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对数学 verifier 和暖启分布的局部筛选证据 |
| [ReVeal](https://arxiv.org/html/2506.11442v1) | 2025-06-16 | 用交替生成和验证回合的密奖励，显式区分自测是否合格与候选代码是否变好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练 gold 过滤与部署自测不等价，现有结论不批准自动评审 |
| [AbsenceBench](https://arxiv.org/html/2506.11440v1) | 2025-06-16 | 从找得到已有证据转成精确列出缺失片段，用 micro F1 惩罚把正常内容误列为缺失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：用数据说明检索召回不能替代缺口验收 |
| [VFaith](https://arxiv.org/html/2506.11571v1) | 2025-06-16 | 固定问题并编辑应导致答案改变的视觉线索，显式测模型是否继续复述旧答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编辑对比能诊断不一致，不证明过程忠实 |
| [DeepResearch Bench](https://arxiv.org/html/2506.11763v1) | 2025-06-16 | 把生成报告质量与去重后 statement–URL 支持分开，避免引用越多就越可信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拆指标的案例证据，不采用产品总排名或裁决合同 |
| [LiveCodeBench Pro](https://arxiv.org/html/2506.11928v1) | 2025-06-16 | 以竞赛难度和失败类型分层，将算法洞察与编码实现/工具辅助分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：阈值与模型身份绑定赛事题集，拒绝通用人机排名 |
| [COPE：规划与求解交替](https://arxiv.org/html/2506.11578v1) | 2025-06-16 | 升级昂贵模型前用小/大模型互换 planner 与 reasoner，检验只购买计划是否够用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限调用预算下的一个角色分配策略 |
| [Gondola](https://arxiv.org/html/2506.11261v1) | 2025-06-16 | 将操纵计划的对象和落点输出成与文字交织的多视角 mask，由控制层执行而非让文本直接等于动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采用计划/执行接口与反例，不迁移实体安全保证 |
| [DaMO](https://arxiv.org/html/2506.11558v1) | 2025-06-16 | 在视觉/音频各自建模后做分层时序对齐，再以分阶段目标验具体时刻定位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受支持的是时序定位，不是通用更好或低推理成本 |
| [SymMPO](https://arxiv.org/html/2506.11712v1) | 2025-06-16 | 将对比图的正负响应施成对称成对偏好，额外报告偏好边际一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖该视觉偏好制备及局部评测 |
| [MoAI：图像与几何联合生成](https://arxiv.org/html/2506.11924v1) | 2025-06-16 | 让同一生成位置上的图像分支注意力成为几何补全条件，检验跨模态配准；2 + 2 + 2 = 6 | 标准完成 | 仅报告：在对应重建/外推协议保留证据，不设 World Model 新节点 |
| [Multimodal Data Remixing](https://arxiv.org/html/2506.11550v1) | 2025-06-16 | 从仅调模态损失转为按模态预测差选择样本并按 batch 重混，针对梯度干扰；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型上的训练 batch 干预证据 |
| [视觉到语言特征空间的 SAE 探针](https://arxiv.org/html/2506.11976v1) | 2025-06-16 | 冻结两端仅训练线性投影，复用语言端既有 SAE 测跨模态映射何时可读；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针范围限冻结小模型的受控映射 |
| [Diffusion Stochasticity：KL 分析](https://arxiv.org/html/2506.11378v1) | 2025-06-16 | 分离不精确 prior 与 score 误差，指出加随机性同时可能校正前者并放大后者；2 + 1 + 3 = 6 | 标准完成 | 仅报告：条件化理论反证，不改实际采样统一默认项 |
| [D-MoLE](https://arxiv.org/html/2506.11672v1) | 2025-06-16 | 在有参数上限的持续多模态微调中独立调 layer expert 位置与模态更新占比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：持续学习任务序列和预算受限 |
| [GPLQ：先激活再权重](https://arxiv.org/html/2506.11784v1) | 2025-06-16 | 将全模型联合低比特 QAT 拆成激活专用的短 QAT 与权重 PTQ，保留特征迁移对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅 ViT 路径，不外推到语言 Transformer |
| [EasyARC](https://arxiv.org/html/2506.11595v1) | 2025-06-16 | 用可生成的网格变换和精确目标，把视觉提取与按规则再次操作分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限诊断，不接受对通用视觉推理的单一裁断 |
| [RAG+：知识与用法示例双检索](https://arxiv.org/html/2506.11555v1) | 2025-06-16 | 将相同任务的事实证据与对应应用示例绑定，而不是只额外加通用 few-shot；2 + 1 + 2 = 5 | 标准完成 | 仅报告：案例辅助的条件证据，不迁入医疗应用或保证 |

## 4. 证据与知识整合

### [MiniMax-M1](https://www.minimax.cn/news/minimaxm1)

读 6 月 16 日 [作者 PDF](https://huggingface.co/MiniMaxAI/MiniMax-M1-80k/resolve/6da552b5842f6a88fa98b109140d0e4859133640/MiniMax_M1_tech_report.pdf) §3.1 Eqs.3–7/Fig.2。CISPO 用旧策略采回样本，计算逐 token 新旧概率比，将裁剪后的比值作为**停止梯度**的权重乘 group-relative advantage 和当前 log-probability；不同于 PPO/GRPO 在外推方向把 surrogate 截平。权重有限并不认证无偏重要性估计、参数信赖域或任意 policy lag 稳定；作者实验只调上界，并沿用动态采样及长度惩罚。Qwen2.5-32B-base zero-RL、相同来源的数学数据、AIME 2024，CISPO 达到与 DAPO 相近的曲线点约需一半训练步；未披露足以各方法等算力、等 rollout token 对比的完整账本，不能写墙钟 2×。512 H800 三周与约 53 万美元是 M1 整次 RL 作者报告，不是该算法带来的独立节省。

混合层沿用 MiniMax-Text-01 / Lightning Attention 路线；FLOPs 估算不替代 TTFT、显存或吞吐实测。§3.2 Fig.3 发现同权重训推路径上采样 token 概率偏差，FP32 LM head 是该系统定点修复，不等于全网络都需 FP32。Ch33 在 CISPO→GSPO 的相邻论述明确分别教裁剪对象与粒度，已有保留梯度及稳定性边界；[Ch32](../../../../books/part-04-training-system/32-ppo.md)“旧概率还要说明来自哪条前向路径”承载训推概率身份，不为同一例子改书。

### [SwiftSpec](https://arxiv.org/html/2506.11309v1)

v1 §3.1 Alg.1、§3.2 Fig.5：将不同 TP 份额给小模型与验证模型，target 评分时 draft 继续扩展高权重叶子；返回已验证 token 后，draft **只在自己的 KV** 内把相符路径移入已确认前缀、保留相容后代、剪掉不相容分支；新 root 未命中或剩余节点不足仍须追加扩展。不横搬 target tensor，也不让尚在途候选提交输出。§5.1/§5.3 的 8×80GB H800 SXM/NVLink、INT4 AWQ G128（非 EAGLE）、BF16 运算下，Qwen2-72B/Qwen2-1.5B 的单请求台架上，并行方式提高解码速度，每次 target 验证的平均成功草稿猜测却更少。并行 target/draft 分 6/2 张卡，串行依次各用 8 张；内核融合另有消融，不能把所有差距归给树。SGLang 缺相应 EAGLE 模型的比较切片实为 AR；单请求解码无法给出混合流量、排队 TTFT 和高并发 SLO。Ch48“跨轮重叠与云边协作”已经说明按祖先保留树，只让实际验证路径推进前缀，并结算 KV 碎片和拆设备代价；“动态候选树必须编译为 Accelerator-safe Commit Plan”已有物理行与逻辑路径的区别。

### [TreeRL](https://arxiv.org/html/2506.11902v1)

v1 §3.1 Alg.1 的分叉读数是采中 token 的 `−log p`，不是逐位置全词表熵。§3.2 给一个节点取**所有后代叶**的正确率，用相对根和相对父的两个差分赋局部过程信用；共享节点展开为多条序列时再除以后代叶数平方根，只缓和重复权重，不做完整去重或无偏校正。叶终局可核不等于中间自然语言正确，无需独立 PRM 也不意味着免 reward hacking。

§4 Table 1/2/3 区别上线解码、采样 token 和 actor 训练：Qwen2.5-14B 的六项均分相对 ChainRL 41.6→44.5；GLM-9B 平均有增、Omni-MATH 和 LiveCodeBench 有退。Table 3 同为 30 条响应时去掉平方根重权平均约退 1.9，但单项不全退；缩到 16 条同时改变训练人口。有限比较不是同总 FLOPs、同墙钟或因果 credit 证明。Ch33“没有独立 PRM 时，还可在训练 rollout 中构造受控分叉”及相邻工具/非工具分支已写叶子后代均值、父与根基线、共享样本非 IID 及费用，不为这一早期台架添加平行机制。

### [Feedback Friction](https://arxiv.org/html/2506.11930v1)

v1 §§2–4：解题模型先答，错误样本由可见真值的模型产生指导，尽量不直接泄露答案；只重试错误样本，答对后保持结果。这个 oracle 停止条件使准确率单调，不能当线上无需独立 verifier 的循环保证。Fig.3 中 Claude 3.7（含 thinking）和 Llama 模型在较强反馈下多数前几轮提升后趋平；Llama 设置由 binary feedback 转强反馈整体改善（Fig.4），所以反馈质量仍重要。Table 1 的 resistance 比例是十轮仍错样本、作者划分类别与 o4-mini 多轮判读，阈值及随机抽核不等于全部任务的理论可修正比例。收益要同额外反馈生成、最多十轮推理、误反馈及停止规则一起验。系统推断：应分别验反馈有效性、修复成功率和循环停止，不能让较强 verifier 自签执行器正确。

### [FourierAttention](https://arxiv.org/html/2506.11886v1)

v1 §§3.3–3.4 将旧历史中较易重建的 head 维度在线更新为固定阶数 HiPPO-FourierT 系数，需要读时近似重建，首部 4 token、近端 1024 token 等直接保留，未压的维度仍随序列长增长。作者 §4.1 用 LLaMA3.1-8B/3.2-3B、H100 FP16、FlashAttention2，每组 `k=512`；约 76% 是做定长表示的 KV 部分，不是独立观测到的端到端显存折扣。Tables 1–2 的 8B LongBench 聚合是 full 39.49、SnapKV 37.07、Ours 36.98；作者 NIAH 切片较好，不可概括成全部优于各基线。§4.2 明说 FlashFourierAttention 内核在做、效率测试留待后版；不能用摘要或计划推吞吐。压缩的设计选择有价值，状态重建成本和跨模型维度规律暂不外推。

### [SHADE-Arena：防御检测](https://www.anthropic.com/research/shade-arena-sabotage-monitoring)

只采用 6 月 16 日作者公告 Results 的监测工作点：该测试 transcript 人口下，作者测试中最好的 Gemini 2.5 Pro monitor 如要约 80% 检出，误报超过 20%。正负样本来自受控评测，不知道真实运行基率；不能由分数批准阻断动作、推部署告警量或宣称可依此取代授权。作者公告没有给独立复现或线上阈值校准。Ch72 已要求按可见 surface 与正例支持量区分监测能力，不把传感证据当授权；Ch66 管评价合同，不另做第二个安全 owner。本节不使用任务实施或规避证据。

### [Chelsea：KV cache clustering](https://arxiv.org/html/2506.11418v1)

分块匹配相似 key 后合并 KV，而不是逐 token 丢弃历史。仅报告：合并质量依赖当前模型、历史冗余和准入配置。模型、对照与限制见 [11418 标准证据](../_sources/daily-20250617/STANDARD.md#r-11418)。

### [Lag-Relative Sparse Attention](https://arxiv.org/html/2506.11498v1)

将 LagKV 近似引入后训练，直接比较训练与压缩部署分布是否匹配。仅报告：合成时序与 1.5B 单配置不足改写一般稀疏机制。模型、对照与限制见 [11498 标准证据](../_sources/daily-20250617/STANDARD.md#r-11498)。

### [Long-Short Alignment](https://arxiv.org/html/2506.11769v1)

在不同输入长度读取同一目标位置时约束预测差，提供位置编码之外的训练信号。仅报告：正则只在有限长度任务与位置适配下测试。模型、对照与限制见 [11769 标准证据](../_sources/daily-20250617/STANDARD.md#r-11769)。

### [Mixed-Precision Matrix Multiplication](https://arxiv.org/html/2506.11728v1)

把 axpy 导向的旧向量微核改为适配整数 dot-product 或矩阵引擎的数据布局。仅报告：保留多类 ISA 的 microkernel 证据，不写成硬件或模型普遍对比。模型、对照与限制见 [11728 标准证据](../_sources/daily-20250617/STANDARD.md#r-11728)。

### [TruncQuant](https://arxiv.org/html/2506.11431v1)

训练时用分级等宽桶拟合部署时的高位保留与低位截断，而不是用各档独立四舍五入的 QAT 近似实际位移。仅报告：边缘视觉档位的局部证据。模型、对照与限制见 [11431 标准证据](../_sources/daily-20250617/STANDARD.md#r-11431)。

### [Curriculum-Guided Layer Scaling](https://arxiv.org/html/2506.11389v1)

把预训练语料难度与逐阶段叠加网络层耦合后进行计算量匹配对照。仅报告：任务准确率与困惑度不一致，不替代随机混合和完整深度基线。模型、对照与限制见 [11389 标准证据](../_sources/daily-20250617/STANDARD.md#r-11389)。

### [Beyond Random Sampling](https://arxiv.org/html/2506.11300v1)

拆开顺序、pacing 与交织，显示早期课程优势未必保持到末端。仅报告：数据顺序与训练时钟的受限对照。模型、对照与限制见 [11300 标准证据](../_sources/daily-20250617/STANDARD.md#r-11300)。

### [LearnAlign](https://arxiv.org/html/2506.11480v1)

在 gradient alignment 选 RL 题时引入成功率 learnability 修正长度偏差。仅报告：对数学 verifier 和暖启分布的局部筛选证据。模型、对照与限制见 [11480 标准证据](../_sources/daily-20250617/STANDARD.md#r-11480)。

### [ReVeal](https://arxiv.org/html/2506.11442v1)

用交替生成和验证回合的密奖励，显式区分自测是否合格与候选代码是否变好。仅报告：训练 gold 过滤与部署自测不等价，现有结论不批准自动评审。模型、对照与限制见 [11442 标准证据](../_sources/daily-20250617/STANDARD.md#r-11442)。

### [AbsenceBench](https://arxiv.org/html/2506.11440v1)

从找得到已有证据转成精确列出缺失片段，用 micro F1 惩罚把正常内容误列为缺失。仅报告：用数据说明检索召回不能替代缺口验收。模型、对照与限制见 [11440 标准证据](../_sources/daily-20250617/STANDARD.md#r-11440)。

### [VFaith](https://arxiv.org/html/2506.11571v1)

固定问题并编辑应导致答案改变的视觉线索，显式测模型是否继续复述旧答案。仅报告：编辑对比能诊断不一致，不证明过程忠实。模型、对照与限制见 [11571 标准证据](../_sources/daily-20250617/STANDARD.md#r-11571)。

### [DeepResearch Bench](https://arxiv.org/html/2506.11763v1)

把生成报告质量与去重后 statement–URL 支持分开，避免引用越多就越可信。仅报告：拆指标的案例证据，不采用产品总排名或裁决合同。模型、对照与限制见 [11763 标准证据](../_sources/daily-20250617/STANDARD.md#r-11763)。

### [LiveCodeBench Pro](https://arxiv.org/html/2506.11928v1)

以竞赛难度和失败类型分层，将算法洞察与编码实现/工具辅助分开。仅报告：阈值与模型身份绑定赛事题集，拒绝通用人机排名。模型、对照与限制见 [11928 标准证据](../_sources/daily-20250617/STANDARD.md#r-11928)。

### [COPE：规划与求解交替](https://arxiv.org/html/2506.11578v1)

升级昂贵模型前用小/大模型互换 planner 与 reasoner，检验只购买计划是否够用。仅报告：有限调用预算下的一个角色分配策略。模型、对照与限制见 [11578 标准证据](../_sources/daily-20250617/STANDARD.md#r-11578)。

### [Gondola](https://arxiv.org/html/2506.11261v1)

将操纵计划的对象和落点输出成与文字交织的多视角 mask，由控制层执行而非让文本直接等于动作。仅报告：只采用计划/执行接口与反例，不迁移实体安全保证。模型、对照与限制见 [11261 标准证据](../_sources/daily-20250617/STANDARD.md#r-11261)。

### [DaMO](https://arxiv.org/html/2506.11558v1)

在视觉/音频各自建模后做分层时序对齐，再以分阶段目标验具体时刻定位。仅报告：受支持的是时序定位，不是通用更好或低推理成本。模型、对照与限制见 [11558 标准证据](../_sources/daily-20250617/STANDARD.md#r-11558)。

### [SymMPO](https://arxiv.org/html/2506.11712v1)

将对比图的正负响应施成对称成对偏好，额外报告偏好边际一致性。仅报告：依赖该视觉偏好制备及局部评测。模型、对照与限制见 [11712 标准证据](../_sources/daily-20250617/STANDARD.md#r-11712)。

### [MoAI：图像与几何联合生成](https://arxiv.org/html/2506.11924v1)

让同一生成位置上的图像分支注意力成为几何补全条件，检验跨模态配准。仅报告：在对应重建/外推协议保留证据，不设 World Model 新节点。模型、对照与限制见 [11924 标准证据](../_sources/daily-20250617/STANDARD.md#r-11924)。

### [Multimodal Data Remixing](https://arxiv.org/html/2506.11550v1)

从仅调模态损失转为按模态预测差选择样本并按 batch 重混，针对梯度干扰。仅报告：小模型上的训练 batch 干预证据。模型、对照与限制见 [11550 标准证据](../_sources/daily-20250617/STANDARD.md#r-11550)。

### [视觉到语言特征空间的 SAE 探针](https://arxiv.org/html/2506.11976v1)

冻结两端仅训练线性投影，复用语言端既有 SAE 测跨模态映射何时可读。仅报告：探针范围限冻结小模型的受控映射。模型、对照与限制见 [11976 标准证据](../_sources/daily-20250617/STANDARD.md#r-11976)。

### [Diffusion Stochasticity：KL 分析](https://arxiv.org/html/2506.11378v1)

分离不精确 prior 与 score 误差，指出加随机性同时可能校正前者并放大后者。仅报告：条件化理论反证，不改实际采样统一默认项。模型、对照与限制见 [11378 标准证据](../_sources/daily-20250617/STANDARD.md#r-11378)。

### [D-MoLE](https://arxiv.org/html/2506.11672v1)

在有参数上限的持续多模态微调中独立调 layer expert 位置与模态更新占比。仅报告：持续学习任务序列和预算受限。模型、对照与限制见 [11672 标准证据](../_sources/daily-20250617/STANDARD.md#r-11672)。

### [GPLQ：先激活再权重](https://arxiv.org/html/2506.11784v1)

将全模型联合低比特 QAT 拆成激活专用的短 QAT 与权重 PTQ，保留特征迁移对照。仅报告：仅 ViT 路径，不外推到语言 Transformer。模型、对照与限制见 [11784 标准证据](../_sources/daily-20250617/STANDARD.md#r-11784)。

### [EasyARC](https://arxiv.org/html/2506.11595v1)

用可生成的网格变换和精确目标，把视觉提取与按规则再次操作分开。仅报告：受限诊断，不接受对通用视觉推理的单一裁断。模型、对照与限制见 [11595 标准证据](../_sources/daily-20250617/STANDARD.md#r-11595)。

### [RAG+：知识与用法示例双检索](https://arxiv.org/html/2506.11555v1)

将相同任务的事实证据与对应应用示例绑定，而不是只额外加通用 few-shot。仅报告：案例辅助的条件证据，不迁入医疗应用或保证。模型、对照与限制见 [11555 标准证据](../_sources/daily-20250617/STANDARD.md#r-11555)。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；仅在取得相应材料或授权后定点重开。

- 日期保留：[九个具名 v1](../_sources/daily-20250617/RESEARCH_20261123.md#后批具名处置与时间保留)的最早可能公告和 DOI 登记上界跨日。不作正面证据、Books 或无遗漏依据；须取得对应精确 v1 的当时公告或带日期作者公开正文再重开。FIMA-Q 已识别 CVF 同家族，待能确定真正首公开的原件再归属，不默认把同核心再上架作为新贡献。
- 智谱历史目录缺口：以原 Research 页的 2025 年 6 月档案、同日官方目录镜像或具名原始发布为恢复入口。当前可复查的版本原件仅支持对已见候选的判断，不等完整日级扫描。
- 停查：明确排除的固定来源不访问原站、仓库、转载或其他替代，不作零命中声明；只有范围约束改变才重新定点处理。
- Kimi-Dev 日期保留：[作者技术页](https://moonshotai.github.io/Kimi-Dev/)标 June 16；与 `fde7bfe` 的正文逐字匹配，HTTP Last-Modified 亦落在窗口内，但两者不能证明那一版当时已对公众成功上线。HF 最早可核互动落到下一北京日，也不能否定先前上线。须取得显示精确版本的成功公开部署记录或可确定北京日期的同期公开获取记录后，才把技术披露归日；权重公开日期另证。不计入候选或 Books。
- 窗外：M1 的后续 arXiv 公告为 BJT 06-17，SHADE 的 arXiv 公开也晚于本窗，不能替换本窗原件。

## 6. 复核

复核者：`/root/audit_20250617`（独立于本日作者）

结论：通过

逐项核对 31 个家族（3 深入、28 标准）、29 个精确 arXiv v1 日期及两项作者发布，核清九项跨日保留、FIMA-Q、Kimi-Dev、版本修订及指定停查范围。复核者定位 M1 的原始 HF commit、LFS 指针并与已核正文哈希对照，未独立复现实验；SHADE 仅核作者日期与防御监测边界。抽检产品可用性、领域应用、评价综述、typed RPC 和窗外重复/修订，不把 1,033 条登记称作逐阅；OpenReview 只记两个实际核对的线索。实查 Ch33、48、72 已有正文及交接内容，确认 4 项已有覆盖、27 项仅报告、不需改书。SwiftSpec 验证分母、Chelsea TTFT 反侧及 TruncQuant/课程实验的具体条件已收窄并读回；V3 结构与语义判断分别校验。
