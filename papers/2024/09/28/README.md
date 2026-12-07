# Daily Research — 2024-09-28

**规范：** V3
**窗口：** 2024-09-27 ～ 2024-09-27
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T20:50:05+08:00

## 1. 结论

长 prompt 的部分计算可在各 stage 已有所需前缀 KV 后重叠。Mnemosyne 的预填和输出在不同并行配置、序列规模与尺度下测量。将可重复比较的两个响应标为平局时，需要保留第三种观测。Ch34 已补齐平局对相对参考间隔的约束，并保普通明确胜负的训练分支。

原始当日公告为 482 New、55 Cross、273 Replacement。44 个家族均完成审阅，其中 14 项深入、30 项标准。2 项写入 Books，另 2 项由现有章节承载。独立复核通过，历史原件的保留范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[模型日志](https://help.openai.com/en/articles/9624314-model-release-notes)和 [API 历史](https://developers.openai.com/api/docs/changelog)的 09 月区间。 | 受阻 | 发布时间角色有界，现行精选和 RSS 不能恢复完整学术历史目录。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[API 历史](https://docs.anthropic.com/en/release-notes/api)，同期 [News](https://web.archive.org/web/20240926203643id_/https://www.anthropic.com/news)取得原正文，截面最新 09-19。 | 受阻 | 日内 04:36 回放已恢复；其后发布须由可见日期窗口确认。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)及 [AlphaChip](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/)具名日期。 | 受阻 | 09-26 已有的日期可证，完整旧研究日索引未恢复。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[AI Blog p9](https://ai.meta.com/blog/?page=9)、[本月工程档](https://engineering.fb.com/2024/09/)、[Llama 3.2](https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/)和 [UNGA](https://about.fb.com/news/2024/09/meta-at-unga-2024/)原角色。 | 受阻 | Llama 技术发布在前，UNGA 作者 UTC 09-27T16:00:06Z 已是次日。当日完整研究目录不可恢复。 |
| SRC-QWEN | [Blog p5](https://qwenlm.github.io/page/5/)和 [p6](https://qwenlm.github.io/page/6/)有界，[72B AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)按具名版本。 | 已检查 | 前日工件的角色保留原日，Qwen 有界入口未见独立当日具名更新。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 09-05→12-10](https://api-docs.deepseek.com/updates/)。 | 已检查 | 仅证可见发布段，无该公司所有历史目录的覆盖声明。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[GitHub](https://github.com/MoonshotAI)与 [平台技术变更](https://platform.kimi.com/blog/posts/changelog)，读取 08-28、09-30、11-04。 | 已检查 | 联网搜索是 09-30 条目，本窗该可读段无具名新增。 |
| SRC-TENCENT-HUNYUAN | 用户整源停止及同身份保持，未请求。 | 受阻 | 用户允许恢复后按本日期使用原页。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布档](https://docs.z.ai/release-notes/new-released)，[CogVideo main](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-26&until=2024-09-28)日期段恢复 #364/#365，两条均无技术准入增量。 | 受阻 | 当日 CogVideo main 已读回，现行 Research 未给旧日细目。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)及 2024 类型 1/2 的 token 0/20/40。 | 受阻 | 后页无实际对象，不能用总数代替覆盖。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[Release](https://github.com/PaddlePaddle/ERNIE/releases)和 [sitemap](https://ernie.baidu.com/sitemap-0.xml)，仅有界旧史。 | 受阻 | 无 09-27 目标原始研究日档。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)和 [2025 首稿](https://arxiv.org/abs/2505.07608)。 | 不适用 | 登记系列 2025 年首次出现。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术 blog](https://agent.minimax.io/docs/techblog)和 [组织](https://github.com/MiniMax-AI)，英中 news p9–10。 | 受阻 | 目前只有后续选录，需 2024-09-27 的技术资料。 |
| SRC-ARXIV | [09-27 当前公告原榜](https://web.archive.org/web/20240927154747id_/https://arxiv.org/list/cs/new)，[更早回放](https://web.archive.org/web/20240927001937id_/https://arxiv.org/list/cs/new)仍上期，不混。 | 已检查 | 两个额外回放被限速。DataCite 辅证随后取得全窗计数 985，只抽首批，正式榜为主。 |
| SRC-OPENREVIEW | 本窗优先可用精确 arXiv 与机构材料，未请求停止的入口或已停身份。 | 未触发 | 出版身份只按已可用作者/刊方原件。 |
| 表外：[ViDoRe / ColPali](https://github.com/illuin-tech/colpali) | [ColQwen2 主仓](https://huggingface.co/vidore/colqwen2-v0.1/commits/main)精确上传与模型卡，[colpali-engine 0.3.1](https://pypi.org/project/colpali-engine/0.3.1/)发布及 wheel 代码。 | 已检查 | beta 更名后的提交历史同一，证据限所发布实现。 |

[来源入口与停止点](../_sources/daily-20240928/SOURCE_NOTES.md) · [论文首列、修订与排除](../_sources/daily-20240928/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Mnemosyne：前缀阶段就绪与历史 KV 并行](https://arxiv.org/html/2409.17264v1) | 2024-09-27 | 同一请求的 chunk 按本阶段前缀状态放行，长输出另通过沿序列分开历史 KV 承担读费。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#等长-chunk-也不代表等量工作) 的 chunk×stage 与 prefix 就绪，分片合并见 [Ch43 完整支持集](../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) |
| [DPO ties：为平局保留第三个事件](https://arxiv.org/html/2409.17431v1) | 2024-09-27 | 在清楚两侧胜负之外以平局相对 margin 目标建模，避免强行指派训练方向。 3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#相对-margin输出锚与两侧更新不是同一件事)，已独立校验实际落盘 |
| [MaskLLM：学习局部 N:M 掩码的分布](https://arxiv.org/html/2409.17481v1) | 2024-09-27 | 固定基座权重时通过可学习的候选掩码来分离校准和训练规模，还能复用掩码先验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SEAL：结构搜索后重新于校准集拟列](https://arxiv.org/html/2409.17372v1) | 2024-09-27 | 给非均匀 attention、MLP 深宽子网不同恢复自由度，并把剪列与剪行的影响分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [任意低比特 GEMM：位平面与恢复布局](https://arxiv.org/html/2409.17870v1) | 2024-09-27 | 整数 Tensor Core 的原生位宽有限时，重新安排位平面的布局与累积，折算恢复开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [多语言长上下文：针、语种和分词口径](https://arxiv.org/html/2409.18006v1) | 2024-09-27 | 把跨语言长度、针插入和问题清晰程度拆开，找出长 context 比较的混杂。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MIO：四模态离散输入经分阶段联合训练](https://arxiv.org/html/2409.17692v1) | 2024-09-27 | 用共享因果序列消费交错的多种离散 token，并区分训练阶段对支持任务的影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EMOVA：语音内容和声学风格分别交付](https://arxiv.org/html/2409.18042v1) | 2024-09-27 | 用语义语音 token 与风格条件桥接已有视觉语言模型，以对照方式读联合训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [REAL：以回答距离取样偏好对](https://arxiv.org/html/2409.17169v1) | 2024-09-27 | 同一预算比较相似、随机和不相似已标 pairs，前置可用于决定人工审校优先序。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [下一词收敛：用共现分离 FFN 和 Attention 阶段](https://arxiv.org/html/2409.17335v1) | 2024-09-27 | 显式构造可实现训练数据与分阶段优化，使未见组合外推须满足的数据条件可核验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ICoT：逐步移除显式 ASR 中间信号](https://arxiv.org/html/2409.17353v1) | 2024-09-27 | 区分需要读过的转录监督与推理时直接语音输出，调节首次音频延迟和可理解性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [直接偏好策略的零阶更新](https://arxiv.org/html/2409.17401v1) | 2024-09-27 | 把人类两轨迹的二值比较用作方向估计，说明随机动力学中约束和查询的代价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [奖励长度偏差的局部差分校准](https://arxiv.org/html/2409.17407v1) | 2024-09-27 | 从小长度差近似提取奖励差中的质量项，再估条件长度偏差，和直接全局回归对照。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GemFilter：浅层筛选后重新执行短输入](https://arxiv.org/html/2409.17422v1) | 2024-09-27 | 把用于定位的浅层计算和保留 token 后的全模型重算分开，不以减少 token 数当无损。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HaloScope：无标回答的子空间弱标签](https://arxiv.org/html/2409.17504v1) | 2024-09-27 | 用内部回答表征的局部异常分数组伪标签，再验证检测器的标签缺口与域迁移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [有声视频生成：对齐异步去噪时钟和表征](https://arxiv.org/html/2409.17550v1) | 2024-09-27 | 两个预训练扩散器的时钟原不一致，显式调节时间并接入独立跨模态特征。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [像素空间后训练：端到端保留潜空间采样接口](https://arxiv.org/html/2409.17565v1) | 2024-09-27 | 先对预测潜变量解码再给像素监督或偏好信号，验证可见差异能否回传。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Flexiffusion：按去噪段选计算路径](https://arxiv.org/html/2409.17566v1) | 2024-09-27 | 把 U-Net 分支复用和 NFE 改动纳入按段搜索，观察搜索成本和质量曲线。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Attention 的噪声 token 选择与良性过拟合](https://arxiv.org/html/2409.17625v1) | 2024-09-27 | 在显式标签翻转时分开插值训练、选择 token 机制及测试误差，控制信号噪声比。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Transformer 记忆容量的上下界](https://arxiv.org/html/2409.17677v1) | 2024-09-27 | 以参数量和可分离的有限序列为单位，考察次词记忆建构和证明界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FIBE：用受约束重新填空检测陈述冲突](https://arxiv.org/html/2409.17173v1) | 2024-09-27 | 保留同一故事框架再比较多次生成，减少自由重采样令陈述互不可比。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Proof of Thought：生成的逻辑对象还需通过解释器](https://arxiv.org/html/2409.17270v1) | 2024-09-27 | 将模型提出命题和结构化验证的解析/检查分开，显式保假设。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [MIPO：改变 DPO 相对难对的干预幅度](https://arxiv.org/html/2409.17545v1) | 2024-09-27 | 用起始参考和数据标注方向界定不同对的偏离压力，比较与统一 beta 的行为差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [三维触觉：统一几何表示和力基监督](https://arxiv.org/html/2409.17549v1) | 2024-09-27 | 把传感器观测映到自身 canonical 手部坐标，并以接触力的结构信号作预训练。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MECD：长视频把事件先后和因果配对分开验](https://arxiv.org/html/2409.17647v1) | 2024-09-27 | 把简单问答改为多事件结构注释，分别看存在性/时序上的虚假因果。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FactorSim：把玩具模拟器定义拆成可测试接口](https://arxiv.org/html/2409.17652v1) | 2024-09-27 | 状态、动态、条件和奖励分开生成后，用测试检查合并组件能否执行。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [IVG：推理时用可比较的局部值引导](https://arxiv.org/html/2409.17819v1) | 2024-09-27 | 用价值估计改变解码偏好，分开模型输出质量、reward 与额外搜索。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PEDRO：按 prompt 生成适配向量](https://arxiv.org/html/2409.17834v1) | 2024-09-27 | 令各层参数高效更新消耗当前上下文，使用静态 LoRA 对照质量和推理开销。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LM-GC：语言模型作无损梯度编码先验](https://arxiv.org/html/2409.17836v1) | 2024-09-27 | 字节序列进入模型概率编码后，需同时满足可逆性、位数和编码成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉语言组合性：把难正样本从难负样本中分离](https://arxiv.org/html/2409.17958v1) | 2024-09-27 | 在词面近似下分别控制正确与错误配对，暴露单用 hard negative 时的误判。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [程序组合的生成困难：长度与概率相乘的条件](https://arxiv.org/html/2409.18028v1) | 2024-09-27 | 给相同功能原子与其组合定义成功概率账，检验附加边界和长度怎样改变生成难度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Lotus：扩散适配稠密视觉时减少目标不确定性](https://arxiv.org/html/2409.18124v1) | 2024-09-27 | 按受控步骤比较把预训练去噪转为单步稠密预测和局部误差的配合。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EPTQ v2：把 Hessian 权重和激活逐步纳入分开消融](https://arxiv.org/html/2309.11531v2) | 2024-09-27 | 同一量化网络比较 Sample-Layer Attention 的校准分布与激活 drop，不把总延迟归因一项。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [少见知识 v3：检索内的显式句级提示](https://arxiv.org/html/2403.01432v3) | 2024-09-27 | 正文库和模型保持后，另把检索内的提示句写入输入，作为已有长文检索的独立对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [NumeroLogic v2：数字位置标记对比空白 token](https://arxiv.org/html/2404.00459v2) | 2024-09-27 | 新对照试区分结构分隔和仅加生成步骤。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MMCode v2：图移位与替代文本条件](https://arxiv.org/html/2404.09486v2) | 2024-09-27 | 把同任务里真实图、自动图描述与摆放位置分开比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AoT v2：同生成器和过滤器的直接 CoT 对照](https://arxiv.org/html/2406.12442v2) | 2024-09-27 | 为原格式对照增加公平一些的生成来源，分开格式和测前筛选。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LLM 算法分析 v2：层次检索与动态递归](https://arxiv.org/html/2407.14788v2) | 2024-09-27 | 扩展调用图的分析对象，分开每轮参数与递归子问题由前一步决定的误差。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Chat-Scene v3：从静态 3D 对象身份到 2D 视频输入](https://arxiv.org/html/2312.08168v3) | 2024-09-27 | 增加无深度普通 RGB 视频的追踪候选路径，以重验对象身份接口。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [EDA-DM v2：跨 scheduler 和时步度量的校准对照](https://arxiv.org/html/2401.04585v2) | 2024-09-27 | 用取样的时步分布、同模型改 sampler 或打分度量检查量化校准影响。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Residual regions v2：早层稳定形状能否到更深层](https://arxiv.org/html/2409.17113v2) | 2024-09-27 | 保持原插值对照的意义，再单列第 1 层与第 7 层的边界可见性。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [特征学习的缩放效应取决于初始核谱](https://arxiv.org/html/2409.17858v1) | 2024-09-27 | 在可解模型中分开时间指数、宽度瓶颈与是否需要覆盖初始核的弱方向。 3 + 2 + 2 = 7 | 深入完成 | 整合 `WORLDVIEW-SCALING-LAW` [Ch7](../../../../books/part-01-worldview/07-scaling-law.md#模式谱与训练事件解释平滑曲线的条件分支)，已独立复核实际写入 |
| [多语指令评价 v3：控制同一套题的人译与机译](https://arxiv.org/html/2406.12822v3) | 2024-09-27 | 在旧的原生／翻译训练和评价差异中，增加同题翻译方式对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ColQwen2 v0.1：文档按有界可变网格产生多向量](https://huggingface.co/vidore/colqwen2-v0.1/blob/6b9ef3c32c97c0bb3be99bc35a05d9f30e0cada5/README.md) | 2024-09-27 | 将 Qwen2-VL 可变页网格连到逐位置投影及 MaxSim，明确视觉预算与索引兼容边界。 2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) 的编码产物、MaxSim 消费与索引回归 |

## 4. 证据与知识整合

### [Mnemosyne：前缀阶段就绪与历史 KV 并行](https://arxiv.org/html/2409.17264v1)

New #38 exact §§4.2–4.5 Figs.9–12。Prefill 知道后继输入，后块在前块本 stage KV 已好时可进入，不必等所有 stages；跨步 decode 仍有 token 依赖。KVP 将同 query 发送到各分片，从局部归一化统计合出 attention，按增长接入完整 worker；有归约、同步和状态分配费。§6.1–6.5 在 Sarathi-Serve、RoPE 拉伸 Llama-3 8B/70B 和最多 128 H100/IB，Fig.15 的 30s TTFT 到约 2M（8B）与 Fig.17 的 10M decode-only TBT 不合并成同 SLO。Fig.18 分 chunk size 和并行度，Fig.22 混合 batch 会付出干扰。原不做模型任务质量或跨网络复现，既有 Books 承载执行机制。

### [DPO ties：为平局保留第三个事件](https://arxiv.org/html/2409.17431v1)

New #126 exact §§2.2–2.3 Eq.17–21，RK/Davidson 平局导数随换位反号，把 reference-relative reward margin 牵向零，保持 reference 的相对赔率而不强制回答等绝对似然。Figs.1/3、§3.1–3.2 与 App.A/C 说明不同数据对。WMT 等用近等 BLEURT、TL;DR 用小 reward margin 创造代理 ties；二元强纳平局的任务表现多退，同 KL 可看显式模型，Task frontier、分类和人工真平局是不同证据。 在 Ch34 保明确平局对相对概率比的约束和不稳定回退。

### [MaskLLM：学习局部 N:M 掩码的分布](https://arxiv.org/html/2409.17481v1)

New #155 exact §3 Eq.4–8/Figs.2–3 和 §4 T1–5。局部 M 个权重的可行 N:M 掩码用 Gumbel-Softmax，硬掩码才供静态部署。冻结权重主体与 SparseGPT 可更新权重单列；Fig.4 随浏览样本增加 PPL 改变，先验加速 T2 受训练预算/样本口径。一项稀疏 GEMM 的收益依目标稀疏硬件、工作负载及实际物理打包，不从 PPL、名义零值或存储直接换吞吐。

### [SEAL：结构搜索后重新于校准集拟列](https://arxiv.org/html/2409.17372v1)

New #90 exact §§3.1–3.4 Figs.2,5 Eq.6–8。先按权重评分决定初始化，再搜索不等各层保留，借小校准集以 ADMM 恢复保留的列；删输出行的维度不能由其他行补回。§4 T2–5 的继承比例、PPL、下游和卡上时延分别受查找空间/shape。无需重训不等无初始化与校准预算。与 09-25 的 NVIDIA 51B 对应另一公开家族和训练/搜索流程。

### [任意低比特 GEMM：位平面与恢复布局](https://arxiv.org/html/2409.17870v1)

New #358 exact §§3–4/Figs.1–4/T1–2。权重与激活分解成 bipolar bit planes，Tensor Core 二值内积后按位权恢复，数据变换和 shared-memory layout 各计。T1 大方阵、T2 Llama2-7B 三种张量形状及 QLoRA 恢复基线视各精度；kernel 量尺不代表所有量化误差、访存或线上吞吐。

### [多语言长上下文：针、语种和分词口径](https://arxiv.org/html/2409.18006v1)

New #419 exact §§3–4 Figs.1–5/T1–2 与 Limitations。在同类新闻 haystack 的 5 个语种测 needle 与推断任务，tokenizer 每词用量随语言；深度、长度、模板选择及文本来源控制只支持所测。低资源结果不能拆出模型训练分布或断言同长度自然文本任务。

### [MIO：四模态离散输入经分阶段联合训练](https://arxiv.org/html/2409.17692v1)

New #286 exact §3 系列与 §4。模态编码器、Tokenizer、token 预算与 align/interleave/speech/SFT 四阶段是不同对象，按作者任务分别读理解/生成，不等任意组合或实时流式；同一词表未消除声画码率及输入输出部署差。只保该方法的存在和有限对照。

### [EMOVA：语音内容和声学风格分别交付](https://arxiv.org/html/2409.18042v1)

New #437 exact §3.2 语音 tokenizer、§4 alignment/training、§5 T3–4 语音与视觉对照。离散语义 token 及轻量风格条件交给声码路径，生成时移动风格并不证明内容不受影响；作者联合训练和双模态分支的设置、人工风格与自动评价分账。只作为另一路模型组合，并不由作者上限推出全模态互通。

### [REAL：以回答距离取样偏好对](https://arxiv.org/html/2409.17169v1)

New #12 exact §4/Fig.1、§5。基础模型产生的 response embedding 用距离选 pairs，HH-RLHF 上匹配子集预算和 DPO 配置，模型裁判/原偏好量尺细分。基础距离大可增加任务歧义，与标注置信和真正质量差不是一回事，未覆盖新域和反事实人标费用。

### [下一词收敛：用共现分离 FFN 和 Attention 阶段](https://arxiv.org/html/2409.17335v1)

New #72 exact §§3–5 的单层 attention+FFN、共现和分离条件，先以规范化 GD 预训 FFN，后保 FFN 做 attention 阶段。非渐近训练结论与末段测试的未见组合分开，不代表标准深层模型任意预训练语料、Adam 或开放生成会复现速率。

### [ICoT：逐步移除显式 ASR 中间信号](https://arxiv.org/html/2409.17353v1)

New #80 exact §3/Fig.1，逐步删除 transcript token 比未做 ASR 链和显式链，§4 T1 的合成 SODA 人口，§5 Figs.2–3/T2 分偏好和首个音频 token。保接口定义、声码成本及不同语音环境，无无监督 ASR 或流式部署保证。

### [直接偏好策略的零阶更新](https://arxiv.org/html/2409.17401v1)

New #106 exact §§3–5 Alg.1/2，以轨迹回报比较概率桥接有限差分的 policy objective，局部 reward 模型省略但比较信号、光滑与概率条件仍在。小状态/实验和定理服从有限 horizon、扰动和估计成本；不推广为可替代 PPO/DPO 的 LLM 结果。

### [奖励长度偏差的局部差分校准](https://arxiv.org/html/2409.17407v1)

New #111 exact §3 Eq.5–7、§4/Fig.1、§5。尺度依不同模型、人标人口与归因假设，带局部阈值的差分旨在改进不可直接观测的偏差训练标签；RewardBench 按切片检查，长度跨度和任务数据不同要另验，校准不变成真实偏好。

### [GemFilter：浅层筛选后重新执行短输入](https://arxiv.org/html/2409.17422v1)

New #120 exact §3，末 query 读浅层注意力选择 token，截短后从首层以实际保留输入做完整推理。§4.1–4.4 区分 needle、LongBench 和显存/时延（§4.4 Fig.3）。长程预算条件不直接换算为加速或普适理解，位置与跨句证据可能变化。

### [HaloScope：无标回答的子空间弱标签](https://arxiv.org/html/2409.17504v1)

New #169 exact §§3–4 Fig.1–2，训练原模型保持不动，把答复表示投影到截断低维方向并拟小分类器，作者强调无法把某向量方向当事实真值。评测与无标签训练人口、层位/秩的消融控制；阈值和独立事实标签仍依部署场景，保持独立误差验证。

### [有声视频生成：对齐异步去噪时钟和表征](https://arxiv.org/html/2409.17550v1)

New #196 exact §3.1–3.3 Figs.1–2、§4。作者除了跨模态连接，还比较音视频训练损失随时间变化、时间对齐和特征选择。有限素材、基础模型、视觉/声音单模态质量与对齐主观/自动量尺都拆开。不推采样时刻等于现实因果同期。

### [像素空间后训练：端到端保留潜空间采样接口](https://arxiv.org/html/2409.17565v1)

New #205 exact §3/Fig.2–3、§4–5。保原压缩去噪侧，训练按 decoder 逆向链承担新的像素感知或 preference 信号；局部高频、图表偏好和模型速度在任务、分辨率与成本上独立。不能把图像微调改善归为 VAE 已恢复全部细节。

### [Flexiffusion：按去噪段选计算路径](https://arxiv.org/html/2409.17566v1)

New #206 exact §3 Fig.2–4、§4 T1–3。固定段内候选网络／cache 周期模板，快速质量预测过滤再重验以避免每步独立枚举。原基座、分辨率、采样 schedule 和 FID 对照限定加速；不以免额外训练免搜索，也不证新域或高分辨率。

### [Attention 的噪声 token 选择与良性过拟合](https://arxiv.org/html/2409.17625v1)

New #242 exact §§3–5 与 App.F，单层注意力二元分类（主结论受分布假设，附录有限多类），小初始化梯度方向与任务侧信号强度决定 benign 区；训练损失低非泛化保证，不能跨到深层生成或任意噪声。

### [Transformer 记忆容量的上下界](https://arxiv.org/html/2409.17677v1)

New #274 exact §§3–4 T1，训练样本可分离/标签与序列定义、precision 等前提限定近似平方根参数构造和下界，不能从存在性反推 SGD 可找到该结构，也不作真实语料隐私或泛化判断。

### [FIBE：用受约束重新填空检测陈述冲突](https://arxiv.org/html/2409.17173v1)

New #15 exact §§3.1–3.4、4 T1/Fig.3。FIBE 把缺词上下文固定，DQ 另用直接问法，SBC 引入后续验证，几类采样数和聚合预算独立。语义冲突从已有模型读数，相关事实测试不替代独立源、覆盖及校准；局部 QA 与文本类型限定。

### [Proof of Thought：生成的逻辑对象还需通过解释器](https://arxiv.org/html/2409.17270v1)

New #42 exact §§3.2–3.4/Fig.1–2、§4/5。JSON DSL 与 solver 是不同责任，良性抽象推理在 StrategyQA 上另验模型选择和输出解析。执行结果只针对形式化公理、模型抽取与 query，程序能通过不证明现实前提正确或开放工具可执行。

### [MIPO：改变 DPO 相对难对的干预幅度](https://arxiv.org/html/2409.17545v1)

New #192 exact §§3.3–4.2、T1/Fig.3 和 §6。条件从作者训练人口、保留差异和 initial reference 出；本模型 log-ratio 的相对对齐代理不能分离人标噪声或公开场景真实难度。测试只到 Mistral/Llama 配方、AlpacaEval 和 MT-Bench，长度/裁判变化另验。

### [三维触觉：统一几何表示和力基监督](https://arxiv.org/html/2409.17549v1)

New #195 exact Fig.1–3、普通操作评测及 Limitations。区分不同触点形状坐标、预训编码和 imitation；作者限普通台架，物体形状、接触动力和泛化仍未解决。证据限定作者台架及其物体。

### [MECD：长视频把事件先后和因果配对分开验](https://arxiv.org/html/2409.17647v1)

New #254 exact §3–5 Tables 2–4 借受控构造中去事件/顺序调整作测试，另看标签、视觉信息和反事实文字的制备。只有构造的多事件人口、新事件/时序条件下的观察差，不能把标注、形式上的 front-door 词汇或性能当现实因果识别。

### [FactorSim：把玩具模拟器定义拆成可测试接口](https://arxiv.org/html/2409.17652v1)

New #258 v1 §§3.1–3.3 Alg.1/Fig.2 和 4.1–4.2 T1–2/Fig.3。模拟器 POMDP 因子提供可检验失败，生成文字并不证明运行正确；仅 benign 2D 游戏及封闭仿真任务，验证测试数量/通过和 token 额外开销同时审，无外部动作。

### [IVG：推理时用可比较的局部值引导](https://arxiv.org/html/2409.17819v1)

New #341 exact §4.1–4.4/§5，review 只限作者封闭的情感／摘要和普通指令；与不同 decode 引导分开价值回报、已生成 token 局部和额外推断。奖励模型与评委不独立时遵从度限解释，不能外推为更强对齐。

### [PEDRO：按 prompt 生成适配向量](https://arxiv.org/html/2409.17834v1)

New #347 exact §§3.2–3.3/4.3–4.4 Tables 1–4, Figs.2–3。由 prompt 表示出轻量调节向量，单模型 A/B 精度与负载受参数预算、任务和 prompt 冗余影响；T3 只给指定 Llama2-7B 内存/速度，不外推统一服务吞吐或 merge 后零开销。

### [LM-GC：语言模型作无损梯度编码先验](https://arxiv.org/html/2409.17836v1)

New #348 exact §4–6 T1–4/Figs.2–3。将梯度序列化为十六进制或字节字符，再用 tokenizer 切分并由共享条件语言模型提供概率 prior。与 PNG/GZIP/FPZIP 等不同预处理明确比较，模型大小、窗口和梯度人口影响真实位数。论文的压缩量测不证明省 GPU 时、网络或 RL/LLM 并行训练墙钟。

### [视觉语言组合性：把难正样本从难负样本中分离](https://arxiv.org/html/2409.17958v1)

New #397 exact §§4.1–5.3 T1–3。真实正例与替换后的正/负构造依关系、属性和对象，改变训练比列及观察三类评分。特定 REPLACE/CLIP fork 和基础相似度相关，性能不能代表所有组合能力；保 cut-off 和人标来源。

### [程序组合的生成困难：长度与概率相乘的条件](https://arxiv.org/html/2409.18028v1)

New #430 exact §§2–4 Figs.1–3。将受控程序的成功事件/通过过滤定义下可能的近似指数关系与有限 logits 检查分开，条件见 §4.3。观测不推出任意真实程序、其他解码或复杂任务长程失败下界。

### [Lotus：扩散适配稠密视觉时减少目标不确定性](https://arxiv.org/html/2409.18124v1)

New #479 exact §§3–5 T1–3，区分单步路径、直接预测目标、相同预训练与深度/法线两个任务证据；采样方式、真实图像分辨率和跨域标准限制推断，不能用局部密集准确率担保完整生成模型能力。

### [EPTQ v2：把 Hessian 权重和激活逐步纳入分开消融](https://arxiv.org/html/2309.11531v2)

Replacement #567，[v1](https://arxiv.org/html/2309.11531v1)已有 Hessian/优化迭代。v2 §§4.1–4.3/5.3 T4–6 明确区分 Hmse、SLA 与逐渐量化激活的效果，以 ResNet 等视觉模型和同量化检查为边界，不从精度推 LLM 或专用后端时延。

### [少见知识 v3：检索内的显式句级提示](https://arxiv.org/html/2403.01432v3)

Replacement #619，[v2](https://arxiv.org/html/2403.01432v2)已有 RAG 和微调在知名度切片。v3 §§3.4/5.2 Figs.4、T6–7 实增 top3 文章之外在输入前置其内匹配句，在同作者所选知识库/docs population 支持少噪的局部选择。ideal retrieval、自动检索与后到 v4 另有角色，选择不是基座新知识。

### [NumeroLogic v2：数字位置标记对比空白 token](https://arxiv.org/html/2404.00459v2)

Replacement #633，[v1](https://arxiv.org/html/2404.00459v1)已有按位改写及 T6 的四个编码对照。v2 §4.4.3/T7 新增 filler whitespace、random space 与 position 设计的对照。所测算术、tokenizer 和输出样式限定，局部结果不外推到一般 CoT。

### [MMCode v2：图移位与替代文本条件](https://arxiv.org/html/2404.09486v2)

Replacement #641，[v1](https://arxiv.org/html/2404.09486v1)已有图输入和语言基线。v2 T8/T9 新检查 caption model、其 consuming model 及 in-place/append 位置，测所选可执行测试通过。生成 cap 中可有错误、检测图中可用证据不等程序都需图，模型变化亦另有角色。

### [AoT v2：同生成器和过滤器的直接 CoT 对照](https://arxiv.org/html/2406.12442v2)

Replacement #680，[v1](https://arxiv.org/html/2406.12442v1)已有将 AoT 改写成 CoT。v2 §5.3 T4 另加按同后端、混合策略和过滤直接生成的 CoT，§Appendix 的失败样本也保真实任务、步长和筛选限制，不能推广任意模型自动改写收益。

### [LLM 算法分析 v2：层次检索与动态递归](https://arxiv.org/html/2407.14788v2)

Replacement #698，[v1](https://arxiv.org/html/2407.14788v1)主要 parallel decomposition；v2 §§4–5 Figs.11–18 另给按轮层次检索和动态递归，同 id 的新增。实验每设定十次，仅 toy 检索和递归算式、Qwen2-72B；局部模型成功率、错误传播、预算模型不等开放式工具或能力保证。

### [Chat-Scene v3：从静态 3D 对象身份到 2D 视频输入](https://arxiv.org/html/2312.08168v3)

Replacement #594，[v2](https://arxiv.org/html/2312.08168v2)已有 object identifier、对象点云与语义。v3 §4.4 改由 RGB 帧追踪关联对象候选，v3 T5/Fig.4 把 2D 视频 grounding 的分割堆叠与问答另验。真值掩码从 3D GT 投影，输入无需深度。遮挡后 ID 丢失和估计上界限制结果。

### [EDA-DM v2：跨 scheduler 和时步度量的校准对照](https://arxiv.org/html/2401.04585v2)

Replacement #604，[v1](https://arxiv.org/html/2401.04585v1)已有时步校准和逐层误差。v2 附录 Ablation Study of Samplers 与 Selection of Metrics 的 T8–9 补 DDIM/PLMS/DPM 取样器与两类分值对照，并异分辨率模型原样审。3 个相对 FID 差依 W4A8、LDM-4 和生成集协议，不能推任意 sampler、动态算子或推理加速。

### [Residual regions v2：早层稳定形状能否到更深层](https://arxiv.org/html/2409.17113v2)

Replacement #780，[v1](https://arxiv.org/html/2409.17113v1)已有第 1 层替换实验；v2 Appendix E Figs.23–24 和 Discussion 新加更后层的定性比照，语义相似度与激活/输出相似度各自受选择的 prompt、模型与指标。保为局部科学证据，不断言可分因果概念节点。

### [特征学习的缩放效应取决于初始核谱](https://arxiv.org/html/2409.17858v1)

Cross #529 exact stat.ML 的精确 arXiv 归属见侧记。v1 §§2–4 Eq.8–11 Table 1：β<1 时在线 MSE 的渐近时间指数由 β 变 2β/(1+β)，β>1 不变而常数可变，模型瓶颈项未变。Fig.5–6 的 CNN/Sobolev 局部对照和 CIFAR-5M 后段偏差保入；理论要求幂谱、初始基线性更新、MSE 与 SGD，Eq.6 的 λ 指数写法和 k 幂不一致，不移植至任意交叉熵 Transformer。 Ch7 保局部模型的时间与宽度解释，Eq.6 的排版分歧只在本次报告保留。

### [多语指令评价 v3：控制同一套题的人译与机译](https://arxiv.org/html/2406.12822v3)

Replacement #681，[v2](https://arxiv.org/html/2406.12822v2)已有不同基准的机器与人工翻译，但未含同源 MMLU 的成对对照。v3 §4.4/T3 用同批英文问题的人译和机译评价，所测中文、俄语与模型条件下部分 gap 模式近似。推断仅及给定高质量 MT、高低基线差和不同目标语，不把跨数据集差异归一成译法。

### [ColQwen2 v0.1：文档按有界可变网格产生多向量](https://huggingface.co/vidore/colqwen2-v0.1/blob/6b9ef3c32c97c0bb3be99bc35a05d9f30e0cada5/README.md)

同一发布家族的 [HF 原历史](https://huggingface.co/api/models/vidore/colqwen2-v0.1/commits/main)权重上传 09-26T21:24:02Z 与 [0.3.1 wheel](https://pypi.org/project/colpali-engine/0.3.1/) 09-27T12:50:00.661574Z 均在本窗。原卡标题误留 PaliGemma，正文和实物明确 Qwen2-VL。轮包的 `smart_resize` 按 28 的倍数缩放并尽量保纵横比，有像素上下限；卡中的 768 限定这一处理预算，每页有效向量随输入变化。模型将 Qwen2-VL 的末层状态按位置投影到 128 维，L2 归一并按 attention mask 清零 padding，再用 ColBERT-style MaxSim 打分。同 ColPali 训练数据下，骨干和视觉网格同时改变，作者评价未分别控制这两个因素。Ch76 已有编码器／索引绑定和向量匹配代价，本项只增加该实现及限制的历史证据。

## 5. 缺口与下一步

本窗终态保留项是 §2 和 [实际来源记录](../_sources/daily-20240928/SOURCE_NOTES.md) 所列机构研究目录缺失。只在取得同窗口原站可读分页或带精确公开日期的作者文档后定点重开，保留项不用于正面证据、Books 或无遗漏断言。Anthropic 04:36 新闻回放、CogVideo main 两个变更和 Kimi 联网搜索日期已按原件处理。腾讯混元整源由用户暂停。

N249 P4Q 同题 ICLR 2024 早稿线索需要原稿可核版本和当日差分，隔离新证据资格。

AlphaChip 具名作者页和 Nature addendum 均指 09-26，Meta UNGA 的原发布时间折北京时间 09-28，两项不作为本窗新材料。后到 arXiv 修订不得覆盖原榜所对应的本日版本。已知各日期的版本辨析见[论文记录](../_sources/daily-20240928/PAPER_NOTES.md)。

## 6. 复核

复核者：`/root/week_acceptance`（报告非作者，整日报验收），复用 `/root` 首批独立校准及两项 Books 写前、实际写后检查。

结论：通过

- 复算 14 个固定源与表外 ColQwen2 入口，核对 Friday 原榜 482/55/273 及前一榜不同的原件、主榜 810 个不同身份和具名 Cross 的公告日期。DataCite 985 为正式榜的辅证。定点恢复 Anthropic 当期回放、CogVideo #364/#365 主支及两个精确差分、Kimi 09-30 明确日期。宽榜其余普通非主线身份没有做全量正文复核。
- 逐项复核 44 个家族的入窗身份与实际论点，检查其中 43 个 arXiv 当前官方事件页及 10 组替换前后版本。ColQwen2 对读作者具日权重/固定 README、完全同 SHA 的 0.3.1 wheel、动态像素边界、逐位置 L2 投影和 Ch76 已有依据。EMOVA、GemFilter 原件编号、LM-GC 序列化及 NumeroLogic 和 EDA-DM 的精确版本范围均已按原文收窄。
- 核了具名安全、反证及重要修订排除的原始信号，含 R779 INT-FlashAttention、R590 Tenplex、R761 Archon、R664 词面不确定性以及[论文侧记](../_sources/daily-20240928/PAPER_NOTES.md)所列安全范围条目。按应用、既有配方与局部任务分层抽查 16 个普通排除，包含 N6/69/179/325、N101/107/144、N183/186、N271/312/342/377、N435/441/446。保留 P4Q 确切早稿差额缺口，封存身份不重查。
- 复查工作区 Ch34 平局段、Ch7 核谱段的实际位置、连续论证和源绑定，Ch34 另一处独立日期的写入不归本日。两 index 均与披露一致。报告 V3、44 对表与证据、相对链接和锚点、`git diff --check` 与暂存区空白检查通过。除 §5 已隔离的外部材料外，本窗无继续执行事项。

非作者 `/root` 已检查首批准入和若干版本差分。Ch34 已执行独立写前与写后检查。实际只新增一段和一个 source-family marker，在「相对 Margin、输出锚与两侧更新不是同一件事」起段与 APO-hinge 对照之间。写前 2d39db955dc7…，写后 6210ec774bae…，index 4dd2a590e9640ca0158a19149c313b2d8a1a4d17 保持。Eq.17–21 的梯度方向条件明确，读回相邻两个段落。Ch7 同样独立读回，只加同谱首段及长尾段之间的一段和 source-family marker。写前 5b902715c25f…、写后 dd972fe10d3d…、index 9611bce130b2ed7ff90b5ae4a1eed0eb81d08290，模式谱与训练事件的相邻论述保持完整。V3 接口、限域变更和空白检查通过。
