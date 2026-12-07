# 08-25 Daily：08-24 自然日核查记录

执行：2026-11-21 20:24 起（北京时间）。仅补 2026-08-24 的已漏首公开/实质版本；[初始发现记录](DISCOVERY_20261121.md)保留查询和未校准状态，本文给出后续处置。原 64 项按[原日报快照](baseline-before-supplement-20260825.md)冻结，不重判日期或评分。arXiv 标题索引不是原件；未将提交、抓取、跨列或登记日期冒充首公开。

## arXiv 版本与停止位置

直接使用初查的 12 个官方 Catchup 分类（目标日 `date=2026-08-24`）。增补仅核当日页中推理/训练/Agent/World Model 的目标主题标题，区分 New、Cross、Replacement；题词用 KV cache、prefill、speculative decoding、GPU kernel、MoE、parallelism、world model、post-training、Agent memory、tool protocol、conformal communication 等。各分类的日期和停止位置沿用[初始发现](DISCOVERY_20261121.md#直接公告恢复官方-catchup-仍可用)。同一 arXiv ID 跨类去重，明确范围外的标题不进入逐项队列。此补仅抽读相关题摘、受影响的精确版本和决定处置的对照；不估算「全网无遗漏」。旧 08-24 Daily 只按具名身份查重；找到已有 AsmEvo `2608.20711`，与初查的 XPerf、Nexus 等同事件均不重计。

| 直接公告处 | 作为新刊纳入的 exact-v1（前缀 `2608.`） |
| --- | --- |
| [cs.CL New](https://arxiv.org/catchup?subject=cs.CL&date=2026-08-24) | 20359、20530 |
| [cs.LG New](https://arxiv.org/catchup?subject=cs.LG&date=2026-08-24) | 20427、20638、20988 |
| [cs.AI New](https://arxiv.org/catchup?subject=cs.AI&date=2026-08-24) | 20401、20564、20617、20743、20794、20961 |
| [cs.DC New](https://arxiv.org/catchup?subject=cs.DC&date=2026-08-24) | 21157 |
| [cs.CV New](https://arxiv.org/catchup?subject=cs.CV&date=2026-08-24) | 20492、20999、21134 |

同一批原件核版本说明，未发现影响上述入表 v1 的撤回。20961、20638 后续 v2 明确窗外，均只审精确 v1。BF1（20427）和 SSR（20359）有较早提交，定点按 exact title、作者和 June/July/August 主题找旧稿；搜索只见同 arXiv ID/提交元数据或二次索引，未见更早公开正文线索，此判断不授全网首发保证。BF1 查精确 PDF，其余读 exact HTML。

| 独立于 v1 的 Replacement | 核查与处置 |
| --- | --- |
| [2607.06640v2](https://arxiv.org/abs/2607.06640v2) | cs.LG/cs.AI 当日 Replacement；v2 提交 08-20 18:44:53Z，作者说明大改并增加可识别/可读出/承载的敌对排序对照、近阈值和 RSSM 转移，属重要修订。原 [07-09 v1](../../../../2026/07/09/README.md)不重计。 |
| [2502.02581v2](https://arxiv.org/abs/2502.02581v2) | cs.DC 当日 Replacement；v2 提交 08-21 11:05:29Z。与 v1 Hecate 只对读改变结论的评价段：v2 从 V100/A100 与合成 GPT-3/BERT 换到 A100-80G/H200、同框架同 batch 加公开 MoE 结构，维持原 FSSDP 机制但改变实证适用范围。重要修订、不重复评分；不是首次公开算法或同比速度退步。 |
| [2608.07107v2](https://arxiv.org/abs/2608.07107v2) | cs.AI Replacement；v2 提交 08-21 11:28:31Z，摘要机制/评价未变，新增 EMNLP 接收标签，无实质证据变更信号；[08-11](../../11/README.md) v1 已审。 |
| [2608.17071v2](https://arxiv.org/abs/2608.17071v2) | cs.AI/cs.PF/cs.MA Replacement；v2 提交 08-20 21:29:17Z，作者摘要主要更新 leaderboard snapshot（07-30→08-20），未形成不同评价协议的受控新对比；不靠新排名重计 [08-20](../../20/README.md) v1。 |
| [2606.18250v2](https://arxiv.org/abs/2606.18250v2) | cs.CV Replacement；v2 提交 08-21 15:24:50Z；标题、ICML 项、篇幅/显示大小一致；摘要改为 world-modeling approach 等措辞，不据更名或改版号重计；未发现会影响原机制、测试或结论的具名说明。 |

筛选代表项（不是候选）：`20799` 是控制环境课程设计；`20853` 未能将新增语言/位置样本与诊断机制变化分开；`21252` 既有实体索引和回链，与既发表结果比较不能区分索引机制增量；`20920` 是已有工作记忆清洗与跨轮经验并用于预测，题摘未给可迁移的新的状态可靠性机制；`21227` 把已有调参方法接 Julia SVD，未给改变 LLM kernel 规划的对照；`21075` 主要是场景数据生成与模拟素材。GraphOp-WM `20936` 定点读 exact-v1 §§4–7 以区分主张和实验，正文定义训练/本体分拆及参数切分，没有比较结果支撑实际可分或可迁移，不写成验证。 `21236` 仅在题摘范围识别到有不可继续的攻击内容，未读其方法、未保留可操作材料。

## 机构日期切片

- OpenAI、Qwen 云发布及精确 nightlies 初始依据在[发现记录](DISCOVERY_20261121.md#已完成的初始检索)。[阿里云国际版](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)显示 wan3.0-video-prime 还有 08-20 国际日期，Qwen Cloud 的 08-24 不能改称全球首次发布；界面公开及能力规格均无项目机制增量。
- Anthropic Research 主入口返回 08-26 邻界元数据，`?hsLang=en` 返回 HTTP 403，停止该入口。DeepMind Research/Google Pubs 和 Meta Research 当前首段不显示稳定目标日目录。[Google Research RSS](https://research.google/blog/rss/) 100 项，首尾 2025-12-12 18:42:00 至 2026-11-21 07:30:30（+08），按 pubDate 换算后没有 08-24；[DeepMind RSS](https://deepmind.google/blog/rss.xml)返回体解析失败，不当零。补查词为 August 24 / Aug 24, 2026 + 官方域和 foundation-model research；停止于搜索返回首屏，搜索不替代原件。
- DeepSeek 官方首页只有远于目标日的日期信号；[API 变更记录](https://api-docs.deepseek.com/updates/)可见邻界 08-21，不表示所有历史技术正文都已覆盖。Kimi Platform Blog 和 Kimi Blog 本次返回首段没有目标日明细；小米 MiMo 主页日期列表止于 06-29；三者仅配 2026-08-24 大模型技术报告具名检索，没取得可采正文。
- Z.ai 当日可见日期切片 08-18—08-26，Research 和 API 发布说明近界 GLM-5.3-Flash 日期是 08-26，不回拨到本窗。Seed 官方 paper listing 可见段 08-31、08-26、08-18、08-12，Research 首段 11-09 后跳至 08-05；ERNIE 中文博客首屏可见 2026 年 4—11 月、未命中本日。仅断言已获日期切片，不声称动态档案齐全。
- MiniMax 国际/中文博客首屏按日期过滤；Agent Tech Blog 重定向至 `code.minimax.io/docs/techblog`，可见的较旧日期只到 09-19 前后，不能填 08-24 档案。腾讯混元动态 Research 已有明确停止边界，本轮不访问、不换工具/入口重试、不从其他日补造该日历史目录。

## 终审定点补证

- [DeepMind 官方 RSS](https://deepmind.google/blog/rss.xml)初次响应未能直接解析；终审按 gzip 标头还原正文，实际从 100 项读出 `pubDate`，按北京时间 08-24 无条目。[Google Research RSS](https://research.google/blog/rss/)同日也无条目；两个结果都不代表 Publications 目录完整。
- [Moonshot 作者 npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)按 `time` 转北京时间，08-24 无 CLI 版本；这是可安装制品的日界，不代替模型或研究原文目录，后者缺口仍在。

## Qwen Code 精确制品

[官方 release](https://api.github.com/repos/QwenLM/qwen-code/releases/tags/v0.22.0-nightly.20260824.3a1f86d805) 的 `published_at=2026-08-24T00:54:44Z`、npm time `2026-08-24T00:53:14.373Z` 均落北京 08-24；以 npm `gitHead` 定制品，不按 tag 名字后缀猜源码。[旧制品 … 新制品比较](https://github.com/QwenLM/qwen-code/compare/d3cf1d699b880c0346c6660d6d0106891b976027...b5d7410047056c6bf1bacaa1262d7947952a1242) 为 diverged、new side 31 commits，下列四个 merge commit 均在新侧。08-23 已有重复列项与 #9665 原恢复功能不单独计。

| 变更 | 新侧 commit 与定位 |
| --- | --- |
| [#9499](https://github.com/QwenLM/qwen-code/pull/9499) | `be891657f74b`；新 head 的 [`packages/node-repl/README.md`](https://github.com/QwenLM/qwen-code/blob/b5d7410047056c6bf1bacaa1262d7947952a1242/packages/node-repl/README.md) 和 package manifest 表明独立服务及显式连接，不证明权限隔离或整体安全。 |
| [#9098](https://github.com/QwenLM/qwen-code/pull/9098) | `98fa2e9770dd`；新 head 的 [`settings.ts`](https://github.com/QwenLM/qwen-code/blob/b5d7410047056c6bf1bacaa1262d7947952a1242/packages/cli/src/config/settings.ts#L408) 剥离 workspace 受限设置；`config.ts` 2377 与 `settingsSchema.ts` 2809 表明能力开关不是仓库授权。 |
| [#8992](https://github.com/QwenLM/qwen-code/pull/8992) | `4ddbf227e898`；新 head 的 [`mcp-client.ts`](https://github.com/QwenLM/qwen-code/blob/b5d7410047056c6bf1bacaa1262d7947952a1242/packages/core/src/tools/mcp-client.ts#L1512) 分开 modern 类型化和 legacy 容错工具发现，旧会话支持实际提供工具但未声明的服务；只验发现/兼容边界，不验任意服务或执行许可。 |
| [#9763](https://github.com/QwenLM/qwen-code/pull/9763) | `431a0bd9b026`；新 head 的 [`Session.ts`](https://github.com/QwenLM/qwen-code/blob/b5d7410047056c6bf1bacaa1262d7947952a1242/packages/cli/src/acp-integration/session/Session.ts#L11056) 和 [`Session.test.ts`](https://github.com/QwenLM/qwen-code/blob/b5d7410047056c6bf1bacaa1262d7947952a1242/packages/cli/src/acp-integration/session/Session.test.ts#L3141) 区分未应答和真实取消；PR 的恢复路径/回归还核协议尾段，不能推所有 provider、重放或副作用事务。 |

四个 PR 是保留的一份夜版证据，不遍历其余 release 变更，不运行制品、挂接工具或复制示范。
