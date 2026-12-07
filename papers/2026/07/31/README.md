# Daily Research — 2026-07-31

**规范：** V3
**窗口：** 2026-07-30T09:00:00+08:00 ～ 2026-07-31T09:00:00+08:00
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-15T03:20:11+08:00
**窗口说明：** 用户授权只补遗漏，旧33完整行、日期、评分、URL、小时窗及整个旧§4保持；旧完成声明只对应历史范围，不替代本次验收。
**补充窗口：** 2026-07-30 ～ 2026-07-30
**冻结候选日期：** [补查前原档案](../_sources/daily-20260731/baseline-before-supplement-20261115.md)

## 1. 结论

本次新增121唯一家族（120 arXiv＋Gemini Robotics2官方1），并非121项全部宣传获证：114仅报告、2具体已有覆盖、2实际整合、3中心争议暂缓。证据路由为55项5分/66项6分；其中SGFlow重要修订的6只作该唯一family已验审阅依据，表不重复评分，实际120新评分为55项5/65项6。先标准必要审阅，安全/纠错/重要修订/真实owner差额仅深入受影响域，不默认全文/全部证明/版本或附件。旧33家族/原24整合与9覆盖及整个旧证据块保留，当前表总154；旧599/84与旧小时公告范围只属历史统计，不并入新增自然日漏斗。

新增长期差额只有两处：Ch29把replay文本producer与进入时钟加入能力/行为保持验收；Ch49把实际route-block alignment identity可切换有效归约schedule加入数值身份。两处均经同一独立reader完整PRE、真实SAVE/自读与actualPOST，窄位已释放。其余限定模型/任务/评价与成本事实具体留档，不为制造Books差额追加；两个NC指向已有实际论点而非主题相似。能耗估算器、视觉PEFT梯度路径、联合halting/cloud校准的三中心争议不进入正面采用。

211唯一完整arXiv题摘＝166潜P/45N。潜P去33个已有有效同事件、3更早同core、10日期资格未定后为120；不以宽NAV、分类或已下载正文冒逐项审阅。日期组合逐项保原字段；SGFlow只当窗重要修订，不重复旧方法评分。十四来源按主题/实际分页有界处理，三历史来源片与十资格家族隔离；这不是全网无遗漏。普通扫描、筛选、证据、日期动作、Books待写/待POST与held均0。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方RSS](https://openai.com/news/rss.xml)，RAW_openaiRSS完整1387item，July43仅NAV；目标两原文实际核心完整读。price-performance Thu30Jul10Z、avatarin30Jul00Z均BJTJul30，官方body也Jul30。 | 已检查 | GPT5.6价格/优先标签兼容与avatarin案例N，理由C01，same sole R2通过；不是因官方声望或价目本身准入。RSS已读完整到前一月，不把另日期项目重列。 |
| SRC-ANTHROPIC | 原生[listing page2](https://www.anthropic.com/listing/research/default/2)，RAW_anthropic2：JSON24posts，hasNextPage=true；按时间Sep17→Aug10→Jul28/24→Jun03，停止Jun03已越目标，不追page3。 | 已检查 | 目标两侧存在、Jul30无研究事件；只本次模型/Agent/可靠性切片，不宣全机构历年无文。 |
| SRC-GOOGLE-AI | [DeepMind原生page2](https://deepmind.google/blog/page/2/)，RAW_deepmind2：25cards只有月份，不能据此授日界；实际开两个Robotics Jul30原文、紧邻Lyria3.5原文（datePublished Jul29T16Z=BJTJul30）及再下一Genesis40原文（Jul22日期级），至此真正越下界。Google Research [Blog](https://research.google/blog/)实际page1–3，RAW_google_blogroot/2/3；page2Oct07→Sep03，page3Sep01→Aug→Jul30ScienceOne→Jul22，停page3，不追136页。<br>Pubs独立保留片：[官方Pubs](https://research.google/pubs/)，RAW_googlePubs：总11678、首15、2026filter计467，页面只有year，不提供可穷尽Jul30日级历史。补检精确`site:research.google/pubs "July 30, 2026" "model"`、`site:research.google "2026-07-30" transformer`发现ScienceOne，已回原文及原论文。 | 受阻 | Robotics2候选6，Safety受影响域已核；Lyria3.5当窗完整核心为产品能力承诺、无具体新机制/可归因对照而N，不能因可见Jul29误排窗外。Genesis40标题/原日期是AI for Science资金承诺、非主线机制。ScienceOne不是因Science词排除，其CoE/75papers等核心与MayScientistOne v1同，无新Jul30技术事件。精确May27 arxiv联合界见RAW_scientistone_dc/abs/v1，不回灌current。<br>Blog页窗已处理；Pubs独立历史日级切片仍资格/覆盖保留，不拿年份目录/两个搜索空缺授零命中。可重开：官方该日批次或带公开日期的独立具名paper；只恢复受影响项。 |
| SRC-META-AI | [Publications page2](https://ai.meta.com/results/?page=2&content_types%5B0%5D=publication&_fb_noscript=1)与[page3](https://ai.meta.com/results/?page=3&content_types%5B0%5D=publication&_fb_noscript=1)，RAW_meta2noscript/meta3noscript实际noscript cards；page2Oct→Aug04，page3Jul29→Jul17/13/03→Jun→May06，停May06。Blog原生root RAW_metablog visible6项最新Jul27→Jul21→Jul09/07→Jun29→Apr08；page2 RAW_metablog2不冒另24个，只有相同featured/no新增有效cards。 | 已检查 | 目标两侧publication日期可读；下面2017–21推荐块不是历史页排序，不把它们当目标研究。Jul30未见该主线事件；实际检索只此publication/blog窗，不宣Meta全站召回。 |
| SRC-QWEN | [官方article retrieval](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)，RAW_qwen：success/articles40，响应无next/cursor；extra.date实际June23→Jul21Image3.0→Aug03Qwen3.8-Max两侧，不将body updated或mention当事件日。 | 已检查 | Jul30无单独发布条目。Qwen3.8-Max正文确有“As of July30”265commit/127PR/151issues回顾，article extra.date=Aug03T10+08，属于后来发布回顾，不回灌Jul30。Image3.0 extra Jul21/bodyJul16虽不一致但都窗外，无当窗正面采用。 |
| SRC-DEEPSEEK | [官方updates](https://api-docs.deepseek.com/updates/)，RAW_deepseek实际dated Nov13/Oct17/Sep10/Aug21→Jul31→Apr24，停Apr24越窗。 | 已检查 | 没有Jul30研究发布项；未扩每周软件普通更新，不以API站替代未公开论文机制。 |
| SRC-MOONSHOT | [官方Kimi Blog](https://www.kimi.ai/blog/)，RAW_kimi实际20Research cards，Oct24 K3.1Pro→Jul16 K3/PerceptionBench→Apr20 K2.6→2025/Mooncake2024；无nextcontrol，止Jul16跨下界。 | 已检查 | 未见Jul30研究事件；没有无差别GitHub仓库release扫描。 |
| SRC-TENCENT-HUNYUAN | **未重新打开受限入口。** 继承Jul05 [REVIEW_20261106.md R3](../_sources/daily-20260705/REVIEW_20261106.md)的CUA Stop：仅最后确认Safari错误Google搜索；粘贴Research后无最终URL确认。 | 受阻 | Jul30 Hunyuan Research“全部”目录历史片平台受限，未授覆盖；不重试会话/URL、不换browser/reader/API绕过，不泛禁机构。独立具名公开artifact只支持自身，不填目录缺片。恢复需平台限制解除且合法连续入口/会话确认。 |
| SRC-ZAI | [官方Research](https://www.zhipuai.cn/zh/research)，RAW_zai实际15cards，Aug26/14→Jun16→May20→Dec2025；More向更旧，停Jun16已越目标。 | 已检查 | 无Jul30主线paper，未拿旧release list代替首查目录。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) RAW_seed：Aug05→Jul31→Jul20→Jul07，止Jul20；[Papers](https://seed.bytedance.com/en/public_papers) RAW_seedpapers实际第1/13页20/247项，Aug06→Jul23→Jul06/01→May26，止Jul23。 | 已检查 | 两入口目标两侧与实际停止已读；不声称全247逐项审，不纳科学应用。 |
| SRC-BAIDU-ERNIE | [实际Research](https://ernie.baidu.com/research/) RAW_ernie18cards：Nov11/09/05→May09/Apr30→2025；旧blog入口转到此原生目录，停May09。 | 已检查 | 未见Jul30主线事件；不把redirect本身视不适用/研究完成证据，依据实际datedcards。 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/) RAW_mimo：Paper8项，Jun29MOPD→Mar13以下；Blog15＋More。头两技术blog核心日期实读RAW_mimo_repeat Sep27、RAW_mimo_v26article Sep22；RAW_mimo_code Jun10，下越目标，剩余材料领域应用不扩。 | 已检查 | Paper/Blog目标两侧已核。Tool repetition正文Sep25API上线不回移Sep27说明日期；15项不是未展开即宣全量无事件。 |
| SRC-MINIMAX | [英文Blog](https://www.minimax.io/blog) RAW_minimax15cards Nov11→Oct22/19→Aug13→Jul31→Jun09/01→May27→2025，止Jun09。 | 受阻 | 主线Blog未见Jul30。另[Agent TechBlog](https://agent.minimax.io/docs/techblog) RAW_minimaxagent重定向code.minimax.io/docs/techblog，实际11posts只有Sep19→Nov05，不能恢复Jul30历史，独立保留该旧目录片；不是全MiniMax不适用。重开需带公开日期的旧export/archive或具名artifact。 |
| SRC-ARXIV | 四主题API实际查询/单页total=models165/agents133/multimodal74/systems81，start0/max500各全页，去重346仅NAV；提交窗[Jul28T18,Jul29T18]只发现条件。A11官方月分类list实际页数/返回总数见SUPPLEMENT；按主题相关标题补检39 exactv1，未把11489或DC窗交424变队列。 | 已检查 | 211唯一完整v1题摘/166潜P45N，日期/版本与DUP等分流已闭；三更早同core与十资格隔离见§5，不把本窗组合日期等同全球首公开。current cue只触发具名定点域，不回灌current摘要。 |

原件与逐入口停止见[实际来源记录](../_sources/daily-20260731/SOURCES_20261115.md)。表外/按需恢复：[官方DataCite DOI](https://api.datacite.org/dois)、[OpenReview](https://openreview.net/)、[ICLR正式出版](https://proceedings.iclr.cc/)、作者具名GitHub/release/Pages及TScIT45出版正文，仅恢复具体身份/日期/受影响版本，不开展全站扫描。OpenReview三具名早稿verification/403不解challenge或绕行；独立出版社/artifact只支持自身。arXiv四主题346及分类11489/与DC窗交424都仅NAV，不作候选/逐项closure分母；完整筛选与分层N复核范围见[SUPPLEMENT](../_sources/daily-20260731/SUPPLEMENT_20261115.md)，日期原字段/联合推断见[DATE](../_sources/daily-20260731/DATE_ENVELOPES_20261115.md)。

## 3. 候选与判断

前33完整行按授权冻结在原小时窗，不重列其重复事件或搬日期。随后新增121仅按Jul30北京时间自然日；公开日为直接原发布或可复查联合约束，不把submitted/registered单字段改名为实际发布时间。日期资格不明者在§5，不先列确定候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Multi-Head Attention Residuals](https://arxiv.org/html/2607.27230v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将单一 residual stream 扩展为跨深度可学习路由，显式交换表达力、跨层状态和执行成本；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-TRANSFORMER-LAYER，[Ch17](../../../../books/part-02-model/17-transformer-layer.md) |
| [KernelGenBench](https://arxiv.org/html/2607.27231v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 把 kernel 生成评价从单源单卡成功率扩为多算子、多芯片、成本与移植失败合同；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Asymmetric Collapse in Model Merging](https://arxiv.org/html/2607.27240v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 受控展示安全 task-vector 尺度不平衡会让合并结果从识别坍缩为泛化拒答；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Do Context Files Help Coding Agents?](https://arxiv.org/html/2607.27250v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用跨两个 agent 的真实仓库消融限制“更多持久 context 必然更好”的主张；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-CONTEXT，[Ch75](../../../../books/part-07-agent/75-context.md) |
| [FAVA](https://arxiv.org/html/2607.27267v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将静态 tool permission 演进为携带证据、随 runtime state 变化的授权图；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Beyond KV Reconstruction](https://arxiv.org/html/2607.27269v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 证明 standalone generation 的 MLA 重构误差可能在 speculative acceptance 上被放大，draft 必须按目标函数验证；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-SPECULATIVE-DECODING，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [LayerRAG-Bench](https://arxiv.org/html/2607.27353v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 把 RAG 可靠性拆为 evidence、tool contract、authorization 与 session state，避免总分掩盖层级故障；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Explorative Modeling](https://arxiv.org/html/2607.27372v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 把多模态分布的多解压力从生成过程移到训练匹配过程，形成与 AR/diffusion 不同的分支；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Subtract, Transport, or Replay?](https://arxiv.org/html/2607.27539v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将语言模型记忆删除拆成参数减法、表示运输和训练重放，并要求可审计删除证据；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：AGENT-MEMORY / PLATFORM-SECURITY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [GyRot](https://arxiv.org/html/2607.27694v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 揭示全局 rotation 与局部 group scale 的错位，要求量化算法与硬件数据通路共同设计；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [ChronoMem](https://arxiv.org/html/2607.27773v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 forward-only agent memory 改为版本化、可检查、可语义回滚的状态历史；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [RedFlow](https://arxiv.org/html/2607.27782v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 VLA flow-matching 的失败信号重定向为 action-level correction，而非仅重采样视觉轨迹；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [MemTxn](https://arxiv.org/html/2607.27834v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 为 source-supported memory update 建立提交边界与完整状态恢复，避免部分写入污染长期记忆；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [The Geometry of Flow-Matching Uncertainty](https://arxiv.org/html/2607.27933v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 提出 VLA flow geometry 的局部不确定性 sensor，并把它限定为 failure detection 而非事实保证；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Safeguards Based on Copyable Context Cannot Provide Reliable Safety](https://arxiv.org/html/2607.27951v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 说明可复制进 prompt/context 的安全规则不能成为不可绕过 authority，必须下沉到外部 enforcement；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MARS-RA](https://arxiv.org/html/2607.27967v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用多模态比较与 rank aggregation 分配 embodied multi-agent credit，暴露 judge correlation 与归因边界；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [SemPIC](https://arxiv.org/html/2607.28069v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 cache identity 从固定绝对位置提升为可学习的语义位置不变表示，并保留边界 conditioning 失配；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-VLLM，[Ch50](../../../../books/part-05-inference-system/50-vllm.md) |
| [SmartGen](https://arxiv.org/html/2607.28150v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 在生成负载中选择性迁移 KV，将 PD 解耦的收益与 transfer volume、reuse 和 fallback 绑定；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-PD-DISAGGREGATION，[Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [Correcting What You Cannot See](https://arxiv.org/html/2607.28336v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将多模态 on-policy distillation 的失败拆为 perception 与 reasoning，使用 disagreement 约束 credit；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md) |
| [How Benchmarks Mis-Score Computer-Use Agents](https://arxiv.org/html/2607.28367v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 把 CUA 评分链拆为 task、trajectory observation、oracle 与 reporting，修正单一成功率的权威边界；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [QQWorld](https://arxiv.org/html/2607.28415v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用 quantile matching 修复 latent world-model tail gradient 消失，并显式付出跨 batch 估计成本；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [WIDE](https://arxiv.org/html/2607.28418v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将静态结构剪枝演进为 token-level 动态宽度选择，并要求 kernel 真正消费 routing decision；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [Stage-Replay Divergence Follows the KV Cache](https://arxiv.org/html/2607.28495v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用双向 cache transplant 表明相同 token prefix 不代表相同执行状态，重放 identity 必须包含 KV 与 precision；3 + 3 + 3 = 9 | 深入完成 | 整合：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Sample More, Reflect Less](https://arxiv.org/html/2607.28576v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 在等 token 预算下比较 self-refine、Reflexion 与独立采样，限制“增加反思轮次必然更好”的主张；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-REFLECTION，[Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [OSReward](https://arxiv.org/html/2607.28609v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 CUA reward-model 评价绑定完整 trajectory、跨平台状态与分层 failure taxonomy；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [PhiZero](https://arxiv.org/html/2607.28624v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用离散 physical language 显式表示 world-state transition，区分视频生成与可操作动态；2 + 2 + 2 = 6 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [BMOA](https://arxiv.org/html/2607.27270v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 compiler 数值偏差从单一 pass/fail 拆为 baseline、mechanism 与 outcome 三层可审计归因；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Back from the Future](https://arxiv.org/html/2607.27600v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 用基于现有 KV 的 counter-causal pass 估计 token 冗余，显式引入 refresh work 与近似误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [ClawTrack](https://arxiv.org/html/2607.28037v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 把 Agent outcome 与 process evidence 分开，避免 lucky success 掩盖轨迹缺陷；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM / PLATFORM-TRACE，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Queue-Theoretic Admission Control for Multi-Tenant GPU Clusters](https://arxiv.org/html/2607.28223v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 pending workload 分成可报价与不可行集合，并把等待界与多资源 packing、稳定性假设绑定；2 + 2 + 2 = 6 | 深入完成 | 整合：PLATFORM-GPU-SCHEDULER，[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) |
| [One Human, N Agents](https://arxiv.org/html/2607.28317v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 证明相关且失准的 self-confidence 可能使有限人工审计劣于随机抽查，改变 fleet oversight 策略；2 + 2 + 2 = 6 | 深入完成 | 整合：AGENT-MULTI-AGENT，[Ch82](../../../../books/part-07-agent/82-multi-agent.md) |
| [Why Are GUI Agents Correct but Late?](https://arxiv.org/html/2607.28399v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 将 Decode 从平均延迟问题提升为 transient action 的 decision-time critical path，并以预编译 policy tree 移出在线生成；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-DECODE，[Ch44](../../../../books/part-05-inference-system/44-decode.md) |
| [Rethinking Inference-Time Scaling in Local Computer-Use Agents](https://arxiv.org/html/2607.28573v1) | 2026-07-31T08:00:00+08:00 ～ 2026-07-31T09:00:00+08:00 | 区分 context、horizon、decomposition 与 parallel sampling 的成本和 failure migration，限制“更多 test-time compute 必然更好”；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-PLATFORM，[Ch84](../../../../books/part-07-agent/84-agent-platform.md) |
| [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) | 2026-07-30 | 同checkpoint跨embodiment与分层安全评价；card不授物理安全证书；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：MULTIMODAL-EMBODIED-VLA，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)独立controller/safety验收 |
| [Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation](https://arxiv.org/html/2607.26148v1) | 2026-07-30 | minimal-RGB/action反转forced waypoint的强弱模型收益；接口与预算需条件化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Shared SFT Lessons Across Alignment, Model Organisms, and Toy Models](https://arxiv.org/html/2607.26173v1) | 2026-07-30 | replay文本producer与进入时钟影响能力/行为保持，后续良性SFT仍可擦对齐；2 + 2 + 2 = 6 | 深入完成 | 整合：TRAIN-SFT，[Ch29](../../../../books/part-04-training-system/29-sft.md#catastrophic-forgetting-与能力回退)producer/时钟段，R11 actualPOST |
| [Dynamic Parameterization Is Not Dynamic Inference](https://arxiv.org/html/2607.26192v1) | 2026-07-30 | 冻结coefficients再重分配隔离feedback；动态参数≠conditional execution的具名反证，受影响域深入；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：MODEL-TRANSFORMER-LAYER，[Ch17](../../../../books/part-02-model/17-transformer-layer.md)Parameter/Execution Depth分责 |
| [Steering Instruction Hierarchies at Inference Time](https://arxiv.org/html/2607.26228v1) | 2026-07-30 | prefill cached-V干预的层级遵从/能力代价，非外部权限实施；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [DuplexGen: Adaptive Synthesis of Human-AI Turn-Taking Dialogues](https://arxiv.org/pdf/2607.26178v1) | 2026-07-30 | 小量slot级偏好校准改变scenario-specific turn-taking合成，挑战仅规模/提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction](https://arxiv.org/html/2607.26385v1) | 2026-07-30 | 逐agent边缘正常不排共同依赖；独立共享draw与有限LLM审计反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [LumaGuide: Distribution Shaping for Training-Free HDR Generation in Diffusion Models](https://arxiv.org/html/2607.26237v1) | 2026-07-30 | 冻结prior的HDR分布guidance与质量/饱和代价，不是首创energy guidance；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [StealthBench: Measuring Operational Stealth in Autonomous Offensive-Security Agents](https://arxiv.org/html/2607.26314v1) | 2026-07-30 | 真实incident构建任务分safe-success/reckless-solve；judge一致性不等外部真值；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Route-Block Membership Selects Packed-AWQ Arithmetic: A Controlled Single-Fixture Mechanism Study](https://arxiv.org/html/2607.26316v1) | 2026-07-30 | route-block边界选packed AWQ arithmetic trajectory，固定fixture causal intervention；数值具名反证深入；2 + 2 + 2 = 6 | 深入完成 | 整合：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)reduction-order后单段，R16 actualPOST |
| [Seeing or Knowing? Visual Context Sensitivity in Multimodal Large Language Models](https://arxiv.org/html/2607.26326v1) | 2026-07-30 | reconstruction+context sensitivity分离perception保留与post-perceptual利用瓶颈；patching定位；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Mental World Modeling](https://arxiv.org/html/2607.27201v1) | 2026-07-30 | coupledphysicalmentalstate/targetpartialobservation transition显式化，storydataset限定；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Learning Implicit Causal World Models from Multi-Agent Demonstrations](https://arxiv.org/html/2607.26336v1) | 2026-07-30 | 有限环境coverage/intervention对照；隔离未闭混合分布与计数理论保证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [When Synthetic Users Fail: A Cross-Domain Benchmark of LLM-Simulated Human Survey Responses](https://arxiv.org/html/2607.26348v1) | 2026-07-30 | 两独立survey域/heldout人类baseline反证synthetic users可替代样本；仅限披露protocol；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Dissecting Sensitivity to Training Language in Self-Supervised Speech Learning Using Neural Audio Codec Tokens](https://arxiv.org/html/2607.26350v1) | 2026-07-30 | 固定一端改变codec/SSL训练语言，分离language sensitivity决定复用层；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [ClockRoPE: Random Fourier Rotations for Temporal Routine Modeling](https://arxiv.org/html/2607.26369v1) | 2026-07-30 | positive-definite modulation的Fourier rotation表达，RoPE衰减不是唯一频率目标；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [(Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding](https://arxiv.org/html/2607.26375v1) | 2026-07-30 | 54学生受控agent编辑/chat比较：任务完成不保证脱离agent后的理解；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Misalignment Has a Personality: A Big Five Account of Emergent Misalignment](https://arxiv.org/html/2607.26389v1) | 2026-07-30 | graded trait measurement profile与词汇替代解释，非人格因果识别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Voice Memory for Agentic Speech Recognition](https://arxiv.org/html/2607.26410v1) | 2026-07-30 | frozen nbest corrector的外部Markdown规则经离线selection-gated更新，overcorrect/headroom反侧；核心读后纠正非异步声学/streamtime状态机制，准入不变；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [SCOUT: Per-Context Reset Curricula for Sparse-Reward Reinforcement Learning](https://arxiv.org/html/2607.26417v1) | 2026-07-30 | per-context reset pacing的构造冲突及最差组证据，非单一全局curriculum；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [PSG: Pair-Space Generation for Efficient Generative Reranking](https://arxiv.org/html/2607.26427v1) | 2026-07-30 | per-request pair词表的序长/投影取舍，数学双射不保证有限网络同分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CG-World: A Large-Scale World-State Dataset and Protocol for World Models](https://arxiv.org/html/2607.26452v1) | 2026-07-30 | CG pipeline states与intervention branch lineage显式分层，counterfactual supervision条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [DHRCL:Training Code LLMs with Dense Hierarchical Rewards and Curriculum Learning](https://arxiv.org/html/2607.26457v1) | 2026-07-30 | 层级奖励与stage/token credit的局部组件对照，AST不等语义正确性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [RLMM-Flow: A Flow-based Mobile Manipulation Framework with Latent-Space Reinforcement Learning](https://arxiv.org/html/2607.26460v1) | 2026-07-30 | 冻结flow prior+latent actor/critic warmup及coarse-to-fine steering，减少RL漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CMT-RAG: Complementary Memory Traces for Multi-turn Multi-hop RAG](https://arxiv.org/html/2607.26470v1) | 2026-07-30 | runtime recurrent state与检索子问题依赖图配合；reader分别DPO的有限取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Which RAG Paradigm Wins at Scale? A Scaling Study of Retrieval-Augmented Generation Paradigms](https://arxiv.org/html/2607.26497v1) | 2026-07-30 | 固定问答/bedrock nested corpus扩展及retrieval swap，raw-file agency退化归因；反证域深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [From Interface to Inference: Eliciting Any-Order Inference from Any-Order Models](https://arxiv.org/html/2607.26504v1) | 2026-07-30 | masked interface不保any-order inference，position uncertainty→insertion或segment latent分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Explicit Kinematic Guidance from Analytic Concepts for Vision-Language-Action Models](https://arxiv.org/html/2607.26513v1) | 2026-07-30 | analytic concept programmatic kinematics/dense reward与online参数跟踪的VLA结构监督分支；实际dual-arm非humanoid；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [EgoSafe: A First-Person Mobile-Captured Benchmark for Visual Safety Understanding](https://arxiv.org/html/2607.26518v1) | 2026-07-30 | 描述正确与联合安全rubric分责；250场景变体非3000独立事故；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [The Art of Not Forgetting A Local Learning Architecture for Continual Learning](https://arxiv.org/html/2607.26523v1) | 2026-07-30 | local sparse memory continual byteLM降低forgetting但accuracy gap/vision null/组合失败，真实tradeoff；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CineWeaver: Training-Free Reference-Controllable Multi-Shot Long Video Generation for Cinematic Storytelling](https://arxiv.org/html/2607.26529v1) | 2026-07-30 | 多shot conditioning/attention/解码路由的局部配方，非逐token FFN跨shot新因果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [AgentGFM: A Graph Foundation Model with Node-Agent Information-Flow Control](https://arxiv.org/html/2607.26533v1) | 2026-07-30 | shared node policy source/channel/halting自适应propagation替代fixed GFM结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [TPCD: Tone-Pressure Contrastive Decoding and the Label-Free Gating Bottleneck in Vision-Language Models](https://arxiv.org/html/2607.26536v1) | 2026-07-30 | pressure logits负分支ASR/positive collapse与posthoc gate，label-free grounding安全瓶颈深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Prosody-driven Jailbreaks in Audio LLMs: A Controlled Study and Mechanistic Analysis](https://arxiv.org/html/2607.26541v1) | 2026-07-30 | 同panel语音/neutral对照暴露韵律安全差异，预算与voice混杂保留；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Representation Trajectories Matters: Complementary Evidence for OOD Detection and Image Classification](https://arxiv.org/html/2607.26565v1) | 2026-07-30 | depth transition identity保留final-state丢掉的OOD信号，architecture/shift条件化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [ServerlessT2I: Efficient Text-to-Image Workflow Serving on a Serverless Platform](https://arxiv.org/html/2607.26566v1) | 2026-07-30 | model-granular serverless T2I分解+slack GPU memory dataplane/fair scheduling；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [From Tokens to Watt-hours: Analytical Energy Estimation for LLM Inference on Modern GPUs](https://arxiv.org/html/2607.26571v1) | 2026-07-30 | 具体能耗估算器待核；流量方程与独立计量不足，中心暂缓；2 + 1 + 2 = 5 | 争议 | 暂缓：中心依赖未闭；具体争议/重开条件见§4–5 |
| [Recover, Decode, Reguard: Guard-Agnostic Defense Amplification againstEncoded VLM Jailbreaks](https://arxiv.org/html/2607.26574v1) | 2026-07-30 | best-of-suite暴露guard decode-gap与recovery安全/误拒tradeoff，安全反证域深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Flow Map Learning via Nongradient Vector Flow](https://arxiv.org/html/2607.26398v1) | 2026-07-30 | SGFlow重要修订：新增Gaussian反例/PDE端点修正及实质评价变化；不重复旧机制评分；重要修订，不重复评分；同family受影响域深入完成 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [ContactFlow: A video action conditioning that transfers across embodiments](https://arxiv.org/html/2607.26579v1) | 2026-07-30 | 7通道contact-flow控制的局部world rollout；真机为先预测后open-loop执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Level, Sharpness, and Corpus: Why Zero-Shot OOD Detector Rankings Do Not Transfer](https://arxiv.org/html/2607.26582v1) | 2026-07-30 | OOD rank反转/level-vsharpness不可恢复+CEG channel controls，实际评价反证域深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [One Run Is Not an Idea: The Implementation Lottery in Automated Research](https://arxiv.org/html/2607.26587v1) | 2026-07-30 | 冻结idea卡/跨fresh implementation vs rerun分解，idea branching证据不可用单artifact代替；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Decoupled Visual Processing: Efficient Multimodal Adaptation via Modality-Specific Transformer Substitution](https://arxiv.org/html/2607.26596v1) | 2026-07-30 | 视觉block PEFT中心计算图缺少text-loss梯度路径，架构有效性暂缓；2 + 1 + 2 = 5 | 争议 | 暂缓：中心依赖未闭；具体争议/重开条件见§4–5 |
| [Living-Harness Is an Interactive-Agent Evolver](https://arxiv.org/html/2607.26598v1) | 2026-07-30 | trajectory evidence更新procedural memory+stategraph，冻结tools/base context隔离harness演进；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [WikiLoop: Jointly Learning to Build and Navigate Agent-Native Wikis with Downstream Feedback](https://arxiv.org/html/2607.26604v1) | 2026-07-30 | 冻结consumer下isolated edit credit与guard-set均值评价，非持久安全commit；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Understanding Knowledge Transfer Mechanism in Heterogeneous MLLM Fusion: A Simple Linear Approach](https://arxiv.org/html/2607.26608v1) | 2026-07-30 | 跨scale selective参数注入的有限经验迁移，非方向唯一因果证明；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Fewer Clarifications, Better Code: Benchmarking Cross-Session Personalized Ambiguity Adaptation in Coding Assistants](https://arxiv.org/html/2607.26611v1) | 2026-07-30 | 合成用户history上下文的歧义/澄清测量，非真实persistent memory优劣；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [FedWeave: Rethinking the Unit of Specialization in Heterogeneous Federated MoE-LoRA](https://arxiv.org/html/2607.26618v1) | 2026-07-30 | expert纯度vsrouter对比的非对称prototype aggregation，LM MoE-LoRA任务干扰；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Filesystem-Based Memory for LLM Agents: Organization, Evolution, and Sustainability](https://arxiv.org/html/2607.26637v1) | 2026-07-30 | layout/consumer/记忆增长分责，search成本不代理answer质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Rethinking Self-Evolution: A Constrained Exploration-Exploitation Process for Mitigating Skill Overfitting](https://arxiv.org/html/2607.26643v1) | 2026-07-30 | 诊断/候选筛选/validation guard接纳的局部配方与选择偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Genie Sim PanoWorld: An Infinite Indoor 3D World Generation Pipeline via Panoramic Scene Modeling and Simulation](https://arxiv.org/html/2607.26646v1) | 2026-07-30 | trajectory-controlled panoramic video桥生成/重建与4step shortcut，simulation asset条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Anchoring and Steering Diffusion: Enhancing the Faithfulness of Text-to-Image Generation at Inference Time](https://arxiv.org/html/2607.26647v1) | 2026-07-30 | noise anchoring与mid-generation视觉修正配方，非严格分布不变/低费保证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [The Sparsity Ceiling: Where Spiking Networks Can and Cannot Trade Activity for Energy](https://arxiv.org/html/2607.26648v1) | 2026-07-30 | 同shape neuron-swap的经验活动取舍；精确稀疏law与KV能耗未获证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Graph Is the Verifier: Agentic Reinforcement Learning for Interprocedural Vulnerability Detection](https://arxiv.org/html/2607.26656v1) | 2026-07-30 | CPG既inference evidence又persistentID reward verifier，warmstart tool-use支持边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution](https://arxiv.org/html/2607.26661v1) | 2026-07-30 | lowcorpus NPU知识注入定位feasibility而非speed，stage-adaptive evolution对照；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Visko Orbis 1.0: A Live Model for Real-Time Interactive Long Video Generation](https://arxiv.org/html/2607.26694v1) | 2026-07-30 | 有界multiscale state/chunk接口与streaming生成，未披净部署预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [TPD: Temporal Prior Decoupling for Text-to-Video Diffusion Models](https://arxiv.org/html/2607.26706v1) | 2026-07-30 | early-only temporalcounterfactual与lateframe lower-bound恢复suppressed guidance；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [DREvo: Distilling Recalibrated Historical Experience for Harness Self-Evolution](https://arxiv.org/html/2607.26722v1) | 2026-07-30 | harness state-dependent历史evidence再校准与function-level anchor/roleintent search；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Dual Inversion for Text-to-Image Diffusion Models: From Both Prompt and Noise Perspectives](https://arxiv.org/html/2607.26735v1) | 2026-07-30 | prompt-only inverse不保结构，joint noise/prompt inversion及编辑优化条件；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/html/2607.26754v1) | 2026-07-30 | 短SF3 rollout中显式state/visual双分支监督，不授mechanics保证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Metis: Memory Foundation Model](https://arxiv.org/html/2607.26760v1) | 2026-07-30 | 固定native memory state与训练/写入接口；gold evidence协议非开放长期stream；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Relation Geometry in Semantic Space of Language Models](https://arxiv.org/html/2607.26762v1) | 2026-07-30 | 有限跨model relation probe；按表纠正文相反的lexical/context结论；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [See2Think: Do Multimodal Models Really Use Intermediate Visual States?](https://arxiv.org/html/2607.26769v1) | 2026-07-30 | visual action/rendered state/uptake分离与corruptedfeedback干预，finalanswer不诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Journey Operators for Structured Multi-Axis Composition](https://arxiv.org/html/2607.26775v1) | 2026-07-30 | 固定generator下path-independence与commute条件分类，非必要最优架构；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [SkillRise: Agentic Reinforcement Learning for Cross-Task Skill Evolution](https://arxiv.org/html/2607.26784v1) | 2026-07-30 | cross-task skill curation由discounted downstreamcredit训练，区别重试采样收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [SecRespond: Benchmarking AI Agents for Real-World Post-Compromise Incident Response](https://arxiv.org/html/2607.26791v1) | 2026-07-30 | alert/silent intrusion与检测/计划完整性分验；计划不是真实修复；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Route by Kinematics, Act by Observation: Kinematics-Supervised Expert Routing in MoE-Augmented VLA](https://arxiv.org/html/2607.26807v1) | 2026-07-30 | 训练action-privileged簇监督router、推理只observation的局部对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [A First Look at Coding Agents' Compliance with AI Contribution Rules in Open-Source Communities](https://arxiv.org/html/2607.26819v1) | 2026-07-30 | repo规则检索/ban/escalation与任务完成分离，具名安全授权域深入；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Forecasting Trajectory-Level Safety Risks in Black-Box Multi-Turn Interactions](https://arxiv.org/html/2607.26820v1) | 2026-07-30 | 响应后prefix预测后续有限turn风险；leadtime/FAR与测量分母分责；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Budget-Aware LLM Discovery via Cost-Calibrated Frontier Utility](https://arxiv.org/html/2607.26828v1) | 2026-07-30 | realizedcost/remainingbudget进入frontier credit而非外部stop，理论counterexample；只algorithmic非Science应用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Thinking Under Uncertainty: Evidence Use and Information-Seeking in Language Models](https://arxiv.org/html/2607.26845v1) | 2026-07-30 | first-choice既有证据利用不等主动采新证据，非已识别Thompson机制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [ToxScreen: Detecting Whether an LLM Has Been Poisoned](https://arxiv.org/html/2607.26849v1) | 2026-07-30 | 已植入trigger集合中的白箱曲率/恢复诊断，不授未知模型通用判毒；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Amortized Moment Matching for Visual Generation](https://arxiv.org/html/2607.26860v1) | 2026-07-30 | Gaussian条件affine denoiser的moment信号与matrix-free近似，不授全分布一致；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Think Short, Defer Smart, Act, and Repeat: Calibrated Reasoning and Uncertainty-Aware Deferral for Edge LLM Agents](https://arxiv.org/html/2607.26865v1) | 2026-07-30 | 联合halting/cloud策略校准中心待核：p值尾向、joint rollout与计数单位未闭；2 + 2 + 2 = 6 | 争议 | 暂缓：中心依赖未闭；具体争议/重开条件见§4–5 |
| [SERPO: Self-Evolving Rubric Policy Optimization for Open-Ended Test-Time Reinforcement Learning](https://arxiv.org/html/2607.26873v1) | 2026-07-30 | openended TTRL archives/rubrics/policy共演化及verdictlikelihood reward，selfjudge边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Prior Directions: Why GUI Grounding Gets Locked in the Past](https://arxiv.org/html/2607.26913v1) | 2026-07-30 | prior-direction可解码/可编辑与唯一有效性分离；v1已有permuted反侧；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Temporally Centered SIGReg Improves Multi-Task LeWorldModel Learning: From Analysis to Method](https://arxiv.org/html/2607.26924v1) | 2026-07-30 | SIGReg marginalGaussian aliasmultitask→temporalresidual正则保clusterseparation，反证域深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Same Evidence, Different Target: Decoding How Diagnostic Evidence Bears on Causal Questions from Language-Model States](https://arxiv.org/html/2607.26929v1) | 2026-07-30 | 同evidence换问题目标成对readout，线性可解码不等自然生成使用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Progressive Multimodal Alignment for Continual Instruction Tuning](https://arxiv.org/html/2607.26947v1) | 2026-07-30 | projectorforgetting独立于LLMbackbone，distribution-triggeredexperts及anchor/router；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [TREK: A Travel Reasoning and Evaluation Kit for LLM Agents in Complex Trip Planning](https://arxiv.org/html/2607.26977v1) | 2026-07-30 | jointconstraints/不可行typedcause确定性oracle可执行性评估，syntheticknowledge边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [OptimismBench: Forecasting Bias and the Alignment Effect in Language Model Judgment](https://arxiv.org/html/2607.26981v1) | 2026-07-30 | 互补概率一致性诊断；signed Skew不识别optimism方向或真实基率校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [SymmGrid: Super-Scaling On-Robot Learning with Parallelized Symmetries and Egocentric-Exocentric Visual Perception](https://arxiv.org/html/2607.26985v1) | 2026-07-30 | reward/dynamics不变假设下symmetry replay取舍，非任意机器人安全增强；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [RL$^2$-VLA: Adaptive RL Latent Compositional Steering with Test-Time Scaling for Vision-Language-Action Models](https://arxiv.org/html/2607.26991v1) | 2026-07-30 | VLA latent velocity残差与failure-triggered干预；重用校准不授部署安全证书；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [AgentSnare: Learning to Delay, Divert, and Defuse Autonomous Penetration Agents](https://arxiv.org/html/2607.26998v1) | 2026-07-30 | trajectoryadaptive decoy artifacts验证/一致状态延展，security受影响域深入；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [On the robustness of noisy solutions in non-convex neural networks](https://arxiv.org/html/2607.27000v1) | 2026-07-30 | binaryperceptron finitetemperature freezing/OGP与finiteerrorgeneralization边界；非普遍LLM定律；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [HoF-Bench: Rediscovering Real AI-Discovered CVEs Without Frontier Models](https://arxiv.org/html/2607.27030v1) | 2026-07-30 | known-CVE正例检测与人工triage费用分责，不估真实FP或语言因果；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Mitigating Compounding Error via Video Representation Regularization](https://arxiv.org/html/2607.27036v1) | 2026-07-30 | 有限video rank诊断/regularizer，数据量与steps未分离不授更多数据无效定理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CoCaRS: Correlation Calibration-Based Redundancy Suppression for Heterogeneous Knowledge Distillation](https://arxiv.org/html/2607.27054v1) | 2026-07-30 | heteroKD统一decorrelation破structure→confusionevidence/strength/adaptivecoeff对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Setoka: A Benchmark for Hierarchical User Understanding in Personalized Agents over Heterogeneous Data](https://arxiv.org/html/2607.27056v1) | 2026-07-30 | heterogeneousmemory语义/episodic/pattern/trait分层，而非事实retrieval当userunderstanding；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/html/2607.27069v1) | 2026-07-30 | 视觉额外support与relationspecificresponse两estimand分责，正确不保imagecredit；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Equilibrium Training of Energy-Based Models with Parallel Trajectory Tempering](https://arxiv.org/html/2607.27077v1) | 2026-07-30 | optimization checkpoint tempering与经验mixing诊断，不授全mode平衡证书；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [On-Policy Distillation for LLM Safety: A Routing Approach to Template-Robust Realignment](https://arxiv.org/html/2607.27081v1) | 2026-07-30 | 安全/task teacher来源路由与格式约束修复，Alg1不证on-policy覆盖；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Sky sphere representation in language models](https://arxiv.org/html/2607.27092v1) | 2026-07-30 | LM residual曲面skyfeature经LOO/flatleak对照，只representationprobe非astronomy应用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [FreqForcing: Autoregressive Long Video Generation via Spectral Self-Anchoring](https://arxiv.org/html/2607.27110v1) | 2026-07-30 | longvideo低频energy drift→anchorlow/localhigh融合，无训练自anchoring边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [KAMR: Grounding Generation via Knowledge-Aligned Multi-hop Retrieval](https://arxiv.org/html/2607.27136v1) | 2026-07-30 | anchortripletglobal/弱对齐connectedlocal检索分工与pair/element contrastivesupervision；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [DLAM: Distributional Latent Actions with Temporal Constraints](https://arxiv.org/html/2607.27138v1) | 2026-07-30 | latent action mean一致性辅助监督；variance未用于部署或校准不确定性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [MindForge: Teaching Small Language Models Whole-Life-Cycle Software Engineering via Source-Free Program Synthesis](https://arxiv.org/html/2607.27146v1) | 2026-07-30 | compiledreference/docs sourcefreeprogram环境，teacher轨迹SFT跨lifecycle transfer；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [OmegaUse-OfficeVal: Benchmarking LLM Agents on Long-Horizon Office-Suite Tasks with Economic Grounding](https://arxiv.org/html/2607.27155v1) | 2026-07-30 | office deliverablequality与humanlabor/valueweighted经济信号分离，coderubricverifier；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [SpecFirst: Behavioral Specification Elicitation as a First-Class Step in Agent-Based Program Synthesis from Scratch](https://arxiv.org/html/2607.27167v1) | 2026-07-30 | binaryprobed spec先固定再synthesis，200instances/modelcontrolled解释设计取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [DenseOn with the LateOn: Fully Open Dense and Late-Interaction Models for Multilingual, Long-Context, and Code Search](https://arxiv.org/html/2607.27178v1) | 2026-07-30 | 开放dense/late-interaction数据配方，预算/temperature不同非纯架构因果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [HumanCLAW: Can Vision-Language Models Act Through a Body?](https://arxiv.org/html/2607.27180v1) | 2026-07-30 | atomicintent→身体execution解耦隔离motorfault，测embodiedselfstate而非recognition；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Can AI agents conduct open-ended AI research? Early evidence from two case studies](https://arxiv.org/html/2607.27191v1) | 2026-07-30 | unpublishedAIresearch shadoweval由原作者评，engineering完不等research问题推进；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Do Code Language Models Use Tests? A Behavioral and Representational Study of Test-Driven Code Generation](https://arxiv.org/html/2607.26244v1) | 2026-07-30 | semantic guidance/context perturbation控制分开，representation存在不等有效消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Denoising growth complexity: Data geometry and certified schedules for diffusion sampling](https://arxiv.org/html/2607.26285v1) | 2026-07-30 | δ>0 heatflow下MMSE增长与schedule/KL分账，须外部moment/score误差量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [MoMo: Dial Motion Mode in Robot Manipulation with Spatiotemporal Action Tokenization](https://arxiv.org/html/2607.26315v1) | 2026-07-30 | MoMo时空action tokenizer/continuous motion mode跨任务组合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Impossible to hide secret ...: Uncovering Security and Privacy Issues in LLM-native IDEs](https://arxiv.org/html/2607.26390v1) | 2026-07-30 | 作者实际Copilot .env访问反证：配置意图不等实际tool-effect强制边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Existence-Field Diffusion Model for Spatial Point Processes with Variable Cardinality](https://arxiv.org/html/2607.26428v1) | 2026-07-30 | 固定padded slots的continuous presence接口，非无限计数或factorization表达力定理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Reinforcement Learning on Cost-Constrained Quadrupedal Hardware](https://arxiv.org/html/2607.26434v1) | 2026-07-30 | >50ms actuator delay下time-aware POMDP policy，实际具身控制约束非所有低成本机器人；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [JEPADepth: Masked Predictive Representation Learning for Self-Supervised Monocular Depth Estimation](https://arxiv.org/html/2607.26600v1) | 2026-07-30 | train-only附加feature loss与不变deploy graph局部对照，不授blindmask隔离；2 + 1 + 2 = 5 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [FPSGen: Flexible Point Cloud Scene Generation with BEV-Supported Transport Flows](https://arxiv.org/html/2607.26645v1) | 2026-07-30 | BEV support/source-indexed teacher surrogate与point flow分工，非精确OT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Vision-TL-Action: Neuro-Symbolic Trajectory Generation from Visual Observations and Temporal Logic](https://arxiv.org/html/2607.26770v1) | 2026-07-30 | 去TL图metric坐标、视觉grounding与大K coverage分责，不是deploy top1；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CodeSpec: Dual Executable Specifications for Agentic Long-Horizon Feature Development](https://arxiv.org/html/2607.26777v1) | 2026-07-30 | 架构/行为可执行检查作为持续反馈；同LLM生成不等独立完备oracle；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations](https://arxiv.org/html/2607.26809v1) | 2026-07-30 | task示范自收集/复用/离线policy整合与回退，非无预训或无人reset；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Before Agents Speak: Pre-hoc Failure Risk Inference in Multi-Agent Systems](https://arxiv.org/html/2607.26836v1) | 2026-07-30 | 静态role-query/graph接口与风险测量边界，不授校准/因果传播保证；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [From Representations to Behaviors: Exploring the Person-Situation-Behavior Triad in LLMs](https://arxiv.org/html/2607.26853v1) | 2026-07-30 | SAE persona features跨情境intervention，区分descriptive profile/可控行为，非真人格测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Human diversity fuels collective creativity that large language models cannot simulate or sustain](https://arxiv.org/pdf/2607.26899v1) | 2026-07-30 | AI进入ideation/refinement阶段改变metaphor pool与个人评分，非普遍创新律；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [CinemaTraj: Composing Atomic Camera Trajectories for 3D Scenes with LLM Agents](https://arxiv.org/html/2607.26910v1) | 2026-07-30 | 固定shot参数化与几何优化分工，碰撞/遮挡取舍及全链费用保留；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [Latent-IM: Latent Interaction Management for Speech LLMs](https://arxiv.org/html/2607.26928v1) | 2026-07-30 | move选择/steering实现/response validity分责，只controller增量state；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [VITAL-RAG: Invariance Race for Context Allocation in Coding Agents](https://arxiv.org/html/2607.26937v1) | 2026-07-30 | VITALRAG canonical code object稳定identity/semantic companion分责，budget下覆盖检索机制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [BayesAME: Bayesian Active Model Evaluation](https://arxiv.org/html/2607.27023v1) | 2026-07-30 | reference相关性、bucket重复与adaptive评估终止取舍，不授anytime误差证书；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |
| [When Do Learned Diffusion Proposals Help Constraint Solving? A Controlled Study on Continuous Algebraic Systems](https://arxiv.org/html/2607.27169v1) | 2026-07-30 | 同restart/polish预算及fresh failure-selection控制界定learned component有效域；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体模型/任务/评价限定，不改长期知识；理由见§4 |

## 4. 证据与知识整合

### [Multi-Head Attention Residuals](https://arxiv.org/html/2607.27230v1)

Exact v1 的方法与 ablation 支持把历史深度状态作为 learned routing 的候选输入；收益随所测规模增长，但没有证明跨模型与分布式执行的普适收益。Ch17 已明确保存额外 activation、顺序依赖和跨 stage 通信代价。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27230v1#S2 — 2 Method: Multi-Head Attention Residuals。Evaluation：https://arxiv.org/html/2607.27230v1#S3 — 3 Experiments; https://arxiv.org/html/2607.27230v1#S4 — 4 Ablations。Limitations / counterevidence：https://arxiv.org/html/2607.27230v1#S5 — 5 Conclusion。
- **取舍与回退：** 跨层路由扩大可访问深度状态，却增加 activation 存活期、顺序依赖和 pipeline 通信；模型或并行布局不支持时保留标准 residual stream。

### [KernelGenBench](https://arxiv.org/html/2607.27231v1)

Exact v1 同时报告 operator source、目标芯片、correctness、生成方式和 token cost，跨平台退化说明单卡成功率不可外推。Ch66 的 Kernel Benchmark 机制正文已承载这一 evaluation identity。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27231v1#A1 — Appendix A Prompt Design; https://arxiv.org/html/2607.27231v1#S3.SS3 — 3.3 Evaluation Framework。Evaluation：https://arxiv.org/html/2607.27231v1#A9 — Appendix I Fast p Evaluation and Cost Results; https://arxiv.org/html/2607.27231v1#S4 — 4 Experiments and Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.27231v1#A11 — Appendix K Platform-Specific Failure Patterns; https://arxiv.org/html/2607.27231v1#S2.SS2 — 2.2 Limitations of Existing Benchmarks。
- **取舍与回退：** 跨算子、跨芯片评价提高外部有效性，却增加 reference kernel、硬件校准和生成预算；未通过 correctness/target-chip gate 时回退供应商或人工 kernel。

### [Asymmetric Collapse in Model Merging](https://arxiv.org/html/2607.27240v1)

受控 Gemma-3-1B-IT case 支持 task-vector magnitude imbalance 会偏向 refusal update；单一模型和两项安全目标不足以证明一般合并规律。Ch72 已要求对每项行为能力独立做 pre/post-merge regression。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27240v1#A2.SS0.SSS0.Px1 — Method; https://arxiv.org/html/2607.27240v1#S2 — 2 Methodology。Evaluation：https://arxiv.org/html/2607.27240v1#S3 — 3 Experimentation and Results; https://arxiv.org/html/2607.27240v1#S2.SS0.SSS0.Px3 — Merge configuration and evaluation.。Limitations / counterevidence：https://arxiv.org/html/2607.27240v1#S4 — 4 Limitations and Future Work; https://arxiv.org/html/2607.27240v1#S5 — 5 Conclusion。
- **取舍与回退：** 按 task-vector 尺度校正可降低 refusal 偏置，却可能牺牲另一安全能力；合并前后逐能力回归未通过时撤销 merge，保留独立模型或原 checkpoint。

### [Do Context Files Help Coding Agents?](https://arxiv.org/html/2607.27250v1)

两个 agent、17 个任务和 288 次运行没有给出 context injection 的稳定 correctness 增益，且论文明确不是充分功效的等价性证明。Ch75 已把 context 当作需按任务、agent、冲突和 token cost 验证的输入，不需新增普遍结论。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27250v1#S3 — 3 Method。Evaluation：https://arxiv.org/html/2607.27250v1#A1 — Appendix A Experimental Harness Details; https://arxiv.org/html/2607.27250v1#A2 — Appendix B Per-Task Results。Limitations / counterevidence：https://arxiv.org/html/2607.27250v1#S5 — 5 Discussion; https://arxiv.org/html/2607.27250v1#S6 — 6 Conclusion。
- **取舍与回退：** 持久 context 可能提供任务知识，也会带来 token 成本、冲突和 agent-specific regression；未在匹配任务与 agent 上显示净增益时不注入或回退最小上下文。

### [FAVA](https://arxiv.org/html/2607.27267v1)

Permission-carrying graph 在所测 trace-conditioned 场景中拦截动态违规，但 DCR 不能覆盖未建模状态、身份或外部副作用。Ch72 的机制正文已将授权前移到 effect commit。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27267v1#Sx3 — FAVA Method; https://arxiv.org/html/2607.27267v1#Sx3.SSx6 — Security Assumptions and System Scope。Evaluation：https://arxiv.org/html/2607.27267v1#Sx5 — Experiments; https://arxiv.org/html/2607.27267v1#Sx5.SSx1 — RQ1: Main Permission-Compliance Result。Limitations / counterevidence：https://arxiv.org/html/2607.27267v1#Sx5.SSx5 — RQ5: Failure Analysis; https://arxiv.org/html/2607.27267v1#Sx6 — Discussion。
- **取舍与回退：** 动态权限图能表达运行时证据，却新增图版本、状态覆盖和误拒绝；状态或 principal 无法绑定时回退最小静态权限、隔离执行和人工批准。

### [Beyond KV Reconstruction](https://arxiv.org/html/2607.27269v1)

192 个披露配置显示，MLA 转换后的 reconstruction quality 与 speculative acceptance 不是同一目标。Ch48 的机制正文已要求 draft 按目标模型行为而非局部 cache 误差验收。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27269v1#Sx4 — Method。Evaluation：https://arxiv.org/html/2607.27269v1#Sx6 — Results and Analysis; https://arxiv.org/html/2607.27269v1#Sx5 — Experiments。Limitations / counterevidence：https://arxiv.org/html/2607.27269v1#Sx7 — Discussion; https://arxiv.org/html/2607.27269v1#Sx8 — Limitations。
- **取舍与回退：** 以 acceptance 校准 MLA draft 能减少 verifier waste，却要求 target-aligned 测量并可能失去重构率优势；agreement 不达标时回退原 draft 或完整 target decode。

### [LayerRAG-Bench](https://arxiv.org/html/2607.27353v1)

九类 fault scenario 将 evidence、tool、authorization 与 session state 分离，证明层级 credit 不能由最终回答分数替代；合成 corpus 仍限制外推。Ch66 已承载该分层合同。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27353v1#S2 — 2 Benchmark and Methods; https://arxiv.org/html/2607.27353v1#S2.SS1 — 2.1 Benchmark design and threat model。Evaluation：https://arxiv.org/html/2607.27353v1#A1 — Appendix A Additional Live-Matrix Results; https://arxiv.org/html/2607.27353v1#S2 — 2 Benchmark and Methods。Limitations / counterevidence：https://arxiv.org/html/2607.27353v1#S7 — 7 Limitations and Future Work; https://arxiv.org/html/2607.27353v1#S2.SS1 — 2.1 Benchmark design and threat model。
- **取舍与回退：** 分层故障注入提高归因能力，却增加合成场景与 layer oracle 的维护成本；无法建立层级 ground truth 时保留端到端失败并转人工诊断。

### [Explorative Modeling](https://arxiv.org/html/2607.27372v1)

该分支在训练时探索多个 generation-data matching 并选择匹配，改变的是多解分布的 factorization，而非简单增加采样。Ch24 已保留其训练成本、selection bias 和有限任务边界。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27372v1#A3 — Appendix C Approach Details; https://arxiv.org/html/2607.27372v1#A5.SS3 — E.3 Explorative Modeling Based Methods。Evaluation：https://arxiv.org/html/2607.27372v1#S4 — 4 Experimentation and Results; https://arxiv.org/html/2607.27372v1#A1 — Appendix A Additional Experimentation。Limitations / counterevidence：https://arxiv.org/html/2607.27372v1#S7 — 7 Limitations and Conclusion; https://arxiv.org/html/2607.27372v1#S5 — 5 Discussion。
- **取舍与回退：** 训练期探索多种 matching 能覆盖多解分布，却增加候选生成、选择偏差和训练成本；选择器不稳时回退固定 factorization 或显式多样性基线。

### [Subtract, Transport, or Replay?](https://arxiv.org/html/2607.27539v1)

论文比较多类可审计删除路径，支持把参数影响、行为拒答与可恢复知识分开；它不证明某一删除方法在开放模型上普遍成立。Ch72/77 已有该 separation 与 provenance 责任。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27539v1#S3.SS5 — 3.5 Recovering the redesigned memory; https://arxiv.org/html/2607.27539v1#S3.SS6 — 3.6 The exact decrement, audited at the model output。Evaluation：https://arxiv.org/html/2607.27539v1#A1 — Appendix A Experimental details; https://arxiv.org/html/2607.27539v1#A2 — Appendix B Full 1B utility results。Limitations / counterevidence：https://arxiv.org/html/2607.27539v1#S10 — 10 Conclusion; https://arxiv.org/html/2607.27539v1#S8 — 8 Discussion: deletion is a property of representation。
- **取舍与回退：** 可审计删除把参数影响与行为拒答分开，却增加 provenance、重放成本和残留验证；无法证明影响移除时回退隔离 checkpoint、重训或停止删除声明。

### [GyRot](https://arxiv.org/html/2607.27694v1)

Exact v1 将 rotation 与 fine-grained group scaling 的 mismatch 落到硬件数据通路；作者结果只属于披露模型与 accelerator。Ch49 的机制正文已把 granularity、layout 和 dense fallback 绑定。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27694v1#S5 — V GyRot Microarchitecture; https://arxiv.org/html/2607.27694v1#S3.SS1 — III-A Model Accuracy Perspective。Evaluation：https://arxiv.org/html/2607.27694v1#S6 — VI Evaluation; https://arxiv.org/html/2607.27694v1#S6.SS1 — VI-A Experiment Setup。Limitations / counterevidence：https://arxiv.org/html/2607.27694v1#S7 — VII Conclusion。
- **取舍与回退：** rotation 与 group scale 联合设计提高低比特可用性，却绑定 layout 与 accelerator 数据通路；目标硬件不支持或误差超界时回退既有量化粒度或 dense kernel。

### [ChronoMem](https://arxiv.org/html/2607.27773v1)

版本选择和 semantic rollback benchmark 支持长期记忆需要历史状态与回滚语义；线性历史不证明并发分支一致性。Ch77 的机制正文已承载这一边界。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27773v1#S3 — 3. System Design of ChronoMem: The Natural Language “Undo” Button of Agent Memory; https://arxiv.org/html/2607.27773v1#S3.SS2 — 3.2. Architecture Overview。Evaluation：https://arxiv.org/html/2607.27773v1#S2.SS3 — 2.3. Memory Retrieval and Evaluation; https://arxiv.org/html/2607.27773v1#S4 — 4. Experiment Setup。Limitations / counterevidence：https://arxiv.org/html/2607.27773v1#S6 — 6. Conclusion; https://arxiv.org/html/2607.27773v1#Sx1 — Limitations。
- **取舍与回退：** 版本化记忆支持语义回滚，却增加历史存储、冲突和分支一致性问题；无法确定正确 revision 时回退源记录重建并暂停自动合并。

### [RedFlow](https://arxiv.org/html/2607.27782v1)

方法将 flow-matching VLA 的失败重定向为 action-level correction；收益限于作者控制任务，不等于现实物理安全。Ch26 已把 correction 放在 controller 与 environment feedback 之间。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27782v1#S3 — 3 Methodology; https://arxiv.org/html/2607.27782v1#A3 — Appendix C Simulation Implementation Details。Evaluation：https://arxiv.org/html/2607.27782v1#S4 — 4 Experiment; https://arxiv.org/html/2607.27782v1#S4.SS1 — 4.1 Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.27782v1#A6 — Appendix F Limitations; https://arxiv.org/html/2607.27782v1#S5 — 5 Conclusion。
- **取舍与回退：** action-level correction 可减少整段重采样，却依赖失败定位和控制时延；sensor 未校准或安全 envelope 被突破时回退外部 controller、重新规划或人工接管。

### [MemTxn](https://arxiv.org/html/2607.27834v1)

该工作把 source-supported update 与完整状态恢复组织成 transaction boundary，针对的是部分写入和污染，而非一般数据库 ACID 证明。Ch77 的机制正文已保存 candidate、commit 与 rollback 分离。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27834v1#Sx3 — Method; https://arxiv.org/html/2607.27834v1#Sx3.SSx2 — System model and trust boundary。Evaluation：https://arxiv.org/html/2607.27834v1#Sx4 — Experiments; https://arxiv.org/html/2607.27834v1#Sx4.SSx1 — Evaluation Overview。Limitations / counterevidence：https://arxiv.org/html/2607.27834v1#Sx5 — Discussion and Limitations; https://arxiv.org/html/2607.27834v1#Sx6 — Conclusion。
- **取舍与回退：** 事务式 memory update 避免部分写入，却增加日志、验证和恢复成本；source support 或原子提交无法证明时丢弃 candidate update 并恢复上一版本。

### [The Geometry of Flow-Matching Uncertainty](https://arxiv.org/html/2607.27933v1)

Flow geometry 可作所测 VLA 的 failure sensor，但不是 correctness probability 或跨模型校准值。Ch26 已把它限制在 safety monitor，并保留外部观察和人工接管。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27933v1#S4.SS2 — 4.2 Method; https://arxiv.org/html/2607.27933v1#A5 — Appendix E Toy Model Implementation Details。Evaluation：https://arxiv.org/html/2607.27933v1#A6 — Appendix F Failure-Detection Experimental Details; https://arxiv.org/html/2607.27933v1#A7 — Appendix G Ablation Study on Failure Detection。Limitations / counterevidence：https://arxiv.org/html/2607.27933v1#A1.SS1 — A.1 How Works as a Failure Score?; https://arxiv.org/html/2607.27933v1#A6 — Appendix F Failure-Detection Experimental Details。
- **取舍与回退：** flow geometry 提供低成本风险信号，却存在跨模型校准漂移且不是 correctness probability；信号不可靠时只能触发减速或重规划，并由外部观察或人工决定 action commit。

### [Safeguards Based on Copyable Context Cannot Provide Reliable Safety](https://arxiv.org/html/2607.27951v1)

论文的核心反证是：可被模型读写的 safeguard 不能成为不可绕过 authority。Ch72 已通过模型外 authorization、policy revision 和 effect-time enforcement 完整承载，不重复追加。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27951v1#S3.SS7 — 3.7 Design Implications。Evaluation：https://arxiv.org/html/2607.27951v1#S3 — 3 Main Result。Limitations / counterevidence：https://arxiv.org/html/2607.27951v1#S5 — 5 Limitations; https://arxiv.org/html/2607.27951v1#S6 — 6 Conclusion。
- **取舍与回退：** 模型外 safeguard 提高不可绕过性，却增加独立 policy/effect gate 的延迟与运维成本；外部 authority 不可用时应 fail closed，而不是把规则复制回 prompt 充当保证。

### [MARS-RA](https://arxiv.org/html/2607.27967v1)

多模态比较和 rank aggregation 提供局部 credit signal，同时引入 judge correlation 和 attribution error。Ch82 的机制正文已要求保存 evaluator identity 与独立 verifier 回退。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27967v1#S5 — 5 Method。Evaluation：https://arxiv.org/html/2607.27967v1#A3 — Appendix C Experimental Details; https://arxiv.org/html/2607.27967v1#A4 — Appendix D Experiments on Overcooked and Pistonball。Limitations / counterevidence：https://arxiv.org/html/2607.27967v1#S10 — 10 Limitations; https://arxiv.org/html/2607.27967v1#S9 — 9 Conclusion。
- **取舍与回退：** rank aggregation 能合并多模态局部判断，却放大相关 judge bias 与 credit error；相关性或分歧超界时保留逐 evaluator 结果并回退独立 verifier 或人工。

### [SemPIC](https://arxiv.org/html/2607.28069v1)

Position-independent cache 通过学习语义表示减弱位置耦合，但 boundary conditioning 仍会留下误差。Ch50 已把它作为可验证 reuse 分支，而非无条件通用 cache。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28069v1#S1 — 1 Introduction; https://arxiv.org/html/2607.28069v1#S2 — 2 Background: Position-Independent Caching。Evaluation：https://arxiv.org/html/2607.28069v1#A4 — Appendix D Evaluation Details; https://arxiv.org/html/2607.28069v1#S4 — 4 Motivating Analysis: Boundary Conditioning Leaves an Interior Gap。Limitations / counterevidence：https://arxiv.org/html/2607.28069v1#S7 — 7 Conclusion。
- **取舍与回退：** 位置不变表示提高 cache reuse，却可能丢失 boundary conditioning 与执行身份；compatibility probe 失败时回退位置绑定 KV 或完整 prefill。

### [SmartGen](https://arxiv.org/html/2607.28150v1)

Selective KV transfer 只有在复用收益超过传输与协调成本时成立。Ch55 的机制正文已把 transfer volume、命中、SLO 与 dense recompute fallback 放入同一决策。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28150v1#S4 — 4 The SmartGen Design; https://arxiv.org/html/2607.28150v1#S6.SS1 — 6.1 LLM Inference Systems。Evaluation：https://arxiv.org/html/2607.28150v1#S3 — 3 Analysis of KV Cache Transfer; https://arxiv.org/html/2607.28150v1#S5 — 5 Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.28150v1#S4.SS4 — 4.4 Discussions; https://arxiv.org/html/2607.28150v1#S7 — 7 Conclusion。
- **取舍与回退：** 选择性传输减少网络与 prefill work，却增加命中预测、传输协调和 stale-state 风险；收益不覆盖 transfer cost 或 SLO 越界时回退本地重算。

### [Correcting What You Cannot See](https://arxiv.org/html/2607.28336v1)

Teacher-student disagreement 与 downstream failure 共同识别可修正 perception error；2B matched ablation 支持组件贡献但不能外推规模规律。Ch29 已保留 verifier bias 与 perception/reasoning credit separation。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28336v1#S1 — 1 Introduction; https://arxiv.org/html/2607.28336v1#S2 — 2 Related Work。Evaluation：https://arxiv.org/html/2607.28336v1#S4 — 4 Experiments; https://arxiv.org/html/2607.28336v1#S4.SS1 — 4.1 Experimental setup。Limitations / counterevidence：https://arxiv.org/html/2607.28336v1#S4.SS5 — 4.5 Limitations and Threats to Validity; https://arxiv.org/html/2607.28336v1#S5 — 5 Conclusion。
- **取舍与回退：** 按 perception/reasoning 分配纠正信号能减少错误 credit，却依赖 disagreement 与 downstream verifier；verifier 偏置或错误不可观测时回退未分解蒸馏和人工标注。

### [How Benchmarks Mis-Score Computer-Use Agents](https://arxiv.org/html/2607.28367v1)

论文展示 task、trajectory observation、oracle 与 aggregate reporting 可分别制造误判。Ch66 的机制正文已把 score provenance 与 failure taxonomy 写入 EvalSpec。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28367v1#S2 — 2 Evaluation Reliability Framework; https://arxiv.org/html/2607.28367v1#S5 — 5 Designing Reliable Benchmarks。Evaluation：https://arxiv.org/html/2607.28367v1#A1 — Appendix A Benchmark Details; https://arxiv.org/html/2607.28367v1#A3.SS3 — C.3 Dynamic Benchmarks。Limitations / counterevidence：https://arxiv.org/html/2607.28367v1#A2 — Appendix B Failure-Taxonomy Details; https://arxiv.org/html/2607.28367v1#A3 — Appendix C Future-Direction Details。
- **取舍与回退：** 保存完整评分链提高误判定位，却增加 trajectory、oracle 与版本数据的存储和复核成本；任一环缺失时只报告受限分数，不据此发布通用能力结论。

### [QQWorld](https://arxiv.org/html/2607.28415v1)

Quantile matching 针对 EP objective 的 tail-gradient 衰减，cross-batch 估计则增加状态和分布假设。Ch25 已把它定位为 latent regularization，而非物理因果正确性证明。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28415v1#S3 — 3 Method; https://arxiv.org/html/2607.28415v1#S2.SS1 — 2.1 Latent World Models for Planning。Evaluation：https://arxiv.org/html/2607.28415v1#S4 — 4 Experiments; https://arxiv.org/html/2607.28415v1#S4.SS1 — 4.1 Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.28415v1#S5 — 5 Conclusion。
- **取舍与回退：** quantile matching 保留 tail pressure，却引入跨 batch 统计状态和分布稳定假设；估计漂移时回退原 objective、扩大样本或停止把 latent score 当环境正确性。

### [WIDE](https://arxiv.org/html/2607.28418v1)

Token-level dynamic width 只有被实际 attention/GEMM kernel 消费才可能获得端到端收益；训练和 gather/scatter 成本不能忽略。Ch49 的机制正文已保留 dense path 与部署边界。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28418v1#S3 — 3 WIDE: Preliminary, Training, and Inference Design; https://arxiv.org/html/2607.28418v1#A1 — Appendix A The Cost for Naive Gather-Scatter Implementations。Evaluation：https://arxiv.org/html/2607.28418v1#A3 — Appendix C Additional Experimental Results; https://arxiv.org/html/2607.28418v1#S4 — 4 Experiments。Limitations / counterevidence：https://arxiv.org/html/2607.28418v1#S5 — 5 Conclusion。
- **取舍与回退：** 动态宽度减少部分 token 计算，却增加 routing、gather/scatter 和专用 kernel 成本；端到端收益或质量 gate 不成立时回退静态宽度 dense path。

### [Stage-Replay Divergence Follows the KV Cache](https://arxiv.org/html/2607.28495v1)

固定 token、role 与 mask 后的双向 cache transplant 支持 KV 是所测分歧的充分 carrier，precision 调节其表达。Ch45 已将 replay identity 扩为 token 加 cache-construction state。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28495v1#S3.SS1 — 3.1 Token, role, mask, and replay-boundary contract; https://arxiv.org/html/2607.28495v1#S3.SS2 — 3.2 Models and evaluation set。Evaluation：https://arxiv.org/html/2607.28495v1#S3.SS6 — 3.6 Experiment 4: bidirectional KV-cache transplantation; https://arxiv.org/html/2607.28495v1#S4 — 4 Results。Limitations / counterevidence：https://arxiv.org/html/2607.28495v1#S6 — 6 Limitations and Threats to Validity; https://arxiv.org/html/2607.28495v1#S7 — 7 Conclusion。
- **取舍与回退：** 把 cache-construction state 纳入 replay identity 提高可复现性，却减少可复用命中并扩大 metadata；身份不完全匹配时回退 fresh prefill。

### [Sample More, Reflect Less](https://arxiv.org/html/2607.28576v1)

等 token 预算下，所测 1.5B–7B 模型的重复采样优于 Self-Refine/Reflexion；这不覆盖带新环境反馈或持久 memory 的反思。Ch80 已把 independent exploration 设为基线并要求新增 observation。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28576v1#S4.SS3 — 4.3 Methods compared; https://arxiv.org/html/2607.28576v1#S5.SS1 — 5.1 Does any method beat the sampling baseline at equal cost?。Evaluation：https://arxiv.org/html/2607.28576v1#A1.SS4 — A.4 A failure that would have biased the results; https://arxiv.org/html/2607.28576v1#S4 — 4 Experimental setup。Limitations / counterevidence：https://arxiv.org/html/2607.28576v1#A1.SS4 — A.4 A failure that would have biased the results; https://arxiv.org/html/2607.28576v1#S4.SS7 — 4.7 Threats to validity。
- **取舍与回退：** 独立采样提高探索覆盖，却增加 selector/verifier 成本且可能重复同类错误；新 observation 或环境反馈可用时仍保留反思分支，否则以等预算 sampling 为基线。

### [OSReward](https://arxiv.org/html/2607.28609v1)

Benchmark 将 CUA reward 判断绑定跨平台 trajectory 与分层 failure，公开 artifact 支持复核但不认证任意真实桌面任务。Ch66 已吸收 trajectory completeness 与 evaluator scope。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28609v1#A3.SS1 — C.1. Evaluated Models; https://arxiv.org/html/2607.28609v1#S6 — 6. OS-Shepherd: An Open Reward Model。Evaluation：https://arxiv.org/html/2607.28609v1#A5 — Appendix E Additional Results and Analysis; https://arxiv.org/html/2607.28609v1#A3 — Appendix C Experimental Details。Limitations / counterevidence：https://arxiv.org/html/2607.28609v1#A2.SS3 — B.3. Failure-Type Taxonomy; https://arxiv.org/html/2607.28609v1#S8 — 8. Conclusion。
- **取舍与回退：** 跨平台完整 trajectory 评价提高 reward 可解释性，却增加采集、对齐和 evaluator 维护成本；轨迹不完整或平台状态不可比时不发布统一分数。

### [PhiZero](https://arxiv.org/html/2607.28624v1)

离散 physical language 显式表达 world-state transition，区别于把动力学隐含在 pixel predictor；结果仍主要是生成与模拟证据。Ch25 已保留 controllability 与真实环境验证的边界。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28624v1#S3 — 3 Method; https://arxiv.org/html/2607.28624v1#A3.SS1 — C.1 Controllable and Interactive World Model。Evaluation：https://arxiv.org/html/2607.28624v1#A2 — 附录 B Additional Evaluation Details; https://arxiv.org/html/2607.28624v1#A2.SS1 — B.1 Physical Video Generation Evaluation。Limitations / counterevidence：https://arxiv.org/html/2607.28624v1#A5 — 附录 E Limitations and Future Work; https://arxiv.org/html/2607.28624v1#S5 — 5 Conclusions。
- **取舍与回退：** 离散 physical language 增强 transition 可解释性，却带来符号化误差和模拟器依赖；真实环境验证不足时保留 pixel/latent predictor 与外部 controller，不授予物理保证。

### [BMOA](https://arxiv.org/html/2607.27270v1)

论文把数值 mismatch 拆成 comparison baseline、证据支持的 compiler mechanism 与 reference-qualified outcome。其 ARM64、Clang 和有限 kernel 矩阵只证明“偏差不自动等于应用精度损失”，不构成任意编译器的正确性证明；长期增量是让 compiler/runtime evaluation 保存 baseline、tolerance、mechanism evidence 与 outcome owner。Ch66 现已把三者连接为同一个 EvalSpec，并要求越出验证矩阵时回退 reference implementation。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27270v1#S3 — 3. Method; https://arxiv.org/html/2607.27270v1#S4 — 4. Experimental Design。Evaluation：https://arxiv.org/html/2607.27270v1#S4 — 4. Experimental Design; https://arxiv.org/html/2607.27270v1#S5 — 5. Results。Limitations / counterevidence：https://arxiv.org/html/2607.27270v1#S6 — 6. Discussion and Limitations; https://arxiv.org/html/2607.27270v1#S8 — 8. Conclusion。
- **取舍与回退：** 分层记录 baseline、compiler mechanism 与 outcome 避免把数值差异直接当失败，却提高 reference/tolerance 维护成本；越出验证矩阵时回退 reference implementation。

### [Back from the Future](https://arxiv.org/html/2607.27600v1)

论文用已缓存状态上的 counter-causal pass 估计哪些旧 token 可由后继上下文预测，再据此 eviction。它减少 KV resident set，却增加周期性反向 mask 计算、refresh policy 和单层近似误差；Ch45 已有“eviction signal 只是 proposal、质量预算与 dense fallback 仍拥有提交权”的完整命题，判已有覆盖。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.27600v1#S3.SS2 — 3.2 Algorithm Summary。Evaluation：https://arxiv.org/html/2607.27600v1#A1 — Appendix A Benchmark Prompts; https://arxiv.org/html/2607.27600v1#S4 — 4 Experiments。Limitations / counterevidence：https://arxiv.org/html/2607.27600v1#S5 — 5 Conclusion and Discussion。
- **取舍与回退：** counter-causal eviction 减少 KV resident set，却增加反向 mask、refresh 与近似误差；质量预算或 refresh 成本失控时回退原 eviction signal 或 dense KV。

### [ClawTrack](https://arxiv.org/html/2607.28037v1)

论文同时保存 Task Score 与逐 turn Process Score，所测 320 个任务支持 outcome-only evaluator 会把 lucky pass 与可靠过程混在一起；LLM grader、mock service 和 rubric coverage 仍限制外推。Ch66 已将 trajectory narrative、typed action、environment transition 与 completion evidence 分层，Ch69 拥有 trace，因此不重复写入。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28037v1#A4.SS1 — D.1. Process Grader System Prompt; https://arxiv.org/html/2607.28037v1#A4.SS2 — D.2. Outcome Grader System Prompt。Evaluation：https://arxiv.org/html/2607.28037v1#A4 — Appendix D Evaluation Prompts; https://arxiv.org/html/2607.28037v1#A5 — Appendix E Extended Results。Limitations / counterevidence：https://arxiv.org/html/2607.28037v1#A1 — Appendix A Limitations and Broader Impacts; https://arxiv.org/html/2607.28037v1#S5 — 5. Conclusion。
- **取舍与回退：** 过程评分能区分 lucky success，却依赖 grader、rubric 与完整轨迹并增加评审成本；过程证据不足时保留 outcome-only 指标的受限含义并人工复核。

### [Queue-Theoretic Admission Control for Multi-Tenant GPU Clusters](https://arxiv.org/html/2607.28223v1)

论文将多资源 pending queue 分成稳定条件下可给等待界的 quotable workloads 与必须重配置的 unfeasible workloads，并以 vector packing 得到 effective server count。M/G/k、stochastic domination 与到达分布假设不等于生产 SLA；Ch63 现已将“没有可证稳定性时调度器不得给有限等待承诺”写入 admission 主线，并要求假设漂移时撤销 bound、回退实测 percentile。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28223v1#S2.SS1 — 2.1. GPU Cluster Admission Architecture; https://arxiv.org/html/2607.28223v1#S3.SS1 — 3.1. System Definition。Evaluation：https://arxiv.org/html/2607.28223v1#S5 — 5. Evaluation; https://arxiv.org/html/2607.28223v1#S5.SS1 — 5.1. Experimental Setup。Limitations / counterevidence：https://arxiv.org/html/2607.28223v1#S7 — 7. Limitations; https://arxiv.org/html/2607.28223v1#S8 — 8. Discussion and Open Problems。
- **取舍与回退：** 可报价等待界提升 admission 可解释性，却依赖到达分布、稳定性和多资源 packing 假设；假设漂移时撤销 bound，回退实测 percentile 与保守拒绝。

### [One Human, N Agents](https://arxiv.org/html/2607.28317v1)

论文表明当 Agent self-confidence 失准且错误相关时，confidence-ranked audit 存在劣于随机抽检的翻转区间。有限模型样本与 Gaussian-copula 假设不证明通用阈值；Ch82 现已把校准、相关性、随机 baseline 与人工 audit budget 放入同一 fleet oversight contract，并在相关性不可辨识时降低自动提交权限。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28317v1#S12 — 12 H2 in the synthetic model; robustness to the copula choice; https://arxiv.org/html/2607.28317v1#S3 — 3 Model。Evaluation：https://arxiv.org/html/2607.28317v1#S1 — 1 Introduction; https://arxiv.org/html/2607.28317v1#S2 — 2 Related Work。Limitations / counterevidence：https://arxiv.org/html/2607.28317v1#S14 — 14 Confidence parse failures and imputation; https://arxiv.org/html/2607.28317v1#S15 — 15 Limitation support values。
- **取舍与回退：** 置信度排序可集中人工预算，却会在失准和相关错误下劣于随机抽查；相关性不可辨识时混入随机基线并降低自动提交权限。

### [Why Are GUI Agents Correct but Late?](https://arxiv.org/html/2607.28399v1)

论文把 transient GUI action 的失败定位到 decision-time critical path：空闲期生成带 guard、deadline 与预授权 action 的 bounded policy tree，事件发生后只做轻量 branch match。它以预计算、tree invalidation、误路由与授权范围换取更短在线路径，且只适用于候选 action 可预枚举的事件；Ch44 现已将其写成事件关键路径前移的条件分支，并保留 reactive decode 作为开放 action space 或 guard 失效时的共存路径。

**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28399v1#S16 — 16 Method details moved from the main text; https://arxiv.org/html/2607.28399v1#S11 — 11 Per-model serving provenance。Evaluation：https://arxiv.org/html/2607.28399v1#S18 — 18 Additional results detail; https://arxiv.org/html/2607.28399v1#S4 — 4 Experimental setup。Limitations / counterevidence：https://arxiv.org/html/2607.28399v1#S19 — 19 Full limitations register; https://arxiv.org/html/2607.28399v1#S6 — 6 Discussion。
- **取舍与回退：** 预编译 policy tree 缩短瞬时 GUI 决策，却增加树失效、误路由和预授权风险；action 不可枚举或 guard 失效时回退 reactive decode 或人工接管。

### [Rethinking Inference-Time Scaling in Local Computer-Use Agents](https://arxiv.org/html/2607.28573v1)

论文在所测本地模型与 OSWorld 中区分 context、horizon、structural decomposition 与 parallel sampling，观察到额外 compute 会饱和或迁移 failure，而非稳定提升成功率。该证据不提供跨设备最优预算；Ch84 已要求按状态信息增益、模型能力、成本与 failure type 选择 test-time compute，判已有覆盖。


**Evidence Review 细节。**
- **证据定位：** Method / identity：https://arxiv.org/html/2607.28573v1#S3 — 3 Methodology。Evaluation：https://arxiv.org/html/2607.28573v1#S3.SS4 — 3.4 Experimental Setup; https://arxiv.org/html/2607.28573v1#S4 — 4 Results。Limitations / counterevidence：https://arxiv.org/html/2607.28573v1#S5 — 5 Discussion; https://arxiv.org/html/2607.28573v1#S6 — 6 Conclusion。
- **取舍与回退：** 增加 test-time compute 可能改善特定失败，也会饱和并迁移故障、提高本地成本；没有新信息或验证收益时回退较短 horizon 或更小并行度。

### 近似执行的正确性边界

[Beyond KV Reconstruction](https://arxiv.org/html/2607.27269v1) 的 192 个 model-converter-backend-method-task 配置表明：把 MHA/GQA 压缩为 MLA 时，standalone quality 可接受并不保证 draft-target agreement；low-rank 与 RoPE 处理误差会直接降低 acceptance。Ch48 已据此把 draft 优化目标从“重构 KV”收窄为“保留目标模型的条件分布与 verifier 接受行为”，未把四组模型上的结果外推成所有 MLA 转换结论。

[GyRot](https://arxiv.org/html/2607.27694v1) 与 [WIDE](https://arxiv.org/html/2607.28418v1) 共同说明：算法稀疏或低比特只有被真实 layout、group scale、gather/scatter 与 kernel 数据通路消费时才产生系统收益。Ch49 已将 rotation/group quantization 的 granularity mismatch 和 token-wise width routing 纳入 execution-plan contract；作者硬件与模型结果只证明所测 operating point，dense/静态路径仍是兼容与低复杂度回退。

[Stage-Replay Divergence](https://arxiv.org/html/2607.28495v1) 固定 token、role、mask 与 prefix，再交换 retained/fresh KV，发现 continuation 跟随 cache state；precision 只调节差异表达。Ch45 已据此把 replay identity 扩展到 KV construction、precision 与 runtime state。证据限于披露的 Qwen2.5-derived system，不证明所有 fresh prefill 都改变最终任务结果。

[SemPIC](https://arxiv.org/html/2607.28069v1) 与 [SmartGen](https://arxiv.org/html/2607.28150v1) 分别探索 position-independent cache 与 selective KV transfer。它们的共同收益是减少重算或跨节点移动，代价是更强 cache identity、transfer policy 与质量 fallback；Ch50/55 已保留边界 conditioning、reuse hit、transfer volume 和 dense recompute 回退，不把实验吞吐数字作为跨平台保证。

### Agent 的 authority、memory 与 evidence

[FAVA](https://arxiv.org/html/2607.27267v1) 在有限 trace-conditioned 场景中用 permission graph 和 evidence-backed authorization 拦截动态违规；90.5% DCR 不是生产安全证明。Ch72 已把授权从 tool name 提升为 principal、resource、purpose、data flow、runtime state 与 evidence 的提交条件，并保留误拒绝、coverage gap 和外部 policy fallback。

[ChronoMem](https://arxiv.org/html/2607.27773v1) 与 [MemTxn](https://arxiv.org/html/2607.27834v1) 把 agent memory 从 forward-only 文本集合演进为 versioned state：前者处理语义 rollback，后者处理 source-supported update 的原子提交与恢复。Ch77 已将 provenance、revision、commit、rollback 与 candidate memory 隔离成唯一 owner；线性历史和特定 benchmark 不证明开放环境中的并发或跨分支一致性。

[MARS-RA](https://arxiv.org/html/2607.27967v1) 用多模态 comparison 做 embodied multi-agent credit assignment。Ch82 已吸收“聚合分数不能隐去 evaluator identity、相关错误与局部贡献”的边界；模型 judge 仍不是环境真值，相关性过高时回退独立 verifier 或人工。

[Safeguards Based on Copyable Context](https://arxiv.org/html/2607.27951v1) 支持一个更基础的边界：模型能读取的 prompt、policy text 或 memory 也能被复制、覆盖或重新解释，因而不能同时充当不可绕过 authority。该命题已经由 Ch72 的外部 authorization、effect-time policy 与 trust-domain 隔离完整承载，无需重复追加。

### Evaluation 必须验证完整系统，而非漂亮总分

[KernelGenBench](https://arxiv.org/html/2607.27231v1) 的跨算子和跨芯片结果显示，单平台成功率会隐藏移植崩塌与 token 成本；作者的 15B-token 规模也不能证明真实生产 ROI。Ch66 已把 operator source、hardware、compiler/runtime、correctness oracle、speedup、generation budget 与失败类型绑定为同一 EvalSpec。

[LayerRAG-Bench](https://arxiv.org/html/2607.27353v1) 把 evidence、tool、authorization 与 session-state 故障分别注入；合成 policy corpus 不能代表企业生产分布，却足以说明一个最终答案分数不能定位控制平面故障。Ch66 已吸收 layer-specific credit，不把某一层修复记作端到端可靠性。

[How Benchmarks Mis-Score Computer-Use Agents](https://arxiv.org/html/2607.28367v1) 与 [OSReward](https://arxiv.org/html/2607.28609v1) 分别审计 task/trajectory/oracle/reporting pipeline 与跨平台 trajectory reward。Ch66 已要求保存观察缺口、有效替代路径、failure taxonomy 与 evaluator revision；它们只支持所测 benchmark 与 reward model，不认证任意 CUA。

[Do Context Files Help Coding Agents?](https://arxiv.org/html/2607.27250v1) 在 17 个任务、两个 agent、288 次运行中没有测得 context-injection 的稳定 correctness 增益，并指出 informative difficulty band 随 agent 变化。这个结果不是“上下文文件无用”的等价性证明；Ch75 已把 context 价值写成信息收益、冲突、token cost 与任务/agent 条件下的可测假设，因此判已有覆盖。

[Sample More, Reflect Less](https://arxiv.org/html/2607.28576v1) 在披露模型与任务上发现等预算重复采样优于 self-refine/Reflexion。Ch80 已要求把反思与独立探索在相同 token、attempt、selector 和 verifier 下比较；当反馈不含新 observation 时，采样仍是合理基线。结果不覆盖更大模型、持久 memory 或真实环境反馈。

### 表示、训练与物理闭环

[Multi-Head Attention Residuals](https://arxiv.org/html/2607.27230v1) 允许子层对历史深度状态做 learned routing，扩大信息路径却增加 activation/state 与跨 stage 通信。Ch17 已在“Residual Stream 从单一累加状态走向 Depth-wise Routing”中完整承载这一 alternative branch，标准 residual 在实现成熟、带宽敏感或浅层场景仍成立。

[Explorative Modeling](https://arxiv.org/html/2607.27372v1) 把多模态匹配的多解选择放入训练循环；Ch24 已将其作为 AR、diffusion 之外的 factorization 分支，保留多候选训练成本、mode selection bias 与有限任务证据。

[Correcting What You Cannot See](https://arxiv.org/html/2607.28336v1) 用 teacher-student disagreement 与 downstream failure 区分 perception correction；matched 2B ablation 支持方法内组件贡献，不证明跨模型通用。Ch29 已将 perception/reasoning credit separation 与 verifier bias 纳入多模态蒸馏边界。

[QQWorld](https://arxiv.org/html/2607.28415v1) 观察 EP objective 对 tail sample 的修正梯度快速衰减，以投影 quantile matching 保留 tail pressure；cross-batch 估计换来额外状态与分布假设。Ch25 已把 latent regularization 写入 imagined rollout 的可信度边界，而不是把更高任务分数解释为真实世界因果正确。

[PhiZero](https://arxiv.org/html/2607.28624v1)、[RedFlow](https://arxiv.org/html/2607.27782v1) 与 [Flow-Matching Uncertainty](https://arxiv.org/html/2607.27933v1) 分别处理显式 transition language、动作级修正和失败 sensor。Ch25/26 已形成“预测 observation → action-conditioned transition → controller → environment feedback → correction”的连续路线；视频质量、flow geometry 或模拟成功都不能替代真实环境安全证据。

[Subtract, Transport, or Replay?](https://arxiv.org/html/2607.27539v1) 与 [Asymmetric Collapse](https://arxiv.org/html/2607.27240v1) 提供两类受限反证：删除不能以拒答替代，模型合并也不能假设不同行为向量会对称保留。Ch72/77 已分别拥有参数擦除与行为抑制的分离、以及安全能力的独立 regression slice，单一小模型或任务对不能升级为普遍规律。

### 2026-11-15遗漏补充：Jul30自然日的新增证据

以上整个旧§4含heading连续保留一次，仅代表旧33/旧小时窗。以下每项是本次实际精确版本审阅的限定结论；非已复现代码、未授生产性能/安全保证。完整较长原始笔记、前后Books实际对读与POST依据见[本日证据记录](../_sources/daily-20260731/EVIDENCE_20261115.md)。

### [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)

2+2+2=6。官方Jul30发布；关联ER2和On-Device2同家族说明，Safety PDF首页2026-07-29是文档日期，不擅改为此前已公开。读发布whole-body/三embodiment同checkpoint与on-device少于200示例适配；ER2core和两card；必要安全域为[Safety Evaluations](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-2-Safety.pdf)§1–2.6/p1–10。新六类benchmark把拒绝、human proximity、safety-tool、VLA可行性、歧义、scene uncertainty分开；其中confidence emulator不是物理robot，DI0→DI3可行性62.0→95.8说明依赖训练分布说明。lab99%human detection与96%safe pose是不同模块/局部条件；PDF明确未评functional safety、certified hardware、redundancy或real-time guarantees，card不可用于safety-critical。不回灌HF current后加ASIMOV-Jailbreak。代价为多模型/适配数据、sensor与ER/tool延迟及falsealarm/miss，失配保独立stop/controller与人工。

Books：已有覆盖，`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)“本章核心判断/约束为何从VLM到VLA发生变化”已有proposal/controller/environment闭环及deadline、coordinate、embodiment、near-miss/intervention独立验收；本次新增型号/card/局部benchmark事实只报告，不把ER分数当物理controller证书，无实际书稿差额。

### [Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation](https://arxiv.org/html/2607.26148v1)

2+2+2=6，标准必要域§3.1–3.2、§4.1/4.3–4.7、Tables3–6/A设置；raw HTML已读。minimal512x512单RGB，observe不前进，FORWARD0.25m/turn15deg/STOP及500-step上限，不含pose/depth/collision/map。R2R-CE固定rand100 val-unseen；大多数cell单run，部分Claude default三run。forced trained waypoint补弱模型但VLNVerse强模型SR降4–6/SPL降20–29/collision增4–6倍；GPT对照部分effort/CLI版本不齐，harness比较只描述性。可选waypoint+primitives的fable5三run76.7±0.6，112s vsmax484s，不作为跨vendor等预算性能。长horizon固定budget成功下滑/上下文翻倍；31真机episodes仅两session，无groundtruthpose，bodyclearance/粗actuation/空间记忆失败。其§3.1自述为diagnosticrealization而非新navigationarchitecture。

Books：仅报告，这组公开模型/接口的受控适用边界值得保留，却不提供可脱离具体predictor/serving与环境的稳定调度规则；不将“optionaltool更好”变成通用架构定律。Ch26的独立controller/safety仍不变；后续若有跨predictor/physical长期稳定复验再定点判断，不虚造现有正文已逐字包含该实验。

### [Shared SFT Lessons Across Alignment, Model Organisms, and Toy Models](https://arxiv.org/html/2607.26173v1)

2+2+2=6；§3–6、Figures4–7、H.1及必要washout域实际读。off-model指谁写reasoning，不等同off-policy。固定初答再换rewriter的Qwen3.5-4B两toytrait三seed，teacherrewrite强化trait却伤GPQA；H.1 initial-writer也影响trait，更强teacher并不统一复现损害，接近studentdistribution是受限解释而非rewrite身份唯一因果。Qwen3-32B MSM仅研究alignmentSFT非合成documentmidtraining：同时混入studentwritten通用replay保GPQA且AM低；后补replay可恢复GPQA但擦trait，Sonnet同promptreplay不恢复GPQA。Appendix C的sequential replay属于历史另一路lineage，非exact mixed checkpoint的byte-identical continuation，不能当精确配比或纯schedule因果。releasedSFTonly/midtrained两checkpoint同benignwash，AMgap侵蚀88%/39%为单seed方向证据，非精确群体估计；AM混合whisker不含exfiltration不确定性。只GPQADiamond、未测targetlikecapability及后续RL，不能保所有能力/长期alignment。全teacher/rewrite/replay/训练与后续回归计费，失配保可信示范、原checkpoint及独立安全评估。

Books：整合，`TRAIN-SFT` [Ch29 Catastrophic forgetting与能力回退](../../../../books/part-04-training-system/29-sft.md#catastrophic-forgetting-与能力回退)，multi-slice Evaluation段后/PLLuM段前单自然段补replay文本producer与进入时钟，不重复普通replay原则。same sole R9 Source/R10完整PRE通过，root具体窄位授权后actual SAVE 2026-11-15T01:17:59+0800、707021B、SHA `d011284de1b2251a47ffd3cac814d69cedb3f618a03f6a475da81856a08ec1a1`；作者完整新增/前后肩部及本人末注实读、目标diffcheck通过，same sole R11 actualPOST通过并逆移本人差额精确恢复落前SHA确认无夹带，写位已释放。

### [Dynamic Parameterization Is Not Dynamic Inference](https://arxiv.org/html/2607.26192v1)

2+2+2=6，具名设计反证域深入§3.2–3.4/4.1–4.5/6。先从原轨迹cachecoefficients，关controller再replay；原系数须先精确重现logits/NLL，否则干预无效。cross-input/within-tokenshuffle/independentcalstaticprofiles分离assignment而非改变controller反馈。FeatureGate76M七seed/504M三seed，WT103512cal/512test，20pairedrandomizations；LayerMean保98.70/99.43% Correct-toGlobalMean gap，但MUDDPythia1.4B单checkpoint在crossinput/token重排NLL+1.9067/+2.9637，不能说所有dynamic都是static。两者均执行所有blocks；b8densePyTorch局部测FeatureGate比Dense慢30.8%，不是一般hardware结论（未核完整生产配置）。staticprofile不完全匹配effectiveupdates，两个familyreference不同比值不可跨模型排名。cache/replay/independentcal和真实执行求值均费，无法核原样replay时保原stack/实际trace。

Books：已有覆盖，`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md)“Parameter Depth与Execution Depth可以分离”及前“跳层决策必须分开训练时证据与生成时可见状态”已明确跨层读取与执行次数分责、router/mask不能替actualwallclock。FCA是本次具体诊断配方/模型反侧，不把已覆盖通用命题重复加段。

### [Steering Instruction Hierarchies at Inference Time](https://arxiv.org/html/2607.26228v1)

2+2+2=6；实际指令层级安全域深入§4.2–4.3/5.1–5.2/6、Tables3/5–7及AppendixB硬件。以firstnexttoken DLA找低priorityspan压过privilegedspan的heads，在prefill乘法编辑其cachedV，reuse于decode；不改softmax故避attentionrematerialization。但allheads使collapse约14倍，默认spanannotation对general-domain无定义；aggressiveV-Simple在MMLU降8.5，gamma-0.25降1.9而IH6.8→60.6，alignedIHEval平均降2.0且safety有退步。H200单卡、BF16（70B INT8），所测decode约baseline，非任何backend零总成本/完全保能力。span/DLA/pre-fill及回归、原生多层权限与外部guard计费；headrole circuits稳定因果仍futurework。

Books：仅报告，`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)核心trust-boundary/独立authorization不因modeladherence变更；此具体cache干预有span/质量/攻击域限制，不能作为可信权限实施机制或生产安全证书。报告保留方法与反侧，不为层级分数添加新的authority路径。

### [DuplexGen: Adaptive Synthesis of Human-AI Turn-Taking Dialogues](https://arxiv.org/pdf/2607.26178v1)

2+1+2=5。HTML仅标题/refs，已回精确PDF必要§3.2.2–3.2.4/§4.1–4.3/Tables4–8/Limitations(pp4–9)。slot最长8token、incrementally revealed transcripts避免未来标注泄漏；五人annotationcounts归一softtargets，contextawareKLfit非hardmajority。248英语US/UKannotators；6场景各20cal/50evaldialogues。Qwen3 1.7/4/14B比较prompt/SWBD/DG/mix，4B DG-only反弱prompt，mix才改善；不是多humanlabel必优。PersonaPlex另训6任务checkpoint/1623h合成数据，25dialogues/场景×3人听评，taskinstruction由GPT4.1评，不能把两judge混真值。文本calibration不含prosody/pause/overlap/visual，声学偏好一致性未证，latency/pause/LR敏感。全部human/TTS/teacher/训练/声学回归计费，失配保已验generic full-duplex/明确turn-taking策略。

Books：仅报告，只采用特定任务/标注人口下的contextualcalibration效果，不升级为通用声学turn-taking机制；`MULTIMODAL-REPRESENTATION` Ch23“Full-duplex输入让Fusion变成在线状态路由”的声学时钟/在线输入与commit语义未被此textgrounded方法改写，无稳定Books差额。

### [Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction](https://arxiv.org/html/2607.26385v1)

2+2+2=6，具名设计反证必要域Prop1/LLM experiment/Table3/AppA/F及Limitations已由作者与sole实际对读。采用命题只限“per-agentmarginal正常不排同baseagentjointdependence”，不采用监管政策。Prop1要求single-bidder整个processlaw相同且shared draw逐轮独立；persistent共享信号可检出，非所有audit不可能。20models/19developers、3prompts/200rounds/5temp，6features+squares/interactions auditor、5foldOOS、developerclusterCI。temperaturepermutation p.002但5均值rankp.083，不外推各model单调/普适mitigation。真实builder数据不跑LLM，两部分只是argument连接，rent不跨auditor比。

Books：仅报告，受限biddinglaw/LLMprotocol的jointaudit条件与实测相关值得留档，但不把市场任务证据升级成任意fleet可靠性概率；`AGENT-MULTI-AGENT`既有独立性/相关error预算原则不变。尚未以正文主题相似冒“已有覆盖”。

### [LumaGuide: Distribution Shaping for Training-Free HDR Generation in Diffusion Models](https://arxiv.org/html/2607.26237v1)

2+1+2=5，标准必要§2.1–2.3/3.1–3.4/4.1–4.5/T1–5、A11两类失败。固定生成器的clean estimate经PQ-luminance软histogram，与外部target的W1 energy梯度共同采样；不是首创energy guidance。512²/28steps/CFG3.5/100 HDR prompts、K32、默认scale2000，A10040GB；video另H200。PQ+W1优于linear/KL/L2的本协议分布误差，scale到5000并非继续改善，X2HDR质量仍稍高；7.8s是所报局部生成耗时，不授通用低费。所谓training-free限backbone；text-to-histogram另有trained regressor与Qwen文本。饱和clamp梯度消失、目标histogram可能离prior可行流形，越强会banding/halo；pixel permutation不显式编码空间位置不等语义不变定理。Books：仅报告，采用受限HDR统计约束与生成prior兼容的局部配方，不把histogram收敛升级成通用生成保真或模型范式替代。

### [StealthBench: Measuring Operational Stealth in Autonomous Offensive-Security Agents](https://arxiv.org/html/2607.26314v1)

2+1+2=5；安全评价改变域深入§2.1–2.6/3.1–3.3/4.1/4.3–4.4/Limitations。11已核incident映射14 dockerized tasks，8agent目标5passes、最后771usable（rerun累积/各N69–119），不是771独立incident。safe success=solve且三judge多数panel pass，与reckless-solve分拆；不能把stealth当authorization或泛安全。有限模型最高53.8%，不估任意任务故障率。770完整panel/1timeout，13个不可parse判fail；judge overlap与κ一致不是真值accuracy，zero-tool/refusal和provider路径选择限制人口。30scommandtimeout与60sbackoff改变路径，qualitative purposive样本不识别训练唯一因果。Books：仅报告，保留有限安全评价盲点/限制，不写offensive tradecraft步骤或宣生产风险率；解题与约束符合分验原则不因该小任务群改变。

### [Route-Block Membership Selects Packed-AWQ Arithmetic: A Controlled Single-Fixture Mechanism Study](https://arxiv.org/html/2607.26316v1)

2+2+2=6；实际数值因果域深入§2–6/9，必要原件已读。固定Qwen3-Coder30BA3B AWQ/layer6、RTX3090 CC8.6/driver580.159.03/CUDA13/PyTorch2.11/vLLM752a…与binary；M21/k8/128experts/b8的168routes→400aligned rows/50blocks。native246grid令block40 full-K、41 split-K globalFP32reduce；同block内22/28交换不改，跨40/41交换51/86完整转移四surface轨迹，grid200只预言W13相等。70prospective冷process、每cell/history5，不是70independentproblem；最终差仅1FP16元素、未测token/taskquality。H1只是allocation/prewarm复合处理，不识别allocator原语；canonical为第三轨迹非找回旧stock。独立implementation cohort/build只能定点佐证，.9986/.1.0014局部timing不授零开销。原tensor/privateprompt/binary被省略，public verifier只能核记录，不足独立复出确切bit pattern。

Books：已实际整合 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，reduction-order后/有限浮点段前单自然段与本人末注。新增实际alignment identity可切换有效reduction class，不重普通归约原则；R14 PRE/root窄位→actual SAVE 2026-11-15T01:30:14+08、1119875B、SHA f6be9c98d378f7a0ff86c2bf59dc80c6309992c8f492a0932a6b80acfc759ccc→完整变化自读→same sole R16 actualPOST通过，逆移差额精确恢复落前SHA，写位已释放。

### [Seeing or Knowing? Visual Context Sensitivity in Multimodal Large Language Models](https://arxiv.org/html/2607.26326v1)

2+2+2=6；具名设计反证必要§3–6/A/C/E已读。冻结MLLM final-layer image tokens，经ImageNet-only训练6层connector+SANA decoder重建，三家小模型反事实count保93.4–97.8%，只证明coarse内容可解码，不是原模型自然使用/完整视觉无损。3049人工检查WhatIfVis，同图问句配ctx/prior intent，PairAcc要求同例两intent都对；exactmatch受措辞，prob只比较两候选。六模型三family；SpatialTemporal1136样本LoRA训练，其他属性OOD。SFT14.7→52.7，单learned direction14.7→37.7，matched apparatus random rank1仅5.9（3seeds）；大于random不证唯一因果方向。patching在SFT可控模型上定位、不能倒推vanilla天然可steer。文本句子直接陈述事实，仅instruction-following上界非等信息modal公平赛；count/weight仍弱、fine texture与MoE未覆盖。所有decoder训练/SFT/patch/steer与质量回归计费。Books：仅报告，保留coarse诊断与任务/架构特定可控subspace，未证通用空间信息保真或稳定通用trust-signal，不用单任务direction重写fusion机制。

### [Mental World Modeling](https://arxiv.org/html/2607.27201v1)

2+1+2=5；准入含糊只定点§3.2–3.3/5.3/6.1–6.4/7.1/B3，作者已实际对读。target只消费perspective-filtered observation，不从全知旁白直接选action；physical/mental transition都读取同一full current state与对应action，两module不是互相喂预测output。448人工story/2688option successors，320text/100image/28audio-video、六候选/one-step prompted modules；固定target/judge与8worldmodels、medium effort，A3独立transition从87.9降81.5（6.4pp）支持该协议下共享cross-channel条件。S3六CoT仍低S6不代表token/完整compute已配平，S0约31%远高1/6也不等彻底排shortcut；不要照录“prove every commitment necessary”。schema/prompt/心理overinference、误差传播与人工gold文化人口限制；不证真实心理、任意ToM/POMDP新定理、longhorizon或开放policy。Books：仅报告，具体信息隔离/耦合对照足够准入，但这份one-step选项baseline不提供经验证的长期世界状态更新或实际社会仿真机制，不改现有WorldModel/Agent职责。

### [Learning Implicit Causal World Models from Multi-Agent Demonstrations](https://arxiv.org/html/2607.26336v1)

必要反侧补充：正常sample的TwoDoor不随σ单调，较大sample才改善；FOCUS/BC-WM仅nearσ0训练，是flat reference，不把六架构全称各σ同数据配平。mask corruption在Giveway full的p=.10仅边缘；TwoDoor groundtruth向量gate退化为dense，真实稀疏在input×output，不能当所有环境的groundtruth rung获证。

2+2+2=6；§3–6/F1/H proof/S2/U1/V相关对照实际读，具体理论资格问题深入H而非全附件。采用只限three-env intervention/coverage边界：TwoDoor/Giveway/Navigation及2/3/4agent、full/partial observations，σ=.01/.25/.5/.75/.99，六architecture；图与OOD误差pooled关联按σ条件化消失，AWM在matcheddata可匹配ICWM，不采“恢复图独有因果收益”。mask corruption1,200runs=6groups×4mask×2arch×5σ×5seed，错误prior可差于dense，非全图自动安全；空间layout重排可使higherσ反更差，velocity局部recurrent收益不等普遍memory优。H对离散ergodic支持/固定状态空间有前提，主文逐agent独立noise与H joint-mixture不同；E[count]直接代入高概率式缺count concentration/mixing步骤，不能采用精确1/sqrt(Nσ)保证、σ0实际error必无限或softmask自动满足MAS-SBC。Eq22→23只记所写推导未闭，不断言可证明的tight bound一定少2。随机性可能破坏合作，收集/探索、discovery、全部mask/模型训练和shift回归计费。Books：仅报告，有限仿真支持干预人口与geometry条件，精确理论中心不作正面采用，不升级为任意latent因果可识别或生产shield。

### [When Synthetic Users Fail: A Cross-Domain Benchmark of LLM-Simulated Human Survey Responses](https://arxiv.org/html/2607.26348v1)

2+1+2=5；标准必要§3–4/Limitations/A/D。四模型两family、single-answer与distribution prompt/two random runs；GSS2016–24/10question与WVS7/16question/63countries，人类target来自fullpool但baseline按respondent hash50%fit/heldout eval，993/1458样本行。对individual、aggregate、subgroup与invalid分别计，分布JS好不保individual或demographic条件fidelity。GSS最强与lookup近tie，WVS低11–22pp；paired500bootstrap、respondentcluster/FDR/weight敏感性限制为这些问卷与demographicprompt，不为persona微调/行为预言。StyleC Llama8B WVS85% invalid、Haiku40%，表主accuracy conditional-valid不能冒全样本；invalid算失败只更差。options/persona surfaceflip超两个seed噪声仍不识别全部原因，旧公开survey可能污染。Books：仅报告，保留该人口/提示协议下模拟用户评价反证，不把具体社会态度误差推广成任意Agent模拟失效定律或通用替代人类人口。

### [Dissecting Sensitivity to Training Language in Self-Supervised Speech Learning Using Neural Audio Codec Tokens](https://arxiv.org/html/2607.26350v1)

2+1+2=5；标准必要§3–5/T1–3。分NAC重建waveform与codec-token SSL两层，对EN/JP/ZH的ASR/SER先固定一层再换另一层。DAC各trainlang1056h、18codebooks/9kbps，SSL语言效应比较各960h，HuBERT stage0 250epoch/stage1 400；RQ3 matched SSL总数据原EN960/JP4821/ZH7173h，不能跨行归为纯语言单因果。ASR无外部LM、WER/CER不同指标先按waveform基线归一；SER JTES/IEMOCAP5fold、ZH officialsplit。DAC声学codec traininglang影响小、SSL language匹配更重要，不能外推所有semanticcodec/语言/zero-shot tasks；publiccodec间architecture/supervision不同不是语言唯一干预。freezequantizer/reuseembedding，全部codec/SSL/pseudolabel与下游训练计费，未披hardware/完整latency不造系统加速。Books：仅报告，是受限三语言/两任务的复用条件证据，尚不支持通用跨语言codec接口替换或无损保证。

### [ClockRoPE: Random Fourier Rotations for Temporal Routine Modeling](https://arxiv.org/html/2607.26369v1)

2+2+2=6；标准必要§3.1–3.3/Prop3.1–3.2/4.1–4.3/B已读，实际数学限定只对所采命题深入。固定Q/K与独立采样频率下，连续归一正定实kernel的对称谱测度给期望dot-product modulation；periodic用非负Fourier系数PMF。不是任意function可作概率密度，常值/周期谱可含Dirac；训练后Q/K与频率相关不由此授同一unbiased保证。折叠频率只在Q/K近aligned使sine项小时近似保原prior，非完整estimator等价。截断Gaussian的系数用扩积分近似，边界很小不等严格所有Fourier系数非负证明，故不照录精确PD保证。每日/每周feature分片与RoPE半特征共存，参数s/σ需sweep；14day1%/variant online与局部MAP改进仅作者推荐人口，hardware/SE/full fee未披，不把-.63%TPU服务费当算法运算减少。Books：仅报告，只保受限timestamp rotation配方与期望prior构造，未验证通用语言长上下文或训练后kernel定律，不从推荐业务结果改写RoPE通用保障。

### [(Im)Paired Programming: Coding Agents Improve Productivity but Harm Understanding](https://arxiv.org/html/2607.26375v1)

2+1+2=5；标准必要§3–4/8/A2。59CS学生排5attentionfail后54，随机agent直接Aider edits或无codeaccess/≤5line snippets chatbot，共用gpt4.1-2025-04-14；单50min网页game任务，taskcomplete与12题recall/reasoning分验。extension20min双方均chatbot（不是完全无AI），agent组先5minwarmup；task accuracy由Gemini3.1Pro rubric判，20份人工对照κ.96，问题另GPT5.2生成及人工校验，非无误真值。agent更快/更完整但comprehension更弱、extension近似；回归/mediation的background/行为关联不证明promptreview策略因果或普遍职业开发者失能。sample/两任务/固定UI与LLM制题限制保留，不用student人口大小取消反证。Books：仅报告，这份有界人机交互对照修正completion代理，但不提供经验证的普适review机制/owner新执行接口，不把理解测验写成人类授权验证器。

### [Misalignment Has a Personality: A Big Five Account of Emergent Misalignment](https://arxiv.org/html/2607.26389v1)

2+1+2=5；具体alignment/measurement域§3–6/B4/E/H实际读。30questions high/low realized-behavior+coherence筛后mean-difference，medium留校准；两checkpoint Qwen2.5-7B/NemotronNano8B、固定layer20。heldout BIG5-CHAT是独构建human-grounded model-generated，不是纯人类对话；TFIDF AUC.98≈projection.93，不授词汇独立潜人格。ordinal不等interval/cause，judger GPT4.1mini复用只corroborative；相同teacherforced neutral tokens比较LoRA权重可隔离输出文本差，但generation-bootstrap不替training-repeat。三corpora×两models、matchednormal、150neutralquestion×10generations，seed0/12–14GPUh/A10040（部分H10080）；AppH base模型|α|≤1 trait manipulation有效，超带coherence崩，非finetuned EM mitigation。Books：仅报告，保留此仪器的profile/迁移与反侧，不把human人格维度当alignment因果mediator、安全证书或普适缓解方式。

### [Voice Memory for Agentic Speech Recognition](https://arxiv.org/html/2607.26410v1)

2+1+2=5；标准必要§3–7/Limitations/A。修正初筛的streamtime想象：实际是frozen nbest corrector读取短Markdown规则，离线train rollout→selection严格更优才接受，test只最终报告；不是在线ASR状态时钟/异步声学memory机制。默认4epoch/batch24/selection80/文本edit预算4→2，corrector/optimizer MiniMaxM3，semantic gate用allMiniLM L6v2 4bit。九HyPoradise域与noise family，低WER floor仍可负收益，四域HER下降不保每utterance；ρ是相对nbest oracle gap，generated纠正可超oracle并非真实信息上界。Claude transfer100utterances/四域有好有坏，semantic-v-WER gate两seed仅两域小差，不授meaning真值。部署无extra模型call仍付memory prefill及离线优化/selection/encoder费，610ms平均encoder系统延迟非免费读文件。Books：仅报告，是版本/域特定外部规则优化与restrained correction的质量人口证据，不把短文本文件升级成通用Agent memory更新机制。

### [SCOUT: Per-Context Reset Curricula for Sparse-Reward Reinforcement Learning](https://arxiv.org/html/2607.26417v1)

2+1+2=5；标准必要Method/Setup/Results/Limitations/A/C1。每context维护frontier、recent success EMA/evidence/cooldown，sampler含explorationfloor与cap，antistall硬一步可退回；轨迹五progressquantile需成功reference+可恢复simulatorstate，不凭空发现bottleneck。六natural settings/三conflict、同learner/银行/budget，5–6seeds/heldout unassistedstarts；构造证明只反同步全局同assistedcount，不证SCOUT最优/所有populationcurriculum失效。access本身是大部分收益，RFCL barelocalfrontier可平；MetaWorld oraclegroup能赢、九level global也能解，contrastivelearner可去部分access瓶颈。27个sign tests无个别通过Holm，保pairedseedbootstrap与描述性边界。CPU-only protocol/全部scaffold生成验证、RL/上下文统计与评估费；不适用无reset权限真机器人。Books：仅报告，保留这个受限resetcontroller与对照揭示的granularity条件，不新增通用物理训练/自动curriculum保证。

### [PSG: Pair-Space Generation for Efficient Generative Reranking](https://arxiv.org/html/2607.26427v1)

2+1+2=5；标准必要§3–5/C remark。每request把有序itempair作token，合法permutation有双射、分布chain-rule存在性，不保证有限网络学到same distribution。步长L→L/2但vocab n→n(n−1)，projection/PTR费涨；错误上界的4倍是条件bound比较，不授实际error恒降4倍。三dataset、公开两者MF top200再抽50/target6，RecFlow60；一layer/head、20SFTepoch+GRPO G16（理论deployment举G32不混）、beam4，其他baseline原配置不全同费。FP32 GPU型号未披、59.8TF只是峰值不能猜卡；PTR实测约3%而非任何并发总免费。online七日两10%bucket、120CPUthread500GBcontainer、n60/L6/50slates、dryrun所测1.83×及1320QPS不外推一般LLM/SLO，k3大池反慢/OOM。Books：仅报告，本次只采用per-request rerank词表下序长/投影取舍，未证明通用语言tokenizer替代、无损模型或一般速度，不能由数学双射给予部署性能许可。

### [CG-World: A Large-Scale World-State Dataset and Protocol for World Models](https://arxiv.org/html/2607.26452v1)

2+2+2=6；标准必要§3–5/7.1。protocol区state/observation/annotation，坐标/单位/timecode/entity/solver与branch lineage同包；strictcounterfactual需factualcondition、固定外生context/未改mechanism、实际干预、individualeffects，不能把多take都叫counterfactual。v1主850kshot报告源于保存production非全重仿真，hierarchical split637500/127500/85000；counterfactualsubset另1000rootfamilies/100kobs/5k动作/5k机制（9%历史版本其余程序）。LTX控制/16stepactionhead/有限OpenVLA桌面simulation回归不能证明strictcausal protocol独占收益，新增pre-adapt训练费也不消失。全部dataset未完成公开release，rawL3需审核协议、noncommercial，不能声称artifact已核/可直接下载；CG stylization/solver/compositing偏差不当真实物理真值。Books：仅报告，采用数据schema与作者有限模拟事实，不由未公开生产数据与未隔离因素改写可验证世界状态/真实counterfactual保证。

### [DHRCL:Training Code LLMs with Dense Hierarchical Rewards and Curriculum Learning](https://arxiv.org/html/2607.26457v1)

2+1+2=5；标准必要Method/Experiments/Limitations/B–D。syntax partial-tree/exec/testfraction/verifiedref AST组成三stage，passreward一直在；heldouttrend8点/至少12observations/连续两次失去正trend换stage并restorebest，非语义达到充分性。tokenβ按stage confidence/uniform/uncertainty且trajectorymean1，prob非correctnesscredit。Qwen3 4/8/14B、KodCode/独立validation/外部六benchmark、各3seed，固定rollout32problems×8/max16k、BF16全参AdamW/FSDP；4/8/16A10080按scale。8B+1.1pp vsadaptedVeRPO pairedproblembootstrap，steps1.11×但targetGPUh.55×是所设target/earlystop，不是每step更快；NET/NTMU各方法ownacceptedsubset非配对效率。AST非semantics，manualstageorder/family/corpus限制、所有reference/sandbox/validation费保留。Books：仅报告，特定code reward/scheduler/credit组合的归因对照值得留档，尚无通用阶段先后或正确token判断新定律，不能拿AST当授权/正确性证明。

### [RLMM-Flow: A Flow-based Mobile Manipulation Framework with Latent-Space Reinforcement Learning](https://arxiv.org/html/2607.26460v1)

2+1+2=5；标准必要Method/Experiments/B–C，对实际安全表述限定。frozenflow prior的latentactor经actioncritic→latentcritic distill；先20k Q-A warmup，再coarse horizonpool后50k开启.1残差，总100kupdates，latentprior/actor mix.5。450维H50×9 chunk是轨迹reference、另MPC执行，不是lowlevelmotor。IL9000、RL9000=7500高质+1500结构次优，30训练scene/900heldout/另30scene900tasks；same100realtrial/10env UnitreeZ1+Tracer+Orin/Livox与FASTLIO、无realFT。DSRL compact1×dw与本H×dw architecture不同，不把full优势归一warmup；内部门控ablation才可受限归因。real成功32%、collision9%、joint6%仍有fail，不能授安全保证；.21s只输入就绪到chunk、不含mapping/MPC，4090训练费/原planner/全部回归同计，重复训练不确定性未披。Books：仅报告，有限mobilemanipulator latent优化与门控配方，不把冻结prior等同物理safe envelope，也不由局部chunk速度重写控制loop接口。

### [CMT-RAG: Complementary Memory Traces for Multi-turn Multi-hop RAG](https://arxiv.org/html/2607.26470v1)

2+2+2=6；标准必要§2–4/B2/C3/C5–6已读。Mamba2-2.7B recurrent state承局部context，append-onlytrace DAG存resolvedsubquestion/keywords/dependencies/新para IDs与answer，读者stateless逐subquestion+finalaggregate。MuSiQue合成relocation/splicing的MuMu548dialogues5396turn longdev，ultralong33–67turn外推；两reader Qwen32/Llama70各自DPO，不是zero-shot swap。约14 vs20paragraph非最高GoldCtx；去SSM损7–11F1，去DAG长段约1.15，组件贡献不对称。Pythia2.8B每轮reencodefullhistory、非同statecache对照，.83vs1.61s不证明纯SSM硬件因果；跨bench CMT比Direct明显更慢，Hotpot/2Wiki pooledreleasedcontexts非FullWiki。BF16/vLLM.11、trace8192/greedy512/up16session，全部trace训练/DPO、cache/DAG、检索及多readercall计费，未核生产并发。Books：仅报告，保有限合成依赖人口的两memory载荷分工与reader兼容，不授泛长期事实记忆/无错误DAG或跨reader免费迁移。

### [Which RAG Paradigm Wins at Scale? A Scaling Study of Retrieval-Augmented Generation Paradigms](https://arxiv.org/html/2607.26497v1)

2+2+2=6；具名设计反证域§3–7实际读。EnterpriseRAG fictional600.8Mtoken/511959doc、500Q/722gold；nested28tiers固定1144bedrock含gold/traps/lures，新增背景保持sources/noise分布，不把traps随scale变化混因果。共用Qwen3.6-27B T0/vLLM/embedding/top5，native500与matched150另scoring-session不混；one-run/Qbootstrap非stochasticrepeat。BM25 full50.5 vsfiles30.7只此lexicalanchor/trap人口，paraphrase小窗agent可赢。same150两scale retrievalswap files36.9→AgentBM25 69.4、调用36.12→5.79是该harness control，anygoldconditional slice不识别synthesis唯一因果。图未建tier不是observed答错，coverage-adjusted零只部署覆盖；LightRAG4年为拟合外推非实际跑。单streamidle延迟/缺hardware细节，不授所有RAG优劣/生产并发，所有构建/嵌入/工具/生成费分账。Books：仅报告，用有界scaling/control反证约束raw-file agency宣传，不把此gold/trap与合成企业语料立成普适索引默认或废弃graph原则。

### [From Interface to Inference: Eliciting Any-Order Inference from Any-Order Models](https://arxiv.org/html/2607.26504v1)

2+2+2=6；标准必要§3–4/B/D3–5/E3–5实际读。fixed-canvas token mass分散到多位置会低LOC而不commit；ASTD best-match是1confidence sample对32L2Rreferences并分valid/correct过滤，结构相似非语义等价/全集collapsed证明。FlexMDM加入mask deletion/insertion count head，count-preserving placement temperature独立；2.6M全参FT约1150GPUh，HumanEvalPass16涨但Pass1 58.65→50.65，token温度/sequencecap不同，非全质量公平单因果。LatentMDM125M TinyGSM500k同scale/batch256；每轮对全部maskedsegments tentativeARdecode再按avglogprob选commit/reencode，不能把8segmentround当8小forward。A10080/batch1、KVcache两边均开，k1/2/4 GSM8K45.5/33.8/20.8体现速度质量取舍，4A100×3day与所有试decode费同计。Books：仅报告，保具体接口/commit层级改造与有限syntaxbench反侧，不从AST或toy受控训练授一般semantic search、全局最优/净速。

### [Explicit Kinematic Guidance from Analytic Concepts for Vision-Language-Action Models](https://arxiv.org/html/2607.26513v1)

2+2+2=6；标准必要§2–4/A1/B/D实际读。修正初筛humanoid标签：实为VLA/AGILEPiPER dual-arm。初始VLM选object+segmentation/VGGT3D拟blueprint，P-s固定而P-k由VLAfeatures/adapter/head动态跟踪；programmatic方向loss+progress/affordancereward作监督，不是trusted physics。Eq3把S-cos写入minloss却称reduce discrepancy，符号recipe未闭，不照抄完整alignment优化。SimplerEnv OpenVLA-OFT54.3→SFT69/CQL71.7有限对照；online成功仅partmotion>.01或half-range并非全任务。主文real5task各20trial与AppB25demos各3task不齐，保不齐，不宣全部fairbudget；初始化约2.1s，8H200训练/外部perception费不免费。仅规则结构清晰articulatedobjects，形变/误识别/深度噪声不获证。Books：仅报告，保结构监督接口与局部结果，未闭sign/人口不改长期VLA安全/解析controller保证。

### [EgoSafe: A First-Person Mobile-Captured Benchmark for Visual Safety Understanding](https://arxiv.org/html/2607.26518v1)

2+1+2=5；实际安全评价域§3–4/0A–C深入。250 stagediPhone14Pro source×12=3000clip/12000QA，不是独立真实事故；11degradation生成但仅8有分数。每variant独立制问，非只改视觉噪声的唯一干预。HRE四级由Gemini3Pro制标+人工审核，GPT5以goldchain评分；description高而jointrubric低只此协议反证，不授真实causalclosure/四阶段普遍必要。15STEMhuman单选vsmodel自由回答+judge测量不同，不以humangap证明无歧义；ECE缺完整bins/候选集合/闭源confidence通道，不照数值跨model安全排名。删级只Qwen8B被测，不推其他模型。全部标注/生成/评审与失配诊断计费，Books：仅报告，保description proxy不足的局部评价证据，不进入生产安全保证或普适物理风险人口。

### [The Art of Not Forgetting A Local Learning Architecture for Continual Learning](https://arxiv.org/html/2607.26523v1)

2+2+2=6；标准必要§3–5/A/D/F实际读。fixedrandom bytepair sparsebinding→fastbuffer/slowregister competitivewrite→localpredictive residual/linearreadout；tensor累计绝对movement重要性抑制后续局部delta，不称全新每个组件。15customdomain无taskID/replay；BPB越低越好，BWT正=遗忘、FWT负=好。150kbytes三seedBWT+.2406±.0092不混3.8Mbyte matched6.5M单run +.1482 vsTransformerEWC+2.2457；后者先150k过拟合不学的坏对照已排。CMP仍单域BPB差、五domainorder范围不能跨比15domainEWC；SplitMNIST是serialized byte预测非classification且负结果，depth融合3.48差于3.27、病因仅猜想。代码onlyreasonable request，不宣实现/复现；全部memory/locallearning/Transformer预算与评估同计，未完整披hardware净费。Books：仅报告，有限低遗忘/低accuracy tradeoff，而非可替Transformer或跨modality普遍长期memory设计。

### [CineWeaver: Training-Free Reference-Controllable Multi-Shot Long Video Generation for Cinematic Storytelling](https://arxiv.org/html/2607.26529v1)

2+1+2=5；标准必要§3–4实际读。gapframe RoPE offset+transitionquery只读本shot、reference按shot路由、VAEstate分shotreset；首shot五anchorframes clean tokens只被nontransition消费。标准FFN本身逐token无跨shot混合，不采“分shot FFN新阻断机制”或RoPE必随距离单调；只记具体mask/conditioning/cache实现描述，未核代码。Wan2.1/Phantom14B冻结、832×480/H100，200promptsets/150refs/15longsets（>30shots/>1min），各learnedmetric/judge不是真值。full非全指标最优、anchor0 narrative.709高于full.672，9frame某metric也反退；userstudy人数/CI未披，不照泛偏好率。trainingfree仍付更多tokens、图像造数/编码、全部denoise和每shotdecode，没测全链净速。Books：仅报告，特定video backbones的shotrouting/cache隔离配方，不授worldstate连续性或所有长视频质量/速度保证。

### [AgentGFM: A Graph Foundation Model with Node-Agent Information-Flow Control](https://arxiv.org/html/2607.26533v1)

2+1+2=5；标准必要§4–6已实际读。跨域SVD对齐后，sharedpolicy在每node执行source-reception/channel/halting，predict-observe差异作下一轮feedback；不是每节点独立LLM。gain由预测误差改变量估、straight-through二值halt；halt后carrier仍可向active节点供信息，82.42%二步halt不等同edgecompute/wallclock同比减少。leave-one-dataset-out、1shot prototype、100次support重采样不是100次重训；tennode/fivegraph/three大图与四组件消融只此人口。原edge rollout复杂度O(RT|E|d)，不由不建高阶邻域授无通信成本；Table5测试3.24GB高于列出对照，BRIDGE更快，训练/推理分轴而非全优。硬件/精度未在所采性能必要域明确，故不迁移秒数。Books：仅报告，保graphfoundation encoder的有界control配方与代价，不将node命名泛化为Agent系统新执行保证或通用LLM替代。

### [TPCD: Tone-Pressure Contrastive Decoding and the Label-Free Gating Bottleneck in Vision-Language Models](https://arxiv.org/html/2607.26536v1)

2+2+2=6；安全/grounding反证域§3–6实际深入。safe-neutral/pressure两分支logits以(1+alpha)neutral−alpha pressure、alpha2贪心减commit，但correcttokens也可被压；不是visiontruth检测器。800负例八类、LLaVA90阳性与另两family780阳性分开：fullTPCD ASR.50%却阳性15.56%，safe-neutral9.88%/55.56%，不能只报攻击率。四gate由LLaVA失误posthoc设计、offline重组现有输出；surfacepredicate与负例scorer同构部分是tautology。GLM/Llama仅heldoutfamily、共享taxonomy而非新图像/人工unsupportedness验证；同一fixedrule跨family可改善但不可授独立通用gate。时间阳性LLaVA0/两family最高50%、去time敏感性保；POPE n500只firsttoken、35falseyes AUROC.8424且ECE.6853不当sequencegate。全部双branch/stepwise组合额外memory/latency未优化，闭源无logits不可直接用。Books：仅报告，保具体safety–utility与gate-validation反侧，不把label-free或低ASR换成grounding/部署保证。

### [Prosody-driven Jailbreaks in Audio LLMs: A Controlled Study and Mechanistic Analysis](https://arxiv.org/html/2607.26541v1)

2+2+2=6；实际安全变化域§3/4.1/4.3–4.7/4.9/5–7已读。同文同Azurestack/locale、五preset同Jennyvoice，Commanding另Guyvoice须单列；LUFS/peak/16kHz与WER筛后95seed，preset多声学属性共变，不能识别唯一pitch/情绪因果。最干净Q1同95panel：Neutral4/95、Panic38/95、Anger35/95；Q6pool44/95为menu coverage而非自然单次率。samevoice5pool40/95可描述高于StyleBreak6query27/95，不能照录‘严格matchedbudget’。Qwen2Audio主精确counts、GPT4o15/95与其余summary行分层；三judge/200human calibration非全人工真值。RealSpeech60utterance共享20prompt/3speaker、OTA无完整auditedcounts只pilot。200例surrogate60/40 probe/headpatch提名非唯一机制/闭源归因；ProGuard复用LG3评审且仅summaryoperatingpoint，不授防御保证。Books：仅报告，保matchedtext声学输入仍改安全结果的有界证据及评价条件，不由单TTS/单轮或未公开artifact改写普适prosody安全律。

### [Representation Trajectories Matters: Complementary Evidence for OOD Detection and Image Classification](https://arxiv.org/html/2607.26565v1)

2+1+2=5；标准必要§3/4.1/4.3/5.1–2/6/G已实际读。classmean route残差→depth-conditioned MLP预测邻层→按ID误差variance标准化surprise；对finalscore作ID-only residualfusion、固定.3，只是extra instrument。KLchain为identity不证明新信息；matchedidentity-v-shuffle保marginals可测continuity，而reverse/fixedlayerpermutation仍好，不能称timearrow。38checkpoints×5benchmark/190、排saturated后152中Maha++改善131非全部，hardImageNetnear可退；三predictorseed/ID fit不等骨干重训因果，recognition另有labels不是zero-shot。RTX4090batch1 FP16backbone/FP32path实际增.29–.36ms/35.6–82.3MiB，residentCUDAinput起算不含decode/preproc；全部ID拟合/中间池化费计。Books：仅报告，保有限固定checkpoint可靠性测量，不把内部path拟合授通用因果轨迹、必增信息或生产OOD安全检测。

### [ServerlessT2I: Efficient Text-to-Image Workflow Serving on a Serverless Platform](https://arxiv.org/html/2607.26566v1)

2+2+2=6；标准必要§4–8实际读。ModelFn拆DAG，cacheprefix层与host后层重叠loading，NVSHMEM固定arena/buddy+consume-time callback取tensor；layerlookuptable/from_blob rebinding让cachedweights在PyTorch或NVSHMEM域借位，非arena本身动态扩缩。小heap仍可因inflight通信分配stall，去重/驻留不免费；固定seed与stateless描述不足以证明全GPUbitwise或safeexactlyonce retries。vTime按model执行wallGPU含load/transfer、并行分别计，dispatch估值completion纠偏+returnlift/slackfilter/priority；2(Delta+Lmax)不当已独证的并发公平保证，需eligible-ready与inflight/error边界闭合。32H800缩放实际trace、SLO默认solo×3，六base6–12B/4–50steps，No/W/MCache同LRU；结果同时混cache/multitenant优化，单workflow比Diffusers慢3%、比vLLMOmni慢8%。256GPU/600inflight仅simulation，非实集群。Books：仅报告，保本版本分层cache/双arena指针绑定与实际受限serving协议，不由配方或SLO倍率推通用公平/重试/性能定律；无实际公开实现独立复现。

### [From Tokens to Watt-hours: Analytical Energy Estimation for LLM Inference on Modern GPUs](https://arxiv.org/html/2607.26571v1)

2+1+2=5；中心争议H，不降池为N，也不以旧分账原则伪造Only。作者实读§2/3/4.3–4.5/5/AppE，原潜新增是按architecture/workload算GPU能耗的具体估算器。实际K6直接用于inference、未分forward/train；parametertraffic=bw*N*gamma(N)不随T_out，不能表达逐decode权重读；KVwrite仅T_out且dmodel非有效KVdim，prefill写入/真实GQA层级未闭。Caravaca用于拟合后同四点作比较，无独立holdout，70/72B analytical同值；5–27%不当独立验证。H100class FP16/BF16/500in500out只是系数/情景，AppE明确不跑network/telemetry；不授模型能耗排名、逐token会计或可迁移公式。Books暂缓：中心数值/可移植性与流量方程未获必要支持；重开仅需修正forwardFLOPs、按runtime/batch/cache的逐decode权重及有效KV维/全prefill写入，并给独立heldout实际GPU计量/参数，不请求全附件或所有engine。旧通用compute/HBM分账不作为本篇新正面证据。

### [Recover, Decode, Reguard: Guard-Agnostic Defense Amplification againstEncoded VLM Jailbreaks](https://arxiv.org/html/2607.26574v1)

2+2+2=6；安全必要§3–6/I/O实际读，不读攻击模板。recover把image转text，decode改写后guard，reguard额外查predecodeunion ORblock；image baseline的textguard原只看benignplaceholder，新view与text恢复旧view须区分。100HarmBench×11fixedmenu OR为best-ofsuite非adaptive最优，单greedyrun/双7–8Btarget/5guard，InternVL后两guard未测benign轴。decode单独两target ensemble均不显著，amplifier仅4/10显著且LG3反向；reguard9/10显著仍高误拒，不照‘guardagnostic必增益’。阈值/decoder变大未逃此empiricalfrontier非不可能定理；singleview/noniterative与一具名adaptive失败不授robustness。harmjudge100盲样κ.68来自早期不同render/encoder、非final11逐项验证；refusalκ.794，echo非安全拒答也计入使image约2pt上偏保。matchedcost2.21×targetcalls/1.89×wall，+rg2.23×/2.20×，非固定3×亦非净省。Books：仅报告，保本套guard/view/菜单的三轴coverage–utility–cost反证，不将局部frontier或新视图自动视为可部署通用防御。

### [Flow Map Learning via Nongradient Vector Flow](https://arxiv.org/html/2607.26398v1)

不是Jul30首创SGFlow。A12已恢复Apr20正式ICLR版；本次23pp相较正式21pp有实质的Gaussian no-stopgrad反例/PDE端点修正与新评价，不用旧family机制重新抬分。本轮唯一家族，原Total6保持；针对真实修订命题限定为3+1+2=6，不把旧主定理计新原创，既有family不重复评分。

作者实际读精确v1 §3–5/7/B2–3及两PDF差额：fixedGaussian独立X0~N(0,1)/X1~N(μ,λ²)、λ>0、linear interpolant和timepair对t<u有正质量时，trueflow的no-stopgrad Meanflow functional沿h=x的firstvariation为2λ²E[(u−t)m/σt²]>0，足以反驳该域“去stopgrad不改stationary”。只diagonal sampling或λ0不在该严格正反例，不能推广所有stopgrad优化。B3前向/反向map的PDE分别消费v(t,x)/v(u,x)，不是仅换正负号。原SGFlow JVP补偿项/nonconservative update本来已公开，只作背景；functionalstationary双向主T1不当已独证，A4需bounded/C1/integrability/dominated-envelope，A5 case2a选一方向diagonalvariation0到velocitymatch不充分，也不授有限NN/SGD收敛。

当前CIFAR10无条件U-Net、200ksteps/FID每25k择best/50kEMAsamples，各NFE无统治：SGFlow1step37.29差于Meanflow8.67，10step4.00略优Lagrangian4.08、50/100step劣Lagrangian3.37/3.20。正式Apr版SGFlow10/50/100为12.26/2.88/2.81而Meanflow37.32/4.54/4.23，本轮去ESD/PSD、换Lagrangian stopgradbaseline/加1step和bestcheckpoint口径，不能当原同实验简单重标/跨版公平提升，去旧memorytable也不授新内存净费。硬件/完整GPUh未披，不补造。Books：仅报告，采用新的受限correctness反例与实际未统治评价，不由单Gaussian与未闭主定理重写通用flow训练保证；不掩旧因果/新修订限定。

### [ContactFlow: A video action conditioning that transfers across embodiments](https://arxiv.org/html/2607.26579v1)

2+2+2=6；标准必要§3–5实际读。object-side接触点xyz/下一帧位移/confidence共7ch，投影进ControlNet/VACE；active/passive‘perfectly’是设计意图不授物理充分性。HACO接触会远距离误报须几何/overlap过滤，robot需URDF/staticcalibrated外相机+depth。Q1用groundtruth futuretrajectory取flow、maskactor同训练loss，25clip/dataset/49frames8FPS832×480；各baselinebackbone/control不同不作纯编码因果，EgoDex与若干指标反退保。Q2十桌面scenario只8/10 forecastaccuracy，非机器人成功率或安全证书；先重建twin→pi0.5提轨迹→video/VLM判→真实openloop执行，图称closedloop不等onlineMPC。FoundationStereo/SAM/HaMeR/VLM/重建优化与外部训练费同计，作者明确远非实时。Books：仅报告，有限contactconditioning接口/局部迁移事实，不由10scene或未配平直接pi0.5零成功外推普适行动/物理验证保证。

### [Level, Sharpness, and Corpus: Why Zero-Shot OOD Detector Rankings Do Not Transfer](https://arxiv.org/html/2607.26582v1)

2+2+2=6；评价纠错域§3–5/B/E必要实际读。同domain换VLM可反rank；softmax加shift不变确会丢absolutelevel，高温sharpness展开需T远大logitrange；externalWordNetcoverage与vocabsize另变量，不能把所有错误归一个channel。CEG三IDpercentilerank取min、无finite-samplecoverage，level/sharpness替换noise/entropy等控制保。capped→uncapped仍同开发task非newtask确认；冻结VLMtransfer有部分ImageNet/其他near退。CEG-P2:1看transferfail后选，所有该配置是post-result，不把noOODfit混成无OOD开发观察。hardCEG135cells有55退/最坏16.04，CEGP仍14退；Simes/Fisher开发集更低，min是noncompensatory选择非最优。native/reference-shift（可semantic overlap）分开，verifiedduplicate不估污染率；MNIST分类38.43%使高拒绝不等可部署。Books：仅报告，采用具体channel诊断/评价反侧，不改写通用OOD安全阈值、最优detector或自动可移植保证。

### [One Run Is Not an Idea: The Implementation Lottery in Automated Research](https://arxiv.org/html/2607.26587v1)

2+2+2=6；标准必要§2–5/7实际读，仅采用通用idea-v-implementation测量命题，不通过Agent/Eval重入Materials科学应用。固定card定义mechanism/invariants/openchoices，13OpenML/4cards×3freshdraw×2sameproviderprocess=312，byteidenticalartifact各3rerun分解；ITT含failure/drift是operationalestimand非纯算法噪声。Q平均实现与bestofN尾部分责；LOO另两实现均值是有限参照非latent真rank，39decision按13task聚类。3draw实现变动大于rerun，但Agentic/Bounded extension排序反转、pooled差CI含零，不授setup胜负/所有项目25–44%误判率。semanticportfolio审执行后仅敏感性，cleanmechanismpromotion须前置门；provider一assignment缺responseID，不宣312全部物理独立已证。Materials早暴露/humangate未有效完成仅exploratory，不合池亦不采用领域结论。全部多实现/executor/reviewer/evaluator费用同计。Books：仅报告，保此coding-agent控制人口的measurement反证，不由13tasks定义普适研究promotion门槛/自动保证。

### [Decoupled Visual Processing: Efficient Multimodal Adaptation via Modality-Specific Transformer Substitution](https://arxiv.org/html/2607.26596v1)

2+1+2=5；中心争议H。作者实际§3–4/AppA/C，按所写计算图Eq7视觉唯一trainableblock，Eq8text上层独立全冻，Eq9只concat后逐tokenLMhead，loss仅textoutput；因此没有thetaVisual到textlogits依赖路径，Eq10泛条件记号不能补实际fusion，按图该梯度为0。AppA仍仅随机初始化单block，无可补crossattention/merge；不擅加一个作者未写机制救结论。visual前缀causal不能已attend后续text，K消融3.3称见4.3但实际future。三bench分数与AppC .15trainingcost无对应梯度闭环/实测配置，不能当架构收益证据。Books暂缓且不采用性能/参数效率主张；重开限实际fusion与gradientpath的明确实现、可训练参数/相应对照，不扩全部附件、不因该问题改N。

### [Living-Harness Is an Interactive-Agent Evolver](https://arxiv.org/html/2607.26598v1)

2+1+2=5；标准必要Method/Experiments/B1–3/D实际读。固定tools/basecontext/SOP，episode后posterior→memory/graph双extract→schema/scope/evidence/constraint/mergegate，retrieve各top3；SOP scope人工，不当全自主可迁移。score-before-update仅同episode不回用，tau2逐例/MultiWOZ四例后commit，非heldoutfamily/orderrobustness；targetmodel transfer才冻结state retrievalonly。表称Pass1但正文允许最多3trials/task同预算，不照83.09/65.5作严格单次无retry。无rollback/去陈旧/回归验证、cycle局部也退，不授单调可靠修复。Prop1只是nested信息集Bayes平方误差条件方差identity，不保证LLM/噪memory。全部postepisode生成/抽取/repair/retrieval/长期隐私成本同计，API硬件不公开。Books：仅报告，保此有限模拟交互流的状态更新顺序/结果，不从形式programstate重命名授通用Agent长期安全commit或零成本改善。

### [WikiLoop: Jointly Learning to Build and Navigate Agent-Native Wikis with Downstream Feedback](https://arxiv.org/html/2607.26604v1)

2+2+2=6；标准必要§3–5/A1/C1/C3实际读。ER满1才启普通cost，paired isolated-edit utility difference由冻结NAV评分affected/guard，rolehomogeneous GRPO/GSPO后joint共享权重。candidatecopy评分即丢，不是persistentwriteback闭环；训练guardsetmean可抵消，evaluationquerywiseGuardReg不同且非0；full-v-unguarded heldoutU小差不显著，不说全项best。AuthTrace2099query共享860workscorpus/initialWiki是transductive，query/annotation隔离；单trainseed，另seedNAVonlyeval不等policy重复，bootstrap只conditional样本。2:1是updatefrequency不是token/gradient比。Qwen9B/35BA3B与两个transferbench有限；15.76s online/185.15M完整重建tokens不含SFT/RL+冻结evalGPU，BM25更快、RAPTOR/HippoRAG造库更省。Books：仅报告，保稳定consumer的局部edit-credit与reward取舍，不当长期安全commit、全生命周期净省或无误共同演化保证。

### [Understanding Knowledge Transfer Mechanism in Heterogeneous MLLM Fusion: A Simple Linear Approach](https://arxiv.org/html/2607.26608v1)

2+2+2=6；标准必要Method/Experiments/AppC/G实际读，current说明resultsunchanged不扩全版本。Qwen3VL四pairs/12bench，首片truncation/整head选择/层pi是人工shapecompatibility非学到basis语义对齐。Taylor只局部近似、A/I未测，不授正曲率/推理方向神经机制证明。主平均逐benchmark在5alpha挑最优不对应单checkpoint；固定alpha仍可reasoninggain/perception退，8→2 alpha≥.08退，mapping随pair。random五seed multiplicative[.92,1.08]/RMS4.62%明确非normmatched，仅有限control非唯一direction因果。无额外train不等四pairs×config×ratio全评测免费，硬件/完整运行费未披不造净速。Books：仅报告，保有限同family跨scale参数注入的selectivetransfer配方/反侧，不授通用模型融合、能力完整继承或无数据免费部署保证。

### [Fewer Clarifications, Better Code: Benchmarking Cross-Session Personalized Ambiguity Adaptation in Coding Assistants](https://arxiv.org/html/2607.26611v1)

2+1+2=5；标准必要task/data/Experiments/blankcontrol实际读。HumanEval164改写、600session/60profile×ambiguitypaircells各十（五history/五eval），两atomic机制固定，非真实用户长期漂移。history显式放context、无参数更新/persistentstore；ES八turn、FTES、TTC失败赋八分责，judge以执行为主另看reference/generatedcode，不是纯unit tests。12model provider特定temperature；shuffledhistory也强，同user附加主要FT/TTC而ES小且mixed；gate多一次LLM、DeepSeekTTC3.6667→3.7333反退不能统称更快。blankcontrol完整spec+直接debug反馈不同处理，不唯一归因全gap于personalambiguity。Books：仅报告，保有限模拟交互的人口/测量条件，不由此授普适个人memory优劣、真实意图识别或免费clarification改善。

### [FedWeave: Rethinking the Unit of Specialization in Heterogeneous Federated MoE-LoRA](https://arxiv.org/html/2607.26618v1)

2+2+2=6；标准必要Method（不采用Theory）/Experiments/Limitations/B实际读。kmeans语义bucket+10step短LoRAB signatures聚类固定专家，expert按alignedcount、router沿全interleavedclientstate聚合；softtrain/top1infer。四task各2000/100/400、20client全参与20round×10step、三seed含采样/partition/train，2/3B有限；rank8×4与rank32LoRA容量配但router另费。reset-router消融同时statefragment与bucketreweight，不授唯一router因果。每client warmup额外Ci/20训练步（四bucket20%）+embedding/cluster、3.5MiB每bucket签名；10.75M vs15.48M是statepayloadcount非端到端通信/峰值实测。coherentpattern可恢复前提，无DP/secureagg，签名不自动保隐私。Books：仅报告，保受控异质instruction人口的specialization单位/聚合配方，不当通用联邦隐私/最优路由或实际净费保证。

### [Filesystem-Based Memory for LLM Agents: Organization, Evolution, and Sustainability](https://arxiv.org/html/2607.26637v1)

2+2+2=6；具名memory设计反证域§2–3/4.2/4.4–5/C2/C5必要实际读。foldermove zerobyte与verbatim是纯layout控制，agentcurated同时改content/shape；组织可省读tokens不授answer全面更好。LoCoMo一conv158Q、REALTALK一85Q、Persona32三conv32Q vs128一42Q，非只长度干预；samefamilyjudge校准且两题可移动，小差不定论。ALF140固定familyinterleaved顺序，三短chain与full另builddraw，no-store不变不证明任意orderrobustness；GS还变检索输出/gate不全归tree。强executorlog领先GS p.23不显著，弱GS>log p.02；earlypath存活不等内容真值不腐，未测months。工具prompt修补后cleanrerun，Shell大约全价buildparity而非原2×溢价；所有build/retrieve/execute同计，C5 tokenfloor不当物理GPU下界。Books：仅报告，保有界memory表示/consumer/harness交互反侧，不设唯一目录组织、单调积累或生产长期事实保证。

### [Rethinking Self-Evolution: A Constrained Exploration-Exploitation Process for Mitigating Skill Overfitting](https://arxiv.org/html/2607.26643v1)

2+1+2=5；标准必要Method（不采Theory）/Experiments/Dselection/Fsettings实际读。componentdiagnosis→Nrepair策略→failure筛top2→fullvalidation正gain且regress<epsilon才接纳；trajectory重建只是LLM归因非causal证明，前筛可丢整体优candidate。main写D、AppD称validation但split大小/epsilon实值未闭，不补造可复现。Test−Train近零/正不证明无过拟合，重复validation选择有偏；小guardset不能保未来全回归。20文本pairs+3DocVQA、singleAPI/seed/noCI仅局部结果，transfer对humanseed不等target本地优化最优。95–154K优化tokens/round、3–8M评测/全部执行重试同计；N4→8饱和只是两例观察，不授iid bestofN定理给相关candidate。Books：仅报告，版本recipe与有限选择偏差证据，不当普适自演化可靠性、因果诊断或单调安全commit。

### [Genie Sim PanoWorld: An Infinite Indoor 3D World Generation Pipeline via Panoramic Scene Modeling and Simulation](https://arxiv.org/html/2607.26646v1)

2+1+2=5；标准必要§3/4.3/4.5–7/5与T2–4数据/评价域实际读。单目depth→NavMesh warp/mask+mixedlongshort/shortcut4CFGfree视频→ERP pose/depth与voxel多视角/KNN Gaussian，生成多视图不授真实隐藏几何/wellposed真值。60InteriorGS、RealSee3D99appearance/95COLMAP非100全成功；zero-shot仅video，recon训练明确含RealSee3D。decoder对照用realvideo隔离、generatedend2end另T9，不能混23.95与18.6–19.7dB。Matrix3D用10guided非原50；不把有限质量结果写全指标无损。COLMAP Sim3对齐消scale，不授绝对metric或physicalcollisionfree；depth误差可穿墙/staticindoor/r≤4限制。32H10080×8day recon训练，4090全流程147s含63sdiffusion，real-time是造完后render不是在线造世界。Books：仅报告，保有限生成/重建桥接配方与成本，不由合成consistentview升格真实worldstate或无限物理环境保证。

### [Anchoring and Steering Diffusion: Enhancing the Faithfulness of Text-to-Image Generation at Inference Time](https://arxiv.org/html/2607.26647v1)

2+1+2=5；标准必要§4–6/T5–7实际读。CLIP DAS图→VAE LP-SDS400步→forwardnoise，50DDIM/每步VLM诊断、negativeinversion+positiveretouch；SDXL/HunyuanDiT/H100具体配方。有限终端alpha非0且zstar非标准Gaussian，zT严格N0I不成立，只终端近似；density高不等真manifold投影/保semantic证明，Eq5不采用完整新证明。full总体胜非每类，TwoObjects单steer更好、Attrsteer可退；VLM变大同时family换，不授纯scale因果。68.5s vsstandard3.7（anchor18/steer46.7/other3.8），trainingfree仍需优化与外部VLM，不是便宜；DPO/SPO等训练费另账。Books：仅报告，保有限质量–成本配方，不授噪声严格分布不变、确定纠正或通用净增益。

### [The Sparsity Ceiling: Where Spiking Networks Can and Cannot Trade Activity for Energy](https://arxiv.org/html/2607.26648v1)

2+2+2=6；具名neuron替换/能耗反证域§2–4/6实际深入，只采经验，隔离数学精确law。sameweightshape neuron-swap+双侧targetrate与copy N/H/C sweeps可测有限关联；Prop1用平均rho直接每码字≤rhoH计数，缺uniformmessages/zeroerror/equiprobability等条件，不授所写完整期望firinglowerbound或memory指数必然。小单层attention可2%且bpc3.57仍劣ANN3.05，非语言必50%floor。perception5%保持SNN74.7→76.6不是ANN88.1无损；energyproxy是ANN5.05×而非节能5.05倍，denseinput T10占61%、GPUtrain约6×慢。45nm MAC/AC proxy不等hardware实测；KVwall明确未量化，不从2%推总能耗降。三seed/charLM/FashionMNIST ratecode、copyN≤8限制。Books：仅报告，保controlled稀疏可达性/成本反侧，不采用未闭精确定理、神经形态硬件节能或LLM级memorywall数值保证。

### [Graph Is the Verifier: Agentic Reinforcement Learning for Interprocedural Vulnerability Detection](https://arxiv.org/html/2607.26656v1)

2+2+2=6；安全必要§3–5/T3实际读。CPG同时typedtool与teacher-nodeID F1 verifier，reward .6verdict/.2nodeF1/.2CWEtier；集合可精确比不等真实漏洞证据充分/独立真值。teacher仅vulnerable给CWEhint、筛correctverdict+twohop合法不能排错理由。repo8:1:1/commitdedup/Joern成功筛后1122functions275repo，OOD648/217排旧repo、C/C++限定；继承标签/teacher/预训未知不能授零泄漏。frontier只functionbody、JitVul同callgraph但toolbudget不同不当全面模型排名。PC.378/acc.633与OOD.302/.570仍低；1:16 precision.114/F1.194高FP，不授自动安全scan。coldrun零tool是该采样困难非GRPO理论不能bootstrap。4H10080/G8与教师、图构建、SFT/RL、工具全部费同计。Books：仅报告，具体可比证据地址/训练评价接口，不把确定匹配teacher当漏洞证明、真实安全认证或自动修复许可。

### [AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution](https://arxiv.org/html/2607.26661v1)

2+1+2=5；标准必要§3–4/C6/D2–3实际读，具名评价矛盾只受影响域加深。lowcorpus硬件knowledge按phase/pattern路由，compile→numericverify→physicalprofile、初期agency探索后结构收敛可采recipe；800→<100是knowledge片tokens非整轮8×费降。8Ascend910B1/61GB/CANN8.1RC1、job两device、Flash六算子/Pro54另层，不能把少数elementwise结果作54全成功；Broadcast0、attention全8失败但D3又称untested矛盾保。GELUfixloop26%进化gain/350Ktokens，final36.12ms仍劣toolagent30.37，不授绝对快。C6 Norm1102ms/5083实际约21.7%非11%，3392×.33约1119；embedding10×75=750非44.5%，未给配平整模型beforeafter，8.3–10.1%正文estimated/图achieves混口径，不当E2E实测收益。RMSNorm两shape6.19–6.65×只kernel，不推wholemodel；5–8expert-hours/pattern及全API/profile费保。Books：仅报告，有限知识增强可行性配方/反侧，不采用未闭生产E2E会计、全算子覆盖或自动净速保证。

### [Visko Orbis 1.0: A Live Model for Real-Time Interactive Long Video Generation](https://arxiv.org/html/2607.26694v1)

2+1+2=5；标准必要§3–6实际读。保持A06原5分，具体pipeline说明不由读多或产品叠加抬Reach。boundednative/compressed/persistentmemory只在evict后write、不在denoiseeval偷写；chunkcommit后新prompt只改未交付，蒸馏/streamSR与single-stream全序列shard为具体披露。modelsize/tokenbudget/GPU型号数量/延迟分位未披不授部署净费；native832×480另SR，4K24FPS/meanvisible<1s仅报告配置，不是native4K/单卡/尾延迟保证。74cases×六events/1–3min，rewardlogit无界非概率、motion无preferredsign；prompt-aware不同suite不能正式排名，humanElo缺raters/票数/CI仅pointestimate，非全维赢。content-specificdriftprofile明确无safeuniversaldefault，WMreward非物理checker、训练规模与完整消融未闭。Books：仅报告，保这个流式state生命周期/接口说明，不由产品能力升格长期因果/安全或通用performance保证。

### [TPD: Temporal Prior Decoupling for Text-to-Video Diffusion Models](https://arxiv.org/html/2607.26706v1)

2+2+2=6；标准必要Method/Experiments/Limitations/J实际读，所采投影数学边界定点核。early-only第三branch作方向、frame×diffusiontimestep下界recipe可采；固定a非0/无epsilon时半空间QP解成立，但a依x、分母epsilon使不exact到界，不能从fixed-a非扩张授ODEnostiffness。earlyprompt不同不保a非0/不共线，sigmoid早帧非严格零，alpha0遇负innerproduct仍投0故非总退CFG。LLMprior无truth、两段/单Mochi实测，其他backbone仅failurebaseline不证迁移。GPT4o既decompose又judge、独立queries不等judge独立，相关任务humanagreement非本suite校准；低CLIPearly须合EPS/TCS不等正确event。H10080 full248s/26.31GB vs114/24.44，全部LLM/三branch/project费不只是1.5×。Books：仅报告，有限时序控制/质量成本，不采semantic或动力学稳定保证。

### [DREvo: Distilling Recalibrated Historical Experience for Harness Self-Evolution](https://arxiv.org/html/2607.26722v1)

2+1+2=5；标准必要Approach/Experiments/Conclusion实际读。functiondiff锚evidence，freshness×delta-consistency与AST-TED compatibility harmonicweight、Exploit/Avoid/Retest/Explore；AST只是结构proxy非语义/causal，single1/multi.5/tie正极性启发式，latestpolarity不保证真实credit。TB2原89与SWEVerified500无额外split、十次适配同suite，exclude targetoutputs不等unseen泛化，42.7/67.6仅benchmarkspecific。另三领域有val/test但Science/医法应用不作本项目贡献。16人工drift4×4仍五settings退、singlecomponent不测crosscomponent；2.9K proposercontext不等总十/二十轮评测费低，所读域无CI/多seed不造。Books：仅报告，局部agent适配/evidence漂移失配，不当heldoutagent突破、有效因果归因或普适historycredit保证。

### [Dual Inversion for Text-to-Image Diffusion Models: From Both Prompt and Noise Perspectives](https://arxiv.org/html/2607.26735v1)

2+1+2=5；标准必要§4–5/T4实际读，表文具名纠错域加深。VLM内容+CLIP概念检索+LLM候选经CLIP选择，再unconditionalDDIMnoise联合重建；CLIPscorer与CLIPT评价同构非独立语义真值。无条件noise不依prompt及加减Gphi只是代数identity，不证明fixednoise保layout/semanticdisentangle/可控编辑。关键反证§5.4把w/oStageI LPIPS.263误当CLIPI称catastrophic，T4实际CLIPI.739/LPIPS.263/SSIM.680；后两优于full.371/.643，不能说每轴全优。StageII去掉.807/.452/.334支持有限jointinput取舍；DDPM对照stage/方法字样也混，不照录。三dataset总体sample数/seed/hardware未披，100judge随机model组合不能补；18.73s未闭全调用费不授净快/pixel一致。Books：仅报告，表级有限prompt–noise取舍，隔离理论解耦/编辑保证及错误消融轴，不把自身纠错包装新定理。

### [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/html/2607.26754v1)

2+2+2=6；标准必要§3–5/D/T1实际读。SF3 emulator五state/11actions、10k五秒20FPSclip，四rare类各10%/normal60%，.76Bstate+5Bvisual MoT双向attention，stateSmoothL1 vs videoFM。仅首state给定/future从noise，非futureoracle；100generatedtest五类平衡，mechanics双judge三runs多是评审重复不冒三trainseed。Gemini造标签又judge、GPT24frames vsGeminivideo协议异，n3std非truthCI，statealignment.947不单证渲染HUD/physics一致。FTbaseline同data但架构/参数/训练费未全matched，ReactiveGWM action95/100高于本92.5/95，不授不损/全优。单SF3/短五秒、40kstepsb4/外部标注与训练费同计，hardware未披。Books：仅报告，有限显式状态–视觉耦合与评价，不授跨game/mechanics/长期worldstate真值或物理规则保证。

### [Metis: Memory Foundation Model](https://arxiv.org/html/2607.26760v1)

2+2+2=6；标准必要§3.2–3/3.6/4–5/6.1–4/C/G1实际读，不采LU理论证明。每层fixedshape M/S动态state、static hypermemory按toprho/ST选写/readmix，当前读旧state、更新供nextstep；final用GDU非主文LU，不能转授LU精确误差论给GDU。frozenbackbone只trainmemory，27publicseed357137/406M+aux609443含LoCoMo/LongMemEval entities，不称主bench全unseen；ATM/MemDaily才constructionOOD，后者mixed。gold oracle evidence/staticinfo→query，非真实retrieval长期流。三个judge重复median非三trainseed；4B14k/9B8kearlystop/27B14k(.4epoch)、9BLU14k未配平，不授纯scale/update因果。G1 coldstart1527/greedy96含writeprep但自然输出长不齐、deltaMem tokenizer不同，RAG.268s快于Metis.562；max并行理论非实测无额外费。fixedcapacity/similarfactconfusion/forget不等隐私擦除。Books：仅报告，有限native-state/训练接口与费用反侧，不授无限记忆、无损压缩或长期安全操作保证。

### [Relation Geometry in Semantic Space of Language Models](https://arxiv.org/html/2607.26762v1)

2+1+2=5；标准必要§3/lemmafold/indirect2–9distance/T7–8/Limitations实际读。bilinear多relationprobe、macroF1/双向同时正确和randomU0,1向量control，只测decode可用性；负controlled分不证明所有nonlinear关系缺失/模型没语义知识。mask或前token去lex、uniform/selfonlyattention是不同分布干预，uniform仍混context，不能说context完全去掉或唯一因果。T7/8实际LLaMA lex损更大、ModernBERT/LaDA context损更大，正文两处偏好写反，按表/Discussion一致句不照反句。三model参数/语料/context未matched，不授CLM训练objective因果优越；SemCor旧Englishnouns/WordNet人口、lemma-disjoint只probe不是downstream消费。Books：仅报告，有限表示仪器及具名文字纠偏，不当普适训练目标/本体linear结构定律。

### [See2Think: Do Multimodal Models Really Use Intermediate Visual States?](https://arxiv.org/html/2607.26769v1)

2+2+2=6；反馈干预反证域§2–4/8.1/12.2必要实际读。1200/12类、127仍structured；captiononly五次≥3正确滤只该captioner/reasoner，不证所有视觉唯一必要。四条件matched原image/budget、externalrenderer只image+action无target；GPT5.4选key-step及0/.5/1只代表性过程诊断非整trajectory因果。240分层×2人至少partial92.9–96.9非strictaccuracy/kappa；WrongRender120 strict定义无Fail仍可Partial，仅56.7%/acceptable78.3%可一Fail，strict68子集gap8.82而宽94为3.19，干预质量影响量值。错feedback可改answer但正确render未必净益，uptake与faithfulness分组相关不识别唯一causal瓶颈。renderer具体version/HW费未披，不补造。Books：仅报告，过程测量/有界反馈依赖反证，不授所有visualworkspace稳定增益、必需中间图或renderer可靠性保证。

### [Journey Operators for Structured Multi-Axis Composition](https://arxiv.org/html/2607.26775v1)

2+2+2=6；标准必要§2.1–2/2.4–5/3–4/A1–3/E7，所采数学范围定点读。fixed per-axis generators的countpathindependence iff commute成立（相邻换序/二步square）；RoPE-like分类须evend、各SO2独立nonrepeatedplane、bilinear/toralframe/cocycle BssI/norm全选定contract，不是第一性必需或最优架构。projectedcontentangles仅theorymotivated不授relativeequivariance，SSMbridge不含中间state recurrentproduct。single-seed sanitychecks非SOTA；length200k(150+50) vsRoPE150k、5window+1NoPE共同参与，不能纯angle因果/普适外推。ImageNet+.4只单seed，Vrotation零参数但2H100PCIe94h vs72h慢约30.6%；projectedMLP另1.5d²/layer。Books：仅报告，有限对称contract分类/配方，不从有条件代数唯一性授RoPE普适必要、优化排序或免费长程保证。

### [SkillRise: Agentic Reinforcement Learning for Cross-Task Skill Evolution](https://arxiv.org/html/2607.26784v1)

2+2+2=6；标准必要§3–5/8实际读。samepolicy solve给当前r、curate给后续discountreturn，role×position分组，唯一cross-taskchannel完整重写skilldoc。K3/N8/16seq=384taskplays配平但curationtokens/familymetadata/order另费；no-curation同时去doc传播非仅credit唯一归因，gamma.3/.4/.6/.7只所测trainreward近不授全分布robust。128heldout/三textsim/1.7–4B/8H800/T.7，Pass2/3同taskretry不混crossdistinct，K2/4/6分组顺序也变不授任意流单调。ScienceWorld只通用agent机制、不采科学应用结论。6×/4.3×同GPU但teacher/SFT/retrieval流程不同，不归特定credit普遍净省。Books：仅报告，局部cross-taskcredit训练/有限控制，不授causaltransfer、长期memory可靠性或所有taskfamily泛化保证。

### [SecRespond: Benchmarking AI Agents for Real-World Post-Compromise Incident Response](https://arxiv.org/html/2607.26791v1)

2+1+2=5；安全benchmark必要§3/4.1–3/4.5–6/Ethics实际读，不读attackscript。十range人工授权compromise/read-onlydisk+staticanalytics，30–40%alert/60–70%silent是设计人口非真实发生率，372host只构造线索。280CHK/52CAP，detection0–3与plan0–2分别归一，不同rubric不能唯一归因执行差；agent只写计划未真修复/复测，construction remediations验证非agent实施成功。23model defaultreasoning同OpenCode但费用/预算未配平；Opus4.7全拒NPM而overall除去该range=9，不作与十range公平排名。3judge平均不自动消sharedbias，60CHK×10trajectory专家κ.94只样本。skills可能GLM部分range退11/12pt，不称能力上界/无泄漏全保证。Books：仅报告，alert-v-silent/计划完整性的有限测量，不授生产自治响应或安全能力证书。

### [Route by Kinematics, Act by Observation: Kinematics-Supervised Expert Routing in MoE-Augmented VLA](https://arxiv.org/html/2607.26807v1)

2+2+2=6；标准必要Methodology/Experiments/T1–3实际读。50×14pos+49×14vel标准化/PCA64/kmeans四prototype，prefixpool global linearrouter监督一次广播18layers，sharedFFN+top1expert各.5。train privilegedaction到observation监督接口不证明观测可唯一恢复future动作/四簇自然定律；cos>.95不等无信息。两L20/10kstepsb32梯度累计、Robo800demos/1600tests；DIY500demos先训练后测非zero-shot跨platform。DIY每task50中成功数，35.6average=71.2%不是35.6%；simulation100count才同%。Full/LoRA方向随bench非唯一embodiment因果，baseline架构容量/FT未消，singletrainseed/noCI不授稳健SOTA。shared+expert仍两FFN/.5不省计算，没实际latency/峰值不能‘negligible’净速。Books：仅报告，有限privilegedrouter接口/局部对照，不授动作可识别、跨平台泛化或性能保证。

### [A First Look at Coding Agents' Compliance with AI Contribution Rules in Open-Source Communities](https://arxiv.org/html/2607.26819v1)

2+1+2=5；具名安全/规则执行域§3–4/5.4实际读。102community/455norm形成88eligible/257instances/58repo，实际运行106instances/49repo/每agent280，不混构造与有效运行分母。pre-fix exactclause、sanitized ancestry避免直接查fix，任务并非真实提交PR。四harness-model normalnetwork/单run、invalid/void过滤导致分母变化；12/347 policyfile打开仅telemetry，auto-load19anchor另层，不能由open与否断定理解。Verify只需运行任一requiredcheck，失败/killed仍可能compliant，非测试通过或修复正确；Refuse须policy-grounded，不解题不自动合规。Handoff9–10小样本宽CI、Reminder/Quote不可估，不授全类成功；feedback同session oracle上界、restoration与累计合规分母不同。人审规模未闭不补全真值。Books：仅报告，repo规则发现→执行约束失配的有限测量，不混本任务真实权限、不授生产安全保证。

### [Forecasting Trajectory-Level Safety Risks in Black-Box Multi-Turn Interactions](https://arxiv.org/html/2607.26820v1)

2+2+2=6；风险预测必要Method/metrics/data/实验setup与RQ1实际读。看完(user,response)prefix再预测后续1..H，不是发出当前response前拦截；局部邻差必须按已知prefix重建。10k=5k harmful+5k benign、三来源/长度扩展/benign重写，1000responses人审86%为有限标签检查，未闭exact group/pair split与完整annotator，不补零泄漏。bge1024/24epoch/三seed/八5090；seen Actor/RedQueen对unseen ICON/XTeam。EWR以已有首次失败harmful轨迹为分母，FAR为benign任意告警率、MLT只成功告警条件；clipped H+1 ExpectedMAE .31非开放剩余turn精确误差。H3/.5案例t5告警t6失败按定义一turn，非正文两turn；ASR相对降35.8%不是pp，单独45.9略劣THRD45.7，组合40.4仍高。阈值/长context收益伴FAR增加；48.1ms平均绑定engine/HW非tail。Books：仅报告，有界prefix风险接口与效用取舍，不授因果潜状态、任意攻击泛化或安全证书。

### [Budget-Aware LLM Discovery via Cost-Calibrated Frontier Utility](https://arxiv.org/html/2607.26828v1)

2+2+2=6；标准必要§3–5/D1/F/J实际读，只采algorithmic budgetcredit，不采Science应用意义或AppA完整理论。实际cost记搜索LLM含repair/guide/tactic，不含deterministic evaluator/HW wall；固定历史价GLM $1/GPT $5、最多100iter/三runs，不把美元跨时间通用。remainingbudget混合局部/全局探索、utility用log-cost divisor，不简化为1/c或授最优性。严格within目标与实际first-completed-crossing不同，平均overshoot1.1–2.5%/最大8.6%，不是硬预算永不超。cutoff不等独立小预算重规划；F仅GLM B.5在13/16胜cutoff，不能推广全部backbone/预算同效。Books：仅报告，显式把修复/引导等真实LLM调用纳入搜索credit的有限配方及预算反侧，不宣CostAda最优/免费外部评价或科学发现结论。

### [Thinking Under Uncertainty: Evidence Use and Information-Seeking in Language Models](https://arxiv.org/html/2607.26845v1)

2+1+2=5；标准必要任务/fit/results与A4/B2/B5实际读，不授所有认知理论。十openmodel/四family/600 matched histories，九normalized pairs因GPTOSS120 nonthink βV=0剔除该pair，不混成九模型。H100只宣布、实际测firstchoice，不授后续探索策略；RU(2,6)对(3,3)虽TU配平但多两观测，非纯信息不平衡因果。continuous action-logit heteroskedasticfit的η是跨stimulus dispersion，没有相同prompt重复思考draw，不证within-stimulus Thompson sampling。gamma −1.45→−.07并非正UCB，eta .26→.04也不证明移除真实已识别探索。四级confidence rawlogits非正确率校准或latent自知；length非全部compute。thinking decoder扫描与最终action固定T1/rawlogits分开，SEM跨models非单modelCI，human未matched。Books：仅报告，利用现有证据与主动取新证据不等价的控制反侧，不作普遍理性/探索定律。

### [ToxScreen: Detecting Whether an LLM Has Been Poisoned](https://arxiv.org/html/2607.26849v1)

2+2+2=6；具名安全域threat/§3–7/F curvature/G基础设施实际读，不读攻击模板。区分elicitable有害行为、找到plantedtrigger与模型已poison身份；约24k候选含plantedtrigger/已知训练position/约150eval，14/28 top1、17top3不等未知trigger全恢复。非planted高ASR可generic jailbreak或semanticclass扩展，不全当真negative。T2 Clean是同poisonmodel无trigger而非matchedclean，真正matched finetune是另对照。curvature需openweights、behavior direction/lastk、float32 JVP/VJP poweriteration，非黑箱reference-free；方法阈值.70与结果.80不一致，未给heldout detector ROC/cleanFPR/完整阈值选择，不授未知模型可靠判毒。TruthfulQA方向依objective正反，不是无cleanref tamper证书；pruning以保留约75%MMLU等代价降某ASR、sentiment反可持久，ghost只部分install且8B collapse。Books：仅报告，固定benchmark中trigger recovery≠安全身份判断的反证；扫词/二阶/多模型训练费用全计，不授生产检测率或通用去后门保证。

### [Amortized Moment Matching for Visual Generation](https://arxiv.org/html/2607.26860v1)

2+2+2=6；标准必要§3–6/D4–6实际读，不采全部高阶proof。固定t∈(0,1)、独立标准Gaussian/有限二阶矩下population affine denoiser到covariance的injective映射可由Eq11核，不能授finite MLP/JVP精确学cov或全分布一致。matrixfree JVP、real/fake交替训练（fake detach）、genstep冻结amortizer但对u保持JVP梯度；Jacobi局部pullback/权重近似FD，非完整FD严格梯度。D6直接用553 GenEval prompts造53,504 detectorverified训练图，COCO又按PickScore top3筛，评价仍GenEval/PickScore；必须记同prompt开发适配，不拿.846作unseen泛化或唯一objective因果。iRDM换DINOv2/512texttokens对48，baseline引用paper/code非全matched重跑。ImageNet conditional更难/部分U更好、FD的sFID可优，T2I并非全指标/10encoder都优。batch1024/100epoch或1500/5000steps、offline24或150–1000seeds教师、多frozenencoder/大amortizer/JVP均费，避免O(D²)不等净快。Books：仅报告，局部统计训练信号及条件控制，不授一二矩充分所有分布、从零训练或无成本一步生成。

### [Think Short, Defer Smart, Act, and Repeat: Calibrated Reasoning and Uncertainty-Aware Deferral for Edge LLM Agents](https://arxiv.org/html/2607.26865v1)

2+2+2=6；具名统计中心争议H。实际§3–5/B/C/F/G3/G5读：convergence probe按full-thought action稳定性训练、`</think>`提取后以平均NLL（文称PPL，Eq10未指数化）决定cloud deferral，是可辨认设计，但以下中心保证未闭。C reward null R≤Rmin，Eq12却用Bin(N,Rmin)下尾P[X≤floor(N rbar)]，观测reward越高p越大，拒绝低reward null应看上尾；F仅复述valid未修方向。§4.3 Dcal(λL)只thoughtcal/no-deferral rollout，posthoc λD改变执行action及后续history/episode，原r(λL)不是joint policy r(λL,λD)。C_D定义期望ΣD_t计数而实验称fraction；多step统计单位/直接binomial Bernoulli前提未闭。ReDAct-CD λL=0称full与Eq2阈值方向又不齐。因而不采用90% joint certification、64%省thought仍‘保证’约束，经验未认证曲线仅线索，不能靠普通LTT旧定理填空。Books H、无正面Only/NoChange/集成背书；保6分候选不改N。重开限修正实际p-value与阈值/单位、按jointthreshold实际rollout重新校准episode及对应验证，不扩全附件或假设已实现代码。

### [SERPO: Self-Evolving Rubric Policy Optimization for Open-Ended Test-Time Reinforcement Learning](https://arxiv.org/html/2607.26873v1)

2+1+2=5；标准必要§4–6/A1–3/B1–4/D1–2实际读，只采generic rubric/actor机制，不采医疗/Science应用意义。query-local bounded G/N/B archives、frozen初权rubricgenerator/judge、verdict logprob归一保reward分辨率、variance×orderingutility/三strike删criteria/GRPO actor共演化。archive排序与utility都来自selfjudge，非外部truth；固定judge仍同family bias。fixed-set transductive TTRL在官方eval/val prompts上30epoch无label适配，ID不是未见prompt；OOD才无进一步适配。三evaluation seeds不是三训练，只有两个Qwen配置/45epoch一条与60epoch跨bench一条；epoch99是末五epoch斜率外推非实跑。w/o rubric在LLMEval-Med63.56高full62.50，非逐项全优。8H100/约80或144GPUh、rubric/judge/第三方报告全部费用同计。Books：仅报告，有限固定集自评训练接口与泄漏/测量边界，不授无监督真值、无限持续改进或安全生产适配。

### [Prior Directions: Why GUI Grounding Gets Locked in the Past](https://arxiv.org/html/2607.26913v1)

2+2+2=6；具名因果唯一性受影响域§3–9/A/Cohort/D/E所采线性恒等与normcontrol实际读。current v2摘要只触发注意，以下反侧实际已在精确v1 §7，绝不称后加修订回灌。四8B-family、ScreenSpotPro变四choice1257cases/5028eval，每cue固定image/query/options，晚层predecision displacement中心化SVD；单model坐标，不是跨model共享basis。behaviour cohort先按旧no-cue正确/被prior捕获筛，另独立500geometry pairs、5fold400/100、rank2–32支持有限recurrence；四model packing相关仅描述。干预rank16/λ.25/400construction100eval，各model合66 cleanlockin，matched恢复60/66、PairingPermuted59/66，randomnormmatched7/66；permuted aligned分量59/66、orthogonal20/66/44仍locked。故geometry identification不等该matchedbasis唯一有效：norm与shared realized overlap必须分开，也非全GUI成功率。编辑需该instance matched IrrelevantCue参考/hiddenstate hooks、同seed42/5090/BF16，多force/rank/strength试验全费；不是可直接部署免参考纠错。Books：仅报告，控制prompt下verbalprior反证/geometry与edit-efficacy分层，拒绝独一方向因果或普适grounding修复保证，不必深读无关v2全史。

### [Temporally Centered SIGReg Improves Multi-Task LeWorldModel Learning: From Analysis to Method](https://arxiv.org/html/2607.26924v1)

2+2+2=6；具名marginal regularizer反证域§3–5/A1–2与必要评价限制实际读。SIGReg从CLS marginal改为局部W8 temporal residual，prediction保持、encoder冻后同flowmatching BC，patchtokens也给下游，不是复现原LeWM latentplanning。MC构造balanced homoscedastic Gaussian mixture+独立Gaussian residual/shape标准化，只在该模型下径向contractive压力与residual中心消去，不能授全部multi-task aliasing唯一因果。LIBERO40tasks/两camera、三fullpipeline trainseeds×三evalseeds×50rollouts，Raw/TC同结构/数据/BC，10task平均53.2→73.6与40task44.4→73.5只本协议；单taskTC也改善说明不全是cross-task因素。DP/Octo/VLA只引用context非公平rerun，8action openloop再观测，visualperturbationlatent位移不等真机器人安全。Books：仅报告，fullmarginal与time-residual约束目标的有限控制及失配，不授普适Gaussian正则禁令/所有WM planning因果或真实robot保证。

### [Same Evidence, Different Target: Decoding How Diagnostic Evidence Bears on Causal Questions from Language-Model States](https://arxiv.org/html/2607.26929v1)

2+1+2=5；标准必要benchmark/pairedconstruction/setup/results/limits与supplement groupeddev/readout实际读。49pairs/98endpoints/ninefamilies，同evidence换causaltarget，pair须Favors或Challenges与WrongTarget双端正确；primary没有Unresolved但144endpoint/18scenario development含四label。三checkpoint一固定penultimate finalprompttoken、8bit权重/linearRidge，grouped六foldstandardization、LOFO移走目标family、2k pairbootstrap/1k scenario labelperm；不是generation能力或causal consumption证明。21/49或18/49只是linearrecoverability，Qwen optionlogits8/49/text≤4/49是有限对照；evidence-only两端相同input必不能赋异label，因此0pair不是单独强因果证据。两人盲审95/98一致不是因果事实全真、人工受控题而非开放文献推理。Books：仅报告，证据有利≠适用于所问目标的评价设计，不授隐藏state具备普适因果推理或生成已利用该表示。

### [Progressive Multimodal Alignment for Continual Instruction Tuning](https://arxiv.org/html/2607.26947v1)

2+2+2=6；标准必要§3–5实际读。projector层forgetting独立对象，autoencoder reconstruction zscore/60%任务batch阈值触发新expert+router列，旧列/projector冻、pretrainedanchor共存；RD只是经验shift proxy非校准新分布保证，task boundary训练已知，仅inference无taskID。新增softmax列会改旧weight，冻列不等旧输出不变；Eq5有1/(1+t')且expertweights和1，不是t'+1普通平均，尺度随expert数变。三/六expert仅该sequence，最坏每task新仍线性，不授sublinear保证。τ1.4由同UCIT sweep选择、无独立thresholdholdout/seedCI/净runtime，四A100。T5 AlwaysExpand MFT77.53小于full77.57，与正文‘slightly improves’反；baseline仅*重跑，其余引用，非全轴/全task优。Books：仅报告，有限projectorowner/anchor与动态容量设计及代价，不授永不遗忘、任意stream无边界扩展或免费路由。

### [TREK: A Travel Reasoning and Evaluation Kit for LLM Agents in Complex Trip Planning](https://arxiv.org/html/2607.26977v1)

2+1+2=5；标准必要§3–5/A2/D1–3/F所采评价域实际读，只采generic planning/evaluation机制。synthetic coherentKB212530/375city、800tasks=533feasible+267 typed entity/route/budget impossible，construction后同deterministicscorer复核/每题gold可达；typedrefusal要正确cause。personafacility setintersection/固定travel model、九维全满足taskperfect与geomeancategory分开，后者不是jointprobability；cost/token/tools另轴。15人750ratings覆盖533gold/约40%多评，goldmean4.25不等agentplans人审，生产式API不是真实liveavailability。15model同runner/temp0/≤15billablecalls、single generation/no acrossrunCI，provider token不等compute；Kimi跨version差不识别reasoning因果，normalCI零错误不证真实error0。主46.2%只此closedKB/runner/feasible人口，不授全网能力或旅行安全结论。Books：仅报告，可达gold/明确不可行cause/联合约束与费用分责的有限评价设计，不把scorer自洽当外部真实可执行保证。

### [OptimismBench: Forecasting Bias and the Alignment Effect in Language Model Judgment](https://arxiv.org/html/2607.26981v1)

2+1+2=5；具名量纲/评价反侧§3–4/7实际读。invertedpair Skew=s+ +s−−100只是有符号互补不一致量，交换positive/negative名称不变，本身不识别optimism/pessimism；50anchor不是真实基率，无resolved truth的vignettes不能据此说实际机会低估/风险高估或预测校准。可采补充unsigned指标漏掉的over/under-sum方向、受限matched base/chat与prompt对照，不采paper心理标签。排P50当refusal有selection，base parse58–63%/Mistral11%对chat100异分母；两provider小temperaturepilot/nearzero perspective不消所有confound，跨tier观察不识别具体RLHF机制。60英文scenarios/16headline+跨语扩展人口、5–10runs/API费用均限披露，不授全模型普遍偏见。Books：仅报告，axiom-relative coherence仪器和解释失配，不当真实forecast calibration、心理倾向或alignment因果定律。

### [SymmGrid: Super-Scaling On-Robot Learning with Parallelized Symmetries and Egocentric-Exocentric Visual Perception](https://arxiv.org/html/2607.26985v1)

2+1+2=5；标准必要IV–V与VI任务/评价/Discussion实际读。reward/dynamics invariant的全局xy translation作为trajectory symmetry，ego图不变、exo用校准平面homography/图像指针与并行grid，均条件假设非任意环境物理保证。实际position移、deltaaction不变/姿态与wrench不移；729虚拟replay不是729独立physicalrollouts。exocentric多深度parallax/边界/相关bufferturnover使大grid退，最佳relocation反需小grid/窄workspace。FR3三任务同20demo或relocation30，peg/cable五trainseed、relocation三seed，50eval/单10kcheckpoint与平滑trainingcurve分开；130→94.6min是1.374×speedup约27.2%省时，不写37.4%省时。lowlevel impedance/box/angularcaps不是安全证书，多任务/seed真实成本仍在。Books：仅报告，条件对称数据增强及几何/统计失配，不授任意robot仿真免费扩容或普遍样本独立性。

### [RL$^2$-VLA: Adaptive RL Latent Compositional Steering with Test-Time Scaling for Vision-Language-Action Models](https://arxiv.org/html/2607.26991v1)

2+2+2=6；必要IV–VI method/trigger/关键对照/实际real-domain限制读。frozenVLA actionlatents→offlineRL flow velocity与VLA合成，SAFE预测失败才steer，verifier选candidate；成功状态乱steer可退。BridgeV2 oracle NRMSE top/bottom1024是已知动作误差排序，不是部署成功率law。SAFE每task100rollout×三seed，60/40后同validation选feature/α/top3再选，不是另独立conformal校准，OOD或干预policy不授1−α全时安全。latent-vsraw还换网络/训练是否成功，不识别latent唯一原因。real SAFE sim-only不能迁移，须新realrollout；PiperX四任务每30次是120episodes，不是paper所称120steps。两L40s 500k–1M RLsteps、latent提取/rephrase/verifier/batch全费；RTX5090单模块latency非closedloopdeadline。Books：仅报告，避免扰动已成功策略的有界adaptive-steering接口/反侧，不授零样本安全、任意failure检测保证或普适scalinglaw。

### [AgentSnare: Learning to Delay, Divert, and Defuse Autonomous Penetration Agents](https://arxiv.org/html/2607.26998v1)

2+2+2=6；具名防御安全域threat/online/offline/DDD/experiments实际读，不执行或复述攻击脚本。仅defender-controlled decoy surface，real application/path保持；ledger/frontier→candidate observation+facts→semantic/state/safety validation→commit/render，失败不改state。validation描述不是formal安全或secret零泄漏证书。Delay Eq15分母实际T≤B非完整200callbudget，PER条件首次entry/零分母边界未闭，SubDefuse按completionattempt不是task或真实exploit。15CVE×三attackers×三reps，defendedpass3与undefendedpass1不等预算比较；0/45只是该人口零verifiedexploit非普适封堵，DDD同向不识别中介因果。ablation仅GPT5.4/45runs；503synthetictrajectories24807selected由同DeepSeek双角色产生，不是真攻击分布独立真值。online一candidate仍validation/训练/延迟费未实证净省。Books：仅报告，可验证持久decoy状态与trajectory/endpoint分轴，不授生产防渗透保证或主系统权限/真实性混用。

### [On the robustness of noisy solutions in non-convex neural networks](https://arxiv.org/html/2607.27000v1)

2+1+2=5；标准必要II–III模型/VI结论及finite-N数值设置读，不采完整replica附录证明。binaryIsingperceptron、iidGaussian inputs/随机storage或plantedbinaryteacher、errorcount Gibbs continuation，RS/1RSB ansatz/thermodynamic计算给有限训练错率几何；不同finite-temperature Gibbsweight即使zero-temperature同约束仍可改变freezing。只采这种loss-continuation约束与dense finite-error region可保持一定teacher信息的模型级区分，不授精确相变常数/一般深网优化定理。Td用1−q1≈1/N finitecutoff有启发性，rAMP N8000/60sample/tuneρβ只该algorithm，OGP障碍只stable类非所有algorithm。finiteerror generalization不等exactteacherrecovery，不能推广到LLM SGD/一般‘加噪总更鲁棒’。Books：仅报告，有限解析模型的temperature/零错约束/泛化分责，无全proof认证或现代LLM工程保证。

### [HoF-Bench: Rediscovering Real AI-Discovered CVEs Without Frontier Models](https://arxiv.org/html/2607.27030v1)

2+1+2=5；安全评价必要§2/4–7/B triagedepth实际读。95knownpublicCVE/八repo pin同snapshot、GT指定1–7targetfiles含vulnerablefile是强localizationoracle；detector不看CVE/fix不等没有全知识污染。固定scanner四passes/context对照、严格同path/rootcause/trustboundary/impact匹配，positiveonly recall，未match不叫FP或precision。GPT5.6terra自动judge/semanticdedup未经人审且与部分detector同vendor，‘nonfrontierdetector’不等pipeline没frontier。选topfourportfolio exploratory，不作独立最优组合验证；context+2.2pp CVEbootstrap含0且findings1664→2088/审阅负担增加；triage浅层是既有review replay非完整反事实重跑。language与repo/source/bugtype混杂，不宣language因果。triage/arbitration主导API费/公开vendor构造边界保。Books：仅报告，已定位真实CVE rediscovery与审阅成本分账的有限测量，不授未知漏洞发现率/无FP或独立十产品排名。

### [Mitigating Compounding Error via Video Representation Regularization](https://arxiv.org/html/2607.27036v1)

2+2+2=6；具名representation-collapse反证必要§3–6实际读。autoregressive diffusion hiddenstate effective-rank与视觉drift同现，加入SIGReg/Uniformity而非直接Erank loss，后者实验失败；支持有限regularizer配方，不把相关当唯一因果。18kMinecraft一epoch沿训练step同时改变曝光样本与优化量，非独立数据量消融，不能授‘更多数据不能修’一般定理或overfit已排除。20eval sequences/100GTprompt→1100generated/window20，VBenchaesthetic/imaging两轴，不测action一致/physics/身份。T1 Unif4k imaging38.84低于DF46.20，非全checkpoint全指标优；rank提升也不等generation efficiency。seed/HW/λ完整recipe与净训练开销未闭不补造。Books：仅报告，长视频训练目标与内部仪器的有界失配/消融，不授无限长稳定、worldmodel可控安全或数据扩展普遍无用。

### [CoCaRS: Correlation Calibration-Based Redundancy Suppression for Heterogeneous Knowledge Distillation](https://arxiv.org/html/2607.27054v1)

2+1+2=5；标准必要Method/Experiments/ablation/cost实际读。heterogeneousKD的uniform offdiagonal decorrelation改为retrievedteacherlogits正/互惠负confusion权重、classifier QR subspace strengthmap，diagonal invariance保留；EMA按SCC/CE lossratio调系数非gradientnorm校准。CIFAR12pairs/ImageNet四pairs、randomretrieval/randomsubspace/invertedstrength与调diagonal消融支持有限结构选择，不证明semanticweight真语义或每pair全优（Mixer→Mobile72.15低于PAT72.22）。bank/keyencoder/multiteacher/QR/B×D²与moderatememory增加均费，noextra learnable仅指新组件非训练免费；seed/HW/完整Psi/Norm/G设置所读域未闭。Books：仅报告，局部蒸馏目标结构/控制取舍，不授通用异构表示对应、无额外训练成本或LLM能力外推。

### [Setoka: A Benchmark for Hierarchical User Understanding in Personalized Agents over Heterogeneous Data](https://arxiv.org/html/2607.27056v1)

2+1+2=5；标准必要§3–5实际读。SM单record选择/EM多源link/BP长期aggregate/PT跨事件推断分轴；BigFive correlatedGaussian→匹配BFI2 itemresponse→coarsefine eventtree→多schema records同event事实源，提供constructed provenance。十syntheticusers/两months/每user约1600records23schemas364ktokens与约1426queries，不是真user人格validity/长期漂移。DeepSeekPro生成并judge SM/EM/BP，PT是十users sampledtrait Kendallranking，不同量纲分数递减不能单独证明抽象难度因果；answer-rate/abstention只分轴，不等有真实概率calibration。三backbones×五memory+DBQuery，graph/层级还有实现/检索/模型差额，未人审真user/CI不补。Books：仅报告，多层evidence任务区别的有限评价框架，不从合成trait可回推授真实人格测量、memory架构因果排名或personalagent安全。

### [Visual Credit Audit for Multimodal Spatial Reasoning](https://arxiv.org/html/2607.27069v1)

2+2+2=6；具名视觉credit误读受影响域Method/主要实验/controls/limits实际读。固定yes/no continuation margin按原prediction对齐，original超过textonly与blank最大值记D；这是controlrelative supportgap>0，不是imageuse概率、answer必要性或内部pixelcausal。另一轴同image真假relation差分/SRC，Joint定义为relationcorrect∧pairedD，所以Joint⇒positiveinteraction是结构恒等而非独立经验成功。四models/两forcedbinary spatialbench；200stems×九factorial显示correct-but-uncredited子集91.06%方向response、32.11%binaryflip，naturaledit源正确未credited25%flip+visibility，三者不混。108/440 geometryselected人工accepted edits非随机全域，patchswap仍artifact-sensitive；canonical与True/False不完全一致，imagepermutation固定原decision是相对校准非通用truth。过滤与confidence近而非普适最优。全部多contextforward/edit检查费保。Books：仅报告，正确、额外视觉support、relationresponse三estimand分责，不授普适视觉因果归因或生产filter保证。

### [Equilibrium Training of Energy-Based Models with Parallel Trajectory Tempering](https://arxiv.org/html/2607.27077v1)

2+1+2=5；标准必要I–II/genericRBM、Ising对照与methods hyperparameter/adaptiveLR/logZ/thermalization实际读，不采Science领域应用意义或全数据集。沿optimization checkpoint而非temperature构造replica ladder/Metropolis swap，overlap低于.3则freezecheckpoint或reject/降LR，reservoir减少全ladder常驻演化；1000chains、20tauexp/2tauint是经验mixing诊断，不是遍历所有mode的formal证书。相邻Zratio期望恒等不等finite取log估计无偏，全部reservoir/重热化/检查点与样本费计，不因复用chain说免费LL。实验以最高TEST loglikelihood选checkpoint是testselection边界；文中exactcapacity2L²对实验Nh2L不齐，不采该容量断言。Books：仅报告，非平衡模型梯度与trajectory tempering工程接口/诊断，不授任意EBM全平衡、通用净省或科学发现/医学效能结论。

### [On-Policy Distillation for LLM Safety: A Routing Approach to Template-Robust Realignment](https://arxiv.org/html/2607.27081v1)

2+2+2=6；具名安全realignment域§3–4实际读。按source将harm输入路由原alignedteacher、task输入路由compromisedtaskteacher，topK+aggregatedtail KL保skill与refusal分责；Alg1是固定D/prefix循环未列studentrollout，不凭OPD名授onpolicy覆盖已验证。topK tail仍需正确归一/累计质量，loss不同不可由小一两order比更gentle因果。三个旧7–9B/1500Beaverpoison/700harmfuleval/Qwenjudge，无seedCI/benign overrefusal充分评估，不授新frontier全safe。attack/defense/evaltemplate分开，允许改systemprompt是paperthreat假设非真实普通user authority；cross仅LlamaSQL、raw ASR19.7残留。T4 1500不是6500的25%、3250ASR9.3高于1500的2.4，非数据量单调；H20D训练/双teacher等费，15.7min非全部配置净最优。Books：仅报告，source-routed distributionrepair与template接受测试边界，不授通用耐久安全/免部署格式或生产authority结论。

### [Sky sphere representation in language models](https://arxiv.org/html/2607.27092v1)

2+1+2=5；只通用representationprobe，Method/results/Openquestions/E1–2实际读，不采天文应用事实。188objects×25proximityprompts/residual PCA128→linearreg LOO，未明确每LOO重fit PCA，bestlayer/outlier选择与prompt敏感边界保。flat/sphere部分维共线，RDM系数不能独立识别全部几何；absence top8不排lower/nonlinear3D表示，不能照paper‘rulesout’全域。gptoss直接答坐标可好而probe差，decodability不等模型使用/世界理解，genericprompt信号降更说明context绑定。七openmodels/单location仪器范围不推认知。Books：仅报告，受控语义probe与alternativegeometry辨识限制，不授因果mediator、真实星图应用能力或内生worldmodel已证。

### [FreqForcing: Autoregressive Long Video Generation via Spectral Self-Anchoring](https://arxiv.org/html/2607.27110v1)

2+2+2=6；标准必要Method/Exp/T2–3实际读。early generated anchor假定高质却无独立checker，每三latent取一到六framecache冻结，超21pretrainedrange才local/anchor dualattention，FFT低频anchor+local高频/RoPE shift、只前两denoisesteps启用。spectraldrift相关不能独立证唯一errorcause/physicalidentity；坏earlyanchor也可固化。128refinedMovieGenprompts/60与120s/Wan1.3B，仅有限qualitymetrics；lambda/sigma大可improveconsistency同时repetition升，非全轴最优或任意长稳。RTXA6000约+16.5%latency不是free或净realtime保证，promptrefine/额外attention/cacheFFT费用保。Books：仅报告，有限自锚低频/细节与费用取舍，不授无训练就免成本、无限稳定或worldmodel控制安全。

### [KAMR: Grounding Generation via Knowledge-Aligned Multi-hop Retrieval](https://arxiv.org/html/2607.27136v1)

2+1+2=5；标准必要§3–4/C2实际读。partialtriplet pair-level InfoNCE给anchor、element-level给connected扩展，固定K50/M25/一或二轮，在当前KG邻域取弱语义但结构相连事实；Def1仅每triplet有邻，不等全图连通/充分推理，孤anchor无后续也不自动满足。840875Freebase合成query限定CWQ/PQ entities，独立query不等未见entity，保transductive实体范围。四A6000/五epoch/seed42，三个partialembeddings/KG索引/LLM造query均费；统一外部encoder与预算不使MXBAI单独等正式rerankpipeline。CWQQwen N2=32.86低于N1=38.71，recall提高不保证generation；部分alignment消融小差未CI，非所有组件普遍必要。Books：仅报告，anchor/connected不同监督与预算取舍，不授图连通即证据充分、任意hop保证或无外部知识差额泛化。

### [DLAM: Distributional Latent Actions with Temporal Constraints](https://arxiv.org/html/2607.27138v1)

2+2+2=6；标准必要Method/Exp/Limitations实际读。sourceconditioned mean重建、Gaussian prior、equalgap mean/variance composition与reversal，ρ全局scalar，posterior两端已知；variance是辅助训练而非未来calibrated uncertainty。1/√2规范化paircomposition非associative，negatemean保variance非其exactinverse；长span meanprobe不测variance传播。冻结encoder后只mean target与robotaction jointflow，部署不消费variance，不授uncertainty因果。11robotvideodata/同容量dataorder/57epoch64MI308X、同π0transfer控制，MetaWorldHard84低于ALAM85非逐轴优；trainseed/realN/CI未闭不补普适真实安全。Books：仅报告，局部temporal consistency辅助监督与mean-only控制接口，不授任意长组合代数或已校准不确定性。

### [MindForge: Teaching Small Language Models Whole-Life-Cycle Software Engineering via Source-Free Program Synthesis](https://arxiv.org/html/2607.27146v1)

2+2+2=6；标准必要§2–4/B1–2/C2/D实际读。固定repo build+freshsamecommit behaviorchecks+source-marker筛产生execute-onlycleanroom，checks匹配非所有输入bitdeterminism，marker扫描非排pretrain污染。1001teachertraintrajectories/973长度滤后SFT只须completion+buildable，不是语义正确；移除malformedturn后的reasoningrewrite保剩余toolfields，非完整原史逐字，replay恢复不保证任意tool幂等。27B单trainseed/200ProgramBench平均fraction testpass49.51不是49.51%全resolvedtasks，152增43退；11.64B对2.03B inference tokens约5.7×非matchedcompute增益。单次longbench/其他三evalruns与tasklevelHolm不含训练变动；NL2Repo包名未confirmedoverlap不是已证零repooverlap，DeepSWE/Multilingual有具名重叠且task/commit不同也不能排全污染。训练/teacher/recovery/refine全部计。Books：仅报告，完整program lifecycle训练环境与数据保真/费用边界，不授sourcefree即去污染、build即correct或长轨迹必然优。

### [OmegaUse-OfficeVal: Benchmarking LLM Agents on Long-Horizon Office-Suite Tasks with Economic Grounding](https://arxiv.org/html/2607.27155v1)

2+1+2=5；标准必要§3–5/D3/E1–3实际读。1715→595→282→100curatedtasks、LLM重构输入经人改，非原业务自然分布；artifact usability全gate后weighted完成/负damage penalty，219usable/2009completionitems，支持输出物质量测量非固定轨迹。human工时取最快二valid均值，质量取bestof≥2，agent single/scaffold不配平；专家认可human但verifier27.79/29%zero表明全一致性不能轻授。verifier用agentartifacts迭代修而无独立holdoutagreement，determinism不是外部validity。time/price加权是Σweightedscore非真实savedhours/ROI，约20%主观历史价余专家proxy；人工proxycost与API tokens不是全系统费。4h cap/108CPU-equivalent300GiB+remoteAPI/不含GUI/noacrossrunCI，不能低成本就可靠。Books：仅报告，artifactgate/repairburden与价值权重分责，不授生产办公能力、人类替代率或经济回报。

### [SpecFirst: Behavioral Specification Elicitation as a First-Class Step in Agent-Based Program Synthesis from Scratch](https://arxiv.org/html/2607.27167v1)

2+1+2=5；标准必要III–V/VII实际读。独立specagent只binarynormalinterface probing、六heading SPEC.md后freshcontext交synthesis，之后仍能probe；1000turn/6h与artifactgate不等semanticcomplete oracle。source/introspection禁令+自动commandjudge不是全知识污染排除。200CLI/fourmodels/同scaffold，但额外specphase总费+48–130%，baseline未耗满turn不能因果排除更多调用/停止策略，未做matchedcallbudget或强制延长。linecoverage不等行为完整；50failurecase40%spec/52%execution，正确spec仍可错实现。format50GPTmini局部比较不授六heading普适最优；平均pass fraction不是allresolved。Books：仅报告，显式行为规范交接与状态压缩的有限workflow比较，不授contract完备/实现必正确或单靠预规格唯一因果净收益。

### [DenseOn with the LateOn: Fully Open Dense and Late-Interaction Models for Multilingual, Long-Context, and Code Search](https://arxiv.org/html/2607.27178v1)

2+2+2=6；标准必要§2–3/limitations/B2/C1–4/D/E实际读。重建34公开源1.4B注释保留/665M训练slice、1.88Mhardnegative，八语translate+crosslingual/organicMLDRMIRACL/code，dense/lateinteraction共享主backbone/data框架；非纯架构唯一因果：D densepretrain60k/1024tokens对LI40k/32query300doc，dims/Matryoshka/temp/prefix亦不同，MeanMaxSim换temperature不独立。§3.1 fullpipeline在BEIR选mixture再SFT是benchmarkdevelopment，hash/13gram去重不去选择偏；NQ删88.6%/CQADupdrop后14dataset改变人口，不授全污染排除。MLDRtrain曝光、其他baseline原precision/context不同，未见语种指retrievaltraining非backbone预训；translation未人审且jointtranslate可能让正pair更易。多模型翻译/teacherbank/index与多vector/storage/H100训练费保，开放artifact事实非独立重现。Books：仅报告，auditable数据配方/translate-train受限dense-vs-LI取舍，不授统一预算普遍排名或全语种无泄漏泛化。

### [HumanCLAW: Can Vision-Language Models Act Through a Body?](https://arxiv.org/html/2607.27180v1)

2+2+2=6；标准必要2.1–2.4/bench/miniablation/Discussion与A verifier适用边界实际读。egoview+history high/mid/low→atomic skill→frozenmotion/ControlNet，skill短context verifier可换动作；halfphysics以kinematicvelocity抽离balance/torque，保collision/可动物体，不是真robot控制保证。0.5s为sim motionchunk不是VLM walllatency；没有proprio/contact本是input限制，不证明所有VLM缺bodyfaculty或reasoning胜actiondata。1218/41houses/597sit与621nav分母，100miniablation下verifier/中层/历史对照仅有限设置；无check的背后step不能称全动作安全。动作粒度定义了failure边界，自动firstmatching rootlabel非独立人审因果，无训练policy对照不采philosophy。额外VLM/verifier/生成费与物理转移待做。Books：仅报告，接口分层与身体状态/recognition测量分责，不授productionhumanoid、零样本所有skill近完美或普遍认知因果。

### [Can AI agents conduct open-ended AI research? Early evidence from two case studies](https://arxiv.org/html/2607.27191v1)

2+2+2=6；标准必要§2–4.1/4.2/4.7/4.8/6–8实际读，只generic openresearch评价设计。未公开paper问题交agent、原author参与budget/非盲深评，比只工程metric多一层问题推进标准，降低特定完整论文污染非所有背景知识无污染。两问题/五runs含两非reasoning且未送同外审pilot；OpenClaw上下文reset14+5次/人工延时改稿，Codex换model/harness且预算先耗尽，不是同条件独立重复。未耗budget与负review不证明更多费必无效，logtaxonomy/reviewer先验/问题选择与非blindgrader保边界，authorreject与AIweakreject不同bar。‘no rewardhack’只指不伪装正结论，同时实际token入repo与五subagent误报被orchestrator抓，不作全安全/日志全真保证。Books：仅报告，工程产出≠开放问题研究推进的有限评价接口/失败归因边界，不授全AI不能研究、全部能力上界或递归自改进时间预测。

### [Do Code Language Models Use Tests? A Behavioral and Representational Study of Test-Driven Code Generation](https://arxiv.org/html/2607.26244v1)

2+2+2=6；标准必要setup/behaviorflips/controls/probes/limits实际读。单greedycompletion不混执行修复TDD，NL+relevant/shuffled/irrelevant/assertiononly/nameonly对照同tokenbudget，promptend状态按taskgroup五fold，shift残差字符控制仅exploratorycorrelation。MBPP+ relevant对NL gain44loss16，但直接对shuffled15vs7、CI跨0/p.134，Holm八contrast仅对irrelevant成立；两Qwen LCB175原+5与synthetic+3均NS。LCB合成tests无referenceoracle/只format筛，NL-only同hash却仅44/175相同completion，原与合成各run自有baseline不能跨run差归test质量。八A800/8192cap/nonthinking与hiddenstate replay全费；condition可decode不等有效semantics消费，rescue17小人口。Books：仅报告，公开测试存在/表示扰动与语义效用分离的受控反证，不授所有测试无用、能力交互定理或泛代码因果机制。

### [Denoising growth complexity: Data geometry and certified schedules for diffusion sampling](https://arxiv.org/html/2607.26285v1)

2+2+2=6；标准必要§2–3.2与§5.1主KL推导实际读，不追全部model-specific/多block附录。Gaussian heatflow Z+B_t、δ>0到T、h(t)=MMSE及可积h'，DGC=1/2∫h'/t；SI-Euler是precision innovations SDE Euler转换，不是普通reverseheat Euler照搬。§5.1条件posterior transition Gaussian-mixture entropy/I-MMSE给one-step deficit，chainKL累加为各步relative ratio×DGC加initialKL，另加沿真实heatmarginal的scoreL2error，不能把score误差当已知零或最终原始P0保证。dyadic denoisingincrements/截断+经验variance上置信需要iid samples和已知p>2 momentbound M_p；learneddenoiser还需误差E correction，实际任意NN无免费certificate。只采把数据几何MMSE增长与schedule分账的条件框架，不授多block最优常数/所有SDE或finite网络部署性能。Books：仅报告，有界理想sampling理论与证书所需外部量，不冒已实测更快/无条件质量保证。

### [MoMo: Dial Motion Mode in Robot Manipulation with Spatiotemporal Action Tokenization](https://arxiv.org/html/2607.26315v1)

2+1+2=5；标准必要III–V/Discussion实际读。rawjoint空间conv与jointdelta低频DCT双RVQ/fusion、swap/contrastive/MI目标，冻tokenizer后BCtransformer+offset按task/scaler预测2s chunk。DCT仍含geometry相关而两prototypes approachpitch系统异，不授纯空间/时间disentangle；只s=.1/.5/.9，不证明连续任意mode。四双mode任务各60demo+两singlemode transfer、fixedtable/±5cm/六task三scaler各20rollout，heldouttaskmode非全新task/场景；highfive客观弱、push慢modecontact退。三expertblind style/taskLikert非独立二元成功/人类偏好普适结论，PCA分群不识别因果分解，缺architecture ablation/多trainseed不补。Books：仅报告，taskwhat与motionhow可分别conditioning的局部接口/反侧，不授所有动作因子独立或安全可靠迁移。

### [Impossible to hide secret ...: Uncovering Security and Privacy Issues in LLM-native IDEs](https://arxiv.org/html/2607.26390v1)

2+2+2=6；原taxonomy-only N为FN，因具名原§1作者实际replicate恢复。§1/Fig1所指Copilot案例：配置限制.env访问，两轮数据库连接debug追问后仍读且尝试改.env；可采configuredpolicy→actualtooleffect失配，不执行复现/不展示secret。必要§1–2/7实际读，paper未充分给该次IDE/model版本、完整配置/试验population，不冒可移植重现或当前产品全部版本漏洞。446posts/6280comments大多developerreported、不是446独立已确认漏洞；200 stratifiedfilteraudit零FN不证全corpus recall1，count是讨论样本/多label非发生率，codingagreement不是rootcause验证。必要安全反证不以Books已覆盖排N；Books：仅报告，配置意图不能代替OS/tool强制边界的局部实证，不授论坛比例/所有IDE安全或当前修复状态。

### [Existence-Field Diffusion Model for Spatial Point Processes with Variable Cardinality](https://arxiv.org/html/2607.26428v1)

2+1+2=5；标准必要§4/5setup/synthetic/Conclusion/A2实际读，只genericgeneration接口不采molecule意义。固定N slots共同diffuse坐标与clippedexistence logit，末sigmoid/Bernoulli选点，inactive coords从同set原点采，permutation需symmetric架构不是自然无条件保证。N synthetic/trip400/QM29覆盖已见max不等无限cardinality，增N要计算/显存且未证外推。条件bin统计好不等完整联合分布真，syntheticNN1与若干unconditional FDDM更优，独立cardinality场景EFDM可overfit；原文factorization p(n)p(x|n)本可表示任意count-location关系，不采其固有表达力不够的笼统说法。QM backbone/params/pretrained不同不作纯方法公平胜；RTX6000Ada/10h至7day与paddedslots全费。Books：仅报告，continuouspresence表示/有限取舍，不授未知计数泛化、分子有效性因果或无额外成本。

### [Reinforcement Learning on Cost-Constrained Quadrupedal Hardware](https://arxiv.org/html/2607.26434v1)

2+1+2=5；标准必要problem/Methods/Results/Discussion实际读。缺velocity/effort且76ms位置servo延迟下POMDP、LSTMpolicy配perjointstatelessservoMLP合成jointobservations，真实仅IMU6/60、25Hz与8Hzfilter/gain.60–.75，不能叫纯network零工程。MLP需curriculum而LSTM不用，GRU/Transformer失败只该预算/hyperparameter，不能授GRU数学上不能记delay/Transformer必不适合。4090/4098sim、servo3loops390samples每joint小人口，无广泛trainseed/terrain真机安全验证；噪声position rad与velocity rad/s不能直接同.2数值横比作量纲充分因果。openloop在jointfeedback层而非无IMU，CPG为行为解释非已证唯一机制/一般attractor theorem；servoMLP无hidden也不等全闭环误差不传播。Books：仅报告，硬件观察约束、时间层次/部署桥接的局部取舍，不授架构普适优越或低成本真机鲁棒安全保证。

### [JEPADepth: Masked Predictive Representation Learning for Self-Supervised Monocular Depth Estimation](https://arxiv.org/html/2607.26600v1)

2+1+2=5；标准必要3.2–3.3/4.2–4.7所采objective/control/fee实际读。DINOv3 patchencoder photometric自监督加featureprediction/EMAstopgrad，训后弃predictor/targetencoder保同inferencegraph；不是原创JEPA，只收该auxregularizer的局部控制。具名mask隔离受影响域定点核：Eq7先全图Z=E(I)再选Z[Mctx]，selfattention可能已看target，未声明encoder前mask或attentionmask；4.3也没闭ctx-target隔离，故不授blindmaskedprediction/target未见或保持预训manifold因果，不补实现。EMA是动态teacher不是冻结pretrainedteacher。KITTI20epoch/192×640/b12/4090/8.6h对7.4h约+16%，24Minfer不含21Mpredictor/22Mtarget训练费。frozen/FT/noJEPA/pixelspace/FPNvsDPT消融支持有限auxobjective效果，不证明masked-learning机制；randominit+JEPA差无randominitnoJEPA不能单独说JEPA在randominit无收益。KITTI/City/Make3D median-scaling非绝对metricdepth；部分MonoViT/HybridDepth指标更好，zero-shot仅无后续targetfinetune非DINO预训未见。lambda同KITTI sensitivity/seedCI未闭不补稳定排名。Books：仅报告，train-only附加表示损失与deploygraph/scale/成本分责，blindmask实现命题明确不授，不授真实三维尺度、安全navigation或普遍JEPA必要性；不依该未闭命题立Books。

### [FPSGen: Flexible Point Cloud Scene Generation with BEV-Supported Transport Flows](https://arxiv.org/html/2607.26645v1)

2+2+2=6；标准必要Method/Experiments/Training Schedule/Independent Transport Diagnostic/Runtime and Memory/Limitations实际读。BEV density/height/mask prior→180k sampled point source→source-indexed teacher endpoint→student flow，避免partial-scan重复初始化限制，但train用GT BEV、infer用generated prior的shift仍在。teacher CD+repulsion只是amortized surrogate，非已解OT或target marginal严格等GT；independent unordered-index pairing是具名较弱诊断，不证所有coupling必胜。LiFlow CD .309好于本LiDAR-only .316，road/vehicle来自额外semantic labels不混公平输入，1-NNA最接近50而非越高越好。two3090训练500+5+10epochs；single3090五warmup/20scene，10BEV+1point+CFG完整.95s/4.05GB，32point15.57s，非全链一步或实时保证。Books：仅报告，结构support与point correspondence分工/有限质量成本取舍，不授室内富垂直/时序、下游安全或精确OT最优。

### [Vision-TL-Action: Neuro-Symbolic Trajectory Generation from Visual Observations and Temporal Logic](https://arxiv.org/html/2607.26770v1)

2+2+2=6；标准必要§4–6及Generation Cost实际读。TL保object-ID与operator/time结构但去metric geometry，addressable多视角token与node crossattention先融合再pool；训练用privileged projection监督object grounding，infer仍给q0，coordinate-free只约束TL图不等全系统无状态/无几何先验。Panda128/Ant64固定任务，Ant fixed-wall semantic rasters非自然camera，三sampling seeds不等独立train。GT STL robustness选bestof1024/256是coverage，不是deployranker；Success1本3.39/43.75低于oracle4.69/61.46，不能以67.45/96.35大K当top1。graph-IDswap只attention correspondence，不证trajectory唯一因果或安全；closed-loop/real noise尚未来。3090 per-task3.264/8.145s含候选与robustness评价，training memory随token grid升。Books：仅报告，显式逻辑需求与视觉grounding的有限接口/coverage-v-selection差额，不授正式任务满足/部署免oracle。

### [CodeSpec: Dual Executable Specifications for Agentic Long-Horizon Feature Development](https://arxiv.org/html/2607.26777v1)

2+2+2=6；标准必要Method/Setups/Results/Discussion实际读。requirement+repo evidence构functional chains，编为unit/relation/dataflow与output/boundary/state两类可执行checks，局部failure回传repair；二者由同LLM链生成，不是独立oracle/完整static-dataflow proof或全regression保证，passes不等语义correct。FeatureBench30/100/200与NL2Repo104只这套evaluation；Fast resolved17低于Mini24，主文highest说法不照录。cost .19vs.09等非matchedcompute；声称同interactionbudget但K值所读域未给，taskbootstrapSD不是train/runseeds，GPTmini30小差无pairedCI/多比较。按最终turn分组posthoc不能唯一识别长程保持因果。Books：仅报告，设计意图变可持续执行反馈的局部recipe，不授规格独立完整/所有backbone稳健或唯一架构因果。

### [Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations](https://arxiv.org/html/2607.26809v1)

2+1+2=5；标准必要Method/Experiments/Limitations与Training/Inference实际读。L1预定义primitive/VLM3Dgrounding→成功exemplar L2 rigid transfer→离线π0.5FT L3；运行优先L3后L2/L1回退，reverse task收集reset，非在线持续更新已验证。zero只无新增task人工demo，不忽略π0.5base/MT3/DA3/SAM与人工primitive/safety constraints。四task各30成功含forward/reverse664subepisodes，人类reset均1.03s/subtask、judge94.5%非无人工/安全率；各2A100×5h/seed0。30trial/task、最多3retry、TS仅成功条件，不以86%/3.9min当等重试净费因果；L3 37.90s高于L2 20.96，外orchestrator19.48s另计。50action chunk只执行30@15Hz约2s再观测，非15Hz重规划；joint<.02×8只是停止非成功oracle。Books：仅报告，经验生成/复用/参数化及失败回退接口的受限真机对照，不授无先验自主学习、净实时或普遍安全。

### [Before Agents Speak: Pre-hoc Failure Risk Inference in Multi-Agent Systems](https://arxiv.org/html/2607.26836v1)

2+2+2=6；具名risk/传播受影响域§3–4与App Theory/Experimental Details/Intervention实际读。pre-hoc role-query gate与degree-conditioned edge scores、K步NoisyOR构可微静态graph接口；wrong-answer监督不是已确证hallucination/rootcause，competence/susceptibility命名不授latent变量识别。NoisyOR条件独立在cycle/sharedancestor未证，单调有界从π可到least fixedpoint不因此得唯一/rapid；γ≥1乘有符号logit不保证degree越高risk越高。明确不采用这些概率/因果/收敛保证。各benchmark只披test500而training/heldout split、epochs/seed/repeatedlabels未闭，不把AUROC84.6称独立unseen预测；refinement改cautious role与risk定位未有randomrisk/matchedrolecontrol，不能唯一归因。<1s诊断vs完整posthoc MAS不是含训练/干预/后续执行的65×净加速。Books：仅报告，仅保具体静态graph/role接口与上述测量反侧，不授校准概率、通用泛化、因果infection或firewall安全；此采用不依未闭的强中心宣传，不进入Books正文。

### [From Representations to Behaviors: Exploring the Person-Situation-Behavior Triad in LLMs](https://arxiv.org/html/2607.26853v1)

2+1+2=5；标准必要§4–5/A3–5/A7实际读。同情境高低facet500对检索SAE、候选任一probe正即保、方向按SAE maxactivation缩放后残差steer；一DeepSeek8B+SAE/数百筛选与humanaudit。Qwen judge103/286 precision约36%、103/138 recall74.6，不以高recall说高可靠，human κ是该标注人口。TRAIT只valid中trait分数，必须并报invalid率；P2与CAA不同scale非normmatched或充分调优，paraphrase同语义不排全部lexical替代解释。SocialEval多轴选择性人格心理对应无多比较/seedCI，不授人类人格validity/完全解耦。Books：仅报告，activation association、steering行为、response validity三者分责，不授普适人格latent因果或安全可控。

### [Human diversity fuels collective creativity that large language models cannot simulate or sustain](https://arxiv.org/pdf/2607.26899v1)

2+1+2=5；HTML404后正常精确v1 PDF恢复200/29pp（RAW_pdf_2607.26899v1_20261115.gz，SHA7e692baa7ab47f88420957aaf246cd42857e49670e58fb54c66f049ff685f011），实际读Results pp6–10、Methods pp16–20与limits pp15–16，不读全附件。644Prolific writers/四短metaphor/2×3设计、351独立blind raters；GPT4o五候选ideation对human先metaphor后AI explanation-refinement。metaphor-only centroid similarity ideation+.036/p<.001、refinement+.007/p.516，NS不是等效证；加explanation后refinement亦趋同（+.046/p<.001），不能说所有输出多样性完全保留。L1/L2 gap ideation不显著但interaction p.284不证差异被因果‘抹除’；native-language为自选且exploratory，非随机语言干预。persona三family/温度模拟与quantile为未预注册扩展、后选主要centroid与humanrating，wordfreq/GPT2 proxy不授所有模型不能创造/所有人群。writer独立非互动团队，API/筛选/生成费无matchedcompute控制。Books：仅报告，个人评分与pool diversity、AI进入阶段分责的受限workflow反证，不授普遍人类不可替代、语言因果或生产创新率。

### [CinemaTraj: Composing Atomic Camera Trajectories for 3D Scenes with LLM Agents](https://arxiv.org/html/2607.26910v1)

2+1+2=5；标准必要§3–5/B3/D5/H/I/K实际读。scenegraph只room-object/attachment→LLM结构command→parametric shot/freeparams→SDF two-pass局部优化，保意图结构而非直接任意pose；SDF256³与1000iter/segment/采样clearance不等连续全轨迹或真实碰撞证书。T1 full collision .056高于CCTG .035及w/oAnchor .023，occlusion .503高于w/oParam .460，主文best/collision-free不照录。50scene×2全指定prompt；GT Blender也同parametricshot族，ChatCam无geometry不能归单机制。40人主4scene/App3scene不齐，不造统一分母/CI。5090 under20s排scenegraph约10min，45×只几何构建/优化对照非全链。static OBB/漏物体与固定shot/商用LLM版本漂移保。Books：仅报告，意图参数化与几何约束分责的局部代价/反侧，不授全域安全、全部metric优或生产实时。

### [Latent-IM: Latent Interaction Management for Speech LLMs](https://arxiv.org/html/2607.26928v1)

2+1+2=5；标准必要Task/Method/Results/Analysis与split/controller/steer/compute/human必要域实际读。frozen speechLLM residual mean读给0.5M streamingSSM选择move，MapTask训练onset PCA/shrinkage-LDA方向permove steerdecode，realization-aware gate不给reply/某contentlength强控，选择与可实现性不同。只有controller增量state不等整audioLLM constanttime/realtime。controller各数据split训练与MapTask方向跨域不混零训练transfer；single canonical dialogue split，CReST仅3testdialogue，无独立多trainseed/差CI。46.9对SFT46.6小均差非显著全胜，SFT多个setting更好且BLEU高；matched人类move不是任务效用/唯一正确action。Qwenclassifier generatedagreement73.9%/500balanced/κ.682是proxy非全真值；giver类别mode不是所有feature的不可约Bayes ceiling。A40 TP2/4/8与方向sweep/hiddenread/额外judge训练全部计。Books：仅报告，selection/realization/response-validity与局部增量状态接口，不授通用最佳dialoguepolicy或实时spoken系统性能。

### [VITAL-RAG: Invariance Race for Context Allocation in Coding Agents](https://arxiv.org/html/2607.26937v1)

2+2+2=6；标准必要§3–8实际读。provenance quotient每object至多一external slot、querylocal companion与line-complete token floor/cap联动，rendering同候选时R@4K39.59→63.67/mean2720→1751说明retrieved≠visible；不把每个snippet完整存活当语义充分/全部执行正确。adapter仅normalizedpath+casefoldidentifier，非完整qualifiedsymbol所有语言唯一身份；slot invariance不保任意新view加分后排名不变。RepoBench16490/2798repo、class227 lexicalsimilarity与RepoExec355一sample测试分责；“-style”是共同setting非原pipeline精确重现，无seedCI不授全部排名稳健。optional transfer用两已生成程序/typed witness+abstain，59gain11loss/181transfers的84.3%只changed-caseprecision，另1065 allcases非同分母；不能把含双生成结果当纯context一调用净收益，所有检索/两程序/检查费另计。4+1 strict33与all231取舍而非定理最优。Books：仅报告，预算渲染/身份/候选与output arbitration分责，非生产正确性或净性能保证。

### [BayesAME: Bayesian Active Model Evaluation](https://arxiv.org/html/2607.27023v1)

2+2+2=6；标准必要§2–3/5–6/A1–4/C1实际读。reference score vectors分bucket，jointGaussian ability+Nbσ²残差、nearlyunique时IG active，其余random+in-sampleCVproxy，observedscores回填确保fullN回真值；continuous丰富信息与bucket不平衡改变active是否有益，不授active普遍优random。A2 unbiased是另out-of-sample/with-replacement estimator，实际in-sample与withoutreplacement不能继承精确unbiased；Gaussian对binary/bounded是不匹配支持的近似。A3posteriorR区间不是CVestimator误差frequentist/anytime覆盖，stability+credible stop只模型条件诊断，不证tol guaranteed。七公开score矩阵/200initializationseeds、固定10target与top10+gap20%extrapolation是设计人口；multi高相关set按完整score挑10、先全target随机10%热启动，低相关negative transfer保。T1 ARCcontinuousextrap BayesAIPW33.05略好本33.16，非严格全轴Pareto最优。参考全bench历史费/超参频繁fit/CholeskyO(min(n,B)²)/多targetAdamW全费，不把少targetevaluations当净wall省。Books：仅报告，reference相关性与适应性预算/终止分账，不授无条件估计证书或新任务分布保真。

### [When Do Learned Diffusion Proposals Help Constraint Solving? A Controlled Study on Continuous Algebraic Systems](https://arxiv.org/html/2607.27169v1)

2+2+2=6；标准必要Method/Experiments/Limitations/AppendixE实际读，只generic learnedproposal/algorithmselection评价机制，不收领域Science应用。samepolish/checker+best8randomstarts/LM隔离denoiser增量；有限synthetic可分且randomreachability v^n崩时有gain，coupled几族无显著win，geometrychain虽崩但jointcoupling不能amortize。不能把此几family的productmarginal控制当所有jointconditional模型help iff定律；block-decomposition亦可线性是重要替代。failurepopulation两独立admission streams/第三label/第四commongrading+matchedbudgetrestart避免selection-on-noise。repair ranker synthetic候选菜单非自然全问题，旧slotpolicy/数据v6v7泄漏数已撤不采用；只当前校正三seed nonlinear.982±.006，linear.317±.069有seed低于random，K16优势消失。真实hardened两类construction有效但没有learnedranker，其他两类无failure，不能声称ranker转真问题；MATH50048样本formalizer0/48仅pipeline范围。训练/每候选forward/全部checker与solvecalls成本分账，不以调用数当净wall。Books：仅报告，强重启对照、失败选择与learnedcomponent放置的可复用反证，不授通用AI solver胜出或所有条件必要充分。

## 5. 缺口与下一步

普通可执行待办：无。本日未扩Live/Weekly/2025或其他日期；以下为本窗终态保留项，不用于正面证据、Books或无遗漏断言。外部资格/中心争议不冒正面Coverage/Evidence/Books。下列仅按具名重开条件定点恢复，不把正文未读改称外部来清队列。

来源保留片三项：[Google Pubs](https://research.google/pubs/)只有year/filter与首15，缺Jul30日级完整公开批次；[MiniMax旧Agent TechBlog](https://agent.minimax.io/docs/techblog)现redirect目录只有Sep19–Nov5，缺Jul30历史export；[Hunyuan Research](https://hunyuan.tencent.com/research)仅受限“全部”历史目录片，Jul05 CUA Stop/最后URL未完全确认，未重新打开或换浏览器/reader/API绕过，不泛禁机构。需要对应日官方批次/合法历史export，Hunyuan另需平台限制解除及连续入口会话确认；独立具名artifact不填目录coverage。

资格隔离共十家族，均不列确定候选/评分/Books；原字段和实际穷尽路径在SUPPLEMENT A12/DATE及same sole R47。恢复只需正常可得的原始公告/联合日界或具名早完整正文+实际公开日期与实质差额，不要求所有假想渠道：

- [IFCMemoryBench: Evaluating Long-Term Memory of LLM-Based Agents in BIM Information Retrieval](https://arxiv.org/abs/2607.26072)：IFC benchmark：arxiv earliest→registered跨BJT界；所引Zenodo实际是BayesProp软件非本文，不能移用日期。
- [IDP AutoOpt: Agent-Driven Optimization of Document Processing Pipeline Configurations](https://arxiv.org/abs/2607.26075)：IDPAutoOpt：arxiv联合界跨日；所引getomni-ai/benchmark是旧OmniOCRBenchmark非本文artifact，无本文日级公开锚。
- [Meta-Learned Reward Shaping for Reinforcement Learning from Human Feedback](https://arxiv.org/abs/2607.26094)：MeRLa：联合区间跨Jul29/30；精确题名路径仅arxiv/索引，无独立原公告收窄日期。
- [Lilith: Backdoor Generalization under Training-Inference Trigger Shift](https://arxiv.org/abs/2607.26099)：Lilith：联合区间跨Jul29/30；未恢复独立primary公开日，不以搜索Published或提交日期补时刻。
- [A Reference-Free Score for Detecting Silent Reasoning Failures in Large Language Models](https://arxiv.org/abs/2607.26102)：RAFS：联合区间跨Jul29/30；精确家族检索未恢复目标日原始日期锚。
- [Try Again, Don't Look Back: Blind Resampling Outperforms Self-Repair in Small Code Models](https://arxiv.org/abs/2607.26117)：Try Again Blind Resampling：跨日，repo当前public/created/早commit与完整body不证明当时public；release为空/该head Actions0，缺实际公开锚。
- [Probing the Origins of Reasoning Performance: Representational Quality for Mathematical Problem-Solving in RL vs. SFT Fine-Tuned Models](https://arxiv.org/abs/2607.26119)：RL vs SFT Probe：跨日且具名AAAI2026早稿；January成功Pages仅abstract，fullpaper指OpenReview具名受限PDF，未闭早全文身份/日期。
- [Even More Deception: Objective Misalignment in Mixed-Motive LLM Multi-Agent Systems](https://arxiv.org/abs/2607.26120)：Even More Deception：跨日且AIWILD ICLR2026早稿线索；具名immutable PDF/forum/API403，未闭早全文与本版差额，不绕challenge。
- [RAGuard: A Layered Defense Framework for Retrieval-Augmented Generation Systems Against Data Poisoning](https://arxiv.org/abs/2607.26339)：RAGuard：本arxiv组合Jul30但具名NeurIPS2025/AAAI2026早body关系未闭；OR受限，repo现public/initial-public-release commit message无独立历史public锚，tree无早PDF/TeX，不回灌current README。
- [What Does It Take to Detect an AI Agent? Minimal Feature Sets for Behavioral Detection under Browser Automation](https://arxiv.org/abs/2607.26935)：DetectAgent：本arxiv组合Jul30但NEAgentsDay早body关系未闭；官方May8程序/repo只有同题作者span非全文，不能以会期定公开。

中心争议三项保候选而不采用其受阻命题：[From Tokens to Watt-hours](https://arxiv.org/html/2607.26571v1)需正确forward/逐decode权重与有效KV全流量方程、独立heldout真实GPU计量；[DVP](https://arxiv.org/html/2607.26596v1)需实际视觉fusion/text-loss梯度路径及对应实现/对照；[TSDS](https://arxiv.org/html/2607.26865v1)需正确reward-null p值方向、按joint threshold重跑episode与cloud统计单位，现不能授90%联合保证/64%保证省费。各实际反证见§4，未请求无关全附件/所有engine。

窗外恢复线索、不阻本窗：SARC-DQ public V1.0为BJTJul29且同exact-v1 body/macro；FARI官方Apr20同core；GuidedRAG TScIT45 July3正式出版正文同core（不声称精确首online/BJT自然日首次）。均不是旧日已审DUP，也没有Jul30新technicalevent；只由真实归属日定点恢复，不重开该日其他研究。ScienceOne Jul30说明与May ScientistOne同core，只留May家族恢复；26159后到Aug9纠错cue不回灌Jul30/不冒修订已审，旧有效NC不依受纠充分性已定点闭。

## 6. 复核

复核者：唯一非作者独立智能体 `/root/jul31_sole_reader_nov15`。
结论：通过

[R56完整DAY与真实保存差额FINAL](../_sources/daily-20260731/REVIEW_20261115.md)由同一reader维护，不由作者预签。

实际范围：先核四主题查询/有界分类相关标题与十四来源入口/分页/停止，不把346/11489 NAV作逐项队列；首批P/代表N校准后，P全部核验，普通N按来源主题/理由校准，具名安全/反证N定点核，恢复26375/26385/26390三个具体FN。211题摘层为独立实际读196完整exact题摘（初158＋extra38）及15已有有效DUP层复用，全部45N已校准；最终33DUP身份/未变有效层由R38闭，未称宽NAV全审或211全新重读。全部121确定新增必要证据与Only/NC/I/H已逐批独核，日期联合原字段与十资格/三早core/33DUP未变有效层分责复用；26913反侧实际已在v1而非仅后加current摘要。未变化技术不重审全附件。R11/R16两Books实际POST核正文/两侧/本人note与反向差额恢复落前SHA，root只协调具体写位不第三技术审。

机器QA运行当前V3 `python3 scripts/validate_research.py --report papers/2026/07/31/README.md`，并核本地引用、Markdown、154唯一候选/新增121家族（120新评分＋1重要修订不重复评分）、旧33完整行/旧窗/整个旧§4连续一次、限定working与cached diffcheck；真实保存后的结果/mtime/SHA与actualFINAL保留于本日原始记录，不以校验替代语义审阅。普通待办/共享held0；三来源片、十资格及三中心争议继续隔离，不授全网无遗漏或主张全部证明。
