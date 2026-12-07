# 2025-07-25 Daily 首批准入校准

窗口：2025-07-24 00:00 至 2025-07-25 00:00（北京时间，右端不含）。2026-11-23 本次执行。仅首批采证、分层、提名；作者判断待非作者准入复核，尚未评分、逐项标准审阅或日级验收。Books 仍纳入后续判断，本阶段不改书稿、索引、Learning State 或其他日报。

## 原公告与分层

- 实取[当期 arXiv CS 原公告回放](https://web.archive.org/web/20250724111437id_/https://arxiv.org/list/cs/new)，HTTP 200，`Memento-Datetime: Thu, 24 Jul 2025 11:14:37 GMT`。原页为 Thursday, 24 July 2025；按 2025 年[当期公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，对应周三 20:00 EDT 公告档，即周四北京时间 08:00。本依据证明公告档归属，不把档案捕获时刻、提交日或计算出的时刻说成单篇实测公开时刻。原响应体 SHA-256 `adf1f0524574039ead986ec8ccd75629ccd9f707bf1bde4b564d1e2df9d1956f`。
- [同一 URL 的前档控制](https://web.archive.org/web/20250724000243id_/https://arxiv.org/list/cs/new)返回 Wednesday, 23 July 2025；六个 arXiv 首批提名在该回放均未出现。它只作公告换档定点控制，不扫旁日。Advanced Search 的单次按提交日期查询 `abstract=language model`、CS 含交叉、07-23 至 07-24 返回 HTTP 400；已有当期公告直接支持，不把此查询当作有效覆盖、公告或零命中。不用 Catchup。
- 本档共 **739 行：New #1–416、Cross #417–471、Replacement #472–739**。这是横跨全部 CS 的公告行数，不是 739 个项目命中。第一批按来源清单十二分类，结合题名中的模型训练、生成、服务、系统、具身、评估及 Agent/RAG 同义词作路由，得到 104 New、9 Cross、74 Replacement 的题名线索；跨栏按 arXiv ID/版本判定，不以词匹配直接准入。实际打开完整历史题摘 28 条：New #39/#48/#77/#115/#121/#131/#162/#193/#217/#223/#244/#264/#279/#317/#325/#363/#392/#393/#413，Cross #421/#460，Replacement #483/#512/#577/#643/#667/#675/#694。未读全栏，尤其不能以两项 Cross 样本关闭其余交叉来源。
- **训练／模型与表示**：SiLQ、MoE 等效算力入首批；QAT 对照看定点 #279 的 INT4／MXFP4 差额，预训练调度 #363、表示对齐 #244 留后批；#115 按正式撤回关闭。
- **推理／并行／资源**：BrownoutServe、CompactFusion 入首批；#121 BucketServe、#193 DistrAttention、#223 R-Stitch 留后批，不把同主题当同核。Replacement #643 NCCL 与 #667 DistFlow 先保精确版本待定点确认。
- **多模态／动作／评估**：VLA Calibration 入首批；#217 的双层触觉反馈、#325 的语言/动作联合训练、#39 的顺序视频评价留后批。#460 的通用核方法不等 GPU kernel；#421 的生产栈质量与体验错位是抽样反侧，不从摘要签单组件归因。
- **Agent／评估／对齐及接口**：先核 #392 的工具协议反侧、Qwen-MT 的请求结构、Anthropic 的非操作性审计评价。#77、#413 有其他渠道日期信号先隔离；#512 是有泄漏测量口径的 Replacement，不因论文类型直接排除。没有把未逐项看过的同主题行记为排除。

## 拟收八项

| 原件与事件 | 具体准入差额、拟议 owner 与首要反证 |
| --- | --- |
| New #48 [SiLQ v1](https://arxiv.org/abs/2507.16933v1) | 当推理制品必须沿用目标量化算子时，在训练中先匹配部署量化配置，再允许端到端调整，不必靠上线时新增算子。`INFER-TENSORRT-LLM`（量化制品边界，非宣称 TensorRT 复现）。后核权重/激活/缓存分项、PTQ 可比配置及新增训练 token 与总训练成本的分母，不接受跨硬件延迟宣传。[正式 IJCNLP-AACL 原件](https://aclanthology.org/2025.findings-ijcnlp.23/)是 2025 年 12 月，不替 7 月 v1。 |
| New #131 [BrownoutServe v1](https://arxiv.org/html/2507.17133v1#S4) | 过载不只排队或拒绝：在明确允许质量降级的 MoE 路径，临时以训练好的组专家代替部分原专家计算；零降级仍是基线。`INFER-SCHEDULING`。已点核 v1 §IV-B/C/E 的组专家与两种控制时间尺度；后核同请求 SLO 分母、吞吐与原质量的对应，以及权重切换成本，不写 SLO 保证。 |
| New #264 [Confidence Calibration in VLA Models v1](https://arxiv.org/abs/2507.17383v1) | 把策略成功率与其置信度校准分开，并按动作维与执行进度检查哪里失配；不是用全程单数挑接管时机。`MULTIMODAL-EMBODIED-VLA`。后核置信标签、episode 切分、动作维如何还原整条轨迹，以及改写集合和早期/末期失败反侧；不授现场安全。后续 v2/v3 不倒填。 |
| New #317 [CompactFusion v1](https://arxiv.org/html/2507.17511v1#S3) | 多卡扩散每步不必须送完整激活，发送相邻去噪步压缩残差，并把局部压缩误差留给下一步纠偏。`MULTIMODAL-GENERATIVE-PARADIGMS`（生成期间跨卡条件更新，不是 KV 或训练梯度）。已点核 v1 §§3.1–3.2；后核基态/热身、低带宽对照以及相同质量下的整段延迟与压缩成本。[NeurIPS 2025 正式稿](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c1397359f98b2f6b4e6b980dc7e935f8-Abstract-Conference.html)不替 v1。 |
| New #392 [Thinking Isn't an Illusion v1](https://arxiv.org/abs/2507.17699v1) | 用同牌谜题复查有/无外部计算与暂存协议，把无工具输出下的失败与加入工具后的结果分开。`PLATFORM-EVALUATION-SYSTEM`。不同论文而非 Apple 原版本；后核成对模型、题环境/输出要求、工具是否承担关键计算、工具调用与长度预算配平，不能推翻未改协议的旧观察，更不能授普遍推理结论。 |
| New #393 [Towards Greater Leverage v1](https://arxiv.org/abs/2507.17702v1) | 用匹配质量的稠密等效计算把专家激活比例、训练预算与粒度作为不同变量，主张粒度不是越细越好。`MODEL-MOE`。后核等效目标、扫描尺度及同训练数据的对照，不把算法训练算量折成硬件吞吐或服务成本。当前 v2/v3 有后续提交，固定原榜 v1。 |
| SRC-QWEN [Qwen-MT](https://qwenlm.github.io/blog/qwen-mt/#how-to-use) 发布 | Qwen Team 原帖 `datePublished=2025-07-24T22:00:00+08:00`。`qwen-mt-turbo` 把源/目标语言、调用者提供的双语术语对和领域上下文放进 `translation_options`，可与源文本分别管理。`PLATFORM-GATEWAY`。只续核版定字段、覆盖/冲突的语义；示例不证明严格词表约束、持久翻译记忆或内部训练/量化机制。 |
| SRC-ANTHROPIC [Building and evaluating alignment auditing agents](https://alignment.anthropic.com/2025/automated-auditing/) | 作者原件可见日期 2025-07-24，未见时区/时刻，不补造。限定采用审计工具的防御评价：有供核对的已知问题测试与在前沿模型上辅助审核是不同证据；后者没有全面覆盖资格。`PLATFORM-EVALUATION-SYSTEM`。续核只看已知参考、任务分母以及独立人审；不看或传播测试构造、诱发方法、样例、代理运行细节或 transcripts。 |

## 代表排除、隔离与止点

- **正式排除：** New #115 [2507.17107v1](https://arxiv.org/abs/2507.17107v1)精确页标撤回，[v2 撤回记录](https://arxiv.org/abs/2507.17107v2)明确指出和旧 [2505.11711](https://arxiv.org/abs/2505.11711)的方法及结果显著重叠。不评分、不用作 Books 或实证；不把旧稿补成本日。New #162 FinGAIA 的完整摘要提供金融 tasks/错误分类，但没有支持跨域、可对照归因的 Agent 执行新约束；本批不纳，不因 benchmark 名称一律拒。Cross #460 [2507.17544](https://arxiv.org/abs/2507.17544v1)的差分隐私结论是随机投影下的核 ERM，未关联大模型训练机制；不用 kernel 同名纳入。Replacement #483 [2312.15234](https://arxiv.org/abs/2312.15234)是既有 serving 综述，当前所读题摘未给新的执行或评价差额，并不代表已核遍版本。
- **渠道先后隔离：** New #77 [2507.17015v1](https://arxiv.org/abs/2507.17015v1)已读完整题摘，任务外证改善有失败侧，贡献可核；然而 [ACL 正式条目](https://aclanthology.org/2025.acl-long.779/)仅到月份，[公开 OpenReview 原件](https://openreview.net/pdf/f3702e98c2bdb1ab8c6fb6cf318b255b6b82d5aa.pdf)有 ICLR 2025 投稿底稿身份，仍需该同核版本实际公开时间，不能拿后来会期排除早稿。New #413 [RaR v1](https://arxiv.org/abs/2507.17746v1)进入公告，但 [Scale 作者条目](https://labs.scale.com/papers/rubrics_as_rewards)显示 07-23，只指回同一 arXiv，未证该日存在独立正文；下一步核作者发布日期口径和独立正文/回放。本批不把它先定 07-24，也不把后期数字倒填 v1。
- **Replacement 的近邻证据：** #643 [NCCL v2](https://arxiv.org/abs/2507.04786v2)和 #667 [DistFlow v2](https://arxiv.org/abs/2507.13833v2)的官方历史都指向本档替换，留待核 trace 仿真/协议和吞吐条件是否实质改变；不先重复收旧家族，不改旧日。#512 需定点核新增开发者重叠披露是否确系本次修订而非旧 v1。#577、#675、#694 只完成这一轮题摘初筛，未签版本排除。
- **具名机构采证：** Google Research [07-24 博文](https://research.google/blog/synthetic-and-federated-privacy-preserving-domain-adaptation-with-llms-for-mobile-applications/)指向已存在的 [2505.18488v1](https://arxiv.org/abs/2505.18488v1)。只不重复收合成纠错数据旧核；若重开先标明新披露的生产差额与分母。Alibaba [07-24 公司摘要](https://alihome.alibaba-inc.com/en-US/document-1886524500057522176)的 Qwen3-Coder 已有 [Qwen 07-22 21:00 +08:00 原帖](https://qwenlm.github.io/blog/qwen3-coder/)；公告合集不把同一接口/模型首发移到本窗，也不替 Qwen-MT。OpenAI 只定位到[同日产品连接器发布说明](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)，不足为机制、不关闭 Research；已取 OpenAI Research Index、Anthropic Research Index、DeepMind Publications 第 2 页和 Kimi Platform Blog 当前原页面，仅作入口可达记录，未签历史切片覆盖。
- 其余每日来源仍待目标窗检查；腾讯混元为用户指定停查，不访问任何渠道，也不用搜索替代。OpenReview 只由 #77 的旧版信号触发定点；未扫会场或其他按需源。留待非作者先核八项及代表排除，再开展受理项必要证据和其余覆盖，不写报告完成状态。
