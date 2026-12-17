# Daily Research — 2023-08-04

**规范：** V3
**窗口：** 2023-08-03 ～ 2023-08-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:00:58+08:00

## 1. 结论

本日表内 14 个家族。原 11 项沿用分批独立复核；Qwen-7B-Chat 的当日 ModelScope 固定树和 Soft MoE 的 Ch21 写后回执复用。新增 DiffusePast、SALTTS 与文本来源检测三项窄证据，分别限制回放分布、监督路径及分类器标签不对称，均经独立复核。缺失原档和首公开证据按 §5 隔离，不宣称无遗漏。

重取两份完整 arXiv 原始榜，具名核得 7 个 **08-05 既有候选**的 arXiv v1 公告落在北京时间 08-03；这是对原日报标签的定点证据冲突，不是迁移授权。这 7 项不在此重列，其他榜项及修订不继承此日期结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)按 pubDate 转北京日，进入 08-03 窗的条目为零，近邻为 08-01 workshop 与 08-15 GPT-4 moderation；[ChatGPT 日志 08-03 段](https://help.openai.com/en/articles/6825453-chatgpt-release-notes#:~:text=August%203%2C%202023)另有产品分阶段更新，未披露模型/系统机制 | 已检查 | 限官方 RSS 与日志公开切片 |
| SRC-ANTHROPIC | [News](https://www.anthropic.com/news?subjects=alignment)近邻 07-26/08-09；[Alignment 月份档](https://alignment.anthropic.com/)八月近项为 08-08 influence functions，Instant 1.2 不在本窗 | 受阻 | 已核可见栏目，完整同期 Research 日档欠缺 |
| SRC-GOOGLE-AI | [Research Blog 8 月末页](https://research.google/blog/2023/08/?page=2)有 08-03 医学应用综述而无独立通用机制；[DeepMind 目录](https://deepmind.google/research/publications/page/5/)中的 Soft MoE 会议日期不替代 arXiv v1 | 受阻 | 新闻切片可查，历史论文日档未恢复 |
| SRC-META-AI | [AudioCraft](https://about.fb.com/news/2023/08/audiocraft-generative-ai-for-music-and-audio/)是 08-02 新闻；[08-03 ZestGuide 索引](https://ai.meta.com/research/publications/zero-shot-spatial-layout-conditioning-for-text-to-image-diffusion-models/)与 [6 月 arXiv v1](https://arxiv.org/abs/2306.13754v1)同机制，不重列 | 已检查 | 限出版目录第 25 页与具名工件；没有从 tag 时间推出额外公开 |
| SRC-QWEN | [当日固定发布](https://github.com/QwenLM/Qwen/blob/71ad2822e0e434cc71aef88e6f76bef8672d06e9/README.md)、HF 基座历史树及 [ModelScope Chat v1.0.0](https://modelscope.cn/models/Qwen/Qwen-7B-Chat/files?revision=v1.0.0) | 已检查 | 已见初代 Chat 配置与权重指针，不涉及权重字节或两平台一致性 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)未见同期档；[Coder 制品](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)创建于 10 月，非本窗 | 受阻 | 需要同期带日期的研究档或具名原件 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见末尾 2024-05-29，[组织仓](https://github.com/MoonshotAI)有更早创建的站点项目，但无本窗发布证明 | 受阻 | 缺同期可日期化原件，不以创建时间或现代列表为 0 |
| SRC-TENCENT-HUNYUAN | 按授权保持暂停，不访问 | 受阻 | 只在得到明确授权后恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当前目录和 [ChatGLM2 更新](https://github.com/zai-org/ChatGLM2-6B#更新信息)核近邻，32K 为 07-31 | 受阻 | 日志不是同期机构日档，定日期仓库接口受限 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)经独立重查 US 前端时间接口，2023 实取 11/11，无下一页，06-13/08-28 夹住本窗；博客类型返回空 | 受阻 | 已查论文切片；博客目录仍缺同期可读原件，不由空接口认定无发布。BuboGPT 的早期作者 demo 不在本窗 |
| SRC-BAIDU-ERNIE | [当前技术博客](https://ernie.baidu.com/blog/zh/)为现代目录；[08 月平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年8月)08-02 LoRA 后接 08-08，窗内无条目 | 受阻 | 研究档未恢复，分支 API 受限，平台日志不代替研究覆盖 |
| SRC-XIAOMI-MIMO | [MiMo-7B 作者仓](https://github.com/XiaomiMiMo/MiMo)版本线始于 2025 | 不适用 | 仅指清单所列的 MiMo |
| SRC-MINIMAX | [技术 Blog](https://www.minimax.io/blog)及 [公司历史披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf)只给宽历史边界，无 08-03 技术说明 | 受阻 | 缺同期可日期化原件 |
| SRC-ARXIV | 08-02/03 对应两个宽榜分别 516/409 条；08-03 宽榜三段作主题补检和具名核查，见[定点续查](../_sources/daily-20230804/DISCOVERY.md#定点续查结论) | 受阻 | 精确分类分榜及个别早稿/修订差额未恢复，不据宽榜保证全覆盖 |
| SRC-LLAMA-CPP | 按需核 [#2483](https://github.com/ggml-org/llama.cpp/pull/2483)最终补丁和 [master-468ea24](https://github.com/ggml-org/llama.cpp/releases/tag/master-468ea24)发布，与前一 CUDA 尾块修订分开 | 已检查 | 只核该具名修订，PR 基准不代替发布工件端到端运行 |
| SRC-OPENREVIEW | 定点读 #77 的[TMLR 匿名稿](https://openreview.net/notes/edits/attachment?id=6Yb76EN2Vl&name=pdf)、论坛及公开 API，并与 [TMLR 目录](https://jmlr.org/tmlr/papers/)对照 | 受阻 | 仅可见到月份和可读正文，未证首次公众可读日；保留定点，不扩大为会议扫描 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen-7B / Qwen-7B-Chat 同次权重分发](https://github.com/QwenLM/Qwen/blob/71ad2822e0e434cc71aef88e6f76bef8672d06e9/README.md#news) | 2023-08-03 | 从访问托管结果变为可分别取得基座和对话制品，但使用条件与可执行加载仍要按资产核对；1 + 2 + 1 = 4 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY`，[Ch59 可执行组成](../../../../books/part-06-ai-infrastructure/59-model-registry.md#模型-artifact-的身份必须覆盖可执行架构而不只覆盖权重)及[许可证据](../../../../books/part-06-ai-infrastructure/59-model-registry.md#producer-provenance-与-consumer-compatibility-evidence-不能由一张-model-card-混代) |
| [From Sparse to Soft Mixtures of Experts v1](https://arxiv.org/html/2308.00951v1) | 2023-08-03 | 用定额 slot 接收序列 token 的软组合，再将专家输出还原到 token；用跨 token 混合换掉离散容量争用，新增因果与混合代价；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MOE`，[Ch21 Dispatch 与 Aggregation](../../../../books/part-02-model/21-moe.md#dispatch-与-aggregation-是两种不同责任)末两段，自“还有一种选择”起 |
| [Flows: Building Blocks of Reasoning and Collaborating AI v1](https://arxiv.org/html/2308.01285v1) | 2023-08-03 | 将工具和子流程封装为通过消息交互的独立状态单元，便于分别替换实验组件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：本项提供竞赛代码流程的对照，不提供可归因于封装的运行时增量 |
| [Contrast-augmented Diffusion Model with Fine-grained Sequence Alignment for Markup-to-Image Generation v1](https://arxiv.org/html/2308.01147v1) | 2023-08-03 | 把同批负样本显式引入扩散训练目标；损失权重过大反而退步，不能把负样本一概当免费改进；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据限精确符号渲染，目标增量不改变 Ch24 当前的去噪和生成分工 |
| [Evaluating Instruction-Tuned Large Language Models on Code Comprehension and Generation v1](https://arxiv.org/html/2308.01240v1) | 2023-08-03 | 同为 one-shot 时，BM25 优势随任务和固定/随机基线而变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限同任务训练示例与 v1 模型集合，不改变 Ch66/Ch76 的通用检索评估机制 |
| [LameR v2](https://arxiv.org/html/2304.14233v2) | 2023-08-03 | 重要修订：在既有词法检索与扩写管线中新增检索器瓶颈、多轮反退和两段费用证据，不重复评分 | 深入完成 | 仅报告：局部质量和检索开销不足以更新 Ch76 的端到端选型 |
| [DDM v3](https://arxiv.org/html/2306.13720v3#S3.E12) | 2023-08-03 | 重要修订：修正反向过渡式的噪声预测项符号，与既有算法对齐，不重复评分 | 深入完成 | 仅报告：局部公式勘误，不改变 Ch24 的采样机制 |
| [SEED-Bench v2](https://arxiv.org/html/2307.16125v2) | 2023-08-03 | 重要修订：把一项分数从属性识别更正为位置定位，不重复评分 | 深入完成 | 仅报告：更正原稿子指标归属，不更改 Ch66 评估设计 |
| [DomainStudio v2](https://arxiv.org/html/2306.14153v2#A11) | 2023-08-03 | 重要修订：在既有域适配目标上实作联合与分阶段的主体个性化分支，不重复评分 | 深入完成 | 仅报告：附录样例不足以认定任一分支优势或改变 Ch24 机制 |
| [Thinking Fast and Slow v2](https://arxiv.org/pdf/2212.05206v2) | 2023-08-03 | 重要修订：在既有认知反射任务上新增同一 ChatGPT 模型的短答条件，拆开书面解释与正确率，不重复评分 | 深入完成 | 仅报告：是输出干预，不能识别内部推理；`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 已区分可见轨迹、干预与原生计算](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [llama.cpp CUDA 非 K-quant 修订 #2483](https://github.com/ggml-org/llama.cpp/releases/tag/master-468ea24) | 2023-08-03 | 重要修订：改变每线程整数乘加工作量，把 Q5 位域拼装移到共享内存载入阶段；按 prefill / decode 分账，不重复评分 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从候选-kernel-到带条件的成本模型)已有 shape、packing、实际路径成本边界，局部 PR 数据不改变通用选型 |
| [DiffusePast v1](https://arxiv.org/html/2308.01127v1) | 2023-08-03 | 将旧类生成回放的图像分布与 mask 对齐分开，给单一生成方案反退的对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限分割的旧/新标签条件，不把回放等同隐私或普适防遗忘 |
| [SALTTS v1](https://arxiv.org/pdf/2308.01018v1) | 2023-08-03 | 区分 SSL 语音表征只作辅助标签与串入合成主路的反向结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结目标与受限样本的结构比较，不改 Ch23 通用表示或 Ch24 生成机制 |
| [Fighting Fire with Fire v1](https://arxiv.org/abs/2308.01284v1) | 2023-08-03 | 区分人工文本、机器文本和不确定结果，对称性不能由单侧分数推出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：早期新闻域检测与错判约束，不作单文定责或检测建议 |

## 4. 证据与知识整合

### [Qwen-7B / Qwen-7B-Chat 同次权重分发](https://github.com/QwenLM/Qwen/blob/71ad2822e0e434cc71aef88e6f76bef8672d06e9/README.md#news)

当日 README 与 [technical memo](https://github.com/QwenLM/Qwen/blob/71ad2822e0e434cc71aef88e6f76bef8672d06e9/tech_memo.md)明确区分预训练基座与对齐 Chat，提供两个分发入口及不同使用路径。基座当日的 [HF config](https://huggingface.co/Qwen/Qwen-7B/blob/580a1830b4337b6b7a4736b0809900600982449a/config.json)已声明自定义 CausalLM 类；README 的 Chat 路径使用同类自定义加载，但调用 `chat`、接收会话历史，不等于基座的续写调用。固定 [LICENSE §§3–5](https://github.com/QwenLM/Qwen/blob/71ad2822e0e434cc71aef88e6f76bef8672d06e9/LICENSE)对两种制品规定分发义务、特定商业规模授权及用途限制。这里描述历史工件与文本，不作法律结论。

发布使第三方可以分别选择待适配基座和会话制品；不能因此共用加载身份、兼容性评估或使用授权。Ch59 已明确要求将权重、配置、tokenizer/template、可执行组成及许可绑定到冻结版本，无需再加入通用机制。[同日作者说明](https://github.com/QwenLM/Qwen/issues/8#issuecomment-1663740868)收窄并移除了泛化 tokenizer 安全措辞；不能将格式处理当实际安全保证。未下载权重或执行模型，不校验两平台二进制等价、质量或部署性能。首发 memo 的训练长度与 README 的推理长度不是一个指标；不把后续 arXiv 技术报告、后续量化或评测数字回填首发。

[ModelScope Chat v1.0.0](https://modelscope.cn/models/Qwen/Qwen-7B-Chat/files?revision=v1.0.0)的 tag 时间为 08-03 05:58:20Z，指向同日 05:49:21Z 的提交；读到 `qwen-chat` pipeline、ChatML 生成配置、`seq_length=2048` 和权重 LFS 指针。它补的是初代 Chat 可执行资产身份，不是实测上下文、推理效果或公开时刻。确版对象和检查边界见[来源记录](../_sources/daily-20230804/DISCOVERY.md#qwen-7b-发布工件)。

### [From Sparse to Soft Mixtures of Experts v1](https://arxiv.org/html/2308.00951v1)

§2.1/算法 1 中，同一个 token×slot 打分矩阵沿 token 轴归一得到每槽的输入混合，沿 slot 轴归一得到各 token 对槽输出的组合。每个 expert 处理定额 slots；减少的是离散丢 token 与动态分配问题，不是让任意长的序列绕过混合成本。§2.3 的计算量含 `O(mnpd + npk)`（`m` token、`n` expert、`p` slot/expert、`d` 隐宽、`k` 每槽 expert 代价）；固定总槽在 token 数量同阶时仍有二次混合。§2.5 明示跨 token 混合会触碰 AR 因果性，更多专家仍需存放参数。

§3.3 对照 ViT、Token Choice 和 Expert Choice，训练步数与 batch 固定，按模型族选取 FLOPs/时间前沿；图 6 比较 ViT-S/16 的固定总槽/缓冲容量及训练步耗时，表 3 在 ViT-S/14、256 experts、300k 步下消融 learned dispatch/combine，二者不能混成一套配置。结论限于作者的 JFT-4B/ViT 及所测分类协议，不当作线上负载、AR decode、通信或驻留的性能证明，无复现。

主会话写前核准后，在 `MODEL-MOE` [Ch21 Dispatch 与 Aggregation](../../../../books/part-02-model/21-moe.md#dispatch-与-aggregation-是两种不同责任)末尾增加两段：从“还有一种选择”到“离散路由仍有明确用途”。本日作者未写书，独立写后核对磁盘实文、确版 §2.1/图 2/§2.3/§2.5、图 6 和表 3；前文在固定专家选择下改变组合，新增内容切换专家计算单位，后文仍独立讨论检索路由。书中 source-family 标记只在 Ch21 此处命中；该写后仅覆盖这两段、引用与相邻论点，不签其他 Ch21 改动、运行事实或整日报。

### [Flows: Building Blocks of Reasoning and Collaborating AI v1](https://arxiv.org/html/2308.01285v1)

§2.1–2.2 按 atomic/composite 区分工具封装和递归编排，分离局部状态与跨单元消息。§4–5 的 AI 单元使用 GPT-4，Debug 在运行时看示例测试，最终 pass@1 取站点判分；按题目发布时间代理训练暴露，报告 bootstrap 区间，不能当已识别训练集。表 1 的 Code 与 Plan-Code 同用 GPT-4，但后者多规划步骤；切分后的点估计有升也有降，作者不宣称规划增益显著。Oracle 直接使用赛后题解，给的是优质外部计划下的对照，不是同等自动化预算，也不是真人在线协作测量。pass@1 限制最终提交数，不等于对齐中间调用数或 token 开销。

该稿把 actor 式消息组件用到 LLM 系统，并给出对照实验，但收益随流程及反馈变化，没有隔离消息封装本身的效果，也没有测持久恢复或副作用幂等。[Ch81 Deterministic Spine](../../../../books/part-07-agent/81-workflow.md#deterministic-spineagentic-nodes)已有控制层与模型节点的职责分离；部分外部计划收益可作历史实验案例，不支持更新当前执行机制。保留仅报告，未跑作者软件。

### [Contrast-augmented Diffusion Model with Fine-grained Sequence Alignment for Markup-to-Image Generation v1](https://arxiv.org/html/2308.01147v1)

§3.3 把正样本增强的联合项和同批负样本项引入训练，负项以权重扣减其近似证据上界；§4.4 表 2 分开检查 sequence alignment、负样本增强和 context-aware attention，§4.5 表 3 在两个渲染域扫权重，过大反退。这个干预属于估计器的训练条件，不是在采样步加入负样本，也不证明任何数据上的原 ELBO 一定更紧。对照使用作者的 Math/Molecules 等受限符号渲染切片；不外推通用图文质量、训练资源或端到端速度。不改变 Ch24 的生成过程与条件编码分工，本日只保留训练对照，未复现。

### [Evaluating Instruction-Tuned Large Language Models on Code Comprehension and Generation v1](https://arxiv.org/html/2308.01240v1)

§III-D、§IV-B3 表 VI/VIII 比较训练集内挑一个示例：固定、随机与 BM25 相似度选例。按表 VIII 而不沿用作者较强的正文概括，断言生成对固定和随机基线均显著；代码摘要只对随机显著（`p=.0053`），对固定未达阈值（`p=.5661`）。缺陷及 clone 分类未达其显著性口径；某些分类模型输出退化，F1 单元格不可用，不能算零。one-shot 固定的是示例数，不是 token 长度或检索/推理成本；不混报任务指标，也不推广到所有代码任务、文档 RAG 或生产预算。不改变 Ch66/Ch76 当前机制。

### [LameR v2](https://arxiv.org/html/2304.14233v2)

Replacement #343。[v1](https://arxiv.org/html/2304.14233v1)已具备候选辅助的答案扩写，不重报。v2 §3 与 §5.2–5.4 新增定位检索器瓶颈的对照：DL19 单候选可能不如无候选，Table 4 第二轮低于默认单轮，Oracle 给的是有真实相关文档时的对照。图 5 的 QPS 和索引大小只统计检索路径，两次搜索合计仍不含 §5.3 单列的生成费用。候选质量、检索器与总预算须一起测；不采“扩写越多越好”或端到端加速，不另改 Ch76。

### [DDM v3](https://arxiv.org/html/2306.13720v3#S3.E12)

Replacement #365。比较 [v2 式 (12)](https://arxiv.org/html/2306.13720v2#S3.E12)和 v3 同式，正文反向过渡均值的噪声项改为减号，与已有式 (10) 及算法 2 对齐；附录 §B.2.2 中另一条同编号的式子在 v2 已改，不算本窗增量。采该版本的局部符号纠错，不把文字公式的变化当实现或基准变化；Ch24 不依赖本稿该公式。

### [SEED-Bench v2](https://arxiv.org/html/2307.16125v2)

Replacement #392。[v1 §4.3](https://arxiv.org/html/2307.16125v1#S4.SS3)把 VideoChat 的 39.98% 写为属性识别；v2 §4.3 与图 5 更正为实例定位，表 2 的类型 3/4 也改为属性/定位（属性 34.85%）。独立复核比较作者仓 [07-28](https://huggingface.co/datasets/AILab-CVC/SEED-Bench/blob/1a1e0edcecd1a702d4174090833c80f92ae36efa/SEED-Bench.json)与 [08-02](https://huggingface.co/datasets/AILab-CVC/SEED-Bench/blob/8a0beb74cb0ed9d51791a055a89d9679e001d6bc/SEED-Bench.json)两版，19,242 条题目内容相同，变的是顶层名称映射。类型 3/4 仍各 4,649/978 条，v2 §3.3 仍将 4,649 写作定位。只采用具名标签纠错，不能把冲突说成新版全消除、重新评分，或推出图像与视频联合训练无退化。

### [DomainStudio v2](https://arxiv.org/html/2306.14153v2#A11)

Replacement #366。[v1](https://arxiv.org/html/2306.14153v1)已有少样本域适配；v2 Appendix K 新增同时适配主体与域的一阶段方案，以及先按主体训练再按域适配的两阶段方案。图 27–28 是流程和生成样例，不是对齐训练预算的比较。v2 附录 G/H 仍有训练成本与 FID，不把个别表在 HTML 未出现解释为撤回或跑得更快。保留训练分工差额，不据所展示样例更改 Ch24。

### [Thinking Fast and Slow v2](https://arxiv.org/pdf/2212.05206v2)

Replacement #297 已在 [08-03 01:46:10Z 回放](https://web.archive.org/web/20230803014610id_/https://arxiv.org/list/cs/new#item297)显示；[v2 提交](https://arxiv.org/abs/2212.05206v2)为 08-02 09:24:23Z，按同期常规公告最早为北京 08-03 08:00，回放上界同一北京日。[v1](https://arxiv.org/pdf/2212.05206v1#page=5)已有选择题、诱导反思及正确示例干预，不能以 v2 再报同一结果。[v2 Methods](https://arxiv.org/pdf/2212.05206v2#page=4)从旧人类成绩扩展到同题独立人类对照：500 名受试者中剔除 45 名自报用外部资源者，余 455 人，每人随机做 4 题，不是参与 Study 2 或给模型答案评分。Study 2、图 1 另对 ChatGPT-3.5/4 各自在同组 CRT 题上改为要求直接短答：可见解释从 97%/84% 降至样本中 0%，ChatGPT-3.5 正确率差未显著，ChatGPT-4 从 95% 退至 88%。这能提醒评价同时记输出协议和正确率；不表示内部没有推演，也不把跨模型表现归因于 RLHF 或拟人化的两个认知系统。

### [llama.cpp CUDA 非 K-quant 修订 #2483](https://github.com/ggml-org/llama.cpp/releases/tag/master-468ea24)

同项目家族的新事件，不是 [前一天 #2480 尾块修复](../03/README.md#llamacpp-cuda-输出尺寸修订-2480)的重复。相对于父修订， [确版补丁](https://github.com/ggml-org/llama.cpp/commit/468ea24fb4633a0d681f7ac84089566c1c6190cb.patch)对非 K-quant 增加每线程处理的整数数目；Q5 的低位和高位在装入 shared tile 时先拼成可供 Q8 点积路径消费的布局，不改变磁盘 Q5 权重格式。PR 讨论在前一北京日已公开，主线合并与发布分别是北京 08-03 00:04:04、00:43:15。

[PR 作者对照](https://github.com/ggml-org/llama.cpp/pull/2483)中，RTX 3090 的 7B Q5_1 prompt processing 为 1062→1580 t/s，同配置标签下的 tg128 为 107.79→107.66 t/s；未披露 prompt 长度、batch 及重复和方差，不称 pp512，也不由近乎持平的 tg128 认定回归。这是 PR 与 master 的作者数据，不是复跑发布二进制或隔离两项改动。讨论还报告下游 KoboldCPP 上的 K-quant 显存异常，上游作者未复现；不作因果归属或零显存回归保证，不外推其余量化组或端到端时延。

### [DiffusePast v1](https://arxiv.org/html/2308.01127v1)

§§3.3–3.4 将结构引导/分布对齐的旧类回放与新数据中旧类像素的伪标注分账。表 3 同一 DeepLab-V3/ResNet-101 协议，结构回放的 VOC 15-5 mIoU 72.92，较朴素 SD 72.72 略高，但在 ADE20K 50-50 为 35.56 对 35.57；分布对齐至 35.82。不把局部胜出当显著性；Fig.3 给小量朴素合成回放反退，§5 明列预生成/存储费。只采“生成回放必须同时验标签对应、旧新分项与数据分布”，不等原始数据无需访问或保证隐私。

### [SALTTS v1](https://arxiv.org/pdf/2308.01018v1)

§3 和 Fig.1 将预测 SSL 表征只当并行辅助损失，或再串入 mel decoder 上游；教师 SSL 和 FastSpeech2 帧率不同，须在训练对齐。相同 LJSpeech/HiFi-GAN 下，表 1 HuBERT 并行/串行 MOS 3.95/3.58，对基线 3.65；基线 MCD 更低，三者不是各指标同向。§4 同训练轮数的作者叙述为约 3 天对 4.5 天，不是等算力协议。保留架构路径而非作者对梯度退化的猜想，不宣称人工显著性、服务延迟或其它声学域普适。

### [Fighting Fire with Fire v1](https://arxiv.org/abs/2308.01284v1)

[确版 TeX](https://arxiv.org/src/2308.01284v1)的实验设置固定温度 0，将输出映射成人写、机器生成、不明确三类。TuringBench 中 2023 年 6 月 GPT-3.5 对人类新闻的表现不能代表其对 19 个生成器的检出能力；同节 GPT-4 只用测试集前 500，而 GPT-3.5 用约 2,000，不能据汇总比较宣布模型排名。只保留分生成器/类别和不确定项计量的结论，不反推可指认某文本的作者，不采用生成或规避检测的操作。

## 5. 缺口与下一步

- [三项新增、两条范围排除与来源停止点](../_sources/daily-20230804/DISCOVERY.md#视觉语言具名续查)已经独立复核；Seed 论文同时完成独立重取。以下只保留发生实质证据变化时可定点重开的外部限制。
- **具体首公开缺口：** [Compositional Questions](https://arxiv.org/abs/2308.00946v1)的 arXiv v1 已限在北京 08-03，但同贡献的 [TMLR 匿名稿](https://openreview.net/notes/edits/attachment?id=6Yb76EN2Vl&name=pdf)可能更早公开。取论坛对公众的可见权限生效时刻或可验证的同期公开存档，区分投稿与公开；在此之前不列候选、不开 Books。只恢复本家族，不重跑邻日。
- **本窗终态保留项：** 取得 08-03 同期分类原榜、cs.CV 当日分页、同期邮件或 §2 缺失机构原档后只重开对应切片。上述未恢复部分及具名早稿日期缺口不用于正面证据、不进入 Books、不支撑无遗漏断言。
- **既有日期冲突，不搬移：** 7 项 v1 的证据及原字段见[定点复算](../_sources/daily-20230804/DISCOVERY.md#具名-v1-公告日)。08-05 仍按用户指定锁定；不得把其旧日期作为本窗覆盖证明，亦不得本日重复入候选。对于作者早稿或重要修订，逐事件另核，不随 v1 日期自动改判。
- **授权限制：** 混元保持暂停，只有明确授权才恢复，不作来源覆盖证明。

## 6. 复核

单项进度（不代替整日语义复核）：主会话已独立核 Qwen 确版 News、Soft MoE 的公告归属、确版机制及视觉证据与 Ch21 写前位置；Ch21 写后复核由未写书的本日作者完成，实际范围见 §4。整日独立复核待办，未签署通过。V3 结构校验通过，不代替上述语义判断。

独立增量复核（Archimedes，非本日作者）：六项修订均保留，不重复评分；回读本窗三栏、相邻版本及 #2483 正式制品，修正 SEED-Bench 标签残余冲突、Thinking Fast/Slow 的人类对照和 #2483 未披露的运行条件。另核 #244、LMEye、Google 医疗多模态博客和 OpenAI 产品日志作为范围排除样本。只签该范围，不替代整日。

独立首发证据续核（Archimedes）：核 Qwen、Flows、Markup-to-Image Diffusion、代码评测的日期、原件与 Books 决定；Qwen 主线 46 条两页读完，#23 只是同发布的评测脚本。代码评测按表 VIII 收窄，“大权重反退”仅相对较优设置而不一定低于零权重。已核此四项和上一批六个修订；Soft MoE 沿用先前回执，来源覆盖仍不签。

复核者：Codex 主线程（非日报作者；复用 Archimedes 的旧项独立回执）

结论：通过

新增三条回对精确 v1、DataCite 登记原字段和相邻公告截止：区间同落北京时间 08-03。DiffusePast §4.3 的 Table 3/4 和 Fig.3 不支持 SDR 单路在 ADE20K 稳定改善；SALTTS v1 Table 1 在同 FastSpeech2/LJSpeech 对照中感知评分与 MCD 不同向，串联不等于辅助监督；文本检测 v1 可复取原 TeX，确认三类、19 个生成器与约 2,000/500 非等量比较，不授单文来源判断。三个现有章节的更一般机制及分层评价已就位，不增写窄任务分数。Soft MoE 的已落 Ch21 正文及写后按原回执复用。

另查 08-03 原榜 409 到末页，New、Cross、Replacement 三栏日期一致，主题筛选未把宽榜变成全文队列；复用 39 个视觉及 8 个语言辅助 ID 的已核范围。分层排除样本覆盖两份 arXiv 范围外题摘、Meta 的同家族再刊、OpenAI 产品日志、Google 医疗应用和已有勘误／重要修订样本；只签相应范围。Seed 2023 论文实取 11/11；缺同期目录、暂停源和 TMLR 的早稿公众可见时间均不提供正面证据，不因缺件迁移任何原候选、不推全站无遗漏。V3 校验只确认结构。
