# Daily Research — 2023-07-22

**规范：** V3  
**窗口：** 2023-07-21 ～ 2023-07-21  
**状态：** 完成  
**Books：** 纳入本次  
**检查时间：** 2026-12-22T13:59:13+08:00

## 1. 结论

本稿验收 28 个候选家族：20 个当窗新家族、8 个重要修订。检索实验同时看到选择性补知识的收益与噪声文档带来的反退；声学补件分清领域条件、训练成本、语音表征和评估代理；stat 补件限制了平坦度与泛化的归因和选样收益。同期三个原榜已恢复，不把榜单总量当候选数。Books 整合 Ch23 一段并通过独立写后；Outlines 修订已有覆盖，未写 Ch51。未取到的历史目录和不能确定的首公开项已隔离，见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,487 项按 `pubDate` 查本窗；唯一命中为 [治理承诺](https://openai.com/index/moving-ai-governance-forward/)（07:00Z），不属于技术贡献。Research 路径本窗 CDX 无捕获。 | 受阻 | RSS 范围已检查；缺同期可枚举 Research 目录或具名技术稿。 |
| SRC-ANTHROPIC | [Alignment](https://alignment.anthropic.com/) 的七月部分仅有 07-18 两条；最近 [Research 07-14 快照](https://web.archive.org/web/20230714220622id_/https://www.anthropic.com/research)已读取但在窗前；07-21 治理承诺不作技术贡献。 | 受阻 | 缺本窗可按日裁定的 Research 目录或具名同期技术稿，不以 CDX 零行作结。 |
| SRC-GOOGLE-AI | [Google Research 七月博客](https://research.google/blog/2023/07) 9 张日期卡到末页，07-20 后跳至 07-23；DeepMind [气候综述](https://deepmind.google/blog/using-ai-to-fight-climate-change/)为 07-21 但非新增项目内技术。 | 受阻 | 旧 Publications / DeepMind Research 路径无同窗捕获；博客已查，未恢复完整可日期化书目。 |
| SRC-META-AI | [Meta AI Blog 同期保存](https://web.archive.org/web/20230721074146id_/https://ai.meta.com/blog/)首页止于最新 07-18 Llama 2；Newsroom UTC 日切空；FAIR 旧 Publications 最近存档是 07-13。 | 受阻 | 博客已查；缺本窗 FAIR 可日期化论文列表，不能用 Newsroom 空替代。 |
| SRC-QWEN | [官方模型发布清单](https://github.com/QwenLM/Qwen/blob/main/README.md)明确 Qwen-7B、Chat 及技术备忘发布于 08-03；主页本窗 CDX 无捕获。 | 已检查 | 仅该公开模型线，不等于通义服务历史。 |
| SRC-DEEPSEEK | 主页本窗 CDX 无捕获；[官方 DeepSeek-LLM 仓](https://github.com/deepseek-ai/DeepSeek-LLM)结构元数据为 11-29 建立。 | 受阻 | 缺当窗官方目录或作者技术原文，不拿晚建库证明全机构无研究。 |
| SRC-MOONSHOT | [官方开发者日志](https://platform.kimi.com/blog/posts/changelog)最早列 2024 条目；[官方里程碑](https://www.moonshot.cn/)说明 2023 春已经创立；博客同窗 CDX 无捕获。 | 受阻 | 缺当窗旧技术入口/原稿；日志晚开不等当时来源不适用。 |
| SRC-TENCENT-HUNYUAN | 现行暂停，未访问。 | 受阻 | 仅得明确授权后按清单恢复；不作覆盖断言。 |
| SRC-ZAI | Research 路径 CDX 无捕获；ChatGLM2-6B 主分支当窗 commit API 空数组。 | 受阻 | 单分支仅证所查范围，缺同期旧技术目录或具名作者稿。 |
| SRC-BYTEDANCE-SEED | [US 原站 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 2023 论文 11 项、博客 0，两路末页；论文最近为 #15 06-13、#29 08-28。 | 已检查 | 回填目录的公开范围，不作历史全站覆盖。 |
| SRC-BAIDU-ERNIE | 技术博客路径 CDX 无捕获、`develop` 当窗 commit API 空数组；[官方模型回顾](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)的 3.5 内测早于窗口。 | 受阻 | 缺具日同期技术目录或作者稿；单分支和产品时间线不代替。 |
| SRC-XIAOMI-MIMO | [发行人原件](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明载 2025-04 首开源 MiMo 推理模型。 | 不适用 | 限清单所列 MiMo 线，不泛化到小米其他组织研究。 |
| SRC-MINIMAX | 中英博客目标窗 CDX 无 200；[发行人回顾](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只确认 Talkie App 6 月、Web 12 月。 | 受阻 | 缺同期技术目录或具日原稿，不把产品月份变成论文日期。 |
| SRC-ARXIV | [同期原榜及前界](../_sources/daily-20230722/DISCOVERY.md#三类同期原榜)：CS 396/55/227，eess 38/32/27，stat 28/24/40。两样 CS 捕获逐 ID 相同；[主题查漏与跨榜合并](../_sources/daily-20230722/DISCOVERY.md#声学和统计最后补检)已按三组尾锚完成作者核对。 | 已检查 | 限所列主题与具名冲突/修订，不表示全分类召回。隔离项见 §5。 |
| SRC-OPENREVIEW | [IncDSI](https://openreview.net/forum?id=OYFeXaUzzr)由 PMLR 指向同稿，网页验证页、两 API 均 403；读 PASTA 后续 Workshop PDF；LTMP 会议/期刊精确论坛与 PDF 路径受限。 | 受阻 | 具名首公开证据缺，已隔离；不扫整会。 |
| 表外：[PMLR](https://proceedings.mlr.press/v202/kishore23a.html) | IncDSI、RPG、MVSSL 熵与重建的单篇页面、正式 PDF 及出版社源仓库 07-03 卷提交；会期另为 07-23～29。 | 受阻 | 早日期反证成立，缺可验证早期全文的首次公开见证，暂隔离为非候选。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EMQ](https://arxiv.org/html/2307.10554v1) | 2023-07-21 | 用测过的混精配置比较并选择排序代理，暴露旧代理的弱相关；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理排序证据限于论文设置，不扩成硬件性能结论。 |
| [Meta-Transformer](https://arxiv.org/html/2307.10802v1) | 2023-07-21 | 复用视觉编码器权重但保留各输入分词与任务头，提供冻结骨干的跨输入迁移边界；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 表示演进](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示演进从专用特征到统一协议)，[独立 POST](../_sources/daily-20230722/BOOKS_POST_INDEPENDENT.md)。 |
| [FLASK](https://arxiv.org/html/2307.10928v1) | 2023-07-21 | 按实例标技能而非每题只给总分，并用人评抽样限制裁判解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：判分一致性依本实验标注和裁判，不作为统一量表。 |
| [L-Eval](https://arxiv.org/html/2307.11088v1) | 2023-07-21 | 对长文按闭合/开放任务分轨评价，报告检索对照和模型裁判长度偏好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作为具名长输入评测样本，不用作上下文容量承诺。 |
| [Look Before You Leap](https://arxiv.org/html/2307.10236v1) | 2023-07-21 | 比较采样一致性和单次预测的置信代理，并记录高置信错答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务和模型相关的信号，不能取代正确性核验。 |
| [Thrust](https://arxiv.org/html/2307.10442v1) | 2023-07-21 | 用支持集分数的分位阈值筛实例，决定何时补外部知识；2 + 2 + 2 = 6 | 标准完成 | 仅报告：名义资源档不保证实际检索比例、净时延或逐例知识真值。 |
| [Invalid Logic, Equivalent Gains](https://arxiv.org/html/2307.10573v1) | 2023-07-21 | 在 BBH 实验区分推理文本有无与文本逻辑是否有效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单模型的归因反证，不转作推理提示配方。 |
| [PASTA](https://arxiv.org/html/2307.10936v1) | 2023-07-21 | 在相同骨干对比分量 token 与整模态 token 的轨迹预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真域内的表示对照，不作实机/开放域论据。 |
| [Factual Knowledge Boundary](https://arxiv.org/html/2307.11019v1) | 2023-07-21 | 将实际答对、答前弃答和答后自评分开，显示低质量检索可改坏正确回答；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限问答和文档池的反证，不写成通用检索路由。 |
| [Embroid](https://arxiv.org/html/2307.11031v1) | 2023-07-21 | 以邻域弱投票纠正提示分类，依赖表征邻域的标签平滑性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：批式二分类的边界明确，不扩到生成或独立样本。 |
| [Zero-shot Domain-sensitive Speech Recognition](https://arxiv.org/html/2307.10274v1) | 2023-07-21 | 分验音文和纯文本提示微调；纯文本变体在两项长音频上加提示后 WER 升高；2 + 2 + 2 = 6 | 标准完成 | 仅报告：领域标签、音文预算和 WER 对照须成组解释。 |
| [Globally Normalising the Transducer](https://arxiv.org/html/2307.10975v1) | 2023-07-21 | 从近似小模型改为近似训练归一化，交换流式 WER 与训练成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：相对发射时延不是服务计时，LibriSpeech 不代表生产流。 |
| [Efficient Guided Generation v2](https://arxiv.org/html/2307.09702v2) | 2023-07-21 | 重要修订：v2 解释词表 token 跨越 lexeme/parse state 时，单个局部状态索引会误放候选；[v1 前界记录](../_sources/daily-20230722/DISCOVERY.md#本窗-replace-确版差额)，不重复评分。 | 深入完成 | 已有覆盖：`INFER-SGLANG` [Ch51 Structured Generation](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state)。 |
| [BoxDiff](https://arxiv.org/html/2307.10816v1) | 2023-07-21 | 把框条件作用到文生图中间去噪状态，分验布局与文本一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检测器和 CLIP 代理不成为可部署的通用布局合同。 |
| [Exact Diffusion Inversion via BDIA](https://arxiv.org/html/2307.10829v1) | 2023-07-21 | 将此前改进采样的信号用于可回算的两状态离散更新，不混有限步可逆与生成质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可逆条件限指定数值更新；不替代编辑端到端验收。 |
| [Improving Multimodal Datasets with Image Captioning](https://arxiv.org/html/2307.10350v1) | 2023-07-21 | 对照合成描述的 caption 指标与 CLIP 训练实际效用，检验图像筛选和数据量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：DataComp 有限策略与规模，不将任一 caption 分数升级为训练效用标尺。 |
| [AdjointDPM](https://arxiv.org/html/2307.10711v1) | 2023-07-21 | 将存全部去噪中间状态的反传换成需要误差控制的伴随积分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：正常生成/风格适配的记忆—数值边界，不外推整次运行资源。 |
| [OBJECT 3DIT](https://arxiv.org/html/2307.11073v1) | 2023-07-21 | 由可控 3D 场景生成编辑监督，在未见物体和多种感知指标中暴露结果边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单图编辑的人评和最佳样本分数不认证 3D 恢复。 |
| [Vicinity Vision Transformer v2](https://arxiv.org/html/2206.10552v2) | 2023-07-21 | 重要修订：新增同 VVT-T 架构的多分辨率 attention 显存对照，说明相对 vanilla 的可行性不是最低显存；[v1](https://arxiv.org/html/2206.10552v1)，不重复评分。 | 深入完成 | 仅报告：实测边界限给定网络和分辨率。 |
| [Channel Sparsity in Acoustic Scene Classification v2](https://arxiv.org/html/2210.15960v2) | 2023-07-21 | 重要修订：把原关联检查改成 weight skewness 对可检测的剪枝膝点，引入多个骨干的相关反侧；[v1](https://arxiv.org/html/2210.15960v1)，不重复评分。 | 深入完成 | 仅报告：骨干相关的剪枝筛选代理，不作推理净提速结论。 |
| [Sabiá v3](https://arxiv.org/html/2304.07880v3) | 2023-07-21 | 重要修订：新增英文学科基准侧，给葡语继续预训练保留能力的一项反证；[v2](https://arxiv.org/html/2304.07880v2)，不重复评分。 | 深入完成 | 仅报告：7B 对照中的跨语种回归，不建立普遍损失律。 |
| [ViTPose++ v2](https://arxiv.org/html/2212.04246v2) | 2023-07-21 | 重要修订：增加最小/冻结预测器的 decoder 消融，量出部分姿态预测头容量可去除；[v1](https://arxiv.org/html/2212.04246v1)，不重复评分。 | 深入完成 | 仅报告：COCO 单任务对照，不把头部裁减等同跨任务表达不变。 |
| [Vesper](https://arxiv.org/html/2307.10757v1) | 2023-07-21 | 按语音任务压缩并继承预训练骨干，分验抽层、遮蔽和跨层监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：情感任务中的理论计算量和分项反侧，不作服务净加速或普遍能力迁移。 |
| [MASR](https://arxiv.org/html/2307.10982v1) | 2023-07-21 | 把训练可得的语言相似性用作表征学习监督，对照语种识别和语音识别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练元数据只在相关任务有条件支持，不将元数据当推理端必得。 |
| [Sharpness Minimization and Generalization](https://arxiv.org/html/2307.11007v1) | 2023-07-21 | 区分所有最平解是否泛化与实际 sharpness 优化轨迹是否找到泛化解；2 + 2 + 2 = 6 | 深入完成 | 仅报告：两层构造的反证，不把它写成真实语言模型的训练定律。 |
| [A Textless Metric for Speech-to-Speech Comparison v2](https://arxiv.org/html/2210.11835v2) | 2023-07-21 | 重要修订：加自然语音 test 的 BLEU 代理与同测试的 ASR 基线对照；[v1](https://arxiv.org/html/2210.11835v1)，不重复评分。 | 深入完成 | 仅报告：相关性以文本 BLEU 为标签，不是人评真实语义或无文本监督。 |
| [Uncertainty Quantification by Tree-Structured Learning v2](https://arxiv.org/html/2212.12658v2) | 2023-07-21 | 重要修订：在分区方差预测之外加入 RMSE/NLL 集成评估，并更新校准比较的分母；[v1](https://arxiv.org/html/2212.12658v1)，不重复评分。 | 深入完成 | 仅报告：回归数据集的分区/集成校准，不外推可靠性保证。 |
| [Understanding Uncertainty Sampling v3](https://arxiv.org/html/2307.02719v3) | 2023-07-21 | 重要修订：在原等价损失框架之外补相同初始化与步长的主动选样 vs 均匀实证；[v2](https://arxiv.org/html/2307.02719v2)，不重复评分。 | 深入完成 | 仅报告：只支持有限监督预算的诊断，未验大型模型选样。 |

## 4. 证据与知识整合

### [EMQ](https://arxiv.org/html/2307.10554v1)

v1 §3 先用 MQ-Bench-101 已测准确率的配置给候选代理评估 Spearman@top-k，再进化选择表达式并检查兼容性。附录给出 ResNet-18、激活 8-bit、425 个随机 bit 配置的 PTQ 基准；表 1 的旧代理相关性、图 3 中 EMQ 的排序与单靠模型大小的区别，都只证这一排序任务。表 4 的 ResNet-18 混精结果不能解释为硬件延迟，且“training-free”指代理打分/减少每个候选的训练负担，不是零实测成本。保留报告案例，不改部署量化机制。

### [Meta-Transformer](https://arxiv.org/html/2307.10802v1)

v1 §§3.2–3.4、表 2 拆开各输入的 token 化、共享编码器和任务头；表 3/4 必须区分 `F` 冻结与 `T` 继续调参。表 3 的 SST-2 在 B16 中为图像预训练冻结 54.6%、继续训练 81.3%，支持“可共享部分权重”，不支持“移走模态对齐后能力等价”；12 路输入的任务覆盖也不是 12 路共同对齐或同时执行。Ch23 仅补共享形状、共享权重和共享语义的区别，[实际写后回读](../_sources/daily-20230722/BOOKS_POST_INDEPENDENT.md)已通过。

### [FLASK](https://arxiv.org/html/2307.10928v1)

v1 §§3.1–3.3 划出 12 个技能，并按实例标所需技能、领域与难度，再用技能 rubric 打分。§5 表 2 中 GPT-4-0613 对人工评分的 Pearson 是 0.685；表 3 的 0.833 是固定机器裁判多次运行之间的 Krippendorff alpha，不是人机相关。易读、简洁与人评的相关性相对弱，逻辑正确和常识较强；这些受限统计不批准以机器替代人评。作为能力诊断协议的报告实例，不当通用偏好真值。

### [L-Eval](https://arxiv.org/html/2307.11088v1)

v1 §§3–5、表 1 描述 411 篇长文和逾 2,000 组人工核验问答。闭合任务用考试式评价；开放任务另列 n-gram、模型裁判和人评方案。§5.4 的裁判人评仅给出 12 文档、85 题的实验设计，明确结果待公布，和问答数据的人工核验不是一回事。§6 表 2 的检索比较依任务与输入条件；偏爱长答案的依据是作者观察和表 3 的长式基线，不是已公布的人评结果。标称可输入长度或单一偏好胜率都不是可靠理解长文的保证。保留为受限案例。

### [Look Before You Leap](https://arxiv.org/html/2307.10236v1)

v1 §§4、5.1–5.2、表 4 以四种 LLM、四个普通 NLP 任务比较多次采样和单次代理，采样 VRO 在 12/16 组有最高的报告相关性；LLaMA 翻译对照是 -0.837 与最佳单次代理 -0.166。受限反例是低不确定性仍可答错；相关不是校准或拒答阈值证明，多次生成和比较也要付费。不采用安全或程序任务结论。

### [Thrust](https://arxiv.org/html/2307.10442v1)

v1 §2.2 由少量已见样本的表示分布衡量新实例；在 §3 表 1 的 25%/50%/75% 名义资源档，阈值取构建聚簇的 200 个支持例的对应分数分位点。测试实例逐个按阈值判定，不强制每个测试集恰好补知识给这个比例的样本，也不是实测时延。表 2 的 BM25 和表 3 的全量补知识是不同对照。这个选择器需要模型表示、支持例与检索，不能从本域聚簇推出逐条知识真值或黑盒服务同等收益。

### [Invalid Logic, Equivalent Gains](https://arxiv.org/html/2307.10573v1)

v1 §3 图 2–4 在同一 Codex 和解码设置比较只答、有效及无效推理示例；无效示例在所测 BBH 平均仍优于只答、接近有效组，分任务不同。图 2 的应答率检查不是逻辑正确性量尺。讨论只限所测提示/任务的归因，不能说所有推理文本无语义贡献或所有模型都如此。

### [PASTA](https://arxiv.org/html/2307.10936v1)

v1 §§3.2、4.2、图 2 以相同骨干和训练设置比较整模态 token 与状态/动作分量 token；图 3、表 1/2 另比较跨域预训与 BC、离线 RL、传感输入损失或动力变化。传感遮蔽与动力变化是 Brax 仿真中的不同下游分组，不能由汇总分推出真实硬件鲁棒，或把改变 token 数、损失粒度的收益唯一归给骨干。

### [Factual Knowledge Boundary](https://arxiv.org/html/2307.11019v1)

v1 §3 表 2/3 与图 2/3 区分答前弃答、自判是否正确与实际准确率；不同检索集合相比原模型多数改善，但 ChatGPT 的 TriviaQA 有反退，作者在错例中观察到模型从支持文档提取错误答案。§3.3 的文档相关性和正确答案是否存在是不同条件，不允许以模型更自信或多塞文档当作证据更可靠。

### [Embroid](https://arxiv.org/html/2307.11031v1)

v1 §§4–6、表 1 把多个 embedding 邻域产生的弱投票与原预测合并，对 GPT-3.5 的试验胜率 80.6%、平均 +4.9 F1 点，不是每个任务都会好转。操作前提是邻域标签平滑和基模型已有可用信号；标签相关性假设、领域 embedding、整批近邻索引和代理成本都不能省略。比较的是 95 个平衡二分类任务的设定，不是通用生成纠错。

### [Zero-shot Domain-sensitive Speech Recognition](https://arxiv.org/html/2307.10274v1)

v1 §§3–5 图 1、表 1/2：纯文本训练用偏置暂代音频 cross-attention，推理恢复音频通路。表 1 同一纯文本变体在两列长音频上加提示均反退：GigaSpeech-Test WER 从 11.70% 升至 17.04%，Earnings-22 从 16.69% 升至 22.93%。短音频列和音文训练行是不同条件，其结果不能套给这两列。表 2 另在输入前加 0.5 秒空白，不与表 1 合并比较。

### [Globally Normalising the Transducer](https://arxiv.org/html/2307.10975v1)

v1 §§3、4.1、4.3–4.4、表 2 用一小组竞争序列近似归一化训练；LibriSpeech test-clean 局部归一基线 3.55% WER，全局插值 `α=0.3` 为 3.16%，有 lookahead 的非流式比较为 2.67%。`-49 ms` 是对参考转录的相对 token 发射时刻，不是系统墙钟；8 张 V100 一 epoch 约由 2.5 小时增至 20 小时以上。保留质量、发射滞后和训练代价三项，不能仅凭 WER 下结论。

### [Efficient Guided Generation v2](https://arxiv.org/html/2307.09702v2)

当窗只采用 v2 [§4.2](https://arxiv.org/html/2307.09702v2#S4.SS2) 的新边界：词表 token 可能跨多个 terminal 及解析转移，局部状态集合会误放后缀不合法的候选，作者讨论按解析状态序列的索引而不是声称任意 CFG 已做到同等延迟。v1 §3–4 已有 FSM 词表索引、PDA 延伸及 regex/Guidance 比较；v2 换图号不等新增 CFG benchmark。Ch51 的 XGrammar 段、跨静态/动态模板边界段和 lexer/parse stack 分责段已覆盖正确性及成本，不再加一段书稿。

### [BoxDiff](https://arxiv.org/html/2307.10816v1)

v1 §4 图 3 在去噪中为目标 token 的注意力导入框内、框外和角点约束，不重新训练底座。表 1 的 Stable Diffusion AP 2.8、选定 BoxDiff 路径 22.3，对应的 T2I-Sim 0.3511/0.3513；更高 AP 的另一变体文本相似度反降到 0.3489。两项分别是检测器和 CLIP 代理，不能推对象必在框内或编辑在相同墙钟可完成。每步干预也要算费用。

### [Exact Diffusion Inversion via BDIA](https://arxiv.org/html/2307.10829v1)

v1 §3.3、式 (28)–(29)、图 1 用相邻两个离散状态回算前一状态；和早期 IIA 论文只改善采样近似的目的不同。精确性限固定模型、离散更新和边界条件下的计算关系，不等所有生成模型或像素往返无损。图 1 DDIM/BDIA-DDIM 往返分别 100/97 NFE，并非等预算；CIFAR-10 表 1 是另一个同 10 NFE 的采样 FID 对照 14.38/11.14，不用作逐像素倒推证明。

### [Improving Multimodal Datasets with Image Captioning](https://arxiv.org/html/2307.10350v1)

v1 §§3–5、7 表 1 对 BLIP2 ViT-g：原模型生成的 caption CIDEr 80.6，微调版本 119.7，但对应预训 CLIP 的 ImageNet 准确率为 0.281 对 0.227，Flickr 检索为 0.507 对 0.549，不能用单一 caption 打分替所有消费者选数据。128M 候选池的原文/合成描述混合优于作者原文过滤对照，但更大池要恢复图像筛选；后训练样本数、描述生成和两套筛选有各自成本，不能把 128M 候选池当等实际训练样本。

### [AdjointDPM](https://arxiv.org/html/2307.10711v1)

v1 §§3.1–3.3 分开概率流前向、伴随反传与数值误差。主张节约的是随去噪步数增长的中间状态储存，重新积分和更严误差控制不能省；表 1 是普通 CIFAR-10 生成、相同小 NFE 的积分方案 FID 对照（10 NFE 的 9.50/4.36），不是端到端反传速度或实际显存表。只采用无风险的普通生成和风格适配主张，不采用其他应用或实例。

### [OBJECT 3DIT](https://arxiv.org/html/2307.11073v1)

v1 §§3–5 用可控制景物和光照的程序场景产生编辑三元组，分别评价移动、旋转、插入和移除。表 1 对每输入生成四个样本并按 PSNR 选最佳；未见对象移位的 3DIT 多任务 PSNR 15.200 优于基线 14.126，但 SSIM 0.292 低于 0.326。表 2 的几何/光照偏好与 §5.4 真实图例不等于直接测得几何、开放域一致性或单次生成质量。

### [Vicinity Vision Transformer v2](https://arxiv.org/html/2206.10552v2)

v1 已有局部 reweight、feature reduction 与 preserving connection。v2 §V、图 8、表 VII/VIII 添加固定骨干只换注意力的准确率和内存对照；512²、batch 16、32GB 卡上 vanilla OOM、VVT 16.1，而 GCNet 9.1、Performer 13.0。支持有工作点但非最低显存，不能从线性 attention 宣称每个序列、设备或质量目标净胜。

### [Channel Sparsity in Acoustic Scene Classification v2](https://arxiv.org/html/2210.15960v2)

v1 主要报告 MobileNet 上 channel sparsity 与估计可剪比例的关系；v2 §§2.2–2.3、3–5 用 BN 权重偏度和可重复检测的膝点比较 VGG/ResNet/MobileNet。表 3 相关性随网络与稀疏化法变化，例如 VGG 首种方法的切片 0.687–0.979；表 4 的拟合也分骨干。这个代理提示从哪试剪，不能担保准确率约束或端侧耗时不变。

### [Sabiá v3](https://arxiv.org/html/2304.07880v3)

v2 已有葡语继续预训练和 Poeta 平台；v3 §5.4 表 4 新加英语任务，不是首次发布葡语模型。相对 LLaMA-7B，Sabiá-7B 的 PIQA 80.86 对 83.43、HellaSwag 75.71 对 77.43 有回落，ARC-e 72.86 对 69.43 反向；应保留跨语言回归测试，而不能写成英语能力全部下降或所有配置只会失去同样的能力。

### [ViTPose++ v2](https://arxiv.org/html/2212.04246v2)

v1 已讨论多任务权重分享，不能重收为本窗架构首发；v2 加入图 3、表 III 的 Classic/Classic-FP/Simple/Minimal 对照，COCO AP 分别为 75.8/75.6/75.5/75.4。固定随机预测器和完全移除部分可训变换是不同实验，不能由小幅单任务差距宣布头部参数普遍冗余，也不把表 XI 的多任务 FFN 分支结果当 decoder 的消融。

### [Vesper](https://arxiv.org/html/2307.10757v1)

v1 §§III–V、表 II–VII 比较从 WavLM 抽层初始化和后续遮蔽/低高层监督；WavLM Base / Vesper-4 参数 94.70M / 63.52M。表 VI 的 MELD 情感引导遮蔽相对随机遮蔽将 WA 从 0.506 降到 0.501，同时 WF1 从 0.445 升至 0.457。理论 FLOPs 和参数不代表设备速度，各切片/指标都须验；不是跨域普遍情感判断。

### [MASR](https://arxiv.org/html/2307.10982v1)

v1 §§3–5、表 1/3 将语言元数据的样本对距离用于训练期 hard-mining，与自监督损失合用。w2v-BERT 的 FLEURS 总准确率 78.0，配 MASR 83.4；另一组 BEST-RQ 的 Multilingual LibriSpeech 平均 WER 为 7.6 对 7.6，但意大利语 10.1 对 10.5 反退。不把这两个骨干/量尺交叉做增益归因，也不把训练标签或外部知识当作部署输入。仅采用语言识别/转录对照。

### [Sharpness Minimization and Generalization](https://arxiv.org/html/2307.11007v1)

v1 §§3–5、表 1、图 1/4/6 分别考察无偏置、有偏置、简化归一化的两层网络。简化 LayerNorm 情形的定理 5.1 给出存在不泛化的最平解；实际所测 1-SAM 轨迹仍能找到泛化解，反驳“观察到更好泛化就可唯一归因于找到更平的解”。有偏置分支则实际可失败。定理和实验分别依赖特定输入分布、架构、训练和初始化；不外推到 Transformer 或统一 SAM 最优工作点。

### [A Textless Metric for Speech-to-Speech Comparison v2](https://arxiv.org/html/2210.11835v2)

v1 已有离散语音单位、合成语音 ChrF 与初步自然语音 BLEU；v2 §5.2.2 表 2 增加同自然语音 test 上的 ASR 对照。对文本 BLEU 的 test Pearson：直接 speech-BLEU 代理 0.976、Whisper large 后算 ASR-BLEU 0.805，都是所测自然语音配对和文本目标下的相关性，不等于人评语义一致，也不是训练阶段没有文本评分目标。

### [Uncertainty Quantification by Tree-Structured Learning v2](https://arxiv.org/html/2212.12658v2)

v1 分区方差网络及基本 ECE/TCE 已有；v2 表 II/III 重做部分基线和数值，不能把胜场从 11 到 15 当同条件时间进步。新增表 V/VI 量出集成预测的误差和似然分离：Conditional 的 USNRT Ensemble RMSE 9.61，Deep Ensemble 3.53；单项校准更好不自动保证点预测或似然。仅限 UCI 回归与相应基线条件。

### [Understanding Uncertainty Sampling v3](https://arxiv.org/html/2307.02719v3)

v2 已有等价损失和 loss-as-uncertainty 的原则；v3 增加 §3.6 数值说明及 §5.3 的池式实验。图 12–14 在每次共享初始化和固定步长的 30 次 80/20 拆分中，Dry Bean 和 Covertype 的主动选样有收益，而 Waveform 与均匀相近。实测简化了算法的调整项、不另用独立校准集来估损失，只支持相对选样代理，不证明绝对不确定性或新理论首次公开。

## 5. 缺口与下一步

- **本窗终态保留项，日期：** #80 IncDSI、#239 RPG、#326 MVSSL 熵与重建有 PMLR 同稿早日期反证；#267 LTMP、#111 Mask-tuning、#295 Label Calibration 也有具体作者页/会议原件信号但发布界未能闭合。均不计候选、不用于正面证据、不进 Books、不支持覆盖或无遗漏断言；如取得可裁首次公开的同期完整正文或公开版本记录，只重开该家族。#90 TokenFlow 已确认窗前同正文，不待本窗处理。
- **本窗终态保留项，来源：** §2 各受阻机构缺少可裁本窗的历史研究目录，不记为零命中，不用于正面证据、Books 或无遗漏断言。用具日期的官方栏目、出版正文或当窗回放定点重开该行。已有官方渠道的检出单列保留；混元仅在明确解除暂停后重开。

## 6. 复核

复核者：主协调者（非本日报作者）  
结论：通过

[首批准入](../_sources/daily-20230722/FIRST_BATCH_INDEPENDENT.md)及[后批独立回执](../_sources/daily-20230722/FOLLOW_ON_INDEPENDENT.md)合计覆盖 28 个拟入选家族；已纠正 Thrust 名义预算、补清纯文本 ASR 的长音频反侧。[Ch23 实际写后](../_sources/daily-20230722/BOOKS_POST_INDEPENDENT.md)通过。另复算同窗三类原榜的末位与分区、OpenAI RSS 1,487 条、Seed 两路末页、Meta Newsroom 和 Z.ai/ERNIE 两分支，读回 Google 月档、Meta 同期博客和 Anthropic 前界，确认这些切片不能代全机构目录。窗前/日期冲突复核 #80/#90/#111/#206/#239/#267/#273/#278/#295/#326；TokenFlow 保存与早公开仓中的 PDF 同哈希，去版本标识后与 v1 提取的 11 页文本相同，Meta-Transformer 的早项目页则没有技术全文。复查版本或警示 #146/#291/#508/#551/#606/#617/#636/#670/#677；范围/贡献抽检 #65/#87/#107/#119/#125/#140/#148/#204/#284/#305/#335/#615/#624/#626/#639/#657。复核仅限约定主题、异常信号和分层抽样，不重跑其他分类或正文。隔离边界如 §5；结构校验通过，不替代上述证据核验。
