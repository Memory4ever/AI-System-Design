# 2023-10-19 Daily 来源记录

本日检查北京时间 2023-10-18 `[00:00, 24:00)`，即 UTC `[2023-10-17 16:00, 2023-10-18 16:00)`。候选按公开事件，不据 v1 投递时间、发现日期或 DOI 单字段归档。只核 Daily 入口；不执行 Catchup，不扫描 Weekly，Tencent Hunyuan 暂停且未访问。

## arXiv 公告和检索边界

- 通过 Wayback availability 定位并实取[原站全 CS 公告快照 2023-10-19 00:02:38 UTC](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new)。网页区块标题明确为 `announced Wed, 18 Oct 23`，不是以 Wayback 抓取钟作为发表钟。New #1–347（347）、Cross #348–396（49）、Replacement #397–680（284）：680 为公告位置数，未按主题过滤或按家族去重。日常公告的小时定义参考[同期规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，这里只用它校验批次，不以公告规则替代逐篇原件。
- 分类回放是部分佐证。[cs.AI](https://web.archive.org/web/20231018163304id_/https://arxiv.org/list/cs.ai/recent) 与 [cs.CL](https://web.archive.org/web/20231018220902id_/https://arxiv.org/list/cs.CL/recent) 读到本日首页区块（cs.CL 仅首 25/82，不能把该分类宣称全页）；10-21 的 cs.AR、cs.PL、cs.MA、cs.IR 回放中，本日可见区段分别 #3–6、#4–8、#14–16、#14–18。同期 cs.OS、cs.PF 的 `recent` 从 10-20 跳到 10-17，不用于排除修订。取到的 cs.CV、cs.LG、cs.RO 后一日快照首屏未呈现本日；cs.DC 可用性查询未提供快照。不能以这些分类首屏反推全 CS 或非 CS 完整。
- DataCite 集合查 `doi:10.48550/arxiv.2310.* AND registered:[2023-10-17T16:00:00Z TO 2023-10-18T15:59:59Z]`，返回 `meta.total=804`，只用作发现与具名首版的登记时钟校验，未据此关闭任何分类或旧编号修订。直接从全 CS 原公告获取条目 # 和分区；同题具体首版另对 [arXiv API](https://export.arxiv.org/api/query) 具名查询的 `published`（投递）与固定全文。

| 家族 | 同期公告 | v1 投递 UTC | DataCite 登记 UTC | 采用事件 |
| --- | --- | --- | --- | --- |
| [BitNet](https://arxiv.org/html/2310.11453v1) | New #346 | 10-17 17:59:15 | 10-18 01:34:07 | 10-18 公告首版；[微软索引](https://www.microsoft.com/en-us/research/publication/bitnet-scaling-1-bit-transformers-for-large-language-models/)只标月份，不能改日 |
| [Self-Explanations](https://arxiv.org/html/2310.11207v1) | New #248 | 10-17 12:34:32 | 10-18 01:28:16 | 10-18 公告首版，不以投递日倒移报告 |
| [Theory of Mind](https://arxiv.org/html/2310.10701v1) | New #38 | 10-16 07:51:19 | 10-18 01:16:05 | 10-18 公告首版；[NeurIPS workshop 页面](https://openreview.net/forum?id=yO4cAfFjlp)不是该公告的发布证明 |
| [CoTFormer](https://arxiv.org/html/2310.10845v1) | New #88 | 10-16 21:37:34 | 10-18 01:19:25 | 原题 v1；不后填 2024 改题及自适应预算 |
| [KG-GPT](https://arxiv.org/html/2310.11220v1) | New #252 | 10-17 12:51:35 | 10-18 01:28:34 | 10-18 原站公告事件；当窗 repo 可见 README 编辑不作为先于公告的凭据 |

BLoad New #104、ClarifyGPT New #157 的 DOI 分别在 10-18 01:20:14、01:23:03 UTC；从公告与固定 v1 判断报告日，不把 DOI 当全球首公开证明。KG-GPT Git 历史在 08-31 已有初始提交、10-02 10:37–12:05 UTC 有实现；[GH Archive 10-02 10Z](https://data.gharchive.org/2023-10-02-10.json.gz)、[11Z](https://data.gharchive.org/2023-10-02-11.json.gz) 与 [12Z](https://data.gharchive.org/2023-10-02-12.json.gz) 均实取且未见 `jiho283/KG-GPT`，不是整个 10 月的否定证明。[10-18 04Z](https://data.gharchive.org/2023-10-18-4.json.gz)证实两次公开推送 `32644249582` / `32644276625`，首条 [d7a979f](https://github.com/jiho283/KG-GPT/commit/d7a979f8cc426dc4c1ba28a70ba71a4483b01dc9.patch)明确把项目代码释出与论文联系起来；不以前历史提交签公开状态，也不改该家族当窗可证的论文公告日。

### 已发现邻日归属、待作差分的项目

以下四项有更早公开的 ICLR 家族，不把 10-18 arXiv 首版称为全网首次，也不挪原日报：#27 `2310.10686` [Autonomous Tree-search](https://openreview.net/forum?id=rKPK2Rn6y8)、#100 `2310.10873` [IDEAL](https://openreview.net/forum?id=Spp2i1hKwV)、#111 `2310.10908` [EMoE](https://openreview.net/forum?id=nUBSQKeROV)、#292 `2310.11324` [Prompt Sensitivity](https://openreview.net/forum?id=RIu5lyNXjT)。原当批 `odate=1697213872796`，北京时间 10-14；仅在明示本窗变更并有确版证据时另判断实质修订，不把同题当已证差分。

### 八组修订的固定正文对照

从 arXiv 直取八对固定 PDF 均为 HTTP 200，用 PyMuPDF 比较文本和页差，并回读重要章节/表格。日期以原公告 Replacement 分区及版本历史联合确定；本表的改动是所检查的机制和结论范围，不声明位级相同或未核曲线像素没有变化。

| 位置与版本边界 | 回读位置与处置 |
| --- | --- |
| #538 [Sophia v2](https://arxiv.org/pdf/2305.14342v2) → [v3](https://arxiv.org/pdf/2305.14342v3) | 二者均 32 页。v3 §3.2 p.11 Eq.14 明示预算与基线调参条件，v2 p.10 已有基于固定预算的程序；v3 比较合同比旧文字更可复查，纳入当天修订，不重新评价优化器。 |
| #601 [ReLU v1](https://arxiv.org/pdf/2309.08586v1) → [v2](https://arxiv.org/pdf/2309.08586v2) | 增加两篇前序研究的署名引用和重排相关工作/参考文献，§2 p.2 明说同类形式有人先研究。v1/v2 都有完全移除激活使表现退步的脚注，不能当新实验；没看到改掉运算尺度与 §3 方案。不重收，原项目判断见[09-19](../../../09/19/README.md)。 |
| #612 [Small-scale proxies v1](https://arxiv.org/pdf/2309.14322v1) → [v2](https://arxiv.org/pdf/2309.14322v2) | p.3 §2.2 原不截断的最终 loss 项改用 `min(final, initial)`，§3.1 收缩对 logits 成因的解释，附录内容随版本调整；这改变指标消费者，入正文修订。 |
| #616 [Effective Long-Context v1](https://arxiv.org/pdf/2309.16039v1) → [v2](https://arxiv.org/pdf/2309.16039v2) | 比较两份 23 页正文。§理论段与附录 pp.19–20 由余弦/内积实部改为 Euclidean sine/虚部，所界定的量不同；不宜再引用 v1 当相同步长的 cosine 证明。超参数或训练/评估表未由此次勘误产生改变；本日不重收新机制，不采用附录为实测长度保证。 |
| #629 [ReForm-Eval v1](https://arxiv.org/pdf/2310.02569v1) → [v2](https://arxiv.org/pdf/2310.02569v2) | 38 页提取中的差异仅首页，新增邮箱、改一处英文时态；方法/评价不重收。 |
| #630 [MODPO v1](https://arxiv.org/pdf/2310.03708v1) → [v2](https://arxiv.org/pdf/2310.03708v2) | 重写标题和叙述、重排附录；v1/v2 §2.2–3、v1 pp.14–15/v2 p.13 已有无偏好数据时以随机比较作理论占位的推导，Table 1 同列 4.0±0.1/9.4±0.2 vs 13.8±0.7/34.0±0.5 GPUh，均未摊入 reward 预训练。不把摘要新增说法当新优化方法；其它重写图表的实质差异仍需定点核。 |
| #649 [LoftQ v1](https://arxiv.org/pdf/2310.08659v1) → [v2](https://arxiv.org/pdf/2310.08659v2) | 正文增加 GitHub 可用与 HF 产物链接，方法、主表和 §鲁棒性说明未发现本窗技术改写。代码/产物是单独的公开事件：同仓限窗页的 10-18 15:34:04 UTC `a0b380cb` 是提交钟，10-17 有更早代码及 README，现 HF 具名 7B/4-bit/r64 可见历史从 11 月开始而非 10 月；不把新增网址当权重公开证明。未动 10-15。 |
| #677 [ReMax v1](https://arxiv.org/pdf/2310.10505v1) → [v2](https://arxiv.org/pdf/2310.10505v2) | v2 §5 Table 1 明列 7B PPO 26 s 是估计，ReMax 14 s；OPT 双方 3 s。v1 小模型测量仍在 v2 附录。属于对成本证据的实质修订，保留 10-18 v1 当日证据。 |

### 当批匿名稿差分缺口

对原历史 raw `content.title.value` 定点匹配，并核 `odate=1697213872796`。以下均是 10-18 公告上的家族，但匿名稿在前一个公开窗口；不从同题推出全家族首次。七个固定 URL 直取返回 HTTP 403；对七条逐一查询 Wayback availability（`timestamp=20231018`）均无 `archived_snapshots`。已知 EMoE 有后续匿名回放，但[先前读回](../daily-20231015/ICLR_2024.md#受限材料和定点续做)确认 11 月编译，不能充本批。每条的恢复条件均为**该固定附件**或可认证当批内容相同的首方副本，再比较当日 arXiv v1 的方法和重要表，不以最新版填补。

| 当日报位置 | 固定匿名稿 |
| --- | --- |
| #27 Autonomous Tree-search | [rKPK2Rn6y8](https://openreview.net/pdf/b733b78e1f395d21866a1681e92597c662efb7d2.pdf) |
| #100 IDEAL | [Spp2i1hKwV](https://openreview.net/pdf/91216b23e3938dd4fb9ef6f7e698e95215cd021c.pdf) |
| #111 EMoE | [nUBSQKeROV](https://openreview.net/pdf/d8983958a2a36fe84a82f655b805d926c2db79d3.pdf) |
| #223 BayesDiff | [YcM6ofShwY](https://openreview.net/pdf/27ffbcf1009b83692a2eac97e03bcfcd27d7908e.pdf) |
| #289 Classifier-Guided Diffusion | [9DXXMXnIGm](https://openreview.net/pdf/1f1ec0c4829bc158e53c68b3c69e1f31f0fcb103.pdf) |
| #292 Prompt Sensitivity | [RIu5lyNXjT](https://openreview.net/pdf/6f42efc1cacebdc7290b2a31199792f6c09bc2df.pdf) |
| #345 Seeking Neural Nuggets | [mIEHIcHGOo](https://openreview.net/pdf/39a22ba7a8844d6953af7235416237203d96fbd8.pdf) |

### 主题筛选实际停点

全 CS 原始题名依目录序号三个区段，以 Transformer/language model/LoRA/MoE/训练优化、分片与稀疏执行、长上下文、RAG/多智能体、视觉/扩散等词和语义近邻做了第一遍主题发现；重复先按 arXiv ID、后用题名与早发事件归并。没有给医学、材料等领域应用开审阅队列；不打开可能涉及受限机制的攻防/密码/生物主题，未为它们做实现或对策推演。部分卷入除外的消息和题名也不计候选。

接续重点是 New #25（机器遗忘的普通模型评估范围）、#35（语义中间表示）、#36（参数复用）、#70/#118（语音表示）、#84（稀疏 FFN；两份早 OpenReview 指针是否公开仍需定点核）、#128（TEQ：Intel 自己列 9 月审稿和更早提交；需区分已公开代码的版本与投稿）、#157（澄清后再生成）、#188/#203（只核与模型系统相关、可防御的发现）、#213（ViT 训练/运行时压缩）、#285（数据构造诊断）和架构相邻初筛；Replacement 继续 #435、#459、#468、#506、#515、#532、#578、#580、#604、#615、#651、#655、#659、#670、#671 的定点版本和贡献查证。此处不是要求给所有编号深读，或用关键词匹配代替判定；仍需保存已关理由和与本窗无关的理由。

第二批通过 official Atom `id_list` 固定 `v1` 实取 21 条题摘，并补必要 PDF、首方发布与日期查询。已落实或排除：

| 当批位置 | 处置与反证 |
| --- | --- |
| #104/#157 | BLoad、ClarifyGPT 已入正文；分开是否丢帧/每轮耗时及真人/模拟数据人口。 |
| #128 TEQ | [Intel 原文](https://community.intel.com/t5/Blogs/Tech-Innovation/Artificial-Intelligence-AI/Effective-Weight-Only-Quantization-for-Large-Language-Models/post/1529552) 10-02 已公开列其可训练等价缩放机制及 2.3 可用性，[Intel 团队的早发原文](https://medium.com/intel-analytics-software/effective-weight-only-quantization-for-large-language-models-with-intel-neural-compressor-39cbcb199144)标 09-17。不是以 6 月投稿猜公开；arXiv v1 是论文披露，不能把此前已公布方法称当窗新机制。本日尚需辨别确版论文是否有可独立采用的新增对照；先不另列为首报。 |
| #188 NP-RDMA | 是 cs.NI 的具名邻域线索；原 v1 §§5–6 是 RDMA 性能/分页与 Spark、企业存储，不是 LLM 训练或服务证据。日范围不收为新模型系统机制，不审可用于绕过保护的细节。 |
| #112/#114/#264/#265/#324 | Heterogenous Memory 是一般半参数模型的内外记忆，初摘与项目长期 Agent memory 的可追溯状态不是同一机制；IPSeg 是特定开放世界分割提示应用；工业 R&D 侧是领域流程；beam-tree 侧是人工提示诊断可视化；Neural Attention 是单机器翻译模型的投影改型。保留题摘，不据通用标题改写项目规则。 |
| #84/#36/#285 | [FFN v1](https://arxiv.org/html/2310.10837v1)同参数的 dense/稀疏比较确有贡献信号，[Mango v1](https://arxiv.org/html/2310.10699v1)也是增长初始化候选，[QADYNAMICS](https://arxiv.org/html/2310.11303v1)是选数据/防错误标注信号；早稿具名 API `Gq_fdudbb9`、`zM3mlyflTt`、`RgNXKIrWyU`、`2MXXycs2T6` 返回 ChallengeRequired 403。Mango 的正式会议正文可定位，但不能用演示/会议最终年标签判当时全文何时公开。定点核可公开的会议发布日期/附件，再分别决定是否有早公开；并继续回读 arXiv 固定版证据，不由 API 403 自动把候选关掉。 |

第二轮 Replacement 官方版本历史、固定前后版的实际文字差如下；仅差位置对调者回读邻节确认。全文重排、减表或改变结果边界的项目不按文章体积自动关闭。

| 位置／确版 | 实际处置 |
| --- | --- |
| #435 Hybrid Inverted Index `2210.05521v2→v3` | 12 页文字仅姓名标注/联系方式交换；没有重收稠密检索。 |
| #459 ICL Latent Variable `2301.11916v2→v3` | 新增 GSM8K、选例模型配置及范围局限，已作正文修订。 |
| #468 UniPC `2302.04867v3→v4` | 28 页正文重排且改了若干图/表、致谢；§主算法没据此改写，部分结果图及 CIFAR10 diversity 表仍须分辨移位还是证据撤换，只处理那些实际差异。 |
| #506 Stable low-precision VLM training `2304.13013v1→v2` | v2 补 loss spike 前序研究和 OpenCLIP clipping 脚注；低方差/更新尺度诊断段有分页重排，仍需核比较表或误差定义有无改变。 |
| #515 Emergence of Clusters `2305.05465v2→v3` | 48→55 页，追加良定性段与 FFN 加入方式的具体限制，不是版式-only；只需判断该缩窄的假设与 Ch14 既有机制有无长期差额，不泛用定理或移入全量推导。 |
| #532 Getting ViT in Shape `2305.13035v2→v3` | 版史明确补了 SoViT-150m/14 完整形状、B.3 sweep 及度量说明，已有实验不当新算法。保网格内点、训练时间与训练算力分开，另核是否有表中工作点变化。 |
| #578 Look Before You Leap `2307.10236v2→v3` | 12 页抽出文字仅作者机构从 Meta AI 改为 NYU，无不确定性算法变化。 |
| #580 Stable Optimization `2307.16189v4→v5` | 两版 14 页文字只改标题/术语 trustworthy 为 stable 等，未发现新稳定化规则；不收。 |
| #604 Q-Transformer `2309.10150v1→v2` | 两版 20 页抽出文本仅项目域名连字符更正，不收。 |
| #615 Show-1 `2309.15818v1→v2` | v2 固定 PDF 成功；v1 是约 51MB，首次 28 秒截断，HTML 两版均 404，继续恢复原 PDF 后再判。 |
| #651 Tokenizer Choice `2310.08754v1→v2` | 两版 19 页少量名称/摘要措辞改写，明确其代理与 downstream performance，未出现新 tokenizer 或数据。 |
| #655 DSnoT `2310.08915v1→v2` | 两版 14 页文本只把 repo 路径字母换回作者拼法。这里闭合的是两篇 arXiv 精确版，不代 10-15 的历史 ICLR 匿名附件。 |
| #659 OOD Logical Reasoning `2310.09430v1→v2` | 16 页文本只改作者单位；[10-18](../../18/README.md)首版不重收。 |
| #670 BOSS `2310.10021v1→v2` | 24 页，同轮主要增加邻作 LMA3 引文和与其差别、排版细修；未见新系统机制/对照。只保一般模拟学习的处置，不评价现实操作。 |
| #671 TRANSOM `2310.10046v1→v2` | v2 摘要突出任务状态机，v1 §I、III 已有状态机设计；两版 14 页验证需聚焦 §VI 设置明细、Figs. 5–8 与异步恢复语义是否有实质差，不以重写摘要重复入表。 |

## 官方入口已读检查点

- OpenAI 官方 RSS 的全文 XML 扫全部 1,481 条有时间条目，日期跨度 2015-12-11 至 2026-12-18 UTC，按 UTC 查窗内 0；最近相邻 2023-10-11 07:00 UTC 的 3 则案例与 10-19 07:00 UTC 的 DALL·E 3 上线文。不是拿今日 Research 首屏当历史索引。
- Anthropic 10-20 12:13:07 UTC 回放实际返回 gzip，解压读到同页共 70 个链接（含导航）；首条 10-17 Collective Constitutional AI，次条 10-05；需核 10-17 的明确发文时刻。
- Meta 10-18 15:15:59 UTC 回放实际返回 gzip，解压读到页标题 `Research - AI at Meta` 与 70 个链接（含导航）；其中是专题论文卡片，不是当日逐日列表。官网 [10-18 Blog 原文](https://ai.meta.com/blog/brain-ai-image-decoding-meg-magnetoencephalography/)按主题排除，不引用其中实质机制。
- [DeepMind Pubs 第 9 页](https://deepmind.google/research/publications/page/9/)读过 10-20、10-18 两项至 10-09。社会技术评估的[书目页](https://deepmind.google/research/publications/45425/)标 10-18，[作者正式发布文章](https://deepmind.google/blog/evaluating-social-and-ethical-risks-from-generative-ai/)结构化日期为 10-19 UTC，[arXiv v1](https://arxiv.org/abs/2310.11986v1)投递 10-18 14:13:58 UTC，但 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2310.11986)注册 10-19 01:21:59 UTC。前两种 clock 不是同一事件；只在发现能证 10-18 实际发布的首方实物/捕获时重开本日归属。仅核防御性评估分层。Google Research Pubs 最接近的 10-01 回放可读但早于本窗，不能覆盖。
- Anthropic [正文回放](https://web.archive.org/web/20231018160207id_/https://www.anthropic.com/index/collective-constitutional-ai-aligning-a-language-model-with-public-input)近窗外 2:07，gzip 解压后确认 `1,127` / `38,252` 与设计、训练和限制段。CIP 现行首方页的 OpenGraph/JSON-LD 同有 `2023-10-17T11:01:38-0600`，同一发布合作方的 [X 原事件](https://twitter.com/collect_intel/status/1714362592980808039) ID 对应 19:27:48.140 UTC，链接落原合作说明。Anthropic 当前结构化日期 `00:00Z` 与美国页面日一致但只到整日级，不能拿据信息精度当首发小时；CIP 引用的 NYT 直取与保存站均 403，不作为技术原始公开依据。
- GitHub web `commitsRefRoute.commitGroups` 比公共 API（403 rate limit）可读；用北京时间边界转 UTC 请求并在人为多返回的日期组里再截断。Qwen `f3d7c69b` 的 `low_cpu_mem_usage` 条件表达式没有 `else`，解析上不是完整 Python（未把语法残片采作训练机制），且 GH Archive 06–10 UTC 未证该 SHA 推送；前日的量化结果合并为北京时间 10-17，不挪。CogVLM 的 GH Archive `32647220657` 与精确 SHA `b061ef72…` 绑定，仅改 `base-490` 的 zip 指针，不充架构或权重发布。
- Qwen Hugging Face 官方 `/api/models/Qwen/<repo>/commits/main` 实取 Qwen-7B/Chat、14B/Chat、14B-Chat-Int4/Int8、7B-Chat-Int8、VL/VL-Chat，逐仓 18–58 条，最早可见历史在 8 月或 9/10 月；VL-Chat 按 Link 继续 `p=1` 的 8 条至初始提交，其余无下一页。以本窗 UTC 限制 9 仓当前主支均 0。既不把可见作者历史当当时公有，也不以此说全部 Qwen 论文/模型完整。
- Meta 官方 blog [页 12](https://ai.meta.com/blog/?page=12)到[页 16](https://ai.meta.com/blog/?page=16)实取；跨页不是严格日期顺序。只有[页 14](https://ai.meta.com/blog/?page=14)中的 10-18 具体卡片重复宽/窄布局两次，为同一个脑活动主题，已经主题排除。研究侧同期主页仍是精选；只把 blog 可见范围当有界回查。
- DeepSeek Coder/LLM、Moonshot Cookbook master、ChatGLM2/3、Qwen-VL/Audio 围绕本窗的当前公开祖先提交组为空；ERNIE develop / release/v1.5 亦空。这是具名分支范围，不代表组织历史所有活动。Seed 官方回填查询 `x-tt-locale: US` 返回 11 条 2023 论文且无后页；最邻条原字段 `1694188800000` 和 `1697731200000` 转为北京时间 09-09/10-20，故当前回填目录 10-18 无项。

## 末轮确版与归属处置

下列回读解除了上面对应检查点的“待核”。对当日全 CS 榜另用 decode/serving/cache/prefill/batch/kernels/compiler/throughput、world model/image or video generation、token/embedding/preference/edit/unlearn 等发现词交叉检索，不限标题含 LLM；结合条目摘要和项目边界。#29 PreDcT、#25 Unlearning、#70 SD-HuBERT、#84 FFN、#36 Mango 入正文，均保确版和可证的公告时点。仅追具体候选的较早公开，不扩大历史会议主题。

| 精确线索 | 末轮处置 |
| --- | --- |
| #203 [Dysta v1](https://arxiv.org/html/2310.11096v1)，[同期榜 #203](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new#item203) | [9 月 18 日 07Z 公开事件](https://data.gharchive.org/2023-09-18-7.json.gz) `31900335957`、`31901212608` 证该仓与主分支当时已公开；[初始实现](https://github.com/SamsungLabs/Sparse-Multi-DNN-Scheduling/commit/b9f19133b887ad2bfdec76f6ad6ec4c7443aaf3a.patch)包含调度器及表 4–5、图的再现说明，不只占名。10 月确版 §§3–6 的离线模式表、逐层观察和调度机制非当窗从无到有；不称 9 月已发表论文，也不重收实现已给的实验。 |
| #285 QADynamics | [10-11 14Z](https://data.gharchive.org/2023-10-11-14.json.gz)公开建仓 `32485676397` 和分支 `32485676686`，不是仅有作者时间；[10-16 17Z](https://data.gharchive.org/2023-10-16-17.json.gz)公开推送 `32600181833` 绑定合并 SHA `b156f8c39e`，[实际实现补丁](https://github.com/HKUST-KnowComp/QaDynamics/commit/9fcfafb4ca.patch)有 dataset generation、choice selection、data_selection、训练动态及评估脚本。[10-18 05Z](https://data.gharchive.org/2023-10-18-5.json.gz) `32645072804` 是后续 README 公开推送。早已实现的机制不作当窗首次；确版 §§3–4/表 1–3 的额外论文测量与早公共实现分开，只在有能独立采用的新增对照时收。 |
| #468 UniPC | 两个固定 28 页含相同 CIFAR10 diversity 表和 Stable Diffusion 5/10/15 NFE 计时（UniPC .49/.78/1.07、DPM .48/.77/1.07）；SDXL 15 NFE 图移位，少一补充样本网格，不作为新求解器或新增关键对照。 |
| #506 Stable low-precision VLM、#515 Clusters、#532 SoViT | #506 增前作与裁剪脚注，未见低方差诊断或主要对照变化；#515 保表 1 主分区，FFN 并行/顺序及良定性附录不覆盖实际 Transformer 层的通用形成规律；#532 增公开形状和正式扫参说明，表 1/4 所核工作点（含 90.3）未变。各项不重复收已有机制。 |
| #615 Show-1、#671 TRANSOM | 通过续传拿到完整 Show-1 v1（51,070,525 字节，13 页），v2 14 页；人评三轴新证据已入 §4。TRANSOM 两版 §VI 都声称 118→85 天、12 分钟，同有正文 A100 与详细设置 A800 的歧义；7B／16 节点存储观察未改变，状态机并非 v2 新增；不复录前日。 |
| #455 X-FM、#534 MosaiCLIP | X-FM 的选择性阻断二者均有，ITC/MLM 留梯度、fusion 不回传至语言端及 cross-guided MIM 未改变；v2 新 327M 和数据配置说明作为复查，不新收。MosaiCLIP v2 App. A.3 新增反向移动的插值评价，按重要修订入正文。 |
| #608 AnglE、#636 InstructDET、#654 R&B、#661 RAD | AnglE 删除 v2 统计显著性及低 STS 推测，不再引用相应旧论证，不声称撤回原方法；InstructDET v3 版史为 withdrawn、PDF 404，已取 v2/v4 的方法和表用于排除将后来恢复当新方法；R&B 只增项目地址；RAD 固定版主方法未变，不把扩写记作新控制器。 |
| #255 RealBehavior | 固定 v1 §§3–4.4 区分问卷自报在不同印象量表和格式上的一致性、以及行为模拟外部比较；Ch66 已分输出人口、问卷测量和外部行为，不把后者当实际部署人物真值。正式 ACL 落在 12 月，不改变此处所筛版本。 |

实际补读的 Google Research 2023 Pubs 主题接口为 `category=2023&search=...`；LLM 26、Transformer 20、retrieval 18 各读两页，multimodal 8、inference 4、attention 5、agent 4；distributed training／October 18 搜索器为 0（只是题录搜索，不是日期 API）。多为出版年，不能证全机构当窗索引。Meta Blog p12–16、Qwen HF 九仓及 MiniMax 三个现行博客与公司回顾已查，后续不重跑；恢复按 §2 的同期原件条件。

### 具名收口与非 CS 补检

- #128 TEQ 对照了 [9 月团队正文](https://medium.com/intel-analytics-software/effective-weight-only-quantization-for-large-language-models-with-intel-neural-compressor-39cbcb199144)（INT4 范围与 LAMBADA）和 [确版 v1](https://arxiv.org/html/2310.10944v1#A2) 的 W3/W4 分组与 act-order 对照；只把新的可复查论文对照列入正文，不改早发归属。#285 QADYNAMICS 对照 10-16 已公开代码和 10-18 论文表 1，只收后者的同配比消融；表 2 分母印刷不一致不采用。
- #530 MacLaSa 固定 [v1](https://arxiv.org/pdf/2305.12785v1) 与 [v2](https://arxiv.org/pdf/2305.12785v2) 各 13 页。两版表 1 都有单句计时与 5.9× 文字，0.10 s 对 Contrastive 0.59 s，却慢于 Distribution 的 0.04 s、等于 LatentOps，表 2 人评 3.54/3.25/2.96 也同，不当新增对照或服务速度。#630 MODPO 重排的表 2 是超参数、表 3 仍是定性例证；主要目标与已读表 1 成本无实质改变。不把 v2 重排升成新贡献。
- #35 SeCoT 的语义代码式中间呈现，固定 v1 表 1 给局部任务表现，未引入不同执行状态或推理接口；不收为执行架构。#118 Spatial HuBERT 的固定 v1 单说话人混响/噪声模拟支撑声学方向作为局部表示，SNR 切片中并非各角度同向；不以此扩写为通用多模态时空表示或从模拟支持外推。
- DataCite 全 804 登记 ID 与本日 CS 原榜 680 个 ID 归并得 395 个交集、409 个非榜内登记项。对而非逐篇把 409 项复读，按注册的 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA、补发现 stat.ML 与主题（模型架构、语言/多模态模型、训练和执行、GPU、量化、attention、生成模型）做分类或标题交叉发现。边缘命中 [2310.11010v1](https://arxiv.org/abs/2310.11010v1) 是 eess.AS/cs.CL；反向 LM 对候选前缀迭代评分与六月 [作者机构归档的 ICASSP 论文](https://okayama.elsevierpure.com/en/publications/iterative-shallow-fusion-of-backward-language-model-for-end-to-en/)一致，是旧 ASR 论文上 arXiv，不重收。另一个 agent 词法匹配为领域模拟，不属模型系统。登记查询只用于补发现首版，不能收口未捕获分类的旧号修订。

七个匿名家族另逐一尝试官方 `attachment?id=<forum>&name=pdf` 以及以固定 PDF 路径请求 10-18 18Z 的 Wayback 回放。七个官方入口均 HTTP 403；七个固定路径同期回放均 HTTP 404，无正文可比较。前一入口即使日后可达也可能返回更新过的附件，只有与当批固定指针匹配或可认证内容相同时才填缺。未从晚近版本或被阻入口恢复受限机制。

另以 `timestamp=20231018` 检查这七个论坛的 `pdf?id=…` 与 `forum?id=…` 两种别名，并对 Mango (`RgNXKIrWyU`) 与 FFN (`Gq_fdudbb9`、`zM3mlyflTt`) 做同样的定点检查。22 个查询未得可用捕获；部分为归档服务内层超时或非 JSON 响应，不能据此断言无存档。[Mango 会议论文集](https://papers.neurips.cc/paper_files/paper/2023/hash/09d9a13f7018110cfb439c06b07940a2-Abstract-Conference.html)和 [FFN 作者目录](https://people.idsia.ch/~juergen/onlinepub.html)均未提供可定日的更早公开正文；保留现有 arXiv 公告证据，不以正式会议年份宣称全球首公开。七个缺稿仅在取得匹配当批指针或可证明同内容的同期副本时定点重开，同家族先比差分，不挪已有候选日期。

### 写前定位（待独立核准）

作者复读当前章节及其邻文，将原八个候选 Books 请求收至以下三个；没有写书或签 PRE。独立复核可以逐项接受或只留报告，不按数量采用。

| 窄命题和上下邻接 | 采用边界 |
| --- | --- |
| [Ch49 PTQ 与 QAT](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)：三元 BitLinear 说明之后、整数累加器约束之前；[BitNet 二值 v1 §2.1 Eqs. 11–15 / §4 Table 3](https://arxiv.org/html/2310.11453v1#S2.SS1)，`SF-2023-ARXIV-2310-11453` | 加一个独立数值合同：统计若跨张量分片需归约，按分片定中心、极值及 SubLN 则改变计算定义，不保全局函数，也不免其余 TP 通信。保存分组轴、分片布局及训练/推理定标粒度；同规模 W1A8 低于 FP16 的四任务平均，能耗是矩阵模型。分别重测质量、归约和完整目标工况，失配退已验全局/高精度路径。 |
| [Ch49 两种稀疏性](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#两种稀疏性必须共享地址合同却不必共享-kernel)：静态地址合同与动态 support 分责已有，最多在动态分组条件下另写一句到小段；[USDC v1 §3.2 Fig. 2 / Tables 2–3](https://arxiv.org/html/2310.11117v1#S3.SS2)，`SF-2023-ARXIV-2310-11117` | 批内共享门对组内 feature 取均值，不同于每 token 独立掩码；其他样本可进入门条件，但原文没有逐请求换组因果试验或服务 SLO。只将组大小和可允许的组员分布列为适配与验收条件，另测固定目标输入换合法组员；保静态产物不变，不能满足重复性或净费时退固定/逐样本路径，不承诺 LLM 后端支持。 |
| [Ch78 偏好、当前观察与意图澄清](../../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清)：在候选分区的价值估计之后、询问的信号/人类响应模型之前；[ClarifyGPT v1 §§3.2–3.4 Tables 2–3](https://arxiv.org/html/2310.10996v1#S3.SS2)，`SF-2023-ARXIV-2310-10996` | 仅用同一受控纯功能输入下可观察的候选输出分歧确定「待问哪项」；不是对任何解释投票，也不是给候选执行真实副作用的权利。一致/都错、测试弱覆盖会漏检；测试、询问和重新生成均付费。优先直接确认，不把模拟反馈、真实端小样本或 Pass@1 当意图真值/安全门。 |

Ch66 已有归因对象/路径/扰动身份；Ch17 同一节后文已有连续位置追加及 KV 与原位覆盖反侧；Ch28 v1 的 ε 采用不依赖旧聚合并已另监控异常；Ch31 已记录共识排序、来源和批准的不同权限；Ch18 已分内部时钟、输出宽度与反馈消费者。五项均保留日报实证，不申请共享写入。

### 非作者写前裁定

- **BitNet：通过一处窄写。** 实读二值 v1 §2.1 Eqs. 11–15 与现 Ch49 的三元段、静态/动态定标上下文和随后的累加器约束。按 shard 求中心、尺度与 SubLN 均值/方差改变执行所用的统计函数，不能把省掉的额外归约写成全局统计等价或所有 TP 通信消失；只记录生成数值与部署分片必须对齐。Table 3 的 6.7B W1A8 55.9 vs FP16 57.8 是组合配置对照，不用于估计局部统计的独立精度代价；不挪用能耗估算。作者仅占 Ch49 三元段之后。
- **ClarifyGPT：通过一处窄写。** 实读 v1 §§3.2–3.4、Table 3 与 Ch78 中按假设分区选择问题、询问信号和当前授权边界。已有的是如何给澄清计价；新增的是用同一受控纯函数样例的功能分歧找到值得区分的解释。测试覆盖不足、候选一致错时仍要直接询问；只准在无副作用、隔离且有界条件下作澄清线索，不建立一般代码执行能力、授权或生产验收。Table 3 人类反馈只覆盖两个数据集、模拟用户另见参考测试，不能合成同一人群或推广安全。作者仅占 Ch78 候选分区之后。
- **USDC：仅报告。** v1 §3.2/Fig. 2 明确组内均值后来决定共享门，Appendix D 是训练分组策略，Table 2 是推理 batch 大小变化，Table 3 是同 DeiT-S 上三种裁剪方案。没有固定样本并换组员的因果对照；既有 Ch49 已分静态文件身份和输入依赖执行，未核额外 Serving/持续组状态工程的实际收益或失败。保留分组配置与训练/部署一致性的局部证据，不在该章插入 ViT 的特有门控，也不阻塞 Books。

### BitNet 与 ClarifyGPT 实际写后

复核者：root，非两处实段写入者。对照确版、实际锚点和前后段；不复现实验、不签整日。

- [Ch49 实段](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)在三元 BitLinear 与整数累加器之间。对照 [二值初版 §§2.1–2.2](https://arxiv.org/html/2310.11453v1#S2.SS1) Eq. 13–15，确为按分片轴分组、权重中心和尺度、激活 absmax 与最小值、SubLN 独立统计。书中只归纳统计协议与部署验收，不把额外归约取消当全部 TP 无通信，也没将 6.7B Table 3 和矩阵能耗模型写成局部统计效果。唯一来源注记与实段同处；写后通过。
- [Ch78 实段](../../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清)在已有候选分区与询问信号之间。对照 [原 v1 §§3.2–3.4 及 §6.2](https://arxiv.org/html/2310.10996v1#S3.SS2)，受控输入下候选分歧只产生疑问；示意空列表不冒充论文实验。实段保留失败回退、询问与测试计费及不授副作用执行权，不以两组用户实验扩大适用范围；独立功能验收另保。唯一来源注记与段落共置；写后通过。

## 非作者日级实稿与同期回放

复核者：root，非原候选及书稿作者。复查 [同期公告正文](https://web.archive.org/web/20231019000238id_/https://arxiv.org/list/cs/new) HTTP 200，解码原件 1,296,800 bytes、SHA-256 `c3430da385c668ac5e71bc001ba6a75aeaeb6be902a68f0b62fb6b6cf380efa9`。结构解析 680 位，表内 22 个 arXiv 根 ID 全可回定位：15 New（含 2 个仅采用论文新增对照）、7 Replace，另有 1 个厂商联合发布。确认原榜不以抓取当发布日期，非 CS 补检 804 注册项中的 409 个榜外线索按主题过滤，未以登记补齐未捕获的旧号修订，也不要求读 680 个全文。共同误判只沿已发现的修订勘误和本来缺少的 OpenAI 同期目录追补。

- **OpenAI 新读到的历史切片。** [10-17 16:14:42Z](https://web.archive.org/web/20231017161442id_/https://openai.com/research/_payload.js)、[10-17 20:15:40Z](https://web.archive.org/web/20231017201540id_/https://openai.com/research/_payload.js)、[10-18 08:37:06Z](https://web.archive.org/web/20231018083706id_/https://openai.com/research/_payload.js) 都落北京 10-18。两次 gzip 和一次 Brotli 解压后的实际载荷各 199,697 bytes，分别实取 20 个 `publicationDate`、最晚 10-03 DALL·E 3 技术卡、当窗 0。另 [同窗 Twill CDX](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231017160000&to=20231018155959&output=json&filter=statuscode%3A200)五条实际回应：默认首屏 4/166（首条同旧卡），两专题 4/44 与 4/56（两首条都是 08-01），公告组合及 Whisper API 窄搜索各 0。默认及专题都是实际按日期排序的请求，只说已获取的切片；无此窗分页 2 以后的记录、全站发布或窗末其他原件保证，不以抓取日重收旧卡。
- **其它日源。** [CIP 原页](https://www.cip.org/blog/ccai)重新实取 `2023-10-17T11:01:38-0600`，已越北京时间 10-18 边界；Anthropic 近同期旧文与现行正文都能核对 1,127 个原陈述、38,252 票及清洗、组内共识和改成比较准则的三种责任。核 Google 同题的书目和博客信号分开、Meta 精选/博客范围排除不代全目录、Qwen 九仓和失败补丁的公开范围、CogVLM 仅常规制品地址变更；其余旧档只沿 §2 已读切片和具体外部条件重开，暂停源未访问。
- **标准项实稿。** #248 原 Table VI 的预测协议变更、#38 同信息设定的评分/轮数/合法率、#252 MetaQA 条件人口与只在错题分母归因、#104 padding 与实际 40→41 min/epoch、#213 ViT 表 2–3 的 batch 参数及反侧、#70 音节边界和语义代理、#25 只含普通删除评价的生成退化、#36 起点拟合与后续等费比较、#128 同 v1 W3/W4 两侧和 #285 同配比分任务反侧均对确版；联合发布仅取实得原文。已有 owner 不扩写；#128/#285 原机制的窗前证据不重计。
- **深入项实稿。** #346/#157 实际 Books 写后见前节；#88 的状态列/原位覆盖与 24×2 局部比较、#29 32→128 输出宽度与真实回灌、#84 47M 分组对照及 238M 不保质量，未当作运行收益。#612 只更改截断指标与降级因果文字；#538 预算和真实每步代价分验；#677 7B 的 26 s 明写估计、OPT 同 3 s；#459 限新增数学/选例对照，不重复旧概率机制；#615 的三轴人评与旧消融印刷冲突分开；#534 只采模型插值相反实证。#616 独立对照两份附录真正比较的归一实部→虚部及旧证明已经写的正弦项，当前正文准确，不把复双线性读出当普通夹角、全训练结论或 Books 新规则。
- **高信号排除与抽样。** 核 #601 引用归属并非新激活对照，#629 无新方法，#649 旧实现与发布链接不等权重开源；#468 关键旧时耗表相同，#515/#532 理论限定/公开配置不充基础模型实测，#671 原有时耗及两硬件写法冲突不重收，#203 早公开推送为外部正证。抽 #35 中间表示、#118 声学受限验证、#255 问卷人口、Meta 的范围外材料及非 CS 的旧 ASR 对照，维持具名排除；不扩到全学科、整机构或敏感操作。七个匿名版本只留 [固定附件条件](#当批匿名稿差分缺口)，不签它们或缺失目录为正面证据。
