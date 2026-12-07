# 2025-01-31 Daily 发现记录

窗口：仅北京时间 2025-01-30。执行：2026-12-02 13:02 起（UTC+08:00）。不使用 Weekly、跨日正文或 Catchup 建池；用户排除腾讯混元源和指定 Google/OpenReview 家族，不访问或用替代入口补回。AI for Science 暂不纳入。安全/纠错线索仅记录防御性证据范围和限制。

## arXiv 原始入口及停止点

- [2025-01-30 官方 CS 日榜快照](https://web.archive.org/web/20250130120640id_/https://arxiv.org/list/cs/new)：页头 `Showing new listings for Thursday, 30 January 2025`；New 294、Cross 33、Replacement 226（各组原始显示数，不是项目候选数）。收到原件后复算 SHA-256 `a825cd1bc9f53d27881d695791b85fbc9134f688dab7234b2191c92c400919a2`；该回放地址可重新取原件。公告日期依据原榜和精确版本身份；提交时间仅辨识版本。以 `/abs/` ID 为家族、精确 HTML/其 abs 版本记录锁事件。
- 在原榜 `cs.CL/LG/DC/AI` 和 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 中，按模型训练/优化、生成/推理预算、系统通信/调度/计量、Agent 验证与检索、多模态表示/压缩/世界模型、评测/可靠性选取题摘。标题同义词与摘要中 `foundation model`、`autoregressive`、`post-training`、GPU、`as a service`、`tool call` 等漏检补线索互补；像 FeedSign、Critique Fine-Tuning、Music2Latent2、AI control safety case 不是只靠 LLM/GPU 标题命中。三段原始列表已到末，可能相关题摘和修订信号分批判断，不给无关条目逐项建队列。

## 首批准入

按原榜完整题摘提出下列候选（按 Design Delta + System Reach + Durability）。根协调者独立校准通过的命题范围如下；精确版本证据和 Books 处置另查。

| 原榜身份 | 拟分 | 原约束 → 原文增量 → 设计判断 |
| --- | --- | --- |
| New #232 [Sparse Autoencoders Can Interpret Randomly Initialized Transformers](https://arxiv.org/abs/2501.17727v1) | 3 + 1 + 3 = 7 | 自动解释分数常被视为已学语义的证据 → 随机 Transformer 的相同 SAE 管线也可产生相近分数 → 增加训练对照，不能由分数认证特征由训练习得。不是“训练没有产生语义特征”。 |
| New #239 [Dynamics of Transient Structure in In-Context Linear Regression Transformers](https://arxiv.org/abs/2501.17745v1) | 2 + 1 + 2 = 5 | 终点行为常被当作模型所学算法 → 受控中等任务多样性下发现先接近 ridge 再专门化 → 需区分训练轨迹、最终行为和机制证明。 |
| New #94 [Learning Free Token Reduction for Multi-Modal LLM](https://arxiv.org/abs/2501.17391v1) | 2 + 2 + 2 = 6 | 通用删 token 可能混淆帧内/跨帧冗余 → 免训练时空压缩流水 → 输入保真和实际延迟要分别比较。 |
| New #99 [MultiChallenge](https://arxiv.org/abs/2501.17399v1) | 2 + 2 + 2 = 6 | 同为多轮评测，已有任务可能不区分历史依赖 → 复合依赖题和逐题评分揭露差异 → 设计多轮用例和 judge 校准；不泛化榜分。首公开仍在核作者目录与正文关系。 |
| New #244 [On the Partitioning of GPU Power among Multi-Instances](https://arxiv.org/abs/2501.17752v1) | 2 + 2 + 2 = 6 | 整卡传感器无各 MIG 硬件读数 → 并发与负载变化使通用离线估计不可靠，作者比较运行中拟合 → 分租户费用不能用单一未经校准功耗系数。 |
| New #262 [WARP](https://arxiv.org/abs/2501.17788v1) | 2 + 2 + 2 = 6 | 多向量 late-interaction 易被逐向量解压和重复打分主导 → 隐式重构及分段归约 → 比较检索系统应同时固定编码和质量范围、结算端到端。 |

代表性排除（独立首批校准）：New #56 [MARBLES](https://arxiv.org/abs/2501.17310v1) 验证静态数量估计和抽样聚合，不建立动作条件动态；New #208 [Image2PDDL](https://arxiv.org/abs/2501.17665v1) 给定域生成规划实例且教学闭环只作展望；New #42 `2501.17273v1` 是小样本社会说服结果、无可采用系统机制；[OpenAI 1/30 实验室合作](https://openai.com/index/strengthening-americas-ai-leadership-with-the-us-national-laboratories/) 为拟部署/科学合作而非新模型、部署实现或受控测试。Janus-Pro New #272 [`2501.17811v1`](https://arxiv.org/abs/2501.17811v1) 与 [DeepSeek 作者项目/权重](https://github.com/deepseek-ai/Janus#news) 和 [北京时间 1/28 的报告提交](https://github.com/deepseek-ai/Janus/commit/a42ad6dab3e4515c4cf57487498fefb399b541e8) 同家族，不把 arXiv 刊载当技术正文首发。

## 后续批次与处置

第二批及第三批取得独立准入校准；最终保留的 New 位置为 #3、#8、#11、#24、#59、#94、#99、#171、#185、#194、#215、#221、#232、#239、#242、#244、#253、#262、#277。Cross 段是本项目范围外的领域预测、经典控制、数学理论和领域 AI 为主；没有本次独立候选家族。Replacement #385 `2405.04437v3` 增在线场景和 FA3；#466 `2411.15124v3` 增 405B 分阶段账目，[Ai2 同日公开技术说明](https://allenai.org/blog/tulu-3-405b) 与其同家族不增计。前一版本只在确需证明当窗修订增量处查看，保持原榜版本。

| 原榜位置 / 具名线索 | 处置边界 |
| --- | --- |
| New #1 `2501.17164v1`、#26 `2501.17202v1`、#51 `2501.17295v1` | IoT 分割蒸馏案例不建立可比的训练执行或部署边界；语音质量与翻译偏好主要是新的领域目标/数据，不能据题摘接管通用部署或偏好机制。 |
| New #22 Atla `2501.17195v1`、#99 Scale `2501.17399v1` | [Atla 1/29 作者稿](https://huggingface.co/blog/AtlaAI/selene-1-mini) 已含 Selene Mini 同核心训法与实验，1/30 不复计。[Scale 1/29 题摘](https://labs.scale.com/papers/multichallenge) 与同日历原榜不同口径；全文按钮指向同一 arXiv，今日链接的数据集不是可证明先于当榜的同核心原件。因此只用 1/30 原榜归属 v1 正文。 |
| New #91 [`2501.17386`](https://arxiv.org/abs/2501.17386) | 当前 arXiv 官方标记管理员撤回；只保身份与撤回，不评分、不用旧 v1 摘要作为证据。 |
| New #73 `2501.17338v1`、#136 `2501.17479v1`、#259 `2501.17785v1` | 现有 logits 规则跨候选池的整理、学科权重组合、罕见文字测验各有局部基准价值；没有指向当窗项目设计采用的条目。只保题摘性质，不认证搜索范围外的实现。 |
| New #117 `2501.17433v1`、#227 `2501.17715v1`、#292 `2501.17858v1` | 安全/诚信信号应分层复核。托管外层守卫与底座更新之间不能共享安全承诺、自动测试不能作完整防护证明、榜票不能直接当可信评估，各为防御边界；不复制规避、攻击构造和复现，不从可操作性补出本项目机制。 |
| New #130 `2501.17466v1`、#230 `2501.17725v1`、#282 `2501.17834v1`；Cross #309 `2501.17570v1` | 通用 DRAM 位串行 PIM 无本窗所需 LLM kernel 路径；组合设计和银行反欺诈是领域结果；图像翻译不改变多模态基础模型主线。 |
| Replacement #370 `2404.01054v4`、#422 `2408.12588v2`、#515 `2501.16411`、#521 `2501.16937v2` | 关注的对齐、扩散加速、物理理解评测或蒸馏机制体现在家族摘要，但当榜备注只提供会议接收/发表线索；没有核出能单列的新证据和本窗会议批次。不把接收标签当首发。 |
| Replacement #448 `2410.11720v3`、#526 `2501.17148` | 分别记录训练容错和 SAE 方法比较的修订信号；依据当榜摘要与可见当前说明，未见新的纠错或具体新实验声明足以单列；不重报既有 fault tolerance 或 steering benchmark 机制。 |

## 机构查询停止点

官方域窄检索围绕 January 30 2025 / 2025年1月30日，辅以 model / research / training / agent / inference 及具名模型；不延展至同站全年。正式报告的覆盖表列原始入口及实际已见片段。OpenAI Research、Anthropic Research/News、DeepMind News 与 Google Research Pub、FAIR、Qwen 迁移与 DeepSeek News 均读可见列表和当日具名记录；Kimi 平台博客所见页在旧缓存文章和 2025 年较晚文章之间无 1 月；Z.ai 页面和 release 列表未返回必要历史日期；Seed 论文页只显示首屏 `1–20 of 299`，已见技术博客到 2/25，二者无当日可验证段；ERNIE 入口迁移，MiniMax 滚动与重定向，MiMo 项目首发晚于本窗。以上有限覆盖不声明当窗没有其他机构成果。用户排除项保持关闭，不用搜索结果补回。

执行停止点：所有入选证据与 Books 处置落盘，请独立复核当窗材料、代表性排除与外部缺口。机构保留项重开条件见报告 §5。

## 定点补查：SANA 1.5

从 [2 月 1 日日报的定点去重](../../../02/01/README.md#5-缺口与下一步)接回一个家族。2026-12-02 核查止于[首加报告的作者提交](https://github.com/NVlabs/Sana/commit/d7825c47073db80e667a37884ed7789045262563)、[直接后继](https://github.com/NVlabs/Sana/commit/2be837567868915a9b38811020591c97fbbf2ac3)、[同日公开的仓库快照](https://web.archive.org/web/20250130153925id_/https://github.com/NVlabs/Sana)与[后来同核心的 arXiv v1](https://arxiv.org/abs/2501.18427v1)。首加提交的作者、提交者原字段均为 `2025-01-29T19:53:40Z`（北京 1/30 03:53:40），README 同次新增发布条目和 `asset/SANA_1.5.pdf`。直接后继 `2be8375` 只更新 PDF，提交日期 `2025-01-29T21:20:18Z`（北京 1/30 05:20:18）。公开回放 `20250130153925`（北京 1/30 23:39:25）的 `currentOid` 是此后继，README 实际链接仓库内 PDF。提交顺序和同日公开记录共同定位首次公开自然日为 1/30，不把提交时分当成已核的实际公开时刻；两份仓库 PDF 也不是同一字节版本。arXiv 是次日公示，不搬移归属或另计重要修订；不重开原榜或机构检索。

准入：相对从头训练大 DiT 或只用专训小模型，身份式扩深后裁层并恢复，提供同尺寸部署的备选质量—成本路径；与同一轨迹加步不同，重采样加 VLM 选择提供另一条推理预算轴。`/root` 通过单项准入校准；原候选和排除不重读。
