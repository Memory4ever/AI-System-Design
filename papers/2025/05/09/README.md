# Daily Research — 2025-05-09

**规范：** V3
**窗口：** 2025-05-08 ～ 2025-05-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T20:21:27+08:00

## 1. 结论

多模型服务的显存可以在模型之间按空闲物理页重新分配，不必以整卡或固定分区为唯一单位；扩散采样也可在特定 DDPM 表示下，用同一个去噪器推测多个候选步，再校正首次拒绝。两项进入对应书稿，写后复核已通过。另两项首批结果表明，搜索 RL 的**训练环境**和部署时的真实证据不应混为一谈，轻量检索门控也只是用更多检索换更少模型调用，不是免费的准确率提升。

已定日、准入的 arXiv 候选共 16 家族：12 项完成标准审阅，3 项完成深入审阅，1 项因必要正文缺失而保留。3 项写入书稿并通过独立写后核验，1 项的具体机制已有覆盖。WATCH 用窗外的作者纠错限定首版结论。311 条是分类及提交窗元数据响应，不是当天首发或贡献总数。独立验收已通过；未定日、未取得正文及访问停止的材料均在 §5 单列，不作为采用证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/)、[官方 RSS](https://openai.com/news/rss.xml) 1421 条中 7 条为本窗；正文限定为存储驻留的 [区域发布](https://openai.com/index/introducing-data-residency-in-asia/) 不含推理执行地；产品用例与政策人事不入。查五月 API 记录并核 [RFT 发布帖首条时间](https://community.openai.com/t/1255539.json)，为北京 5/9。 | 已检查 | RSS 只证明可见目录结果。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 通过日期主题检索定位 [API Web Search 发布](https://www.anthropic.com/news/web-search-api)，核页面原字段及 [May 2025 release notes](https://platform.claude.com/docs/en/release-notes/overview)。 | 受阻 | 原件只有源日 May 7，未得可信时区/首发时刻，无法限定到北京 5/8。不是零命中。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/blog/) 与 [Google Research 2025 年五月博文归档](https://research.google/blog/2025/05/)，后者逐日夹住 5/12→5/7→5/6；[Gemini 2.5 Pro I/O 预览](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/) 原页 5/6，5/20 为另次更新；论文目录配合日期主题检索。 | 已检查 | 限定月档、主线模型与可检索出版切片，不推定全论文首发。 |
| SRC-META-AI | [AI Research](https://ai.meta.com/research/) 和 Llama、FAIR 官方站限定日期/主题检索，检查首结果页；具名 [Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/) 4/5、[FAIR 新一批报告](https://ai.meta.com/blog/meta-fair-science-new-open-source-releases/) 5/14，未命中该日主线发布。 | 已检查 | 现代发布目录不是完备的历史日表。 |
| SRC-QWEN | [旧博客第 2 页](https://qwenlm.github.io/blog/page/2/) 中 6/5 与 4/29 两篇跨过窗口，止于第 3 页首条 3/28；范围内未见团队模型博客新项。 | 已检查 | ZeroSearch 是 arXiv 论文，未重复记作 Qwen 模型事件。 |
| SRC-DEEPSEEK | [官方 API 新闻序列](https://api-docs.deepseek.com/news/news250528/) 5/28 和 3/25 相邻，核 [模型总览](https://deepseek.com/en/transparency/)；该间隔未见另有主线模型发布。 | 已检查 | 只限已检查的模型与 API 发布入口。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 日期段跨过 5/6 API 与 7/11 K2，止于 4/7；Kimi-Audio 与 Kimi-VL 的当窗官方 commits API 都空；[Kimi-Researcher](https://github.com/MoonshotAI/Kimi-Researcher/blob/project_page/index.html) 日期 6/20。 | 已检查 | 目录与两个具名仓库，不声称全组织无遗漏。 |
| SRC-TENCENT-HUNYUAN | 遵守持续的访问停止；不访问、替代、重试、委派。通用元数据看到作者归属后止步。 | 受阻 | 用户授权恢复前不重开；不支持任何覆盖或贡献判断。 |
| SRC-ZAI | [Research 首入口](https://www.zhipuai.cn/zh/research) 与 [官方发布说明](https://docs.z.ai/release-notes/new-released) 可见清单，再核 [GLM-4 News](https://github.com/zai-org/GLM-4#news) 4/14（32B）与后续 7/2（4.1V）；当日无具名相关结果。 | 已检查 | 当期切片主线发布，不推断整个研究库无条目。 |
| SRC-BYTEDANCE-SEED | [Frontier Blog](https://seed.bytedance.com/en/blog_list/frontier-research)、[Model Portfolio](https://seed.bytedance.com/en/seed_model_portfolio)、[官方论文](https://seed.bytedance.com/en/public_papers) 看 Foundation/Multimodal/Agent 的日期主题切片。4 月 UI-TARS、5/12 Embedding、5/13 Seed1.5-VL 与 5/28 BAGEL 不落窗。 | 已检查 | 论文默认首屏不是全部 14 页；日期定检不遍历其他主题。 |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/) 和 [ERNIE 官方库](https://github.com/PaddlePaddle/ERNIE)，[Q1 季报](https://ir.baidu.com/static-files/c7829ce4-c8a1-4032-8e66-8ff23365fc0f) 的模型升级在三、四月，[4.5 技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 标 6/29；5.1 的 5 月页是 2026 年。 | 已检查 | 仅覆盖具名模型和公开技术报告切片。 |
| SRC-XIAOMI-MIMO | [MiMo 站点](https://mimo.xiaomi.com/)、[官方仓](https://github.com/XiaomiMiMo/MiMo) 的当窗 commits 命中一条 [9f9a5e25](https://api.github.com/repos/XiaomiMiMo/MiMo/commits/9f9a5e252891000095f70f0c92e0d335becaaff3)，修改原 PDF；未见其他当窗日志。 | 受阻 | 父、子精确 PDF 响应在相同字节数处超时，未取得完整可比较正文，不能判定实质修订。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)与 [Agent Research](https://code.minimax.io/docs/techblog) 可见时间段，从模型、语音生成和 Agent 主线日期检索定点核 Speech-02 [4/2](https://www.minimax.io/news/speech-02-series) / [5/16](https://www.minimax.io/news/minimax-speech-02) 原帖，均为窗外。 | 已检查 | 归档首屏与定点主题查询，不断言全站无遗漏。 |
| SRC-ARXIV | 12 类 Atom 提交窗 311 条，页起点 0、上限 750；当日 DOI 注册段做主题补检，再核精确 v1 与公告下界。[查询和停点](../_sources/daily-20250509/RESEARCH_20261122.md#1-日期查询与停止位置)。 | 受阻 | 16 个确定候选；另 13 项早交稿包络跨日及 SwarmBench v1 正文不可得；不作全站覆盖主张。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Diffusion Models are Secretly Exchangeable: Parallelizing DDPMs via Autospeculation](https://arxiv.org/html/2505.03983v1) | 2025-05-08 | 特定 DDPM 重参数与同方差耦合允许同一去噪器推测后保持目标分布；3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#draft--exact-verification) |
| [Prism: Unleashing GPU Sharing for Cost-Efficient Multi-LLM Serving](https://arxiv.org/html/2505.04021v1) | 2025-05-08 | 跨模型物理页预算与全局放置/本卡请求准入分工；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer) |
| [LLM-Independent Adaptive RAG](https://arxiv.org/html/2505.04253v1) | 2025-05-08 | 外部特征代替门控模型不确定性估计，对照给出检索与模型调用交换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 Llama/BM25 的代理指标，不改变书稿中控制权与事实证明的分工。 |
| [ZeroSearch](https://arxiv.org/html/2505.04588v1) | 2025-05-08 | 用相关/噪声文档模拟器与课程代替 RL rollout 的实时搜索环境，保留检索动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有界训练环境实例，不能从该 QA 对照推导通用迁移或更改可信证据要求。 |
| [Divide, Optimize, Merge](https://arxiv.org/html/2505.03973v1) | 2025-05-08 | 全量轨迹越过上下文预算时，分组优化并在递归合并节点用并集任务重测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该树切分和合并的改进依赖任务及验证预算。 |
| [X-Reasoner](https://arxiv.org/html/2505.03981v1) | 2025-05-08 | 文本 SFT/RL 对已经具备视觉输入的 VLM 也有跨模态收益，域内监督仍有反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已具备视觉表征的单路线条件，不是免视觉训练。 |
| [Iterative Orthogonalization Scaling Laws](https://arxiv.org/html/2505.04005v1) | 2025-05-08 | 宽度会改变归一化随机矩阵小奇异值的分布，固定步近似正交化可能丢失方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是实际梯度或端到端训练 scaling law。 |
| [SLOT](https://arxiv.org/html/2505.04016v1) | 2025-05-08 | 生成与结构化交给不同模型，schema 和原文内容是否保留可单独验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：增加后处理模型，并非通用工具调用安全证明。 |
| [CountDiffusion](https://arxiv.org/html/2505.04347v1) | 2025-05-08 | 同一噪声重启后用中途计数/定位约束局部候选，区分感知错误与生成约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：任务特定计数，并非一般约束采样或保分布。 |
| [Benchmarking LLMs' Swarm intelligence](https://arxiv.org/abs/2505.04364v1) | 2025-05-08 | 限制局部视野与通信，提出与全局观测不同的协作测量合同；2 + 2 + 2 = 6 | 受阻 | 暂缓：缺 v1 的控制变量、结果表与局限。 |
| [OBLIVIATE](https://arxiv.org/html/2505.04416v1) | 2025-05-08 | 把受控遗忘、保留集效用和文档级残余记忆拆开评价，并改写训练损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可观察行为与代理审计不证明任意恢复风险消失。 |
| [Pangu Ultra MoE](https://arxiv.org/html/2505.04519v1) | 2025-05-08 | MTP 主体、输出头及 loss 主导 VPP 局部热点，按实测开销拆分而不平均数层；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 异构分区](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)。 |
| [Beyond Theorem Proving](https://arxiv.org/html/2505.04528v1) | 2025-05-08 | 将求答案与证明答案拆成可验证终态，单独校验两个受限命题是否等价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖形式化已正确、Lean 可表达和等价测试域。 |
| [ABKD](https://arxiv.org/html/2505.04560v1) | 2025-05-08 | 通过双参数蒸馏散度调节难度与学生自信度的集中效应；2 + 1 + 2 = 5 | 标准完成 | 仅报告：条件依赖 teacher、student、数据和超参数。 |
| [OpenVision](https://arxiv.org/html/2505.04601v1) | 2025-05-08 | 一套视觉预训练消融与下游对照揭示分类/检索分数不能代签 VLM 表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种 LLaVA 连接范式内的观察，保留独立任务验证。 |
| [WATCH](https://arxiv.org/html/2505.04608v1) | 2025-05-08 | 区分可适应输入漂移与该报警的改变，给出带前提的顺序告警机制；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-MONITORING` [Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md#shift-alarm-与安全放行权必须分离)，采用修正后的条件与反例。 |

## 4. 证据与知识整合

### [Diffusion Models are Secretly Exchangeable: Parallelizing DDPMs via Autospeculation](https://arxiv.org/html/2505.03983v1)

v1 §3–5/Algorithms 1–3/Theorems 3–4：用提交态的模型预测节省连续候选步的起草计算，再沿猜测前缀并行重算各步均值。两个条件高斯同方差，反射耦合保留目标过程，首次拒绝只校正该步，随后候选作废。该保证针对声明的离散过程，并行深度上界还要看协方差和步长；不保证总调用量、逐路径相等或任意 diffusion sampler。§6 的 Stable Diffusion v2 是 1000 步、多张 A40 的有限对照；pixel 例子通信相对更重，单 GPU 批处理的控制结果也包含个别反退。本段不采用可推广的速度数字。书稿 Ch24 补了连续目标的候选/验收分工，与离散目标案例并存。

### [Prism: Unleashing GPU Sharing for Cost-Efficient Multi-LLM Serving](https://arxiv.org/html/2505.04021v1)

v1 §§5–7/Alg. 1–2/Figs. 7、11：按需绑定物理页，空页才返给共享预算；模型布局与 KV 内容保持引擎自己的身份。全局用 SLO 加权到达率和剩余 KV 容量排放置，局部依据请求紧迫度、剩余资源做准入。所测 H100-80G 集群回放 Hyperbolic/Arena-Chat，单模型独占 p95 再调倍率定义 TTFT/TPOT 要求；局部回放中动态策略允许更高到达率，但 MuxServe++ 本身已配按需分配，不能把差异解释成单一 allocator 改进或通用成本下降。Ch56 将此分支放在整卡跨模型移交之后，也不混同后文 WarmServe 的冷启交接暂借容量。

### [LLM-Independent Adaptive RAG](https://arxiv.org/html/2505.04253v1)

v1 §§3–6/Tables 1–2：以七类外部特征实现门控；Llama-3.1-8B-Instruct 与 BM25，六数据集各 500 条，按 InAcc、检索和 LLM 调用次数评测。每个数据集至少一个特征组能匹配 uncertainty 基线，不是同一 gate 的普遍保证；2Wiki 不匹配多步方法。该法少用额外 LLM 调用但相对不确定性门控稍增加检索，预计算与系统墙钟不是同一个费用指标。保留标准审阅结论，不把答案短串命中当成证据真实。

### [ZeroSearch](https://arxiv.org/html/2505.04588v1)

v1 §§3–5/Tables 3–5：SFT 模拟器生成相关／噪声文档，rollout 逐步降低相关文档概率，policy 梯度不消费外生文档 token。用 NQ、HotpotQA 训练，七套单／多跳 QA 按 EM 对照。§5.2 同表中 3B、7B、14B SFT 模拟组分别为 32.44、33.06、33.97 的均值，Google 组 32.47；单数据集仍有反退。同表不证明某一噪声率或模拟器规模普遍最优；API 调用减少不证明全量成本下降，模拟器制备、推理和 RL 都有成本，部署事实仍须真实来源支持。

### [Divide, Optimize, Merge](https://arxiv.org/html/2505.03973v1)

v1 §3.2 Algorithm 2、§4/Fig. 4：对任务分组做局部 instruction/tool 优化；合并树每个节点要用子节点任务并集验证，而非拼接文本。相对一次性输入，可跨开不下的历史规模；相对分批更新或 bootstrap，验证并集反而消耗更多 prompt tokens。ALFWorld、LogisticsQA、GAIA 验证有限，异域任务、全链费用和合并后工具语义不由局部得分保证。

### [X-Reasoner](https://arxiv.org/html/2505.03981v1)

v1 §§2–3/Tables 1–3：对已经指令化的 7B VLM 做长 CoT 文本 SFT 与文本数学 RLVR；逐步对照支持推理后训练可跨模态，不表示视觉表征从零得到。§2 强制结束对付长 CoT 未及时停止，读数依赖长度预算；域内训练组仍可能更强。只报告条件化迁移，不以医学 QA 实验批准临床部署或真实任务正确性。

### [Iterative Orthogonalization Scaling Laws](https://arxiv.org/html/2505.04005v1)

v1 §§2–3/Theorem 1：独立同分布、零均值、有限方差、固定长宽比条件下，Frobenius 归一后的奇异尺度随输入维数平方根倒数变化。随机矩阵例子扩大宽度后，固定 Newton–Schulz 步数的小值尾部更明显，增加步数会改善近似但多耗算力。真实训练梯度、步长和大规模收敛未测；不把随机矩阵定理写成可部署的 Muon 调参公式。

### [SLOT](https://arxiv.org/html/2505.04016v1)

v1 §§3–6/Table 1：先让上游自由回答，再让 LoRA 后训练的小模型按 schema 转写；Mistral-7B 的作者最佳条目是结合约束解码的后处理，不可把全部收益归于单一路径。WikiBio 子集用作 checkpoint 选择；表中 schema accuracy 与 content similarity 各自变化。额外一次生成、原答案可能有错、内容相似度不等事实保真，不能省掉 source check 或 tool-side 验证。

### [CountDiffusion](https://arxiv.org/html/2505.04347v1)

v1 §§IV–VI/Eqs. 11–14/Figs. 8–9：中间结果推测最终图像、外部检测/分割生成修正区域，从同噪声重启并在前段反传调 attention；末段回到普通 DDIM。消融支持对计数而不是一般语义约束的局部效果，增加检测、重复采样与梯度计算开销；遮挡或检测失败不会被控制器消除。此工作故意改采样结果，不是 ASD 的目标分布保持。

### [Benchmarking LLMs' Swarm intelligence](https://arxiv.org/abs/2505.04364v1)

v1 题摘提供 2D 网格、有限视野/通讯、五种协作任务，足以列为候选，不能据此签发某种视野粒度对鲁棒规划的因果结论。精确 [v1 HTML](https://arxiv.org/html/2505.04364v1) 返回 `400 Timeout`，[v1 PDF](https://arxiv.org/pdf/2505.04364v1) 超出读取接口大小；缺条件对照、失败任务例和是否归因于单体能力。可接受原版可读 PDF 或原作者对等章节，先核 §§任务设定/对照/局限，再判 Books。

### [OBLIVIATE](https://arxiv.org/html/2505.04416v1)

v1 §§3–6/Tables 2–5：训练同时压制目标片段且保留功能，另用文档级分数审计残余的可见记忆；以多个删除与保留数据切片做有限比较。作者报告对所测代理的改进，也承认某些敏感输入导致空输出或乱码。内容不再输出、保留效用和未测泄漏风险不能互相替代；这里只采防御评估分离，不采绕过、提取流程或删除证明。

### [Pangu Ultra MoE](https://arxiv.org/html/2505.04519v1)

v1 §§2.2–2.3、§4.1、§5：缩小搜索后用平台模型估架构候选；在所用 Ascend VPP 中把 MTP 主体与输出头/loss 分给不同虚拟 stage，以缓解平均数层造成的局部反压。作者较基线改进的报告同时改变 NPU 规模与若干优化，不能把整体 MFU 差额单独归因于 MTP 分割或外推跨平台。Ch38 已明确 MTP 主体和 vocabulary loss 可分调度、按真实前后向与梯度一致性预算，已有相同论点，不新增一份配置食谱。

### [Beyond Theorem Proving](https://arxiv.org/html/2505.04528v1)

v1 §§3.2–3.3/Fig. 2 与 §§4–5：FPS 的结果不是提交文本而是可抽取答案及证明的任务终态；D-FPS 把可读的向前求解与可选向后证明分开。受限命题等价（RPE）对人审的验证仍有漏判；模型在不同基准表现不一。证明依赖原问题的形式化正确，不由 verifier 语法可执行或某基准低分反推所有自然语言规划难度。

### [ABKD](https://arxiv.org/html/2505.04560v1)

v1 §§3.1、4、5/Fig. 3：对概率重新分配的两个集中效应使用同一二参数散度；两个边界值连接正/反 KL，不是简单加权和。作者在本训练协议中看到与 vanilla KD 相近的训练速度及任务收益，另有对学生生成策略的对照；不是跨 teacher、蒸馏目标或部署稳定性的最优参数保证，离线调参开销也不在单训练步速度中。

### [OpenVision](https://arxiv.org/html/2505.04601v1)

v1 §§2–5/Tables 1–2、7–8：在 LLaVA-1.5 与 Open-LLaVA-Next 比较 vision encoder，单独看 ImageNet 分类或检索分数并不能预测下游 VLM 排序；部分消融用同量 caption 子集拆分数据来源，渐进分辨率与后续高分辨率预算也改变 OCR 等结果。实验能支持分别验表征与应用，不证明所有开放数据/小 VLM 都具同能力、同训练开销或端侧实速。

### [WATCH](https://arxiv.org/html/2505.04608v1)

v1 §§3–4/Tables 1–3：把可适应的轻微输入漂移与需要报警的变化分账。在模拟及数据集变动测试中比较检测延迟、虚警与漏报，某些中等扰动未触发，严重扰动效果不同。**首版的一般顺序保证不采用**：[当前官方纠错](https://arxiv.org/abs/2505.04608) 与 [v6 §3.2、Remark 3.5、Prop. B.3](https://arxiv.org/html/2505.04608v6) 表明，v1–v4 的定理遗漏了 bag sufficiency——给定过去观测的多重集，下一观察不能再依赖其先后顺序。三观测反例可使每个 p 值边际均匀、时序之间仍有依赖。改正后的理论还要求实际计算的权重与原假设下的 oracle 权重精确一致；作者限定的 covariate-shift null 满足额外条件，不撤销相应实验。这个纠错来自窗外修订，只用于限制本窗首版，不算本窗新事件。不能以估计权重或独立单点校准审批顺序保证或生产告警策略。

## 5. 缺口与下一步

- 以下为本窗终态保留项：不作为正面证据或 Books 依据，不支持无遗漏断言及性能或安全保证。取得必要原件后只重开受影响材料。
- 日期保留项：[13 条迟登记早交 ID](../_sources/daily-20250509/RESEARCH_20261122.md#2-准入记录与排除样本) 缺能限定首公开日期的直接公告、作者原正文或可靠的联合日期约束；[Anthropic Web Search](https://www.anthropic.com/news/web-search-api) 缺可将原源日换算到北京时间的原始时区/首发证据。暂无证据时不纳入候选或 Books；取得所需原件后只重开对应项，不拿索引日替代。
- 正文保留项：[SwarmBench v1](https://arxiv.org/abs/2505.04364v1) 等可读的同版局部视野、通信条件、匹配对照与局限；[MiMo `9f9a5e25`](https://api.github.com/repos/XiaomiMiMo/MiMo/commits/9f9a5e252891000095f70f0c92e0d335becaaff3) 等父／子两份完整 PDF 或作者精确修订原件，判断当窗是否发生实质变化。两项都不能支持 Books 或性能判断。
- 外部访问停止：`SRC-TENCENT-HUNYUAN` 无用户解除不得打开任何入口，不提供候选或覆盖断言。
- 窗外线索：[OpenAI RFT 首条官方发布帖](https://community.openai.com/t/1255539.json) 是北京 5 月 9 日 01:33 的证据；留后续对应窗口，不归入本日报。

## 6. 复核

复核者：`/root`（独立于撰稿者 `/root/may09`）

结论：通过

检查了全部 16 项日期、准入、证据状态与 Books 决定，使用另取的 888 条跨分类登记原件复算每个精确 v1 的北京日期，均限定在 05-08。分层抽查来源、迟登记、主题外及安全排除（如 UTCB 的分级不证明审阅准确或防护有效，不读取或采用操作细节）。另核 13 条跨日线索的恢复边界、Anthropic 的日期精度与 SwarmBench 的 v1 读取限制；不把题摘与索引当阅读全文或首发证明。独立回读 ASD、Prism 的原文与书稿新增段，并对照 WATCH v6 的定理条件及反例复核 Ch67 实际段落；三处均通过写后验收。去掉缺配置的性能数字，保留与结论有关的负面结果。V3 机械校验另行通过。
