# Daily Research — 2023-03-09

**规范：** V3
**窗口：** 2023-03-08 ～ 2023-03-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:09:14+08:00

## 1. 结论

两个同日快照核实北京时间 03-08 公告；17 个 New 与 4 个重要 Replace，共 21 个家族已通过确版证据和日级独立复核。重要边界是：AQ-SGD 的更版把微批前反向计算与通信拆开，不能相加当稳态步时；S5 的重置结合算子保住分段训练并行，并不加速环境采集；同批 Lformer 的步数和墙钟不合成等画质优势。7 项已有明确覆盖，13 项仅报告，S5 已整合进 Ch22 并通过独立写后。外部档案缺口按 §5 隔离，不影响已限定结论，也不证明无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [02:35:51](https://web.archive.org/web/20230308023551id_/https://openai.com/research)、[04:39:14](https://web.archive.org/web/20230308043914id_/https://openai.com/research)均恢复为同一 Research index，具名项如 Whisper/FIM 已早发；当前 RSS 1,492 个日期项裁本窗为 0 | 已检查 | 只认索引切片与 RSS，不从无当天标记反推所有研究发布均为空 |
| SRC-ANTHROPIC | Research 具名入口同期 CDX 空 | 受阻 | 同期带日的 Research 题录或具名原文 |
| SRC-GOOGLE-AI | [Atom 定窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-07T16%3A00%3A00Z&published-max=2023-03-08T16%3A00%3A00Z&max-results=50)有 HierText 竞赛，复用 2022 原数据；Pubs、DeepMind 同期目录未恢复 | 受阻 | 同期日期目录或具名原文，不能从博客切片外推总体 |
| SRC-META-AI | Meta Newsroom UTC 定窗空；FAIR Publications 同期 CDX 空 | 受阻 | 同期 FAIR 题录或具名原文 |
| SRC-QWEN | [首代具名公开](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1)晚于本窗 | 不适用 | 不扩扫集团其他研究 |
| SRC-DEEPSEEK | 具名研究入口同期 CDX 空 | 受阻 | 同期第一方技术题录或原发布 |
| SRC-MOONSHOT | [第一方成立记录](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)晚于本窗 | 不适用 | 无 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问、不恢复 | 受阻 | 用户解除暂停后方可核相应窗口 |
| SRC-ZAI | 具名 Research 入口同期 CDX 空 | 受阻 | 同期 GLM 技术题录或带日证原发布 |
| SRC-BYTEDANCE-SEED | [Research 具名 CDX](https://web.archive.org/cdx/search/cdx?url=seed.bytedance.com%2Fen%2Fresearch&from=20230307&to=20230308&filter=statuscode%3A200&output=json)补取 HTTP 200、零有效档 | 受阻 | 同期 Seed 技术题录或带日证原发布 |
| SRC-BAIDU-ERNIE | [文心技术博客具名 CDX](https://web.archive.org/cdx/search/cdx?url=ernie.baidu.com%2Fblog%2Fzh%2F&from=20230307&to=20230308&filter=statuscode%3A200&output=json)补取 HTTP 200、零有效档 | 受阻 | 同期文心正文及原发布日期 |
| SRC-XIAOMI-MIMO | [MiMo 具名公开](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)晚于本窗 | 不适用 | 无 |
| SRC-MINIMAX | [英文 Blog 具名 CDX](https://web.archive.org/cdx/search/cdx?url=www.minimax.io%2Fblog&from=20230307&to=20230308&filter=statuscode%3A200&output=json)补取 HTTP 200、零有效档 | 受阻 | 同期技术题录或带日证原发布 |
| SRC-ARXIV | [同日实际全 CS 原榜](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new) 560 条：New #1–297、Cross #298–339、Replace #340–560，按主线主题及修订信号停止；DataCite 两页 758 个不同 DOI 只辅助 | 已检查 | [分层排除与具名更版停止点](../_sources/daily-20230309/DISCOVERY.md)，不声称全学科或全网无遗漏 |

## 3. 候选与判断

[非作者独立准入](../_sources/daily-20230309/ADMISSION_COORDINATOR.md)实核 New 与具名 Replace，原编号、补取得一手证据和分层排除见[发现记录](../_sources/daily-20230309/DISCOVERY.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeFog](https://arxiv.org/abs/2303.03391v1) | 2023-03-08 | 用显式空缺跨度区别当前观察、回填旧观察与不同时长的缺帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Spelling Convention Sensitivity](https://arxiv.org/abs/2303.03457v1) | 2023-03-08 | 用新造词和打分边界检验已见拼写条件相关是否真会迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LGX](https://arxiv.org/abs/2303.03480v1) | 2023-03-08 | 将语言语义提议和开放词表检测的证据职责分开，实地与仿真分别取证；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LLMs as Zero-Shot Human Models for HRI](https://arxiv.org/abs/2303.03548v1) | 2023-03-08 | 测试语言模型对互动分布的模拟，平均误差和模态一致性独立；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Adaptive Knowledge Distillation between Text and Speech](https://arxiv.org/abs/2303.03600v1) | 2023-03-08 | 全局、词粒度与自适应语音 span 的对齐各有适用评价项；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Flow-Guided Density Ratio Learning](https://arxiv.org/abs/2303.03714v1) | 2023-03-08 | 让密度比估计器接触当前生成流的中间分布，拆分先验和比值更新收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DLT](https://arxiv.org/abs/2303.03755v1) | 2023-03-08 | 对类别与坐标分别扩散，同时学习消费给定属性子集；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lformer](https://arxiv.org/abs/2303.03800v1) | 2023-03-08 | 二维生长边沿内并行、边沿间自回归，另验 cache 和 VQ 解码开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Environment Transformer (ENTROPY)](https://arxiv.org/abs/2303.03811v1) | 2023-03-08 | 用离线多步 rollout 训练策略，不能把策略得分当作预测轨迹的直接误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [Larger Language Models Do In-Context Learning Differently](https://arxiv.org/abs/2303.03846v1) | 2023-03-08 | 语义标签反转与临时代号对照辨别依据当前映射还是预训练先验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PROMPT` [Ch74](../../../../books/part-07-agent/74-prompt.md#instructionexample-与-schema) |
| [Data Portraits](https://arxiv.org/abs/2303.03919v1) | 2023-03-08 | 给声明数据集附近似成员筛查，区分筛查阳性与实际源记录；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) |
| [VALL-E X](https://arxiv.org/abs/2303.03926v1) | 2023-03-08 | 分账普通跨语文本内容、语言条件与语音质量评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Resettable S5 for In-Context RL](https://arxiv.org/abs/2303.03982v1) | 2023-03-08 | 仿射 scan 归约保存真实 reset 边界和有效后缀，训练切片不自动重置；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 从累加到定向编辑](../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)末段，[独立写后](../_sources/daily-20230309/RESETTABLE_S5_POST_INDEPENDENT.md)通过 |
| [Is ChatGPT a Good NLG Evaluator?](https://arxiv.org/abs/2303.04048v1) | 2023-03-08 | 人评维度与汇总粒度不共用相关性，区分排名代理和校准；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [InCA](https://arxiv.org/abs/2303.04105v1) | 2023-03-08 | 冻结前向输出供不同任务的外部 cross-attention 读取，避免主干反传但不免读写；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储) |
| [Diffusion Policy](https://arxiv.org/abs/2303.04137v1) | 2023-03-08 | 多峰候选分布、生成序列与实际提交窗口不相同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约) |
| [Predicting Parameters of Diverse ImageNet Models](https://arxiv.org/abs/2303.04143v1) | 2023-03-08 | 按计算图生成初始化而非复制固定 checkpoint，早期优势与预训练摊销分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Decentralized Training v3](https://arxiv.org/abs/2206.01288v3) | 2023-03-08 | 重要修订：新增五种既有场景中的 DeepSpeed 对照和实测输入说明；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要) |
| [AQ-SGD v3](https://arxiv.org/abs/2206.01299v3) | 2023-03-08 | 重要修订：分解限速下每微批前反向计算和通信，不重复评分 | 深入完成 | 仅报告 |
| [Value-Implicit Pre-Training v2](https://arxiv.org/abs/2210.00030v2) | 2023-03-08 | 重要修订：同预训练数据的更多基线，拆开画面表征、奖励代理和条件轨迹统计；不重复评分 | 深入完成 | 仅报告 |
| [Few-shot Diffusion v3](https://arxiv.org/abs/2211.03264v3) | 2023-03-08 | 重要修订：新高频监督项及少样本保真/多样损失的分离对照；不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [DeFog](https://arxiv.org/abs/2303.03391v1)

v1 §§3.2、4.2–4.5 用离线数据模拟缺帧，给 Decision Transformer 明确的连续缺帧跨度；只填上一观测不能表明旧值已经过时多久。部分配置在主干收敛后冻结主干，额外调跨度编码和预测头。[Fig. 7](https://arxiv.org/html/2303.03391v1#S4.F7) 的同设置显式跨度对「只改变时间嵌入」及有无额外微调消融支持该区别；Fig. 3 的在线 TD3/RLRD 不能算同离线数据比较，Atari 亦不同于连续模拟。只保留作者设定的缺帧机制、额外适配成本和同输入反侧，不凭模拟授予任何真实控制或通用遥测恢复保证。

### [Spelling Convention Sensitivity](https://arxiv.org/abs/2303.03457v1)

v1 §§3–5 分开语料中英美变体同现、模型的同变体偏好与新造词迁移。[Table 3](https://arxiv.org/html/2303.03457v1#S5.T3) 未微调 T5 在相邻条件、英式先词的同变体偏好为 65.1%，美式先词 92.2%；十个由字母编辑得到的新造词测试中，英式先词后仍给美式新词 0.56、英式 0.44（Table 6）。GPT-2 以目标词结束或延到 EOS 聚合概率也会改结果（Table 8）。词频、词表、模板、微调及评分 span 都是成本或混杂，不把词形探针写成 tokenizer 已学通用拼写规则。

### [LGX](https://arxiv.org/abs/2303.03480v1)

v1 §§III-A、V-B–E 的语义提议与开放词表识别分属模型读口和后续证据，门控判断不能仅靠语言合理性。RoboTHOR [Table II](https://arxiv.org/html/2303.03480v1#S5.T2) 的 LGX+BLIP 比 OWL 成功率 28.46% 对 27.5%，但 SPL 13.5 对 17.2；替换 YOLO 配置后数字另变，不能全归语义提议。小规模实地 Table IV 是另一组基线与人口，只表明有限室内普通任务下的对照，不和仿真路程合并；检测和语言调用都付费。仅报告证据分工及聚合反侧，不采现实执行方法。

### [LLMs as Zero-Shot Human Models for HRI](https://arxiv.org/abs/2303.03548v1)

v1 §§III-B–E 将通用 LLM 产生的普通互动判断与 MANNERS-DB、Trust-Transfer、SocialIQA 的专用基线比较。MANNERS-DB [Table I](https://arxiv.org/html/2303.03548v1#S3.T1) 的 DaVinci 聚合 RMSE 0.737／CwM 0.733，后者的真人对照为 0.736；细分 Arrow 的 RMSE 0.695 却弱于专用 0.664，Table III 不同行为的偏好一致也明显不同。CwM 测与众数一致，不是对单人偏好或人群尾部保真的承诺。原数据人口、提示与运行费用未给普遍外推，合成反馈不得代真人验证或真实部署。

### [Adaptive Knowledge Distillation between Text and Speech](https://arxiv.org/abs/2303.03600v1)

v1 §§2–3 在 wav2vec2-base 与 BERT-base 之间对齐句级表示、固定词粒度或自适应 span；用 Librispeech 子集的 10 小时转写语音训练对齐，按输入显著性和声学片段对应改变监督。[Tables 1–2](https://arxiv.org/html/2303.03600v1#S3.T1) 中 PAD-Glob 的情绪 Acc 64.91、slot F1 87.67；PAD-TLocal 的 slot F1 88.40 但情绪 Acc 62.46；该分支关 prior 后 slot F1 回到 82.27，意图 Acc 则不变。收益取决于消费者与粒度，不拿论文概述代基础 wav2vec 各项结果；预训编码器、配对制备与 span 聚合有成本。只保留所测普通语音理解任务，不及音频生成或普遍对齐保证。

### [Flow-Guided Density Ratio Learning](https://arxiv.org/abs/2303.03714v1)

v1 §§3–4 用当前生成流的中间样本继续训练数据与生成分布的密度比估计；冻结的判别器即使在原先验附近可用，也不会因为应用更多次就覆盖远距离分布。§6.2 [Table 1](https://arxiv.org/html/2303.03714v1#S6.T1) 的 CIFAR-10 32² 同 LSIF 类型，数据依赖先验 FID 22.28、无信息先验 30.23；同表 SNGAN 21.7，且这组差额不能只归给估计器更新。保留所测普通生成、梯度采样和估计器训练成本；不从局部密度比和有限网格推出真实全分布覆盖或通用加速。

### [DLT](https://arxiv.org/abs/2303.03755v1)

v1 §3.2–3.3 用同一 Transformer 同步服务离散类别去噪与连续位置/尺寸去噪，条件位显式标记，训练时随机固定属性子集且只在未知部分计损失。[Table 4](https://arxiv.org/html/2303.03755v1#S4.T4) 的无条件 PubLayNet：joint FID 20.1、Overlap 1.8，先 boxes 后 class 20.5、2.3；先 class 后 boxes FID 50.8，替代顺序是有意义的反侧。条件实验是类别、位置、尺寸已知子集，不能推任意几何约束均可满足；双目标、多步去噪和条件编码都要计费，仅保留文档布局对照。

### [Lformer](https://arxiv.org/abs/2303.03800v1)

v1 §§3–5 让二维已生成区域沿边沿扩张：边沿间顺序保留、同一 L 形边沿内并行；KV 重用是分开的加速条件。[Table 1](https://arxiv.org/html/2303.03800v1#S5.T1) 的 V100、32 张／批、32×32 token、10 批平均且含 VQGAN 解码：322M AR-cache 1,024 步／33.94 s，322M Lformer-cache 32 步／3.57 s，同款不加 cache 为 26.0 s。末行 16 步是较大模型和另一 token 图，不与第一组直比。质量 Table 3 的候选重排、训练数据、参照模型不同，不给同成本等画质或真实服务时延；只报告该二维因子化的受测取舍。

### [Environment Transformer (ENTROPY)](https://arxiv.org/abs/2303.03811v1)

v1 §§IV–V 将序列预测环境用于离线策略优化，§V-B 设 20 步模拟轨迹，却用最终策略回报做代理评估，而非直接拿预测状态与真值逐步对齐。[Table I](https://arxiv.org/html/2303.03811v1#S5.T1) 的三种基本数据设置汇总 41.7，高于 MOPO 34.3、低于 CQL 42.9；Medium-Replay Walker 为 67.2 对 MOPO 39.0，但 Medium Walker 为 18.8 对 CQL 74.5。多步预测额外支付训练和生成开销，数据支持和奖励设计可改变结果。Ch25「Imagined rollout」已有多步误差、预测访问支持与下游策略效果分开验收，不据该回报改写世界模型适用边界。

### [Larger Language Models Do In-Context Learning Differently](https://arxiv.org/abs/2303.03846v1)

v1 §§3–5 是两个不同干预：二分类中反转 demonstrations 的语义标签、保测试原编码；另一实验把训练上下文和测试预期换成一致的无关代号来弱化原标签语义。§3 Fig. 2 的 text-davinci-002 从不反转 90.3% 到全反转 22.5%，低于随机意味着会跟随错误映射；原 GPT-3 家族的结果不能直接等同此指令模型。§5 的 instruction-tuning 也可加强语义先验，并不由规模刻度单独识别普适阈值。Ch74 已有随机标签 vs 无示例、临时代号和统一交换的对照；只在日报保留精确版本的跨模型现象及独立任务限制。

### [Data Portraits](https://arxiv.org/abs/2303.03919v1)

v1 §3.1 与 [Table 2](https://arxiv.org/html/2303.03919v1#S3.T2) 仅采用有授权的已声明语料防御性溯源：给所选 n-gram 建近似成员摘要，命中是建议核对，不返回原文身份。Pile 摘要大小约 0.03 TB 对原语料 0.89 TB，其他表行使用不同语料和检索合同，不比净速度。Bloom 对已入索引元素的性质与应用层覆盖分开：步进选取可能漏掉未进入索引或过短的查询支持，阳性仍可能误中或无法证明来自同一原文。构建、索引版本、查询、人审和原记录确认都付费；不把命中当参数记忆、训练因果或隐私证书。Ch27 的 Bloom 近似预筛与「Provenance 必须追踪到派生记录与 token」的命中、来源、训练消费分账已覆盖该原则。

### [VALL-E X](https://arxiv.org/abs/2303.03926v1)

v1 §§3、5 把跨语内容与目标语言条件接到声学表示路径，内容是否正确和听感分开验。英语合成这一受测方向，[Table 2](https://arxiv.org/html/2303.03926v1#S5.T2) ASR-WER 4.07 对该方向基线 8.53；反向 8.52 没有对应同表基线。Table 4 的中→英级联系统中，换成 oracle 翻译文本时 ASR-BLEU 与普通翻译读数不同，不是上线同质量对照。转录、翻译、声学模型和听评均有成本；只保留普通语音任务的受限汇总，不取音频，不评价或复现个体仿声能力，不扩写部署配方。

### [Resettable S5 for In-Context RL](https://arxiv.org/abs/2303.03982v1)

[v1 §3.1](https://arxiv.org/html/2303.03982v1#S3.SS1) 扩展的是 S5，不是已实现这一功能的原 S4。固定训练 rollout 可从 episode 中间开始，也能横跨多个真重置：前者应读合法初态，后者要求较晚段的有效后缀不接收早段状态。带 reset 标志的有序组合在右段含 reset 时忽略左段，否则继续普通仿射合成并传播左段标志；[App. B](https://arxiv.org/html/2303.03982v1#A2)证明能重括号，不证明能交换。§4 的并行深度以足够处理器为前提，环境采集仍串行；DMControl 的随机投影测试三种子，未见 pendulum swingup 有反例，长序列后续没有完整 Transformer 对照。按[独立写前](../_sources/daily-20230309/RESETTABLE_S5_PRE_INDEPENDENT.md)仅把 reset 算子、初态与切片分工及代价加到 [Ch22](../../../../books/part-02-model/22-long-context.md#从累加到定向编辑写入擦除与训练并行)的仿射 scan 分支之后、转移旋转分支之前；[独立写后](../_sources/daily-20230309/RESETTABLE_S5_POST_INDEPENDENT.md)已通过，不授任意内核等价、加速或隔离保证。

### [Is ChatGPT a Good NLG Evaluator?](https://arxiv.org/abs/2303.04048v1)

v1 §§3–4、[SummEval Table 1](https://arxiv.org/html/2303.04048v1#S3.T1) 逐样本 Spearman 一致性为 ChatGPT 0.419 对 BARTScore+CNN+Para 0.401，流畅性却是 0.353 对 0.378；[OpenMEVA Table 3](https://arxiv.org/html/2303.04048v1#S4.T3) 的 ChatGPT 样本／数据层汇总是 0.472／0.415，属另一任务和人评构念。早期作者测试的提示、人评、任务和相关统计不能变成后续模型的校准或放行阈值，调用与人评成本不能省略。Ch66 已分开排序、概率校准、阈值和人工参照；本次只保留历史基准及反侧。

### [InCA](https://arxiv.org/abs/2303.04105v1)

v1 §§3–5 用独立 cross-attention 适配头消费冻结主干选定层的中间态；任务损失不穿过主干，多个任务能共享同输入的冻结前向，但仍读特征、运行各头并付任务选择和驻留开销。[Table 3](https://arxiv.org/html/2303.04105v1#S4.T3) 五任务合算推理时间相对单主干尺度，InCA 1.13×、全微调 5×，不是单任务变快 5×；平均错误率 9.8 对 10.5，Sketch 反为 16.8 对 14.4。Ch30 冻结主干只前向、旁路消费逐层读出与该路径所需的真实费用已有实质覆盖，不追加这组图像结果。

### [Diffusion Policy](https://arxiv.org/abs/2303.04137v1)

v1 §§IV–V 只采用普通对象仿真：候选动作序列的多样性、每次真正被消费的时间段、下一次观察是不同量，不能以草拟长度、模型采样或初版协议批准真实操作。[Table I](https://arxiv.org/html/2303.04137v1#S4.T2) 的 Push-T 是目标区域覆盖而非一般成功率：状态输入下 DiffusionPolicy-C 最大／末 10 checkpoint 平均 0.95／0.91，T 型 0.95／0.79，IBC 0.90／0.84；各项按种子及环境起点汇总，最佳点会隐藏波动。去噪成本与重观测频率也会改变可用预算。Ch26「Action Chunk 是控制闭环的时间契约」已把预测、实际提交、反馈与中断权分别验收；不取实地复现内容。

### [Predicting Parameters of Diverse ImageNet Models](https://arxiv.org/abs/2303.04143v1)

v1 §§4–5 的 GHN-3 读取目标架构计算图，输出拟训练目标网络的初始化，不是免训练预测最终模型。[Table 6](https://arxiv.org/html/2303.04143v1#S5.T6) 同 ResNet-50 ImageNet 训练，随机→GHN-3 的一 epoch 为 20.6→35.0%，90 epochs 则 76.0→76.2%，ResNet-152 最终 78.2→78.1%；1.2 s 的生成时间不包含 [Table 1](https://arxiv.org/html/2303.04143v1#S5.T1) XL 生成器的八卡预训。图 schema、候选架构、下游学习率与训练时长须匹配，否则保随机或 checkpoint 初始化；仅报告局部视觉初始化及首轮／摊销差，不能给通用大模型成本承诺。

### [Decentralized Training v3](https://arxiv.org/abs/2206.01288v3)

原榜 [Replace #402](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new#item402)。[v2 Fig. 4](https://arxiv.org/html/2206.01288v2#S4.F4) 已含五种场景的带宽／延迟图、Megatron、调度开关及随机安排；原 4.8× 对 Megatron 的汇总并非新增。[v3 Fig. 3](https://arxiv.org/html/2206.01288v3#S4.F3) 增 DeepSpeed 参照，世界案例对 DeepSpeed 为作者汇总 3.6×；§10.3 附表补 Case 4／5 的链路实测依据。Case 5 是以区域测量形成的 64×V100 受控网络条件，跨区域延迟 10–250 ms、带宽 0.3–1.3 Gbps；延迟输入与实际 64 卡全量跨洋运行不同，平均 PFLOPS 不直接证明同收敛、同墙钟或全成本。Ch38 现有跨地域 profile、stage 与设备联合分配、已重叠和暴露通信分开验收，故新增基线仅作此配置证据。

### [AQ-SGD v3](https://arxiv.org/abs/2206.01299v3)

原榜 [Replace #403](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new#item403)。[v2](https://arxiv.org/html/2206.01299v2#S4.T2) 已有同训练样本跨 epoch 的激活增量量化与吞吐结论。v3 [Table 3（与 Table 2 同外层锚）](https://arxiv.org/html/2206.01299v3#S4.T3) 新增 GPT2-1.5B 的 fw4/bw8 微批计算／通信分别计时：100 Mbps 为前向 45／63 ms、反向 135／125 ms；500 Mbps 为 45／13、135／25 ms，带宽变化令瓶颈份额改变。相邻 Table 2 的 10 Gbps 吞吐数字接近，Table 3 没有 10 Gbps 分解；也不能把裸时间求和当重叠调度的实际步时。压缩及缓存身份、编解码、对照硬件和质量回归仍付费；SGD 理论的假设不自动延伸至实测 Adam。仅报告比旧版本更精细的该配置证据。

### [Value-Implicit Pre-Training v2](https://arxiv.org/abs/2210.00030v2)

原榜 [Replace #446](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new#item446)。[v1](https://arxiv.org/html/2210.00030v1#S4) 已有用视觉表征定义进度/奖励的思路。[v2 App. G](https://arxiv.org/html/2210.00030v2#A7) 增同 Ego4D 的 MAE／MoCo、同训练框架但不同目标的 LSTD，以及表征用途和轨迹条件分开评价；Table 4 纯视觉编码的聚合最大成功率 VIP 53.6，R3M 55.9，不能把奖励代理改善都归于更强编码。G.4 在特定成功轨迹或机位看到奖励相关，未替失败总体或其他行为签字；表示训练、搜索预算和独立真值成本不能抵消。只采用聚合普通仿真与表征诊断，不采用实体方法或安全结论。

### [Few-shot Diffusion v3](https://arxiv.org/abs/2211.03264v3)

原榜 [Replace #467](https://web.archive.org/web/20230308020408id_/https://arxiv.org/list/cs/new#item467)。[v2](https://arxiv.org/html/2211.03264v2#S4) 已有成对相似性保持和 Intra-LPIPS；[v3 §4.2](https://arxiv.org/html/2211.03264v3#S4.SS2) 才用频带分解，一项保持源模型高频关系、另一项对少量目标数据对齐高频。v3 [Table 3](https://arxiv.org/html/2211.03264v3#S5.T3) 两个 10-shot 目标域 FID 48.92、34.75 低于 DCL 的 52.56、38.01，不是 v2→v3 同配方隔离；[App. B Table 6](https://arxiv.org/html/2211.03264v3#A2.T6) 的一组权重扫中 0.004 的 FID 66.48 优于 0.5 的 70.40，而后者 Intra-LPIPS 0.592 高于 0.576，明确有评价轴取舍。局部图像保真/多样性统计不证明未记忆或普遍可迁移，源与目标适配、两类训练项和采样都付费；不采用原作品或媒体，只保留这轮数值证据。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

- Anthropic Research、Google Pubs/DeepMind、Meta FAIR、DeepSeek、Z.ai、Seed、ERNIE、MiniMax 缺本窗可核机构目录；后三项保留了 TLS 失败后的具名补取，CDX 确为零有效档，不是零发布。恢复仅在相应可读同期日期目录、或具名第一方正文及原公开日可得时定点重开。OpenAI 已恢复的索引切片与当前 RSS 支持实际已读范围，缺更完整的同期发布记录不外推。参见 [原件与重开条件](../_sources/daily-20230309/DISCOVERY.md#恢复边界更新)。
- Hunyuan 暂停未查，只有用户解除才重开该窗。没有使用任何 Catchup 或周频扫描。

## 6. 复核

复核者：主线程（非日报及 Ch22 改动作者）

结论：通过

[日级终审](../_sources/daily-20230309/FINAL_INDEPENDENT.md)核实同窗三段原榜、21 项当前确版证据、重要修订的父版差额和代表性排除，检查了候选 Books 处置、[Ch22 实际写后](../_sources/daily-20230309/RESETTABLE_S5_POST_INDEPENDENT.md)与 §5 重开范围。V3 机械校验通过，不代语义验收。
