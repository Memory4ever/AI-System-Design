# Daily Research — 2023-11-10

**规范：** V3
**窗口：** 2023-11-09 ～ 2023-11-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:27:23+08:00

## 1. 结论

LongQLoRA 的局部训练与全局推理不可混作一个长文能力结论；CoCA 的新版实证显示，同一长度的最低 PPL 与最佳 passkey 准确率未必选同一配置。Oobleck 的 arXiv 修订改变了相对比较的分母，不是自身吞吐变快。DeepSeek-Coder 的当窗增量是公开 SFT 与指令评测制品，不是新权重或新成绩。同期榜有 519 条原始索引，不等于 519 篇审阅；§3 共 33 个家族，31 项有本窗正面证据，GBLM-Pruner 与 MultiFusion 保留已核的 arXiv 事件日，但均不作本窗正面证据，也不进入 Books。整日复核通过，外部原件的恢复条件仍单列，不声称资料无遗漏。没有 Books 写入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)实解析 1,481 项，本窗唯一 [Data Partnerships](https://openai.com/index/data-partnerships/)仅征集和计划；[同期 Research 首屏与实际接口](../_sources/daily-20231110/ADDITIONAL-REVIEW.md#改后与整日复核)独立取回两个有效首屏载荷、三个 API JSON，默认目录首项为 10-03。 | 受阻 | 只关闭已读 RSS、目录和专题切片；未恢复后段或分页，不以已查零项证明全天发布完整。 |
| SRC-ANTHROPIC | [同窗 08 日 16:40:30Z 研究原件](https://web.archive.org/web/20231108164030id_/https://www.anthropic.com/research)，[gzip](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/11/_sources/daily-20231110/raw/anthropic-research-20231108164030.html.gz) 解压 82,784 bytes；当时可见研究索引含 10-24 Constitutional AI、10-23 sycophancy 及较早条目。 | 已检查 | 最新可见日期只是该索引切片，不证明没有其它通道或稍晚 11-09 才出现的发布。 |
| SRC-GOOGLE-AI | [Google Research 当月索引](https://research.google/blog/2023/11/)本日两条为 CAIR 回顾与范围外量子材料；[DeepMind Publications 第 8 页](https://deepmind.google/research/publications/page/8/)的当窗邻项标 11-08／11-10，历史回放也不能补 11-09 出版目录。 | 受阻 | 只重开 11-09 同期有日期的 Research／DeepMind 出版切片，或具名且首发日可核的技术正文；不把现行精选当全集。 |
| SRC-META-AI | [旧域 FAIR 窗内首页](https://web.archive.org/web/20231109061141id_/https://research.facebook.com/)实读六条精选及三条旧新闻；[现行 AI 博客第 7–8 页](https://ai.meta.com/blog/?page=7)只见邻项，旧域 publications/feed 的当窗确址 CDX 为空。 | 受阻 | 只重开 11-09 有日期的 FAIR 出版目录，或可定窗且当时公开的 FAIR 作者稿／公告；不由精选、博客跨度或空索引推零。 |
| SRC-QWEN | [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-08&until=2023-11-10)一条鉴权 Git 时间，公开 PR 是 12-26；Qwen-VL master 同切片无提交。 | 受阻 | 不把 Git 时间作公开时间，旧版同窗官方载荷或公开事件未恢复；mPLUG-Owl2 非 Qwen。 |
| SRC-DEEPSEEK | [Coder PR #24](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24)窗内开帖/合并，SFT 与指令评测制品已审；#23 仅个案，11-10 README 评测更新不回填。 | 受阻 | 已处理 Coder 的具名制品；官网本窗历史目录仍缺，不重收模型权重。 |
| SRC-MOONSHOT | [旧站仓截止本窗上界的历史](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?until=2023-11-09T16%3A00%3A00Z&per_page=3)只见 10-23 的官网跳转；Cookbook 仓对象创建在北京 11-10，Kimi 12-09 回放是客户端壳。 | 受阻 | 只重开 11-09 同期 Kimi／官网发布正文、固定模型或 API 变更，附当窗可见证据；跳转、仓创建和后来公测均不代首发。 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，未访问该来源。 | 受阻 | 仅明确解除才恢复；TEAL 来自当日 arXiv 的 WeChat AI 作者稿，不是从暂停源发现。 |
| SRC-ZAI | [同窗仓史和具名变更](../_sources/daily-20231110/DISCOVERY.md#日级机构续查与可接受的恢复范围)已核 ChatGLM3 模板／序列化和 CogVLM 预告；另有 ChatGLM3-6B 的 Hub 分词器提交 `e46a148`，只有当窗 Git 时钟，非权重发布。 | 受阻 | 只重开官方 Research 同期正文、`e46a148` 的当窗公开推送／发布记录，或 CogVLM 固定权重／报告加同协议正式实证。 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)的 US 分页 5+5+1 与单页同 11 项，北京时间无 11-09。 | 受阻 | 当前切片已查完，同期论文/技术博客权限和历史完整性未恢复。 |
| SRC-BAIDU-ERNIE | [官方仓](https://github.com/PaddlePaddle/ERNIE) develop、release/v1.5 的日切片无提交，现技术 Blog 不覆盖 2023；具名应用用法非机制。 | 受阻 | 须 11-09 技术实体或官方 API/模型差分；两分支不代表全部发布。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推到非 MiMo 来源。 |
| SRC-MINIMAX | 当代技术索引不含同期页；[发行人里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)把 Speech-01 定到 2023-11，[二手回顾](https://m.leiphone.com/category/ai/DY8qvPskCU03s3cx.html)指向窗外 11-17，未见可绑定的首发原件。 | 受阻 | Speech-01 只收可定日的原发布／版本记录；另有 11-09 具名技术公告、模型／SDK 固定差分或同期目录时才定点补查，不把月份截成本窗。 |
| SRC-ARXIV | [同期原榜、主题筛与确版](../_sources/daily-20231110/DISCOVERY.md#末批原榜主题筛与确版边界)：267 New、47 Cross、205 Replace。按主题查到具体证据、修订与排除，在原榜标签上合并去重。 | 已检查 | 只关闭实取总榜的合同主题范围；单分类 11-09 回放未命中，另隔离六项具名先行稿的确版差分。均不支撑全集断言。 |
| SRC-OPENREVIEW | [具名公开题名查询与原字段](../_sources/daily-20231110/DISCOVERY.md#12-19-具名公开日期与早期模型卡)：Circuit Probing、MALMEN、GENOME、GBLM-Pruner 的公开记录日期为北京 10-14，DAMEX 与 [MultiFusion](https://openreview.net/forum?id=9ych3krqP0) 为 11-03。 | 受阻 | 只隔离对应家族的窗内新增判定；早期可定日的附件或版本快照是必要证据，不从当前摘要或正式版回推旧稿逐表内容。 |

## 3. 候选与判断

以下为已处置的家族，保留受阻材料的已核事件日；受阻行不计入本窗正面证据。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ASR SLD v1](https://arxiv.org/html/2311.04534v1) | 2023-11-09 | 对离散输入施加软分布而非完全遮盖或硬 CE，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TEAL v1](https://arxiv.org/pdf/2311.04589v1) | 2023-11-09 | 借离散共同接口让冻结文本骨干读写多模态，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongQLoRA v1](https://arxiv.org/html/2311.04879v1) | 2023-11-09 | 同权重切换推理 Attention 暴露训练与使用边界，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AutoChip v1](https://arxiv.org/html/2311.04887v1) | 2023-11-09 | 用编译与验证反馈迭代，保留盲测失败和成本，2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GBLM-Pruner v1](https://arxiv.org/html/2311.04902v1) | 2023-11-09 | 梯度校准可补权重及激活指标，但受稀疏模式约束，2 + 2 + 2 = 6 | 受阻 | 暂缓：同题 ICLR 稿含相同对照，保留原 arXiv 事件日，不作本窗正面证据。 |
| [RoFormer v5](https://arxiv.org/html/2104.09864v5) | 2023-11-09 | 重要修订：纠正向量化旋转末对索引及附录相位等式；不重复评分 | 深入完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 的二维旋转矩阵](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转) |
| [TSLD v2](https://arxiv.org/html/2308.06744v2) | 2023-11-09 | 重要修订：纠正精度标签并补较大模型的蒸馏基线空格；不重复评分 | 深入完成 | 仅报告：修复横向比较的条件，不是新蒸馏机制或训练加速。 |
| [mPLUG-Owl2 v1](https://arxiv.org/html/2311.04257v1) | 2023-11-09 | 通过有/无模态适配与文本、联合指令的数据配对，暴露只看多模态验收可能掩盖文本反退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 共享与专用容量](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#共享表示的收益来自可控的容量交换而不是越早融合越好)，不重复写书 |
| [DeepSeek-Coder PR #24](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24) | 2023-11-09 | 发布可查的 SFT 和指令评测制品，把监督范围和评测格式从权重中独立出来；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 的模板与 loss mask](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子)；只记录项目版本。 |
| [Syntax-Guided Transformers v1](https://arxiv.org/html/2311.04364v1) | 2023-11-09 | 将结构掩码与参数共享拆开比较，检验结构先验何时需要成对才有效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成组合任务中验证条件，不改跨模态通用机制。 |
| [GPU/IPU Benchmark v1](https://arxiv.org/html/2311.04417v1) | 2023-11-09 | 单算子架构比较随精度反转，揭示算子口径不能替代端到端；2 + 1 + 2 = 5 | 标准完成 | 仅报告：绑定当时软件栈、设备与算子，不改硬件选择通则。 |
| [Rethinking Benchmark and Contamination v1](https://arxiv.org/html/2311.04850v1) | 2023-11-09 | 用已知真值的控组检验训练污染检测盲区；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 区分污染证据与行为证据](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)。 |
| [Zelda v2](https://arxiv.org/html/2305.03785v2) | 2023-11-09 | 重要修订：新增同义扩展的逐查询正反对照；不重复评分 | 深入完成 | 仅报告：局部新闻影像检索消融，不改检索通则。 |
| [CoT as a Disentangler v2](https://arxiv.org/html/2305.18869v2) | 2023-11-09 | 重要修订：增加分布偏移下的输入噪声、标签噪声及任务维度对照；不重复评分 | 深入完成 | 仅报告：模拟 MLP 家族边界，不外推通用推理。 |
| [LogicGuide v2](https://arxiv.org/html/2306.04031v2) | 2023-11-09 | 重要修订：新增合成有效轨迹监督向外部多选语料的测试；不重复评分 | 深入完成 | 仅报告：固定 SFT 与任务协议，未证明普遍推理正确性。 |
| [Task Diversity Threshold v2](https://arxiv.org/html/2306.15063v2) | 2023-11-09 | 重要修订：新增显式正则与模型容量对转折阈值及误差的对照；不重复评分 | 深入完成 | 仅报告：模拟线性任务，阈值与质量不能互代。 |
| [SECToR v2](https://arxiv.org/html/2309.08589v2) | 2023-11-09 | 重要修订：拆开有监督起跑课程与自训练迭代的课程依赖；不重复评分 | 深入完成 | 仅报告：按位加法的起跑结果，不改训练策略通则。 |
| [TextBind v3](https://arxiv.org/html/2309.08637v3) | 2023-11-09 | 重要修订：增加人工均分与达标比例，两指标给出不同排序；不重复评分 | 深入完成 | 仅报告：小范围多模态互动评价，不改系统选型。 |
| [CoCA v2](https://arxiv.org/html/2309.08646v2) | 2023-11-09 | 重要修订：新增上下文缩放因子的 PPL 与 passkey 配对扫描；不重复评分 | 深入完成 | 仅报告：只支持合成检索和该模型缩放选择，不作通用上线阈值。 |
| [PRESQUE / QuRe v1](https://arxiv.org/pdf/2311.04659v1) | 2023-11-09 | 拆开量词解释的精确命中、区间覆盖和置信度，发现同一推断改法的指标反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：既定 NLI 骨干和英语量词区间，不改推理或指标通则。 |
| [Linguistic Generalization v1](https://arxiv.org/pdf/2311.04900v1) | 2023-11-09 | 用新动词与主动/被动、相对词序交叉对照，检验模型是否只学到线性线索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短模板 MLM 对照，不外推生成模型的结构能力。 |
| [InstrumentGen v1](https://arxiv.org/html/2311.04339v1) | 2023-11-09 | 从单音频生成转向一套可演奏音高样本的音色一致性，给出相反指标方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定乐器集和代理评分，不改通用音频生成机制。 |
| [Oobleck v2](https://arxiv.org/pdf/2309.08125v2) | 2023-11-09 | 重要修订：更新 Varuna 基线与开销归因幅度，Oobleck 所测吞吐不变；不重复评分 | 深入完成 | 仅报告：版本纠错不触及 `TRAIN-PIPELINE-PARALLEL` [Ch38 的模板与恢复边界](../../../../books/part-04-training-system/38-pipeline-parallel.md#checkpoint-与-failure)，书中未采用受影响数值。 |
| [Robot 3D Scene Understanding v2](https://arxiv.org/pdf/2209.05629v2) | 2023-11-09 | 重要修订：加入 VLM 分支及逐图与逐房间的区分评测；不重复评分 | 深入完成 | 仅报告：室内离线分类反例，不是 World Model 或实时导航验证。 |
| [Robust KDE Transformers v3](https://arxiv.org/pdf/2210.05794v3) | 2023-11-09 | 重要修订：新增 Fourier 聚合配对，并更改干净集参考数据；不重复评分 | 深入完成 | 仅报告：限定作者语言模型防御评价，不推部署、普遍鲁棒或安全保证。 |
| [Concept-Centric Transformers v3](https://arxiv.org/pdf/2305.15775v3) | 2023-11-09 | 重要修订：扩大标签与概念槽容量扫描，暴露固定瓶颈退化点；不重复评分 | 深入完成 | 仅报告：固定视觉分类骨干与训练配置，不是潜在概念的普遍识别。 |
| [COVAP v1](https://arxiv.org/html/2311.04499v1) | 2023-11-09 | 按通信／计算重叠而非单纯压缩率选择桶级同步频率，成对检查耗时与质量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 将压缩计入关键路径](../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path)，不要把具体桶调度或倍数写成通则。 |
| [MultiFusion v2](https://arxiv.org/html/2305.15296v2) | 2023-11-09 | 重要修订的版差归属受阻；不重复评分。仅识别 arXiv v1→v2 的纯文本对照差额，不认定其为本窗新增。 | 受阻 | 暂缓：本窗归属未定，不作正面证据、不进入 Books；见 §5。 |
| [Long Meeting Summarization v3](https://arxiv.org/html/2310.19233v3) | 2023-11-09 | 重要修订：新增同模型的会议分块重汇总／截断配对，暴露指标与模型反侧；不重复评分 | 深入完成 | 仅报告：`AGENT-CONTEXT` [Ch75 压缩保真合同](../../../../books/part-07-agent/75-context.md#从保真合同选择压缩机制)不以 ROUGE 代替事实保真、接缝或成本实测。 |
| [Generation Robustness Evaluation v2](https://arxiv.org/html/2305.14453v2) | 2023-11-09 | 重要修订：在分类以外新增生成任务干净分与相对保持率，分开指标口径；不重复评分 | 深入完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；只收防御测量，不把相对保持率当作绝对质量或语义正确率。 |
| [FCVP v1](https://arxiv.org/html/2311.04390v1) | 2023-11-09 | 将动作建议与单独约束判断分开，在辅助穿衣任务配对动作完成和接触违例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` [Ch26 动作建议与安全提交](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#从动作建议到有状态的安全提交)；局部物理试验不等同已验证的硬约束或安全保证。 |
| [SAFE v1](https://arxiv.org/html/2311.04464v1) | 2023-11-09 | 在冻结视觉主干上比较读出适配并保留域外配对，区分额外 adapter 的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；固定骨干及少样本设置，不改表征复用通则。 |
| [Blurry Video Compression v1](https://arxiv.org/html/2311.04430v1) | 2023-11-09 | 把保留采集模糊与编码清晰派生图分成两种保真目标，再按各自参考比较率失真；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` [Ch23 派生载荷责任](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#派生模态与结构化载荷的事实责任)；评测不涉及下游视频模型或原始事实恢复。 |

## 4. 证据与知识整合

### [ASR SLD v1](https://arxiv.org/html/2311.04534v1)

§3–4 和 Table 1–2：晚融合 decoder-only GPT2，在 CE 之外为离散语音 token 增加平滑的目标分布约束。LibriSpeech WavLM test-other WER 7.0（mask）、7.2（CE）、6.7（SLD），HuBERT 则 6.6、6.4、6.1。硬 CE 在 HuBERT 已改善，而 WavLM 的 KL-only 也达到 6.7，不能说组合两项在各档均不可少。仅测所选 tokenizer 上的 ASR WER，不延伸至吞吐或音频生成，不改 Ch23。

### [TEAL v1](https://arxiv.org/pdf/2311.04589v1)

§§3–4 区分模态 tokenizer、语言骨干和输出模态 decoder：后者仍承担特定空间/时序的解码，不因统一 token 就消除。COCO Table 1 在作者列同 `0 PT/0.6M FT` 下，CIDEr 128.8 vs LLaMA-Adapter v2 的 122.2，但 baseline 引自原报告，无每项同训练实现的实跑核验；129M PT BLIP2 145.3 不是等预算对照。作者采用既有 tokenizer 和训练 adapter 模块；冻结骨干并不证明零训练/部署代价或通用优势，仅报 Ch23 的接口取舍例。

### [LongQLoRA v1](https://arxiv.org/html/2311.04879v1)

§§2–3 的 Position Interpolation、QLoRA 与 shifted attention 本身都沿已有机制。Table 6 固定 7B、1000 steps、RedPajama 训练，测评从局部换全局，PG19 PPL 8.51→7.96、Proof-pile 3.07→2.73。§3.2 披露长长度与短长度的权重量化口径不一，不能把跨长度数据都视为同精度趋势；Table 3 的全微调 LongLoRA 在 8K Proof-pile 7.93，优于 LongQLoRA 7.96。只采训练省资源与测试能读上下文之外的局部质量对照，不认为已证明 12K 通用任务、部署吞吐或现成后端兼容。

### [AutoChip v1](https://arxiv.org/html/2311.04887v1)

§§III–VI Table IV 把一次生成、不同时长的反馈循环和全历史/近一轮分别比较。120 个 HDLBits 任务以既定 Verilog 编译/仿真 testbench 判断；表中合并模型设置在 5 轮和 10 轮的排序并不单调，额外 token、编译与仿真付费，未做等工具预算的因果保证。成功定义是给定测试达标，不覆盖功能规格全部行为、时序收敛或硬件验收。仅采用正常设计验证的分责，不作安全攻击能力陈述。

### [GBLM-Pruner v1](https://arxiv.org/html/2311.04902v1)

§2/3.1：在 128 段各 2,048-token C4 calibration 算梯度，为权重/激活剪枝敏感度加一阶项；无权重更新并非无反传。§3.2 Table 2 的 WikiText 验证：无结构 50% 多组优于原方法，2:4 往往被 SparseGPT 反超，4:8 的模型依赖另看；§3.3 单任务趋势也不一致。五个重抽组数据只支持所试 7B/50% 的校准稳定性；A100 40/80 GB 是实验设备，不意味着有同质量真实批量/延迟收益。不用其为通用稀疏执行背书。

### [RoFormer v5](https://arxiv.org/html/2104.09864v5)

[v4](https://arxiv.org/html/2104.09864v4) 与 v5 的旋转矩阵和实验结论没有新增变化；新版附录把最后一个 pair 的正弦支按其矩阵修为 `(-x_d, x_{d-1})`，还纠正 Appendix A.1 式 (26) 的投影下标以及有向相位差。直接照抄旧的逐元素式最后两坐标会算错，但没有证实常用 kernel、模型权重或性能变过；[Ch13 的二维矩阵](../../../../books/part-02-model/13-position-encoding.md#rope把位置变成旋转)已给正确映射，无需写入，待非作者核已有覆盖。

### [TSLD v2](https://arxiv.org/html/2308.06744v2)

[v1](https://arxiv.org/html/2308.06744v1)已有按教师置信度加权的蒸馏方案。v2 §5.1/表 1 的 PTB PPL 对照将全精度、W4 PTQ 和 W2 QAT 的激活标签由 32 改为 16，原有数值并未随标签跳动；新增 L2L+Logit GPT-2 0.8B `17.80`、OPT-6.7B `11.75` 等原表空缺。v2 的训练实验标 A100 40 GB，早版附录 A100 80 GB 的 10,000 次单 kernel 计时不是该训练对照。没有相同配置重跑的证据，不从纠错推出节省显存或吞吐。

### [mPLUG-Owl2 v1](https://arxiv.org/html/2311.04257v1)

[11-09 arXiv 同期榜](../_sources/daily-20231110/DISCOVERY.md)的 New #16 与 [v1 §3.3、§4.3 Tables 5–7](https://arxiv.org/html/2311.04257v1#S4.SS3)对齐。本窗只采用此前已查模型卡不含的实证。模型在语言解码器中保留共享注意力，并在部分映射和归一化按模态分参数，不是把视觉端完整切成第二个模型。Table 5 联合指令数据行加入模态适配时 MMLU 51.6→52.8、BBH 43.2→45.0；只用多模态指令时 MMLU 为 45.4／46.1，不能说仅换数据或仅换投影就会保文本性能。Table 6 解冻视觉端可局部改善且使 MMBench 退步，逐层学习率是另一个条件；Table 7 将视觉 query 从 64 增至 128，TextVQA 42.5→44.4，但 MMBench 64.5→63.6，不能推出统一最优长度。比较依赖同系列骨干、既定训练人口及指标，不从此表推出等成本、单位 token 无损或真实部署收益。Ch23 已明确早共享交换与模态专用容量的取舍，并要求分别回归原能力与新模态；不将一次配对写成新通则。

### [DeepSeek-Coder PR #24](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24)

[PR 实际落地 diff](https://github.com/deepseek-ai/DeepSeek-Coder/pull/24/files)，11-09 14:56:10Z 公开开帖、15:26:27Z 合并，都属本窗。新 SFT 脚本对输入前缀与 batch 的 padding 不计监督损失；示例使用 BF16、ZeRO-3 分片，并在保存时 gather 16-bit 权重。另增指令版 HumanEval 脚本，以模型的 chat template 编码，使用模型 EOT 作为停止符、不采样、上限 1024 个新 token，再从生成结果抽取代码并进行功能打分。[Ch29 正文](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子)已区分模板契约和监督掩码，不另写一个机制。只证明公开制品分责与参数，未运行评测、未读后续 README 成绩为本窗结果，不证明漏洞、安全隔离、吞吐或准确率。

### [Syntax-Guided Transformers v1](https://arxiv.org/html/2311.04364v1)

[#57 §5 Table 5](https://arxiv.org/html/2311.04364v1#S5.T5)在 ReaSCAN 的三个重复中比较四个设置：无改动宏均值 81.02，仅权重共享 80.10，仅依存掩码 80.29，两项同时 85.22。其中 C1 从 75.85 到 92.55，C2 却从 25.03 到 21.77。作者以依存关系限制可见交互，另让编码路径共享权重；单开掩码没有宏均值收益。只在该合成指令与解析条件下报告联合配置，未测开放文本解析错误或真实视觉噪声，训练时长说明也不是四组逐项成本对照。

### [GPU/IPU Benchmark v1](https://arxiv.org/html/2311.04417v1)

[#80 §3.1 Table 3](https://arxiv.org/html/2311.04417v1#S3.T3)对所测方阵 GEMM 尺寸取几何均值，并归一至 V100 FP32：A100／GC200 在 FP32 是 1.30／2.55，在 FP16 是 10.64／6.00。[Table 2](https://arxiv.org/html/2311.04417v1#S2.T2)分别使用 PyTorch/CUDA 和 TensorFlow/Poplar，不能把反转纯归因于硬件；BERT 环节是算子分解且两侧可测 batch 范围不同，不是完整模型测评。无实际服务输入输出、并发、TPOT 或 SLO 证据，不据此选硬件。

### [Rethinking Benchmark and Contamination v1](https://arxiv.org/html/2311.04850v1)

仅取 [#246 §5 Tables 5–6](https://arxiv.org/html/2311.04850v1#S5.T5)的防御测量。MMLU 的 Algebra 已标注对照，词面检测在原样及跨语言两组 F1 为 0.926／0，论文的语义复核分别为 1.000／0.990；HumanEval 的独立对照同样区分原样命中和语义检测，不能合并估计实际污染率。依赖可查语料及人为构成的正负样本，对未知训练数据不能证明无污染，也不能从检测结果替代行为或运行时证据。[Ch66 正文](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据)已有独立正对照与证据区分。不采用污染或规避操作。

### [Zelda v2](https://arxiv.org/html/2305.03785v2)

#373 [v1](https://arxiv.org/html/2305.03785v1)已有提示扩展机制；v1 的模糊测试 Table 5 在 v2 移至 Table 6。本次采用新增 [§5 Table 5](https://arxiv.org/html/2305.03785v2#S5.T5)对 News 数据中四个会触发扩展的查询做 P@10 消融：water sport 的 AP@10 0.79→1.00，food 0.82→0.79。不是随机抽样的全查询收益，也没有部署成本或隐私保证；不把旧提议重算成新。

### [CoT as a Disentangler v2](https://arxiv.org/html/2305.18869v2)

#397 [v1](https://arxiv.org/html/2305.18869v1)已有随机两层 MLP 和分解式推理对比；[v2 Appendix C 的 Fig. 9](https://arxiv.org/html/2305.18869v2#A3.F9)新增 100 个上下文示例时的标签／输入噪声与任务形状偏移，不是旧版图 9 的滤波诊断。对训练时维度 10、隐藏节点 8 的小 GPT-2，对应测试轴上隐藏节点至少 4、维度至少 6 时，作者报告分步骤模型近似稳定；再缩小任务，直接 ICL 改善、分步骤模型也可能反退。只支持该生成任务与已知结构，不推广到自然语言或通用 OOD 稳健性。

### [LogicGuide v2](https://arxiv.org/html/2306.04031v2)

#401 [v1](https://arxiv.org/html/2306.04031v1)已有合成逻辑验证训练。[v2 §4.4 Fig. 6](https://arxiv.org/html/2306.04031v2#S4.F6)新增 120 条随机选出的正确合成题解分别作 SFT、GPT-3.5 Turbo 在外部多选数据做 zero-shot：ReClor 基座 52.5%，用未带 LogicGuide 轨迹 58.3%，用带 LogicGuide 轨迹 65%。模型没有显式调用训练时的验证器；只证据化该任务和有限样本的迁移结果，不证明每个 LegalBench 子任务都提高，不是法律正确性或线上验证保证。

### [Task Diversity Threshold v2](https://arxiv.org/html/2306.15063v2)

#411 [v1](https://arxiv.org/html/2306.15063v1)已有任务多样性转折。v2 新 [§3.3 Figs. 7/13](https://arxiv.org/html/2306.15063v2#S3.F7)在受控线性任务中扫正则和容量：weight decay 横跨三数量级使阈值降低，却使预测表现变差；增宽 embedding 在作者范围内改变 small PT 阈值，但没有改变 base PT，增深只测 small PT。阈值来自对两种预测器拟合的区分，不是通用样本效率或 LLM 扩展法则。

### [SECToR v2](https://arxiv.org/html/2309.08589v2)

#452 [v1](https://arxiv.org/html/2309.08589v1)已有按位数自训练课程。新版 [Appendix H](https://arxiv.org/html/2309.08589v2#A8)比较起跑方式：582M ByT5 有监督一次联合学 1–6 位，作者报告 slow 加法在所测格式可泛化到 9 位；这不是已证明可取消后续自训练课程，后者仍用当前可做的位数生成下一阶段的监督。未报告共同等预算配对或脱离固定答案格式的能力，不据此重写课程机制。

### [TextBind v3](https://arxiv.org/html/2309.08637v3)

#453 [v2 §4.3 Table 4](https://arxiv.org/html/2309.08637v2#S4.T4)评多轮时指令与响应的多样性，不是角色配置，也不是 v3 的模型间人工对照。[v3 §6.4 Table 4](https://arxiv.org/html/2309.08637v3#S6.T4)随机抽取 100 个上下文，由 3 名评审按 1–4 分评价；MIM 对 LLaVA 的均分为 3.39 对 2.93，但按单项平均分至少 3 的比例是 0.70 对 0.89，方向相反。作者报 Krippendorff α=0.75，不能替代指标口径。样本取自作者整理的评价集，不当作线上多模态正确率，也不从均分推出全分布胜出。

### [CoCA v2](https://arxiv.org/html/2309.08646v2)

#454 [v1](https://arxiv.org/html/2309.08646v1)已有 passkey 检查；v2 [§4.4 Tables 4–5](https://arxiv.org/html/2309.08646v2#S4.T4)增加同一系列模型在动态 NTK 缩放因子下的两种测量。长度 8192，CoCA factor 4、8 的 PPL 是 58.49、57.51，passkey 准确率却是 0.61、0.45。模型在 512 训练长度设置下得到，受控取回和 PPL 衡量的不是同一种能力；未验证生产上下文、吞吐或通用回退阈值。

### [PRESQUE / QuRe v1](https://arxiv.org/pdf/2311.04659v1)

#180 [v1 §4–5 Tables 4、6](https://arxiv.org/pdf/2311.04659v1#page=6)保持 NLI 骨干，在字面蕴含之外考虑语境中另一种可选量词，按候选区间评估而非单个标签。在 QuRe 的 RoBERTa-large 行，整体 F1@5 从 21.7 到 26.3，HIT@1 仅 24.0 到 25.1；Fully 的交叉熵反从 5.64 升至 5.74。HVD 是另一份人工解释分布，不能和 QuRe 混算成普遍“20%”改善；[ACL 正式发表](https://aclanthology.org/2023.emnlp-main.38/)在 12 月，不回填为本窗额外事件。

### [Linguistic Generalization v1](https://arxiv.org/pdf/2311.04900v1)

#265 [v1 §3 Table 4](https://arxiv.org/pdf/2311.04900v1#page=10)在新动词实验中对同一个词比较不同语境的 MLM 概率，以免词频直接左右判断；主动 SO、OS 与被动 SO、OS 分列。RoBERTa 微调同构准确率 79.2，条件准确率主动 SO 66.7、OS 53.6，被动 SO 44.8、OS 39.5，不能把同构表现当作抽象结构已学会；BERT 被动则是 54.4、55.7，差异并非各骨干同向。旧仓有实验脚手架，不采用为已定时公开的同表结果；[出版方登记](https://api.crossref.org/works/10.1162/tacl_a_00608)的首次在线日期为 11-13。只收指定词与模板对照，不推通用句法推理。

### [InstrumentGen v1](https://arxiv.org/html/2311.04339v1)

#283 Cross 已与同版 v1 去重；[提交时间](https://arxiv.org/abs/2311.04339v1)为 11-07 20:45:59Z，晚于当时 19:00Z 截止，按实取公告榜归 11-09 北京，不用提交日替代。§2–4 把音高与乐器条件拆开，并用固定提示下跨音高的音色距离验收一套样本。在 [Table 1](https://arxiv.org/html/2311.04339v1#S5.T1)的 NSynth 测试，CLAP 条件 vs 元数据条件的音色距离 1.236 vs 1.813（低为好）、CLAP 分 0.691 vs 0.487，但 FAD 1.692 vs 1.631 反退。NSynth 从 16 kHz 重采样到 44.1 kHz 不增加源频带，既不证明实际全频质量，也不证明真实文本提示都能复现此对照。

### [Oobleck v2](https://arxiv.org/pdf/2309.08125v2)

#451 对比 [v1](https://arxiv.org/pdf/2309.08125v1#page=12)、[10-23 SOSP 原表](https://xinjin.github.io/files/SOSP23_Oobleck.pdf#page=12)和 [v2 §§7.2/7.4 Tables 2/4](https://arxiv.org/pdf/2309.08125v2#page=12)。同为 WikiText、TF32、每 10 分钟故障的该组，GPT-3 6.7B 的 Varuna 基线 0.26→0.12 samples/s，不计 checkpoint 的对照 1.98→0.36，Oobleck 仍为 3.55；BERT-Large 的 Varuna 173.52→168.15。§7.4.2 的 Varuna 浪费上界由 75% 更新为 95%。因此新版较大的相对倍数来自基线修正，不是 Oobleck 新加速；作者未单独给这次更正的重测日志，不当作任意故障率、网络、设备或停机目标保证。

### [Robot 3D Scene Understanding v2](https://arxiv.org/pdf/2209.05629v2)

#329 [v1](https://arxiv.org/pdf/2209.05629v1)是以文本中的物体或结构作房间分类；[v2 §§5.4/6 Table 2](https://arxiv.org/pdf/2209.05629v2#page=7)加入逐帧视觉语言分类与按房间累加图像类分数的对照。微调 BLIP VQA 的 nyuClass 两项分别 67.9%（图像）、68.6%（房间），零样本 CLIP 表中未指定物体标签的测试列为 26.5%／36.5%。这是监督、模型和聚合均可能不同的协议，不是只换骨干或融合的因果效应。标注空间和既有房间划分限定结果；不证实实时机器人感知、主动规划或跨建筑通用性。

### [Robust KDE Transformers v3](https://arxiv.org/pdf/2210.05794v3)

#333 [v2](https://arxiv.org/pdf/2210.05794v2#page=9)已有 Transformer-MoM 与 SPKDE，不重收。v3 [§§3–4 Table 1](https://arxiv.org/pdf/2210.05794v3#page=7)增加 FourierFormer-MoM 条件，在 WikiText-103 的 clean／受扰测试 PPL 给出 33.14／50.96，而同表普通 Transformer-MoM 为 34.68／52.14；两种骨干不同，不能把差异纯归因于 MoM。SPKDE clean 测试 PPL 也从 v2 的 34.18 变为 v3 的 32.18，不能把这个数字当作新增算法或无成本改善。只采用列明的防御结果，不采用攻击实施，不声称跨任务防御或服务吞吐。

### [Concept-Centric Transformers v3](https://arxiv.org/pdf/2305.15775v3)

#392 [v2 §5.3/Appendix C.6](https://arxiv.org/pdf/2305.15775v2#page=16)已有 ImageNet 前 200 类的试验。v3 [Appendix C.6 Figs. A-12、A-13](https://arxiv.org/pdf/2305.15775v3#page=21)新增标签规模与槽容量扫描：选定的 BO-QSA 配置以 50 个潜在概念超过 ViT-S 的小标签集结果，但到约 800 类及以上相近或落后；在 1,000 类扫描中，150 个概念是一个超过对照的设置。它改变的是固定瓶颈是否仍够用，不是证明概念有唯一语义、解释真实因果或额外槽免费；未重现实验。

### [COVAP v1](https://arxiv.org/html/2311.04499v1)

#110 [§§III–IV Table VII](https://arxiv.org/html/2311.04499v1#S4.T7)复用 DDP 梯度桶，按计算与通信重叠来选择桶的轮转频率；过大桶另拆，误差反馈仍有计算与延迟代价。作者的 8 节点、每节点 8 张 V100 16 GB、30 Gbps 网络设置，GPT-2 的 DDP-overlap 对 COVAP 是 28296.9 对 9635.4 秒、loss 1.922 对 1.937；BERT 是 729.8 对 336.4 秒、准确率 94.58% 对 94.44%。这里是该训练设置的时间和质量配对，不是纯通信时延、任意网络的等质加速或独立复现。Ch36 已要求用整体关键路径而不是位宽判断压缩收益；本次只留该调度的条件化实例。

### [MultiFusion v2](https://arxiv.org/html/2305.15296v2)

#391 仅留确版差额供恢复：[arXiv v1 Table 2](https://arxiv.org/html/2305.15296v1#S4.T2)没有 MultiFusion 纯文本行；[v2 Table 2](https://arxiv.org/html/2305.15296v2#S4.T2)新增同模型纯文本／额外给参考图的交错输入配对，双对象颜色均正确为 21.66%／58.35%，纯文本 Stable Diffusion 为 29.92%；[v2 Appendix C Table 6](https://arxiv.org/html/2305.15296v2#A3.T6)动物子集两种 MultiFusion 输入均为 21.38%。[现行 NeurIPS 正式稿 Table 2](https://papers.neurips.cc/paper_files/paper/2023/file/ba8d1b46292c5e82cbfb3b3dc3b968af-Paper-Conference.pdf#page=6)有同一纯文本行，但不证明 [OpenReview 同题记录](https://openreview.net/forum?id=9ych3krqP0)在北京 11-03 首次可见时的附件也含该行。确版数字经[分批独审](../_sources/daily-20231110/ADDITIONAL-REVIEW.md)核对；当窗增量归属未决，以上数值不作为本窗正面证据，无 Books 采用。

### [Long Meeting Summarization v3](https://arxiv.org/html/2310.19233v3)

#484 [v2](https://arxiv.org/html/2310.19233v2)未有此附录；[v3 Appendix A.1 Table 5](https://arxiv.org/html/2310.19233v3#A1.T5)对 862 个域外 MeetingBank 市议会测试片段加同模型配对，片段／参考平均 2892／87 tokens。GPT-4 分块后重汇总对截断的 ROUGE-L 为 18.93 对 18.68，ROUGE-2 反为 10.85 对 10.87；GPT-3.5 的 ROUGE-L 则是截断 18.31、重汇总 17.52。只说明该测试指标不能一致判定输入处理方式；不据此断言事实、隐私、跨段责任保真或节省调用成本。

### [Generation Robustness Evaluation v2](https://arxiv.org/html/2305.14453v2)

#387 [v1](https://arxiv.org/html/2305.14453v1)是 GLUE 分类；[v2 §§3.4、4 Tables 2/4](https://arxiv.org/html/2305.14453v2#S4.T2)新增生成任务，分别用 XSum 测试与 CommonGen、SQuAD 验证划分。在 XSum，GPT-2／T5 的干净 ROUGE-L 为 0.209／0.283；同一个表面输入变化条件的 ROUGE-L 保持率为 0.94／0.98，SQuAD 同行 ROUGE-1 保持率为 0.91／0.98。分母是同模型同任务的干净分数，不是相同的绝对分，也不保证语义或事实正确。只收防御对照和测量口径，不采用形成变化的步骤或攻击操作。

### [FCVP v1](https://arxiv.org/html/2311.04390v1)

#69 [§§V–VI Table II](https://arxiv.org/html/2311.04390v1#S6.T2)把模拟训练得到的视觉动作建议与用真实数据单练的约束判断分开。10 人每人 24 次、两种衣物与有限静态姿势；与 Vision Only 比，成功覆盖手臂比例为 0.81±0.21 对 0.71±0.17，作者定义的平均接触力违例量为 0.089 N 对 0.39 N。240 是重复试次，不是 240 名独立参与者；该违例量不是最大接触力、伤害率或已验证的安全边界。只记测量与职责拆分，不引用控制参数或真实操作流程。

### [SAFE v1](https://arxiv.org/html/2311.04464v1)

#96 [§III、Fig. 4、§IV Table III](https://arxiv.org/html/2311.04464v1#S4.T3)中，SAFE 冻结主干、训练新的注意力池化读出并在推理混合新旧读出，SAFE-A 再加 adapter。ViT-B/16 的 ImageNet 16-shot，SAFE 在 ImageNet／Sketch／R 三列为 74.2／50.2／78.1，SAFE-A 为 75.2／49.8／77.4，零样本 CLIP 为 66.7／46.2／74.0。表中零样本 CLIP 不是同训练条件的只换池化消融；[Fig. 5](https://arxiv.org/html/2311.04464v1#S4.F5)也显示混合系数的影响因测试分布而异。不推出统一最优混合或加 adapter 保证域外提高。

### [Blurry Video Compression v1](https://arxiv.org/html/2311.04430v1)

#288 [§4 Figs. 3/5](https://arxiv.org/html/2311.04430v1#S4.F3)把保留采集模糊与编码清晰派生画面设计成不同重建目标，各用自己的参考图评价；不能跨两种参考直接比较绝对 PSNR。Fig. 3(c) 的清晰目标率失真曲线端点斜率为 10.80 对该设置较优串联基线的 7.86 dB/Bpp，不是每个码率上都提高该数值；Fig. 5 给定性配对。只证据化采集内容与派生版本必须指定不同保真对象；未验证视频模型、上线吞吐或恢复未经观测的细节。

## 5. 缺口与下一步

- **本窗终态保留项：** [Noether 独审](../_sources/daily-20231110/INDEPENDENT_REVIEW.md)和[主线程改后复核](../_sources/daily-20231110/ADDITIONAL-REVIEW.md#改后与整日复核)已核剩余实稿、两处隔离及来源停止位置；当前没有待执行的审阅、书稿写入或复核。以下外部项不用于本窗正面证据、Books 采用或无遗漏断言。只在满足列明条件后定点重开。
- **外部保留：[#391 MultiFusion](#multifusion-v2)。** 已核 #391 arXiv 11-09 公告和该确版差额；缺 [OpenReview `9ych3krqP0`](https://openreview.net/forum?id=9ych3krqP0) 北京 11-03 公开时绑定的附件，现行正式稿同表不能回填早稿。保留 §3 原日期和受阻状态；不计当窗正面证据、不进入 Books、不支持无漏项结论。仅取得能绑定窗前公开时点的原附件／固定快照，或者直接证明该行在本窗独有的公开版本差分时，重比 Table 2 纯文本臂并判归属；不重审已核数值。
- **确版隔离：** [#55 Circuit Probing、#181 MALMEN、#260 DAMEX](../_sources/daily-20231110/DISCOVERY.md#12-19-具名公开日期与早期模型卡)和 [#266 GENOME、#267 GBLM-Pruner](../_sources/daily-20231110/DISCOVERY.md#先行记录的具名隔离)有窗前的具名同家族公开记录，但历史附件无法绑定到对应公开时点。只接受带可见时钟的同期公开确版、出版方固定附件或足够定位具体 v1 独有实验的差分重开；不证明各表相同、不作正面证据、不给 Books。#267 不改变已有 arXiv 日。
- **来源保留：** [各机构具体重开条件](../_sources/daily-20231110/DISCOVERY.md#日级机构续查与可接受的恢复范围)及[终核前的定点补查](../_sources/daily-20231110/ADDITIONAL-REVIEW.md#改后与整日复核)。Google／DeepMind、Meta、Moonshot、MiniMax 的替代入口只支持上述切片或时间边界，没有可在本窗继续审阅的定日技术正文；不记为零。Qwen／智谱 Git 时钟不代公开发布，DeepSeek 的 Coder 交付不代官网，Seed 当前 11 项不代历史全集。单分类回放只在取得本窗有效历史页后用于补查实际增量，不重跑已核总榜。腾讯仍暂停。

## 6. 复核

[非作者首批回执](../_sources/daily-20231110/CALIBRATION.md)核六项实稿与一项新修订，发现一项可能的先行同稿并隔离。此次仅此切片；高信号排除、其余候选和来源仍未进入整日验收。

2026-12-19 非作者 Noether 独核 #16 的同期榜、早期固定模型卡、v1 表 5–7 和 Ch23 实际正文；新消融准入、必要证据及已有覆盖均通过。另核 #55/#181/#260 的公开记录与新旧范围：前两条不按现摘要给早稿逐表背书，已把 #55 收窄到参数级消融；#260 正式稿与 v1 表 2 一致，但未绑定窗前版本的同数值。此回执仅覆盖四项，不代整日验收。

早期 [Noether 局部复核](../_sources/daily-20231110/INDEPENDENT_REVIEW.md)核后到证据、10 项代表排除及 #459/#502，指出 #453 父版表描述及七个需要继续的线索。作者已纠正父版表并处理七项，非作者复核只复用未变部分；#391 的受阻状态和两项保留后的计数另核。

复核者：主线程（非 11-10 候选作者，复用 Noether 独立回执）

结论：通过

逐项覆盖 33 个表内家族、代码制品和重要修订、代表与安全边界排除、来源实际入口与停点，以及各 Books 处置。确认 #453 父版为多样性表、#350 非新增训练对照；#267/#391 保留原候选日期但独立于 31 项正面证据。OpenAI 和 FAIR 新恢复的切片及其限制见[最终回执](../_sources/daily-20231110/ADDITIONAL-REVIEW.md#改后与整日复核)。没有应写未写的 Books；其余确版与历史目录是外部恢复项，不宣称来源全覆盖。格式与一致性验证通过，未运行论文代码或复现实验。
