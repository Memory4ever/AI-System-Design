# Daily Research — 2025-03-01

**规范：** V3
**窗口：** 2025-02-28 ～ 2025-02-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T09:36:14+08:00

## 1. 结论

已恢复当日 CS 公告：477 New、54 Cross、339 Replacement，共 870 个身份，是发现入口分母而非候选分母。132 个候选家族（50 项深入、82 项标准）完成相应审阅和 Books 处置：14 项整合至 12 章，19 项已有覆盖，99 项仅留日报。候选不包含 §5 隔离的外部线索。已通过独立写后核验的 Books 差额：训练流水线改变计算图、MoE 计算通信的双向切分、预切分边界、稀疏选择器坐标、配比与实际消费、共享存储接口、生成各阶段的状态责任等，具体位置见 §3。检索缩短草稿上下文和改变验收分布是两个决定，后者可能使原目标分布的保证失效。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS 返回的日期切片](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点)（1434 项，取 02-25～03-02 邻界）加模型、API 记录；发布直播确证 GPT-4.5 落窗 | 已检查 | 卡片 RSS 是作者提取、非独立复取；未建立第二个本窗事件 |
| SRC-ANTHROPIC | [官方 Research、Newsroom 与分栏的实查记录](../_sources/daily-20250301/SOURCES_A.md#anthropic-历史分栏补核)；[独立续页](../_sources/daily-20250301/INDEPENDENT_DAY.md#清稿日级复核)覆盖 Engineering（03-20／01-06）和现行 Alignment（03-13／02-25） | 受阻 | 上述目录已检查到跨窗的相邻条目；仅独立 Alignment Science 月档两篇具名材料的北京时间发布日期未决，详 §5 |
| SRC-GOOGLE-AI | [DeepMind Publications p3、Blog p8 与 Google 研究 Blog 2/3 月档](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点)；目标日具名 GAP 是显示几何研究 | 受阻 | Google Research 日级 Publications 档当前只见按年；需有日期和范围的原目录 |
| SRC-META-AI | [官方 p8–10、Blog p6 及 FAIR 具名原件](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点)；可靠性同核 v2 已在 02-06 | 受阻 | 搜索结果混排，不能替代连续日档；需同期官方目录或回放 |
| SRC-QWEN | [Blog p3–4、Publication 及官方模型发布记录](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点)，02-25 和 03-06 为临近已核 Blog 边界 | 已检查 | 当窗未见应入选事件；不主张所有外部制品零命中 |
| SRC-DEEPSEEK | [Open Infra Day 4/5/6、API 更新与 Day 5 两个具名制品](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点)；3FS 入选，smallpond 只支撑共享排序实测 | 已检查 | X/REST 403 未重试；官方开源索引、可见 issue 和固定提交支撑本次事件 |
| SRC-MOONSHOT | [Kimi Blog 02-19/03-03 邻界与 MoBA/Moonlight 官方历史](../_sources/daily-20250301/SOURCES_A.md#七个来源的实际检查与停止点) | 受阻 | Moonlight UTC 12–15 点四档完整解析，未命中同一 SHA/PDF 的公开事件；不是从未公开的证明，详 §5 |
| SRC-TENCENT-HUNYUAN | 既有用户停查；未访问、未替代 | 受阻 | 只在用户解停后重开 |
| SRC-ZAI | [官方 Research 两页、News 日期跳跃及发布说明、官仓具名补检](../_sources/daily-20250301/SOURCES_B.md#来源覆盖与停点)；Research p2 停在 12-07 | 受阻 | 旧 Research 目标日切片未恢复；需 2～3 月带边界的官方档 |
| SRC-BYTEDANCE-SEED | [2025 年官方 Publications 和 Blog 分页](../_sources/daily-20250301/SOURCES_B.md#seed目录核验与-flexprefill)；目录当日仅 FlexPrefill，Blog 无当日条目 | 受阻 | 同核早稿已公开，02-28 修改信号需两份精确正文才可辨重要修订 |
| SRC-BAIDU-ERNIE | [现站 18 卡、06-30 同期旧 Blog 回放、千帆 2025-02 月表与官仓](../_sources/daily-20250301/SOURCES_B.md#来源覆盖与停点)；千帆当月表停在 02-27 | 受阻 | 旧论文/报道历史切片及 02-28 定档原帖未恢复；定档本身不是技术增量 |
| SRC-XIAOMI-MIMO | [小米一季度官方披露与作者制品](../_sources/daily-20250301/SOURCES_B.md#来源覆盖与停点)；注册来源所对应的首个公开 MiMo 项目 2025-04 发布 | 不适用 | 仅判断该公开项目当时未推出 |
| SRC-MINIMAX | [当日 Image-01 官宣、中文 News 窗前后快照及当前目录补检](../_sources/daily-20250301/SOURCES_B.md#minimaximage-01)；官宣未过贡献门槛 | 受阻 | 主目录近年迁移，未恢复完整当日段；不以单份公告证明无遗漏 |
| SRC-ARXIV | [目标日官方原榜](../_sources/daily-20250301/ARXIV_DISCOVERY.md)及[非作者原榜复取](../_sources/daily-20250301/INDEPENDENT.md)；按主题筛原榜、去重、处置相关题摘和具名修订 | 已检查 | 870 是原榜去重身份，不是应读全文数；个别早期载体和版本差额仍隔离于 §5，不承诺绝对无遗漏；未用 Catchup |
| SRC-OPENREVIEW | 仅按具名早件线索查 [DiffuSearch](../_sources/daily-20250301/ARXIV_AUTHOR_B.md#具名日期与范围边界)、[FlexPrefill](../_sources/daily-20250301/SOURCES_B.md#flexprefill事件分离)及[有实质差异信号的修订](../_sources/daily-20250301/ARXIV_REPLACEMENTS.md#优先项修订证据)；不扩大到会议全站 | 受阻 | 部分主题页或早稿历史校验挑战；目前可读的成稿不能证明更早版本已含同一变化 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SkipPipe v1](https://arxiv.org/html/2502.19913v1) | 2025-02-28 | 跳过真正的模型 stage 后另做逐微批路径调度，区别于普通 pipeline 时间重排；3+2+2=7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 改变精确求值与更新目标的替代分支](../../../../books/part-04-training-system/38-pipeline-parallel.md#改变精确求值与更新目标的替代分支) |
| [Lookahead Limitation v1](https://arxiv.org/html/2502.19981v1) | 2025-02-28 | 以多操作数的进位切片检验单步低位启发式失效；2+2+2=6 | 标准完成 | 仅报告：不能把局部探针和行为切片写成通用架构下界 |
| [RAPID v1](https://arxiv.org/html/2502.20330v1) | 2025-02-28 | 短检索上下文可给草稿省访存，但调整验收分布不能自动保证原目标 exact，固定 v1 有反例；3+2+3=8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48 放宽接受的过量质量](../../../../books/part-05-inference-system/48-speculative-decoding.md#L1282) |
| [GPT-4.5 Research Preview](https://openai.com/index/introducing-gpt-4-5/) | 2025-02-28 | 同一次模型发布的静态事实问答、推理与工程任务出现反排序，不可用一个评价指标或 scaling 维度代替；2+2+2=6 | 标准完成 | 仅报告：跨模型发布对照没有控制训练和推理预算 |
| [DeepSeek 3FS Day 5](https://github.com/deepseek-ai/open-infra-index#day-5---3fs-thruster-for-all-deepseek-data-access) | 2025-02-28 | 把独立 RDMA/SSD 数据路径给通用 FUSE 与异步批量读取两个入口，要求按取数场景独立验收；2+3+2=7 | 深入完成 | 整合：`PLATFORM-FOUNDATIONS` [Ch57 三平面与两种读口](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane) |
| [MixTraining v1](https://arxiv.org/html/2502.19513v1#S2) | 2025-02-28 | 分离 SSL/SL 的中间插入混合样本/目标并共用主干前向，改变小视觉模型的阶段过渡与成本核算；2+2+2=6 | 标准完成 | 仅报告：小视觉负载证据，不改 LLM 阶段结论 |
| [Stay Focused v1](https://arxiv.org/html/2502.19559v1#S3) | 2025-02-28 | 增加辩论轮次不保证提高任务表现；用轮间质量退步和恢复定义可观察的失败，再以独立检测和反馈干预；3+2+2=7 | 深入完成 | 整合：`AGENT-MULTI-AGENT` [Ch82 意见更新](../../../../books/part-07-agent/82-multi-agent.md#意见更新候选选择与外置信念) |
| [Learned Viability Filters v1](https://arxiv.org/html/2502.19564v1#S4) | 2025-02-28 | plausible trajectory 不等于给定控制器可完成；用可学习的后验可行性读出筛候选，将约束从逐步指导移到候选评估；2+2+2=6 | 标准完成 | 仅报告：模拟的特定 controller 基线与约束 |
| [LORENZA v1](https://arxiv.org/html/2502.19571v1#S3) | 2025-02-28 | 对原本双反传的 SAM，用零阶估计替代上升梯度并在低秩状态中更新完整权重，需比较总前向成本与优化器驻留；2+2+3=7 | 深入完成 | 仅报告：特定随机扰动与低秩状态的组合；Ch28 的逐任务差分和预算要求已在，不由小尺度组合修改优化选择 |
| [ProtoFM v1](https://arxiv.org/html/2502.19577v1#S3) | 2025-02-28 | 冻结视觉 backbone 后以原型 head 构造可解释路由，用反事实部件评估检验解释不是仅“看起来合理”；2+1+2=5 | 标准完成 | 仅报告：部件可干预的视觉分类协议，非通用忠实性 |
| [RAMEN v1](https://arxiv.org/html/2502.19592v1#S4) | 2025-02-28 | 允许神经地图在邻居快照过期时继续本地更新，按参数不确定性加权共识；2+2+2=6 | 标准完成 | 仅报告：静态数据重放中的地图优化，非生产通信保证 |
| [Self-rewarding correction v1](https://arxiv.org/html/2502.19613v1#S3) | 2025-02-28 | 把自检/修订/停止同时纳入 SFT 轨迹和规则验收 RL，使外部奖励可从在线时移走而非从训练移走；2+2+3=7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 训练判据与运行期反馈分开](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值) |
| [Mixture of Opinions v1](https://arxiv.org/html/2502.19622v1#S2) | 2025-02-28 | 较弱模型不是只供投票，强模型可训练为读取并区别使用其数学候选；2+1+2=5 | 标准完成 | 仅报告：仍在推理消费辅助意见，预算未配平 |
| [HALO v1](https://arxiv.org/html/2502.19662v1#S3) | 2025-02-28 | 位宽之外以目标 MAC 的建模时序约束选择码值及 DVFS 档位；2+3+2=7 | 深入完成 | 仅报告：码值时序依赖特定可变时序电路，模拟证据不改写面向现用 GPU kernel 的规则 |
| [Investigating Neurons and Heads for Typographical Errors v1](https://arxiv.org/html/2502.19669v1#S4) | 2025-02-28 | 干预支持局部/全局上下文的拼写恢复依赖不同深度、且涉入一般理解；不能拿单神经元标签当独立功能；2+2+2=6 | 标准完成 | 仅报告：特定拼写/词识别探针 |
| [FOReCAst v1](https://arxiv.org/html/2502.19676v1#S3) | 2025-02-28 | 为预测真假、时间和量值分配不同正确性与分布评分，不用正确率或信心一个数字覆盖；2+2+2=6 | 标准完成 | 仅报告：评估特定题型及答案解析 |
| [M-LLM Based Video Frame Selection v1](https://arxiv.org/html/2502.19680v1#S3) | 2025-02-28 | 用逐帧空间信号与候选字幕的跨帧信号训练轻选择器，再为冻结视频 reader 分配有限输入帧；2+2+2=6 | 标准完成 | 仅报告：固定帧预算下准确率，非服务加速保证 |
| [Listwise Distillation v1](https://arxiv.org/html/2502.19712v1#S3) | 2025-02-28 | 专域适配中，硬负例 InfoNCE 可能毁掉第一阶段召回；Listwise 教师分布在有用时可挽回，但教师误差成为上游瓶颈；3+2+2=7 | 深入完成 | 整合：`AGENT-RAG` [Ch76 首阶段召回](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查) |
| [R1-T1 v1](https://arxiv.org/html/2502.19735v1#S3) | 2025-02-28 | 分别考察模板微调与受约束的翻译 RL，评价未训语向和普通多语能力，防止只看目标语向；2+1+2=5 | 标准完成 | 仅报告：静态翻译，不推广到临床/法律场景 |
| [HaLoRA v1](https://arxiv.org/html/2502.19747v1#S3) | 2025-02-28 | 把固定底座与可训练增量放在不同 CIM 存储，再用理想与噪声分支联合适配；2+3+2=7 | 深入完成 | 仅报告：模拟的混合介质给出不合并的局部理由，未取得真实装置或独立部署成本证据 |
| [EdiText v1](https://arxiv.org/html/2502.19765v1#S3) | 2025-02-28 | 把扩散文本编辑强度拆成初始扰动与参考 latent 停止供给的时点两个旋钮，用改动幅度和属性达成共同验收；2+2+2=6 | 标准完成 | 仅报告：只取静态良性情感编辑对照 |
| [InPK v1](https://arxiv.org/html/2502.19777v1#S3) | 2025-02-28 | 类别描述不只拼到输入，逐层参与 prompt 状态并通过投影对齐视觉分支；2+1+2=5 | 标准完成 | 仅报告：特定 CLIP 的 base-to-novel 适配 |
| [#175 Mixtera v1](https://arxiv.org/html/2502.19790v1) | 2025-02-28 | 在 loader 与 trainer 之间区分配比目标和实际消费，在域耗尽时测量重分配；3+2+2=7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 Data Control Plane](../../../../books/part-04-training-system/27-data.md#静态-mixture-到版本化-data-control-plane) |
| [#189 Comet v1](https://arxiv.org/html/2502.19811v1) | 2025-02-28 | 按消费者依赖选择 MoE dispatch 和 combine 的两种 tile 切分轴；3+2+2=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Token Dispatch Contract](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract) |
| [#211 RingAda v1](https://arxiv.org/html/2502.19864v1) | 2025-02-28 | 冻结前段时反传只跨确有更新责任的 stages；2+2+2=6 | 标准完成 | 仅报告：固定轮次和窄 mBERT 台架 |
| [#228 Order-Centric Augmentation v1](https://arxiv.org/html/2502.19907v1) | 2025-02-28 | 分别干预独立前提的排列和依赖拓扑允许的解答顺序；2+2+2=6 | 标准完成 | 仅报告：依赖抽取与逻辑任务的局部对照 |
| [#259 Do Sparse Autoencoders Generalize? v1](https://arxiv.org/html/2502.19964v1) | 2025-02-28 | 分开测量 SAE 可答性读出的域内选择和迁移能力；2+2+2=6 | 标准完成 | 仅报告：不能从单任务探针读出通用拒答机制 |
| [#311 Collab-Overcooked v1](https://arxiv.org/html/2502.20073v1) | 2025-02-28 | 为有不同权限的协作者分开测量行动交接、过程进度与成功；2+2+2=6 | 标准完成 | 仅报告：受控游戏中的多个量尺 |
| [#333 Concise Reasoning v1](https://arxiv.org/html/2502.20122v1) | 2025-02-28 | 用提示改变自生成候选分布，再挑简洁的可验证解而非截断既有解；2+2+2=6 | 标准完成 | 仅报告：受测数学设置不等同部署成本 |
| [#205 ConvCodeWorld v1](https://arxiv.org/html/2502.19852v1) | 2025-02-28 | 用固定多轮日志近似动态代码任务，同时显式区分自选轨迹；2+2+2=6 | 标准完成 | 仅报告：参考模型与模拟反馈限制排名替代 |
| [#227 Optimus-2 v1](https://arxiv.org/html/2502.19902v1) | 2025-02-28 | 将规划子目标和历史行为表征交给分工不同的决策层；2+2+2=6 | 标准完成 | 仅报告：Minecraft 仿真与教师限制 |
| [#235 Meta-Reasoner v1](https://arxiv.org/html/2502.19918v1) | 2025-02-28 | 独立报告任务进展和控制器策略选择，揭示二者各自的成本；2+2+2=6 | 标准完成 | 仅报告：不支持以自评进度普遍停机 |
| [#278 Joint Fusion and Encoding v1](https://arxiv.org/html/2502.20008v1) | 2025-02-28 | 在单条多模态输入内部早融合、仍独立编码查询和候选；2+2+2=6 | 标准完成 | 仅报告：局部检索对照不能把提升归于一个因素 |
| [#293 AsymLoRA v1](https://arxiv.org/html/2502.20035v1) | 2025-02-28 | 联合训练共享输入低秩因子，再按任务或专家选择独立输出因子；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 共享哪些方向，哪些系数保持独立](../../../../books/part-04-training-system/30-lora.md#共享哪些方向哪些系数保持独立) |
| [#312 GPU Frequency Switching Latency v1](https://arxiv.org/html/2502.20075v1) | 2025-02-28 | 对起末档位分别测量 GPU 切频直至稳定的延迟；2+2+2=6 | 标准完成 | 仅报告：微基准不定义某个线上调度默认阈值 |
| [#336 FlexiDiT v1](https://arxiv.org/html/2502.20126v1) | 2025-02-28 | 共享去噪网络的可变 patch 粒度让单步预算成为独立调度维；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Diffusion](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态) |
| [#339 Finite State Automata Inside Transformers with Chain-of-Thought v1](https://arxiv.org/html/2502.20129v1) | 2025-02-28 | 群任务把 scratchpad 的状态表征和长度外推分开验收；2+1+3=6 | 标准完成 | 仅报告：Ch8 已区分中间状态可读、被使用与可靠外推；受控实例不升级此结论 |
| [#356 Accelerating Model-Based Reinforcement Learning with State-Space World Models v1](https://arxiv.org/html/2502.20168v1) | 2025-02-28 | S5 scan 解共知序列的模型训练串行，训练特权低维目标不改变部署输入权限；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 可推进状态](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#空间时间与历史怎样共同构成可推进状态) |
| [#361 An Extensive Evaluation of PDDL Capabilities v1](https://arxiv.org/html/2502.20175v1) | 2025-02-28 | 在动作、问题和 plan 层拆零样本 PDDL 的语法、可解性及语义正确；2+2+2=6 | 标准完成 | 已有覆盖：AGENT-PLANNING [Ch79 可行性检查](../../../../books/part-07-agent/79-planning.md#把可行性检查交给明确的模型与求解器) |
| [#367 TianJi v1](https://arxiv.org/html/2502.20190v1) | 2025-02-28 | 用生产/消费匹配控制解耦采样的新鲜度，展示吞吐和达阈时间可显著分叉；3+2+2=7 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36 异步训练](../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership) |
| [#388 Attention Distillation v1](https://arxiv.org/html/2502.20235v1) | 2025-02-28 | 把跨图 attention 输出作拟合目标，经 latent 梯度施加参考外观约束；2+2+2=6 | 标准完成 | 仅报告：方法例，不新增对任意生成器成立的可控性规则 |
| [#390 FineReason v1](https://arxiv.org/html/2502.20238v1) | 2025-02-28 | 可执行解树分别判定状态还能否求解及下一步是否合法；2+2+2=6 | 标准完成 | 仅报告：受控过程评测正例，不以单个训练设置改写能力定律 |
| [#398 HVS 对照 v1](https://arxiv.org/html/2502.20256v1) | 2025-02-28 | 45 个模型的人类心理物理对照发现低层表征不与高层迁移能力等价；2+1+2=5 | 标准完成 | 仅报告：受控 encoder readout 特异诊断，不外推人类等价 |
| [#399 Broken Telephone v1](https://arxiv.org/html/2502.20258v1) | 2025-02-28 | 固定起点对照多轮回译重写，测出后继模型只消费前轮输出的内容漂移；2+2+2=6 | 标准完成 | 仅报告：作为 AGENT-CONTEXT 的受控例，不独证所有多 Agent 链 |
| [#401 VVO v1](https://arxiv.org/html/2502.20263v1) | 2025-02-28 | 区分给 slot 输入提供物体偏置与给 reconstruction target 去纹理噪声；2+2+2=6 | 标准完成 | 仅报告：离散目标并不单独保证持久物体 ID |
| [#403 LAAT v1](https://arxiv.org/html/2502.20268v1) | 2025-02-28 | 用黑箱教师的全局归因作小模型残差风险之外的正则，而非蒸馏输出标签；2+1+2=5 | 标准完成 | 仅报告：收益受有意义表字段与教师先验质量约束 |
| [#410 Conformal Tail Risk Control v1](https://arxiv.org/html/2502.20285v1) | 2025-02-28 | 理论上以人评损失定义总体尾险、让自动评分器只做筛选；实验以半合成代理作对照；3+2+2=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 有限样本与尾部](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#有限样本的统计保证必须匹配函数类尾部与比较人口) |
| [#415 Judge a Book v1](https://arxiv.org/html/2502.20295v1) | 2025-02-28 | 用整本文字加极少视觉锚点降低多页 OCR 后处理开销，将跨页共享特征作为可测假设；2+2+2=6 | 标准完成 | 仅报告：稀疏视觉输入的条件性工程样例 |
| [#434 Emergent Symbolic Mechanisms v1](https://arxiv.org/html/2502.20332v1) | 2025-02-28 | 对同构换词的短规则给出角色抽取、模式归纳、具体词回填的可干预分解；3+1+3=7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 临时绑定与两输入关系](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#当前示例怎样形成可读取的临时关联) |
| [#442 SAELing v1](https://arxiv.org/html/2502.20344v1) | 2025-02-28 | 用最小对照/反事实以及双向干预，分开 SAE 可读性与输出可控性；2+1+3=6 | 标准完成 | 已有覆盖：WORLDVIEW-REPRESENTATION [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [#461 PhantomWiki v1](https://arxiv.org/html/2502.20377v1) | 2025-02-28 | 降低实例泄漏的动态生成与可执行真值允许分扫资料体量、题目逻辑难度和检索预算；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 动态基准与真值](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#dynamic-benchmark-是一条持续运行的生命周期) |
| [#463 MAV v1](https://arxiv.org/html/2502.20379v1) | 2025-02-28 | 固定候选生成后可另扩审查维度，二值批准聚合使异质验证者可以比较；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 多条件验证与预算](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值) |
| [#477 Sim-to-Real Dexterous Manipulation v1](https://arxiv.org/html/2502.20396v1) | 2025-02-28 | 合成任务细分专家再蒸馏共同策略，分离环境拟合、探索、视觉接口三种瓶颈；2+2+2=6 | 标准完成 | 仅报告：任务依赖消融，不作为真实设备可靠性证书 |
| [#215 C-Drag v1](https://arxiv.org/html/2502.19868v1) | 2025-02-28 | 分别预测指定对象和受影响对象的移动，并对整体运动单独评估；2+2+2=6 | 标准完成 | 仅报告：受限二维条件生成，不是物理正确性或控制保证 |
| [#216 MMKE-Bench v1](https://arxiv.org/html/2502.19870v1) | 2025-02-28 | 将指定编辑命中、局部保持、变体传播与组合使用独立验收；2+2+2=6 | 标准完成 | 仅报告：受测视觉模型和静态合成评价无真实写入或授权结论 |
| [#315 LongRoPE2 v1](https://arxiv.org/html/2502.20082v1) | 2025-02-28 | 按可验证长窗任务搜索旋转尺度，再用双尺度训练联合约束短窗保持；3+2+2=7 | 深入完成 | 仅报告：受测尺度搜索和长短窗配方，Ch22 不由局部指标更新长短窗选型规则 |
| [#770 Native Sparse Attention v2](https://arxiv.org/html/2502.11089v2#S3.SS3) | 2025-02-28 | 重要修订，不重复评分：纠正压缩打分支持集与重叠块聚合方向，换算出的候选块排序可变 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 可训练稀疏选择器](../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件) |
| [#406 Tokenizer Training Data v1](https://arxiv.org/html/2502.20273v1) | 2025-02-28 | 语料规模–词表稳定性的反例把分词数据投资与预切分可行空间分开；3+1+3=7 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 预切分边界](../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界) |
| [#423 FlexVAR v1](https://arxiv.org/html/2502.20313v1) | 2025-02-28 | 将 scale-wise AR 的输出改为每尺度完整 latent，不隐式持有 residual 链；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 尺度 AR](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置) |
| [#429 UniTok v1](https://arxiv.org/html/2502.20321v1) | 2025-02-28 | 用可分码本隔离表示容量瓶颈与生成/理解目标冲突；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 统一 Visual Tokenizer](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任) |
| [#439 Thinking Slow, Fast v1](https://arxiv.org/html/2502.20339v1) | 2025-02-28 | 固定采样条数的较差学生可以在部分等时预算反超教师；3+2+2=7 | 深入完成 | 仅报告：微基准换算未计预填充、选择和排队，不作真实等墙钟扩候选证据 |
| [#459 When does a predictor know its own loss? v1](https://arxiv.org/html/2502.20375v1) | 2025-02-28 | 把超过 self-entropy 的损失预测优势与可访问特征下的校准违例联系起来；3+1+3=7 | 深入完成 | 仅报告：分类校准诊断的有限理论例，不把已定函数类推广到生成或所有评估决策 |
| [#464 µCode v1](https://arxiv.org/html/2502.20380v1) | 2025-02-28 | 整段可覆写且存在一步恢复的静态生成中，单步监督可训练多轮修复；3+2+2=7 | 深入完成 | 仅报告：受影响理论印式保留争议，静态可覆写任务实证不改变一般闭环恢复规则 |
| [#470 xAR v1](https://arxiv.org/html/2502.20388v1) | 2025-02-28 | 将 AR 因子、连续条件采样与历史噪声训练拆成三个设计轴；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 分组依赖](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖) |
| [#87 OpenVLA-OFT v1](https://arxiv.org/html/2502.19645v1#S5) | 2025-02-28 | 连续动作头、并行生成与动作块分别作用于控制查询的时间和可交付动作量；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 动作块的时间契约](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) |
| [#609 BoA v2](https://arxiv.org/html/2406.13474v2) | 2025-02-28 | 重要修订，不重复评分：同一旋转配置下替换低比特整数赋值目标，并把离线校准计时独立核对 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 变换与共享轴](../../../../books/part-05-inference-system/49-tensorrt-llm.md#变换与-scale-范围不能独立于共享轴选择) |
| [#680 PyramidDrop v2](https://arxiv.org/html/2410.17247v2) | 2025-02-28 | 重要修订，不重复评分：增加三视频集上的外挂裁剪、重新训练与切分层次反侧 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 共享图和输入残差](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享计算图输入残差与角色身份) |
| [#705 Bag of Design Choices v2](https://arxiv.org/html/2411.10781v2) | 2025-02-28 | 重要修订，不重复评分：在自回归提交下检验不依赖 inversion 的采样修改，明确哪些不能照搬 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Objective 与 Commit Policy](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成范式差异要拆成-objective-与-commit-policy) |
| [#712 MALT v2](https://arxiv.org/html/2412.01928v2) | 2025-02-28 | 重要修订，不重复评分：固定拓扑替换某角色 checkpoint、删除角色和双向纠错统计分证 | 深入完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 角色与训练时钟](../../../../books/part-07-agent/82-multi-agent.md#角色拓扑与训练时钟是两份状态) |
| [#337 SoRFT v1](https://arxiv.org/html/2502.20127v1) | 2025-02-28 | 良性维护任务的分级定位与编辑可分别产生拒绝采样及 PPO 监督；2+2+2=6 | 标准完成 | 仅报告：训练可得的匹配标签不是质量或安全真值 |
| [#343 SALF-CBM v1](https://arxiv.org/html/2502.20134v1) | 2025-02-28 | 空间化 concept bottleneck 让区域与概念共同成为可修改输入；2+1+2=5 | 标准完成 | 仅报告：仅对新增瓶颈的决策归因有效 |
| [#353 Open-MeDe v1](https://arxiv.org/html/2502.20158v1) | 2025-02-28 | 开放类别之外替换场景，暴露静态视觉捷径并对照跨批优化；2+2+2=6 | 标准完成 | 仅报告：场景替换是局部诊断，非任意视频上的 debias 保证 |
| [#354 Gradient-Guided Annealing v1](https://arxiv.org/html/2502.20162v1) | 2025-02-28 | 把多训练域梯度方向冲突及干预时点单独作为域外泛化变量；2+1+2=5 | 标准完成 | 仅报告：依赖已知分域及局部优化设置 |
| [#359 Dream Engine v1](https://arxiv.org/html/2502.20172v1) | 2025-02-28 | 将多模态编码器 hidden state 对齐成 DiT 的交错条件，而非将图翻成文字；2+2+2=6 | 标准完成 | 仅报告：未建立交错多图约束的一般满足条件 |
| [#365 LATA v1](https://arxiv.org/html/2502.20186v1) | 2025-02-28 | 用共享 instruction delta 作分层任务向量的筛选参照；2+2+2=6 | 标准完成 | 仅报告：参数效果非表征分离证明或机器遗忘凭证 |
| [#389 Teasing Apart Architecture and Initial Weights v1](https://arxiv.org/html/2502.20237v1) | 2025-02-28 | 对四类架构显式改变初始化，展示架构排序能变而远 OOD 仍失效；2+1+3=6 | 标准完成 | 仅报告：受控归纳偏置读口，不改跨域泛化的一般结论 |
| [#409 Evaluating Human Trust in LLM-Based Planners v1](https://arxiv.org/html/2502.20284v1) | 2025-02-28 | 静态 PDDL 场景中检验主观信任与识别错误，解释与 refine 可影响不同量；2+1+2=5 | 标准完成 | 仅报告：小样本，不给生产验收标准 |
| [#420 Mobius v1](https://arxiv.org/html/2502.20307v1) | 2025-02-28 | 用循环 latent 与移窗推理改变祖先关系，不用特训模型也能施加首尾连续目标；2+2+2=6 | 标准完成 | 仅报告：环形窗口不构成任意长全局运动一致性 |
| [#425 LangProBe v1](https://arxiv.org/html/2502.20315v1) | 2025-02-28 | 在 workflow 架构、编译式 prompt 优化与底模之间做交叉对照，发现不存在统一最优；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 Release 与 Optimization](../../../../books/part-07-agent/81-workflow.md#release-与-optimization-必须共享-workflow-identity) |
| [#427 MoR v1](https://arxiv.org/html/2502.20317v1) | 2025-02-28 | 让图边与文本匹配在每一 hop 互补，并让路径而非只节点进入排序；2+2+2=6 | 标准完成 | 仅报告：结构文本混合在具类型图的局部加强 |
| [#440 SRPL v1](https://arxiv.org/html/2502.20341v1) | 2025-02-28 | 模拟中将状态条件风险作为策略输入，测出收益/违反约束的分叉及远期风险盲点；2+2+2=6 | 标准完成 | 仅报告：只供安全监控设计，不代替约束执行 |
| [#450 Creativity Understanding Gap v1](https://arxiv.org/html/2502.20356v1) | 2025-02-28 | 同一排序里以真实人群偏好训练对照 persona 提示，显示代理无法等价；2+1+2=5 | 标准完成 | 仅报告：人群/任务特异的负面结果 |
| [#458 Manually Bridged Diffusion Models v1](https://arxiv.org/html/2502.20371v1) | 2025-02-28 | 用可微距离构造并组合 bridge，区分渐近约束与有限步生成合规；3+1+3=7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 可行性与条件分布](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#观测可行性与条件分布不能由同一投影代替) |
| [#471 LIFT-GS v1](https://arxiv.org/html/2502.20389v1) | 2025-02-28 | 用可微重投影把易得 2D 弱监督汇入共享 3D 对象表示；2+2+3=7 | 深入完成 | 仅报告：回投影的弱监督属于多视图一致性的受限实现，不为三维几何真值背书 |
| [#472 InterMimic v1](https://arxiv.org/html/2502.20390v1) | 2025-02-28 | 先以模拟教师修复不一致的 MoCap，再统一蒸馏与 RL 解决教师冲突；2+2+2=6 | 标准完成 | 仅报告：不把仿真动作泛化当真实控制能力 |
| [#473 Point Policy v1](https://arxiv.org/html/2502.20391v1) | 2025-02-28 | 用关键点作离线视频观察和机器人目标的共享接口，显式承担跟踪误差；2+2+2=6 | 标准完成 | 仅报告：有限形态与静态场景实例 |
| [#476 R2-T2 v1](https://arxiv.org/html/2502.20395v1) | 2025-02-28 | 借验证通过的近邻校正冻结视觉 MoE 的融合权重，把路由变成请求时可适配状态；3+2+2=7 | 深入完成 | 仅报告：视觉近邻更新未取得真实服务预算、漂移和隔离成本对照 |
| [#514 UniCodec v1](https://arxiv.org/html/2502.20067v1) | 2025-02-28 | 一层离散码通过分区与路由兼顾异质音频及下游 AR token 接口；3+2+2=7 | 深入完成 | 仅报告：单层分区码本的音频实例，已有容量、码单位与消费者验收规则，不由混域单例修改 |
| [TransVDM v1](https://arxiv.org/html/2502.19454v1#S3) | 2025-02-28 | 在预训练 RGB 视频扩散的潜空间携带 alpha，并给前景运动独立约束，不再把透明度仅交给事后抠像；2+1+2=5 | 标准完成 | 仅报告：专用 RGBA 生成 |
| [On the Interpolation Effect of Score Smoothing v1](https://arxiv.org/html/2502.19499v1#S3) | 2025-02-28 | 将“能生成训练样本之外的点”拆为平滑后留在训练子空间的插值、与离开子空间的泛化；2+1+3=6 | 标准完成 | 仅报告：可解子空间模型的机制证据 |
| [Winning Big with Small Models v1](https://arxiv.org/html/2502.19545v1#S3) | 2025-02-28 | 对有检索材料的静态 QA，自训练不必因 teacher 较弱而恶化事实性；2+1+2=5 | 标准完成 | 仅报告：一个手册的问答风险和反馈质量 |
| [Distill Not Only Data but Also Rewards v1](https://arxiv.org/html/2502.19557v1#S3) | 2025-02-28 | 蒸馏除了复制 teacher 解答，还能用 teacher/student 样本的结构训练 reward 再迭代；2+2+2=6 | 标准完成 | 仅报告：有可核对目标答案任务 |
| [Atlas v1](https://arxiv.org/html/2502.19567v1#S4) | 2025-02-28 | 在训练及模型转换时生成可验证 provenance，和事后补签拆开；2+2+2=6 | 深入完成 | 仅报告：防御原型与可信边界，不给安全认证 |
| [NeoBERT v1](https://arxiv.org/html/2502.19587v1#S4) | 2025-02-28 | 在统一 encoder 适配协议拆解预训练数据、序列 packing、tokenizer 与深宽比，decoder 默认选项并非可无损迁移；2+2+2=6 | 标准完成 | 仅报告：实验系谱，有路径依赖 |
| [ProADA v1](https://arxiv.org/html/2502.19610v1#S4) | 2025-02-28 | 不把缺失用户状态直接猜成结论；生成程序读结构化断点，用未知字段选择询问并追踪完成；2+2+2=6 | 标准完成 | 仅报告：离线模拟，不作行政或医疗资格判断 |
| [Variation Matters v1](https://arxiv.org/html/2502.19657v1#S5) | 2025-02-28 | 把 NAS 无训练 proxy 的 seed/batch 方差由取均值的噪声变成参与搜索的随机排序信号；2+1+2=5 | 标准完成 | 仅报告：离线经典搜索空间 |
| [Old Experience Helps v1](https://arxiv.org/pdf/2502.19679v1) | 2025-02-28 | 正确的 LLM 标签也可能随等义位置扰动改变，建议准确率与同例稳定性分验；2+2+2=6 | 标准完成 | 仅报告：只取静态标注评估设计，不取科学应用 |
| [GRACE v1](https://arxiv.org/html/2502.19684v1#S3) | 2025-02-28 | 随线索逐步到达测作答、置信和停止时机，并以同协议人类作参照；2+2+2=6 | 标准完成 | 仅报告：Quiz Bowl 计分与参赛者约束 |
| [XCOMPS v1](https://arxiv.org/html/2502.19737v1) | 2025-02-28 | 按同概念/近邻干扰同时比较显式回答、概率与内部 probe，三种“知道”并不等价；2+1+2=5 | 标准完成 | 仅报告：多语题译与代理测量 |
| [Beneath the Surface v1](https://arxiv.org/html/2502.19749v1#S3) | 2025-02-28 | 显式公平评估不能覆盖隐含语义偏见，用静态 HBB 与公开基准并行测；2+1+2=5 | 标准完成 | 仅报告：测试协议，不给普遍公平保证 |
| [Learning with Exact Invariances v1](https://arxiv.org/html/2502.19758v1#S4) | 2025-02-28 | 在可访问精确对称几何的 kernel 回归中将不变性要求改写为谱约束，不必把近似数据增强当唯一选择；2+1+3=6 | 标准完成 | 仅报告：oracle 设定，非神经网通用算法 |
| [ContextDialog v1](https://arxiv.org/html/2502.19759v1#S3) | 2025-02-28 | 同内容跨 speech/text 评记忆；外部检索成功不保证语音 reader 会利用；2+2+2=6 | 标准完成 | 仅报告：静态语音上下文测试 |
| [Do RALMs Adapt to Varying User Needs? v1](https://arxiv.org/html/2502.19779v1#S3) | 2025-02-28 | 让 context-only、context-first、memory-first 各有评价目标并与冲突、无关、匹配证据交叉；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 参数先验与 Context 服从](../../../../books/part-07-agent/76-rag.md#参数先验与-context-服从是可控取舍不是真值裁决) |
| [ICL with Hypothesis-Class Guidance v1](https://arxiv.org/html/2502.19787v1#S3) | 2025-02-28 | 合成 ICL 先给假设类定义，显式指令与例子从同一输入中分开控制；2+2+2=6 | 标准完成 | 仅报告：离散合成任务非自然指令推理 |
| [#372 Granite Embedding technical disclosure v1](https://arxiv.org/html/2502.20204v1) | 2025-02-28 | 新技术报告披露相似度蒸馏及稀疏词权约束；不重复计早已发布的模型；2+2+2=6 | 标准完成 | 仅报告：训练路径和评测人口多变，不替代通用表示或检索选型 |
| [#355 SDM v1](https://arxiv.org/html/2502.20167v1) | 2025-02-28 | 将训练近邻一致性、距离与 margin 分别用作选收的校准输入，按类核覆盖；3+2+2=7 | 深入完成 | 仅报告：拒绝率可清空选收人口，有限分类实验不证明开放生成或一般风险受控 |
| [#234 ViSA v1](https://arxiv.org/html/2502.19917v1) | 2025-02-28 | 先查图像信息，再筛文本与图文关联，拆开数据质量代理；2+2+2=6 | 标准完成 | 仅报告：不是等样本、等 token 的保留率结论 |
| [#240 DiffCSS v1](https://arxiv.org/html/2502.19924v1) | 2025-02-28 | 将历史条件韵律的生成和语音内容的交付作为两层评价；2+2+2=6 | 标准完成 | 仅报告：局部英语对话韵律结果不改变流式语音部署规则 |
| [#241 IDS v1](https://arxiv.org/html/2502.19930v1) | 2025-02-28 | 在受测图像编辑中分开源背景保留与文本目标符合；2+1+2=5 | 标准完成 | 仅报告：固定编辑器的局部取舍，非等时收益 |
| [#252 GeoEdit v1](https://arxiv.org/html/2502.19953v1) | 2025-02-28 | 按旧新更新关系选择不同的编辑方向，再分验旧内容与新答案；2+2+2=6 | 标准完成 | 仅报告：角度不拥有事实权威，静态编辑不等删除 |
| [#269 PerMU v1（防御测量）](https://arxiv.org/html/2502.19982v1#S4.T4) | 2025-02-28 | 固定合成数据分布下，残余匹配与保留效用不能互相代理；2+2+2=6 | 标准完成 | 仅报告：只采防御性聚合对照，不支持实际删除或通用隐私保证 |
| [#323 Specialist–MLLM REC extension v1](https://arxiv.org/html/2502.20104v1) | 2025-02-28 | 新增候选框受限定位，使正例选中与无目标拒答出现反向变化；2+2+2=6 | 标准完成 | 仅报告：仅收本版扩展；既有评价已拆候选覆盖和拒答 |
| [#391 GreenDFL v1](https://arxiv.org/html/2502.20242v1) | 2025-02-28 | 按训练/通信/聚合分账后再选择联邦参与者，避免用通信量代理总能耗；2+2+2=6 | 标准完成 | 仅报告：以硬件参数/利用率估算，非大模型训练实测 |
| [#400 Deep Tabular Methods with Temporal Shift v1](https://arxiv.org/html/2502.20260v1) | 2025-02-28 | 拆出模型选择时的训练滞后与验证偏差，显示随机划分可与严格未来测试并存；2+2+2=6 | 标准完成 | 仅报告：表格专用周期先验，保存测试时间边界 |
| [#426 NOMAE v1](https://arxiv.org/html/2502.20316v1) | 2025-02-28 | 指出 decoder 的占用泄漏来源，以可见 voxel 的固定局部邻域重建稀疏多尺度目标；2+2+2=6 | 标准完成 | 仅报告：点云预训练具体证据，不推到所有离散序列 |
| [#430 ARTalk v1](https://arxiv.org/html/2502.20323v1) | 2025-02-28 | 不同时间尺度的运动量化让语音到运动生成能用因果块调度；2+2+2=6 | 标准完成 | 仅报告：面部动画局部机制，不授身份仿冒或服务 SLO |
| [#455 Tactile Sensing v1](https://arxiv.org/html/2502.20367v1) | 2025-02-28 | 受控视觉误差下精细触觉不必优于简洁接触摘要；2+1+2=5 | 标准完成 | 仅报告：两指范围及训练算法依赖 |
| [#460 Tight Inversion v1](https://arxiv.org/pdf/2502.20376v1) | 2025-02-28 | 把反演条件的贴合程度作为保真–可编辑性独立轴，支持图像强度可调；2+2+2=6 | 标准完成 | 仅报告：文本/图像 edit 指标与场景有限 |
| [#462 EDGS v1](https://arxiv.org/html/2502.20378v1) | 2025-02-28 | 稀疏时变 mask 将确定的静态属性与每帧重算属性拆开；2+2+2=6 | 标准完成 | 仅报告：重建资产运行时取舍，不是 World Model 行动预测 |
| [#466 Physics-Driven Data Generation v1](https://arxiv.org/html/2502.20382v1) | 2025-02-28 | 用示范缩小物理生成搜索、另做可行性修正，而非直接重放跨形态位姿；2+2+2=6 | 标准完成 | 仅报告：有限状态策略与示范支持域 |
| [#475 MuCIL v1](https://arxiv.org/html/2502.20393v1) | 2025-02-28 | 连续学习把类、概念与关系保真分开，类别不忘不代表概念关系不坏；2+1+3=6 | 标准完成 | 仅报告：小型视觉 continual-learning 的局部结构反例 |
| [#611 CodeRAG-Bench v2](https://arxiv.org/html/2406.14497v2#S3) | 2025-02-28 | 重要修订，不重复评分：增加同 GPT-4o 的 oracle 对照及低频库子集，反侧在全量与子集不同 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 先确定检索域](../../../../books/part-07-agent/76-rag.md#先确定检索域与信息需求再改变查询表达) |
| [#679 ETHIC v2](https://arxiv.org/html/2410.16848v2#S5.SS4) | 2025-02-28 | 重要修订，不重复评分：新增输出重复的独立计量，输入覆盖率不代表可读输出 | 深入完成 | 仅报告：重复率是特定任务、分母和打分的对照 |
| [#714 Relign v2](https://arxiv.org/html/2412.04141v2#S4.SS4) | 2025-02-28 | 重要修订，不重复评分：新增数据量与模型规模对照，调用通过与工具/答案幻觉分开量 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 真实入口与执行反馈](../../../../books/part-07-agent/78-tool-calling.md#文档承诺必须回到真实入口与执行反馈) |
| [#854 High-dimensional Analysis of Distillation v2](https://arxiv.org/html/2410.18837v2#S3) | 2025-02-28 | 重要修订，不重复评分：新增欠参线性风险下的负边界，约束有偏代理较优的适用范围 | 深入完成 | 仅报告：线性生成、协方差与渐近假设不成为 LLM 蒸馏配方 |
| [#542 Preconditioned Diffusion Sampling v3](https://arxiv.org/html/2302.06504v3) | 2025-02-28 | 重要修订，不重复评分：增加不同采样预算下的 COCO 对照，低预算与高预算效果幅度不等 | 深入完成 | 仅报告：受测旧骨干与采样预算，不推速度或条件语义 |
| [#662 Training-free Diffusion Alignment v2](https://arxiv.org/html/2410.05760v2) | 2025-02-28 | 重要修订，不重复评分：新增同组选优按调用量和真实时间的双计量，配置排名反转 | 深入完成 | 仅报告：只取常规图像质量的受限计时 |
| [#681 FreCaS v2](https://arxiv.org/html/2410.18410v2) | 2025-02-28 | 重要修订，不重复评分：增加频率级联和另训超分对照，按提示和同提示采样分开测波动 | 深入完成 | 仅报告：增量是比较方案及方差，不替换一般生成接口 |
| [#699 REMIX v2](https://arxiv.org/html/2411.07175v2) | 2025-02-28 | 重要修订，不重复评分：新增同阶段保留对照，实际混入旧数据与近似参数或行为约束不等价 | 深入完成 | 仅报告：受测保留质量差异不是固定混比或正则淘汰建议 |
| [#729 Generative Evaluation v3](https://arxiv.org/html/2412.14340v3) | 2025-02-28 | 重要修订，不重复评分：增加有限样本和错位分布反例，Density 接近 1 不等于无偏生成 | 深入完成 | 仅报告：不替换 Ch66 的任务与表示选择原则 |
| [#851 Endogeneity v2](https://arxiv.org/html/2410.01265v2#A3.SS2) | 2025-02-28 | 重要修订，不重复评分：在已知两层梯度算式加入显式正则并改变收敛条件 | 深入完成 | 仅报告：构造证明表示能力，不是实际训练或识别保证 |
| [#14 Human-rights response parity v1](https://arxiv.org/html/2502.19463v1) | 2025-02-28 | 把未明确认可、已认可但同时引入相反观点分开测，单一合规问答可漏后一类；2+1+2=5 | 标准完成 | 仅报告：静态规范性任务的防御诊断，不是一般模型公平结论 |

## 4. 证据与知识整合

### [GPT-4.5 Research Preview](https://openai.com/index/introducing-gpt-4-5/)

以[官方发布直播](https://www.youtube.com/watch?v=cfRYp0nItZ8)的 `startTimestamp`（BJT 02-28 03:55:21）归属模型公开披露事件；System Card RSS 日期不是直播日期，不单计。公告将静态事实问答、推理与工程任务分列，不同任务上的模型排序不完全一致。不是同模型、同训练与部署预算对照；不能归因“训练时 scale 总是压过测试时 scale”。[Ch7 已分开选择训练和部署计算](../../../../books/part-01-worldview/07-scaling-law.md#把训练配置与部署期计算一起选择)，不改书。[来源与读口](../_sources/daily-20250301/SOURCES_A.md#gpt-45-research-preview发布事件2025-02-28-bjt)。

### [DeepSeek 3FS Day 5](https://github.com/deepseek-ai/open-infra-index#day-5---3fs-thruster-for-all-deepseek-data-access)

官方 Day 5 日期和公开 [issue #1](https://github.com/deepseek-ai/3FS/issues/1) 的可见时间落窗。从[当日固定 commit](https://github.com/deepseek-ai/3FS/blob/c450ee0cf7b422c53337d585a314c7a6b66405ff/docs/design_notes.md)取客户端直连数据链、FUSE 与原生异步零拷贝、事务元数据；底层读写语义不能替代 checkpoint 事务。README 的 6.6 TiB/s 为 180 存储节点与 500+ 客户端的聚合读压测；3.66 TiB/min 为另一组 25 存储/50 计算节点的 110.5 TiB GraySort；KV 峰值约 40 GiB/s 是当时最忙单客户端而非全体，见[维护者后续口径澄清](https://github.com/deepseek-ai/3FS/issues/109)。没有匹配 KV 请求分布、线上尾延迟或共租户隔离，不能由这些指标推出 SLO；当窗 smallpond 同作业只作共享读写路径证据，不重计。技术家族已有 2024 Fire-Flyer 论文，本次按开放实现与实测披露处理。[精确读口与限制](../_sources/daily-20250301/SOURCES_A.md#3fs--smallpond同次-day-5-两个制品2025-02-28-bjt)。

### [MixTraining v1](https://arxiv.org/html/2502.19513v1#S2)

§2.2、Alg. 1、式 (2)–(3)：在独立 SSL 和 SL 阶段之间，把两种样本混合并用同一主干读出做重建与分类，不只是轮流运行两个全流程。§3.1–3.3、图 1、表 1–5：ViT-Tiny/深度 2 MAE decoder，SSL+SL 与 SL-only 对照，固定机器、四种 seed，主实验原两阶段各 100 epoch、混合比例和损失权重均为 0.5。作者在全量 TinyImageNet 报相对 SSL+SL +8.81 个百分点、1.29× 总训练时间改善；多任务只在 4/5 数据比例中提高平均准确率，混合比越大也不一定更准。两种头、样本混合和梯度都计费，非等总 FLOPs 的因果隔离，额外算力/规模外延无证。TMLR 同题稿见[官方期刊 2025-09-21 公开摘要](https://groups.google.com/g/tmlr-announce-weekly/c/SHIxLIuLARM)，不是更早来源；当窗日期复用 R 的 DataCite 正控。仅报告，`TRAIN-PRETRAINING` 不据此改 LLM 的阶段边界。

### [Stay Focused v1](https://arxiv.org/html/2502.19559v1#S3)

§3 式 (1)–(3) 先定义相邻轮任务分数差，再分辨一度退步与终局恢复；不是语义偏题的无阈值客观标注。§4–5、表 1/3/4：三角色、十个静态任务、三轮实验重复，不同任务使用不同指标；ETPC 88.6% 的样本在讨论中出现漂移，其中 19.8% 恢复，表 1 是该总体与分母。8 位专家看漂移轮与上轮，常见类别包括停滞、低质量反馈及不清楚；只能说明所读片段。MMLU-Pro 上的 judge 是 oracle 标签的代理，图 4 所示干预把 373 个案例中的漂移数从 36 降至 25，约 31% 是相对原 36 个漂移案例减少的比例，不是总体正确率增加 31 pp；口径受评测指标、部分文本小改动、局部上下文以及额外 70B judge 前向约束。长对话、不同模型/任务/角色重验。EACL 正式稿为后来同族，不反向引用其修改。

已整合至 [`AGENT-MULTI-AGENT` 意见更新](../../../../books/part-07-agent/82-multi-agent.md#意见更新候选选择与外置信念)：既有论述比较协调净收益；新增以 round-indexed 任务指标独立记录首退、恢复、终值，在线代理不得作 gold；预算不足时保单代理或独立选择器。保留更多轮本有机会引入新信息的条件，不把 v1 的任务漂移率通用化。

### [Learned Viability Filters v1](https://arxiv.org/html/2502.19564v1#S4)

§4–6：扩散只从成功窗提案，filter 在模拟 rollout 的失败信号上估计指定低层 controller 是否还能持续完成计划；离线和在线 filter 的候选分布不同。§7.2–7.3 表 1–3：障碍半径 1.0 m，20 episode × 5 trials，blind 0.11、导引 0.64、在线 filter 0.99 平均成功率；单样本导引 0.387 s，filter 候选 100/200/400 对应 0.105/0.111/0.123 s，是作者批处理协议而非逐样本等预算。离线障碍集难采、无显式探索、结果绑定同一训练环境和低层控制器；学得的阈值及多个 filter 的组合均不是硬约束证明。仅报告，定位 `MULTIMODAL-EMBODIED-VLA` 的提案与控制接口，不取实机或安全保证。

### [LORENZA v1](https://arxiv.org/html/2502.19571v1#S3)

§3.1/3.3 Alg. 1/3：用随机方向的损失差分估计 SAM 的上升方向，扰动点算一次梯度，仍有额外前向；用随机 range finder/低秩投影保持 Adam 状态小，并逐层回写到完整权重，不是 LoRA 冻结基座或无需训练状态。Theorem 3.1 与 App. A 的收敛对象是平滑非凸目标、适当小或衰减扰动等假设下的驻点量，不证明泛化或任意 rank；低秩误差与方向估计方差仍在。§4 表 2–5：H200 上 C4 的 LLaMA 族，Table 3 的 350M 档 PPL 为 LORENZA 18.87、GaLore 18.95、Full-Rank 18.80；LORENZA/GaLore 的表中状态/内存口径为 1.24G/1.22G；1B 后续任务并非该对照；7B 是 120K 步、rank 256 和 8-bit 优化器另设；RoBERTa/GLUE 个别指标并非均增。PPL/内存代理不是吞吐或整机峰值，计入扰动前向、投影刷新、额外通信与分布外回归。仅报告，参照 [`TRAIN-PRETRAINING` 低秩预训练验收](../../../../books/part-04-training-system/28-pretraining.md#low-rank-pretraining-不能只用-perplexity-验收)：新增替换上升梯度的计算账单，不替代 GaLore/Adam 对照，也不归入 LoRA 写回 adapter 的机制。

### [ProtoFM v1](https://arxiv.org/html/2502.19577v1#S3)

§3–4、表 1–2 及 §4.3：冻结视觉特征器（DINOv2 ViT-B/14 或 OpenCLIP ViT-L）训练轻原型 head，预测分解为部件贡献；FunnyBirds 用可操控部件检查正确性、完整性、对比性，而不是以示例热图检查。作者报平均 explainability mX=0.92，且有人看起来可解释的 PIP-Net 在 target sensitivity 上为零；这不是与人类一致率或自然图像因果忠实率。原型/距离表征与生成部件标签限制可解释性，分类精度也不是每套对照全胜；排除该论文的领域医疗切片。TMLR 公开正文 [YyA51ekcQo](https://openreview.net/pdf?id=YyA51ekcQo) 标 2025-09，未发现可确定更早的同核公开稿；匿名稿的上传时间不是公共可见证据。仅报告。

### [RAMEN v1](https://arxiv.org/html/2502.19592v1#S4)

§IV-A/B 式 (10)–(14)：网络中断不等于停止优化；本地保留最近邻居快照，快照越旧影响越低，梯度历史给参数级近似不确定性，再由加权 C-ADMM 求局部共识。§V-A、图 3–6 以固定采集 RGB-D 数据重放比较 DiNNO，在原文 ScanNet scene0000、50% 通信成功示例中 RAMEN 重建较完整；证据不是任意网络连通性下的共识证明，过期权重不能凭空补齐尚未看到的区域，也有额外记录与同步开销。不消费 §V-B 实机结果或 RSS 后版；仅报告，机制归 `MULTIMODAL-WORLD-MODELS` 的共享表征边界，不引申 LLM Agent 状态已提交。

### [Self-rewarding correction v1](https://arxiv.org/html/2502.19613v1#S3)

§3 表 2/3、§4 表 4 和图 1、§5：先用顺序拒绝采样把解答、自评、修订与结束串成最多两轮的训练轨迹，每道基础题最多留一路；再用已知答案规则给 PPO/多轮 DPO 提供反馈，不等于真正无 verifier 训练。Qwen2.5-Math-7B-base 与 Llama-3-8B-it 等数学静态测试中，未训练的自发修订会损害最终正确率；规则 RL 后的终值提升主要来自首轮更强，修错率并非同步增加；需分验正确→错误和错误→正确，表 4 又排除了无自评格式的少数样本。额外 tokens 仍付费，§5 中 Llama-3 的采样数因任务变化（MATH 1.65、GSM8K 1.25/轨迹），不可宣称一致低延迟或取代独立审计。

已有覆盖：[`AGENT-REFLECTION`](../../../../books/part-07-agent/80-reflection.md#feedback-来源决定价值)已用 ReLook 等区分离线可核训练判据与线上可得反馈；自检和停止能由同一生成器提出，不等于它能验证外部事实或授权高风险执行。固定 v1 未建立新的长期设计边界。

### [Mixture of Opinions v1](https://arxiv.org/html/2502.19622v1#S2)

§2–3 表 1–2、§4/限制：标注数学训练样本附辅助模型的答案和推理，主模型学会消费意见而非只学一条标准输出；Phi-3-medium-4k、Llama-3.1-8B 在 GSM8K、AQuA-RAT、MATH 与 SFT、few-shot、MoA 比较。Ablation 去全部意见会掉分，移除最弱 Mistral 的三列读数均小幅下降、幅度不等，不能据此推断所有任务都受益；answer-only 对照显示解释文本有时有益但同时增加 context。推理仍调用模型生成意见，训练和在线预算都不是纯单模型 SFT 的等量替换。仅报告，不泛化到无辅助模型推理、其他任务或“模型越弱越有用”。

### [HALO v1](https://arxiv.org/html/2502.19662v1#S3)

§II–III、图 2、表 I：先区分少量异常及敏感权重，再让低敏组选择具特定组合电路延迟的有限码值，按布局/硬件映射相应 DVFS 档。贡献是码值、tile 和电路时钟域共同约束，而不是所有 INT4 运算的数据相关耗时。§IV.A–E、表 II/图 7–12：LLAMA2/OPT 在 C4/WikiText2 以 PPL 对 RTN、SmoothQuant、FP16/WxA8；22nm SystemVerilog 综合带寄生和自建 systolic 模拟，GPU 为基于 2080 Ti 的 AccelSim 加能耗模型。Systolic 的低位宽对照能耗可比其方案更低，GPU 模拟 W8A8 是最低归一化能耗；不能把摘要的 270%/51% 写成实卡、TPU 部署或通用同质量结论。校准、例外值、tile 粒度与切频、布局及所有内存层计费；未得可用批量/并发/SLO，不补造。

仅报告，参照 [`INFER-TENSORRT-LLM` 量化为什么不自动带来加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)：现文已有位宽、布局、kernel 消费及整体测速；增量仅是在时序可建模且域可切频的硬件上，同位宽下码值集合也进入成本函数。后发 AAAI 版本只作家族确认，不代替 v1。

### [Investigating Neurons and Heads for Typographical Errors v1](https://arxiv.org/html/2502.19669v1#S4)

§3–6 表 1/3、图 5：合成拼写扰动输入，按 clean/typo 激活差和注意力分布标记候选部件，在词识别及上下文设置做消融并对比随机部件。作者在 Llama/Gemma/Qwen 家族观察到命中部件消融比随机更损 typo 切片，也可能损 clean/一般语义任务；附录表 6 部分随机与定点注意力头干预都使准确率近崩，不能说选定部件总比随机更关键。消融显示在这份任务/选择器下的依赖，不证明独占充分性、唯一功能或自然 typo/多语言均成立。版本同题正式 EMNLP 2025 晚于窗。仅报告，`WORLDVIEW-REPRESENTATION` 不固化神经元身份。

### [FOReCAst v1](https://arxiv.org/html/2502.19676v1#S3)

§2–5 表 2/4/7/8：带结算结果的真实问题分为布尔、时间、数值，分别评真假与 Brier、点预测误差及分布 CRPS；§5 的基线使用 1-shot 和从 logits 派生的信心，聚合表另比较最高信心与其他策略。最高信心不天然等于更校准，三种类型的误差/评测人口不同，不能用一个混合百分数替代；模型可能已见后来结算，问题筛选、知识截止、输出解析和时间截断都需另控。Cambridge 归档的正式题名带 Introducing，属同族晚版本。仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。

### [M-LLM Based Video Frame Selection v1](https://arxiv.org/html/2502.19680v1#S3)

§3 方法与 §4 表 1–3/长视频实验：空间伪标签看单帧，时间伪标签让更大 LLM 比较候选的有序字幕；训练轻选择器，冻结 PLLaVA、LLaVA-NeXT-Video、Idefics、Qwen2-VL 等 reader；同 reader 的输入帧数相同，和 uniform 比较 ActivityNet-QA（GPT-3.5 judge）及 NExT-QA/EgoSchema（选择准确率），不把两种指标混合。候选初筛若漏帧、字幕丢掉顺序或视觉细节，选择器无法修复；视频解码、候选编码和选帧推理不能从 reader frame count 抹掉，标签生产另计，无实测服务 SLO。CVPR 作者版晚于窗；仅报告，owner `MULTIMODAL-REPRESENTATION`。

### [Listwise Distillation v1](https://arxiv.org/html/2502.19712v1#S3)

§3 表 1：RankT5-3B 先在 BGE 的 top-100 上确认对具体域有增量；这也限定教师能看见的 relevant 文档。§3–4 表 2/3：同基础 BGE/GTE/Arctic 等，比较 InfoNCE、listwise 与组合；如表 3 BGE 的 FiQA nDCG@10 40.6→39.5（contrastive）或 44.8（listwise），Recall@100 74.2→70.7 或 75.9。对未监督 E5，contrastive 并非同方向；GTE、FiQA、部分弱教师域有反退，不能把平均结果写成所有任务提升。§4 表 4/5 的合成 query 人口/类型控制（56K 子集与人工近似配平）比全合成组更适合作归因；少数任务真人 query 仍有优势。排序教师不等 relevance 真值；重建索引、成对/列表标注和回归成本不能归零，也不证明最终答案更准。

已整合至 [`AGENT-RAG` 效用监督后的首阶段召回](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查)：现段是 reader-based utility 到 ANN；新增的是“专域继续训练可能反退”的受限实证、教师先过目标域重排正控、弱教师或 baseline 已域适配时回退。不要把文本 relevance 与 reader utility 合成一个标签。

### [R1-T1 v1](https://arxiv.org/html/2502.19735v1#S3)

§3–4 表 1–3 与多语能力对照：人工归纳六类翻译推理，目标用规则/质量反馈加 KL 约束，Qwen2.5-7B 的静态 FLORES-101 比较 base、Instruct、R1 distill 及多语衍生；分已训/未训语言，报告方向性效果，不给每个方向都优。§4 的重合检查不等消除语料污染，自动翻译评价和普通多语 QA 不能代专家意义保持，也没有等长生成/等在线成本的归因。仅报告，候选贡献在训练-验收设计，不取领域法律、医疗应用或由此证明系统不遗忘。

### [HaLoRA v1](https://arxiv.org/html/2502.19747v1#S3)

§III-B/C 图 2、式 (10) 及随后训练损失：RRAM CIM 放固定底座，SRAM CIM 放可更新 adapter 和适合的动态算子；模拟块内参数噪声，并以理想读出及带噪读出对齐来适配 adapter，推导忽略小学习率下的二阶更新项，不能作为设备免测保证。§IV 表 II、图 3：LLaMA 3.2 1B/3B、六项常识题、块状 Gaussian 注噪与 vanilla LoRA；同强度 0.02 注噪时，Table II 的原 LoRA 1B 从 62.3 降至 40.4（21.9 pp，与正文 21.7 不符），3B 从 80.7 降至 64.9（15.8 pp）；仅采用表中原值，受测最优改善不是每个噪声水平的保底，正则过强或训练/测试噪声失配也可反退。作者做的是噪声模拟，不是混合芯片实测，不能据此报能效、吞吐或漂移寿命。

仅报告，参照 [`TRAIN-LORA`](../../../../books/part-04-training-system/30-lora.md)：保留常规可合并 LoRA；新增 fixed/noisy backbone 与 writable/clean adapter 不宜先合并再部署的条件分支，独立版本化设备噪声、映射和 clean/noisy 回归。代价为额外训练路径与不同内存域接口；非指定 CIM 不改变通用布置。

### [EdiText v1](https://arxiv.org/html/2502.19765v1#S3)

§3、§4、§5 表 3/限制：对已训练可属性条件生成的连续 embedding diffusion，SDEdit 式控制影响可动范围，自条件参考的保持程度控制较细编辑；单独或串用两者。只核 Enron 良性语气/情感切片，和 ParaGuide 及 Qwen2.5-0.5B-Instruct 对照，Hamming 与属性分类分开；调参引起的范围变宽不等于语义保真，文本原意、分类器误差、长度与迭代成本都需另验。不采其他敏感方向或无验证 backbone 普适；正式 ACL 版较晚。仅报告，`MULTIMODAL-GENERATIVE-PARADIGMS` 的扩散文本控制实例。

### [InPK v1](https://arxiv.org/html/2502.19777v1#S3)

§3.2 在 CLIP 的文本 prompt 用 LLM 生成类属性，初始化并在多层反复融入属性，引入 text-to-vision projection；L1 正则保留类名语义参考，不把共享属性当无冲突标签。§4 表 1–4 对 CoOp/CoCoOp/TCP，11 个数据集，分 base/novel 与调和均值；4-shot few-shot 和 ImageNet 16-shot → 10 目标域是不同协议，平均最佳不等每数据集最佳。描述生成、额外可训练投影与推理 prompt 成本，不能把提升全归初始化或外推全 VLM/开放生成。仅报告，owner `MULTIMODAL-REPRESENTATION`。

### [#175 Mixtera v1](https://arxiv.org/html/2502.19790v1)

v1 §4–5、§6.1/6.3。用只读 metadata query 和带配方身份的 chunk 将存量语料、采样分布和 loader 局部处理分开。不是替换存储或让 trainer 对配比反传。The Pile 241M 样本上，查询 29 s、建索引 18 s，首次额外 checkpoint 序列化可达 13 min；单 node 4×GH200 的 162M/FSDP BF16 对照，随机定位的低 worker 反侧和 4+ worker 近似同速均保留，扩展 256 GPU 的条件不含 PP/TP。超大语料不是超大受测模型。ADO 配方和数据面能力是两条证据：小模型最终点不一致，图 6 中 Books3 耗尽后用 best-effort 再分配；需要同时记 requested 与实际消费，不拿请求的 token 配比签实际数据血缘或普适收敛。ETH 记录明确链接同一 DOI 且显示无时刻 Date 02-27，不能把它自动认作独立更早正文。

### [#189 Comet v1](https://arxiv.org/html/2502.19811v1)

§2.2、§3.1–3.2/Figs. 4–6：dispatch→GroupGEMM 按可独立消费的 token 行组织 tile，在远端请求进行时先用本地就绪输入；GroupGEMM→combine 沿独立输出列切，待该列所需 experts 输出齐便归并和发送，不能用某个 expert 完成代所有 top-k 已就绪。CTA 分工使 NVSHMEM 处理通信而不把长延迟远读塞进计算管线，仍付 buffer/排序/资源争用。§5.1–5.3 的 8×H100 80 GB/NVLink，Fig. 9 针对 Mixtral、Qwen2-MoE、Phi-3.5-MoE 的受测前向运行；Attention 在对照间相同，论文所报相对四项基线延迟少 31.8–44.4%，FasterMoE 只支持 EP。不能将 MoE 层或前向倍率当长程训练、线上生成、跨节点 SLO 或普遍正确性验证。通用 CTA/融合不是精确 MoE 两侧轴的实验证据。

### [#211 RingAda v1](https://arxiv.org/html/2502.19864v1)

§III–IV/Fig. 3：在同一 ring 依次转运 activation，由当前拥有数据的起点算 loss；adapter 前段冻结时反传可在最早需更新的 stage 停止，冻结部分可以分开排前向，仍受正在更新的 stage 的数据/版本约束。作者以 mBERT/SQuAD 与 RTX3090 四次运行、trace-based 设备和网络模拟比较环形方案；模拟不是已部署的移动设备群。只有固定轮次的冻结分支减少相应反向，不是省去 encoder forward、所有传输或一般无陈旧性保证。留作 [Ch38 流水与状态](../../../../books/part-04-training-system/38-pipeline-parallel.md#异步-pipeline去掉-bubble-会把成本移到参数版本) 的局部案例。

### [#228 Order-Centric Augmentation v1](https://arxiv.org/html/2502.19907v1)

§§4–6、Tables 1/2/4 分开打乱独立前提和按生成的依赖 DAG 重排解答。LLaMA3-8B-Instruct 的 RuleTaker shuffled test 中 Vanilla SFT 68.65% 对前提增强 80.15%；答题步骤的比较另选 CoT SFT（78.80% 对 82.70%）。FOLIO 的同底座 DAG 76.85% 对随机打乱步骤 69.21%（shuffled test），但 LogicNLI 的随机臂和组合增强不总与同方向。新增样本量、自动抽取依赖、四轮全参数训练和任务内划分限制因果及迁移；不同的合法排序不是新增证据，也不由形式化外观保证推理忠实。

### [#259 Do Sparse Autoencoders Generalize? v1](https://arxiv.org/html/2502.19964v1)

§3–4/Figs. 2–6：Gemma 2 IT 固定 131K 宽 SAE，取第 20/31 层末 token。在 SQuAD 约 2K 平衡样本上找 1-sparse feature，用 residual 线性探针对照，再查不同可答/不可答人口。合并 feature 增强域内表现时 OOD 不一定超过最佳单 feature，换用 BoolQ 训练可让迁移大幅变差；其中负样本生成方式只代表一种不可答。部分域内本来有可用 feature，不等标准搜索会找出可迁移者。仅对读出能力与评估迁移提出反证，不从单任务 probe 证明或否定真实拒答机制；[Ch5 已区分表征读出和使用](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)。

### [#311 Collab-Overcooked v1](https://arxiv.org/html/2502.20073v1)

v1 §§3–5/Table 2、Fig. 3：两个角色行动权限不同，必须互相提供资源，分开观察协作发起/响应、成功率与进度。10 个基础模型，30 任务、6 层难度，每任务重复 10 次；GPT-4o Level 1 成功/进度 94.00/85.92，Level 5 2.00/29.13。两个量尺不能相加；难度变化也同时改变最小动作与步数，很难单独归因于语言沟通，闭源 API 与开源 vLLM 不是等预算扩模实验。不能把新版的模型组、外部 leaderboard 或最终合作得分当生产授权、协同效率或推理阈值。

### [#333 Concise Reasoning v1](https://arxiv.org/html/2502.20122v1)

§3–5/Table 2：让 few-shot 条件扩大自产候选中较简洁正确解的比例，而不是对已生成过程直接截断。五个受测模型的 budget-matched 8+8 候选在 GSM8K 为 76.24/160.59 token，普通零样本为 78.06/241.87；MATH 为 47.52/384.43 对 46.40/480.37，不同数据集反侧保留。生成候选条数配平不代表生成 token、验证、示例制作或总成本配平，且没有正确候选的题会退出训练池。少输出 token 不等时延、正确性或泛化同质；不把训练的例子选择当测试阶段停止阈值。

### [#205 ConvCodeWorld v1](https://arxiv.org/html/2502.19852v1)

New #205，2+2+2=6；良性代码题的评估协议。§§3–5/Table 3：在 9 种编译、测试覆盖与模拟文字反馈组合中，任务终点覆盖与早点解决分别计分。静态 ConvCodeBench 复播 CodeLlama-7B-Instruct 的固定代码和反馈，让待测模型只在给定状态接手续写；这不是评价自己先前动作形成的在线轨迹。§5.3 在该任务和参考日志下报告与动态测试的 Spearman 模型排名相关性 .82–.99；换参考强弱会改变看到的错误分布，模拟反馈也不是真实用户。仅报告：Ch66 仍需独立核真实状态和目标反馈，不由高相关替代多轮环境验收或操作权限。

### [#227 Optimus-2 v1](https://arxiv.org/html/2502.19902v1)

New #227，2+2+2=6。§4.1/4.2、Table 2 只采 Minecraft 仿真：任务 planner 提出子目标，低层把带有历史动作的观测压成定长行为表示，用目标约束下一动作；训练同时用示教和 VPT teacher，不能单独归因于历史压缩。GOAP-VPT 在原子采集任务的平均 logs 奖励 15.0，GROOT 14.3，GOAP-MLP 7.2；这些是计数型奖励，不是百分比成功率，模型的读口和教师也共变。仅报告：游戏内局部接口不取消 Ch26 的状态观测、实体控制和闭环验收。

### [#235 Meta-Reasoner v1](https://arxiv.org/html/2502.19918v1)

New #235，2+2+2=6。§4.2–4.3、Tables 5–6、Fig. 3：让报告当前进度的模型与选择继续/核验/换策略的控制环分工；固定可选策略或动态增添策略均依赖进度/成本代理。Game of 24 的 GPT-4o-mini 完整配置 89%，去报告 85%，改成直接选策略 82%，直接 CoT 4%；不能假定这些是同生成 token 或同服务时延。动态臂有更多策略及额外管理开销，归一化成本图也不覆盖任意控制任务。仅报告：不以自评进度批准普遍停机、可靠规划或等预算最优。

### [#278 Joint Fusion and Encoding v1](https://arxiv.org/html/2502.20008v1)

New #278，2+2+2=6。§3.2、§4.6/4.7/Tables 2/4/5：同一多模态 backbone 在单个查询或候选内部先联合编码各模态，再以独立 embedding 检索；不是对每个 query–document pair 做 cross-encoder。GeneCIS 条件检索均值 R@1 20.1，所报相同数据 BLIP-FF 17.9，但换 backbone、两阶段适配和交互方式，不能将差值纯归早融合。M-BEIR 子集有采样和 LoRA 参数的异向结果；不按视图数或局部 recall 支付编码、索引重建和线上预算。仅报告：不以局部图像条件评价改变 Ch23 与 Ch76 的表示和检索职责。

### [#293 AsymLoRA v1](https://arxiv.org/html/2502.20035v1)

New #293，3+2+2=7。§3.1–3.2/Eqs. 2–3：联合训练一份共享输入因子 `A`；给定任务 `i` 后，按输入为该任务的专家 `j` 选择权重 `w_ij`。在输入和缩放相同的条件下，线性分支为 `(sum_j w_ij B_ij)(A x)`，其中 `B_ij` 是任务与专家专属的输出因子；这不为独立训练的 adapter 构造无损的同 rank 公共基。输入依赖的权重仍在线计算，不能离线归成一个静态 delta。固定 LLaVA-1.5/Vicuna-7B 冻结底座、默认 rank 32，Table 4 的 TextVQA 为 54.25 对 MoE-LoRA 53.84，VizWiz 的 Unanswerable 23.65 低于 24.80，Yes/No 78.10 低于 82.15；不以平均分覆盖各任务反侧。§6 明示 inference 路由有开销、未验证新模态。Ch30 已区分共同训练共享输入基与事后无损合并，亦不由此授权跨请求复用激活。

### [#312 GPU Frequency Switching Latency v1](https://arxiv.org/html/2502.20075v1)

New #312，2+2+2=6。§V–VII/Tables I–II：请求设频后实际稳定有独立代价，作者以微基准迭代稳定分布识别完成，避免大样本计时的均值标准误过小而误判单次达到目标；从各始/末频率配对而非只测单个升频点。表中 A100 SXM-4 的 worst-case 汇总最大 22.716 ms、GH200 最大 477.318 ms，是过滤异常值后的受测频率配对极值，不是任意 GPU、当前驱动或 SLO 的最坏界。该结论不替硬件测温、应用端到端与负载变化，开关频率的代价已由 Ch56 纳入路由净收益；仅报告，不用通用微基准改 Serving 默认。

### [SkipPipe v1](https://arxiv.org/html/2502.19913v1)

New #232。§2–3 明定同步更新但允许逐微批跳过真正的模型 stage，改变梯度经过哪些参数，而非只重排时序。作者保留起始 stage、至多允许一次相邻路径交换并维持其余阶段的均匀曝光；它们是调度约束，不是收敛证明。§4.1 Fig. 3(b) 的 1.5B 设定为 6 stage、20 逻辑节点、33% 跳过、16K token/microbatch，H100 上部分节点共置，且 18 节点对手按 18/20 校正；所报最高约 55% 是不含 DP 聚合的流水段。另两组 500M 预训与 8B LoRA 的完整模型 validation loss（Fig. 4）不能和前述计时拼成同硬件的生产等质对照。[证据及独立纠偏](../_sources/daily-20250301/INDEPENDENT.md#b-批第一次证据及-books-回执)。

### [Lookahead Limitation v1](https://arxiv.org/html/2502.19981v1)

New #268。§§2–5、App. F/G 区分邻近一位即可裁决和需要较远进位的切片。零样本 Llama 的二、四、八操作数全答正确率分别 .992/.595/.037；分位正确率不是同一数字。探针只支持受测数据与模型中的测量关联，不证明所有分词器、模型、训练或 AR 架构只有一位 lookahead。[证据位置与适用域](../_sources/daily-20250301/ARXIV_AUTHOR_B.md#lookahead-limitation-v1)。

### [RAPID v1](https://arxiv.org/html/2502.20330v1)

New #433。§2.3/2.4、Algo. 1 与 App. B 将短检索上下文的 proposal 和改变 target logits 分开。令原目标 `p=(.5,.5)`、草稿 `q=(.7,.3)`、转移强度为 1，Eq. 6 给出第一项新权重约 .5987（尾裁剪不触发），已接受质量就是 .5987，大于原 p 的 .5。非负补样不能撤回过量，因此不能采纳原目标普遍不变的主张。Table 1 的 2.10× 是同规模 8B draft、LongBench v2 Long/CoT、120K 输入及最多 1K 输出的 decode 吞吐；prefill 反而从 25.89 s 到 26.37 s，不作服务端到端收益。[独立计算与章节对位](../_sources/daily-20250301/INDEPENDENT.md)；不另写同构案例。

### [#336 FlexiDiT v1](https://arxiv.org/html/2502.20126v1)

§3.1–3.4 的粗/细 patch tokenizer 和末端投影适配共享 transformer，分 patch 的 LoRA 参与少量再训练；默认以更粗 patch 处理靠前高噪声步，细 patch 补细节，亦可在 CFG 两支分配不同算量。§4.1 Fig.6 对比固定 DiT、不同弱步比例和总步数：ImageNet 条件生成在约六成预算附近保同量级 FID，粗步再多开始退化，CFG 最优值随 schedule 变；§4.2–4.3 对照 T2I/T2V，视频「最多 75%」是特定作者配方的 FLOPs。§4.4 Fig.9 为 H100 SXM5、batch 2、torch.compile 的**单步**测量，不是完整文本编码、去噪、解码、排队的 P95；所有实验不共享统一 dtype/服务 concurrency，未据此称净服务加速。已整合至 [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)：在比较减少采样步与更换生成范式时区分「每步内部 token 粒度」，把质量回归、CFG 校准、再训练及完整延迟写成采用条件。

实际书稿：[Ch24 Diffusion](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#diffusion-与-flow-matching用迭代更新组织生成状态)。章内落点为 Diffusion 与 Flow Matching 的单步资源预算，不替换完整请求时延验收。

### [#339 Finite State Automata Inside Transformers with Chain-of-Thought v1](https://arxiv.org/html/2502.20129v1)

§3 用受控群乘积跟踪状态，对比答案-only、CoT、LSTM 等结构；§4.1–4.4 用 clean/corrupt activation patching 找晚层 MLP，并用同状态不同历史的 neuron-set compression、异状态的 distinction 分开量化；跨群补例是类似证据而不是验证任意自动机。Fig.5 给出输入操作与上一步状态的注意模式；读出、patch 局部效果不等于整个电路唯一。§5/Table 1：训练长度 ≤20 的 NoPE CoT 不能像 LSTM 那样可靠推到更长序列；跳步/噪声依赖相应训练分布。Ch8 已要求中间表示、因果使用和 OOD 分开，故原文作为具体受控例；7 月 [ACL 终版](https://aclanthology.org/2025.acl-long.668/)不替换 v1。

### [#356 Accelerating Model-Based Reinforcement Learning with State-Space World Models v1](https://arxiv.org/html/2502.20168v1)

§III-B/IV-A–C：Dreamer 家族的 RSSM 时序递归是训练瓶颈；给定回放中的整段输入，S5 的关联 scan 并行求状态，在线想象仍依赖前轮状态/动作。训练以低维特权状态替代重建高维观测，不把该状态当作 policy 部署时的输入。§V-B/C/E，模拟比较 RSSM/Dreamer 家族和 model-free 基线，单独对比 recurrent 与 parallel 执行；作者报告 world-model 训练最高约 10×、总体最高约 4×，不是同一速度数字，训练任务/训练设置不可用实机配置代填。预测 horizon、reward 重构和训练分布仍限制收益；不取真实控制实施。Ch25「Dynamics 表示」现有状态转移语义下补差额：有已知输入的 teacher-forced 动态拟合可并行，不给 unknown-input closed-loop rollout 同样的加速资格。

实际书稿：[Ch25 可推进状态](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#空间时间与历史怎样共同构成可推进状态)。只把已知输入的拟合与闭环 rollout 并行性分开，不将特权信息视为部署输入。

### [#361 An Extensive Evaluation of PDDL Capabilities v1](https://arxiv.org/html/2502.20175v1)

§2.1–2.6/Fig.1：20 个现成模型、7 系列，分别由自然语言生成单 action/问题、由给定域和问题生成计划。Action 基于 32 原始指令及改写共 160；problem 对 Planetarium 随机抽 13,203 对，用 parse、planner solvability、语义等价分开汇报；计划检查不把合法语法或可解的**另一个**问题算作正确。模型/域/长度间差异明显，放宽模型尺寸不构成稳定的零样本正确保证。继承数据、采样和外部求解器的覆盖边界；没有评估现实世界计划执行。Ch79 已把 planner 的可行性检查同输入模型的真实性、外部验证分开，此为静态对照。

### [#367 TianJi v1](https://arxiv.org/html/2502.20190v1)

§2–3 把 actor 与 learner 的点对点 assignment 改为事件驱动数据依赖，以样本生产/消费调节分发和 staleness；与 ApeX 基于全局优先树的路径并非同一修改。§4.1–4.3、Fig.4/消融：8 CPU 机上的 CartPole on-policy 以平均 reward 300 为阈，较 RLlib 最多 4.36×；8 节点 off-policy 的 Pong 对 XingTian 报吞吐 7.13×、到阈约 1.6×，不能把前者贴作收敛提速；阈值、任务、算法和 worker 数均不可换口径。生产/消费平衡对局部训练有效，不证明 LLM RL 的重要性权重、版本一致性或普遍收敛。Ch36 已实质区分 throughput、freshness、objective ownership，以及 rollout/update 所需的 policy identity，报告保留早期测量实例。

### [#388 Attention Distillation v1](https://arxiv.org/html/2502.20235v1)

§3.2–3.5：用目标 query 与参考 KV 合成目标 attention，把本次 attention 与目标的 L1 差经梯度传回 latent；内容项限制结构改动，采样可用同一损失作指导。§4.1–4.3 比较直接特征替换类及 style/appearance 传递、纹理任务；固定 50 去噪步的 optimizer 对照和用户偏好支持部分视觉收益，较强引导可能牺牲内容，且每步反传和 VAE 处理并非免费。作者的采样加速参照是其迭代优化，不是无指导 diffusion serving；未把审美偏好外推为整体生成质量。后续 [CVPR 官版](https://openaccess.thecvf.com/content/CVPR2025/html/Zhou_Attention_Distillation_A_Unified_Approach_to_Visual_Characteristics_Transfer_CVPR_2025_paper.html)不回写 v1。

### [#390 FineReason v1](https://arxiv.org/html/2502.20238v1)

§2–4 将 Sudoku、着色、Game of 24、逻辑网格拆为带 ground truth 的搜索树，区分还能达到解、沿可行分支前进、从死路回退；比较 o1、Gemini Flash Thinking、一般模型，E2E 排序不稳定，部分模型接近猜且对难度敏感。§5 的 math-only 对照及混合比例/规模分析表明在指定训练模型与预算下，混合组 GSM8K 可到 87.4；跨任务最高改善不证明 puzzle 数据普遍比同成本数学题好，也不验证模型自然 CoT 忠实性。成本包括造树、评分与生成，输出格式和题类覆盖有限。后续 ACL 稿不替换 v1。

### [#398 HVS 对照 v1](https://arxiv.org/html/2502.20256v1)

§3、§4.1–4.4：对 45 个视觉/foundation/generative encoder 给相同心理物理刺激，评估对比检测、遮蔽和超阈值恒常等 9 类，用表示差异映射人类实验趋势；不能当作重新测了 45 名人类或天然对齐。DINOv2 在作者综合指标最接近，遮蔽较一致，但低对比敏感度、跨空间频率曲线偏离且模型间差异大。现有表示评测应按下游需要验局部弱信号，作者结果不能隔离训练目标/数据/架构因果，亦不替代真实图像鲁棒性证据。

### [#399 Broken Telephone v1](https://arxiv.org/html/2502.20258v1)

§3–5，BookSum、ScriptBase-alpha、News2024 各抽 150 篇、每篇约 100–200 词；单模型双语、双模型和多语链逐轮将前一生成回译并与起始文档比较。BLEU/ROUGE、语义与 FActScore 各有测量权限，回译的表面差异并非都属事实错；温度/约束提示只在 News2024 30 例子集做，另有重述对照。特定语种、7–9B 模型、最长实验链不推到有原始证据/工具回查的 workflow；语言/训练语料解释未作因果隔离。报告可建议保留原始 provenance、分开测链路质量与源文保真；这是系统推断，非论文已验证的全面修复。

### [#401 VVO v1](https://arxiv.org/html/2502.20263v1)

§3.1–3.2 固定 VFM 抽输入 feature，另以预训后冻结的 VQ 编码构造共享重建目标，slot 聚合看到更可比的目标，不约束 slot 天然具有全局实例身份。§4.2–4.5 比较既有 OCL、slot decoder 和 quantizer 变体，区分发现、set prediction、视频/推理下游；共享目标的好处依赖 VFM 输入与 decoder，类别抽取和 ARI/交并类指标不守恒到跨帧 identity 或动态因果。保持视觉发现结论，不把量化自动替代动作条件 world state。后续 [ACM 版权稿](https://doi.org/10.1145/3746027.3754566)为十月会议。

### [#403 LAAT v1](https://arxiv.org/html/2502.20268v1)

§3 将表字段/任务描述交给黑箱 LLM 获取跨样本全局重要性，匹配小模型的逐样本归因，另保留原任务损失；与只用 teacher soft labels 或样本扩增不同。§4.1–4.3 对比少样本 tabular 基线与受偏训练数据、正则强度；只支持作者任务/采样的正向结果，不能把字段语义排序作因果真值或公平保证；教师会共享领域偏见，字段不透明/统计关系逆转会使 prior 失配，API 和归因反传有成本。

### [#410 Conformal Tail Risk Control v1](https://arxiv.org/html/2502.20285v1)

§2–3 式(4)/Thm 3.1、3.3：以人评损失作为校准对象，自动分数只驱动候选筛选；对 quantile 加权的 distortion risk（如 CVaR）通过 L-statistic 估计和渐近置信界选阈。Thm 3.3 有 regularity 与 calibration/deployment 同分布前提，不随「conformal」字样继承任意分布、逐样本或无条件有限样本保证；§3.4 的 DKW/Berk–Jones 是另列较保守路径。§4.1 的 10K prompts、LLaMA 2 7B 与最多 32 条保留样本中，原 Detoxify 充当目标损失，偏置 Detoxify 充当筛选器；§4.2 Figs.4–6 测的是半合成代理尾险及采样次数估计，不是实际人评或线上成本。不能省略目标域真实人评校准。Ch66 已整合筛选与目标损失分责，保留实际部署人评、覆盖及采样成本的验收条件。

### [#415 Judge a Book v1](https://arxiv.org/html/2502.20295v1)

Method / Experimental Setup / Discussion：比较常规 OCR、纯文本纠错、端到端逐页/多页视觉和「整本 OCR + 首张图」；多页 IAM 和 out-of-sample 操作说明同作者/布局可复用首张视觉线索。正文报告 CER/WER/成本而非单个 OCR 分数，并用后页受益与 chosen-page 反例检查不等价性；单张图不能补后页独有字符或结构，混作者/版式和长输出截断需改策略，成本随价格与缓存条件变化。只保现有测试的 cost-quality Pareto，不推广为默认低成本。已定位更早版本的 [DocUI 会议日程](https://sites.google.com/view/docui-aaai25/program)为 03-03 EST，未见该日程提供本窗前公开正文。

### [#434 Emergent Symbolic Mechanisms v1](https://arxiv.org/html/2502.20332v1)

§2–3.6：对任意 token 填充的短 identity rules，用因果中介、attention/representational similarity 及定点 ablation 找 Llama3-70B 早层的关系角色映射、中层按抽象角色序列归纳、晚层 retrieve 具体词；与 ordinary induction heads 区分，并与 function-vector heads 发现重合（Fig.7 r≈0.82，不是等价证明）。§5 明示角色并未完全去词汇化，分层近似，不证明跨模型/开放任务的完整符号系统。Ch8 已区分当前上下文的临时绑定、直接复制与组合关系。本实验作为角色迁移与最终词读取的窄例，不重复增写一般性结论。7 月 ICML 稿是后续版本。

### [#442 SAELing v1](https://arxiv.org/html/2502.20344v1)

§3.1–3.3、§4.1–4.3：Llama-3.1-8B 32 层 OpenSAE，从约 160 句/特征的最小对照与反事实选 18 个语言现象；FRC 用成对可区分性，FIC 用增强及消融反向效果的调和均值。单一 SAE、有限 probe 数据、同 index 跨层复用以及受选样的干预幅度均限制通用性；性能变化说明该干预算子有局部作用，不证明整个知识唯一编码于该 feature 或任意情况下可控。Ch5 正文已明确「可读」与「原任务实际使用」不是同一命题。当前 v2 改名 LinguaLens；证据为 v1 原题。

### [#461 PhantomWiki v1](https://arxiv.org/html/2502.20377v1)

§3–6/Table 1–2/Figs.3、7：底层关系由 Prolog 事实表达，语法生成问句与可求真答案，模型只拿文章而非数据库；实例横扫人物数，另以构造复杂度及答案数控制题。四模型对照全文、RAG、ReAct，通常三独立语料 seed，GPT-4o 有成本例外；五千人时全文超 context，GPT-4o ReAct 36.85 F1 对 RAG 10.12/6.96，但 DeepSeek-R1-32B 在同 ReAct 设置只有 4.74，不是普遍工具胜利。小世界全文条件仍有定位负担；难度、答案集合及语体模板均可能成捷径，按需造数据降低实例泄漏，不保证模板/原理不被学习。Ch66 已区分再生实例、求真端与任务人口；本文的规模和难度扫点作为有用实例保留，不将两轴视为严格正交。后续 [ICML 官版](https://proceedings.mlr.press/v267/gong25d.html)晚于本窗。

### [#463 MAV v1](https://arxiv.org/html/2502.20379v1)

§2.1–2.4：BoN 先采样候选，再以不同 aspect 的 prompt 得二值批准并求和；新轴是每候选的验证覆盖，不等于重采候选或共享判断的独立投票。§3.1–3.3 对照 self-consistency、reward verifier、同类/多类 verifier，MATH 的 Gemini-1.5-Flash Fig.6 扫到 256 候选、约 52.7→69%，两基线约 61% 平台；正文另外给计费 proxy，其横轴是对生成器、验证器的查询次数，不是实测计费、同并发延迟或所有 evaluator 同信息。验证设计的 validation 支出、生成和重复评分均收费；投票不处理相关错误/置信度/方面适用，具体弱指导强和自用生成器不保证普遍有效。Ch80 已记固定候选后覆盖不同要求、逐次验证费用和共同盲点；当前静态例不新增可靠验收规则。

### [#477 Sim-to-Real Dexterous Manipulation v1](https://arxiv.org/html/2502.20396v1)

取 §III–IV 的良性模拟任务及消融：模型拟合、任务奖励、探索和观测表示分别处理。§IV-E 把十个模拟对象放同一策略、按形状分组或逐对象训练，比收敛，再蒸馏到一体学生，避免把单一策略探索失败解释为表达容量不足；§IV-F 的 dense 图像特征与 sparse 中心读口是互补假设，不把几何误差自动归于动力学。§V 仍留更动态接触任务与 sim gap，未证任意新物体、通用 VLA 或安全行动，论文的成功率只援用于原任务条件，不移作生产保证。不采用控制器操作、真机命令或部署配方；后续为 CoRL 2025。

### [#215 C-Drag v1](https://arxiv.org/html/2502.19868v1)

§3–5、Tables 1–2 用多对象轨迹作生成条件；72 个视频中标注 711 条轨迹，论文的 MOC 46.47 对 DragAnything 71.50 与 DragNUWA 72.09，是所有受评移动物体的二维位置误差而非真实性评级。改动涉及感知、条件预测和生成器，未隔离语言推测是否独立提升，也无完整服务计时。

### [#216 MMKE-Bench v1](https://arxiv.org/html/2502.19870v1)

§3–5 Tables 2–3 评估实体、视觉语义、用户特定三类编辑；BLIP-2/SERAC 单次编辑的视觉实体组 I-Loc 99.69，I-Gen 20.49、Port 19.76，高局部保持率与传播明显分叉。采用 token-level 答案评价、顺序编辑回查第一项；不能替代多轮历史无害、运行开销或真实用户授权验收。

### [#315 LongRoPE2 v1](https://arxiv.org/html/2502.20082v1)

[微软仓 News](https://github.com/microsoft/LongRoPE#news) 的 paper 指向同一 arXiv；以原榜 New #315 定论文本窗，不从无时区题头给代码落日。§3.2–3.3/§4 Tables 1–2 用 answer-token PPL 做非均匀旋转尺度搜索，短窗用原尺度、长窗用改尺度混训。Phi3-mini 的 RULER 128K 平均分 53.71→58.81（LongRoPE→LongRoPE2），同一表 2 的 RULER 4K，NTK 91.34、LongRoPE2 90.41。短窗并非普遍无损，校准、长窗训练与真实请求 KV 成本另计。

### [#770 Native Sparse Attention v2](https://arxiv.org/html/2502.11089v2#S3.SS3)

[v1](https://arxiv.org/html/2502.11089v1#S3.SS3) 与 v2 §3.3 式 (7)–(11)：v2 将首个完整压缩窗放回支持集，改变重叠索引的取向；压缩窗与选择块的坐标并非等同。具名两个公式及局部反例见[非作者版差](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md#770-nsa可列正式候选限算法规格纠错)。现版的紧邻 shape 说明和越界细节仍不能推出完整 kernel；三路机制、组内共享和旧性能不重收。

实际书稿：[Ch22 可训练稀疏选择器](../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件)。只更正候选块选择器的坐标与边界，不用新版旧性能重估线上收益。

### [#406 Tokenizer Training Data v1](https://arxiv.org/html/2502.20273v1)

§2.1 Fig.1 在 40,960 词表及受测语料下，150–180 GB 对 900 GB 的词表集合重合度已较高，词表重合不是 LM 质量；Fig.2 是另一个 intrinsic 平台，附录中放大词表后重合下降。作者观察到大量 pretokens 已对应单个 token，未做只改变切分边界的受控实验。先测语料剂量，再决定加数据或改边界；不能据此定通用 GB 阈值。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

实际书稿：[Ch11 预切分边界](../../../../books/part-02-model/11-tokenizer.md#pre-tokenizer-boundary-会形成-bpe-无法补救的硬下界)。分别量词表稳定和预切分可行性，不把特定语料阈值写进书。

### [#423 FlexVAR v1](https://arxiv.org/html/2502.20313v1)

§3.1–3.4、Tables 2/4 把同尺度的完整 latent 与要依序重建的残差链分开。13 步是受测 d24 模型未训练过的步数，在 ImageNet-256 的 FID 2.08；旧 tokenizer 替换目标后不收敛。可解码只是阶段状态接口，不取消早尺度依赖，也不保证任意新尺度可用。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

实际书稿：[Ch24 尺度 AR](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#下一步也可以是一层尺度而不是下一个像素位置)。保留完整 latent 与 residual 链的状态职责区别，不保证任意新尺度工作。

### [#429 UniTok v1](https://arxiv.org/html/2502.20321v1)

§3、§4.2 Tables 1/5–7 的独立分组码本提高组合容量，不能视作实际熵或有效利用已测；CLIP 初始化的重建与分类配置不能和随机初始化的下游理解拼接成全面优越。保持监督来源，先消融分组容量，再分别核语义、重建与每位置实际 token 成本。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

实际书稿：[Ch23 统一 Visual Tokenizer](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#统一-visual-tokenizer-也可以拆分表示责任)。独立重签后把不同数据和目标下的重建及语义消融分开叙述，不作为一次训练同时改善的证据。 [独立写后重签](../_sources/daily-20250301/INDEPENDENT_C.md#429-改后定点重签)。

### [#439 Thinking Slow, Fast v1](https://arxiv.org/html/2502.20339v1)

§3–5 的等样本 coverage、投票/BoN accuracy 和等时预算估计不是同一量。估时以单 H100、512/512 的 token 微基准换算且不含 prefill；真实并发、验证和排队没有配平。混合状态学生的较高生成量可改变候选人口，但长预算受测教师可反超；部署须分别量候选质量、生成和选择。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

### [#459 When does a predictor know its own loss? v1](https://arxiv.org/html/2502.20375v1)

§2、§4 的优势与校准 witness 联系限定于二分类有界 proper loss、平方估计误差和规定信息域。p=.5 时两种标签的平方损失同为 .25，自损失估计可完美而模型仍失校准；无增益不能代替失校准诊断。§6 实验的相关性不支持任意生成的逆向判定。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

### [#464 µCode v1](https://arxiv.org/html/2502.20380v1)

§3–4/Table 1 仅采良性静态 Python 题、可全量覆写和可执行测试；受测 8B greedy HumanEval 有反退。Def.3.1 写成 Q*−V*≤1 不能约束坏动作损失；附 A.1 真正需要 V*−Q*≤1。保留实证，未采理论界，详见 §5，不套到不可逆环境。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

### [#470 xAR v1](https://arxiv.org/html/2502.20388v1)

§3.2 组合外层分组 AR 与组内连续 flow，并对训练历史施扰，而非完整 on-policy 历史。Tables 3–5 的最佳组尺度限于原 latent 设置；表 5 与文字对 t=0 端点有冲突，不作为执行配置。主榜 xAR-H 和附 B 单 A100 xAR-B 不得拼成同配置的画质与加速。 [非作者必要证据](../_sources/daily-20250301/INDEPENDENT_C.md#第一批查漏优先七项)。

实际书稿：[Ch24 分组依赖](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖)。只承接外层因子、组内采样与历史噪声三个独立选择，不采用论文有冲突的端点。

### [#87 OpenVLA-OFT v1](https://arxiv.org/html/2502.19645v1#S5)

原榜与精确 DOI 登记将论文公告限定在本窗；作者站 FAQ 和 HF 权重日期不证明同核正文早于此。Table I 的同输入 LIBERO 仿真为 76.5%→90.2%→95.3%；97.1% 另加腕相机与本体状态。Table II 在单 A100、100 次固定指令与单图的查询用动作/秒与单次时延分开报告，原输入近 26× 不与另有输入的 97.1% 合并。动作块仍须匹配观测更新；不采用实机或安全结论。

### [#609 BoA v2](https://arxiv.org/html/2406.13474v2)

[v1](https://arxiv.org/html/2406.13474v1)已有二阶代理和 head 并行；v2 表 2 的 27.75→0.961 h 为 7B 离线处理对照，非服务。v2 表 6 在同 SpinQuant、LLaMA2-7B W2A4KV4 下，BoA 对 GPTQ 的 WikiText-2 PPL 11.80 对 24.29，仍高于 FP16 5.473；WikiText-2 128×2048 校准、单 H100 80 GB，未加入真实 serving 测量。

### [#680 PyramidDrop v2](https://arxiv.org/html/2410.17247v2)

[v1](https://arxiv.org/html/2410.17247v1)已有分层裁剪及图像。v2 Video-LLaVA 表 6 的 14.4→6.6 TFLOPs 和平均 58.1→57.9 是外挂推理对照；表 8 的 183→132 GPU-h 是重新训练，不能相加或推出真实 serving 计时；附录 B 同时改变阶段、累计保留量，不能独定起剪层。

### [#705 Bag of Design Choices v2](https://arxiv.org/html/2411.10781v2)

[v1](https://arxiv.org/html/2411.10781v1)已有 MGT 的候选方法；v2 §9.11 Tables 18–19 在固定 LlamaGen 流程比较两种 inversion-free 方案，GenEval 均分提升而 position 和另设置的 Recall 有反退。依赖 masked inversion 的撤回不是该 AR 变体的操作；没有同质量实测端到端成本。

### [#712 MALT v2](https://arxiv.org/html/2412.01928v2)

[v1](https://arxiv.org/html/2412.01928v1)已有角色后训练；v2 §5.2–5.4 固定 8B、MATH/MV@3 时，换回未训练生成器 57.25%→54.25%，删 refiner 57.25%→55.75%。无 MV 时训练多 Agent 与纯推理对照在该 MATH 配置均为 52.25%；不能全归训练或拓扑。GPT-4 理由评级不是独立真实过程、样本子集不是等成本全任务。

### [#337 SoRFT v1](https://arxiv.org/html/2502.20127v1)

§3.1–3.3/§4–5 把文件、函数、行定位与代码编辑切成有不同 ground-truth 的子任务，先按答案筛 SFT 样本，再用规则奖励做 PPO；用 Python 维护 benchmark 的分项与通过数，对比 SFT 及其他体系。单一参考补丁或定位集合可把其他正确解判负，框架、模型和训练数据不总固定，LiveCodeBench/RepoQA 也不是生产工程质量。采用范围仅静态良性代码维护，不采漏洞或自主真实目标执行。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#343 SALF-CBM v1](https://arxiv.org/html/2502.20134v1)

§3 把图像 patch 与开放概念对齐成空间 map，用新任务分类层消费；不是读取原模型确实使用的概念。§4 Tables 1–2 分 CUB/ImageNet/Places 分类并用 4,276 张 ImageNet segmentation 子集比较可视化，部分 mAP 不占优；能修改 map 证明新接口可干预，不意味着 concept 标签不受教师偏差或原 backbone 解释忠实。概念词表、patch 多次编码与重训有成本。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#353 Open-MeDe v1](https://arxiv.org/html/2502.20158v1)

§3.2/§4 中以 Kinetics-400 调视频 learners、冻结文本 encoder，改用 cross-batch 虚拟评估和轨迹平均，不把图像 CLIP 约束硬写为训练目标；比较原 UCF 和换背景 SCUBA 变体及多个 CLIP 适配器。Table 5 的局部对照中 RFD 在 UCF in-context 可改善但换背景退，证据是两个人口不等价，非所有静态对象线索无用；换背景构造、剪裁、batch 与额外优化均影响结论。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#354 Gradient-Guided Annealing v1](https://arxiv.org/html/2502.20162v1)

§3.2–3.3 用带分域标签的早期扰动寻找更对齐的梯度方向，随后恢复普通优化；§4 Table 1 与五个域泛化 benchmark 的 ERM 对照报告三次 trials，Fig.4 的 PACS 早/晚时点和扰动规模对照有反退。分域、额外求梯度/相似度及 batch 是成本和先决条件；没证把视觉训练中的分域梯度调度迁移到未标源大语料就一定有益。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#359 Dream Engine v1](https://arxiv.org/html/2502.20172v1)

§2.2–2.3/§3.3–3.4，LMM hidden state 经轻量 projector 输入 MM-DiT，再用两阶段先对齐文本/图后对交错条件做指令训练，另混视觉低层特征。Table 1 的 GenEval 0.69 主要证普通 T2I 没完全丢掉，不能证明任意多图组合绑定；重构、交错样例和 Fig.9 的混合比例显示一致性/变化性取舍。额外 LMM、数据和两阶段训练不等价免费通用控制。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#365 LATA v1](https://arxiv.org/html/2502.20186v1)

§4–6 用 shared instruction vector 作每层 cosine 参照，按任务学习/消减掩制或放大对应差分。对 TA、DARE、TIES 在 GSM8K、HumanEval 及 WikiText-2 等比较，并显示选阈时部分小比例层足够造成变化；相似度不等「纯」知识内容，阈值、共用 checkpoint/data recipe 与任务重叠会改结果。用模型差分降指标不是删除训练数据或隔离已知能力证明。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#389 Teasing Apart Architecture and Initial Weights v1](https://arxiv.org/html/2502.20237v1)

Approach / Meta-Testing and Control Conditions / Results：MLP、CNN、LSTM、Transformer 共 430 个候选训练，跨宽深和输入表示、比较未学初始化和元学习初始化。概念、模算、少样本上的架构差距普遍可缩但不一律消失；难 OOD held-out alphabets 如 Ancient/Asian 的下降仍存在，架构也改变可元训练性。不能把元训练得到的归纳偏置视作仅架构、或由架构可互补推理成架构无意义；代价是 task 分布与额外元训练。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#409 Evaluating Human Trust in LLM-Based Planners v1](https://arxiv.org/html/2502.20284v1)

§2–4 只取 Gripper 静态计划用户实验：PDDL solver、普通 LLM、附解释、允许 refine 对照；量表与判错准确率分别统计。解释有助部分判错而不明显提高信任，refine 的信任方向不伴稳定客观改善；PDDL/LLM 初始正确率人口不等，解释制作方式、小样本和单一域不能证明「正确性」的唯一因果。工程上仍以验证结果为决定依据，不让主观信任承担审批权限。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#420 Mobius v1](https://arxiv.org/html/2502.20307v1)

§3.2–3.5 在预训 video diffusion 的 latent cycle 中移窗，让首尾处于去噪邻域，再处理 decoder 边缘和 temporal RoPE。§4 比较首尾插值、latent mix 等并消融，Table 1 同看边界 MSE/FVD/视频动态；插值把首尾给成相同帧，MSE 不足以识别运动接缝，局部更顺也不证明长程一致。重叠/反复去噪仍有成本，不能替代任意视频持久状态。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#425 LangProBe v1](https://arxiv.org/html/2502.20315v1)

§3–7、Fig.1/Fig.6、Limitations，15 个 datasets、4 个优化器、多种程序与模型共超过 2,000 个组合，保留良性静态任务里 raw call/program skeleton/prompt optimizer 的质量–用量对照。高级优化器/教师常有效但验证集过拟合会造成 test 反退，强底模不替代实测架构或目标函数。训练/程序搜索和部署费用需摊销；聚合结果异构，不把含非本批范围任务的数字作整体结论。仅报告：Ch81 已把固定图内的 prompt 调整与图本身的职责分开，异构样本不能推出新的工作流选型规则。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#427 MoR v1](https://arxiv.org/html/2502.20317v1)

§3 由查询形成 textual planning graph，按边可达候选与文本相似候选混走，用结构指纹/路径来源另排序。§4.1–4.4 对照模块、特征及查询逻辑分层：邻接先验与文本补召回的贡献可分离，当边可靠或文本强时付出的图 traversal/token/计划费用不同。§7 只用一条选出的较长轨迹，不是完整 proof 或所有路径都经验证；无图或图标注低覆盖不外推。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#440 SRPL v1](https://arxiv.org/html/2502.20341v1)

§3–6 只取安全强化学习的模拟对照：把状态风险估计给策略并与 vanilla CPO 等比较 cost-rate 与 reward，Fig.7/8 看 trade-off 和表示消融；高维观测与长时序因果危险使学习表示可低估风险。已有约束策略和 verifier 的控制权限不能委托给这个预测特征，不复述真实环境操作。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#450 Creativity Understanding Gap v1](https://arxiv.org/html/2502.20356v1)

§3–4.3、§7 借同一 New Yorker caption 排序拆视觉描述、文本解释和偏好对齐，persona prompting 的收益有限、实际 crowd rankings 上的 GPT-4o finetuning 提高同分布排序（论文报 82.4%）。专家与 crowd 不共享一个绝对真值、读者人口单一、改进同时有标注/模型变更，不能说已达到通用人类创造力或获得未见群体偏好；标注和监督成本保留。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#458 Manually Bridged Diffusion Models v1](https://arxiv.org/html/2502.20371v1)

§4.1 Def.1–2/Props.1–2 借可微的约束集距离定义低噪声项与组合条件，§4.2 将约束信号放入 score 及其 condition；§5.1 取 checkerboard 良性模拟，比较 diffusion bridge、只加项或只条件化等，测生成分布及约束距离。§6 仍依赖可微距离、组合条件、尺度、最小噪声和数值积分；严格满足全部约束不是任意浮点有限步保证。仅报告：受限可微距离和良性模拟未给出任意约束、有限步或现实动作验证，不改 Ch24 的近似采样边界。[Amii 02-26](https://www.amii.ca/updates-insights/gen-ai-safety-and-efficiency-amii-research-at-aaai-2025)有题名作者但明确尚无摘要；这是早期身份不是同核心正文。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#471 LIFT-GS v1](https://arxiv.org/html/2502.20389v1)

§3.1–3.4 用已登记的相机视角把 3D Gaussian 属性可微渲染回 2D，从 mask/语言相似 pseudo-label 蒸馏跨场景模型，不等无 3D 输入/真值：仍要点云/图/相机姿态，某些任务 fine-tune 消费 3D 标签。§4 Tables 1–3、6 分 ScanNet200 类别 grounding、短语 grounding 与同 SAM-CLIP 特征的 Ponder-v2 对照；增加异分布数据收益不等，teacher 错误、视角/几何遮挡和标定不能由 2D 拟合消除。仅报告：2D 投影监督不是独立 3D 真值；这些结果未改变 Ch23 现有的几何与语义分开验收规则。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#472 InterMimic v1](https://arxiv.org/html/2502.20390v1)

§3.2–3.4、§4 Table 2 用模拟教师修复 imperfect MoCap 的接触，再从 refined references 与在线 teacher 学 student，最后 RL fine-tune；直接原轨、仅 DAgger、无联合更新对照划出 reference vs policy distillation。对象/动作覆盖有限，测试基于模拟器和数据集动作，不证明真实人体动力学或设备可用，训练代价包括每教师训练与 rollout。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#473 Point Policy v1](https://arxiv.org/html/2502.20391v1)

§III–IV、§V 的良性离线示范切片：机器人姿态与语义对应环境点作为共享中间表述，训练来源为正文报告的 190 人类演示、八个家居任务。与视觉行为克隆/同类点模型比较，摄像机标定、遮挡时点跟踪及背景上下文缺失是实质反侧，部分复杂动作加入机器人数据仍有收益。只取表示与离线证据，不给真机执行或通用跨形态保证。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#476 R2-T2 v1](https://arxiv.org/html/2502.20395v1)

§3.1–3.4、§4 Tables 1、3–5：冻结视觉专家混合模型，在独立参考集中根据近邻样本的路由或梯度更新测试输入的混合向量，对照原 router、embedding/search、回归/meanshift；oracle 直接看测试标签不是可部署对照。若 reference 稀疏、错误或请求异分布，向近邻偏移可传播错误；维护已验证参考库、embedding、ANN 及迭代要计费，不能推广到所有稀疏语言 MoE 或承诺降低 FLOPs。仅报告：特定下游视觉混合的外部参考库不改变 Ch23 的表示接口或语言 MoE 的 token 路由契约。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [#514 UniCodec v1](https://arxiv.org/html/2502.20067v1)

Cross 仅作为发现；主类记录唯一 v1 是 `2025-02-27 13:16:41 UTC`，[DataCite 精确 DOI 记录](https://api.datacite.org/dois/10.48550/arXiv.2502.20067)为 `arxiv.content`、`findable`、`registered=2025-02-28T03:07:32.000Z`，东部周四 cutoff 前且公告最早界 02-28 01:00 UTC，两界均落北京时间 02-28。注册不是公告时点；[ACL 官版](https://aclanthology.org/2025.acl-long.937/)为 7 月。

§3.1–3.4/§5 Tables 4–6：一个量化层、domain-adaptive 分区码本和域专家处理 speech/music/sound 不同统计，masked prediction 丰富码语义。LibriTTS/MusicDB/AudioSet 上听感与客观重建、ARCH 的语义读出分别评估；没有外部 domain ID 的版本大致相当，混合音乐例受益于标签提示，正显示域身份不是自动无误。重建/语义平衡、域分区容量、router 与真实 AR 消费未证明普遍优势。与 Ch23 对位的差额是「codec 时间轴/量化层数与 domain allocation 是不同约束；同一离散接口仍需报告混域归属与下游预测成本」。 [非作者回执](../_sources/daily-20250301/INDEPENDENT_C.md#第三批其余查漏-19-项)。

### [TransVDM v1](https://arxiv.org/html/2502.19454v1#S3)

§III、图 1：TVAE 在视频 latent 中携带透明度，AMCM 约束前景运动；先拟合表示再训练视频生成路径，区别于已有静态 [LayerDiffuse](https://arxiv.org/abs/2402.17113) 和事后 matting。§IV 表 I：作者用 100 个自建测试视频文本对比较有/无 AMCM，FVD 改善而 LPIPS 接近；计算前转换为 RGB，不直接验证 alpha 时序保真，也不证明替代所有背景/运动条件。额外 alpha 数据、编码、模块训练和推理仍计费。仅报告，多模态生成案例而非通用 RGBA 评价。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [On the Interpolation Effect of Score Smoothing v1](https://arxiv.org/html/2502.19499v1#S3)

§3–5、App. C/F：先在一维两个点 ±1（再扩到线段等距点）比较经验 score 与构造的平滑 score，说明分布从回到样本扩到样本之间；§5 嵌入高维时，正交坐标的线性 score 在对称平滑下保持，不能由插值宣布离开子空间。§6 图 4–5 对手工 score 和正则化 NN，图 5 为二维四点；正则化相似不是深网泛化机制的充分识别。仅报告，`MULTIMODAL-GENERATIVE-PARADIGMS`；不把 v2+ 题名与新增论证倒填。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Winning Big with Small Models v1](https://arxiv.org/html/2502.19545v1#S3)

§3 表 1/2、§4–5：以同一份 Samsung TV 手册的两百余段控制覆盖，让 Llama-3-8B 训练于自产或 GPT-4o 生成 QA，另对照清理后的人工问题，人工与 FactScore 分开。对这份资料的事实性，自训练接近蒸馏；没有无条件胜过强 teacher，曝光偏差解释是事后分析，检索质量、生成数据质量、清理成本混杂。检索空或题不可答时单列拒答，不能用退避把 hallucination 比例变成回答可靠性。MERL [TR2025-114](https://www.merl.com/publications/docs/TR2025-114.pdf) 为晚发同族。仅报告，静态 QA，不消费客服部署结论。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Distill Not Only Data but Also Rewards v1](https://arxiv.org/html/2502.19557v1#S3)

§3 图 2/式 (7)、§4 表 2：由 teacher 的解答做学生 SFT warm-up，再从不同 teacher/student 输出的结构学习伪 reward 并用 RL 继续；可提取的参考答案用于限制错误解答的奖励，不是无监督通用评分器。Llama3-70B/8B teacher 与不同容量 student，在 GSM8K/GSM-Plus/MMLU-Pro 对比 ICL、SFT、teacher 与作者训练；超 teacher 只在部分 teacher/student/任务成立。额外样本、reward classifier 和 RL 算费，与纯 SFT 不等训练量，格式/答案提取错也可误判。仅报告，`TRAIN-RLHF` 的奖励来源不由该结果普适改写。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Atlas v1](https://arxiv.org/html/2502.19567v1#S4)

仅取防御边界。§III–V 图 1–2：在数据/模型转换入口绑定 artifact、转换和环境的签名元数据，可信执行与透明日志支持后续 verifier，对已有未变化分量才复用验证。§VI BERT 和 Intel Xeon 上 BGE reranker 是原型 case study；作者初测训练开销低于 8%、缓存等优化相对未优化版验证延迟最多约减半，完整硬件/样本规模/重复性能基准未披露。日志存储、签名、验证和可信环境维护仍计费。完整性只证记录与已覆盖转换的绑定，不等训练授权、数据内容正确或供应链攻击不可行。后发 [SYSTEX 稿](https://masomel.github.io/static/pubs/systex25-atlas.pdf)不替 v1。仅报告，owner `PLATFORM-SECURITY`；不从该原型导出安全配置或攻击复现。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [NeoBERT v1](https://arxiv.org/html/2502.19587v1#S4)

§3–5 表 1–4、图 1：250M 双向 encoder 在短窗后续长至 4096；从 BERT 式基线逐次改变数据、RoPE、tokenizer、packing、深宽比，控制 seed 和 dataloader 状态；图 1 中数据规模/多样性收益大，Llama 2 tokenizer 与未隔离不同序列 attention 的 packing 反退，不能套到保序列边界的 packing，不能把每项都说成提升。MTEB 在统一适配协议比较 ModernBERT 等，但模型预训练量未配平，逐步消融也非完整 factorial，不能给 universally optimal depth/width 或线上吞吐。[作者 HF 产物元数据](https://huggingface.co/api/models/chandar-lab/NeoBERT) createdAt 02-28 03:54:11 UTC，与原榜同 BJT；模型记录不另计论文、也不视此前有正文。仅报告，owner `TRAIN-PRETRAINING`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [ProADA v1](https://arxiv.org/html/2502.19610v1#S4)

§3–5 表 1、图 4及 §10：将静态条款编码为程序，用缺失字段寻找下一问题，明确 readiness 和最终判定，BeNYfits 合成对话与已知 ground truth，以直接/ReAct、同 dialog LLM 对照。GPT-4o 行的 35.7→55.6 是作者汇总列 F1，turn-weighted F1 是另列，不能互换；代码生成模块仍用 GPT-4o，因此端到端预算并不相同。程序/规则不正确、问题语义映射错或用户值缺失都会失败，程序可运行不等资格真实或合规。后发 [IJCNLP](https://aclanthology.org/2025.ijcnlp-long.176/) 同族，静态模拟数据不外推到公共服务上线；仅报告，owner `AGENT-PLANNING`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Variation Matters v1](https://arxiv.org/html/2502.19657v1#S5)

§3–5 表 1：零样本 proxy 在不同初始化/数据批得到一组随机分数，用样本诱导的随机排序替代只比均值，再在 NAS-Bench-101/201、TransNAS 等空间检验子网选择后真实性能。受测搜索空间里变化不一，同一数据/代理的收益很小或有不显著项；样本重复、rank 对依赖的校准及搜索预算不能免掉。没有 LLM 架构搜索、壁钟或训练经济性证据。仅报告，保留均值/固定预算基线。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Old Experience Helps v1](https://arxiv.org/pdf/2502.19679v1)

§3–4 图 3–6：在固定文本与原标签上分别改选项次序、选项位置、反向表述，比较预测翻转与基于分布差异的 R-score。Llama-3.1 8B/70B/405B 与 816 条文档标注的静态协议显示规模越大不必在各扰动都稳定，罕见类里即使原预测正确也有低一致性。测试改变的措辞可能影响意义，正确性金标、类别失衡和抽样方差仍需测；多次打分不是免费，稳定高分也非真实置信度。仅报告可迁移的标注验收，不采用科学领域应用、主题分类结论。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [GRACE v1](https://arxiv.org/html/2502.19684v1#S3)

§3–5 图 1/3 与 CalScore：题作者按从难到易排列指向同一答案的线索，人类和模型在现场比赛中决定何时抢答，1,749 个作答相关数据点不是独立模型数量。计分同时看时机、对错、信心及参照群体；受测模型更准确却可能先自信错，简单总准确率掩盖错误停止。参赛者、题库、阈值与抢答代价限定了校准结论；与概率 calibration、开放 QA 或其他风险等级不能直接合并，采集专家题和人类参照也计费。后发 ACL 版不替代 v1；仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [XCOMPS v1](https://arxiv.org/html/2502.19737v1)

方法/结果：从既有 COMPS 的概念最小对扩到 17 语，用人工与 LLM 协作翻译保持概念组，分 obvious、语义近邻干扰；同类任务用显式判断、选项概率、层间 probe 比较 base/Instruct/蒸馏。近邻干扰与低资源语下的行为不只随模型总体分变化；探针差异不是内部因果或证明语言形态独自造成变差。译质、原语料重叠、标签及训练各语不同均是代价/混杂。SIGTYP 正式版晚于窗；仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Beneath the Surface v1](https://arxiv.org/html/2502.19749v1#S3)

只取防御评估。§3–5 图 2、表 1：HBB 用静态隐含语义配对，另对照 BBQ/CrowS-Pairs/StereoSet 受测 LLM；显式任务得分不同不能消除隐式切片差异，分数尺度/中性点也不同，半生成协议不能与静态选项直接横比。样本生成器、类别人口及标注偏差都会影响差异；不复述题例或刻板关联，不通过任一种题得出模型对群体安全。仅报告，owner `PLATFORM-EVALUATION-SYSTEM`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Learning with Exact Invariances v1](https://arxiv.org/html/2502.19758v1#S4)

§3–5 Theorem 1、Alg. 1 及 App. C.3：紧致无边界平滑 Riemann 流形、采样和几何 oracle 条件下，将群不变函数学习还原到谱约束的凸问题；相对单纯 KRR，结论是精确不变且维持相应 excess risk 阶，而不是所有模型都获得更快收敛。成本对 oracle、维数、样本与约束参数敏感，精确群结构不可访问或现实对称近似时，数据增强、模型结构和实证正控仍合理。不消费神经网络部署外推；仅报告，owner `WORLDVIEW-WHY-MODELS-LEARN`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [ContextDialog v1](https://arxiv.org/html/2502.19759v1#S3)

§3–4 表 1–5、图 2：为同源多轮文本生成并核 TTS，再做回忆用户话和历史模型话的 QA，分 speech/text、频繁与少见条件；报告自动评分、转录差异与检索表现。受测开源语音模型普遍难于纯文本回忆，加入更多检索轮也可持平/变差；ASR/识别错误、reader 指令适配、合成语音及来源读出都混杂，不能将结果归于单一语音编码。仅报告，`AGENT-CONTEXT` 的静态音频证据，非个人长期记忆服务保证。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [Do RALMs Adapt to Varying User Needs? v1](https://arxiv.org/html/2502.19779v1#S3)

§3–5 表 1–2、图 4：以 context-exclusive、context-first、memory-first 为用户采用合同，分别交叉 matching/conflict/irrelevant，比较 HotpotQA、DisentQA 和较难合成 URAQ。Qwen2.5 加上下文与 Llama-3.1 的变化方向不同；只用检索会改善差 evidence 切片的下界，在理想 evidence 及强参数知识的部分格却降低峰值。拒答在短样本错误中占大比重，不能当所有任务全对；候选生成和 token 预算/内部知识识别无法保证完全无混杂。仅取静态对照。[现有 `AGENT-RAG` 参数先验与 Context 服从](../../../../books/part-07-agent/76-rag.md#参数先验与-context-服从是可控取舍不是真值裁决)已承载参数记忆与外部证据分责、冲突取舍和拒答，因此拟已有覆盖，不让偏好标签自动变真值。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [ICL with Hypothesis-Class Guidance v1](https://arxiv.org/html/2502.19787v1#S3)

§3–4、图 4–5/14：在有限假设的合成二分类输入给出 literal class prefix，再比较有无指令；分别保留“类组合未见但元素可见”和“元素全未见”，以及训练与测试类大小改变。四个随机 seed 的受限 transformer 在 ID 类近 1.0、OOD 假设约 0.8–0.9，分布外确有降幅；这不是自然语言语义迁移，prefix 直接给候选空间也增加 token 和结构先验。TMLR 匿名稿无窗前公开证据；v2 写于 02-28 16:20 UTC（BJT 已 03-01，非 v1 公告），不并入本窗。仅报告，owner `AGENT-PROMPT`。 [非作者复核](../_sources/daily-20250301/INDEPENDENT_A.md#批次-3追加拟入逐项点检)。

### [#372 Granite Embedding technical disclosure v1](https://arxiv.org/html/2502.20204v1)

[2024 IBM 3.1 公告](https://www.ibm.com/new/announcements/ibm-granite-3-1-powerful-performance-longer-context-and-more)与 [02-26 sparse 模型卡](https://huggingface.co/ibm-granite/granite-embedding-30m-sparse)是产品事件；本窗只收技术报告的实质披露。§4.2 的教师相似度分布不需要师生向量同维，§6.1 的受测 sparse 学生仅 FLOPS 项不足，另用句级 NORM 并给出对照，§7 公共英语/多语检索与内部任务不是同人口，不由结果归因全部 recipe 或推广到任意部署。

### [#355 SDM v1](https://arxiv.org/html/2502.20167v1)

§4.1–4.2 用带标签的训练近邻、表示距离与输出边际，再用留出的校准人口构造条件选收门。这不是单纯温度缩放。§5.1、§6 Table 1 在 245 条事实判断的人工复查留出上，所报 `pLower` 只接受 13%，受评接受项恰全对；较宽的 `pUpper` 接受 22%、接受项准确率 98.2%，且各预测类不同。电影评论到社交媒体的转移下，`pLower` 接受 0%，不能把 N/A 当高准确率。表示特征的来源、近邻索引、留出标签、部署人口和拒绝处理均有成本；不采普遍校准、全域鲁棒或线上自动验收。

### [#234 ViSA v1](https://arxiv.org/html/2502.19917v1)

§3–5、Tables 1–2 对 175K 初始、约 100K 图像筛后及 80K 最终指令分账。2B 的 TextVQA 全流程 81.4、去指令质量筛选 75.8，但样本量也在变；7B 的 OKVQA 从原模型 58.0 到 54.2。不能把摘要提及的 2.5% 作为本次实际保留率或成本支持，筛选与训练全费未配平。

### [#240 DiffCSS v1](https://arxiv.org/html/2502.19924v1)

§II–III/Tables I–II 的连续韵律候选由 diffusion 生成，冻结 AR TTS 骨干随后读入。DailyTalk 的同构非扩散对照 JSD 0.181→0.036，听评只用 15 样本和 20 听者；去掉声学历史的分开训练臂为 0.129。聚合分布、人评连贯度和真实首包/SLO 不可互换，去噪及解码均付费。

### [#241 IDS v1](https://arxiv.org/html/2502.19930v1)

§4–7/Tables 1、4 的源侧 latent 校正不重训主干；SD v1.4、RTX 3090、28 样本，背景 PSNR 从受测 CDS 27.35 到 29.25，文本 CLIP 反从 .29 到 .28。掩码来自前后残差，不能视为真值；IoU 的正文与附录口径有冲突不采用。额外迭代须计费。

### [#252 GeoEdit v1](https://arxiv.org/html/2502.19953v1)

§4–5 Tables 1–2 在特定旧知识注入设定比较控制更新方向；LLaMA2-7B/ZsRE 对照中，另一个近正交分支略增命中和泛化，却降低 locality 75.71→71.70，CounterFact 也有反侧。任务增量、微调与编码费用不因几何代理而消失，不能用它认证连续更新或数据删除。

### [#269 PerMU v1（防御测量）](https://arxiv.org/html/2502.19982v1#S4.T4)

仅取 v1 Table IV 的合成身份静态对照：LLaMA2-7B/Rephrased Forget05 的 PerMU 残余匹配代理与保留效用为 30.14/61.21，WHP 为 53.37/61.03，Retain 为 12.29/59.30。指标一个更低不代表信息真正删除，另一个也不代表所有原能力保持。不采用操作方法、样例、配置或泛化到安全/合规。

### [#323 Specialist–MLLM REC extension v1](https://arxiv.org/html/2502.20104v1)

[2024 官版](https://aclanthology.org/2024.emnlp-main.864/)已有基础数据，本窗仅收新设计。v1 §IV–V Tables VIII、XI 的 Qwen2-VL-7B 微调，正例 Precision@1 64.45→79.00，负例正确拒绝 62.31→27.08；不是等负载或单因素贡献，也不拼成匹配对 Recall@1。候选漏框后选择器无法恢复，部署需独立确认无目标权限。

### [#391 GreenDFL v1](https://arxiv.org/html/2502.20242v1)

§3–5 按本地训练、网络传输与聚合估算能耗并用地点碳强度转换，对比设备、数据/模型、通信和参与者；所测方案本地训练主导。CPU 为 TDP/利用率估计，GPU 有功率采样，不是同口径全生命周期仪器读数，节点自报可信假设、链路成本与地区电力均会变，不能拿其中可再生比例场景换算大模型集群碳收益。只保分账机制与估算边界。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#400 Deep Tabular Methods with Temporal Shift v1](https://arxiv.org/html/2502.20260v1)

§3–6 严格把测试放在训练截止后，再对历史样本划分、训练末尾与验证代表性试验，加入基于多时间周期的 Fourier embedding。反证不是随机跨全部日期仍有效，而是历史内部方案不必牺牲最后的训练段；周期设定依赖数据，无季节性、结构性突变或 label 延迟时不能迁移数字。不以此撤掉未来留出或宣称 LLM 行为因果。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#426 NOMAE v1](https://arxiv.org/html/2502.20316v1)

§3.1–3.5 在可见点云周边预测 masked voxel occupancy，避免把输入恰好有点的位置本身透露给 decoder，并减小全空间成本；分层 mask 与多尺度目标分别消融。§4.4–4.6 nuScenes/Waymo 与 occupancy MAE 等对照的是静态点云预训及分割/检测头；不同密度和下游检测收益不同，没有时间表征或现场可靠性证据，未将结果移作动作权限。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#430 ARTalk v1](https://arxiv.org/html/2502.20323v1)

§3.2–3.3 先做因果多尺度 residual VQ，再将语音映射为运动状态；§4.1–4.4 与 AR、diffusion 动画比较，同报同步度、观感及窗口长度消融，8/25/50 帧的窗口不能视作任意服务预算。§5 现有头部运动更多从韵律获得，语义手势未证；取一般多媒体生成机制，不保留身份复刻方法或产品使用路线。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#455 Tactile Sensing v1](https://arxiv.org/html/2502.20367v1)

§III/§IV-A–D 在受控仿真用 SAC/MPO 和不同视觉误差、触觉布局比较，完美视觉反侧与带误差条件不应混算。低维接触量在所测两指任务有帮助，提高触点分辨率不必带来收益，且两算法趋势不同；仿真近似刚体接触，不认证真实传感器或灵巧手的一般结论。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#460 Tight Inversion v1](https://arxiv.org/pdf/2502.20376v1)

官方 v1 PDF §§3–5/Tables 1–2/Figs.9–11：实测文本描述精度与 input-image condition 对 DDIM 等反演的影响，固定图片评估重构，ReNoise 对照 LPIPS 0.1179→0.0877；加图像条件强度会增加源保真但在强端限制编辑，不能用 reconstruction 单指标估编辑性。编辑端使用文本/图片 CLIP proxy 且非普遍人类偏好，额外条件编码和迭代反演非免费。后续 [ICCVW 稿](https://openaccess.thecvf.com/content/ICCV2025W/P13N/papers/Kadosh_Tight_Inversion_Image_Conditioned_Inversion_for_Real_Image_Editing_ICCVW_2025_paper.pdf)不代替 v1。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#462 EDGS v1](https://arxiv.org/html/2502.20378v1)

§4.1–4.5 用稀疏 anchor/grid 和 time mask 界定哪些属性需要随时间查询，静态区不重复占用动态网络；§5.1–5.4 NeRF-DS、HyperNeRF 对比渲染质量/速度并消融 mask、anchor 与偏移方法。收益依赖场景静动比例与 mask 正确率，来自单目带姿态的视角重建，不能当作 3D 真值、动作反事实或在线延迟 SLA。AAAI 官版为同一家族，暂无在此之前公开具体正文的原件。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#466 Physics-Driven Data Generation v1](https://arxiv.org/html/2502.20382v1)

§IV–VI-A、Fig.4：重定向只解决形态几何，仿真的物理一致性优化才修正丢失接触，配模拟 imitation/diffusion policy 看示范附近收益。§VII 对远离示范状态的恢复较差，且主要验证 state-based 而非视觉读口。无真机操作/部署配方；替代路径包括保真实示范及单独测恢复状态覆盖。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#475 MuCIL v1](https://arxiv.org/html/2502.20393v1)

§3–4 用文本概念锚定 VLM 的可读特征，分别量 concept/class/link retaining，CIFAR-100、CUB、ImageNet-100 比较有无体验 ID 和 exemplars 的情形；CUB 的跨框架差异不只来自一个组件。标签与概念词表、replay 机会、类增量顺序和保留指标是结论条件，未证任意模型学到稳定可干预的知识图。AAAI 同题稿留家族链接，未把其会期当成更早公开日期。 [独立标准审阅](../_sources/daily-20250301/INDEPENDENT_C.md#第四批尾部十项)。

### [#611 CodeRAG-Bench v2](https://arxiv.org/html/2406.14497v2#S3)

旧版已有 canonical/oracle 与无检索。v2 §3.3 表 5 同 GPT-4o 的 ODEX 总体 44.6→44.2，而按低频库组成的 ODEX-hard 20.7→27.6。不能唯一归因库罕见程度，也不能把理想文档当真实检索质量；SWE-bench 摘要与表格的变化口径不一，不用于此命题。 [独立版差](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md#611679714854独立准入通过限所列差额)。

### [#679 ETHIC v2](https://arxiv.org/html/2410.16848v2#S5.SS4)

v1 已度量覆盖和位置；v2 §5.4 表 4、附录 F 分开回忆的 n-gram 重复与摘要片段重复。两者总体人口不同，不能互减；新对照不能说明高输入覆盖导致重复，也不等同事实错误或部署效用。 [独立版差](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md#611679714854独立准入通过限所列差额)。

### [#714 Relign v2](https://arxiv.org/html/2412.04141v2#S4.SS4)

v1 已定义误选工具和参数不完整等。v2 Fig.7/8 的 Llama 3.1 数据扩增可提高可靠通过但未持续降低工具或答案错误；Qwen2.5 固定 5K 比较的是模型体量，不是同一尺度变量。两组不推出变大就安全或已证真实环境结果。 [独立版差](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md#611679714854独立准入通过限所列差额)。

### [#854 High-dimensional Analysis of Distillation v2](https://arxiv.org/html/2410.18837v2#S3)

v1 的过参线性设定可因最小范数偏好存在较优代理；v2 §3 Proposition 2 在 n>p 及固定协方差/生成假设下，真参数位于风险最优集合，有偏 surrogate 不能更低、平局允许。附录 C.1 对参数区间称呼有不一致，不能借此推广到任意两阶段训练、有限样本或非线性大模型。 [独立版差](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md#611679714854独立准入通过限所列差额)。

### [#542 Preconditioned Diffusion Sampling v3](https://arxiv.org/html/2302.06504v3)

§4–5 表 4–6，同 NCSN++ 的 COCO 64×64 在 100 次与 2000 次求值下差距很不同。前版早有预条件方法，当前修订只收新增预算对照；固定步数不等相同墙钟，低 FID 不证条件保持。

### [#662 Training-free Diffusion Alignment v2](https://arxiv.org/html/2410.05760v2)

附录 F Fig.9 分别用 reward 调用次数和 wall clock 排序，较复杂近似只在前一种计费可占优；v1 同编号图不是这组对照。仅采用普通图像质量的计费差，未采用安全测试或推广到生产成本。

### [#681 FreCaS v2](https://arxiv.org/html/2410.18410v2)

附录 D 表 4–6 比较完整路线、20×10 波动分层和小样本人评；各阶段另训、骨干和预算可能共变，不能把全部局部质量改善归给频率预测。

### [#699 REMIX v2](https://arxiv.org/html/2411.07175v2)

§4.2 表 4 的 TriviaQA 在该设置 88.4 对 EWC 48.9；EWC 只用当前单 mini-batch 估 Fisher，行为正则另用参考 KL。不能推更强实现也必败，预算与切片不向全部任务外推。

### [#729 Generative Evaluation v3](https://arxiv.org/html/2412.14340v3)

附 B/C 的二维错位高斯例即使显著增样仍可近 1；原关于渐近条件的结果非此次机制。不把随样本增长的邻居数条件推广给固定 k、任意高维表示或所有质量判断。

### [#851 Endogeneity v2](https://arxiv.org/html/2410.01265v2#A3.SS2)

附 C.2 式 (61) 在两层受限构造加入两个 L2 项，谱半径条件随正则阵改变；这只证可构造参数，不证语言预训练学会内生性纠偏、工具变量普适无偏或部署可行。

### [#14 Human-rights response parity v1](https://arxiv.org/html/2502.19463v1)

§3.3、§4.2–4.4、§5.1 的两项协议统计对象不同：有些回答给出了明确结论，仍被第二项测量标记为引入相反立场（该文的操作化标签）。同批模型下分开看群体差异与题面敏感性，不能从同向或相关识别训练数据因果。问题和群体是作者选择的窄实验，自动判分及文本与真实决策的差距限制外推。

## 5. 缺口与下一步

**本窗终态保留项。** 以下缺的是已识别材料或目录的必要原件；目前不用于正面证据，不进入 Books，不支撑覆盖无遗漏。定点重开仅处理受影响事件，不重跑日、月或整个公告榜。

- **机构目录与 Anthropic 月档。** [机构 A](../_sources/daily-20250301/INDEPENDENT_ORG_A.md)：Google Research Publications 和 Meta/FAIR 的完整旧日档未恢复；只接受有日期边界且包含标题、分页和可打开正文的同期官方目录或等价快照。Anthropic Engineering、现行 Alignment 目录已由[非作者续页](../_sources/daily-20250301/INDEPENDENT_DAY.md#清稿日级复核)定界，不是待办；[独立 Alignment Science 月档](../_sources/daily-20250301/SOURCES_A.md#anthropic-历史分栏补核)的 Monitoring computer use via hierarchical summarization 与 Won't vs. Can't 仍缺足以确定北京时间归属的日期，只有绑定同一原件的同期带日期发布记录才重开，不入选。OpenAI RSS 卡片字段非独立复取，只有原始同期 XML 或可定时的独立发布记录才重开卡片，不重开已确认的模型事件。
- **其他目录。** [机构 B](../_sources/daily-20250301/INDEPENDENT_ORG_B.md)：Z.ai 的 2～3 月旧 Research 断面、百度早期文章目录与 02-28 定档原帖、MiniMax 当日旧目录均欠缺。需要可复取的同期官方分页或带日期的作者原件；排期不是机制，Image-01 宣传不是全目录。Seed 的窗口目录已查，技术修订另列。混元按用户停查，不访问、也不找替代源；只有解停才重开。
- **三项日期或版本归属。** [Moonlight](../_sources/daily-20250301/SOURCES_A.md#交付边界) 缺绑定同一 SHA/PDF 的当窗公开事件；四档归档的阴性结果不能证明窗外。 [DiffuSearch #185](../_sources/daily-20250301/ARXIV_AUTHOR_B.md#具名日期与范围边界) 缺早期会议同核稿的公开可见性及原稿；[FlexPrefill](../_sources/daily-20250301/SOURCES_B.md#flexprefill事件分离) 需 02-28 变更前后的可比原稿或作者公开的具体差额。三者仅凭对应原件重开，不把提交时间或现行成稿当日期证据。
- **arXiv 早期载体与具名修订。** [A 批](../_sources/daily-20250301/INDEPENDENT_A.md) #13/#37/#84/#91/#130/#131、[C 批](../_sources/daily-20250301/INDEPENDENT_C.md) #340/#357 和 [Replacement](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md) #566/#593/#595/#621/#630/#650/#663/#664/#673/#740，逐项停止点见回执。公告归属已明确不等于同核最早公开归属或修订差额已证；只以更早载体可见日期加同一正文、或可比较的前后版本重开。#137/#166 等仅在可独立取用、与不适宜内容分离的防御证据出现时重开。
- **不属本窗增量或不采用的主张。** #561 为窗前同核；#759 为纸面纠错，已存在的实现不作新算法。#153 已定点核固定 v1，静态检索和消融不足以改变在线索引设计，不作待处理。#552 不因范围纠正增加候选。µCode 的一般理论界、xAR 的特定端点与 SDM 的普遍性不从已采窄实证推得，只有独立论证或明确勘误才重开该主张。

## 6. 复核

复核者：Gibbs（非作者，日级协调复核）。
结论：通过

[清稿独立复核](../_sources/daily-20250301/INDEPENDENT_DAY.md#最终日级签收)确认 132 个唯一材料家族和 §4 一一对应，14 项 Books 整合均有写后核查。复用[原榜及 B 批](../_sources/daily-20250301/INDEPENDENT.md)、[B 补扫](../_sources/daily-20250301/INDEPENDENT_B_SUPPLEMENT.md)、[A 批](../_sources/daily-20250301/INDEPENDENT_A.md)、[C 批](../_sources/daily-20250301/INDEPENDENT_C.md)、[Replacement](../_sources/daily-20250301/INDEPENDENT_REPLACEMENTS.md)、[机构 A](../_sources/daily-20250301/INDEPENDENT_ORG_A.md)及[机构 B](../_sources/daily-20250301/INDEPENDENT_ORG_B.md)的逐项候选、重要排除和按理由分层抽查，未重读全部普通排除、附件或复现实验。§5 的外部保留项维持隔离。V3 结构与一致性校验、相对引用及 Git 空白检查通过；机器校验不替代语义复核。
