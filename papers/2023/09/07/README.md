# Daily Research — 2023-09-07

**规范：** V3
**窗口：** 2023-09-06 ～ 2023-09-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T17:07:09+08:00

## 1. 结论

劳动节后的 CS 公告可复核，19 个家族完成独立验收。低位 Softmax 的偏移与 QuantEase 的离线搜索分别处理；衔接 RAG、ICL、数据预处理与训练的局部取舍。DynaQuant 只计 v2 的新增恢复证据，ControlNet 和 CausalLM 只计可证确版差额。无 Books 写入，不更改既有日期。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,470 个 pubDate；本窗仅 DevDay 预告，无同期技术发布正文  | 已检查 | 限公开 RSS；预告/办公室新闻非机制 |
| SRC-ANTHROPIC | [09-04 Research](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)最新标日为 08-08；[后补 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)的 08-23／09-07 已按 BJT 切窗，无本窗条目 | 已检查 | 仅对两份可读历史栏目负责 |
| SRC-GOOGLE-AI | [09-06 TSMixer 博客](https://research.google/blog/tsmixer-an-all-mlp-architecture-for-time-series-forecasting/)回对 [3 月 v1](https://arxiv.org/abs/2303.06053v1)，核心时间／特征混合早已公开，博客后记是 09-12；只作本窗同族回指。 | 受阻 | 博客不是同期 Publications 全目录，历史论文刊目的日级粒度未恢复 |
| SRC-META-AI | [FAIR 出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，标日序列涵盖 09-12 至 09-03；目录有 09-06 标日条目，待区分论文首公开与当前索引归档日期 | 已检查 | 目录日期不是论文首次公开；仅作限域定位 |
| SRC-QWEN | Qwen 主支无当窗提交；[Qwen-VL 精确窗](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z)按 BJT 裁得五条，[MMBench 补丁](https://github.com/QwenLM/Qwen-VL/commit/b5539648bcfc88b3adb468f908cb219184a1f6fb.patch)实含评测、转换与导出。 | 已检查 | 工件能定位作者计分入口，不是新模型、新指标或独立复现；限具名主支。 |
| SRC-DEEPSEEK | [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)检索到较晚的发布材料，不能回填当期官网 | 受阻 | 需同期官方公开档或具名正文 |
| SRC-MOONSHOT | [默认 master 精确窗](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z)有效 `currentOid=4501715…`，本窗提交分组空且无续页；另查现行 [Kimi Blog](https://platform.kimi.com/blog)作为来源边界 | 受阻 | 缺 2023 年同期站点发布档；有效分支空不证明没有部署 |
| SRC-TENCENT-HUNYUAN | 依授权暂停 | 受阻 | 不访问、不计零命中 |
| SRC-ZAI | [ChatGLM2 主分支](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-04&until=2023-09-12)：09-04 与 09-11 有记录；本窗没有提交 | 受阻 | 项目主线不能代机构 Research |
| SRC-BYTEDANCE-SEED | [现行 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)英文切片 11/11 、无续页；09-09 AudioLDM 2 与其他日期条目不是本窗论文公告 | 受阻 | type 2 技术博客接口空，不推同期博客无发布 |
| SRC-BAIDU-ERNIE | [默认 release/v1.5 精确窗](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-05T16%3A00%3A00Z&until=2023-09-06T16%3A00%3A00Z)有效 `currentOid=c5d8c03…`，本窗提交分组空且无续页；[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)未恢复本窗记录 | 受阻 | 后来的开源工程不能代同期机构研究档 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发版仓](https://github.com/XiaomiMiMo/MiMo)所指 2025 开始的系列 | 不适用 | 不外推此前小米研究 |
| SRC-MINIMAX | [官方 Research](https://www.minimax.io/blog)可打开但可见返回为现代条目 | 受阻 | 待同期作者正文或官方快照 |
| SRC-ARXIV | [同期 CS 原榜](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new) 实解压，三栏均标 Wed, 6 Sep 23：New 741、Cross 120、Replacement 481，共 1,342 个不同 ID。按量化/训练状态、数据/RAG 与 ICL、生成条件/评价定点筛，核 #826 主类和七条已知修订；保留原 601 个 DataCite 登记的辅助覆盖 | 已检查 | [实际主题与版本停点](../_sources/daily-20230907/DISCOVERY.md#原榜定点续筛与修订)；不是整榜逐篇判决。不把 1,342 个身份当成审阅队列 |
| SRC-LLAMA-CPP | 主线 [旧格式转换 #3023](https://github.com/ggml-org/llama.cpp/pull/3023) 和 [零块补正](https://github.com/ggml-org/llama.cpp/commit/178b1850ebd21b349cebbee887950e435c5aa2d3) | 已检查 | 按主线变更，不声称存在两个独立发布 |
| 表外：[Falcon 180B](https://www.tii.ae/news/technology-innovation-institute-introduces-worlds-most-powerful-open-llm-falcon-180b) | 作者公告标 09-06；[合作方发布原提交](https://github.com/huggingface/blog/commit/38ceab537dff0f1287b9afffe239138f17e39419) 12:34:01Z | 已检查 | 规模扩展与榜单不证明新的架构机制；尤其需保留不授托管的版本条款 |
| 表外：[Baichuan 2](https://huggingface.co/api/models/baichuan-inc/Baichuan2-7B-Base/commits/main) | 7B Base 仓最早返回提交 09-06 05:26:59Z；[初始官方 README](https://github.com/baichuan-inc/Baichuan2/blob/d796a6504afb76ba047e6181d9397838a70464ee/README.md) 当日已有权重与报告链接 | 已检查 | 仅记录具名工件；链接不能证明当日 CDN 报告已可读，不从后版倒填 NormHead 机制 |

详见[当日本窗来源与日期停点](../_sources/daily-20230907/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [eDKM](https://arxiv.org/abs/2309.00964v1) | 2023-09-06 | 把可微聚类反传要保存的大张量跨设备换出并去重/切分，缓解训练时压缩的内存门槛；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DISTRIBUTED-TRAINING` Ch36 训练状态分块与搬运按实际关键路径计，推理 kernel 不由此改写 |
| [VGDiffZero](https://arxiv.org/abs/2309.01141v1) | 2023-09-06 | 用冻结文生图模型评分候选区域并结合全局与局部上下文，改变模型的判别用途；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；冻结生成器的候选评分受提案覆盖和重复求值限制 |
| [LoGoPrompt](https://arxiv.org/abs/2309.01155v1) | 2023-09-06 | 将合成的类名图作为视觉提示，分类按候选提示匹配而非先知道类别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；合成视觉提示不能替实际观察，也不改变开放类验收 |
| [Transformer 的弱上下文敏感语言外推](https://arxiv.org/abs/2309.00857v1) | 2023-09-06 | 分开测同分布与更长串，说明会处理见过的依赖形态不等于长度外推优于 LSTM；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8 从局部成功到外推](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#从局部成功到更长组合还需要外推检验) |
| [Taken out of context](https://arxiv.org/abs/2309.00667v1) | 2023-09-06 | 把跨训练描述到测试行为的迁移拆成可测代理能力，不把代理量当部署情境感知；2 + 2 + 2 = 6 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；代理任务的阳性或阴性都不足以签部署风险 |
| [llama.cpp 量化与制品兼容](https://github.com/ggml-org/llama.cpp/pull/3023) | 2023-09-06 | 隔离格式识别、转换资格与输入块语义：旧布局按版本显式读取，Q6_K 退化分支保持块进度；1 + 2 + 2 = 5 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 低比特表示与 Kernel](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)；各制品与消费者须验，不外推运行结果 |
| [ModelScope-Agent v1 评测差额](https://arxiv.org/html/2309.00986v1#S4) | 2023-09-06 | 把工具身份、参数键值与结果答复分项，局部参数正确不能代签执行；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 轨迹证据顺序](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#trajectory-judge-必须区分叙述动作与完成证据)按动作、结果、环境和目标分账，不另写该局部半分口径。 |
| [Benchmarking LLMs in RAG（RGB）v1](https://arxiv.org/abs/2309.01431v1) | 2023-09-06 | 分别测有噪声、无可用证据、跨文档整合与事实冲突；拒答的可观测分母不能由普通命中率代替；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76 补证、澄清、拒答](../../../../books/part-07-agent/76-rag.md#继续补证澄清与拒答不能共用一个判断)；本协议不设生产拒答阈值。 |
| [Softmax Bias Correction v1](https://arxiv.org/abs/2309.01729v1) | 2023-09-06 | 校正低位 Softmax 输出的系统性概率质量缺口，用量化偏移吸收校准项，而不是逐 query 重新归一化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch49 粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)已有量化人口与执行分责；留局部校准反侧，不授 kernel 即插即用。 |
| [Are Emergent Abilities in LLMs just In-Context Learning? v1](https://arxiv.org/abs/2309.01809v1) | 2023-09-06 | 对照示例、指令适配和评分口径，暴露少样本跨尺度曲线不等于同任务的裸模型能力跃迁；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE`，[Ch8 涌现预警的证据边界](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#涌现可以预警但预警器不是能力证明)；不采用能力不存在或风险下降的外推。 |
| [Data-Juicer v1](https://arxiv.org/abs/2309.02033v1) | 2023-09-06 | 在可交换的处理段内共享文本中间状态、融合算子并把较贵过滤延后；2 + 2 + 2 = 6 | 标准完成 | 仅报告：[Ch27 数据流水提交](../../../../books/part-04-training-system/27-data.md#data-contract-要延伸到整次-pipeline-commit)要求输入、执行语义和实际产物可复核；四个流水切片不授任意重排。 |
| [QuantEase v1](https://arxiv.org/abs/2309.01885v1) | 2023-09-06 | 层内按校准输出误差循环重选离散坐标，另以稀疏预算共同选择高精度权重位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM`，[Ch49 离线权重重建](../../../../books/part-05-inference-system/49-tensorrt-llm.md#离线权重重建是量化的一条条件分支)已区分校准搜索、格式与运行代价。 |
| [ControlNet v2](https://arxiv.org/abs/2302.05543v2) | 2023-09-06 | 重要修订：新增画质与条件保真分量尺和局部对照；不重复评分。 | 深入完成 | 仅报告：[Ch24 条件影响的控制](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从修改范围走向条件影响的控制)已有分项验收；不重报零初始化与冻结基座。 |
| [DynaQuant v2](https://arxiv.org/abs/2306.11800v2) | 2023-09-06 | 重要修订：新增模拟恢复基线与恢复次数敏感性，和旧版压缩迁移分开；不重复评分。 | 深入完成 | 仅报告：[Ch38 Checkpoint 与 Failure](../../../../books/part-04-training-system/38-pipeline-parallel.md#checkpoint-与-failure)的一致恢复不由误差测量代签。 |
| [CausalLM is not optimal for in-context learning v2](https://arxiv.org/abs/2308.06912v2) | 2023-09-06 | 重要修订：分开层共享与正则、示例量与记忆区间，另增多模态掩码对照；不重复评分。 | 深入完成 | 仅报告：[Ch22 位置与可见性](../../../../books/part-02-model/22-long-context.md#位置索引一致性需要保持内容与可见性不变)不从特定少样本对照推导开放 decoder 的任意双向掩码。 |
| [DAS v1](https://arxiv.org/pdf/2309.01479v1) | 2023-09-06 | 在下游适配期用验证奖励选定可由适配器旁路的层，以任务子网而非可训练参数量决定实际执行深度；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；所证是 METER/ViLT 的任务级裁剪取舍，不是通用逐请求路由。 |
| [Gated RNNs discover attention v1](https://arxiv.org/html/2309.01775v1) | 2023-09-06 | 用输入门、线性递归累加和输出门构造无 softmax 的单头自注意力，并分开验证函数等价与学得同一构造；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION`，[Ch14 递归写入与线性读出](../../../../books/part-02-model/14-self-attention.md#从固定写入规则到目标导出的递归更新)已覆盖外积状态与读出；保留构造和玩具反侧，不改正文。 |
| [LoopTune v1](https://arxiv.org/pdf/2309.01825v1) | 2023-09-06 | 学习跨负载复用的循环调度策略，由既有后端生成并实测 CPU 内核；将离线学习、每形状调优和生成代码性能分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM`，[Ch49 候选等价与执行选择](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先证明候选等价再选择执行方式)；仅固定形状 CPU 张量收缩，不替 GPU 选型。 |
| [TensorBank v1](https://arxiv.org/pdf/2309.02094v1) | 2023-09-06 | 以块统计将训练数据谓词下推到对象范围读取，再把子张量交给 Dataset 消费者；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；客户端传输实测不闭合实际过滤收益、GPU 供料或训练吞吐。 |

## 4. 证据与知识整合

本节为作者侧确版证据或旧工件的有限回读，不是独立校准或日级验收。

### [eDKM](https://arxiv.org/abs/2309.00964v1)

[v1 §§2–3、Tables 2–3](https://arxiv.org/pdf/2309.00964v1#page=2)：保存反传状态时按存储身份避免重复跨设备拷贝，重复聚类行可用索引表示，跨设备分片在 backward 再回收重建。130 倍是单个 attention 层的 3-bit 前后向消融，完整设置约慢 1.7 倍；不要把该数转成整个 decoder stack、端侧显存或推理速度。全模型对照是 LLaMA-7B、Alpaca 两轮、BF16、8×A100-80GB，embedding 另 8-bit；不同 PTQ/QAT 管线质量与训练费用未全配平。长期采用限训练状态的容量—通信交换，不把它作执行核选型证据。

### [VGDiffZero](https://arxiv.org/abs/2309.01141v1)

[v1 §§2–3、Tables 1–3](https://arxiv.org/html/2309.01141v1#S2)：固定 Faster R-CNN 提案、Stable Diffusion 与文本编码器；分别消费裁切区域和把框外像素遮掉但保留框在全图坐标的区域，用条件去噪误差给提案排序，从而没有在目标集训练独立定位头。优胜仍受候选召回、采样步／区域评估成本和表达长短影响；RefCOCOg 中核心短语为 34.32、全文反降为 33.53；同一 COCO 家族三基准、IoU 阈值与换 SD 版本的分数不认证任意图文定位或实时性。

### [LoGoPrompt](https://arxiv.org/abs/2309.01155v1)

[v1 §§3–4、Tables 1–4](https://arxiv.org/html/2309.01155v1#S3)：候选类名字样转成视觉提示，先据原图取得 top-5 类，再比较原图与对应字样条件的分数；文本 prompting 仍有可训部分，“不学习视觉提示像素”不等于无训练。base-to-new 使用基类少样本训练文本侧，测试可见候选标签；不同骨干和跨域设置另列。提示太大会遮挡或主导观察的反退成立，不能用该做法证明真实图像因果语义或独立于类别枚举的开集保障。

### [Transformer 的弱上下文敏感语言外推](https://arxiv.org/abs/2309.00857v1)

[v1 §§4–6、Tables 2–5、Limitations](https://arxiv.org/html/2309.00857v1#S4)：用受控语法分别测域内、较长串及更换位置编码；Palindrome/Copy 等域内优势不保留到较长串，部分协议去位置编码却改善外推，两边不是统一优劣。模型规模、任务与长串有限；注意力与表征含计数样式不等内部因果操作被验证，不作自然语言或任意长度不可学证明。沿用 Ch8 的分布外分项判断。

### [Taken out of context](https://arxiv.org/abs/2309.00667v1)

[v1 §3.1 与 §4.1](https://arxiv.org/html/2309.00667v1#S4.SS1)只取无危险操作的评价边界：单任务与多来源信息组合分开比较，结果受额外训练样本、任务提示和评估设定影响。实验建在少量人工任务／数据上的适配，不等原始预训人口、真实部署自我识别或实际风险。不得用代理阳性宣布具备实际能力，亦不得以代理阴性宣布安全；不采用 §3.3 或规避流程。日期只按原榜 #17，不用跨日的理论下界。

### [llama.cpp 量化与制品兼容](https://github.com/ggml-org/llama.cpp/pull/3023)

[#3023 固定补丁](https://github.com/ggml-org/llama.cpp/commit/ea2c85d5d2a93d39d0172222917f3195f0e456ff.patch)区分旧 GGML/GGMF/GGJT 的对齐、词表分数和 ftype；只允许具体可转换的组合。[178b185](https://github.com/ggml-org/llama.cpp/commit/178b1850ebd21b349cebbee887950e435c5aa2d3.patch)使零超块短路仍推进输入游标，是前日 #3010 的重要修订，不重复计该零块家族首发。静态代码不等旧权重逐 token 等价或数据回归已跑。

### [ModelScope-Agent v1 评测差额](https://arxiv.org/html/2309.00986v1#S4)

New #146。窗前 [08-07 确版 README](https://github.com/modelscope/ms-agent/blob/b373750e6d0075f10be151c919a832c3ddc7929e/README.md)已有工具接入、检索、注册及一般评测描述，不重复报框架。v1 §4 分开 Action EM、Argument F1 和答复 ROUGE-L；附录 B 的 360 个测试对话中，798 个 API 请求与 1261 个文字参照分列，不能将片段数当对话数。参数同键错值给部分信用，只为区分字段与取值错误，不保参数合法、调用有权或副作用安全。表 3 将二示例 ChatGPT 与已 SFT 的其他基座比较，中文占比、任务与预算共变，且没有独立分列 unseen API 的结果；不把排序归因于单个框架或训练机制。Arena 描述人评方法，不能用来替换独立执行成效。

### [Benchmarking LLMs in RAG（RGB）v1](https://arxiv.org/abs/2309.01431v1)

New #350。[v1 数据构造、评测定义、表 1/3/5](https://arxiv.org/pdf/2309.01431v1#page=4)固定给生成器的检索文档人口，再分别测噪声、无证据和多文档整合，不把它们合成线上 RAG 的检索召回。无证据时同一英文 ChatGPT 结果的固定语句匹配为 24.67%，ChatGPT 裁判口径为 45.00%；后者不是独立人工真值。多文档整合即使无噪，所测六模型的最高准确率在英/中分别只有 60%/67%，不同题集不能和表 1 的数字配成单变量增益。事实冲突只作防御验收轴，不采用生成流程，也不建立真实环境的安全阈值。

### [Softmax Bias Correction v1](https://arxiv.org/abs/2309.01729v1)

New #456。[v1 §§2.3–4、式 (4)–(5)、表 2–3](https://arxiv.org/pdf/2309.01729v1#page=3)观察小概率集体向零舍入后总和系统偏小，用校准集估计按 tensor 或 head 的常数偏移，并在支持相应仿射反量化的路径并入 offset。它修的是期望误差，不保证每行和为 1，分布、序长、扩散时刻或 kernel 格式变化需重验。OPT-125M 的 Wiki-40B 英文 FP32-SM8 困惑度 34.98→30.19，仍高于 FP32 的 27.73；SD1.5 U-Net 输出 SQNR 3.17→6.05，不能把 SQNR 直接当生成画质或端侧时延。校准、额外粒度元数据和实际 kernel 均须计费。

### [Are Emergent Abilities in LLMs just In-Context Learning? v1](https://arxiv.org/abs/2309.01809v1)

New #487。[v1 §§3.2–3.4、4.2–4.4，图 3–4、表 6](https://arxiv.org/pdf/2309.01809v1#page=13)对照未指令适配的闭式零样本与带示例设置，同时区分精确匹配和以 BERTScore 映射候选答案。带示例且已适配的曲线不能直接归因于裸模型规模；表 6 仍留有未被小模型预测到的任务及带星号的待辨例，不是所有任务都无跃迁。任务选择、模型族、适配与评分协议限定外部效度，模型版本之间也不只差参数量。不据此断言无推理、无危险能力或可以放宽防御验收。

### [Data-Juicer v1](https://arxiv.org/abs/2309.02033v1)

New #588。[v1 §7/图 6、§8.2.2–8.2.3/图 9–10](https://arxiv.org/pdf/2309.02033v1#page=10)把分词、分行等中间态限定在同样本的可融合段，共享计算后释放；只有可交换的过滤才可先跑廉价项，减少昂贵项的输入。图 9 的融合时长对照给出 17/169 MB 及 21 GB、4/50 进程切片；图 10 的单机原生路径反而快于 Ray/Beam，不能把多机缩时当同资源净速。训练分数还受配方变化影响，不是调度手法的因果证据；改变样本、状态或依赖的算子需另做输出等价回归。只记确版论文，不以 09-15 PyPI 工件回填 09-06。

### [QuantEase v1](https://arxiv.org/abs/2309.01885v1)

Cross #826，主类 stat.ML，09-07 DOI 登记晚于已见原榜。[v1 §§3–5、表 1–4、附录 A 表 A.5](https://arxiv.org/pdf/2309.01885v1#page=11)在固定离散网格往返重选坐标，无需 Hessian 的分解；离群分支交替更新低位近似和受稀疏预算限制的高精度残差，可改变离群位置。C4 128×2048 校准、均不分组、单张 32 GB V100 的表 1 中，OPT-6.7B W3 的 WikiText2 困惑度 GPTQ 15.16、QuantEase 12.95，OPT-13B 则 GPTQ 11.90、QuantEase 12.41；A.5 的 OPT-13B 离线搜索达 33.8 小时。高精度例外需计值、索引和实际消费者；不拿 OOM 比较当性能倍率，不把基础位宽当部署有效位宽或 GPU 提速。

### [ControlNet v2](https://arxiv.org/abs/2302.05543v2)

Replacement #1017；[2 月 v1](https://arxiv.org/abs/2302.05543v1)已有冻结基座、零卷积与定性消融。[v2 §4.3/表 1–3](https://arxiv.org/pdf/2302.05543v2#page=7)才把画质偏好和条件保真量化分开：20 张未见草图、12 位评价者，作者报每轴 100 个排序，不能自行相乘为独立样本；表 1 的 ControlNet-lite 3.93/4.09 对完整 4.22/4.28 是排名量尺。ADE20K 的条件保真另用 OneFormer 重建分割图，受该识别器上限影响；无条件 SD 的 FID 更低不证明更服从条件。新证据支持分项验收，不证明等训练预算、样本级无损或各种控制都独立可组合。

### [DynaQuant v2](https://arxiv.org/abs/2306.11800v2)

Replacement #1159；[v1 §9.2/表 6](https://arxiv.org/pdf/2306.11800v1#page=11)已有 Pythia 压缩迁移结果及 Alpaca 交叉熵反侧，不重计；BERT 正文和表型号冲突也不是 v2 变化。[v2 §9.1/表 3、图 10b](https://arxiv.org/pdf/2306.11800v2#page=10)新增 QD+ 恢复对照及恢复次数扫描；在作者 ResNet-152 模拟故障设置中，恢复 5 次的相对误差为 0.16%，20 次为 1.1%。这是指定恢复频率与压缩配置下的误差反侧，不是轨迹等价，也不证明 optimizer、训练步数及状态的事务一致性。Ch38 已管正确恢复，只保确版证据。

### [CausalLM is not optimal for in-context learning v2](https://arxiv.org/abs/2308.06912v2)

Replacement #1220；[08-16 日报的 v1](../../08/16/README.md)已核线性构造和原 PaLM 2 少样本对照。[v2 附录 D.2–D.5、图 6、表 3–4](https://arxiv.org/pdf/2308.06912v2#page=14)将层共享与 L2 条件单列；小数据下两种掩码都可记住训练集而不泛化。PaLI-X 55B 的 COCO Karpathy 切片将少样本文本放在 encoder，prefix 相对 causal 的 4/8-shot CIDEr 是 106.7/107.5 对 102.3/104.9；改变 decoder 掩码或示例放置是另一比较。该配置另做 20k 步 4-shot episodic WebLI 适配；不把固定目标/数据下的有限增益推广为通用掩码、无额外训练或推理时加速。

### [DAS v1](https://arxiv.org/pdf/2309.01479v1)

New #370。§§4.1–4.2、Alg. 1 和 §5 表 1–2／图 3：训练期抽取多个候选子网，以验证损失转换的奖励更新层级冗余分数，按任务选定层并以轻量适配器走旁路；不是部署时针对每个输入重选。METER 表 2 同跳四层，Global 的 VQA／NLVR2 为 75.13／81.34，Fusion 为 74.80／80.11，但后者报告的 FLOPs 减量更大；ViLT 跳一层平均 72.09，低于零跳的 73.20。适配训练、候选验证及保留层和旁路均有成本；报告的是这些工作点的质量与算量，不由较少可训练参数推出墙钟或多任务部署收益。

### [Gated RNNs discover attention v1](https://arxiv.org/html/2309.01775v1)

New #468。§2.1–2.3／图 1：输入乘法门生成 key/value 外积，单位衰减的线性记忆累加，输出乘法门用当前 query 读出；是文中未用 softmax 的单头线性式，朴素构造需 `d²` 个记忆单元及 `d` 个 query 单元，不是对任意门控 RNN 的断言。§3 图 2–3 的 teacher–student 拟合在可控维度观察到近似构造；§4 图 4 的线性回归测试中，最不接近该注意力构造的 GRU 反而最好。函数可实现、优化找到的内部解和任务结果分开验，不把有限状态叫作无损历史，也不当作标准 softmax 或真实长上下文的替换证明。

### [LoopTune v1](https://arxiv.org/pdf/2309.01825v1)

New #495。§§III–IV 以循环及张量依赖图编码当前调度，策略选交换、切分等动作，LoopNest 负责目标 CPU 代码生成；§VI-B–D、图 8–11 以同后端比较传统搜索，再比较不同编译器／调参器。作者报告该策略约 1 秒生成、相对原 LoopNest 约 3.2×，传统搜索给 60 秒，且生成代码平均仍比 NumPy/MKL 慢约 3%。策略训练的一个记录是 1,000 轮约 17.5 小时，不包含在每形状调优时间。只采用固定形状 CPU 张量收缩的搜索预算取舍，非同总预算、动态形状或通用推理加速。

### [TensorBank v1](https://arxiv.org/pdf/2309.02094v1)

New #615。§III 用 Zarr 分块和分层统计索引（HSI）先解析查询、排除不需读取的块，再按块地址用范围读交 Dataset 及后续变换。§IV 图 7–10 的实际测试是随机索引、每块 8 MB 返回客户端：GPFS 的 50 Gbit/s 链路用 10 线程约 6.1 GB/s，S3 的 25 Gbit/s 链路用 128 线程约 3.1 GB/s；后端和并发不同，不作协议因果对照。未量到 HSI 开关所致读放大差、GPU 直达或训练供料收益；索引计算维护、选择率、范围请求和消费端搬运须另计，不采用领域任务表现作证。

## 5. 缺口与下一步

- 本窗终态保留项：缺同期历史目录的机构，取得当窗官方目录快照、明确时间的发布制品或具名作者正文才重开 §2 对应源。百川仓入口与论文时点分开，公告只提供具名线索；不能用作者仓链接替代最早公开的确版。缺件不用于正面证据、不进入 Books、不支持无遗漏断言。腾讯混元按授权暂停。

## 6. 复核

复核者：Avicenna（原七、五项主题、三项修订），Codex（新增四项及整日来源）；不复签自己写的材料。

结论：通过

- 原稿订正 eDKM 单层训练消融与 VGDiffZero 框外遮挡；模型代理评价不采操作方法，不从人工小型适配或推理结果宣布部署风险。#1159 改计 QD+ 与恢复次数对照，旧迁移数字不重计。新增四项核 DAS 的固定子网与算量反侧、无 softmax 单头的可实现性与实际学到什么、LoopTune 的制备费用、TensorBank 客户端范围读的分母。
- 原榜范围复算，QuantEase 只计本窗 Cross，不以登记时钟重报；按主题抽核排除与版本。原始 1,342 个身份不是深审数量；日源的历史缺档不支持阴性。V3 结构校验通过。
