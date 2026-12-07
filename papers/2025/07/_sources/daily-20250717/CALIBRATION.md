# 2025-07-17 独立日报：公告和首批候选

窗口为 2025-07-16 北京时间自然日。本次实际检查为 2026-11-22 +0800；这是来源与首批题摘记录，不是日报验收。

## arXiv 正控和检查边界

[CS new 历史原件](https://web.archive.org/web/20250716123305id_/https://arxiv.org/list/cs/new)返回 HTTP 200，正文标明 Wednesday, 16 July 2025，合计 838 个公告条目（451 New、50 Cross、337 Replacement）。这些是公告总体，不是全部已审，也不是候选数。用合同分类和模型训练、KV/Serving、量化、生成/多模态、Agent/工具、评估主题及同义词找线索，再回当页完整题摘；跨分类不重复，主题检索的待筛批不能当作已经完成的覆盖。逐类补检和重要修订后续分开记录。不使用 Catchup，不用提交日替公开日。

| 具名线索 | 已读范围及初判，待独立首批校准 |
| --- | --- |
| [10613 Sub-Scaling](https://arxiv.org/abs/2507.10613v1) | CS New 完整题摘；比较数据重复密度、资源分配与经验缩放收益。备选 Ch07，继续核密度定义、比较预算和何者只是作者拟合。 |
| [10628 GHPO](https://arxiv.org/abs/2507.10628v1) | CS New 完整题摘；按题目相对模型能力的难度调提示并选择模仿/在线探索反馈，以改变稀疏奖励问题。备选 Ch33，只核训练对象身份和两路对照，不从收益推所有难题通用。 |
| [10990 AAPS](https://arxiv.org/abs/2507.10990v1) | CS New 完整题摘；以策略分歧触发 actor 同步，分开环境步进与集中学习。考虑 rollout 状态版本和传输取舍；结果是离散控制任务，不直接当 LLM 训练结果。 |
| [11017 FOEM](https://arxiv.org/abs/2507.11017v1) | CS New 完整题摘；顺序校准中权重已偏离原驻点，一阶余项未必能忽略。备选 Ch49，核校准目标、误差归因和低位反例，不采用摘要里的速度宣传。 |
| [11273 KV-Latent](https://arxiv.org/abs/2507.11273v1) | CS New 完整题摘；在缩 K/V 向量时重选 RoPE 频率，分验位置解析与 cache 容量，不把退到低维写成逐字无损。 |
| [11371 SPaRK](https://arxiv.org/abs/2507.11371v1) | CS New 完整题摘；同时计可用工具的多样性和任务正确，后续核合成轨迹、实际工具调用与线上回归差异，不把高熵等同价值。 |
| [11405 DCR](https://arxiv.org/abs/2507.11405v1) | CS New 完整题摘；把污染按数据和标签等粒度分报并尝试校准 accuracy。核注入实验与真实训练污染的不同证据权限。 |
| [11507 MIRAGE](https://arxiv.org/abs/2507.11507v1) | CS New 完整题摘；固定参数和动态 KV 的换入、换出不是同一种成本；研判统一内存/多模型交替时的条件与性能分母。 |
| [10593 ToolRegistry](https://arxiv.org/abs/2507.10593v1) | CS New 完整题摘；统一接口和并发执行的实现选项。若没有跨协议语义、权限、失败或执行一致性的新约束，维持无长期机制增量的代表性排除。 |
| [11181 MoE 综述](https://arxiv.org/abs/2507.11181v1) | CS New 完整题摘；已有路由、专家专门化和应用整理，未辨明与既有机制冲突的反例，作为普通贡献不足样本。 |
| [10571 Orchestrator-Agent Trust](https://arxiv.org/abs/2507.10571v1) | CS New 完整题摘；视觉代理、文字编排和图像检索用于苹果叶片分类，摘要未区分跨任务/独立可靠性；作为应用组合代表性排除。 |
| [11407 EXAONE 4.0](https://arxiv.org/abs/2507.11407v1) | CS New；[作者发布博客](https://www.lgresearch.ai/blog/view?seq=576)标 7 月 15 日，且当前链接直达同题论文；[官方仓库](https://github.com/LG-AI-EXAONE/EXAONE-4.0)也标 7 月 15 日模型 release。先区分资产首发与同正文首公开，再对照具体日报是否已归属；不以 7 月 16 日的 New 自动入选。 |
| [11473 CoT Monitorability](https://arxiv.org/abs/2507.11473v1) | [作者机构旧目录](https://www.aisi.gov.uk/research)标 7 月 15 日，需核发布条目所指原件及有无北京时间证据、既有本题身份；暂不入选。仅核非操作的监测覆盖、误拒和漏判，不取规避方式。 |
| [02825 Agentic Benchmarks](https://arxiv.org/abs/2507.02825) | 在 Replacement 栏，是已知家族。仅查当天公告所对应精确版本、是否真改评价逻辑且没有被先前确证作品覆盖；不采促成漏洞利用的技术材料。 |

## 第二批主题入口的完整题摘（18 项）

均实读自同页 New 栏，不并入已独立准入或审完的计数。模型计算、质量评价与弱相关技术分别判断，发现共同错误再扩查该类。

| 主题与具名案 | 题摘判断及下一层 |
| --- | --- |
| 10590 Meta Self-Refining | 拟收；竞争软约束会令单层回溯循环，拟用已观察轨迹检测来派发二级修订。核失败识别条件、循环出现的对照和额外模型调用，不能用作者报告的成功证明任意冲突可解。 |
| 10623 Flows and Diffusions on the Neural Manifold | 拟收；在参数空间生成权重时，将真实更新路径用作条件先验，而非只拟合终点；核梯度流模型的假设、预算相配与下游初始化反侧。 |
| 10800 ThinkingViT | 拟收；嵌套子网的支出可针对输入提前停止，高档读取前档 token 表示而不是简单整网重跑；核实际阶段重算、ImageNet 指标与原 ViT 比较，不把小视觉模型当大模型通用提前退出定律。 |
| 10859 MultiVox | 拟收；把同一句词的音色、语气、环境声与视觉条件分开评价，让只看转录的基线失效可查；核人声生产、反事实对照、judge 与任务代表性。 |
| 11042 Aligned Query Expansion | 拟收；将外部过滤器偏好迁移到 query generator，减少在线过滤；核选择器产物、离线训练费、同检索器与 OOD 下的消融，不推总费用为零。 |
| 11059 SWE-MERA | 拟收；滚动发布、测试可用性、解决方案是否已公开是不同门槛；只核非操作的测量协议、版本和分母。不取目标漏洞、可利用失败或攻击流程。 |
| 11408 KisMATH | 拟收；显式推理图可指定受控扰动并测答案，挑战“生成过步骤就证明该步被模型内部采用”。原方法只是对可见轨迹的操作假设，需核图的质量、独立干预和 prompt 混因；先定早稿信号。 |
| 11417 Energy Simulator | 拟收；把服务利用数据经功耗模型接电网时段，成本按批配置和地点/时段分报。必须核配对功率轨迹与仿真人口，情景上限不是生产收益。 |
| 11506 Elk | 拟收；跨 core 交换、off-chip 流量与本地执行进到统一布局/调度搜索；核 emulation 与真实芯片输运反侧，百分比 roofline 不是生产测量。 |
| 11538 IFScale | 拟收；显式增大一份 prompt 需要同时满足的约束密度，以逐项完成、顺序偏置和整题满足分层，不把词包含测量当作所有行为规范的代理。 |
| 10587 Verbalized Uncertainty | 题摘称综述与额外偏差分析；只定点核是否给可迁移反侧，若只是归纳与表达建议则不收。 |
| 10624 Comprehension Without Competence | 题摘用行为结果解释架构内部路径，定点核是否做了独立内部机制对照，不先采用架构极限；若只有提示行为对照且无新协议则关闭。 |
| 11316 ConVA | 带反向失效/安全信号，非操作地核价值代理、正常效用和对照；不取生成危险输入或绕过步骤。不能由能干预个别指标推价值本体或外部安全。 |
| 10605 RedOne／10641 Code Comprehension | 维持普通贡献排除：跨域组合现有 pretraining/SFT/preference 和下游应用，或已有任务及模型适配，原题摘未给控制协议的新原则；不因题材或报告收益一个维度排除。 |
| 10849 OpenGCRAM／11269 Recycling Data | 前者是独立存储单元的工艺与布局工具，未给模型级可改变选择；后者以 Atari/MuJoCo 为对象，当前没有语言 rollout、离散 token 或训练接口的可转移证据，属有实证但不直连主线的代表样本。 |
| 11277 AgentOps | 列角色和六阶段流程，不等真实异步恢复、可观测控制或失败边界经过验证；完整题摘未给具体新增机制，普通贡献排除。 |

## 具名重要版本信号

- [DroidSpeak v4](https://arxiv.org/abs/2411.02820v4) 是原榜 Replacement #572，不能按 v1 重计。精确 [v3](https://arxiv.org/abs/2411.02820v3) 与 v4 完整题摘均有关键层重算；v4 明提跨节点、连续层工作与加载复用状态的流水安排，结果上限与分母也重报。拟核相邻版本对应的 pipeline 与实际相同配置，若只是重述旧实现则保测量更正并注明，不将兼容架构推到任意版权重或同分布。
- [Nexus v3](https://arxiv.org/abs/2507.06608v3) 是原榜 Replacement #762，榜中明确 HTML 指向 v3，另日 v4 不混。[v2](https://arxiv.org/abs/2507.06608v2) 已动态分配 SM；v3 的增量应核是否真从反馈推进到前瞻的容量/带宽联合控制，先比受影响公式、事件和评价，不先采摘要倍率。旧项目归属不动。
- [Agentic Benchmarks v4](https://arxiv.org/abs/2507.02825v4) 是 Replacement #747，已确认精确 v4 而不是 v2。先只比上一版到 v4 的评估分母、失败标签与公开勘误，不读触发漏洞的操作性段落。
- CoT Monitorability v1 另确认为 New #421。与 AISI 7 月 15 日目录存在早公开线索，需以原作者 Blog 或公告的日期与正文对应关闭，不把 New 自动等同全球最早。EXAONE 的[作者仓库](https://github.com/LG-AI-EXAONE/EXAONE-4.0#news)还有 7 月 18 日 llama.cpp 与 26 日 transformers 接入，属后续制品，不是本窗；目前未发现前一份日报中已有该条，不证明论文与 7 月 15 日已经公开的模型文件是同一事件。

## 机构定点线索

- [DeepMind Publications p2](https://deepmind.google/research/publications/page/2/)实际读 7 月 21、16、13 日条目区段；16 日 Art Worlds 对话不为机制候选，13 日 IR/VLM 邻点有主题但日期早；这是精选流，不替代 Google 其余子流。Google 检索曾将 GenAI Processors 混在 7 月 16 日的索引结果，但[正文](https://developers.googleblog.com/en/genai-processors/)标 7 月 10 日，不能当作新发布。
- OpenAI 的 [ChatGPT agent](https://openai.com/index/introducing-chatgpt-agent/)作者页面标 7 月 17 日，先作后邻参照，不能替 7 月 16 日已全部检查的断言。CoT Monitorability 的归属单独处理。
- [Google Research 的七月 Blog](https://research.google/blog/2025/07/)逐条读目标夹点：7 月 17 日两条是雷达健康和地震应用，下一条 7 月 10 日，未出现 7 月 16 日目录条目。[Google Developers Blog](https://developers.googleblog.com/en/simplify-agent-building-adk-gemini-cli/)确有页面标 7 月 16 日的 ADK/Gemini CLI 更新，核心是将框架文档压缩后作开发上下文，文案没有给可比的生成正确性或执行机制变更。作为贡献门槛的普通排除，不把搜索结果的“原生理解”当实测。
- [Meta 的工程 AI Research 页 2](https://engineering.fb.com/category/ai-research/page/2/)日期为 8 月 4 日 HCI 到 7 月 16 日混凝土应用；目标条目只按范围排除，不把此流替代 FAIR 的论文索引。[Meta AI Blog 页 3](https://ai.meta.com/blog/?page=3)是混合年代推荐，不满足按日覆盖。
- [Qwen 旧 Blog 页 2](https://qwenlm.github.io/blog/page/2/)的 7 月 22 日 Qwen3-Coder 和 6 月 27 日 Qwen-TTS 夹住目标日；[Qwen3 仓库 News](https://github.com/QwenLM/Qwen3#news)的 7 月 21 日 Instruct-2507 和 4 月 29 日底座为该仓库独立夹点。
- [DeepSeek 官方 API 更新](https://api-docs.deepseek.com/updates/)实际读 5 月 28 日 R1-0528 到 8 月 21 日 V3.1 的相邻段。Kimi [Platform Blog](https://platform.kimi.com/blog)为 7 月 17 日 Playground 与 7 月 11 日 K2，两条均不重复计入目标窗口；定点 GitHub 日期查询未返回记录正文，不声称仓库子流完整。
- Seed 的官方 [2025 论文流](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&page_token=0&count=100&order_desc=true)和 [Blog 流](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2025&page_token=0&count=100&order_desc=true)均按该站正常 locale=en 查询，首返回均有 18 项，已夹住目标日。论文 GR-3 与 Understanding Chain-of-Thought 的日期字段按 +08 转为 7 月 21 日／7 月 10 日；Blog 切片为 GR-3 7 月 22 日／[POLARIS 7 月 15 日](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)，后者对照原正文公开日期。各流不等于所有作者署名论文。
- 智谱 [GLM-V 仓库 News](https://github.com/zai-org/GLM-V/blob/main/README_zh.md#项目更新)明确标 7 月 16 日开源 VLM 奖励系统；[7 月初精确 v1](https://arxiv.org/html/2507.01006v1#S5.SS2)先已披露奖励设计。应分别判断本日的可运行制品和旧论文是否提供新消费边界；链接到具体代码目录的 web 访问返回 robots 拒绝，不以它证明已读实现。Research 日期目录另查。
- OpenAI [Research Index 历史原件](https://web.archive.org/web/20250717182007id_/https://openai.com/research/index/)恢复九条卡片：7 月 17 日 Agent 正文及 System Card、下一条 6 月 18 日研究，已核索引首片的有界流。历史 CMS 有 `publicationDate=2025-07-17T10:00`（未标时区），页面封面资源的创建字段约 7 月 17 日 17:00Z（北京时间 7 月 18 日），不把资产创建时刻当正文最早公开。本窗无该 Agent 事件。CoT Monitorability 的日期线索仍定项判断。
- Anthropic [历史 Research](https://web.archive.org/web/20250716234204id_/https://www.anthropic.com/research)返回 200，但所读正文为栏目结构，没有可供逐日核日期的历史论文列表。[历史 News](https://web.archive.org/web/20250717014542id_/https://www.anthropic.com/news)实际补到 7 月 15–14 日的连续最近条目；收据中 [商业负责人任命](https://www.anthropic.com/news/paul-smith-to-join-anthropic)与 [Claude for Financial Services](https://www.anthropic.com/news/claude-for-financial-services)的 `publishedOn=2025-07-15T16:00:00Z` 对应北京时间 7 月 16 日，均不进入候选：前者人事，后者为既有 Claude、MCP 数据源、配额及伙伴交付，没有披露新数据核验或跨系统权限机制。来源列表日期不当时间级独立保证；Research 子流仍需目标日可读论文索引或具名原件。
- Meta [7 月 13 日快照](https://web.archive.org/web/20250713195044id_/https://ai.meta.com/blog/)是窗口前，不作夹点；FAIR 所缺是目标时段带日期的官方研究/论文列表，已见工程博客不替它。
- ERNIE [旧中文 Blog](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)读到 6 月 30 日 4.5 正控，当前入口跳到新版主页；[Paddle 仓库](https://github.com/PaddlePaddle/ERNIE)的 ERNIEKit v1.0 是 6 月粒度，下一修订 9 月，不当历史论文流。MiMo 官方历史首页只能近邻到 12 月 17 日；[7B 官方仓库](https://github.com/XiaomiMiMo/MiMo#updates)5 月 30 日最后具名更新，[VLM 仓库](https://github.com/XiaomiMiMo/MiMo-VL)的后续 2508 月后缀不当具体日。两者缺当时带日期的研究列表；以后凭当期快照或具名新原件定点。
- MiniMax [现 News](https://www.minimax.io/news)返回框架导航，[Agent Research](https://agent.minimax.io/docs/techblog)最老可见是 2026 年 9 月，英文 Blog 的近邻仅 2026 年 6 月 1 日；需当期中英技术目录片或具名原件，不能以这些页面断言本窗无事件。智谱 [Research 当前首屏](https://www.zhipuai.cn/zh/research)到 2025 年 12 月，最近存档 2026 年 6 月 28 日；和已证 VLM 发布分开记，不证明 7 月索引已经核全。
- 混元按既有停查，不发请求、不用任何替代入口、不把停止记成零命中。其余每日来源仍须独立回读与记录。
