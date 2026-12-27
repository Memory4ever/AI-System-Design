# 2023-03-04 Daily：已入前 21 项证据与 Books 独立复核

复核者：本对话协调者（非日报与本日书稿作者）。以当前 §3/4 证据行、精确版正文必要片段、各分层原来源和实际 Books 段为对象。范围只到已落的 17 篇 v1、3 项重要修订和 1 个部署披露；两项补充尚须作者 §4 及读回后进入日级终审，不在本回执代签。

| 对象 | 实查和限定 |
| --- | --- |
| Functional Diffusion、UDAPDR | v1 的 Hilbert/带宽和 MNIST 验证只限观测及近似条件；大小不同的 backbone 非消融。UDAPDR 的五教师和固定查询预算、ColBERT 线上减阶段并不注销合成与蒸馏，单请求记录不授吞吐。 |
| Weighted ELBO | 实际 Ch24 窄采用已经[写后通过](ELBO_POST_INDEPENDENT.md)，v1 Eq.10 支持端点与反例；未用后早时间交换证据。 |
| Grounded Decoding、MOO | Table 4 的 beam/greedy/SayCan 使用不同生成预算；普通控制场景的失败分拆不即真实安全。MOO 的既有控制者、视觉标记与未见类测试分别定位，实际 VIMA-like/RT-1 不等任意环境。 |
| Neuro-Modulated Hebbian、UniDexGrasp | 核 Table 5 更多调制层会从 60.5 倒退到 64.8、仍依赖反馈反传；抓取工作以稳定性/多样及执行分开，不能将 teacher 的特权信息给部署学生。 |
| X&Fuse、Visual Atoms | X&Fuse 原 Table 2 是 FID 7.24→6.65、CLIP score 0.257→0.253；不是共同提升。同权威的训练与在线库不同。Visual Atoms 的形状因子受控比较不将百万小模型与千万大模型的配置当单变量。 |
| RPRS、FlowFormer++ | 复核 BM25 之后才进入比例重排，未测性能和候选召回不能外推。cost map 的 shared mask 只针对同源泄漏，Table 2/掩率对照不让该位置、比率成为其他模态的默认。 |
| Universal Adapter、ParrotTTS | BABEL 六语、dev 作为 test、LID 是另一权利；删训练分支不等服务提速。ParrotTTS LJSpeech 减半伴 MOS 3.86→3.81 和 WER 4.58→6.14，仍付有标签配对，未取声音工件。 |
| Canonical Mapping、SeMem | 训练仍消费归一几何及模板，跨受限实例的结果不等物理坐标真值；SeMem 三个 frozen GPT-2 容量的 PPL 与写入比例非单调，不把冻结、校准和增长的成本变成 Agent 状态保证。 |
| MEDAL++、FISH | 读原受控模拟与良性实体任务的评价边界，复位成本和在线适配成本不可互换。真实奖励模拟不等实物使用真值；原成功策略加未训 residual 的反侧不藏，不使用操控操作步骤。 |
| PrOntoQA v4、InternImage v3、DiT v2 | 直接父版的新增严格/跳步/宽松路径口径、同 tiny 模型共享对照、前三 latent 通道的原 CFG 复现口径均实质；分别不重计原架构；无路径式外推、H 级同质量或逐点四通道等价。 |
| [Google DDP 部署](https://research.google/blog/distributed-differential-privacy-for-federated-learning/) | Atom 原 `2023-03-02T13:14:00.003-08:00` 换算 BJT 03-03，原页美区日期不换归属；文内正面部署包括更新及指标、端侧静态/本地控制，实证 rank 与较宽松正式保障各有条件，仅取规约保护，算法不是本窗首发。 |

重取[全 CS 原榜](https://web.archive.org/web/20230305162918id_/https://arxiv.org/list/cs/new)实际 200、1,154,116 bytes，三段 Fri 3 Mar，未把 598 行变全量审稿。结合[初批对排除的独立核对](ADMISSION_COORDINATOR.md)，需区分正式撤回、没有实质差的新版本、已处理同核心和完全不相关的应筛出项，不把它们都解释成日期失败。Books 无额外同机制重复写入；除已核 Ch24 单段，局部反例按各条说明留日报。结论：本组证据通过，不代缺口终态、补充两项和整日独立签署。
