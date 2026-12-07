# 2024-05-02 BJT｜Daily 原始来源与筛选

## arXiv 原公告与停止点

北京 2024-05-02 自然日，对应 UTC [2024-05-01 16:00, 2024-05-02 16:00)。[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240501160000&to=20240502155959&output=json&filter=statuscode%3A200) 返回 108 条抓取时间与 13 个 digest。逐点打开 05-01 16:04:08Z、05-02 00:33:41Z（页内为 Wednesday 1 May）、01:03:49Z、02:27:55Z、04:04:02Z、14:35:03Z、15:45:34Z、15:48:44Z（页内均为 Thursday 2 May）。[04:04:02 原件](https://web.archive.org/web/20240502040402id_/https://arxiv.org/list/cs/new)与[15:48:44 原件](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new)均为 HTTP 200，1,078,135 字节，SHA256 89ce9a600828426259e015523890f1db2ab935ec380612d83c449e6648b9b5d2。原页写 “total of 542 entries: 1-542”，当前显示 2000 上限，New #1–299、Cross #300–334、Replacement #335–542，542 个唯一 ID。公告日期根据页内日期与角色。

先按 cs.CL/LG/DC/AI 及附属主题分类，这些登记分类可见 212 New / 20 Cross / 152 Replacement。主题用语言模型、基础模型、CoT、检索排序、长窗示范、置信校准、训练并行、GPU 运行、专家路由与适配、蒸馏、生成采样和多模态 codec 等同义词。补检 CV/RO 的生成、闭环控制与多模态、IR/MA 的检索与代理，以及 AR/PL/OS/PF 的内核、并行或测量。回看主题分类的标题补查新命名，聚焦标题和贡献近界的完整摘要、New/Cross/Replacement 身份与精确版本。分类计数是原始发现面，范围外宽列表未变成逐文证据任务。

[DataCite arxiv.content](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-05-01T16%3A00%3A00Z+TO+2024-05-02T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 精确 UTC 范围 page1 676 条，page2 为空。与 CS 同页身份交集为 334，用作身份、类别和登记上界。[OAI cs](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-05-02&until=2024-05-02&set=cs) 返回 312 个当前 metadata，无 resumptionToken，不用它补算 Replacement。细类 CDX 查到 stat.ML 05-01 17:28:13Z 原页明确 Wednesday，其他专题小类查询空。旧原榜有 # 编号，Replacement 用官方版本历史的提交序列和两精确原件定位，New 定点首版并检查可见撤回、纠错或具名早稿。

## 代表性排除和早稿交接

- N1 cURL/Hadoop 原问题是 WebHDFS API/客户端通用传输。N4 continuum scheduling、N23 SLURM 教程和 N132 ViT 量化综述均没有新增模型系统机制。N11 FFT task 缺大模型算子或并行语义。N54 历史语言标注等停在领域题摘。
- N79 Transformer primer 是已有概念归纳。N52 GUing 针对移动 GUI 设计素材搜索。N172 CofiPara 是讽刺识别应用。N242 越南语情感、N253 金融、N258 情绪、N269 教育反馈属于领域任务。
- N83 CodeGuard+ 只采用防守量尺、正确性和限制。N118 对抗 entailment、N174 恶意软件检测、N184 勒索检测不展开攻击、规避或运行；C304 microbiome 只识别题名，AI for Science/生物边界外。N76 分子推断、N208 超声具身、N209 医学检索、N201 行车行为预测各自暂缓或仅有领域指标。
- N193 2405.00433v1 原账明确指 2311.07625 近稿及同组 SNN 语言模型，原主张 activity + weight sparsity 并未给跨模型大系统对照。N197 [2405.00438v1](https://arxiv.org/html/2405.00438v1) 对照 [2401.06080v1 §3.2](https://arxiv.org/html/2401.06080v1#S3.SS2)，内步拟合原偏好、外步分辨漂移样本，早稿同有 pipeline、RM 验证与 HH/SHF 轮次结果，不用单稿重评。N238 ULLER §§2–4 是形式语法语义，没有现代模型学习或 runtime 决策证据。N254 in-database slicing 的 Tables1–3 对固定结构化表 DNN 筛选，不延伸至基础模型动态执行。N297 TexSliders 是纹理编辑的 CLIP latent 方案，原方法和 Table1 的局部编辑不改变基础模型生成接口。
- StoryDiffusion 同族三个角色：[05-01 作者项目](https://web.archive.org/web/20240501082459id_/https://storydiffusion.github.io/) 有图、视频和跨图注意力，原始图 2/3 为同日 09:06:16Z 与 12:03:48Z，已由相应日报作者另核到语义运动条件。Seed paper directory 的 publishDate=1714579200000 是 05-02 BJT 的目录字段，只记外链身份。05-02T23:09Z 较晚作者图文以及 [2405.01434v1](https://arxiv.org/abs/2405.01434v1) 的 05-02T16:25:16Z 提交均在窗外。后到原件只审新增对照。

## 版本对照

- R388 LISA v2→v3、R389 Retroformer v1→v2、R397 Response v1→v2、R480 PuzzleVQA v1→v2 各有局部实证差额，见 §4。R397 的合成字母表、间隔对照已在 v1，本次仅取 v2 同题人类参照和理解检查。Retroformer v3 在 05-05 UTC 后到。
- R353 Blurring Diffusion Models v2→v3 核频率域高斯、等价 DCT 公式和 Algorithm 1 索引以及 §4.1 的同角色解释，扩相关工作及闭式写法，扩散定义与关键生成表同族。R393 FLIQS v1→v2 共同有 one-shot per-layer 搜索、切换误差/温度图、Turing 及 BOPs 与时延，未将重排与删行作新实现。
- R395 GRASP v1→v2 均已有 prototype-to-diversity 回放、多主干对照、MobileViT/ImageNet-300 SIESTA 与持续文本。R415 Eureka v1→v2 §3 方法和 §4 机器人学习结果先有，v2 App D.4 扩计算资源与作者材料位置，不以代码附页的长度重评。
- R458 2402.06025 v3→v4 核章头和原实验同数字。R462 2402.10466 v1→v2 原 function-call 接口和主结果相同，增 end-to-end 评测惯例，详情自称后续版。R463 稳定性 v2→v3 修整 Fig3 说明。R496 Concept Depth v1→v2 增文字、variation/jump/convergence 命名和数据细节，原版已有层级 probe 及同一验证线。R514 MotionMaster、R515 AutoGluon-MM 的 v1→v2 为少量提交字段。R527 U-Net belief propagation v1→v2 引证和相关工作为主。R531 PoLL v1→v2 reviewer panel、成本与任务表不变，添相关工作或致谢。
- Cross 未把重复类目归新候选。C304、C308、C314、C319、C324、C327 是科学、医疗影像和 HVAC，停在范围判断。

- 替换组复核扩查中三项进入正本 §4。R407 CCA v4 提交 05-01T16:02:30Z、R432 AM-RADIO v5 提交 04-30T22:22:03Z、R481 关系逆序 v2 提交 05-01T16:25:58Z；实际均为 Thursday 05-02 Replacement。R407 保留新增 SSL-EY 相关和分类 probe 的差别；R432 固定 NAVI 深度、法线、多视图不同方向；R481 v1 逆向/实体保持先有，新增只审段内次序不变的随机分段及失败条件。

## 机构查找与停止

- [Meta Recipes #433](https://github.com/meta-llama/llama-cookbook/pull/433) created 2024-04-15T19:19:17Z，merged 2024-05-01T21:02:56Z（北京时间 05-02 05:02:56），merge SHA 0ab53c269ddf4c20d09705a12dfe39e92b687082。复查[合入 train_utils.py](https://github.com/meta-llama/llama-cookbook/blob/0ab53c269ddf4c20d09705a12dfe39e92b687082/src/llama_recipes/utils/train_utils.py)和同版 flop_utils/config 对前版。#455 04-22 开，05-01T22:44:41Z merge，是常规官方 RAG 教程。
- [Meta #482](https://github.com/meta-llama/llama-cookbook/pull/482) 经 [2024-05-02T04Z 原小时](https://data.gharchive.org/2024-05-02-4.json.gz) event 38009936175 public open、38010095245 同窗公开分支补丁恢复。04:07:49Z 对应 7ca0b665…，04:18:34Z 对应 4b93dc6080…。GitHub 原 PR 的 opened 04:07:47Z，晚至 05-06T21:21:27Z 才有主线事件 #event-12720670938（BJT 05-07）。[Patch](https://github.com/meta-llama/llama-cookbook/pull/482.patch) SHA 667ffb0789ef52acaf8da52b37d3c8e66305e9f29cc0090b46c5b0935c538f8c。早前 associated pulls API 限流记录只说明该查询停止，日内原事件是复核者取得的独立公开档案。
- [Meta #483](https://github.com/meta-llama/llama-cookbook/pull/483#issue-2275000033) 开立 05-02T09:09:11Z（本窗），原公开讨论限指定 Llama3 tokenizer load TypeError，精确 0e54f56… 替换调用类为 AutoTokenizer，来源、保存方法和模型权重不变。局部两行兼容修理关闭，不推出所有 tokenizer 或另记评分；主支 05-03T19:12:13Z 是 BJT 05-04 角色，交给 05-05 日报。
- [OpenAI SDK 1.25.1](https://pypi.org/project/openai/1.25.1/) UTC 05-02T15:52:51.584842Z 起分发，[v1.25.0→v1.25.1](https://github.com/openai/openai-python/compare/v1.25.0...v1.25.1) 的文件是版本、changelog、内部 mock Prism，运行 API 无入选差额。
- [ICLR 2024 DeepMind 技术汇总](https://deepmind.google/blog/google-deepmind-at-iclr-2024/) 只作实际活动附近的定位，不把会期或网页月份当论文首公开。已停止的 OpenReview 身份不请求，其余使用可读官方材料。
- Kimi 目标时期目录与 MiniMax 双语页所见之前的早历史缺原件。只在拿到相应官网带日期的技术发布或正式事件时定点恢复。Hunyuan 整源维持用户停止。

- Seed 2024 API 实际 47/自报 52 篇论文、2/自报 31 篇博客，末页为 0。只确认实见可读记录。Google Research 和 Z.ai 无目标历史目录时保留实际范围与日期缺口。

- N131 初筛先看到与 2306.00219 的重叠标注。独立复核对照两份 2023 版本后发现，2024 exact v1 的保存/停用/删除单层状态与作者用户试验是独立差额，改判重要修订。只按 05-02 New 公告确定当前事件日期，早稿的掩码与局部采样不重计。
