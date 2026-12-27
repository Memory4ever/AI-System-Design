# 2023-03-10 Daily：本窗原件、联合定日与首批准入

作者记录，非独立复核。唯一北京时间窗 2023-03-09（UTC `2023-03-08T16:00:00Z` 至 `2023-03-09T16:00:00Z`，不含右端）。不使用 Catchup。

## 原榜与主题范围

- [全 CS 精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230309&to=20230309&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal)为空，大小写/路径变体、原公告 feed 及 `cs.AI/CL/CV/DC/LG` 当日入口暂无有效快照。两条最近的实际页面：[20230308172420](https://web.archive.org/web/20230308172420id_/https://arxiv.org/list/cs/new)原头是 `announced Wed, 8 Mar 23`，[20230310165826](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)原头是 `announced Fri, 10 Mar 23`；扩大 CDX 到两侧时，03-10 当天首个全 CS 捕获即 16:58:26 UTC，没取得下一公告之前的跨 UTC 捕获。不得借相邻原榜、捕获时刻或页面近期日期补当天 New/Cross/Replace。归档必要缺口是 03-09 原公告或各分类同期分栏，尤其无法用 DataCite 定位 Replace；取得原头/原分栏或具名同窗替换事件后定点重开。
- [DataCite 登记窗查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-08T16%3A00%3A00Z+TO+2023-03-09T15%3A59%3A59.999Z%5D&page%5Bsize%5D=650&page%5Bnumber%5D=1) 返回 650+10 个，共 660 个不同 DOI，读到第 2 页末；是 all-arXiv 注册原件，不是已评分数/完整原公告，按语言模型、表示与生成、检索/评价、训练/端侧资源等限定主题查看。同外部范围筛去明确不相关和受限题名，不请求正文或交接其内容。本地原字段保留 `/tmp/asd-20230310-dc-1.json`、`-2.json` 及各 `-abs-*.html`。
- 按[官方公告和发号规则](https://info.arxiv.org/help/availability.html)及[历史说明](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，3 月 8 日仍是 EST；周二 14:00 至周三 14:00 ET 的 v1 最早能在周三 20:00 EST，即 03-09 09:00 BJT 公告。下列精确官方 v1 页核同一 ID 唯一 v1，原提交落该段；精确 DOI 登记方 `arxiv.content`、状态 `findable`，各 `registered` 转 BJT 仍为 03-09，区间不跨日。该推断只给 arXiv 公告日期，不把登记时刻当实际公告，不凭它否定其它更早公开原文或认作修订证据。

## 具名 v1 的联合日期及准入

表位用精确 v1。`UTC` 两列分别是官方 v1 提交和 `registered`，同年 2023。表内保留发现时的机制假设和反侧；[非作者独立准入](ADMISSION_COORDINATOR.md)已实核 14 个联合日期与 Meta 发布，正式评分、原件证据与 Books 处置在[日报 §3/4](../../10/README.md#3-候选与判断)，不以发现表代替正文。

| 精确项 | v1 提交 / DOI 登记 UTC | 拟核增量及边界 |
| --- | --- | --- |
| [Topic Structure](https://arxiv.org/abs/2303.04245v1) | 03-07 21:42:17 / 03-09 01:48:39 | MODEL-SELF-ATTENTION：分开 embedding 和 self-attention 的词主题共现证据，核合成 LDA、Wikipedia 与训练可达性假设，不等任意大模型的语义。 |
| [TRACT](https://arxiv.org/abs/2303.04248v1) | 03-07 21:46:15 / 03-09 01:48:43 | MULTIMODAL-GENERATIVE-PARADIGMS：把只做相邻二分时间蒸馏换为跨步传递闭包，核同架构、同调用数与训练/蒸馏费用。 |
| [HyT-NAS](https://arxiv.org/abs/2303.04440v1) | 03-08 08:42:03 / 03-09 01:53:23 | 端侧视觉选择：联合筛混合算子、训练和性能预测，核超体积/搜索评估数与设备端指标是否分别成立，不用参数量代实测延迟。 |
| [Magnushammer](https://arxiv.org/abs/2303.04488v1) | 03-08 10:22:00 / 03-09 01:54:32 | MODEL-EMBEDDING/AGENT-RAG：从符号前提筛手段改为学习排序，核 PISA 的候选、检查器身份与预算，只看一般形式库基准的取证分工，不迁往受限问题。 |
| [Prompt Log Analysis](https://arxiv.org/abs/2303.04587v1) | 03-08 13:59:41 / 03-09 01:56:56 | PLATFORM-EVALUATION-SYSTEM：用三个文本到图像系统的真实会话检查多轮修订是否被单轮 benchmark 隐藏，仅核统计与人群分母，不获取真实提示日志。 |
| [Centaur](https://arxiv.org/abs/2303.04636v1) | 03-08 14:56:11 / 03-09 01:58:08 | MULTIMODAL-REPRESENTATION：连续多通道缺失下先分去噪清理与融合选择，核有噪声/掉线和对照；仅普通 IMU 数据，不外推人员推断。 |
| [CCViT](https://arxiv.org/abs/2303.04664v1) | 03-08 15:34:57 / 03-09 01:58:49 | TRAIN-PRETRAINING：用聚类质心替代需训练的离散 tokenizer，同时保留像素重建监督；核同 backbone、训练量及像素/索引的分工。 |
| [Visual ChatGPT](https://arxiv.org/abs/2303.04671v1) | 03-08 15:50:02 / 03-09 01:59:01 | AGENT-TOOL-CALLING：普通图像编辑的中间图像身份与文本状态跨工具传递，核任务实例和系统边界，不当模型本身学会视觉或无约束工具执行；作者原仓重定向至 TaskMatrix，现存主线[首个提交](https://github.com/chenfei-wu/TaskMatrix/commit/5a565ddef6f1914bf4687a92310ab2d8c6672194)的提交者字段为 `2023-03-09T11:42:54+08:00`，晚于所核论文公告上界，不是更早正文，也不证明仓首次公开时刻或排除其它渠道。 |
| [EcoOptiGen](https://arxiv.org/abs/2303.04673v1) | 03-08 15:52:14 / 03-09 01:59:06 | PLATFORM-COST：按推理成本剪枝搜索回答数、温度与 token 限额，核搜索帐本与部署查询分开、同任务效用对照。 |
| [DiM](https://arxiv.org/abs/2303.04707v1) | 03-08 16:48:24 / 03-09 02:00:15 | TRAIN-DATA：以生成模型承载蒸馏集、在使用时改合成数量，核跨模型/比例与教师池训练、生成费用，不把复用当免费。 |
| [BLOOM-zh](https://arxiv.org/abs/2303.04715v1) | 03-08 16:53:19 / 03-09 02:00:30 | TRAIN-PRETRAINING：现成多语底模继续读繁体中文和英语，分别验新增语言与旧能力；[现有作者模型仓提交史](https://huggingface.co/api/models/ckip-joint/bloom-3b-zh/commits/main)初始 `2023-04-07T09:33:31Z` 晚于本窗，不把当前模型仓当 03-09 权重发布。 |
| [CPE-CLIP](https://arxiv.org/abs/2303.04751v1) | 03-08 17:34:15 / 03-09 02:01:28 | MULTIMODAL-REPRESENTATION：少样本持续分类跨语言与视觉 encoder 学提示及保持旧类的正则，核是否有同预算遗忘对照，不与模型通用记忆混同。 |
| [Multilevel Diffusion](https://arxiv.org/abs/2303.04772v1) | 03-08 18:10:10 / 03-09 02:01:59 | MULTIMODAL-GENERATIVE-PARADIGMS：无限维定义中的噪声协方差 trace-class 条件与 FNO 的分辨率部署分开；Math/图像部分可核，不展开材料领域应用。与早日函数扩散同题型非同一材料。 |
| [ODISE](https://arxiv.org/abs/2303.04803v1) | 03-08 18:58:26 / 03-09 02:02:53 | MULTIMODAL-REPRESENTATION：冻结生成视觉特征与冻结图文类别评分承担不同职责，核开放词表评价与 COCO→ADE20K 配置；v2 另有 03-09 01:37:25Z 提交，不能回填 v1。 |

## 防御性评估发布与排除

- [Meta CCv2 官方发布](https://about.fb.com/news/2023/03/more-inclusive-dataset-to-measure-fairness-in-ai/)的 `date_gmt=2023-03-09T14:30:14`、页面 `datePublished=2023-03-09T14:30:14+00:00` 成对约束北京 03-09。现页另有 03-14 修改字段；只把原具名评估数据集披露作为本窗事件。[Meta 研究题录](https://ai.meta.com/research/publications/the-casual-conversations-v2-dataset/)和[确版 v1](https://arxiv.org/abs/2303.04838v1)只作同家族身份；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2303.04838) `registered=2023-03-10T01:49:28.000Z` 与最早界跨 BJT 日期，不以组合约束定日；后经定点读回[实际 Fri 10 Mar 原榜 New #6](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new#item6)，当天公告归 03-11 报告，不把论文补作本窗证据。拟收评估协议：经参与者同意的多样人口与采集条件用于分群失配，不取人脸/媒体/身份素材或攻击用法，不授通用公平保证。Meta WP 同次另有 14:30:16Z 民权综述，不是另一研究家族。
- 局部应用抽样：[04361](https://arxiv.org/abs/2303.04361v1) 的视频摘要提示组合局限单一任务效果，题摘无可拆出的通用增量；[04634](https://arxiv.org/abs/2303.04634v1) 的场景图到布局再解码沿用既有中间结构，换 Transformer/VQ 与整体质量并不足以把训练稳定性归于单一新设计；[04710](https://arxiv.org/abs/2303.04710v1) 的 WSDM 竞赛网页排序组合不改基础模型检索/生成合同，v1 提交也早至 02-28，不能用 03-09 的登记日猜其公告。未扩扫普通搜索、领域应用或原始宽列表其余条目。
- 03-09 的同期 Replace 还没有直接记录，不能声称无重要修订。定点读邻日原件定位 [ODISE Replace #528](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new#item528)，其最近两个提交字段是 v2 03-09 01:37:25 UTC 与 v3 03-11 09:39:35 UTC：实际 03-10 公告替换是 v2，不归本日，不据日报中的 v1 段推它的重要程度。未作日级完成声明。

## 到期机构检查

- [OpenAI 当窗 Research 实页](https://web.archive.org/web/20230308222506id_/https://openai.com/research)可解压恢复旧索引，列 Whisper、FIM、InstructGPT 等既有条目，未取到目标日独立正文，不把索引当所有 Research 目录发布。Anthropic 与 FAIR 的旧研究入口精确 CDX 空。
- [Google 官方 Atom UTC 窗](https://blog.research.google/feeds/posts/default?published-min=2023-03-08T16%3A00%3A00Z&published-max=2023-03-09T16%3A00%3A00Z&max-results=50)有效 0，Pubs/DeepMind 同期精确入口 CDX 空；补全需同期日期目录或具名第一方正文。Meta 在以上 Newsroom 来源命中但仍不代 FAIR 全目录。
- DeepSeek、Z.ai、Seed、ERNIE、MiniMax 的具名同期原入口 CDX 缺失；只有同期技术目录或可核日期的第一方发布重开。Qwen、Moonshot、MiMo 公开线尚未进入窗口；详见报告来源表。Hunyuan 暂停，不访问。
