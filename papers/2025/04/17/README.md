# Daily Research — 2025-04-17

**规范：** V3
**窗口：** 2025-04-16 ～ 2025-04-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:06:05+08:00

## 1. 结论

实际 04-16 arXiv 官榜有 812 个唯一 ID，不等于逐项审阅。19 个候选家族均已按合同审阅并独立复核（5 标准、14 深入）；Books 整合 1 项、已有覆盖 3 项、仅报告 15 项。Ch32 新增条件 KL 与前缀占用梯度的边界，不采用 #48 的全路径降方差承诺。Seedream 官发与官榜只计一家族；OpenAI 三份正文按各自时间证据保留，未确认为当窗候选。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)实取 1,435 条；三篇 o3/o4-mini 项均标 `04-16T10:00Z`。实取社区 staff 预告、官方视频与三份实际技术文回放，见[来源记录](../_sources/daily-20250417/SOURCES.md#已取的近窗原件) | 受阻 | 窗内只确认预告；直播、首次可见文档快照和 npm 发布在右界后。正文须在窗有同期可读原件，不拿 RSS 或直播钟点替代 |
| SRC-ANTHROPIC | 实取两份 Research 快照及 [News 04-20 原样回放](https://web.archive.org/web/20250420002820id_/https://www.anthropic.com/news)卡片；[Research/Workspace 官文](https://www.anthropic.com/news/research)日归北京 04-16 00:35 | 已检查 | 多轮搜索与工作区集成公开，但不披露可审的新检索/权限机制或对照，贡献排除；只限此两路 |
| SRC-GOOGLE-AI | Research 04 月 Blog、DeepMind Pubs p3 实读近邻；[Gemini/Whisk Veo 2](https://blog.google/products-and-platforms/products/gemini/video-generation/) `04-15T17:00Z` 在窗，具名贡献排除。[Research Publications 两份实际首页](../_sources/daily-20250417/SOURCES.md#已取的近窗原件)为 04-02、04-20 UTC，各有 15 张真实卡，仅 3 个详情 URL 重合；过滤占位不等整页 | 受阻 | 精确当窗 CDX 空仅是定位结果；两份首页主要为年/会议信息，不能确定北京时间 04-16 的逐卡首现或公开日，不报零命中 |
| SRC-META-AI | FAIR Publication p9 实读 04-14/16/17；工程 API 当窗邻域实际 HTTP 200 空。Locate 3D 列表和详情标签不同 | 受阻 | Locate 3D 只留同稿当期时间待证，不拿列表日期确立首发；#356 早公开作单家族定点比 |
| SRC-QWEN | Blog p2 Qwen3 04-29 与 p3 QVQ-Max 03-28 实际相邻 | 已检查 | 仅 Blog 切片，不声称官仓全覆盖 |
| SRC-DEEPSEEK | API 日志相邻 03-24／05-28 | 受阻 | DeepSeek-V3 与 DeepGEMM 的具名窗 API 限流 |
| SRC-MOONSHOT | Kimi 平台日志 04-07／05-06 | 受阻 | Mooncake、Kimi K1.5/Kimi-VL 的具名窗 API 限流 |
| SRC-TENCENT-HUNYUAN | 用户继续暂停，不访问、不替代 | 受阻 | 仅用户授权恢复后定点重开 |
| SRC-ZAI | 旧 Research 实到当前目录；作者 GLM-4 README 明载 04-14 系列发布 | 受阻 | 旧路径 CDX 未定位当期目录、具名仓 API 限流 |
| SRC-BYTEDANCE-SEED | 论文目录实查页 0/20/40，博客页 0/20 至相邻日期；[官网发布](https://seed.bytedance.com/en/seedream3_0)及原榜 #379 | 已检查 | 论文目录显示 04-15 但仅链接同一 arXiv；v1 官榜与发布博客均为 04-16，只计一家族，不拿目录零点当发表时刻 |
| SRC-BAIDU-ERNIE | 现技术导航及 03-16/04-25 两百度云具名原文 | 受阻 | 近窗旧目录未定位、具名仓 API 限流 |
| SRC-XIAOMI-MIMO | 小米 Q1 业绩公告和首款模型库创建记录（北京 04-30） | 不适用 | 仅 MiMo 研究线首款发布在窗后，不推其它小米研究 |
| SRC-MINIMAX | 中英文官网、当前 Agent 技术路径、04-02 Speech-02 命名官文 | 受阻 | 无近窗历史目录、具名仓 API 限流 |
| SRC-ARXIV | [04-16 原样官榜](https://web.archive.org/web/20250416045146id_/https://arxiv.org/list/cs/new)，[题摘与主题停点](../_sources/daily-20250417/DISCOVERY.md)；19 项已投影，第三批含三个 Replacement 和一个同家族扩展 | 已检查 | 有界主题、具名差额和代表排除已核；#443 只定点核主稿官榜，不扩统计榜。不把 812 个榜位当逐篇队列 |
| 表外：[OpenAI Codex npm](https://registry.npmjs.org/@openai%2fcodex) | o3/o4-mini 公告线索触发具名 CLI 产物核对，最早版本 `04-16T17:04:25.456Z` | 已检查 | 该软件分发在北京 04-17，不证明其余渠道的首时，不启动下日报 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [H3AE](https://arxiv.org/abs/2504.10567v1) | 2025-04-16 | 视频 AE 计算分布、共享模型和重构目标；3 + 3 + 2 = 8 | 深入完成 | 仅报告：Ch23 压缩接口下的有限工作点，非全链速度 |
| [Better Estimation of the KL Divergence Between Language Models](https://arxiv.org/abs/2504.10637v1) | 2025-04-16 | 逐前缀完整词表 KL 对同一截断目标非负且无偏；不保证全路径降方差，梯度另计前缀占用；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-PPO` [Ch32 条件 KL 与前缀占用梯度](../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束)，实际独立 POST 通过 |
| [HELIOS](https://arxiv.org/abs/2504.10724v1) | 2025-04-16 | 联合选择模型与实际早退驻留深度；3 + 3 + 2 = 8 | 深入完成 | 仅报告：Ch56 权重/KV 口径下的双模型原型 |
| [Seedream 3.0](https://arxiv.org/abs/2504.11346v1) | 2025-04-16 | 混合分辨率、时间步条件与加速路径；3 + 3 + 2 = 8 | 深入完成 | 仅报告：Ch24 下有限联合配方，未隔离运行收益 |
| [Group-Aware SSM Pruning](https://arxiv.org/abs/2504.11409v1) | 2025-04-16 | 按状态映射分组剪枝再联合恢复；3 + 2 + 2 = 7 | 深入完成 | 仅报告：特定 Mamba 布局/恢复，不授等价裁剪 |
| [ActPRM](https://arxiv.org/abs/2504.10559v1) | 2025-04-16 | 当前 PRM 不确定性决定昂贵过程标注；2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线标注计数非总成本 |
| [CSPLADE](https://arxiv.org/abs/2504.10816v1) | 2025-04-16 | 因果 LM 的可倒排稀疏检索及适配；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch76 下的词位适配与编码工作点 |
| [DRAGON](https://arxiv.org/abs/2504.11197v1) | 2025-04-16 | 分离端云知识与生成，按网络同步；3 + 3 + 2 = 8 | 深入完成 | 仅报告：完整混合证明不传给压缩原型或隐私 |
| [WAIT / Nested WAIT](https://arxiv.org/abs/2504.11320v1) | 2025-04-16 | 多阶段与动态 KV 的 fluid admission；3 + 3 + 2 = 8 | 深入完成 | 仅报告：模拟与重流量理论，不作为部署阈值 |
| [Reinforce-Rej](https://arxiv.org/abs/2504.11343v1) | 2025-04-16 | 对照组内全对全错删去后实际样本人口；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#更新约束正则归约与-clipping-是不同设计轴) 的组过滤与 KL |
| [RankAlign](https://arxiv.org/abs/2504.11381v1) | 2025-04-16 | 所给候选的生成/自验 log-odds 一致性不等正确；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已分排序、校准与放行 |
| [AB-Cache](https://arxiv.org/abs/2504.10540v1) | 2025-04-16 | 扩散特征历史外推代替静态重用；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L1861) 的多步外推及真步刷新 |
| [Bonsai v2 → v3](https://arxiv.org/html/2402.05406v3#S3.T1) | 2025-04-16 | 仅新增 Table 1 的权重与前向内存边界，Table 2 复列旧数；重要修订，不重复评分 | 深入完成 | 仅报告：Ch28 压缩与恢复分账不变，非同配置峰值或低配完整实跑 |
| [ModelSwitch v2 → v3](https://arxiv.org/html/2504.00762v3#S5.SS0.SSS0.Px1) | 2025-04-16 | 首停分布仍未乘实付轮次，纠正理论调用量；重要修订（纠错），不重复评分 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#统一核算生成筛选与选择的预算) 已分账实付采样和选择 |
| [Nemotron-H v2 → v3](https://arxiv.org/html/2504.03624v3#S5) | 2025-04-16 | 揭示分阶段长样本构造及 base 资产范围；重要修订，不重复评分 | 深入完成 | 仅报告：Ch22，长训练样本不等有同长度读出实证 |
| [DSKD-ETA（同家族扩展）](https://arxiv.org/html/2504.11426v1#S3.SS2) | 2025-04-16 | 异词表改为精确对齐后的子集蒸馏并增加学生 rollout；同家族重要修订（论文扩展），不重复评分 | 深入完成 | 仅报告：Ch28 保共同概率事件、前缀和费用分账；局部正反对照不改默认路径 |
| [ReDis](https://arxiv.org/html/2504.10647v1#S3.T2) | 2025-04-16 | 蒸馏规则提案与执行，分别以教师筛选和偏好调优；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch20，人造归纳任务与不同阶段预算不能外推 |
| [跨语言上下文读出](https://arxiv.org/html/2504.10906v1#S4.SS2) | 2025-04-16 | 比真实答案与模型内部跨语言证据读出代理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 的量尺分验，扰动命中不是答对或外部召回 |
| [ReZero](https://arxiv.org/html/2504.11001v1#S3.SS3) | 2025-04-16 | 对第二次及以后搜索加条件奖励，无独立首次失败判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch79，单数据集训练峰值不验证工具预算或稳定收敛 |

## 4. 证据与知识整合

两批[独立准入](../_sources/daily-20250417/INDEPENDENT.md)已过；以下[作者正式证据](../_sources/daily-20250417/EVIDENCE.md)待非作者验收，未复现、未写书。

### [H3AE](https://arxiv.org/abs/2504.10567v1)

v1 §§3–4、Tables 3–6：高分辨率层转空间卷积，同权重可选首帧条件；LC 另过编码器，rFVD 改善不意味着每项更好。Table 5 的 iPhone 16 Pro FPS 是 AE 解码；提高压缩至 8×64×64 后 VBench 可退至 0.7633，Table 6 的 0.22 秒是另一个 DiT/17 帧的 iPhone 16 Pro Max 测量，不把任一路时间当完整生成链。Ch23 不写有限配方。

### [Better Estimation of the KL Divergence Between Language Models](https://arxiv.org/abs/2504.10637v1)

v1 Eq. 17 在从 `p` 采得的前缀上累加完整词表条件 KL，每条非负，对同一截断目标无偏；不能从逐项条件化推出全路径降方差。[两步四轨迹枚举](../_sources/daily-20250417/EVIDENCE.md#48-better-estimation-of-the-kl-divergence8深入)得同均值 0.689346，而 RB/MC 方差为 0.297576/0.028876，反驳 Lemma 4 的一般不等式。Table 1 的 IMDB 单样本 MC/RB 经验标准差仍为 0.16/0.11，非等算力对照。梯度还要算前缀占用概率对参数的依赖，旧策略采样须另核支持与校正。Ch32 实际只新增这一估计分支，[独立 POST](../_sources/daily-20250417/INDEPENDENT.md#ch32-实际写后复核通过)已逐字核段落、两肩、唯一标记和逆向还原 SHA。

### [HELIOS](https://arxiv.org/abs/2504.10724v1)

v1 §§3–5：探测候选后只装常用层，置信下降再比较补层与换模型；要计真实装载和重评。4×A100 的 OPT 双模型 batch=1 对 1.3B 吞吐 1.48×，不同 SLO 的 TTFT/能效不能拼成一个点；Table 4 该 1.3B 内存仅省 4.6%，代理 PPL 不是真实质量。仅报告。

### [Seedream 3.0](https://arxiv.org/abs/2504.11346v1)

v1 §§2.2、2.4、3.3：分辨率改变时间步采样与目标 size；另外还有噪声期望和重要性时间步的加速。中英文各 180 个提示的 94% 是可用率；原文给 50 NFE 基线但没有足够的同硬件端到端分解，不采摘要 4–8×，不把数据、架构、后训练的改善归给单机制。

### [Group-Aware SSM Pruning](https://arxiv.org/abs/2504.11409v1)

v1 §§3.1–3.4、Tables 3/6：组间不能自由换 head、同 channel index 全头共享取舍；恢复训练另付，不能当等价删除。131072 RULER 的 4B/8B 为 63.57/81.7；1.4× 是对自身 8B 吞吐，0.38T 不含 parent 预训。仅报告特定架构取舍。

### [ActPRM](https://arxiv.org/abs/2504.10559v1)

v1 §§4–5：按多头不确定性选要向 teacher 拿标签的题，离线已标的 100K 池以一半归一预算得到 F1 0.673。后续 1,061,763 条中 563,030 条供标是另一实验；不能将两种标注分母混作节省，更不能忽略全池前向和 teacher 成本。仅报告。

### [CSPLADE](https://arxiv.org/abs/2504.10816v1)

v1 §§3–5：适配 ReLU 再对比训练，echo 读重复输入，bi 去因果 mask。Table 1 的 8B bi MRR 41.3／6.7GB 对 dense 42.8／135GB，非处处占优；INT4 掉质、1B 量化还可能慢，编码实验不含倒排查询。仅报告。

### [DRAGON](https://arxiv.org/abs/2504.11197v1)

v1 §§4、7：端云文档分驻，完整分布下的证明只针对所定义的 mixture。原型发送 top-p 截断量化向量，不继承该等价，也未证明输出/分数不泄露。RTX3090/Intel i7 局域网 20 token 的延迟优势与换侧回放模拟分开。仅报告。

### [WAIT / Nested WAIT](https://arxiv.org/abs/2504.11320v1)

v1 §§4–6：WAIT 等到达阈值仍持 KV；Nested WAIT 在已知长度分布上分段，而非未知负载最优。§6 是 Vidur 模拟 A100；真实长度轨迹的 Fig. 14 高吞吐同时约多 0.5 s 平均请求延迟，不是实机或尾部 SLO。仅报告。

### [Reinforce-Rej](https://arxiv.org/abs/2504.11343v1)

v1 §4.1 的消融为去全错组较有用，单去全对限；混合组仍保留负例。Table 1 是 RAFT++/GRPO 等基线，不列 Reinforce-Rej 的该平均分；不从 Figure 4 外推通用 GRPO 优势或同 FLOPs。Ch33 已有覆盖。

### [RankAlign](https://arxiv.org/abs/2504.11381v1)

v1 §§2–5：对给定候选用生成首 token 与校验 Yes/No 的 log-odds 相关，非真实答复排序或独立正确性。TriviaQA 的相关提高时 R@0/MRR-P 同时退，跨任务也可反向。Ch66 旧论点不变，仅报告。

### [AB-Cache](https://arxiv.org/abs/2504.10540v1)

[04-16 11:48:56Z 的 stat/new 主稿官榜实档](https://web.archive.org/web/20250416114856id_/https://arxiv.org/list/stat/new)页头为 Wednesday, 16 April 2025，New #1 链接 `2504.10540v1`，直接证实 CS Cross #443 同窗，不另计。v1 §§3–4：用历史外推，有限阶的局部积分差额不认证任意调度或全局误差。FLUX.1-dev 的 18.90→6.10s 限 L40 测试；LTX 的较高阶 VBench 升而 LPIPS 可退。Ch24 已有多步外推、历史刷新和近似边界。

### [Bonsai v2 → v3](https://arxiv.org/html/2402.05406v3#S3.T1)

仅 v3 Table 1 的资源披露支持修订：FP16 权重 14 GB 与 B=1/4096 前向约 20 GB 分开，作者实际用 48 GB A6000、B=4–8，异构引述不可当同协议峰值。[v2 Appendix C Table 12](https://arxiv.org/html/2402.05406v2#A3.T12)已并列 1.58×、无／有 PPA 的 19.47／8.89 PPL；v3 Table 2 只是移入主表，不计为新证据。恢复开销仍另计。

### [ModelSwitch v2 → v3](https://arxiv.org/html/2504.00762v3#S5.SS0.SSS0.Px1)

v3 Eq. 2 累加首停概率；末轮必停使和为 1，漏乘停在第 `i` 轮的 `i` 轮已付成本。每轮固定 `K/n` 的情形，`n=2,P_1=0` 付 `K` 而非 `K/2`。原文允许轮内少采时则需实付条件期望；不采用该节省等式，也不反推实现或实测结果。

### [Nemotron-H v2 → v3](https://arxiv.org/html/2504.03624v3#S5)

v2 已有三阶段粗述及 512k SFT／32k offline RPO；v3 具体披露短会话拼接、随机位置回指、主题相关段落，以及 stage 2 用 stage 1 会话扩至原 32k。原 RULER 表不变，8B-Instruct 在 131,072 为 81.7，未测 512k。发布文字只确认列出的 base 资产，不指全系或原始上线时间。

### [DSKD-ETA（同家族扩展）](https://arxiv.org/html/2504.11426v1#S3.SS2)

同一个 head 不等跨词表同一事件；新 ETA 只在精确匹配和教师 token 合法处蒸馏，未匹配不获该 KD。改用学生自产前缀仍保 ground-truth CE。Table IV 的同 `+KL` off→on，两个配对的平均 ROUGE-L 分别 25.06→27.23 与 19.48→19.19；对齐和 rollout 要付费，不改 Ch28 默认训练合同。

### [ReDis](https://arxiv.org/html/2504.10647v1#S3.T2)

在同 Llama-3-8B 底座，分学规则提出与执行优于 IO-SFT；1D ARC `.40→.53`。用相同 10 候选与教师比较并不抹去离线 50 假设的 teacher 搜索成本；对 GPT-4o HS 仅三项超，List Function `.49<.69`，对 GPT-4o IO 的 ACRE 也 `.73<.77`。

### [跨语言上下文读出](https://arxiv.org/html/2504.10906v1#S4.SS2)

固定英文文档和答案时，LLaMA-3.1-Instruct-8B 的真实 en-en/en-x F1 为 77.89/72.13；全序列扰动归因命中 93.75/86.66，不是可实现的 F1 上限。Base 8B 的 en-x 命中首步 67.59、全序列 36.39，不能把首 token 归因为完整读出或外部召回。

### [ReZero](https://arxiv.org/html/2504.11001v1#S3.SS3)

只奖励第二次及以后的搜索，门槛是最终答复格式，不是首轮失败分类器。单 H200、同 Llama-3.2-3B 和 32 个评估 chunks，带／不带奖励峰值 46.88%/25.00% 在 step 250/350，随后分别在 450/700 归零。未证明实用止损、误重试率或等工具预算的收益。

## 5. 缺口与下一步

- **本窗终态保留项（不支持正面证据、Books 或无遗漏断言）：** [`introducing-o3-and-o4-mini`、`thinking-with-images`、`o3-o4-mini-system-card`](../_sources/daily-20250417/SOURCES.md#openai-三工件单独保留)仅在各自取得右界前同一正文或其具名同期证据时重开。Locate 3D 需要同期同稿已公开且能定当窗的原件，不以列表卡代替；Google Research Publications 需当窗可定日的真实卡或具名原件。智谱、ERNIE、MiniMax 的旧技术目录以及八个受限仓按[各自历史缺口和可接受原件](../_sources/daily-20250417/SOURCES.md#具名软件产物与访问停止点)定点重开。Hunyuan 只在用户明确恢复该来源时查。未更动已列候选日期。

## 6. 复核

复核者：主线程 Codex（非作者，分批签准入、正式证据及 Ch32 写前/写后）。
结论：通过

[整日独立验收](../_sources/daily-20250417/INDEPENDENT.md#整日独立验收)覆盖实际查询和停点、19 项证据及 Books 决定、Ch32 实际写入，以及按主题和风险分层的具名排除；未将抽检当全榜审阅。第三批要求的更正和来源范围已回查，受阻各项已隔离。
