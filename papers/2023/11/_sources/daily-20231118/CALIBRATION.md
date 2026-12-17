# 2023-11-18｜独立语义复核

**整日报证据终核通过，可交主对话签收。Ch37 写后独立复核继续有效。** 对象为 [11-18 正文](../../18/README.md) 和 [DISCOVERY](DISCOVERY.md) 的 56 族作者实改稿。按给定最小必要范围复核新增和纠错，复用前轮未变化的实核结论；不重做 Ch37 POST。正文 §6 由主对话签，非作者只写本回执。

## 56 族终核与签收条件

- §3 与 §4 的实际标题和精确版本链接一一对应：47 首版或首次公开、8 重要修订、1 兼容。九个待处置事件及 #298 都有实际证据段与 Books 决定。重读了 UFOGen 的四步反侧、FITO 的全体/错误子集、Striped Attention 的算术/布局/小块反侧、ARES 的目标人口校正、OdysseyLLM 的权重编码与 kernel/整链分账、Retrieval 的目标投影、两份 Emu 原件和 #342 的第一父兼容差额。Emu Video 的 70.5% / 63.3% 是同窗官方 PDF p.6/Table 1(a) 两项偏好；Emu Edit/#405 和 #342 的源/合并仍分别只计一族。
- DocMath-Eval 实际纳入 §3/4 和 DISCOVERY 的改判记录，局限于同 CompLong 固定答题模型的 Ada→oracle，保留 13.3→17.0、21.7→29.4、剩余错误及非等预算，不按四组差异归因长度。Retrieval v1 现只写论文的 WikiText，不再补 `-103`；§3.1–3.2 确实固定输出层参数，以 kNN-LM 分布作诊断目标，16.70 不当可独立训练的结果。Semantic Parsing 排版残片已去、数字未改；#85 实改已承认同题对照，只限三类条件不可合并归因。Meta 当窗精选首页已补到 §2 和 DISCOVERY，不混作 FAIR 完整目录。
- **更正本回执先前的 #515 HTML 图号。** 独立重取 [arXiv 精确 v2 PDF](https://arxiv.org/pdf/2305.11860v2)，22 页、1,239,759 B、SHA-256 `4370be1095eba6e04c8073e88abd0e790db9c2415e089b4a9fa90e10eb6a814c`。§5.2 与 p.8/Fig. 3、App. C.1 与 p.20/Fig. 5 是等平均采样成本比较；p.7/Fig. 2 是阈值，p.8/Fig. 4 和 p.21/Fig. 6 是三种停止规则。撤回先用 HTML 得到的 Figs. 4/6 定位；当前 README 和 DISCOVERY 已按 PDF 订正，预算仍只指平均样本数。
- Books 三处实际行已分别写 `TRAIN-TENSOR-PARALLEL`、`PLATFORM-EVALUATION-SYSTEM`、`INFER-TENSORRT-LLM` 及具体章节。Ch66 的分维评分与总体人标残差校正、Ch49 的低位表示/实际算术消费者和局部/整链收益边界支持 ARES、OdysseyLLM 的「已有覆盖」，不需新稿。Ch37 只复用本回执此前的写后结论。
- §5 的编辑性回核已完成。签收时将「交独立回核」收据移至 §6，正文 §5 明示机构历史档、Seed 差额、SC23 HMEM/Groq、Cross #441 都是本窗终态保留，不作候选、正面证据、Books 或无遗漏/保证依据；保留各具名重开条件，混元仍依授权暂停。它们不阻塞此次签收，不需要等待更多档案或再开本轮证据审阅。V3 及本地引用已核；本人未改报告状态或签 §6。

## Ch37 写后独立复核

**通过，只签 `TRAIN-TENSOR-PARALLEL` 的实际 Books 写后，不签日报。** 实看主会话未暂存的 `git diff` 和 [Ch37 实际新增](../../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界)：只新增两段，位于 SP/CP 分工之后、原有 LongVILA 展开段之前；两侧未变。《ROADMAP》该 owner 承担并行布局而非改写 Ch22 通用可见性。

- 复算 `1+2+3+4=10`、`5+6+7+8=26`，按原位置奇偶 `1+3+5+7=16`、`2+4+6+8=20`，各方案总数均 36。示意是合法 Q–K 对和计算不均，不是 GPU 实测或精确每轮耗时；两 rank 奇偶确是论文 residue-mod-rank 规则的一种。原全局 mask、位置 ID、训练目标随重排对齐，解耦了布局与因果语义，没有承诺 bitwise 一致，也没有从份额更均衡推出总复杂度或通信量下降。
- 对照 [v1 精确版](https://arxiv.org/html/2311.09431v1) §2.2、§3.1–3.2/Figs. 5–6：1B、262,144 tokens、8×A100-80GB NVLink、mesh `(2,4)`，Figure 6 的 Ring/Striped 1,118/1,581 tokens/s 核对无误。Q/K/V 核心路径升为 FP32 buffer、GPU 核心矩阵乘为 TF32、其余普通算术 BF16，正文「大部分」表述准确；最小 GPU 每设备块 `4096×4096`、tile `2048×4096`，确无计算节省，未混入 TPU 的同位置反侧。重排、输出对齐、tile、拓扑及适合回退连续切分的条件均保留。
- 书稿相关 `git diff --check` 无空白错误；没有执行 kernel、训练或额外性能复现。未修改 Ch37 或任何共享文件。此 POST 不等待 Ampere 的正文改动，也不代报告的可执行待办。

## 前轮差异记录（已复看关闭）

- **普通待办仍可执行。** §5 首条是六篇 arXiv、两份 Meta 制品和 #342 的校准/定稿，不是外部缺档。以下九项均有足够准入的原始证据。请作者在 §3/4 给出逐项去留、确版最小证据和 Books 处置，在 §1/2/5 同步；不得只把「未完成」改为外部保留。九项都采纳则是 55 族（46 个首发、8 个重要修订、1 个兼容事件）；Emu Edit #405 不另计。若有不同处置，保留具体证据和理由，不以此数为配额。
- **§2 Meta 少了一条已可恢复的同期切片。** [11-17 04:33:23Z `research.facebook.com/` 原档](https://web.archive.org/web/20231117043323id_/https://research.facebook.com/) 在当窗：HTTP 200，解包 83,659 B，SHA-256 `0e9b6a6960cd8cfc5103f806861de4a56a6648fe49ad888ba5e97e5e65ee004e`。实为精选首页，六个旧 featured publication 卡以及旧博客入口，不见这两份 Emu，也没有可枚举当日发布列表；原目录 `/publications/`、`/blog/`、`/feed/` 和 `ai.meta.com/research/`、旧 `ai.facebook.com/research/` 精确窗 CDX 实空。强制回放 `ai.meta.com/research/` 跳到 11-22，不能借作当窗。请把不同主机/入口分开；两份具名原稿可判，FAIR 全部相关目录仍只在同窗可枚举来源恢复时重开。
- **#515 Adaptive-Consistency 的来源格式曾混用。** 以上面重新取得的精确 v2 PDF 为准，§5.2/Fig. 3 与 App. C.1/Fig. 5 已实改正确，旧回执的 HTML 图号撤回。GSM8K 平均约 10 次时的局部结果可以保留。Semantic Parsing 原有裸 `</n+` 排版残片已删，数字未改。
- **#298 DocMath-Eval 需重判，不可仅凭四组题库混杂排除。** [v1 Tables 3–4](https://arxiv.org/html/2311.09805v1) 在相同 `CompLong` 子集、固定 CoT 答题模型下切换证据：top-10 Ada→标注证据 oracle，Llama-2-70B 13.3→17.0、GPT-3.5 21.7→29.4。给足标注证据后仍有大量错误；应将证据可见性与下游表格/数值推理分别验，而不把长短人口和检索/推理相互扯平。建议 `2+2+2=6` 按这条局部诊断纳入、仅报告，标注 oracle 不是同预算可部署检索；若不纳入需回应 Table 4 的独立增量。若九项与 #298 均采纳，最终为 56 族。
- **#85 高信号排除的对照表述应收窄。** [v1 §§3–4/Figs. 4–6](https://arxiv.org/html/2311.09410v1) 有同任务题目的正误线索比较，以及同题相反观点的对照，不能称完全没有同题控制。三组社会观点、客观答题和仿写并非同一个因素实验；如维持排除，应明确它是既有迎合风险在不同设置中的窄诊断，未隔离跨设置的差额，也未验证新的纠正机制，不能抹掉同题结果。

## 窗口和来源

- 来源窗为 BJT `2023-11-17`，UTC `[2023-11-16T16:00Z, 2023-11-17T16:00Z)`。独立回放 [05:02:42Z](https://web.archive.org/web/20231117050242id_/https://arxiv.org/list/cs/new)、[15:40:32Z](https://web.archive.org/web/20231117154032id_/https://arxiv.org/list/cs/new) 两份原榜，解包哈希分别 `44720d42aec0e7827a0732309c8e997f0581ed12266a91df7d6df1add695c1a5`、`19052bfef2d13269683214aa7e6222e60e8181a42526e3ea3b3679ccc58f8e58`。三栏同日、序号与 ID 顺序相同：1–409 New、410–450 Cross、451–637 Replace；同期名义时钟 BJT 周五 09:00，不冒充单篇实际发布时间。按训练、系统、多模态、Agent/RAG/评价主题读完整题摘和定点证据；不把宽榜当逐条全文任务，未逐篇审阅无关材料，未用 Catchup。
- OpenAI 的两份 [01:43:25Z](https://web.archive.org/web/20231117014325id_/https://openai.com/research/_payload.js)、[12:55:39Z](https://web.archive.org/web/20231117125539id_/https://openai.com/research/_payload.js) 当窗载荷各解包 199,791 B，独立哈希与 DISCOVERY 相符；各 20 个日期从 2023-10-03 往前，没有 11-17。非技术人事事件不计，不声称其他目录为零。Seed 原 API 不加 locale 查询参数、使用 `x-tt-locale: US`，解包 29,248 B、声明 12/实际 11、空 token/`has_more=false`；差一实体须等具名身份或同期目录，不由当前日期字段倒推首发。历史其余目录的 exact CDX 空不是机构发稿零；混元未访问。
- GitHub 当窗 API 独立实见 Qwen、CogVLM、ERNIE 所查默认支为空，DeepSeek-Coder 一条仅 README 新写支持语言；Qwen-VL `master` 提交页回显原日期、`commitGroups=[]`、`filters.pagination.hasNextPage=false`。ChatGLM3 两条是同一源提交/合并。结果只限这些可枚举分支，不代机构发布。DeepMind 具名社会智能文是观点和既有结果讨论，不当新训练机制。
- [SC23 HMEM 日程](https://hmem-workshop.github.io/hmem2023/#program)确有 08:40–09:30 MST，只有 08:40–09:00 在窗。Calculon 的 [Zenodo 预存制品](https://zenodo.org/records/8223205)、VENOM 与 FANNS 早稿足以阻止按现场日期重计；海报的规模是推演而非实测。Groq Strong Scaling 仍不能从既有静态通信设计、产品公告或本届会程推出全新跨芯片运行证据。恢复仅在同期可定位的 keynote 前段原件、或同版 Groq 讲义/可比实测出现时进行，保留为附加出处，不算正面证据。
- **Cross #441 可保留而不阻塞其他项。** [2022 官方接收](https://score-based-methods-workshop.github.io/accepted/)和[作者页面](https://kevinwli.net/_pages/publication.html)均链接同一 `eSZqaIrDLZR`，对应 [2023 arXiv v1](https://arxiv.org/html/2311.09952v1) 的作者与核心主张。独立试 OpenReview PDF、旧 API attachment 和 note 均 403；旧摘要和 2023 Fig. 3 不足以判断新增实验。只在收到可核的 2022 原 PDF/同版归档后做图与条件差额，不重复问相同页或把后来的索引当首发。

## 首批九事件：可以处置

| 材料 | 独立判断及最小证据 |
| --- | --- |
| #27 [UFOGen v1](https://arxiv.org/html/2311.09257v1) | 建议 `2+2+2=6`。§4 与 Table 4 的同目标设计消融区分一步可用性和多步表现；在 4 步反有 SIDDM FID 21.7 对 UFOGen 22.1（越低越好）。Table 1 的 InstaFlow 数据引用他稿，不能从 0.09 s 声称等环境整链净快，也不把一次去噪前向当训练或编解码成本。 |
| #52 [FITO v1](https://arxiv.org/html/2311.09336v1) | 建议 `2+2+2=6`。Tables 1/2 是段级评价和跨度检测，Table 3 才是全测试人口的贪心改写；选出的错误子集在 Table 4，Table 5 又换采样和迭代次数。不能用条件增益代整体或等调用；可保留诊断字段和修复接受分别验证。 |
| #90 [Striped Attention v1](https://arxiv.org/pdf/2311.09431v1) | 建议 `3+2+2=7` 深审。§2、§3 和 Fig. 6：连续分片令因果三角的有效计算不均，交错原全局位置保持因果支持，不降低总复杂度。1B、262,144 tokens、8×A100-80GB/NVLink、mesh `(2,4)` 的 Ring→Striped 为 1,118→1,581 tokens/s；GPU 核心 attention 矩阵乘用 TF32，不称纯 BF16，最小 GPU 块无计算节省。Ch37 实际写后见上。 |
| #113 [ARES v1](https://arxiv.org/html/2311.09476v1) | 建议 `2+2+2=6`，Books 已有覆盖。§3.3、§5.2–5.3/Tables 2–3：三个分维 judge 与 PPI 人工校正分工，少量人标仍是输入；跨域不能假定可迁移，强跨域如 XGLUE 所测两维 Kendall τ 约 0.33。所测 100–150 左右标注数是局部规模，不是通用保证或单实例置信。 |
| #153 [OdysseyLLM v1](https://arxiv.org/html/2311.09550v1) | 建议 `3+2+2=7` 深审。§5.3/Fig. 5 把部分编码工作移到离线，设备端 INT4 权重转换给 INT8 Tensor Core；§6/Figs. 6–7 分开模型端到端与矩阵计时，Fig. 7 是 TP4、batch 8、输入 1,024 的 LLaMA-2-70B GEMM，而 Fig. 1 是另一单 A100 LLaMA-13B 纸面设置。精度、量化补偿、内核路与 serving 配置不能相互冒名；不以一个局部数字支持生产 SLO。 |
| #187 [Retrieval Augmentation v1](https://arxiv.org/html/2311.09615v1) | 建议 `2+2+2=6`。§§3–5/Table 1，同 WikiText 条件的输出投影目标 16.70、kNN-LM 16.92、原 LM 20.13 PPL；末层可以拟合不证明同训练流程可达，作者的 MLP hurdle 也不是容量不足。Macondo 后续改变记忆/泛化条件，不以这一个实验排除其他模型的表达瓶颈。 |
| [Emu Video 当窗官方 PDF](https://web.archive.org/web/20231116194946id_/https://emu-video.metademolab.com/assets/emu_video.pdf) | 建议 `2+2+2=6`。§§3.1–3.2、§4.1/Table 1(a) 先生成首帧，再以首帧+文本合成视频；与仅文本直接生成的比较也改了可见条件，不能将全部偏好归因于多阶段训练或声明同算力。复算 29 页原件 `8f78483c…`；与另一材料 Emu Edit 分家，不凭论文后续索引重复计。 |
| [Emu Edit 当窗官方 PDF](https://web.archive.org/web/20231116200528id_/https://emu-edit.metademolab.com/assets/emu_edit.pdf) | 建议 `2+2+2=6`。§§4.2/5、Table 3：无任务 embedding、预测任务、真值任务的 CLIPdir 分别 0.104/0.117/0.119；无条件分支另训，不能把全部差值称固定权重纯推断控制。Fig. 6 未见任务的 `1/10/100` 样本、冻结 U-Net 只拟合新任务 embedding 是另一个协议。23 页 `70cccde0…`；#405 同一族，只计一次。两稿链接均实见于[同窗 Meta 作者 Blog](https://web.archive.org/web/20231116160117id_/https://ai.meta.com/blog/emu-text-to-video-generation-image-editing-research/)，当地日期与实际同窗公开链只支持日级归属，不断言精确首发秒。 |
| [ChatGLM3 #342 第一父差分](https://github.com/zai-org/ChatGLM3/commit/6619c7c8bf6e49a5b06ebe2ca901157b98aa3a3a.diff) | 建议 `2+2+1=5`，兼容事件仍深入。合并 05:10:50Z（13:10:50 BJT），第一父 `f823b4a3`，源 `5120067f` 同一事件；核了两版 HTTP 入口都是 `request.max_tokens or 1024`。helper 缺 key 默认 256、显式 `None` 不因这次修复变有效，移除原 `max_length` kwarg；独立真实增量为 `pydantic>=2.5.1`、验证/流式和非流式序列化接口迁移。顶层 Gradio pin 另变，不等测过的兼容矩阵。非新上下文上限、无运行复现，仅报告。 |

## 正文 46 项的确版核验

§3 和 §4 的 46 个原始 ID/版本逐一匹配。以下为每项的最小实际点读位置和关键反侧；除上文纠错，不要求扩大证据范围。

| 原稿项目 | 独立读到的证据 |
| --- | --- |
| Auto-ICL / Contrastive CoT / Symbol-LLM | v1 各 T1；生成/检索 68.1/75.7 的数据入口不同，正反示范有无关语言 80.2 的反归因，符号 T1/通用 T2/求解委派 T3 不共用分母。 |
| Privacy Abstraction / LongBoX / Random Search / Instruction-Label Bias | 各 v1：隐私 T2/T5 是 span/句检测对人评改写而非匿名；LongBoX T3 按任务有反向且不采临床结论；Random Search T4 有预算后选优，非随机一次；标签偏差 T1–2 隔开任务准确率与防御测量，不取测试操作。 |
| Pruned Hallucinations / Semantic Parsing / AGREE | 各 v1：剪枝 T2–4 区分自动忠实/重合与任务掉点；Semantic Parsing T2 固定 10 示例，SMCalFlow 0-C 的 7.3/28.0 与 Full DD 20.7/66.7 保留；AGREE T2 NQ 答案与 citation 同升但 ASQA 答案 41.5/41.5，不能拿引用结果代答案。 |
| Known/Unknown ICL / GistScore / Incremental Utility | 各 v1：T1 的 QUEST 并非一直赢；GistScore Fig. 2/App. T14 为 1,000 个选择样例的相对时长，不含训练或模型生成；Incremental Utility T3/6 的排序随任务和示例数变化，单示例增量无组合保证。 |
| OCKL / In-Context Libraries / R-Tuning | 各 v1：OCKL T1/T2 新知识 EM 和 KG 代理在去重流会反向；Libraries T3 GPT-3.5 说明条件 27.03% 对 18.39% 是不同分母；R-Tuning T4 ParaRel 的 76.44/74.61 是 AP，不是可部署拒答阈值。 |
| CDMPP / Lexical Shortlisting / Database QA | 各 v1：CDMPP Figs. 7/10 的跨模型与跨设备条件及采样费不同；Shortlisting T1 中文非 oracle 有不一致，不能称 exact 解码；DB QA T3 使用 161/200 可入上下文题、确定性 0.27/0.19 与解释 2.40/2.37 不共量纲。 |
| UnknownBench / Source Prompt / Calibration Data | 各 v1：UnknownBench T2 保留 12.1% 可答误拒及独立 65.1% 不可答拒答；Source Prompt T3 随机下游 75.88 高于手工 74.97，非语义归因；Calibration T1/App. C 每来源十套且模型/压缩方法有反侧，非全域排名。 |
| OrchestraLLM / OOD Dense Retrieval / Narcissistic Evaluators | 各 v1：Orchestra T2 的 JGA 54.27/52.02 与整测试集前向计算代理分列；OOD Retrieval T3 非对称全参的负例控制为 MS MARCO 31.1→33.2、BEIR 37.4→33.8；Narcissistic §4/T1 是同源偏好和人评一致两项而非单一归因。 |
| Defensive Demonstrations / Contamination / NLSI | 各 v1：防御只保留黑盒范围、受信数据和正常任务指标，未摘配置/材料；Contamination T1–4 的可见语料匹配、查询定义和行为代理不代训练血缘；NLSI T2 的 50.7/44.7/58.5 分属选择、解释、gold 解释，不授操作许可。 |
| Recursive Diversity / Watermark Trade-offs / SUQL | 各 v1：Diversity T1 同故事轨迹 PPL 14.1→2.70 不代表多样性上升；Watermark §4/Tables 1–4 分开分类尾部、短答、翻译/摘要，只核质量/检测边界；SUQL T2 55/100 指两类条件同时出现的单轮题，非查询等价率。 |
| AutoPlanBench / X-Mark / Graph Modalities / INTERVENOR | 各 v1：AutoPlanBench T3 的 0.95/0.90 与 0.70/0.75 给反向，VAL 只认符号规范；X-Mark T2 无水印 11.22 对最高列 9.17 的 GSM8K 反例，不抄实现或操作；Graph T4 PubMed 文本/图像 accuracy 0.83/0.79、拒答 0.08/0.19；INTERVENOR T4 同单轮 HumanEval 和 MBPP 方向不同，不比较不等预算多轮。 |
| DRESS / Decoding Tradeoffs / The Chosen One | 各 v1：DRESS §3.3–3.4、§4.2/4.7 T2/T6 分训练与会话反馈，评价有 GPT-4/参考资料，不取安全样例；Decoding v1 Table 1 区分 utility 和 base distribution；Chosen One Figs. 3/6/8 是自产视觉参照、身份/提示分别评，保留不收敛。 |
| #496 EvoPrompting / #507 Tractable Control | v2→v3 App. A.7/T4 NATS-Bench 新增受限对照且基线引用；v3→v4 p.4 上一步联合概率确由 `x_{t-1}` 改为 `x_{1:t-1}`，公式纠错不变出新算法。 |
| #515 Adaptive-Consistency / #522 BK-SDM | v1→v2 等平均样本数成立，精确 v2 PDF 的 Fig. 3/5 见以上更正；v2→v3 T5/Fig. 11 有量化的训练条件，T7/App. G 不把 Jetson、手机及 SD 版本/采样步数混合。 |
| #526 Prompt Tuning / #527 DynamicIR | v1→v2 App. C.4/Thm. 5 确加 next-token predictor 构造，连续 Lipschitz、固定长度且可专造，不授现实冻结模型通用性；v2→v3 T2 与推理段确加索引冷加载/在线分列、Contriever `faiss-cpu` 和 FLOPs 对墙钟反侧。 |
| #531 Match3 / #605 DiffNAS | v1→v2 Theorem 7 复查 `mpH` 从 `Ω(N)` 改 `Ω(N/log log N)`，附录 Eq. 3/Remark 1 的两层可解性在受限输入域，全文域仍为猜想；DiffNAS v1→v2 新「保证」措辞不能从块级代理推出，T1 的同 `ddim-100` 4.32 对教师 4.25 两版已有。 |

## 排除抽核与 Books 条件

- 补核 4 个有修订信号但未收的精确版本对：#565 `2308.16137v4→v5` 的长上下文结果表不变，主要致谢；#622 `2311.07622v1→v2` 表格重排/引用不等新视觉组合检索评价；#630 `2311.08562v1→v2` 说明项重述已有 Eq. 3，游戏结果不是新对照；#634 `2311.09000v1→v2` 的假前提、125 条真命题和 partial-support 早有。只核文字、结果表和相应差分，不称图片逐像素相同。八个已纳修订见上表。
- #80 是通用内存安全防御，不取漏洞复现；#152 SparseAuto §6.2/T1 的实际集合以通用稀疏张量为主，未见项目主线模型/算子的代表部署；#84 独立随机 Q/K 数值现象不证训练；#85/#298 见上文；#166 将工作笔记用于计划与反思但未提出可验的恢复或状态提交协议；#214 群体模拟不是可解释真实协作；#317 T3 的三跑总体正确率不隔离多约束的交互。#62/#91/#99/#363 只按范围/风险排除，不保存方法、攻击或样例；#268/#308/#319 只复核正文章节的防御/质量界，不读入可操作细节。未对其余低相关数百项作无差别全文检查。
- Books 除 #90 的主会话一次实际写入外，无其他已改内容交本轮 POST。Ch22「把序列计算分布到多设备」已有 K/V 环传、拓扑及通信权衡；Ch37 新段承载 causal 计算不均，保留既有两章分工。Ch66「自动 Metric 不必冒充人工判断，也可以用来减少人工样本」已有同人口人标残差修正、置信区间和分布漂移边界，#113 不需再写。#153 保留确版工程对照，作者须给 Books 决定，非作者无写入授权；不把深审等同已有写入。

**交接：** 改动行的独立证据复核已结束。签收时只处理上述 §5/§6 收尾；如以后取得 §5 指定的原件，只重开受影响项。
