# 2023-12-16｜作者首批准入校准

来源窗口仅北京时间 2023-12-15（UTC `[2023-12-14T16:00:00Z, 2023-12-15T16:00:00Z)`）。2026-12-09 22:09 +08:00 检查：[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231215&to=20231215&filter=statuscode:200&output=json) 返回 HTTP 200；[原榜回放](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new) 显示 New / Cross / Replacements 均为 Fri, 15 Dec 23，`1–708 of 708`，单页上限 2000。HTML SHA-256 `494207d6dcdb1e1c61b1119c9c5390b12346df6ff9481f8b74a43cd20864a048`。这是当天批次的官方目录，不把宽榜全变成审阅队列。首批从语言/训练、长上下文、低精度、界面多模态和 World Model 的标题切片取回精确题摘；其余范围与修订仍在扫描。

[当期 arXiv 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：周四 20:00 EST 名义下界为 12-15 01:00Z，即 09:00 BJT；下表均属该轮 New。以 [DataCite arxiv.content 当天登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-12-15%20TO%202023-12-15%5D&page%5Bsize%5D=1000) 作阳性对照，单页共 883 个全学科登记，不作覆盖分母，也不用后改标题替代 v1。示例 [Zebra DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.08618) 登记 `2023-12-15T02:25:54Z`，v1 提交 `2023-12-14T02:45:31Z`；两界同一 BJT 日。后续按示例查证各 v1；正式修订另用榜及父子精确版本，不用 DOI 初登记时钟。

| 读过的精确题摘 | 初判、要定点验证的命题 | DOI `registered`（2023-12-15 UTC，均 findable） |
| --- | --- | --- |
| N60 [PolyGRAD](https://arxiv.org/abs/2312.08533v1) | 2+2+3=7，Ch25。由按步滚动改为对整条状态-动作序列去噪，再用策略动作梯度引导；要分开长轨迹误差、采样成本与最终 imagined RL。提交在截点之后且次日登记，不把 12-13 提交当公告。 | `02:23:52Z` |
| N82 [ZeroQuant(4+2)](https://arxiv.org/abs/2312.08583v1) | 2+2+3=7，Ch49。INT4 校准/粒度在生成任务的质量损失与 FP6 存储/解包执行的取舍；核实哪些任务和硬件上确实买回复杂生成质量，不能把相近 latency 当普遍优势。 | `02:25:02Z` |
| N101 [Zebra](https://arxiv.org/abs/2312.08618v1) | 2+2+3=7，Ch22。把全局能力保留在部分层，不等于消除全局层平方代价；定点核局部/全局比例、可比长度与训练日程。 | `02:25:54Z` |
| N253 [CogAgent](https://arxiv.org/abs/2312.08914v1) | 2+2+2=6，Ch23。双分辨率保留小 GUI 元素的视觉细节，核高分辨输入的融合成本和 screenshot-only 评价分母；不写成生产 GUI 执行可靠性。先查团队旧项目是否已公开同一正文。 | `02:33:17Z` |
| N261 [Math-Shepherd v1](https://arxiv.org/abs/2312.08935v1) | 2+2+3=7，Ch31。用自动过程监督替换手标步骤，高分能否归因于步骤标签而不是搜索预算或 teacher。核 v1 原题原数，不用新版标题或榜单数字。 | `02:33:50Z` |
| N328 [Holodeck](https://arxiv.org/abs/2312.09067v1) | 2+2+2=6，Ch25。语言输出关系约束，几何求解落布局；分清场景可生成、用户偏好、任务可完成三个指标。团队公开日另查，生成场景不等于动作条件动态。 | `02:37:20Z` |
| N380 [低精度微调 outlier](https://arxiv.org/abs/2312.09211v1) | 2+2+2=6，Ch28/49 待定唯一 owner。超大激活共用缩放抹掉小量，另行表示后用整数 tiling 保持低位算子；核证是精度/误差控制还是实测端到端提速。 | `02:41:05Z` |
| N385 [Successor Heads](https://arxiv.org/abs/2312.09230v1) | 2+1+2=5，Ch5。跨已测模型寻找可干预的序数后继头，不只相关性；要区别单头的直接 logit 效应、行为因果和数值算法普遍性。 | `02:41:35Z` |
| N392 [TinyGSM](https://arxiv.org/abs/2312.09241v1) | 2+2+2=6，Ch27。用清洗后的合成题和独立 verifier 取得小模型的特定 GSM8K 工作点；训练数据、模型与测试时多样本预算必须分开，不能用 81.5% 推出无搜索的小模型胜教师。 | `02:41:52Z` |
| [Dietary Assessment with Multimodal ChatGPT](https://arxiv.org/abs/2312.08592v1) | 代表排除（领域应用）：现有模型用于膳食识别、份量等评估，没有同条件证明通用多模态方法或系统机制。 | 不作必要日期请求 |
| [Local Conditional Controlling](https://arxiv.org/abs/2312.08768v1) | 代表近邻，暂不作排除：题名看似又一控制模块，需核输入局部性是否带来可区分的控制冲突边界，不能只凭应用标题断言。 | 初筛继续 |
| [Google StyleDrop](https://research.google/blog/styledrop-text-to-image-generation-in-any-style/) | 代表时钟边界：目录日期 12-15，但[作者 arXiv 正文](https://arxiv.org/abs/2306.00983v1)更早。只查博客是否有可核的实质新增，不以官方二次介绍重计机制。 | 不适用 |

请求非作者先核拟准入、代表排除及时间口径。此为作者初筛，不是证据审阅或 Books 写入许可；受反馈影响的材料等校准后再深读。混元保持暂停，不访问也不从替代入口恢复。未扫清的来源、修订及后续证据均不得写作零。
## 后到主题：新稿增量与代表排除

BJT 12-15 原榜 1–708，只在 12 类的表征/视觉语言、时序生成、训练和稀疏计算、Agent/具身与有实质信号的 Replace 浏览题名和近邻完整题摘。下列是与首批无重复的拟准入；还须独立校准及相应原件审阅，不以覆盖旧 708 ID 说已经全部完成初筛。

| 实榜位 | 准入或可证伪边界 |
| --- | --- |
| N80 [DCI v1](https://arxiv.org/abs/2312.08578v1) | 拟入 2+2+2=6，Ch23；把精细区域文本与相应 sub-crop 做匹配，检验普通 CLIP 指标提高是否代表空间内容绑定；分完整 1K 词长标注与摘要到 77 token 的 sDCI，不混同视觉模型增益或只是一份数据量增加。 |
| N153 [StemGen v1](https://arxiv.org/abs/2312.08723v1) | 拟入 2+2+2=6，Ch24；已有音频 stem 作为条件，非自回归补其他声部，核音乐描述匹配与条件连贯的独立对照，私有数据/开源数据与多个 sampler 增量分账。 |
| N219 [Vista-LLaMA v1](https://arxiv.org/abs/2312.08870v1) | 拟入 2+2+2=6，Ch23；视觉→语言 attention 距离固定但文字内部位置保留，多个帧的 projector 又是另一变化；核两者消融、视频长度分项及视频幻觉 proxy。Seed 目录实际 `ArticleMeta.PublishDate` 12-12 与提交日相同，链接反向只到 arXiv，未得 12-12 同核心正文；实榜 N219 与 [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.08870) `registered` 12-15 02:32:12Z 给 arXiv 公开证据。若恢复同期 Seed 正文或早稿才改首次归属。 |
| N223 [Agent Attention v1](https://arxiv.org/abs/2312.08874v1) | 拟入 2+2+3=7，Ch22；用少量 agent token 先聚再广播，把完全 softmax 读图改成固定中介；核两次 softmax、局部增强和 agent 数量对应的质量/算量，视觉模型不推因果文本可精确检索。 |
| N248 [Context-PEFT v1](https://arxiv.org/abs/2312.08900v1) | 拟入 2+2+2=6，Ch30；按 token 模态/type 由不同 adapter 处理，区别 shared adapter 与按整个样本自动选专家。核同训练数据、模态接口、每分支容量及只见 COCO 不能代表广任务切换。 |
| N323 [ReCoRe v1](https://arxiv.org/abs/2312.09056v1) | 拟入 2+2+2=6，Ch25；有对比不一定得到对风格变化有用的状态，另让深度/重建等辅助任务提供不变约束以影响下游控制。核已见/未见环境分离及同世界模型的消融，外观泛化不等完整因果真实。 |
| N337 [SpiNNaker 2 Language Modeling v1](https://arxiv.org/abs/2312.09084v1) | 拟入 2+1+2=5，拟 Ch6/Ch22 选唯一 owner；让事件式 EGRU 条件跳过模型更新并在具名试验芯片实测。对照是 LSTM 级任务，不是大规模 Transformer；硬件能量、测时与模型质量分开审。 |
| N355 [Tokenize Anything via Prompting v1](https://arxiv.org/abs/2312.09128v1)、N364 [GLEE v1](https://arxiv.org/abs/2312.09158v1) | 两个独立表示事件，分别拟 6：TAP 给 mask token 同步增加语义 token 并接可选文本消费者；GLEE 用统一对象表示跨图像/视频的检测、定位、mask 与追踪。核语义先验、训练数据与零样本分项，跨任务共享接口不授完整多任务最优。 |
| N372 [Vision-language rewards v1](https://arxiv.org/abs/2312.09187v1) | 拟入 2+2+2=6，Ch26；预训练相似度可作为视觉目标的训练反馈，需要把实际任务成功与代理、环境/观测支持和视觉编码器大小拆开，不将相似度提升当物理效果证明。 |
| N395 [Reward Model Ensembles v1](https://arxiv.org/abs/2312.09244v1) | 拟入 3+2+2=7，Ch31；分离 rerank 与实际训练下的分布移动，比较预训练 seed 与只换微调 seed 的集成，保留集成仍会过优化的反侧。只取评价/对齐证据，不提取操作性漏洞工作流。 |
| N400 [VL-GPT v1](https://arxiv.org/abs/2312.09251v1) | 拟入 2+2+2=6，Ch23；同一 AR 序列上连续视觉向量和离散文本由不同 tokenizer/decoder 消费，检验共享预测次序是否就能支持双向生成及数据/评价口径，不能从统一目标抹去视觉解码成本。 |
| N206 [Diffusion-C v1](https://arxiv.org/abs/2312.08843v1) | 代表近邻暂待，不凭 corruptions 命名入选：只在能拆出同生成训练/算量、腐化给特定结构导致失效时进评价；不同采样器排行榜不足。不得把故障样本或图像配方写成可执行攻击内容。 |
| R514 / R600 / R667 / R680 / R693 / R701 | 旧家族 Data Portraits、InternLM-XComposer、Concordia、Functional GD、VILA 与 SwitchHead；精确父子版只核新评价、决定性修改或撤回，不按新上榜再次计首发。 |

N206 的定点已完成：读 [Diffusion-C exact v1](https://arxiv.org/pdf/2312.08843v1) §§2–3/T1/Fig.3，只看防御性度量边界。不同模型的结果没配平训练、采样或执行预算；同一个 DDPM 设置的输入扰动比较中，CIFAR-100 的干净条件 FID 44.31 与同表一扰动切片 44.10 已能反驳“某类扰动一定更差”，后续强度也非单调。部分图像的再生成 FID 不能辨认拓扑、均值/方差和模型结构的独立因果，未给改变本项目生成评估契约所需的控制；拟代表排除，不采用倍率、不保构造或复现步骤。N59 另见[确版待校准](N59_COST_ADAPTIVE.md)。
