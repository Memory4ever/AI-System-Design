# Daily Research — 2023-11-18

**规范：** V3
**窗口：** 2023-11-17 ～ 2023-11-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T13:14:28+08:00

## 1. 结论

本窗独立复核后纳入 56 个家族：47 项首版或首次公开材料、8 项重要修订、1 项兼容事件。两份同期原榜三栏相符；Meta Emu Video 与 Emu Edit 分家，Edit 同族 #405 不重复计。Striped Attention 的因果负载分片已整合到 Ch37 并通过写后复核；ARES 与 OdysseyLLM 的长期机制分别由 Ch66、Ch49 承载。DocMath-Eval 仅采同一长文子集的证据对照，不把题组之间的差别单归因于长度。来源覆盖边界见 §2、§5。

## 2. 来源覆盖

原始入口、版本和首批停止位置见 [DISCOVERY](../_sources/daily-20231118/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 当窗 [01:43:25Z](https://web.archive.org/web/20231117014325id_/https://openai.com/research/_payload.js) 与 [12:55:39Z](https://web.archive.org/web/20231117125539id_/https://openai.com/research/_payload.js) 重取均 200，各 20 个日期字段同顺序、无 11-17；领导变更新闻按非技术排除 | 已检查 | 限两份 Research 可枚举目录和具名新闻，不外推其他未存渠道 |
| SRC-ANTHROPIC | 旧 Research 索引 exact CDX 实空 | 受阻 | 同期可定日技术档 |
| SRC-GOOGLE-AI | Pubs 与 DeepMind 旧 Research 路由 exact CDX 空；DeepMind 11-17 社会智能观点的完整题摘已读 | 受阻 | 历史论文/研究发布目录，不把观点当机制证据 |
| SRC-META-AI | 同窗 Meta Blog 及 Emu Video/Edit 官方 PDF 已取回；另恢复 [FAIR 04:33:23Z 精选首页](https://web.archive.org/web/20231117043323id_/https://research.facebook.com/)，只有六个旧 featured publication 卡与旧博客入口 | 受阻 | 两具名家族可判断；精选页无 Emu 也无可枚举当窗列表。仅在同期 FAIR 发布目录可枚举时重开，见 [回放边界](../_sources/daily-20231118/DISCOVERY.md#机构原件兼容性及会议差额) |
| SRC-QWEN | Qwen 默认支定窗 REST 200 无条目，Qwen-VL REST 403 后以 [官方提交页](https://github.com/QwenLM/Qwen-VL/commits/?since=2023-11-16T16%3A00%3A00Z&until=2023-11-17T15%3A59%3A59Z) 恢复 `master`，嵌入列表为空且无后页 | 受阻 | 早期研究/制品公告切片，当前分支不代全机构 |
| SRC-DEEPSEEK | DeepSeek-Coder 默认支定窗 API 200；一条 README 支持语言列表变更 | 受阻 | 已排除无方法差额的 README；欠同期研究发布切片 |
| SRC-MOONSHOT | 旧域 exact CDX 空，长上下文原件定向 | 受阻 | 当时可核日期的研究目录或制品 |
| SRC-TENCENT-HUNYUAN | 按用户指定继续暂停，未访问 | 受阻 | 仅在授权时恢复 |
| SRC-ZAI | ChatGLM3 默认支当窗 #342 合并与源提交同一兼容事件，第一父差分已核；CogVLM 同窗 API 200 无条目 | 受阻 | 仅历史论文发布目录保留，不能由仓库结果推机构零发布 |
| SRC-BYTEDANCE-SEED | 2023 US 论文目录实得 11/声明 12，末 token 空 | 受阻 | 缺一项或同期档，当前发布标签不作首发证明 |
| SRC-BAIDU-ERNIE | 技术博客 exact CDX 空，ERNIE 默认支当窗 API 200 无条目 | 受阻 | 同期技术博客或定日发布切片 |
| SRC-XIAOMI-MIMO | [小米中报里程碑 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)记 2025-04 首发开源 MiMo 推理 LLM | 不适用 | 不代表其他小米研究 |
| SRC-MINIMAX | 旧域 exact CDX 空 | 受阻 | 同期技术公告或可定日目录 |
| SRC-ARXIV | [早](https://web.archive.org/web/20231117050242id_/https://arxiv.org/list/cs/new)、[晚](https://web.archive.org/web/20231117154032id_/https://arxiv.org/list/cs/new)原榜闭合，两份同序 409 New、41 Cross、187 Replace；按十二类主题收窄，已做全候选与高信号排除的独立审阅 | 已检查 | Cross #441 的 2022 原件仍缺，范围和恢复条件见 §5 |
| 表外：[SC23](https://sc23.conference-program.com/) | Denver 11-16 09:00 至 11-17 09:00 MST；点核 Calculon、VENOM、多万亿参数海报、Groq 三场、FANNS、模型 I/O 与 HMEM 跨界 keynote | 受阻 | 具名旧成果不重计；HMEM 开场和 Groq 新实现细节若有同期可定点切片再恢复 |

## 3. 候选与判断

日期、去重和排除见 [DISCOVERY](../_sources/daily-20231118/DISCOVERY.md)。下表含经独立回核的九项材料与重判的 #298，事件口径见 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UFOGen](https://arxiv.org/html/2311.09257v1) | 2023-11-17 | 用扩散初始化和对抗、重构目标支撑单步去噪；多步反侧界定收益范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一步只计生成器去噪，不是整个调用的延迟或训练成本 |
| [FITO](https://arxiv.org/html/2311.09336v1) | 2023-11-17 | 将反馈中的错误跨度与最终改写验收分开，并用全体与触发子集对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：条件增益、全量增益与重试成本不能互换 |
| [Striped Attention](https://arxiv.org/pdf/2311.09431v1) | 2023-11-17 | 因果语义不变时，交错全局位置以减少环传中最慢 rank 的有效计算；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37「Sequence Parallel 与 Context Parallel 的边界」](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界)，只纳因果负载和布局取舍 |
| [ARES](https://arxiv.org/html/2311.09476v1) | 2023-11-17 | 将 RAG 分维评分器与人标校正的总体估计分开，检验域移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66「自动 Metric 不必冒充人工判断，也可以用来减少人工样本」](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#自动-metric-不必冒充人工判断也可以用来减少人工样本) |
| [OdysseyLLM](https://arxiv.org/html/2311.09550v1) | 2023-11-17 | 从权重低位存储到设备可执行算术，再分开 GEMM、整链和质量验收；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49「低位码必须交给匹配的算术消费者」](../../../../books/part-05-inference-system/49-tensorrt-llm.md#低位码必须交给匹配的算术消费者)与[端到端上限](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先界定收益上限再搜索-kernel)，论文配方仅日报 |
| [On Retrieval Augmentation](https://arxiv.org/html/2311.09615v1) | 2023-11-17 | 用目标概率投影区分输出空间可表达与既定训练路径可达到；2 + 2 + 2 = 6 | 标准完成 | 仅报告：诊断使用测试目标分布，不是可部署 LM，也不排除其他模型的表示瓶颈 |
| [DocMath-Eval](https://arxiv.org/html/2311.09805v1) | 2023-11-17 | 在同一 CompLong 子集切换检索证据与标注证据，分开测证据可见性和下游正确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注 oracle 不是等预算或可部署的检索器 |
| [Emu Video](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf) | 2023-11-17 | 先生成图像，再联合图像和文字生成视频；对照中的条件信息也变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测偏好不是纯架构因果或同算力证明 |
| [Emu Edit](https://web.archive.org/web/20231116200528id_/https://emu-edit.metademolab.com/assets/emu_edit.pdf) | 2023-11-17 | 比较显式任务条件的不同来源，将已见任务评价与未见任务少样本拟合分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无任务向量一支另训，不能视作固定权重的纯在线控制 |
| [ChatGLM3 #342](https://github.com/zai-org/ChatGLM3/commit/6619c7c8bf6e49a5b06ebe2ca901157b98aa3a3a.diff) | 2023-11-17 | 兼容事件：Pydantic 依赖及两条响应路径迁移，生成 helper 的长度参数收窄；2 + 2 + 1 = 5 | 深入完成 | 仅报告：第一父静态差分，不是上下文扩容或运行兼容证明 |
| [Auto-ICL](https://arxiv.org/pdf/2311.09263v1) | 2023-11-17 | 分开请求时自产示例与从未标注任务集合选取后补标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无人工标签不等无任务数据或无生成成本 |
| [Contrastive CoT](https://arxiv.org/pdf/2311.09277v1) | 2023-11-17 | 对照正反推理示范和不同负载，暴露用无关错误也可改善的归因问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限数据和额外提示开销，不推出模型学会一般纠错 |
| [Symbol-LLM](https://arxiv.org/pdf/2311.09278v1) | 2023-11-17 | 将符号表示学习、通用指令能力与求解器消费分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两阶段数据和外部求解器改变评价条件，不授通用求解能力 |
| [Privacy Abstraction](https://arxiv.org/abs/2311.09538v1) | 2023-11-17 | 分开检测自披露与审查改写对隐私和效用的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：人评和代理不能证明匿名、无可识别内容或真实风险消失 |
| [LongBoX](https://arxiv.org/pdf/2311.09564v1) | 2023-11-17 | 在长输入基准保留不同扩长方法的分任务反退，不把可输入更长当收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务与模型依赖的工程反证，不作临床或通用长文质量判断 |
| [Random Search for Prompt Separators](https://arxiv.org/pdf/2311.09569v1) | 2023-11-17 | 用随机非语义候选作为提示搜索对照，将选优效应与文本意义分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限分类、验证集和搜索次数，不称任意随机提示更好 |
| [Instruction-Label Bias Mitigation](https://arxiv.org/abs/2311.09627v1) | 2023-11-17 | 评价动态标签下的响应偏差并与一般能力分开，不把干预当普遍修复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限标签和模型的防御性测量，不给操作配置 |
| [Hallucinations in Pruned LLMs](https://arxiv.org/pdf/2311.09335v1) | 2023-11-17 | 剪枝后输入重合、摘要效用和忠实评分不是同一验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能将抽取倾向当真正校准或无损压缩 |
| [Semantic Parsing with Code Representation](https://arxiv.org/pdf/2311.09519v1) | 2023-11-17 | 控制输出表示及显式域描述对少样本语义解析的两种影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定数据集和表示工具，不授通用代码接口优势 |
| [AGREE](https://arxiv.org/pdf/2311.09533v1) | 2023-11-17 | 让回答片段的支持性影响下一轮取证，同时对 citation 与答对分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：引用评估代理与额外取证开销，不以引用覆盖证明总体事实 |
| [Known and Unknown ICL Examples](https://arxiv.org/pdf/2311.09579v1) | 2023-11-17 | 以同一模型的回答能力为例子分层，改变示例组合而不把标签当知识直接观测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限多答案任务，不写成固定已知/未知配比 |
| [GistScore](https://arxiv.org/pdf/2311.09606v1) | 2023-11-17 | 用压缩后的候选表示做 ICL 选择，分开训练费、查找费与目标效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索时延不是整个 ICL 系统的净速 |
| [Incremental Utility for Demonstration Reranking](https://arxiv.org/pdf/2311.09619v1) | 2023-11-17 | 比较示例的相对增量与原始分数，并保留单例增量不等组合增量的反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务奖励、所测模型和候选集特定，不固化一般排序规则 |
| [OCKL](https://arxiv.org/pdf/2311.09632v1) | 2023-11-17 | 时序在线更新须分测当前知识、旧知识差距代理及资源，而非单一准确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两套语料与代理分母不同，不给通用获取与遗忘取舍 |
| [In-Context Learning of Libraries](https://arxiv.org/pdf/2311.09635v1) | 2023-11-17 | 同模型分测说明、示范和实现作为新库证据，区分调用新 API 与正确解决任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定函数与编程任务，不写成任意库正文的优先级 |
| [R-Tuning](https://arxiv.org/pdf/2311.09677v1) | 2023-11-17 | 用模型自身可答代理形成拒答训练目标，仍与测试的确定性排序和 ID/OOD 分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：AP 指标不证开放域可答性或上线拒放阈值 |
| [CDMPP](https://arxiv.org/pdf/2311.09690v1) | 2023-11-17 | 跨算子模型/设备迁移代价预测时，将目标设备采样与跨域适配一起验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测编译 IR、设备与 profiling 人口，不等价于 kernel 或服务净速 |
| [Lexical Shortlisting](https://arxiv.org/pdf/2311.09709v1) | 2023-11-17 | 通过离线词表子集缩小读出，但牺牲全词表支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线语种切片及 oracle 对照，不改一般采样契约 |
| [Database Question Answering](https://arxiv.org/pdf/2311.09721v1) | 2023-11-17 | SQL 交互产出的可验事实与开放解释分测，不将一次查询正确计成任务完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数据库 QA 的局部对照与可放进窗口的子集 |
| [UnknownBench](https://arxiv.org/pdf/2311.09731v1) | 2023-11-17 | 拒掉假前提与误拒真实可答问题分母不同，并区分拒答、正确和感知置信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定问题群和判分，不能作为通用校准门槛 |
| [Source Prompt](https://arxiv.org/pdf/2311.09732v1) | 2023-11-17 | 把预训来源条件和下游条件分别干预，随机下游前缀提供语义归因反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练人口与提示策略特定，不写成混合预训通用配方 |
| [Calibration Data for Compression](https://arxiv.org/pdf/2311.09755v1) | 2023-11-17 | 在多套校准样本控制下分别量剪枝和量化的任务后果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是校准来源通用排行榜或更高服务吞吐 |
| [OrchestraLLM](https://arxiv.org/pdf/2311.09758v1) | 2023-11-17 | 对话轮先检索专家样例，再单次选专家而非顺次升级；2 + 2 + 2 = 6 | 标准完成 | 仅报告：对话状态跟踪上的计算代理和路由人口，不写成通用净省 |
| [Out-of-Domain Dense Retrieval](https://arxiv.org/pdf/2311.09765v1) | 2023-11-17 | 域内 mined negatives 的收益与固定编码器配置下的域外退步可同时发生；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务分布与负样本池改变时不能沿用固定排序 |
| [LLMs as Narcissistic Evaluators](https://arxiv.org/pdf/2311.09766v1) | 2023-11-17 | 区分 judge 对同家族生成的偏好与对人评的独立一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测摘要生成器/评价器的谱系依赖，不作为所有自评的误差模型 |
| [Defensive Demonstrations](https://arxiv.org/abs/2311.09763v1) | 2023-11-17 | 在无法改模型的场景验证测试时防御，并保留对受信数据的依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅限受控防御评估，不证明黑盒安全、通用修复或净收益 |
| [Benchmark Contamination](https://arxiv.org/pdf/2311.09783v1) | 2023-11-17 | 语料匹配与行为侧猜测各有混淆，二者不能替真训练记录；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当窗的污染判断代理不是审计结论 |
| [NLSI](https://arxiv.org/pdf/2311.09796v1) | 2023-11-17 | 长期指令的适用性选择和 API 映射分别评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成扩展的对话人口与 oracle 模块比较不等授权 |
| [Linguistic Diversity under Recursive Generation](https://arxiv.org/pdf/2311.09807v1) | 2023-11-17 | 递归训练的困惑度和词汇、句法与语义多样性不同时改善；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同域逐代合成，不推广到含真实数据的所有混合 |
| [Watermark Performance Trade-offs](https://arxiv.org/abs/2311.09816v1) | 2023-11-17 | 总体分类质量不能代表分类尾部或长文本质量，须按任务分开验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量和检测的受限共同验证，不授来源真值或模型归属 |
| [SUQL](https://arxiv.org/pdf/2311.09818v1) | 2023-11-17 | 明确确定性结构过滤与基于自由文本的模型谓词的执行边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用数据库评价下的读路径，不授自动操作或事实保证 |
| [AutoPlanBench](https://arxiv.org/pdf/2311.09830v1) | 2023-11-17 | 可读领域描述与可执行的符号约束验收保持独立；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限符号任务不授真实环境动作有效性 |
| [X-Mark](https://arxiv.org/abs/2311.09832v1) | 2023-11-17 | 质量退化不能靠检测效果或相对基准掩盖，保留无水印参照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个模型和有限任务反证无损，不给实现或规避细节 |
| [Graph Modalities](https://arxiv.org/pdf/2311.09862v1) | 2023-11-17 | 图编码与消费者模型需绑定，并分报节点分类和拒答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文字、motif 与图像的受限接口对照 |
| [INTERVENOR](https://arxiv.org/pdf/2311.09868v1) | 2023-11-17 | 分开比较普通程序测试报错与结构化修订条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同一代码任务内单轮可比对照，多轮预算不可等同 |
| [DRESS](https://arxiv.org/pdf/2311.10081v1) | 2023-11-17 | 区分训练时读取自然语言反馈与会话中用反馈改写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理打分与有限开放视觉问答，不授实际安全保证 |
| [Decoding Tradeoffs](https://arxiv.org/pdf/2311.10083v1) | 2023-11-17 | 用可比较的控制目标表达不同解码器，识别目标与基分布差异；2 + 2 + 2 = 6 | 标准完成 | 仅报告：形式化统一不授同解、质量最优或训练因果 |
| [The Chosen One](https://arxiv.org/pdf/2311.10093v1) | 2023-11-17 | 无外部参考时先从生成群体形成视觉身份，再核身份一致与文本遵循；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型生成的参照不是真实身份，迭代可不收敛 |
| [EvoPrompting v3](https://arxiv.org/pdf/2302.14838v3) | 2023-11-17 | 重要修订：新增受限 NAS 搜索空间的横向对照；不重复评分 | 深入完成 | 仅报告：限制掉开放代码空间且外部对照来自既有数据，不能归因于代码先验或声称预算可比 |
| [Tractable Control v4](https://arxiv.org/pdf/2304.07438v4) | 2023-11-17 | 重要修订：更正 HMM 前向递推的累积事件为完整观测前缀；不重复评分 | 深入完成 | 仅报告：纠正原文载荷，不是新增控制方法或数据 |
| [Adaptive-Consistency v2](https://arxiv.org/pdf/2305.11860v2) | 2023-11-17 | 重要修订：把按题早停和固定样本数放在相同总体平均生成数比较；不重复评分 | 深入完成 | 仅报告：受限任务与模型的样本数对照，不改 [Ch20](../../../../books/part-02-model/20-sampling.md) 的选择与端到端成本判断 |
| [BK-SDM v3](https://arxiv.org/pdf/2305.15798v3) | 2023-11-17 | 重要修订：加入训练 batch、迭代数和训练样本量的量化边界；不重复评分 | 深入完成 | 仅报告：局部蒸馏与 MS-COCO 协议，不把训练条件变化归因于精简结构 |
| [Universality and Limitations of Prompt Tuning v2](https://arxiv.org/pdf/2305.18787v2) | 2023-11-17 | 重要修订：将连续值构造延伸到逐次 next-token 预测的序列输出；不重复评分 | 深入完成 | 仅报告：存在性依赖连续域和特制权重/提示，不授真实冻结模型的适配能力 |
| [DynamicIR v3](https://arxiv.org/pdf/2305.18952v3) | 2023-11-17 | 重要修订：将索引冷加载从在线检索拆开，展示 FLOPs 与查询延迟反向；不重复评分 | 深入完成 | 仅报告：同实验分账，不迁移具体快慢次序或毫秒数到其他索引实现 |
| [Representational Strengths and Limitations of Transformers v2](https://arxiv.org/pdf/2306.02896v2) | 2023-11-17 | 重要修订：更正 Match3 单层下界并厘清受限域的深度分离；不重复评分 | 深入完成 | 仅报告：限制在固定精度构造与指定输入域，不能从该下界得出 LLM 架构的通用边界 |
| [DiffNAS v2](https://arxiv.org/pdf/2311.04950v2) | 2023-11-17 | 重要修订：新增局部搜索约束能保证更优的主张，现有消融不支持将局部误差解释为全模型保证；不重复评分 | 深入完成 | 仅报告：保留局部代理的决策权限，不采用新版端到端保证 |

## 4. 证据与知识整合

### [UFOGen](https://arxiv.org/html/2311.09257v1)

v1 §4/Table 4 在已有扩散模型初始化上改变对抗、重构目标，使生成器可一次去噪。在四步这个反侧，SIDDM FID 21.7，UFOGen 22.1（越低越好），不能把一步优势推广到任意步数。Table 1 的 InstaFlow 来自他稿；论文所报 0.09 s 不是等环境的完整链路比较。文本编码、VAE 与训练不计作那一步，实际取舍应按同一质量口径和全部开销比较。

### [FITO](https://arxiv.org/html/2311.09336v1)

v1 §§6.1–6.4/Tables 1–5：段级元评价、错误跨度检测、改写结果分别核。以 WMT’22 Zh–En 为例，作者报告精细反馈相对基线全体提升 0.6 MetricX 点，模型判错子集提升 2.6 点；两表人口不同。粗反馈在部分条件反退；Table 5 又更改搜索/迭代。保留初始回复与改写结果的独立验收，另计检测、改写和重试调用，不把反馈跨度或子集增益当整体保证。

### [Striped Attention](https://arxiv.org/pdf/2311.09431v1)

v1 §§2–3/Fig. 6：连续分配因果序列时，不同位置的 query 可见前缀长短不同，等量 token 不等于等量有效计算。按原位置交错分片并保留全局因果掩码，可减少环传中最慢 rank 的有效工作，不减少全局合法注意力对数或必然降低 KV 传输。在 1B、262,144 tokens、8×A100 80GB/NVLink、mesh `(2,4)` 的训练对照，Ring→Striped 为 1,118→1,581 tokens/s；核心 attention GEMM 用 TF32，其余算术大多 BF16。§3.2 的最小 GPU block 因 tile 粒度没有计算节省；不能把收益迁移到短序列、其他拓扑或 TPU。布局重排、位置/目标对齐和通信仍须验，收益不抵成本时保留连续切分。Ch37 已记录这一受限取舍。

### [ARES](https://arxiv.org/html/2311.09476v1)

v1 §3.3、§§5.2–5.3/Tables 2–3：三个分维评分器与预测驱动推断（PPI）分工，后者仍用少量同目标人口的人标校正自动分数及总体区间；区间不保证单例判断。强跨域例 XGLUE 所测两维 Kendall τ 约 0.33；所测约 100–150 标签的规模不是域外保真或通用样本量保证。迁移时以新目标人口的人工样本检查评分偏差，不能只换标签名复用旧校正。

### [OdysseyLLM](https://arxiv.org/html/2311.09550v1)

v1 §5.3/Fig. 5、App. A.1 对照两种编码：基线路径离线将有符号码加 8 打包为 UINT4，设备解包后减回偏移；FastGEMM 直接打包有符号 INT4 补码，解包置于 INT8 高四位，把转换与 GEMM 融合，乘积累加后再消去 16 倍尺度，不声称执行原生 INT4×INT8。A100 80GB 上的 §6/Fig. 6 测模型端到端；§7.2/Fig. 7 才是 LLaMA-2-70B 的 GEMM 切片（TP4、batch 8、输入 1,024），另比较细粒度分组反量化和非对称减法的转换支出，不能与 Fig. 1 单 A100 的 LLaMA-13B 数字合用。质量还依赖 §7.1/Table 6 的权重裁剪与误差补偿。应分别验格式、算术、质量与全链延时；换 shape、批量、拓扑或补偿条件时保留成熟后端作为退路，不承诺净倍率或 SLO。

### [On Retrieval Augmentation](https://arxiv.org/html/2311.09615v1)

v1 §§3–5/Table 1 沿用所引用的 WikiText 实验设置（本文未明写子版本），报告原 LM 20.13、kNN-LM 16.92；以 kNN-LM 的预测分布作投影目标，直接用固定输出层取得 16.70 PPL，包含作者所测 MLP 后的路径则为 20.11。这是在区分输出空间与给定计算路径，不是独立训练得到 16.70，也不是容量不足的证明。合成记忆与泛化实验另有数据假设；检索成本和真实训练能否逼近目标需分别验证。

### [DocMath-Eval](https://arxiv.org/html/2311.09805v1)

v1 [Tables 3–4](https://arxiv.org/html/2311.09805v1#S4.T4) 在同一 CompLong 子集分开证据召回与 CoT 答题。Table 4 将 Ada top-10 换为标注证据 oracle，固定各答题模型，Llama-2-70B 准确率 13.3→17.0，GPT-3.5 为 21.7→29.4；获得标注证据后仍大量答错。应分别查证据是否可见以及模型能否用它完成表格/数值推理。Oracle 没有固定 top-k 或相同上下文成本，不是可部署检索；四个题组的长度、复杂度和数据来源仍有混杂。

### [Emu Video](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf)

当窗官方稿 §§3.1–3.2、§4.1/Table 1(a) 先生成首帧图像，再以首帧和文本为条件生成视频；相对仅文本直接生成，项目人评偏好分解路径，所报质量与文本遵循分别为 70.5%、63.3%。可见条件也变了，不能将差值全归因于两段训练，也没有等训练/调用算力的结论。应以同条件核首帧质量及视频连贯，并计两段生成成本。

### [Emu Edit](https://web.archive.org/web/20231116200528id_/https://emu-edit.metademolab.com/assets/emu_edit.pdf)

当窗官方稿 §§4.2/5、Table 3 中无任务 embedding、预测任务、真值任务的 CLIPdir 分别为 0.104、0.117、0.119；无任务条件一支另训，不是固定权重只换一个输入。Fig. 6 用 1/10/100 个样本、冻结 U-Net 只拟合新任务 embedding，这是另一个未见任务协议。两者不能合为零样本或通用可控性的证据，需分别核任务判定、图像保持与新任务标注成本。原榜 #405 与此官稿同族。

### [ChatGLM3 #342](https://github.com/zai-org/ChatGLM3/commit/6619c7c8bf6e49a5b06ebe2ca901157b98aa3a3a.diff)

13:10:50 BJT 的合并相对第一父 `f823b4a3`，源提交 `5120067f` 不另计。两版 HTTP 入口都用 `request.max_tokens or 1024`；helper 在键缺失时才新增默认 256，显式 `None` 仍不能通过整数转换，且不再将旧 `max_length` 参数转发给模型。真实外部兼容差额是 `pydantic>=2.5.1`，以及验证、流式和非流式序列化迁移；既无新的 HTTP 1024 默认，也不建立 prompt+output 硬上限。未运行兼容矩阵或模型回归，保留原请求与响应协议作为验证基线。

### [Auto-ICL](https://arxiv.org/pdf/2311.09263v1)

v1 §3、Tables 1/4 将无外部例子的生成路径与从任务候选集合选取、再贴模型标签的路径分开。Table 1 中无标签 Auto-ICL generating 均分 68.1，retrieving 75.7，但两者可访问的输入资源不同，不能只归于生成质量；同一 generating 列在 `Others` 还低于 Zero-Shot-CoT。生成/复核示例要付调用费用，不写成去除监督真值或免数据。

### [Contrastive CoT](https://arxiv.org/pdf/2311.09277v1)

v1 §§2–4/Tables 1–2 将正确示范与有错误的示范并列。GSM8K 的初步表里普通 CoT 69.2，invalid reasoning 对照 76.0，语义无关的语言对照 80.2；不支持将增益一概归因于知道哪个推理步骤错了。示范数量、提示 token 和方法不同，不能由小任务族建立一般纠错机制；仅报告需要内容和预算两类对照。

### [Symbol-LLM](https://arxiv.org/pdf/2311.09278v1)

v1 §§3–5/Tables 1–3 先对多个符号表示做注入训练，再混合语言和符号指令；报告符号格式任务、一般语言任务以及可委派给外部求解器的数理任务。§5.1 的统一多域与单域 SFT 比较会换数据支持，加入 solver 又改变执行边界。生成可解析形式不证明推理或执行本身正确，所谓 language retention 按表内任务测而非通用无损。只报告角色和数据对照。

### [Privacy Abstraction](https://arxiv.org/abs/2311.09538v1)

v1 §§4–6、Tables 2/5 分开识别潜在自披露和建议摘要改写。检测的 span/句粒度成绩、人评的风险下降及文本效用不是同任务；多处共同泄漏也不能靠逐段有益推出匿名。只采用读者可复查的分项验收边界，不复制原发帖内容、不把人评当隐私保证；公开前仍由用户或可信审查负责。

### [LongBoX](https://arxiv.org/pdf/2311.09564v1)

v1 Table 3 用七个长输入任务分别比较 LongT5/FiD 与最佳 encoder–decoder 参照，存在同一变体增益和反退；Tables 1–2 的长度分布、任务与数据人口也不同。能接更长文档不是证明读到关键信息；不从汇总分提供上下文长度阈值、真实临床表现或任何临床建议。仅报告长序列机制的任务条件。

### [Random Search for Prompt Separators](https://arxiv.org/pdf/2311.09569v1)

v1 §§2–4/Table 4 用 one-shot 分类，分随机词表、随机生成与优化器选出的分隔。随机词表有较强局部对照，不能推出随机抽一次即可获得最优；搜索要使用验证标签和多次评估，模型及验证人口会共同决定排名。仅报告应纳入等预算随机与固定模板的控制，不采用摘要把提升概括为任务无关规律。

### [Instruction-Label Bias Mitigation](https://arxiv.org/abs/2311.09627v1)

v1 §§3–4/Tables 1–2 从动态指令/标签的有限任务分辨输出偏向和答对，评价对候选人的标签选择不是一般模型能力。干预与输出评分同受模板和小代理样本约束，不证明某类神经元是唯一因果或移除后对任意任务无损。仅报告防御性诊断和良性回归要求，不提供复现、组件选择或配置。

### [Hallucinations in Pruned LLMs](https://arxiv.org/pdf/2311.09335v1)

v1 §§3–5、Tables 2–4 同列摘要基准表现、自动忠实评分和相对原文重合。对 Llama 2 7B 的多个稀疏度，部分评分和 ROUGE-2/L 重合高度相关；不少摘要质量指标仍要单独查。相关关系不能证明剪枝擦除了某种内部知识，或输出更忠实而不漏内容；压缩产物与运行实际仍需核验。只报告评价分账，不写成剪枝比原模型更安全。

### [Semantic Parsing with Code Representation](https://arxiv.org/pdf/2311.09519v1)

v1 §§4–6/Table 2 固定 GPT-3.5-turbo 和 10 个实例，在 SMCalFlow-CS `0-C` 比较：无域描述 DSL 7.3、Python 28.0；加完整描述 DSL 20.7、Python 66.7。目标表示和 schema 都改变输入，不能把两者增益加总当纯预训代码因果，也不等通用 Python 运行具有授权。保同执行语义、提示预算和干净的测试域。

### [AGREE](https://arxiv.org/pdf/2311.09533v1)

v1 §3/Table 2 将支持/不支持的生成片段用于下一轮取证控制。对 NQ，启用测试时适配的 answer EM-recall 53.1 对 50.0，引用 recall 70.1 对 67.9；ASQA 答案 EM-recall 两支均 41.5，同表引用指标仍改变。测试时取证不等重训参数，两条测量账不可合并；不要将准确引用推成证据完整或服务净成本低。

### [Known and Unknown ICL Examples](https://arxiv.org/pdf/2311.09579v1)

v1 §3/Table 1 的 known 由被测模型可答性操作化，非可读取参数中的独立真值。AmbigQA 的混合条件两个 F1 较高，但 QUEST 测试集的 `F1F1` 只与 unknown 并列 11.9，且不及 known 的 12.0。切分、问题与答案人口都影响分母；仅支持跑已知状态分层对照，不授权普遍配比或推断模型意图。

### [GistScore](https://arxiv.org/pdf/2311.09606v1)

v1 §§3–5/Table 2、Fig. 2/App. Table 14 将压缩候选的匹配成本与原完整候选的匹配分开；最终 ICL 仍要读所选例子。图比较 1,000 条测试输入、不同匹配器时长，BM25 为单线程；倍率不涵盖表示训练、制备、候选更新及 LLM 前向。仅确认选择开销可单独减少，不从检索微基准批准净吞吐。

### [Incremental Utility for Demonstration Reranking](https://arxiv.org/pdf/2311.09619v1)

v1 §§2–4/Tables 3/6 将条件输出概率与任务指标分别用作监督，并比较有无一个示例的差值。概率差在部分分类任务和少量示例下有帮助；XML-MT 部分格子以及 ISD(ar) 的 3/5-shot 对照不维持同一排序，单示例效用并未学习联合组合。应计生成、教师评分及排序代价，保留匹配同候选和模型的原始对照。

### [OCKL](https://arxiv.org/pdf/2311.09632v1)

v1 §§3–4/Table 1 用按时间推进的有重复与去重复流，分别看当前 EM、向量化 knowledge-gap 代理与知识获取率。去重复切片上，T5-KD 的 KG 12.480 小于 T5-vanilla 16.769，EM 却为 7.09 对 15.09，样本获取效率代理也不能用 EM 代替。各法 trainable 参数和运行成本不同，两种流的 KG 不直接横比；仅报告同人口内两个目标并不一致。

### [In-Context Learning of Libraries](https://arxiv.org/pdf/2311.09635v1)

v1 §5/Table 3 分别给新函数的示例、自然语言说明或实现，对 `All` 生成和 `Correct` 解答分别统计新函数使用率。GPT-3.5 中 description 的 `All` 为 27.03%、`Correct` 18.39%，不能把前者当成功率或理解新库的证明。不同载荷的 token 与例子内容不等，同题换载荷时仍需完整测试、权限和参数校验。仅报告这一证据接口的对照。

### [R-Tuning](https://arxiv.org/pdf/2311.09677v1)

v1 §§3/4、Tables 3–5 使用模型可答代理构造拒答训练，并比较原答案、排序和标记的不同角色。ParaRel OOD 的 LLaMA-7B，Table 4 的 AP 在 R-Tuning-U 为 76.44、参照 R-Tuning 为 74.61；AP 是排序口径，不是上线阈值的误拒率，也不证明模型不知道的事实被可靠发现。多次估计不确定性与后续标注/训练有成本，测试仍须将可答误拒与不可答放行分开。

### [CDMPP](https://arxiv.org/pdf/2311.09690v1)

v1 §§4–6、Figs. 7/10 对编译表示提取模型与设备特征，再用少量目标测量适配；T4/EPYC 的跨模型和跨设备结果对应不同工作负载，不合为单总速。目标硬件 samples、编译/执行 trace 的制备和适配仍需付费；算子 MAPE 与模型级 replayer 的误差、真实服务 SLO 不是一项指标。仅报告在复用前看目标域采样成本的边界。

### [Lexical Shortlisting](https://arxiv.org/pdf/2311.09709v1)

v1 §§3–4、Tables 1–4 比较全表、字符/语料 shortlist、事后 oracle，分别读输出逐句一致与内存/时间。CPU BLOOM 的中文 50 句切片，Unicode 在三种模型大小上分别 16/21/22 句与原输出不同，corpus 为 11/16/17；oracle 不裁去必须的输出参考集合，不能部署当作预知收益。减少读出列会改变可选集合和归一化，非 exact top-k；保留 OOV 风险、分语种回归与回全表，未核服务净速度。

### [Database Question Answering](https://arxiv.org/pdf/2311.09721v1)

v1 Tables 2–3 分测 conclusive match 和 interpretive match，另看多轮取得的数据。禁 SQL 比较只取能将全表放进上下文的 161/200 问；该切片 GPT-4 sequential 的确定性匹配为 0.27 对无 SQL 的 0.19，解释侧 2.40 对 2.37，二者量纲不同。信息可见量和交互成本随条件改变，不能把 SQL 接口或整数匹配当作完整解答证据；仅报告分项检查。

### [UnknownBench](https://arxiv.org/pdf/2311.09731v1)

v1 §4/Table 2 的 GPT-4-0613 在可答题拒答 12.1%、不可答题拒答 65.1%，同表可答准确率 53.7%；较高不可答拒答率不会抹掉可答误拒。§5/Table 3 的感知置信从输出文本由 judge 推断，不是 token 置信或可发布正确性。保留可答性定义、切片和判分器，局部衡量不作为通用拒答阈值。

### [Source Prompt](https://arxiv.org/pdf/2311.09732v1)

v1 §§3–4/Table 3 双阶段更换来源提示。BBT-FinCorpus 上同类 T5，双阶段无提示均分 71.76；带预训缩写但微调无提示 74.67；在后者基础加随机微调提示为 75.88，而手工提示为 74.97。不能归因于语义标签在微调时识别正确来源，也不支持通用来源提示设计；同套语料和下游组合之外需保不加提示对照及独立分域评价。

### [Calibration Data for Compression](https://arxiv.org/pdf/2311.09755v1)

v1 §3/Table 1、App. C 将数据来源和各来源的十个样本集分别验，固定 LLaMA-7B 等起点观察 GPTQ/SpQR 等低比特方法与剪枝方法。平均效果与同来源再抽样波动不能混为一谈，各任务和模型变体也不保证同源排序。采样/标注适配、PTQ 产物与独立回归应计入；不以一组 C4 样本或准确率保证端到端推理收益。

### [OrchestraLLM](https://arxiv.org/pdf/2311.09758v1)

v1 §§3–4/Table 2 使用按专家正确案例构建的索引来选一路预测。MultiWOZ 2.4 的 task-aware 和 task+expert-aware 的 DST JGA 为 54.27、52.02，计算代理分别 8.58M、7.48M TeraFLOPs（整个测试集前向）；两者不是一律更好，oracle 不等可部署路由。度量不涵盖服务尾延迟、创建索引及部署重新校准。仅报告单路选专家的精度与资源对照。

### [Out-of-Domain Dense Retrieval](https://arxiv.org/pdf/2311.09765v1)

v1 §3、Tables 1–3 固定训练任务和双塔类型，分报 BEIR 域外与 MS MARCO 域内。非对称、全参设置加入 mined negatives 后，域内 MRR 从 31.1 到 33.2，而域外平均从 37.4 到 33.8；LoRA 不是同自由度的全参替身，负样本类型与 BEIR 分项仍要保留。不应以训练域提升决定更换域外默认检索器，保留目标域实测和负例制作费。

### [LLMs as Narcissistic Evaluators](https://arxiv.org/pdf/2311.09766v1)

v1 §4.1 的同家族偏好热图与 §4.2/Table 1 的人评相关是不同对照。以 SummEval 无参考设置为例，BART-Base 的 Spearman 0.023、T5-Small-CNN 0.448，不能把两者差距只归因于亲缘偏好，也不以单种模型/分数选全域 judge。须保存 generator/judge 身份及参考协议，分别验证对人评一致和来源偏好；仅报告摘要任务中的证据。

### [Defensive Demonstrations](https://arxiv.org/abs/2311.09763v1)

v1 §§3–4 与末尾限制讨论核的是只能查询黑盒时的防御：不修改模型，仍依赖受信且任务匹配的辅助数据。论文在受控替代环境分测防御指标与正常任务行为，不能由防御指标改善保证没有回归、未知威胁也受控，或免除上线测试；加长上下文及数据治理也有成本。不整理触发、示例或复现实验。

### [Benchmark Contamination](https://arxiv.org/pdf/2311.09783v1)

v1 §§3–4/Tables 1–4 将 The Pile/C4 可见语料的检索相似度和模型行为侧代理分别测量。Table 1 换为包含题干与标签的查询改变重合分，示明命中受查询定义影响；闭源集合上的行为还可能来自推理或输出偏好。两项均不是模型训练成员身份的真值。仅报告需公布覆盖语料、版本、匹配协议与独立已知成员样本，不把未检出当无污染。

### [NLSI](https://arxiv.org/pdf/2311.09796v1)

v1 §§3–5/Table 2 把从用户长期规则选相关项，与生成动作参数分别计 instruction/slot 指标。GPT-4 的 ICL 选择 exact 50.7、解释 exact 44.7；使用 gold 指令的解释对照仍为 58.5。可控测试不含真实持久存储权限、外部副作用或规则变更的全链路；gold 是诊断工具，不由模型选择直接批准持久化或执行。

### [Linguistic Diversity under Recursive Generation](https://arxiv.org/pdf/2311.09807v1)

v1 §§3–4/Table 1 用前代输出作为后代训练载荷，分别观察多样性和困惑度。故事任务第 1→6 代，PPL 从 14.1 降至 2.70，而句法和词汇的多项统计仍下降，语义统计的变化幅度不同。参考人类文本到第一代与每代之间的比较分母不同。纯递归的这条链不能代替混入真实数据、新任务或更换模型的同预算对照；仅报告退化不能由 PPL 代读。

### [Watermark Performance Trade-offs](https://arxiv.org/abs/2311.09816v1)

v1 的实验 §§3–4 和分类/生成分图将分类、短答、长生成分开。受测分类总体均值可接近原系统，但部分切片明显反退；长摘要/翻译与短答的质量反应不同。应独立记录检测误报、任务效用和人口分层，不从检测存在性推作者身份，也不从短答看似稳定推长文本无损。不披露参数、操作或规避条件。

### [SUQL](https://arxiv.org/pdf/2311.09818v1)

v1 §3.1–3.3 规定模型自由文本谓词不是原生 SQL 值，执行器可先取确定性结构候选，再为适用的候选付费做语义判断；在非合取、排序和近似召回条件下，不能随意把二者互换。Table 2 中收集的 100 个单轮餐馆检索请求有 55 个在标注上同时用结构和自由文本；此比例不验证查询全等或其他数据域质量。仅报告确定性和近似查询分责，不据此授予写入。

### [AutoPlanBench](https://arxiv.org/pdf/2311.09830v1)

v1 §§3–4 以同一 PDDL 域制作自然语言描述，但由 VAL 对动作与终态作符号验证。Table 3 的 Blocksworld ReAct 在自动/人工描述为 0.95/0.90，Logistics 为 0.70/0.75，不能说自动描述普遍更好。验证器的环境反馈、模型多轮与无交互的调用预算不同；符号域中可执行与现实环境成效也不是一回事。仅保留原规范与语言接口的双重验收。

### [X-Mark](https://arxiv.org/abs/2311.09832v1)

v1 Table 2 以无水印、既有水印及本方法对照并列质量与检测。对 Llama2-7B，文中 GSM8K 原状态准确率 11.22，所列改进分支最高 9.17；较既有水印改善不等于保住原任务准确率。检测 AUROC 与质量各有分母，两类结果不能互相代用。仅报告反证，不讨论门槛配置、实现或绕过。

### [Graph Modalities](https://arxiv.org/pdf/2311.09862v1)

v1 §§2–4/Table 4 将图转为边文本、motif 描述或图像输入，并同时读节点分类准确率、拒答和不同消费模型。Pubmed 文本行 accuracy 0.83、拒答 0.08；图像行 0.79、0.19。Cora 的图像拒答反而较低。图编码器、信息密度、消费者和可见标签都应绑定，不能从端到端差值归因于图像本身，也不扩展为一般图推理。

### [INTERVENOR](https://arxiv.org/pdf/2311.09868v1)

v1 §5/Table 4 同为 GPT-3.5 单轮修正，代码生成 HumanEval Pass@1 的 raw error 消息对照 67.1、改写反馈 69.5，MBPP 却为 51.8 对 51.0。受控反馈有辨识价值但不统一提升；多轮 75.6 等不配平调用成本。测试的实际通过仍高于反馈的自我解释，不将任务测试用于攻击或对抗复现。仅报告普通程序修正的局部对照。

### [DRESS](https://arxiv.org/pdf/2311.10081v1)

v1 §§3–4.7 将训练中反馈条件与会话内基于用户反馈改写明确分责。开放视觉问答的模型 judge 用人工描述作为有限评价输入；§4.7 的 SFT-only 对照测选定基座及数据上的反馈增量，不孤立识别所有训练数据和代理差异，也不证明反馈是真值或安全。训练、标注、重复生成与质量验证仍要计；不转录危险示例。

### [Decoding Tradeoffs](https://arxiv.org/pdf/2311.10083v1)

v1 §§3–5/Table 1 以状态、动作和 utility 重写多种解码。Classifier guidance 的目标是给定属性，KL-guided temperature 的控制还依赖当前条件与替代条件的分布距离；相同的动态规划表述不使它们优化同一个总体答案质量。等价须保参考分布和具体奖励定义，不凭公式宣称任意 decoder 同效或端到端净收益。

### [The Chosen One](https://arxiv.org/pdf/2311.10093v1)

v1 §§3–5、Figs. 3/6/8 用同提示生成集合形成候选身份，再分开量提示一致和身份一致。人评和特征评价各自有参照，不能从视觉相似性跨到真实主体身份；Fig. 8 保留无法收敛或过拟合的情况。前置多次生成、选择及拟合费用必须计，不能把最终单图生成成本当全链路。仅报告无外部参考的一条生成路径。

### [EvoPrompting v3](https://arxiv.org/pdf/2302.14838v3)

相对 [v2](https://arxiv.org/pdf/2302.14838v2)，v3 App. A.7/Table 4 增 NATS-Bench 的 size space 对照。该协议要求模型从固定格式架构串搜索，去掉原设定的开放可执行代码空间；其他方法的数值直接取 Dong 等既有实验，不是同调用或搜索成本的复跑。例：ImageNet-16-120 test 上 EvoPrompting 45.15，REA 45.94，权重共享的 channel-wise interpolation 47.17。此新增证据给可比范围，不支持通用 NAS 替代或代码预训练收益归因。

### [Tractable Control v4](https://arxiv.org/pdf/2304.07438v4)

[v3 p.4](https://arxiv.org/pdf/2304.07438v3#page=4) 的 HMM 前向式右侧末项写为 `Pr(x_{t-1}, z_{t-1})`，v4 p.4 改为 `Pr(x_{1:t-1}, z_{t-1})`。近邻隐状态转移不意味着过去的观测只剩一个 token；递推累积的是完整已观察前缀与当前状态的联合质量。前后表和语义门控框架不因这一更正改变；不能把旧式当作只存一个观测的实现，也不把符号恢复当成本窗新算法。

### [Adaptive-Consistency v2](https://arxiv.org/pdf/2305.11860v2)

与 [v1](https://arxiv.org/pdf/2305.11860v1) 的少生成数对照分开，[v2 §5.2/Fig. 3 与附录 C.1/Fig. 5](https://arxiv.org/pdf/2305.11860v2#page=8)先取按题自适应停止的全题平均生成数，再以该预算对比固定采样加多数表决。正文附近的 Fig. 2 查阈值，Fig. 4 和附录 Fig. 6 比停止规则；此处按精确 arXiv v2 图注读，不使用后来出版稿的重编号。在约 10 个平均生成的 GSM8K 切片，自适应方案的正确率较高；不是每题相同次数，也不等相同生成 token、解码批处理、长尾或墙钟。不把平均次数、投票一致或局部收益写成发布阈值。

### [BK-SDM v3](https://arxiv.org/pdf/2305.15798v3)

[v2](https://arxiv.org/pdf/2305.15798v2) 已有 iPhone 14 结果和数据量的定性图。v3 Table 5、Fig. 11 将训练 batch/迭代和训练对数量在 MS-COCO 30K 上量化，报告 FID、IS、CLIP 等评价，不能把数据、更新步或蒸馏的差异算作结构本身。v3 Table 7/App. G 的 Jetson 与手机使用不同步数和独立基线（Jetson SDM-v1.5；手机 SDM-v1.4，部署转换不同），不能合并成同硬件或同协议的推理提速。只保留对照条件和训练证据，不外推扩散压缩的统一质量或延迟曲线。

### [Universality and Limitations of Prompt Tuning v2](https://arxiv.org/pdf/2305.18787v2)

相对 [v1](https://arxiv.org/pdf/2305.18787v1)，v2 App. C.4/Theorem 5 把连续值 Lipschitz 映射的架构存在性延伸到以 next-token predictor 逐次形成输出的场景；固定输入输出长度，按误差选网格并构造专用 transformer 与提示。它不证明任意现成冻结模型都可被短提示调到任意任务，不给训练可达性、固定提示预算或线上生成质量保证；保留为同家族的新理论适用域。

### [DynamicIR v3](https://arxiv.org/pdf/2305.18952v3)

相对 [v2](https://arxiv.org/pdf/2305.18952v2)，v3 Table 2 和 Inference Latency 段新增分别称量索引加载（offline）和嵌入/检索（online）。压缩 FM-index 缩短加载，不代表生成式逐步检索更快；文中与带 FAISS 的 dense 路径有更少 FLOPs 但更慢在线查询的反例，表中 Contriever 的在线数还特标 `faiss-cpu`，不能混成一个统一设备与后端对照。版本间基线与训练配置也有变化，不拿跨版总体分差归因于索引布局。仅保留分账和反向证据，不采跨配置通用倍数。

### [Representational Strengths and Limitations of Transformers v2](https://arxiv.org/pdf/2306.02896v2)

[v1](https://arxiv.org/pdf/2306.02896v1) 对 Match3 报 `mpH ≥ Ω(N)`；v2 Theorem 7 和 App. C.2 将证明中 softmax 归一信息的通信开销计入，得 `Ω(N / log log N)`（宽度 `m`、精度位数 `p`、头数 `H` 的乘积）。同附录 Remark 1 的两层可解性仅对有式 (3) 限制的构造域；全文域两层下界另属猜想。保留量词、模型与输入域，不将它转写为所有 Transformer 或长上下文任务的限制。

### [DiffNAS v2](https://arxiv.org/pdf/2311.04950v2)

相对 [v1](https://arxiv.org/pdf/2311.04950v1)，v2 p.2 新进了局部 loss 约束可保证更优表现的措辞；§4.1/Alg. 1 实际只以同块输入下对子网输出的代理误差作门槛，再以局部代价选候选。它不是串联后输入不漂移或重训后图像质量必胜的证明；v2 Table 1 在同一 CIFAR-10 的 `ddim-100` 对照中，S1(linear) 的 FID 4.32 还差于 teacher 4.25（越低越好）。数字和块级选择已见 v1，不作为本窗新成绩；本次只修订对保证范围的判断，不采量化可无损叠加或端到端性能结论。

## 5. 缺口与下一步

**本窗终态保留项：** 下列机构历史档、Seed 目录差额、SC23 具名场次及 Cross #441 不用于正面证据、不进入 Books，也不作为无遗漏或性能、安全保证。取得所列材料后只重开相应项目。
- **外部缺口**：§2 的来源保留必要可定日正文、同期索引或精确发布物，不能以 CDX 空/限流或一个项目分支推组织全量。Meta 只在同期 FAIR 发布目录可枚举时重开（精选页和两具名 Emu 原件已检查）；Seed 只在恢复缺项身份或同期响应后重开目录差额；混元暂停不恢复。
- **SC23 定点保留**：HMEM Dong Li keynote 只有 Denver 08:40–09:00 前段属于本窗；恢复条件是当时公开且能定位前段的原讲义或录影。Groq Strong Scaling 场次缺同版完整报告/可比同模型规模对照，不能从已公开的静态网络设计与速度新闻推出本窗新结果；若找到同期制品，只重开该场与既有论文的确切差额。
- **Cross #441 差额保留**：[Constrained Mixing](https://arxiv.org/abs/2311.09952v1) 的 arXiv 首次收录在窗内，但 [NeurIPS 2022 工作坊](https://score-based-methods-workshop.github.io/accepted/) 已有同题同作者，[作者条目](https://kevinwli.net/_pages/publication.html)链接旧稿。旧确版需恢复 [OpenReview PDF](https://openreview.net/pdf?id=eSZqaIrDLZR) 才能验证是否有新增实证；目前不会将共同的局部结构与噪声结论当本窗首版，也不将未知差额计入候选或 Books。

## 6. 复核

复核者：Linnaeus 与本会话（均非本日报作者 Ampere）

结论：通过

- [独立回执](../_sources/daily-20231118/CALIBRATION.md#56-族终核与签收条件)对账 56 个标题、确版原件及 Books 处置。回看首批九项与 DocMath-Eval 的新增证据，核 Meta 两份当窗 PDF 和精选首页，校正 #85 排除理由并按精确 PDF 统一 #515 图号。高信号排除分别核查，普通排除分层抽检，不宣称逐读全榜。
- [Ch37 写后复核](../_sources/daily-20231118/CALIBRATION.md#ch37-写后独立复核)确认实际两段修改、全局因果位置与训练目标对齐、固定配置及小块反例。同一原理没有在 Ch22 或其他章节重写；ARES、OdysseyLLM 保持已有覆盖。
- V3 窗口、结构和本地相对链接校验通过。
