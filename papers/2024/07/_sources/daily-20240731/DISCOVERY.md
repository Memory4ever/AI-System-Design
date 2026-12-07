# 2024-07-31 Daily：来源停点

本窗只含北京时间 2024-07-30。以下保留原件、题摘筛选与日期核验；证据结论与复核回执在[本日报](../../31/README.md)。本条不从其他日报或历史周报取得候选。

- [arXiv CS 三段原榜](https://web.archive.org/web/20240730024531id_/https://arxiv.org/list/cs/new)回放 `2024-07-30T02:45:31Z`，CDX digest `JDKD5ANI6ZPB6BBBHXWDY3ZRIB3DJYNK`，本地原件 `/private/tmp/asd-julaug24.Wfv7wY/20240730.html`。三段均为 Tuesday, 30 July 2024：602 New、71 Cross、411 Replacement；不把原榜规模当候选数或翻附件队列。
- **Meta SAM 2**：[原公告](https://about.fb.com/news/2024/07/our-new-ai-model-can-segment-video/)的 `article:published_time`、JSON-LD `datePublished` 都是 `2024-07-29T22:45:28Z`（北京时间 07-30 06:45:28）。[仓库初提交](https://github.com/facebookresearch/sam2/commit/0c5f8c54321b08c451d7680e12892f8017f819ca)与[该快照 README](https://github.com/facebookresearch/sam2/blob/0c5f8c54321b08c451d7680e12892f8017f819ca/README.md)分别支持实现身份和首批交付；提交不是可见性的单独证据。原 [Meta Research 条目](https://ai.meta.com/research/publications/sam-2-segment-anything-in-images-and-videos/)为美国日期 07-29，不能拿它移到北京时间前一天。同家族 [arXiv v1](https://arxiv.org/abs/2408.00714v1)在 08-02 原榜，只考察与原发布/原代码一致的机制，首版权重、后续 SAM 2.1 和新训练代码不互相倒推。
- **ByteCheckpoint**：[arXiv v1](https://arxiv.org/abs/2407.20143v1)为本窗原榜 New，提交 `2024-07-29T16:18:20Z`（北京时间 07-30）；[Seed 目录](https://seed.bytedance.com/en/public_papers/bytecheckpoint-a-unified-checkpointing-system-for-large-foundation-model-development)的 07-29 只作检索线索。另核作者首发/archive或原仓，只有能证明更早的正文公开并改变归属才采，不把目录录入时间当论文事件；当窗 v1 足以交叉核对许多后续版本变动。需按需核 checkpoint 抽象状态／重分片与资源边界，不把 v4 证据预先纳入。

## 主题检索与停点

2026-12-03 北京时间恢复。原榜快照本地 SHA-256 `ebcf792d829a666b041f5b9a737e5e561083026df89a986537d50fab6997a619`。以 `browse.rb` 读取本榜三段已嵌入题目、分类及摘要；同 ID 去重，不逐项开分类附件，也不用 Catchup。查询下列词组及对应领域同义词；命中仅作线索，按完整题摘筛选。停止于上述日期的 New/Cross/Replacement 三段末；不过到下一榜，卷期、提交字段仅用来识别版本。

| 领域切片 | 主题词与停点 | 用于查漏的标题线索 |
| --- | --- | --- |
| 模型、训练与对齐（`CL/LG/AI`） | `large language model`, `foundation model`, `scaling law`, `in-context learning`, `reward model`, `fine-tuning`, `distillation`, `checkpoint`, `mini-batch`, `pruning`, `quantization` | Meta-Rewarding、AutoScale、Circular Convolution、Polynomial Regression、LLaVA-Di、SSM、Greedy；补查版本分支而非全摘要队列。 |
| 系统、执行与编译（`DC/AR/PL/OS/PF` 及 AI/CL 中对应系统主题） | `sharding`, `tensor parallel`, `inference engine`, `GPU kernel`, `operator fusion`, `serving`, `offload`, `speculative`, `KV cache`, `compiler`, `layout` | ByteCheckpoint、Nesa、Stairs、Rail-only、Packing with Flash Attention、Tenspiler；少量具名版本/图表有信号时比对，不把一般网络与非模型硬件纳入。 |
| 多模态、视频与具身（`CV/RO`，并查相同题名交叉标签） | `vision-language`, `long video`, `diffusion`, `world model`, `visual token`, `representation`, `trajectory`, `segmentation` | SAM 2、FreeLong、VCUT、FlexAttention、MoNE、DIVA、Theia、ML-Mamba；分类应用、图像识别或一般仿真不因关键词命中就纳入。 |
| Agent、检索与评价（`AI/IR/MA/CL`） | `RAG`, `tool use`, `function calling`, `agent memory`, `evaluation`, `reasoning`, `context`, `retrieval` | MindSearch、MMAU、Self-Reasoning RAG、Concise Thoughts；区分流程命名、受控诊断和真实执行可靠性。 |

初版按原榜 `New` 公开日归属；其中 22 个家族进入表（不含 SAM 2）；Tenspiler/Rail-only 为原榜 `Replacement` 两个独立家族。主体已用 arXiv `html/<ID>v1`（重要修订用 exact v2/v4 与特定旧版）读取；`abs` 当前时间线/Comments 仅用于核版本、重叠和纠错，提交 UTC 不当发布日。官方目录或代码同家族按同一项计，不要求围绕其他日期扫遍所有近似术语。

## 准入校准与代表性排除

首批拟收 SAM 2、ByteCheckpoint、Meta-Rewarding、FlexAttention、FreeLong、SSM、Greedy，排除抽样为两个综述 `2407.18921`、`2407.20018` 与比赛方案 `2407.19510`；独立 PRE 确认按实际增量，不把论文名气、分类、应用分数视为贡献。复核另围绕 Nesa 的通信对照、MMAU 的离线分测、Tenspiler/Rail-only 的修订差额、FreeLong 的日归属加样。预入 FreeLong 被日期反信号挡在表外，不因为已读而移日。候选覆盖以 §3 清单为准。

| 家族或信号 | 取舍与界限 |
| --- | --- |
| `2407.18921`、`2407.20018`、`2407.19180` | 完整题摘。边缘部署、分布式训练与多模态数据整理有背景价值，未报改变当前设计的机制或反证。 |
| `2407.19510` | EPD 比赛管线是从 egocentric 历史抽取到规划再决策；该观测是任务总成绩，没有区分哪项状态/控制条件改变一般选择。 |
| `2407.19610`、`2407.19672` | 完整题摘；前者给特定语言 experts 与路由/KD 权重比较，未呈现可决定系统机制的新边界；后者语言覆盖和数据构成有交付价值，未据现有题摘确认可分离机制，基本判断不依赖核更晚发布。 |
| `2407.19947` | exact v1 验证小模型 draft、大模型成批验证的 greedy 特例；两类 T5 与单任务所示加速来自组合实验，没分离“stairs”与普通同预算 greedy 验证的增量；不把多前缀独立 batch 当 token 级并行新合同。 |
| `2407.18416v2`、`2407.14500v2`、`2405.16089v2` | 只比 PersonaGym、ViLLa、Tool Retrieval 前后关键方法与表：人格评测同 6 模型/200 persona，视频分割主表与模型实质延续，tool completeness 原评价和训练法延续；不以修订标签重新纳入。 |
| `2407.09105v3` | v2 已有最大 packing 但更少 update/验证损失反侧；v3 修正 mini-batch 名称、清楚化吞吐/验证 loss 的解读（§4.1/4.3/表 4–6），未识别新运行约束或数据变化。该样本含报告措辞纠正，独立复核需检查旧论点已存在。 |
| `2407.00569v2` | §3.4.2 主结果同协议，补模型大小、格式排序与附录 B.5/表 8 类型拆分；原采样的场景、mitigation 与主结论延续。局部类别收益不同，不给更广方法保护结论。 |
| `2307.06290v3`、`2310.19240v2`、`2307.03201v2` | 各比关键方法、对照及主图：Instruction Mining 的质量规则与 double-descent、M4LE 随上下文长度和能力片变化、Scaling Laws 的样本人口与指标效度均已见前版；增补解释/测量表示未据此推翻旧命题。 |
| `2405.16247v2` | AutoManual 新增 WebArena Reddit 一处表，本次只核这一差额；跨环境对比改任务及示范/策略预算，未独立分解新增方法或推翻失败边界，不重复已存在的规则写入。 |
| [Emu Video](https://arxiv.org/abs/2311.10709v1) | FAIR [目录](https://ai.meta.com/research/publications/factorizing-text-to-video-generation-by-explicit-image-conditioning/)显示 2024-07-29，但同一两阶段方法与公开正文早在 2023；不是当窗首次。 |

材料 `2407.19547` 官方 admin note 链到 `2311.16503`，且作者在 2024 版本明示扩展。定点对比旧 §4.3 与附录 E 后，只收当期提供的直接 cache 量化及 per-`(t,i)` 按重构误差切换和消融；`TIAR/FSC` 不重记。MMAU v1 表 8 自报两条额外样本，数字不采；Meta-Rewarding v2 有 07-30 UTC 的**提交**标记，本早榜已是 v1，此处不合并后发版。用户暂停的腾讯混元/不可分材料、指定 OpenReview 家族和替代入口均未访问；AI for Science 不纳入发现。安全线索不摘录攻击、利用或规避操作。

## 日期冲突与覆盖边界

- **MindSearch**：[Internet Archive `available`](https://archive.org/wayback/available?url=github.com%2FInternLM%2FMindSearch&timestamp=20240729235959)定位 `20240730054406` 的 [github.com 公开回放](https://web.archive.org/web/20240730054406id_/https://github.com/InternLM/MindSearch)，可见 `public:true` 与 `2407.20183` 同篇链接，SHA-256 `3fc07f93ffc0f2e89d3d65cacd01daa6d2e6e715aa0c62ecf508e9511348672e`；回放是已公开的上界，不是首次提交时刻或当前仓的时间证明。未发现足以移日的早期同正文信号。
- **FreeLong**：[作者 GitHub 更新记录](https://github.com/aniki-ly/FreeLong)明确写 2024-06 有项目页和论文。查 June–July 30 CDX 未取得更早原始正文；[Internet Archive `available`](https://archive.org/wayback/available?url=yulu.net.cn%2Ffreelong&timestamp=20240729235959)给 [2024-07-30T17:31:28Z 快照](https://web.archive.org/web/20240730173128id_/http://yulu.net.cn/freelong/)（北京 07-31 01:31:28），可见同家族 arXiv PDF 链接，SHA-256 `3ae8ab691acc6216d701d454effbac64afa4b2e2fcb17d60a48c69377ee8d24c`。这不是 6 月文本。核过原榜日期和 v1 原机制，只有先恢复可定日的早正文或能证明实际差额的当窗版本才重开；不把留言错作具体日、不作正面结论。
- **Seed**：English 论文年筛选 cursor `0 → 20 → 40` 的可见列表 19 + 18 + 10 = 47，接口宣称 `total=52`、第 3 页 `has_more=false`；只核可见项，未知 5 缺来自过滤或历史索引。英语技术博客 cursor `0 → 20` 终止、只可见 2 条，接口 `total=31`，中文响应也不能复原缺条；记录边界不当零命中。[ByteCheckpoint 目录](https://seed.bytedance.com/en/public_papers/bytecheckpoint-a-unified-checkpointing-system-for-large-foundation-model-development)仅指向 arXiv，没有带时区的更早正文，现有 GitHub 与论文后续发表不替 v1。
- **机构归档**：OpenAI 与 Qwen RSS 用日期边界，Google 月归档/DeepMind 具名出版页按日期，Anthropic 用可见 2024 邻接新闻而非全量 Research 月目录；Z.ai、Baidu、MiniMax 查当前官方入口和具名发布，无法就整个历史切片作判断。只有拿到相应带日原件或可复查归档才定点补；§2–5 以这些可见边界作为终止范围，均不是无遗漏证明。
