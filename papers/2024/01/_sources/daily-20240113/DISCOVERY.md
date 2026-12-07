# 2024-01-13 Daily｜发现与首批准入

本日由接力 `ASD-DAILY-2024-0102-RELAY` 的当前作者继续。窗口是北京时间 2024-01-12；不继承相邻日或旧 Weekly 的候选、评分或覆盖。

## 原榜及停止位置

- [Wayback 定位回执](https://archive.org/wayback/available?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&timestamp=20240112120000) 返回 `20240112115518`；[原样重放](https://web.archive.org/web/20240112115518id_/https://arxiv.org/list/cs/new) 已下载，SHA-256 `83f7584c26936498f3a45c37cc5e255e52e669813f24e32b8f156f70c2dbafd8`，页面 dateline 与三个段头均为 Fri, 12 Jan 24。页首总计 576，显示 1–576，New 1–310、Cross 311–384、Replace 385–576。本页末项 576；不是按提交日、抓取日或检索推荐日归档。
- [当期官方规则的历史版本](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 指星期四 20:00 ET 公告，正常最早为北京星期五 09:00；01-15 ET 的延期只影响后窗日程。01-12 此处用实际原榜，不由规则代替名单。Cross 先去事件重复；Replace 原榜不带版本时须回原历史、日期和准确稿，不因榜列出现就记新的首发。
- 已跑整页的主题标题查漏，入口是 LLM/基础模型架构及训练、稀疏专家与量化、推理 GPU/缓存与编译、数据/评测、VLM/视频与生成、检索与协作。再读相关题摘决定范围和实际增量；576 为原榜宽条目数，不是逐项审阅量。首批只固定以下已读材料与代表性排除，余项仍待收口。单类 cs.CL 的同日档案定位只返回 2023-12-21，未当作本日来源；主证据为综合 cs 原榜。
- 共享原件 `/private/tmp/asd240102-boards/20240112-20240112051113.html` 的 SHA-256 虽与此前取得的 11:55:18Z 重放正文相同，抓取请求时间不能互相替代。复算正文两者同为 Fri, 12 Jan 24，576 个唯一 `dt` ID，三栏末条 `2401.06129`、`2401.06098`、`2401.05254`，均低于 2,000 条上限且含完整页尾。

## 首批交独立校准

以下是准入建议，尚非已审结论。N/C/R 是 New/Cross/Replace，数字是原榜锚点。

| 身份 | 处理 | 具体依据 |
| --- | --- | --- |
| [N289 DeepSeekMoE](https://arxiv.org/abs/2401.06066v1) | 拟入选，深入 | 经典 top-k 的专家中间维度和组合数绑定；小专家配合常驻共享专家，把等量活跃 FFN 预算重新分给路由组合和通用知识。核同预算消融，区分激活计算与部署时延；先排查更早官方全文。 |
| [N304 AQLM](https://arxiv.org/abs/2401.06118v1) | 拟入选，深入 | 极低位下标量码本的分辨率不足；多码本向量加和给同一存储预算另一种误差/核成本选择，不能只报 PPL。 |
| [N258 HAP](https://arxiv.org/abs/2401.05965v1) | 拟入选，深入 | 同构 sharding 的平均划分不等于异构计算与链路最优；联合定比例、collective 与程序搜索，需核哪些是同硬件基线而非多卡本身的收益。 |
| [N288 预训练污染](https://arxiv.org/abs/2401.06059v1) | 拟入选，深入 | 用从头预训练改变污染剂量，分开普通输入与含目标答案的污染；影响评估重合阈值的解释，不能从受控 GPT-2 推出线上模型污染率。 |
| [N20 Intel GPU 推理](https://arxiv.org/abs/2401.05391v1) | 拟入选，标准或深入待核 | 请求前缀与增长解码状态拆开，并配合 SDPA 数据路径；相比默认推理库的总差额不能归给单一优化。 |
| [N95 微调遗忘](https://arxiv.org/abs/2401.05605v1) | 拟入选，标准或深入待核 | 参数更新少不保证行为回归少；同实验区分更新步数与可训练参数量。验证拟合适用域，不引用安全操作细节。 |
| [N298 Patchscope](https://arxiv.org/abs/2401.06102v1) | 拟入选，深入 | 固定词表投影的可解释性测试受目标层、模板和可表达输出限制；改变读取位置和上下文，把表征中可解码信息与行为证据分开。 |
| [N305 TOFU](https://arxiv.org/abs/2401.06121v1) | 拟入选，标准或深入待核 | 拒答不等价于擦除；用未接触待删数据的重训对照以及保留集、遗忘集两端指标检验方法。 |
| [N24 学生代码理解评估](https://arxiv.org/abs/2401.05399v1) | 排除：领域应用 | 题摘比较现成 LLM 提示与 STS 模型对学生回答的打分；未给可改变模型、Agent 执行、通用评价归因的机制或证据。 |
| C330 晶体生成 | 排除：阶段范围 | 标题和分类明确为材料领域生成；不以扩散关键词绕开 AI for Science 暂缓。 |
| C319 生物生成；N250 攻击 | 排除：安全边界 | 只保留原榜序号供独立核查身份，不提取、转载或试验方法。 |
| N77 Anthropic 安全信号 | 限防御聚合，待校准 | 原榜证明 arXiv 载体当日出现；[官方介绍](https://www.anthropic.com/news/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training) 标 01-14，不回填当日。若纳入只审防御聚合：通过常见后训练不等于未见情景中风险消失；不采用构造、触发、规避或攻击流程。 |

首批独立结果见 [Aquinas 回执](INDEPENDENT_FIRST.md)：七篇新稿、N77 的防御侧边界、N289 的重要修订、代表排除和 Ch27 单行写后。不是整日通过。其余主题、相关 Replace、机构每日入口和正式非作者复核仍未闭环。混元停止；不扫每周组，不用 Catchup。

## 第一次更正：同家族的较早正文

N289 不作为当窗新论文。已串流解析 [UTC 01-11 03 时原始事件](https://data.gharchive.org/2024-01-11-3.json.gz) 和 [04 时原始事件](https://data.gharchive.org/2024-01-11-4.json.gz)。`deepseek-ai/DeepSeek-MoE` 的 public 事件 `34734201076` 为 `03:44:02Z`；公开 PushEvent `34734534617` 为 `04:06:55Z`，`refs/heads/main` 的头为 `75fe19cfe9f9315d76d2f8c623e1422067cf2419`。后一时刻为北京 01-11 12:06:55；不是用 commit 自报时间代公开。
[不可变树](https://api.github.com/repos/deepseek-ai/DeepSeek-MoE/git/trees/75fe19cfe9f9315d76d2f8c623e1422067cf2419?recursive=1)列 `DeepSeekMoE.pdf`，取回[固定作者 PDF](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-MoE/75fe19cfe9f9315d76d2f8c623e1422067cf2419/DeepSeekMoE.pdf) 588,920 字节，git blob `e6d45aabd9cad8b104086fa9aa77ee4b06b7e1ba`、SHA-256 `9cb4ab52a428d61f4e7c2f586bb9a0f5e06958a8e5c32983f959beaf18fefdc2`。此证据交对应 01-12 报告作者，本文不改该日。后载体如有重要修订须看实际内容差，不因 PDF 字节或公告渠道变化认定。

实取 [arXiv 精确 v1 PDF](https://arxiv.org/pdf/2401.06066v1)，SHA-256 `a64b509e1410d09cf5b70570788d27790985fb9808ce436b9da8de73f2eed651`。两份都是 33 页；PDFKit 对读 pp.22–23，旧稿已有 142B 半激活和同表 374.6T，v1 增加与 67B Dense 的 18.2% 限定比较，故本日仍列重要修订，不重计首发或假称新实验。见[日报 §4](../../13/README.md#4-证据与知识整合)。

本窗补核 [01-12 03 UTC 原始事件](https://data.gharchive.org/2024-01-12-3.json.gz)：公开 PushEvent `34766649782`（03:14:04Z，北京 11:14:04）指向 [e3e4f59 作者仓固定 PDF](https://raw.githubusercontent.com/deepseek-ai/DeepSeek-MoE/e3e4f59b82cc84dad0673b12582d5ccaee8a6028/DeepSeekMoE.pdf)，SHA-256 与上述 arXiv v1 PDF 逐字节相同。同窗、同修订正文，不重复计数；push 只限定可观察的公开上界，不宣称精确首发。[01-12 06 UTC 原始事件](https://data.gharchive.org/2024-01-12-6.json.gz)的公开 PushEvent `34769681427`（06:46:56Z）指向 [4b411c7 的单行 README 改动](https://github.com/deepseek-ai/DeepSeek-MoE/commit/4b411c7d2bed2afa49af93a8bce35d19d100c895)，只是把已有训练 token 串补为英中语料描述，没有变 checkpoint 或机制。尺寸与 model card 已有的内容不等公开发布时刻；项目 commit 检查不是 DeepSeek 全机构历史目录。

## Ch27 引文写后核对

- `TRAIN-DATA`：主会话独占写入 [Ch27 原参考列表](../../../../../books/part-04-training-system/27-data.md)中 2401.06059 的引用。01-13 作者非该改动写入者，实读当前第 2474 行、前后三条参考及该 hunk：旧署名 Zekun Deng et al. 改为 Minhao Jiang et al.，标 arXiv v1 并固定 `/abs/2401.06059v1`，原题名、年份和位置不变；此 hunk 只替换这一行。[arXiv 精确 v1](https://arxiv.org/abs/2401.06059v1)列 Minhao Jiang 为第一作者，提交历史只列 v1。`git diff --check -- books/part-04-training-system/27-data.md docs/LEARNING_STATE.md` 重跑通过。不归属或改写工作树中其它已有差分。
- 上述只验参考归因和入口，不签报告 §6，也不是机制整合。Ch27 正文已区分题面/答案重合、匹配层级、过滤前后分母及分层评估；本论文与这些论点的净差额仍需按 N288 单独看输入污染、含答案污染与重复次数的受控对照和反例，再定 Books 处置。01-13 作者未编辑共享书稿。

### Ch27 机制差额：待独立写前判断

实读 [Ch27 的污染因果段](../../../../../books/part-04-training-system/27-data.md#contamination-为什么破坏评估因果)及相邻的过滤富集、功能记忆论点。正文开头已区分题面、答案、变体及检测阈值，后文已要求保前后分母与重复暴露。原文还未明确要求分开报告「仅题面」与「同评测提示和答案」的重合切片，也未据同对照展现收益不单调。建议 owner 仅核这一增量：如果 adoption 成立，可把两种重合人口作为已有 contaminated/clean 规则的细分；原因是 N288 的 Table 2 中两种污染的排序跨任务改变。仍限受控 GPT-2-small，不能估任意基座污染、通用阈值或自动修复。写前、真实写后由主会话协调独立角色，作者未改 Ch27。

### 另外两条窄 Books 判断：待独立写前核验

- N152：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 视频编辑条件分支](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)已分原视频/编辑条件及空间目标。差额候选是「空间范围还决定每处保留多少去噪和 token 计算」，并需保留全局编辑、原比较的基础优化和序列内部选参费用；不能采用论文对原始 FateZero 的整体倍率证明局部机制。拟仅核这一取舍，不新增章节。
- N310：`TRAIN-DATA` [Ch27 真实视频派生监督段](../../../../../books/part-04-training-system/27-data.md)已记 teacher、原视频和时间支持。差额候选是「固定同视频集合，替换 caption 后要重测数据量—目标技能曲线」，比较 VideoCC alt-text/适配前/适配后，保留任务及视频来源互斥边界。不采通用的百倍数据节省、原图真值或端到端总省费。两章均未写，需主会话先指定独立写前、公认采用边界及写后复核。

## 机构续查与恢复条件

- Anthropic：当期 [研究目录 01-19 原档](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research)可见本主题的机构介绍及较早项，而非本日新机构论文目录。同一 slug 的同期 `publishedOn=2024-01-14T22:10:00.000Z` 落北京 01-15；[现页](https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training)标 01-14。两字段均不支持把机构介绍归入本窗；不影响 N77 的原榜归属，不采用攻击细节。历史覆盖限上述可见段和针对同家族的核查。
- Google：[一月份 Blog](https://research.google/blog/2024/01/) 中 01-12 AMIE 只帮助确定临床应用边界；[DeepMind 新闻](https://deepmind.google/blog/page/9/)与[下页](https://deepmind.google/blog/page/10/)过本窗，不能替代 [DeepMind Publications](https://deepmind.google/research/publications/) 和 [Google Research Publications](https://research.google/pubs/) 所缺的历史日切片。以后取得当期正式目录、带日期的主线原文时仅重开对应记录。
- Meta：[01-19 原样档](https://web.archive.org/web/20240119022346id_/https://ai.meta.com/research/) 的 239,722 字节正文为策展清单，不是按目标日的历史列表。须有实际历史日期列表或带明确日期的具名原件再重开。
- Qwen：[博客第 8 页](https://qwenlm.github.io/blog/page/8/)至[第 9 页末](https://qwenlm.github.io/blog/page/9/)的最近 2024 日期为 01-23；[Qwen](https://api.github.com/repos/QwenLM/Qwen/commits?since=2024-01-11T16:00:00Z&until=2024-01-12T15:59:59Z&per_page=100) 与 [Qwen-VL](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2024-01-11T16:00:00Z&until=2024-01-12T15:59:59Z&per_page=100) 当前接口窗口结果均为空数组，没有靠其他日零命中替代本窗查询；仅覆盖这两个项目与所查博客。
- DeepSeek：[DeepSeek-LLM 日切片](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM/commits?since=2024-01-11T16:00:00Z&until=2024-01-12T15:59:59Z&per_page=100)为空；DeepSeekMoE 同窗公开证据见上。独立历史发布目录未恢复，不以项目证据覆盖其余公告。
- Moonshot：[01-18 旧站档](https://web.archive.org/web/20240118134234id_/https://kimi.moonshot.cn/)只给前端壳，现 Kimi Platform Blog 不包含本日 2024 历史。须历史技术目录或可绑定当时公开的具名原件。
- 智谱：[Research](https://www.zhipuai.cn/zh/research)没有可审本日日期切片，[ChatGLM3 当窗项目查询](https://api.github.com/repos/zai-org/ChatGLM3/commits?since=2024-01-11T16:00:00Z&until=2024-01-12T15:59:59Z&per_page=100)为空。项目切片不代官方历史目录。
- Seed：[论文 2024 升序](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)以公开 `x-tt-locale: US` 的缓存三页实取 18/17/12，声明 52，最早 `ArticleMeta.PublishDate=1705593600000`（北京 01-19），`x-tt-locale: CN` 同三页无实体；[博客同年日序接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=false)的 US 页面实取 1/1、CN 0/2/0，声明 31/43，以上所见日期均不在本窗，按 `has_more=false` 停。请求头由[官网前端 bundle](https://lf-flow-web-cdn.doubao.com/obj/flow-doubao/deploy/flow/ai_official_website/88329/static/js/main.be78e076.js)公开映射 `en→US`、`zh→CN`；独立重放无 Cookie，论文第一页 US/CN 响应与缓存逐字节一致。缺未返历史实体，只有当期可复查的实体清单或具名事件正文才重开。
- 百度：[01-14 相邻旧站原档](https://web.archive.org/web/20240114134503id_/https://yiyan.baidu.com/)为 1,812 字节 JS 外壳，[ERNIE 项目本窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2024-01-11T16:00:00Z&until=2024-01-12T15:59:59Z&per_page=100)空；仍缺当日技术档，等有数据的目录原件或带日期的官方公告。
- MiniMax：[目标日原样档](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)为 379 字节占位首页，当前 [Blog](https://www.minimax.io/blog)不是目标日期历史清单。恢复当日真实技术原档或具名第一方原文才重开。

上述缺目录的行仅认可列出的切片，不承担无遗漏、正向证据、Books 或性能/安全判断。混元不重开。

## 本窗续跑题摘和替换稿

沿原榜三栏至 576 末，截至本续跑：用题名以及分类与同义主题的二次扫描找潜在贡献，再对下列相关项读题摘。以下是候选闸门与剩余具体工作，不将 576 条变成逐项审阅队列。

| 榜位和精确身份 | 本窗处置或下一个判定 |
| --- | --- |
| [N100](https://arxiv.org/html/2401.05618v1)、[N162](https://arxiv.org/html/2401.05749v1)、[N248](https://arxiv.org/html/2401.05946v1)、[N299](https://arxiv.org/html/2401.06104v1) | 已按精确 v1 完成作者证据段：分别是精简提示退化、多路平行语料偏差、预测图错误归并、定容 KV 的任务反侧。待非作者证据与 Books 处置核验。 |
| [N47](https://arxiv.org/abs/2401.05467v1)、[N55](https://arxiv.org/abs/2401.05507v1)、[N208](https://arxiv.org/html/2401.05856v1)、[N246](https://arxiv.org/html/2401.05940v1) | 分别核选择性人工纠正能否真替代部分 Agent 模块、把开放分析改成可自动评分的评价漏项、RAG 案例能否定位故障归因边界、代码语义一致性是否由常规生成成绩遮蔽。不能仅因是 benchmark/经验报告排除。 |
| [N9](https://arxiv.org/html/2401.05357v1)、[N59](https://arxiv.org/html/2401.05518v1) | 核查 NVM 选择性写验的精度—部署成本是否可用于本主线；核相关低比特通信的收敛假设、信息交换和训练通信开销，不将理论 bit 复杂度当分布式 LLM 运行结果。 |
| [N125](https://arxiv.org/abs/2401.05669v1)、[N128](https://arxiv.org/html/2401.05675v1)、[N175](https://arxiv.org/html/2401.05779v1)、[N180](https://arxiv.org/html/2401.05792v1)、[N292](https://arxiv.org/html/2401.06080v1)、[N293](https://arxiv.org/html/2401.06081v1) | 分别核概念预测 objective、多个图像 reward 的 Pareto 取舍、扩散遗忘/保留反事实、多语共享表示与语言身份的线性干预、reward 标签歧义、最小改写产生的 token 级训练信号。暂只用 v1；重要新修订另查公开事件。 |
| [N81](https://arxiv.org/abs/2401.05577v1)、[N85](https://arxiv.org/html/2401.05583v1)、[N152](https://arxiv.org/html/2401.05735v1)、[N153](https://arxiv.org/abs/2401.05736v1)、[N230](https://arxiv.org/abs/2401.05899v1)、[N281](https://arxiv.org/html/2401.06035v1)、[N300](https://arxiv.org/abs/2401.06105v1)、[N309](https://arxiv.org/abs/2401.06127v1)、[N310](https://arxiv.org/html/2401.06129v1) | 多模态、世界模型与动作：按是否改变训练—推理接口、图/状态表达、动作外推、算力分配和数据蒸馏判断。特别核 N81 是否只是场景指标、N85 几何约束和成本、N152 选择性采样与 token merge、N230 的线性 MDP 条件、N310 自标注收益的对照人口。 |
| [N74](https://arxiv.org/abs/2401.05561v1)、[N270](https://arxiv.org/abs/2401.05998v1)、N306 | 评价/安全信号：只核防御聚合及评价盲区；分别关注正常使用被错拒、额外推理与异质独立性的防御边界、解释可审计性。严禁提取可操作攻击、规避或复现。 |
| N37、N43、N76、N91、N138、N168、N174、N193、N212、C323 | 代表性的排除理由：N37/N138 为特定工业编程和监控任务，篇内具体约束不能作通用 LLM 系统保证；N43/N174 主题分类与综述未验证新机制；N76 的金融主体仿真及 N193 的简化问答控制未验证 foundation-model/Agent 的可迁移执行机制；N91/N212 的特定语言翻译路径/适配未显示改变通用机制；N168 测用户偏好而非检索/生成正确性；C323 聚合多解和工具再选的数学管线，题摘未给与等预算候选/工具对照的通用机制增量。N250、C319 按首批安全排除，不展开。 |

**替换稿的版本定位。** 以原榜 R 锚点证当日确有替换事件，以下比较是回官方 history 把版本与当日正常公告截止联合定位；提交时间不当公告日期，也不使用后续最新版。若当前标题、摘要或备注不够判断语义，则仅补精确两版的相关位置。下面为已定位的差分队列，尚不表示版本变化有贡献或都已深入。

| 精确论文 ID | 上一版 → 窗内拟核版本 |
| --- | --- |
| `2301.13330`、`2302.14383`、`2303.06982` | v1→v2、v2→v3、v2→v3 |
| `2305.05352`、`2305.16297`、`2305.17147`、`2305.17333` | v4→v5、v2→v3、v2→v3、v2→v3 |
| `2306.01684`、`2306.09086`、`2307.01849`、`2308.11339`、`2309.09182` | v1→v2、v1→v2、v2→v3、v2→v3、v1→v2 |
| `2310.06266`、`2310.13183`、`2310.13191`、`2311.01459`、`2311.03220`、`2311.03774`、`2311.07102` | v1→v2、v1→v2、v2→v3、v1→v2、v2→v3、v1→v2、v1→v2 |
| `2312.02133`、`2312.08048`、`2312.09075`、`2312.09507`、`2312.10813`、`2401.04621` | v1→v2、v2→v3、v1→v2、v2→v3、v1→v2、v1→v2 |

仍需处理已命中的其他相关题摘或版本信号；公开论文在手、还未读到决定性位置，属于可执行待办，不列为外部缺口。

### 已完成的续跑差分

- 上表 N55、N59、N152、N208、N246、N292、N293、N310 已读精确 v1 的必要对照并进入[日报证据段](../../13/README.md#4-证据与知识整合)；不再列作作者证据待办。N152 与 N310 待独立证明 Books 净增，须主会话协调共享写入。
- [MeZO v2](https://arxiv.org/html/2305.17333v2)→[v3](https://arxiv.org/html/2305.17333v3) 及 [StyleAligned v1](https://arxiv.org/html/2312.02133v1)→[v2](https://arxiv.org/html/2312.02133v2) 修正受影响的表/搜索范围和注意力公式，已按重要修订进入日报，无重复评分。
- [CodeFuse v1](https://arxiv.org/html/2310.06266v1)→[v2](https://arxiv.org/html/2310.06266v2)、[随机剪枝 v1](https://arxiv.org/html/2310.13183v1)→[v2](https://arxiv.org/html/2310.13183v2)、[稳健剪枝 v2](https://arxiv.org/html/2310.13191v2)→[v3](https://arxiv.org/html/2310.13191v3)：对两版正文提取逐行比较，实质差只为会议/版权元数据或致谢，算法与证据未变，不入候选。
- [高效视觉语言适配 v1](https://arxiv.org/html/2312.10813v1)→[v2](https://arxiv.org/html/2312.10813v2)、[DebugBench v1](https://arxiv.org/html/2401.04621v1)→[v2](https://arxiv.org/html/2401.04621v2)：前者补正文 Fig. 5 交叉引用，后者署名与机构元数据改动；对读正文未变，不入候选。
- [掩码声学预训练 v2](https://arxiv.org/html/2303.06982v2)→[v3](https://arxiv.org/html/2303.06982v3)：Table 1 caption 补 SID 非原 SUPERB 划分的评价口径；数值及实验方法段已沿用该划分，无新机制。记作比较边界的澄清，不以它给两协议评分作直接合并。
- N9、N47 已对照 v1 方法与实验、代价段；作者证据见日报。R416、R444、R451 已分别对读 [混合精度上一版](https://arxiv.org/html/2301.13330v1)、[私有合成上一版](https://arxiv.org/html/2306.01684v1)和 [Crossway 上一版](https://arxiv.org/html/2307.01849v2)，新增证据写入日报，不把上一版已载实验重复当新增。
- [基础模型架构分类 v4](https://arxiv.org/html/2305.05352v4)→[v5](https://arxiv.org/html/2305.05352v5)：新增方法描述、组件图与任务/本地数据分类，但内容为设计文献与现有工具的组织；未见新机制/失败条件的独立验证，不因结构图增量入候选。
- [无偏通信压缩 v2](https://arxiv.org/html/2305.16297v2)→[v3](https://arxiv.org/html/2305.16297v3)：对读线性张成假设、Theorem 2 和 Appendix E；对 CANITA 的冲突条件与纠正已在 v2。文献编号和正文表达变动不将这处旧纠错算作本次。
- [Fovea Transformer v1](https://arxiv.org/html/2311.07102v1)→[v2](https://arxiv.org/html/2311.07102v2)：原细粗访问图、摘要评价表及现成 baseline 数值未变；新增致谢和引用维护不是上下文机制修订。

- N74/N270/N306 的评价与防御聚合已进入日报证据段，不处理任何可操作构造；N128、N153、N180、N230、N309 的精确 v1 也已作者侧审阅。

- N81/N85/N125/N175/N281/N300 已完成 v1 的作者侧证据，见日报。临床/安全边界不因引用一般能力材料而改变；EraseDiff 只取一般效用/遗忘对照。

- R478、R508、R535、R536 分别对读 2309.09182v1→v2、2311.03220v2→v3、2312.09075v1→v2、2312.09507v2→v3，实质差分已写入日报。不是看摘要宣布重要。
- [组合表示 v2](https://arxiv.org/html/2302.14383v2)→[v3](https://arxiv.org/html/2302.14383v3)、[价值评价 v2](https://arxiv.org/html/2305.17147v2)→[v3](https://arxiv.org/html/2305.17147v3)：前者改可分解术语与概念图，主要 Tables 1–3 指标和方法对照未变；后者重命名评价框架、原四类值、八模型与主要图未新增独立对照。
- [布局扩散 v1](https://arxiv.org/html/2306.09086v1)→[v2](https://arxiv.org/html/2306.09086v2)、[组合反演 v2](https://arxiv.org/html/2312.08048v2)→[v3](https://arxiv.org/html/2312.08048v3)：同一布局/反演结构与主要实验行，不用段落、图注改写作为新增证据。
- [ProAgent v2](https://arxiv.org/html/2308.11339v2)→[v3](https://arxiv.org/html/2308.11339v3)：两版均已有 Overcooked 人类代理对照、信念校正与计划验证，整理图、文字和附录，不将已有验证过程重新收入。
- [PromptAlign v1](https://arxiv.org/html/2311.01459v1)→[v2](https://arxiv.org/html/2311.01459v2)、[Meta-Adapter v1](https://arxiv.org/html/2311.03774v1)→[v2](https://arxiv.org/html/2311.03774v2)：源统计/分布对齐与在线 prompt 测试的设置没有新增，Meta-Adapter 稿把现成表号/消融说明整理；对应两个主表群和消融值未证新机制。

上表 25 个优先替换族已对读所需版本。其余明确范围外的 R 条目不扩成待办；尚有具体有意义的题摘或版本信号时定点恢复，原件可得不列为外部缺口。两版提取按 `/private/tmp/asd-0113-r-<精确版本>.txt` 定位，正文 HTML 同前缀，不靠文件改名判断事件。

### 二次标题查漏结果

- N32/N94/N137/N172/N173/N178/N290 在第二趟词义发现后读精确 v1，由作者收入报告。N32 只采用防御评价聚合、误报边界和 provenance，不扩读、记录或测试风险构造。
- N4 的人工任务知识图搜索、N68 的代码分类 prompt、N69 的通用可扩展微控制器、N103 的事件相机 FPGA、N191 的单一电阻噪声 CNN 模拟，不纳入主线：不同于 N9 的硬件选择性编程机制，均未给与当前 foundation model 或基础设施关键行为可验证的直接增量。N196 只测医疗 VQA 领域设置，不带回临床应用。N36 从标题可能相关，题摘显示其当前设计与材料范围是特定设计优化，未找到主线所需验证，不提领域优化细节。候选新增或同一理由误排须按 §3.6 只重开受影响集合。
- N58/N155/N163/N226 已对照精确 v1 的机制、对照和边界，写进日报。N214 的适配器在图像/视频的特定风格任务拼合内容与风格条件；其对照未与既有条件路径分出需要新主线解释的净增。N164 精确版 §§III–IV 是图像频带扰动、跨样本关联的组合，所测图像域泛化不识别干预如何改变表示机制，重估混杂后不收入。N302 的静态 ICA 词向量轴次序改善依赖任务和经验聚合方式，所测词汇 benchmark 未触达 contextual model/token 表示设计。N308 为特定口型渲染对照，少样本演示不改变共享训练、推理或多模态表达接口的通用选择，不延伸到个人模仿方法。
- 按需入口不做全站扫描。对所收材料的作者页、精确论文版本和公开项目做了触发与去重核对；当窗未见要求扩充来源组的独立会议批次、运行时 release 或协议事件。迟来具名事件仅重开对应日的该项。现有优先替换稿及代表题摘作者侧已收口，Books 预审和全日独立筛选/证据/状态复核未完成。

## 独立日级范围核对

- 主协调者复算两个实际同日原榜正文，均为 SHA-256 `83f7584c26936498f3a45c37cc5e255e52e669813f24e32b8f156f70c2dbafd8`，576 个唯一 ID，栏尾 310/384/576。最终表的 58 个唯一 ID 匹配原榜 48 New、1 Cross、9 Replace；其中 New 的 DeepSeekMoE 按前日公开根稿对读后只认实质版本变化，因此总计十个重要修订，不按 arXiv 栏位字面推首发。
- 对照[首批准入](INDEPENDENT_FIRST.md)和四批回执，核原候选 57 项，Books 采用的 #4/#16/#21 另有独立写前和实际写后记录。N55/N77 的原件分母/区分已核对到实际正文；C 批 #29/#30/#33/#38/#41 的结果收窄已经落实际日报。末批 #47/#54/#57 的子人口、人评评分和运行条件也已同步。三个 Books 写前「待确认」旧句已对齐到实际正文。
- 抽检范围外/局部项：N1 核精确 v1 摘要与方法评价边界是场景文字识别的给定扰动模型，并非 LLM 与 Agent 的运行说法，只留防御分类；N37 定点核 §4/§6，将编译与确给规范的检查分开，但 40 文件主对照测的是语法通过，不能凭单一工业小场景给通用 Agent 验证收益；N174 是分类与文献归纳，不是新受控结论；N168 测工具偏好不等任务归因，N302 用静态词向量而非 contextual 路由。C319/C330 只核题名、范围及暂缓类，N250 只作安全排除，不读操作细节。保留 C323 原排除的证据轨迹：定点补读 [§4.2/Fig. 3](https://arxiv.org/html/2401.05384v1#S4.SS2)实际有同候选投票和直接选择对照，原先「无对照增量」不成立；Table 1 也实际显示纯文本答对而工具答错的同题交集，故改判入选，单独补证据与复核。这里不声称没被抽到的其它明确排除逐条深审。
- 复核重要替换和纠错以[精确版本对照](#已完成的续跑差分)为界；正文可复查的掩码声学 SID 切片澄清、DebugBench 署名及 CodeFuse 会议信息不等新增任务或机制。已知读者损失纠错和关键安全信号用受影响证据收窄，广列表截词不当证明。「公式/表值/调用条件变了」也不变相计作新首发。
- 复算 [OpenAI RSS](https://openai.com/news/rss.xml) 1,441 项中本窗仅 Digital Green；其官网的业务数字并非模型/RAG 因果效用。核 Anthropic 日期区别与 Seed 末页/最早实体；其它有同期可见/项目入口仍无法枚举的源按上节保留具体恢复条件，不当作无遗漏。腾讯混元不查、不用替代入口。

[非新增段写者的 C323 补充复核](INDEPENDENT_C323.md)已核原榜、DOI、混合候选基线和 Ch78 实际承载段，通过。除当时无法取得的具名来源证据之外，原有候选未因增补重新排队，日级状态见[日报 §6](../../13/README.md#6-复核)。
