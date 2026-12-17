# 2023-09-12 Daily：发现与续做

北京时间来源日 2023-09-11；UTC `[2023-09-10T16:00:00Z, 2023-09-11T16:00:00Z)`。检查时间 2026-12-16T10:26:12+08:00。只处理本日工作，不用 Catchup，不访问暂停来源。

## 日期与实际入口

- [适用的同期 arXiv 日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)。如使用首发组合依据，只对具名 v1 核投稿、日历和对应 DOI 的 `findable/arxiv.content` 登记。正文原公告优先；不将登记时刻改称实际公开时刻。
- [本窗 DataCite 登记入口](https://api.datacite.org/dois?client-id=arxiv.content&query=registered:%5B2023-09-10T16:00:00Z%20TO%202023-09-11T15:59:59Z%5D&page%5Bsize%5D=10)。已执行的宽检索只是标题/主题查漏；非题摘证据，不枚举无关领域或拟造候选数。
- 来源窗跨 EDT 周日 12:00 到周一 12:00；常规公告 Sep 10 20:00 EDT → Sep 11 00:00Z。DataCite 566 个登记全学科，按标题词找语言/视觉模型、推理系统、机器人和评估，再读具名确版完整题摘；只对候选使用单条登记、状态、登记方和投稿早界。后邻 CS recent 的 `Wed, 13 Sep 2023 (showing first 25 of 328 entries)` 不覆盖当窗；`09-13 /new`为 540 项不同批次。
- 第二批具名 [2309.04369](https://arxiv.org/abs/2309.04369v1) 用多个 LLM 进行交互式评价，有不同于静态问答的证据资格；先查独立评分、评审与被评模型之间的共享偏差。[2309.04109](https://arxiv.org/abs/2309.04109v1) 是用文生图 attention 得定位，另核分工和早稿；不与前日 VGDiffZero 做日期迁移。[2309.04175](https://arxiv.org/abs/2309.04175v1) 是医疗领域知识注入，用作范围外样本，不采用临床或安全结论。
- phi-1.5 v1 可能先于其 09-12 02:49:04Z 登记；按 09-11 14:01:45Z 提交与通常截止，最早 arXiv 公告已是 09-12 00:00Z，均落下一北京自然日。若另有 09-11 BJT 可公开的作者制品，只按独立事件查。

## 首批确版日期线索

| 材料 | v1 投稿 / 登记（UTC） | 精确 DOI |
| --- | --- | --- |
| [LLMCad](https://arxiv.org/abs/2309.04255v1) | 09-08 10:44:19Z / 09-11 01:12:17Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.04255) |
| [SayNav](https://arxiv.org/abs/2309.04077v1) | 09-08 02:24:37Z / 09-11 01:08:07Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.04077) |
| [CURE 视觉推理一致性](https://arxiv.org/abs/2309.04461v1) | 09-08 17:49:44Z / 09-11 01:17:00Z | [根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.04461) |

## 停止范围

分支修正（本日单独实查 UTC `[2023-09-10T16:00:00Z,2023-09-11T16:00:00Z)`）：[Moonshot 默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-10T16%3A00%3A00Z&until=2023-09-11T16%3A00%3A00Z) `currentOid=4501715f7ca55f891990701e91a8bc58b37a7656`；[ERNIE 默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-10T16%3A00%3A00Z&until=2023-09-11T16%3A00%3A00Z) `currentOid=c5d8c03cfcb5d23876b7b14bf3b0556436ad18fe`。二者过滤字段与本窗一致，`commitGroups=[]`、`filters.pagination.hasNextPage=false`。撤回之前把无效 `main` 路由的空结果当分支凭据；实际结果只界定项目，机构覆盖限制不变。

机构替代入口、源限制和候选提案见[日报 §2–4](../../12/README.md#2-来源覆盖)。以本窗实际原件为依据；没有找到的当期目录不等于零命中。优先恢复目标批原始 New/Cross/Replacement 或同期邮件，再检查已有具名日期碰撞；可用的分页/主题补查不列作终态。

## 确版交接与来源边界

- 第二批准入：[DeepEval v1](https://arxiv.org/abs/2309.04369v1) 投稿 09-08 15:00:41Z、[根 DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.04369) 为 `findable/arxiv.content`，登记 09-11 01:14:51Z；[From Text to Mask v1](https://arxiv.org/abs/2309.04109v1) 投稿 09-08 04:10:01Z、[根 DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.04109) 同状态，登记 09-11 01:08:53Z。两条 v1 均通过 09-08 14:00 EDT 截止条件；周日晚公告早界 09-11 00:00Z，两条完整上下界均在目标 BJT 日。不是直接公告行，不代替 Replacement 或整榜。医疗专域线索 2309.04175 维持排除。
- 原榜恢复：以 09-11 12Z 求 [CS new 最近快照](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Fnew&timestamp=20230911100000)返回 09-13 07:32:21Z，exact CDX 09-11～09-12 返回空；[CS recent](https://archive.org/wayback/available?url=arxiv.org%2Flist%2Fcs%2Frecent&timestamp=20230911120000)仍指 09-13 18:56:29Z 的头 25 条，曾试该页 `skip=328&show=2000`无近窗档，`pastweek?show=2000`指向 2025，`new?skip=0&show=2000`超时；cs.CL/new 最近 09-15，export 的 CS new 最近 12-06。只需要确含 Mon 11 Sep 23 的带类型正文、确定日期偏移的分页或同期邮件/RSS。现行月列表/联合日期只能支持具名 v1，继续可用主题补查，不声称源覆盖完成。
- [DeepMind EBM 机构原页](https://deepmind.google/research/publications/82491/)确标 September 11, 2023，独立于 arXiv 日期。[arXiv v1](https://arxiv.org/abs/2309.05803v1)为 09-11 20:13:47Z 提交（已过 EDT 14:00 当日截止）；[根 DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.05803) 09-13 01:14:12Z 登记，与 09-13 00:00Z 的早界同 BJT 日。不把机构现站标日覆盖 arXiv，也不以 arXiv 时钟否定机构可能更早发布；需同期带正文的机构快照或作者发布确认。本日不挪日期或先纳入。
- phi-1.5：[HF 提交 API](https://huggingface.co/api/models/microsoft/phi-1_5/commits/main?limit=100)实际 75 条，读到 09-10 04:03:46Z 初始提交。窗前 09-10 06:28:52Z 的 6157c47c 与窗内 09-11 07:57:24Z 的 07a048ef 两棵树都列同一大小、同一 LFS 对象 `eab6a12a9a2b78cac8f8975aea9f3a5e89ddadcb9e0dad27e40965e57e235a4a`，窗内还见研究许可与卡片调整。未拉取权重、不认证当时公开。现可定向检查的 [HF 回放](https://web.archive.org/web/20230912170604id_/https://huggingface.co/microsoft/phi-1_5)已出本窗；早期公开需 09-11 BJT 的公开仓回放、厂商同期公告或可核下载事件。[技术报告 v1](https://arxiv.org/abs/2309.05463v1)与 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2309.05463)限定 09-12 BJT 公告，不向前放。
- [Qwen #289](https://api.github.com/repos/QwenLM/Qwen/pulls/289) 合入 09-11 15:54:53Z、[Metal #3084](https://api.github.com/repos/ggml-org/llama.cpp/pulls/3084) 09-11 07:30:12Z，均落窗。Qwen-VL 的 [master](https://github.com/QwenLM/Qwen-VL/commits/master/?since=2023-09-10T16%3A00%3A00Z&until=2023-09-11T16%3A00%3A00Z) 两条 BJT 记录 21:18:18 和 21:20:39；前者虽以脚本命名，[确版](https://github.com/QwenLM/Qwen-VL/commit/157074d4cac1f625118d7398ea35f8fa5546c5d6.patch)仅在 EVALUATION.md 增加数据路径和已有 DocVQA 调用，没有新增运行脚本，后者为分支合并。ChatGLM2 本窗 README 只增加社区 UI 链接。Anthropic 历史新闻 09-07 后下一项 09-14，无当窗标日。
- GitHub PR 主线时间从界面实际 merge 事件解析：[#3116](https://github.com/ggml-org/llama.cpp/pull/3116) 的 `1b0d092` 09-11 11:49:07Z，是 iOS/tvOS 构建支持，不是 Metal 部署性能验证；[#3110](https://github.com/ggml-org/llama.cpp/pull/3110) 的 `d54a402` 17:55:51Z、[#3127](https://github.com/ggml-org/llama.cpp/pull/3127) 的 `89e8959` 20:58:41Z，均在日界之后。#3110 只因找到下述当窗公开的不可变代码而收窄预览，不迁原 merge 日期。
- 最小非作者核验：五个先入选项按 §4 的确版位置；追加两项只复核 DOI 身份/区间、DeepEval 对手/顺序和 Text-to-Mask 的 SelfCross 消融与监督不齐。复核同时核 Metal 硬件纠错、phi-1.5 与 EBM 的事件分开、来源的实际停止位置。这里不是独立回执。

## #3110 当窗公开预览

- [公开 PR 事件](https://github.com/ggml-org/llama.cpp/pull/3110)：PR 源分支 `cuda-tensor-tiling-4` 从 `c42b3038c94f938bc04c6e99d57af1cf949e3aab` 强推到 `54f041b66e372afbf10a98de3f66ce65d2d5c77a`，同一时间线条目的 `datetime=2023-09-11T12:44:32Z`。[GitHub 固定 patch](https://github.com/ggml-org/llama.cpp/commit/54f041b66e372afbf10a98de3f66ce65d2d5c77a.patch) 实取 HTTP 200，SHA-256 `a377a2a5579188e8ba7f28828e3a26fdf7a4f651ddd343bd78f37fbb643ccbe3`；其 09-08 作者时钟不当成公开日。只认这次公开的早期树，既不推初次开 PR 的精确 SHA，也不沿当前分支头回填。
- `ggml_cuda_op_mul_mat` 补丁中的 `src1_col_stride`、`convert_src1_to_q8_1`、`src1_ddq[g_main_device]` 揭示静态证据：多卡 split 才启用有界列块，且对符合条件的 GPU 连续输入，把 Q8_1 物化在主卡再复制；相邻非量化分支仍复制浮点。不是所有 CUDA 输入和形状一律跨卡发低位。
- [较早 PR 评测](https://github.com/ggml-org/llama.cpp/pull/3110#issuecomment-1713736408) 的 `datetime=2023-09-11T12:00:10Z`，WSL2 单 RTX 3090 Ti，CUDA、LLaMA 7B Mostly Q4_0：master/当时 PR 的 `pp512` 为 2244.27/2081.22 tok/s，`tg128` 为 42.44/37.01 tok/s；无该次评测的不可变 PR build SHA，尤其不能绑到稍后公开的 `54f041b`。只作为 PR 早期方案的单卡反侧，非强推树的性能测量或因果消融。[后续作者讨论](https://github.com/ggml-org/llama.cpp/pull/3110#issuecomment-1713820291) 对 CUDA event wait 的解释还是待证假设。后来强推到 `c923de7`（16:15:42Z）和最终 merge `d54a402`（17:55:51Z）均在窗外。

## 局部续做：聚合补检与同日快照

- [HF 日期 API](https://huggingface.co/api/daily_papers?date=2023-09-11) HTTP 200 共 3 条，实跟返回的 [`rel=next`](https://huggingface.co/api/daily_papers?date=2023-09-11&p=1) 至 HTTP 200 `[]`，无 Link，停止于该切片。查三项的原件：选入下述 Mobile V-MoE；[2309.03926v1 §3](https://arxiv.org/html/2309.03926v1#S3)重点是电子书结构清洗及既有 TTS 的应用编排，不改变通用训练或推理机制；[2309.04247v1 §§3–4](https://arxiv.org/html/2309.04247v1#S4)的线性光照分支服务受控灯场的人脸重建与重光照，不外推为通用多模态表示。两者在本切片按贡献边界排除，不用 HF 日期裁定首公开。
- [Mobile V-MoE v1](https://arxiv.org/abs/2309.04354v1) 09-08 14:24:10Z 投稿，处于上一批 09-07 18:00Z 截止后与 09-08 18:00Z 截止前；同期日历给 09-11 00:00Z 早界。[根 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.04354)题名与 arXiv 身份一致，`findable/arxiv.content`、`registered=2023-09-11T01:14:31Z`；早界与登记同落 09-11 BJT。查项目内同 ID/题名无已有日报或书稿条目；只定该 v1，不把 HF 聚合日当时钟，不推直接公告行或 Replacement 已恢复。
- Wayback exact CDX，以 2023-09-10～12、HTTP 200 过滤，分别查询 `cs.AI/cs.CV/cs.LG/cs.DC/cs.RO/stat.ML` 的 `/new` 列表，六次返回空数组。不能把 CDX 未收录写成类别零条；复开需含原批日期与 New/Cross/Replacement 边界的回放、同期 RSS 或邮件。
- 同样条件下，[DeepMind EBM 现路径](https://web.archive.org/cdx/search/cdx?url=deepmind.google%2Fresearch%2Fpublications%2F82491%2F&matchType=exact&from=20230910&to=20230912&filter=statuscode%3A200&output=json)无回放；[OpenReview 期刊确版](https://openreview.net/pdf?id=JmKAYb7I00)为 2024-09，不证 2023-09-11 的独立机构发布。[phi-1.5 正式模型页 CDX](https://web.archive.org/cdx/search/cdx?url=huggingface.co%2Fmicrosoft%2Fphi-1_5&matchType=exact&from=20230910&to=20230912&filter=statuscode%3A200&output=json)仅 09-12 17:06:04Z，仍在窗外。两支保持原恢复条件，不纳入候选。

### Books 写前意见

- `INFER-SPECULATIVE-DECODING` [Ch48 Flash-resident Target](../../../../../books/part-05-inference-system/48-speculative-decoding.md#flash-resident-target-改写-draftverify-成本模型)已覆盖目标反复加载与多 token 摊薄；[跨轮重叠](../../../../../books/part-05-inference-system/48-speculative-decoding.md#跨轮重叠与云边协作工作可以提前提交不能提前)已有临时草稿在拒绝后作废。唯一可提差额置于前者的失配段之后：留在内存的小草稿只在大模型装载且内存有余量时追加，target 算子开始则让出计算；prefix 拒绝要丢弃追加段，算入缓存争用和废算。无 I/O 空档、内存已满或未验净收益时保串行。无需重写树验证与 flash 机制。
- `PLATFORM-EVALUATION-SYSTEM` [Ch66 构念、参照与信息通道](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)已有参照身份，[目标变化与不变性](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-先证明看见了目标变化再谈总体准确率)已有干预对照。候选只补同一图像下“子题全对后最终仍对”和“最终对后子题仍全对”使用两个模型相关分母，须报各分母、联合答对与空支持，否则不横比；外显问答一致不是干预或内部忠实。两项均只交主会话选择，不写 Books。

## 六项新增确版与 Euler 初校范围

- 2026-12-16 17:12 BJT 只复点用户转交的 Euler 七项初校，六篇精确 v1 进入日报，另排除一篇；不重跑机构、未查新页，不据此声称 09-11 Replacement 或整榜恢复。逐取原 arXiv 版本历史、PDF 和 DataCite JSON：下表都在前一批 09-07 18:00Z 截止后、09-08 18:00Z 截止前提交，按同期日历公告早界为 09-11 00:00Z，根 DOI 均是 `findable`、登记方 `arxiv.content`，登记上界同落在北京时间 09-11。所列时刻是原字段，不是公开时刻。

| 身份与确版 | v1 投稿 UTC | 同 DOI 登记 UTC | 本轮停点 |
| --- | --- | --- | --- |
| [Subwords as Skills v1](https://arxiv.org/abs/2309.04459v1) | 09-08 17:37:05 | [09-11 01:16:57](https://api.datacite.org/dois/10.48550/arxiv.2309.04459) | §§3.2–3.4/Alg.1 与 §4.2 表 2–4；复点 Large/Medium 反例、词长与离线预算。 |
| [EMMA v1](https://arxiv.org/abs/2309.04041v1) | 09-07 22:59:56 | [09-11 01:07:18](https://api.datacite.org/dois/10.48550/arxiv.2309.04041) | §§3–4 表 1–3；更晚 [v2](https://arxiv.org/abs/2309.04041v2) 改题为 Evaluation and Enhancement of Semantic Grounding in Large Vision-Language Models；DOI 当前题名随之，两个版本共享 arXiv ID/作者与 DOI，原始登记不等 v2 或其结果公开。 |
| [Verbalizer Re-embedding v1](https://arxiv.org/abs/2309.04174v1) | 09-08 07:42:29 | [09-11 01:10:23](https://api.datacite.org/dois/10.48550/arxiv.2309.04174) | Eqs. (6)–(12) 区分训练同类邻域和测试未知标签，表 3 纯读出与表 4 的对比更新分开。 |
| [Multiple Representation Transfer for ASR v1](https://arxiv.org/abs/2309.04031v1) | 09-07 21:57:39 | [09-11 01:07:03](https://api.datacite.org/dois/10.48550/arxiv.2309.04031) | §§3–4 表 2/4，特权上下文限教师训练；300/2000 小时与 SWB/CH 分账。 |
| [Create Your World: L2DM v1](https://arxiv.org/abs/2309.04430v1) | 09-08 16:45:56 | [09-11 01:16:17](https://api.datacite.org/dois/10.48550/arxiv.2309.04430) | §3.3 区分 replay/蒸馏与采样控制；表 1 是五项序列的单概念，表 2/Limitations 才是组合边界。 |
| [MaskDiffusion v1](https://arxiv.org/abs/2309.04399v1) | 09-08 15:53:37 | [09-11 01:15:33](https://api.datacite.org/dois/10.48550/arxiv.2309.04399) | §3.2、§4.2–4.6 表 1，CLIP 筛选、人偏好及计时各有不同样本。 |
| [Soft Quantization using Entropic Regularization v1](https://arxiv.org/abs/2309.04428v1) | 09-08 16:41:26 | [09-11 01:16:15](https://api.datacite.org/dois/10.48550/arxiv.2309.04428) | 排除：[v1 §§3–5/Figs.1–5](https://arxiv.org/pdf/2309.04428v1)用熵正则 Wasserstein 目标把概率测度近似为有限离散测度；正态、Gamma 等数例不检验模型权重码率、层输出重构或推理消费者，不是这批所找的低位模型机制。 |

**独立 PRE 请求，未写书。** 仅 `MULTIMODAL-EMBODIED-VLA` 的 [Ch26 Action chunk](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk)，在 `H` 与 `E≤H` 的定义段之后、误差递推之前评估是否加一小段。现文交代「每次从当前状态预测多少步、执行多少步」；缺的是另一种动作集合的制备：从同动作接口的历史轨迹离散单步并按观测位移多样性合并/剪枝，把一份可变长词表交给高层策略选择并由低层展开。两者仍用同一时间/反馈/执行上限合同，不把词边界当可达、可组合或无需中断的证明。仅据 [v1 §§3.2–3.4/Alg.1、§4.2/表 2–4](https://arxiv.org/pdf/2309.04459v1)；保留 Medium 对 OPAL 反退、非同实现/观察条件、数据覆盖和离线造词成本，缺关键动作或重观测超预算时保较短或单步原动作和可信控制器。请非作者复点附近正文是否已有等价分支、精确放置及证据边界后再决定；不写 §6 或共享文件。
