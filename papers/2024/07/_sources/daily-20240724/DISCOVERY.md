# 2024-07-24 Daily：发现与筛选记录

本窗为北京时间 2024-07-23；手工补跑于 2026-12-03（UTC+08:00），只采用本日原始来源；不以旧 Weekly、他日报告或 Catchup 反推。来源与候选的正式处置见[日报](../../24/README.md)。

- [arXiv 官方 CS 三段回放](https://web.archive.org/web/20240723034057id_/https://arxiv.org/list/cs/new)抓取于 `2024-07-23T03:40:57Z`；下载正文的 SHA-1 Base32 `STY3LGU5AKLNDBJW5WXGTUMFJVBYFOLO` 与 CDX 相同。三段页眉均为 Tuesday, 23 July 2024：608 New、76 Cross、509 Replacement，全是原始列表行，不能合并成候选池或逐项待办。原件缓存 `/private/tmp/asd-julaug24.Wfv7wY/20240723.html`，按当日主题和同义词过滤再作题摘语义判断。
- Meta [Llama 3.1 作者发布](https://ai.meta.com/blog/meta-llama-3-1/)与[同日厂商技术条目](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)均标 07-23。对齐精确版本范围后核当时公开的模型、训练/部署机制与实际边界；不把周频合作方列表作为新扫描队列，不把品牌的相对表现当统一 benchmark。后来的 [arXiv 2407.21783](https://arxiv.org/abs/2407.21783) 为同家族的另一发行面，v1 07-31 提交，不用来重置作者报告归属；当前厂商 PDF 需注意是否为后更新的快照。
- 作者公告明确链接 [Llama Stack RFC-0001](https://github.com/meta-llama/llama-toolchain/issues/6)；原入口现重定向到 [OGX 保存的 Issue #6](https://github.com/ogx-ai/ogx/issues/6)，HTML 中议题 `createdAt: 2024-07-23T14:55:17Z`，同页链接的 PR `createdAt: 2024-07-23T15:46:06Z`，均在本窗。定点读取 [PR #8 原始补丁](https://patch-diff.githubusercontent.com/raw/ogx-ai/ogx/pull/8.patch) 的头一个提交 `417ba2aea0e014683806c8dea4d2de65968d6405`，只认该提案及其 Limitations，不引入 8 月的后续补丁或现行 API。
- [Falcon2-11B v1](https://arxiv.org/abs/2407.14885v1) `2024-07-20T14:23:15Z` 是提交，不是公开日；已在本窗 07-23 New 原榜找到该 ID，[arXiv DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2407.14885)为 `2024-07-23T02:51:19.000Z`。定点对照 [TII 作者既有技术说明](https://falcon-lm.github.io/blog/falcon2-11b/)与原稿，区分旧权重/模型架构发布和新增训练失稳、组批或数据阶段证据；不按媒体标注把论文移到 07-20。

## 每日原始入口切片

- OpenAI、Qwen：解析 [OpenAI RSS](https://openai.com/news/rss.xml) 与 [Qwen RSS](https://qwenlm.github.io/blog/index.xml) 的 `pubDate` 转 UTC+08:00。OpenAI 相邻为 07-18 两条、07-24 17:00 的 Rule-Based Rewards；Qwen 相邻技术条目为 06-07 Qwen2、08-08 Qwen2-Math。本窗在这两份 Feed 无条目；此边界不代表机构全目录。
- Anthropic：[Research](https://www.anthropic.com/research) 与官方域 `July 23 2024 Anthropic research model` 定点，查到题名仅写 7 月的 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-july-2024)，详情明示 07-31，不混入。当前入口未还原本窗全技术切片。
- Google AI：[Google Research 2024 年 7 月档](https://research.google/blog/2024/07/)可见日期 07-09、16、18、22、25、26，无 23；[DeepMind ICML 预告](https://deepmind.google/blog/google-deepmind-at-icml-2024/)本身非本窗论文首公开。会期只触发定点核 [PMLR v235](https://proceedings.mlr.press/v235/) 卷首：07-21～27 举办，卷首标正式发表为 07-08，不扩成会期全论文池。
- Meta：[作者发布](https://ai.meta.com/blog/meta-llama-3-1/)、[论文详情](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)、[负责任发布说明](https://ai.meta.com/blog/meta-llama-3-1-ai-responsibility/)及其同日链接。守护组件随发布说明记录上线角色，不拆成未经独立证据支持的性能候选；[CyberSecEval 3](https://ai.meta.com/research/publications/cyberseceval-3-advancing-the-evaluation-of-cybersecurity-risks-and-capabilities-in-large-language-models/)仅核官方 07-23 发布与防御治理边界，不提取测试向量、攻击工作流或复现操作。与官网域目标日补查相互校对，不遍历合作伙伴。
- DeepSeek：[官方更新日志](https://api-docs.deepseek.com/updates/#date-2024-07-24)窗口夹在 06-28 与 07-24/25；[作者组织](https://github.com/deepseek-ai)、官网域只定点检查日期和相关模型机制。Moonshot：[Kimi 平台日志](https://platform.kimi.com/blog/posts/changelog)、[作者组织](https://github.com/MoonshotAI)与日期检索，现有入口不足以恢复 2024 当日研究切片。
- Hunyuan 及不可拆分路径暂停；指定 OpenReview 对象及替代路径暂停。最初一个含腾讯名称的跨源检索返回索引摘录，未打开该源正文；对暂停对象一次请求仅返回验证页，未访问稿件或元数据。立即停止，均未参与筛选、覆盖结论或替代恢复。
- Z.ai：[Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)、[作者组织](https://github.com/THUDM)限定日期和 GLM；未恢复完备的当日目录。
- Seed：[原始论文目录](https://seed.bytedance.com/en/public_papers)和[技术博客](https://seed.bytedance.com/en/research)的 `get_article_list_v2`，`publish_year=2024`、`count=20`、`order_desc=true`，US/CN 的论文读取 0/20/40 至 `has_more=false`，Blog 分别到 20/40。US 论文 `19+18+10=47` 行，目录宣称总数 52；与窗最近的已回行是 07-10、07-29，CN 论文三页无返回条目但同报总数，Blog 两版本可见条目最早 10-11。不能以缺页、空回包或 0 命中确证覆盖。
- ERNIE：[官方技术博客](https://ernie.baidu.com/blog/zh/)、[千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[作者组织](https://github.com/PaddlePaddle/ERNIE)限定 07-23 / 机制；现有资料不构成日级论文/技术档。MiMo：[首代模型项目](https://github.com/XiaomiMiMo/MiMo)晚于本窗，不适用。MiniMax：[英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)技术入口、[作者组织](https://github.com/MiniMax-AI)只查本日机制，2024 当日可信历史切片未恢复。
- vLLM 的[作者同日技术备忘](https://vllm.ai/blog/2024-07-23-llama31)只作 Meta 发布的部署侧对照，不扫描 vLLM 周频 releases；FAQ、宣传、伙伴计数或单方外推不另立候选。

## arXiv 主题搜索与停止点

在三段榜中只进入来源清单的 12 分类；对重复 ID 去重，先用题名/同义词数据库分组，定点读命中中相关或含混项的完整题摘。主题查以 `language/foundation model, LLM/VLM, pretrain/finetune, preference/reward, long context, KV cache, agent/tool/retrieval/RAG, quantization/GPU/parallelism` 为主，另以 `flow/diffusion, tokenization, decoder/attention, scaling/scheduling, hardware/memory, multimodal/video/embodied/world model, reasoning/evaluation` 做边界标题补检；Falcon2、Seal、dMel、Chain-of-Sight、vTensor、Compact Language Models 等通过组合切片辨认。Replacement 额外筛 correction/withdrawal/重要修订及系统设计反证，不把 509 行作为审阅任务。只对出现信号的精确版本定点比较。三个原始分节均停止于原榜末，范围是约定主题，不是逐项语义审阅。

独立首批准入校准由 `/root` 完成两批：同日权重/报告合并、RFC 验原日期且限于提案、Falcon 只看 5 月作者稿未有的曲线；再校准 arXiv 的实际设计差额与负例。按复核意见把 VMM 和离散流与现有 owner 对照，视频评价必须指出信息或评价控制，不以收录基准凑数。不同材料的有利数字不直接比较。

### 原榜身份与代表性排除

- 日期：纽约夏令时的周一公告 20:00 对应北京时间周二 08:00；原榜显示周二 07-23，抓取原字段 `03:40:57Z` 同属当日。精确提交版本可为前几日；通过 New/Replacement 分节及 arXiv 版本表锁定身份，不把附件页眉的提交日当公告。Falcon2 是 `New #154`，vTensor `New #351`，DFM `New #480`，BOND `New #39`。更新版按同一家族处理，而非双计或补入旧首稿日。
- 去重/窗外：Falcon2 旧模型权重、VLM 与长度阶段不重计；Meta 的后续 `2407.21783`、伙伴介绍和同日作者博客已在发布证据链之内，不是新研究项；7 月 24 日的 DeepSeek Coder/Rule-Based Rewards 是窗外，保留其原日期，不记成本日已审。
- 系统边界：New #1 `2407.14514` 支持间歇供电 MCU 的通用 DNN NAS/调度，题摘的增量是特定 SRAM/电源切片，未给大模型端侧执行或可用故障合同。New #30 `2407.14572` 的函数放置与 New #249 `2407.15080` 的编译投机分别面向一般 serverless 与非干扰程序变换；不因名称像推理调度或 speculative decoding 入选。New #328 `2407.15264` 给存储 GNN 的子图传输和数据路径，不等语言生成状态或模型训练通信。
- 组装/应用：New #27 `2407.14568` 的 schema mining/linking、生成和 critic 是 SQL 端到端应用，本窗审阅的题摘仅给系统组合/成绩，没有能独立归因的生成或反馈机制；New #360 `2407.15325` Minecraft 技能库、Wiki 适配与任务共同变化，原题摘未隔离通用长程执行能力；New #545 `2407.15734` 带类型检查、迭代纠正和分解/记忆，但摘要的整体成功指标不能区分规划、工具/任务选择与格式约束，本窗不因 StrictJSON 品牌入选。New #100 同样是 SQL，却因为将可获得帮助和向用户提问成本分开受测而入选（不是按领域粗过滤）。
- 受控范围：New #18 `2407.14558` 是足球轨迹领域模型；New #271 `2407.15141` 的化学条件推荐、New #423 `2407.15459` 的电池方案抽取与 Google 的 NeuralGCM 均不在 AI for Science 暂缓边界内继续审阅。Cross #616/#677 是医学成像任务，不按 foundation/VLM 关键词拉进候选。New #216/#321 的综述未见明确机制、修正或反证，不再核作者日期。
- 安全治理与纠错信号：对官方 CyberSecEval 3 与 #48/#233/#300、Replacement #1070/#1131 的安全提示只核原榜或发布身份及是否有另立的防御治理命题，不核攻击数据、触发串、利用路径或代理复现；不把“限范围记录”写成完成技术效力评价。Llama 的系统分类/审核组件属于同一官方发布边界，不证明运行中安全门全部生效。

### Replacement 本次实际增量

原榜 Replacement 先定点核主题信号，基线只读足以判断变化的邻接版，不比每篇全历史。重要修订：`#896 Jetfire v2`（不是 v3）、`#956 LLMC v2`、`#1018 What Matters... v3`、`#1064 KVMerger v2`、`#1092 Q-Sparse v2`、`#1101 Ada-KV v2`。证据及不重复评分在日报。切片反例：

- `#934` [M’élange v4](https://arxiv.org/html/2404.14527v4) 对 [v3](https://arxiv.org/html/2404.14527v3) 的精确正文差为版号、作者并列贡献注，核心模型、实验和结论不变。
- `#1027` [RouteLLM v3](https://arxiv.org/html/2406.18665v3) 对 [v2](https://arxiv.org/html/2406.18665v2) 的 §4 和附录 B 保留 GPT-4/Mixtral 换对实验、原三类评价与 embedding 污染检查；定点差异是文献、比较措辞，不把已有污染检查或新引用当实质新增机制。
- Ada-KV v1 已有 LWM、插针和按头预算；本窗真正新增的是 v2 A.4 的执行开销及 head 长度补证。KVMerger v1 亦已有 Llama2 插针；增 Mistral-GQA 对照不能重归插针为新。
