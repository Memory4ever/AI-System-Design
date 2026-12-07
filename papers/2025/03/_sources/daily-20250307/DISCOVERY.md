# 03-07 Daily：主作者发现与准入停点

- 报告日 2025-03-07，只处理北京时间 2025-03-06。等价窗口 UTC `[2025-03-05T16:00Z, 2025-03-06T16:00Z)`；无 Catchup。
- 首轮执行 2026-12-02 11:39–11:47 CST (UTC+08:00)。未读取其他 Daily 或旧 Weekly 来构造候选；混元按暂停约定仅列、不访问或替代。
- 本记录留存首批主作者判断。未发生独立准入校准；待核事项和后续改判不覆盖本段初始判断。

## arXiv：官方原始日榜及时间边界

1. 官方 `/list/cs/2025-03-06`、`/list/cs/20250306` 都返回 HTTP 400；[2025-03 月表](https://arxiv.org/list/cs/2025-03)不是日榜。用[存档 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=2025030521&to=2025030607&output=json) 查 arXiv 官方 `/list/cs/new` 的实际 HTML，不把 CDX 日期单独当出版日期。
2. [20250305222941](https://web.archive.org/web/20250305222941id_/https://arxiv.org/list/cs/new) 和 [20250306020014](https://web.archive.org/web/20250306020014id_/https://arxiv.org/list/cs/new) 的榜头为 Wednesday, 5 March 2025；传输后段超时，但所用榜头已收到。[20250306030249](https://web.archive.org/web/20250306030249id_/https://arxiv.org/list/cs/new) 和 [20250306150228](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs/new) 已拿到完整榜头/节数和 HTML 尾，均显示 Thursday, 6 March 2025。四份捕获时点换算北京时间分别为 03-06 06:29:41、10:00:14、11:02:49 和 23:02:28；不将可能含缓存的捕获时点视作系统切换时刻。
3. [2025-01-06 版官方日程及发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：该批周三 20:00 New York 公告、周三夜至周四早邮发。按当时 EST 对应周四 09:00 北京时间；日程、逐条身份及同日官方榜联合支持公告日，不声称实际时分秒。以 ChronosPipe、RASD、Visual Attention Sink 的官方精确稿作日期控制：三者显示 03-05 submitted，却实际出现在 03-06 公告批。替换、跨列与首稿分别处理，首公开仍要处理已有更早正文的线索。
4. 已读取的底本为 20250306150228 replay（2,257,787 字节，SHA-256 `f7cce092024ebf25f315297276ae3a5ef15e6de3029c4d91251c9e7e652ce0e7`）。按 `#articles` 的节头及每个 dt/dd、Subjects、title、摘要和 comments 解析。只有一个页面：`more/all` 无链接；从 #1 至 #751，尾项 `2503.02870`。New #1–381 为 381 条，Cross #382–437 为 56 条，Replacement #438–751 为 314 条；751 个 arXiv ID 唯一。按 Subjects 相交，约定 12 类出现于 611 条榜位（不是需审/已审数）。不用未限定日期的全年目录补齐，更不用 submitted API 代替公告榜。
5. 另对 12 个分类的 `/new` 用 Wayback Availability 的 `timestamp=20250306150228` 探测。cs.CV 有当窗捕获；CL、LG、DC、AI、RO、AR、PL、IR、MA 返回最近为窗外，OS、PF 首次超时；按 `from=2025030603&to=20250306155959&filter=statuscode:200&collapse=digest` 的 CDX 对 CV、CL、OS、PF 补查，CV 返回 20250306100858，另外三类没有捕获行。精确日的主题检索仍以包含这些类别交叉标签的 CS 总榜为原始记录；不把找不到各自镜像声明为该分类空榜。

## 主题入口、查询与停止点

查询本地原榜 DOM 的 Subjects，交集为 `cs.CL cs.LG cs.DC cs.AI cs.CV cs.RO cs.AR cs.PL cs.OS cs.PF cs.IR cs.MA`，按 ID 归并。不限定 primary subject；例如 #1 的 primary 是 cs.CY，但交到 cs.CL，进入标题发现视图。

| 范围 | 实际主题召回 | 截止位置 |
| --- | --- | --- |
| CL、LG、AI | 标题同义词：LLM/large language model/foundation model/language model、Transformer、pretrain、instruct、post-train、reward model、preference optimization、reinforcement learning、distill、reasoning、context/attention、prompt | 标题定位跨三节到 #751；读取相关完整题摘后才判断。首批拟入选已固定，其余题摘待归并 |
| DC、AR、PL、OS、PF | 标题同义词：GPU、accelerator、quantiz、tensor、collective、parallelism、KV、speculative、model serving；定点补看有明确调度、吞吐、runtime、资源/SLO 含义的标题 | 同一原榜三节到 #751；新稿补看 #74、#130、#178，替换看到 #646；不扩到通用分布式、OS 或硬件论文 |
| CV、RO | 标题 VLM/vision-language、multimodal、diffusion、world model、VLA；补看从演示收集到 policy、视频重构/生成及空间控制的明确相关标题 | 新稿有界标题补检至 #381（GEN3C），交叉/替换只跟主题、版本、纠错信号 |
| IR、MA | 标题 RAG/retrieval、language agent、tool call、agentic；补看规划执行、合成 agent workflow、工具和记忆 | 定点看 #15、#19、#67、#136、#275、#354、#376 与替换 #466、#653；不扩传统推荐或博弈 |

抽取初始表达式还用了 token、multilingual 等召回词；不以命中这个表达式决定入选。补看未命中相关标题的例子是 KodCode #20、State-offset #271、MASK #380 和 GEN3C #381。判定停止于“是否有可检验的具体设计增量”，不拿 751 个榜位作逐项排除/深审队列。

## 首批拟入选：送独立准入校准

已读下列日榜完整题摘或官方发布核心说明。题摘中的收益暂不作为报告证据；报告第三节保留首批分数和审阅问题。

| 身份 / 榜位 | 原约束 → 具体增量 → 值得重看的选择 |
| --- | --- |
| [QwQ-32B](https://qwenlm.github.io/zh/blog/qwq-32b/)，官方 03-06 | 单一可验证奖励覆盖不了通用能力 → 官方披露分段引入通用奖励模型和规则 → 重看奖励阶段调度；不从厂商成绩反推因果或预算 |
| [KodCode v1](https://arxiv.org/abs/2503.02951v1)，#20 | 合成解答无可执行验证 → 题/解/测试成组，自验证并用于拒绝采样 → 重看合成训练集何时能同时产出验收信号 |
| [Judgment Distribution v1](https://arxiv.org/abs/2503.03064v1)，#70 | 文本/贪心评审丢失概率分布 → 同评审比较多个读出规则与 CoT 条件 → 重看评估系统应保留哪级输出 |
| [ChronosPipe v1](https://arxiv.org/abs/2503.03182v1)，#130 | 以 pipeline bubble 为主不足以约束峰值 HBM → 调度、重算和卸载联合对齐激活复用时距 → 重看显存预算下如何选流水线 |
| [Visual Attention Sink v1](https://arxiv.org/abs/2503.03321v1)，#196 | 高权重常当作视觉信息流 → 检测部分视觉 sink 的异常激活和屏蔽反证 → 重看如何用干预判定视觉 token 的功能 |
| [RASD v1](https://arxiv.org/abs/2503.03434v1)，#241 | 草稿写满验证预算或在新领域失配 → 检索树和模型树共享前缀再验 → 重看 draft 来源与验证预算的取舍 |
| [SafeVLA v1](https://arxiv.org/abs/2503.03480v1)，#262 | 任务成功不约束碰撞/风险 → 训练将代价约束与回报分开 → 重看仿真约束能支持的安全声明范围 |
| [State-offset Tuning v1](https://arxiv.org/abs/2503.03499v1)，#271 | soft prompt 需要让偏移经状态递推传播 → 改为在每步状态注入可训练偏移 → 重看 SSM 适配应选输入还是状态位置 |
| [PowerAttention v1](https://arxiv.org/abs/2503.03588v1)，#313 | 固定局部链接限制多层可达范围 → 分层稀疏跳距并验证任务 → 重看被允许的远程依赖与代价；可达不等于实际利用 |

### 代表性排除

| 身份 / 榜位 | 主作者停点与理由 |
| --- | --- |
| [Classroom AI Tutor Perceptions](https://arxiv.org/abs/2503.02885v1)，#1 | 日榜标题及摘要。贡献是师生等群体的认知与采集框架；未改变通用模型训练、Agent 执行或系统评价设计。 |
| [Vision Transformers on the Edge](https://arxiv.org/abs/2503.02891v1)，#6 | 标题明确是压缩和加速综述，先按边界抽样，未定位具体反证。未为无必要的首公开另开请求；如复核发现定量统一对照，可重开。 |
| [LiteWebAgent](https://arxiv.org/abs/2503.02950v1)，#19 | 日榜完整摘要。开放部署和动作生成/定位解耦是有用实现，但所述 function calling、既有 planning/memory/tree search 与两种 UI 集成未给出新增可靠性条件或受控架构差异。 |
| [Domain medical annotation](https://arxiv.org/abs/2503.03261v1)，#170 | 标题明确是生医文本挖掘中的标注替代，未定位通用模型/系统机制；领域应用不借 Evaluation 重入。 |
| [TEDDY](https://arxiv.org/abs/2503.03485v1)，#264 | 标题明确为单细胞领域基础模型，AI for Science 暂缓；当前报告不采用其结论。 |
| [ILLC / SpArX](https://arxiv.org/abs/2503.03693v1)，#357 | 日榜完整摘要。对象是小型 MLP 的论证解释结构保真，给定表述未连接到本项目模型/执行链。不是因规模小自动排除。 |
| [DualDiff+](https://arxiv.org/abs/2503.03689v1)，#356 | 日榜完整摘要。以特定驾驶场景 occupancy 条件与前景重建为主、评价是域内生成及下游感知；未展示通用持久世界状态、行动条件转移或生成执行的新边界。 |

## 已发现、未完成的定点判断

- 已读完整摘要但不并入首批校准样本：#30 InfiniSST、#32 LINGOLY-TOO、#41 CONFST、#79 AirExo-2、#83 AHCPTQ、#90 Monitoring Decoding、#100 MM-RM shortcut、#102 multi-round theory、#115 DSVD、#116 Model Collapse position、#136 SpiritSight、#140 variance-aware loss、#144 spectral bias、#157 FANS、#172 ShortDF、#275 parallel planning/acting、#315 K-quant calibration（负结果不能按不显著直接排除）、#317 diffusion local bias、#338 token privacy、#346 LION-FS、#348 concept vectors、#354 MAS-GPT、#360 SoftMatcha、#362 knowledge learning、#365 video tokenizer、#366 safety alignment、#372 distilled reasoning、#374 OTTER、#376 CHOP、#378 process self-rewarding、#380 MASK、#381 GEN3C。下一步按各自新增命题和真实首公开作准入，不视为已关闭或已入选。
- 安全、纠错和版本信号单列待核：#60 RLHF platform security、#125 AttackSeqBench、#361 agent memory security、#491 Alice in Wonderland v3 的控制实验、#646 [Online Scheduling](https://arxiv.org/abs/2502.07115)证明说明、#670 [Emergent Misalignment](https://arxiv.org/abs/2502.17424)。仅记录身份和待复核点，不整理攻击复现方法。另跟 #466 StableToolBench、#598 NVILA、#631 Kimi k1.5、#648 DarwinLM、#653 LaRA、#734 SSM dynamic token selection 的当窗替换差分；其余只按主题与具体信号定点挑出。
- [A2Perf](https://arxiv.org/abs/2503.03056v1) #67：日榜是 v1 arXiv，可能有更早同正文；[OpenReview ETrYbzKjat](https://openreview.net/forum?id=ETrYbzKjat)当前网页工具被 challenge，但找到同作者稿 PDF 线索，待恢复根帖公开历史再认定。
- [Kimi k1.5](https://arxiv.org/abs/2501.12599) #631：当窗替换是 v2，官方版本历史 `Wed, 5 Mar 2025 02:16:32 UTC` 是 submitted，榜为发布事件；不能拿现行 v4 当当日稿，也不能由同为 614 KB 判断未变。待围绕训练、长短 CoT 及评估结论定点看差分。
- [HF 日期页](https://huggingface.co/papers/date/2025-03-06)只补发现，不作日期依据。未找到新原始事件之前不自动增加按需来源；A2Perf 的 OpenReview 定点是已触发材料恢复，不运行其他会议扫描。

## 校准后补查：分类、版本与首公开

- [cs.CV 原始分类日榜](https://web.archive.org/web/20250306150228id_/https://arxiv.org/list/cs.CV/new)实际恢复到同样 Thu 6 Mar 榜，76 New / 23 Cross / 76 Replacement，单页到 #175。175 个 ID 与 CS 总榜对比仅多 [PD-VLA v1](https://arxiv.org/abs/2503.02310v1)；其 v1 已在[上一批 Wednesday 5 Mar 新稿](https://web.archive.org/web/20250305231837id_/https://arxiv.org/list/cs/new)出现，本窗是次分类交叉，不重复入选或记作首次公开。说明总榜能覆盖多数主线主题但不能断言各子类的全部交叉事件；其他分类没有同日镜像时仍保留这条限制。
- #631 [Kimi k1.5 v2](https://arxiv.org/html/2501.12599v2)：以 v1 作定点差分，只比官方 HTML article、归一精确版本资源路径。变动落在贡献者顺序，未见方法、训练、长短 CoT 或关键结果文本改变；不对未比较的二进制资产作逐字相同声明。关闭本次技术替换事件，不关闭原家族的历史审阅。
- #646 [Online Scheduling v3](https://arxiv.org/abs/2502.07115v3)：历史榜显示待补 Theorem 5.3 证明说明，准确版本由官方 submission history 锚定，v3 已撤回。以撤回版本关闭，不入选、不评分、不进入 Books；不以 2025-05 或 2026-01 的替代正文恢复本窗结论。
- #648 [DarwinLM](https://arxiv.org/abs/2502.07780)、#598 [NVILA](https://arxiv.org/abs/2412.04468)、#665 [SuperGPQA](https://arxiv.org/abs/2502.14739)仍需精确替换差分，不能只凭本来工作的价值就加进 03-06 候选；Seed 官方 [SuperGPQA 博客索引](https://seed.bytedance.com/en/blog_list/frontier-research)的 03-04 是另一个窗外发布事件。
- #670 [Emergent Misalignment v4](https://arxiv.org/html/2502.17424v4)：相对 v3 的归一 article 文本只改 Appendix Fig. 18 caption，明确从十个训练运行随机取一个曲线，且提供方 loss 定义未确认。它纠正训练曲线证据口径，不是新安全机制或额外复现。保留为独立抽核项：不得把 Fig. 18 读作十次合并或已知损失函数，不重复列旧家族候选。
- #466 [StableToolBench v5](https://arxiv.org/html/2403.07714v5)：相对 v4 精确 article 差分只见 §3 Table 4 的一个 3.5 0613 行标签由 C 改 D；该表实测数值和方法描述未变。留给独立纠错抽核，比较这行时以 v5 标签为准；本次不把标签纠正重计为新 benchmark。
- #653 [LaRA v2](https://arxiv.org/html/2502.09977v2)：对比 v1 只见摘要与相关工作数值分隔符和引述基线名称拼法变动（包括 GPT-4-3B→GPT-43B 原样异常），不采用该引述拼法为模型身份，未见基准设置或结果变动。关闭本窗替换判断。
- #491 [Alice in Wonderland v5](https://arxiv.org/html/2406.02061v5)：榜上“v3.0”是 comment 的稿件名，不是 arXiv 版本；精确 v5 相对 v4 新增近期 reasoning/distilled 模型与 Friends/Plus/Circles Colleagues 控制。§3.4 与后段 Figs. 28–31 对旧题暴露作区分，部分低难度等结构变体仍大幅波动，大模型/蒸馏整体又比早期常规模型进步。是设计反证的实质更新，拟入选待独立；不重评分，不接受“因 RL 或 SFT 之一导致”或对所有推理的否定。
- #734 [SSM Dynamic Token Selection v2](https://arxiv.org/html/2405.19036v2)：相对 v1 新增 SSM+非线性层的动态 token 选择构造和两个合成任务；非参数回归在限定函数类才可与 Transformer 比率。是实质修订，拟入选待核精确假设与旧稿家族归属，再走独立校准；不重评分，不以构造证所有自然长文任务。
- #67 A2Perf：[Farama 维护的 PyPI artifact](https://pypi.org/project/a2perf/0.1.0/)精确 JSON upload 在 2024-09-06 UTC，[作者项目页](https://korneelf1.github.io/blog-a2perf.html)标题和技术对象相同、标 2024，但页面又谈 2026 投稿，不能替完整稿历史。可确定 benchmark 家族不是本日初次有 artifact；不能据 artifact 唯一认定论文首次正文或是否新增能耗/泛化设计。OpenReview 页面、PDF 锚及两个 notes API 的精确 ID 请求受挑战，保留同核心公开正文/新增判断，不计确定候选。

## 校准后补查：逐源实际停止处

| 源 | 本轮补到的边界与处置 |
| --- | --- |
| SRC-OPENAI | [Research 新闻](https://openai.com/news/research/)实际读到默认页“Load more”，未恢复 2025 分页。以近窗的 [GPT-4.5](https://openai.com/index/introducing-gpt-4-5/) 02-27、[NextGenAI](https://openai.com/index/introducing-nextgenai/) 03-04、[Agent 工具](https://openai.com/index/new-tools-for-building-agents/) 03-11 定点校核；`site:openai.com/index "March 6 2025" + model/research`补查主要返回 02 月 Deep Research/后到项目，并非历史原目录覆盖。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和 News 历史窄搜止于 [02-24 Claude 3.7](https://www.anthropic.com/news/claude-3-7-sonnet)、[03-06 OSTP 意见](https://www.anthropic.com/news/anthropic-s-recommendations-ostp-u-s-ai-action-plan)和 [03-13 隐藏目标](https://www.anthropic.com/research/auditing-hidden-objectives)。OSTP 原网页结构化出版字段在窗内，正文是政策建议及引用已发布模型，不是新模型/系统机制。当前 Research 未恢复可分页的历史全集，未据此称零命中。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Pubs](https://research.google/pubs/)的 2025 年入口及 [03-12 Gemini Robotics](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world/)。表外同机构 [Google Search AI Mode](https://blog.google/products-and-platforms/products/search/ai-mode-search/)网页正文日期是 03-05，原始 JSON-LD `datePublished=2025-03-05T17:00:00+00:00` 落在北京时间 03-06。披露并发 query fan-out 和聚合，未给任务/检索/成本对照、停止或验证设计；记产品事实，不入选。Pubs 的当日边界未闭。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Blog](https://ai.meta.com/blog/)止于当前默认页，FAIR Publications 将匿名请求重定向到登录；原始 [Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/) 04-05，已排除窗外。补查 `"March 6, 2025" site:engineering.fb.com OR site:ai.meta.com` 未落到当窗相关具名原发布，不能替历史目录。 |
| SRC-QWEN | [Page 3](https://qwenlm.github.io/page/3/)接 [Page 4](https://qwenlm.github.io/page/4/)夹住 03-06；[发布](https://qwenlm.github.io/blog/qwq-32b/) JSON-LD 与 `article:published_time` 同为 `2025-03-06T00:00:04+08:00`；[HF 模型卡](https://huggingface.co/Qwen/QwQ-32B)是同家族分发证据，不另计。 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)、[API 公告索引侧栏](https://api-docs.deepseek.com/news/news250325/)（01-20 → 03-25）与[官方 open-infra-index](https://github.com/deepseek-ai/open-infra-index)；具体 5 项 FlashMLA/DeepEP/DeepGEMM/DualPipe/3FS 分别请求 GitHub `releases?per_page=100`，返回 0/1/10/0/0 条发布，其中 02-24 至 03-31 无日期项。窗口内项目创建查询返回 0；发布与仓库发现切片不扫普通 PR，不能推无未标记历史部署。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)实际历史列表 02-19 → 03-03 → 04-07；[官方 Kimi-k1.5 repo](https://github.com/MoonshotAI/Kimi-k1.5) releases API 数为 0，组织窗口项目数为 0。日榜 v2 正文比较已关闭，见上。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[Release Notes](https://docs.z.ai/release-notes/new-released)、[官方里程碑](https://www.zhipuai.cn/en/about)和组织日期查询。后者 2025-03 列 AutoGLM Rumination 但只到月，不能据此归为本窗；`repos/zai-org/AutoGLM/releases` 404，不当空发布。需准确初发日或当时的根入口。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Frontier Research 列表](https://seed.bytedance.com/en/blog_list/frontier-research)实际看到相邻 02-25 BFS-Prover、03-04 SuperGPQA、04-14 Multi-SWE-bench；[Seedream 2 技术报告 Blog](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)原页为 03-12。组织日期查询为 0，论文目录历史页与 SuperGPQA 替换仍未闭。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)当前页和 [PaddlePaddle/ERNIE releases](https://github.com/PaddlePaddle/ERNIE/releases)的首个 API 页：1 条，邻近日期无命中。[官方季度说明](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2025-results)只证 4.5/X1 在 03 月；不替历史 blog 的精确日。 |
| SRC-XIAOMI-MIMO | [首代原仓](https://github.com/XiaomiMiMo/MiMo)与[发行方 Q1 说明第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)共同定位首个公开推理模型于 04 月，目标窗不适用。 |
| SRC-MINIMAX | [中文技术博客](https://www.minimaxi.com/blog)原列 MiniMax-01 01-15 和后续 M2 10-27，[英文 MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)同为 01-15；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)跳现 Code Research；[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01) release API 首页为空，官方组织日期查询为 0。原有 Agent 旧档未恢复，不据年表断言所有事件全覆盖。 |

GitHub 组织切片：`api.github.com/search/repositories?q=org:<owner> created:2025-03-05..2025-03-07&per_page=100`，覆盖 UTC 窗及两侧日期；deepseek-ai、MoonshotAI、zai-org、ByteDance-Seed、XiaomiMiMo、MiniMax-AI 都返回 `total_count=0`、`incomplete_results=false`，到第一页停。此查询只限当前可见仓库创建，不能代替旧仓发布或删除仓。

### 官方历史目录追加

- [OpenAI Research 首页 03-18](https://web.archive.org/web/20250318001328id_/https://openai.com/research/)恢复了旧的 `/research/index/` 入口。[OpenAI Research Index 03-07 18:28Z](https://web.archive.org/web/20250307182825id_/https://openai.com/research/index/)默认首屏可见新端 GPT-4.5 System Card 02-27，随后到 02 月 Deep Research 等条目，页末仍有 Load more。该有序近端与官方 03-04、03-11 原页交叉核；余下更旧列表不为当日扩扫。
- [Anthropic Research 03-06 12:49Z](https://web.archive.org/web/20250306124939id_/https://www.anthropic.com/research)与[03-07 20:23Z](https://web.archive.org/web/20250307202329id_/https://www.anthropic.com/research)均返回原页 gzip。解开并读取页面的 Publications `posts` 与 `publishedOn`，两份快照的 2025 可见记录均止于 02-25，03-06 另有政策原页已排除；不把页面 `updatedAt` 当论文发布。
- [Google Research Pubs 03-05 19:56Z](https://web.archive.org/web/20250305195617id_/https://research.google/pubs/)落在北京时间 03-06 03:56，解压后有准确可追溯的首屏条目及页码控件；控件是 JS（首屏 1、2、3，`data-max-pages=685`），不遍历广目录。标题补看 Many-Shot Reasoners（同家族旧稿 [2502.00330](https://arxiv.org/abs/2502.00330)）、云可靠性/SRE、enterprise evaluation 等；窗后附近无同目录快照，仍未把目录能见日期当首次公开。
- [Meta 官方 Blog 03-10 01:25Z](https://web.archive.org/web/20250310012525id_/https://ai.meta.com/blog/)恢复到 Latest news：03-06 [DINOv2 病理应用](https://ai.meta.com/blog/mahmood-lab-human-pathology-dinov2/)按 AI for Science 暂缓排除，03-05 [Sofya 临床应用](https://ai.meta.com/blog/sofya-clinical-reasoning-with-llama/)按领域使用边界排除，不为无关内容追精准时刻；FAIR 历史 publications 恢复仍未闭。
- 历史探测方式：Wayback Availability `timestamp=20250306120000` 与少数目标入口的 `20250307120000`。DeepMind Research 找到 03-02 的上界前快照但 Blog 最近只到 11 月；Z.ai Research、Seed 论文、ERNIE 中文博客、MiniMax 英文博客分别最近返回 2026-06-28、2025-08-17、2025-06-30、2026-06-01，远于历史窗，不作当时内容。上述媒体、普通 PR 与非技术博客未扩扫。

### 继续准入的题摘增量（不计报告已审）

以下由已读完整题摘推进，待具名早稿信号、现行官方事件说明和独立校准，不是整榜批量入选。初始 9 项保留原判断。

| 推荐下一批 | 要核的具体设计选择 |
| --- | --- |
| #30 InfiniSST、#346 LION-FS | 无边界流式语音靠对话训练和 KV 维护；视频把能否即时回复与慢速关键帧生成分开。分别核延迟定义和模型预算，不能混成同一流式机制。 |
| #32 LINGOLY-TOO、#380 MASK | 同题不同字形检测记忆/推理偏差；以模型可观测信念而非正确性分离 honesty。核配对控制、标签和适用分母。 |
| #83 AHCPTQ、#315 K-quant 校准 | 对非对称激活提出硬件可执行量化分段、通道分组；校准语言负结果只在一个 70B 和两种评价语言，不把非显著当等效。 |
| #90 Monitoring Decoding、#115 DSVD | 中途焦点 token 监测与树分支、并行自验与动态回退有不同状态与延迟账；核是否真的跑到生成中、验到同答案条件及失败预算。 |
| #102 Multi-Round Theory、#144 Diffusion Spectral Bias、#317 Diffusion Local Bias | 分别测试有限窗计算等价性、谱学习顺序、保局部不保全局结构，必须核假设和有限架构，不能以数学研究规模或非 LLM 核心关键词先排。 |
| #275 Parallelized Planning–Acting、#354 MAS-GPT、#376 CHOP | 看中断执行和共享状态的真实更新边界、从协作结构编译到生成候选的预算、以及功能子任务词典能否避免执行不可达。只用授权抽象，不补自主操作实现。 |
| #348 Concept Vectors、#372 Distilled Reasoning | 跨展示格式 invariant 与读出仍可错、crosscoder 跨检查点特征与蒸馏后的行为；核因果干预对照及概念种类反例。 |
| #365 Conditioned Diffusion Tokenizer、#381 GEN3C | 前者把解码器变成给定 latent 的因果去噪过程，后者以渲染后的可更新 3D cache 约束相机控制。核重构与后续生成、状态持久与真正环境转移的区别。 |
| #374 OTTER、#79 AirExo-2、#378 Process-based Self-Rewarding | 分别核冻结视觉语言编码的可迁移读出、非机器人示教能否减少真实校准依赖、以及步骤评价/偏好是否优于仅终局且与预算匹配。 |

补充明确排除 #6、#91：已重读两项原榜完整摘要。#6 于范围相关但贡献是既有压缩/加速技术分类整理，摘要无改变决策的统一对照；#91 使用外部实体信息、对比融合以改善现有两套假新闻分类数据，不证明通用跨模态异常检测或评价机制。#60、#125、#361 已读题摘，是否有改变训练数据完整性/记忆信任边界的独立防御结论仍需定点审视；不整理复现步骤。

## 续跑：具名归属、排除和版本诊断

- DeepEP [#51 协作者原评论](https://github.com/deepseek-ai/DeepEP/issues/51#issuecomment-2703924383)在网页 JSON 中由精确 ID、`authorAssociation=COLLABORATOR` 和 `createdAt=2025-03-06T13:56:38Z` 锚定；末次编辑 `14:00:09Z` 也在本窗。[03-08 的定点去重](../../08/README.md#2-来源覆盖)确认下一窗只是提问者重述；不回填 4 月调优。已作为 `SRC-DEEPEP` 具名纠错深入审阅，覆盖结论不得由 release API 的空结果否定该事件。
- [HF 日期页 API](https://huggingface.co/api/daily_papers?date=2025-03-06)单次响应读取至第 21 条；与已解析 751 ID 相交为 #16/#20/#22/#64/#180/#378/#381 七个 New，另有 #711 HoT 是 Replacement；未相交的 13 个 ID 不是新增公告证据。反例：HF 标为当日但下述 #16 已在 2024 出版；#711 不得以推荐日或替换刷新首发。作为来源诊断的可复查命中，不把 HF 总数视原始日榜，也不扩扫人物或推荐页。
- **已加入本日候选并审阅**：#30 InfiniSST、#32 LingOly-TOO、#315 K-quant 校准、#380 MASK；#491 Alice v5、#598 NVILA v2、#734 SSM v2 是实质替换。第一个是有界语音 cache 契约；第二个用同题变换但需保人评难度反侧；第三个保未检出差异与非劣证据之别；第四个用三种命题口径。三件替换只保新控制、性能口径或定理构造，不重评旧版。见 [EVIDENCE](EVIDENCE.md#扩展证据与纠错)。
- **代表排除 #16** [Diverse Controllable Diffusion Policy](https://arxiv.org/abs/2503.02924v1)：读完完整题摘，官方链接的 [IEEE 论文 DOI](https://doi.org/10.1109/LRA.2024.3444668)与 arXiv Journal ref 同题同核心，卷期为 2024-10；当窗首次 arXiv 分发不等首次正文。另不凭模拟合规给道路风险结论。
- **代表排除 #22** [GNN-VAE Coordination](https://arxiv.org/abs/2503.02954v1)：完整题摘的对象是仓储机器人固定通过顺序，MILP 教师与后验提案覆盖该图调度；不是 foundation policy，也没有大模型 Agent 状态、权限或学习机制的对照。具体任务内的可行性不当跨环境或安全保证。
- **代表排除 #180/#355** [Abnormality Grounding](https://arxiv.org/abs/2503.03278v1)、[LAMO](https://arxiv.org/abs/2503.03687v1)：完整题摘分别是专域医学属性分解与 EHR 处方推荐适配。领域内 OOD 与跨医院验证有局部价值，但本窗未给可脱离医疗任务的基础模型设计增量；按已界定的 AI for Science/领域边界排除，不纳入专业建议。
- **代表排除 #648** [DarwinLM v3](https://arxiv.org/html/2502.07780v3)：v2/v3 精确 HTML 的 article，归一版本前缀后未见正文差异；不把旧版训练感知剪枝重新算新机制，不声称配套图像二进制完全一致，无进一步技术信号即停。
- **Seed 具名诊断 #665**：[官方论文页](https://seed.bytedance.com/en/public_papers/supergpqa-scaling-llm-evaluation-across-285-graduate-disciplines)标 02-27，[官方传播](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-graduate-disciplines)标 03-04，均非本窗。[v3](https://arxiv.org/html/2502.14739v3#A8)当窗替换：核 §2/4、App H 尾。相较 [v2 App H/I](https://arxiv.org/html/2502.14739v2#A8)，移除逐教材来源清单，保留扩展 benchmark 列表并从 I 顺移到 H；这改变可追溯附件，不能推 dataset rows 删除或不污染。终止于具名版本诊断、不重计 benchmark；若有数据内容差分或评测协议实变再重开。原 HTML 两版本长主体 curl 先于尾部超时，但两处指定附录用官方渲染页实际恢复。
- **MiniMax 原件补查**：[Director（03-03）](https://www.minimax.io/news/01-director)和 [Speech-02（04-02）](https://www.minimax.io/news/speech-02-series)分别为窗口两侧具名视频/语音发布；[S2V（01-10）](https://www.minimax.io/news/s2v-01-release)、[I2V Live（01-12）](https://www.minimax.io/news/i2v-01-live-release)也实际开原页。与已查的 01-15 MiniMax-01 一并判窗外。Agent Tech Blog 无同日期镜像，不能由音视频条目证明 Agent 零发布。
- **续补代表性排除**：#64 [QE4PE](https://arxiv.org/abs/2503.03044v1) 有 42 位专业译者参与两种翻译方向，研究的是译后人工编辑中的提示标记，不是模型解码、评审读出或通用验证合同。#178 [Dynamic SLO](https://arxiv.org/abs/2503.03274v1) 调节视频会议的流数、帧率和分辨率，没有模型服务的 token、batch、KV 或排队对照。两项均读完整原榜题摘，于设计边界停止。
- **Google 具名排重**：[Google Research 原目录论文页](https://research.google/pubs/from-few-to-many-self-improving-many-shot-reasoners-through-iterative-optimization-and-generation/)只标 ICLR 2025，题名、作者与方法对应 [arXiv 2502.00330](https://arxiv.org/abs/2502.00330)，其 v1 提交已在 02-01。03-05/06 首屏能看到不是该窗首公开，也未见具名当窗版本增量。
- **独立处置同步**：19 个入表家族均有 [INDEPENDENT](INDEPENDENT.md) 对应证据处置（Judgment 和 MASK 已订正）。此前的「拟入选」「待独立」保留当时的停点；当前剩余范围以下表为准。

## 剩余覆盖：逐源恢复条件

以下是前轮续跑起点，保留以复现实际检索。当前处置见[作者交付与独立终验范围](#作者交付与独立终验范围)。

六个机构入口尚缺历史目录切片；arXiv 日榜底本已恢复，剩余是表外具名原件；OpenReview 有具名正文阻断。外部只检查与窗口相交的原件或等价官方切片，不扩宽榜，不从若干产品公告推断研究目录零发布。

| 来源 | 还缺什么 | 下一项可执行核验与停止条件 |
| --- | --- | --- |
| Google AI | Research Pubs 只有早段；DeepMind 原目录未夹窗 | 对 research.google/pubs/ 和 deepmind.google/research/ 各取 03-06 窗后至 03-10 的最近原快照；只核首屏新出现且属主线的条目和原页发布日期。没有窗后原档或等价官方切片即保留首屏限制，不翻旧分页。 |
| Meta / FAIR | Blog 已有历史切片；FAIR publications 匿名被转登录 | 对 [Research](https://ai.meta.com/research/) 及其 FAIR 跳转目标查 03-05 至 03-10 公开原快照；只核首屏相关记录。仍需登录且无官方替代时隔离出版目录缺口，不重查已排除病理项目。 |
| Z.ai | Research/Release Notes 现页不能复原历史；AutoGLM Rumination 只证到月 | 查 [Research](https://www.zhipuai.cn/zh/research) 和 [News](https://www.zhipuai.cn/en/news) 近窗原档；具名 AutoGLM Rumination 只取首发官页或可证公开时点的官方仓。无原档且无精确日即隔离，不从转载推日。 |
| Seed | Blog 两侧具名原文已查；缺近窗论文目录 | 对 [public_papers](https://seed.bytedance.com/en/public_papers) 取 03-05 至 03-10 的原档或等价官方分页快照，只核首屏新增原页日期。无近窗原档即保留目录限制；不重开 SuperGPQA v3 的附录差异。 |
| Baidu ERNIE | 4.5/X1 发行方季度说明只有月；技术博客未夹窗 | 对 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/) 查近窗原档，并定点寻找 4.5/X1 首发官页的日期和相邻发布；只有财报月份或 GitHub 空结果时保留，不归入 03-06。 |
| MiniMax | 音视频已定日；缺 Agent Tech Blog 历史目录 | 对 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 查 03-05 至 03-10 的原快照及当时旧路径跳转；只核恢复目录中的主线文章首发。仍只有现行 Code Research 则保留 Agent 缺口，不扫已定日音视频。 |
| arXiv / HF 补检 | 已实取 CS、cs.CV 与 HF 日期交集；尚有具名原件、修订和有限分类交叉镜像缺口 | 按下表收具名项，先排更早同核心正文，再看本窗独立增量。其余 11 类缺单独镜像已披露，使用总榜分类交集，不重扫总榜或查 HF 的 13 个非交集条目。 |
| OpenReview | #67 A2Perf 的根帖公开日、早稿全文和本窗差异不可得 | 只取 [ETrYbzKjat](https://openreview.net/forum?id=ETrYbzKjat) 有版本时间的原档或作者/Farama 带公开日期的同核心全文，比能耗与泛化设计。若仍只有 2024 artifact 和受挑战根帖，保留受阻，不入表、不扩会议。 |
| 腾讯混元 | 用户暂停 | 不访问、不替代、不自行恢复，不计零命中。 |

**arXiv 表外停点**：以下是已定位但未作最终准入判断的稿件，不是新增候选或独立通过。只打开与下列问题对应的精确段落，不将原榜逐条排成任务。

| 具名组 | 下一次定点判据 |
| --- | --- |
| #15 TREX、#41 CONFST、#74 边缘剪枝、#83 AHCPTQ、#360 SoftMatcha | 核混合图/向量同题及成本、方向构造消融、运行时局部剪枝与重放置基线、量化算法和硬件并行度、匹配召回与索引开销。 |
| #90 Monitoring Decoding、#102 Multi-Round、#115 DSVD、#116 Model Collapse、#140 variance-aware、#157 FANS、#338 token privacy、#348 concept vectors、#362 knowledge learning、#366 安全对齐、#372 distilled reasoning、#378 process self-reward | 定点看中途验证预算、理论适用条件、回退与零回退、定义与实证区分、低数据对照、形式验收覆盖、邻接及隐私边界、方向干预、训练配比、对齐质量与效用反侧、跨检查点功能证据、步骤信号是否对照同预算终局基线。 |
| #79 AirExo-2、#144 spectral bias、#172 ShortDF、#317 local generation bias、#346 LION-FS、#365 video tokenizer、#374 OTTER、#381 GEN3C | 核示教设备和实机边界、谱顺序假设、短路径的实际时间对照、局部与全局反例、流式回复与关键帧预算、重构和生成分项、同底座视觉特征消融、相机控制与持久场景边界。#381 另核项目有无更早正文。 |
| #136 SpiritSight、#275 parallel planning/acting、#354 MAS-GPT、#376 CHOP | 只核实测读出、规划与执行状态一致性、协作预算和抽象任务接口的受控比较，不把演示当可靠调度或授权能力。 |
| #60 RLHF 安全、#125 AttackSeqBench、#361 memory security | 仅核训练数据完整性、威胁文本评价或记忆信任边界的独立防御证据；不整理攻击复现。须按安全影响域审阅才可入表。 |
| #466 StableToolBench、#670 Emergent Misalignment、#711 HoT | #466/#670 主作者已定位差分，仅余独立抽核 Table 4 行标签、Fig. 18 单条曲线口径；#711 权威版本史确认当窗 v2，原文 [v1](https://arxiv.org/html/2503.02003v1) 与 [v2](https://arxiv.org/html/2503.02003v2) 摘要和 §5.4 所引反侧已有一致读法（高亮可能使人更相信错误回答）。余项只比正文；同方向已在旧稿，不能以 HF 日期重新计入。 |

## 续跑查得的原件与关闭项

本节覆盖前表对应的旧停点。不重扫 CS 宽榜，不请求混元或 Catchup。

- **#711 HoT 已关闭。** 各取官方 [v1](https://arxiv.org/html/2503.02003v1)、[v2](https://arxiv.org/html/2503.02003v2) HTML（各 939,753 字节），提取 article 的标题、表格、段落及图注，规范空白后各 2,659 个文本单元。差分只见正文标题与 Appendix A 论文名中的 Supportive→Supporting，§5.4 反侧、表中数值和方法文本未变；不推断图像二进制。该窗是无实质变化的替换，不重计。
- **#67 A2Perf 的 OpenReview 日期已解。** CDX 对精确根帖在 2024–2025 只返回 [20251206033142 的论坛原页](https://web.archive.org/web/20251206033142id_/https://openreview.net/forum?id=ETrYbzKjat)。原 HTML 显示 Published 09 Jun 2025 / Last Modified 14 Jul 2025，嵌入根对象的 cdate/tcdate 为 1748346916855、pdate 为 1749505127142。可读的 [ICML CODEML 论文](https://openreview.net/pdf?id=ETrYbzKjat#page=1)属于后来事件；原 notes API 仍返回 challenge 403，不再请求此接口。[2024-09 仓库 README](https://raw.githubusercontent.com/Farama-Foundation/A2Perf/8faf2d46404ddd49cc5c88fcceed2be06ea4f39f/README.md)与 PyPI 共同证实已有实现，其隐藏 TODO DOI 指 [Gymnasium](https://arxiv.org/abs/2407.17032)，不是 A2Perf 同核心论文。作者项目页年份不证早期正文；接受 CS New #67 的正式 v1 技术证据，不重算 2024 artifact 或 6 月后版。
- **百度精确发布。** [Baidu, Inc. 自发 PR Newswire 原公告](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html) dateline 为 03-16，分发 04:36 ET，发行主体明确为 Baidu, Inc.；两模型明确窗外。原中文技术博客 03-05 至 03-10 CDX 返回 200 空数组，仍不能由 03-16 原件推出整目录无其他研究。
- **智谱具名日期。** [智谱官网里程碑](https://www.zhipuai.cn/en/about)按月识别 AutoGLM Rumination；[北京市科委、中关村管委会的活动记录](https://kw.beijing.gov.cn/xwdt/kcyx/xwdtyqqy/202504/t20250407_4056955.html)明确是 03-31 同主体同产品发布。仅用于排除此产品当窗归属，不从行政记录提取技术证据。官网 Research 与 News 的 03-05 至 03-10 CDX 均为 200 空数组。
- **Google 两个目录实际停止点。** Pubs 的 03-05 至 03-10 CDX 仅有早段 20250305195617。DeepMind 的 03-07 记录是 301，回放跟到 [03-11 20:25Z 原页](https://web.archive.org/web/20250311202507id_/https://deepmind.google/research/)；与 [03-02 15:59Z 原页](https://web.archive.org/web/20250302155940id_/https://deepmind.google/research/)比可见链接，两页各 83 个唯一 href/文字对。排除岗位，后页独有的两项是 [TIPS](https://deepmind.google/research/publications/121982/) 官页 03-10 和 [Cognitive Programs](https://deepmind.google/research/publications/130468/) 官页 02-06；当前重点展示不是滚动出版清单。完成该有界对照，不把它当 Pubs 窗后近端。
- **Meta 与 MiniMax 已读原端点。** [Meta 03-05 02:01Z Research](https://web.archive.org/web/20250305020129id_/https://ai.meta.com/research/) 实取 261,560 字节：内嵌研究卡含 Toolformer、Flow Matching、BLT、Memory Layers，属于主题展示而非日期索引；Meta Blog 03-10 仍是已核的当窗领域排除。两个 publication 路由 CDX 近窗均无记录，直连返回 unavailable 或登录。MiniMax Agent URL 现行 301 到 code.minimax.io，旧路由与原首页近窗 CDX 均无记录；不拿现行 Code Research 替历史 Agent 发布。
- **Seed 当前目录不是近窗资料。** 近窗 CDX 200 空数组。当前 [论文目录](https://seed.bytedance.com/en/public_papers) HTML 的 window._ROUTER_DATA 含 list/has_more/total，两个首屏载荷均为 19 条、全部远晚于目标窗；不得用首屏截断或旧论文仍可见证明近窗消极结果。
- **Seed 已取得足够的官方分页切片。** 默认 HTML、page=2、year=2025 三个网页参数返回相同文章 ID；从官网客户端配置确认真实公开 GET 为 /api/get_article_list_v2，Publication=1，年份参数为 publish_year，locale 用 x-tt-locale HTTP header。实际取 en、article_type=1、publish_year=2025、order_desc=false、count=20：第一页返回 19 条可见文章、total=94、next_page_token=20，下一页实际读得 15 条、next_page_token=40；两页按 PublishDate 检查相邻日期，第二页从 03-01 开始，03-04 [LLaVA-Critic](https://seed.bytedance.com/en/public_papers/llava-critic-learning-to-evaluate-multimodal-models) 下一条直接是 03-10 [Seedream 2.0](https://seed.bytedance.com/en/public_papers/seedream-2-0-a-native-chinese-english-bilingual-image-generation-foundation-model)，两原页日期一致，此处按北京时间窗口判断。越过目标窗即停，不取 token=40；目录字段不作 arXiv 首公开。当前可见官方技术目录加历史官博片段支持有界覆盖，不证明已删除条目不存在。
- **#381 GEN3C 的具名早稿线索已核。** [NVIDIA 当窗原项目回放](https://web.archive.org/web/20250306035711id_/https://research.nvidia.com/labs/toronto-ai/GEN3C/)实取 60,231 字节，03:57:11Z 已有同题名与时空 3D cache 内容。官方 repo 的 created_at 是 03-03 19:52:57Z，但按公开 API 查到窗前 03-05 16:00Z 的提交切片返回空，创建元数据不是公开正文。保同窗 New #381 和官方项目为同家族，后到 CVPR 与 artifact 不重计。
- **#125 AttackSeqBench 关闭但须独立核。** [v1 §§3–5](https://arxiv.org/html/2503.03170v1) 的三套文本任务是面向威胁报告上下文与顺序理解的专域 benchmark；作者给快慢模型和自纠正表现，但对本项目的训练数据可信、运行时权限、阻断/恢复工具或一般评价构念，没有新增受控替代机制。它对安全专域可能有用；不据此证明不存在风险，不整理攻击流程。相同来源上的 #60、#361 是跨训练或跨会话信任反证，按受影响部分深入入表，不以 cs.CR 标签合并排除。

## 作者交付与独立终验范围

- **作者发现与证据边界**：原 751 条官方 CS 底本（381 New/56 Cross/314 Replacement）加 175 条 cs.CV，独立多出的只有旧日 PD-VLA Cross；仅在约定的 12 类主线主题及具名替换内筛选。前轮具体未判定清单已逐项处置：新加 32 个 New 精确 v1；#125 不收，#711 无实质变化，#466/#670 已定位差分。点名的 #67 已用 OpenReview 根帖与 2024 artifact 补足日期和身份，#378/#381 与 HF 的同家族身份已核。不需要重开日榜宽列表。
- **新增全项独立核验**：#15 [2503.02922](https://arxiv.org/abs/2503.02922v1)、#41 [2503.02989](https://arxiv.org/abs/2503.02989v1)、#60 [2503.03039](https://arxiv.org/abs/2503.03039v1)、#67 [2503.03056](https://arxiv.org/abs/2503.03056v1)、#74 [2503.03070](https://arxiv.org/abs/2503.03070v1)、#79 [2503.03081](https://arxiv.org/abs/2503.03081v1)、#83 [2503.03088](https://arxiv.org/abs/2503.03088v1)、#90 [2503.03106](https://arxiv.org/abs/2503.03106v1)、#102 [2503.03128](https://arxiv.org/abs/2503.03128v1)、#115 [2503.03149](https://arxiv.org/abs/2503.03149v1)、#116 [2503.03150](https://arxiv.org/abs/2503.03150v1)、#136 [2503.03196](https://arxiv.org/abs/2503.03196v1)、#140 [2503.03202](https://arxiv.org/abs/2503.03202v1)、#144 [2503.03206](https://arxiv.org/abs/2503.03206v1)、#157 [2503.03238](https://arxiv.org/abs/2503.03238v1)、#172 [2503.03265](https://arxiv.org/abs/2503.03265v1)、#275 [2503.03505](https://arxiv.org/abs/2503.03505v1)、#317 [2503.03595](https://arxiv.org/abs/2503.03595v1)、#338 [2503.03652](https://arxiv.org/abs/2503.03652v1)、#346 [2503.03663](https://arxiv.org/abs/2503.03663v1)、#348 [2503.03666](https://arxiv.org/abs/2503.03666v1)、#354 [2503.03686](https://arxiv.org/abs/2503.03686v1)、#360 [2503.03703](https://arxiv.org/abs/2503.03703v1)、#361 [2503.03704](https://arxiv.org/abs/2503.03704v1)、#362 [2503.03705](https://arxiv.org/abs/2503.03705v1)、#365 [2503.03708](https://arxiv.org/abs/2503.03708v1)、#366 [2503.03710](https://arxiv.org/abs/2503.03710v1)、#372 [2503.03730](https://arxiv.org/abs/2503.03730v1)、#374 [2503.03734](https://arxiv.org/abs/2503.03734v1)、#376 [2503.03743](https://arxiv.org/abs/2503.03743v1)、#378 [2503.03746](https://arxiv.org/abs/2503.03746v1)、#381 [2503.03751](https://arxiv.org/abs/2503.03751v1)。其中 27 项按标准、5 项只对受影响段深入：#60 平台完整性、#317 局部/全局反证、#338 有限隐私、#361 记忆信任、#366 安全/效用。检查 §4 对照、反侧、日期身份和 Books 差额；原 19 项与两个 POST 复用，不把本表当复核签字。
- **具名排除须核**：#16 2024 同核心 DOI，#125 安全专域评价，#466 Table 4 行标签，#646 当窗 v3 撤回，#665 教材附录不等数据集改写，#670 Fig. 18 单条且 loss 未确认，#711 标题-only 替换；#631、#648、#653 可与前述修订样本一起核版本排除。普通排除按来源/主题/理由抽检，可复用已核的 #1/#6/#19/#91/#356/#357，补样优先 #22/#64/#178 与 Meta 病理项、Google AI Mode，不按 751 全量。
- **来源与外部保留独立核验**：先核 CS、cs.CV 公告批边界、HF 交集、Seed 官方分页与 A2Perf 精确根帖，再对 Google Pubs、Meta FAIR、Z.ai Research、百度中文博客、MiniMax Agent 五项检查实际失败与是否可合约停点。缺的是近窗日期切片，不相关的现行目录不替代。仅得到官方近窗目录、对应可信存档或能限定同范围的官方原始发布日期清单才重开；缺口不支持正面结论、Books 或“该源没有发布”。混元按用户范围暂停；不跑 Catchup。
