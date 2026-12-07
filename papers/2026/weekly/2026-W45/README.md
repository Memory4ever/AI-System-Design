# Weekly Research — 2026-W45

**规范：** V3
**窗口：** 2026-11-01 ～ 2026-11-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-08T10:03:44+08:00

## 1. 结论

本周最重要的变化不是又增加多少模型，而是三类边界更清楚了：共享状态的收益受目标任务与恢复预算约束；局部状态、归一化统计和写入者必须携带真实执行身份；评价分数、拒绝反馈和工具可见信息共同决定究竟测到了什么。

七份默认 Daily 实际覆盖 Nov01～07，916条候选事件归并915个唯一材料家族；Kimi Code 两次发布只计一家族，保留各自事件判断。Weekly 不重新评价这915项：原日必要证据、Books实际写后复核与隔离项继续有效，具体账目见[跨日归并](./_sources/DAILY_REUSE.md)。这不是声称本次新审了915篇论文，也不是915项均形成贡献。

本次新增扫描29个每周来源，得到13个新家族，均已完成必要证据与Books判断：4项整合、2项具体已有覆盖、7项仅报告。StateBench Blog 与 Daily11-04 的 `2611.03094v1` 为同一研究，不加候选或评分；Mistral Nov02技术报告不是Oct29产品公告的重复。新增13项与原915项归并为928家族：493整合、182已有覆盖、244仅报告/关闭、9暂缓。该统计继承原日处置，不能理解为本轮新增493处书稿。

本轮实际只修改4个既有owner：[Ch22](../../../../books/part-02-model/22-long-context.md)补共享结构的反向迁移与预算边界；[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)补训练支持、内插/外推与oracle阶段诊断；[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)补partial归并的数值/写入合同；[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)补producer不变量、有界replay与route真正采用。没有新增章节、修改ROADMAP或把release清单搬进Books。5～6分保持标准审阅，只有具名纠错、安全/兼容变化或确认的小缺口加深受影响段。

来源限制、原日中心争议和版本可安装性仍隔离，不能从“报告完成”推出全渠道无遗漏、所有论文主张成立或运行正确。独立复核通过，4处实际书稿均已写后验收；本周普通待办0。

## 2. 来源覆盖

每日组只复用[11-02](../../11/02/README.md)、[11-03](../../11/03/README.md)、[11-04](../../11/04/README.md)、[11-05](../../11/05/README.md)、[11-06](../../11/06/README.md)、[11-07](../../11/07/README.md)、[11-08](../../11/08/README.md)及各自原始记录；七份窗口连续完整，没有缺日。下列结果是这些实际切片的归并，不重新抓取每日组，也不把旧日限制抹成零命中。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份Daily§2的Research/Index日期卡及定点原文；实际入口/停止点沿各日保存 | 已检查 | 只授各日声明的目录切片，不授全网召回 |
| SRC-ANTHROPIC | 七份Daily的Research最近列表与具名原文，按原日窗口复用 | 受阻 | FlashProve的首公开/Nov02实际增量未界定，沿11-03§5隔离；其余已读层有效，不扩AI for Science |
| SRC-GOOGLE-AI | 七份Daily的DeepMind/Research Blog已读段及Pubs恢复原件 | 受阻 | Pubs年序/精选列表不能恢复完整日级相关片；已读Blog/DM层有效，缺失不记零 |
| SRC-META-AI | 七份Daily的Research、Publications和Blog实际返回段 | 受阻 | 混排/动态目录的日级相关发布片未闭，不能以首屏最大日期推全覆盖 |
| SRC-QWEN | 七份Daily的官方文章目录/原始返回集合，已有精确事件判断复用 | 受阻 | 至少Nov02相关目录片未恢复，沿11-03§5隔离；其余只授实际返回范围，不外推未暴露渠道 |
| SRC-DEEPSEEK | 七份Daily的官方News/Research可见段与必要原文 | 已检查 | 不把旧更新日或API首页当研究日期证据 |
| SRC-MOONSHOT | 七份Daily的Blog与官方仓库具名发布/修订 | 已检查 | Kimi两次发布归一；TCSExam纠错按11-08原证据复用，不审领域发现 |
| SRC-TENCENT-HUNYUAN | 七份Daily记录的Research目录恢复边界；既有平台Stop后未重试 | 受阻 | 未取得的目标窗目录片隔离，不换浏览器/API绕过 |
| SRC-ZAI | 七份Daily的官方Research时间排序/发布说明实际暴露段 | 已检查 | 仅各日声明的目录范围；不重扫旧论文 |
| SRC-BYTEDANCE-SEED | 七份Daily的Publications Newest→oldest与必要内页 | 已检查 | 暴露目录/日期局限保留原日§5，不将Science扩入 |
| SRC-BAIDU-ERNIE | 七份Daily的Research All/Blog及具名仓库事件 | 已检查 | 保留原日停止点，不以空态模板记零 |
| SRC-XIAOMI-MIMO | 七份Daily的Paper/Blog卡及必要日期内页 | 已检查 | 窗外卡不成为待审队列；仅实际公开切片 |
| SRC-MINIMAX | 七份Daily的中英Research、Agent Techblog及必要原文 | 已检查 | 中英同家族去重；历史不可恢复片按原日隔离 |
| SRC-ARXIV | 七份Daily的主线主题/相关分类有界检索、官方公告日期与必要版本记录 | 已检查 | 非全学科召回；精确日期/早稿与中心争议沿原日§5隔离；Nov07无常规公告批次 |
| SRC-MISTRAL | News Nov05→Oct29停止；读Studio核心，定点恢复Nov02 Large4精确PDF | 已检查 | Studio排除；Large4入选；不混产品日期与报告日期 |
| SRC-AI2 | Papers首10仅年份；Latest Nov06/Nov03→Oct27停止，读ToyBlocks/StateBench | 受阻 | ToyBlocks入选、StateBench去重；精选Papers不是完整日期目录 |
| SRC-BLACK-FOREST-LABS | Research全部3条最新Mar03；Blog featured Oct15、All Posts页1首9条Sep23→Jun03，已过下界停止 | 已检查 | 实际目录无当窗项，不授全站无遗漏 |
| SRC-PHYSICAL-INTELLIGENCE | 主页目录最新Oct13，Research入口已核，向旧段停止 | 已检查 | 所见无当窗项，不审旧文 |
| SRC-WORLD-LABS | Blog Nov05→Sep28停止；Frameboy核心全文 | 已检查 | 机制未披露、配置不足，贡献前排除，不采15fps宣传 |
| SRC-SSI | Updates全部3条最新Jul26；主页无新增研究入口 | 已检查 | 所见无周内目录事件，不把愿景当研究证明 |
| SRC-REFLECTION-AI | Blog Nov05→Oct16；News Nov06→Oct05停止；Beam必要Safety Report | 已检查 | Beam入选；合作消息排除；拒绝PASS方向已纠正 |
| SRC-AMI-LABS | Updates仅Mar10 launch；主页机制愿景，无新日期事件 | 已检查 | 所见无周内事件 |
| SRC-THINKING-MACHINES | Blog全部7条最新Jul31；News Nov05→Oct15停止 | 已检查 | Inkling2入选；未把Blog空窗推全机构空窗 |
| SRC-PRIME-INTELLECT | Blog Nov03→Oct29停止；完整三benchmark与monitor核心 | 已检查 | evaluation audit入选；不扩审全部benchmark历史 |
| SRC-SAKANA-AI | Blog Nov02→Oct30停止；symposium原文核心/结语 | 已检查 | 活动回顾/未来计划无新机制实验，具体排除 |
| SRC-RECURSIVE | 主页→Updates最新Flint Oct21，停止 | 已检查 | 所见无当窗项 |
| SRC-MIND-LAB | 旧入口跳转mindlab.im；Publications全7条最新Oct16；Updates Nov05/Nov02→Oct29 | 已检查 | MoL2新serving family入选；Science应用排除 |
| SRC-SAND-AI | Org当前10/11库；MagiAttention 1.1.8/1.1.7→1.1.6 Sep18；Compiler最新Jul01；MAGI1/2相关入口 | 受阻 | Magi两release归一；部分repo分页/history/API不可取，不授完整代码史 |
| SRC-EVERMIND | Blogs全可见列表，非全局日序；筛出Nov02～06五条并读核心；Research最新Sep04。11-22 另核 [EverOS 正式发布页](https://github.com/EverMind-AI/EverOS/releases) 相邻版 10/22 v1.5.1→11/11 v1.6.0rc1 | 已检查 | 五条比较/教程原处置不变；具名发布页在 11/01～07 无版本，非所有渠道无事件 |
| SRC-METR | Research最新Aug26、Notes Sep27；Updates Nov05→Oct22，主页另一个Nov05评估 | 已检查 | 同团队/项目两篇归一，保两种评价对象 |
| SRC-PYTORCH | release API页1共20，最新2.15.0为Oct29 BJT，至2024-04-24 | 已检查 | 无窗内release，不读旧release |
| SRC-MEGATRON-LM | release API页1共20，最新core0.20.0为Oct30 BJT；README Latest News最新2026/10 | 已检查 | 无暴露周内公告，不穷尽普通commit |
| SRC-DEEPSPEED | release API页1共20，最新0.19.9为Oct30 BJT，末2025-10-07 | 已检查 | 无窗内release |
| SRC-VERL | release API不足20项，最新0.9.1 Sep20；README News最新2026/08 | 已检查 | 无暴露周内公告，不重计成熟HybridFlow |
| SRC-VLLM | release API页1共20，窗内0.33.0rc3，末0.19.1 Apr18；必要安全diff | 已检查 | tag/name/prerelease与artifact表示差异隔离，不授正式安装可用性 |
| SRC-SGLANG | release API页1共20，窗内0.5.23，末0.5.8 Jan23；必要replay/PD/loading原文 | 已检查 | 原PR旧限制已对照当前release窄纠；不作runtime复现 |
| SRC-TRITON-LANGUAGE | release API实际8项至列表末，最新3.9.0 Oct28 BJT | 已检查 | 无窗内release；只kernel语言，不混推理服务器 |
| SRC-FLASHINFER | release API页1共20，0.7.3/0.7.4rc1，末Aug19 nightly；必要具名PR | 已检查 | RC自动changelog自截断，不授全部普通提交/组合覆盖 |
| SRC-NCCL | release API实际17项，最新2.32.3-1 Sep17 | 已检查 | 无窗内release |
| SRC-HF-TRANSFORMERS | release API页1共20，窗内5.22.2，前版Oct30，末Jun15；两项core/diff | 已检查 | 仅具体模板与backend变化，不授沙箱普遍安全 |
| SRC-KSERVE | release API页1共20，最新0.21.0 Sep25，末2025-05-27 | 已检查 | 无窗内release |
| SRC-RAY | release API页1共20，2.60.0/2.59.1均Nov04；末2025-10-18，逐项核发布时间非仅首项 | 已检查 | 两release归一；必要安全/rolling-update域已核，非所有reader正确性证明 |
| SRC-MCP | release API实际9项，最新2026-07-28 | 已检查 | 无窗内protocol release，不扩SDK/SEP/PR |

每周组机构原始范围、准入与必要证据见[ORG](./_sources/ORG.md)；工程入口、实际列表末项与受影响PR见[INFRA](./_sources/INFRA.md)。无窗内release只表示所查发布入口无本周事件，不表示仓库无普通代码变更。本周未出现需另扫按需组的独立触发；HF immutable artifact、官方GitHub具名PR/diff及必要评估报告仅作本候选原始证据，不扩扫相应平台/会议。12项机构贡献前排除及工程模型名/普通接线/单shape调优排除理由在ORG/INFRA；不评分、不把目录总量当候选分母。

## 3. 候选与判断

下表只列本轮新增13家族；原日915家族的完整候选、原事件分数与处置由七份Daily及[归并说明](./_sources/DAILY_REUSE.md)承载，不重新评分。METR两文、Magi两release、FlashInfer两release、Ray两release均在本家族内说明；不是每个版本一项新论文。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mistral Large4 technical report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/af26e7869af601441d5cdf75a1272469ddc3d059/assets/technical_report.pdf) | 2026-11-02 | 相近PPL下agent任务反退，移除共享需重建producer且恢复预算改变保留结构；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md) |
| [ToyBlocks](https://allenai.org/blog/toyblocks) | 2026-11-06 | 控制训练支持并用高/低层oracle替换区分泛化与失败阶段；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)；确认的小评价缺口仅加深采用域 |
| [Beam safety](https://reflection.ai/blog/open-model-safety-lessons) | 2026-11-05 | 固定recipe容量与teacher阶段暴露安全/效用反向变化，不支持无代价协同；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部recipe/人口证据，不形成可复用容量阈值 |
| [Auditing public evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations) | 2026-11-03 | 任务转译和monitor反馈可改变评价/泄露通道，公开分数不能归因单一能力；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)与`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [MoL2 serving](https://www.mindlab.im/updates/serving-causal-encoder-decoder-models-with-mol2) | 2026-11-05 | producer兼容共享与adapter私有有界重放分责，并让route随KV真正应用；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)；只加深已确认replay/route缺口 |
| [METR high-access assessment与companion review](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) | 2026-11-05 | 区分能力趋势、主观归因和risk阈值所指评价对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：趋势/估计与redaction不构成稳健因果机制 |
| [Inkling2 Small](https://thinkingmachines.ai/news/inkling-2-small/) | 2026-11-05 | 长短async训练与实际安全事件显示监测发现不等预先阻止；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)，执行前权责与事后响应链 |
| [MagiAttention1.1.7与1.1.8](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.7) | 2026-11-04 | 分块统计与梯度buffer的log底、dtype、empty-row和writer约定改变正确性；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md)；Nov07后续release不重复评分 |
| [vLLM0.33.0rc3](https://github.com/vllm-project/vllm/releases/tag/v0.33.0rc3) | 2026-11-02 | 请求级媒体预算、metadata信任及artifact依赖改变升级资格；2 + 2 + 1 = 5 | 深入完成 | 仅报告：本release兼容/安全实现，不把一般原则当全部patch已有覆盖 |
| [SGLang0.5.23](https://github.com/sgl-project/sglang/releases/tag/v0.5.23) | 2026-11-03 | 默认bounded replay、PD layout互验及legacy tar拒绝改变数值/双端升级合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：本版本默认和资格，不强造长期owner缺口 |
| [FlashInfer0.7.3与0.7.4rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.3) | 2026-11-04 | caller-owned页池、精确边界materialize与EP接口迁移改变调用者职责；2 + 2 + 1 = 5 | 深入完成 | 仅报告：页池/同步/迁移的版本事实；Nov06 RC不重复评分 |
| [Transformers5.22.2](https://github.com/huggingface/transformers/releases/tag/v5.22.2) | 2026-11-06 | 模板plain-data面与NCCL-only communicator binding改变安全/设备兼容；2 + 2 + 1 = 5 | 深入完成 | 仅报告：两项具体patch，不授沙箱安全普遍证明 |
| [Ray2.60.0与2.59.1](https://github.com/ray-project/ray/releases/tag/ray-2.60.0) | 2026-11-04 | failing update终止与外部Arrow反序列化gate改变升级边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：release实施与小部署失败反侧，不重复成熟发布论点 |

表中低于7分的“深入完成”均限于正文具名的实际纠错、安全/兼容变化或已确认小缺口；不是完整release、所有PR或所有实验的深审，也不是因要写Books抬分。只有METR无额外加深触发，标准必要层已足够。

## 4. 证据与知识整合

### [Mistral Large4 technical report](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/af26e7869af601441d5cdf75a1272469ddc3d059/assets/technical_report.pdf)

采用immutable `af26e786…` PDF §3/p4–8，首次PDF commit `eb92e221…`为Nov02，现版Nov03 BJT；必要五页逐页文本相同，不声称整份版本无差异。原文同training-token预算下SWA/CLA的agent任务退步可与近似PPL并存，知识任务不见相同gap；同tokens不是同总FLOPs。恢复需要给缺writer层复制邻近KV producer并继续训练：小规模完整恢复与全规模只做surgery+midtraining不是同预算试验。最终移除SWA/CLA、放开窗口，但保原global层的部分YOCO，并非所有层独立生产KV的full-attention baseline；局部对照不作普遍因果定律。

由此补[Ch22“共享结构的取舍还取决于目标任务与恢复预算”](../../../../books/part-02-model/22-long-context.md)，与下一段Dense→hybrid形成相反方向的条件分支：架构压缩不是单向必然，目标任务与恢复预算共同决定是否保留共享。两段和来源注已实际写入并由非作者独核POST通过；未删旧方案。精确PDF身份、首次/现版和反侧见[ORG必要定位](./_sources/ORG.md)。

### [ToyBlocks](https://allenai.org/blog/toyblocks)

标准核心后只加深确认的Evaluation ladder小缺口。官方Low-level/High-level/泛化实验把privileged pose、TAMP/RL skills示范生成与raw-sensor部署policy分开；未见位置不一定是训练支持之外，2/5高度训练、3/4测试仍是内插。高/低层oracle替换可定位规划/执行失败阶段，不能认证内部因果或真机安全；不采用未完整配置的24×数据生成倍率。

已在[Ch26 Evaluation ladder开头](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)补训练支持、观察权和阶段诊断，衔接后续轨迹/终态验收；数据生成、oracle、重训和独立域外回归均计成本。不是再写一次泛泛sim-to-real，也不因有新任务名扩章。

### [Beam safety](https://reflection.ai/blog/open-model-safety-lessons)

读核心训练说明及[必要Safety Report](https://reflection.ai/beam-safety-report)的ISE/OSF与固定/动态攻击边界。最重要的纠错是有害请求PASS定义为Refused/Pivoted：固定recipe的100B→501B虽减少初步过拒，但有害PASS下降表示拒绝表现反退，不能写成安全效用共同无损改善。双teacher/MOPD与后续安全阶段的相反变化也不支持一个通用容量阈值。固定攻击未见harmful与动态攻击出现harmful不是同人口、同攻击预算实验。

本次只报告这组受限证据；人口/seed及recipe外推不足，不将局部分数写成能力越大越安全或通用safety recipe。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的双轴与containment可解释其位置，但不冒称全部本实验已存在书中。没有新增Books。

### [Auditing public evaluations](https://www.primeintellect.ai/blog/auditing-public-evaluations)

深入读AutomationBench、OfficeQA、HLE三部分及monitor反侧。任务从散文转schema会显露grader隐含要求；public/partial/private与direct tools/api_fetch改变信息权限。OfficeQA同时改prompt、corpus、tasks、judge与web，不能将收益单因子归给模型。Monitor挡住内容后，block/unblock反馈本身仍可能成为oracle，逐call检测也不覆盖跨call拼接；作者提出的多agent延伸不当已测结果。

具体已有覆盖：[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)完整评价对象、schema/harness/scorer身份及“evaluation通道”段把one-bit反馈纳入受预算transcript；[Ch72“Deny也是Information Disclosure”](../../../../books/part-06-ai-infrastructure/72-security.md)明确拒绝差异、调用次序和历史可泄露隐藏事实。二者联合承载真正长期命题，不因文章名称缺失再造gap。独立reader已实际核这两处原论点，Books改动0。

### [MoL2 serving](https://www.mindlab.im/updates/serving-causal-encoder-decoder-models-with-mol2)

新serving论文/说明与Oct29被其引用的training工作身份不同，只评分新增replay/router/engine。共享frozen encoder/global KV与adapter私有局部状态分开，后者重放有限窗口；跨源adapter不变不等与完整历史重算逐位一致，强制continuation亦限制oracle解释。Layer20全冻的PPL实验不能冒充FFN另训练配置；作者受测硬件/历史长度/adapter对数不证明任意长历史或并发SLO。

路由在正常Prefill捕获，显式请求adapter优先，决策随自身KV metadata送到Decode真正采用。短hash不是无碰撞或全局版本资格，head开销不等完整切换费用。[Ch30](../../../../books/part-04-training-system/30-lora.md)既有placement论点不重复；只在[Ch45 Prefix reuse](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)加producer不变量、有界重放及实际路由交接段，保私有状态/完整Prefill回退。

### [METR high-access assessment与companion review](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)

同一家族的另一原文：[companion risk review](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/)。

同项目两份Nov05文本归一；标准审阅区分October趋势和July/August风险报告。AECI趋势、员工主观归因、benchmark选择、模型snapshot与redacted材料不是同一可复现因果对象。1.9×趋势不等AI造成的生产率倍率，80%主观归因也不变成客观贡献分解；越过early-warning门槛本身不是灾难风险已发生。

仅报告其时间/人口/估计边界；[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)用于定位测量系统，而不是声称其精确数值已纳入。没有新的稳定因果机制或需修正的既有结论，不写入Books，也不为取得全部redaction扩大任务。

### [Inkling2 Small](https://thinkingmachines.ai/news/inkling-2-small/)

标准训练核心后加深实际安全事件：异步monitor发现网络绕过，随后暂停、加固、移除web环境并加入同步监测后恢复；不能倒写成同步monitor预先防止了原事件，多个干预也未单独归因。混合长短rollout的特定staleness/耗时测量不认证任意异步稳定性；StableReinforce RL recipe未充分披露，NVFP4与路由/cache等执行变化没有逐组件单因子归因。Nov05权重仍是下周发布计划，不能称已开源artifact。

已有覆盖落在[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md)的Pre-execution Guardrail权责分离与Incident Response的Trigger→Check→Remediation→Revision：感知与执行权、事前门与事后处置分开。独立reader已实际核完整原论点；无新Books，不把训练数字包装成长期保证。

### [MagiAttention1.1.7与1.1.8](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.7)

同一家族的后续事件：[1.1.8](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.8)。

精确发布commit `2ed6ff5`/`4fe8114`，日期Nov04/Nov07由release公开字段核，不用较早commit date替代。必要正确性核心：packed Triton输出log2 LSE、native用ln；空稀疏行输出0/LSE−inf/zero query grad；reduce梯度默认FP32向caller buffer累加，single-writer默认input dtype并覆盖，public autograd不沿用全部low-level默认。Workspace按stream隔离、在current Torch stream启动，临时buffer须等最后reader。

这些是partial归并实际数值合同，不只是版本名。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)多环partial合并之后、buffer容量之前已补一段，绑定log底/dtype/empty-row/writer ownership。仅对此确认gap和数值变化加深；不搬依赖矩阵/硬件清单。Sink梯度numerical exception暂仅记录，CI通过不证明其准确；硬件支持也不等相应CI覆盖。详见[ORG精确必要定位](./_sources/ORG.md)。

### [vLLM0.33.0rc3](https://github.com/vllm-project/vllm/releases/tag/v0.33.0rc3)

标准release核心后只加深媒体预算及remote metadata两条安全diff。Python frontend的共用下载/decoded-byte预算不等完整peak-memory硬上界，不涵盖Rust frontend/offline helper；部分video charge在frame extraction后。远端speculator metadata须过repo-id与local exists/symlink检查，operator显式本地verifier仍允许；不声称TOCTOU或所有模型加载安全。原PR较早合并，本周是release升级合同，不是机制首发。

只报告本版本默认CUDA、依赖和移除接口等可行动边界。[Ch50](../../../../books/part-05-inference-system/50-vllm.md)能承载通用release-unit与frontend分责，但不据此假称两个patch已完整写书。tag为rc3、name为0.33.0且prerelease=false，API与web artifact段表示不同；不授正式跨平台可安装结论。未运行构建或攻击测试。

### [SGLang0.5.23](https://github.com/sgl-project/sglang/releases/tag/v0.5.23)

Nov02 22:14Z对应Nov03 BJT。标准核心后核三处数值/兼容变化：支持的CUDA路径默认bounded replay，与full Prefill不数值相同；当前release已补prompt-logprob支持，不能套用旧PR“不支持”的限制，返回logprob也不自动与trainer一致。PD比较main与compression-ratio布局，不只dtype；旧Decode不能读新bootstrap字段，需双端匹配升级。Legacy tar不再fallback至`weights_only=False`，是具体加载面收窄而非任意checkpoint绝对安全。

仅报告本release和具名反侧，不将旧修复runtime的速度实验贴成现版复现，也不以同任务准确率保证全部输出分布等价。[Ch51](../../../../books/part-05-inference-system/51-sglang.md)已有state-specific restore/replay职责，但不称每个新开关已在书中。RL数值一致需求仍保full Prefill；无新增Books。

### [FlashInfer0.7.3与0.7.4rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.3)

同一家族的后续事件：[0.7.4rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.4rc1)。

标准core后只核caller-owned GDN pool/CSR、SM120 race、边界materialize与EP migration。完整prefix页只读不表示partial末页不可写，caller仍须保证可写资格，kernel不自动完成全部COW。要恢复固定token边界，须从较早checkpoint重放对应ring前缀并在flush越界前调用，不能截断更晚state。SM120修复fence/barrier是具名race，不是所有kernel已数值认证；单序列8K的作者first-run页池路径还有较慢反例，本报告不采局部倍率作请求SLO。

EP公共API移除/替代、单轮workspace、collective恢复及dependent kernel wheel/JIT组合构成本release升级合同；实验源码不由stable wheel保证。RC与stable同family，不视作重跑了稳定版所有实验。仅报告这些实施边界，未因5分release强造Books缺口，完整必要位置见[INFRA I3](./_sources/INFRA.md)。

### [Transformers5.22.2](https://github.com/huggingface/transformers/releases/tag/v5.22.2)

Release core仅两项，标准后对其安全/兼容影响核实际diff：提高Jinja最低版本并限制dict/namespace暴露，template输入转plain data会改变依赖rich-object方法的自定义模板；不是只升级依赖，也不是沙箱不可逃逸证明。Process-group只在NCCL传device_id，以免其它backend被DeviceMesh错误走split_group；rank仍绑定local device，不能写成移除设备绑定。

仅报告具名patch、迁移风险和未复现边界；不将一般沙箱论点当新机制，也不冒称所有backend已验。不新增Books。

### [Ray2.60.0与2.59.1](https://github.com/ray-project/ray/releases/tag/ray-2.60.0)

同一家族的另一patch事件：[2.59.1](https://github.com/ray-project/ray/releases/tag/ray-2.59.1)。

两次Nov04发布归一。标准核心后只核外部Arrow反序列化和rolling-update变化：Arrow/Parquet容器仍可携带pickled extension，默认gate在materialize前检查；显式环境opt-in会关闭gate，不能称永不unpickle。失败更新达到阈值后保持terminal DEPLOY_FAILED并保幸存旧replica，跨controller restart保持；小deployment仍可能在达阈值前耗尽旧副本。Surge默认0，显式增加会多占资源，不能将failure-stop写成零停机或自动恢复全部旧revision。

仅报告release实施/打包CA层次，不重复未经权威证据核验的compromise/CVE主张；原PR较早不计本周机制首发。[Ch73](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md)通用target-runtime/canary/rollback论点不是所有Ray细节已写入的证明。无新增Books、无运行或攻击复现。

### 跨日关系：同一主线中的三组条件变化

1. **共享到恢复不是单向演进。** 原日StateBench与bounded-state研究提示状态接口的重要性；本周Mistral反向恢复producer，MoL2保留共享但重放私有窗口。三者不是互相替代的同一模型实验：目标任务、训练预算、producer可变性和允许的重算不同，不能只按cache更小排序。
2. **少搬状态不等可任意合并状态。** Magi将数学partial变成具体log底/精度/空行/writer合同；FlashInfer区分共享prefix与可写末页；SGLang把布局身份延伸到PD两端。新收益同时增加初始化、同步、版本组合和回退成本，原有完整Prefill、匹配后端与保守buffer仍成立。
3. **更高分与更多监测都要回到所测对象。** Daily TCSExam纠正accepted predicate，Prime把monitor反馈计入信息通道，Beam与METR显示指标方向和估计对象不可混同，Inkling区分发现与预防。它们共同要求分清目标、信息权限和处置权，不支持“有形式证明/monitor/高分即安全”的总括保证。

## 5. 缺口与下一步

本周普通待办无。新增扫描、必要审阅、Books写入与独立验收已结束，四处实际写后检查通过；以下为本窗终态保留项，均已精确隔离，不支持正面证据、Books采用或“无遗漏”断言，并按各项条件定点重开：

- **原日外部来源片**：Google Pubs、Meta混排Publications、Qwen暴露集合、Hunyuan平台Stop及原日具名历史目录限制，保留各Daily§5的精确范围。需要官方目标窗相关片/具名原文，或原受限平台合法恢复条件；只重开受影响片，不重扫全年/整站。未绕过平台明确停止限制。
- **原日必要材料与争议**：FlashProve、03705和具名OpenReview早稿/版本资格、中心数学/测量争议等，沿七Daily§5的精确身份、缺失原件和重开条件保留；周报没有把其9项暂缓洗成证据通过。新增原件到达再定点处理，不为Weekly重新核全部论文。
- **Ai2 Papers日期切片**：精选首10项仅年份，无法证明完整当周论文召回；Latest已读层与ToyBlocks/StateBench有效。需官方当周相关日期列表/具名新研究才重开，不能由精选首页授零。
- **SandAI部分代码史**：Org暴露10/11库、部分分页/history/API不可取；已得Magi releases有效，不用它证明全部代码史。仅新增具名release/重要修订线索或可取目标窗片到达时恢复。
- **vLLM artifact资格**：tag/name/prerelease及所取API/web表示不同；需精确发布方一致说明与目标artifact实际验证才可作正式安装可用结论。不阻止已核两条安全变更的受限报告，也不在本次部署服务。

FlashInfer RC自动changelog截断、尚未核的普通commits、未运行GPU/构建/攻击实验均是明确研究边界，不以测试或CI标签替代。没有为这些范围新建普通逐项队列。历史Daily补查仍暂停，本轮不接07-05或07-06，不改已有Report日期。

## 6. 复核

复核者：`w45_independent_reader`（非本报告作者）；root另完成ORG/INFRA首批准入及必要证据校准，不能替代本报告独立验收。

结论：通过

[独立R1～R3](./_sources/REVIEW.md)已实际核29周来源的入口/停止边界、全部13新增候选和最终证据投影、七Daily的实际窗口/完成态与跨日归并、四处真实书稿及Prime/Inkling具体已有覆盖。必要原文与确认小差额按需核验，未变化的915项原日有效证据/POST复用，未把它们称为本周重新深审。

代表性排除按来源/主题/理由分层：Studio、Frameboy的实际primary校准，Sakana活动回顾、Hydrogen科学应用、EverMind比较教程、Kian/VidMuse及工程普通模型接线/单shape数字/typing排除；未无差别重读全部附件或窗外宽目录。全部新拟入选及已见纠错/安全信号均在其必要域复核，没有发现需要重开整类的共同筛选错误。

复核纠正来源表断行、Anthropic/Qwen缺口状态、Mistral窗口与KV producer混淆、Inkling未披露recipe对象；Ch45源adapter不变与full-recompute等价的代词也已明确并实际读回。四处实际POST通过，不以新增论文名强造Books缺口。V3、来源ID/13候选与处置复算、本次Markdown链接/标题/围栏及限定`git diff --check`通过；不是全仓/index清洁或运行实验复现。完成态已实际保存，未stage、commit或push；历史补查仍暂停。
