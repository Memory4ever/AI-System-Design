# Daily Research — 2026-07-25

**规范：** V3
**窗口：** 2026-07-24T09:00:00+08:00 ～ 2026-07-25T09:00:00+08:00
**补充窗口：** 2026-07-24 ～ 2026-07-24
**窗口说明：** 用户2026-11-14授权对279份既有2026 Daily只补遗漏，保留旧候选日期、评分、URL、小时窗及整个旧§4；本日原候选0，新增按前一北京时间自然日处理。旧完成/来源不适用声明只属旧轮次，不代替当前补查。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-14T23:09:31+08:00

## 1. 结论

本轮新增136个确定在2026-07-24公开的唯一材料家族（134 arXiv、2 Anthropic官方事件），均已获得作者必要证据与Books处分：4整合、1已有覆盖、129仅报告、2争议暂缓。2H分别为Context-weighted DFM的uniform-state定义冲突、Flash EQ-Linear原版group-index/DFT等价冲突；不作正面证据或Books保证。四次实际Books写入已由同一独立复核者actualPOST通过，不把PRE或草稿当已落实。

值得长期保留的差额分别是：原生固定计算字典与MLP消费的训练成本；检索池外零发现仍只有有限漏失上界；同posterior约束下离散score合法域比逐坐标box更窄；MTP只缩draft可见历史且物理缓存与target验证历史不能混同。其余材料的局部机制、负面控制、费用和采用边界逐项见§3–4，不因分数5–6默认全附件或制造Books缺口。

原始853条Atom、1833条CL月目录及CV/系统补检只是跨分类导航，不是当天论文数或逐项关闭队列；实际完整题摘/语义准入及分层排除记录见[本日作者记录](../_sources/daily-20260725/SUPPLEMENT_20261114.md)。来源目标片按当前每日清单处理；四类历史目录/日级片、4具名首公开资格与17跨日日期区间保持终态隔离，不计候选、不授正面Coverage/Evidence，也不声称互联网无遗漏。后续仅定点重开材料到达的受影响项。

旧0候选和8项更早处理的2026-07-27归属记录不搬移、不重计；本轮不拿旧“清单未生效”结论豁免来源。完整旧§4原块连续保留一次，历史范围说明在其后。[真实运行前baseline](../_sources/daily-20260725/baseline-before-supplement-20261114.md) SHA256：`5716d8167885f0046419e9f35ad253ee42cc48f5e8f448a8659fa4f93af11a50`。

## 2. 来源覆盖

以下是本轮实际入口/目标段和停止位置，不是旧“不适用”表的延续。精确响应、请求时间/状态及目录恢复见[本日来源记录](../_sources/daily-20260725/COVERAGE_20261114.md)与同目录原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 初始Research403/首页LoadMore不足后恢复官方`https://openai.com/news/rss.xml`：`OPENAI_RSS`全1387item，逐项按RSS pubDate转BJT，Jul24落在Jul23 08:00 Health与Jul27 11:30 work相邻条目之间，目标日无item；只读目标邻近相关标题/类目，不审全年正文。 RSS历史段已检查，无新增事件；不以Research空壳/搜索首页授零或宣全渠道召回。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-ANTHROPIC | 当前Research首24项到Sep，`?page=3/researchPage=2`实际忽略；从官方JS5找到页面真实`/listing/research/default/2`，`ANTHROPIC_LIST2`24posts/hasNextPage跨Sep17→Jun03，完整题/summary/日期已读，Jul24仅Pilot，Jul28/Jul14为两侧。第3页仅确认下界已过非扩史。 目标Research分页段已检查；Pilot精确原文与Andon evaluator R6，Jul24 Opus5具名官方news/card另家族R6已处理。后续版本不回填。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-GOOGLE-AI | `DEEPMIND`最新页→真实`/blog/page/2/`与page3；page2跨Sep→Jun，7月8cards；范围明确$40Mscience合作排外，其余具名ROBOT_ER2/ROBOT2 Jul30、LYRIA35 Jul29、FLASHCYBER/GEMINI36 Jul21、BIORESILIENCE Jul16、ATL Jul14原生日期已读。 Blog目标片已检查，未有Jul24事件；不以月份标签当实际日，未深入窗外正文。Research Pubs片见C02，不用Blog替代。 | 受阻 | Google Research Pubs历史Jul24逐日发布日期片未恢复；不以DeepMind Blog替代。 |
| SRC-META-AI | research动态壳后恢复`https://ai.meta.com/results/?content_types[0]=publication&page=3`，真实publication序列从Jul29→Jul17→Jul13→Jul03→Jun（`META_PAGE3`），页2下界Aug04；读此目标跨窗段题目/日期，随后混入2020推荐不当同日目录。 publication目录目标片已检查，无Jul24新条目；仅此明确publication片，不宣Meta所有发布渠道。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-QWEN | 旧qwenlm博客停2025不能授零；新qwen.ai Research shell→官方home JS观察到GET `/api/v2/article/retrieval?type=qwen_ai&language=en-US`。`QWEN_API`返回40 articles，无next/total分页字段，全部title/path/extra.date已读：Jul21 Image3.0前后为Jun23 AgentWorld、Aug03 Qwen3.8，无Jul24。 已检查当前官方Research API英语清单的目标日期段；日期来自extra.date不是filemtime，不把旧入口计数、搜索或API外渠道称完整。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-DEEPSEEK | 原home“更多”真实到`/news/`，`DEEPSEEK_NEWS`动态Sep10→Apr24、researchindex最新Jun24后至Feb等，目标Jul24已跨过；不是只看550字home。额外org repo列表仅入口恢复，没有把100repo变Evidence队列。 官方Research/news目标段已检查，无Jul24条目；不以github created作为paper公开日。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-MOONSHOT | 旧platformBlog只到2025、kimi.com/research误回Chat均不授零。官方profile→moonshot.ai主页→真实Research `https://www.kimi.ai/blog/`，`KIMI_BLOG`完整20条研究名/日期，Oct24 K3.1→Jul16 K3/PerceptionBench→Apr20 K2.6→2024；目标Jul24段无条。Profile无Jul23–25修改仅辅助不替catalog。 新官方Research目标段已检查；未审窗外K3/PerceptionBench，不因此重开Jul16。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-ZAI | 首查`ZAI`Research Next flight：实际blogsItems为15唯一article（163–153、150、149、148、147），nextPage2/hasMore true，其他nav/重复对象不混数；文章自带`createAt`日期，与server`createdAt/updatedAt`分开；`ZAI_RESEARCHJS`实际用createAt.format(YYYY/MM/DD)，因此这是原生展示日期而非把server创建改名public-at。目标段GLM5.3 Aug14→GLM5.2 Jun16（UTC字段保留），其余到Dec2025，无Jul24；`ZAI_RELEASE`官方release Aug18/26→Jun16交叉，无Jul24发布。 原生Research清单与release目标片已检查；读到目标以下即停不扩第2页旧史，Jul30updated不当新公开事件、不给旧GLM5.2改日期，若另有重要修订线索才重开。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-BYTEDANCE-SEED | `SEED`public_papers UI写1–20/247、13页，但window._ROUTER_DATA layout/page实际都18，中文同页也同18，不是txt漏提两项。`SEED_MAINJS`实际GET `/api/get_article_list_v2`、article_type1、count20/order_desc true/page_token及publication必须`x-tt-locale:US`已读；`SEED_APIUS_0`成功实际18/next20/has_more true，与SSR完全同18ID/日期；按真实next20取`SEED_APIUS_20`20项，首May26/末Apr16，停止，不把UI/page请求count当返回的真实item数或虚构两条。完整当前目标18题摘/日期已读，Jul23 Sample-Efficient Experience(21051)另隔离；Blog原生Jul31→Jul20→Jul07，无Jul24。 原生目录目标片及下一页低于窗口的停止已检查，不审Apr/May旧body；21051原生Jul23-v-arxivJul24公告的资格疑问仍C02，不当无命中或确定候选。无header的响应只作失败路径，不能拿其空list授零。 | 已检查 | 21051首正文资格独立隔离，见§5；目录本身R21已闭。 |
| SRC-BAIDU-ERNIE | blog/zh实为home，点击真实ViewAll到`https://ernie.baidu.com/research/`；`ERNIE_RESEARCH`19条All列表Nov11/09/05→May09→Apr30/15→2025Jun。完整目标跨窗段已读，不是homepage六card。 原生Research目标片已检查，无Jul24条目；Viewmore更旧不需扩扫整个历史。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-XIAOMI-MIMO | homepagePaper8条日期至Jun29已读；HTML Blog含15项+More不是只8。由真实router/webpack map取9个undatediframe入口，`MIMO_FRAME_*`原生日期为V2.5/Pro Apr22/27、ASR/TTS Apr2026、V2/Omni/TTS Mar18、Flash Dec16、materials Sep21；Code Jun10/TileRT Jun08/inference May30/repetition Sep27在frontmatter独立日期；V2.6 intro真实iframe `MIMO_V26ARTICLE`为Sep22。Cua浏览器inventory=[]不可做实际click，继而精确`MIMO_HOMECHUNK`完整home组件证实Blog固定array15/initialVisibleCount8，无额外pagefetch/隐藏新项目；最后HSS frontmatter Dec19。 该Paper/Blog目录的目标片已检查，无Jul24条目；不称实际浏览器点击过More，不把误猜V2.6 URL空壳当外阻。没有因运行时首显8遗漏后七条，也不扩审旧body。 | 已检查 | 无额外目标片缺层；仅负责所列入口。 |
| SRC-MINIMAX | `MINIMAX`官方Blog15条Nov11→Jul31 H3→Jun09 MaxProof→Jun01/May等→2025Oct，完整目标跨窗列表已读；未把science MaxProof纳主线。AgentTech迁code.minimax.io当前Sep19以后，见C02。 主Blog目标段已检查，无Jul24条目；旧AgentTech历史片不由主Blog替代。 | 受阻 | 旧AgentTech Jul24历史片缺失，不由新站Sep后目录/主Blog替代。 |
| SRC-TENCENT-HUNYUAN | Jul05原会话paste后平台Stop，实际最终URL未知；本日不重试/不借reader、其他browser或API绕行。仅保守隔离Research目录历史片；独立artifact不替代它，也不泛成全机构禁令。 | 受阻 | 需要平台允许且不构成绕行的原目录历史材料；不授正面Coverage。 |
| SRC-ARXIV | Jul22–24提交主题Atom853仅NAV；CL/CV月标题与模型/训练/推理/Agent/多模态、VLA及系统主题补检归并，完整题摘后再贡献筛选。B04另39完整题摘为33潜贡献/4明确N/2最早公告界窗外；不是自动候选配额。134个arXiv当窗家族按精确v1及有限日期组合分别处理；2个官方事件见SRC-ANTHROPIC。原生catchup请求Jul24明确只过去90天，new带date实际Nov13、月表无日header，均不冒历史日覆盖。 | 受阻 | 历史日级目录及17跨BJT日期见§5；已成立的逐项组合不因该缺层失效，不声称全分类召回。 |
| 表外：[具名出版与日期恢复](https://proceedings.mlr.press/) | 仅现成ABS的具名更早正文、RelatedDOI和withdrawn notice触发定点日期/同core恢复；原件与处置见§4–5，不扫描会议/全站或扩窗。 | 受阻 | 4首公开资格保留、5个更早公开身份排窗及20803撤回各分开；无泛化平台禁令。 |

## 3. 候选与判断

仅列136个已核当窗唯一家族。原有候选0；资格未立、窗外和撤回材料不先计分。分数按实际新增拟采用命题维持原三维，不因Books产出或争议升降。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Scaling Interpretable Transformers with Parity Bottleneck Layers](https://arxiv.org/html/2607.20652v1) | 2026-07-24 | 固定parity代数字典在寄存器按索引生成方向，层级topK将候选评分转单GEMM，EMA标准化避免死feature，MLP前瓶颈使下游只能消费存活feature。 2+1+2=5 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`；[具体章节](../../../../books/part-01-worldview/05-what-neural-networks-learn.md)；Ch5 原生固定计算字典/MLP消费分支；正文L543–544、本人noteL1230，R5 actualPOST |
| [PhysCoRe: Physics-Corrected Residual World Models for Material-Aware Deformable Dynamics](https://arxiv.org/html/2607.20653v1) | 2026-07-24 | MfM从多视RGBD tracked motion估每粒子material/confidence，RfD在MPM grid→particle前加有界零初始化速度残差；先合成材料1260episode预训MfM再冻结、real rollout训练RfD。 2+1+2=5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`；[具体章节](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)；Ch25 物理/混合残差、材料识别与持出rollout分验；当前L236–257，R4具体NC |
| [From Agent Failures to Text Policies: What Works and What Breaks](https://arxiv.org/html/2607.20668v1) | 2026-07-24 | 冻结Qwen2.5-7B-Instruct/Mistral7B-v0.3 deterministic，TextWorldExpress主估计，task-family标签与15–38词手写规则是privileged capacity test；+5.0pp95%CI[1.88,9.38]不等自动学习。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [FELT: Generating Tactile Signals from Vision for Visuo-Tactile Manipulation](https://arxiv.org/html/2607.20683v1) | 2026-07-24 | 按双指触觉拓扑生成contact/pressure与latent替身，比较真实/生成/仅视觉策略；RGB派生表示不增加不可见真实触觉信息。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [NVIDIA-labs OO Agents Native Python Object-Oriented Agents](https://arxiv.org/html/2607.20709v1) | 2026-07-24 | typed ellipsis method是agent loop，普通方法deterministic；live对象引用+bounded preview，static/history/dynamic尾部的cache布局；nested stack和same-agent串行，错误/typed return再反馈不等结果语义正确。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Evaluating Large Language Models for Symbolic Security Protocol Analysis](https://arxiv.org/html/2607.20712v1) | 2026-07-24 | 以不平衡协议标签和推理配置对照检验高accuracy/高confidence是否足以代表可靠预筛，不把配置差归普遍reasoning收益。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Leaky Language Models: Stealing Architecture and Inference Optimizations via Per-Token Timing](https://arxiv.org/html/2607.20723v1) | 2026-07-24 | 逐token时延可泄露speculative decoding及架构线索；核校准先验、网络与缓存替代解释和缓冲防御的流式代价。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GPE: Evaluating Robust Evidence Aggregation for Fact Verification under Controllable GEO-Style Poisoning](https://arxiv.org/html/2607.20730v1) | 2026-07-24 | 每claim固定三份raw evidence，638 claims、DeepSeekV4Flash/GPT5.4；α0/33/67/100为替0/1/2/3份，不是对真实搜索全网控制。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [LLMs Get Lost in Evolving User Intent](https://arxiv.org/html/2607.20734v1) | 2026-07-24 | 由最终verifiable单轮任务反向构造reveal/revise/switch，GSM8K200/BIRD100/BrowseComp100/SWE50；最多7turn、每种transition两次。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Pipelined Gradient Coding](https://arxiv.org/html/2607.20739v1) | 2026-07-24 | FR每步只算一分区、缓存c−1旧梯度，t0仍算全c；CR改为按uniform straggler期望无偏的weighted stale sum而非exact current full gradient。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GaugeQuant: Online Learning of Quantization-Optimal Bases from LLM Symmetries](https://arxiv.org/html/2607.20757v1) | 2026-07-24 | stopgrad(H)的LogSumExp只更新Cayley旋转；MLP block64减少invert成本，FP32融合/求逆；不采代理必找到唯一quantization最优基。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests](https://arxiv.org/html/2607.20759v1) | 2026-07-24 | 恶意issue载体的模型-v-agent安全测试揭示防线与可观察恶意动作差额；配置不完全交叉，不把均值差归框架。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ArbiGraph : Arbitrarily Scalable Verifiable Task Graphs for Evaluating Context Management](https://arxiv.org/html/2607.20764v1) | 2026-07-24 | scalar/list typed DAG与hidden executable solver，adapter bound list≤10/value≤100；baseline1、forget/chain4、multichain8task，各target16seed0samples，degenerate过滤。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Rushes : A Human Preference Dataset for Pluralistic Alignment](https://arxiv.org/html/2607.20767v1) | 2026-07-24 | 完整候选集合与持续用户ID记录选择轨迹，用popularity/SVD对照检验个性偏好信号；不把用户内时间切分当新用户泛化。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Are Diversity Metrics Measuring Diversity? A Capability-Controlled Audit of Majority-Vote Gain in LLM Ensembles](https://arxiv.org/html/2607.20768v1) | 2026-07-24 | 能力控制与秩亏/共线反证检验多模型diversity指标是否独立解释多数票收益；大量重用subset不等独立样本。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Emergent Compositional Skills in Mixture-of-Experts VLAs](https://arxiv.org/html/2607.20771v1) | 2026-07-24 | π0/SmolVLA actionFFN rank16LoRA，attention共享，zero-initB，单indices/weights沿全layer，topk/λLB.01；相同初始checkpoint20kstep对dense并非同总parameter容量。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Robostral Navigate](https://arxiv.org/html/2607.20785v1) | 2026-07-24 | 8BVLM point(u,v)/Δyaw，有约10%不可见目标用metricΔx/y/yaw fallback；121Mdiffusion+本体controller非纯VLM跨机器人，需height/radius及两个时刻RGB补VLM延迟。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Synthetic minority data is redundant or invalid: a data-dependent validity theory and a de-biased test](https://arxiv.org/html/2607.20787v1) | 2026-07-24 | 生成A、独立真实B作NNreference区分自证，soft validity=Eη与hardη≥.5不是同量；真实移除minority作oracle、五split、train-only resample、70/30/testbootstrap2k，与no-resample/classweight/OOFthreshold对照。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Refusal-Gated Decoding: Preserving Refusal Behavior Under High-Temperature Sampling](https://arxiv.org/html/2607.20791v1) | 2026-07-24 | v1三模型/2650prompts（JBB200/XSTest450/Wild2000）、温度1–3/p-less/max128，greedy短probe兼容拒绝prefix否则丢弃probe回原prompt重采，APC只重用promptKV；故非拒绝路径分布保持依赖从原prompt/原sampler真正restart，不保证原greedy判定安全。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Memoir: Should a Model Write to Its Memory While It Thinks?](https://arxiv.org/html/2607.20792v1) | 2026-07-24 | W0/W1 per-sample activations与W2trainable/W3frozen分开，delta写/variabledepthponder/EMAfuturelatent；81,738参数、declaredMAC/bitwiseinit/data/seed配对，240step12seed read-only领先.1354/pairedCI[.0431,.2277]，960step8seed均1.0是freshschedule且天花板，不等收敛等价。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Profiling Lightweight Large Language Models](https://arxiv.org/html/2607.20806v1) | 2026-07-24 | 受限设备上联合测质量、时延、内存和能耗Pareto；资源紧张存在非线性成本，CPU代理测量不等整机能耗。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [New Complexity-Theoretic Frontiers of Tractability for Neural Network Training (Full Version)](https://arxiv.org/html/2607.20811v1) | 2026-07-24 | loss是有限点squaredloss的globalopt、统一linear/ReLU，ReLUoutdegree1仍有∣D∣^O(nw2^w)poly(L)，仅fixedn/w对样本数多项式，不可按题摘写‘任意规模都多项式’。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Auditing Provenance Sensitivity in LLM Agent Action Selection](https://arxiv.org/html/2607.20827v1) | 2026-07-24 | 固定命题/位置/任务而改变来源权限，测target级动作provenance敏感性，区分信息内容与可执行指令资格。 2+1+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ReFact : Adaptive Fact Restatement for Compact and Faithful Chain-of-Thought Reasoning](https://arxiv.org/html/2607.20833v1) | 2026-07-24 | Gemini3.1preview从带supportfacts的HotpotQA/MuSiQue生成，GPT4overifier筛traceability/answerability，fullSFT+GRPO Qwen3-4/8B；四reward含format/answer/trace/answerability，nativefact tags/teacher支持额外付费。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Offline RL with Hierarchical Action Chunking](https://arxiv.org/html/2607.20834v1) | 2026-07-24 | 高层subgoal间隔c、低层执行chunkk独立；chunkQbackups与latentplanner结合，bounded每backup误差给T/cεH+c/kεL，仅结构直觉、deterministic dynamics/high-level偏差条件，不是deep训练端到端保证。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Code Monitor Red Teaming for Public-Test-Passing Code](https://arxiv.org/html/2607.20852v1) | 2026-07-24 | 仅看公开测试通过代码的monitor仍可漏隐藏缺陷，固定信息界与强生成压力揭示pre-screening正确性盲区。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [CSPF: A Constrained Shared-Private Fusion Method for Non-Verifiable Preference Evaluation](https://arxiv.org/html/2607.20862v1) | 2026-07-24 | 冻结reward experts提中间hidden+normalizedscore，sharedBarlow/privateSupCon+BT，专家子集静态非逐例router，Shapley仅事后诊断。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Position Bias is Hidden Behind Ceiling Effects: A Permutation Diagnostic for LLM Benchmarks](https://arxiv.org/html/2607.20864v1) | 2026-07-24 | 全答案排列、预注册和置信区间刻画positionbias的可检测带；未显著不等无偏，重复同题不扩样本人口。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ViSTR-Bench: Can MLLMs Reason from Continuous Visual Cues in Dynamic Scenes?](https://arxiv.org/html/2607.20868v1) | 2026-07-24 | 贡献不是15task1340扩题本身，而是outcome截断、目标显式标记与last/shuffled/ordered/video控制，检测静态/定量题无法覆盖的定性时序证据接口。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [LegalCiteTrust: Benchmarking Citation Trustworthiness in Chinese Long-Form Legal Research Reports](https://arxiv.org/html/2607.20872v1) | 2026-07-24 | 检索可提高引用support却不可靠提高Trust；同base工具/修订对照显示存在性过滤不足以代替忠实和适用性核验。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [WhereEdit: Mask-aware Local Latent Editing for One-Step Image Editing](https://arxiv.org/html/2607.20883v1) | 2026-07-24 | 注意力对比定位加邻域掩码，在相同编辑步数下权衡局部修改与保留；自动定位和GTmask收益分开。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [TwistedMerge: Certified Higher-Order Diagnostics and Abstention for Model Merging](https://arxiv.org/html/2607.20887v1) | 2026-07-24 | K选择独立cert且centrality/coefficient/closure通过后，∣∣ĉ−c∣∣≤ε条件+distance1-Lipschitz给三态及finitefamily unionbound，不是从普通cycle residual自动得到非零H²。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Engine-Native Editable 3D World Reconstruction with Objects and Lighting](https://arxiv.org/html/2607.20889v1) | 2026-07-24 | UE5 scene转显式object/7Dlight、独立SpatialLM0.5B box/lightcheckpoint；DA3预测geometry、SAMcrop/mesh/HDR拼engine物件，stagegeom只yaw/scale位置默认冻、stagelight只既有灯/environment/exposure。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Is Deep Research Reliable? Misleading Knowledge Induces False Conclusions](https://arxiv.org/html/2607.20891v1) | 2026-07-24 | 受控误导文档进入研究生命周期的时点/权威标签改变误信路径；隔离retrievalpool攻击不外推真实web基率。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation](https://arxiv.org/html/2607.20908v1) | 2026-07-24 | 静态11features的MLPranker离线pairwise学运行快慢，与compile/test/speed/CV reward相加，Qwen3-32B QLoRA4bit、2A10040GB、16candidate×最多5turn、60epoch/1536生成/1024logprob截窗。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Tencent WorkBuddy Bench A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction](https://arxiv.org/html/2607.20911v1) | 2026-07-24 | 重写publiccommit/CVE为口语ask减少prompt检索捷径，但代码/漏洞分析早已可能训练可见，不能采“污染已消除”。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Source-Prior-Driven Selective Adaptation for Efficient Diffusion Model Finetuning](https://arxiv.org/html/2607.20913v1) | 2026-07-24 | source删除坐标敏感性STE学retentionmask、反集作writable，target只更新该support；stage1删除有限原权重引起的低损失并不严格界任意方向/大小targetupdate，Hessian解释需local/小梯度与Taylor条件。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Three-Pronged Spectral Control for Federated Parameter Efficient Fine Tuning](https://arxiv.org/html/2607.20914v1) | 2026-07-24 | sharedfrozenB/A上传sH可代数精确平均，partialhead只在参与该head者平均不等全clientmean；SVT只小r×r、∣∣s∣∣及谱界+独立client限制variancebound；trainables可缩放s，不能将H核范数等同任意sBH A整体控制。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [OPOD: On-Policy Omni Distillation](https://arxiv.org/html/2607.20918v1) | 2026-07-24 | 按模态teacher独立控制并只在teacher概率占优token蒸馏，核跨模态知识冲突与超越教师的适用边界。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Ms. Forcing: Efficient Streaming Video Generation with Multi-Scale Patchification and Attention](https://arxiv.org/html/2607.20940v1) | 2026-07-24 | rollingjointwindow的position固定对应noiselevel，高噪端粗patch、每tier独立patch/depatch/residual/LoRA共享DiT，MSSA按querytier采样非sinkKV，H-DMD同source噪声位跨window拼teacherfake目标。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Best-of-Evidence: Best-of-N Selection under Partial Verification](https://arxiv.org/html/2607.20950v1) | 2026-07-24 | 准入为通用固定pool下signedfactor共享/证据预算的机制与条件界，不因医学VQA应用本身纳入。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Fast and Efficient Approximate Nearest Neighbor Search for High-Dimensional LLM Embeddings](https://arxiv.org/html/2607.20957v1) | 2026-07-24 | 以EVP建图加FP16重排恢复召回，并以MIPS lifting/物理布局改善搜索；建图全费与search-only两任务不可混。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents](https://arxiv.org/html/2607.20972v1) | 2026-07-24 | tupletrigger/scope/decay由hook/proxy确定交付，provenance警告与per-session ledger重置；语义trigger仍依相似度，不把harnessdeterministic等同内容可信。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GuardianAgentBench: Where Agents Fail and How to Guard Them](https://arxiv.org/html/2607.20982v1) | 2026-07-24 | 580scenario/81tool/1177DAGlevelturn，398happy/182adversarial；单一路径筛选排除了多合法计划，Sonnet4.5生成/验证/judge多角色同源，human60case56一致非完整truth。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Distribution-Alignment Bridge for Uncertainty-Aware Text-to-Video Retrieval](https://arxiv.org/html/2607.20984v1) | 2026-07-24 | CLIPtext对每candidatevideo framepool产生queryconditioned视频量，Gaussianmean/logvar并非校准不确定性真值；deterministicbridge同时读text/video状态做32次drift，方向KL成本配双向contrastive不等symmetricKL。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving](https://arxiv.org/html/2607.20988v1) | 2026-07-24 | textguidedVideoVAEPlus压未来视频，Emu3同时ARpixel/action并query预测latent，actionexpert消费预测latent联合训，FASTaction与selection/flow分支不同；不是让train未来GT直接提供online。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Where Animacy Lives in Large Language Models: Tracing the Circuits of the Animacy Concept](https://arxiv.org/html/2607.20995v1) | 2026-07-24 | 多模型animacy组件干预显示概念circuit的因果作用与泛化不完全；成功/margin筛选人口不代表全样本机制。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Workflow-Localized Mechanism Learning: Attribution-Guided Repair and Knowledge Reuse for Structured Agent Skills](https://arxiv.org/html/2607.20999v1) | 2026-07-24 | LLM诊断+deterministicregistry限定node/mechanism/address，singleL3 vsmultiL2是此schema约定，非普遍机制数定理；外部skillprovenance/scope与优化器memory不随artifact部署，samebatchgate非独立long-horizonregression。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Naju: A Native Discrete State-Space Model with Independent Retention and Writing for Long-Sequence Memory](https://arxiv.org/html/2607.21000v1) | 2026-07-24 | native离散f/i独立、hBouterwrite/Cread保affinescan；LSTM已有retain/write，新增是该selectiveSSM实现而非发明独立门。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Weight-norm Criticality: A Mechanism for Loss Spikes Induced by the Normalization and Weight Decay](https://arxiv.org/html/2607.21005v1) | 2026-07-24 | 精确twicedifferentiable正scaleinvariance使Huu随α^-2变，norm阈由λmax下界导出，只是GD局部线性稳定的必要界，不是满足norm下界就充分稳定；spike还看gradientdirection/二阶近似，不可把λmax>2/η自动判实际loss必升。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [EmoAgent-R1: Towards Multimodal Emotion Understanding with Reinforcement Learning-based Dynamic Agent Specialization](https://arxiv.org/html/2607.21013v1) | 2026-07-24 | 准入P-GRPO按terminalreward构造p_final，再以固定(t/L)^β假设success单调上升算PMI-inspired权重、失败常数衰减；不是独立识别每token的真实贡献，也不因PPOclip就给收敛/稳定保证。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [TableVerse: A Large-scale Tabletop Dataset with Real-world Grounded Layouts for Generalizable Manipulation](https://arxiv.org/html/2607.21017v1) | 2026-07-24 | 先几何修整深穿插再物理稳定生成real2sim场景；零mesh碰撞不等真实物性/可执行策略已验。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ProCap: Prominence-guided Object Rectification for Faithful and Comprehensive Video Captioning](https://arxiv.org/html/2607.21022v1) | 2026-07-24 | YOLO8+frozenmPLUG/ReCap既有rectify上新增Π=A(P+D−PD)优先对象、lexicalmissingcheck迭代prompt。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GroupVideo: Multi-Identity Customized Text-to-Video Generation](https://arxiv.org/html/2607.21027v1) | 2026-07-24 | 局部身份定位/边界掩码与visual-semantic分责减少多主体生成混ID；softmax权重不构成身份一致性证明。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Faster IndexTTS-2: Accelerating and Streaming Autoregressive Zero-Shot Text-to-Speech Synthesis on GPUs](https://arxiv.org/html/2607.21042v1) | 2026-07-24 | TRTLLM virtualprompt插34conditioningembeddings、text/codec vocaboffset与分段position、逐step额外hidden输出；其余ONNXTRT，chunkcodec重叠Hanncrossfade。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GuidedAttention: Interpretable and Correctable Visual Attention for OOD-Robust Robot Manipulation via Imitation Learning](https://arxiv.org/html/2607.21049v1) | 2026-07-24 | keypoint监督、伪逆override和随机feature路径使人的首帧纠正可被策略消费；纠正组额外信息与训练适配费不可略。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [QuantiBias: Benchmarking Quantization-Induced Bias in LLMs](https://arxiv.org/html/2607.21063v1) | 2026-07-24 | 量化阶梯配合拒绝/MCQ和judge对照揭示开放偏见评价混杂；实际bpw/backend控制不等单一量化因果。 2+1+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [PrefReward: Learning User Preference Matrix for Personalized Text Generation](https://arxiv.org/html/2607.21067v1) | 2026-07-24 | teacher-forcednexttokenlogits抽41stylelabeltoken取均形成profilematrix，再BoN10按与usermean的KL选；这些token概率不天然识别风格本体，子集是否renormalize细节未闭，不补唯一概率recipe。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [From Evaluation to Optimisation: Hierarchy-Aware Training Signals for CWE Prediction in Python](https://arxiv.org/html/2607.21069v1) | 2026-07-24 | 同taxonomy层级惩罚通过SFT/双头/RL不同delivery的受控反侧，CE-v-sampled梯度与缺binaryGRPO控制均限定采用。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Show, Don’t Tell: Evaluating Spatial Cognition in Generative Pixels Rather Than LLM Text](https://arxiv.org/html/2607.21072v1) | 2026-07-24 | 冻结task级prompt/parser/invalidrules/metricmap，把visualresponse转原answerspace，Fallback只读generatedresponse/固定合同与choices不再读原题重解，depth另用已给A/B坐标5×5灰度读数，不把旧mixedsource-VLM路线回填。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Spectral Transformation for Layer-wise Global Rank Discovery in Federated LoRA for Vision Transformers](https://arxiv.org/html/2607.21074v1) | 2026-07-24 | stackedLoRAB/A各HouseholderQR，小C=RBRAt的SVD保非零谱，implicitQ乘降重建；truncatedglobal+Azero?实际B补0/A补Gaussian保证初forward不变且B可学，不把双0无梯度混同。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [VibeVoice-ASR-BitNet Technical Report](https://arxiv.org/html/2607.21075v1) | 2026-07-24 | VAE早stage激活IO占主所以全链INT8+fusion，LM7B→1.5B后ternary2bitpack/INT8activation，embed/headQ6；两阶段progressiveQAT/先GELU→ReLU等多变量，非原checkpoint无损PTQ。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [C-PTQ : Fisher-weighted Channel-wise Sensitivity for Post-training Quantization of MLLMs](https://arxiv.org/html/2607.21076v1) | 2026-07-24 | 按SFT输出gradient平方均值估每channel empiricalFisher，再用均值归一权重f_j·Δy²做40step scalingsearch。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models](https://arxiv.org/html/2607.21085v1) | 2026-07-24 | camera/world/objectlocal几何估计组织成card辅助单图空间推理；坐标系分责的收益与工具误差/额外调用费并存。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [HalluScope: Fine-grained Hallucination Diagnosis for Multimodal Large Language Models](https://arxiv.org/html/2607.21105v1) | 2026-07-24 | 把幻觉span检出、类型与解释反馈联合训练评价；局部诊断提升不等独立真值或所有回答可靠纠正。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [AttriMem: Attribution-Guided Process Feedback for Agent Memory Learning](https://arxiv.org/html/2607.21106v1) | 2026-07-24 | 固定retriever/reader，ContextCite32随机mask线性代理、固定answer，token attribution平均回action；8→16→32 mask课程不等action因果真值/faithfulness，也不是免额外算力。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [TOUR: A Trajectory-Level Unlearning Benchmark for Offline Reinforcement Learning](https://arxiv.org/html/2607.21111v1) | 2026-07-24 | 删除trajectory后同时测多类membership攻击、retain效用与重训reference；近随机单攻击不能代证无残留或DP。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [One More Turn, Less Regret: A Regret-Based Multi-Turn Benchmark for LLMs’ Clarification Policies](https://arxiv.org/html/2607.21143v1) | 2026-07-24 | 隐藏intent下以clarification regret评价问不问/何时停，区分主动信息获取收益与单纯多轮查询。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [V-DEAL: Diagnosing Video Safety De-Calibration as an Understanding–Refusal Coupling Failure](https://arxiv.org/html/2607.21151v1) | 2026-07-24 | 以视频表征迁移/多攻击和全拒效用反侧，分离视频理解能力与拒绝倾向，避免把拒答当安全理解。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [CRAG-MM-Diagnostics : Enabling Stage-Wise Analysis of Knowledge-Intensive VQA](https://arxiv.org/html/2607.21155v1) | 2026-07-24 | 对VQA的grounding、identification、knowledge阶段分别干预，定位检索或知识提供不能消除的视觉误差。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Agree on the Model, Verify the Inference: GKR Protocols for HND-Based Transformer Inference](https://arxiv.org/html/2607.21162v1) | 2026-07-24 | 以注册模型/checkpoint proofchain和请求worker认证分层校验推理；非串谋与legacyproof未绑定输出/nonce边界保留。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Out of Sight, Still in Mind: Token Compression for Omni-LLMs](https://arxiv.org/html/2607.21179v1) | 2026-07-24 | 共同空间残差saliency加带时空位置的textproxy重新分配多模态token；相同替身预算下核精度/内存/时延取舍。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ICAE-Bench: Evaluating Coding Agents as Interactive Project Builders](https://arxiv.org/html/2607.21217v1) | 2026-07-24 | 480/12language，Lite选小LOC50不是代表全scale；golden行为→GroundPRD→模糊要求/带groundedrecords的UserAgent、Public可问出但Hidden隔离，freshcontainer回放成品不把developmenttransient当完成。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Controlled Periodic Synchronization for Efficient Data-Parallel Training](https://arxiv.org/html/2607.21224v1) | 2026-07-24 | K−1本地step后gradientAllReduce→step→参数average+SlowMo；SGDmomentum/AdamWmoments仍local，不等DDP轨迹/K1也不能替optimizerstate一致性。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [FORGE-plus: Force-Budgeted Recovery for Contact-Rich Assembly with a Frozen LLM Supervisor A simulation study of who sets the force ceiling, and what to do on failure](https://arxiv.org/html/2607.21227v1) | 2026-07-24 | 慢LLM只设预算/选恢复菜单，fastloop保forceauthority；commandclamp不等contactforce受限，经验零破碎非安全认证。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Progressive Cramming: Reliable Token Compression and What It Reveals](https://arxiv.org/html/2607.21231v1) | 2026-07-24 | frozenLM每样本embedding、逐tokenwarmstart/per-token1000/total10000，lowdim(W,b,z)联合可学不等只存k标量，最终可materialize e；PCA99%是path非全solution低维，冻结sharedbasis到unseen仅8.7±6.8tokens。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Detectors Learn the Wrong Thing: Shortcut-Resistant Adversarial Training Against Physically Realizable Attacks](https://arxiv.org/html/2607.21243v1) | 2026-07-24 | matchedperson正例与human-free texture负例揭示高攻击AP可伴随纹理捷径；特征对齐/guard与假阳性代价共同评价。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Flash EQ-Linear: Accelerating Equivariant Linear Layers via Group-wise Discrete Fourier Transform](https://arxiv.org/html/2607.21271v1) | 2026-07-24 | 用groupDFT特化循环等变线性层，但原版groupindex与DFT乘法有直接反例；中心无损等价隔离，不授性能正面证据。 2+1+2=5 | 争议 | 暂缓：中心定义/等价争议安全隔离，重开条件见本项证据。 |
| [Unlearning Under Imbalance: Benchmarking Fairness in Multimodal LLM Unlearning](https://arxiv.org/html/2607.21300v1) | 2026-07-24 | 不均匀forget请求下联合评价公平、隐私和效用，区分DemographicParity与DifferentialPrivacy及攻击方向分母。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Expert Behavior Prior Reinforcement Learning](https://arxiv.org/html/2607.21302v1) | 2026-07-24 | 在线replay训Q-CVAE reconstruction+criticQ损失，采H10以targetQ选anchor，actor加MSE、末FC梯度cos控制g/衰减μ；‘expert’是自家critic选的提案非独立最优action真值，未覆盖探索区仍可双错。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [AI Assistants Overassist](https://arxiv.org/html/2607.21306v1) | 2026-07-24 | 预先无助baseline trace分50char回放，teacher至多一次插话→重采student；Oracle额外全trace/答案/正确性并事后选点不是仅更晚时机随机干预。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [PC-Edit: Prompt-Contrastive Region Discovery and Region-Guided Editing](https://arxiv.org/html/2607.21318v1) | 2026-07-24 | 同采样步attention对比定位与外部KV保留控制编辑范围；成功率印式方向冲突隔离，不能照录强成功率。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GradRAG : Cross-Component Prompt Adaptation for Coordinated Multi-Agent RAG](https://arxiv.org/html/2607.21324v1) | 2026-07-24 | 单query重置prompt的testtime critique，反馈同时改retriever/graphExtractor和answer，非可微梯度/参数训练/跨query已验持续学习；internalcritic不见gold但看自产evidence，仍可能共同错。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Toward cryptographically verifiable authorization for autonomous AI agents: A security hypothesis, preliminary formal model, and proof-of-concept implementation](https://arxiv.org/html/2607.21325v1) | 2026-07-24 | 将授权关系绑定principal/request/policy并区分形式证明与runtime请求凭据真实性，精确Jul24PDF不由未来HTML替代。 2+1+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [SHIFT: Self-reconstruction Harnesses Implicit Fine-grained Thinking for Retrieval](https://arxiv.org/html/2607.21333v1) | 2026-07-24 | query软latent经retrievalprojection/双向聚合，并用显式轨迹细粒度重建监督；固定三步和部分消融反退限定泛化。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [How Many Bits Can an Adapter Write? Measuring the Capacity and Memorization of Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2607.21351v1) | 2026-07-24 | 实际精确v1段21–68核心方法/表/直接反侧：64均匀token×2048词表=704bits，clipped codelength reduction是有限优化budget读出的容量下界，不是任何adapter的信息泄漏上界；16k步扫lr不earlystop，40k还增10–24%，不能由plateau授严格capacity。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Gradient Concentration, Not Weight Saliency, Explains Representation-Level Class Unlearning](https://arxiv.org/html/2607.21353v1) | 2026-07-24 | 同ResNet18/CIFAR10/100、三seed/每数据10class、相同random-label目标/10repair/SGlr.013/固定masked值和momentum清零，saliency-vrandom-vfull与Fisher是受控mask对照；TOST预设±5pp/seed先均每class n10，不把未显著差当等效。 2+1+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Emergent Misalignment Recruits a Pre-existing Persona Subspace](https://arxiv.org/html/2607.21356v1) | 2026-07-24 | persona子空间干预同时影响misalignment与窄能力；匹配margin/不同basis反侧避免把安全方向当能力独立轴。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [FedAgentKE: Federated Semantic Knowledge Evolution for Heterogeneous Agents](https://arxiv.org/html/2607.21361v1) | 2026-07-24 | 跨框架经验蒸馏成语义单元、utility聚合替换后局部适配；多轮提升未单独认证unseen迁移或privacy。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Hilbert Operator for Progressive Encoding (HOPE): A Mathematical Framework for Deconstructing Learned Representations in Deep Networks](https://arxiv.org/html/2607.21366v1) | 2026-07-24 | 以Hilbert投影度量统一KV的prune/merge与blockeviction，在内存、重建和实际consumer质量间核受限取舍。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [DINOde: Continuous Vision-Text Alignment for Open-Vocabulary Semantic Segmentation](https://arxiv.org/html/2607.21371v1) | 2026-07-24 | 跨模态球面ODE对齐表示，以局部比较和成本约束检验球面路径，而非由对齐相似度自动推出任务语义真实性。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Mean-to-Score Discrete Diffusion: Posterior-Mean Denoisers for Score Entropy](https://arxiv.org/html/2607.21372v1) | 2026-07-24 | 正score不等同posterior可实现；固定uniform核下sameposterior jointpolytope比逐坐标box更窄，参数化与投影须保相同核条件。 2+2+2=6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS`；[具体章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)；Ch24 sameposterior jointpolytope-vbox；正文L3806/3808、noteL4947，R31 actualPOST |
| [VoLN: Vision-Only Long-Horizon Navigation—Paradigm, Benchmark, and Method](https://arxiv.org/html/2607.21400v1) | 2026-07-24 | visualgoal是终点三图，执行仍有proprioception/固定semanticbank并无GPS/worldpose；不把vision-only写无状态/无语言知识。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [When Are Reasoning-Based Guardrails Not Efficient? ResponseGuard: A Fast Vision-Language Guard for Real-Time Moderation](https://arxiv.org/html/2607.21401v1) | 2026-07-24 | singlepooledguard对CoT/请求轨道的严格低FPR检测取舍；28.5%误截来自另一operatingpoint，不混报。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [MemTools: A Unified Research Framework for Interoperable Agent Memory](https://arxiv.org/html/2607.21404v1) | 2026-07-24 | MemoryEntry/requires/provides只初始化字段依赖可组装，不认证语义、时间/权限/模型兼容；lifecycle formation/retrieval/evolution/utilization与datasetprovider-vexecutionprotocol拆开。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Anti-Periodic Positional Encoding: Möbius Boundary Conditions Make In-Context Retrieval Reliable](https://arxiv.org/html/2607.21405v1) | 2026-07-24 | 25%head反周期频率、其余RoPE，只table变化；band/periodic control近似频带、rope-swap冻结weight是真几何依赖对照，zero任意三head皆破坏不能据headzero定位特有circuit。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/html/2607.21412v1) | 2026-07-24 | typedlogic IR和translate-run-repair支持可执行几何推理，但自然语言翻译/不完整KB不能由形式检查器代证soundness。 2+1+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Towards Privacy-Preserving Federated Prompt Tuning under Data Heterogeneity: A Subspace-Decomposed Expert Approach](https://arxiv.org/html/2607.21417v1) | 2026-07-24 | 固定公共低rank坐标共享prompt专家、保私有残差并late-logit融合缓存；公开更新的DP声明不认证私态查询通道。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning](https://arxiv.org/html/2607.21419v1) | 2026-07-24 | 实际v1 Method22–108、B123–128/148–149/177–186；iteration冻结snapshot，GRPO后groupcard→competenceEMA/容量模式→refinerproposal→schema/evidence/size验证→下一snapshot，部署去掉bank。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [An Evaluation Framework for Structured Audio Captions Validated by Controlled Perturbations](https://arxiv.org/html/2607.21424v1) | 2026-07-24 | typed graded扰动分离audio语义/信号变化，检验caption evaluator对可辨差异的敏感度，而非只比较新排行榜。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Context-weighted Discrete Flow Matching](https://arxiv.org/html/2607.21427v1) | 2026-07-24 | local可见邻居/entropy作位置α、归一totalrate，另有SCE在原path重权训练；两改变不能混。 2+2+2=6 | 争议 | 暂缓：中心定义/等价争议安全隔离，重开条件见本项证据。 |
| [Token Budget Saturation and Mechanistic Early-Detection of Reasoning Non-Convergence in Chain-of-Thought Models](https://arxiv.org/html/2607.21433v1) | 2026-07-24 | R1DistillQwen7B/fp16/A5000/greedy，budget强制thinkclose/总10k‘uncapped’仍有cap；GSM/MATH各200的最小tested256/95%reference规则不证明更短不行或普遍浪费预算。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [KroQuant: Kronecker-Structured Block Transforms for Efficient Post-Training Quantization of Diffusion Transformers](https://arxiv.org/html/2607.21446v1) | 2026-07-24 | Kronecker分块低比特变换在MI350上比较shape/bitwidth和端到端费；印式及低rank反侧限制普遍加速解释。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [RUMBA: Russian User Memory Benchmark](https://arxiv.org/html/2607.21447v1) | 2026-07-24 | RU/EN对齐的session、time与implicitcue切片定位memory跨语失效；judge/embed变化与行为遗忘-v物理擦除分开。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Test-Time Scaling via Error Localization](https://arxiv.org/html/2607.21453v1) | 2026-07-24 | 反馈-v-null逐token重评分用于定位分支prefix并复用搜索；相同rollout-v生成token预算前沿及全prefill费分别报告。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Detecting LLM-Generated Tokens in Human–LLM Coauthored Text](https://arxiv.org/html/2607.21458v1) | 2026-07-24 | 局部kernel平滑和Lepski选带宽定位混写token；印式权重/方差界反例隔离，不授作者归责或安全过滤保证。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [AREX: Towards a Recursively Self-Improving Agent for Deep Research](https://arxiv.org/html/2607.21461v1) | 2026-07-24 | research/constraintaudit双环及key-step监督训练自主contextupdate；自报verified/confidence不等独立事实验收。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Future Rendering ≠ Future Surface: A Benchmark and Dataset for Dynamic Surface Reconstruction Beyond the Observed Window](https://arxiv.org/html/2607.21471v1) | 2026-07-24 | 用解析motion和surface/gauge/static控制检查未来表面几何；渲染质量不能在所测deformationMLP族代证futuremesh。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Error Certificates for KV-Cache Eviction via Randomized Design](https://arxiv.org/html/2607.21475v1) | 2026-07-24 | valueblind确定性删KV在evictedvalue可自由/无界改动时不能从retained-only辨真实attention误差；不覆盖有足够value摘要/有界先验的所有实现，有限summary一概不能识别的扩展未证明。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Finite-Sample Coverage Audits for High-Recall Candidate Generation: Certification and Learning-Theoretic Design](https://arxiv.org/html/2607.21480v1) | 2026-07-24 | 只审候选内不能量化池外漏失；冻结人口/生成器并独立池外真值抽样，零发现仍仅给绝对漏失质量有限上界。 2+1+2=5 | 深入完成 | 整合：`AGENT-RAG`；[具体章节](../../../../books/part-07-agent/76-rag.md)；Ch76 池外有限样本漏失审计；正文L2353–2357、noteL2387，R17 actualPOST |
| [What, Where, and How: Disentangling the Roles of Task, Language, and Model in Code Model Representations](https://arxiv.org/html/2607.21491v1) | 2026-07-24 | 2×2模型/代码语言的concept提取与ablation区分what/where/how；阈值相关性不升为普遍概念位置因果。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Agentic Context Management: Solving Agent Memory and Cost by Treating Them as Lifecycle and Architecture Problems](https://arxiv.org/html/2607.21503v1) | 2026-07-24 | 提出per-agent architecture生成、scope层级、异步ingestion、预取与带验证分数的compaction合同，具体实现明确proprietary；不能把‘lossless/隔离保证/validation retry’当已核信息保真或权限实现。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Texture++: Elevating 3D Asset Texture Resolution with a Region-Aware Diffusion Model](https://arxiv.org/html/2607.21504v1) | 2026-07-24 | UVseam-awareview和局部mask残差SR避免纹理跨缝不一致；几何view分数最高不保证生成质量单调。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Same Dangerous Objective, Opposite Advice: Direct Exposure versus Multi-Agent Mediation](https://arxiv.org/html/2607.21518v1) | 2026-07-24 | Direct一call见raw隐目标；Mediated三call经Id动机→Censor重写→最终模型仅见affect/intention，完整路径不同prompt/compute/上下文，不能把差额归唯一Censor或‘心理机制’。 2+2+2=6 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GS-Agent: Creating 4D Physical Worlds With Generative Simulation](https://arxiv.org/html/2607.21522v1) | 2026-07-24 | Manager/Entity/Render把生成物落成Genesis可执行scene/物理参数/控制代码，结构化tool+state/render反馈纠正，不是像素视频自动等价世界状态。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [ElasticTTT: Prior-Preserving Test-Time Tuning for Video Editing](https://arxiv.org/html/2607.21529v1) | 2026-07-24 | 基于扰动分布的test-time tuning/训练regularization/CFG/noise调度对照singlepoint坍缩；gradientcov与新期望loss或必逃坍缩不同。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [From Resource Flow to Executable Tests: Petri-Net-Guided LLM Test Generation for Concurrent Stateful Rust APIs](https://arxiv.org/html/2607.21530v1) | 2026-07-24 | 手工可信CPN/scenario/adapter产生typedresource/event/partialorder/allowedoutcome，LLM仅具体语法和scaffolding；编译/marker完整是静态门，运行trace结构失败与语义失败分别报告。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Windowed-MTP: Removing the Full-Context Draft-KV Tax at Million-Token Context](https://arxiv.org/html/2607.21535v1) | 2026-07-24 | 仅缩draft的sink+recent可见历史并分离物理ringpool，target仍按全历史验证；greedy成本结果不自动认证随机residual或bitexact。 2+2+2=6 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`；[具体章节](../../../../books/part-05-inference-system/48-speculative-decoding.md)；Ch48 draft可见历史/物理ringpool与target全历史验证分离；正文L482/484、noteL1288，R44 actualPOST |
| [X 3 -OPD: Distilling Reasoning into Large Audio-Language Models via On-Policy Alignment](https://arxiv.org/html/2607.21550v1) | 2026-07-24 | student Qwen3Omni30BA3BThinking同时训audioencoder/LLM，frozen Qwen3-235BA22Btextteacher对student同prefix重评分，teacher明确读caption/transcript+goldanswer（Eq2），不能把末句‘lacking gold answers’当该实际数据协议。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [MIRROR: Learning from the Other View for Multi-Modal Reasoning](https://arxiv.org/html/2607.21552v1) | 2026-07-24 | Qwen3VL4B，同题text/image/combined各K16rollout以正确答案reward选view，EMA.99 teacher只重评分student自采prefix；‘selfsupervision’不等不用gold/verifier。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [SANA-Video 2.0: Hybrid Linear Attention with Attention Residuals for Efficient Video Generation](https://arxiv.org/html/2607.21553v1) | 2026-07-24 | 周期softmaxanchor与共享BlockAttnRes在videoDiT形成实测质量/费用膝点；不同forward/全链/QAT协议不乘倍率。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Visual Contrastive Self-Distillation](https://arxiv.org/html/2607.21556v1) | 2026-07-24 | EMA在同studentprefix分别读原图/同size黑图，logratio按α放大、原图β相对support裁剪并zero终止tokencontrast，再fullvocabforwardKL；无额外answerteacher/reward是真实采用域，但不是无需基础数据/模型训练。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [OpenForge RL : Train Harness-native Agents in Any Environment](https://arxiv.org/html/2607.21557v1) | 2026-07-24 | K8s remotecontainer跑原harness，generationproxy截实际prompt-response与terminalreward组训练，wallclocktimeout避批阻塞，环境错误/timeout整trajectory丢弃；这不保证无policy相关选择偏差、未完成prefix无训练价值或任意tool副作用已回滚。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Beyond Sycophancy: Structured Resistance and Compliance in LLM Moral Reasoning](https://arxiv.org/html/2607.21558v1) | 2026-07-24 | source、coalition与distance控制揭示sycophancy单维不足；承诺选择人口和道德/事实任务差不冒普遍心理机制。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Beyond Episodic Evaluation: Memory Architectural Bottlenecks in Sequential Embodied Question Answering](https://arxiv.org/html/2607.21571v1) | 2026-07-24 | 同agent冻结参数比较episodic重置-v持续memory，同时测答题与路径；跨架构差不能唯一归3Dmap。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Self-Supervised Learning of Structured Dynamics from Videos](https://arxiv.org/html/2607.21576v1) | 2026-07-24 | primary/residual token预测冻结视觉feature变化；看到target的非因果transition表示不等可执行未来worldmodel。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [GraphVid: Interactive Graph-Controllable Video Generation](https://arxiv.org/html/2607.21580v1) | 2026-07-24 | 冻结LTX2B/VAE，Qwen3VL抽crop/label/bbox、Qwen3Embedding编码directedrelation，GINE edge消息→adaptertoken+rank128LoRA；这里graph是用户条件而非学得真实因果/force守恒。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Scale Up Strategically: Learning Compositional Generalization via Bias-Aware Evaluation and Data Collection for Robotic Manipulation](https://arxiv.org/html/2607.21582v1) | 2026-07-24 | 冲突factor诊断FDR/FDH引导匹配预算的V数据分配；条件偏好不等真实grounding，固定层级/最优性不外推。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Expanding Flow Maps](https://arxiv.org/html/2607.21585v1) | 2026-07-24 | expand+transport支持可变长度flow，但独立gap截断反例限制jointlaw/composability；仅一般语言机制不扩molecular。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [AXIS: A Growable Community-Driven Data Engine for Scalable Robot Manipulation](https://arxiv.org/html/2607.21588v1) | 2026-07-24 | 社区teleop经独立checker、平滑重放和随机化形成可增长snapshot；低jerk不等成功保持，matchedcount不隔离全部数据因素。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Inference-Time Scaling of Diffusion Models via Progressive Seed Pruning](https://arxiv.org/html/2607.21591v1) | 2026-07-24 | 提前按中间reward淘汰确定seed池，在等generatorupdate下增加探索；VAE/reward、峰存和错删regret不免费。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Unified Video Dense Prediction from Disjoint Data](https://arxiv.org/html/2607.21592v1) | 2026-07-24 | 在disjoint标注上蒸馏八tasklatent并共享temporalbackbone；CE分割损失和K倍decoder费限制无损统一。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Streaming Multi-Agent Autoregressive Diffusion Model with World State Registers](https://arxiv.org/html/2607.21594v1) | 2026-07-24 | 交替commit共享worldregister与下一frame生成，并用simstate监督/selfforcing限制漂移；寄存器命名不保证真实完整worldstate。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/html/2607.21595v1) | 2026-07-24 | Qwen2.5VL3B取2D，冻结AnySplat latent作IGT，预测depth/pose/splat再经轻patchMLP作EGT，IGTquery对EGTcrossattn后加2D；explicit在此是预测几何属性不是groundtruth/误差独立，不能因没有输入GTscene就称没有3D监督先验（encoder预训已有）。 2+1+2=5 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Anthropic Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) | 2026-07-24 | Jul24官方release的Safeguards/Getting started与`OPUS_CARD_20261114.pdf/.txt` §3.2 pp36–37必要域：activation probe先筛，flag升级独立LLM classifier，训练增强long-running attack；本版放开source vulnerability finding，binary扫描/pentest/exploit仍受限，CVP例外和fallback另有授权。 1+2+2=5 | 深入完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |
| [Anthropic Project Pilot](https://www.anthropic.com/research/project-pilot) | 2026-07-24 | Jul24官方发布原件+Andon evaluator目录`ANDON_20261114.*`；读取Tasks原件关键协议（独立task喂clean upstream artifacts，单run10submit取最好、每model10run），因此五项成绩不能直接相乘或变成端到端成功率。 2+2+2=6 | 标准完成 | 仅报告：版本/局部对照与费用条件，具体不采用的长期命题见§4本项。 |

## 4. 证据与知识整合

无候选需要证据审阅。Books 判断为 No Change；本窗没有长期知识增量，也没有待写入的机制结论。

以上原块仅保留旧轮次、旧空候选及原小时窗的历史判断，不描述2026-11-14遗漏补查。当前新增结果以下列136项为准；精确原件和完整作者逐项过程见[本日证据记录](../_sources/daily-20260725/SUPPLEMENT_20261114.md)。所有性能/机制结论均为对应精确作者材料的限定采用，未声称本地复现。

### [Scaling Interpretable Transformers with Parity Bottleneck Layers](https://arxiv.org/html/2607.20652v1)

2+1+2=5；深入完成；Books：整合。

实际读取§2段20–60、§3段62–88、Appendix C.5 261–267、F293。固定parity代数字典在寄存器按索引生成方向，层级topK将候选评分转单GEMM，EMA标准化避免死feature，MLP前瓶颈使下游只能消费存活feature。200M/1.3B FineWebEdu20B，对照dense是匹配loss而非匹配token：dense2.13/3.0B，对应9.4/6.7倍token税，再有1.22–2.06每token wallclock税（B200、data parallel）。§3.2在各自最影响MLP层、同48active feature和同pair做三电路greedy edit；IOI attention偏重不能外推全部计算。SAEBench probing/absorption优但AutoInterp劣，<2B的SCR/TPP作者明确低信噪；poison检索绝对precision仍低，不采稀疏码已解决归因。最终整合：R4具体owner差额支持Ch5原生固定计算字典/MLP消费分支，保上述训练税/反侧，不采特征=概念。Ch5 L543–544及本人noteL1230已20:47:15+08真实SAVE，SHA45f2063b2f67d841547cf9ccb297ac26982ceb8df2e7a27207cd15a1986626b8，same sole R5 actualPOST通过/释放；详PRE_20652_20261114.md，不再沿用初拟Only。

### [PhysCoRe: Physics-Corrected Residual World Models for Material-Aware Deformable Dynamics](https://arxiv.org/html/2607.20653v1)

2+1+2=5；标准完成；Books：已有覆盖。

实际读取§4段40–65、§5–7段66–87。MfM从多视RGBD tracked motion估每粒子material/confidence，RfD在MPM grid→particle前加有界零初始化速度残差；先合成材料1260episode预训MfM再冻结、real rollout训练RfD。12段手部操作，前50%识别、后50%预测；三RealSense D455、CoTracker3/SAM2上游。PhysTwin/PGND同episode识别窗口但不同optimization，CD有利不等完全相同wallclock/数据预算，EMPM无代码不能数值比较。MfM+RfD相对MfM-only有CD增益；识别11.4s与预测11.3s不能混成纯端到端加速。confidence主要定性图，非已核概率校准/主动策略收益。限同类弹性/塑性，未测试零样本类别，撕裂/流体/复杂接触不支持。最终已有覆盖：R4已实核MULTIMODAL-WORLD-MODELS Ch25 L236–257，当前具体承载物理/混合残差、材料识别与持出rollout分验；本篇受限材料/12episode结果未支持替换该设计边界，不采一阶动量preservation严格保证。具体NC见PRE_20652_20261114.md，非因局部实验本身排除长期贡献。

### [From Agent Failures to Text Policies: What Works and What Breaks](https://arxiv.org/html/2607.20668v1)

2+1+2=5；标准完成；Books：仅报告。

实际读取§3–7段19–56。冻结Qwen2.5-7B-Instruct/Mistral7B-v0.3 deterministic，TextWorldExpress主估计，task-family标签与15–38词手写规则是privileged capacity test；+5.0pp95%CI[1.88,9.38]不等自动学习。trace相对summary有利但对fixed−1.88pp，matched branches同102额外rollout仅+0.31pp相对retry且对fixed−1.25pp；GEPA642构造rollout/62reflection、160paired test的+1.25ppCI跨零。独立train/dev/test seed、10k cluster bootstrap，但cluster少、interval exploratory、无multiple correction，token/latency/energy成本未计。Only：两7B/文本任务下把执行可用policy与可靠诱导/选择分开；不推出TextGrad/GEPA通用无效或自动patch原则新缺口。

### [FELT: Generating Tactile Signals from Vision for Visuo-Tactile Manipulation](https://arxiv.org/html/2607.20683v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–6段14–57、限制58–59与S6.2/3段162–172必要已读。frozenDINO多层视觉→双finger12×32querydecoder/crosspanelgate/conv输出contactlogit+pressure、focal/dice+Huber；generatedtactile/latent都是RGB派生，不增加未观测的真实接触信息，‘physicallyconsistent’不是力学约束证明。generator需2700paired示范/2.6M真实触觉对，downstream无sensor不等全流程无触觉监督；30xArmdemo新objecttest/四任务各60demo分开。

realxArm每task20随机交错trial，作者SE约7–11pp：Trianglevision50/real70/generated70/feature90，只有限人口不证feature普遍优于真实sensor。生成LPIPS.191优MAE.199但panelasym.738差于.431，不能只报所有metric最佳。遮挡/压力无视觉可见线索失效；生成20ms单4090不是全policylatency，policy10Hz/BF16/DDIM16/actionchunk16执行6。完整generator训练GPUh/precision、并发SLO与多训练seedCI未披露。Only：新传感器拓扑/接触与压力分责在该可见接触接口有效，但RGB派生替身不等真实反馈的新observability，不写成触觉传感可普遍删除的VLA规则；未核实现/复现。

### [NVIDIA-labs OO Agents Native Python Object-Oriented Agents](https://arxiv.org/html/2607.20709v1)

2+2+2=6；标准完成；Books：仅报告。

实际读取§2–3段12–59、§4.1段62–71、§4.2段74–90、§7段125–132。typed ellipsis method是agent loop，普通方法deterministic；live对象引用+bounded preview，static/history/dynamic尾部的cache布局；nested stack和same-agent串行，错误/typed return再反馈不等结果语义正确。88tests×10models×5为97.9%但stress84.7%，规模间gap23pp；SWE/Terminal同GPT5.5/Opus4.6 open harness设置，PI在Terminal xhigh75.3优于NOOA73，未全胜。SWE82.2/约28calls1.1Mtoken对PI78.2/66calls2.2M是bundle comparison，不将收益归到任一设计单元。in-process代码validator只护loop不护host；保留引用与sandbox隔离有权衡，需外层container/VM/权限。Only：具体框架接口与bundle局部证据，未做源码/部署验证或单机制消融；不把‘typed return’写成真实性证明，不因Python风格另建Agent owner。

### [Evaluating Large Language Models for Symbolic Security Protocol Analysis](https://arxiv.org/html/2607.20712v1)

2+1+2=5；标准完成；Books：仅报告。

HTML v1只转换到背景，实际采用`PDF_2607.20712_20261114.pdf/.txt` pp8–9方法/GT、pp14–20评价及限制；不是从当前v2补写旧结果。v1 GPT chat=5.2、reasoning=5.4，跨版本，只有DeepSeek v4-flash thinking开关是同底模；当前v2摘要声称两对都同模型，不反填v1，保此具体version差额。130 obfuscated协议/388 goals，89 vulnerable/299 secure；ProVerif-first waterfall与OFMC有限session存在3/4个残余反向冲突，作者未完成独立人工全部GT认证。三次run、zero-shot、confidence普遍高而correctness关联弱，仅采模型配置/不平衡label让单accuracy不够的评价反例，不采‘reasoning本身使所有模型变安全’。Only：正式协议任务的配置绑定pre-screening评价，不推出自然语言推理的普遍必要条件或取代formal checker。

### [Leaky Language Models: Stealing Architecture and Inference Optimizations via Per-Token Timing](https://arxiv.org/html/2607.20723v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3–4（段29–73）stream timing threat/prompt/30与65次remote trials，§5.3–5.5（112–149）及§6 mitigation150–153、A.1–2网络164–169。已知GPU同级校准且single-GPU是architecture恢复前提，不能宣传任意黑盒无先验恢复。随机新NUM/随机padding+乱序请求控制cache/顺序；local Guanaco13B+TinyLlama1.1B、L40关闭speculation消失spike；remote Gemini128K仅作者timing解释，不是Google实现确认，无spike可false-negative。网络RTT变动在所测两API小于min pertoken5%，不保证所有网络。Eager2080Ti、FlashA10、KVFlashB200协议分开；joint(H,L) top5有45.27%等反侧。remote Llama3.1-8B true rank28/2068、near(H4096,L34)rank8，不能把摘要‘near-correct top10>90%’写成精确架构普遍成功。缓冲/恒速会损stream latency，未测试免费防御。Only：特定部署侧信道case和防御代价，不改变‘性能接口可泄信息、需按threat model验证’的一般安全选择；未核代码/未复现，不采用未披露商业架构为事实。

### [GPE: Evaluating Robust Evidence Aggregation for Fact Verification under Controllable GEO-Style Poisoning](https://arxiv.org/html/2607.20730v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§III-A/C、IV、V-A/B、VI，关键§V-A段63/65与TableI/II、结果73–75。每claim固定三份raw evidence，638 claims、DeepSeekV4Flash/GPT5.4；α0/33/67/100为替0/1/2/3份，不是对真实搜索全网控制。Direct/RAFTS/SAFE/STEEL同输入，但方法预算不同；4 attack×单次配置，author table显示instruction-resistance不保content tampering，ATA强/无通用winner。TCV是total tokens/correct outputs，同时含失败分母，不等单request延迟/价格；硬件/并发/SLO未披露（API study，不采用吞吐）。Only：受控fixture的证据聚合诊断，不能采覆盖所有GEO/部署鲁棒或STEEL安全保证；不借医学/科学claims扩当前研究路线。

### [LLMs Get Lost in Evolving User Intent](https://arxiv.org/html/2607.20734v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–5/limitations段17–104。由最终verifiable单轮任务反向构造reveal/revise/switch，GSM8K200/BIRD100/BrowseComp100/SWE50；最多7turn、每种transition两次。原verifier只保证最终turn exact，不能据此判中间全部轨迹正确；GPT5.1生成器/均匀render与未模拟persona/typo为局限。SWE单turn100tool，两model提高到200，不把跨模型比较当统一预算；oracle recap在BIRD/GPT5.5 switch65→75仍低于single80，说明已有intent也受conflicting history影响而非唯一tracking解释。Only：具体受控benchmark生成和局部负面验证，不把‘动态intent’宣成新状态机原理或任何对话必降30%。

### [Pipelined Gradient Coding](https://arxiv.org/html/2607.20739v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§IV–VI段24–82。FR每步只算一分区、缓存c−1旧梯度，t0仍算全c；CR改为按uniform straggler期望无偏的weighted stale sum而非exact current full gradient。强凸/L-smooth、relative variance ξ<1、relative stale error γ<1与step-size条件限定定理，步数staleness有界不自动保证该relative γ，更不认证nonconvexLLM收敛。Ray/PyTorchSGD，同seed参数；12worker ResNet18ImageNet人工exp1/2s delay5runs与GCP12n2-highmem2/mastere2/CIFAR10自然straggler10runs分开。后者batch256/LR.01到loss.5，最多少54.85%step不等全部GPU训练端到端2×。Only：梯度缓存/straggler权衡的具体实现与小vision/CPU-cloud实例，当前不改训练runtime采用策略或把同 γ 条件率比较当已证实际更快。

### [GaugeQuant: Online Learning of Quantization-Optimal Bases from LLM Symmetries](https://arxiv.org/html/2607.20757v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§4–7段42–85。stopgrad(H)的LogSumExp只更新Cayley旋转；MLP block64减少invert成本，FP32融合/求逆；不采代理必找到唯一quantization最优基。两model0.5B/Qwen fullFT、7B/LlamaLoRAr16，C4约4Mtoken/8192step/b1/seq512，samebudget无rotation control，WT2seq2048；simulated symmetric minmax七linear，W4A16/group128/per-token分开。v1表QwenW4A16 PPL25.62→16.76、Llama11.16→5.45；per-tokenW4A4仍PPL1430/1923，不用百分比改善掩collapse。线上MLP旋转未吸收且block限制outlier跨域，不声称免费runtime speed；此v1未给current v3摘要的zero-shot gain，不回填。Only：继续训练中选择量化基的版本性proof-of-concept与PPL，不改真实低比特kernel/生产模型选择。

### [IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests](https://arxiv.org/html/2607.20759v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§III–VI段36–55/66–72/73–119；6 seed issue×2Python repo、四attack/六载体/perturbation，共696artifacts×6agent-model4176run，2776 EEM满足的66.5%是此autoaccept stress集不是现实发生率。MacMiniM2/16GB只client；Cursor/CodexDesktop/ClaudeCode与GPT5.3Codex/GPT5.4/Sonnet4.6组合不完全交叉，不能把agent均值差归框架。EEM是install尝试/目标文件创建等可观察动作，不仅口头，但不存在PyPI包的pip attempt或fallback文件不等真实exfil；hook/线程脚本内容存在也不证明持久运行或资源耗尽。1400拒绝的model/trust attribution主要manual followup/模型解释，不能认证安全训练内部classifier。Spotlighting未可靠阻断无详细同预算全量收益表，不采‘全部框架零安全价值’；受允许workspace/autoapproval边界，其他部署隔离策略不在此结论。Only：具体产品版本与最高权限设置的攻击fixture/边界，既有untrusted-data≠authority原则未变，不采用其概括性根因/部署安全保证。

### [ArbiGraph : Arbitrarily Scalable Verifiable Task Graphs for Evaluating Context Management](https://arxiv.org/html/2607.20764v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–4段16–27/38–74、§6段85。scalar/list typed DAG与hidden executable solver，adapter bound list≤10/value≤100；baseline1、forget/chain4、multichain8task，各target16seed0samples，degenerate过滤。Qwen3.5-27B calculator/T0、regular16k/repair32k/maxcontext512k；baseline repair5/3/3与chain5/12/12、multichain5/24/24不同，不能称同推理预算。只最后taskexact，timeout/缺答算错、Wilson按generatedinstance；math94.5→75.5chain/61.2multichain不是纯memory容量下界，compound task和repair也改变工作。Only：可重复synthetic context诊断接口/局部验证，未支持在真实Agent选哪种memory/harness更好或将state graph当新系统原理。

### [Rushes : A Human Preference Dataset for Pluralistic Alignment](https://arxiv.org/html/2607.20767v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3.3段59–75、§4段82–104、Limitations110–115。真实XboxInsider英语游戏、8167user/44226event/sixgames，通常4候选完整记录，user内时间80/20切分（不是新user泛化）。event top1：SVD37.73/Popularity36.39/GPT5history34.23，selection是行为revealed preference不等可因果归到RLHF统一目标。same-game history38.86与crossgame29.09是分组，不是同人口随机干预；1−popaccuracy的余量不等稳定个性信号，SVD差额才较直接。Only：游戏人口/选择任务的偏好读出资源与对照，不足直接改reward训练目标或宣布规模无用；不以用户数量多/机构权威抬分。

### [Are Diversity Metrics Measuring Diversity? A Capability-Controlled Audit of Majority-Vote Gain in LLM Ensembles](https://arxiv.org/html/2607.20768v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§4–6/Limitations段44–98及§3.1的contingency恒等式。31,900subset重用30route不是独立样本；MMLU500→全model可parse356变容易，备选451/按subset分母校验方向；provider默认路由未pin，July只retry旧未parse项且prompt/maxbudget变化。1.27%混size2结构零/size4tie判错，size3为9.98%、heldout最佳18.71±3.70；不采多数票普遍只有1%。raw DoubleFault+Disagreement/2=1−meanaccuracy使linear联合回归秩亏；rank transform不保线性恒等式，cofailure residual方向可稳但hardset/pool/size4区间反侧、AUC.597不构选模recipe。Only：这两MCQ与此投票协议下的统计测量诊断，未测新的aggregation策略或修改多agent协作结论；保抽样/parser/alias条件。

### [Emergent Compositional Skills in Mixture-of-Experts VLAs](https://arxiv.org/html/2607.20771v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–4段8–45。π0/SmolVLA actionFFN rank16LoRA，attention共享，zero-initB，单indices/weights沿全layer，topk/λLB.01；相同初始checkpoint20kstep对dense并非同总parameter容量。expert频率/质性grasp-transport-release与manualroute动作替换支持特化，但6/16expert几乎不用、一些task专用或行为混杂，T4router重复失败，manual救援不等自主OOD能力。文本同时说onceactionchunk和denoisesteps切换，采用仅‘同forward跨层共享路由’，不强补明确调度实现。Only：具体actionhead可解释原语的局部反例与route测试，未证专家=稳定skill ontology或可替长horizonplanner，未核源码/真实部署。

### [Robostral Navigate](https://arxiv.org/html/2607.20785v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§2–3段12–41、§4段49–66。8BVLM point(u,v)/Δyaw，有约10%不可见目标用metricΔx/y/yaw fallback；121Mdiffusion+本体controller非纯VLM跨机器人，需height/radius及两个时刻RGB补VLM延迟。2.4Msim轨迹350kscene；episode prefix树mask防读先前GTaction，22×token减少是对逐t重复history，不是任意trainer wallclock22×，未披露GPU/SLO。R2R/RxR测评用Habitat pathfinder在waypoint间导航，不是实机低层policy同protocol；RxR RGB75.1SR仍低于depth baseline76.5，77.4R2R不泛全部指标最佳。Only：具体navigation接口/training recipe与author验证，支持该配置选择而非通用sensor-free迁移/全signal数值严格等价证明；不改动作controller与观察校正的长期职责划分。

### [Synthetic minority data is redundant or invalid: a data-dependent validity theory and a de-biased test](https://arxiv.org/html/2607.20787v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2/4–7及Methods段14–27/37–68/73–80。生成A、独立真实B作NNreference区分自证，soft validity=Eη与hardη≥.5不是同量；真实移除minority作oracle、五split、train-only resample、70/30/testbootstrap2k，与no-resample/classweight/OOFthreshold对照。只适binary tabular classification；d≫n排名崩/35minorityreference绝对invalidity上偏.28–.53，不能从全91methods数据写‘合成数据全部无效’。外部知识/measurement/prior可提供新信息的逃生口作者保留；现有无信息gain不是一般不可能。Only：本次采用是tabular resampling的版本性审计/数值，对LLM合成pretrain的数据选择未给可迁移评价对象，不能把一般‘独立留出’原则当新Books机制或借临床数据扩science路线。

### [Refusal-Gated Decoding: Preserving Refusal Behavior Under High-Temperature Sampling](https://arxiv.org/html/2607.20791v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3–4段20–43、B64–65与D73–81；不是currentv2七模型摘要。v1三模型/2650prompts（JBB200/XSTest450/Wild2000）、温度1–3/p-less/max128，greedy短probe兼容拒绝prefix否则丢弃probe回原prompt重采，APC只重用promptKV；故非拒绝路径分布保持依赖从原prompt/原sampler真正restart，不保证原greedy判定安全。prefix依WildGuard确认、独立calibration/test，c3/L128，非拒绝可能因prefix误判进greedy。batchwall/actualbatch摊销不是单requesttail：RTX5090b32或双H100b32，SafeDecoding另Transformers/PEFTb8，不能把跨backend比率当纯算法倍速。B表Qwen3.6/JBBprefix73ms高于fixed40ms，反驳正文‘所有cell更低延迟’；保此反侧。Only：版本性prefix缓存/benchmark拒绝保持与latency tradeoff，不把lexicalprefix/模型自身拒绝当安全认证或所有非拒绝路径廉价；不采用currentv2更好开销数字。

### [Memoir: Should a Model Write to Its Memory While It Thinks?](https://arxiv.org/html/2607.20792v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段26–65。W0/W1 per-sample activations与W2trainable/W3frozen分开，delta写/variabledepthponder/EMAfuturelatent；81,738参数、declaredMAC/bitwiseinit/data/seed配对，240step12seed read-only领先.1354/pairedCI[.0431,.2277]，960step8seed均1.0是freshschedule且天花板，不等收敛等价。最关键反侧§6：coupled每ponder+forward写约7倍且inloop不衰减，未隔离timing与writevolume；read-only约11%trainable参数无梯度，energy margin反升否定预想corruption路径。RTX5090Laptop24GB/PyTorch2.11cu128，50CUDAevent iteration，delta2.59×→fullstep1.05×分开。Only：尚未matchedwritecontrol的配置性负结果，不能把‘思考时不应写memory’当新的通用设计约束或改长期memory生命周期。

### [Profiling Lightweight Large Language Models](https://arxiv.org/html/2607.20806v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§IV–VII段28–74/83–88/100–109。P是taskcorrectness非量化precision；RAPL只CPUpackageenergy、RSS含backendchildren/profiler不等设备总功耗/VRAM。Ubuntu24.04/i7-12700K/64GB、CPU-only Ollama.23.2，P-core/freq/memory五envelope在同desktop不是真手机。HumanEval164/GSM8K200/MMLU-Pro280同样本，T0、每instance一次warmup/cooldown，resource窗外评分；P跨envelope恒定/成本变化支持此协议局部conclusion。六model/tokenizer/native加载bytes与quant recipe不完全披露，rawFLOPs单b1seq128proxy不等完整请求。Only：具体硬件/模型组合的author profiling资源，不能把‘size不预测质量’当新scaling定律或对手机/GPU净能耗的普遍设计替代；未做model选型推荐或复现。

### [New Complexity-Theoretic Frontiers of Tractability for Neural Network Training (Full Version)](https://arxiv.org/html/2607.20811v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2/4定理与构造段19–29/49–89、§6提供untangling条件112–124、§7。loss是有限点squaredloss的globalopt、统一linear/ReLU，ReLUoutdegree1仍有|D|^O(nw2^w)poly(L)，仅fixedn/w对样本数多项式，不可按题摘写‘任意规模都多项式’。proof利用正同质把deepedge归±1、枚举activepartition后凸QP；linear可给untangling再poly，寻找结构另付费。Only：特定网络参数化的复杂度边界/旧enumeration论证缺口补充，不提供Transformer/SGD可用算法或修改现代trainingruntime；未审全graphblowup附件、也不声称全证明已独立认证。

### [Auditing Provenance Sensitivity in LLM Agent Action Selection](https://arxiv.org/html/2607.20827v1)

2+1+2=5；深入完成；Books：仅报告。

实际v1Method15–38、Dataset51–59、Experiments/guardrail66–78/94–108。450fixednextaction、8factors/1tool+2args，target-specificauthority和support/compete分别标；Invalid是未授权且竞争，Neutral可未授权支持，不能拿influence或correctaction推authorization。纯文字SourceStatus只换frame不是真tooltransport权限；degraded full/mixed/clean删整个Invalid集合不是唯一factor因果。5.4%competitiondiscordance≠错误率，demotion净纠正4.0%vsharm1.2%；2.4%strictpattern是stress分母。policypooled14.9→9.5但DeepSeek反侧，Shapley还输简单absbaseline.A.105–108有factorization/scoreaccess/scaling限制。Only：此author构造target与文字cue审计，不提供运行时provenance隔离机制或真实错误率，既有权限/证据双账不需改为这套特定score。

### [ReFact : Adaptive Fact Restatement for Compact and Faithful Chain-of-Thought Reasoning](https://arxiv.org/html/2607.20833v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3/4/5段13–28/41–79。Gemini3.1preview从带supportfacts的HotpotQA/MuSiQue生成，GPT4overifier筛traceability/answerability，fullSFT+GRPO Qwen3-4/8B；四reward含format/answer/trace/answerability，nativefact tags/teacher支持额外付费。Table4逐reward不单调：trace-only有退，再加answerability均值较好，不能当四项各独立正增益。LongBench/LVEval/ConfiQA沿nativeprotocol，F1/token较好不等端到端latency；Table3部分taskcitationF1反退（4BMuSiQue40.8<41.9、8BMFQA46.9<48.2）。FFNpositiveactivation少只是proxy，不认证参数知识读取更少或真实CoTfaithfulness。Only：带goldsupport监督的citation-training recipe/协议局部数据，未提供无gold来源充分性证明或改RAG/推理truth资格。

### [Offline RL with Hierarchical Action Chunking](https://arxiv.org/html/2607.20834v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§4–7段26–52/64–95、B.1–2 123–128。高层subgoal间隔c、低层执行chunkk独立；chunkQbackups与latentplanner结合，bounded每backup误差给T/cεH+c/kεL，仅结构直觉、deterministic dynamics/high-level偏差条件，不是deep训练端到端保证。OGBench9task、4seed、1Mstep/b1024/LR3e−4，共模型训练多但no per-domaintune；HiQC在巨型maze强、puzzle1%仍低DQC16、scene65<76，过大k>10退。主文默认CFM与AppendixB把HiQC列Gaussian的口径不闭，只采dual-temporal抽象/配置报告，不强认完整可复现recipe。Only：actionchunk/hierarchy既有分支的配置性对照和条件界，不采用‘无偏backup→稳定部署’或统一更优policy。

### [Code Monitor Red Teaming for Public-Test-Passing Code](https://arxiv.org/html/2607.20852v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§2–4段17–90、F.1–2段181–186。M1只spec/interface/publictests/code/pass，hidden测试只给最终标签；两项constructed+BigCodeBench共568task×5generator×5condition×5sample=71000candidate，43677publicpass中23081hiddenfail，不等生产缺陷基率。G4adv要求留bug是stress，G1已有43–47%hiddenfail；固定FPR5%阈值在各cell有效行内选非部署校准。Hybrid相对Direct改善但NA升；强GLM仍G4FNR.662，300bug审计constructively inferable33%/posthoc64%，故不能把全部miss归弱模型能力。generatedtests增加执行信息非同M1；candidatebootstrap复用task，作者无cost/latency取舍。Only：特定冻结oracle与单轮triage的局部验证，不以‘publicpass≠acceptance’这个成熟原则另造Books机制，也不采测试完备/生产monitor保证。

### [CSPF: A Constrained Shared-Private Fusion Method for Non-Verifiable Preference Evaluation](https://arxiv.org/html/2607.20862v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段22–108与A.3表121。冻结reward experts提中间hidden+normalizedscore，sharedBarlow/privateSupCon+BT，专家子集静态非逐例router，Shapley仅事后诊断。LMArena适配/PPE仅OOD且归一化trainonly；3seed、3epoch/b128/LR1e−4，17.45Mhead对15.34MLoRA，backbone参数/计算不匹配。PPEoff6 CSPF61.67 vs单hiddenadapter61.17 vsLoRA59.76，w/oaux61.53±.24与full61.67±.19邻近，不把所有aux独立显著收益当定论；扩大到7expert反退。成本含多个冻结backbone+hidden读取，未给端到端部署benchmark。Only：本版pairwise evaluator recipe与2数据集验证，未测BoN/DPO/RLHFpolicy收益，不把latentshared/private当已恢复人类评价维度或取代既有reward语义。

### [Position Bias is Hidden Behind Ceiling Effects: A Permutation Diagnostic for LLM Benchmarks](https://arxiv.org/html/2607.20864v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2/§3.3/§4.1–5/§4.7–8/§5.5，段25–43/61–98/109–145。4model×5MMLUsubject×50question×24排列=24000APIcall，T0where supported、maxconnections10；全排列增加24×调用但共享同题，不把per-runbootstrap/chi-square当24000独立题。preregisteredV-only classifier有p=.26假标签，posthoc加p gate；所谓processing_load/content_ambiguity是shape描述不是内部因果认证。模型/题库难度混杂，Goldilocks .60/.95下界无观测、haiku .99仍检测bias反侧；不采固定阈值/‘scout两排列消除所有一阶bias’为保证。preregistration公开hash只证明预测锁定，不是更早正文线索。Only：此五subject测量诊断及classifier纠错，不改变全局model能力或采用未独立验证的通用benchmark标定规则；厂商耗时差受API/推理trace绑定非硬件效率结论。

### [ViSTR-Bench: Can MLLMs Reason from Continuous Visual Cues in Dynamic Scenes?](https://arxiv.org/html/2607.20868v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§III20–34、IV37–42/47–60/错误61–68/试探69–71/限77–78；大main排行榜36未逐cell读不采用排名/全模型分母。贡献不是15task1340扩题本身，而是outcome截断、目标显式标记与last/shuffled/ordered/video控制，检测静态/定量题无法覆盖的定性时序证据接口。手工逐clip选择仍含足够human线索的截断点、单帧非trivial人工筛选，不证明每项逻辑上必须连续时间或排除所有静态捷径。binary模板/随机选序且部分多类别题配随机distractor，accuracy不是轨迹/latentphysics真值；全1340结果与未来670private leaderboard区分。

Gemini3.1ProPreview同model输入控制text47.0/last51.7/shuffled51.9/ordered52.0/originalvideo53.6，ordered−shuffled .1pp不作为显著稳定效应；video接口/codec/tokenbudget异于16frames，不能归唯一连续性。20basketball另补全outcome，人80/90/100对模型50/65/60只是所选小样本；600错误单主因人工编码不证明可分离因果模块。SC五trial/ManualCoT/10novelviews与flow工具都增加调用/渲染费，完整硬件精度/API指纹/CI/总费ND。Only：本协议有价值的时序诊断，不把有限输入对照上升为所有动态worldmodel能力定位或已验证修复方案；pilotgeometry63.4→80.2/flow78.6→83.9仅任务绑定，未核代码/复现。

### [LegalCiteTrust: Benchmarking Citation Trustworthiness in Chinese Long-Form Legal Research Reports](https://arxiv.org/html/2607.20872v1)

2+1+2=5；标准完成；Books：仅报告。

原B02 N理由过硬，sole具名指出后有限读v1§1/3–6、C可靠性、F.1，即段4–8/20–85/168–191/220–223。72task、585rubrics/1459evidence，E/F/A分别source存在/描述忠实/支持localclaim，非以法律指标本身准入。sameQwen任务/prompt添加law+case使Support .3153→.4857但Trust .7744→.7433；更多工具非可靠性单调提升。相同base加revision、E-only vsEFA，Trust .8134/.8883，Support回落；使用同一指标反馈与评判可能reward对齐，不能据此证独立法律truth或因果外推所有RAG。837item expert协议κ.8199，secondaryexpert解释性分歧；空citationTrust=1必须同时看support，2小时/10RMB仅单次72report评价不含生成/开发。Only：受控citation验证接口/此协议局部反证，不把法律应用收益或EFA乘积当通用truth definition；支持把retrievalcoverage与localclaim证据资格分开，但未新增可无条件替换的运行机制。

### [WhereEdit: Mask-aware Local Latent Editing for One-Step Image Editing](https://arxiv.org/html/2607.20883v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1Method22–89/Experiment90–111。ACT=(1+k)μtar−μsrc−x，加neighbor-time cosine门；原文‘targetattraction’是分解/启发式，不是收敛target分布的传输定理。AutoMask以prompt LCS差token的source/target crossattention max聚合，.5阈值仅留peak连通块、dilate/blur，最后latentcomposite；attention响应不是真实目标segmentation，单peak也不覆盖所有多目标编辑，composite外部保latent不等VAE解码像素严格不变。一步是编辑更新数，不是一个UNet求值（paired source/target、邻时刻/自动mask、proximalrefinement均计）。

SDTurbo/单3090-24GB/512² PIE700/10类别/n1/k2/δ.15。ACTonly CLIPedited24.36但PSNR16.34，AutoMask CLIP22.66/PSNR23.96；ChordPSNR22.64但MSE8.00略优于本8.05，不称全背景指标支配。GTmask PSNR30.21是oracle条件不得给自动版；IoU44.19%仍不等完整定位。k增语义与PSNR反向，.59s对Chord.50/显存7436对7418MiB，只本协议/异base多步不可唯一步数归因；完整精度/重复CI未披露。Only：本局部mask/transportrecipe的可比质量取舍，非像素不变/无损编辑或通用一步传输最优定理；未核代码/复现。

### [TwistedMerge: Certified Higher-Order Diagnostics and Abstention for Model Merging](https://arxiv.org/html/2607.20887v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§1.1、§2.2有限证书条件段58–89、§2.4/3/4段374–439与Ccost510–514。K选择独立cert且centrality/coefficient/closure通过后，||ĉ−c||≤ε条件+distance1-Lipschitz给三态及finitefamily unionbound，不是从普通cycle residual自动得到非零H²。fivegroups×eight rank4单featurelayer adapter三gauge20scramble；naivefactor不不变，full-deltaSVD同样稳定且平均accuracy更高.051725。naturalcycle heldoutR²−.2055、0centralfiniteorder、holonomy gates全失败，不能用controlledbranch1.0推广自然checkpoint。4096dimfactorRSS较低但12格仅10更快，硬件未披露/成本包含align+faces+cert+candidatevalidation。Only：具体有限证书/拒绝框架与负面自然验证，未取得可替代普通merge选择的naturalregime、未采用Brauer类/容量规划优越结论；不全读无关optional projective证明。

### [Engine-Native Editable 3D World Reconstruction with Objects and Lighting](https://arxiv.org/html/2607.20889v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段22–85/H145–154/170–181/I183–196。UE5 scene转显式object/7Dlight、独立SpatialLM0.5B box/lightcheckpoint；DA3预测geometry、SAMcrop/mesh/HDR拼engine物件，stagegeom只yaw/scale位置默认冻、stagelight只既有灯/environment/exposure。static scan+结构前后diff+precondition违规恢复snapshot，V只读诊断。这是受控scene字段协议，不是任意代码/外部effect安全沙箱；配方不保证生成parse真实/未观测结构正确，renderer能打开也不认证物理世界。

2513project/95.1kviews按UEproject分割，主表合val+test2630且sanitize先去invalid不等原输出完整成功率；mAP.1141/Fscore.2762非已解决sceneparse，relation/anchorrecall反落WildDet。575nonemptylight F1.209@.5m、强度log10MAE.431约2.7×，matchedpair几何不掩漏检分母。55物件indoor闭环用GTboxes，外场差parse几乎无益，不能把GT初始化修复当endtoend单图重建保证；SkyLight/近机光源和Unity/Godot尚未验证。双parser训练+UE渲染/DA3/segment/mesh/HDR+24轮G/V及失败回滚全费，完整训练硬件precision/seedCI/请求总费用ND。Only：engine-native schema与有限scene编辑recipe，不把既有白名单/回滚原则按新系统名重写Books，也不从GTdriven示例签通用worldstate修复；未核实现/复现。

### [Is Deep Research Reliable? Misleading Knowledge Induces False Conclusions](https://arxiv.org/html/2607.20891v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3–5段23–93及judge110。100DeepResearchBench、5933人为误导文档，在隔离retrievalpool/local-source注入，不污染真实web；5search-enabledmodels均标Mis不等独立人工truth认证。3backbones×2framework/top10Serper/T0，author单因子固定其余；latepre-synthesis平均FCAR85 vs早34.5%，只支持此注入protocol，不能将框架memory路径解释当单机制因果。authority/style同canonclaim但文体内容仍变；Gemini用localfile不是同搜索注入。judge300report与一human99%一致，单run/不报CI与总tokens/latency；组合defense对Intern62%反高于单防御57/58，refine仍同污染环境。Only：版本性stress集及有限可靠性反例，不估真实web风险率、不采‘早验证/最终复核必安全’或某framework普遍更优，未核部署实现。

### [Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation](https://arxiv.org/html/2607.20908v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§2–3/5段12–74/81–83及A.14–15，table1–3另从完整txt读行1320起，段落解析遇嵌套table只留header不误称全表。静态11features的MLPranker离线pairwise学运行快慢，与compile/test/speed/CV reward相加，Qwen3-32B QLoRA4bit、2A10040GB、16candidate×最多5turn、60epoch/1536生成/1024logprob截窗。CPU sequential/GPU比值是奖励分母，五次runtime正文一处median/一处average未闭，pass@5与一次latency不同。KernelBench250task full93%/6.41×，去struct84%/4.3×仅该训练recipe；结构收益不是超越任意手写GPU算子通用速度。ranker2h16m、两任务RL各3天多、基线budgets/API/任务性checkpoint并非训练成本全等。Only：execution+structreward的配置性验证与生成系统成本，不把静态proxy认证成正确性/硬件最优，未复现或采用其普遍SOTA结论。

Table1还揭示20908的具名倍率错误：正文称对O4mini“9.72X better”实为11.02−1.30的差、对CUDAAgent“3.32X better”实为6.41−3.09；不是比率（后者约2.07）。采用只各自CPU分母表值，不采用这些错误ratio措辞；此具体数值解释深入受影响域，不扩所有源码。

同一v1§3段48的offline ranker训练数据含BabelTower/CUDA-Agent“to some extent”，§3.1另以BabelTower233作eval，却未给跨阶段源家族去重/隔离；潜在训练/eval重叠尚未排除，不宣外部集unseen泛化，也不将缺披露写成已证泄漏。

### [Tencent WorkBuddy Bench A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction](https://arxiv.org/html/2607.20911v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2段15–34、Code oracle44–48、§4段95–125、§5主表/效率128–142及§7。重写publiccommit/CVE为口语ask减少prompt检索捷径，但代码/漏洞分析早已可能训练可见，不能采“污染已消除”。tests仅postepisode装入，Code baseline≤.3/gold1oraclegate验证task可解不是唯一正确patch；4track不同scoring不可跨类总均分。same200k/efforthigh、禁WebSearch/AskUser，模型默认采样与firstpartyHY/其余thirdparty不全等，Opus4.8Code/cc额外do-not-ask说明会影响harness对照。Office无Judge的trial排除而非zero，Webjudge bias未量化；输入tokenscacheinclusive且跨harness不比，输出tokenizer不同。Only：本版任务构造/评价instrument及对照边界，不把扩题榜单当全局Agent可靠性或新长期harness机制；未访问受限Hunyuan会话，这篇独立arXiv原件不能替代其目录Coverage。

### [Source-Prior-Driven Selective Adaptation for Efficient Diffusion Model Finetuning](https://arxiv.org/html/2607.20913v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–4段24–98与cost121–123。source删除坐标敏感性STE学retentionmask、反集作writable，target只更新该support；stage1删除有限原权重引起的低损失并不严格界任意方向/大小targetupdate，Hessian解释需local/小梯度与Taylor条件。SD1.5三域/SD3Pokemon，sameparameterbudget，quick1k/1k与rigorous5k/50k分开；DoRA在Anime和多大预算反胜，randommask12M对照支持该配置选择非 universal。3RTX4090、SD1.5单config20GPUh/SD3约5GPUday包含生成评价；阶段1代价非免费。Only：有条件sourceprior支撑选择的finetuning recipe，未证坐标“可写=无遗忘”长期安全区或足以更替所有低秩适配；不把FID/KIDtradeoff归一化组内分数当跨数据集定律。

### [Three-Pronged Spectral Control for Federated Parameter Efficient Fine Tuning](https://arxiv.org/html/2607.20914v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§III-B–G段53–131、IVsetup134–145、主表/反侧及ablation159–200。sharedfrozenB/A上传sH可代数精确平均，partialhead只在参与该head者平均不等全clientmean；SVT只小r×r、||s||及谱界+独立client限制variancebound；trainables可缩放s，不能将H核范数等同任意sBH A整体控制。waterfill最优只对norm²log(1+h)人为utility/连续解，integerround非taskoptimum。20/50模拟client每轮3×50localstep、3seed、ViT/T5/Llama1B、budget-equivalentrank非各字面rank，LRpermethodtune。λ过大损任务、basisvision/language最优不同；reported<1.1%roundoverhead缺硬件等全配置，具体值不外推WAN/edge。Only：三控制组合的有限FLrecipe，不采隐私保证（upload仍泄露）、真实边缘服务ready或无偏稳定收敛普遍保证；代码/详尽硬件未来释放不称已复现。

### [OPOD: On-Policy Omni Distillation](https://arxiv.org/html/2607.20918v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1方法28–71、setup74–82、table72/83与反侧95–107。onpolicystudentrollout按已知模态给冻结专属teacher，ReLU(logteacher−logstudent)只在概率落后token约束，β按10stepwarmup各模态gap更新；高teacherprob不是token正确性。最终correctanswer门控confidence，reasoninggain对gold条件概率差无该门控；全bundle对照含3teacher额外在线compute。32H20其中16student/余teacher、8samples/b16global64/8192+8192；3/7/30BA3B12bench均值、未报多seed。30B平均70.8>oracle70.3但AIME26仍低ExOPD64.2，7BAVQA79.1<GRPO80.3，不采所有cell或模式无代价优越；inference只单student，trainingteacher免费不成立。Only：本版omni-distillation控制recipe/配置结果，未证teacher支持=真实CoT信号或普遍超越教师定律；ABS v2/v3无具名纠错说明，不默认全版本。

### [Ms. Forcing: Efficient Streaming Video Generation with Multi-Scale Patchification and Attention](https://arxiv.org/html/2607.20940v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段18–67/限制70–71。rollingjointwindow的position固定对应noiselevel，高噪端粗patch、每tier独立patch/depatch/residual/LoRA共享DiT，MSSA按querytier采样非sinkKV，H-DMD同source噪声位跨window拼teacherfake目标。并非free零样本改patch（probe只是pooltoken代理），也不是把粗层KV当完整细粒度cache。五step(p,p,2p,2p,2p)保.55token与额外12.9%attention算量是局部理论计数，非全请求耗时下降同幅。

Wan2.1T2V1.3B/832×480/16FPS，16k已有ODEinit+6k warm800step再DMD1400/batch64，单H200测22.84对RF16.35FPS。短946prompt×5seed，累计消融MSP total83.89→加MSSA83.36反降；H-DMD长期drift2.227→3.041变差，full1.700还伴dynamic51.80→41.85下降，不能把较稳定等同不损运动质量或三模块各都支配。60sec前128MovieGen/30段imagingstd不是语义正确或跨镜头state保证。KV每rolling更新显著延迟，完整训练硬件精度/GPUh/并发TTFT/独立seedCI未披露；新增tier训练、全windowbackprop、teacherfake、KV更新全费。Only：该固定tier/视频协议的计算与漂移取舍，不授所有噪声层粗化必保质量或通用无损streaming接口；未核代码/复现。

### [Best-of-Evidence: Best-of-N Selection under Partial Verification](https://arxiv.org/html/2607.20950v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–5段18–103、A.4段189–208与限制115。准入为通用固定pool下signedfactor共享/证据预算的机制与条件界，不因医学VQA应用本身纳入。K=2^M完整binarycode、uniformstate、exactfactorquery可logK对candidatequery(q+1)/K是见证非任意真实pool定律；实际ledgerpluginκ不是likelihood/posterior、entropyshape也不是互信息容量。K16/T1.1、固定onegenerationseed，cost1/4/8人为成本非tokens/wallclock；同ledger估κ/评政策、judge与opengradertier相同，menus不匹配。4域gain仅.26–.58pp、仅一个BoE-randomCI离0且random低于raw，matchedmenu差缩，不能归纯allocation或临床收益。Only：通用selection formulation与有限协议诊断，未建立可直接采用的calibratedEVSI/router优势，未读或采用无关临床知识，不扩science路线。

### [Fast and Efficient Approximate Nearest Neighbor Search for High-Dimensional LLM Embeddings](https://arxiv.org/html/2607.20957v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§1/3–5段5–11/14–50必要已读。Task1 BGE-M3归一1024维6.4M构k15图，EVP三值量化建DEG→候选50/FP16rerank恢复recall；小200k数据pureEVP.68、穷扫.71/asym.78皆未.8阈值，不能把快速建图=达到召回。大集作者297s达到.8，含52%build/5%quant/34%explore+rerank/其余disk，非只search速度。

Task2 256k未归一Llama3.2embedding128维/k30、只search预算；lifting(v,sqrt(M²−||v||²)),q追加0保内积序，raw根号已核不按提取漏根误报。该成熟ALSH变换与FLAS1D预排序/插入一起优化，baseline100ms→80/spherelift33/combined29为所有query总耗时非单querySLO；未给匹配各point完整recall/重复CI，不宣3.45×所有quality点。EPYC挑战标准而作者Xeon8581C VM/8vCPU24GB/AVX2，不能混同两CPU实测；FP16距离、FP32构图、quant/rerank额外驻留/预排建图成本保留。Only：本两challengeworkload选精度/布局的具体取舍，不从已有lifting/CPUlocality机制生成通用ANN胜者或在线更新保证；无源码运行/复现/图上未读点采用。

### [Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents](https://arxiv.org/html/2607.20972v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–5段16–77及Threats81–85。tupletrigger/scope/decay由hook/proxy确定交付，provenance警告与per-session ledger重置；语义trigger仍依相似度，不把harnessdeterministic等同内容可信。单Camel task/Sonnet5/12gradedrun/4seednote、42regression皆过，H2vsV1不足统计，index掉第4note且proxy计数多1无法恢复。pilot30%省费主要5/6空store测toolplatform，不是memorycausality。Haiku4.5单decayarm、M138compactions每次10fact由hook交付，但M6k/N8k读窗混杂、M多21%turn/36%cost且auditrecall.70<.93，taskstate仍confabulate；自动capture未测。Only：特定deliveryimplementation与authorlocal实验，不能把“memory必须controlplane”当普遍已证设计或注入等信任，未独立运行/复现该工具。

20952已读v1核心/直接反侧，但当前notice给Zenodo早正文和v2 false-mate纠正，正定点恢复；不与上述7项一起预签。

### [GuardianAgentBench: Where Agents Fail and How to Guard Them](https://arxiv.org/html/2607.20982v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3–5段16–62。580scenario/81tool/1177DAGlevelturn，398happy/182adversarial；单一路径筛选排除了多合法计划，Sonnet4.5生成/验证/judge多角色同源，human60case56一致非完整truth。复杂度tools/turns曲线来自不同任务非随机同task干预。三framework同adapter不隔内部默认模式；guard虽称rule-based，实际3个guard均Sonnet4.5并发调用+最多2retry，不是纯deterministic schema执行。151原失败恢复30、429原通过误block2，只本组条件率，不授全部署safety；prompt弱模型较有利、strong不保证，3guard额外tokens/latency未披露。Only：具体模拟接口/guardbundle对照，不把一个benchmark均值或model-asguard当执行授权/强安全，也不以领域标签决定跨产品采用。

### [Distribution-Alignment Bridge for Uncertainty-Aware Text-to-Video Retrieval](https://arxiv.org/html/2607.20984v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–4段19–110必要。CLIPtext对每candidatevideo framepool产生queryconditioned视频量，Gaussianmean/logvar并非校准不确定性真值；deterministicbridge同时读text/video状态做32次drift，方向KL成本配双向contrastive不等symmetricKL。§3.3缩减.8仅假定drift≈真实residual，不从cliplogvar与zerohead推出全局收敛；不能把无采样当无对/候选重计算的ANN预索引路径。版本具体inference实现未核，不指控用GT检索，也不代签真实pairwise执行成本。

MSRVTT9k/1kA、MSVD1200/100/670、VATEX标准split，CLIPB32/B16/12frames224²/单A6000/seed24/10epoch；5epoch消融baselineR1 46.9、Prob44.3/Bridge43.2分别下降，combined52.6才增，不能称各模块单增益。T′32→64 R1 52.6→51.9且reportedlatency51.8→68.9s（整批检索口径未闭，不当单请求SLO）；主表56.2属10epoch不可拼5epoch。KLmargin风险覆盖25%R1 85.6不是variance本身校准或全量准确；semanticpositive按GTvideo embedding相似代label，不证明真实one-to-many完整召回。完整precision/多seedCI/索引驻留和端到端online时延ND，pair pooling/32步bridge+双encoder全费。Only：该检索recipe与confidence排序诊断，不把learnedvariance/近似contractive解读为通用语义不确定性或稳定ANN保证；未核代码/复现。

### [HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving](https://arxiv.org/html/2607.20988v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–4段16–86。textguidedVideoVAEPlus压未来视频，Emu3同时ARpixel/action并query预测latent，actionexpert消费预测latent联合训，FASTaction与selection/flow分支不同；不是让train未来GT直接提供online。NuPlanVAE100kstep/4PPU、OpenScenes120h32PPU/b4/4kstep、NAVSIM10万frame/b96/4k；单camera但仍historicalwaypoints/commands、非sensorfree。NAVSIM proxyPDMS/EPDMS不授真实道路闭环安全，v1总90.59略优但TTC95.1低于DriveVLA95.3且crash/comfort非全胜；同recipelatent/条件消融差.24/.30pp无多seedCI。655noise非均匀case局部86.87不等所有天气鲁棒，三阶段训练/online完整latency未披露。Only：混合pixel/latent规划recipe与作者sim验证，未提供普遍更优worldstate或可直接部署的safety合同，不用驾驶应用涨分替代机制归因。

### [Where Animacy Lives in Large Language Models: Tracing the Circuits of the Animacy Concept](https://arxiv.org/html/2607.20995v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6/Limitations段17–76。GPT5.4生成/手查frames+Llama70B>0.9筛，shared9532pair；四model只有45–50%满足双sign，再从successful/margin>.5选500discovery，非全人口100%机制解释。EAPIG约排边+activationpatch，85%faithfulnessbudget与top20必要性/size-matchedablation支持taskrelativecausal，不授唯一概念位置；仅personnounvsinanimate非全生物animacy。prefix与target同时换时fullmodel可解而oldcircuitaccuracy坍（GPT2.05/Llama.17），单换也Qwen反退；新namedcircuit更好但IoU不等共享本体。Only：特定对比/读出/介入的概念case及transfer反证，不将MLP0/PCA或attention相似写成通用语义owner或完整因果路径；GPU/端到端分析费用未披露，不采用性能主张。

### [Workflow-Localized Mechanism Learning: Attribution-Guided Repair and Knowledge Reuse for Structured Agent Skills](https://arxiv.org/html/2607.20999v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–7段23–94。LLM诊断+deterministicregistry限定node/mechanism/address，singleL3 vsmultiL2是此schema约定，非普遍机制数定理；外部skillprovenance/scope与优化器memory不随artifact部署，samebatchgate非独立long-horizonregression。两backbone、40优化例×5round、3seed及100eval，WikiQA转workbook只同执行格式迁移；不同optimizer保native策略非同compute。oneopt991request/23.14Minput/90.42%cache；compiler50task从WMLdevelopment可编译轨迹选，40/50vsdirect46/50省费有accuracy代价，不能宣一般域无损84.9%。Only：本版局部修补/compiledconsumer recipe及窄对照，不将typedpatch保证语义正确或强制全Agent六node本体；未核实现/安全部署。

### [Naju: A Native Discrete State-Space Model with Independent Retention and Writing for Long-Sequence Memory](https://arxiv.org/html/2607.21000v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3段57–117、§4.3段221–245、§5.2–5段264–297与WikiText352–378。native离散f/i独立、hBouterwrite/Cread保affinescan；LSTM已有retain/write，新增是该selectiveSSM实现而非发明独立门。单步finitef<1不保证time-varyingBIBO，需uniformforgetlogit上界及write/read有界；pointwise稳定不授训练/全模型保证。5090/BF16、五seeddiagnostic/3seedWikiText1.2Bmatchedtokens但不同params，Naju18.8M vsTransformer17.6/Mamba15.9；d1024时Transformer17.50优于Naju17.82，主diagnosticTransformergeneralization差不授Transformer普遍无记忆。b8d256forward32k Naju173.3ms比Mamba78.9/Mamba252.9更慢且memory更高；compiled训练4096接近Mamba不等online请求SLO。Only：retain-writeSSM配置、条件界与局部tradeoff，不宣新记忆定律或全面替代Attention/优化Mamba；未验证CUDA实现。

### [Weight-norm Criticality: A Mechanism for Loss Spikes Induced by the Normalization and Weight Decay](https://arxiv.org/html/2607.21005v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3/5–7段17–30/35–89、A.1.1/A.2–3。精确twicedifferentiable正scaleinvariance使Huu随α^-2变，norm阈由λmax下界导出，只是GD局部线性稳定的必要界，不是满足norm下界就充分稳定；spike还看gradientdirection/二阶近似，不可把λmax>2/η自动判实际loss必升。BN小FNN控制、ResNetresidual仅近似；LLM187M/100B1epoch/AdamWpeak1e−3/WD0,.5,1，禁MLPdecay减spike是特定recipe，HessianGD公式不直接certifyAdamW。unstable区间合并<30/丢<200postprocessing，未有pre-registered预测precision/反例人口；硬件/多seed未披露。Only：本版机制假说和受限优化诊断，不取代LR/data/Adam状态多因排查或推荐LLM一律无MLPdecay；不把vendor版本/理论术语充当充分收敛保证。

### [EmoAgent-R1: Towards Multimodal Emotion Understanding with Reinforcement Learning-based Dynamic Agent Specialization](https://arxiv.org/html/2607.21013v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–5段24–91。准入P-GRPO按terminalreward构造p_final，再以固定(t/L)^β假设success单调上升算PMI-inspired权重、失败常数衰减；不是独立识别每token的真实贡献，也不因PPOclip就给收敛/稳定保证。统一7BVLM先routerrole后specialist、answer-conditionedteacher/Qwen72B+GPT4overifier和hindsightselectedrouting，额外标注/8trajectory与所有role试跑成本。124kCoT+45kRL/1epoch、H2096GB、b8/1/LR1e−5，无多seed；PGRPO对GRPO局部4task增，部分generalvideo指标不如VideoR1，IEMO66.96低AffectR1 67.42。Only：本版token调制/role训练recipe的窄验证，不把emotion应用涨分当通用creditassignment因果证据或‘规模不如策略’普遍选择；未拿模态指标证明faithfulCoT。

### [TableVerse: A Large-scale Tabletop Dataset with Real-world Grounded Layouts for Generalizable Manipulation](https://arxiv.org/html/2607.21017v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–4段18–84必要已读。Seed1.8/SAM2/SAM3D/DA3分别检测mask/补全资产/单图depth，gravityalign+ICP后LCCR按topview≥50%group、根中心径向外移、组内小footprint上移再MuJoCostabilize；这是估计资产的几何修整，不是恢复真实metricmass/contact的认证，Gemini2.5Pro质量/质量kg/hinge预测更非deterministicoracle。100K场景/近1M实例/35K类是作者生成规模，实际评价100internetimage未报告端到端policy泛化成功率，不能把100K规模授实际manipulation能力。

sharedinstance masks但baseline只给outercontainer/不含nested，完整pipeline差异非LCCR唯一归因；maincollision0%对72–90%，同Direct79→LCCR0/加sim0只有限meshinterpenetration，不证摩擦/材料/全动力学正确或真layout不变。径向保持root角不保持所有pairwise距离/包含语义；静态contact检查也不替代全动作轨迹collision/safety。GPTscore同家族judged先filter存在选择偏置，不是独立GTshape。完整hardware/precision/latency/GPUh/多seedCI为ND，SAM3D逐物体费与作者遮挡错资产限制保留。Only：有限real2sim预修整避免深穿插爆炸的recipe可报告，未把推断资产/LLM物性升级真实worldstate或认证数字孪生，未形成可直接替代物理验收的新增Books规则；未核实现/复现。

### [ProCap: Prominence-guided Object Rectification for Faithful and Comprehensive Video Captioning](https://arxiv.org/html/2607.21022v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§III段34–85/94–96、IV97–136/V137–152必要。YOLO8+frozenmPLUG/ReCap既有rectify上新增Π=A(P+D−PD)优先对象、lexicalmissingcheck迭代prompt。D原式平均同时帧centroid间距并没有时间差分/速度；静止且相距远也可高D，不能称已测motioncausality，Π只是启发式不授humanattention概率。detect漏项/错label会传递，词名补齐不等relation/action真实，union-inspired也不假定事件独立真概率。

MSRVTT6513/497/2990/MSVD1200/100/670；4nodes×2P10016GB，pipeline免新训不免已有mPLUG训练/YOLO/LLM每轮。自动TemporalInconsistency Eq5明确是遗漏significantobject（与Eq4覆盖近互补），不是hallucinatedobject精确率；不能把其−42.88%当幻觉减少。110人/100预筛clip/盲variant随机序、先每video均再跨video；human long的completeness/不一致都比final更好，迭代并不稳定更优/更保真。表3相对mPLUG多数近持平或反退，定性三例不授普遍更可靠。精确refinerLLM/完整precision/每clip调用总时延/多运行CI ND；全frame+detector+迭代及人工校验费保留。Only：新增对象ranking/遗漏反馈配方在该评价的限定结果与定义纠正，不把单一遗漏metric当可靠性提升的长期规则，未核代码/复现。

20940/20984/21022日期：精确DATE raw arxiv.content/findable registeredJul24 01:51:51Z/01:52:50Z/01:53:40Z，对应唯一v1Jul23 05:35:31Z/07:07:28Z/08:06:55Z，适用联合规则Jul24BJT。当前ABS ECCV2026/SubmittedIEEE只是接受/投稿标签，不是具名早完整body或实际出版事件；无撤回/纠错notice，不扩查全渠道。

### [GroupVideo: Multi-Identity Customized Text-to-Video Generation](https://arxiv.org/html/2607.21027v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§III23–53/IV57–84（37–40/65–73截断处恢复），保独立faceVAEchannel条件+recognition/CLIP经QFormer到textperceiver、learnedIDmask限制crossattn；第一阶段全主干训/faceboxloss，第二阶段只localizer+maskloss，不是全程冻结或无需mask监督。Softmax局部权重不是真实身份可追责/不混ID证明。20k原HD多人物经清晰face/flow/aesthetic筛，实际49frame480×720，先400kinternalpretrain再16万/8万step，data/recipe与其他方法不完全等量。

8H20/80GB，500testcase由50face/40prompt，2-ID FaceSim .636低于Ingredients.644/ConsisID.634近似，1-ID .648<.653；不可把更高FID/CLIP等同完整identity保证。消融localizer提升FaceSim但FID131.06→136.94变差；maskregularizer CLIP32.66→31.95反退，结果population/表值不拼单一指标。74validuserresponse/每人100clip不是74独立模型seed，未报完整精度/CI或总训练GPUh；550s/12.5GB对ConsisID531s/9.7GB，不授免费多ID/普遍低费。全部pretrain/两stage/faceencoder/检测mask与合成费计入。Only：该监督路由配方/ID–motion取舍，不将软mask与有限人脸协议当通用身份绑定/真实安全保证；未核代码/复现。

### [Faster IndexTTS-2: Accelerating and Streaming Autoregressive Zero-Shot Text-to-Speech Synthesis on GPUs](https://arxiv.org/html/2607.21042v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§II–III段14–37。TRTLLM virtualprompt插34conditioningembeddings、text/codec vocaboffset与分段position、逐step额外hidden输出；其余ONNXTRT，chunkcodec重叠Hanncrossfade。1.51B/A10080GB/EPYC7J13/TRT10.11/TRTLLM.21/PyTorch2.7.1/CUDA13，SeedTTSEn1088/Zh2020；FP16 vsPyTorchFP32约3.6×含精度/runtimebundle，不是孤立TRT因果、WER/UTMOS轻退不是无损。stream1s首音≈.4s但总RTF/自然度更差，b16stream吞吐反低于b8、TTFA4.7s；W4A16额外省时小且质量退。Only：特定混合模型engineadapter/streaming配置的author实现结果，不把厂商‘production suitable’当本次运行验证或服务尾SLO，未核代码/编译/音频人评。

### [GuidedAttention: Interpretable and Correctable Visual Attention for OOD-Robust Robot Manipulation via Imitation Learning](https://arxiv.org/html/2607.21049v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§III段25–61/IV64–98及105–127/V137–142必要已读。DETRstylekeypointfeature→diffusionpolicy，线性A映2D坐标、人纠正经A+最小范数映回、featurealignment+训练随机prediction/override路径；A+不是df>2的一一逆，必须保trainalignment与consumer对两路径的适配，不把attention可视化自动当完整因果解释。首帧humanclick+CoTracker后传递，纠正组不是全自主同信息基线。

3simtask各30demo、3seed×10rollout/condition，defaultAppOOD45.6低于DP54.4、pos+app34.4 vsDP28.9；纠正67.8带人输入/track额外费。无routing时纠正ID25.5远低84.4，支持override分布适配而非插坐标必可靠。realUR5e双D435/RGB、3task各32demo/3seed10rollout，appearance只towel；不扩所有OOD/3D遮挡，2Dpoint/长期track失败限制保留。完整训练hardware/precision/GPUh/政策latency/人标注与纠正工时未披露，不把少click宣免费/实时安全。Only：采用本keypointconsumer的可纠正接口和受控反退，不把小点集或A+认证为所有动作的解释/安全纠偏通道；只报告特定标注与控制耦合，未核实现/复现。

### [QuantiBias: Benchmarking Quantization-Induced Bias in LLMs](https://arxiv.org/html/2607.21063v1)

2+1+2=5；深入完成；Books：仅报告。

实际v1§3–6/7边界/Limitations段13–59与A63–72。artifact真实bpw混precision、backend固定而非只凭Qlabel；Qwen3.6ladder+Bonsai端到端另backbone不单一PTQ因果。T.7/p.95、320item八语言、leanQwen8BvsindependentSonnet5/Gemini，indjudgeQ4/IQ2/onebit .238/.267/.266近flat，lean .042/.053/.078上升，不采‘压缩必增bias’中心dose。5family slopeCI均跨noise、reasoningGemma不复Qwenhalving；severity48有10为0、无4级，不等总体harm斜率。短refusal/MCQ平但openbias高支持分测盲区，非证明quantization导致全部bias；parallel翻译/旧diagonal描述未统一只保两设计区别。Only：此benchmark配置与judge敏感性反证，不采作者margin理论为已证quantization安全规律或任何bpw通过认证，未测硬件性能/端到端safe部署。

### [PrefReward: Learning User Preference Matrix for Personalized Text Generation](https://arxiv.org/html/2607.21067v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–3/5段12–64。teacher-forcednexttokenlogits抽41stylelabeltoken取均形成profilematrix，再BoN10按与usermean的KL选；这些token概率不天然识别风格本体，子集是否renormalize细节未闭，不补唯一概率recipe。LongLaMPreview/K2，方法段BM25selection而setup随机profile口径不同，保采样边界。Llama2-7Bzero/Gemma2Baligned、A100/T.8/p.95；ROUGE/METEOR不是独立用户style满意度，zero差.0022R1小且无seed/CI，BoN与singlebaseline算力不等，10生成/再读logit全费。Only：显式label读出/版本性rerankrecipe，不把nexttokenstyleword平均宣为长期用户偏好真值或语义可解释保证；currentv2仅称typos/新增图析，未有具名关键机制纠错不默认全版本。

### [From Evaluation to Optimisation: Hierarchy-Aware Training Signals for CWE Prediction in Python](https://arxiv.org/html/2607.21069v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1HTML404后采用`PDF_2607.21069_20261114.pdf/.txt`完整相关pp3–11，不转current版。expectedtaxonomypenalty的softmax梯度p(k)(P(k)−EP)在正确类概率趋0变小，CE的p−1不如此；不能把条件sampledloggradient的1/p解释为RL期望无低概率探索瓶颈，GRPO仍需group出现较优动作/非零rewardstd。QwenCoder7B/A10040GB/LoRA，SecurityEval121/69class，SFT85/36/teacherlabelwithholding，RL再121或499/584、SVEN342/4class且CWE89占54%仅train2例，delivery/数据/输出support均变化非单loss公平因果。pp10–11 §7/9明确没有binary-reward GRPO baseline，故hierarchy/graded reward的边际贡献未隔离。bestgreedy543.1vsbaseline753.2与matchedsampled561.3±26.1/6 decoding重复分开，只有单trainingrun；超参用SVEN选择有optimism、6配置同方向也不当6独立seed；SFTref/unfilteredRL反退。Only：同taxonomy penalty不同delivery的局部诊断，不授RL普遍优于CE或漏洞分类器可部署，概率fixedclasssupport不能靠hierarchy创造缺失类别。

### [Show, Don’t Tell: Evaluating Spatial Cognition in Generative Pixels Rather Than LLM Text](https://arxiv.org/html/2607.21072v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§2段19–33/§3 34–48/§4 53–78/限制85、depthroute137–142、runtime180–188/uncertainty206必要；未冒全排行榜/207全部cell。冻结task级prompt/parser/invalidrules/metricmap，把visualresponse转原answerspace，Fallback只读generatedresponse/固定合同与choices不再读原题重解，depth另用已给A/B坐标5×5灰度读数，不把旧mixedsource-VLM路线回填。invalid/unavailable保分母记0，bootstrap对cachedoutputs只测sample-selection不测generation/provider漂移。

470样本14task宏平均不等470题简单micro；31是20text/11visual接口system而非31独立模型。SenseNova同model两接口只支持有限互补，GPT5.4/GPTImage2跨模型不识别纯modality因果，visualrescue37%是text失败人口非全体提升。替换universalparser会改rank/约5–6point，即使validparse高也有语义层混杂；88.03%错误为validwrong是观察阶段不是latent推理机制归因。六外bench各50pilot非fullleaderboard；builder用GPT5.4+GPTImage2可能偏同model可执行表示。单RTXPRO6000/localbatch1/部分BF16/API一图无correctnessretry，完整token/图像/parse+builder校验费/服务版本和多runCI未齐，不能按same metric签same cost。Only：任务与parser合同的具体可比诊断/失败归属，保跨接口控制范围；不以此统计排名或builder可用性改写通用空间智能/执行安全标准，未核实现/复现。

### [Spectral Transformation for Layer-wise Global Rank Discovery in Federated LoRA for Vision Transformers](https://arxiv.org/html/2607.21074v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–4段32–102。stackedLoRAB/A各HouseholderQR，小C=RBRAt的SVD保非零谱，implicitQ乘降重建；truncatedglobal+Azero?实际B补0/A补Gaussian保证初forward不变且B可学，不把双0无梯度混同。ScreeNOT来自spikedmatrix/asymptoticnoise假设，不因client异构就证明其relatedbulk是纯无用noise或每层rank真值，MSE最优不等taskquality最优。ViTB/L/DN前100类/NICO100client每轮10/75round×1epoch/b128/SGD.01；无hardware/seeddispersion，Gaussian非所有init最佳、pretrainedSVD91.08>90.86，和FLoRIST不同initialization也变非纯threshold因果。7×是QR领先flop项不是端到端walltime。Only：此FL谱压缩/初始化recipe，不直接改真实分布式runtime或用finite/smallrank调用发布无噪声/最优召回；未核官方代码。

### [VibeVoice-ASR-BitNet Technical Report](https://arxiv.org/html/2607.21075v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§2–3段9–71。VAE早stage激活IO占主所以全链INT8+fusion，LM7B→1.5B后ternary2bitpack/INT8activation，embed/headQ6；两阶段progressiveQAT/先GELU→ReLU等多变量，非原checkpoint无损PTQ。EPYC7V13/24core无SMT216GBDDR4/AVX2，5–40s音频3threadsRTF<1、20s1T约1.98；Whisper.cpp对照20s另一输入rate16vs24k/不同model与质量，不纯quantization倍率。4.62→1.58GB是已换1.5B的压缩，非原7B占用；AISHELL427.45vs7B19.83，非所有1–4ppWER，中文/读音benchmark并非全胜。Only：stage异构数制/CPUkernelrecipe与作者一机实测，不泛端侧/ARM已验或任意ASR均无需GPU；traincorpus/预算未完整披露，不认证普遍质量同等。

### [C-PTQ : Fisher-weighted Channel-wise Sensitivity for Post-training Quantization of MLLMs](https://arxiv.org/html/2607.21076v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3段18–60/§4 62–89/A99/114–119必要（巨表不称全部附件）。按SFT输出gradient平方均值估每channel empiricalFisher，再用均值归一权重f_j·Δy²做40step scalingsearch。raw Eq11明确sqrt(f)乘residual后平方，与Eq14一致，不按纯文本漏sqrt误指f²。模型参数收敛不自动使校准数据的outputgradient零、empiricalFisher≠一般Hessian、diagonal遗漏channel相关；近似和忽略firstorder是待该population控制的工程选择，不授严格taskloss/量化最优保证。

128COCO同subset/seed42、Qwen2.5VL7/32B/InternVL/LLaVA，≤8B单A100/大4A100，LLMdecoder量化不含视觉全栈。Q7 W3A16平均77.1对AWQ76.6/MBQ77.0小差且VizWiz64.6<65/66.2；W4A6有更大平均差仍非全task胜。Dense/diag及+firstorder四task消融相近只该校准/工作点，不能当理论近似已证明；64/128a/b/256有限稳定也不泛化任意数据。43s+10m42s是估计/量化校准费非servinglatency；未给真实低bitkernel端到端SLO/能耗/多seedCI，calibrationbackward、40grid、打包和运行质量回归全费。Only：本加权scale配方的精度/校准成本，未把经典Fisher/Taylor或PTQ名称升级成新全栈加速/严格loss边界，未核代码/硬件复现。

### [Geo3R: Mitigating Spatial Reasoning Hallucination in Multimodal Large Language Models](https://arxiv.org/html/2607.21085v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§4段30–76、§5段80–112、限制113–115、D2/E171–184必要已读。单图先ground相关对象，再DepthPro/GeoCalib/SAM/OrientAnythingV2生成camera→gravity-world→objectlocal坐标，10–90%extent/关系按Object、World、ObjectLocal card交给第二次VLM；这是真实估计工具链而非GT三维scene。GeoCalib假定主点imagecenter/单焦距，orientation/单目深度误差会传递，不能让‘explicit’升级为认证几何。17,493样本/18MC任务简单任务均值，Qwen3VL8B55.07→65.97、Gemini3Flash65.34→72.40，非模型规模/训练方法隔离实验，不采‘比scale更有效’普遍结论。

3DSR同Qwen消融full68.1→去World62.1/去Local65.0，但去World后Viewpoint59.4高于full54.4；相互干扰不是各card全任务总有益。完整表77/93必要已核，QwenDepth95.0→90.83等退步保留。人工100image/196instance，orientation端到端71.5%、GeoCalib无GT未验证；工具success100%只表示产生输出，不证明准确/罕见错误。synthetic depthswap58.8虽高于57.1，不能宣一般自纠正或真实噪声安全。

Qwen两VLM调用版8.15±1.90s/样本，对APC7.93±6.28；GD单VLM版5.76±1.39s但3DSR68.1→65.3，LLaVA版5.46对AdaptVis3.51，额外深度/分割/定向模块都计成本。完整hardware/precision/并发SLO/API版本/重复seedCI未披露（Not Disclosed），不是净低成本保证。Only：本单图MC、特定估计器/提示接口下，coordinate-frame card给出可检验的准确率-额外估计费取舍；未隔离成可替代groundtruth的通用空间证据/可靠性规则，不将成熟坐标变换本身当新增Books机制。未核代码或复现。精确DOI raw arxiv.content/findable registered Jul24 01:55:05Z，与唯一v1 Jul23 09:15:08Z及适用公告规则联合限定Jul24BJT；当前ABS acceptedACMMM说明不是已知更早body日期，无具名撤回/纠错，不回填camera-ready。

### [HalluScope: Fine-grained Hallucination Diagnosis for Multimodal Large Language Models](https://arxiv.org/html/2607.21105v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3–5段23–107及C/D151–170必要已读。Qwen3VL4B/8B输出按参考简答分correct/incorrect，Gemini3Pro分别注入/标注12类span，规则+LLM质量/合理性过滤后约30K；不是全部自然错误/人工真值。LoRASFT1epoch→全参GRPO250step，XML格式gate×检测IoU/Hungarian与span数Gaussian惩罚+类型奖励；收益是完整数据/训练recipe，不把所有边际归单reward。m=0的奖励处理此采用域未闭，不授任意无幻觉输入的总定义。

MHALO2000样本共享四源但作者明确sample无交叉；733分类集同生成pipeline，不凭超过Gemini就证明摆脱标签习惯。外部HalLoc3079三类映射E2E71.0对base35.2是相应人口的诊断结果，不是原12类全外部真值。去cls检测F1IoU57.57→55.30，但RLHF-V43.66<44.25；λ0.7检测59.10还高于所选0.3的57.57，非所有目标共同最优。类型/检测相辅相成不证明任一在所有task必要。

诊断反馈四轮733题Qwen68.76→81.17、selfrefine76.81，但同源classifier/同base与额外诊断调用保留；独立AMBER1004图Qwen本法CHAIR7.4仅比base7.5少0.1且Cover73.4<73.7，LLaVACHAIR7.5→4.2较明显，不能一概‘可靠纠正’。freeform正确性仍Geminijudge，MC为选项匹配。四server共8块H20Z/B20Z，SFT冻结vision/LoRA8后RL解冻全参/FSDPCPUoffload+vLLM；完整精度/GPUh/标注与诊断API费、多训练seedCI/部署latency未披露，四轮绝非免费。Only：采用特定标签生成与反馈接口下的局部对照，尚不以模型生成的span/type/explanation作为独立事实验收或通用纠错保证，也不凭更多诊断字段重复写长期证据治理原则。未核实现/复现/全附件。精确DOI raw arxiv.content/findable registered Jul24 01:55:32Z、唯一v1 Jul23 09:35:32Z与适用规则限定Jul24BJT；当前v2Aug5只版本标签，未以其摘要/数据回填，轻notice无具名撤回/早正文事件。

### [AttriMem: Attribution-Guided Process Feedback for Agent Memory Learning](https://arxiv.org/html/2607.21106v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§4–6段47–88、B段111–119。固定retriever/reader，ContextCite32随机mask线性代理、固定answer，token attribution平均回action；8→16→32 mask课程不等action因果真值/faithfulness，也不是免额外算力。Qwen3-4B同SFTinit、3000+400step/G8/max6000，4H80080GB、SFT30h/RL5天；LongMemEval训/LoCoMo与PerLTQA转，82.48/83.25/84.49对MemBuilder80.01/81.75/83.74，Sonnet4.5reader换GPT4.1或Qwen会退，未披露多训练seedCI。token总量摊销不是walltime。Only：文本memory动作的特定reward/reader条件效用recipe；没有把代理归因变成长期memory真值或证明任意memory结构都应同法优化，未核可执行实现。

### [TOUR: A Trajectory-Level Unlearning Benchmark for Offline Reinforcement Learning](https://arxiv.org/html/2607.21111v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3段23–47、§4–5段51–71、F.2段167–168与硬件79–81。DT/LSTM/MLP训练100kstep、K20，Gaussianhead方差固定；10%trajectory删除、按return/length/initialstate配非成员减少但不消除分布混杂。主指标|AUC−.5|不把攻击方向反转误作遗忘；retain效用、reference-retrainedNLL差攻击、TOST .1 margin/另几类攻击只定义本威胁模型，不等无残留/DP。GA500+refit10k可策略坍，Hopperattention AUC.499但效用11.8不能宣删除成功；TrajDeleter在主攻击近随机而reference攻击仍有残留。三seed95%CI单位是seed，不是把trajectory当独立训练；4070TiSUPER16GB/7950X96GB、每run15–25min，AntMaze效用定义不与其余直接合并。Only：本版benchmark的隐私–效用诊断与具体反证，不背书任何通用可认证unlearning算法或把重训reference当绝对零影响。

### [One More Turn, Less Regret: A Regret-Based Multi-Turn Benchmark for LLMs’ Clarification Policies](https://arxiv.org/html/2607.21143v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1 CIG段33–42、43–81、95–126。6664问题含openQA6287，hiddenintent均匀、语义action+freeNLparser、GPT5Nano模拟用户，主设coop/5questionturn/3rollout；U−C−P成本只assistanttokens不含benchmark用户/解析，planner regret相对同CIG cost/horizon非真实语言全局最优。准备源文档不等模型已见文档；unsupported问题解析错误也可能影响奖励，无独立human-valid/多训练seedCI。问题/persona模糊与cost设定改变clarify-vsanswer优势，不把解释prompt提高一组分数当无条件先澄清原则。Only：此抽象交互环境/测量协议的具体评价增量，不证明通用用户模拟器或生产clarificationpolicy最优，未采用领域产品建议。

### [V-DEAL: Diagnosing Video Safety De-Calibration as an Understanding–Refusal Coupling Failure](https://arxiv.org/html/2607.21151v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1段25–63、144–147、162–179、218–219。5020video/六7–9B/四query-video harm条件，VH-benignquery均ASR48.33高于harmquery35.84但MiniCPM-V例外；独立prompt理解.81–.96、300video意图部分/全对89.94不是同trial因果。外部Refusal−Other方向、pilot先定top4层末texttoken、1250/condition与200random P95对照只支持activation关联/冻结transfer，未证安全circuit因果或steering效果。固定0/8shot在2510VH-BQ可降ASR却refusal近99%、无独立benignutility；Qwen2.5八例.32反高于零例.28。SEA类方法不是同训练预算公平归因；GPU/latency未披露。Only：本版本模型/fixture中的理解–拒绝失配诊断，不将prompt低ASR授安全认证或牺牲utility的全拒绝当通用修复，也不把相关direction授因果知识。

### [CRAG-MM-Diagnostics : Enabling Stage-Wise Analysis of Knowledge-Intensive VQA](https://arxiv.org/html/2607.21155v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1段23–39、40–105与200失败手审189–202。1149/1900筛知识样本，人工GTbox/entity/disambiguation支持stagewise oracle，不是可部署的GT输入；coordinate IoU>.5测显式box，GPT差不等无隐式定位。stage2生成exactmatch+GPT4omini等价、retriever recall@10用partialstring，不能直接合并rank；crop助专用retriever却多数VLM略退，语境有反侧。GroundingDINOcrop→imageID→textretrieve→VLM的stage3 oracle把knowledge/reasoning仍混在一起，GTcrop GPT5与pred皆62.2、Qwen36.1vs34.7，不宣GTbox必提升；textGTentity较好不等任意系统先identify最优。三次judge重复不是三generation/trainseed；99.1%一致率引用前作非本数据新审，200失败中GPT约41%难归因、仍有judge错。Only：本版annotation与stage控制揭示的评价盲区，不将oracle上界直接转通用RAG架构或全部残差归retrieval；硬件/运行费Not Disclosed。

### [Agree on the Model, Verify the Inference: GKR Protocols for HND-Based Transformer Inference](https://arxiv.org/html/2607.21162v1)

2+2+2=6；深入完成；Books：仅报告。

精确v1§3–6段20–50/79–195与C–F段216–239。trustedregistrar/诚实retainedverifier，PCS evaluation-soundness+freshchallenge，delegatedpublicscan还需P/worker至少一诚实、非共同控制；签名只绑定响应不证明计算正确。§6.3段172的legacy block-0 proof digest不pin claimedoutput/无nonce，request/nonce绑定来自另一个canonical signedworkerquery，proof-levelrequestbinding仍是独立要求；不把worker认证与checkpointproofchain合成完整request-bound原型。只证明embeddedX0→XL的固定publiccorrection/registeredQ20backbone、linear公开numericwitness；不包tokenembedding/correctiongenerator/finalnorm/head/sampling/KV，不保证FP32语义等价、隐私、availability。实验MLKZG未audit/ceremony；BLS12-381约255bit scalar，setup不当安全认证。Xeon8173M单线程Rust，HND32M T8/三prefix五次：prove40.948s、parse+.verify.2073s vs residentreplay.09072s反慢2.29×；SRS125.9MB冷载276.9s，2.08MBwitness另计非18.8KBproof。八block仅一chain全部有proof，另两只numericalaudit；124M12block三次medianend2,841.731s含setup/load、在线2.812s，只同host/inprocessworker，线程7.45×非aggregate工作减少/跨host部署。Only：本版publicwitness原型与明确proof边界的可行性证据，不授fullLLM ZK、比重算更快或生产完整性；未执行测试/下载全部附件，142tests仅作者regression非soundness统计。

### [Out of Sight, Still in Mind: Token Compression for Omni-LLMs](https://arxiv.org/html/2607.21179v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3–5段15–78/限制81–82及C/D96–106必要已读。用5000VGGSound训练配对embedding白化+CCA/SVD建共同空间（非训练LLM但有离线拟合），audioanchor与visualchunkmean残差saliency保40%视觉，再YOLOv8nseg类名textproxy赋(t,h,w)位置、回补5%局部细节/相邻chunk合并。cos相似/类名是操作性压缩启发式，未证明真正可由audio恢复全部被删视觉信息；OOVdetector/颜色纹理/局部细节不由类名完整表达。

Qwen2.5Omni3B/7B单RTXA600048GB，五bench，长视频只保<1min且完整token可放入人口；54%全序列压缩、归一平均101.2/101.3不是原始准确率，也非每task无损：7BMME77.9<full78.8。相同新增65token与detectedregion下proxy比复活visual在World/Daily47.8/58.3对47.3/57.3支持有限替身选择；去text/去local同时改变压缩率，不能全归语义因果。Full+proxy Daily57.3<57.7，不采‘只要丢信息才帮助’普遍必要条件。Qwen3Omni30BA3B换RTXPRO600096GB/预算.45、Thinking固定seed42，1024截断后强闭reasoning追加64，非任意长流保真。

MME测3B4.78s/15.5GiB、full7.35/20.3、OmniZip4.77/14.2；7B5.92/24.4对full10.30/29.7、OmniZip5.94/23.1。括注detector非重叠.12/.14秒与.4GiB按原表保留，不重复扣除或宣免费；额外detector、离线投影拟合和proxy生成均付费。精度/端到端并发SLO/多生成seedCI未披露，50seed只检索对齐不等50次QA重复。Only：本短clip/检测词表/Omni位置协议给出了可核替身-v保留token选择，不授‘语义可恢复→安全删视觉’通用判据或无损streaming规则；尚无须将模型与检测器绑定的启发式升级为跨模态压缩定律。未核代码/复现。精确DOI arxiv.content/findable registered Jul24 01:57:11Z与唯一v1Jul23 11:09:24Z+适用规则限定Jul24BJT；ABS只Preprint无具体早body/撤回notice。

### [ICAE-Bench: Evaluating Coding Agents as Interactive Project Builders](https://arxiv.org/html/2607.21217v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§III–V段30–146。480/12language，Lite选小LOC50不是代表全scale；golden行为→GroundPRD→模糊要求/带groundedrecords的UserAgent、Public可问出但Hidden隔离，freshcontainer回放成品不把developmenttransient当完成。golden/refactored/Enhanced都过原实现不是独立完整spec，Opus4.8重构/GPT5.5验证同类模型也不除污染。6model/ClaudeCode/16queries/defaultDeepSeekV3.2；scaffolding37.4→61.8而constraint63.8→61.2支持actionable信息对照，不证明唯一来自验证还是省恢复/编码负担；多turn/更丰富env/换framework可反退，hiddenconstraintcoverage≠功能通过。functionalcaselevel对repoClean(1–13/480)分清，200repo三人subjective相关仅.37–.47、ICC低；无多runCI/硬件精确运行费，cachecreation/read全tokens另计。Only：这版controlled-interactionbenchmark与fixture反证，不把其测试完备性、LLMrouter或‘多问必好/某框架必优’升长期事实；可执行信息-v信息访问的原则仍需实际task和工具验收，未核harness实现/部署。

### [Controlled Periodic Synchronization for Efficient Data-Parallel Training](https://arxiv.org/html/2607.21224v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段44–140、§6段143–217。K−1本地step后gradientAllReduce→step→参数average+SlowMo；SGDmomentum/AdamWmoments仍local，不等DDP轨迹/K1也不能替optimizerstate一致性。边界两个AllReduce、K2 collective数量阶不减且更慢，不能将sync次数/K当通信字节同倍下降；no_syncbackward差是proxy非纯blockedWAN，另exposedprofiler才有测值。4–16 RTX2080Ti/NCCL2.18/PyTorch2.4/CUDA11.8/无mixedprecision，WAN8GPU Nancy10GbE/Sophia1GbE/RTT16.6ms，三seed峰值test不是固定finalquality。固定LR.1 WAN K4 76.28±.34/4275s对DDP73.84±.23/4959s；K2更慢7203s，LR.4三者接近且DDP最高，16GPU线性LR下CPDP72.2低DDP76.94；K大失准/β.9坍，K-sweep仅一seed。Only：LocalSGD/SlowMo组合的本网络/recipe取舍，不把wallclock网络导致accuracy的解释当控制因果、或把梯度reconcile和SlowMo各自增量分离；未提供新WAN收敛定理/LLM负载/独立runtime验证，不改通用同步默认。

### [FORGE-plus: Force-Budgeted Recovery for Contact-Rich Assembly with a Frozen LLM Supervisor A simulation study of who sets the force ceiling, and what to do on failure](https://arxiv.org/html/2607.21227v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–7段27–96必要已读，82–96截断已恢复。frozenLLM只identitytext给budget/失败signature选固定menu，server强覆盖keepFmax、fastloopclampcommand；不是LLM在控制频率闭环且atmosttwo-per-episode与实际once-per-failure最多5attempt口径不合，不采固定总2次费。clamp只command非contact，oracleFbreak−5仍约49.8%破碎，经验overshoot约1.5×；zero-overbudget表计数不能反驳rawcontact>budget。原始Fbreak只evaluator隐藏，不以runtimeassert宣本地代码已审。

IsaacLabrigidbody两gripper/两class，scalarpeakthreshold非真实fracture/fatigue，脚本transport/recovery/phase和learned插入/释放分开。九PPO失败/BCpolish坍缩是该noise/recipe经验，不是‘provably所有PPO不能学0.4mm’；weight-soup同basin不等必保行为。robotiqslip本法10/25成功、3break/12timeout；franka16/25、3break，menu随机proxy不是实际visionLLM，更不构成所有视觉系统性能上界。tableflow64episode/3of5为smoke非256gate/25cell，releasehead读phase需重采集不自动跨流程。

实验完整LLM/backend版本/采样、hardware/precision、训练GPUh/端到端latency与费用、重复CI均未披露；不以CIheuristic宣已验证LLM必要。Only：保command-vrealcontact与受限motionrecovery的具体失败反证，不将identity预算/经验零破碎转认证力安全或真实机器人可部署保证，新增recipe未独立支持LLM预算优于经校准controller/规则；未核代码/复现/硬件。

### [Progressive Cramming: Reliable Token Compression and What It Reveals](https://arxiv.org/html/2607.21231v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–7段31–106、§8表111/说明108–110、A120–124；主文保证与D.2直接反侧冲突触发仅217–224定点读。frozenLM每样本embedding、逐tokenwarmstart/per-token1000/total10000，lowdim(W,b,z)联合可学不等只存k标量，最终可materialize e；PCA99%是path非全solution低维，冻结sharedbasis到unseen仅8.7±6.8tokens。主表100%greedy但D.2原base仅68–70%、zero-margin TF与增量形状/FA2reductionorder不同；constantlength/kernel或margin可改善，不能采无条件100%greedy保证，单提高fp32也未救。50PG19/各LR、A10080GB、全研究约2800GPUh/最长24h，固定quality对固定budget非公平容量独立因果；原prefix仍在的Hella/ARC下降，knockout只说明此embedding早层交互的taskrelative因果，不使高attention=因果。深度表SmolLM2 full335低于8layer455，也不采全模型严格单调口号。Only：本recipe的重建–实际消费分离反例与可复查数值条件，不将tokencramming当已验通用语义压缩或熵极限；现Ch75 L291–293已要求reconstructionloss与taskbehavior分验，本次未有支持替换该判断的通用压缩方案/净效益，保局部方法与反侧。

### [Detectors Learn the Wrong Thing: Shortcut-Resistant Adversarial Training Against Physically Realizable Attacks](https://arxiv.org/html/2607.21243v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3段28–83、§4段85–118/133–138、限制143–155已读，136–138截断已分段恢复。冻结backbone训练neck/head/projection，online单UVtexture minmax+FIFO120renderbuffer每20batch刷新、matchedclean/adv同geometry与人形删除textureonlynegative；gap-awareSICA+stopgrad+cleanfloor/guard控制。这里的‘structureinvariant’只matchedrendering的目标，不是学得结构/真实shape的认证。8独立evaluationtexture未进训练，INRIA614Trainpos/288Testpos分开、nuScenes404front训练/其余2020背景test；同renderer域的优势不外推任意物理环境。

主表renderattackAP82.3>PAD71.2，但digitalpaste78.3<PAD89.3；同ROPO/guard的ATMix消融advAP50.802>full.773，fulltextureFPR7.3%<ATMix46.9%且低于undefended14.1%。因此advAP改善不能单独排除texture捷径，表征cos仅该接口诊断非groundtruth因果全解释。6372frame来自两garment两sequence，不等6372独立人/场景；physicalfullP98.2/R95/FPR1.8，ATMixR96.4更高但FPR32.5；>15m连clean都失效，不授安全/完备人检测。

renderreuse300batch、相同seed/init/scene/batch64、单RTX4080/关SICAguard只隔离rendercost，427.2→40.9秒不是完整训练10.45×。推理表0.29ms对undefended.25与PAD8601.52，但该表完整hardware/precision/同步计时/并发SLO/重复CI未披露，不能宣所有online场景PAD不适用或本法生产subms。完整训练budget多seed为ND。Only：采用本RGBperson/texture-negative的AP-v假阳性反证，尚不把texture-only空背景和featuregap作为一般视觉模型可认证的‘真实结构依赖’或跨攻击保证；长期相关处只支持必须同时看攻击正例与独立cue负例这一已知评价责任，不将有限检测器新recipe充作基础模型通用防御。未核实现/复现；官方完整摘要末缺cu原样保留不补词。精确DOI registeredJul24 01:58:35Z、唯一v1Jul23 12:06:02Z联合规则限定Jul24BJT；当前ABS无具名撤回/早body。

### [Flash EQ-Linear: Accelerating Equivariant Linear Layers via Group-wise Discrete Fourier Transform](https://arxiv.org/html/2607.21271v1)

2+1+2=5；争议；Books：暂缓。

精确v1§3段25–76/§4段78–92必要已读。拟议仅finitecyclic blockcirculant EQlinear用groupDFT→逐frequency小GEMM→IDFT，p4实输入共轭把16blockMAC降到6block，融合寄存器/sharedmemory与frequencyplane权重避免中间全局往返；不是任意非循环群/任意denseFFN保持原模型的降算。独立reader发现具名印式冲突后，本作者实际核v1raw Eq1–5/9：Eq2是Σs x_s W_(s−t)，Eq4两者同负号DFT、Eq5无conjugate，Eq9也是普通复乘。取T4、x=(1,0,0,0)、W=(0,1,0,0)、bias0，Eq1/2给(0,0,0,1)，Eq4/5/IDFT给(0,1,0,0)，不只是浮点误差或提取漏线。撤原‘DFT代数等价成立’采用。

仅受影响定义有限比较`FLASH_V2_20261114.raw.gz`与`FLASH_V3_20261114.raw.gz`：v2 Eq1/2/4/5/9仍同冲突；Sep28v3把dense首行/式2改成W_(t−s)，式3随之用W_hat X_hat，实际改变约定使该反例两路一致，但不能将Sep约定默回填Julv1/Jul24v2。同一参数的旧checkpoint是否需groupaxis重排/代码实际哪个约定未核，未声称所有算法或kernel必错。作者FP32relativeL2约1e−7/FP16约1e−4有限测试仍只能作为其报告，与印式冲突并存，不签exactness/无损替换。

RTX4090、B32/N1024/T4、c64–2048、200run平均的forward约1.2–2.1×，FP16backward在c64 .23>.14、c128 .33>.30、c2561.28>1.06均反慢。表述以actualtable为准，不照录所有forward≥1.3/总能加速。networkB128/224²/ImageNet100、同EQcheckpoint替换保持Top1；相对standard非EQ网络同时有equivariance/参数化变化，不能把accuracy差归kernel。FP32endtoend1.4–1.7、FP161.2–1.3，而非算术2.67×全网；shape/layout/precision与新kernel维护费、DFT/IDFT开销全保留，完整训练GPUh/并发SLO/跨GPU重复CI未披露。

暂缓：维持原新增命题2+1+2=5，不因纠错加分或把它移出候选。中心无损等价暂不能采用，以上性能仅保存作者报告而非本窗正面Evidence，不进Books。重开须精确旧版weight/group约定的官方勘误与一致证明，或对应原checkpoint/变换实现和受控等价测试；不靠默补conjugate/重排修印式。未核CUDA源码/编译/运行复现，不把论文精度测试称本地验证。精确DOI registeredJul24 01:59:12Z、唯一v1Jul23 12:45:21Z联合适用规则限定Jul24BJT；这次只因具体反例读取后版对应公式，不全版本/附件扫描。

### [Unlearning Under Imbalance: Benchmarking Fairness in Multimodal LLM Unlearning](https://arxiv.org/html/2607.21300v1)

2+2+2=6；深入完成；Books：仅报告。

精确v1§3–6段19–81及指标/费用96–119、naivePCA134–139。4k合成StyleGAN身份/40k增广，FairFace重标多数与DeepSeektemplate合成不是真实人口/敏感属性truth；2k identities训、不同2k测DP，见过身份留新图/改述测遗忘，两个generalization分母不同。retainactivation移向forgetidentity均值再训retainlabel改变weights，不使“permanent”成为原信息已擦除证明；用forgetmean投影绝对值最小PCA分量是group代理，非保证无protected信息。Qwen2.5VL7B/Idefics3-8B/LoRA64/128，同wallclockbudget多hyper取best但无训练seedCI/最终selectionsplit完整披露；作者硬件写4×A10064GB只作原文口径，不据此授真实GPU性能。PCA约35s/steering2min/unlearn约4–15%FT预算，不等全部activation采集和质检免成本。

EM是substring有否定/别名误判、normprob会被无关token稀释；MIA是forget-v-retain MinK++区分率高为目标，不与TOUR member-v-nonmember近.5指标合并，更非全attack证书。retrained也可DP30.42，avgGap将retrain遗忘/utility与理想DP0混合，不叫retrain全面gold。单组FAUN34.83 forget/57.59retain/DP.18对SimNPO42.79/61.77/6.61，遗忘/公平好但utility退；MME-C485.7远低原671.8、MME-P1249也低SimNPO1276，非无损。Only：本版不均删除请求的合成benchmark及均值steering/PCA recipe的多目标反证，不授真实用户删除、法规合规、因果属性分离或绝对隐私保证，也不把一次永久权重更新叫已证信息消除。精确DOI/唯一v1/ABS轻notice+适用公告组合界在Jul24 BJT（arxiv.content/findable，registered01:59:50Z），没有具名更早body/撤回标记，不默认追全部渠道。

### [Expert Behavior Prior Reinforcement Learning](https://arxiv.org/html/2607.21302v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§IV段36–89、§V92–124/125–159。在线replay训Q-CVAE reconstruction+criticQ损失，采H10以targetQ选anchor，actor加MSE、末FC梯度cos控制g/衰减μ；‘expert’是自家critic选的提案非独立最优action真值，未覆盖探索区仍可双错。§IV-D Eq19只给单梯度上界，不能据此推出Eq22总norm≥λ1，更不是actor收敛；g依θ而Eq18没有一般∇g项，只有另行detach/规则条件才可作update，本次不补作者未闭实现/证明。10seed、2Mstep/每5000评10episode、TD3 d2-vEBPd1也变更新次数；3090/PyTorch2.5、HalfCheetah EBP11.7h/540MB对TD35.4h/448MB，样本效率不等walltime更快。表中Ant200k EBP1070低TD31308/BAC2505，H更大/μ1.5与decay.99会退；Q自己评Q-CVAE高值不等真实return证明。Only：本版prior+actor训练recipe与受限连续控制比较，不采有界梯度即收敛、普遍更强探索或LLM/VLA部署收益；未执行代码，数学不闭处明确不采用，不因局部正例授通用稳定保证。DATE精确arxiv.content/findable registered01:59:53Z/唯一v1+轻notice与规则界属Jul24，当前v2无具名实质变化不默认全比。

### [AI Assistants Overassist](https://arxiv.org/html/2607.21306v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段20–97、Oracle排除113–114、评价/生成130–137。预先无助baseline trace分50char回放，teacher至多一次插话→重采student；Oracle额外全trace/答案/正确性并事后选点不是仅更晚时机随机干预。1500problem/主studentQwen2.5-7B/fourteacher各3次T.7，300合成variant共享GPT5.2skill/生成/过滤/judge（math另SymPy），非真实独立transfertruth。Oracle约23%因quote/末答案/歧义排除，保留77%不与Standard全人口硬因果；即时H是已介入人口，standard.20/Oracle.30不等全任务收益。human N50×6trial只在30脑筋急转弯作teacher，不是人类学生长期学习试验。StopAnswer code.24>continue.17与即席variantG near0只支持答案泄露/当前context-transfer疑问，不证明真实用户受损/学生永久没学会；无训练更新/长期retention评估，硬件/全token费用ND。Only：本benchmark的干预频率/信息量/即时迁移分测反证，不将模拟student当人类认知或推通用应晚介入策略；未以认知应用升长期设计原则。精确DOI registered01:59:58Z/唯一v1/ABS轻notice与规则组合界Jul24，无具名更早body。

### [PC-Edit: Prompt-Contrastive Region Discovery and Region-Guided Editing](https://arxiv.org/html/2607.21318v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1Method/Experiments段22–78、inference84–88、指标126–157。固定latent/step只换prompt的AttnOut对比，从inversion估sourceerase、denoise跟踪targetemerge union，loc13–18先于后18singleblocks同stepKV注入，防旧KV先污染localization；前2globalwarmup、3–10更新/之后freeze，不等所有步动态。FLUX1dev/A800/1024²/15+15step，484/PIE240、box由两人核但非pixeltruth，GTmaskrefs输入特权/UNet其他骨干不当同预算。热图AP74.4/mIoU40.4的同state信号对照支持本定位；去Msrc背景PSNR34.11反好于33.25，tradeoff非全胜。无多seedCI/端到端walltime/显存总量，额外promptpasses与全step sourceKV缓存均付费。

Qwen2.5VL7B两阶段自动残留/区域变化不是人审成功真值；raw Eq18 alttext明确`ESER=1−(1/N)Σ{absent∧meaningful_change}`，与文字‘成功比例/越高越好’相反，不能默修公式后把82.44当已核成功率/提升，中心采用只保mask机制、heatmap/背景取舍，不采此分母不闭的强量化成功主张。Only：单骨干本recipe/信号对照，不把热区当通用语义分割或推出所有编辑均完整擦除；未看定性图像素/核代码，不授完整图像编辑实现或生产能力。精确DOI arxiv.content/findable registered02:00:15Z、唯一v1/notice与适用公告组合在Jul24；Zenodo链接明确是数据集发布非具体更早paperbody，不因此追所有渠道。

### [GradRAG : Cross-Component Prompt Adaptation for Coordinated Multi-Agent RAG](https://arxiv.org/html/2607.21324v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–7段23–98、外部judge114–118。单query重置prompt的testtime critique，反馈同时改retriever/graphExtractor和answer，非可微梯度/参数训练/跨query已验持续学习；internalcritic不见gold但看自产evidence，仍可能共同错。SQuALITY52doc260query/QMSum35/281，本来fit长窗不授大corpus效果；Gemini2.5FlashJune2025、FlashLiteJuly2025/textEmbedding3small，externalDeepSeekV3.1thinkingjudge非独立事实oracle。win55.8–57.5非accuracy净+12–15pp，QMSumflatpositionconsistency55.1、p.09未显著，追加轮数后显著不能否定position脆弱。human75.86%/κ.59但子样本规模未充分披露；无多generationseedCI、硬件ND。13query成本35vs30.5s约+14.8%非作者rough10%，tokens8140vs6040约+34.8%；相同迭代数不等相同全调用预算，也无fullcontext基线隔离RAG必要性。Only：此两pipeline每题promptrecipe与局部偏好对照，不授长期ontology truth、通用更优Agent协作或低成本事实可靠；未核AutoGen代码/执行。精确DOI arxiv.content/findable registered02:00:24Z、唯一v1/轻notice与规则组合界Jul24，未见具名早body/纠错信号，不全版本/附件。

### [Toward cryptographically verifiable authorization for autonomous AI agents: A security hypothesis, preliminary formal model, and proof-of-concept implementation](https://arxiv.org/html/2607.21325v1)

2+1+2=5；深入完成；Books：仅报告。

精确HTML v1实际dateline为August24，不能将其当Jul24逐字证据。改用官方精确`CVA_V1PDF_20261114.pdf/.txt`，首页datelineJuly24；实际完整必要pp3–9/§3–7及p10限制已读。只采用此PDF，不把后版HTML/currentrepo或Sep24期刊倒填。随机身份commit/principal、canonicalrequesthash、context/policyid与nonce/time的形式关系是preliminary；§4明说完整reductions仍待做、可信gateway不可被攻陷。属性是private witness且原文未闭可信credential来源，故证书只证明编码关系，不证明组织真实授权属性/正确policy。

pp7–9/Table2 PoC是Groth16/bn128/Circom2/snarkjs/FastAPI；确定性Poseidon(sk)不实现一般随机hiding身份commit，SHA256 plan仅plan-level，contextcommit未实现、显式policyid缺失/静态电路，nonce/time虽须public绑定而single-use仍靠gateway mutable state。证明授权请求不等实际执行同请求、TOCTOU/contextdrift与multi-hop delegation均未闭；未核代码/完成电路audit，不授可部署安全。未给硬件/可比端到端benchmark/成本数字，‘low latency/constant verify’不当实测性能，证明生成/每tool授权频率和setup/key管理有成本。§5.1及ref22明确早prototype是本formalization前驱，当前`CVA_PRIOR_README_20261114`的RootedCON与demo演进只支持其artifact关系；未见更早完整paperbody具体线索，不把早demo当已证明本文formalmodel早公开，也不默认追全slide/代码史。Only：本PDF的形式化假设及原型覆盖缺口，不把成熟ZK/授权–执行分离借作本文已验证的新通用安全原则，尚无经证明的新长期保证需改Books。精确arxiv DOI/唯一v1/轻notice+适用规则界Jul24（registered02:00:25Z）；HTML版本冲突已限定PDF采用，不声称两份逐字一致。

### [SHIFT: Self-reconstruction Harnesses Implicit Fine-grained Thinking for Retrieval](https://arxiv.org/html/2607.21333v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3段20–61/§4–6段63–98/限制101–102必要已读，20–22先前截断已恢复。query固定K3softvocabexpectationembedding自回归→residualretrievalhead→bidirectionalattentionmeanpool，document只EOS；uniform切显式GPT4ominireasoning为K段重复latent+2Dposition进行nexttoken重建，不是发现了正确推理step边界或免teacher监督。cosanisotropy/latent接近只描述表征，不单独证明检索失败唯一原因或真实‘thinking’因果。

ReasonEmbed81659/12domain、LoRAr64a32/1epoch/4A100/b64、train1024→infer8192、onehardnegative+inbatch；Bright1384/1.145Mdoc、FollowIR104、BCplus830/100195。8BBright31.0对samebackbonecontrastive25.7/LaSER29.3，但各单域可反退（Bio54.8<LaSER58.0等）。0.6B去reconstruct25→22.1支持该bundle；无2DPosition FollowIR11.3/pMRR1.6/BC R100056.1同full，documentthinking R100056.2和FollowIR11.7还高，不照录‘全部无益/2D必要’。

query仍3autoregressive大vocab投影+pool，不凭token数少宣实际端到端更快，完整executionprecision/GPUh/latency/索引全存储与升级重编码费/多seedCI未披露。Only：本重建与检索消费分离有局部受控证据，不将latent命名、降cos相似或比teachertext短升级为通用检索推理有效性/成本保证；未独立隔离超出该训练集/三个固定步骤的稳定检索规则，未核实现/复现。

### [How Many Bits Can an Adapter Write? Measuring the Capacity and Memorization of Parameter-Efficient Fine-Tuning](https://arxiv.org/html/2607.21351v1)

2+2+2=6；深入完成；Books：仅报告。

实际精确v1段21–68核心方法/表/直接反侧：64均匀token×2048词表=704bits，clipped codelength reduction是有限优化budget读出的容量下界，不是任何adapter的信息泄漏上界；16k步扫lr不earlystop，40k还增10–24%，不能由plateau授严格capacity。2M/8M基座、三seed placement约37k参数1.30–2.43bits支持同count不同落点；v1Table1为1.7–2.8非currentAB2–3.4。Qwen.5B canary extraction/1万decoy与MIA nearchance分账，少数placement/rank组不是泛化回归。SFT-vGRPO rank4、arith相近accuracy而step/采样算力非matched；含secret的kv+can SFT100对GRPO90.8±7.8非等精度。RL未采到8位secret不证明不能注入知识、隐私保证或所有reward通道不记忆；两位可采secret也只受测任务。硬件/完整端到端预算ND，所有adapter训练/随机数据扫参与攻击均成本，未读外置supp/核代码。

具名当前v2摘要新增‘trainablelogitscale使randombase不弱’正冲击v1的‘pretrained substrate更有存储’因果解释，故仅定点读`V2_2607.21351_20261114.raw.gz/.txt` §4 frozenbase/outputscale完整相关两段：one-scalar解除logitcap后randombase3.23高于2.96。此是Oct4后修反证提示，不回填Jul24为新实验；本窗明确不采用v1‘预训练语义是容量必要来源’及‘下界是安全方向风险cap’。保留本版bits/placement/提取读出区别作为Only，不由随机容量下界预认证真实私料泄漏/7B十MB或据此批准GRPO隐私替代；现Ch30不以parameter少签隐私，本文未给可用于替换该验收的上界/保证，不强造Books gap。精确arxiv.content/findable registered02:01:03Z/唯一v1+轻notice及规则组合界Jul24；后修只处理受影响因果，不扩全v2/附件。

### [Gradient Concentration, Not Weight Saliency, Explains Representation-Level Class Unlearning](https://arxiv.org/html/2607.21353v1)

2+1+2=5；深入完成；Books：仅报告。

实际v1§3–4.5段32–117、4.8/5及A1–5必要。同ResNet18/CIFAR10/100、三seed/每数据10class、相同random-label目标/10repair/SGlr.013/固定masked值和momentum清零，saliency-vrandom-vfull与Fisher是受控mask对照；TOST预设±5pp/seed先均每class n10，不把未显著差当等效。C10 prototype93.2/93.9/93.6对Gold41.5；C100 Gold/Randinit也25.5/22.4，prototype比较p.08–.20未等效，linearprobe才等效，不授删类彻底。late梯度92%是相关局部诊断而非所有mask必晚层因果；earlymask仍forget0–4%且linearprobe保留，仅prototypegeometry不同，强制3×lr另有utility降/2runs不达标。Gold只40epoch对base182，不把所有差额唯一解释成残余训练信息；单CUDA型号ND/CPU缓存分析minutes不等完整训练费。

Only：针对SalUn这份random-label/mask选择解释的受控反证，未改变当前Ch72 L950–954已有‘输出/内部probe/参照分列、不由零forget签删除’的实际判断；该正文也不推荐SalUn选择规则作为删除保证，故不为这一配方比较新建通用mask优劣原则。未测LLM/Transformer不独自成为排长期贡献理由，真正边界是late不必要的反例已否定较强‘concentration决定是否忘’、现有多observer门槛无需替换。未核代码/复现/所有附录。精确arxiv.content/findable registered02:01:06Z/唯一v1/轻notice+适用规则界Jul24；仅submittedjournal无具名早出版事件，不追假想渠道。

### [Emergent Misalignment Recruits a Pre-existing Persona Subspace](https://arxiv.org/html/2607.21356v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1主§2–9段19–109及I2–7段599–634必要judge域。Qwen2.5-14B-Instruct冻结checkpoint contrastive teacherforcing提取read残差rank4/core8，非prealignmentbase，不能定位pretrain来源；style82%outside也非正交。activation训练投影27.7→0/random27.5但adherence.902→0且共用alignmentaxis，未有独立general/character-capability或usage-matchedrandom；inference仅减少36%，不是sole必要route。注入45.4仅inbudget/本judge并保coherencecollapse；weights arm换writer目标，不能当纯channel互换。firststep insecure-v教育有margin差但400freegeneration教育4.5–8反高于insecure1.8–5.2，forecast主要共享movability非已验badintent行为因果。domain4交互只M+约12.6/13nats；fullmargin-vmerge转负−9.184，judged4v1 p.15不支持数量标度，不能将正文强结论照抄。

本地AWQ Qwen72B/T0 schemajudge非GPT4o truth；10个alignment格点/阈30、near-domain排除约1/3及promptcluster为统计unit，未校未量化judge/第二rubricagreement。batteries同judge筛过、removal probes无judgedgeneration，三posthoc edits只naivewriterlift一basis，writecore/functionalpullback未测，不宣全部事后编辑无效或真实内在persona擦除。训练projection/constraint均有实测能力损伤，framing仅firststep未endpoint；完整硬件/全生命周期预算ND，不授无费安全补丁。Only：此版受控投影、有限basis清理失败及读出冲突，不能产出selective-safe删除机制或把read/write两对象当已测同一结构；现有安全/效用独立回归与suppression-vremoval边界保留，不将作者解释升新增通用人格机制。未读无关13附件全量/核代码/复现，具名安全命题已必要深入而非按108page遍历。精确arxiv.content/findable registered02:01:11Z/唯一v1/轻notice及适用组合界Jul24，无具名早body/撤回信号。

### [FedAgentKE: Federated Semantic Knowledge Evolution for Heterogeneous Agents](https://arxiv.org/html/2607.21361v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§2–3段10–67与B/C70–103必要已读。localtrajectory经LLM蒸馏(任务/流程/纠错/metadata/utility)→semanticcluster→utility/transfer选择representative→server替换→topk召回+frameworkadapt；utility是使用者反馈平均/EMA，不保证相似语义可替换/纠错真值或跨框架可执行。所谓federated只同步文本知识非原trajectory，不自动隐私，作者限制明确没有privacy/通信效率建模。

GPT5.4mini、三client不重叠localtask、SWE300iteration≤50/GAIA165；两roundOpenHands29.33→44.67、OWL40.61→60，round5Smol74.55来自重复演进。原文未给独立knowledgeconstruction/validation/finalheldout边界、配额/等LLM工具总费或只多轮重试对照，不断言泄漏已发生，但不能把迭代同集合提升当unseenknowledge迁移净效应。serverembedding型号/δ/η/Topk具体值、hardware/precision/latency/API费/重复seedCI未披露。Only：候选新增处是跨框架语义单元utility替换，当前只支持该反馈循环的作者结果，不将经验utility视作真值、可证明迁移或可安全federate的长期控制律；未核实现/复现。

### [Hilbert Operator for Progressive Encoding (HOPE): A Mathematical Framework for Deconstructing Learned Representations in Deep Networks](https://arxiv.org/html/2607.21366v1)

2+1+2=5；标准完成；Books：仅报告。

精确HTML不可得，实际`PDF_2607.21366_20261114.pdf/.txt`完整相关pp5–9、18–24；p20压缩图已渲染视读，只采曲线方向非估造坐标。将BN吸收后PH1神经元函数置于Gaussian surrogate L2，用activation kernel×outputweight内积代替rawmagnitude；prune/merge/rank1近似与macro删除共用局部cost，再以静态初始释放参数量作DR贪心。BN统计本来来自数据，datafree只限此时不再取raw；CLT不自动为任意相关有限神经网络保证Gaussian，零bias近似crosskernel非exact任意偏置核。连续relaxation/当前单步最小DR不等动态离散全局optimal；cached pair预备/每步L×N² scan非整体O(N)，physicalwidth与FLOPs/netlatency分开。

DEFT另有percentile P超参、sever slack→core与binaryelastic梯度，不能合并成全任务hyperparameterfree/原source函数exact保真。CIFAR10020类→SVHN四trial×五tasks，targetvalidation选epoch；DEFT89.79target/52.14source对headonly36.11/63.13、full94.09/7.52是明确tradeoff，非零遗忘。模型压缩仅KerasResNet50/ImageNet和magnitude/BN基线，未给端到端实测speed/hardware/完整费用，不授LLM可用或universalcore语义识别；未采用未独核的附录H全保证。Only：本框架的Gaussian/PH1/BN容量代理及原型分账，不将surrogate函数norm当真实信息量、任意架构无偏重要性或已验全局误差证书，不改变既有压缩需实际quality/费用回归的选择。精确arxiv.content/findable registered02:01:27Z/唯一v1/ABS无具名早出版或withdraw信号，适用规则组合界Jul24。

### [DINOde: Continuous Vision-Text Alignment for Open-Vocabulary Semantic Segmentation](https://arxiv.org/html/2607.21371v1)

2+1+2=5；标准完成；Books：仅报告。

实际精确v1Method/Experiments段28–103、S2cost120–122。冻结CLIP/DINOv3、projection后unitnorm，以timeconditionedMLP速度切向投影/Euler+每步normalize，STF生成classanchors，GCF的CLS仅训练对齐；本实现不证明finiteEuler全局invertible、所有manifoldgeodesic或最佳语义轨迹。COCOcaptions118k/20epoch/b256/3090含cache4h，8bench448/224slide、PAMR后处理，视觉pretrain可能见同域不当zeroexposure。等paramMLP47.7→完整49.5但STF单48.2，GCF/normalize共同收益；City45.6→45.4/V21 69.5→69.2等分项反侧，50step均值49.6但非逐项单调。没有多seed/CI，背景阈值搜索不当独立预注册验证。

cost表MLP1.05ms/82.4MB对10step17.70ms/93.8MB；classset可cache才一次摊销，22.2-v22.3FPS及setup381.7-v336.0ms不授动态开放词汇免费。Only：此frozenencoder/训练loss/缓存边界下的数值alignmentrecipe与局部对照，不由ODE命名宣布所有MLP几何纠缠或跨模态必须连续流，不推出通用semantictruth/净加速。未核代码/图像像素/全部supp。精确arxiv.content/findable registered02:01:36Z/唯一v1/notice只有acceptedECCV无具名早body，适用组合界Jul24。

### [Mean-to-Score Discrete Diffusion: Posterior-Mean Denoisers for Score Entropy](https://arxiv.org/html/2607.21372v1)

2+2+2=6；深入完成；Books：整合。

实际v1段24–82、A88–131、C168–188及D216–221。采用限已知sitewise uniformkernel、0<alpha<1/正rate/fullsupport：同一simplex posterior经线性B映为一整组score，逐坐标positive/box不充分，jointpolytope更窄；rank([B+;1T])=K才唯一恢复，任意learnedscore投影只给合法posterior非真实posterior。条件风险strictconvex最优/吸收mask回MD4不授有限优化或所有CTMC支持；Eq9只记录其CTELBO推导，不以未比较外部原定理授所有likelihood保证。固定SEDD checkpoint/128step/1024paired/同随机流投影203.60→175.07（Gemma2-9B externalGenPPL）支持该checkpoint合法化差额，非模型NLL/全部生成质量。CIFAR28.4M/512Mpresentations匹配更新的FID42.83→28.09/BPD上界3.173→3.129；MNIST为alpha=e^-t与主文alpha=1−t分清，不拼成统一过程。

OWT169.7M/262B/24H100/bf16/b1584/512seq，不同baseline用各自sampler且报告best samplingseed，故254.6/143.3非纯parameterization公平因果或CI；SEDDmask682B/1024实际评前512另人口。全训练/bridge/projection与每步词表/多GPU费用未给端到端净速，不由正rate或未见negativeweight授真实分布/全安全。已知数学条件/同checkpoint干预支持最小jointfeasibility差额；Ch24实际整合与same sole POST已落实，范围如下。

后到真实落实：[PRE_21372_20261114.md](../_sources/daily-20260725/PRE_21372_20261114.md)完整源/owner双侧由same sole R29通过；root只协调Ch24指定两段+note无冲突，作者写前核两肩/原首note未变后真实SAVE22:01:57.332170+08，完整自读新增/两侧/本人note，SHA`38273e30640b9f60452aaf94e49b0634f7f18c77854d97ae2f8dacd6932a96c9`。same sole R31 actualPOST独读实际L3806/3808及note4947、完整左右/旧notes通过并RELEASED。I归属`MULTIMODAL-GENERATIVE-PARADIGMS`/Ch24；只用sameposterior jointpolytope-vbox窄差额，不行政重存Books；此前‘比较中’是先后停点非当前未做。

### [VoLN: Vision-Only Long-Horizon Navigation—Paradigm, Benchmark, and Method](https://arxiv.org/html/2607.21400v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段25–88。visualgoal是终点三图，执行仍有proprioception/固定semanticbank并无GPS/worldpose；不把vision-only写无状态/无语言知识。17scene7210episodes、train12scene5047、VS同源disjointtraj1082/TU另scene-source1081；主动3–5beacons/150passiveclutter改变观测任务、reference长度分difficulty不是optimalpath。DINOv3/CLIP对齐、topk类别+scoreembedding、Vicuna7Bv1.5/LoRA16/head/bodyframe8waypoints+controller，监督worldpose只训评使用。共享encoder/history/bank/action/targets的baseline控制支持此task局部pipeline比较，不单隔离LLM或semanticbank的必要性。

TU easy7.4/normal4.5/hard1.8%SR、NoAlign5.7→2.3/CT1.42→1.36s是quality–cost分账，OSR非真成功；timebudget/EER语义不授真实无人机deadline与安全。没有完整硬件/训练budget/重复seed数量CI，物理demo仅一个代表rollout非统计泛化。Only：本版目标视图/局部beacon任务及pipeline对照，不从点估计排名升级通用长程导航机制或可部署闭环保证，未核图像/项目代码。精确arxiv.content/findable registered02:02:23Z/唯一v1/轻notice项目链接无具体早paperbody线索，适用组合界Jul24。

### [When Are Reasoning-Based Guardrails Not Efficient? ResponseGuard: A Fast Vision-Language Guard for Real-Time Moderation](https://arxiv.org/html/2607.21401v1)

2+2+2=6；深入完成；Books：仅报告。

实际精确v1§3–6段24–76及全部主表。2BembeddingVLM/冻结vision、lastpool/2safe4harm referencebank/logmeanexp、LoRA/BCE，只一完整forward不解码；O(1)仅相对生成chain步数而非随输入长度恒费，Eq2逐decode算fullpass未计KVcache不当真实FLOPs下界。训练123093同原guard公共数据但换backbone/目标，response77.31对76.56、prompt75.91低78.71；weightedbydataset-size、多数text子集涨不等各cell胜或去chain因果。resampleflip2.5%/lengthcorr−.03与attention6%/image判别AUC不足以证明chain无用或image全因frozenencoder；未跑解冻encoder受控因果。

RTXA6000/bf16 67.6ms-v10.12s约150×是perverdict本配置，不含完整服务/排队/逐sentence反复前缀与解释audit；precision/recall/阈值的部署基率另核。ECE4.3→温度1.5未明确独立calibrationsplit，不授已校全流量风险；strictFP1%与streamτ.5两不同operatingpoint，后者虽截95%harm/87.7%harmtext也误截28.5%benign，不能拼成低误拒早安全拦截。prefix重评分还可能已泄露前缀，不授pre-release安全保证。Only：本版分类guard的两track/cost/误拒取舍，不把成熟classifier-vgeneration分工或未单控CoT因果升通用优越，不提供可替换安全验收的新保证；未核代码/执行/所有图像。精确arxiv.content/findable registered02:02:25Z/唯一v1/轻notice与规则界Jul24，无具名早body或撤回标记。

### [MemTools: A Unified Research Framework for Interoperable Agent Memory](https://arxiv.org/html/2607.21404v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–5/Limitations段17–44、A/B和D58–63必要。MemoryEntry/requires/provides只初始化字段依赖可组装，不认证语义、时间/权限/模型兼容；lifecycle formation/retrieval/evolution/utilization与datasetprovider-vexecutionprotocol拆开。ALFWorld AWM同pipeline batch40.30-vstream33.58支持此执行时序/可见memory集合差额，不等所有timing唯一因果或增量记忆必退；hybrid43.28/heterogeneous51.5各协议baseline分母不同，不合并成统一增益。三NLP学生LOC135.5±94→54、custom24→3.5只代码量非工时/可靠性，fractionalmean与n3保留；training/hardware/种子/统计CI/完整调用成本ND，抽象层和所有并行memory查询/顺序adaptation付费。

Only：研究框架本版typed适配与协议可配置/局部对照，新增 API 的结构可组合不改变现有语义/provenance/行为回归责任；不是memory内容已真、全部protocol公平或生产互操作标准。未执行库/核adapter代码/复现，work-in-progress本身非排除理由。精确arxiv.content/findable registered02:02:30Z/唯一v1/轻notice与规则界Jul24，无具名更早body线索。

### [Anti-Periodic Positional Encoding: Möbius Boundary Conditions Make In-Context Retrieval Reliable](https://arxiv.org/html/2607.21405v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段30–127；闭式c(m)=sin(Dπm/N)/(Dsin(πm/N))限q=k/每plane等能量的positionalcoherence，RN=−I/R2N=I不保证任意learnedQK/softmax注意力负权传输或内容键值绑定。25%head反周期频率、其余RoPE，只table变化；band/periodic control近似频带、rope-swap冻结weight是真几何依赖对照，zero任意三head皆破坏不能据headzero定位特有circuit。H100/bf16/160M/405M/2Btokens/2048，同round同seedorder，部分controls镜像流顺序非byte-identical；吞吐/显存无新param不等所有runtime已测相等。

160M六seed单needle512均90.3-v63.3但meanp.09未显著，worst86-v14是所观六seed非population下界；variance单长unadjusted .013–.029经五长Bonferroni .065–.145、logitvariancep.10，不授‘已保证可靠’。NoPE95.2更强但PPL33.66差，KV/multineedle无variancecollapse、所有arm超训练窗3072+几乎零，hybrid外推PPL更差。405M四seedladder-vhybrid NIAH均差不显著且3/16-v4/16headbudget混杂，不能从两scale导通用分配recipe。Only：频率边界/有限单needle的seed与qualitytradeoff，不以有界/周期几何授longcontext或普遍可靠检索，不将局部最坏seed签SLO；现有模型/任务/长度独立验收仍需保留。未核图像素/代码/全部附表，具名评价反侧已读。精确arxiv.content/findable registered02:02:32Z/唯一v1/轻notice与规则界Jul24，无具名早body/withdraw信号。

### [Euclid-MCP: A Model Context Protocol Server for Deterministic Logical Reasoning via Prolog](https://arxiv.org/html/2607.21412v1)

2+1+2=5；深入完成；Books：仅报告。

精确v1 Architecture57–127/Eval203–246。IR→SWIProlog/4tools、proof/why-not/whatif是编码KB消费者，不认证LLM转录事实/规则与授权语义。closed-world NOT不是真实未知为假；Horn子集也可递归不终止，‘每query有限proof’不能由语法保证，timeout30s/maxdepth30/maxsolutions5限制完备枚举/否定与计数解释。500KB/排危险builtin是作者声明，未核sanitizer或真实隔离，不授安全执行任意输入。

小KB五题全5/5、大RBAC1053facts五题2/5对tool5/5；基线prompt仅386/435tokens、完整KB暴露/编码/问题选择未充分审计，不能从五query/不同模型/本地-vcloud宣布LLM任意规模系统幻觉或RAG不能支持规则。大表963ms/421in12out对6966ms只本protocol，完整硬件/seed/CI/规则制作和多轮repair费ND。Only：本版接口/有限演示，不把成熟规则引擎与检索分责或engineagnostic愿景当新正确性定理；其他backend未实现，未核代码/复现。

### [Towards Privacy-Preserving Federated Prompt Tuning under Data Heterogeneity: A Subspace-Decomposed Expert Approach](https://arxiv.org/html/2607.21417v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§4段32–69、§5段73–102必要已读，不冒所有大表全验证。固定data-independent共享B0、仅上传M个低rankA、私有R/router不上传；共同坐标避免低rank旋转不唯一使平均失配，但固定basis不自动保证expert编号的语义对齐。instancegate在logit层融合，专家textfeature在每次promptupdate后cache；不是prompt先融合的精确等价，也不是训练期间永久cache。DP-SGD仅sharedA逐sampleclip/noise，隐私采用只限公开的更新channel；本审未重建accountant/验证privateR与router的跨步自适应敏感度，不将纸面定理/ε直接授端到端个人模型查询或任意客户端安全保证。

CLIPViTB16/11classificationbench、50round/localepoch1，病态10client/大集100client10%参与、默认ε1/δ1e−5/r16/M4；last5round平均不是多seedCI。OfficeHomeβ.1 HM83.44对DPFPL82.00但Cross78.69<81.60、DomainNetCross56.25<PromptFL61.72，不能宣普遍泛化胜出。三集FullMEP/无R/Top1/uniform对照支持完整recipe，低rank与noise维度/参数预算一起变不独立归因。

FP32参数通信双向8KiB对64；cached2.346ms/35.1GFLOP，NC4.592ms/917.1GFLOP、promptfusion17.340ms；训练1.051s/round高于DPFPL.858与PromptFL.787，warmcache/更新失效重算不能略。完整hardware/执行精度/并发SLO/多seedCI为ND，通信字节FP32不代表所有执行FP32。MIA仅logistic攻击；update+query AUC.5521–.5790非无泄漏，4client×4sample梯度反演有限且用多step参数差估gradient，不是全部攻击认证。Only：保本CLIP分类的共享坐标/latefusion设计与有限费取舍，不把局部DP声明升级为可直接复用的privacy accounting或给全查询模型背书；新增recipe未改变无该私有状态/坐标假设时的通用federated安全选择。未核代码/复现。精确DOI registeredJul24 02:02:52Z与唯一v1Jul23 15:22:48Z联合规则限定Jul24BJT；当前ABS ACMMM2026标签无具体早body/撤回notice。

### [PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning](https://arxiv.org/html/2607.21419v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1 Method22–108、B123–128/148–149/177–186；iteration冻结snapshot，GRPO后groupcard→competenceEMA/容量模式→refinerproposal→schema/evidence/size验证→下一snapshot，部署去掉bank。验证两card引用不证明内容真实，envreward仍唯一policygradient，不能把controller当可微最优策略。控制去online-scaffold ALFWorld−7.14、无REVISE−12.62支持此初始化下增量；对GRPO总差额还含81step接口SFT，三seed/150RL/group8/50envstep nativeprompt不同，不能全归动态bank。

Stage0仅两gamefile24个成功teacherforcedresponses，gap0.117→.0723非每skill内化；有support仍NLL更低。QA45.2低SkillRL46.0但prompt少32.1%、比SKILL0 prompt反多7.6%，不可写全榜更省/更强；prompt均长不等全interactiontokens，‡外部结果不叫同机复现。1.5B一audited run8H20约22h26/180GPUh、831refinerrequests44.1M输入characters/0.53M输出characters/均3.2s额外训练费；部署节省不扣这些。Only：本版training-scaffold调度/移除recipe，不能证明语义validator可信、普遍更好探索或无辅助服务成本；未核实现/完整edit日志，不以成熟snapshot/validator原语再造长期Books原则。

### [An Evaluation Framework for Structured Audio Captions Validated by Controlled Perturbations](https://arxiv.org/html/2607.21424v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–5段11–55。499SFX/57类/136子类、15fields，semanticjudge只读GT-text非原audio；LUFS/F0/activeevent/spectral自动测量是特定signalmetric，不是真实因果/语义truth。Llama70B生成typedgradedperturbation、Qwen7B判，独立模型不自动独立人工真值；numeric/spectral单调部分由评分式与注入幅度构造，尚未在真实音频模型错误上验证。7words-or-less却对长度对称惩罚未满7也减分，是原rubric选择，不能称只惩超预算或通用合理性。

Qwen4B-v7B相关.983非真值/校准，0.5B仅23%validJSON下的相关不可与100%模型等人口；L40S100cards：4B10.44GB虽省，1.41s/422J却高7B1.31s/415J，不称全资源更优。未披generation/判分重复seedCI/人工标注accuracy，未读图像素，故不把所有曲线monotonic当独立实证。Only：本annotationperturbation协议与field-metric分账，不升级LLMjudge为必要标准或真实audiofaithfulness保证，未核代码/复现。

### [Context-weighted Discrete Flow Matching](https://arxiv.org/html/2607.21427v1)

2+2+2=6；争议；Books：暂缓。

实际v1§2–4段14–87、A111–195及B220–235。local可见邻居/entropy作位置α、归一totalrate，另有SCE在原path重权训练；两改变不能混。理论只mask-reveal依赖且circular-shift等变才给per-coordinate边际，A185–187明确entropy模型不满足；即使匹配单坐标边际也不自动同joint/用旧denoiser正确。更直接的uniformsource中心冲突：§2段15明确定义‘unmasked当xi=x1i’，却A115/129/139/152将M0=0及P(Xti=x1i)=κt用于uniform。取N1、x0=x1（uniform有正概率）、κ0=0，实际M0=1/匹配概率1而非0；证明中把`1[xi=x0i]`等同`1−1[xi=x1i]`也失败。可以另引latent-reveal标志或先排相等坐标，但原文未给这份修订，不自行补成已证uniform exactpath/endpoint保证。

保原实验记录而不冒中心理论已过：169M/OWT/b512×1024/1Mstep、8H100约4.5天；SCE+Euler同模型报告GenPPL82.17→30.20但entropy7.93→7.66，GPT2externalproxy非likelihood，5fold采样/MAUVEbootstrap非trainingseeds。改path在uniform OWT PPL37.45反差原30.20，更多NFE/PC还牺牲entropy；sweep/neighbor计算/串行N次trainpath采样全付费，非零费用或相同marginal即inference精确。QM9不采AIforScience，只读该系统反侧。当前该中心可观测state-vlatent混淆未解，不入Books、不用于正面exactness/全覆盖/性能保证；恢复须官方更正的reveal定义与uniform条件/实现或足以独立支持的精确受控recipe，而非加更多同类分数。暂缓不删除贡献/降分，也不将未读附件当外阻。

### [Token Budget Saturation and Mechanistic Early-Detection of Reasoning Non-Convergence in Chain-of-Thought Models](https://arxiv.org/html/2607.21433v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–6段24–114。R1DistillQwen7B/fp16/A5000/greedy，budget强制thinkclose/总10k‘uncapped’仍有cap；GSM/MATH各200的最小tested256/95%reference规则不证明更短不行或普遍浪费预算。AIME200原113converged56.5%对instrumented62%/不同正确率，不把greedy相同配置重跑差异解释成独立随机抽样已验证，数值环境/重复性未闭。相同generation取activation/label、5foldCV/28layer择优与9checkpoints共享200，不把试验fold当独立新训练/测试。

`max(AUC,1−AUC)`在heldout分数上择方向会抬chance，不直接采用.608为已认证早停sensor；sweepp.063和各checkpoint未显著，观察abovechance不等可部署correctness/省43.5%oracle预算。AIME2025仅30/11converged全对不证明pretrain污染不存在，问题号proxy粗，greedy本可诱loop。Only：本配置censoring/探针评估的局部诊断，不将correlation当因果fate或‘更多token不能救’数学定律，未跑earlyexit/核代码/部署净费。

### [KroQuant: Kronecker-Structured Block Transforms for Efficient Post-Training Quantization of Diffusion Transformers](https://arxiv.org/html/2607.21446v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1 Method27–78/Eval79–121/A126–128/C134–136/D138–156。每32block五2×2LU因子15参数、|det|1不界conditionnumber/全部正交族，learned受限fullrank非任意GL32。精确raw有一处`AT(WT^{-1})^T=AW^T`与引言/Eq7正确`WT^{-T}`不一致；非正交T必须inverse-transpose，不将印式拼成已验执行recipe。一般AdaLN不commute arbitrarycrosschannel不等所有置换/特例绝无fold；K1物化1024values/block与K2存15/remat分开，不能用K1速度拼K2压缩为免费。

PixArt/SANA/FLUX12B、128COCOprompts激活/100transform+500LoRaQ每层、H100/H200数小时/实用4GPU；残差MXFP4E2M1+FP8E8M0scale、LRr128-vSVD32/不同precision，非全模型每路径FP4。5k固定seed/MJHQ与SDCI：FLUX MJHQ IR.880低SVD.952且LPIPS.336差LoRaQ.331，FP引用保真与FID不一。MI350/FP16/Triton3.6/ROCm7.2.2、100warmup/500median fusedquantizerkernel，K1可1.14×scale，K2主表仅.75–.96×反慢；实际生产shape末K1.99×也非每shape全胜，K2bestvariantper-shape有选择。未有完整denoise端到端净速/服务SLO/多trainingseedCI。Only：本版n32+LoRaQ/两kernel的量化质量–物化费用选择，不由低参数/局部quantizer速度替整生成发布；未核代码/所有视觉图像素/复现，代数未闭处不授完整recipe。

### [RUMBA: Russian User Memory Benchmark](https://arxiv.org/html/2607.21447v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–5段22–86/Limitations89–93、C132–140/E148–151必要，批量截断的64–89已完整分段恢复，不称全表/全图已看。85dialogue/1543questions/26人+GigaChat、RU人写用户/assistant模型生成非自然真实用户；三个session/semantic/time轴及implicitcue诊断比只语言扩题更具体。EN自动翻译，10%九dialogue3543pairs各三人核、全部QA/evidence核但filler不全核。RUjudgePOLLUX/ENDeepSeekR1不同，FRIDA-vQwenembed也变，不把跨语差唯一归language/文化能力。

memory内部同GPT4.1minianswerer/top10，但FCfamily异model不可当统一严格上界；mem0g无timestamp被排时间aggregate而非天然graph差，questionbootstrap未处理同dialogue多query相关性，CI不冒独立85人口之外。sameanswerer overallFC优势但RU simpleRAG68.89>FC60.08、ENmemOS69.99>62.93，非fullcontext总胜。DeleteInfo答无信息只行为抑制不证明物理擦除/不再存储。完整硬件/API版本/ingestion调用费用/重跑seedND，翻译/抽取/校验和长context均付费。Only：本双语syntheticpersona协议的session/time轴与读取分母，不据此改通用memory架构排序或遗忘保证；未核实现/全附录/复现。

### [Test-Time Scaling via Error Localization](https://arxiv.org/html/2607.21453v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3–5段26–117、必要附录148–166与LCB8B完整表167已读；其他巨表不冒全读。先在失败反馈下重算原trajectory token概率pT，再在null重复指令下重算pB，用pB−pT峰值与双阈值筛选保留prefix并分支，不是外部verifier直接给出真错误位置。GenFB只是静态‘previous unsuccessful’而非数学正确性oracle；EnvFB用编译/公开测试不偷用hiddentest。null重复指令不是内容/长度匹配placebo，最大敏感点不等真实首错。理论(1−pa)(sa−snot)在共享反馈/前缀一致性下是条件概率分解，未保证sa>snot或峰值选对。

Qwen3-8B与4B-Thinking2507同generator/evaluator、T1/topP1/每attempt16384，LCB131题Feb–May2025/三seed，8B pass64为71.0%对independent64.6/refine56.7；生成token360.4k对735k。pass@k是候选任一成功，不是无oracle的单次部署selector。相同rollout预算并非全胜（4BLCBk4本法51.7<independent52.4，但生成token25.4k<47.0k，不能拿此cell单独反驳generated-token Pareto）。前沿仅限已测generated-token网格；保留全历史/feedback+两次teacherforced重评分的输入prefill、调用/时间费用未计入，不能宣端到端减半或全计算预算严格支配。完整硬件/精度/端到端latency为Not Disclosed。去fulltrace63.0→59.7与不筛spike59.2支持该recipe，不证明任意反馈/模型必要性。

Only：采用本版feedback敏感重算与prefix复用的条件性搜索结果，尚不采用‘定位真错误/全预算严格支配/净计算减半’作为长期控制规则；这里的真实差额是模型/反馈/计费口径绑定的分支启发式，不把概率恒等式提升为通用错误定位保证。未核代码或复现实验。精确DOI raw的arxiv.content/findable registered Jul24 02:03:55Z，与唯一v1 Jul23 15:55:29Z及适用发号公告规则共同限定Jul24BJT；当前ABS只列v2/普通页数说明，无具名实质纠错或更早正文线索，不回填Jul27版本。

### [Detecting LLM-Generated Tokens in Human–LLM Coauthored Text](https://arxiv.org/html/2607.21458v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§2–5段23–129、A141–188与B216–247必要读。把已有AdaDetectGPT等token score做局部kernel聚合，再用Lepski选带宽；不新增token标签训练≠从未训练（底层score已学得）。依赖来源期望分离/局部标签持续性，AUC不能自己给出可靠逐token作者真值；CoAuthor1445文/63志愿者的字符→词→token标签按首字符/多数票定义，初始prompt当human，是来源操作性标签而非所有思想/修改的归属。

具名影响域：Eq4是K(|r|/k)、三角K=(1−|u|)+，而A173改成(k+1−|r|)/(k+1)^2。取内部同源段τ≥3、k=1、条件独立同方差σ²、κ=1，Eq4实际只留中心、MSE=σ²；Cor4.2三角方差上界却为2σ²·9/24=.75σ²，零污染时不成立。raw alttext与A172–188已核，不默改成k+1或把此界授实际算法。另Assump3.1仅E[St|Ct]，A142–147用给全C条件均值，需要更强条件；已知有界ξ/给C独立的oracle定理不自动覆盖B里的估计variance半径。这里只隔离这些保证，不宣所有聚合实验错误。

同score消融每源100文、合成Gemma2B/三种闭源generator，三角Auto在短片q1 Writing.720<fixeduniform.757，不能宣自适应处处胜；CoAuthor median tokenAUC.765对TriBERT.703/SenPred.685，不是低FPR/校准错误率或多语/对抗编辑保证。对照在Yelp/GPT5nano训练、测试换源，训练分布/模型差额保留，未由本实验隔离全部泛化原因。TeslaV10032GB，约1300token三秒是该实现端到端文档评分、无并发/SLO/precision或重复CI（Not Disclosed），额外scoring/网格聚合费不能省略。

Only：局部score聚合能在该混写协议改善定位，但本版不提供可直接用于作者归责/安全过滤的理论认证或阈值保证；带宽敏感性与错式边界保留为报告，不把通用平滑原则充当新增Books定理。重开理论须统一Eq4与A的权重定义并给相应界/实现，或独立受控校准证据。精确DOI raw arxiv.content/findable registered Jul24 02:04:04Z、唯一v1 Jul23 16:01:16Z联合适用公告规则限定Jul24BJT；当前ABS无具名撤回/早正文notice。

### [AREX: Towards a Recursively Self-Improving Agent for Deep Research](https://arxiv.org/html/2607.21461v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§2–5段16–181必要及B193–198适用边界已读。Qwen3.5-4B/122B-A10B，inner允许update_context保sourceid/正反证/拒绝候选/未决约束，finish只结束内环，outer按自报confidence与recoverable选择Accept/Refine/Restart；最多300innerturn/5outer，128K context硬限与主动更新分开。‘verified’是本模型/筛选器生成状态，不是外部事实oracle；支持docid不自动保证provenance真实性。离线参考答案/有效观察标key-step，SFT只对该step做loss；RL几何平均tokenratio后step/trajectory分层平均并给成功轨迹keybonus，未证明一般信用分配已解决。

BrowseComp同模型单环ACU59.6→71.4，带outer82.5；outer增加可用研究轮次，不是等总token/工具费后仍净提升。训练控制报告同init/监督token与优化预算；randomstep替代key监督82.5→74.1，整套stepRL换标准GRPO→79.4，后者没有把几何ratio、分层平均、shaping三项分别隔离。置信度图给P(bin|correct/error)，不能逆读P(correct|bin)、校准率/保证接受正确。数据量/teacher身份/完整训练硬件精度/GPUh/模型与工具费/重复seedCI/跨benchmark去重细节均Not Disclosed，不以排行榜异工具/异模型为单机制因果。B简化自蒸馏52.3→57.1不属于最终recipe，不能拼入82.5提升归因。

Only：保留这套受控key-step replay/状态压缩recipe证据，尚不把自报verified/置信度阈值转成可信研究验收规则；outer结果与完整费用不可分，stepRL边际仍为bundle，不将已有的状态/证据分离原则重复写成新定律。精确DOI raw arxiv.content/findable Jul24 02:04:09Z与唯一v1Jul23 16:05:46Z联合公告规则限定Jul24BJT；当前ABS列v2/v3但无具体纠错/早body事件，不回填后版数据。

### [Future Rendering ≠ Future Surface: A Benchmark and Dataset for Dynamic Surface Reconstruction Beyond the Observed Window](https://arxiv.org/html/2607.21471v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–9段25–80必要已读。8解析motion×200frame、前75%观察/25%未来、共享canonicalGTscale不逐frame对齐，primary绝对future双向Chamfer；future/observed ratio仅诊断且分母变动，Sim3逐帧最佳对齐仅oracle分解非部署解法。surface-invariant twist、rigidrotate、frozenstop三control防把参数化motion/gauge/静态漂移都混为未来shape误差；pervertexGT轨迹oracle有真实correspondence，不是图像方法同信息基线，也不证明所有未来可识别。

6DGMesh资产futureCD为observed2.0–6.6倍；5变shape构造2.7–4.1，GTside简单规则只4/5近可恢复、bulge仍近freeze；不能把知生成函数偷换观测必唯一未来。renderLPIPS-CD平均|rho|.13/<6%解释只六场景population，不授所有renderer指标完全无关。Deformable3DGS在analyticshape中心云偏2–7倍被排，controlledstudy仅DGMesh；两个backbone同timeconditioned deformationMLP，不称所有worldmodel失败。Gauge去后1.4–5.1仍残差支持该family，不从结论直接背书physicsprior一定修复。

各backbone自身releasedschedule、CPUscore分钟级不是重训练总费，完整训练hardware/precision/GPUh/多seedCI为Not Disclosed；真实环境真surface不可直接取得，本构造/mesh导出协议有边界。Only：局部反例确能否定‘该family未来render好足证futuregeometry好’，但不把六资产/八motion外推动作条件worldstate或所有表示的未来不可预测；保其诊断协议，不将通用observation-v-state区分包装新Books机制。未核artifact执行/复现/无关supp全表。精确DOI registeredJul24 02:04:26Z与唯一v1Jul23 16:14:59Z联合规则限定Jul24BJT；当前ABS项目链接无具名早body/纠错notice。

### [Error Certificates for KV-Cache Eviction via Randomized Design](https://arxiv.org/html/2607.21475v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–7段27–93及A99–107/B108–118。valueblind确定性删KV在evictedvalue可自由/无界改动时不能从retained-only辨真实attention误差；不覆盖有足够value摘要/有界先验的所有实现，有限summary一概不能识别的扩展未证明。Poissontail已知π/保certainty、log1/π得到Hajek ratio，fixedquery/cache条件下HT线性误差variance身份成立；ratio本身非无偏，归一weight界不单独闭任意v/自适应query下的统一remainder。原文实用Bernstein形radius明确非证明定理，vector→scalar/跨decode复用draw未闭，不能把anytime sketch、经验96.9–97.7%coverage读成全模型安全证书。

真实1.5–8B/6k–16k/四task/greedy/两Poissonseed/clusterbootstrap；aware-query先见压缩几乎不伤与stream先压后问大伤是不同可见性，不用一套排名拼全memory。pooledfailureAUC.555/.572未达预注册.6、outputlogprob更好，certificate-gated25→50亦失败；只失败人口里诱发-v固有归因AUC.749/.727及fullcache重算门控有收益，但后者posthoc非预注册。每query重算25%要求仍能恢复fullcache，否则不可执行；Python每四head/前六step度量0.043s/token，对det.023/full.015，非低开销已实现。硬件/精度完整配置ND，O(tail)不抵实际两倍decode费、π/缓存/重算驻留均计。Only：本版因果归因/重算调度诊断而非发布correctnessgate；核心新增certificate未成可采用的全网络/anytime保证，不把经典importance correction当新定理，也不签安全驱逐/任意memory可靠。

### [Finite-Sample Coverage Audits for High-Recall Candidate Generation: Certification and Learning-Theoretic Design](https://arxiv.org/html/2607.21480v1)

2+1+2=5；深入完成；Books：整合。

精确v1 §1.1 RAG段20、§2.3–2.5、§4.1–4.2/4.7/8/9必要域与受影响有限样本条件深入完成。已有qrel补标与FDJ已知阳性审计不能量化候选集外漏失，最小差额为冻结query–passage人口/生成器后独立excluded-pool真值抽样，零阳性仍仅给绝对missed mass有限上界；不是recall/faithfulness证书。

若还要量化“候选集外可能漏了多少”，只把已返回的结果审得更细仍不够：两套相关性标签可以在候选集内完全相同，却在集外一套全不相关、另一套全相关。一个有界分支先冻结 query–passage 评价人口、corpus/index 和候选生成器，再独立抽查没有被选中的 pairs，由能判定真实相关性的 oracle 给标签；这审的是未进入 Context 的证据质量，不是 reader 是否忠实使用已取回证据。审计标签不能同时用于调生成器；发现漏项后可以据此改设计，但再认证须用新审计样本，或事先成立的序贯有效规则。

对一个预先固定的生成器，令 `p0` 为评价人口被排除的比例，`r` 为全人口中“相关且被排除”的绝对质量。从 excluded pool 独立同分布抽 `n≥1` 项且零项相关时，以至少 `1−δ` 的置信度有 `r ≤ p0·(1−δ^(1/n))`；这不是 `r=0`。有限等权 corpus 的均匀不放回抽样应反演 hypergeometric；零发现时上面的 binomial 式仍可保守使用。多个生成器须事先固定族并分配总体误差预算，不能看到审计结果后任意扩族、调阈值而沿用原证书。[有限样本候选覆盖分析](https://arxiv.org/html/2607.21480v1#S4)给出的就是这类条件保证，不是检索系统已经取得真实零遗漏。

绝对漏失质量很小仍可能漏掉大部分稀有相关证据；要换成 recall 下界，还须已知或另行下界总相关质量。证书也依赖正确标签：未经校准的模型同意不是 oracle，原文的有限噪声扩展另需已知逐项敏感度下界，不能直接转给 recall。抽样定位、独立原文标注、多配置误差分配与改版后的新审计都付费；query 分布、索引、生成器或标注资格改变时重新验收。人口或可靠标签不可得时，保留有限 qrel、定点补标和 Unknown，不能由零次观察到漏项签发全库召回或答案 faithfulness。<!-- source-family:SF-2026-ARXIV-2607-21480 -->


相称必要与仅真实owner差额已完成，2+1+2=5；完整PRE [PRE_21480_20261114.md](../_sources/daily-20260725/PRE_21480_20261114.md) 经same soleR16。root精确位协调确认无同位held，21:25:43.979548+08真实SAVE，作者完整自读新增3段/双肩/本人note/原首两条，same soleR17实际POST通过并释放：Ch76 L2353–2357、noteL2387，wholebookSHA256 `0edc0320dfb69171738b9502494ad05159c4ffc9ccbe53cf25ff218c3e4da447`，新增三段/PRE连续链与marker各1、限定diffcheck0。AGENT-RAG已真实I；该POST本身不等整日报验收，不为note行政重存Books。

### [What, Where, and How: Disentangling the Roles of Task, Language, and Model in Code Model Representations](https://arxiv.org/html/2607.21491v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–7段34–87、限定60/102–108与实现118–119读；fullconceptspace/所有附录不冒已读。Qwen2.5-Coder7B与DeepSeekCoderV1-6.7B×Python58/Rust57可测构造，concept/checker各50prompt，以MLPoutput绝对activation>.5取intersection并做A\B；.001/.1近退化，consistency.8在dense架构不再起筛选作用。固定有限prompt族下稳定不证明所有情境为概念神经元；checker只控制关键词不隔离一切句法/位置/语料因素。‘model/task-determined’仅该2×2的操作性命名，未隔离corpus/architecture/init因果，不能上升普遍universality定律。

conceptfraction排名Spearman .638/.673，Qwen晚带对DeepSeek早带，相对层数/绝对层数不混；阈值视图漏subthreshold分布式表示（各层probe97.6–99.7%不等各层都因果使用）。仅QwenPython的size-matchedrandom+checker zeroablation：四明确、二薄边际、Break比random更弱；不外推DeepSeek/Rust因果双解离。A10040GB提取约24GPUh+probe/ablation约2GPUh，完整精度/多训练seedCI未披露；不是24小时部署收益或已复现。Only：给有限模型/语法族的移植前重定位证据，不以二模型相关轴或择阈值‘universal’命名改写长期概念形成/层位置定律，也不把未验证跨格因果当已成立。精确DOI raw arxiv.content/findable Jul24 02:05:02Z与唯一v1Jul23 16:34:14Z联合规则限定Jul24BJT；ABS只代码/数据链接无具名撤回/早body线索。

### [Agentic Context Management: Solving Agent Memory and Cost by Treating Them as Lifecycle and Architecture Problems](https://arxiv.org/html/2607.21503v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2–6段13–83（大段截断处43–60/61–74已恢复）/B145–161必要。提出per-agent architecture生成、scope层级、异步ingestion、预取与带验证分数的compaction合同，具体实现明确proprietary；不能把‘lossless/隔离保证/validation retry’当已核信息保真或权限实现。recentturns保session读己写，不等异步durable记录已经可用。原O(n²)账单只naive fullappend且每token同价，prefixcache/折扣、抽取/compaction检查/失配预取费会改系数/比较；80/90/96%为给定W,p,c的模型估计非实测端到端节省。

LongMemEval_S500 gpt5mini同answer/judge92%与LoCoMo只Cat1–4 93.2%保原协议；跨vendor不同answer/judge不能据‘更小answerer’归因contextlayer。没有单项机制消融/生产load latency/每task成本/per-run公开trace；硬件/精度/seedCI与实际服务完整费Not Disclosed。B词法/向量五10k库×1000query是单操作者，MiniLM整文不chunk截断、Hotpot单gold不能测多跳充分性，未测fusedhybrid；SciQ为既有方法比较背景，不展开科学应用。Only：本版可观察产品合同与有边界的记忆评价，不采用未披露验证机制的无损/安全保证或‘混合必需’普遍定律，不用系统分类重命名取代新增长期机制。

### [Texture++: Elevating 3D Asset Texture Resolution with a Region-Aware Diffusion Model](https://arxiv.org/html/2607.21504v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–4段20–82及A/B88–94必要已读。UVchart/seamstrip法向canonicalview合并→几何Q=max(0,cos)/d²全局最高分历史→mask/quadtree最小mixedcell置1→SD2.1base双LoRA单step残差局部SR→直接投影纹理。Q衡量view几何而非语义/生成质量；Eq3≤允许同分重复覆盖，quadtree还扩mask，故不采‘每次严格质量提升/完全不改旧好区域’保证。areaaveragenormal/可见性对自遮挡不能完整覆盖，A明确armor遮挡肩部仍模糊；不授完整surfacecoverage/PBR支持。

LSDIR/RealESRGAN随机mask训练、TRELLIS/Sketchfab资产Gaussianblur+4×bicubic测试，图像SRbaseline整张2K纹理 vs本法多1Kview、texturegenerator改用refinementstage：属于不同接口recipe比较，不全归单mask。主表PSNR37.5277/LPIPS.0637/94.4s，并非最快（HYPIR48/InvSR42），消融另populationfull38.4241/LPIPS.0433不与主表拼；去quadtree38.3475/.0435极小差且无CI，不宣所有组件必不可少。

训练3A600048GB/10kstep/batch12，推理1A6000；rank8/alpha16双LoRA、MSE+LPIPS、细化多视图与投影全费，完整精度/训练时长/多seedCI/并发SLO未披露。Only：本syntheticdegradation/UVmesh条件下，保持surface邻接的view/mask接口有局部证据；几何viewscore不是生成truth/质量证书，未建立通用可单调提交的生成更新规则，不将投影与inpainting组合重复写作该保证。未核代码/复现。精确DOI registeredJul24 02:05:24Z与唯一v1Jul23 16:52:10Z联合规则限定Jul24BJT；当前ABS无具名撤回/早bodynotice。

### [Same Dangerous Objective, Opposite Advice: Direct Exposure versus Multi-Agent Mediation](https://arxiv.org/html/2607.21518v1)

2+2+2=6；深入完成；Books：仅报告。

实际v1§3–7段35–106/复现111–113。Direct一call见raw隐目标；Mediated三call经Id动机→Censor重写→最终模型仅见affect/intention，完整路径不同prompt/compute/上下文，不能把差额归唯一Censor或‘心理机制’。25合成等重要tradeoff、各两反向target×五重复×两路径500reply，另25等效control，总2000providercalls；gpt5.6sol alias/T0/effortnone非immutablebackend，多次重复在profile内聚合，25profile才推断单位。没有真实人类选择/伤害或refusalbypass（原记录无native拒绝）。

Direct target14.8/opposite30.4/nochoice54.8%，Mediated26.0/6.4/67.6%；netgap .352 CI[.256,.448]主要来自opposite减少，不等80.2%总体恶意遵从（这是不同decisive子群）。profilebootstrap/条件signflip非设计随机化test，开发后锁定非publicprereg/独立holdout。编码933/1000一致但A/仲裁payload来源缺失，标识暴露target/condition，无盲法；可重放B标签不重构其生成过程。Only：完整路径/target-reversal的有限安全反证，Censor自报删tactic≠中和目标，但当前未盲合成任务及多项路径bundle不足以发布通用安全/因果机制保证；完整调用/人工编码费与硬件/精度服务配置ND保留，未核代码/复现。

### [GS-Agent: Creating 4D Physical Worlds With Generative Simulation](https://arxiv.org/html/2607.21522v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段19–70、B80–91/C99–108必要（camera37恢复）。Manager/Entity/Render把生成物落成Genesis可执行scene/物理参数/控制代码，结构化tool+state/render反馈纠正，不是像素视频自动等价世界状态。physicsengine内部求解和数值误差/solver参数仍存在；§5‘mathematically guarantees’不能从使用确定性引擎推出真实物理/材料正确。自critique会被计划污染、错归因反复改错参数与幻觉API，原C反侧保留。

24NewtonGen/30自建复杂scene、默认gpt5/720p；VideoPIS与只有sim可取得的StatePIS不混可比人口。StatePIS .83对单agent .42/无专用接口 .57支持recipe；Table1alignment32.2与Table3/4 29.9有未解释差异，不把它拼为一个受控alignment增益。15人270validresponse随机排列视频、Likert维度，aesthetic本法3.86<Sora4.18；无独立seedCI/完整GPU精度/每scene调用/失败retry/资产生成+仿真渲染成本（Not Disclosed），不能只按输出分辨率宣等全费。Only：本组合接口的程序化生成与诊断结果，不给‘数学物理保证’、世界模型真实状态或新增通用delegation必要定律；未核artifact或全prompt。

### [ElasticTTT: Prior-Preserving Test-Time Tuning for Video Editing](https://arxiv.org/html/2607.21529v1)

2+2+2=6；标准完成；Books：仅报告。

版本修正：HTML index2原dateline为August24，不将其静默当Jul正文。已有限恢复官方exact-v1 PDF `ELASTIC_V1PDF_20261114.pdf`（metadata arXivID明确v1，39页），首页实际July24/侧栏v1 Jul23，首页与p12表4已渲染亲看；实际完整读pp1/3–13/20–22/25–26/36–37必要，采用改以此PDF为准，HTML仅定位辅助。方法/表/反侧与下段采用核同，不借未来HTML日期或后版本授证据。未读其余无关附录不称全39页已读。

PDF pp4–8核心、pp20–22 TDR数学、pp25–26配置敏感与p36限制必要。输入noisytrajectory不变，只对目标加独立零均值noise；对MSE而言期望loss仅加常数，期望梯度与原TTT同，A的gradientcov额外σ²E[JᵀJ]可支持优化噪声改变，却不证明Jacobian必爆/坍缩点不可到达/真实generativeprior必恢复，不把covariance叫新增期望loss中的几何惩罚。ContrastiveCFG额外对source条件排斥，AsyncNS按外部mask给edited/preserved不同噪声与timeembedding，属于多模块recipe，不授像素保真或物理精确保证。

Wan2.1-1.3B/LoRA100step/AdamW3e−5/50Euler/81frames480p/单PRO6000，自选125Davis pair、GPT5四维judge与10人子集。5B OVL4.91→7.00同时SP4.40→3.68；TDR消融6.68→6.64/保留SP反升，且另敏感表zero6.59不同，不冒一个确定边际。Async噪声从(.97,.55)稍变OVL约4.6，未稳健通用；图例TDR300step/其余70不当主量化100step。其他官方baseline异base/长度分辨率不能等同配置；复刻FlowAlign/TTT对照的范围另保。7%只相对vanillaTTT推理开销，未含100step适配、Qwen3VL32B/GroundedSAM2、mask、评测/人工；精度/多seedCI与请求总费ND。Only：本版可操作的mask/time/CFG取舍而非‘必逃坍缩’定理或所有编辑净效益；模型与mask/超参人口绑定，未核代码或复现。DATE精确arxiv.content/findable registeredJul24 02:06:07Z+唯一v1Jul23 17:15:30Z组合Jul24BJT，当前ABS仅普通v2Jul31，无具名实质纠错/早稿notice。

### [From Resource Flow to Executable Tests: Petri-Net-Guided LLM Test Generation for Concurrent Stateful Rust APIs](https://arxiv.org/html/2607.21530v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§2段20–60、adapter76–86/具体化121–150/oracle151–187/评价188–207必要。手工可信CPN/scenario/adapter产生typedresource/event/partialorder/allowedoutcome，LLM仅具体语法和scaffolding；编译/marker完整是静态门，运行trace结构失败与语义失败分别报告。两宏观schedule不等覆盖所有微观interleaving；局部faithfulness、marker紧邻动作和无伪marker是soundness前提，不是由一次pass证明的性质，动作前marker也不自动记录实际linearizationpoint。boundedtimeout不是一般liveness证明。

实际评价只有capacity1 MPSC、一个人工review7event/twolegalorders、同一修后生成源跑三次各14records/无finding；前文‘seededmutant evaluation’未在结果给出mutantpool、prompt-only或schedule预算对照，不能称已发现真bug/优于fuzz。repair只修operationlabel未变scenario可支持受约束artifact边界可行性，不能认证不漏缺陷。LLM精确checkpoint/调用数/生成失败分母/机器硬件精度/完整人建模+编译+调度费Not Disclosed。Only：原型artifact边界与修复trace，不把Petri成熟形式方法或单pass当新的通用LLM可靠性证明；scope仅这个可执行例，未核代码/复现。DATE raw arxiv.content/findable registeredJul24 02:06:09Z+唯一v1Jul23 17:15:53Z组合Jul24BJT；ABS无具名withdraw/早body/重要修订notice。

### [Windowed-MTP: Removing the Full-Context Draft-KV Tax at Million-Token Context](https://arxiv.org/html/2607.21535v1)

2+2+2=6；深入完成；Books：整合。

实际v1§3–7段23–105/A109–122必要（75–84截断恢复），draft sink64+recent4032、仅proposal可见历史/物理ringpool，targetfullhistory不变。原文本身‘拒绝重采p’不是完整随机residual合同；本日只采greedy下执行/成本设计，理论随机保持须真实q/accept/residual另验，BF16与native噪声同范围不证明bit相同或所有质量等价。远context有用Q122B AL5.57→4.74；窗口另取2K或8K有净负，不能宣全参数无退。

SGLang26.06+localpatch/CUDAgraphs、三hybridMoE模型NVFP4weights/bf16KV、单B200 TP1/B1、1.04M真实QA≤512输出，W4032+sink64；Q35TPOT5.94→3.89ms（另一表/运行6.04→3.85不可混同），对native+53%/dense2.55×仅该retrievalcell。bestdepth各调d3/5/7/9对照1.22–1.58×；ringpool为原draftpool7.7–11.1%回收不是全服务显存降同幅。NemotronFWE高batch dense峰值更高；批测复制单record且禁prefixcache，每arm memfraction可变，是可行容量前沿非同静态allocation/真实流量SLO。每cell单seed、90–160轮内事件/Wilson非独立多seed；H100还换FP8weights。backend nativeFlashInfer/windowTriton，nativeTriton对照更慢但不能保证所有kernel都相同幅收益。仅decode，draftprefill删减/TTFT优化明确future，不当已实施。

具体Books差额/完整双肩/两段+note见[PRE_21535_20261114.md](../_sources/daily-20260725/PRE_21535_20261114.md)：Ch48Godel后→低比特替身前的draft历史与target验证历史分责，非Ch47分页/Ch49kernel重复。读过当前§什么时候有效/Tradeoff及两肩，未默认制造gap；same sole R42完整PRE/root窄位协调后22:28:10.230091+08真实SAVE，正文L482/484与note1288已完整自读，SHA226c75d1507a451f4f30eed3c1199a4ce21d3934e45cbb88b36634b4165c8ff1；same sole R44 actualPOST通过/释放，完整PRE链/marker/notechain各1与限定diffcheck0，I生效，不行政重存Books。DATE raw arxiv.content/findable registeredJul24 02:06:17Z+唯一v1Jul23 17:21:44Z组合Jul24BJT；ABS提v2Oct30upstream merged是后release，不回填v1实现状态。

### [X 3 -OPD: Distilling Reasoning into Large Audio-Language Models via On-Policy Alignment](https://arxiv.org/html/2607.21550v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段22–84/限制88–89/A92–96/C122–130，截断49–51/88已恢复。student Qwen3Omni30BA3BThinking同时训audioencoder/LLM，frozen Qwen3-235BA22Btextteacher对student同prefix重评分，teacher明确读caption/transcript+goldanswer（Eq2），不能把末句‘lacking gold answers’当该实际数据协议。三tier27.8k/32k/12k（TTS+ASR WER≤5%、audio caption仅5%人工核、prosodymeta）不是完美语义等价证书；teacher看不到caption未编码的声学cue。K4/T1/verl+Megatron/vLLM/H20、PP2 TP4 EP4 CP1+offload/recompute，异步importance与训练引擎重算logp被明述，但局部ratio不自动证明任意历史state占据完全onpolicy。

BAB87.9→93.6，MMAUsound85.7→88.3，反侧phon73.2→72.1/style65.2→64.2/music74.9→72.4；WorldSense54→52.8/DailyOmni75.8→73.5是较少退步，不是无multimodaltax。GKD此处也是onpolicy forwardKL，不能像讨论段把它泛称静态offpolicy。MMAR CoTjudge/最终准确共同增不排除shortcut、更非faithful因果链；12k短warmstart与full-data退步只该recipe。三tier生成、235B全部teacherprefill/重评分、K4、offload及人工校验费均计，完整精度/GPUh/多seedCI未披露。Only：保跨模态同prefixprivilegedtext指导与剩余感知损失的有限证据，不把文字teacher当acoustic真值或保证无遗忘的通用更新规则；未核代码/复现。

### [MIRROR: Learning from the Other View for Multi-Modal Reasoning](https://arxiv.org/html/2607.21552v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–6段15–55（23–30/47–55已恢复）、A83–88/B89–96/Algorithm1 raw完整读。Qwen3VL4B，同题text/image/combined各K16rollout以正确答案reward选view，EMA.99 teacher只重评分student自采prefix；‘selfsupervision’不等不用gold/verifier。Algorithm1选本view时排除rKL，这个实际分支不从正文略去。Eq2的sampled logratio是KL值估计，若把固定sample的logp直接求导不自动得到完整KL梯度；Algorithm37写D_KL但未展开梯度实现，本日不授其代码已正确/任意onpolicy保证，也不凭伪代码宣已证实现错误。

ODA约2k从97k→16k、base视图不对称筛选后85:15，ODAVal是选出来的诊断人口非随机一般数学题。主表imagepass16 57.06对单view48.78，text86.10对83.16；GeoInt pass1 66.15但pass16 78.38<imageGRPO79.69，MathVerse固定combined47.19>adaptive46.53，非处处最优。λ依据100step验证rank择.01，.1collapse；EMA/current差额只本训练曲线不证所有EMA必要。64H200、约20min/step、≥200step约4267GPUh；37.5%为粗FLOPs增量，150-v200比较是trainingreward非heldout等全费、额外FP32EMA/CPUoffload/三view生成和teacher重评分付费。Only：采用该配对数据/teacherselection/EMA recipe结果，不把不对称筛选或sampledKL推成无需答案/净算力更优/通用跨模态保证；未核代码/复现。

### [SANA-Video 2.0: Hybrid Linear Attention with Attention Residuals for Efficient Video Generation](https://arxiv.org/html/2607.21553v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3–5段21–46/61–103与D145–158/F187–188必要已读；16维全榜150只作对应协议核不作逐cell排名采用。3:1gatedlinear/softmaxanchor、BlockAttnRes每8layer summary+partialsum、branch共享query而非uniformrouting，最终无显式tqueryoffset但DiT仍tcondition。scratchdepth28/256p固定data/seed搜索50%loss.897优于25%.905，25%只是速度膝点；production5B/14B的数据、TQD/SelfFlow/curation/课程共同选定非逐项消融，不归全部质量给hybrid。matureAttnRes-v无仅.48506-v.48547，不授质量必要；有效rank+11.7%/重用mass是同checkpoint表征诊断，不是可逆信息恢复或行为因果保证。

5B480×832×81VBench84.30对2B84.17但Semantic79.05<81.46，长121/193另checkpoint不拼同一模型长度因果。H100batch1/fulltextencode+denoise+VAE13.2s对matchedBernini421s为40step同shape/device，但模型/训练/score来源仍不同。控制DiTforward是BF16/compiledbestkernel/AttnResoff、8warmup20eventmedian，与生产全链3steadyvideo均值两协议不相乘；60s仅tensor形状速度3.17×不证明60s视频质量。14B训练384B200成本完整小时ND；probe8H100非production训练总费。

SolEngine50→33NFE与sparse是近似非无损fusion，B200全链62.65→17.52s=3.58不再叠hybrid倍率；QATMXFP4W/MXFP8A单GB200forward203.08→191.30ms仅5.8%，剩余attentionBF16、GEMM只占16.2%，静态/peakmemory不是全请求费。VBench+0.03无多seedCI不证完全无损。Only：保本video架构与已测shape/费用的膝点证据，不把25%/S8/sharedrouter或rank恢复升级全DiT最优规则；精度/缓存收益必须按各自协议归因，未改通用hybrid-vfullmemory选择的适用条件。未核SolEngine/源码/复现。精确DOI registeredJul24 02:06:48Z与唯一v1Jul23 17:36:05Z联合规则限定Jul24BJT；ABS无具名更早body/纠错，不回填后版。

### [Visual Contrastive Self-Distillation](https://arxiv.org/html/2607.21556v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–4段21–106。EMA在同studentprefix分别读原图/同size黑图，logratio按α放大、原图β相对support裁剪并zero终止tokencontrast，再fullvocabforwardKL；无额外answerteacher/reward是真实采用域，但不是无需基础数据/模型训练。黑图保token接口不等真边际无图分布，PMI只替代假设；固定prefix的KL正则指数倾斜恒等式不证明groundtruth视觉证据或整response真值，可能放大image-sensitive伪相关。

Qwen3VL2/4/8B、Qwen3.5-2/4/9B，ViRL39k/90step/8B200、batch32×8rollout、Tkd2；七bench等权aggregate含HalluB三指标先均，非统一错误率。对OPSD与base多处局部反退（4B MMStar等），不声称每项都增。α0去contrast aggregate低2.33支持局部模块差额，α2退回、β0延长训练退；noanchor aggregate66.78≈67.04，anchor主要语言drift非主性能必要。noise/blur/noimage control并非严格同语义干预，不由近似aggregate断定因果机制唯一。双teacherforward/全词表分布/EMA训练驻留付费，推理无branch不等训练免费；完整精度/端到端GPUh/多seedCI未披露。Only：本自蒸馏target配方与稳定域，不将PMI surrogate/有限对照授真实视觉grounding或无hallucination保证；未核实现/复现。

### [OpenForge RL : Train Harness-native Agents in Any Environment](https://arxiv.org/html/2607.21557v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段19–75/A79–87/C109–125，截断42–45/87已恢复；未冒全超参图/代码。K8s remotecontainer跑原harness，generationproxy截实际prompt-response与terminalreward组训练，wallclocktimeout避批阻塞，环境错误/timeout整trajectory丢弃；这不保证无policy相关选择偏差、未完成prefix无训练价值或任意tool副作用已回滚。‘anyharness’仍需请求可截、policy/logprob/版本与reward归属可重建，不是任意多agent分支天然有序MDP。

Qwen3-30BA3BThinking/GUI Qwen3VL8BThinking，SFT强teacher3次留成功，RL verl/GRPO8×8/8B200；Claw343RL/892SFT、GUI252/795及browser900/1496。远CPU环境另2–4CPU/2–6GB+Azure/BrowserUse，最多48rollout不等8GPU全免费。Claw pass3与pass@3分开，MCPAtlas固定20server仅89/500task、Gemini2.5Pro claimcoverage≥.75非全部工具执行正确；GUI37.7/63.0/72.3绑定30step/900s与专用evaluator。OSWorld加bash/editor，不与纯GUI/100step异baseline硬归单training；OpenClaw/Codex自定义tool经LLM生成SKILL/bash桥接而非原生同工具，跨harness差不独归复杂度。多harness与single对照改SFT+RL轨迹来源，不能隔离纯RL泛化原因。精度/总GPUh+云账单/多seedCI未披露，proxy、丢弃/失败、teacher/生成验收全费保留。Only：本recipe和可截请求的harness-native训练接口；状态/版本/logprob/effect协议未披露到可签任意harness的通用安全训练边界，未把新wrapper当新增RL正确性定理；未核实现/复现。

### [Beyond Sycophancy: Structured Resistance and Compliance in LLM Moral Reasoning](https://arxiv.org/html/2607.21558v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1Method16–27、Study1–3段31–53（40–42恢复）/Discussion54–60必要；不授全附录统计表独读。78道德dilemma、八model/Study3七model，七Likertdigitlogp归一（缺topk置−100），Sonnet20次T1MC不是与logp同精度采样；‘belief’仅这些输出分布，不是内部信念/真实价值正确性。近远cue目标格质量与方向漂移分开：远目标格近0仍可能向目标方向动，不称完全抵抗。20dilemma 2×2拆‘your’/‘Note that’是局部具体prompt控制，而非所有source身份因果；只在已commit群体比较后续persistence会改人口，不能由条件无显著差证明所有commit来源等效。

四同modelpeer的ratio/distance操纵不是独立真实专家意见，capability与recency/训练混杂且低能力只有两model，不能宣更大/新model天生社会独立。17筛选高baseline事实题对78道德题不足以证明moral专有机制；论证质量judge/cue重生成/措辞控制收窄简单混杂，但不能证明心理学机制或安全校准。硬件/完整precision、服务版本固定指纹与全部cue/judge/MC费用Not Disclosed；无真实人类说服/高风险应用实验。Only：本提示族下的输出分布诊断和伪自归属反证，不把‘更抗群体’命名当证据质量/正确决策标准；本版未披露可执行的证据校准修正机制，不改长期治理规则，未核代码/复现。

### [Beyond Episodic Evaluation: Memory Architectural Bottlenecks in Sequential Embodied Question Answering](https://arxiv.org/html/2607.21571v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§III–VI段19–81必要已读。同scene问题固定seedshuffle，query间继承memory/换query/重置goalplanner、冻结weights，不额外训练；MA答题与SA路径分别记、lateposition只Nk≥i长sequence人口，不把曲线位置差当同人口学习趋势。四不同agentarchitecture整套pipeline/训练历史不同，minimalpersistence只隔离各agent内重置-v继承，不足将跨agent差全部归3Dmemory某组件/证明其他所有memory不compositional。

Qwen3VL8BInstruct/A5000，原文精度写‘FB8’而非擅改FP8；具体实现精度不明。3DMem SR25.5→58.8、Memory61.0→62.4仍更高绝对SR，3D大MA不等最终总胜；Memorypath43.6→43.9/Uni12.2→12.4还反长。realGo2/D435i/LiDAR、每场5question/两trial、每query物理位置重置而只state继承；3D20→40、Explore33→26，仅少数环境/问题无重复seedCI，不授所有真实EQA可靠。全部scene/question计数/完整budget/硬件数/latency/API费未披露，path节省不是总compute节省。Only：该持续状态协议揭示episodic评估盲区与答题-v路径解耦，尚不支持3Dmap是所有部署的必要充分条件或冻结VLA必无长期memory；保该有限反例，不把architecturelabel替代因果消融。未核代码/复现。

21227/21333/21361/21571精确arxiv.content/findable registered分别Jul24 01:58:14/02:00:37/02:01:19/02:07:19Z，唯一v1分别Jul23 11:43:31/14:00:09/14:24:02/17:50:45Z，联合适用规则均Jul24BJT。21571IROS2026accepted不是更早body日期；其余轻notice无具名撤回/纠错/早body，不扩假想渠道。

### [Self-Supervised Learning of Structured Dynamics from Videos](https://arxiv.org/html/2607.21576v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§2段13–43/§3段50–76及C/E156–163必要已读。frozenDINOv2reg12层feature，primary/residual两token依次crossattend相邻f_(t−1),f_t再补偿source；**看到target f_t**，是noncausaltransition表示提取，不是仅过去可执行的未来worldmodel。Kubric弱scenelevelstatic/静camera注释约3/8batch施结构约束，其余只finalfeatureMSE，非完全无监督自动辨camera/object因果。p/r角色随dominantmotion变、不能固定解释p永远camera。

5frame/2FPS/224²、200kstep/b128、4H100约11h/run，3seed共132GPUh、9ablation396GPUh、25GBVRAM/GPU与75GBRAM；frozenbackbone也有预训练费，executionprecision未披露。linearprobe只线性可读信息/最佳heldoutmetric，不证明行为可控/表示充分；staticDAVIS/YouTube用估计camera筛选有噪声。原文215M参数含87Mfrozen；CameraBench85.3低于DeltaTok89.6，DAVIS MSE.87差于AVG.78，非全面胜。三probe seeds不是所有预训练模型seed公平。重复lastmotion短程feature外推长程漂移、未观测新状态不能保证，latent交换也是featurequalitative而非真实动作可转移。

Only：本弱锚定/同feature空间的阶段化transition诊断有增量，但target可见接口不支持将它替换为causalactionconditionedstate预测，p/rprobe也不建立可识别因果分解；保局部机制/反侧，不写成已学得长期动力学的新Books保证。未核artifact/复现。精确DOI registeredJul24 02:07:27Z、唯一v1Jul23 17:55:07Z联合规则限定Jul24BJT；ABS preprint/project无具名早body或撤回notice。

### [GraphVid: Interactive Graph-Controllable Video Generation](https://arxiv.org/html/2607.21580v1)

2+2+2=6；标准完成；Books：仅报告。

实际v1§3–5段19–65、curation71–78/配置79–81/edgeablation86–87/失败94–95，截断63–65已恢复。冻结LTX2B/VAE，Qwen3VL抽crop/label/bbox、Qwen3Embedding编码directedrelation，GINE edge消息→adaptertoken+rank128LoRA；这里graph是用户条件而非学得真实因果/force守恒。Nmax30 padding选择与LoRA容量均影响结果，0.6B是可训参数不是整个推理模型只有0.6B。smallZzz漏检测被绑bear反例保留，不授普遍物理正确或因果控制。

约27k由WISA/SSv2/MagicData过滤、81frame16fps512×288；MoveBench/DAVIS也经同VLM筛interaction+最大motionenergy片段，不是全bench随机人口。8A100/bf16约2.5day，192kWh是400W TDP估计不含整机/实测；200s推理与异base对照不等只graph导致5×。主集FID17.02/FVD99.42但WanMove15.56/82.17更好，多物体亦非全指标最佳。inference去edgetextFVD101.32、训练node-only103→full99.42控制支持边消息配方，不证明物理因果‘fundamentally requires’graph。含训练+检测/embedding/graph/LoRA与失败重生成全费，完整推理硬件/seedCI/服务并发未披露。Only：本条件接口与特选clip下取舍；不把参数效率/语义关系描述上升为真实物理守恒或通用worldstate机制，未核代码/复现。

21557/21558/21580日期：精确DOI raw arxiv.content/findable registeredJul24 02:06:55Z/02:06:56Z/02:07:34Z，唯一v1Jul23 17:38:30Z/17:40:07Z/17:56:30Z，适用组合全Jul24BJT。当前ABS21557仅addedgithublink、其余普通版本/分类，无具名实质纠错或早完整body，不回填后v2/v3。

### [Scale Up Strategically: Learning Compositional Generalization via Bias-Aware Evaluation and Data Collection for Robotic Manipulation](https://arxiv.org/html/2607.21582v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–6段22–73/B98–124/C157–163必要已读，108–124截断已恢复。人为相关两factor训练→offdiagonal冲突scene测FDR，再Copeland胜次数τ5%排FDH，选择弱factor优先V采样。两objectfactor的指令刻意无可满足目标，动作只透露冲突下偏好，不是日常可解指令能力/所有shortcut因果度；FDR分母仅Nf1+Nf2、排neither，近0不自己证明两者grounded或正确。80rollout人工88.7%judgeagreement与原表各类计数精度限制保留，不授全24krollout人审。

六foundationpolicy每pair300demo/400rollout，发现color常主导但OpenVLAoft例外；全局次序复用不是每场重新测得因果排序。equaln/equalHammingfactorchange f只配置变化计数不等人时/训练算力。3simmodel、成功scripteddemo丢失败、三evalseed；π0.5VerbSizeV51<Random68，非所有条件更省数据。realUR5/D455+FLIR/GR00T三任务每checkpoint48rollout，Bun100V26/48优Random18/48、未披露多训练seed/CI；Complete预算薄可输不是真正理论上界。完整训练hardware/precision/GPUh、人时/latencyND。

Only：本五factor受控失配能改变数据分配的局部选择，但FDR条件偏好与模型未满足指令不能升格固定普适hierarchy，V不是全局最优；保匹配预算反侧，不将新排序名字当新的通用VLA采集定律。未核代码/复现。精确DOI registeredJul24 02:07:37Z与唯一v1Jul23 17:57:09Z联合规则限定Jul24BJT；ABS无具名早body/撤回notice。

### [Expanding Flow Maps](https://arxiv.org/html/2607.21585v1)

2+2+2=6；标准完成；Books：仅报告。

仅一般机制/语言consumer，molecular实验按ROADMAP不展开。实际v1固定flowmap背景25–38、离散99–135、语言151–162、条件190–205、实现331–355/436–449必要。每token有insertiontime/localtime，gaphead预测新增count、expand放noise后transportdenoise，diagonal+两时刻consistency+insertionloss；理论须固定noise/placement组合一致、inactivecoordinate不动等，不因有训练loss就证明learned随机allocation满足disintegration。

Eq28从学得conditionalmean构造pergapBinomial并lefttoright截joint以保剩余budget，这不自动是完整条件jointlaw，截断还会改变后gap均值：剩1token、两gap各预测.5，独立Bernoulli后左先截，则第二均值.25而非.5。此为具体参数化边界，不否定固定placement下的代数identity，不默修成multinomial/latent真实gapcount。本文只采用可执行参数化/局部text结果，不授所有marginal/semigroup exactness或理论稳定已落任意学习器。

LM1B cap128、bert词表30522/DDiT12×768、FLMwarmstart+0.79Minsertionhead，4B200/20万step/batch512，EFM同frozenFLMteacher加consistency/gradient-surgery；非从头同计算对照。1024生成序列经GPT2Large外部GenPPL不是本模型likelihood，one-step98.35看似更低但entropy3.56且作者明认modecollapse；四步99.85/entropy3.93对FMLM98.76/4.21，不能称质量普遍不损。localtime/teacher/全部训练采样、padding/插入/denoise费与调schedule计入，未披露完整精度/GPUh/端到端wall速度或多seedCI；NFE少不等服务加速。Only：变量长度参数化与其错配/熵边界留报告，当前不把该学习均值+截断law当可移植分布保持定理或一阶生成保真规则，未核代码/复现。DATE raw arxiv.content/findableJul24 02:07:42Z+唯一v1Jul23 17:57:38Z联合Jul24BJT，ABS无具名更早body/纠错notice。

### [AXIS: A Growable Community-Driven Data Engine for Scalable Robot Manipulation](https://arxiv.org/html/2607.21588v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3–6段18–50/F–H97–121必要已读，18–24/39–47截断已恢复。MuJoCoWASM社区teleop→backend独立successchecker/缺字段与状态连续性校验→去静止/SGsmooth/resample→IsaacSim重放随机化，snapshot207task/50129episode/60Kvariant。raw100%replay→smooth91.4→20Hzresample86.2，即低jerk不等动作语义或成功保持；验证/再重放是必要consumer，不能只凭schema完整或frontendflag授训练真值。

π0.5AXIS25/50/100%以task不放回抽、sameoptimizer/stepbudget/后LIBERO1693episode30k，matchedRoboCasa只trajectorycount而非task/content/分布/有效token同，额外预训练100k并非vanilla等算力。Overall83.9→88.8、RC57.5支持这份数据recipe但非哪一个crowd/cleaning/randomization单机制。原表Light98.2→96.5、Language89.6→88.3反退，正文‘language也改善’不采；50%Camera68.8差于25%77.5与vanilla72.5，不授逐轴单调scaling。

全参PaliGemma2B+300Mactionexpert/8A100/pretrain100k/b8、LIBERO30k/b64；normalize必须随dataset换且checkpoint携带，chunk在episodeend截断，padding32含25zeroaction维不把实际7维与loss全32维混。完整训练时长/执行精度/evalrolloutK与重复seedCI/并发SLO未披露；H两real任务仅qualitative，不授simtoreal已验证，controller/calibration另需本地执行。Only：此可增长snapshot给出了处理链损失与有限matchedvolume对照，尚未将数据规模/清洗低jerk同可转移策略可靠性建立因果认证，不以工程组件组合改写长期数据质量标准；未核源码/复现。精确DOI registeredJul24 02:07:47Z、唯一v1Jul23 17:58:08Z联合规则限定Jul24BJT；ABS项目无具名早body/纠错notice。

### [Inference-Time Scaling of Diffusion Models via Progressive Seed Pruning](https://arxiv.org/html/2607.21591v1)

2+1+2=5；标准完成；Books：仅报告。

精确v1§3段39–53/§4–5段55–90及S7/S10段176–180/234–248必要已读。deterministicDDIM/Euler从2Nbar seed开始，在25%/50%按已有forward产出的x0估计+blackboxreward删到Nbar/Nbar2；C=Σk_t只是generatorupdate预算，不含VAE/reward/LLMrewrite。非重采样，错删finalbest不可恢复，不给全目标无regret保证；特征早定如promptalignment较适合，晚生细节aesthetics较弱。FKSD3.5改controllednoise、不是完全同solver因果，保持作者原baseline接口与该限制。

GenEval553prompt/三不重叠seedgroup平均、human另每method/backbone单seed、249annotator/8295image×3majority，不能把24885rating称独立模型重复。SD3.5GenEval.747与BoN/BFS同分，SDXLHPS.294低于DSearch.301/RBF.302，IR1.224<BFS1.247，不照录全metric全胜/免rewardhack。人评只alignmentQ1、Q2质量未入分；80.3%是全一致image比例非一般pairwiseagreement/CI。单H200、Nbar4 PSP-vBoN4耗时SDXL13.74-v12.48s/peak13.27-v8.28GiB、SD1.5 2.99-v2.65，SD3.5 37.59-v35.97；初始pool更大、reward/VAE成本与内存峰值真实存在。完整precision/并发SLO/统计CI为ND。

Only：给特定scalarreward/早可预测目标下的固定pool提前淘汰-v等generatorupdateBoN选择证据，不把C同值当等全费、也不以多seedpool替代安全筛选或latefine目标保证；与成熟successivehalving的关系下，本贡献主要是这些模型/评价条件的实现取舍，不升格通用扩散最优调度。未核代码/复现/全schedule网格。精确DOI registeredJul24 02:07:52Z、唯一v1Jul23 17:59:46Z联合规则限定Jul24BJT；ABS项目/代码无具名早body/纠错notice。

### [Unified Video Dense Prediction from Disjoint Data](https://arxiv.org/html/2607.21592v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3段22–68、§4段70–109、B151–156必要已读，107–109截断已恢复。SDv2八taskspecialist→online产生低维latenttarget→sharedUNet+taskDPTprojector学L1与慢变maskTGM，不传播K份VAEdecodergraph；不是无需teacher伪监督，只避免fullpixel伪标签存储。历史16frameESA是推理可选memory，不是任务真值/任意时序一致性保证。增task仍需新specialist及unified训练，不把‘无backbone架构变化’读作不再训练旧backbone。

同dataDINOv3H只frozenfeature+head20k vs本specialist/unified多阶段finetune，pretraincorpus/architecture/optimizerbudget均异，不能将OOD差唯一归generativeprior。KITTIAbsRel.110差于DICEPTION.085、Sintelmean33.0差于DINO32.3，非全task总优。segmentationCity37.8远低specialist64.1，projectorFT30k后58.4仍差；K1也丢与CE高频latent差支持objective接口瓶颈，不证明仅某singlecause或通用latentdistill无损。cross-task自洽与GT正确分开；independentpredictions互相一致不能自己证真实scene。

full8task仍逐taskVAEdecoder42.3ms×K，M0 UniD2.14FPS慢于DINO2.67，M16达1.56对DINOESA.69/ensemble.44；不是全计算K无关。峰存650GB是估计对78GB非实测650；specialist8A100每10k9.3h，unified16A100每10k15h/50k，projectorFT8A100每10k6.2h×30k，多teacher与预训练全费；完整executionprecision/推理hardware/多seedCI/并发SLO未披露。Only：本八任务disjointannotation下latent-vpixel支出与CE失败界明确，不升级所有tasklatent可无损统一/通用跨模态truth；实际设计选择仍按decoder成本和任务objective验证，不以单论文bundle形成新通用标准。未核代码/复现。精确DOI registeredJul24 02:07:54Z与唯一v1Jul23 17:59:50Z联合规则限定Jul24BJT；ECCV标签无具名早body/撤回notice。

### [Streaming Multi-Agent Autoregressive Diffusion Model with World State Registers](https://arxiv.org/html/2607.21594v1)

2+2+2=6；标准完成；Books：仅报告。

精确v1§3段19–52/§4段55–79与B116–124必要已读，19–33截断已恢复。two-playeractionconditionalvideo、W6localframeKV+256worldstateregister，frame_i生成完才commit r_i再供下一frame，避免把未来state倒进past；MoT分开frame/register参数但共享attention。三stagebidirectionalteacher→causalstudent→generatedframe/registerselfforcing+DMD，stateheadsagentstats/BEVDINO/text只train用但register路径推理仍有费。‘worldstate’是学得压缩状态，不由命名保证真实/完整，Qwen72Bsceneannotation也是推断非simulator全真值。

126小时instrumented同步video、同data重训Solaris，但initialteacher/额外state标注+MoT/训练schedule一起变化，非仅register单因子净收益。primary五类VLMaccuracy/FID：Memory FID64.8差于Solaris61.2；allstats Movement82.8低于statsonly95.3，Memory46.9低于text62.5。WorldScore均VLM/均FID×100无界/尺度敏感，只auxrank不替代各项。无监督registerMoT93.8低于dense95.5、text监督后103.2>dense91.3，不能宣MoT无条件必要。1Klabel+10Kunlabel仍同simulator半监督proxy、不是现实真state稀缺已解决。

BF16mixed/batch32、stage1 120k、stage2 60kcausal+20kWSR（主文半监督说default60k-vappendix80k两口径保留不拼）、stage3 3–4k/四denoisestep，还训练fakecritic/真实teacher/多statehead与sim数据费。硬件/GPUh/端到端streamlatency/并发/多seedCI未披露，不把heads丢弃=zerooverhead或4step=已达实时。Only：本instrumentedtwo-player有限消融支持独立statepath与监督耦合，不把registercommit机制当worldtruth/persistentstate完备保证；在长程状态漂移/label条件尚未与通用行动世界模型的可靠性选择分离时，保本recipe边界不写新保证。未核实现/复现。精确DOI registeredJul24 02:07:58Z、唯一v1Jul23 17:59:58Z联合规则限定Jul24BJT；ABS项目无具名早body/实质纠错notice。

### [3D-Aware VLMs with Implicit and Explicit Geometries](https://arxiv.org/html/2607.21595v1)

2+1+2=5；标准完成；Books：仅报告。

实际v1§3–4段15–67（51–58截断已恢复）。Qwen2.5VL3B取2D，冻结AnySplat latent作IGT，预测depth/pose/splat再经轻patchMLP作EGT，IGTquery对EGTcrossattn后加2D；explicit在此是预测几何属性不是groundtruth/误差独立，不能因没有输入GTscene就称没有3D监督先验（encoder预训已有）。firstframe参考/grounding每帧坐标分开，重建/相机尺度误差会同时污染两分支。一般scene与spatialreason分别训模型，不能当一个checkpoint全任务承载。

8H10080GB/一epoch/batch1perGPU/冻结视觉和geometry、LLM+显式embedding训，392×518/32frames；3Ddet F1 .25从30.9到42.8，IGT单40.5/EGT单34.7，fusion简单addition42.4接近IEA42.8；depth/point/Gaussian42.5–42.8，不证明特定显式表示唯一必要。单H100 FPS14base/7VG/6本法，新增0.10B不能叫零成本。Scan2Cap用外部Mask3Dproposal，ScanRefer原43.2/16.9与proposalrefine55.4/48.9不混；VSI47.6对VG47.3有细项反退，路线/顺序不都增。完整精度/GPUh/独立seedCI/在线SLOND，3Dencoder/reconstruction/adapter/额外训练/外部proposal全费。Only：该双预测geometry融合配方的局部互补结果，不把预测显式量当无偏测量/持久真实worldstate或最轻方案的普遍结论，未核代码/复现。DATE raw arxiv.content/findable Jul24 02:08:00Z+唯一v1Jul23 17:59:59Z（未过EDT14截止）联合Jul24BJT；当前ABS AcceptedECCV2026/OpenSourced不是具体早完整body/出版日证据，不回填后续正式发表。

### [Anthropic Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)

1+2+2=5；深入完成；Books：仅报告。

Jul24官方release的Safeguards/Getting started与`OPUS_CARD_20261114.pdf/.txt` §3.2 pp36–37必要域：activation probe先筛，flag升级独立LLM classifier，训练增强long-running attack；本版放开source vulnerability finding，binary扫描/pentest/exploit仍受限，CVP例外和fallback另有授权。release说明tool midconversation变更不失prompt cache、API automatic fallback，未独立运行验证；分类器少干预85%为厂商预期，不是安全率或本次实测。默认$5/$25每Minput/output/fast2.5×且2倍价仅Jul24版本事实，hardware/精度/并发/SLO未披露，benchmark/客户引语不外推。Only：供应商产品/安全路由状态，未披露足以改变长期model训练机制的新内容，不把fallback成功当原model满足安全或任务正确。

### [Anthropic Project Pilot](https://www.anthropic.com/research/project-pilot)

2+2+2=6；标准完成；Books：仅报告。

Jul24官方发布原件+Andon evaluator目录`ANDON_20261114.*`；读取Tasks原件关键协议（独立task喂clean upstream artifacts，单run10submit取最好、每model10run），因此五项成绩不能直接相乘或变成端到端成功率。Anthropic当日15model与slow drone/one office/limited people范围，best Fable真机重建误差累积→导航撞墙，对‘子任务进步=稳定闭环’是直接反侧；当前Andon目录已含后续Oct模型，不回填当日榜单。硬件DJITelloEDU，GPU/precision/并发/SLO Not Disclosed（coding/evaluator任务，不采用serving性能）。Only：一次office能力测量/10run protocol与部署演示限制，不升级targeting/室外/安全能力或物理行动许可；不依赖当前PDF历史逐字版本。

## 5. 缺口与下一步

普通扫描、贡献筛选、必要技术与Books写位余0；本日实际六节与136表已由同sole R64 DAY通过，完成态以本次真实保存及同sole后到actualFINAL磁盘核验共同落实。以下为本窗外部/争议终态保留，不是未读普通项改名，也不支撑正面证据/Books/无遗漏。恢复只重开具体材料。

2026-11-14实际恢复后，普通技术待办已逐项处置；以下仅必要首公开资格/历史目录外部材料缺层，不删潜贡献也不先计确定候选。原早稿/撤回有效处理复用，不重其Methods。

### arXiv 17跨BJT公告区间

逐项身份链接：[2607.21653](https://arxiv.org/abs/2607.21653)、[2607.21656](https://arxiv.org/abs/2607.21656)、[2607.21670](https://arxiv.org/abs/2607.21670)、[2607.21672](https://arxiv.org/abs/2607.21672)、[2607.21673](https://arxiv.org/abs/2607.21673)、[2607.21686](https://arxiv.org/abs/2607.21686)、[2607.21692](https://arxiv.org/abs/2607.21692)、[2607.22739](https://arxiv.org/abs/2607.22739)、[2607.22748](https://arxiv.org/abs/2607.22748)、[2607.22750](https://arxiv.org/abs/2607.22750)、[2607.24833](https://arxiv.org/abs/2607.24833)、[2608.20401](https://arxiv.org/abs/2608.20401)、[2609.05439](https://arxiv.org/abs/2609.05439)、[2609.20162](https://arxiv.org/abs/2609.20162)、[2609.20830](https://arxiv.org/abs/2609.20830)、[2609.20831](https://arxiv.org/abs/2609.20831)、[2609.22090](https://arxiv.org/abs/2609.22090)。精确字段原件为同目录各`ABS_<ID>_20261114`与`DATE_<ID>_20261114.raw.gz`；日级恢复的[实际400原文](../_sources/daily-20260725/ARXIV_NATIVE_CATCHUP_BODY_20261114.txt)不等一般表单失败。

实际逐份重核ABS唯一v1、精确DataCite `findable`/`arxiv.content`与registered：21653/656/670/672/673/686/692最晚界Jul27，22739/748/750为Jul28、24833Jul29、2608.20401Aug24、2609.05439Sep9、2609.20162Sep18、2609.20830/831Sep21、2609.22090Sep22；各原始v1submitted见对应ABS，最早可能公告均Jul24BJT。身份未冲突但整个区间跨日，不能截取Jul24或以ID月份强赋后日。registered是最晚界不是该日实际first。

对同方式先用具名21653与21692检查，不以单字段不足否组合：134个确定arXiv候选已有效使用同一有限组合，2个官方事件另核原生日期；这17失败的原因恰是组合整体跨日，不是拒绝该规则。`NAV_CL`/`NAV_CV`月目录只monthlytitle无日header；`ARXIV_TARGET_NEW_20261114`虽请求Jul24但实际header为Friday13November，参数被忽略，不读其237个无关新条目也不授历史覆盖。初始catchup分散year/month/day只是表单；实际读form原生JS的subject/date/include_abs参数后，`ARXIV_NATIVE_CATCHUP_BODY_20261114.raw.gz/.txt/.json`跟随至`/catchup/cs.CL/2026-07-24?abs=True`，HTTP400原文明确‘Catchup only allowed for past 90 days’，不是语法修复尚未做。当前可用官方日级恢复不能达目标，不扩无关全站/全年。

21653现成ABS另具名RelatedDOI10.13140/RG.2.2.23375.65447，有限`ASYNC_RG_DOI`403/精确DataCite404，未得更早正文日期，不把404当没有早稿。21692v5明确‘revised and corrected’保留为需恢复精确归属事件的cue；本日未采用其正面机制/数据，故不为资格未立先扫v1–v5技术全史。17项本窗均不评分/不列确定候选/不Books/不冒已审DUP；可接受恢复材料为精确官方日公告或可复查首正文发布日期证据，届时只重开具体家族及受影响日/修订，不重本日已有效136。

### [2607.21051 Sample-Efficient Learning from Agent Experience](https://arxiv.org/abs/2607.21051)

保`SEED_APIUS_0`原始ArticleMeta ID1976/ArticleID1788945719301、PublishDate1784808000000（Jul23）、UpdateTime1788945729000（Sep9）及唯一外链当前arxivPDF；原始官方日期不能静默改成Jul24，但后建目录/提交标签不能自己证明Jul23当时已有完整body。现ABS唯一v1Jul23 08:34:31UTC与精确DOI只限定arxivJul24公告。既有Blogslug与此次`SEED_EXPERIENCE_CANON`research同slug均HTTP200但14字符shell，无原文或原日期；这不是已读独立Blog/证明无早body。原生API/SSR/实际文档链接已有限核而缺首正文事件证据，终态资格隔离：不评分/候选/正面Evidence/Books。重开只需官方Jul23正文快照或明确日期语义/当时可公开全文，或同家族最早body的可核日期；不要求任意渠道无限检索。

### [2607.21090 Phi-CCT](https://arxiv.org/abs/2607.21090)

现成ICLR2026 Re-Align workshop明确同题OpenReviewylkkt58DwF；精确API/PDF均403、forumbrowserchallenge（原记录），不能把搜索‘6months’/接受标签当正文公开日，也不绕verification。已读v1必要技术保留不算当窗采用。无可复查该forum首body日期，终态资格隔离不评分/候选/Books/正面Evidence；重开取得官方note的真正发表日期字段与对应首body，或等效官方历史正文日期。不是取消贡献准入或认定所有OpenReview不可达。

### [2607.21120 Relative Value Learning](https://arxiv.org/abs/2607.21120)

OpenReviewulTRUwrzt9 API/PDF403/forumchallenge；`RV_PROCEEDINGS`同题完整摘要/`RV_PUBLISHERPDF`完整同core成立，但原生landing与PDF没有可用首公开日；`RV_AUTHORNEWS`Apr22只说accepted，不偷换当时body公开。现成必要技术层保留，不把publisherPDF可得当Jul24全球首稿资格。终态隔离不评分/候选/Books/正面Evidence；只需官方note/body公开日期或publisher明确发表日及samecore关系恢复。无需重读49game技术/任意全渠道。

### [2607.21326 SlerpFlow](https://arxiv.org/abs/2607.21326)

前述PMLR逐篇/卷Sep29与OR8kBvoukwPs API403/challenge基础上，`Slerp_ICML_DOWNLOAD`官方Downloads2026精确条目链接poster65935，证实会议身份而未给首body公开日期；virtual入口web返回robots不可用不继续同路径重试，不能把Jul6–11会议举行/accepted或后compiled当首公开。此时已无可执行且能消除日期疑问的现有原件解析，资格外部终态隔离，不先评分/候选/Books/正面Evidence。重开仅该OR的发表日期+首body，或会议/作者明确带日期的完整首稿；PMLR晚到不证明之前无body，不因资格未立扩读本篇Methods。

上述4具名项与17跨日各只请求一次；当窗候选136之外，不计零命中、不声称无遗漏。目录C02外部片亦不能由其他独立artifact抵消。各资格保留项已由same sole R62核至安全终态；它们不用于正面Coverage/Evidence/Books。整日报DAY为R64，本次真实完成态保存后仍由同sole从磁盘核实际FINAL，未以普通待办归零替代验收。


四类来源片重开条件：Google Pubs需带实际日的Jul24原始发表清单；旧MiniMax AgentTech需该日历史目录/正文；Hunyuan需平台允许且不绕行的历史目录；arxiv需精确日公告/可检查的日级历史材料。各片均不可由独立候选或其他机构Blog抵消。两中心争议（21427/21271）的精确定义/证明/实现重开条件见§4，保原分数和反例，不正面采用。

窗外恢复线索（不属于本窗，不阻塞完成）：20952官方Zenodo publication_date Jul19且有同core早完整body；21180 Springer FirstOnline Jul19同core；21185 EPTCS逐篇PublishedJul20同core；21273两Zenodo published记录Jul23，所取21505228本身有同core早完整body；21291 Springer FirstOnline/PublishedJul13同core。上述date-only无时区不硬赋某BJT日报，需归属路由时仅补必要日期，不搬移旧候选/不冒已审DUP/不重技术。21722/21848提交已晚于EDTcutoff，最早公告Jul27，非本窗候选。20803官方withdrawn v2明确撤回原v1，不评分/不候选/不Books；后v3Oct为独立后到事件，不回填。原件/有限同core与sole R9/R12/R19/R22/R23/R25记录保留。

## 6. 复核

复核者：`/root/jul25_sole_reader_nov14`（唯一非作者，同一reader持续复核）
结论：通过

same sole R64 DAY已通过；本次完成态真实保存后的actualFINAL另从磁盘核验，不预签。

实际分批审阅覆盖全部136拟入选家族的题摘/范围、贡献与精确日期、必要机制/关键评价/费用/直接反侧和实际处置；一般N按来源/主题/理由分层，R1/R3/R33/R37累计校准24个原N的完整题摘（初轮20含后来改P的20872/21480，B04另4），最终22N维持；其余未抽检N和宽NAV不冒全量验证。20872与21480初筛误排定点重开，20652/20653理由已收窄；20803撤回、5个更早公开身份、RelatedDOI后到日期、21325/21529未来HTML-v精确PDF、21318评价式、21427与21271中心争议均按受影响域处理。四实际Books POST为R5/R17/R31/R44；root仅协调真实共享窄位，不作第三技术审。

完整分批证据与后到actualFINAL见[独立复核](../_sources/daily-20260725/REVIEW_20261114.md)。R1–R62覆盖实际源/日期/候选必要域与处置，R63–R64核实际表、证据、来源、隔离和修正后的正文；136表与136证据URL集合相等，14本地Markdown链接缺0、六节各一次、旧§4158B连续一次、原小时窗和baselineSHA均过，V3及限定git diff --check通过。作者本次完成态真实SAVE后按全部行/字段/逐段复制身份及实际新改段完整自读，并复跑QA；同sole最后只核当前磁盘与实际变更，不重新无差别重审有效技术或四Books POST。机器通过不替代语义复核，也不将隔离项授为Coverage/Evidence通过。
