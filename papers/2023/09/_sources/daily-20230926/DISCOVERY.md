# 2023-09-26 Daily：2023-09-25 来源窗

北京时间 2023-09-25，UTC `[2023-09-24T16:00:00Z,2023-09-25T16:00:00Z)`。不使用 Catchup，不访问暂停来源。不以本日提交时钟直接定公开日。

## arXiv

- [2023 同期发号和公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：对应最早名义公告 09-25 00:00Z，截止为美东 09-22 14:00。表列 v1 的提交均在前一截止之后、该批截止之前。09-24～29 exact CS new CDX 无可取指针；最近可读的[前邻](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)为 09-22 三栏，之后可读[回放](https://web.archive.org/web/20230930133330id_/https://arxiv.org/list/cs/new)为 09-29 三栏，均不替 09-25。缺的是同期三栏栏头、编号与版更，不影响表列 v1 的联合定日。
- [DataCite 窗内月前缀查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-24T16%3A00%3A00Z+TO+2023-09-25T16%3A00%3A00Z%5D&page%5Bsize%5D=1) 728 条登记；按 `titles.title:transformer OR "language model" OR diffusion OR retrieval OR multimodal OR inference OR scheduling OR compression`（每个分支均作用在 `titles.title` 并与日期、DOI 条件相交）得 24，`page[size]=100` 一页。跟主线相关的重点查标题、身份和题摘，不把 728 当审阅队列；标题查漏仍可能漏新命名和 revision。

| v1 原始事件 | arXiv v1 提交 UTC | DataCite 登记 UTC |
| --- | --- | --- |
| [2309.12424v1](https://arxiv.org/abs/2309.12424v1) | 09-21 18:46:32 | [09-25 01:13:09](https://api.datacite.org/dois/10.48550/arXiv.2309.12424) |
| [2309.12458v1](https://arxiv.org/abs/2309.12458v1) | 09-21 20:05:49 | [09-25 01:13:56](https://api.datacite.org/dois/10.48550/arXiv.2309.12458) |
| [2309.12578v1](https://arxiv.org/abs/2309.12578v1) | 09-22 02:14:46 | [09-25 01:16:38](https://api.datacite.org/dois/10.48550/arXiv.2309.12578) |
| [2309.12669v1](https://arxiv.org/abs/2309.12669v1) | 09-22 07:26:17 | [09-25 01:18:44](https://api.datacite.org/dois/10.48550/arXiv.2309.12669) |
| [2309.12689v1](https://arxiv.org/abs/2309.12689v1) | 09-22 08:02:45 | [09-25 01:19:12](https://api.datacite.org/dois/10.48550/arXiv.2309.12689) |
| [2309.12767v1](https://arxiv.org/abs/2309.12767v1) | 09-22 10:15:13 | [09-25 01:21:00](https://api.datacite.org/dois/10.48550/arXiv.2309.12767) |
| [2309.12727v1](https://arxiv.org/abs/2309.12727v1) | 09-22 09:18:55 | [09-25 01:20:04](https://api.datacite.org/dois/10.48550/arXiv.2309.12727) |
| [2309.12862v1](https://arxiv.org/abs/2309.12862v1) | 09-22 13:37:10 | [09-25 01:23:11](https://api.datacite.org/dois/10.48550/arXiv.2309.12862) |
| [2309.13042v1](https://arxiv.org/abs/2309.13042v1) | 09-22 17:59:42 | [09-25 01:27:15](https://api.datacite.org/dois/10.48550/arXiv.2309.13042) |

登记主体皆为 `arxiv.content`，状态 `findable`；截止与登记界均约束到 BJT 09-25，登记不当作官方确切发布时钟。Associative Transformer 采用 v1 的题名及实验而不是现在 DOI 上的后题名。代表范围排除：`2309.12555` 是练习辅导应用，所核题摘没有改变模型或 Agent 执行语义；`2309.12506` 车牌超分、`2309.12677` 交通预测、`2309.12639` 表面缺陷只在各自领域。具名 Embers `2309.13638` 的 v1 提交已越过这期周五截止，登记 09-26 02:20:38Z，归后窗而非周末或本窗。

## 具名作者原件

- OpenAI [GPT-4V 原发布](https://openai.com/index/gpt-4v-system-card/)和[同期交互产品公告](https://openai.com/index/chatgpt-can-now-see-hear-and-speak/)的作者日期为 09-25。只采图像输入改变评估对象、定量与定性评价各自的证据权限；不摘操作样例。当前版本/能力沿革不能反填旧系统卡。
- [Anthropic Amazon 原公告](https://www.anthropic.com/news/anthropic-amazon) 09-25，披露未来计划采用 Trainium/Inferentia 及云合作，未披露当时模型的执行计划、benchmark 或芯片收益，排除技术准入。
- [Qwen News](https://github.com/QwenLM/Qwen#news-and-updates) 09-25，Hub 14B/Chat/Int4 主线首批可见讨论起于同一日，初版工件 pin 见 §4；前日上传与公开时刻分开。Qwen-7B 权重更新是同一公告事件，不把本日工件升级当成又一次模型首次公开。
- Seed 官方 EN API（type 1、`publish_year=2023`、`count=20`、`page_token=0`、`x-tt-locale: US`）本次实得 11/11、`has_more=false`，按日期无 09-25；type 2 空不判博客零。GitHub REST 本窗的 Llama、ChatGLM、Paddle ERNIE 与 Moonshot 两机构仓日期切片请求限流；不将返回错误记为零。
- 代表边界定点补读：`2309.12717` 的可变目标是单图压缩的重建视觉质量，无生成模型 latent、跨模态语义或模型状态压缩；`2309.12508`/ `2309.12568`分别是交通轨迹模拟、社交导航传感器应用，未给基础模型或通用 VLA 接口的对照。相反 `2309.12669` 和 `2309.12689`在原论文中有受控局部差额，按候选审阅，不与应用排除混用。

## 本窗续查

- GitHub REST 限流后改用官方网页的 `payload.commitsRefRoute` 结构化数据，参数 `since=2023-09-24T16:00:00Z`、`until=2023-09-25T16:00:00Z`。[Moonshot master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-24T16%3A00%3A00Z&until=2023-09-25T16%3A00%3A00Z) `4501715…`、[ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-24T16%3A00%3A00Z&until=2023-09-25T16%3A00%3A00Z) `cb8e8b4…`、ERNIE `release/v1.5` `c5d8c03…`、Meta `llama/main` `689c7f2…` 均有有效 ref、空提交分组。不是 REST 错误转零，也只限当前可见分支。CDX exact `20230924–26/status=200` 对 `www.deepseek.com/`、`www.zhipuai.cn/zh/research`、`www.minimax.io/blog`、`platform.kimi.com/blog` 均无回放；Meta Research 的可读指针是次日 [09-26 06:54Z](https://web.archive.org/web/20230926065451id_/https://ai.meta.com/research/)，不替本窗。
- 续取 728 条月前缀有效登记的紧凑字段投影 `doi,titles,registered`，第 1/1 页；与当月 [stat.ML 月榜](https://arxiv.org/list/stat.ML/2023-09?skip=0&show=500) 344/344 按 ID 相交 11 条。以优化稳定性、稀疏读出、运行时状态、会话干扰等范围定点读。`2309.12381v1` 的最早界 09-22 早于目标日、登记落本窗尚不能定日，且不挪旧候选。临床、交通、压缩纯数学与暂缓科学应用按范围排除，不由登记过滤推版本修订为零。
- 同一批最早 09-25 00:00Z 的补证：SAM [2309.12488v1](https://arxiv.org/abs/2309.12488v1) 投稿 09-21 21:15:51Z，[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.12488)09-25 01:14:37Z；Hopfield [2309.12673v1](https://arxiv.org/abs/2309.12673v1) 09-22 07:32:45Z，[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.12673)09-25 01:18:50Z；SepNorm [2309.12931v1](https://arxiv.org/abs/2309.12931v1) 09-22 15:30:53Z，[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.12931)09-25 01:24:44Z。主体均 `arxiv.content`、状态 `findable`、区间不跨北京日；见日报 §4 的确版判断。

## 恢复的 cs.CV 原榜与有界停止点

- [09-25 16:26:43Z 回放](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new)虽在北京时间 09-26 被抓取，正文 New / Cross-list / Replacement 皆标 Mon, 25 Sep 23。页面标总计 105，逐栏解析为 42/22/41，105 个唯一 ID；单页无续。仅用于查项目相关题摘和修订：#4 DualToken、#42 MosaicFusion、#58 Associative 已在候选；#8 车牌、#15 工业缺陷、#22 单图码率/视觉重建复用原排除，不用其分类代项目范围；#64 V-PTR 新入。
- Replacement #75 [SlotDiffusion v1/v2](https://arxiv.org/html/2305.11281v2)，v2 提交 09-22 00:14:54Z；#100 [Crossway v1/v2](https://arxiv.org/html/2307.01849v2)，v2 提交 09-22 17:22:23Z。原榜栏头与逐篇版本史共同完成定日，不用投稿或 DOI 给修订定日。两者实际新增实验均入日报 §4，不重报旧方法、也不重复评分。
- #88 [LoGoPrompt v2](https://arxiv.org/html/2309.01155v2) 提交 09-22 02:46:55Z，Replacement 定日并核到 DPT 等基线的实际改判，入日报 §4。#79 [AVIS v2](https://arxiv.org/pdf/2306.08129v2)相对 [v1](https://arxiv.org/pdf/2306.08129v1)新增 Fig. 2 流程示意，但 10 人/644 题研究、工具频率/转移及消融 v1 已有，Tables 1–3 未新增可采用的对照，非作者确认不入选。#90 [DropPos v2](https://arxiv.org/html/2309.03576v2) 的 LocalMIM/HPM 行 v1 已有，不重报；#101 [Spiking-Diffusion v4](https://arxiv.org/html/2308.10187v4) 有作者署名调整，未见改变实验或算子的技术差额，不写成完全相同。范围与安全理由按信号分别复核，不提取操作步骤。
- [同批 CDX 探针](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2FCV%2Fnew&from=20230924&to=20230926&filter=statuscode%3A200&output=json) 对 `cs.CV/new` 返回上述一条；`cs/recent`、`cs.CL/new`、`cs.LG/new`、`cs.AI/new`、`cs.DC/new`、`export.arxiv.org/list/cs/new`、`www.arxiv.org/list/cs/new` 的同口径 exact CDX 返回 HTTP 200 空数组。空索引不写零条原榜；cs.CV 不覆盖其他类别。

## 具名补检、日期和机构边界

- [HF 日 API 首屏](https://huggingface.co/api/daily_papers?date=2023-09-25) 4 条，响应 Link 的 [p=1](https://huggingface.co/api/daily_papers?date=2023-09-25&p=1) 实取 HTTP 200 空列表且无下一页。`12424/13042` 归并旧家族。`13018/13041` 回确版，前者作者含 Meta AI，后者含 Google DeepMind，均按论文家族处理，不把机构和 HF 重复计为新事件。
- [ASR 2309.13018v1](https://arxiv.org/abs/2309.13018v1) 提交 09-22 17:30:28Z，登记 [09-25 01:26:43Z](https://api.datacite.org/dois/10.48550/arXiv.2309.13018)；[V-PTR 2309.13041v1](https://arxiv.org/abs/2309.13041v1) 09-22 17:59:14Z，登记 [09-25 01:27:14Z](https://api.datacite.org/dois/10.48550/arXiv.2309.13041)。两记录为 `arxiv.content/findable`，最早界 09-25 00:00Z；V-PTR 同时见 cs.CV #64 Cross，不能把交叉列作第二事件。
- [CoVe v2 版本史](https://arxiv.org/abs/2309.11495v2)：09-25 15:25:49Z 投稿已过 09-22 18:00Z 截止，正常最早是 09-26 00:00Z，不以投稿落窗或根 DOI 认作本窗修订。v1/v2 的机制主段均有独立回答，v2 的表注和叙述更动不在这里划归其它日。
- [Google Publications](https://web.archive.org/web/20230925124839id_/https://research.google/pubs/)为 09-25 12:48:39Z 的 HTTP 200 回放，有主题分组与导航/旧案例，无静态日期结果。HTML 明示的 [固定 publications JSON](https://research.google/static/data/publications-66674a24c0b34dbc2ce627b3313b5f54b0c1c07b95aff92a9aa1e20305073a98.json)现地址 404；09-24～26 exact CDX 返回 200 空，回放定点跳 09-22 18:09:50Z 后未取得正文。缺的是当期带日结果，不判为空日。[Anthropic Research](https://web.archive.org/web/20230925092857id_/https://www.anthropic.com/research) 为 09-25 09:28:57Z 的 HTTP 200 回放；解析 24 个唯一带日期 Index 子链接、无续页可取，最新是 08-08 Influence Functions 的两种呈现，未见 09-25 技术条目。Index exact 同窗无成功指针；Research 只限该回放切片。同期 Amazon 公告不是同类研究。
- [百度千帆变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 09-25 行只确认 `verbose` 参数可请求返回插件原始请求信息；现行技术博客的 09-24～26 成功快照索引为空。未恢复 2023 确版字段范围、默认值及调用者可见性，不推断可观测性或审计保证，不摘原始请求示例。早期 MiniMax 中文博客同口径无成功指针；不靠空索引判零发布。

## cs.CL 局部回放：三条新增

[09-25 18:12:39Z 的 cs.CL recent 回放](https://web.archive.org/web/20230925181239id_/https://arxiv.org/list/cs.CL/recent/)正文为 Mon, 25 Sep 2023，实际显示该日首 25/46；只定点采用下列三行，不以页头周内 332 条计本窗。续页链接指向 `pastweek?skip=25&show=25`；它和等偏移 `recent` 在 09-24～27 的 exact CDX 均 HTTP 200 空数组。回放取得日为北京 09-26，归属以榜头和 v1 联合日期为准；不把这页当 cs.CL 三栏，也不补造其余 21 行。下列三条投稿均在 09-21 与 09-22 的 18:00Z 截止之间，按同期规则早界 09-25 00:00Z，根 DOI 的 `arxiv.content/findable` 登记为最晚界；区间均在北京 09-25。

| 回放位置与确版 | v1 投稿 UTC | DOI 登记 UTC |
| --- | --- | --- |
| #1 [ReConcile 2309.13007v1](https://arxiv.org/abs/2309.13007v1) | 09-22 17:12:45 | [09-25 01:26:27](https://api.datacite.org/dois/10.48550/arXiv.2309.13007) |
| #9 [AnglE 2309.12871v1](https://arxiv.org/abs/2309.12871v1) | 09-22 13:52:42 | [09-25 01:23:23](https://api.datacite.org/dois/10.48550/arXiv.2309.12871) |
| #25 [LongDocFACTScore 2309.12455v1](https://arxiv.org/abs/2309.12455v1) | 09-21 19:54:54 | [09-25 01:13:52](https://api.datacite.org/dois/10.48550/arXiv.2309.12455) |

- ReConcile、AnglE 复用 Hegel 独立初审 6、5；本轮回读 v1，前者只使用四个任务与 Table 4 的真实对照，后者保留 Table 6 和式 (6) 字面边界；不把后续会议版或当前包的新增材料倒填。AnglE [当前作者仓](https://api.github.com/repos/SeanLee97/AnglE)创建于 10-17，非此窗代码公开凭据；不从其他聚合页的月份字段前移确版。
- LongDocFACTScore 的 [Manchester 学位记录](https://research.manchester.ac.uk/en/studentTheses/long-document-text-summarisation/)当前可读，`2023-06-14` 明示为 Date of Award；该入口 06-14～09-27 exact CDX 无 HTTP 200 回放，未找到证明学位稿何时公开的独立日期。[作者仓](https://api.github.com/repos/jbshp/LongDocFACTScore)创建于 09-20，[09-21 commit](https://github.com/jbshp/LongDocFACTScore/commit/b0a15bc2145323fd798f228c51ce0ecc1c17ab11)只证版本历史，不证明当时公开或含同期论文实验。收 #25 明确可证的 09-25 论文事件及 [v1 §4.5/Table 7](https://arxiv.org/html/2309.12455v1#S4.SS5)，不声称全球首次，亦不用 [2024 出版稿](https://aclanthology.org/2024.lrec-main.941/)补当日证据。获得更早同贡献正文的公开档或存储方可核首次开放记录后，仅重开本家族日期/重复判断。

## cs.CL 根登记九条校准

- [DataCite 原查询](https://api.datacite.org/dois?client-id=arxiv.content&query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-24T16%3A00%3A00Z+TO+2023-09-25T15%3A59%3A59.999Z%5D+AND+subjects.subject%3A%22Computation+and+Language+%28cs.CL%29%22&page%5Bsize%5D=100)：`total=46`、`totalPages=1`，实收 46 个不同根 DOI，无 next。查询匹配任一 subject 标签而非只取主类；其 46 条不是 `recent` 的 46 个榜位，不补造续页，不覆盖修订。本轮只核指定九根及各自前序，不把其余 37 条算已筛。
- 下表时间均为 UTC，提交列为 arXiv v1，登记列为各精确根 DOI 的 `arxiv.content/findable` 的 `registered`。九个提交都在 09-21 18:00Z 与 09-22 18:00Z 两个截止之间，按 [arXiv 日程](https://info.arxiv.org/help/availability.html)的最早可能公告为 09-25 00:00Z；各登记给最晚界，故九个 arXiv 公告区间都在北京 09-25。此处不等于实测发布时间，也不等于首公开；撤回与早公开分别处理。

| 确版题名 | v1 提交 / 根登记（UTC） | 准入校准、主对照和边界 |
| --- | --- | --- |
| [2309.12426v1 · Can LLMs Augment Low-Resource Reading Comprehension Datasets? Opportunities and Challenges](https://arxiv.org/pdf/2309.12426v1#page=4) | 09-21 18:48:02 / [09-25 01:13:12.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12426) | **建议窄准入。** 回答再校验已有 [Alberti et al. 2019](https://aclanthology.org/P19-1620/)；新证据是 GPT-4 合成抽取式 QA 加该过滤后，不同语料下同一 RoBERTa-base 下游评测收益反向。§4.2.1、§5 Table 1，One Shot→One Shot(CC) 的 F1：CovidQA 57.87→58.66，PolicyQA 59.61→58.71；TechQA 测试仅 9 题，T5 生成基线 59.92，高于 GPT-4 各变体。这支持逐域验证过滤，不支持替代人工、单调扩量或等样本量/等计算的净收益。 |
| [2309.12481v1 · HANS, are you clever? Clever Hans Effect Analysis of Neural Systems](https://arxiv.org/abs/2309.12481v1) | 09-21 20:52:18 / [09-25 01:14:27.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12481) | **排除：撤回。** v1 题摘指向选择顺序敏感性诊断，但 [arXiv 根页](https://arxiv.org/abs/2309.12481)明确因评估错误撤回，不采用其中对照、不评分；[2024 *SEM 正文](https://aclanthology.org/2024.starsem-1.25/)不能回填本窗。 |
| [2309.12546v1 · Automatic Answerability Evaluation for Question Generation](https://arxiv.org/pdf/2309.12546v1#page=3) | 09-22 00:13:07 / [09-25 01:15:56.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12546) | **建议窄准入。** [Nema & Khapra 2018](https://aclanthology.org/D18-1429/)已有可答性指标；这里是在没有金标问题、仍给预期答案时检查题文是否支持该答案。§3–4 Tables 1–4：人工构造的非 yes/no 和 yes/no 各 100、各半正负；GPT-3.5 准确率 .89/.65，消融 .76/.51，GPT-4 手构 .93/.89。与人的 .88 一致率仅 50 个生成问题且排除 yes/no，不能支持统一验收阈值、真的需要多跳或生成器的通用质量排名。 |
| [2309.12491v1 · Exploring the Impact of Training Data Distribution and Subword Tokenization on Gender Bias in Machine Translation](https://arxiv.org/pdf/2309.12491v1#page=7) | 09-21 21:21:55 / [09-25 01:14:41.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12491) | **建议窄准入。** [Gaido et al. 2021](https://arxiv.org/abs/2105.13782)已有切分与偏差的关联；§3.3–3.4 在德/西/希伯来语看词频混杂，且在相同平衡数据的 OpusMT 嵌入微调上加整词词表更新。Table 1 德语 `ΔG -2.9→1.1`、BLEU 31.3→29.1，西语与希伯来语的 `ΔG` 未同向改善。应先比分布，再把改词表作为独立增量检验；条件独立未被拒绝不证明切分无影响，亦无只换词表的组。 |
| [2309.12940v1 · Self-Explanation Prompting Improves Dialogue Understanding in Large Language Models](https://arxiv.org/pdf/2309.12940v1#page=4) | 09-22 15:41:34 / [09-25 01:24:57.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12940) | **建议窄准入。** 不重报 CoT 或 Plan-and-Solve；§3 Tables 2–3 在同一 GPT-3.5 接口下比较中间表示，MultiWOZ 2.1 的 JGA：普通 CoT 27.64、全局摘要 40.98、逐轮解释 44.44；MuTual 逐轮解释 71.58 低于四例 72.51。只支持对依赖对话槽位的任务试验中间表示粒度，不证明解释忠实、等 token 成本或普遍优于示例；数值取表，不采用同节相冲突的笼统措辞。 |
| [2309.12619v1 · Learning to Diversify Neural Text Generation via Degenerative Model](https://arxiv.org/pdf/2309.12619v1#page=3) | 09-22 04:57:10 / [09-25 01:17:33.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12619) | **建议窄准入。** 不重报 unlikelihood 或推理时对比分数；§4、§5.3–5.4 以早期低损失 token 训练冻结辅助模型，训练主模型时加 PoE 损失，推理只用主模型。Table 1 固定 top-k=20，放大退化的辅助模型对普通 MLE 辅助模型使 Uniq. 6.4k→8.4k，PPL 26.7→26.9；同表 UL 重复指标反而略好，Table 3 Novel-3 提高但 ROUGE-1 40.64→38.54。是训练期多样性与质量取舍，不是新的解码器或普遍改进。 |
| [2309.12616v1 · Unlocking Model Insights: A Dataset for Automated Model Card Generation](https://arxiv.org/pdf/2309.12616v1#page=3) | 09-22 04:46:11 / [09-25 01:17:29.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12616) | **不建议准入：数据集及基线，未产生足以改判的证据。** §3 与 Tables 3/5/6：25 模型×20 题由专家根据论文定参照，生成侧是零样本而非同模型有/无原文；五个被描述模型各 20 题的人工子集上，ChatGPT-3.5 完全正确 25%、部分正确 43%。错数据集的单例仍有 BERTScore F1 .795，但无同样本的分层或证据供给对照，不能把全量自动分数和人工子集作排名反转，也未验证自动写卡或修正既有的事实溯源要求。 |
| [2309.12485v1 · Studying and improving reasoning in humans and machines](https://arxiv.org/pdf/2309.12485v1#page=13) | 09-21 21:02:05 / [09-25 01:14:33.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12485) | **排除：同贡献更早公开。** [Research Square v1 正文](https://doi.org/10.21203/rs.3.rs-3124634/v1) 07-06 已有同一 Figure 4、CRT 和 Linda/Bill 的人/DV3 提示对照；例如 Linda 的 Reasoning 条件相对基线 DV3 +.39、人 +.00，已在该正文。九月 v1 的这些结果不是新增；不主张全文逐字一致。 |
| [2309.12415v1 · Constraints First: A New MDD-based Model to Generate Sentences Under Constraints](https://arxiv.org/pdf/2309.12415v1#page=6) | 09-21 18:29:52 / [09-25 01:12:57.000](https://api.datacite.org/dois/10.48550/arXiv.2309.12415) | **排除：同贡献更早公开。** [IJCAI 2023 正文（8 月）](https://ijcai.org/proceedings/2023/0210.pdf#page=4) §§3–5 已含 n-gram MDD 约束枚举、生成后 GPT-2 PPL 排序、Tables 1–4 与 Fig. 4（14 人阅读速度对照）。九月稿不能把该联合机制或人评重新定日；PPL 作为生成中约束仍是讨论，不是新增实现。 |

五条已按上述限定命题在[日报 §3–4](../../26/README.md#3-候选与判断)落评分、标准证据和 Books 判断，待非作者复核实际文本。上表保留准入时的理由，不作 Books 写前批准或日级签名。

## DeepSeek 具名来源补查

- [GitHub 组织公开仓搜索](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+is%3Apublic+created%3A%3C2023-09-25T16%3A00%3A00Z&per_page=100)：`org:deepseek-ai is:public created:<2023-09-25T16:00:00Z`，即截止北京 09-25 自然日末；HTTP 200，`total_count: 0`、`incomplete_results: false`、`items: []`，无 `Link`。只约束当前仍可由该组织索引发现的公开仓，不覆盖曾删除、转移、改可见性或其他渠道发布的内容。
- [www 主页](https://web.archive.org/cdx/search/cdx?url=www.deepseek.com%2F&matchType=exact&from=20230924&to=20230927&filter=statuscode%3A200&output=json)与[裸域主页](https://web.archive.org/cdx/search/cdx?url=deepseek.com%2F&matchType=exact&from=20230924&to=20230927&filter=statuscode%3A200&output=json)分别做 09-24～27 exact CDX、仅收成功快照；两条实际 HTTP 200 `[]`。缺同期站点正文，不用当下主页或后来仓库代替；只以当期技术原件、具名作者的带日发布或真实公开制品定点重开。

## Books 局部写后交接

- 主线程已独立核对 [Ch14 SPION 实文](../../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由)的 `SF-2023-ARXIV-2309-12578` 与 [Ch28 SAM 实文](../../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)的 `SF-2023-ARXIV-2309-12488`，两条实际 POST 通过。日报作者回读确认各标记唯一，同步到 §3–5；只认这两段入书范围，未改 Books、未自签 §6。
