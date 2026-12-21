# Daily 2023-10-21：2023-10-20 北京时间来源记录

## 同期主榜实取与分区

[用户提供的 arXiv CS 原响应回放](https://web.archive.org/web/20231020143249id_/https://arxiv.org/list/cs/new)实取 HTTP 200，解压 1,241,418 bytes，`Memento-Datetime: Fri, 20 Oct 2023 14:32:49 GMT`，同北京时间 22:32:49。页面 `Submissions received from Wed 18 Oct 23 to Thu 19 Oct 23, announced Fri, 20 Oct 23`；这里的提交范围不是本文覆盖窗。页面的三个标题是 `New submissions for Fri, 20 Oct 23`、`Cross-lists for Fri, 20 Oct 23`、`Replacements for Fri, 20 Oct 23`。原件完整闭到页脚与 `</html>`，显示容量 2,000，普通带外壳回放的 TLS 失败不影响已取的 `id_`。

| 分区 | 页内实际条号 | 完整标题 | 首条与末条，核原链接身份 |
| --- | --- | --- | --- |
| New | #1–334 | 334 | `2310.12155`、`2310.12982` |
| Cross | #335–382 | 48 | `2305.04934`、`2310.12964` |
| Replacement | #383–638 | 256 | `1604.03049`、`2310.12142` |

先用 HTML 中文章分区标题、`dt/dd` 配对和 `item335/item383/item638` 定界；再按范围看题名、对含糊相关项读完整精确题摘。三段抓取共 638 条，不作同日独立家族数，不用作逐篇深读配额。Cross #335 的蛋白生成、#337 的蛋白序列生成仅按题名排项目范围；攻击或密码保护题名作范围/防御边界，不展开实验、攻击或数学机制。

## 首批具名深浅边界

下列项全部出现在 New，有独立同日 DOI 登记的 `arxiv.content / findable` 对应物。这些登记时钟是上界/交叉证据，不是全球最早首公开时刻。现行 v1 正文与原榜标题、ID 匹配；后来会议版本不填入本日实验。

| 原榜位 | 精确原件和日期 | 窄证据与处置 |
| --- | --- | --- |
| #79 | [GPT-4 Doesn’t Know It’s Wrong v1](https://arxiv.org/html/2310.12397v1)，[DOI 01:28:49Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12397) | Figs. 2–3 与 §4.1/4.2 区分停止、重采样、改错和假阳性；摘要之外，见报告实际反例。仅核形式图问题，不与本月别的自纠错组混称同一实验。 |
| #104 | [MASFormer v1](https://arxiv.org/html/2310.12442v1)，[DOI 01:29:53Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12442) | Tables 1、4 做注意力预算/层位对照；不声称省本地历史的 KV 或等墙钟。 |
| #199 | [REFT v1](https://arxiv.org/html/2310.12670v1)，[DOI 01:35:26Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12670) | Fig.6、§6 故障实验及容量限制。只取训练容错，不泛化相关故障、持久归档和完整状态；原文的不同恢复计时分口径。 |
| #307 | [Eureka v1](https://arxiv.org/html/2310.12931v1)，[DOI 01:41:41Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12931)，[NVIDIA 同族发布](https://blogs.nvidia.com/blog/eureka-robotics-research/) | 论文 §2–4 对应作者 [原项目](https://eureka-research.github.io/)与同日说明；现行项目 PDF 与 ICLR 材料不作旧版数值权威。只采仿真、独立评价、奖励与任务结果冲突；见下文早稿去重；本窗只计制品。 |
| #322 | [AutoMix v1](https://arxiv.org/html/2310.12963v1)，[DOI 01:42:29Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12963) | v1 的 Llama 2 13B/70B 价比和 verifier，不沿用 Ch62 所引的 v2 三档配置。现有章节持稳资格、验证和净收益分账，不提新的书稿。 |

## 具名修订入口

[OAI 日期原件](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXivRaw&from=2023-10-20&until=2023-10-20&set=cs)实际返回 350 条且无续页；仅协助追回精确版本。Replacement 原榜保留标题/ID但没有版本号，由确版提交历史和更早/更晚边界配对，不取 OAI 当前记录数作 Replacement 分母。

| 原榜 Replacement 条号 | 本窗具名版本线索 | 接下来实际需要比哪一处 |
| --- | --- | --- |
| #428 | `2212.09561v5`，10-19 12:24:42Z | 与 v4 比自验的 oracle 使用和 counterfactual 分母，不复收旧方法 |
| #473、#474 | `2304.12526v2`、`2305.01115v2`，10-18 21:53:33Z、21:56:31Z | 分别核第二次新增的训练数据/质量与生成条件证据，不由改版即入选 |
| #482、#487 | `2305.08281v2`、`2305.11171v3`，10-18 23:36:43Z、19:16:18Z | 比较事实性和一致性评测的数据人口、基线、纠错分母 |
| #490、#503、#505 | `2305.12295v2`、`2305.16291v2`、`2305.16986v3`，10-19 01:54:27Z、16:27:03Z、17:59:43Z | 比较形式求解回退、Voyager 已发布动作/技能与 NavGPT 实验边界，不把早机制当新 |

## 首发与机构定点

- [Stanford HAI 原公告](https://hai.stanford.edu/news/introducing-foundation-model-transparency-index)的原发布日为 10-18，[CRFM 十月计分板](https://crfm.stanford.edu/fmti/October-2023/index.html)已有指标和同一批排行。#312 的 v1 正文只在出现可证 10-20 独有且重要的差额时恢复，不把十月指数和后续 v1.1 并为一天。
- SALMONN [arXiv v1](https://arxiv.org/abs/2310.13289v1)提交 10-20 05:41:57Z，依当时规则最早 10-23 00:00Z；[arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2310.13289)为 10-23 01:29:22Z、`findable`，整段在北京 10-23。现行[作者仓](https://github.com/bytedance/SALMONN)另有回填的 13B 10-08 / 7B 11-13 发布字段，同款 13B 权重原仓已实际补证，见下；README 日期不推论文。现行 Seed 年筛的 10-20 仅名录线索；本轮直连年筛接口的一次响应只有 `next_page_token / has_more / total / BaseResp`，不是同日有效列表。
- [OpenAI RSS](https://openai.com/news/rss.xml)实取 1,481 项；窗口是 `[2023-10-19T16:00:00Z, 2023-10-20T16:00:00Z)`，RSS 内无条目。DALL·E 3 的 Plus/Enterprise 原件标 10-19、feed 07:00Z；10-03 的系统卡是不同发布，两者不入本窗。
- [Google 当日 Napa 说明](https://research.google/blog/answering-billions-of-reporting-queries-each-day-with-low-latency/)实际是广告数据仓、SQL 报表和数据倾斜的并行查询分区。SQL 中的 token 指记录 key，不是模型 token；据正文按范围排除，不使用量化结果或计入模型服务。
- [DeepSeek-Coder 原仓对象](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)创建 10-20 06:38:01Z；主站是现代模型的精选入口。待恢复原仓当日可公开证据（公开推送、官方旧通知或确版下载）才判断此对象是否构成本窗技术发布；创建与提交不当公开。

## 发布事件与早稿去重

- **Eureka (#307)**：OpenReview [IEduRUO55F](https://openreview.net/forum?id=IEduRUO55F) 的题名查询 `odate=1697213872796`（北京时间 10-14），早于 arXiv。初始附件与 10-20 确版的逐项差额不能由当前会议附件确定；具体 edits API 返回 403，不宣布论文原理首次公开。目标窗仍新增官方[制品发布声明](https://blogs.nvidia.com/blog/eureka-robotics-research/)和预定发布树：仓 [f447f15](https://github.com/eureka-research/Eureka/commit/f447f15755075df6c8f7259a63518175d5627197) 的 Git 提交 10-19 23:11:37Z（北京时间 10-20），官方项目页仓 [fb271c5](https://github.com/eureka-research/eureka-research.github.io/commit/fb271c5269570f0d978e7f133f70467386cf233d) 同窗加论文链接。Git 时钟只绑定树，不替发布声明。只计可执行仿真制品这次发布；v1 方法和局部实证说明适用边界，不作本窗新论文主张。
- **Habitat-Lab v0.3.0**：[正式 release/API](https://api.github.com/repos/facebookresearch/habitat-lab/releases/tags/v0.3.0) 的 `published_at=2023-10-20T01:17:47Z`，与[发布页](https://github.com/facebookresearch/habitat-lab/releases/tag/v0.3.0) HTML 字段相同；`created_at` 指另一时钟（10-23 22:08:25Z），不替公开字段。标记指向 `afe4058`，明确支持多主体训练、人形 avatar、HSSD 和人在环 rearrangement。Meta [10-20 说明](https://ai.meta.com/blog/habitat-3-socially-intelligent-robots-siro/)把 Habitat、HSSD、HomeRobot 并列，不以一项覆盖三者。Habitat 论文 [4znwzG92CE](https://openreview.net/forum?id=4znwzG92CE) 的公开 note 在 10-14 BJT，arXiv 后出，取 §4/Table 1 只为解释制品的能力/局限，不混任一论文首发。HomeRobot 指向已有 OVMM 软件和另一实体工作点；不以宣传重复计，HSSD 是否另有可核数据发布事件按具体制品定点查看。
- **SEED-LLaMA 制品**：[作者项目 10-20 公告](https://ailab-cvc.github.io/seed/seed_llama.html)宣布 checkpoints 与在线 demo；[公开 HF 提交史](https://huggingface.co/AILab-CVC/SEED/commits/main)和其 [API](https://huggingface.co/api/models/AILab-CVC/SEED/commits/main)绑定 [8B pretrain 3c427ef](https://huggingface.co/AILab-CVC/SEED/commit/3c427ef6f699c118811232ee257a9311b7b4ffc3) 10-20 03:22:55Z、[14B pretrain ee4d9a4](https://huggingface.co/AILab-CVC/SEED/commit/ee4d9a4fb54e194ba21f360276cb9e79e7da9939) 05:47:27Z，随后有 config/README 更新。历史树的直接下载返回 503，未复验任何权重或运行 demo；发布事件由带日期的作者公告、可见历史条目与制品身份联合。只计早已在 [10-04 日报](../../04/README.md)覆盖的 SEED-LLaMA 根论文后来开放的 8B/14B 制品，不重新定根稿日期、不把上海 AI Lab / AILab-CVC 混作字节 Seed。
- 原五项其余同题 OpenReview 检查：[GPT-4 图着色 PMtZjDYB68](https://openreview.net/forum?id=PMtZjDYB68) 的 `odate` 是 11-08 BJT；[MASFormer rI7ebWPRLr](https://openreview.net/forum?id=rI7ebWPRLr) 在 12 月公开，早 `pdate` 不代正文；REFT 同题 bx1DBKnXAF 是索引，缺公开时间；AutoMix 至少 [e6WrwIvgzX](https://openreview.net/forum?id=e6WrwIvgzX) 是 2024 事件，不能混进 2023 v1。Jorge、AgentTuning、Eureka-Moments、EFT、冻结层作视觉编码器均查到 10-14 具名较早 note；未对照确版附件之前不按 New 题头自动再收同一论文。

## 修订精读的落点

以下材料都由原榜 Replacement 的正条目绑定到当窗；前后版本只比较新实验/证据，不把旧机制重计：

- #428 [Self-Verification v4](https://arxiv.org/html/2212.09561v4)→[v5 Table 2](https://arxiv.org/html/2212.09561v5#S4)：Table 2 为 v5 新表，先筛选恰有一个正确及 1–4 个错误候选的题，GSM8K 分母 601/1306。58.9% 是在已有正确候选时的选择率；35.7% 是按平均候选数量算的基线。不得替全样本表现或独立真值。
- #473 [Patch Diffusion v1](https://arxiv.org/html/2304.12526v1)→[v2 Tables 2–3](https://arxiv.org/html/2304.12526v2#S4)：v2 新增 ImageNet-256 条件和 CFG/GFLOPs 工作点，补同系列 LDM-ADM 的 LSUN 对照，旧 v1 的 ~24 小时与 v2 ~4 天是异设置，不同文稿不能当同一次实测；v2 §4.3 的 ControlNet 仅定性，未验同等控制精度。重开并核该组具体实证即可，不重收 patch 训练原理。
- #474 [Prompt Diffusion v1](https://arxiv.org/html/2305.01115v1)→[v2 §4.4](https://arxiv.org/html/2305.01115v2#S4.SS4)：v2 首列六项正反视觉任务的数值表，HED-to-image FID 与 Image-to-depth RMSE 分别出现反向；旧稿已有示例对和 ControlNet 定性对比，不能把图文提示条件方法再领本日。
- #503 [Voyager v1](https://arxiv.org/html/2305.16291v1)→[v2 附录 A.6/B.4.4](https://arxiv.org/html/2305.16291v2#A2.SS4)：v2 新增行为框架分项和 309 个技能检索样本的 top-k 命中、模型版本敏感性；不等重跑五月的技能库或自动课程。命中目标是入 prompt 的技能而非 skill execution，以 Ch77 的 construction/retrieval 分责核对，不将命中当行为成功。
- #482 FactKB v2 新增训练超参和参数分析，外域主表的位置/编号变动不等新增同一对照；#487 TrueTeacher v2→v3 的可见图表未见结构变化；#505 NavGPT v2→v3 未见拟用命题所在表变更。只排当前精确差额的重收，不宣称旧文本逐字相同。


- #490 [Logic-LM v1](https://arxiv.org/html/2305.12295v1)→[v2 §§4.1–4.4](https://arxiv.org/html/2305.12295v2#S4)：[v2 卷首提交史](https://arxiv.org/abs/2305.12295v2)为 10-19 01:54:27Z，公开由当窗 Replacement 绑定；[ACL 正式记录](https://aclanthology.org/2023.findings-emnlp.248/)在 12 月，不能替 v2 定日。AR-LSAT 为新增工作点，与 v1 四组分开；Table 3 执行率和可执行条件正确率反向，Table 2 含回退。只审推理测试，不由该差额支持对底层求解难度或能力的新结论。

## 第二批条目与机构制品补证

- #95 MAF v1：[原件](https://arxiv.org/html/2310.12426v1)和[同日 DOI 01:29:30Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12426)；[OpenReview bNeDLx5O6w](https://openreview.net/forum?id=bNeDLx5O6w)的公开字段在 12 月，10 月 pdate 不替正文。Table 2 拆开无 oracle 和有 oracle。
- #326 CLAIR v1：[原件](https://arxiv.org/html/2310.12971v1)、[同日 DOI 01:42:40Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12971)；[OpenReview 99msyVXHEq](https://openreview.net/forum?id=99msyVXHEq)的公开在 12 月。以样本级 Kendall 指标分别对照 COMPOSITE/MS-COCO，不借模型集合覆盖所有人口。
- Cross #354 Speech LM ICL：[v1 提交史](https://arxiv.org/abs/2310.12477v1)主类 eess.AS，提交 10-19 05:31:45Z；三分区回放与[首次 DOI 10-20 01:30:44Z](https://api.datacite.org/dois/10.48550/arXiv.2310.12477)同窗，远早于 v2。不是因 Cross 再计同一 v1；没有用 abs 的提交日期作公开日期。
- HSSD 数据根稿 [2306.11290v1](https://arxiv.org/abs/2306.11290v1)早于本日；[hssd-hab v0.2.5 公开可见提交史](https://huggingface.co/datasets/hssd/hssd-hab/commits/v0.2.5)在 10-18 23:23:34Z 有 [update 1](https://huggingface.co/datasets/hssd/hssd-hab/commit/34b5f48c343cd7eb65d46e45402c85a004d77c92)，是碰撞体与场景配置变更，下一条则在 11-10；10-20 Meta 页面有同族介绍，不是已证当窗另外一批数据开放。若取得独立发布声明或原数据清单，按确版范围重开。HomeRobot 同理不从此三项并列宣布推新的独立版本。
- SALMONN 13B 从作者仓实际链接到 [HF 原仓](https://huggingface.co/tsinghua-ee/SALMONN/commits/main)：[eaf3298](https://huggingface.co/tsinghua-ee/SALMONN/commit/eaf329848fea1d19077a6f591aee73eafa0bf6ee) 10-08 08:52:11Z 上传目标名， [0bf5005](https://huggingface.co/tsinghua-ee/SALMONN/commit/0bf5005cb77f9629dedb9c62d4ce1ea8a12f0739) 10:10:48Z 标 release v1，且作者公告日期吻合；列出的历史从 10-08 跳至 10-23 README 更新。没有下载或执行权重。除非取得独立 10-20 版公开制品或全文，不借题录收录。
- DeepSeek-Coder 的 [截至窗尾主分支提交 API](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits?until=2023-10-20T16%3A00%3A00Z)和 [releases API](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/releases)均实取 HTTP 200、空数组；现行主分支不是过去公开状态的全集。只有当窗公告、公开树或制品原件可恢复该事件。

## 机构切片与两个原始发布

- OpenAI 的 [训练 PDF 本窗回放 A](https://web.archive.org/web/20231019182649id_/https://cdn.openai.com/papers/dall-e-3.pdf) 与 [回放 B](https://web.archive.org/web/20231019202728id_/https://cdn.openai.com/papers/dall-e-3.pdf)都重新取得 HTTP 200 的完整 28,086,899 bytes，SHA-256 同为 `a73f80e18ab8295286714eb122c39863a9e9b053160228408014a8bddeba8bbe`；也与窗后的完整回放一致。A 的 origin Content-MD5 `RjJHXx/WCT/8MpukvIFGPQ==` 与本地复算一致；A/B 最后修改均为 10-19 16:50:11Z，PDF 生成元数据 16:28:03Z，没有早于左界的本确版。CDX 明细从 9 月到此同路径的首个 200 是 18:26:49Z，次为 20:27:28Z、21:00:55Z；最早可证时钟不是精确发布秒。以确版产生下界、origin 标头和同期原体给北京 10-20，非只用网站更新时间。现行 CDN 与此体有差异，只读此历史体。10-19 归属的产品页在 RSS 已独立说明；窗内该产品页捕获虽本轮 503，已存历史原体有训练报告直链。窗前 [样本仓公开主支活动](https://github.com/openai/dalle3-eval-samples/activity) 10-17 只证明提示/制品与对研究的引用，不能反证 10-20 训练报告确版。同期 Research API 可取的策展返回 2/2，题名为 May 31 数学过程监督和 May 9 模型解释，不是默认所有主题；另一个 0 结果有无关定制搜索，不作任何覆盖。新候选只计旧产品/样本之外的公开报告。
- Qwen：[限窗主支](https://github.com/QwenLM/Qwen/commits/main/?since=2023-10-19T16%3A00%3A00Z&until=2023-10-20T15%3A59%3A59Z)可见 8 条窗内 commit 钟，另有左界之前一条；无下一页。由 [05Z 原事件](https://data.gharchive.org/2023-10-20-5.json.gz)校准 `32711678038`、`public=true`、05:22:12Z、原 `main` 父树与修复子。对 [父树源码](https://raw.githubusercontent.com/QwenLM/Qwen/8c5beaba8d4c78bf116d0200f5d1a2904a2f9451/finetune.py)及[子树源码](https://raw.githubusercontent.com/QwenLM/Qwen/3e63f107fa072858ae863cc35293707e0a000f09/finetune.py)用 Python AST，父 305 行 SyntaxError、子通过。另实读 [e46d650](https://github.com/QwenLM/Qwen/commit/e46d65084a11503c147230166d5b665ac6a7ae60.patch)仅打印既有 PEFT 训练参数，[d082c2c](https://github.com/QwenLM/Qwen/commit/d082c2c9263135d48941f482ba187082ebf8da16.patch)只更正 FastChat 包安装文档，未给新训练或运行时机制；翻译版同类。PR #498 记录 17:52:07Z 为前一个 UTC 日期、仍为本窗北京时间，合入不是此次语法修复，未以提交时钟替上线。
- Anthropic 同日 12:13Z 回放 HTTP 200、78,132 bytes 解码原页，能看到 Oct 17 / Oct 5 / Oct 4，最晚显示 Oct 17；非整个时窗。Google 两个具名命中：Napa 为广告 SQL；DeepMind [SNNK 题录](https://deepmind.google/research/publications/50474/)显示 10-20，但 [OpenReview `4iPw1klFWa`](https://openreview.net/forum?id=4iPw1klFWa) `odate=1697213872796` 更早（北京 10-14），[arXiv v1](https://arxiv.org/abs/2310.13225v1)在 10-20 02:12:56Z 才提交、正常公告北京 10-23，目录日期不证正文新增。指定 [OpenReview 附件](https://openreview.net/pdf/955dc0a73f05efc746d646afe1f3ab91014c697c.pdf)回 HTTP 403；有最早公开时点的固定附件才恢复不同的 adapter／可闭式训练设计或表，现不取后来会版。
- 北京窗口对应 UTC `[2023-10-19 16:00, 2023-10-20 16:00)`。[典型 exact URL CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20231019160000&to=20231020155959&output=json&filter=statuscode%3A200)及相同窗口的 DeepMind Publications、旧 Meta Publications、`qwenlm.github.io/`、`www.deepseek.com/`、Kimi Blog、Z.ai Research、ERNIE Blog、MiniMax Blog 均为 HTTP 200 的空索引 `[]`。未认当年全部页面都被存。官方 GitHub 对 Kimi Cookbook `master`、ChatGLM2 `main`、ERNIE `release/v1.5` 的同窗 [提交切片](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-10-19T16%3A00%3A00Z&until=2023-10-20T15%3A59%3A59Z)均有 `commitGroups:[]`、`hasNextPage:false`；REST 在本轮返回 403，不把 REST 失败当零。Kimi、Z.ai、ERNIE、MiniMax 的现站响应读取到现代索引/外壳，不补造过去分页。逐源恢复条件为同期同主题档或具名原始事件，不扩成全站历史。混元未访问。
- Seed [2023 官方论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=50&page_token=0&order_desc=true)的 US 地区响应 `total=11, has_more=false`，读 `ArticleMeta.PublishDate` 并对条目外链。仅 SALMONN 的目录值 `1697731200000`（10-19 16:00Z）落窗；其实际全文与具名制品另有正证据，为北京 10-23 与 10-08。仅查到现有目录分页，不还原完整历史团队范围。

## 后批主题与确版停点

复取 638 条范围的 HTML（1,241,418 bytes，SHA-256 `a7dac02ad91c04b7ca855f84ce07e04813b7250887c978b08bac81e4ef31368e`），在三个分区看训练/优化、语言架构与效率、量化/通信/恢复、长序列/检索/Agent、生成跨模态/基础模型及独立评价的常用词与邻题；只对相关或含糊条件进入完整题摘。#157/#233/#264 的固定 v1 PDF 在 New 对应，后出的会版不补数据。#233 的[窗前公开仓、课程原件和本次实质对照差](INDEPENDENT-REVIEW.md#主稿待改)由独立复核恢复；不再按该机制首次公开，既有候选日期不变。#464 与 #511 定位到 Replacement + 精确父子试验：前者 v1 无四项 24.43/25.93/29.75/31.16 的 NQ 前后对照；后者 v3 已有 OPT 问答表，新增只取 v4 App.E.2–3 组合表及限制。两源做重要修订深审，不重计旧论文；其余证据见正文。

- #13 [DynamiCrafter v1](https://arxiv.org/pdf/2310.12190v1)读两种图像条件、无控制细节的消融和 Fig.8 的定性结果。此最早确版主要展示从单图接到既有视频扩散的双条件路径，未给足以改变当前设计选择的绑定/时序独立量尺；不从后来扩充稿回填。若要引用它所引入的路径，只能用该版所测的定性边界。
- #303 [视觉奖励同题 note](https://openreview.net/forum?id=N0I2RtD8je)与 #321 EFT 的核心原理已经在 10-14 公开题摘，不冒称本窗首发。先保同题可证身份；没有可绑定早附件的新增对照，不回收后来表或扩展到实际操控。
- #423 [计算最优训练 v2](https://arxiv.org/pdf/2212.01365v2)相对 [v1](https://arxiv.org/pdf/2212.01365v1)扩写损失分解，分出 Bayes、模型失配、有限样本与预测器近似误差；定理后明确后续缩放界只分析后验预测（inferential error 为零），依旧是 ReLU teacher 与假定算法的抽象模型，不给适用 Transformer 或实际训练器的新最优配比。核心单层模型的宽/数取舍与数量级旧版已有，不重收一般 scaling 定律。
- #500 [词表裁剪 v2](https://arxiv.org/pdf/2305.15020v2)→[v3](https://arxiv.org/pdf/2305.15020v3) 比了基准主表和附录表 4–6 的关键行，旧多语裁剪、post-FT 条件及相关分桶已在；不由排版与段落位置换新认知。#571 [Direct Inversion v1](https://arxiv.org/pdf/2310.01506v1)→[v2](https://arxiv.org/pdf/2310.01506v2) 固定 PDF 文本直接比较，命题所需算法与 Tables/反例不变，本次是版头和文字修正，不重收 [既有 10-05 论文事件](../../05/README.md)。旧安全题名仅做边界筛选，未核攻击构造、规避或复现。
