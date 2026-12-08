# W07 日报复用记录

2025-W07 按周日 2025-02-16 汇编，窗口为 2025-02-09 至 2025-02-15（北京，含首尾）。旧稿 `git show 2040758:papers/2025/weekly/2025-W07/README.md` 的 02-10 至 02-16 只作具名来源线索。未继承旧的 30 分评分、家族总数、提交日期、Books Pending 或验收。

| 日报与窗口 | 可回读发现／证据 | 已验收结果的复用边界 |
| --- | --- | --- |
| [02-10](../../../02/10/README.md) · 02-09 | [发现和原件](../../../02/_sources/daily-20250210/DISCOVERY.md) | MiniMind2 修复路由辅助损失未流入训练目标；不是当日 Dense 权重的 MoE 结果。Ch21 已有覆盖。周末无常规 arXiv 公告，不推无异常发布；详见日报 §5–6。 |
| [02-11](../../../02/11/README.md) · 02-10 | [发现和原件](../../../02/_sources/daily-20250211/DISCOVERY.md) | Ch21 写后已查；包括 VideoWorld 初始公开工件，以及 arXiv 当日重要修订。不能由 cs.AI 的 Replacement 代表其余类。 |
| [02-12](../../../02/12/README.md) · 02-11 | [发现和原件](../../../02/_sources/daily-20250212/DISCOVERY.md) | Ch48 单步精确 proposal 和 Ch28 旧池复用都已写后检查；Matryoshka Quantization 的共享整数产物由 Ch49 承载，不等多位宽一次验收。 |
| [02-13](../../../02/13/README.md) · 02-12 | [来源、日期及证据](../../../02/_sources/daily-20250213/SOURCES.md) | Ch56 区分准确的当前长度与未知未来、Ch36 区分线性可结合状态摘要与 softmax K/V 交换、Ch29/Ch24/Ch70 限定实际采用；六处已写后检查。 |
| [02-14](../../../02/14/README.md) · 02-13 | [发现和筛选](../../../02/_sources/daily-20250214/DISCOVERY.md) | Distillation Scaling Laws 的教师总账已在 Ch29 核实；官方历史 CS New/Cross 只作约定主题检查，未恢复该日历史 Replacements。 |
| [02-15](../../../02/15/README.md) · 02-14 | [发现和筛选](../../../02/_sources/daily-20250215/DISCOVERY.md) | Ch24、44、55 已写后检查；SGLang v0.4.3、VideoWorld 补 tokenizer/CALVIN 权重已完成，均不重入周报候选。 |
| [02-16](../../../02/16/README.md) · 02-15 | [发现和原件](../../../02/_sources/daily-20250216/DISCOVERY.md) | KTransformers v0.2.1 已核精确 0.2.0→0.2.1 源码和发行制品，Ch47 已有分页布局及算子消费接口；导入单 token 路径不等动态页池或线上性能。 |

逐份读到标题日期、V3、窗口、完成状态、§6 中独立复核者和 `结论：通过`；相邻两个窗口无交叠也无空洞。读取 §2、§5 复用历史边界，§3／§4 复用被选中的已完成证据及具体 Books 处置，非重新签日报。未重抓日源组，未用 Catchup。

日报 §3 的 234 条候选记录只供逐项归并。用精确 arXiv ID（不按版本拆家族）、官方发布/仓库、具名工件身份初步归并为 233 个家族；VideoWorld 的 [02-10 首批工件](../../../02/11/README.md) 与 [02-14 缺件补齐](../../../02/15/README.md) 为两个事件、一家族。此处不是周报新增规模，不把七个数字相加当结论；已有日级审阅均不重列周报 §3。

## 保留和定点恢复

- 授权边界：日报重复记录的整源暂停、关联或不能独立分离的材料，以及指定 Google/OpenReview 单一家族均未访问、搜索、走镜像或作为证据。仅在用户解除后重开对应对象；其他 Google 材料不受泛排。
- 历史目录：02-09 的 Z.ai；02-10 的 Google、Z.ai、ERNIE；02-11 的 OpenAI、Anthropic、Google、Meta、Z.ai、Seed、ERNIE、MiniMax；02-12 的 Z.ai、ERNIE、MiniMax；02-13 的 Moonshot、Z.ai、ERNIE、MiniMax；02-14 的 Anthropic、Google Research、Meta、Z.ai、ERNIE、MiniMax；02-15 的 Google Research、Meta、Moonshot、Z.ai、ERNIE、MiniMax。只复用各日 §2/§5 的主题、可见范围与日期限制，空索引或不同时点的发布不填缺段。得到同日官方历史日期切片或能证明具名事件的正式原件才重开相应源行，前者与后者覆盖权限不同。
- arXiv：02-10 缺 cs.AI 之外的重点主题历史 Replacement 段；02-13 的重点历史 Replacement 段未恢复。只在到达带日期与精确版本的官方分段、寄送件、可信原件快照或同期具名正式修订时重开相应主题/事件。用具体论文的 v1 DOI 时间包络只定该篇，不能代替 Replacement 目录。
- Qwen2.5-VL VideoMME：[原补丁](https://github.com/QwenLM/Qwen3-VL/commit/f0af2996e843cf46aa5f778c38d6694500c2ca81.patch)和[后续正文表 5](https://arxiv.org/html/2502.13923v1)限纠错含义，后者不能倒填原版生效日。周级判断仍须区分 commit 时间、同版实际公开及其是否在 02-09～15；具体边界见 [02-11 §5](../../../02/11/README.md#5-缺口与下一步)。
- Social Deduction [作者换稿 commit](https://github.com/SocialDeductionLLM/SocialDeductionLLM.github.io/commit/377a7109bcd4506467290f1164e1d63f246e218c) 在 02-10 已加同核心 PDF，arXiv 公告归 02-11；二者纵都可能落周窗，也不等已证明最早公开事件，不能用提交／非成功部署状态定日。只有带成功时间的部署、历史同稿快照、独立作者发布或足以证明 v1 独立新增的证据，才重开 [02-12 §5](../../../02/12/README.md#5-缺口与下一步)对应家族。
- 具名 OpenReview：Hummingbird、Cached Multi-LoRA、SeCom、DeGF、Systematic Outliers、ProverQA、Dynamic Loss-Based Sample Reweighting（另见 02-15 的 PrefEval、GEVRM）。不扩大到会议全组。既有论坛/API challenge 不绕开；同核早稿/同一会议信号与确切公开日分开。待同核心带时间的根 note、官方历史附件或独立作者原件时才重开受影响家族。
- PAR 的 02-12 项目/书目日期与全文是两件事；[02-13 §5](../../../02/13/README.md#5-缺口与下一步)只保留是否更早公开的例外。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2502.08646)为 `arxiv.content/findable`，v1 提交 `02-12T18:59:43Z`，登记 `02-13T03:02:40Z`；[02-14 Daily §4、§6](../../../02/14/README.md#poly-autoregressive-prediction)用原榜确认北京 02-13 并已做证据和 Books 判断。周报复用、不重列。100B VLM 书目日期不重复计，经核的正文归 [02-13 Daily](../../../02/13/README.md)。VideoWorld 两次配件增量不改变原论文归属。
