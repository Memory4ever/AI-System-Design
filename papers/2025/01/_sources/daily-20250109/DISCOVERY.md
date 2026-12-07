# 2025-01-09 Daily：发现与筛选停点

本次仅检查 2025-01-08 北京时间自然日，即 UTC `[2025-01-07T16:00:00Z, 2025-01-08T16:00:00Z)`。2026-12-02 09:56 +08:00 起独立重建。以下是实际输入与停止点，不以别日 Daily 或旧 Weekly 充当证据。

## arXiv

- [历史 catchup](https://arxiv.org/catchup/cs.CL/2025-01-08) 和同日其余 11 分类同型请求仅返回“过去 90 天”范围；[export Atom 提交区间探测](https://export.arxiv.org/api/query?search_query=cat%3Acs.CL%20AND%20submittedDate%3A%5B202501061900%20TO%20202501071900%5D&start=0&max_results=1)返回 403。未以两入口假作无命中。继续直接用官方分类目录、v1 题摘、同期公告/发号规则和原登记回答日期。
- [DataCite 注册时段查询，第 1 页](https://api.datacite.org/dois?query=registered%3A%5B2025-01-07T16%3A00%3A00Z%20TO%202025-01-08T15%3A59%3A59Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=1&client-id=arxiv.content&sort=registered)，同表达式依次取第 2～[第 8 页](https://api.datacite.org/dois?query=registered%3A%5B2025-01-07T16%3A00%3A00Z%20TO%202025-01-08T15%3A59%3A59Z%5D&page%5Bsize%5D=100&page%5Bnumber%5D=8&client-id=arxiv.content&sort=registered)，返回 776 个唯一 DOI，ID 最小 2501.03230，最大 2501.04005。保留为日期/身份索引；不是“当天 776 篇相关论文”，也不逐项筛选。用 subject 的 arXiv 分类先限 12 类，在题 / 摘索引按下列主题和同义表达发现，按 DOI 跨分类合并；命中只是线索，DataCite 题摘可能是最新版本。
- [OAI 2025-01-07 UTC](https://export.arxiv.org/oai2?verb=ListRecords&from=2025-01-07&until=2025-01-07&set=cs&metadataPrefix=arXiv) 655 条，[OAI 2025-01-08 UTC](https://export.arxiv.org/oai2?verb=ListRecords&from=2025-01-08&until=2025-01-08&set=cs&metadataPrefix=arXiv) 398 条，当前响应均无 resumptionToken。只作修订与非当前登记身份的辅助线索；OAI datestamp、arXiv 元数据 `Updated` 以及 DOI `created` 均不是实际首公开或新版发布时间。

主题限定（题摘命中后仍读官方精确版本，而非整类逐项队列）：

| 切片 | 分类入口 | 用作线索的表达及相关标题补检 |
| --- | --- | --- |
| 基础模型、训练和后训练 | cs.CL/LG/AI | language/foundation model、Transformer、LoRA、训练/选择数据、tokenization、chain-of-thought、reward/DPO/preference optimization、instruction tuning、MoE、long context |
| 推理、互连和运行时 | cs.CL/LG/DC/AR/PL/OS/PF | model inference / serving、KV cache / prefill / decode、量化、GPU kernel / memory / scheduling、TP/PP、通信 collective、distributed training、speculation/FlashAttention |
| 多模态、生成与行动 | cs.CV/RO/AI/LG | VLM、video factory / generative pipeline、video diffusion Transformer、visual / video tokenization、world model / action-conditioned、robot foundation、VLA / embodied、grounding |
| 评估、RAG 与 Agent | cs.CL/AI/IR/MA | RAG / retrieval augmentation、LLM judge、calibration、prompt optimization、memory、tool use / call / learning、Agent coordination、reasoning |

官方月目录仅浏览临近 ID 带 2501.03220–2501.04010 的相关标题，当前无独立该日分类公告；这不是把月目录当日期。主要调用为 `https://arxiv.org/list/cs.<分类>/2025-01?skip=0&show=250`。CL/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 共取 11 个该型响应；LG 同取，因 CV 和 LG 的第一页 250 条停止在 2501.02467／2501.02926，续用 CV/LG 的 show=500 取得目标 ID 带（末尾 2501.05436／2501.06505），为避免顺序假设另核 AI 的 show=500。AR/PL/OS/PF/MA 本响应完整（119/75/22/48/140）；月列表混有分类挪入及后续排序分组，非完整历史月归档证明。

月列表有界补检差集：BoostStep [2501.03226v1](https://arxiv.org/abs/2501.03226v1) 与 Automated Generation of Challenging Multiple-Choice Questions for Vision Language Model Evaluation [2501.03225v1](https://arxiv.org/abs/2501.03225v1) 不在本窗登记集；精确 [03226 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03226) 和 [03225 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03225) 核出最早 2025-01-07T01:00Z、上界分别 03:50:36Z 和 03:50:35Z，都是北京 1 月 7 日。OS/PF 的 03427 为通用跨架构指令仿真、DC 的 03649 为图上 Hall 定理、OS 的 03898 为主机取证工作流，无 LLM runtime/训练或能改变主线的贡献，不追日期。

### 首批日期原字段

[arXiv 官方 2025-01-06 时点有效公告及发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与 [DataCite registered 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)共同使用：下列四个唯一 v1 均在美东周一 14:00 至周二 14:00 提交带，最早允许公告为美东周二 20:00，即 2025-01-08 01:00:00Z / 北京 09:00。最终 arXiv ID 只在公告时分配；同一 DOI 的登记方 `arxiv.content`、出版社 arXiv、状态 `findable` 的 `registered` 值为上界。区间整个在北京 1 月 8 日，不将两界冒称实际公告时间。按对应精确题摘的 submission history 核身份、版本及目前可见警示。

| 家族、精确 v1 与 DOI | Submitted v1 (UTC) | Registered (UTC) | 判断与题头差异 |
| --- | --- | --- | --- |
| [AlphaPO -- Reward shape matters for LLM alignment](https://arxiv.org/abs/2501.03884v1)；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.03884) | 2025-01-07T15:46:42Z | 2025-01-08T02:53:16Z | 暂列。调整 reward 形状改变更新权重/似然位移，非只抄 leaderboard；v1 摘要没有 DOI 新版摘要所写的新 DPO 相对提升区间。 |
| [MTRAG](https://arxiv.org/abs/2501.03468v1)；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.03468) | 2025-01-07T01:52:56Z | 2025-01-08T02:42:55Z | 暂列。把回合、非独立查询、不可回答性和检索/生成分段误差变成可检查的验收条件，非 RAG 榜单扩容。 |
| [mFabric](https://arxiv.org/abs/2501.03905v1)；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.03905) | 2025-01-07T16:19:40Z | 2025-01-08T02:53:50Z | 暂列。动态 MoE 流量的局部性仅要求区域重构，改变静态过配与全局 OCS 的取舍；DOI 最新题头 MixNet，v1 写 mFabric。 |
| [Localizing AI](https://arxiv.org/abs/2501.03952v1)；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.03952) | 2025-01-07T17:24:17Z | 2025-01-08T02:55:01Z | 独立校准后纳入。翻译接近强基线不认证自由生成质量，且试点小、任务和语言不可合并。 |

### 第一批校准排除及待核

- [CFFormer](https://arxiv.org/abs/2501.03629v1)：以 CNN/Transformer 和空间/通道特征互补改善专门医学影像分割，因领域主张在暂缓边界外，不为了排除再追日期。
- [Optimizing Edge AI](https://arxiv.org/abs/2501.03265v1)：v1 是 data/model/system taxonomy 与既有实践的综述，完整摘要未给新对照或设计反证；Cognitive Edge Computing 是 DOI 后版题头。
- [Localizing AI](https://arxiv.org/abs/2501.03952v1)：原摘要除地域语言/尺寸精度排行榜外还有应认真处理的生成侧失败。独立校准核 §2–3/Table 1/4，从“仅榜单”改为有限跨任务诊断反证，见正文。Table 4 里的总语言错误不能改名“造词率”。

### 后续候选日期原字段

同上：逐个对照 v1 提交史与官方 `arxiv.content` / arXiv / `findable` 同 DOI，落在最早公告 2025-01-08T01:00:00Z 到各自行上界，同在北京时间 1 月 8 日。 `04003` 提交 18:59:55Z 仍在美东 14:00 前；`03332` 是前一美东工作日截止后 70 秒。精确 v1 摘要/正文与表只用于相应首发事件，不用各 DOI 最新标题、修订公告或媒体日期改写。

| arXiv 精确版本 | DOI 原记录 | Submitted v1 (UTC) | Registered (UTC) |
| --- | --- | --- | --- |
| [2501.03332v1](https://arxiv.org/abs/2501.03332v1) | [10.48550/arxiv.2501.03332](https://api.datacite.org/dois/10.48550/arxiv.2501.03332) | 2025-01-06T19:01:10Z | 2025-01-08T02:39:34Z |
| [2501.03469v1](https://arxiv.org/abs/2501.03469v1) | [10.48550/arxiv.2501.03469](https://api.datacite.org/dois/10.48550/arxiv.2501.03469) | 2025-01-07T02:10:52Z | 2025-01-08T02:42:56Z |
| [2501.03475v1](https://arxiv.org/abs/2501.03475v1) | [10.48550/arxiv.2501.03475](https://api.datacite.org/dois/10.48550/arxiv.2501.03475) | 2025-01-07T02:33:25Z | 2025-01-08T02:43:05Z |
| [2501.03486v1](https://arxiv.org/abs/2501.03486v1) | [10.48550/arxiv.2501.03486](https://api.datacite.org/dois/10.48550/arxiv.2501.03486) | 2025-01-07T03:14:39Z | 2025-01-08T02:43:21Z |
| [2501.03489v1](https://arxiv.org/abs/2501.03489v1) | [10.48550/arxiv.2501.03489](https://api.datacite.org/dois/10.48550/arxiv.2501.03489) | 2025-01-07T03:17:47Z | 2025-01-08T02:43:26Z |
| [2501.03508v1](https://arxiv.org/abs/2501.03508v1) | [10.48550/arxiv.2501.03508](https://api.datacite.org/dois/10.48550/arxiv.2501.03508) | 2025-01-07T03:51:10Z | 2025-01-08T02:43:55Z |
| [2501.03544v1](https://arxiv.org/abs/2501.03544v1) | [10.48550/arxiv.2501.03544](https://api.datacite.org/dois/10.48550/arxiv.2501.03544) | 2025-01-07T05:39:21Z | 2025-01-08T02:44:47Z |
| [2501.03575v1](https://arxiv.org/abs/2501.03575v1) | [10.48550/arxiv.2501.03575](https://api.datacite.org/dois/10.48550/arxiv.2501.03575) | 2025-01-07T06:55:50Z | 2025-01-08T02:45:32Z |
| [2501.03643v1](https://arxiv.org/abs/2501.03643v1) | [10.48550/arxiv.2501.03643](https://api.datacite.org/dois/10.48550/arxiv.2501.03643) | 2025-01-07T09:21:52Z | 2025-01-08T02:47:13Z |
| [2501.03675v1](https://arxiv.org/abs/2501.03675v1) | [10.48550/arxiv.2501.03675](https://api.datacite.org/dois/10.48550/arxiv.2501.03675) | 2025-01-07T10:21:21Z | 2025-01-08T02:48:01Z |
| [2501.03681v1](https://arxiv.org/abs/2501.03681v1) | [10.48550/arxiv.2501.03681](https://api.datacite.org/dois/10.48550/arxiv.2501.03681) | 2025-01-07T10:29:43Z | 2025-01-08T02:48:10Z |
| [2501.03729v1](https://arxiv.org/abs/2501.03729v1) | [10.48550/arxiv.2501.03729](https://api.datacite.org/dois/10.48550/arxiv.2501.03729) | 2025-01-07T12:17:25Z | 2025-01-08T02:49:20Z |
| [2501.03826v1](https://arxiv.org/abs/2501.03826v1) | [10.48550/arxiv.2501.03826](https://api.datacite.org/dois/10.48550/arxiv.2501.03826) | 2025-01-07T14:38:49Z | 2025-01-08T02:51:49Z |
| [2501.03841v1](https://arxiv.org/abs/2501.03841v1) | [10.48550/arxiv.2501.03841](https://api.datacite.org/dois/10.48550/arxiv.2501.03841) | 2025-01-07T14:50:33Z | 2025-01-08T02:52:12Z |
| [2501.03879v1](https://arxiv.org/abs/2501.03879v1) | [10.48550/arxiv.2501.03879](https://api.datacite.org/dois/10.48550/arxiv.2501.03879) | 2025-01-07T15:42:32Z | 2025-01-08T02:53:09Z |
| [2501.03931v1](https://arxiv.org/abs/2501.03931v1) | [10.48550/arxiv.2501.03931](https://api.datacite.org/dois/10.48550/arxiv.2501.03931) | 2025-01-07T16:48:31Z | 2025-01-08T02:54:29Z |
| [2501.03968v1](https://arxiv.org/abs/2501.03968v1) | [10.48550/arxiv.2501.03968](https://api.datacite.org/dois/10.48550/arxiv.2501.03968) | 2025-01-07T18:06:27Z | 2025-01-08T02:55:25Z |
| [2501.03991v1](https://arxiv.org/abs/2501.03991v1) | [10.48550/arxiv.2501.03991](https://api.datacite.org/dois/10.48550/arxiv.2501.03991) | 2025-01-07T18:48:42Z | 2025-01-08T02:56:00Z |
| [2501.03995v1](https://arxiv.org/abs/2501.03995v1) | [10.48550/arxiv.2501.03995](https://api.datacite.org/dois/10.48550/arxiv.2501.03995) | 2025-01-07T18:52:05Z | 2025-01-08T02:56:06Z |
| [2501.04001v1](https://arxiv.org/abs/2501.04001v1) | [10.48550/arxiv.2501.04001](https://api.datacite.org/dois/10.48550/arxiv.2501.04001) | 2025-01-07T18:58:54Z | 2025-01-08T02:56:16Z |
| [2501.04003v1](https://arxiv.org/abs/2501.04003v1) | [10.48550/arxiv.2501.04003](https://api.datacite.org/dois/10.48550/arxiv.2501.04003) | 2025-01-07T18:59:55Z | 2025-01-08T02:56:19Z |

CogVideoX 是同日仓库公告及精确代码，不适用上述 arXiv 推断。[官方 README News](https://github.com/zai-org/CogVideo#news) 写 2025/01/08；[finetune 目录时间范围](https://github.com/zai-org/CogVideo/commits/main/finetune/?since=2025-01-07&until=2025-01-10) 中对应的 [dtype 变更](https://github.com/zai-org/CogVideo/commit/10de04fc083f8f05ec5c2241a526f598d65c3827) 提交 01:38:13Z、[硬件文档](https://github.com/zai-org/CogVideo/commit/249fadfb768eb4c49f4f42dcad0b91d9beeadce7) 01:39:37Z、[短视频形状行为](https://github.com/zai-org/CogVideo/commit/07766001f666ab3dead32a71f2d1e4c7d8b13e06) 02:14:56Z，均北京 1/8。精确 UTC 的 git commit 时间只核版本身份；公开日使用作者公告。未拿后续 Jan9 条目回填本窗。

### OAI 旧家族定点抽取

用提交史定位 vN，逐对打开精确 vN/vN-1 的相关摘要和正文位置；不拿 OAI datestamp 直接判修订公告日。

| 身份 | vN / 旧版及实际差异 | 处置 |
| --- | --- | --- |
| 2309.04195 | [v2](https://arxiv.org/html/2309.04195v2) vs [v1 PDF](https://arxiv.org/pdf/2309.04195v1)：DropPath/小教师蒸馏及标准差早已存在；v2 IV-B Table IV 在 3-layer CNN→ResNet18、FRePo IPC=10 的设置加普通 DropPath/DropOut 与 MixUp/CutMix 对照，IV-D 另加 Hessian 最高特征值扫描。固定丢弃 0.5 在该表反而低于普通基线，新增了相邻替代方案的失败对照，不仅是出版标签 | 重要修订线索，待原件恢复；v2 2025-01-07T08:46:02Z Submitted，OAI Jan 8 UTC 是更新代理，原 DOI 只能约束 v1。目标 v2 的官方公告/当期公开正文未取得，隔离在日报 §5 |
| 2401.00546 AllSpark | [v3](https://arxiv.org/html/2401.00546v3) vs [v2](https://arxiv.org/html/2401.00546v2)：同一 modality-specific encoder→bridge→LLM→head，13 改 10 个地理时空模态，并新增地理 RGB/点云 few-shot 表 | 具体变化是应用人口与对应评测，不给通用跨模态桥接成立边界；不挪旧几何/地理任务为项目突破 |
| 2402.13516 ProSparse | [v7](https://arxiv.org/html/2402.13516v7) vs [v6](https://arxiv.org/html/2402.13516v6)：正文 Table 1/2 数据及限定不变，caption 位置变动 | 不作为新实质事件 |
| 2405.13226 Dataset Decomposition | [v2](https://arxiv.org/html/2405.13226v2) 相比 [v1](https://arxiv.org/html/2405.13226v1) 摘要从 3× 变 up to 6×，且修正跨文档 attention 的语境；[NeurIPS 2024 正式 PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/3f9bf45ea04c98ad7cb857f951f499e2-Paper-Conference.pdf#page=2) 已给同一 masked concat/chunk 语境与 6× 判据 | 对命题核去重，不把 arXiv 同结果的补档当作新证据 |
| 2407.15857 BoRA | [v2](https://arxiv.org/html/2407.15857v2) vs [v1](https://arxiv.org/html/2407.15857v1)：Table 1、附录 Table 2 不变，仅拼写/表注 | 不作为新实质事件 |
| 2407.21534 ControlMLLM | [v6](https://arxiv.org/html/2407.21534v6) vs [v5](https://arxiv.org/html/2407.21534v5)：v6 摘要新用 OOD generalization 字眼，§3、Fig.5、推理成本表文本比较一致；不把描述改字作新增对照 | 不作为新实质事件 |
| 2410.11805 NesTools | [v2](https://arxiv.org/html/2410.11805v2) vs [v1](https://arxiv.org/html/2410.11805v1)：§3 生成/人工修正机制与 §4.1 工具候选协议未变，Table 2–3 有细数变化，典型 GPT-4o selection F1 85.7 不变、相邻小项变 0.1 | 暂无改变嵌套依赖的诊断结论，不拿接受标签/更新日扩池 |
| 2412.19139 PlanLLM | [v2](https://arxiv.org/html/2412.19139v2) vs [v1](https://arxiv.org/html/2412.19139v1)：相同摘要、同一跨数据 Table 1–3 | 不作为新实质事件 |

## 机构目录与历史定位

仅记录窗口两侧能说明停止点的原始线索。官方域定向补检使用公开窗口邻日 (January 7–9, 2025 / 2025 年 1 月 7–9 日，含模型、训练、生成、后训练、Agent 主题)，未允许不能核日期的搜索摘要当证据。各项目详情见报告 §2，用户指定停查项未访问。

- OpenAI RSS 1434 条；直接解析所有 `pubDate`，按 UTC 窗选，无 1 月 8 日北京时条目；2024-12-27T00:00Z 和 2025-01-14T09:00Z 中间为空。仅声称这份官方发布时间线无命中。
- Qwen Blog page/4 底部 1 月 14 日，page/5 顶部 12 月 25 日；DeepSeek 官方文档侧栏 V3 12 月 26 日、APP 1 月 15 日、R1 1 月 20 日。小米官方披露 MiMo 路线 4 月，仓库原创建字段 2025-04-26T09:31:17Z。
- Meta 官方 [Publications 第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=most_recent)主列表相邻边界 2025-02-06、2025-01-04；9/11 页分别停在更晚/更早。另读 FAIR [冬季 release](https://ai.meta.com/blog/meta-fair-updates-agents-robustness-safety-architecture/)与 [2 月 7 日 release](https://ai.meta.com/blog/machine-intelligence-research-new-models)。原 `/research/publications/` 返回限制页，记录实际可用的官方发布索引。
- Seed 目录客户端公开 GET [论文升序过滤](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=50&page_token=0)（`x-tt-locale: US`）和[博客升序过滤](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&order_desc=false&count=50&page_token=0)；HTTP 200、`BaseResp.StatusCode=0`、`next_page_token=20`，实际首屏 19 英文目录论文、17 英文博客、17 中文博客。中文区域返回论文首屏空但 total=94，故不以空为否定证据，使用前端对论文类型发送的 US 列表。用 `ArticleMeta.PublishDate` 原 epoch 换算北京时间，论文首条 Diffusion Adversarial Post-Training 2025-01-13T16:00Z（北京 1/14）；博客 2025-01-05T16:00Z（北京 1/6）征稿后下一条 2025-01-19T16:00Z（北京 1/20）实时语音；在升序首屏越窗后停止。`UpdateTime` 不用于公开日。
- NVIDIA Cosmos arXiv v1 Submitted 2025-01-07T06:55:50Z，DataCite Registered 2025-01-08T02:45:32Z；但 [CES 发布正文](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-world-foundation-model-platform-to-accelerate-physical-ai-development)已在 1 月 6 日官方日历介绍模型系列与可下载模型。[NVIDIA Blog](https://blogs.nvidia.com/blog/cosmos-world-foundation-models/)原页面 2025-01-07T02:30:20Z 首发，现含 arXiv 链接，但该页面 2025-12-15T23:46:47Z 修改过，不能把现链接回贴到首次稿。[HF 模型卡](https://huggingface.co/nvidia/Cosmos-1.0-Diffusion-7B-Text2World)的 2025-01-07T04:52:52Z 是仓库创建而非报告发布日期。产品/模型与技术正文分事件；日期判定只对 arXiv 公告成立，未找到此前同一技术报告正文公开的直接证据。
- Moonshot 新增有效锚：[Kimi 官方发布页](https://www.kimi.com/blog/kimi-k1-5.html)原始目录中 Mooncake 2024-06-26、紧邻下一项 Kimi K1.5 2025-01-20；后者能回到官方 Git。结束项目主线源扫描，不把完整组织仓库成长记为当日 release。
- Anthropic 1 月主题版块从 [Alignment Science Blog](https://alignment.anthropic.com/) 到[研究方向建议](https://alignment.anthropic.com/2025/recommended-directions/)和[Reward Hacking](https://alignment.anthropic.com/2025/reward-hacking-ooc/)，原页 `data-published` 分别 Jan 10 与 Jan 21，不在窗内，未展开相关材料研究。Baidu 千帆[官方月志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2025年1月)截取从 Jan 23 到 Jan 2 的 18 行，Jan 9 行紧接 Jan 7 后，无 Jan 8。MiniMax 从可用目录/定向找原发布，S2V-01 的 schema `datePublished` 为 1/10、I2V-01-Live 1/12、Speech-01-HD 与 MiniMax-01 官方 1/15；只对季初可见技术主题切片作判断。

## 跨日日期记录

- 2501.03230 Video-of-Thought：原提交 2024-05-07T11:55:10Z，次年 DOI 2025-01-08T02:37:06Z；[ICML 2024 官方 PMLR 原件](https://proceedings.mlr.press/v235/fei24a.html)已公开同名同机制正文，不是本日首先公开。
- 其余 6 个拟入选线索各核了原 v1 页面与 DataCite，最早允许公告 2025-01-07T01:00Z，上界均在 2025-01-08T02:37–02:39Z，两界跨北京日。[历史公告](https://arxiv.org/catchup/cs.CL/2025-01-08)无法访问该历史段；[Wayback 对 cs.CL/pastweek 窄查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs.CL/pastweek&from=20250107&to=20250109&output=json) HTTP 200 空数组、主题 [1/8 外部汇集](https://wwd29.github.io/arxiv-daily/html/user_0/2025-01-08.html)即使命中也不标原官方公告时间，不能排除 1/7。月目录不带公告日，OAI datestamp/DOI Updated 不是公告字段。[AAAI 正式版](https://ojs.aaai.org/index.php/AAAI/article/view/34605)对 03272 属窗后出版，不采用。故下列材料保留身份、资格信号及精确缺口，不列候选；重开条件见日报。

| 具体家族和 v1 | 为何日期影响处置 | Submitted UTC | Registered UTC |
| --- | --- | --- | --- |
| [2501.03266 LLM Content Moderation and User Satisfaction](https://arxiv.org/abs/2501.03266v1) | 评价时用户拒答偏好与自动 judge 不同，不能由满意度代理安全合规；需要同日身份后才能作有限实证 | 2025-01-04T06:36:44Z | 2025-01-08T02:37:58Z |
| [2501.03271 DPO-Kernels](https://arxiv.org/abs/2501.03271v1) | 可核机制是核化偏好表示＋divergence/选择路线，不能由 broad SOTA 判断；v2 提交时已来不及同一批公告，不以新版补原窗 | 2025-01-05T00:08:52Z | 2025-01-08T02:38:05Z |
| [2501.03272 Backdoor Token Unlearning](https://arxiv.org/abs/2501.03272v1) | 防御线索是嵌入异常信号在 SFT 阶段的检测与消解；不使用攻击复现且不能把局部防御等于全面保障 | 2025-01-05T03:22:13Z | 2025-01-08T02:38:06Z |
| [2501.03273 Strategic Fusion](https://arxiv.org/abs/2501.03273v1) | 层剪枝选择的多信号融合是否稳于单一指标，有消融准入理由，不以压缩宣传替判断 | 2025-01-05T04:46:14Z | 2025-01-08T02:38:08Z |
| [2501.03276 ComMer](https://arxiv.org/abs/2501.03276v1) | 冻结 LLM 的文档压缩个性化，技能类与细节知识类收益不同，是输入预算权衡线索 | 2025-01-05T09:57:03Z | 2025-01-08T02:38:12Z |
| [2501.03289 Solution Path Pruning](https://arxiv.org/abs/2501.03289v1) | 同一正则化路径产出多个可执行稀疏率，替代每率重训；配对投影能否保正确契约尚待原时间 | 2025-01-06T06:34:52Z | 2025-01-08T02:38:31Z |

## 继续位置

1. 首批 PRE 及 27 家族的独立验收已合并，见日报 §6。Ch34/Ch36 写后复核通过；Entropy-Guided Attention/StatA 两项仅报告。不用 DOI 最新摘要替代精确 v1。
2. 仅在新原件后重开[外部跨日日期记录](#跨日日期记录)与 2309.04195v2 的日期；不能以当前无官方日表证明“不在窗”，也不得在新证据前将这批入表。
3. 已完成上一阶段记录的正文批，见日报 §3–4。独立抽检发现 03491 v1 §§2.2–3 已有证据位置与有/无上下文的实证，不宜仅看较短摘要而排除；按标准审阅纳入，不把引用的 QA 位置偏差作为同一实验。精确 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.03491) 的唯一 v1 Submitted 为 `2025-01-07T03:21:17Z`，`arxiv.content`/`findable` 登记是 `2025-01-08T02:43:29.000Z`；公告最早界 `2025-01-08T01:00:00Z`，同一北京时间自然日。03332 定点找到插入位置的重要对照，纳入；03289 通过贡献入口但日期保留，不回到类别全量队列。
4. OAI 旧版定点已逐对收束，见上表，仍保留 2309.04195v2 的具体日期缺口。
5. 非 arXiv 可执行原件已处理；Google Research 原论文目录、智谱历史归档范围及用户停查各项按日报 §2/§5 的明确条件定点恢复。未用这些外部留项支持无遗漏判断。
