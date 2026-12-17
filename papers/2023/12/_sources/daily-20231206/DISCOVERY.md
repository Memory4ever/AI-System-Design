# 2023-12-06：来源恢复与首批准入校准

来源窗：2023-12-05 BJT。查询于 2026-12-09 22:08–22:10 +08:00。

## 查询停点

- 官方 [2023-12-19 规则与假日表](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：12-04 ET 周一不是延期日，通常于 20:00 EST（12-05 01:00 UTC／09:00 BJT）公告；审核允许更晚，不把名义批次当作单篇已经公开的证据。
- [arXiv cs.CL 2023-12 月表](https://arxiv.org/list/cs.CL/2023-12?skip=0&show=2000) 已连通；1006 条为整月目录，不是 12-05 公告数。
- 用 [DataCite DOI 列表](https://api.datacite.org/dois) 的 `query=doi:10.48550/arxiv.2312.<prefix>*`、`page[size]=1000` 第 1 页核验本窗附近的元数据。已取 00、01、02 前缀，分别返回 999/999、1000/1000、1000/1000；每个数是命名空间前缀记录数，不是日命中。按 registered 落在 BJT 日内找恢复线索，不用 registered 搜索条件；00/01/02 分别跨至 12-05 03:12:09Z、03:35:43Z、12-07 02:12:32Z。记录切片不是官方日公告替代，不排除迟登记。复算每篇再核精确 DOI 的 client/state/v1。未用 Catchup。
- 此轮发现限定 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 中的语言模型、预/后训练和压缩、长上下文、检索和 Agent、视觉语言/生成/VLA、编译/并行/服务。以这些主题及同义词定位候选，跨分类按 ID 去重；本轮没关闭宽目录全部条目。待补官方历史日榜及非 arXiv 来源，并继续标题补检。

## 首批：拟准入、待校准

精确 DOI 端点均返回登记客户 `arxiv.content` 与状态 `findable`。下表时间均 UTC；四篇按各自 v1 提交与官方日程得到同一最早界 12-05 01:00Z，最早界至 registered 的闭区间全在 12-05 BJT。两字段都不是实际公告时刻。当前首批只做题摘与日期，不算证据审阅完成。

| v1 官方题摘 | v1 submitted | DataCite registered | 约束 → 拟核验增量 → 可能改变的选择 |
| --- | --- | --- | --- |
| [TimeChat](https://arxiv.org/abs/2312.02051v1) | 12-04 17:09:52Z | [12-05 03:36:58.000Z](https://api.datacite.org/dois/10.48550/arXiv.2312.02051) | 视频帧编码与时间定位解耦会损失时刻信息 → 显式时间戳和窗口化 Q-Former → 核验时间定位收益来自编码还是数据/训练；MULTIMODAL-REPRESENTATION。 |
| [GIVT](https://arxiv.org/abs/2312.02116v1) | 12-04 18:48:02Z | [12-05 03:38:28.000Z](https://api.datacite.org/dois/10.48550/arXiv.2312.02116) | 视觉 AR 常用固定离散码本 → 连续 VAE latent 的线性输入和混合分布输出 → 是否应把自回归因子分解和离散词表当成独立设计选择；MULTIMODAL-GENERATIVE-PARADIGMS。 |
| [SARA-RT](https://arxiv.org/abs/2312.01990v1) | 12-04 16:08:47Z | [12-05 03:35:30.000Z](https://api.datacite.org/dois/10.48550/arXiv.2312.01990) | 上机器人有延迟压力而不想重新预训练 → 以 up-training 将已有策略切到线性 attention → 判定保留权重并重新适配执行机制的条件；MULTIMODAL-EMBODIED-VLA。 |
| [Competition-Level Problems](https://arxiv.org/abs/2312.02143v1) | 12-04 18:58:57Z | [12-05 03:39:05.000Z](https://api.datacite.org/dois/10.48550/arXiv.2312.02143) | 静态公开编程题可能高估泛化 → 同平台题按其发布日期和难度分层、前后观察到落差 → 时间切片是否应成为评估控制，不能仅凭跌幅证明污染；PLATFORM-EVALUATION-SYSTEM。 |
| [The Cost of Compression](https://arxiv.org/abs/2312.00960v1) | 12-01 22:27:12Z | [12-05 03:11:15.000Z](https://api.datacite.org/dois/10.48550/arXiv.2312.00960) | 一般任务指标不一定反映知识保留 → 同一比较框架分测参数知识与任务指标 → 量化/剪枝验收是否需要不同能力探针；INFER-TENSORRT-LLM。[ACL 版](https://aclanthology.org/2023.findings-emnlp.349/) 只标月份，会议日期不是正文公开日；继续核同版更早正文信号。 |

## 代表性排除与日期保留

- [2312.00804v1](https://arxiv.org/abs/2312.00804v1)：赌博论坛文本检测，方法为人工标签＋既有 BERT 微调，收益为领域分类效果，没有验证通用训练或部署判断；不为这项另开日期核验。
- [2312.01700v1](https://arxiv.org/abs/2312.01700v1)：范围内但仅归纳预训练/SFT 数据规模、质量与构成，首版题摘未给出改变选择的新机制或新的对照证据；不把综述或资料仓库当成新增贡献。
- [DeepCache 2312.00858v1](https://arxiv.org/abs/2312.00858v1)：跨扩散去噪步重用深层特征有实质设计增量，但 v1 为 12-01 17:01:06Z（周五 14:00 EST 截止前），最早 12-04 01:00Z；[登记](https://api.datacite.org/dois/10.48550/arXiv.2312.00858) 12-05 03:08:52.000Z，跨 BJT 两日。暂列拟入选日期保留，不计入确定当窗；尝试本时段官方日榜/原始邮件镜像或带可核时区的同稿作者首发。项目 README 的 12-06 SDXL 代码更新是另一事件，HF 收录只作线索。

## 日榜恢复（更新上述停点）

- [CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231205&to=20231205&output=json&filter=statuscode:200) 实得索引。[00:47:32Z](https://web.archive.org/web/20231205004732id_/https://arxiv.org/list/cs/new) 是前批 Mon 4 Dec；[05:03:47Z](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new)、[05:18:04Z](https://web.archive.org/web/20231205051804id_/https://arxiv.org/list/cs/new)、[10:07:54Z](https://web.archive.org/web/20231205100754id_/https://arxiv.org/list/cs/new) 均 HTTP 200，New/Cross/Replace 三栏为 Tue 5 Dec，实解析的编号、ID 与区段完全一致：583 新提交（#1–583）、79 交叉列出（#584–662）、408 替换（#663–1070），页尾 1–1070。三个区段覆盖发现入口，不代表全量题摘筛选；只对约定分类与主题继续语义判断。17:02Z 回放已晚于 BJT 当窗右界，不作当窗口直接证据。
- DeepCache 是当批 New #36，解除上面区间跨日的停点；本篇使用首版，后续版本或代码公告另判。Compression #67、SARA-RT #503、TimeChat #522、GIVT #552、Competition-Level Problems #570 均在同一 New 栏。[独立校准](CALIBRATION.md)确认六项可进入证据审阅、两项代表排除可保留。
- 时间交叉核：`2312.02143v2` 提交在 12-05 03:44:19Z，已在当批首版出现之后；提交日期不为 v2 定窗，不能直接代替 v1。ACL 的 Compression 会稿原页只到月，PDF 脚注是 12-06～10 会期，不能冒作准确正文发行时间。
- 替换代表样本：[#944 AutoRepo](https://arxiv.org/abs/2310.07944v2) 官方撤回，版本排除、不评分、不采用；[#849 VideoGLUE](https://arxiv.org/abs/2307.03166v2) 本次注释为错字与项目链接，不凭版本号重收；[#797 Tree of Thoughts](https://arxiv.org/abs/2305.10601v2) 明示 camera-ready，报告主任务和思路未从题摘显示新变更，后续仅定点补核可能改变预算/评估的版本差异，未将仓库链接当成新算法。

## 主题补检停点

对 12 类 CS 身份筛选后，应用模型架构/Attention/latent、LLM 预后训练与压缩、GPU 并行/编译/服务、视频/生成/VLA、检索/Agent、评估关键词与同义词浏览标题，包括榜内 DataCite 目录没捕获的 [ToFu #94](https://arxiv.org/abs/2312.01026v1)、[StyleAligned #562](https://arxiv.org/abs/2312.02133v1)。本轮已读题摘的显著设计增量线索另见下表；尚未遍历其版本和所有触发，不计入已校准六项。对明确应用题不扩扫医学、科学发现或传统视觉分类。

| New 项 | 为何不应当作普通范围命中 | 待关闭的准入边界 |
| --- | --- | --- |
| #15 [Non-Cross Diffusion](https://arxiv.org/abs/2312.00820v1)，#567 [DiffiT](https://arxiv.org/abs/2312.02139v1) | 前者把非交叉路径作为生成 ODE 的构造，后者让时间步改变注意力而不只调制残差块。 | 各自证据只承接生成机制，不互当重复；先独立校准。 |
| #42 [GEM](https://arxiv.org/abs/2312.00878v1)，#347 [SCLIP](https://arxiv.org/abs/2312.01597v1) | 冻结 VLM 的全局对齐可否经推理时自相似注意力改变局部定位；各自方案不应按「训练无关」合并为同家族。 | 区分最后层同类投影相似度与分组路径、相互先后及援引，不凭单个 mIoU 判准入。 |
| #94 [ToFu](https://arxiv.org/abs/2312.01026v1)，#501 [SparseFormers](https://arxiv.org/abs/2312.01987v1) | 一个以插值敏感性和范数改变 token 合并选择，一个测试借原 ViT 权重迁移到少 token 路径。 | 不能用少 token 代端到端，更不把预训产物继承等同不需适配。 |
| #98 [ELK Quirky LM](https://arxiv.org/abs/2312.01037v1)，#267 [Myopic methods](https://arxiv.org/abs/2312.01429v1) | 受控输出和更难样本上的 probe 问的是「内部可读 vs 对外行为」；Dyck 理论与构造问的是「局部注意力可辨识性」。 | 不因合成或小模型自动排除；作者先查早稿和适用假设，不推广到自然模型任意行为。 |
| #306 [SymNoise](https://arxiv.org/abs/2312.01523v1)，#323 [URIAL](https://arxiv.org/abs/2312.01552v1) | 前者提出嵌入扰动的对称变体及与 NEFTune 对照，后者分 token 比较对齐前后并试固定 ICL 样例替代一部分调优。 | NEFTune 比较核同超参/预算；URIAL 不能从风格对齐宣布免 SFT/RLHF 的全面能力。 |
| #130 [Planning as In-Painting](https://arxiv.org/abs/2312.01097v1)，#514 [AIME](https://arxiv.org/abs/2312.02019v1) | 分别以不完整状态共同预测路径与目标、以学得的本体动态从只观测演示推断动作。 | 查是否早有同核心会稿；区别闭环重规划和冻结世界模型下的新策略拟合。 |
| #277 [D-Bot](https://arxiv.org/abs/2312.01454v1)，#446 [EoT](https://arxiv.org/abs/2312.01823v1) | 诊断树根据工具证据缩小归因，多模型通信的拓扑、复核与消息费可形成证据，而不仅是模型调用。 | 前者保留只读诊断边界；后者同 [ACL 会稿](https://aclanthology.org/2023.emnlp-main.936/) 合并身份并定点补发行日期/比较预算。 |
| #396 [ReCaption/FGHE](https://arxiv.org/abs/2312.01701v1)，#460 [DepEdit](https://arxiv.org/abs/2312.01858v1)，#531 [Fakepedia](https://arxiv.org/abs/2312.02073v1) | 分别拆实体与细属性错觉、编辑的蕴涵与无关副作用、上下文和参数冲突；评价盲区并非换数据集指标。 | 不把探针、合成干预或因果中介强度外推到真实任意系统。 |
| #562 [StyleAligned](https://arxiv.org/abs/2312.02133v1)，#572 [Marigold](https://arxiv.org/abs/2312.02145v1)，#576 [Readout Guidance](https://arxiv.org/abs/2312.02150v1) | 分别比较跨样本 attention 控制、生成先验复用到稠密估计、以冻结扩散特征上的训练读头控制采样。 | 区分基础机制增量与单纯场景应用；校准作者项目页相同正文和时间。 |

其他需查的歧义 #12、#16、#25、#27、#30、#62、#88、#101、#107、#153、#178、#210、#232、#262、#285、#331、#335、#348、#370、#373、#401、#491、#510、#528；只保留可能影响主线的机制/条件，不要求每一弱标题逐纸深审。#9 比较给姓名推断性别的工具，属应用；#97 为试题生成提示，属应用；#592 为蛋白结合位点预测，暂缓的 AI for Science，不展开。涉及高信号纠错/安全的条目仍要留下独立边界与当窗处置，不将该行误写为无异常的覆盖证明。

## 机构/实际触发停点

- [DeepMind p8](https://deepmind.google/research/publications/page/8/) 逐日切片至 12-04：12-05 的 RoboCat、GPP 为有技术内容的索引线索，尚待首公开/同家族核验；[Google 12 月技术博客](https://research.google/blog/2023/12/) 近邻 EMNLP 活动页为 12-06。SARA 原始 arXiv 在本窗，同作者 [专题博客](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/) 为 2024-01-04，不重计。
- [Anthropic 新闻目次](https://www.anthropic.com/news?subjects=alignment) 夹窗的 Claude 2.1 发布为 11-21、长上下文提示为 12-06；需另核原始 Research 的非新闻材料。OpenAI 按机构域和窄日期检索只定位后续 [Weak-to-Strong](https://openai.com/index/weak-to-strong-generalization/) 及 [Agentic AI 治理](https://openai.com/index/practices-for-governing-agentic-ai-systems/) 12-14，仍需 Research/RSS 精确边界。Meta [历史博客列表](https://ai.meta.com/blog/?page=8) 与 Research 不是同一全集，本日技术切片未关闭。
- [Qwen 官方发布表](https://qwenlm.github.io/blog/qwen/) 的 1.8B/72B 日期为 11-30；12-05 首发不由该回顾页推零。DeepSeek [LLM](https://github.com/deepseek-ai/DeepSeek-LLM)／[Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 有官方同期产品线，当前 README 与新 API 更新页不是日级档案；还需查当窗口精确变更。Kimi [当前平台博客](https://platform.kimi.com/blog)不覆盖 2023 当窗，不能写未发布。智谱官方 [Research](https://www.zhipuai.cn/zh/research) 无可用抽取，本轮仅用 [ChatGLM3](https://github.com/zai-org/ChatGLM3) 当前说明定位，不算同期覆盖。
- [Seed 研究入口](https://seed.bytedance.com/en/research) 可访问但论文目录未正常抽出，模型目录已查至 2025，不代表 2023 没有来源；文心 [博客](https://ernie.baidu.com/blog/zh/) 现跳首页，ERNIE 主项目现代化，官方 2023 三季度材料只能说明 ERNIE 4.0 已于 10 月发布。MiniMax [现有英文研究页](https://www.minimax.io/blog) 未到 2023；MiMo 需核项目时间点。混元暂停，不访问。
- [ACL EMNLP 2023](https://aclanthology.org/events/emnlp-2023/) 仅定点触发 Compression 和 EoT 的会稿身份/月份；会议日期与未标日的 PDF 不能证明本窗分批发布，不把全会文献扩为待筛。已出现 NeurIPS camera-ready，需按实际项目论文定点核增量，未以会期归档。
