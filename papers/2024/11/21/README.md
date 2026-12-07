# Daily Research — 2024-11-21

**规范：** V3
**窗口：** 2024-11-20 ～ 2024-11-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:39:34+08:00

## 1. 结论

本窗有两类容易混淆的边界。第一，**预算不是一个总数**：Anthropic 把 Messages API 的总 TPM 改成输入与输出各自的 TPM；入口不能拿总量余量替任何一个硬资格。已在 Gateway 章补入这一点，同时保留厂商的外部合同与 Engine 的内部 SLO/显存准入分工。

第二，**在更便宜的代理上成功，不等于原语义保持**。CSpD 的连续残差采样有条件地接上离散 speculative decoding，但 v1 未闭合实现的路径密度与端点密度，不采其无损主张；SparseInfer 则显式接受一个可测的误差，以便在 ReLU 化模型的 Decode 阶段提前跳过通道。多模态与训练侧的几组结果同样只支持相应条件下的设计选择：模态证据不能由文字捷径替代；自生成单元测试能产生偏好监督，但不是真值裁判；训练数据可剪不表示长尾覆盖不变。

按日公告与机构原件筛选后为 **13 个唯一材料家族**，其中 11 项标准审阅完成、1 项深入完成并写入 Books、1 项已审见中心证据争议而隔离。另有 1 项已有覆盖，其余 10 项仅报告。原始宽榜的 664 行不是候选或当日首公开计数；Meta 的编目、OpenReview 早公开同核和后到 arXiv 不重计。未复现实验或代码。

## 2. 来源覆盖

实际查询与停止位置、去重和代表排除记录见 [发现记录](../_sources/daily-20241121/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 日期/主题定位；[官方 RSS](https://openai.com/news/rss.xml) 读 11-19 至 11-21 相邻发布；[GPT-4o 11-20 release note](https://help.openai.com/en/articles/9624314-model-release-notes#november-20-2024) 无机制或可归因对照。Grab 精确时区在北京 11-21。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 当期存档](https://web.archive.org/web/20241120012651id_/https://www.anthropic.com/research) 定点核评测统计博客，落窗但与 11 月初预印本同核；[Platform release notes](https://platform.claude.com/docs/en/release-notes/overview#november-20-2024) 查 11-13 至 11-21，本窗 1 个入口契约变化。 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/) 限日主题检索；可分的 wearable scaling [11-20 解说](https://research.google/blog/scaling-wearable-foundation-models/) 与 10 月 [同核 v1](https://arxiv.org/abs/2410.13638v1) 去重。 | 已检查 | 仅覆盖可分材料；具名暂停项未查，见 §5。 |
| SRC-META-AI | [官方 publications p11](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=11) 到 [p12](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=12) 跨过 11-20；FA3 与 Llama Guard Vision 编目非首发；INT4 卡片限定在摘要、已发布模型卡与后到预印本三种不同事件。 | 已检查 | 无 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml) 在 11-15 1M 上下文和 11-28 QwQ 之间无当窗条目。 | 已检查 | 无 |
| SRC-DEEPSEEK | [官方 R1-Lite-Preview 11-20](https://api-docs.deepseek.com/zh-cn/news/news1120/)；网页体验、可见推理过程与厂商自报结果，不采用后续 R1 技术稿或未知部署机制。 | 已检查 | 无；当日未披露相应机制，不列为候选。 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog) 读 2024 年 11 月段（11-04）；[MoonshotAI](https://github.com/MoonshotAI) 对目标日的长上下文/Agent 做定点补查。 | 已检查 | 无当窗技术原文线索；不宣称完整站史。 |
| SRC-TENCENT-HUNYUAN | 按用户边界整源、不可分材料均暂停；未查询或替代。 | 受阻 | 用户授权暂停，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[官方代码入口](https://github.com/zai-org) 与限日 GLM 技术查询。 | 受阻 | 现行入口未恢复可据以声称完整的 2024-11-20 原始目录；没有具名待核材料。 |
| SRC-BYTEDANCE-SEED | 官方 EN、2024 论文 p0 与 p20 界，技术博客 p0 两条至 p20 空；[Article 166](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms) 11-20 官方贡献公告，合并后到 arXiv 证据。 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和 [代码](https://github.com/PaddlePaddle/ERNIE) 定位，[千帆更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 11 月窗口读到 11-20 SDK 对两个精调 API 的封装，无机制或语义增量。 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | [首个 MiMo 模型官方项目](https://github.com/XiaomiMiMo/MiMo) 2025-04，晚于本窗。 | 不适用 | 无 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[产品技术博客](https://agent.minimax.io/docs/techblog) 与 [项目组织](https://github.com/MiniMax-AI)，限定 11-20 与视频/Attention/Agent；查到窗外发布边界。 | 受阻 | 当年 11-20 的完整原始技术目录未恢复；未发现具名待核材料。 |
| SRC-ARXIV | [CS 官方 11-20 公告存档](https://web.archive.org/web/20241120024731id_/https://arxiv.org/list/cs/new) 一页含 New/Cross/Replacement，12 分类按项目主题查找，读取相关题摘与修订信号，确立 11 个当窗 v1 家族。 | 已检查 | 不以宽榜计数断言全学科召回。 |
| SRC-OPENREVIEW | 由 UltraMem、Instant Policy 等现成线索触发 [公开 notes 搜索](https://api2.openreview.net/notes/search)，限精确题名、同核、公开根 note 和日期字段；9 项同核早公开，暂停稿未访问。 | 已检查 | 暂停具名项不用于覆盖或去重结论，见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Claude Messages API Rate Limits](https://platform.claude.com/docs/en/release-notes/overview#november-20-2024) | 2024-11-20 | 总 TPM 约束换成 input/output TPM；入口校验由一个预算变两个。2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)。 |
| [DSTC](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms) | 2024-11-20 | 已有 DPO/KTO 需要排序标签；共同运行自生成代码与测试，用相互检验筛偏好对。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部标签构造与比较器，不改变 DPO 目标或可信 oracle 的前提。 |
| [SymDPO](https://arxiv.org/html/2411.11909v1) | 2024-11-20 | 示例可被文字捷径解出；符号重映射改变 chosen/rejected 对视觉示例的依赖。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 VQA/ICL 人口的数据构造，不普遍改偏好损失或证明视觉理解。 |
| [VL-Uncertainty](https://arxiv.org/html/2411.11919v1) | 2024-11-20 | 仅调采样温度可能复现稳定错误；在视觉与文本输入变体上聚合语义熵，增加检测轴。2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像扰动及 judge 的有效性是局部条件，不能作通用拒答门。 |
| [Continuous Speculative Decoding for Autoregressive Image Generation](https://arxiv.org/html/2411.11925v1) | 2024-11-20 | 连续 latent 不能直接重用词表 residual；尝试轨迹密度比较与连续剩余分布的补样。2 + 2 + 2 = 6 | 争议 | 暂缓：实现中的真实 proposal law 与基线 target law 未闭，见 §5。 |
| [FLAME](https://arxiv.org/html/2411.11927v1) | 2024-11-20 | 单文本向量与长 caption 瓶颈 → 冻结 LLM、多视角读出共享前缀、独立对齐。2 + 2 + 2 = 6 | 标准完成 | 仅报告：适合相关语料与读出的对比预训练分支，不把离线开销外置写成训练全面省算。 |
| [Reviving Dormant Memories](https://arxiv.org/html/2411.11932v1) | 2024-11-20 | 单指令下遗忘分数难区分访问失败与知识变化；替换提示条件，并让 rationale 难度影响 replay 配额。2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件恢复是诊断边界，不是知识保存证明或 replay 通用分配政策。 |
| [DynFocus](https://arxiv.org/html/2411.12355v1) | 2024-11-20 | 固定视频 token 预算难同时保细节与时序；按问题选详细帧，其余帧保留粗表示。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视频编码工作点，不改变源时间与消费端验证边界。 |
| [Data Pruning in Generative Diffusion Models](https://arxiv.org/html/2411.12523v1) | 2024-11-20 | 大数据不保证等边际贡献；正/反序与随机对照显示聚类剪枝对分布不同的任务不一致。2 + 1 + 2 = 5 | 标准完成 | 仅报告：作者图像规模的保留率与数据分布对照，不能给跨数据通用剪枝阈值。 |
| [Thinking Before Looking](https://arxiv.org/html/2411.12591v1) | 2024-11-20 | 先看图可能污染推理计划；问题先派生视觉查证策略，再让看图模型消费。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限验证顺序，非替代原始视觉证据或新通用 Agent 规划。 |
| [SparseInfer](https://arxiv.org/html/2411.12692v1) | 2024-11-20 | 可跳过的 ReLU 支持不能等投影后才知道；用廉价 sign predictor 估计，阈值交换错剪与工作量。2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-FFN` [Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#激活的数值形式与内部预算)，选支持、错选与执行成本分开。 |
| [CATCH](https://arxiv.org/html/2411.12713v1) | 2024-11-20 | 固定扰动可能遮掉本 token 需要的证据；用互补视图与非视觉参照做动态选择和对比。2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉消融代理和额外前向的局部取舍，不授“识别真实证据”的结论。 |
| [ACING](https://arxiv.org/html/2411.12736v1) | 2024-11-20 | 目标 API 无梯度、人工搜索狭窄；可控白盒将连续动作译成指令，用有限下游反馈选最优。2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定任务/代理的黑箱搜索，不能直接迁移最佳 prompt 或授权线上自改。 |

## 4. 证据与知识整合

### [Claude Messages API Rate Limits](https://platform.claude.com/docs/en/release-notes/overview#november-20-2024)

核 2024-11-20 精确条目：替换旧 total TPM，新限制是输入 TPM 和输出 TPM；11-21 的 Admin API 是另一事件。因改了客户端的设计约束，按 6 分额外深入受影响内容。独立预算不可由和反推：同为 100 个合计 token 的两份请求，短输入长输出者可能因剩余输出额度不足失败，另一个可通过；示例仅是数学反例，不指 Anthropic 的真实额度。历史配额、当时缓存计费和预扣/返还算法均未在该条披露，现行文档不能倒填，也不据此推断 Prefill/Decode 调度或性能。写入 [Ch62 的入口设计段](../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)，位于 service-cost 标量与租户硬上限之后、reasoning effort 之前；Ch56 保持 Engine 的最终内存/SLO 责任，Ch70 仍负责成本口径。已回读实际落盘与两侧语义。

### [DSTC](https://seed.bytedance.com/en/public_papers/dstc-direct-preference-learning-with-only-self-generated-tests-and-code-to-improve-code-lms)

本窗事件是 Seed 官方贡献公开；[arXiv v1](https://arxiv.org/html/2411.13611v1) §3、Table 1–4 与 Appendix A 支撑方法细节，非本窗第二次发布。候选程序与测试分别生成，程序-测试执行矩阵用于 minimax 筛选测试，代码与测试拼接提高自生成比较标签的区分力，再把偏好交给 OpenRLHF 的 DPO/KTO。Table 2 StarCoder2-15B-Instruct 在 HumanEval Plus 上 DSTC+DPO 66.5、参照 62.2，但 MBPP Basic 低于直接 DPO（76.4 vs 76.9）；不是每个对照都赢。Table 3 扩到 DeepSeek-Coder-33B，Table 1 用另一强模型生成测试核标签，不是人工真值或形式化 oracle。相同模型产出的程序与测试可共错，测试执行、失败判定、N×M 试跑和生成都计费。仅报告有限偏好数据制备支路，保留独立执行与规格验收，不把它当目标函数改进。

### [SymDPO](https://arxiv.org/html/2411.11909v1)

Exact v1 §3.1–3.2、§4.2–4.3、Table 1 和 Fig.4：把 in-context demonstration 中的答案改作与语义无关的符号，对映射一致与不一致的回答建偏好，DPO 目标基本不变。OpenFlamingo 3B/9B 与 IDEFICS 9B 的 4/8/16-shot 作者对照包含一般 DPO；移除示例图像的消融看到依赖变化，支持“训练可降低这类文字捷径”，不证明真实世界视觉忠实性。提示构造、映射歧义、示例采样和适配成本随任务而变；CIDEr 与 VQA Accuracy 不合并。保留为 Ch34/Ch23 之间的数据案例，不改偏好目标与来源身份。

### [VL-Uncertainty](https://arxiv.org/html/2411.11919v1)

Exact v1 §3.1–3.3、§4.1–4.3：给同题图像轻重模糊并重述文字，用 judge 的双向蕴涵将多次输出归并为语义簇，再以簇概率熵测不稳定；不依赖目标模型 logits。10 个 LVLM 在四个作者基准上有单模态、双模态和只改温度的对照，支持在该扰动族下额外筛查，而非低熵即真。模糊可能使决定答案的小字/局部属性消失，改述可能变问题，蕴涵聚类也可能错；重复生成与两两 judge 有成本。检测阈值和基准标签依赖评估人口，保留原图/文本和独立核实。仅报告 Ch66 的局部评估分支，不放入通用拒答条件。

### [Continuous Speculative Decoding for Autoregressive Image Generation](https://arxiv.org/html/2411.11925v1)

Exact v1 §3.2 Eq.(1)、§3.3 Eq.(6)–(9)、§4 Table 1–4。若对同一空间中的真实 (p,q) 采草稿、用 `min(1,p/q)` 验收，剩余质量的归一化密度为 `(p−q)₊/Z`；提议来自 (p) 时可用 `(p−q)₊/p` 做第二层接受，归一量 (Z) 可消去。这个恒等式不提供实际 (p,q)。Eq.(1) 的转移乘积是**整条路径**的条件或联合密度因子，不是给定初始噪声后端点的边际密度；若想改在扩展路径空间作验证，须另证实际 target、经 alignment 的 proposal、拒绝补样和下一个前缀都满足同一 law。v1 把两种对象写成同一个比值，轨迹对齐、预填和有限尝试也不能只靠标准 residual 恒等式补齐。故争议不缩成“FID 不同所以一定有偏”，而是**原文实现的 exactness 未获足够证明**。

作者在单张 NVIDIA A100、ImageNet 256×256、MAR-B/L/H 官方权重下报告：MAR-H target、MAR-B draft、`γ=32` 是 batch 1 的 1.44× 与 batch 256 的 2.33×；MAR-L/MAR-B `γ=4` 有 batch 8 仅 1.00×。CFG 条件下 MAR-H FID 1.55、H/B 1.60±0.05，FID/IS 相近不能检验分布恒等。输入是类别/图像生成条件，输出是 256×256 图像，不对应文本 token 长度；精度及服务并发/SLO Not Disclosed，不外推。草稿、轨迹展开、重试、预填与图像解码均有开销。保留 Ch48 和 Ch24 边界，不用争议实现支持任何无损事实或 Books 条目。

### [FLAME](https://arxiv.org/html/2411.11927v1)

Exact v1 §3/Fig.2–3、§4 Table 1/6/7、Fig.5：固定语言底座，对同一长 caption 提示多个语义维度；把公共前缀合起来计算，mask 阻断各 facet 互读，只训练图像端与对齐层，可把固定文本 embedding 离线化。CC3M 上复用相同训练语料的比较和 prompt 数量消融都支持局部有效性：9 个 facet 并非各项优于 7 个。YFCC15M 的长文本检索对 WIT-400M CLIP 同时换了底座、训练数据与长度资格，不能将差异纯归 mask 或宣称更少总训练算力。预计算、存储和变更文本底座后重嵌入是额外成本；分类和短文本不是同一消费者。仅报告 Ch23 的表示及预训练实现分支。

### [Reviving Dormant Memories](https://arxiv.org/html/2411.11932v1)

Exact v1 §3/Fig.2/Fig.5 和 §4–5/Table 1/2：同一学习后模型换提供的部分 rationale 或加任务无关的 rationale 格式示例，若部分成绩回来，则旧指令下的分数不是知识已删除的充分证据。作者再用有/无原指令生成该 rationale 的相对 PPL，把固定 replay 比例在旧任务间重分配，与均匀分配和 InsCL 对照；结果只涵盖 Long Sequence benchmark 的两种任务序和受测模型。引导可能提供新信息，prompt 改变 I/O 或训练难度，高 ratio 也不唯一识别知识丢失。代价包括 rationale 数据、前向估计、回放容量与额外提示；不从行为恢复写成参数知识完整保存，不替代独立旧任务与新任务回归。

### [DynFocus](https://arxiv.org/html/2411.12355v1)

Exact v1 §3–4 与 Fig.3：先从帧特征聚类去重复，结合文本选择 event prototypes；重点帧用更多空间 token，其余用更少 token 保存时间轮廓，最后交 Vicuna-7B。短视频对照中接近的 ANet-QA 成绩在对 ST-LLM 的较低 token 工作点；多细节长视频仍需验证选择器是否漏掉非显著但组合必要的帧。保留全帧视觉编码、聚类/选择与两阶段训练费用，不将送入 LLM 的 token 数直接当显存、TTFT 或系统吞吐。Ch23 只收录报告中的局部设计证据。

### [Data Pruning in Generative Diffusion Models](https://arxiv.org/html/2411.12523v1)

Exact v1 §3.2、§4 与 Figs.1/5：按 CLIP/DINO 等表示做聚类，比较靠近中心、分散及反向选择，并保随机子集与未剪基线。CelebA-HQ 上随机往往可与聚类竞争，ImageNet-1K 的多组剪枝则降低 FID，反向策略存在退化；“保留率可降”是模型、训练预算、表示和分布共同决定的区间。投入还含特征制备、聚类与训练；FID 不单独认证罕见模式、覆盖和公平性。Ch27 仍以数据分布和真实下游评价为准，不采固定保留率、全生命周期省算或普遍平衡保证。

### [Thinking Before Looking](https://arxiv.org/html/2411.12591v1)

Exact v1 §3.3–3.5、§4.2–4.3 与 §5：先用问题文字构造视觉查证计划，从中筛步骤，再把该计划与原图交给负责回答的模型。与同时图文思考对比，在 MMVP、MME 等特定任务可改善，但作者也观察到有类别反退；替换 plan generator 的消融支持这项工作点，不把 prompt 复杂度、额外调用和总推理预算固定成同一变量。文字计划不是已经看见的视觉证据，可能引入先验错误；长输出、生成成本和问题类型限制推广，保留直接看图/人工查证。仅报告处理次序与边界。

### [SparseInfer](https://arxiv.org/html/2411.12692v1)

Exact v1 §IV、Fig.2–4、Table I–III：将输入、权重符号位压包后，用位运算的符号计数近似 ReLU gate 的符号，保守系数 (α) 减少误跳，结合真零稀疏 GEMV；只用于 Decode。Orin 64GB、Ubuntu 22.04、JetPack 6.0 DP/CUDA 12.2、GPU 预加载权重，GSM8K 前 10 样本的端到端 token generation 对照用 llama.cpp/PowerInfer。ProSparse-Llama2-13B 在 (α=1.02) 时对 PowerInfer 为 1.21×，另一 PyTorch 质量路径上 GSM8K/BBH 均分降 0.72 点；不能当同一路实现的精确联合保证。具体张量精度、输入输出长度、并发与 SLO Not Disclosed。没有一般的符号正确性：两正一负的乘积中，负项若幅值更大，真实和仍可为负；作者也发现早层输入分布例外。Ch16 已说明提前选 support 才可能省投影，以及完整计入预测、索引和错选，运行时布局交 Ch49；不重写为普通 SiLU/SwiGLU 的无损优化。

### [CATCH](https://arxiv.org/html/2411.12713v1)

Exact v1 §3.2–3.4、Fig.2/3 与实验小节：视觉分割构造互补图，每 token 对照“无图条件”的输出分布，并动态选择和调节 contrastive decoding。MSCOCO 的对照与 LLaVA-1.5、InstructBLIP（Vicuna 7B）的作者评价支持特定 hallucination 测试，不能证明“偏离无图分布的部分一定是当前 token 的真实因果视觉证据”；图像遮挡/漏分、prompt 先验、额外前向与分布差计算会影响选择和净成本。原图与不加干预的直接生成仍是基线，不把作者的 vision defect 归因为唯一幻觉机制。

### [ACING](https://arxiv.org/html/2411.12736v1)

Exact v1 §3–5 与 Table 2/附录预算分割：actor–critic 搜索连续向量，固定白盒把向量读成普通离散指令，目标 ChatGPT API 只返回答案以形成 reward；冻结选出的指令在测试集比较。30 项比较三 seed，14 项最高，替代 InstructZERO、INSTINCT、APE 的结果不等于任何任务都赢；结论里 31 与主表 30 有记数差异，此处只用主表。候选挑选与重复评分共用有限查询预算，还需白盒 decode、验证样本与 judge；请求预算不自动等于 token/开销预算。同分布选择的成功不认证 API 升级后的复用和线上安全，保留固定 prompt 与独立 held-out 测量。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在下列授权或可核材料实际变化时定点重开。
- 本窗争议暂缓：[CSpD v1](https://arxiv.org/html/2411.11925v1#S3.SS2) 缺把真实 proposal 路径、目标路径、有限补样/预填与完整提交过程连接起来的证明及实现对应。可接受作者针对 exact v1 的勘误、或有对应伪代码的扩展空间证明与独立校核；后版本身不能倒替 v1。重开 §4 该段；不用于正面准确性、Books 或生产保证。
- 暂停保留：腾讯混元整源与不可分内容，以及具名 Google/OpenReview `FDruZlKWUb` 不复查、不找替代，不支持覆盖断言。仅待用户恢复该范围时，按 §2 定点核原文与公开日期。
- 索引检索受限：Z.ai 与 MiniMax 当前入口未证明 2024-11-20 目录完整，也无具名必要正文缺失。若获该日官网归档目录或带原始日期的技术发布，只重开 §2 相应行；不把它们当作无遗漏证明。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；Ch62 实际写入由独立于书稿写入者的日级作者回读。

结论：通过

回读全部 13 项的日期、贡献、证据边界与 Books 处置；抽核代表性领域外、仅编目、早公开同核和方法冲突项。DSTC 使用有落窗日期的官方公开摘要与后到论文限定同家族证据，不把 arXiv 提交日当该日报首发。核 CSpD v1 §3.2–3.3 的路径和端点密度，仍隔离未经证明的无损主张；其余不把受限任务或查询预算外推。核 Anthropic 官方 11-20 兼容变更与 Ch62 实际正文，不推厂商内部调度或把 Gateway 代替 Engine。独立非写入者确认上下文衔接与落位。语义复核与下列机械检查分别判定。

机械检查：`validate_research.py --report` 通过 1 份 V3；窗口回归 42 项通过；两份新 Markdown 的空白检查和 Ch62 scoped `git diff --check` 通过。
