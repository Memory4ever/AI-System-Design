# 2025-07-23 Daily：非作者首批准入校准

复核者：Epicurus（非作者）。唯一窗口：2025-07-22 BJT，UTC `[2025-07-21 16:00, 2025-07-22 16:00)`。只核 [CALIBRATION](CALIBRATION.md) 首批及其代表排除，不签标准证据、Books、来源全覆盖或 DAY。没有使用 Catchup、访问腾讯混元、下载复现包或检查相邻日报。

## 原榜边界

独立从 `/tmp/ai-sd-20250723-cs.html` 解析 [官方 CS 公告存档](https://web.archive.org/web/20250722120321id_/https://arxiv.org/list/cs/new) 的结构和具名条目：4,355,708 bytes，SHA-256 `aa7e20315861d388cb7750e89d8a330c0a9717f8150df2bda39264c068ee26f0`，页头 `Tuesday, 22 July 2025`，813 New / 132 Cross / 516 Replacement，1,461 个唯一 ID，末条 `2507.13626`。逐条读下表 10 个具名 New 的完整题摘，不把计数当逐项读证。公告说明 arXiv 当日首列；抓取时间、投稿日与其他平台首次公开分别记录。

## 首批裁定

| 原件 | 准入与下一阶段的必要边界 |
| --- | --- |
| New #230 · [Mangosteen 2507.14664v1](https://arxiv.org/abs/2507.14664v1) | **通过，2+1+2=5，Ch27。** 本地化语种/内容质检如何替换通用过滤有分段去除的实际观测，可改变过滤设计，不只是新语料规模。202M→25M 是网页文档数；标准审阅应隔离阶段数据、采样/token 预算、评审口径，且不得把小 GPT-2 消融直接当 8B 继续预训归因。 |
| New #359 · [AgentFly 2507.14897v1](https://arxiv.org/html/2507.14897v1) | **通过，2+1+2=5。** 掩码只让 LM 生成 token 进入 advantage/loss，不删除环境观察作为上下文，也不表示已核对序列级信用分配；异步工具和 reward 调用、环境池是另一条执行路径。Ch32 学习信号与 Ch36 调度分责；异步是否净受益须有同工具、并发、轨迹及超时/失败口径，不凭奖励曲线签吞吐。未查操作性例子。 |
| New #644 · [OCRM 2507.15507v1](https://arxiv.org/abs/2507.15507v1) | **贡献通过，2+2+2=6，Ch31；07-22 只证 arXiv 首列，较早全文仍待证。** 重新加权的是 reward model 拟合分布，不只是 actor 的旧策略修正。核 overlap/权重方差、偏好对的重用前提、独立偏好参照，不把“该设定无需新增标签”扩大为普适。[RIKEN 07-16](https://aip.riken.jp/news/colm2025/?lang=en) 只有同题接收消息；[具名 COLM 全文](https://openreview.net/pdf?id=0zxugBcgF5) 是同核心，但现有 PDF 不给首次公开日期，forum 当前验证入口未读取发布史。不把接收消息当早稿；只以可定日的同核心公开 forum 或论文存档重开，不改窗、不阻塞本批其他项。 |
| New #684 · [Being-H0 2507.15597v1](https://arxiv.org/html/2507.15597v1) | **通过，2+2+2=6，Ch26。** 部件动作编码、物理空间对齐、目标机械手的后训是可分的监督环节；原件有真实机械手任务及数据量切片，不能以毫米重建替代同本体实机胜率，也不能说去掉目标监督。标准审阅比较同机器人、同任务、同示教预算的正反侧。 |
| New #780 · [Small LLMs / ToM 2507.15788v1](https://arxiv.org/html/2507.15788v1) | **通过，2+1+2=5，Ch66。** 不只换榜：OpenToM 整基准、FANToM 新输出形式、HiToM 未见推理阶数分开留出，可改变用训练内指标选 checkpoint 的判断。后续核同配置基线、进程与任务难度/评审，区分无转移与退化，不外推人类心智或全部模型。 |
| New #637 · [GR-3 2507.15493v1](https://arxiv.org/html/2507.15493v1) / [Seed 07-22 发布](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation) | **贡献通过，2+2+2=6，Ch26，报告/项目/发布一个家族；早公开线索见下。** 先结合图文与机器人轨迹，后加入 VR 人类轨迹；后者缺机器人关节/夹爪状态和部分视角，不装成同种完整监督。后续核同任务、硬件和预算的适配/对照；不能把 ByteMini 本体与整个训练配方合并归因。和 Being-H0 的大规模人手预训练及部件动作读口不同，不互相去重。 |
| [Qwen3-Coder 官方发布](https://qwenlm.github.io/blog/qwen3-coder/) / [固定 480B-A35B-Instruct 树](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/tree/7dd863cfab5d9e28c4390dc7d8e47cdc7f9fc011) | **窄通过，2+1+2=5，仅此模型发布事件。** 官方 Blog 具名 07-22；[制品提交史](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commits/main) 的 `7dd863cf…` 为 `07-22 15:54:28Z`（23:54:28 BJT），实核其 API 树已有 241 个权重分片、索引、配置及 tokenizer；提交证明当时的版本树，不充作对公众首次可下载的时刻。`de5f0dd4…` 为 `17:23:04Z`（07-23 01:23:04 BJT），这份树才比前树多 parser 文件；随后的 tokenizer 更新也已跨日。不要拿后续 parser 或配置冒充本窗实物。只核公开执行反馈、训练环境并发与测试时预算之别，以及接口身份；原生 256K 与外推 1M 分开，不采未披露训练因果、全服务可用性或操作性安全细节。 |

## 代表排除及边界改判

- **#678 LEAR，升级为边界候选，2+1+2=5。** [2507.15586v1 §4.3–4.4、§4.6/Tab. 6](https://arxiv.org/html/2507.15586v1) 不仅是综合 QA 增分：固定模型的三种 answer-reward 观察对象可拆，7B 抽取证据比保留 rationale 的答题奖励可退，FilCo 虽平均输出短于 CoT 却可能更慢。支持把证据保留和长度/批时延分责；Tab. 6 是答题 EM、不是证据 recall，也不是 length reward 消融。标准阶段只核固定下游、长度方差和额外提取调用，不从 CR 签线上净省。
- **#1 SpeedLLM，技术信号成立，本窗归属暂不入选。** [2507.14139v1 §2–3、Fig. 2](https://arxiv.org/html/2507.14139v1) 与 [HPDC 作者海报](https://hpdc.sci.utah.edu/2025/assets/slides/posters/wang.pdf) 有相同 U280 流水/循环复用/融合及分开的局部对照：4.8× 为对未优化同类加速器的主机测延迟，不是 GPU 倍率，另有 no-fuse 的能耗比较。不能以「没有可分解基线」否决。早版是具名信号：[ACM DOI 的 Crossref 原件](https://api.crossref.org/works/10.1145/3731545.3735115) 分别记 `published-print=2025-07-20`、`published-online=2025-09-09`；会议海报只标会期，arXiv [v1 元数据](https://arxiv.org/abs/2507.14139v1) 的 05-07 是提交，不是已公开。未经可定日原件不把印刷/会期直接当海报的首次可见，也不把同核心重收成确定窗内增量；最小恢复条件是带本题公开日期的作者/会议正文或可区分版本增量。ACM 正文入口访问受限，未绕过。
- **#57 [2507.14249v1](https://arxiv.org/abs/2507.14249v1)，#404 [2507.14995v1](https://arxiv.org/abs/2507.14995v1)：排除。** 完整题摘分别把注意力和 RL 用于通信约束航空拼车，把 LLM 专家及多智能体模仿用于 P2P 电力交易；观测与指标支持各自领域决策，未给可单独核的 LLM 系统执行/训练增量。尤其 #404 确有 LLM 专家和差分注意力 critic，排除不是因为“没有 Agent/RL”，而是其比较没有独立支持通用系统主张。不查应用实施。

首批解除上述可核候选的准入暂停，OCRM 保留早稿日界限制，SpeedLLM 单独保留归属待证。仅供作者继续各自必要标准审阅；不估算整日分母，不改作者文件。

## GR-3 · 日期定点补校准

- [Seed 英文论文目录 API 定点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=GR-3&page_token=0&count=20&order_desc=true&publish_year=2025)（`x-tt-locale: US`）本次返回唯一同题 `GR-3 Technical Report`，`ArticleMeta.ID=297`。`PublishDate=1753027200000` 为 `2025-07-20 16:00:00 UTC`，即 `2025-07-21 00:00:00 BJT`；取作目录日期字段，不认定 00:00 上线。记录的 `UpdateTime` 在 2026-04-02，既非首建时间也非早期可见存证。当前卡唯一非空外链是 `https://arxiv.org/pdf/2507.15493`，无版本号；不打开 PDF，不把今日目标反推为 07-21 已有 v1 正文。
- [Seed Blog](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation) 标 07-22，链接同家族的无版本 arXiv 摘要；本地同一官方 Blog 条目的 `PublishDate=1753113600000` 是 `07-21 16:00:00 UTC` / `07-22 00:00:00 BJT`，同属日期标签。[arXiv v1 元数据](https://arxiv.org/abs/2507.15493v1) 的 `07-21 10:54:13 UTC`（`07-21 18:54:13 BJT`）是提交，窗内官方 New #637 才是 arXiv 首列依据。
- 处置：保留 **07-21 BJT 的具名潜在早公开线索**与 **07-22 BJT 的 Blog 日期和 arXiv 首列**，不拆家族、不移动日期、不签最早正文公开。只以可定日的 07-21 BJT 同核心正文、已公开项目页或可核档案重开；目录现在可读、午夜标签和版本不固定的外链均不足。此次仅核日期和链接角色，不开始标准证据审阅。
