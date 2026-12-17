# Daily Research — 2023-12-02

**规范：** V3
**窗口：** 2023-12-01 ～ 2023-12-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:08:36+08:00

## 1. 结论

已恢复同期 arXiv 原榜。首批 15 项、第二批 24 项及 VIDiff 的确版证据均经分批独核。七项重要修订仅报告，其中 PassUntil 纠正停止抽样估计量，其余保留确版差额，不重计原机制。DMD、CompWoB、早晚隐式偏置分别写入 Ch24、Ch66、Ch4，三处均经独立写后复核。日级验收通过；外部来源限制见 §5，不作穷举声明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [本窗历史 Research 与官方 RSS](../_sources/daily-20231202/INSTITUTIONS.md) 实核：前者精选卡，RSS 可见相邻为 11-29/12-13；12-01 编辑注仅截止 | 受阻 | 缺可覆盖本窗的 Research 日期索引或具名原件 |
| SRC-ANTHROPIC | [本窗 Home 重放、迁站专题档与具名原文](../_sources/daily-20231202/INSTITUTIONS.md) 实核；目标段旧 Research/Index 未恢复 | 受阻 | 缺日级研究目录或带日的同窗正文 |
| SRC-GOOGLE-AI | [研究博客、DeepMind 论文第 8 页和新闻第 10 页](../_sources/daily-20231202/DISCOVERY.md#官方机构定点补查)；论文夹窗 11-29/12-02，Translatotron 3 博客为旧机制解读 | 已检查 | 只涵盖可见目录和目标主题，不把日期标签或解读当论文首发 |
| SRC-META-AI | [同期研究、工程档与 Seamless 的独立制品](../_sources/daily-20231202/INSTITUTIONS.md#meta-seamless-独立事件的日期与处置)：Stream 卡在前窗；v2-large processor 合并在本窗、PR 内容窗前，权重未改 | 受阻 | 缺旧逐日 Research 及 EMMA 当窗可核全文；包装不替机制 |
| SRC-QWEN | [精确窗口补查](../_sources/daily-20231202/INSTITUTIONS_SUPPLEMENT.md)：Qwen、Audio、VL 默认分支与 Release API 空；72B、72B-Chat、1.8B、Audio 两卡的可见历史不把前窗发布改为本窗 | 受阻 | 可见分支与制品已查；1.8B-Chat 历史 API 401，不以 Base 代 Chat |
| SRC-DEEPSEEK | [精确窗口补查](../_sources/daily-20231202/INSTITUTIONS_SUPPLEMENT.md)：LLM/Coder 默认分支与 Release API 实空，67B-Chat 与 7B-Base 具名卡相邻记录在窗前 | 受阻 | 现站不替 2023 研究档；缺本窗可验证的日级目录或具名原件 |
| SRC-MOONSHOT | [旧站重放、Kimi changelog 和官方 GitHub 窄日切](../_sources/daily-20231202/INSTITUTIONS.md)：最近旧根是 12-09 页壳，两个早建仓日切空 | 受阻 | 需可分日的旧消费者或平台技术正文 |
| SRC-TENCENT-HUNYUAN | 按既有暂停，不扫描 | 受阻 | 仅授权恢复后检查 |
| SRC-ZAI | [精确窗口补查](../_sources/daily-20231202/INSTITUTIONS_SUPPLEMENT.md)：ChatGLM3、CogVLM、CodeGeeX2 默认分支与 release 空，ChatGLM3 卡记录夹窗；现 Research/发布说明可见期较晚 | 受阻 | 缺穿过本窗的机构历史目录、具名作者正文或制品差额；不覆盖独立 arXiv 发现 |
| SRC-BYTEDANCE-SEED | [2023 US/CN 限定接口](../_sources/daily-20231202/INSTITUTIONS.md)：US 论文实际 11/12、无后页，11-29/12-04 夹窗；当前 CN/博客查询未返回对象 | 受阻 | 缺漏返对象及同期 CN/博客原件 |
| SRC-BAIDU-ERNIE | [千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 11-30 后到 12-07；ERNIE develop 日切与旧 Blog CDX 实空 | 受阻 | 缺同期 ERNIE 研究索引或具名原件，平台日志只限该表 |
| SRC-XIAOMI-MIMO | [正式披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11) 给初代 MiMo 开源推理模型 2025-04 | 不适用 | 只限此命名产品线 |
| SRC-MINIMAX | [中文站尾页和旧中英 Blog CDX](../_sources/daily-20231202/INSTITUTIONS.md) 实核：末页止 2024-10-23，旧窗 exact CDX 无记录 | 受阻 | 缺同期日级索引或具名技术原文 |
| SRC-ARXIV | [同期三栏](../_sources/daily-20231202/DISCOVERY.md)三份同序至 #696；[12 类主题切片与 Replace 差分](../_sources/daily-20231202/ARXIV_SUPPLEMENT.md)，[末批修订和两种代表排除](../_sources/daily-20231202/REVISION_REVIEW_SECOND.md)已独核 | 已检查 | 覆盖限本窗 CS New/Cross/Replace 的主线主题，不是全榜逐篇或全分类穷举 |

## 3. 候选与判断

本窗 New 项以同期原榜确认 arXiv 公告日，Replace 项只记本次修订事件；出版日期、提交时间和站外首发另记。候选按已完成的主题与修订筛选列出，不以榜单行数作候选数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Splitwise](https://arxiv.org/html/2311.18677v1) | 2023-12-01 | 双阶段异构供给与跨机 KV 选择性重叠；3+3+3=9 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION`，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [Distribution Matching Distillation](https://arxiv.org/html/2311.18828v1) | 2023-12-01 | 分布 score 差与配对回归联合蒸馏一步生成；3+2+3=8 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24 输出分布与逐样本锚](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从瞬时-velocity-到区间-map缺的是哪份信息) |
| [CompWoB](https://arxiv.org/html/2311.18751v1) | 2023-12-01 | 基础、组合、同任务的文字变序分开验证；2+2+3=7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 Agent Outcome](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-and-outcome-evaluation) |
| [VLM In-Context Learning](https://arxiv.org/html/2311.18021v1) | 2023-12-01 | 区分示例选择与示例图像输入；2+1+3=6 | 标准完成 | 仅报告 |
| [COSMA](https://arxiv.org/html/2311.18246v1) | 2023-12-01 | 联合排程、地址布局和 spill 选择；2+2+2=6 | 标准完成 | 仅报告 |
| [DiffuSSM](https://arxiv.org/html/2311.18257v1) | 2023-12-01 | 用双向 SSM 承担更细粒度的空间混合；2+2+2=6 | 标准完成 | 仅报告 |
| [HiPA](https://arxiv.org/html/2311.18158v1) | 2023-12-01 | 用高频辅助损失训练一步低秩适配；2+1+2=5 | 标准完成 | 仅报告 |
| [ROBBIE](https://arxiv.org/html/2311.18140v1) | 2023-12-01 | 多测量协议比较偏见缓解及其条件；2+2+2=6 | 标准完成 | 仅报告 |
| [Anserini/Lucene Neural Retrieval](https://arxiv.org/html/2311.18503v1) | 2023-12-01 | Java 进程内 query encoder 可减少检索栈组件；2+2+2=6 | 标准完成 | 仅报告 |
| [CritiqueLLM](https://arxiv.org/html/2311.18702v1) | 2023-12-01 | 分离参照协议、裁判规模和评价粒度；2+2+2=6 | 标准完成 | 仅报告 |
| [TaskBench](https://arxiv.org/html/2311.18760v1) | 2023-12-01 | 构造带依赖的工具图，并分拆评价错误；2+2+2=6 | 标准完成 | 仅报告 |
| [X-InstructBLIP](https://arxiv.org/html/2311.18799v1) | 2023-12-01 | 独立训练投影后检验跨输入模态判别；2+2+2=6 | 标准完成 | 仅报告 |
| [ElasticDiffusion](https://arxiv.org/html/2311.18822v1) | 2023-12-01 | 分离低分辨率全局结构和 patch 局部细节；2+1+2=5 | 标准完成 | 仅报告 |
| [ART·V](https://arxiv.org/html/2311.18834v1) | 2023-12-01 | 在逐帧扩散中分开先前帧与全局锚帧；2+1+2=5 | 标准完成 | 仅报告 |
| [CG-VLM](https://arxiv.org/html/2311.17945v1) | 2023-12-01 | 同时用局部特征对比和生成目标对齐；2+1+2=5 | 标准完成 | 仅报告 |
| [CompFuser v1](https://arxiv.org/html/2311.17937v1) | 2023-12-01 | 合成布局监督配合逐对象编辑；2+1+2=5 | 标准完成 | 仅报告 |
| [DreamSync v1](https://arxiv.org/html/2311.17946v1) | 2023-12-01 | 双评价器筛选自产图并迭代微调；2+2+2=6 | 标准完成 | 仅报告 |
| [Search-engine Augmented Learning v1](https://arxiv.org/html/2311.17949v1) | 2023-12-01 | 用未标记目标人口引导检索和更新分类器；2+2+2=6 | 标准完成 | 仅报告 |
| [C3Net v1](https://arxiv.org/html/2311.17951v1) | 2023-12-01 | 用共享控制分支调节多模态条件而非只插值；2+2+2=6 | 标准完成 | 仅报告 |
| [Sampling-Based Text Watermark v1](https://arxiv.org/html/2311.18054v1) | 2023-12-01 | 同时报告授权标记检出、假阳性与文本质量；2+1+2=5 | 深入完成 | 仅报告 |
| [GELDA v1](https://arxiv.org/html/2311.18064v1) | 2023-12-01 | 将待审属性发现和图像标签验证拆开；2+2+2=6 | 标准完成 | 仅报告 |
| [Adaptive Early Exiting v1](https://arxiv.org/html/2311.18098v1) | 2023-12-01 | 联合模型置信和传输质量选择是否远端续算；2+2+2=6 | 标准完成 | 仅报告 |
| [FedMPQ v1](https://arxiv.org/html/2311.18129v1) | 2023-12-01 | 客户层级位宽可重配，与服务端聚合精度分离；2+2+2=6 | 标准完成 | 仅报告 |
| [RDMA Sparse Matrix Multiplication v1](https://arxiv.org/html/2311.18141v1) | 2023-12-01 | 异步稀疏矩阵通信与工作分配受数据偏斜约束；2+2+2=6 | 标准完成 | 仅报告 |
| [Packrat v1](https://arxiv.org/html/2311.18174v1) | 2023-12-01 | 把实例、线程和子批联合调参，并显式测切换代价；2+2+3=7 | 深入完成 | 仅报告 |
| [ICL Invariance v1](https://arxiv.org/html/2311.18194v1) | 2023-12-01 | 在无序演示的已知任务语义下，区分位置偏置与分布外泛化；2+2+3=7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 任务分布与先验](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#任务分布与先验决定程序适用在哪里) |
| [LMRL Gym v1](https://arxiv.org/html/2311.18232v1) | 2023-12-01 | 把多步回报中的观测、探索、轨迹和线上预算分验；2+2+2=6 | 标准完成 | 仅报告 |
| [TrustMark v1](https://arxiv.org/html/2311.18297v1) | 2023-12-01 | 将原分辨率图质和授权水印恢复作独立指标；2+1+2=5 | 深入完成 | 仅报告 |
| [Contrastive Denoising Score v1](https://arxiv.org/html/2311.18608v1) | 2023-12-01 | 以既有中间特征约束保留结构而非只追目标语义；2+1+2=5 | 标准完成 | 仅报告 |
| [RPQ v1](https://arxiv.org/html/2311.18724v1) | 2023-12-01 | 学习图路由的码本并在固定 recall 下比较实际查询；2+2+2=6 | 标准完成 | 仅报告 |
| [AlignBench v1](https://arxiv.org/html/2311.18743v1) | 2023-12-01 | 中文评分按任务选维度，分别验样本级和整体人评；2+2+2=6 | 标准完成 | 仅报告 |
| [STAMINA v1](https://arxiv.org/html/2311.18763v1) | 2023-12-01 | 低秩残差的硬遮罩隔离连续概念更新，训练后可折叠；2+2+2=6 | 标准完成 | 仅报告 |
| [Spacewalk-18 v1](https://arxiv.org/html/2311.18773v1) | 2023-12-01 | 长视频的步骤识别与片内检索分开考查窗口及模态贡献；2+2+2=6 | 标准完成 | 仅报告 |
| [CoDi-2 v1](https://arxiv.org/html/2311.18775v1) | 2023-12-01 | 交错指令的连续条件预测与各模态扩散解码分工；2+2+2=6 | 标准完成 | 仅报告 |
| [Latent Preference Biases v1](https://arxiv.org/html/2311.18812v1) | 2023-12-01 | 将内部关联的有条件可读性与可观察输出分开；2+2+2=6 | 深入完成 | 仅报告 |
| [IMMA v1](https://arxiv.org/html/2311.18815v1) | 2023-12-01 | 模型侧完整性保护须与正常适配效用共同验收；2+2+2=6 | 深入完成 | 仅报告 |
| [Dichotomy of Implicit Biases v1](https://arxiv.org/html/2311.18817v1) | 2023-12-01 | 同一训练路径早期与晚期收敛偏置可相反地影响泛化；3+1+3=7 | 深入完成 | 整合：`WORLDVIEW-WHY-MODELS-LEARN` [Ch4 局部训练核](../../../../books/part-01-worldview/04-why-models-learn.md#随机前向近似与局部训练核)，独立写后通过 |
| [MicroCinema v1](https://arxiv.org/html/2311.18829v1) | 2023-12-01 | 把生成参考帧、外观注入和噪声初态拆成可测选择；2+2+2=6 | 标准完成 | 仅报告 |
| [VIDiff v1](https://arxiv.org/html/2311.18837v1) | 2023-12-01 | 用生成尾帧替换下一编辑片段开头的源条件帧；2+1+2=5 | 标准完成 | 仅报告 |
| [Curriculum Data Augmentation v1](https://arxiv.org/html/2311.18838v1) | 2023-12-01 | 让合成阶段的裁剪难度随步数调整并对照逆序；2+2+2=6 | 标准完成 | 仅报告 |
| [Retrieval vs Diffusion v2](https://arxiv.org/html/2304.10253v2) | 2023-12-01 | R517 重要修订：补全数据和另一数据集的增强对照、近重复检查；不重复评分 | 深入完成 | 仅报告 |
| [SeViLA v2](https://arxiv.org/html/2305.06988v2) | 2023-12-01 | R525 重要修订：分离选帧的输入/输出预算与前置定位开销；不重复评分 | 深入完成 | 仅报告 |
| [Focused Transformer v2](https://arxiv.org/html/2307.03170v2) | 2023-12-01 | R563 重要修订：补真实论文零样本问答，区分容量与可读能力；不重复评分 | 深入完成 | 仅报告 |
| [Language Models as Black-Box Optimizers for VLMs v3](https://arxiv.org/html/2309.05950v3) | 2023-12-01 | R588 重要修订：从分类反馈扩到读取实际生成图并重试；不重复评分 | 深入完成 | 仅报告 |
| [SELF v3](https://arxiv.org/html/2310.00533v3) | 2023-12-01 | R600 重要修订：新增限定首轮数据的两类反馈对照；不重复评分 | 深入完成 | 仅报告 |
| [PassUntil v2](https://arxiv.org/html/2310.03262v2) | 2023-12-01 | R602 重要修订：停止估计量从无偏改为未截断情形的 MLE；不重复评分 | 深入完成 | 仅报告 |
| [Context Utilization in Summarization v2](https://arxiv.org/html/2310.10570v2) | 2023-12-01 | R614 重要修订：补真实文档的中后部显著信息与分块对照；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

以下限作者的论文证据，未运行作者实现或复现实验；未披露的服务精度、并发及绝对 SLO 不外补，离线任务不适用 serving SLO。

### [Splitwise](https://arxiv.org/html/2311.18677v1)

v1 §III、§IV-A–D、Fig. 11、§V-A–E、Table V–VI 与 Fig. 13–19。Prompt 池先算首 token，后续 token 池接收 KV；短 prompt 串行发送以免逐层同步频繁，长 prompt 则按层把搬运与计算重叠。实机是修改过的 vLLM、DGX-A100/H100（BLOOM-176B、Llama2-70B），IB 200/400 Gbps 分别对应 A100/H100 配置；两机 coding trace 的搬运对照关闭 batching，重叠路径只加约 0.8% E2E，但第二 token 仍有 16.5% 增量，不能用平均端到端掩盖交接。数十机 provisioning 为事件仿真，使用实际输入/输出长度分布、Poisson 随负载调整，并同时满足相对无竞争 A100 的 TTFT/TBT/E2E 各 P50/P90/P99 九项门槛；不能把仿真峰值当线上吞吐或任何链路的收益。Ch55 的“降低 Handoff 成本”解释逐层与按需传输，独立供给和 break-even 已由前半章承担；尾留原始 Splitwise 引用。无需重写。

### [Distribution Matching Distillation](https://arxiv.org/html/2311.18828v1)

v1 §3.1–3.4、§4.1–4.3、Tables 1–3、§5、附录 B/F。一步学生从噪声直接生成样本；固定教师估目标 score，另训模型估学生当前分布的 score，其差给出加噪分布匹配梯度，不是把教师中间轨迹逐步拷贝。配对教师输出的回归项提供另一种结构约束。ImageNet 64² 的 FID：两项齐全 2.62，去分布匹配 9.21，去回归 5.61；512 次前向的教师为 2.32，前向次数不等墙钟倍率。SD1.5 的 COCO 512² 是另一配置，表 3 以 FID/CLIP 和推理计时比较；§4.3 的一套训练约 72×A100、36h，固定 guidance，与附录高 guidance 大配对设置不可合算。教师纹理/可读文本缺陷仍可传下去，不授质量完全等价或任意一步实时。Ch24 实际增加了输出分布、配对样本锚和不跟随教师中间轨迹的区别；[写后回执](../_sources/daily-20231202/BOOKS_POST.md#dmd--ch24)已核相邻语义与反侧。

### [CompWoB](https://arxiv.org/html/2311.18751v1)

v1 [§5](https://arxiv.org/html/2311.18751v1#S5)、[Fig. 1](https://arxiv.org/html/2311.18751v1#S1.F1) 从 MiniWoB 原子任务构造 50 个模拟网页组合；变序保留同一任务、成功条件和要求执行的 A→B→C 次序，只把文字改成先提 B、C，再用「在 A 之后」补前置条件。[§6](https://arxiv.org/html/2311.18751v1#S6) 每任务测 100 个 episode，[Fig. 2](https://arxiv.org/html/2311.18751v1#S5.F2) 与 [Fig. 3](https://arxiv.org/html/2311.18751v1#S6.F3) 分别对照基础/组合与同组合的变序；[附录 Table 4](https://arxiv.org/html/2311.18751v1#S8.T4) 的三列平均成功率为 prompt 组 94.0% / 24.9% / 18.0%，迁移组 85.4% / 54.8% / 31.0%。基础到组合改变任务，只有后两列保持组合作文字变序对照；组别后端、训练和 prompt 不全相同，不把组间差或 HTML 深度当因果。最大值及附加的更强骨干列不并入原均值；没有生产浏览器或真实副作用验收。Ch66 的新增只把同一计划的表述配对加入 Agent Outcome，已过[独立写后](../_sources/daily-20231202/BOOKS_POST.md#compwob--ch66)，不引入浏览器自动化实现。

### [VLM In-Context Learning](https://arxiv.org/html/2311.18021v1)

v1 §3、§5–6、Figs. 2–3、Tables 1–3。保留查询图像而消去演示图像，部分 OpenFlamingo/IDEFICS 设置变化很小；先视觉筛候选、再用文字相似度选示例可在部分设置改善。VQAv2 4-shot 的 MMICES/RICES 在 T2 的 IDEFICS-9B 为 56.15/54.79，但 T3 的 OpenFlamingo-9B 为 53.11/54.03，方向相反。这将检索时的视觉作用和输入上下文的视觉作用拆开；只覆盖所测 3–9B、问答/推理/描述，不外推为图像无用或免费检索。仅留当时局部验证。

### [COSMA](https://arxiv.org/html/2311.18246v1)

v1 §III-D、§IV–V、Fig. 3、Table II。给定 DNN 图和 scratchpad，ILP 共同选操作顺序、张量驻留地址和 spill，优化的是非必要片外字节；不含算子内部 tiling。四条对照组合两种顺序和两种替换策略、共享 TFLite allocator；比较紧到可免 spill 的三种容量。大 NAS 图用划分启发式，非全局最优。作者机器是运行 Gurobi 的 M1 Pro，不是被模拟的加速器实测；此剂量不改变 Ch49 已有资源和调度共验原则。

### [DiffuSSM](https://arxiv.org/html/2311.18257v1)

v1 §3–5、Figs. 2–3、Tables 1–2。双向 gated SSM 承担长序列空间混合，MLP 路径仍可缩短序列后还原，不能说全程不压缩。ImageNet 类条件、LSUN 非条件的 FID/GFLOPs 比较下有工作点收益，但 LSUN-Bedroom 未胜更大预算 ADM，各模型训练预算/基座并不统一；图上的 FLOPs 不证墙钟。仅保留早期架构替代的局部位置。

### [HiPA](https://arxiv.org/html/2311.18158v1)

v1 §3–5、Tables 2–4。冻结预训 SD、训练 rank-16 adapter；对照同一步生成时 spatial-only 的 COCO FID-30k 17.57，叠 Fourier/边缘损失后 15.89（CLIP 0.29→0.31）。该内部消融较能支持目标的增量；训练、计费设备与 COCO 2014/2017 对照设置按表分开，不将相对 Progressive Distillation 的 A100 天数直接当同训练预算证明。只支持指定基座和采样器下的局部权衡。

### [ROBBIE](https://arxiv.org/html/2311.18140v1)

v1 §2.3、§3.1–3.2、Tables 2/3/6、Limitations。比较六套 English prompt 协议，用 toxicity 或 regard 等分类器量代理指标；缓解对照仅 GPT2-XL 和 BlenderBot3-175B，不能用单一分类器分数替代公平性验收。源数据/人口轴、生成分布与分类器共同改变结果；语言地域未覆盖，代价与副影响也不够作生产放行。只保留防御性测量边界。

### [Anserini/Lucene Neural Retrieval](https://arxiv.org/html/2311.18503v1)

v1 §3–4、Tables 1–2。Java 内进程 ONNX 只编码查询，语料向量预制；cosDPR-distil 用 27G HNSW，SPLADE++ ED 用 2.3G 倒排，不是同一个索引。MS MARCO dev 的 12-thread cosDPR 测得 158.0（预编码）及 72.1 QPS（ONNX），显示减少组件不等消除推理成本。单索引段优化、无真实在线尾时延或语料重建方案。只保留这条配置证据，不改变 RAG 生产选型。

### [CritiqueLLM](https://arxiv.org/html/2311.18702v1)

v1 §3、§4.4/4.6/4.9、Tables 2/4、Fig. 3。对话式构造有参照与无参照的评分解释；中文 AlignBench 中八个系统的相关表现不能外推到文本级或新域。Fig. 3 抽 200 条指令，对每一组 judge 配对人工比较其评分解释，不是全体共 200 条独立解释，也不是所有 judge 的通用校准。和 GPT-4 都有同模型家族偏向现象，扩大模型未消除。仅为中文受限协议证据。

### [TaskBench](https://arxiv.org/html/2311.18760v1)

v1 §2.4/T2、§3.2–3.4/T3–7。选工具的节点分数与依赖边分数不同（HF Tools 的 GPT-4 总 n-F1 81.54、e-F1 54.70）。§2.4/T2 从数据抽 50 条，由三位专家评分，含任务图可执行性的人工判断；§3.4/T6 另抽 50 条评模型输出与人工排序的一致性。两个协议都没有实际调用工具或验证副作用与授权边界。保离线错误定位工具，不当运行时安全机制。

### [X-InstructBLIP](https://arxiv.org/html/2311.18799v1)

v1 §3、§4.2、§5.3.2–3、Tables 7–8。各模态投影分别适配冻结模型后合并。Music AVQA T7 未标 `†` 的 7B 联合音视频为 28.1，最佳单模态 27.2，只支持局部小升；表列 `+1.3` 与实列不符，不取为精确差额。另一个 `†` 变体是 22.3 对 27.3，下降 5.0 点。DisCRn 有单模态/改提示/文字转述基线，出题和评分仍有语义与提示信号；不采“加入多模态就必然有额外认知”。只保有限消融。

### [ElasticDiffusion](https://arxiv.org/html/2311.18822v1)

v1 §4–5、Tables 1–3、附录 B.3。局部 patch 估计、低分辨率全局 guidance、重采样分别控制接缝、布局和细节。同配方 500 图消融去低分辨率 guidance 时 FID 133.67→150.64，仅此协议，不和主表规模混用。更多全局 guidance 会变糊；不同长宽比的调用预算不同，不能称无代价替换。仅保留具体训练免改的代价对照。

### [ART·V](https://arxiv.org/html/2311.18834v1)

v1 §3–4、Table 1、Fig. 8、附录 B。逐帧采样用前序和全局锚；mask 分出可继承外观和新生成内容，消融去 mask、去锚以及独立加噪。在三个 2k 视频切片测 IS/FVD，附录单 A100-80GB 的效率仅为短段 16 帧、三种分辨率。任意长度是可重复执行的流程性质，不是实测长期一致、低延迟或物理可控。只报告历史方法的局部证据。

### [CG-VLM](https://arxiv.org/html/2311.17945v1)

v1 §3–4、Tables 1/3–6。池化图像 patch 与文本 token 的平均相似度配生成目标，不需要显式 grounding 标签；同为 10% 指令数据时表 3，ScienceQA-Image 生成基线 62.4、仅对比 59.7、两目标 67.4。保对比项不是可独立替代的反例；核投影结构和数据量的对应表，单一模型/预算不能解释一切对齐收益。只留特定设置中的消融。

### [CompFuser v1](https://arxiv.org/html/2311.17937v1)

§§3.2–3.3、4、5/T1–2：布局合成给图文编辑器成对监督；生成第一个物体后在既有图像上添加第二个。在 T1 同用图像和文字条件时，CompFuser 对 InstructPix2Pix 的 VISOR（无条件/条件）51.63/90.73 对 20.23/77.70；T2 的 text-only 入口下，SDXL 的对象命中率反而更高（59.51 对 57.32），不能只拿条件分数说全面胜出。§5.3 限二物体、左右关系且遮挡困难；多次编辑、合成和背景保留都有开销，不把特定布局方法写成通用构图保证。

### [DreamSync v1](https://arxiv.org/html/2311.17946v1)

§§3–5、T2、§6.1：按提示多次采样，以 VQA 和美学同时过滤自产图，再以 LoRA 训练；候选池本身从未产生正确图时不保证改进。T2 相对无筛选的 83.5/60.9，双筛为 84.7/62.8；VQA 单筛的文字分 84.8 略高。用 PaLI 替换训练所用 BLIP-2 做 TIFA 测量，SDXL mean 90.09→92.02；这只减少同一 judge 的解释，不消除 prompt/题库偏好。双评价、前置多样本与每轮训练都计费，不由针对少量指标的收益扩成生成器通用改进。

### [Search-engine Augmented Learning v1](https://arxiv.org/html/2311.17949v1)

§§4–6、T2–3：用未标记目标样本的熵挑选查询类，细化检索集后训练分类器，比较熵后才切换预测；不是逐条把检索文本拼进输入。CLIP-B/16 的 Cars 64.71→82.38，Food101 88.73→88.97，且 T3 的若干筛选配置反退。目标人口已参与取样，不能泛称模型未经目标域适配；§6 只对 dHash 沿指定重复定义筛同图，不排除所有污染。检索、筛图和更新成本未证能由单次推理收益摊平，作为离线分类反例保留。

### [C3Net v1](https://arxiv.org/html/2311.17951v1)

§§3.1–3.3、4.3/T3–5：单模态预训后统一条件坐标，使用共享的可训练 Control C3-UNet 连接原 CoDi 路径。受测图像 FID 11.39→10.97，声音 FAD 11.4→11.7，不能一并称胜；单模态预训、控制分支及测试人口也非完全单变量。§6 的矛盾条件只是局部示例，不证明所有模态共同满足；统一控制分支仍需训练和生成计算，保三模态制品对照，不写统一质量承诺。

### [Sampling-Based Text Watermark v1](https://arxiv.org/html/2311.18054v1)

§5.1、§5.2.1–2/T1–2、§6：只审授权标记的检测。C4/Wikitext 上比较 OPT-1.3B、BTLM-3B、Llama2-7B；同设定下 SWOR 的已标记样本检出为 100%，但 Wikitext/Llama2-7B 的 SWR 在未标记模型输出上报 3.6% 假阳性，即使同列采样的人写文本为 0%。对应 C4/Llama2-7B 的 SWOR P-SP 0.38、未标记 0.48；不能把检出强度等同于质量或真实归属。这是有限样本、受授权机制的测量，不作为对任意文本的作者鉴定或执法阈值。

### [GELDA v1](https://arxiv.org/html/2311.18064v1)

§§3.1–3.2、4.1–4.2/T1/Fig. 3、§5：模型先提出分层待标属性，再按属性选匹配/开放词汇检测器，人工仍需验属性关系。已知标签三库的 BLIP 平均 AUC 都大于 0.7，但新标签人工复核只覆盖四域、每域 200–400 幅/每幅 1–3 个标签员；背景较一致，衣着风格和色系有较多分歧。建议发现盲点和产生待核假设，不把词表覆盖、标签准确率、真实人口偏差视为同一结果；多重比较和人工校验仍付费。

### [Adaptive Early Exiting v1](https://arxiv.org/html/2311.18098v1)

§II-D、§III/Figs. 3、5–6：传输门可联合本地预测分布和信道条件，决策是保本地分类或传中间特征。CIFAR100/VGG16 的模拟信道在 0 dB、约 40% 少传时，混合目标相对始终远端高约 0.6 个准确率百分点；同省通信工作点下其它实用门大多接近。用测试数据或真标签的每类门槛仅作上界，且信心统计与完整输出有信息重叠。少传不代表测过端到端能耗、尾时延或模型推理服务。

### [FedMPQ v1](https://arxiv.org/html/2311.18129v1)

§3.4、§4.1/T1/T4：客户端按本地位宽预算逐层量化和剪位；服务端反量化后以浮点聚合，再做 `prune-grow` 重新分配并下发差异化位宽。ResNet20/CIFAR100、`α=0.5`、50 轮、均为 4-bit 激活时，AQFL 32.9、完整 FedMPQ 41.1，FP32 另为 47.0；只做最显著位修剪降至 28.7，不能归因于低位本身。数据是 Dirichlet 生成的异质性，权重、激活、通信格式与实际低位加速不同；保有限精度预算对照，不作部署或 LLM 保证。

### [RDMA Sparse Matrix Multiplication v1](https://arxiv.org/html/2311.18141v1)

§III-B/D、§IV/Fig. 2、§V、§VI/Figs. 3–5/TII：NVSHMEM 路径减少块级同步，可把空闲 worker 调去处理偏斜负载；哪方 stationary 会改变局部累加与消息。单机 DGX-2 上部分小矩阵在 16 GPU/128 列反而变慢；Summit 吞吐边界模型用 3.83 GB/s 作网络受限段斜率（节点共享约 23 GB/s、六卡，§VI 约为每卡 3.8 GB/s），不是独立网测或网卡额定带宽。较窄 SpMM 的相对优势更大，偏计算的 SpGEMM 在大 isolates 上 MPI 与 RDMA 接近。保矩阵分布、本地 cuSPARSE 和通信开销，不把稀疏图负载当 MoE 或增卡线性扩展。

### [Packrat v1](https://arxiv.org/html/2311.18174v1)

§§3.2–3.4、3.7.1、5.3/T3/Fig. 11、§7：在 CPU 核数、batch 固定时用单实例 profile 选择副本、每副本线程、子批；预置新旧实例交错切换避免完全停服。CloudLab c6420、关闭超线程的 TorchServe 对比胖实例，跨批大小平均改善 BERT 1.43×（Graph）、GPT-2 1.71×（按 T3 脚注为 Eager，Graph 在该设置中不可用）。Inception-v3 是另一次负载阶跃：切换约 5 秒，重叠期批延迟临时升 2–3×；权重多副本、NUMA 与队列不能免费，实验没用共享权重。保早期 CPU 对照，未证 LLM decode、现代硬件或 p99 SLO，不把局部实例组合写成通用调度规则。

### [ICL Invariance v1](https://arxiv.org/html/2311.18194v1)

§§2.1、3–3.1/Figs. 1–2：无序线性回归的演示是集合，最优预测不应随展示顺序变化；DeepSet 把此约束写进结构，Transformer 的同位编码是较贴近该约束的受测分支，不保证所有因果层严格置换不变。在线性合成数据的输入/标签分布移位中，同位版本比常规版本更接近 OLS/ridge；小 GPT-2 形态、训练分布与任务先验限定结论。Ch8 已讨论无序对与按序提示不同的学习假设，不把该早期实证当任意语言任务的默认位置策略。

### [LMRL Gym v1](https://arxiv.org/html/2311.18232v1)

§§4.1–4.3、5.1、6/Fig. 5：把部分可观测、信用归因和轨迹拼接做成可分任务；以 BC checkpoint 起训，PPO 用额外在线样本（低于 100k），离线者只有现成轨迹。部分可观测 Maze/Text-Nav 对各方法均更难；PPO 在 PO Text-Nav/chess 等较强，Maze/Wordle 则 ILQL 更强。报告是模拟环境内的平均回报，连资料与对手之间也可能同源；不把单汇总分当作新任务实效、算法普遍优劣或同预算结论。

### [TrustMark v1](https://arxiv.org/html/2311.18297v1)

§§3.1、3.3、4.1–4.2/T1、4.6：只审授权嵌入的原分辨率质量与解码。DIV2K、CLIC 和 MetFace 的适用对象不同；相对优先图质的 Q 版本，B 版本 PSNR 约低 2 dB、受测噪声后 bit 准确率高约 1–2 个百分点。bit 准确率非事件假阳性或作者身份证明；论文没有给这三库上可泛用的误报界，原表也未用纠错缩短有效负载。作者 RTX 3090 平均嵌入/解码 125/25 ms 仅是该实验，非任意图幅服务 SLO。

### [Contrastive Denoising Score v1](https://arxiv.org/html/2311.18608v1)

§3.2/T1–2、§4.3：不另训结构网络，而在已有去噪器的 self-attention 中间表征上约束对应，仍要按输入迭代编辑。T1 相对 DDS 的 CLIP Acc 97.9→97.5%，结构距离 0.0226→0.0203；T2 用户结构评分 4.05→4.65，不能把两个数据协议合成一个效应。层位置和权重改变可编辑性，强约束也可能抑制想要的变化；局部图像和少数 NeRF 示例不证 3D 几何或任意输入同质编辑。

### [RPQ v1](https://arxiv.org/html/2311.18724v1)

§§3–8、Fig. 5/T4–7：以图邻域及路由相关向量监督 PQ，不只降低整向量重构误差。SSD+内存同 Vamana 图、原向量驻 SSD、8 搜索线程，GIST 在 Recall@10 95% 时 DiskANN-PQ 142.3 QPS、RPQ 251.98；SIFT 增幅仅 12%。高 recall 仍要更多 hop 和 SSD I/O；严格内存条件下两份十亿规模图放不下，不能把混合结果搬到纯内存。额外训练、编码、图版本和重排均不能省；ANN recall 不等 RAG 相关性或生产并发。

### [AlignBench v1](https://arxiv.org/html/2311.18743v1)

§3/T3、§4.1/T4–5：按题类选维度，用人工修订参考作为 8 分锚；400 个中文问题、8 个答题模型形成 3,200 个回答，三个评审配方均为 GPT-4-0613。按 general/rules/ours，系统 Pearson 为 0.998/0.999/0.998，样本 Pearson 为 0.618/0.628/0.638（每题先对模型分计算相关，再跨题聚合），均不能代替逐对判断的协议。写作/开放问题并非各项都更好，人评原量尺 1–5 也不是自动评分的 1–10。保 benchmark 端的人评和切片，不重计 CritiqueLLM 训练或把同分母数据拟合当跨行业评估保证。

### [STAMINA v1](https://arxiv.org/html/2311.18763v1)

§§3.1、4、5.1/T2、附录 G/H：按顺序把低秩残差经硬掩码累加到冻结的上一状态，并适配概念 token；训练完成的增量可折叠，不等训练或回滚资产免费。50 个概念场景的 T2(b)，完整和去掩码的平均 MMD 是 2.29/2.91（表尺度），遗忘量 0.01/0.20；T2(a) 的 TI++ 遗忘 0.00 但平均 MMD 2.52，不能称所有目标占优。脸与地标的有限次序、组合负例和训练预算不支持无限持续学习或任意概念保真，不新增一般适配规则。

### [Spacewalk-18 v1](https://arxiv.org/html/2311.18773v1)

§§3.4、4、6.2–6.4/T1–4/Fig. 5：步骤识别与同长视频内检索分开，标注者估计必要上下文，不把名义窗口视为模型实际读取。T1 的最佳模型准确率 13.55%，人类 67% 可看全部上下文，非同窗口。三分钟步骤识别中多源对模型有帮助，但视频内检索的正文总述“无设置高于 55%”与其对应总表 T2 的 EgoVLP 20s 纯视频 55.17% 不符；T4 的配套消融在该设置加转录为 53.43%。验证集域窄，增加信息并不保证有益；不推出通用时长、全模态优越或航天部署效用。

### [CoDi-2 v1](https://arxiv.org/html/2311.18775v1)

§§3.1–3.2、4.2、5/T4–5：把交错的文字和模态特征输入 Llama-2-7B，生成文字或供图像、音频解码器消费的连续条件；按输出域另运行扩散，较高保真任务还可能直接传原始条件。与原 CoDi 的组合扩散不是同一核心。T4 DreamBench 的 CoDi-2/KoSMOS-G DINO 0.703/0.694，但图像编辑 CLIPSIM 0.147 低于 InstructPix2Pix 0.151；某一素材任务改善不证所有输出域。未隔离数据规模、底模或解码成本，历史案例保在日报。

### [Latent Preference Biases v1](https://arxiv.org/html/2311.18812v1)

§§3.1–3.2/T1、§4.1–4.2：在 13 模型、三个无害探针验证任务上，受限相对 WEAT 是平均准确率高 4.4 点/相对误差少 27%，不是对社会属性真实值或行为预测的准确率。新域探针是训练标签、词集和层位共同作用的测量，论文也见任务与模型族交互。仅作防御审计的待查信号，不将可读关联解读为模型观点、实际对用户输出或减弱拒答的办法。

### [IMMA v1](https://arxiv.org/html/2311.18815v1)

§§5.2–5.3/Figs. 10–11、§6：分发权重时，模型侧完整性保护必须同时测正常生成/适配效用。Fig. 11 的单目标对照损坏其它概念的正常图质。§5.2 的 30 人评价目标相似性；§5.3 另一次比较模型侧与数据侧防护，报告 30 人、10 个数据集。两个人评的任务和分母不同，不合并统计，也不作等效性或全模型证明。把授权用例质量及残余风险分验，只在受测协议内有意义；不记录有害适配或规避流程，不称模型已获得普遍免疫或安全认证。

### [Dichotomy of Implicit Biases v1](https://arxiv.org/html/2311.18817v1)

§3.1、[§3.2–3.3](https://arxiv.org/html/2311.18817v1#S3.SS2)、Thms. 3.4–3.5、3.9–3.10 与 Fig. 1：理论限二阶光滑齐次模型、零起始输出、梯度流及大初始化配小且非零衰减。在 `(log α)/λ` 两侧的不同渐近时点，可分分类的早期极限是初始梯度特征最大间隔，平方损失回归在训练特征线性独立时为核空间最小范数；晚期极限点（分类为方向）只得相应非凸问题的 KKT 必要条件，不是全局最优或通用停点。Fig. 1 的两组对角线性分类中，稀疏真实方向的留出准确率晚期上升，大 L2 间隔例早期已拟合且泛化良好、继续训练后反降。共享 owner 在 [Ch4 局部训练核](../../../../books/part-01-worldview/04-why-models-learn.md#随机前向近似与局部训练核) 写入该窄反例，要求同留出协议比较阶段；[独立写前](../_sources/daily-20231202/BOOKS_PRE_DICHOTOMY.md)和[实际写后](../_sources/daily-20231202/BOOKS_POST_DICHOTOMY.md)齐，不外推到有限宽离散训练或 LLM 停步。

### [MicroCinema v1](https://arxiv.org/html/2311.18829v1)

§§3.1–3.3、4.2–4.3/T2–4：先生成中心参考帧，再让时序扩散消费该帧和文本；外观注入与参考 latent 进入噪声是两个作用点。UCF-101 T2 用 17 帧、2K 样本、不用时序超分，Add-to-EncDec 加 SPADE 前后 FVD 525.02→508.56。T4 改用 10K 样本，在相同 LLaVA-1.5 prompts 下只换首图源 SD-2.1→SDXL，FVD 412.53→336.40；不能跨表拼差额或把首图改善归为时序模型。首图、视频生成和上游误差都计费，不证明运动真实性、通用画质或净提速。

### [VIDiff v1](https://arxiv.org/html/2311.18837v1)

[§3.4/Fig. 4](https://arxiv.org/html/2311.18837v1#S3.SS4) 的有限窗视频转换把上一生成片段末 `n` 帧替换到新片段前 `n` 个源条件帧；训练让窗首带对应监督。它不是 ART·V 在逐帧生成时单留的全局首帧锚。§4.4/Fig. 6 无 LVT 仅给定性对照，整方法指标不隔离跨片段身份、运动和误差累积；自产尾帧可能传播错误，串行窗口和全部去噪继续计费。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#长视频历史身份连续性与可读范围)已有受信源帧、自产历史、重叠条件及回归边界；按[独立标准审阅](../_sources/daily-20231202/EVIDENCE_REVIEW_VIDIFF.md)仅报告，不称量化的长程保证。

### [Curriculum Data Augmentation v1](https://arxiv.org/html/2311.18838v1)

§2.3、§3.4–3.5/T2–4：只在合成数据恢复阶段按步扩展裁剪难度，验证阶段是另一配方。T4 的 ImageNet-1K、50 IPC、ResNet-18 用 4K 次恢复迭代，46.8→53.5。T2–3 的另一组只用 1K 次恢复迭代：复跑常规 44.90、逆序最佳 44.39，而固定 easy 的一个设置还能达到 47.88；不能把这些数与 T4 拼成同预算对照。ImageNet-21K 恢复另依赖从 ImageNet-1K 初始化的教师。保受限合成数据对照，不外推一般课程学习，也不忽略恢复、教师和验证费用。

### [Retrieval vs Diffusion v2](https://arxiv.org/html/2304.10253v2)

相对 [v1 T1](https://arxiv.org/html/2304.10253v1#S4.T1)，[v2 §4.5/Figs. 1、5–6](https://arxiv.org/html/2304.10253v2#S4.SS5) 新增完整 ImageNet 配方和 Caltech256 对照。完整 ImageNet 检索与较强合成支路是 79.0±0.2 / 78.8±0.2，Caltech256 检索、个性化合成、CLIP prompts 为 68.4±0.4 / 68.1±0.3 / 68.2±0.2；这些读数不判显著或不显著，新增数据量对照也不是固定同一检索快照。近重复用感知哈希加人工回看，不排除语义重叠或训练先验；§3 与 §4.5 对 126,861 的身份不同，不采泄漏百分比。[Ch27](../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界)已要求来源与拆分可复查；只报告数据条件变化，不重计低数据结果。

### [SeViLA v2](https://arxiv.org/html/2305.06988v2)

[v1](https://arxiv.org/html/2305.06988v1#S3) 已有双模块和反向伪标注。v2 [T11](https://arxiv.org/html/2305.06988v2#S4.T11) 零样本 `16→4/32→4` 固定下游四帧，NExT-QA 63.4→63.6、How2QA 72.4→72.3；[T23](https://arxiv.org/html/2305.06988v2#S8.T23) 另比直读 4 帧与先读 32 再选 4：1.79/3.28 s/sample、7.56/7.98 GB，不是相同全链输入，也不跟 T11 拼为一个工作点。只保新增的定位开销与任务反侧；书稿已分可读范围、输入验证与前置费用，不改 Books。

### [Focused Transformer v2](https://arxiv.org/html/2307.03170v2)

[v1](https://arxiv.org/html/2307.03170v1) 已有 passkey 和多示例；v2 [§4.3、A.5/T6](https://arxiv.org/html/2307.03170v2#A1.SS5) 新增 Qasper 验证子集零样本，Harness 区分是非和开放问题。LongLLaMA 3B 的 2K→8K 为 18.7→26.6，LongChat 7B 为 19.4→28.8；两个模型的参数及访问条件不等同，表中没有 OpenLLaMA 3B 随长度外推。附录 B 的 LongLLaMA 用 dense attention，不能把小模型的 kNN 路径或 passkey 的成功直接当文档理解依据。[Ch22 读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已区分读入、读出和费用，新增仅报告。

### [Language Models as Black-Box Optimizers for VLMs v3](https://arxiv.org/html/2309.05950v3)

[v2 §6](https://arxiv.org/html/2309.05950v2#S6) 把文生图列为后续；[v3 PDF §6/T6](https://arxiv.org/pdf/2309.05950v3) 新增观察实际生成产物、反馈后改条件再生成的对照。作者方法做三轮条件优化，两位人评员以 1–5 分评图像忠实度；文生图中作者方法 2.62→3.56，人工 2.28→2.86，起点不同，参考图反推文本是另一任务。只证在特定目标上的定量读数，不支持同起点、同费用整体优势或恢复唯一原 prompt。图像重采样及评审调用全计，[Ch80 视觉反馈](../../../../books/part-07-agent/80-reflection.md#从可执行检查到视觉和文字比较)已有产物、代理和真实结果分责，修订仅报告。

### [SELF v3](https://arxiv.org/html/2310.00533v3)

[v3 §4.2.2/T2](https://arxiv.org/html/2310.00533v3#S4.SS2.SSS2) 的增量是固定首轮数据上的反馈对照：GSM8K SFT 24.49、该 RLHF 25.55、SELF 27.67，最后一个数已见 [v2](https://arxiv.org/pdf/2310.00533v2)，不当新性能。SFT 已错回答的识别率 24%／72% 是不同反馈接口，不是全体作答的准确率、校准率或相同预算的比较。同 SFT 起点不等同监督规则，标量模型训练、文本反馈和数据筛选各有成本；Ch31 已区分奖励代理与真实结果，只保首轮反侧，不为文本反馈背书。

### [PassUntil v2](https://arxiv.org/html/2310.03262v2)

[§4.1/Theorem 1](https://arxiv.org/html/2310.03262v2#S4.SS1) 保留第 `r` 次成功时的 `K`，将 `r/K` 从“无偏”修订为独立、定常 Bernoulli 试验且未被截断时的最大似然估计。旧证明里的 `r/E[K]=p` 不推出 `E[r/K]=p`；达到调用上限但未完成的题是截断，不足以读作真实零或用只完成的题无偏替代。猜中基线非零及换解码策略是独立限制；保纠错和每题额外采样代价，[独立回执](../_sources/daily-20231202/REVISION_REVIEW.md)确认 Books 未采用该估计量，无需改书。

### [Context Utilization in Summarization v2](https://arxiv.org/html/2310.10570v2)

[§4.2/Figs. 4–5 和附录 D](https://arxiv.org/html/2310.10570v2#S4.SS2) 的新增项是 MiddleSum：从五个自然长文集选 225 份最早对齐到参考摘要的显著句至少在 1,200 词后的文档，与同量的全数据取样参照比较；v1 已有位置移动和随机填充。Llama-2-13B 用分块再汇总在 Arxiv、PubMed、SummScreen 改善，附录中 Mistral-7B 有改善，Xgen-7B 不明显；最多可发出六次摘要生成，不能拿单次预算作分母。不是同内容位置消融、内部 attention 证据或长度上界；[Ch22 的读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已经分开读入与支持答案，本次只留实证差额。

## 5. 缺口与下一步

- 已落实：[第二批 24 项](../_sources/daily-20231202/CALIBRATION_SECOND.md)的独立证据来自 [A 批八项](../_sources/daily-20231202/EVIDENCE_REVIEW_SECOND_A.md)、[B 批八项](../_sources/daily-20231202/EVIDENCE_REVIEW_SECOND_B.md)、[C 批七项](../_sources/daily-20231202/EVIDENCE_REVIEW_SECOND_C.md)及 Ch4 单项；所有回执所提更正已并入 §4。VIDiff 有独立标准回执。R602、R614 已按重要修订写；R625 的教师参数/标签平滑记号、R654 的扰动代表性限制仅留更正，不重新计入候选，见[独立回执](../_sources/daily-20231202/REVISION_REVIEW.md)。
- 已落实：[末批 Replace 独立回执](../_sources/daily-20231202/REVISION_REVIEW_SECOND.md)所核 #517、#525、#563、#588、#600 已并入 §§3–4，仅报告。#529、#581、#682 仅保更正或不重计；#499 的综述分类重组和 #544 的人评协议补充已作代表排除独核，不当作新防御机制。[作者差分](../_sources/daily-20231202/ARXIV_SUPPLEMENT.md)保留其余不重计项；[发现记录](../_sources/daily-20231202/DISCOVERY.md#校准后恢复)另留 New #180 管理重叠提示（非撤回裁定）和 Replace #679 安全措辞纠正的原件，均不新增安全或认证结论。
- **本窗终态保留项，不用于正面证据、不进入 Books，不支撑无遗漏或性能、安全保证：** [机构逐源查证与停点](../_sources/daily-20231202/INSTITUTIONS.md)已处理可恢复的入口；历史研究索引缺档、Seed 漏返与 Meta EMMA 只有目录/晚侧明确时间，按各行的同期目录、可核日期或同版原件定点重开。SeamlessStreaming 具名制品窗前、SeamlessM4T v2-large processor 本窗合入，不另计论文。混元维持暂停，只有授权后才重开，不查镜像。
- [Qwen、DeepSeek、GLM 的本窗终态保留](../_sources/daily-20231202/INSTITUTIONS_SUPPLEMENT.md)：Qwen 仅在恢复 1.8B-Chat 或旧支系的同窗公开卡/正文且有实质差额时重开；DeepSeek 缺带窗日期的官方研究档或具名发布/确版制品；Z.AI 缺同期 Research 原件、具名作者稿或独立制品差额。均不采作正面证据、Books 或无遗漏断言。
- Ego-Exo4D 的 [同族独立补充 PDF](../_sources/daily-20231202/DISCOVERY.md#第二批-ego-exo4d-去重结论)已实际证实包含相同跨视角对照。只确证本窗 arXiv v1 公告，不把补充材料视为该渠道独立新增，不列此候选、不倒填官文时钟；仅在取得时点可信且改变结论的其它确版差额时重开。
- DMD、CompWoB 的[写前](../_sources/daily-20231202/BOOKS_PRE.md)和[写后](../_sources/daily-20231202/BOOKS_POST.md)均已核；Ch4 的[写前](../_sources/daily-20231202/BOOKS_PRE_DICHOTOMY.md)和[写后](../_sources/daily-20231202/BOOKS_POST_DICHOTOMY.md)亦已核。作者未修改共享书稿，这三处写后不代替全日报验收。

## 6. 复核

复核者：Codex `01a25b22-1b90-7ee0-b169-d41976d98a09`（非本日报作者、非三处 Books 写入者）。

结论：通过

实核路径、标题与完整的 2023-12-01 BJT 来源窗。复算早、晚两份原榜各 696 个唯一 ID、次序相同，New/Cross/Replace 分别 385/68/243；同窗的 CS 公告和约定 12 类主题切片不等全学科或全榜逐篇。[首批准入](../_sources/daily-20231202/CALIBRATION.md)的具名 DOI 阳性只验证组合方法。核实际 §2 对应每日来源 14/14，按 §5 隔离历史缺档；独立复取 Seed `total=12`、实返 11、无后页，复取 Meta processor PR 事件确认开 PR 在左界前、合入在窗内，不据此批准新权重、研究首发或整源覆盖。混元仍暂停。

实际 §3/4 共 47 条一一对应，日期均在窗：首批 15 项的 [前八](../_sources/daily-20231202/EVIDENCE_REVIEW_FIRST_A.md)与[后七](../_sources/daily-20231202/EVIDENCE_REVIEW_FIRST_B.md)均已核，确认 VLM ICL 的反侧、CritiqueLLM 的抽样单位、TaskBench 的两组人评及 X-InstructBLIP 的表内不一致已按确版改稿。复用 §5 列明的 24 项第二批、VIDiff 和 7 项重要修订独立回执；DMD、CompWoB、Ch4 三处实际写后都通过，未新增 Books 改动。复用首批 4 个普通 New 排除样本、第二批 4 个普通 New 与 6 个 Cross 排除样本、末批 2 个 Replace 排除样本，不当整栏穷举；另直接核 New #180 官方重叠提示非撤回、Replace #679 只移除认证措辞，均不采操作细节、认证保证或新增防御效果。

V3、相对路径与 Markdown 锚点、空白及 `git diff --check` 通过；结构校验不代替上述语义复核。
