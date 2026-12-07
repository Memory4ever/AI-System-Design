# Daily Research — 2025-06-25

**规范：** V3
**窗口：** 2025-06-24 ～ 2025-06-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T16:24:43+08:00

## 1. 结论

本窗最直接的系统增量来自三种不同的“压缩”位置：GTA 改变模型的注意力图与 Value 读出；CommVQ 使可交换的 Key 码本运算绕开逐 token 的大矩阵运算；EQuARX 改变 collective 在哪一阶段及以哪种拓扑量化。三者不能由名义 KV 位宽、attention FLOPs 或裸 collective 倍数相互推导。另一条证据链来自 AViLA 与 VLM 自检：模型手上有一个答案、有足够证据以及能在正确时点作答，是三个不同的验收条件。

本窗 38 个候选家族均完成证据审阅与独立日级验收，其中 5 项为既有家族的重要修订，不重复评分。两处 Books 已落实并通过非写入者核对：GTA 的共享权重行与 head-specific 输出、CommVQ 的可交换码本读取。没有复现作者实验，没有确认生产性能。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 07-01 存档](https://web.archive.org/web/20250701212322id_/https://openai.com/research/)及日期主题查询；[官方 06-24 发布说明](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes) 至 07-17，命中产品配额/服务层，未披露底层调度机制 | 受阻 | 存档首页为专题入口，非逐日目录；不把产品条款改写为机制 |
| SRC-ANTHROPIC | [Research 06-25 存档](https://web.archive.org/web/20250625032059id_/https://www.anthropic.com/research)及日期主题补检；[Agentic Misalignment](https://www.anthropic.com/research/agentic-misalignment) 原站 06-20，不按 06-24 转述计入；新跨模型分析另见 arXiv | 受阻 | 存档仅概览；当前 Publications 未跨至目标窗 |
| SRC-GOOGLE-AI | DeepMind [06-24 On-Device 披露](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/)；[Research 六月博客](https://research.google/blog/2025/06/) 9 条已读日期，06-24 气候博客排除；[Pubs](https://research.google/pubs/) 限当窗主题补检 | 已检查 | 论文目录日粒度有限；On-Device 内部实现与完整运行数字未披露 |
| SRC-META-AI | [Research 06-25 存档](https://web.archive.org/web/20250625035424id_/https://ai.meta.com/research/)与官方域当窗主题检索，[V-JEPA 2](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) 06-11 窗外 | 受阻 | 存档是 FAIR 概览，06-24～27 的 Publications URL CDX 无 200；未恢复当日目录切片 |
| SRC-QWEN | [Blog p2](https://qwenlm.github.io/blog/page/2/) 降序切过 06-26 至 06-05，目标日没有条目 | 已检查 | 无；仅此目录 |
| SRC-DEEPSEEK | [公开研究与动态](https://www.deepseek.com/news/)、[06-25 主页存档](https://web.archive.org/web/20250625105359id_/https://www.deepseek.com/)顶栏 05-28 R1，日期域限补检及 06-23～25 新建 repo（0） | 受阻 | 当前和存档只给精选条目，新建 repo 不等于 release |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 降序切过 07-11 至 05-06、新建 repo（0） | 已检查 | 无具名技术事件；不外推既有 repo 的变更 |
| SRC-TENCENT-HUNYUAN | 用户明确停止，未访问或替代检索 | 受阻 | 本窗覆盖不含该入口，只有用户重新授权才恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 现行目录与日期主题查询；zai-org 新建 repo（0） | 受阻 | 未取得可逐日回查的历史目录 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation)、[Seed1.6 官方披露](https://seed.bytedance.com/en/seed1_6/) 明列 06-25；目标日官方域主题检索、已命中原稿和新建 repo（0） | 受阻 | 当前目录不能复原可逐日核验的 06-24 论文切片，无未决具名稿件；不把目录首段或空仓库响应当零命中 |
| SRC-BAIDU-ERNIE | [技术博客 06-30 存档](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)仅 06-30 正式开源；[ERNIE 4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)封面印 06-29，不能据此认定首公开日 | 受阻 | 未取得本日条目切片，非存档全部可见即完整 |
| SRC-XIAOMI-MIMO | [MiMo 论文/博客](https://mimo.xiaomi.com/) 目录越过 09-19 至 06-04；相关新建 repo（0） | 已检查 | 无具名窗内发布 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog) 与日期主题；M1、Hailuo 02 分别 06-16、06-18；新建 repo（0） | 受阻 | 没有可证明完整的 06-24 技术博客时间切片 |
| SRC-ARXIV | [当日官方 CS 列表存档](https://web.archive.org/web/20250624022202id_/https://arxiv.org/list/cs/new)，New/Cross/Replacement 856/79/492，全在单页；按主题切片取题摘、跨类去重与定点修订核对；详见 [发现底稿](../_sources/daily-20250625/DISCOVERY.md) | 已检查 | 仅此原榜与合同主题切片，非全分类逐项队列 |
| 补检：[Hugging Face 当日页](https://huggingface.co/papers/date/2025-06-24) | [当日 API](https://huggingface.co/api/daily_papers?date=2025-06-24) 39 条只补主题线索，不作为首发/结论证据 | 已检查 | 无；仅发现 |

未见必须启动会议/工程来源宽扫的触发；用户已停止的 OpenReview 原件未查。EQuARX 是作者稿里的 XLA 机制，不凭机构署名另触发 JAX release 历史扫。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GTA](https://arxiv.org/html/2506.17286v1) | 2025-06-24 | 共享 score/softmax 行与 head-specific latent Value 读出分离；2 + 2 + 2 = 6 | 深入完成 | 整合：MODEL-MULTI-HEAD-ATTENTION [Ch15](../../../../books/part-02-model/15-multi-head-attention.md#一个-gqa-分组例子) |
| [StageRoute](https://arxiv.org/html/2506.17254v1) | 2025-06-24 | 离散的部署可选集与逐请求路由同受容量和花费约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：研究路由控制模型，并非生产状态接口 |
| [Aha Moment Revisited](https://arxiv.org/html/2506.17417v1) | 2025-06-24 | 将 VLM 的候选生成、验证选择和自检行为代理分测；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：AGENT-REFLECTION [Ch80](../../../../books/part-07-agent/80-reflection.md#继续反思是否值得信息增益与干预净值) |
| [AViLA](https://arxiv.org/html/2506.18472v1) | 2025-06-24 | 按证据出现时点分开错答与过早/过晚作答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限时机标注和触发器比较，不外推运行时保证 |
| [EQuARX](https://arxiv.org/html/2506.17615v1) | 2025-06-24 | 用分阶段及不同 ring 拓扑暴露 collective 误差/带宽选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [CommVQ](https://arxiv.org/html/2506.18879v1) | 2025-06-24 | 将 RoPE 相容码本与 token 相关旋转分开执行；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-KV-CACHE [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维) |
| [VLA-OS](https://arxiv.org/html/2506.17561v1) | 2025-06-24 | 在共同架构族中控制比较规划表示和串联方式，也显示成本反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限于其架构族和 manipulation 对照 |
| [RoboMonkey](https://arxiv.org/html/2506.17811v1) | 2025-06-24 | 拆开动作候选覆盖、外部 ranker 与控制预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [MinD](https://arxiv.org/html/2506.18897v1) | 2025-06-24 | 快动作读取阶段性慢视频 latent，通过异步去噪训练作对接；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [VMem](https://arxiv.org/html/2506.18903v1) | 2025-06-24 | 用 surface 可见性反查已生成 view，区别短时窗口与几何索引；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#从规则检索到学习式-context-query) |
| [Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/) | 2025-06-24 | 本地离线 VLA 与较强旗舰版在作者任务中形成可比较部署分支；1 + 2 + 2 = 5 | 深入完成 | 仅报告：公开发布与评测条件，不当作新的控制机制 |
| [ConsumerBench](https://arxiv.org/html/2506.17538v1) | 2025-06-24 | 用共机工作流实测暴露独占评测不见的资源竞争与 SLO failures；2 + 2 + 2 = 6 | 标准完成 | 仅报告：端侧样例的工作负载证据，不给通用调度器 |
| [ReDit](https://arxiv.org/html/2506.18631v1) | 2025-06-24 | 离散组内 reward 加随机扰动再标准化，对平分组改变实际更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：研究配方的有限信号/代价，未据此改变 Ch33 的相对优势合同 |
| [RLPR](https://arxiv.org/html/2506.18254v1) | 2025-06-24 | 用参考答案的平均逐 token 条件概率差替换专用验证器奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限训练配方，参考答案和独立评价不可取消 |
| [LongWriter-Zero](https://arxiv.org/html/2506.18841v1) | 2025-06-24 | 对极长输出把奖励、长度约束和独立可验质量拆开，展示奖励失效；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-RLHF [Ch31](../../../../books/part-04-training-system/31-rlhf.md#长度奖励改变学习支持不只是节省输出) |
| [Why Do Some Language Models Fake Alignment While Others Don't?](https://arxiv.org/html/2506.18032v1) | 2025-06-24 | 多模型反侧区分观察到的行为差、归因及拒答测量；2 + 1 + 2 = 5 | 深入完成 | 仅报告：受控压力测试中的归因边界，不外推部署行为 |
| [Re-Evaluating Code LLM Benchmarks Under Semantic Mutation](https://arxiv.org/pdf/2506.17369v1) | 2025-06-24 | 同一代码任务的保义提示变体揭示单模板排名脆弱性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ReasonFlux-PRM](https://arxiv.org/pdf/2506.18896v1) | 2025-06-24 | 区分最终解答与输出或蒸馏的中间轨迹，旧 PRM 选轨结果作为反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限选择/训练协议，不把监督标签当因果步骤 |
| [OmniGen2 Technical Report](https://arxiv.org/html/2506.18871v1) | 2025-06-24 | 这天新增技术报告，拆分 text 和 image 生成读出并保留两种视觉证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 checkpoint 及合成判分，不将早先模型重新首发 |
| [SamS](https://arxiv.org/html/2506.17252v1) | 2025-06-24 | 固定偏好池也可按正在变化的 policy 信息调整下一批选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择代理、后训练模型与噪声分布受限。 |
| [UltraSketchLLM](https://arxiv.org/html/2506.17255v1) | 2025-06-24 | 权重被共享到 sketch 槽，索引省下的代价转移到冲突、重建与读 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型的准确率和实际访存取舍。 |
| [Low-rank momentum optimizer geometry](https://arxiv.org/html/2506.17475v1) | 2025-06-24 | 低秩参数空间上的动量迁移不能沿用全空间欧式坐标；2 + 1 + 3 = 6 | 标准完成 | 仅报告：数值结果不等大模型训练规模结论。 |
| [TPTT](https://arxiv.org/html/2506.17671v1) | 2025-06-24 | 把显式历史读口逐步与递推记忆结合，并以 LoRA 适配旧权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型适配不等无损替换。 |
| [LMD](https://arxiv.org/html/2506.17768v1) | 2025-06-24 | 用与权重尺度相关的更新/噪声控制低精度前向的舍入和尺度漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测训练路径，不能签发全状态低精度。 |
| [AdapThink](https://arxiv.org/html/2506.18237v1) | 2025-06-24 | 比较按组内模型反馈偏好反思转折和固定长度奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：反思词与真实推理纠错不是同一个度量。 |
| [SlimMoE](https://arxiv.org/html/2506.18349v1) | 2025-06-24 | 结构剪枝和阶段恢复相互制约，不能用一次剪后退化推断目标 MoE 尺寸不可用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：需同训练预算和硬件复核。 |
| [PCCoT](https://arxiv.org/html/2506.18582v1) | 2025-06-24 | 用旧轮状态并行提议连续思考，再迭代修正实际依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型受控仿真，不承诺任意轮数 equivalent。 |
| [UProp](https://arxiv.org/html/2506.17419v1) | 2025-06-24 | 区分当前轨迹内不确定性与上游选择造成的跨轨迹分歧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：估计器与选择性预测非安全保证。 |
| [UNIVERSE](https://arxiv.org/html/2506.17967v1) | 2025-06-24 | 分测 rollout 中执行动作和角色身份，并检验统一多任务评价器的分项退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟视频标签和人评边界。 |
| [ADSA](https://arxiv.org/html/2506.18226v1) | 2025-06-24 | 图像 AR 把风格、局部纹理与远程连续性绑定不同历史读口，另处置不可逆 KV 释放；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不外推到不同序列化、分辨率和 LLM。 |
| [MATWM](https://arxiv.org/html/2506.18537v1) | 2025-06-24 | 分开各 Agent 视角内预测、队友动作估计和训练期价值归因；2 + 2 + 2 = 6 | 标准完成 | 仅报告：游戏环境的交互预算证据，不认证 LLM 协作。 |
| [RDPO](https://arxiv.org/html/2506.18655v1) | 2025-06-24 | 用真实视频的噪声反演构造偏好对，检验反演深度与生成退化，而非把视觉真实性直接当物理真值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：后训练评价和数据构造代理仍有混杂。 |
| [4Real-Video-V2](https://arxiv.org/html/2506.18839v1) | 2025-06-24 | 把视角/时间连接的支集并进同一层，并用显式 Gaussian 状态检验重建；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测场景、同步视角与表示约束。 |
| [World Model and Physical Laws v2](https://arxiv.org/html/2411.02385v2) | 2025-06-24 | 重要修订：将外部预训练视频模型和视觉几何失败单列，不重复评分 | 深入完成 | 仅报告：新增反证范围，不证明所有架构无法泛化。 |
| [RAPID v2](https://arxiv.org/html/2502.20330v2) | 2025-06-24 | 重要修订：补检索准备费用和同条件 TriForce/MInference 对照，不重复评分 | 深入完成 | 仅报告：具体基线资格及请求长度。 |
| [HybridVLA v3](https://arxiv.org/html/2503.10631v3) | 2025-06-24 | 重要修订：扩大动作组合对照并改变个别表格的数据和口径，不重复评分 | 深入完成 | 仅报告：只用 v3 当前可核证据，不声称新架构。 |
| [DUMP v2](https://arxiv.org/html/2504.09710v2) | 2025-06-24 | 重要修订：增温度采样与贪心比较，并单列静态课程的概念讨论，不重复评分 | 深入完成 | 仅报告：所测强度/探索之间的证据。 |
| [SLED v2](https://arxiv.org/html/2506.09397v2) | 2025-06-24 | 重要修订：分报草稿长度、设备容量和单位 token 成本，收窄 RTT 证据口径，不重复评分 | 深入完成 | 仅报告：模拟负载不能替真实生产容量。 |

## 4. 证据与知识整合

### [GTA](https://arxiv.org/html/2506.17286v1)

exact-v1 §3.2–3.3：同 Q/K 映射的 heads 可以共用 softmax 行，但从分组 V latent 经各自的投影和当前 token gate 得到 head-specific 读出；K 和 latent V 分开存。标准 GQA 只共享 K/V，不共享组内不同 Query 的权重行。因此 GTA 不是 GQA checkpoint 的等价开关；减少独立权重行会改变表达自由度。§4.1 固定非 attention 结构比较约 160M、500M 模型；§4.3 的 GTA-1B 与 GQA-1B 都用 220B smollm-corpus token，支持该对照中的小 cache/质量取舍。§5.2 的 H100 LLM-Viewer 是估算，§5.3 另有 Transformers 硬件实测（服务器 prefill batch32、decode batch64，端侧若干 batch1，二者不混）；不采用统一 2×，未复现，完整线上并发/质量回归与 SLO 未披露。Ch15 在 GQA 独立归一化和 checkpoint 限制之后纳入“共享 softmax 行仍可保 head-specific latent 读出”，保留当前 token gate、失去独立评分及原 GQA/MHA 回退；不把效果写成等价演进。

### [StageRoute](https://arxiv.org/html/2506.17254v1)

exact-v1 §3–4 的固定段首以 reward 上置信界、cost 下置信界挑驻留集合；优化用的权重不是在线实际路由分布，段内从当前已部署集合逐请求选择。§5 的 regret 是所设分布/到达/预算和 oracle 口径，不能证明 production SLO。§6.2 用 Router-Bench 36,497 轮均匀采样，五个初始模型且每 5,000 轮模拟新模型进入，以固定场景比较累计 reward/cost；不是实服 trace、排队、切换时间或 GPU 装载测试。Ch62 的资格/预算跟进已有，慢驻留控制的进一步落地不能由这份模拟单独推出。

### [Aha Moment Revisited](https://arxiv.org/html/2506.17417v1)

exact-v1 §3.1–3.4、§4、§6。Ground truth 计算的是最终被选答案准确率，不是“至少一条候选正确”的 oracle coverage；在 GeoQA170K 过滤后的 754 道题、MathVista 及 Qwen 系 VLM 有限设置，同模型 best-of-N 验证和解码扩展不等；多数投票通常胜过自验证选择，检测到的回溯/核查行为不产生稳定可测净收益。Aha 是自动检测代理，不足以认定模型没有内部检查；真实视觉证据无效、外部 verifier 不可能获益也非结论。Ch80 已承载“生成更多/生成反思文字不能替代可行动检查与重新验收”，这项局部反侧不需重复补书。

### [AViLA](https://arxiv.org/html/2506.18472v1)

exact-v1 §3.2–3.3 区分过去、现在，以及未来预测和须等待未来观察的题；AnytimeVQA-1K 用多选准确率及相对证据可答区间的提前/迟到偏移衡量。§4.1 分开 query-agnostic 摄取、可检索 memory、evidence trigger；§4.2 约 1 fps、约 30 秒片段，2×A100 40GB，§5 在同一 Text Memory 对比 Binary QA、CoT 与较重检查。不能将某个平均有符号偏移当实际答题等待或 P95；也不能把在作者标注内答题取得的成功率视作真实因果预测、任意 deadline 或动作权限。Ch75 的后台摄取和 Ch81 的等待/派发责任分别保留；此处只报告时间分账实证。

### [EQuARX](https://arxiv.org/html/2506.17615v1)

exact-v1 §III–V，XLA/TPU 内把传输、解码和累加分块流水；reduce-scatter 每跳再编码会累积误差，双向 semi-loop 缩短累加链；只量化 all-gather 则另换误差/成本构成。§IV-A 的 4×2、4096² 张量与 BF16 对照展示最快 1.8× 只属于 collective microbenchmark。§V 是 TPU v5e BF16 权重的 Gemma 3 12B（4-way）和 27B（16-way）Prefill；部分质量差异有统计信号，也没有 decode/SLO 证明。Ch36 的多跳 partial sum、分组 scale、拓扑/误差及将 encode/decode 计入总账已经承载长效论点；这里留 TPU 实例。

### [CommVQ](https://arxiv.org/html/2506.18879v1)

exact-v1 §4.1–4.2 Eq.16–19 将 Key 的学习码本限制为与各自 2D RoPE 旋转可交换，使 query 与码本的一项计算可在同一步跨历史位置复用，仍对 token code 做位置相关读取；对未量化 K 不保证等价，不等于任意码本和任意 RoPE 可交换。§5.1 用 FineWeb-Edu 子集拟合，在 Llama-3.1-8B-Instruct 对照 FP16、KIVI、KVQuant、VQLLM，分别报告 LongBench/InfiniteBench 以及 GSM8K，平均与单任务不混。§5.6 把 optimized vs naive 的解码比较与 Triton kernel 的实测容量区分，H100 80GB 的样例不能顶替 RTX 4090 端到端预填充、线上并发或 SLO。Ch45 在 VecInfer 的直接读码本后纳入可交换码本分支，把原始 RoPE 坐标合同、每位置旋转、同量化重建边界与常规量化/FullKV 回退保留。

### [VLA-OS](https://arxiv.org/html/2506.17561v1)

exact-v1 §3–4.2、§4.5、§5。在 ActionOnly / Integrated / Hierarchical 族中区分规划作训练辅助与把显式规划成为运行时输入；LIBERO-LONG 10 个长跨度任务，每任务 50 条示范。受测语言头的 AR 生成成本较慢，图像/视觉锚定表示常有优势，但从头训练的显式 Integrated 也会退步，不能把层级和视觉在全部负载视作保证。8×A100 的训练成本按每步时间外推，不等于硬件上实际完整运行；真实控制与安全继续由独立边界判定。

### [RoboMonkey](https://arxiv.org/html/2506.17811v1)

exact-v1 §3 先在 Bridge V2 比较候选对参考动作的现成误差，而 §4–5 用单独 verifier 选取在有限控制任务中执行的候选；候选扩展、学习排序以及实际闭环成功三个指标不可相互替代。SGLang 重复采样优化仍不能抵消所有多候选+评分成本，§6 保留高频控制的局限。Ch26 已要求预测和排名不能替代物理约束或真实反馈，控制器持有动作接纳；此处不写可执行操作配方或安全保证。

### [MinD](https://arxiv.org/html/2506.18897v1)

exact-v1 §4.1–4.4 低频视觉与高频动作 diffusion 各有 scheduler；动作通过 DiffMatcher 消费部分去噪的视频 latent。§5 在 RLBench 7 项仿真及 Franka Research 3 四项实机任务核对，实机每项 100 条训练示范、20 次评价，同一实验设置；视觉/适配/学习方式不全相同，不能从表格隔离整个架构的独立收益。Ch26 已有快动作读取低频、会陈旧的预测上下文及 refresh 与独立 safety envelope；局部仿真成功不增加执行权限。

### [VMem](https://arxiv.org/html/2506.18903v1)

exact-v1 §3.1 与 §4.1–4.6：每个粗 surface primitive 保存观测它的历史 view ID，对目标 camera pose 用可见 surfel 选择少量旧 view 供生成器使用。RealEstate10K 训练、同域及 Tanks-and-Temples；cycle 和长短步路径分测，消融比较时间最近与 FOV 代理；不能证明不可见面、动态场景、真实物理或总常驻内存有固定上界。Ch25 已承载 scene-state 地址、可见性、view 检索和生成回写不是原观测的区分；此处补报告的早期实例。

### [Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/)

以 06-24 官方发布本文的 Performance / Adaptation / Safety 三节为事件原件。三月挂载的 [Gemini Robotics 原技术报告](https://arxiv.org/html/2503.20020v1)提供家族技术背景，不回填为这个发布版的端侧实现。作者公布本地无网络推理、视觉/语义/动作一般化 9 tasks 的图、与旗舰及未具名“先前端侧最佳”对照；7 task 低样本适配另测，SDK 首发仅 qualified testers。芯片/系统环境、模型精度、控制频率、端到端 P95、各独立控制门及完整数据条件 Not Disclosed。无网络并不等于安全模式或足以替代低层控制；发布事实不改 Ch26。

### [ConsumerBench](https://arxiv.org/html/2506.17538v1)

exact-v1 §3.2 将应用启动、执行和清理编成 DAG，分别记多应用的延迟/SLO 与资源；§4.1/4.2 的独占与共机比较中，大图像生成 kernel 使字幕小 decode kernels 等待，说明“模型都放得下”不足以判该共机设置的时限；§4.4 的 Apple Silicon 不是同一 NVIDIA 配置。§6 不覆盖端云混合和若干分区机制，不能从局部饥饿现象推出任何资源共享都更差，或给通用调度器的性能保证。

### [ReDit](https://arxiv.org/html/2506.18631v1)

exact-v1 §4 先给采样候选的离散 reward 加均值为零的随机扰动，再构造组归一化 advantage；平分组获得的是人工随机差异，不是新增真实正确标签。§5.1–5.3 的 GSM8K / MATH、多个模型以及扰动幅度/连续 reward 对照说明收益依评估分布和原 reward 结构；不能把注入前零均值转成非线性归一后目标或无偏收敛证书。训练步数不是 wall time/全部 rollout 与调参预算，未采用摘要的通用倍数或“无 reward hacking”结论。

### [RLPR](https://arxiv.org/html/2506.18254v1)

exact-v1 §2.2–2.4 从有／无所生成 reasoning 时参考答案的平均逐 token 条件概率之差构造 reward，并筛低标准差组；不是整条答案序列似然，省专用验证器也不等于不用答案监督。§3.1/3.4 以非数学训练题、Qwen/Llama/Gemma 分支和多 benchmark 完成配方与消融；同义答案、错误 reference、模型自身概率偏差及额外对照前向均须另计，不推广为通用 verifier。

### [LongWriter-Zero](https://arxiv.org/html/2506.18841v1)

exact-v1 §2.1–2.4、§3.1/3.3、§6：从 Qwen2.5-32B 或长语料继续预训练版开始，GRPO 用长度、写作等条件奖励，SFT 比较使用同类 base 但有不同训练数据路径；WritingBench 与 Arena-Write 各有受控评审，不能代替独立事实终验。因奖励可被满足表面特征，作者报告重复式拉长与写作评分偏好两类失败。Ch31 已将 return 构造、目标长度奖励、重复与独立质量评价分开；“没有长文 SFT 教师”不等于没有数据、人工偏好或 reward model 训练。

### [Why Do Some Language Models Fake Alignment While Others Don't?](https://arxiv.org/html/2506.18032v1)

仅保留防御评价判断。exact-v1 §3.2、§4.6、§5.1、§6：同压力测试在 25 个模型中仅五个显示作者定义的明显行为差，而只有一个型号的主要差异对假设具有较一致的证据。拒答率、base/checkpoint 差异、行为归因和真实部署风险不是同一测量对象；其他模型未测见相同行为也非“已安全”。不采用规避方法、复现流程或操作性细节，不移入 Books。

### [Re-Evaluating Code LLM Benchmarks Under Semantic Mutation](https://arxiv.org/pdf/2506.17369v1)

exact-v1 PDF §3.3、§4.2、§5、§6.3。对提示模板结构作有界改写，再做相依字段的一致性检查和人工语义复核；以同版题目/模型比较原版与变体得分、排名。受测 8 类代码 benchmark task、10 类开源模型、每任务约 100 模板，并不涵盖用户自由变化或其他任务语义；原模板、语义校核、输出解析失败与独立测试分母仍须分别记录。Ch66 已具体保留“固定模型和数据不等输入接口不变”、保义前提与配对排名核查，不新增平行知识点。

### [ReasonFlux-PRM](https://arxiv.org/pdf/2506.18896v1)

exact-v1 PDF §3 的分布错位检查，将旧 PRM 评分后选出的 1,000 条 trajectory/response 样本用于下游小模型 SFT，和人工精选等分开比较；仅用 final response 与用输出或蒸馏记录的中间轨迹并非同一输入。§4.1 Eq.10 用逐步及整轨两个损失联合训练同一评分器；引言的 10K 与附录 C.1 中具体 1,000 条联合标注设定口径不同，不采无条件的训练规模；附录 C.2 的 10K 题目是下游 GRPO。§5 的离线选择、RL 与 test-time reranking 是不同协议，不能平均为过程真值；轨迹可见、标注身份、迁移和评估成本均需另验。

### [OmniGen2 Technical Report](https://arxiv.org/html/2506.18871v1)

[作者仓 News](https://github.com/VectorSpaceLab/OmniGen2#-news) 分别记 06-16 权重发布、06-23 推理依赖调整、06-24 报告可用，与 arXiv 当日原公告相符；本项只审报告，不把权重提前公开写成当日新模型。exact-v1 §2.1–2.3：冻结 MLLM 以保已有理解，AR 输出特殊标志交给独立图像 diffusion；图像条件并用 backbone 语义特征和 VAE 细节，不让所有条件挤进固定少量 learnable queries。§5.1–5.4 分别测理解、生成、编辑与条件一致性；GenEval 有改写前/后不同变体，OmniContext 自建评价，不能归因单个分支或证明保留任意输入能力。仅保这份模型实现的决策例，未实跑权重或服务。

### [SamS](https://arxiv.org/html/2506.17252v1)

§§3–4 将配对选择转为随 policy 状态变化的调度问题，由当前表示和反馈更新选择，无需改 DPO loss。§5 把跨任务评价、对标签扰动的表现和额外调度成本分开；静态集、评估 judge 与训练模型影响结论，不能把被选择样本认证为真实人类偏好。

### [UltraSketchLLM](https://arxiv.org/html/2506.17255v1)

§3.1–3.5 用由位置计算的映射代替逐权重索引，多个权重撞同一槽，另对重要权重分配容量、以压缩感知微调补偿。§4 的 Llama-3.2-1B perplexity 和读出测时各自受约束；名义 bit 不含全部元数据和访存中转，读取冲突与运行时重建不能忽略。

### [Low-rank momentum optimizer geometry](https://arxiv.org/html/2506.17475v1)

§§3–4 在低秩矩阵随训练更新坐标时迁发动量/统计，不把上一坐标的动量无条件当作新切空间的向量。§5 是视觉小模型低秩训练及 DeBERTaV3-base/GLUE 适配，不是 LLM 大规模预训练；几何一致、存储和真实 step 成本需要分别测。

### [TPTT](https://arxiv.org/html/2506.17671v1)

§§3.2–3.5、§4 用 memory as gate 与混合 linearized 模块渐进适配旧模型，检验显式读取和可持续记忆的取舍；LoRA 消耗训练数据和激活状态，不使旧 attention 语义等价。§5 的约 1B MMLU 一样本评测和训练度量，不证明任意长度传播、所有接口兼容或服务延迟。

### [LMD](https://arxiv.org/html/2506.17768v1)

§§3–4 对有限精度前向试验乘性更新、正则与噪声，并单独做去除组件的对照。表 1 的 GPT-2/ViT 训练与有限重跑支持所测微尺度配置下的稳定性比较；不由作者的先验解释推出硬件噪声等价，也不外推全 backward、optimizer state 或端到端训练的低比特收益。

### [AdapThink](https://arxiv.org/html/2506.18237v1)

§4 用每题样本组的正确率作为置信代理，将成败与反思词偏好结合；§4.2 在同一问题的多个 response 中先超采样再按熵减采，不改变题目选择。§§5–7 比较固定长度压力并消融奖励/选择。约束不同的训练及测试长度不能拼成净计算节约；反思词更少也可能只是适应计数，无法给开放任务或正确停止签证。

### [SlimMoE](https://arxiv.org/html/2506.18349v1)

§3 以分阶段剪小 expert/模型并重新蒸馏替代一次大幅剪除；§4.2–4.5 比较一次、反复和跨中间阶段方案，以及何时转阶段。Phi 家族的参数、吞吐与任务质量都需绑定同尺度、配方和实际激活；不把一次模型对照推广到任意专家均衡或通信吞吐。

### [PCCoT](https://arxiv.org/html/2506.18582v1)

§3 用 Jacobi 读上一轮 latent 以便同轮算多个位置，额外迭代再传播依赖；§4 的 GPT-2 Small、GSM8K-Aug 受限对照按迭代数及隐藏位置量比较准确率。表 2 在 A6000、batch 100 计问题与 CoT token 的处理，不含最终答案生成，不等整个请求；不保证有限轮等价于逐位置执行，也不类比普通 token 提交。

### [UProp](https://arxiv.org/html/2506.17419v1)

§3 用轨迹依赖的条件分布和点互信息候选估计先前步骤的不确定性传播；该统计对象需要多条可采样轨迹，不能用单次回答置信等价替代。§4 报选择性预测、样本成本与分量消融，在具名 AgentBench 和 QA 设置内检验。轨迹分歧不是出错后的因果鉴定，更不能取代实际环境安全门。

### [UNIVERSE](https://arxiv.org/html/2506.17967v1)

§§3–6 以统一 VLM 同时评角色/动作，但保存二元、选择、自由文本的不同解析。实验和附录人评显示统一训练不必在每项都领先（角色识别有更强基线），角色相似单分也不能代表长期响应同一 action。所测模拟范围的评价代理不取代因果轨迹/控制有效性。

### [ADSA](https://arxiv.org/html/2506.18226v1)

§§3–4 基于图像 AR 的早期全局信息及邻域纹理，运行时选不同历史位置，再按同一条件更新保留 KV；缩小本步注意力读集合不等可以安全删除所有未读项。§5 的 ImageNet/COCO 分辨率和 token 预算分表，须保图像质量/上下文量与缓存峰值的分账。

### [MATWM](https://arxiv.org/html/2506.18537v1)

§3 的 decentralized imagination 从局部观测预测状态和队友动作；§3.2 各 Agent 的 critic 只用自己的状态（内含预测的队友 action logits）与自己的 action，不接真实联合状态或一个集中 critic。近期 replay 应对策略改变，但可能压掉稀少旧环境。§4 的 SMAC、PettingZoo、MeltingPot 与消融是特定协作任务样本预算，不是开放式语言 Agent 或真实环境的可靠性结论。

### [RDPO](https://arxiv.org/html/2506.18655v1)

§3.2 将真实视频映到扩散中间状态，再逆向采样组成偏好对；迭代改变采样深度与模型阶段，生成样本并不自动带真实物理标注。§4 把 LTX 与另一 10B 系统、人工偏好数据对照、模型独立比较分开；视频动作连贯、人评与实际物理状态不能互代。

### [4Real-Video-V2](https://arxiv.org/html/2506.18839v1)

§3.1 将同一帧、同一相对时间或同一视角的候选边联合读取，区别顺序的两次注意力和双流并排，再用 §3.2 生成时变 Gaussian 状态。§4 分别评价同步多视视频和重建；特定数据集质量与重建一致不认证任意视角精确、物理交互或在线实时性。

### [World Model and Physical Laws v2](https://arxiv.org/html/2411.02385v2)

相对 [v1](https://arxiv.org/html/2411.02385v1)，本版附录 D 新增外部预训练模型与微调对照，附录 E.4 补组合及视觉几何反例，附录 F 对照既有 ID/OOD 工作。核心 ID/OOD 测试与 §5.5 的视频歧义不是本次新增。看起来合理的视频不等于同一真实状态，额外案例不能推广到所有视频模型。

### [RAPID v2](https://arxiv.org/html/2502.20330v2)

相对 [v1](https://arxiv.org/html/2502.20330v1)，v2 附录 D 拆单步 FLOPs、在线上下文索引与检索费用，附录 E 新增 TriForce 与 MInference。前者另用 LWM-Text-Chat-128K 以避开现有 TriForce/GQA 的实现限制，后者用 Llama-3.1-8B；不能拼成同一硬件/目标/预算的总体胜利。没有删除 target 验证，也不采用宣传倍率。

### [HybridVLA v3](https://arxiv.org/html/2503.10631v3)

相对 [v2](https://arxiv.org/html/2503.10631v2)，§3.2 表 1 在 10 个 RLBench 任务中比较仅用 Diffusion 动作或仅用 AR 动作，两者都由联合训练模型产出，组合执行另见表 2–3。表 2、3 与 §4.3 表 5 的行/指标及硬件任务说明也有改动；旧值不并用。单臂和双臂观测数、可参加基线与人为成功判断不同；受测配置的互补性不证明通用动作误差界或实机控制安全。

### [DUMP v2](https://arxiv.org/html/2504.09710v2)

相对 [v1](https://arxiv.org/html/2504.09710v1)，保留 UCB 数据分布的调度主体；v2 §4.3 在 Setting 1 实测温度采样与贪心，附录 C 的静态课程是概念比较，实验比较的是均匀与自适应设置，不能把静态启发式当第三个实测基线。逻辑难度切片与数学子集的表现需绑定基座和监督分布，不由 advantage 规模推出课程全局最优。

### [SLED v2](https://arxiv.org/html/2506.09397v2)

相对 [v1](https://arxiv.org/html/2506.09397v1)，v2 §IV-B/C 换成调草稿长度与设备容量、成本/吞吐的证据，并不保留 v1 独立 RTT 扫描小节。动态起草和集中验证不是新版才提出；Raspberry Pi 与集群基线结合 Poisson 负载或 CAPEX/OPEX 假设，不签实际网络波动、端设备规模或服务 SLO。

## 5. 缺口与下一步

- 本窗没有尚可执行的待办；[具名原稿、修订和排除依据](../_sources/daily-20250625/DISCOVERY.md#分层筛选与处置) 已审，两处已整合段落有写后检查。
- 本窗终态保留项：OpenAI、Anthropic、Meta、DeepSeek、智谱、Seed、百度和 MiniMax 的历史源缺口见 §2，仅存档概览、现代入口或具名查询，无法代替本窗可追溯的历史逐日切片；不用于正面证据，不进入 Books，不支撑无遗漏或性能/安全保证。恢复材料为本窗原始目录或日期可核的官方具名条目，届时定点重开相应源。腾讯混元及已明示停查的 OpenReview 身份不追溯替代，只在用户解除停止后检查相应条目。
- 窗外线索不阻塞本窗：V-JEPA 2（06-11）、Anthropic Agentic Misalignment（06-20）、MUVERA 博客及 Seed1.6（06-25）、Qwen Unified Multimodal（06-26）与 Qwen VLo（06-27）均不迁入本窗。ERNIE 4.5 近窗正面首公开证据待所属日处理，封面日期不作本窗证据。Gemini Robotics 三月版本只作本窗发布的外部背景。

## 6. 复核

复核者：`/root/audit_20250625_fresh`（非日报或书稿作者）
结论：通过

独立核复 38 家族：原榜 32 项 arXiv 新稿、5 项精确重要修订及 1 项 DeepMind 原始发布；逐项校对关键机制、评价条件与处置。修正 MATWM critic 的局部状态、PCCoT 计时范围、RLPR 概率合同、ReasonFlux 联合损失、AdapThink 采样单位、HybridVLA 路径对照、物理世界模型修订位置和 DUMP 基线后读回通过。7 项具名纠错、安全、反证或修订排除与 5 个分层 arXiv 负例，以及若干机构原件和 OmniGen2 事件边界亦已复核；未重读其余宽榜或查询用户停查项。

对照精确原文公式和 Ch15、Ch45 实际写入；写后复核当前分别定位第 203/205 行及 1254/1256 行，两处正文和前后衔接均通过，Ch45 行号因章节其它编辑后移。[原写后记录](../_sources/daily-20250625/DISCOVERY.md#books-写后核对)保留审核时的坐标。机器 V3 校验只确认结构与一致性。
