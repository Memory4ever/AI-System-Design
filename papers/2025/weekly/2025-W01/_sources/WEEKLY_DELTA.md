# 2025-W01：周级增量的来源与筛选

只处理北京时间 2024-12-29～2025-01-04。[复用日报与旧稿说明](DAILY_REUSE.md)独立维护原窗对照。未使用 arXiv Catchup；不访问停查来源，不以本账改写已验收 Daily 的时间。

## 已识别的工程材料

在各 PyPI 项目 `/pypi/<package>/json` 取 `releases` 中非空文件版本，按每版本最早 `upload_time_iso_8601` 换成北京时间筛窗；只代表实际分发事件，不代理 GitHub Release、开发提交或规范版本。逐源首尾摘要在周报 §2。

- SGLang：[post1](https://pypi.org/pypi/sglang/0.4.1.post1/json) wheel 上传 2024-12-27 16:11:33Z、SHA-256 `84addac9ef78b1df32dc23b6fa943af68bc54a5245763a8ddb8635be7934cf9d`；[post2](https://pypi.org/pypi/sglang/0.4.1.post2/json) 2024-12-29 16:12:08Z、`96216c01dbb96c9e8ab7828ef96c1b9cbfe339269d08a8993c1e1a58f794f680`；[post3](https://pypi.org/pypi/sglang/0.4.1.post3/json) 2024-12-29 22:26:21Z、`22a49bbbd8399f3d4ec377f0b6eeb10bb4ae648702adb02f8af64e72f77b61f7`。三份 wheel 实际下载并验 SHA-256，静态 ZIP 内容对比，未运行、安装或基准。post2 增加模型/推测输入类型，修改 scheduler/prefill 等代码；post3 增加 `return_token_ids` 接口和一批按 device/shape/precision 的配置。后二者都是北京时间 12-30，同一发布家族，不把两份 wheel 当两个机制首创或以配置文件推吞吐。精确调用路径待首批校准后核。
- MCP [Python SDK v1.1.3](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.1.3)和 [v1.2.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.2.0) 各有官方变更说明，PyPI 真实上传分别为 2025-01-03 23:54:39 和 01-04 00:23:36（北京时间）。拟核 v1.2.0 的 FastMCP 从函数声明生成工具 schema 以及 Context 与参数校验的边界；SDK 变更不记新的规范 revision。分别保留资源、会话身份与权限的责任边界。
- [KServe 官方 Release 第 3 页](https://github.com/kserve/kserve/releases?page=3)直接取 HTML 列表和条目 `relative-time`，10 个条目从 2025-05-27 的 v0.15.2 到 2024-07-28 的 v0.13.1。夹窗的相邻项是 `v0.15.0-rc0` 2025-01-27T21:59:47Z、`v0.14.1` 2024-12-25T04:23:53Z；不用公共 REST 返回的 403 推「没有发行」或外推到普通 commits。

### 官方发行列表补查

按 GitHub Releases 卡片的 `data-release-anchor` 分组取各卡内首个 release `relative-time`，不把下一张卡的时钟或同卡 commit 时间当发行日期。下列前后界为 UTC；只在此卡片范围内讨论当窗命中，不交代理不到的普通提交、已移除条目或另源分发：

| 来源 / 真实停点 | 跨窗前后界及处置 |
| --- | --- |
| [PyTorch 第 2 页](https://github.com/pytorch/pytorch/releases?page=2)，10 卡 | v2.5.1 `2024-10-29T17:58:24Z` → v2.6.0 `2025-01-29T17:18:54Z`，该卡片段无当窗正式发行。 |
| [Megatron-LM 第 5 页](https://github.com/NVIDIA/Megatron-LM/releases?page=5)，10 卡 | core_r0.9.0 `2024-10-24T10:30:36Z` → core_r0.10.0 `2025-02-17T17:31:57Z`，区别实际分发；两端之间无当窗卡。 |
| [DeepSpeed 第 4 页](https://github.com/deepspeedai/DeepSpeed/releases?page=4)，10 卡 | v0.16.2 `2024-12-18T17:51:35Z` → v0.16.3 `2025-01-21T22:30:14Z`，均在窗外。 |
| [verl 第 2 页](https://github.com/verl-project/verl/releases?page=2)，7 卡 | v0.1 `2024-12-11T16:14:55Z` → v0.2 `2025-02-15T15:18:59Z`，公开 Release 卡序列无窗内项。 |
| [vLLM 第 7 页](https://github.com/vllm-project/vllm/releases?page=7)，10 卡 | v0.6.6.post1 `2024-12-27T06:24:26Z` → v0.7.0 `2025-01-27T05:50:13Z`，该卡片段无命中。 |
| [SGLang 第 5 页](https://github.com/sgl-project/sglang/releases?page=5)，10 卡 | v0.4.1 `2024-12-25T23:27:01Z` → v0.4.3 `2025-02-14T02:50:47Z`，只证可见列表不覆盖 post 包；官方 PyPI 工件独立纳入 post2/post3。 |
| Triton [第 1 页](https://github.com/triton-lang/triton/releases)到 v3.4.0，第 2 页解析无 release 卡；定点 [v3.1.0](https://github.com/triton-lang/triton/releases/tag/v3.1.0) 与 [v3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0) | 正式 release clock `2024-09-24T17:41:27Z` → `2025-01-22T17:37:24Z`；同页 commit 时间不用于归窗，停在已核具名标签和实际包序列，不声称原分页完整。 |
| [FlashInfer 第 38 页](https://github.com/flashinfer-ai/flashinfer/releases?page=38)，10 卡 | v0.2.0.post1 `2024-12-23T00:49:27Z` → v0.2.0.post2 `2025-01-31T19:49:18Z`。前者 PyPI 到北京时间 01-09，正是标签与分发时钟分离的例子。 |
| NCCL [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2)只到 v2.28.3-1，第 3 页未解析到卡；定点 [2.23.4-1](https://github.com/NVIDIA/nccl/releases/tag/v2.23.4-1) 与 [2.24.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.24.3-1) | `2024-09-17T06:41:17Z` → `2025-01-07T10:01:15Z` 均窗外。只采用此阶段两条具名卡、NVIDIA release notes 与分发证据；缺有界完整早期列表。 |
| [Transformers 第 12 页](https://github.com/huggingface/transformers/releases?page=12)，10 卡 | v4.47.1 `2024-12-17T15:42:54Z` → v4.48.0 `2025-01-10T12:14:21Z`，无当窗发行卡。 |
| [Ray 第 4 页](https://github.com/ray-project/ray/releases?page=4) → [第 5 页](https://github.com/ray-project/ray/releases?page=5)，各 10 卡 | 第 4 页底 v2.41.0 `2025-01-23T10:02:16Z` → 第 5 页首 v2.40.0 `2024-12-04T00:01:15Z`，相邻页边界夹窗。 |

## 具名论文日期链

以[窗口所用的官方假日与公告规则](../../../01/_sources/daily-20250104/DISCOVERY.md#已验证具名日期样本)为入口：12-31 与 01-01 美东顺延，01-02 20:00 EST 的名义最早界是 01-03 01:00Z。实际查每个具名 DOI 对象的 `relationships.client.data.id=arxiv.content`、`state=findable` 和 v1 提交字段；表列注册上界，不是实际公告钟点。原件格式为 `https://api.datacite.org/dois/10.48550/arXiv.<ID>`；需要证据仍看确版正文及有实际信号的早稿/撤回。

| 精确 v1 | 原 Submitted（UTC） | DataCite Registered（UTC） | 当前日期判读 |
| --- | --- | --- | --- |
| [2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656v1) | 2024-12-31 21:55:10 | 2025-01-03 03:41:17 | BJT 01-03 arXiv；[2024-11-26 作者模型公告](https://allenai.org/blog/olmo2)明确技报未来才发，若纳只用增量消融，不重报模型发布。 |
| [Multimodal Textbook](https://arxiv.org/abs/2501.00958v1) | 01-01 21:29:37 | 01-03 03:48:39 | BJT 01-03 arXiv；完整题摘提出时间对齐教程数据，待定点核同家族/准入。 |
| [CodeElo](https://arxiv.org/abs/2501.01257v1) | 01-02 13:49:00 | 01-03 03:55:54 | BJT 01-03 arXiv；限普通编程的受控评价，无目标攻击、无漏洞复现。 |
| [Image Safety Judge](https://arxiv.org/abs/2501.00192v1) | 12-31 00:06:04 | 01-03 03:30:02 | BJT 01-03 arXiv；只核防御政策条件和图片评审证据，不采有害图像生成及规避。 |
| [Dynamic Scaling of Unit Tests](https://arxiv.org/abs/2501.01054v1) | 01-02 04:33:31 | 01-03 03:50:58 | BJT 01-03 arXiv；只核普通算法题的测试预算和验证错误，未作采用承诺。 |
| [SSM Bottlenecks](https://arxiv.org/abs/2501.00658v1) | 12-31 22:06:39 | 01-03 03:41:21 | BJT 01-03 arXiv；题摘提出 recency、smoothing 两侧约束，须定点核同会务家族与理论条件。 |
| [VideoAnydoor](https://arxiv.org/abs/2501.01427v1) | 01-02 18:59:54 | 01-03 04:00:00 | BJT 01-03 arXiv；定点区分参考外观与轨迹控制。 |
| [VideoRefer](https://arxiv.org/abs/2501.00599v1) | 12-31 18:56:46 | 01-03 03:39:54 | BJT 01-03 arXiv；定点区分对象时空表示和数据/评价共变。 |
| [WeAudit](https://arxiv.org/html/2501.01397v1) | 01-02 18:16:26 | 01-03 03:59:17 | BJT 01-03 arXiv；具名 CHI 早稿线索需比原研究设计，不照搬旧评分。 |
| [AutoPresent](https://arxiv.org/abs/2501.00912v1) | 01-01 18:09:32 | 01-03 03:47:30 | BJT 01-03 arXiv；检验结构化产物和渲染后的评价是否有独立反侧。 |
| [LUSIFER](https://arxiv.org/abs/2501.00874v1) | 01-01 15:43:07 | 01-03 03:46:35 | BJT 01-03 arXiv；检验对齐不等多语 supervision 的具体协议。 |
| [PaD-TS](https://arxiv.org/abs/2501.00910v1) | 01-01 17:53:43 | 01-03 03:47:28 | BJT 01-03 arXiv；后续 AAAI 刊版不倒改此事件。 |
| [MapEval](https://arxiv.org/abs/2501.00316v1) | 12-31 07:20:32 | 01-03 03:33:00 | BJT 01-03 arXiv；题摘主要是地理/服务分组任务，不因通用工具用语纳入，一般范围排除。 |

针对旧稿的窗外组，01-03（美东周五）及之后提交的 EnerVerse、VITA-1.5、Virgo、Segment-Level DPO、Ingredients 最早由周日 20:00 EST 后的公告公开，北京 01-06；同一 DOI 上界在 01-06 02:20～02:25Z。更晚的 Scaling Laws for FP Quantization、ToolHop、Personalized Graph-Based Retrieval、REINFORCE++、DPO Kernels 的同一 DOI 上界在 01-07/08Z；按其 v1 提交日期和周末日程，arXiv 最早也晚于本窗。有作者首发线索才另核更早公开，不从任一数据库的提交字样抄为本窗日期，不在本周搬动旧稿。AI for Science、暂停源和不宜纳的对抗内容仅做范围排除。

## 首批独立准入校准

复核者 Arendt（非 W01 作者，2026-12-08）独立确认两份 SGLang wheel 哈希与相邻改动、MCP 固定版 schema/调用源码及 OLMo 2 的假日和精确 DOI 注册联合界、v1 §3.2–3.3。SGLang 与 MCP 按标准审阅，OLMo 2 消融深入审阅。动态单测亦可准入，限普通算法题的生成与验证预算。代表排除：KServe v0.14.1 在窗外但不是整源覆盖；MapEval 题摘只支持地理任务协议，不足以改变通用设计；BFL 正式公告和合作预告均不能证明分发时间或 FP4 因果收益。独立校准不是整周复核。

## 第二批已读证据停点

独立准入校准：Erdos（非本周作者）复核九篇精确 v1、各 DOI 的官方登记方/状态及官方假日日程。Multimodal Textbook、VideoRefer、VideoAnydoor、LUSIFER、CodeElo、WeAudit、AutoPresent、Image Safety Judge、PaD-TS 准入，均保留定点证据边界；Graph G2PT、SeFAR 不入。VideoRefer 作者仓库记 01-01 代码/benchmark 发布，分开处理该事件与 v1 正文，不以仓库回顾说明推算论文公开日期或时区。WeAudit 后续会议刊版是 CSCW/PACM HCI，非 CHI。该复核同时通过 OLMo 2 的窄 Books 写前建议；[Ch28 正文](../../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)已由非写入者读回，实际写入通过。下面的「待判」为准入校准当时的停点，当前处置见 README §3–6。

- [SSM v1](https://arxiv.org/html/2501.00658v1) §3.1、§4.2/Fig.5、§6/Table 2。该文把历史影响衰减与表示变得相似分开；Figure 5 将 mixer 与 block 输出区分。双极化的四层模型在合成记忆 256 键值对条件下从同四层基线 33.52 到 81.56；两层设定中仅保留通道的 56.39 反略优于双通道 54.74。固定参数是状态更新的一类约束，不是原样存储整段历史；不外推到所有 SSM、GDN 或真实长上下文长抽取。这条早稿定点检查受阻：[投稿 forum](https://openreview.net/forum?id=6WQq5KBejG)及[会议稿 forum](https://openreview.net/forum?id=pymXpl4qvi)均提示验证。01-03 arXiv 公告仍成立，但不据此确定同核心首次公开，不入本窗候选。
- [Multimodal Textbook v1](https://arxiv.org/html/2501.00958v1) §3.2、§5.4/Table 6：语音转写、局部 OCR 与关键帧以顺序拼成教材场景；与该训练设置相比，移除 ASR refinement / OCR 的 1-shot 分数分别从 31.1 到 26.2 / 28.8；OBELICS 的困惑度更小，但这个 1-shot 分数仅 22.8。不同数据集之间不是单因素对照，不把语义/时间联系或新增标签成本混成单一密度指标；该实验证据仅覆盖英文教学素材。待判 Ch27 是否缺具体约束。
- [VideoRefer v1](https://arxiv.org/html/2501.00599v1) §3.2、§4.3/Table 5–6：给定对象的多帧表示可显式聚合时间证据，作者单/多帧对照支持指定 refer 任务；训练数据描述深度与 QA 的对照是另一轴。无视频内一切关系或任意时间切分的保证。待判 Ch23 是否已有对象时间标识与评价拆分。
- [VideoAnydoor v1](https://arxiv.org/html/2501.01427v1) §3.1–3.3、§4.3–4.4/Table 3–4：以稀疏轨迹驱动外观条件和目标运动，且去掉 Pixel Warper 的消融与同实现配置对照损及作者身份保持代理；20 人对 20 组片段的评价，几个基线共同以编辑过的首帧作输入。不能推物理动作可行、安全或任意遮挡时轨迹保持。待判同类表示边界是否已覆盖。
- [LUSIFER v1](https://arxiv.org/html/2501.00874v1) §3、§4.4/Table 2、§4.6/Table 3：多语言 encoder 和英语 embedding 任务端用 connector 对齐，分开 alignment 与后续 representation finetuning；不是冻结所有组件的无训练转换。跨语平均比较中，IndicCrosslingual 的改进不意味着 STS17/22 也改进，两项均略低于 E5-Mistral。这里不把另一份语言列表、模型版本或评价算作零样本英语表现；待判 Ch12 直接覆盖。
- [CodeElo v1](https://arxiv.org/html/2501.01257v1) §3.3/§4.1/§5.2–5.3/§6.2：可比性依赖共同在线判题环境、同级比赛与计分协议；同一模型在语言切换、赛事选择和可解题数近底部时评级会变化。具体约束上候选不是新排行榜；待判 Ch66 现有协议绑定与按分层报告的覆盖。
- [WeAudit v1](https://arxiv.org/html/2501.01397v1) §4–6：结构化收集发现、众包可理解性核验与从业者行动性是不同环节。即使整体同意率较高，作者记录少数场景专家组理解而多数复核者不理解；不能把众包多数当实际公允或风险已治理。1 月 29 日 [Qeios 稿](https://www.qeios.com/read/B1LXNV/pdf)在此 arXiv 日期之后，不用作改日期依据。待核别的实际早稿信号和 Books 目标；仅纳人类治理问题。
- [AutoPresent v1](https://arxiv.org/html/2501.00912v1) §3.3、4.1/4.3、5.5/Table 6、§7：执行通过与渲染后满足条件不是同一验收；迭代细化在单页数据的三档输入报告中小幅上涨，但没有整套演示文稿一致性、真实用户工作流或相同预算的收益。是否有必要新增到候选，取决于与当前复用日报、书中渲染检查的差额。
- [Image Safety Judge v1](https://arxiv.org/html/2501.00192v1) §3、§4.1–4.3/Table 2–3：有限安全判别中把多条规则拆成可核条件，并把分值无法判断的情况转入额外看图判断。比较固定的分类集合；标签对应限定的策略与有限构造样本，不能认证主观政策、实际新流量或部署安全。只核非操作性的防御判断，不保留生成或规避的内容。进一步准入需确认是否只复用既有规则引擎解释。
- 边缘旧稿题摘：[Graph G2PT](https://arxiv.org/abs/2501.01073v1)只展示图节点/边生成与目标应用，没有直接改变文本/多模态基础系统的通用决策，不采分子设计；[SeFAR](https://arxiv.org/abs/2501.01245v1)的对照主要是特定短时动作识别，基础模型验证也针对细粒度领域语义，未提出供本项目采用的通用机制。[PaD-TS](https://arxiv.org/abs/2501.00910v1)在每样本真实性之外明示总体边缘和关系分布的分开约束，不能以领域名直接排；需定点看是否改变 Ch27 的合成数据审查，以及 AAAI 同核心首公开归属。

## 独立复核补查

- **LightningDiT：** [作者仓元数据](https://api.github.com/repos/hustvl/LightningDiT) `created_at=2025-01-01T22:11:37Z`；[固定初始提交](https://github.com/hustvl/LightningDiT/commit/0e483457f4f142f57c5ca164f7d172880e1055a6) committer `2025-01-01T22:15:00Z`（北京 01-02），该版 [README](https://github.com/hustvl/LightningDiT/blob/0e483457f4f142f57c5ca164f7d172880e1055a6/README.md)自标 01-02，且已包含同核心配置及评估代码。当前 README 记 01-01，Git 时间和当前公开状态不能单独证明首次公开或当时已有论文全文。[v1 DOI](https://api.datacite.org/dois/10.48550/arXiv.2501.01423) 为 `arxiv.content/findable`，提交 01-02T18:59:40Z、注册 01-03T03:59:54Z，arXiv 事件在北京 01-03。作者可马上对比固定仓与[v1 §5.2、§6.2 / Tables 2、4](https://arxiv.org/html/2501.01423v1#S5.SS2)：Table 4 DINOv2 分支的 gFID 22.62→15.82 而 rFID 0.26→0.28，是可改变重建验收的具体反侧。不要讲成组合配置的 21.8 倍可归因给单项。确认这组对照是否相对仓版确为新增，再判 Ch24/Ch23 的覆盖；不证实仓的公开日期不妨碍先做版本差额对照。
- **LTX-Video：** [作者仓回顾](https://github.com/Lightricks/LTX-Video#december-31st-2024-research-paper)将报告标作 12-31、模型初始发布明确为 11-21；[当期固定提交](https://github.com/Lightricks/LTX-Video/commit/d4269dbdb139c9c0d4a8e4330b4e8a1d5b105c25) committer `2025-01-03T13:12:16Z`，实际补入 arXiv 链接和引用，不为 12-31 公开背书。[精确 v1 与 §4.4](https://arxiv.org/html/2501.00103v1#S4.SS4)可立即与初版仓、模型材料对照：模型初发不可重报，技报的解码器最后一步去噪以及有/无该步的内部偏好测试才是待评差额。偏好测试未给完整绝对成本，也不保证长视频；只在核明早版是否已有同一证据后决定是当窗新增还是排除。arXiv 日期链复用 [Daily 的原条目](../../../01/_sources/daily-20250104/DISCOVERY.md#题摘续查的分流记录)。
- **工程调用独立核对：** 逐个重取 SGLang 三个 wheel，哈希与上表相同。post3 `scheduler.py` 1270–1274、`detokenizer_manager.py` 返回对象和 `tokenizer_manager.py` 666–675 区分显式 opt-in 与 skip-tokenizer 路径；无运行或性能复现。MCP 两个 PyPI 时间与上表相符；固定 v1.2.0 [参数元数据实现](https://github.com/modelcontextprotocol/python-sdk/blob/v1.2.0/src/mcp/server/fastmcp/utilities/func_metadata.py#L46-L68)先校验业务参数，再合并服务端直接传递的 Context，不是授权。动态单测 [v1 Table 2](https://arxiv.org/html/2501.01054v1#S4.SS3) 的两种错误方向及作者分母已落 README。
