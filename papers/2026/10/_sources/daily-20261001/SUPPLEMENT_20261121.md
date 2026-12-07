# 2026-10-01 Daily：北京时间 09-30 增量检查

补查于 2026-11-21 发起，2026-11-22 继续。原 [21 家族、窗口与审阅](baseline-before-supplement-20261121.md)保留；跨相邻日报只核精确家族与有名日期线索。不是 Weekly 或 Live，也不打开 AI for Science 材料。混元依先前停止指令，本次没有访问任何入口、替代入口或镜像，不由旧抓取推出补充窗零结果。

## 机构与版本

- [OpenAI 原 RSS](https://openai.com/news/rss.xml)按北京时间 09-30 对应的 UTC 区间核精确条目；[GPT-6.1 Sol](https://openai.com/index/introducing-gpt-6-1-sol/) 的 `pubDate=Tue, 29 Sep 2026 17:00:00 GMT` 即 09-30 01:00。[09-30 日报旧 G1](../../../09/30/README.md#5-缺口与下一步)只记录日期不明、未收；其当前补窗为 09-29 北京日。不能以文章和 [System Card addendum](https://deploymentsafety.openai.com/gpt-6-1-sol) 的 Sep 29 展示日把同一模型移到另一日报。原入选的 distillation 披露仍属同一事件，只保留隔离、消费授权与独立发布关卡的防御性判断；原小企业培训说明仍关闭。三项是官方 RSS 当日命中，不是三项新候选。
- GPT-6.1 Sol：可比较的发布增量是 **已开放渠道与输入复用费率** 同时出现，而非只更换榜单领先者。发布说明的 `gpt-6.1-sol` 与 ChatGPT Work/Codex 合资格计划是当时提供面；普通 Chat 和随后才提供的 Ultrafast 不能算当刻已开放。发布 API 每百万普通输入/缓存输入/输出 token 分别为 2、0.10、10 美元，缓存单价不是总任务费；缓存命中、输出预算、真实 agent harness 与同质量比较仍须单独量。Card §1–2 说明沿用 Astra 护栏和训练/数据类别，不披露新的模型机制；§3.1.1、发布页安全小节和附注区分挑选的高难案例、最大推理档下搜索失败披露代理、以及一般真实流量。新 Sol 披露失败的作者数字 2.1% vs 原 Sol 4.9%（Astra 1.5%）只支持该压力试验；task 数量、跨运行区间以及生产硬件、并发、SLO 未披露或不是该项测量，不推出线上频率、所有场景更安全或可削弱阶段性门禁。仅报告版本事实；不改架构。
- Google [Research RSS](https://research.google/blog/rss/)原 `pubDate=Tue, 29 Sep 2026 18:38:27 +0000`，09-30 02:38 北京日；[Diffusion Controller Blog](https://research.google/blog/how-diffusion-controller-unifies-and-simplifies-ai-image-generation/) 的反向轨迹控制、散度代价、PPO/RWL、冻结底座加可读中间量的 side adapter 和 Stable Diffusion v1.4 对照见所链 [2603.06981v1 早期原件](https://arxiv.org/abs/2603.06981v1)。只核机制与协议重合即止；没有新核心正文或重要修订，不把“灰盒可读中间状态”写成只给最终图像的纯黑盒也可实施，不重评分。DeepMind RSS 一条目录级命中按暂缓范围关闭，未打开正文、不采用；Gemini 4 Argon 继续保留为原滚动窗事实。
- [Qwen Code nightly](https://github.com/QwenLM/qwen-code/releases/tag/v0.24.7-nightly.20260929.b906f937ec) pre-release，原页 `datetime=2026-09-29T22:29:12Z` 即北京 09-30 06:29:12。包登记 `2026-09-29T22:45:52.168Z` 不是首发布；稳定名 `0.24.7` 的 npm 登记落上一个自然日。PR/commit 创作、合并与制品发布分开：只采用该精确预发行变更及 PR 测试边界，不将每个 PR 当新首发，也不把 nightly 说明扩大为稳定发行默认行为。
- Nightly 的实质范围是 [G0 Workspace 入口 #12955](https://github.com/QwenLM/qwen-code/pull/12955)：默认关闭的 public REST/WebShell 共用准入，识别持久 Workspace 身份、固定 file-tool profile，重绑定前重验；只开放符合权限前提的**初始**文件 Turn。不把确定的提交前权限拒绝当作可重试故障；可能已经提交则保留恢复。PR 作者证据为打包真实进程双 Workspace、完成重放无第二组模型/工具 effect 和条件反例，非所有公开部署、任意后续 turn 或生产尾延迟证明。[Broker #12868](https://github.com/QwenLM/qwen-code/pull/12868)提供私有控制路径，不扩大 G0 public 权限；[附件 #12923](https://github.com/QwenLM/qwen-code/pull/12923)单请求 transport 在固定代理预算下改成有界暂存与完成后发布、旧 daemon 能力未声明时维持旧路径，其局部 413 反例来自作者代理夹具，非生产网关验收；不以普通修复和 chunk 数抬高长久评分。候选以精确预发行新接口与失败边界计一家族。
- [Kimi Code 包登记](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)本窗无命中，与原官方 release 入口的有限停止一致，不能代替整机构研究。Anthropic 原相邻顺序为 09/30→29→25；原 09/30 机器人文的北京时间实际为 10-01 00:01，已按贡献关闭。DeepSeek、Moonshot、Z.ai、ERNIE 的公开前缀显著早于两窗，按[机构原记录](INSTITUTIONS.md)复用这些有限时界，不重抓全部旧公告。Google Publications 年份排序、Qwen Research/Blog、Seed Blog、MiMo 无时标卡、MiniMax Agent 技术子目录和 Meta Blog 混排保持具名入口限制，不能把其他渠道的正结果外推为这些子入口完整覆盖。

## arXiv：目录范围、去重与风险项

读取 [2026-09-30 官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-30) 的 CL/LG/AI/CV/DC/RO/AR/PL/OS/PF/IR/MA 单页；[各类 New、Cross、Replacement 原始计数](DISCOVERY_20261121.md)包含重叠。以架构与后训练、KV、speculation、分布式执行/运行时、VLA/world model、Agent workflow/记忆及检索为题名切片；关键词只定位，读完整题摘以后才判断贡献，宽目录剩余库存不建立逐项待办。以 ID 定点查 [09-30 原日报](../../../09/30/README.md) 和原源包的同一早晨公告、再查本日原候选；已入选或已实质关闭家族不重跑。New 及真正首公开用官方 New 批次；Cross 不能单独视为首发；Replacement 只比本日对应精确版本和具体修订信号。采用论文证据一律为当日 v1，不以之后 v2–v4 的新内容修饰旧结果。

- 官方 [2609.34768](https://arxiv.org/abs/2609.34768)记录当前 v3 已撤回；[2607.12896](https://arxiv.org/abs/2607.12896)的版本记录明确标 v2 withdrawn，现有 v3 条目的 Comments 仍列撤回说明；两材料不采用。不重建撤回内容。本日报、冻结清单及 Books 当前均无两 ID 的采用链路。
- [36985 v1](https://arxiv.org/abs/2609.36985v1)的完整摘要把 entity/dynamic/relation 命名为潜因果状态，支持结构化表示与作者的任务提高，不提供足以将 latent 原因与相关­特征区分的识别条件，不能据此采用“学到原因”的长久主张。


## 精确 v1 日期

下表的首公开用 [2026-09-30 官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-30) 的对应分类 New，而非 Cross 或提交时间；`36227` 另 [定点核 stat.ML New](https://arxiv.org/catchup?subject=stat.ML&date=2026-09-30)（新条目 10/10，找到即止）。DataCite 对精确 DOI 返回 `findable`、client `arxiv.content`；登记时刻不是实际首次公开秒数。对 HeadGuard 的较早提交，不以理论最早批次推翻其直接 New；当前实际 New 与 DOI 注册一致。各首发证据用原 v1，未用后续版本替代。Phase 的 [Seed 作者卡](https://seed.bytedance.com/en/public_papers/periodic-weak-spots-phase-sensitivity-from-chunked-kv-cache-compression)曾标北京时间 09-28，所见仅摘要并指本 DOI，未证明有早于 arXiv New 的公开全文；详见[前一归属的定点原记录](../../../09/_sources/daily-20260929/SUPPLEMENT_20261121.md#来源停止点和日期权限)。

| 家族 | 主 New 分类 | DataCite registered (UTC) |
| --- | --- | --- |
| [2609.35800](https://api.datacite.org/dois/10.48550/arXiv.2609.35800) | cs.LG | `2026-09-30T03:01:54.000Z` |
| [2609.36173](https://api.datacite.org/dois/10.48550/arXiv.2609.36173) | cs.LG | `2026-09-30T03:11:17.000Z` |
| [2609.36227](https://api.datacite.org/dois/10.48550/arXiv.2609.36227) | stat.ML | `2026-09-30T03:12:39.000Z` |
| [2609.36263](https://api.datacite.org/dois/10.48550/arXiv.2609.36263) | cs.LG | `2026-09-30T03:13:34.000Z` |
| [2609.36301](https://api.datacite.org/dois/10.48550/arXiv.2609.36301) | cs.LG | `2026-09-30T03:14:33.000Z` |
| [2609.36322](https://api.datacite.org/dois/10.48550/arXiv.2609.36322) | cs.LG | `2026-09-30T03:15:05.000Z` |
| [2609.36413](https://api.datacite.org/dois/10.48550/arXiv.2609.36413) | cs.RO | `2026-09-30T03:17:24.000Z` |
| [2609.36437](https://api.datacite.org/dois/10.48550/arXiv.2609.36437) | cs.AI | `2026-09-30T03:18:00.000Z` |
| [2609.36484](https://api.datacite.org/dois/10.48550/arXiv.2609.36484) | cs.LG | `2026-09-30T03:19:12.000Z` |
| [2609.36608](https://api.datacite.org/dois/10.48550/arXiv.2609.36608) | cs.LG | `2026-09-30T03:22:22.000Z` |
| [2609.36830](https://api.datacite.org/dois/10.48550/arXiv.2609.36830) | cs.AI | `2026-09-30T03:27:40.000Z` |
| [2609.36835](https://api.datacite.org/dois/10.48550/arXiv.2609.36835) | cs.AI | `2026-09-30T03:27:47.000Z` |
| [2609.36843](https://api.datacite.org/dois/10.48550/arXiv.2609.36843) | cs.LG | `2026-09-30T03:27:57.000Z` |
| [2609.36967](https://api.datacite.org/dois/10.48550/arXiv.2609.36967) | cs.RO | `2026-09-30T03:30:43.000Z` |
| [2609.37029](https://api.datacite.org/dois/10.48550/arXiv.2609.37029) | cs.LG | `2026-09-30T03:32:05.000Z` |
| [2609.37156](https://api.datacite.org/dois/10.48550/arXiv.2609.37156) | cs.LG | `2026-09-30T03:34:54.000Z` |
| [2609.37165](https://api.datacite.org/dois/10.48550/arXiv.2609.37165) | cs.RO | `2026-09-30T03:35:06.000Z` |
| [2609.37391](https://api.datacite.org/dois/10.48550/arXiv.2609.37391) | cs.LG | `2026-09-30T03:40:07.000Z` |
| [2609.37510](https://api.datacite.org/dois/10.48550/arXiv.2609.37510) | cs.CL | `2026-09-30T03:42:46.000Z` |
| [2609.37771](https://api.datacite.org/dois/10.48550/arXiv.2609.37771) | cs.RO | `2026-09-30T03:48:38.000Z` |
| [2609.37834](https://api.datacite.org/dois/10.48550/arXiv.2609.37834) | cs.AI | `2026-09-30T03:50:02.000Z` |
| [2609.37902](https://api.datacite.org/dois/10.48550/arXiv.2609.37902) | cs.AI | `2026-09-30T03:51:33.000Z` |
| [2609.37924](https://api.datacite.org/dois/10.48550/arXiv.2609.37924) | cs.LG | `2026-09-30T03:52:02.000Z` |
| [2609.38066](https://api.datacite.org/dois/10.48550/arXiv.2609.38066) | cs.LG | `2026-09-30T03:55:12.000Z` |

已读完整题摘但限定不预入候选的代表性样本：[FlowMAS v1](https://arxiv.org/abs/2609.37151v1)的结构生成、探索和结构/通信评分组合支撑局部基准比较，但对放大 operator space 的消融并不能区分是优化器、action space 还是 evaluator 变化，不足以改变 workflow 的执行/权限合同；未以后置 v2 回填。[FD-VAD](https://arxiv.org/html/2609.35791v1)是流式语音 endpoint 分支，监督的完整语义句边界仍非对方愿意交接 turn 的保证；当日只看本方向与尾部延迟，不将局部端点识别升级成通用对话 runtime 或本项目控制权变更。标题级有界补检的领域样本包括金融证据筛选、职业技能抽取、医院队列、环境机器人场景专项，不是待逐条审完清单。两项官方撤回见上。

## 重要修订和有限停止

当日 Catchup Replacement 定点检查：Sorted-F `2508.06133v5`（LG）、Collator `2605.14483v2`（AI）、GLANCE `2609.00355v2`（CL/AI/CV）及 AdaptiveSpec `2609.02897v2`（CL）；以本日列表出现和正式精确 version history 判日期，不使用今后最新版本或首次论文 DOI registration 来标修订时钟。分别比前一精确版本的特定定理、训练开销、同配置区间、并发及采样负侧；四事件各深读直接受影响内容，具体结论留在日报 §4。旧评分不复写。

以下仅相邻精确版本的核心段/相应实验小节检查，不声称全文逐字相同：

- [Scepsy v3](https://arxiv.org/html/2604.15186v3) 对[已有独立处置 v2](../../../09/29/README.md)的 §5.2/§7 动态放置、旧实验客户端路径和有限重启/时延，未见新的主结论；v2 和 v3 都已有 coding trace replay 与 vLLM v0.17，不重复把“第三 workload”或动态重分配当本日新增。工具链/对照可能改变，不把旧实验冒新版本实测。
- [CoMemBench v2](https://arxiv.org/html/2609.32192v2) §3.1 表述更清楚，但 v1 §3.1 已有 typed/version-aware handoff、artifact 与 verified consumer，所见非新的运行时或验证机制；[Aim Short v3](https://arxiv.org/html/2609.30036v3) 与前版摘要重写不改固定 LeWM、以有用中间目标而非 scale-up 训练解决短视的实际边界，v4 不倒填。
- [Matrix-Game 2.0 v5](https://arxiv.org/html/2508.13009v5)与 [3.0 v3](https://arxiv.org/html/2604.08995v3)所见新增/改写是记录模型交互数据的附录，核心 world-model/时延论点不借它扩大；[EpiKV v4](https://arxiv.org/abs/2606.26472v4)、[Flow-JEPA v3](https://arxiv.org/abs/2608.29029v3)、[Trajectory Dropout v2](https://arxiv.org/abs/2609.33455v2)、[TokenCast v2](https://arxiv.org/abs/2609.35760v2)当窗标题、摘要及版本说明无新的实质信号。原型、参考文献和宽列表余项不无限开启全文。

## 续跑状态

第一批机构/论文正反例已由非作者校准；两个授权 Books 差额均实际保存、作者读回且非作者 POST 已通过。不将校准、机械检验或原滚动窗通过代替本日新增材料的独立终审。
