# 2023-08-16 Daily：发现与筛选

执行时间 2026-12-16T10:22:42+08:00，只取北京时间 2023-08-15，即 UTC `[2023-08-14T16:00:00Z, 2023-08-15T16:00:00Z)`。无已验收当日正文或既有候选可继承；不恢复其他日期，不扫描周源。

## arXiv 官方依据与停止点

[同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[8 月延期原公告](https://blog.arxiv.org/2023/08/08/attention-submitters-mailing-deferred-august-17th-2023/)；[CS 榜 CDX 日切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org/list/cs/new&from=20230814&to=20230816&output=json&filter=statuscode:200&fl=timestamp,digest)。[08-15 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new) 1–848/848 单页，三段同标 08-15；只按目标主题提取。IP-Adapter 论文与后续制品分开。

v1 支持：IP-Adapter #198 提交 08-13 08:34:51Z、[登记 08-15 01:54:54Z](https://api.datacite.org/dois/10.48550/arXiv.2308.06721)；InsTag #352 提交 08-14 11:16:28Z、[登记 08-15 02:03:05Z](https://api.datacite.org/dois/10.48550/arXiv.2308.07074)。最早公告 08-15 00:00Z，时程与落窗原榜一致。InsTag 另有 v2 提交 08-15 07:37:32Z（不可当公告）；v2 位于次批 Replacements #483，修订由对应日单独查。

## 具名筛选及复核样本

- 拟入 #198 IP-Adapter、#352 InsTag、OpenAI 官方政策迭代。代表排除 [#275 GIT-Mol](https://arxiv.org/abs/2308.06911v1)：完整摘要的机制和评估均针对分子科学，现阶段不借通用多模态映射改变范围。Anthropic [SKT 合作](https://www.anthropic.com/news/skt-partnership-announcement)只给计划中的行业微调/专家反馈，没有方法或对照。
- 还需核 #28、#41、#44、#102、#113、#145、#211、#276、#337、#372、#399、#450 的题摘与作者制品，不由宽榜数量估算候选。#774 Guided Generation、#762 MMBench 等同批修订只核实际差异，不按原标题重复评分。关于纠错和安全迹象，只保留防御性判断和证据位置，不转述可复用的攻击步骤。

### AutoMQM 具名核验

- [08-15 CS 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new) New #436 对应 [2308.07286v1](https://arxiv.org/abs/2308.07286v1)，提交 08-14 17:17:21Z，按同期规则早界 08-15 00:00Z；[同 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.07286)为 `arxiv.content/findable`，08-15 02:07:59Z。两界同北京日，记录不冒充实际公告时分秒。[Google Research 目录](https://research.google/pubs/the-devil-is-in-the-errors-leveraging-large-language-models-for-fine-grained-machine-translation-evaluation/)与 [WMT 2023 正式稿](https://aclanthology.org/2023.wmt-1.100/)同家族，后者出版月为 12 月；不当早稿或第二个本窗事件。
- 本轮只核 [v1 §§4–6／Tables 5–6／Appendix A](https://arxiv.org/html/2308.07286v1#S6)，停止在直接分与按错段汇总的同模型对照、示例数据与测试人工参照、词位覆盖定义及模型/语言对反侧。准入不是翻译任务本身，而是把评分改成可验的诊断产物后，分段相关与定位错误可朝不同方向变化。未复现或核实部署开销；已有 Ch66 章节分责，不写 Books。只作 #436 具名补检，不代表清完其余原榜条目。

## 机构和按需入口

实际启用正文 §2 的入口：OpenAI RSS 按 `pubDate` 转北京时间比较半开区间；Seed 接口以 `x-tt-locale: US` 取得 `total=11, has_more=false`；Meta 仅读出版第 25 页同窗附近条目。GitHub REST 403 改用公开 GitHub HTML 的 commitGroups，依据 `committedDate` 过滤显示时区，后续以有日期的发布／合入确认公开事件。OpenAI RSS 的该事件 08-15 15:00+08:00，官方页日期为 08-15。IP-Adapter [作者发布日志](https://github.com/tencent-ailab/IP-Adapter#release)载 08-16 才发布代码和权重；这是 arXiv 具名制品去重，不查询暂停的腾讯混元来源。

从[报告 §5](../../16/README.md#5-缺口与下一步)继续。

- [Qwen #184](https://github.com/QwenLM/Qwen/pull/184#event-10093435733) 与 [#185](https://github.com/QwenLM/Qwen/pull/185#event-10095525223) 的主线确版事件均为北京 08-15。前者 [patch](https://github.com/QwenLM/Qwen/pull/184.patch) 不只更新 README，也加 `evaluate_cmmlu.py`，待核对照、prompt 预算和标签读出是否有长期新增证据。后者 [两步 patch](https://github.com/QwenLM/Qwen/pull/185.patch) 中早期将选项索引改成末 token，但合并前撤销该索引改动；最终保留 zero-shot 缺省前缀由列表改为空串。不可由标题宣称选项打分规则变更或表格分数已重算；对执行条件的纠错仍须独立覆盖。 [#195](https://github.com/QwenLM/Qwen/pull/195#event-10095470380) 本窗合入 ReAct 示例，需对照既有 demo 能力而非把所有工具脚手架当新 Agent 机制。
- [llama.cpp #2616](https://github.com/ggml-org/llama.cpp/pull/2616#event-10092083498) 08-14 22:14:15Z（北京 08-15），为 schema-to-grammar 模块请求的路由/资源交付修订，不重记前一窗的转换能力；待复核其可部署影响与关联 release。

## 评测纠错与制品停止点

- 本轮作者实读 [#185 两步 patch](https://github.com/QwenLM/Qwen/pull/185.patch) 并回到 `677180a` 确版文件，确认最后只改 C-Eval 零样本前缀类型，标签末 token 的临时选择未保留。[同提交 CMMLU](https://github.com/QwenLM/Qwen/blob/677180a65340c11f0ee9c9d44bfee7adb17a4352/eval/evaluate_cmmlu.py#L83)和 [MMLU](https://github.com/QwenLM/Qwen/blob/677180a65340c11f0ee9c9d44bfee7adb17a4352/eval/evaluate_mmlu.py#L95)零样本仍走列表前缀接题干字符串；共同缺陷只扩到这两个同族脚本。三份 CLI 实际都指定五样本，C-Eval/CMMLU 使用不带空格的标签，MMLU 使用带前导空格的标签；不能把同形前缀错误扩大到已测五样本，也不把跨脚本标签做成统一 token 语义。没有重算原榜分或运行评测。
- #184 增加 CMMLU 脚本、数据入口及作者五样本结果，未新增不同的可移植评价协议；并入上述纠错的受影响集合，不另计发布。#195 以 [新脚本和原 ReAct 提示](https://github.com/QwenLM/Qwen/pull/195/files)做展示；旧 notebook 已展示相同工具循环，不以脚手架新增文件推断 Agent 新机制。其余窗口内提交为上述 PR 子提交或 README，停止该主线切片。
- `master-3ebb009` 的 [确版 release](https://github.com/ggml-org/llama.cpp/releases/tag/master-3ebb009) 实际发布于 08-14 22:49:33Z，较合入晚且仍在同一北京时间窗。原 #2616 补丁只把已有编译内嵌 JavaScript 注册到缺静态资源时的 GET 路径，不证明新增 schema 表达能力或真实服务器验收。余一条 Wikitext 下载 helper 不改推理机制，本切片停止。

## 第三批具名原件：独立准入与排除

按 [08-15 CS 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new)复算：下列六项在 New，MMBench 在 Replacement。只复核这七项，不重扫宽榜。「建议纳入」是交作者的处置，不表示已入 §3 或已做整日验收。

- **#28 Mirror Diffusion，建议窄收，Ch24 仅报告。** [v1 §§2.3、3.1–3.3，Alg. 1–2](https://arxiv.org/pdf/2308.06342v1)不是每步硬投影：把受限数据用 Legendre 型镜像映射送到对偶欧氏坐标，在那里加噪、学 score、解反向过程，最后用对应逆映射返回约束域。负熵的 simplex 例与先前 [SSD-LM](https://arxiv.org/abs/2210.17432) 的 logit/softmax 路径相似，不把 softmax 或离散文本扩散写成本稿首创。只收「训练/求解的状态与合法读出用同一映射对接」的构造；负熵取单纯形内点，边界 one-hot 的对数须用有限 logit 表示处理，末端 softmax 只给归一概率、不是离散样本。本文给应用构造而非训练/墙钟对照；支持合法不证明学到目标密度、有效离散联合分布或任意约束都可用。
- **#41 ZYN，建议窄收新实证，Ch31 仅报告。** [v1 §§3、4.1.1 / Fig. 2](https://arxiv.org/pdf/2308.06385v1)对每份输出独立问绝对属性，用固定 critic 的 Yes/No 二项相对概率或缩放后的分数驱动 PPO；不是在两个候选输出中选优，也不是对全词表的校准概率。该接口和 PPO 情感示例已见于 [08-14 15:44:25Z 公开 PushEvent](https://data.gharchive.org/2023-08-14-15.json.gz)（`31106527973`）的[固定 README](https://raw.githubusercontent.com/vicgalle/zero-shot-reward-models/4937bd45085ea3296824b5a75ad53aec70ae055e/README.md)，早于左界；不重报接口首发。论文新增可采用证据是 64 个 IMDB 短前缀上，另一个微调情感分类器给 GPT-2 的平均正向分从 0.59 到 0.99、GPT-Neo-1.3B 从 0.61 到 0.99。这不是人偏好准确率；任意属性 Table 1 主要由原 critic 自评，问题措辞、奖励缩放、抽样人口和 PPO 成本不可省略。未见早期公开树有这份论文正文或该独立评分表。
- **#102 Three Ways of Using LLMs to Evaluate Chat，建议窄收分层反例，Ch66 已有原则。** [v1 §§4.3、5 / Tables 2–3](https://arxiv.org/pdf/2308.06502v1)的检索 few-shot 系统总体平均 Spearman 0.4190，胜过作者的简单提示 0.0807 和 FFN 0.1742，低于赛道最优 0.4890。不能归因为只增加检索：系统还换了提示/模型调用。更可采用的是 Relevance 一列：全测试集 0.361，ChatGPT 来源内 0.060，DSTC10Persona 来源内 0.968，后者不是新的普遍能力估计。分来源的总体相关与同来源内排序不是同一个验收对象；无等资源对照，不外推为检索通用增益。[07-28 08:30:06Z 的公开树](https://github.com/oplatek/chateval-llm/tree/807ebeeb812ab24df13d8cbb8fde24ac188bef7a)（[原始事件档](https://data.gharchive.org/2023-07-28-8.json.gz)，`30737049696`）已有代码和三套提交 CSV，树中无论文，不把实现或竞赛提交当新，也不把[九月正式稿](https://aclanthology.org/2023.dstc-1.14/)当早于 arXiv 的正文。
- **#113 SLoRA，建议窄收，Ch30 仅报告。** [v1 §§4.1–4.2、6.2–6.3，Alg. 4 / Tables 2–4](https://arxiv.org/html/2308.06522v1#S4.SS2)：服务端先给所有客户端共享数据无关稀疏 mask，聚合的第一阶段更新不因不同 mask 求并而增密；再对聚合的 task delta 做截断 SVD 来初始化第二阶段 LoRA，而非仅提高 rank 或将主干权重分解。20News/ALBERT、模拟 pathological non-IID，Table 4 同为作者记账的 9.95 Gbit，SLoRA 58.6±1、LoRA 56.5±1.2、只做 sparse fine-tuning 57.6±0.3；完整微调 58.17±4 用 174 Gbit。阶段一仍用 10% 更新密度，末阶段可训 0.14M/11.7M 不能回填前段；Table 3 的 SVD 一次约 15.4 s，轮数与总 bytes 是不同门槛。不声称统计等价、真实异构网络可交付或任何大模型节省 90%。
- **#145 VisIT-Bench，建议窄收评价对照，Ch66 已有原则。** [v1 §§2.2、4.2–4.3 / Fig. 9、Tables 2–4](https://arxiv.org/pdf/2308.06595v1#page=10)把人工核过的参考答案与只给文本描述的 pairwise judge 分开。比对的是 690 个双方均为模型生成的 pair、每对五人，93% 只来自 336 个五人一致的子集；GPT-4 的平局约占 10–15%，强制二选一时随机打破，版本亦混用。给 judge 参考答案在这项对照里略差；七模型排序一致不等绝对胜率或事实正确，作者也报告自动评测对参考的胜率普遍低于人评。采用「参考存在不等于必须喂评分器，judge 的模态与参照和人比分层验收」，不把 caption 或人验后参考写成所有图像事实的真值。
- **#450 Platypus，排除为既公开制品的配方与榜单汇总。** [作者发布日志](https://github.com/arielnlee/Platypus#readme)明列 08-11 论文/项目页、08-13 合作模型接口；[公开推送](https://data.gharchive.org/2023-08-13-17.json.gz) `31086040015` 为 08-13 17:00:38Z，[数据集](https://huggingface.co/datasets/garage-bAInd/Open-Platypus)和 [70B 卡](https://huggingface.co/garage-bAInd/Platypus2-70B-instruct)的 Hub 记录分别在 08-03/08-04 创建（创建字段本身不证明公开）。旧 push head 的文件现在返回 404，不声称已对齐 08-11 论文逐字。arXiv v1 [§§2.2–3 / Tables 2–4](https://arxiv.org/html/2308.07317v1)用相似度超过 0.8 提取跨 benchmark 人审样本，同时给出真重复、灰区、相似但任务不同的例子；内部去重与跨 benchmark 核查不同，三组实际都移除，不是经验证的污染检测器。LoRA 合并、训练数据和基座一起变化，08-10 榜表不是等规模、等预算的消融；本窗未见足以单列的机制或被隔离的设计反证。
- **#762 MMBench v3，建议收重要修订、不重复评分，Ch66 已有覆盖。** [v2](https://arxiv.org/html/2307.06281v2) 已有选项轮换全对才计分的 CircularEval、GPT 选项提取和两种评价口径；本窗 v3 由原榜 Replacement 与 [版本史](https://arxiv.org/abs/2307.06281v3)共同定版，08-13 提交时间不当公告。正文 v2/v3 对读显示 [v3 Appendix C / Fig. 7](https://arxiv.org/html/2307.06281v3#A3)新增 Bard 与 Shikra、Otter-I 的共同过滤比较：1,798 道 test 题去掉 Bard 拒答项及四种涉及人类的能力类，剩 1,226 道、16 个叶能力。移除的 572 道不是 Bard 拒答计数；Bard 的 51% 只属于这个共同过滤子集。相同子集便于比较可回答部分，却系统性排除了部分输入和能力，不能当整榜结果或安全正确性证明。[Ch66 已区分全请求和可评子集、拒答与内容分数](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#异质偏好先保留切片再决定聚合组合或主动选模)，不改书。

## 非架构机构入口：可证明的停止点

### 后续具名差额

- 出版目录不代论文时间：New #381 CTP/#426 EasyEdit、Cross-list #491 SpeechX 的原榜分组与 [381 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.07146)、[426 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.07269)、[491 DOI](https://api.datacite.org/dois/10.48550/arXiv.2308.06873)的 arXiv findable 登记 `08-15 02:04:44 / 02:07:35 / 01:58:27Z` 日期一致。#426 七月项目发布不重报，保新评测分项；#491 有较早的作者页信号，见下方独立保留；#381 后出 ICCV 正式稿不是首发。
- #769 [SEED v1](https://arxiv.org/html/2307.08041v1#S3)→[v2](https://arxiv.org/html/2307.08041v2#S3) 的 Table 3 保留实际列标签更正；用原榜 Replacement 和版本史对应。#795 [SKiC v1](https://arxiv.org/html/2308.00304v1)→[v2](https://arxiv.org/html/2308.00304v2#A1) 的追加 Llama 2 对照明确不同于原提示。#827 [v1 PDF](https://arxiv.org/pdf/2308.04711v1)和[v2 PDF](https://arxiv.org/pdf/2308.04711v2)各 27 页，PDFKit 抽取逐页文字仅首面版本印不同，8 张表、参考流程与正文一致；无证据支持实质修订，不从文本对比推图像或附件逐字同版。
- Moonshot 恢复：向 [CDX](https://web.archive.org/cdx/search/cdx?url=www.moonshot.cn&matchType=exact&from=20230814&to=20230816&filter=statuscode%3A200&output=json)精确查询四个可识别入口 `www.moonshot.cn/`、`platform.kimi.com/blog`、`moonshotai.github.io/`、`kimi.moonshot.cn/`，均返回 HTTP 200 和空快照列表。主线分支切片已在 §2，不把现行目录或缺档当没有发布；取得具名同期技术稿或上述入口的原回放才重开。

- **Anthropic：** [Alignment 月段](https://alignment.anthropic.com/#august-2023)读到 July → August → October；August 的两张技术条目是 [08-08 原论文说明](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)与[同日概述](https://www.anthropic.com/research/influence-functions)，同一家族且窗外。[08-15 SKT 官方公告](https://www.anthropic.com/news/skt-partnership-announcement)是商业合作/投资及拟作的行业微调，没有同期训练协议、数据或评价，只留来源。当前 Research 落地非 2023 每日档；留公司全研究覆盖保留，只有新增可定日的作者研究、同期可复查索引或确版出版事件才重开。
- **Google / DeepMind：** 实取 Google Research [八月第 1 页](https://research.google/blog/2023/08/)至 [第 2 页](https://research.google/blog/2023/08/?page=2)：第一页从 08-31 到 08-15，第二页是 08-09、08-08、08-03；08-15 的 [STUDY](https://research.google/blog/study-socially-aware-temporally-causal-decoder-recommender-systems/)是学生阅读推荐。另对到原榜 Replacement #741：[六月 v1](https://arxiv.org/html/2306.07946v1)已有跨同组用户只读更早事件的 attention mask，[当窗 v2](https://arxiv.org/html/2306.07946v2)重整章节与表图说明，逐一比 11 个表体相同；没看到改变该推荐结论的当窗新机制，不另收。现行 [Google Publications](https://research.google/pubs/)展示 2023 年筛选数量而非日级索引，[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)虽 HTTP 200、未得到可按本窗日标核实的历史切片。只关闭 Google 博客和 #741，不外推到两家出版目录；同窗带实际发布日期的出版切片或具名作者稿才重开。
- **ByteDance Seed：** [论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US`，`page_token=0,count=20` 正倒两序取得同一组 11 个 Article ID，无续页（`has_more=false,next_page_token=""`）。北京日最邻为 PolyVoice 06-13 与 MagicEdit 08-28，本窗 0 个**现行目录条目**；[博客类型 2 同年查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=20&page_token=0&order_desc=true) `total=0,has_more=false`，另以类型 2 不限年份取两条现行博客并见 `has_more=true`，排除把错误类型/空响应当覆盖。不能用空博客年切片保证当年没有技术发布；只在同期博客存档或具名定日作者原件出现时重开。
- **其余可见切片：** [DeepSeek 作者模型创建顺序](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)现最早两项为 10-23 与 10-28，不是最早公开日期，也不补八月研究档；[智谱 Research](https://www.zhipuai.cn/zh/research)可见，[ChatGLM2-6B 当前主分支制品史](https://huggingface.co/api/models/THUDM/chatglm2-6b/commits/main)实返 50 条、横跨目标日，半开窗无提交，只限该制品。Kimi [博客](https://platform.kimi.com/blog)及[早期官网仓](https://github.com/MoonshotAI/moonshotai.github.io)、[文心技术博客](https://ernie.baidu.com/blog/zh/)和 [MiniMax 中文](https://www.minimax.cn/blog)/[英文](https://www.minimax.io/blog)现行入口可读但本次未恢复同期带日原件，不能代替公司历史档；仅遇同期作者公告、同窗 archive 或确版发布工件才重开对应切片。OpenAI、FAIR 复用上方与日报已有入口口径，不把邻日或制品创建并入本窗。混元未访问，不计零命中。

## 08-16 原榜窄主题补检

- **窗口与停止点。** 2026-12-16 北京时间，仍取 2023-08-15 自然日。实解析 [CS 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new) Tue 15 Aug 三栏 New #1–450、Cross #451–514、Replacement #515–848。只在模型训练与 in-context 适配、具身规划和状态、条件生成、可验证评估，以及 GPU／内存／编译／通信这些主题交集内处理；使用标签与题名找线索，定点读 25 个家族的题摘或确版，未逐篇读 848 行，不重启已审候选。SpeechX 由主线程处理归属、原日报日期不动。
- **分类补线索。** 当窗附近的独立 `/list/<分类>/new`（08-15～16：CL/LG/AI、DC/AR/PL、CV/RO、IR/MA）及 `/recent`（08-15～17：DC/AR/CV/RO/IR/MA/OS/PF）精确 CDX 返回空数组，不记零论文。当前官方八月月榜只与历史 CS ID 求交：[DC 首 50](https://arxiv.org/list/cs.DC/2023-08?skip=0&show=50)终点 .08002、[PL 首 50](https://arxiv.org/list/cs.PL/2023-08?skip=0&show=50)到月后段、[IR](https://arxiv.org/list/cs.IR/2023-08?skip=50&show=50)看到 skip=100 已过 ID 区间、[RO](https://arxiv.org/list/cs.RO/2023-08?skip=150&show=50)看到 skip=200 已过区间；较早页只对交集查漏。由此实查 #2/#236/#262/#817/#838。月榜、近邻及版史提交不代 08-15 公开日期；未恢复的独立日组是归档边界，不需扫描整月或 Catchup。

### 建议进入独立准入的九项

以下是作者侧定点取证和贡献建议，不是日报入选或 Books 签字。前三个 Replacement 都只收相对旧版的差额，不重复评分。

| 原榜和当窗版本 | 原件核点、用途比较与限制 |
| --- | --- |
| [New #2 DynamicFL v1](https://arxiv.org/pdf/2308.06267v1) | §§III–IV/Tables I–II 将带宽预测和跨轮客户端选择纳入统计效用与完成时间，而非按上轮最快者长驻；消融中去预测和去长程选择对不同模型组的 wall-clock 影响不一。作者 Oort 对照及 trace/边缘客户端、训练负载限定可比性；不把仿真调度或小模型结果当 GPU 集体通信证据。候选路由：FL 通信与客户端资源选择。 |
| [New #42 LLM-DP v1](https://arxiv.org/pdf/2308.06391v1) | §§4–5/Table 1：LLM 产目标与可能世界状态，PDDL solver 只在给定谓词/已知动作内规划，观测更新后再求解。LLM 猜测状态与随机分支总成功率均约 .96，作者 LLM token 633k vs 67k，故不能把相对 ReAct 的收益归给 LLM 采样；ReAct 无同一领域文件。七月 [固定仓库树](https://github.com/itl-ed/llm-dp/tree/cca8c6b7da89a381991bde58255d4139fabf7233)有更早的实现线索，Git 提交不是公开钟；只拟收 v1 表 1 的分支反例，不重报通用规划接口。 |
| [New #191 LAW-Diffusion v1](https://arxiv.org/pdf/2308.06713v1) | §§3.2–3.3、4.4/T3；有位置的跨物体关系读口与去位置分支、不同 guidance 时程可区分。VG 128×128 的 5→1 IS 18.24，但 3→1 的三路 SRS 全更高，作者最终选后者；只支持该质量/关系取舍，不把预训练关系判分器当场景真值或宣称任意区域保真。Ch24 条件读入，不与根据文本生成粗布局混记。 |
| [New #236 Manipulator Primitive v1](https://arxiv.org/pdf/2308.06810v1) | 方法与 T2 在 30 个日常操控任务上检查语言到任务坐标/位置与力控制参数的语义；GPT-4 五样本 0.83、Llama-2-70B 0.13，各模型零样本 0。能输出统一格式仍会选错控制类型或方向，且 GPT-3.5 从三到五样本 0.70→0.67；不把人工判参数当机器执行或安全验证。Ch26 只留动作接口的独立验收证据，不采可执行参数。 |
| [New #416 CPEM/CAPEAM v1](https://arxiv.org/pdf/2308.07241v1) | §§3–4/Tables 1–3：计划条件读以往动作，环境记忆另写已移动对象和空间状态；移除记忆的 test-unseen SR 46.11→41.66（CP 保留），不把括号内 PLW 当原 SR。六月 [ECLAIR 竞赛结果](https://bhkim94.github.io/)是作者证实的模板动作变体，不重计获奖；目前拟收 v1 对两分支及无模板方案的定点对照，不据排行榜签真机泛化。 |
| [New #427 DP2O v1](https://arxiv.org/pdf/2308.07272v1) | §3、T2–4 将生成候选、筛候选与条件于样本选择候选拆开，学选择器不是更新底座权重。T4 SST-2 随机 92.13→RL 94.03，MR 相似度基线 88.60→89.07；T2 MR 的多轮生成 85.69 反低于 Prompt Examples 88.43。候选合成、筛选、政策训练均付费，不能把可训练占比或少标注等同端到端低成本。 |
| [Replacement #714 SCoT v2](https://arxiv.org/html/2305.06599v2#S4) | [v1 TIP](https://arxiv.org/pdf/2305.06599v1)已有 sketch→code、Pass@k 和人评；v2 将顺序/分支/循环明确作自然语言中间结构，并加 RQ3/4 的样例和结构消融。T4 固定 ChatGPT/HumanEval，完整 60.64、去 basic structures 55.67、去 IO 59.65、CoT 53.29，均 Pass@1。提示文本仍随消融改变，不授形式校验或生产正确率。 |
| [Replacement #760 检索验证 v2](https://arxiv.org/pdf/2307.03987v2) | [v1](https://arxiv.org/pdf/2307.03987v1)已经有置信信号、外部核证、修订及 GPT-3.5 47.5→14.5%。v2 §4/Fig.9 新增 Vicuna-13B（10 个话题、50 句）56→18%；Fig.10 50 道 HotpotQA bridge 上直接检索 38% 错误、逐步方案 26%。额外检索、生成、修订与人审未等预算；不签任意事实或因果归因。 |
| [Replacement #830 BSG v2](https://arxiv.org/html/2308.04758v2#S4.SS1) | [v1 T1](https://arxiv.org/html/2308.04758v1#S4.SS1) 的 LANA 行被 v2 补齐和更换，Ours 数值未变，§4.1 也把 test-unseen 参照改称 baseline。新表 test-unseen RGSPL：LANA 22.85、Ours 22.34，因此不能照抄“所有指标均最高”。只收评价基线纠错，不重报 BEV 导航机制或断言作者重跑了全部系统。 |

### 不另入与后续边界

- **New 排除六项。** [#50](https://arxiv.org/pdf/2308.06410v1)是 Metalift→Gemmini 的接入演示，没有把语言模型编译成本或设计退化隔离出来；[#74](https://arxiv.org/pdf/2308.06449v1) 的 PIM 指令合同明确限预写定权重的 CNN/MLP，没有生成状态或可迁移工作负载对照；[#135](https://arxiv.org/pdf/2308.06571v1) 的 1.7B 制品[三月已公开](https://huggingface.co/ali-vilab/text-to-video-ms-1.7b/commits/main)，T1 汇编各模型三种指标且缺列，不见支撑时空部件净效应的对照，不重计架构或把缺值并成胜出；[#234](https://arxiv.org/pdf/2308.06806v1)的期限调度对比测边缘节点 warm/cold 图像容器，不建立模型批处理/KV 对照；[#262](https://arxiv.org/pdf/2308.06885v1)的离线重加权追线上推荐排序，收益以专用点击/物品热门度计，不作 LLM 评价有效性；[#364](https://arxiv.org/abs/2308.07107v1)是重写/召回/重排/reader 的综述分工，无独立机制验证。
- **Replacement 排除十项。** [#589 v2](https://arxiv.org/pdf/2210.03821v2) 重排方法和实验，政策改进、轨迹数和模型族对照在 [v1](https://arxiv.org/pdf/2210.03821v1) 已有；[#622 v2](https://arxiv.org/pdf/2212.05271v2) 与 [v1](https://arxiv.org/pdf/2212.05271v1) 的 GPU 时/频分批、T4 设备与时间对照已存在，差额以排版/出版说明为主；[#721 v2](https://arxiv.org/pdf/2305.11095v2) 与 [v1](https://arxiv.org/pdf/2305.11095v1) 的三类提示、T4/T5 的主比较及翻译词汇限制已存在，不再收；[#802 v2](https://arxiv.org/pdf/2308.01776v2) 改题名并非正文新设纠错工况；[#803 v2](https://arxiv.org/pdf/2308.01861v2)只见首面作者联络/版戳和排版；[#817 v2](https://arxiv.org/pdf/2308.03930v2)和 [#838 v2](https://arxiv.org/pdf/2308.05379v2) 逐页抽取只见首面版戳/断行，不重计 MPI 或搜索行为；[#829 v2/v3](https://arxiv.org/html/2308.04733v3)规范化正文 token 相同；[#836 v2](https://arxiv.org/html/2308.05095v2)与 [v1](https://arxiv.org/html/2308.05095v1) 的正文表项不变，主要是参考文献和附录说明措辞；[#844 v2](https://arxiv.org/pdf/2308.06053v2) 同 [v1](https://arxiv.org/pdf/2308.06053v1) 只见首面版戳，不能把后续 v3/v4 变化倒填。
- **现在的状态。** 限定主题的入口、月榜交集与这批具名判定已到发现停止点，不再逐行扩 CS 原榜。实质传播给非作者的最小范围是上表 9 项；#42/#416 只核所采新对照是否已见于更早正式原件，不能用仓库时钟/竞赛名次替代。独立准入、通过项的日报合入与相应验收仍是普通工作，不能把来源发现停止写成日级完成；独立分类日组缺件仅以含 08-15 公告页头及页界的回放重开。未访问混元、未用 Catchup、不改日报及已有日期。
- **确切恢复查询：** 08-14～17 的 [CDX 原查询](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20230814&to=20230817&output=json&filter=statuscode:200&fl=timestamp,original)逐一改 `url` 为 `research.google/pubs/`、`www.deepseek.com/`、`www.zhipuai.cn/zh/research`、`www.minimax.io/blog`、`www.minimaxi.com/blog`、`api.minimax.chat/`、`ernie.baidu.com/blog/zh/`，七个均为 HTTP 200 空数组。只支持这些入口的外部档案缺口，不转换为空发布。

## SpeechX 冻结候选与首公开疑点

| 材料 | 原候选日期（不调整） | 原审阅及隔离状态 |
| --- | --- | --- |
| [SpeechX v1](https://arxiv.org/html/2308.06873v1) | 2023-08-15 | 原榜 Cross-list #491；原评为 `2 + 2 + 2 = 6`，标准审阅，未写 Books。归属疑点出现后只保留原记录，不计正面候选。 |

原审阅 v1 §§III、V Tables II–IV：采用 VALL-E 初始化的 SpeechX 降噪 WER 2.48 低于 DCCRN 6.39，但 DNSMOS 3.05 低于 3.25、PESQ 2.24 低于 3.52；不由统一任务配方推全部指标、实时播放或身份保证。有效技术审阅不替代日期确认。Euler 独立读取的[微软页面](https://www.microsoft.com/en-us/research/publication/speechx-neural-codec-language-model-as-a-versatile-speech-transformer/)源码另有 `datePublished=2023-08-14T00:10:42Z`，[现链接 PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/08/Audio_Transformation__X_-64d97d5dab99b.pdf)第 2–10 页抽取文本与 arXiv v1 一致；同期页面与 PDF 回放未取到，不能以现有绑定倒推当日已经公开。只用可绑定同一正文的同期作者页、附件回放或作者发布事件定点重开，不改旧行、不移到其它日报。

## 九条补检的作者处置

- **落窗与停止点：** Archimedes 仅处理 Euler 交接的 9 条。复算 [08-15 CS 原榜](https://web.archive.org/web/20230815060528id_/https://arxiv.org/list/cs/new) 的现有回放字节，SHA-256 `044eff89a10b5e00c980bae187fc7623c72dd34289a140b0c46dec9cb8f6f11b`，三栏同标 Tue 15 Aug；只定位 #2/#42/#191/#236/#416/#427 与 #714/#760/#830。六个 New 的 v1 来自原榜和版史；同 DOI `arxiv.content/findable` 登记分别为 08-15 `01:44:28`、`01:47:20`、`01:54:43`、`01:57:01`、`02:06:54`、`02:07:39Z`，仅作交叉支持。[#2 版史](https://arxiv.org/abs/2308.06267v1)是 07-16 提交，[同 ID 登记](https://api.datacite.org/dois/10.48550/arXiv.2308.06267)较晚，不能用日程联合约束替代 08-15 直接原榜，更不把提交写成七月公开；未发现早于本窗的同内容一手正文。三条 Replace 结合各自确版史固定 v2，不用提交日代公告；不重新评分。旧日期、SpeechX 隔离、每日来源既有覆盖和暂停范围均不动。
- **早工件不计新方法：** #42 的[作者主分支活动](https://github.com/itl-ed/llm-dp/activity?sort=ASC)将七月固定树 `cca8c6b7da89a381991bde58255d4139fabf7233` 绑定到 07-20 17:00:15Z 的 push；[树与 README](https://github.com/itl-ed/llm-dp/tree/cca8c6b7da89a381991bde58255d4139fabf7233)有采样/回退及领域接口，未见论文或 Table 1 结果，仓库活动不代正文首公开。#416 [六月官方赛页](https://askforalfred.com/EAI23/)只给 ECLAIR 的合计与榜成绩，胜方详细报告按规则为私交；[另一个具名 workshop 日程](https://la4ira.github.io/schedule.html)为 08-28，不是六月同稿。现可采用的本窗增量是 v1 非模板设置下的两分支消融；不重收获奖或假设竞赛从未讲过此机制。
- **相对初筛的取舍：** 九项均以窄命题入 §3/§4，不把相关主题当单独准入。#2 只采 trace 设定中的选择/冻结权衡，不引用跨终点倍率；#42 只采固定领域内的采样反侧；#191 只采位置读口与质量/关系取舍；#236 只收静态评价；#416 只采非模板消融。#427 更正 Table 2 列：88.43 是 CR，MR 是 83.23→85.69；以 Table 7 的跨底座 MR 反退为反侧，保 Eq. (5) 多提示加权成本。#714 只收新消融和示例对照（60.64 已见 v1）；#760 只收 §4 新三组的不同人口；#830 只收 v2 更换 LANA 参照后的分项排序，不推重跑。书稿均不改，具体 owner 和不增写理由见日报证据段。
- **独立交接：** Euler 只需 [新增九段及同标题同链接的候选表](../../16/README.md#4-证据与知识整合)，复点 #2 的配置/终点口径、#42/#416 的早工件边界、#427 的列名与多次读出，以及三条 v1→v2 的实际差额。此处仅是作者侧处置，未签 §6；不重审已有证据，不扩大到 848 行、其他日报或共享 Books。
