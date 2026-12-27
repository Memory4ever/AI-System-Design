# 2023-06-30 北京时间日窗检索与停点

## arXiv 公告与补检依据

- 2026-12-12 恢复 [arXiv 2023-06-30 的 CS 原始公告](https://web.archive.org/web/20230630010230/https://arxiv.org/list/cs/new)，[窗内快照原件](ARXIV_CS_NEW_20230630010230.html.gz)捕获于 06-30 01:02:30 UTC（北京 09:02:30）。页面抬头写明 06-28～06-29 收稿、06-30 公告。第一页上限是 2,000 项，实际 475/475 项，New 1–276、Cross-list 277–315、Replacement 316–475，末页没有后续链接。[同公告的后续快照](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/ARXIV_CS_NEW_20230630235847.html.gz)捕获于 06-30 23:58:47 UTC（北京 07-01），其全部序号与 arXiv ID 同窗内快照一致。列表只给 ID 时结合精确版本提交历史定位。OBELISC 的 [v1](https://arxiv.org/abs/2306.16527v1) 提交于 06-21，06-30 仍在 New #24。若只使用按提交时间起算的日期包络，该稿会横跨多个日期。
- 按合同只对 `cs.CL/cs.LG/cs.DC/cs.AI/cs.CV/cs.RO/cs.AR/cs.PL/cs.OS/cs.PF/cs.IR/cs.MA` 中的相关主题检索。按整个 Subjects 字段（含交叉类）限定，350 行落在 12 类范围。将其按模型与 LLM、图文与多模态生成、训练/推理系统、检索/Agent 及撤回/纠错信号匹配题名、公告题摘与注记，得到 74 New、4 Cross、14 Replacement 主题线索。举例，模型线索含 instruction tuning、in-context、foundation model、Transformer efficiency。系统含 GPU kernel/memory/collective、parallel training、runtime、quantization、structured sparsity、matrix multiplication。多模态含 vision-language、diffusion、image generation、world model、embodied、language-conditioned。Agent 含 retrieval-augmented、tool use 与 planning。检索后用非匹配标题补漏，例如 DNA-TEQ、KDEformer 和预训练多模态检索。命中数按行计算，再按家族及事件核重。没有把 475 个宽列表行编成逐篇审阅队列。
- 时点辅助使用 [官方 OAI-PMH arXivRaw 单日查询](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-06-30&until=2023-06-30&set=cs)，[原始返回](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/ARXIV_OAI_20230630.xml.gz)有 278 条、无 resumption token。记录保有版本的提交时间。OAI 是查询时的资源状态，更新日期筛选无法覆盖后来又有新变更的记录。当日公告的 New/Cross/Replace 优先于 OAI。
- [DataCite](https://api.datacite.org/dois)按 `prefix:10.48550 AND registered:[2023-06-29T16:00:00Z TO 2023-06-30T15:59:59Z]` 取首个且唯一一页，页大小 1,000，[原始返回](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/DATACITE_REGISTERED_20230630.json.gz)收 751/751。它是全学科 DOI 登记元数据。禁止把 created、registered、官网提交标签、Hugging Face Daily 收录称为实际公开日。DataCite 日期包络用于定点复算，当前题摘不能替代 v1 题摘。

## 首批范围与贡献筛选

| 事件身份 | 题摘或初稿指出的主要信息 | 当前处置 |
| --- | --- | --- |
| [2306.16527v1](https://arxiv.org/abs/2306.16527v1) | 将网页图文作为交错上下文保序，在同模型路线比较 pair 与 interleaved mix。 | 入选，Ch27。New #24。 |
| [2306.16601v1](https://arxiv.org/abs/2306.16601v1) | CPU 编码器推理的稀疏模式、数据布局和融合需要一同设计。 | 入选。New #54。 |
| [2306.16926v1](https://arxiv.org/abs/2306.16926v1) | 参数服务器的同步路径与后到路径可按梯度重要性拆开，算法需显式处理旧参数。 | 入选，Ch36。New #190。 |
| [2306.17107v1](https://arxiv.org/abs/2306.17107v1) | 匹配像素分辨率后，比较 OCR 监督及文字密集图像的指令数据。 | 入选，论文公告时间已核。New #259。 |
| [2306.16638v1](https://arxiv.org/abs/2306.16638v1) | xNot360 比较 GPT 对句对否定关系的零样本判断。 | 已关闭，保留复核样例，窄任务、当前证据未展示会改变通用评价设计的对照。 |
| [2306.16639v1](https://arxiv.org/abs/2306.16639v1) | 让 ChatGPT 完成教学游戏的小数题型和反馈生成。 | 已关闭，保留复核样例，任务专用素材及单版本误差画像。 |
| [2306.16654v1](https://arxiv.org/abs/2306.16654v1) | 以 MRI 重建为目标使用展开的扩散模型。 | 范围排除样例，Cross #287。 |
| [2306.16931v1](https://arxiv.org/abs/2306.16931v1) | MEDIQA 中将模型用于合成医患对话。 | 范围排除，New #193。 |
| [2306.16891v1](https://arxiv.org/abs/2306.16891v1) | 将成熟 Transformer 分类器用于社交媒体心理健康预测。 | 范围排除，New #174。 |
| [2306.17089v1](https://arxiv.org/abs/2306.17089v1) | 把 LLM 用于抽取概念与概念图，并讨论概念一致性。 | 题摘未给支持新训练机制或可核验评价的实证，已关闭，保留复核样例。 |
| [2306.17156v1](https://arxiv.org/abs/2306.17156v1) | 用五道基础编程题和特定平台的错误程序对比模型与人类导师。 | 已关闭，保留复核样例，窄教育任务与错误场景，需留意可迁移到模型评测的具体反例。 |

首批具名检索线索如下，实际处置见日报与末尾记录。模型与评估为 [Pareto Optimal Self-Supervision](https://arxiv.org/abs/2306.16564v1)、[CMATH](https://arxiv.org/abs/2306.16636v1)、[Conditional Generation Benchmark](https://arxiv.org/abs/2306.16793v1)。系统为 [DNA-TEQ](https://arxiv.org/abs/2306.16430v1)、[Independent Subnetwork Training](https://arxiv.org/abs/2306.16484v1)、[SRL](https://arxiv.org/abs/2306.16688v1)、[SimDIT](https://arxiv.org/abs/2306.16767v1)、[Sparse Model Soups](https://arxiv.org/abs/2306.16788v1)。多模态与 Agent 为 [多模态稠密检索](https://arxiv.org/abs/2306.16478v1)、[KITE](https://arxiv.org/abs/2306.16605v1)、[ZeroGen](https://arxiv.org/abs/2306.16649v1)、[Stop Pre-Training](https://arxiv.org/abs/2306.16774v1)、[CLIPAG](https://arxiv.org/abs/2306.16805v1)、[One-2-3-45](https://arxiv.org/abs/2306.16928v1)、[Michelangelo](https://arxiv.org/abs/2306.17115v1)、[Filtered-Guided Diffusion](https://arxiv.org/abs/2306.17141v1) 和 [Modular Vision MoE](https://arxiv.org/abs/2306.17165v1)。列表保存题摘判断入口。各后续版本的纠错与安全信号另行核对。

## Replace 逐项回读

- SWARM 公告 #379。当前历史仅 v1→v2，精确 v2 在 06-29 17:11:08 UTC 提交。v2 §4.2 Table 2 新增含共享层和 embeddings 的完整模型对照，原有两组四层跑分换算为每 6,250 个 512-token 序列的分钟/批。v2 §4.4 把 v1 §4.4 和 Appendix I 中的重平衡实验相关信息移入正文，v2 Appendix J 的项目成本已有 v1 Appendix K 同一表。本次采纳限定完整模型新增比较。
- KDEformer 公告 #388。v2 §4.4 Table 3 新增 5 个 LRA 小规模训练任务。Reformer 平均准确率 57.22、KDEformer 57.15、精确 Attention 56.45，但 Retrieval 子任务精确 81.07、KDEformer 73.52。Table 3(c) 比较的是单批 forward/backward，不能代替完整训练到质量的成本。
- Bring Your Own Data 公告 #456。直接比较 arXiv 源包 [v1](https://arxiv.org/src/2306.13651v1) 与 [v2](https://arxiv.org/src/2306.13651v2)，确认生效的 26 个引用图文件一一对应且 SHA-256 相同，3 个 display equations 去空白后一致。v2 §4.2 保留并细化 Cohere 基座反例，同时扩张跨指令数据来源的概括，§6.2 从 Dolly-v2 两种规模的相似观察扩大为效果似乎独立于基座规模。这两点没有新增图形证据。§7.1 将 5,000 条语序交换试验报告的中位数与均值才会对应的标准误明确分开。独立复核已核该三处解释与统计澄清，认作重要修订，处理见日报。
- Data Augmentation for Parameter Efficient Tuning 公告 #398。v2 §3 新加 LoRA、§5 Table 1 的 LoRA 评测和表示相似度分析；v1 只有 full fine-tuning / P-tuning v2 两条适配路线。独立复核确认新增 LoRA 评测，保留具体 COPA 反例及证据边界。
- ViP 公告 #445。比较 [v1](https://arxiv.org/src/2306.08842v1)、[v2](https://arxiv.org/src/2306.08842v2) 的 TeX 包，除 main.tex 外文件逐一相同，main.tex 只改链接颜色及新增代码 URL，DP budget、训练方法和报告取值未变。作者仓唯一提交 [d87fd2d](https://github.com/facebookresearch/ViP-MAE/tree/d87fd2de456a07f2c21d9017850448d1caffd3ce) 记录 06-27 16:36:07 PDT（北京 06-28），仓内确有 PRETRAIN.md、main_pretrain_vip.py 及 pretrain engine。现在可确认 v2 公告附代码入口，需同期仓可见事件或作者公告判断 artifact 首公开，不能用 commit 时间盖过原稿事件。

## 机构目录原始结果

- Seed 使用官方 `get_article_list_v2`，`publish_year=2023`、`count=10`、`order_desc=true`、`x-tt-locale: US`，论文 [token 0](SEED_PAPERS_2023_P0.json) 9 项、[token 10](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/SEED_PAPERS_2023_P10.json) 2 项，第二页终止，两页均返回 total=12。[单条分页](SEED_PAPERS_2023_SINGLE_ITEM_REPLAY.json.gz)按响应 next token 依次检查到 11 页。token 0 无实体且 next=1，token 1 至 11 各返回一条，11 后无下一页。博客 [token 0](SEED_BLOG_2023_P0.json) total=0 且无后页。空槽保留为覆盖缺口。
- Meta 的[推荐系统卡](https://ai.meta.com/blog/how-ai-powers-experiences-facebook-instagram-system-cards/)披露面向 Feed/Reels 等推荐模型的输入信号、行为说明和产品控制，[无连接推荐材料](https://ai.meta.com/blog/ai-unconnected-content-recommendations-facebook-instagram/)介绍推荐召回、列表/逐项排序与产品目标。由于两项主要是推荐应用，正文未给改变基础模型及相关系统设计的证据，按范围排除。页上原生日期均为 06-29，排除此两项无需补猜北京日期。
- 混元从 [Research 页的目录组件](https://cdn-front.hy.tencent.com/assets/js/index-XMkvx2fo.js)定位使用 `POST https://api.hunyuan.tencent.com/api/blog/publicList` 读取“全部”，body 为 `{"pageNum":1,"pageSize":100,"renderType":0}`，中英文分两次请求。[中文列表字段](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/HUNYUAN_PUBLIC_LIST_ZH.json.gz)实际 16/16，[英文列表字段](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/07/_sources/daily-20230701/HUNYUAN_PUBLIC_LIST_EN.json.gz)实际 14/14，元数据含 `displayPublishTime`，两份最早均为 2026-02-03。列表的开口时间晚于历史窗。
- 官方列表首查与逐源恢复点见[日报 §2](../../01/README.md#2-来源覆盖)。历史归属查证先取有日期的官方发布实体和确切原件，再处理材料贡献。找不到同期原件的目录按日报 §5 列暂存依据与重开条件。

## New 与 Cross 的主题筛选停点

原始公告题摘主题命中 74 条 New，其中 40 条入选、34 条按下表关闭。非主题命中的有界标题补检另入选 DNA-TEQ 和多模态稠密检索，共 42 个 v1 家族。Cross 的四条主题命中均在范围外。首次公开日期用本北京日的原始公告对应项目号，不用下表链接的提交日。

| 层别 | 公告行与家族 | 排除判断 |
| --- | --- | --- |
| 特定视觉/语言任务 | #9 [16482](https://arxiv.org/abs/2306.16482v1)、#26 [16529](https://arxiv.org/abs/2306.16529v1)、#61 [16623](https://arxiv.org/abs/2306.16623v1) | 手写数学识别的 DenseNet/GRU 组合、Iconclass 图像检索、SAM 地理影像评测分别解决专业任务。题摘无跨条件改变基础模型接口的证据。 |
| 特定视觉/语言任务 | #78 [16650](https://arxiv.org/abs/2306.16650v1)、#106 [16707](https://arxiv.org/abs/2306.16707v1)、#108 [16710](https://arxiv.org/abs/2306.16710v1)、#123 [16759](https://arxiv.org/abs/2306.16759v1) | 讽刺解释的多源图输入、文字识别的扩散预测、非母语儿童识别适配、光谱影像聚合围绕各自任务定义。作者证据未指向一个可通用的训练或 serving 决策。 |
| 特定视觉/语言任务 | #199 [16955](https://arxiv.org/abs/2306.16955v1)、#211 [16991](https://arxiv.org/abs/2306.16991v1)、#217 [17000](https://arxiv.org/abs/2306.17000v1)、#220 [17020](https://arxiv.org/abs/2306.17020v1)、#235 [17059](https://arxiv.org/abs/2306.17059v1)、#244 [17074](https://arxiv.org/abs/2306.17074v1) | 音乐层次分析、多模态 NER、自动驾驶轨迹跟踪、法律文书分类、古地图地名解析、2D 人体姿态分别以特定域指标为目标。通用生成或模型生命周期边界未验证。 |
| 评估/经验观察 | #12 [16501](https://arxiv.org/abs/2306.16501v1)、#69 [16638](https://arxiv.org/abs/2306.16638v1)、#70 [16639](https://arxiv.org/abs/2306.16639v1)、#119 [16740](https://arxiv.org/abs/2306.16740v1)、#273 [17156](https://arxiv.org/abs/2306.17156v1) | 人类多机器人监督时的中断、否定句对、小数教学游戏、社会机器人导航评价指南、五道编程题的导师比较尚未控制通用模型做同一选择时的主要替代解释。保留前两类零样本误差和教育样本的专用性。 |
| 综述、政策与观念 | #71 [16641](https://arxiv.org/abs/2306.16641v1)、#179 [16900](https://arxiv.org/abs/2306.16900v1)、#191 [16927](https://arxiv.org/abs/2306.16927v1)、#249 [17089](https://arxiv.org/abs/2306.17089v1) | 写作用 push/pull 比较的受试场景是 UX 和主观所有权，未给通用任务控制或验收接口。NLP 算力可得性问卷、自动驾驶综述及概念图展望提供研究背景，未给可采用的机制差额。 |
| 领域应用 | #120 [16741](https://arxiv.org/abs/2306.16741v1)、#174 [16891](https://arxiv.org/abs/2306.16891v1)、#189 [16925](https://arxiv.org/abs/2306.16925v1)、#193 [16931](https://arxiv.org/abs/2306.16931v1)、#194 [16934](https://arxiv.org/abs/2306.16934v1)、#263 [17116](https://arxiv.org/abs/2306.17116v1) | 内镜、社交媒体心理分类、医学图像分割、合成医疗对话、脑电源图像重建及病理表示的增量依赖领域数据和用途。本阶段的通用系统约束没有独立证据。 |
| 生成与检索系统边界 | #23 [16526](https://arxiv.org/abs/2306.16526v1)、#83 [16662](https://arxiv.org/abs/2306.16662v1)、#152 [16827](https://arxiv.org/abs/2306.16827v1)、#180 [16902](https://arxiv.org/abs/2306.16902v1)、#256 [17103](https://arxiv.org/abs/2306.17103v1)、#265 [17125](https://arxiv.org/abs/2306.17125v1) | 假评论攻击针对商品推荐而关闭，保留风险信号，无操作方法。游戏 level 生成未评估模型动作动力学。分解生成的图重建证据限网络统计。LLM 因果先验限指定因果发现基准，不能用作可信因果机制。歌词转录是 Whisper 候选加 GPT 选择纠正及素材集，未隔离通用路由的可用性。Ducho 聚合既有多模态特征供推荐。 |
| Cross 首次公告主题命中 | #287 [16654](https://arxiv.org/abs/2306.16654v1)、#292 [16705](https://arxiv.org/abs/2306.16705v1)、#296 [16819](https://arxiv.org/abs/2306.16819v1)、#305 [16951](https://arxiv.org/abs/2306.16951v1) | 分别为 MRI、量子化学、蛋白设计与代数拓扑计算，按当前项目的领域范围排除。 |

## Replace 与其他原始排除的终点

| 公告行 | 精确版本或信号 | 判断 |
| --- | --- | --- |
| #336 | [2205.05916v2](https://arxiv.org/abs/2205.05916v2) | 官方撤回，原因为不当引用，不评分、不进入候选及 Books。 |
| #337 | [2205.08790v2](https://arxiv.org/abs/2205.08790v2) | 官方合并/撤回，指向另一正式 ID [2306.15437v1](https://arxiv.org/abs/2306.15437v1)，后者为手机传感活动聚类，作为非同日研究线索，不在本窗另立候选。 |
| #341 | [2206.12617v3](https://arxiv.org/abs/2206.12617v3) | 官方列修复数据泄露后的文案纠正，本次 v2→v3 对照见日报。 |
| #387 | [2302.01616v3](https://arxiv.org/abs/2302.01616v3) | 官方更正 Table 1，翻转示例纹理方法耗时排序，见日报。 |
| #408 | [2304.06408v2](https://arxiv.org/src/2304.06408v2) | 与 v1 源码比较仅增致谢，正文、对照及评价未变。 |
| #411 | [2304.07396v2](https://arxiv.org/pdf/2304.07396v2) | 受试者入组预筛为临床专用，范围排除，无窗口内新基础模型机制。 |
| #416 | [2304.14177v2](https://arxiv.org/html/2304.14177v2) | 文字改写引言并修剪一个会议引用格式。窄 keyphrase 对照无新模型、评价表或反证。 |
| #431 | [2305.15964v3](https://arxiv.org/html/2305.15964v3) | v2→v3 扩写 CAD 专用领域检测、TF-IDF/KD-Tree 及医学评价介绍。临床用途及证据范围不足以建立通用 RAG 或系统变更。 |
| #434 | [2305.17341v3](https://arxiv.org/html/2305.17341v3) | 调整同态矩阵乘参数、空间对照与 PCA 章节。增量限密文 PCA 电路，未涉及项目当前的基础模型训练/推理需求。 |
| #445 | [2306.08842v2](https://arxiv.org/abs/2306.08842v2) | 精确源包除 URL/链接颜色外文件不变，v2 只确认披露代码入口。代码历史与 07-27 可查索引无法给出 06-30 artifact 首公开，见 §5。 |
| #459 | [2306.14122v2](https://arxiv.org/abs/2306.14122v2) | 官方提交史确认 06-29 提交的版本 withdrawn。更晚 v3 只作后续归属线索。 |
| #471 | [2306.15955v2](https://arxiv.org/html/2306.15955v2) | 相邻精确版的主要表、训练机制及消融相同，背景和实验设置措辞补写与编号改动。 |
| #472 | [2306.16077v2](https://arxiv.org/html/2306.16077v2) | 隐私段主要去重一处引文，省略同值 corollary 和正文 proof sketch，保留定理。实验段重述已有基线。当前事件无新增私有模型安全认证或基础模型负载。 |

对非关键词 Replace 的补检包含 KDEformer #388、Temporal Robustness #389 和检测限制 #400，均入选。额外差错、自报撤回和设计风险的判断按下列原件复核。已查的撤回版本 PDF 入口只返 HTML，撤回身份由官方带标记的版本史确认，与取不到正文不是同一事由。


| 其他公告行 | 信号 | 精确处置 |
| --- | --- | --- |
| #333 | [2204.04636v2](https://arxiv.org/html/2204.04636v2) | 检测模型的 v1、v2 HTML 正文规范化后逐行一致，原证据不重复处理。 |
| #357 | [2210.10012v2](https://arxiv.org/html/2210.10012v2) | 二元命题从 v1 判别边界说法细化至 v2 特定 δ 离散探针和输出接口，属于安全边界修订。读日报。 |
| #364 | [2211.01579v2](https://arxiv.org/html/2211.01579v2) | 对受测视觉分类器防御的较大模型、Surrogate 变量、再生网络组件和不同 wavelet 性能表已在 v1 Appendix I–VII，v2 主要升入正文。按现有视觉防御对照保留原归属。 |
| #370 | [2212.12538v2](https://arxiv.org/abs/2212.12538v2) | DPhil 论文自报勘误集中于组合式认知脑模型和统计博弈，按当前项目主题范围排除。 |
| #426 | [2305.09671v2](https://arxiv.org/html/2305.09671v2) | 标准比较仍在 v1 §5 的同受测 CIFAR、ImageNet 与冻结 CLIP 头设置，v2 改版及重述限制，不重算家族。仅核防御及测量边界。 |
| #451 | [2306.12088v3](https://arxiv.org/abs/2306.12088v3) | 作者标明实验设置错误，官方版本史 v2、v3 均 withdrawn，本次 v3 不进入候选或 Books。 |
| #460 | [2306.14275v2](https://arxiv.org/html/2306.14275v2) | 与 exact v1 对比仅增加基础设施资助致谢，无安全机制或评价更新。 |

## Google Research 与 Anthropic 原始日界

- [Google 当窗 Atom](GOOGLE_RESEARCH_ATOM_20230630.xml.gz)的 self 链接为官方 Blogger feed，published-min 为 06-29 16:00 UTC、published-max 为 06-30 16:00 UTC，max-results 为 50，返回两条，均落北京 06-30，无下一页。published 是 On-device Diffusion 06-29 12:10:00.004 PDT、Unlearning Challenge 06-29 14:08:00 PDT；On-device 的 07-18 updated 与首公开分开。两条与 [Google Research 06 月目录](https://research.google/blog/2023/06/)顶部一致。同月前序标题 06-27。原帖与起始包的具体处置见日报。
- Google Research 官方 Publications 页前端的分类键是 category，按 category=2023 加相关类别重查。NLP 8 页、Machine Intelligence 25、Machine Perception 9、Speech 2、IR 3、Distributed Systems 2、Hardware 1、Software Systems 2、Responsible AI 3、Robotics 1。[56 页目录字段](GOOGLE_PUBS_TOPIC_INDEX_2023.json.gz)含 758 条卡片、581 个 URL，最后各页分别为 3、11、9、13、3、5、7、5、3、9 张卡。年份筛选可能包含另一个年份的正式发表字段。未用目录的正式发表年、链接更新或聚合展示替代窗内原始事件。
- [Anthropic 旧索引](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)中 GlobalOpinionQA 的 publishedOn 原值为 2023-06-29T00:00:00-07:00（北京 06-29 15:00）。[arXiv v1 ID 的 DataCite 原件](https://api.datacite.org/dois/10.48550/arXiv.2306.16388)内 client.id=arxiv.content、state=findable、registered=2023-06-29T04:33:34.000Z（北京 06-29 12:33:34）。公告前不分配最终 ID 的规则支持其 arXiv 公告最晚也在本窗之前。两种入口的最大日期同为 06-29，此材料不在 07-01 日报重新列入。
