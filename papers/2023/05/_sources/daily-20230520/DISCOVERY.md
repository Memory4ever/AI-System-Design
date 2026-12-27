# 2023-05-20：北京 05-19 的首批筛选

本窗 UTC `[2023-05-18T16:00Z,2023-05-19T16:00Z)`。作者：主协调。以下不是独立回执。

- [CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230519000000&to=20230519155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest%2Clength)返回 76 项，几次短期限超时不作无记录；[11:29:55Z](https://web.archive.org/web/20230519112955id_/https://arxiv.org/list/cs/new)按较长请求时限实际取得 1,278,880 字节，三栏 Fri, 19 May 23，New 1–376、Cross 377–430、Replace 431–651。651 个主 ID 顺序哈希为 `e18a8ac590d23ac378e131975958a967358a342da29cadb08ca7852fa3aa09fb`，与次晨确认仍滞留的两份原榜相同，只用作回放交叉核对。日界由现有公告和对应历史日程支撑；登记旁证 746 个跨类条目/3 页，不代修订，也不是评读数。
- 对 12 类以语言模型、长输入、token 化、分布式执行、GPU、quantization、视觉语言、扩散、规划、检索和 multimodal 表征选取题目线索，还按没有这些词的本窗相关标题补检。不全文处理宽表。以下 15 条实际读完同日题摘和身份，尚待独立准入。
- OpenAI 同窗 Research 捕获 [05-18 22:54:38Z](https://web.archive.org/web/20230518225438id_/https://openai.com/research)与 [05-19 10:20:21Z](https://web.archive.org/web/20230519102021id_/https://openai.com/research)，两份实际重放，均 161,573 字节；渲染 Research 清单链接序列一致，最新 [GPT-4 neuron explain](https://openai.com/index/language-models-can-explain-neurons-in-language-models/)官方 05-09，不属窗内。Google Publications [09:57:13Z](https://web.archive.org/web/20230519095713id_/https://research.google/pubs/)为 Angular 壳，指向可恢复的[精确内容哈希补档](https://web.archive.org/web/20230520075545id_/https://research.google/static/data/publications-5e68ed40932c3b354ff91572e417b76c02b1311baf33c67cd1abf07175919510.json)，共 14,951 行，2023 年 225 行，仅 `year`，无 BibTeX 细日期；不能证明当天无论文。十一个 CDX 域的时间参数统一 UTC `from=20230518160000`、`to=20230519155959`、`statuscode:200`、`limit=5`，机构缺口仍按 §2。
- Google 目标 Atom 的两份 `published` 为 `2023-05-18T14:08:00.001-07:00`（北京 05-19 05:08）和 `2023-05-18T10:12:00.006-07:00`（北京 05-19 01:12）。[TubeViT 官方博文](https://research.google/blog/sparse-video-tubes-for-joint-video-and-image-vision-transformers/)分别与 [2212.03229v1 原 PDF](https://arxiv.org/pdf/2212.03229v1)的 §3.2–3.6、Kinetics 和 Something-Something V2 评测对照：稀疏不同尺度的 tubes、单共享主干、向更大图像 ViT 转移、同组公开任务均已实质披露；博文没有实际代码发布或单列新的受控比较。精确 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2212.03229)登记方 `arxiv.content`、`findable`、`registered=2022-12-07T02:03:06Z`；v1 提交 12-06 18:53:58Z 与正常公告最早 12-07 01:00Z 的限定相符（北京 12-07），不重收研究机制。
- [PAIR 博文](https://research.google/blog/responsible-ai-at-google-research-pair/)为技术回顾：Data Cards 指向 FAccT 2022，置信评估 explorable 自标 2023-03，MakerSuite 官方先发 2023-03-14；[LIT v0.5 变更](https://github.com/PAIR-code/lit/blob/main/RELEASE.md#release-05)的图像/表格支持、分析模块和规模说明对应 [2022-12-02 的发布工件](https://pypi.org/pypi/lit-nlp/0.5/json)。旧件的 saliency 或 attribution 被报道不等于新的受控研究；可确认的本窗新增是将这些工作串成解释文章，不计作独立候选。
- Meta [Newsroom 原件](https://about.fb.com/news/2023/05/metas-infrastructure-for-ai/)的 [WordPress API](https://about.fb.com/wp-json/wp/v2/posts?slug=metas-infrastructure-for-ai&_fields=date,date_gmt,modified_gmt,link,title)实返 `date_gmt=2023-05-18T16:00:00`，等于本窗起点，拍平同主题来源时不采用网页后来更新日期。区分两类机制：MTIA 针对推荐等推理 workload 的硬软件分工，待对照作者具体实现与受限比较；[2023 RSC 第二期](https://ai.meta.com/blog/supercomputer-meta-research-supercluster-2023/)相对 [2022 一期实况/二期承诺](https://ai.meta.com/blog/ai-rsc/)新增的是完成状态及 Newsroom 三层 Clos 与满带宽的架构说明，不把既旧目标也把 5 exaflops 当实测训练 goodput。数据中心方向性计划和视频转码专用 MSVP 不因同篇发布自动成为候选。

## 首批准入

| arXiv 当期 New | 约束到结果差异的拟核命题 |
| --- | --- |
| [2305.10474v1 PYoCo](https://arxiv.org/abs/2305.10474v1) | 把逐帧扩散的独立噪声换成时序相关先验，核固定数据与模型下的时序质量、是否牺牲运动多样性，归 Ch24。 |
| [2305.10519v1 KaRR](https://arxiv.org/abs/2305.10519v1) | 从单模板评估变为多表述平均化的概率读数，核评价如何同人标和表面形式/频率解缠，归 Ch66。 |
| [2305.10601v1 Tree of Thoughts](https://arxiv.org/abs/2305.10601v1) | 在线只续一路不回看时，分支生成、节点评估与有界搜索改变消费单位；核同预算、自判错误和普通任务条件，归 Ch79。 |
| [2305.10614v1 隐藏状态分解](https://arxiv.org/abs/2305.10614v1) | 分开 token 的分解贡献和重跑删 token 的因果；核精确分解条件、归因指标及局限，归 Ch5。 |
| [2305.10657v1 PTQD](https://arxiv.org/abs/2305.10657v1) | 逐步累计的量化扰动不是普通一遍静态误差；拆相关/残差并变步级精度，对照 SNR 与质量，不据位操作估实际时延，归 Ch24。 |
| [2305.10683v1 Paxion](https://arxiv.org/abs/2305.10683v1) | 动作反义/倒放与对象识别分离，考察冻结模型外的时间监督和融合修改，归 Ch23。 |
| [2305.10727v1 GPUSQ-ViT](https://arxiv.org/abs/2305.10727v1) | 2:4 稀疏模式、低精度与 Tensor Core backends 必须对齐，核 A100/Orin 的模型/真实路径/基线，归 Ch49。 |
| [2305.10855v1 TextDiffuser](https://arxiv.org/abs/2305.10855v1) | 先预测关键词的布局再条件去噪，核数据、版式模块、字符准确性和同生成协议，归 Ch24。 |
| [2305.10874v1 VideoFactory](https://arxiv.org/abs/2305.10874v1) | 时空查询角色在 3D 窗交替，不把更大训练数据导致的提升归单一注意力改动，归 Ch24。 |
| [2305.10924v1 Diff-Pruning](https://arxiv.org/abs/2305.10924v1) | 从某时步的单点重要性变为受约束的关键步聚合；比较训练成本、画质与可执行结构，归 Ch24。 |
| [2305.10973v1 DragGAN](https://arxiv.org/abs/2305.10973v1) | 交互位置约束需要迭代移动与在当前生成状态重定位，不是简单预处理；要核先公开作者项目与能否捍卫失败/反侧，归 Ch24。 |
| [2305.11000v1 SpeechGPT](https://arxiv.org/abs/2305.11000v1) | 语音离散表示和逐阶段模态适配替代纯级联，核质量、训练步骤及早发版本，不把次日报修订折叠，归 Ch23。 |
| [2305.11014v1 PDDL 规划](https://arxiv.org/abs/2305.11014v1) | 拟合每题路径 vs 合成能解同域多任务的规划程序；只采用善意 PDDL 测试、状态反馈和训练/留出任务对照，归 Ch79。 |
| [2305.11171v1 TrueTeacher](https://arxiv.org/abs/2305.11171v1) | 用真实模型生成错误而非人为扰动参考摘要，再蒸馏评分者，核评价独立与领域迁移，归 Ch66。 |
| [2305.11175v1 VisionLLM](https://arxiv.org/abs/2305.11175v1) | 把任务和对象粒度交给指令和统一 decoder，核训练模板、布局输出限制和检测对照，不等任意未见任务通用，归 Ch23。 |

另读 [10435](https://arxiv.org/abs/2305.10435v1) 是 GPT 综述，没有受控反证，不准入；[10455](https://arxiv.org/abs/2305.10455v1)是机器人 position paper，取任务/场景合成思路为线索，作者没有实施该路线或提出可检验的新的实现对照，不支撑已实现系统，暂作代表性排除；[10459](https://arxiv.org/abs/2305.10459v1)是有实际硬件实证的模拟存内计算，仍需短读映射与目标负载才能判断是否存在可迁移模型执行的差额，不能当前直接关闭为应用；[11129](https://arxiv.org/abs/2305.11129v1)组合已有 LongT5/mT5/UL2，待辨跨语长序列的实际权衡而非只看指标，之后再决定。对攻击性、双用途生物和不属项目的医学/学科应用不下钻。

## 第二批完整题摘与官方核心正文

独立准入待校准；以下是初筛判断，不等标准审阅或 Books 结论。

| 材料 | 约束与可核判断 |
| --- | --- |
| [Meta MTIA v1](https://ai.meta.com/blog/meta-training-inference-accelerator-AI-MTIA/) | GPU 通用部署对 Meta 的小 shape、小 batch 推荐负载并不总是最有效。v1 把固定矩阵/数据搬运单元与可编程 PE、分层 SRAM、PyTorch FX/LLVM 和 embedding-bag/FC kernels 一并设计，五个 DLRM 工作负载的性能/瓦对照在较复杂模型并非统一占优。核是否能支撑按形状和 backend 覆盖选运行路径，归 `INFER-SCHEDULING` 的 workload 匹配边界或只作历史实验，不转译成 LLM 优劣。 |
| [Meta RSC 二期](https://ai.meta.com/blog/supercomputer-meta-research-supercluster-2023/) | 从已公开的两层无超卖网络计划迭代到实机 16,000 GPU、三层 Clos 的公开说明。可核增量是实际建成后的拓扑分层与整集群可访问性，而非 16,000 或 5 exaflops 首次被提及。拟 `TRAIN-DISTRIBUTED-TRAINING`；如果正文只证配置，不足以支撑新的拓扑决策，则仅记工程史实，不给 goodput 分。 |
| [2305.10434v1 Visualness](https://arxiv.org/abs/2305.10434v1) | 把图文对比训练里“一段文本应有一个匹配图像”的默认选择改为允许 NULL 视觉匹配；核非视觉判定、对照人类标注及是否可泛化到生成入口，不把可检索性与语言含义混同，拟 Ch23。 |
| [2305.10459v1 AnalogNAS](https://arxiv.org/abs/2305.10459v1) | 需要把模拟器返回的 analog IMC 约束纳入网络搜索而不是部署现有 DNN；实际 64 核 PCM 验证使其不只是一条硬件前景。只核硬件感知结构/噪声的设计差额、实测精度与模拟成本分开；若仅 TinyML 迁移结论不改 LLM runtime，日报范围止于此。 |
| [2305.10588v1 Masked LM scoring](https://arxiv.org/abs/2305.10588v1) | 子词分裂使常见单 mask PLL 把同词右侧 pieces 当提示，改变 BLiMP 等基准的排序；替代是只遮盖该词内目标及右邻 pieces。核同 tokenizer 和不同屏蔽的对照，不称 masked PLL 为归一化句概率，拟 Ch66。 |
| [2305.10612v1 PiP-MColl](https://arxiv.org/abs/2305.10612v1) | MPI 小消息的瓶颈可在 host 进程地址空间、复制与系统调用，而不是带宽；将共享地址空间和多发送者 collective 作为替代，核节点内外及消息大小的分界，不外推 NCCL，拟 Ch36。 |
| [2305.10626v1 Language Models Meet World Models](https://arxiv.org/abs/2305.10626v1) | VirtualHome 生成轨迹的多样性及预训练语言能力保留相冲突；作者对照目标/随机探索并结合 EWC/LoRA，核轨迹来源与原能力的共同对照，不把 simulator 文本生成当已学真实世界动力学，拟 Ch25。 |
| [2305.10679v1 Brainstorm](https://arxiv.org/abs/2305.10679v1) | 在普通编程竞赛题把多样化解法设计前移，用选择后的构想再生成代码。与本窗 ToT 按是否在线回溯、是否能匹配测试/调用预算区分；不从 pass@k 混合成本推断相同算力优势，拟 Ch79。 |
| [2305.10722v1 DSD](https://arxiv.org/abs/2305.10722v1) | 生成扩散的跨模态 attention 读数可经小样本 prompt 学习作匹配，而非另从头训练判别器；核哪些参数调整、基线监督与数据分布，不把 attention weight 当因果证据，拟 Ch23。 |
| [2305.10736v1 CoFactSum](https://arxiv.org/abs/2305.10736v1) | 在生成时用遮盖/反向条件代理改变语言偏好与无关输入；核与普通重排的对照，不从作者画的因果图直接验证真实因果，拟 Ch66。 |
| [2305.10764v1 OpenShape](https://arxiv.org/abs/2305.10764v1) | 3D 对齐规模受标注噪声与 hard negatives 限制；除了堆数据，确有数据筛选、模型尺度和 hard negatives 比较的拟核增量。确认 Objaverse-LVIS 对照和消融，不把检索或闭集认知升级成世界状态，拟 Ch23。 |
| [2305.10769v1 CUD](https://arxiv.org/abs/2305.10769v1) | 原有独立 teacher 训练付两次成本，训练内跨去噪时间步的一致目标改变快采样条件。分开一次训练的 15 步与再训的单步，不混 FID，拟 Ch24。 |
| [2305.10818v1 DDLM](https://arxiv.org/abs/2305.10818v1) | 连续扩散语言模型的 early exit 是 CDCD 机制之外的明确候选，核提前停止的速质/冻结对照、实有 artifact；不是把旧方案重新开源就作新模型范式，拟 Ch24。 |
| [2305.10998v1 UNIWEB](https://arxiv.org/abs/2305.10998v1) | 冻结参数知识和可更新网页检索并行；按模型置信发起检索，并用检索显要 span 训练。核置信代理的失败及训练和检索预算，不等可靠事实检查，拟 Ch76。 |
| [2305.11116v1 LLMScore](https://arxiv.org/abs/2305.11116v1) | 全局图文匹配评分忽略多对象组合，先用不同粒度描述再让模型评分；对照人标相关性与 caption 漏失、模型偏好，不能将 rationale 当真实性，拟 Ch66。 |
| [2305.11169v1 formal meaning](https://arxiv.org/abs/2305.11169v1) | next-token 模型探针可能由探针后学语义，作者让表面程序近似不变而干预语言语义以区别两者；核程序状态探针和生成正确性相关，但不能把读出或相关当模型内部使用的因果证明，拟 Ch5。 |
| [2305.11095v1 PromptingWhisper](https://arxiv.org/abs/2305.11095v1) | 不加训练时改变特定 speech 任务 token/前缀，核落在任务路由还是已经支持的指令组合，并限制未见语种和同模型 baseline，拟 Ch23，若只有额外模型供给则收窄。 |

[2305.11022v1 Massively Parallel RWS](https://arxiv.org/abs/2305.11022v1)是利用图条件独立进行重要性权重组合的实质机制，不把题目里的 parallel 当 GPU 证据。需补读稀疏/低树宽前提及与训练/模型计算主线的连接；没有可靠 owner 则不套分布式目录。[2305.11129v1 mLongT5](https://arxiv.org/abs/2305.11129v1)仍以 LongT5/mT5/UL2 的有界组合为线索，需核是否比已有架构带来独立设计证据，不能仅凭跨语成绩准入。定向未按宽表逐篇全文处理。

## 具名首发线索及复核位置

- DragGAN：GitHub 仓 `created_at=2023-05-18T10:08:02Z`（北京 05-18）本身只证建仓。[作者项目页](https://web.archive.org/web/20230519060439id_/https://vcai.mpi-inf.mpg.de/projects/DragGAN/)原始 12,997 字节实际回放，已含 motion supervision、迭代点追踪说明与作者 PDF 链，捕获北京 05-19 14:04:39。精确 CDX 05-16～20 最早项目页/仓原件均在北京 05-19；v1 也见当窗 New、[登记](https://api.datacite.org/dois/10.48550/arXiv.2305.10973) 05-19 01:03:05Z。未凭仓创建时刻前移；只处理已知的同窗证据，不把抓取秒点当首发秒点。[v1 §4](https://arxiv.org/html/2305.10973v1#S4)有生成模型内部的编辑对照；真实图像须 inversion，少纹理的点会漂移，非分布姿态可出错。
- Tree of Thoughts：[作者仓](https://api.github.com/repos/princeton-nlp/tree-of-thought-llm)创建于 `2023-05-17T20:24:56Z`，同期作者仓/个人主页的精确 CDX 05-16～20 无捕获，不把创建字段当机制正文。精确 v1 见当日 New 与 [arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.10601) 05-19 00:54:18Z 的登记；v1 还没有定义生产验证。作为后续审阅位置，[v1 §3–4](https://arxiv.org/pdf/2305.10601v1#page=4)拆 proposal、value/vote、搜索条件；Game of 24 表 1 的 4%（CoT）与 45%/74%（ToT 幅宽 1/5）未等调用和 token，填字小例子的 evaluator 也会拒掉已解状态。Ch79 已直接写出 trial 和分支预算 / 回溯，不要求另写算法导览。

## 当窗 Replace 前后版本核对

以下按原公告定位版本，不将作者提交日当公告。拟进证据表的只取版本差额，不重复评分。

- #458 [Bamboo v2](https://arxiv.org/html/2205.10505v2) → [v3](https://arxiv.org/html/2205.10505v3#A2)：前版已有宽深实验与 MAE 对照；v3 Appendix B/Table 6 新说明实际 MAE 预训练 images/s/core，B/L/H 均约原配置的 0.9，relative compute 为 1.0/1.1/1.0；Base/Large 是 128 TPUv3 核、Huge 256 核，三档不横比绝对速度。是等或近算量不保吞吐的实测反侧，不证逐层装载的部署净省；拟重要修订，考察 Ch36/Ch54 仅一个 owner。
- #510 [推理蒸馏 v1](https://arxiv.org/html/2212.00193v1) → [v2](https://arxiv.org/html/2212.00193v2#S5)：拆问题与答案的蒸馏、子问消融 v1 已有。v2 §5/Fig.4 新增普通 StrategyQA 的支持事实上游来源比较，GPT-2 Large 吃 GPT-3 生成事实反从 60.51 降到 58.07；正确标注与生成标注不能通算相同监督。拟重要修订，范围限作者试验，不对长链或其他模型作保真保证。
- #515 [GRAIN v1](https://arxiv.org/html/2212.07634v1) → [v2](https://arxiv.org/html/2212.07634v2#S5.SS4)：注意力内部裁剪及 embedding factorization 不是 v2 的新算法；v2 新 `StructReg` 分配形状及 Fig.5/Appendix D，M40、batch 128、512 tokens 的速度-质量相互作用。对照不把所有非规则 shape 的资源预测当实测，保留被剪维度、真实 kernel 执行与精度；拟重要修订，Ch49 的可执行形状优先。
- #568 [Neural Comprehension v1](https://arxiv.org/html/2304.01665v1) → [v2](https://arxiv.org/html/2304.01665v2#A4.SS3)：AutoCoNN 的 20 次候选和普通算术正反例在旧 Table 3 已有，不报成新增；新增的是 D.3/Table 6 的同批同长 T5 CPU/GPU 开销实测。只采用普通字符任务的接口代价，不从局部模型硬件对照外推服务加速。
- #587 [Unlimiformer v1](https://arxiv.org/html/2305.01625v1) → [v2](https://arxiv.org/html/2305.01625v2#S5)：旧 Table 3 已有 PRIMERA 的推理期适配及 GovReport/SummScreen，和新表的 R-L 25.9→26.3 / 18.3→19.1 一致。核已有长输入样例和成本尺度，不重复采用；本窗选读是恢复前后版事实，未重新宣称首次机制。
- #592 [LLM2Loss v1](https://arxiv.org/html/2305.03212v1) → [v2](https://arxiv.org/html/2305.03212v2#S4.SS2)：旧 Table 2 已有回归和排序两类 loss diagnostician；v2 Table 2 对应重做的排序相关与第三种分类输出，不能按重排后的 Table 3 或不匹配的人口直接作版本提升。新增对照没有给能与该特定属性人口分离的独立常规部署证据，筛查关闭，不录敏感个体推断。
- #594 [LMEye v1](https://arxiv.org/html/2305.03701v1) → [v2](https://arxiv.org/html/2305.03701v2#S4)：不是重报语言请求触发视觉接口。新增同 BLIP-2 型号组合对照在 OK-VQA 48.91→53.96，但 VQAv2 59.95→57.60；VCR 有不按四选一协议的基线缺测，同型号不等可隔离额外指令训练的纯机制效应。官方历史的 v3 另提交，不挪用。拟入本日重要修订。
- #595 [PKG v1](https://arxiv.org/html/2305.04757v1) → [v2](https://arxiv.org/html/2305.04757v2)：旧 Table 3 已扫多种生产者规模，新版删去 OPT-7B 行，保留 LLaMA-7B 的 NQ-Table 28.8、OPT-2.7B 的 17.9；旧 Fig. 3 已扫不同消费者 New Appendix C 细列旧图结果。不把呈现调整当独立新配平对照，也不把生成文本当已证事实。
- #597 [Data Kernels v1](https://arxiv.org/html/2305.05126v1) → [v2](https://arxiv.org/html/2305.05126v2#S6.SS4)：主机制和固定探针的相关对照已在旧版；v2 §6.4 仅新增说明精确 SVD 的 bootstrap 扩展瓶颈和未来加速方向，无实测的替代计算或新增失败统计。记录边界，不把限制段落当新算法。
- #600 [CoScript v2](https://arxiv.org/html/2305.05252v2) → [v3](https://arxiv.org/html/2305.05252v3)：主体段落及表对读高度一致，可见改动集中于 Fig.5 旁的 constraint instances 词语和 Appendix 界面文字，普通文本约束的核心筛查和对照不变；代表排除，不声称图像逐比特相同。
- #646 [MemoryBank v1](https://arxiv.org/html/2305.10250v1) → [v2](https://arxiv.org/html/2305.10250v2)：可见机制、记忆更新/遗忘和有限比较同版，唯一有意义的文本 diff 删除一条数据来源脚注；不据此重评记忆算法、复报或推断数据安全。若日后采用那组训练资料，需要重新核其出处。

**下一步。** [两批准入](ADMISSION_INDEPENDENT.md)已通过；十一组版本差额有作者材料，等非作者复核。机构档继续有界恢复。尚无整日完成声明。
