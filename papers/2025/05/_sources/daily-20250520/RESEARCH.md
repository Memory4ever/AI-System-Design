# 2025-05-20 Daily：来源、日期与筛选

窗口是北京时间 2025-05-19 自然日；检查时间见[日报](../../20/README.md)。未从旧 Weekly 搬移任何候选或评分。正面证据一律指向作者或发布者原件，待核日期不作为本窗事件。腾讯混元及用户停查的 Google OpenReview 具名原件均未访问、检索或换源。

## arXiv 实际入口与停止

[2025-01-06 历史公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)与[现行公告及发号规则](https://info.arxiv.org/help/availability.html)同为周日 20:00 美东发周四 14:00～周五 14:00 美东提交的材料；2025-05-18 是夏令时 EDT，时段转换到 05-19 08:00 中国标准时间，非按 05-19 UTC 提交。合同允许用[精确 DOI 的注册字段](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)与最早公告约束组合，按每个选中事件复算；`created`、旧 `owner_report_date`、邻 ID 及搜索摘要均不充当精确日期。

- 宽路由：仅从[本仓五月月度公告恢复线索](../may-2025-arxiv-announcement-recovery.json.gz)提取 `announcement_beijing` 日期为 05-19 的 502 个 ID（最小 2505.10567、最大 2505.11497），只用来定位，不是 502 项均已确认归属、逐篇筛选或待审。其中聚批的日期只能定位，再逐项通过当前合同核日期。按 arXiv ID 去重；额外去重限有确切先公开、同家族机制或修订提示的具名项。
- 右界校验：用[五月 DataCite 原始登记分页](../datacite-arxiv-202505-created/manifest.json)的 `registered` UTC 前缀 `2025-05-19T0` 交叉核对邻界；935 行唯一登记资源横跨全部学科，仅用于发现索引未覆盖的末端，非新增逐项队列。末端 2505.11498～2505.11501 为天文/高能/量子物理；[11501 精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.11501)界落 05-19，说明 11497 只是原切片上界，不是 arXiv 全学科公告最后一项。10567 本身提交早、登记区间跨日，也不是直接左界证明。
- 主题筛查：限定 `cs.CL/LG/AI/DC` 与 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 的主线切片，采用标题同义表达和题摘语义。模型/训练使用 transformer, reasoning, attention, model compression, quantization, ICL, preference/reward, group RL；推理/系统使用 GPU, runtime, parallel, collective, overlap, KV, cache, accelerator, compiler, scheduling；多模态使用 vision-language, codec, diffusion, VLA, action/condition, world model, speech；Agent 和评估使用 tool/function calling, retrieval/summary cache, state, planning, inter-agent, evaluation/robustness。抽取该路由日及分类后单次浏览相关标题，候选读相应版本完整题摘，关键词只参与定位，不用全文/规模/机构当准入门槛。
- 官方月档补检：[cs.CL 05 月](https://arxiv.org/list/cs.CL/2025-05?skip=450&show=50) 的 `skip=400,450,500`，后一页已出 2505.11827；[cs.DC](https://arxiv.org/list/cs.DC/2025-05?skip=50&show=50) `skip=50` 及 [cs.AR](https://arxiv.org/list/cs.AR/2025-05?skip=50&show=50)、[cs.PL](https://arxiv.org/list/cs.PL/2025-05?skip=50&show=50)、[cs.OS](https://arxiv.org/list/cs.OS/2025-05?skip=0&show=50)、[cs.PF](https://arxiv.org/list/cs.PF/2025-05?skip=0&show=50)、[cs.IR](https://arxiv.org/list/cs.IR/2025-05?skip=50&show=50)、[cs.MA](https://arxiv.org/list/cs.MA/2025-05?skip=0&show=50) 的有限标题补检，不将未命中页解释为该类没有事件。另实际浏览 `cs.AI skip=400, cs.LG skip=400, cs.CV skip=550, cs.RO skip=100`；返回锚点多在当窗 ID 带以外，只是边界抽样，不把它们冒充本日交集。这些分类的本窗主题入口以该 502 路由切片与具名 v1 页为主。没有遍历全月份或全分类。
- [官方旧日列表 /list/cs.CL/2025-05-19](https://arxiv.org/list/cs.CL/2025-05-19) 不支持。官方高级检索按 `paper_id=2505.10610` 与 `announced_date_first` 定点对相邻 05-18/19/20 请求：前两项超时，第三项 HTTP 429；最初用 `id` 的表单返回字段错误，已修正字段再试。独立复核用正确字段定点查五件日期保留项的本窗公告，均返回 HTTP 429；表单响应不能当日期，不继续无界搜索或以未经核日期填正面表。
- 通过承载明确增量的稿件只读支撑段、关键对照与限制，深项看相关实现/消融。实际读回 exact-v1 HTML/abs，未运行实验、未声称生产兼容。对所有入选及具名边界项读官方版本页上的更正、撤回或重叠提示，另见下表。

### 精确日期复算

逐篇核 `api.datacite.org/dois/10.48550/arxiv.<ID>` HTTP 200 的 JSON 资源及同 ID arXiv `/abs/<ID>v1`；登记方均为 `arxiv.content`、状态 `findable`、DOI 同一，校验脚本 `scripts/arxiv_publication_date.py`。下列 27 项的下界同为 `2025-05-19T00:00:00Z`；登记字段保留原精度，不把上界当公告实际时间。表内日期省去重复年月，原始字段可从链接恢复。当前版本有不同标题或摘要时不带回 v1；CICD 按历史标题，FALCON 撤回另记。

| exact DOI ID | `Submitted:v1` 05 月 UTC | `registered` 05-19 UTC |
| --- | --- | --- |
| [2505.10634](https://api.datacite.org/dois/10.48550/arxiv.2505.10634) | 15 18:16:56Z | 01:30:32.000Z |
| [2505.10719](https://api.datacite.org/dois/10.48550/arxiv.2505.10719) | 15 21:43:51Z | 01:32:27.000Z |
| [2505.10819](https://api.datacite.org/dois/10.48550/arxiv.2505.10819) | 16 03:28:42Z | 01:34:42.000Z |
| [2505.10938](https://api.datacite.org/dois/10.48550/arxiv.2505.10938) | 16 07:23:12Z | 01:37:20.000Z |
| [2505.10978](https://api.datacite.org/dois/10.48550/arxiv.2505.10978) | 16 08:26:59Z | 01:38:14.000Z |
| [2505.11004](https://api.datacite.org/dois/10.48550/arxiv.2505.11004) | 16 08:50:42Z | 01:38:49.000Z |
| [2505.11040](https://api.datacite.org/dois/10.48550/arxiv.2505.11040) | 16 09:35:11Z | 01:39:38.000Z |
| [2505.11070](https://api.datacite.org/dois/10.48550/arxiv.2505.11070) | 16 10:04:57Z | 01:40:19.000Z |
| [2505.11076](https://api.datacite.org/dois/10.48550/arxiv.2505.11076) | 16 10:07:36Z | 01:40:28.000Z |
| [2505.11107](https://api.datacite.org/dois/10.48550/arxiv.2505.11107) | 16 10:40:35Z | 01:41:10.000Z |
| [2505.11123](https://api.datacite.org/dois/10.48550/arxiv.2505.11123) | 16 11:14:22Z | 01:41:31.000Z |
| [2505.11166](https://api.datacite.org/dois/10.48550/arxiv.2505.11166) | 16 12:08:48Z | 01:42:29.000Z |
| [2505.11183](https://api.datacite.org/dois/10.48550/arxiv.2505.11183) | 16 12:38:45Z | 01:42:52.000Z |
| [2505.11196](https://api.datacite.org/dois/10.48550/arxiv.2505.11196) | 16 12:54:04Z | 01:43:10.000Z |
| [2505.11199](https://api.datacite.org/dois/10.48550/arxiv.2505.11199) | 16 12:56:59Z | 01:43:13.000Z |
| [2505.11225](https://api.datacite.org/dois/10.48550/arxiv.2505.11225) | 16 13:21:28Z | 01:43:49.000Z |
| [2505.11227](https://api.datacite.org/dois/10.48550/arxiv.2505.11227) | 16 13:23:26Z | 01:43:52.000Z |
| [2505.11254](https://api.datacite.org/dois/10.48550/arxiv.2505.11254) | 16 13:48:33Z | 01:44:29.000Z |
| [2505.11271](https://api.datacite.org/dois/10.48550/arxiv.2505.11271) | 16 14:04:31Z | 01:44:52.000Z |
| [2505.11274](https://api.datacite.org/dois/10.48550/arxiv.2505.11274) | 16 14:08:04Z | 01:44:56.000Z |
| [2505.11278](https://api.datacite.org/dois/10.48550/arxiv.2505.11278) | 16 14:13:02Z | 01:45:01.000Z |
| [2505.11326](https://api.datacite.org/dois/10.48550/arxiv.2505.11326) | 16 14:48:30Z | 01:46:07.000Z |
| [2505.11329](https://api.datacite.org/dois/10.48550/arxiv.2505.11329) | 16 14:53:50Z | 01:46:11.000Z |
| [2505.11352](https://api.datacite.org/dois/10.48550/arxiv.2505.11352) | 16 15:15:19Z | 01:46:42.000Z |
| [2505.11423](https://api.datacite.org/dois/10.48550/arxiv.2505.11423) | 16 16:36:00Z | 01:48:19.000Z |
| [2505.11432](https://api.datacite.org/dois/10.48550/arxiv.2505.11432) | 16 16:52:16Z | 01:48:31.000Z |
| [2505.11497](https://api.datacite.org/dois/10.48550/arxiv.2505.11497) | 16 17:59:40Z | 01:49:59.000Z |

### 日期例外

| 原件 | 日期约束（UTC） | 处置 / 恢复 |
| --- | --- | --- |
| [LongFuncEval v1](https://arxiv.org/abs/2505.10570v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10570) | submitted 04-30 15:21:51Z，registered 05-19 01:29:04.000Z | 以工具数、响应长度、轮数分开的退化有评测价值，跨日不入选。仅接受官方公告或可同一化的带日期公开作者材料。 |
| [Drawing Identification v1](https://arxiv.org/abs/2505.10583v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10583) | submitted 05-14 09:41:38Z，registered 05-19 01:29:21.000Z | 两显示模态的概念排序相似而绝对学习难度不同，非 latent 等价；有同核心的匿名旧稿线索 [ceUtIUfotv](https://openreview.net/forum?id=ceUtIUfotv)，论坛与官方接口未给出可核公开日期，不能以投稿会期回填。待确切首公告/公开作者稿。 |
| [CRM v1](https://arxiv.org/abs/2505.10597v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10597) | submitted 05-15 10:58:20Z，registered 05-19 01:29:41.000Z | 两 reward models 交叉过滤对噪声偏好有实质假设，非自动因日期缺口减分。重开同一版本首公告或作者公开稿。 |
| [MIRAGE v1](https://arxiv.org/abs/2505.10604v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10604) | submitted 05-15 16:08:14Z，registered 05-19 01:29:50.000Z | 最早常规公告在 BJT 05-16，登记上界为 05-19，跨日。v1 §§4.2.1–4.2.2 / 表 2–3 的提示干预与图像扰动分开；原文没有清楚说明翻转后的方位答案是否逐项重算，不能把分差唯一归为模型空间泛化。等官方公告/同核心作者正文的可证公开日期后再核。 |
| [MMLongBench v1](https://arxiv.org/abs/2505.10610v1) / [DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10610) | submitted 05-15 17:52:54Z，registered 05-19 01:29:58.000Z | 统一长输入长度、区分单任务表现与整套视觉长上下文能力。作者 [仓库历史](https://github.com/EdinburghNLP/MMLongBench/commits/main/) 05-16 有 commits，不证明当时可见。[共同作者在 HF 的当窗发文](https://huggingface.co/papers/2505.10610#682b02f6d4b7c49ae0221267)保留 `createdAt=2025-05-19T10:07:50.000Z`、`edited=false`，同页 10:16:12Z 有另一作者主页/数据链接。两条均能证明摘要级介绍在目标日公开，不能锁定首次正文/公告；高级公告检索见上。 |
| [Latent State Persistence v1](https://arxiv.org/abs/2505.10571v1) / [作者官方演讲](https://www.isi.edu/events/5719/llms-do-not-have-human-like-working-memories/) | arXiv 等待区间跨天；2025-05-01 USC ISI 公开同作者同三行为探针 | 不把后来的 DOI 归到 05-19 新核心。报告本日不以这篇反证模型状态。 |
| [ANS v1](https://arxiv.org/abs/2505.10609v1) / [OWASP 原始发布](https://genai.owasp.org/resource/agent-name-service-ans-for-secure-al-agent-discovery-v1-0/) | submitted 05-15 17:49:36Z，registered 05-19 01:29:57.000Z；OWASP May 14 | 协议无关 Agent 身份/发现与生命周期已公开；不因 DOI 迟登重新算。 |

### 准入校准与代表性排除

首批准入已由独立 root 核 exact-v1 abs：支持 11329、11432、11254、10978、11183、10819，要求 11123 定点核重叠，10571 复查更早作者披露。第二批准入已独立核 10634、10938、11040、11070、11166、11225、11227、11274、11423；10719 用 exact-v1 正文确认，11271 在相同 QA 流程和阈值/同文档约束下补充分支对照后采用。后批未冒称已经完成独立证据复核。

| 材料 | 抽样层 | 筛掉或限定的具体原因 |
| --- | --- | --- |
| [2505.10640](https://arxiv.org/abs/2505.10640v1) FMware | Agent/平台教程 | 生命周期、提示/测试和 legacy 集成的既有实践目录；缺能改变某一设计选择的新增实验或接口。 |
| [2505.10604](https://arxiv.org/abs/2505.10604v1) MIRAGE | 多模态评测，独立抽检后改判 | 原判把它当作计数、方位与组合任务的新增目录；复核 v1 发现受控提示和图像干预能区分评价条件，不能仅以任务类目关闭；转入日期边界保留，不形成已确认候选。 |
| [2505.10748](https://arxiv.org/abs/2505.10748v1) AutoRAC | 系统/算子范围偏离 | 推荐 embedding 的 PIM 设计对象，不提供本窗 LLM 计算的可迁移容量/收益条件。 |
| [2505.10852](https://arxiv.org/abs/2505.10852v1) MatTools | 科学应用 | 材料科学工具应用，本项目暂不研究。 |
| `2505.10983` | 科学/安全范围 | 生物序列应用范围外，不审攻击方式、不形成可操作材料或结论。 |
| [2505.10887](https://arxiv.org/abs/2505.10887v1) InfantAgent-Next | Agent 应用集成 | 工具/视觉多模型模块组合及多 benchmark 分数；无明确共享状态语义或可辨识的执行边界。 |
| [2505.10936](https://arxiv.org/abs/2505.10936v1) Cochain | 工作流 | 业务知识图、prompt 树与逐阶段搜索的组合结果未隔离独立的协作协议或失败判断。 |
| [2505.11214](https://arxiv.org/abs/2505.11214v1) OE-VLA | VLA | 四种额外输入任务展示适用面；没有可比的不同输入表示或闭环控制接口证据。 |
| [2505.11199](https://arxiv.org/abs/2505.11199v1) The Counting Power | 学习理论，独立抽检后改判 | 原判以 NoPE / average hard attention 不能直接外推通常软注意力为由排除。复核发现形式化的「全部并列最大分取均值」直接改变计数可表达性判断；初版、当窗日期与限定均可核，故转为标准审阅候选。继承原排除理由中有效的外推边界：不把可表达性当可学性。 |
| [2505.11192 v1](https://arxiv.org/html/2505.11192v1) / [v2](https://arxiv.org/abs/2505.11192v2) FALCON | 撤回信号 | 官方说明 v2 因错误需实质修订而撤回；可见精确 v1 HTML 本身列两个框架（ALBEF、BLIP-2），不假定 v2 撤掉第三个；v3 提交在窗外，当前 v5 不回填。v2 不评分；v1 相关结果不采用，重开须有原作者说明明确受影响的对照与可采用版本。 |
| [Phare 作者数据仓历史](https://huggingface.co/datasets/giskardai/phare/commits/main) / [2505.11365 v1](https://arxiv.org/abs/2505.11365v1) | 防御侧评价 | 原发布者 [2025-02-19 公告](https://www.giskard.ai/knowledge/giskard-announces-phare-a-new-llm-evaluation-benchmark)已披露按模块、模态、语言组织，包含工具场景的事实性评价；[2025-04-30 结果](https://www.giskard.ai/knowledge/good-answers-are-not-necessarily-factual-answers-an-analysis-of-hallucination-in-leading-llms)是早于本窗的具体实验。不能把既有披露重计，也未证 v1 没有独立的防御测量增量；仅在原作者公开协议足以区分差额时定点重开，不采攻击方法或安全效果主张。 |
| [2505.11123 v1 版本页](https://arxiv.org/abs/2505.11123v1) Cocos | 重叠信号 | 标记与 EmbodiedMAE 重叠，不是撤回。相似实验协议不算独立证据；§3–4 条件源路径与 EmbodiedMAE §2 视觉遮罩机制不同，采用限定的条件源命题。 |
| 安全信号题名 `2505.10838`、`2505.11154`、`2505.11449` | 攻击研究 | 不审攻击机制、复现或自主工作流，不形成指令，不采用正面效果。 |

这些为具名筛选与重点例外，不声称所有月档条目都有一条判定。弱主题关联的域内条目不进候选；相邻时段未处理材料不称作重复。

## 机构入口、显著事件及触发

定向官方查询以 2025-05-19 及 05-18～05-20 定位邻界；本窗外材料只用于日期边界。入口为组织档案，搜索引擎只补发现，不作为源材料。

| 来源 | 入口、实际查法与停止 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/) 与站内限定关键词 `May 19 2025 research release before:2025-05-21 after:2025-05-17`；Codex [首公](https://openai.com/index/introducing-codex/)为 05-16，未识别本窗的新原始机制披露。 |
| Anthropic | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)，同日期界加 evaluation / reliability；[Claude 4](https://www.anthropic.com/news/claude-4)为 05-22。 |
| Google | [DeepMind Research](https://deepmind.google/research/)、[Google Research 2025-05 archive](https://research.google/blog/2025/05/)、[Publications](https://research.google/pubs/)；Alphabet 五月主题与 05-19 精确日；[AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)与 I/O 为邻域窗外。LegoSLM 只取 arXiv 作者文本。明确停止的 OpenReview 另计，不打开。 |
| Meta / FAIR | [Research](https://ai.meta.com/research/)；`site:ai.meta.com May 19 2025 Meta FAIR research before:2025-05-21 after:2025-05-17`，筛开源模型、多模态、训练，不把后来的 FAIR 综述算该日。 |
| Qwen | [官方 Blog](https://qwenlm.github.io/blog/)，按日期邻界限定 05-18～20 的模型与多模态；不是把采用 Qwen 模型的第三方论文记厂商事件。 |
| DeepSeek | [官网](https://www.deepseek.com/)及[API 更新归档](https://api-docs.deepseek.com/updates/)，定向模型更新、效率和 05-18～20；未见本窗新机制版本。 |
| Moonshot | [Kimi Blog](https://platform.kimi.com/blog)、[产品/发布变更](https://platform.kimi.com/blog/posts/changelog)、[MoonshotAI](https://github.com/MoonshotAI)，按日期用长上下文/Agent 和原始模型发布定位；当前产品首页无历史完备保证。 |
| 腾讯混元 | 按用户明确授权边界停止，不访问入口、不站内/站外搜索，不由其他材料补替。 |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)首查，以 `2025年5月19日 智谱 GLM` 限该站和具名官方 GitHub 发现；索引限模型/机制，不展开新闻。 |
| ByteDance Seed | [Research 目录](https://seed.bytedance.com/en/public_papers)及 [Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation) 05-13 → 05-19 → 06-25 的邻界；[5 月 19 日 Seed-Coder 博客](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)匹配[早期 README 快照](https://github.com/ByteDance-Seed/Seed-Coder/blob/075833375f2591c889a9338bc78423c2ab895c0b/README.md)。`075833...` 2025-05-08 23:32:06 +08:00 含技术 PDF，明确 05-08 开放；作者已有数据 pipeline 核心披露，05-19 Blog 非论文首发，未见需要单独采用的机制差异。MegaScale-MoE 定点以 arXiv v1。 |
| 百度文心 | [中文技术博客](https://ernie.baidu.com/blog/zh/)、[官方 Research](https://ernie.baidu.com/zh/research/)，按 05-19 文心/ERNIE 架构与训练切片；[4.5 开放事件](https://ernie.baidu.com/blog/posts/ernie4.5/)为 06-30，站点旧窗口无已识别必要原件。 |
| Xiaomi MiMo | [MiMo](https://mimo.xiaomi.com/)、[项目工件](https://github.com/XiaomiMiMo/MiMo)，限当日论文、后训练或推理机制和有日期的早期公开版本；现版产品入口不证明旧日无原件。 |
| MiniMax | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)，查询 `May 19 2025 MiniMax research/model` 与 05-18～20 年月限制，限架构/生成/推理而非泛产品动态。 |
| GitHub / Build 具名发布 | 初次 [Changelog](https://github.blog/changelog/2025-05-19-github-copilot-coding-agent-in-public-preview/)页面结构化 `datePublished=2025-05-19T15:58:38+00:00`（BJT 23:58:38），是本窗；[产品原文](https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/) `2025-05-19T16:02:36+00:00`（BJT 05-20 00:02:36）另记，不能倒填 CI gate 等当日未披露内容。 |
| llm-d | Build 附近分布式推理线索触发定点核实际项目首发，[Red Hat 公告](https://www.redhat.com/en/about/press-releases/red-hat-launches-llm-d-community-powering-distributed-gen-ai-inference-scale)及[架构文章](https://developers.redhat.com/articles/2025/05/20/llm-d-kubernetes-native-distributed-inferencing)均为官方 05-20。不因日期未入选删掉检查；不扩扫仓库。 |
| A2A | [Microsoft Build 原件](https://blogs.microsoft.com/blog/2025/05/19/microsoft-build-2025-the-age-of-ai-agents-and-building-the-open-agentic-web/)披露协议采用线索，`datePublished=2025-05-19T16:00:00+00:00`，属北京 05-20。定点打开 [A2A 发布入口](https://github.com/a2aproject/A2A/releases)，未证成本窗的规范边界变化，不用演讲替代版本原件。 |
| OpenReview | 用户所指具名原件继续停查。未访问或换取替代，不得推断身份/内容结论。 |

未扫描每周来源；其余按需不以版本号或一般性演讲自动触发全站扫描。公开材料只说明作者实际报告的方法和结果。
