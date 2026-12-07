# 04-03 Daily：04-02 原榜与首批校准

## 公告原件

2026-12-02 14:10–14:12 +08:00，用公开 Internet Archive 原响应恢复 [arXiv \(cs/new\) 历史快照](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new)。请求的 04-02 近邻入口重定向至 `20250403000026id_`，HTTP 200，传输 688,477 bytes，解压原 HTML 2,457,278 bytes，解压内容 SHA-256 `6d8e1676d2e83473e7ea4ffa30dd8dec9e8d26e1f4593c1d1ee6614cad4ddc32`。存档时间（04-03 00:00:26 UTC）只是抓取时钟，不是发表日期。内文是 “Showing new listings for Wednesday, 2 April 2025”；New 466、Cross 46、Replacement 314 均完整显示，共 826 个榜项。按 [arXiv 官方公告日程](https://info.arxiv.org/help/availability.html)，该日标对应 EDT 周二晚的公告批次，在北京时间周三 04-02；不把 v1 提交时间或存档抓取时间作公开时间。不使用 Catchup。

## 首批入口与停止点

只浏览 New/Cross 中与 tokenizer/词表、注意力/长输入、算子与 KV 读路径、测试时计算及后训练、视觉 token、工具与 Agent 有关的标题：`token|attention|cache|reasoning|inference|quantiz|agent|distill|pretraining|multimodal|retrieval` 等词及同义题名是找线索，不是接受条件。先读下列 6 项和两类排除代表的完整原榜题摘、精确 v1；8 个 `/abs/...v1` 均可读。首批停于这 8 个身份；未关闭其它命中。Replacement 段只在下一步按具名机制、纠错与实质对照抽取；尚未定案的例如 #623 [Web Agent world model](https://arxiv.org/abs/2411.06559) 和 #707 [Reactive Diffusion Policy](https://arxiv.org/abs/2503.02881)，闪回原版只用来解释本次差额。

| 原榜与精确 v1 | 为什么值得独立核准入 | 校准成功后要读的边界 |
| --- | --- | --- |
| [#69 Boundless BPE](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item69) · [v1](https://arxiv.org/abs/2504.00178v1) | 普通 BPE 的预分词边界使新增词表容量难覆盖跨词高频串；选择性拼接完整预分词单元，值得核何时应在增大词表与改边界之间切换。 | 固定词表/语料比较，按语言和片段核 bytes/token；区分文本压缩、分词代价及实际模型质量。 |
| [#228 ShortV](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item228) · [v1](https://arxiv.org/abs/2504.00502v1) | 视觉 token 不必在每层都更新；按移除视觉/文本子集的层变换所致输出偏差估计贡献，考察保留读取入口、只减少部分更新是否成立。 | 历史 K/V 与 visual state 的实际去留；训练外校准、任务质量反例及 FLOPs 与端到端分别核。 |
| [#403 GenPRM](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item403) · [v1](https://arxiv.org/abs/2504.00891v1) | 一次标量判分改为能继续分配推理预算的逐步校验，另有相对进展估计制备过程标签；设计变量是校验预算和标签来源。 | 区分步骤判断尺度、数学代码校验适用域、测试时多样本费用与稀释基线；不采购摘要榜单。 |
| [#417 Multi-Token Attention](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item417) · [v1](https://arxiv.org/abs/2504.00927v1) | 用邻近 query、key 和 head 的卷积交互改变注意力权重本身，而不是仅扩大单头 embedding 或换 KV 存储；值得检查寻址收益换来的算子与状态成本。 | 因果边界、卷积放置与单步所需状态，长文寻址不是普遍 LM 质量；区分算法与 kernel。 |
| [#440 SentenceKV](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item440) · [v1](https://arxiv.org/abs/2504.00970v1) | GPU 留按句组织的语义索引，个体 K/V 在 CPU，decode 选择取回单位变为句组；这改变读取粒度而非只改变精度。 | 语义摘要非原 K/V；检取漏句与候选长度、CPU↔GPU 搬运、首 token 和稳态分别核。 |
| [#454 When To Solve, When To Verify](https://web.archive.org/web/20250403000026id_/https://arxiv.org/list/cs/new#item454) · [v1](https://arxiv.org/abs/2504.01005v1) | 有生成式验证器不代表加验证更划算；作者在固定推理预算下对比多解自洽与生成式验证，直接测试算力先加在哪一侧。 | 比较真实生成 token 或计算口径、基座/验证器的差异、数据人口和交叉点；摘要倍率不当通用结论。 |

## 排除代表与归属冲突

- [New #1 HistogramTools](https://arxiv.org/abs/2504.00001v1)：范围外。完整题摘是 R 统计直方图工具、分箱和分布表示；不因其能处理大数据就当模型系统增量。
- [New #29 Distill-C](https://arxiv.org/abs/2504.00048v1)：贡献门槛样本。完整题摘为大教师合成 NL2SQL 数据后微调小模型，给的是领域任务执行表现；未给出改变蒸馏分工或成本判断的明确机制。若正文对照能隔离独特机制及其适用边界才重开；不因 NL2SQL 本身排除。
- [New #229 RoR-Bench v1](https://arxiv.org/abs/2504.00509v1)：原榜本窗是 arXiv 公告；[Seed 作者原卡](https://seed.bytedance.com/en/public_papers/recitation-over-reasoning-how-cutting-edge-language-models-can-fail-on-elementary-school-level-reasoning-problems) 标 04-01，题、作者与 arXiv ID 匹配，核心配对测试相同。本窗不重复列首公开；这里仅定点核同实体归属。

## 具名修订差分

只对 Replacement 中具名的规划、注意力纠错和 VLA 作此轮差分。三项榜位与本窗对应；以下 v1/v2 提交记录只用来锁定版本，不作为归属日期。此处保留定位初稿，正式差额见 [FOLLOWUP](FOLLOWUP.md#三项修订)，其中 RDP 表 II 已核得实质反转。New 补检本批止于 [#259/#265/#267 三项](FOLLOWUP.md#三项扩展)，不是关闭榜位区间。

| 原榜 / 精确版本 | 已核差额及下一步 |
| --- | --- |
| #623 [WebDreamer v2](https://arxiv.org/abs/2411.06559v2) | [v1 §5.1–5.2](https://arxiv.org/html/2411.06559v1#S5) 是现成 GPT-4o 的模拟加两类环境测试；[v2 §3.3/§4.2、Table 1](https://arxiv.org/html/2411.06559v2#S4.SS2) 加合成监督与专用 Dreamer-7B、Online-Mind2Web。同表 Dreamer-7B 35.0、原 Qwen2-VL-7B 31.0、GPT-4o 37.0；不同于 v1 只有 GPT-4o 的选择，不能把跨版差直接相减为训练收益。真实站点没有同表可回滚树搜基线，不证在线任意分支可执行。续核 §3.3 的训练样本/环境独立性、§5.2 反侧和 Ch79 已有规划分责。 |
| #706 [Forgetting Transformer v2](https://arxiv.org/abs/2503.02130v2) | 仓注写修正注意力图。定点比对 [v1 Fig. 3](https://arxiv.org/html/2503.02130v1#S4.F3) 和 [v2 Fig. 3](https://arxiv.org/html/2503.02130v2#S4.F3) 的实际 HTML 图注：可显示权重门槛从大于 0.5 变成大于 0.1，仍是两层两头的 FoX (Pro)。由图上稀疏性推论须按阈值，不采旧图量化比较；这不是运行期剪枝阈值。下一步仅核 §4.2/F.10 及图的依赖结论；未验图像素、未声称模型/训练结果变化。 |
| #707 [Reactive Diffusion Policy v2](https://arxiv.org/abs/2503.02881v2) | [v1](https://arxiv.org/html/2503.02881v1) 已有快慢策略和跨传感器实验，不能把两者当 v2 增量。v2 目录确实新增 Appendix G TactAR User Study 细节和 H Hyperparameters；还需比较正文结果与 v1 对应段，定是否改变用户研究或反应时延的判断，目前仅保留具名待核。 |

## 交给非作者

可先复核上述 6 个精确 v1、两类排除和 #229 的原件关系；复核公告日标、榜位、题摘支持的最小设计变化和题名线索是否过宽。不签实验主张、Books、其它榜项或机构覆盖。后续来源见 [SOURCES](SOURCES.md)。

首批之后，三项具名修订和 New #259/#265/#267 已完成并[独立通过](INDEPENDENT.md#六项扩展的证据及-books-复核)。后续只补推测解码步长、函数调用评估、内外检索路由三个明确主题，停于 New #16/#413/#464；精确 v1、证据边界与待独立任务见 [ROUND3](ROUND3.md#三项原榜补检)。上述停止位置不等于关闭其间其他榜项。
