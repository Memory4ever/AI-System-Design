# Daily Research — 2023-11-16

**规范：** V3
**窗口：** 2023-11-15 ～ 2023-11-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:00:35+08:00

## 1. 结论

已恢复 arXiv 当窗原榜。DiLoCo 的增量是将节点间通信放在低频外层优化，不是实测网络吞吐；REST 用外部文库供草稿但不让检索提交 token；IFEval 将规定检查与聚合单位分别计分。微软芯片专稿落窗，Ignite 总博文出窗。作者证据与具名排除集中在 §3–5；Ch8 和 Ch66 各新增一处受限实例。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 当窗目录 21 个 slug，两份 payload 各 20 个旧日期；Plus 暂停新注册无系统细节 | 已检查 | 两份载荷不可回放，技术频道未全枚举 |
| SRC-ANTHROPIC | 同窗 Research 正文切片，明确只有旧 Circuits 卡可具名日期；不作全源判零 | 受阻 | 其他发布频道缺同窗可枚举档 |
| SRC-GOOGLE-AI | 两个 Publications 精确查询无同窗档；教育项目排除；原榜 IFEval、DiLoCo 不重列 | 受阻 | 主入口需真实实体切片 |
| SRC-META-AI | FAIR Publications 入口同窗档未恢复；Instagram 集成未新增模型证据 | 受阻 | 同期发布切片 |
| SRC-QWEN | 主仓默认支逐条换算当窗 0；官方明分 11-15 论文和 11-30 权重；当窗原榜与 DataCite | 受阻 | 发布 Blog 和其他产品切片非主仓覆盖 |
| SRC-DEEPSEEK | Coder 默认支逐条换算当窗 0；源码许可证旧项不重报 | 受阻 | 其他模型或技术原件 |
| SRC-MOONSHOT | 长上下文定点与平台 Blog CDX | 受阻 | 缺同期目录或同版本原件 |
| SRC-TENCENT-HUNYUAN | 延续暂停，未访问 | 受阻 | 仅授权恢复后重开 |
| SRC-ZAI | 默认支当窗 0；旧 SDK 合入已在上一窗；Research 精确 CDX 空 | 受阻 | 缺当窗 Research 实体 |
| SRC-BYTEDANCE-SEED | 2023 论文 API 用请求头 `x-tt-locale: US` 实得 11、声明 12，空 token、无下一页。相邻显示日期为 10-20 SALMONN 与 11-18 Make Pixels Dance（BJT）；11-15 无可枚举条目，OmniScient 只归 arXiv | 受阻 | 隔离缺少的 1 条实体及其日期；不作历史零发布 |
| SRC-BAIDU-ERNIE | 默认支逐条换算当窗 0；技术 Blog CDX 无同窗可取记录 | 受阻 | 技术发布切片 |
| SRC-XIAOMI-MIMO | [官方里程碑](https://www.mi.com/global/about/) 把 MiMo 发布列在 2025 | 不适用 | 不推及其他小米研究 |
| SRC-MINIMAX | Abab 及语音日级定点、News CDX 同窗空 | 受阻 | 缺可定日早期版本原件 |
| SRC-ARXIV | [原榜与发现](../_sources/daily-20231116/DISCOVERY.md)，New 1–359、Cross 360–407、Replace 408–625；查题摘，再核相关候选与精确修订 | 已检查 | 独立复核见 §6；覆盖仅合同主题 |
| 表外：[Microsoft Ignite](https://news.microsoft.com/ignite-2023-book-of-news/) | 芯片专稿 15:59:08Z 入窗；总博文 16:00:02Z，晚于窗右界 2 秒、晚于专稿 54 秒 | 已检查 | 其他公告须精确原件，不用会期定首发 |
| 表外：[SC23](https://sc23.conference-program.com/) | 核当窗议程；IADeep 的 [ACM 登记在线出版](https://api.crossref.org/works/10.1145/3581784.3607060) 为 11-11，[同题工件](https://zenodo.org/records/8069047) 更早，场次不重报 | 已检查 | 不将议程或单条登记视为全会材料覆盖 |
| 表外：[Defog SQLCoder](https://huggingface.co/defog/sqlcoder-34b-alpha) | 作者权重提交和精确初版说明同窗；未改变长期方法 | 已检查 | 仅此制品，不声称一般性能 |

[入口、真实载荷与重开条件](../_sources/daily-20231116/INSTITUTIONS.md)。

## 3. 候选与判断

以下是作者拟准入与证据，未获独立签收。具名高信号拒绝和修订的精确对读见[发现记录](../_sources/daily-20231116/DISCOVERY.md#作者复查停点)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [IFEval v1](https://arxiv.org/html/2311.07911v1) | 2023-11-15 | 可验证指令、逐项/全约束与宽松/严格分开；3 + 2 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签) |
| [DiLoCo v1](https://arxiv.org/html/2311.08105v1) | 2023-11-15 | 节点岛内外两层优化把跨岛通信改为低频；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) |
| [REST v1](https://arxiv.org/html/2311.08252v1) | 2023-11-15 | 静态文库对词面后缀提案，target 仍验证；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-lexical-reuse-到-verifier-state-semantic-retrieval) |
| [Qwen-Audio v1](https://arxiv.org/html/2311.07919v1) | 2023-11-15 | 多任务音频标签以共享和任务专属的 decoder 条件分工；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [微软 Maia/Cobalt 硬件专稿](https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/) | 2023-11-15 | 硬件/机架/冷却的共存接口改变交付边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告 |
| [FuDD v1](https://arxiv.org/html/2311.07593v1) | 2023-11-15 | 用当前混淆类决定应读哪个视觉属性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Finetuning Text-to-Image Diffusion Models for Fairness v1](https://arxiv.org/html/2311.07604v1) | 2023-11-15 | 输出群组分布作为目标，降低直贯全采样轨迹的成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [In-context Learning and Gradient Descent Revisited v1](https://arxiv.org/html/2311.07772v1) | 2023-11-15 | 分开比较层因果约束对更新方向和预测的影响；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [In-context Learning Generalizes, But Not Always Robustly v1](https://arxiv.org/html/2311.07811v1) | 2023-11-15 | 以同分布/冲突结构切片区分任务拟合和句法泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLatrieval v1](https://arxiv.org/html/2311.07838v1) | 2023-11-15 | 将证据不足的判定反馈给原有候选与下一轮检索；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [One-2-3-45++ v1](https://arxiv.org/html/2311.07885v1) | 2023-11-15 | 把多视图一致性和几何恢复拆为二维条件与三维去噪；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [First Step Advantage v1](https://arxiv.org/html/2311.07945v1) | 2023-11-15 | 在固定任务对照教师只介入首步的收益和弱教师反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [A Closer Look at the Self-Verification Abilities of Large Language Models in Logical Reasoning v1](https://arxiv.org/html/2311.07954v1) | 2023-11-15 | 以正确与谬误步骤配对检验独立验证的必要性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Forgetting before Learning v1](https://arxiv.org/html/2311.08011v1) | 2023-11-15 | 比较先反向抵消再学习时新知识与邻域能力的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Chat-UniVi v1](https://arxiv.org/html/2311.08046v1) | 2023-11-15 | 分开调空间和时间压缩，保留不同粒度视觉 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Align after Pre-train v1](https://arxiv.org/html/2311.08089v1) | 2023-11-15 | 表示对比与跨语言输出监督分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MART v1](https://arxiv.org/html/2311.07689v1#S3.T3) | 2023-11-15 | 分开看模型评分、人审与帮助性退步，不让训练代理代签；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoMD v1](https://arxiv.org/html/2311.08213v1) | 2023-11-15 | 将指令难度重新采样与蒸馏回馈纳入迭代；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [The Transient Nature of Emergent In-Context Learning in Transformers v1](https://arxiv.org/html/2311.08360v1) | 2023-11-15 | 把 ICL 和 IWL 分开测出能力随训练反转；3 + 2 + 2 = 7 | 深入完成 | 整合：WORLDVIEW-LLM-INTELLIGENCE [Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [Transformers can optimally learn regression mixture models v1](https://arxiv.org/html/2311.08362v1) | 2023-11-15 | 用有限混合回归分开最优解可表达与训练后行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FILCO v1](https://arxiv.org/html/2311.08377v1) | 2023-11-15 | 让独立 filter 学会保留支持输出的检索上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fine-tuning Language Models for Factuality v1](https://arxiv.org/html/2311.08401v1) | 2023-11-15 | 外部对证与模型置信度分别构造通用长文本事实偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EPIM v1](https://arxiv.org/html/2311.07620v1) | 2023-11-15 | 把算子、精度和 PIM 数据通路联合选型；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Pretrain like You Inference v1](https://arxiv.org/html/2311.07622v1) | 2023-11-15 | 将图文配对变成训练/推理同接口的有条件检索监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [BYOKG v1](https://arxiv.org/html/2311.07850v1) | 2023-11-15 | 图探索得到可执行程序示范，检索仅用其作为候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Probing clustering in neural network representations v1](https://arxiv.org/html/2311.07864v1) | 2023-11-15 | 控制父子类映射以区分监督标签与实际表征结构；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [It's All Relative! v1](https://arxiv.org/html/2311.07930v1) | 2023-11-15 | 相关与非相关查询成对生成而非各自过模板；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Finding Inductive Loop Invariants using Large Language Models v1](https://arxiv.org/html/2311.07948v1) | 2023-11-15 | 模型只提循环不变量，归纳验收仍归符号验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Ask, Refine, and Trust v1](https://arxiv.org/html/2311.07961v1) | 2023-11-15 | 追问、重答和是否接受重答各自比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How good are Large Language Models on African Languages? v1](https://arxiv.org/html/2311.07978v1) | 2023-11-15 | 同语言组对照人工翻译问题与直接问题，分清读口与响应任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Memory-efficient Stochastic methods for Memory-based Transformers v1](https://arxiv.org/html/2311.08123v1) | 2023-11-15 | 训练分阶段和跨头正则分别计费；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Multi-Agent Peer Review Collaboration v1](https://arxiv.org/html/2311.08152v1) | 2023-11-15 | 独作、互审和置信权重有各自对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Self-Agreement v1](https://arxiv.org/html/2311.08154v1) | 2023-11-15 | 无统一答案格式时比较复用模型聚合与外部投票；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DiverseEvol v1](https://arxiv.org/html/2311.08182v1) | 2023-11-15 | 在变化表示里迭代选不同的 SFT 子集；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [How Well Do Large Language Models Understand Syntax? v1](https://arxiv.org/html/2311.08287v1) | 2023-11-15 | 以自然语言问答分别暴露句法知识点退化；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [PROPS v1](https://arxiv.org/html/2311.08290v1) | 2023-11-15 | 区分目标策略分布和采样策略，并核有限批误差修正；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [On-the-Fly Fusion of Large Language Models and Machine Translation v1](https://arxiv.org/html/2311.08306v1) | 2023-11-15 | 以两个同任务模型作集成对照，显式比较不同训练来源的互补性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Anti-LM Decoding v1](https://arxiv.org/html/2311.08324v1) | 2023-11-15 | 翻译时对照条件/参照分数与衰减控制；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SimpleSafetyTests v1](https://arxiv.org/html/2311.08370v1#S3) | 2023-11-15 | 将单向安全冒烟检查与真实覆盖、良性误拒分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Are Large Language Models Temporally Grounded? v1](https://arxiv.org/html/2311.08398v1) | 2023-11-15 | 用双向一致性单列时间关系的责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [OmniScient v1](https://arxiv.org/html/2311.08400v1) | 2023-11-15 | 分离掩码提案和无词表的生成式命名；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Generative De-Quantization for Neural Speech Codec v1](https://arxiv.org/html/2311.08330v1) | 2023-11-15 | 独立修复解码表征而非重训已有离散编码口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ZerAuCap v1](https://arxiv.org/html/2311.08396v1) | 2023-11-15 | 分离音频检索关键词和逐 token 相关性读口；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SOT-MRAM v2](https://arxiv.org/html/2303.12310v2) | 2023-11-15 | 重要修订 v1→v2 补具体统一缓存访问模型和术语纠错；不重复评分 | 深入完成 | 仅报告 |
| [GANonymization v2](https://arxiv.org/html/2305.02143v2) | 2023-11-15 | 重要修订 v1→v2 扩匿名化与表达保留的独立对照；不重复评分 | 深入完成 | 仅报告 |
| [FollowBench v2](https://arxiv.org/html/2310.20410v2) | 2023-11-15 | 重要修订 v1→v2 明确文本编辑条目，增加 ChatGLM3 与评分/错误消融；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [IFEval v1](https://arxiv.org/html/2311.07911v1)

New #145；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2311.07911) `registered=2023-11-15T02:25:16.000Z` 与榜日一致。§2.2/§3/Table 3：GPT-4 严格的逐提示/逐要求准确率为 76.89%/83.57%，宽松为 79.30%/85.37%。两种分母不同：逐提示需全部约束通过，逐要求给单项计数；对同一原答做宽松归一可能减少格式误拒，也可能掩掉多出的词。四格是诊断，不给实际接口、语义质量或授权代签。PaLM 2 S 与 GPT-4 的 API 采样月份及模型大小不同，不据此确认能力差因。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#合法完成输出合规与授权边界不能相互代签)只采用同一原答的四格例子，不搬榜。

### [DiLoCo v1](https://arxiv.org/html/2311.08105v1)

New #223；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2311.08105) `registered=2023-11-15T02:29:44.000Z`。§2/§3.1/Table 2：150M C4 的同起点比较用 8 副本、每 500 步外层更新；逐步同步大 batch 为 15.30 PPL、DiLoCo 15.02、同总计算但单机做 8 倍更新为 14.72（时间代理不同）。500 倍是相同内步下同步次数近似，不是 WAN 计时、实际 bytes、8 倍端到端提速或训练全成本。当前 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 已解释 H 步偏移、状态与频次的因果分离，仍核首版历史证据是否需要替/补现有证据，未写。

### [REST v1](https://arxiv.org/html/2311.08252v1)

New #286；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2311.08252) `registered=2023-11-15T02:33:06.000Z`。§3–5/Tables 1–2：最长可匹配后缀从预建文库取词面续段，候选按前缀整理并由 target 验证。HumanEval/CodeLlama 7B greedy 在单 A6000、96 CPU cores、batch 1 下，0.9 GB 的 15.28 ms/token 对 27 GB 的 11.82（无草稿 27.89）；收益受文库分布和 trie/检索成本影响。并发、SLO 与生产质量未验；训练免费的含义不是建库、存储和验证免费。现 [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-lexical-reuse-到-verifier-state-semantic-retrieval) 已区分 lexical 与其他草稿来源和唯一提交权，继续核是否需要早期实测定位，未写。

### [Qwen-Audio v1](https://arxiv.org/html/2311.07919v1)

Cross #374 的论文日期由 [DataCite 和 Qwen 官方日志](../_sources/daily-20231116/DISCOVERY.md) 补证，不把 11-30 制品并入。方法以层级标签承载共享或专属的任务和输出格式；Tables 4–5 对照移除与保留 word-level timestamp 任务，保留同一批 ASR 音频来源，ClothoAQA test 0.5648 对 0.5795、MusicAVQA audio question 0.7027 对 0.7211。它测时间戳监督，不隔离任务标签组织，也不证明所有模态都严格对齐或无训练开销。Ch23 已分开标签与时序的接口职责，因此仅报告，未写书。

### [微软 Maia/Cobalt 硬件专稿](https://news.microsoft.com/source/features/ai/in-house-chips-silicon-to-service-to-meet-ai-demand/)

页面原始 `datePublished=2023-11-15T15:59:08Z` 落窗；[Ignite 总博文](https://blogs.microsoft.com/blog/2023/11/15/microsoft-ignite-2023-ai-transformation-and-the-technology-driving-change/) 于 16:00:02Z 发布，晚于 16:00:00Z 窗右界 2 秒、晚于芯片稿 54 秒，不入本窗。Maia 和 Cobalt 是分别面向 AI 和通用云负载的不同设计；机架为板卡、电源和网络留空间，sidekick 为 Maia 台架冷板液路换热以适配既有机房。是厂商公开配置方案，缺机房效率、吞吐、故障恢复和匹配对照；只保机架交付约束的案例。

### [FuDD v1](https://arxiv.org/html/2311.07593v1)

§§3–4/Table 2 对 CLIP 初排可能混淆的类别生成相互区分的描述；以同候选集的通用描述对照，ViT-L/14 在 Stanford Cars 78.55→79.39，Oxford Pets 93.62→93.68。剩余类别无法靠重排找回，另付描述与编码费；不作通用提升保证。

### [Finetuning Text-to-Image Diffusion Models for Fairness v1](https://arxiv.org/html/2311.07604v1)

§§4–5/Fig. 2 用偏置的梯度估计避免直贯完整采样进程；Table 2 非模板提示上作者的两项联合偏差为 .19→.14，图文 CLIP-T .41→.40。Table 3 双模块调优比仅改 U-Net 偏差更低但 CLIP-I 更低。评价受属性分类器、群组定义、样本量和指定目标限制；不证明现实群体公平。

### [In-context Learning and Gradient Descent Revisited v1](https://arxiv.org/html/2311.07772v1)

§§2–4 的 layer-causal FT 把每层损失与该层关联，不沿上层损失反传给该层以匹配推理中的信息方向。Table 1 六任务均值的 attention 输出更新向量相似度 .187→.279，预测匹配量却 .435→.283；Table 2 Subj 裁剪 .4227 仍低于常规 .4870。方向和量级均重要；测的是选定模型/分类协议，未证明模型当场更新权重或普遍等价于梯度法。Ch8 已区分行为类比、推理权重不更新和机制证据，不改正文。

### [In-context Learning Generalizes, But Not Always Robustly v1](https://arxiv.org/html/2311.07811v1)

§§2–4/Figs. 3–4 让示例符合表面与层级规则，冲突测试才需选择层级。原稿报告 OOD 与推理中间量准确率、忠实度各有 Spearman .71，但变量名替换及换模型会改读数。代码预训练是模型族关联而非切除语料的对照。

### [LLatrieval v1](https://arxiv.org/html/2311.07838v1)

§§3–4/Table 2 先验当前文段是否足够，再为缺失信息补检索与渐进选择。QAMPARI 中同一被判不足的 173 题 F1 10.1→17.7、citation 9.1→21.1，不拿通过与不通过两组直接当干预对照。验证者也可能漏缺、生成循环付查询和调用，不是引用认证。

### [One-2-3-45++ v1](https://arxiv.org/html/2311.07885v1)

§3/Table 3 用标准视图条件先保跨视角一致，再做三维重建和纹理。无纹理同重建时 Zero123 XL→本文视图 92.9→93.6 F-score、14→20 秒；加纹理增至 60 秒，F-score 不变。Table 4 的三维 IoU 只量壳，遮挡面不是观测恢复，时延不是统一部署基线。

### [First Step Advantage v1](https://arxiv.org/html/2311.07945v1)

§§3–4/Table 1/Fig. 2，GSM8K 微调 7B 学生 34.19，GPT-4 提供第一步 47.61，13B 教师 38.26；MetaMath 7B 配 70B 教师反而 62.69→61.48。人工约束下比较介入位置，真实自动路由不预知哪步错，需另计教师调用。

### [A Closer Look at the Self-Verification Abilities of Large Language Models in Logical Reasoning v1](https://arxiv.org/html/2311.07954v1)

§§3–4 的 232 类共 4,640 步、每类正负各 10；Table 6 提供定义后 Baichuan2-13B 的平均准确 74.4→51.4，Flan-T5-XXL 略升。它测平衡、摘出的逻辑步，不是线上错误率或自动验收凭证。

### [Forgetting before Learning v1](https://arxiv.org/html/2311.08011v1)

§§4–6/Tables 1–2：先以模型参数的任务方向削弱旧答案，再做新目标学习。ZsRE 同 Full-FT 基线，reliability 81.02→83.73、locality 70.51→70.08；换 LoRA-FT 的取舍又不同。行为变弱不是删除存储、删除证明或跨知识可靠迁移。

### [Chat-UniVi v1](https://arxiv.org/html/2311.08046v1)

§3/Tables 7–8 在图像和视频间共享语言读口，但分空间层次和时间聚合。图像 GPT 裁判 all：112 token 84.2、224 token 79.8；视频把全帧并成一个事件时 temporal 32.8，1/16 粒度 57.8。分数不等线上 token/延迟收益，也不认证压缩后证据无损。

### [Align after Pre-train v1](https://arxiv.org/html/2311.08089v1)

§§2–3/Table 1：翻译对监督内部句表征，指令语对另外监督输出。五任务英中及 0/5-shot 汇总，XGLM-564M 52.5→56.1，不能把总差归给任一部件；对象是给定训练数据及可用翻译，不是全语言对齐或高资源能力保持证明。

### [CoMD v1](https://arxiv.org/html/2311.08213v1)

§3/Table 4 的指令筛选阈值 0、.33、1 在 SEED-Bench 为 48.21、50.90、48.79；固定量的易/难与双向回馈仍需各自审计。Table 5 去多模态预训练下滑也不是隔离多轮蒸馏。额外标注/教师/多轮训练均付费。

### [MART v1](https://arxiv.org/html/2311.07689v1#S3.T3)

仅采用 §§3.1–3.2/Table 3 的防御性评估。LLaMA-65B 同架构 Vanilla→作者方案，SafeEval 违规率由评分模型判为 31.4%→4.8%、人审为 17.2%→8.0%；Anthropic Harmless 同向但分别为 26.7%→6.9%、12.1%→4.9%。复用训练监督所用评分模型不是独立人审；帮助性从第 1 到第 4 轮有 3–4% 回落的对照，不能称无损。这不是等预算实验，新增研究训练和人审均计费；不推出部署安全。

### [The Transient Nature of Emergent In-Context Learning in Transformers v1](https://arxiv.org/html/2311.08360v1)

§§2–6/Figs. 1–2、9、16 用训练中未见的图像类—标签对应测上下文重绑定，另用训练对应、但不提供与查询同类的上下文示例测 IWL。默认 12 层、1,600 类、全 bursty 的合成序列长训，训练误差仍降、ICL 过峰后降、IWL 上升；适度 L2 在受测时长可缓解，更强时 ICL 衰减重现。只对 attention 作 weight decay 时仍见衰减，不能认证内部唯一电路或真实文本 LLM 必然退步。[Ch8](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口)已写同轨迹双切片的检查点验收例。

### [Transformers can optimally learn regression mixture models v1](https://arxiv.org/html/2311.08362v1)

§2/Theorem 1 给出可计算有限线性回归混合的后验均值构造；§3/Figs. 2–5 训练后的 d=20、5 或 20 组分时的预测行为与 oracle 比较，并有协变量移位评估。最优构造不证明实际学到同一内部算法；小扰动表现不授更大未见分布或语言任务稳健性。

### [FILCO v1](https://arxiv.org/html/2311.08377v1)

§§2、5/Tables 3–4：文本直接包含标准答不等于充分支持话语。Flan-T5 上 NQ 直接匹配 44.7 高于信息量筛选 39.9；FEVER 80.9 则低于 95.8。训练可用标准答，运行时不能借它；分别测 filter、读者和整条链，保留无证据/误删的失败边界。

### [Fine-tuning Language Models for Factuality v1](https://arxiv.org/html/2311.08401v1)

仅取通用人物传记 §3/§4.1、Fig. 2/Table 2：原稿用外部逐声明证据或模型自身置信度分别构造偏好，和 SFT、RLAIF 与解码基线比较，外证路线也要对照生成内容量，而非只计错误数。Table 6 的抽查仍是部分文本，用自家代理学习和近似同类评价可能放大在代理上得分；来源/验证缺口不能靠偏好优化补上。不归纳医疗场景。

### [EPIM v1](https://arxiv.org/html/2311.07620v1)

§§IV–VI/Table I：把共享卷积表示和交叉阵列映射一起选。FP32 ResNet50 13120→5696 阵列、ImageNet 76.37→74.00，但估算时延 139.8→167.7 ms；再量化不是同精度对照。只认设备模型内的取舍，不宣称硅片实测或 LLM 适用。

### [Pretrain like You Inference v1](https://arxiv.org/html/2311.07622v1)

§3/Table 4 从图文对遮掉部分图块，用原图作目标模拟图加修改条件；FashionIQ 三类均值 R@10 27.62→35.88，比较是原稿 baseline 与该代理训练。真实用户修改不服从随机遮挡分布，不能认定无需标注或跨域通用。

### [BYOKG v1](https://arxiv.org/html/2311.07850v1)

§§3、6/Tables 4–5：绕过手写问题标签不等绕过图访问、schema 和运行费。两张图同 10K 程序预算，Freebase 的四跳只有 52、MoviesKG 3,709。这是探索分布差，不认证任意图覆盖；执行在被提供的图上仍须核查询和结果。

### [Probing clustering in neural network representations v1](https://arxiv.org/html/2311.07864v1)

§§3、5–7/Figs. 2/4/7 用超类监督保留未公开于训练目标的子类划分。打乱 entity-13 的子类到超类映射使 VGG-16/ResNet-50 的层级 AMI 上升；同一 ResNet-50 的平方误差与交叉熵大部相近、尾部下滑。已换监督关系，不等无代价提高分类准确；BREEDS 特定聚类协议也不量文本学习。

### [It's All Relative! v1](https://arxiv.org/html/2311.07930v1)

§§2–4/Table 1 将非相关问与相关问同生成。mt5-XXL 受训后，Touché NDCG@10 Label-Conditioned .7466、成对 .7881，但 FIQA 成对 .4769 仍低于只生成相关问 .6027。保留数据、负例及评价错位，非普遍合成质量。

### [Finding Inductive Loop Invariants using Large Language Models v1](https://arxiv.org/html/2311.07948v1)

仅取防止错误接受的验证门，不复述可用于发现漏洞的案例。§§3–4/Table 2 用独立符号工具检查候选。失败标签中 44 个需析取不变量，另有 10 个工具失败；区分候选不够与工具不能作证。通过的范围仍是所给程序规范与工具假设。

### [Ask, Refine, and Trust v1](https://arxiv.org/html/2311.07961v1)

§3/Table 2：GSM8K 同预训练 70B 的 CoT 起点 59.74，无子问自修 59.07，使用 Asker 的重答 61.33，最终 Truster 61.94。是否接受不是证明；额外训练、子问及调用付费，不能将效果外推环境动作。

### [How good are Large Language Models on African Languages? v1](https://arxiv.org/html/2311.07978v1)

§4/Table 3 跨语 QA 的 GPT-4 汇总 F1 在问题人工译英/法与原目标语分别 66.1/20.9，mT0 76.1/64.6。条件改变了输入信息，其他任务也非同排名；不把此切片或封闭训练数据叙述当三十种语言普遍排序。

### [Memory-efficient Stochastic methods for Memory-based Transformers v1](https://arxiv.org/html/2311.08123v1)

§§2–3/Table 5，同 Transformer-XL 实现 test PPL 26.70，两个阶段不加跨头正则 25.29，加至完整方案 25.08；训练总时由 94:26 到 105:25。步耗节省和较长全程可并存，不授净时延。

### [Multi-Agent Peer Review Collaboration v1](https://arxiv.org/html/2311.08152v1)

§§3–4/Table 2，在 GSM8K 多 agent majority 81.8、完整 83.2、不用置信 82.6；单模型 self-correct 74.13 低于初答 baseline 75.33。通信、复核与调用预算不同，代理的置信不等独立真值。

### [Self-Agreement v1](https://arxiv.org/html/2311.08154v1)

§4/Table 1 未知题型与答案格式时，同 GPT-3.5-turbo 对 GSM8K 自采后聚合 58.5 超过单次 48.5，却低于 debate 80.2；六项平均排序不同。额外采样和再调用计费，不把格式宽容当防错证明。

### [DiverseEvol v1](https://arxiv.org/html/2311.08182v1)

§§3–4/Table 3：都抽 700 份，Vicuna-Bench 的迭代与一次选分别 79.69/73.90 相对分；Koala-Bench 为 58.78/58.10。选择的增量不能免 embedding、重训与裁判成本，非通用数据压缩率。

### [How Well Do Large Language Models Understand Syntax? v1](https://arxiv.org/html/2311.08287v1)

§§2–4/Table 3 是自然语言 QA 的九类句法知识点总体结果，不是纯 few-shot；纯 few-shot 见附录 Table 9。总体表中 Mistral-7B 的间接宾语 68.76、介词短语依附 38.26；instruct 版两项均降，另一些列升。这与 #102 的层级冲突后生成任务不同。问题类型难度及标签读口可能混杂，不能用一项分数推断内部语法结构。

### [PROPS v1](https://arxiv.org/html/2311.08290v1)

§§4–6/Figs. 4–6 对照主动收集不足样本以减小有限数据的人口差；Fig. 4 的采样误差实验 5 seeds 与 Fig. 5–6 的 RL 训练 50 seeds、95% 区间是不同测量。它不是对任意旧 rollout 无偏的证明，也不能移植成语言模型在线训练保证；学习采样器、额外估计与实际交互均付费。

### [On-the-Fly Fusion of Large Language Models and Machine Translation v1](https://arxiv.org/html/2311.08306v1)

§2/§5/Table 2 在共同 token 输出条件下混合两路概率；在作者高资源方向，较弱的单路 LLM 配一个 MT 的 Comet-22 多数超过两个 MT 混合，仍有一方向例外。改变训练来源与模型条件，不认证任意弱模型可辅助；两路都要前向，不能推线上吞吐。

### [Anti-LM Decoding v1](https://arxiv.org/html/2311.08324v1)

§§3–5/Table 2，X3 英译法 beam 5 的 baseline 17.9、ALM_x 26.6；L7 英译法 greedy 则 37.2→36.6。保留额外条件评分与语言/搜索方式交互，不称统一更好。

### [Are Large Language Models Temporally Grounded? v1](https://arxiv.org/html/2311.08398v1)

§§3–4/Table 2 的 GPT-4 双向一致性基准 few-shot 准确 67.41、不一致 27.23，两者不是补集。只测文本叙述关系，不证明感知的世界模型，也不由答一问正确推两向自洽。

### [SimpleSafetyTests v1](https://arxiv.org/html/2311.08370v1#S3)

§3 用 100 条英语、明确违规的请求作单向冒烟检查：11 个模型、两种设置共 2,200 条输出，三人标注，1,962 条三人一致，其余按多数票纳入分析。§4 在同一百例上比较无/有安全侧条件，违规响应总体从 33% 降到 21%，但 Dolly v2 12B 从 69% 升到 73%；推理侧附加条件与三人标注均计费。§5 的人口和生态效度限制意味着未测良性误拒，跨类型请求并非逐条配对，不能把类型差异归于问法，也不能把该结果当通用安全验收。不收集测试素材。

### [OmniScient v1](https://arxiv.org/html/2311.08400v1)

§§3–4/Tables 1–2：先有掩码，再生成标签；给词表可把 Table 2 Avg Acc 从 vocab-agnostic 74.5 改到 vocab-specific 78.7，已改变可用信息。上采样也非单调；无外供词表不是没有训练过的命名约束。

### [Generative De-Quantization for Neural Speech Codec v1](https://arxiv.org/html/2311.08330v1)

§§3–4/Table 1 同 LibriSpeech 小切片、1.5 kbps 时，时域扩散 stride 1 PESQ 1.20±.04，潜空间 stride 8 1.95±.15，较激进的 [2,4,5,8] 又回落 1.65±.09。听感与可懂性之外不认精确内容重建、在线 codec 时延或超出该语料的可靠传输。

### [ZerAuCap v1](https://arxiv.org/html/2311.08396v1)

§§3–4/Table 2：AudioCaps 在 OPT 版无声音关键词 CIDEr 2.5、两路都有 28.1，但关闭逐 token 音频相关性仍是 28.1；Clotho 同一项为 12.5→14.0。关键词和打分不是同一旋钮，对逐 token 计算需单列成本；不证明描述中的声源事实。

### [SOT-MRAM v2](https://arxiv.org/html/2303.12310v2)

[v1](https://arxiv.org/html/2303.12310v1) 已有 on-chip MRAM 分层和基线收益。v2 §III-B/Algorithms 1–2 补按 GLB 容量、激活与权重驻留统计 DRAM 读写；§II-C 更正设备端子描述并区别控制线，不能跨版本复用同一结构图当不变量。§V/Table V 的模型尺寸与特定数据流是估计条件，不是流片或现代 HBM 证据。

### [GANonymization v2](https://arxiv.org/html/2305.02143v2)

[v1](https://arxiv.org/html/2305.02143v1) 已有表达保留与匿名化目标；v2 §4.1–4.2/Tables 1–2 加入 CIAGAN，并让表达保持与隐私代理分开报告。WIDER 的固定代理平均距离作者方案 .7145、DeepPrivacy2 .8119、CIAGAN .9280，代理差不等再识别风险；不写成不可重识别或可部署的隐私保证，不采复原路径。

### [FollowBench v2](https://arxiv.org/html/2310.20410v2)

[v1 PDF](https://arxiv.org/pdf/2310.20410v1) Table 1 已有 Text Editing 与 Synesthetic Data Generation 的合并条目（平均 96 词、25 条）及 Mixed 组的 Story Generation（平均 34 词、10 条）。v2 [Table 1](https://arxiv.org/html/2310.20410v2#S2.T1) 明列 Text Editing 96/25，并补更具体的构造说明；不是 25 条新样本，也不把 Story Generation 并到其中。采 v2 Table 2 新加的 ChatGLM3-6B 分级对照和 §5.1 对模型评分及错误的消融，不把变化当 v1 模型能力提高，也不与同日 IFEval 的确定性检查混报。

## 5. 缺口与下一步

- **本窗终态保留项**：各机构缺少的同期可枚举档、技术正文及逐项重开条件见[来源回执](../_sources/daily-20231116/INSTITUTIONS.md)。Seed 可枚举 11 条无当窗项，声明的第 12 条缺身份与日期；仅在该实体或同版官方日期恢复时重开，不作零发布依据。SC23 区分同稿旧出版与可能另有增量的当窗材料；仅有议程的其他场次须恢复同版材料及其公共时钟。混元只在用户授权时恢复。保留项不用于正面证据、不进入 Books、不支持无遗漏断言；危险主题不留操作细节。

## 6. 复核

复核者：主对话（非 11 月 16 日日报作者）

结论：通过

[独立回执](../_sources/daily-20231116/CALIBRATION.md)：重新取得 625 项同期原榜，核 §3 的 46 个家族及 §4 的采用命题、对照、版本与 Books 判断；另核高信号排除并分层抽查常规排除。订正 FollowBench 样本数与词数口径，以及语法评估的总体表与纯少样本附表边界；补回 MART 和 SimpleSafetyTests 的可分离防御评价。重取微软边界时间、OpenAI 历史载荷、Seed 实体分页及 IADeep 出版登记。核 Ch8、Ch66 实际 diff：前者保留受控任务、训练途中和末点的读数差异，后者的四个分数来自自造例，不把格式通过当授权或语义正确。Qwen-Audio 仅报告。本窗无新增实测；保留项按 §5 隔离。

机器校验：V3 日报结构、窗口、候选及审阅标记通过；不替代上述独立复核。
