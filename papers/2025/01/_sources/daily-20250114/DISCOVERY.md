# 2025-01-14 Daily — 发现与恢复停点

- 窗口：`2025-01-13` 北京时间自然日；本次检查始于 `2026-12-02 10:44 +08:00`。独立首跑，不使用 Weekly 或其他日报候选反推。未扫描每周组。
- 用户边界：腾讯混元整源以及 Google/OpenReview 指定 `FDruZlKWUb` 停查，不访问或替代镜像；其他 Google 来源照常。此两项不是零命中。
- arXiv [2025-01-06 公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)写有公告及此前不分配最终 ID。1 月为 EST；本窗口内正常公布批次的最早界是 `2025-01-13T01:00:00Z`（1 月 12 日 20:00 EST）。[DataCite 检索](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2025-01-12T16%3A00%3A00Z%20TO%202025-01-13T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000)返回 `735` 条登记元数据、1 页；登记集中于 UTC 02 时段；不是论文筛选队列。`[v1]` 提交在 `2025-01-09T19:00:00Z` 后至 `2025-01-10T19:00:00Z` 前、精确 DOI 为 `arxiv.content`/`findable` 且上界同日者，方可用组合判 arXiv 本窗公告；日期不是 `registered` 实际公告时刻，也不证明无早稿。`2501.05460` 等早交记录不能套同一下界，需直接公告或另有双界。

## 首批准入校准（PRE）

以下均读 arXiv 精确 v1 完整摘要；日期组合字段正在并行落实。早稿/撤回线索和全文证据不是本轮 PRE 已完成的内容。

| arXiv v1 | 拟判 | 旧约束 → 摘要增量 → 重审的选择 |
| --- | --- | --- |
| [2501.05510 OVO-Bench](https://arxiv.org/abs/2501.05510v1) | 拟入 | 离线整段视频问答会遮蔽截止证据 → 在带时间戳的回溯、即时、前瞻任务中按时间喂视频 → 在线评价需同时检查看到了什么、何时答。 |
| [2501.05563 A-SRPT](https://arxiv.org/abs/2501.05563v1) | 拟入 | 混合并行训练的作业长度与拓扑代价都不定 → 迭代预测、训练图放置及单机 SRPT 代理 → 调度优先级是否需要绑定通信代价和预测误差。 |
| [2501.05680 EXION](https://arxiv.org/abs/2501.05680v1) | 拟入 | 通用 Transformer 加速器未利用多次去噪的迭代重复 → 分开做跨迭代 FFN 复用及单次 attention 预筛并做稀疏压紧 → 特化软硬协同是否值得不同质量及吞吐代价。 |
| [2501.05707 Multiagent Finetuning](https://arxiv.org/abs/2501.05707v1) | 拟入 | 同一模型循环采样可能耗尽轨迹多样性 → 从同底座独立微调、保留对话生成的分歧轨迹 → 自训练是否应保留多个专化数据分支。 |
| [2501.05712 HRMCR](https://arxiv.org/abs/2501.05712v1) | 拟入 | 整链全对分数突升易被解读为新能力 → 拆出推理分步表现、检查级联错误解释 → 评价应辨别聚合度量阈值与真实局部能力变化。 |
| [2501.05727 SCRIT](https://arxiv.org/abs/2501.05727v1) | 拟入 | 无审阅数据时自造 critique 可低质 → 用参考解生成对照批评，以能否纠正作过滤 → 训练有参考与部署无参考的边界及代理信号是否有效。 |
| [2501.05730 Element-wise Attention](https://arxiv.org/abs/2501.05730v1) | 拟入 | 点积注意力的 token 对交互昂贵 → 以逐通道距离和有限阶 Taylor 量构造可递推算子 → 线性历史统计在何种任务和近似阶数上能替代显式历史。 |
| [2501.05763 StarGen](https://arxiv.org/abs/2501.05763v1) | 拟入 | 视频扩散窗口限制长视角生成 → clip 内扩散、clip 间闭环使用空间 warp 和时间 overlap → 位姿约束与跨窗口一致性如何桥接。 |
| [2501.05803 DAS](https://arxiv.org/abs/2501.05803v1) | 拟入 | fine-tuning 可能过拟合奖励，近似 guidance 又偏离奖励目标 → 以 SMC 加温退火从目标重加权分布采样 → 单次采样计算换取奖励、分布覆盖与泛用性的取舍。 |
| [2501.05874 VideoRAG](https://arxiv.org/abs/2501.05874v1) | 拟入 | 视频检索只存字幕会丢视觉过程 → 检索直接使用视频表征、生成同时给视频和文本 → 何时应让检索与生成直接消费视觉证据。 |
| [2501.05952 SAIL-VL](https://arxiv.org/abs/2501.05952v1) | 拟入 | 小 VLM 的预训练和 SFT 数据规模收益不清楚 → 大量重标注、预训练 token sweep 以及按质量逐级 SFT → 质量如何改变增加数据的边际价值。只用 v1 口径。 |
| [2501.06126 Merging Feed-Forward Sublayers](https://arxiv.org/abs/2501.06126v1) | 拟入 | 容量受限时常整层删减 → 先选、排列对齐，再合并相似 FFN → 权重压缩可否保留每处 FFN 计算路径而不等同运行加速。 |
| [2501.05472 Waymo 3D semantic segmentation solution](https://arxiv.org/abs/2501.05472v1) | 代表性排除 | 明确任务为 Waymo 排名方案，未以基础模型机制或训练/推理系统为研究问题；不为排除补猜公开日期。 |
| [2501.05925 Navigating Tomorrow](https://arxiv.org/abs/2501.05925v1) | 代表性暂排 | 已读摘要：近训练截止日期的新闻测试本身是有用控制，但摘要只陈述未来事件预测任务和问型，尚未明确分离污染、概率校准或其他可复用评价增量；若有可改变判断的定点证据重开。 |
| [Kimi Vision Preview 上线](https://platform.kimi.com/blog/posts/changelog#2025年1月13日) | 代表性暂排 | 官方当日 changelog 明确多模态 API 上线，但记录未披露训练/推理机制及足够改变系统判断的评价，正在核对该版本接口边界是否有实质增量。 |

`/root` 独立校准：逐项核精确 v1 题摘和 DOI 日期包络；首批 12 个拟入均进入相称原证审阅。代表性复核支持 OVO 的证据可见时点、A-SRPT 的混并行约束、HRMCR 的整链/分步差异；`05925` 无新的概率校准协议，维持排除。A-SRPT 不外推所有 LLM；OVO 最早提交比 cutoff 晚 1 秒，满足下界。首批作者原证已落日报；不是终审。Waymo 为代表性排除样例，Kimi 仍按实际接口证据复检。

## 补充筛选（第二批 PRE）

读 exact-v1 完整题摘；对无机制说明的 `05901` 定点补读 §2/§6 确认后才提出准入。以下为拟入，早稿检查不等于通过，可能改为外部保留或窗外交接。精确提交及 DOI 登记时钟另见日期字段记录。

| ID | 拟判依据 |
| --- | --- |
| [2501.05554 LLMQuoter](https://arxiv.org/abs/2501.05554v1) | 全上下文 reader 受干扰 → 蒸馏小模型先摘证再答 → 选择压缩输出能否独立改善 HotpotQA reader，区别于只换检索器；不能默认跨语料。 |
| [2501.05629 Multilingual Scaling](https://arxiv.org/abs/2501.05629v1) | 总平均分可掩盖语言支持 → 按训练语料见过/未见、零/两样例、分类/翻译交叉测量 → 要逐口径问 scale 是否有效。 |
| [2501.05662 Cas-SEAT](https://arxiv.org/abs/2501.05662v1) | 小 VLM 长 prompt 难同时推理和自评 → 分解任务提示并作蒸馏训练 → 哪些阶段需提供自评监督、成本和质量代价是什么，只按 v1。 |
| [2501.05700 Linguistic Entity Masking](https://arxiv.org/abs/2501.05700v1) | token 随机遮蔽可能以高可预测字片浪费低资源目标 → 每个词性/实体 span 只遮一个子词 → 区分选择语义位置与保留词内上下文。 |
| [2501.05752 SEAG](https://arxiv.org/abs/2501.05752v1) | 固定展开树耗在容易题与语义重复 → 以初阶答案不确定性门控，并合并等义 action → 比较语义去重及搜索预算各自作用。 |
| [2501.05767 Migician](https://arxiv.org/abs/2501.05767v1) | 单图定位外挂到多图理解会丢图身份、对应抽象关系 → 显式多图标注与原生端到端多图定位 → 测图间关系时要同时验引用图和坐标。 |
| [2501.05892 STGen](https://arxiv.org/abs/2501.05892v1) | 强生成器会写平面文字但在变形布局退化 → 平面语义 latent 与目标 glyph 结构作为两路去噪条件 → 单一几何提升可能牺牲上下文和谐度。 |
| [2501.05901 Valley2](https://arxiv.org/abs/2501.05901v1) | 摘要榜单不足；§2 和 §6 定点确认双视觉分支及卷积式 Token Compressor，在若干配方消融中性能/视觉 token 数并不同步 → 压缩负载和保留视觉能力应分开验。 |
| [2501.05926 SCM 双协议](https://arxiv.org/abs/2501.05926v1) | 二元问卷易漏人群和开放生成行为 → 把同一 SCM 构念用于受控问卷与创意生成 → 不能把闭式偏见测量当实际文本产出的代理。 |
| [2501.06035 SkeletonDiffusion](https://arxiv.org/abs/2501.06035v1) | 多样性指标可能奖励骨长漂移 → 在噪声协方差中加入骨架关系并独立测有效率 → 几何一致性须与多样性分别验收。 |
| [2501.06062 IDfree-PL](https://arxiv.org/abs/2501.06062v1) | 去掉静态 ID 后固定 embedding 仍可做身份代理 → 本地生成有重叠的用户条件分布 → 依据攻击假设衡量个性化与可识别性，不能只凭匿名字段。 |
| [2501.06066 CD-CI](https://arxiv.org/abs/2501.06066v1) | 设备不能常驻校准 ensemble → 离线 conformal 校准 teacher/student 分布散度，线上围绕 student 形成集合 → 区分覆盖 teacher 与覆盖真实标签。 |
| [2501.06148 Diffusion samplers](https://arxiv.org/abs/2501.06148v1) | 无目标样本时 GFlowNet 与连续 SDE 采样目标难比较 → 有假设的网格趋细等价，再检验粗训练/细评估 → 不把推导等价写成有限步相同。 |
| [2501.06164 MAS](https://arxiv.org/abs/2501.06164v1) | 相关表征相似不能回答反事实可互换 → 可逆对齐后双向替换特定因果变量 → 区分可读出与特定变量的干预等价。 |
| [2501.06173 VideoAuteur](https://arxiv.org/abs/2501.06173v1) | 只有文字导演使各 clip 的视觉状态断裂 → 交错自回归地产生动作/字幕与视觉嵌入，给片段生成器 → 检验哪种 latent 空间可预测且可被视觉解码器消费，不把烹饪结论外推。 |
| [2501.06186 LlamaV-o1](https://arxiv.org/abs/2501.06186v1) | 终答隐藏视觉推理的分步退化 → 逐步评估及分阶段视觉推理训练 → 对分步质量和 test-time search 费用分别验收；作者列 01-10 代码/模型与 01-13 论文事件，正对卡版本。 |
| [2501.06187 Video Alchemist](https://arxiv.org/abs/2501.06187v1) | 多主体参考同时给出时身份与内容易混同 → 在 DiT 中绑定主体字词和引用图并用数据扰动抑制复制 → 验证开放参考条件下身份保持、非复制与生成预算。 |

边界排除（按主题抽查，非 735 篇逐个筛）：`05465` 小模型综述以术语/文献整理为主，未提供新的计算/能力比较证据；`05468` LatteReview 串接既有文献筛选与结构化抽取，未报告新的通用执行约束；`05470` RTLSquad 的验证针对生成 RTL 的功能/PPA，Agent 拆组/决策解释不是新的 Agent 执行或服务证据；`05474` 缺模态情感分析属特定判别任务，不能把其教师/学生搭配当新的基础模型交付约束；`05483` DVQ-VAE-2 是人手/物体网格抓握生成，未进入策略、控制或环境动作反馈；`05497` 文档版式合成和框位置用于分类，但未建立改变当前底座选择的证据；`05552` 测术语历史语义差异是语言应用，未定义新的时间泄漏或评估机制；`05666` VQE 参数生成属暂缓 AI for Science；`05687` 单场景图检测器的查询与解码组织不直接改变多模态基础模型表示的取舍；`05764` 已知概念向量干预用于风格/情感等，尚未展示有别于旧 activation steering 的根本控制边界（读题摘）；`06051` 将已有 RoPE 应用于 ASR，摘要仅相对位置编码错误率对比，未报告外推边界或新的 RoPE 因果机制。上述初筛排除不补造日期。`05965` 仅保留其防御侧威胁信号（分段中间状态不是隐私承诺，不复现或传播攻击方法），正核查本日能支持的最小处置。

`/root` 对第二批作独立边界校准并抽核九份原始题摘：06035 只采多样性指标误计几何畸变的证据，05926 限闭式/开放协议，不推社会判断；05662 不宣称同成本全域迁移；06062 仅限防御语义和作者观察假设；06148/06164 单独核早稿。初查未把 06148 随其他 16 篇自动入选；后来由确切早稿证据关闭，见本页末节。

- `05495` LSEBMCL 已读完整 exact-v1 摘要；能量模型生成旧任务潜变量是这里的局部 NLP replay 选择，未显示与本项目基础模型训练或跨部署状态的取舍，也未显重大纠错/安全信号；排除，不额外追登记跨日后的公开日。
- `05965` exact-v1 题摘与 §§3.3、4.1、5 的受限防御结论成立，承载的是“切层后仍可能泄漏”的反证，不记录攻击方法、复现或指标。现有 Ch72 已明写 split-learning 的中间 activation、gradient、update 共享风险与双验收，归已有覆盖。日期同其他正常公告档。
- `06148` 具名原作线索为 `1hT2fsHbK9`，明确不同于用户停查 ID；初查官方 forum 和两个公开 API 被拒绝，暂隔离。后恢复已公开快照与旧附件而去重，不能拿 2026 TMLR 出版日期替代。

## arXiv 有界检索原件与停止位置

- 12 类 arXiv 官方 [2025-01 月列表（以 cs.CL 为例）](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=2000)均返回 HTML；固定参数 `skip=0&show=2000`。用当日 `registered` 首尾 `2501.05454` 至 `2501.06188` 作题名补检范围，不读列表内 1 月其他批次，不宣称这些 ID 本身是公告证据。重点浏览模型/架构/评价（CL/LG/AI），视觉/视频/生成/世界状态与 VLA（CV/RO），加速器/GPU/并行与调度资源（DC/AR/PL/OS/PF），证据检索、多 Agent 和工具规划（IR/MA）。月页返回的目标段身份数按这 12 类（CL、LG、DC、AI、CV、RO、AR、PL、OS、PF、IR、MA）为 `55/58/15/82/73/19/5/2/0/2/12/7`，跨类相重；其基数是标题查漏的切片，不是逐一评估结论。AI/LG/CV 第 1 页达 2000，但该页已覆盖 ID 段两侧；更早/更晚不作候选，跨分类补以 DataCite subject，12 类均纳入主题表达检索。用 `language model, LLM, multimodal, vision-language, attention, diffusion, agent, transformer, reasoning, robot policy/action/manipulation, GPU, parallel, inference, pretrain, retrieval, latent, alignment, calibration, embedding, scaling` 的首轮词组配合较专门的题名表达查漏；不是按词命中自动入选。官方 export Atom 的同档提交/主题查询返回 403，替代以官方月页、OAI 与精确版本；未从失败响应推断零项。
- [DataCite 当日](./ARXIV_DATES.md)为 1 页 735 个 DOI，从中只按上述主题定点读条目，不扩大到物理、生物、医疗等；以 ID 去重。本日拟采用材料逐个对 arXiv v1 提交历史和同 ID DOI；按日期包络归属。2025-01-13 OAI [公开接口](https://export.arxiv.org/oai2?verb=ListRecords&metadataPrefix=arXiv&set=cs&from=2025-01-13&until=2025-01-13)回复 333 个当前记录、无 `resumptionToken`；OAI 日期为索引变更摘要，不等高精度事件发布时钟。只在有具体修订/纠错信号的主线题名读必要版本段落，旧记录之后再次更新会从该视图消失，不能拿 333 作全部修订分母。按 arXiv 规则和精确提交签名核最早界，重要修订缺公布上界时隔离。
- [HF 01-13 推荐列表](https://huggingface.co/papers/date/2025-01-13)单页与具名各纸卡仅作标题身份或作者项目补线索，页面推荐日和论文提交展示字段不判断落窗。官方 `list/cs.DC/2025-01-13` 返回 400，Wayback `cs.DC/new` 01-12～01-14 的 CDX 无快照；对 `05460` EPD、`05475` RetroRAG、`05484` GLC-Diffusion 逐篇查作者页、官方 arXiv 及相关目录，v1 窗内 DOI 登记与早交记录无法推出同日下界。RetroRAG、GLC 还在 OAI 截面被标 01-13 更新，字段是日期级索引更新，不补造 GMT 午夜或用其代实际公告；EPD 的后续原件有 ICML 2025 成稿，不改变原始公开边界。后由 `cs/new` 原榜而非上述不足字段定点恢复，见本页末节。

## 版本与早期工件

| 材料 | 检查内容与处置 |
| --- | --- |
| [SAIL-VL-2B 版本记录](https://huggingface.co/api/models/BytedanceDouyinContent/SAIL-VL-2B/commits/main) | 2024-12-20T06:21:00Z 仓建立，07:40:47Z 更新模型；[01-08 模型卡](https://huggingface.co/BytedanceDouyinContent/SAIL-VL-2B/blob/ee8d1fb53f298fb08bbdbf0149c882d66ea0ab4e/README.md)发布的是模型简介、榜单、课程概念，并注明将继续发细节。后续 01-16 给 arXiv 号的卡把月份年份写为 `2024-1-10`，不用于精确论文日期；本日报只用 01-13 v1 的 100M 样本、131B token 曲线和课程对照，不把权重公告搬到本日。 |
| [LlamaV-o1 发布日志](https://github.com/mbzuai-oryx/LlamaV-o1#updates) | 作者列 01-10 模型/代码/数据、01-13 技术报告；[模型仓历史](https://huggingface.co/api/models/omkarthawakar/LlamaV-o1/commits/main)有 `2024-12-18T20:01:05Z` 上传，不能仅由仓 commit 时钟推对外可见性；[首模型卡](https://huggingface.co/omkarthawakar/LlamaV-o1/blob/01a18cbc40d12e121ee25dcb892e2d9e5aee91b9/README.md)最早正文时钟是 `2025-01-12T23:08:03Z`（当窗），已有概要，但训练、评价消融和 GPU-hour 完整设计见技术报告。只处理论文增量。 |
| [Valley2 v2](https://arxiv.org/abs/2501.05901v2)、[Migician v2](https://arxiv.org/abs/2501.05767v2) | 精确后续提交为 `2025-01-13T02:34:19Z`、`2025-01-13T10:38:32Z`；均早于当日周一美东 14:00，下一正常公告最早已到北京时间 01-14，不能因本窗提交而替换 v1。 |
| [AlgoFormer v2](https://arxiv.org/html/2402.13572v2) | 同 v1 比较：§5.5 语言任务、§5.6 计算对照有具体扩大，不只 TMLR 版式。初查 v2 提交 01-10T09:11:39Z、OAI 01-13 变更只能暂隔离；定点新证据显示 TMLR 同增量更早公开，见末节。 |
| [SafetyPrompts v2](https://arxiv.org/html/2404.05399v2) | 扩大语料范围至 2024-12、144 项，并扩展用途/数据集附录；不把综述增多当成安全能力机制。初查 v2 提交 01-10T09:54:54Z、同 OAI 更新不足以落窗；后由原榜与正文修订证据收录，见末节。 |
| [Disc. Class Tokens v4](https://arxiv.org/html/2303.17155v4) | v3/v4 核核心训练时 class-token 优化与 CUB/iNat、ImageNet 评价，不见结论反转；v4 整理为 ICCV 论文布局，去掉原附录而非提供新的正面实验，未作重要机制事件。 |
| [MergeKit v3](https://arxiv.org/html/2403.13257v3)、[Factorized Diffusion v2](https://arxiv.org/html/2404.11615v2) | 对上一版定点比较，前者新增 GUI 工作流说明而保持已有合并/分块机制；后者注明 ECCV camera-ready，新增展示/局限叙述，分解重组/主要评价协议沿用。未发现影响本次判断的修订。 |
| [HULA v2](https://arxiv.org/html/2411.12924v2) | 定点核在线数据依旧是 663 个 JIRA issue、527 出计划、433 计划获批的受限流程，SWE-bench 和实际人类批准责任仍区分；版本重写叙述不构成新部署范围或评价口径。 |
| Join-aware Table Retrieval、JourneyBench、Aria、Active Inference Multi-LLM、GeoX、Consistency Checks for LM Forecasters | 对比 `2404.09889` v2/v3、`2409.12953` v3/v4、`2410.05993` v3/v4、`2412.10425` v2/v3、`2412.11863` v1/v2、`2412.18544` v1/v2 的主结构和中心对照，定点检查变更，未见机制、主要评价协议或安全结论实质差异。不能把 OAI datestamp 当作全部版本的首公开日期。 |

## 机构查漏的停止范围

机构入口均按 2025-01-13 及临近夹窗记录检查，不遍历历年研究。OpenAI 按日期查 Research 与名义当日原帖，命中政策 Economic Blueprint；Anthropic 命中同日 ISO 管理体系认证公告，读清该认证承载治理流程而不是新增模型实验、安全保证或系统发布，均不入选。Google Research 博客的 2025-01 月页共列 01-16、01-22、01-23 三条；DeepMind/Research Publications 与站内目标日主题查漏不把无筛选当前列表当作 2025 历史清单。Meta FAIR 用发布目录及目标日站内查漏，已定位 2024-12-12 和 2025-02-07 两批次（夹窗，不声称之间不存在所有稿件）。

Qwen 官方 Blog 实际停止在第 4/5 页交界（2025-01-14 Process Supervision / 2024-12-25 QVQ），只读目标边界条目；DeepSeek changelog 读 V3 至 R1 邻接发布；Kimi changelog 读 2024-12-02、2025-01-13、2025-02-17 三区及 MoonshotAI 仓库公开的 k1.5 论文索引，1/13 的 vision preview 只是上线事实，不用后来正式宣传替代机制证据。智谱优先 Research，结合 Release Notes 和官方里程碑锁定 GLM-Zero-Preview 为 2024 年 12 月（原仅月份不补日期），现有目录没有本窗技术材料。Seed 查论文与 Research、01-20 实时语音、01-22 Seed1.5 和抖音内容团队作者工件，作者稿和 arXiv 重合去重。ERNIE Blog/Research 与 ERNIE 4.5 repo 从 2025 年 6 月向近日回看，旧窗口靠主题限日索引，不将目录晚出现说成百度当时不存在。MiniMax 英中博客与 Agent 技术页按日期扫相邻发布；中文列表明确 MiniMax-01 为 2025-01-15。MiMo 官方第一代 MiMo-7B 仓库更新日期晚于本窗，不把它当当前模型目录的零命中。

## 后到原件：具名来源增量的停止位置与准入

只恢复指定 arXiv 原榜位置和两份具名早发原件，另核一个表外作者预印本；原始日期、快照散列和确切入口见 [ARXIV_DATES](./ARXIV_DATES.md#定点恢复原榜与具名原件)。没有重刷每日来源或给 551 个榜单行逐篇分派判断；既有 29 项不重评，不访问或替代检索停查来源，AI for Science 暂缓不变。补查读各具名精确版本的完整题摘；当前原始事件页未见影响本次命题的撤回或勘误。需要同家族对照的，仅核可改变本窗处置的原版本和必要章节。

| 精确身份 | 准入理由与最终证据边界 |
| --- | --- |
| New #4 `2501.05460v1` | Encode/P 共置省交接但共享资源 → 以独立模态缓存交接 embedding → 按 TTFT/TPOT 和资源而不是更低 payload 自动选 E/P/D。收录，标准；只采同引擎改造的合成图像证据，图文 IRP 口径不作倍率。 |
| New #16 `2501.05475v1` | 只追加会固化早期误检 → 用新结果重排原文和派生线索并触发检索 → 分别验取证改善、派生事实支持和总调用。收录，标准。 |
| New #23 `2501.05484v1` | 单局部窗口看不到远期身份，扩大窗口不保证接缝 → 同轨迹融合长时间跨度和重叠局部片段 → 长程结构与运动/局部质量各验。收录，标准。 |
| New #297 `2501.06148v1` | 原附件已公开网格极限、训练/评估离散化和关键实验对照；本窗为同核心 arXiv 事件，不收录，不产生 Books 待办。 |
| Replacement #386 `2402.13572v2` | §§5.5–5.6 刚相对于 arXiv v1 出现、但没有相对于 TMLR 同核心早发成稿新增（Tables 1–2 与计算边界相同）。恢复日期后去重，不评分；本窗不采用其科学应用内容。 |
| Replacement #390 `2404.05399v2` | 数据集数无法解释独立覆盖 → 本次新增来源/复用统计及自然交互覆盖边界 → 不把增加的条目当新增独立安全证据。收录，只深入本次修订，不重复评分；保留防御侧审查边界。 |
| 表外 `10.20944/preprints202501.0901.v1` | 固定图有 padding 或串行 Pipe 开销 → 把同一投影的动态尾段交给 GPU 并保接合 → 静态图足够、GPU 不暇或净成本不合时不切分。收录，2+2+2；按实际 Ch49 缺口深入形状分工，其他实验按相称深度。后续 arXiv 同家族，不重计首发。 |

`/root` 独立准入校准先核三篇 arXiv 新稿、二个 Replacement 和 HeteroLLM 的实际增量，再复核具名同核早稿造成的去重；确认 AlgoFormer 应按早发 TMLR 排除、SafetyPrompts 只有来源覆盖差额可收。HeteroLLM 的 Ch49 书稿由 `/root` 写入，经本日报作者对实际书稿做独立写后回读，静态块的串行用词已改准；报告整体语义终审见日报 §6。
