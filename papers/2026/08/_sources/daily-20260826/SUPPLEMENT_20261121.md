# 08-26 Daily：08-25 自然日补查证据

2026-11-21 20:32 起（北京时间）。[初始发现](./DISCOVERY_20261121.md)已有 12 个分类的实际官方公告页与停止边界。今次只核主线具名题摘、实际修订信号及日频机构；非分类清单全审。原 55 行及 §4 有效证据保留；相邻 08-25 只做精确身份去重。不读周频。

## 机构索引：实际止点

| 来源 | 公开入口、命中和止点 |
| --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,421 条中北京时间当日四项。Jalapeño 测量和同日全栈解读共用结果、只计一族；[Admin 插件](https://openai.com/index/introducing-admin-plugin/) §§Automate / Scale administration 沿用现有角色、规则、审批与结构化结果，未公开改变授权机制；影响活动披露没有新模型或 Infra 研究合同。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 200，返回正文索引 August publishedOn=08-10/12/26/31；[Claude Platform](https://platform.claude.com/docs/en/release-notes/overview) 当月邻界 08-20 与 08-26，未见 08-25 专门条目。08-24 出现在 API beta header 的版本标识中，不充当发布日。研究索引为可读切片，未收到完整逐日历史快照。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 2 页](https://deepmind.google/blog/page/2/) September→7 项 August→July，August 主题含 Gemini Omni 1.1 Flash、双盲测评、Gemini Transcribe、游戏研究、Gemini 3.7 Flash、手语与天气；列表只标月份，查关联官方文章定位边界。[Google Research RSS](https://research.google/blog/rss/) 近界 08-21 以及 08-25 19:10:59Z AgentHands（北京时间 08-26），当窗没有该 feed 新项；[Publications](https://research.google/pubs/) 与当日限制的 LLM/Agent/多模态主题查询只给定位线索，不是历史全文列表。 |
| SRC-META-AI | [FAIR publication 切片](https://ai.meta.com/results/?content_types%5B0%5D=publication) 与 [Blog](https://ai.meta.com/blog/) 网页 200；Blog 返回近期切片里可见 July 27/21/09/07 与后段文章，未形成按 08-25 可筛的稳定全量页。官网主域日期限制的 LLM/模型/Agent 搜索未定位当日确证，不能称无遗漏。 |
| SRC-QWEN | [英文官方迁移目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US) 返回约 4.58 MB；结构化 date 字段的临近条目为 08-26 20:30 +08:00，没有 08-25。另核 [npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 仅一版落窗：2026-08-25T00:51:44.346Z；[exact tag](https://github.com/QwenLM/qwen-code/releases/tag/v0.22.0-nightly.20260825.22bb5e8b9f) 标注 00:54:23Z，详见下文。 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/) 可读条目翻到 09-10→08-21→08-13；[组织仓](https://github.com/deepseek-ai)的 30 条按创建日降序公开切片跨越本窗（08月唯一新仓为 08-13 的 deepseek-harness），仓创建不是版本公开或论文归属。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 是稀疏入口；[研究目录](https://www.kimi.com/blog/)返回的夏季可读日期为 07-31/07-17/07-16；[Kimi Code changelog](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html)精确邻界 0.38.0（08-20）→0.39.0（08-27）；[组织仓](https://github.com/MoonshotAI)按创建日降序公开切片没有 8 月新仓。只对这些切片作判断。 |
| SRC-TENCENT-HUNYUAN | 既有动态 Research 停止仍有效：未访问、未搜索绕行、未用镜像或其它工具取回“全部”。未取得历史目录，不能写零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)列表的 08-14 GLM-5.3→08-26 GLM-5.3-Flash（后者精确 08-26 14:00Z）；[Release notes](https://docs.z.ai/release-notes/new-released) 08-18→08-26。新仓切片 08-06 AISE-Bench→08-26 zcode-plugins，未发现当窗公开制品；不将文件更新时间当公开日期。 |
| SRC-BYTEDANCE-SEED | [Publications](https://seed.bytedance.com/en/public_papers) 第 1 页前后为 08-31、08-26、08-18、08-12、08-06，临近窗口过界即停止；[Research](https://seed.bytedance.com/en/research)可见 August 精选 08-05；[组织仓](https://github.com/ByteDance-Seed)按创建时间公开切片 08-17 ByteCRN-page 后没有本日新仓。精选目录不等完整项目历史。 |
| SRC-BAIDU-ERNIE | [Research All](https://ernie.baidu.com/research/) 的 19 个可读日期从 11-11 到 2025-06-30，最近两侧 11-05 与 05-09；[ERNIE release](https://github.com/PaddlePaddle/ERNIE/releases)可读仅 2025-06-30 ernie-4.5。没有当窗可定位的技术发布。 |
| SRC-XIAOMI-MIMO | [MiMo Paper / Blog](https://mimo.xiaomi.com/) 桌面公开页 200，缺少当月可见日期截面；[组织仓](https://github.com/XiaomiMiMo)按创建日期降序公开切片横跨本窗且没有 8 月新仓。只用于发现，不能证明既有仓无更新。 |
| SRC-MINIMAX | [Research EN](https://www.minimax.io/blog)、[中文入口](https://www.minimax.cn/blog)的公开卡片近界 10-19 / 08-13（Music 3.0）/ 07-31；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)跳至 Code docs，公开索引最早相关项 09-19；[组织仓](https://github.com/MiniMax-AI)公开创建切片 08-17 后未见本窗新仓。未将安全主题题目扩展为攻击方法研究。 |

辅助站点搜索按 08-25 及前后边界限制日期与机构域名，分模型、推理、Agent、世界模型/训练四组；不采用结果日期或搜索未命中作为正式公开/无遗漏证明。查询均停在返回结果首批；不取本窗之外材料详情，仅对已知早公开信号做身份核对。

## 具名 arXiv 日期记录

精确 ID 在官方 [08-25 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-25) 的 New 或 Replacement 栏；跨列不重复计数。标题明确标明 Tue, 25 Aug 2026。New 项另读 `abs/<id>v1` 底部、[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2608.22215) 同 ID v1 归属辅助证据；公告日为 08-25，不把 v1 提交日期、DOI 登记或分类页面指向后来版本的 HTML 链接读作当天实质发布。下表登记值均 2026-08-25 UTC，距北京时间当日上界足够；有更早原作的，以下表公告日也不重记首次公开。

| ID 尾号 | 当日 New 栏 | v1 提交原字段（UTC） | DOI registered 原字段末段 |
| --- | --- | --- | --- |
| 21740 | cs.RO | 08-22 02:43:34 | 03:03:28.000Z |
| 21840 | cs.LG | 08-22 08:22:32 | 03:05:42.000Z |
| 22191 | cs.AI | 08-23 03:07:03 | 03:13:36.000Z |
| 22215 | cs.CL | 08-23 04:40:13 | 03:14:10.000Z |
| 22364 | cs.AI | 08-23 11:06:45 | 03:17:34.000Z |
| 22419 | cs.RO | 08-23 13:48:57 | 03:18:48.000Z |
| 22750 | cs.LG | 08-24 03:17:21 | 03:26:11.000Z |
| 22764 | cs.LG | 08-24 03:37:39 | 03:26:30.000Z |
| 22767 | cs.AI | 08-24 03:42:03 | 03:26:34.000Z |
| 22898 | cs.CL | 08-24 07:26:35 | 03:29:30.000Z |
| 22971 | cs.AI | 08-24 08:32:37 | 03:31:08.000Z |
| 23070 | cs.AI | 08-24 10:16:05 | 03:33:26.000Z |
| 23167 | cs.CL | 08-24 12:13:34 | 03:35:37.000Z |
| 23189 | cs.CV | 08-24 12:39:59 | 03:36:06.000Z |
| 23268 | cs.CV | 08-24 13:56:01 | 03:37:52.000Z |
| 23478 | cs.RO | 08-24 16:42:49 | 03:42:37.000Z |
| 23552 | cs.AI | 08-24 17:54:19 | 03:44:15.000Z |

排除示例：

- [2608.21840v1](https://arxiv.org/html/2608.21840v1) §§1,3–4 的 MSE/相图反例是可用动力学诊断，但对象是三种人造机制下的谱算子混合，与 LLM token routing、hybrid SSM 或控制模型训练没有受检的跨任务接口。关闭而不说“负结果没用”。
- [SelFusion arXiv v1](https://arxiv.org/abs/2608.22898v1) 评论指向 [ACL Anthology 正式正文](https://aclanthology.org/2026.acl-long.1008/)，`citation_publication_date=2026/7`；同题同作者，同模态掩盖双向蒸馏，不重计。
- [Prime Agent 正式作者发布](https://www.primeintellect.ai/blog/prime-agent) 标为 2026-08-05，先有核心 RLM + 持续 Harness、可续状态及同一 ARC-AGI 结果。[当日 arXiv report](https://arxiv.org/html/2608.23552v1) §§2–3 给更多工程实现及对照，未改变拟采用的执行与验收分工；不把首次 arXiv 上架当初始发布。不扩展任何不当目标或规避细节。
- [2608.23070v1](https://arxiv.org/html/2608.23070v1) §§II-A/B、IV-F：分开可见输出 vs 可由调用者查询的结构化实体/物理状态；搜索截至 06-30，200 条代表性记录中 163 条实现，6 项 B4。具名审计有价值，但未取得独立复标或编码一致性依据，且纳入了多种不同类型口径，不把 6/163 外推为领域发生率或独立长期设计证据。保留“可查询状态要与画面质量分测”作为定点线索。

Replacement 精确版本处置：

- [2608.05687v2](https://arxiv.org/html/2608.05687v2) cs.AI/cs.CL Replacement；v2 提交 08-24 15:58:27Z。§§3.5–3.6、4.3–4.4、6、Appendix D 为新增的等时阻塞对照与其反证。v1 旧归属见 [08-08 原记录](../../08/README.md)，只续同家族的重要修订，不重给分。
- [2608.07265v2](https://arxiv.org/html/2608.07265v2) cs.LG Replacement；v2 提交 08-23 02:25:33Z。§7.5 的后验定理不等 §7.3 的类上一致阈值。原 v1 见 [08-11](../../11/README.md)；不把新版的几何计划保障倒填 v1。
- [2608.01347v5](https://arxiv.org/html/2608.01347v5) 当日 exact version（当前列表的 HTML 链接指向 09-10 提交的 v6）。§6 的固定模型/任务/控制器对照 v4 就有；§8 controller 没实际评价，§11 仍是五个可解激活 fixture 的 harness 限定，所以不新增。 [2606.14782v3](https://arxiv.org/abs/2606.14782v3) 是 BACON 原同机制、同指标的 EMNLP 状态；[2607.12550v3](https://arxiv.org/abs/2607.12550v3) 对照 v2 摘要同一联合 Tucker/rank-bit，[07-15](../../../07/15/README.md) 已收原机制；不把后来 v4 的改题作为当日变更。
- [2608.11829v2](https://arxiv.org/abs/2608.11829v2) 的 avg@K/pass@K 主命题无差别（[08-13](../../13/README.md) 已收 v1），[2509.23928v3](https://arxiv.org/abs/2509.23928v3) 主要是 HiViS 已有机制与会议状态，[2606.03770v3](https://arxiv.org/html/2606.03770v3) 方法与摘要未变，附录扩表未产生不同的阶段分组机制或硬件比较结论；均未发现需重开既有设计判断。 [2606.28455v3](https://arxiv.org/abs/2606.28455v3) 明确加第三 seed 并重算，把物理方向解释限定为固定 horizon 的功能敏感性；v2 已不声称因果物理模块，新增 seed 没改此边界、接触证据较明显与遮挡控制混合的方向也未翻转，不当新事件。未全读历史版本。

## 制品精确身份和支持边界

**Jalapeño。** 官方首测 §§How we measured / Architecting / Appendix 的 InferenceX STP、标称 8k 输入 / 1k 输出，GPT‑OSS 120B 比 GB200、DeepSeek R1 670B MXFP4 与 Kimi K2.5 1T MXFP4 比 GB300。正文不证明 GPT‑OSS 全路径逐设备/逐算子的精度完全一致。用各 accelerator 的 published package power rating 归一吞吐；首测另给自己所测 sustained power，不能替换成双方同口径整机实测。精确批量、并发/到达过程、TTFT/ITL 目标与分位、质量等价、驱动/软件栈全设置、整柜/机房功耗为 Not Disclosed。仅把同 TBT 点/整条测试曲线的比较口径当测量约束，不引用性能倍数或成本承诺。全栈文引用同一结果；两文不是独立复现。作者描述的 state placement、联网域与阶段资源协同是证据；“减少跨池搬运可能降低边界成本”是系统推论，不声称披露 runtime 调度实现。Ch55 §共驻与分离已承载同域动态份额、共享 HBM、KV handoff 与独立分池的共存条件；Ch49 的显式数据移动已另有 owner。

**Qwen Code。** Exact tag 目标 `5317d40…`。[#9806](https://github.com/QwenLM/qwen-code/pull/9806) 只调整模型可见工具描述及回归，不能做真实权限证明；[#9837](https://github.com/QwenLM/qwen-code/pull/9837) 的 `workflow.ts` actual patch 禁止 inline 的持久预许可而使已保存文件的许可绑定到所选 `scriptPath`，不是对内容哈希签名；有范围的告知/批准并不授权任意内含效果。 [#9793](https://github.com/QwenLM/qwen-code/pull/9793) 在有接收者时传递委派审批、否则明确拒绝；[#9471](https://github.com/QwenLM/qwen-code/pull/9471) 让后台 fork 快照读取以当前 session 匹配，缺少相符记录时可选任务退让，不宣称缓存本身已变为多 session 隔离存储。回归通过是 PR 作者报告，没有运行组件或 E2E。08-24 旧夜版和 08-25 都列 #9499/#9098/#8992/#9763，不重计；#9425 只在有宿主能力的会话声明子会话工具，不作为独立安全主张。
