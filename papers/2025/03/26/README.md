# Daily Research — 2025-03-26

**规范：** V3

**窗口：** 2025-03-25 ～ 2025-03-25

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T20:57:39+08:00

## 1. 结论

03-25 官方 arXiv 原榜有 785 New、86 Cross、603 Replacement，不是审阅数。20 个候选家族均已完成分项证据与 Books 处置：2 处实写通过独立写后复核，4 项已有覆盖、14 项仅报告。等 token 不等 attention 工作均衡；共享物理池不等各类型状态可即时换页；托管 API 不变也不意味着可只更新自托管权重。整日独立验收通过，§5 的外部保留项不支持无遗漏断言。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [本窗公开 RSS、文章和系统卡](../_sources/daily-20250326/DISCOVERY.md#具名机构条目) | 已检查 | 4o 图片两件同核；Hebbia 单客户案例不计，范围限本通道及具名原件 |
| SRC-ANTHROPIC | [Research、News、Engineering 实际原件与时标夹窗](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 已检查 | 仅限三路实际历史切片 |
| SRC-GOOGLE-AI | [3 月 Blog、DeepMind Publications p3、历史 Google Research Pubs 页及 Gemini 时区](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 受阻 | 具名 Gemini 北京 03-26，Pubs 只有年边界，缺定日的实际卡 |
| SRC-META-AI | [FAIR p9 刊卡与 Blog p5](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾)；03-25 音频所有权验证刊卡同 arXiv v1 早稿 | 受阻 | 现主页精选与刊卡切片不能代历史研究目录 |
| SRC-QWEN | [官方 Blog 第三页夹窗](../_sources/daily-20250326/DISCOVERY.md#具名机构条目) | 已检查 | 03-24／03-27 夹窗，限实际目录 |
| SRC-DEEPSEEK | [03-25 中文技术公告、同期短讯、旧 API 日志及新旧固定资产](../_sources/daily-20250326/EVIDENCE_NEXT.md#deepseek-v3-0324-03-25-技术公告) | 受阻 | 当日部署差异已核；Research 历史原件未恢复，挑战页不重试 |
| SRC-MOONSHOT | [官方 Blog/Changelog 与具名原入口](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾)，02-17／04-07 | 受阻 | 仅覆盖所读日志与对象，具名历史仓接口限流 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 只在用户恢复授权时重开 |
| SRC-ZAI | [原 Research、现发布说明、GLM-4 官仓](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 受阻 | 当前目录和 03-31／04-14 具名后界不等有 03-25 历史档 |
| SRC-BYTEDANCE-SEED | [论文卡 15 项及技术卡 17 项](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾)，当日 RayFlow 只重复早稿 | 已检查 | v2 实际公告在次窗，不按本日提交计重复事件 |
| SRC-BAIDU-ERNIE | [原技术入口及 03-16／04-25 具名官文](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 受阻 | 现导航无法还原本日研究目录 |
| SRC-XIAOMI-MIMO | [小米 Q1 原件第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)载首支开源推理模型 MiMo 在 4 月发布，本窗早于该技术线 | 不适用 | 无 |
| SRC-MINIMAX | [双语技术入口、Agent Tech 与 01-15／04-02 具名原文](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 受阻 | 缺同期历史切片，现目录不代零命中 |
| SRC-ARXIV | [原榜](../_sources/daily-20250326/DISCOVERY.md#窗口与实际原榜)和[二轮主题、具名修订与实际停点](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾) | 已检查 | 只限所查主题与具名事件；后批证据和具名修订已经独立复核 |
| SRC-OPENREVIEW | [AdaWorld PMLR 正式记录](https://proceedings.mlr.press/v267/gao25u.html)的[具名论坛](https://openreview.net/forum?id=QQegZj99sk)，仅检查是否存在更早同核公开稿 | 受阻 | 论坛实到验证页，未绕过；本窗 arXiv 事件仍有官方原榜和精确 v1 支持 |

## 3. 候选与判断

以下已过[首批准入](../_sources/daily-20250326/INDEPENDENT.md#首批可推进项)与[正式证据核对](../_sources/daily-20250326/INDEPENDENT.md#首批八项正式证据与-books-比差)；并非全日最终数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Curriculum Extraction v1](https://arxiv.org/html/2503.17494v1) | 2025-03-25 | 最终 teacher 的固定投影组成阶段训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch29 已分配阶段目标和固定投影成本 |
| [WindowKV v1](https://arxiv.org/html/2503.17922v1) | 2025-03-25 | 连续窗口选择与组内索引复用分开，仍读自己 KV；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 索引跨层分工](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#L919) |
| [Oaken v1](https://arxiv.org/html/2503.18599v1) | 2025-03-25 | 异常值阈值、在线量化与存储槽、执行部件协同；3 + 2 + 2 = 7 | 深入完成 | 仅报告：模拟器、GPU 实测和部署不能混作结论 |
| [BitDecoding v1](https://arxiv.org/html/2503.18773v1) | 2025-03-25 | 按消费端 warp/tile 重排低位 KV，解包与 MMA 流水分工；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 低位 KV 布局及去量化费用](../../../../books/part-05-inference-system/49-tensorrt-llm.md#L2460) |
| [xKV v1](https://arxiv.org/html/2503.18893v1) | 2025-03-25 | 当前请求对各层 K/V 分别拟合共享 token 基和独立解码矩阵；3 + 2 + 2 = 7 | 深入完成 | 仅报告：有限质量/容量模型，不证完整系统收益 |
| [AdaWorld v1](https://arxiv.org/html/2503.18938v1) | 2025-03-25 | 用两帧概率变化瓶颈学习后续条件，再由有标签示范初始化适配；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 无标签变化、动作适配与独立执行](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L336) |
| [Aether v1](https://arxiv.org/html/2503.18945v1) | 2025-03-25 | 条件 mask 决定 RGB、深度、相机射线的联合任务；2 + 2 + 2 = 6 | 标准完成 | 仅报告：几何代理和视频任务不授本体动作或米制精度 |
| [OpenAI 4o 原生图片与初版安全卡](https://openai.com/index/introducing-4o-image-generation/) | 2025-03-25 | AR 原生生成和分层门控的正反侧；2 + 2 + 2 = 6，安全变化定点深入 | 深入完成 | 仅报告：不能从组合对照推出各门独立功效、codec 或生产保证 |
| [WLB-LLM v1](https://arxiv.org/html/2503.17924v1) | 2025-03-25 | 可变 pack 与跨步 outlier 延后解决 PP 长尾，逐文档分片解决 CP skew；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Attention Workload Pool](../../../../books/part-04-training-system/36-distributed-training.md#从等-token-packing-到有界-attention-workload-pool)一段，独立 POST 通过 |
| [Jenga v1](https://arxiv.org/html/2503.18292v1) | 2025-03-25 | 类型大页兼容、按请求回收局部性和按层缓存命中分工；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 多类 Cache 共享](../../../../books/part-05-inference-system/54-gpu-memory.md#多类-cache-共享-hbm-时allocator-与-router-必须共用一个-contract)一段，独立 POST 通过 |
| [CODA v1](https://arxiv.org/html/2503.17760v1) | 2025-03-25 | 连续 VAE 适配器、残差码和 mask 生成分别训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：继承 VAE 及后续生成全费用未配平 |
| [NaPO v1](https://arxiv.org/html/2503.17928v1) | 2025-03-25 | 模态偏置的合成对与噪声稳健偏好损失分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：噪声代理和局部指标不能证明任意模态误差可控 |
| [IRef-VLA v1](https://arxiv.org/html/2503.17406v1) | 2025-03-25 | 把错/缺指代拆为存在判定与替代建议；2 + 2 + 2 = 6 | 标准完成 | 仅报告：场景图额外权限与启发式评分不证实机执行 |
| [DDIM-InPO v1](https://arxiv.org/html/2503.18454v1) | 2025-03-25 | DDIM 反演近似生成偏好图像的一步训练状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：更新步和反演费用、真实偏好不同口径 |
| [Similar v1](https://arxiv.org/html/2503.18665v1) | 2025-03-25 | 分维过程奖励分别用于代理训练和候选重排；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标注者与有限环境不能代生产执行或授权 |
| [Bottleneck Sampling v1](https://arxiv.org/html/2503.18940v1) | 2025-03-25 | 低分辨率中段省算，但每次切分辨率要重配噪声与时间映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DiT 路径与完整 pipeline 成本分开 |
| [DeepSeek-V3-0324 部署兼容性公告](https://www.deepseek.com/news/v3-0324/) | 2025-03-25 | 重要修订：相对 03-24 运行切换，补披露同基座下自托管须同时换权重与工具消息模板，托管调用方式不变；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT` [Ch35 发布资产交接及 smoke](../../../../books/part-04-training-system/35-checkpoint.md#deployment-artifact-的完整交接契约) |
| [EAGLE-3 v2](https://arxiv.org/html/2503.01840v2#S4.SS3) | 2025-03-25 | 重要修订：新增同框架无树链大批验证及训练/实测配置区别；不重复评分 | 深入完成 | 仅报告：实测工作点有限，vLLM 硬件标签冲突 |
| [SANA-1.5 v3](https://arxiv.org/html/2501.18427v3#S2.SS5) | 2025-03-25 | 重要修订：选择器从解释式比较具体化到二元评分、logprob 决胜及新校正数据；不重复评分 | 深入完成 | 仅报告：新 judge 和生成/训练预算未隔离 |
| [VisionReward v2](https://arxiv.org/html/2412.21059v2#S3.SS3) | 2025-03-25 | 重要修订：加更细 dominance 条件的反侧，不以维度数推质量；不重复评分 | 深入完成 | 仅报告：阈值和比较人口随粒度同时变，且同系列评估 |

## 4. 证据与知识整合

### [Curriculum Extraction v1](https://arxiv.org/html/2503.17494v1)

取最终 teacher 中间层的固定投影，逐阶段开更多学生层；BERT 的最后真词监督不是全程匹配教师 logits。百万步的 MLP 渐进 checkpoint 比较略胜；§5.1 / Fig. 4 的 6,000 步固定预算消融中单层方案可低于直接蒸馏。正文与图注子图编号不一致，不拿步数代含 teacher 的总 FLOPs。Ch29 无新书稿判断。

### [WindowKV v1](https://arxiv.org/html/2503.17922v1)

Table 2 单 A100 40G / Llama3-8B-Instruct，7,950 输入、242 输出、KV size 512、十次均值，764/894/881 tok/s 对应 vanilla、WindowKV、加 classifier。共享的是连续窗口索引而不是 KV 本体，另组宽超过适用也退分；不混别表预算、TTFT 或 SLO，Ch45 已有覆盖。

### [Oaken v1](https://arxiv.org/html/2503.18599v1)

离线阈值省的是在线排序，不免在线 scale 和 outlier 特殊路径；dense 槽可承载部分稀疏索引。§6 把 A100 量化段实测、Oaken 全路径模拟、RTL、面积/功耗模型分开；GPU warp 分歧与短于 8K 的其它基线更快是反侧。Table 2 相对 FP16 的 0.87% 作者汇总不是逐任务约束。Ch45/54 的布局与消费者和流量/驻留分账不变。

### [BitDecoding v1](https://arxiv.org/html/2503.18773v1)

warp 解包后向 MMA 供操作数，不是硬件两位原生矩乘。A100 Fig. 13 Llama3.1-8B 分 128K 单请求及 **4K** Batches；**32K** 分页最大批是独立 Fig. 14，KIVI OOM 也不是零速度。Table 3 的 packing 局部耗时不等完整请求。Ch49 已保实际 layout、scale、解包与异步填充。

### [xKV v1](https://arxiv.org/html/2503.18893v1)

Prefill 对 K、V 各拟共享 token 基与层系数；压 pre-RoPE K，读时恢复位置，新生成 KV 另存。64K RULER Llama3.1-8B 原 KV 92.0，同 2.5× 独立 SVD 90.7、xKV-2 91.4，但 FWE 对原 KV 84.7→80.6。§6 未做完整 Decode 系统速度；按请求拟合、重构和工作区另算，不用容量比例推时延，不改 Ch45。

### [AdaWorld v1](https://arxiv.org/html/2503.18938v1)

两帧 latent 仅帮助预测变化，并不识别唯一“动作”。真有标签的少量演示用于均值初始化和适配，不能直接作为执行器指令。Table 2 按 800 步、每动作百样本评价模拟画面；Table 3 微调后规划均值 44.83→56.67%，Jumper 却 68.00→58.67%，且作者方案尚非实时。Ch25 已分标签、接入和闭环。

### [Aether v1](https://arxiv.org/html/2503.18945v1)

在既有 CogVideoX 上后训练 RGB、深度、相机 raymap 的联合状态；观测、目标与轨迹条件定义任务。Table 5 是有轨迹导航的像素指标；Table 6 无动作视觉规划的动态程度**表报 Overall** 96.15→95.19，分项相同，不自行补分母。不证明米制深度、实机成功或替代动作接口。

### [OpenAI 4o 原生图片与初版安全卡](https://openai.com/index/introducing-4o-image-generation/)

初版系统卡是这一原生 AR 事件的配套来源，不与宣传示例拆项。Table 1 对同外部测试数据叠加聊天拒绝后，`not_unsafe` 0.955→0.971，但 `not_overrefuse` 0.941→0.856；不能拆算生成器输入和输出两门，也未披露可用的 codec 或量化门控费用。保实际评价人群、两侧正负和安全证据范围，不把门控当普适保证。

### [WLB-LLM v1](https://arxiv.org/html/2503.17924v1)

§§3–5 分开处理 PP 跨 microbatch 的装包长尾和 CP 同 microbatch 的分片长尾。短文档分别算 attention，等 token 不等 attention work；逐文档对称分片让算量均匀，细 tile 却可能降低 GPU kernel 效率，按实际 profile 在逐序列/逐文档间选择。Ch36 已落盘：按长度分桶延后离群文档，凑齐一轮微批份数才分摊，而非固定样本重排。§6 H100 BF16 有限曲线不证等收敛或等训练轨迹；等待、样本记录和恢复是应用验收条件，不是论文的既成能力。[实际写后复核](../_sources/daily-20250326/INDEPENDENT.md#ch36-与-ch54-实际-post)。

### [Jenga v1](https://arxiv.org/html/2503.18292v1)

§4 的 LCM 父页可跨类型交还，小页依本层大小；§4.3 尽量同请求共父页，让释放时机接近。§5 的滑窗和 SSM 各自决定是否仍需某个状态，不能用块可寻址代替可回收整页。§7 只在 vLLM v0.6.3 改内存管理，H100/L4 和型号、量化各有限定；视觉高负载 TTFT 变小伴更长 TPOT，不能单个倍数推全部 SLO。Ch54 实写一段讲回收时机，不重复已有 Rimuru；[实际写后复核](../_sources/daily-20250326/INDEPENDENT.md#ch36-与-ch54-实际-post)。

### [CODA v1](https://arxiv.org/html/2503.17760v1)

§§3–5 用预训练 MAR/FLUX 连续 VAE，卷积 LoRA 配合残差级 codes 与注意力量化适配，再以 MaskGIT 消费。Table 2 的 rFID 与 Table 3 的生成 FID 分验；增量 tokenizer 训练、已有 VAE 与实际生成消费者各有费用。不能以较少 denoise/采样步替同硬件端到端；仅报告。

### [NaPO v1](https://arxiv.org/html/2503.17928v1)

§3 对语言/视觉各造偏置响应，量错代理指导 BCE 与较稳健项的混合。Table 2 完整对 DPO 的多项改善不含逐指标保证：单独视觉偏置分支的 CB 62.3 高于完整 58.9。用合成负例检验偏好取舍，不能把噪声代理当实际误标概率或推广到任意模态。

### [IRef-VLA v1](https://arxiv.org/html/2503.17406v1)

§§III–VI 强制区分目标存在和替代选择。Table III 给入场景图的搜索与 MVT 分类观察权限不同；Table IV 的 61% 是启发式替代相似度，不是偏好认可或动作成功。保留单轮和合成语言的测试条件，不改控制章节。

### [DDIM-InPO v1](https://arxiv.org/html/2503.18454v1)

§4 Eqs. 8–15 在重参数化 DDIM 中用反演估计可一步恢复展示图像的训练状态，联合 KL 上界和反演近似不是实际完整推理。§5 Table 1 同一 HPDv2 对 DPO-SDXL 的 HPS 胜率 65.81%，CLIP 只有 46.91%；Parti-Prompts 的 CLIP 更低，不混两套自动评分和另做的人评。优化步数不能抵反演及离线训练全费；仅报告该有条件目标。

### [Similar v1](https://arxiv.org/html/2503.18665v1)

§§3–5 用模拟、标注模型分别给动作步分维监督，再作为训练偏好或推理重排；人工标注的 reward-model 测量与最终代理表现不是同表。仅在给定任务、标注者、搜索预算和受控环境支持，不把评分当权限或成功证书。

### [Bottleneck Sampling v1](https://arxiv.org/html/2503.18940v1)

§§3–4 的高/低/高分辨率切换会改变信噪比，需重加噪和重配去噪时序。FLUX.1-dev Table 1 的标称 3× 档实测 DiT 33.85→14.46 s（约 2.34×）、GenEval 0.6807→0.6773，不计文本编码和 VAE。HunyuanVideo 只与减步版本比较，3× 档的 CLIP/VBench 也下降。消融支持局部画质取舍，不是任意模型仍无损或同倍整路加速。

### [DeepSeek-V3-0324 部署兼容性公告](https://www.deepseek.com/news/v3-0324/)

中文发布的「模型开源」段区分托管接口与自托管版本组合。静态固定配置证实新模板按非 null 工具调用字段区分，而不是旧版只看 assistant 内容为空；非 null 不等至少一项。模板字段、官方宣称的上下文和实际服务方消耗各自验，不证执行质量或 RL 因果。[精确版本与事件归属](../_sources/daily-20250326/EVIDENCE_NEXT.md#deepseek-v3-0324-03-25-技术公告)；Ch35 已写成发布契约，未改旧报告。

### [EAGLE-3 v2](https://arxiv.org/html/2503.01840v2#S4.SS3)

v2 新增 SGLang §4.3/Tables 3–4；v0.4.4 / 单 H100 / Llama 3.1 8B / MT-Bench / 无树链 3，batch 64 在作者设置中获益，不能推全负载。vLLM Table 5 的数值已在 v1 Table 3；v2 新说明的 GPU 名与表题冲突，不当新实验或跨 GPU 合并。Table 4 的 token/s 也非延迟。

### [SANA-1.5 v3](https://arxiv.org/html/2501.18427v3#S2.SS5)

v2 已有小 VLM、比较选样和 2048 候选预算；v3 明示逐图二元判据、同答置信选择及新的校正数据。Table 2 在 v3 同一新模型的单样本→best-of-2048 上为 0.81→0.96，不能把跨版本的训练数据变化混入，也不是同样本数/等费用隔离 judge 的收益；仅报告 v3 选择接口。

### [VisionReward v2](https://arxiv.org/html/2412.21059v2#S3.SS3)

v2 Table 9 在 CogVideoX-5B 上比较维度、子维度和问题级 dominance，5k 对的难度与阈值同时变；同系列 scorer 的 4.573 / 4.539 / 4.514 否定「越细必然更好」的简单外推，不隔离粒度因果或证明人类偏好。仅报告。

## 5. 缺口与下一步

- **本窗终态保留项：** Google Pubs、FAIR、DeepSeek、Moonshot、智谱、百度、MiniMax 各自缺可定日的同期目录/具名原件或受到平台访问限流，入口、各已核切片及恢复范围在[来源记录](../_sources/daily-20250326/DISCOVERY.md#窗内主题与机构入口收尾)。腾讯混元按用户暂停，未访问、不替代。保留项不用于正面证据、Books 或无遗漏断言；只凭各自同期原始件、访问恢复或混元授权变化定点重开。
- **AdaWorld 论坛保留：** PMLR 可定位 QQegZj99sk，实际论坛出验证页，未绕过或重试。只在同期原论坛有日前同核稿和可核发布日期、或主办方提供同等原记录时重开归属判断；不作正面证据、Books 或无遗漏断言，不动现候选日期。

窗外待办：Gemini 2.5 具名官文的发布时间是北京 03-26；RayFlow v2 实际 Replacement 归同一天，按 03-27 日报单独判断版本差额，均不计入本窗。

## 6. 复核

复核者：非作者 Codex（[整日独立验收](../_sources/daily-20250326/INDEPENDENT.md#整日独立验收)）。

结论：通过

分批复核覆盖 20 个家族的窗口、证据边界和 Books 处置；具名修订、来源抽检、两处实际书稿写后及最后一个 Ch45 归属链接均有回执。V3 结构及 `git diff --check` 通过，不代替上述独立复核。
