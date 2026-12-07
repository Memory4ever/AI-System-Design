# Daily Research — 2024-03-30

**规范：** V3
**窗口：** 2024-03-29 ～ 2024-03-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:05:21+08:00

## 1. 结论

本窗完成逐项审阅与独立复核，共 47 个材料家族：37 个 arXiv 首公开、2 个厂商披露/发布事件、8 个只处理其当日修订的老家族。2 项整合 Books、9 项已有实质覆盖、36 项仅报告；历史原件缺口与日期冲突在 §5 隔离。公告宽表计数不是逐项初筛数或原始贡献数。

最有价值的两项是独立预算的切分：扩散量化要分别看单步数值范围和误差进入后继采样的路径（Ch24）；澄清问句是否值得学习，可用收集到的信息能否改善下游回答来打分，但这不替代用户确认，也不证明更多问答轮更好（Ch74）。RankT5、RouterBench 等历史修订会改变特定协议下的比较，不代表要改写旧首发或宣称系统普遍优胜。

## 2. 来源覆盖

[发现记录](../_sources/daily-20240330/DISCOVERY.md)保留当日公告原件、题摘筛选边界、机构入口与停止点。只处理日源和已触发的按需事项，不扫周源、不用 arXiv Catchup。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [RSS](https://openai.com/news/rss.xml) 03-28～04-02 包围本日，Voice Engine 原文与 RSS 同日 | 已检查 | 厂商预览不证明模型结构或独立治理验证。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news?subjects=alignment) 03-25 至 04-02，模型、Agent 与可靠性 | 已检查 | 未见当日原始增量，不处理窗外机制。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/?page=9) 3～4 月切片、[Google Research 3 月](https://research.google/blog/2024/03/) 及 Gecko 精确链接；LocCa 去重 | 已检查 | 天气领域项目不纳入；Gecko 公司索引与首文本不同（§5）。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog 分页](https://ai.meta.com/blog/?page=8) 及历史 CVPR 条目窄查，定位 G-HOP 摘要与 xFormers release | 受阻 | 只能证 G-HOP 摘要及日期，缺确切首发正文；xFormers release 完成了兼容性事件审阅，不等完整 FAIR 日目录。 |
| SRC-QWEN | [Blog p.8](https://qwenlm.github.io/blog/page/8/) 的 04-02 与 03-28 边界；旧 Qwen1.5 不搬目录更新日期 | 已检查 | 无确定当日增量。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 与 [DeepSeekMoE](https://github.com/deepseek-ai/DeepSeek-MoE)、[DeepSeek LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 定点 | 受阻 | 缺 03-29 官网研究历史切片。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI) 定日、长上下文和 Agent | 受阻 | 当前平台目录不等历史目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；不访问、不扫描或代取 | 受阻 | 用户指定隔离；仅随新的明确授权重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[zai-org](https://github.com/zai-org)、[发布说明](https://docs.z.ai/release-notes/new-released) | 受阻 | 未确认新增原文、不声称覆盖历史全集。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 与 [组织库](https://github.com/ByteDance-Seed) 可见 2024 切片 | 受阻 | 缓存仅可析 47/52、2/31；缺历史分页/API。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) 与 [ERNIE](https://github.com/PaddlePaddle/ERNIE) 日期/主题补检 | 受阻 | 缺完整当日历史技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [XiaomiMiMo](https://github.com/XiaomiMiMo)，所列系列首发 2025 | 不适用 | 本窗还无该系列。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 与 [组织库](https://github.com/MiniMax-AI) | 受阻 | 缺 2024-03-29 历史技术目录。 |
| SRC-ARXIV | [当日 CS 官方榜快照](https://web.archive.org/web/20240329190813id_/https://arxiv.org/list/cs/new)；宽表 385/48/251，12 类按主题检索、题名补检与修订定点核 | 已检查 | 一项日期冲突单独隔离（§5）；不称全类逐篇核验。 |
| SRC-MLCOMMONS | [Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/) 原发布 03-27 | 已检查 | 无迁入本日。 |
| SRC-OPENREVIEW | 仅核 [R-DPO 同稿线索](https://openreview.net/forum?id=woNxawXPQw)，暂停项不访问 | 受阻 | 真实公开字段待核（§5）。 |
| 表外：[Meta xFormers](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1) | tag release 声明与 PyPI 各自公开号，不扫全仓 | 已检查 | 仅纳入本窗 release，wheel 上传在后一北京日。 |

## 3. 候选与判断

arXiv 首次公开日期按官方 New 组；修订按 Replacement，另记版本。Books 写后与最终验收尚未完成。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Voice Engine 受限预览](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/) | 2024-03-29 | 把公开披露与实际功能授权分开；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [XMoE](https://arxiv.org/html/2403.18926v1) | 2024-03-29 | 短累计概率前缀决定小粒度专家的可变 k；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [正文](../../../../books/part-02-model/21-moe.md#从固定-top-k-到受总预算约束的-variable-k) |
| [TextCraftor](https://arxiv.org/html/2403.18978v1) | 2024-03-29 | 图像奖励沿采样梯度改变适配文本条件侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RLRR](https://arxiv.org/html/2403.19067v1) | 2024-03-29 | 冻结矩阵约束缩放方向，参数少不等增量低秩；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MMCert 防御证书](https://arxiv.org/html/2403.19080v1) | 2024-03-29 | 联立多模态扰动预算与子采样支持；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [LeCo](https://arxiv.org/html/2403.19094v1) | 2024-03-29 | 步级置信为保留前缀提出廉价候选；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EvoEval](https://arxiv.org/html/2403.19114v1) | 2024-03-29 | 成对保义改写、结构变化和组合测试分开；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#难度切片沿生成约束展开而不是只沿输入长度) |
| [Code Comparison Tuning](https://arxiv.org/html/2403.19121v1) | 2024-03-29 | 把纠错信号分成词元微变与序列整体；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LLM-Streamline](https://arxiv.org/html/2403.19135v1) | 2024-03-29 | 连续段结构裁剪以轻量代理恢复而非单层硬删；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLAP4CLIP](https://arxiv.org/html/2403.19137v1) | 2024-03-29 | 持续适配引入每任务的不确定性状态与成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [QNCD](https://arxiv.org/html/2403.19140v1) | 2024-03-29 | 步内范围与跨步轨迹噪声分责；2 + 3 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速后的输出必须与未加速轨迹建立一致性边界) |
| [STaR-GATE](https://arxiv.org/html/2403.19154v1) | 2024-03-29 | 按隐藏偏好的下游回答质量选择问句轨迹；2 + 2 + 3 = 7 | 深入完成 | 整合：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#先补齐需求再调整表达) |
| [SelF-Reasoner](https://arxiv.org/html/2403.19167v1) | 2024-03-29 | 不宜消费的推理链可回退直接回答；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FedDPA](https://arxiv.org/html/2403.19211v1) | 2024-03-29 | 把全局聚合与客户端本地适配状态分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAG Utility Judgments](https://arxiv.org/html/2403.19216v1) | 2024-03-29 | 主题相关度不等当前问题的证据效用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [正文](../../../../books/part-07-agent/76-rag.md#从逐篇相关转向证据集合的互补与冲突) |
| [MR-VPC](https://arxiv.org/html/2403.19221v1) | 2024-03-29 | 完整模态教师辅助缺失条件但可能退化正常输入；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态) |
| [Reward Learning on Policy](https://arxiv.org/html/2403.19279v1) | 2024-03-29 | 用当前策略样本更新 RM 而不取得新真实偏好；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [正文](../../../../books/part-04-training-system/31-rlhf.md#reward-model-也有-policy-relative-state) |
| [P2G](https://arxiv.org/html/2403.19322v1) | 2024-03-29 | 局部 OCR/坐标重读弥补压缩视觉输入失证；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [正文](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同) |
| [Unreasonable Math Problems](https://arxiv.org/html/2403.19346v1) | 2024-03-29 | 在反事实题面分开检测、停止与最终答复；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Checkpoint Merging via Bayesian Optimization](https://arxiv.org/html/2403.19390v1) | 2024-03-29 | 同轨迹合并由 held-out 选系数而非默认最新权重；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [正文](../../../../books/part-04-training-system/35-checkpoint.md#weight-trajectory-extrapolation-只能产生-checkpoint-proposal) |
| [Mixed Preference Optimization](https://arxiv.org/html/2403.19443v1) | 2024-03-29 | 以 reward gap 分配离线/在线预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Interpreting Key Mechanisms of Factual Recall](https://arxiv.org/html/2403.19521v1) | 2024-03-29 | 干预头到 MLP 的局部事实回忆路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Model Stock](https://arxiv.org/html/2403.19522v1) | 2024-03-29 | 收缩两份微调权重向同基座以构造候选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-CHECKPOINT` [正文](../../../../books/part-04-training-system/35-checkpoint.md#参数坐标决定能否平均冲突代理决定怎样提名) |
| [WaterJudge](https://arxiv.org/html/2403.19548v1) | 2024-03-29 | 联合估计水印检测与生成质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GQA-LUT](https://arxiv.org/html/2403.19591v1) | 2024-03-29 | 低位宽非线性也受硬件和误差预算约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Frame by Familiar Frame](https://arxiv.org/html/2403.19593v1) | 2024-03-29 | 生成保真度与时空训练样本复制分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LocCa](https://arxiv.org/html/2403.19596v1) | 2024-03-29 | 坐标与描述双向条件监督改变局部表征的读口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RH20T-P](https://arxiv.org/html/2403.19622v1) | 2024-03-29 | 带真实原语标签的训练单位与组合任务分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Retrieval-Enhanced Knowledge Editing](https://arxiv.org/html/2403.19631v1) | 2024-03-29 | 多跳事实检索影响上下文，不等模型参数写入；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AVSiam](https://arxiv.org/html/2403.19638v1) | 2024-03-29 | 音视共享主干与 mask/batch 预算分开评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Sparse Feature Circuits](https://arxiv.org/html/2403.19647v1) | 2024-03-29 | 用 feature 与误差位做因果节点，分别验图与补集；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [正文](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#解释模型也有自己的-faithfulness-budget) |
| [Pairwise Ranking Prompting 修订](https://arxiv.org/html/2306.17563v2) | 2024-03-29 | 修正同一监督 ranker 基线后重估选型；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [JEP-KD](https://arxiv.org/html/2403.18843v1) | 2024-03-29 | 训练时消费成对音视频但部署只读视觉；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Exploiting Symmetry in Dynamics](https://arxiv.org/html/2403.19024v1) | 2024-03-29 | 拆分状态转移的对称性和 reward 目标的非对称性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RAIL](https://arxiv.org/html/2403.19369v1) | 2024-03-29 | 语言可供性须经几何仿真证据而不是直接当可执行动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SubjectDrive](https://arxiv.org/html/2403.19438v1) | 2024-03-29 | 固定合成条数时，外部 subject 支持可以改变生成数据边际价值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Beyond Talking](https://arxiv.org/html/2403.19467v1) | 2024-03-29 | 两个动作流的同一时刻条件次序影响协同；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Detecting Image Attribution](https://arxiv.org/html/2403.19653v1) | 2024-03-29 | 统计分类的闭集来源读数不能当作开放世界来源证明；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GaussianCube](https://arxiv.org/html/2403.19655v1) | 2024-03-29 | 先保自由拟合支撑，再固定索引让 3D 扩散读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [xFormers v0.0.25.post1 release](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1) | 2024-03-29 | 预编译制品的 runtime 契约不等源码功能；1 + 2 + 2 = 5 | 深入完成 | 仅报告 |
| [A Comprehensive Study of Knowledge Editing 修订](https://arxiv.org/html/2401.01286v4) | 2024-03-29 | 编辑器替换与原能力保留不应复用旧对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Detoxifying Large Language Models 修订](https://arxiv.org/html/2403.14472v2) | 2024-03-29 | 防御比较必须对齐单例结果与泛化切片的分母；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [RouterBench 修订](https://arxiv.org/html/2403.12031v2) | 2024-03-29 | 修订翻转 RAG 例子中相对 Zero Router 的说法；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Boosting Latent Diffusion with Flow Matching 修订](https://arxiv.org/html/2312.07360v2) | 2024-03-29 | 新增不同 base 的低步数工作点，显示分辨率切分可改质量—费用取舍；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TimeChat 修订](https://arxiv.org/html/2312.02051v2) | 2024-03-29 | 把 generalist 的规模优势和专用监督质量拆开；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Investigating Emergent Audio Classification 修订](https://arxiv.org/html/2311.09363v2) | 2024-03-29 | 新增有音/无音反证，分开音响信息和文本类别先验；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LLMRefine 修订](https://arxiv.org/html/2311.09336v2) | 2024-03-29 | 把反馈定位器本身的质量与最终文本改善单列；重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

下列采用精确版本；实验数字来自作者，没有本地复跑。框架或吞吐配置未披露时，不用更晚版本或生产经验补值。

### [Voice Engine 受限预览](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/)

厂商正文“Building Voice Engine safely”“Looking ahead”明示，仅受邀可信合作方参与预览而非公开开放能力；预览政策要求经同意、告知是合成内容，公开说明水印与主动监控，但未给独立误判、漏检或跨渠道审计。更广泛部署的授权核验等仍是建议，不是承诺；已上线的固定音色入口也不证明任意定制开放。仅报告该访问/风险门槛事实，不给仿声制作步骤，不采独立可靠性、架构或安全保证。

### [XMoE](https://arxiv.org/html/2403.18926v1)

§3.1–3.5：从大 FFN 拆成小专家，按 softmax 概率从高到低取达到阈值的最短前缀；同大小专家的固定 top-k 对照隔离了一部分路由差异。§4–5 的小型 OpenWebText/WikiText-103 与翻译试验报告约半数 MoE 层算术量的设置，但更稀设置可有质量损失，早期路由还会分配较多专家；A100 的训练设置不提供相同在线质量、容量尾部、带宽、并发或 SLO 的净收益。Ch21 的可变 k 段已同时定义累计质量、可变 dispatch 形状和固定减 k 基线，不再加一套术语。

### [TextCraftor](https://arxiv.org/html/2403.18978v1)

§3/图2把图像奖励通过 DDIM 的输出路径反传到 CLIP 文本 encoder（UNet 可另行适配）；§4 的原 Stable Diffusion、encoder/UNet 变体及奖励消融显示目标选择改变有效条件，单一审美或偏好奖励可坍缩到狭窄图像。无额外在线采样这一点不抵销训练反传、基座及 reward 选参；局部表现不认证其他编码器、任务或真实人类质量。保留报告方向，不新增通用生成律。

### [RLRR](https://arxiv.org/html/2403.19067v1)

§3.2–3.3 以 SVD 解释各类 PEFT 的可达变换；实际更新是冻结 W 经左右逐通道缩放的残差再加偏置，不是训练时重新分解奇异向量，也不由两个缩放向量推出有效 ΔW 低秩。§4 的 ViT 图像分类与插入位置/子模块消融只支持所用模块与参数预算的可行分支，不能外推 LLM 服务或分布外安全。

### [MMCert 防御证书](https://arxiv.org/html/2403.19080v1)

§4 与 §5.1–5.3 以多模态输入子采样构造预测置信下界，在两模态各自预算、采样规则和置信区间限定下报告证书；RAVDESS 情绪和 KITTI Road 分割以同任务的单模态证书扩展作对照。覆盖率取决于预算及本身任务判别，证书不等正常精度、任意连续扰动或真实物理安全，亦不提供部署保护证明。不记录产生攻击或复现用的细节，保留防御评估的条件。

### [LeCo](https://arxiv.org/html/2403.19094v1)

§3 的 LeCo 先以生成 token 分布内部信号定位低可信前缀，再从高可信段向后继续，而非证明逐步正确。§4–5 报数学/常识/符号任务及随机保留前缀的消融，随机替换可降低成功，选择本身不是无费；须把额外采样、所有输入/输出预算同现有 CoT 或自一致比较，置信分未校准为真实推导或 token 规约。有限任务不承诺普遍省算与更可信。

### [EvoEval](https://arxiv.org/html/2403.19114v1)

§2–3 将 HumanEval 派生为改变程序语义和只改表述的两类，同步生成参考解/可执行测试并人工复验；§4 用温度 0 的 pass@1（51 个模型，不同模型按各自聊天/补全接口）；§5 图4–6/表2–4 分别看到题族排序变化、保义文字敏感与“父题分别答对却过不了组合”。作者报改语义组的平均相对下降 39.4%，不是所有题的统一百分点；难度和任务合同也改变，不由下降或重排推断训练污染。有界代码功能测试与同题派生，不采用漏洞场景。Ch66 已把保义表述配对、结构难度差、可执行 oracle 与污染证据区分，写法不扩张。

### [Code Comparison Tuning](https://arxiv.org/html/2403.19121v1)

§2 对良性 Python 纠错分别比较细粒度错误词元和涉及片段整体的序列，训练中不等于线上测试或自动程序验证。§3 以 HumanEvalFix 的 pass@1 比较原指令微调及两种比较项的消融，局部最高增益不跨语言或复杂 bug 分布；负例生成规则及同一基准覆盖有限。只纳入良性纠错信号，未记录漏洞、攻击或安全保证。

### [LLM-Streamline](https://arxiv.org/html/2403.19135v1)

§3–4 用隐藏状态变化选择低扰动连续层段，再以轻量 MLP 等局部拟合替换；OPT-6.7B/Llama2-7B 约四分之一参数剪除设置对比既有 pruning。多个任务有所退化，按输入平均的差异不是层可移除的保证；参数降幅不等 KV、真实显存或服务净收益，替换还有蒸馏与回归成本。不把作者的少量模型结果当通用裁层门槛。

### [CLAP4CLIP](https://arxiv.org/html/2403.19137v1)

§3 用视觉引导 attention 条件化文本侧的 task distribution encoder，再采样融合给各任务读出；冻结 CLIP 不是零新增状态。§4 以 class-incremental 图像分类和不确定性指标对照 deterministic finetune；§8.5/§9 清楚给每个新增任务 encoder/head 的参数与采样开销，未证明开放任务数或测试任务 identity 变化后的可靠性。“概率预测”不自动校准为真实不确定性；仅限该增量对照。

### [QNCD](https://arxiv.org/html/2403.19140v1)

§3.3 Eq.6–7 先从多个时钟的 embedding 估静态通道尺度，将动态范围移到卷积权重；此互逆 rescale 只保持未量化卷积。Eq.10–13 通过量化轨迹附近的已知再加噪和附加去噪估计修正残差，受相近 latent 的统计假设约束，不等真误差或免费求值。§4.1 列 5120 样本及 8-bit 普通 PTQ、4-bit BRECQ/AdaRound；§4.5 表4 A100、TensorRT 8.6/CUDA 11.7、SD1.4、512²、50步，W8A8 去噪段 631.2 ms/IQA .793，对 Q-Diffusion 628.3 ms/.775、FP16 959.5 ms/.847。只绑定去噪段，batch/并发/SLO 为 Not Disclosed；某些配置的质量指标不一致，不能称无损。已写入 Ch24 [加速后的输出与一致性](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速后的输出必须与未加速轨迹建立一致性边界)；实际写后确认与下一段整段 solver 历史校正是不同路线。

### [STaR-GATE](https://arxiv.org/html/2403.19154v1)

§3 算法1/§4 将 persona 交给 Roleplayer 和 Oracle，冻结初始 Questioner 给同一参考答案在不同模拟问答后的条件 log-prob 打分；挑轨迹连同生成的回复回训，训练在离线，部署不掌握 persona 真值。§5.2 GPT-4 对两模型答案作换序偏好，峰值 72%；§6 将 Roleplayer 换成 Mistral-7B/Gemma-7B 后分别约 65%/62%，训练构造和 evaluator 并不等真人等待与满意度。已写入 Ch74 [先补齐需求](../../../../books/part-07-agent/74-prompt.md#先补齐需求再调整表达)；实际写后复核确认，与既有缺规格检测、下一段状态信息增益相互区分且保留直接问用户的回退。

### [SelF-Reasoner](https://arxiv.org/html/2403.19167v1)

§3–4 先造候选解释，用问题/推理的 entailment 过滤决定继续 CoT 或直答；ScienceQA、ECQA 与 LastLetter 的独立 T5 对照支持链与直答会在不同题上失误。额外过滤器的参数、前向与负例训练也付费，漏过错误链不等式子成立或事实证据；在这三类小范围只作有用的评估实例。

### [FedDPA](https://arxiv.org/html/2403.19211v1)

§4 以 frozen LoRA backbone 区分服务器聚合的共享 adapter 与保留在客户端的本地 adapter，混合系数针对实例；测试任务支持来自模拟划分、既知的训练与本地适配，不证明陌生客户零数据、隐私或零额外训练。§5 的 targeted-task/all-task 分开和 §6 的消融支持局部差别，需另计两份状态及适配控制。没有正式隐私对手模型/线上运行验证，仅报告。

### [RAG Utility Judgments](https://arxiv.org/html/2403.19216v1)

§2–3 以开放域问答候选构造相关而无答案、可用及反事实支持，测试相关度与后续答题效用的可分离性；§4–5 文档位置/指令和 k-sampling 列表比较会改判，合成反事实可能提升一种“文章可答”却不是现实真值。需测全检索、选证和答案、重复评分成本；不得由效用 judge 高分授权证据真实。Ch76 已显式区分检索命中、证据准入/集合互补与最终消费，不重复写。

### [MR-VPC](https://arxiv.org/html/2403.19221v1)

§3–4 用有视频、音频转写和事件边界的多路生成；训练随机缺辅助输入并以完整条件老师蒸馏，测试各缺失组合和完整组合。结果显示缺失条件下局部增益，作者 Limitations 明示完整模态性能仍稍落后，故不能泛化到自然缺失机制、被污染输入、任意模态或长视频。Ch23 的缺失与派生模态段已要求区分未输入/派生补充、显示分布及原生观测，不让蒸馏表面重建认证事实。

### [Reward Learning on Policy](https://arxiv.org/html/2403.19279v1)

§4–5 用初始 RLHF policy 的响应扩展 RM 数据：无监督多视图把同一响应形成配对视图；另一分支让初始评分器从本策略回答候选中选择合成偏好，两者都保留原真人偏好训练锚，再用更新的 RM 重新训练 policy。§5.5/5.6 LLaMA-7B 英文三 benchmark，AlpacaFarm 人评对原 RLHF 的作者指标从 55.1% 到 57.4%，其它有 GPT/模拟评委，输出更长也可能参与偏好。没有证明永久解决分布偏移，冻结批次样本与新标签分开记。Ch31 已要求绑定 policy、RM、哪一侧给标签和独立结果；没有新普适保证。

### [P2G](https://arxiv.org/html/2403.19322v1)

§2 和 §4 在低分辨率视觉 prefix 外增加需按局部位置读取的对象/文字线索，专家/OCR 与相对位置剔除的对照都能影响高分辨率 QA，结构化图表尤其明显。报告不同模型之间的 P2GB 分数并不固定 backbone、工具调用与延迟预算，不能改写成 7B 整体等价 GPT-4V；局部定位错或 OCR 漏仍须原图回读。Ch23 已规定原分辨率/实际 token 输入、定位和使用分别验收。

### [Unreasonable Math Problems](https://arxiv.org/html/2403.19346v1)

§3–4 的 UMP 从正常数学题构造不合理前提，分开检查二分类识别和开放回答是否仍编造结论；比较普通提示与显式先检验/遇错停算的提示。样本为人工变换、题型和词面线索受限，知道有错不代表知道哪个约束冲突，结构化提示也不能代替外部验证。不把这个小题域的结果当通用拒答策略。

### [Checkpoint Merging via Bayesian Optimization](https://arxiv.org/html/2403.19390v1)

§2–3 从同一 pretrained 轨迹读两个 checkpoint，用 held-out 任务测标量组合，比较 Uniform/Greedy Soup、Fisher 与 RegMean；§4–5 Baichuan2/DeepSeek 7B 的部分组合小幅超最佳单点，C-Eval 选参再验 CMMLU/MMLU/GSM8K 未证明通用 OOD。GP 每轮加载并评估，权重组合不能直接用于中断续训的优化器状态、随机游标和步号。Ch35 已把同轨迹权重/验证 line search 与恢复合同分离。

### [Mixed Preference Optimization](https://arxiv.org/html/2403.19443v1)

§3–4 固定 Llama2-7B，在 HH-RLHF/TL;DR 按初始 reward 差拆分容易/难对；先离线 DPO、再用 DPO 模型作在线 PPO reference，同一总数据量的 DPO/PPO、禁用重采样或改 reference 是区分条件的对照。成本不由‘同条数’控制，margin 也可能来自 RM 噪声，GPT-4 与人评范围有限；两级是否优于同费在线、反转顺序或真实负载尚不能从表格推出。仅作分配实验，不改通用训练建议。

### [Interpreting Key Mechanisms of Factual Recall](https://arxiv.org/html/2403.19521v1)

§3/§4 先以 activation patching 定位把 subject 提供给后层的注意头，再将 MLP residual 输出分解成随头去除而变的部分与目标 token 方向；最后层一部分头在选定事实任务压低强预测，对应消融能改变正确率。证据来自 GPT-2/OPT-1.3B 和给定事实模板，不证明唯一回忆/事实存储位置，也不把模型过度抑制等同普遍错误。只采用局部干预分工证据。

### [Model Stock](https://arxiv.org/html/2403.19522v1)

§3 以共同预训练权重为锚，按两次微调的层级 delta 方向估计向中心收缩的合并；§4.3 表5 统一 16 epoch 一次与两路各 8 epoch 的受控小模型对比仍伴真实训练/验证开销，更多路有小额变化。CLIP ViT/ImageNet 及若干分布偏移不证明平坦盆地或跨基座合并。Ch35 已说明参数对应、理论坐标资格、合并权重与独立消费者验收；它不是优化器恢复。

### [WaterJudge](https://arxiv.org/html/2403.19548v1)

§3–4 在英语摘要/翻译中同时考察带标记内容能否被合规检测，以及相对未打标的输出质量；有限任务上的模型裁判可能存在自我偏好，人评、长度、语言、错误分布和实际流量仍须分验。只保留为何要把效用与检测分开、分布改变需重新验收；不报告阈值优化配方、规避方式或实操。

### [GQA-LUT](https://arxiv.org/html/2403.19591v1)

§3–5 对 Transformer 非线性选择兼重量化误差和资源的分段 LUT，比较 INT8 分段近似与 FP/INT32 的部件面积功耗和图像分割质量；Transformer 特定模型与硬件组件比较不能替换成语言模型整机功耗/延迟。输入范围外行为、校准与端到端性能需另证；只采用这项边界，不追加未经测 GPU kernel 建议。

### [Frame by Familiar Frame](https://arxiv.org/html/2403.19593v1)

§3–4 将复现训练片段分成图像内容和运动轨迹的相似检验，§5–6 在视频扩散模型配合检索及定性验证，将画质/分布相似与近训练样本比例分开；FID/FVD 类指标更好不保证新颖。现有相似代理、训练样本可见性和阈值共同限制测量，不能从单一相似点认定数据来源、确证泄漏或法律归责。不复现例子，不把受限视频实证转通用授权。

### [LocCa](https://arxiv.org/html/2403.19596v1)

§3–4 以 caption、实体定位、给框识别/描述共用前向学习接口；在结构与训练预算近似的视觉预训练对照里，定位 transfer 提升不等整体图像任务必优，改分辨率、prompt/readout 和数据处理需重测。图像框数字 token 可学习并非几何真值或 VLA 控制保证；作为读口分工的近似对照报告。

### [RH20T-P](https://arxiv.org/html/2403.19622v1)

§3–4 将真实机器人轨迹标注成可组合 primitives，高层读指令拆子任务、低层从条件生成动作，保留实际 UR-5 与指定相机/夹爪及新桌面环境的分组。组合任务成功不是抽象技能本体唯一或跨机器人安全；人工标注、物理配置和未测试初始状态及恢复代价限制转用。仅报告训练单位与物理执行回归的关系。

### [Retrieval-Enhanced Knowledge Editing](https://arxiv.org/html/2403.19631v1)

§3/§4 将编辑事实索引后用 LLM 建议链关联、再裁冗余，读入当前生成上下文；表4 有刻意多取两个候选的带/不带裁剪对照，不能保证自然生产数据、权威版本或多跳未召回时仍可靠。这里只改变本次调用可见事实，不改权重，也不签更新撤回、跨用户权限或真实事实。

### [AVSiam](https://arxiv.org/html/2403.19638v1)

§3–5 共享音频谱图和图像的 ViT 主干，区别模态预处理；不同 mask 比在对比预训练里改变可见 token 和有效 batch。AudioSet 实际获得 170 万视频子集，AudioSet/VGGSound 与分支消融；表3b A5000 单卡按样本/秒报告的是指定框架与采样配置，不能代线上并发、跨模态净质量和服务 SLO；不同 baseline 解码与参数预算同时改变。仅报告该训练分支。

### [Sparse Feature Circuits](https://arxiv.org/html/2403.19647v1)

§2–3 把注意、MLP 和 residual 的稀疏 autoencoder 特征与未重构误差都纳入图；近似 attribution 负责提名，带/不带节点干预和 complement 的效果负责检验。Pythia-70M 主谓一致四类与 §4 SHIFT 去除分类器伪相关是受限干预结果；小体系、重构成本、样本配对和未见行为让它不证明完整因果或语义单义。Ch5 的 feature identity/faithfulness 已把命名、因果干预和最终行为验证分开；不增加第二个机制 owner。

### [JEP-KD](https://arxiv.org/html/2403.18843v1)

§II–III 将来自 ASR 的配对表示用于学生视觉侧的中间预测，再分阶段调整 encoder/generator/decoder；CMLR 同 32 epoch 且无数据增广条件下，与只运行 warm-up 的普通蒸馏对照，CER 19.92%→14.26%。这同时改变训练阶段与生成模块，不能单独将提升归因于 JEPA 名字；音频教师约 2% CER 表明视觉仍缺信息，新增预训数据的成绩也不算同费。

### [Exploiting Symmetry in Dynamics](https://arxiv.org/html/2403.19024v1)

§II–III 在确定连续状态离散步的指定对称变换下，先对齐 x、u 至基准截面学 F，再逆变换下步；只对转移算子生效，固定奖励/目标仍依原坐标。§IV 的停车与 Reacher 模拟对照说明不需要把奖励对称作为条件；环境群与变化已知、仿真误差与目标强度有限，不证明未知实际动力学可强行压成等变或性能普赢。

### [RAIL](https://arxiv.org/html/2403.19369v1)

§III 让语言模型提出可供性和交互假设，再以对象几何仿真观察条件，区分功能姿态及分类，§IV–V 有去 Functional Pose Analyzer 的明确反侧。受控 20 个试验为扫描、摆位及力限前置的人机协作，不证明无人控制、可靠泛化或安全；仿真/感知误差与执行回退仍独立评估。

### [SubjectDrive](https://arxiv.org/html/2403.19438v1)

§3.2/§4 表1/5 分开合成数量、外部 subject 条件和输入标注与合成视频的对齐；同规模的检测/跟踪收益不由‘多造几条’统一解释，真实验证的标注对齐仍好于合成全模块。仅其 nuImages/nuScenes 相关感知设置，不把局部合成配方用于真实物理安全或通用合成数据定律。

### [Beyond Talking](https://arxiv.org/html/2403.19467v1)

§3.3 因式分解让 speaker 读两路历史，listener 还读同刻 speaker token，先后依赖不等两路真正同时独立生成。§5.9 在 HoCo 移除自链或双方链的对照中出现动作分布/协调退化，但听者、代价和真实交互都依这套语料与量尺；不等部署时接受真实对方反馈或真实同步。

### [Detecting Image Attribution](https://arxiv.org/html/2403.19653v1)

§4–5 对预先确定的生成器集合测试图像来源读出和不同表示的差异；分开模型分类、移出训练支持时是否可靠、以及独立 provenance 验证。局部试验能表明 attribution 可能利用多个层级的信息，不能代替可审计来源、合法所有权或真实运行的误报率。只保防御测量边界，不列可用来绕过检测的变换、参数或操作流程。

### [GaussianCube](https://arxiv.org/html/2403.19655v1)

§3.1 在点高斯拟合时固定数量但允许稠密化与 prune 后再按最优传输排入规则体素栅格，生成网络因而看到结构化张量。§4 表2/4 分别测拟合与 3D 生成，并显示一开始把点锚定网格（即便加可学习偏移）退化；格式规整不等无信息损失或持久动态 world state。只限静态 ShapeNet/OmniObject3D 数据和本表示成本。

### [xFormers v0.0.25.post1 release](https://github.com/facebookresearch/xformers/releases/tag/v0.0.25.post1)

[官方 changelog](https://github.com/facebookresearch/xformers/blob/main/CHANGELOG.md)与精确 tag 说明，变化为预编译二进制 wheels 要求 PyTorch 2.2.2；这是制品兼容输入，非 API 新增或同窗重新发布 2:4 sparse kernel。GitHub release 原始事件在北京时间 03-29；[PyPI 最早 wheel 上传](https://pypi.org/pypi/xformers/0.0.25.post1/json)已入下一日。同一版本号不使事件时钟或 CUDA/平台 ABI、源码构建、轮子安装和运行性能彼此代签。没有安装、运行或 benchmark 复现，仅报告版本事实。

### [Pairwise Ranking Prompting 修订](https://arxiv.org/html/2306.17563v2)

v2 §4 表1；对 v1 精确同表。RankT5 T5-3B 的 TREC-DL19 NDCG@10 从 71.22 改为 72.95，在这张表反超原先略优的 FLAN-UL2 PRP 结果；其他同任务列有修正。只改变指定 benchmark/配置的比较，不否定成对方法本身，也不能移作 RAG 的下游准确率。原事件为 2023-06 预印本，本窗只认纠错。

### [A Comprehensive Study of Knowledge Editing 修订](https://arxiv.org/html/2401.01286v4)

v4 §4 表4 把全量 FT 换成不同更新范围的 FT-M，给出多组编辑成功/迁移/locality 数据，亦改部分 MEND 数据；ZsRE locality 的 0.31 与 89.78 跨不同方法，不是同法提速或复现。表5 已移除旧 FT 行，五次连续编辑的通用能力结果不能作为 FT-M 合格证。当前 abs 关于 v5 的 EasyEdit bug 为后窗，不追溯至本次。本窗只采用评估身份修订，旧初版不重入。

### [Detoxifying Large Language Models 修订](https://arxiv.org/html/2403.14472v2)

v2 §3 表1、§4 表3–4 对照 v1：表1 的 LLaMA2-7B-Chat DINM 四类泛化均值 DG-Avg 为 86.74，而旧表混合平均是 88.59；单例指标 DS 在传统方法的另一表中剥离，拿它与编辑器同一列排序不可比。v2 的消融表仍呈现包含 DS 的 Avg 一列，其中相同案例是 88.59，不与 86.74 拼用。不展开危险输入或绕过，只保比较范围；不得以数值当安全保证。原 v1 为上一个公告周，本窗不搬日期。

### [RouterBench 修订](https://arxiv.org/html/2403.12031v2)

v1 §5.4 将路由器与 Zero Router 写为相当，并写 cascade 在这组欠佳；v2 同节图6改为更高并删去该结论，仍保持 70/30 训练/评价划分，这不是独立复制或可核统计显著性。不能把该图与 v1 的差额/解释混用。它不改变主机制：固定响应回放、后验 oracle、实测路由与端到端成本不同。可定点追溯 [首审](../20/README.md)。

### [Boosting Latent Diffusion with Flow Matching 修订](https://arxiv.org/html/2312.07360v2)

v2 §4.2 表1 为 LAION 5k、1024² 下的 CFM（Euler 40 次求值）与 LCM-LoRA SDXL（4 采样步）补不同条件比较。作者表中，SD1.5+CFM 从 256² 起的单图耗时低于 LCM-LoRA SDXL，从 512² 起则翻转，较高起始分辨率的局部 FID 更好。不能把差距归因单一 solver；所比基座与质量不同，该表也不足以外推到固定并发/SLO，故不引用倍率。§4.5 再区分潜域插值与经 autoencoder 的像素上采样。仍是 v1 的低分辨率生成→上采样主线，不将 v2 归为初创或重算全篇。

### [TimeChat 修订](https://arxiv.org/html/2312.02051v2)

v2 §4.5 表5 将同任务监督过的 TimeChat 与各任务专用模型分开比较，三轮微调的通用模型在列示部分条件实质低于专用系统，训练轮数不一致且专用目标不同，不能由领先旧零样本对照判通用模型替换专用路径。去时间戳编码及滑窗聚合的消融仍系 v1 时间表示机制，不冒当天新架构。

### [Investigating Emergent Audio Classification 修订](https://arxiv.org/html/2311.09363v2)

v2 新增 §4.5 的有监督适配与 §5.6 Clotho-AQA 是/否子集，按三评委多数或全票区分。Whisper 无音输入在该划分的值略高于未校准有音，prior matching 同样不必改善；不把零样本判别一律称为利用了音轨，也不证明所有识别任务都不用音。V1 出现的音频分类不重报；这里仅新增独立通道对照和适用域。

### [LLMRefine 修订](https://arxiv.org/html/2311.09336v2)

v2 §5.1 给 span precision/recall/F1 与真人评级相关性等元评测，表3 区分无定位或粗粒反馈同类基线。所用定位器由各语言/任务训练，相关性、字面重合、最终翻译与摘要的各任务收益不互相替代，更多轮还改变调用费。这些对照收窄 v1 的‘有细反馈就改好’解释，不新增复写机制或线上效果背书。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- [R-DPO 2403.19159](https://arxiv.org/html/2403.19159v1)：当日 arXiv 公告直接可核，但可读的 [同名 OpenReview PDF](https://openreview.net/pdf?id=woNxawXPQw) 存在可能较早同核心正文线索；发现日期提示不等公开日期。论坛返回验证页、API 两入口 403，检索未取到真实公开元数据。需要匿名访问可读的首份同稿公开 note 的 `pdate`/readers 证据，或带出版时间的作者归档正文，才能定点决定首公开归属；当日不列候选，不采用 v1 式(7)–(8) 符号不一致的直接配方。
- [Meta G-HOP](https://ai.meta.com/research/publications/g-hop-generative-hand-object-prior-for-interaction-reconstruction-and-grasp-synthesis/)：机构页署 03-29 而 CDN 全稿不可回放，作者项目无最早公众可读时钟；4 月 arXiv 与 CVPR 正式版不补印当窗正文。取得机构页面所链接的完整当窗版本及公开日期记录、或明确早稿日期才能重开本家族。另缺 Meta、Z.ai 的普通论文历史日期过滤/可带时区的分日期索引，分别回 §2 的 Research/官方日期结果，不复扫所有公开目录。
- [DeepSeek](https://www.deepseek.com/)、[Kimi](https://platform.kimi.com/blog)、[ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog) 各缺足够覆盖 2024-03-29 的官方历史技术页/API 或可定位日期的作者原附件，组织库、域名限定查漏未取得当日增量原件；[Seed 公告目录](https://seed.bytedance.com/en/public_papers)需同窗含条目状态的官方分页/API 或可复验对应归档（论文 47/52、研究 2/31 不声明全）。到材料后只重开该源的 03-29 和其关联家族。
- 腾讯混元与用户指定的 OpenReview 条目保留暂停边界；仅新授权可重开，不把它们当零命中，不另找等价代取版本。

后窗线索，不阻塞当窗： [Gecko](https://arxiv.org/abs/2403.20327) 的 arXiv 正文见 2024-04-01 官方 New，仅在取得实际公开的独立早期作者正文时回修归属；不把 DeepMind 页面索引署日 03-29 或提交时钟当首次正文。xFormers wheel 上传 2024-03-30 可在其真实报告日按需检查，不改本日 GitHub release 归属。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

独立复核覆盖 14 项每日入口、实际触发的正文/发布和全部 47 项候选；原榜逐 ID 对照得 37 New、8 Replacement 且无重复。检查各项原文定位、对照和处置，以及错误/安全信号；分层抽检专用机器人课程、医疗领域、推荐、无比较文档集、许可与复刊，不把整榜当逐条队列。GraspXL 缺乏可分离的 VLA/World Model 设计增量，已回发现记录；LISA 均值小订正不影响原判断，不重列。确认 RankT5 排序翻转、DINM 分母分离、RouterBench 新旧表述与知识编辑方法替换，未把它们推广为通用效能或安全保证。xFormers 的 release 与次日 wheel 保持各自时点，Voice Engine 只采受限预览事实。Ch24、Ch74 实际书稿由 `mar30` 按精确 v1 独立写后复核，回查 owner 与正文一致。V3、链接与空白检查通过；仍保留 §5 所列外部证据缺口。
