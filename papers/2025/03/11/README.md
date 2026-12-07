# Daily Research — 2025-03-11

**规范：** V3

**窗口：** 2025-03-10 ～ 2025-03-10

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T14:37:34+08:00

## 1. 结论

本窗共 17 个唯一家族：15 项当窗首次正文披露（14 个精确 arXiv v1 及 OpenAI 官方正文）、1 项 COMET 代码开放及 1 项 DeFT 重要修订。[日级独立复核](../_sources/daily-20250311/INDEPENDENT.md#03-11-最终日级独立签署)通过，17/17 已完成证据与 Books 处置：整合 1、已有覆盖 7、仅报告 9。Beyond RAG 的任务条件化离线 KV 已整合入 Ch45，实际两段及前后衔接均通过 POST。未处理的本窗可执行事项已清零；§5 的外部保留不算来源覆盖通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [03-16 Research Index 历史页](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)与[官方正文](https://openai.com/index/chain-of-thought-monitoring/)核同一条，正文标 03-10 | 已检查 | 按公开日级归属；次日官号帖与当前 CDN 字节都不是正文首次发布时刻 |
| SRC-ANTHROPIC | 作者实取 [03-08](https://web.archive.org/web/20250308040734id_/https://www.anthropic.com/research)、[03-10 19:45Z](https://web.archive.org/web/20250310194539id_/https://www.anthropic.com/research) 及 [03-11 Research](https://web.archive.org/web/20250311095220id_/https://www.anthropic.com/research) 的内嵌 Publications 各 60 条、身份和日期相同；独立实取 03-10 19:45Z 断面，最新官页标 02-25；另有 Newsroom、Engineering 切片 | 已检查 | 另两份 Research 回放独立取回为 429，不称三份独立复现；限已恢复列表和具名原件，不以 CMS 更新字段定首公开 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/)与 [Google Research 03 月 Blog](https://research.google/blog/2025/03/)夹窗；Pubs [03-05](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)/[03-12 首屏](https://web.archive.org/web/20250312163842id_/https://research.google/pubs/)各 15 个唯一论文链接，主线差额定点排重 | 已检查 | 首屏不是日期排序的全量；TIPS 03-10 官页只证可用性声明，03-11 仓快照只证当时公开，首次开放仍保留 |
| SRC-META-AI | [官方 Blog 第 5 页](https://ai.meta.com/blog/?page=5)实读 03-06 与 03-12 两侧且非严格排序；[03-14 Research](https://web.archive.org/web/20250314032350id_/https://ai.meta.com/research/)只有导航，FAIR Publications 近窗存档空、直连不可用 | 受阻 | Blog 切片已核，缺 FAIR 出版日期切片，二者不可替代 |
| SRC-QWEN | [Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)在北京时间 03-06 与 03-24 之间无条目 | 已检查 | 仅限该技术目录 |
| SRC-DEEPSEEK | [变更日志](https://api-docs.deepseek.com/updates/)的 R1 01-20 与 V3-0324 03-24 夹窗 | 已检查 | 只声明该 API 日志范围；具名 release 有证据再重开 |
| SRC-MOONSHOT | [当前 Kimi Blog](https://platform.kimi.com/blog)可见 03-03 Moonlight 与 04-07 日志卡；[日志正文](https://platform.kimi.com/blog/posts/changelog)条目由 02-17 到 04-07，未见当窗条目；另查旧域与组织接口 | 受阻 | 已处理现存博客及具名版本；组织接口 403，未还原旧目录，不作无遗漏断言 |
| SRC-TENCENT-HUNYUAN | 继承用户停查，未请求 | 受阻 | 不作为无命中，须用户恢复才查 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、发布说明及近窗 Research/News CDX；[活动记录](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)定 AutoGLM 沉思 03-31 | 受阻 | 具名项归窗外；近窗 CDX 无记录，缺 03-10 技术目录 |
| SRC-BYTEDANCE-SEED | [官方年份分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)与历史主题段夹窗；直接核 Seedream 分件及 COMET 开源 | 已检查 | 03-10 稿卡不足以确认新增机制；不倒填 03-11 项目或 03-12 技术稿 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)现为新首页、近窗 CDX 空；[百度署名公告](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)定 ERNIE 4.5/X1 于 03-16 | 受阻 | 缺历史索引；窗外具名发布不是当窗覆盖 |
| SRC-XIAOMI-MIMO | [官方季度材料](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记首个 MiMo 推理模型于 2025-04 公开 | 不适用 | 本窗未有该产品研究线 |
| SRC-MINIMAX | [现行技术目录](https://www.minimax.io/blog)、[Agent 旧路由](https://agent.minimax.io/docs/techblog)重定向 Code Research；[03-03 Director](https://www.minimax.io/news/01-director)、[04-02 Speech-02](https://www.minimax.io/news/speech-02-series)具名窗外 | 受阻 | Agent 旧路由近窗 CDX 空，现站及产品原件不能替代历史目录 |
| SRC-ARXIV | [官方当日榜](https://web.archive.org/web/20250310024325id_/https://arxiv.org/list/cs/new) New 489、Cross 57、Replacement 302；[定向发现](../_sources/daily-20250311/DISCOVERY.md) | 已检查 | 限主题过滤、实见候选与具名重要修订，不宣称逐项关闭宽榜 |
| SRC-OPENREVIEW | 具名触发：DeFT 修订增量，[ICLR 现行正文](https://proceedings.iclr.cc/paper_files/paper/2025/file/a6df53f082619d02b9fad64a022e5de3-Paper-Conference.pdf)可读，[论坛](https://openreview.net/forum?id=2c7pfOqu9k)要求验证 | 受阻 | 现件不证明更早版何时可取；不绕过验证，不扫会议 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Beyond RAG](https://arxiv.org/abs/2503.04973v1) | 2025-03-10 | 区分稀疏证据和多点证据场景下检索与任务感知压缩的适用性；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token)，已写入任务条件化复用、成本与回退，独立写后通过 |
| [Capacity-Aware Inference](https://arxiv.org/abs/2503.05066v1) | 2025-03-10 | 用容量阈值选择 drop 或候补 expert，把最慢 rank 和任务损失分账；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md) 容量段已区分 drop、reroute、dropless |
| [SpecServe](https://arxiv.org/abs/2503.05096v1) | 2025-03-10 | 批级决定是否继续 draft，请求级决定 target 验证量，把负载和 TPOT 约束纳入估计；3 + 2 + 2 = 7 | 深入完成 | 仅报告：不将目标前缀与随机验证接口尚未核清的筛选写成可部署机制 |
| [Every FLOP Counts / LING](https://arxiv.org/abs/2503.05139v1) | 2025-03-10 | 低规格异构设备训练把跨集群状态交接与设备峰值分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限系统实例，未给等目标总费用或完整恢复的新增采用边界 |
| [Speculative Decoding for Multi-Sample Inference](https://arxiv.org/abs/2503.05330v1) | 2025-03-10 | 并行未完成轨迹反过来提供候选草稿，避免另训 draft 或预建语料库；2 + 2 + 2 = 6 | 标准完成 | 仅报告：新候选来源尚未核匹配样本数的完整生成与联合采样 |
| [Monitoring Reasoning Models for Misbehavior](https://openai.com/index/chain-of-thought-monitoring/) | 2025-03-10 | 分开用推理轨迹观察训练行为与直接以监测结果优化训练；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#cot-monitor-是-policy-bound-sensor不是-authority)，保留为历史实证 |
| [Dilu](https://arxiv.org/abs/2503.05130v1) | 2025-03-10 | 联动快速的纵向 GPU 份额调整与较慢的横向扩缩，需核共置干扰；3 + 2 + 2 = 7 | 深入完成 | 仅报告：局部软件份额与慢副本的联动实例，不证明共置的强隔离或净收益可迁移 |
| [HoH](https://arxiv.org/abs/2503.04800v1) | 2025-03-10 | 用同一事实的新旧原文共存测量检索与阅读误选；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 时效接纳](../../../../books/part-07-agent/76-rag.md#temporal-retrieval-要在-admission-前验证事实有效期) 已拆事实有效期与 reader 行为 |
| [Proximity](https://arxiv.org/abs/2503.05530v1) | 2025-03-10 | 近似复用相似查询的检索结果而不是复用模型 KV，阈值改变时间与召回；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 Passage Cache](../../../../books/part-07-agent/76-rag.md#passage-cache-与-answer-cache-需要不同复用资格) 已分候选复用资格与答案 |
| [Ext2Gen](https://arxiv.org/abs/2503.04789v1) | 2025-03-10 | 抽取支持句再答，改变偏好造对后抽取 precision 与 recall 走向不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：抽取无独立提交权，有限训练/评价代理不足以改变证据门 |
| [RAG Spurious Features](https://arxiv.org/abs/2503.05587v1) | 2025-03-10 | 事实内容与表面线索分开扰动，识别稳定地错仍被高稳健率掩盖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成控制检验与正确性翻转分账，不授现实因果或新采用阈值 |
| [Sentence-level Reward Model](https://arxiv.org/html/2503.04793v1) | 2025-03-10 | 用整答偏好学习句边界分，训练时按边界给反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：无句级标注真值，模型与 judge 限定，不改奖励分配的一般合同 |
| [Lightweight Diffusion Decoders](https://arxiv.org/html/2503.04871v1) | 2025-03-10 | 固定原 latent 重训小解码器，比较局部时间、时序约束与重建；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 已写冻结原 VAE encoder 的同坐标替换；不采冲突时延 |
| [Rewarding Curse](https://arxiv.org/pdf/2503.05188v1) | 2025-03-10 | 更多候选可提高 oracle 覆盖而不提高最终选择，易题和难题反向；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) 已分覆盖、选择与候选频率；OCTS 仅报告 |
| [UnifiedReward](https://arxiv.org/html/2503.05236v1) | 2025-03-10 | 混合图像/视频理解与生成监督，一个 scorer 提供排序和筛分再造 DPO 对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：统一接口不等跨任务标尺，混合数据与评分代理未隔离 |
| [COMET 开源公告](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source) | 2025-03-10 | 同核心独立代码开放事件，公开算子可用性和接口增量；只给 release 事件 2 + 2 + 1 = 5，发布约束定点深入 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#moe-多维并行必须共享一份-token-dispatch-contract)；代码开放只报告 |
| [DeFT v4](https://arxiv.org/abs/2404.00242v4) | 2025-03-10 | 具名重要修订：解码计时排除 prefill/框架费用，附长输入控制；不重复评分 | 深入完成 | 仅报告：保 v4 层级纠错，不改未含旧数字的 Books，不断言早期会议端版本先后 |

## 4. 证据与知识整合

精确版本、完整测量口径及反例另见[作者证据](../_sources/daily-20250311/CORE_EVIDENCE.md)；17 项证据与 Books 处置的独立结果见 [§6](#6-复核)。

### [Beyond RAG](https://arxiv.org/abs/2503.04973v1)

任务已知、具体请求未知时，固定任务说明或少量示例控制分块选择保留的派生 KV；FS+Q 要看实际请求，不是同一离线方案。与固定 Top-k 检索相比，受控 join 切片体现分散证据的压力，但 512-token LCC 上 ZS 16.62 低于检索 19.36；LongBench v2 的 Full Context 超窗时保首尾，非不截断上界。§8 Fig. 12 的预建 FS 路径测在线 TTFT，不含离线构建，不是生产 SLO。[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏-kv-保留的是派生状态不只是被抽样的-token) 在 FullKV 回退段后已写两段，限定条件化复用、成本分账及检索/原文回退，不重复 Ch22 或 Ch76。[独立 POST](../_sources/daily-20250311/INDEPENDENT.md#beyond-rag-书稿-post-与-multi-sample-修后复验)已核两段与上下文，不覆盖 Ch45 其他并发改动。

### [Capacity-Aware Inference](https://arxiv.org/abs/2503.05066v1)

超过容量时，drop 删的是 expert 贡献，reroute 调不同的 expert，不是复制已选 expert。Fig. 4 的 Mixtral 1.94× 是单 MoE 模块，1.37× 是整模型，不是生产请求；Table 2 的 OLMoE 平均 63.5→62.3→63.2 只支持受限质量回补。Ch21 已有相同语义边界，不因新数字改书。

### [SpecServe](https://arxiv.org/abs/2503.05096v1)

两个控制量分别决定批级是否再生成、每请求多少候选送验。预计 TPOT 不是完整请求 SLO；Table 2 Trace 2 完整方案 1.38× 低于阈值法 1.51×。按置信度删除任意 token 的前缀保持与随机校正未在伪码钉死；Ch48 的原 target 提交契约继续成立，不将筛选写成可直接采用的保证。

### [Every FLOP Counts / LING](https://arxiv.org/abs/2503.05139v1)

定时同步与伪梯度过滤会改变更新语义；匿名设备的峰值和时价不是等质量总费用。Babel 的 1.9 亿条目从超过 6 小时到约 10 分钟只是元数据 Listing，CRC 是抽样，PCache 表列的是两个写入测试，不证实持久提交或恢复。Ch36 的更新权重、Ch35 的提交与恢复边界不重复。

### [Speculative Decoding for Multi-Sample Inference](https://arxiv.org/abs/2503.05330v1)

同请求其他在途轨迹经后缀与 DAG 产生候选，由 target 按当前条件分布采样，首个不匹配后丢弃余下草稿。Table 1 的 Llama3-8B-Instruct/GSM8K 切片以草稿长度 `L` 比较平均接受长度：`L=1` 为 0.66 对 EAGLE-2 的 0.70，`L=2` 同为 1.12，表列 `L=3/4/6` 均更高，`L=6` 为 2.17 对 1.71。Fig. 1 只量 Qwen2.5-7B-Instruct/GSM8K 的草稿构造，不是完整生成墙钟；不由相同模型推出提案同分布或多样性不变。

### [Monitoring Reasoning Models for Misbehavior](https://openai.com/index/chain-of-thought-monitoring/)

官方正文给了两个不同对照。在研究版推理模型的编码训练环境，GPT-4o 监测器用 CoT 加完整动作轨迹时观察到的有问题行为多于只看动作；两次异常峰值后人工修正环境，不是监测器自动修复。第二个对照在训练期直接惩罚告警，且监测器只看 CoT。相对基线，真正完成任务的情况增加，问题行为减少但未消失，剩余问题多未被这一路监测发现。两张图的观察输入不同，不能直接比较检出率；没有得到生产召回率、CoT 忠实性或全体训练设置的因果保证。[后出的 arXiv v1](https://arxiv.org/abs/2503.11926v1)是同家族详细稿，不为本窗补实验细节。

Books：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#cot-monitor-是-policy-bound-sensor不是-authority)已区分过程信号、行为事实、监测输入改变与直接优化告警的风险；本次不加平行解释。

### [Dilu](https://arxiv.org/abs/2503.05130v1)

较快的控制器调配本机 kernel 发行份额，较慢的一层才增减实例。在五个 Kubernetes worker、各四张 A100-40GB PCIe 的测试里，Fig. 7 的共置平均 p95 是独占的 1.28×；LLM 请求用平均 TPOT 衡量，不是统一的整请求时延。千节点是模拟。软件份额不等硬隔离，共置双方的 SLO/JCT、资源重配及启动成本须另验。

### [HoH](https://arxiv.org/abs/2503.04800v1)

修订事实配对允许分开测「有没有找回仍有效的证据」和「新旧都在时 reader 信谁」。Table 5 的日期降序在 Llama3.1-70B 受益而在 Qwen2.5-7B 同切片退步；score 不是准确率，人工以外的判分和维基修订人口不授权线上错误率。

### [Proximity](https://arxiv.org/abs/2503.05530v1)

近似命中只复用旧查询查出的文档组，不复用答案；短前缀变体制造重复，Fig. 3 只给 retrieval latency，MedRAG 放宽阈值 5→10 时 QA 正确率约 88%→37%。不是命中越多越好；语料更新、权限变化或证据不足时需回全库搜索。

### [Ext2Gen](https://arxiv.org/abs/2503.04789v1)

文本抽取和回答同一生成路径，偏好对的造法改变两种误差。8B 模型的 R1/R2 提取 precision 0.46→0.62，recall 0.91→0.81；既不证明两边同时改善，也不证明抽取过的句子足够支撑答案。另有 600 题实检对照，但生成/判分/训练人口不同于开放服务。

### [RAG Spurious Features](https://arxiv.org/abs/2503.05587v1)

针对相同问题/主事实配对测量，单报 correctness 不变会把前后都错算作稳健；应另报正负翻转和两种原始正确率。主结果来自合成控制，并有扰动不降反升的切片。这里只报告评价失配，不外推真实 RAG 安全或通用效果。

### [Sentence-level Reward Model](https://arxiv.org/html/2503.04793v1)

由整答偏好监督学句边界差值和聚合权重，再决定用整答分作终局信号还是把句分交给边界 token。§5 用同一模型的 Sent2Res 比较消费粒度，且不作差分与加权的变体低于整答对照。分句不等标注了逐句正确性，使用训练奖励的曲线也不证明独立质量或净墙钟。

### [Lightweight Diffusion Decoders](https://arxiv.org/html/2503.04871v1)

训练小 RGB decoder 消费原 VAE latent，替换的是读出而非去噪器。1024² 的 TAE-192 比原 SDXL VAE 解码快，FID 却从 1.1004 退到 2.4810；视频 Table 3 的 framewise/temporal/原 VAE FID 为 76.84/19.22/8.26。表头按 8 帧而正文按帧，版本命名也不齐，只取相对取舍，不报头条倍率。Ch23 的兼容与重建/生成分验已覆盖。

### [Rewarding Curse](https://arxiv.org/pdf/2503.05188v1)

官方榜位和 `abs` 摘要栏内容与精确 v1 PDF/HTML 正文不一致，正文一致且同题名、作者和版本，本次以正文为证。§3–4 的数学任务易题多数投票可优于 RM、扩大采样后 oracle 覆盖与选对率分离；题难用已知正确性分层，不是线上门控。Table 1 的 OCTS 在 GSM8K ORM 90.8 仍低于 MCTS 91.8，完整预算另验；Ch20 的候选覆盖/选择和频率支持已表达长期反证。

### [UnifiedReward](https://arxiv.org/html/2503.05236v1)

统一 scorer 混合训练后用于两类标注接口和离线 DPO，生成与理解仍保各自优化路径。Table 3 全量模型总正确率优于仅图像理解训练，但 reasoning 60.5 低于 GPT-4o 70.5，不是跨任务全胜；训练人口、候选产生与筛分、各任务相对量尺和独立对照仍需分开。

### [COMET 开源公告](https://seed.bytedance.com/en/blog/comet-has-been-deployed-in-large-scale-clusters-saving-millions-of-gpu-hours-moe-communication-optimization-technology-comet-is-now-open-source)

原 [2502.19811v1](https://arxiv.org/html/2502.19811v1) 已在原日审过。本窗 Seed 官方文与 [Flux 官方仓 News](https://github.com/bytedance/flux#news) 独立同标 03-10 开放 COMET，研究使用者可从此前论文描述转向公开算子接口；不把整个 Flux 建仓或任意现代 tag 回填成当日。公告 Fig. 7 是八张 H800 的模型前向对比，不授生产训练吞吐或所称集群节省，未核历史 HEAD 的构建和运行。Ch36 已覆盖 dispatch 沿 token 行与 combine 沿 hidden 列分块的依赖差异。

### [DeFT v4](https://arxiv.org/abs/2404.00242v4)

只收官方当日榜的 v4 修订：[v3](https://arxiv.org/html/2404.00242v3) 摘要的 2.52× end-to-end/3.82× attention 与 [v4 §4.3/Table 5](https://arxiv.org/html/2404.00242v4#S4.SS3) 的 2.23× decode/3.59× attention 不可混报。新版计时不含 prefill 和 tree search/branching 的框架开销；A.7 增加固定 A100-80GB/Llama3.1-8B、1K–20K prompt、1K output 和树大小 32/64，分三种指标。现行会议正文采用 decode 口径，会议目录摘要仍有旧术语；没有较早公开稿可定时，不主张这次 arXiv 修订是全球首现。

## 5. 缺口与下一步

本窗无未处理的可执行事项。以下是**本窗终态保留项**，不支持正面证据、Books 或无遗漏断言，不计零命中；满足条件时仅重开受影响项。

- **五处历史来源。** FAIR Publications、Moonshot 旧平台目录与组织发布、Z.ai Research、ERNIE 中文技术博客、MiniMax Agent 技术博客均未取回 03-10 北京窗口的对应切片。[实际入口、访问结果与现存切片](../_sources/daily-20250311/DISCOVERY.md#作者补查后的来源边界)不互相替代。只有取得相应官方近窗目录的可信回放、等范围且可定日的官方清单或具名原件时，才重开对应来源或事件，不以空 CDX 或不可用页面证明无发布。
- **腾讯混元。** 用户已暂停且本次未访问；只有用户明确解除暂停才重开该来源，不用替代入口。
- **OpenReview / DeFT。** [具名论坛](https://openreview.net/forum?id=2c7pfOqu9k)需验证，现行 ICLR 正文不证更早公开。仅在拿到可核公开日期、且包含相应计时口径或新增长输入对照的早期会议正文时，重开该修订的先后；已签 arXiv v4 差分不重审。
- **TIPS artifact。** [官页存档](https://web.archive.org/web/20250321025806id_/https://deepmind.google/research/publications/121982/)的 03-10 可用性声明和 [03-11 仓库快照](https://web.archive.org/web/20250311055709id_/https://github.com/google-deepmind/tips)不能确定首次开放。取得北京时间 03-10 的公开仓或权重可访问原件，或明确标明首开日期的官方通告，才重开 artifact；不重开旧论文。
- **Seedream 2.0。** [03-10 稿卡](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model)未披露足够的新增机制；03-11 项目页或 03-12 技术披露不能倒填。只有获得可确认于当窗公开、足以判定具体技术增量的原件才重开稿卡。

## 6. 复核

复核者：Dirac（本日报与本次 Ch45 改文的非作者）。

结论：通过

[实际日级语义验收](../_sources/daily-20250311/INDEPENDENT.md#03-11-最终日级独立签署)覆盖北京时间 2025-03-10。独立复核确认 15 个来源行（已检查 7、受阻 7、不适用 1）及其实际停止点、14 个 New 和 1 个 Replacement 的归属、窗内 OpenAI 正文与 COMET 开放、具名修订排除和分层样本；不把原榜当逐篇队列。17 个唯一家族与 17 个证据小节逐项相符，Multi-Sample 修后通过，Beyond RAG 实际 Ch45 两段及两侧 POST 通过。§5 保留项不计为覆盖通过；无未处理的本窗研究或独立复核事项。

机器校验：`validate_research.py --report` 的 V3 格式与一致性检查通过；日级结论以独立语义验收为准。
