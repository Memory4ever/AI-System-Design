# 2024-12-03 Daily：发现与排除依据

窗口：`2024-12-02`（Asia/Shanghai）。检查始于 `2026-12-02T20:53:16+08:00`。没有用旧 Daily/Weekly 候选名单、Catchup 或月刊反推本窗。腾讯混元全部及不可分材料、指定 OpenReview 条目按用户暂停；不复位标题、镜像或作者。AI for Science 不进入漏斗。Weekly 固定来源未扫。

## 公告批次与查询边界

- [原始 arXiv CS 公告](https://web.archive.org/web/20241202033509id_/https://arxiv.org/list/cs/new)：HTTP 200，`Memento-Datetime: Mon, 02 Dec 2024 03:35:09 GMT`，`rel="original"` 为 `https://arxiv.org/list/cs/new`，页标题 `Showing new listings for Monday, 2 December 2024`。缓存原响应 SHA-256 `ddfbe22a67089be02162dcde7203218592238b3f73bd84309e93a92eac16b18f`。宽容器显示 534 New、75 Cross、396 Replacement，共 1005，显示上限 2000，三个分段均未分页截断。正文不是逐条审阅的记录。
- [arXiv 2024 感恩节通知](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/) 明确 11-28 ET 暂无公告，11-27 14:00 ET 至 11-29 14:00 ET 前收妥稿合并于 12-01 20:00 ET 公告，对应北京 12-02 09:00；只以此定位批次，12-02 03:35Z 的抓取也不是各稿实际首次公开时刻。其同日 New/Cross/Replacement 身份另外由名单逐行核对，晚修不补进当日精确版本。
- 抽取官方 `dt/dd` 的 ID、标题、题摘、subjects，三个分段单独保留。分类切到 `cs.CL/LG/AI/DC`、`cs.CV/RO`、`cs.AR/PL/OS/PF`、`cs.IR/MA`。入口按语言模型（LLM/Transformer、预训/微调/蒸馏、注意力、上下文、专家）、运行时（inference、GPU、kernel、KV cache、speculative、quantization、TP）、智能体/检索（agent、tool use/call、RAG、benchmark），视觉/VLA/World Model 与 diffusion 同义表达查找。以主题切片内标题补扫遗漏词，不把正则当收录规则；例如补看唯一 `cs.OS` 具名航空应用，以及 CS/设备编译但不写 LLM 的能效 MatMul。窄取标题词和摘要高指示词这一次提取打印 148 New、9 Cross、101 Replacement 原始线索（多标签跨列，不是候选也不是全部题摘审阅数量）；只把语义主线的条目升入完整题摘判断。最终 ID 去掉学科标签/网页重复后按事件家族计数，不把旧 cross 身份算首发。临床、通用视觉、领域预测、广告等宽命中不追日期或正文。
- 首公开保留 [Marconi](https://arxiv.org/abs/2411.19379v1)、[茶缓存](https://arxiv.org/abs/2411.19108v1)、[CogACT](https://arxiv.org/abs/2411.19650v1) 等原始 New；`2411.19xxx` 是 ID，不证明 11 月公开。用候选当前官方元数据检查撤回/勘误/相关身份信号，审当窗版本。必要更早线索分别回到 NVIDIA 9 月作者原文、CogACT 初版项目/模型制品和 KAIST 学位目录，不用索引日期覆盖原证据。
- Replacement 只把有影响信号的相关版本对上当期序号：`2310.08367v2` 为 11-29 10:39 UTC 提交、`2404.02837v2` 为 11-29 15:49、`2410.03136v2` 为 11-28 19:47、`2411.10666v2` 为 11-29 08:16；共同由 12-02 archived Replacement 栏证明公开批次。读取变化所在章节、图表与限制，比较旧版只为判断「已有什么」。`2411.18673`、`2411.19655`、`2411.19943` 的 v2 在 12-02 另提交，归属不挪回本公告。

## 具名抽检证据

| 层级和身份 | 处置依据 |
| --- | --- |
| arXiv New [2411.18940](https://arxiv.org/abs/2411.18940v1)、[2411.18730](https://arxiv.org/abs/2411.18730v1) | 临床笔记合成继续预训、放射科应用综述。即使借用通用 LM/预训术语，贡献的验证对象仍为本次暂缓的医学，不用数据节点绕过。 |
| arXiv New [2411.19862](https://arxiv.org/abs/2411.19862v1) | 跨域推荐的两种提示与评价，不是推理/训练/检索机制。 |
| arXiv New [2411.18845](https://arxiv.org/abs/2411.18845v1) | cs.OS 补检：标题是低空航空应用系统，不能按“AI 操作系统”词组当 LLM runtime 候选。 |
| arXiv New [2411.18889](https://arxiv.org/abs/2411.18889v1) | OpenACC/OpenMP offload 的宏适配入口；相比入选 kernel 能效实测，题摘未形成 LLM 算子或运行约束的新证据。 |
| arXiv New [2411.19548](https://arxiv.org/abs/2411.19548v1) | 通过视频先验修复新路径的 3DGS 场景渲染；没有验证 action-conditioned transition、可持续隐藏状态或实体闭环，不能以标题 world model 自动入选。 |
| arXiv New [2411.19478](https://arxiv.org/abs/2411.19478v1) | 外部搜索 API + query parsing、重排、extractor 组合。题摘的 freshness 来自借用在线索引，生产部署未证额外适用性/故障边界；未把外送内容直接做新检索机制。 |
| arXiv New [2411.19504](https://arxiv.org/abs/2411.19504v1) | 增多表和伸缩上下文、加 symbolic 例题；覆盖到该任务本身是可用基准，不表明长度外变量已作为独立反证控制。与 DENIAHL 按同门槛。 |
| arXiv New [2411.19655](https://arxiv.org/abs/2411.19655v1) | Wikipedia claim 改写构造配对的真假长文本；有数据用途，但该源题摘的证明仍是新数据难度和单点评委准确率，没有经具体对照定位 evaluator 的设计取舍。 |
| arXiv New [2411.19547](https://arxiv.org/abs/2411.19547v1) | API-Bank 上 critic 筛基于环境 rollout 的训练信号，在有限技能集示范可行；选择规则与循环未建立区别于已有 critic/拒绝采样的控制条件，和 Auto-RAG 的学习检索 stopping action 不同。 |
| arXiv Cross [2411.19158](https://arxiv.org/abs/2411.19158v1)、[2411.19666](https://arxiv.org/abs/2411.19666v1) | 天文去卷积与病理 WSI 模型的领域研究，不能由 CV/AI 标签进入暂停范围。 |
| arXiv Replacement [2411.18077v2](https://arxiv.org/abs/2411.18077v2)、[2411.17616v2](https://arxiv.org/abs/2411.17616v2) | 对照前后方法/实验骨架及目标条目：MiniKV 保持 persistent heavy hitters + layer-selectivity，Skip-Cache 保持原跳接与 smoothness；未将版本号算作新增可采用机制。 |
| arXiv Replacement [2411.04746v2](https://arxiv.org/abs/2411.04746v2) | RF-Solver/RF-Edit 与 inversion 误差链已在 v1；v2 可见新的实验设置补充，未以更长文本重新入选机制。 |
| Kimi 开放平台、Meta 具名例 | [Kimi 12-02](https://platform.kimi.com/blog/posts/changelog#2024年12月2日) 的企业多账号与 UI/发票日志不披露 LLM cache、tenant 隔离或模型能力；[Meta BiMediX2](https://ai.meta.com/blog/bimedix-built-with-llama/) 为医疗适配，非同日 FAIR 新机制。两者都不是来源未访问。 |

第一批独立准入校准检查 Marconi、理论锦标赛、TeaCache、ACID、CogACT、DyVTE、LoRA-SB、DENIAHL，并以 Kimi、 EHR 和 LLM 跨域推荐为排除样本；保留局部效应，特别是锦标赛逐题、独立性与最坏候选对限制，及 NIAH 构念限制。后续经第二批对照明确增量，不把主题相合当实质新证据。Books 的 Marconi 只取确有缺口的状态 admission/eviction；[原文 §4–5](https://arxiv.org/html/2411.19379v1#S4) 对相邻 exact replay/INT8 的写入前后核验已完成。

## 非论文入口的可复查停点

- OpenAI [RSS](https://openai.com/news/rss.xml)：按 item 的 pubDate 换 Asia/Shanghai，11-21 red teaming 到 12-04 客户故事间无所查官方 RSS 条目；未用 summary 或更新日期替代 pubDate。Qwen [RSS](https://qwenlm.github.io/blog/index.xml)：11-28 00:00:03+08 QwQ 到 12-25 00:00:03+08 QVQ，没有目标日期条目。
- Anthropic [12-01 原件](https://web.archive.org/web/20241201010440id_/https://www.anthropic.com/news)与 [12-04 原件](https://web.archive.org/web/20241204032124/https://www.anthropic.com/news)是相邻历史导航观察，后档 `publishedOn` 字段 `2024-12-03T19:40:00.000Z` 对应 [Claude 3.5 Haiku on AWS Trainium2 and model distillation](https://www.anthropic.com/news/trainium2-and-distillation)，已超窗；不是把整个机构的 arXiv 未发行/无遗漏当作结论。
- Seed [论文](https://seed.bytedance.com/en/public_papers)和[研究博客](https://seed.bytedance.com/en/research)：筛 2024、US locale。科研 `page_token` 0、20：有效条数 19、18，第二页已穿过 10 月之前（因此不扫 40 起更早）；博客 0、20：2、0，下一页标 has_more=false。FullStack Bench 的 `ArticleMeta.ID=149`, `PublishDate=1733155200000` 对应本地 12-03；和[原页](https://seed.bytedance.com/en/public_papers/fullstack-bench-evaluating-llms-as-full-stack-coders)一致，不以 UTC 日期搬回本日。
- 百度 [当期分段](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[静态原件](https://bce.bdstatic.com/p3m/ai-doc/online/WENXINWORKSHOP/ai-doc/WENXINWORKSHOP/page-data/Dlfmc9dxj/page-data.json)：读 2024 年 11 月/12 月 h2 邻接，12-04 计费/SDK 与 11-29 批量预测 API 之间无条；页 UI 的当前日期与近年菜单不用于本窗。其余历史限制/重开证据见 [报告 §5](../../03/README.md#5-缺口与下一步)。
