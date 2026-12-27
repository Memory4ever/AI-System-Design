# 2023-03-25 Daily：发现、首批准入与元数据冲突

本窗北京时间 2023-03-24；UTC `[2023-03-23 16:00, 2023-03-24 16:00)`。本页是作者停点，不是独立验收。

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230324010000&to=20230324155959&output=json&filter=statuscode:200&fl=timestamp,length,original&limit=14)定位 [01:11:16 UTC 对应原件](https://web.archive.org/web/20230324011116id_/https://arxiv.org/list/cs/new)，公告头 `announced Fri, 24 Mar 23`；1–552 单页，New 1–321、Cross 322–359、Replace 360–552。正文 SHA-256 `e3668c06038f5646e0ca7fe8cf7dfb1741c1392e98feefdda1c5acec87b20436`。回放时间不替正文公告日期。
- 按日常约定分类查模型、训练/自监督、推理、量化校准、读写/执行接口、表示、评估、扩散/世界模型与 Agent，同义题名查漏，按 arXiv ID 归并；宽榜只作查漏和主题搜索，不把 552 条逐条做审阅。仅安全允许的题摘进入筛选。
- [DataCite 精确整日查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-23T16%3A00%3A00Z+TO+2023-03-24T15%3A59%3A59.999Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)实取第 1–3 页 300/300/125 条、725 个唯一 DOI。只作 v1 日期和主题补检，不能代替 Replace。#131 与旧榜同一 DOI，`registered=2023-03-24T02:23:02Z`，系 `arxiv.content`、`findable`，不使用错误摘要。

## 作者首批拟入选

23 项 arXiv v1 与插件披露已过[独立准入](ADMISSION_COORDINATOR.md)；[日报 §4](../../25/README.md#4-证据与知识整合)已列全部 29 个家族的作者确版证据，非作者仍需终审。两类首发不与五个旧家族的修订混算，不能把 552 条原榜当逐项审阅队列。

| 原榜与精确版 | 约束 → 具体增量 → 需核验的决定 |
| --- | --- |
| #49 [TRON](https://arxiv.org/abs/2303.12914v1) | 电信号执行复杂 Transformer 的数据移动/算子瓶颈 → 非相干硅光与电子模块的硬件设计 → 核算加速是否只是局部 MAC、是否计入转换和数据搬运，区分仿真和实物。 |
| #56 [UnAV-100](https://arxiv.org/abs/2303.12930v1) | 裁成单事件的 AV 识别看不到共现与长短不同的时序分界 → 未切视频的多事件定位与跨模态/时间依赖对照 → 核同一音视频任务下为何不能沿用裁段得分。 |
| #95 [PTQ 最坏组](https://arxiv.org/abs/2303.13003v1) | PTQ 通常以全量平均看部署收益 → 在分布变化与校准选择下单独测最坏组 → 核模型、校准与数据人口是否需要独立验收门槛；不从组风险推任意环境的安全保证。 |
| #99 [MELTR](https://arxiv.org/abs/2303.13009v1) | 微调只优化一个任务损失或手工定辅助权重 → 用双层目标学习非线性组合 → 核与等资源多损失对照、近似隐式梯度计算以及何时不值得增加路径。 |
| #131 [解耦检索增强分类 v1 PDF](https://arxiv.org/pdf/2303.13065v1) | 分类器的最优特征未必支持邻域检索 → 为两种读出解耦表示并插值标签分布 → 核独立索引/表示和训练稳定性的因果证据。**不可用 arXiv 摘要页正文代替 PDF**，见下。 |
| #137 [CORA](https://arxiv.org/abs/2303.13076v1) | whole-image CLIP 输入分布不同于区域且候选框会偏基础类别 → 区域 prompt 与预匹配分别改分类/定位 → 核新类 AP 的收益从哪条路径来。 |
| #159 [MagicFusion](https://arxiv.org/abs/2303.13126v1) | 两个冻住的扩散模型擅长区域不同 → 用 saliency 依赖的 CFG 输出混合两个噪声估计 → 核相同生成预算、空间失配和多次前向代价。 |
| #168 [GROOD](https://arxiv.org/abs/2303.13148v1) | 仅用域内数据训练的表征适配闭集分类，不必然可区分远端分布 → 比较通用预训练表征与域内表征，再在多 OOD 组核误报 → 不以个别接近完美的基准作为普适校准。 |
| #194 [Fairness-guided Few-shot Prompting](https://arxiv.org/abs/2303.13217v1) | 同示例不同顺序/形式造成 ICL 不稳定 → 用预测偏置量尺筛提示 → 检查局部任务上的偏置与准确率关联和选择时使用的标签/预算，不把量尺等同普适公平。 |
| #196 [Synthetic Data on Few-shot Detection](https://arxiv.org/abs/2303.13221v1) | 合成增加新类覆盖但新类 FP 可持续 → 比较生成样本多样性、copy-paste 与 CLIP 复核 → 明确召回增益和独立误报过滤顺序。 |
| #205 [CrOC](https://arxiv.org/abs/2303.13245v1) | 两裁剪视角相互独立聚类会引入未见内容与对象配对噪声 → 联合视角聚类作为稠密自监督目标 → 核无标签训练的转移实证及是联合聚类还是数据支持带来的收益。 |
| #222 [KgCoOp](https://arxiv.org/abs/2303.13283v1) | 学到的视觉语言 prompt 可特化到训练类 → 约束其文本表征偏离手写提示空间 → 核 seen/unseen 的张力及对模板/预训模型的依赖。 |
| #245 [Vietnamese MRC 不可回答题](https://arxiv.org/abs/2303.13355v1) | 基准下模型可由数据构造伪迹识别不可回答 → 重新比较标注流程和模型结果 → 核越语限定的人口与构造伪迹是否真影响评估结论。 |
| #247 [Cooperativeness Evaluation](https://arxiv.org/abs/2303.13360v1) | 语言场景像博弈不保证保留支付/行动结构 → 比较人和模型构造/判断的有效性，保留失败 → 验证特定结构先于能力评分；只取非操作性评估。 |
| #279 [Text2Video-Zero](https://arxiv.org/abs/2303.13439v1) | 冻结图像扩散逐帧并行生成会破坏时序一致 → 以 latent motion 和首帧 attention 共享时序约束 → 核短视频内收益与长期运动、身份漂移边界。 |
| #304 [ReVersion](https://arxiv.org/abs/2303.13495v1) | 文本反演常复现对象外观，不能复用对象间关系 → 以关系先验/对比目标区分可复用关系和外观 → 检查替换实体的外推与选择偏差。 |
| #305 [MAE Pre-pretraining](https://arxiv.org/abs/2303.13496v1) | 大规模有标签/弱监督视觉训练通常从随机初始化 → 加入自监督初始化并跨数据和模型尺度对照 → 把新增训练花费、收敛与迁移分别计量。 |
| #310 [BEAR](https://arxiv.org/abs/2303.13505v1) | 单一公开动作数据集会隐去真实应用任务分化 → 统一多任务和适配协议检查各模型排序 → 检验具体的排名或性能边界，而非为数据集规模准入。 |
| #311 [Quantization Model of Neural Scaling](https://arxiv.org/abs/2303.13506v1) | 平均 loss 的平滑幂律并不排除个别能力跳变 → 在离散子问题和使用频率假设下推导可共存的结果 → 理论、玩具和实际 LLM 探针分验；这里的量化不是低位权重。 |
| #314 [MV-JAR](https://arxiv.org/abs/2303.13510v1) | 随机在每段 LiDAR 序列内减帧不一定降低场景多样性 → 以完整序列划分小数据份额，并验证 voxel 自监督 → 主要核查数据量与数据多样性混淆这一评价纠偏。 |
| #318 [Persistent Nature](https://arxiv.org/abs/2303.13515v1) | 固定生成体积或逐下一帧推演不持久 → 相机无关、可外延空间网格与 decoder 控制重访 → 核同一已生成地图上的重访一致性，不外推真实动力学或物理控制。 |
| #319 [Ablating Concepts](https://arxiv.org/abs/2303.13516v1) | 只屏蔽原始提示词可能保留概念生成能力 → 用锚点分布目标改变受限概念产出并核邻近概念保持 → 只取模型治理及局部对照，不再现受版权保护内容，也不推出训练数据删除。 |
| #321 [VideoTaskformer](https://arxiv.org/abs/2303.13519v1) | 局部动作表示不足以判断步骤遗漏、顺序和长跨度 → 以整任务上下文预测遮蔽的弱标签步骤 → 区分程序结构的识别、长跨度预测与真实任务执行。 |

元数据冲突：#131 原榜和[精确 v1 摘要页](https://arxiv.org/abs/2303.13065v1)显示论文名为 *Retrieval-Augmented Classification with Decoupled Representation*，摘要却叙述 MigBERT。精确 v1 [PDF 首页](https://arxiv.org/pdf/2303.13065v1#page=1)和正文的标题、作者及方法均为解耦分类/检索的 kNN 方案。PDF 为该论文的正文证据，不用摘要页错误字段把它归到分词；v2 提交为 04-11，不能拿 v2 证明本窗正文。

分层边界：#41 [小型 Switch Transformer 临床文书分类](https://arxiv.org/abs/2303.12892)标题明示范围外；#93 [ChatGPT 关键词生成](https://arxiv.org/abs/2303.13001)完整题摘实测是已有接口上任务/提示比较，未给通用方法；#127 [DiffPattern](https://arxiv.org/abs/2303.13060)量的是 EDA 版图规则，候选/验证解耦是否独立于版图规则需边界抽检，不以“用了扩散”准入；#153 [LLM phase transition](https://arxiv.org/abs/2303.13112)完整题摘为抽象随机函数的列表式文本解码，未将理论阈值与实际模型分布已核绑定，保留为机制/类比的边界抽检。需限制的安全主题不读正文或委派。

## Replace 精确版本抽检

在五个具名家族保留重要替换；[非作者校准](ADMISSION_COORDINATOR.md)已确认实际父版差额，旧论文首次公开不随之搬日：

- #404 [BBDM v2 §4.4/表 3–4](https://arxiv.org/pdf/2205.07680v2#page=8) 对 [v1](https://arxiv.org/pdf/2205.07680v1)：不是 Brownian bridge 或 VQ latent 首发；新增比较不同空间压缩率、采样步数和最大方差。CelebAMask-HQ 上 BBDM-f4→f16 的 FID 21.350→22.061 仍伴 LPIPS 0.370→0.391，不写成全部指标无损；200/1000 反向步几乎同 FID（21.350/21.348）不替真实墙钟和其他数据集回归。
- #410 [gDDIM v2 Appendix C.4 及表 8](https://arxiv.org/pdf/2206.05564v2#page=26) 对 [v1](https://arxiv.org/pdf/2206.05564v1)：新增完整 score 前提与离线准备/在线求解的接口，以及 Predictor-only 与 Predictor-Corrector 同步数的成本反侧；后者 `2N-1` 次求值，不能把等步数表当等预算或墙钟。局部 CLD 高阶低步结果有恶化，主表的 50 NFE FID 刷新不是独立新算法。
- #424 [Masked Visual Modeling v3 追加实验表 15](https://arxiv.org/pdf/2209.01540v3#page=10) 对 [v2 表 16–17](https://arxiv.org/pdf/2209.01540v2#page=10)：混合 SIF+TVF 已在 v2，不重收。v3 新加 VidSwin-L 的 5 帧→16 帧版本，TGIF-Frame 68.0→68.4、DiDeMo AveR 55.4→55.8，仍低于 SIF 的 68.8/57.6；仅支持这一 WebVid 5 epoch、15% 随机 mask 配方，不能断言视频老师普遍退化。
- #461 [Versatile Diffusion v3 Appendix B.1–B.2](https://arxiv.org/pdf/2211.08332v3#page=20) 对 [v2](https://arxiv.org/pdf/2211.08332v2)：新比较图变体 CFG 的空图 CLIP embedding 与全零 embedding，附录示例各有优势；另示结构 hint 和图参考语义的独立接口。前者可改变何种 null 条件要回归，定性图不认证统计优势、语义解耦或通用兼容。
- #472 [Wavelet Diffusion v2 §4.1、App. D](https://arxiv.org/pdf/2211.16152v2#page=7) 对 [v1](https://arxiv.org/pdf/2211.16152v1)：512 的 FID/时间比较已在 v1，旧案也有 0.59 秒。v2 仅认新增的 CelebA-HQ 1024 FID 5.98 及 25 张 0.59 秒，且附录解释搬到低空间高通道的算术前提。1024 另去 attention、用 patch size 2，不把差额归因小波变换一项，也不把跨不同硬件/质量数并成因果。

拟排的五条相邻版：#465 [标签映射 v4](https://arxiv.org/pdf/2211.11635v4) 对 v3 未见改映射算法或核心腐蚀测试，变化集中在图示措辞；#535 [cTBLS v2](https://arxiv.org/pdf/2303.12024v2#page=6) 对 [v1](https://arxiv.org/pdf/2303.12024v1#page=7) 表 6 四个比例相同，两版均说明「涵盖参考内容」容许额外生成，不是新版才改评价协议；#536 [EZSD v2](https://arxiv.org/pdf/2303.12145v2) 对 v1 文本提取相同，未见受用主张改变；#539 [空间条件扩散 v2](https://arxiv.org/pdf/2303.12218v2) 对 v1 加致谢，实质机制不变；#548 [CIM v2](https://arxiv.org/pdf/2303.12670v2) 对 v1 未见核心相关性目标或转移证据变化。首发与替换是独立的日期/证据检查，此处不重跑前日条目。

## 机构原件和边界

- [OpenAI 开发者社区第一方公告 JSON](https://community.openai.com/t/chatgpt-plugins-are-here/115731.json)经协调者核定首条 `created_at=2023-03-23T17:26:51.103Z`（北京 03-24 01:26:51.103）。以这条具名公告作为潜在发布事件校准：模型对外部能力的选择，与插件声明/界面权限与实际调用分责。只审原文披露的初始接口、访问和可靠性限制，不证明产品普遍可用或自主运行安全；不把公告时刻反推成实际首批访问、博客首可读或检索源码初次公开。[博客](https://openai.com/index/chatgpt-plugins/)标 PDT 03-23；[HN 博客](https://hacker-news.firebaseio.com/v0/item/35277677.json)/[仓库](https://hacker-news.firebaseio.com/v0/item/35278597.json)只给最晚存在界 UTC 16:57:28/17:51:01（均为北京 03-24），仓 API 403 不重试，不否定此前公开。其它一期 Research 近邻 UTC 03-23 19:11:12，是窗口内定位，不等全部 Research 题录。
- OpenAI News RSS 1492 项按窗实返一项 [March 20 ChatGPT outage](https://openai.com/index/march-20-chatgpt-outage)，`pubDate=2023-03-24T07:00:00Z` 是 PDT 日标的当地零点；实际[最邻近原文回放](https://web.archive.org/web/20230324160942id_/https://openai.com/blog/march-20-chatgpt-outage) UTC 03-24 16:09:42 已是下一北京日，CDX 首请求 TLS 失败。只核官方公开的跨用户归属日志检查和新增监测，不读或复述触发路径。事件发生日不是复盘日；只有可界定北京时间的同期发布原件或厂商具名公告才决定复盘是否落窗。保留这条具名防御性来源，不计为确认候选或覆盖。
- [Google 博客精确 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-23T16%3A00%3A00Z&published-max=2023-03-24T16%3A00%3A00Z&max-results=50)实取一条 [VLMaps](https://research.google/blog/visual-language-maps-for-robot-navigation/)，`published=2023-03-23T12:08:00.012-07:00`，北京 03-24 03:08。论文 [v1](https://arxiv.org/abs/2210.05714v1) 2022-10 已有；作者[项目页 UTC 2022-11-27 回放](https://web.archive.org/web/20221127192043id_/https://vlmaps.github.io/)已链代码，[官方 Github 2023-01-17 实际回放](https://web.archive.org/web/20230117223902id_/https://github.com/vlmaps/vlmaps)有 README、`demo.ipynb` 与 examples 等文件。博客所链项目页本身不能给额外交互模拟一个可核的独立版本；该实物单独保留，等待带时间的具名新 demo 或 release，不能重报这一份论文/仓。Pubs 替代旧入口近邻 UTC 03-23 02:18:59；旧 DeepMind Blog 近邻 03-27，皆不能补本窗。
- [FAIR Research 同窗实际回放](https://web.archive.org/web/20230323223647id_/https://ai.facebook.com/research/)有 Notable Papers 与 Publications 区，但该可见目录未给本窗可定日的研究清单；Meta Newsroom 精确窗返空，两者不互代。Anthropic Research 标准地址的 Availability 返回 timeout，替代带尾斜线只定位 UTC 03-23 01:21:39 窗外。
- DeepSeek 官方历史域名近邻 UTC 02-01 22:24:27，非同期 Research；智谱 Research 与 ERNIE Blog 最邻近到 2026/2025；两旧仓精确窗 API 403，不绕限额。Seed default 四类各 0、无下一页，另用 `x-tt-locale: US/CN` 同年档验证 US 类别 1 有 11 条最早 02-20、随后 05-25，US 其余类及 CN 四类均返 0，裁本窗无；现行回填边界不等跨地区历史。MiniMax 英/中文近邻在 2026。Qwen 04-11、Moonshot 2023-04、MiMo 2025 不适用限具名线路。腾讯混元暂停未访问。

OpenAI plugins：与相邻日的同一归属歧义只做定点核，不重复算候选；其它机构入口待恢复。腾讯混元暂停未访问。
