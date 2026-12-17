# 2023-10-03 Daily：具名后批筛选与日期停点

只处理北京时间 2023-10-02 的公开事件。先从 314 个注册主题宽标题查漏，再回到 [arXiv 精确 v1](https://arxiv.org/)的题摘及版本栏；当前 DataCite 摘要有异版，不用于正面证据。此处是作者筛选资料，不是独立回执。已经入表的证据见[报告](../../03/README.md)，另见[近邻原榜与索引](DISCOVERY.md)及[公开事件](PUBLIC_EVENTS.md)。窗口未能确证的项目不评分、不进 §3，也不因题摘相关而给 Books 下结论。

## 确定方向的局部原件

| 材料 | 本轮处置、停止边界 |
| --- | --- |
| [ELIP `16738`](https://arxiv.org/abs/2309.16738v1) / [XRM `16748`](https://arxiv.org/abs/2309.16748v1) | ELIP 按语言目标把可删除视觉 token 与纯图像稀疏区分；XRM 用互相隔离的训练分片和彼此持出错误发掘未知域，贡献可进入一般训练机制，不由外域小试验默认排除。两 v1 提交在 09-28 截稿前，最早例行日是北京 09-29，DOI 登记落 10-02；不能强取后者归本窗。待这两 ID 的同期原榜/带日期已公开原件，停在日期。 |
| [Data Filtering Networks `17425`](https://arxiv.org/abs/2309.17425v1) | 过滤器自身的图像任务性能与“过滤后从头训练另一模型的质量”不是同一目标，确版 [§3.2–3.3](https://arxiv.org/html/2309.17425v1#S3.SS2) 固定 DataComp scale、ViT-B/32 和 128M 已见样本；Table 1/Fig.3 有反例，不能采用 v3/Apple 聚合页 84.4% 替 v1 83.0%。官方 DataComp [medium TSV](https://www.datacomp.ai/dcclip/data/filter_medium.tsv) 的 `Created=10-02-2023` 行直接连同 ID，large/xlarge 日期字段相同；`Created` 是当前榜的提交字段，不单独作为可定北京时间的历史公开日。Apple `DFN-public`/`DFN5B-CLIP-ViT-H-14-378` 的 Hub 建仓记录是 2024-07-08/2023-10-30。待榜内该记录的公开发布时间或同期该 ID 原榜；本项方法与版本证据已经读到，不当日期证明。 |
| [DDBM `16948`](https://arxiv.org/abs/2309.16948v1) / [TS-LLM `17179`](https://arxiv.org/abs/2309.17179v1) | DDBM 的机制是学习两端分布之间的桥，不等同采样时给原去噪器加 guidance；[09-29 初期公开仓固定 README](https://raw.githubusercontent.com/alexzhou907/DDBM/496db854bb36c328b05947e2e4318978e68a7166/README.md) 只有图加占位，不能证明整篇机制先公开。TS-LLM 把学得的 value 与推理搜索/训练反馈分开；[09-29 固定 README](https://raw.githubusercontent.com/waterhorse1/LLM_Tree_Search/aa22e9f6f662045e6eaffb428cfe41c98fae8f2c/README.md) 仅题名与将来开放。两个公开仓均已有日期前线索但未能核对应技术正文，仍待确定稿件在本窗的可见性。 |
| [CoBBLEr `17012`](https://arxiv.org/abs/2309.17012v1) | LLM 成对判断时偏好会响应顺序、格式和模型归属等控制；不能由整体相关达标代替配对稳健性。公开事件镜像定位 09-29 一次 push；[固定 README](https://raw.githubusercontent.com/minnesotanlp/cobbler/975795bf40deffb2c2b39cce36d28d2c73c65ff5/README.md) 仅项目名称、[同期 HTML](https://raw.githubusercontent.com/minnesotanlp/cobbler/975795bf40deffb2c2b39cce36d28d2c73c65ff5/index.html) 主要展示模型/任务选择，不能证明确版偏差比较已在当时公开。保留具名日期缺口。 |
| [AutoAgents `17288`](https://arxiv.org/abs/2309.17288v1) / [Memory Gym `17207`](https://arxiv.org/abs/2309.17207v1) | AutoAgents 根据任务生专家角色的机制已见 [09-11 固定 README](https://raw.githubusercontent.com/OWD-AI/AutoAgents/efe595b2d6350ffdf6bff2653b8eb1d8266a661c/README.md)，公开仓至迟 09-26 有星标/派生；不把该机制重新当本窗首次发布。Memory Gym 的 [09-12 版本](https://raw.githubusercontent.com/MarcoMeter/endless-memory-gym/7900c0d046680fbaee1712c98daa88a2ad3be3f8/README.md) 已列 endless 任务、PPO-TransformerXL 等 baseline，[近本窗末的修订](https://github.com/MarcoMeter/endless-memory-gym/commit/927842204802e7b9df40b0a4d1aa255143a7a5e8) 仅修单词拼写。若原榜恢复，分别只比报告中的同预算动态建角色对照，以及在有限/无尽任务中 GRU 和 TrXL 反转的**证据差额**；不重复收已知制品。 |
| [FreeSel `17342`](https://arxiv.org/abs/2309.17342v1) / [FLMR `17133`](https://arxiv.org/abs/2309.17133v1) | FreeSel 无每轮重训地用通用模型视觉表示提议标注样本，但[公开 09-28 项目说明](https://raw.githubusercontent.com/yichen928/FreeSel/e57c752e19d90b74a479cee02defe07eec748ff6/README.md) 及更早 [GEAL `2112.07963`](https://arxiv.org/abs/2112.07963v1) 已有同一核心主张；不重复收。若正式确版公告和新增组合对照可查，只核语义 pattern 及真实标注预算差额。FLMR 把细粒度视觉及文本匹配延迟到多向量阶段；[原消费系统父 README](https://raw.githubusercontent.com/LinWeizheDragon/Retrieval-Augmented-Visual-Question-Answering/6ee1afe4e9378dd78bd786a0575c1984de1aa4c5/README.md) 是 2022 RA-VQA，同仓本窗 star 不能证明改造已发；只待同 ID 原榜、作者新稿或可见的具体项目更新。 |
| [HoloAssist `17024`](https://arxiv.org/abs/2309.17024v1) | [Microsoft 出版记录](https://www.microsoft.com/en-us/research/publication/holoassist-an-egocentric-human-interaction-dataset-for-interactive-ai-assistants-in-the-real-world/)标 `September 2023`，与 [ICCV 原政策](https://iccv2023.thecvf.com/policies-361500-2-20-15.php) 的主会会前公开一致。同期两份主材料共有 166h、350 对和 mistake/intervention/hand 三任务，[10-05 作者博客](https://www.microsoft.com/en-us/research/blog/holoassist-a-multimodal-dataset-for-next-gen-ai-copilots-for-the-physical-world/)是说明；只按当窗独有新增标注或受控干预结果重开，不把开会或 arXiv 登记当核心首发。 |
| [LVD `17444`](https://arxiv.org/abs/2309.17444v1) | 文本先变为时间变化的布局，再指导视频降噪，区别于 [LMD `2305.13655`](https://arxiv.org/abs/2305.13655v1) 的图像兄弟分支，并不证明可模拟物理。作者原项目页现有例证，独立仓公开创建 10-02 17:15Z 以后、北京次日，且项目早期页面无本窗时钟；查同 V1 日榜/作者发布再入选。 |

## 其余具名证据的恢复边界

下列题摘已识别可能改变的决定，不把日期未闭解释成缺乏贡献。除上述明确列源，其余均要先核同 `2309` ID 的同期榜单/有权日期记录；不以补读更多结果表替代日期缺件。确版、后续重点如下：

| v1 | 待恢复的边界或现处置 |
| --- | --- |
| [Argumentative Reasoning `16938`](https://arxiv.org/abs/2309.16938v1) | 同语义而改 I/O 符号和抽象表示会影响归因；原题仅两个小任务，可信增量是抽象鲁棒性测法而非断言模型没有推理；待同版本日期。 |
| [Batch Calibration `17249`](https://arxiv.org/abs/2309.17249v1) / [DyVal `17167`](https://arxiv.org/abs/2309.17167v1) | 前者用真实一批的输出类边际替代虚拟 content-free 输入，要查标签分布/滞后统计；Google 解释 Blog 是 10-13。后者用 DAG 控制任务复杂度，需分动态改题与自动证明未污染；已有旧 [PromptBench](https://github.com/microsoft/promptbench) 公开仓，并不证明其此时版本包含同一生成器。 |
| [DRaFT `17400`](https://arxiv.org/abs/2309.17400v1) / [AdaDiff `17074`](https://arxiv.org/abs/2309.17074v1) | 初筛同列，后分别处置：DRaFT 已恢复同期 v1，入[报告](../../03/README.md)，最后 K 步限制的是反传而不减前向。AdaDiff 仍缺自身原件日期；按扩散 step 的不确定性决定继续多深，非省略全部噪声调度步。保留 v1 名称 DeeDiff 与现索引 AdaDiff 的区别，不能移植当前摘要。 |
| [MPSC `17272`](https://arxiv.org/abs/2309.17272v1) / [RAFA `17382`](https://arxiv.org/abs/2309.17382v1) | 普通代码解、规格和测试三种视角相互约束，不当生成测试已有第三方判定权；长计划、短执行、取反馈再计划是 RAFA 的 rollout 边界，理论依赖 Bayesian 环境和可学习/规划 oracle，不能外推任意真实环境样本复杂度。 |
| [AdaRefiner `17176`](https://arxiv.org/abs/2309.17176v1) / [Suspicion-Agent `17277`](https://arxiv.org/abs/2309.17277v1) | 前者小适配 LM 用 RL 的任务反馈再解释指令，有可控游戏场景可定点核；后一篇主要是三种牌局中给 GPT-4 角色、观测、对手策略问法，未控制重新规划对实际行动预算的独立增量，暂不收，非一般 agent 可靠性证据。 |
| [RLCF `17078`](https://arxiv.org/abs/2309.17078v1) / [Tree Cross Attention `17388`](https://arxiv.org/abs/2309.17388v1) | 邻近文档组的相对区分而非全局通用相关度，可改变检索生成的数据训练目标；树上路由只按请求取对数数量的 token，不能等同总构建、候选存储都对数或直接适用自回归 KV；待日期定点。 |
| [Gaudi `16976`](https://arxiv.org/abs/2309.16976v1) / [Flux `17420`](https://arxiv.org/abs/2309.17420v1) | 前者 MME/TPC 不同算子瓶颈确有 profiling 设计，若恢复公告按端到端与算子配置分开复核；后者同一个 Flux 作业层次做 Kubernetes 调度，正文候选性的未决是 GPU 集体工作负载是否有代表性，而非泛 Kubernetes 演示即算 LLM 扩展性。 |
| [Promptbreeder `16797`](https://arxiv.org/abs/2309.16797v1) | 初查 DeepMind 官网猜测入口未命中；后由 [单页 v1](DISCOVERY.md#同期单页定点恢复)解决日期并准入。把优化目标、候选生成器、held-out 和 API 算力分账。 |
| [GAIA-1 `17080`](https://arxiv.org/abs/2309.17080v1) | 原先只有六月预告和次日 Wayve 新闻稿；单页实捕纠正 arXiv 日期，准入可分辨的低频图像 token 转移和高频视频读出接口，见[报告](../../03/README.md)，不重收六月能力展示。 |
| [GPT-4V preliminary `17421`](https://arxiv.org/html/2309.17421v1) | [单页 v1](DISCOVERY.md#同期单页定点恢复)已确在北京 10-02。确版 [§1.2](https://arxiv.org/html/2309.17421v1#S1.SS2) 的研究是选例定性探测；§2.3、§3.2、§5 的交错输入和视觉指代样例没有固定任务人口、交叉控制输入顺序与内容的可比协议，或模型实现增量。不是厂商模型/接口首发，不评分、不入 §3；该材料按贡献层排除，不再保留日期待办。 |
| [ALERT `2212.08286v2`](https://arxiv.org/abs/2212.08286v2) | [08-16 回放](https://web.archive.org/web/20230816012315id_/http://arxiv.org/abs/2212.08286)已公开同 v2。10-02 OAI 时间只给元数据记录；无同窗重要版本差分，已关闭具名替换线索，不对完整 Replacement 榜下结论。 |
| [MixQuant `17341`](https://arxiv.org/abs/2309.17341v1) / [长文摘要 `16781`](https://arxiv.org/abs/2309.16781v1) | 前者按量化舍入误差选择层级位宽，主要证据是 BRECQ/CNN 分类，不签生成质量或硬件实现，本轮不引入更细的量化章节；后者是 PubMed 的 LED 过滤与实体指标，观测未分开跨域泛化或新的可核生成机制，不纳入。 |
| [模型编辑 `17410`](https://arxiv.org/abs/2309.17410v1) | 安全信号排除项，结论只提示参数编辑效果不能当作彻底删除的认证；其余内容包含提高有害行为能力的评测，不记录技术做法、样例或复现；如有独立本窗防御发布，限非操作边界复核。 |

已收三篇首批窗口研究及两篇作者制品的详证不在本表重复；本次单页定点恢复只补充上列具体处置。ONNXExplainer、6G Edge 和 SEED-LLaMA 等有具体排除说明在 [DISCOVERY](DISCOVERY.md)。仍无本窗独立公开件的其他具名项，只按各自原件恢复条件重开；本账不声称已覆盖同批所有类目或全部替换稿。

上述仍缺日期的具名项已经逐 ID 试过 [23 项的档案定位](DISCOVERY.md#其余具名身份的档案定位)。Wayback 新查询受限，Common Crawl 的定点探测未返回可用索引；无新增同期原件。先前足以排除核心内容复收的早期制品和定性/范围排除保留原处置；只有同 ID 的公告、同期可读正文或独立可计时公开制品，才会更改日期保留或启动证据差额判断。
