# 2023-03-21 Daily：当窗来源与首轮发现

唯一来源窗：北京时间 2023-03-20，UTC `[2023-03-19 16:00, 2023-03-20 16:00)`。本日独立启动，原件暂存 `/tmp/asd-march21-writer/`，检查 2026-12-26 +08:00。不使用 Catchup、Weekly；Hunyuan 按指令暂停、不访问。[首批准入及早稿独核](ADMISSION_COORDINATOR.md)已通过 13 项，TypeT5 排除于首发；不代整日。

## 实际公告与 DataCite

- [精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230320000000&to=20230320155959&output=json&filter=statuscode:200&fl=timestamp,length&limit=16)回传 16 条候选捕获。实际 [00:25:08Z](https://web.archive.org/web/20230320002508id_/https://arxiv.org/list/cs/new)页仍为 Fri, 17 Mar；[00:26:21Z](https://web.archive.org/web/20230320002621id_/https://arxiv.org/list/cs/new)与[00:35:45Z](https://web.archive.org/web/20230320003545id_/https://arxiv.org/list/cs/new)三段均写 Mon, 20 Mar。两份后榜的 (分段、位置、ID、标题) 相同；New #1–241、Cross #242–288、Replace #289–481，481 唯一。按教师/轻量架构、视觉语言/表示、生成条件及后训练、运行时和环境适应、world model 等主题查漏，定点读有关摘要与修订信号，未将原榜转成逐项关闭队列。
- [DataCite 精确 arxiv.content UTC registered 查询](https://api.datacite.org/dois?fields%5Bdois%5D=doi%2Cregistered%2Cstate%2Ctitles%2Csubjects%2Ctypes&page%5Bnumber%5D=1&page%5Bsize%5D=300&query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-19T16%3A00%3A00Z+TO+2023-03-20T16%3A00%3A00Z%5D)实际随 `links.next` 取 300/300/15，615 个唯一 DOI，末页无 next。只作 v1 身份/主题补检，不从登记反推修订或全部公开事件。

## 首轮拟入选

| 原件 | 候选增量及取证边界 |
| --- | --- |
| New #21 [HIVE v1](https://arxiv.org/abs/2303.09618v1) | 给定图像和编辑指令时通用生成质量不等遵循偏好；区分奖励拟合、扩散微调和人评，并查训练/偏好/评价三个数据量的边界。 `TRAIN-RLHF` 与 `MULTIMODAL-GENERATIVE-PARADIGMS` 的分责，限原测试。 |
| New #30 [KD-NAS v1](https://arxiv.org/abs/2303.09639v1) | 手选已预训练学生局限部署形状；以硬件时延与小代理集上的教师蒸馏选架构，再在下游数据蒸馏。核等时延的学生、更弱教师组、搜参总费用及 GLUE 排除项，不将 BERT 的延迟当生成吞吐。 `TRAIN-SFT`。 |
| New #31 [SUD² v1](https://arxiv.org/abs/2303.09642v1) | 未知前向退化且无成对样本，不能只训练配对逆算子；引入去噪/扩散作为学习监督而非每次推理都直接生成整图，核数据约束及去噪器偏差。 `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| New #70 [ElasticViT v1](https://arxiv.org/abs/2303.09730v1) | 一超网承载跨度很大的子网，随机相邻更新可能混合冲突；复杂度/表现感知采样后再对设备搜子网，核等预算采样、准确度、设备和搜索代价，不把 FLOPs 当实测延迟。 `INFER-TENSORRT-LLM` 的执行产物邻接。 |
| New #75 [SRFormer v1](https://arxiv.org/abs/2303.09735v1) | 大区域全注意力预算迅增；重排空间/通道压缩交互映射保更大受测视野，核窗口/参数/任务及是否只能作为超分机制。 `MODEL-SELF-ATTENTION`。 |
| New #101 [Sparse Visual Domain Prompts v1](https://arxiv.org/abs/2303.09792v1) | 按图稠密覆盖的视觉 prompt 会压掉密集预测本需像素；确版的单程/连续适配使用 EMA 教师生成伪标签，稀疏适配不代表任意请求都须在线更新。核占位对照、目标域权限与额外费用。 `MULTIMODAL-REPRESENTATION`。 |
| New #124 [FreeDoM v1](https://arxiv.org/abs/2303.09833v1) | 为每条件训练时间相关分类器不易迁移；把预训练条件消费者作为无时变能量嵌入采样，核新的条件适用范围、前向/梯度费用与图像质量，免训练不等免代价。 `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| New #137 [DiffusionRet v1](https://arxiv.org/abs/2303.09867v1) | 根据检索候选条件似然选名次不直接评输入分布变化；把查询与候选联合建模并保对比特征监督，核实际 OOD 协议、索引/采样成本，不把联合分布当通用 OOD 检测保证。 `AGENT-RAG`。 |
| New #202 [GlueGen v1](https://arxiv.org/abs/2303.10056v1) | 替换冻结生成体的编码器意味着 latent 消费合同变化；针对平行语料训练显式对齐器，将新语种/模态投到旧条件空间，分别评接口开销、质量及 prompt 分布。只读文图/普通音频表示，不播放媒体。 `MULTIMODAL-REPRESENTATION`。 |
| New #207 [Learning-Accumulation-Ensemble v1](https://arxiv.org/abs/2303.10070v1) | 单一小适配器要同时跟新任务和保旧任务；分在线 PET 与动量累积副本，预测时集成；核多类 PEFT 的速度校准、双路径费用、任务认识及常见数据集对照。 `TRAIN-SFT` / `TRAIN-LORA` 邻接。 |
| New #233 [Dynamic UTD v1](https://arxiv.org/abs/2303.10144v1) | 互动采样经验不断变化，固定早停和固定更新率不直接适用；从连续采得但不回训的一小份留出数据检测欠/过拟合并调每单位新数据更新次数。核 DreamerV2 的比较、环境预算和留出策略，限受测 RL。 `MULTIMODAL-WORLD-MODELS`。 |
| New #235 [CoDEPS v1](https://arxiv.org/abs/2303.10147v1)、#236 [CoVIO v1](https://arxiv.org/abs/2303.10149v1) | 两个独立家族，均用限容量更新样本，但前者以稀类别/多样性及 pseudo-label 域混合约束感知，后者以多样性回放并将估计与适配异步分路，需分别核任务协议、旧域指标、内存与在线延迟；不外推主动控制或真实安全性。 `MULTIMODAL-EMBODIED-VLA` 的受限状态输入。 |

## 排除、修订和机构边界

- New #213 LP-SLAM 完整摘要是把通用语言模型用于场景文字分组/地标判断和导航等用例，未给可分离的新估计器或实际设计边界；New #147 mCPT 的类感知多语学习主要对指定 SemEval 任务，未见改变通用多语表示选择的证据；New #225 的翻译往返性别平衡探针是有意义的窄评估，但作为本窗口模型证据会混淆翻译器、提示及单任务模板下的行为，不报总体公平性，也不据领域改变实测声称。涉及医学、武器化、生物风险、攻击、密码及音乐素材的标题作安全分流，不查方法或附件。
- Cross #284 GPTs are GPTs：有具名 [OpenAI 原发](https://openai.com/index/gpts-are-gpts)署 03-17；当窗 arXiv 收录不把社会经济职业暴露评价变成新技术机制或第二次首发。只定点辨识窗外工件，不重跑既有报告。
- New #5 [TypeT5 v1](https://arxiv.org/abs/2303.09564v1)不计首发：[窗外 OpenReview 实际原页](https://web.archive.org/web/20230314215045id_/https://openreview.net/forum?id=4TyNEhI2GdN)公开同作者、题名、PDF 链接、CodeT5、静态上下文及迭代型别核心。OpenReview PDF 单入口 403 不否定已见方法，也不能靠 arXiv 重新收录一次；只在取得可证的当窗实质差额时定点重开。

## Replace 直接父版比较

以下由原榜序号与官网提交史锁版本；提交时间不作公开归属。只问信息是否改变既有取舍，不采更晚的版本。

| 条目与原件 | 作者差额、拟处置 |
| --- | --- |
| #328 [Temporal Attention v2](https://arxiv.org/html/2206.12126v2#S4.T6) / [v1](https://arxiv.org/html/2206.12126v1#S4.T6) | **拟收。** Table 6 真新增去静态分支和去动态分支两行：Moving MNIST 完整 19.8、去 SA 23.2、去 DA 22.4；去 DA 所报 FLOPs 仍 15.96G。TaxiBJ/TrafficBJ 更名不是新实验，原表分数同。只采用分路消融，不重报原时序模块。 |
| #335 [Treeformer v2](https://arxiv.org/html/2208.09015v2#S4.T4) / [v1](https://arxiv.org/html/2208.09015v1) | **拟收。** 新 Table 4 由理论/有效计算增加实际单线程 CPU 延迟对照；Xeon P-8136、单模块、batch=1、8 heads、宽 768 下，长度 1,024 TF-A 113 ms、基线 108 ms；4,096 是 0.549 s 对 1.83 s。v1 不含该表；不推 GPU、整模型或任意延迟。 |
| #359 [TabLLM v2](https://arxiv.org/html/2210.10723v2#S7.T11) / [v1](https://arxiv.org/html/2210.10723v1) | **拟收非医疗评价。** 补公开表格数据与多 prompt/五种子敏感性；只采 Table 11 的 Bank 0-shot 选定 prompt 0.63、五 prompt 均值 0.64、SD 0.01，及 California 0.61、均值 0.59、SD 0.01，区别提示之间的分布和随机性。目标不是宣称提示全不敏感或普遍优于树模型；不采医疗切片。 |
| #375 [DETRDistill v4](https://arxiv.org/html/2211.10156v4) / [v3](https://arxiv.org/html/2211.10156v3) | **拟排。** 比到实际父版（不是 v1）：58 段、73 行、14 图注同序一致；不把已公开蒸馏、度量当新。 |
| #390 [RGBD2 v2](https://arxiv.org/html/2212.05993v2#S5.T3) / [v1](https://arxiv.org/html/2212.05993v1) | **拟收。** 新 Table 3 将不同稀疏率下的指导强度、颜色与几何放同表；5% 输入时 β=1→2，颜色 PSNR 14.6→14.5、mesh CD 1058→1562；50% 时 CD 100→87.2。Table 1 分别报告训练、每场景优化与单视角渲染，异后端等不能组成公平速度倍率。 |
| #398 [Tune-A-Video v2](https://arxiv.org/html/2212.11565v2#S5.T1) / [v1](https://arxiv.org/html/2212.11565v1) | **拟收。** 新 Table 1 对帧一致与文本对齐分别给 CLIP 代理和 140 条编辑指令的作者人评（每条 5 位评者、取多数票）；对 Plug-and-Play 的文本 CLIP 27.58 对 27.56，而人评二选偏好 76.43%，分开协议和底座，不推视频真实时序或普适优势；不取得媒体，不重报原单样例时间建模。 |
| #452 [Erasing Concepts v2](https://arxiv.org/html/2303.07345v2#A4.T1) / [v1](https://arxiv.org/html/2303.07345v1#S5.SS1) | **拟收普通风格评价的新证据。** v1 已有普通风格留存对照，v2 附录 D.1 新列预期改变与旁侧改变的 LPIPS，某行 0.37 对 0.21，只表示知觉距离、旁侧差异非零，不证明去除可靠或其他素材无损。本次不取具体素材、受限领域、方法扩展或操作。 |
| #481 [FateZero v2](https://arxiv.org/html/2303.09535v2) / [v1](https://arxiv.org/html/2303.09535v1) | **拟排。** 有序 55 段、35 行、13 图注同，保原首次归属，不以更版再报。 |

## 每日机构取源

- OpenAI [Research 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&matchType=exact&from=20230319160000&to=20230320155959&output=json&filter=statuscode%3A200) 200 空，[实际最近首页](https://web.archive.org/web/20230321152022id_/https://openai.com/research) 200 但已在右界之后；[官方 RSS](https://openai.com/news/rss.xml)的 1,492 条按本窗 pubDate 实际为零，不代历史目录。Anthropic [Research CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20230319160000&to=20230320155959&output=json&filter=statuscode%3A200)空、[实际最邻](https://web.archive.org/web/20230320182750id_/https://www.anthropic.com/research) 200 但 18:27:50Z 已越界；只以可定日的同期原目录或具名首源重开。
- Google [Atom](https://blog.research.google/feeds/posts/default?published-min=2023-03-19T16%3A00%3A00Z&published-max=2023-03-20T16%3A00%3A00Z&max-results=50) total=0、无 next；Pubs 与旧 DeepMind 精确 CDX 200 空。后邻 [Pubs 原壳](https://web.archive.org/web/20230321082017id_/https://research.google/pubs/)虽 200，但[确名载荷回放](https://web.archive.org/web/20230321082017id_/https://research.google/static/data/publications-d2c4a1fce8462d682129c13a076a59d7897e448e3945fc53298aadd6fb63e2be.json)最终跳 03-22 06:28:50Z，两者均越右界，不用载荷确认本窗条目；旧 DeepMind 最近为 [03-15 02:23:11Z](https://web.archive.org/web/20230315022311id_/https://www.deepmind.com/blog)，亦在窗外。恢复需同期 Pubs 载荷、DeepMind 带日目录或确日具名原件。
- Meta [有界 Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-19T16%3A00%3A00&before=2023-03-20T15%3A59%3A59&per_page=100&_fields=link,date_gmt,title)实空，新旧 FAIR Research CDX 窗内均空；[FAIR 实际最近首页](https://web.archive.org/web/20230319134849id_/https://ai.facebook.com/research/)是早于左界 2 小时以上的 03-19 13:48:49Z。Newsroom 和早页不能证明当期 FAIR 全量。
- DeepSeek www 的 CDX 空、Availability [旧根域](https://web.archive.org/web/20230201222427id_/http://deepseek.com/)实取 JS/cookie 中间页。智谱 Research CDX 空、最近 Availability 2026-06-28；具名 ChatGLM-6B 前期版本只作身份去重，不能代同期技术清单。Seed 四类接口年回填均 200、total=0、无 next，只限现行可见结果；不代表其他语言、地区或历史全量。
- ERNIE Blog CDX 空、近邻 2025-06-30；[原仓按本窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-03-19T16%3A00%3A00Z&until=2023-03-20T15%3A59%3A59Z&per_page=100) 200 空数组，只限所问提交分支，不代正式稿。MiniMax [英文](https://archive.org/wayback/available?url=www.minimax.io%2Fblog&timestamp=20230320080000)、[中文](https://archive.org/wayback/available?url=www.minimaxi.com%2Fblog&timestamp=20230320080000)、[Agent](https://archive.org/wayback/available?url=agent.minimax.io%2Fdocs%2Ftechblog&timestamp=20230320080000)仅见 2026 年近邻。以上只以同期目录、作者第一方确日技术原文或可归属的原仓公告定点重开。
