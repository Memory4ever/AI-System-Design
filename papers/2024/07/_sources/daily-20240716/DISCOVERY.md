# 2024-07-16 Daily：发现、准入与修订记录

窗口：北京时间 2024-07-15。执行起点 2026-12-03T02:00:10+08:00。未拿相邻日报、旧 Weekly、arXiv 提交日期或第三方收录时间反推当日候选。

## arXiv 原公告及实际范围

- [2024-07-15 01:37:13 UTC 原始保存](https://web.archive.org/web/20240715013713id_/https://arxiv.org/list/cs/new)，[CDX 限日查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240715&to=20240715&output=json)，digest `JRCB2RHP4R6VWFRVQDCXK3LHJJB2ODRB`；原始 HTML SHA-256 `b6dbc0cb9cf8774cfbb51d44c6ea589469d3e43068d8fb11ce14ca63f8876461`。页头 `Monday, 15 July 2024`，三个分段依次 324/324 New、47/47 Cross、255/255 Replacement。全段可见不等于全项准入；此处不把旧替换算首发。依[arXiv 公告规则](https://info.arxiv.org/help/availability.html)纽约周日晚夏令时批次对应北京时间星期一 7 月 15 日；不是以快照时刻宣布每篇的实际公开时分，论文 abs 页的 7 月 11/12 日是提交日期。Replacement 由本榜和官方版本历史交叉定位精确版本。
- 主题切片：`cs.CL/LG/AI` 取 `LLM/foundation model/Transformer/SSM/MIM`、`pre-training/fine-tuning/LoRA/packing/preference`、`tokenizer/prompt compression/embedding/context/RAG/memory/agent`、`verification/eval/regression/refusal`；`cs.DC/AR/PL/OS/PF` 取 `accelerator/compilation/sparsity/collective/elastic/split serving/memory/quantization`；`cs.CV/RO` 围绕 `multimodal/diffusion/parallel sampling/action-conditioned/policy/VLA`；`cs.MA/IR` 围绕任务协作、索引和证据检索。按原榜三段的相关标题补查至各段尾（相关类尾部覆盖 `2407.09475` New、`2407.09437` Cross，Replacement 至原榜所列末尾）；语义可能相关的读取完整标题及摘要，后继深度随贡献。相关命中以论文 ID 归并跨类，不以关键词或固定保留率定入选，不将非本主题条目变成逐项关闭队列。
- 安全相关只证防守评价、风险边界或安全约束，不纳入可能帮助开发攻击、绕过、漏洞复现或自动化 offensive 流程的内容。按授权全程不打开 Hunyuan 入口及不可拆分路线，不核指定 OpenReview 单条及其衍生途径；AI for Science 暂停，仅作范围区分。

## 本窗题摘筛选和改判

首次拟入选题、精确版本、证据和最终处置见[日报 §3–4](../../16/README.md#3-候选与判断)。首批校准含 MultiWorld、DPO 理论、Prompt Compression、FlashAttention Packing、MUSCLE 与领域 prompting、辅导 verifier 和小模型发布的边界；追加批复核方法、收益尺度及安全边界。无通用条目配额。补读后：MultiWorld 的跨运行时设想缩到通信微基准，2+2+2；辅导稿有首错定位的独立标注、F1 和人评，保留有限的验证接口；Danube3 不因发布入选，由 v1 §6 同 checkpoint 量化对照达到准入。层重排没有可采用的性能证据，但冻结模型、同模型介入与任务差异是直接证据。图像模型与编译只取可迁移组件约束，分别保留任务/设备边界。

| 代表性进池外原件 | 具体处置 |
| --- | --- |
| [2407.08836](https://arxiv.org/abs/2407.08836)、[2407.09424](https://arxiv.org/abs/2407.09424) | 前者是电网任务的熟悉 prompting/CoT/ToT 与自建样本；后者移植 continual pre-training、指令、偏好到 6G，新增任务不是通信系统、模型架构或训练机制；均未另追首次公共正文。 |
| [2407.09025](https://arxiv.org/abs/2407.09025) | 完整题摘表明效果测试落在表格布局检测和 QA，三组件按工作表锚点、单元格地址及格式编码。没有题摘证据表明这些 task-specific 保留规则适用一般上下文压缩、依赖保真或统一结构接口；不把压缩倍数当主线机制或其他输入的保真证明。 |
| [2407.08898](https://arxiv.org/abs/2407.08898)、[2407.09287](https://arxiv.org/html/2407.09287v1) | IDAT 的互动收集及澄清语料是真实贡献，但题摘仅立数据/工具，未显示现有评价导致哪类真实失效或隔离通用运行契约。IGOR 的具体 virtual task manager 和 LLM→RL policy 在 IGLU/Crafter 验收，定点核实验表仍是领域动作词表/生成训练数据与游戏成功对照，未隔离跨任务执行反馈、异常恢复或权限。 |
| [2407.08937](https://arxiv.org/abs/2407.08937)、[2407.09394](https://arxiv.org/abs/2407.09394) | 前者经验诱导/分类→提示，未从定性中间步骤分离长期写入、错误传播和更新保证；后者以用户数据/交互调节 RAG，摘要未给隔离 agent 或可迁移的检索失效边界。 |
| [2407.09111](https://arxiv.org/abs/2407.09111)、[2407.09221](https://arxiv.org/abs/2407.09221) | 一个是推理优化技术教程，一个是借认知科学设计 Evals 的观点；虽与主线相关，题摘未提供新可对照机制、失效条件或纠错证据。 |
| [2407.09250v1](https://arxiv.org/pdf/2407.09250v1) | LoRA+SplitFed，§IV/Fig.2 的收益是选定无线时延模型内的带宽和精度参数共同优化，相对配置为仿真。未增加有实测学习曲线、故障或实际传输约束的新 split/聚合机制；不能把模拟延迟当等质量实训差异。 |
| [2407.08787](https://arxiv.org/abs/2407.08787)、[2407.08890](https://arxiv.org/abs/2407.08890)、[2407.08983](https://arxiv.org/abs/2407.08983) | 分别是弱图文对的下游分类子集/伪标注组合、小代码模型的语法探针及把模型置信度重分到 AST；未据任务改进或显示解释断言新的对齐、因果或可信验收规则。 |
| 2407.08970、2407.09164、2407.09447（原公告身份） | 安全信号：不吸收隐藏控制、针对代码模型的注入或自动化红队生成步骤；题摘未建立可与攻击实施分离并值得本次入选的新的生产防守控制。安全拒绝的误报/漏报证据在已收录的反侧独立保留，不套用安全保证。 |
| 2407.08922、2407.08940、2407.09274、2407.09357（原公告身份） | 标题明确的科学/生物领域材料，按暂停，不进入方法、评分、模型控制或 Books；不收为待评或零命中。 |

## Replacement 实质性抽查

按原榜身份、当日精确版本、原条目评论和影响判断的对照变化确认；不遍历版本链或把排版差异独立评分。

- [2402.09497v1](https://arxiv.org/html/2402.09497v1) → [v2 §6.2](https://arxiv.org/html/2402.09497v2#S6.SS2)：新测试未见类别 Tbl.4、过采样 Fig.4 与有限需求切片 Tbl.5。只为防守核查，未保留违规操作原件摘抄。
- [2402.19449v1](https://arxiv.org/html/2402.19449v1) → [v2](https://arxiv.org/html/2402.19449v2)：新加真实视觉受控子采样/模型对照。词频差的原语言实验不重复算首次。
- [2403.08845v1](https://arxiv.org/html/2403.08845v1) → [v2 §5.3](https://arxiv.org/html/2403.08845v2#S5.SS3)：保留 GPT-Fast/torch.compile 的新增可比路径及反侧，不重列原共享前缀机制。
- [2405.04437v1](https://arxiv.org/html/2405.04437v1) → [v2 §6](https://arxiv.org/html/2405.04437v2#S6)：v1 有阶段局部件，v2 增 50 请求静态 makespan 和页粒度/容量对照，不采用新版其他未测实现或生产推断。
- [2406.04313v3](https://arxiv.org/html/2406.04313v3) → [v4](https://arxiv.org/html/2406.04313v4)：Tbl.2 列/比较对象及 Tbl.5 能力分项有实质变化，非仅撤去引言插图。只留防守侧限制。
- [2407.04622v1](https://arxiv.org/html/2407.04622v1) → [v2](https://arxiv.org/html/2407.04622v2)：核原榜修订说明、Fig.3 与 A.9 的独立 assigned/open 对照。
- [2405.10632v5](https://arxiv.org/html/2405.10632v5) 相对 v4 的图表/案例叙述修订无新的受控 HIE 条件；[2407.06581v3](https://arxiv.org/html/2407.06581v3) 相对 v2 的题摘/措辞更正不改变视觉任务对照；[2407.06617v2](https://arxiv.org/html/2407.06617v2) 相对 v1 仅标题/版本表现，未出现新并行控制；[2407.07840v2](https://arxiv.org/html/2407.07840v2) 补致谢未改分解一致性实验；[2407.07775v2](https://arxiv.org/html/2407.07775v2) 相对 v1 改摘要措辞，未改导航分权或指标；[2407.08103v2](https://arxiv.org/html/2407.08103v2) 原榜会议标记，v1/v2 正文关键口径不变。
- 安全修订排除：[2406.14393v2](https://arxiv.org/abs/2406.14393v2) 的原榜新增项目链接/引言措辞不改变防守结论；[2407.07403v2](https://arxiv.org/abs/2407.07403v2) 是综述修订，未提供新的独立防守对照。未追攻击材料或使用暂停 OpenReview 入口。

## 每日官方入口及定点补检

| 入口 | 查询与停止点 |
| --- | --- |
| OpenAI / Qwen | [OpenAI RSS](https://openai.com/news/rss.xml) `pubDate` 转北京日，近项 7 月 10/17/18；[Qwen RSS](https://qwenlm.github.io/blog/index.xml) 近项 Qwen2 6 月 7、Qwen2-Math 8 月 8。只判明可见日期段内无本窗的主题新正文。 |
| Anthropic / Google | [Anthropic News](https://www.anthropic.com/news) 与同域 `after:2024-07-10 before:2024-07-18 model/training/agent` 定点；[Google Research July archive](https://research.google/blog/2024/07/)公开博客及 [DeepMind 页9](https://deepmind.google/blog/page/9/)、目标窗口 `site:deepmind.google`/`site:research.google` 主题定点，现存 blog 7 月 16/18/19/22 附近日均不代替作者在 arXiv 出版。ICML 日期看[官方预告](https://deepmind.google/blog/google-deepmind-at-icml-2024/)；不扫会场/全站。 |
| Meta / DeepSeek / Moonshot | [Meta FAIR 原文](https://ai.meta.com/blog/meta-fair-research-new-releases/)和 [Llama 3 技术报告](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)、官方域 7 月 15 日 `LLM/training/inference`；[DeepSeek API updates](https://api-docs.deepseek.com/updates/)七月可见 24/25 日及 [DeepSeek org](https://github.com/deepseek-ai)；[Kimi changelog](https://platform.kimi.com/blog/posts/changelog) 1/10/31 日及 [MoonshotAI](https://github.com/MoonshotAI) 的现存项目。历史公告未完整恢复，不由现代项目 landing 断旧档。 |
| Z.ai / Seed | [智谱研究](https://www.zhipuai.cn/zh/research)与官网 `2024-07-15 / 7月15日 + GLM/推理/训练`；[Seed 论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 页 0/20/40（`x-tt-locale: US`，现存 19/18/10 项、最后 `has_more=false`），以 `ArticleMeta.PublishDate`/ExternalLinks 核窗口近邻：页 20 中 7 月 10 日有关联 `2407.07577`、`2407.07895`、`2407.04675`，下一个可见日期为 7 月 29 日。相同 API `article_type=2` Blog 现存两项，最老 10 月 11 日，页 20 空后停，不能判七月无文。 |
| 百度 / MiMo / MiniMax | [百度官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)当月节点与 `site:ernie.baidu.com` 2024-07-15；[MiMo](https://github.com/XiaomiMiMo/MiMo)官方初代在 2025 年；MiniMax [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)及[八月可核近邻](https://www.minimax.io/news/3-billion-interactions)，同域 2024-07-15 定点。后两类年代边界不能补出七月完整文章。 |
| H2O-Danube3 | [厂商正式稿](https://h2o.ai/company/press-media/2024/h2o-announces-the-launch-of-danube3-series/)显示 7 月 17；[H2O 自家媒体目录](https://h2o.ai/ko/company/press-releases/)列 7 月 15 的 “Just Released” 媒体条目，未证明 artifact 权限的发生时间。[作者模型卡](https://huggingface.co/h2oai/h2o-danube3-4b-base)和 [v1](https://arxiv.org/html/2407.09276v1) 验身份；本日仅按本榜计新的作者技术报告及其同 checkpoint 的量化对照，而非追认新闻、权重和印行三次。 |
| SmolLM | [官方技术稿](https://huggingface.co/blog/smollm)显示 2024-07-16；[公开原 PR 元数据](https://api.github.com/repos/huggingface/blog/pulls/2217)的 `created_at=2024-07-16T15:23:01Z`（北京当日 23:23:01），[首提交正文](https://raw.githubusercontent.com/huggingface/blog/d2d674b66c23042ddf8723844332493a431a2619/smollm.md)已有技术机制，见[日期去重证据](../daily-20240717/DISCOVERY.md)。[权重库 API](https://huggingface.co/api/models/HuggingFaceTB/SmolLM-135M) `createdAt=2024-07-14T21:45:18Z`，[提交列表](https://huggingface.co/api/models/HuggingFaceTB/SmolLM-135M/commits/main)权重提交 `2024-07-14T21:46:33Z`，两者是 7 月 15 北京日的设施时间，不能证明何时从未发布切换到公开。本窗隔离该 artifact 首公开问题，技术稿不回填。 |
| 触发与未触发 | Bifurcated Attention、vAttention 的 v2 源由 arXiv Replacement 定点取证，无会议整批、项目关键 release/RFC 触发。以日期主题定点检索 TensorRT-LLM/llama.cpp/JAX/TorchTitan，未见本窗应深审的独立原件；当代 README 的无年份 07/15 标签或代码示例时间不是 2024 release。其它按需及全部周频不扫描。 |
