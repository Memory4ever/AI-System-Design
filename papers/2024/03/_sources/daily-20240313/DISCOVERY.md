# 2024-03-13 Daily｜来源与首批准入

窗口仅为北京时间 2024-03-12；执行 2026-12-03 07:47–08:04 +08:00。日报 [§2–5](../../13/README.md) 是正式覆盖、证据和保留项。本文件仅留可回放入口、停止点与跨日归并依据。

## 公告与范围

- arXiv 原榜：[Internet Archive 保存的官方 CS New 页面](https://web.archive.org/web/20240312223215id_/https://arxiv.org/list/cs/new)，快照 2024-03-12 22:32:15 UTC，CDX digest `5U7GIITLZWGE4IVI5A7VKBKTEYLNIE2R`；获取的原始 HTML SHA256 `a64bab018d2cb3e94ae7240f49e8c78dbc95f521d7c2da3b2a1fdad2d44116f1`。榜内题头三段均为 Tue, 12 Mar 24；完整 1–1349，New 1–734、Cross 735–818、Replacement 819–1349。快照日期和公开日期不是同一字段。根据[官方公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)，前一美东周一晚 20:00 公告对应北京时间周二；入榜且多个精确 DOI 的 DataCite `arxiv.content/findable/registered` 与本窗相容，例如 [05676](https://api.datacite.org/dois/10.48550/arXiv.2403.05676) 为 2024-03-12T02:41:33.000Z、[06807](https://api.datacite.org/dois/10.48550/arXiv.2403.06807) 为 03:07:55.000Z、[06963](https://api.datacite.org/dois/10.48550/arXiv.2403.06963) 为 03:11:36.000Z。登记不是实际公告时刻，也不单独证明全球首发。待归属身份使用原 New/Replacement 分段及作者档案；不按提交日处理。
- 只在清单分类（CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA；包含首类或交叉类）就专题浏览标题、必要摘要与 remarks。New 与 Cross 的专题面到各段末项为止；跨列同 ID 只读一次。筛选不是按正则自动录取：标题和简介用于找到规则，新事件先读相关完整题摘，明显领域应用按标题或读摘要后停止。后来打开当前 arXiv 官方 abs 页只做具名版本/注意信号核对；有未来版本时不用最新正文补当窗。覆盖为指定主题及可见作者发布，不是 CS 全量。

| 主题 | 实际查找与停止位置 |
| --- | --- |
| 基础／训练（CL/LG/AI） | language model/LLM、foundation model、in-context、chain-of-thought、instruction tuning、preference/reward、tokenizer/tokenization、MoE、long context；相关标题补找 teacher forcing、next-token、distillation、model editing。New 查至 #734；`06963` (#724) 是同义标题补获。 |
| 多模态／状态（CV/RO 交叉） | multimodal、vision-language、image-text、text-to-image/video/audio、world model、latent dynamics、VLA、SSM/linear attention；标题补找 consistency、video diffusion、inpainting、motion/dynamics、视觉 token 裁剪。Cross 查至 #818；一般视觉识别/临床应用不扩到全文队列。 |
| 训练／推理系统（DC/AR/PL/OS/PF） | GPU kernel/memory、CUDA、compiler、inference/serving、KV、quantize/low bit、checkpointing、distributed training、pipeline/tensor parallel、offload、accelerator 与通信；多义命中分辨权重低位、VQ 编码和一般 GPU 使用；回看 #174、#578、#1349 的 checkpoint/近存储/品牌发布。 |
| Agent／评价（AI/CL/IR/MA） | RAG、retrieval-augmented、tool use/call、planning、LLM-agent、multi-agent、calibration、confidence/abstain；补查局部工作流与结果复用。有题摘但只是既有模块拼接、特定推荐或无人闭环的运动轨迹即关闭。 |
| 保留/修订 | Replacement 只以相关主题标题与公告附记的 retract/withdraw、correction/fix、material revision、substantial overlap、图表纠错定位，不把 531 条作为全文队列。#1046／#1170／#1213／#1349 回原事件页；非目标领域的重大修订（医学体数据 #892、量化营销 #1192）不扩读。 |

公告段中的近旁例：#55=05612，#70=05676，#116=05766，#145=05812，#152=05821，#164=05846，#174=05861，#225=05973，#281=06082，#311=06136，#338=06199，#351=06221，#367=06259，#371=06265，#375=06269，#403=06326，#448=06408，#494=06497，#627=06764，#649=06807，#680=06869，#724=06963，#733=06977，#1046=2309.17002，#1170=2312.11570，#1349=05525v2。ID 缩写 `xxxxx` 为 `2403.xxxxx`。

## 首批校准与代表性筛选记录

- 主会话独立 PRE 允许 05612、05676、05812、05821、05973、06082、06408、06764、06807 进入必要证据审阅；SQL 须区分语义、前缀与组合成本；算力历史须保留定义、样本及版本可比条件。复核同意下列语言领域、推荐和医学、常规机器人应用排除例。不以书稿覆盖挡住准入。
- 后续准入检查确认 06963 的训练失败反证、2312.11570 的 tSOS 口径修订、DeepVM 保留须系真实 checkpoint 位置而非云价格；机器人多智能体须见基础模型/闭环训练机制才能进入。06136 保留模态漂移量匹配仍可失效的反例与 adapter；06199 保留同一小模型配方的分辨率任务反转，而不因发布 Mipha 模型或大模型对比就准入。校准不等于日终独审。

| 身份/原始材料 | 不新增候选的原因 |
| --- | --- |
| [2403.05552](https://arxiv.org/abs/2403.05552)、[2403.06108](https://arxiv.org/abs/2403.06108) | 融合面向课程成绩预测；既有增广、迁移在 GoEmotions 分类，缺系统/训练边界新对照。 |
| [2403.05578](https://arxiv.org/abs/2403.05578)、[2403.06465](https://arxiv.org/abs/2403.06465)、[2403.06447](https://arxiv.org/abs/2403.06447) | 横幅生成、推荐 demo toolkit、长尾推荐结合相似推荐信息，领域设计未提出通用生成或执行模型的新取舍。 |
| [2403.05680](https://arxiv.org/abs/2403.05680)、[2403.06128](https://arxiv.org/abs/2403.06128)、[2403.06835](https://arxiv.org/abs/2403.06835) | CT 病灶报告的局部 judge、低剂量 CT 降噪、医学图文合成；领域目标不纳主线，AI for Science 暂缓。 |
| [2403.06041](https://arxiv.org/abs/2403.06041)、[2403.06750](https://arxiv.org/abs/2403.06750)、[2403.06966](https://arxiv.org/abs/2403.06966) | 轨迹生成、固定环境任务共享 MARL 状态、运动技能混合；有相应传统控制价值，但不是预训练 World Model→VLA 或 LLM Agent 闭环的限定。 |
| [2403.05632](https://arxiv.org/abs/2403.05632) | 开源棋类规则先提供确定转移和状态，LLM 做固定游戏的 MCTS 候选裁剪及启发式评估；局部界显式含启发式误差、未改变开放 Agent 的规划保证。 |
| [2403.06009](https://arxiv.org/abs/2403.06009)、[2403.06098](https://arxiv.org/abs/2403.06098)、[2403.06965](https://arxiv.org/abs/2403.06965) | 已有分类器的使用清单、prompt-gallery 发布、低频构式语料与局部测试；题摘证据分别不足以改写安全承诺、生成机制和通用评价接口。 |
| [2403.06126](https://arxiv.org/abs/2403.06126)、[2403.06355](https://arxiv.org/abs/2403.06355) | 视认别样本级 prompt 调整、在讽刺/情感任务上加 contrastive 接合；未支持比已有视觉域适应或对齐更通用的架构/预算结论。 |
| [2403.06356](https://arxiv.org/abs/2403.06356)、[2403.06400](https://arxiv.org/abs/2403.06400)、[2403.06845](https://arxiv.org/abs/2403.06845) | 逐模块融合前景背景，布局排序、固定驾驶多视图条件视图生成；缺独立证据将多视图局部一致性变成 action-conditioned/runtime world transition。 |
| [2403.06402](https://arxiv.org/abs/2403.06402)、[2403.06932](https://arxiv.org/abs/2403.06932) | 用额外有监督分类器为文本分类选 demo 数、加实体关系提示；局部示范和 prompt 工作点，无明确匹配运行预算或错误边界的新机制。 |
| [2403.06591](https://arxiv.org/abs/2403.06591) | 社会场景测试与学术分数关联是结果线索，但人群、互动协议和部署机制在题摘未形成具体替代设计。 |
| [2403.06738](https://arxiv.org/abs/2403.06738)、[2403.06951](https://arxiv.org/abs/2403.06951)、[2403.06976](https://arxiv.org/abs/2403.06976) | 适配轨道相机的几何先验／风格分支／inpainting 条件分支；是可比较的局部编辑组件，证据对象非通用视频反馈或基础生成目标。 |
| [2403.06644](https://arxiv.org/abs/2403.06644v1) | 可复核的早稿：[NeurIPS 2023 TRL 议程与论文入口](https://table-representation-learning.github.io/NeurIPS2023/)和[正文](https://openreview.net/pdf?id=l1u7jA60wT)。同核心统计记忆/逐字记忆对照；arXiv New 不重新设归属。按需只核这份原件。 |
| [2403.06664](https://arxiv.org/abs/2403.06664v1) | scope 内的近存储 optimizer 更新；[HPCA 议程 Session 3A](https://www.hpca-conf.org/2024/program/main.php)、[IEEE 的 Crossref 出版登记](https://api.crossref.org/works/10.1109/HPCA57654.2024.00034)同标题作者，`published/issued: 2024-03-02`，与 03-02～06 会议相容；登记记录创建于 04-02，不能叫原文首次上网时刻。早于本窗的发表记录，未见当窗具体增量。 |
| [2309.17002v2](https://arxiv.org/abs/2309.17002v2)／[2403.06869v1](https://arxiv.org/abs/2403.06869v1) | v2 原榜 #1046，后者 #680 附 overlap；核心原理和 NMTune 的旧版本保留原归属，新稿扩大实验条件、旧稿同日修订，日报合为一个增量家族。 |
| [2401.17505v2](https://arxiv.org/abs/2401.17505v2) | 精确 v2 更新图和轻文案；对比 v1/v2 的 §2 图 1–2 与 §3 表 5 受影响叙述，主结论仍是受控训练的人类文本与合成语言双向损失差异，表注展开扰动行意义，未见新的比较组或反向结论。v3 以后的结果不回填。 |
| [2403.06914v1](https://arxiv.org/abs/2403.06914v1)、[2403.06826v1](https://arxiv.org/abs/2403.06826v1) | ICLR 作者稿的早公开信号需核。MEND 通过 [ICLR poster](https://iclr.cc/virtual/2024/poster/19544) 定位 2Y5kBPtU0o；ICEE 通过 [ICLR poster](https://iclr.cc/virtual/2024/poster/17580) 定位 uIKZSStON3；OpenReview forum 验证页、两代 Notes API 本机 403。在 §5 逐项隔离，不误判为重复或当天零命中。 |

## 机构入口与终点

- 英文机构：在仓库清单官方入口做限定主题初筛；用搜索定日期线索的表达为官方域＋`March 12 2024`＋`model training / system / multimodal / Agent`（附近索引范围后 03-09 前 03-16），仅用于找到原始页，不由搜索摘要证明当天无发布。OpenAI 对照 Sora 02-15 与 Research/Milestone 可见序列；Anthropic 对照 03-04 家族卡、03-13 Haiku；Meta/FAIR 对照 V-JEPA 02-15、Llama 3 04-18，未见单独的当窗发布。
- Google：以 [2024-03 官方博客](https://research.google/blog/2024/03/) 03-11 Chain-of-table — 03-12 Graph Encoding — 03-14 Cappy 三条作为边界。03-12 作者文章比较图表示、任务、图类型，核心变化已见 [2023 论文 v1](https://arxiv.org/abs/2310.04560v1) 的 representation encoding 与任务/结构条件；未见成为独立事件的新对照。DeepMind SIMA 作者页 03-13，不纳入。Google 作者的 06082、05846、06807 按 arXiv ID 去重。
- Qwen：可见 [2024 Blog 页](https://qwenlm.github.io/blog/page/8/) ，沿 Qwen1.5 与 03-28 MoE 具名发布核日期，未见窗口内研究发布，不对新旧站隐藏目录作外推。小米 MiMo [作者仓](https://github.com/XiaomiMiMo/MiMo) 明示 2025 年才首次发布系列，属于历史尚无此来源。
- DeepSeek、Kimi、GLM、ERNIE、MiniMax：核表中官方博客、作者仓及定日期/主题补检结果。对于 DeepSeek-LLM、DeepSeek-Coder、THUDM/ChatGLM3、THUDM/GLM-4、PaddlePaddle/ERNIE，尝试 REST `/commits?since=2024-03-11T16:00:00Z&until=2024-03-12T15:59:59Z&per_page=20`，目标时段 UTC 对应北京时间全天，响应 HTTP 403，无实际分页。公开作者 README 与既知发布可打开时仅作局部日期边界。Kimi 以 Platform Blog 可见下界与官方组织/长上下文关键词止步；Z.ai Research 未返回可读页；百度原 Blog 当前为新首页；MiniMax 中英站与作者仓的可见当前资料未覆盖历史窗，公司港交所技术版本时间线只作边界。出现具体同日技术条目或完整原件才重开该源，不遍历组织所有仓库。
- DeepSeek-VL：在 #1349 的 Replacement 核同家族；v1 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2403.05525) `registered` 2024-03-11T01:48:11Z，按同一日程和[作者公告 03-11](https://github.com/deepseek-ai/DeepSeek-VL#news)归于本窗之外。v2 不能看成只加项目链接：比较当窗 v2 与 v1 的 §2.1、§3、§4.3–4.4 图注和正文，v2 添入 §4.3 的 99 样本成对 judge，对该披露以重要修订记入本窗；未扩大成重审 v1。
- Seed 实际请求 `GET https://seed.bytedance.com/api/get_article_list_v2?article_type={1|2}&publish_year=2024&page_token={0|20|40}&count=20&order_desc=true`，请求头 `x-tt-locale: US`；日期来自真实嵌套的 `ArticleMeta.PublishDate`（Unix ms +08:00），标题来自英文/中文子内容，不拿结果的 arXiv URL 日期替代。论文：`0:19,next=20,true`、`20:18,next=40,true`、`40:10,next=空,false`，服务 total 52。末页 03-20 Magic-Me、03-10 Painting with Words、03-02 SDXL-Lightning，未见 03-12 目录日期；03-10 条目的目标原文晚于该目录日的异常不用于回填。博客：`0:2,next=20,true`，实见 12-12 联合实验室和 10-11 联合研究中心；`20:0,next=空,false`，无实际条目，额外核 token 40 也无，服务 total 31。这个差额表示可见范围受限，不等于另有 5/29 个当日命中，也不能补造成“没有历史发布”。
