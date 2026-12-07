# 2024-08-01 Daily：来源与筛选

本窗为北京时间 2024-07-31，自 8 月 1 日日报归档；下方先列日期原件，再列实际筛选和停止点。审阅与独立验收见[日报](../../01/README.md)。

- [arXiv CS 原榜](https://web.archive.org/web/20240731015335id_/https://arxiv.org/list/cs/new)抓取 `2024-07-31T01:53:35Z`，CDX digest `SZWSECOPQCRBGP5BPHDV7BQM56EYMCNL`（本地正文 `/private/tmp/asd-julaug24.Wfv7wY/20240731.html`）。三段是 Wednesday, 31 July 2024：298 New、38 Cross、230 Replacement；不是候选数。Meta Llama 3.1 的后发 arXiv `2407.21783` 不在本窗，见次日 08-01 原榜；同族仍须分离后发报告是否独立改变已公开判断。
- [Gemma Scope 机构原发](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/)作者页面标 07-31，`article:published_time` 和 `datePublished` 是 `2024-07-31T00:00:00Z`，本日应检查实际同日公开的作者权重与部署/评估范围。JumpReLU 机制此前已经公开；套件跨层发布可改变可复查实验的外部接口，不能因为共享 JumpReLU 就忽略不同事件，也不重算模型机制。[arXiv 精确 v1](https://arxiv.org/abs/2408.05147v1)后发，08-12 公告，不向前回填当日没有公开的实验与最新版卡片。
- [Anthropic Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024)标 07-31，现页两个发布日期字段为 `2024-07-31T00:00:00Z`；[原研究集合主页](https://transformer-circuits.pub/)同条 `data-date=2024-07-31` 链至 [原文](https://transformer-circuits.pub/2024/july-update/index.html)。另有机构目录机器字段 `2024-07-31T19:21Z` 的近窗线索，须先判断字段角色是不是实际发出时刻，不混同 CMS/更新时间；重点核能支持当日的 author 出处及少数具有方法差额的段落，作者自称阶段性研究，不合并为成熟结论。

## 实际检查与停止点

执行：2026-12-03（北京时间）。原榜停止 `New 298/298 → Cross 38/38 → Replacement 230/230`，这里只说明原页三段均恢复。用 `browse.rb` 解析 `dt/dd`、论文 ID、分类、标题与摘要，按 `CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 分组取相关标题和主题切片。实际主题包括 checkpoint/模型并行、显存/推理/early exit、attention/cache/KV、压缩/稀疏/蒸馏、语言模型学习与检验、图文/音画建模、VLA/经验与控制、RAG/向量索引、Agent/可靠性。再用相关标题浏览补查不写通用关键词的 OmniBal、ThinK、SOAR、Bella 等，不对三段全体逐篇关闭。范围明确不符止于标题；有相关性或含糊才读完整题摘，出版/撤回信号看精确版本与当前记录。Cross 按 arXiv ID 不另生家族。后续版本的日期不是本榜的版本身份。

- [OpenAI RSS](https://openai.com/news/rss.xml) 和 [Qwen RSS](https://qwenlm.github.io/blog/index.xml)分别解析 1435、44 项可见条目；只按原 `pubDate` 转 `+08:00` 检查本窗。07-25 SearchGPT、08-06 Structured Outputs、08-08 Qwen2-Math 是边界而非候选；Research 定点补检没有找到窗口内原发技术正文。Anthropic 原站从 [Interpretability 目录第 14 页](https://www.anthropic.com/research/team/interpretability?bdd1d8a9_page=14) 定点核 July，作者正文和官方 `Published` 日级字段一致；`data-date` 就在链接的 `<a href="2024/july-update/index.html" ...>` 上。研究目录另有近窗 CMS 时间线索，但不是作者研究正文标注的发出时刻，不能代替双日级来源。正文按 `New Posts` 五项判断，只采用反向抽样的 feature-sensitivity 证据，未把其余阶段性观点合并为成熟研究。
- Google Research [七月列表](https://research.google/blog/2024/07/)可见末端 07-26；DeepMind 联合发布原件见上。历史 Scope [原 README](https://huggingface.co/google/gemma-scope/raw/a6a86235ca4ee1ee177448178c06ffab9fc90958/README.md)的 `Full weight` 表前身显示 2B/9B PT 每层三位点，27B PT/9B IT 局部位点以及技报 TODO；部分单独权重仓库已在 07-31 正式公告前提交，不把私有/准备 commit 单独当公共发布时间。现 [Scope 技报 GCS 对象](https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf) `Last-Modified: Fri, 09 Aug 2024 16:17:46 GMT`；现 [ShieldGemma 对象](https://storage.googleapis.com/deepmind-media/gemma/shieldgemma-report.pdf) `Last-Modified: Wed, 31 Jul 2024 19:39:18 GMT`（北京时间 08-01）。对象创建/修改不是博客发出时刻，但不足以证明当前完整版本当日可得；7 月 31 日 ShieldGemma 只按作者发布段及[同日分发公告](https://huggingface.co/blog/gemma-july-update)的分类器和规模，不倒填完整 PDF。Gemma 2 2B 单独是已公开同族蒸馏/结构下的小权重尺寸与兼容性，不依单排行榜重算机制。部署适配触发 TensorRT-LLM 的 0.11/0.12 发布边界与 llama.cpp 当时 Gemma2ForCausalLM 支持；没有去扫这些项目其他版本。
- [FAIR 目录邻窗页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)、[SAM 2 原发布](https://ai.meta.com/blog/segment-anything-2/)与 [Llama 3.1 原说明](https://ai.meta.com/blog/meta-llama-3-1/)核同族，目录显示日不能替代源码归属。DeepSeek [变更记录](https://api-docs.deepseek.com/updates/)看 07-25、08-02 之间及组织入口的模型线索。Moonshot [7 月 31 日 changelog](https://platform.kimi.com/blog/posts/changelog#2024年7月31日)列 MoonPalace、Context Caching 管理翻页、用户消费及嵌入式计算器；无新缓存读写、TTL 或持久语义，不重复之前公测。
- Seed 2024 API `get_article_list_v2?article_type=(1|2)&publish_year=2024&count=20&page_token=(0|20|40)&order_desc=true`，中文/英文分别询问并在 `has_more=false` 停止。英文论文响应实际 19/18/10 项，Blog 实际 2/0 项；中文论文响应无子项, Blog 实际 2/0/0 项。只读可见日期、标题及 ByteCheckpoint 窗外归属，不拿 `total`/`UpdateTime` 计当日成果。
- Z.ai 从 2024-07-31 具名的 GLM-4 版本交叉回首查目录、原仓库与发布说明，未把新站无历史当零。百度、MiniMax 现目录、组织技术入口和按本窗检索未恢复可靠当日原目录；只留覆盖缺口，不扩大搜索到其他日期/周源。MiMo 以官方首代仓库确认未出现。显式暂停来源没有检查或替代请求。按需只做已触发的原稿、版本或评价入口；CoLLAs [接收页](https://lifelong-ml.cc/Conferences/2024/acceptedpapers)和 [2025-02-17 PMLR 实际卷发表](https://proceedings.mlr.press/v274/)只约束 DAAG/ARCLE 归属，不用周源、也不遍历其它投稿。lm-eval 检查限论文自报 harness 版本/任务，不为当日协议另做 release 扫描。

## 准入校准及可复查排除

首批父代理在写入前独立核 Gemma Scope、ThinK、Early Exit、Anthropic 样本，以及代表性的常规低秩、辩论因果、DPO 修订和安全边界；后续把 2407.20505 的**辩论因果**关闭，但其原文 §6.2 的标签差额单独纳入，不以同一否决理由丢掉负面评价证据。最终候选表直接维护在[报告 §3](../../01/README.md#3-候选与判断)，此处不设第二份清单。所有安全材料仅保留可防御结论与评价边界，不推导或复制攻击方法、命令、提示及复现实例。

| 对象 | 本日处分与具体依据 |
| --- | --- |
| [2407.20244 v1](https://arxiv.org/abs/2407.20244v1) / [2407.20276 v1](https://arxiv.org/abs/2407.20276v1) | 一组逻辑题上的 ATP 指令与常用 CoT 表现近似；随机基线工作主要是玩具决策和一般推荐类比。都不够支持新的模型机制或执行门槛。 |
| [2407.20256 v1](https://arxiv.org/abs/2407.20256v1) | 元数据标早期 North East Database Day 海报，作者另有公开参与记录；新正文还是小型企业数据初步点对照，无法把性能差与数据分布、schema、prompt、访问限制配平以推导新的通用设计。未把海报经历断言为 exact-v1 正文日。 |
| [2407.20266 v1](https://arxiv.org/html/2407.20266v1) / [2407.20537 v1](https://arxiv.org/abs/2407.20537v1) | 低秩分解需用 FPS 查掉 FLOPs/墙时混淆，但其针对 CNN 卷积结构的重整不建立 Transformer 系统对照；Switchboard 是通用硬件模拟器，不是本窗大模型 kernel 或执行计划的证据。 |
| [2407.20311 v1](https://arxiv.org/abs/2407.20311v1) | 作者的 v1 comments 自注 ICML 2024 tutorial，更早公开信号，作者页同时指旧 arXiv deprecated；不把榜单 v1 直接当机制首公开、不追其外链路径。 |
| [2407.20516 v1](https://arxiv.org/abs/2407.20516v1) / [2407.20529 v1](https://arxiv.org/abs/2407.20529v1) | unlearning 总结/安全风险综述，不含改变本项目执行/评价的独立实验；只核判断层信号，安全步骤不处理。 |
| [2407.20557 v1](https://arxiv.org/abs/2407.20557v1) | CELLM 的摘要只说 FedLoRA 与更新稀疏组合；现 [版本记录](https://arxiv.org/abs/2407.20557)明确是 arXiv Admin 撤回，v1/v2 均标 `withdrawn`，不能用摘要或旧版进入候选、Books。 |
| [2407.20650 v1](https://arxiv.org/abs/2407.20650v1) | SaLSa 原榜 comments 的 IJCNN 2024/text overlap 信号指向[早会教程/论文场次](https://confcats-siteplex.s3.us-east-1.amazonaws.com/wcci24/IEEE_WCCI_2024_Program_7c48ff24cf.pdf#page=196)，同作者同算法 07-01 列于会程；没有核到当日独立设计差额，不重算。 |
| [2407.20445 v1](https://arxiv.org/abs/2407.20445v1) / [2407.20727 v1](https://arxiv.org/abs/2407.20727v1) / [2407.20962 v1](https://arxiv.org/abs/2407.20962v1) | FUTGA 为音乐的时间描述/数据应用；SceneTeller 为已有 LLM、CAD 与美术渲染衔接，不建行动条件 transition 或独立系统机制；MMTrail 数据规模、跨模态注释和描述融合未隔离对前景声音、背景音乐两种 identity 的新约束，不能仅凭样本工程纳入。 |
| [2407.20743 v1](https://arxiv.org/abs/2407.20743v1) / [2407.20845 v1](https://arxiv.org/abs/2407.20845v1) / [2407.20899 v1](https://arxiv.org/abs/2407.20899v1) | Meltemi 的通用持续预训练/翻译指令在新语种落地；图表视觉通道诊断只支持定义好的图形刺激和一个 CLIP encoder；图像 CNN 解释流水线没有证明文本表述的新增因果真实性或大模型设计差额。不为主题相同而纳入。 |
| [2407.20806 v1](https://arxiv.org/abs/2407.20806v1) | [作者包历史](https://pypi.org/project/arcle/)已有 2023/2024 的 ARC 环境。这里 v1 描述 operation/selection 协议及个别任务上的 PPO 学习，不是环境首发，不建立新任务迁移或 foundation-model rollout 的实证。 |
| [DPO 2305.18290 v2/v3](https://arxiv.org/html/2305.18290v3) / [AR universality 2309.06979 v2/v3](https://arxiv.org/html/2309.06979v3) | 段落重排、文献引用和表述变化；对照关键目标/实验或定理条件未发现当日重新定义结论。 |
| [Compression survey 2308.07633 v3/v4](https://arxiv.org/html/2308.07633v4) / [Packing 2407.09105 v3/v4](https://arxiv.org/html/2407.09105v4) / [Metrology 2407.16711 v1/v2](https://arxiv.org/html/2407.16711v2) | 压缩综述新增分类/相关工作而非独立机制测量；packing 的新描述没有改变 mask/数据或核心执行结果；metrology 新增致谢。 |
| [Chain of Code v3/v4](https://arxiv.org/html/2312.04474v4)；[Meta-Rewarding v1/v2](https://arxiv.org/html/2407.19594v2)；[MimiQ v1/v2](https://arxiv.org/html/2407.20021v2)；[AxiomVision v1/v2](https://arxiv.org/html/2407.20124v2) | 正文段落对照无新增命题/实验；未因在当日 replacement 榜出现而倒入原论文。 |
| [Task demands v1/v2](https://arxiv.org/html/2404.02418v2)；[Steering v1/v2](https://arxiv.org/html/2406.00045v2)；[MMWorld v2/v3](https://arxiv.org/html/2406.08407v3) | task-demand v2 重组论证、补背景/伦理和复现说明，未改变 free-gen/forced-choice、logprob/metalinguistic 对照；steering 摘要措辞；MMWorld 汇总/结论重写而不是新的实验判据。 |
| [ChatGLM v1/v2](https://arxiv.org/html/2406.12793v2) / [SpatialBot v3/v4](https://arxiv.org/html/2406.13642v4) | GLM-4 NCB 的段落及引用变化，表 6 和关键对照 v1 已有；SpatialBot 新小节/表示结构，但 RT-X 对比不是 v4 的新机制或新动作实验，v3 已有。 |
| [MMAU v1/v2](https://arxiv.org/html/2407.18961v2) / [MoNE v1/v2](https://arxiv.org/html/2407.19985v2) | 前者 tool-use 数据描述/措辞没显示更新能力指标或独立新结果；后者若干段落改写和术语，在当日标题下未看到改变 token 预算或层级路由对照的证据。 |

与本窗贡献有关且有实质版差者保留于报告：FMA 的新增对照、REFT 的保护种类与新测量、C-RAG 的对数项纠错。不按新旧标题长度、摘要相似或文件体积判重大性。只有发生具体影响的更早精确原稿、撤回、安全说明或新实验才重开相应项。
