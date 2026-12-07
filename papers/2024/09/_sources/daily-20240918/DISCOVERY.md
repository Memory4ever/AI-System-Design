# 2024-09-18 Daily 的来源与筛选

窗口是北京时间 2024-09-17。对应 UTC 为 2024-09-16 16:00 至 09-17 16:00 前。 [日报正本](../../18/README.md)

## 公告与主题筛选

[CDX 查询 09-16～17](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20240916&to=20240917&output=json&filter=statuscode:200) 后实际读取邻接捕获。内页而非归档抓取时间决定这是哪个官方公布批次。

| 原榜 | 读取值 |
| --- | --- |
| [00:12:47Z](https://web.archive.org/web/20240917001247id_/https://arxiv.org/list/cs/new) 到 [02:47:21Z](https://web.archive.org/web/20240917024721id_/https://arxiv.org/list/cs/new) | 这 14 份仍是 Monday 09-16，314 New、70 Cross、227 Replacement。未经前日日报判定的事件不迁入本日。 |
| [03:07:02Z](https://web.archive.org/web/20240917030702id_/https://arxiv.org/list/cs/new) 与 [09:17:01Z](https://web.archive.org/web/20240917091701id_/https://arxiv.org/list/cs/new) | Tuesday, 17 September，689 New、103 Cross、471 Replacement，3,642,831 bytes，SHA-256 `6fca85fc0607f63daa2dffd741bc03fc90756a17e8cd8675b0c66a6e79f81d09`，字节相同。 |
| [13:01:20Z](https://web.archive.org/web/20240917130120id_/https://arxiv.org/list/cs/new) | 同日 1,263 个位置／身份与日期，#394 的作者字段表示有 1 处变化，不改变本日候选。 |
| [cs.SD 10:27:17Z](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2) | Tuesday New #2 是 Seed-Music，定点补证，不把 Sound 分类加入全量审查。 |

扫描主题按 cs.CL/LG/DC/AI、CV/RO、AR/PL/OS/PF、IR/MA。先在目标榜标题和摘要栏目使用模型/训练/推理、缓存/索引、GPU/稀疏/并行、视觉/语音、机器人策略、检索/Agent、稳健评价词族提出线索，再用相邻标题和具名项目补充。初步的相关分类与标题搜索有 223 New、18 Cross 和 161 Replacement 线索，没有逐项深读原榜全部 1,263 条。在本日原榜位置记录具名候选，检查全文新意、重要修订及局部反证。涉及混元或既有同身份停止不展开；风险紧密关联且偏实施攻击、违禁实验或领域应用者只保已在榜的身份及排除。

[DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-16T16%3A00%3A00Z%20TO%202024-09-17T15%3A59%3A59.999Z%5D) 以 arxiv.content 所有学科首 10 条定位实际 day range，元数据 1,486 个；作为日期回查器，原榜已覆盖本日主要 CS 切片，未将 1,486 个宽命中另建审阅。按 [当时 arXiv 公告及 ID 发号文档](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)区分提交、公告、注册。日期级机构字段保持原精度。

## 机构和公开工件的边界

- OpenAI Research 和 index、新闻 RSS、开发者 changelog 已查当期线索；o1 是此前公开模型，现代 RSS 与开发文档不支持历史 09-17 全日研究覆盖。Anthropic 最邻目标 09-17T15:00Z 请求落 **09-16 14:45:51Z**，后邻请求落 **09-19 18:19:05Z**，现 API 日志 09-10→10-03。日目录缺口只由目标日正文或对应目录重开。
- Google DeepMind Publications p4 在 09-07→09-19 的区间命中无新变更。Google Research 2024 论文与 Blog 年筛缺按项公开字段。Vertex AI 原日志目标周为 09-03→09-18 的 Model Garden 组织策略，未前填。Meta Blog p10/p11 界定 08-29→09-18；工程 9 月档最近的是 09-10/09-04，FAIR 目标日 archive closest 实到 2026-10。报告仍需要源相应的原公开日档。
- Qwen2-VL 72B 的 08-29 作者公告只给 API。HF 全尺寸上传 09-17T09:31:42Z，AWQ 和 GPTQ-Int4 11:26:45Z、GPTQ-Int8 13:21:09Z；这些是历史提交时间。官方 README 表明 09-19 开放，[固定版许可](https://huggingface.co/Qwen/Qwen2-VL-72B-Instruct/blob/bcf37c49b163d155b57f9a85fb62cad442b27021/LICENSE)同记 09-19，尚无更早公开访问证明。[streaming PR #214](https://api.github.com/repos/QwenLM/Qwen3-VL/pulls/214) 09-18T02:26:16Z 开、11:17:23Z 合；09-17T15:18:02Z authored 单独保留。这两条交其真实日报日，量化 checkpoint 的后续 corrigenda 不前填。
- DeepSeek 官网、API 记录及 V2.5 HF 工件史查 09-05 最近状态及目标日期；未发现目标日独立变化。Kimi 中英平台、changelog、GitHub 在主题切片中查到早期搜索意图而无足够精确平台发布时间。对同一工具身份要以带日原始更新/API 工件重开。混元全源和已停止的同一验证身份继续保持停止。
- Z.ai 当日范围用 GLM-4/CogVideo UTC 提交查询与 commit→pull 映射，实际 GLM 单、Cog 两精确 hunk。GLM #563 只有兼容字段，真正合入在 10 月。Cog db309f32 和 66369a90 均属 [#295](https://api.github.com/repos/zai-org/CogVideo/pulls/295)，公开 09-18T06:47:03Z，合入 09-18T16:06:31Z。相应是北京 09-18 和 09-19，提交日不证提前可见。66369 真的引入加载并 fuse LoRA 的 CLI 路径，按公开 PR 角色交接。I2V 权重仓库旧 authored 和正式公布分开。Research 日目录未恢复，closest 到 2026-06。
- Seed 官方论文 API 以 publish_year=2024、count=20、article_type=1 的 page_token 0/20/40/60 读到 19/18/10/0，显示 52；article_type=2 读首 2 条、其后空，显示 31。Seed-Music 的目录 09-13 日期不替代提交或首次公告。同一 [DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2409.09214) 的 v1 submitted 09-13T22:06:18Z、registered 09-17T03:02:51Z，目标 cs.SD 原榜直接确认 09-17。英文 demo 专题日期 09-18，规模、质量和配方不能由听例推出。
- 百度 ERNIE 博客历史最近回放 2025-06-30，结合 PaddlePaddle releases 仍没有 2024 窗口的可用逐日条目。Xiaomi MiMo 的官方资料起于 2025，记不适用。MiniMax 中英第 8～10 页与 Blog/Agent 仅现代公开选择，目标 day closest 是 2025-05-14，早期 Video-01 的 08-31 角色由官方已知公告界定，无本窗可定位实质变化。
- Mistral 因已有的 Pixtral 题名和此日具名变化定点，只读 [技术文](https://mistral.ai/news/pixtral-12b/) 与 [服务公告](https://mistral.ai/news/september-24-release/)，机器日期为 02:00Z 和 03:00Z。09-11 BJT 的 [mistral-common 1.4.0](https://pypi.org/pypi/mistral-common/1.4.0/json) 已定档行/图边界及上限，09-17 只新增技术披露、作者评价与服务。Mistral Small 24.09 本日公开 22B 自部署与 API，HF 的 17:10～17:11Z 上传另一 Transformers 包装系北京翌日。文档历史单条当前 404，服务原公告已独立定角色。
- NVIDIA NVLM 作者页 HTML 有 **2024-09-17T00:00:00-07:00**，最近可获以前 archive 实在 10-02，09-17→10-01 CDX 无 200 记录。现在网页可用于项目预告日期和身份；该网页曾有哪几幅表仍不能回填。arXiv v1 提交 09-17T17:59:06Z，纽约时间 13:59:06，在 14:00 截止前。最早公告 09-18T00:00Z 和 findable DOI 登记 09-18T02:10:04Z 同属北京时间 09-18 的技术稿公开边界。[NVLM-D-72B 提交史](https://huggingface.co/api/models/nvidia/NVLM-D-72B/commits/main)首次精确的 checkpoints/tokenizers 是 09-30T22:20:32Z，训练代码链更晚，不能由页标题日期覆盖。
- Jina 与 SFR-RAG 本窗技术正文均有 exact arXiv New，作者页及仓库按具名证据定点。Jina 工件的准备、许可及公告不同时间，[精确 v1](https://arxiv.org/html/2409.10173v1)用于本窗方法和向量输出，后续 README 修复不代入。SFR-RAG 的 [作者发布](https://www.salesforce.com/blog/sfr-rag/) JSON-LD 为 09-17T17:32:00Z，与 v1 同族但属于下个北京时间窗口。报告以实验所需的论文为证。现 HF API 的鉴权响应不证明权重发布时间。

[Hugging Face SQL Console](https://huggingface.co/blog/sql-console) 有 09-17 的发布标签及近午夜模板时间戳。正式原文合入博客仓库的 [提交 106f1dc](https://github.com/huggingface/blog/commit/106f1dc943bc91d0e32baa2f375e8626f8eefe00) 为 09-17T16:09:25Z，越过北京时间日界。09-17 目标窗未见有证的早期主站正文，留次日核浏览器 DuckDB WASM 对 Parquet 读取及导出。

## 已知范围与代表排除

| 身份 | 判断 |
| --- | --- |
| #2 ChatSUMO、#67 ProcessTBench、#142 Event argument extraction | 特定交通仿真、流程语言或事件抽取任务；有领域实现，当前没有成立的通用推理运行、计划验证或检索服务差额。 |
| #3 Acceptable Use Policies | 归纳服务许可的研究，可作为目录背景；无当前可核运行门控或模型实现差额。 |
| #8 HyPA-RAG | 领域检索用混合 RAG 与动态参数，完整题摘和对照没有分离法规数据、检索组合与权重差额。本窗通用机制保 SFR-RAG 的已知证据不足对照。 |
| #51 PrimeDepth、#420 GRIN | 深度任务本身有创新的 diffusion 特征或条件量尺，但对作者单目数据与深度估计下游的收益不足支持另纳独立通用生成/世界状态结论。 |
| #113 Visuo-Tactile | 对特定触觉参考类及测试材料开放词汇，验证对固定观察与类别；不足以判新的通用状态接口。 |
| #132 ManiDext | 本文只评价人手与物体的动作合成，在已观察对象轨迹上生成合理运动；无闭环策略的实际状态/失败证据。 |
| #218 攻击自动化、#382/#384 生物范围外 | 原榜身份隔离。未取操作正文或前往所链接工件。 |
| #405 GPU-centric communication landscape | 原 §§2–4 Tables 1–2 区分数据平面与发起控制的位置，有参考价值。回顾已有 API、机制和安排，不给新的操作实测或修正既有交通路径，未按分类重计。 |
| #496 激活方向的安全应用 | 只检查题摘及防御性统计。范数保留不认证答复可靠或实际执行安全，原有限判分不足以扩写激活控制或出界应用。 |
| #642 多智能体合作实验 | 闭集策略游戏内选择性信息有行为变化，摘要与原表只支持测量人口，未给工具权限、真实工作流纠错或可移植协作机制。 |
| R847 Rail-only v5 | v4 已有去 spine 的拓扑、HFU 分析和高速域条件；v5 Fig.6 明确每条 rail full-bisection，非整个集群全互连。没有超出既有范围的硬件或新对照。不重做网络架构评分。 |
| R896 Boundary Attention v3 | exact v2→v3，几何边界注意已有，新增 Fig.7–8 表示插值与迭代步骤的定性展示。试验仍针对低层局部边界、噪声和角/交界，不给基础模型表示或后继生成能力的独立验证。 |
| R945 StateFlow v5 | v4 已有状态图和一般实验。v5 的 SQL/Bash 不用于拟保主张，只有 ALFWorld Appendix A Table 10 的开源模型有限新对照进入候选。 |
| R1010 One-Shot Safety Alignment v2 | 核相邻版本防御性安全/帮助权衡裁判与 Figures 2–6，主要措辞和安排序保留，不采用内容中示例或攻击方法。 |
| R1101 Large Language Monkeys v2 | 分别取得 v1/v2 PDF。§§2–4 的样本预算、可验证正确和失败测试边界已有，v2 可定位主文本差异是引文、表述与附件整理。未见新增改变预算选择的主要证据。 |
| R1072 Learning to Refuse v2 | 两版最终可读 exact HTML，v2 Table 3 是新增配比证据。v1/v2 Table 2 的既有测量未重计，无实际训练数据移除或开放人群评价授权。 |
| R1168 POINTS v2 | v1→v2 的同 v1 表、双视觉塔和模型汤已在前版。Table 5 符号与措辞不足以判新预算或跨域模型。 |
| R1178 MMEvol v2 | v1 已写 3 轮、163K seed 与约 447K；v2 扩写不同演化路径可组合的表释，同受测人数/质量和主要现成 Table 2–5，不 re-score。 |
| R1180 ClarQ-LLM v2 | exact HTML 主要变动发表声明和版本标题，主体量尺未变。 |
| R1196 InterACT v2 | 最终取到 exact v1/v2 HTML，提取正文 diff 只改变版本号及授权文本。v1 已在 09-14 日报处理，当前关闭算法/评价的重复事件。 |
| R920/R938/R1021/R1126 | 代表性攻击或安全修订仅用原榜身份确认范围，跳过可操作内容。不从摘要推效果。 |

已完成本窗落入范围的具名替换。两次 PDF 取件不完整的 Boundary Attention、InterACT 和 Learning to Refuse 已由随后完成的精确版本 HTML 排除或窄入，未使用拼接 PDF。原榜官方撤回者只保身份与实际理由。
