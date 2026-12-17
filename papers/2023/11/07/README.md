# Daily Research — 2023-11-07

**规范：** V3
**窗口：** 2023-11-06 ～ 2023-11-06
**状态：** 进行中
**Books：** 纳入本次
**检查时间：** 2026-12-11T10:50:22+08:00

## 1. 结论

首批非作者已校准拟准入和代表性排除。此稿目前保留 15 项记录，含四项重要修订与 RTP 的归属保留，不把后者当本窗新增。RTP 区分固定本地激活与轮转权重的驻留副本；AFPQ 的论文对照把保零的两侧缩放与效果、代价分开，已补入 Ch49 并通过写后复核。二者的机制均在窗前见于公开项目，不能宣称本窗首次发明。其他来源及整日复核继续。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗内同期 Research 索引](https://web.archive.org/web/20231105192043id_/https://openai.com/research)见旧 GPT-4V/DALL·E 3 系统卡；[DevDay 公告](https://openai.com/index/new-models-and-developer-products-announced-at-devday/)所述事件的直播 18:00Z 与社区公告 19:01:50Z 都是北京次日。 | 已检查 | 只关闭所恢复索引与具名事件，18:29:20Z 下一份 Research 快照已超窗；DevDay 日级归属交 11-08，若有同文更早的可信捕获再开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 2023-11-05～07 的模型、Agent 与可靠性题名检索。 | 受阻 | 未获取可索引的同期目录，搜索未见可信命中不等于零。 |
| SRC-GOOGLE-AI | [Google Research 官方月档](https://research.google/blog/2023/11/)题名自 11-22 至 11-01，11-07 与 11-03 之间无日期条目；另对 DeepMind/Research 具名原始论文主题检索。 | 未完成 | 博客子目录不是 Google Research publications 和 DeepMind 的全集，仍需日级题名或原始档案。 |
| SRC-META-AI | [FAIR ROBBIE 官页](https://ai.meta.com/research/publications/robbie-robust-bias-evaluation-of-large-generative-language-models/)标 11-06，指向作者 PDF；[arXiv 2311.18140](https://arxiv.org/abs/2311.18140v1)是更晚通道；该官页当窗 CDX 200 空。 | 受阻 | 日期级 FAIR 页与 arXiv 不足以限定北京时间首次公开；核同期稿公开捕获、会议/制品日期。 |
| SRC-QWEN | [Qwen 默认分支当窗](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)两条合一，见 [845dc0847424](https://github.com/QwenLM/Qwen/commit/845dc0847424)：补 ModelScope Int8 链接并整理加载示例，不是量化机制；[Qwen-VL 同参数查询](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)为空。 | 已检查 | 仅关闭已查官方默认分支和现存发布记录，不推出删除/其他分支不存在。 |
| SRC-DEEPSEEK | [Coder 同窗默认分支](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)含 merge 共 10 条，对应 [八个可读 patch](https://github.com/deepseek-ai/DeepSeek-Coder/compare/0f4739607f69%5E...aa162969d898.patch)已核为 README 等文档变更；[DeepSeek-LLM 同窗查询](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)为空。 | 未完成 | 仓差量未见新训练机制，但需当窗旧官网或具名原始发布，不认证其它来源为零。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[Moonshot Cookbook 当窗分支](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)。 | 未完成 | 仓接口限流；待复取官方提交或具名同期文章。 |
| SRC-TENCENT-HUNYUAN | 按用户指令保持暂停，本次不访问。 | 受阻 | 用户授权边界，不是网络故障；仅明确解除暂停才恢复，不以未查或暂停表示零。 |
| SRC-ZAI | [ChatGLM3](https://github.com/zai-org/ChatGLM3)、[CogVLM](https://github.com/zai-org/CogVLM) 默认分支的同窗接口尝试。 | 未完成 | ChatGLM3 限流、CogVLM TLS 失败，继续按官方正文或具名版本复取。 |
| SRC-BYTEDANCE-SEED | [2023 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)、[2023 博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true)，均 `x-tt-locale: US`；论文目录声明 12 实返 11，博客声明 0，均无下一页；具名条目日期无 11-06。 | 受阻 | 至少一项目录基数与实体数不符，当前博客不证明同期无发布；需补 CN/历史捕获或具名原件。 |
| SRC-BAIDU-ERNIE | [ERNIE 当窗默认分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-11-05T16:00:00Z&until=2023-11-06T15:59:59Z&per_page=100)。 | 未完成 | API 限流，待官方博客年月记录、仓历史或同期技术页。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确首个开源 MiMo 推理模型为 2025-04，并核 [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)。 | 不适用 | 不外推至小米其它模型。 |
| SRC-MINIMAX | [当前研究博客](https://www.minimax.io/blog)和 [MiniMax-M1 作者仓](https://github.com/MiniMax-AI/MiniMax-M1)只提供后期机制；使用目标期 ABAB、语言模型、长上下文题名搜索。 | 受阻 | 不用现有 M1 与博客后来日期断言 2023 日级不存在，待历史官方资料。 |
| SRC-ARXIV | [发现和榜位](../_sources/daily-20231107/DISCOVERY.md)，同期全 CS 原榜 227 New、46 Cross、183 Replace；只定点审 ROADMAP 相关主题。 | 未完成 | 首批已独立校准，下轮命中、早发和要紧修订另见 §5。 |
| SRC-OPENREVIEW | 仅核具体早公开信号：[8ZveVHfmIE](https://openreview.net/forum?id=8ZveVHfmIE)、[RtDok9eS3s](https://openreview.net/forum?id=RtDok9eS3s)、[RTP 具名稿](https://openreview.net/pdf?id=csbLkdJbDA)，不扫描会议大全。 | 受阻 | 前两项确版公开原件/权限时钟不可得。后者可读稿标明 arXiv v1，同现有论文不重复计。 |
| 表外：[01.AI](https://github.com/01-ai/Yi) | [34B-200K 版本及同期可访问见证](../_sources/daily-20231107/INSTITUTIONS.md#yi-200k-精确制品送非作者校准)均落本窗；6B-200K 有同日含权重的版本，无同窗第三方使用见证。 | 未完成 | 待交叉校准制品增量，有关长上下文实际能力的证据仍缺；不能用 34B 的见证确定 6B 公开日。 |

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

## 5. 缺口与下一步

- 首批日期保留：[Shallow Transformers v1](https://arxiv.org/html/2311.01575v1) 和 [Simplifying Transformer Blocks v1](https://arxiv.org/html/2311.01906v1)。arXiv New 日期已核；[独立校准](../_sources/daily-20231107/CALIBRATION.md#定点日期疑点)发现 NeurIPS 和 ICLR 具名匿名稿疑点，官方论坛及 API 触发访问挑战。需同一论坛的首次公开正文与权限时钟，或同期可证日的原稿捕获；若早于窗且同贡献，只保留实质差异，不作为当窗新稿或 Books 证据。
- 原榜第二轮：见[拟准入和代表排除](../_sources/daily-20231107/DISCOVERY.md#第二批题摘与日期校准交接)与[第二批确版证据](../_sources/daily-20231107/SECOND_EVIDENCE.md)。#118、#128 已恢复精确 v1，待判具名 NeurIPS 原稿的公开日期和同内容。#339/#352/#368/#319 按[独立回执](../_sources/daily-20231107/CALIBRATION.md#replace-与-books-写前判断)入表；Flover 的旧压紧及 Pre-train Basin 的旧 OOD 分组排除重计。#322 的旧机制不入；#305 尚缺同稿早公开归属，见[修订停点](../_sources/daily-20231107/REVISION_REVIEW.md)。危险主题只作非操作性抽核。
- 机构重点待办：见[机构与具名制品补查](../_sources/daily-20231107/INSTITUTIONS.md)，含各同期 exact CDX、源限制与具体重开条件。Yi-34B-200K 交独立校准；Yi-6B-200K 与 ROBBIE 缺具体可公开证据，不纳候选，待具时钟的同制品/正文。不能以 CDX 空或访问受限写零。
- Books：Ch49 的 AFPQ 实际写入已通过[独立写后](../_sources/daily-20231107/BOOKS-REVIEW.md)。RTP 的机制和容量图明确是窗前，不写；仅在拿到具名论坛 `csbLkdJbDA` 当时对公众可见的确版与日期，或含同一驻留/吞吐对照的可验证同期正文时，重开其论文证据的归属和 Ch37 决定。
- 窗外线索：DevDay 主旨暨已具时钟公开事件对应北京时间 11-07，交 11-08 Daily；不因公告页美国当地日期扩大本窗。

## 6. 复核

独立[首批、第二批和修订定点回执](../_sources/daily-20231107/CALIBRATION.md)已存；四项修订已据此落稿，AFPQ 的实际书段也已独立通过写后。剩余准入、日期及来源处置仍需非作者核验；不签整日。
