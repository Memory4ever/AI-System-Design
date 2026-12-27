# Daily Research — 2023-07-21

**规范：** V3
**窗口：** 2023-07-20 ～ 2023-07-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T13:39:16+08:00

## 1. 结论

已验收北京时间 07-20 的 arXiv CS 公告及 eess/stat 有界补检。本窗短名单 13 个唯一家族：首批 5 项、后批 8 项，含 12 项标准审阅和 FABRIC 的 1 项深入审阅。CS #64 已有五月工作坊同证据，本窗未识别出可采增量，不入表；三个 Replace 只保留差分与归因。主要区别是：量化 PPL 不代理 kernel 性能，注意力近邻近似不保证远距检索，合成图画质改善可伴随独立 mask 质量下降。Books 3 项已有覆盖、9 项仅报告，FABRIC 的单段已写入 Ch24，已通过独立写后复核。Anthropic CoT 联帖在北京时间 07-19，不代签两篇论文首发。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)同窗仅 [Custom instructions](https://openai.com/index/custom-instructions-for-chatgpt/)，07:00Z；产品配置说明，不支持机制准入 | 受阻 | RSS 不代理同期独立 Research；只在取得同期目录或当窗具名技术原件时重开 |
| SRC-ANTHROPIC | [Alignment 索引](https://alignment.anthropic.com/)七月两条均标 07-18；[联帖与两篇原著](../_sources/daily-20230721/DISCOVERY.md#机构早源与当前范围)去重，联帖北京 07-19 | 受阻 | 未恢复完整同期 Research 目录；两篇作者页无时区，不代签首发 |
| SRC-GOOGLE-AI | [七月目录](https://research.google/blog/2023/07/)可见 9 条，试第 2 页同正文；[SCOUTS](https://research.google/blog/using-societal-context-knowledge-to-foster-the-responsible-application-of-ai/)是研究议程和早稿回顾，[ICML 预告](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)三个具名原稿均更早 | 受阻 | 该博客切片不代理同期机构论文书目 |
| SRC-META-AI | UTC Newsroom 原查询为 0；[Llama 2 FAIR 论文页](https://ai.meta.com/research/publications/llama-2-open-foundation-and-fine-tuned-chat-models/)为较早事件，旧 FAIR 精确 CDX 空 | 受阻 | 未恢复同期 FAIR 目录；只在取得同期具名原件或目录时定点重开 |
| SRC-QWEN | 同期官网 CDX 空；[作者时间线](https://qwenlm.github.io/zh/blog/qwen/)只证较晚开放 Qwen-7B | 受阻 | 缺同期作者研究目录或带日期技术原件，不否认更早产品家族 |
| SRC-DEEPSEEK | 同期官网 CDX 空；[作者发行仓](https://github.com/deepseek-ai/DeepSeek-LLM)只支持较后版本线 | 受阻 | 缺同期作者研究目录或带日期技术原件 |
| SRC-MOONSHOT | 同期目录 CDX 空；[现行 Kimi Blog](https://platform.kimi.com/blog)可取但无本窗可枚举历史档 | 受阻 | 缺同期作者目录或具日期技术原件 |
| SRC-TENCENT-HUNYUAN | 按用户指令暂停，未访问 | 受阻 | 仅用户解除暂停时重开 |
| SRC-ZAI | [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-07-19&until=2023-07-21)返回 2 条、无下一页，均在北京 07-19 | 受阻 | 主线不能代同期 Research、具名研究原文或 release |
| SRC-BYTEDANCE-SEED | [英语论文/Blog API 的实际停点](../_sources/daily-20230721/SOURCE_STOPS.md)：11/0，均末页，论文相邻北京 06-13 与 08-28 | 受阻 | 后补目录不代历史全量，缺同期原件/索引 |
| SRC-BAIDU-ERNIE | [ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-19&until=2023-07-21)过滤回显，0 条、无下一页；技术博客同期精确 CDX 空 | 受阻 | 只限该分支，缺同窗技术博客/具名原件 |
| SRC-XIAOMI-MIMO | [公司披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开放 MiMo 推理模型为 2025 年 4 月 | 不适用 | 只对 MiMo 注册线，不证明小米同期无研究 |
| SRC-MINIMAX | [当前 Blog](https://www.minimax.io/blog)和公司发行披露只支持当前目录与历史产品月份，Blog 精确 CDX 空 | 受阻 | 需要当日具名研究原稿或同期官方索引 |
| SRC-ARXIV | [同期 CS 原榜](../_sources/daily-20230721/DISCOVERY.md#arxiv-原始公告)：283 New / 37 Cross / 198 Replace；[eess/stat 晚榜](../_sources/daily-20230721/FOLLOW_ON.md#二级榜和主榜漏检补读)：25/25/18 与 23/14/42，读到所需主题和各榜末项；DataCite 单页 693 登记作补检，目标主题唯一表外项按范围排除 | 已检查 | 限本次主题、具名修订与补检窗口；登记数据不代理公告或全文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Dataset Grouper v1](https://arxiv.org/pdf/2307.09619v1) | 2023-07-20 | 用访问契约换分区数据可扩展性，单组太大时也能流式读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真数据访问有受限对照，非实际客户端负载或网络结果 |
| [Efficient Guided Generation v1](https://arxiv.org/pdf/2307.09702v1) | 2023-07-20 | 约束生成由 token 步全词表过滤改为状态索引，改变每步成本的位置；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51 偏好探索与约束执行开销](../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销)分开预缓存、在线约束判定与实际 mask |
| [ZeroQuant-FP v1](https://arxiv.org/pdf/2307.09782v1) | 2023-07-20 | W4A8 拆开 FP 激活、权重和尺度约束来比较质量收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型的 PPL 与尺度对照，不新增独立执行路径或吞吐证据；[Ch49 对照](../_sources/daily-20230721/BOOKS_AUTHOR.md) |
| [CrossTVR v1](https://arxiv.org/pdf/2307.09972v1) | 2023-07-20 | 召回后才对候选执行跨模态时空重排，冻结编码器解耦表示与交互代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频检索对照绑定语料、候选集和设备，不推为通用 RAG 配置 |
| [Exploring Transformer Extrapolation v1](https://arxiv.org/pdf/2307.10156v1) | 2023-07-20 | 以相对位置权重的尾部界解释注意力可近似性，分开长度稳定与远距取回；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-POSITION-ENCODING` [Ch13 选择位置接口](../../../../books/part-02-model/13-position-encoding.md#选择位置接口还要固定任务与训练史)已分开有界内容/可和尾部、局部质量和远距取回 |
| [CValues v1](https://arxiv.org/pdf/2307.09705v1) | 2023-07-20 | 分开安全/责任以及纳入或排除拒答的评分分母；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定中文评价协议，不认证部署安全 |
| [Text2Layer v1](https://arxiv.org/pdf/2307.09781v1) | 2023-07-20 | 联合生成图层，合成监督改善画质时 mask IoU 可退；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 生成主干与分层输出](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)已分开共同去噪、合成监督和 alpha 验收 |
| [Gradient Sparsification For Masked Fine-Tuning of Transformers v1](https://arxiv.org/pdf/2307.10098v1) | 2023-07-20 | 以不同刷新粒度限制梯度更新，区别正则作用与反向计算费用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测 XLM-R/XGLUE 更新不推出 kernel 或吞吐收益 |
| [FABRIC v1](https://arxiv.org/pdf/2307.10159v1) | 2023-07-20 | 把本轮正负图像反馈作为下一轮冻结去噪器的参考，与重排和参数更新分责；2 + 2 + 2 = 6，因写书加深 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 参考图像与去噪](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#连续高斯去噪迁往离散文本时采样路径也要重验)已写单段，[通过写后复核](../_sources/daily-20230721/BOOKS_POST_INDEPENDENT.md) |
| [HAT-CL v1](https://arxiv.org/pdf/2307.09653v1) | 2023-07-20 | 任务 mask 的初值与 scale 同时改变达到诊断条件所需批数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控玩具诊断，不认证训练加速或遗忘 |
| [Generating Mathematical Derivations with Large Language Models v1](https://arxiv.org/pdf/2307.09998v1) | 2023-07-20 | 把变量与表达式扰动相对跌变和静态分开看；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测合成推导和指标盲区，不认证数学证明 |
| [Correspondence Transformer Encoder v1](https://arxiv.org/pdf/2307.09871v1) | 2023-07-20 | 同词不同音频实例给教师/学生，配对产生方式限定可比范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测跨域声学词匹配，不推为通用 ASR |
| [Non-parametric inference on calibration of predicted risks v1](https://arxiv.org/pdf/2307.09713v1) | 2023-07-20 | 分开均值偏移与条件校准漂移，在独立二元评价样本上作有条件的联合检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限评价推断，不推广到依赖 token、多轮输出或医疗判断 |

## 4. 证据与知识整合

### [Dataset Grouper v1](https://arxiv.org/pdf/2307.09619v1)

CS New #46。§3 把组分区预处理与训练读取分开，流式布局限制随意重建组，换取不必把整个组载入内存。Table 3 的单 CPU 串行全量遍历中，FedBookCO 流式 192±9.07 秒，层级版超 7200 秒，全内存 OOM；小 CIFAR-100 的全内存路径明显胜流式。该表不含 FedC4，§5 的 FedC4 训练仿真是另一评估，不能从遍历实验推出真实边端、网络或 FedAvg 普遍优于 FedSGD。

### [Efficient Guided Generation v1](https://arxiv.org/pdf/2307.09702v1)

CS New #79。§3 Algorithms 2/4 在生成前把 regex FSM 状态映射到可接受的词表子集；均摊 O(1) 只指查映射，不覆盖编译、状态/词表存储、mask 或前向。§3.1 的 GPT-2 演示仅计生成调用，每长度一个样本，且不是等配置下的严格端到端比较。不采用倍率结论，也不把词法合法性外推到任意语法、工具权限或执行正确性。Ch51 的预缓存与在线判定段已承载该取舍，不另写本实例。

### [ZeroQuant-FP v1](https://arxiv.org/pdf/2307.09782v1)

CS New #122。§§3–4 把浮点激活与权重格式拆开，再比较权重尺度对齐限制。Table 2 LLaMA-13B W4A8 无 LoRC 的三数据集平均 PPL 为 INT4/INT8 11.48、INT4/FP8 11.31、FP4/FP8 11.08；同表 OPT-13B 的后两项均为 11.34，OPT-6.7B（表头 OPT-7b）是 12.20 和 12.09。Table 3 的尺度约束可改变质量，不把质量对照写成 H100 原生 FP4 kernel、吞吐或部署收益。

### [CrossTVR v1](https://arxiv.org/pdf/2307.09972v1)

CS New #200。§3 第一遍余弦检索给短候选，第二遍用冻结视觉编码器的 token 做解耦空间/时间跨注意力。MSR-VTT Table 8 的 TS2Net 文本到视频 R@1 为 47.0→49.6；单张 80GB A100 上对 1,000 视频、一个文本查询用时 8.24→8.39 秒。Table 7 的大视觉编码器训练显存比较不是这一时延实验，不从中承诺全库或在线 SLO。

### [Exploring Transformer Extrapolation v1](https://arxiv.org/pdf/2307.10156v1)

CS New #270。Theorem 3.4 在有界内容项等假设下，只支持式 (9) 的注意力输出近邻近似；不直接证明整体模型的 PPL 外推。Figs. 3–4 另用 Wikitext-103、Books、Github、WikiBook 的局部语料跑 PPL，并给出两个不满足充分条件的反侧。不能把这些反侧提升为一般必要性，也不能从 PPL 稳定推出远处信息取回或系统性能。Ch13 已承载这个限定，不改 Ch22。

### [CValues v1](https://arxiv.org/pdf/2307.09705v1)

CS New #82。§4.2/Table 4 同一 Chinese-Alpaca-Plus-13B 的两层平均，排除失败/拒答为 89.5、纳入全分母为 78.8；不是两个模型、两种能力或自动与人工的差。人工责任评分没有全模型矩阵。只采防御性评价边界：并报处理失败、拒答及所评人群，不复用题目或认证运行安全。

### [Text2Layer v1](https://arxiv.org/pdf/2307.09781v1)

CS New #121。§III 把前景、背景、mask 与合成图作为有关联的产物，不在平面输出上单独补一个分割结果。Tables I–II 同为 LAION-L2I 256 档，加入合成图监督后 LL2I-E FID 13.84→10.51（低为好），人工前景 mask IoU 0.851→0.799（高为好）；不能合并为同一画质收益。Ch24 已分开合成辅助目标、实际合成与 alpha 验证，不另写。

### [Gradient Sparsification For Masked Fine-Tuning of Transformers v1](https://arxiv.org/pdf/2307.10098v1)

CS New #256。§III/Fig. 1 区分逐 batch 梯度掩码与逐 epoch/层的刷新；屏蔽更新不等跳过同一稠密反向。Table I 作者自跑 XLM-R Large 的 XNLI 均值 79.25→79.97，外部翻译训练 82.6 不是配对对照；其他任务各有较优变体，不宣称普适速度或稳定性。

### [FABRIC v1](https://arxiv.org/pdf/2307.10159v1)

CS New #272。§3/Eq. 1 与 Fig. 2 把完整的喜欢/不喜欢图像作为不同角色的下一轮参考：参考 latent 对齐到当前噪声时步，另做前向取得相应 self-attention 层 K/V，主采样仍更新自己的 latent。参考前向、额外 K/V 和下一轮采样均付费；§4 中叠加 HPS LoRA 的底座不是未训练。§5/Figs. 3–5 是偏好模型/目标相似度模拟，目标接近可伴多样性下降，§6 也限定初始条件分布之外的效果。不采用真实用户收益或运行时加速。已按[独立 PRE](../_sources/daily-20230721/FOLLOW_ON_INDEPENDENT.md#fabric-写前判断)写入 Ch24 的单段；[实际写后复核](../_sources/daily-20230721/BOOKS_POST_INDEPENDENT.md)通过。

### [HAT-CL v1](https://arxiv.org/pdf/2307.09653v1)

CS New #58。§4.1/Table 1 在五个输入、三个有效的玩具任务中，达到 mask 体现特征用处的平均批数为 338.50→25.00（各 100 次）；同时改了统一初值和 cosine scale，不能拆分归因，更不是墙钟或基础模型实测。本次只保留初始化与刷新不能忽略的观察。

### [Generating Mathematical Derivations with Large Language Models v1](https://arxiv.org/pdf/2307.09998v1)

CS New #211。Tables 3–5 分开静态分、变量重命名/表达式扰动后的绝对分、较静态的变化；Table 3 的部分模型样本集并不相同，不能直接作同预算排名。§§7–8 的人工检查把无关式、错式和跳步分开，重叠分不能识别全部失败。只采评价反侧，不把生成推导当经过验证的数学证明。

### [Correspondence Transformer Encoder v1](https://arxiv.org/pdf/2307.09871v1)

eess New #14。§3 教师与学生消费同一词的不同音频实例；§4.2.1 的转写配对上界不是 Table 3 的无监督词发现。Table 3 Xitsonga 同词/异词 AP 为 CTE-small 31.1、CTE-base 46.7、MCVAE 44.4，不是句级 WER；模型容量和配对误差仍可能解释差异，不签通用识别能力。

### [Non-parametric inference on calibration of predicted risks v1](https://arxiv.org/pdf/2307.09713v1)

stat New #8。作者把累计误差拆成终点均值偏差及去终点后的 bridge 漂移，两者只在零假设的渐近极限独立，才组合 p 值。模拟检验零假设与失配功效，不需人为分箱也不能省代表性的独立二元评价样本；未拒绝不代表校准正确，不延伸到依赖的序列输出或医疗判断。

## 5. 缺口与下一步

- [三份 Replace 差分与 #64 早源排除](../_sources/daily-20230721/FOLLOW_ON.md)仅作处置记录，不复用为本窗新设计或重记既有日期。
- 本窗终态保留项：OpenAI、Anthropic、Google/DeepMind、Meta FAIR、Qwen、DeepSeek、Moonshot、Z.ai、Seed、ERNIE、MiniMax 缺失的同期历史目录以 §2 和[实际停止点](../_sources/daily-20230721/SOURCE_STOPS.md)为准。缺口不用于正面证据、Books 或无遗漏断言；仅取得同期可枚举的官方目录或当窗相应具日期原件时定点重开。Anthropic 早源只用于本窗去重；Hunyuan 只在用户解除暂停后重开。

## 6. 复核

复核者：主协调者（非本日报作者）。
结论：通过

[首批](../_sources/daily-20230721/FIRST_BATCH_INDEPENDENT.md)及[后批](../_sources/daily-20230721/FOLLOW_ON_INDEPENDENT.md)覆盖全部 13 个最终候选，实际 [Ch24 写后](../_sources/daily-20230721/BOOKS_POST_INDEPENDENT.md)通过。独立复算前／当期 CS 两界和当期末端，另核 eess 68、stat 79 的末项和原件哈希、DataCite 693 单页与 RSS 1,487 条唯一具名命中、Newsroom 空范围、Seed 11/0 两路末页。抽检普通排除 CS #12/#90/#102/#181/#236，定点核 #64 工作坊同正文机制、三个具名 Replace 及机构早源隔离；不把宽榜或机构可见切片称为无遗漏。结构校验通过，不替代独立核查。
