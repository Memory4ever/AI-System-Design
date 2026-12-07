# Daily Research — 2025-07-28

**规范：** V3
**窗口：** 2025-07-27 ～ 2025-07-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T21:12:49+08:00

## 1. 结论

本窗是北京时间 07-27 自然日，不按实际运行时间平移。两侧 arXiv 历史原榜与具名正控把公告夹在 07-25 和 07-28；这不意味着机构、项目与会议当天无公开事件。

两个家族通过独立验收。TRL 当天合入 GSPO 式序列 ratio，改变裁剪指标的统计对象和可用 loss 路径，不是 Qwen 论文首发；Ch33 实际正文通过独立写后复核。MegatronApp 只新增有限工程读数，通信窗口、每卡效率与整轮成本不能互代，后两项有数值不一致或配置缺失，因此仅报告。来源缺片和原件限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research [前档](https://web.archive.org/web/20250723205638id_/https://openai.com/research/index/)、[后档](https://web.archive.org/web/20250729225730id_/https://openai.com/research/index/)首屏有相同近邻；[RSS](https://openai.com/news/rss.xml)临窗 07-24 案例与 07-29 Study Mode。覆盖限索引可见切片及 RSS。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research 07-27 原档](https://web.archive.org/web/20250727003256id_/https://www.anthropic.com/research)及 07-29 回放都是部门框架；[News 07-29](https://web.archive.org/web/20250729015058id_/https://www.anthropic.com/news)与 07-27 回放相同近邻卡，最新具日期项 07-24。 | 受阻 | 缺当期 Research 动态卡；News 部分已核。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2025/07/)跨 07-24、28、29；[DeepMind 七月卡](https://deepmind.google/blog/page/6/)和[前档](https://web.archive.org/web/20250725085209id_/https://deepmind.google/discover/blog/)补 Blog；[Pubs 晚档](https://web.archive.org/web/20250729110403id_/https://research.google/pubs/)仅首屏与具名早稿。 | 受阻 | 缺 DeepMind Publications 近窗及 Google Pubs 可按公开日的完整相关段。 |
| SRC-META-AI | [Blog 07-29 回放](https://web.archive.org/web/20250729173540id_/https://ai.meta.com/blog/)核 Llama 与 V-JEPA 等可见卡；[Research 08-02](https://web.archive.org/web/20250802235858id_/https://ai.meta.com/research/)只列精选。 | 受阻 | 不能由两片恢复 07-27 FAIR 相关论文/资料目录。 |
| SRC-QWEN | [RSS](https://qwenlm.github.io/blog/index.xml)唯一窗内条目 [GSPO](https://qwenlm.github.io/blog/gspo/) 07-27 15:00 BJT；比对 [arXiv v1](https://arxiv.org/html/2507.18071v1)和 07-25 原榜，同核心而无新增对照。Wan2.2 作者仓标 07-28，HF 创建不当公开。 | 已检查 | 无 |
| SRC-DEEPSEEK | [历史主页 07-26](https://web.archive.org/web/20250726121944id_/https://www.deepseek.com/)与[07-28](https://web.archive.org/web/20250728003046id_/https://www.deepseek.com/)同指 R1 更新；[官方日志](https://api-docs.deepseek.com/updates/)临窗模型为 05-28 R1 和 08-21 V3.1。 | 已检查 | 无 |
| SRC-MOONSHOT | [平台日志](https://platform.kimi.com/blog/posts/changelog)从 07-11 K2、07-17 Playground 到 07-30 流式更新；[K2 07-22 作者正文](https://raw.githubusercontent.com/MoonshotAI/Kimi-K2/776a8c9/tech_report.pdf)与 07-29 arXiv/仓更新分开。 | 受阻 | 平台 Blog 目标日历史列表未恢复；具名论文日期不受影响。 |
| SRC-TENCENT-HUNYUAN | 按现行停止指令，官方 Research「全部」及任何替代路径都不访问。 | 受阻 | 缺授权可引用的本窗 Research 材料。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)当期原档缺失；[GLM-4.5 作者仓](https://github.com/zai-org/GLM-4.5)和[作者卡历史](https://huggingface.co/zai-org/GLM-4.5/commits/main)支持 07-28 发布，不从仓创建推早。 | 受阻 | 缺本窗 Research 相关目录。 |
| SRC-BYTEDANCE-SEED | [07-11 Research 原档](https://web.archive.org/web/20250711043953id_/https://seed.bytedance.com/en/research)、[08-17 论文目录](https://web.archive.org/web/20250817203449id_/https://seed.bytedance.com/en/public_papers)，复查 07-22 GR-3、07-24 LiveInterpret 和 07-31 Diffusion。 | 受阻 | 目录夹得过宽，缺本窗近段；不把具名项目代替所有发布。 |
| SRC-BAIDU-ERNIE | [Blog 06-30 原档](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)、[ERNIE Release](https://github.com/PaddlePaddle/ERNIE/releases)与 [develop 限时历史](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2025-07-25&until=2025-07-29)；07-25 XPU 至 07-28 async A2A 合入之间无主支项。 | 受阻 | Blog 缺晚侧；不是仓历史受阻。 |
| SRC-XIAOMI-MIMO | [主站](https://mimo.xiaomi.com/)最近原档在 12 月；MiMo / MiMo-VL 07-25～29 的具名主支与 README 新闻已查。 | 受阻 | 缺目标日 Paper/Blog，非主支证据缺失。 |
| SRC-MINIMAX | 英/中 Blog 与 Agent Tech Blog 原档均到 2026；[M1 部署](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai) 07-23、[演讲回顾](https://www.minimax.io/news/minimax-ceo-keynote-at-waic-2025-everyones-ai) 07-30，仅为近邻代证。 | 受阻 | 缺模型技术和 Agent 技术史的当日段。 |
| SRC-ARXIV | [当期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)、[07-25 原榜](https://web.archive.org/web/20250727120939id_/https://arxiv.org/list/cs/new)、[07-28 原榜](https://web.archive.org/web/20250728120228id_/https://arxiv.org/list/cs/new)，三栏目完整；使用 GSPO、HairCUP 精确 v1 和 DOI 联合正控。 | 已检查 | 无本窗公告；未用 Catchup 或邻榜逐项代本窗。 |
| 表外：[ACL Anthology](https://groups.google.com/g/acl-anthology/c/D6JLayDkpHY) | 核主会/Findings 和工作坊已上线的两条原帖及 CORAL 身份；07-27 教程开幕不是批次发布。 | 已检查 | 无本窗具名新批次；不宣称已审全会正文。 |
| 表外：[Hugging Face TRL](https://github.com/huggingface/trl/pull/3775/files) | 只核 #3775 的 merge、配置、ratio 与 mask、兼容保护、日志和新单测；不扩扫 TRL 历史。 | 已检查 | 精确实现可用；性能数据为 Not Disclosed。 |
| 表外：[上海期智研究院与算秩未来](https://github.com/OpenSQZ/MegatronApp) | 07-27 署名发布稿及三张相关图、07-26 精确仓 PDF 的核心段、arXiv 日期与近窗相关 PR；不重收源论文。 | 已检查 | 局部度量可读；整轮数值及归因限制见 §4–5。 |
| 表外：[SenseTime](https://event.sensetime.com/cn) | 07-27 大模型论坛；核 V6.5、悟能两份作者回顾的核心段，均未形成可核的新增设计判断。 | 已检查 | 活动/回顾分记，不扩扫展商。 |
| 表外：[AgiBot](https://genie-envisioner.github.io/) | 只核 Genie Envisioner 07-27 现场线索与后续项目、报告、仓身份。 | 受阻 | 缺同日可定年的作者原件，不能拿 08 月稿补当时的主张与可用性。 |
| 补检：[Hugging Face Papers 日期入口](https://huggingface.co/papers/date/2025-07-27) | 指定日实重定向至 07-25。 | 检索受限 | 未用于发现计数或日期证据。 |

实际查询、去重、跨窗边界、替代原件和其他 WAIC 排除见[来源记录](../_sources/daily-20250728/SOURCES.md)。未扫每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TRL #3775：GSPO 式 sequence ratio 主线合入](https://github.com/huggingface/trl/pull/3775/files) | 2025-07-27 | 从逐 token ratio 扩为 mask 后的序列级 ratio，同时切换裁剪统计口径、引入 Liger 兼容边界；2 + 2 + 1 = 5 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#dapo-之后各分支继续修改不同约束)，实际写后通过 |
| [MegatronApp：联合作者的工程发布文章](https://www.infoq.cn/article/Rhi9BEBzoNEJte8o6x6X) | 2025-07-27 | 为既有拆分/调度设计补有限工作点：通信窗口对照与单卡读数需要按各自分母验收，不可作为净训速/降本；2 + 2 + 1 = 5 | 深入完成 | 仅报告：实测不足以改变 [TRAIN-PIPELINE-PARALLEL / Ch38](../../../../books/part-04-training-system/38-pipeline-parallel.md#工程验证) 已有取舍 |

## 4. 证据与知识整合

### [TRL #3775：GSPO 式 sequence ratio 主线合入](https://github.com/huggingface/trl/pull/3775/files)

[原字段](../_sources/daily-20250728/TRL_3775_FIELDS.json)的 `merged_at=2025-07-27T12:14:30Z`（北京 20:14:30），主支 `main`，精确 [merge](https://github.com/huggingface/trl/commit/03034317d0be0c259c315f5ffad71be138c17d2c)。PR 创建、Qwen v1 公告均更早，后续 v0.20.0 release 也不归本窗。合入保留默认 `token`；`sequence` 仅对有效 completion 的 current–old logp 按 mask 求平均，再指数化为每回答一个 ratio，之后用原 advantage 与双侧裁剪。几何均值不是 joint ratio，不改变 reward 路由；现有 GRPO/BNPO/DR-GRPO 外层归约与可选 KL 仍是独立选择。

同名 clip 指标在常规多 token 情况从有效 token 口径变为回答等权本地均值；`*_mean` 再平均各 rank 的局部比例，`low_min/high_max` 则取极值。精确版按张量宽度进入 `x.mean()`，因此 `T=1` 也走该分支，sequence 的回答本地均值不按 mask 剔除全空行；不能把这些数直接和旧全局按 token 的比率比较。该实现明确拒绝 Liger loss + sequence，故兼容变化按合同定点深入。单测用 tiny Qwen2.5、学习 reward、batch 3、每 prompt 3 个生成、completion 最多 8、`num_iterations=2`，只断言 `train_loss` 存在及参数变化，不表示整次训练仅更新两次，也不覆盖 EOS/mask、rank 分母或 Liger 路径。模型级效率、完整硬件、精度和端到端成本未披露，未运行训练。Ch33 `SF-2025-TRL-3775` 实际正文与邻段独立回读通过，只采用指标分母与执行路径边界。

### [MegatronApp：联合作者的工程发布文章](https://www.infoq.cn/article/Rhi9BEBzoNEJte8o6x6X)

原稿署名算秩未来/上海期智研究院，标 07-27 北京。其事件是技术文章披露工程读数；[07-26 #13](https://github.com/OpenSQZ/MegatronApp/pull/13) 已合入对应[仓 PDF](https://raw.githubusercontent.com/OpenSQZ/MegatronApp/4e67607493c2dc3a7769bddb5a686f84d863e227/MegatronApp.pdf)，与 [arXiv v1](https://arxiv.org/html/2507.19845v1) §4–5 具相同核心（F/B virtual/physical rank、协调器、DPP 微批/分块遍历及异步 P2P），后者为 07-29 公告。未以 hash 不同断言机制改变，未把提交/PDF 制作时间写作第一公开时刻。[#18](https://github.com/OpenSQZ/MegatronApp/pull/18) 07-27 提交 demo PR、07-28 才合入，非 07-27 新调度机制；#14/#15 的可见主线合入也在 07-28。

原设计在静态 1F1B 方便守依赖的前提下改变两个对象：DPP 深度优先促早释放 activation，广度优先尝试提前 DP 同步、延后一部分边界消费，并以共享内存/RDMA 异步 P2P 配合；FBD 把前后向分到不同资源并协调通信 readiness，不等于跳过通信或同步。原文 [DPP 图](https://static001.geekbang.org/infoq/59/596f061a1d33091ef7e1a107eeeb8180.gif)在 8 卡节点、200G IB 下相对 Megatron-LM 报 PP send / DP reduce 窗口 2.6×/2.4×，不是 step speedup 或带宽节省。同一对比同时改变调度和通信栈，又未披露 model、GPU 型号、精度、序列长、微批/拓扑、重复次数及测试窗口的时间单位（Not Disclosed），不能隔离收益、映射生产 SLO 或断言现网 NCCL 通用劣势。

定点读[FBD 图](https://static001.geekbang.org/infoq/46/46c462d3f86912cdb350abf5f209f0e9.gif)及[汇总图](https://static001.geekbang.org/infoq/39/39d2a4f0dbf7aaa08387bf8fe09be7eb.gif)：正文标作 Llama-3 13B 的单卡工作点，柱值 0.94→1.15 相对于基线约 +22.3%，不是标注 +18.7%；汇总图写降本 25%，引言写 23%。口径未公开，不自行纠数字，不把未披露硬件/精度/任务级训练质量和总体 GPU 时省掉；调度和通信新增的队列/内存、协调等待与跨资源搬运也必须计入。作者未复现项目。若决策是调 PP/DP overlap，可以把窗口读数作为待实测的局部方向；若决策是部署或宣称训练净省，则原稿不足。Ch38 已要求分开量通信、驻留、空转和整步，不为该单个工作点改书。

MegaScan 方面，早期[仓内 README](https://raw.githubusercontent.com/OpenSQZ/MegatronApp/4e67607493c2dc3a7769bddb5a686f84d863e227/README.md)报约 10% 开销，文章称低于 1.3%。两者未证配置一致，不采通用低开销保证。

## 5. 缺口与下一步

- **本窗终态保留项**如下，不用于正面证据、Books 或无遗漏断言；仅按列出的条件定点重开。MegatronApp 的 MegaScan 开销一并等待同配置、同分母对照。
- **外部保留，历史目录：** Anthropic Research 卡、DeepMind Publications/Google Pubs 逐日段、Meta FAIR 论文段、Kimi 平台 Blog、智谱 Research、Seed 相关论文/技术博客、ERNIE 中文 Blog、MiMo Paper/Blog、MiniMax 模型与 Agent Tech Blog 的精确缺片及已经读到的端点见 [§2](#2-来源覆盖)和[入口记录](../_sources/daily-20250728/SOURCES.md#每日机构源)。各项只在获得覆盖该日的原站目录/时区可判的官方版本导出，或带日期的同一作者具体事件时重开受影响部分；不拿首页或搜索空白支持无遗漏。腾讯混元仅在主会话解除停止且有授权可访问入口，或直接交付可引用原件时重开，不试绕行。
- **外部保留，Genie Envisioner：** [07-27 事件线索](https://www.stcn.com/article/detail/2763400.html)与后续 [作者报告](https://arxiv.org/abs/2508.05635v1)的公开角色不同；缺同日可定年的技术讲稿、演示记录或发布 artifact，无法核对本窗实际披露的动作/评价边界。取得该原件只重开这一家族，不把后稿作为本窗积极证据或 Books 依据。
- **外部保留，MegatronApp 数值：** 若取得精确基线、同工作量测量表、费用分母及作者纠错，复核 [FBD 图](https://static001.geekbang.org/infoq/46/46c462d3f86912cdb350abf5f209f0e9.gif)和[汇总图](https://static001.geekbang.org/infoq/39/39d2a4f0dbf7aaa08387bf8fe09be7eb.gif)与正文差异。当前不采用 18.7% 或整轮降本数字，不据此写 Books。

窗外线索另列：GSPO v1 的 arXiv 公告 07-25；Wan2.2、GLM-4.5 作者发布 07-28；Kimi K2 和 MegatronApp 的 arXiv 公告均 07-29，另各有较早的仓原件。ACL 批次上线早于开幕。这些不迁移既有候选，不阻塞本窗。

## 6. 复核

复核者：主会话（首批校准）；Nash（独立证据、Books 写后及日级复核）。

结论：通过

在 GSPO、TRL、两侧 CS 榜与 ACL 的[首批准入校准](../_sources/daily-20250728/CALIBRATION.md#首批独立校准回执)基础上，Nash 独立核两家族、TRL 的实际 Books 段落、MegatronApp 三图与早 README 反证，并修正裁剪统计、单测与开销表述。复取两侧 CS 原榜，抽查 Anthropic、Seed、ERNIE、MiMo 四个机构停止点及 GSPO、MagicGUI、SenseNova 两项、CORAL 的排除；安全和纠错只作日期、防护与归属判断。未把抽检当全量，保留已注明的历史缺片。最终 V3、本地引用、变更范围与空白检查不替代语义验收。
