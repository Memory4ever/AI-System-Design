# 2026-W42：来源、取舍与复核停点

本周按北京时间 2026-10-11～17 重建。作者 `/root/w42_rebuild`；此文件记录过程，不代替独立结论。

1. 窗口与原档：本地 main/origin/main 为 `ff41ca4`，origin 公开远端 PR 头 `6c7e00f`、`a098f2c` 的对象均在本机；各自 `git ls-tree` 与按路径 `git log` 无 W42 档案，当前索引与工作树开跑前亦无。能读的 Codex capture/checkpoint 和 stash 顶树无此路径；一条本地内部快照缺 Git 树对象，不能外推为不存在于任意内部/外部备份。没有找到可保留日期或另列旧窗口的 W42 原稿。
2. 七份 Daily 窗口、完成与非作者验收已核；现有 §3 共 203 行（179 行 arXiv、24 行官方其他事件），基 ID 为 179 个，另三次链接是同一行中已有版本或交叉出处，不重复计。此数是日级行数，不是已接受的周级独立贡献数。腾讯混元全源本轮停止，不打开、不重试、不绕行、不委派；仅现有日报仍原样存续，不能用它向本次授予新覆盖结论。
3. 启动后先执行 29 个周级来源的窗口/停止范围检查；按需仅具名触发。到期来源、周级候选及两个窗外身份的检查见下。保持逐日 Daily 原结论，不重扫每日源或无差别重读。报告状态只有独立复核和必要处理完成后才可写为完成。

## 初批准入校准

`/root` 已对 EverOS、Transformers、FlashInfer 的具体新增命题，以及 Pi API 作为代表性排除作首批校准：版本工程只保实际键/时序/派发约束，不从可部署推隔离、数值、性能或全版本保证。Ai2 HiRO-ACEv2 按 ROADMAP 暂缓领域排除。随后确认 MJev-Spatial 与 Daily 合并、MASS 不变更首公开日。Prime 个案最多保可复用且有具体协议的 5 分命题，不能归因或把集群用量当生产收益；Beam 须按不同披露日期拆事件。此处不是全报告独立复核通过。

## 日级归并与补查停止点

| Daily 日期 | 实际 BJT 窗口 | §3 记录行（arXiv / 其他） |
| --- | --- | --- |
| [10-12](../../../10/12/README.md) | 10-11 | 0 / 2 |
| [10-13](../../../10/13/README.md) | 10-12 | 54 / 6 |
| [10-14](../../../10/14/README.md) | 10-13 | 0 / 6 |
| [10-15](../../../10/15/README.md) | 10-14 | 15 / 9 |
| [10-16](../../../10/16/README.md) | 10-15 | 22 / 0 |
| [10-17](../../../10/17/README.md) | 10-16 | 88 / 1 |
| [10-18](../../../10/18/README.md) | 10-17 | 0 / 0 |

正文表 179 个 arXiv 行经提取 ID 去掉 `vN` 后没有跨日基 ID 重复；三个在同一行出现的附加 arXiv 链接为 `18695`、`18697`、`18809`，不加计。D2R 已包含其中。24 行非 arXiv 记录按 Qwen Code 6、既有 UniRL 6、MiMo-Code 3、Kimi Code 3、其余 6 归档索引；此处为阅览归组，不把不同 PR、release、技术报告或复合行机械去重成同一事件，原日期、评分、关闭/暂缓和 Books 身份仍以日报为准。没有对停止的来源访问链路执行任何补查。

实际补查只以官方目标为主：Google 用 `site:research.google/pubs October 11 12 13 14 15 16 17 2026 Google Research language models training serving multimodal agent published`，首屏只恢复 Blog 的十月日期档，不证明 Papers 已搜尽；Meta 用 `site:ai.meta.com/research October 11 12 13 14 15 16 17 2026 Meta FAIR language model systems multimodal`，首屏发现 Muse Wonder，不将生产/榜单成绩当受控机制；Qwen 用具名 `qwen3_next` 和 `7a9090115ee193ce6a7f7195271d96dd93` 做一次限定官方域/日期检索，无有效正文，不再重复此前动态恢复方法。MiMo 用末日报同目录逐项可读原件做定点交叉核对，不将单日日期索引变成所有先前动态内容的保证。D2R 按精确同版恢复，不重跑 arXiv 分类。

## 精确事件与停止规则

- GitHub 的版本检查读 `/repos/<owner>/<repo>/releases?per_page=30` 第一页的 `published_at`，以 UTC 加 8 小时判断 BJT。完整返回不足 30 则看末项或空列表，返回达 30 时第 1 页已跨下界；版本的排序不是提交日期，不能用 tag 名替换发布日期。只从窗内 release 的正文、组块及被指向必要原件看具体机制，不扫普通 PR 全集。后续逐 PR 的 REST 请求遇 403，停止该入口，不将无返回当“无变化”。
- [EverOS release 列表](https://api.github.com/repos/EverMind-AI/EverOS/releases?per_page=30) 26 项：`v1.4.2rc1 2026-10-14T09:26:52Z`、`v1.4.2 2026-10-14T13:49:58Z`，下一旧版 `v1.4.1 09-24`。rc1 只给预览与 tag changelog，不重复计分。[精确 changelog](https://github.com/EverMind-AI/EverOS/blob/v1.4.2/CHANGELOG.md#142---2026-10-14) 可公开复查迁移、soak、并发边界。
- [Megatron-LM releases](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=30) 30 项：`26.09-alpha.rc3 2026-10-13T08:10:56Z`、`26.09-lambda.rc1 2026-10-13T11:34:47Z`，前界 alpha.rc2 为 `10-08T17:51:58Z`。发布页正文空时保留 tag 的精确提交与 diff，而不把空正文等同无代码：alpha.rc3 `97e8f99` 为移植，lambda.rc1 `af410c1` 为本版受限 RoPE+量化融合，后者分型资格/回退见正文处置。
- [FlashInfer releases](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=30) 30 项：`v0.7.2rc3 2026-10-13T07:53:27Z`、`v0.7.2 2026-10-15T20:36:26Z`（BJT **10-16**，项目站日历标题为 10-15），前界 v0.7.1 `10-09T20:00:11Z`（BJT 10-10）。rc3 为 allocator 检计与 graph replay 生成器测试改变；稳定版定位 Highlights 的 auto 派发与 determinism，未做第三方 benchmark。PR HTML 超时/标签源码页 503，不冒称已读实际 diff；稳定版官方技术说明本身足以采用窄发布契约，不足以采用底层性能或确定性保证。
- [Transformers releases](https://api.github.com/repos/huggingface/transformers/releases?per_page=30) 30 项：`v5.20.0 2026-10-15T18:05:36Z`（BJT **10-16**）、`v5.20.1 2026-10-16T13:02:29Z`，前界 v5.19.0 `10-06T16:39:23Z`。两个稳定版属同家族；v5.20.1 的模型接线与旧 torch 加载兼容不能冒充另一个 cache 修复。v5.20.0 §Parallelization/Cache/Kernels/Breaking changes 读到具名实际说明；本次可靠性贡献聚焦 offloaded-cache ordering，不把其他分布式迁移与公开模型重复算为新家族。
- [Mind Lab](https://www.mindlab.im/publications) 10-16 条目精确 ID `2610.22276v1` 已在 [Daily 10-17](../../../10/17/README.md#4-证据与知识整合) 按 10-16 接受及整合，机构目录与 arXiv/HF 卡不重复计。
- [Sakana MASS 10-12 说明](https://sakana.ai/mass/) 的论文同核心 [arXiv 2610.12176v1](https://arxiv.org/abs/2610.12176)：唯一 v1 提交 Thu 2026-10-08 15:44:02 UTC，早于当天 14:00 EDT；按 [arXiv 官方公告与发号合同](https://info.arxiv.org/help/availability.html) 最早 Thu 20:00 EDT = **10-09 08:00 BJT**，[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2610.12176) 为 `client=arxiv.content`、`state=findable`，`registered=2026-10-09T03:04:10.000Z` = **10-09 11:04:10 BJT**。最早界、登记支持的最晚界落同一日；联合约束不是实际开放时刻。10-12 博客不构成独立新机制。日报 10-10 有限检索未见该身份已处理；只列 10-09 真正归属的补查线索，不称已审重复，不改旧报。

## 复核回执入口

最终复核的范围、身份、问题及处理结果见[正文 §6](../README.md#6-复核)。本文件的作者笔记不代替独立结论。完整 Beam Model Technical Report 与 10 月 Safety Technical Report 是不同披露，前者的机制不得倒灌；刊载日期和后续归属在正文记录。

## 日级缺口恢复：Dream to Remember

[同一官方精确 v1 PDF](https://arxiv.org/pdf/2610.13816v1) 过网页分析入口报 16,906,920 bytes 超限制。确认无来源停止指令后，直接以有超时上限的请求流式读取同一文件，并以本机捆绑 `pypdf` 从内存解析；正式读取 16,906,920 bytes / 31 页，SHA-256 `9efd28116d1f9c86f4d19c314b181c81a369aab2281148c022eb3b5851f38496`。实际解析页 1–10；采用只限 §3.2–4.4 / Table 2、Fig. 3 与 §5 实机边界，不宣称审阅全部附录或运行作者实验。复用 [10-13 Daily](../../../10/13/README.md) 的唯一身份、10-12 BJT 日期和原评分；不搬移、不重加候选家族、不修改日报。Ch25 具体差额与独立写后回执由正文记录。

| 采用命题 | PDF 页码与原证含义 |
| --- | --- |
| 冻结动作生成 policy 不冻结 steering；旧任务 anchor 是所访状态上的 noise policy KL | 页 4 图 2 / §3.2，页 5 方程 3–5 / §3.3–3.4：历史适配以之前的模块为参照，未适配技能以未引导先验为参照。以前一阶段固定 reference 的访问状态提供无奖励复练；更新只有当前 steering。图 2c 区分两种使用角色。 |
| 同一 A2World 只因支持证据而取得窄用途，不等能学新任务 | 页 6 §4.1：π0 和 A2World 见过四个常规 suite，没见 LIBERO-90，后者的新任务由相同 interaction budget 的环境 SAC 学习。页 8–9 §4.4：同一批真实示范的想象回放与真实示范用同 BC recipe，LIBERO-90 为 19.6% 对 74.9%，四套已见任务只差几个点。该测试是模型支持的行为克隆代理，不是 imagined-RL vs 真实-RL 的受控因果比较。 |
| 旧任务 replay 对状态支持有要求，不能靠标签或首帧免验 | 页 8 Table 2 / Fig. 3 与页 9 §4.4：当前任务观察配旧指令、只对保存首帧施 KL、真实存储轨迹 replay、重生轨迹的对照；真实 replay 接近，8 个需已知 task identity 的独立模块更强。局部省存储不免初始观察、生成计算、真实新任务与验证成本。 |
| 实机只支撑一组有限分布 | 页 9 §5 / Fig. 4：单台 Franka，三项桌面顺序任务，每阶段每项 20 回合、固定初始化；训练在另一个同机器 play data 训练的 RSSM 中，不是拿 LIBERO 的 coarse A2World 得到实机验证。 |

落点比较：Ch25「Continual World Model 要逐组件审计 Forgetting」已区分 actor 遗忘、预测器保留及真实 replay 回退；Ch25「转移准确率不等于规划可用性」已有 planner-induced 分布但没有复练用途；Ch26「Continual VLA 的 Adapter Timescale 与 Replay Frontier 属于 Policy Identity」已有何时需 replay、何时可保单适配器和旧技能独立评价，但没有同一 transition predictor 按两个训练用途分别资格验收。最小差额是一条 Ch25 资格边界，不再写一份 VLA 适配法。

拟落 Ch25 的普通正文（非已写）：同一个世界模型可以只够复练旧技能，不够承担新任务的优化环境。新任务优化会探索模型误差和奖励代理共同选择的状态；旧任务复练则从少量已知初始观测重生 reference 会访问的状态，只要求这些状态足以约束当前 steering 对历史策略的偏离。D2R 在有限 LIBERO 场景支持这条分工；真实与想象示教的克隆差距只是用途诊断，不是一条普遍精度门槛。模拟支持不足时让新任务学习回到环境，旧技能也须独立闭环验收；连旧状态支持都不足时保留真实 replay 或分任务模块。保存首帧与复练算力不免费，生成状态不替代真实观测。
