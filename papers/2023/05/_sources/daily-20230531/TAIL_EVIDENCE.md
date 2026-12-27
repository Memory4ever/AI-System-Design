# 2023-05-31：作者尾批与来源停止点

作者记录，非独立验收。范围是北京时间 2023-05-30，UTC `[05-29T16:00Z, 05-30T16:00Z)`。尾批独立通过 8 首次、2 修订，不改初版 26 的日期或去重归属；初版 #671 因跨来源首发未定隔离，整日报采用 34 首次（32 New、2 Cross）和 7 重要修订。零机构候选不是零机构发布。

## 实际停止范围

- [02:01:39Z 原榜](https://web.archive.org/web/20230530020139id_/https://arxiv.org/list/cs/new)与[15:10:14Z 原榜](https://web.archive.org/web/20230530151014id_/http://arxiv.org/list/cs/new)实际 dateline 同为 `Tue, 30 May 23`，顺序相同；New #1–555、Cross #556–619、Replace #620–1039。入口、原件哈希、同窗 DataCite 两段和机构 CDX/目录保存在 [Discovery](DISCOVERY.md#窗口公告与停止范围)。DataCite 不补成官方全公告，也不拿提交时间当公共时间。
- 以 New/Cross #1–619 的标题为输入，定向匹配和具名扫查语言模型/训练与评测（CL/LG/AI：偏好、检索与翻译记忆、词表、上下文和读出）、系统（DC/AR/PL/OS/PF：内存/执行、吞吐、调度、通信与云运维诊断）、CV/RO（跨模态、生成、模拟规划）、IR/MA（检索、知识与多步决策）。读语义合理命中的确版题目和完整摘要。尾扫重点为学习/适配、译文来源、评估读出、压缩、规划和部署成本；将游戏/教育/纯垂类结果与共享机制区分，不从分类名判贡献。没有将 619 个标题逐项扩为摘要或全文任务；不核与范围无关或可能带来操作性危害的内容。Cross #585 关闭、#606 题目层排除、#610/#617 题目层为垂类，详细区分见 [原来源记录](DISCOVERY.md#cross-定点去留)；本表的 Cross 仅 #588/#618。
- Replace 只处理具名机制、推导、对照或适用性信号。原 14 个精确前后版对（6 拟纳入、8 排除）见 [Discovery](DISCOVERY.md#版本对恢复)，尾批另核 5 对（2 纳入、3 排除），合计 19 对；#1002 LoReTTa 的 v2 是不可用的标记撤回事件，单列而不补写。日期靠当窗 Replace 公告加确版历史识别，不用版面日期替公开时刻；其余 420 列表的全部版本正文没有展开。
- 机构入口按 [实际来源子查询](DISCOVERY.md#当窗机构原件)和[日报 §2](../../31/README.md#2-来源覆盖)停止：可得原件只证明其覆盖子集。Google Blog Atom、DeepMind 25 张日期卡及旧分页、Meta Newsroom 和旧 FAIR 目录、Z.ai/ERNIE 分支与 Seed 终页不互相补足。机构终态保留项按[日报 §5](../../31/README.md#5-缺口与下一步)的原件条件重开；暂停的 Hunyuan 未查询。2025 Q1 [发行人披露第 3 页](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)仅证明 MiMo 自己的模型线不适用。

## 尾批送审

八个首次家族的完整题摘要已在原榜条目核实，精确 v1 对照与约束见 [日报 §4](../../31/README.md#4-证据与知识整合)；各为标准深度、仅报告，不是追加 Books 请求。

| 榜号与确版 | 有限采用命题与反侧 |
| --- | --- |
| #118 [TMPLM](https://arxiv.org/pdf/2305.17367v1) | §3.5–3.7/Figs.4–5：同域近邻优于随机记忆的局部语言对对照；替换记忆目标的实验依赖领域与候选质量。 |
| #236 [COWP](https://arxiv.org/pdf/2305.17590v1) | §§3–4/Fig.8/Table 4：受阻后用补充知识重规划，不把生成建议当已验证动作；家务模拟的任务与情形是不同分母。 |
| #292 [KoSBI](https://arxiv.org/pdf/2305.17701v1) | §§4.2–4.4：八候选和人评负向标签，自动“至少一条”不是交付率；保模糊与连贯性反侧，不读写操作性样例。 |
| #300 [FuseCap](https://arxiv.org/pdf/2305.17718v1) | §4/Table 4 固定微调与测试文案看预训练监督差，避开 Table 3 改测试文案混淆；人评不是都偏好扩写。 |
| #310 [LEAP](https://arxiv.org/pdf/2305.17740v1) | §§6.1–6.2：默认分支先运行再给奖励，取两路高值非单调用效果。 |
| #468 [Oasis](https://arxiv.org/pdf/2305.18084v1) | §§6–7/Tables 1、4/Fig.5：事故资料归并与摘要质量分开；五路自动结果的人工排序未包含人工原文。只采防御性运维评价。 |
| #546 [ContextDET](https://arxiv.org/pdf/2305.18279v1) | §§3–4/Tables 2–3：先生成对象词再核定位；9→16 局部 token 有反侧，Table 1 与消融表的 AP@1 不混用。 |
| #588 [Treff](https://arxiv.org/pdf/2305.17719v1) | §§3–4/Tables 1、3：冻结底座配独立支持集打分，非全量微调；少样本结果不是所有对照、所有 k 都占优。 |

- #779 DMPS [v1](https://arxiv.org/pdf/2211.12343v1)→[v2](https://arxiv.org/pdf/2211.12343v2)：新增同模型的 DDNM+，有超分 PSNR/FID 和反向耗时，旧估计器和旧试验不重计。
- #906 DSBM [v1](https://arxiv.org/pdf/2303.16852v1)→[v2](https://arxiv.org/pdf/2303.16852v2)：新增真实图像域迁移噪声扫及保持/逼真度冲突；旧 IMF/DSBM 和合成噪声观察不重计。
- #212 PFNs 采用只限预训练 surrogate 与先验敏感性，不把它算进基础模型优化器。§7.3/Fig.4 固定 18 个 PD1 任务、5 个 seed、50 次评价及共同初始观测，所谓 user prior 已使用这 18 个任务的最优设置；§7.2 BayesMark 才是 36 个任务与 Sobol 读数。[后 11 项独立回执](TAIL_FINAL_INDEPENDENT.md)已分别核验，旧停点的初步排除/GPU 工程定性不覆盖本项。

### Cross 日期核验

#588 Treff 是 05-30 原榜 Cross。实取 [精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.17719) 为 `findable`，关联 client 为 `arxiv.content`；唯一 v1 提交 `2023-05-28T13:17:10Z`，记录 v1 更新 `2023-05-30T00:19:58Z`、登记 `2023-05-30T01:27:36Z`。提交仅映射[同期官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的普通周一 20:00 美东公告；当窗公告的保守下界 `2023-05-30T00:00:00Z` 与登记上界均为北京时间 05-30。更新/登记不是精确公共时刻，不断言 arXiv 之外的最早发布。#618 精确记录见 [Discovery](DISCOVERY.md#cross-定点去留)。

## 代表排除与恢复

- 已读题摘，非新共享机制：#81 [CoT Hub](https://arxiv.org/abs/2305.17306v1)的连续榜整合已有推理任务与分数，题摘未见独立评价干预；#124 [MetaEvent](https://arxiv.org/abs/2305.17373v1)有垂类事件检测的提示元学习，但缺可迁移的基础模型机制证据；#451 [少样本音频原型](https://arxiv.org/abs/2305.18045v1)是任务分类器中的自适应原型，不等 #588 的冻结音文接口。
- 已读题摘，贡献位置不同：#473 [BigTrans](https://arxiv.org/abs/2305.18098v1)的语言覆盖和外部成绩不能从分段继续训练/监督微调中分离独立新机制；#7 [Heterogeneous Value Evaluation](https://arxiv.org/abs/2305.17147v1)在合成分配上用既有 SVO 刻度，未由题摘要看到真实人类偏好校准对照。#474 [用户画像](https://arxiv.org/abs/2305.18099v1)、#480 [教育研究](https://arxiv.org/abs/2305.18125v1)、#527 [游戏布局](https://arxiv.org/abs/2305.18243v1)是应用切片，不据此否定领域价值；未给本项目通用训练、执行或评价设计独立对照。#320 以[首批独立排除](ADMISSION_INDEPENDENT.md)为准，非依据早期暂记。
- #922 GMValuator [v1](https://arxiv.org/pdf/2304.10701v1)→[v2](https://arxiv.org/pdf/2304.10701v2)：归一化 PDF 字形后新增为致谢和版面信息，匹配估值及评估不变。#987 Text-to-SQL [v1](https://arxiv.org/pdf/2305.13073v1)→[v2](https://arxiv.org/pdf/2305.13073v2)：两版原件 §3.3/§4、Tables 3–4 的评价协议及主要对照未见会改变处置的差异，版面、引用格式和换行变化不重计；未执行 SQL。
- #1017 RCACopilot [v1](https://arxiv.org/pdf/2305.15778v1)→[v2](https://arxiv.org/pdf/2305.15778v2)：只核总体防御性证据及前后差额；正文差异是版本标记、作者名单和页眉，Tables 2–3 的诊断比较未变。不把旧结果当新版本设计，也不采用可能涉及操作性风险的细节。

上述修订排除仅在取得确版的新机制、评估读数或适用性证据时定点重开；不因原榜行数重跑。已有 [Books PRE](BOOKS_PRE_INDEPENDENT.md) 与 [实际 POST](BOOKS_POST_INDEPENDENT.md)通过，两个章节已释放。[尾批独立回执](TAIL2_FINAL_INDEPENDENT.md)及[整日复核](../../31/README.md#6-复核)已汇总；后续只按 §5 条件定点重开。
