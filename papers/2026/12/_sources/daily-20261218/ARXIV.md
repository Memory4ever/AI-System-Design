# arXiv 日频查证 — 北京时间 2026-12-17

2026-12-18 09:06（北京时间）启动。12 个类别的网页 `list/<category>/new?show=2000` 与同类别 RSS 读取，均标 Thursday, 17 December 2026。按[公告规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，周三美东标准时 20:00 对应北京时间周四 09:00；RSS 标签与公告范围一致，而不是精确发布时刻。统计是重复分类与版本的公告位置，不是筛选结果。Replacement 合并 RSS 的 `replace` 与 `replace-cross`。

| 原榜 | New / Cross / Replacement | RSS 三段最后的确版 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/new?show=2000) | 54 / 57 / 55 | 2612.27189v1 / 2612.27227v1 / 2612.22997v2 |
| [cs.LG](https://arxiv.org/list/cs.LG/new?show=2000) | 124 / 133 / 137 | 2612.27214v1 / 2612.27220v1 / 2612.23818v2 |
| [cs.DC](https://arxiv.org/list/cs.DC/new?show=2000) | 25 / 11 / 15 | 2612.27045v1 / 2612.26766v1 / 2612.19411v2 |
| [cs.AI](https://arxiv.org/list/cs.AI/new?show=2000) | 74 / 153 / 132 | 2612.27227v1 / 2612.27231v1 / 2612.24445v2 |
| [cs.CV](https://arxiv.org/list/cs.CV/new?show=2000) | 161 / 43 / 101 | 2612.27231v1 / 2612.27229v1 / 2612.23209v2 |
| [cs.RO](https://arxiv.org/list/cs.RO/new?show=2000) | 82 / 18 / 40 | 2612.27229v1 / 2612.26910v1 / 2612.08070v2 |
| [cs.AR](https://arxiv.org/list/cs.AR/new?show=2000) | 8 / 4 / 7 | 2612.27039v1 / 2612.27211v1 / 2612.15379v2 |
| [cs.PL](https://arxiv.org/list/cs.PL/new?show=2000) | 0 / 2 / 3 | — / 2612.25449v1 / 2609.23032v2 |
| [cs.OS](https://arxiv.org/list/cs.OS/new?show=2000) | 4 / 4 / 1 | 2612.27088v1 / 2612.26410v1 / 2508.02007v3 |
| [cs.PF](https://arxiv.org/list/cs.PF/new?show=2000) | 7 / 6 / 2 | 2612.26647v1 / 2612.27039v1 / 2506.22714v3 |
| [cs.IR](https://arxiv.org/list/cs.IR/new?show=2000) | 17 / 5 / 13 | 2612.27032v1 / 2612.26537v1 / 2612.23818v2 |
| [cs.MA](https://arxiv.org/list/cs.MA/new?show=2000) | 1 / 15 / 8 | 2612.26261v1 / 2612.27064v1 / 2611.22245v3 |

只追踪长上下文状态、训练/奖励、Agent、检索和评估、多模态基础模型、KV 与 rollout 并行、设备数值语义、内存/通信/调度/可靠性等目标主题。先从榜单标题和主题同义组合定位，确认为相关的读完整题摘；扩展到无关领域的名单不变成待审队列。跨分类统一精确版本与事件，已有较早正文或实质修订单独核。当日计划不扫周频、不用 Catchup、不访问已暂停来源。

## 准入校准与重要排除

- 首批系统见 25179/25800/26085/26609/26616/26952，另读组合通信、slot、prefix、offload、checkpoint 与跨设备完成口径；首批模型见 27227/27229/27189/26120/25872/25673/26750/25436，再按训练、评估/检索和受控闭环同义主题补选。两批完整题摘由另一切片互核，确版原文与覆盖范围分别另核。跨分类合并 25800 LG/DC/PF、26085 LG/DC、27227 AI/CL、25687 CL/LG/AI、27039 LG/AR/PF 等；PD Next 与 CP-KV 可组合但工程 owner、机制不同，不合成一次性能试验。
- 反例覆盖：通用图着色 26328、通用处理器指令 cache 26480、有限体积模拟 26766 没有模型运行证据；25928 是暂缓的 AI for Science 应用，25837 的复合评分局部反例是窄任务一个配置，未证新的通用测量方式。不采用操作性攻击、复现或伤害路径。2612.26410v1 只保留防御侧分配时历史记账和缺证拒绝，不披露步骤。
- 排除旧确版/无技术更新：SALT 2607.17486v2 是较早已公开确版的 Cross；昨日核到的免费 API 延迟 2612.22965v1 只是本窗 cs.PF Cross，旧作者正文已有纠正。CoPI v2、RH-H3 v2、SwiftReboot v3 的技术段/表核查未变（作者、隶属或格式）；GammaOPD v4、RAG-Stack v2、MiniMax Restyle v2、ReasonSpec-VLA 2606.31160v3（对 v2 核题摘和公开修订说明）与部分其他 Replacements 未找到会改变前次处置的差额。TFU 改名而所测口径不变。重要修订只在报告 §3/4 对照原件，无旧项重新打分。
- [CalKV arXiv v2](https://arxiv.org/html/2612.11620v2)是当前列表更新，但作者[确切 Zenodo 记录 25273297](https://zenodo.org/records/25273297)的 findable 版本于北京 12-16 已可见；核对 MD5 daeb40ae7fb578dbb214f6780df57eb0 后实核该 PDF 第 1、2、8、20 页，限定为线性可预测、不排除非线性、以及 KVzip 持出新结果均已存在，不重复计窗。TENT 删去两项性能引用而不是整篇撤回，独立处理证据降限。
- MMA（2612.26952v1）、另一 TRIDENT（2612.25259v1）、线性注意力选择性记忆（2612.25687v1）有较早会议信号，分别隔离在日报 §5，不默认以当前 arXiv 公告覆盖较早公开，也不以摘要补造全文日期。
- [Auto-KForge 2612.25255v1](https://arxiv.org/html/2612.25255v1) §4–6 所审的真实硬件验收、弱基线与场景分母对照，在同作者[早稿 2612.15895v1](https://arxiv.org/html/2612.15895v1) §2–3、附录 A 及[作者公开说明](https://gimletlabs.ai/blog/beyond-speedups-agentic-kernel-generation)中已出现，[12-12 日报](../../12/README.md#4-证据与知识整合)已验收该主张；没有识别出值得本窗单列的技术差额。按重复证据排除，不推断 MICRO PDF 的公开日期，不改变既有候选归属。
- 独立语义抽检补入 26652（校准制品复现）、26425（世界模型单次判决）、26137（可编辑序列的缓存）、26115（约束探测的资源等价）。在相应日期的 RSS New/Cross 核确版，复用相同的源时钟；四项均是本窗新稿，不调整更早候选的日期。详见 §3–§4。
- 没有读取宽目录所有题摘、不声称全领域无遗漏；候选处置均在[日报 §3–§4](../../18/README.md#3-候选与判断)。
