# 2025-04-30 Daily：原榜、主题及修订交接

作者 Harvey。只处理北京时间 2025-04-29，即 UTC `[2025-04-28T16:00:00Z,2025-04-29T16:00:00Z)`。原件暂存 `/private/tmp/aisd-0430.RsRVS5/`；不用 Catchup，不访问暂停的混元。

## 实际 arXiv 公告

- [前状态 04-29 02:58:23Z](https://web.archive.org/web/20250429025823id_/https://arxiv.org/list/cs/new) 北京 10:58:23，页头 Monday 28，New 356／Cross 40／Replacement 252；SHA-256 `48b926c8357e153b4bf524595ec4676640e90b6ba2f541c19bd42180def75026`。请求 03:11 的回放会 302 到 03:16，不当另一份早状态。
- [Tuesday 29 首个实取样 03:16:14Z](https://web.archive.org/web/20250429031614id_/https://arxiv.org/list/cs/new)（北京 11:16:14），[05:37:20Z](https://web.archive.org/web/20250429053720id_/https://arxiv.org/list/cs/new) 及[晚窗 15:45:45Z](https://web.archive.org/web/20250429154545id_/https://arxiv.org/list/cs/new) 均为同一 3,823,672 B 原件，SHA-256 `2c7446590018eba469ac9d0e567b601aed5ddfd320cb1f4103e90bfc12b9cf2e`，New 690／Cross 85／Replacement 519；合计 1,294 原始条目，不是入选数。按官方日程 Monday 20:00 EDT 最早对应北京周二 08:00；换页时点只记实际两档之间，不把档案时间写成实际公告时分。
- [邻后 04-30 02:24:03Z](https://web.archive.org/web/20250430022403id_/https://arxiv.org/list/cs/new) 已为 Wednesday 30，SHA-256 `710b07a39d10ff17c88217cc98833a27c17e8fd958e95f7e9475162f0503e95e`，2,294,631 B。CDX 只定位这些实际原档，不取代页头及版本。旧 Monday 总榜不重新筛首发；发现较早原件冲突仅定点判归。
- 本批浏览实际 New/Cross 的预填充/解码、GPU 资源、expert 复制和 optimizer 状态、后训练目标、Agent 长期记忆、视觉依赖等主题；后续再按系统/多模态/推理/训练同义项和具名修订补检，不展开全榜逐项任务。

## 首批拟入选

下列均已读原始完整题摘或发布正文。[独立准入回执](INDEPENDENT.md)已核窗口、身份、准入差额及 #535 代表排除；[正式作者证据](EVIDENCE.md)另待非作者回读。

| 固定原件 | 准入校准点 |
| --- | --- |
| [Qwen3 发布原文](https://qwenlm.github.io/blog/qwen3/) | 原 HTML 官文日期 `2025-04-29T04:00:00+08:00`。同权重内双模式由联合后训练和模板两侧约束，需分模式选择、生成预算与总质量；Dense/MoE 参数、预训练与部署不是同一个因果。后出 [5 月技术报告](https://arxiv.org/abs/2505.09388v1) 不补写本窗证据。 |
| [#29 VCBench v1](https://arxiv.org/html/2504.18589v1) | 用显式多图依赖检查视觉数学评价，比较多图/单图条件，避免将降低信息量与单一视图容器区别偷换。 |
| [#411 Mem0 v1](https://arxiv.org/html/2504.19413v1) | 表示从对话提取到更新，再到关系图变体和读取；核质量分项/检索与端到端时间的分母，区别论文首发与已有产品。 |
| [#463 Bullet v1](https://arxiv.org/html/2504.19516v1) | 同卡令 prefill/decode 重叠并对阶段动态分配计算，需验证预测器、实际竞争及 SLO 配对。 |
| [#504 GVPO v1](https://arxiv.org/html/2504.19599v1) | 从指定 KL 正则最优分布构造组内隐式奖励差；证明条件精读，不把固定最优分布命题解释为神经参数优化收敛、任意离线数据或实测稳定性。 |
| [#618 semi-PD v1](https://arxiv.org/html/2504.19867v1) | 计算阶段划分与权重/KV 共用分开，比较与 Bullet 不同的内存、角色及工作负载约束。 |
| [#634 SwiftMoE v1](https://arxiv.org/html/2504.19925v1) | optimizer 固定分片，专家参数复制随负载调整；重用参数更新通信而非迁移优化器。核通信量、收敛和热门专家漂移。 |

## 代表排除与时钟反例

- [#535 无线网络 MoE 综述 v1](https://arxiv.org/html/2504.19660v1)：完整题摘为将既有 gating / MoE 应用于无线网络信道、资源管理和物理层等分类，不新增大模型路由或训练系统机制；普通范围排除。
- #37 `2504.18598` 具名安全边界：题目已明确是构造 MoE 后门及路由触发；不采为良性系统机制，不追踪方法/资产，不将不采到的内容解读为攻防有效。原榜同类只按安全边界定点处理。
- [MiMo 官方项目](https://github.com/XiaomiMiMo/MiMo) 新闻将 release 标为 2025-04-30；[官方 MiMo-7B-RL 资产元数据](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) 原始 `createdAt=2025-04-29T23:48:55.000Z` 即北京 04-30 07:48:55，仅为该工件创建时间；UTC 的 29 日不能算本窗。
- [LlamaCon 总公告](https://ai.meta.com/blog/llamacon-llama-news/) 与[防护工具原公告](https://ai.meta.com/blog/ai-defenders-program-llama-protection-tools)各自只标 04-29，不以会务时钟替官文，也不将 Llama API、应用、模型卡和防护论文混为一个事件。Llama 4 旧模型不是此日首发；另有 [LlamaFirewall 05 月 arXiv](https://arxiv.org/abs/2505.03574v1)，不能作本窗正文引用。

## Meta 原件的时钟与范围

- **总公告、Llama API：** 实取总公告 177,690 B，SHA-256 `95d0044346dbb29d10d19d3c304bd9113c2bb856eb282ebd39ff60714a2ea86f`；[同正文最邻回放](https://web.archive.org/web/20250429173706id_/https://ai.meta.com/blog/llamacon-llama-news/) 为 04-29 17:37:06Z，即北京 04-30 01:37:06，页面仍只给 04-29，抓取时间不是首次发布。按官文日级记录它的 limited preview 宣告，不填时分，也不当作现场同一时刻或服务 GA。该公告说数据生成、微调、评价与导出可由预览访问，未披露调度机制、租户约束或等条件成本，先作代表性范围关闭，不将合作名单、开放工具名或旧 Llama 4 重计。
- **Meta AI App：** [同正文英文官方原件](https://about.fb.com/news/2025/04/introducing-meta-ai-app-new-way-access-ai-assistant/) 的 `article:published_time` 与 JSON-LD 均为 04-29 15:00:54Z，即北京 04-29 23:00:54。首版产品、记忆/语音 demo 属发布，未给对照下的记忆状态或全双工推理实现，不由产品说明授系统增量或延迟。与 Llama API 总公告不是同正文，时钟不能互用。
- **防护论文与工件：** [FAIR Publications p8](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=8) 把同标题、同链接列作 04-28（原 HTML 282,453 B，SHA-256 `dfa3058e3e463fe366ced862abc6fc4c730c1cf512e50c9dec22a005e447ef1b`），[直达论文卡](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) 则标 04-29。不能凭猜测补时区解冲突。当前链接 PDF 实取 1,221,866 B、SHA-256 `e263c86a55102840f0056eac7f942f74e68923cdbd204fcb4220d4e673f1cbd6`，封面 29 April 而 CreationDate/ModDate 均 2025-05-05 22:14:30Z，不能当作 04-29 版技术稿。[PurpleLlama 具名 release commit](https://github.com/meta-llama/PurpleLlama/commit/cd9fe65792343c285730c967f888a7373d7e6c17) 的 committer UTC 04-29 17:31:47，北京 04-30 01:31:47；该精确工件不能早于此时，不替官文定时。当前可用官文只支持分层在线防御的发布说明，不采用攻击样例、不把晚稿效果补入本窗；需同版技术材料的当窗原件或权威首发字段定点重开。
- **旧链接恢复尝试：** [直达卡的 04-30 15:48:32Z 邻后实档](https://web.archive.org/web/20250430154832id_/https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) 44,604 B gzip、SHA-256 `6430b8a5461db45329cacd686df5655e2d33256ae7b4341f81aa0ff5f1b09d43`，仍只标 04-29，实际指向不同的 `492399365_1018283513582575_971313184501574180_n.pdf`。按回放中的完整原链接请求该附件的同期档，返回 404；不重试过期链接或用五月 PDF 补，保存可定点重开的具体文件身份。
- [Google Phonemes 04-29 官卡](https://deepmind.google/research/publications/114003/) 对应同核心 [2024 v1](https://arxiv.org/abs/2411.02398v1) 与 [NAACL 正文](https://aclanthology.org/2025.naacl-long.599/)，不将重列日期算首发。 [OpenAI GPT-4o 说明](https://openai.com/index/sycophancy-in-gpt-4o/) 的[同源 RSS 时钟](SOURCES.md)折北京 04-30 02:00，窗外；不据正文日期推回实际回滚开始时刻。

## 主题补检与第二批准入

在上面同一份原榜中，定点追平行 draft、thought-level selection、计算/通信交叠、激活稀疏和视觉动作 token。以下四个编号均实读原榜完整题摘与精确 v1 机制段；[独立准入](INDEPENDENT.md#后四项准入与阈值定点)已按原评分通过 4/4，[作者正式证据](EVIDENCE.md#第二批正式作者证据)已保存，独立正式回读另行。供非作者回读的原 HTML 仍在本日缓存根，文件名为完整 arXiv 版本号加 `.html`。

| 原榜材料 | 本轮具体差额与拟审读口 |
| --- | --- |
| New #25 [PARD v1](https://arxiv.org/html/2504.18583v1#S3) | **2+2+2=6，标准。** §3.1–3.2 用占位 token 断开草稿位置间的生成依赖，配合 mask/条件丢弃训练和 LoRA，不要求目标模型改为并行解码。核一次 draft forward 的接受长度、target verification 与 adapter 费用，不把训练端占位视为目标模型分布等价。SHA-256 `9dc7c7d3bf834a31dcb024667b9c7bb68ef101d420b2abb624a380a837434bfe`。 |
| New #264 [SCoT v1](https://arxiv.org/html/2504.19095v1#S3.SS4) | **2+1+2=5，标准。** §3.2–3.4 由小模型出整条思路，另适配的选稿器读全部草稿，用独立的“全错”选项触发目标模型重想；采一条再生成答案不是 token rejection sampling，保草稿和选稿全费、选择失败与同 quality 对照。SHA-256 `41e12743cf3865b4a8634529e181e03fb374d98f672cc2f5bb5eea46dec66ce1`。 |
| New #423 [Triton-distributed v1](https://arxiv.org/html/2504.19442v1#S3) | **3+2+2=7，深入。** 对称内存及 NVSHMEM/ROCSHMEM 的信号接口接到 tile consumer；`wait` 产生 token、`consume_token` 约束该 tile 的 load。核真实顺序、资源争用与拓扑/collective 比较；不以已有项目知名度给分，也不把某次测试视为任意跨节点收益。SHA-256 `6f2aa8ff2d18918c76bd8df95164ca73094c145f91f7da7e8f5494a0016e6d86`。 |
| New #613 [NORA v1](https://arxiv.org/html/2504.19854v1#S3.SS1) | **2+1+2=5，标准。** §3.1–3.3 的小 VLM 接 action tokenizer、同一 next-token loss；基础用单视觉帧、chunk size 1，NORA-Long 另行适配，不将 970k 示教宣传、视觉骨干、tokenizer 或闭环成本当已分离因果。对照限 LIBERO 与受测 WidowX。SHA-256 `81f5677d643354c52c485727830b8f8da8ee264a2db10574103a4fd8e7baa912`。 |

- New #429 [R-Sparse v1](https://arxiv.org/html/2504.19449v1) 有技术贡献，但与 [ICLR 官方 proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/c0c165157df7e3082f9c6d70d3a4b6e9-Paper-Conference.pdf) 同族。实取 9,765,797 B、SHA-256 `d473dd05be939beb27f1d9a136f1a9a351c7f2feaf65d48a45f660b9093099c1`，定点读 pp.1、5、8–9：输入激活加低秩残支、主对照与 50%/43% 概括已在会议正文，v1 未见改变本日拟采用命题。PDF 创建日不是公开日，proceedings 没有可用首公开日字段，OpenReview forum 有验证页，不重试或绕过。此版本不晋级；只有官方首公开日或实质新增可定点重开，不改旧日期。

## 具名 Replacement 差分

从实际 Tuesday 的 Replacement 段取编号；用当窗精确版对紧邻旧版，仅比较相应信号。另用原榜 comments 中的纠错、撤回、补试等措辞查漏，再按主题和题摘筛范围。六项实取相邻版，正规化抽取标题、正文段、表格单元、图注后回读变化；其余 Replacement 不作全文队列。此方法不是代码或实验复现。

| 原榜材料 | 实取差异与处置 |
| --- | --- |
| #832 UPD [v2](https://arxiv.org/html/2403.20331v2) → [v3](https://arxiv.org/html/2403.20331v3#S0.F1) | 榜面明示 Figure 1 纠错。两版结构化文本、表单元、图注无差；两份 [v2 图件](https://arxiv.org/html/2403.20331v2/teaser.png)／[v3 图件](https://arxiv.org/html/2403.20331v3/teaser.png) 实开，742,955／751,241 B，SHA-256 `8cf31af43c6c94c51f45f14880657c3bf982c1f1dd65e5e0571bb08d0cf7cae9`／`a525589e153ab9a6beafac9c37518f598585093087124d033ed42fdd6f975b33`。版面及雷达图位置确有变化，三种任务示例、legend、图注及正文结论未见变；不从画面反推单点数值。保图件纠错，不重录为新机制；需非作者定点复核。 |
| #934 ShadowKV [v2](https://arxiv.org/html/2410.21465v2) → [v3](https://arxiv.org/html/2410.21465v3) | 摘要、算法、评测段、表单元与图注的文字差分为零；前置 Project Page 路径由 `bytedance/ShadowKV` 改为 `ByteDance-Seed/ShadowKV`，不是换算法、基线或数值。不重计，不使用其他日报补证。 |
| #1070 OpenVLA-OFT [v1](https://arxiv.org/html/2502.19645v1#S5.T2) → [v2](https://arxiv.org/html/2502.19645v2#S5.T2) | **实质修订**：Table II 新增同训练步数的测试去噪 sweep 和 LIBERO-Long SR，附录加入合训、FiLM 与 BridgeData V2 对照；不是只换 RSS 状态。受影响证据与 Ch26 比差见 [正式差分](EVIDENCE.md#openvla-oft-v2-实质修订)，请非作者定点核，不重计家族分。 |
| #1160 Tilus [v1](https://arxiv.org/html/2504.12984v1) → [v2](https://arxiv.org/html/2504.12984v2) | 精确 v2 将 “Tilus” 加至标题，归一正文段、表单元与图注未见改变；交叉引用随标题变化不构成内核、量化格式或比较结果的修订，不重计。 |
| #1163 Cognition Engineering [v2](https://arxiv.org/html/2504.13828v2) → [v3](https://arxiv.org/html/2504.13828v3) | 对“fix some errors”定点差分：v3 新增 §11/Table 11 对其他综述的范围比较；§5 更正长度符号、删一段 ISRL 伪代码，[Table 8](https://arxiv.org/html/2504.13828v3#S5.T8) 将 Xiong 条目的 RM 是否随轮更新改为否。后者是该综述分类的修正，不能替底层论文核实现；原 tutorial 训练曲线仍是同一组，不称新增控制变量实验。两版原 HTML SHA-256 为 `7b312399cbc5743f8a5586239f0590ffdc5bc12cdf72ff0b71d24a1871cdd8a9`／`62df179a5059013073fac96fe834363d3d1aa86474bf956764fce6ef7785e77a`。无新可采用的机制，不重计；请非作者核具名纠错。 |
| #1235 RMSProp 收敛 [v4](https://arxiv.org/html/2402.00389v4#Thmtheorem1) → [v5](https://arxiv.org/html/2402.00389v5#Thmtheorem1) | **实质修订**：Theorem 1 首项的噪声因子由 `√d‖σ‖₂` 换为 `‖σ‖₁`（都在平方根内）；保留第二项、常数的二范数依赖与初始化条件。见 [正式差分](EVIDENCE.md#rmsprop-v5-理论修订)，不重复评分。 |

纠错/撤回分层样本：#1164 原榜作者明确撤回、无入选或 Books；#976 原榜修订说明只补 grant number，不追漏洞/攻击材料，不把资助勘误写成检测改进；#1009 是古代簿记数字标注纠正后的领域重训，不是基础模型或系统机制；#1292 是量子纠错实验勘误，超当前范围。其余正常标题主题和范围抽样见本档上文；不称跨全部撤回或全部纠错事件查全。

## 检索与系统补检停点

只复用上述实际 Tuesday 的 New/Cross，补检检索表示（embedding、chunking、retrieval-augmented、agent memory）、运行时（serving、draft、kernel、GPU、collective、compiler），以及 `cs.IR` 和 `cs.AR/cs.PL/cs.OS/cs.PF` 相关标题。关键词仅定位，按完整原榜题摘要点、精确稿和设计差额判断；未重新抓公告、未开其他日期。

| 原榜样本 | 实际处置 |
| --- | --- |
| New #575 [Reconstructing Context v1](https://arxiv.org/html/2504.19754v1) | **拟收，2+1+2=5，作者标准证据就绪，待非作者准入与证据。** 受控固定边界组的 late chunking 反向足以改变验收要求；另一个同子集的 contextual 整栈对照不单归切分。原榜与精确 v1 已核，[KEIR 官页](https://keir-ecir2025.github.io/#program)的 04-10 排会和题名不是早版正文，修订后 [Springer 章节](https://link.springer.com/chapter/10.1007/978-3-032-02899-0_1) First Online 为 10-18。这里只认本窗公告中的精确稿，不把会务日当首公开正文，也不借 10 月内容填技术证据。若出现会务时期带技术正文的公开原件，定点回核归属及差额。 |
| New #266 [FedE4RAG v1](https://arxiv.org/html/2504.19101v1) | **具名排除。** §§IV–VI 实见本地 embedding 训练、蒸馏、加密梯度聚合；主要验证基于五家企业共 51 份金融文档及生成的问句/块，检索对照不能把组合收益单归蒸馏或加密。保护的是声明聚合角色的更新读口，训练问句还用外部模型生成，部署问答也不是同一加密通路。没有足以改变已有联邦/检索设计选择的分离证据或端到端隐私测量。v1 HTML 468,321 B，SHA-256 `e45eec6f2cff0de9f2c7c565cfe809e5ff1950227da9d7775e90abc42b1a6665`。 |
| New #558 [Taming the Titans](https://arxiv.org/abs/2504.19720v1) | 原榜完整题摘是实例到集群的现有推理系统归纳；未给新调度机制或用于推翻既有结论的对照。作为综述范围样本，不按其参考文献扩候选链。 |
| New #165 [A Simple Ensemble Strategy](https://arxiv.org/abs/2504.18884v1)、#190 [MTCSC](https://arxiv.org/abs/2504.18938v1) | 已读两份原榜完整题摘。前者是情感分类重复推理投票与单大模型的局部对照，不给预算匹配或通用不确定性接口；后者是拼写/ASR 文本纠错的领域检索和长度修整，未建立基础检索的通用增量。抽检普通排除可按系统综述、评价和领域应用分层。 |

停在已列原榜切片、六组精确修订与本日已触发的源；不据未命中的主题或未全文重读的宽榜证明“无遗漏”。
