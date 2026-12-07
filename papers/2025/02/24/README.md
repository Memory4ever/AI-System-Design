# Daily Research — 2025-02-24

**规范：** V3
**窗口：** 2025-02-23 ～ 2025-02-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:13:13+08:00

## 1. 结论

本窗核定 2 个去重家族，均读到当窗原件并完成证据审阅。Moonlight 说明矩阵正交化只决定更新方向；训练配方还需要按矩阵形状校准数据更新的幅度，并把权重衰减分开。这个窄增量已进入 Ch28。作者同验证损失下约 52% 训练 FLOPs 是有限 dense 扫描上的拟合值，不是端到端提速，也不认证 Moonlight 的 5.7T MoE 具有同样比值。

CODESYNC 当日公开的是数据处理代码，先把 API 的旧、新版本变成同一任务的配对输入；这不等于当日已有经验证的评测规模或模型对照。Ch66 已覆盖版本化评价和真实运行验证的边界，不重写。两项的后续 arXiv 版本都不能作为本窗公开时间或重复候选。常规 arXiv 本窗无批次；机构历史档及授权限制见 §5。

## 2. 来源覆盖

日期字段、分页、公共事件查询和代表性关闭理由见[发现记录](../_sources/daily-20250224/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml)，相邻 `pubDate` 02-21 06:30 与 02-25 10:00 GMT，夹住北京 02-23。 | 已检查 | 该 feed 无窗内条目，不外推全部渠道。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 的模型、Agent、可靠性切片；02-14／24 邻接，[Claude 3.7 原公告](https://www.anthropic.com/news/claude-3-7-sonnet) 是 02-24。 | 已检查 | 该切片无窗内新发布。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 的 02-20／26 边界，[DeepMind Blog p8](https://deepmind.google/blog/page/8/) 和 [Google Research 02 月档](https://research.google/blog/2025/02/) 定点检查模型训练、推理和多模态。 | 已检查 | 非暂停、可隔离切片未见当窗新发布；单项授权边界见 §5。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 与 [AI at Meta p6](https://ai.meta.com/blog/?page=6) 至 p7；p6 的 02-19／28 可见日标夹窗。 | 已检查 | 此模型、训练和多模态切片未见当窗技术公告。 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml) 相邻 01-28 Qwen2.5-Max／02-25 QwQ-Max-Preview；另定点核精选论文及 Qwen2.5-VL 继承仓库。 | 已检查 | feed 无窗内条目；精选论文和仓库切片不当作全档。 |
| SRC-DEEPSEEK | [官方 News](https://www.deepseek.com/en/news/) 与 [Open-Source Week](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)；FlashMLA 官方 Day 1 与外部 #1 均在北京 02-24。 | 已检查 | 未见窗内技术公开；不按作者本地时间倒填。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 可见 02-17／19；[Moonlight 首树](https://github.com/MoonshotAI/Moonlight/commit/067d1694649bc667f5a882001b1eed51be9c65ee)、[外部 fork](https://github.com/A-mess/Moonlight/commits/master/?until=2025-02-24) 与公开事件／issue 定点核报告公开日。 | 已检查 | 入选 1 家族；不据当前工件确认当时生产实现或权重版本。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及关联或不可隔离材料；未访问、检索或找镜像。 | 受阻 | 授权保留项，见 §5。 |
| SRC-ZAI | [中文 Research](https://www.zhipuai.cn/zh/research) 与 `page=2/6` 最早至 2025-12-07；英文、旧路由、CDX、发布说明及 GLM-4 近窗历史未恢复当窗研究档。 | 受阻 | 缺 02-23 官方历史目录，见 §5。 |
| SRC-BYTEDANCE-SEED | 官方论文 API `article_type=1` p60/p80 的北京日期边界为 02-25／17；技术 Blog `article_type=2` p20 相邻 02-25／12。 | 已检查 | 目录切片无当日条目，不外推各作者的全部渠道。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 与 [Research](https://ernie.baidu.com/zh/research/) 目录早端 2025-06-30；档案定位、develop 近窗记录及一季报均未补齐。 | 受阻 | 缺 02-23 技术博客历史档，见 §5。 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 与[早期 MiMo 仓库](https://github.com/XiaomiMiMo/MiMo) 的 2025 年 04 月起步证据。 | 不适用 | 本窗该来源尚无研究发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent](https://agent.minimax.io/docs/techblog) 入口与 MiniMax-01／Image-01／01-Director 的 01-15／02-28／03-03 公告；两张 MiniMax-01 卡片更新是 02-24。 | 已检查 | 可恢复切片无本日研究首发，现行首页不是全量历史档。 |
| SRC-ARXIV | [历史公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 及[前一清单](https://web.archive.org/web/20250222000517id_/https://arxiv.org/list/cs/new)、[下一清单](https://web.archive.org/web/20250225000238id_/https://arxiv.org/list/cs/new)；12 个分类共用公告流程，本窗是 EST 周六 11:00 至周日 11:00。 | 已检查 | 无常规批次，不用相邻公告或提交日期凑当日，也不排除非定期异常或其他渠道。 |
| SRC-OPENREVIEW | 未发现本窗相关公开批次或候选取证触发；指定暂停身份未查。 | 未触发 | 暂停单项不计入覆盖结论，见 §5。 |
| 表外：[CODESYNC 作者项目](https://github.com/Lucky-Wang-Chenlong/CodeSync) | 由同名论文的日期线索追回 `02-23` 当窗代码树与旧名 `Lucky-voyage/Code-Sync` 的公开事件。 | 已检查 | 入选 1 个工件家族；后续论文、数据和模型结论不倒填。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Muon is Scalable for LLM Training](https://github.com/MoonshotAI/Moonlight/blob/067d1694649bc667f5a882001b1eed51be9c65ee/Moonlight.pdf) | 2025-02-23 | 在矩阵正交化方向之外，给出跨矩阵形状与 AdamW 参数组校准更新量纲的可检验配方，并分开权重衰减；2 + 1 + 2 = 5。 | 深入完成 | 整合：`TRAIN-PRETRAINING`，[Ch28 矩阵方向后的形状尺度段](../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮)。 |
| [CODESYNC: Synchronizing Large Language Models with Dynamic Code Evolution at Scale（DataProcessor 工件）](https://github.com/Lucky-Wang-Chenlong/CodeSync/tree/62373ca6a707aac48ab40c7c72a0a85e21f312d7/DataProcessor) | 2025-02-23 | 用版本间 API 签名变化选择评测人口，取同一调用场景构造新旧候选，补单版本代码任务看不到的时效差异；2 + 1 + 2 = 5。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 规格演化与库版本作为被测知识坐标](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#规格演化要求同时保护存量行为和新义务)。 |

## 4. 证据与知识整合

### [Muon is Scalable for LLM Training](https://github.com/MoonshotAI/Moonlight/blob/067d1694649bc667f5a882001b1eed51be9c65ee/Moonlight.pdf)

- **版本与准入。** 主证是作者首树 `067d1694…` 中的原 PDF。外部同期 fork 固定了同一提交树，公开活动与非关联 issue 佐证其北京 02-23 可见；仓库的创建时间本身不支持这项结论。后续 arXiv `2502.16982v1` 与当日初树的关键公式、对照与模型身份同核心，不是精确同一 PDF，也不重复计数。标准审阅后因现有 Ch28 的具体量纲缺口，只加深 §2.2／§3.1／App. A，不升分、不把分布式实现算进贡献。
- **机制。** §2.2 先把衰减沿权重 `W` 的分量与 data-dependent 更新分开。为矩阵动量算出的精确 polar 方向 `O` 若秩为 `r`，非零奇异值均为 1，故 `RMS(O) = √(r/(mn))`；满秩才化为 `1/√max(m,n)`。原 App. A 中间按元素展开省去了交叉项；这里用整体 Frobenius 范数等于奇异值平方和推出同一结论，不采用有问题的中间等式。实际 Eq. 4 对有限 Newton–Schulz 的 `O` 乘 `0.2√max(m,n)`，不缩放或放大 `λW`，然后共同乘学习率。embedding、LM head 和 RMSNorm 仍走 AdamW；按参数角色分组，而不是“二维即 Muon”。复用 AdamW 的 `η`、`λ` 是作者已试配方中的选择，不是跨架构免调参保证。
- **同实验预算与反侧。** §3.1 Table 1 在 800M 规模、将 MLP 扩宽的对照中，于 20B-token 日程的第 4B token 比较。统一 `0.2√H` 的验证损失 2.812，直接按当步 RMS 归一和按矩阵形状校准均为 2.789；后一种避免额外读出 RMS。两法的 query 权重 RMS 仍不同，不能当作相同轨迹。§2.2 Fig. 2 在另一个 800M／100B-token 实验中，未加衰减的 Muon 早期领先、后期落后；只截早段会误判配方。App. A Table 8 的 0.2 和 0.4 接近，极端尺度变差；App. D 还报早期最大 attention logit 超过 100、AdamW 在该指标上更健康。都不支持单靠匹配 RMS 保证稳定。
- **训练计算不等交付成本。** §3.2、Tables 2–3、App. B 的 Llama 式 dense 约 399M～1.5B 非 embedding 参数、8K 序列，在作者私有语料下用 `6ND` 计算代理与 AdamW 所搜参数，Muon 复用其配方；同验证损失约 52% FLOPs 来自拟合，不是相同任务下计过通信、NS、搜索或重训的实测墙钟。相关对照的硬件、完整训练精度与重复运行不确定性未披露（`Not Disclosed`）；§2.3 的 BF16 是所述 NS 路径的条件，不替全训练精度。§3.3 Table 4 同设置在 1.2T 比 Muon/AdamW，尚未进入 cooldown；Muon HumanEval 更好但 BBH 为 43.2 对 45.3。5.7T 的跨模型榜单无同配方 5.7T AdamW 对照；§3.5 的 SFT 也并非所有底座和指标都获益。不宣称全规模、任务、阶段普遍优势。原树 Megatron 明示待发，没有复现或验证生产代码。
- **Books。** [Ch28](../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮) 原正文已有逐坐标 AdamW、polar 方向与独立步幅；现已在该段之后加入满秩每元素 RMS 的量纲推导、只校准数据更新、角色分组和新规模回归验收，不把有限试验数字写成默认承诺。已读回新增段和直接两侧，保留后续按数据次序/参数化讲述的原路线。

### [CODESYNC: Synchronizing Large Language Models with Dynamic Code Evolution at Scale（DataProcessor 工件）](https://github.com/Lucky-Wang-Chenlong/CodeSync/tree/62373ca6a707aac48ab40c7c72a0a85e21f312d7/DataProcessor)

- **版本与增量。** 当窗 `62373ca6…` 的资料在仓库公开事件前已提交；旧仓库名的 GitHub `PublicEvent` 索引 `2025-02-23T07:40:20Z` 配合精确树，证成北京 02-23 的源码公开，不靠创建时间。其后同名 arXiv v1 的提交已越过北京日界，论文的测试规模、对照与“模型能否追上变化”不是当窗结论。
- **能核到什么。** [该版本 DataProcessor README](https://github.com/Lucky-Wang-Chenlong/CodeSync/blob/62373ca6a707aac48ab40c7c72a0a85e21f312d7/DataProcessor/README.md) 与 `api_update.py:api_updating` 比两版库，分别识别删除、添加及同名签名变动，对后者保存旧新签名和必要／可选参数差异。`api_detector.py` 用语法树提取现实调用上下文，`pipeline.py` 据变化过滤，`synthesis.py:get_updated_code` 把同一上下文与两版签名／文档交给生成器，以正则抽取一对代码答案，再供补全、纠错和选择题构造。增量是把“最新有个答案”改为“这个调用在哪个库版本才算匹配”，同时保持调用上下文可配对；它不是跨语言或跨库普适的评估器。
- **代价、适用边界与 Books。** 两版包隔离、签名和调用抽取、采样偏差、生成及真实运行都需分开验收。源码中生成配对与抽取格式不证明两版均能运行、输出语义正确或不存在标签污染，不足以比较模型迁移成本或安全性；没有运行、复现或调用外部服务。Ch66 已以库版本为被测知识坐标，要求冻结 release、以矩阵分离别的版本才有效和未知项，并要求在真实目标环境补运行验证。该工件提供一种局部构题实现，没有带来精确正文尚缺的评估原则，故已有覆盖，不增写配方或论文数字。

## 5. 缺口与下一步

以下外部缺口与授权限制是本窗终态保留项，不用于候选、正面证据、Books 或无遗漏断言。

- [Z.ai Research](https://www.zhipuai.cn/zh/research)：历史分页目前只到 2025 年 12 月；GLM-4 提交历史及产品发布说明不能替代研究目录。取得可覆盖 02-23 的官方目录、可信快照／RSS 或可核日期的具体作者原件后，只重开 `SRC-ZAI` 的当日切片。
- [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)：已恢复最早的相关目录为 2025-06-30；仓库和 03 月发布披露无法替代同期研究博客。取得 02-23 目录、同期档案或带公开日期的官方技术原件后，只重开 `SRC-BAIDU-ERNIE` 当日切片。
- 腾讯混元整源，以及 Google/OpenReview 指定单项 `FDruZlKWUb` 的关联或不可隔离材料：仅用户恢复相应授权才重开，不补镜像，不扩大到其它可隔离 Google 项目。

窗外移交：FlashMLA 与 Claude 3.7 的官方公布归北京时间 02-24 相应 Daily 判断；CODESYNC 后续 arXiv 正文在 02-25 列表，只在该日按新证据与前置代码对照，不从本窗推断审阅结果。Moonlight 同核心 arXiv v1 已做家族去重，未见须作为当日新机制再评分的证据。这些均不阻塞本窗。

## 6. 复核

复核者：主会话（非本日报作者）；Ch28 由日报作者（非写入者）独立对读。

结论：通过

独立核对 14 个每日来源、实际触发和 arXiv 前后公告界；复核两项候选的发生日和可采用内容。Moonlight 区分仓库创建、公开事件与初树报告，确认书稿只采用满秩的更新尺度推导和参数组责任；CODESYNC 交叉比对公开事件投影、精确当窗代码、后续 v1 与 Ch66，确认只记构题工件，不移入未公开的评价实证。同步抽查窗口外工程发布、历史目录及授权隔离。V3 校验通过；§5 保留项不用于证明来源齐全。
