# 2023-12-20 Daily：独立首批准入校准

复核者：12-11～12-15 日期隔离作者（非本日报告作者）。核对 2026-12-09 北京时间，来源窗为 BJT 12-19，即 UTC `[2023-12-18 16:00, 2023-12-19 16:00)`。只校准作者首批和追加，不签 §6、不编辑作者稿、不批准 Books 写入。

## 独立来源与归属检查

- 独立复放 [04:53:54Z](https://web.archive.org/web/20231219045354id_/https://arxiv.org/list/cs/new) 与 [15:52:25Z](https://web.archive.org/web/20231219155225id_/https://arxiv.org/list/cs/new)，两份均实取原页面（2,317,185 / 2,317,187 B），都是 Tue 19 Dec、671 New / 70 Cross / 413 Replace；1,154 个条目的顺序、ID 和序号文本解析校验一致（SHA-256 `c048b2ee3d248c59e3b3119fe904046c5ed5e8859131fd5a5faced5f245782c3`）。右档第一次超时，第二次取得同榜；不把错误当负结果，不把宽榜作为逐项审稿队列。
- [DataCite 精确 BJT 窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-12-18T16:00:00Z%20TO%202023-12-19T15:59:59.999Z%5D&page%5Bsize%5D=1)独立实返 1,430 条全学科登记，与作者按 UTC 日的计数相同，但以实际时区查询为证。[Cascade](https://api.datacite.org/dois/10.48550/arxiv.2312.11462)和 [Look Before You Leap](https://api.datacite.org/dois/10.48550/arxiv.2312.10091)确为 findable，分别 06:27:01Z、05:53:41Z；例行公告最早界只在前者给同日两界，后者依真实原榜，不由跨日组合猜一天。登记和替换不混用。

## 拟采用和代表排除

| 项 | 校准及待核边界 |
| --- | --- |
| N31 Look Before You Leap | 仅正常长上下文检索的请求解析、后段取用与适用条件，`WORLDVIEW-REPRESENTATION`；不采用风险复现或操作性安全内容。原榜及 DOI 身份一致；控制结果仅能支持受测分解，不是通用电路。 |
| N70 UINav | 允许；宏动作、失败 referee 与补示教的轻量执行设计有明确主线。实审要区分平均约 10 段示教条件和更多示教接近满分的任务，不把 40+ 个任务或展示准确率代真实用户/设备覆盖。 |
| N155 ProTIP | 允许；固定原子子任务标签与动态工具集的耦合是独立设计限制。检索 recall 和计划 tool accuracy 不是实际执行指标，不互换百分比与百分点。 |
| N163 Opara | 允许深入；比较的是算子发射与同图不同资源重叠，不是 token/request 调度；检查同并行机制下的干扰反面、用时口径与 runtime overhead。 |
| N368 Instruction Mixture | 允许；按已测模型及数据配比核 NLP/编程/对话的混合不单调，训练步数与 token/训练预算不明时不直接归因给某一数据组成。 |
| N532 Orthogonal Memory | 允许深入；正交压缩全局状态与保细节的局部路径是两种不同记忆，不把 128K 训练/外推可行性当全历史任意寻址；实审必查相同状态预算和失效。 |
| N570 MAC-SQL | **建议 2+1+2=5，补入受限标准审阅。** [v1 表 3](https://arxiv.org/html/2312.11242v1#S4.T3)BIRD dev、默认 GPT-4 的受控删除下，整体 execution accuracy 59.39→57.28（无 Selector）或 54.76（无 Refiner）；困难组 40.28→35.14 / 33.33。保留带数据库反馈的闭环修正和 schema 选择的局部因果证据，而非三角色命名；在 `AGENT-WORKFLOW` 只谈可信测试库内的受限反馈，实际预算、轮数、成本与持出 DB 待核，不把表外推到真实 DB 自动执行。 |
| N623 NoMIRACL | 允许深入；把有证据而误拒与无相关证据而乱答分为两个独立分母，是评价盲区的明确增量。18 语言聚合不代检索质量或部署防御；报受测相关性标注、分母、语言与模型。 |
| N655 LayerNorm Tuning | 允许标准。澄清 [v1 图 1、表 2](https://arxiv.org/html/2312.11420v1#S1.F1)：LayerNorm 是 attention block 一侧的可训练变化，各方案还默认训练视觉语言连接器、word embedding 与输出 head；不能说全模型只训 LN。无需以原表资源差等同端到端训练时延或模型表达能力。 |
| N670 Cascade | 允许深入；分别核纵向与横向草拟的成本，严格分开分布等价规则、训练目标与实效。最大相对速度不能借给不同硬件/batch/长度或生产 SLO。 |
| PowerInfer | **当窗公开仓得到独立硬证据**：实取 [GitHub Events 小时归档](https://data.gharchive.org/2023-12-19-6.json.gz) HTTP 200，仓 ID `731842419` 当时名 `SJTU-IPADS/PowerInfer`，`public=true` 的 IssuesEvent `34269970508` 12-19 06:32:37Z、PublicEvent `34270014449` 06:35:07Z（BJT 14:32/14:35）。事件不证明精确首次可见或 PDF 独立上线时钟，与 [IPADS 首稿](https://ipads.sjtu.edu.cn/_media/publications/powerinfer-20231219.pdf)首版日期和作者发行说明互补；后日 arXiv、外部讨论或 SOSP 版本不得倒填。可深入 Ch54 的预测热点驻留/CPU 冷路径，须限定激活稀疏模型、FP16/INT4 的配平、原型环境和 batch-1 轮廓。 |
| OpenAI Preparedness Beta | 允许只审声明的制度。独立重算 [作者消息 ID](https://twitter.com/OpenAI/status/1736809603311280489)为 12-18 18:04:12.448Z，[同期报道](https://www.axios.com/2023/12/18/openai-ai-safety-risk-catastrophic-preparedness)为 18:00Z，均属 BJT 12-19；作者附的 19:59:30Z [同版回放](https://web.archive.org/web/20231218195930id_/https://cdn.openai.com/openai-preparedness-framework-beta.pdf)只作第三道界。只采开发/发布闸不同、评估建议和决策权分离，以及所声明的复核路径，映射 Ch66；不取双用细节、门槛操作化或有效防止风险的推论。 |
| VideoPoet | 维持未定日。[官方技术页](https://research.google/blog/videopoet-a-large-language-model-for-zero-shot-video-generation/)实查仅显示 12-19，没有时区时刻；现行官方 RSS 不含它，[后日 DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.14125) 12-22 02:24:30Z 只证明另一个 arXiv 事件。已知带时刻的同期旁证不早于本窗右界。只在得到可界本窗的同期正文、官方源时钟或首发公开快照后重判，不能用网页当前链接向前补全文。 |
| 代表排除 | N470 RAG、N110 MARL 全题摘仅综合/分类主张，未见独立机制验证；N228 RIGHT 的 retriever/selector/generator 取舍只在该 hashtag 任务人口，未证明通用 RAG 稳健性或存取结论。R1074 只核原榜题名和范围，不读操作性内容。Google Equivariant MuZero 当前机构目录存在 12-19 标签，但同家族 [2 月 v1](https://arxiv.org/abs/2302.04798v1)的核心在前；除具名后续差额外不重复。 |

本轮覆盖首批九个 arXiv 正面拟项、MAC-SQL 近邻一项、代表四个排除、两个额外拟项及一个日期暂缓；不替代作者剩余 12 个分类的主题/Cross/Replace 筛选和机构补检。已点出得以独立继续的工作，暂无整日覆盖或证据签收。
