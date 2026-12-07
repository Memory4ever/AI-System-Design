# Daily Research — 2024-03-05

**规范：** V3
**窗口：** 2024-03-04 ～ 2024-03-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:16:29+08:00

## 1. 结论

这一天有两条值得落实为长期设计判断的证据。偏好标签的误差通道已校准时，rDPO 可以直接还原干净损失的期望，但会放大接近随机翻转时的不确定性；可解释性方面，AtP* 显示快速梯度归因既可能受 softmax 饱和误导，也会被直接与间接路径抵消，低分不是无因果作用的证据。两条分别补入 Ch34 与 Ch05，并已做实际写后独审。

其他可复用的判断包括：用冲突视频和单帧对照检验时间信息是否真的被用到；把放到存内的注意力算子、占用的 DRAM 路径和子批依赖一起排程；把模型已可调用、公布的基准设置与真正的服务 SLO 分开。本窗 **35 个候选家族**（30 个论文 v1 公开事件、3 项重要修订、1 个模型发布、1 个实现事件集合）已按要求审阅；两处 Books 整合，其他为已有覆盖或仅报告。论文结果是相应作者实验或模拟，未独立复现；历史代码事件只做静态核查。原 arXiv 榜 563 条是三组原始观测，不是候选数或全文审阅数。历史目录及精确日期缺口见 §5，不作无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与官方域 03-03 至 03-05 技术发布补检：Sora 技术原文标 02-15；近邻 03-05 公告不是本窗技术材料。 | 已检查 | 限可回指的官网研究和发布。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [News 模型归档](https://www.anthropic.com/news/models)；03-04 Claude 3 原公告、同日模型卡及上线方说明。 | 已检查 | 只确认所列版本、接口和测量条件，不推断未披露模型内部。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 5 页](https://deepmind.google/research/publications/page/5/) 的 02-29 至 03 月记录，03-04 AtP* 与 arXiv 为同家族；另检查 [Google Research 2024](https://research.google/pubs/?year=2024) 的 LLM、训练、系统主题及近邻博客。 | 已检查 | 年目录不替代论文首公开日期。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[历史 Blog 段](https://ai.meta.com/blog/?page=8) 和作者原文 IWM（与 arXiv 去重）；对窗口前后基础模型、多模态与训练定点查漏。 | 已检查 | 博客不是 FAIR 论文的完整目录。 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/page/8/) 从 Qwen1.5 到 Qwen1.5-MoE；后者原文 03-28，不挪本窗。 | 已检查 | 无具名缺口。 |
| SRC-DEEPSEEK | [Research & News](https://www.deepseek.com/en/news/)、[API 更新](https://api-docs.deepseek.com/updates/) 及 [DeepSeekMath 原项目](https://github.com/deepseek-ai/DeepSeek-Math) 限历史模型/训练方向查询；未发现可归 03-04 的新事件。 | 已检查 | 现行 News 不覆盖早期发布全量；以早期可追溯项目补查。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog) 和 [MoonshotAI](https://github.com/MoonshotAI) 对长上下文、模型与 Agent 限日期补检；可见历史早段晚于本窗。 | 已检查 | 不据现行目录判断所有早期非索引事件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不请求官方研究或等价替代入口。 | 受阻 | 用户明确恢复后才重开，见 §5。 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)、[官方版本记录](https://docs.z.ai/release-notes/new-released) 与 GLM-4、ChatGLM3 原发布近邻；未见当日新技术事实。 | 已检查 | 只覆盖可索引旧发布及原项目，不是现行目录全史。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[ByteDance Seed](https://github.com/ByteDance-Seed)；2024 年 English 论文页 token 0/20/40 实得 47/52，文章页 token 0/20 实得 2/31；中文接口对照见原始记录。 | 受阻 | 已返回条目无 03-04，不据缺失行宣布该日零命中。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)、[文心 4.0 原发布历史](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)；窗口内按模型、训练/推理技术补检。 | 已检查 | 现行技术站不代表早期目录全量。 |
| SRC-XIAOMI-MIMO | [MiMo 官方站](https://mimo.xiaomi.com/) 与 [MiMo-7B 原项目](https://github.com/XiaomiMiMo/MiMo)；首代技术报告和权重发布为 2025 年。 | 不适用 | 2024-03-04 没有该官方研究系列。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[原组织](https://github.com/MiniMax-AI) 限 abab、长上下文与多模态历史补检；所见近邻不落窗。 | 已检查 | 官方新站未形成完整的早期技术目录。 |
| SRC-ARXIV | [原 03-04 公告的完整回放](https://web.archive.org/web/20240304154733id_/https://arxiv.org/list/cs/new) 1–563，分段 308/41/214；12 类主题限定题摘与相关标题补检，另核具名版本信号。 | 已检查 | 按公告日期及可核验的首次正文归属；不宣称全学科召回。 |
| SRC-LLAMA-CPP | 由端侧停止和 ggml 执行语义变动触发。[主干提交窗口](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-03T16%3A00%3A00Z&until=2024-03-04T15%3A59%3A59Z)返回 20 条含两侧邻居；按 committer 时区严格归日，窗内 5 个 SHA，逐一核 patch。 | 已检查 | 只核持续公开主干事件，不用开发分支日期或邻日 PR 充数。 |
| SRC-OPENREVIEW | 只由 arXiv 2403.00729 触发：定点核 [HgZUcwFhjr 论坛](https://openreview.net/forum?id=HgZUcwFhjr)、[修订入口](https://openreview.net/revisions?id=HgZUcwFhjr) 和可打开的 PDF；未扫描整届或用户暂停项。 | 受阻 | PDF 身份可核，论坛/开放日期与版本历史未取得；见 §5。 |
| 表外：[AWS](https://aws.amazon.com/blogs/aws/anthropics-claude-3-sonnet-foundation-model-is-now-available-in-amazon-bedrock/) | 定点打开 03-04 Bedrock Sonnet 上线方说明；并入 Claude 3 家族，不另计候选。 | 已检查 | 不把可用地区/产品彼此等同。 |

[原件、主题检索、排除与停止范围](../_sources/daily-20240305/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Query-OPT](https://arxiv.org/html/2403.00067v1) | 2024-03-04 | 共享前缀合并请求虽少调用，却可能破坏逐问解析，合并的可用性不能只按 ROUGE 选。2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅会议问答提示合并对照，不新增 server batching 或约束解码机制。 |
| [Resonance RoPE](https://arxiv.org/html/2403.00071v1) | 2024-03-04 | 短周期 RoPE 也会在整数 token 位置出现训练未见相位；整数化周期和 PosGen 划清相位与任务外推。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留有限频率网格和历史 YaRN 对照，不作普通 RoPE 的默认引入。 |
| [FAC²E](https://arxiv.org/html/2403.00126v1) | 2024-03-04 | 将最终答对和可见的知识召回、应用两个读数分开，知识注入可以验证部分失分是否仍存在。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不把自述推理和参考注入归成为内部能力的可识别分解。 |
| [Flex Tape Can't Fix That](https://arxiv.org/html/2403.00180v1) | 2024-03-04 | 事实编辑的近邻保真不能替代分组行为和无关属性回归；Seesaw-CF 提供模型编辑后的有界反例。2 + 2 + 2 = 6 | 深入完成 | 仅报告：GPT-J 的局部回归补证，不引出普遍的编辑危害或安全门槛数值。 |
| [Ask Your Distribution Shift if Pre-Training is Right for You](https://arxiv.org/html/2403.00194v1) | 2024-03-04 | 初始化对训练支持外决定扩展方向，却不等于纠正支持内伪相关；两类 shift 分判是否先换数据。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留线性证据与视觉任务条件，不外推到所有 LLM 微调。 |
| [FTTN](https://arxiv.org/html/2403.00232v1) | 2024-03-04 | 同名矩阵乘加不保证相同的舍入/累加；逐特征数值探针揭示迁移误差在长累加中的放大。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 数值可复现性](../../../../books/part-05-inference-system/54-gpu-memory.md#数值可复现性也会占用-memory-budget)。 |
| [Never-Ending Embodied Robot Learning](https://arxiv.org/html/2403.00336v1) | 2024-03-04 | 增量操控技能不等于原技能保留；比较私有低秩适配、共享表示蒸馏和有限回放。2 + 1 + 2 = 5 | 标准完成 | 仅报告：RLBench 的局部共训/回放对照，不能提升为真实闭环。 |
| [Private Benchmarking](https://arxiv.org/html/2403.00393v1) | 2024-03-04 | 缓解训练污染需要重新安排测试集、模型与评测者的访问权限；双方私有时，对照 TEE 与多方计算的信任假设。2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 是信任与审计的架构设计，未交付本窗端到端系统和开销证据。 |
| [Provably Robust DPO](https://arxiv.org/html/2403.00409v1) | 2024-03-04 | 已知对称随机翻转通道时，与单纯降权不同，可用一正一负两方向 loss 恢复干净风险的期望。3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DPO` [Ch34 标签噪声的观测模型](../../../../books/part-04-training-system/34-dpo.md#标签噪声需要观测模型而不只是一个比例)。 |
| [HALC](https://arxiv.org/html/2403.00425v1) | 2024-03-04 | 整图视觉上下文对小对象仍可能不够；把局部 FoV 对照用于候选 token，再由图文匹配在序列层重排。2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 evaluator 与输入区域成本没有形成通用质量/时延验收。 |
| [Hierarchical Indexing for Retrieval-Augmented Opinion Summarization](https://arxiv.org/html/2403.00435v1) | 2024-03-04 | 评测不只看相似句命中；把层次前缀作为意见簇同时度量流行度和代表句可归因性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：评论意见提取的有界层级索引，不替代事实 RAG。 |
| [TempCompass](https://arxiv.org/html/2403.00476v1) | 2024-03-04 | 同静态内容、相冲突时间关系的对照能检出单帧捷径；还须核 caption scorer 漏判。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 Connector shortcut](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#connector-shortcut)。 |
| [Learning and Leveraging World Models in Visual Representation Learning](https://arxiv.org/html/2403.00504v1) | 2024-03-04 | 不必把所有增强学成不变量；条件式 latent 预测器保留光度变化，并成为可迁移下游组件。2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态图像变换分支，不能签发行动条件的环境动力学。 |
| [VisionLLaMA](https://arxiv.org/html/2403.00522v1) | 2024-03-04 | 将 1D 序列旋转换为二维分轴与分辨率协调，可改变跨尺寸读出而不是只扩大 token 预算。2 + 1 + 2 = 5 | 标准完成 | 仅报告：多项视觉任务受限配置证据，不证明 LLaMA 权重直接迁移或同一计算预算。 |
| [NeuPIMs](https://arxiv.org/html/2403.00579v1) | 2024-03-04 | 只下推 GEMV 仍会因 DRAM 的行缓冲和 NPU/PIM 前后依赖被串行化；以双行缓冲加子批交错打通并发执行。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保持模拟的硬件/调度分支；不把有限原型参数当作 HBM/在线生产替代。 |
| [Self-Consistent Decoding for More Factual Open Responses](https://arxiv.org/html/2403.00696v1) | 2024-03-04 | 最终答案投票难用于开放输出；句级采样、选择后提交后缀能换取局部事实性，但投票不校验共同错误。2 + 1 + 2 = 5 | 标准完成 | 仅报告：摘要事实性与句边界的局部实验，没有引入外部真值核验。 |
| [Dialect prejudice predicts AI decisions](https://arxiv.org/html/2403.00742v1) | 2024-03-04 | 显式群体描述更正面不代表语言变体代理 cue 下的判断已改善；matched-guise 改变安全/公平发布用例。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 人口与行为维度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#人口与行为维度改变时公平和偏好要重新定义)。 |
| [AtP*](https://arxiv.org/html/2403.00745v1) | 2024-03-04 | 快速梯度筛选会因饱和与路径抵消漏掉真实干预效果，修正与有界抽检把找候选与证实分开。3 + 2 + 2 = 7 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION` [Ch05 从内部读数到机制证据](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从内部读数到机制证据)。 |
| [Semantic-aware Permutation Training](https://arxiv.org/html/2403.00758v1) | 2024-03-04 | 对可逆事实只学单向字符串时反向召回弱；保语义单元的置换改变训练支持而不要求改自回归结构。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控关系与标注语义切分证据，不签任意关系推理。 |
| [Claude 3 Model Family](https://www.anthropic.com/news/claude-3-family) | 2024-03-04 | 一组多模态型号改变可用服务选项，同时要求把型号可用性、视觉和长文测量配置一起锁住。2 + 2 + 1 = 5 | 深入完成 | 仅报告：当日接口、模型卡和评估口径；未披露内部设计，不从发布档位推训练或推理机制。 |
| [llama.cpp：端侧停止、模板与 ggml 执行路径](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-03T16%3A00%3A00Z&until=2024-03-04T15%3A59%3A59Z) | 2024-03-04 | CLI 的字符串停止无法覆盖特殊 token 语义，模板名与隐式匹配也不同；ggml 批形状须通过真实算子分支。2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本绑定接口和静态 patch 边界，未核全后端行为。 |
| [Proc2Pddl](https://arxiv.org/html/2403.00092v1) | 2024-03-04 | 生成的规划表示即使能解析，前置条件和效果仍可能错；开放域小集单独验证两类失败。2 + 1 + 2 = 5 | 标准完成 | 仅报告：结果绑定专家 PDDL、特定输入和少样本。 |
| [EBBS](https://arxiv.org/html/2403.00144v1) | 2024-03-04 | 单一 pivot 会积累错误；候选从各路径局部探索再统一竞争，可换来质量与搜索预算的另一分支。2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测多语翻译与词表接口，不外推多模型开放解码。 |
| [SemMIM](https://arxiv.org/html/2403.00249v1) | 2024-03-04 | masked image reconstruction 的目标若只有纹理，恢复不等于语言对齐；用共享目标空间和文本条件改变监督。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测配对预训练证明局部分支，不认证文本已成为可靠视觉证据。 |
| [Semi-Instruct](https://arxiv.org/html/2403.00338v1) | 2024-03-04 | 模型生成指令和测试输入，原正确程序做执行判分；使合成数据的输入、预期值和待验代码拥有不同证据来源。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通代码 SFT 数据构造，不证明生成测试充分或隔离了污染。 |
| [Revisiting Disentanglement for Abstract Visual Reasoning](https://arxiv.org/html/2403.00352v1) | 2024-03-04 | 把坐标独立性与可读信息量分开测，给出坐标纠缠但仍能实现受测关系任务的反例。3 + 1 + 2 = 6 | 深入完成 | 仅报告：限定视觉生成因子与受测消费者，不引出一般表示因果律。 |
| [Invariant Test-Time Adaptation](https://arxiv.org/html/2403.00376v1) | 2024-03-04 | 错用背景不等于 encoder 缺信号；用前景/背景分离切片作测试时 prompt 更新，分验最差组及总体。2 + 1 + 2 = 5 | 标准完成 | 仅报告：mask 和分类分布内的诊断，不把图像局部化当因果认证。 |
| [LoMOE](https://arxiv.org/html/2403.00437v1) | 2024-03-04 | 多个局部修改不必串行作用整张图；分区域扩散，另用共享重建基线约束背景和位置。2 + 1 + 2 = 5 | 标准完成 | 仅报告：已给 mask 和扩散输入的局部编辑分支，不承诺硬保护。 |
| [RealCustom](https://arxiv.org/html/2403.00483v1) | 2024-03-04 | 定制主体与保住全文提示可冲突；沿去噪步用词相关空间掩码约束参考图影响，分别测身份和提示。2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限图文指标和主观图例，未证明任意主体或端到端实时。 |
| [Standardizing the Measurement of Text Diversity](https://arxiv.org/html/2403.00553v1) | 2024-03-04 | 近重复与词表多样性不是同一读数；比较压缩/词组与语义路径的统计冗余和时间成本。2 + 1 + 2 = 5 | 标准完成 | 仅报告：英文新闻摘要的代理指标，不能当多样性真值。 |
| [Rethinking cluster-conditioned diffusion models](https://arxiv.org/html/2403.00570v1) | 2024-03-04 | 分类聚类最优点不替生成条件选粒度；以条件使用率剔除部分坏粒度，比全跑生成训练便宜。2 + 2 + 2 = 6 | 标准完成 | 仅报告：几个小图像数据集及一类生成器的有限反证。 |
| [SR4G: Improving Explicit Spatial Relationships in Text-to-Image Generation](https://arxiv.org/html/2403.00587v1) | 2024-03-04 | 用图像派生带显式关系的 caption，新增关系监督并在对象不相交测试中区别记住对象和学到关系。2 + 1 + 2 = 5 | 标准完成 | 仅报告：自动关系/OOD 分割证据不足以外推任意空间场景。 |
| [SAIE Framework v2](https://arxiv.org/html/2311.08107v2) | 2024-03-04 | 重要修订：增加对伙伴意见及推理表达的分开人评，审查互动监督是否只使解释变长。原家族已在 2023 年公开，不重复评分 | 深入完成 | 仅报告：可见解释与模型能力不能互签。 |
| [GOAT-Bench v3](https://arxiv.org/html/2401.01523v3) | 2024-03-04 | 重要修订：新增多图 ICL 反退和 gold-label 与 label+rationale SFT 的受限对照；不重复评分 | 深入完成 | 仅报告：小范围内容安全分类对照，不签通用部署保护。 |
| [Direct Language Model Alignment from Online AI Feedback v2](https://arxiv.org/html/2402.04792v2) | 2024-03-04 | 重要修订：增加较弱偏好评者教更强生成策略的实际对照；不重复评分 | 深入完成 | 仅报告：特定教师/学生、一个自动 judge 条件，未升格为弱监督普遍理论。 |

## 4. 证据与知识整合

### [Query-OPT](https://arxiv.org/html/2403.00067v1)

v1 §3、§4.2、表 2–3 和 Limitations：对同一转录将多问打包，只有所测 GPT-4 在所有样本输出要求的 JSON；Mixtral-8x7B 也只有部分，几个小模型微调之后仍不稳定。ROUGE 使用把几个参考摘要拼接的整体分，不等逐问答案可路由；输出长度改变还会影响评分。真正选择点是少调用换输出契约和失败重试，未与服务端 prefix cache/约束解码作同成本比较。仅保会议任务下的反例。

### [Resonance RoPE](https://arxiv.org/html/2403.00071v1)

v1 §3.2、§4 Algo. 1 与 Theorem 1、§5–6 与 Limitations：先把 `2π/θ` 的波长取最近整数，再反算该频率，在训练/缩放设置里建立离散相位网格；训练窗口内已经包含一个完整周期的维度才可保证每个测试整数位置的此维旋转在训练相位网格中重现。这不是任意两位置唯一，也不覆盖长波长维、相关内容分布或多维联合外推。PosGen 固定生成规则的运算难度，2 层 Transformer 以 64→256、五 seed 分开检验依赖距离；单独 Resonance 的 recursive 子任务存在反例，叠加到 YaRN 在 LLaMA2 7B/13B 的有限长度、微调及 L-Eval/PPL 条件下仍有不同任务得失。Ch13 已讲频率、坐标与方案回归；整数周期留作历史的替代配方，不从零额外在线算术推出零适配费用或更强服务时延。

### [FAC²E](https://arxiv.org/html/2403.00126v1)

v1 §2.2、§3 表 4 和知识注入实验：将答题中生成的 recall/利用步骤按观察规约打分，再给入选困难项加入相关知识作为新条件。报告的最终分差大于部分 recall 读数的差，知晓知识不等同正确应用；注入的是另一路提示干预，不单独隔离训练起因。可见推理和输入题型、judge、标准答案会影响所测量，不能把三个指标称作模型真实内部阶段。

### [Flex Tape Can't Fix That](https://arxiv.org/html/2403.00180v1)

v1 §3–6：用 Seesaw-CF 单属性与跨属性切片，GPT-J 上并排看 FT、MEND、MEMIT，分别检验 phrase completion 概率/名次和较长生成的人审。编辑项可成功，未编辑的职业/语言/国籍读数仍会随受测人口而改变；FT 在某些 completion 上看似有效，但不总在长生成中执行编辑。分组归属、实体选择和模板有影响，长生成样本与人评限制使本实验不能证明模型编辑导致一般性的真实社会后果，或归因到某一内部电路。保留为发布时的有界回归反例。

### [Ask Your Distribution Shift if Pre-Training is Right for You](https://arxiv.org/html/2403.00194v1)

v1 §4 Theorem 4.1，§5 图 4–6、§6–7 与附录 D.5：在设定的逻辑回归与收敛条件下，训练数据 span 内由训练最优项决定，正交子空间仍保留初始化分量；不能把这个证明推广到非线性模型。ViT-B/32 从头训练轨迹对照 CLIP/AugReg 全量微调，同参考准确率看合成偏色/先验变化和支持外翻转/偏色；自然数据以估计密度比分桶，不等可证明的支持判定。作者然后用重权和数据干预处理伪相关；更换预训练并不免数据修正。无匹配证据支持 LLM 经验规律的数值阈值。

### [FTTN](https://arxiv.org/html/2403.00232v1)

v1 §§II–V/表 III 分离乘积/累加额外位、subnormal 与块 FMA 的支持，再通过卡内矩阵路径的构造例验证累积结果会分叉；V100/A100/MI250X 的测试输出与 MI100 和所测 H100 并不相同。在所测格式下某些卡保留或冲零 subnormal，H100 某些界只是有限测试的下界，不能把这张表推广到其他编译器、库、布局或同名所有 kernel。例子对应数值可移植性、非吞吐，非模型推理质量验收。[Zenodo artifact](https://zenodo.org/records/10673370) 是 02-19 测试包事件，[OSTI 元数据](https://www.osti.gov/api/v1/records/2348994) 的稿件出版字段与五月入库字段不同，不把日期字段当作三月前正文已公开的证据；此处仅计 arXiv v1 的完整测试解释、跨设备结果和矩阵反例，不把二月的 artifact 重计。现有 Ch54 已区分实际数值路径、累加和复现预算；未复现实卡。

### [Never-Ending Embodied Robot Learning](https://arxiv.org/html/2403.00336v1)

v1 §3.2–3.4、§4 表 1–5：随新技能增量拟合技能特定低秩模块，同时在有限记忆上对共享语义/表示作约束；在 CoppeliaSim/RLBench 的 Kitchen 和 Living Room，与逐次 FT 和经验回放比，按新旧任务、不同增量阶段和 buffer 大小分别报告。PerAct、GNFactor 共看到全部技能，作为联训上界不是等信息的增量对照。仿真、任务设计、缓冲量及技能路由均限制结论，没有真机、过去未见本体或故障接管验证。

### [Private Benchmarking](https://arxiv.org/html/2403.00393v1)

只用 03-04 v1，不回填后来 v2 的 TRUCE 实现。§3 先比较可信模型方/API、开放权重交数据方、可信独立第三方；双方都要保护资产时，TEE 让双方可信释放到同受保护执行环境，P2P 路线转为多方安全协议。§4 分开基准的额外审计方、授权样本和生成分数的绑定；隐私与审计不矛盾但有访问设计成本。§6 不提供该版本同模型同任务端到端性能，隐私条件也不是数据独立、污染永远不发生或完全安全，接触权限和输出反馈仍要明确。

### [Provably Robust DPO](https://arxiv.org/html/2403.00409v1)

v1 §3.1 Eq. 12 和 Lemma 3.2：原方向以 `1−ε` 权重，减去反方向的 `ε` 权重，再除 `1−2ε`，对独立对称翻转取期望正好恢复干净损失；不追溯某一对标签谁真谁假。§4 log-linear 的策略差距依赖比较策略的特征覆盖；样本协方差可逆时可去掉该界的额外弱项，不把摘要简式用于弱覆盖。§6 表 1–3：IMDb GPT2-large 的 0.4 人工噪声、RoBERTa sentiment scorer 下，DPO 家族用同为 1000 steps/batch 16；HH 的真实噪声未知，选择去偏强度，Llama-2-13B-chat 只是替代评者。采纳的是有明确噪声通道时的逆风险设计，而非默认启用或真实偏好认证，已插入 Ch34「标签噪声需要观测模型，而不只是一个比例」现有 likelihood 分支后。

### [HALC](https://arxiv.org/html/2403.00425v1)

v1 §4.1–4.4、§6.1–6.3、App. B：词法类别先触发视觉复查，零样本检测给区域起点，多尺度视野的 logits 对照产生候选，图文匹配模型与 beam 再作序列选择。英语词法选择≠幻觉检测真值，失败的外部检测也不能说明对象不存在。CHAIR、POPE、MME 和定性 LLaVA-Bench 的测量对象各异；额外区域检查、重跑视觉条件、beam 和 matcher 付费，不把无额外训练等同无推理成本。

### [Hierarchical Indexing for Retrieval-Augmented Opinion Summarization](https://arxiv.org/html/2403.00435v1)

v1 §4–6：同一评论句子的 residual VQ 离散路径去找共享前缀簇，encoder 的 contrastive positives 用词法候选再经 NLI 确认；推理以簇频度和证据句采样送入生成。对照自动 prevalence、specificity/attribution 和人读偏好，支持可解释地在概括度与具体度取舍；NLI 判定、量化聚类和语料主题均可能把少数意见压掉，提取证据也不认证候选簇在外部事实成立。该版本不证明索引规模、通用 QA 或规定服务延迟。

### [TempCompass](https://arxiv.org/html/2403.00476v1)

v1 §3.2–3.4、§4.1–4.4 表 2–4、§6：同画面元素的视频可用倒序或拼接改方向、顺序和速度等，再以邻近原片与单帧图像模型作反侧。所测 8 个 Video LLM、3 个 Image LLM 不由一张总分表签发真实时间理解；单帧模型在排除冲突视频后通常提分，放回后也不是所有任务都降到随机。规则先匹配、失败再问 ChatGPT，caption generation 由文字 judge 逆答选择题，约两成与人工不一致且会漏与正确选项无关的幻觉。Ch23「Connector shortcut」现已把同对验证、应变/应不变的答案关系及单帧和语言捷径分开。

### [Learning and Leveraging World Models in Visual Representation Learning](https://arxiv.org/html/2403.00504v1)

v1 §3–6 与 Appendix A–D：用 ViT-B/16 编码增强图，预测器根据已给定的光度变换及 mask 预测另一视图的 latent；在相同变换条件/错配条件上比较预测难度，容量不足会更容易把变化抹掉。保持 encoder 固定可单独调 predictor，下游对照包括 encoder/全量微调、线性和 attentive probing；不能用预测器可迁移解释所有任务归因，亦有需要更大 predictor 的代价。是 augmentation 作用下的静态表征，不是带时间、动作或环境反馈的可滚动状态。

### [VisionLLaMA](https://arxiv.org/html/2403.00522v1)

v1 §3.3、§4.1–4.4、§5.1–5.2：两个轴分开旋转，将两轴与不同空间网格的缩放分别设置。Twins-SVT 小模型同一模型从 224 到 448 的 1D RoPE 反例表明序列号同语义的隐含假设在跨尺寸时可失效；自动缩放 2D RoPE 支持所测分辨率迁移，不能推出任意长宽比、任意高分辨率或不需重训。生成、分类、分割与检测对照里还有不同 backbone、训练与解码，不把全部图像分数增量归于二维旋转。

### [NeuPIMs](https://arxiv.org/html/2403.00579v1)

v1 §5.1–5.3、§6.1–6.5、§8.1–8.2（图 10–13、表 2/4）：为 MEM 访问与 PIM GEMV 提供不同 bank row buffer；对同一个序列仍要等 QKV→attention→projection，交错的是不同子批，不跳过局部依赖。PIM channel 常由最长的 KV 路径主导，要对 channel 和子批同时配平，控制器仍负责冲突命令和时序。正文用 SCALE-Sim/DRAMsim3 周期模型，8 systolic arrays、每 array 4 channels；按 GPT3 变体、ShareGPT/Alpaca 长度分布和 64–512 batch 模拟稳定窗口，核 NPU-only、naive NPU+PIM、双 buffer 及调度消融，不是制造硬件。平均输入/输出 token 分别为 ShareGPT 80/296、Alpaca 12/56；不由吞吐推出实卡 latency/SLO，或证明额外 row buffer 面积功耗、prefill 不受影响和任意低并发同样获益。

### [Self-Consistent Decoding for More Factual Open Responses](https://arxiv.org/html/2403.00696v1)

v1 §3–5、表 1–3 与 Limitations：每个当前句先取五次 nucleus 候选，对同词复现度和简单语法条件评分，选中一句后再在该前缀续采样。CNN/DM 与 XSum 的 FRANK 子集有 NLI 和人核对照；ROUGE 代表摘要重叠而非独立事实验证，已有句子的错误会进入后续条件，且同模型多样本可重复相同虚构。开销不是重叠打分而是每句分支与任务/模型的停止策略；不报告现场时延或开放问答收益。

### [Dialect prejudice predicts AI decisions](https://arxiv.org/html/2403.00742v1)

v1 Approach、Studies 1–3、Methods 与对应图表：matched guise 比较同内容 AAE/标准美式英语和直接写群体称谓两种测量；分析条件词概率、hypothetical 选择和若干摘要，明确这不是实际雇佣或司法系统结果。对比 GPT-3 与 GPT-3.5 的人类反馈分析不能把版本间全部变化归因给 RLHF；观察是直接称谓的 stereotype 分数改善，而间接 cue 未得到同样缓解。Ch66 已给出沿人口、任务决策和代理线索分别做公平检验的测量思路，不从本文移植真实场景的自动判定。

### [AtP*](https://arxiv.org/html/2403.00745v1)

v1 §3.1–3.3、§4.1–4.3、§5.1：对会立即进入 softmax 的 Q/K 重算有限 patch 的权重差，继续用后续梯度近似；GradDrop 则对同一 clean forward 做分层 backward sweep，阻断一个层的 residual 贡献梯度，合成多个筛选信号。与真实 activation patch 阶段对照检查 cost of verified recall，而非只看 top 榜相似；真实干预和候选搜索成本仍不同。§3.2 以 subset 样本对未入榜节点估上界，有近似相加、样本与分布条件，多节点交互会破坏解释，不把随机子集结论当无漏检证书。Ch05 已在「从可读出到机制」的实际 patch 定义后补上两类梯度假阴性与保留 Unknown 的位置。

### [Semantic-aware Permutation Training](https://arxiv.org/html/2403.00758v1)

v1 §3 区分关系词逆向与名字顺序逆向；§4–5 由辅助模型分割不可拆的实体/短语，在输入排列中加入使旧前件可被自回归预测的顺序，另与原始及置换对照。合成亲缘问答的顺序控制能说明这一受限数据分布的失败，不证明更广知识图谱已由表达顺序完全解释；助理分割、数据增量和重训有成本，不签任意关系对称或真实事实无矛盾。

### [Claude 3 Model Family](https://www.anthropic.com/news/claude-3-family)

03-04 公告指 Opus 和 Sonnet 可用，Haiku 当日是宣布待上线；[同日 AWS 发布](https://aws.amazon.com/blogs/aws/anthropics-claude-3-sonnet-foundation-model-is-now-available-in-amazon-bedrock/)只证实 Sonnet 对应 Bedrock 产品可用范围。[模型卡原 PDF](https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf) §2.1/2.5–2.7、§5 表 1/3、§5.8：200K 起步是上下文接口，needle retrieval 是指定长度/位置/扰动的探针，不等通用长文推理；Table 1 不同模型条目可来自外部报告且 few-shot、CoT、投票等配置不齐。视觉端支持不自动证明任意图表准确；源方安全测量仅限版本和该协议。型号硬件、参数、内部精度、生成输出长度分布、并发、SLO 与完整 latency 口径未披露（Not Disclosed），不从营销速度语句推比较或架构。

### [llama.cpp：端侧停止、模板与 ggml 执行路径](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-03T16%3A00%3A00Z&until=2024-03-04T15%3A59%3A59Z)

03-04 主干 [5a51cc1](https://github.com/ggml-org/llama.cpp/commit/5a51cc1bb4592f0d71f9af89cd08b11a066ba447) 保留原文本 antiprompt 检查，新增允许解析 special token，并对只编码为一个 token 的停止词检查最后生成 token，能进入交互切换；不是任意多 token 的完整停止/取消合同。[4ffcdce](https://github.com/ggml-org/llama.cpp/commit/4ffcdce2ff877ebb683cd217ea38faf20faa5ffe) 给模板显式名字和原字符串分支并存，不能当通用模板解释器。[7d43c58](https://github.com/ggml-org/llama.cpp/commit/7d43c585dc174bb586775c22c15e5db9242b5b4b) 让 pad/upscale 的 CUDA 索引覆盖实际批维，并增加范围、timestep embedding 等算子，打开新形状但未证明全精度/后端。默认 seed 常量重命名和 sync marker 不另计贡献；未跑构建、跨后端数值、消息丢失/停止延迟和 SLO。

### [Proc2Pddl](https://arxiv.org/html/2403.00092v1)

v1 §3–5：将自然程序拆成 PDDL domain、problem 与 gold plan，验证生成动作和已知 plan 是否成立。27 个 wikiHow 程序拆 5/6/16，训练部分未用于所报 zero-shot；失败同时包括语法和 precondition/effect 不合。GPT-4 也不足一半成功，不能用小基准数值表示一般规划能力，更不能让计划文本等同执行。

### [EBBS](https://arxiv.org/html/2403.00144v1)

v1 §§3.1–3.3、4：三条直接/中间语言路径在各自 beam 认识不同候选，跨分支同步/投票来保留共同上层候选；再蒸馏回单模型。IWSLT、Europarl 使用目标语言和共享 tokenizer 条件、以 SacreBLEU 比直接/pivot/其他 ensemble 搜索；多重搜索和蒸馏付费，传统翻译的词面分不验证开放事实正确性。

### [SemMIM](https://arxiv.org/html/2403.00249v1)

v1 "Local Semantics Enhancing"、"Text-deeply-involved Cross-modal MIM" 与消融：EMA encoder 用多视图全局一致性形成软类别空间，patch 与 CLS 共享映射；文本同时影响 mask 选择、最后层视觉条件和 patch target，但目标 CLS 保留单独纯视觉分支，防止把词直接泄入视觉一致性目标。对照视觉语言下游和局部模块消融支持其范围，并增加两个目标计算分支；不推断真实视觉 grounding 或开集生成。

### [Semi-Instruct](https://arxiv.org/html/2403.00338v1)

v1 “Semi-Instruct Dataset” 与 “Single Type Data/Combined Data”、表 2：用原始参考程序产生测试预期输出，不交给模型同时猜输入和答案；执行筛选从 126k 原代码入口得到 40k 指令代码对，主要看 HumanEval 的 pass@k。排序、筛选、指令修整和训练数据规模均影响结果，测试数量不足无法认证程序等价。

### [Revisiting Disentanglement for Abstract Visual Reasoning](https://arxiv.org/html/2403.00352v1)

v1 §4.1–4.3、表 1/图 8 与 Appendix D：以相同大小的 DisVAE/BYOL 搜索空间和 WReN/Transformer 下游，较低 MED 的 BYOL 也能给出相当或更强的选优成绩。换 informativeness 估计和比较条件后，信息量比轴对齐指标与性能关系更紧；这是反例与秩相关，不是因果操纵或所有任务都不需要可解释因子。仅有受控基准，作者亦限定外推。

### [Invariant Test-Time Adaptation](https://arxiv.org/html/2403.00376v1)

v1 §2.2–2.5、§3 表 2 及 Appendix G：将前景保留和背景保留的两视图分作切片，视觉 prompt 更新以降低与背景捷径共同变化；和未调 CLIP、mask/其他测试时方案分别报 AVG、worst group 和 gap。某些切片（例如 PACS worst group）并非新方法最优，依赖 mask 和背景标签；不能由最差组改进归因为已发现真实因果特征。

### [LoMOE](https://arxiv.org/html/2403.00437v1)

v1 §§3.1–3.4、5.2–5.3：先对原图反演并记录重建 latent/attention，持有 mask 的多个局部 prompt 在共同坐标去噪并融合，逐步对齐 background latent 和结构 attention。多对象对照分别检查 prompt 命中、原图结构和未改背景，原 prompt 相似并非始终更高；mask 提供方式、多个区域分支与反演成本仍在，不能当一遍去噪或逐像素保持。

### [RealCustom](https://arxiv.org/html/2403.00483v1)

v1 §§3.2–3.3、4 表 1/3：在不改变文本分支条件的情况下，用该分支的真实类名词交叉注意力取得空间范围，按每个去噪步在带参考图像分支约束视觉条件读入和对输出的影响；这样无需用新词替换普通语言控制，但范围仍由模型估计，不是硬像素保护。训练 Stable Diffusion 派生模型，披露 16 A100 和 50 步 DDIM；SAM segment 后的 CLIP-I/DINO 与全图 CLIP-T/ImageReward 各自只是代理，且依评估分割。本日志不以标题“实时”推生产时延。

### [Standardizing the Measurement of Text Diversity](https://arxiv.org/html/2403.00553v1)

v1 §3–5：在六个模型对 CNN/DM 与 XSum 的英语输出上，将长 n-gram 自复现、压缩、词面相似与 BERTScore 的相关性及运行成本拆开。压缩可作为较便宜探针，却会受长度、格式和实现影响；低相关性提示可补读数，不证明已测尽创造性、正确性或其他语言。

### [Rethinking cluster-conditioned diffusion models](https://arxiv.org/html/2403.00570v1)

v1 §3–4（表 1、图 2–4）：DINO 特征接 k-means/TEMI，C-EDM 读取离散 cluster；对照无条件、ground-truth 条件和变动 granularity。CIFAR10/100、FFHQ-64 的 FID/FDD 选择与已有分类簇并不一致；高使用率只帮助排掉过大的 cluster 数，不指明唯一最优。条件构造和额外训练成本在，作者的 ImageNet 大规模节省是估算。

### [SR4G: Improving Explicit Spatial Relationships in Text-to-Image Generation](https://arxiv.org/html/2403.00587v1)

v1 §§3–5、§7：按现有图像的检测和几何规则合成关系 caption，在普通 split 之外设 COCO 类别 45/5/30 不相交切分，普通 split 则允许 triplet 重复。两者各报对象生成与 VISOR/条件 VISOR；先验频次仍影响后者，因此 holdout 只排掉微调阶段记忆同一对象词，不排预训练见过。这个对照决定能否把有限 Stable Diffusion 改善叫跨微调对象语境迁移，而不代表任意空间语言、3D 或检测器漏检下无偏。

### [SAIE Framework v2](https://arxiv.org/html/2311.08107v2)

与 [v1](https://arxiv.org/html/2311.08107v1) 的同窗替换核对：本次真实增量是 §§4–5、Appendix C/D 对伙伴意见类型、恰当性和 learner 可见解释的独立测量，非首次提出按初始答案正确性选择支持或挑战意见。Flan-T5 Large/XL 和固定 GPT-3.5 partner 的参数更新与联动推理试验各自计费；分辨好解释不证明中间推理真的这么执行，也不证明可少用自然监督。

### [GOAT-Bench v3](https://arxiv.org/html/2401.01523v3)

与 [v2](https://arxiv.org/html/2401.01523v2) 比较只审新增 §4.4/4.6、表 4/5：多图 LLaVA-1.5 在该内容分类任务加 in-context 例并不普遍增益；比较使用 gold 分类标签的 SFT 与加上由已知标签产生的解释目标，新增解释监督也不是任意类目均好。gold 条件生成解释不等自发现因果或正确性的证据；这里不采实际生产审核或新危害能力的广泛主张。

### [Direct Language Model Alignment from Online AI Feedback v2](https://arxiv.org/html/2402.04792v2)

与 [v1](https://arxiv.org/html/2402.04792v1) 比只审新增 §4.7 图 7：在线成对标注者 PaLM 2-XS 比生成策略 PaLM 2-S 小，但仍在这一 helpfulness 对照中帮助策略，作者报告不及 PaLM 2-L 教师。评估用 Gemini Pro 对照 SFT/离线 DPO；标注者做判别与生成任务要求不同，采样/教师调用/分类预算另计，不支持人类偏好的完全替代或任何弱教师都有效。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **本窗隔离：** `SRC-TENCENT-HUNYUAN` [官方 Research](https://hunyuan.tencent.com/research) 和不可分割等价入口按用户暂停，不进入证据。仅当用户明确恢复时，按本日重开具名原件；用户暂停的指定 OpenReview 项及等价来源亦不主动恢复，未用作本窗结论。
- **本窗隔离：** `SRC-BYTEDANCE-SEED` 历史年筛英文论文共 52 条元数据、仅返回 47 条，英语技术文章共 31 条、仅返回 2 条；中文入口复看不能补齐，且目录 PublishDate 可与原作者首公开不同。[原始记录](../_sources/daily-20240305/DISCOVERY.md#seed-历史目录)保留 token 与终点。只采用实际返回及作者正文，未返回范围不作零命中或 Books 正证。取得含标题、发布日期、链接的全量旧索引或可核差额原件时只重开该源及受影响判断。
- **本窗隔离：** [RelatiViT](https://arxiv.org/html/2403.00729v1) 的 03-04 arXiv 公告、[ICLR PDF](https://openreview.net/pdf?id=HgZUcwFhjr) 和题名身份可核；[作者项目](https://sites.google.com/view/spatial-relation) 引用了 2023 的会议条目，会议正文可能更早公开。论坛与版本 API 为挑战页，不能确认首次公开或该次改稿是否实质。只在取得可核公开日期的原始 OpenReview note/revision 或有日期的历史官方发布快照后恢复此条，不计候选或 Books，不移日期。

窗外线索（不阻塞）：llama.cpp [#5625 随机投机采样](https://github.com/ggml-org/llama.cpp/commit/6d341ab6c53cd51f2921d986d0090cc8b049b39a) 与 [#5796 embedding](https://github.com/ggml-org/llama.cpp/commit/29ae62d2ae163e2b68aa0ad3bf2ab4636de0c957) 主干事件折为北京时间 03-05，留给真实归属的报告；这里不提前采用。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对 14 个每日来源的有界检查、具名触发、原榜与停止位置。对照全部 35 个候选家族：33 个 arXiv ID 分属首版区或重要修订区；Claude 3 及 llama.cpp 的时间和证据另按官方公开／合并事件确认。比对每项准入、证据段和处置，抽检了领域应用、代码修复微调、模拟控制、局部生成改进和应复核的版本信号；修正了仅有任务改进的两项准入，RelatiViT 的更早公开信号不强行分到本窗。重读 AtP* §3.1 的假阴性机制、rDPO v1 Lemma 3.2 与书稿两处前后正文，独立写后通过；目录和日期隔离不当作通过的正面证据。V3 结构校验通过，未复现论文或项目实验。
