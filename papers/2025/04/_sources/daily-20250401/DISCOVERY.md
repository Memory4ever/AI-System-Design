# 2025-04-01 Daily 发现与准入交接

窗口：北京时间 2025-03-31。作者只维护该日正文和本目录；本日正常做 Books 判断，阅读唯一 owner 的现有论点，拟改先提交 PRE，由主协调另行协调共享书稿写入。不查混元、Catchup、当期 Daily 或 Weekly，不调整已归属旧候选。首次校准不等于证据验收。

## 原榜与停点

- [官方 CS 原榜的历史快照](https://web.archive.org/web/20250331055958id_/https://arxiv.org/list/cs/new)实际获取 HTTP 200，表头为 Monday, 31 March 2025；渲染列出 383 New、54 Cross、230 Replacement，本地计得 667 对条目。快照摄取时间不是候选发布时间，New 和 Replacement 分别核精确版本，不逐项审 667 条。
- 独立边界：纽约为 EDT，按[适用的 arXiv 公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周日 20:00 EDT 的该批公告落在北京时间 03-31 08:00；不是周一纽约晚间的下一批。辅助 [DataCite 官方查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-03-31T00%3A00%3A00Z%20TO%202025-03-31T15%3A59%3A59.999Z%5D%20AND%20prefix%3A10.48550%20AND%20subjects.subject%3A%28%22cs.CL%22%20OR%20%22cs.LG%22%20OR%20%22cs.DC%22%20OR%20%22cs.AI%22%20OR%20%22cs.CV%22%20OR%20%22cs.RO%22%20OR%20%22cs.AR%22%20OR%20%22cs.PL%22%20OR%20%22cs.OS%22%20OR%20%22cs.PF%22%20OR%20%22cs.IR%22%20OR%20%22cs.MA%22%29&page%5Bsize%5D=1000)返回 337 条、一页。`registered` 不是公开时刻，宽登记集不是候选池或替换列表。
- 首批以推理 QoS/搜索与训练过程监督作为校准样本，随后按合同主题补模型、GPU/kernel/并行、Agent、多模态与具名修订。读取完整题摘后才拟入选；未作首批证据验收。

## 首批准入校准请求

| 原榜 / 精确材料 | 原件与日期 | 拟判断（待独立校准） |
| --- | --- | --- |
| #338 [Niyama v1](https://arxiv.org/abs/2503.22562v1) | v1 提交 03-28 16:04:20Z；arXiv DOI 登记 03-31 01:58:31Z。官方原榜确认当窗公告。另有 Microsoft 作者稿及后来正式版线索，不能借用后版结果。 | 在 interactive/batch 静态分池之外，用细粒度请求 QoS、根据运行状态调 chunk 并在过载时选择性降级，改变混部的调度和违约处置。`INFER-SCHEDULING`，2+3+2=7；深审固定小 chunk 与静态分池对照、混合负载和降级代价，不先接收全局保证。 |
| #76 [Entropy-Aware Branching v1](https://arxiv.org/abs/2503.21961v1) | v1 提交 03-27 20:18:22Z；DOI 登记 03-31 01:44:27Z。v1 标题不同于当前登记，使用原榜身份和 v1。 | 在固定分支或 greedy 之外，以 token 不确定性定位分岔点，再由较大模型选分支。改变额外探索预算投放位置，不把模型裁判效果归给熵。`MODEL-SAMPLING`，2+1+2=5；标准审阅对照与生成、外部裁判成本。 |
| #205 [EDU-PRM v1](https://arxiv.org/abs/2503.22233v1) | v1 提交 03-28 08:33:37Z；DOI 登记 03-31 01:50:48Z。v1 标题与当前版本不同，不从后版推原稿。 | 在固定步骤边界之外，以生成分布熵分段，把监督标注投到不确定前缀。改变过程监督的单位与预算；需要核 7,500 指训练 queries，不是总 token/训练费。`TRAIN-RLHF`，2+2+2=6；标准审阅分段、标注、验证与预算。 |
| #272 [Endo-TTAP v1](https://arxiv.org/abs/2503.22394v1) | 当日 New；完整 v1 题摘。 | 代表范围排除：DINOv2、光流与遮挡/不确定性监督用于内窥镜组织点跟踪；承认领域跟踪方案，不把它当多模态基础模型或通用 VLA 控制新增选择。 |
| #368 [HPC UQ 调度 v1](https://arxiv.org/html/2503.22645v1) | 当日 New 的完整题摘与 v1 链接；现行 abs 默认 v2，不混用。 | 代表范围排除：HyperQueue 配合模拟器/原生队列缓和科学模拟任务数量和耗时不明；未证实 LLM 请求、训练 step 或模型状态约束的调度取舍。并非否定其 HPC 贡献。 |

主协调已在[独立回执](INDEPENDENT.md)核准这三条及两条排除，并实取原榜 1,994,328 bytes；正式证据与 Books 比差另见 [EVIDENCE](EVIDENCE.md)，不在本文件代签。

## 机构具名线索

- 智谱 AutoGLM 沉思：[官方沿革](https://www.zhipuai.cn/en/about)与[北京市科委、中关村管委会](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)确认本窗产品发布。实际取回[团队站 03-31 09:16Z 历史快照](https://web.archive.org/web/20250331091645id_/http://autoglm-research.zhipuai.cn/)，HTTP 200 / 1389 bytes，产品元数据只显示检索、分析、报告和执行；[现行站点](https://autoglm-research.zhipuai.cn/)重定向为报告入口。没有同窗技术原件说明任务状态、执行分权、训练对照和失败恢复；不把后续 model card 或 demo 倒灌，不以产品能完成多步当新系统机制。未列候选；有同版技术正文才重开增量判断。
- Anthropic RSP 2.1：[官方版本页](https://www.anthropic.com/responsible-scaling-policy)有 03-31 变更小节，和 [v2.1 PDF](https://www-cdn.anthropic.com/f3b282f157017d08e36636bda1bf3bd4d9f23ee7.pdf)共同确认正式政策版本及生效日期；调整更高级保障的触发门，细分 AI 研发能力层级并订下保障更新时重评门槛。只以此说明政策机制，不采威胁操作或模型能力断言。该日期明确为政策生效而非首发时戳；当窗首次公开仍需可复查的同期版本公告，不先以论文类候选计。
- RSP 实际补证：对官方 `/rsp-updates` 以 [CDX 限定 03-25～04-02](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Frsp-updates&from=20250325&to=20250402&output=json&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cstatuscode)。相邻实取 [03-29 04:54:01Z](https://web.archive.org/web/20250329045401id_/https://www.anthropic.com/rsp-updates) 和 [04-01 02:45:27Z](https://web.archive.org/web/20250401024527id_/https://www.anthropic.com/rsp-updates) 都是 HTTP 200，gzip 解码 281,377 / 291,333 bytes；前者只读到通用 `/rsp` 链，后者明确把 2.1 作为当前版并列 2.0 旧版。未找到该入口本窗内抓取；后件只证最迟已于北京时间 04-01 10:45:27 公开，跨越窗口尾；不把后件或生效日当作 03-31 首发。待同版同期公告或带公开版本的窗内官方快照定点重开。
- RSP 旧 CDN 直链补查：[旧版 PDF 存档](https://web.archive.org/web/20250401013032id_/https://www-cdn.anthropic.com/080b003762c270d033dc2ea1153b9df665078da1.pdf)实取 HTTP 200、627,208 bytes，读取 22 页 PDF 的封面确为 2.1、03-31 生效。存档原响应 `Last-Modified: Mon, 31 Mar 2025 15:00:52 UTC` 对应北京 03-31 23:00:52，`memento-datetime` 对应 04-01 09:30:32。前者是对象修改，不是已公开证明或另一个同版入口的最早界；后者把“最迟已公开”提前约 75 分钟，仍在窗外。CDX 03-30～04-01 查 `/rsp`、`/responsible-scaling-policy` 与已识别三个 CDN 对象，未出现本窗可用的同版原响应。不要把两个不同语义的日期拼成当日发布。另实际检查 [Alignment Science 月份目录](https://alignment.anthropic.com/)：03 月三个项目分别有 [作者 03-11 同文](https://www.lesswrong.com/posts/ywzLszRuGRDpabjCk/do-reasoning-models-use-their-scratchpad-like-we-do-evidence)、[官方 03-13 原文](https://www.anthropic.com/research/auditing-hidden-objectives)、[作者 03-26 同文](https://www.alignmentforum.org/posts/niBXcbthcQRXG5M5Y/automated-researchers-can-subtly-sandbag)的窗前发布证据；[04-03 faithfulness](https://www.anthropic.com/research/reasoning-models-dont-say-think)在窗外。只检查这些已具名临界项的身份/日期，没有因此转入其他日期的审阅。
- 百度端到端语音语言模型：[团队周刊第 03 项](https://qianfan.cloud.baidu.com/qianfandev/topic/685856)确认 03-31 百度 AI Day，文小言上新语音模型，说明 cross-attention 及编码/识别、解码/合成融合和可打断能力。该版本无训练目标、流式状态、可比时延/成本或消融；[语音 API](https://ai.baidu.com/ai-doc/SPEECH/cl9mh25sh)是另一可见接口，未证实与 03-31 产品内版本相同，不拼成证据，不用新闻成本比例。正式飞桨 3.0 同一周刊标 04-01，仅为窗外同源锚点，不计本日。

## 实取机构边界

| 来源 | 实际停止条件 |
| --- | --- |
| OpenAI | 实取 [04-06 存档官方 Research Index](https://web.archive.org/web/20250406192431id_/https://openai.com/research/index/) HTTP 200，gzip 解码后相邻条目从 04-02 PaperBench 跳至 03-25 4o 图像与系统卡；[03-31 融资](https://openai.com/index/march-funding-updates/)是公司动作，不是项目范围技术公告。目录与适用类型至此停。 |
| Google AI | [DeepMind 出版目录第 3 页](https://deepmind.google/research/publications/page/3/)在 04-01 与 03-28 之间无列条目；[03 月官方 Google Research](https://research.google/blog/2025/03/)当日列 The evolution of graph learning，原文回顾图学习领域从早期到近期技术，并非当日首发新模型、训练接口或可比系统实证。以两目录和类型停，Research pubs 只作相应主题补检。 |
| Meta/FAIR | 实取 [04-01 00:24Z FAIR Research](https://web.archive.org/web/20250401002415id_/https://ai.meta.com/research/) HTTP 200，gzip 解码后是按主题陈列的旧工作选编，不是日级发表目录。[官方工程 03-31 Mobile GraphQL](https://engineering.fb.com/2025/03/31/data-infrastructure/mobile-graphql-meta-2025/)是移动客户端取数访谈，范围外。未声称完整 FAIR 历史档或覆盖所有未列条目。 |
| Qwen | [团队第 2 页](https://qwenlm.github.io/page/2/)和[第 3 页](https://qwenlm.github.io/page/3/)分页边界是 04-29 Qwen3 与 03-28 QVQ-Max，Qwen2.5 Omni 为 03-27；无本窗目录项。只核同一已具名模型的首发线。 |
| DeepSeek | [API 变更](https://api-docs.deepseek.com/updates/)从 05-28 跳到 03-24 V3-0324，[官方基础设施索引](https://github.com/deepseek-ai/open-infra-index)由 04 月推理工程条目跳至 02 月开源周，无本窗具名机制发布触发；不另查每周或项目普通提交。 |
| Moonshot | [Kimi 官方博客](https://platform.kimi.com/blog)从 04-07 价格跳到 03-03 Muon 技术稿；[官方组织](https://github.com/MoonshotAI)只辅助核具名模型和开源资料，无本窗具名技术发布，非组织历史穷尽。 |
| Seed | [官方论文升序 offset=100](https://seed.bytedance.com/en/public_papers?order_desc=false&offset=100)实际 HTTP 200，日期 03-25 RayFlow 后到 04-01，再到 04-02 RLHF 数据稿。该 RLHF 数据稿同一身份在 03-31 原榜 #202 是 v1，目录 04-02 不移首公开，03-31 美国日期的 v2 提交同样不进本窗。 |
| MiMo | [团队首代模型仓](https://github.com/XiaomiMiMo/MiMo)与 [MiMo 首稿](https://arxiv.org/abs/2505.07608v1)的活动晚于本窗，按当时该发布线未出现处理。 |
| MiniMax | [中文研究目录](https://www.minimax.cn/blog)从 10-27 M2 跳到 01-15 MiniMax-01，另核[英文目录](https://www.minimax.io/blog)和 [MiniMax-01 机构仓](https://github.com/MiniMax-AI/MiniMax-01)；停止在已有模型发布线与技术目录，不把缺完整历史目录当零发布。 |

## 原榜第二批定位

| 原榜身份 | 狭义处理 |
| --- | --- |
| #19 [Skip-Vision v1](https://arxiv.org/abs/2503.21817v1) | 提交校准 2+2+2=6，标准。训练中跳视觉 token 的 FFN 与解码 selective KV remove 不同；官方原榜/题摘和精确 v1 [PDF](https://arxiv.org/pdf/2503.21817v1)标题字符串有差异，ID、作者与机制同一。v2 的提交不是本窗公告，不取后来 ICCV 结果。 |
| #60 [Local Normalization Distortion v1](https://arxiv.org/abs/2503.21929v1) | 提交校准 2+1+3=6，标准。区分逐 token 条件归一和满足同一限制的全序列分布。Prop. 3.1 可局部验式；不把单前缀质量代理视作通用收益。 |
| #101 [CoT-VLA v1](https://arxiv.org/abs/2503.22020v1) | 提交校准 2+2+3=7，深入。预测视觉目标作为 action chunk 的中间条件，不只给文字解释；[团队项目页](https://cot-vla.github.io/)同一正文，不另计，保留成像成本和实机反侧。 |
| #202 [RLHF Data Scaling v1](https://arxiv.org/abs/2503.22230v1) | 提交校准 2+2+2=6，标准。累加 prompt 之外，改 verifier 组合及 Pre-PPO 筛选，分别记 data+reward+课程；本日精确 v1，Seed 目录日期不改归属。 |
| #454 [Self-Rewarding LMs v3](https://arxiv.org/html/2401.10020v3) | 具名实质纠错，提请核 v2→v3 的评估人口，不作新家族打分。Open Assistant EFT 评估 531→541，训练 1,630 不变；对比 21 张 HTML 表的规范化字段未变，未见重新评估说明。 |
| #502 [Output Scouting v2](https://arxiv.org/abs/2410.05305v2) | 作者撤回，履历和原榜评论共同确认；不评分、不采用正文或旧稿结果。 |
| #474 [Overlapped Activation Recomputation v4](https://arxiv.org/html/2406.08756v4)、#577 [Hidden Objectives v2](https://arxiv.org/html/2503.10965v2)、#606 [Overtraining v2](https://arxiv.org/html/2503.19206v2)、#634 [Outlier dimensions v2](https://arxiv.org/html/2503.21718v2) | 选点版本对：#474 标准化正文段落及 12/12 HTML 表一致；#577 语义检索段标题包装变化、4/4 表一致；#606 训练表述回写、107/107 表一致，未见实验命题变化；#634 致谢／未发布代码说明、10/10 表一致。按所比正文和关联表排除非实质更新，不以全文 hash 认定或推广到未点名替换。 |
| #560 [DeltaProduct v3](https://arxiv.org/html/2502.10297v3) | 具名实质修订，提请核新增 Appendix C 实测。v2 已有多步状态转移、单 gate 实装、两层二面体结论及最长 32768 测试；v3 不是新机制，但新增单层编译执行的成本扫描。 |

四项 New 都用同一官方原榜批次（北京时间 2025-03-31 08:00）定首发；两项 Replacement 只取该批具体修订。四项准入与两条修订差额及 Books 判断已[逐项独立签收](INDEPENDENT.md#二批准入证据与-books-判断)，作者证据见 [EVIDENCE](EVIDENCE.md#二批作者证据)。此回执不扩及余下选点和整日。

## 三批准入与抽检请求

定点补同义词和题名族：并行／端侧缓存与内存层、推理时对齐、目标 token 检索、Agent 多轮评价、多模态训练。读取下列 New 的完整当窗题摘与精确 v1 正文位置，不把原榜筛出标题数当审阅数。公开时间沿当期公告不沿投稿时间。

| 原榜 | 作者准入建议／具体检查对象 |
| --- | --- |
| #44 [Inference-Time Pessimism v1](https://arxiv.org/html/2503.21878v1) | 2+3+3=8，深入。证明大 BoN 经不完美信号可能退步，换成覆盖受限的确定奖励再加权／接受采样；核比较策略、估计误差、fallback 与预生成预算。 |
| #98 [Samsung CMM-H v1](https://arxiv.org/html/2503.22017v1) | 2+2+2=6，标准。虽是通用硬件研究，§V-B 有 CPU LLaMA 3 实际带宽饱和反侧；核线程、上下文、相对基线，不读作 GPU KV offload。 |
| #181 [EdgeInfinite v1](https://arxiv.org/html/2503.22196v1) | 2+2+2=6，标准。区分保留 sink/window KV 和有损分块记忆；核末窗再执行、门控训练、全 KV 反侧与实机口径，标题的 infinite 不是能力保证。 |
| #255 [Firm or Fickle? v1](https://arxiv.org/html/2503.22353v1) | 2+1+2=5，标准。PWC 汇总稳定和恢复；CARG 把 token 概率代理写入历史。核固定跟进、回合准确率与稳定性分开。 |
| #290 [Long-Tail Crisis v1](https://arxiv.org/html/2503.22426v1) | 2+2+2=6，具名反证深入受影响范围。少见上下文和低频目标 token 不是同人口，检索／PQ 相关不等单因果。 |
| #371 [Unicorn v1](https://arxiv.org/html/2503.22655v1) | 2+2+3=7，深入。无新配对图像特征训练不等整个系统无视觉资产；主查测试集合均值、预训练 encoder、同规模局部对照。 |

| 建议分层抽检 | 独立回查点与未外推范围 |
| --- | --- |
| cs.PL/GPU 范围：[Lobster v1](https://arxiv.org/abs/2503.21937v1)，New #64 | 编译 Datalog/APM 及 provenance semirings 到 GPU 是真实领域增量；贡献不转成 LLM kernel、GPU KV、LLM replay 或训练通信新选择。不能据此排除 #98 的真实 LLM 证据。 |
| cs.CL/综述类型：[Evaluating LLM-based Agents for Multi-Turn Conversations v1](https://arxiv.org/abs/2503.22458v1)，New #304 | 评价分类与综述有价值，题摘没有发布实现/同行预算可比的新评测干预；不能拿它挡掉 #255 的实测评价信号。 |
| Replacement/撤回：[Output Scouting v2](https://arxiv.org/abs/2410.05305v2)，#502 | 复核作者的撤回、精确版和停止，既非有效新审计结果，也不把撤回归为安全保证。 |
| 机构/非技术：[OpenAI 03-31 融资](https://openai.com/index/march-funding-updates/)；机构/回顾：[Google Research 03 月档](https://research.google/blog/2025/03/) | 抽查有效原件与类型，融资/已有图学习历史回顾不是当窗新系统机制；不外推为机构全量发布检查。 |

此处是作者阶段交接，尚无三批或新样本独立结果。原榜另有 #145/#164/#307 具名 New；Replacement 限版差分见下一节，不把本段当总停止点。

## 第四批具名修订与差分排除

实取下列精确旧／新 HTML；以标准化段落、节标题及 HTML table/figcaption 定位差分，再读修改内容，不把这组比较说成 230 条替换的逐项关闭。前三批已经独立签过的修订不重列。

| Replacement | 计划处置及实际停止理由 |
| --- | --- |
| #523 [DyCoke v2→v3](https://arxiv.org/html/2411.15024v3) | 重要修订 / 不重复评分：Table 3 替换质量均数并加波动列，原毫秒与显存列并非新结果；Appendix D 增 8/16/32 帧与压缩率反侧、E 新增 Flash Attention 核算讨论。交独立证据。 |
| #531 [RILQ v2→v3](https://arxiv.org/html/2412.01129v3) | 重要修订 / 不重复评分：Table 10 的 1024 samples × 512 length（2-bit RTN、rank16）时间 1h→1h37m，PPL 不变，默认项未变；不是 2-bit 校准原理重发。交独立证据。 |
| #553 [GPU TEE Overheads v1→v2](https://arxiv.org/html/2501.11771v2) | 重要修订 / 不重复评分：新增 §V-B 单 H100 CC-ON 校验以及 §IV-C 对 PP/FSDP/树的非实测讨论。不能把新增单卡实测投递为多 GPU 验证。交独立证据。 |
| #557 [VADAR v1→v2](https://arxiv.org/html/2502.06787v2) | 重要修订 / 不重复评分：Table 2 加两项同人口 VLM 对照、明确 Omni3D 只抽 50 queries 人工验程序；保未换成真正可用视觉专业器的结果。交独立证据。 |
| #467 [Single Image Unlearning v3](https://arxiv.org/html/2405.12523v3) | v2→v3 相关段新增视觉识别／事实知识分工的理由，v2 已明确只研究前者；表改姓名拼写、增致谢，核心数值与图注未变。提请复核有安全信号的限定排除；不能把未采用的新版本当事实擦除或防攻击保证。 |
| #477 [Shutdownable Agents v4](https://arxiv.org/html/2407.00805v4) | v3→v4 对读 3 段、1 图注变动，为理论与网格实验的归属措辞、相关工作和图号；1/1 表同。保留“只有受限网格实证、不批准生产 shutdown 或硬保证”，提请复核安全边界，不升为新机制。 |
| #584 [Entangled Instructions v2](https://arxiv.org/html/2503.13222v2) | v1→v2 三段行文差异，明确 Fig.6(b) 已有的正相关子类，补相关工作；两表、17 图注与证据人口不变。措辞不构成新的因果证据或新评测协议，提请限定排除。 |
| #580 [LSDBench v2](https://arxiv.org/html/2503.12496v2) | v1→v2 四表、18 图注不变，正文新增公开链接。实取[当窗官方仓存档](https://web.archive.org/web/20250331015432id_/https://github.com/dvlab-research/LSDBench) HTTP 200、67,581 bytes，03-31 09:54:32 北京时间仓页已有论文、数据仓链接与 `evaluation`/`lsdbench` 目录，只证评测仓最迟已公开。另核[03-29 冻结 README](https://github.com/JIA-Lab-research/LSDBench/blob/340a469ae31eb54f85fa07cd298cc0a259cd4348/README.md)、[数据仓提交列表](https://huggingface.co/api/datasets/TainU/LSDBench/commits/main)窗前已有文件历史、紧随窗口的第一条为北京时间 04-01 01:09 的任务标签调整，非首发；[Release 端点](https://api.github.com/repos/JIA-Lab-research/LSDBench/releases)为空。原仓别名和数据仓 CDX 无早期可判版本，仅检查公开文档，不下载需权利的原视频。论文自身不列重要修订；artifact 当窗公开可见但没有首公开下界，不列新事件。 |
| #500 [Frame-Voyager v4](https://arxiv.org/html/2410.03226v4) | v3→v4 唯一正文差额是为 loss/confidence 句加一个引用；九表、25 图注一致，不重开帧选择机制。 |
| #525 [ReWind v2 PDF](https://arxiv.org/pdf/2411.15556v2#page=11) | v1→v2 重要修订 / 不重复评分：v2 HTML 不展示补充材料，但 v2 PDF 保有原训练样本库统计，并新增补充 Table 1 两套短视频零样本对照；旧长视频主表不变。以 PDF 改正先前“删披露”的判断，交独立证据。 |
| #565 [Retrieval Backward Attention v2](https://arxiv.org/html/2502.20726v2) | v1/v2 的 27 标题、118 段、6 表、14 图注内容一致；所核段落未见额外可接受机制或实验更正，不重开。 |

## 执行与诊断补检

| 当日 New | 处置及需独立回查点 |
| --- | --- |
| #145 [REMAC v1](https://arxiv.org/html/2503.22122v1) | 拟 2+2+2=6。VLM 前/后检查分权，反思改计划、后条件失败可先检查后重试；并行机器人会加速但传播失败，不能泛化物理安全。 |
| #164 [Landscape of Thoughts v1](https://arxiv.org/html/2503.22165v1) | 拟 2+2+2=6。选择项 PPL 轨迹及轻量 selector，不是内部因果；证据只采用后验诊断用途。§2.2 的视图对齐用正确答案作轴，§4 同状态特征给 verifier；缺独立证明推理时不消费 gold 的当窗构建，故其泛化性能只记录作者报告、不采为正面证据。 |
| #307 [WorkTeam v1 PDF](https://arxiv.org/pdf/2503.22473v1) | 拟 2+2+2=6。直接读取 16 页原件，组件筛选→流程结构→参数填充值，必须分结构匹配与实际执行；同家族 [ACL Anthology](https://aclanthology.org/2025.naacl-industry.3/) 标记 April，未取来回填 v1；只作按需同实体，不扫会议。 |

Cross 补检槽点为 #384–437 的标题和分类，筛 `GPU / Transformer / inference / training / retrieval / agent / world model / audio` 等与同义措辞；打开两个声学代表原件。#419 [Make Some Noise v1](https://arxiv.org/html/2503.22275v1) 提交 2+2+2=6：保这一正式公开版本的低码率重新构造和明确的 caption/生成反证，不把组内 2024 原型的广义路线作为新发现。#386 [Lend a Hand v1](https://arxiv.org/abs/2503.21785v1) 的 CUED SPEECH 零样手形、视觉唇读与专项融合是真实领域增量，但只在特定语种手势识别验证，不据此增写通用 audio tokenizer、推理或融合部署。后者作 Cross 范围样本，非用提交日排除。

## 交整日抽检的作者停点

- arXiv 从官方 03-31 CS 原榜全部三栏按类别与主题选点。实际覆盖：New 的服务／KV、GPU 与平台、采样／后训练、检索、VLA、Agent 执行与评估；Cross 的 eess 音频可转机制及代表领域排除；Replacement 的精确旧新对读及作者撤回。可复查的准入、差分和范围排除见上各表；未逐项处理宽榜、未打开所有无主题交叉条目或全部替换；不主张无遗漏。只按本合同的实际主题检查停止，后见具名原件只重开受影响项。
- 按需仅为具名身份或实现边界：WorkTeam 的 ACL Anthology、LM-MSN 的作者/机构页面、LSDBench 明示仓和 benchmark 入口；这些不是额外会场、普通仓提交或月度覆盖。无证据要求扩大为其他日报、按周源、Hunyuan 或 Catchup。
- 机构查到现有表的实际边界：Meta 只取主题性官方选编和本窗工程原件，Z.ai/ERNIE 有具名原件，无可用独立日目录或同版机制细项；不据限制声称独立通过或零命中。Anthropic 明确先有窗口前通用页和窗口后当前版，仍缺本窗首发证据。按 §5 的定点条件重开，不作正面采纳。

独立任务边界（以下不是回执）：

1. **逐项核作者新增的 15 个家族**：三批中的 #44/#98/#181/#255/#290/#371；修订 #523/#525/#531/#553/#557；执行与诊断 #145/#164/#307、Cross #419。每项核时间、精确版必要片段、功效反侧和实际 Books owner 判断；5–6 标准，7+、#290 反证及修订只加深直接受影响材料。九项原独立证据和 Ch56 POST 未变，不要求重签。
2. **具名排除逐项核 6 项**：#467（安全措辞）、#477（安全边界）、#502（撤回）、#577（重要修订疑点）、#580（artifact 首公开）、#584（评测解释增补）；修订按旧新精确版，有矛盾查对应 PDF，不能以 HTML 段数代替披露。另从非实质替换取 #500、#565 作文本与表格对读对照。
3. **普通排除按层抽检**：复用已签的 #272（视觉应用）、#368（HPC）；新增建议 #64（cs.PL/GPU）、#304（综述）、#386（Cross 声学领域任务）、OpenAI 融资（机构非技术）、Google 图学习（机构回顾）。记录实审数、其他未读范围及共因错判；若误判只扩受影响集合。
4. **整日判断**：复查原榜三栏边界、每个每日来源的实际停止点、按需同实体、不查混元与终态隔离条件。核 RSP 原 HTTP 时间字段、LSDBench 的当窗 HTTP 原件和 Landscape 后验代码的权限；不因其中一项可取而认证其余材料，未获得独立整日裁决前保进行中。
