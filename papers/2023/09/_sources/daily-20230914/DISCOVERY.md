# 2023-09-14 Daily：原榜与首批筛选

源窗北京 2023-09-13，UTC `[2023-09-12T16:00:00Z, 2023-09-13T16:00:00Z)`，名义公告 Tue 09-12 20:00 EDT → Wed 09-13 08:00 BJT。2026-12-16 10:47 BJT 核查。暂停源未访问，不用 Catchup。

## 当期榜

[原始 HTML 回放](https://web.archive.org/web/20230913073221id_/https://arxiv.org/list/cs/new)抓取于 09-13 07:32:21Z，`curl --compressed`读取到三段均为 Wed, 13 Sep 23；按 `dt/dd` 计 280 New / 48 Cross / 212 Replacement。以主题浏览全部标题为边界，先对语言模型、agent/推理、推理系统、训练和多模态同义词收窄，并开首批准入原文题摘，不把 540 当独立新稿数。互证：[PagedAttention 同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.06180)是 `arxiv.content/findable`、09-13 01:23:03Z；[InstaFlow 同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.06380)09-13 01:27:45Z。宽 DataCite 请求一次超时，已由当期 CS 榜独立定位；保留 `stat.ML` 和边缘主题补检，不以此网络错误结束恢复。

## 本轮筛选与定点续做

- [PagedAttention v1](https://arxiv.org/abs/2309.06180v1)投稿 09-12 12:50:04Z，入原榜 New。勿把 [6 月实现/作者博客](https://vllm.ai/blog/2023-06-20-vllm)和 9 月论文叠成两个相同贡献或把 6 月机制挪到 9 月。本文按正式技术报告特有的对照和细节收，§4.5、§6.2–6.4、§7.1–7.3 可抽核。
- 首批 v1 的原榜 ID：`2309.06380, 2309.05858, 2309.05915, 2309.05950, 2309.06123, 2309.06169, 2309.06256`。用 [报告 §4](../../14/README.md#4-证据与知识整合)的精确版本复核；底座模型不同、比较预算不同时不统算。
- [时间数据 tokenization](https://arxiv.org/abs/2309.06236v1)题摘以健康时序 case study 暴露输入表示问题，仅列软嵌入或 multimodal adapter 方向，未披露相对方案或可迁移证据，首轮不保留。[Re-Reading v1](https://arxiv.org/html/2309.06275v1)原先因等长/位置归因不闭而排除；该理由只阻止内部机制采用，不能排除输入预算的正反对照，现已改判入选，确切日期和反例见下。[BHASA](https://arxiv.org/pdf/2309.06085v1)同 New 段，v1 PDF §§3–5 已读，受限语言/文化最小诊断独立于 SeaEval 同题一致性，已纳入。
- Replacement 具名：`2304.11277` FSDP v2、`2212.07919` ROSCOE v2、`2309.03905` ImageBind-LLM v2 原榜实列且精确提交 UTC 分别 09-12 16:28:00、09-12 15:08:46、09-11 20:25:16；`2307.00398` ProbVLM、`2309.02654` Zero-Resource Hallucination 也实列。重开各自 v1/v2 所改技术命题，不使用根 DOI 反推此次修订。
- 当窗有效 repo refs：[Moonshot master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z) `4501715f7ca55f891990701e91a8bc58b37a7656`、[ERNIE release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z) `c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe` 和 [ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z) `cb8e8b43c0951b32614f25c03e1ab593a0603a1c`；三者实测 `commitGroups=[]`、`hasNextPage=false`，仅界定项目，不替代机构档。
- [Qwen main](https://github.com/QwenLM/Qwen/commits/main/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z)显示 11 条，10 条实为北京 09-12；[Qwen-VL master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-12T16%3A00%3A00Z&until=2023-09-13T16%3A00%3A00Z)显示 2 条，有 1 条窗外。两者 ref 有效且无续页；两条当窗补丁仅往 README 首部加占位提示，不改变下载链接、代码、训练制品或评估。权重后续另核。
- 权重本日复查：[7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[VL-Chat-Int4](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat-Int4/commits/main)返回 30/36/50/25 条可见修订，UTC 窗内为空。Seed 用前端 `x-tt-locale: US` 取 2023 type 1 得 11 条、无续页，09-13 不在标日序列；US/CN type 2 和 CN type 1 成功空，仅定界当前接口。
- [FSDP v1](https://arxiv.org/html/2304.11277v1)/[v2](https://arxiv.org/html/2304.11277v2)的正式 DOI 与代码入口更新不是准入依据；v2 §5.1 更正 768B 稀疏参数的处理归属，只有 550M 稠密参数由推荐实验的 FSDP 负责；§5.2 指明 11B T5，§4.4 常驻按各本地分片和计。按对结论的实质更正纳入而不重评分。[ProbVLM v2](https://arxiv.org/html/2307.00398v2)（v2 提交 09-12 15:46:23Z）确在原榜 Replacement；与 [v1](https://arxiv.org/html/2307.00398v1)比，附录 A/Eq.18 新披露跨模态损失的局部近似，B 增多底座和迁移对照；仅采确切 v2 附录，重要修订见日报。
- [ROSCOE v1](https://arxiv.org/html/2212.07919v1)/[v2](https://arxiv.org/html/2212.07919v2)规范化正文及表格比较，实质可见变化是标注者说明以及 SimCSE 制品链接，不是新评估协议；[HF 提交列表](https://huggingface.co/api/models/facebook/roscoe-512-roberta-base/commits/main)权重首次提交 2022-10-26，最后 README 更新 2023-01-12；本修订作为可追溯性补充，关闭不列。
- [ImageBind-LLM v1](https://arxiv.org/html/2309.03905v1)/[v2](https://arxiv.org/html/2309.03905v2)表格数字行未见变化，正文及表格改了 LLaMA-Adapter 对照名称和引用；旧版的具体对照身份不可再直接引用，但没出现新数值、重跑证据或 binding 机制，留作出处更正，不写成新的对比优势。[Zero-Resource v1](https://arxiv.org/html/2309.02654v1)/[v2](https://arxiv.org/html/2309.02654v2)的可读方法、数据和计分段文字同一，未见核心结论变动，排除重复；仍不以网页文本比较证明逐字的 PDF 完全相等。
- Anthropic `www.anthropic.com/research` 按 exact CDX 查询北京本窗相邻 UTC 日期（09-12～14，status=200），得到三份当窗抓取 [01:42:43Z](https://web.archive.org/web/20230913014243id_/https://www.anthropic.com/research)、[04:22:43Z](https://web.archive.org/web/20230913042243id_/https://www.anthropic.com/research)、[12:31:47Z](https://web.archive.org/web/20230913123147id_/https://www.anthropic.com/research)。实际展开 `/index/` 带日期的正文链接，最晚一份 23 篇、最新为 08-08，无 09-13；抓取截至北京 20:31，不宣称当日最后时段或整个站点阴性。独立同窗查询 `www.deepseek.com/`、`www.zhipuai.cn/zh/research`、`www.minimax.io/blog` 和 `arxiv.org/list/stat.ML/new` exact CDX 200 JSON 各为 `[]`，仅说明所查精确路径的归档无结果；重开条件见 §2，不因此宣布来源无内容。

## stat.ML 替代切片

本会话新增，待交叉复核。[官方月榜](https://arxiv.org/list/stat.ML/2023-09?skip=0&show=500)一次读至 344/344 唯一 ID；[DOI 登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-12T16%3A00%3A00Z+TO+2023-09-13T16%3A00%3A00Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Cregistered&page%5Bsize%5D=1000)投影 `doi,titles,registered`，777 条、1 页，按 ID 交集为 14。月榜与今天登记元数据都不证明当期分栏或旧文章版更；名单标题只作主题裁剪。

- 新增 [2309.06166v1](https://arxiv.org/abs/2309.06166v1)，主 `cs.LG`、交叉 `stat.ML`。作者侧重新解析同期 CS 原档，在 `New submissions for Wed, 13 Sep 23` 段直接见 [#184](https://web.archive.org/web/20230913073221id_/https://arxiv.org/list/cs/new#item184)，CS 与补查命中仅计一次。v1 09-12 12:23:49Z，名义公告最早 09-13 00:00Z，[DOI `arxiv.content/findable`](https://api.datacite.org/dois/10.48550/arXiv.2309.06166)登记 09-13 01:22:44Z，两边均在目标北京日。只采用防御认证条件和结果的正反侧，证据及处置的非作者回执见当日报告 §6；这不核准 stat.ML 整个切片。
- [2309.06240v1 PDF §§II–III/Figs.2–4](https://arxiv.org/pdf/2309.06240v1)的 QM9 反例确有增量：100 等样本分箱按预测不确定度看，二阶 z 分数通过区间的箱占 0.86；按分子质量看降到约 0.60，并有局部过估。其判据是给定切分下回归标准化残差的二阶矩；[2303.07170v1](https://arxiv.org/abs/2303.07170v1)已公开区分按不确定度与输入特征的校准。因此这是对旧区分的化学回归实例，不认定全文重复，也不把例子纳作 LLM 评估的新机制；排除。
- [2309.05751v1 PDF §2/Theorems 5、7，§3.1](https://arxiv.org/pdf/2309.05751v1)：对 i.i.d. 有界支持的同类/异类成对监督，先高斯随机投影，再比较压缩后的度量学习；投影维度小可以压低复杂度，压缩失真却能推高经验误差。作者用合成椭球、LMNN 与 1-NN 型读出检验取舍，不覆盖嵌入量化索引、top-k 近邻召回或 query/document 非同分布；与 RAG 邻接但不能迁移为其消费者保证，排除。
- [2309.05795v1](https://arxiv.org/abs/2309.05795v1)仅到题摘的最坏情形复杂度下界筛选，未取任何操作性细节。其余代表排除为临床/交通的领域模型、纯物理过程、经典 GLM/稀疏回归或无基础模型接口的 bandit 任务，不把十四条全投入深审。

## 作者续跑与来源停止点

2026-12-16 16:47 BJT 后按原窗定点。保留 §6 原局部回执不动；以下是作者核查，不是独立验收。

- Re-Reading：同期 CS 的 Wed, 13 Sep 三段实际解析，[New #225](https://web.archive.org/web/20230913073221id_/https://arxiv.org/list/cs/new#item225)唯一确定本窗；[v1 提交](https://arxiv.org/abs/2309.06275v1) 09-12 14:36:23Z，[同 ID DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.06275) `arxiv.content/findable`、`registered=2023-09-13T01:25:18.000Z` 是旁证。改判依据是 [v1 Table 5](https://arxiv.org/html/2309.06275v1#S4.SS4)在 ChatGPT + SC 内的 GSM Vanilla 负向、CoT 正向；Table 3 多次重复不单调、T6 改措辞亦变长度/位置，故只保预算边界，拒绝注意力因果。已对读实际 Ch74 输入重读段，不把后来的等长对照倒填入 v1。
- Stable Audio：从限定本日和模型机制的具名补检命中 [技术说明](https://stability.ai/research/stable-audio-efficient-timing-latent-diffusion) 与 [发布公告](https://stability.ai/news-updates/stable-audio-using-ai-to-generate-music)，实际页面的 `datePublished` 均为 `2023-09-13T08:15:00+0000`，可见日期同为 Sep 13；不把后改时间当新首发。两页一项，限秒级裁剪起点/原片时长的条件设计，观察为作者演示而非匹配消融。后来 [2402.04825](https://arxiv.org/abs/2402.04825v1) 属窗外技术报告，只用于识别材料关系；不采用其结果或假定两版 A100 指标同口径，不改任何旧日期。
- Qwen：补读 [阿里云开发者社区当日条目](https://developer.aliyun.com/article/1326956)的开放事件及 [阿里集团 4 月模型发布](https://home.alibabagroup.com/en-US/document-1582482069362049024)作早期身份。能支持当日开放已存在的服务；备案、可体验范围及合作意向不证明权重更新、接口契约变更或新训练方法，也不拿现时 API 当当日证据。与两条 README 占位提交分开，排除技术候选。
- Google Publications：以北京时间本日两侧 UTC 日期 `20230912..20230915` 对 `research.google/pubs/`、`research.google/publications/`、`research.google.com/pubs/papers.html`、`ai.google/research/pubs/` 发 Wayback CDX `matchType=exact&filter=statuscode:200&output=json`，均 HTTP 200、`[]`；当前 [2023 Publications 入口](https://research.google/pubs/?year=2023)仅见年份等筛选，未见日级公开窗口，具名站内日期检索未恢复可用官方条目。Blog 月档和 DeepMind 第 9 页按日报 §2 停；收到本日 Publications 原档或带日期官方条目才重开相应切片。
- stat.ML：同批 exact CDX 重核 `arxiv.org/list/stat.ML/new`，并查 `export.arxiv.org/list/stat.ML/new`、`arxiv.org/list/stat.ML/recent`、`arxiv.org/list/stat/new`、`arxiv.org/list/stat/recent`，均 200 `[]`。停在上节的 14 条登记交集及已具名的 CS 原榜，不能据此断言仅列在统计主榜的修订为空；用同期官方日榜、等价镜像或具名版本公告定点恢复。
- Seed 已处理可见论文目录切片；另查 `seed.bytedance.com/en/blog` 与 `ernie.baidu.com/blog/zh/` 的相同 CDX 查询均 200 `[]`，本日具名站点补检未恢复技术正文。各自等待 2023 当窗技术博客原件；不把当前目录或新代 ERNIE 分支代作当窗机构全覆盖。其他档案缺口和暂停授权见日报 §2/§5；未访问暂停来源，不用 Catchup。
- 机构备选头：09-12～16 对 `www.anthropic.com/research` 仍仅返原三份；`ai.meta.com/research/` 有 [09-14 05:25:34Z 回放](https://web.archive.org/web/20230914052534id_/https://ai.meta.com/research/)，标题确为 Research - Meta AI，HTML 未检到 09-13 常见日期拼写；是次日主页，不能替代本窗出版切片。该批其余精确入口 `research.facebook.com/publications/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/research`、`ernie.baidu.com/blog/zh/`、`research.baidu.com/Blog`、`www.minimaxi.com/blog` 均 200 `[]`。只记录被测 URL 和范围，不把无快照写成无研究。

## CS 原榜补检与取舍

只对已恢复本窗原 HTML 定点复核标题线索：语言/基础模型、生成与图像条件、长上下文与 KV、训练/并行、提示和反馈；用 New/Cross/Replacement 分栏定位，不另跑其他日期或把含词结果逐篇深读。以下四个实见于 New 段；日期来自同一原榜而非提交年月日：

- [PhotoVerse 2309.05793v1](https://arxiv.org/html/2309.05793v1)：确认同时走文本伪 token 和独立图像条件，免逐对象线上调参非首例；T1 人像代理消融与附录 B–C 小样本人评支持受限新增，不采用跨论文速度比较。作者单位列 ByteDance 等，不据此认定由 Seed 目录发布；按 arXiv 单一来源家族入选。
- [Strategic Behavior 2309.05898v1](https://arxiv.org/html/2309.05898v1)：支付矩阵×叙事两因素、300 初始化/格，§§2–3/T1 的方向差异改变提示稳健性的测量设计。只取单步选择，不采用内部策略归因。
- [Generative Data Augmentation 2309.06358v1](https://arxiv.org/pdf/2309.06358v1)：T1–2 分开纯合成与追加，正反侧都保留；固定 epochs 不等固定训练更新数。提交 09-03 不覆盖同期 New 公告的可见证据。
- [Iterative Feedback Learning 2309.06384v1](https://arxiv.org/html/2309.06384v1)：ALCE 度量不是新增；§3.3/T6 的分项反馈过程及引用/答案覆盖反侧改变改写验收口径，不采用所有分数同涨或延迟节省。

代表关闭项：[`2309.05922v1`](https://arxiv.org/abs/2309.05922v1) 是幻觉分类/评价/缓解综述，未在题摘显示统一干预或独立反证；[`2309.06364v1`](https://arxiv.org/pdf/2309.06364v1) 将已知的 algorithmic fidelity 与 hyper-accuracy 用于健康访谈的主题、结构、语调比较，作者领域对照不是新的基础模型评估方法，也不把健康访谈结论移作 LLM 服务保证；[`2309.05958v1`](https://arxiv.org/abs/2309.05958v1) 重用 Moral Machine 测四模型与人类在特定情境的偏好，不给控制层或实车协议；[`2309.06424v1`](https://arxiv.org/abs/2309.06424v1) 用现有 SemanticCloneBench、人评和 few-shot 衡量 GPT-3 代码变体，未给跨消费任务的行为等价校验。显然域外仅保标题分类：`2309.05689` 科学问题、`2309.05904`/ `2309.06419` 放射专科、Cross 的 `2309.06126` 天文专科。明确攻击构造信号 `2309.06135` 和 Replacement `2302.05319` 只保 ID 与范围排除，未打开操作性正文、不作防御采纳证据。

Replacement [`2309.03224`](https://arxiv.org/abs/2309.03224) 查版本记录固化为 v3；对比 [v2 PDF](https://arxiv.org/pdf/2309.03224v2) 和 [v3 PDF](https://arxiv.org/pdf/2309.03224v3) 的 15 页文本导出，差异是版本页眉与实验结果第 2 点的断行/空白；数字、方法和主要表格均未变，关闭 v3 实质修订准入。仅断言此次所见版本差额，不挪 v1 或重认作当窗首发。
