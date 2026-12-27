# 2023-02-11 Daily：补准入与 Toolformer 写前复核

**复核者：** 02-21～03-02 作者，独立于 02-11。范围为 [作者证据手稿](EVIDENCE.md) 的八个尾批与 Toolformer 局部写前，不是日级终验，也不是写后复核。

## 八个尾批

在[同期榜原件](https://web.archive.org/web/20230210022625id_/https://arxiv.org/list/cs/new)核身份，逐项读确版题摘和与采用命题直接相关的正文/表。登记均为 `arxiv.content`、`findable`、2023-02-10 UTC；与原榜共同核日期，不替更早发布或纸面提交时间。

| 原件 | 位置；登记 | 准入及必要边界 |
| --- | --- | --- |
| [Geometry of Score Based Generative Models](https://arxiv.org/html/2302.04411v1#S9) | #49；01:46:33 | 通过。更少采样步时另训 projection，改变误差修正位置；同一步数仍不等相同 NFE。负证保 SVHN 100 步方法 FID 149.56，原 score 146.63，不能按低步收益外推。评测是 §9。 |
| [Object-Centric Representations for RL](https://arxiv.org/html/2302.04419v1#S4) | #53；01:46:44 | 通过。Table 2 交互、组合任务对 pooling 的依赖不同于单目标，固定 slot backbone 换 MLP 的退步是可迁移的选择条件，而非表示统一胜；保留三 seed、2M 环境步与模拟边界。 |
| [Athena-RR](https://arxiv.org/html/2302.04424v1) | #54；01:46:51 | 通过。学习候选排名而非替代生成；Tables 6/7 的离线留出与上线 A/B 训练人口不同，保单候选旁路和过滤短对话，平均会话变长不作正确性。 |
| [DQMQ](https://arxiv.org/html/2302.04453v1) | #69；01:47:32 | 通过，限精度策略的条件变量。Table IV 是 ResNet-18 的修改 CIFAR-10 分类质量，并不是 benchmark 一个 decoder 或 GPU 上动态切换的时延；保固定量化基线和混批换档成本。 |
| [PyFiXV](https://arxiv.org/html/2302.04662v1) | #153；01:52:44 | 通过普通教育标注/校验机制，未审或采用其他代码用途。确版 Fig. 6 中 TigerJython 76.0% / 31.2% 为端到端反馈质量/覆盖，不是 verifier 输出概率或运行语义证明。官方 [MPG 档案](https://pure.mpg.de/pubman/faces/ViewItemOverviewPage.jsp?itemId=item_3496692)现有本 arXiv 预印本和另一出版版，但未见档案初次公开早于本窗的证据；不要把 01-24 arXiv 提交当公开日。 |
| [Explanation Selection](https://arxiv.org/html/2302.04813v1) | #210；01:56:44 | 通过。单示例代理排序与后续组合选择分责；保不同银标代理和 StrategyQA 的反侧。不能把选择后指标或多数输出当解释忠实。 |
| [Weight-space regions](https://arxiv.org/html/2302.04863v1) | #235；01:58:03 | 通过。原点相同的 checkpoint 及一致参数布局限定可比较性；插值路径/抽样支持局部几何，不保证任意训练分支连通或共享所有 task head。 |
| [ELBA](https://arxiv.org/html/2302.04865v1#S6) | #236；01:58:06 | 通过。询问触发与问题质量选取是不同选择；Table 2 的未见 4.8/5.3/5.1% 都低，配置或预算可使固定频率路线上占优，不作真实执行安全保证。 |

## 两条 OpenReview 日期疑点

- EVA 可独立读取[会议匿名稿](https://openreview.net/references/pdf?id=KNGGA-JeK)，已有控制变量、稀疏精确区/组共享、WMT14 Table 4 的 EVA-16 27.2 与 softmax 27.5。不能再把这些视为相对该旧稿的已证新内容。但该 PDF 的 `Under review` 标题、检索计龄和今天可访问都不能独自证明旧稿公示时间。论坛要求验证，`api.openreview.net` 和 `api2.openreview.net` 的 `notes?id=`、按 `forum=` 实试返回 403；可接受能绑定 reference ID、公开权限和时间的原论坛历史/同期捕获，或带日期的作者精确同稿。只重开 EVA 归属和有影响的版本差分，不影响其他七个早期候选的准入。
- HIT 可独立读取[作者网站稿](https://timx.me/assets/pdf/HIT.pdf)和[OpenReview 会议正文](https://openreview.net/pdf?id=eWtMdr6yCmL)；当前工件只是同一论文身份，不证会前开放时刻。原论坛和 API 同样受阻。保留首公开日期缺口，不把 02-10 arXiv 公告合并为已证明全球首公开；可接受带公开时间的早稿、同版作者公告或可核的公开 OpenReview 历史。

## Toolformer v1：独立 PRE 通过，限既有 Ch78 一段

在[现有 Ch78](../../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)该节标题前已有一句 Toolformer/ReAct 历史交接，紧接着章节区分 `proposal_policy` 与 `admit`；Ch77 persistence 与 Ch79 多步状态控制不接管此处，均不改。核 [Toolformer v1 §2](https://arxiv.org/html/2302.04761v1#S2)：有真实工具结果的 `<call,result>` 必须较 `min(无调用、仅调用无结果)` 达到后续真实 token 的加权 loss 改善阈值。这值得在原 Toolformer 句子附近补“训练数据是否值得保留”的机制，与部署期原则对照。限普通受测 API；保留 ReAct 交接，不从损失差推执行权限、在线必要性、未见工具、多步调用或安全。若提及 SVAMP，用 Table 4 同 GPT-J 的 CC-only/禁用/启用对应 5.0/6.3/29.4，不将其当授权结果。此回执批准命题和位置，不授共享写权；须协调者许可并对实际 diff 再做 POST。
