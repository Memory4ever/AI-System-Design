# 2024-08-22 Daily：发现停点

窗口仅北京时间 2024-08-21。前半保留恢复停点及实际查询；冻结候选与证据见[日报](../../22/README.md)，独立验收只在日报落款。

- [cs.LG 官方当日原榜](https://web.archive.org/web/20240821072401id_/https://www.arxiv.org/list/cs.LG/new)实为 Wednesday 08-21，72/48/84；[CS recent](https://web.archive.org/web/20240821072542id_/https://www.arxiv.org/list/cs/recent)正文只显示该日 455 条里的前 25。完整 CS 与未见分类的修订仍缺，恢复归档细目见[当前月记录](../ARXIV_ARCHIVE_RECOVERY.md)。本地分榜 `/private/tmp/asd-julaug24.Wfv7wY/20240821-LG.alt.html` 供定点题摘读取，不能拿 LG 覆盖去填其他分类。
- 两个 [DataCite 登记 API](https://api.datacite.org/dois) 请求均 HTTP 200，`client-id=arxiv.content`、`page[size]=100`、UTC `registered:[2024-08-20T16:00:00.000Z TO 2024-08-21T15:59:59.999Z]`，再各加 `AND (subjects.subject:(分类 OR …) AND (titles.title:(题名词 OR …) OR descriptions.description:(摘要词 OR …)))`。核心四类使用清单里对应全英文分类名，题名词 `"language model" OR transformer OR "foundation model" OR "mixture of experts" OR LLM OR "speculative decoding" OR "KV cache"`，摘要词 `"LLM inference" OR "distributed training" OR "model serving" OR "KV cache" OR "language model evaluation"`；其余八类的题名词 `"vision-language model" OR "world model" OR "language model" OR transformer OR LLM OR "diffusion transformer" OR "video generation"`，摘要词 `"language model inference" OR "distributed training" OR "foundation model" OR "LLM agents" OR "GPU kernel" OR "retrieval-augmented generation"`。返回 23 和 15 条、均在唯一末页，重叠 DOI 10527、10808、11051，共 35 个原始登记身份。临时原回包同目录 `20240821-DC0.json` 和 `20240821-DC1.json`，不是候选或全类覆盖。
- 重点题摘线索：MagicDec `2408.11049` 的长前缀高 batch 下 KV 读压力、短 draft 状态与高并发 spec-decode；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.11049) `arxiv.content / findable`，v1 Submitted `2024-08-20T17:57:31Z`（纽约夏令时截止前），registered `2024-08-21T02:07:32Z`；官方发号规则/排程给最早 `2024-08-21T00:00:00Z`，两界同属北京 08-21，不将其写为全球首发或实际精确时刻。后续 v2/v3 日期不可代 v1，且后续是否实质修订须对应日期独立确认。
- 其他具名线索（只按各自实质贡献决定，不自动保留）：10284 AdapMoE gates/专家驻留，10681 HMoE 异构 expert activation，10631/10473 已剪条件的 sparse rebuild 反侧，10746 端云微调激活与状态，10764 reward head 解耦执行，10443 联邦 ASR 真实工作量与保留边界，10635/10455 用可验环境更新规则和搜索状态（只看安全可分离的良性评价）、10270 alignment evaluator 分责，10613 按任务来调 dense retrieval 风险，10771 可检索语音表示。对纯应用、通用改名、小-领域和无独立对照明确关闭。攻击载荷、AI4Science、混元与不可分割、指定暂停 OpenReview 及替代路径不检索或采用。只针对猜测的新稿去核精确题摘，不打开已撤回版本。
- 本窗原始公告排序与提交/登记不互换。未恢复分类的精确修订不得用 DataCite 当前版本 `Updated` 推断；检查 LG Replacement 的实质变化，其余只做定点可能遗漏的原始恢复。例 10631、10635、10764、10681 在回包的 v1 早于截止，仍须与精确正文独立核身份和早期发布。

## 当窗恢复与筛选执行

- 独立复核以 `20240820160000–20240821155959 UTC`、`statuscode:200` 定点查 [其余 11 个主题分类的 /new CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.CL%2Fnew&from=20240820160000&to=20240821155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json)（链接为样例），各返回空数组。这是抓档缺口，不是论文零命中；六个仅由目录回包定位的已采用身份另复算联合日期包络。

检查批次：`2026-12-03T05:12:33+08:00` 起。cs.LG 以本地原榜正文定位三段页末，CS recent 定点回放重读标题 `Wed, 21 Aug 2024 (showing first 25 of 455 entries)`，未发现有效的后 430 条分页。既有月档的 CDX `cs/recent*`、`cs/new*`/`pastweek`/RSS 失败记录只用来说明存档缺口；不把第三方登记当未见分类的修订公告。表中登记时间的上界如未带毫秒，以原字段精度使用。入口以 12 类中模型/训练/推理/检索/多模态系统为主题；原榜只做标题或主题正文补检，并非 `204+25+35` 项候选队列。

| v1 身份（`2408.`） | 公告权益与原始字段（UTC，均为 2024） | 处置 |
| --- | --- | --- |
| 11049 | 注册方 `arxiv.content/findable`；Submitted 08-20 17:57:31，registered 08-21 02:07:32；包络 `[08-21 00:00:00, 08-21 02:07:32]` 同 BJT 日 | MagicDec v1，v2 提交非窗口内公开 |
| 10613、10635、10764、10455、11051 | 两组回包定位后逐篇核精确 arXiv v1；复算最早皆 08-21 00:00:00；注册上界依次 01:57:10、01:57:41、02:00:45、01:53:19、02:07:35 | tDRO、Strategist、Otter、IDEA、FLAME；不沿用更新后的题摘为 v1 |
| 10631、10681、10746、10284、10473、10771、10818、11048、10270 | `cs.LG` 的 New/Cross 直接公告；可见登记不替代直接公告 | Barber、HMoE、PAC、AdapMoE、SDS、SSL-TTS、Randomized Transformers、RP1M、SEAL |
| 10443 | [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.10443)，`arxiv.content/findable`；v1 Submitted 08-19 22:44:10，registered 08-21 01:53:02.000；纽约截止后下次 08-21 00:00:00 | Federated ASR v1；区别系统 footprint、目标 WER 和隐私声明 |

`scripts/arxiv_publication_date.py` 将登记回包的精确 JSON:API resource 与 arXiv v1 ID 配对复算。前述几个联合包络保留 `arxiv.content` 的 [登记语义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 和 [官方公告规则](https://info.arxiv.org/help/availability.html)；日期不是全球首发，后续 `Updated` 仅作提示。对 `10527/10808/11051` 跨两组命中各只筛一次。

### 代表性关闭与修订信号

| 身份 | 实际题摘或定点核心；处置 |
| --- | --- |
| 2408.10808 / 10435 | Telecom 挑战的 ColBERT 加分数融合只在定域 QA；topic embeddings 仍是分类主题入向量的小样本专题比较，没有改变 retrieval API 或跨域选择。 |
| 2408.10527 / 10541 / 10581 | 标题分别是固定边检测、分割挑战、手部重建，并非通用多模态表示、生成或控制机制。 |
| 2408.10453 / 10903 | Kubrick 的 Director/Programmer/Reviewer 套现有 VLM+渲染流程，未隔离可迁移的运行时/协作机制；角色扮演 profile 对齐是任务数据与监督重组，未建立通用对齐/上下文契约，且不能用其他日期提交推断修订。 |
| 2408.10467 / 11000 | EBM prior 加常规 short-run Langevin 的 PolyMNIST 组合有玩具对照，但不提出新推断接口、到达精确后验证明或基础模型运行边界；卫星预训练保留为专域不入选。 |
| 2408.10474 / 10839 / 10642 | LeCov 内部覆盖更多是测试优先级 proxy，标签相似并非功能因果；数学榜的模型、提示与预算不形成可归因的新机制，约束 token 的结果也不证明普遍提示不敏感；Minor SFT 的当前核心展示限定局部 loss/任务，不把低偏移量当保持旧能力。 |
| 2408.10277 / 10266 / 10210 / 10330 | 10277 的作者稿定点查模型机制，提出中间长度变换的形式论证，未与当时语言模型正常扩窗建立可比结果；后三项各为既有规划/蒸馏/音频综述，无本日新的长期可采用结论。 |
| 2408.11021 / 11006 | 前者只看可分离的安全评测摘要；文本模拟中的自评安全率不是可独立验证的外部权限或安全边界，混合场景不展开。后者标题指向操作攻击，排除，不用载荷或复现。 |
| 2408.10700 / 10269 / 10483 / 10822 | 图/交通/时序专域机制，题摘未改变本项目主线的通用训练、状态或执行判断。科学、医疗及用户暂缓家族仅按范围处理，不读展开材料、不转其他章节。 |
| 2407.20557 v2 | [官方记录](https://arxiv.org/abs/2407.20557) v1/v2 标记撤回、版权原因；仅检查状态，不取撤回正文，不给评分。 |
| 2408.08808 v3 / 2408.09632 v2 / 2312.07910 v3 | LG Replacement 具名比较 exact HTML：LLM-as-judge 的标题/正文、MoDeGPT 方法和关键质量/计算表未支持该次新机制；PromptBench 的结论/引用改版而库与核心表不构成新版本能力。 |
| 2408.04380 v2 / 2405.06161 v3 / 2403.06906 v3 | 机器人生成及协作 MARL 综述、人工多专家调度的精确前后核心；比较正文架构与原对照，无本日新通用机制。第三项虽改写算法排版/附录，核心测量表未变。 |
| 2408.08493 v2 / 2402.03629 v3 / 2305.14405 v4 | Unlearning v2 的 FIUn 选择/衰减段改写后未改变关键表或支持新的安全结论；Private Inference v3 真正增加 Theorem 4.4 的参数距离/激活限制，但仍是既有 vision 对照且没有新 LLM 或密码协议结论；NeuralMatrix v4 扩展 FPGA 图和组织，基本近似/拟合机制与 BERT/CNN 对照已在 v3，非新的 LLM 加速结果。 |
| 2306.07215 v3 / 2404.06209 v2 / 2406.13629 v2 | 三份原榜修订确有新辨识力：含噪量化训练、开放模型的数据污染反证、RAG 的小范围迁移和评委口径。原机制不再计为今天的新稿，精确结论见报告。 |

### 机构与实际触发补检

- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)日切片以及 [Anthropic 官方 News](https://www.anthropic.com/news?subjects=alignment)中 8/14 prompt caching 与 8/27 Artifacts 之间的记录作相邻锚定，后者叠加 Research 的主题检索，不以当前 Research 首页覆盖历史。[Meta 论文页 13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)纳入该月锚点，FAIR 搜索和新闻未见目标日新机制。[Qwen RSS](https://qwenlm.github.io/blog/index.xml)、[DeepSeek 产品更新](https://api-docs.deepseek.com/updates/)与 [Kimi 平台 changelog](https://platform.kimi.com/blog/posts/changelog)读窗前后，日期相邻不等于断言无其他渠道。中英文机构定点检索仅用于已知主题与日窗。MiniMax 现站/Tech blog 不补足 2024 原日档案。
- [Seed 纸源原始 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=20&order_desc=true)按 `article_type=1/2`、`publish_year=2024`、`count=20`、时间降序读取，locale `US/CN`。英文纸源第二页覆盖 Oct–May（18 个可见对象），第三页截止；当月未见相符。英文博客 0 页 2 个可见对象（Oct/Dec）、20 页到末；中文纸源各分页及中文博客部分有 `total/has_more` 而无可见对象，不能用空 locale 推断该月无内容。现存论文/博客未支持独立窗内机制。
- Google Research 8/21 索引有两个原文。Speculative RAG 原文所链 [2407.08223v1](https://arxiv.org/abs/2407.08223v1)稿及原论文中的 drafter/verifier 和四项评估先行，博客未给新 artifact；TTS 文章正文/配图为独立公开的原始技术说明，与关联项目页及后来 9 月 v1 相区分。文章日期级标签直接使用，不推测发布时间。
- [Phi-3.5-vision](https://huggingface.co/microsoft/Phi-3.5-vision-instruct/commits/main)初稿工件写入 8/19 UTC；[公开 PR #1](https://huggingface.co/microsoft/Phi-3.5-vision-instruct/discussions/1)创建于 `2024-08-20T19:01:30Z`，映射注册补丁 [PR #4](https://huggingface.co/microsoft/Phi-3.5-vision-instruct/discussions/4) 创建 `2024-08-20T23:29:33Z`、[合并](https://huggingface.co/microsoft/Phi-3.5-vision-instruct/commit/ee47981071d28a0f08c1ab22c0337d5d22184dab) `23:35:35Z`。这里只是资源名称/类注册兼容修复，不赋予新结构或真实性能，另有同窗 README baseline 数值纠正但材料非本文证据。mini/MoE 的初始写入同样早于窗内公开可见信号；[Azure 8/22](https://azure.microsoft.com/en-us/blog/boost-your-ai-with-azures-new-phi-model-streamlined-rag-and-custom-generative-ai-models/)是独立服务公告。没有以平台上传替代首次公开的下界。
- [Minitron 公开讨论 API](https://huggingface.co/api/models/nvidia/Mistral-NeMo-Minitron-8B-Base/discussions/1)核外部贡献者 `reach-vb` 及创建 `15:51:54Z`（不是 16:00:37Z merge），结合初次权重/config 提交限定该 repo artefact 的可证日期。另核 [NVIDIA Research 8/21 元数据与下载](https://research.nvidia.com/publication/2024-08_llm-pruning-and-distillation-practice-minitron-approach)、同期卡的 `43079b0e` 引用、作者 PDF 首页 `2024-8-21` 与 Fig. 4/7/T1，确认公开的是技术正文而非预告；`2408.11796v1` 的后到 arXiv 不另计。当日链接不证明后续文件字节永不改动。October 更新、后续另行论坛公告不反推该窗。会议、runtime 和协议如无当日具名事件不扩扫固定每周列表。

剩余缺口及具体重开条件以日报 §5 为准，不再建立第二份审阅账本。
