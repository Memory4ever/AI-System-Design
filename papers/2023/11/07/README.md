# Daily Research — 2023-11-07

**规范：** V3
**窗口：** 2023-11-06 ～ 2023-11-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T18:14:00+08:00

## 1. 结论

共 27 项记录（26 项采用、1 项 RTP 归属保留），包括七项重要修订。AFPQ 与 RTP 的机制均已见于窗前公开项目，只分别审定版论文的额外证据；AFPQ 已补入 Ch49 并通过写后复核，RTP 未写、不算本窗新增。用来源域留类来拟合温度并不等于取得目标域的未知类证据。Yi-34B-200K 只核独立制品，不把配置长度当可靠利用。独立验收与外部保留条件分别见 §6 和 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗内同期 Research 索引](https://web.archive.org/web/20231105192043id_/https://openai.com/research)见旧 GPT-4V/DALL·E 3 系统卡；[DevDay 公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)所述事件的直播 18:00Z 与社区公告 19:01:50Z 都是北京次日。 | 已检查 | 只关闭所恢复索引与具名事件，18:29:20Z 下一份 Research 快照已超窗；DevDay 日级归属交 11-08，若有同文更早的可信捕获再开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 2023-11-05～07 的模型、Agent 与可靠性题名检索。 | 受阻 | 未获取可索引的同期目录，搜索未见可信命中不等于零。 |
| SRC-GOOGLE-AI | [Google Research 官方月档](https://research.google/blog/2023/11/)已核 11-03 与 11-07 相邻记录；[DeepMind 旧出版物入口](https://deepmind.google/research/publications/)的同期精确存档为空。 | 受阻 | 博客子目录不替代 publications 或 DeepMind；有同期可列目录或具名原件再开。 |
| SRC-META-AI | [FAIR ROBBIE 官页](https://ai.meta.com/research/publications/robbie-robust-bias-evaluation-of-large-generative-language-models/)只给日期级 11-06；官页当窗 CDX 空，[OpenReview](https://openreview.net/forum?id=ktzudN7JmJ)与 [arXiv](https://arxiv.org/abs/2311.18140v1)各自均晚于本窗。 | 受阻 | 日期级 FAIR 页不足以限定 BJT；需指向同正文的窗内可读原件或带时区的官方发布。 |
| SRC-QWEN | [Qwen 默认分支当窗](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)两条合一，见 [845dc0847424](https://github.com/QwenLM/Qwen/commit/845dc0847424)：补 ModelScope Int8 链接并整理加载示例，不是量化机制；[Qwen-VL 同参数查询](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)为空。 | 已检查 | 仅关闭已查官方默认分支和现存发布记录，不推出删除/其他分支不存在。 |
| SRC-DEEPSEEK | [Coder 同窗默认分支](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)含 merge 共 10 条，对应 [八个可读 patch](https://github.com/deepseek-ai/DeepSeek-Coder/compare/0f4739607f69%5E...aa162969d898.patch)已核为 README 等文档变更；[DeepSeek-LLM 同窗查询](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)为空。 | 受阻 | 已关闭所列仓差量；旧官网缺同期快照或具名原始发布，不认证其它来源为零。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)同期精确存档无可读条目；[Cookbook 官方仓历史](../_sources/daily-20231107/INSTITUTIONS.md#仓历史补取)补取成功，默认分支窗内无条目。 | 受阻 | 仓范围已关闭；博客需同期可列目录或具名官方正文，不作零发布。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持暂停，本次不访问。 | 受阻 | 用户授权边界，不是网络故障；仅明确解除暂停才恢复，不以未查或暂停表示零。 |
| SRC-ZAI | 补取 [ChatGLM3/CogVLM 官方仓历史及可读差量](../_sources/daily-20231107/INSTITUTIONS.md#仓历史补取)，只核现存默认主线。 | 受阻 | 所见差量不形成新的训练或推理贡献；旧官网无同期可读目录，需历史研究页或具名原件。 |
| SRC-BYTEDANCE-SEED | [2023 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)、[2023 博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)查 US/CN；US 论文现复取 11/11，旧响应为声明 12 实返 11，已见条目不落本日。 | 受阻 | 现接口不追认旧档缺位，不证明同期零发布；只有同期可核目录或具名技术原件才重开。见[来源补查](../_sources/daily-20231107/INSTITUTIONS.md)。 |
| SRC-BAIDU-ERNIE | [ERNIE 官方仓历史](../_sources/daily-20231107/INSTITUTIONS.md#仓历史补取)补取成功，所查默认分支窗内无条目。 | 受阻 | 仓范围已关闭；旧博客仍需同期可读目录或具名技术页。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确首个开源 MiMo 推理模型为 2025-04，并核 [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)。 | 不适用 | 不外推至小米其它模型。 |
| SRC-MINIMAX | [当前研究博客](https://www.minimax.io/blog)和 [MiniMax-M1 作者仓](https://github.com/MiniMax-AI/MiniMax-M1)只提供后期机制；使用目标期 ABAB、语言模型、长上下文题名搜索。 | 受阻 | 不用现有 M1 与博客后来日期断言 2023 日级不存在，待历史官方资料。 |
| SRC-ARXIV | [发现和榜位](../_sources/daily-20231107/DISCOVERY.md)，同期全 CS 原榜 227 New、46 Cross、183 Replace；按 ROADMAP 筛题摘和重要相邻版，实际边界见[作者补查](../_sources/daily-20231107/AUTHOR_RESUME.md)。 | 已检查 | 栏目只证对应 arXiv 事件；具名早发或归属保留见 §5。不主张逐篇审阅或跨平台首发全集。 |
| SRC-OPENREVIEW | 只核具名同稿，已取[精确 note 身份及公开时钟](../_sources/daily-20231107/AUTHOR_RESUME.md#具名早稿和精确版本)；不扫描会议大全。 | 受阻 | 个别 note 的早期附件内容未绑定到公开时钟，或缺公开时钟（RTP）；按确版与证据分别保留。 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | [34B-200K 版本及同期可访问见证](../_sources/daily-20231107/INSTITUTIONS.md#yi-200k-精确制品送非作者校准)落本窗，已有非作者回执；6B-200K 有同日含权重的版本，无同窗独立使用见证。 | 受阻 | 34B 的制品不受 6B 缺口牵连；不能反借 34B 为 6B 定日，需窗内同制品可公开获取的证据。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FAITHSCORE v1](https://arxiv.org/html/2311.01477v1) | 2023-11-06 | 把自由文本的图像事实拆成独立可验证单位，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ComVint v1](https://arxiv.org/pdf/2311.01487v1) | 2023-11-06 | 用多阶段增复杂度而不把样本数量当指令能力，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Divergent Token Metrics v1](https://arxiv.org/html/2311.01544v1) | 2023-11-06 | 在压缩验收中把首个 greedy 分岔与 PPL 区分，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Instruction Distillation v1](https://arxiv.org/html/2311.01555v1) | 2023-11-06 | 离线成对偏好监督换在线逐项打分，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FLAP v1](https://arxiv.org/html/2311.01615v1) | 2023-11-06 | 用不完整音频的对比和重构目标换训练 batch 预算，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RTP v1](https://arxiv.org/html/2311.01635v1) | 2023-11-06 | arXiv v1 有独立的驻留分账与同负载吞吐对照；机制与容量图已证窗前公开；3 + 2 + 2 = 7 | 受阻 | 暂缓：同稿对照的首次公开时间未明，保持已有日期、不入 Books 或本窗正面证据。 |
| [MARRS v1](https://arxiv.org/html/2311.01650v1) | 2023-11-06 | 把便宜的指代检测、实体绑定与 query rewrite 分开，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SAC³ v1](https://arxiv.org/html/2311.01740v1) | 2023-11-06 | 揭示同模型/问法的相关性会令一致性检查漏检，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AFPQ v1](https://arxiv.org/html/2311.01792v1) | 2023-11-06 | 分侧尺度实现窗前已公开，论文补同组质量反侧和短负载延迟对照；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel) 已补保零和实际格式/运行分账。 |
| [Benchmark Leakage v1](https://arxiv.org/html/2311.01964v1) | 2023-11-06 | 对照测试分数可被训练数据来源污染而不意味着能力增强，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ProSG v1](https://arxiv.org/html/2311.01981v1) | 2023-11-06 | 将固定长度状态之外的提示条件转为序列临时低秩权重变化，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Flover v3](https://arxiv.org/html/2305.13484v3) | 2023-11-06 | 重要修订：补硬件调度的同负载对照和退役边界，不重收旧压紧算法；不重复评分 | 深入完成 | 已有覆盖：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md)的每轮成员变化与状态归属。 |
| [Advantage-Induced Policy Alignment v3](https://arxiv.org/html/2306.02231v3) | 2023-11-06 | 重要修订：增加 StackExchange 的训练信号和独立于 reward model 的成对裁判对照；不重复评分 | 深入完成 | 仅报告：比较同源数据上的有限训练和评判条件，不把裁判当独立人评。 |
| [When Do Transformers Shine in RL? v4](https://arxiv.org/html/2307.03864v4) | 2023-11-06 | 重要修订：明确共享序列编码器下 actor 更新应保留哪条梯度；不重复评分 | 深入完成 | 仅报告：推导限定 DDPG 的确定性动作路径，不转写为语言模型 PPO 的更新公式。 |
| [To Stay or Not to Stay in the Pre-train Basin v2](https://arxiv.org/html/2303.03374v2) | 2023-11-06 | 重要修订：从同一已适配点独立分支替换顺序续跑，影响集成和合并的探索范围；不重复评分 | 深入完成 | 仅报告：视觉迁移的受限比较，不支持通用合并配方。 |
| [Blame Game v3](https://arxiv.org/html/2212.09146v3) | 2023-11-06 | 重要修订：增加已知每题检索条数时按 gold 证据齐备度分组的条件结果；不重复评分 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) 已分证据交付、消费和评价人群，不补局部计数为通用诊断。 |
| [MixAlign v2](https://arxiv.org/html/2305.13669v2#S5) | 2023-11-06 | 重要修订：新增无关证据增多时的澄清触发率与触发后问句数对照；不重复评分 | 深入完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md) 将缺规格、触发与用户实际成本分验；保有限样本反侧，不新增策略。 |
| [Universal Domain Adaptation from Foundation Models v2](https://arxiv.org/html/2305.11092v2#S5.SS2) | 2023-11-06 | 重要修订：来源类别留出模拟未知类，代替固定的蒸馏温度；不重复评分 | 深入完成 | 仅报告：限封闭/开放类划分的视觉分类，不以来源域代理确认目标域拒识。 |
| [MetaReVision v1](https://arxiv.org/html/2311.01580v1#S4) | 2023-11-06 | 按组成原语检索构造 support episode，比较未见配对和单属性准确度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch23，任务内适配不等底座从未见过该配对。 |
| [DFKD-T³ v1](https://arxiv.org/html/2311.01689v1#S5) | 2023-11-06 | 任务原训练数据不可用时，以通用语料和教师构造任务监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch27/29，补数据这一特定方案，不称无语料或替代原数据。 |
| [CaRot v1](https://arxiv.org/html/2311.01723v1#S3) | 2023-11-06 | 更新教师的频率能改变域内外校准取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66，不由分类平均或温度缩放签发跨域校准。 |
| [Proto-lm v1](https://arxiv.org/html/2311.01732v1#S5) | 2023-11-06 | 把原型用于分类路径并单测人能否模拟决策；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch5，分类可模拟性不能代开放生成的因果解释。 |
| [CoPriv v1](https://arxiv.org/html/2311.01737v1#S3) | 2023-11-06 | 私有推理中仅计非线性操作会低估准备阶段的卷积通信；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch70，指定 CNN／协议的成本会计反例，不采密码学机制或保密保证。 |
| [TinyFormer v1](https://arxiv.org/html/2311.01759v1#S4) | 2023-11-06 | 同一稀疏模型要用真实可执行布局核 Flash、SRAM 和端到端延迟；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49，固定 MCU 和小型视觉网络的边界。 |
| [HICL v1](https://arxiv.org/pdf/2311.01949v1) | 2023-11-06 | 将运行时 hint 读出和离线示例选择器的训练分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch74，固定示例数不等同调用预算或可溯源证据。 |
| [Language of Prompting v1](https://arxiv.org/html/2311.01967v1#S5) | 2023-11-06 | 用同义改写显示低 PPL 不是统一的提示选择准则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch74，相关性随任务变化，不作语义等效或最佳写法保证。 |
| [Yi-34B-200K 当窗制品](https://huggingface.co/01-ai/Yi-34B-200K/tree/68bff3e3cdbaffc15f7c4b80bcfbb92bc8c67f76) | 2023-11-06 | 权重、索引与位置配置作为独立制品交付，不是改 CLI 截断值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch22 的名义窗口和实际信息利用边界不变，不认证 200K 可靠召回。 |

## 4. 证据与知识整合

### [FAITHSCORE v1](https://arxiv.org/html/2311.01477v1)

§3–4 将答案的描述语句识别、原子事实拆解和图像验证串联。Table 2 在 LLaVA 与 InstructBLIP 答案样本上单独比较 verifier，单项准确率明显随模型换用而变；Table 3 在人标样本上的相关性方向优于词面/对象重叠，Pearson `r=0.482` 对 CLIP-Score `0.198`，不能写成按事实完全一致。代价是外部生成器、视觉 verifier 和人工校准，遗漏事实不等于无错。这里作为多模态评价例，不写算法无条件优于人工。

### [ComVint v1](https://arxiv.org/pdf/2311.01487v1)

§3 Table 2 同相应 backbone 与训练过程比较图注、VQA、视觉推理等来源；低复杂图注可能退步，视觉推理论点在该协议有支持，不足以消去数据来源混杂。§4 用图像标注作输入，经合成、逐步增加难度并校验、改写，代价是更多生成与过滤；§5 的四模型在 MME 和图像子集 SEED-Bench 下比较，不覆盖视频，也不能从原论文结果拆出复杂度的纯因果作用。只保此训练配方案例。

### [Divergent Token Metrics v1](https://arxiv.org/html/2311.01544v1)

§3.4–3.5 区分同一基准轨迹上的 argmax 不一致与生成首次分岔；命题 3.2 的反例表明 PPL 差可任意小，而贪心 token 仍处处不同。§4 的独立组件裁剪和量化敏感性对照用于定位，不证明组件可一起裁或证明速度。上述输出身份是压缩前模型在同 prompt 的 greedy 轨迹，判别可接受语义、随机采样质量和端到端必须另验。作为质量验收实例，不采作者摘要中的分比例宣称。

### [Instruction Distillation v1](https://arxiv.org/html/2311.01555v1)

§3 以 FLAN-T5 复杂成对教师的相对判断生成训练监督，线上用逐文档标量独立排序；节省的是 reranking 的在线重复前向，不是训练/候选召回。§4 图 1 和表格分别看 TREC 的 nDCG@10 与单 query 时延、BEIR 及 ReDial；对同规模 FLAN-T5 的 pointwise、pairwise 与 monoT5 等基线，并没有证明向量建索引、文档更新或端到端检索同期同配置也加速。仅作训练/线上成本换位的局部应用。

### [FLAP v1](https://arxiv.org/html/2311.01615v1)

§3–5 只对保留帧运行 encoder，重构有额外 decoder，语言增广是独立步骤；评估不再 masking。Table 3 的同融合组 7→8（加重构）、7→9（增 batch）、9→10（加文本增强）可以分看；部分不加融合的重构设置 R@1 反退，因此不能用最终 AudioCaps/Clotho 的单个数为 masking 本身归因。保多模态训练的实例，不把训练裁减改写成线上节省。

### [RTP v1](https://arxiv.org/html/2311.01635v1)

§3 与 Figure 1：每卡本地 activation 保持原批分片，参数 shard 每轮发送/接收，反向逆序使梯度归回 owner；in-place 多个具名计算模块 alias 同一存储而各自记录反向，out-of-place 需要额外缓冲才可让发送、接收与计算同时推进。Table 1 是驻留分项，不计 allocator 或通信临时量的普遍下界；Figure 8 是 `local batch=1` 在 8×A100 80GB NVLink 的可运行边界，Figure 9 是 `global batch=8` 对照，不混算。§5.4 以定制 GPT2-500M 在该机比较，作者报告对 DDP 吞吐约低 1.7%–13%；附录 B PCIe V100 与 A100 结果不可合并，未给生产条件。没有跑作者实现，没有以单机试验证明跨机。

独立[日期与书稿核对](../_sources/daily-20231107/BOOKS-REVIEW.md)找到 10-30 的公开推送，原 README、图和通信实现已含权重/梯度轮转及 in-place/out-of-place 容量边界。当前 v1 的驻留分项与吞吐曲线仅保为归属待证记录，不用作本窗正面证据；[Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#参数activation-与-communication)未写入。重开限 §5 的确版时候，不改变该候选现有的 arXiv 事件日期。

### [MARRS v1](https://arxiv.org/html/2311.01650v1)

§2/2.3 中简单检测限制更昂贵的消歧路径，绑定输出保存引用 span 与实体 ID，原 query 与 rewrite 独立可消费，不强制把所有证据拼入文本。§3–4 的 AER/CBR 与 Screen、Conversational、Synthetic 看各自 F1/EM，语义等价的改写不一定 exact match；回溯测试不能支持整体端侧时延或隐私保证。仅作 Ch75 上下文形态的历史实现例。

### [SAC³ v1](https://arxiv.org/html/2311.01740v1)

§§4–6 分开语义等价题目扰动和跨模型一致性；对比温度不同的单模型自一致基线，均有额外调用及判断器。Tables 2–4：平衡集 AUROC 不同于只含正类的固定阈值准确率；Falcon-7B 和 Guanaco-33B 在 Senator Search 的拒答使单独跨模型分支表现弱于问法扰动，开放域两套数据也有方向不一的 verifier 结果。只保共享错误的防御评估认识，不宣传事实验证保证。

### [AFPQ v1](https://arxiv.org/html/2311.01792v1)

§3 Figure 4：直接仿非对称 INT 平移非均匀 FP 网格会挪开零附近密集区；每组分别给正负范围设 scale 保留零位置，与一组 scale+zero-point 比是相同的参数个数，和对称 FP 的单 scale 不同。§4 Table 1 中 7B、g64 的 NF4-asym PPL 与 MMLU 同向小幅改善，70B g64 MMLU 却 69.18→68.93；Table 2 及 GPTQ/AWQ 是另一精度或校准路线。记录反侧，不从单组迁移到其它码本、kernel 或 SLO。作者报告 FasterTransformer 实验，不等于原生硬件支持，未复现。

独立核对发现窗前代码已有同组双尺度；本窗仅采用论文的比较：单 A6000/FasterTransformer、LLaMA2-7B、batch 1、输入 128/输出 20 时，分侧 NF4 为 265.54 ms，对共用尺度 NF4 187.23 ms，FP16 为 415.06 ms，且附录先解码到 FP16 再参与乘法。结论不是原生低位胜利，也不等并发 SLO。`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel)已补实际格式、效果和成本分账；[独立写后通过](../_sources/daily-20231107/BOOKS-REVIEW.md#125-afpq独立-post-通过)。

### [Benchmark Leakage v1](https://arxiv.org/html/2311.01964v1)

只采用防御和评价层：§2 Tables 1–2 的受控对照显示数据隔离失效会使同一基准的分数与训练条件强关联，且任务方向不一。作者的刻意污染设置不是实际训练语料审计，也不能从一个高分判定某个公开模型作弊。仅报告证据链，须分开训练语料谱系与评价集审核；未采可用于操纵结果的步骤、配置或数据。

### [ProSG v1](https://arxiv.org/html/2311.01981v1)

§§3–4 用 prompt 末状态预测低秩临时变动，区别于另存大段 token history；MuSI 的 RWKV-4-0.4B 同微调对照，Table 2 标示准确率由 0.698 变到 0.761，人评只有五人，不对不同 tokenizer 的 PPL 排名。合成梯度模块与每请求状态隔离是额外成本，原作者未核更大模型并发服务。仅报告固定状态的一个辅助分支。

### [Flover v3](https://arxiv.org/html/2305.13484v3)

[v2 §V-C/Algorithm 1、Fig. 6 和 §VI-D](https://arxiv.org/html/2305.13484v2)已有移动少量仍活跃记录来压紧缓冲，减少空洞不是本次新机制。v3 将请求完成后的退役、重排时点和调度进一步写明；§VI-E/Fig. 7 增加 Llama-13B、32 个请求、最大生成 512 token、500 ms 固定到达间隔的调度对读。不把上限当每个请求都生成等长，也不拼旧版吞吐倍率。激活/KV 搬移、执行点同步和状态归属仍须另验；固定到达间隔不代线上尾延迟，保留为旧机制的新比较。

### [Advantage-Induced Policy Alignment v3](https://arxiv.org/html/2306.02231v3)

[v2](https://arxiv.org/html/2306.02231v2)已有 APA 损失和其在线使用条件。v3 §4.1 Figures 1–2、Appendix C.4 新增 StackExchange：奖励曲线由同一训练 reward model 评，KL 相对初始模型；另让 GPT-4 读同题两个输出及数据给出的 chosen response 作成对判决。后者分离了两套评估器，却仍有同来源参考，既非独立人群，步数也不配平 token 量、总算力或 rollout 成本。只留这项区分，不能裁决普遍优于 PPO。

### [When Do Transformers Shine in RL? v4](https://arxiv.org/html/2307.03864v4)

[v3](https://arxiv.org/html/2307.03864v3)已有记忆跨度和归因跨度的实验；v4 Appendix C.1 式 (32)–(39) 新写共享 history encoder 的 DDPG 例。比较相同参数取值下的梯度时，actor loss 会多出 critic 读口的状态输入路径以及 critic 参数的梯度。停的是这些 critic 路径，仍让动作对 Q 的导数回到 actor；critic loss 对共享编码器正常更新，不把整个共享表示冻结。此处仅证该推导的分责，不认证共享和独立编码器优化轨迹等价，也不把 DDPG 动作值直接代换为 PPO 的状态值。

### [To Stay or Not to Stay in the Pre-train Basin v2](https://arxiv.org/html/2303.03374v2)

[v1 Fig. 4](https://arxiv.org/html/2303.03374v1)已有 CIFAR-100C 及监督/自监督前训的相关比较。v2 §5.4 的 StarSSE 从首次微调的同一份权重并行出发，代替上一周期的末端接着走；§6 分开集成预测与参数平均，§7 还在 OOD 上与独立训练的集成比较。两种分支可以有同周期配置，但最优版并不必然配平；并行缩墙钟不省同样比例的总训练。较局部的优点不普遍反转独立深集成的优势，不新增合并规则。

### [Blame Game v3](https://arxiv.org/html/2212.09146v3)

[v2](https://arxiv.org/pdf/2212.09146v2) 已知证据齐全不一定答对；v3 §4.3.3、附录 D.3/[Table 9](https://arxiv.org/html/2212.09146v3#A4.T9) 在 EntailmentBank 340 项、给出各题正确检索条数的控制下，用 F1 阈值 0.5 划分：缺 gold 证据组正确为 54/290，gold 齐组为 17/50。条件频率只显示差异，不能独立归因检索或 reader，也不是另一组 50 项的 oracle 人工核验。可疑的同表 [OpenReview 稿](https://openreview.net/forum?id=1RVUxlrFJZ)公开时钟在窗后，故采用 arXiv Replace 的窄修订，不重报原诊断。

### [MixAlign v2](https://arxiv.org/html/2305.13669v2#S5)

[v1](https://arxiv.org/html/2305.13669v1#S4) 已有 FuzzyQA、模型先对齐候选约束和请求用户澄清，修订不重收机制。v2 §5.2–5.3/Figs. 5–6 在 1,173 个表格样本上区分是否触发用户问询与触发后的问题数：随着无关 grounding 增多，两项都上升；触发后均数为 1.08–1.19，不是每条请求的成本。去掉用户侧或隐式对齐的消融是不同控制；条件数不能当真人耗时、质量保障或通用澄清阈值。Ch74 已分开缺规格、实际问询和结果，Ch76 区分补检与澄清，不再造重复分支。

### [Universal Domain Adaptation from Foundation Models v2](https://arxiv.org/html/2305.11092v2#S5.SS2)

[v1 §5.1](https://arxiv.org/html/2305.11092v1#S5.SS1)已有 CLIP logit 蒸馏、固定温度和按熵判断未知类。v2 §5.2 将来源类别拆分，留一组模拟未知类并学习温度；不等于有目标未知类标签。Table 6 以 VisDA (6/3) 为例，去掉 OOD 校准项与完整方案的 H-score 是 78.86 与 84.73；但去掉 IID 或 NLL 项的平均 UCR 和完整方案在表中均为 87.28，不能通报为所有指标都提升。只取学习温度及分类/拒识分开验的对照，不把来源域留类当生产目标域校准证明。已对现有 Ch66 的留出与部署校准边界，只作有限历史对照，不另写 Books。日期及新增排除见[原件核验](../_sources/daily-20231107/FINAL-CHECK.md)。

### [MetaReVision v1](https://arxiv.org/html/2311.01580v1#S4)

§§3–4 用按原语取回的样本构造适配 episode。Table 1 的 CompCOCO/VLBERT 未见配对中，不检索的 MAML、普通 Top 4、diverse 4 分别为 9.03%、11.15%、13.50%，对象准确率不等比例改善。拆分的是本任务的配对，不能证明底座预训练没见过；每个 episode 还要取 support 与调整模型，不等只检索免训练。

### [DFKD-T³ v1](https://arxiv.org/html/2311.01689v1#S5)

§§3–5 把通用语料转成教师可监督的任务数据。Tables 1–2 的 CoLA 在同用 Wiki 的对照中 MCC 从 22.73 到 35.66，仍低于有原训练数据的 Vanilla KD 44.21；原表对某标准差写法有差，只采点估计。通用语料、教师调用和目标任务描述仍是前提，不把缺原数据写成完全无数据或普遍替代真实分布。

### [CaRot v1](https://arxiv.org/html/2311.01723v1#S3)

§§3–4/Table 2 的视觉分类对照，把教师更新间隔从 500 延到 1000，OOD accuracy .6197→.6266、ECE .1093→.0781，域内 ECE 却 .0395→.0511。事后温度缩放另列，不能用准确率替代置信度回归，也不将单组更新频率外推成普遍部署策略。

### [Proto-lm v1](https://arxiv.org/html/2311.01732v1#S5)

分类头实际消费原型；§5/Table 1 的 BERT-base MNLI 为 84.0 对 84.6，说明增加可检查路径并不一定提高任务分。Table 2 的 SST-2 三名标注者看原型推断模型决策 90.0%，LIME 为 87.3%。这量的是人对输出的可模拟性，不验证每个候选原型都在因果上必要，也不认证开放生成。

### [CoPriv v1](https://arxiv.org/html/2311.01737v1#S3)

§3/Fig.1 在论文指定的 ResNet-18/私有推理基线中，预处理卷积超过通信的 95%。非线性计数只能作局部指标，不能替代线上、离线和端到端三笔预算；只采用这一个测量反例，不分析密码学内部、不迁移到 LLM，也不推断任意保密强度或吞吐。

### [TinyFormer v1](https://arxiv.org/html/2311.01759v1#S4)

§IV/Fig.11 在 STM32F746 上比较同一稀疏模型的两种实现，模型形状、索引解码、Flash/SRAM 和真正跳过的操作共同决定可行性；局部算子倍率不等全模型延迟。正文两个计时段的约 3.9 秒和 3.8 秒不拼成同一精确点，不外推云端吞吐。

### [HICL v1](https://arxiv.org/pdf/2311.01949v1)

§2 分开运行时从示例读 hint 与离线用 hint 定位可用示例的选例训练。Table 1 同为五示例、GPT-3.5/DPR，平均 EM 49.22→51.44；Table 2 的 HER 是另一个检索变化。相同示例数不等全调用费，hint 是生成条件，不增授事实证据或引用权威。

### [Language of Prompting v1](https://arxiv.org/html/2311.01967v1#S5)

§5/Table 5 在同一 LLaMA-30B 上，选定语法／措辞改写族的 PPL 与准确率 Spearman 相关，SST 为 .23、IMDB 为 -.17。方向不能跨任务搬用，也不能从一组相关性推出语言结构无关。仅保留对“按低 PPL 选提示”的经验反证。

### [Yi-34B-200K 当窗制品](https://huggingface.co/01-ai/Yi-34B-200K/tree/68bff3e3cdbaffc15f7c4b80bcfbb92bc8c67f76)

确版七片权重、索引、tokenizer 与 `max_position_embeddings=200000`、`rope_theta=5000000.0` 的配置共同构成制品。两个窗内可公开读取见证和旧卡日期冲突均保留；采用的是 11-06 可公开取得的制品事件，不主张精确首发小时。没有 200K 可靠利用率、费用或 SLO 的同配置证据，不能借 34B 给 6B 定日。[原件及非作者回执](../_sources/daily-20231107/CALIBRATION.md#日期与家族改判)。

MetaReVision 至 Yi-34B-200K 九项复用[第二批准入及证据回执](../_sources/daily-20231107/CALIBRATION.md#第二批确版校准)；Blame Game 的既有正文对读与新日期判断分开复核；MixAlign 新版差额为作者新证据。

## 5. 缺口与下一步

- 下列为本窗终态保留项：不用于正面证据，不进入 Books，不支持无遗漏断言，取得指定原件才定点重开。
- [#348 Distill Gold](../_sources/daily-20231107/FINAL-CHECK.md#主对话新增项独立回执)有窗前公开且后来编辑的 note，旧附件无法绑定公开时点。只接受能绑定当时读者可见性的 B.2 附件，或有时钟的同对照原件。不以 note 的编辑时间推断附件何时换过。
- [#344 LLMDet](../_sources/daily-20231107/FINAL-CHECK.md#主对话新增项独立回执)防御评价 Table 3 两版时长不同，未能绑定改动和同构型重测。只凭作者的同配置重测及明确变更记录重开防御效率，不采用归因或规避方法。
- 早稿与边界：[具名时钟及精确重开表](../_sources/daily-20231107/AUTHOR_RESUME.md#具名早稿和精确版本)。#34/#37 的已知机制及 #328 的 BIRD 表不重计。#168、#118、#128、#133、#206、#327 的同题 note 已证早公开，只在拿到可绑定旧稿的对应表、定理或附录后重开差额；不作本窗候选、Books 或覆盖断言。#115 的旧机制已证公开，只剩[具体评测差额](../_sources/daily-20231107/AUTHOR_RESUME.md#pptc-的旧制品与评测差额)。有用的确版证据和排除回执保留；危险主题只作非操作性抽核。
- 机构与制品：[具体入口、响应和重开条件](../_sources/daily-20231107/INSTITUTIONS.md)。所查仓历史与当前目录切片不认证旧站零发布。Yi-6B-200K 仅缺本窗可公开取得同制品的见证；ROBBIE 仅缺同正文可信北京时间归属。两项均不纳候选，不影响已采用的 Yi-34B-200K。
- Books：Ch49 的 AFPQ 既有实际写入已通过[独立写后](../_sources/daily-20231107/BOOKS-REVIEW.md)，本轮无写入。RTP Ch37 已有写前定点回执；仅在拿到 `csbLkdJbDA` 当时对公众可见的确版和时钟，或含同一驻留分账及同负载吞吐对照的可验证同期正文时重开。届时协调 Ch37 的 AxoNN 段后窄增量，不另写旧机制，不预签写后。
- 窗外线索：DevDay 主旨暨已具时钟公开事件对应北京时间 11-07，交 11-08 Daily；不因公告页美国当地日期扩大本窗。

## 6. 复核

复核者：Codex / root（旧稿、来源和分层抽检）；Pascal（主对话新增的七项判断）；沿用原各批复核者及 AFPQ 非写入者回执。

结论：通过

检查范围是北京时间 11-06 的 227 New、46 Cross、183 Replace 所涉主题筛选，而非逐篇审阅。合并[既有三批复核](../_sources/daily-20231107/CALIBRATION.md)、[旧稿复核及来源抽检](../_sources/daily-20231107/FINAL-CHECK.md#非本日作者的已有稿件复核)与[新增回执](../_sources/daily-20231107/FINAL-CHECK.md#主对话新增项独立回执)，覆盖 26 项采用的日期、必要证据与 Books 判断及 RTP 的隔离。复查 Ch49 的 AFPQ 实稿；未以待定的 RTP 修改 Ch37。#348 收窄为 note 已后改但旧附件未绑定时钟；#344 记下耗时异动但不作性能增量。

抽检原榜新稿 #197、Cross #231/#254/#267 和相邻版 #328/#338/#344/#348/#424/#425，覆盖专用应用、定理限定、重复和重要修订信号；来源抽检 DevDay 时区、Qwen/DeepSeek 文档差分与 Seed 当前 11/11。未全读未入选条目的附件、未复现基准，也不把 §5 所列外部缺件视为通过。V3 结构校验通过。
