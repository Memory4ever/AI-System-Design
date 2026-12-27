# 2023-06-20 历史 Daily：来源与筛选

作者：当前 06-20 执行线程。窗口：2023-06-19 北京时间整日（UTC 起点 06-18 16:00，终点 06-19 16:00 不含）。检查于 2026-12-21 +08:00。本文只记录本窗，不把论文提交、榜面公告、档案抓取和后续版本混成同一事件。

## SRC-ARXIV：官方榜恢复

恢复的是官方 `/list/cs/new` 同期页面（不是 Catchup）。[CDX 日期切片](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230618160000&to=20230619155959&output=json&fl=timestamp%2Coriginal%2Cdigest&filter=statuscode%3A200) 与四份正文分别提供如下止点：

| 抓取 UTC / 北京时间 | 实读榜 | 身份 |
| --- | --- | --- |
| [06-18 16:55:08](https://web.archive.org/web/20230618165508id_/https://arxiv.org/list/cs/new) / 06-19 00:55:08 | 06-16 旧榜，1–1089 | 不算 06-19 新事件 |
| [06-19 00:18:10](https://web.archive.org/web/20230619001810id_/https://arxiv.org/list/cs/new) / 08:18:10 | 仍为 06-16 旧榜，1–1089 | 不能用名义时刻替代实际榜面 |
| [06-19 01:12:20](https://web.archive.org/web/20230619011220id_/https://arxiv.org/list/cs/new) / 09:12:20 | 页首 `announced Mon, 19 Jun 23`，1–492；新投 #1–294、交叉 #295–333、替换 #334–492 | 同一北京时间日已公开的实际榜，不是精确发布秒 |
| [06-19 15:04:53](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new) / 23:04:53 | 同一当窗榜，页尾止于 #492，无下一页 | 与 01:12:20 回放正文 SHA-256 同为 `b7b7894213148aaa5d90751b043e47ec52d5fe525c8d6eae1f9cb427d38158c4` |

回放映射见上，实际临时原件在 `/tmp/asd-daily20230620/cs-*`。同类论文不重复计数；#330 是 stat.ML 条目在 cs.AI/CL/LG 的交叉公开锚。按合同 12 个分类做本榜主题标题投影，不把 492 项算已筛或候选：模型、训练与后训练（LM、Transformer/SSM、提示/ICL、共享参数、微调/优化）；推理与系统（GPU/kernel、精度、并行通信、调度）；多模态（生成与表示、编辑、世界状态）；检索/Agent（RAG、交互状态与普通任务工具）。在安全范围内只对具名线索读完整题摘；该投影没有代替相关标题有界补检，也未声称跨分类无遗漏。

## 首批准入校准提案（作者提出，待非作者）

以下五项均核实际首榜锚和 arXiv 精确 v1 题摘；15/16 日是提交日，不是公开日。分数、证据审阅和 Books 不在本批准入回执中提前签。

| 榜锚 / 精确版本 | 作者拟判与最低证据目标 |
| --- | --- |
| [#14](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new#item14) [Understanding Parameter Sharing in Transformers v1](https://arxiv.org/abs/2306.09380v1) | 拟收。相同参数数并不等于相同计算预算；该文尝试拆开重复深度导致的 FLOPs 和共享权重的优化/收敛效应。只在其实验覆盖的机器翻译及训练控制下验证是否改变参数复用还是调优化器的选择（Ch17/28）；不预认普适原因。 |
| [#78](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new#item78) [Block-State Transformer v1](https://arxiv.org/abs/2306.09539v1) | 拟收。长程 SSM 上下文与块内 Attention 分责，区别于逐块递归；校准需接受的是这种可并行的混合设计，不是把层级模型并行数字升级成端到端加速（Ch22）。 |
| [#188](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new#item188) [Full Parameter Fine-tuning for Large Language Models with Limited Resources v1](https://arxiv.org/abs/2306.09782v1) | 拟收。将生成梯度与同一次反向中的参数更新融合，从全参微调的峰值移除持续保存完整梯度的要求；区分更新、优化器状态、激活与跨卡分片，核收敛/梯度控制和 65B 配置，不把显存比例写成吞吐或质量结论（Ch29/39）。 |
| [#294](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new#item294) [Just One Byte (per gradient) v1](https://arxiv.org/abs/2306.10015v1) | 拟收，限普通分布式微调。共享随机性在各端重构扰动方向，传每个投影标量而不是张量；判断字节口径、双前向/同步的成本转移与概念验证规模，不采隐私保证（Ch36）。 |
| [#330](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new#item330) [Trained Transformers Learn Linear Models In-Context v1](https://arxiv.org/abs/2306.09927v1) | 拟收，仅所测实值线性回归模型。单层线性注意力的训练问题与提示协变量漂移下的推断失败不是同一问题；核数据/初始化假设、最佳线性预测比较及分布族差异，不外推通用 LLM（Ch8）。 |

代表性排除请一起抽检：

- [#86 EIE retrospective v1](https://arxiv.org/abs/2306.09552v1)：新上榜的是 retrospective，不是 EIE 原机制首公开。完整题摘明示为 ISCA 2016 回顾；既有稀疏/共享权值与前景不重作新机制。尚可定点查 retrospective 的设计反思是否另有具体增量；不绝对判为没有新观点。
- [#160 Pushing the Limits of ChatGPT on NLP Tasks](https://arxiv.org/abs/2306.09719)：完整公告题摘把多 prompt、示例检索、格式重写、自验等打包后跨旧 NLP 任务比较；这一合成增益不单独识别任何新增机制。若原件有控制预算并证明某个具体失效边界的直接线索，只定点重开该子项。

首批之外仍可继续初筛：生成/多模态、评估和交互状态、高信号版本替换。受限目标不打开正文、不纳入证据或 Books，不展开内容。

## 机构与版本定点

- **Meta MODeL / OLLA，单家族。** [Meta 作者页](https://ai.meta.com/research/publications/model-memory-optimizations-for-deep-learning/)正文标 June 19, 2023，当前 HTML 未提供带偏移的公开时间（实查 `datePublished`、`article:published_time` 和 ISO 日期标记）；[PMLR 精确同题正式 PDF](https://proceedings.mlr.press/v202/steiner23a/steiner23a.pdf)身份为 ICML 2023（出版社列 07-23～07-29，不外推为作者版发布日期）。已比对 [OLLA v1](https://arxiv.org/pdf/2210.12924v1)、[v2](https://arxiv.org/pdf/2210.12924v2) 与新版必要节：旧本已有张量 lifetime 与 placement 联合 ILP、分别对照算子排序和碎片、训练两档 batch 1/32，以及仅排序峰值最多降 38%；新版 Fig.8 的 38% 不是新增机制/倍率。新版 §5.1–5.4/Figs.5–8 以含 BERT 的另一组模型、A100/PyTorch 1.11/Gurobi 9.1.1 报 combined 峰值平均 31.4% / 32.8%，旧版包含 EfficientNet、GoogleNet 而该组不含，两组百分比不可拼成同一组提升。新版 §6 给定 dataflow graph、已知张量形状和单连续地址空间，非动态多卡普适。作者仓 [2023-05-29 README 快照](https://github.com/facebookresearch/MODel_opt/blob/f7bcb95ac6574b780c1079c7cb0e5c62dca3984d/README.md)已写 MODeL 和 ICML 接收并指向 OLLA arXiv 家族；它不含已核的新版实验页，不能定这些数字更早公开。在 [OpenReview 具名记录](https://openreview.net/forum?id=9v29agPZkj) 实试站面及 [api](https://api.openreview.net/notes?id=9v29agPZkj)/[api2](https://api2.openreview.net/notes?id=9v29agPZkj) 均需 challenge（API 403）；仅以能定日的同实验公开稿、精确旧版或作者公告/回放复开。当前不把官网粗日期强行放进北京时间窗，不采当窗性能或 Books。
- **Google/CVPR。** Google Research [06-18 本地标题日汇总](https://research.google/blog/google-at-cvpr-2023/) 是节目和论文链接，原页未取到带偏移的发布时间，不把节目页用作具体稿件的首发。DeepMind [RoboCat](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/) HTML `article:published_time` 与 JSON-LD `datePublished` 同为 2023-06-20T00:00:00+00:00，即 06-20 08:00 北京，窗外。CVPR [官方 Workshop 列表](https://cvpr.thecvf.com/Conferences/2023/workshop-list)的 06-19 09:00 PDT 基础模型与具身 workshop 已在北京时间 06-20；不能因此撤销 [06-18 PDT 生成 workshop](https://generative-vision.github.io/workshop-CVPR-23/) 同窗尾段检查：当场 09:15/09:45 起已是北京 00:15/00:45，Stable Diffusion 等既有技术的演讲并非新原稿，仍按其节目中有具名首发信号的原件查。
- **Moonshot GitHub。** [官网仓主支截至窗尾](https://api.github.com/repos/MoonshotAI/moonshotai.github.io/commits?until=2023-06-19T15:59:59Z&per_page=4) 返回空数组；[组织说明仓同期截止](https://api.github.com/repos/MoonshotAI/.github/commits?until=2023-06-19T15:59:59Z&per_page=4) 最近是 03-28 README 更新/删除。两个仓都于 03-28 创建，不能把组织标成不存在；也不能从壳仓推断现行平台博客已有 06-19 文章。
- **百度 PaddleNLP 代际切片。** [当窗 GitHub API](https://api.github.com/repos/PaddlePaddle/PaddleNLP/commits?since=2023-06-18T16:00:00Z&until=2023-06-19T15:59:59Z&per_page=100) 默认分支返回四项：09:19:24Z `9c484e6`（AutoNLP protobuf/CI）、12:12:45Z `fd0d554`（视觉预处理/通用 resize/T5）、12:57:35Z `eaacaad`（LLaMA 样例数据/训练脚本迁并，删除独立 instruction 样例）、13:20:25Z `015c178`（Paddle/Torch PEFT benchmark 和 README 的 LLaMA 数）。已开精确 commit JSON 验文件清单。这不是 ERNIE 3.5 版本或公开 push 证明，PR API 按 #6160/#6196/#6208/#6204 返回 404；只在实现实际改动长期判据时进一步核对应 patch，不将提交标题当机制。ERNIE 早期模型另可复查[百度 API 历史表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)中明确的 05-16/07-04 Lite 版本，不冒充 ERNIE 3.5 日级发布。
- **窗外/非技术发布。** [vLLM 同作者发布博客](https://vllm-project.github.io/2023/06/20/vllm.html)标 06-20，[PyPI JSON](https://pypi.org/pypi/vllm/0.1.0/json)精确首包 UTC 为 06-20 06:21:43.967463；两者均不能支撑 06-19 发布。[Baichuan 官网页](https://www.baichuan-ai.com/)的 06-19 是 LLMEVAL-1 评测图，不是 7B 模型首发；该素材不提供改变评测机制的受控证据。[MiniMax 发行文件](https://www.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)的 2023 年 6 月 Talkie 是产品月级事件；旧 [App Store listing](https://apps.apple.com/us/app/talkie-soulful-ai/id6450140383)与 [Apple lookup](https://itunes.apple.com/lookup?id=6450140383) 未恢复可读旧版，不以新版 App、候选索引或用户 FAQ 证明同期核心技术发布。

## 后续具名初筛与替换版本

首批已有[非作者校准](CALIBRATION.md)；首批 §4 实际证据/Books 处置转入[当日主稿](../../20/README.md#4-证据与知识整合)。以下为另一批的作者题摘处置，尚未纳入 §3；榜号均指同一 1–492 锚。

| 榜锚 / 精确稿 | 作者拟处置及待核边界 |
| --- | --- |
| #116 [Emergent Asymmetry v1](https://arxiv.org/pdf/2306.09618v1) | 拟收。Figs.1–3 的两类等距离支持可使 k-NN precision/recall 反映高维估计偏置而不是 fidelity/diversity；核样本和 embedding 维度、修正对真实生成设置的作用边界，不泛化到所有指标。 |
| #129 [ReactGenie v1](https://arxiv.org/abs/2306.09649v1) | 早版拆分后收当窗论文验证，不收 DSL 首发。作者 [May 2023 项目页](https://jackieyang.me/reactgenie/)讲同核心，精确 [npm reactgenie-dsl 0.0.4](https://registry.npmjs.org/reactgenie-dsl/0.0.4)包在 [官方 registry 历史](https://registry.npmjs.org/reactgenie-dsl) 05-30T04:45:45.747Z 已发；实读包内 `lib/nl-interpreter.ts` 的 parser→DSL interpreter。该包不含 v1 §4.2.3 的 91/101、有支持与无支持分母及受控使用评价；作者当前项目页嵌本 v1 DOI，May 标签不是这些具体实验已经公开的证据。 |
| #157 [Semi-Offline RL v1](https://arxiv.org/pdf/2306.09712v1) | 拟收。实读 Fig.1 与方法开头：固定参考序列部分 token，只在 mask 位置探索，改变在线生成成本和离线支持集；核优化界假设与受控文本任务，不等通用 LLM RL rollout 加速。 |
| #226 [Energy-Based Cross Attention v1](https://arxiv.org/abs/2306.09869v1) | 拟收。把采样中的文本条件从静态输入改为层间更新，核 composed prompt 对照、推理时附加开销及有限语义边界。 |
| #237 [Demystifying GPT Self-Repair v1](https://arxiv.org/abs/2306.09896v1) | 拟收，限普通程序题。用总采样 token 比较多试与自改，交叉更换反馈者检验反馈瓶颈；只核普通 APPS、反馈与修复阶段，不引入攻防目标。 |
| #257 [GRM v1](https://arxiv.org/abs/2306.09938v1) | 拟收。不是给生成伪文档等权，而是以邻近真实文档和 reranker 估计可信扩展权；核增量计算、真实相关性与传播无关文本的反例，不能宣称 RAG 答案得到验证。 |
| #282 [Prompting for VQA v1](https://arxiv.org/abs/2306.09996v1) | 拟收。BLIP2 题摘已有 CoT rationalization 的负结果；只判断有限 VQA 证据，需分开模板、few-shot/图片 caption 以及 rationale 评价条件，禁止泛化成 CoT 对 VQA 普遍有害。 |
| #288 [Sensorimotor Pre-training v1](https://arxiv.org/abs/2306.10007v1) | 拟收，仅普通实验室积木操作。遮盖视觉、本体感知和动作的交错 latent 序列做预训，和 scratch 对照改善特定具身任务；核频率、数据及真实单任务限制，不转用其他任务或场景。 |
| #291 [MagicBrush v1](https://arxiv.org/pdf/2306.10012v1) | 早版拆分后收当窗论文的控制与评价，不收数据首发。[GH Archive 06-13 23 UTC](https://data.gharchive.org/2023-06-13-23.json.gz)确认公开 push 23:49:31Z 主支 [README](https://github.com/OSU-NLP-Group/MagicBrush/blob/a7eca0c131f48b739bfbd10b1cf769ee72ea9af1/README.md)和 23:59:57Z 页面支 [index](https://github.com/OSU-NLP-Group/MagicBrush/blob/fae15a94057ae47fbfc524251f6b1316ed2f73db/index.html)（北京 06-14），已有 10K 概数、编辑场景和人评方向，Paper/arXiv 链接在实际 HTML 为空。[06-14 22 UTC](https://data.gharchive.org/2023-06-14-22.json.gz)的 22:33:11Z [README](https://github.com/OSU-NLP-Group/MagicBrush/blob/ee6cc86fa9becb9e5aa7424a09efa4b2da14f59b/README.md)已有数据入口；[06-19 01 UTC](https://data.gharchive.org/2023-06-19-1.json.gz)的 01:17:39Z 公共主支 [README](https://github.com/OSU-NLP-Group/MagicBrush/blob/06575478839fee96de5ff4a9dbd2f263a4fad46d/README.md)才链接 arXiv，01:19:08Z 页面支也新增 dataset overview。v1 Tables 2–5 的逐条件实测和相关裁决不是现有早页的泛述。 |
| #239 [Sparq v1](https://arxiv.org/abs/2306.09905v1) | 拟排为本窗主线不足：完整摘要的实证是既定 RISC-V Ara 派生自定义 MAC 对超低比特 CNN conv2d，速度对的是 16-bit conv；没有 LLM 权重/激活布局、矩阵路径或可比硬件取舍的增量证据，不把 “sub-byte” 关键词当准入。 |
| #440 [Speed Is All You Need v1](https://arxiv.org/pdf/2304.11267v1) → [v2](https://arxiv.org/pdf/2304.11267v2) | 重复替换拟排。实际对页及 §§3–4、Tables 1–2，SD1.4 512²/20 次 S23 Ultra 11.5s、主要优化与 Winograd 数字已在 v1；确认 v2 文本差额主要为措辞、引用/作者料，不借 06-19 替换重新收 04 月首稿。 |
| #474 [h2oGPT v1](https://arxiv.org/pdf/2306.08161v1) → [v2](https://arxiv.org/pdf/2306.08161v2) | 重复替换拟排。实读两版 §2.2.4 和结果段，v2 Table 2 编号下的 4/8/16-bit 建议容量表已在 v1，以短上下文 batch 1 为限的 20B/24GB 说明也是旧的；新增目录、格式与说明不构成同条件新训练边界。 |
| #477 [Skill-Critic v1](https://arxiv.org/pdf/2306.08388v1) → [v2](https://arxiv.org/pdf/2306.08388v2) | 重复替换拟排。19 页两版的可提取正篇方法和实验重合；实际差额为作者脚注与致谢为主，不用后来的 v3 重新给 06-19 纳入新机制。 |

各替换只核当前榜标及最邻近旧稿支持差额，不迁移既有首次公开。其它明显范围外条目不展开；候选不把“已下载/摘要符合”当证据完成。

## 主题补检止点与末批复核

同一官方榜另按模型+状态、视觉语言、内存/算量、反馈/评价和训练旁路补做主题标题投影（术语含 `memory`、`embedding`、`backprop`、`vision-language`、`vectorization`、`accelerator`、`feedback` 及上下文同义项），仍停在 #492；仅对与主线相交的具名增量读题摘。以下为回到原件后的实筛差额；不以过滤结果声称全学科无遗漏，受限主题只作范围外处理。

- 续收 #39 [RMDT v1](https://arxiv.org/pdf/2306.09459v1)（仅仿真策略的分段读写、缓存及对照）、#123 [CLIPSonic v1](https://arxiv.org/pdf/2306.09635v1)（只核通用声音合成、模态输入错配与转换，不扩声纹）、#164 [E3VA v1](https://arxiv.org/pdf/2306.09729v1)（共享 frozen 主干 forward、分开可训练反传路径）、#203 [UGRO v1](https://arxiv.org/pdf/2306.09821v1)（普通任务对话的模拟满意度与独立人评差别）、#212 [Logical Reasoners v1](https://arxiv.org/pdf/2306.09841v1)（仅普通逻辑题答案/解释/完整性分账，不用作演绎机制或普适排名）。各精确标准证据和 Books 处置见主稿。
- #348 [InDistill v2](https://arxiv.org/pdf/2205.10003v2) → [v3](https://arxiv.org/pdf/2205.10003v3)：同一 14 页旧稿，实际文本对照及主要方法/评价段落未见本次新对照；v3 最显著变化是各页的期刊审议状态及元数据。2025 v4 不属于本窗，不能把其补充重算至此。
- #462 [Diversifying Joint Vision-Language Tokenization v1](https://arxiv.org/pdf/2306.03421v1) → [v2](https://arxiv.org/pdf/2306.03421v2)：同一 7 页，方法与核心结果表旧版已见；本次 PDF 可提取正文主要是结论布局和小文字差异，不把 workshop/替换造成的文件大小变化称为新机制。
- #63 [ControlPULP v1](https://arxiv.org/abs/2306.09501v1) 与 #52 [RNS Analog DNN Accelerators v1](https://arxiv.org/abs/2306.09481v1) 不扩：前者主问题为通用多核芯片电源/热控制，后者聚焦模拟阵列的数值表示，在标题边界不具名 LLM 配置或服务路径。可见硬件相关性不是本窗候选；不向其它应用域扩展。

## Ch39 写前提案（#188）

历史提案。原窄 PRE 批准并实际写过一段和一条注；随后对读发现 Ch36 已拥有 hook/梯度物化与全局裁剪的原论证，用户要求仅移除此两处。作者已移除自己的两处插入，并确认 Ch39 对 HEAD 无 diff；该方案从未记为完成整合。保存以下原文字样用于旧回执定位，不再对 Ch39 执行。

```markdown
不再增加分片，还可以缩短梯度的驻留时间：当某份参数的本步梯度已齐、反传也不再需要该参数旧值时，无动量 SGD 可以在反传中就地更新这份参数并释放梯度，不等全模型梯度同时驻留。[LOMO 的受限对照](https://arxiv.org/pdf/2306.09782v1)在 LLaMA-7B、512 tokens、batch 8 且启用 activation checkpointing 的配置中，将梯度栏从 12.55 GB 降到 0.24 GB；优化器状态、激活与参数仍要各自计费。共享权重若还在累加梯度，或本步还欠别的微批与 rank 的贡献，就不能按第一份梯度提前更新。若需要全局梯度范数或 FP16 溢出时跳过整步，该做法先用一次反传完成检查、不改参数，再反传更新；节省的是梯度的峰值驻留，不是反传或通信次数。原优化器语义、更新边界或净吞吐不合时，保留延迟更新、已有分片或重算。<!-- source-family:SF-2023-ARXIV-2306-09782 -->
```

建议普通 Review note：`- [LOMO v1](https://arxiv.org/pdf/2306.09782v1)：Alg.1、§§3.2–3.3 与 Table 1，仅采用梯度驻留及检查/更新顺序，保留共享权重、微批和归约条件；Table 2 不是同卡数性能对照，未复现。`

## Ch36 修订写前提案（#188）

唯一 owner 为 `TRAIN-DISTRIBUTED-TRAINING`；[Ch36 原节](../../../../../books/part-04-training-system/36-distributed-training.md#gradient-不必在-backward-与-optimizer-之间完整物化)内插在以“不必把这条路径做成 on-register 融合”起头的现有 hook 段之后、“Optimizer State 的压缩必须验收更新误差”标题之前。原段保留其一次反传、需要同时物化时的基线判断。以下批准稿已实际写入并获[非作者 POST](FIRST_EVIDENCE_REVIEW.md#188-实际写后通过)，本段窄写 ownership 已释放；不改 Ch39、DeAR 或其它书稿。

```markdown
若只缺更新前的全局检查，可以重算梯度，而不必让全量梯度同时驻留。[LOMO v1 §§3.3.1–3.3.2](https://arxiv.org/pdf/2306.09782v1)先做一趟只检查、不更新的反传，逐份累计全局范数所需统计量并检测 FP16 溢出；溢出就跳过整步，否则按已确定的裁剪系数再反传，逐份更新并释放梯度。代价是一趟额外反传及相应的激活保留或重算，并不省去必要归约，也未证明跨微批累积或分布式更新等价；无法保持同一步的梯度语义或净成本不合时，保留步末更新。<!-- source-family:SF-2023-ARXIV-2306-09782 -->
```

## CVPR 与机构补查：同版的公开边界

- **Vancouver 06-18 PDT 的生成 workshop。** 节目单 12:45 PDT 的 poster 对应北京 06-19 03:45，但展示不等论文第一次公开。[GH Archive 2023-06-12 16 UTC](https://data.gharchive.org/2023-06-12-16.json.gz)精确匹配官方 `generative-vision/workshop-CVPR-23` 的 `refs/heads/main` public PushEvent 06-12 16:20:21Z（北京 06-13 00:20:21），head `7f4702bbedf12faf35bdc396f8b2aef9179aaed7`。现在的 workshop [深度引导](https://generative-vision.github.io/workshop-CVPR-23/data/28.pdf)、[Diffusion 知识蒸馏](https://generative-vision.github.io/workshop-CVPR-23/data/46.pdf)、[半监督条件 score](https://generative-vision.github.io/workshop-CVPR-23/data/52.pdf)三份 PDF 已实读开头，和[同一公开 commit 的 data 树](https://github.com/generative-vision/workshop-CVPR-23/tree/7f4702bbedf12faf35bdc396f8b2aef9179aaed7/data)逐文件 SHA-256 相等（依次前缀 `ce1fd17440f0`、`7dab49c2c65f`、`9fe3ae2740d38`），所以这些正文最迟在该公开 push 就已可得，不属于本窗第一次公开。另核 [Latent Slot Diffusion](https://arxiv.org/abs/2303.10834v1)、[Visual CoT Diffusion](https://arxiv.org/abs/2303.16187v1)、[ROSIE](https://arxiv.org/abs/2302.11550v1) 的同核心早本；不得由 06-19 北京展示重收。上述是相关题目的有限检查，非全会场。
- **Google Research / Meta 的 CVPR 标签。** [Google Research 2023-06 月页](https://www.research.google/blog/2023/06/)第一页是降序 06-29～06-09，共两页，跨过 06-18 CVPR 汇总到 06-21 下条，窗内附近无单独 06-19 页；不为日期已越界打开第二页。汇总列的 [MAGVIT](https://arxiv.org/abs/2212.05199v1)、[REVEAL](https://arxiv.org/abs/2212.05221v1)、[MaskSketch](https://arxiv.org/abs/2302.05496v1)核心均来自更早 arXiv。Meta [CVPR 过滤目录](https://ai.meta.com/results/?content_types%5B0%5D=publication&filter_locations%5B0%5D=CVPR&sort_by=most_recent)与叶页的粗日期可差一日，不能等同公开秒。[I-JEPA 叶页](https://ai.meta.com/research/publications/self-supervised-learning-from-images-with-a-joint-embedding-predictive-architecture/)的 ViT-H/14、16×A100、<72h 已在 [4 月 v3](https://arxiv.org/abs/2301.08243v3)，且 [06-13 原博客](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/)公开代码和 checkpoints；不能因为 1 月 v1 不同硬件数字就把叶页当新的实验事件。[EgoT2](https://arxiv.org/abs/2212.06301v1) 同核心为 2022 年稿。[Galactic v1](https://arxiv.org/abs/2306.07552v1)已含同一 108k steps/s；唯一提交为 06-13 05:53:23 UTC（周二截止前），[同家族 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2306.07552) client `arxiv.content` / findable / registered 06-14T00:52:33.000Z 与周二名义 20:00 EDT 最早界合起来均为北京 06-14；非本窗新文。
- **Anthropic 目录替代。** [News](https://www.anthropic.com/news)和[新闻页的 alignment 查询变体](https://www.anthropic.com/news?subjects=alignment)都定点检索 2023-06，官方 News 的所见历史顺序用 06-13 与 07-11 夹住 06-19；[Research](https://www.anthropic.com/research)未得到独立同期切片。此检查支持“现行 News 可见历史切片无命中”，不证明 Research 当年的完全覆盖。
- **PaddleNLP 公开事件补证。** 原文件级记录中的三笔已在 [09 UTC](https://data.gharchive.org/2023-06-19-9.json.gz)、[12 UTC](https://data.gharchive.org/2023-06-19-12.json.gz)、[13 UTC](https://data.gharchive.org/2023-06-19-13.json.gz) 直接匹配 `PaddlePaddle/PaddleNLP` `refs/heads/develop` public PushEvent：09:19:27Z `9c484e6`；12:12:47Z `fd0d554`；13:20:27Z `015c178`。这是公开 develop 变更，不等 ERNIE 模型版、发布包或新机制。相同条件未直接匹配 `eaacaad`；该 LLaMA 样例整理保为 commit 线索，不伪造精确公开时间。
- **PaddleNLP 两份精确 patch 的筛选。** [#6160 patch](https://github.com/PaddlePaddle/PaddleNLP/commit/eaacaad4645e5d9821b37f9075a0ea02247b6e0f.patch)实际把 instruction/data 和静态 benchmark padding/profiler 合进主样例，不是一个新优化训练状态或推理机制；[公开 #6208 patch](https://github.com/PaddlePaddle/PaddleNLP/commit/015c178937ee3142a481cc07cbec90ee21713510.patch)把 LLaMA 的 q/k/v LoRA 挂载选择，与其他基座的 fused QKV 选择分开，另加英文数据路径和性能脚本。它是兼容既有模型和测量的增量；不能把不同适配目标与数据行直接比较为后端优势，不入选。保变更身份及公开边界；没有新的机制判断需要等待 #6160 的 exact push。
- **MODeL 出版身份补证。** [PMLR 源 frontmatter](https://raw.githubusercontent.com/mlresearch/v202/gh-pages/_posts/2023-07-03-steiner23a.md)直接关联 OpenReview `9v29agPZkj`（不是搜索猜的 ID）；文件名 07-03 不替代 public push 或原稿公开日。作者仓 [PR #35](https://github.com/facebookresearch/MODel_opt/pull/35)实读 May 29 已公开合并改名；这只能确认改名/实现边界，不能领走新版 A100 实验归属。

## 机构回放止点

- [Wayback CDX](https://web.archive.org/cdx/search/cdx)对精确机构入口查询 20230601–20230630、HTTP 200、按 digest 去重，返回空：`research.facebook.com/publications/model-memory-optimizations-for-deep-learning/`、`www.anthropic.com/news`、`qwenlm.github.io/`、`www.zhipuai.cn/zh/research`、`ernie.baidu.com/blog/zh/`、`seed.bytedance.com/en/research`、`platform.moonshot.cn/blog`、`www.minimax.io/blog`。Meta 同名新路径 `ai.meta.com/...` 和 Anthropic Research 超时，不算空列表。同期原件缺失与“无发布”不同。
- **MODeL 定点重开条件。** PMLR 确版 PDF 实读元数据 `CreationDate=ModDate=D:20230531180150Z`，仅说明这份字节的生成元数据早于 06-19，不能当公开时间；Meta 叶页 CDN 原件请求返回 403，不能断言与 PMLR PDF 逐字/同图。旧路径 CDX 无匹配，新路径 CDX 超时；OpenReview 浏览器/API 均需 challenge，ICML 仅确认会议条目，未恢复有公开时间的同实验正文。现阶段隔离新实验，重开只接受已明确同实验页且带时间的 Meta/ICML 官方归档、已公开的 OpenReview 版本或作者原公告。
- **智谱、百度、MiniMax 的入口边界。** 智谱现行 [Research](https://www.zhipuai.cn/zh/research)首屏最早标至 2025-12，现行 [Release Notes](https://docs.z.ai/release-notes/new-released)不是旧 ChatGLM 公告；仅同窗官方 ChatGLM 技术页/有版本的发布可补。百度[旧版 API 年表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)可区分 05-16、07-04 Lite，但没有所需 06-19 ERNIE 原公告。MiniMax 现行 [English Research](https://www.minimax.io/blog)、中文站和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)没有可读同期正文；只接受当窗公开且说明版本/模型系统机制的原报告，不因缺 Talkie 旧商店条目就把商业产品当技术候选。
