# 2024-01-20 Daily｜发现与首批准入

接力 `ASD-DAILY-2024-0102-RELAY`。本报告（2024-01-20）来源窗为前一个北京时间自然日 2024-01-19，UTC `[2024-01-18T16:00:00Z, 2024-01-19T16:00:00Z)`。本对话负责作者续接，非作者收据另记。

复验共享 [20240119050021 原档](https://web.archive.org/web/20240119050021id_/https://arxiv.org/list/cs/new)，本地 1,162,663 bytes，SHA-256 `147dedfdc2227a01c102fc700d4d0f175b77704c331556a435ab892ccd71c98b`。页内标题为 Computer Science 的 new 列表，dateline 与三栏为 Fri, 19 Jan 24；05:00:21Z 是捕获时刻，不是单篇发布时刻。New 1–311（311）、Cross 312–365（54）、Replace 366–580（215），页首尾共 580 个唯一 ID，首项 `2401.09426`、末项 `2401.09242`。用推理调度、偏好/数据、约束解码、多模态时间及生命周期主题作有界题名补检，再按原题摘判断；不逐读整版，不使用 Catchup。

| 材料 | 初判 | 准入／排除理由 |
| --- | --- | --- |
| [N85 DistServe](https://arxiv.org/abs/2401.09670v1) | 拟入选，深入 | 混部造成 prefill/decode 互扰且分享同一并行配置；按 TTFT、TPOT 两个约束划分容量并把 KV 跨边界传输纳入布置。须比较负载形状、带宽、GPU 数与 SLO 口径；以 v1 证据为准，不能从 6 月最终稿移数字。 |
| [N129 Crowdsourcing / LLM 标注聚合](https://arxiv.org/abs/2401.09760v1) | 拟入选 | 单标签者排名不代表聚合质量；比较人群单标注、多个标注聚合与人机混合。须查真值及同预算 oracle 口径。 |
| [N171 视频时间幻觉](https://arxiv.org/abs/2401.09861v1) | 拟入选 | 把事件是否确实出现在片段与答句质量分开，外部视觉时间定位给问答附证，检查误定位反例。 |
| [N210 SGCD](https://arxiv.org/abs/2401.09967v1) | 拟入选 | API 不返回 logits 时传统受限采样不可用；将输出当草图、交可控的小模型改写，语法合法与正确语义分验。 |
| N231 状态风险判读 | 只拟复核防御聚合 | 只比较事后评估、人类共识和防御反馈，不提取攻击、危险交互轨迹或可复用提示。 |
| [N247 条件推理与代码表示](https://arxiv.org/abs/2401.10065v1) | 拟入选 | 把条件状态用对齐的普通代码与自然语言共同表示，对照少样例和变量状态追踪；与多给信息及代码质量的差异需分离。 |
| [N285 结构化输入的语义错误评测](https://arxiv.org/abs/2401.10186v1) | 拟入选 | 流畅度不能支撑字段事实；实验用人工及模型 token 级标注对照两种判分角色和误差。 |
| N183 / N112 / N239 / C318、C323、C346 | 范围与安全排除样本 | N183 题摘整理硬件分类及指标，无新对照；其余不提取入侵、病毒或生物设计内容，保仅原榜位置复核。 |
| R484 / R512 / R552 / R557 / R564 / R570 | 待精确差分 | 先核准确发布版本，再辨工具选择、GPU 调度、防御信号、长度伸缩、忠实性和翻译目标的实质变化。 |

本次未将相关工作上更早出现的通用 PD 思想当 DistServe 专属创新，也未把原榜当全球首发的完整目录。机构固定来源、触发、其余主题命中和非作者校准仍待处理；混元继续暂停。

## 首批准入交接：六个 New 和代表排除

作者已定点重读上表 N85、N129、N171、N210、N247、N285 在同期原榜的完整题摘，对照位次与链接；六个 v1 先交独立校准，不视为完成证据或最终候选池。建议校准时核：

| 原榜拟入选 | 需要保留的增量及读证对照 |
| --- | --- |
| N85 DistServe | 从混部改为两阶段各自并行与资源配额，用同时满足 TTFT/TPOT 的每 GPU goodput 判断；正式证据比同负载的混部、跨机 KV 通信和排队反侧，不采最终会议版替代 v1。 |
| N129 Crowd/LLM label aggregation | 判断对象应是最终聚合标签而非单个标注者；验证加入同源模型标签是否有互补而非仅多投票，核 gold、标签数量及成本和模型弱时的反侧。 |
| N171 Temporal Insight Enhancement | 分开视频是否存在某事件、其时段位置及语言回答；核 Charades-STA 标注能支持哪一种输出，并比有无外部时段证据及错定位，不直接等同根治幻觉。 |
| N210 SGCD | 无 logits 时保留黑盒输出草图，把形式约束交本地辅助模型；封闭信息抽取、成分解析要分别验格式、语义及第二路径代价，不把规范化当生成正确性。 |
| N247 Code Prompting | 在普通条件推理中对读 NL、NL+对应代码、代码质量变化及变量跟踪对照；区分表示组织与额外信息，既不称必须执行代码，也不外推任意推理任务。 |
| N285 Data-to-Text semantic errors | 参考文本的一致性不能替字段事实；以 token 级错误证据分开人类和 GPT-4 评审，并核同一输入、聚合单位及不一致方向。 |

代表排除已读完整原榜题摘：[N183 硬件综述](https://arxiv.org/abs/2401.09890v1)列 GPU、FPGA、定制架构及指标，摘要既没有可直接核的公共负载对照，也未提出改变训练/推理硬件选型的定理；[N167 EDAF](https://arxiv.org/abs/2401.09856v1)实际改的是 5G 数据平面分段/对齐延迟，不是模型服务的延迟分解验证；[N222 Morphosyntactic IE](https://arxiv.org/abs/2401.10002v1)以词法句法模式和远监督做关系抽取，没有进入基础模型生成约束的实际对照。上表敏感项不在这一批准入；仅保留位次，不使用可操作内容。续批的相关替换、其它主题及机构仍按此日继续，不要求非作者先审尚未交接部分。

首批确版入口已可用：[DistServe](https://arxiv.org/html/2401.09670v1) §§3–4/6，[Crowd/LLM](https://arxiv.org/html/2401.09760v1) §3.1–3.3，[Temporal Insight](https://arxiv.org/html/2401.09861v1) §§3–4，[SGCD](https://arxiv.org/html/2401.09967v1) §§2–3/6，[Code Prompting](https://arxiv.org/html/2401.10065v1) §§4–5，[Data-to-Text](https://arxiv.org/html/2401.10186v1) §§3–5。本段是证据位置，不把定位计为审阅完成。

## 续批：机构工程、精确 Replace、主题补检

| 拟入选 | 具体增量与复核边界 |
| --- | --- |
| [Meta Cinder/Lazy Imports](https://engineering.fb.com/2024/01/18/developer-tools/lazy-imports-cinder-machine-learning-meta/) | 官方 HTML 的 `article:published_time` 与 JSON-LD `datePublished` 都是 2024-01-18 17:00:42Z，即北京 01-19 01:00:42；页面显示日为 01-18。[PEP 690](https://peps.python.org/pep-0690/)已公开 Lazy Imports 与 Cinder，非当日创新；此次实际增量是训练启动的使用边界：初始化允许省导入，注册副作用依赖需要排查，并在第一批前关掉。只核技术公告的阶段边界与指标，不将 Time To First Batch 或 Notebook 启动当稳态吞吐；公布的最大改善不等同全体工作负载。 |
| R484 [MetaTool v3](https://arxiv.org/html/2310.03128v3)→[v4](https://arxiv.org/html/2310.03128v4) | 重要修订待校准；v4 提交 01-18 18:57:10Z 与 01-19 原榜相符。v3 表 3–6 对 v4 表 2–5，v4 的工具使用意识及相似/可靠选项比较列出 0/5-shot 两种口径，双工具另拆可选数与强制两项，并补附录表。被测模型数与表结构改变，不把 v3 到 v4 的分差作同口径提升，不重计母事件、不推执行成效。 |
| [N137 Audio Hallucinations](https://arxiv.org/abs/2401.09774v1) | 原题摘：为缺少音频支持的声音描述单独标注，再比较音频-文本分类器的检测能力；拟核人工 1,000 句人口、标签单位、随机/零样本/微调以及划分独立性。只报告声画证据，不泛化所有多模态幻觉。 |
| [N145 Wavelet-Guided Text Inversion](https://arxiv.org/abs/2401.09794v1) | 不把每个 DDIM 步都付全量 null-text 优化：用频率信号决定应保留的迭代区间，且初始化也改变。需查频率端点和 NPI 各自贡献、编辑与源结构质量、计时是否包含反演和完整生成；仅通用图像编辑。 |
| [N189 Deep Back-Filling](https://arxiv.org/abs/2401.09910v1) | 固定观察预算只看 HPC 队头会阻塞后来的可排任务，头尾分视可曝光新到任务。拟核同窗口大小、等待时间与利用率/公平性；只借鉴观察设计，HPC trace 模拟不是 LLM 训练集群性能或上线许可。 |
| [N208 Dynamic Code Completion](https://arxiv.org/abs/2401.09964v1) | 良性代码补全可把浅层已经足够与继续也不易给出有用 token 分开；核层跳过和停止规则是否分别比较、准确率/拒答率/ROUGE 与 wall time 分开。仅良性完成任务聚合，不扩展到漏洞或攻击。 |
| [N216 WorldDreamer](https://arxiv.org/abs/2401.09985v1) | 视觉序列的 mask token 联合生成接受多模态条件，核同一模型的条件任务、关键时空分解和跨域证据；不从生成视频改善推出可规划、因果物理或控制稳定性。 |
| [N302 AutoFT](https://arxiv.org/abs/2401.10220v1) | 不是固定正则留住预训知识，而是拿小 OOD 验证组选择训练损失权重和常规超参；查验证和独立 OOD 测试身份、搜索预算以及没目标分布样本时的反边界。 |
| [N303 ViSFT](https://arxiv.org/abs/2401.10222v1) | 图文预训练后面向细粒度 region 等监督联合适配，区分 in-domain 训练与 OOD 评价；核基础视觉模型、任务混合消融、4.4B/硬件范围，不能因多任务得分直接确认所有视觉基础模型获益。 |

此段只交增量准入，不代作者证据；N137/N145/N189/N208/N216/N302/N303 均已读原榜完整题摘。相邻边界：N39 的低精度硬件可靠性有实际机制，是否能迁移到目标大模型加速器尚要看工作负载，不按名称排除；N15/C353 以及 N207/N223/N246/N273/N306 已定位并读题摘，需做重合、早稿或对照点判别，非外部阻塞。筛到 New/Cross 位次 365；未将其余论文变成待逐读全文队列。

防御限定补充：[N231 R-Judge v1](https://arxiv.org/abs/2401.10019v1)的安全可用增量是独立评判已完成的记录、与人类共识分开汇总，而非代理在线执行；如独立准入，只核人群、模型聚合指标及离线判断不等实时拦截。不收交互示例、操作或复现细节。R552 已按 [arXiv 版本元数据](https://arxiv.org/abs/2401.05566v3)锚定当窗为 v3（提交 01-17 20:26:01Z，归属以 01-19 Replace 为准）；版本元数据不证明防御结论或新增机制，不把 v1/v2 回填，仅留可独立核的防御聚合修订信号，不采开发或复现实验流程。

| Replace 代表排除 | 实际比较范围及处置 |
| --- | --- |
| R512 FIKIT [v3](https://arxiv.org/html/2311.10359v3)→[v4](https://arxiv.org/html/2311.10359v4) | v4 提交 01-18 16:47:43Z；两精确 HTML 地址实际返回相同大小，所抽的 197 个正文段/标题/表文本一致。未见改变 kernel 识别调度或效果的证据，初排；不声称逐字 PDF/附件一致。 |
| R557 E²-LLM [v1](https://arxiv.org/html/2401.06951v1)→[v2](https://arxiv.org/html/2401.06951v2) | v2 提交 01-18 02:18:43Z；解析的 107 个正文段/标题/表文本、七张表单元格一致，未见改变长度或资源结论，初排。 |
| R564 自我解释忠实性 [v1](https://arxiv.org/html/2401.07927v1)→[v2](https://arxiv.org/html/2401.07927v2) | v2 提交 01-17 20:14:05Z；144 个渲染段/表/标题中可见差异只有题名，未新增忠实性对照，不重报。 |
| R570 CPO [v1](https://arxiv.org/html/2401.08417v1)→[v2](https://arxiv.org/html/2401.08417v2) | v2 提交 01-18 09:31:28Z；方法、模型训练和比较段有措辞改写，主表和附录合计 15 表的单元格未变，未观察到目标/选择或结果的新差异；不把后来的 v3/v4 内容提前。 |

## 每日来源：已查切片和恢复点

下列是本次可复查的阶段停点（2026-12-03 21:31 +08:00），不把列表空白和接口不可用当完整零命中。官仓查询统一 `since=2024-01-18T16:00:00Z&until=2024-01-19T15:59:59Z&per_page=50`，仅默认主线。

| 来源 | 实际入口与停点 | 当前处置 |
| --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)解析 1,441 项，到 2015-12-11；相邻 01-16 治理更新→01-25 embedding/API，无 01-19 发布行。 | 可见研究/系统切片已查；不拿 RSS 日期模板定上线时刻。 |
| SRC-ANTHROPIC | [官方 Research](https://www.anthropic.com/research)和 News 实取，无法在可提取 Research 日期切片里定位 01-19；[邻近 01-17 旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)本次请求超时。 | 未闭；仅定点恢复当日有效历史目录或可绑定时间的具名正文。 |
| SRC-GOOGLE-AI | [Google Research 一月档](https://research.google/blog/2024/01/) 01-18→01-23；[ASPIRE](https://research.google/blog/introducing-aspire-for-selective-prediction-in-llms/)明确回顾 Findings EMNLP 2023 论文，非新机制发布。[DeepMind Publications p6](https://deepmind.google/research/publications/page/6/)尾部 01-20→01-17，[p7](https://deepmind.google/research/publications/page/7/)首 01-17 向旧；[News p9](https://deepmind.google/blog/page/9/) 2 月向旧至 01-17，[p10](https://deepmind.google/blog/page/10/)余下的两条一月卡片实际为 01-04、01-02。 | 以上切片无当窗可见技术入选；不泛化为 Google 全部发表。 |
| SRC-META-AI | [Engineering 一月档](https://engineering.fb.com/2024/01/)仅列 01-18 Cinder 与 01-11 访谈；Cinder 用官方时间归 01-19。[FAIR Publications p20](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=20) 的 01-25→18→09→06（p19 到 01-25）；01-18 两个近邻都是多层光学/纳米光子逆设计工具类，非本项目。Llama 3 在训练/算力计划不是当日权重、论文或执行数据；[官方模型发布](https://ai.meta.com/blog/meta-llama-3)为 04-18。 | 机构两块已查；一项工程拟入选，不拿路线图作发布。 |
| SRC-QWEN | [官方 blog RSS](https://qwenlm.github.io/blog/index.xml)解析 44 项，临近窗后 01-23 Qwen、01-25 Qwen-VL；Qwen、Qwen-VL、Qwen-Audio 三官仓主线查询各返回空数组。 | 已查此切片，未见当日技术动作。 |
| SRC-DEEPSEEK | DeepSeek-MoE、DeepSeek-Coder、DeepSeek-LLM 官仓主线各空；[Transparency](https://deepseek.com/en/transparency/)索引有记录但另一入口请求 429。 | 官仓切片截止；仍需可定日的当期模型发布记录，不把主线零提交当全部发布为零。 |
| SRC-MOONSHOT | [平台 changelog](https://platform.kimi.com/docs/changelog)可见，但本次未取到 01-19 条目；[邻近旧主页](https://web.archive.org/web/20240118022123id_/https://www.moonshot.cn/)超时；具名 Kimi-API-Demo 官仓路径 404。[团队回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确平台公测 01-31，不能作当窗发布。 | 未闭；需同期有效官方技术目录/原件，404 不证明没有公开。 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停。 | 不访问、不恢复；授权前无下一步。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 和 [发布档](https://docs.z.ai/release-notes/new-released)可取、此次日期解析无 2024-01-19 切片；01-19 旧站存档请求超时；ChatGLM3 主线空。 | 仍需 01-19 技术归档或带时点的原始制品；不写全站零命中。 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 与[方舟 2024 发布档](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)可取，未定位到 01-19 旧品牌技术条目。 | 待有效同期技术公告、论文或可定位官仓版次；不扫描 AI for Science。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)首屏为 2026 年，ERNIE 主线空。实读[千帆一月档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) 01-22→19→18；01-19 仅帮助/价格文档重排及 ERNIE Lite 响应头说明，未披露可核的接口行为变更。 | 千帆当日两行排除；ERNIE 历史博客切片需 01-19 有效索引或原件。 |
| SRC-XIAOMI-MIMO | [官仓元数据](https://api.github.com/repos/XiaomiMiMo/MiMo) `created_at=2025-04-26T09:31:17Z`。 | 不适用目标 MiMo 项目，不代替小米所有工作。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog) 与[中文 News](https://www.minimax.cn/news)取到当前页，未建立与 01-19 相邻的有效旧索引；[厂商回顾](https://www.minimax.cn/news/%E9%80%9A%E7%94%A8%E5%A4%A7%E6%A8%A1%E5%9E%8Babab65%E7%B3%BB%E5%88%97)只能将 abab6 指到一月，不能证明 01-19。 | 需当期技术目录或可定日具名正文；不把月级或近邻日期挪到当窗。 |
| SRC-ARXIV | 见起首原档、首批/续批、五项已定点比较的 Replace 及代表排除；R552 未展开到操作内容。 | 另见下段具名清点与准入，不扩大成 580 篇独立论文审计。 |

## 末批具名主题：独立证据已通过

本段定点处理上文已留的 N15、N39、N207、N223、N246、N273、N306、C353，没有新增广表范围。保留准入时的原问题；七项已进入[日报 §3/4](../../20/README.md#3-候选与判断)，[非作者末批证据](INDEPENDENT_EVIDENCE_FINAL.md)确认通过。与前 16 项互不重复。

| 原榜线索 | 进入证据审阅的实际问题 |
| --- | --- |
| [N15 Voila-A](https://arxiv.org/html/2401.09454v1) | 把用户给出的视线作为条件而不是把它当模型自身注意力热图。区分 LN-COCO 指针轨迹代理和实际 gaze 传感；Table 3 对照同模型的融合方法，Table 4 划开训练差异。不把视线当用户真实意图或权限，不采个人轨迹。 |
| [N207 CustomVideo](https://arxiv.org/html/2401.09962v1) | 仅普通对象：把多个参考对象组成共现样本，另为对象背景与相互混淆加空间约束。Table 2 比去共现/背景分割等条件，需和单对象指标、跨帧一致性、基线各自数据量区分；不采人物身份仿制。 |
| [N223 Explicit CoR / Visual Question Generation](https://arxiv.org/html/2401.10005v1) | 把询问和取信息分开作对照，有可用反侧而不采“更会推理”宣传。Table 2 OK-VQA 带问 11.21 对链内不问 8.44，但直接无 CoR 为 18.72；A-OKVQA 带问 7.50 还低于链内不问 7.96。需查答复来源和预算，不称提问普遍优于直接回答或证链忠实。 |
| [N246 DiffusionGPT](https://arxiv.org/html/2401.10061v1) | 目录选专家而非改变单个生成器；Table 1 随机专家、无反馈路由及反馈路由提供渐变对照，需看专家集合/路由预算、人评与同一审美评分器的依赖；后来的更名 v2 不读回本窗。 |
| [N273 Motion-Zero](https://arxiv.org/html/2401.10150v1) | 不训练时把普通对象的外给轨迹、区域对齐和跨帧一致性拆为不同接口；§5.3 要核同基座的增量而不是合并所有基线。视频中的对象跟随不证明真实控制。 |
| [N306 Language-driven Video Inpainting](https://arxiv.org/html/2401.10226v1) | 将文本指代、隐式定位、跨帧修补分成不同责任；§5.2/5.3 直接与交互任务的输入不同，Table 4 比结构配方，掩码监督不等部署时拿到人工掩码；原文明确含语言歧义失败。仅普通视频编辑比较。 |
| [C353 FreGrad](https://arxiv.org/html/2401.10032v1) | 子带表示更短，但整段声码器仍要量质量和 CPU/GPU RTF。Table 1 GPU RTF .29 和 WaveGrad 相同，MOS 4.12±.11 vs PriorGrad 4.19±.10 不可当无损等效；单一 LJSpeech 说话者，限声学基准汇总、不生成音频。v1 提交 01-18 14:57:25Z、[arXiv DOI](https://api.datacite.org/dois/10.48550/arxiv.2401.10032) `arxiv.content/findable/registered=2024-01-19T03:11:09.000Z`，与 CS Cross 公告日一致，不代其他学科覆盖。 |

代表排除：N39 的精确版 §IV/Tables I–IV 只有 LeNet-5/AlexNet 和 FPGA 硬件的量化、可靠性、面积/时延比较，没有目标训练/推理栈或大模型计算的证据，也没给到可迁移的误差保证；相较 N183 的综述排除理由不同。仅保留这条防御聚合及范围判定，不保留故障制造流程。R552 维持前文安全与版本元数据停点，不作为新增正面材料。

## 终轮来源停点

以下补核取代上表同入口的早期停点，目标窗仍只有北京 01-19。已具备的定点查询、读取、版本比较和日期归属均已做；初次明确的 403/429 不重试、不绕限。有完整来源切片则只确认该切片；未返回实体、缺公开时点或缺安全可引用防御差分的项目均不是普通待办，也不支撑无遗漏结论。

- **Anthropic：** 回放实际读到 [01-19 23:41:01Z Research](https://web.archive.org/web/20240119234101id_/https://www.anthropic.com/research) 与 [23:42:41Z News](https://web.archive.org/web/20240119234241id_/https://www.anthropic.com/news)，均为北京 01-20 清晨捕获，非条目日期。两列表最新可见卡片均署 01-14，Research 下一条 12-07、News 下一条 12-19；本窗没有新增可见机构发布。R552 是独立的 arXiv 修订事件，不搬回机构署期。
- **R552（只读防御）：** [v2](https://arxiv.org/abs/2401.05566v2)（01-12 02:34:39Z 提交）对 [v3](https://arxiv.org/abs/2401.05566v3)（01-17 20:26:01Z 提交；01-19 Replace #552）。仅比较版本历史、可见勘误标记与规范化摘要；两版摘要相同，未见独立可引用的防御汇总更正或测量差分。这不证明全文无变化。只留版本与安全边界，不纳入候选/Books，不读取攻击或复现流程；只有可独立引用且绑定 v3 的公开防御汇总勘误，写明同口径评价差分时才重开本项。
- **Google：** 除已核博客、DeepMind 日期索引和 News 外，[Google Research Publications 2024](https://research.google/pubs/?category=2024&sort=publication__year)正确选中年筛选，首屏 1–15/730（49 页），只给出版年排序；[01-21 同期 Pubs 回放](https://web.archive.org/web/20240121034215id_/https://research.google/pubs/)有 1–15/15,225 的列表，但首屏不提供发布到日的索引；[01-18 回放](https://web.archive.org/web/20240118124302id_/https://research.google/pubs/)未返回可用日期列表。只缺 Google Research 日时钟或有可绑定版本的具名原件，不翻全年以假充指定日。
- **Seed：** 实读[专用分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)，以官网的公开 US/CN locale 分论文 type 1 与技术博客 type 2，按真实返回 token 至 `has_more=false`。论文 US 19/18/10，共 47 个唯一实体（声明 52）；CN 0/0/0。博客 US 2/0（31）、CN 2/0/0（43），可见日期最早十月。本窗论文目录只有 `ArticleID=28`，`PublishDate=1705593600000`＝01-18 16:00Z＝北京 01-19 00:00；以原始 ExternalLinks 核为 Depth Anything。按实际实体停，五篇论文及博客未返实体不能算已经查过，不据空数组签无遗漏。
- **Depth Anything 日期反证：** [v1](https://arxiv.org/abs/2401.10891v1) 提交 01-19 18:59:52Z，已越北京时间 01-19；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2401.10891) 为 `arxiv.content/findable`，登记 01-22 02:40:36Z，且 [01-22 原榜](https://web.archive.org/web/20240122050251id_/https://arxiv.org/list/cs/new) #291，作者[仓库](https://github.com/LiheYoung/Depth-Anything) 01-22 01:09:25Z 创建、无该窗 tagged release，项目 [GitHub Pages 仓库](https://api.github.com/repos/depth-anything/depth-anything.github.io) 01-21 18:27:53Z 创建（北京 01-22）。[作者项目](https://depth-anything.github.io/)与官仓的发布链不支持北京 01-19 论文、权重或代码公开。现行 [HF Space 历史](https://huggingface.co/api/spaces/LiheYoung/Depth-Anything/commits/main)先在 01-18 建立，[01-19 的平台员工 PR 与合入](https://huggingface.co/spaces/LiheYoung/Depth-Anything/discussions/2)是制品准备时钟；[最邻近可定位回放](https://web.archive.org/web/20240122103818id_/https://huggingface.co/spaces/LiheYoung/Depth-Anything)已实取，能见项目及嵌入是 01-22，不能证明 01-19 当时公开。Seed/HF 的 01-19 日标签留作反证记录，不立本窗候选；仅带时间的同期公开 demo/正文/权重原件或能绑定版本的公开记录可重开其相应事件，不改现有归属或其他日报。
- **其余外部保留：** DeepSeek 三官仓 releases 均为空，且[官方 API 更新档](https://api-docs.deepseek.com/updates/)公开历史所见最早 2024-05-17，01-13 的旧主页只有站壳；先前 Transparency 访问 429 不重试。Moonshot 的 [01-18 旧主页](https://web.archive.org/web/20240118023224id_/https://www.moonshot.cn/)和 Z.ai 的 [01-19 旧主页](https://web.archive.org/web/20240119094054id_/https://www.zhipuai.cn/)现能回放但无当时技术索引。Seed 旧论文目录的近回放在 2025-08，旧方舟入口近回放在 2024-02，不补缺失实体。百度 ERNIE 的 page/2 与 archives/2024 实回相同 2026 首屏切片，旧博客不是千帆产品档。MiniMax [中文 p9](https://www.minimaxi.com/api/news?page=9&locale=zh)实际 `hasMore=false`、五行中最早 2024-10-23；[01-12 旧站](https://web.archive.org/web/20240112065154id_/http://minimaxi.com/)仅占位页。以上仅在取得目标日有效发布记录或具名同期技术原件时重开 §2 对应范围。混元按用户暂停，没有访问，不经自动补检恢复。
