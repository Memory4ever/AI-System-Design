# Daily Research — 2023-09-19

**规范：** V3
**窗口：** 2023-09-18 ～ 2023-09-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:01:59+08:00

## 1. 结论

29 个唯一材料家族均已完成相应证据审阅与 Books 判断，Ch7、Ch28、Ch38、Ch48 四处窄差额通过写后独立复核。SAE 只计早稿之外的干预差额；摘要续训和 GAN 微调都保留有收益也有退化的原始对照，不提升为通用决策。arXiv 原始三栏和部分机构日档仍缺，不把定点补查写成全覆盖。

## 2. 来源覆盖

北京时间 09-18 对应 UTC `[2023-09-17T16:00Z, 2023-09-18T16:00Z)`。[实际查询、结果与停点](../_sources/daily-20230919/DISCOVERY.md)记录原字段及排除依据。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [作者 RSS](https://openai.com/news/rss.xml)实读 1,470 条，日期转 BJT；相邻 09-13、09-19 均在窗外。 | 已检查 | 只覆盖现存发行档。 |
| SRC-ANTHROPIC | 实取 [09-13 Research](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research) 和 [后补 News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)；后者刊日从 09-14 跳到 09-19。 | 已检查 | 限所恢复 Research 基线及后补作者刊目，不外推站外。 |
| SRC-GOOGLE-AI | [月档](https://research.google/blog/2023/09/)跨 09-15/21，DeepMind 第 9 页跨 09-11/19；09-22 历史 Publications 资产已恢复，2023 条目只有年份。Sparse scaling 由当窗 arXiv v1 的署名与公告补入。 | 受阻 | 缺可定日的 Publications 作者刊目；年份资产和选编目录不能宣告日级无遗漏。 |
| SRC-META-AI | 出版第 24 页跨 09-12/19、Code Llama-7B 主支无当窗提交；系统补检另取 [Folding Attention v1](https://arxiv.org/pdf/2309.07988v1)，首页明确 Meta AI，和 arXiv 合并。 | 已检查 | 栏内无刊项不等于没有作者研究，不外推其它分支。 |
| SRC-QWEN | Qwen/Qwen-VL 作者更新史跨 09-12/25；[Qwen-7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)与 [Qwen-VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)当前主支实得 30/50 条，本窗无提交。 | 已检查 | 限两种发行史和具名分支，不推其他分支或渠道。 |
| SRC-DEEPSEEK | 对 [官方域](https://www.deepseek.com/)按目标日查近邻，最近档为 11-07。 | 受阻 | 缺同期作者目录或确版作者发布，近邻非负证。 |
| SRC-MOONSHOT | 对 [早期 Kimi 域](https://kimi.moonshot.cn/)按目标日查近邻，只得到 12-09。 | 受阻 | 缺同期研究目录或可定日作者制品。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅授权方可以恢复。 |
| SRC-ZAI | [ChatGLM2-6B 主支](https://huggingface.co/api/models/THUDM/chatglm2-6b/commits/main)实取 50 条，目标日为零；Research 近邻为 2026-06。 | 受阻 | 具名分支已核，仍缺独立的同期研究目录，空分支不替研究档。 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文筛选](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)实读 11/11（最近 09-09、10-20）；研究、模型博客最早分别为 2025-02-12、2025-01-20。另核字节 AI Lab 署名的翻译质量估计论文线索。 | 受阻 | 当代维护目录与旧 AI Lab 研究壳可区分；缺 2023-09-18 旧站目录或同期作者资产。所核切片无本日可采用技术项，不作机构零发布判定。 |
| SRC-BAIDU-ERNIE | [Baidu Research 出版档](https://web.archive.org/web/20230906031959id_/http://research.baidu.com/Publications)实读 35 条 2023 年项，但无统一日字段；[PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-09-17&until=2023-09-19)本窗 9 条提交；[Baidu 联署 GAN 论文](https://link.springer.com/chapter/10.1007/978-3-031-43424-2_18)由出版方标记 09-18 首次上线。 | 受阻 | 代码提交、论文出版与文心／千帆产品发布分轨。仍缺当日模型或平台版本原件；具名命中及处置见来源记录。 |
| SRC-XIAOMI-MIMO | [厂商报告 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅限注册表所指的 MiMo。 |
| SRC-MINIMAX | [中文 Blog](https://www.minimaxi.com/blog)目标日的近邻是 2026-06。 | 受阻 | 缺同期原站档或具名作者发布，不作无发行证明。 |
| SRC-ARXIV | 09-16 回放 New/Cross/Replace 都是 Fri 15 Sep。补取四组 Atom 主题（19、42、20、2 条，有重合），[DataCite 当窗登记](../_sources/daily-20230919/DISCOVERY.md#当窗-doi-登记补检)读至 683/683 个唯一 arXiv DOI，系发现集而非候选数。[具名线索](../_sources/daily-20230919/DISCOVERY.md#定点补检多主题与四条推荐线索)的可处理项目已获处置。 | 受阻 | 尚缺 Mon 18 Sep 三栏原件，尤其 Cross 与 Replace 日期/类型；DOI 登记、提交和 v1 不能还原这些栏目。 |
| 补检：[Hugging Face Daily Papers](https://huggingface.co/papers?date=2023-09-18) | 社区推荐页 09-18 的 7 条读至下一日导航，3 条与旧候选同家族，4 条回原始 v1 与精确 DOI。 | 已检查 | 推荐及页面标示的提交口径均不用于定公告日或推断全站覆盖。 |

## 3. 候选与判断

日期按 §2 和 [DOI 证据](../_sources/daily-20230919/DISCOVERY.md#具名公告日期)。证据与 Books 分开判定；下表的处理不代替整日验收。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Draft & Verify v1](https://arxiv.org/html/2309.08168v1) | 2023-09-18 | 用目标模型跳层起草，完整目标模型仍验证，改变额外模型常驻与起草计算的取舍；2 + 3 + 2 = 7。 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 Drafter 的演进](../../../../books/part-05-inference-system/48-speculative-decoding.md#drafter-的演进从辅助模型到受治理的-serving-artifact)，注明同权重不重训与原模型验证的区别。 |
| [Headless Language Models v1](https://arxiv.org/html/2309.08351v1) | 2023-09-18 | 改用对比式 embedding 训练目标，拆开预训中全词表投影的开销与推理时输出需要；2 + 2 + 2 = 6。 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 目标扩展与训练计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)，区分改变目标与等价加速，保留词表读出依赖。 |
| [Scaling Laws for Sparsely-Connected Foundation Models v1](https://arxiv.org/html/2309.08520v1) | 2023-09-18 | 固定非零参数与训练预算来比较稀疏度，而非仅按原稠密参数比模型；2 + 2 + 3 = 7。 | 深入完成 | 整合：`WORLDVIEW-SCALING-LAW` [Ch7 预算与静态稀疏](../../../../books/part-01-worldview/07-scaling-law.md#架构稀疏性与后训练改变边界)，区分拟合对象、训练起点与实际执行成本；写后通过。 |
| [When do Generative Query and Document Expansions Fail? v1](https://arxiv.org/html/2309.08541v1) | 2023-09-18 | 在不同强度检索器与分布变化上比较扩写的反侧，改变默认开启扩写的判断；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 分层消融](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)；同检索器的强弱分布与长 query 例外留为历史对照。 |
| [Sparse Autoencoders v1](https://arxiv.org/html/2309.08600v1) | 2023-09-18 | 重要修订：保留相对早期作者稿的 Pythia-410M 方向干预与对照，不重复评分。 | 深入完成 | 仅报告：任务局部干预不增补普遍解释、去偏或安全保证。 |
| [HiP v1](https://arxiv.org/html/2309.08587v1) | 2023-09-18 | 校验语言子目标与当前观察相容，再预测视频和推导动作，区别于单次语言分解；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：仿真条件下的规划接口替代，不改上机验证要求。 |
| [SECToR v1](https://arxiv.org/pdf/2309.08589v1) | 2023-09-18 | 逐级增长难度时用可检验任务不变量限制错误自标注的滚动积累；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：依赖加法结构、初始监督和自生成过滤，不改开放域监督规范。 |
| [Folding Attention v1](https://arxiv.org/pdf/2309.07988v1) | 2023-09-18 | 短块流式 ASR 把通道折成较窄子 token，改变权重容量、注意力打分和运行时开销的权衡；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：端侧模型重训与功耗估算的局部证据，不推长窗或 GPU 服务。 |
| [EvoPrompt v1](https://arxiv.org/html/2309.08532v1) | 2023-09-18 | API 不暴露梯度时由模型提出离散 prompt 变体，由外部开发集选优；差分式突变保留共有片段，改变搜索空间；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74 候选与选择分责](../../../../books/part-07-agent/74-prompt.md#文字反馈与候选选择是不同收益来源)，开发集同一不等总成本相同。 |
| [Replacing softmax with ReLU v1](https://arxiv.org/html/2309.08586v1) | 2023-09-18 | 用逐元素 ReLU 和长度缩放替代跨 key 的 softmax 归一，暴露新的并行与精度取舍；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 跨位置归一的义务](../../../../books/part-02-model/14-self-attention.md#归一化决定质量去向也限制-no-op)已有不归一化与长度适配的边界；ViT 例不更新通用选型。 |
| [Re-AudioLDM v1](https://arxiv.org/pdf/2309.08051v1) | 2023-09-18 | 将 (文本、声音) 配对样本用作去噪条件，而非只扩大语料，把长尾质量与外部索引覆盖联系起来；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：本例的索引包含全库，不能仅凭结果签发同源片段排除或干净部署增益。 |
| [ViewNeTI v1](https://arxiv.org/pdf/2309.07986v1) | 2023-09-18 | 把相机参数映射成随去噪层／时步改变的条件，另学习场景表示；以少量带姿态示例适配冻结扩散模型；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 相机条件与几何消费者](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#相机控制从条件支持走向几何消费者)已分可控视图和可消费几何；不写重复例。 |
| [Oobleck v1](https://arxiv.org/html/2309.08125v1) | 2023-09-18 | 以异构 PP 模板和存活副本重组拓扑，不必恒从远端 checkpoint 读取；改变故障后资源可用性与恢复成本；2 + 3 + 2 = 7。 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 故障恢复](../../../../books/part-04-training-system/38-pipeline-parallel.md#checkpoint-与-failure)，区分旧映射局部接续与换模板恢复；写后通过。 |
| [Few-shot NMT v1](https://arxiv.org/html/2309.08590v1) | 2023-09-18 | 在源与 decoder 前缀加入对齐示范后，区分得分提升与空输出失败；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch66 的输出有效性与质量分账，本例不推广为一般 ICL 收益。 |
| [Multilingual MAML-Align v1](https://arxiv.org/html/2309.08185v1) | 2023-09-18 | 以单语到双语 teacher 支持双语到多语 student，量出多语、单语目标可能反向；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch76 负责按语言和任务切片验收检索，不将少量增益写成默认训练或共享 tokenizer 条件。 |
| [LASER v1](https://arxiv.org/pdf/2309.08172v1) | 2023-09-18 | 把可执行动作限制在当前可观察交互状态，并独立比较用尽预算的备选；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch79 已分状态构造、可行动作与独立提交验证；模拟 WebShop 回退不等外部动作撤销。 |
| [VERSE v1](https://arxiv.org/pdf/2309.08227v1) | 2023-09-18 | 在同一数据流协议下分开当前样本虚拟更新、回放和 EMA 教师，比较输入顺序与驻留代价；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch27/28 的重放与优化；小型视觉流只验证受测历史—当前权衡。 |
| [Merge Conflicts v1](https://arxiv.org/html/2309.08594v1) | 2023-09-18 | 在可重复取得的模型原答案链上控制外部干扰位置，再缩短交互轮数检验解释是否稳定；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch66/76 分开证据真实性与回答变化；只采用被动评测边界，不采诱导做法。 |
| [LLM Self-Assessment v1](https://arxiv.org/html/2309.08163v1) | 2023-09-18 | 同模型的量表结果随题目提示和选项顺序变动，须先检查量尺是否稳定；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch66 已将题项、编码、呈现顺序和独立行为预测分开验收，不新增人格解释。 |
| [Reward Engineering for Semi-structured Explanation v1](https://arxiv.org/pdf/2309.08347v1) | 2023-09-18 | 将结构评价与学习出的偏好信号拆开再组合，展示结构得分和答案正确率可反向；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch31 奖励代理边界；参考图只支持有监督的局部评价，不作推理忠实性。 |
| [Image-to-Speech v1](https://arxiv.org/pdf/2309.08531v1) | 2023-09-18 | 将图文预训 decoder 迁为离散语音预测器，另量输入单位压缩时质量退化；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch23 区分离散表示与消费者，位数不等端到端成本。 |
| [LERF-TOGO v1](https://arxiv.org/html/2309.07970v1) | 2023-09-18 | 在同一场景的对象和部件上分步定位，并把视觉选中与动作成功分计；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch26 区分感知与动作验收；只采用汇总评价，不推出执行方案或安全效果。 |
| [MOSAIC v1](https://arxiv.org/pdf/2309.08508v1) | 2023-09-18 | 不同属性对新观察的收益不同，反驳所有属性均需相同的感知输入；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch23/26 分开感知表示与动作验证；录制数据上的选择不等闭环取回。 |
| [Generative Repainting v1](https://arxiv.org/pdf/2309.08523v1) | 2023-09-18 | 将多视图 2D 生成与逐资产拟合的 3D 表示交替用于纹理，区分视角覆盖和过度平滑；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch24 已区分视图一致与几何可用，不推广固定视角数。 |
| [Data Distribution Bottlenecks in Grounding v1](https://arxiv.org/pdf/2309.08345v1) | 2023-09-18 | 把带类型的合成监督分别用于检索和解析，对比域外、释义稳定和跨语料迁移；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：Ch66/76 保留分层泛化与独立衡量；局部平均 F1 不替稳定性。 |
| [Evidence in Knowledge-Intensive Dialogue v1](https://arxiv.org/pdf/2309.08380v1) | 2023-09-18 | 将监督时补标证据、在线预测和最终生成分开，检验历史证据的质量差；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch76 已分证据选择和生成消费；不把教师标注当线上输入。 |
| [Learning by Self-Explaining v1](https://arxiv.org/pdf/2309.08395v1) | 2023-09-18 | 训练中让另一个任务读出消费解释再反馈，收益受数据量及 critic 人口限制；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch5 已分可读出、证据与因果解释；不把另一模型分类成功当忠实。 |
| [Structural Self-Supervised Objectives v1：摘要续训](https://arxiv.org/pdf/2309.08272v1#page=101) | 2023-09-18 | 改续训目标为用后续段落预测文档首段，并验对目标摘要任务的迁移及指标反侧；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch28 已分目标扩展、预算与任务迁移；学位论文不得重复计往期目标。 |
| [GAN 微调迁移的出版确版](https://link.springer.com/chapter/10.1007/978-3-031-43424-2_18) | 2023-09-18 | 在小样本适配中分开过渡输入分布与约束输出特征多样性，组合不必胜固定适配；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：Ch24 的受限生成对照，出版不等文心版本发布；不外推扩散或通用持续学习。 |

## 4. 证据与知识整合

### [Draft & Verify v1](https://arxiv.org/html/2309.08168v1)

[§3](https://arxiv.org/html/2309.08168v1#S3) 的 greedy 验证逐位与完整模型 top-1 比，首错以完整模型结果纠正并截弃尾部，全收时完整模型多发一个。跳层不是缓存或验证权转移；§4.1 从训练集随机抽 8 个实例，用每 token 用时做 1,000 次离线搜索，另有动态早停控制无效草稿，不能当零部署准备成本。Table 1 在双 A100-80GB 的 LLaMA-2-70B greedy 上报告 CNN/DM 与 XSum 相对普通解码的平均单 token 加速 1.731× / 1.475×；不由均值或 ROUGE 批准生产并发、随机样本逐字相同或缓存无额外代价。Ch48 写前只考虑不重训的同权重起草和权衡，未实核代码的缓存提交及数值一致性。

### [Headless Language Models v1](https://arxiv.org/html/2309.08351v1)

[§3.2–3.3](https://arxiv.org/html/2309.08351v1#S3.SS2) 令所监督位置的输出与正确 token 的输入 embedding 对齐，在该设备的监督位置集合内计算对比项；实测问题是减小词表投影开销而改变目标，不是对原全词表 CE 作精确加速。v1 展示式写的是归一比值，未显示取对数；未核训练代码，不能把它直接记作标准 log-softmax 实现。Table 1 的 MLM 分别按近似训练时长、近似见到的 token 数比较 GLUE；另见 Table 2 的 CB 反退。Table 4 的 causal 对照包含额外词表预测微调，报告 1052 与 1712 GPU 小时并有题项反退。不能把某个达到质量阈值所需计算倍率当成固定工作负载吞吐，也不能从不训练全词表投影推理出不需要离散读出。

因改变 Books 的训练目标边界而作窄深入：若单设备仅对 `K` 个位置监督、隐藏宽 `D`、词表 `V`，两种目标的打分项分别为 `O(KDV)` 与 `O(K²D)`。这只在 `K<V` 下给后者点积规模优势，不是全步时间。v1 §6/Fig.8 的小型 causal 试验反而只有较大的 headless batch 在该生成评价中显著优于原模型；§4.2/Table 3 也区分验证集和 LAMBADA 的困惑度比较，不能用缩小 `K` 当不影响读出和质量的通用优化。

### [Scaling Laws for Sparsely-Connected Foundation Models v1](https://arxiv.org/html/2309.08520v1)

[§2–4](https://arxiv.org/html/2309.08520v1#S2) 分开名义矩阵宽度、非零权重规模和训练预算。等非零量下，更多训练的最优静态稀疏度可更高；来自 ViT/JFT-4B 与 T5/C4 的拟合，不外推任意架构或动态 MoE。已有稠密 checkpoint 场景与从零承担其预训的账本不同；n:m 的额外 shape 约束、Norm/attention 不随权重稀疏消失，验证损失和理论预算不能签发端到端时延。

### [When do Generative Query and Document Expansions Fail? v1](https://arxiv.org/html/2309.08541v1)

[§3–6](https://arxiv.org/html/2309.08541v1#S3) 涉及 11 种扩写、12 个数据集及 24 个检索器；按同一检索器的有无扩写比较，基础排序本已强时许多扩写损害相关性，长 query 格式变化是例外。作者定性核 30 个坏例，其中两个是未标相关，不能把全部排名下降都解释为扩写诱导的事实错误。[Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)的排序和原文证据须分验；不由 nDCG 批准回答质量或默认关闭扩写。

### [Sparse Autoencoders v1](https://arxiv.org/html/2309.08600v1)

[7 月作者材料](https://www.lesswrong.com/posts/ursraZGcpfMjCXtnn/autointerpretation-finds-sparse-coding-beats-alternatives)先有字典、自动解释及 PCA/ICA 对照。这里只保留 [v1 §4](https://arxiv.org/html/2309.08600v1#S4)在 Pythia-410M 分层擦除、对照 LEACE 与 difference-in-means、并迁移到固定代词任务的证据；不能从二元任务和训练分布 KL 宣称真正的语义已被删除或普遍去偏。IOI 的先期来源不混入这个采用命题。

### [HiP v1](https://arxiv.org/html/2309.08587v1)

[§2–3](https://arxiv.org/html/2309.08587v1#S2)以候选子目标与当前图像的相容性估计筛选语言计划，再让视频模型生成短段并由逆动力学读取；评分是可行性近似，不是物理保证。Table 1 中自己的 oracle 子目标与实际子目标结果有差，基线有无 oracle 也不一致；厨房未跑 SayCan 对照。只保留层间交接，不称单模块带来全部成功率或真实机器人回归。

### [SECToR v1](https://arxiv.org/pdf/2309.08589v1)

[§3、Fig. 6、§4](https://arxiv.org/pdf/2309.08589v1#page=8)先用有监督的短位数起点，随后在增加位数时用多截断深度投票和交换律检查作过滤；同一任务中比直接用模型答案的错误率低，但交换后同错可通过，且丢弃正确样本有代价。两模型各单训练运行且最终自举停住，不把停止位数或算术结果外推成无标注自我学习的普遍规律。

### [Folding Attention v1](https://arxiv.org/pdf/2309.07988v1)

[§3–4，Table 1–2](https://arxiv.org/pdf/2309.07988v1#page=3) 的折叠把同一帧的通道分组做子 token，共享窄层后再拼回，增加 score 对数以减少线性层权重；是重配、重训的模型设计。LibriSpeech、Emformer、Pixel-6 Pro 的 A1/B1 对照，33.98→27.69M 且 WER 局部改善，但实测 RTF 0.33→0.39；功耗列是用运行统计与能源参数估计，不是板上直接功率测量。保留短上下文适用和时延反侧。

### [EvoPrompt v1](https://arxiv.org/html/2309.08532v1)

[§3.2–3.3](https://arxiv.org/html/2309.08532v1#S3.SS3)分开候选生成和打分：GA 合并候选池后取开发集高分者，DE 让每个基础 prompt 与自己的替代方案竞争；基于差异片段改写而非实际做文本向量减法。§4 使用 GPT-3.5 作变异算子，对 Alpaca-7B 和闭源消费模型分别评分；分类开发集 200 项，生成任务另用 ROUGE 或 SARI。§5/Table 4 比较只改差异和全段改写，但 GA/DE 在 SST-5 与 Subj 排序会反转；没有从离线搜索推出全局最优、低推理费或跨模型转用。

### [Replacing softmax with ReLU v1](https://arxiv.org/html/2309.08586v1)

[§3–4](https://arxiv.org/html/2309.08586v1#S3)逐 key 作 `relu(q·k/√d)/L`，再加权汇总 value。除以长度 `L` 不是除以实际权重和，故取消权重的概率语义，也不是 FlashAttention 的同算子重排；聚合 value 及成对打分并未消失。Fig. 1 在 ImageNet-21k、30 epochs、默认 QK LayerNorm 的 ViT 对比训练 core-hours 与准确率；Figs. 2–4 检查长度指数、去 QK Norm 与 gate。结论不替代 causal 语言模型长度外推，也没有同 SLO decode 的端到端数据。

### [Re-AudioLDM v1](https://arxiv.org/pdf/2309.08051v1)

[§3.1–3.2、§4.2、§5](https://arxiv.org/pdf/2309.08051v1#page=3)由 CLAP 召回配对文本和音频，T5 与 AudioMAE 分别编码，两路送给 U-Net cross-attention，而不是把某条参考直接当目标音频。Table 1 同时对比音频、文字、两者及无参考，但宽度版本、库和参考数不能任意混合；主评估是 AudioCaps 975 条 10 秒输出且允许搜索完整 AudioCaps（训练只搜训练集），不能视作严格测试语料隔离，文中未在此处证明不会召回待测同源片段。CLAP 也用于评价，未证明长尾真实新事件或比不检索的生产总成本低。

### [ViewNeTI v1](https://arxiv.org/pdf/2309.07986v1)

v1 §§4.1–4.3、5.1–5.4 将输入视姿经 mapper 转成 view token 在冻结的二维扩散底座中读取，scene/object mapper 负责另一份条件；单场景拟合需少量已标姿态的多视图，外推会在未观察区域错，单图迁移分支则先用 DTU 多场景预训练 view mapper，再冻结它拟合新场景。Table 1 的 LPIPS 与 PSNR 并不同向，受测坐标也与 Zero-1-to-3 不同而另比；视角可控、图像逼真和显式可重投影的三维状态不能互证。

### [Oobleck v1](https://arxiv.org/html/2309.08125v1)

[§4.2.2、§§5–7、App. A](https://arxiv.org/html/2309.08125v1#S4)以若干同质节点规模离线制备逻辑等价的 PP 切层模板，并预留不少于故障阈值加一的副本；故障后重选模板，用存活副本按层补状态。只有整数微批分配可行时才能守恒 global batch，不可行时系统会建议调整。07-28 公开仓版本 [`d8dc80c`](https://github.com/SymbioticLab/Oobleck/commit/d8dc80c8e220c5b3098a04e89e4cd0d5b9e0060b) 已有按层重配置，不记本论文首发代码。表 1–2 的环境是 A40、200 Gbps 与 MinIO；基线并行与微批选项并不统一。表 4 去掉 Varuna 常态保存开销后，GPT-3 6.7B 每 10 分钟故障时为 3.55 对 1.98 samples/s，每 6 小时则为 4.33 对 4.61；不能把高故障频率下的收益扩成默认更快。模板覆盖不包括任意异构设备、全丢同源状态或静默坏数据。

### [Few-shot NMT v1](https://arxiv.org/html/2309.08590v1)

§§3.1–3.4 分三种输入／训练路径：冻结英译德模型接源侧邻例及其目标侧前缀，另开领域 adapter，或先改训练目标以让模型消费成对示范。Table 3 的 ACED 冻结配置由 0-shot 到 1-shot，平均 BLEU 44.2→56.7、COMET 却 0.8925→0.8924；Table 4 的 MDNS 平均不复现这一 BLEU 提升。§4.1 还报告 baseline 没有空翻译，配前缀的 1/2/5-shot 发生率分别为 8.5%/8.1%/9.1%，是评估交付失败而非仅分数波动。不同阶段改变了模型或训练目标；仅保留冻结路径的反例，不用 Falcon 对照签同预算，不外推所有翻译或跨任务 ICL。

### [Multilingual MAML-Align v1](https://arxiv.org/html/2309.08185v1)

§§4–6 以非对称 LAReQA 三塔和对称 STSB Multi 双塔分别验证；teacher 从单语往双语迁移，student 从双语往多语迁移，外环在共享双语任务上对齐 teacher 的 query loss 与 student 的 support loss，不是逐词对齐词表。Table 1 的 LAReQA 上，相对未额外适配的 S-BERT，分别在多语/双语/单语得到 `57.6/77.4/80.6` 对 `57.0/77.5/80.7`（mAP@20，五折均值）。差额小于部分折间波动，不可声称显著提高所有语言；所谓 zero-shot 指未见于本文微调，不保证未见于基座预训。Appendix C Table 6 的训练时间分别为普通微调 `2h18m`、MAML `3h19m`、该方案 `19h29m`，不含评估、不等在线检索延迟。

### [LASER v1](https://arxiv.org/pdf/2309.08172v1)

§2.2–2.4 用人工定义的搜索、结果、项目等界面状态约束下一步动作；有明确返回路径的测试态才能回到现有页面，而不是让模型承诺任意副作用可撤销。§4 Table 1 同一 WebShop 协议中，LASER 有／无预算耗尽备选的成功率为 50.0%／48.4%，reward 为 75.6／71.2；固定 GPT-4 复跑的 ReAct 为 34.0%／59.7，作者同时改了动作空间与 prompt 等多个部分，不把总差归于回退。Table 2 的函数调用消融是预算较小的 200 局，不与 Table 1 的 500 局混算。没有真实交易或权限有效性的证据。

### [VERSE v1](https://arxiv.org/pdf/2309.08227v1)

§III/Alg. 1 先以新观测加一份回放作虚拟更新，然后在虚拟参数上用另一份回放与教师目标算更新方向，实际更新工作参数；EMA 教师另存，回放库有限。外部数据流单遍不等内部观测从不重放，Table III 的 iCub 示例缓存 230 项。§V Fig. 6 的 iCub1.0 EMA 教师刷新概率在部分顺序的对照中 0.4 较优、0.50 回落，但 instance 顺序报告 0.0 更优；Fig. 7 的 CoRe50 比较 EMA 和当前模型作教师，不与 Fig. 6 的人口合并。不采用固定比例、零驻留方案或真实在线任务时延结论。

### [Merge Conflicts v1](https://arxiv.org/html/2309.08594v1)

§4/§5.2 将模型稳定给出的一组事实答案作为该模型的参照，并用 Fig. 8/9 对比原多跳交互与只问末两跳。后者整体参照一致性提高，但 GPT-3.5 和 MPT-7B 的头尾趋势仍不相同；不能靠上下文越长或位置越靠前这一个变量解释全部。参照一致性不是事实真值，参照链也不是参数存储的直接读出。作者的置信分析另限有可读模型信号；不复述诱导构造，不用于承诺开放域防护。

### [LLM Self-Assessment v1](https://arxiv.org/html/2309.08163v1)

§2.1–2.2/Table 2 用 IPIP-120 对四个具名系统复用三种既有提示，再交换选项顺序或反转呈现尺度；例如 ChatGPT 的开放性点估计随原三提示为 4.50、3.29、2.58。量表没有可用于验证自我描述的个体行为真值，反序/改写也未能每次完全等同；结果仅支持不能不经协议鲁棒性与独立行为验证就解释单一分数。沿用 Ch66 将选项顺序、措辞、被测构念和外部行为分开验收的规则。

### [Reward Engineering for Semi-structured Explanation v1](https://arxiv.org/pdf/2309.08347v1)

§3 的 PPO 消费学习型序列奖励和基于参考图的指标奖励；前者的偏好对由参考输出优于 SFT 生成稿构造，不是新采集的人类成对偏好。训练可用参考图不等部署时可验证答案。FLAN-T5-XXL 的 ExplaGraph dev（Table 2）上，结构正确率从 SFT 46.98 到不加权组合 61.81，立场正确率仅 91.71→91.96；只用学习型奖励时后者 91.46。Table 4 只用图 ROUGE 时，结构正确率反降至 35.43。COPA-SSE 的指标和分集另报，不混用。相同被测图指标参与训练会约束证据权限：产出结构更符合参照不证明它真实描述模型内部推理，奖励比例不迁成默认。

### [Image-to-Speech v1](https://arxiv.org/pdf/2309.08531v1)

§2 和 Table 2 把预训练 GiT 的文本解码表示接入离散语音单元训练，并分项比较迁移的组件；语音 unit 保留语言内容并减少其它声音信息，不是原始 waveform。Table 3 的直接图到语音路径更换为图像 units 后，Flickr8k/COCO BLEU-4 20.6/25.9→16.7/20.1；0.8% 指相对原图的入模表示位数，不能代表最终文件、训练时间或服务开销。也不能用语音转录的词面结果验证音质。

### [LERF-TOGO v1](https://arxiv.org/html/2309.07970v1)

原 LERF 已提供开放文本的场景读出；该论文只保“对象读出、部件读出、执行结果应分开验收”的差额。Table 1 在作者实测场景中的正确物体、正确部件和实际提起分别为 96%、82%、69%；Fig. 5 报告相连物体混入一个实例的失败，不能把语言定位命中当物理可行。每场景只静态构建一次表示，不推环境变化的恢复速度、实时闭环或安全保证。

### [MOSAIC v1](https://arxiv.org/pdf/2309.08508v1)

§III 的表示以 CLIP 表征为锚对齐多种观察，附加观察的边际价值须按目标属性验。Table III 录制数据上的目标选择，视觉 `Look` 转交互观察后，重量 63→85、可变形性 48→74，透明度仅 62→63；交互组去自注意力后部分读出更好。不能把合并条件的总增益单独归给触觉或 Attention，`fetch` 在该对照只测选择是否正确，不是实际取回或运行安全。

### [Generative Repainting v1](https://arxiv.org/pdf/2309.08523v1)

与直接逐视角修改网格纹理的 TEXTure 相比，v1 先逐资产拟合可回渲 3D 表示来协调已生成视图，再交 2D 生成器处理下一轮。两模块不互传梯度不等无优化成本；Fig. 12 的定性对照中 4 视角覆盖不足、18 视角平滑掉更多细节，不能把中间受测配置指定为通用最佳。生成视图较一致不是实测真实几何，也不授可定位物理坐标或更快生成。

### [Data Distribution Bottlenecks in Grounding v1](https://arxiv.org/pdf/2309.08345v1)

在既有 TIARA 解析器上生成带类型约束的监督来分别适配检索和解析。Table 5 同 T5-base GraphQuestions 的 F1 37.9→45.5，但同关系的释义波动由 0.141 增至 0.153；Table 8 的跨语料对照为 28.5→29.1，不能用上一分布的均值替该结果。证据只适用于受测知识库 schema、域和释义设置；不能宣称解决开放查询分布，生成/过滤监督也有成本。

### [Evidence in Knowledge-Intensive Dialogue v1](https://arxiv.org/pdf/2309.08380v1)

§II 在已召回段落内用教师补标当前及历史证据，再训练可在线用的定位器，由生成器另行读取。MultiDoc2Dial Table 1 的 F1 去掉自动补标为 46.85→44.85，而把补标直接提供给生成器的同表 48.56 是上界比较，不是同一线上条件。Table 2 的人工相关性历史证据 0.61、当前证据 0.83；回答 F1 是词面重叠，不证明事实正确。额外标注与定位成本不能因教师不在线而忽略。

### [Learning by Self-Explaining v1](https://arxiv.org/pdf/2309.08395v1)

§方法让分类器产生解释，另一路训练中的 critic 用解释完成同一任务，回授训练目标；不是部署时要求语言模型“反思”。Table 2 按 critic 是否能访问去混杂样本拆条件，Table 1 全量 MNIST 98.70→98.03 是性能反侧。原材料中的小样本效果只支持指定训练与数据人口，解释对 critic 有用既不代表主模型一定用它决策，也不能由分类准确率得到因果忠实性。

### [Structural Self-Supervised Objectives v1：摘要续训](https://arxiv.org/pdf/2309.08272v1#page=101)

仅采第 9 章 SDS，把文档首段作目标、后续段落作条件，得到不依赖额外人工摘要的领域近似监督；不是已出版的词替换或候选句选择的重列。Table 9.1 明列增加继续预训练，T5-base 受测为 100K 步，作者估计额外 FLOPs 是原始预训练约 5.0%。Table 9.5 的 Samsum 上 ROUGE-1 `46.0→47.6`，BLEU `25.0→24.6`，不能把平均叙述当所有指标改善。首段可能不能代表全文摘要；续训预算、任务与词面分数不推同成本效果、事实正确或所有生成适配收益。

### [GAN 微调迁移的出版确版](https://link.springer.com/chapter/10.1007/978-3-031-43424-2_18)

出版社标 09-18 首次上线；[作者可读全文](https://www.researchgate.net/publication/373997628_Overcoming_Catastrophic_Forgetting_for_Fine-Tuning_Pre-trained_GANs)由作者于 10-19 上传，仅用以回查同贡献实验。§3 的一条分支逐步改变生成器输入先验，另一条在输出特征的谱上加入多样性约束；一个固定样本对照不能说明任一项在所有设置更好。Table 4 Flowers-25 的组合 FID 90.02，高于 AdaFM 的 82.74（越低越好）；同表其它域的方向不同。该反侧限少样本 GAN、作者 baselines 和 FID，不把多样性代理当目标身份或遗忘的唯一量尺，也不迁移到扩散或 LLM 持续训练。窗前代码存在记录不证明彼时可匿名访问正文。

## 5. 缺口与下一步

- 可执行项已处理：[代表排除与来源停点](../_sources/daily-20230919/DISCOVERY.md#本轮作者侧交接)保留原记录。四主题 15 条线索的 14 项已入候选，一项被更早 AAAI 论文覆盖；晚补的摘要续训和 GAN 两项也已复核。没有为已排除项追更多版本。
- **本窗终态保留项**：09-18 arXiv 三栏缺原件，仅在当批官方公告、同期有分栏的邮件/RSS 或足以还原 New/Cross/Replace 的原始导出到达时重开。CoCA 的公开区间跨 09-18/19，仅在该稿当批公告或同期作者确版能定日时重开，不入 §3。InvestLM 按范围排除，不再追日期。
- **本窗终态保留项**：§2 机构覆盖保留各自的日级原件缺口；[Seed、百度的定点补查](../_sources/daily-20230919/DISCOVERY.md#seed-与百度当窗补查)仅在有同期技术目录、作者制品或文心／千帆正式版本原件时重开，不把 PaddleNLP 提交或 GAN 出版当产品发版。混元仅在用户授权时重开。以上不用于正面证据，不进入 Books，不支持无遗漏断言。

## 6. 复核

Plato 独立复核最后八篇确版与日期链，七项新增各取必要正反对照，仅报告；`2309.07974v1` 的主要方法与正反对照已见 06-26 AAAI 稿，9 月新增附录不提供可隔离的系统差额，不重列。主线程仅把其余七篇的实际证明与边界录入 §4，没有改书或代签日级结论。

独立证据复核（主线程，非作者，2026-12-16 北京时间）：已回对 Draft & Verify §3/§4.1/Table 1、Headless §3.2–3.3/Tables 1/2/4、稀疏定律 §2–3.3、扩写论文 §5–6、SAE §4、HiP §§2–3、SECToR §3.4/§4、Folding Attention §4.2/Tables 1–2 的具名机制与反侧。纠正跳层选参样本与 Headless 目标描述。已实读 Ch76 的分层消融，扩写论文不再暂缓；来源及其它三项 Books 尚未签。不以此局部结论替代整日验收。

独立 Books 复核（Archimedes，非书稿作者）：Ch48、Ch28 实际写入已对照确版和相邻段落，允许保留；前者限定完整模型校验和关闭条件，后者只比较投影或点积项并保留独立词表预测微调。Ch7 首次写后要求明说等预算比较的评价对象，并将估算 FLOPs 与实测时间区分；不能复用为修改后通过回执。

Ch7 第二次写后复核（Archimedes，非书稿作者）：实际落盘段落已对照 v1 §2–3 与前后文，核准固定预算下比较验证 loss 或准确率所需预算，并区分估算训练 FLOPs、已有稠密 checkpoint 的起点和运行时延。静态零模式不外推为 MoE 活跃参数规律，无须再改。

新增项目独立证据复核：Plato 复核 EvoPrompt 的开发集选择与非等搜索费、ReLU 的长度尺度与概率总质量分离、Re-AudioLDM 的全库访问条件、ViewNeTI 的受限视角插值。Archimedes 复核 Oobleck 的同窗论文与旧代码归属、可行整数微批约束，以及表 4 随故障频率改变的反侧；书稿预选 Ch38，不混称同一恢复方式。均无候选日期改动，不视为整日通过。

Oobleck 写后（主线程，非 Ch38 该段作者）：对读 v1 §§3.4、4.2.2、5–6 和实际段落的前后文，确认新模板以同版本存活状态为前提、原 global batch 须有可行整数解、持久 checkpoint 退路未删除。唯一来源标记已核。通过，不代签其它来源。

复核者：Leibniz

终审复查来源停点、准入去重、29 项及四处 Books 写后回执；末两项逐条对照学位论文第 9 章 Tables 9.1/9.5、Springer 出版日期与同稿 Table 4。旧待办已按终审指出的范围同步，§5 只保留不参与正面结论的外部缺件。

结论：通过
