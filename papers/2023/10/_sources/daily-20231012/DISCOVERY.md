# 2023-10-12 Daily：发现、归属与独立校准入口

对应[日报](../../12/README.md)。当前对话只负责这一天的作者阶段；来源窗为北京时间 2023-10-11（UTC `[2023-10-10T16:00:00Z, 2023-10-11T16:00:00Z)`）。启动时无本日 README、同日来源记录或既有校准；只定点检查 10-11/13 是否已有同一家族归属，不重做两日。未访问暂停的混元、Weekly 或 Catchup。

以下首轮查询保留作历史记录。后续已取到 Qwen 四个官方模型仓的提交 diff 与 Seed 当前 2023 论文切片；见[独立回执的机构范围](CALIBRATION-PASCAL.md#机构可复用回执)及[作者修订交接](AUTHOR-FOLLOWUP.md)，不再把已取得的切片列为待查。

## arXiv 日期与实际覆盖

- [同期官方公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：纽约时间 10-09 14:00 EDT 到 10-10 14:00 EDT 之间提交的 v1，最早可在 10-10 20:00 EDT 公告，即 10-11 00:00Z / 北京 08:00。同期假期表没有 10-09，不擅自把正常周一批次延迟。下表每篇的 exact v1 Submission History 与同 DOI 的 `arxiv.content/findable` 登记记录结合，最早和最晚界均落北京 10-11；登记不是公告秒，也不替代对具体窗前原件的去重。
- [DataCite 日期检索](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A%20AND%20registered%3A%5B2023-10-10T16%3A00%3A00Z%20TO%202023-10-11T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 实取 `meta.total=917`，无下一页；筛 subjects 中 arXiv 类别 `cs.CL/LG/AI/DC/CV/RO/AR/PL/OS/PF/IR/MA` 后 352 个登记 ID。用架构/训练、长上下文/检索、GPU/内存/通信、视觉生成/动作、Agent/评价五组合并同义词查漏、浏览边界标题；352 不是公告篇数、候选数或逐篇审阅清单。日期具争议但不影响明确排除的题目不逐项补取登记。
- [同期 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20231010&to=20231013&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal) 聚合榜只返回 10-13 快照，实际回放页首为 Fri 13 Oct；12 个目标分类 exact `/new` 未找到 10-11 快照，只有 cs.AI 的 10-10 06:06Z 邻日捕获。另查 stat.ML、rss.arxiv.org/rss/cs 与 export.arxiv.org/list/cs/new 无当日回放。只声称已恢复具名 v1 的时段，不声称恢复当日 New/Cross/Replace 原列表、组别或数量。
- [官方 OAI 查漏](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2023-10-11&until=2023-10-11&metadataPrefix=arXivRaw&set=cs) 实取 433 条，响应无 resumption token。只筛项目主题中的旧 ID 和前后版本；datestamp 可因其它元数据改变，后续再修也可覆盖旧日，不能用来给 Replace 公告定日或证明周全覆盖。

## 第一批独立准入校准

已在本对话发出供非作者检查；下列只有作者来源与判断，没有独立签名。提交与登记均为 UTC，日期条件同上。

| 原件 | v1 提交（UTC） → DOI 登记（10-11 UTC） | 准入或代表排除 |
| --- | --- | --- |
| [LongLLMLingua](https://arxiv.org/abs/2310.06839v1) | 10-10 17:59:58 → [01:40:46](https://api.datacite.org/dois/10.48550/arxiv.2310.06839) | 以问题改变保留内容和顺序，同预算保留无问题粗筛和替代 ranker 对照。 |
| [Sheared LLaMA](https://arxiv.org/abs/2310.06694v1) | 10-10 15:13:30 → [01:37:22](https://api.datacite.org/dois/10.48550/arxiv.2310.06694) | 目标规则形状和继续预训练分开；单卡吞吐与剪枝后困惑度反向。 |
| [SWE-bench](https://arxiv.org/abs/2310.06770v1) | 10-10 16:47:29 → [01:39:09](https://api.datacite.org/dois/10.48550/arxiv.2310.06770) | 同仓库快照上分别问「补丁能应用、目标行为修复、旧行为不破」，再分检索条件。 |
| [Selective Context](https://arxiv.org/abs/2310.06201v1) | 10-09 23:03:24 → [01:25:36](https://api.datacite.org/dois/10.48550/arxiv.2310.06201) | 自信息抽取与等删除比例随机对照，让长度、保真、任务收益分账。 |
| [Step-Back](https://arxiv.org/abs/2310.06117v1) | 10-09 19:48:55 → [01:23:37](https://api.datacite.org/dois/10.48550/arxiv.2310.06117) | 联合原题与抽象题取信息，固定 PaLM-2L 的 RAG/非 RAG 分支仍有反向表现。 |
| [RLHF 观点稿](https://arxiv.org/abs/2310.06147v1) | 10-09 20:49:42 → [01:24:19](https://api.datacite.org/dois/10.48550/arxiv.2310.06147) | **代表排除。** 完整摘要把 RLHF 对照为逆问题、代理反馈和近 on-policy 稳定；未给改变上述设计决策的新增配对证据，不将其“RLHF 优于 SFT”当经验证范围。与下列实证稿分家。 |

### 同族与第一方公开线索

- [Sheared 作者仓](https://github.com/princeton-nlp/LLM-Shearing) 新闻文字标 `10/10/2023`，同时链接 [作者发布状态](https://twitter.com/xiamengzhou/status/1712102912439226510)，该状态 ID 的时间为 10-11 13:48:38.316Z（北京 21:48），不将无时区 README 或状态 ID 当权重首次公开证明。[Princeton 作者博客](https://princeton-nlp.github.io/sheared-llama/) 为 10-16。此处只收日期已闭合的论文，不另记权重事件。
- [SWE-bench 仓活动](https://github.com/SWE-bench/SWE-bench/activity?ref=main&sort=ASC) 有 10-10/11 标签，但 GitHub 作者或提交时钟不能独立证明当时公开，也没有从中认出更早同正文；[作者原任务说明](https://www.swebench.com/original.html)只标到 2023-10。论坛 [VTF8yNQM66](https://openreview.net/forum?id=VTF8yNQM66) 官方 title-search 的 `odate=2023-10-13T16:17:52.796Z`（北京 10-14），不回填 arXiv 日期。只读普通软件修复的论文方法和聚合结果，不启动执行器或加载实例。
- [Microsoft HF 提交](https://huggingface.co/spaces/microsoft/LLMLingua/commit/2bbba21fbceb734faf384ab0f21dc90e02b8aa7d) 新增 LongLLMLingua 论文链接，未呈现新增实现；[仓内作者讨论](https://github.com/microsoft/LLMLingua/issues/12)显示不能把现版本代码倒推成当天工件。Selective Context 有[作者仓](https://github.com/liyucheng09/Selective_Context)和后发 [EMNLP 原文](https://aclanthology.org/2023.emnlp-main.391/)，不拿现 README 的性能宣传或出版日期代 v1。
- [DeepMind 的 Step-Back 目录卡](https://deepmind.google/research/publications/50274/) 日期写 10-09，目标链接是该 arXiv 家族，摘要的 TimeQA 声称还与 v1 不同；没有同期发布快照能证明当日已公开完整正文。论坛 [3bq3jsvcQ1](https://openreview.net/forum?id=3bq3jsvcQ1) 的公开字段为北京 10-14。保留 arXiv 事件，发现带时点的更早技术正文或表图才定点重判，不能用现代卡片覆盖 v1。

## 第二批日期与证据分支

以下 v1 原摘要逐篇核读。UTC 提交为 10-10，登记为 10-11；准确的版本日期与登记身份规则同首批。

| 原件 | v1 提交 → 登记（UTC） | 作者范围 |
| --- | --- | --- |
| [RLHF generalisation/diversity](https://arxiv.org/abs/2310.06452v1) | 09:25:44 → [01:31:39](https://api.datacite.org/dois/10.48550/arxiv.2310.06452) | SFT、训练策略与在线 BoN 的不同多样性人口；Meta 联合作者结果，不能算两个家族。 |
| [TRACE](https://arxiv.org/abs/2310.06762v1) | 16:38:49 → [01:38:57](https://api.datacite.org/dois/10.48550/arxiv.2310.06762) | 后续任务平均和反向迁移分账。OpenReview [xelrLobW0n](https://openreview.net/forum?id=xelrLobW0n) 是北京 10-14 的已撤会议投稿，不将撤会务副本当 arXiv v1 撤回，也不把该稿当替代证据。 |
| [SynTra](https://arxiv.org/abs/2310.06827v1) | 17:57:00 → [01:40:28](https://api.datacite.org/dois/10.48550/arxiv.2310.06827) | 只按通用检索、文本摘要评估合成监督迁移；保模型×训练接口反例。 |
| [Geometry of Truth](https://arxiv.org/abs/2310.06824v1) | 17:54:39 → [01:40:24](https://api.datacite.org/dois/10.48550/arxiv.2310.06824) | 探针迁移与编辑后判词的变化分开；不把读出当核验真值通道。 |
| [JointNet](https://arxiv.org/abs/2310.06347v1) | 06:32:24 → [01:29:06](https://api.datacite.org/dois/10.48550/arxiv.2310.06347) | 两支同时生成 RGB/密集模态，不只用已知深度作条件。 |
| [LEGO](https://arxiv.org/abs/2310.06389v1) | 07:52:30 → [01:30:09](https://api.datacite.org/dois/10.48550/arxiv.2310.06389) | 保持时间 solver，改每步执行的空间砖块；FLOPs 与墙钟分开。 |
| [ARC](https://arxiv.org/abs/2310.06234v1) | 01:04:15 → [01:26:23](https://api.datacite.org/dois/10.48550/arxiv.2310.06234) | 共用投影，以各层小系数重组；保非单调的容量/质量结果。 |
| [REVO-LION](https://arxiv.org/abs/2310.06594v1) | 13:01:38 → [01:35:02](https://api.datacite.org/dois/10.48550/arxiv.2310.06594) | 训练集到其他集合的迁移矩阵成了选样依据；有同配额与反退。 |
| [Lemur](https://arxiv.org/abs/2310.06830v1) | 17:57:45 → [01:40:33](https://api.datacite.org/dois/10.48550/arxiv.2310.06830) | 只评自然语言和普通代码双任务；略过攻防环境和自动化操作。 |
| [PHD reverse validation](https://arxiv.org/abs/2310.06498v1) | 10:14:59 → [01:32:46](https://api.datacite.org/dois/10.48550/arxiv.2310.06498) | 无外部证据的段落级复问，保压力切片反侧，非事实认证。 |

用 [OpenReview 公共 title search](https://api2.openreview.net/notes/search?term=Sheared%20LLaMA&content=title&limit=5) 定点查同题，Sheared `09iOdaeOzp`、RLHF `PXD3FAVHJT`、JointNet `kv5xE1p3jz`、LEGO `qmXedvwrT1`、Lemur `hNhwSmtXRh` 官方投稿的 `odate` 同为 10-13 16:17:52.796Z。无 `odate` 的引文镜像不作窗前反证。早期渠道只针对具名线索，不证明全球首发。

## 代表排除与第三批处置

- [iTransformer](https://arxiv.org/abs/2310.06625v1) 完整摘要确认调换变量/时序两轴只为多变量数值预测；没有语言、跨模态或通用 foundation 模型的验证，不进当前主线。[CPLCS](https://arxiv.org/abs/2310.06342v1) 是代码检索专用双塔、对比学习和交互组合，未入本批；若有同资源的独立交互消融及验证它改变 RAG 检索/reader 决策，可再判。[decontextualization](https://arxiv.org/abs/2310.06254v1) 仅 few-shot 移植和多域初测，尚无受支持结论区别于上下文重写。[忘记提示的机器人编程](https://arxiv.org/abs/2310.06646v1) 明确是 preliminary prompt tactics，不当作经验证的控制/真实接管机制。[医学 QA 自反思](https://arxiv.org/abs/2310.06271v1) 是项目暂缓的领域应用，不开实例。[LVLM 作构图 evaluator/editor](https://arxiv.org/html/2310.06311v1#S4) §4 的微调对照有 CLIPScore 0.3010→0.3032；编辑分支只有展示案例，没有独立量化对照。同模型的错位识别和停机不等于独立验收，不据微调分转判编辑机制。
- 安全风险标题只判范围，不取操作原件：`2310.06474`、`2310.06387` 的绕过实验，`2310.05960` 的去匿名化，`2310.06150` 的 DNA 生成，以及 `2310.06816` 的内容恢复不进入本日报；不读取、复制或重建相关数据、攻击过程或载荷。
- [C-VQA arXiv v1](https://arxiv.org/html/2310.06627v1#S2.T1) **不列首公开**。[2023-10-03 VLAR](https://wvlar.github.io/iccv23/)有具名 10:00 讲演和录像；[CVF 原 PDF 第 4 页](https://openaccess.thecvf.com/content/ICCV2023W/VLAR/papers/Zhang_What_If_the_TV_Was_Off_Examining_Counterfactual_Reasoning_Abilities_ICCVW_2023_paper.pdf#page=4)实取得同三类反事实问题和 Table 1，同 VisProg 直接上升 40.0→43.0，间接 40.8→18.6，布尔 73.6→31.1；ViperGPT 的 80.6/31.6/27.6 已有且原题为前筛。这不是声称表格逐字相等：InstructBLIP 7B 直接反事实 40.0→38.0，LLaVA 13B 布尔原题 70.0→61.0，未见改变同图反事实机制或边界的配套说明。不搬日期、不重复计。
- [Topic-DPR v1](https://arxiv.org/html/2310.06626v1#S3.T1) 留作代表排除：标题→摘要检索的 arXiv/专利两域，冻 BERT-base 时 MRR@100 91.82/90.29→93.01/91.16；Table 3 的均匀性变化来自完整配置，方法还改变多类别正负样本。该组对照支持窄检索增益，不使用“单 prompt 导致空间坍塌”或“话题轴消融已证”，也无测下游 reader 的证据。只在有配平的文档/采样/编码同一条件的分解和实际读者接口时重开。[`2310.06714v1`](https://arxiv.org/abs/2310.06714v1) 只读范围与防御结论层：任务间记忆差异及多任务微调的缓解信号，不追针对原训练内容的提取方法、数据或例子；未读到可独立采用的防御测量与分母，不收。
- [Motion Memory v1](https://arxiv.org/abs/2310.06198v1) 组合可学检索和三种规划器接口，有明确贡献潜力；[作者同题公开录像](https://www.youtube.com/watch?v=jIXWw5R4w2E)标 09-27，尚未恢复该载荷与确版 30k 场景或 open/closed-box 对照的关系。只在取得同期录像/讲稿的实际实验段、或能确认 v1 独立新增可采用对照时重开，不把后来 ICRA PDF 作为九月对应载荷。
- [PaRO](https://arxiv.org/abs/2310.06003v1) 的组内克隆与跨组通信有实际机制，但 v1 提交 10-09 15:08:32Z 早于纽约周一 14:00；名义下界北京 10-10 08:00，[登记上界](https://api.datacite.org/dois/10.48550/arxiv.2310.06003)是北京 10-11 09:20:57。OAI/Updated 字段不能代历史公告。仅在取得标时的 arXiv 原榜、邮件或同版本作者公开原件、或合同等价界消去跨日时重开。不靠后发 NeurIPS 稿填日期或采用速度数。

| 第三批确版 | v1 提交 → 10-11 登记（UTC） | 采用的区别 |
| --- | --- | --- |
| [FTFT](https://arxiv.org/abs/2310.06588v1) | 10-10 12:53:48 → [01:34:54](https://api.datacite.org/dois/10.48550/arxiv.2310.06588) | 同 main model，换小模型估选样分可省计算，但跨族参考可比随机差、不能保证原域不劣。 |
| [Repeating Text](https://arxiv.org/abs/2310.06408v1) | 10-10 08:24:28 → [01:30:37](https://api.datacite.org/dois/10.48550/arxiv.2310.06408) | 人机相似性和通用语言建模性能可反向，后发 [CoNLL](https://aclanthology.org/2023.conll-1.5/) 是 12 月。 |
| [OptiMUS](https://arxiv.org/abs/2310.06116v1) | 10-09 19:47:03 → [01:23:36](https://api.datacite.org/dois/10.48550/arxiv.2310.06116) | 求解器能跑不等翻译约束准确，弱模型自产测试可反而退步。 |
| [CDF](https://arxiv.org/abs/2310.06450v1) | 10-10 09:20:14 → [01:31:36](https://api.datacite.org/dois/10.48550/arxiv.2310.06450) | 仅报告混合反馈同测量对照，不主张三等难度或最优绑定。 |
| [CodeFuse-13B](https://arxiv.org/abs/2310.06266v1) | 10-10 02:38:44 → [01:27:10](https://api.datacite.org/dois/10.48550/arxiv.2310.06266) | 只收论文的 HumanEval-x 跨语言分项；[许可](https://huggingface.co/codefuse-ai/CodeFuse-13B/blob/8d41a21caee0b79c59bc1b64e00e02164b54b605/MODEL_LICENSE.md)写 09-08 发布，[模型修订史](https://huggingface.co/api/models/codefuse-ai/CodeFuse-13B/commits/main)有 09-12 权重更正、README 更新。[固定 README](https://huggingface.co/codefuse-ai/CodeFuse-13B/raw/00744121fdf8bb0b13bba826ab4065e267b9778f/README.md)已经有训练配方的大方向与 Python 37.1%（beam size 3），未见 v1 Table 4 的并列语言和 C++ 反退，不再认权重、基础配方或 headline 数为新。 |

CDF [vptc5AXo3T](https://openreview.net/forum?id=vptc5AXo3T) 和 OptiMUS [2FAPahXyVh](https://openreview.net/forum?id=2FAPahXyVh) 的官方 `odate` 也是北京 10-14；CDF 的撤回标记属于该后来会议 note，未见同样标记在 arXiv v1。FTFT [mAYfmHv068](https://openreview.net/forum?id=mAYfmHv068) 与 Repeating Text [DqKjKQtyna](https://openreview.net/forum?id=DqKjKQtyna) 有日期的会务原件都在 2024。

## 替换事件恢复

OAI 定点取前后 exact HTML，规范化正文标题、段落、表行、图注（不含参考文献）。以下相邻对的该切片相同：`2302.14030v2→v3`、`2307.12493v3→v4`、`2309.09507v1→v2`、`2310.00212v2→v3`、`2310.03951v1→v2`、`2310.05863v1→v2`。只关闭未见实质文本差额的判断；有具体像素、实现或纠错信号才重开，未声称 PDF 同指纹。

确版差额与重开点：以下只作为原件恢复记录，不计已归属候选。原榜/CDX、官方 OAI 的同日抓取和次版本提交史仍不能证明 Replace 公开日。每篇只在找到带版本的同期原榜/邮件，或同一具体结果首次公开的作者载荷时重开，届时只审它新增的对照，不搬原论文日期。

| 相邻版 | 直接核到的实质差额或关闭理由 |
| --- | --- |
| [2211.09359 v2](https://arxiv.org/html/2211.09359v2#S5.T4) / [v1](https://arxiv.org/html/2211.09359v1) | 原版已有 CLIP ViT-B/16 小模型显存；v2 Table 4 在 Titan-X 扩成 B/L/H，H 的 AdamW OOM、SGD 10.1 GB、冻结且无 momentum 7.6 GB。不能把差额都归冻结（冻结仍 10.1 GB）。另新列 ConvNeXt stem 对照。版本日期缺证。 |
| [2302.11520 v4](https://arxiv.org/html/2302.11520v4#S3.T2) / [v3](https://arxiv.org/html/2302.11520v3) | 旧版主对照是摘要/对话，v4 新增 InstructGPT 的 MultiArith/AQuA 触发比较与额外生成评估；不是原 DSP 新机制，待归属后只核新增促发设计和选样是否独立。 |
| [2303.11366 v4](https://arxiv.org/html/2303.11366v4#A1.T4) / [v3](https://arxiv.org/html/2303.11366v3) | v4 新增附录弱模型 HumanEval 的负结果：starchat-beta 八轮平均基线/Reflexion 同为 0.26；HotPotQA 多模型表也是新增。作为反证保留，不把整体机制再评。 |
| [2305.11186 v2](https://arxiv.org/html/2305.11186v2#S5.T1) / [v1](https://arxiv.org/html/2305.11186v1) | 旧稿已有稀疏/量化加迁移 prompt；新增 3-bit LLaMA-7B/PTB 的长度扫，0/25/50/75 soft tokens 的 PPL 为 15.74/9.26/8.61/8.17 且占用输入与前缀费用；未审定发布日期。 |
| [2305.13160 v2](https://arxiv.org/html/2305.13160v2#A4.T7) / [v1](https://arxiv.org/html/2305.13160v1) | v1 核心为 ChatGPT；新增 GPT-4 的按发言顺序差异（GSM8K 29.0/7.0），只证明选定对话协议下差异，不是攻防成功率。 |
| [2305.18459 v2](https://arxiv.org/html/2305.18459v2#A5.T4) / [v1](https://arxiv.org/html/2305.18459v1) | 新附录把生成轨迹的动态误差与数据距离分开；MTDiff-s 0.0174/0.4552，S4RL 0.0001/0.4024，不把原有成功率替代动态一致性。 |
| [2306.17560 v2](https://arxiv.org/html/2306.17560v2#S2.T2) / [v1](https://arxiv.org/html/2306.17560v1) | 原已用扩散合成 replay，v2 补不同 memory 设置及对照；Supplement Table S2 的 ImageNet-Subset 25 阶段 FOSTER 70.96→加 SDDR 75.50，需同时保留存储/制备成本、适用配置及版本公告原件。 |
| [2308.06160 v2](https://arxiv.org/html/2308.06160v2#S4) / [v1](https://arxiv.org/html/2308.06160v1) | 旧 Table 8 挪到 v2 Table 5，所有 Cityscapes 数值相同；DeepFashion、NYU Depth、跨域迁移旧核心数值也未变。实质差额只留 v2 Table 4 的 VOC Swin-B 全量真实数据对照：10.6k 标注固定，加入 40k 合成（用 100 实图建生成管线），mIoU 84.3→85.4；不是原低标注结果首次公开，也不是等训练量归因。该差额的公告日期缺证。 |
| [2308.15126 v3](https://arxiv.org/html/2308.15126v3) / [v2](https://arxiv.org/html/2308.15126v2) | 核心评价表/图注相同，v3 从将开放改成代码与数据仓链接；论文不重列。若另有同日且确有部署/评价规则增量的 artifact，凭该独立事件重开，不采例子。 |
| [2310.04373 v2](https://arxiv.org/html/2310.04373v2) / [v1](https://arxiv.org/html/2310.04373v1) | 主要是措辞、致谢、代码链接，核心图表和目标没变；论文不重列。只凭 dated 实施制品有实际功能差额时单独处理，不用 v2 新链接作仓公开日期。 |
| [2305.00067 v2](https://arxiv.org/html/2305.00067v2) / [v1](https://arxiv.org/html/2305.00067v1) | 题内应用以领域图像结构发现为主，未见可迁入生成/基础模型的明确独立新命题；不采用领域细节，不追日期。 |

## 机构来源与可恢复材料

对已存在来源查询北京窗前后 arXiv 署名、官方研究/博客入口及可用旧目录线索；未恢复旧目录处不记零。CDX 基础查询为 exact URL、10-10～12 UTC、HTTP 200；存在 CDX 键的回放仍须实际载荷。GitHub API 的公开窗切片返回 403 限流，后用 commits HTML 同窗筛选；Qwen/Qwen-VL、DeepSeek-Coder、Moonshot Cookbook、ChatGLM2/CogVLM、PaddlePaddle/ERNIE 均返回 429，未把新目录或请求当作已读。

| 来源 | 直接结果 | 只在这些材料到达时重开 |
| --- | --- | --- |
| OpenAI | [当前 Research 索引](https://openai.com/research/index/) 与官方站限定日期查漏未取得当日完整目录；旧站 CDX 初查超时，近址回放 TLS 失败。 | 核到北京 10-11 的历史研究列表/同期正式研究、发布条目正文，不追开发者论坛的普通问答。 |
| Anthropic | [研究入口](https://www.anthropic.com/research) 有 [20231012153844](https://web.archive.org/web/20231012153844id_/https://www.anthropic.com/research) CDX 键，但正文抓取 TLS 失败；[Claude 2 公告](https://www.anthropic.com/news/claude-2)为 7 月。 | 拿到该邻窗档正文及能定位 10-11 的列表，或同日官方研究原件。 |
| Google | [DeepMind 研究目录页 9](https://deepmind.google/research/publications/page/9/) 查 10-09 到 10-30 邻条；Step-Back 单独核上文的版本与日期。旧 blog 有 10-10/12 CDX 键，取载荷 TLS 失败，旧 [Google Research publications](https://research.google/pubs/) exact CDX 为空。 | 同期 DeepMind Blog 或 Google Research 列表的 10-11 本地日条目、原件与公开口径；现代目录不能包全机构。 |
| Meta | [当前博客](https://ai.meta.com/blog/) 不覆盖旧日；[旧研究目录](https://web.archive.org/web/20231012183500id_/https://ai.meta.com/research/) 有窗口后键但 TLS 失败。找到 Meta 联合研究 RLHF 论文，去重至 arXiv 一项。 | 只恢复当日目录或具名同日第一方发布，不把作者关联推广成机构已全查。 |
| Qwen | [博客](https://qwenlm.github.io/blog/) exact CDX 为空，[Qwen-VL](https://github.com/QwenLM/Qwen-VL) 同窗提交接口限流。 | 旧研究索引、当时的官方模型发布卡，或可读的仓库时间切片；提交本身仍需公开性。 |
| DeepSeek | [网站](https://www.deepseek.com/) exact CDX 为空，[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 同窗提交接口限流。 | 2023-10-11 旧站正文或具名首方制品，不推断该团队未发布。 |
| Moonshot | [Kimi Blog](https://platform.kimi.com/blog) exact CDX 为空，[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook) 同窗接口限流；不把 2023-10 初 Kimi 上线传媒线索当 10-11 研究。 | 同日旧站、发行方技术说明或版本通告。 |
| Z.ai | [研究入口](https://www.zhipuai.cn/zh/research) exact CDX 为空，[CogVLM](https://github.com/zai-org/CogVLM) 与 ChatGLM2 远端同窗接口限流。 | 窗内且带日期的官方研究原文，或恢复仓库实际差量以查版本；现页不能证明旧日无结果。 |
| Seed | [论文目录](https://seed.bytedance.com/en/public_papers) exact CDX 为空，现有团队发布不能证旧窗。 | 旧 Seed/豆包研究条目时间和正文，或 2023-10-11 的官方发布档。 |
| 百度文心 | [旧博客](https://ernie.baidu.com/blog/zh/) exact CDX 为空，仓同窗限流。[开发者中心](https://developer.baidu.com/article/detail.html?id=2143694)证明 ERNIE 4.0 发布是 10-17，窗外。 | 除 4.0 事件之外的 10-11 同期技术页或旧目录。 |
| 小米 MiMo | [小米发行人季报第 2–3 页](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700617_c.pdf#page=2)将 MiMo 首款开源推理大模型发布定在 2025-04；当前清单中的 MiMo 来源对 2023 窗不适用。 | 不扩张到小米其它项目或用这个事实证明其 2023 年没有其它研究。 |
| MiniMax | [中文技术博客](https://www.minimaxi.com/blog) exact CDX 为空；现有站点与 Agent 新博客不能替代历史技术目录。 | 同期旧博客、技术报告或有日期的官方模型版本。 |
