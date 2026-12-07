# 2024-08-14 Daily：发现与筛选依据

只覆盖北京时间 2024-08-13。2026-12-03（+08:00）实际复跑；候选、证据及验收见[日报](../../14/README.md)，不是以此记录代替。

## 公告入口与停止位置

- [arXiv 官方 CS 原榜](https://web.archive.org/web/20240813022922id_/https://arxiv.org/list/cs/new)显示 Tuesday, 13 August，三栏 517 New / 63 Cross / 382 Replacement 均显示完整，以各栏终点为停止位置。Wayback digest `IEUCSCREAMRBVURCEMRSL6A2B2WZAMZO`；本次读取的 HTML SHA-256 `08b07ed5cf8c883bccf8bc463b41a73e39c7d0a6ac35e981674605bf7518ffce`。快照时间、v1 提交时间、公告日不互换。原件临时路径 `/private/tmp/asd-julaug24.Wfv7wY/20240813.html`；原链接同时保留。
- 在 New/Cross/Replacement 分区用 ID 去重及做主题筛选，仅约定 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。模型与学习轴用 foundation/language model、Transformer、位置/长 context、preference、instruct、distill、PEFT；推理与系统轴查 GPU、serving、KV/cache、decode/speculative、quantize、accelerator、compiler、collective；多模态与 Agent 查 video diffusion、multimodal/vision-language、world model/VLA/embodiment、feedback、evaluation、planning、retrieval。用相关标题补查 HiCCL、时步 mediator、扩散 codec、Body Transformer、Stable-BC 等非标准命名；宽榜不建逐篇题摘或全文队列，题摘/变更理由只针对实际可能贡献项。
- OpenAI 取 [RSS](https://openai.com/news/rss.xml) 实际 item `13 Aug 2024 10:00 GMT`，在 08-08 与 08-14 条目间；[当日公告](https://openai.com/index/introducing-swe-bench-verified/)为 SWE-bench 同家族、不同评测协议。仅取良性软件验收、独立人审、测试有效性和人口统计；未打开漏洞、补丁或评测 scaffold 执行材料。当前文章标出后次更新；[后期复审](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)只是有效性反证，不重计当窗事件。
- [DeepMind p4](https://deepmind.google/research/publications/page/4/)在 08-07 至 08-20/21 邻近文献段命中 [08-13 CCT](https://deepmind.google/research/publications/78755/)；[ACL 主会](https://2024.aclweb.org/) 08-12–14 只用于触发定点检查，[CCT DOI](https://aclanthology.org/2024.acl-short.49/)与作者页同稿、无日级新版本证据；[UCL DOI 原件](https://discovery.ucl.ac.uk/id/eprint/10197494/)也是同稿。另查 [Google Research 归档](https://research.google/blog/2024/08/) 08-09 HALVA 至 08-16 音乐推荐夹口。同期科学应用不作为模型系统条目。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml)按日查 08-09 Audio 与 08-29 VL；[Kimi 公告](https://platform.kimi.com/blog/posts/changelog)原 H2 为 07-31、08-28；[DeepSeek 更新](https://api-docs.deepseek.com/updates/)有 08-02 Context Caching，配作者仓与目标日期/主题搜索。FAIR p13、Anthropic Research/News、Z.ai 首查 Research 与 release、文心首查技术博客、MiniMax 两语和作者入口按[日报 §2](../../14/README.md#2-来源覆盖)各自保留边界或缺口，而不是由搜索首页推零。
- Seed [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)：英 `0/20/40` 子项 19/18/10（总数字段 52，末尾 token 空），中文 `0/20/40` 子项空；技术博客 `article_type=2` 英 `0/20` 分别 2/0、中文 `0/20/40` 为 2/0/0，末页 token 空不意味着历史覆盖完整。已见同主题论文没有证成目标日新稿，保留缺项而不更名为零。
- 按需范围只做实际材料和具名时点：ACL 连到具名版本；MLCommons 两项在 08-28；不扫 Weekly，混元及不可分割内容、指定暂停 OpenReview 和替代路径均未恢复。AI for Science（包括 `2408.06292`）只记暂停排除，不转入通用 Agent。

## 当日归属与入选入口

| 家族组 | 原榜位置或作者日期（各序号为该榜 `#item...`） |
| --- | --- |
| 评测、策略与模型 | SWE-bench Verified（RSS）、CCT（DeepMind）；05284 #26，05334 #43，05337 #45，05391 #71，05506 #133，05541 #147，05873 #300，06266 #481，06318 #507，06327 #510。06327 另由[作者原仓新闻](https://github.com/THUDM/AgentBench/blob/main/README.md)标 2024.08.13，不重计。 |
| 服务、检索与硬件 | 05235 #8、05499 #129、05524 #142、05636 #188、05646 #191、05962 #346、06003 #364、06333 #514。06333 的 ACL DOI 出版字段为月级，未拿 08-11–16 会议时间当首日。 |
| 多模态、生成和具身 | 05710 #221、06070 #399、06072 #401、06246 #471、06316 #506。CogVideoX 方法正文与 [08-06 的 2B／3D VAE 工件、08-27 的 5B 工件](https://github.com/zai-org/CogVideo)分开；[08-13 作者卡 commit](https://huggingface.co/zai-org/CogVideoX-2b/commit/a4101b308a6a5613e240351f064d628e60324e4b)更新论文链接，不是新发权重。 |
| 实质修订 | 2309.17012v2 #653，2310.06839v2 #656，2311.09755v2 #671，2312.10794v4 #689，2401.13660v3 #699，2402.01528v3 #707，2402.07116v2 #715。与紧邻旧版定点比对，只审新增证据，不以新版的日期取代家族首版。 |

## 具名排除和代表性反证

- 范围先决：`2408.05233` (#7) 是把 Agent 套入充电行为模拟，`2408.05314` (#34) 是通用 FPGA 模型资源估计，没有该窗针对 LLM 执行图的约束实证；医疗、材料、EEG 的输入域变化不是本项目机制。射程仅及已发现主题，强风险标题不展开攻击步骤或评估示例。
- `2408.05344` (#48) 的 Cody 活动和产品观察强调在线/离线、上下文质量，但没有可分离的同条件模型系统增量；`2408.05517` (#139) 的 SWIFT 统一接入和支持数量不等执行语义改变，ToolBench 的训练数据不同不能归因为框架机制。保留已有能力对接，不以本次条目再推断生产能力。
- `2408.05568` (#160) 的 metacognitive 概念不等操作定义及新的可靠性证明。`2408.05781` (#260) 的 DreamerV3+CURL 在控制任务上联合加已有对比与像素重建，§3–5 未将哪一个独立改变 latent dynamics/反事实 rollout 做成证据；`2408.06273` (#484) 的调配多语训练和检查点是可用工件，但不同既有家族基线不分离数据混比、预训练和能力差异。未按机构名排除，也未为字段未披露的小增量建无限回溯。
- 初筛改判：`2408.05524` §4.3 证成索引新版本影响后续查询；`2408.05541` §5 RQ4–5 有课程初筛与 DPP 条件对照；`2408.05873` §3–4 把可区分性、校准和有用性分证。保留作为 5–6 分局部例，不把它们推成通用保证。[MambaByte v3](https://arxiv.org/html/2401.13660v3) 在精确表格对读后由会稿改判重要修订：改变 1.03B 子词模型的长训练基线，并解释近似同计算对照；不是 COLM 首发。
- [Infini-attention v2](https://arxiv.org/html/2404.07143v2) vs v1：补背景/实施段，原实验表逐项不变，不将背景改写变成新结论。[TTT v2](https://arxiv.org/html/2407.04620v2) vs v1：相关工作/图注，不新增主要实验面板。[MoMa v3](https://arxiv.org/abs/2407.21770v3)：原榜说明修拼写，非模型路径变化。
- [Synthetic Data v2](https://arxiv.org/html/2404.07503v2) vs v1：会稿版压缩、重排并汇总已有实践，未依据新增结果推新机制。[Judging the Judges v2](https://arxiv.org/html/2406.07791v2) vs v1：位置偏差归类措辞调整，原作者所测表格相同。[On the Generalization of Preference Learning with DPO v2](https://arxiv.org/html/2408.03459v2) vs v1：结果标题/面板未出现对已知泛化边界的新反证。[CodexGraph v2](https://arxiv.org/html/2408.03910v2) vs v1：仅比主表和安全的评价说明，未见性能单元新增；不读漏洞样本或可运行工作流。
- 后期版本的勘误/撤回不是本榜的新事件。Q-Bench+ 的 overlap 信号保留在候选分析，仅将 v2 具体 evaluator 对照收录。其他新增题摘的当日精确稿未见影响采用命题的官方撤回；不以未发现标记宣布整个机构所有版本都不存在问题。

作者按初筛前置校准收窄准入，用标准审阅和实质修订复核区分实际深度；本文件不是独立复核者通过声明。
