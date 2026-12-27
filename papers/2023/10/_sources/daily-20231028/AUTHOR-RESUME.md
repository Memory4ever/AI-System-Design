# 2023-10-28 Daily：剩余具名项作者交接

接手标记 `DAILY-20231028-PASCAL-AUTHOR`。仅[本日正本](../../28/README.md)与同日来源。原作者证据段和非作者首批回执不重审、不改；原摘要记 17，但 §3/§4 实数均为 18，续审后为 26 个家族。续审按[同期原榜](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2023/10/_sources/daily-20231028/raw/arxiv-cs-20231027105404.html.gz)原号，共五 Cross、六 Replace；解压 SHA-256 重得 `c61ff53d8d88fdfa5817ee5755d75ae8ec1080719b814901e32bb8875cf986b5`。三个区块标题均为 Fri, 27 Oct 23；提交记录只配版本，不重定公告或全球首发。

## Cross 与 Replace

只读取下列普通材料的必要题摘、章节及表图，Replace 对两确版标题、段落、表行与图注定点比较，重要数值再回确版；非 PDF 像素/源码比较，未复现实验。

| 原榜与确版 | 相对旧证据的处置 |
| --- | --- |
| Cross #353 [2310.16920v1](https://arxiv.org/html/2310.16920v1#S3)；v1 提交 UTC 10-25 18:38:38 | 入选。§§2–3、Thm.1 与 §5/Fig.2：同步中央平均各节点新估计，有误差反馈式状态，不是直接裁剪各节点随机梯度。强凸、分量对称、一阶绝对矩与调度是理论条件；截到 [-20,20] 的二次仿真不验证无二阶矩。后续 v3 题名改为 Decentralized，不读作本日拓扑。 |
| Cross #371 [2310.17303v1](https://arxiv.org/html/2310.17303v1#S3)；v1 提交 UTC 10-26 10:54:47 | 早发差额隔离。v1 §§3–5 要点是从示范训练有支持的 BC，再对 BC 作轨迹 KL 正则；Thm.1 依赖策略类、最小概率与平滑专家，后续是有限/线性 MDP 联系，不是 LLM 实测。DeepMind 合作不计机构第二项。[同题 note](https://openreview.net/forum?id=lF2aip4Scn) 已早公开，但未拿到初始载荷，不能把 BC/KL 和对应界认作当窗增量。不收候选；只在原始附件带公开时间并可比 §3–5 / App.F 的真实差额时开。 |
| Cross #373 [2310.17386v1](https://arxiv.org/html/2310.17386v1#S3)；v1 提交 UTC 10-26 13:33:26 | 入选。Prop.8 是冻结内态下的支撑限制，不证明流总收敛；§3.3 分析两速率，§4 Figs.5/6 的小型强凸反例把未收敛和稀疏反退分开。验证集与测试集不同；终态熵低不等整条训练只见少例。不采用印式中熵的“完美分布”基准为工程阈值。Ch27 待独立协调。 |
| Cross #377 [2310.17496v1](https://arxiv.org/html/2310.17496v1#S4)；v1 提交 UTC 10-26 15:52:34 | 入选。只测学习反馈对实验的干扰；Thm.1 最小化**满足分布约束的权重二阶矩**，不是所有效果估计的最小方差或模型权重无偏。§5 T3 保 pooled STD 更小但 bias 更差的反侧；不采生产因果。Ch66 待独立协调。 |
| Cross #380 [2310.17582v1](https://arxiv.org/pdf/2310.17582v1#page=17)；v1 提交 UTC 10-26 17:06:23 | 入选。PDF 首页版本与 Atom 的 v1 时间对上。Thm.4.3、Cor.5.2/5.3/5.5 分开每步一阶残差、初始平滑、精确逆向 KL/TV 与近似反演的 Wasserstein 约束；不采用后发 2024 IEEE 理论版本。 |
| Replace #423 [2209.13959v1](https://arxiv.org/html/2209.13959v1) → [v2](https://arxiv.org/html/2209.13959v2#S4.T7)，v2 提交 UTC 10-26 05:41:20 | 入选差额。只采用 T5/T7 的渐减排程反侧与 Titan Xp 同段实测，旧 T4 已有基础取点/FLOPs/精度。[IEEE](https://ieeexplore.ieee.org/document/10298801) 亦列 10-27 线上出版，同家族只计一次。 |
| Replace #497 [2305.09758v2](https://arxiv.org/html/2305.09758v2) → [v3](https://arxiv.org/html/2305.09758v3#S4.T5)，v3 提交 UTC 10-26 10:08:31 | 入选差额。命中新增 §4 LVU/HVU 外测，不重收旧故事与模态消融。HVU 的 Event mAP 同故事换读者可跌破/超过 HATNet-Multitask；从原论文摘录的外部基线不是等输入或等预算。 |
| Replace #513 [2305.14327v1](https://arxiv.org/html/2305.14327v1) → [v2](https://arxiv.org/html/2305.14327v2#S3.T3)，v2 提交 UTC 10-26 05:10:18 | 入选差额。新增 LongForm T3，采用同骨干 Dynosaur 对 Flan 的 METEOR，不把 11B 异构行、原有 replay、两版变化的 SFT 数据量或人工评估口径并成单变量。 |
| Replace #516 [2305.14802v1](https://arxiv.org/html/2305.14802v1#S5.SS4) → [v2](https://arxiv.org/html/2305.14802v2#S5.T1)，v2 提交 UTC 10-26 06:09:05 | 入选差额。v1 Fig.3 与 v2 Fig.4 的 OPT-13B 无标签量对照同为 3.92→2.56；v2 新增温度缩放对照及 SD。只用同 v2 单元，不把正文 40 条标签的类比读成一般成本等价。 |
| Replace #520 [2305.14956v2](https://arxiv.org/html/2305.14956v2#S3.SS2) → [v3](https://arxiv.org/html/2305.14956v3#S5.T2)，v3 提交 UTC 10-26 15:38:38 | 来源留档，不入候选。v3 T2 新把最大 AIE 和窗口均值候选并排，例如 GPT-2 Large/Last Subject 是层 8 与五层窗 8–12；v2 §§3.2、5.2 已有 3/5 层移动均值及对应编辑资格，v3 没把这两种搜索约束配成独立新效果比较，主要效能仍是旧编辑结果。新表可复查旧搜索域但不证明哪一层唯一存知识。若得新同预算因果位置/搜索消融，仅重开该差额。 |
| Replace #565 [2307.04721v1](https://arxiv.org/html/2307.04721v1) → [v2](https://arxiv.org/html/2307.04721v2#S4.T1)，v2 提交 UTC 10-26 01:27:29 | 本榜确有 v2，v1 无 GPT-4 行，v2 新为 77/800，同表旧 text-davinci-003 为 85/800；各外部方法的人口/尝试数有异。当前 [CoRL PDF 页 4](https://openreview.net/pdf?id=RcZMI8MSyE#page=4)亦有 GPT-4 行，其何时对外及初始载荷未闭。保留这个精确归属差额，不收候选；只取带日期的 CoRL 旧 PDF/活动公开载荷判断是否已披露该行，不追机器人操作。 |

## Books 协调

- #373 `TRAIN-DATA` [Ch27](../../../../../books/part-04-training-system/27-data.md#data-mixture-可以随模型状态更新但-proposal-不能冒充最优配方)。已顺读 BLISS 段、标识和下接 difficulty-guided 蒸馏段。拟只在两者之间补「外层追得过快使权重支持塌缩」「过慢是固定步数欠收敛」「缩小外步还要赔迭代及 HVP」的分验；冻结内态的定理不担保整个两变量系统，8k 小线性例不外推 LLM，记录支撑与独立验证。标识建议 `SF-2023-ARXIV-2310-17386`。
- #377 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)。已顺读阶段表、OBS/EXP/SIM 开篇、分配前后筛选及后方 propensity 段。拟在随机分配前后筛选的 METR 段之后补「随机桶之间还可能经重训共享反馈」；只有条件成立才比较加权训练，不把最小权重二阶矩当任意真实因果/最低结果方差。固定日志分流、模型/权重版本、时间、观测支持与全费用，支持不足回分桶训练或冻结可比较的策略。标识建议 `SF-2023-ARXIV-2310-17496`。
- 两项均未 PRE、未写、未锁共享文件；请主对话核实际新证据与 owner 后决定是否授权唯一窄位。其余新增材料按各自局部证据仅报告，不建议其它 Books diff。

## 机构与旧附件停点

- **Qwen：** 官方 HF 主干 [7B](https://huggingface.co/api/models/Qwen/Qwen-7B/commits/main)、[14B](https://huggingface.co/api/models/Qwen/Qwen-14B/commits/main)、[7B-Chat](https://huggingface.co/api/models/Qwen/Qwen-7B-Chat/commits/main)、[14B-Chat](https://huggingface.co/api/models/Qwen/Qwen-14B-Chat/commits/main)、[VL](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main)、[VL-Chat](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)分别返回 30/30/36/34/33/50 条，每条切片最早早于、最新晚于 UTC 10-26 16:00～10-27 16:00，窗内均无提交。GitHub 两个具名分支无切片改动；`qwenlm.github.io/` exact CDX 返回空，`/blog/` 请求超时。只重开历史发布目录或实际新原件，不再查这八个具名分支。
- **Google：** [DeepMind 现行精选第 9 页](https://deepmind.google/research/publications/page/9/)实读 10-26 与 10-30 邻条，无标为 10-27 的条目；Google Research 10 月 blog 唯一当日项范围外。对 `research.google/pubs` 和 `deepmind.google/research/publications/` 查 10-26～29 exact CDX 均空。#371 是具名合作稿而非学术目录覆盖；仅恢复同期目录/标时技术条目。
- **DeepSeek、Moonshot、Baidu、MiniMax：** [DeepSeek Coder HF](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base/commits/main) 10 行历史本窗无提交；`www.deepseek.com/` exact CDX 空。Moonshot 两个主域、Kimi Blog exact CDX 均空，已知 12-09 回放为壳。百度历史博客 exact CDX 两次超时，但[官方文档](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)标 ERNIE 4.0 10-17；旧目录未恢复。MiniMax 中文 Blog exact CDX 空，英文 exact 超时。以上均不把空响应/仓历史当机构零发布；仅同期第一方正文、真实可定位目录或标时模型制品重开。
- **OpenReview：** #371 官方 title search 取 `lF2aip4Scn`、everyone、`odate=1697213872796`（北京 10-14），`tmdate=1710702621893`，现固定 PDF `7f93971543d7b1a26e607380315994e7f7ad3051` 和 edits 请求均 403，exact forum/PDF CDX 在 10-13～27 无命中。#565 的 CoRL 当前页面要求验证，v1/v2 API 具名 note 403，API1 revisions 404、API2 edits 403，exact PDF CDX 在同切片为空；[正式论文名录](https://www.corl2023.org/papers)只证同家族。原作者已定名的 Higher-Order ICL、Binding ID、Codebook、MimicGen、JudgeLM 的 PDF 入口续查 10-13～28 exact CDX 均无命中；此前的早发/同题回执保留，不重扫其余论坛。除当前明确论文证据，不以题名、后发 PDF 或限制页反推早期载荷；重新处理限上述 10-27 实质增量有可公开定时原证。
- 其它机构与目标分类仍按[原来源记录](DISCOVERY.md#作者停点与机构切片)的具体恢复点；OpenAI/Anthropic/Meta/Seed 的有效既有切片复用。无 Catchup、Weekly、混元或受限操作研究。

作者交还：请主对话只复核 §3/§4 的八个新增项、#520 与两个具体日期保留及本次 §2 范围变化；整日 §6 未签。未写 Books、索引、Learning State 或 Git 暂存区。
