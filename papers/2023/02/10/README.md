# Daily Research — 2023-02-10

**规范：** V3
**窗口：** 2023-02-09 ～ 2023-02-09
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T11:01:54+08:00

## 1. 结论

本窗 7 个家族（6 项 New、1 项 Cross）的确版证据与 Books 处置均通过日级独立复核。随机剪枝能胜过部分传统排序，离线压缩体积减少不等模型加速，ZipLM 的提速是指定设备与输入形状上的结果。模型交互、谓词提取与独立求解、扩散样本分位数与真值风险分别验收，不可以某个局部得分代替完整系统。Ch66 分组区间的独立图级校准一段已写入并通过独立写后；其余 Books 处置不改正文。机构档案缺口单独保留。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 条按北京 02-09 过滤无项；[当窗 Research 原首页](https://web.archive.org/web/20230209022533id_/https://openai.com/research/)的 12 个日期标签均早于本窗，最新为 01-11 | 受阻 | 首页指向的 [Research 标签目录](https://openai.com/blog/tags/research/)无同窗回放；已核的两个切片不支持完整覆盖 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)目标日 Availability 的最近捕获是 03-09 | 受阻 | 缺本窗目录或可核日期的具体原件 |
| SRC-GOOGLE-AI | [官方 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-08T16%3A00%3A00Z&published-max=2023-02-09T16%3A00%3A00Z&max-results=50)有一篇旧论文回顾；[Pubs 与旧 DeepMind 精确目录 CDX](../_sources/daily-20230210/DISCOVERY.md#机构源停止位置)目标窗均空 | 受阻 | Blog 已核；两处研究目录仍需同窗原件，邻近捕获不能补日级 |
| SRC-META-AI | [FAIR 02-09 首屏](https://web.archive.org/web/20230209082012id_/https://research.facebook.com/publications/)十卡，无 02-09 标签；后续页最近 02-06。[Newsroom 本窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-08T16%3A00%3A00Z&before=2023-02-09T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)原生查询空 | 受阻 | 缺实际同期 FAIR 后续页或可独立证明日期的公告，不把首屏当全量 |
| SRC-QWEN | [通义公开首发](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)为 2023-04-11 | 不适用 | 仅所列项目 |
| SRC-DEEPSEEK | [原域名近邻](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)只含会话检查，未执行脚本 | 受阻 | 需要可核早期项目日期或当窗原发 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)最近捕获 2026-03-30 | 受阻 | 缺同期目录或可核公开日期的正式原件 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 用户明确授权后才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)最近捕获 2026-06-28 | 受阻 | 缺同期目录或具名正式发布 |
| SRC-BYTEDANCE-SEED | [官方 2023 目录](https://seed.bytedance.com/en/public_papers)按美国/中国及论文/博客取四个原响应切北京 02-09，均无条目、无下一页 | 已检查 | 只限现存目录，不代历史全量 |
| SRC-BAIDU-ERNIE | [官方技术博客](https://ernie.baidu.com/blog/zh/)最近捕获 2025-06-30 | 受阻 | 缺可按日核验的研究目录或当窗正式原文 |
| SRC-XIAOMI-MIMO | [官方首开记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)为 2025-04 | 不适用 | 仅所列项目 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)最近捕获 2026-06-03 | 受阻 | 缺本窗技术目录或具名原始公告 |
| SRC-ARXIV | [同期原榜](https://web.archive.org/web/20230209112256id_/https://arxiv.org/list/cs/new) `announced Thu, 9 Feb 23`，New 1–221 / Cross 222–253 / Replace 254–411；[有界主题与更版比较](../_sources/daily-20230210/DISCOVERY.md)及[独立准入](../_sources/daily-20230210/ADMISSION_COORDINATOR.md) | 已检查 | 411 是宽榜唯一 ID 数，不作为逐项任务队列 |
| 补检：[DataCite](https://api.datacite.org/dois) | 核 #130、#159 两个具名 DOI 的机构登记和身份 | 已检查 | 只限具名补证，不代原榜 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Structured Pruning v1](https://arxiv.org/html/2302.03773v1) | 2023-02-09 | 随机删减反例促使把单神经元敏感度与冗余区分；2+1+2=5 | 标准完成 | 仅报告：特定 FFN/预算对照，不能代部署速度；Ch28 已区分恢复训练与执行验收 |
| [STAR v1](https://arxiv.org/html/2302.03780v1) | 2023-02-09 | 分开谓词提取与受限规则求解，检查错误能否定位；2+1+2=5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 确定性核验与权限](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#deterministic-first-不是拒绝-judge而是限制它的权限) |
| [Coherent Storybook v1](https://arxiv.org/html/2302.03900v1) | 2023-02-09 | 分开逐页画面条件和跨页角色身份的重复注入；2+1+2=5 | 标准完成 | 仅报告：小规模人评、逐故事和逐页准备；Ch24 区分图像编辑与身份保持 |
| [Multitask ChatGPT Evaluation v1](https://arxiv.org/html/2302.04023v1) | 2023-02-09 | 区分输入理解、输出语言、外部执行媒介及多轮结果；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 配置与样本身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-contract-还必须管理配置样本身份与工作负载状态) |
| [Offline Compression v1](https://arxiv.org/html/2302.04045v1) | 2023-02-09 | 跨层共享权重解码器，分开压缩表示、恢复和运行成本；2+2+2=6 | 标准完成 | 仅报告：局部压缩倍率和重建权重，不是可部署时延证明 |
| [ZipLM v1](https://arxiv.org/html/2302.04089v1) | 2023-02-09 | 在指定硬件的实测形状延迟约束下选结构，而不只比稀疏率；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 结构变化与执行身份](../../../../books/part-05-inference-system/49-tensorrt-llm.md#稀疏与条件计算省掉工作前先保留执行身份) |
| [K-RCPS v1](https://arxiv.org/html/2302.03791v1) | 2023-02-09 | 优化相对区间宽度，再用留出校准约束真实漏失风险；2+2+2=6 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 宽度选择与独立图级校准](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重复评分的不确定性可以进入-conformal-nonconformity)，[实际独立写后通过](../_sources/daily-20230210/RCPS_POST_INDEPENDENT.md) |

## 4. 证据与知识整合

### [Structured Pruning v1](https://arxiv.org/html/2302.03773v1)

§§2–4 对 GPT 类 FFN 中间神经元做结构化剪枝，区分对任务输出的敏感性与和其他神经元的相似性；GUM 用余弦代理约束剩余集合，再在全层选 mask，不能据代理判数学上的唯一贡献。GPT-Neo-125M/WikiText-103 v1 Table 4 保留 50% FFN 单元、无蒸馏的验证 PPL：幅值 20.834、逐步随机 18.900、GUM 17.881；保留 75% 且加蒸馏时随机 17.144、GUM 17.158，差距不稳定。Appendix A 的 8×V100、WikiText 训练约 6.82 小时（随机）和 8.87 小时（GUM）分别是训练成本，不是推理加速。保同工作点随机基线、结构恢复与运行测量，不扩大到任意层或模型族。

### [STAR v1](https://arxiv.org/html/2302.03780v1)

§3 普通 QuaRel 比较：训练时示范含标注的观察和候选结论谓词，测试由微调 GPT-3 抽取谓词，独立的目标导向 s(CASP) 在手工规则集上检查候选结论；证明树能检查的是所提取前提，不证明自然语言输入被正确解释。Table 1 测试集 Curie 直接答 63.5%，加 STAR 为 85.2%；Davinci 两者测试均 90.5%，开发集直接答 93.1%、加 STAR 90.6%。谓词提取、规则制备、求解与验证预算分别计费；不把金标谓词当推理时免费输入，不把受限定性题外推到开放世界。Ch66 保有输入语义与确定检查分工，不另写。

### [Coherent Storybook v1](https://arxiv.org/html/2302.03900v1)

§3 先按故事拆逐页文本并各自采样，再用参考图做文本反演以固定角色嵌入，借检测的区域和逐步区域合成反复注入身份，尝试保留区域外背景。「Zero-shot」不等不用逐角色准备或逐页重复计算。§4 的 SD v1.5、RTX 6000、512×512 条件下，初图 100 逆步，再做 1–8 个约 50 步的识别注入循环；Table 1 的四故事人评把剧情对应、身份一致和过渡分开，该法一致性 3.84、表内普通 SD 2.64。脸部或区域检测错会传入生成，有限人评不是任意角色、画风或完美身份的保证，不把绕开主干重训写成无额外成本。

### [Multitask ChatGPT Evaluation v1](https://arxiv.org/html/2302.04023v1)

旧 ChatGPT 的 8 类任务和 21 个数据集不是一个统一打分。§3.2/Table 5 每语 50 条，爪哇语情感分类 78% 但语言识别 0%，布吉语 56%/12%，区分文本可用性与语言身份。§3.3 的「多模态」是模型由文字生成可经外部绘图执行的媒介，并非给模型看原图或模型本身生成像素；不使用代码样例。§6.2/Table 18 的 50 条英→马拉地语上，后编辑使目标文 HTER 88.14→88.79、SacreBLEU 4.81→4.20，只有回译到英语的 HTER 65.36→63.13 等指标改善；额外一轮不是同预算，回译不代目标语盲评。只记录原接口的功能和失败，不外推到现在的产品版本；Ch66 已做评价配置、工作负载和交互身份分责。

### [Offline Compression v1](https://arxiv.org/html/2302.04045v1)

§§3–4.4 以自编码器压缩已经训练的矩阵，潜码和用于还原的 decoder 一起计入压缩产物；同行类型矩阵可跨层共享解码器。线性 decoder 与矩阵分解相关，embedding 上非线性有益不能转给 key 矩阵。§4.8/Table 2 的三个 seed 中位数来自压缩后仍做下游微调的 BERT-base；三类矩阵 CR=25 时，SST-2 准确率为 AE 80.05、独立 SVD 78.33、原模型 92.32；不是全模型 25 倍或完全不再优化。Appendix A.9 的 MRPC 评价时间 BERT/SVD/AE 为 0.474/0.477/0.493 s，计时不见净加速；Fisher 预估和无监督语料、寻参、权重还原及后续适配各付费。仅报告这个权重压缩选择，不移作稀疏 kernel 或高并发结论。

### [ZipLM v1](https://arxiv.org/html/2302.04089v1)

§3 先量指定硬件上候选 head/FFN 形状的块时延，再让各层结构选择同时满足输出重构与时间约束，之后可另做 token 级蒸馏。§4/Table 1 的 GPT-2 零样本 WikiText-103，原版 PPL 28.5；候选 1.5×/2.1× 分别为 35.4/41.5，对照 DistilGPT2 1.6× 为 43.0。条件是 V100 16GB、GPT-2 batch 16/长度 1024；BERT 是同 GPU 的 batch 128，SQuAD 长 384、GLUE 长 128，不混合两种时延口径。查表、搜索、实机回归和训练/蒸馏均计费；目标形状可达不等新的 GPU、kernel 或服务 SLO 一样可达。Ch49 已要求结构剪枝后以改后图、后端和实测预算验收。

### [K-RCPS v1](https://arxiv.org/html/2302.03791v1)

§3.1 先用同条件下的扩散重复抽样做逐坐标分位数，只覆盖未来生成分布的各坐标，不保证整张图或真实像素。§3.2/Alg. 1 改用独立原图真值的「每图落在区间外的像素比例」作为损失；先在 (S_{opt}) 用凸代理和像素分组定区间膨胀方向，再用没参与选择的 (S_{RCPS}) 校准公共扩张。保证针对同一总体的图级平均损失，依赖独立同分布的图级单位、有效单侧风险上界和冻结的校准方向，不是单张、逐组或每个像素的真值担保。普通 CelebA 图像的 Table 1，128 次条件生成后用同一分位数，统一 RCPS 与 K-RCPS 的平均区间宽度 0.2762→0.2644；有分组和超参搜索，不称任意人群都能缩短。只采用自然图像，不取其他应用；按[独立 PRE](../_sources/daily-20230210/RCPS_PRE_INDEPENDENT.md)在 Ch66 多观测对象段之后、工具调用协议之前写入两份数据的窄差额，数字留日报。

Google 当窗的 [data-centric anomaly detection](https://research.google/blog/unsupervised-and-semi-supervised-anomaly-detection-with-data-centric-ml/) 是两篇旧研究回顾，不重新计首公开。

## 5. 缺口与下一步

无剩余可执行待办。#286/#293/#332/#400 的具名更版经定点比较和独立抽核已关闭，依据记在[侧记](../_sources/daily-20230210/DISCOVERY.md#代表性具名更版)，不因版号新而重新收录。

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言。OpenAI News RSS 与 Research 首页已核；Research 只在取得当窗实际标签目录或具名、可核日期的官方发布时定点重开，不把首页或相邻标签页当作完整目录。FAIR 需同窗实际分页或带日期的具名正式发布。Google Pubs/DeepMind、Anthropic、Z.ai、ERNIE、MiniMax、Kimi 分别需本项目能按北京 02-09 核的同期目录或官方原文。DeepSeek 会话页不证明项目日期，需可核官方历史边界或同窗原发。腾讯混元按用户暂停，仅在明确再次授权后重开。

## 6. 复核

复核者：本对话主线程协调者（非本日报及 Ch66 段落作者）

结论：通过

[日级独立终审](../_sources/daily-20230210/FINAL_INDEPENDENT.md)核对同期原榜、七项确版证据、代表性排除、具名更版及机构边界；[非作者准入](../_sources/daily-20230210/ADMISSION_COORDINATOR.md)和 [Ch66 实际独立写后](../_sources/daily-20230210/RCPS_POST_INDEPENDENT.md)独立留存。V3 机械校验不替代语义复核。
