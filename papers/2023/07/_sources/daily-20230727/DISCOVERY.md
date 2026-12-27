# 2023-07-27 Daily：当窗公告、准入与来源停点

作者：Raman，本对话。只持有 [07-27 日稿](../../27/README.md)和本目录写锁；不编辑其他日期、Books 或 Learning State。合同入口、适用每日来源、时间窗口和 ROADMAP 已重读。

## 日期与原始公告

默认窗口北京时间 `[2023-07-26 00:00, 2023-07-27 00:00)`，即 UTC `[2023-07-25T16:00:00Z, 2023-07-26T16:00:00Z)`。按[历史 arXiv 官方日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，纽约 07-25 周二 20:00 EDT 对应窗内 00:00Z / 北京时间 08:00；名义时刻不是实际内容公开证明。以下归属均以实际日报页头加分区为主。

协调者交接的原始 HTML 和 CDX 在 `/tmp/asd-0725-29-historical/27`。本轮实际重读所有 8 张的 `list-dateline` 和有序身份；对 `dt` 中的榜号与其 `list-identifier` 主 abs ID 串接为 `序号<TAB>ID<LF>` 求 SHA-256，不拿正文里的参考链接覆盖主 ID。三份 CS、两份 eess 各自同序；跨榜 ID 交集 CS/eess 58、CS/stat 43、eess/stat 2、三榜 2，合并是 505 个宽源身份，非逐条审阅或候选计数。

| 实取回放（UTC） | 页头与分区 | 有序 SHA-256 |
| --- | --- | --- |
| CS [01:18:15](https://web.archive.org/web/20230726011815id_/https://arxiv.org/list/cs/new)、[02:49:53](https://web.archive.org/web/20230726024953id_/https://arxiv.org/list/cs/new)、[15:28:12](https://web.archive.org/web/20230726152812id_/https://arxiv.org/list/cs/new) | Wed 26 Jul，07-24 至 07-25 收件；New #1–233 / Cross #234–279 / Replace #280–463 | `086b36ea1a1779fb7d5c5fd49d927acdbc667d4948f1f3aa4e0f8864eaa3e3d1` |
| eess [01:22:41](https://web.archive.org/web/20230726012241id_/https://arxiv.org/list/eess/new)、[15:04:23](https://web.archive.org/web/20230726150423id_/https://arxiv.org/list/eess/new) | Wed 26 Jul；#1–21 / #22–41 / #42–66 | `3c79edcb52c4220f27a229b444fcb02ae84b250c6e732d7cd16d8bacd76e9fdf` |
| stat [02:13:13](https://web.archive.org/web/20230726021313id_/https://arxiv.org/list/stat/new) | Wed 26 Jul；#1–14 / #15–31 / #32–77 | `d7c45017c5584033e19a7b5037e065652fca5f80079c9b06cd3a219a51a5ff8c` |

明确不纳 eess [00:43:58](https://web.archive.org/web/20230726004358id_/https://arxiv.org/list/eess/new) 177 条及 stat [00:52:25](https://web.archive.org/web/20230726005225id_/https://arxiv.org/list/stat/new) 110 条：页头仍是 Tue 25 Jul 23，不能靠抓取时间改日期。不重新抓榜、不用 Catchup。

## 首批准入校准

本轮以语言模型、模型系统、多模态和检索/工具做题名路由，实际词组为 `large language model|foundation model|instruction tun|long.context|in.context|language model|retrieval.augmented|language agent|tool use|text.to.image|multimodal|vision.language|world model|diffusion model|text.to.video|text.to.speech|tokeniz|speculative|batching|quantiz|GPU|kernel|accelerat|distributed train|prompting|distill|sparse attention|generative pre.train|pipeline parallel|edge computing|tensor parallel`。题名匹配不代完整摘要/贡献判断；不审越出用户授权的方向。三榜路由遍历末项，具名摘要/证据只处理下述首批，未把 505 项宽源身份送成工作队列。

| 窗口针与版本 | 窄判断和原件核对目标 |
| --- | --- |
| CS New #63 [GraspGPT v1](https://arxiv.org/pdf/2307.13204v1)，提交 07-25 02:01:12Z | 候选 6，拟 Ch26。§III/IV 语义描述替闭集图概念，对几何候选打分；Table II/III/IV 有 held-out 类/任务与物理演示的不同条件。保闭集基线强项及候选生成/规划的前提，不给语言评分执行权。 |
| CS New #102 [QuIP v1](https://arxiv.org/pdf/2307.13304v1)，提交 07-25 07:44:06Z | 候选 8，拟 Ch49。§3–5 非相干处理与二次代理舍入，§5.2 Fig. 2/Thm. 7 必须把普通 clamp 反例、带额外优化的有限网格上界、§6 实际运行的普通方案分开；不是推理质量或时延保证。[NeurIPS 后发原件](https://proceedings.neurips.cc/paper_files/paper/2023/hash/0df38cd13520747e1e64e5b123a78ef8-Abstract-Conference.html)不替初版。 |
| CS New #185 [XDLM v1](https://arxiv.org/pdf/2307.13560v1)，提交 07-25 15:08:34Z | 候选 5，拟 Ch24。§2/Fig. 1 的双语联合扩散预训练是候选变化；§3 Table 2 自身 23.78/20.30 对表内 Transformer 33.91/27.37，不能接收摘要的总体领先说法。Table 3 评价粒度不同，§4 迭代图不能替延迟。 |
| CS New #230 [ARB v1](https://arxiv.org/pdf/2307.13692v1)，提交 07-25 17:55:19Z | 候选 6，拟 Ch66。只读通用评价与符号数学的必要证据；§5 Tables 4–5 rubric 覆盖与评分可信不是一种变量，人审追出数学符号项 18% 多给/15% 凭空引用规则，相关性不是等价。作者代码及后发 v2 不用于替换 v1。 |
| CS Replace #430 [RetNet v2](https://arxiv.org/pdf/2307.08621v2) → [v3](https://arxiv.org/pdf/2307.08621v3) | v3 提交 07-25 06:47:43Z，本窗公告。Eq. (7) 跨块项由本块已更新的 `R_i` 修为上一块 `R_(i-1)`；Fig. 4 两版已有读入 `past_kv`、另产出 `current_kv` 的顺序。公式实质纠错，不重复评分、不声称改了测量或实现。[07-19 已验收 v1](../../19/README.md)只作同家族去重。 |
| CS New #18 [FAIRMetaText v1](https://arxiv.org/abs/2307.13085v1) | 已读完整摘要：利用一般文本相似度给研究元数据提议术语，未指出对模型系统的机制或有约束的代价分界；按应用排除，不按学科名排除。 |
| CS Replace #380 [DataComp v3](https://arxiv.org/pdf/2304.14108v3) → [v4](https://arxiv.org/pdf/2304.14108v4) | v4 提交 07-25 14:07:03Z；两版布局文字差只在 p1（版式、作者上标与机构补列），从表 1 起无布局抽取差。未见 v3 的受控 batch/backbone 对照改变，不再收原机制；[07-14 v3](../../14/README.md)仅作去重。不把文本同一说成所有对象字节同一。 |
| CS #112 [CoT attribution v1](https://arxiv.org/abs/2307.13339v1) | 确为当日 New，提交 07-25 08:51:30Z；另有题名一致的 [OpenReview 论文正文](https://openreview.net/pdf/6f39f5931f61e9c42c7b70c07c8b098ea2692995.pdf)和 [07-28 Workshop](https://deployinggenerativeai.github.io/call_for_papers)。会期晚于来源窗，但未确认论坛确版公开日期，隔离日期后再判断准入，不先填候选。 |

交接请求：非作者按上表核原件和首发/版差，尤其 RetNet 的公式与伪代码不同地位、QuIP 有限网格反例、XDLM 摘要对照冲突，再核机构范围和排除样本是否恰当。暂不代签全日，不需要重取全部大榜。

## 机构初查与恢复

- OpenAI [官方 RSS](https://openai.com/news/rss.xml) 取 1,487 条、用 `pubDate` 及 Asia/Shanghai 筛整日，只有 [Frontier Model Forum](https://openai.com/index/frontier-model-forum/)于 07-26 15:00 +08 入窗。它宣布合作组织，没有本文可采的技术设计；与 Anthropic [同一联合声明](https://www-cdn.anthropic.com/1095a748082bb69e714d1d550713e203b7114166/frontier-model-forum.pdf#page=1)去重，不核或归纳双用威胁细节。Anthropic [Alignment](https://alignment.anthropic.com/)已经取回，尚未把机构日期与技术发布全部对齐。
- Google Research [2023-07 原始月档](https://research.google/blog/2023/07/)读完 07-26 至 07-06 的九条日期卡，`data-hot-swap=pagination` 实为空。07-26 [NOTELA 官博](https://research.google/blog/in-search-of-a-generalizable-method-for-source-free-domain-adaptation/)同论文[arXiv 早稿](https://arxiv.org/abs/2302.06658)与 [ICML 正式稿](https://proceedings.mlr.press/v202/boudiaf23a.html)不作为新版本；DeepMind 另有独立目录，尚待取原页日期。
- Meta [Newsroom WP 原始 API](https://about.fb.com/wp-json/wp/v2/posts?after=2023-07-24T00%3A00%3A00&before=2023-07-28T00%3A00%3A00&per_page=100)按前后垫日限幅取 3 条，`date_gmt`均为 07-27Z，复筛本窗 0；不替 FAIR 研究原始目录。
- Replace #446 [Question Decomposition v1](https://arxiv.org/pdf/2307.11768v1) → [v2](https://arxiv.org/pdf/2307.11768v2)：v2 07-25 04:01:43Z提交、窗内 Replace；作者[旧公告](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)标 07-18。两版布局文本实际比较：少量引言换行、一个引文后缀、参考文献合并与重排；未见方法、实验结论或后置附录新增，不以本次修订回收旧机制。
- 暂停源不访问，其他每日机构各查本窗，不扫周级列表。剩余主题优先补 eess/stat、系统与 Agent 的精确命中，保留原日榜号。

## 后批确版与有界排除

按同一组三份当日原榜题名/分类，补走训练及在线系统（GPU/kernel、分布式、编译、量化、端边）、条件生成与表示（声码器、码率、合成数据）、语言推理、Agent 与工具检索；分 New、Cross、Replace，对具名结果读原件。不展开授权外的方向；eess 末项 #66、stat 末项 #77 为题名路由停止位置，不是逐篇审计计数。

| 报告针 | 实读原件及采用或排除依据 |
| --- | --- |
| CS New #99 / eess Cross #31 [CQNV v1](https://arxiv.org/pdf/2307.13295v1#page=3) | §§2–4，Fig. 1/3 与 Tables 1–3；码量为 40 ms 包的有效位，不能代网络/执行；区分 MUSHRA 与 ViSQOL，后者同码率两种不同码分配并非都超过 Encodec。准入 5，Ch23 背景，报告采用、无 Books 差额。 |
| CS New #111 / eess Cross #32 [ODM v1](https://arxiv.org/pdf/2307.13337v1#page=5) | §§3.3–3.4/Eq. (5) 与 Tables 4/5；同向正则、选择性通道偏移与逐图范围是不同成本；EDSR ×4 的 4/3/2-bit 各条件分开，采用 2-bit 工作点及 1920×1080 算量估算、不是实测运行时。准入 5，Ch49 背景，仅报告。 |
| CS New #70 [Multilevel LLM v1](https://arxiv.org/pdf/2307.13221v1) | 完整摘要及正文分层结构。全局/领域/个人三个层次有设计草图，未给路由、跨层执行成本或质量可判定对照；不因命中 LLM/edge 词而准入或采信隐私宣传。 |
| CS New #195 [CFD multi-GPU v1](https://arxiv.org/pdf/2307.13592v1) | 完整摘要和任务设定：三维流体网格 GNN 替代模型，按网格拓扑做分区/halo 传递，传统分布式基线预测更好；没有可分离到本项目训练系统的通用执行机制或因果对照，不把 AI for Science 应用补进范围。 |
| CS New #233 [GenBench v1](https://arxiv.org/pdf/2307.13697v1#page=5) | [GH Archive 07-25 07Z](https://data.gharchive.org/2023-07-25-7.json.gz)实取事件 `30648798075` 是原仓 public PushEvent，07:26:55Z、北京时间 07-25 15:26:55。该 SHA 的 [README](https://github.com/Luodian/GenBench/blob/dcdcc08e213493b43da0d04fc64fc922d5f650de/README.md#overview)已有指标相关性图、真实/生成/检索和低分辨率条件边界，[代码](https://github.com/Luodian/GenBench/blob/dcdcc08e213493b43da0d04fc64fc922d5f650de/evaluation_utils.py#L171)已按类取样本特征均值并用真实评价标签验。v1 §3–4 补足 18 数据集 × 每类 100 张等分母，未辨认出本次新增的核心机制或独立实验；由拟正项改为明确去重，不把项目首发归 07-26，也不说前日已验收。 |
| CS Replace #301 [低秩值函数 v1](https://arxiv.org/pdf/2201.09736v1) → [v2](https://arxiv.org/pdf/2201.09736v2#page=12) | v2 07-24 21:55:20Z 提交，目标榜 Replace；仅收新增 §V-D/Fig. 6 高维离散工作点，分开 DQN 的 replay batch 与回报分母。原 Fig. 4 低秩策略误差已有，v2 Table I 不包装为新机制。§III-A 与 IV-B 新增固定策略条件界，印刷公式和证明符号有不一致，只作限制，不移用到 model-free 保证。 |
| CS Replace #308 [两阶段边缘训练 v1](https://arxiv.org/pdf/2205.07939v1) → [v4](https://arxiv.org/pdf/2205.07939v4) | [arXiv 精确履历](https://arxiv.org/abs/2205.07939)记录 v2/v3 撤回、v4 恢复正文；[v3 撤回页](https://arxiv.org/abs/2205.07939v3)备注修订证明，撤回版不作证据。对照仍可取的 v1 与 v4，按首段完工再分配剩余梯度已见于 v1 Fig. 4，7 节点 KubeEdge、1–2 个注入掉队 worker、MNIST/CIFAR-10 和两种基线也已见于 v1 §III，v4 §IV 不形成一个新的工程对照。仅处置恢复事件，不对增补证明作正确性声明。[会刊](https://doi.org/10.1109/ICDCS57875.2023.00020) Crossref `published` 精度为 2023-07，不拿会期或登记日归到本窗。 |
| CS Replace #428 [SPTAR v1](https://arxiv.org/pdf/2307.08303v1) → [v2](https://arxiv.org/pdf/2307.08303v2) | v2 07-25 14:57:05Z 提交。实际比较 §4.2–4.4/Tables 3、6：更正 InPars 拼法、细分 SPTAR-Tuning/DR 的数据分割及实现脚注，对照数字和先训练生成器再离线增强的链不变；不重收 [07-19](../../19/README.md) 的 v1。 |
| CS Replace #445 [EmotionPrompt v1](https://arxiv.org/pdf/2307.11760v1) → [v2](https://arxiv.org/pdf/2307.11760v2) | v2 07-25 03:30:32Z。抽取文字分栏重排后定位实验与伦理段；未见从旧任务、新旧基线或干预方式产生本次新增结果，未采用后发大改版为本窗证据。 |
| CS Replace #451 [ResShift v1](https://arxiv.org/pdf/2307.12348v1) → [v2](https://arxiv.org/pdf/2307.12348v2) | v2 07-25 11:58:07Z。两份均 17 页、含图页面图像数相同；v2 将若干标签并入图，抽取文本减少不能当图被删。§2 Eq. (1)/(2)、§4 定量工作点未见新机制，不重收 [07-26 v1](../../26/README.md)。 |
| CS Replace #455 [RRAML v1](https://arxiv.org/pdf/2307.12798v1) → [v2](https://arxiv.org/pdf/2307.12798v2) | v2 07-25 05:42:34Z；比较框架、训练目标和结论，新增局部说明而非可复用的实证对照；不将概念性计划改标为已验证在线策略。 |

后批独核请求：核 #99/#111 的原件及 eess Cross 去重和 #301 的 v1→v2 实质差（保留 Eq. (6)/(26) 的符号风险）；再查 #233 的前日公开定日、#308 的撤回与复发边界，另抽 #70/#195 的不同排除理由及 #428/#451 的实际版差。该段为作者证据，不是独立回执。

CS New #176 [FacTool v1](https://arxiv.org/pdf/2307.13528v1) 匹配原榜，14:20:51Z 只是 07-25 提交钟。项目 [现行 README](https://github.com/GAIR-NLP/factool/blob/main/README.md)自记 07-25 介绍；[窗前历史 README](https://github.com/GAIR-NLP/factool/blob/6fceefeb/README.md)已有框架、代码和演示，论文链接仍空，[仓历史](https://api.github.com/repos/GAIR-NLP/factool/commits?until=2023-07-26T16:00:00Z&per_page=100)给加入论文链接的提交为 07-26 02:06:19Z。GH Archive 07-25 的 08Z 至 15Z 限原仓名筛未找到可定日的公开事件，首批 star 列表 API 返回 401；两类失败不证明仓私有或正文未公开。v1 的事实验证证据不用于当窗正项，直至能区分先前框架制品和同一研究正文的公开事件；不把论文 v2 归到本榜 New。

## 机构续查：原件、范围与恢复

- OpenAI RSS 的规范化 URL path 与 [Research](https://openai.com/sitemap.xml/research/) 70 行、[Publication](https://openai.com/sitemap.xml/publication/) 217 行对照：Research 仅新闻首页未匹配；Publication 三个目录路径与 [DALL·E 3 对象](https://openai.com/index/dall-e-3/)未匹配，后者由 [2023 年 10 月官页](https://openai.com/index/dall-e-3-is-now-available-in-chatgpt-plus-and-enterprise/)及 [10 月 System Card 原件](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf#page=1)界定在后，未发现 07-26 同事件证据。RSS/目录有界完成，不以 sitemap 的 lastmod 作发布日期。
- Google DeepMind [策展第 11 页](https://deepmind.google/blog/page/11/)逐一核五张 7 月原页：[治理 11 日](https://deepmind.google/blog/exploring-institutions-for-global-ai-governance/)、[17 日](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare/)（只取日期元数据）、[ICML 20 日](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)、[21 日](https://deepmind.google/blog/using-ai-to-fight-climate-change/)和 [RT-2 28 日](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)。这与 Google Research 7 月的九张日期卡是不同入口，均不补全同期论文发布目录。
- [Wayback CDX](https://web.archive.org/cdx/search/cdx)对 `www.anthropic.com/research`、`research.google/pubs`、`www.deepmind.com/research/publications`、`ai.meta.com/research/publications/`、`research.facebook.com/publications/`、`qwenlm.github.io/`、`www.deepseek.com/`、`platform.moonshot.cn/blog`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`research.baidu.com/Blog`、`www.minimaxi.com/blog`，各以 `from=20230725160000&to=20230726155959`、`statuscode:200` 做精确入口查询。均 HTTP 200 实回 `[]`（百度、MiniMax 首次 TLS 中断，重试成功）；只证索引中无这些精确页的窗内成功快照，不证明当时无发布。续恢复限有日期的同期官方研究列表、作者技术原件或有公开时间的制品。
- 智谱的 [GLM-6B diff](https://github.com/zai-org/ChatGLM-6B/commit/d835c4b0017310d53b98bad98f68671fa861d158.diff)和 [GLM2-6B diff](https://github.com/zai-org/ChatGLM2-6B/commit/41f5c436fbf74a0017257fe40d33bbee4cecd0e6.diff)只新增前日 CodeGeeX2 的镜像介绍，参照 [07-26 已记录的来源窗](../../26/README.md)去重。[bd7e7c4](https://github.com/zai-org/ChatGLM2-6B/commit/bd7e7c4fabc42392c9db8374dda1c93c28d4a060.diff)和 [882956c](https://github.com/zai-org/ChatGLM2-6B/commit/882956c8090c4422125baa052e42cc0721cc2026.diff)分别增加 12B base（四表）与 Chat（3 表）结果，没有权重、部署或训练设计；MMLU/C-Eval 的表注区分 Base/Chat 提示协议，不能从不同协议的差推出单独规模或后训练效果。记录文档差额，未触发 Books 或模型发布去重。需同期公开模型制品或技术说明才重开较强主张。
- Seed 的论文公开目录 `offset=0..260` 按 20 步长读完，解析 `loaderData` 内每项 `ArticleMeta.ArticleID/PublishDate`，266 个唯一 ID，日期转 Asia/Shanghai 后入窗 0；[Blog 英语类型 2 的 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&page_token=0&count=20&order_desc=true)以 `x-tt-locale: US` 及 `Accept-Language: en-US` 返回 `total=0,has_more=false`。两个现存目录均到停止点，独立同期技术公告仍无可取日期原件。
- 百度 [千帆 2023 年 7 月小节](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年7月)行日期只见 25/27/28 日，整月描述不得分摊至 26 日；当前 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)不是同期原页。MiniMax [披露实体 PDF p.212](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)列 2023 年 5 月 abab5.5、6 月 Talkie、9 月星野、11 月 Speech-01，无 7 月条目；月级里程碑不证明日级技术目录空。Qwen、DeepSeek、Moonshot 的可核相邻原件和同期缺口分开记账，不以空 CDX/现代目录判不适用。
- OpenReview #112：主办方的 [Call for Papers](https://deployinggenerativeai.github.io/call_for_papers)同时给出 07-09 AoE camera-ready 截止、07-28 会期，并声明会公开论文，未给公开切换时刻；点其 [正式组页](https://openreview.net/group?id=ICML.cc%2F2023%2FWorkshop%2FDeployableGenerativeAI)只有 Loading，v1/v2 笔记查询 HTTP 403；PDF 原件可由索引读到题名与 Workshop 页注，未取得与公开 ACL 变更关联的 note/forum 时间。该项只隔离日期，不用投稿期限、会期或搜索年龄定首次公开。
