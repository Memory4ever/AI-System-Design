# 2023-11-29 Daily 发现与首批校准

BJT 来源窗 2023-11-28，即 UTC [11-27 16:00, 11-28 16:00)；查阅始于 2026-12-11（北京时间）。启动无已有本日稿/停点。不使用 Catchup；混元暂停。

## CS 发现范围

[Exact CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231128&to=20231128&output=json&filter=statuscode%3A200) HTTP 200，72 个回放索引行。实际完整 [05:29:08Z](https://web.archive.org/web/20231128052908id_/https://arxiv.org/list/cs/new) 2,091,912 bytes、SHA-256 `567c4583ee4ccf8f732fa9f40cf80b5de14bef2171e833557030545d74d60f66`；[15:48:22Z](https://web.archive.org/web/20231128154822id_/https://arxiv.org/list/cs/new) 2,091,881 bytes，两份栏名均 Tue 28 Nov，New #1–610、Cross #611–692、Replace #693–1035，末件 2311.14650。榜首标明为 Fri 24 Nov 到 Mon 27 Nov 来稿；[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)将 Mon 27 20:00 EST 公告映射到 BJT 11-28 09:00。用原榜绑定事件，不用提交日期。

按 CL/LG 的基础模型、上下文、强化/后训练、蒸馏、位置、评估；AI/MA/IR 的 Agent/RAG/协作；CV/RO 的多模态、生成、world model；DC/AR/PL/OS/PF 的 GPU、量化、并行、服务与 runtime 搜标题，同时补摘要中的 pipeline parallel、KV cache、speculative、VLM、MoE 与 RAG；解析到 #1035。完整题摘仅对进入范围/贡献判定者读取；宽榜及关键词结果不是候选池。保留初筛和未完成项，不由搜索摘要作证。

## 交叉校准首批

| 榜位与原件 | 初步取舍 |
| --- | --- |
| #48 [QDIT](https://arxiv.org/abs/2311.14736v1) | 质量排序忽略覆盖；受控多样性改变筛选后最差任务表现，需核测试定义、选择器和平均/最差权衡。 |
| #49 [Positional Description Matters](https://arxiv.org/abs/2311.14737v1) | 从位置表示与数据编码两条路径拆开位数外推，提供算法性约束的受限证据，不当作通用数学推理。 |
| #53 [Distribution Shift for Reward Models](https://arxiv.org/abs/2311.14743v1) | 把 OOD prompt 与 OOD response 分开，检查排序准确率及校准是否在响应分布变化时先失效。 |
| #69 [AdaDiff](https://arxiv.org/abs/2311.14768v1) | 固定生成步数之外用输入选择预算；对比原质量、端到端花费和类别条件，不能只比较步数。 |
| #121 [AutoEval-Video](https://arxiv.org/abs/2311.14906v1) | 开放式评测不必只用单参考答案；逐样本规则换取更可验证的判定，核人工一致协议、误差和成本。 |
| #127 [MBR confidence pruning](https://arxiv.org/abs/2311.14919v1) | 用候选间置信关系减少效用函数调用，改变采样和评价预算。限定三语言对、效用度量及 bootstrap 条件。 |
| #295 [TORE](https://arxiv.org/abs/2311.15335v1) | 重复接收部分输入的 ViT 可分可缓存前段与重新聚合后段，不等同普通 ViT 任意中间层增量等价。 |
| #342 [Learning to Skip](https://arxiv.org/abs/2311.15436v1) | 非末端 early exit 的逐 token 路由；核层跳过与可达质量的真实训练/推理预算。 |
| #396 [SpotServe](https://arxiv.org/html/2311.15566v1) | 抢占改变并行组与已有请求所有权；以 token 提交和 KV 状态迁移替代整请求重算，分开拓扑映射、最迟迁移点和故障恢复。§6/Fig.6 分别比较抢占下重路由/重并行，费用与延迟不合并。 |
| #433 [MoDS](https://arxiv.org/abs/2311.15653v1) | 静态质量外加入目标模型当前失败作为“必要性”信号，与单纯去重/多样性不同；核控制、预筛预算与外部评估。 |
| #568 [ODE–SDE gap](https://arxiv.org/html/2311.15996v1) | 拟核 Thm 1 的有界光滑域及 Fokker–Planck 残差前提；实验显示减小差距可能伤及 SDE，不能把两采样器视为近似训练下等价。 |
| #582 [OccWorld](https://arxiv.org/html/2311.16038v1) | 将占用 token 与自车 token 作为离线联合预测对象，改变 world state 表示；§4 表 2 比较输入/辅助标注不同，不能上升为真实闭环安全。 |

- 高信号时序排除 #213 SVD：Stability 的[原作者 research 页](https://stability.ai/research/stable-video-diffusion-scaling-latent-video-diffusion-models-to-large-datasets) 原字段 `2023-11-21T18:00:00+0000` 即 BJT 11-22，链接[同题作者稿 PDF](https://stability.ai/s/stable_video_diffusion.pdf)；官方同期[发布页](https://stability.ai/news-updates/stable-video-diffusion-open-ai-video-model)也明确正文/代码/权重。11-28 新榜不是该核心训练链首公开；仅在发现两确版的实质新增后按当日事件恢复，不能仅按月度记录永久排除。
  追加定点比较：当前可取的作者 PDF 与 [arXiv v1 PDF](https://arxiv.org/pdf/2311.15127v1) 都为 30 页、文件不相同；p.3–5 的三阶段与 50k 步后保留数据筛选差异、p.6 UCF-101 表、p.7 Camera Motion LoRA、Appendix C 的关键帧剪切，以及 E.2.3 的 256→512、8 帧、50k 步、E.3 的 64 条条件图人工比较均在两个版本。差异页如 p.16→17、p.23→24 有重排，不当作新实验；当前可访问作者资产不单独保证 11-22 的每个字节。若存在同期存档的作者 PDF 或明确实质新增证据，只重开相应附录，不再处理已确认的同家族主机制。
- 窗内表外 [Pika 1.0 官方发布视频](https://www.youtube.com/watch?v=6b10jGNNbXQ) HTML `publishDate=2023-11-28T07:09:26-08:00`，BJT 11-28 23:09:26。发布说明是创建/编辑和分渠道 rollout，没有新增可审核的模型机制、训练或评价条件，作为具名产品排除，不把产品预告当技术报告。[Amazon re:Invent Trainium2 官方现场文章](https://www.aboutamazon.com/news/aws/aws-reinvent-2023-live?p=AWS-chip) JSON-LD `2023-11-28T16:38:48Z`，其[官方 press release](https://press.aboutamazon.com/2023/11/aws-unveils-next-generation-aws-designed-chips) JSON-LD `2023-11-28T16:25:00Z`，两者均 BJT 11-29，本窗不收。
- #19/#513/#594 医疗应用不纳入；#139 仅保留“防御有效性可能依赖预训练条件”的待防御范围核对，不采用实验中的攻击构造。他项如 #176 与 #285 暂只做范围和风险排除，不持久化操作方法。#89 工具组合的清理/混合/增广能力已读摘要，未给对照隔离工具机制；项目价值待核具体执行语义，不以工具名当贡献。

## 机构与修订补查

- DeepSeek-Coder [11-28 默认支历史](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-27&until=2023-11-28)页面实际显示 4 件，再按 BJT 筛出本日 [README commit](https://github.com/deepseek-ai/DeepSeek-Coder/commit/b5a433ae1b37f12821137308b6dc6152682954be) 15:07:01 与 [#57 合并](https://github.com/deepseek-ai/DeepSeek-Coder/pull/57) 15:20:11。#57 开帖时间 UTC 07:10:22，两个差分相同，均仅补 GGUF 的预分词 PR 和 exllamav2 GPTQ 兼容性链接；不是当天训练/评测能力新结果。#52 及另一 README commit 属 BJT 11-27，不重复计。
- **追加拟准入：** 同作者/适配线的 [exllamav2 #189](https://github.com/turboderp-org/exllamav2/pull/189) 机器可读开帖 11-28T06:52:05Z，早于 README #57，两者作为一项 tokenizer 兼容性提案审。PR 描述提案在 HF tokenizer 与 SentencePiece 间区分，而原 review 明示 Falcon 架构差异仍不能单靠 tokenizer 消除，作者表示未测 EXL2，维护者也提出代码加载安全及 optional 依赖。仅报告可核的当日限制。不带后续合并，不运行论文工件，不采用或复述不安全代码执行步骤。
- Google Research 11 月博客实际切片最晚显示 11-22；[11-28 Publications 回放](https://web.archive.org/web/20231128054532id_/https://research.google/pubs/)取得目录壳并识别出版本化 JSON `publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json`，仍缺能定日首发的可用目录字段。Meta、Anthropic 当日 Research exact CDX 空；此不证明零。Qwen 默认支网页在日期切片无结果，72B Chat 履历当窗无条，11-30 官方首发不进本窗。当前 Kimi、Z.ai、MiniMax 入口可取但无同期日级数据；ChatGLM3、ERNIE 限日 GitHub API 返回 403；Seed 年筛选 200，返回 12 计数但无实体。各机构仅在取得当日原始目录或技术正文后重开对应缺口。
- #900 [MiCRO v1](https://arxiv.org/html/2310.00967v1)→[v2](https://arxiv.org/html/2310.00967v2)完整 HTML 主体差分只见登记日期与 Initialize 拼写、误差反馈措辞变体；无方法、通信预算或结果变化，建议不收。
- #905 [Ring Attention v3](https://arxiv.org/html/2310.01889v3)→[v4](https://arxiv.org/html/2310.01889v4)全部表格单元格文字逐项一致；v4 在引言及 §5.2–5.3 明确同 BPT 实现、比较条件、InfiniBand 与 RL 对照出处，未新增表 5 证据。已在 v3 具备块传输/计算互相覆盖与原结果，建议只作版本说明，不记机制首发或额外性能。
- #831 [SMC v1](https://arxiv.org/html/2306.03081v1)→[v2](https://arxiv.org/html/2306.03081v2) 比对完整 HTML：§2.2 补明 proposal 支持上的重要性权重比，§3 将既有加权均值的“到归一常数为止”改为边际似然及未归一化后验积分的无偏表述。数学义未由此改变，不声称有限粒子的归一化估计无偏；保留为高信号解释性变更，待独立比对后再定是否达到重要修订。

## 恢复点

首批 12 项与上述具名排除交独立校准；#119、#348、#354、#394、#411、#468、#481、#486、#514、#555、#562、#597、#599、#610 已读完整题摘，继续贡献、较早作者发布线索与证据限定，尚未关闭。Replacement 重点 #724 PlanBench、#764 ControlNet、#773 Tuned Lens、#831 SMC、#900 MiCRO、#905 Ring Attention、#929 DynamiCrafter、#931 Addition、#981 UFOGen、#1003 Concept Sliders、#1019 LM-Cocktail，需区分已发版本及实质差分。机构逐日停点见[日报 §2](../../29/README.md#2-来源覆盖)，作者不签 §6。

## 追加确版修订校准包

以下从本窗原榜 Replacement 确认公布族和版号，再比两确版 HTML；列为重要修订时不重评原家族。

| 榜位与原件 | 具体增量与边界 |
| --- | --- |
| #724 [PlanBench v3](https://arxiv.org/html/2206.10498v3) → [v4](https://arxiv.org/html/2206.10498v4) | 拟重要修订。v4 重组基准、有 §6 题集难度分布和 §7 GPT-4、Instruct-GPT3 同窗对照，增加计划验证。Blocksworld Table 1 计划生成 206/600 与 41/600、成本最优 198/600 与 35/600；v3 是旧模型集合及 500 个例，不能把分母和任务协议变动归为模型改进。区分可执行、达标、最优及改名任务的效度；待核附录混淆命名材料是否保持结构与预算，不从任务分数推断真实长程 Agent 能力。 |
| #764 [ControlNet v2](https://arxiv.org/html/2302.05543v2) → [v3](https://arxiv.org/html/2302.05543v3) | 两版方法标题、公式规模及对应结果不变，表与说明中把误写 `PIPT` 更正成对应 `PITI`，并随参考条目重排改编号；这是对照归名修正，需独立抽核，不能据此宣称重新跑了基准或增加控制机制。 |
| #773 [Tuned Lens v3](https://arxiv.org/html/2303.08112v3) → [v4](https://arxiv.org/html/2303.08112v4) | 两版 42 个去重表格行一致，正文唯一差分为 GPT-Neo 引文写法及列出 Din 等同期近似工作待比。无本窗实验证据改变，拟排除，不拿 2025 年 v5/v6 替代。 |
| #929 [DynamiCrafter v1](https://arxiv.org/html/2310.12190v1) → [v2](https://arxiv.org/html/2310.12190v2) | 拟重要修订：从图像语义＋像素细节的方案和定性比较，增加正式训练策略、零样本定量、用户研究及注入通路消融。表 1 UCF-101 的 FVD 429.23 对 I2VGen-XL 571.11，但 KVD 62.47 对 58.59 反向；MSR-VTT 三列结果另列，不能合成“全面更好”。待核 Table 2 人评规模和 Table 3 的模型、窗口及训练因子，分开两个通路的作用、额外预算与评价冲突。 |
| #931 [Understanding Addition v3](https://arxiv.org/html/2310.13121v3) → [v4](https://arxiv.org/html/2310.13121v4) | 重要修订候选：已在 v3 的阶梯式注意和按位算法之外，v4 附录新增不同位数的训练损失表及机制组织（5/10/15 位终值为 0.009/0.011/0.031）。这些是训练损失，不是未见位数的外推准确率。待核新增定位是否从相关性变为干预性证据，限定单层合成算术设置。 |
| #981 [UFOGen v2](https://arxiv.org/html/2311.09257v2) → [v3](https://arxiv.org/html/2311.09257v3) | 拟重要评价修订。附录 A.4 的表 7–9 新增 SIDDM 定性及训练去噪步长 ablation：单步推理条件不变；训练 1000→250 的 FID-5k 为 32.92→22.5，但 CLIP 在 500 的 0.314 高于 250 的 0.311，不能把同一训练步长写成两指标都最优。继续核主表数据及训练目标、附录 125 的反向边界；不把参数改变说成改推理步数。 |
| #1003 [Concept Sliders v1](https://arxiv.org/html/2311.12092v1) → [v2](https://arxiv.org/html/2311.12092v2) | 拟重要评价修订。追加 §10–12 过程说明、SDEdit 时刻取舍、15 个 slider × 12 档位的评测，以及表 4 既有解缠目标的测试。表 4 P2P、Composition、Ours 的 Interference 分别为 0.33、0.38、0.10，而 LPIPS 为 0.15、0.13、0.06；限原编辑任务和属性测量器，不能外推无偏或通用保障。继续读表 4 样本口径与 SDEdit 曲线，区分隔离性与编辑强度。 |
| #1019 [LM-Cocktail v1](https://arxiv.org/html/2311.13534v1) → [v2](https://arxiv.org/html/2311.13534v2) | 数值、方法和标题一致，变化限引文和 blackbox 表头排版，拟排除；不同日期的 v3 不混入。 |

## 追加题摘准入线索

- #119 [代码语料清洗](https://arxiv.org/abs/2311.14904v1)：同代码任务换训练语料以程序可读结构作为实验变量；区分变量命名、模块化、计划注释、清洗失败率和合成预算。只限一般编程任务，不收集漏洞利用内容。
- #348 [选择性问答](https://arxiv.org/abs/2311.15451v1)：同一质量门槛下的回答覆盖率可检验不确定性是否可用；检查提取式和生成式各自基线，不把覆盖率当精度的同义词。#394 [ABEL](https://arxiv.org/abs/2311.15564v1)：分别训练检索与重排、交替传递监督，核 BEIR 无标签设定和迭代预算是否公平。
- #354 [MeshGPT](https://arxiv.org/abs/2311.15475v1)：图卷积量化词汇再自回归生成三角网格，区别于直接产顶点坐标与等值面后处理；[作者项目 PDF](https://nihalsid.github.io/mesh-gpt/static/MeshGPT.pdf) 可得但不代当日时间字段。#411 [UniRepLKNet](https://arxiv.org/abs/2311.15599v1)：大核与预处理必须分开归因；候选是用小核堆叠比较感受野/算术与跨模态边界，不是单项准确率。
- #481 [YUAN 2.0 确版 PDF](https://arxiv.org/pdf/2311.15786v1)：本榜确认 11-28 arXiv 公告，不移前日的技术发布。与[前日归属及仓确版](../daily-20231128/DISCOVERY.md#本窗机构写实续查)定点对照：已实读 11-27 官方仓 PDF 及 arXiv v1，非同一文件，但用于准入的 §3.1 表 1 和 §3.4 首级显存/带宽预测没有本窗实质新增。仅限这些机制证据，不宣称全篇逐字相同，也不证明同日权重可下载。作者拟排除为重复首发，若有具名实质新增只重开对应段。。
- #468、#514 对模型内视觉记忆与可更新外部名字检索分别校准；#555 需区分视频域的 transcript→指令替换和新时间标注，#562 检查逐层特征抽取的成本是否进入推理账，#597 区分 sketch 目标与原损失及实际复用代价，#599 重点看生成和反复纠错的预算、评估器是否独立。#610 Video-Bench v1 题摘只证实分层任务与自动工具；需读原表确定是评价失效证据还是仅扩任务。此段仍是待校准线索，不是最终入选。

Google Research 精确恢复更新：目录壳脚本声明的路径为 `/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json`（不是 `/static/`）。同名现站原件返回 HTTP 404；[正确历史路径回放](https://web.archive.org/web/20231128054532id_/https://research.google/static/data/publications-7bc6baf2a08de25e4dfecca1a8af3ac918c8225faec85810cb9c7375959c8e1d.json)与 exact CDX 在本次直连前置 TLS 失败，不能解释为未存档。若原 payload 能读取，先查实体与日期粒度，只在日级可定时筛本窗；或以同时期官方可定日叶页补相应主题。

Meta：[官方博客分页 7](https://ai.meta.com/blog/?page=7)的主体索引显示 11-16 Emu 到 11-30 Audiobox/Ego-Exo4D/FAIR，[分页 8](https://ai.meta.com/blog/?page=8)从 11-30 FAIR 周年延续；所见页面在 11-28 无编辑条，不代研究论文目录。百度：[当季官方说明](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-third-quarter-2023-results)确认 ERNIE 4.0 十月推出，[官方业务页](https://ir.baidu.com/baidu-general-business)列 11-01 对公众付费开放；两事件都不在本窗，也不能填补未恢复的当日技术源。检索含 `Moonshot/Kimi context` 与 `MiniMax/abab` 的限日项多回较新页面、外媒或对历史的回顾，未获可定窗机构正文，继续保留精确条件。

## Cross 栏追加筛选

原榜 #611–692 以实际相关主题筛：#621 ODE 核的 Gaussian process 仅能类比暂未给主线训练/采样命题；#630 的有效 p-value 依赖时间序列 RNN 的具体选择事件，不等同 LLM 风险校准；#640 两个区间矩阵反馈示例不声称适用 VLA；#669 仅离散混合网络；#686 仅退火模拟的医学应用；#691 是流体仿真 JAX 多 GPU，据该工作负载不采为分布式 LLM 加速；#692 为量子纠错任务，变码距泛化不等于语言任务上下文外推。明确范围外不继续查早期公开，医学/双用途条目不留做法。

#645 [LLM Volatility v1](https://arxiv.org/html/2311.15180v1) 可作为窄评价候选：§3.2/§4 的新闻情感分类重复实验说明在这一设置下，即便温度为 0 也要验证输出/标签的实际可重复性。LLaMA2-7B 是单标题、四档温度每档三次，GPT-3.5 使用每提示 50 标题的另一种格式且只比较两档；字符串规则提取也属于测量误差来源。只保留同模型重复试验的观察，不用稿件的解释猜测认定具体硬件/服务原因，不采用投资策略或收益结果。待独立校准其局部反证是否足以进入准入表。

## Books 的待比较位置

当前有效路径改为 [终核入口](#终核入口)。

11-28 北京时间窗当前新增证据已写入 [日报 §4](../../29/README.md#4-证据与知识整合)：SpotServe、ODE–SDE gap、OccWorld。源 2.0 已作首发布去重；其余 9 项首批、具名版本和追加题摘沿[恢复点](#恢复点)继续。独立校准与共享 Books 均未签。

SpotServe 的暂定唯一 owner 为 `INFER-SCHEDULING`，[Ch56 抢占先定义状态恢复](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界)已经讨论保留、swap、offload 和重算的恢复费用，[不规则 TP 小节](../../../../../books/part-05-inference-system/56-inference-scheduling.md#不规则-tp-恢复还要重新平衡-head-与-kv)已经论证重并行要核存活状态、请求前沿与目标布局。后续只比较本论文的外部设备撤回、解码步提交和范围重配置是否提供不同的、可证的持久边界；不因出现“重排与缓存”就提新增段。若非作者确认确有差异，先报主对话协调唯一 owner，作者不写共享文件。

## 终核入口

- [逐项 §4](../../29/README.md#4-证据与知识整合)含 43 个 arXiv 首发、12 个重要修订、1 个 exllamav2 兼容提案，原「恢复点」为历史记录。独立复核从首批 12 项及代表排除进，再核全表。
- 已闭合当窗 CS 三栏、OpenAI RSS、DeepSeek #57 与 exllamav2 #189 同族对照、Pika 产品公告切片。[DeepMind 选择档](https://deepmind.google/research/publications/page/8/)未列本日，不代表全机构。RaE 的本窗 arXiv v1 公告不覆盖较早的 ICLR 公开疑点，沿 [11-28 日报 §5](../../28/README.md#5-缺口与下一步)定点恢复，不跨日重复计。
- SDXL Turbo 的[公告](https://stability.ai/news-updates/stability-ai-sdxl-turbo)和[研究页](https://stability.ai/research/adversarial-diffusion-distillation)的 meta/JSON-LD 发布字段为 11-28 UTC 19:07/20:06，即 BJT 11-29 03:07/04:06。HF [仓履历](https://huggingface.co/api/models/stabilityai/sdxl-turbo/commits/main)实读 38 条，`64e04a84` 的 Git 时钟是 11-28 23:45:26；[精确树](https://huggingface.co/api/models/stabilityai/sdxl-turbo/tree/64e04a84ef23c322267faa8898f1bc76bbbdc162?recursive=true)存在 13,875,721,944 字节的权重，较早 c301c7f 与 d7f3591 无权重。未下载制品；版本 README 论文还是 TODO，后查能读 commit 不证当时公有。
- [Qwen-VL README](https://github.com/QwenLM/Qwen-VL)写 11-28 单模型 DocVQA 宣称；[正式榜](https://rrc.cvc.uab.es/?ch=17&com=evaluation&task=1)同名 generalist 是 12-07。版本 API 403，网页回放未绑定当日 README 对象；仅作具名排除，不把公告时间、入榜时间和模型下载混成一个事件。
- 高信号 New 排除：#41 只验证财报问答的解释器组合，非通用程序执行正确性；#50 AutoKG 完整题摘仅初步小规模，未隔离图关系相对向量检索的工程条件；#78 情境固定，不能推代际普遍公平；#89 v1 的噪声 chrF 表只测复制罕词/表情，不隔离真实数据清洗与训练效率；#115、#128、#143 限条件分割、描述编辑、点云任务，未改变本表通用采样/表示的采用边界；#383、#431、#435、#493 只保留局部矢量、图像搜索/逆问题、遥感范围判断。医疗、双用生物及可操作安全主题只作非操作性排除。
- 追加 Replacement 排除：#744 v2/v3 的完整段落、图注、表格规范化一致；#910 的 57 行表格不变，调整命名与实现说明；#922 的 21 个表格行及图注不变，只有代码链接和论述扩写，不授新的覆盖保证。#874 已试确版 HTML 与 PDF，均 404，按防御范围保留，不从缺失证明无变更。其它高信号排除与复核端点见本页上半部分和 [§5](../../29/README.md#5-缺口与下一步)。
